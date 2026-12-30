# Vercel for the KA Dashboard — presentation case

**Audience:** Data, Backend, Cyber, Frontend and Infrastructure  
**Pilot boundary:** synthetic data only  
**Decision requested:** authorize a time-boxed technical pilot. This is not a request to publish company data.

## Executive position

Vercel can be evaluated safely because the first pilot contains **zero company data, zero company credentials and zero connection to internal databases**. It tests the delivery platform, frontend performance, deployment controls and security configuration with synthetic records shaped like the final contracts.

The safety claim is conditional and testable:

> The synthetic pilot is safe by data scope. A production deployment becomes acceptable only after Cyber validates identity, access, egress, logging, retention and incident-response controls.

Vercel provides useful platform controls: HTTPS/TLS, encryption at rest, deployment protection, role-based access, automatic DDoS mitigation, WAF rules, traffic observability, environment-specific secrets, preview environments and rollback by deployment. Vercel states that it maintains SOC 2, ISO 27001 and other compliance programs. These controls support the case; they do not replace company approval or our application-level authorization.

## Slide 1 — The problem we are solving

- The current KA dashboard is fragmented across Data E views.
- The new dashboard needs one narrative: status → explanation → action.
- The frontend must support drilldowns, exports, responsive interaction and frequent releases.
- The data pipeline already produces compact JSON contracts; hosting should not dictate KPI logic.
- We need a platform that lets Data and Frontend iterate quickly without weakening Cyber controls.

**Decision:** approve a synthetic-data pilot to prove or reject Vercel with evidence.

## Slide 2 — Scope and non-scope

### Included in the pilot

- synthetic shops, cities, brands, KAMs and BDs;
- synthetic KPIs with no derivation from real values;
- static frontend and split JSON payloads;
- protected preview and production URLs;
- security headers, WAF, access tests and rollback;
- performance and cost measurements.

### Explicitly excluded

- Hive, StarRocks or Data E connectivity;
- real Shop IDs, names, cities, employee names or targets;
- database credentials, OAuth tokens or SSO tickets;
- uploads from company systems;
- public sharing;
- any claim that synthetic-pilot approval authorizes real data.

## Slide 3 — Proposed architecture

```mermaid
flowchart LR
    A[Synthetic generator
local/CI] -->|validated JSON| B[Corporate Git repository]
    B --> C[Vercel build]
    C --> D[Protected deployment]
    D --> E[Browser]
    F[Deployment Protection] --> D
    G[WAF + DDoS controls] --> D
    H[Logs and alerts] --> D
```

Production evolution, only after approval:

```mermaid
flowchart LR
    A[Internal data pipeline] --> B[Validation + aggregation]
    B --> C{Cyber-approved egress gate}
    C -->|approved minimum dataset| D[Protected data delivery]
    D --> E[Vercel backend/API]
    E --> F[Authorized browser scope]
    C -->|rejected| G[Internal host]
```

The production design is **outbound publication of an approved dataset**, not a direct Vercel connection into Hive or StarRocks. Internal databases remain unreachable from the public internet.

## Slide 4 — Pillar 1: data integration, backend and Cyber

### Pilot

- Data comes from a deterministic synthetic generator.
- Every record uses invented identifiers and values.
- The repository includes an automated scanner that rejects known company table names, email domains and ID fixtures before deployment.
- No server-side function is required for the first benchmark; the attack surface remains static.

### Production candidate

- Internal ETL performs joins, KPI calculations, aggregation and validation.
- A release job exports only the approved fields and scope.
- The release manifest records version, `as_of`, row count, byte size and SHA-256 hashes.
- Vercel receives no source-table credentials.
- User authorization occurs server-side before any scoped dataset is returned.
- Logs exclude payloads, Shop IDs, tokens and query strings containing business filters.

### Cyber controls

