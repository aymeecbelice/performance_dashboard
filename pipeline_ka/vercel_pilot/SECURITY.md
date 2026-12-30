# Synthetic Vercel pilot security policy

This directory is a configuration blueprint. It is not authorization to deploy or to transfer company data.

## Allowed

- deterministic synthetic shops, people, cities and KPIs;
- public documentation and locally bundled frontend dependencies;
- team-owned repository and protected Vercel project;
- security and performance test output that contains no company data.

## Forbidden

- real Shop IDs, names, employee identities, targets or operational values;
- source extracts, logs or schemas copied from company systems;
- credentials, tokens, cookies, signed URLs or SSO tickets;
- internal service hostnames or direct Hive/StarRocks connections;
- public or share-link visibility;
- external fonts, scripts or analytics without Cyber approval.

## Required project settings

`vercel.json` cannot configure account-level Deployment Protection. Before deployment, an owner must configure **All Deployments** protection in Vercel and verify anonymous denial for the production URL, generated deployment URL and every preview URL.

The pilot also requires two owners, protected Git branches, environment-scoped secrets, WAF review, deployment inventory and a tested rollback.

Before any build, run:

```powershell
python predeploy_check.py
```

The check fails closed on internal domains, known warehouse namespaces, credential patterns, private keys, extract file types and data JSON without the explicit `SYNTHETIC` classification. It supplements secret scanners and Cyber review; it does not replace them.

## CSP compatibility

The supplied Content Security Policy rejects inline scripts. The pilot build moves JavaScript and the stylesheet into local assets. It permits inline **styles** because the existing chart renderer creates dynamic widths and SVG geometry through style attributes. `script-src` remains restricted to `'self'`; `unsafe-inline` is never enabled for scripts.

