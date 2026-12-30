---
name: ka-montar-dados
description: Consulta as bases da empresa (KA Controle Interno, D0_Real_Time, Gatarran) e gera o JSON window.DASH_DATA que alimenta as dashboards HTML de Key Accounts. Use quando pedirem para "atualizar a dash", "rodar com dados reais", "gerar os dados da Visão Geral" ou "trocar o dummy por dado real".
---

# Montar dados da dashboard KA

Gera o objeto `DASH_DATA` no formato exato de `knowledge_base/06_contrato_de_dados.md`. **Cada aba tem um formato:**

| Aba | Seção do doc 06 | Grão |
|---|---|---|
| Dash principal (Brasil, Gerência, Grupo/Marca, Promoção, Cancelamentos) | A | **loja × dia** colunar (`shops` + `metrics` + `city_totals`); hoje só com pedidos e status D0 |
| ~~Self-Service~~ / ~~RTBO~~ | D / C | descontinuadas em 07/12 |
| Agora (D0) | B | **só D0_Real_Time**: loja (ka + cka) com arrays por hora de hoje e D-7, + agregado cidade × segmento, + 8 dias por segmento |

Os passos abaixo valem para as duas; onde diferem, está indicado.

### Específico da dash principal (seção A)
- **Antes de tudo, defina o recorte** (doc 06, "Limite de tamanho"): período e escopo pedidos pelo usuário, com lojas × dias ≤ ~2 milhões. Avise o usuário qual recorte foi usado.
- Uma posição por loja e dia; dia sem linha = 0 (exceto hoje, que só tem `orders` e `on` da D0; o resto `null`).
- Datas de rollout por loja (`lead_date`, `signed_date`, `rtbo_date`, `first_online_date`): `null` quando não aconteceu.
- `state` por de-para cidade → UF; `batch` a partir de `county_launch_date`.
- Campo sem fonte: `null` em todas as posições (o HTML mostra "–"). `city_totals` sem fonte: `{}` (Share KA fica "–").

## Antes de começar

Leia, nesta ordem: `06_contrato_de_dados.md` (formato), `02_dicionario_kpis.md` (fórmulas e campos oficiais), `03_bases_e_campos.md` (bases, joins, duplicatas), `07_decisoes_e_pendencias.md` (o que ainda é hipótese).

### Específico da Agora (D0) (seção B)
- Use **apenas** os 11 campos oficiais da D0 (doc 03). Não cruze com outra base: o que não existe na D0 é fase 2.
- `order_cnt` é da hora: some, não pegue o último valor.
- Defina H (maior `hh` de hoje) e F (última hora completa: se a carga foi às hh:mm com mm > 0, F = H − 1).
- Hora sem linha para a loja = 0 (offline, sem pedidos).
- `shops` só com os segmentos de `meta.shop_segments`; os demais vão só em `seg_city` e `daily`.

## Passos gerais (para as duas abas, ajustando ao formato da seção certa)

1. **Defina as datas de referência**
   - Dash principal: `start` (primeiro dia do recorte) até hoje; `n_days` inclui hoje.
   - D0: `ref_date` = hoje, `compare_date` = hoje − 7, `last_hour` (H), `last_full_hour` (F), `dates` = 8 dias até hoje.
2. **Confira as premissas** olhando uma amostra e registre no doc 07 o que descobrir (perguntas abertas 2a–2c para a D0; 16–21 para a Visão Geral).
3. **Rode as consultas** do doc 06 (seção A ou B). Use só os campos oficiais do doc 03.
4. **Monte o objeto** no formato exato da seção:
   - Arrays sempre na ordem do tempo (horas 0→23; semanas/dias do mais antigo para o mais recente).
   - Dado inexistente: `null`, nunca 0 inventado (exceção D0: hora sem linha = loja offline = 0).
5. **Rode as checagens** da seção "Checagens antes de injetar" do doc 06. Se alguma falhar, pare e reporte a diferença ao usuário com os dois números.
6. **Entregue** o JSON com `meta.is_dummy = false` e passe para a skill `ka-construir-dashboard` injetar no HTML.

## Saída

- O bloco `<script>window.DASH_DATA = {...};</script>` pronto para colar no ponto de injeção.
- Um resumo curto: período de referência, nº de lojas/combinações, pedidos totais, e quais campos vieram `null` e por quê.

## Não faça

- Não usar métricas duplicadas (`Shop Count`, `AOV`, `Count RTBO`, `canceled_orders_bduty_SUM`...).
- Não pré-calcular percentuais agregados: o HTML recalcula a partir das somas.
- Não preencher lacuna com estimativa sem marcar como estimativa.
