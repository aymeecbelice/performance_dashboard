# Contexto do Projeto: Reestruturação das Dashboards de Key Accounts no Data E (99Food)

> **Para a IA que vai ler este documento:** este arquivo reúne todo o contexto do projeto até agora: objetivo, usuários, entrevistas, diagnóstico do sistema atual, bases de dados e campos disponíveis, proposta de arquitetura das abas e especificação detalhada das primeiras visões. Use-o como fonte principal para construir a knowledge base e a skill de construção das dashboards. As regras de uso estão na seção 13.

---

## 1. Objetivo do projeto

Atualizar as dashboards de acompanhamento do time comercial de **Key Accounts (KA) da 99Food** no sistema **Data E**, deixando-as mais funcionais. O projeto tem três frentes:

1. **Remover** análises que não são utilizadas.
2. **Adicionar** análises que fazem falta no dia a dia.
3. **Melhorar** as análises existentes (usabilidade, navegação, granularidade, consistência dos números).

O projeto está em fase inicial. A primeira etapa foi conversar com assistentes e BDs para entender o uso real. A etapa atual é a estruturação das abas e visões e a criação do storytelling da dashboard.

---

## 2. Contexto do negócio e das ferramentas

### 2.1 Usuários

- **BDs (Business Developers) de KA:** responsáveis pela relação com as marcas e grupos. "Respiram metas". Usam mais o **Painel de KA** do que o Data E. Usam o Data E principalmente para fechamento, pitchbook e análises pontuais.
- **Assistentes dos BDs:** fazem análises e trazem insights aos BDs sobre a performance das marcas. São os usuários mais intensivos do Data E.
- **Managers:** lideram os BDs. Suas dores alimentaram a dash interna criada pelos assistentes.

### 2.2 Ferramentas e bases citadas

| Ferramenta / base | O que é | Observação |
|---|---|---|
| **Data E** | Sistema de BI onde fica a dashboard "KA Overview_Oficial [V2]". Objeto do projeto. | Depende de VPN. |
| **Painel de KA** | Painel orientado a metas, principal ferramenta dos BDs. | Tem a visão de Promotion Item. Papel do Data E vs. Painel precisa ficar claro. |
| **Star** | Ambiente onde ficam bases de investimento da 99 (B2B, B2C, burn) e itens vendidos (base de Growth). | Assistentes puxam manualmente todo dia. Candidato a integração. |
| **Growth** | Base/time com dados de itens vendidos. | Não está no Data E. |
| **Gatarran** | Fonte com a lista completa de leads. | Conteúdo exato a mapear. |
| **Portal do Cliente** | Portal com visões para as marcas. | Camila acha que essas visões deveriam estar no Data E. |
| **Base de logística** | Tempo de preparo e tempo total de entrega por loja. | Assistentes puxam manualmente. Validar com time de KA. |
| **Dash interna dos assistentes** | Dash criada pelo time, alimentada pelo Data E e pelas dores de managers e BDs. | Preferida por não depender de VPN e não cair. Serve como protótipo do que o time quer. |
| **Self Service (no Data E)** | Aba com Database, Pitchbook Template e JBP. | Database é muito usada. Pitchbook Template saiu do ar. JBP é redundante. |

### 2.3 Glossário

Itens marcados com **(a confirmar)** são interpretações que ainda precisam ser validadas com o time.

