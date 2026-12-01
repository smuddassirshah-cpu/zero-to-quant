#!/usr/bin/env node
/* Helper of backtest-L1-3-concepts-r3.py (concept audit, backtest L1 to L3, round 3). Grades wrong programs through the page's own
   harness and grader under the local Pyodide (app/tools/code-runner.mjs), and prints one JSON line: [{ name, key, error }], where key is
   "pass", "test-N" (the first failing hidden test, as the page keys its feedback) or "error".
     node backtest-L1-3-concepts-r3-mutants.mjs <pkgs> <mutants.json>
   mutants.json: [{ file, path, name, src }], file under app/content/courses/backtest, path such as screens[5] or items[1]. */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { makeRunner } from '../../app/tools/code-runner.mjs';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(HERE, '..', '..', 'app');
const [pkgs, inFile] = process.argv.slice(2);
const items = JSON.parse(fs.readFileSync(inFile, 'utf8'));
const docs = new Map();
const widget = (file, p) => {
  if (!docs.has(file)) docs.set(file, JSON.parse(fs.readFileSync(path.join(root, 'content', 'courses', 'backtest', file), 'utf8')));
  let v = docs.get(file);
  for (const part of p.match(/[^.[\]]+|\[\d+\]/g)) v = part.startsWith('[') ? v[Number(part.slice(1, -1))] : v[part];
  return v.widget;
};
const runner = makeRunner({ pkgs: path.resolve(pkgs), root, jobs: 3 });
const out = await Promise.all(items.map(async (m) => {
  try {
    const r = await runner.grade(widget(m.file, m.path), m.src);
    const first = r.rows.find((x) => !x.ok);
    return { name: m.name, key: r.ok ? 'pass' : r.key, error: r.error ? String(r.error).split('\n').slice(-1)[0].slice(0, 120) : first && first.error ? String(first.error).split('\n').slice(-1)[0].slice(0, 120) : null };
  } catch (e) { return { name: m.name, key: 'harness-error', error: String(e).slice(0, 160) }; }
}));
await runner.close();
console.log(JSON.stringify(out));
