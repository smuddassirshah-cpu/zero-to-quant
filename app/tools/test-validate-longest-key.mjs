#!/usr/bin/env node
/* Scratch cases for [longest-key] (ENGINE-BACKLOG 1311, engine pass AM; docs/AUTHORING.md "Exam freshness"): a bank, exam or mock file whose correct option is the longest or tied for longest
   in over 70% of at least 5 choice items gets one warning. Plants three bank files in a copy of tools/fixtures/mini-app (lib/validate-harness.mjs); nothing under app/content is touched.
   Usage: node tools/test-validate-longest-key.mjs. Exit 0 pass, 1 failure. */
import fs from 'node:fs';
import { openHarness } from './lib/validate-harness.mjs';

const h = openHarness({ name: 'longest-key' });
const item = (i, keyLong) => ({
  id: `lk-${i}`, difficulty: 3, skills: ['rk-behave'], tags: ['star-story'], role: ['trader'], style: 'statistics', source: 'Original', pace: 60,
  question: `Which statement about case ${i} holds?`,
  widget: { kind: 'choice', options: keyLong
    ? [{ id: 'a', text: 'The right statement, with its whole reason attached to it.', correct: true }, { id: 'b', text: 'A slip.' }, { id: 'c', text: 'Another slip.' }]
    : [{ id: 'a', text: 'Right.', correct: true }, { id: 'b', text: 'A slip with a long reason attached to it.' }, { id: 'c', text: 'Another slip with its reason.' }] },
});
const write = (id, n, keyLong) => fs.writeFileSync(h.path(`content/bank/${id}.json`), JSON.stringify({ id, name: id, description: 'Scratch.', items: Array.from({ length: n }, (_, i) => item(i, keyLong)) }));
write('lk-long', 6, true); write('lk-short', 6, false); write('lk-few', 4, true);
const lines = h.validate(['--no-manifest']).warnings.filter((l) => /\[longest-key\]/.test(l));
let fails = 0;
const check = (name, ok) => { console.log(`${ok ? 'PASS' : 'FAIL'} ${name}`); if (!ok) fails++; };
check('6 of 6 key-longest choice items warn', lines.some((l) => /lk-long\.json/.test(l) && /6 of 6/.test(l)));
check('a key that is the shortest does not warn', !lines.some((l) => /lk-short\.json/.test(l)));
check('under 5 choice items does not warn', !lines.some((l) => /lk-few\.json/.test(l)));
h.close();
console.log(fails ? `test-validate-longest-key: ${fails} failed` : 'test-validate-longest-key: all passed');
process.exit(fails ? 1 : 0);