- **KA:** Key Accounts, grandes contas (grupos e marcas de restaurantes).
- **Grupo → Marca → Shop ID:** hierarquia das contas. Um grupo tem várias marcas; uma marca tem várias lojas (shop IDs).
- **Tier:** classificação dos grupos (1 a 4).
- **ka_type / segmentos:** ka, cka, sme-a, sme-b, sme-c, sme-d, other-sme.
- **Signed:** loja com contrato assinado.
- **RTBO:** etapa de prontidão da loja para operar; mede o cumprimento de tasks de configuração (menu, avatar, horário, tempo de preparo, storefront, categoria, telefone, banco, dine in). **(sigla exata a confirmar)**
- **Online:** loja online na plataforma.
- **Effective Online (Eff. On):** loja efetivamente online, segundo critério interno (provavelmente tempo mínimo online). **(critério a confirmar)**
- **Lojas Planejadas:** lojas que deveriam estar operando. Existem duas versões na base (v1 e v2). **(oficial a confirmar)**
- **D0:** dado do dia corrente. Na prática, a base D0 atualiza **a cada 2 horas**, não em tempo real.
- **D-1:** dado do dia anterior.
- **B-duty / B-cancel:** cancelamento de responsabilidade do restaurante (business).
- **Bad review:** pedido com avaliação ruim.
- **Wrong item:** pedido com item errado. A análise está morta.
- **Reliability:** indicador de confiabilidade operacional da loja. **(definição a confirmar)**
- **O10 / O60:** indicadores de pedidos em faixas de tempo (provavelmente pedidos atrasados acima de 10 e 60 minutos). **(a confirmar)**
- **P1, P2, P1P2, P1P4:** taxas do funil de conversão. P1 = entradas / exposição; P2 = cliques para pagamento / entradas; P1P2 = cliques para pagamento / exposições; P1P4 = pedidos / exposições.
- **Burn / R burn:** investimento em subsídio. R burn dish = burn em pratos. **(definição a confirmar)**
- **Promo coverage:** cobertura de promoção nas lojas.
- **Special dish:** pedidos com prato em promoção/especial. **(a confirmar)**
- **Pic coverage:** cobertura de fotos nos itens do cardápio.
- **Pitchbook:** material de apresentação para as marcas, montado a partir da Database.
- **JBP:** Joint Business Plan, aba do Self Service.
- **Zazu:** iniciativa/cluster específico (campos is_zazu, Cluster Zazu). **(a confirmar)**
- **Fechamento:** análise consolidada de um período encerrado.

---

## 3. Pesquisa com usuários

### 3.1 Andrey (assistente)

**Uso atual**
- Usa muito o Self Service. Usava o Pitchbook; hoje usa o do time de KA com todos os campos.
- Quando precisa de algo que não está lá, consulta direto a base D0.
- Usa RTBO, bad review, cancelamento e a combo D0 por cidades.
- Os caminhos até as análises demoram muito.

**Manter**
- Bad review, principalmente por shop, para ver o motivo das avaliações ruins.
- Cancelamento, do jeito que está.
- Combo D0 cidades.

**Remover / revisar**
- Wrong item: "morreu faz um tempo".
- Abas de KPIs do time comercial: acha que ninguém usa (validar com BDs).

**Ajustar**
- Escala dos gráficos em Performance está ruim.
- RTBO: visão "task by group" simplificada, com níveis grupo, marca e shop ID, para ver quais leads estão sendo considerados.
- Uma única tabela com macro e micro (grupo → marca → shop ID).

**Adicionar**
1. **Itens e promoção por loja (principal pedido):** filtrar por marca e ver top itens mais vendidos com preço, itens em promoção por marca e por loja, cobertura de promoção, performance por item, investimento B2C da loja e burn.
2. **D0 para todos os pilares com acompanhamento diário:** ver no mesmo dia quais lojas estão com gap, sem depender de D-1. "Ia salvar muito."

**Pendências**
- Andrey vai mandar um exemplo de análise que faz hoje.
- Pedir a ele a dashboard de KPIs do time comercial.
- Indicou BDs para conversar: Alexandre Teixeira (veio da Keeta e do iFood, conhece o CRM dos concorrentes) e Vinicius Neves (atende Coco Bambu).

### 3.2 Diego (assistente)

**Uso atual**
- Usa três bases no Data E: bad review, cancelamento e self service, para atualizar uma dash interna que ele produziu.
- Puxa diariamente, fora do Data E: investimento da 99 (B2B, B2C, burn), itens vendidos da base de Growth (ambos no Star) e uma base de logística.

**Manter**
- Bad review, última base: traz o número e o motivo. Engloba as duas bases anteriores.
- Cancelamento, última base, nível shop ID: mais granular e cobre a visão por marca.
- Self Service, Database: usada para atualizar a dash interna e montar o pitchbook automaticamente.

**Remover / simplificar**
- Bad review: tirar as duas primeiras bases; % grupo e % shop quase não são usados.
- Cancelamento: a visão por marca pode sair.
- JBP: tudo está na Database de forma mais completa.

**Adicionar**
1. Cancelamento por item (hoje cruza order ID com a base de cancelamento manualmente; não se encaixa no wrong item). Visão médio-micro por loja ou marca.
2. Bad review por item.
3. Itens vendidos, visão diária por marca (ele atualiza isso manualmente hoje).
4. Integração do investimento (B2B, B2C, burn) e itens vendidos do Star.
5. Logística por loja: tempo de preparo e tempo total de entrega.

