#!/usr/bin/env node
// Same-course reuse (ENGINE-BACKLOG 972). A new problem set must not reuse its own course's lessons, quizzes, reviews, homework or other problem sets:
// the numbers, a matrix (up to a scalar and a transpose) or a run of sentences (DECISIONS session AB reuse rule, session AC reuse rulings).
// fresh-check.mjs ran against exams, the bank and drills and against other courses; it did not compare a set with its own course.
//
// Usage (from app/): node tools/same-course-reuse.mjs [--all | --file <json>] [--json] [--no-waivers] [--content <dir>]
//   --all            every problems-<n>.json of every course and every generated fluency-* set (ENGINE-BACKLOG 1420; --no-fluency leaves them out; --write-baseline rewrites the fluency baseline) (the gate: exit 1 on an unwaived error)
//   --all-exams      also compare each set with every exam and mock the course's skills do not reach (parts[] items included): warnings tagged [all-exams], never gating    --no-extras   leave out the warning-only kinds ratio, xparam, story, chain-union (engine pass 7 remainder, package 3)
//   --file <json>    one file of any kind (a review, homework or lesson too; a generated fluency-* set is read as its drawn prompts, --fluency-seeds n per family, default 8); fresh-check.mjs --file runs this by default for problems-<n>.json (--no-same-course to skip)
//   --numbers n      shared distinctive numbers needed for a numbers hit (default 3)       --df n   a number or matrix held by more than n units of the app is not distinctive (default 40)
//   --warn-run n     shared words in one run for a text warning (default 10)                 --error-run n   for a text error (default 12)
//   --boiler n       a shingle held by more than n units of the app is boilerplate (default 20)      --no-retold   leave out the retold and rate kinds      --learn   rewrite tools/retold-model.json from the content
// Kinds: numbers (warning), matrix (error; also a symmetric 2 by 2 equal after aM + bI, ENGINE-BACKLOG 1058), text (warning from --warn-run words, error from --error-run), and four shapes from reuse-shapes.mjs (ENGINE-BACKLOG 993, errors since 1059,
// --no-shapes off, --shape-df n: a shape held by more than n files is stock): function (a function with its interval or factorisation), pair (two consecutive part keys in one sentence),
// transform (a polynomial or number set shifted and scaled), region (corners, circle with integrand, end points with route). Two kinds of engine pass AF part 1 (retold-reuse.mjs, ENGINE-BACKLOG 1075 to 1080, errors,
// --no-retold off): retold (a part tells again a screen, review item, homework item or other set of its course: the feedback, explain and why lines are read as well as the stem; sentences compared with numbers, maths and
// rare names masked, or a chain of three steps in order) and rate (0.4167 or 5/12 against 41.7%, with a second number shared; a per cent is also read as a fraction by the numbers and pair kinds).
// The word frequencies and stock sentences come from the content itself when it is the app's own, else from the snapshot tools/retold-model.json (`--learn` rewrites it). The sources are every other file of the course (lessons with their quizzes,
// reviews, homework, problem sets; the generated fluency-* files are left out). Waivers: tools/same-course-waivers.json, or "reuseWaiver": "reason" on the item.
import { readFileSync, readdirSync, existsSync, writeFileSync } from 'node:fs';
import { join, dirname, resolve, relative, isAbsolute, sep } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { shapesOf, buildIndex, matchShapes } from './reuse-shapes.mjs';
import { learn, buildModel, prep, markStock, buildSentenceIndex, containersOf, scanRetold, matchRates, rateEvidence, ratiosOf, givensOf, buildStoryIndex, storyMatches, courseWordDf, questionMatches, storyWords, buildStepIndex, chainUnion } from './retold-reuse.mjs';

const HERE = dirname(fileURLToPath(import.meta.url));
const APP = join(HERE, '..');
const rd = (p) => JSON.parse(readFileSync(p, 'utf8'));
const jsonFiles = (d) => (existsSync(d) ? readdirSync(d).filter((f) => f.endsWith('.json')).sort() : []);

