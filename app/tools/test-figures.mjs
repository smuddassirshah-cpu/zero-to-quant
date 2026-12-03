#!/usr/bin/env node
/* AI figures, the AI strand's warm-up row (ENGINE-BACKLOG 1438; docs/AUTHORING.md "AI figures"). Plain node, no browser.
     A  every kind over 1,000 seeds, the answer recomputed here by a second route (logits through exp for softmax2, Math.sqrt for scale,
        exact hundredths for bellman) and the fields checked against the entry's ranges; no repeat in a row; weights; determinism
     B  the unlock filter (a kind needs its lesson finished) and the first lesson named when nothing is open
     C  check(): each rule on a scratch entry (unknown kind, a field the kind does not fill, a range out of order, a pair or a draw that is
        not whole, a non-square d, a bad bytes map) and the TeX brace rule
     D  the state: state.warmupAi history, minutes to 'mental' with source 'warmup-ai', never mixed with state.warmup, an old save loads
     E  the validator on tools/fixtures/mini-app (the fixture warmup-ai.json is 0 errors; absent is fine; each planted fault is an error)
   Run: node tools/test-figures.mjs. One FAIL line per failure, a summary line, exit 1 on any failure. */
import fs from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
import { openHarness } from './lib/validate-harness.mjs';

const APP = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const F = createRequire(import.meta.url)('../js/engine/figures.js');
const fixture = JSON.parse(fs.readFileSync(path.join(APP, 'tools/fixtures/mini-app/content/warmup-ai.json'), 'utf8'));
let fails = 0, n = 0;
const ok = (c, m, d = '') => { n++; if (!c) { fails++; console.log(`FAIL ${m}${d ? '  ' + d : ''}`); } };
const clone = (x) => JSON.parse(JSON.stringify(x));
const kind = (id) => clone(fixture.kinds.find((e) => e.id === id));
const SEEDS = 1000;