**Dash interna:** alimentada pelo Data E e pelas dores de managers e BDs. Ele gosta porque não depende de VPN e não corre risco de cair.

**Pendências**
- Entender com o time de KA por que o Pitchbook Template saiu do ar.
- Validar a base de logística com o time de KA.

### 3.3 Camila Santos (BD)

**Uso atual**
- BDs "respiram metas" e usam muito mais o Painel de KA do que o Data E.
- Usa o Data E para visões de fechamento, pitchbook e análises pontuais.

**Manter (essencial)**
- Abas de detalhamento: cancelamento, detalhe do cancelamento e shop ID. Respondem perguntas como "qual o motivo do cancelamento?", "por que a loja teve bad review pior?", "qual item mais sai errado?".

**Ajustar**
- Aba D0: distribuição muito mal feita. Não é tempo real, mas atualiza a cada 2h e já permite ver se a loja ficou online e por quantas horas. Incluir um aviso (asterisco) de que a atualização é a cada 2h.

**Adicionar**
1. **Aba de Effective Online:** quantas lojas de cada marca estão offline; gráfico de effective online dentro do grupo; **estimativa de valor perdido** por loja offline (ticket médio × pedidos mensais), mostrando quanto a marca perde só por não ligar a loja.
2. **Aba de Leads completa:** tudo o que existe no Gatarran (shop ID, nome, CNPJ).
3. **Promotion Item:** trazer a visão do Painel e, cruzando com o Star, mostrar o resultado de cada campanha (GMV ou quantidade de lojas).
4. **Queda de promoção em D0:** hoje não dá para saber se uma promoção caiu; a cobertura se perde sem ninguém perceber.
5. **Growth no Data E:** questionou por que não está lá.
6. **Visões do Portal do Cliente** no Data E.

**Mensagem principal:** contar o storytelling de que **o D0 é o mais importante**, porque mostra o que está acontecendo agora. O time olha muito para a frente (metas) e para trás (fechamento) e esquece o presente. Começar o projeto pelas visões D0.

### 3.4 Pessoas a entrevistar

- **Alexandre Teixeira (BD):** benchmark com Keeta e iFood.
- **Vinicius Neves (BD):** atende Coco Bambu.

---

## 4. Síntese da pesquisa (consensos)

1. **A maior lacuna é a visão por item.** Citada por todos: vendas, preço, promoção, cancelamento e bad review por item. Hoje é feita manualmente.
2. **D0 é o eixo central.** Andrey pediu D0 em todos os pilares diários; Camila trouxe o argumento de negócio. Já existe atualização a cada 2h.
3. **Granularidade padrão em shop ID**, com hierarquia grupo → marca → shop ID numa tabela única.
4. **Bad review e cancelamento atendem bem**, mas devem ser simplificados (manter só as bases mais completas).
5. **Wrong item não serve.**
6. **Integração de bases externas** (Star, Growth, logística) eliminaria trabalho manual recorrente.
7. **A dash interna dos assistentes é uma referência** do que o time quer, e mostra que estabilidade e acesso (VPN) são dores reais.
8. **O Painel de KA é a ferramenta principal dos BDs.** É preciso definir o papel do Data E em relação a ele para não duplicar esforço.

---

## 5. Diagnóstico do Data E atual

Dashboard: **KA Overview_Oficial [V2]**.

### 5.1 As 20 abas atuais

Orders Overview, Overview, Overview (All segments), Daily Meeting, Weekly Meeting, Performance, RTBO, Wrong Item, Pedidos Completos, Bad Review, Logística, Conversion Rate, Self-Service, Cancelamentos, Touchpoint Managers, Acomp. D-0 Novas Cidades, Leads, Daily Eff. On, Funnel Counties Launch August, Rascunho.

### 5.2 Abas analisadas

**Orders Overview**
- Série histórica diária de pedidos KA desde ago/2025.
- Pedidos de ontem por cidade (Brasil, SP, RJ, GYN, CWB, BH, SSA, CAM, REC, ZAZU, BSB, FOR, MCZ, MAO, SJK, SOD) com % share KA.
- Tabelas de crescimento de pedidos (%WoW) e restaurantes online (RTBO, online, %online) por grupo, tier e total.
- É visão D-1. A tabela de online restaurants é a base para Effective Online, mas falta quebra por marca, contagem de offline e valor perdido.

