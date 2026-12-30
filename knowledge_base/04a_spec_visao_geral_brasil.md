# 04a · Especificação: dash principal (v1.1 · 08/12/2026)

**Arquivo:** `dashboard/visao_geral_brasil.html` (um arquivo com várias abas internas, trocadas por `#hash`).
**Base:** KA Controle Interno (loja × dia) + D0 para "Hoje" + base de cancelamentos (nível pedido) para os motivos.
**Origem das mudanças:** reuniões de 18/11, 24/11 e 08/12/2026 (lista completa no doc 07).

## Abas e versões

| Aba | Hash | Versão | O que é |
|---|---|---|---|
| **Visão Brasil** | `#brasil` | V1 | Destaques, funil de rollout (com Stable), scorecard (Pedidos, Qualidade, Promoção lado a lado), tendência com filtro próprio, tabela Brasil (Operacional / Rollout), por que variou |
| **Gerência** | `#gerencia` | V1 | Destaques da gerência, comparativo de gerências, tabela de Rollout e tabela Operacional (Gerente → BD → Grupo). **Sem scorecard** (já dá para filtrar a gerência na Visão Brasil). |
| **Grupo / Marca** | `#grupo` | V1 | Tabela de Rollout e tabela Operacional (**Tier → Grupo → Marca → Loja**). Nada além disso. |
| **Cancelamentos** | `#cancelamentos` | V1 | Cards, motivos, tendência de % B-cancel, tabela Grupo → Marca por motivo |
| Promoção | `#promocao` | **V2** | Fora do menu (08/12). Código mantido. |
| Agora (D0) | `agora_d0.html` | **V2** | Fora do menu (08/12). Será refeita a partir do HTML já enviado ao time. |
| Self-Service | link externo | — | Só um link para o Self-Service do Data E (`CFG.SELF_SERVICE_URL`, a preencher) |

`CFG.SHOW_V2_TABS = true` volta a mostrar Promoção e Agora (D0). RTBO saiu em 24/11; `rtbo.html` e `selfservice.html` ficam só como referência.

## Filtros (todas as abas, compartilhados)

- **Granularidade:** Ano · Mês · Semana · Dia · Período livre, com o seletor de período correspondente (Dia inclui **Hoje** e **Ontem**).
- **Tier:** botões Tier 1–4 (seleção múltipla). **Só Zazu** (checkbox, `is_zazu`).
- Gerência, BD, Grupo, Marca, Estado, Cidade, County, Batch de lançamento, Culinária, KA descentralizado, Cidade lançada (`is_open`, padrão Sim). **Segmento saiu dos filtros (08/12).**
- Busca por Shop ID ou nome. Filtros em cascata; etiquetas removíveis; "Limpar filtros".

## Visão Brasil

1. **Destaques** automáticos: variação de pedidos, quem puxou para baixo/cima, nº de detratoras de B-cancel, nº de lojas RTBO que nunca conectaram.
2. **Rollout Brasil**: funil Leads → Signed → RTBO → Lojas online → Effective online → **Stable**. Na frente de cada barra: nº de lojas (Δ %), **conversão vs Leads** (Δ p.p.) e **conversão vs etapa anterior** (Δ p.p.). Lojas online, Effective online e Stable são comparadas com **RTBO**. Os cards de conversão que ficavam embaixo do gráfico saíram. Rodapé explica o Stable. Clique em Effective online abre o pop-up.
3. **Scorecard**: só **Pedidos, Qualidade e Promoção**, lado a lado (a linha Rollout saiu porque repetia o funil). Cada pilar cresce na proporção do nº de cards, sem espaço vazio.
4. **Tendência**: **filtro de tempo próprio**, não segue o período do topo (Dia = últimos 30 dias · **Semana = últimas 13 semanas, padrão** · Mês = últimos 12 meses). Segue os filtros de lojas. Todos os gráficos visíveis ao mesmo tempo, agrupados em Pedidos, Qualidade e Promoção (Rollout saiu). Cada gráfico: valor do último ponto, Δ vs ponto anterior, área em degradê, pontos e **linha tracejada do limite** quando o KPI tem limite.
5. **Tabela Brasil** com dois botões: **Operacional | Rollout** e **Estado → Cidade → County | Batch → Cidade → County**.
6. **Por que variou?**: contribuição de cada grupo para a variação de pedidos (**positivo em verde, negativo em vermelho**) + funil de tráfego com Δ.

