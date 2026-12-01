#!/usr/bin/env node
/* ENGINE-BACKLOG 1402: a non-AI exam never draws from an AI-strand source (docs/AUTHORING.md section 5, "draw").
   Scratch cases on tools/fixtures/mini-app: an ai-sample drill and a bank file with an ai skill. A stage exam and a mock with no strand drawing either
   are errors; a mock with strand "ai" is clean; a quant drill is clean for a stage exam and a quant mock.
   Run: node tools/test-exam-ai-draw.mjs. One FAIL line per failure, exit 1. */
import fs from 'node:fs';
import { openHarness } from './lib/validate-harness.mjs';

let fails = 0, n = 0;
const ok = (c, m, d = '') => { n++; if (!c) { fails++; console.log(`FAIL ${m}${d ? '  ' + d : ''}`); } };
const h = openHarness({ name: 'exam-ai-draw' });
const rd = (p) => JSON.parse(fs.readFileSync(p, 'utf8'));
const paper = (id, from, extra = {}) => ({ id, name: id, ...(id.startsWith('stage-') ? { stage: 1 } : {}), ...extra, parts: [{ kind: 'paper', name: 'Paper', minutes: 30, pass: 0.5, items: [], draw: [{ from, n: 1 }] }] });
const put = (id, doc) => fs.writeFileSync(h.path(`content/exams/${id}.json`), JSON.stringify(doc));
const AI = /from the AI strand/;

fs.writeFileSync(h.path('content/drills/ai-drill.json'), JSON.stringify({ ...rd(h.path('content/drills/dsa-missing-seq.json')), id: 'ai-drill', course: 'ai-sample', skills: ['ai-loss'] }));
fs.writeFileSync(h.path('content/bank/ai-scratch.json'), JSON.stringify({ id: 'ai-scratch', name: 'Scratch', items: [{ id: 'a1', difficulty: 2, skills: ['ai-loss'], tags: ['t'] }] }));
let r = h.validate();

for (const from of ['drills/ai-drill', 'bank/ai-scratch']) {
  put('mock-quant-x', paper('mock-quant-x', from, { style: 'trader', models: 'One line.' }));
  r = h.validate(); ok(r.errors.some((l) => /mock-quant-x/.test(l) && AI.test(l)), `a mock with no strand drawing ${from} is an error`, r.errors.slice(0, 3).join('|'));
  put('mock-quant-x', paper('mock-quant-x', from, { strand: 'ai' }));
  r = h.validate(); ok(!r.errors.some(AI.test.bind(AI)), `a mock with strand "ai" drawing ${from} is clean`, r.errors.slice(0, 3).join('|'));
  fs.rmSync(h.path('content/exams/mock-quant-x.json'));
  put('stage-1', paper('stage-1', from));
  r = h.validate(); ok(r.errors.some((l) => /stage-1/.test(l) && AI.test(l)), `a stage exam drawing ${from} is still an error`, r.errors.slice(0, 3).join('|'));
  fs.rmSync(h.path('content/exams/stage-1.json'));
}
put('mock-quant-y', paper('mock-quant-y', 'drills/dsa-missing-seq', { style: 'trader', models: 'One line.' }));
r = h.validate(); ok(!r.errors.some(AI.test.bind(AI)), 'a quant mock drawing a quant drill is clean', r.errors.slice(0, 3).join('|'));
h.close();
console.log(fails ? `${fails} of ${n} checks failed` : `ok: ${n} checks`);
process.exit(fails ? 1 : 0);