**Overview (KA Performance Tracker)**
- Filtros: grupo, marca, tier, cidade, data, manager, BD, shop ID, culinária, county.
- Cards: Rollout (signed, online, RTBO, effective on), Pedidos (completos, promo, GMV, cancelados), Operacional (B-duty cancel, reliability, bad review), Tráfego (funil exposição → entrada → carrinho → clique pagamento → pagamento → pedido).
- Problemas: campos do funil com nome técnico de banco; números de Signed e RTBO divergem da aba RTBO (17.489 vs. 23.630 em Signed). Pode ser filtro de data, mas precisa checar.

**Visão comparativa por segmento** (aba não identificada; provavelmente Overview (All segments) ou Conversion Rate)
- Por cidade e ka_type: pedidos/restaurante, pedidos promocionados/restaurante, impressões, impressões/restaurante, P1, P2, P1P2, P1P4, Promo Analysis.
- Problemas: mês corrente parcial comparado com mês anterior fechado (quedas falsas de -40% a -70%); subtotais somando percentuais (ex.: 46,5%, 803,92%); "twenty two" escrito por extenso no lugar de um número.
- Ninguém citou essa visão nas entrevistas.

**RTBO**
- Filtros completos. Cards de signed, RTBO e % de cumprimento de cada task.
- Tabela "RTBO Tasks by Group" e tabela separada "RTBO Tasks by Shop_id". Falta o nível marca e a hierarquia numa tabela única.

### 5.3 Problemas transversais

- Excesso de abas e navegação longa.
- Comparações de períodos não comparáveis.
- Somas de percentuais em subtotais.
- Nomes técnicos de campos na interface.
- Divergência de números entre abas.
- Métricas duplicadas na base (ver seção 6.3).
- Escala ruim dos gráficos (Performance).
- Dependência de VPN e instabilidade.

---

## 6. Bases de dados disponíveis

> As listas abaixo foram transcritas de prints. Podem estar incompletas e há campos cortados na tela.

### 6.1 Base "KA Controle Interno"

Base principal do Data E. Granularidade aparente: **uma linha por loja (shop ID) por dia**.

**Dimensões**
- Identificação e hierarquia: shop_id, shop_name, brand_id, brand_name, brand_name_ops, marca, grupo, contractor_id, cnpj, tier, ka_type, ka_descentralizado, main_category_opencheck, register_business_model, head.
- Localização: address, city_id, city_name, county_id, county_name, area_id, area_name, lat, lng, county_launch_date.
- Time: manager, bd, bd_user_name, bd_usuario_ka, bd_allocate_date, area_manager, district_manager, head_regional, city_manager_regional, bdm_regional, team_rtbo_group.
- Datas: date_ref, pt, date_month, Week, biz_day_time, signed_local_time, first_online_time, first_eff_online_date, first_ready_online_date, first_completed_order_date, first_15h_online, data_lancamento, check_data_lancamento.
- Status: contract_status, is_effective_online, is_open, is_zazu, Cluster Zazu, abnormal_tags, Login Lock.
- Tasks RTBO (como dimensão): is_opencheck_set_bank_card, is_opencheck_set_menu_task, is_opencheck_set_storefront_photo.
- Contato: shop_phone.

**Métricas brutas**
- Pedidos e receita: complete_orders, fullservice_complete_orders, marketplace_complete_orders, gmv, order_price, real_price, realpay_price, delivery_price, d_delivery_fee, ted, rs_actual_settlement.
- Tempo e operação: orders_o10, orders_o60, real_open_mins, real_open_mins_ajustado, set_duration_mins, set_duration_mins_ajustado, reliability, is_online, is_suspend, is_open_after_launch_date.
- Rollout: is_didi_sign, is_didi_rtbo.
- Tasks RTBO: is_opencheck_set_category, is_opencheck_set_delivery_type, is_opencheck_set_head_diagram, is_opencheck_set_item, is_opencheck_set_mealprep_time, is_opencheck_set_open_time, is_opencheck_set_phone, is_opencheck_set_payment_method.
- Funil de tráfego: shop_exp_user_cnt_app, shop_enter_user_cnt_app, item2cart_user_cnt_app, click_pay_user_cnt_app, pay_success_user_cnt_app, complete_order_user_cnt_app.
- Qualidade: cancelled_orders_bduty, cancel_order_cnt_after_pay, bad_rating_order_cnt_b.
- Cardápio e promoção: special_dish_ord_num, available_item_num, available_pic_item_num, promotion_discount, r_burn, r_burn_dish.

