# 03 · Bases de dados e campos

> Lista transcrita de prints do Data E; pode estar incompleta. **Não inventar campos.** Se precisar de um campo que não está aqui, confirme na base antes de usar e, se não existir, registre como lacuna no doc 07.

## Bases

| Base | Granularidade | Atualização | Uso nesta dash |
|---|---|---|---|
| **KA Controle Interno** | 1 linha por loja por dia (aparente) | D-1 | Hierarquia, time, funil de rollout, semanal, ticket médio, cancelamento. |
| **D0_Real_Time** | **1 linha por loja por hora** (confirmado nos prints de 17/11) · todos os segmentos · guarda histórico de dias anteriores | a cada 2h | Aba Agora (D0) inteira. |
| **Gatarran** | lista de leads | a mapear | Base de leads completa (shop ID, nome, CNPJ). |
| Bases de cancelamento e bad review | por pedido / shop ID | a mapear | Diagnóstico Operacional (próximas abas). |
| Star / Growth | investimento e itens vendidos | manual hoje | Promoção e Itens (próximas abas). |

## Mapa dos filtros padrão

| Filtro na tela | KA Controle Interno | D0_Real_Time | Observação |
|---|---|---|---|
| Gerência | `manager` | — | D0 não tem; trazer via join por `shop_id`. |
| BD | `bd_user_name` | `bd_user_name` | Usar `bd_user_name` (há também `bd`, `bd_usuario_ka`; confirmar qual é oficial). |
| Grupo | `grupo` | — | Join por `shop_id`. |
| Marca | `brand_name` | `brand_name` | Não usar `marca` nem `brand_name_ops` (duplicatas). |
| Tier | `tier` | — | Join por `shop_id`. |
| Cidade | `city_name` | `city_name` | — |
| Segmento | `ka_type` | `segmentation` (?) | Confirmar se `segmentation` = `ka_type`. |
| Culinária | `main_category_opencheck` (?) | — | No Overview atual aparece como "Culinary". Confirmar o campo. |
| Shop ID | `shop_id` | `shop_id` | Só nas abas de detalhe (D0, Effective Online). A Visão Geral é agregada por marca × cidade. |
| County | `county_name` | — | Fora da Visão Geral na v0.2; candidato a drill-down da tabela por cidade. |
| Semana / Data | `date_ref` | `stat_date` | Visão Geral: seletor de semana fechada. D0: sempre hoje. |

**Regra do join D0 ↔ Controle Interno:** `D0_Real_Time.shop_id = Controle_Interno.shop_id` usando a **última data disponível (D-1)** da Controle Interno para os atributos (grupo, tier, manager, ticket médio, status de rollout).

## Campos usados

### Dash principal v1.0 · campos novos (07/12/2026)
| Campo | Uso | Status |
|---|---|---|
| `orders_o10`, `orders_o60` | % O10 e % O60 (qualidade, detratoras) | existem na base |
| `is_zazu` / `Cluster Zazu` | filtro "Só Zazu" | existem na base |
| `ka_descentralizado` | filtro KA descentralizado | existe na base |
| `is_open` | filtro "Cidade lançada" (padrão = 1) | existe na base |
| `county_launch_date` | **Batch de lançamento** (agrupa cidades por data de lançamento) | existe; nome dos lotes a confirmar |
| `first_online_time` | "nunca conectaram" (nulo = nunca ficou online) | existe na base |
| `signed_local_time`, data de RTBO | contagens de rollout no fim do período | data de RTBO a confirmar (`first_ready_online_date`?) |
| **estado (UF)** | hierarquia Brasil → Estado → Cidade | **não existe**: de-para cidade → UF |
| **motivo de cancelamento** | aba Cancelamentos | base própria, **nível pedido**: filtrar `duty_responsability = B-duty` (só o que for B-duty) e somar por loja × dia × motivo. Nomes exatos a confirmar |
| **minutos online por dia** | Stable (15h+ online e 3+ pedidos no período) | a confirmar na Controle Interno; na D0 existe `shop_online_duration_min` |
| promoção ativa por loja/dia | Promo coverage, perderam promoção | a confirmar |

### Visão Geral Brasil (v0.2, histórico) · KA Controle Interno
| Campo | Uso |
|---|---|
| `grupo`, `brand_name`, `tier`, `ka_type`, `city_name`, `manager`, `bd_user_name` | Filtros e chaves |
| `main_category_opencheck` | Filtro Culinária (*confirmar se é o campo de culinária*) |
| `date_ref` | Semana fechada |
| `is_didi_sign`, `is_didi_rtbo`, `is_online`, `is_effective_online` | Rollout (fotografia do domingo) |
| `complete_orders`, `gmv` | Pedidos, ticket médio, pedidos por loja |
| `cancelled_orders_bduty`, `bad_rating_order_cnt_b` | Qualidade |
| `real_open_mins`, `set_duration_mins` | Reliability (até decidir a versão oficial) |
| `r_burn`, `special_dish_ord_num`, `Promo coverage` | Promoção (definições a confirmar) |
| `shop_exp_user_cnt_app`, `shop_enter_user_cnt_app`, `item2cart_user_cnt_app`, `click_pay_user_cnt_app`, `pay_success_user_cnt_app`, `complete_order_user_cnt_app` | Funil de tráfego |
| **(fora da base)** pedidos totais da plataforma por cidade | Denominador do Share KA: **fonte a confirmar** |

