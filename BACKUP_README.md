# KA Dashboard project backup

This repository is the complete working source for the 99Food KA dashboard project. It includes the dashboard HTML files, specifications, data contracts, pipeline source, capacity studies, deployment studies, synthetic Vercel pilot, visual references and project-specific skills.

## Source of truth

- `dashboard/`: current dashboard HTML files.
- `knowledge_base/`: product decisions, KPI definitions, data sources, specifications and contracts.
- `pipeline_ka/`: extraction/injection utilities, source profiling SQL, benchmarks, reports and deployment pilot source.
- `skills/`: project-specific SmartWork skills.
- `pitch/img/`: visual references for the dashboards.
- `contexto_projeto_dashboards_KA_DataE.md`: original project context.

## Generated files

The following are intentionally excluded because they can be regenerated:

- Python caches;
- `pipeline_ka/benchmark_work/`;
- `pipeline_ka/vercel_pilot/dist/`;
- local Vercel/npm state;
- ZIP archives.

Run `python pipeline_ka/vercel_pilot/build_pilot.py` to regenerate the Vercel synthetic pilot.

## Data policy

This repository contains project documentation and code. Do not commit real extracts, credentials, tokens, production payloads or employee/shop-level datasets. Keep the GitHub repository private and follow the applicable company approval path for external source hosting.
