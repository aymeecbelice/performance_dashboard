---
name: ka-especificar-visao
description: Especifica uma nova visão, aba ou KPI das dashboards de Key Accounts antes de construir (pergunta, gráfico, dimensões, métricas, fórmulas, filtros, dependências). Use quando pedirem "quero ver X na dash", "como mostrar Y", "desenhar a aba Z" ou quando a skill ka-construir-dashboard precisar de uma spec.
---

# Especificar visão KA

## Antes de começar

Leia `01_contexto_e_storytelling.md` (camadas e princípios), `02_dicionario_kpis.md`, `03_bases_e_campos.md` e `07_decisoes_e_pendencias.md`.

## Passos

1. **Ache a pergunta.** Reescreva o pedido como a pergunta de negócio que a visão responde e em qual camada ela entra (Agora / Como estamos / Por quê / O que fazer). Se não estiver claro quem usa e para quê, pergunte ao usuário.
2. **Confira se já existe** em alguma aba ou spec. Se sim, proponha ajustar em vez de duplicar.
3. **Escolha a forma** pela tarefa do dado:
   | Tarefa | Forma |
   |---|---|
   | Um número de destaque | card de KPI |
   | Evolução no tempo | linha (1 métrica por gráfico) |
   | Comparar categorias / ranking | barra horizontal ou tabela de gap |
   | Parte de um todo / etapas | funil (barras) |
   | Duas dimensões × intensidade (ex.: marca × hora) | mapa de calor |
   | Lista acionável por loja | tabela hierárquica com filtro de exceção |
4. **Defina métricas** só com KPIs do doc 02. KPI novo → escreva a definição no formato do doc 02 (status Proposta/Hipótese).
5. **Cheque os campos** no doc 03. Campo inexistente → marque como lacuna e indique o caminho (join, campo novo, base nova).
6. **Escreva a spec** no modelo abaixo e mostre ao usuário para aprovar antes de construir.

## Modelo de spec

```markdown
### V<n> · <Nome da visão>
- **Pergunta:** ...
- **Camada / aba:** ...
- **Forma:** <tipo de gráfico> · por quê
- **Dimensões:** ...
- **Métricas:** <KPI (doc 02)> ...
- **Campos calculados (pseudocódigo):** ...
- **Filtros:** padrão da aba + específicos
- **Ordenação:** ...
- **Comparação:** <período justo>
- **Formatação condicional:** limites e ícones
- **Interação:** tooltip, clique, "Ver tabela"
- **Dependências / lacunas:** ...
- **Status do dado:** pronto / precisa de join / precisa de campo novo
```

## Saída

A spec preenchida, adicionada ao doc de spec da aba (`04a_spec_visao_geral_brasil.md`, `04b_spec_agora_d0.md` ou um novo `04c_spec_<aba>.md`), e as lacunas novas no doc 07. Ideias propostas por você (não pedidas pelo usuário) entram marcadas como "nova ideia".
