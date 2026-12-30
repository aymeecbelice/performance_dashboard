---
name: ka-construir-dashboard
description: Cria, altera ou atualiza as dashboards HTML de Key Accounts da 99Food (Visão Geral Brasil, Agora D0 e próximas abas) a partir dos templates em dashboard/. Use quando pedirem para "gerar a dash", "injetar os dados", "adicionar um KPI/card/gráfico/coluna", "mudar filtro", "criar a aba X" ou "ajustar o visual".
---

# Construir / alterar dashboard KA (HTML)

## Antes de começar

Leia `knowledge_base/05_padrao_visual_html.md` (identidade 99Food e regras técnicas) e a spec da aba (`04a_spec_visao_geral_brasil.md`, `04b_spec_agora_d0.md` ou a spec da aba nova).

## Templates

| Arquivo | Aba | Grão dos dados (doc 06) |
|---|---|---|
| `dashboard/visao_geral_brasil.html` | **Dash principal v1.1**: Visão Brasil, Gerência, Grupo/Marca, Cancelamentos (V1) e Promoção (V2, fora do menu), por `#hash` | loja × dia colunar (`shops` + `metrics` + `city_totals`) |
| `dashboard/agora_d0.html` | Agora (D0) | **só D0_Real_Time**: loja com arrays por hora hoje/D-7 (`shops`) + `seg_city` + `daily` |

*`rtbo.html` e `selfservice.html` foram descontinuadas em 07/12 (fora do menu); não use como base.*

**Aba nova = nova entrada em `TABS` + uma função `renderX()` dentro de `visao_geral_brasil.html`**, reaproveitando filtros, períodos, agregação e componentes. Só crie arquivo separado se a base de dados for outra (como a D0).

## Mapa do `visao_geral_brasil.html`

| Seção do `<script>` | O que tem | Quando mexer |
|---|---|---|
| 0. `CFG` | versão, `SHOW_V2_TABS`, `SELF_SERVICE_URL`, segmento do Share KA, `MIN_ORDERS`, `TOP_N`, `STABLE` (15h e 3 pedidos), **regras de detratoras** | ajustar regra/limite/link |
| 1. `KPIS`, `GROUPS` | todos os KPIs (rollout fica no funil e nas tabelas; pedidos/qualidade/promo no scorecard e na tendência): fórmula `f(P)`, formato, direção, limites, clique (`click`) e definição | KPI novo ou alterado |
| 2. `generateDummyData` | dados fictícios loja × dia no formato do contrato | campo novo (prototipar) |
| 3. Datas e períodos | `WEEKS`, `MONTHS`, `YEARS`, `DAYS`, `comparisons()` (deltas por granularidade), `equivWeek()`, `trendRanges()` | regra de comparação |
| 4. Agregação | `shopSums(d0,d1)` (cache), `aggregate(lojas, período)` → objeto `P` com somas e fotografia do fim do período | métrica nova |
| 6. Gráficos e export | `lineChart` (degradê, pontos, linha de limite `ref`), `hbars`, `divBars` (positivo verde / negativo vermelho), `downloadXLSX` (Excel gerado no navegador; `{text:...}` = célula texto, usado no Shop ID; `{pct:x}` = %) | tipo de gráfico novo |
| 7. Abas e filtros | `TABS`, `FILTERS`, tiers, Zazu, busca, granularidade | filtro/aba nova |
| 8. Detratoras | `detractors(tipo, lojas, período)` (colunas: título, formato na tela, alinhamento, valor para o Excel), `openDetail()` (pop-up + Excel) | lista nova |
| 9–10. Visões | `kcard`, `pillarsHTML` (scorecard em 3 pilares), `funnelHTML` (`FUNNEL`), `trendSection` (filtro próprio `state.trG`), `renderHierTable(host, aba, 'oper'|'roll', R, cmp)` com `OPER_COLS`/`ROLL_COLS` e `hierLevels`, `tableSection`, `whyBlock`/`drawWhy`, `renderBrasil`, `renderGerencia` (`ACT_KINDS`), `renderGrupo`, `renderCancel`/`drawCancelTable`, `renderPromo` (V2) | visão nova ou alterada |

No `agora_d0.html`: `DEFS` (textos), pré-cálculo por loja (`_onNow`, `_fell`, `_lost`…), `agg()`, `hourly()`, `shareKA()`, `FILTERS` (só campos da D0 + busca por shop ID), `hourChart`, e as visões `renderInsights`, `renderTiles`, `renderHourly`, `renderCityTable`, `renderHeatmap`, `renderMainTable`, `renderSegments`. **Regra da aba:** nenhuma visão nova pode usar campo fora da lista oficial da D0 (doc 03); o que precisar de outra base vai para "Fase 2" na spec 04b.

## Tarefa A · Injetar dados reais

1. Receba o JSON da skill `ka-montar-dados` (formato da aba certa).
2. Substitua o comentário `PONTO DE INJEÇÃO DOS DADOS REAIS` por `<script>window.DASH_DATA = {...};</script>`.
3. Abra no navegador: selo "Dados fictícios" sumiu, "Dados até"/"Última atualização" corretos, console sem erros, KPIs sem fonte aparecem como "–" (não 0).
4. Rode `ka-validar-kpis`.

## Tarefa B · Adicionar ou mudar um KPI (Visão Geral)

1. Defina no doc 02 primeiro (fórmula, campo, Δ em % ou p.p., direção boa, limites, status).
2. Se precisar de métrica nova: adicione em `METRICS`, no contrato (doc 06, seção A), no SQL e no dummy.
3. Adicione um objeto em `KPIS` com `grp` (rollout/pedidos/qualidade/promo), `f` a partir das somas, `fmt`, `pp`, `good`, `lim` e `def`. O card, o tooltip e o rodapé aparecem sozinhos.
4. Scorecard e tendência mostram sozinhos todos os KPIs de pedidos/qualidade/promo. KPI de rollout entra no funil (`FUNNEL`) e/ou em `ROLL_COLS`; KPI operacional entra em `OPER_COLS` (com `click` se tiver lista de detratoras em `detractors()`).
5. Atualize a spec (04a) e o histórico de versões (doc 07); suba a versão no cabeçalho.

## Tarefa C · Criar uma aba nova

1. Precisa de spec aprovada (`ka-especificar-visao`).
2. Copie `visao_geral_brasil.html` para `dashboard/<aba>.html`; mantenha cabeçalho, faixa amarela, abas, filtros, tokens, tooltip e funções de gráfico; troque as visões.
3. Em **todos** os HTMLs, adicione `<a href="<aba>.html">Nome da aba</a>` no menu (`nav.tabs`), na ordem da arquitetura (doc 01). O menu só mostra abas prontas; não colocar abas "em breve".
4. Comece com dados fictícios coerentes (mesmos grupos, marcas, cidades e BDs) e o selo visível.

## Regras que não podem quebrar

- Sem bibliotecas externas. Sem dois eixos Y. Barras começam em zero.
- Percentuais sempre recalculados das somas (totais, subtotais, cidades).
- Comparações justas: semana fechada vs semana fechada; S vs S−4 para mês; D0 até a mesma hora.
- Toda visão: título + pergunta; (i) com definição; gráficos com tooltip e "Ver tabela".
- Status com ícone + cor. Ideias não pedidas com selo "nova ideia".
- Identidade 99Food e tema claro/escuro funcionando.

## Verificação final

Abra em largura desktop (~1440px) e celular (~375px), nos dois temas; aplique 2–3 filtros e troque a semana; confira console sem erros e sem "NaN"/"undefined" na tela. Descreva ao usuário o que mudou e o que ficou pendente.
