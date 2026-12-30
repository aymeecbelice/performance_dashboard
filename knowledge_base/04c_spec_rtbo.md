# 04c · Especificação: aba "RTBO" (v0.1) — DESCONTINUADA em 07/12/2026

> Removida do menu por decisão da reunião de 24/11. % RTBO vs Signed e RTBO vs Leads foram para o scorecard da dash principal. Documento mantido só como referência.

**Pergunta da aba:** quais lojas assinadas ainda não estão prontas para operar, o que falta em cada uma e há quanto tempo?
**Camada:** Ação.
**Template:** `dashboard/rtbo.html`
**Base:** KA Controle Interno, **fotografia do último dia disponível (D-1)**, só lojas signed.
**Substitui:** a aba RTBO do Data E (cards de tasks, RTBO Tasks by Group, RTBO Tasks by Shop_id, Pic Coverage, Lojas que deveriam estar abertas mas não abriram).

## Diagnóstico da aba atual

| Aba atual | Problema | Aba nova |
|---|---|---|
| Cards de % por task (~99%) | Não explicam por que ~26% das signed não são RTBO (17.401 de 23.425) | Barras de **lojas pendentes por task** + "todas as tasks OK, mas sem RTBO" |
| Signed = 23.425 | Diverge do Overview (17.814) | Aviso fixo: fotografia do último dia, sem filtro de período; investigar (doc 07) |
| Tasks by Group e Tasks by Shop_id separadas, sem nível marca | Navegação longa, sem hierarquia | Uma tabela **Grupo → Marca → Loja** com as 9 tasks |
| Pic Coverage em tabela própria | Mais uma tabela para cruzar | Coluna na mesma tabela + card |
| Lojas que não abriram pivotadas por cidade | Dezenas de colunas, total como texto ("twenty three") | Lista simples com cidade em coluna, resumo por cidade, export CSV |
| Sem noção de tempo | Não dá para priorizar | **Dias desde a assinatura** e faixa "+30 dias" |
| Sem ação direta | BD precisa copiar manualmente | **Exportar CSV** das pendentes com as tasks em aberto |

## Filtros
Grupo, Marca, Tier, Cidade, County, Gerência, BD, Culinária + busca por Shop ID ou nome (os mesmos da aba atual). Em cascata.

---

## V1 · Destaques (até 4)
1. Nº de signed sem RTBO e % das signed.
2. Task que mais trava + nº de pendentes com todas as tasks OK.
3. Grupo com maior % de pendentes (mín. 30 lojas; sem filtro de grupo).
4. Pendentes há +30 dias e prontas que não abriram.

## V2 · Cards (7)
Lojas signed · Lojas RTBO (+ online no último dia) · % RTBO vs signed (com status) · **Pendentes** (destaque; + quantas com todas as tasks OK) · **Pendentes há +30 dias** (destaque) · Prontas e não abriram · Pic coverage (com status).

## V3 · Lojas pendentes por task (barras horizontais)
Para cada uma das 9 tasks: nº de lojas **sem RTBO** com a task em aberto, ordenado. Rótulo: nº · "% ok" (mesma métrica dos cards do Data E). Barra extra em amarelo: **"Todas as tasks OK"** (pendentes sem nenhuma task em aberto: a trava está fora das tasks). Barra cinza: sem dado de tasks.

## V4 · Há quanto tempo estão pendentes? (nova ideia)
Faixas de dias desde `signed_local_time`: 0–7, 8–15, 16–30, 31–60, 61–90, +90. Faixas acima de 30 dias em vermelho.

## V5 · Tabela Grupo → Marca → Loja
- Colunas: Signed · RTBO · % RTBO (barra) · Pendentes · +30 dias · Menu · Avatar · Open Time · Prep Time · Storefront · Category · Phone · Bank · Dine In · Pic cov.
- Grupo/marca: % de lojas com a task concluída; fundo amarelo < 98%, vermelho < 95%.
- Loja: ✓ / ✕ / – por task; "dias desde a assinatura"; etiqueta RTBO/Pendente; "não abriu" se RTBO e offline.
- Ordenação padrão: pendentes desc; todas as colunas ordenáveis. Primeira coluna fixa ao rolar para o lado.
- Filtro local "Só com pendência" (ligado).
- **Exportar CSV:** lojas pendentes do filtro, com gerência, BD, grupo, marca, loja, shop ID, cidade, county, dias e tasks pendentes (separador `;`, abre direto no Excel).

## V6 · Prontas, mas não abriram
Lista de lojas RTBO com `is_online = 0` no último dia: Gerência, BD, Grupo, Marca, Loja, Shop ID, Cidade. Resumo por cidade no subtítulo. Ordenável. Exportar CSV.
*A visão antiga usava "Lojas Planejadas"; quando a versão oficial (v1/v2) for definida, trocar a regra.*

## Pendências desta aba
1. Mapeamento de **Avatar** (`is_opencheck_set_head_diagram`?) e **Dine In** (`is_opencheck_set_delivery_type`?).
2. Denominador dos % de task no Data E (signed? RTBO?). Aqui: signed com dado da task.
3. O RTBO depende de algo além das 9 tasks? (explica as pendentes com "todas as tasks OK").
4. `is_opencheck_set_item` e `is_opencheck_set_payment_method` existem na base mas não aparecem nos cards: entram no RTBO?
5. Regra de "deveriam estar abertas" (Lojas Planejadas v1 ou v2 vs `is_online`).
6. Divergência de Signed entre abas.

## Ideias para a v0.2
- Tempo médio de assinatura → RTBO (precisa da data em que a loja virou RTBO; `first_ready_online_date`?).
- Evolução semanal de % RTBO (12 semanas), reaproveitando o cubo da Visão Geral.
- Pendentes por BD (fila de cada BD).
