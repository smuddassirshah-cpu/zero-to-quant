#!/usr/bin/env node
/* Scratch cases for [band-margin] (ENGINE-BACKLOG 1310, engine pass AM; docs/AUTHORING.md section 5), pattern of test-validate-pass9b.mjs.
   A numeric key rounded to the asked places (4 significant figures when none are asked, for a key stored at 7 or more) lies outside its band or within 10% of the edge.
   Usage: node tools/test-validate-band-margin.mjs. Exit 0 pass, 1 failure. */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { openHarness } from './lib/validate-harness.mjs';

const APP = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const h = openHarness({ name: 'band-margin', fixtures: ['problems'] });
const copy = h.dir;
fs.rmSync(path.join(copy, 'tools/fixtures/problems'), { recursive: true, force: true });
const fixture = JSON.parse(fs.readFileSync(path.join(APP, 'tools/fixtures/problems/problems-fixture-3.json'), 'utf8'));
const file = path.join(copy, 'content/courses/equations/problems-3.json');
const d = JSON.parse(JSON.stringify(fixture)); d.id = 'problems-3';
const num = (answer, tol, extra = {}) => ({ kind: 'numeric', answer, tol, ...extra });
const Q4 = 'What is the value? Give 4 decimal places.', Q3 = 'What is the value? Give 3 decimal places.';
const OK_FB = 'The working gives the answer.', OK_EX = 'Work it through step by step.';
/* a part: question, widget, feedback.correct, explain.text, byKey, generic */
const P = (question, widget, o = {}) => ({ question, widget, correct: o.correct ?? OK_FB, explain: o.explain ?? OK_EX, byKey: o.byKey ?? {}, generic: o.generic ?? 'Not quite. Check the step again.' });
/* item: five parts; expect: [part, kind, substring] */
const Q2 = 'What is the value? Give 2 decimal places.', QN = 'What is the value?';
const ITEMS = [
  { name: 'edge-of-band', parts: [
    P(Q2, num(4.6154, { abs: 0.005 })),
    P(Q2, num(4.62, { abs: 0.005 })),
    P(Q2, num(4.6154, { abs: 0.01 })),
    P(Q4, num(0.46654, { abs: 4.2e-5 })),
    P(Q4, num(0.46654, { abs: 6e-5 })),
  ], expect: [[0, 'warn', '[band-margin]'], [1, 'nowarn', '[band-margin]'], [2, 'nowarn', '[band-margin]'], [3, 'warn', 'within 10% of its band edge'], [4, 'nowarn', '[band-margin]']] },
  { name: 'outside-band', parts: [
    P(Q4, num(0.46654, { abs: 2e-5 })),
    P(QN, num(1.666666667, { abs: 1e-4 })),
    P(QN, num(1.666666667, { abs: 4e-4 })),
    P(QN, num(6.03125, { abs: 2e-9 })),
    P(QN, num(12, { abs: 1e-9 })),
  ], expect: [[0, 'warn', 'outside its band'], [1, 'warn', '4 significant figures'], [2, 'nowarn', '[band-margin]'], [3, 'nowarn', '[band-margin]'], [4, 'nowarn', '[band-margin]']] },
];
d.items.forEach((it) => { it.parts = it.parts.slice(0, 5); while (it.parts.length < 5) it.parts.push(JSON.parse(JSON.stringify(it.parts[0]))); });
while (d.items.length < ITEMS.length) d.items.push(JSON.parse(JSON.stringify(d.items[0])));
d.items.length = ITEMS.length;
ITEMS.forEach((def, i) => {
  const it = d.items[i]; it.id = 'p-case-' + i; it.prose = 'A desk checks a figure that comes out of a small sum.';
  def.parts.forEach((c, k) => { it.parts[k].question = c.question; it.parts[k].widget = c.widget; it.parts[k].feedback = { correct: c.correct, generic: c.generic, byKey: c.byKey }; it.parts[k].explain = { text: c.explain }; });
});
fs.writeFileSync(file, JSON.stringify(d, null, 2));
const out = h.validate(['--no-manifest']).out;
const lines = out.split('\n').filter((l) => /^(error|warning)/.test(l) && /equations\/problems-3/.test(l));
let pass = 0, fail = 0;
ITEMS.forEach((def, i) => {
  for (const [k, kind, sub] of def.expect) {
    const mine = lines.filter((l) => l.includes(`items[${i}].parts[${k}]`));
    const hit = mine.some((l) => l.includes(sub) && /^warning/.test(l));
    const bad = kind === 'nowarn' ? mine.some((l) => l.includes(sub)) : !hit;
    const name = `${def.name} part ${k + 1}`;
    if (bad) { console.log(`FAIL ${name}: ${kind} "${sub}" (lines: ${mine.map((l) => l.slice(0, 240)).join(' | ') || 'none'})`); fail++; } else { console.log(`PASS ${name}: ${kind} "${sub}"`); pass++; }
  }
});
h.close();
console.log(`test-validate-band-margin: ${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