/* ---- A. every kind, two routes ---- */
const inRange = (v, r) => Number.isInteger(v) && v >= r[0] && v <= r[1];
const cheque = {
  pow2: (e, f, a) => inRange(f.k, e.k) && a === Math.pow(2, f.k),
  log2: (e, f, a) => inRange(f.k, e.k) && f.N === Math.pow(2, f.k) && a === Math.round(Math.log2(f.N)),
  surprisal: (e, f, a) => inRange(f.k, e.k) && f.N === Math.pow(2, f.k) && a === Math.round(-Math.log2(1 / f.N)),
  softmax2: (e, f, a) => {
    const hit = e.pairs.some(([x, y]) => x === f.a && y === f.b);
    const z1 = Math.log(f.a), z2 = Math.log(f.b), share = Math.exp(z1) / (Math.exp(z1) + Math.exp(z2));   // the softmax of the two logits
    return hit && Math.abs(share * 100 - a) < 1e-6 && Number.isInteger(a);
  },
  scale: (e, f, a) => e.d.includes(f.d) && inRange(f.s, e.s) && Math.abs(f.score / Math.sqrt(f.d) - a) < 1e-9 && a === f.s && f.score === f.s * f.root,
  dense: (e, f, a) => inRange(f.nin, e.nin) && inRange(f.nout, e.nout) && a === f.nin * f.nout + (e.bias ? f.nout : 0),
  bytes: (e, f, a) => e.n.includes(f.n) && e.dtype[f.dtype] === f.bytes && a === f.n * ({ fp32: 4, bf16: 2, int8: 1 }[f.dtype]),
  bellman: (e, f, a) => {
    const g100 = Math.round(f.gamma * 100);   // exact: gamma in hundredths
    return e.gamma.includes(f.gamma) && inRange(f.r, e.r) && inRange(f.v, e.v) && (g100 * f.v) % 100 === 0 && a * 100 === f.r * 100 + g100 * f.v;
  },
};
for (const e of fixture.kinds) {
  const rng = F.rng(e.id.length * 977 + 3);
  let bad = null, texOk = true, seen = new Set();
  for (let i = 0; i < SEEDS && !bad; i++) {
    const p = F.draw(e, rng);
    if (!Number.isInteger(p.ans) || p.ans < 0 || !cheque[e.kind](e, p.fields, p.ans)) bad = JSON.stringify(p);
    if (/\{\w+\}/.test(p.tex.replace(/\\\w+\{\w+\}/g, '')) && F.slots(p.tex).length) texOk = false;   // an unfilled placeholder
    seen.add(p.tex);
  }
  ok(!bad, `kind ${e.kind}: ${SEEDS} draws, answer recomputed independently`, bad || '');
  ok(texOk, `kind ${e.kind}: every placeholder filled`);
  ok(seen.size > 1, `kind ${e.kind}: draws vary`);
}
ok(F.KINDS.length === 8 && F.KINDS.every((k) => fixture.kinds.some((e) => e.kind === k)), 'the fixture holds all eight kinds');
{
  /* no repeat in a row, over 1,000 seeds, on the full fixture and on a file with two possible problems */
  const all = () => true;
  let prev = null, rep = 0;
  const rng = F.rng(5);
  for (let i = 0; i < SEEDS; i++) { const p = F.problem(fixture, rng, prev, all); if (prev && p.tex === prev.tex) rep++; prev = p; }
  ok(rep === 0, 'the same problem never follows itself (full fixture)', `${rep} repeats`);
  const tiny = { kinds: [{ ...kind('pow2'), k: [3, 4] }] };
  prev = null; rep = 0;
  for (let i = 0; i < SEEDS; i++) { const p = F.problem(tiny, rng, prev, all); if (prev && p.tex === prev.tex) rep++; prev = p; }
  ok(rep === 0, 'the same problem never follows itself (two possible problems)', `${rep} repeats`);
  /* a single possible problem still returns one rather than hanging */
  const one = F.problem({ kinds: [{ ...kind('pow2'), k: [5, 5] }] }, rng, { tex: '2^{5}' }, all);
  ok(one && one.ans === 32, 'one possible problem is returned, not looped on');
  /* weights */
  const w = { kinds: [{ ...kind('pow2'), weight: 3 }, { ...kind('log2'), weight: 1 }] };
  const c = { pow2: 0, log2: 0 }; prev = null;
  for (let i = 0; i < 4000; i++) { const p = F.problem(w, rng, prev, all); c[p.kind]++; prev = p; }
  ok(c.pow2 > 2.4 * c.log2 && c.pow2 < 3.8 * c.log2, 'weights set the mix', JSON.stringify(c));
  /* determinism */
  const run = (s) => { const r = F.rng(s); let q = null; return Array.from({ length: 30 }, () => (q = F.problem(fixture, r, q, all)).tex).join('|'); };
  ok(run(9) === run(9) && run(9) !== run(10), 'the same seed gives the same round');
}
{
  /* the generator is the arithmetic one: same stream as ZQ.arith.rng */
  const g = { console, window: null, fetch: async () => ({ ok: false, json: async () => null }) }; g.window = g; vm.createContext(g); g.ZQ = {};
  vm.runInContext(fs.readFileSync(path.join(APP, 'js/engine/arith.js'), 'utf8'), g, { filename: 'arith.js' });
  vm.runInContext(fs.readFileSync(path.join(APP, 'js/engine/figures.js'), 'utf8'), g, { filename: 'figures.js' });
  const a = g.ZQ.arith.rng(123), b = g.ZQ.figures.rng(123), c = F.rng(123);
  ok([1, 2, 3].every(() => { const x = a(), y = b(), z = c(); return x === y && y === z; }), 'figures.rng is ZQ.arith.rng (mulberry32)');
  ok(g.ZQ.figures.KINDS.length === 8 && typeof g.ZQ.figures.problem === 'function', 'figures.js loads in a browser-like window as ZQ.figures');
}

