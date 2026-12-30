# 02 · Dicionário oficial de KPIs

> Uma definição por KPI. Se a base tiver várias versões de uma métrica, use a indicada aqui. Status: **Oficial** (validado), **Proposta** (definida por nós; usar até ser validada) ou **Hipótese** (depende de confirmação; mostrar com ressalva).
> No HTML, as definições ficam num único lugar: o objeto `KPIS` (Visão Geral) e `DEFS` (Agora D0). Ao mudar uma definição aqui, mude lá também.

## Regras gerais de cálculo

- **Contagem de lojas** = `COUNT(DISTINCT shop_id)`. Nunca usar `Shop Count`, `Total Stores`, `contagem distinta shopid`.
- **Razões (%)** = `SUM(numerador) / SUM(denominador)` dentro do recorte. Em subtotais e totais, recalcular. **Nunca** somar nem tirar média de %.
- **Variação** de contagem/valor = `atual / anterior − 1` (em %). Variação de taxa = `taxa_atual − taxa_anterior` (em **p.p.**).
- **Divisão por zero** → "–", nunca 0%.
- **Semana** = semana fechada, segunda a domingo, rótulo `S` + número ISO (ex.: S46 = 09/11 a 15/11/2026).
- **Δ vs semana anterior** = semana S vs S−1.
- **Δ vs mês anterior** = semana S vs **S−4** (mesma posição no mês anterior). Compara sempre semanas completas.
- **D0**: "hoje até a hora H" (H = última hora fechada) vs. mesmo dia da semana anterior até H.
- **Fotografia semanal** (contagens de rollout): valor no **último dia da semana** (domingo). *Hipótese: confirmar se o time prefere "pelo menos um dia na semana".*

## Limites de cor (provisórios, iguais em todas as abas)

| KPI | OK | Atenção (!) | Crítico (▼) |
|---|---|---|---|
| % Effective online vs signed | ≥ 80% | 70–80% | < 70% |
| Lojas online hoje ÷ semana passada, por hora (mapa de calor D0) | ≥ 95% | 85–95% / 70–85% | < 70% |
| % B-cancel | ≤ 1,2% | 1,2–2% | > 2% |
| % Bad review | ≤ 2,5% | 2,5–3% | > 3% |
| Reliability | ≥ 90% | 85–90% | < 85% |

---

## A. Dash principal: Visão Brasil, Gerência, Grupo/Marca, Cancelamentos (+ Promoção na V2) (KA Controle Interno, loja × dia)

> Versão v1.1 (reuniões de 18/11, 24/11 e 08/12/2026). No HTML, tudo fica no objeto `KPIS` e em `CFG.RULES` de `visao_geral_brasil.html`.

### Granularidade e comparações (deltas)

| Granularidade | Período | Delta |
|---|---|---|
| **Ano** | ano corrente até ontem; anos fechados | vs mesmo trecho do ano anterior |
| **Mês** | meses fechados; mês corrente até ontem | mês fechado vs mês anterior; mês corrente vs os **mesmos dias** do mês anterior |
| **Semana** (seg–dom) | semanas fechadas | vs semana anterior **e** vs **semana equivalente do mês anterior** (3ª semana vs 3ª semana; a semana pertence ao mês da sua segunda-feira; se a equivalente não existir, usa a última semana do mês anterior) |
| **Dia** | **Hoje** (D0, parcial), **Ontem** e dias anteriores | vs mesmo dia da semana passada · Hoje: sem delta |
| **Período livre** | datas escolhidas | **sem delta** |

- **Hoje** só tem pedidos e status online (vêm da D0); os demais KPIs aparecem como "–". Comparação até a mesma hora fica na aba Agora (D0).
- **Tendência** (Visão Brasil) usa os KPIs de Pedidos, Qualidade e Promoção, com **filtro de tempo próprio** que não segue o período do topo: últimos 30 dias (Dia), últimas 13 semanas (Semana, padrão) ou últimos 12 meses (Mês). Segue os filtros de lojas. Δ de cada gráfico = último ponto vs ponto anterior.

### Rollout (fotografia do último dia do período; Stable = soma do período)

