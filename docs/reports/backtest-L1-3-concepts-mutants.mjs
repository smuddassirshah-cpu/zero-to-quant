/* Runs wrong programs (mutants) for the backtest L1 to L3 code widgets through the page grader under Pyodide
   (tools/code-runner.mjs, the same runner as grade-all --code). Called by backtest-L1-3-concepts.py.
     node docs/reports/backtest-L1-3-concepts-mutants.mjs <mutants.json> <pkgs dir>
   mutants.json: [{ id, file, key ("screens"|"items"), idx, source }]. Prints one JSON line per mutant:
   { id, ok, first (1-based first failing test, 0 if none), error }. */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const here = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.join(here, '..', '..', 'app');
const [, , listPath, pkgs] = process.argv;
const { makeRunner } = await import(path.join(ROOT, 'tools', 'code-runner.mjs'));
const runner = makeRunner({ pkgs, root: ROOT, jobs: 3 });
const list = JSON.parse(fs.readFileSync(listPath, 'utf8'));
const cache = {};
const spec = (m) => { const f = path.join(ROOT, 'content', 'courses', 'backtest', m.file + '.json'); cache[f] = cache[f] || JSON.parse(fs.readFileSync(f, 'utf8')); return cache[f][m.key][m.idx].widget; };
let next = 0;
const work = async () => {
  for (;;) {
    const i = next++; if (i >= list.length) return;
    const m = list[i]; let out;
    try {
      const r = await runner.grade(spec(m), m.source, 'tests');
      out = { id: m.id, ok: !!r.ok, first: r.rows ? r.rows.findIndex((x) => !x.ok) + 1 : 0, error: r.error ? String(r.error).split('\n').slice(-2).join(' ').slice(0, 160) : null };
    } catch (e) { out = { id: m.id, ok: false, first: 0, error: 'runner: ' + String(e && e.message || e).slice(0, 120) }; }
    console.log(JSON.stringify(out));
  }
};
await Promise.all([work(), work(), work()]);
await runner.close();
