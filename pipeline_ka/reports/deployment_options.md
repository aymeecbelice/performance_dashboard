# Opções de hospedagem — Dashboard KA

**Data da análise:** 30/12/2026  
**Objetivo:** comparar Vercel e alternativas internas para publicar o dashboard KA com atualização automatizada, acesso controlado e baixo custo de manutenção.

## Resumo executivo

As duas opções mais fortes para um piloto são:

1. **Vercel protegido**, pela melhor experiência de desenvolvimento, entrega rápida de arquivos estáticos e separação simples entre interface e payloads.
2. **Yipei full-stack com visibilidade `MEMBERS`**, por oferecer publicação interna, SSO do usuário, banco gerenciado e proxies de API aprovados no mesmo produto.

**Google Apps Script + Drive** continua válido como plano conservador e já conhecido, mas traz mais limites operacionais, sandbox de iframe e dependência do proprietário/deployment do script. **Yipei estático** é a alternativa interna mais simples para preservar o HTML atual, porém não oferece `db`, identidade do usuário ou proxy de API no runtime estático.

Minha recomendação é manter o frontend independente da hospedagem e fazer um piloto A/B: **Vercel protegido vs Yipei full-stack**, ambos alimentados pelo mesmo conjunto de JSONs compactos e pelas mesmas validações. Apps Script fica como fallback de publicação.

## O que aprendemos com o Painel de Metas KA

O site analisado em `painel-metas-ka.vercel.app` usa um padrão eficiente:

- HTML estático de aproximadamente **154 KB**;
- lógica principal inline, aproximadamente **104 KB de JavaScript**;
- dados separados em `data.json` (**0,30 MB**), `problems.json` (**3,17 MB**) e `sales.json` (**4,41 MB**);
- `sales.json` contém **19.627 lojas**;
- cada seção carrega uma família de dados: metas, problemas operacionais e vendas;
- navegação por hash, drilldowns e downloads completos;
- CDN para Three.js e Google Fonts.

Esse padrão é melhor para nossa versão hospedada do que um único HTML de 25–40 MB. A interface pode carregar primeiro e buscar cada payload somente quando a aba for aberta.

### Ideias que vamos adotar

- seletor hierárquico Head → KAM → BD;
- sequência Status → Explicação → Plano de ação;
- score projetado e pontos que faltam por KPI;
- decomposição da variação por região, cidade, grupo e marca;
- ranking de marcas que puxaram para cima e para baixo em valor absoluto;
- comparação semanal ajustada pelos dias disponíveis;
- um bloco de ação por KPI com os casos de maior impacto;
- downloads completos separados das linhas renderizadas;
- payloads separados por domínio e carregamento sob demanda;
- navegação fixa, chips de status, drilldown e tema claro/escuro.

### Ideias que não valem o custo agora

- organograma WebGL/Three.js: visualmente interessante, porém acrescenta dependência externa, acessibilidade inferior e manutenção sem melhorar a decisão operacional;
- arquivos JSON públicos com dados de loja e estrutura de pessoas;
- carregar todas as abas e todos os dados na abertura da página.

## Arquitetura comum aos hosts

```text
app/
  index.html
  assets/app.js
  assets/app.css
  data/manifest.json
  data/core.json
  data/rollout.json
  data/operations.json
  data/cancellations.json
  data/d0.json
```

`manifest.json` informa versão, data de atualização, tamanho, hash e URL de cada payload. O navegador carrega `core.json` no início e busca os demais quando o usuário abre a aba correspondente.

Regras comuns:

- `shop_id` sempre como texto;
- JSON compacto e sem credenciais;
- payload individual preferencialmente abaixo de **15 MB**;
- orçamento total inicial abaixo de **25 MB** por escopo;
- hash SHA-256 e contagem de linhas no manifesto;
- publicação atômica: dados e manifesto entram juntos;
- manter a versão anterior para rollback;
- validações de KPI e comprimento dos arrays antes de publicar;
- frontend sem conhecimento do mecanismo de extração Hive/StarRocks.

## Matriz de decisão

Pontuação: 1 = fraco, 3 = aceitável, 5 = forte. As notas de Yipei refletem as capacidades disponíveis na plataforma; desempenho e limites ainda precisam do piloto.