| Concern | Control | Evidence for approval |
|---|---|---|
| Anonymous access | Deployment Protection on **All Deployments** | anonymous requests to HTML, API and JSON return denial |
| Corporate identity | Approved identity method; Passport/IdP if required | Cyber-approved authentication design and test users |
| Public preview leakage | All preview, branch and production URLs protected | inventory scan of all deployments and domains |
| Secrets in source/browser | Vercel Secret environment variables, write-only after save | repository and bundle secret scan |
| Excess data | allowlisted schema and minimum dataset | field-level egress review |
| Browser bypass | server-side authorization per request/scope | negative authorization tests across BD/KAM scopes |
| Network attack | platform DDoS mitigation and project WAF | WAF configuration export and test results |
| Injection/XSS | encoding at all render boundaries; strict CSP | automated security tests and manual review |
| Old versions | retention policy and deployment inventory | documented deletion/retention evidence |
| Incident response | two owners, alerts, rollback and kill switch | timed rollback exercise |

## Slide 5 — Pillar 2: frontend

The frontend case is strong because Vercel is optimized for static and modern web applications:

- global delivery and automatic HTTPS;
- preview deployments per change;
- immutable deployments and rapid rollback;
- split payloads and lazy loading;
- framework-neutral start: our HTML/JS can run before any React migration;
- self-hosted assets, with no Google Fonts or CDN runtime dependency;
- responsive design and accessible tables;
- exports generated from already-authorized data.

### Frontend security baseline

- no `eval`, inline event handlers or dynamic script injection;
- no credentials or internal URLs in bundles;
- strict Content Security Policy;
- `X-Content-Type-Options: nosniff`;
- restrictive `Permissions-Policy`;
- `Referrer-Policy: no-referrer`;
- frame protection;
- Subresource Integrity if an external dependency is exceptionally approved;
- dependency lockfile and vulnerability scan;
- HTML encoding for every untrusted label.

## Slide 6 — Pillar 3: database

**The synthetic pilot needs no database.** This is a security advantage, not a limitation. Static JSON is enough to prove UX, performance and infrastructure.

If production requires dynamic or user-filtered data, database adoption becomes a separate decision:

1. Prefer an approved backend/API that returns pre-aggregated, authorized records.
2. Use a managed database only for approved aggregates or application metadata.
3. Never copy raw operational tables “because storage is available.”
4. Use parameterized queries, least-privilege service identities and separate preview/production databases.
5. Apply retention, backup, deletion and residency requirements to the selected provider.

Vercel Marketplace can provision Postgres, KV and other storage providers, but each provider adds a subprocessor and its own risk assessment. Database approval is therefore **outside the synthetic pilot**.

## Slide 7 — Pillar 4: infrastructure

### Platform capabilities relevant to the case

- team/project RBAC;
- protected preview and production deployments;
- HTTPS/TLS by default;
- encrypted environment variables;
- automatic DDoS mitigation;
- customizable WAF and traffic monitoring;
- separate Development, Preview and Production configuration;
- build and runtime observability;
- Git-based release trail;
- rapid rollback to an immutable deployment.

### Required operating model

- corporate team project, never an analyst’s personal project;
- two owners and named service owner;
- protected `main` branch and pull-request review;
- production deploy only from approved CI;
- secrets scoped by environment;
- no real-data preview deployments;
- monthly access review;
- documented incident contact and shutdown procedure;
- cost alerts and traffic anomaly alerts;
- inventory of domains, deployments, bypass links and automation secrets.

## Slide 8 — Why the current public dashboard is not our security model

The reference site proves performance and frontend feasibility, but it exposes its JSON files without login. We will reuse its interaction ideas, not its exposure pattern.

Our design changes:

| Reference pattern | KA pilot pattern |
|---|---|
| Public HTML and JSON | All deployments protected |
| Large client-visible datasets | synthetic only; later server-authorized minimum scope |
| CDN-hosted scripts/fonts | dependencies bundled with the app |
| No identity boundary | explicit authentication and authorization evidence |
| One analyst’s deployment | team-owned project with two owners |
| Unknown retention | declared retention and deployment inventory |

## Slide 9 — Threat model and residual risk