// ---- text of a unit ----
const TEXT_KEYS = new Set(['prose', 'question', 'prompt', 'brief', 'definition', 'constraints', 'stem', 'text', 'title', 'columns', 'name']);
const SKIP_TEXT = new Set(['feedback', 'explain', 'hints', 'hint', 'why', 'wrong', 'solution', 'starter', 'tests', 'examples', 'canvas', 'rubric', 'answer', 'skills', 'tags', 'id']);
const NOT_DATA = new Set(['starter', 'solution', 'tests', 'examples', 'id', 'skills', 'tags', 'rubric', 'model', 'data', 'fn']);
function collect(node, out, on) {
  if (typeof node === 'string') { if (on) out.push(node); return; }
  if (Array.isArray(node)) { for (const v of node) collect(v, out, on); return; }
  if (node && typeof node === 'object') for (const [k, v] of Object.entries(node)) {
    if (SKIP_TEXT.has(k)) continue;
    if (k === 'options' && Array.isArray(v) && node.shuffle !== false && (node.kind === 'choice' || node.kind === 'multi')) { for (const o of v) { collect(o, out, on); out.push(' | '); } continue; }
    collect(v, out, on || TEXT_KEYS.has(k));
  }
}
// everything the learner or the key shows: text, options, answers, slips, explanations (code and ids left out), for numbers and matrices
function allStrings(node, out = [], numOut = []) {
  if (typeof node === 'string') { out.push(node); return { out, numOut }; }
  if (typeof node === 'number') { numOut.push(node); return { out, numOut }; }
  if (Array.isArray(node)) { for (const v of node) allStrings(v, out, numOut); return { out, numOut }; }
  if (node && typeof node === 'object') for (const [k, v] of Object.entries(node)) { if (!NOT_DATA.has(k)) allStrings(v, out, numOut); }
  return { out, numOut };
}
// The strings the reuse shapes read (ENGINE-BACKLOG 1054, R2): no shape comes from a wrong entry, the feedback written for a wrong entry (byKey) or an incorrect option, since a slip's formula is not the problem's.
const SLIP_KEYS = new Set(['wrong', 'byKey']);
function shapeStrings(node, out = []) {
  if (typeof node === 'string') { out.push(node); return out; }
  if (Array.isArray(node)) { for (const v of node) shapeStrings(v, out); return out; }
  if (node && typeof node === 'object') { if (node.correct === false) return out; for (const [k, v] of Object.entries(node)) { if (!NOT_DATA.has(k) && !SLIP_KEYS.has(k)) shapeStrings(v, out); } }
  return out;
}
// The lines the learner reads after answering (ENGINE-BACKLOG 1075): every `feedback` line (correct, generic, byKey), `explain` and `why`, wherever they sit (a choice option's why too).
function fbOf(node, out = [], on = false) {
  if (typeof node === 'string') { if (on) out.push(node); return out; }
  if (Array.isArray(node)) { for (const v of node) fbOf(v, out, on); return out; }
  if (node && typeof node === 'object') for (const [k, v] of Object.entries(node)) { if (!NOT_DATA.has(k)) fbOf(v, out, on || k === 'feedback' || k === 'explain' || k === 'why'); }
  return out;
}
// Boilerplate sentences of AUTHORING are cut out and break a run (the same list as fresh-check.mjs STOPLIST, plus the common answer-format lines)
const STOPLIST = [
  /put the (?:lines|steps|proof|derivation|argument|lines of the \w+) in order(?:, a reason in each line)?\.?/g,
  /(?:leave out|move|drop) the (?:\w+ )?(?:lines?|steps?|ones?) (?:that )?(?:do(?:es)? not belong|(?:is|are) flawed)\.?/g,
  /select all that apply:?\.?/g,
  /give (?:your answer |the answer |it )?(?:to |as |in )?(?:\w+ )?(?:decimal places?|significant figures|a fraction or a decimal|a decimal|a percentage|pounds)\.?/g,
  /say the (?:reasoning|argument) aloud (?:first|before you answer)\.?/g,
  /which statements? (?:is|are) (?:right|true)\?/g,
  /what does (?:it|that) (?:print|return)\?/g,
];
// Sentences: maths spans, commands and numbers become "#"; an answer-format sentence (give, type, enter, round, express, using ...) is cut out, and so is any
// sentence held by BOILER_SENT or more units of the app (a stock instruction, found by frequency); the rest is one token list with a "|" between sentences.
// A sentence that asks the stock question (what is, how many, which, find ...) or says how to answer is the task or the format, not the setting: the ruling allows the same standard task.
const FORMAT_LEAD = /^(?:give|type|enter|round|answer|express|using|use|state|report|quote|input|what|how|which|why|who|find|work out|calculate|compute|by how|is |does |do |can |are |write down)\b|\b(?:decimal places?|significant figures?|nearest (?:penny|pound|whole|integer|cent|hundredth|tenth)|as a (?:fraction|decimal|percentage)|exact fraction|minus sign)\b/;
export function sentences(strings) {
  let s = strings.join(' \n ').toLowerCase().replace(/```[a-z+]*/g, ' ');
  for (const re of STOPLIST) s = s.replace(re, ' | ');
  s = s.replace(/\$\$[\s\S]*?\$\$|\$[^$]*\$/g, ' # ').replace(/\\[a-z]+|\\[\\,;:!{}()[\]]/g, ' # ').replace(/\d+(?:[.,]\d+)*(?:e[+-]?\d+)?/g, ' # ');
  const out = [];
  for (const sen of s.split(/(?<=[.?!;:])\s+|\s*\|\s*|\n/)) {
    const tk = (sen.match(/[a-z]+|#/g) ?? []).filter((t, i, o) => !(t === '#' && o[i - 1] === '#'));
    if (!tk.some((t) => t !== '#') || FORMAT_LEAD.test(tk.join(' '))) continue;
    out.push(tk.join(' '));
  }
  return out;
}
const BOILER_SENT = 5;
const SHAPE_KINDS = ['function', 'pair', 'transform', 'region'];
const RETOLD_KINDS = ['retold', 'rate'];   // errors since ENGINE-BACKLOG 1075 to 1080 (engine pass AF part 1)
const MAT_STOCK = 40;   // a matrix (up to a scalar and a transpose) held by more than this many files of other courses and the exams is a textbook staple
const tokensOf = (sens, sdf) => sens.filter((x) => (sdf.get(x) ?? 0) < BOILER_SENT).flatMap((x, i) => (i ? ['|', ...x.split(' ')] : x.split(' ')));
const STOP = new Set('what is the of and a an to in on for with that this which be are by it its at as from has have then give find how many much do does you your one two'.split(' '));
const informative = (g) => new Set(g.filter((t) => t !== '#' && !STOP.has(t))).size >= 3;
const NG = 8;
function shingles(tk) { const o = []; for (let i = 0; i + NG <= tk.length; i++) { const g = tk.slice(i, i + NG); if (!g.includes('|') && informative(g)) o.push(g.join(' ')); } return o; }
function longestRun(a, b) {   // longest common run, scored in words ("#" joins a run and does not count)
  let best = 0, end = 0, endLen = 0, prev = new Array(b.length + 1).fill(0), prevL = prev.slice();
  for (let i = 1; i <= a.length; i++) {
    const cur = new Array(b.length + 1).fill(0), curL = cur.slice();
    for (let j = 1; j <= b.length; j++) if (a[i - 1] === b[j - 1] && a[i - 1] !== '|') {
      cur[j] = prev[j - 1] + (a[i - 1] === '#' ? 0 : 1); curL[j] = prevL[j - 1] + 1;
      if (cur[j] > best) { best = cur[j]; end = i; endLen = curL[j]; }
    }
    prev = cur; prevL = curL;
  }
  return { len: best, text: a.slice(end - endLen, end).join(' ') };
}

// ---- numbers ----
// Distinctive: not a whole number up to 20, not a year, not a standard constant, not a number held by more than DF units of the app.
const CONSTS = new Set(['0.5', '0.25', '0.75', '0.1', '0.05', '0.01', '0.001', '0.025', '0.975', '0.95', '0.99', '0.9', '1.5', '1.96', '1.645', '2.576', '2.33', '3.14', '3.1416', '2.718', '1.414', '0.693', '0.6931', '0.0001', '0.005', '0.0005', '0.2', '0.3', '0.4', '0.6', '0.7', '0.8', '0.15', '0.35', '0.45', '0.55', '0.65', '0.85', '0.02', '0.03', '0.04', '0.06', '0.07', '0.08', '0.09', '2.5', '3.5', '4.5', '0.125', '0.375', '0.625', '0.875', '0.2', '1.2', '1.25', '1.6449', '2.3263', '2.5758']);   // the normal quantiles at 90, 95, 97.5, 99 and 99.5 per cent are textbook constants, with their levels
const stockInt = (v) => Number.isInteger(v) && (Math.abs(v) <= 20 || (v >= 1900 && v <= 2100) || [25, 30, 40, 50, 60, 75, 100, 200, 250, 500, 1000, 10000, 365, 252, 12, 24, 120, 150, 300, 400, 600, 1200].includes(Math.abs(v)));
function numberSet(strs, nums) {
  const out = new Map();   // key -> value
  const add = (v) => { if (!Number.isFinite(v) || v === 0 || stockInt(v)) return; const key = String(+Math.abs(v).toPrecision(9)); if (CONSTS.has(key)) return; out.set(key, Math.abs(v)); };
  for (const s of strs) {
    const t = s.replace(/(?<=\d)(?:,|\{,\}|\\,|\\;| )(?=\d{3}(?!\d))/g, '').replace(/\\frac\{(\d+)\}\{(\d+)\}|\\[td]frac\{(\d+)\}\{(\d+)\}/g, ' ');   // thousands separators; a typed fraction is not a number here
    for (const m of t.matchAll(/(?<![\w.])\d+(?:\.\d+)?(?![\w])/g)) add(Number(m[0]));
    for (const m of t.matchAll(/(\d+(?:\.\d+)?)\s*(?:\\%|%)/g)) add(Number(m[1]) / 100);   // a per cent is the fraction it stands for (ENGINE-BACKLOG 1080): 41.7% meets 0.417
  }
  for (const v of nums) add(v);
  return out;
}

// Values within 0.2% of each other (2249, 2250, 2251; 0.5833, 0.583333) are one number: a rounding or a band, not a second figure.
function cluster(entries) {
  const s = [...entries].sort((a, b) => a[1] - b[1]), out = [];
  for (const e of s) { const l = out[out.length - 1]; if (l && Math.abs(e[1] - l[1]) <= 2e-3 * Math.abs(l[1])) continue; out.push(e); }
  return out;
}
// A simple scale: a whole number from 2 to 12, 1.5 or 2.5, or the reciprocal of one (a decimal shift, times 10 or 100, is how probabilities and percentages relate: not counted).
const niceScale = (r) => { if (!(r > 0)) return false; const ok = (x) => [1.5, 2.5].some((v) => Math.abs(x - v) < 1e-6 * v) || (Math.abs(x - Math.round(x)) < 1e-6 * x && Math.round(x) >= 2 && Math.round(x) <= 12); return ok(r) || ok(1 / r); };
function sharedClustered(tn, s) { return cluster(tn.filter(([k]) => s.nums.has(k))); }

// ---- matrices ----
function cellValue(c) {
  let s = c.trim().replace(/\\[td]?frac\{(-?[\d.]+)\}\{(-?[\d.]+)\}/g, '($1/$2)').replace(/\\[,;! ]|\s+/g, '').replace(/^\+/, '');
  const m = s.match(/^(-?)\(?(-?[\d.]+)(?:\/(-?[\d.]+))?\)?$/);
  if (!m) { const n = s.match(/^-?\d*\.?\d+$/); return n ? Number(s) : NaN; }
  const v = Number(m[2]) / (m[3] === undefined ? 1 : Number(m[3]));
  return m[1] ? -v : v;
}
function parseLatexMatrices(s) {
  const out = [];
  for (const m of s.matchAll(/\\begin\{([pbv]?)matrix\}([\s\S]*?)\\end\{\1matrix\}/g)) out.push(m[2].split(/\\\\/).map((r) => r.split('&').map(cellValue)).filter((r) => r.length && !(r.length === 1 && Number.isNaN(r[0]) && false)));
  for (const m of s.matchAll(/\[\s*\[[^[\]]*\](?:\s*,\s*\[[^[\]]*\])+\s*\]/g)) { try { const a = JSON.parse(m[0]); if (Array.isArray(a) && a.every(Array.isArray)) out.push(a.map((r) => r.map((x) => (typeof x === 'number' ? x : NaN)))); } catch { /* not a matrix */ } }
  return out;
}
function jsonMatrices(node, out) {   // canvas matrices ({ rows }) and state.matrix
  if (Array.isArray(node)) { for (const v of node) jsonMatrices(v, out); return; }
  if (!node || typeof node !== 'object') return;
  for (const [k, v] of Object.entries(node)) {
    if ((k === 'rows' || k === 'matrix') && Array.isArray(v) && v.length && v.every((r) => Array.isArray(r) && r.every((x) => typeof x === 'number'))) out.push(v);
    else if (v && typeof v === 'object') jsonMatrices(v, out);
  }
}
const fmt = (x) => String(+x.toPrecision(9));
function canonOne(rows) {   // divide by the first non-zero entry (row-major), so a non-zero multiple, negative ones too, gives one form
  const flat = rows.flat(), p = flat.find((x) => Math.abs(x) > 1e-12);
  return `${rows.length}x${rows[0].length}:` + flat.map((x) => fmt(x / p + 0)).join(',');
}
export function matrixKey(rows) {   // null when it is not a numeric matrix of two or more rows and columns, or is stock (identity, zero, fewer than three distinct non-zero sizes)
  if (!rows.length || rows.length < 2 || rows.some((r) => r.length !== rows[0].length) || rows[0].length < 2 || rows.flat().some((x) => !Number.isFinite(x))) return null;
  const flat = rows.flat();
  if (flat.every((x) => Math.abs(x) < 1e-12)) return null;
  const t = rows[0].map((_, j) => rows.map((r) => r[j]));
  const a = canonOne(rows), b = canonOne(t);
  const p = flat.find((x) => Math.abs(x) > 1e-12);
  const norm = flat.map((x) => Math.abs(x / p));
  const identity = rows.length === rows[0].length && rows.every((r, i) => r.every((x, j) => (i === j ? Math.abs(x - p) < 1e-12 : Math.abs(x) < 1e-12)));
  if (identity) return null;
  if (new Set(norm.filter((x) => x > 1e-12).map(fmt)).size < 3) return null;
  return a < b ? a : b;
}

// A second key for a symmetric 2 by 2 matrix with a nonzero off-diagonal and unequal diagonal (ENGINE-BACKLOG 1058): aM + bI has the eigenvectors of M, so (p - r) / q is the one number that survives it.
// The textbook case p = r (eigenvectors (1, 1) and (1, -1)) is stock and left out.
export function eigenKey(rows) {
  if (rows.length !== 2 || rows.some((r) => r.length !== 2) || rows.flat().some((x) => !Number.isFinite(x))) return null;
  const [[p, q], [q2, r]] = rows;
  if (Math.abs(q - q2) > 1e-12 || Math.abs(q) < 1e-12 || Math.abs(p - r) < 1e-12) return null;
  return `eig2:${fmt((p - r) / q + 0)}`;
}
const matrixKeys = (rows) => [matrixKey(rows), eigenKey(rows)].filter(Boolean);
// Numeric keys (answer, answers, wrong[].value): a whole number or one of three significant figures or fewer (a computed tail such as 0.0406 is a consequence of the setting, not part of it).
function keyNums(node, out = []) {
  if (Array.isArray(node)) { for (const v of node) keyNums(v, out); return out; }
  if (node && typeof node === "object") for (const [k, v] of Object.entries(node)) {
    const ok = (x) => typeof x === "number" && (Number.isInteger(x) || String(+Math.abs(x).toPrecision(9)).replace(".", "").replace(/^0+/, "").length <= 3);
    if (k === "answer" && ok(v)) out.push(v);
    else if (k === "answers" && Array.isArray(v)) v.forEach((x) => ok(x) && out.push(x));
    else if (k === "wrong" && Array.isArray(v)) v.forEach((w) => w && ok(w.value) && out.push(w.value));
    else if (v && typeof v === "object" && !NOT_DATA.has(k)) keyNums(v, out);
  }
  return out;
}
// The model answers of longform items (ENGINE-BACKLOG 1106): read by the sentence test, a hit that needs one is a warning tagged [model]
function modelsOf(node, out = []) {
  if (Array.isArray(node)) { for (const v of node) modelsOf(v, out); return out; }
  if (node && typeof node === 'object') for (const [k, v] of Object.entries(node)) { if (k === 'model' && typeof v === 'string') out.push(v); else if (v && typeof v === 'object' && !NOT_DATA.has(k)) modelsOf(v, out); }
  return out;
}
const isFluency = (f) => /^fluency-/.test(f);
function unitsOfFile(doc, rel, nested = false) {
  const u = [];
  const add = (path, node, stem, meta = {}) => {
    const sec = [], mats = [], osec = [];
    for (const n of stem ? [stem, node] : [node]) { collect(n, sec, false); }
    collect(node, osec, false);
    const { out, numOut } = allStrings(stem ? [stem, node] : node);
    for (const s of out) for (const m of parseLatexMatrices(s)) mats.push(m);
    jsonMatrices(stem ? [stem, node] : node, mats);
    if (!sec.length && !out.length) return;
    const fbs = fbOf(node);
    u.push({ file: rel, path, ...meta, sec, osec: stem ? osec : sec, fbs, ofbs: fbs, models: modelsOf(node), ratios: ratiosOf(sec), givens: givensOf(sec), sens: sentences(sec), nums: numberSet(sec, keyNums([stem, node])), mats: new Set(mats.flatMap(matrixKeys)), shapes: shapesOf(shapeStrings(stem ? [stem, node] : node), stem ? null : node) });
  };
  const withParts = (path, q, i) => {
    const id = { id: q.id, skills: q.skills };   // the item's id and skills: an exam item belongs to the courses whose skills it carries
    add(path, q, undefined, { cont: 'items', idx: i, hasParts: Array.isArray(q.parts), ...id });
    if (Array.isArray(q.parts)) { const { parts, ...stem } = q; q.parts.forEach((p, j) => add(`${path}.parts[${j}]`, p, stem, { cont: path, idx: j, part: true, ...id })); }
  };
  if (nested) { (doc.parts ?? []).forEach((pt, pi) => (pt.items ?? []).forEach((q, i) => withParts(`parts[${pi}].items[${i}]`, q, i))); return u; }   // an exam file whose items sit in parts[].items: read only by --all-exams (engine pass 7 remainder, package 3)
  (doc.screens ?? []).forEach((s, i) => add(`screens[${i}]`, s, undefined, { cont: 'screens', idx: i }));
  (Array.isArray(doc.quiz) ? doc.quiz : doc.quiz?.items ?? []).forEach((q, i) => add(`quiz[${i}]`, q, undefined, { cont: 'quiz', idx: i }));
  (doc.items ?? []).forEach((q, i) => withParts(`items[${i}]`, q, i));
  return u;
}
const courseFiles = (C, c) => jsonFiles(join(C, 'courses', c)).filter((f) => f !== 'course.json' && !isFluency(f));

// Frequencies count distinct files (a part repeats its item's stem, so units would count one item several times).
export function loadCorpus(C, { model: modelMode } = {}) {
  const df = { num: new Map(), mat: new Map(), sh: new Map(), sen: new Map(), rat: new Map() };
  const bump = (m, k, f) => { let a = m.get(k); if (!a) m.set(k, (a = new Set())); a.add(f); };
  const byFile = new Map(), all = [], courses = existsSync(join(C, 'courses')) ? readdirSync(join(C, 'courses')).sort() : [];
  const add = (rel, units) => { all.push(...units); return units; };
  for (const c of courses) for (const f of courseFiles(C, c)) { const rel = `courses/${c}/${f}`; byFile.set(rel, add(rel, unitsOfFile(rd(join(C, rel)), rel))); }
  // the exams hold the course's items too (engine pass 8 B): an item of a topic, stage or mock exam belongs to each course whose course.json lists one of its skills
  const skillCourse = new Map(), topicCourse = new Map();
  for (const c of courses) { const p = join(C, 'courses', c, 'course.json'); if (!existsSync(p)) continue; const cj = rd(p); for (const k of Object.keys(cj.skills ?? {})) skillCourse.set(k, c); if (cj.topic) topicCourse.set(String(cj.topic), c); }
  const examByCourse = new Map(), allExamUnits = [], nestedExam = [];
  for (const sub of ['exams', 'bank']) for (const f of jsonFiles(join(C, sub))) {
    const doc = rd(join(C, sub, f)), us = add(`${sub}/${f}`, unitsOfFile(doc, `${sub}/${f}`));
    if (sub !== 'exams') continue;
    allExamUnits.push(...us); nestedExam.push(...unitsOfFile(doc, `${sub}/${f}`, true));
    for (const x of us) {
      const cs = new Set((x.skills ?? []).map((k) => skillCourse.get(k)).filter(Boolean));
      if (!cs.size && !x.skills?.length && topicCourse.has(String(doc.topic))) cs.add(topicCourse.get(String(doc.topic)));   // an item with no skills follows its exam's topic
      for (const c of cs) { let a = examByCourse.get(c); if (!a) examByCourse.set(c, (a = [])); a.push(x); }
    }
  }
  for (const x of all) for (const sn of x.sens) bump(df.sen, sn, x.file);
  const sdf = new Map([...df.sen].map(([k, v]) => [k, v.size]));
  for (const x of all) {
    x.tk = tokensOf(x.sens, sdf); x.sh = new Set(shingles(x.tk));
    for (const k of x.nums.keys()) bump(df.num, k, x.file);
    for (const k of x.mats) bump(df.mat, k, x.file);
    for (const k of x.ratios.keys()) bump(df.rat, k, x.file);
    for (const k of x.sh) bump(df.sh, k, x.file);
  }
  for (const m of [df.sh]) for (const [k, v] of m) m.set(k, v.size);
  const sidx = buildIndex(all);   // reuse shapes (function, pair, transform, region): reuse-shapes.mjs
  const live = modelMode ? modelMode === 'live' : resolve(C) === resolve(join(APP, 'content'));
  const snapPath = join(HERE, 'retold-model.json');
  const model = buildModel(all, live || !existsSync(snapPath) ? null : rd(snapPath));   // retold sentences and chains, rate forms: retold-reuse.mjs (word frequencies and stock sentences of the whole content)
  for (const x of nestedExam) { x.tk = tokensOf(x.sens, sdf); x.sh = new Set(shingles(x.tk)); prep(x, model); markStock(x, model); }   // not in `all`: the frequencies and the model stay as they were; these units are sources of --all-exams only
  allExamUnits.push(...nestedExam);
  return { df, byFile, courses, sdf, sidx, model, rIdx: new Map(), conts: new Map(), units: all, examByCourse, allExamUnits, extra: new Map() };
}

// ---- scan ----
const O = (argv, k, d) => { const i = argv.indexOf(k); return i >= 0 && argv[i + 1] !== undefined ? argv[i + 1] : d; };
export function scanSet(corpus, rel, doc, opts = {}) {
  const { numbers = 3, df: DF = 15, warnRun = 10, errorRun = 12, boiler = 5, shapes = true, shapeDf = 4, retold = true, exams = true, examBaseline = null, extras = true, allExams = false } = opts;   // allExams: the sources are every exam and mock the course's own skills do not reach (warnings, tag all-exams)
  const course = rel.split('/')[1], hits = [];
  const mine = corpus.byFile.get(rel) ?? unitsOfFile(doc, rel);
  if (!corpus.byFile.has(rel)) for (const x of mine) { x.tk = tokensOf(x.sens, corpus.sdf); x.sh = new Set(shingles(x.tk)); }
  if (!corpus.byFile.has(rel)) for (const x of mine) { prep(x, corpus.model); markStock(x, corpus.model); }
  const ownUnits = allExams ? [] : [...corpus.byFile.entries()].filter(([f]) => f !== rel && f.startsWith(`courses/${course}/`)).flatMap(([, us]) => us);
  const reached = new Set(corpus.examByCourse?.get(course) ?? []), xk = `${course}${exams ? '+x' : ''}${allExams ? '+all' : ''}`;
  const examUnits = allExams ? (corpus.allExamUnits ?? []).filter((u) => !reached.has(u)) : exams ? corpus.examByCourse?.get(course) ?? [] : [];   // the items of the topic, stage and mock exams that carry this course's skills
  const examSet = new Set(examUnits);
  const sources = [...ownUnits, ...examUnits];
  const outside = (m, k) => [...(m.get(k) ?? [])].filter((f) => !f.startsWith(`courses/${course}/`)).length;   // files of other courses and exams: a figure the course alone repeats is the reuse, not a stock number
  const dfn = (k) => outside(corpus.df.num, k);
  // an index of shingles over the sources, for the text kind
  const idx = new Map();
  sources.forEach((s, i) => { for (const g of s.sh) if ((corpus.df.sh.get(g) ?? 0) <= boiler) { let a = idx.get(g); if (!a) idx.set(g, (a = [])); a.push(i); } });
  const best = new Map();   // item|source file|kind -> hit
  const keep = (t, s, kind, score, evidence, texts, pairs, tag) => {
    const item = t.path.replace(/\.parts\[\d+\]$/, ''), part = t.path.includes('.parts[') ? Number(t.path.match(/parts\[(\d+)\]$/)[1]) + 1 : null;
    const k = `${item}|${s.file}|${kind}`, o = best.get(k), exam = s.file.startsWith('exams/');
    if (!o || score > o.score || (score === o.score && part && !o.part)) best.set(k, { file: rel, item, itemPath: item, part, kind, source: `${s.file}:${s.path}`, sourceId: s.id, exam, tag, score, evidence, texts, pairs });
  };
  for (const t of mine) {
    // numbers
    const tn = [...t.nums].filter(([k]) => dfn(k) <= DF);
    const tset = new Map(tn);
    for (const s of sources) {
      if (!t.nums.size || !s.nums.size) continue;
      const sn = [...s.nums].filter(([k]) => dfn(k) <= DF);
      const shared = sharedClustered(tn, s).map(([k]) => k);
      if (shared.length >= numbers) keep(t, s, 'numbers', shared.length, `${shared.length} shared distinctive numbers (${shared.slice(0, 6).join(' ')})`);
      else if (sn.length && tn.length) {   // the same numbers under one common, simple scale factor (a homework figure times four)
        const tc = cluster(tn), sc = cluster(sn);
        const cnt = new Map();
        for (const [, x] of tc) for (const [, y] of sc) { const r = x / y; if (!niceScale(r)) continue; const kk = String(+r.toPrecision(5)); let a = cnt.get(kk); if (!a) cnt.set(kk, (a = new Set())); a.add(x); }
        let top = null;
        for (const [kk, a] of cnt) if (a.size >= numbers && (!top || a.size > top[1])) top = [kk, a.size];
        if (top && top[1] >= Math.max(numbers, Math.ceil(0.5 * Math.min(tc.length, sc.length)))) {
          const f = Number(top[0]), pairs = [];
          for (const [a, x] of tc) { const y = sc.find(([, y]) => Math.abs(x / y - f) < 1e-4 * f); if (y) pairs.push(`${a}=${top[0]}x${y[0]}`); }
          if (pairs.length >= numbers) keep(t, s, 'numbers', pairs.length, `${pairs.length} numbers share the scale factor ${top[0]} (${pairs.slice(0, 5).join(' ')})`);
        }
      }
    }
    // matrices
    for (const mk of t.mats) { if (outside(corpus.df.mat, mk) > MAT_STOCK) continue; for (const s of sources) if (s.mats.has(mk)) keep(t, s, 'matrix', 1, mk.startsWith('eig2:') ? `symmetric 2 by 2 matrix with the eigenvectors of this one (equal after aM + bI; (p - r) / q = ${mk.slice(5)})` : `matrix ${mk.replace(/^\d+x\d+:/, '[').replace(/,/g, ' ')}] equal up to a scalar and a transpose`); }
    // reuse shapes: a function with its interval or factorisation, a key pair, a shifted or scaled set, a region with its integrand (ENGINE-BACKLOG 993; errors since 1059)
    if (shapes) {
      for (const h of matchShapes(t, corpus.sidx, rel, (f) => f.startsWith(`courses/${course}/`), { df: shapeDf })) keep(t, h.src, h.kind, h.score, h.evidence);
      if (examSet.size) for (const h of matchShapes(t, corpus.sidx, rel, (f) => f.startsWith('exams/'), { df: shapeDf })) if (examSet.has(h.src)) keep(t, h.src, h.kind, h.score, h.evidence);   // the course's own exam items, by the same-course shapes
    }
    // text
    const cand = new Set();
    for (const g of t.sh) for (const i of idx.get(g) ?? []) cand.add(i);
    for (const i of cand) {
      const s = sources[i], r = longestRun(t.tk, s.tk);
      if (r.len >= warnRun) keep(t, s, 'text', r.len, `${r.len} shared words: "${r.text.slice(0, 90)}"`);
    }
  }
  // retold sentences and chains (ENGINE-BACKLOG 1075, 1076, 1078) and rate forms (1080): retold-reuse.mjs
  if (retold) {
    const courseAll = [...corpus.byFile.entries()].filter(([f]) => f.startsWith(`courses/${course}/`)).flatMap(([, us]) => us);   // the index holds every file of the course, the target's own too (a hit never meets it: sentenceMatches skips the target's file)
    if (!corpus.rIdx.has(xk)) corpus.rIdx.set(xk, buildSentenceIndex(courseAll.concat(examUnits).filter((x) => !x.part), courseAll));
    const srcContainers = [];
    for (const [f, us] of allExams ? [] : corpus.byFile) if (f !== rel && f.startsWith(`courses/${course}/`)) { if (!corpus.conts.has(f)) corpus.conts.set(f, containersOf(us)); srcContainers.push([f, corpus.conts.get(f)]); }
    const exFiles = new Map(); for (const u of examUnits) { let a = exFiles.get(u.file); if (!a) exFiles.set(u.file, (a = [])); a.push(u); }
    for (const [f, us] of exFiles) { const ck = `${f}|${allExams ? 'all' : course}`; if (!corpus.conts.has(ck)) corpus.conts.set(ck, containersOf(us)); srcContainers.push([f, corpus.conts.get(ck)]); }
    scanRetold({ rel, mine, idx: corpus.rIdx.get(xk), srcContainers, keep, model: corpus.model });
    for (const t of mine) { if (t.hasParts) continue; for (const s of sources) { if (s.part) continue; const r = matchRates(t, s); if (r) keep(t, s, 'rate', 1, rateEvidence(r), [r.x.sentence, r.y.sentence]); } }
  }
  // ENGINE-BACKLOG 1088 (ratio), 1153 (xparam), 1128 (story), 1106 (chain-union): warnings only, one tag per kind; the longform model answer is read by the sentence test (tag model)
  if (extras) {
    const ex = (c, mk) => { const k = `${xk}|${c}`; if (!corpus.extra.has(k)) corpus.extra.set(k, mk()); return corpus.extra.get(k); };
    const courseAll2 = allExams ? [] : [...corpus.byFile.entries()].filter(([f]) => f.startsWith(`courses/${course}/`)).flatMap(([, us]) => us);
    const flat = courseAll2.concat(examUnits).filter((s) => !s.hasParts);   // the indexes are kept per course, so they hold the target's own file too: a match against it is skipped below
    const byKey = (name) => ex(name, () => { const m = new Map(); for (const s of flat) for (const k of (name === 'ratio' ? s.ratios : s.givens).keys()) { let a = m.get(k); if (!a) m.set(k, (a = [])); a.push(s); } return m; });
    const rIdx = byKey('ratio'), gIdx = byKey('given');
    for (const t of mine) {
      if (t.hasParts) continue;
      for (const [k, txt] of t.ratios) { if (outside(corpus.df.rat, k) > 3) continue; for (const s of rIdx.get(k) ?? []) { if (s.file === rel) continue; const o = s.ratios.get(k); if (o !== txt) keep(t, s, 'ratio', 1, `the ratio ${k} of two stated amounts (${txt} here, ${o} there)`); } }
      if (t.skills?.length) for (const [k, txt] of t.givens) { if (outside(ex('gdf', () => { const m = new Map(); for (const u of corpus.units) for (const g of u.givens.keys()) { let a = m.get(g); if (!a) m.set(g, (a = new Set())); a.add(u.file); } return m; }), k) > 12) continue; for (const s of gIdx.get(k) ?? []) { if (s.file === rel) continue; const sk = (s.skills ?? []).filter((x) => t.skills.includes(x)); if (sk.length) keep(t, s, 'xparam', 1, `a given "${txt}" here and "${s.givens.get(k)}" there (${k}), one skill (${sk[0]})`); } }
    }
    const cdf = ex('cdf', () => courseWordDf([...corpus.byFile.entries()].filter(([f]) => f.startsWith(`courses/${course}/`)).flatMap(([, us]) => us)));
    const sIdx = corpus.rIdx.get(xk);   // a question that holds a source question whole, from units that also share two particular words (a stock task asked in new words is not reuse)
    if (sIdx) for (const t of mine) { if (t.hasParts) continue; const tw = storyWords(t, corpus.model, cdf); for (const m of questionMatches(t, sIdx, rel)) if ([...tw].filter((w) => storyWords(m.b.unit, corpus.model, cdf).has(w)).length >= 2) keep(t, m.b.unit, 'question', m.n, `a question that holds a source question whole, with a phrase added or a word changed: "${m.a.raw.slice(0, 90)}" against "${m.b.raw.slice(0, 90)}"`, [m.a.raw, m.b.raw]); }
    const stIdx = ex('story', () => buildStoryIndex(flat, corpus.model, cdf));
    for (const t of mine) { if (t.hasParts) continue; for (const m of storyMatches(t, stIdx, rel, corpus.model, cdf).slice(0, 3)) keep(t, m.s, 'story', m.n, `${m.n} particular words in common (${m.words.slice(0, 6).join(' ')}) and one question skeleton: "${m.q[0].slice(0, 80)}" against "${m.q[1].slice(0, 80)}"`, m.q); }
    const stepIdx = ex('steps', () => buildStepIndex(flat));
    const byItem = new Map(); for (const t of mine) if (t.part) { let a = byItem.get(t.cont); if (!a) byItem.set(t.cont, (a = [])); a.push(t); }
    for (const parts of byItem.values()) { parts.sort((x, y) => x.idx - y.idx); const u = chainUnion(parts, stepIdx, rel); if (u) keep(u[0].t, u[0].s, 'chain-union', u.length, `${u.length} parts (${u.map((h) => h.t.idx + 1).join(', ')}) each follow a step of ${new Set(u.map((h) => `${h.s.file}|${h.s.cont}`)).size} different sources: ${u.map((h) => `${h.s.file.replace(/^courses\/[^/]+\//, '')}:${h.s.path}`).join(', ')}`); }
  }
  const waive = waivers(rel, doc);
  for (const h of best.values()) {
    if (allExams && (!h.exam || h.kind === 'ratio' || h.kind === 'rate')) continue;   // --all-exams: only exam and mock sources (the sentence index also holds the course's own files, which the default mode already reports: no second line), and no ratio or rate (27 of 27 were chance, review-pkg3-reuse-hits)
    const NEW =['ratio', 'xparam', 'story', 'chain-union', 'question'].includes(h.kind);
    h.level = h.kind === 'matrix' || SHAPE_KINDS.includes(h.kind) || RETOLD_KINDS.includes(h.kind) || (h.kind === 'text' && h.score >= errorRun) ? 'error' : 'warn';   // the four shapes became errors in ENGINE-BACKLOG 1059 (rules tightened in 1053 to 1058)
    // [exam-reuse] and [slip-line]: the two checks of engine pass 8 B. A set that existed before them (tools/reuse-baseline.json) is told, not failed, until its hits are triaged; a new set fails.
    let tag = h.exam ? 'exam-reuse' : h.tag;
    if (NEW) { h.level = 'warn'; tag = h.kind; h.tag = tag; }   // the detections of engine pass 7 remainder, package 3 are warnings, never errors
    if (h.tag === 'model') { h.level = 'warn'; tag = 'model'; }   // a hit that needs a longform model answer is a warning
    if (allExams) { h.level = 'warn'; h.tag = tag = 'all-exams'; h.allExams = true; }
    if (tag && !NEW && !allExams && tag !== 'model' && examBase(rel, examBaseline)) { h.level = 'warn'; h.baseline = tag; }
    const w = waive(h);
    if (w) { h.waived = w; }
    hits.push(h);
  }
  return hits.sort((a, b) => a.item.localeCompare(b.item, undefined, { numeric: true }) || a.kind.localeCompare(b.kind));
}

// A waiver may name the source it clears: "source": "courses/c/l1.json", a list of such files, or { "file": ..., "item": "items[2]" or the item id, "text": "a phrase of either text of a pair" }. With no source it clears every hit of its item and kind; a top-level "text" narrows any waiver to the hits whose pairs hold that phrase.
function sourceOk(src, h) {
  if (!src) return true;
  if (Array.isArray(src)) return src.some((x) => sourceOk(x, h));
  const o = typeof src === 'string' ? { file: src } : src, [sf, sp] = [h.source.split(':')[0], h.source.slice(h.source.indexOf(':') + 1)];
  if (o.file && !(sf === o.file || sf === `courses/${o.file}` || sf.endsWith(`/${o.file}`))) return false;
  if (o.item && !(o.item === h.sourceId || sp === o.item || sp.startsWith(`${o.item}.`) || sp.startsWith(`${o.item}[`))) return false;
  if (o.text && !(h.pairs ?? [h.texts ?? []]).some((p) => p.slice(0, 2).some((t) => String(t).toLowerCase().includes(String(o.text).toLowerCase())))) return false;
  return true;
}
// A waiver may carry a top-level "text" too (engine pass 8 C): it clears only the hits where either text of a pair holds that phrase, against any source.
function textOk(text, h) { return !text || (h.pairs ?? [h.texts ?? []]).some((p) => p.slice(0, 2).some((t) => String(t).toLowerCase().includes(String(text).toLowerCase()))); }
let baselineSet = null;
function examBase(rel, opt) {
  if (opt === false || process.env.ZQ_EXAM_ERRORS) return false;
  if (!baselineSet) { const p = join(HERE, 'reuse-baseline.json'); baselineSet = new Set(existsSync(p) ? rd(p) : []); }
  return baselineSet.has(rel);
}
// Waivers: tools/same-course-waivers.json ([{ file, item, kind (or "*"), reason }]) and "reuseWaiver": "reason" on an item.
let waiverList = null;
function waivers(rel, doc) {
  if (!waiverList) { const p = process.env.ZQ_WAIVERS ?? join(HERE, 'same-course-waivers.json'); waiverList = existsSync(p) && !process.env.ZQ_NO_WAIVERS ? rd(p) : []; }
  const byItem = new Map((doc.items ?? []).filter((q) => typeof q.reuseWaiver === 'string' && q.reuseWaiver.trim()).map((q) => [q.id, q.reuseWaiver]));
  return (h) => {
    const id = (doc.items?.[Number(h.item.match(/\d+/)[0])] ?? {}).id;
    if (byItem.has(id)) return byItem.get(id);
    const w = waiverList.find((x) => x.file === rel && x.item === id && (x.kind === '*' || x.kind === h.kind) && sourceOk(x.source, h) && textOk(x.text, h));
    return w ? w.reason : null;
  };
}

export const fmtHit = (h, doc) => `[same-course-reuse]${h.allExams ? ' [all-exams]' : h.baseline ? ` [${h.baseline}]` : h.tag === 'model' ? ' [model]' : ''} ${h.waived ? 'waived' : h.level}  ${h.file}  ${(doc?.items?.[Number(h.item.match(/\d+/)[0])] ?? {}).id ?? h.item}  ${h.item}${h.part ? ` part ${h.part}` : ''}  ${h.kind}  <-  ${h.source}${h.exam && h.sourceId ? ` (exam item ${h.sourceId})` : ''}  ${h.evidence}`;
// Every matched pair of a hit, one per line: the target's text, then the source's (engine pass 8 B: --pairs).
export const fmtPairs = (h) => (h.pairs ?? (h.texts ? [h.texts] : [])).map((p) => `      pair: "${String(p[0]).replace(/\s+/g, ' ')}"  <-  "${String(p[1]).replace(/\s+/g, ' ')}"`);

/* A generated fluency set (AUTHORING section 16) as a problem-set shaped document: each family drawn at `seeds` seeds, the distinct prompts as items.
   --file reads it, and so does --all (ENGINE-BACKLOG 1420, same --fluency-seeds default of 8); the corpus of sources still leaves fluency-* out. The drawn numbers are random, so the text and shape kinds are the ones that mean something.
   --all reads tools/same-course-reuse-fluency-baseline.json (--fluency-baseline <path>): an error hit of a fluency set listed there is a warning [fluency-baseline], any other is an error, and a listed entry that no longer occurs is reported [stale-baseline] (a warning).
   Entries are keyed by set file, family id, kind and source (file and path), never by the drawn text. --write-baseline (with --all) rewrites the file from the current errors; --file shows the raw findings. */
const FLU_BASE = join(HERE, 'same-course-reuse-fluency-baseline.json');
const fluKey = (h) => `${h.file}|${h.family}|${h.kind}|${h.source}`;
const fluFiles = (C) => (existsSync(join(C, 'courses')) ? readdirSync(join(C, 'courses')).sort() : []).flatMap((c) => jsonFiles(join(C, 'courses', c)).filter(isFluency).map((f) => `courses/${c}/${f}`));
const fluencyDoc = async (doc, seeds) => {
  const { gen } = await import('./fluency-rules.mjs');
  const items = [], seen = new Set();
  for (const f of doc.families ?? []) {
    const r = gen.sample(f, { seeds, set: doc.id || 'set' });
    for (const it of r.items ?? []) if (!seen.has(it.prompt)) { seen.add(it.prompt); items.push({ id: `${f.id}-${it.seed}`, family: f.id, question: it.prompt }); }
  }
  return { id: doc.id, items };
};
const main = async () => {
  const argv = process.argv.slice(2), has = (k) => argv.includes(k);
  const C = O(argv, '--content', join(APP, 'content'));
  const opts = { numbers: Number(O(argv, '--numbers', 3)), df: Number(O(argv, '--df', 15)), warnRun: Number(O(argv, '--warn-run', 10)), errorRun: Number(O(argv, '--error-run', 12)), boiler: Number(O(argv, '--boiler', 5)), shapes: !has('--no-shapes'), shapeDf: Number(O(argv, '--shape-df', 4)), retold: !has('--no-retold'), exams: !has('--no-exams'), extras: !has('--no-extras') };
  if (has('--no-waivers')) process.env.ZQ_NO_WAIVERS = '1';
  if (has('--exam-errors')) process.env.ZQ_EXAM_ERRORS = '1';
  const corpus = loadCorpus(C, { model: has('--learn') ? 'live' : undefined });
  if (has('--learn')) { const snap = learn(corpus.units); writeFileSync(join(HERE, 'retold-model.json'), JSON.stringify(snap) + '\n'); console.log(`[same-course-reuse] learned ${Object.keys(snap.wdf).length} words over ${snap.N} files and ${snap.stock.length} stock sentences into tools/retold-model.json`); return; }
  let rels = [];
  if (O(argv, '--file', null)) { const abs = resolve(O(argv, '--file')), r = relative(resolve(C), abs); rels = [r.split(sep).join('/')]; }
  else if (has('--all')) rels = [...corpus.byFile.keys()].filter((f) => /\/problems-\d+\.json$/.test(f)).concat(has('--no-fluency') ? [] : fluFiles(C));
  else { console.error('usage: same-course-reuse.mjs --all | --file <json> [--json] [--no-waivers] [--numbers n] [--df n] [--warn-run n] [--error-run n] [--content dir]'); process.exit(2); }
  const all = [];
  for (const rel of rels) {
    const doc = isFluency(rel.split('/').pop()) ? await fluencyDoc(rd(join(C, rel)), has('--fluency-seeds') ? Number(O(argv, '--fluency-seeds', 8)) : 8) : rd(join(C, rel)), id = (h) => (doc.items?.[Number(h.item.match(/\d+/)[0])] ?? {}).id;
    const fam = (h) => (doc.items?.[Number(h.item.match(/\d+/)[0])] ?? {}).family;
    for (const h of scanSet(corpus, rel, doc, opts)) all.push({ ...h, family: fam(h), line: fmtHit(h, doc), itemId: id(h) });
    if (has('--all-exams')) for (const h of scanSet(corpus, rel, doc, { ...opts, allExams: true })) all.push({ ...h, line: fmtHit(h, doc), itemId: id(h) });   // every exam and mock, warnings only, never gating
  }
  // fluency baseline (ENGINE-BACKLOG 1420): only in --all
  const basePath = resolve(O(argv, '--fluency-baseline', FLU_BASE));
  const fluRels = new Set(rels.filter((r) => isFluency(r.split('/').pop())));
  if (has('--all') && has('--write-baseline')) {
    const sets = {};
    for (const h of all) if (fluRels.has(h.file) && h.level === 'error' && !h.waived) (sets[h.file] ??= new Set()).add(`${h.family}|${h.kind}|${h.source}`);
    const out = Object.fromEntries(Object.keys(sets).sort().map((f) => [f, [...sets[f]].sort().map((k) => { const [family, kind, ...src] = k.split('|'); return { family, kind, source: src.join('|') }; })]));
    writeFileSync(basePath, JSON.stringify({ _about: 'ENGINE-BACKLOG 1420: error findings of generated fluency sets that existed when same-course-reuse.mjs --all began to read them (shown as warnings). Written by --all --write-baseline, never by hand; keyed by set, family, kind and source, not by drawn text. The audit session fixes a set and rewrites this file; an entry whose finding no longer occurs is reported [stale-baseline].', sets: out }, null, 1) + '\n');
    console.log(`[same-course-reuse] wrote ${basePath}: ${Object.keys(out).length} set(s), ${Object.values(out).reduce((n, a) => n + a.length, 0)} entr(ies)`);
    return;
  }
  const stale = [];
  if (has('--all') && fluRels.size) {
    const base = existsSync(basePath) ? rd(basePath).sets ?? {} : {}, keys = new Set(Object.entries(base).flatMap(([f, a]) => a.map((e) => `${f}|${e.family}|${e.kind}|${e.source}`)));
    const seen = new Set();
    for (const h of all) if (fluRels.has(h.file) && h.level === 'error' && !h.waived && keys.has(fluKey(h))) { seen.add(fluKey(h)); h.level = 'warn'; h.baseline = 'fluency-baseline'; h.line = h.line.replace(/ error /, ' warn ').replace('[same-course-reuse]', '[same-course-reuse] [fluency-baseline]'); }
    for (const k of keys) { const f = k.split('|')[0]; if (!seen.has(k) && fluRels.has(f)) stale.push(k); }
    for (const k of stale) { const [f, fam, kind, ...src] = k.split('|'); console.log(`[same-course-reuse] [stale-baseline] warn  ${f}  family ${fam}  ${kind}  <-  ${src.join('|')}  no longer occurs: rerun with --all --write-baseline`); }
  }
  if (has('--json')) console.log(JSON.stringify(all.map(({ line, ...h }) => h), null, 1));
  else for (const h of all) { console.log(h.line); if (has('--pairs')) for (const l of fmtPairs(h)) console.log(l); }
  const errs = all.filter((h) => h.level === 'error' && !h.waived), warns = all.filter((h) => h.level === 'warn' && !h.waived && !h.allExams), waived = all.filter((h) => h.waived), wide = all.filter((h) => h.allExams && !h.waived);
  const by = (l) => ['numbers', 'matrix', 'text', 'function', 'pair', 'transform', 'region', 'retold', 'rate', 'ratio', 'xparam', 'story', 'chain-union', 'question'].map((k) => `${k} ${l.filter((h) => h.kind === k).length}`).join(', ');
  if (!has('--json')) console.log(`[same-course-reuse] ${rels.length} file(s): ${errs.length} error(s) (${by(errs)}), ${warns.length} warning(s) (${by(warns)}), ${waived.length} waived${stale.length ? `, ${stale.length} stale baseline entr${stale.length === 1 ? 'y' : 'ies'}` : ''}`);
  if (!has('--json') && has('--all-exams')) console.log(`[same-course-reuse] --all-exams: ${wide.length} warning(s) against exams and mocks the course's skills do not reach (${by(wide)}); not gated`);
  process.exitCode = errs.length ? 1 : 0;
};
if (process.argv[1] && import.meta.url === pathToFileURL(resolve(process.argv[1])).href) main();
