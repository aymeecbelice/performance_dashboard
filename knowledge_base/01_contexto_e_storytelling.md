# 01 · Contexto, usuários e storytelling

## Objetivo

Substituir as dashboards de KA hoje espalhadas em 20 abas no Data E ("KA Overview_Oficial [V2]") por um conjunto enxuto de visões HTML que:

1. **Removem** o que ninguém usa (Wrong Item, Rascunho, Funnel Counties Launch August, Overview All segments).
2. **Adicionam** o que falta no dia a dia (D0 em todos os pilares, effective online com valor perdido, visão por item, promoção).
3. **Melhoram** o que existe (navegação, granularidade, consistência de números, nomes legíveis).

O formato final é HTML, gerado por uma IA interna com acesso aos dados. Vantagem extra: não depende de VPN nem do Data E ficar no ar (dor citada pelos assistentes).

## Quem usa e para quê

| Usuário | Como trabalha | O que precisa da dash |
|---|---|---|
| **BD** | "Respira metas". Usa mais o Painel de KA. | Ver rápido onde a carteira dele está perdendo pedido hoje; fechamento; pitchbook. |
| **Assistente de BD** | Usuário mais intensivo. Monta análises e insights. | Detalhe por loja, motivos, itens, promoção. Parar de puxar bases manualmente. |
| **Gerência (manager)** | Lidera BDs. | Comparar BDs, ver gaps da gerência, priorizar. |

## Storytelling: quatro perguntas, em ordem de urgência

1. **O que está acontecendo agora?** (D0)
2. **Como estamos indo?** (resultado, tendência)
3. **Por que está assim?** (diagnóstico)
4. **O que fazer?** (ação: listas de lojas, tasks, leads)

**Argumento central:** o time olha para a frente (meta) e para trás (fechamento) e esquece o presente. O que dá para corrigir hoje está no D0. Por isso toda aba começa pelo "agora" quando houver dado de hoje.

## Arquitetura de abas

| # | Aba | Camada | Status |
|---|---|---|---|
| — | **Visão Brasil** (V1) | Como estamos + Por quê | **v1.1** · funil de rollout com Stable, scorecard em 3 pilares, tendência com filtro próprio, tabela Operacional/Rollout por Estado → Cidade → County, detratoras |
| — | **Gerência** (V1) | Comparar carteiras | **v1.1** · destaques e comparativo de gerências, tabelas Rollout e Operacional Gerente → BD → Grupo |
| — | **Grupo / Marca** (V1) | Como estamos | **v1.1** · tabelas Rollout e Operacional Tier → Grupo → Marca → Loja |
| — | **Promoção** (V2, fora do menu) | Diagnóstico / Ação | coverage, burn, perderam promoção, online sem promoção |
| — | **Cancelamentos** (V1) | Diagnóstico | **v1.1** · motivos B-duty, cascata Grupo → Marca por motivo |
| — | **Agora (D0)** (V2) | Agora | v0.2 · será refeita a partir do HTML enviado ao time |
| — | Self-Service | Suporte | Só link para o Data E |
| — | ~~RTBO~~ | — | Removida em 24/11 (% RTBO entrou no scorecard) |
| — | Effective Online, Leads | — | Sem aba própria por ora; Effective Online virou pop-up de detratoras |

**Decisão (17/11/2026, revisada):** a aba 1 é a **Visão Geral Brasil semanal**, que substitui o "Overview / KA Performance Tracker" do Data E com 4 blocos (Rollout, Pedidos, Qualidade, Promoção). O conteúdo D0 (o "agora") ganhou aba própria, a 2, logo ao lado, e continua sendo o argumento central do storytelling.

## Princípios de design (obrigatórios)

1. Organizar por **pergunta do usuário**, não por base de dados. Cada seção tem a pergunta escrita no topo.
2. Hierarquia padrão **Grupo → Marca → Loja** em tabela única expansível.
3. **Filtros padronizados** em todas as abas: Gerência, BD, Grupo, Marca, Tier, Cidade (Segmento saiu em 08/12). Filtros em cascata (as opções de um filtro respeitam os outros).
4. **Comparações justas** (ver regras de ouro no 00).
5. **Nunca somar percentuais.**
6. **Nomes legíveis**, nunca nome técnico de campo na tela.
7. **Uma definição oficial por KPI**, com ícone (i) e tooltip explicando.
8. **Foco em exceção:** listas e tabelas ordenadas pelo que precisa de ação (offline, pedidos perdidos).
9. **Transparência:** frequência de atualização visível; estimativas marcadas.
10. **Escala adequada:** um gráfico por métrica quando as escalas diferem; eixo que não começa em zero quando a variação é pequena (só em gráfico de linha; barras sempre começam em zero).

## O que as entrevistas mais pediram (prioridade)

1. Visão por item (vendas, preço, promoção, cancelamento e bad review por item).
2. D0 em todos os pilares.
3. Effective online com valor perdido estimado.
4. Promoção (cobertura, queda de promoção no D0, resultado de campanha).
5. Detalhamento por shop ID (cancelamento, bad review).

## Relação com o Painel de KA

O Painel de KA é a ferramenta de metas dos BDs. Esta dashboard **não duplica metas** por enquanto (decisão em aberto, doc 07). O papel desta dash: operação do dia, diagnóstico e detalhe por loja.
