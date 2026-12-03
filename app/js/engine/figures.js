/* AI figures: the AI strand's warm-up row (ENGINE-BACKLOG 1438; author side docs/AUTHORING.md "AI figures").
   One-line figures the AI courses teach, answered as a whole number in the warm-up's numeric box. Content (content/warmup-ai.json)
   chooses the kinds, ranges, weights, wording and the lesson that unlocks each; this file computes the operands and the answer.
   Pure functions, no DOM: loaded by index.html as ZQ.figures and by the node tools (validate, test-figures, figures-sample) with
   require('../js/engine/figures.js').
     ZQ.figures.ready                          resolves once content.js has read content/warmup-ai.json (config() is null when the file is absent)
     ZQ.figures.config()                       the file as read, or null
     ZQ.figures.KINDS                          the fixed kinds: pow2 log2 surprisal softmax2 scale dense bytes bellman
     ZQ.figures.FIELDS                         the template fields each kind fills ({k}, {N} and so on)
     ZQ.figures.check(entry)                   the static problems of one kinds[] entry (messages), none when it is well formed
     ZQ.figures.draw(entry, rng)               one problem { id, kind, fields, tex, plain, ans, lesson }
     ZQ.figures.unlocked(cfg, isDone)          the entries whose lesson ("course/lesson") isDone() accepts
     ZQ.figures.problem(cfg, rng, prev, isDone) one problem by weight from the unlocked entries; the same problem never follows itself
     ZQ.figures.firstLocked(cfg)               the lesson that unlocks the first kind in the file (named on Today when nothing is unlocked)
     ZQ.figures.rng(seed)                      a seeded generator (ZQ.arith.rng's mulberry32)
   Every answer is a whole number of at least 0; check() draws 500 seeds per entry and reports the first that is not. */
