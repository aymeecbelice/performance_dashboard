# 04d · Especificação: aba "Self-Service" (v0.1) — DESCONTINUADA em 07/12/2026

> Decisão de 24/11: a aba Self-Service passa a ser **só um link** para o Self-Service do Data E (`CFG.SELF_SERVICE_URL` em `visao_geral_brasil.html`). Documento mantido só como referência.

**Pergunta da aba:** preciso dos dados em tabela para levar ao Excel, à dash interna, ao pitchbook ou ao JBP.
**Camada:** Suporte.
**Template:** `dashboard/selfservice.html`
**Base:** KA Controle Interno.
**Regra desta aba:** **mudar pouco.** Mesmas 4 visões, mesmas colunas e mesmos filtros da Self-Service atual (decisão de 18/11/2026). Só entram melhorias que não mudam o conteúdo.

## O que foi mantido
- 4 tabelas: **Database**, **Estudo JBP**, **Playbook Marcas**, **Framework KA**, com os nomes de coluna da visão atual.
- Filtros: Grupo, Marca, Tier, Gerente, BD, Shop_id, Date, Cidade, county_name, Culinária, **is_open (cidade lançada) = 1**, **is_didi_sign = 1**, **is_suspend = 0** (padrões iguais aos atuais).
- Agrupamento visual (valor repetido escondido, como as células mescladas atuais).
- Seletor month/week (agora em "Granularidade" + "Período" no filtro).

## O que mudou (mínimo)
| Mudança | Por quê |
|---|---|
| Identidade 99Food igual às outras abas | Consistência |
| **Exportar CSV** em cada tabela (todas as linhas do filtro; `;` + acentos; Shop ID como texto) | É o uso principal da aba |
| Paginação (50–500 linhas) e filtro de texto por tabela | Database e Framework têm milhares de linhas |
| **Linha de total** recalculada no topo (JBP, Playbook, Framework) | Princípio 5 |
| Taxas com menos de 30 pedidos em cinza itálico | Ex.: Petrolina 42,86% de B-cancel com 7 pedidos |
| Reliability acima de 100% com "!" | Ex.: Ponta Grossa 100,05% |
| Atalhos para cada tabela | Página longa |

## Tabelas

| Tabela | Grão | Colunas |
|---|---|---|
| **Database** | loja, fotografia do último dia | date_ref, city_name, tier, grupo, marca, shop_id, shop_name, county_name, gerente, bd, culinária, is_open, is_didi_sign, is_didi_rtbo, is_suspend, is_effective_online |
| **Estudo JBP** | período × tier × grupo × cidade | Data, tier, Grupo, city_name, Complete orders, Contagem shop ids, % B-cancel rate, % Bad Review, % Reliability On. |
| **Playbook Marcas** | período × tier × grupo × marca × cidade | Data, tier, Grupo, marca, city_name, Complete orders, Promo orders, Promo coverage, Count IDs signed, Count IDs Eff. On. |
| **Framework KA** | período × cidade × grupo × loja | Data, city_name, Grupo, shop_id, shop_name, Count IDs signed, Count IDs Eff. On., AOV, Complete orders |

*Colunas cortadas nos prints (Database depois de is_didi_rtbo, Playbook depois de "Count IDs signed", Framework depois de "Complete orders") foram completadas com campos prováveis; confirmar a lista completa com o time.*

## Pendências
1. Lista completa de colunas de cada tabela (cortadas nos prints).
2. **Promo coverage**: na Self-Service atual = promo orders ÷ complete orders; na Visão Geral usamos esse nome para "lojas com promoção ÷ lojas online". Decidir um nome para cada conta (doc 07).
3. Pitchbook Template: fora do ar; entender por quê antes de trazer.
4. "Contagem shop ids" no JBP conta lojas do recorte ou só lojas com pedido?
