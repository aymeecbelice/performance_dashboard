#!/usr/bin/env node
/**
 * Fail-closed CI and pre-deploy verification for Vercel builds.
 */

import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const ROOT = path.resolve(__dirname, '..');
const DIST = path.join(ROOT, 'dist');
const MODE = (process.env.DASHBOARD_MODE || 'synthetic').trim().toLowerCase();

const TEXT_SUFFIXES = new Set(['.html', '.css', '.js', '.mjs', '.json', '.txt', '.md']);
const FORBIDDEN_SUFFIXES = new Set([
  '.parquet', '.orc', '.avro', '.xlsx', '.xls', '.csv', '.tsv',
  '.pem', '.key', '.p12', '.pfx', '.env'
]);

const ALWAYS_FORBIDDEN_PATTERNS = [
  ['private key', /-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----/],
  [
    'assigned secret/credential',
    /(?:password|passwd|api[_-]?key|access[_-]?token|refresh[_-]?token|client[_-]?secret)\s*[:=]\s*['"][^'"\r\n]{8,}/i
  ],
  ['Vercel token assignment', /(?:VERCEL_TOKEN|vercel[_-]?token)\s*[:=]/i],
  ['control character \\x01 artifact', /\x01/]
];

const SYNTHETIC_ONLY_PATTERNS = [
  ['company email/domain', /(?:@|https?:\/\/[^/\s'"]*)(?:didiglobal|didichuxing|xiaojukeji)\.com/i],
  ['internal intra hostname', /https?:\/\/[^\s'"]*\.intra\.(?:didiglobal|xiaojukeji)\.com/i],
  ['warehouse table namespace', /(?:planning_food_brazil|soda_international_dw_br|risk_international)\./i]
];

const REQUIRED_DIST_FILES = [
  'index.html',
  'agora_d0.html',
  path.join('assets', 'app.css'),
  path.join('assets', 'app.js'),
  path.join('assets', 'agora_d0.css'),
  path.join('assets', 'agora_d0.js')
];

function walk(dir) {
  const results = [];
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) results.push(...walk(full));
    else if (entry.isFile()) results.push(full);
  }
  return results;
}

function checkHtmlCspSafety(rel, html, errors) {
  const scriptTags = [...html.matchAll(/<script\b([^>]*)>([\s\S]*?)<\/script>/gi)];
  for (const match of scriptTags) {
    const attrs = match[1] || '';
    const body = (match[2] || '').trim();
    if (!/\bsrc\s*=\s*["'][^"']+["']/i.test(attrs) || body.length > 0) {
      errors.push(`${rel}: inline <script> detected (violates CSP script-src 'self')`);
    }
  }
  if (/<[a-zA-Z][^>]*\bon(?:click|change|input|submit|keydown|keyup|load|error)\s*=/i.test(html)) {
    errors.push(`${rel}: inline HTML event handler attribute detected (violates CSP script-src 'self')`);
  }
}

function main() {
  const errors = [];
  if (!fs.existsSync(DIST)) {
    console.error(`PREDEPLOY CHECK FAILED: ${DIST} does not exist. Run "npm run build" first.`);
    process.exit(1);
  }

  for (const req of REQUIRED_DIST_FILES) {
    if (!fs.existsSync(path.join(DIST, req))) {
      errors.push(`Missing required build artifact: dist/${req}`);
    }
  }

  const files = walk(DIST);
  for (const filePath of files) {
    const rel = path.relative(ROOT, filePath);
    const ext = path.extname(filePath).toLowerCase();
    const lowerBase = path.basename(filePath).toLowerCase();

    if (FORBIDDEN_SUFFIXES.has(ext) || lowerBase.startsWith('.env')) {
      errors.push(`${rel}: forbidden file type/name in deploy output`);
      continue;
    }
    if (!TEXT_SUFFIXES.has(ext)) continue;

    const text = fs.readFileSync(filePath, 'utf8');
    for (const [label, regex] of ALWAYS_FORBIDDEN_PATTERNS) {
      if (regex.test(text)) errors.push(`${rel}: matched forbidden pattern (${label})`);
    }
    if (MODE === 'synthetic') {
      for (const [label, regex] of SYNTHETIC_ONLY_PATTERNS) {
        if (regex.test(text)) errors.push(`${rel}: matched forbidden pattern in synthetic mode (${label})`);
      }
    }

    if (ext === '.html') checkHtmlCspSafety(rel, text, errors);

    if (ext === '.js') {
      try {
        execFileSync(process.execPath, ['--check', filePath], { stdio: 'pipe' });
      } catch (err) {
        errors.push(`${rel}: JavaScript syntax error (${err.message})`);
      }
    }

    if (ext === '.json') {
      try {
        const parsed = JSON.parse(text);
        if (MODE === 'synthetic' && path.basename(path.dirname(filePath)) === 'data') {
          if (parsed?.meta?.data_classification !== 'SYNTHETIC') {
            errors.push(`${rel}: meta.data_classification must equal "SYNTHETIC"`);
          }
          if (parsed?.meta?.contains_company_data !== false) {
            errors.push(`${rel}: meta.contains_company_data must equal false`);
          }
        }
      } catch (err) {
        errors.push(`${rel}: invalid JSON (${err.message})`);
      }
    }
  }

  if (errors.length > 0) {
    console.error('PREDEPLOY CHECK FAILED:');
    for (const e of errors) console.error(`- ${e}`);
    process.exit(1);
  }
  console.log(`PREDEPLOY CHECK PASSED: ${files.length} built files verified (mode=${MODE})`);
}

main();