| Threat | Pilot exposure | Production exposure | Decision |
|---|---:|---:|---|
| Company data disclosure | None by design | High if egress/auth fails | production blocker until Cyber approval |
| Credential leakage | Low | High | secret scanning and server-only secrets mandatory |
| Unauthorized user | Low with synthetic data | High | identity and server authorization mandatory |
| Supply-chain compromise | Medium | Medium/High | lockfile, scanning, minimal dependencies |
| XSS/injection | Medium | High | CSP, encoding and security tests |
| Old preview exposure | Low with synthetic data | High | protection + retention inventory |
| Vendor outage | Medium | Medium | rollback/fallback static package and SLA review |
| Vendor lock-in | Low | Medium | host-neutral JSON contracts and data-provider layer |

No architecture has zero risk. The case is that the pilot has negligible data impact, and production risks have specific controls and measurable gates.

## Slide 10 — Pilot tests

### Functional

- filters, drilldowns and exports;
- Status → explanation → action flow;
- responsive layout and accessibility;
- 5 MB initial payload and 15 MB lazy payload;
- two simultaneous owners can deploy and roll back.

### Security

- anonymous requests denied for every HTML, JSON and API route;
- direct URL access denied without authentication;
- unauthorized scope requests denied server-side;
- no secrets in repository, source maps, bundles or responses;
- CSP blocks unapproved scripts;
- dependency and code scans pass;
- WAF records the controlled test traffic;
- old previews are protected or removed;
- rollback and emergency shutdown complete within 10 minutes.

### Performance and operations

- first useful render under 3 seconds on corporate network;
- loaded-tab interaction under 300 ms;
- deploy and rollback timings recorded;
- cost and bandwidth measured;
- monitoring and alert ownership demonstrated.

## Slide 11 — Stage gates

| Gate | Data allowed | Required approval/evidence |
|---|---|---|
| G0 Local | synthetic | frontend tests pass |
| G1 Vercel pilot | synthetic only | owner, protection and security configuration verified |
| G2 Aggregated experiment | approved non-sensitive aggregates only | Cyber + data owner approve exact fields, destination and audience |
| G3 Controlled production | minimum approved real dataset | identity, server authorization, logs, retention, incident drill |
| G4 Expansion | additional fields/users | fresh review for material scope change |

Failure at any gate keeps the deployment at the previous data class. Approval never inherits automatically from synthetic to real data.

## Slide 12 — Decision request

Approve a **two-week synthetic-data Vercel pilot** with these conditions:

1. Corporate/team-owned Vercel project.
2. All Deployments protected before the first deploy.
3. No company data or credentials.
4. Security headers, WAF and secret scanning enabled.
5. Cyber invited to inspect configuration and test evidence.
6. Written result covering security, frontend, database decision and infrastructure operations.
7. Real data remains a separate decision.

## Talking points for Cyber

- We are asking permission to evaluate a platform with synthetic data, not asking Cyber to accept data egress today.
- The pilot proves controls using negative tests: anonymous access must fail, secret scans must be clean and rollback must work.
- The proposed production path does not open Hive/StarRocks to Vercel. Internal ETL publishes a minimal approved dataset through a controlled egress gate.
- The browser is never treated as an authorization boundary. Real-data filtering happens server-side.
- A database is intentionally absent from the pilot, reducing attack surface.
- Vercel’s certifications and encryption are vendor evidence for due diligence; company Cyber makes the final risk decision.
- If identity, logging, residency or egress requirements cannot be satisfied, the same frontend and contracts move to Yipei or another internal host.

## Evidence sources

- Vercel Deployment Protection: All Deployments, Vercel Authentication, Passport, passwords and trusted IP options.
- Vercel Security overview: shared-responsibility model, HTTPS, DDoS mitigation and WAF.
- Vercel Security page: AES-256 at rest, TLS in transit, SOC 2, ISO 27001 and penetration-testing claims.
- Vercel Environment Variables: encrypted at rest and write-only Secret values.
- Vercel Functions: server-side runtimes, regional configuration and observability.
- Vercel Storage: Blob, Global Config and Marketplace databases.
- Technical inspection of the reference Painel de Metas KA.

All vendor claims must be verified against the contracted plan and reviewed by Cyber before real-data approval.

