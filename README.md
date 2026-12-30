# KA Performance Dashboard

Internal Key Accounts (KA) Performance Dashboard source repository, ready for GitHub and protected Vercel deployment.

## Quick Start (Local Build & Preview)

Requires **Node.js >= 18** (no external `npm` packages needed):

```bash
# Run syntax check, static build into ./dist, and fail-closed security/CSP check
CI=true npm run verify

# Serve ./dist locally with Vercel cleanUrls and security headers (defaults to http://127.0.0.1:4317)
npm start
```

## Repository Structure

- `scripts/`: Zero-dependency Node.js build (`build.mjs`), fail-closed CSP/secret verifier (`predeploy-check.mjs`), and local preview server (`dev-server.mjs`).
- `vercel.json` & `package.json`: Root Vercel build configuration and security headers.
- `DEPLOY.md` & `.env.example`: Vercel setup instructions, Deployment Protection checklist, and environment variable template.
- `dashboard/`: Reference self-contained HTML templates (`visao_geral_brasil.html`, `agora_d0.html`).
- `pipeline_ka/`: Offline Python data-injection, synthetic capacity benchmarks, Cyber control matrix, and pilot scripts.
- `knowledge_base/` & `skills/`: KPI dictionary, data contracts, visual standards, and project skills.

## Data & Security Policy

Do not commit real company extracts, credentials, tokens, production payloads, or employee/shop-level datasets. Keep the GitHub repository **Private** and enable **Deployment Protection -> All Deployments** in Vercel before sharing any URL. See [`DEPLOY.md`](./DEPLOY.md) and [`pipeline_ka/vercel_pilot/SECURITY.md`](./pipeline_ka/vercel_pilot/SECURITY.md).
