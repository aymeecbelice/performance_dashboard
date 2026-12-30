'use strict';
const fs = require('fs');
const { performance } = require('perf_hooks');
const [page, file] = process.argv.slice(2);
if (!page || !file) throw new Error('Usage: node benchmark_parse.js <page> <json>');
if (global.gc) global.gc();
const before = process.memoryUsage();
const read0 = performance.now();
const text = fs.readFileSync(file, 'utf8');
const readMs = performance.now() - read0;
const parse0 = performance.now();
const data = JSON.parse(text);
const parseMs = performance.now() - parse0;
const parsed = process.memoryUsage();
let convertMs = 0;
if (page === 'principal') {
  const convert0 = performance.now();
  const typed = {};
  for (const [name, values] of Object.entries(data.metrics)) {
    typed[name] = Float32Array.from(values, value => value == null ? NaN : value);
  }
  global.__typed = typed;
  convertMs = performance.now() - convert0;
}
const ready = process.memoryUsage();
const mb = n => Math.round(n / 1048576 * 100) / 100;
console.log(JSON.stringify({
  read_ms: Math.round(readMs * 10) / 10,
  parse_ms: Math.round(parseMs * 10) / 10,
  convert_ms: Math.round(convertMs * 10) / 10,
  parsed_heap_mb: mb(parsed.heapUsed - before.heapUsed),
  ready_rss_mb: mb(ready.rss - before.rss),
  ready_external_mb: mb(ready.external - before.external),
  bytes: Buffer.byteLength(text)
}));

