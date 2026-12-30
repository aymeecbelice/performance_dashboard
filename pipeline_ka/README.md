# Pipeline KA

Cópia independente dos templates e base para o pipeline dos dashboards KA. Não contém credenciais, tokens, IDs de Drive ou dependências da pasta do Victor.

## Estrutura

- `templates/`: cópias renomeadas dos quatro HTMLs. A dash principal e Agora (D0) são as páginas ativas; RTBO e Self-Service permanecem como referência.
- `queries/profile_sources.sql`: consultas Hive somente leitura para confirmar grão, cobertura, volume e motivos de cancelamento.
- `config_ka.py`: tabelas e limites de tamanho, sem segredos.
- `inject_data.py`: valida o JSON, protege `</script>` e injeta `window.DASH_DATA` no HTML.
- `benchmark_capacity.py`: gera cargas sintéticas e repete o teste de capacidade.
- `reports/capacity_report.md`: resultado medido e regra de produção.
- `reports/deployment_options.md`: comparação de Vercel, Apps Script/Drive, Yipei e alternativas internas, com riscos e piloto recomendado.
- `reports/vercel_case_presentation.md`: caso de uso para um piloto Vercel com dados sintéticos, organizado por Backend/Cyber, Frontend, Database e Infrastructure.
- `reports/vercel_cyber_control_matrix.md`: controles, evidências, testes negativos e bloqueios antes de qualquer dado real.
- `vercel_pilot/`: configuração de headers e política de segurança para o piloto sintético; ainda não é um deployment.
- `vercel_pilot/dist/`: pacote construído e validado para upload; `DEPLOY.md` contém a proteção e os testes obrigatórios após criar a conta Vercel.

## Fluxo previsto no notebook

1. Rodar as consultas de perfil e registrar os resultados.
2. Extrair em processos separados e salvar Parquet intermediário. `shop_id` fica como texto.
3. Montar um JSON compacto por página/escopo.
4. Validar totais, comprimentos dos arrays e tamanho do payload.
5. Injetar no template e publicar no novo destino interno.

Exemplo de injeção:

```powershell
python inject_data.py templates/ka_principal.html dados/principal.json output/ka_principal.html
```

O comando bloqueia payloads acima de 40 MB. Entre 25 e 40 MB, exige `--allow-large` após revisão consciente.

## Decisão de arquitetura

A dash principal não deve carregar o histórico completo de todas as lojas em formato loja × dia × 26 métricas. Começaremos por 90 dias e uma gerência por arquivo, medindo o JSON final. Brasil inteiro só será publicado se ficar dentro do orçamento. Agora (D0) cabe com cerca de 25 mil lojas detalhadas; os outros segmentos continuam agregados em `seg_city`.