(function (root) {
  'use strict';

  const rngFrom = (seed) => { let a = (Number(seed) || 0) >>> 0; return () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; };
  const pick = (rng, a, b) => a + Math.floor(rng() * (b - a + 1));
  const from = (rng, list) => list[Math.floor(rng() * list.length)];
  const isInt = Number.isInteger;
  const isRange = (r) => Array.isArray(r) && r.length === 2 && r.every(isInt);
  const hundredths = (x) => Math.round(x * 100);   // gamma as an integer count of hundredths, so gamma * v is tested exactly
  const wholeGV = (g, v) => (hundredths(g) * v) % 100 === 0;

  /* Per kind: what the entry must hold (a range is [lo, hi] of integers, a list is non-empty) and the fields a template may use */
  const SPEC = {
    pow2: { ranges: ['k'], fields: ['k'] },
    log2: { ranges: ['k'], fields: ['k', 'N'] },
    surprisal: { ranges: ['k'], fields: ['k', 'N'] },
    softmax2: { lists: ['pairs'], fields: ['a', 'b'] },
    scale: { lists: ['d'], ranges: ['s'], fields: ['d', 's', 'score', 'root'] },
    dense: { ranges: ['nin', 'nout'], fields: ['nin', 'nout'] },
    bytes: { lists: ['n'], maps: ['dtype'], fields: ['n', 'dtype', 'bytes'] },
    bellman: { ranges: ['r', 'v'], lists: ['gamma'], fields: ['r', 'gamma', 'v'] },
  };
  const KINDS = Object.keys(SPEC);
  const FIELDS = Object.fromEntries(KINDS.map(k => [k, SPEC[k].fields.slice()]));

  /* The answer from the fields, written independently of draw() so check() and the tests compare two routes */
  const answer = (kind, f) => {
    switch (kind) {
      case 'pow2': return 2 ** f.k;
      case 'log2': case 'surprisal': return f.k;
      case 'softmax2': return 100 * f.a / (f.a + f.b);
      case 'scale': return f.s;
      case 'dense': return f.nin * f.nout + (f.bias ? f.nout : 0);
      case 'bytes': return f.n * f.bytes;
      case 'bellman': return f.r + hundredths(f.gamma) * f.v / 100; /* exact: 0.7 * 90 is 62.99... in floating point */
      default: return NaN;
    }
  };

  const fieldsOf = (kind, e, rng) => {
    switch (kind) {
      case 'pow2': return { k: pick(rng, e.k[0], e.k[1]) };
      case 'log2': case 'surprisal': { const k = pick(rng, e.k[0], e.k[1]); return { k, N: 2 ** k }; }
      case 'softmax2': { const [a, b] = from(rng, e.pairs); return { a, b }; }
      case 'scale': { const d = from(rng, e.d), s = pick(rng, e.s[0], e.s[1]), root = Math.round(Math.sqrt(d)); return { d, s, root, score: s * root }; }
      case 'dense': return { nin: pick(rng, e.nin[0], e.nin[1]), nout: pick(rng, e.nout[0], e.nout[1]), bias: e.bias === true };
      case 'bytes': { const dtype = from(rng, Object.keys(e.dtype)); return { n: from(rng, e.n), dtype, bytes: e.dtype[dtype] }; }
      case 'bellman': {
        /* gamma * v must be whole: draw gamma, then v from the values of its range that make it so */
        const gs = e.gamma.filter(g => { for (let v = e.v[0]; v <= e.v[1]; v++) if (wholeGV(g, v)) return true; return false; });
        if (!gs.length) throw new Error('bellman: no value of v in range makes gamma times v whole');
        const gamma = from(rng, gs), vs = []; for (let v = e.v[0]; v <= e.v[1]; v++) if (wholeGV(gamma, v)) vs.push(v);
        return { r: pick(rng, e.r[0], e.r[1]), gamma, v: from(rng, vs) };
      }
      default: throw new Error('unknown kind ' + kind);
    }
  };

  /* {name} placeholders, no spaces inside the braces. Only a name that some kind fills counts as a placeholder; any other brace group
     (\tfrac{1}{2}, \text{share}) is TeX and passes through. TeX braces that hold a bare field name are written with spaces: 2^{ {k} }. */
  const ALL = new Set(KINDS.flatMap(k => SPEC[k].fields));
  /* tex groups a whole number of five or more digits as the courses do (1{,}048{,}576, ENGINE-BACKLOG 1440); plain and four digits stay bare */
  const group = (v) => (/^-?\d{5,}$/.test(String(v)) ? String(v).replace(/\B(?=(\d{3})+$)/g, '{,}') : String(v));
  const fill = (t, f, grouped) => String(t).replace(/\{(\w+)\}/g, (m, k) => (ALL.has(k) && Object.prototype.hasOwnProperty.call(f, k) ? (grouped ? group(f[k]) : String(f[k])) : m));
  const slots = (t) => [...String(t).matchAll(/\{(\w+)\}/g)].map(m => m[1]).filter(k => ALL.has(k));

  const draw = (e, rng = Math.random) => {
    const f = fieldsOf(e.kind, e, rng), ans = answer(e.kind, f);
    return { id: e.id, kind: e.kind, fields: f, tex: fill(e.tex, f, true), plain: fill(e.plain, f), ans, lesson: e.lesson };
  };

  /* The static problems of one entry; the 500-seed answer sweep is last so structural messages come first */
  const check = (e, seeds = 500) => {
    const bad = [];
    if (!e || typeof e !== 'object') return ['is not an object'];
    const spec = SPEC[e.kind];
    if (!spec) return [`unknown kind "${e.kind}" (the kinds are ${KINDS.join(', ')})`];
    (spec.ranges || []).forEach(k => {
      if (!isRange(e[k])) bad.push(`${k} must be a range [low, high] of two whole numbers`);
      else if (e[k][0] > e[k][1]) bad.push(`${k} is out of order: ${e[k][0]} is above ${e[k][1]}`);
    });
    (spec.lists || []).forEach(k => { if (!Array.isArray(e[k]) || !e[k].length) bad.push(`${k} must be a non-empty list`); });
    (spec.maps || []).forEach(k => { if (!e[k] || typeof e[k] !== 'object' || Array.isArray(e[k]) || !Object.keys(e[k]).length) bad.push(`${k} must be a map such as { "fp32": 4, "bf16": 2 }`); });
    if (e.kind === 'softmax2' && Array.isArray(e.pairs)) e.pairs.forEach((p, i) => {
      if (!Array.isArray(p) || p.length !== 2 || !p.every(x => isInt(x) && x > 0)) bad.push(`pairs[${i}] must be two positive whole numbers`);
      else if (!isInt(100 * p[0] / (p[0] + p[1]))) bad.push(`pairs[${i}] = [${p}] gives ${100 * p[0] / (p[0] + p[1])} per cent, which is not whole`);
    });
    if (e.kind === 'scale' && Array.isArray(e.d)) e.d.forEach((d, i) => { if (!isInt(d) || d < 1 || !isInt(Math.sqrt(d))) bad.push(`d[${i}] = ${d} is not a perfect square`); });
    if (e.kind === 'bytes') {
      if (Array.isArray(e.n)) e.n.forEach((n, i) => { if (!isInt(n) || n < 1) bad.push(`n[${i}] = ${n} must be a positive whole number of billions`); });
      if (e.dtype && typeof e.dtype === 'object') Object.entries(e.dtype).forEach(([k, v]) => { if (!isInt(v) || v < 1) bad.push(`dtype.${k} = ${v} must be a positive whole number of bytes`); });
    }
    if (e.kind === 'bellman' && Array.isArray(e.gamma)) e.gamma.forEach((g, i) => {
      if (typeof g !== 'number' || !(g > 0 && g < 1)) bad.push(`gamma[${i}] = ${g} must be a number between 0 and 1`);
      else if (isRange(e.v) && e.v[0] <= e.v[1] && !(() => { for (let v = e.v[0]; v <= e.v[1]; v++) if (wholeGV(g, v)) return true; return false; })()) bad.push(`gamma[${i}] = ${g} gives no whole gamma times v for v in [${e.v}]`);
    });
    if (e.kind === 'dense' && e.bias !== undefined && typeof e.bias !== 'boolean') bad.push('bias must be true or false');
    ['tex', 'plain'].forEach(t => {
      if (typeof e[t] !== 'string' || !e[t].trim()) { bad.push(`${t} must be a template string`); return; }
      slots(e[t]).forEach(s => { if (!spec.fields.includes(s)) bad.push(`${t} uses {${s}}, which kind ${e.kind} does not fill (it fills ${spec.fields.join(', ')})`); });
    });
    if (bad.length) return bad;
    const rng = rngFrom(1438);
    for (let i = 0; i < seeds; i++) {
      let p; try { p = draw(e, rng); } catch (x) { return [x.message]; }
      if (!isInt(p.ans) || p.ans < 0) return [`seed ${i + 1} gives the answer ${p.ans}, which is not a whole number of at least 0 (${JSON.stringify(p.fields)})`];
    }
    return [];
  };

  const lessonOf = (e) => String(e && e.lesson || '');
  const unlocked = (cfg, isDone) => ((cfg && cfg.kinds) || []).filter(e => typeof isDone === 'function' && isDone(lessonOf(e)));
  const firstLocked = (cfg) => { const e = ((cfg && cfg.kinds) || [])[0]; return e ? lessonOf(e) : null; };

  /* One problem by weight from the unlocked entries; the same problem (same text) never follows itself */
  const problem = (cfg, rng = Math.random, prev = null, isDone = null) => {
    const list = unlocked(cfg, isDone);
    if (!list.length) return null;
    const bag = [];
    list.forEach(e => { const w = e.weight != null ? +e.weight : 1; for (let i = 0; i < Math.round(w * 100); i++) bag.push(e); });
    const from0 = bag.length ? bag : list;
    let p = null;
    for (let guard = 0; guard < 200; guard++) {
      p = draw(from0[Math.floor(rng() * from0.length)], rng);
      if (!prev || p.tex !== prev.tex) return p;
    }
    return p;
  };

  /* The file is read by content.js (which knows from the manifest whether it exists, so an absent file costs no request); config() reads it live */
  const C0 = root && root.ZQ && root.ZQ.content;
  const ready = Promise.resolve(C0 && C0.ready).catch(() => { /* optional: no config */ });
  const config = () => { const d = C0 && C0.warmupAi && C0.warmupAi(); return d && Array.isArray(d.kinds) ? d : null; };

  const api = {
    ready, config, KINDS, FIELDS, check, draw, problem, unlocked, firstLocked, answer, slots,
    rng: (seed) => ((root && root.ZQ && root.ZQ.arith && root.ZQ.arith.rng) || rngFrom)(seed),
  };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  if (root) { root.ZQ = root.ZQ || {}; root.ZQ.figures = api; }
})(typeof window !== 'undefined' ? window : null);