/* ---- B. the unlock filter ---- */
{
  const done = new Set(['ai-sample/l1-step-1', 'ai-sample/l6-step-6']);
  const open = F.unlocked(fixture, (l) => done.has(l));
  ok(open.map((e) => e.id).join() === 'pow2,log2,bytes', 'a kind is open once its lesson is finished', open.map((e) => e.id).join());
  const rng = F.rng(11); let prev = null, leak = 0;
  for (let i = 0; i < 500; i++) { const p = F.problem(fixture, rng, prev, (l) => done.has(l)); if (!open.some((e) => e.id === p.id)) leak++; prev = p; }
  ok(leak === 0, 'problem() draws only from open kinds', `${leak} leaks`);
  ok(F.problem(fixture, rng, null, () => false) === null, 'no lesson finished: no problem');
  ok(F.problem(fixture, rng, null) === null, 'no progress test: no problem');
  ok(F.unlocked(null, () => true).length === 0 && F.firstLocked(null) === null, 'no file: nothing open, no lesson to name');
  ok(F.firstLocked(fixture) === 'ai-sample/l1-step-1', 'firstLocked names the first kind\'s lesson');
}

/* ---- C. check() ---- */
{
  const bad = (e, re, m) => { const r = F.check(e, 60); ok(r.length > 0 && re.test(r.join('|')), m, r.join('|')); };
  ok(fixture.kinds.every((e) => F.check(e).length === 0), 'every fixture entry passes check()');
  bad({ ...kind('pow2'), kind: 'cube' }, /unknown kind "cube"/, 'unknown kind');
  bad({ ...kind('pow2'), tex: '2^{ {k} } {N}' }, /uses \{N\}.*does not fill/, 'a template field the kind does not fill');
  bad({ ...kind('pow2'), plain: '{gamma} to {k}' }, /plain uses \{gamma\}/, 'a field of another kind in plain');
  bad({ ...kind('pow2'), k: [12, 3] }, /k is out of order/, 'a range out of order');
  bad({ ...kind('pow2'), k: [3] }, /k must be a range/, 'a range of one number');
  bad({ ...kind('pow2'), k: [1.5, 4] }, /k must be a range/, 'a range of non-integers');
  bad({ ...kind('softmax2'), pairs: [[1, 3], [2, 5]] }, /pairs\[1\].*not whole/, 'a softmax2 pair whose share is not whole');
  bad({ ...kind('softmax2'), pairs: [] }, /pairs must be a non-empty list/, 'no pairs');
  bad({ ...kind('scale'), d: [4, 10] }, /d\[1\] = 10 is not a perfect square/, 'a d that is not a perfect square');
  bad({ ...kind('bytes'), dtype: { fp32: 4, half: 0.5 } }, /dtype.half/, 'a dtype of half a byte');
  bad({ ...kind('bytes'), n: [7, 1.5] }, /n\[1\]/, 'a fractional number of billions');
  bad({ ...kind('bellman'), gamma: [0.9], v: [11, 19] }, /gamma\[0\] = 0.9 gives no whole/, 'a bellman draw that cannot be whole');
  { const e = { ...kind('bellman'), gamma: [0.7], v: [90, 90], r: [0, 0] }, p = F.draw(e, F.rng(1));
    ok(p.ans === 63 && F.check(e).length === 0, 'bellman 0.7 times 90 is exactly 63 (floating point gives 62.99...)'); }
  bad({ ...kind('bellman'), gamma: [1.2] }, /gamma\[0\].*between 0 and 1/, 'gamma outside 0 to 1');
  bad({ ...kind('dense'), bias: 'yes' }, /bias must be true or false/, 'bias that is not a boolean');
  bad({ ...kind('pow2'), tex: '' }, /tex must be a template/, 'an empty template');
  /* TeX braces: digits and other words pass through; only a field name written bare is a placeholder */
  const e = { ...kind('log2'), tex: '\\frac{1}{ {N} }\\text{share}', plain: 'log2 of {N}' };
  ok(F.check(e, 60).length === 0 && F.draw(e, F.rng(1)).tex.startsWith('\\frac{1}{ ') && /\\text\{share\}$/.test(F.draw(e, F.rng(1)).tex), 'TeX groups \\frac{1} and \\text{share} pass through, {N} fills');
  /* digit grouping (ENGINE-BACKLOG 1440): tex groups a whole number of five or more digits, plain never does, four digits stay bare, a non-numeric field is untouched */
  const gr = (r) => F.draw({ ...kind('bellman'), gamma: [0.5], v: [10, 10], r: [r, r], tex: 'R {r}', plain: 'R {r}' }, F.rng(1));
  ok(gr(10000).tex === 'R 10{,}000' && gr(10000).plain === 'R 10000', 'tex groups 10000 as 10{,}000, plain stays 10000', gr(10000).tex + ' | ' + gr(10000).plain);
  ok(gr(1048576).tex === 'R 1{,}048{,}576' && gr(1048576).plain === 'R 1048576', 'tex groups 1048576 as 1{,}048{,}576, plain stays bare', gr(1048576).tex);
  ok(gr(9999).tex === 'R 9999' && gr(100).tex === 'R 100', 'four digits and fewer stay ungrouped in tex', gr(9999).tex);
  { const p = F.draw({ ...kind('bytes'), dtype: { fp32: 4 }, n: [70], tex: '{n}B {dtype} {bytes}', plain: '{n}B {dtype}' }, F.rng(1));
    ok(p.tex === '70B fp32 4', 'a non-numeric field (dtype) is written as it is', p.tex); }
  { const p = F.draw({ ...kind('log2'), k: [20, 20], tex: '\\log_2 {N}', plain: 'log2 of {N}' }, F.rng(1));
    ok(p.tex === '\\log_2 1{,}048{,}576' && p.plain === 'log2 of 1048576', 'a log2 of 2^20 reads 1{,}048{,}576 in tex only', p.tex); }
}