| KPI | Fórmula | Bom quando | Status |
|---|---|---|---|
| **Leads** | lojas na base de leads até o fim do período | sobe | Proposta |
| **Signed** | `signed_date ≤ fim` | sobe | Proposta |
| **RTBO** | `rtbo_date ≤ fim` | sobe | Proposta |
| **Lojas online** | `is_online = 1` no último dia (hoje: `status_online` D0) | sobe | Proposta |
| **Effective online** | `is_effective_online = 1` no último dia | sobe | Hipótese (critério) |
| **% Signed vs Leads** | Signed ÷ Leads | sobe | Proposta |
| **% RTBO vs Signed** | RTBO ÷ Signed (≥ 85% ok, 70–85% atenção) | sobe | Proposta |
| **% RTBO vs Leads** | RTBO ÷ Leads | sobe | Proposta |
| **% Eff. online vs RTBO** | Effective online ÷ RTBO (≥ 85% ok, 75–85% atenção). **Trocado de "vs Signed" em 24/11** | sobe | Proposta |
| **Stable** | lojas com **15h ou mais online** (soma de minutos online no período ≥ 900) **e 3 ou mais pedidos** no período selecionado (`CFG.STABLE`) | sobe | Proposta (08/12) |
| **% Online vs RTBO** | Lojas online ÷ RTBO (≥ 90% ok, 80–90% atenção) | sobe | Proposta |
| **% Stable vs RTBO** | Stable ÷ RTBO | sobe | Proposta |

**Conversões no funil (08/12):** cada etapa mostra a conversão **vs Leads** e **vs etapa anterior**; Lojas online, Effective online e Stable usam **RTBO** como etapa anterior. Δ das contagens em %, Δ das conversões em p.p.

### Pedidos

| KPI | Fórmula | Status |
|---|---|---|
| **Pedidos completos** | `SUM(complete_orders)` | Oficial |
| **Pedidos promocionados** | `SUM(promo orders)` (campo a confirmar: `special_dish_ord_num` ou o "Promo orders" do Data E) | Hipótese (campo) |
| **Pedidos por loja** | pedidos ÷ lojas com ≥ 1 pedido no período | Proposta |
| **Share KA** | pedidos do segmento `ka` ÷ pedidos totais da plataforma nas cidades do recorte | Proposta |
| ~~Ticket médio~~ | **removido** em 18/11 e 24/11 | — |

### Qualidade

| KPI | Fórmula | Limites (ok / atenção) | Status |
|---|---|---|---|
| **% B-cancel** | cancelados B-duty ÷ (completos + cancelados B-duty) | ≤ 1,2% / ≤ 2% | Hipótese (denominador) |
| **% Bad review** | `bad_rating_order_cnt_b` ÷ completos | ≤ 2,5% / ≤ 3% | Hipótese (denominador) |
| **Reliability** | `real_open_mins` ÷ `set_duration_mins` | ≥ 90% / ≥ 85% | Hipótese (versão oficial) |
| **% O10** | `orders_o10` ÷ completos (atraso > 10 min) | ≤ 5% / ≤ 7% | Proposta |
| **% O60** | `orders_o60` ÷ completos (atraso ≥ 1 h) | ≤ 5% / ≤ 7% (mesmo limite do O10, 08/12) | Proposta |

### Promoção

| KPI | Fórmula | Status |
|---|---|---|
| **Promo coverage** | dias-loja online com promoção ativa ÷ dias-loja online | Hipótese (nome; ver doc 07, pergunta 27) |
| **% Pedidos promocionados** | pedidos promocionados ÷ completos | Proposta |
| **% Burn** | `r_burn` ÷ GMV (neutro) | Hipótese |
| **Online sem promoção** | lojas online no último dia sem promoção ativa | Proposta |
| **Perderam promoção** | promoção ativa no penúltimo dia e não no último, ainda online | Proposta |

### Regras de detratoras (24/11) — `CFG.RULES`

Regra geral: **10+ pedidos** no período em todos os indicadores operacionais. Na tela: **top 10**; o botão baixa a lista completa em **Excel (.xlsx) com Shop ID em texto**.

| Lista | Critério | Ordem |
|---|---|---|
| B-cancel | % B-cancel > 2% e 10+ pedidos | nº de cancelamentos (maior impacto) |
| Bad review | % > 3% e 10+ pedidos | nº de bad reviews |
| O10 | % > 7% e 10+ pedidos | nº de pedidos O10 |
| O60 | % > 7% (**mesmo limite do O10**, decidido em 08/12) e 10+ pedidos | nº de pedidos O60 |
| **Effective Online · detratoras** | reliability < 80% e 10+ pedidos nas últimas 4 semanas | reliability (menor primeiro), depois pedidos das últimas 4 semanas |
| **Effective Online · nunca conectaram** | RTBO em cidade lançada e nunca online até o fim do período | dias desde o RTBO |

> Pendente: a reunião citou "pelo menos 5 pedidos" e também "10+ pedidos" para Effective Online. Usamos 10 (`CFG.MIN_ORDERS`).

