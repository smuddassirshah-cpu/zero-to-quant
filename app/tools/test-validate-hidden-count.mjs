#!/usr/bin/env node
/* Scratch cases for the [hidden-count] error (ENGINE-BACKLOG 1413; docs/AUTHORING.md section 9).
   Copies tools/fixtures/mini-app (lib/validate-harness.mjs). A code widget's `how`, or its screen's prose, states how many tests Submit runs.
     error: "Check runs 8 hidden tests" with 9 tests; "There are five hidden tests" in the prose; a part saying 7 where it runs 4 or 9
     none: the true count (digits or a word); a subset ("One hidden test checks the empty list"); a part giving its own count or the
           cumulative count of the parts so far
   Usage: node tools/test-validate-hidden-count.mjs. Exit 0 pass, 1 failure. */
import fs from 'node:fs';
import { openHarness } from './lib/validate-harness.mjs';

const h = openHarness({ name: 'hidden-count' });
const lesson = h.path('content/courses/algo-think/l1-counting-work.json');
const set = h.path('content/courses/equations/problems-3.json');
const base = JSON.parse(fs.readFileSync(lesson, 'utf8'));
const baseSet = JSON.parse(fs.readFileSync(set, 'utf8'));
let fails = 0;
const say = (ok, name, detail = '') => { console.log(`${ok ? 'PASS' : 'FAIL'} ${name}${ok ? '' : '  ' + detail}`); if (!ok) fails++; };
// An error since session AP (one quant file is waived to a warning in the validator; the fixture holds none of it).
const hits = () => { const r = h.validate(['--no-manifest']); if (r.warnings.some((l) => /\[hidden-count\]/.test(l))) return ['hidden-count reported as a warning']; return r.errors.filter((l) => /\[hidden-count\]/.test(l)); };
const screen = (how, prose) => {
  h.reset();
  const d = JSON.parse(JSON.stringify(base));
  d.screens[8].widget.how = how;                       // the widget has 9 tests
  if (prose != null) d.screens[8].prose = prose;
  fs.writeFileSync(lesson, JSON.stringify(d, null, 2));
  return hits();
};
const parts = (how) => {
  h.reset();
  const d = JSON.parse(JSON.stringify(baseSet));
  const w = base.screens[8].widget;
  const part = (tests, howText) => ({ question: 'Write the function.', widget: { ...JSON.parse(JSON.stringify(w)), tests, how: howText }, feedback: { correct: 'Right.', generic: 'Not yet.' } });
  d.items.push({ id: 'p-code-parts', difficulty: 3, skills: baseSet.items[0].skills, prose: 'Two steps of one function.',
    parts: [part(w.tests.slice(0, 5), 'Submit runs 5 hidden tests.'), part(w.tests.slice(5), how)] });
  fs.writeFileSync(set, JSON.stringify(d, null, 2));
  return hits();
};

let w = screen('Check runs 9 hidden tests, including an empty list.');
say(w.length === 0, 'the true count: no error', w.join(' | '));
w = screen('Check runs nine hidden tests.');
say(w.length === 0, 'the true count as a word: no error', w.join(' | '));
w = screen('Check runs 8 hidden tests, including an empty list.');
say(w.length === 1 && /says "runs 8 hidden tests" but Submit runs 9/.test(w[0]) && /screens\[8\]\.widget\.how/.test(w[0]), 'how says 8 where 9 run: one error', w.join(' | '));
w = screen('Check compares each result exactly.', 'Write the function. There are five hidden tests. One hidden test checks the empty list.');
say(w.length === 1 && /"are five hidden tests"/.test(w[0]) && /screens\[8\]\.prose/.test(w[0]), 'prose says five where 9 run: one error; the subset line is not read', w.join(' | '));
w = screen('Check runs 3 tests on the empty list.');
say(w.length === 1 && /"runs 3 tests"/.test(w[0]), '"runs 3 tests" without "hidden" is read', w.join(' | '));
w = parts('Submit runs 9 hidden tests: this part and the last.');
say(w.length === 0, 'a cumulative part giving the merged count: no error', w.join(' | '));
w = parts('Submit runs 4 hidden tests.');
say(w.length === 0, 'a cumulative part giving its own count: no error', w.join(' | '));
w = parts('Submit runs 7 hidden tests.');
say(w.length === 1 && /Submit runs 4 or 9/.test(w[0]) && /parts\[1\]\.widget\.how/.test(w[0]), 'a part saying 7 where 4 or 9 run: one error', w.join(' | '));
h.close();
process.exit(fails ? 1 : 0);
