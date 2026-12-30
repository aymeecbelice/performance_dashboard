---
name: ka-validar-kpis
description: Confere se os números de uma dashboard KA estão certos e consistentes antes de publicar (totais, percentuais, comparações, divergências com o Data E). Use sempre depois de injetar dados reais, depois de qualquer mudança de cálculo, ou quando alguém disser "esse número está estranho".
---

# Validar KPIs da dashboard KA

## Checklist (rode todos; reporte cada item como OK / FALHOU com os números)

**Consistência interna**
1. Total da tabela hierárquica = valor dos cards (pedidos, lojas online, lojas que caíram, perdidos).
2. Soma por BD = soma por cidade = total geral (mesmo filtro).
3. Funil decrescente: leads ≥ signed ≥ RTBO ≥ lançadas ≥ effective online. Se não for, investigar (pode ser loja online sem RTBO marcado).
4. Online + offline = lançadas.
5. Nenhum percentual de subtotal é soma ou média de percentuais: recalcule 2 subtotais à mão a partir das somas.
6. Nenhum `NaN`, `Infinity`, `undefined` ou "0%" vindo de divisão por zero (deve aparecer "–").

**Comparações justas**
7. Pedidos do dia comparados com o mesmo dia da semana anterior **até a mesma hora**.
8. Semanas fechadas (seg–dom) dos dois lados; semana corrente parcial não aparece no gráfico semanal.
9. Mês (quando houver) comparado com o mesmo número de dias do mês anterior.

**Contra a fonte**
10. Signed, RTBO e pedidos de D-1 batem com o Data E na mesma data e filtro. Diferença > 1% → reportar com os dois números e o filtro usado (lembrar da divergência conhecida 17.489 vs. 23.630).
11. Soma de `order_cnt` da D0 hoje = pedidos do dia no card.

**Transparência**
12. Hora da última atualização correta e aviso "a cada 2h" visível.
13. Estimativas com "≈" e selo; campos pendentes com selo.
14. Selo "Dados fictícios" aparece só quando `meta.is_dummy = true`.

**Filtros**
15. Aplicar Gerência → BD → Grupo: opções em cascata corretas e todos os blocos mudam juntos.
16. "Limpar filtros" volta aos totais originais.

**Específico da Agora (D0)**
- Soma dos gráficos "Pedidos por hora" = card Pedidos do dia; ponto da última hora = lojas online agora.
- Δ calculados só até a última hora **fechada** (F); a hora em andamento aparece vazada.
- Total de "Média ped./loja" recalculado (pedidos ÷ lojas online hoje), nunca soma de médias.
- Share por segmento soma 100%; Σ pedidos de `seg_city` = "Total" do painel D0 atual do Data E.
- Nenhum campo fora da lista oficial da D0 (doc 03) aparece na aba.

**Específico da Self-Service**
- Com os filtros padrão (is_open = 1, is_didi_sign = 1, is_suspend = 0), Complete orders do período = Data E.
- Soma das linhas de JBP/Playbook/Framework = linha de total de cada tabela.
- Promo coverage do Playbook confere com 2–3 linhas da visão atual (promo ÷ complete).
- CSV com todas as linhas do filtro (não só a página) e Shop ID inteiro no Excel.

**Específico da RTBO**
- Signed = RTBO + Pendentes; soma dos grupos = total.
- Toda pendente com dado tem ≥ 1 task em aberto **ou** está em "Todas as tasks OK"; se esse grupo for grande, levar ao time (doc 07, pergunta 24).
- Signed e RTBO batem com o Data E no mesmo dia (RTBO 17.401 no print de 17/11); explicar a diferença de Signed entre abas se houver.
- CSV exportado abre no Excel com acentos corretos e uma linha por loja pendente do filtro.

**Específico da Visão Geral Brasil**
- Soma de # Pedidos das cidades = linha Brasil (sem filtro de cidade).
- Soma das barras de "Quem puxou a variação" = variação total do subtítulo.
- Δ vs mês anterior compara com S−4 (conferir o rótulo do card).
- Trocar a semana de referência muda scorecard, tendência, tabela, contribuição e destaques juntos.
- KPI sem fonte aparece "–", nunca 0%.
- Funil de tráfego decrescente etapa a etapa.

**Sanidade de negócio** (sinalizar, não corrigir sozinho)
17. Lojas que caíram acima de 20% das online na semana passada, variação de pedidos acima de ±40% ou % B-cancel acima de 10%: verificar se é dado real ou erro de carga antes de publicar.

## Como checar

Abra o HTML no navegador e use o console.

Agora (D0): `CUR` (lojas no filtro), `A` (agregado atual), `agg(lista)`.
```js
agg(CUR.filter(s => s.bd === 'Ana Prado')).pct_launched
```

Dash principal: `CUR` (lojas no filtro), `currentRange()`, `comparisons(R)`, `aggregate(lojas, R)` e `kv(kpi, P)`; `detractors(tipo, lojas, R)` para as listas.
```js
const R = currentRange();
kv('bcancel', aggregate(CUR.filter(s => SHOPS[s].city_name === 'Salvador'), R))
detractors('bcancel', CUR, R).rows.length
```

**Checagens específicas da v1.0 / v1.1**
- Soma das linhas de 1º nível da tabela (estados, gerentes ou grupos) = linha Brasil/Total.
- Cada granularidade compara com o período certo (ver notice no topo); período livre sem delta; Hoje só com pedidos e lojas online.
- Pop-ups: as listas obedecem às regras de `CFG.RULES` (10+ pedidos; O60 > 7%) e o Excel traz a lista completa, com o **Shop ID em texto** (abre sem notação científica).
- Funil: Signed ≤ Leads e RTBO ≤ Signed; conversões vs etapa anterior usam RTBO para Online, Effective e Stable. Stable = lojas com soma de `onm` ≥ 900 min e ≥ 3 pedidos no período.
- Cancelamentos: em toda linha da tabela Grupo → Marca, soma dos motivos = cancelados B-duty (coluna "Sem motivo" não deve aparecer). Total de cancelados = `SUM(cancelled_orders_bduty)` do Data E.
- Tendência não muda quando o período do topo muda; muda quando muda um filtro de lojas.

## Saída

Tabela com os 17 itens e status. Se algo falhou: o número esperado, o encontrado, a provável causa e a correção proposta. Não publique com item 1–11 falhando.