### RTBO (v0.1) · KA Controle Interno (último `date_ref`, só `is_didi_sign = 1`)
| Campo | Uso |
|---|---|
| `shop_id`, `shop_name`, `grupo`, `brand_name`, `tier`, `city_name`, `county_name`, `manager`, `bd_user_name`, `main_category_opencheck` | Filtros, hierarquia, busca |
| `is_didi_sign`, `is_didi_rtbo`, `is_online` | Signed, RTBO, prontas que não abriram |
| `signed_local_time` | Dias desde a assinatura |
| `is_opencheck_set_menu_task`, `_head_diagram` (Avatar?), `_open_time`, `_mealprep_time`, `_storefront_photo`, `_category`, `_phone`, `_bank_card`, `_delivery_type` (Dine In?) | 9 tasks (1 = concluída, 0 = pendente, nulo = sem dado) |
| `available_item_num`, `available_pic_item_num` | Pic coverage |
| Não usados ainda: `is_opencheck_set_item`, `is_opencheck_set_payment_method`, `Lojas Planejadas`/`v2`, `first_ready_online_date` | Ver pendências da spec 04c |

### Agora (D0) · D0_Real_Time — **lista oficial de campos** (prints de 17/11/2026)

A aba Agora (D0) usa **somente** estes campos. Qualquer outro é fase 2.

| Campo | Tipo | O que é | Uso |
|---|---|---|---|
| `stat_date` | data | dia | hoje e D-7; histórico para os últimos 8 dias |
| `hh` | texto/inteiro "00"–"23" | hora | eixo horário; última hora = carga mais recente (pode estar incompleta) |
| `city_name` | texto (MAIÚSCULAS, sem acento) | cidade | filtro, tabela por cidade |
| `shop_id` | texto (19 dígitos) | loja | chave; busca |
| `shop_name` | texto | nome da loja | busca, tabela |
| `brand_name` | texto | marca | filtro, mapa de calor, tabela |
| `bd_user_name` | texto | BD | filtro |
| `segmentation` | texto: `ka`, `cka`, `sme-a`, `sme-b`, `other sme` | segmento | filtro, share |
| `status_online` | 0/1 | loja online naquela hora | online agora, caíram, mapa de calor |
| `shop_online_duration_min` | decimal | minutos online naquela hora (até ~60) | horas online |
| `order_cnt` (aparece como "Total orders") | inteiro | pedidos **da hora** (não acumulado) | pedidos, perdidos, médias |

**Métricas prontas no painel atual (recalcular, não reaproveitar):** `# Online` (lojas distintas online no dia), `Média pedidos / restaurante` (pedidos ÷ # Online; o total do painel soma médias, errado), `Share segmentação`, `Daily MoM` (compara dia parcial com dia cheio, não usar).

**A confirmar:** a base tem linhas com `status_online = 0` ou só linhas de lojas online? (a aba funciona nos dois casos: ausência de linha = offline); quantos dias de histórico a D0 guarda; `segmentation` = `ka_type` da Controle Interno?

## Campos duplicados: qual usar

| Tema | Usar | Evitar |
|---|---|---|
| Contagem de lojas | `COUNT(DISTINCT shop_id)` | `Shop Count`, `Total Stores`, `Count distinct Shop id`, `contagem distinta shopid` |
| RTBO | `is_didi_rtbo` | `Count RTBO`, `Count IDs RTBO` |
| Marca | `brand_name` | `marca`, `brand_name_ops` |
| Cancelamento B-duty | `cancelled_orders_bduty` | `canceled_orders_bduty_SUM` |
| Ticket médio | `SUM(gmv)/SUM(complete_orders)` | `AOV`, `Ticket_medio` |
| Lojas planejadas | a decidir (v1 ou v2) | — |
| Reliability | a decidir | `% Reliability`, `reliability_ajustado`, `% Reliability On.` |
| % O60 | a decidir | `% O60`, `%O60` |
| Tempo aberto | a decidir | normal vs. `_ajustado` |
| — | — | métrica `teste`; `Complete Orders Zazu` (está como texto) |

## Campos que a D0_Real_Time não tem (fase 2 da aba Agora)

grupo, tier, manager, culinária, lojas planejadas, signed/RTBO, effective online, GMV, ticket médio, **cancelamento**, bad review, promoção, data de lançamento da cidade.
Caminhos: (a) join com Controle Interno por `shop_id` (atributos de D-1); (b) pedir ao time de dados a inclusão dos campos na D0 (necessário para cancelamento de hoje).