## Gerência

1. **Destaques da gerência** (comparando carteiras): quem cresceu mais e quem teve o pior resultado em pedidos; menor % Eff. online vs RTBO (e o melhor); gerência que concentra mais detratoras de B-cancel; gerência com mais lojas RTBO que nunca conectaram.
2. **Comparativo de gerências** (uma tabela): lojas, % dos pedidos, variação de pedidos (barra verde/vermelha + valor) e nº de lojas em cada lista de detratoras (nunca conectaram, Eff. online, B-cancel, Bad review, O10, O60). Clique no número abre a lista da gerência. Em vermelho: a gerência com mais lojas naquela lista.
3. **Rollout por gerência** e 4. **Operacional por gerência** (tabelas abaixo).

## Tabelas hierárquicas (mesmo componente nas 3 abas)

- **Rollout:** Leads · Signed · RTBO · % RTBO vs Signed · Lojas online · % Online vs RTBO · Effective online · % Eff. on vs RTBO · Stable · % Stable vs RTBO. Ao lado de cada contagem, em cinza, o % dos leads.
- **Operacional:** Pedidos · Δ pedidos · Pedidos promo · Share KA · % B-cancel · % Bad review · Reliability · % O10 · % O60. (**% Eff. on vs RTBO saiu daqui e foi para a tabela de Rollout.**)
- **Formatação condicional (08/12):** a cor fica num "chip" dentro da célula, igual em todas as tabelas: amarelo = atenção, vermelho = fora do limite, sem cor = dentro da meta. Volume baixo (< 10 pedidos) fica em cinza itálico, sem cor. Legenda no rodapé.
- Clique na linha abre o nível de baixo; clique numa taxa sublinhada abre as lojas detratoras daquela linha.

## Pop-ups de detratoras
- **Effective online**: duas listas top 10, **nunca conectaram** e **detratoras de Effective Online**.
- **B-cancel, Bad review, O10, O60, Reliability**: top 10 pela regra do doc 02 (O60 com o mesmo limite do O10: 7%).
- Botão **"Baixar lista completa (Excel)"**: gera `.xlsx` no navegador, com **Shop ID em texto** (formato @), números como número e % como %. Trocado de CSV em 08/12 porque o Excel convertia o Shop ID (19 dígitos) em notação científica.

## Cancelamentos (V1)
- Cards ocupando a largura toda: cancelados B-duty, % B-cancel, lojas detratoras (abre a lista), motivo nº 1.
- Motivos (barras com % e Δ p.p.) e % B-cancel ao longo do tempo (com linha do limite de 2%).
- **Tabela em cascata Grupo → Marca**: Cancelados B-duty · um coluna por motivo (**só a quantidade, sem %**) · Motivo principal. Sem colunas de pedidos e % B-cancel. **A soma dos motivos tem que dar o total de cancelados B-duty** (se não der, aparece a coluna "Sem motivo"). O motivo que mais cancelou fica destacado.
- A tabela "Top 10 lojas detratoras" saiu (a lista continua no card Lojas detratoras e no clique na marca).
- **Dados:** a base de cancelamento vem no nível **pedido**. Filtrar `duty_responsability = B-duty` e somar por loja × dia × motivo (doc 06).

## Promoção (V2, fora do menu)
Cards, tabela Grupo → Marca, listas "Perderam promoção" e "Online sem promoção" com Excel.

## Pendências desta spec
1. **Stable**: definição usada = 15h+ online **e** 3+ pedidos no período (soma do período). Por ser soma do período, numa semana o Stable pode passar de Lojas online/Effective online (que são fotografia do último dia). Confirmar se é isso mesmo ou se Stable deve ser um subconjunto das lojas online.
2. Campo de **minutos online por loja e dia** na Controle Interno (para o Stable); na D0 existe `shop_online_duration_min`.
3. Campo de **estado (UF)**: mapear cidade → UF.
4. **Batch** derivado de `county_launch_date`; confirmar o nome dos lotes.
5. Nomes exatos da base de cancelamentos (motivo, `duty_responsability`).
6. HTML da D0 enviado ao time e link do Self-Service.
7. **Volume de dados em produção** (doc 06, seção A): loja × dia para 2 anos não cabe num HTML.
