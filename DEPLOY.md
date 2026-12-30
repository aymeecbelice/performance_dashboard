# Deploying KA Performance Dashboard on Vercel

## 1. Vercel Project Settings
- **Framework Preset:** `Other`
- **Root Directory:** `./` (repository root)
- **Build Command:** `npm run verify` (configured in `vercel.json`)
- **Output Directory:** `dist` (configured in `vercel.json`)
- **Install Command:** `npm install` (zero external dependencies)
- **Node.js Version:** `20.x` or `22.x` (`>=18.0.0`)

## 2. Environment Variables
Configure in **Vercel Project -> Settings -> Environment Variables**:

| Variable | Required | Default | Environments | Notes |
|---|---|---|---|---|
| `DASHBOARD_MODE` | No | `synthetic` | All | Keep `synthetic` until Cyber/data-owner egress gate is signed off |
| `DASHBOARD_PILOT_BANNER` | No | `true` | All | Shows top `PILOTO SINTÉTICO` status banner |
| `DASHBOARD_SHOW_V2_TABS` | No | `false` | Preview / Prod | Enables `Promoção` tab and `Agora (D0)` link in main navigation |
| `DASHBOARD_SELF_SERVICE_URL` | No | *(empty)* | Production | Optional `https://` link to internal Data E Self-Service |
| `DASHBOARD_D0_URL` | No | `/agora_d0` | All | Clean URL route to Agora (D0) |

> Do not add database credentials, Hive/StarRocks connection strings, or OAuth tokens to Vercel. Production data delivery (when approved) uses pre-aggregated, outbound-validated JSON payloads within the 25 MB operational budget.

## 3. Auth & Internal Access Control (Mandatory Before Sharing)
Static files and `/data/*.json` payloads rely on Vercel's edge authentication layer:
1. Ensure the project lives under a **corporate Vercel Team** with **at least two owners** (not an individual personal account).
2. Navigate to **Project -> Settings -> Deployment Protection**.
3. Enable **Vercel Authentication** (or Enterprise **SSO / Passport** if available on your plan) and set scope to **All Deployments** (covering Production, Preview branches, and generated `*.vercel.app` URLs).
4. Disable public share links and inventory any automation bypass secrets with an explicit owner and expiration date.
5. Verify in an incognito browser window that anonymous requests to `/`, `/agora_d0`, and `/data/sample.json` return an authentication challenge or denial.

## 4. Custom Domain & Security Headers
- Attach an approved internal/corporate subdomain under **Project -> Settings -> Domains**; Vercel provisions TLS certificates and enforces HTTPS.
- `vercel.json` sets `Content-Security-Policy` (`script-src 'self'`, `frame-ancestors 'none'`), `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, `Referrer-Policy: no-referrer`, `X-Robots-Tag: noindex, nofollow, noarchive`, and `Cache-Control: private, no-store, max-age=0` on `/data/*`.
