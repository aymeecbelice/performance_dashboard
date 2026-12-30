# 05 · Padrão visual e técnico do HTML (identidade 99Food)

> Todas as abas seguem este padrão para parecerem um sistema só. Referência principal: `dashboard/visao_geral_brasil.html`. Copie cabeçalho, tokens, componentes e funções de gráfico em vez de reescrever.

## Regras técnicas

1. **Um HTML autocontido por aba.** CSS e JS inline, **sem bibliotecas externas** (sem CDN): abre sem internet e sem VPN.
2. **Dados separados da lógica.** O HTML lê `window.DASH_DATA` (doc 06). Sem ele, usa `generateDummyData()` e mostra o selo "Dados fictícios".
3. **Cálculo no JS a partir de somas** (`cube()`/`agg()`); nunca percentuais pré-agregados.
4. **Tema claro e escuro** (botão auto / claro / escuro, lembrado no navegador).
5. **Responsivo** de 360px a 1480px: grids de 4 → 2 → 1 coluna; tabelas rolam na horizontal dentro do card.

## Identidade 99Food

- **Amarelo 99** `#FFD400`, **preto** `#111111`, **branco** `#FFFFFF`. Amarelo é acento e destaque, nunca cor de texto sobre branco (contraste baixo).
- **Cabeçalho:** faixa preta com logotipo (quadrado amarelo "99 Food"), sobretítulo amarelo "KA PERFORMANCE TRACKER", título branco, selos e "Dados até". Abaixo, uma **faixa amarela de 5px**.
- **Abas:** fundo branco, aba ativa em negrito com sublinhado amarelo de 3px.
- **Títulos de seção:** barrinha amarela vertical à esquerda.
- **Blocos do scorecard:** cabeçalho amarelo claro com ícone em quadrado preto.
- **Destaques:** faixa preta com itens em cinza escuro e ícones amarelos (bom) ou vermelhos (ruim).
- Cantos arredondados de 14px nos cards, sombra muito leve no tema claro.

## Tokens de cor

| Papel | Claro | Escuro |
|---|---|---|
| Marca (amarelo) | `#FFD400` | `#FFD400` |
| Amarelo claro (fundos de destaque) | `#FFF4B8` | `#3a3310` |
| Lavagem amarela (área de gráfico) | `rgba(255,212,0,.26)` | `rgba(255,212,0,.16)` |
| Fundo da página | `#F5F4EF` | `#0d0d0d` |
| Superfície (cards) | `#FFFFFF` | `#1a1a19` |
| Texto principal | `#111111` | `#f0efec` |
| Texto secundário | `#4d4c48` | `#c3c2b7` |
| Texto apagado / eixos | `#8a8880` | `#8f8d86` |
| Grade | `#ECEAE3` | `#2c2c2a` |
| Linha de base | `#CFCDC4` | `#3e3e3b` |
| **Série principal (linhas e barras)** | `#111111` (preto) | `#FFD400` (amarelo) |
| Série de comparação | `#a3a199` | `#6f6e68` |
| Bom (texto) | `#00731f` | `#2ec22e` |
| Atenção | `#fab219` | `#fab219` |
| Crítico / texto crítico | `#d03b3b` / `#b42f2f` | `#d03b3b` / `#ef7272` |

Regra das séries: no claro, dado em **preto com área amarela**; no escuro, dado em **amarelo**. O ponto da semana/hora de referência é sempre amarelo com contorno.
Se precisar de várias séries categóricas (ex.: comparar 3 marcas), usar nesta ordem fixa: preto/amarelo (série 1), `#2a78d6`, `#eb6834`, `#1baf7a`, `#6250d6`; mais de 5 → agrupar em "Outros" ou um gráfico por série. A cor segue a entidade, não o ranking.

**Cores de status são reservadas** para status e sempre vêm com ícone (! atenção, ▼ crítico) ou texto, nunca só cor.

## Componentes

| Componente | Uso | Regras |
|---|---|---|
| **Card de KPI** | scorecard | nome + (i) · valor grande · Δ vs semana anterior · Δ vs mês anterior · sparkline de 8 semanas com ponto amarelo |
| **Faixa de destaques** | topo da aba | até 4 frases geradas por regra, cada uma com ícone |
| **Linha** | tendência | 2px, área amarela, eixo Y ajustado, crosshair + tooltip, botão "Tabela" |
| **Barras divergentes** | contribuição | positivo série principal, negativo vermelho, valores numa coluna fixa à direita |
| **Funil** | etapas | barras ≤ 20px, última etapa amarela, conversão vs etapa anterior no rótulo |
| **Tabela com total** | Brasil × cidade | linha total fixa no topo (fundo amarelo claro), fundo de célula por status, ordenável, clique filtra |
| **Tabela hierárquica** | Grupo → Marca → Loja | expansível, total recalculado, filtro "só exceções" (aba D0) |
| **Etiquetas de filtro** | filtros ativos | removíveis com ✕ |
| **Selos** | avisos | "Dados fictícios", "estimativa", "campo pendente na D0", "nova ideia" |

## Regras de gráfico

- **Nunca dois eixos Y.** Escalas diferentes → gráficos separados.
- **Barras começam em zero**; linhas podem não começar.
- Funil com etapas de ordens de grandeza diferentes: escala raiz quadrada, avisada no código e na spec.
- Legenda quando houver 2+ séries; uma série só, o título basta.
- Rótulos seletivos (fim da linha, ponta da barra), nunca em todo ponto.
- Texto sempre em cor de texto, nunca na cor da série.
- Tooltip em todo gráfico + alternativa "Ver tabela".
- Números pt-BR: `725.833`, `30,8%`, `R$ 62,82`, `119 mi`. Δ com seta e sinal: `▲ +1,7%`, `▼ −0,11 p.p.`.

## Textos

- Toda seção: título + pergunta que responde.
- Nomes legíveis, nunca nome técnico de campo.
- Datas `ter 17/11`; semanas `S46 · 09/11 a 15/11`.
- Ideias nossas (não pedidas) levam o selo "nova ideia" até o time aprovar.
