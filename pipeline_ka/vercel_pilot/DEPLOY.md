# Deploy the synthetic KA pilot to Vercel

## Prerequisite

Create or connect a Vercel account using the corporate identity. Account creation requires the human user to accept Vercel's Terms of Service and Privacy Notice.

## Before upload

```powershell
python build_pilot.py
python predeploy_check.py
```

Upload the **contents of `dist/`** as one project. Do not upload the wider workspace or any source extracts.

## Protection before sharing

1. Open Project → Settings → Deployment Protection.
2. Select **All Deployments**.
3. Choose the approved authentication method.
4. Confirm production, generated deployment URLs, previews and direct `/data/sample.json` access require authentication.
5. Keep the project team-owned and add a second owner.
6. Do not enable public share links or automation bypasses without recording an owner and expiry.

## Acceptance tests

- Anonymous `index.html` request is denied.
- Anonymous `/data/sample.json` request is denied.
- Authenticated page shows **PILOTO SINTÉTICO**.
- Visão Brasil, Gerência, Grupo/Marca and Cancelamentos render.
- Response headers include CSP, `nosniff`, `DENY`, `no-referrer` and restrictive Permissions Policy.
- `/data/sample.json` includes `data_classification: SYNTHETIC` and `contains_company_data: false`.

Do not replace the synthetic data or enable real-data injection. That requires the separate Cyber and data-owner gate described in the control matrix.
