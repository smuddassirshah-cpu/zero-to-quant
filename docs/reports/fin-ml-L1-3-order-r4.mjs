// Concept audit round 4, fin-ml l12 screens[0] (order widget keyed by `after` precedence rules).
// Replays every one of the 11! orders through the grading logic of app/js/engine/widgets/order.js
// (`late`, `orderOk` and the first-late key of grade(), copied line for line below) and checks that
//   1. the accepted set is exactly the set of valid orders, where "valid" is defined here independently
//      from the real dependencies between the stages, not from the widget's own rules;
//   2. every refused order carries a key whose feedback line names a fault the order really has.
// Run: node docs/reports/fin-ml-L1-3-order-r4.mjs   (about 30 s). Exit 0 when both hold.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..');
const lesson = JSON.parse(fs.readFileSync(path.join(root, 'app/content/courses/fin-ml/l12-end-to-end.json'), 'utf8'));
const screen = lesson.screens[0];
const spec = screen.widget;
const answer = spec.answer.slice();
const after = spec.after;

// --- the widget's logic (order.js lines 41 to 44 and grade(), line 199) ---
const preds = (id) => (after && Array.isArray(after[id]) ? after[id].map(String) : []);
const late = (arr, id, i) => preds(id).some(q => { const k = arr.map(String).indexOf(q); return k < 0 || k > i; });
const orderOk = (arr) => arr.length === answer.length && answer.every(id => arr.map(String).includes(String(id))) && !arr.some((id, i) => late(arr, id, i));
const firstKey = (cur) => cur.find((id, i) => late(cur, id, i));

// --- the auditor's own statement of what each stage needs (from the lines' text and levels 1 to 3) ---
// data needs the question; labels and features need data; the purged split needs the labels' reach;
// a fit needs features and a split; calibration needs fitted probabilities; sizes need calibrated
// probabilities; costs are charged on sized positions; the walk-forward P&L is net of those costs;
// the write-up reports the P&L and its DSR.
const needs = { data: ['q'], lab: ['data'], feat: ['data'], split: ['lab'], model: ['feat', 'split'], cal: ['model'], size: ['cal'], cost: ['size'], wf: ['cost'], write: ['wf'] };
const valid = (arr) => Object.entries(needs).every(([b, pre]) => pre.every(a => arr.indexOf(a) < arr.indexOf(b)));
// what each byKey line claims about the refused order
const claims = {
  model: (arr) => arr.indexOf('model') < arr.indexOf('lab') || arr.indexOf('model') < arr.indexOf('feat') || arr.indexOf('model') < arr.indexOf('split'),
  split: (arr) => arr.indexOf('split') < arr.indexOf('lab'),
};

// fast path for the 11! loop: the same test as `late` on a position table (checked against `late` on a sample)
const ids = answer.slice();
const idx = Object.fromEntries(ids.map((id, i) => [id, i]));
const predIdx = ids.map(id => preds(id).map(q => idx[q]));
const n = ids.length;
const perm = ids.map((_, i) => i);
const pos = new Int8Array(n);
let total = 0, okCount = 0, validCount = 0, mismatch = 0, sampleChecked = 0, sampleBad = 0, falseLine = 0;
const keyCount = {};
const acceptedOrders = [];
const byKey = (screen.feedback && screen.feedback.byKey) || {};

function visit() {
  for (let i = 0; i < n; i++) pos[perm[i]] = i;
  let first = -1;
  for (let i = 0; i < n && first < 0; i++) { const p = predIdx[perm[i]]; for (let j = 0; j < p.length; j++) if (pos[p[j]] > i) { first = perm[i]; break; } }
  const ok = first < 0;
  let v = true;
  for (const [b, pre] of Object.entries(needs)) { for (const a of pre) if (pos[idx[a]] > pos[idx[b]]) { v = false; break; } if (!v) break; }
  total++;
  if (ok) { okCount++; acceptedOrders.push(perm.map(i => ids[i]).join(' ')); }
  if (v) validCount++;
  if (ok !== v) mismatch++;
  if (!ok) {
    const key = ids[first];
    keyCount[key] = (keyCount[key] || 0) + 1;
    if (claims[key] && byKey[key]) { const arr = perm.map(i => ids[i]); if (!claims[key](arr)) falseLine++; }
  }
  if (total % 400009 === 0) { // spot-check the fast path against the copied widget functions
    const arr = perm.map(i => ids[i]);
    sampleChecked++;
    if (orderOk(arr) !== ok || (!ok && firstKey(arr) !== ids[first]) || valid(arr) !== v) sampleBad++;
  }
}
// Heap's algorithm
const c = new Array(n).fill(0);
visit();
let i = 0;
while (i < n) {
  if (c[i] < i) { const k = i % 2 === 0 ? 0 : c[i]; const t = perm[k]; perm[k] = perm[i]; perm[i] = t; visit(); c[i]++; i = 0; } else { c[i] = 0; i++; }
}
const keysWithLine = Object.keys(byKey);
const generic = Object.entries(keyCount).filter(([k]) => !byKey[k]).reduce((s, [, v]) => s + v, 0);
const fine = total === 39916800 && mismatch === 0 && okCount === validCount && sampleBad === 0 && falseLine === 0 && orderOk(answer) && acceptedOrders.includes(answer.join(' '));
for (const o of acceptedOrders) console.log('accepted:', o);
console.log('refused orders by key:', JSON.stringify(keyCount), '| keys with a byKey line:', keysWithLine.join(', '), '| refused with the generic line:', generic);
console.log(`${total} orders replayed, ${okCount} accepted, ${validCount} valid, ${mismatch} disagreements, ${falseLine} refused orders whose byKey line names a fault they do not have, fast path spot-checked on ${sampleChecked} orders (${sampleBad} bad): ${fine ? 'OK' : 'FAIL'}`);
process.exit(fine ? 0 : 1);
