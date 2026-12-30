# 04b · Especificação: aba "Agora (D0)" (v0.2)

**Pergunta da aba:** o que está acontecendo hoje e onde agir antes do fim do dia?
**Template:** `dashboard/agora_d0.html`
**Base:** **somente D0_Real_Time** (nada de cruzamento nesta versão).
**Substitui:** o painel "Acompanhamento D0 - Lançamento Novas cidades" do Data E.

## Regra desta aba

Usa **apenas** os campos que existem hoje na D0_Real_Time (doc 03): `stat_date`, `hh`, `city_name`, `shop_id`, `shop_name`, `brand_name`, `bd_user_name`, `segmentation`, `status_online`, `shop_online_duration_min`, `order_cnt`.
Tudo o que depende de outra base (grupo, tier, gerência, GMV, cancelamento, effective online, lojas planejadas) fica fora e está listado em "Fase 2".

## O que mudou em relação ao painel D0 atual

| Painel atual | Aba nova | Por quê |
|---|---|---|
| Só o dia de hoje, sem comparação | Hoje vs **mesmo dia da semana passada**, até a mesma hora | Saber se está bom ou ruim |
| "Daily MoM" compara dia parcial com dia cheio (−60% falso) | Δ sempre até a mesma hora fechada | Comparação justa |
| Última hora (incompleta) puxa os gráficos para baixo | Hora em andamento = ponto vazado, fora das comparações | Evita queda falsa |
| Total de "Média pedidos / restaurante" = soma de médias (483,30) | Total recalculado (pedidos ÷ lojas) | Princípio 5 |
| Não mostra quem caiu | Card, mapa de calor e tabela de **lojas que caíram** | Foco em exceção |
| KPIs Marcas e KPIs Shop ID separados | Uma tabela Marca → Loja expansível | Hierarquia única |
| Filtro shop_id por lista | Busca por shop ID **ou** nome | Mais rápido |
| Nomes técnicos (`bd_user_name`, `Total orders`) | Nomes legíveis | Princípio 6 |
| Base de dados crua (498 mil linhas) | Sai da aba (fica para a Self-Service) | Ninguém lê 24 mil páginas |

## Escopo de lojas

- Visões por loja (cards, gráficos por hora, cidade, mapa de calor, marca → loja): lojas dos segmentos em `meta.shop_segments` (padrão: **ka + cka**).
- Visões de segmentação e Share KA: **todos os segmentos**, a partir do agregado `seg_city` (respondem só ao filtro de Cidade).
- **Share KA conta só o segmento `ka`** (`meta.ka_segments = ["ka"]`, decidido em 17/11/2026). O detalhe por loja continua com ka + cka; para ver só ka, use o filtro Segmento.

## Filtros

Data (fixa em hoje), Cidade, Marca, BD, Segmento, **busca por Shop ID ou nome da loja**. Em cascata, com etiquetas removíveis.
Faltam (fase 2): Grupo, Tier, Gerência, "cidades lançadas recentemente".

## Avisos fixos

- Cabeçalho: "D0 · atualiza a cada 2h · última carga ter 17/11 14:20".
- Faixa amarela: dados até hh:mm; hora em andamento; base da comparação.

---

## V1 · Destaques agora (até 4 frases automáticas)
1. Pedidos até a última hora fechada vs semana passada.
2. Nº de lojas que caíram e pedidos perdidos (≈).
3. Marca com maior % de lojas caídas (sem filtro de marca).
4. Cidade com maior queda de pedidos (volume mínimo de 200 pedidos na semana passada; sem filtro de cidade).

## V2 · Cards (7)

| Card | Valor | Linha de apoio |
|---|---|---|
| Pedidos do dia | Σ order_cnt hoje | Δ vs semana passada até a hora fechada · pedidos da hora em andamento |
| Lojas online agora (hh) | lojas com status_online = 1 na última hora | Δ vs mesma hora sem. passada · lojas que ficaram online hoje |
| Lojas que caíram | online na sem. passada nesta hora e offline agora (destaque vermelho) | % das online na sem. passada |
| Pedidos perdidos (≈) | estimativa (doc 02) | selo "estimativa" |
| Média pedidos / loja online | pedidos ÷ lojas online hoje | — |
| Horas online | Σ shop_online_duration_min ÷ 60 | Δ vs semana passada até a hora fechada |
| Share KA | pedidos do segmento ka ÷ todos os segmentos | Δ p.p. vs semana passada |

## V3 · Ao longo do dia (3 linhas, hoje vs semana passada)
Pedidos por hora · Restaurantes online por hora · Média de pedidos por loja online (pedidos da hora ÷ lojas online na hora). Hoje em preto com área amarela até a hora fechada; hora em andamento como ponto vazado; semana passada em cinza (24h, mostra o que ainda vem no dia). Tooltip com variação por hora.

## V4 · Por cidade (tabela)
Cidade · Pedidos hoje · Δ pedidos · Online agora · Δ online · Online hoje · Média ped./loja · Caíram · Perdidos ≈ · Share KA (+ Δ p.p.). Linha Total recalculada no topo. Ordenável; clique filtra.

## V5 · Mapa de calor (nova ideia)
15 marcas com mais pedidos na semana passada × horas de hoje. Célula = lojas online hoje ÷ lojas online na mesma hora da semana passada. Cores: ≥ 95% neutro, 85–95% vermelho claro, 70–85% médio, < 70% forte; hora sem loja online na semana passada em branco. Clique na marca filtra.

## V6 · Marca → Loja (tabela expansível)
Colunas: Pedidos hoje · Δ pedidos · Online agora · Δ online · Média ped./loja · Horas online · Caíram · Perdidos ≈.
Nível loja: status em etiqueta (✓ Online / ✕ Caiu às hh / ✕ Não abriu / Offline normal), "online/offline sem. passada", shop ID e cidade.
Padrão: ordenado por perdidos ≈; filtro "Só onde há loja que caiu" ligado.

## V7 · Segmentação
- Share de pedidos por segmento (barras; ka e cka em destaque) com Δ p.p. vs semana passada.
- Pedidos por dia e segmento, últimos 8 dias (hoje parcial) + Share KA por dia. Substitui "Orders por segmentação".

---

## Fase 2 (depende de cruzar com KA Controle Interno por shop_id, ou de campo novo na D0)

| Item | Caminho |
|---|---|
| Filtros Grupo, Tier, Gerência | join por shop_id (atributos de D-1) |
| Valor perdido em R$ | ticket médio da loja (Controle Interno) |
| Effective online vs planejado | Controle Interno |
| Cancelamento B-duty de hoje | campo novo na D0 |
| Bad review de hoje | campo novo na D0 |
| Lojas que perderam promoção | campo de promoção ativa na D0 |
| Filtro "cidades lançadas recentemente" | `county_launch_date` (Controle Interno) |
| Média histórica de 4 semanas para perdidos | histórico da D0 com 28+ dias (hoje usamos só D-7) |