| Critério | Vercel protegido | Apps Script + Drive | Yipei estático | Yipei full-stack | Data E | Host interno SSO* |
|---|---:|---:|---:|---:|---:|---:|
| Velocidade de implantação | 5 | 3 | 4 | 3 | 2 | 2 |
| Performance de arquivos estáticos | 5 | 2 | 4 | 4 | 3 | 4 |
| Controle de acesso corporativo | 3 | 4 | 5 | 5 | 5 | 5 |
| Atualização automatizada | 5 | 3 | 4 | 4 | 3 | 4 |
| Dados dinâmicos / APIs | 4 | 3 | 1 | 5 | 4 | 5 |
| Rollback e rastreabilidade | 5 | 3 | 4 | 5 | 3 | 4 |
| Baixa dependência de uma pessoa | 4 | 2 | 4 | 4 | 5 | 4 |
| Liberdade de frontend | 5 | 3 | 4 | 5 | 2 | 5 |
| Aderência interna imediata | 2 | 4 | 5 | 5 | 5 | 5 |
| Esforço inicial | 4 | 4 | 4 | 2 | 3 | 1 |

* Host interno SSO é uma categoria condicional. Precisamos identificar serviço, owner, SLA e processo de deploy reais antes de tratá-lo como candidato executável.

## Análise por opção

### 1. Vercel protegido

**Modelo recomendado:** projeto Git, arquivos estáticos ou frontend leve, JSONs separados, URLs relativas e proteção em **All Deployments**.

**Pontos fortes**

- deploy e rollback rápidos por commit;
- CDN e cache de arquivos estáticos;
- previews por alteração;
- excelente experiência para HTML/JS ou React;
- limite oficial de upload estático muito acima de nossa carga: 100 MB no Hobby e 1 GB no Pro;
- permite proteger todas as URLs, incluindo os JSONs, quando configurado corretamente.

**Riscos**

| Risco | Nível | Mecanismo | Mitigação |
|---|---|---|---|
| Dados ficarem públicos | Alto | produção sem `All Deployments` deixa os arquivos acessíveis por URL | ativar proteção antes do primeiro payload real; testar os JSONs em janela anônima |
| Autenticação não ser a identidade corporativa | Alto | Vercel Authentication exige usuários Vercel; Passport/IdP corporativo é Enterprise | confirmar plano e método; se não houver IdP aprovado, limitar piloto a dados sintéticos/agregados |
| Custo ou dependência do plano | Médio | senha custa US$20/mês por projeto no Pro; Passport e Trusted IPs são Enterprise | decidir método de acesso antes de construir; registrar owner e centro de custo |
| Preview ou deployment antigo exposto | Alto | proteção parcial pode cobrir preview e deixar produção descoberta | usar `All Deployments`; revisar domínios antigos e bypass secrets |
| Processo de egress externo | Alto | dados operacionais saem do ambiente interno | classificar payload, obter aprovação aplicável e enviar apenas campos necessários |
| JSON grande no navegador | Médio | CDN melhora transferência, mas não reduz `JSON.parse`/memória | dividir payloads e carregar sob demanda; manter limites medidos |
| Dependências externas | Baixo/Médio | fontes/CDNs podem falhar ou ser bloqueadas | empacotar fontes e bibliotecas no próprio projeto |
| Conta individual virar ponto único | Médio | projeto criado em conta pessoal ou sem equipe | projeto de equipe, dois owners, repositório corporativo e runbook |

**Observação:** o uso por outro analista confirma viabilidade técnica e cria precedente operacional, mas ainda precisamos reproduzir exatamente o plano, a proteção e o processo de aprovação usados por ele.

### 2. Google Apps Script + Drive

**Modelo recomendado:** extrator publica HTML e JSONs em pasta de Drive; Apps Script serve a interface e aplica o acesso do domínio/usuário.

**Pontos fortes**

- padrão já observado no pipeline interno existente;
- integração natural com Drive e contas Google Workspace;
- pode executar como proprietário ou como usuário ativo;
- URL de aplicação simples de compartilhar com usuários autorizados;
- sem infraestrutura de servidor dedicada.

**Riscos**

| Risco | Nível | Mecanismo | Mitigação |
|---|---|---|---|
| Dependência do proprietário | Alto | mudanças de conta/domínio/Shared Drive podem interromper o web app | usar Shared Drive, dois mantenedores e conta/deployment institucional |
| Privilégio excessivo | Alto | “executar como eu” roda todas as chamadas com direitos do deployer | servir somente arquivos autorizados; evitar expor tokens; preferir usuário ativo quando necessário |
| Limites e indisponibilidade por quota | Médio | 6 min por execução, 30 execuções simultâneas por usuário, quotas diárias | não gerar dados durante a visita; pré-calcular e servir arquivos; monitorar execuções |
| Resposta grande | Médio | `UrlFetch` tem limite oficial de 50 MB por chamada | manter cada payload <15 MB e nunca fazer proxy de um monólito |
| Sandbox do frontend | Médio | HTML Service roda em iframe sandbox e exige HTTPS para conteúdo ativo | testar downloads, navegação e workers; manter assets HTTPS ou inline |
| Deploy manual e versionamento menos fluido | Médio | Apps Script não oferece o mesmo fluxo de preview/rollback do Git deploy | manter código no Git, automatizar upload e registrar deployment/version |
| Latência | Médio | cada visita pode passar por Apps Script/Drive | cachear payloads e minimizar chamadas `google.script.run` |

