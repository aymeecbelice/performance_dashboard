#!/usr/bin/env node
/**
 * Build deployable static assets for Vercel into ./dist.
 *
 * Extracts inline <style> and <script> blocks into external /assets/*.css and
 * /assets/*.js files so the application runs under a strict Content-Security-Policy
 * (`script-src 'self'` without `'unsafe-inline'`).
 *
 * Zero external npm dependencies; runs on Node.js >= 18.
 */

import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const ROOT = path.resolve(__dirname, '..');
const DIST = path.join(ROOT, 'dist');
const TEMPLATES = path.join(ROOT, 'pipeline_ka', 'templates');
const SAMPLE_JSON = path.join(ROOT, 'pipeline_ka', 'vercel_pilot', 'data', 'sample.json');

const MAX_RAW_MB = 40;
const WARN_RAW_MB = 25;

function parseBool(val, fallback) {
  if (val === undefined || val === '') return fallback;
  return ['1', 'true', 'yes', 'on'].includes(String(val).trim().toLowerCase());
}

const MODE = (process.env.DASHBOARD_MODE || 'synthetic').trim().toLowerCase();
if (!['synthetic', 'injected'].includes(MODE)) {
  throw new Error(`Invalid DASHBOARD_MODE="${MODE}". Expected "synthetic" or "injected".`);
}

const SHOW_PILOT_BANNER = parseBool(process.env.DASHBOARD_PILOT_BANNER, MODE === 'synthetic');
const SHOW_V2_TABS = parseBool(process.env.DASHBOARD_SHOW_V2_TABS, false);
const SELF_SERVICE_URL = (process.env.DASHBOARD_SELF_SERVICE_URL || '').trim();
const D0_URL = (process.env.DASHBOARD_D0_URL || '/agora_d0').trim();
const ALLOW_LARGE = parseBool(process.env.DASHBOARD_ALLOW_LARGE_PAYLOAD, false);

if (SELF_SERVICE_URL && !/^https:\/\//i.test(SELF_SERVICE_URL)) {
  throw new Error('DASHBOARD_SELF_SERVICE_URL must start with https:// when configured.');
}

const BANNER_HTML =
  '<div class="pilot-banner" role="status"><strong>PILOTO SINTÉTICO</strong>' +
  '<span>Sem dados da empresa · avaliação técnica de Vercel</span></div>';

const BANNER_CSS =
  '\n.pilot-banner{position:sticky;top:0;z-index:1000;display:flex;justify-content:center;' +
  'gap:10px;align-items:center;padding:8px 16px;background:#161616;color:#fff;font-size:12px;' +
  'letter-spacing:.02em}.pilot-banner strong{color:#FFD400}.pilot-banner span{color:#ddd}' +
  '@media(max-width:640px){.pilot-banner{position:relative;flex-wrap:wrap;text-align:center}}\n';

function loadValidatedPayload(envName) {
  const relOrAbs = (process.env[envName] || '').trim();
  if (!relOrAbs) return null;
  const full = path.resolve(ROOT, relOrAbs);
  const raw = fs.readFileSync(full, 'utf8');
  const sizeMb = Buffer.byteLength(raw, 'utf8') / 1048576;
  if (sizeMb > MAX_RAW_MB) {
    throw new Error(`${envName} payload is ${sizeMb.toFixed(2)} MB (hard limit ${MAX_RAW_MB} MB).`);
  }
  if (sizeMb > WARN_RAW_MB && !ALLOW_LARGE) {
    throw new Error(
      `${envName} payload is ${sizeMb.toFixed(2)} MB (warning limit ${WARN_RAW_MB} MB). ` +
        'Set DASHBOARD_ALLOW_LARGE_PAYLOAD=true only after capacity review.'
    );
  }
  const parsed = JSON.parse(raw);
  return JSON.stringify(parsed).replace(/<\/script/gi, '<\\/script');
}

function extractSingleStyle(html, label) {
  const match = html.match(/<style>([\s\S]*?)<\/style>/i);
  if (!match) throw new Error(`${label}: missing <style> block`);
  return { css: match[1].trim() + '\n', fullMatch: match[0] };
}

function injectBannerIfEnabled(html) {
  if (!SHOW_PILOT_BANNER) return html;
  let count = 0;
  const out = html.replace(/(<main(?:\s[^>]*)?>)/i, (m) => {
    count += 1;
    return `${BANNER_HTML}\n${m}`;
  });
  if (count !== 1) throw new Error('Expected exactly one <main> element for pilot banner insertion');
  return out;
}

