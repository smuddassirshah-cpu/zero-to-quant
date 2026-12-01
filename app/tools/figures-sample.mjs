#!/usr/bin/env node
/* Samples the AI figures (ENGINE-BACKLOG 1438; author side docs/AUTHORING.md "AI figures"). Authors feed the --json output to a Python
   number script, which must recompute every answer from the fields (never from the printed ans), as with tools/fluency-sample.mjs.

   node tools/figures-sample.mjs [--file <path>] [--seeds n] [--kind <id>] [--json]

   --file   a warmup-ai.json (default content/warmup-ai.json; tools/fixtures/mini-app/content/warmup-ai.json is the fixture)
   --seeds  draws per kinds[] entry, on seeds 1 to n (default 20)
   --kind   one entry's id only
   --json   { file, seeds, items: [{ id, kind, seed, lesson, fields, tex, plain, ans }] } (fields: the numbers the template fills; for dense
            also bias, for bytes dtype and bytes, for scale root and score). Without --json, one line per draw.
   Every entry is drawn whether or not its lesson is finished: the unlock filter is the learner's progress, not the file's. Exit 0, or 1 with
   the reason when the file is missing or an entry fails its checks. */
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';

const APP = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const F = createRequire(import.meta.url)('../js/engine/figures.js');
const argv = process.argv.slice(2);
const val = (k) => { const i = argv.indexOf(k); return i >= 0 && argv[i + 1] && !argv[i + 1].startsWith('--') ? argv[i + 1] : null; };
const has = (k) => argv.includes(k);
const die = (m) => { console.error('figures-sample: ' + m); process.exit(1); };
if (has('--help') || has('-h')) { console.log('usage: node tools/figures-sample.mjs [--file path] [--seeds n] [--kind id] [--json]\n       (see the comment at the top of this file)'); process.exit(0); }

const file = path.resolve(val('--file') || path.join(APP, 'content', 'warmup-ai.json'));
let doc; try { doc = JSON.parse(fs.readFileSync(file, 'utf8')); } catch (e) { die(`cannot read ${file}: ${e.message}`); }
if (!doc || !Array.isArray(doc.kinds)) die('no kinds[] in ' + file);
const seeds = val('--seeds') != null ? Math.max(1, parseInt(val('--seeds'), 10) || 0) : 20, only = val('--kind');
const list = doc.kinds.filter((e) => !only || e.id === only);
if (!list.length) die(`no kind with id "${only}"`);
const items = [];
for (const e of list) {
  const bad = F.check(e);
  if (bad.length) die(`${e.id}: ${bad[0]}`);
  for (let s = 1; s <= seeds; s++) {
    const p = F.draw(e, F.rng(s));
    items.push({ id: e.id, kind: e.kind, seed: s, lesson: e.lesson, fields: p.fields, tex: p.tex, plain: p.plain, ans: p.ans });
  }
}
if (has('--json')) console.log(JSON.stringify({ file: path.relative(process.cwd(), file), seeds, items }, null, 2));
else items.forEach((x) => console.log(`${x.id.padEnd(12)} seed ${String(x.seed).padStart(3)}  ${x.plain}  =  ${x.ans}`));