### Cancelamentos (aba própria)
- Só cancelamentos **B-duty**: a base vem no nível pedido; filtrar `duty_responsability = B-duty` e **somar** por loja × dia × motivo.
- Cards: cancelados B-duty, % B-cancel, lojas detratoras, motivo nº 1.
- **Motivos**: cancelados por motivo e % do total (base de cancelamento com motivo; campos a mapear).
- Tabela em cascata **Grupo → Marca**: cancelados B-duty, quantidade por motivo (sem %) e motivo principal. **Soma dos motivos = cancelados B-duty** (diferença aparece como "Sem motivo").

### Funil de tráfego
Usuários por etapa (exposição → pedido) com **Δ % vs período de comparação** em cada etapa; P1, P2, P1P2, P1P4 com Δ p.p.

---

## B. Agora (D0) · somente D0_Real_Time

**Notação:** H = última hora com dado (pode estar em andamento); F = última hora **fechada** (completa). D-7 = mesmo dia da semana passada. Comparações sempre de 00h até F, nos dois dias.

| KPI | Fórmula | Comparação | Status |
|---|---|---|---|
| **Pedidos do dia** | `SUM(order_cnt) WHERE stat_date = hoje` (`order_cnt` é **da hora**) | `SUM(order_cnt)` hoje até F ÷ D-7 até F − 1 | Proposta |
| **Lojas online agora** | `COUNT(DISTINCT shop_id) WHERE stat_date = hoje AND hh = H AND status_online = 1` | mesma contagem em D-7, hh = H | Proposta |
| **Lojas online hoje** | `COUNT(DISTINCT shop_id)` com `status_online = 1` em alguma hora de hoje (= "# Online" do painel atual) | — | Oficial (igual ao Data E) |
| **Lojas que caíram** | lojas com `status_online = 1` em D-7, hh = H **e** sem `status_online = 1` hoje, hh = H | % sobre online em D-7 às H | Proposta |
| ↳ "Não abriu" / "Caiu às hh" | não abriu = nenhuma hora online hoje; caiu = última hora online hoje + 1 | — | Proposta |
| **Pedidos perdidos (≈)** | Σ por loja e hora h ≤ F: `SE online em D-7 e offline hoje ENTÃO order_cnt(D-7, h)` | — | Proposta (estimativa) |
| **Média pedidos / loja online** | pedidos do dia ÷ lojas online hoje | — | Oficial (total recalculado) |
| **Média pedidos / loja online por hora** | `order_cnt(h)` ÷ lojas online na hora h | D-7 na mesma hora | Proposta |
| **Horas online** | `SUM(shop_online_duration_min) / 60` | hoje até F ÷ D-7 até F − 1 | Proposta |
| **Share KA** | `SUM(order_cnt) WHERE segmentation = 'ka'` ÷ `SUM(order_cnt)` de todos os segmentos, até F | Δ p.p. vs D-7 até F | Oficial (só `ka`, decidido 17/11) |
| **Share por segmento** | `SUM(order_cnt)` do segmento ÷ total, até F (= "Share segmentação" do painel atual) | Δ p.p. vs D-7 | Oficial |
| **Mapa de calor** | lojas online hoje (h) ÷ lojas online D-7 (h), por marca | — | Proposta |

**Regras específicas da D0**
- A hora H, quando em andamento (carga no meio da hora), entra no total do dia mas **nunca** nas comparações.
- "Daily MoM" do painel atual **não é usado**: comparava dia parcial com dia cheio.
- Perdidos usa só D-7 (base hoje). Quando a D0 tiver 28+ dias de histórico, trocar por média das 4 últimas semanas no mesmo dia/hora.

### Fase 2 da D0 (precisa de outra base)
| KPI | Depende de |
|---|---|
| Base de leads, lojas lançadas, % online vs leads | Gatarran / Controle Interno |
| Valor perdido (≈ R$) | ticket médio da loja (Controle Interno) |
| Cancelamento B-duty de hoje | campo novo na D0 |
| Effective online vs planejado | Controle Interno |

---

## C. RTBO (aba descontinuada em 07/12/2026)

% RTBO vs Signed agora está no scorecard (seção A). As definições de tasks continuam em `rtbo.html` / spec 04c, só como referência.

---

## KPIs previstos para próximas abas

| KPI | Fórmula | Observação |
|---|---|---|
| GMV | `SUM(gmv)` | |
| % O10 / % O60 | `SUM(orders_o10) / SUM(complete_orders)` | duplicata `% O60` / `%O60` |
| % Online vs planejado | online ÷ lojas planejadas | decidir v1 ou v2 |
| Valor perdido por loja offline (Effective Online) | média diária de pedidos da loja quando online × ticket médio | histórico da própria loja |
