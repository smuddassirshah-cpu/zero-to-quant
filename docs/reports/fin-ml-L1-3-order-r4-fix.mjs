// Concept audit round 4, fix pass: the two homework order items (homework-3 items[4], homework-2 items[2]).
// Replays every order (7! and 6!) through the grading logic of app/js/engine/widgets/order.js (the `same`
// branch and the `after` branch, copied line for line below) and checks that
//   1. the accepted set is exactly the set of valid orders, where "valid" is defined here from what each
//      step really needs, independently of the widget's own rules;
//   2. every refused order reaches a key whose feedback line (byKey, or the generic line) names a fault the
//      order really has.
// Run: node docs/reports/fin-ml-L1-3-order-r4-fix.mjs  (under a second). Exit 0 when both hold for both items.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..');
const load = (f) => JSON.parse(fs.readFileSync(path.join(root, 'app/content/courses/fin-ml', f), 'utf8'));

// --- the widget's logic (order.js: groups/gk/sameOrder, preds/late/orderOk, and the key chosen in grade()) ---
function grader(spec) {
  const answer = spec.answer.slice();
  const groups = Array.isArray(spec.same) && spec.same.length ? (Array.isArray(spec.same[0]) ? spec.same : [spec.same]) : [];
  const gk = (id) => { const k = groups.findIndex(g => g.map(String).includes(String(id))); return k >= 0 ? '\u0000g' + k : id; };
  const sameOrder = (a, b) => a.length === b.length && a.every((id, i) => gk(id) === gk(b[i]));
  const after = spec.after && typeof spec.after === 'object' && !Array.isArray(spec.after) ? spec.after : null;
  const preds = (id) => (after && Array.isArray(after[id]) ? after[id].map(String) : []);
  const late = (arr, id, i) => preds(id).some(q => { const k = arr.map(String).indexOf(q); return k < 0 || k > i; });
  const orderOk = (arr) => (after ? arr.length === answer.length && answer.every(id => arr.map(String).includes(String(id))) && !arr.some((id, i) => late(arr, id, i)) : sameOrder(arr, answer));
  return (cur) => {
    const ok = orderOk(cur);
    const first = after ? cur.find((id, i) => late(cur, id, i)) : cur.find((id, i) => gk(id) !== gk(answer[i]));
    return { ok, key: ok ? null : first || null };
  };
}

function* perms(a) {
  if (a.length <= 1) { yield a.slice(); return; }
  for (let i = 0; i < a.length; i++) for (const p of perms(a.slice(0, i).concat(a.slice(i + 1)))) yield [a[i], ...p];
}
const before = (o, a, b) => o.indexOf(a) < o.indexOf(b);

// --- what each step needs, stated here from the lines' own text ---
// homework-3: the Sharpe and the moments are computed from the net P&L; E[max] from N and V; the standard error
// from the Sharpe and the moments (and n); the DSR from E[max] and the error. Reading N and V needs no P&L.
// homework-2: trailing features (rolling, pct_change) read each stock's rows in date order, so they need the sort;
// the backward join matches on dates (merge_asof needs both tables sorted by date alone, a sort the join step makes for itself: the stock-then-date sort is not the order
// it needs), so it needs nothing earlier; ranking and the shift act on every feature, so both need the trailing
// features and the join, and neither needs the other (each uses only values dated before the label); the split and
// its fits are made on the finished features, so they need the ranks and the shift.
const items = [
  {
    name: 'homework-3 items[4]', file: 'homework-3.json', idx: 4,
    needs: { sr: ['pnl'], sk: ['pnl'], em: ['nv'], se: ['sr', 'sk'], dsr: ['em', 'se'] },
    // what each feedback line claims about an order that reaches it
    claims: {
      sr: (o) => before(o, 'sr', 'pnl'),
      sk: (o) => before(o, 'sk', 'pnl'),
      em: (o) => before(o, 'em', 'nv'),
      se: (o) => before(o, 'se', 'sr') || before(o, 'se', 'sk'),
      dsr: (o) => before(o, 'dsr', 'em') || before(o, 'dsr', 'se'),
    },
  },
  {
    name: 'homework-2 items[2]', file: 'homework-2.json', idx: 2,
    needs: { p2: ['p1'], p4: ['p2', 'p3'], p5: ['p2', 'p3'], p6: ['p4', 'p5'] },
    claims: {
      p2: (o) => before(o, 'p2', 'p1'),
      p4: (o) => before(o, 'p4', 'p2') || before(o, 'p4', 'p3'),
      p5: (o) => before(o, 'p5', 'p2') || before(o, 'p5', 'p3'),
      p6: (o) => before(o, 'p6', 'p4') || before(o, 'p6', 'p5'),
    },
  },
];

let allFine = true;
for (const it of items) {
  const item = load(it.file).items[it.idx];
  const spec = item.widget, byKey = (item.feedback && item.feedback.byKey) || {};
  const grade = grader(spec);
  const valid = (o) => Object.entries(it.needs).every(([b, pre]) => pre.every(a => before(o, a, b)));
  // the generic line ("a step sits before a step whose output it needs") claims only that the order is not valid
  const genericClaim = (o) => !valid(o);
  let total = 0, accepted = 0, nValid = 0, refusedValid = 0, acceptedInvalid = 0, falseLine = 0, generic = 0;
  const keyCount = {}, refusedValidExample = [];
  for (const o of perms(spec.answer.slice())) {
    total++;
    const { ok, key } = grade(o), v = valid(o);
    if (ok) accepted++;
    if (v) nValid++;
    if (v && !ok) { refusedValid++; if (refusedValidExample.length < 2) refusedValidExample.push(o.join(' ')); }
    if (ok && !v) acceptedInvalid++;
    if (!ok) {
      keyCount[key] = (keyCount[key] || 0) + 1;
      const line = byKey[key];
      if (line) { if (!(it.claims[key] && it.claims[key](o))) falseLine++; }
      else { generic++; if (!genericClaim(o)) falseLine++; }
    }
  }
  const fine = refusedValid === 0 && acceptedInvalid === 0 && falseLine === 0 && grade(spec.answer).ok;
  allFine = allFine && fine;
  console.log(`${it.name}: ${total} orders, ${accepted} accepted, ${nValid} valid, ${refusedValid} valid refused${refusedValidExample.length ? ' (e.g. ' + refusedValidExample.join('; ') + ')' : ''}, ${acceptedInvalid} invalid accepted; refused by key ${JSON.stringify(keyCount)}, ${generic} with the generic line; ${falseLine} refused orders whose line names a fault they do not have: ${fine ? 'OK' : 'FAIL'}`);
}
process.exit(allFine ? 0 : 1);
