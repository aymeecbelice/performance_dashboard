# 07 · Decisões e pendências

> Registro vivo. Ao decidir algo com o usuário, adicione uma linha em **Decisões** com data. Itens em **Perguntas abertas** são hipóteses: não trate como fato.

## Decisões

| Data | Decisão | Motivo |
|---|---|---|
| 17/11/2026 | Primeira aba construída = **Visão Geral Brasil**, combinando bloco "Agora" (D0) e "Como estamos" (semanal). | Pedido do usuário: visão geral dos principais KPIs com filtros; mantém o D0 como porta de entrada. |
| 17/11/2026 | Formato final = **HTML autocontido**, sem bibliotecas externas, dados via `window.DASH_DATA`. | Abrir sem VPN/internet; IA interna só precisa gerar o JSON. |
| 17/11/2026 | Filtros padrão: Gerência, BD, Grupo, Marca, Tier, Cidade, Segmento, em cascata. | Pedido do usuário + princípio 3. |
| 17/11/2026 | "% online" exibido de duas formas: **vs base de leads** (card principal) e **vs lançadas** (apoio e tabelas). | Usuário pediu vs leads; vs lançadas mede disciplina operacional. |
| 17/11/2026 | "Offline agora" = lançadas − online (não inclui nunca lançadas). | Evita misturar problema de rollout com problema operacional. |
| 17/11/2026 | Pedidos perdidos = média histórica por hora (mesmo dia da semana, 4 semanas) nas horas offline. | Spec original (seção 9.3 do contexto). |
| 17/11/2026 | Cancelamento no D0 aparece com selo "campo pendente". | D0_Real_Time não tem o campo; transparência. |
| 17/11/2026 | Metas **não** entram na v0.1. | Questão em aberto (Painel de KA). |
| 17/11/2026 | **Aba 1 redefinida** como Visão Geral Brasil **semanal**: scorecard (Rollout, Pedidos, Qualidade, Promoção) com valor da semana, Δ vs semana anterior e Δ vs mês anterior; tendência 12 semanas; tabela Brasil × cidade. A v0.1 virou a aba 2, Agora (D0). | Pedido do usuário, a partir do Overview atual do Data E. |
| 17/11/2026 | Identidade visual 99Food (amarelo `#FFD400`, preto, branco) em todas as abas. | Pedido do usuário. |
| 17/11/2026 | "Δ vs mês anterior" = semana S vs semana S−4. | Compara semanas completas, sem dias parciais. |
| 17/11/2026 | Visão Geral sem filtro de Shop ID e County; dado agregado por marca × cidade × BD × semana. | Mantém o arquivo leve; detalhe por loja fica nas abas de detalhe. *Validar com o time.* |
| 17/11/2026 | Novas ideias incluídas com selo "nova ideia": destaques automáticos, contribuição por grupo, funil de tráfego com nomes legíveis e P1/P2. | Liberdade dada pelo usuário; aguardam aprovação. |
| 17/11/2026 | Limites de % B-cancel unificados nas duas abas: ≤ 1,2% ok, até 2% atenção. | Overview atual mostra B-cancel ~1,07%; o limite antigo (2–4%) não alertava nada. |
| 17/11/2026 | **Aba Agora (D0) usa só campos da D0_Real_Time** (lista oficial no doc 03). O que depende de outra base virou "Fase 2". | Pedido do usuário: nem tudo estará disponível para conectar. |
| 17/11/2026 | D0: comparação sempre com **D-7 até a mesma hora fechada**; "Daily MoM" abandonado. | O MoM atual compara dia parcial com dia cheio (−60% falso). |
| 17/11/2026 | D0: hora em andamento aparece como ponto vazado e fica fora das comparações. | A última hora da base é parcial e gera queda falsa nos gráficos. |
| 17/11/2026 | D0: "offline" = **lojas que caíram** (online em D-7 na mesma hora e offline agora), sem depender de base de leads. | É o que dá para medir só com a D0. |
| 17/11/2026 | D0: pedidos perdidos estimados com o próprio D-7 da loja. | Histórico de 4 semanas ainda não confirmado. |
| 17/11/2026 | D0: detalhe por loja só para ka + cka; demais segmentos só agregados por cidade. | Tamanho do arquivo (115 mil+ lojas online/dia). |
| 17/11/2026 | **Share KA = só o segmento `ka`** (numerador), nas duas abas. Total de todos os segmentos no denominador. | Decisão do usuário. |
| 17/11/2026 | **Aba RTBO v0.1** com os campos da aba RTBO atual (Controle Interno, último dia, só signed): foco em pendentes, task que trava, tempo desde a assinatura, tabela Grupo → Marca → Loja e export CSV. | Pedido do usuário; transformar a aba em lista de ação. |
| 17/11/2026 | RTBO: "Prontas e não abriram" = RTBO com `is_online = 0` no último dia, até decidirem Lojas Planejadas v1/v2. | Regra possível com os campos atuais. |
| 18/11/2026 | **Self-Service v0.1 mantém as 4 visões atuais, inclusive o Estudo JBP** (revoga a ideia inicial de remover o JBP). Mudanças só de forma: visual, CSV, paginação, total recalculado, avisos. | Pedido do usuário: "sem alterar muito". |
| 07/12/2026 | **v1.0 da dash principal** com as mudanças das reuniões de 18/11 e 24/11: granularidade Ano/Mês/Semana/Dia (Hoje e Ontem)/Período livre; deltas seguem a granularidade (livre sem delta); semana equivalente do mês anterior; scorecard sem gráficos e com leads, conversões, O10, O60 e pedidos promocionados; ticket médio removido; % Eff. online vs **RTBO**; tabela Brasil → Estado → Cidade → County (ou batch) com reliability, gerente e batch; filtros de tier, shop ID, county, Zazu, KA descentralizado e is_open; pop-ups de detratoras com CSV. | Reuniões de 18/11 e 24/11. |
| 07/12/2026 | Abas: **V1** = Visão Brasil, Gerência, Grupo/Marca · **V2** = Promoção, Cancelamentos (motivos), Agora (D0). **RTBO removida**. **Self-Service = só link** para o Data E. Tudo da dash principal num arquivo só (`visao_geral_brasil.html`), com `CFG.SHOW_V2_TABS`. | Reunião de 24/11; apresentação da V1 em 07/12. |
| 07/12/2026 | Regras de detratoras: B-cancel > 2%, Bad review > 3%, O10 > 7%, 10+ pedidos em todos, top 10 por impacto; Effective Online: reliability < 80% com 10+ pedidos nas últimas 4 semanas, ordenado por reliability e depois pedidos; lista de nunca conectaram. | Reunião de 24/11. |
| 08/12/2026 | **v1.1 (reunião 08/12):** Segmento sai dos filtros. Funil de rollout ganha **Stable** (15h+ online e 3+ pedidos no período) e, na frente de cada barra, conversão vs Leads e vs etapa anterior (Online, Effective e Stable vs RTBO); cards de conversão abaixo do funil saem. Linha Rollout sai do scorecard; Pedidos, Qualidade e Promoção ficam lado a lado sem espaço vazio. Tendência com filtro de tempo próprio (padrão 13 semanas), todos os gráficos visíveis, sem rollout, visual novo. Listas baixam em **Excel com Shop ID em texto**. **O60 com o mesmo limite do O10 (7%)**. Contribuição de pedidos: positivo verde, negativo vermelho. | Reunião de 08/12. |
| 08/12/2026 | **Gerência** sem scorecard (redundante com o filtro de gerência na Visão Brasil): destaques comparando gerências, comparativo de carteiras com lojas que pedem ação, tabela de **Rollout** e tabela **Operacional**. **Grupo/Marca**: só as duas tabelas, Tier → Grupo → Marca → Loja. % Eff. on vs RTBO sai da tabela operacional e vai para a de rollout. Formatação condicional padronizada (chip amarelo/vermelho). | Reunião de 08/12. |
| 08/12/2026 | **Cancelamentos entra na V1**; **Promoção e Agora (D0) vão para a V2** (fora do menu, `CFG.SHOW_V2_TABS = false`). Tabela de cancelamentos em cascata Grupo → Marca, só cancelados B-duty e quantidade por motivo + motivo principal (sem pedidos e sem %); soma dos motivos = cancelados B-duty; top 10 detratoras sai. Dados de motivo: base no nível pedido, filtrar `duty_responsability = B-duty` e somar. Cards ocupam a largura toda em todas as abas. | Reunião de 08/12. || 18/11/2026 | Menu mostra **só as abas prontas** (Visão Geral Brasil, Agora (D0), RTBO, Self-Service); as futuras saem do menu até serem construídas. | Apresentar ao time uma primeira versão completa. |
| 18/11/2026 | **Achado:** no Data E, "Promo coverage" (Playbook) = promo orders ÷ complete orders, a mesma conta que a Visão Geral chama de "% pedidos promocionados". | Conferido nos prints (29/34 = 85,3%; 377/384 = 98,2%). Ver pergunta 27. |