**Métricas calculadas existentes**
- Rollout: %RTBO vs Signed, Vs signed, Signed vs RTBO, RTBO vs On., On. Vs Effective On., % Eff on vs Signed, % Online vs Signed, Count IDs signed, Count IDs RTBO, Count RTBO, contagem res. on., contagem Res eff on, Contagem shop ids online, soma is online, %Online, Lojas Planejadas, Lojas Planejadas v2, % Online vs Planejado, % Eff Online vs Planejado, is_online_1h, Online Shop (1 hour), Horas online, soma real open mins, Loja Online 15h Historicamente, filtro shop ids lançados.
- Contagens de loja: Total Stores, Shop Count, Count distinct Shop id, contagem distinta shopid, Rs with orders, variacao_Rs_com_pedidos.
- Tasks RTBO: Menu OK, Avatar OK, Open Time OK, Prep Time OK, Storefront OK, Category OK, Phone OK, Bank OK, Dine In OK.
- Pedidos e receita: AOV, Ticket_medio, Avg. Complete Orders per Store, Avg. GMV per Store, Avg. AOV per Store, Wow pedidos, variação_pedidos_MoM, Hoje, %marketplace, %fullservice.
- Funil: % P1 (Shop Enter vs Shop Exposure), % P2 (Click Pay vs Shop Enter), Complete Order vs Shop Enter, Shop_enter_Complete_order%.
- Qualidade: % Reliability, % Reliability On., reliability_ajustado, % B-cancel rate, B Cancel vs Cancel Orders, canceled_orders_bduty_SUM, % Cancelled Orders, % O10, % O60, %O60.
- Promoção e cardápio: Promo coverage, % Promotion Orders, % Special Dish vs Complete, Complete orders-special dish, Pic Coverage, % Dish R Burn, % R Burn.
- Zazu: Complete Orders Zazu, % Bad Review Zazu, % B-cancel rate Zazu.
- Outros: teste.

### 6.2 Base "D0_Real_Time"

Base de D0, atualizada a cada 2h (segundo Camila). Granularidade aparente: **uma linha por loja por hora** (a confirmar).

- **Dimensões:** stat_date, city_name, brand_name, shop_id, shop_name, hh (hora), bd_user_name, segmentation.
- **Métricas:** order_cnt, Horas online, Contagem distint... (nome cortado), Média pedidos / ... (nome cortado), shop_online_dura... (dois campos, nomes cortados), status_online, Share segmentaç... (nome cortado).

**O que não tem:** grupo, tier, manager, lojas planejadas, effective online, GMV, ticket médio, cancelamento, bad review, promoção.

### 6.3 Problemas de qualidade na base (limpeza necessária)

Métricas duplicadas ou ambíguas que precisam de uma versão oficial:
- Reliability: % Reliability, reliability_ajustado, % Reliability On.
- Contagem de lojas: Shop Count, Count distinct Shop id, contagem distinta shopid, Total Stores.
- RTBO: Count RTBO, Count IDs RTBO.
- Lojas Planejadas: v1 e v2.
- %O60 aparece duas vezes (% O60 e %O60).
- Ticket: AOV e Ticket_medio.
- Cancelamento B-duty: cancelled_orders_bduty e canceled_orders_bduty_SUM.
- Tempo aberto: versões normal e ajustada.
- Marca: marca, brand_name, brand_name_ops.
- Métrica chamada "teste".
- Complete Orders Zazu configurado como texto (Abc), e não número.

Proposta: definir uma versão oficial por métrica, documentar a definição e esconder as demais.

---

## 7. Princípios de design da nova dashboard

1. **Organizar por pergunta do usuário, não por base de dados.**
2. **Hierarquia padrão grupo → marca → shop ID** em tabela única expansível.
3. **Filtros padronizados** em todas as abas: grupo, marca, shop ID, tier, cidade, manager, BD, ka_type (adaptar à base disponível).
4. **Comparações justas:** semana fechada vs. semana fechada; mês corrente vs. mesmo número de dias do mês anterior; D0 até a hora X vs. mesmo dia da semana anterior até a hora X.
5. **Nunca somar percentuais** em subtotais; recalcular a razão.
6. **Nomes legíveis** em vez de nomes técnicos de campo.
7. **Uma definição oficial por KPI**, com tooltip explicando.
8. **Foco em exceção** nas visões operacionais: mostrar o que precisa de ação.
9. **Transparência:** avisar frequência de atualização e marcar estimativas como estimativas.
10. **Escala de gráficos adequada:** um gráfico por métrica quando escalas diferem; eixo que não começa em zero quando a variação é pequena.