**Melhor uso:** fallback confiável ou primeira versão interna quando o volume de usuários é moderado e os arquivos já são pré-calculados.

### 3. Yipei estático

**Modelo recomendado:** importar o HTML/JS existente, publicar com visibilidade `MEMBERS`, atualizar via Git e snapshot da plataforma.

**Pontos fortes**

- plataforma interna;
- visibilidade formal `PUBLIC`, `MEMBERS` ou `SELF`;
- publicação e preview vinculados a Git;
- baixo esforço para nosso HTML atual;
- menor risco de egress externo.

**Riscos**

| Risco | Nível | Mecanismo | Mitigação |
|---|---|---|---|
| Sem dados dinâmicos nativos | Alto | projeto estático não possui `db`, `useMcp`, upload ou API proxy | publicar JSON junto do snapshot ou escolher full-stack |
| Atualização exige novo snapshot | Médio | dados e código são empacotados na publicação | automatizar commit/push; medir tempo de propagação no piloto |
| Limites/SLA ainda não medidos | Médio | não temos números de payload, concorrência ou cache | piloto com 5, 15 e 25 MB; teste com usuários simultâneos |
| Gestão de membros | Baixo/Médio | acesso depende da lista de membros do projeto | grupo responsável e revisão periódica de membros |

**Melhor uso:** migração rápida e interna do HTML atual com atualização diária ou algumas vezes ao dia.

### 4. Yipei full-stack

**Modelo recomendado:** frontend React/Vite, visibilidade `MEMBERS`, `getCurrentUser()` para identidade, banco da plataforma ou API proxy para dados, ambientes `dev` e `master`.

**Pontos fortes**

- autenticação interna e identidade do usuário atual;
- banco gerenciado;
- proxies de API com credenciais armazenadas pela plataforma;
- possibilidade de filtrar dados por usuário/KAM/BD no servidor;
- preview, ambiente de teste, publicação e rollback por Git;
- evita entregar a base completa a todos os navegadores.

**Riscos**

| Risco | Nível | Mecanismo | Mitigação |
|---|---|---|---|
| Maior reescrita | Alto | o HTML atual precisa virar projeto full-stack | migrar por módulos; preservar cálculos puros e CSS antes de refatorar |
| Dependência da plataforma | Médio | SDK, build OE e modelo de publicação são específicos | criar camada `dataProvider`; manter contratos JSON independentes |
| Operação de dados | Médio | banco/proxy exige schema, permissões e monitoramento | começar read-only; owner técnico e runbook |
| Ticket SSO sensível | Alto | `getCurrentUser()` pode retornar ticket de login | nunca guardar/logar/enviar ao cliente externo; usar proxy aprovado |
| Limites/SLA ainda não medidos | Médio | não temos benchmark do runtime e banco | piloto com as consultas e volumes reais antes da migração completa |

**Melhor uso:** solução interna de médio prazo se quisermos acesso por usuário, payloads filtrados e atualização frequente sem republicar tudo.

### 5. Data E

**Pontos fortes:** governança, permissões e operação já internas; conexão direta com dados; baixa manutenção de infraestrutura pelo time.

**Riscos:** liberdade visual e de interação menor; experiência fragmentada já é o problema que estamos resolvendo; mudanças podem depender de outra fila/time; exportação e storytelling têm limites.

**Melhor uso:** fonte de verdade e fallback operacional, mesmo se o novo frontend estiver em outro host.

### 6. Host interno com SSO/CDN

É conceitualmente a melhor combinação: performance de estático, domínio interno, SSO e controle de rede. Hoje, porém, não temos um serviço confirmado, owner, documentação, SLA ou pipeline. O risco principal é de execução: podemos gastar semanas descobrindo infraestrutura antes de publicar valor. Só entra no piloto se o time indicar uma plataforma oficial já suportada.

## Riscos transversais