## Perguntas abertas (validar com time de KA / dados)

**Dados**
1. ~~D0_Real_Time tem uma linha por loja por hora?~~ **Sim** (prints de 17/11).
2. ~~`order_cnt` é da hora ou acumulado no dia?~~ **Da hora.**
2a. ~~Quais segmentos contam como KA no Share KA?~~ **Só `ka`** (decidido 17/11).
2b. A D0 tem linhas com `status_online = 0` ou só lojas online?
2c. Quantos dias de histórico a D0 guarda? (≥ 28 dias permite média de 4 semanas para perdidos)
3. Nome completo e definição dos campos cortados da D0 (`Média pedidos / ...`, `shop_online_dura...`, `Share segmentaç...`) e significado de `segmentation` (= `ka_type`?).
4. A D0 guarda histórico (`stat_date` de dias anteriores) para comparação e média de 4 semanas?
5. É possível incluir `cancelled_orders_bduty` (e grupo, tier, manager) na D0?
6. Base de leads: a Controle Interno já tem lojas não assinadas ou só o Gatarran?
7. Qual campo de BD é o oficial: `bd_user_name`, `bd` ou `bd_usuario_ka`?

**Definições**
8. Denominador oficial de `% B-cancel rate`.
9. Critério de effective online e regra semanal (último dia vs. maioria dos dias).
10. Lojas Planejadas: v1 ou v2? (Entra em "% online vs planejado" numa próxima versão.)
11. Divergência de Signed entre Overview (17.489) e RTBO (23.630) no Data E.
12. Limites de cor (% online, % B-cancel): os provisórios são razoáveis?