---

## 8. Storytelling e arquitetura de abas

A dashboard segue quatro perguntas, em ordem de urgência:

1. **O que está acontecendo agora?** (D0)
2. **Como estamos indo?** (resultado / visão macro)
3. **Por que está assim?** (diagnóstico)
4. **O que fazer?** (ação)

Argumento central: o time olha muito para a meta (frente) e para o fechamento (trás); o que dá para corrigir hoje está no D0. Por isso o D0 é a porta de entrada.

### 8.1 Proposta de abas

| # | Aba | Camada | Substitui / absorve | Base |
|---|---|---|---|---|
| 1 | **Agora (D0)** | Agora | Acomp. D-0 Novas Cidades, parte do Daily Eff. On | D0_Real_Time (+ Controle Interno na fase 2) |
| 2 | **Effective Online** | Agora / Ação | Daily Eff. On | Controle Interno + D0 |
| 3 | **Visão Brasil (Resultado)** | Como estamos | Orders Overview, Overview, Performance, Pedidos Completos, Conversion Rate | Controle Interno |
| 4 | **Promoção e Itens** | Diagnóstico / Ação | Nova | Controle Interno + base de itens (nova) + Star |
| 5 | **Diagnóstico Operacional** | Diagnóstico | Cancelamentos, Bad Review, Logística | Bases de cancelamento e bad review + Controle Interno |
| 6 | **RTBO** | Ação | RTBO | Controle Interno |
| 7 | **Leads** | Ação | Leads | Controle Interno + Gatarran |
| 8 | **Self-Service** | Suporte | Self-Service | Database |

**Sai do menu:** Wrong Item, Rascunho, Funnel Counties Launch August, Overview (All segments).
**Validar com o time antes de decidir:** Daily Meeting, Weekly Meeting, Touchpoint Managers.

### 8.2 Resumo de conteúdo das abas 2, 4 a 8

**Effective Online**
- Funil signed → RTBO → online → effective online por grupo, marca e loja.
- Contagem de lojas offline por marca.
- Valor perdido estimado por loja offline: média de pedidos diários da loja quando estava online × ticket médio. Usar o histórico da própria loja, não a média da marca.

**Promoção e Itens**
- Com a base atual: promo coverage, % pedidos promocionados, special dish, burn e burn por prato, desconto, pic coverage, itens disponíveis.
- Dependem de base nova: top itens vendidos com preço, performance por item, resultado de campanha (Promotion Item do Painel + Star).

**Diagnóstico Operacional**
- Cancelamento: só visão por shop ID, com motivo e detalhe. Visão por marca sai.
- Bad review: só a última base, com motivos. Saem as duas primeiras e % grupo / % shop.
- Logística: reliability, O10, O60, tempo aberto vs. programado.
- Futuro: cancelamento e bad review por item.

**RTBO**
- Tabela única de tasks (menu, avatar, horário, preparo, storefront, categoria, telefone, banco, dine in) com hierarquia grupo → marca → shop ID.

**Leads**
- Lista com shop ID, nome, CNPJ, status de contrato, data de assinatura, BD, endereço e telefone (já existem na base). Complementar com o Gatarran.

**Self-Service**
- Manter Database. Remover JBP. Pitchbook Template depende de entender por que saiu do ar.

---

## 9. Especificação detalhada: Aba "Agora (D0)"

**Pergunta que responde:** o que está dando errado hoje e onde preciso agir antes do fim do dia?

**Princípios específicos**
- Foco em exceção.
- Aviso fixo no topo: "Dados atualizados a cada 2h · Última atualização: hh:mm".
- Comparação justa até a mesma hora.
- Escopo: todas as lojas KA; filtro opcional de cidades lançadas recentemente (county_launch_date).
- Filtros: cidade, marca, BD, segmentação.

### 9.1 Fase 1 (só com D0_Real_Time)

**Visão 1: Status agora (cards)**
Lojas monitoradas, lojas online, **lojas offline** (destaque), % online, pedidos do dia até agora, **pedidos perdidos estimados** (destaque).

**Visão 2: Pedidos acumulados por hora (linha)**
Hoje vs. mesmo dia da semana passada, eixo X em horas. Depende de stat_date guardar histórico.

