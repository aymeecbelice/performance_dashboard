# Vercel synthetic pilot — Cyber control matrix

**Rule:** no company data, identifiers, credentials or internal connectivity are allowed in the pilot.  
**Status vocabulary:** `Not started`, `Configured`, `Tested`, `Accepted`, `Blocked`.

## Approval boundary

Cyber approval for this document authorizes only the synthetic pilot unless the approval explicitly names a different dataset, destination, audience and visibility. Production data requires a new review.

## Controls and evidence

| ID | Domain | Control | Owner | Evidence | Pass condition | Production blocker |
|---|---|---|---|---|---|---|
| DATA-01 | Data | Synthetic generator contains no company-derived values | Data | generator review + sample payload | invented identifiers and values only | Yes |
| DATA-02 | Data | Egress allowlist denies unknown fields | Data/Cyber | schema file + failing negative test | only approved fields can build | Yes |
| DATA-03 | Data | Payload manifest records version, rows, bytes and SHA-256 | Data | deployed manifest | hashes match all payloads | Yes |
| DATA-04 | Data | Data minimization review | Data owner | signed field inventory | every field has business purpose | Yes |
| DATA-05 | Data | Retention and deletion rules | Data/Infra | policy + deletion test | old data/deployments removed on schedule | Yes |
| IAM-01 | Identity | All Deployments protection | Infra | anonymous HTTP test matrix | every route denies anonymous access | Yes |
| IAM-02 | Identity | Corporate-approved authentication | Cyber/Infra | architecture decision | named users/groups authenticated | Yes |
| IAM-03 | Authorization | Server-side scope enforcement | Backend | BD/KAM cross-scope negative tests | unauthorized rows never returned | Yes |
| IAM-04 | Administration | Team-owned project with two owners | Infra | project membership export | no personal single point of failure | Yes |
| IAM-05 | Administration | Least-privilege RBAC | Infra/Cyber | role matrix | deploy/admin access limited | Yes |
| APP-01 | Frontend | Strict Content Security Policy | Frontend/Cyber | response headers + browser violation report | only local approved resources execute | Yes |
| APP-02 | Frontend | Contextual output encoding | Frontend | XSS test suite | payload labels cannot execute HTML/JS | Yes |
| APP-03 | Frontend | No secrets/internal URLs in bundles | Frontend | bundle and repository scan | zero findings | Yes |
| APP-04 | Supply chain | Locked and scanned dependencies | Frontend/Cyber | lockfile + scan report | no unresolved critical/high findings | Yes |
| APP-05 | Frontend | Self-host critical libraries/fonts | Frontend | network capture | no unapproved third-party runtime calls | No |
| SEC-01 | Network | Automatic HTTPS/TLS | Vercel/Infra | TLS scan | valid certificate; HTTP redirects | Yes |
| SEC-02 | Network | WAF policy and DDoS controls | Cyber/Infra | WAF export + controlled tests | block/challenge rules operate | Yes |
| SEC-03 | Secrets | Secrets stored as server-side Secret variables | Backend/Infra | config review | no browser/build exposure | Yes |
| SEC-04 | Secrets | Rotation and revocation runbook | Infra | timed exercise | secret revoked without code change | Yes |
| SEC-05 | Preview | Preview/branch URLs protected | Infra | deployment inventory scan | no unprotected alternate URL | Yes |
| SEC-06 | Bypass | Automation/share bypass secrets inventoried | Infra/Cyber | settings export | owners and expiry documented | Yes |
| LOG-01 | Logging | Access, WAF and function error visibility | Infra/Cyber | screenshots/export + test event | event can be found end-to-end | Yes |
| LOG-02 | Logging | Logs exclude sensitive payloads/tokens | Backend/Cyber | log review | no prohibited values | Yes |
| LOG-03 | Alerting | Traffic, error and cost alerts | Infra | forced alert test | named responder receives alert | No |
| OPS-01 | Release | Protected branch and reviewed deployment | Frontend/Infra | repository rules | direct unreviewed production deploy blocked | Yes |
| OPS-02 | Release | Separate preview and production secrets | Infra | environment settings | no production secret in preview | Yes |
| OPS-03 | Rollback | Immutable version and rollback drill | Infra/Frontend | timed drill | service restored <10 min | Yes |
| OPS-04 | Incident | Emergency shutdown/deny-all procedure | Cyber/Infra | timed drill | access disabled <10 min | Yes |
| OPS-05 | Continuity | Host-neutral build artifact | Frontend | local/internal-host smoke test | same app runs outside Vercel | No |
| DB-01 | Database | Pilot has no database | Architecture | deployment inventory | no DB/storage integration installed | Yes for pilot |
| DB-02 | Database | Separate production DB review | Data/Cyber | provider, region, schema, retention review | explicit approval | Yes |
| DB-03 | Database | Parameterized queries and least privilege | Backend | code tests + DB role export | no string-built SQL; read-only where possible | Yes |
| VEND-01 | Vendor | Contracted plan capabilities confirmed | Procurement/Infra | plan/feature inventory | required auth/log features available | Yes |
| VEND-02 | Vendor | Compliance/subprocessor review | Cyber/Legal | vendor due-diligence record | accepted for proposed data class | Yes |
| VEND-03 | Vendor | Data location and residency decision | Cyber/Legal | documented architecture | requirements satisfied | Yes |

## Required negative tests

1. Anonymous browser requests `index.html`, every JSON file and every API endpoint. All fail closed.
2. Authenticated BD A requests BD B’s scope by changing URL/query/body. No BD B row is returned.
3. A synthetic label contains `<img src=x onerror=...>` and script syntax. It renders only as text.
4. A fake credential is committed in a test branch. CI blocks the build.
5. A dependency with a known critical vulnerability is introduced in a test branch. CI blocks the build.
6. An old preview URL is requested after retention cleanup. It is denied or absent.
7. A deploy introduces a visible defect. Rollback restores the previous version within 10 minutes.
8. The deny-all emergency control is activated and verified.
9. Logs are reviewed after tests. They contain event metadata but no payload or secrets.
10. A payload includes an unapproved field. The egress allowlist rejects it.

## Pilot exit report

The report must state:

- exact Vercel plan and protection method;
- project owners and roles;
- all deployed domains and preview URLs;
- synthetic payload sizes and performance;
- control status and evidence links;
- cost observed and projected;
- unresolved risks and residual risk owner;
- recommendation: stop, extend synthetic pilot, approve aggregate gate, or move to internal hosting.