**Visão Geral (novas)**
16. Regra semanal das contagens de rollout: fotografia de domingo ou "pelo menos um dia na semana"?
17. Fonte do total de pedidos da plataforma por cidade (denominador do Share KA).
18. Denominador de % Bad review; definição de Promo coverage, % pedidos promocionados (`special_dish_ord_num` ou "# Promo Orders") e % Burn.
19. Campo de culinária (`main_category_opencheck`?).
20. Usuários do funil de tráfego: existe versão semanal deduplicada?
21. Shop ID e County precisam mesmo estar na Visão Geral?

**RTBO (novas)**
22. Avatar = `is_opencheck_set_head_diagram`? Dine In = `is_opencheck_set_delivery_type`?
23. Denominador dos % de task nos cards do Data E (signed ou RTBO)?
24. O RTBO depende de algo além das 9 tasks? (explicaria pendentes com todas as tasks OK)
25. `is_opencheck_set_item` e `is_opencheck_set_payment_method` entram no RTBO?
26. Existe data em que a loja virou RTBO (`first_ready_online_date`?) para medir tempo até RTBO?

**Self-Service (novas)**
27. **Promo coverage:** o nome fica com qual conta? (a) promo orders ÷ complete orders, como no Data E, e a Visão Geral passa a chamar a outra de "% lojas com promoção"; ou (b) o contrário. Hoje a Visão Geral mostra as duas com nomes diferentes do Data E.
28. Lista completa de colunas de Database, Playbook e Framework (cortadas nos prints).
29. "Contagem shop ids" do JBP: lojas do recorte ou só lojas com pedido?

**Reuniões 18/11 e 24/11 (novas)**
30. ~~O que é "stable"?~~ Respondido em 08/12 (ver 39).
31. Effective Online: mínimo de **5 ou 10** pedidos? (usamos 10)
32. ~~Limite de O60~~ **Mesmo do O10: 7%** (08/12).
33. Enviar o **HTML da D0** que já foi para o time (base da nova aba Agora).
34. **Link do Self-Service** no Data E.
35. Campo de **estado (UF)** e nomes dos **batches** de lançamento.
36. Base e campos de **motivos de cancelamento**.
37. **Volume em produção**: loja × dia não cabe num HTML (doc 06, seção A). Escolher entre HTML recortado por pedido, pré-agregação mensal ou consulta em servidor.
38. Data de apresentação da V1: "dia 07" assumido como **07/12/2026**.

