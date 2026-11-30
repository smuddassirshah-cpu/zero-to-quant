#!/usr/bin/env node
/* Scratch cases for ENGINE-BACKLOG 576: a table cell's own wrong: [{ id, value }] id is a valid feedback.byKey key (table.js returns it),
   and an unknown key is still refused. Copies tools/fixtures/mini-app to a temp folder (lib/validate-harness.mjs) and edits one table screen of algo-think l1-counting-work.
   Run: node app/tools/test-validate-table-wrong.mjs. One PASS or FAIL line per case, exit 1 on a failure. The repo is never touched. */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { openHarness } from './lib/validate-harness.mjs';

const APP = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const h = openHarness({ name: 'tw', fixtures: [] });   // a scratch copy of tools/fixtures/mini-app (see lib/validate-harness.mjs)
const tmp = h.dir;
const copy = h.dir;
const run = () => h.validate();
const f = path.join(copy, 'content', 'courses', 'algo-think', 'l1-counting-work.json');
const orig = fs.readFileSync(f, 'utf8');
let fails = 0;
const say = (ok, name) => { console.log(`${ok ? 'PASS' : 'FAIL'} ${name}`); if (!ok) fails++; };
const edit = (fn) => { const j = JSON.parse(orig); fn(j.screens[3]); fs.writeFileSync(f, JSON.stringify(j, null, 2) + '\n'); };
const wrong = (s) => { s.widget.rows[1][2].wrong = [{ id: 'cell-trap', value: 105, tol: { abs: 0 } }]; };
say(run().code === 0, 'untouched copy: 0 errors');
edit((s) => { wrong(s); s.feedback.byKey['cell-trap'] = 'You counted n squared over two.'; });
const a = run();
say(a.code === 0 && !/cannot return the key/.test(a.out), 'cell wrong id as byKey key: accepted');
edit((s) => { wrong(s); s.feedback.byKey['not-a-key'] = 'You counted n squared over two.'; });
const b = run();
say(b.code === 1 && /cannot return the key "not-a-key"/.test(b.out), 'unknown byKey key: still refused');
/* ENGINE-BACKLOG 1276: text: true on a cell whose answer reads as a number */
const cell = (fn) => edit((s) => { const c = s.widget.rows[1][2]; fn(c); });
cell((c) => { c.answer = '1'; delete c.tol; c.text = true; });
say(run().code === 0, 'text: true with the answer "1": accepted');
cell((c) => { c.answer = '1'; delete c.tol; });
const t1 = run();
say(t1.code === 1 && /rows\[1\]\[2\]\.tol|editable cell needs a tol/.test(t1.out), 'the answer "1" without text: true is still a number and needs a tol');
cell((c) => { c.text = true; });
const t2 = run();
say(t2.code === 1 && /text is true only/.test(t2.out), 'text: true on a numeric answer: refused');
cell((c) => { c.answer = '1'; c.text = 'yes'; });
const t3 = run();
say(t3.code === 1 && /text is true only/.test(t3.out), 'text that is not true: refused');
fs.rmSync(tmp, { recursive: true, force: true });
process.exit(fails ? 1 : 0);