/* ---- D. the state ---- */
{
  const store = new Map();
  const g = { console, setTimeout, clearTimeout, localStorage: { getItem: (k) => (store.has(k) ? store.get(k) : null), setItem: (k, v) => { store.set(k, String(v)); }, removeItem: (k) => { store.delete(k); }, clear: () => store.clear() } };
  g.window = g; g.globalThis = g; g.ZQ = { emit() {}, on() {} };
  g.fetch = async (url) => { const f = path.join(APP, String(url)); if (!fs.existsSync(f)) return { status: 404, ok: false, json: async () => null }; const t = fs.readFileSync(f, 'utf8'); return { status: 200, ok: true, json: async () => JSON.parse(t) }; };
  vm.createContext(g);
  for (const f of ['state.js']) vm.runInContext(fs.readFileSync(path.join(APP, 'js', f), 'utf8'), g, { filename: f });
  const S = g.ZQ.state;
  store.clear(); S._reload();
  ok(Array.isArray(S.warmupAi.list()) && S.warmupAi.list().length === 0, 'state.warmupAi starts empty');
  const e = S.warmupAi.record(14, 120, ['pow2', 'log2']);
  ok(e.score === 14 && e.seconds === 120 && e.kinds.join() === 'pow2,log2' && /^\d{4}-\d{2}-\d{2}$/.test(e.date), 'a round is { date, score, seconds, kinds }', JSON.stringify(e));
  ok(S.warmup.list().length === 0, 'state.warmup (arithmetic) is untouched');
  const mental = S.hours.filter ? S.hours.filter((h) => h.block === 'mental') : [];
  ok(mental.length === 1 && mental[0].source === 'warmup-ai' && mental[0].minutes === 2, 'two minutes go to mental with source warmup-ai', JSON.stringify(mental));
  S.warmup.record(40, 120);
  ok(S.warmup.list().length === 1 && S.warmupAi.list().length === 1, 'each history keeps to itself');
  const sm = S.summary();
  ok(sm.warmupAiLast === 14 && sm.warmupAiTrend.join() === '14' && sm.warmupLast === 40 && sm.warmupTrend.join() === '40', 'summary reads each history separately', JSON.stringify([sm.warmupAiLast, sm.warmupLast]));
  ok(S.hours.filter((h) => h.block === 'mental').map((h) => h.source).sort().join() === 'warmup,warmup-ai', 'both sources log to the mental block');
  /* an old save without the key loads */
  store.clear(); store.set('zq.state', JSON.stringify({ v: 1, warmup: { history: [{ date: '2026-01-01', score: 30, at: 1 }] } }));
  const key = [...store.keys()][0]; void key;
  S._reload();
  ok(Array.isArray(S.warmupAi.list()), 'a document with no warmupAi key loads with an empty history');
}