**Reunião 08/12 (novas)**
39. ~~O que é "stable"?~~ **Respondido em 08/12:** 15h+ online e 3+ pedidos no período. Confirmar: como é soma do período, numa semana o Stable pode passar de Lojas online (fotografia do último dia). Deve ser subconjunto das lojas online?
40. Campo de **minutos online por loja e dia** na Controle Interno (para o Stable).
41. Tendência: a anotação dizia "fixo mostrando os últimos 3 dias"; entendido como **últimos 3 meses (13 semanas)**, com opção de 30 dias e 12 meses. Confirmar.
**Produto**
13. Metas (realizado vs. meta) entram na Visão Geral ou ficam só no Painel de KA?
14. Daily Meeting, Weekly Meeting e Touchpoint Managers: alguém usa?
15. Onde o HTML será hospedado/distribuído e com que frequência será regerado (a cada 2h, junto com a D0?).

## Lacunas de dados

| Lacuna | Impacto | Caminho |
|---|---|---|
| Cancelamento no D0 | card de cancelamento sem dado real | incluir campo na D0 |
| Atributos de time/grupo na D0 | filtros Gerência/Grupo/Tier no D0 | join com Controle Interno (D-1) |
| Média histórica por hora | pedidos perdidos | calcular a partir do histórico da D0 |
| Base de leads completa | % online vs leads, funil | Gatarran |
| Nível item | aba Promoção e Itens | nova base / Star / Growth |

| 30/12/2026 | **Limite medido dos HTMLs autocontidos:** o gerador controla o JSON final por bytes: até 25 MB publica; 25–40 MB exige revisão explícita; acima de 40 MB bloqueia. A dash principal começa com 90 dias e uma gerência por arquivo. No teste sintético, 5 mil lojas × 90 dias chegou a 43,16 MB e 357 MB de RSS adicional; Agora (D0) com 25 mil lojas ficou em 14,23 MB; Self-Service com 25 mil × 11 períodos ficou em 17,62 MB. | Teste reproduzível em `pipeline_ka/reports/capacity_report.md`. |

## Histórico de versões

| Versão | Data | O que mudou |
|---|---|---|
| v0.1 | 17/11/2026 | Visão Geral Brasil com dados fictícios: cards D0, pedidos por hora, funil, gap por BD e cidade, tabela hierárquica, 3 tendências semanais. |
| **v1.1** | 08/12/2026 | Abas V1: Brasil, Gerência, Grupo/Marca, Cancelamentos (Promoção e D0 na V2). Funil com Stable e conversões, scorecard em 3 pilares lado a lado, tendência com filtro próprio, tabelas Rollout + Operacional, gerência comparando carteiras, cancelamentos em cascata, export Excel com Shop ID em texto, O60 = 7%. |
| v1.0 | 07/12/2026 | Dash principal com 5 abas (V1: Brasil, Gerência, Grupo/Marca · V2: Promoção, Cancelamentos), 5 granularidades, detratoras, novos filtros. RTBO e Self-Service saem do menu. |
| Self-Service v0.1 | 18/11/2026 | Database, Estudo JBP, Playbook Marcas e Framework KA no padrão 99Food, com CSV, paginação, totais e avisos. |
| RTBO v0.1 | 17/11/2026 | Aba RTBO: destaques, 7 cards, pendentes por task, tempo pendente, tabela Grupo → Marca → Loja com 9 tasks e pic coverage, prontas que não abriram, export CSV. |
| D0 v0.2 | 17/11/2026 | Aba Agora (D0) refeita só com campos da D0: destaques, 7 cards, 3 gráficos por hora vs D-7, cidade, mapa de calor por marca, marca → loja, segmentação. |
| v0.2 | 17/11/2026 | Nova Visão Geral Brasil semanal (15 KPIs em 4 blocos, tendência, cidades, contribuição por grupo, funil de tráfego, destaques). v0.1 vira a aba Agora (D0). Identidade 99Food nas duas abas. |