| Risco | Impacto | Controle obrigatório |
|---|---|---|
| Usuário autorizado baixar toda a base pelo DevTools | Alto | filtrar payload por escopo no servidor quando houver dados sensíveis; frontend nunca é barreira de segurança |
| Dados antigos permanecerem acessíveis | Alto | retenção e exclusão de versões; proteção de previews e deployments antigos |
| Publicação parcial | Alto | manifesto + hashes; upload atômico; só trocar `current` após validar todos os arquivos |
| KPI divergir do Data E | Alto | reconciliação automática por período e escopo; bloquear publicação em divergência material |
| Shop ID corrompido | Alto | manter texto no Hive/pandas/JSON/Excel |
| Cache mostrar datas diferentes entre arquivos | Médio | versão no nome/URL, manifesto único e `as_of` visível |
| Owner sair do time | Alto | dois owners, conta institucional quando possível, runbook e repositório compartilhado |
| Credenciais no frontend ou Git | Crítico | somente variáveis/proxy/vault; scanner antes de deploy |
| Bibliotecas externas indisponíveis | Médio | empacotar dependências críticas; política CSP e inventário de terceiros |
| Arquivo grande travar notebooks ou celulares | Médio | payloads por domínio, lazy load, paginação/virtualização e limites medidos |

## Piloto recomendado

### Fase 1 — frontend host-neutral

1. Refatorar a cópia do dashboard para carregar `manifest.json` e payloads separados.
2. Adotar navegação, escopo Head/KAM/BD, decomposição de variação e plano de ação.
3. Empacotar dependências localmente; não usar Three.js.
4. Criar uma carga sintética e uma carga real agregada, sem shop-level inicialmente.
5. Medir abertura, troca de aba, memória, exportação e atualização.

### Fase 2 — comparação real

Publicar a mesma build em:

- **Vercel protegido**, com `All Deployments` e método de autenticação documentado;
- **Yipei full-stack dev**, visibilidade `MEMBERS`.

Apps Script + Drive recebe a mesma build como fallback se o esforço for pequeno.

### Critérios de saída

| Critério | Meta |
|---|---:|
| Primeira renderização em rede corporativa | < 3 s |
| Troca de aba já carregada | < 300 ms |
| Payload inicial | < 5 MB |
| Maior payload sob demanda | < 15 MB |
| Atualização sem inconsistência entre arquivos | 100% |
| Acesso anônimo aos dados reais | bloqueado |
| Rollback | < 10 min |
| Reconciliação de KPIs principais | diferença 0 ou explicada |
| Operação sem depender de uma única pessoa | 2 owners + runbook |

## Decisão sugerida

**Curto prazo:** construir a arquitetura dividida e testar Vercel protegido e Yipei full-stack em paralelo.  
**Fallback:** Apps Script + Drive, aproveitando o pipeline já conhecido.  
**Longo prazo:** escolher Vercel se a autenticação/egress estiverem formalmente resolvidos e a velocidade de entrega dominar; escolher Yipei full-stack se identidade interna, segmentação por usuário e menor exposição de dados dominarem.

## Perguntas que fecham a decisão

1. Qual plano e método de proteção o outro analista usa no Vercel?
2. O projeto está numa equipe corporativa ou conta individual?
3. A proteção cobre produção, previews, JSONs e deployments antigos?
4. Qual classificação dos dados que publicaremos: agregados, loja, Shop ID, pessoa e metas?
5. Precisamos filtrar o que cada BD vê ou todos podem receber a base inteira?
6. Qual frequência real: diária, a cada 2 horas ou D0 contínuo?
7. Yipei suporta nosso volume e concorrência com o SLA necessário?
8. Quem serão os dois owners e quem responde por incidentes/rollback?

## Fontes consultadas

- Vercel, **Deployment Protection**: métodos de proteção, escopos e preços. Acesso em 30/12/2026.
- Vercel, **Limits**: uploads estáticos, builds, funções e logs. Acesso em 30/12/2026.
- Google Apps Script, **Web Apps**: deploy, acesso, execução como proprietário/usuário e colaboração. Acesso em 30/12/2026.
- Google Apps Script, **Quotas**: 6 minutos por execução, concorrência e `UrlFetch` de 50 MB. Acesso em 30/12/2026.
- Google Apps Script, **HTML Service Restrictions**: sandbox de iframe e HTTPS obrigatório para conteúdo ativo. Acesso em 30/12/2026.
- Documentação instalada do Yipei: fluxo de Git/publicação, visibilidade `PUBLIC`/`MEMBERS`/`SELF`, identidade SSO, banco e API proxies.
- Inspeção técnica de `https://painel-metas-ka.vercel.app/` em 30/12/2026.