/* ---- E. the validator on the mini fixture ---- */
{
  const h = openHarness({ name: 'figures' });
  const w = h.path('content/warmup-ai.json');
  const put = (d) => fs.writeFileSync(w, JSON.stringify(d, null, 2));
  const msg = (r) => r.errors.join(' | ');
  let r = h.validate();
  ok(r.code === 0 && /\b0 errors\b/.test(r.out), 'the fixture with warmup-ai.json: 0 errors', msg(r).slice(0, 300));
  fs.rmSync(w);
  r = h.validate(); ok(r.code === 0 && !r.all.some((l) => /warmup-ai/.test(l)), 'no warmup-ai.json: 0 errors and nothing said');
  const fault = (name, edit, re) => { const d = clone(fixture); edit(d); put(d); const x = h.validate(); ok(x.code !== 0 && x.errors.some((l) => re.test(l)), `validator: ${name}`, msg(x).slice(0, 300)); };
  fault('an unknown kind', (d) => { d.kinds[0].kind = 'cube'; }, /warmup-ai\.json.*unknown kind "cube"/);
  fault('a field the kind does not fill', (d) => { d.kinds[0].tex = '{N}'; }, /does not fill/);
  fault('a range out of order', (d) => { d.kinds[1].k = [9, 3]; }, /out of order/);
  fault('a softmax2 pair that is not whole', (d) => { d.kinds.find((e) => e.kind === 'softmax2').pairs.push([2, 5]); }, /not whole/);
  fault('a bellman draw that is not whole', (d) => { const b = d.kinds.find((e) => e.kind === 'bellman'); b.gamma = [0.9]; b.v = [11, 19]; }, /no whole gamma times v/);
  fault('a lesson that does not exist', (d) => { d.kinds[0].lesson = 'ai-sample/l99-nothing'; }, /not a lesson of course "ai-sample"/);
  fault('a lesson of a course that is not AI strand', (d) => { d.kinds[0].lesson = 'algo-think/l1-basics'; }, /not an AI-strand course/);
  fault('an unknown course', (d) => { d.kinds[0].lesson = 'no-such/l1'; }, /unknown course/);
  fault('a lesson with no course part', (d) => { d.kinds[0].lesson = 'l1'; }, /lesson must read "course\/lesson"|unknown course/);
  fault('a missing seconds', (d) => { delete d.seconds; }, /seconds.*required/);
  fault('no kinds', (d) => { d.kinds = []; }, /non-empty list/);
  fault('a duplicate id', (d) => { d.kinds[1].id = d.kinds[0].id; }, /duplicate id/);
  fault('a negative weight', (d) => { d.kinds[0].weight = -1; }, /weight must be a number above 0/);
  h.close();
}

console.log(`${n - fails} of ${n} checks passed`);
process.exit(fails ? 1 : 0);