**Visão 3: % de lojas online por hora (mapa de calor)**
Marcas nas linhas, horas nas colunas, cor = % online. Mostra quem abriu tarde, fechou cedo ou caiu no pico.

**Visão 4: Lojas offline agora (tabela)**
Marca → shop ID, ordenada por pedidos perdidos. Colunas: marca, loja, shop ID, cidade, BD, horas online hoje, pedidos hoje, média de pedidos por hora, pedidos perdidos estimados.

**Visão 5: Gap por BD (tabela ou barras)**
Por BD: lojas na carteira, lojas offline, % online, pedidos perdidos.

### 9.2 Fase 2 (depende de cruzar bases ou incluir campos)

- **Visão 6: Valor perdido em R$** = pedidos perdidos × ticket médio da loja (Controle Interno, D-1).
- **Visão 7: Effective online vs. planejado**, até o nível grupo.
- **Visão 8: Alertas de qualidade do dia:** cancelamentos B-duty e bad review de hoje vs. média das últimas quatro semanas.
- **Visão 9: Lojas que perderam promoção:** promo ativa ontem e sem promo hoje.

Caminhos para a fase 2: (a) cruzar D0_Real_Time com Controle Interno por shop_id usando D-1 como referência para grupo, tier, manager, ticket médio e lojas planejadas; (b) pedir ao time de dados a inclusão de grupo, GMV, cancelamento B-duty e promoção ativa na D0_Real_Time.

### 9.3 Construção dos cards de status (Visão 1)

Pseudocódigo; a sintaxe exata pode variar no Data E. Premissa: uma linha por loja por hora, com status_online (1/0) e order_cnt (pedidos da hora).

**Configuração comum:** card de indicador; filtro stat_date = hoje via data relativa ("Today"); filtros da aba aplicados a todos.

**Ponto crítico:** os cards de status devem olhar só a **última hora disponível**. Se o Data E não filtrar dinamicamente o hh máximo, pedir ao time de dados uma flag `is_last_hour = 1`.

| Card | Lógica | Filtros |
|---|---|---|
| Lojas monitoradas | `COUNT_DISTINCT(shop_id)` | stat_date = hoje |
| Lojas online | `SUM(status_online)` | stat_date = hoje, hh = última hora |
| Lojas offline | `COUNT_DISTINCT(shop_id) - SUM(status_online)` (vermelho) | stat_date = hoje, hh = última hora |
| % online | `SUM(status_online) / COUNT_DISTINCT(shop_id)` (cor condicional, limites a definir) | stat_date = hoje, hh = última hora |
| Pedidos do dia | `SUM(order_cnt)`; secundário: variação vs. mesmo dia da semana anterior até a mesma hora | stat_date = hoje, sem filtro de hora |
| Pedidos perdidos estimados | Por linha: `IF status_online = 0 THEN média_pedidos_da_loja_naquela_hora ELSE 0`; card = soma | stat_date = hoje |

**Sobre pedidos perdidos:** calcular hora a hora desconta automaticamente as horas em que a loja normalmente está fechada (média próxima de zero). A métrica "Média pedidos / ..." precisa ser a média histórica da loja por hora (idealmente mesmo dia da semana, últimas quatro semanas). Se não for, versão simplificada: `média_pedidos_por_hora_da_loja × horas offline no horário de operação`. Sempre exibir legenda "Estimativa com base na média histórica da loja".

---

## 10. Especificação: Aba "Visão Brasil" (macro)

**Pergunta que responde:** como estamos indo nos principais KPIs, no Brasil e por recorte?

Granularidade padrão semanal, com seletor mensal para fechamento. Base: KA Controle Interno.

### 10.1 KPIs (cerca de 12)

- **Rollout:** signed, RTBO, online, effective online, % effective online vs. signed.
- **Pedidos:** pedidos completos, GMV, ticket médio, pedidos por loja, share KA.
- **Qualidade:** % B-cancel rate, % bad review, reliability.
- **Promoção:** promo coverage, % pedidos promocionados, % burn.

### 10.2 Visões

1. **Scorecard de KPIs:** card por KPI com valor da semana, variação vs. semana anterior, variação vs. mesmo período do mês anterior e sparkline de oito semanas.
2. **Tendência semanal:** linhas das últimas 12 semanas para pedidos, GMV, effective online, B-cancel e bad review. Um gráfico por métrica, escala adequada.
3. **Quem puxou a variação:** cascata com a contribuição de cada grupo para a variação de pedidos na semana.
4. **Brasil por cidade:** tabela cidades × KPIs (pedidos, share KA, % effective online, B-cancel, bad review) com formatação condicional.
5. **Brasil por tier e grupo:** mesma lógica com hierarquia tier → grupo → marca.
6. **Funil de rollout:** signed → RTBO → online → effective online, total e por tier.

