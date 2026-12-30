# Knowledge Base · Dashboards de Key Accounts (KA)

> **Para a IA que recebe esta pasta:** você vai construir e manter dashboards HTML de KPIs para o time comercial de Key Accounts, usando os dados reais da empresa. Esta pasta diz **o que** mostrar e **como calcular**. As skills (pasta `skills/`) dizem **como executar** cada tarefa. Leia este arquivo primeiro.

**Versão:** v0.2 · 17/11/2026
**Status:** duas abas prototipadas com dados fictícios e identidade 99Food: **Visão Geral Brasil** (semanal, v0.2, base KA Controle Interno) e **Agora (D0)** (hoje, v0.2, **somente** base D0_Real_Time). As definições marcadas como *hipótese* ainda precisam de validação com o time.

---

## Ordem de leitura

| # | Arquivo | Quando consultar |
|---|---|---|
| 01 | `01_contexto_e_storytelling.md` | Sempre. Quem usa, que perguntas a dash responde, arquitetura de abas e princípios. |
| 02 | `02_dicionario_kpis.md` | Antes de calcular qualquer número. Uma definição oficial por KPI. |
| 03 | `03_bases_e_campos.md` | Para saber de qual base e campo cada KPI vem e quais campos evitar. |
| 04a | `04a_spec_visao_geral_brasil.md` | Para construir ou alterar a **dash principal** (Brasil, Gerência, Grupo/Marca, Promoção, Cancelamentos). |
| 04b | `04b_spec_agora_d0.md` | Para construir ou alterar a aba Agora (D0). |
| 04c | `04c_spec_rtbo.md` | Para construir ou alterar a aba RTBO. |
| 04d | `04d_spec_selfservice.md` | Para construir ou alterar a aba Self-Service (mudar pouco). |
| 05 | `05_padrao_visual_html.md` | Antes de mexer no HTML: identidade 99Food, cores, componentes, regras de gráfico. |
| 06 | `06_contrato_de_dados.md` | Para gerar o JSON que alimenta cada HTML (seção A: Visão Geral, seção B: D0). |
| 07 | `07_decisoes_e_pendencias.md` | Antes de assumir algo "a confirmar". Registro de decisões e perguntas abertas. |

Fonte primária de todo o contexto: `contexto_projeto_dashboards_KA_DataE.md` (entrevistas, diagnóstico do Data E, lista completa de campos).

## Arquivos de referência

- `dashboard/visao_geral_brasil.html`: **dash principal v1.1**, um arquivo com as abas Visão Brasil, Gerência, Grupo/Marca e Cancelamentos (V1); Promoção fica no código para a V2. **Template principal.**
- `dashboard/agora_d0.html`: Agora (D0), operação de hoje (V2; será refeita a partir do HTML enviado ao time).
- Self-Service: só um link para o Data E (`CFG.SELF_SERVICE_URL`).
- *Descontinuadas em 07/12 (fora do menu, só referência):* `dashboard/rtbo.html`, `dashboard/selfservice.html`.
- Ambos autocontidos (sem bibliotecas externas), com links entre as abas. Usam dados fictícios até receber `window.DASH_DATA`.

## Regras de ouro (valem para todas as tarefas)

1. **Português do Brasil** em tudo que o usuário vê.
2. **Não inventar campo nem número.** Se um KPI precisa de um campo que não existe, mostre o KPI como pendente e registre a lacuna (doc 07).
3. **Uma definição oficial por KPI** (doc 02). Se encontrar duas versões de uma métrica na base, use a oficial e avise.
4. **Nunca somar ou tirar média de percentuais.** Totais e subtotais recalculam a razão a partir das somas.
5. **Comparações justas:** hoje até a hora X vs. mesmo dia da semana anterior até a hora X; semana fechada vs. semana fechada; mês corrente vs. mesmo número de dias do mês anterior.
6. **Transparência:** toda visão D0 mostra "atualiza a cada 2h" e a hora da última atualização; toda estimativa leva o selo "estimativa" e o sinal "≈".
7. **Dados fictícios só com o selo "Dados fictícios" visível.** Em produção o selo some sozinho (`meta.is_dummy = false`).
8. **Dúvida de negócio → perguntar ao usuário**, não assumir.

## Glossário rápido

| Termo | Significado |
|---|---|
| KA | Key Accounts: grandes grupos e marcas de restaurantes. |
| Grupo → Marca → Loja (shop_id) | Hierarquia das contas. |
| Gerência | Manager responsável por um conjunto de BDs. |
| BD | Business Developer, dono da relação com o grupo. |
| Tier | Classificação do grupo, de 1 a 4. |
| Segmento (ka_type) | ka, cka, sme-a, sme-b, sme-c, sme-d, other-sme. |
| Base de leads | Todas as lojas KA cadastradas, assinadas ou não. |
| Signed | Loja com contrato assinado. |
| RTBO | Loja com as tasks de configuração concluídas (pronta para operar). *Sigla exata a confirmar.* |
| Lançada | Loja que já ficou online pelo menos uma vez. |
| Effective online | Loja efetivamente online pelo critério interno. *Critério a confirmar.* |
| D0 / D-1 | Dado de hoje (atualiza a cada 2h) / dado de ontem. |
| B-duty / B-cancel | Cancelamento por responsabilidade do restaurante. |