function buildPrincipal() {
  const srcPath = path.join(TEMPLATES, 'ka_principal.html');
  let html = fs.readFileSync(srcPath, 'utf8');
  const { css: rawCss, fullMatch: styleBlock } = extractSingleStyle(html, 'ka_principal.html');

  html = html.replace(
    /<!-- ===== PONTO DE INJEÇÃO DOS DADOS REAIS =====[\s\S]*?-->/,
    MODE === 'synthetic'
      ? '<!-- SYNTHETIC MODE: real-data injection disabled at build time. -->'
      : '<!-- INJECTED MODE: pre-validated payload loaded via external script. -->'
  );

  const scriptMatches = [...html.matchAll(/<script>([\s\S]*?)<\/script>/gi)];
  if (scriptMatches.length !== 1) {
    throw new Error(`ka_principal.html: expected 1 executable <script> block, found ${scriptMatches.length}`);
  }
  let js = scriptMatches[0][1].trim() + '\n';

  js = js.replace(/SHOW_V2_TABS:\s*(?:true|false)/, `SHOW_V2_TABS: ${SHOW_V2_TABS}`);
  js = js.replace(/SELF_SERVICE_URL:\s*'[^']*'/, `SELF_SERVICE_URL: ${JSON.stringify(SELF_SERVICE_URL)}`);
  js = js.replace(/D0_URL:\s*'[^']*'/, `D0_URL: ${JSON.stringify(D0_URL)}`);

  const scriptTags = [];
  if (MODE === 'injected') {
    const payloadJson = loadValidatedPayload('DASHBOARD_PRINCIPAL_PAYLOAD_PATH');
    if (payloadJson) {
      fs.writeFileSync(path.join(DIST, 'assets', 'principal-data.js'), `window.DASH_DATA=${payloadJson};\n`, 'utf8');
      scriptTags.push('<script src="/assets/principal-data.js" defer></script>');
    }
  }
  scriptTags.push('<script src="/assets/app.js" defer></script>');

  html = html.replace(styleBlock, '<link rel="stylesheet" href="/assets/app.css">');
  html = html.replace(scriptMatches[0][0], scriptTags.join('\n'));
  html = injectBannerIfEnabled(html);

  if (SHOW_PILOT_BANNER) {
    html = html.replace('<title>KA Performance Tracker</title>', '<title>KA Dashboard · Piloto sintético</title>');
  }

  fs.writeFileSync(path.join(DIST, 'index.html'), html, 'utf8');
  fs.writeFileSync(path.join(DIST, 'assets', 'app.css'), SHOW_PILOT_BANNER ? rawCss + BANNER_CSS : rawCss, 'utf8');
  fs.writeFileSync(path.join(DIST, 'assets', 'app.js'), js, 'utf8');
}

function buildAgoraD0() {
  const srcPath = path.join(TEMPLATES, 'ka_agora_d0.html');
  let html = fs.readFileSync(srcPath, 'utf8');
  const { css: rawCss, fullMatch: styleBlock } = extractSingleStyle(html, 'ka_agora_d0.html');

  html = html.replace(
    /<!-- ===== PONTO DE INJEÇÃO DOS DADOS REAIS =====[\s\S]*?-->/,
    MODE === 'synthetic'
      ? '<!-- SYNTHETIC MODE: real-data injection disabled at build time. -->'
      : '<!-- INJECTED MODE: pre-validated payload loaded via external script. -->'
  );

  html = html.replace(/href="visao_geral_brasil\.html(#[^"]*)"/g, 'href="/$1"');
  html = html.replace(/href="visao_geral_brasil\.html"/g, 'href="/"');

  const scriptMatches = [...html.matchAll(/<script>([\s\S]*?)<\/script>/gi)];
  if (scriptMatches.length < 1) {
    throw new Error('ka_agora_d0.html: expected at least 1 executable <script> block');
  }

  let js = scriptMatches.map((m) => m[1].trim()).join('\n\n') + '\n';
  js = js.replace(/var url='';/, `var url=${JSON.stringify(SELF_SERVICE_URL)};`);

  for (let i = 0; i < scriptMatches.length - 1; i += 1) {
    html = html.replace(scriptMatches[i][0], '');
  }

  const scriptTags = [];
  if (MODE === 'injected') {
    const payloadJson = loadValidatedPayload('DASHBOARD_AGORA_D0_PAYLOAD_PATH');
    if (payloadJson) {
      fs.writeFileSync(path.join(DIST, 'assets', 'agora-d0-data.js'), `window.DASH_DATA=${payloadJson};\n`, 'utf8');
      scriptTags.push('<script src="/assets/agora-d0-data.js" defer></script>');
    }
  }
  scriptTags.push('<script src="/assets/agora_d0.js" defer></script>');

  html = html.replace(styleBlock, '<link rel="stylesheet" href="/assets/agora_d0.css">');
  html = html.replace(scriptMatches[scriptMatches.length - 1][0], scriptTags.join('\n'));
  html = injectBannerIfEnabled(html);

  if (SHOW_PILOT_BANNER) {
    html = html.replace('<title>KA · Agora (D0)</title>', '<title>KA · Agora (D0) · Piloto sintético</title>');
  }

  fs.writeFileSync(path.join(DIST, 'agora_d0.html'), html, 'utf8');
  fs.writeFileSync(path.join(DIST, 'assets', 'agora_d0.css'), SHOW_PILOT_BANNER ? rawCss + BANNER_CSS : rawCss, 'utf8');
  fs.writeFileSync(path.join(DIST, 'assets', 'agora_d0.js'), js, 'utf8');
}

function main() {
  fs.rmSync(DIST, { recursive: true, force: true });
  fs.mkdirSync(path.join(DIST, 'assets'), { recursive: true });
  fs.mkdirSync(path.join(DIST, 'data'), { recursive: true });

  buildPrincipal();
  buildAgoraD0();

  if (fs.existsSync(SAMPLE_JSON)) {
    fs.copyFileSync(SAMPLE_JSON, path.join(DIST, 'data', 'sample.json'));
  }

  console.log(
    `Built static bundle in ${DIST} (mode=${MODE}, pilotBanner=${SHOW_PILOT_BANNER}, showV2Tabs=${SHOW_V2_TABS})`
  );
}

main();