### 10.3 Cuidados

- Períodos comparáveis.
- Uma definição oficial por KPI com tooltip.
- Padrão semanal com opção mensal.
- **Em aberto:** trazer metas (realizado vs. meta) para essa aba ou manter metas só no Painel de KA.

---

## 11. Lacunas de dados e dependências técnicas

| Lacuna | Impacto | Caminho |
|---|---|---|
| Nível de item (ID, nome, preço) | Sem top itens, cancelamento e bad review por item | Nova base de itens / Growth / Star |
| Investimento B2B e B2C separado | Visão de investimento incompleta | Integrar Star |
| Itens vendidos (Growth) | Assistentes puxam manualmente | Integrar Star / Growth |
| Tempo real de preparo e entrega | Sem visão de logística real | Base de logística (validar com KA) |
| Motivos de cancelamento e bad review | Estão em bases próprias | Manter bases atuais, simplificadas |
| Frequência real do D0 | Define o que é viável em D0 | Confirmar com time de dados |
| Campos faltantes na D0_Real_Time | Fase 2 da aba Agora | Cruzar com Controle Interno ou incluir campos |
| Flag de última hora | Cards de status | Pedir `is_last_hour` se necessário |
| Dados do Gatarran | Aba Leads completa | Mapear |
| Visões do Portal do Cliente | Possível inclusão | Mapear |

---

## 12. Pendências e questões em aberto

**Ações**
- Receber do Andrey o exemplo de análise e a dashboard de KPIs do time comercial.
- Entrevistar Alexandre Teixeira e Vinicius Neves.
- Entender por que o Pitchbook Template saiu do ar.
- Validar a base de logística com o time de KA.
- Validar com o time de dados: integração do Star e Growth, viabilidade de D0 em todos os pilares, frequência real de atualização.
- Mapear Gatarran e Portal do Cliente.
- Entender por que Growth não está no Data E.
- Validar com o time quem usa Daily Meeting, Weekly Meeting e Touchpoint Managers.
- Fazer a limpeza de métricas duplicadas (seção 6.3).
- Investigar a divergência de Signed/RTBO entre Overview e RTBO.

**Perguntas abertas**
- D0_Real_Time tem uma linha por loja por hora?
- order_cnt é da hora ou acumulado no dia?
- Nomes completos e definições das métricas cortadas da D0_Real_Time e significado de segmentation.
- O Data E permite juntar duas bases (D0 + Controle Interno)?
- O Data E tem filtro dinâmico de hora máxima?
- Promo coverage é diário por loja?
- Qual versão de Lojas Planejadas é a oficial?
- Critérios de gap (ex.: a partir de quanto um cancelamento é "acima do normal"; limites de % online).
- Metas na Visão Brasil ou só no Painel de KA?
- Papel do Data E vs. Painel de KA.
- Confirmar definições do glossário marcadas como "a confirmar".

---

## 13. Instruções para a IA que usar este contexto

1. **Idioma:** responder em português do Brasil.
2. **Não inventar campos.** Usar apenas os campos listados na seção 6. Se uma visão precisar de um campo inexistente, sinalizar como lacuna e sugerir o caminho (seção 11).
3. **Respeitar os princípios de design** (seção 7) em toda proposta de visão.
4. **Seguir a arquitetura de abas** (seção 8) e o storytelling de quatro camadas, salvo decisão contrária do usuário.
5. **Usar sempre a versão oficial das métricas** quando definida; enquanto não houver, apontar a duplicidade.
6. **Para cada visão especificada**, informar: pergunta que responde, tipo de gráfico, dimensões, métricas, campos calculados (pseudocódigo), filtros, ordenação, formatação condicional e dependências.
7. **Marcar estimativas** como estimativas e avisar a frequência de atualização em visões D0.
8. **Tratar itens "a confirmar"** como hipóteses, não como fatos.
9. **Priorizar o que as entrevistas pediram:** visão por item, D0, effective online com valor perdido, promoção, detalhamentos por shop ID.
10. **Quando houver dúvida de negócio**, perguntar ao usuário em vez de assumir.
