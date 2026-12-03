#!/usr/bin/env node
/* Playthrough (docs/PLAN.md section 11): plays every written lesson with its authored answers, then opens every
   other route once, and fails on any check that is not correct, any lesson that does not reach its completion
   screen, and any console error. With --sets it also plays every written level review and homework, and with
   --exams every exam, through the set-mode test hook (window.ZQ.test), answering each item correctly.

   Usage (from the repository root or anywhere):
     node app/tools/playthrough.mjs                        every written lesson, then every route
     node app/tools/playthrough.mjs --all                  lessons, routes, every review and homework, every exam
     node app/tools/playthrough.mjs --all --shard 2/4      about every 4th item of the full item list (lessons, then sets, then exams): shard i of n
                                                           (1-based) runs the items whose sha1 of "kind|id" mod n is i-1 (a hash, not the position: adding an item moves no other item to another shard, so a shard's green cache stays valid; engine item 973), so shards 1/4 to 4/4 cover each item once. The routes and
                                                           their checks run in shard 1 only; --routes-only with any other shard has no items and passes with a note. Prints "shard i/n: K of N items"
     node app/tools/playthrough.mjs --all --list           print the item ids (lesson/, set/, exam/) the run would play, one per line, and exit (works with --shard; no browser)
     node app/tools/playthrough.mjs --all --changed        green-hash cache (tools/green-cache.mjs): every item that passes is recorded in app/tools/.green-cache.json (git-ignored) under kind, id and
                                                           viewport mode with one hash of the item's file, its course.json, the data files it names, its manifest entries and the engine (js, css, index.html,
                                                           vendor, playthrough.mjs, green-cache.mjs, the pinned CDN versions). --changed works with every item-selecting flag (--all, --sets, --exams, --drills, --fluency-all,
                                                           --problems all, --bank, --lesson and the rest), with --shard (the shard is taken first, then the filter, so shards partition identically on every machine) and with --list
                                                           (no browser, about a second), and plays only items whose hash is absent from or different to the cache. It prints "changed: K of N items (cache <file>)" and exits at once when K is 0.
                                                           A run without --changed behaves as before and seeds the cache; --no-cache records nothing; --cache <file> names another cache (concurrent shards may share one: writes lock, re-read, merge
                                                           and rename). A failed item, or any item after Python or the C++ compiler failed to load, is never recorded; --why, --headed and --shots still record. A mode is the viewports played
                                                           (desktop, mobile, narrow, tablet); a green for desktop+mobile also covers desktop. Drills run at the extra widths only, so their mode has no desktop. The route checks are one item ("routes")
                                                           hashed over all of content/ (their reads cannot be bounded) and tools/fixtures; content/manifest.json counts only through normalised slices, never as bytes.
     node app/tools/playthrough.mjs --sets                 every written level review and homework only
     node app/tools/playthrough.mjs --exams                every exam in content/exams only (combine with --sets)
     node app/tools/playthrough.mjs --set number-sense/review-1   one review or homework (repeatable)
     node app/tools/playthrough.mjs --exam topic-1.5       one exam (repeatable); topic-*, stage-* and mock-* all play the same way
     node app/tools/playthrough.mjs --lesson conditional/l3-shrinking     one lesson (add --routes for the routes too)
     node app/tools/playthrough.mjs --fluency equations/fluency-l3-opening-brackets   one generated fluency set (repeatable; --fluency fixture/<id> plays a fixture from tools/fixtures/fluency,
                                                           registered through the test hook, never as content): a failing attempt (the wrong line and the solution show, the result is not a pass,
                                                           nothing else in the save moves), then a passing one through Go again; the lesson's end card and course row and the Today practice row are checked
                                                           (--all plays every set in content, after the sets, and the fixtures; add --mobile for the phone width, where nothing may overflow)
     node app/tools/playthrough.mjs --fluency-all          every fluency set and the fixtures, one profile (lessons marked done as it goes; Today shows two rows and a link to #fluency-list, which the check reads)
     node app/tools/playthrough.mjs --problems equations/problems-3   one level problem set (repeatable; --problems fixture/<file> plays a fixture from tools/fixtures/problems, registered through the
                                                           test hook, never as content; --problems all plays every set in content and the fixtures, and --all includes them; items 845 to 851): the course card lists it,
                                                           one part is answered wrongly (its own feedback shows, the item earns part credit), then every part right through Go again; the first finish
                                                           earns the homework-scale XP and a repeat none, nothing else (reviews, homework, met levels, redo queue) moves; add --mobile for the phone width
     node app/tools/playthrough.mjs --bank probability-1   every item of one bank file (repeatable, or --bank all): dealt, answered right from its key, pass or fail per item
     node app/tools/playthrough.mjs --drill sample-cpp-row-sums   one drill (repeatable; --drills for every file in content/drills): the starter fails, the model
                                                           solution passes every hidden test, the stopwatch is read and recorded (add --mobile, --narrow or --tablet to repeat it at those sizes)
     node app/tools/playthrough.mjs --drill <id> --planted   the planted wrong solutions of a drill (item 844; use tools/planted-check.mjs, which wraps this)
     node app/tools/playthrough.mjs --session            the sample drill session: both drills, minutes per drill, result, carry, expiry (--drills includes it)
     node app/tools/playthrough.mjs --routes-only          (also: the weekly mixed review on Today: the state clock moves eight days on, the card appears above the practice rows,
                                                           "Not today" keeps it due, the review is played and recorded and the card clears, it is due again after seven days; mock-oa-code holdout and resit checks, mock versions in Prepare) only the routes, then the interview bank deck (due and new items, the 3-day box,
                                                           a miss, prerequisites, an old save, the pace line) and one exam sat with a
                                                           skewed Date.now so per-item seconds and the pace line are checked
     node app/tools/playthrough.mjs --shots out/shots      a screenshot per lesson screen and per route
     node app/tools/playthrough.mjs --problems <set> --shots out   also every part of every problem at 440 px (<set>-i<item>-p<part>-440.png)
     node app/tools/playthrough.mjs --shots out --mobile   also a 440 x 956 screenshot of each (name-440.png): the user's phone, iPhone 17 Pro Max
     node app/tools/playthrough.mjs --narrow               the old 390 x 844 pass (name-390.png), the stricter width; combine with --mobile
     node app/tools/playthrough.mjs --tablet               1032 x 1376 and 1376 x 1032 passes (name-1032.png, name-1376.png): iPad Pro 13-inch,
                                                           portrait and landscape. Every width gets the same "page is wider than the window"
                                                           checks. --mobile --tablet runs desktop (1280 x 860), phone and both tablet orientations.
                                                           The passes resize the window; touch is NOT emulated (no hasTouch or isMobile)
     node app/tools/playthrough.mjs --shots out --why      also each lesson task's (and set item's) Explanation sheet after the right
                                                           answer (name-why.png), and after a wrong one where the
                                                           tool can make one (a choice distractor, a numeric answer
                                                           well off): name-wrong.png and name-wrong-why.png; an
                                                           exam's result page with every explanation open
     node app/tools/playthrough.mjs --local-cdn <dir>      serve cdn.jsdelivr.net from local npm packages (see below)
     node app/tools/playthrough.mjs --headed               watch it

   A mock exam (mock-*) is also checked for what is special about it: a forward-only paper refuses to go back or jump
   ahead (and a no-skip paper refuses to move on unanswered), generated items repeat for the same seed (#exam/<id>/<seed>)
   and differ for another, a second sitting with the clock moved to zero (ZQExam.setRemaining; no real timer is waited
   for) submits itself and is marked with the paper's own scoring, and every attempt is kept. A review whose file has
   timed: { seconds, lockAtZero: true } is likewise sat once with the clock moved to zero: it must end by itself and be
   recorded with what was answered.
   Items with `parts` (ENGINE-BACKLOG 467) are answered part by part through the same hook (current() carries part and parts; continue()
   opens the next part before it moves on), code parts included. A timed review with a parts item is also sat to zero in part 2 (credit
   on the summary, the rest missed); a homework with a three-part item is sat with the last part left open (the draft keeps the open
   parts, the item is marked by its credit and is not right); a mock with a parts item is sat answering part 1 only (net score from the
   credit, "1 of n parts" on the result). A mock with `draw` (468) is checked for seeds (same seed, same items), balance across
   families, unseen items first, and the attempt's `drawn` and `seed`. Engine samples ("sample": true) are played with everything else
   and must stay out of the mock list, the bank deck, the drill list and the Review, Drill and You pages (checked with the routes).

   Needs Playwright (the globally installed package is found too) and Chromium at /opt/pw-browsers/chromium, else
   Playwright's own. Starts `python3 -m http.server` on a free port serving app/. A fresh browser profile is used, setup
   is completed through its form, then each lesson opens at #lesson/<course>/<lesson> and is driven through
   window.ZQ.test: answerCorrect(), check(), continue(), until current().kind is 'done'. Sets and exams use the same
   four calls: current().kind is 'start' (continue() begins), 'item' (answer, check, continue), 'submit', then 'done';
   a review must be recorded with every item right, a homework marked with every item right, an exam passed with
   every question right.
   A screen with a code widget is checked only after its Python (or C++ compiler) status reads ready; if it cannot load
   (no CDN access without --local-cdn) that is a failure, and an answer that applies with nothing to check is a failure too.

   --local-cdn <dir>: for machines without access to cdn.jsdelivr.net. <dir> holds unpacked npm tarballs:
     <dir>/pyodide-0.27.7/package/...                      for /pyodide/v0.27.7/full/...
     <dir>/mathlive-0.105.0/package/...                    for /npm/mathlive@0.105.0/...
     <dir>/cortex-js-compute-engine-0.30.2/package/...     for /npm/@cortex-js/compute-engine@0.30.2/...
     <dir>/yowasp-clang-21.1.4-3/package/...               for /npm/@yowasp/clang@21.1.4-3/... (the C++ compiler)
   (npm pack pyodide@0.27.7 mathlive@0.105.0 @cortex-js/compute-engine@0.30.2 @yowasp/clang@21.1.4-3, then untar each
   into <name>-<version>/.)
   The directory can also come from the ZQ_LOCAL_CDN environment variable. Google Fonts are stubbed with empty CSS unless <dir>/fonts/fonts.css exists (tools/fetch-local-cdn.sh), then the real ones are served.
   Without the flag those requests go to the network, and their failures are not counted as errors.

   Exit status: 0 when everything passed, 1 on any failure (a readable list is printed), 2 on a setup problem. */
import { spawn, execSync } from 'node:child_process';
import fs from 'node:fs';
import net from 'node:net';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import crypto from 'node:crypto';
import { createHasher, readCache, writeGreen, makeLookup, keyOf } from './green-cache.mjs';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const APP = process.env.ZQ_APP_DIR ? path.resolve(process.env.ZQ_APP_DIR) : path.resolve(HERE, '..');   // item 701: the overflow test plays a temporary copy
const CONTENT = path.join(APP, 'content');
const CHROMIUM = '/opt/pw-browsers/chromium';
const IGNORE_HOSTS = /(^|\.)cdn\.jsdelivr\.net$|(^|\.)fonts\.googleapis\.com$|(^|\.)fonts\.gstatic\.com$/;

/* ---------- Arguments ---------- */
const argv = process.argv.slice(2);
const opt = { mobile: false, narrow: false, tablet: false, why: false, lessons: [], shots: null, localCdn: null, routes: null, lessonsOn: true, headed: false, timeout: 20000, sets: false, exams: false, setIds: [], examIds: [], bankIds: [], drillIds: [], drillsAll: false, planted: false, sessionRun: false, all: false, shard: null, list: false, fluencyIds: [], problemsIds: [], problemsAll: false, changed: false, noCache: false, cache: null };
for (let i = 0; i < argv.length; i++) {
  const a = argv[i], next = () => { const v = argv[++i]; if (v == null || v.startsWith('--')) die(`${a} needs a value`); return v; };
  if (a === '--lesson') opt.lessons.push(next());
  else if (a === '--shots') opt.shots = path.resolve(next());
  else if (a === '--local-cdn') { const v = argv[i + 1]; if (v && !v.startsWith('--')) { opt.localCdn = path.resolve(v); i++; } else opt.localCdn = process.env.ZQ_LOCAL_CDN ? path.resolve(process.env.ZQ_LOCAL_CDN) : die('--local-cdn needs a directory (or set ZQ_LOCAL_CDN)'); }
  else if (a === '--mobile') opt.mobile = true;
  else if (a === '--narrow') opt.narrow = true;
  else if (a === '--tablet') opt.tablet = true;
  else if (a === '--why') opt.why = true;
  else if (a === '--routes') opt.routes = true;
  else if (a === '--no-routes') opt.routes = false;
  else if (a === '--routes-only') { opt.routes = true; opt.lessonsOn = false; }
  else if (a === '--headed') opt.headed = true;
  else if (a === '--sets') opt.sets = true;
  else if (a === '--exams') opt.exams = true;
  else if (a === '--set') { opt.setIds.push(next()); opt.sets = true; }
  else if (a === '--exam') { opt.examIds.push(next()); opt.exams = true; }
  else if (a === '--fluency') opt.fluencyIds.push(next());
  else if (a === '--fluency-all') opt.fluencyAll = true;   // ENGINE-BACKLOG 843: every fluency set (and the fixtures) in one profile, no lessons
  else if (a === '--problems') { const v = next(); if (v === 'all') opt.problemsAll = true; else opt.problemsIds.push(v); }   // ENGINE-BACKLOG 845 to 851: a level problem set, or every one
  else if (a === '--bank') opt.bankIds.push(next());
  else if (a === '--drill') opt.drillIds.push(next());
  else if (a === '--drills') opt.drillsAll = true;
  else if (a === '--planted') opt.planted = true;   // item 844: with --drill / --drills, check the planted wrong solutions instead (tools/planted-check.mjs wraps it)
  else if (a === '--session') opt.sessionRun = true;
  else if (a === '--all') opt.all = true;
  else if (a === '--list') opt.list = true;
  else if (a === '--changed') opt.changed = true;   // engine pass AC: replay only the items whose hash is not in the green cache (tools/green-cache.mjs)
  else if (a === '--no-cache') opt.noCache = true;
  else if (a === '--cache') opt.cache = path.resolve(next());
  else if (a === '--shard') { const v = next(), m = /^(\d+)\/(\d+)$/.exec(v); if (!m || +m[1] < 1 || +m[2] < 1 || +m[1] > +m[2]) die(`--shard needs i/n with 1 <= i <= n (for example 2/4), got "${v}"`); opt.shard = { i: +m[1], n: +m[2] }; }
  else if (a === '--help' || a === '-h') { console.log(fs.readFileSync(fileURLToPath(import.meta.url), 'utf8').split('*/')[0].replace(/^#!.*\n\/\* ?/, '')); process.exit(0); }
  else die(`unknown argument ${a} (try --help)`);
}

/* items 504-506: the extra viewport passes. Desktop is 1280 x 860; --mobile adds the user's phone (iPhone 17 Pro Max, 440 x 956),
   --narrow adds the old 390 x 844 pass, --tablet adds the user's iPad Pro 13-inch (1032 x 1376 portrait, 1376 x 1032 landscape).
   Resizing sets the width and height of every pass; it does not emulate touch. */
const DESKTOP = { w: 1280, h: 860 };
const EXTRA = [];
if (opt.mobile) EXTRA.push({ w: 440, h: 956, mode: 'mobile' });
if (opt.narrow) EXTRA.push({ w: 390, h: 844, mode: 'narrow' });
if (opt.tablet) EXTRA.push({ w: 1032, h: 1376, mode: 'tablet' }, { w: 1376, h: 1032, mode: 'tablet' });
const ANY_EXTRA = EXTRA.length > 0;
/* Engine pass 9 item d: at a phone width (600 px or less) learner text must stay inside the window. WIDE_PROBE runs in the page and returns false, or a short reason: the page is wider
   than the window, or a text element (one KaTeX span, a paragraph, an option) ends past the right edge, or a box that clips its overflow (overflow-x hidden or clip) holds text wider than
   itself. Boxes a learner can scroll (overflow-x auto or scroll) and svg, canvas and fixed or hidden elements are left out. */
const WIDE_PROBE = () => {
  const vw = window.innerWidth, page = document.documentElement.scrollWidth > vw + 1;
  const describe = (e) => `${e.tagName.toLowerCase()}${e.className && typeof e.className === 'string' ? '.' + e.className.trim().split(/\s+/)[0] : ''} "${(e.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 40)}"`;
  if (page) return 'the page is wider than the window';
  if (vw > 600) return false;
  const root = document.querySelector('.lsn, .hw, #app, main') || document.body;
  const scrolls = (e) => { for (let a = e; a && a !== document.body; a = a.parentElement) { const o = getComputedStyle(a).overflowX; if (o === 'auto' || o === 'scroll') return true; } return false; };
  for (const pass of [0, 1]) for (const e of root.querySelectorAll('*')) {
    if (e.closest('svg, canvas, [hidden], [aria-hidden="true"], .sr-only, .zq-toast, .katex-mathml')) continue;
    const cs = getComputedStyle(e);
    if (cs.display === 'none' || cs.visibility === 'hidden' || cs.position === 'fixed' || +cs.opacity === 0) continue;
    const r = e.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) continue;
    const own = [...e.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim());
    if (pass === 0 && (own || e.classList.contains('katex')) && (r.right > vw + 1 || r.left < -1) && !scrolls(e)) {
      /* name the span that runs past, not only the paragraph (or column) it stretches (pass 9b): the widest outermost KaTeX span on the page that ends past the window, with its source */
      const ks = [...root.querySelectorAll('.katex')].filter((x) => !x.parentElement.closest('.katex') && !scrolls(x) && !x.closest('svg, canvas, [hidden], [aria-hidden="true"], .sr-only') && x.getBoundingClientRect().right > vw + 1 && x.getBoundingClientRect().width > 2);
      const k = ks.sort((x, y) => y.getBoundingClientRect().width - x.getBoundingClientRect().width)[0];
      if (k) { const tex = (k.querySelector('annotation') || {}).textContent || k.textContent || '', kr = k.getBoundingClientRect(); return `text runs past the window: the maths span $${tex.replace(/\s+/g, ' ').trim().slice(0, 60)}$ (${Math.round(kr.width)} px wide) ends at ${Math.round(kr.right)} px${k === e ? '' : `, so ${describe(e)} is stretched to ${Math.round(r.right)} px`}: split the span`; }
      const wides = []; for (let a = e.parentElement; a && a !== document.body && wides.length < 6; a = a.parentElement) if (a.getBoundingClientRect().right > vw + 1) wides.push(a.tagName.toLowerCase() + (typeof a.className === 'string' && a.className.trim() ? '.' + a.className.trim().split(/\s+/)[0] : ''));
      return `text runs past the window: ${describe(e)} ends at ${Math.round(r.right)} px${wides.length ? ` (inside ${wides.join(' < ')})` : ''}`;
    }
    if (pass === 1 && (cs.overflowX === 'hidden' || cs.overflowX === 'clip') && e.scrollWidth > e.clientWidth + 1 && (e.textContent || '').trim() && !scrolls(e.parentElement || e) && e.clientWidth > 0) return `text clipped by its box: ${describe(e)} is ${e.scrollWidth} px in ${e.clientWidth} px`;
  }
  return false;
};
let curVp = DESKTOP;
const onlySets = !opt.all && (opt.sets || opt.exams);
if (opt.all) { opt.sets = true; opt.exams = true; }
if (onlySets && !opt.lessons.length) opt.lessonsOn = false;
if (opt.bankIds.length && !opt.lessons.length && !onlySets) opt.lessonsOn = false;
if ((opt.problemsAll || opt.problemsIds.length) && !opt.lessons.length && !onlySets) opt.lessonsOn = false;   // ENGINE-BACKLOG 845 to 851
if ((opt.fluencyAll || opt.fluencyIds.length) && !opt.lessons.length && !onlySets) opt.lessonsOn = false;   // ENGINE-BACKLOG 816
const drillRun = opt.drillIds.length || opt.drillsAll || opt.sessionRun; // item 472
if (drillRun && !opt.lessons.length && !onlySets) opt.lessonsOn = false;
if (opt.routes == null) opt.routes = opt.lessons.length === 0 && !onlySets && !opt.bankIds.length && !drillRun && !opt.fluencyIds.length && !opt.fluencyAll && !opt.problemsIds.length && !opt.problemsAll;
if (opt.localCdn && !fs.existsSync(opt.localCdn)) die(`--local-cdn: ${opt.localCdn} does not exist`);
if (opt.shots) fs.mkdirSync(opt.shots, { recursive: true });
function die(msg) { console.error('playthrough: ' + msg); process.exit(2); }

/* ---------- Playwright: the local package, else the global one ---------- */
const loadPlaywright = async () => {
  try { return await import('playwright'); } catch { /* not resolvable from here */ }
  const roots = [];
  try { roots.push(execSync('npm root -g', { encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'] }).trim()); } catch { /* no npm */ }
  (process.env.NODE_PATH || '').split(path.delimiter).filter(Boolean).forEach(p => roots.push(p));
  for (const r of roots) {
    const f = path.join(r, 'playwright', 'index.mjs');
    if (fs.existsSync(f)) return import(pathToFileURL(f).href);
  }
  die('Playwright is not installed (npm i -g playwright)');
};

/* ---------- What to play ---------- */
const readJSON = (f) => JSON.parse(fs.readFileSync(f, 'utf8'));
/* the bank files that are dealt (samples left out) and every drill file, as bankPlay and the drill phase list them; --changed needs them before the browser starts */
const bankNamesAll = () => { const dir = path.join(CONTENT, 'bank'); return fs.existsSync(dir) ? fs.readdirSync(dir).filter(f => /^[a-z0-9-]+\.json$/.test(f)).map(f => f.replace(/\.json$/, '')).sort().filter(n => { try { return readJSON(path.join(dir, n + '.json')).sample !== true; } catch { return true; } }) : []; };
const drillNamesAll = () => fs.readdirSync(path.join(CONTENT, 'drills')).filter(f => f.endsWith('.json') && f !== 'index.json').map(f => f.replace(/\.json$/, '')).sort();
/* item 515: numeric widgets with unit "%" anywhere in a lesson file, with the forms a learner would type for the authored key */
const pctWidgets = (root) => {
  const out = [], seen = (v, at) => {
    if (Array.isArray(v)) return v.forEach((x, i) => seen(x, `${at}[${i}]`));
    if (!v || typeof v !== 'object') return;
    if (v.kind === 'numeric' && v.unit === '%' && typeof v.answer === 'number') {
      const k = Math.round(v.answer * 1e10) / 1e8, typed = [String(k), k + '%'];
      /* items 516, 517: the accept figure that represents the key is typed, not simply the leading one: the figure after the last "=" or "\\approx", else any figure whose hundredth is within tolerance of the key (resolved in the page), else the leading figure, which then fails; skipped unless the leading figure is followed by % */
      const txt = String(typeof v.accept === 'string' ? v.accept : '').replace(/\\%/g, '%'), head = txt.split(':')[0];
      const lead = head.match(/([-−–]?\d[\d,]*(?:\.\d+)?)(\s*%)?/), num = /[-−–]?\d[\d,]*(?:\.\d+)?/g, clean = (n) => n.replace(/,/g, '').replace(/[−–]/g, '-');
      let figs = null;
      if (lead && lead[2]) {
        const tail = txt.split(/=|\\approx/).slice(1).pop(), tailFig = tail ? (tail.match(num) || [])[0] : undefined;
        figs = { lead: clean(lead[1]), tail: tailFig === undefined ? null : clean(tailFig), all: (txt.match(num) || []).map(clean) };
      }
      out.push({ at, answer: v.answer, tol: v.tol, typed, figs });
    }
    Object.entries(v).forEach(([k, x]) => seen(x, `${at}.${k}`));
  };
  seen(root, '');
  return out;
};
const writtenLessons = () => {
  const out = [];
  const cur = readJSON(path.join(CONTENT, 'curriculum.json'));
  const order = cur.stages.flatMap(s => s.topics.flatMap(t => t.courses || []));
  for (const c of order) {
    const cf = path.join(CONTENT, 'courses', c, 'course.json');
    if (!fs.existsSync(cf)) continue;
    const doc = readJSON(cf);
    (doc.levels || []).forEach(lv => (lv.lessons || []).forEach(l => {
      if (fs.existsSync(path.join(CONTENT, 'courses', c, l + '.json'))) out.push(`${c}/${l}`);
    }));
  }
  /* Written level reviews and homework, in course order: { route, id, kind } */
  const sets = [];
  for (const c of order) {
    const cf = path.join(CONTENT, 'courses', c, 'course.json');
    if (!fs.existsSync(cf)) continue;
    (readJSON(cf).levels || []).forEach(lv => {
      if (lv.review && fs.existsSync(path.join(CONTENT, 'courses', c, lv.review + '.json'))) sets.push({ id: `${c}/${lv.review}`, kind: 'review', route: `review/${c}/${lv.review}` });
      if (lv.homework && fs.existsSync(path.join(CONTENT, 'courses', c, lv.homework + '.json'))) sets.push({ id: `${c}/${lv.homework}`, kind: 'homework', route: `homework/${c}/${lv.homework}` });
    });
  }
  /* Engine samples (ENGINE-BACKLOG 467): a review or homework with "sample": true sits in a course folder off the map; it is played too */
  for (const c of order) {
    const dir = path.join(CONTENT, 'courses', c);
    if (!fs.existsSync(dir)) continue;
    fs.readdirSync(dir).filter(f => /^(review|homework)-.*\.json$/.test(f)).sort().forEach(f => {
      const id = f.replace(/\.json$/, '');
      if (sets.some(x => x.id === `${c}/${id}`)) return;
      let d = null; try { d = readJSON(path.join(dir, f)); } catch { /* the validator reports it */ }
      if (d && d.sample === true) sets.push({ id: `${c}/${id}`, kind: /^review-/.test(id) ? 'review' : 'homework', route: `${/^review-/.test(id) ? 'review' : 'homework'}/${c}/${id}`, sample: true });
    });
  }
  const exams = fs.existsSync(path.join(CONTENT, 'exams')) ? fs.readdirSync(path.join(CONTENT, 'exams')).filter(f => /^(topic|stage|mock)-.*\.json$/.test(f)).map(f => f.replace(/\.json$/, '')).sort() : [];
  /* ENGINE-BACKLOG 816: generated fluency sets, content first (course order), then the fixtures under tools/fixtures/fluency (never content) */
  const fluency = [];
  for (const c of order) {
    const dir = path.join(CONTENT, 'courses', c);
    if (fs.existsSync(dir)) fs.readdirSync(dir).filter(f => /^fluency-.+\.json$/.test(f)).sort().forEach(f => fluency.push(`${c}/${f.replace(/\.json$/, '')}`));
  }
  const fxDir = path.join(APP, 'tools', 'fixtures', 'fluency');
  if (fs.existsSync(fxDir)) fs.readdirSync(fxDir).filter(f => f.endsWith('.json')).sort().forEach(f => fluency.push(`fixture/${f.replace(/\.json$/, '')}`));
  /* ENGINE-BACKLOG 845 to 851: level problem sets (problems-<n>.json beside the review; samples left out), then the fixtures under tools/fixtures/problems (never content) */
  const problems = [];
  for (const c of order) {
    const dir = path.join(CONTENT, 'courses', c);
    if (fs.existsSync(dir)) fs.readdirSync(dir).filter(f => /^problems-\d+\.json$/.test(f)).sort((a, b) => parseInt(a.slice(9), 10) - parseInt(b.slice(9), 10)).forEach(f => { let d = null; try { d = readJSON(path.join(dir, f)); } catch { /* the validator reports it */ } if (!(d && d.sample === true)) problems.push(`${c}/${f.replace(/\.json$/, '')}`); });
  }
  const pxDir = path.join(APP, 'tools', 'fixtures', 'problems');
  if (fs.existsSync(pxDir)) fs.readdirSync(pxDir).filter(f => f.endsWith('.json')).sort().forEach(f => problems.push(`fixture/${f.replace(/\.json$/, '')}`));
  return { lessons: out, courses: order.filter(c => fs.existsSync(path.join(CONTENT, 'courses', c, 'course.json'))), sets, exams, fluency, problems };
};

/* ---------- Static server on a free port ---------- */
const freePort = () => new Promise((res, rej) => { const s = net.createServer(); s.unref(); s.on('error', rej); s.listen(0, '127.0.0.1', () => { const p = s.address().port; s.close(() => res(p)); }); });
/* ENGINE-BACKLOG 575: the free port is probed and released before python binds it, so parallel shards can pick the same one. A server that dies
   (EADDRINUSE) is retried on a new port, and a "ready" answer only counts while our own process is still alive (it may have come from a sibling's server). */
const startServer = async () => {
  let err = '';
  for (let attempt = 0; attempt < 6; attempt++) {
    const port = await freePort();
    const proc = spawn('python3', ['-m', 'http.server', String(port), '--bind', '127.0.0.1', '--directory', APP], { stdio: ['ignore', 'ignore', 'pipe'] });
    err = ''; proc.stderr.on('data', d => { err += d; if (err.length > 4000) err = err.slice(-4000); });
    const base = `http://127.0.0.1:${port}`;
    let up = false;
    for (let i = 0; i < 100 && proc.exitCode == null; i++) {
      try { const r = await fetch(base + '/index.html'); if (r.ok) { await new Promise(r => setTimeout(r, 250)); up = proc.exitCode == null; break; } } catch { /* not up yet */ }
      await new Promise(r => setTimeout(r, 100));
    }
    if (up) return { proc, base };
    if (proc.exitCode == null) { proc.kill(); die('the static server did not start'); }
    await new Promise(r => setTimeout(r, 100 + Math.floor(Math.random() * 400)));   // stopped, usually EADDRINUSE: pick another port
  }
  die('the static server stopped on every port tried: ' + err);
};

/* ---------- Local CDN ---------- */
const MIME = { '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.wasm': 'application/wasm', '.zip': 'application/zip',
  '.woff2': 'font/woff2', '.woff': 'font/woff', '.ttf': 'font/ttf', '.map': 'application/json', '.whl': 'application/zip', '.tar': 'application/x-tar' };
const cdnFile = (u) => {
  let m;
  if ((m = u.pathname.match(/^\/pyodide\/v([\d.]+)\/full\/(.*)$/))) return path.join(opt.localCdn, `pyodide-${m[1]}`, 'package', m[2]);
  if ((m = u.pathname.match(/^\/npm\/(@[^/]+\/[^@/]+|[^@/]+)@([^/]+)\/(.*)$/))) return path.join(opt.localCdn, `${m[1].replace(/^@/, '').replace('/', '-')}-${m[2]}`, 'package', m[3]);
  return null;
};

/* ---------- Run ---------- */
const main = async () => {
  const { lessons: allLessons, courses, sets: allSets, exams: allExams, fluency: allFluency, problems: allProblems } = writtenLessons();
  const lessons0 = opt.lessonsOn ? (opt.lessons.length ? opt.lessons : allLessons) : [];
  for (const l of opt.lessons) if (!allLessons.includes(l)) die(`--lesson ${l}: no such written lesson (the file must exist and be listed in its course.json)`);
  for (const x of opt.setIds) if (!allSets.some(s2 => s2.id === x)) die(`--set ${x}: no such written review or homework (the file must exist and be named in its course.json)`);
  for (const x of opt.examIds) if (!allExams.includes(x)) die(`--exam ${x}: no such exam in content/exams`);
  const sets0 = opt.setIds.length ? allSets.filter(s2 => opt.setIds.includes(s2.id)) : opt.sets ? allSets : [];
  const exams0 = opt.examIds.length ? opt.examIds : opt.exams ? allExams : [];
  for (const x of opt.fluencyIds) if (!allFluency.includes(x)) die(`--fluency ${x}: no such fluency set (content/courses/<course>/fluency-<lesson>.json, or fixture/<id> under tools/fixtures/fluency)`);
  for (const x of opt.problemsIds) if (!allProblems.includes(x)) die(`--problems ${x}: no such problem set (content/courses/<course>/problems-<n>.json, or fixture/<file> under tools/fixtures/problems)`);
  const problems0 = opt.problemsIds.length ? opt.problemsIds : (opt.all || opt.problemsAll) ? allProblems : [];
  /* engine pass 9 item f (ENGINE-BACKLOG 1161, 1164, 1166): a set the manifest does not list opens as "state empty" and fails with a misleading line. After `git checkout content/manifest.json`
     (the commit rule) the manifest lacks a new set until the validator rewrites it: say so, before any browser starts */
  {
    let man = null; try { man = JSON.parse(fs.readFileSync(path.join(CONTENT, 'manifest.json'), 'utf8')); } catch { /* no manifest: the app cannot load either */ }
    const files = new Set((man && man.files) || []);
    const missing = [...problems0.filter(x => !x.startsWith('fixture/') && !(man && man.problems && man.problems[x])).map(x => `--problems ${x}`), ...sets0.filter(st => !st.sample && !files.has(`courses/${st.id}.json`)).map(st => `--set ${st.id}`)];
    if (missing.length) die(`${missing.join(', ')}: not listed in content/manifest.json (the file the app loads its sets from), so the page would open empty. Run the validator first (from app/: node tools/validate.mjs), which rewrites the manifest, then play again`);
  }
  /* ENGINE-BACKLOG 550, 973: the full ordered item list is lessons, then sets, then exams. --shard i/n keeps the items whose shard is i: a hash of the kind and id mod n, not the position, so adding a lesson or a problem set moves no other item to another shard (a shard's green cache holds only its own items; by position, 12 new sets moved most of a 54-item shard in CI run 10) */
  const shardOf = (k, id, n) => parseInt(crypto.createHash("sha1").update(k + "|" + id).digest("hex").slice(0, 8), 16) % n;
  const fluency0 = opt.fluencyIds.length ? opt.fluencyIds : (opt.all || opt.fluencyAll) ? allFluency : [];
  const full = [...lessons0.map(id => ({ k: 'lesson', id })), ...sets0.map(st => ({ k: 'set', id: st.id })), ...fluency0.map(id => ({ k: 'fluency', id })), ...problems0.map(id => ({ k: 'problems', id })), ...exams0.map(id => ({ k: 'exam', id }))];
  const mine0 = opt.shard ? full.filter(x => shardOf(x.k, x.id, opt.shard.n) === opt.shard.i - 1) : full;
  /* engine pass AC: the green-hash cache (tools/green-cache.mjs). Sharding is applied first, then --changed filters this shard's items, so shards partition the
     same way on every machine whatever each cache holds. Every item's hash is taken here, before anything is played, so an edit made during the run is never recorded as green. */
  const modesAll = ['desktop', ...new Set(EXTRA.map(v => v.mode))];
  const modesOf = (kind) => kind === 'drill-planted' ? ['desktop'] : (kind === 'drill' || kind === 'session') ? (ANY_EXTRA ? [...new Set(EXTRA.map(v => v.mode))] : ['desktop']) : modesAll;
  const cacheFile = opt.cache || path.join(HERE, '.green-cache.json');
  const hasher = (opt.changed || !opt.noCache) ? createHasher({ appDir: APP, selfFile: fileURLToPath(import.meta.url) }) : null;
  const snap = new Map();
  const hashOf = (kind, id) => { const k = kind + '|' + id; if (!snap.has(k)) { let h = null; try { h = hasher.itemHash(kind, id); } catch { h = null; } snap.set(k, h); } return snap.get(k); };
  const lookup = opt.changed ? makeLookup(readCache(cacheFile)) : null;
  const stale = (kind, id) => { if (!lookup) return true; const h = hashOf(kind, id); return h == null || !lookup(kind, id, modesOf(kind), h); };
  const bank0 = opt.bankIds.length ? (opt.bankIds.includes('all') ? bankNamesAll() : opt.bankIds) : [];
  const drillKind = opt.planted ? 'drill-planted' : 'drill';
  const drill0 = drillRun ? (opt.drillsAll ? drillNamesAll() : opt.drillIds) : [];
  const session0 = !!(drillRun && !opt.planted && (opt.sessionRun || opt.drillsAll));
  const routes0 = !!(opt.routes && (!opt.shard || opt.shard.i === 1));
  const mine = opt.changed ? mine0.filter(m => stale(m.k, m.id)) : mine0;
  const bankSel = opt.changed ? bank0.filter(id => stale('bank', id)) : bank0;
  const drillSel = opt.changed ? drill0.filter(id => stale(drillKind, id)) : drill0;
  const runSession = session0 && (!opt.changed || stale('session', 'sample-session'));
  const runRoutes = routes0 && (!opt.changed || stale('routes', 'routes'));
  const lessons = lessons0.filter(id => mine.some(m => m.k === 'lesson' && m.id === id));
  const sets = sets0.filter(st => mine.some(m => m.k === 'set' && m.id === st.id));
  const exams = exams0.filter(id => mine.some(m => m.k === 'exam' && m.id === id));
  const fluencySets = fluency0.filter(id => mine.some(m => m.k === 'fluency' && m.id === id));
  const problemSets = problems0.filter(id => mine.some(m => m.k === 'problems' && m.id === id));
  if (opt.changed) {
    const nAll = mine0.length + bank0.length + drill0.length + (session0 ? 1 : 0) + (routes0 ? 1 : 0), nCh = mine.length + bankSel.length + drillSel.length + (runSession ? 1 : 0) + (runRoutes ? 1 : 0);
    const line = `changed: ${nCh} of ${nAll} items (cache ${cacheFile})`;
    if (opt.list) {
      console.error(line);
      mine.forEach(m => console.log(`${m.k}/${m.id}`));
      bankSel.forEach(id => console.log(`bank/${id}`)); drillSel.forEach(id => console.log(`${drillKind}/${id}`));
      if (runSession) console.log('session/sample-session'); if (runRoutes) console.log('routes');
      return;
    }
    console.log(line);
    if (!nCh) { console.log('Nothing changed since the last green run.'); return; }
  } else if (opt.list) { mine.forEach(m => console.log(`${m.k}/${m.id}`)); return; }
  if (opt.shard) console.log(`shard ${opt.shard.i}/${opt.shard.n}: ${mine0.length} of ${full.length} items${opt.routes ? (opt.shard.i === 1 ? ', plus the routes and their checks' : ', routes run in shard 1 only') : ''}`);
  const chromium = (await loadPlaywright()).chromium;
  /* greens are collected as the items finish and written in batches (and at the end), after a sweep that drops any item named in a failure or a console error */
  const pending = [];
  let greenOff = false;   // set when Python or the C++ compiler could not load: nothing more is recorded in this run
  const noteGreen = (kind, id) => { if (opt.noCache || greenOff) return; const h = hashOf(kind, id); if (h) pending.push({ kind, id, h }); };
  const { proc, base } = await startServer();
  let browser = null, ctx = null, page = null, relaunches = 0, browserGone = false;
  const failures = [], consoleErrors = [];
  let where = 'start';
  const cleanup = async () => { try { if (browser) await browser.close(); } catch { /* closed */ } proc.kill(); };
  process.on('SIGINT', async () => { await cleanup(); process.exit(130); });
  const hostOf = (u) => { try { return new URL(u).hostname; } catch { return ''; } };
  /* ENGINE-BACKLOG 550: launch Chromium and give it a fresh context and page with the same options and listeners; used at the start and again on a relaunch */
  const openBrowser = async () => {
    if (browser) { try { await browser.close(); } catch { /* already closed */ } }
    browserGone = false; curVp = DESKTOP;
    browser = await chromium.launch({ headless: !opt.headed, ...(fs.existsSync(CHROMIUM) ? { executablePath: CHROMIUM } : {}) });
    browser.on('disconnected', () => { browserGone = true; });
    ctx = await browser.newContext({ viewport: { width: 1280, height: 860 }, acceptDownloads: true });
    if (opt.localCdn) {
      await ctx.route(/^https:\/\/cdn\.jsdelivr\.net\//, async (route) => {
        const f = cdnFile(new URL(route.request().url()));
        if (process.env.ZQ_CDN_DELAY_MS) await new Promise(r => setTimeout(r, +process.env.ZQ_CDN_DELAY_MS || 0));   // reproduces a slow real CDN: every local-CDN file waits this long
        if (f && fs.existsSync(f) && fs.statSync(f).isFile()) return route.fulfill({ status: 200, body: fs.readFileSync(f), headers: { 'content-type': MIME[path.extname(f)] || 'application/octet-stream', 'access-control-allow-origin': '*' } });
        return route.fulfill({ status: 404, body: '' });
      });
      /* Google Fonts: the real stylesheet and files when <local-cdn>/fonts/fonts.css exists (tools/fetch-local-cdn.sh fetches them), so widths match CI; else empty CSS */
      const fontsDir = path.join(opt.localCdn, 'fonts'), realFonts = fs.existsSync(path.join(fontsDir, 'fonts.css'));
      await ctx.route(/^https:\/\/fonts\.(googleapis|gstatic)\.com\//, r => {
        if (realFonts) {
          const u = new URL(r.request().url());
          const f = u.hostname === 'fonts.googleapis.com' ? path.join(fontsDir, 'fonts.css') : path.join(fontsDir, 'gstatic', path.normalize(u.pathname).replace(/^([/\\]|\.\.)+/, ''));
          if (f.startsWith(fontsDir) && fs.existsSync(f) && fs.statSync(f).isFile()) return r.fulfill({ status: 200, body: fs.readFileSync(f), headers: { 'content-type': f.endsWith('.css') ? 'text/css' : 'font/woff2', 'access-control-allow-origin': '*' } });
        }
        return r.fulfill({ status: 200, body: '', headers: { 'content-type': 'text/css' } });
      });
    }
    page = await ctx.newPage();
    page.on('console', (m) => {
      if (m.type() !== 'error') return;
      const loc = m.location() && m.location().url;
      if (/^Failed to load resource/.test(m.text()) && IGNORE_HOSTS.test(hostOf(loc))) return;
      consoleErrors.push({ where, text: m.text() + (loc ? `  (${loc})` : '') });
    });
    page.on('pageerror', (e) => consoleErrors.push({ where, text: 'Uncaught ' + (e.stack || e.message) }));
    page.on('requestfailed', (r) => { if (r.method() === 'HEAD' && r.url().startsWith(base + '/vendor/')) return; /* the workers probe vendor/ with HEAD (cpp-worker.js, drill-worker.js); Chromium reports a finished HEAD as aborted */ if (!IGNORE_HOSTS.test(hostOf(r.url()))) consoleErrors.push({ where, text: `request failed: ${r.url()} (${r.failure() && r.failure().errorText})` }); });
    page.on('response', (r) => { if (r.status() >= 400 && r.url().startsWith(base)) consoleErrors.push({ where, text: `HTTP ${r.status()} ${r.url().slice(base.length)}` }); });
  };
  /* engine pass AC: write the greens. A sweep first drops any item whose id appears as a whole token in a failure line or a console error's place; a batch is
     held back until a few more items have finished (a late console error is attributed to the item that was open when it arrived). */
  const tokenIn = (id, texts) => { const re = new RegExp('(?<![\\w-])' + id.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '(?![\\w-])'); return texts.some(t => re.test(t)); };
  const flushGreens = (final) => {
    if (opt.noCache || !pending.length || (!final && pending.length < 12)) return;
    const texts = [...failures, ...consoleErrors.map(e => e.where + ' ' + e.text)];
    const take = final ? pending.splice(0) : pending.splice(0, pending.length - 2);
    const out = {};
    for (const g of take) if (!tokenIn(g.id, texts)) out[keyOf(g.kind, g.id, modesOf(g.kind))] = g.h;
    try { writeGreen(cacheFile, out); } catch (e) { console.log(`note  the green cache ${cacheFile} could not be written: ${e.message}`); }
  };
  try {
    await openBrowser();
    const setVp = async (v, settle = 300) => { curVp = v; await page.setViewportSize({ width: v.w, height: v.h }); await page.waitForTimeout(settle); };

    /* items 199, 205, 504: --mobile, --narrow and --tablet add a copy of every screenshot per extra viewport (name-440, -390, -1032, -1376; the viewport resizes, then returns) */
    /* inbox (backtest 1): a failing code screen names its first failing test (or the error) in the failure line */
    const codeWhy = async () => { try { return await page.evaluate(() => { const n = document.querySelector('.wd-res > .wd-res-err, .wd-res-row.bad'); return n ? ' (' + n.textContent.replace(/\s+/g, ' ').trim().slice(0, 240) + ')' : ''; }); } catch { return ''; } };
    /* item 701: `card` is a selector; the shot is then the whole element (model and rubric included), not the window */
    const shot = async (name, card) => {
      if (!opt.shots) return;
      /* item 703: an element taller than the window is not painted below the first viewport (the app scrolls in an inner container), so the viewport grows to fit the card (at most 8000 px) for the shot, then returns */
      const fullH = () => page.evaluate((sel) => {
        const el = document.querySelector(sel); if (!el) return 0;
        let need = Math.ceil(el.scrollHeight), extra = 0;
        for (let n = el.parentElement; n; n = n.parentElement) { if (n.scrollHeight > n.clientHeight + 1 && /(auto|scroll)/.test(getComputedStyle(n).overflowY)) extra = Math.max(extra, n.scrollHeight - n.clientHeight); }
        return Math.max(need, window.innerHeight + extra) + 40;
      }, card.split(',')[0]);
      const snap = async (f) => {
        if (!card) return page.screenshot({ path: f });
        const vp = page.viewportSize(); let grown = false;
        try {
          for (let k = 0; k < 2; k++) { const h = Math.min(8000, await fullH()); if (h > page.viewportSize().height) { await page.setViewportSize({ width: vp.width, height: h }); grown = true; await page.waitForTimeout(250); } }
          return await page.locator(card).first().screenshot({ path: f });
        } finally { if (grown) { await page.setViewportSize(vp); await page.waitForTimeout(150); } }
      };
      const file = (sfx) => path.join(opt.shots, name.replace(/[^\w.-]+/g, '_') + sfx + '.png');
      /* item 278: past the enter patch (350 ms), then until canvas tweens and CSS animations have settled and an exam result page has finished its staged reveal (the `.final` class; item 509; at most 4 s) */
      await page.waitForTimeout(420);
      try { await page.waitForFunction(() => (!window.ZQ || !ZQ.canvas || !ZQ.canvas.busy || ZQ.canvas.busy() === 0) && !document.querySelector('.exm-res:not(.final)') && !document.getAnimations().some((a) => a.playState === 'running' && a.effect && a.effect.getComputedTiming().iterations !== Infinity), null, { timeout: 4000, polling: 50 }); } catch { /* still moving: shoot anyway */ }
      await snap(file(''));
      if (ANY_EXTRA) { for (const v of EXTRA) { await setVp(v, 350); await snap(file('-' + v.w)); if (await page.evaluate(() => document.documentElement.scrollWidth > window.innerWidth + 1)) console.log(`note  ${name} at ${v.w} x ${v.h}: the page is wider than the window`); } await setVp(DESKTOP, 150); }
    };
    /* item 701: every `.katex-display` in a marked item's card must fit its column (scrollWidth <= clientWidth + 1) */
    const wideDisplays = () => page.evaluate(() => {
      const card = document.querySelector('.hw-item:not([hidden])'), out = [];
      if (!card) return out;
      card.querySelectorAll('.katex-display').forEach((d) => {
        const k = d.querySelector('.katex'), box = d.parentElement ? d.parentElement.getBoundingClientRect().width : d.clientWidth;
        if (d.scrollWidth > d.clientWidth + 1 || (k && k.getBoundingClientRect().width > box + 1)) {
          const a = d.querySelector('annotation[encoding="application/x-tex"]');
          out.push({ w: window.innerWidth, tex: (a ? a.textContent : d.textContent).replace(/\s+/g, ' ').trim().slice(0, 40) });
        }
      });
      return out;
    });
    const checkDisplays = async (file, id, fails) => {
      const seen = new Set(), run = async () => { for (const x of await wideDisplays()) { const k = x.w + x.tex; if (!seen.has(k)) { seen.add(k); fails.push(`${file}#${id}: display wider than its column at ${x.w}px: ${x.tex}`); } }  if (ANY_EXTRA) { const why = await page.evaluate(WIDE_PROBE); if (why && !seen.has(why)) { seen.add(why); fails.push(`${file}#${id}: at ${curVp.w} px ${why}`); } } };
      await run();
      for (const v of (ANY_EXTRA ? EXTRA : [])) { await setVp(v, 350); await run(); }
      if (ANY_EXTRA) await setVp(DESKTOP, 150);
    };
    const whyShot = async (name) => { if (!opt.why || !opt.shots) return; if (await page.evaluate(() => !!(ZQ.test.why && ZQ.test.why()))) { await page.waitForTimeout(450); await shot(name); await page.evaluate(() => ZQ.test.closeWhy()); await page.waitForTimeout(250); } };
    const go = async (hash) => {
      await page.evaluate((h) => { location.hash = h; }, hash);
      await page.waitForFunction((h) => location.hash === '#' + h || location.hash.startsWith('#' + h.split('/')[0]), hash, { timeout: opt.timeout });
      await page.waitForTimeout(400);
    };

    /* Fresh profile, then setup through the form (again after a relaunch) */
    const freshSetup = async () => {
    where = 'setup';
    // A new browser context starts with empty storage; clear it anyway, then reload once everything has settled
    await page.goto(base + '/#setup');
    await page.waitForFunction(() => window.ZQ && ZQ.content && ZQ.content.ready && ZQ.state, null, { timeout: opt.timeout });
    await page.evaluate(() => ZQ.content.ready.then(() => { localStorage.clear(); sessionStorage.clear(); ZQ.state.reset(); }));
    await page.reload();
    await page.waitForFunction(() => window.ZQ && ZQ.content && ZQ.content.ready, null, { timeout: opt.timeout });
    await page.evaluate(() => ZQ.content.ready);
    await page.waitForSelector('[data-name]', { timeout: opt.timeout });
    await page.fill('[data-name]', 'Playthrough');
    await page.click('[data-next]');
    await page.click('[data-track="Trader"]');
    await page.click('[data-next]');
    await page.click('[data-h="15"]');
    await page.click('[data-stage="1"]');
    await shot('setup-3');
    await page.click('[data-next]');
    await page.waitForFunction(() => window.ZQ && ZQ.state && ZQ.state.flags.setupDone === true, null, { timeout: opt.timeout });
    };
    await freshSetup();
    console.log(`setup done. ${lessons.length} lesson${lessons.length === 1 ? '' : 's'}${sets.length ? `, ${sets.length} review and homework set${sets.length === 1 ? '' : 's'}` : ''}${exams.length ? `, ${exams.length} exam${exams.length === 1 ? '' : 's'}` : ''} to play.`);

    /* ENGINE-BACKLOG 550: each item runs under `guarded`. When the browser has closed (the item threw "Target page, context or browser has been
       closed", or the disconnected event fired) Chromium is relaunched, setup is redone and the item is played once more; an ordinary failure is never retried.
       ZQ_TEST_CLOSE_AFTER=k (test hook) closes the context after the k-th item to prove the relaunch. */
    const closedRe = /Target page, context or browser has been closed|Browser has been closed|browser has disconnected|Target closed/i;
    let nItems = 0, played = 0;
    const relaunch = async (label, why) => {
      relaunches++;
      console.log(`     ${label}: ${why}; relaunching the browser (relaunch ${relaunches})`);
      await openBrowser();
      await freshSetup();
    };
    const guarded = async (label, fn) => {
      if (browserGone) await relaunch(label, 'the browser had disconnected before the item');
      const f0 = failures.length, e0 = consoleErrors.length;
      let thrown = null;
      try { await fn(); } catch (e) { thrown = e; }
      const closed = browserGone || (thrown && closedRe.test(String(thrown.message || thrown))) || failures.slice(f0).some(f => closedRe.test(f));
      if (closed) {
        failures.length = f0; consoleErrors.length = e0;
        await relaunch(label, 'the browser closed during the item');
        try { await fn(); } catch (e) { failures.push(`${label}: threw ${String(e.message || e).split('\n')[0]}`); }
      } else if (thrown) failures.push(`${label}: threw ${String(thrown.message || thrown).split('\n')[0]}`);
      played++;
      if (failures.length === f0 && consoleErrors.length === e0) { const i = label.indexOf('/'); noteGreen(label.slice(0, i), label.slice(i + 1)); flushGreens(false); }
      if (process.env.ZQ_TEST_CLOSE_AFTER && ++nItems === +process.env.ZQ_TEST_CLOSE_AFTER) { console.log(`     (test hook: closing the context after item ${nItems})`); try { await ctx.close(); } catch { /* closed */ } }
    };

    /* Lessons */
    /* Item 112: a code screen is checked only once Python is ready (or has failed to load, which is a failure) */
    /* item 304: a C++ code widget (.wd-cpp) waits up to 5 minutes for the compiler (about 26 MB to download, then a
       warm-up compile), and its load failure is a failure with the reason the widget gives */
    const waitPython = async () => {
      const has = await page.evaluate(() => ({ any: !!document.querySelector('.wd-py'), cpp: !!document.querySelector('.wd-cpp .wd-py') }));
      if (!has.any) return null;
      const lang = has.cpp ? 'The C++ compiler' : 'Python', wait = has.cpp ? 300000 : 90000;
      try {
        await page.waitForFunction(() => ![...document.querySelectorAll('.wd-py')].some(e => ['idle', 'loading', 'restarting', 'running'].includes(e.dataset.s)), null, { timeout: Math.max(opt.timeout, wait) });
      } catch { greenOff = true; return `${lang} did not become ready within ${wait / 1000} s`; }
      const bad = await page.evaluate(() => { const e = [...document.querySelectorAll('.wd-py')].find(x => x.dataset.s === 'unavailable'); return e ? (e.title || 'unavailable') : null; });
      if (bad) greenOff = true;
      return bad ? `${lang} could not load, so the code tests did not run (pass --local-cdn without CDN access): ${bad}` : null;
    };

    /* ENGINE-BACKLOG 1271: press Run on every trainer on the screen and read how the run ended (the widget shows an error as `.wd-res-err`, a failed load or a crash in `.wd-tr-live`) */
    const trainerSeen = new Set();
    const runTrainers = async () => {
      const budget = Math.max(1, +process.env.ZQ_TRAINER_SECONDS || 8) * 1000;
      const n = await page.evaluate(() => document.querySelectorAll('.wd-trainer').length);
      for (let k = 0; k < n; k++) {
        const t = page.locator('.wd-trainer').nth(k);
        try { await t.locator('.wd-run').click({ timeout: 5000 }); } catch { return 'could not press Run (Python not ready)'; }
        const done = () => t.locator('.wd-run').isEnabled();
        const t0 = Date.now();
        while (!(await done()) && Date.now() - t0 < budget) await page.waitForTimeout(150);
        if (!(await done())) { await t.locator('.wd-stop').click({ timeout: 3000 }).catch(() => {}); const t1 = Date.now(); while (!(await done()) && Date.now() - t1 < 20000) await page.waitForTimeout(150); }
        const r = await t.evaluate((el) => ({ err: (el.querySelector('.wd-res-err') || {}).textContent || '', live: (el.querySelector('.wd-tr-live') || {}).textContent || '', res: (el.querySelector('.wd-res') || {}).textContent || '' }));
        if (r.err.trim()) return 'raised an error: ' + r.err.trim().split('\n').slice(-2).join(' | ').slice(0, 220);
        if (/could not be loaded|could not be downloaded|Python stopped|without finishing/.test(r.live + ' ' + r.res)) return 'did not run: ' + (r.live + ' ' + r.res).trim().slice(0, 200);
      }
      return null;
    };

    /* Prerequisite gating (ENGINE-BACKLOG 490): before a lesson, review, homework or mock is played, every prerequisite of it is marked met
       (ZQ.prereq.unlock), so the locked card never stands in the way of a playthrough */
    /* ENGINE-BACKLOG 593: a paper with `tracks` is left out for a learner off those tracks, so the playthrough sits such an exam with the route flag "all" (every paper, the off-track ones optional) */
    const trackedExam = (ex) => { try { const d = readJSON(path.join(CONTENT, "exams", ex + ".json")); return (d.parts || []).some(p => p && Array.isArray(p.tracks) && p.tracks.length); } catch { return false; } };
    const xr = (ex, seed) => `exam/${ex}${seed != null ? "/" + seed : ""}${trackedExam(ex) ? "/all" : ""}`;
    const unlockRoute = async (route) => {
      const m = /^(?:lesson|review|homework|problems)\/([^/]+)\/([^/]+)/.exec(route);
      if (m) return page.evaluate(([c, i]) => (window.ZQ && ZQ.prereq ? ZQ.prereq.unlock(c, i) : 0), [m[1], m[2]]);
      const e = /^exam\/([^/?]+)/.exec(route);
      if (e) {
        const f = path.join(CONTENT, 'exams', e[1] + '.json'), refs = fs.existsSync(f) ? readJSON(f).requires : null;
        if (Array.isArray(refs) && refs.length) return page.evaluate((r) => ZQ.prereq.unlockRefs(r), refs);
      }
      return 0;
    };
    for (const id of lessons) await guarded(`lesson/${id}`, async () => {
      where = `#lesson/${id}`;
      const fails = [];
      const t0 = Date.now();
      try {
        await unlockRoute(`lesson/${id}`);
        await go(`lesson/${id}`);
        await page.waitForFunction(() => window.ZQ && ZQ.test && ZQ.test.current().kind !== 'loading', null, { timeout: opt.timeout });
        let guard = 0, last = '', same = 0, checks = 0;
        const lessonWide = new Set();
        while (true) {
          const c = await page.evaluate(() => ZQ.test.current());
          if (c.kind === 'done') break;
          const key = `${c.phase}:${c.screenIndex}:${c.state}`;
          same = key === last ? same + 1 : 0; last = key;
          if (same >= 3) { fails.push(`stuck at ${c.phase} ${c.screenIndex} (${c.kind}, state ${c.state})`); break; }
          if (++guard > 200) { fails.push('more than 200 steps without reaching the end'); break; }
          if (opt.shots && same === 0) await shot(`${id}-${c.phase}-${String(c.screenIndex).padStart(2, '0')}-${c.kind}`);
          /* ENGINE-BACKLOG 1271: a trainer widget is never graded, so its supplied loop is run here for a short budget (ZQ_TRAINER_SECONDS, default 8);
             a traceback, a data file that will not load or a package that will not download fails the screen. A loop still reporting at the budget is stopped and passes. */
          if (!trainerSeen.has(`${id}:${c.phase}:${c.screenIndex}`) && await page.evaluate(() => !!document.querySelector('.wd-trainer'))) {
            trainerSeen.add(`${id}:${c.phase}:${c.screenIndex}`);
            const py1 = await waitPython();
            if (py1) { fails.push(`${c.phase} ${c.screenIndex} (${c.kind}): ${py1}`); break; }
            const bad = await runTrainers();
            if (bad) { fails.push(`${c.phase} ${c.screenIndex} (${c.kind}): trainer ${bad}`); }
            const py2 = await waitPython();
            if (py2) { fails.push(`${c.phase} ${c.screenIndex} (${c.kind}): ${py2}`); break; }
          }
          if (c.state === 'idle' || c.state === 'engaged') {
            const py = await waitPython();
            if (py) { fails.push(`${c.phase} ${c.screenIndex} (${c.kind}): ${py}`); break; }
            const nm = `${id}-${c.phase}-${String(c.screenIndex).padStart(2, '0')}-${c.kind}`;
            if (opt.why && opt.shots && c.phase === 'lesson' && await page.evaluate(() => !!(ZQ.test.answerWrong && ZQ.test.answerWrong()))) {
              const rw = await page.evaluate(async () => { const r = await ZQ.test.check(); return r ? { ok: !!r.ok } : null; });
              if (rw && !rw.ok) { await shot(nm + '-wrong'); await whyShot(nm + '-wrong-why'); await page.evaluate(() => ZQ.test.tryAgain()); await page.waitForTimeout(200); }
            }
            /* engine pass AH: the phone-width text probe covers lesson screens too: the screen as the learner meets it (prose, options, widgets), then again with the feedback and explanation open */
            const wideSeen = (where) => ANY_EXTRA ? page.evaluate(WIDE_PROBE).then((why) => { if (why && !lessonWide.has(why)) { lessonWide.add(why); fails.push(`${c.phase} ${c.screenIndex} (${c.kind}) ${where}: at ${curVp.w} px ${why}`); } }) : null;
            await wideSeen('before answering');
            const applied = await page.evaluate(() => ZQ.test.answerCorrect());
            const r = await page.evaluate(async () => { const r = await ZQ.test.check(); return r ? { ok: !!r.ok, key: r.key ?? null, pending: !!r.pending } : null; });
            if (r && r.ok && !r.pending) await whyShot(nm + '-why');
            await wideSeen('with the feedback open');
            if (r && r.pending) { // long-form: the first check opens the self-marking, the second grades it
              await page.evaluate(() => ZQ.test.answerCorrect());
              const r2 = await page.evaluate(async () => { const r = await ZQ.test.check(); return r ? { ok: !!r.ok, key: r.key ?? null } : null; });
              checks++;
              if (r2 && !r2.ok) fails.push(`${c.phase} ${c.screenIndex} (${c.kind}): not correct, key ${JSON.stringify(r2.key)}`);
            } else if (r) {
              checks++;
              if (!r.ok) fails.push(`${c.phase} ${c.screenIndex} (${c.kind}): not correct, key ${JSON.stringify(r.key)}${await codeWhy()}`);
            } else if (c.state === 'idle' && applied === false && c.kind !== 'title' && c.kind !== 'demonstrate' && c.kind !== 'generalise') {
              fails.push(`${c.phase} ${c.screenIndex} (${c.kind}): answerCorrect() could not apply the authored answer`);
            } else if (applied !== false) {
              // the answer applied but there was nothing to check: never reveal and move on silently
              fails.push(`${c.phase} ${c.screenIndex} (${c.kind}): the authored answer applied but check() had nothing to grade (the screen never became ready)`);
            }
            const after = await page.evaluate(() => ZQ.test.current());
            if (after.phase === 'lesson' && ['no', 'idle', 'engaged'].includes(after.state)) await page.evaluate(() => ZQ.test.reveal()); // so Continue can move on
          }
          await page.evaluate(() => ZQ.test.continue());
        }
        /* item 515: a numeric widget with unit "%" is also typed as a learner would, from the authored key (answer x 100, with and without a % sign) and from the leading per cent figure of its accept text (item 516); every form must grade right. Catches a key stored as the per cent. */
        try {
          const pcts = pctWidgets(readJSON(path.join(CONTENT, 'courses', ...id.split('/')) + '.json'));
          if (pcts.length) {
            const bad = await page.evaluate((list) => {
              const G = ZQ.grade, out = [];
              for (const w of list) {
                const ok = (n) => { const x = G.parseNum(n) / 100; return Number.isFinite(x) && G.within(x, +w.answer, w.tol); };
                if (w.figs) { const f = w.figs, n = (f.tail !== null && ok(f.tail)) ? f.tail : (f.all.find(ok) ?? f.lead); w.typed.push(n, n + '%'); }
                for (const t of w.typed) {
                const v0 = G.parseNum(t), v = t.includes('%') ? v0 : v0 / 100;
                if (!(Number.isFinite(v) && G.within(v, +w.answer, w.tol))) out.push(`${w.at}: typing "${t}" is not graded right (key ${w.answer})`);
                }
              }
              return out;
            }, pcts);
            bad.forEach(b => fails.push(`unit % key: ${b}`));
          }
        } catch (e) { fails.push('unit % check threw: ' + String(e.message || e).split('\n')[0]); }
        const fin = await page.evaluate((lid) => { const [c, l] = lid.split('/'); const r = ZQ.state.lesson(c, l); return r ? { done: r.done, quiz: r.bestQuiz } : null; }, id);
        if (!fails.length && (!fin || !fin.done)) fails.push('the completion screen was reached but the lesson is not recorded as done');
        await shot(`${id}-done`);
        console.log(`${fails.length ? 'FAIL' : 'ok  '} ${id}  ${checks} checks, ${((Date.now() - t0) / 1000).toFixed(1)} s${fin && fin.quiz ? `, quiz ${fin.quiz[0]}/${fin.quiz[1]}` : ''}`);
      } catch (e) {
        fails.push('threw: ' + String(e.message || e).split('\n')[0]);
        console.log(`FAIL ${id}  threw`);
      }
      fails.forEach(f => failures.push(`#lesson/${id}: ${f}`));
    });

    /* Reviews, homework and exams through the set-mode hook. Each page installs window.ZQ.test on mount; wait for a hook
       that is past 'loading', then: 'start' and 'submit' -> continue(); 'item' -> answerCorrect(), check() (a pending
       long-form check is answered and checked again), continue(); until 'done'. */
    /* item 445: a set that reports no items, or a hook that never answers (a course file mid-write by another agent, or a
       worker left busy by the lessons before), is reloaded and played once more before it counts as a failure */
    /* ENGINE-BACKLOG 589: the exam marking step, driven through the page as a learner would. Every written item shown has its
       model answer and rubric open; each rubric row is clicked, the running score must reach the rubric's points, then Finish
       marking is pressed. Returns { n, plain }: the written items marked and how many are a plain (not parts) item. */
    const markStage = async (fails) => {
      const wraps = page.locator('.exm-q:not([hidden])');
      const n = await wraps.count();
      let plain = 0;
      if (!n) fails.push('the marking step shows no written item');
      for (let k = 0; k < n; k++) {
        const w = wraps.nth(k), rows = w.locator('.wd-rb');
        if (!(await w.locator('.wd-long-mark:not([hidden])').count())) fails.push(`marking item ${k + 1}: the model answer and rubric are not shown`);
        if (!(await w.locator('.lsn-parts').count())) plain++;
        const m = await rows.count();
        const before = await w.locator('[data-score]').evaluateAll(els => els.reduce((a, e) => a + (+e.textContent || 0), 0));
        if (before !== 0) fails.push(`marking item ${k + 1}: the rubric starts at ${before} points, expected 0 (nothing is ticked for the learner)`);
        for (let j = 0; j < m; j++) await rows.nth(j).click();
        const pts = await rows.evaluateAll(els => els.reduce((a, e) => a + (parseFloat((e.querySelector('.wd-rb-pts') || {}).textContent) || 0), 0));
        const got = await w.locator('[data-score]').evaluateAll(els => els.reduce((a, e) => a + (+e.textContent || 0), 0));
        if (+got !== pts) fails.push(`marking item ${k + 1}: ticking every row gives ${got} points, expected ${pts}`);
      }
      if (!(await page.locator('.exm-skipmark').count())) fails.push('the marking step has no skip button');
      await page.locator('.exm-donemark').click();
      await page.waitForFunction(() => ZQ.test && ZQ.test.current().kind !== 'loading', null, { timeout: opt.timeout });
      return { n, plain };
    };
    const playSet = async (route, label, verify, attempt = 1, tick = null) => {
      where = '#' + route;
      const fails = [];
      const t0 = Date.now();
      let checks = 0, perfStarters = 0, markedReal = 0, markedExam = 0, markedPlain = 0;
      const probed = new Set();
      try {
        await page.evaluate(() => { delete window.ZQ.test; });
        if (!/^testout\//.test(route)) await unlockRoute(route);
        if (await page.evaluate((r) => location.hash === '#' + r, route)) await go('review');   // the same hash would not remount
        await go(route);
        await page.waitForFunction(() => window.ZQ && ZQ.test && ZQ.test.current().kind !== 'loading', null, { timeout: opt.timeout });
        let guard = 0, last = '', same = 0;
        while (true) {
          const c = await page.evaluate(() => ZQ.test.current());
          if (c.kind === 'done') break;
          if (c.kind === 'empty') { fails.push('the set has no items'); break; }
          if (c.kind === 'mark') {   // ENGINE-BACKLOG 589: an exam's written answers, marked through the real panel: tick each rubric row, then Finish marking
            const ms = await markStage(fails);
            markedExam += ms.n; markedPlain += ms.plain; await page.waitForTimeout(150); continue;
          }
          const key = `${c.kind}:${c.screenIndex}:${c.state}:${c.paper ?? ''}:${c.part ?? ''}`;   // an item with parts moves on by part
          same = key === last ? same + 1 : 0; last = key;
          if (same >= 4) { fails.push(`stuck at ${c.kind} ${c.screenIndex} (state ${c.state})`); break; }
          if (++guard > 400) { fails.push('more than 400 steps without reaching the end'); break; }
          if (opt.shots && same === 0) await shot(`${label}-${c.kind}-${String(c.screenIndex).padStart(2, '0')}`);
          if (c.kind === 'item' && c.forward && c.screenIndex <= 1 && !probed.has(`${c.paper}:${c.screenIndex}`)) {
            /* a forward-only paper: no jumping ahead, no going back, and with skip: false no moving on unanswered */
            probed.add(`${c.paper}:${c.screenIndex}`);
            const pr = await page.evaluate(async (c) => {
              const at = () => ZQ.test.current().screenIndex, i0 = at(), out = {};
              window.ZQExam.go(i0 + 2); out.jump = at() - i0;
              if (i0 >= 1) { window.ZQExam.go(i0 - 1); out.back = at() - i0; }
              if (c.noSkip && c.state === 'idle') { await ZQ.test.continue(); out.skip = at() - i0; }
              return out;
            }, c);
            if (pr.jump) fails.push(`paper ${c.paper + 1}: a forward-only paper let the learner jump ahead`);
            if (pr.back) fails.push(`paper ${c.paper + 1}: a forward-only paper let the learner go back`);
            if (pr.skip) fails.push(`paper ${c.paper + 1}: a no-skip paper moved on without an answer`);
          }
          if (c.kind === 'item' && (c.state === 'idle' || c.state === 'engaged')) {
            if (tick) await tick(c, checks);
            const py = await waitPython();
            if (py) { fails.push(`item ${c.screenIndex + 1}: ${py}`); break; }
            if (/^homework\//.test(route)) {
              /* items 530, 534: a performance code item's starter must fail its tests; a longform item is marked through the real
                 Mark my answer button (an empty box is refused unless the item is aloud), not only through the test hook */
              const hi = await page.evaluate(() => { const j = ZQ.test.current().screenIndex, it = (window.ZQHomework ? ZQHomework.items() : [])[j]; const w = it ? (it.kind === 'longform' ? it : it.widget || {}) : {}; return it ? { perf: it.performance || null, kind: w.kind || null, lang: w.language || 'python', starter: w.starter || '', aloud: Number(w.seconds) > 0 } : null; });
              if (hi && hi.perf === 'code' && hi.kind === 'code') {
                await page.evaluate((x) => { const j = ZQ.test.current().screenIndex; ZQHomework.handles()[j].set(x.starter + (x.lang === 'cpp' ? '\n// starter check\n' : '\n# starter check\n')); }, hi);
                const sr = await page.evaluate(async () => { const r = await ZQ.test.check(); return r ? { ok: !!r.ok } : null; });
                if (!sr) fails.push(`item ${c.screenIndex + 1}: the performance task's starter could not be checked`);
                else if (sr.ok) fails.push(`item ${c.screenIndex + 1}: the performance task's starter passes every hidden test`);
                else perfStarters++;
              }
              if (hi && hi.kind === 'longform') {
                const btn = page.locator('.hw-item:not([hidden]) [data-mark]');
                const marked = () => page.evaluate(() => { const j = ZQ.test.current().screenIndex; return !!(ZQHomework.handles()[j].value() || {}).marked; });
                if (!hi.aloud) {
                  await btn.click(); await page.waitForTimeout(80);
                  if (await marked()) fails.push(`item ${c.screenIndex + 1}: Mark my answer opened the model with an empty box on a written item`);
                  await page.locator('.hw-item:not([hidden]) textarea').fill('Working for the playthrough.');
                }
                await btn.click(); await page.waitForTimeout(80);
                if (!(await marked())) fails.push(`item ${c.screenIndex + 1}: Mark my answer did not open the model${hi.aloud ? ' with an empty notes box' : ''}`);
                else {
                  markedReal++;
                  const hid = await page.evaluate(() => { const it = ZQHomework.items()[ZQ.test.current().screenIndex]; return it && it.id; });
                  await checkDisplays(route, hid || c.screenIndex + 1, fails);
                  if (opt.shots) await shot(`${label}-item-${String(c.screenIndex).padStart(2, '0')}-marked`, '.hw-item:not([hidden])');
                }
              }
            }
            const applied = await page.evaluate(() => ZQ.test.answerCorrect());
            let r = await page.evaluate(async () => { const r = await ZQ.test.check(); return r ? { ok: !!r.ok, key: r.key ?? null, pending: !!r.pending } : null; });
            if (r && r.pending) {
              await page.evaluate(() => ZQ.test.answerCorrect());
              r = await page.evaluate(async () => { const r = await ZQ.test.check(); return r ? { ok: !!r.ok, key: r.key ?? null, pending: !!r.pending } : null; });
            }
            checks++;
            if (!r) fails.push(`item ${c.screenIndex + 1}${c.part != null ? ` part ${c.part + 1}` : ''}${c.paper != null ? ` (paper ${c.paper + 1})` : ''}: ${applied === false ? 'answerCorrect() could not apply the authored answer' : 'nothing to check'}`);
            else if (!r.ok) fails.push(`item ${c.screenIndex + 1}${c.part != null ? ` part ${c.part + 1}` : ''}${c.paper != null ? ` (paper ${c.paper + 1})` : ''}: not correct, key ${JSON.stringify(r.key)}${await codeWhy()}`);
            else await whyShot(`${label}-item-${String(c.screenIndex).padStart(2, '0')}-why`); // item 335: set items' Explanation sheets
          }
          await page.evaluate(() => ZQ.test.continue());
          await page.waitForTimeout(120);
        }
        if (markedExam) {   // the written items came out of the marking step with their rubric credit, not a silent 0
          const rows = await page.evaluate(() => [...document.querySelectorAll('.exm-ri .exm-v')].map(e => e.textContent.trim()));
          const rub = rows.map(t => /(\d+(?:\.\d+)?) of (\d+(?:\.\d+)?) rubric points/.exec(t)).filter(Boolean);
          if (rows.some(t => /Marking skipped/.test(t))) fails.push('a written answer shows as skipped after it was marked');
          if (rub.length < markedPlain) fails.push(`${markedPlain} written item(s) were marked but the result shows ${rub.length} rubric score(s): ${rows.join(' | ')}`);
          rub.forEach(m => { if (+m[1] !== +m[2]) fails.push(`a written item with every rubric row ticked scores ${m[1]} of ${m[2]}`); });
        }
        const v = await verify();
        if (v.fail) fails.push(v.fail);
        if (markedExam) v.note = `${v.note || ''}, ${markedExam} written answer${markedExam === 1 ? '' : 's'} marked in the exam's marking step`;
        if (perfStarters || markedReal) v.note = `${v.note || ''}${perfStarters ? `, ${perfStarters} performance starter${perfStarters === 1 ? '' : 's'} fail` : ''}${markedReal ? `, ${markedReal} longform marked by the button` : ''}`;
        await shot(`${label}-done`);
        /* item 335: an exam's result page with every question's explanation opened */
        if (opt.why && opt.shots && /^exam\//.test(route)) { await page.evaluate(() => document.querySelectorAll('.exm-ri-h[aria-expanded="false"]').forEach((b) => b.click())); await page.waitForTimeout(400); await page.screenshot({ path: path.join(opt.shots, `${label}-done-why`.replace(/[^\w.-]+/g, '_') + '.png'), fullPage: true }); }
        console.log(`${fails.length ? 'FAIL' : 'ok  '} ${label}  ${checks} items, ${v.note || ''}, ${((Date.now() - t0) / 1000).toFixed(1)} s`);
      } catch (e) {
        fails.push('threw: ' + String(e.message || e).split('\n')[0]);
        console.log(`FAIL ${label}  threw`);
      }
      if (attempt === 1 && fails.some(f => f === 'the set has no items' || /^threw: .*(Timeout|waitForFunction)/.test(f))) {
        console.log(`     ${label}: retrying once after a reload`);
        try { await page.reload({ waitUntil: 'load' }); await page.waitForTimeout(800); } catch { /* the retry reports it */ }
        return playSet(route, label, verify, 2, tick);
      }
      fails.forEach(f => failures.push(`#${route}: ${f === 'the set has no items' ? f + ' (twice: check that its items exist and validate; a course file may have been mid-write)' : f}`));
    };
    /* A review with timed: { lockAtZero: true } is sat once with the clock moved to zero after one answer: it must end by
       itself, with the unanswered items missed and the review recorded (no real timer is waited for) */
    /* where the page stood when a wait timed out, so a failure line explains itself */
    const stood = async () => { try { return await page.evaluate(() => JSON.stringify({ hash: location.hash, test: window.ZQ && ZQ.test ? ZQ.test.current() : null, zqset: !!window.ZQSet, body: (document.querySelector('main') || document.body).innerText.replace(/\s+/g, ' ').slice(0, 160) })); } catch { return 'page not readable'; } };
    const timedChecks = async (st, timed) => {
      where = '#' + st.route;
      const fails = [];
      const t0 = Date.now();
      try {
        await unlockRoute(st.route);   // the timed checks run before playSet, which would unlock: a shard that holds this review without its lessons met it locked
        await go('review');
        await page.evaluate(() => { delete window.ZQ.test; });
        await go(st.route);
        await page.waitForFunction(() => window.ZQ && ZQ.test && ZQ.test.current().kind === 'start', null, { timeout: opt.timeout });
        await page.evaluate(() => ZQ.test.continue());
        await page.waitForFunction(() => window.ZQSet && ZQ.test.current().kind === 'item', null, { timeout: opt.timeout });
        const py = await waitPython();
        if (py) fails.push(py);
        else {
          await page.evaluate(() => ZQ.test.answerCorrect());
          const r = await page.evaluate(async () => { const r = await ZQ.test.check(); return r ? { ok: !!r.ok } : null; });
          if (!r || !r.ok) fails.push('the first item could not be answered correctly before the clock ran out');
          await page.evaluate(() => ZQSet.setRemaining(0));
          await page.waitForFunction(() => ZQ.test.current().kind === 'done', null, { timeout: 5000 }).catch(() => fails.push('the clock reached zero but the set did not end by itself'));
          const rec = await page.evaluate((k) => ZQ.state.reviews[k] || null, st.id);
          if (!rec) fails.push('the timed-out review was not recorded');
          else if (rec.score !== 1) fails.push(`the timed-out review recorded ${rec.score} right (one item was answered)`);
        }
        console.log(`${fails.length ? 'FAIL' : 'ok  '} ${st.id} (timed ${timed.seconds} s, clock at zero), ${((Date.now() - t0) / 1000).toFixed(1)} s`);
      } catch (e) {
        fails.push('threw: ' + String(e.message || e).split('\n')[0] + ' ' + await stood());
        console.log(`FAIL ${st.id} (timed)  threw`);
      }
      fails.forEach(f => failures.push(`#${st.route}: ${f}`));
    };
    /* ---------- Follow-up parts in sets (ENGINE-BACKLOG 467) ---------- */
    const reopen = async (hash) => {
      await go('review');   // a changed hash is what remounts the screen, so leave it first
      await page.evaluate(() => { delete window.ZQ.test; });
      await go(hash);
      await page.waitForFunction(() => window.ZQ && ZQ.test && ZQ.test.current().kind !== 'loading', null, { timeout: opt.timeout });
    };
    /* A timed review that locks, with an item with parts after the first: part 1 of that item is answered and part 2 opened when the clock
       reaches zero. The item scores its credit (1 of n parts) on the summary, the parts never reached count as missed, and the review is
       recorded with only the items right in full. */
    const timedPartsChecks = async (st) => {
      const doc = readJSON(path.join(CONTENT, 'courses', ...st.id.split('/')) + '.json');
      const k = (doc.items || []).findIndex((it, i) => i > 0 && Array.isArray(it.parts));
      if (k < 0) return;
      where = '#' + st.route;
      const fails = [], t0 = Date.now(), N = doc.items[k].parts.length;
      try {
        await reopen(st.route);
        await page.evaluate(() => ZQ.test.continue());
        await page.waitForFunction(() => window.ZQSet && ZQ.test.current().kind === 'item', null, { timeout: opt.timeout });
        for (let i = 0; i < k; i++) {
          const py = await waitPython(); if (py) { fails.push(py); break; }
          await page.evaluate(() => ZQ.test.answerCorrect());
          const r = await page.evaluate(async () => { const r = await ZQ.test.check(); return r ? { ok: !!r.ok } : null; });
          if (!r || !r.ok) fails.push(`item ${i + 1} could not be answered correctly`);
          await page.evaluate(() => ZQ.test.continue());
        }
        const py = await waitPython(); if (py) fails.push(py);
        await page.evaluate(() => ZQ.test.answerCorrect());
        const p1 = await page.evaluate(async () => { const r = await ZQ.test.check(); return r ? { ok: !!r.ok, partial: !!r.partial } : null; });
        if (!p1 || !p1.ok || !p1.partial) fails.push(`part 1 of item ${k + 1} should check as a right, partial result (${JSON.stringify(p1)})`);
        await page.evaluate(() => ZQ.test.continue());   // opens part 2
        const mid = await page.evaluate(() => ZQ.test.current());
        if (mid.screenIndex !== k || mid.part !== 1) fails.push(`after part 1, the set should show part 2 of item ${k + 1} (screen ${mid.screenIndex}, part ${mid.part})`);
        await page.evaluate(() => ZQSet.setRemaining(0));
        await page.waitForFunction(() => ZQ.test.current().kind === 'done', null, { timeout: 5000 }).catch(() => fails.push('the clock reached zero but the set did not end by itself'));
        const rec = await page.evaluate((id) => ZQ.state.reviews[id] || null, st.id);
        if (!rec) fails.push('the timed-out review was not recorded');
        else if (rec.score !== k) fails.push(`the review recorded ${rec.score} right, expected ${k} (item ${k + 1} is right in 1 of ${N} parts only)`);
        const sum = await page.evaluate(() => ({ credit: (document.querySelector('.hw-credit') || {}).textContent || '', late: [...document.querySelectorAll('.hw-late')].map(n => n.textContent).join(' '), rows: [...document.querySelectorAll('.hw-res-m')].map(n => n.textContent) }));
        const credit = Math.round((k + 1 / N) * 10) / 10;
        if (!new RegExp(`${credit} of ${doc.items.length}`).test(sum.credit)) fails.push(`the summary should count ${credit} of ${doc.items.length} with part credit: "${sum.credit}"`);
        if (sum.rows[k] !== `1 of ${N} parts`) fails.push(`the summary row for item ${k + 1} says "${sum.rows[k]}", expected "1 of ${N} parts"`);
        if (!/Time ran out/.test(sum.late)) fails.push(`the summary does not say that time ran out: "${sum.late}"`);
        console.log(`${fails.length ? 'FAIL' : 'ok  '} ${st.id} (timed parts)  clock at zero in part 2: credit ${credit}, ${((Date.now() - t0) / 1000).toFixed(1)} s`);
      } catch (e) {
        fails.push('threw: ' + String(e.message || e).split('\n')[0] + ' ' + await stood());
        console.log(`FAIL ${st.id} (timed parts)  threw`);
      }
      fails.forEach(f => failures.push(`#${st.route}: ${f}`));
    };
    /* Homework with parts: an item's parts open one by one, the draft keeps how many are open, and an item left with a part unanswered
       is marked by its credit (2 of 3 parts is two thirds of the item's marks) and counts as not right. The record is cleared first,
       because the full play above has already submitted it. */
    const partsHomeworkChecks = async (st) => {
      const doc = readJSON(path.join(CONTENT, 'courses', ...st.id.split('/')) + '.json');
      const k = (doc.items || []).findIndex(it => Array.isArray(it.parts) && it.parts.length >= 3 && !it.parts.some(p => ((p && p.widget) || {}).kind === 'code'));
      if (k < 0) return;
      where = '#' + st.route;
      const fails = [], t0 = Date.now(), item = doc.items[k], N = item.parts.length;
      try {
        await go('review');   // leaving the page first: closing it saves a draft, which the reset below must come after
        await page.evaluate((s) => { const d = JSON.parse(ZQ.state.export()); delete d.homework[s.id]; ZQ.state.import(JSON.stringify(d)); ZQ.store.set('hw.result.' + s.id, null); ZQ.store.set('hw.draft.' + s.id, null); }, st);
        await reopen(st.route);
        await page.evaluate(() => ZQ.test.continue());   // the intro
        /* the parts item may sit anywhere: answer the items before it as an ordinary play does, then its parts */
        for (let g = 0; g < 60 && (await page.evaluate(() => ZQ.test.current())).screenIndex !== k; g++) {   // one pass a part or an item
          const py = await waitPython(); if (py) { fails.push(py); break; }
          await page.evaluate(() => ZQ.test.answerCorrect());
          const r = await page.evaluate(async () => { const r = await ZQ.test.check(); return r ? { pending: !!r.pending } : null; });
          if (r && r.pending) { await page.evaluate(() => ZQ.test.answerCorrect()); await page.evaluate(async () => { await ZQ.test.check(); }); }
          await page.evaluate(() => ZQ.test.continue());
        }
        for (let p = 0; p < N - 1; p++) {
          await page.evaluate(() => ZQ.test.answerCorrect());
          await page.evaluate(() => ZQ.test.continue());   // opens the next part
        }
        const mid = await page.evaluate(() => ZQ.test.current());
        if (mid.part !== N - 1 || mid.screenIndex !== k) fails.push(`the item should show its last part (screen ${mid.screenIndex}, part ${mid.part}, item ${k})`);
        /* the draft keeps the open parts and the answers */
        await reopen(st.route);
        await page.evaluate(() => ZQ.test.continue());
        await page.evaluate((i) => ZQHomework.go(i), k);
        const kept = await page.evaluate((i) => { const v = ZQHomework.handles()[i].value(); return { open: v && v.open, answered: v && v.parts.filter(x => x != null && x !== '' && !(Array.isArray(x) && !x.length)).length }; }, k);
        if (kept.open !== N || kept.answered !== N - 1) fails.push(`the draft kept ${kept.open} open parts and ${kept.answered} answers, expected ${N} and ${N - 1}`);
        let guard = 0, left = false;
        while (++guard < 80) {
          const c = await page.evaluate(() => ZQ.test.current());
          if (c.kind === 'done') break;
          if (c.kind === 'item' && c.screenIndex === k && !left) { left = true; await page.evaluate((v) => ZQHomework.go(v), k + 1 < doc.items.length ? k + 1 : 'review'); continue; }   // leave the last part of the parts item unanswered
          if (c.kind === 'item') {
            const py = await waitPython(); if (py) { fails.push(py); break; }
            await page.evaluate(() => ZQ.test.answerCorrect());
            let r = await page.evaluate(async () => { const r = await ZQ.test.check(); return r ? { pending: !!r.pending } : null; });
            if (r && r.pending) { await page.evaluate(() => ZQ.test.answerCorrect()); await page.evaluate(async () => { await ZQ.test.check(); }); }
          }
          await page.evaluate(() => ZQ.test.continue());
          await page.waitForTimeout(100);
        }
        const out = await page.evaluate((id) => { const R = ZQ.store.get('hw.result.' + id, null), h = ZQ.state.homework[id]; return { R, score: h && h.score, items: h && h.items }; }, st.id);
        const x = out.R && out.R.items && out.R.items[k];
        if (!x) fails.push('no stored result for the item with parts');
        else {
          const want = Math.round(((N - 1) / N) * (item.difficulty || 3) * 100) / 100;
          if (Math.abs(x.credit - (N - 1) / N) > 1e-9 || x.ok || x.got !== want) fails.push(`item ${k + 1}: credit ${x.credit}, ok ${x.ok}, marks ${x.got}; expected ${(N - 1)}/${N}, false, ${want}`);
          if (!Array.isArray(x.parts) || x.parts.filter(q => q.ok).length !== N - 1) fails.push(`item ${k + 1}: the stored parts are ${JSON.stringify(x.parts)}`);
          if (out.score !== out.items - 1) fails.push(`homework scored ${out.score} of ${out.items} right, expected ${out.items - 1} (the item with an unanswered part is not right)`);
        }
        const row = await page.evaluate((i) => { const r = document.querySelectorAll('.hw-res-r')[i]; return ((r && r.querySelector('.hw-rl-t .secondary')) || {}).textContent || ''; }, k);
        if (!new RegExp(`${N - 1} of ${N} parts right`).test(row)) fails.push(`the summary row says "${row}", expected "${N - 1} of ${N} parts right"`);
        console.log(`${fails.length ? 'FAIL' : 'ok  '} ${st.id} (parts checks)  open parts kept in the draft, part credit in the marks, ${((Date.now() - t0) / 1000).toFixed(1)} s`);
      } catch (e) {
        fails.push('threw: ' + String(e.message || e).split('\n')[0]);
        console.log(`FAIL ${st.id} (parts checks)  threw`);
      }
      fails.forEach(f => failures.push(`#${st.route}: ${f}`));
    };
    for (const st of sets) await guarded(`set/${st.id}`, async () => {
      if (st.kind === 'review') { const t = readJSON(path.join(CONTENT, 'courses', ...st.id.split('/')) + '.json').timed; if (t && t.lockAtZero) { await timedChecks(st, t); await timedPartsChecks(st); } }
      await playSet(st.route, st.id, async () => {
        if (st.kind === 'review') {
          const r = await page.evaluate((k) => ZQ.state.reviews[k] || null, st.id);
          if (!r) return { fail: 'the review was not recorded' };
          return { fail: r.score !== r.items || !r.items ? `recorded ${r.score} of ${r.items}` : null, note: `recorded ${r.score} of ${r.items}` };
        }
        const h = await page.evaluate((k) => ZQ.state.homework[k] || null, st.id);
        if (!h || !h.submitted) return { fail: 'the homework was not submitted' };
        const c = await page.evaluate(() => ZQ.test.current());
        const note = `marked ${h.score} of ${h.items} right, ${c.marks} of ${c.of} marks`;
        /* item 531: a homework holding a performance item records the level's task in state.perf */
        const hd = readJSON(path.join(CONTENT, 'courses', ...st.id.split('/')) + '.json'), hn = (/(\d+)$/.exec(st.id) || [])[1];
        const pf = (hd.items || []).filter(it => it && it.performance);
        if (pf.length) {
          const got = await page.evaluate((k) => (ZQ.state.perf.get() || {})[k] || null, `${st.id.split('/')[0]}/L${hn}`);
          if (!got) return { fail: `${note}; the performance task was not recorded in state.perf (${st.id.split('/')[0]}/L${hn})`, note };
          if (got.how !== 'auto' && got.how !== 'self') return { fail: `${note}; state.perf has an odd record ${JSON.stringify(got)}`, note };
        }
        return { fail: h.score !== h.items || !h.items ? note : null, note };
      });
      if (st.kind === 'homework') await partsHomeworkChecks(st);
    });
    /* ENGINE-BACKLOG 816: a generated fluency set. Register a fixture through the test hook (never as content), then:
         1. the course row and the lesson's end card offer the set, and a lesson that is done puts it on Today under practice;
         2. a failing attempt: wrong answers show the matched line and the solution, the result is not a pass, the save records the attempt and the family
            counts, and nothing else in it moves (XP, mastery, skills, redo queue, streak, the met rule);
         3. Go again draws new numbers, and a passing attempt records the best score and the pass date and takes the set off Today;
         4. nothing is wider than the window at any width (desktop, and --mobile and the others when given). */
    const fluencyPlay = async (ref) => {
      const label = `fluency/${ref}`;
      where = '#' + label;
      const fails = [];
      const t0 = Date.now();
      let note = '';
      try {
        let course, id, doc;
        if (ref.startsWith('fixture/')) { doc = readJSON(path.join(APP, 'tools', 'fixtures', 'fluency', ref.slice(8) + '.json')); course = doc.course; id = doc.id; }
        else { [course, id] = ref.split('/'); doc = readJSON(path.join(CONTENT, 'courses', course, id + '.json')); }
        const n = doc.n || 20, pass = typeof doc.pass === 'number' ? doc.pass : 0.9, mark = Math.ceil(pass * n - 1e-9), lesson = doc.lesson;
        await page.evaluate(() => { delete window.ZQ.test; });
        await go('review');
        /* ENGINE-BACKLOG 842: a fixture may share a course and set id with a real set (and so one saved record): every set is played from a clean record */
        await page.evaluate(([c, i]) => { if (ZQ.state.doc.fluency) delete ZQ.state.doc.fluency[`${c}/${i}`]; }, [course, id]);
        if (ref.startsWith('fixture/')) await page.evaluate(([c, d]) => ZQ.content._addFluency([{ course: c, doc: d }]), [course, doc]);
        await unlockRoute(`lesson/${course}/${lesson}`);
        const wideNow = () => page.evaluate(WIDE_PROBE);
        const overflowAt = async (what) => {
          for (const v of [DESKTOP, ...EXTRA]) { if (v !== DESKTOP) await setVp(v, 250); const why = await wideNow(); if (why) fails.push(`${what} at ${v.w} px: ${why}`); }
          if (EXTRA.length) await setVp(DESKTOP, 150);
        };
        /* the lesson done, as a learner's save would have it: the set shows on Today and the course row offers it */
        await page.evaluate(([c, l]) => { if (!(ZQ.state.lesson(c, l) || {}).done) ZQ.state.lessonFinished({ course: c, lesson: l, firstTry: [1, 1], perfect: false, seconds: 60 }); }, [course, lesson]);
        const progress = () => page.evaluate(() => { const d = ZQ.state.doc; return JSON.stringify({ xp: d.xp, mp: d.mp, skills: d.skills, lessons: d.lessons, reviews: d.reviews, homework: d.homework, exams: d.exams, redo: d.redo, prereq: d.prereq, perf: d.perf, count: d.streak.count, days: d.streak.days }); });
        /* The Review screen assigns a level's homework the first time it opens once the level's lessons are all done (assignDue in review.js; the play's go('review') opens it, so leave the route first). That follows from the lessons marked done above, not from the attempt, so let it settle before the baseline */
        await go('today'); await go('review');
        const before = await progress();
        /* course page: the lesson's card carries the Fluency row */
        await go(`course/${course}`);
        const row = await page.evaluate(async (l) => {
          const node = [...document.querySelectorAll('.zc-node')].find(x => x.dataset.id === l);
          if (!node) return { none: true };
          node.click();
          await new Promise(r => setTimeout(r, 350));
          const r = document.querySelector('.zc-pop [data-fluency-row]');
          return { text: r ? r.innerText.replace(/\s+/g, ' ') : null, button: r && r.querySelector('[data-fluency]') ? r.querySelector('[data-fluency]').dataset.fluency : null };
        }, lesson);
        if (row.none) fails.push(`the course page has no node for ${lesson}`);
        else if (!row.text) fails.push('the lesson card on the course page has no Fluency row');
        else if (row.button !== id || !/Fluency: \d+ fresh questions/.test(row.text)) fails.push(`the Fluency row is wrong: ${row.text} (button ${row.button})`);
        await shot(`${label}-course-row`);
        await overflowAt('the course page with the Fluency row');
        /* Today: the set under practice while it is not passed */
        /* ENGINE-BACKLOG 843: Today shows a stated number of rows (the newest lessons first) and a "More Fluency sets" row to the full list at #fluency-list; the set is listed when it is a row or an open item of the full list */
        const todayRow = async () => {
          await go('today');
          const t = await page.evaluate((r) => ({ row: !!document.querySelector(`[data-fluency-rows] [data-go="${r}"]`), more: !!document.querySelector('[data-fluency-rows] [data-fluency-more]') }), `fluency/${course}/${id}`);
          if (t.row) return true;
          if (!t.more) return false;
          await go('fluency-list');
          return page.evaluate((k) => { const b = document.querySelector(`[data-fluency-list] [data-fluency-item="${k}"]`); return !!b && b.dataset.status === 'open'; }, `${course}/${id}`);
        };
        if (!(await todayRow())) fails.push('Today does not list the set under practice although its lesson is done');
        await shot(`${label}-today`);
        await overflowAt('Today with the practice row');
        await page.evaluate(() => { delete window.ZQ.test; });
        /* the sets: a failing attempt first */
        const play = async (route, wrong) => {
          await page.evaluate(() => { delete window.ZQ.test; });
          await go(route);
          await page.waitForFunction(() => window.ZQ && ZQ.test && ZQ.test.current().kind !== 'loading', null, { timeout: opt.timeout });
          let c = await page.evaluate(() => ZQ.test.current());
          if (c.kind !== 'start') { fails.push(`the set opened in state ${c.kind}, not its start card`); return null; }
          await overflowAt('the Fluency start card');
          const intro = await page.evaluate(() => document.querySelector('.hw-intro') ? document.querySelector('.hw-intro').innerText : '');
          if (!new RegExp(`Pass at ${mark} of`).test(intro)) fails.push(`the start card does not say the pass mark (${mark}): ${intro.replace(/\s+/g, ' ').slice(0, 160)}`);
          if (await page.evaluate(() => !!document.querySelector('.hw-ov'))) fails.push('the start card lists every question before the set begins');
          await page.evaluate(() => ZQ.test.continue());
          await page.waitForTimeout(150);
          const prompts = [];
          let guard = 0, sawWrong = 0, wrongChecked = false;
          while (++guard < n * 4) {
            c = await page.evaluate(() => ZQ.test.current());
            if (c.kind === 'done') break;
            if (c.kind !== 'item') { fails.push(`unexpected state ${c.kind} in the set`); break; }
            if (c.state === 'idle' || c.state === 'engaged') {
              /* the question line only: the body also holds the answer widget, whose text changes while the maths editor loads ("Loading the maths editor", then the editor, or the text fallback after 6 s on a slow CDN) */
              prompts.push(await page.evaluate(() => { const b = document.querySelector('.lsn-set-body'); const q = b && b.querySelector('.lsn-q'); return ((q || b || {}).innerText || '').trim(); }));
              const miss = wrong && c.screenIndex < wrong;
              if (c.screenIndex === 0) await shot(`${label}-item-1`);
              const applied = await page.evaluate((m) => (m ? ZQ.test.answerWrong() : ZQ.test.answerCorrect()), !!miss);
              if (!applied) { fails.push(`item ${c.screenIndex + 1}: ${miss ? 'a wrong answer' : 'the authored answer'} could not be typed`); break; }
              const r = await page.evaluate(async () => { const x = await ZQ.test.check(); return x ? { ok: !!x.ok, key: x.key ?? null, pending: !!x.pending } : null; });
              if (!r || r.pending) { fails.push(`item ${c.screenIndex + 1}: nothing was graded`); break; }
              if (miss) {
                sawWrong++;
                if (r.ok) fails.push(`item ${c.screenIndex + 1}: a wrong answer was graded correct`);
                else if (!wrongChecked) {
                  wrongChecked = true;
                  const chip = await page.evaluate(() => { const x = document.querySelector('.lsn-verdict .lsn-chip.is-no'); return x ? { text: x.innerText.replace(/\s+/g, ' ').trim(), maths: x.querySelectorAll('.katex').length } : null; });
                  if (!chip) fails.push('a wrong answer shows no verdict chip');
                  else if (chip.text.length < 25) fails.push(`the wrong-answer chip shows no solution: "${chip.text}"`);
                  else if (!chip.maths) fails.push('the wrong-answer chip shows no worked maths (the solution steps)');
                  await shot(`${label}-wrong`);
                  await overflowAt('a wrong answer with its solution');
                }
              } else if (!r.ok) fails.push(`item ${c.screenIndex + 1}: the authored answer was not correct, key ${JSON.stringify(r.key)}`);
            }
            await page.evaluate(() => ZQ.test.continue());
            await page.waitForTimeout(100);
          }
          c = await page.evaluate(() => ZQ.test.current());
          if (c.kind !== 'done') { fails.push('the set did not reach its result page'); return null; }
          const sum = await page.evaluate(() => ({ verdict: (document.querySelector('.hw-verdict') || {}).textContent || '', right: (document.querySelector('.hw-score-big .t-stat') || {}).textContent || '', again: !!document.querySelector('[data-again]'), rows: document.querySelectorAll('.hw-res li').length }));
          if (sum.rows !== n) fails.push(`the result lists ${sum.rows} questions, not ${n}`);
          if (!sum.again) fails.push('the result page has no Go again');
          await shot(`${label}-done`);
          await overflowAt('the result page');
          return { prompts, sum };
        };
        const wrongN = n - mark + 1;
        const a = await play(`fluency/${course}/${id}/101`, wrongN);
        const rec1 = await page.evaluate(([c, i]) => ZQ.state.fluency.get(c, i), [course, id]);
        if (a) {
          if (!/Not passed/.test(a.sum.verdict)) fails.push(`the failing attempt's verdict: "${a.sum.verdict}"`);
          if (!rec1 || rec1.attempts !== 1 || rec1.best !== n - wrongN || rec1.passedAt) fails.push(`the save after a failing attempt: ${JSON.stringify(rec1)}`);
          else {
            const fam = Object.values(rec1.families || {});
            if (fam.reduce((x, f) => x + f.right + f.wrong, 0) !== n || fam.reduce((x, f) => x + f.wrong, 0) !== wrongN) fails.push(`the family counts do not add up after a failing attempt: ${JSON.stringify(rec1.families)}`);
          }
          if (!(await todayRow())) fails.push('Today dropped the set after a failing attempt (it stays until passed)');
        }
        /* same seed, same questions; Go again, new numbers */
        await page.evaluate(() => { delete window.ZQ.test; });
        await go('review');
        const again = await play(`fluency/${course}/${id}/101`, 0);
        if (a && again && JSON.stringify(a.prompts) !== JSON.stringify(again.prompts)) { const k = a.prompts.findIndex((x, j) => x !== again.prompts[j]); fails.push(`the same seed drew different questions (first difference at question ${k + 1} of ${a.prompts.length} and ${again.prompts.length}: ${JSON.stringify(a.prompts[k])} then ${JSON.stringify(again.prompts[k])}; first attempt ${JSON.stringify(a.prompts)}; second ${JSON.stringify(again.prompts)})`); }
        const p3 = await play(`fluency/${course}/${id}`, 0);   // a fresh seed, every answer right
        if (p3 && again && JSON.stringify(p3.prompts) === JSON.stringify(again.prompts)) fails.push('Go again drew the same questions as the last attempt (a new seed was expected)');
        if (p3) {
          if (!/^Passed/.test(p3.sum.verdict.trim())) fails.push(`the passing attempt's verdict: "${p3.sum.verdict}"`);
          const rec = await page.evaluate(([c, i]) => ZQ.state.fluency.get(c, i), [course, id]);
          if (!rec || rec.attempts !== 3 || rec.best !== n || !rec.passedAt || rec.lastScore !== n) fails.push(`the save after the passing attempt: ${JSON.stringify(rec)}`);
          else if (Object.values(rec.families || {}).reduce((x, f) => x + f.right + f.wrong, 0) !== 3 * n) fails.push(`the family counts do not add up after three attempts: ${JSON.stringify(rec.families)}`);
          if (await todayRow()) fails.push('Today still lists the set after it was passed');
          note = `${n} items, pass at ${mark}, 3 attempts, best ${rec ? rec.best : '?'}`;
        }
        const after = await progress();
        if (after !== before) { const B = JSON.parse(before), A = JSON.parse(after), moved = Object.keys(A).filter(k => JSON.stringify(A[k]) !== JSON.stringify(B[k])); fails.push(`a fluency attempt moved progress (${moved.join(', ')}): the XP, mastery points, skills, lessons, reviews, homework, exams, redo queue, prerequisites or streak changed`); if (process.env.PT_DEBUG) for (const k of moved) console.log(k, JSON.stringify(B[k]).slice(0, 400), '=>', JSON.stringify(A[k]).slice(0, 400)); }
        /* leaving part way keeps the family counts and is not an attempt */
        await page.evaluate(() => { delete window.ZQ.test; });
        await go('review');
        await go(`fluency/${course}/${id}/7`);
        await page.waitForFunction(() => window.ZQ && ZQ.test && ZQ.test.current().kind === 'start', null, { timeout: opt.timeout });
        await page.evaluate(() => ZQ.test.continue()); await page.waitForTimeout(150);
        await page.evaluate(async () => { ZQ.test.answerCorrect(); await ZQ.test.check(); });
        await go('review');
        const part = await page.evaluate(([c, i]) => ZQ.state.fluency.get(c, i), [course, id]);
        if (!part || part.attempts !== 3) fails.push(`leaving part way counted as an attempt: ${JSON.stringify(part)}`);
        else if (Object.values(part.families || {}).reduce((x, f) => x + f.right + f.wrong, 0) !== 3 * n + 1) fails.push(`leaving part way did not keep the one answered item in the family counts: ${JSON.stringify(part.families)}`);
        /* the course row after a pass */
        await go(`course/${course}`);
        const row2 = await page.evaluate(async (l) => { const node = [...document.querySelectorAll('.zc-node')].find(x => x.dataset.id === l); if (!node) return ''; node.click(); await new Promise(r => setTimeout(r, 350)); const r = document.querySelector('.zc-pop [data-fluency-row]'); return r ? r.innerText.replace(/\s+/g, ' ') : ''; }, lesson);
        if (!/passed/.test(row2) || !/Go again/.test(row2)) fails.push(`the Fluency row after a pass: "${row2}"`);
        /* the lesson's end card offers the set (a lesson with no code screen is played right through) */
        const lessonDoc = readJSON(path.join(CONTENT, 'courses', course, lesson + '.json'));
        if (!/"kind":\s*"code"/.test(JSON.stringify(lessonDoc))) {
          await page.evaluate(() => { delete window.ZQ.test; });
          await go('review');
          await go(`lesson/${course}/${lesson}`);
          await page.waitForFunction(() => window.ZQ && ZQ.test && ZQ.test.current().kind !== 'loading', null, { timeout: opt.timeout });
          let g2 = 0;
          while (++g2 < 300) {
            const c = await page.evaluate(() => ZQ.test.current());
            if (c.kind === 'done') break;
            if (c.state === 'idle' || c.state === 'engaged') { await page.evaluate(() => ZQ.test.answerCorrect()); await page.evaluate(async () => { await ZQ.test.check(); }); }
            await page.evaluate(() => ZQ.test.continue());
            await page.waitForTimeout(60);
          }
          await page.waitForSelector('.lsn-done.final .lsn-fluline:not([hidden])', { timeout: 15000 }).catch(() => { /* reported below */ });
          const card = await page.evaluate(() => { const x = document.querySelector('.lsn-fluline'); return x && !x.hidden ? { text: x.innerText.replace(/\s+/g, ' '), href: (x.querySelector('a') || {}).getAttribute ? x.querySelector('a').getAttribute('href') : null } : null; });
          if (!card) fails.push("the lesson's end card does not offer the fluency set");
          else if (!/Fluency: \d+ fresh questions/.test(card.text) || card.href !== `#fluency/${course}/${id}`) fails.push(`the end card line is wrong: ${JSON.stringify(card)}`);
          await shot(`${label}-end-card`);
          await overflowAt('the lesson end card with the fluency line');
        }
        console.log(`${fails.length ? 'FAIL' : 'ok  '} ${label}  ${note}, ${((Date.now() - t0) / 1000).toFixed(1)} s`);
      } catch (e) {
        fails.push('threw: ' + String(e.message || e).split('\n')[0]);
        console.log(`FAIL ${label}  threw`);
      }
      fails.forEach(f => failures.push(`#${label}: ${f}`));
    };
    for (const ref of fluencySets) await guarded(`fluency/${ref}`, () => fluencyPlay(ref));
    /* ENGINE-BACKLOG 845 to 851: a level problem set (a fixture is registered through the test hook, never as content). Checks:
         1. the level review's card on the course page lists it (name, count, a button to the route) and nothing is wider than the window;
         2. the start card says untimed and not a gate; a first attempt gets one part wrong (where a typed part can be made wrong): the verdict shows that part's own
            feedback, the next part still opens, the item earns the share of its parts that were right, the summary counts each part, the save records the attempt;
         3. the first finish earns the homework-scale XP (50, and 5 for each item right), a second attempt with every part right earns none and raises the best to every item;
         4. nothing else moves: reviews, homework, met levels, the redo queue and the performance record are as before (a problem set is never a gate). */
    const problemsPlay = async (ref) => {
      const label = `problems/${ref}`;
      where = '#' + label;
      const fails = [];
      const t0 = Date.now();
      let note = '';
      try {
        let course, id, doc;
        if (ref.startsWith('fixture/')) { doc = readJSON(path.join(APP, 'tools', 'fixtures', 'problems', ref.slice(8) + '.json')); course = doc.course; id = doc.id; }
        else { [course, id] = ref.split('/'); doc = readJSON(path.join(CONTENT, 'courses', course, id + '.json')); }
        const items = doc.items || [], n = items.length, level = doc.level;
        await page.evaluate(() => { delete window.ZQ.test; });
        await go('review');
        await page.evaluate(([c, i]) => { if (ZQ.state.doc.problems) delete ZQ.state.doc.problems[`${c}/${i}`]; }, [course, id]);
        if (ref.startsWith('fixture/')) await page.evaluate(([c, d]) => ZQ.content._addProblems([{ course: c, doc: d }]), [course, doc]);
        await unlockRoute(`problems/${course}/${id}`);
        const wideNow = () => page.evaluate(WIDE_PROBE);
        const overflowAt = async (what) => {
          for (const v of [DESKTOP, ...EXTRA]) { if (v !== DESKTOP) await setVp(v, 250); const why = await wideNow(); if (why) fails.push(`${what} at ${v.w} px: ${why}`); }
          if (EXTRA.length) await setVp(DESKTOP, 150);
        };
        const snap = () => page.evaluate(() => { const d = ZQ.state.doc; return JSON.stringify({ reviews: d.reviews, homework: d.homework, redo: d.redo, prereq: d.prereq.met, perf: d.perf }); });
        const before = await snap();
        /* 1. the course page */
        await go(`course/${course}`);
        const reviewId = ((readJSON(path.join(CONTENT, 'courses', course, 'course.json')).levels || [])[level - 1] || {}).review;
        const row = await page.evaluate(async (rid) => {
          const node = [...document.querySelectorAll('.zc-node')].find(x => x.dataset.id === rid);
          if (!node) return { none: true };
          node.click();
          await new Promise(r => setTimeout(r, 350));
          const r = document.querySelector('.zc-pop [data-problems-row]');
          return { text: r ? r.innerText.replace(/\s+/g, ' ') : null, button: r && r.querySelector('[data-problems]') ? r.querySelector('[data-problems]').dataset.problems : null };
        }, reviewId);
        if (row.none) fails.push(`the course page has no node for ${reviewId}`);
        else if (!row.text) fails.push("the level review's card on the course page has no Problem set row");
        else if (row.button !== id || !new RegExp(`Problem set: ${n} chained problems`).test(row.text)) fails.push(`the Problem set row is wrong: ${row.text} (button ${row.button})`);
        await shot(`${label}-course-row`);
        await overflowAt('the course page with the Problem set row');
        /* the set itself */
        const parts = items.map(it => (it.parts || []).length);
        let wrongDone = false;
        const play = async (wrong) => {
          await page.evaluate(() => { delete window.ZQ.test; });
          await go('review');
          await go(`problems/${course}/${id}`);
          await page.waitForFunction(() => window.ZQ && ZQ.test && ZQ.test.current().kind !== 'loading', null, { timeout: opt.timeout });
          let c = await page.evaluate(() => ZQ.test.current());
          if (c.kind !== 'start') { fails.push(`the set opened in state ${c.kind}, not its start card`); return null; }
          const intro = await page.evaluate(() => (document.querySelector('.hw-intro') || {}).innerText || '');
          if (!/not a gate/i.test(intro) || /on the clock/i.test(intro)) fails.push(`the start card should say the set is untimed and not a gate: ${intro.replace(/\s+/g, ' ').slice(0, 200)}`);
          await overflowAt('the Problem set start card');
          await page.evaluate(() => ZQ.test.continue());
          await page.waitForTimeout(150);
          let guard = 0, wrongSeen = false;
          while (++guard < 400) {
            c = await page.evaluate(() => ZQ.test.current());
            if (c.kind === 'done') break;
            if (c.kind !== 'item') { fails.push(`unexpected state ${c.kind} in the set`); break; }
            if (c.state === 'idle' || c.state === 'engaged') {
              const miss = wrong && c.screenIndex === 0 && (c.part || 0) === 0 && !wrongSeen;
              const applied = await page.evaluate((m) => (m && ZQ.test.answerWrong() ? 'wrong' : ZQ.test.answerCorrect() ? 'right' : 'none'), !!miss);
              if (applied === 'none') { fails.push(`item ${c.screenIndex + 1} part ${(c.part || 0) + 1}: the authored answer could not be typed`); break; }
              const r = await page.evaluate(async () => { const x = await ZQ.test.check(); return x ? { ok: !!x.ok, key: x.key ?? null, pending: !!x.pending } : null; });
              if (!r || r.pending) { fails.push(`item ${c.screenIndex + 1} part ${(c.part || 0) + 1}: nothing was graded`); break; }
              if (applied === 'wrong') {
                wrongSeen = true; wrongDone = true;
                if (r.ok) fails.push('a wrong answer to part 1 was graded correct');
                else {
                  const fb = await page.evaluate(() => { const x = document.querySelector('.lsn-verdict'); return x ? x.innerText.replace(/\s+/g, ' ').trim() : ''; });
                  if (fb.length < 12) fails.push(`a wrong part shows no feedback of its own: "${fb}"`);
                  await shot(`${label}-wrong-part`);
                  await overflowAt('a wrong part with its feedback');
                }
              } else if (!r.ok && !(wrongSeen && c.screenIndex === 0 && c.part === c.parts - 1)) fails.push(`item ${c.screenIndex + 1} part ${(c.part || 0) + 1}: the authored answer was not correct, key ${JSON.stringify(r.key)}${wrong ? ' (first attempt)' : ''}`);
              /* ENGINE-BACKLOG 914: with --mobile, once a part is checked the fixed feedback bar must not sit over that part's answer box: at 440 x 956, scrolled to the end, the last
                 answer control of the item ends above the bar's top edge */
              if (wrong && EXTRA.some(v => v.w === 440)) {
                const was2 = curVp;
                await setVp({ w: 440, h: 956 }, 300);
                const spill = await page.evaluate(WIDE_PROBE);
                if (spill) fails.push(`item ${c.screenIndex + 1} part ${(c.part || 0) + 1}: at 440 px ${spill}`);
                const cover = await page.evaluate(() => {
                  const body = document.querySelector('.lsn-set-body'), foot = document.querySelector('.lsn-set-foot');
                  if (!body || !foot) return null;
                  let sc = body.parentElement; while (sc && !/(auto|scroll)/.test(getComputedStyle(sc).overflowY)) sc = sc.parentElement;
                  const els = [...body.querySelectorAll('input, textarea, math-field, select, [contenteditable="true"], [role="textbox"]')].filter(e => e.getBoundingClientRect().height > 0);
                  const last = els[els.length - 1];
                  if (!last) return null;
                  const lb = last.getBoundingClientRect().bottom, ft = foot.getBoundingClientRect().top;
                  const lt = last.getBoundingClientRect().top;
                  return lb > ft + 1 && lt < innerHeight ? { over: Math.round(lb - ft), foot: Math.round(foot.getBoundingClientRect().height) } : null;
                });
                if (cover) fails.push(`item ${c.screenIndex + 1} part ${(c.part || 0) + 1}: at 440 px the feedback bar covers ${cover.over} px of the part's answer box (bar ${cover.foot} px high)`);
                await setVp(was2, 200);
              }
              /* --shots: every part of every problem at 440 px, answered and checked, in the first attempt only (<set>-i<item>-p<part>-440.png), so choice, expression and long parts are seen */
              if (opt.shots && wrong) {
                const was = curVp;
                await setVp({ w: 440, h: 1400 }, 350);
                await page.waitForTimeout(450);
                await page.screenshot({ path: path.join(opt.shots, `${label.replace(/[^\w.-]+/g, '_')}-i${c.screenIndex + 1}-p${(c.part || 0) + 1}-440.png`) });
                await setVp(was, 250);
              }
            }
            await page.evaluate(() => ZQ.test.continue());
            await page.waitForTimeout(100);
          }
          c = await page.evaluate(() => ZQ.test.current());
          if (c.kind !== 'done') { fails.push('the set did not reach its result page'); return null; }
          const sum = await page.evaluate(() => ({ rows: document.querySelectorAll('.hw-res li').length, first: ((document.querySelector('.hw-res li .hw-res-m') || {}).textContent || '').trim(), credit: ((document.querySelector('.hw-credit') || {}).textContent || '').trim(), again: !!document.querySelector('[data-again]') }));
          if (sum.rows !== n) fails.push(`the result lists ${sum.rows} problems, not ${n}`);
          if (!sum.again) fails.push('the result page has no Go again');
          await shot(`${label}-done`);
          await overflowAt('the Problem set result page');
          return sum;
        };
        /* ENGINE-BACKLOG 931: the slips of every part, typed the way a learner types them. Pass k answers, in each problem, its k-th named slip (a `wrong[]` entry of an
           expression or numeric field; a matrix is typed [[a, b], [c, d]] and a vector (a, b)) and every other part right. The slip must not be marked right, must
           reach its own key and must show its own byKey line. Without --why only the matrix and vector slips are dealt (the form most easily mis-routed). */
        const vecTex = (t) => typeof t === 'string' && (/\\begin\{[pbv]?matrix\}/.test(t) || (/^\s*[\[(]/.test(t) && t.includes(',')) || /\\langle/.test(t));
        const slipsOf = (pt) => { const w = (pt && pt.widget) || {}; return (w.wrong || []).filter(x => x && x.id && ((w.kind === 'expression' && typeof x.tex === 'string' && (opt.why || vecTex(x.tex))) || (w.kind === 'numeric' && opt.why && Number.isFinite(+x.value)))); };
        /* one slip per problem in each pass (a problem's result carries the key of its first wrong part, so two slips in one problem could not be told apart) */
        const entriesOf = (it) => (it.parts || []).flatMap((pt, j) => slipsOf(pt).map(sl => ({ part: j, sl })));
        const maxSlips = Math.max(0, ...items.map(it => entriesOf(it).length));
        let slipN = 0;
        const slipPlay = async (k) => {
          await page.evaluate(() => { delete window.ZQ.test; });
          await go('review');
          await go(`problems/${course}/${id}`);
          await page.waitForFunction(() => window.ZQ && ZQ.test && ZQ.test.current().kind !== 'loading', null, { timeout: opt.timeout });
          await page.evaluate(() => ZQ.test.continue());
          await page.waitForTimeout(150);
          let guard = 0;
          while (++guard < 400) {
            const c = await page.evaluate(() => ZQ.test.current());
            if (c.kind === 'done') break;
            if (c.kind !== 'item') { fails.push(`slip pass ${k + 1}: unexpected state ${c.kind}`); break; }
            if (c.state === 'idle' || c.state === 'engaged') {
              const pt = ((items[c.screenIndex] || {}).parts || [])[c.part || 0], en = entriesOf(items[c.screenIndex] || {})[k], sl = en && en.part === (c.part || 0) ? en.sl : null;
              const put = await page.evaluate(([sid]) => (sid && ZQ.test.answerWrong(sid, true) ? 'slip' : ZQ.test.answerCorrect() ? 'right' : 'none'), [sl && sl.id]);
              if (put === 'none') { fails.push(`slip pass ${k + 1}: item ${c.screenIndex + 1} part ${(c.part || 0) + 1}: nothing could be typed`); break; }
              const r = await page.evaluate(async () => { const x = await ZQ.test.check(); return x ? { ok: !!x.ok, key: x.key ?? null, pending: !!x.pending } : null; });
              if (put === 'slip') {
                const at = `item ${c.screenIndex + 1} part ${(c.part || 0) + 1} slip "${sl.id}"`;
                const fb = (pt.feedback || {}), line = (fb.byKey && fb.byKey[sl.id]) || '';
                const shown = await page.evaluate(() => { const x = document.querySelector('.lsn-verdict'); return x ? x.innerText.replace(/\s+/g, ' ').trim() : ''; });
                const nt = (x) => String(x || '').replace(/\s+/g, ' ').trim().toLowerCase(), lead = nt(String(line).split('$')[0]).replace(/[`*]/g, '');   // markdown marks (code ticks, bold) are not in the rendered text   // the prose before the first formula (a formula renders twice in innerText)
                if (!r || r.pending) fails.push(`${at}: nothing was graded`);
                else if (r.ok) fails.push(`${at}: typed as a learner would, it was marked right`);
                else if (r.key !== sl.id) fails.push(`${at}: typed as a learner would, it reached the key ${JSON.stringify(r.key)}, not its own${/single value|components|rows and/.test(shown) ? ` (shown: "${shown.slice(0, 90)}")` : ''}`);
                else if (lead.length >= 8 && !nt(shown).includes(lead.slice(0, 40))) fails.push(`${at}: it showed "${shown.slice(0, 80)}", not its own byKey line`);
                else slipN++;
              }
            }
            await page.evaluate(() => ZQ.test.continue());
            await page.waitForTimeout(100);
          }
          await page.evaluate(() => { delete window.ZQ.test; });
          await go('review');
        };
        const xp0 = await page.evaluate(() => ZQ.state.xp);
        const a = await play(true);
        const rec1 = await page.evaluate(([c, i]) => ZQ.state.problems.get(c, i), [course, id]);
        const xp1 = await page.evaluate(() => ZQ.state.xp);
        if (a && wrongDone) {
          const want = Math.round((n - 1 / parts[0]) * 10) / 10, right = n - 1;
          if (a.first !== `${parts[0] - 1} of ${parts[0]} parts`) fails.push(`the first problem's row says "${a.first}", expected "${parts[0] - 1} of ${parts[0]} parts"`);
          if (!new RegExp(`Counting each part of a multi-part problem: ${want} of ${n}\\.`).test(a.credit)) fails.push(`the summary does not count each part (expected ${want} of ${n}): "${a.credit}"`);
          if (!rec1 || rec1.attempts !== 1 || rec1.lastScore !== want || rec1.n !== n) fails.push(`the save after the first attempt: ${JSON.stringify(rec1)} (expected score ${want} of ${n})`);
          if (xp1 - xp0 !== 50 + 5 * right) fails.push(`the first finish earned ${xp1 - xp0} XP, expected ${50 + 5 * right} (50 and 5 for each of ${right} problems right)`);
        } else if (a && !wrongDone) {
          if (!rec1 || rec1.attempts !== 1 || rec1.lastScore !== n) fails.push(`the save after the first attempt: ${JSON.stringify(rec1)}`);
          if (xp1 - xp0 !== 50 + 5 * n) fails.push(`the first finish earned ${xp1 - xp0} XP, expected ${50 + 5 * n}`);
        }
        /* 3. again, every part right: no more XP, the best is every problem */
        const b = await play(false);
        const rec2 = await page.evaluate(([c, i]) => ZQ.state.problems.get(c, i), [course, id]);
        const xp2 = await page.evaluate(() => ZQ.state.xp);
        if (b) {
          if (!rec2 || rec2.attempts !== 2 || rec2.best !== n || rec2.lastScore !== n) fails.push(`the save after the second attempt: ${JSON.stringify(rec2)}`);
          if (xp2 !== xp1) fails.push(`a repeat attempt earned ${xp2 - xp1} XP (a repeat earns none)`);
          if (!new RegExp(`: ${n} of ${n}\\.`).test(b.credit)) fails.push(`a clean attempt's part-credit line should read ${n} of ${n}: "${b.credit}"`);
          note = `${n} problems, ${parts.reduce((x, y) => x + y, 0)} parts, 2 attempts, best ${rec2 ? rec2.best : '?'}`;
        }
        /* 4. a problem set is never a gate */
        if ((await snap()) !== before) fails.push('a problem set moved a review, homework, met level, the redo queue or the performance record (it must not)');
        /* leaving part way is not an attempt */
        await page.evaluate(() => { delete window.ZQ.test; });
        await go('review');
        await go(`problems/${course}/${id}`);
        await page.waitForFunction(() => window.ZQ && ZQ.test && ZQ.test.current().kind === 'start', null, { timeout: opt.timeout });
        await page.evaluate(() => ZQ.test.continue()); await page.waitForTimeout(150);
        await page.evaluate(() => ZQ.test.answerCorrect()); await page.evaluate(async () => { await ZQ.test.check(); });
        await page.evaluate(() => { delete window.ZQ.test; });
        await go('review');
        const part = await page.evaluate(([c, i]) => ZQ.state.problems.get(c, i), [course, id]);
        if (!part || part.attempts !== 2) fails.push(`leaving part way counted as an attempt: ${JSON.stringify(part)}`);
        /* the slip passes finish whole sets, so they run last (they count as attempts) */
        for (let k = 0; k < maxSlips; k++) await slipPlay(k);
        if (maxSlips) note += `, ${slipN} typed slip${slipN === 1 ? '' : 's'} routed`;
        console.log(`${fails.length ? 'FAIL' : 'ok  '} ${label}  ${note}, ${((Date.now() - t0) / 1000).toFixed(1)} s`);
      } catch (e) {
        fails.push('threw: ' + String(e.message || e).split('\n')[0]);
        console.log(`FAIL ${label}  threw`);
      }
      fails.forEach(f => failures.push(`#${label}: ${f}`));
    };
    for (const ref of problemSets) await guarded(`problems/${ref}`, () => problemsPlay(ref));
    /* A mock exam: forward-only papers are probed while it is played (above); here the generated items must repeat for one
       seed and differ for another, and a second sitting with the clock moved to zero must submit itself (no timer is waited for) */
    const mockChecks = async (ex) => {
      where = `#exam/${ex}`;
      const fails = [];
      const doc = readJSON(path.join(CONTENT, 'exams', ex + '.json'));
      const papers = (Array.isArray(doc.parts) ? doc.parts : [doc]).filter(p => p.kind === 'paper' || !Array.isArray(doc.parts));
      const t0 = Date.now();
      try {
        const open = async (hash) => {
          await go('review');   // a changed hash is what remounts the screen, so leave it first
          await page.evaluate(() => { delete window.ZQ.test; });
          await go(hash);
          await page.waitForFunction(() => window.ZQ && ZQ.test && ZQ.test.current().kind !== 'loading', null, { timeout: opt.timeout });
        };
        if (JSON.stringify(doc).includes('"generator"')) {
          const grab = async (seed) => {
            await open(xr(ex, seed));
            await page.evaluate(() => ZQ.test.continue());
            await page.waitForFunction(() => window.ZQExam && ZQExam.handles().length, null, { timeout: opt.timeout });
            return page.evaluate(() => ZQExam.handles().map(h => h && h.item && h.item.generated ? h.item.question : null).filter(Boolean));
          };
          const a = await grab(4242), b = await grab(4242), c2 = await grab(4243);
          if (!a.length) fails.push('no generated questions appeared');
          else if (JSON.stringify(a) !== JSON.stringify(b)) fails.push('the same seed gave different generated questions');
          else if (JSON.stringify(a) === JSON.stringify(c2)) fails.push('a different seed gave the same generated questions');
        }
        await open(xr(ex));
        const before = await page.evaluate((id) => (ZQ.state.exams[id] || { attempts: [] }).attempts.length, ex);
        let guard = 0, answered = new Set(), drawnParts = false;
        while (++guard < 80) {
          const c = await page.evaluate(() => ZQ.test.current());
          if (c.kind === 'done') break;
          if (c.kind === 'start') await page.evaluate(() => ZQ.test.continue());
          else if (c.kind === 'mark') await markStage(fails);   // time ran out: the written answers are still marked, off the clock
          else if (c.kind === 'item') {
            if (!answered.has(c.paper)) {
              answered.add(c.paper);
              if (c.parts > 1) drawnParts = true;   /* a drawn paper can open on an item with parts, which the file alone does not show */
              await page.evaluate(() => ZQ.test.answerCorrect());
              /* ENGINE-BACKLOG 570: the answer registers asynchronously for some widgets; zero the clock only once exam state counts it */
              await page.waitForFunction(() => ZQ.test.current().state === 'engaged', null, { timeout: opt.timeout }).catch(() => {});
              await page.evaluate(() => ZQExam.setRemaining(0));
            }
          }
          await page.waitForTimeout(150);
        }
        const c = await page.evaluate(() => ZQ.test.current());
        if (c.kind !== 'done') fails.push('the clock reached zero but the exam did not finish by itself');
        else {
          const r = await page.evaluate((id) => { const a = ZQ.state.exams[id].attempts; return { n: a.length, last: a[a.length - 1], note: (document.querySelector('.exm-hero-note') || {}).textContent || '' }; }, ex);
          if (r.n !== before + 1) fails.push(`the timed-out sitting was not kept as an attempt (${before} before, ${r.n} after)`);
          if (!/Time ran out/.test(r.note)) fails.push('the result does not say that time ran out');
          /* the one answer is the first part of an item with parts when a paper opens with one: that item is not right in full (partial credit) */
          const partsFirst = drawnParts || papers.some(p => (p.items || []).length && Array.isArray(p.items[0].parts));
          if (!(c.score >= (partsFirst ? 0 : 1) && c.score <= papers.length)) fails.push(`timed out with one answer per paper but scored ${c.score}`);
          if (typeof r.last.net !== 'number' || typeof r.last.max !== 'number') fails.push('the attempt carries no net score');
          await shot(`${ex}-timeup`);
        }
        console.log(`${fails.length ? 'FAIL' : 'ok  '} ${ex} (mock checks)  seed, clock at zero, attempts kept, ${((Date.now() - t0) / 1000).toFixed(1)} s`);
      } catch (e) {
        fails.push('threw: ' + String(e.message || e).split('\n')[0]);
        console.log(`FAIL ${ex} (mock checks)  threw`);
      }
      fails.forEach(f => failures.push(`#exam/${ex}: ${f}`));
    };
    /* ---------- Follow-up parts and drawn items (ENGINE-BACKLOG 467, 468) ---------- */
    const itemsOf = (doc) => (Array.isArray(doc.parts) ? doc.parts.filter(p => p.kind === 'paper') : [doc]).flatMap(p => p.items || []);
    /* A mock's draw: the same seed gives the same items, another seed another set, the entries are balanced across families, a family
       offers its unseen items before its seen ones, nothing is drawn twice, and the attempt keeps what it drew (seed and uids) */
    const drawChecks = async (ex) => {
      const doc = readJSON(path.join(CONTENT, 'exams', ex + '.json'));
      const papers = Array.isArray(doc.parts) ? doc.parts.filter(p => p.kind === 'paper') : [doc];
      const entries = papers.flatMap(p => p.draw || []);
      if (!entries.length) return;
      where = `#exam/${ex}`;
      const fails = [], t0 = Date.now();
      /* the pool of an entry, read from the files as the engine reads it: [{ uid, family }] */
      const poolOf = (e) => {
        const [kind, name] = e.from.split('/'), tags = e.tags || [], band = Array.isArray(e.difficulty) ? e.difficulty : e.difficulty != null ? [e.difficulty, e.difficulty] : null, out = [];
        const keep = (t, d) => (!tags.length || (t || []).some(x => tags.includes(x))) && (!band || (d >= band[0] && d <= band[1]));
        const dir = path.join(CONTENT, kind);
        for (const f of fs.existsSync(dir) ? fs.readdirSync(dir).filter(f => /^[a-z0-9-]+\.json$/.test(f) && f !== 'index.json') : []) {
          const id = f.replace(/\.json$/, ''), d = readJSON(path.join(dir, f));
          if (d.sample === true && doc.sample !== true) continue;
          if (kind === 'bank') { if (!(name === '*' || id === name || id.startsWith(name + '-'))) continue; (d.items || []).forEach(it => { if (keep(it.tags, it.difficulty)) out.push({ uid: `bank/${id}/${it.id}`, family: it.tags[0] }); }); }
          else if (name === '*' || d.pack === name || d.id === name || String(d.id).startsWith(name + '-')) { const tg = Array.isArray(d.tags) ? d.tags : [], t = [...tg, ...(d.pattern && !tg.includes(d.pattern) ? [d.pattern] : [])]; if (!t.length) t.push(d.pack || d.id); if (keep(t, d.difficulty)) out.push({ uid: `drills/${id}`, family: t[0] }); }
        }
        return out;
      };
      try {
        const grab = async (seed) => {
          await reopen(xr(ex, seed));
          await page.evaluate(() => ZQ.test.continue());
          await page.waitForFunction(() => window.ZQExam && ZQExam.handles().length, null, { timeout: opt.timeout });
          const read = () => page.evaluate(() => ZQExam.handles().map(h => (h && h.item && h.item.drawn ? h.item.drawn.uid : null)).filter(Boolean));
          /* ENGINE-BACKLOG 1312: every paper in turn (hand one in, begin the next), not the first paper only, so a later paper's draw entries are counted against its own handles */
          const uids = await read();
          for (let k = 1; k < papers.length; k++) {
            await page.evaluate(() => ZQExam.submit());
            await page.waitForFunction(() => ZQ.test.current().kind === 'start', null, { timeout: opt.timeout });
            await page.evaluate(() => ZQ.test.continue());
            await page.waitForFunction(() => window.ZQExam && ZQExam.handles().length, null, { timeout: opt.timeout });
            uids.push(...await read());
          }
          return uids;
        };
        /* the entries of an exam share one used set (the engine's draw): an item an earlier entry could claim is not counted again */
        const claimed = new Set();
        const want = entries.reduce((a, e) => { const free = poolOf(e).filter(x => !claimed.has(x.uid)).slice(0, e.n); free.forEach(x => claimed.add(x.uid)); return a + free.length; }, 0);
        const a = await grab(777), b = await grab(777);
        if (a.length !== want) fails.push(`${a.length} items drawn, ${want} expected from the draw entries`);
        if (new Set(a).size !== a.length) fails.push(`an item was drawn twice in one attempt: ${a.join(', ')}`);
        if (JSON.stringify(a) !== JSON.stringify(b)) fails.push('the same seed drew different items');
        let differs = false;
        for (let s = 778; s < 790 && !differs; s++) differs = JSON.stringify(await grab(s)) !== JSON.stringify(a);
        if (!differs) fails.push('twelve other seeds all drew the same items');
        /* balance: an entry whose pool holds several families, drawn from, offers at least min(n, families) of them */
        const drawn = await grab(900);
        entries.forEach(e => {
          const pool = poolOf(e), fams = new Set(pool.map(x => x.family)), mine = drawn.filter(u => pool.some(x => x.uid === u)), got = new Set(mine.map(u => pool.find(x => x.uid === u).family));
          if (got.size < Math.min(e.n, fams.size)) fails.push(`${e.from}: ${mine.length} drawn from ${got.size} of ${fams.size} families (should be balanced)`);
        });
        /* the engine's own draw with a seen map: unseen first within a family, whatever the seed */
        const seenTest = await page.evaluate(async (a) => {
          const doc = await ZQ.content.exam(a.ex), papers = Array.isArray(doc.parts) ? doc.parts.filter(p => p.kind === 'paper') : [doc], out = [];
          for (const p of papers) for (const e of p.draw || []) {
            const first = await ZQ.mock.draw([e], { seed: 5, exam: a.ex, sample: doc.sample === true });
            const seen = {}; first.forEach((it) => { seen[it.drawn.uid] = 1; });
            const again = await ZQ.mock.draw([e], { seed: 6, exam: a.ex, sample: doc.sample === true, seen });
            out.push({ from: e.from, n: e.n, first: first.map(i => i.drawn.uid), again: again.map(i => i.drawn.uid) });
          }
          return out;
        }, { ex });
        seenTest.forEach(t => {
          const entry = entries.find(e => e.from === t.from), pool = poolOf(entry), fresh = pool.filter(x => !t.first.includes(x.uid));
          const byFam = {}; pool.forEach(x => { (byFam[x.family] = byFam[x.family] || []).push(x.uid); });
          /* a family that still has unseen items draws no seen item */
          Object.entries(byFam).forEach(([f, uids]) => {
            const unseen = uids.filter(u => !t.first.includes(u)), tookSeen = t.again.filter(u => uids.includes(u) && t.first.includes(u)), tookUnseen = t.again.filter(u => uids.includes(u) && !t.first.includes(u));
            if (tookSeen.length && tookUnseen.length < unseen.length) fails.push(`${t.from}: family ${f} drew a seen item while ${unseen.length - tookUnseen.length} unseen were left`);
          });
          if (fresh.length >= t.n && t.again.some(u => t.first.includes(u)) && new Set(pool.map(x => x.family)).size === 1) fails.push(`${t.from}: a resit drew a seen item with ${fresh.length} unseen in a one-family pool`);
        });
        /* the attempt keeps what it drew, with the seed */
        const kept = await page.evaluate((id) => { const a = ZQ.state.exams[id].attempts, l = a[a.length - 1]; return { n: a.length, drawn: l && l.drawn, seed: l && l.seed }; }, ex);
        if (!kept.n) fails.push('no attempt was recorded to read the drawn items from');
        else if (!Array.isArray(kept.drawn) || kept.drawn.length !== want || typeof kept.seed !== 'number') fails.push(`the last attempt keeps drawn ${JSON.stringify(kept.drawn)} and seed ${kept.seed}`);
        console.log(`${fails.length ? 'FAIL' : 'ok  '} ${ex} (draw checks)  ${want} items per attempt, seed, balance, unseen first, attempt record, ${((Date.now() - t0) / 1000).toFixed(1)} s`);
      } catch (e) {
        fails.push('threw: ' + String(e.message || e).split('\n')[0]);
        console.log(`FAIL ${ex} (draw checks)  threw`);
      }
      fails.forEach(f => failures.push(`#exam/${ex}: ${f}`));
    };
    /* An item with parts in an exam: the first one is answered in part 1 only (the later parts are never opened), every other item in
       full. It must score its credit (the share of parts right) with the wrong mark on the rest, show "k of n parts" on the result,
       open the unreached parts there, and still count as not right. */
    const partsExamChecks = async (ex) => {
      const doc = readJSON(path.join(CONTENT, 'exams', ex + '.json'));
      if (Array.isArray(doc.parts) || (doc.draw && doc.draw.length)) return;
      const its = doc.items || [], target = its.findIndex(it => Array.isArray(it.parts));
      if (target < 0) return;
      where = `#exam/${ex}`;
      const fails = [], t0 = Date.now(), N = its[target].parts.length, sc = Object.assign({ right: 1, wrong: 0, blank: 0 }, doc.scoring || {});
      try {
        await reopen(xr(ex, 4321));
        await page.evaluate(() => ZQ.test.continue());
        await page.waitForFunction(() => ZQ.test.current().kind === 'item', null, { timeout: opt.timeout });
        const before = await page.evaluate((id) => (ZQ.state.exams[id] || { attempts: [] }).attempts.length, ex);
        let guard = 0;
        while (++guard < 120) {
          const c = await page.evaluate(() => ZQ.test.current());
          if (c.kind === 'done') break;
          if (c.kind !== 'item') { await page.evaluate(() => ZQ.test.continue()); continue; }
          const py = await waitPython(); if (py) { fails.push(py); break; }
          await page.evaluate(() => ZQ.test.answerCorrect());
          if (c.screenIndex === target) {
            /* part 1 only: move on without opening part 2 */
            await page.evaluate((n) => (n === 0 ? ZQExam.submit() : ZQExam.go(ZQExam.part().current + 1)), its.length - 1 === target ? 0 : 1);
          } else await page.evaluate(() => ZQ.test.continue());
          await page.waitForTimeout(100);
        }
        const r = await page.evaluate((id) => { const a = ZQ.state.exams[id].attempts; return { n: a.length, last: a[a.length - 1] }; }, ex);
        if (r.n !== before + 1) fails.push('the sitting was not recorded');
        else {
          const rightN = its.length - 1 + 1 / N, wrongN = 1 - 1 / N, net = Math.round((rightN * sc.right + wrongN * sc.wrong) * 1e6) / 1e6;
          if (Math.abs(r.last.net - net) > 1e-6) fails.push(`net ${r.last.net}, expected ${net} (item ${target + 1} answered in part 1 of ${N}: credit ${(1 / N).toFixed(3)})`);
          const row = await page.evaluate((k) => { const a = document.querySelectorAll('.exm-ri')[k]; return a ? { text: a.querySelector('.exm-v').textContent, ok: a.dataset.ok, parts: a.querySelectorAll('.lsn-part').length } : null; }, target);
          if (!row) fails.push('the result page has no row for the parts item');
          else {
            if (!new RegExp(`1 of ${N} parts`).test(row.text)) fails.push(`the result row says "${row.text}", expected "1 of ${N} parts"`);
            if (row.ok !== 'false') fails.push('an item with unanswered parts counted as right');
            if (row.parts !== N) fails.push(`the result shows ${row.parts} parts, expected all ${N} (the unreached ones are opened locked)`);
          }
          await shot(`${ex}-parts-result`);
        }
        console.log(`${fails.length ? 'FAIL' : 'ok  '} ${ex} (parts checks)  part 1 only: credit, net score, result row, ${((Date.now() - t0) / 1000).toFixed(1)} s`);
      } catch (e) {
        fails.push('threw: ' + String(e.message || e).split('\n')[0]);
        console.log(`FAIL ${ex} (parts checks)  threw`);
      }
      fails.forEach(f => failures.push(`#exam/${ex}: ${f}`));
    };
    /* ---------- Holdout and resit integrity (PLAN 2c item 6, F05.6, ENGINE-BACKLOG 546): part of --routes-only and --exam mock-oa-code ----------
       (a) a profile that has verified every drill of the mock's pool is told, on the start card, on each drawn question and in the
       results, that both problems were previously seen (reason: solved in the library), and the attempt stores `seen`; (b) two
       consecutive sittings by a fresh profile draw four distinct problems while the pool allows, the second labelled "sat on". */
    const holdoutChecks = async (ex) => {
      const f = path.join(CONTENT, 'exams', ex + '.json');
      if (!fs.existsSync(f)) return;
      const doc = readJSON(f), papers = (doc.parts || []).filter(p => p.kind === 'paper'), entries = papers.flatMap(p => p.draw || []);
      const drillPools = entries.filter(e => /^drills\//.test(e.from));
      if (!drillPools.length) return;
      where = `#exam/${ex}`;
      const fails = [], t0 = Date.now();
      let saved = null;
      const fresh = (verify) => page.evaluate(([v, refs]) => {
        const d = JSON.parse(ZQ.state.export());
        d.exams = {}; d.redo = []; d.drills = {};
        (v || []).forEach(id => { d.drills[id] = { verified: true, code: 'x', at: 1 }; });
        d.prereq = { met: {}, testouts: {}, opened: {}, started: {}, grandfathered: true };
        d.flags.setupDone = true;
        const ok = ZQ.state.import(JSON.stringify(d)).ok;
        ZQ.prereq.unlockRefs(refs);   // the mock's own requires, as unlockRoute does for every other exam
        return ok;
      }, [verify, doc.requires || []]);
      /* sit once: the start card text, the label on each question, then the result */
      const sit = async (seed) => {
        await reopen(xr(ex, seed)).catch(async (e) => { throw new Error(`the exam did not open: ${(await page.evaluate(() => document.body.innerText.slice(0, 120).replace(/\\s+/g, ' ')))}`); });
        const start = await page.evaluate(() => document.body.innerText);
        await page.evaluate(() => ZQ.test.continue());
        await page.waitForFunction(() => window.ZQExam && ZQExam.handles().length, null, { timeout: opt.timeout });
        const n = await page.evaluate(() => ZQExam.handles().length), labels = [];
        for (let i = 0; i < n + 2; i++) {
          const c = await page.evaluate(() => ZQ.test.current());
          if (c.kind === 'done') break;
          labels.push(await page.evaluate(() => Array.from(document.querySelectorAll('.exm-seen')).map(e => e.textContent.trim()).join('|')));
          await page.evaluate(() => ZQ.test.continue());
          await page.waitForTimeout(150);
        }
        const done = await page.evaluate(() => ZQ.test.current().kind === 'done');
        const result = await page.evaluate(() => document.body.textContent);
        const at = await page.evaluate((id) => ((ZQ.state.exams[id] || {}).attempts || []).slice(-1)[0] || null, ex);
        return { start, labels: labels.filter(Boolean), done, result, at };
      };
      try {
        saved = await page.evaluate(() => ZQ.state.export());
        const ids = await page.evaluate(async (pools) => {
          const out = [];
          for (const r of ZQ.content.drills()) { const id = typeof r === 'string' ? r : r.id, d = await ZQ.content.drill(id).catch(() => null); if (d && pools.some(p => { const name = p.split('/')[1]; return name === '*' || d.pack === name || d.id === name || String(d.id).startsWith(name + '-'); })) out.push(id); }
          return out;
        }, drillPools.map(e => e.from));
        if (ids.length < 4) fails.push(`only ${ids.length} drills in the pool, expected the pool to allow four distinct problems`);
        /* (a) everything verified */
        if (!(await fresh(ids))) throw new Error('could not import a profile');
        const a = await sit(31337);
        if (!/Previously seen/.test(a.start)) fails.push('(a) the start card does not say previously seen');
        if (a.labels.length < entries.reduce((x, e) => x + (e.n || 1), 0)) fails.push(`(a) ${a.labels.length} drawn questions show a "previously seen" label, expected one per drawn problem`);
        if (!a.labels.every(l => /Previously seen: solved in the drill library/.test(l))) fails.push(`(a) the label does not give the reason: ${a.labels.join(' / ')}`);
        if (!a.done) fails.push('(a) the result page was not reached');
        else {
          if (!/Previously seen: solved in the drill library/.test(a.result)) fails.push('(a) the results do not carry the label');
          if (!a.at || !a.at.seen || Object.keys(a.at.seen).length !== (a.at.drawn || []).length) fails.push('(a) the attempt does not store seen for every drawn problem');
        }
        /* (b) a fresh profile, two sittings */
        if (!(await fresh([]))) throw new Error('could not import a fresh profile');
        const b1 = await sit(1), b2 = await sit(2);
        const d1 = (b1.at && b1.at.drawn) || [], d2 = (b2.at && b2.at.drawn) || [];
        if (b1.labels.length) fails.push(`(b) a fresh profile saw "previously seen" on the first sitting: ${b1.labels.join(' / ')}`);
        if (new Set([...d1, ...d2]).size !== d1.length + d2.length || !d1.length) fails.push(`(b) two sittings did not draw distinct problems: ${d1.join(', ')} then ${d2.join(', ')}`);
        if (b2.labels.length) fails.push(`(b) the second sitting labelled a problem previously seen with the pool unexhausted: ${b2.labels.join(' / ')}`);
        /* a third sitting still has two unseen problems; a fifth must repeat and say "sat on" */
        for (const sd of [3, 4]) await sit(sd);
        const b5 = await sit(5);
        if (!b5.labels.length || !b5.labels.every(l => /Previously seen: sat on /.test(l))) fails.push(`(b) a sitting after the pool is used up should label its problems "sat on <date>": ${b5.labels.join(' / ')}`);
        console.log(`${fails.length ? 'FAIL' : 'ok  '} #exam/${ex} holdout  ${ids.length}-drill pool: verified profile sees "previously seen", two sittings draw four distinct problems  (${((Date.now() - t0) / 1000).toFixed(1)}s)`);
      } catch (e) {
        fails.push('threw: ' + String(e.message || e).split('\n')[0]);
        console.log(`FAIL #exam/${ex} holdout  threw`);
      } finally {
        if (saved) { try { await page.evaluate((d) => ZQ.state.import(d), saved); } catch { /* the run ends anyway */ } }
      }
      fails.forEach(x => failures.push(`#exam/${ex} holdout: ${x}`));
    };
    /* Fixed versions in Prepare (PLAN 2c item 6, F05.7, ENGINE-BACKLOG 547): a mock with <id>-<n> files shows "Version 1, 2, 3" under the base mock
       a path names, and its button offers the next unsat version first. Part of --routes-only. */
    const versionChecks = async () => {
      const prep = path.join(CONTENT, 'prep.json'), paths = fs.existsSync(prep) ? (readJSON(prep).paths || []) : [];
      const files = fs.readdirSync(path.join(CONTENT, 'exams')).map(f => f.replace(/\.json$/, ''));
      const base = paths.flatMap(p => (p.mocks || []).map(m => ({ p, m }))).find(x => files.some(f => new RegExp('^' + x.m + '-\\d+$').test(f)));
      if (!base) return;
      const want = [base.m, ...files.filter(f => new RegExp('^' + base.m + '-\\d+$').test(f)).sort()];
      where = `#prepare/${base.p.id}`;
      const fails = [], t0 = Date.now();
      let saved = null;
      try {
        saved = await page.evaluate(() => ZQ.state.export());
        const read = async () => { await go('review'); await go(`prepare/${base.p.id}`); await page.waitForSelector(`.pp-mock[data-mock="${base.m}"]`, { timeout: opt.timeout }); return page.evaluate((m) => { const li = document.querySelector(`.pp-mock[data-mock="${m}"]`); return { vs: Array.from(li.querySelectorAll('[data-version]')).map(a => a.dataset.version), next: (li.querySelector('[data-next-version]') || {}).dataset ? li.querySelector('[data-next-version]').dataset.nextVersion : null }; }, base.m); };
        await page.evaluate(() => { const d = JSON.parse(ZQ.state.export()); d.exams = {}; ZQ.state.import(JSON.stringify(d)); });
        let got = await read();
        if (JSON.stringify(got.vs) !== JSON.stringify(want)) fails.push(`versions listed ${got.vs.join(', ')}, expected ${want.join(', ')}`);
        if (got.next !== want[0]) fails.push(`the unsat state should offer ${want[0]}, offered ${got.next}`);
        await page.evaluate(([e]) => { const d = JSON.parse(ZQ.state.export()); d.exams = { [e]: { attempts: [{ at: 1, score: 1, items: 2, passed: false, bySkill: {} }] } }; ZQ.state.import(JSON.stringify(d)); }, [want[0]]);
        got = await read();
        if (want.length > 1 && got.next !== want[1]) fails.push(`with version 1 sat, the next should be ${want[1]}, offered ${got.next}`);
        console.log(`${fails.length ? 'FAIL' : 'ok  '} #prepare  ${base.m}: versions ${want.length} grouped, next unsat offered  (${((Date.now() - t0) / 1000).toFixed(1)}s)`);
      } catch (e) {
        fails.push('threw: ' + String(e.message || e).split('\n')[0]);
        console.log('FAIL #prepare versions  threw');
      } finally {
        if (saved) { try { await page.evaluate((d) => ZQ.state.import(d), saved); } catch { /* the run ends anyway */ } }
      }
      fails.forEach(x => failures.push(`#prepare versions: ${x}`));
    };
    for (const ex of exams) await guarded(`exam/${ex}`, async () => {
      await playSet(xr(ex), ex, async () => {
        const c = await page.evaluate(() => ZQ.test.current());
        if (c.kind !== 'done') return { fail: 'the result page was not reached' };
        const note = `scored ${c.score} of ${c.total}${c.max != null && c.max !== c.total ? `, net ${c.net} of ${c.max}` : ''}, ${c.passed ? 'passed' : 'not passed'}`;
        return { fail: !c.passed || c.score !== c.total || !c.total ? note : null, note };
      });
      if (/^mock-/.test(ex)) await mockChecks(ex);
      if (/^mock-/.test(ex)) { await drawChecks(ex); await partsExamChecks(ex); }
      if (ex === 'mock-oa-code') await holdoutChecks(ex);
    });

    /* ---------- Interview bank deck and per-item timing (ENGINE-BACKLOG 456, 457): part of --routes-only ----------
       Date.now is skewed from the tool (window.__skew, in seconds), so an item can "take" 90 s and a schedule can be
       moved forward by days without waiting; the exam clock reads performance.now and is not affected. */
    const skew = (sec) => page.evaluate((n) => { if (window.__skew === undefined) { window.__skew = 0; const real = Date.now.bind(Date); Date.now = () => real() + window.__skew * 1000; } window.__skew += n; return window.__skew; }, sec);
    const unskew = () => page.evaluate(() => { window.__skew = 0; });
    /* the deck's deals (uids) and each dealt item's pace, recorded as the page asks for them (B2-E2: the pace of the second item sets how long it "takes") */
    const installDeals = () => page.evaluate(() => { if (!window.__deals) { const orig = ZQ.select.bankDeck; window.__deals = []; window.__paces = {}; ZQ.select.bankDeck = async (o) => { const a = await orig(o); window.__deals.push(a.map(x => x.uid)); a.forEach(x => { window.__paces[x.uid] = x.pace; }); return a; }; } });
    const bankFiles = () => (fs.existsSync(path.join(CONTENT, 'bank')) ? fs.readdirSync(path.join(CONTENT, 'bank')).filter(f => /^[a-z0-9-]+\.json$/.test(f)).map(f => readJSON(path.join(CONTENT, 'bank', f))).filter(d => d.sample !== true) : []);   // a sample file is hidden from the deck
    const bankChecks = async () => {
      const docs = bankFiles();
      if (!docs.length) return;
      where = '#bank';
      const fails = [], t0 = Date.now();
      const items = docs.flatMap(d => d.items), open = items.filter(it => !it.requires), lockedN = items.length - open.length;
      try {
        /* 0. counts come from the bank files: unique uids, and the engine's own totals agree with them */
        const uids = docs.flatMap(d => d.items.map(it => `bank/${d.id}/${it.id}`));
        if (new Set(uids).size !== uids.length) fails.push('two bank items share a uid');
        const stat = await page.evaluate(() => ZQ.select.bankStatus());
        if (stat.total !== open.length || stat.locked !== lockedN || stat.fresh !== open.length) fails.push(`bankStatus says ${stat.total} drawable, ${stat.locked} locked, ${stat.fresh} new; the files give ${open.length}, ${lockedN}, ${open.length}`);
        /* 1. the Review card: due and new counts, the locked line, the start link */
        await go('review');
        await page.waitForFunction(() => { const s = document.querySelector('[data-sec="bank"]'); return s && !s.hidden; }, null, { timeout: opt.timeout });
        const card = await page.evaluate(() => ({ line: (document.querySelector('[data-bank-line]') || {}).textContent || '', start: !!document.querySelector('[data-start-bank]'), wide: document.documentElement.scrollWidth > window.innerWidth + 1 }));
        if (!card.start) fails.push('the Review card has no Start interview practice link');
        if (!new RegExp(`${open.length} new`).test(card.line)) fails.push(`the card line does not say ${open.length} new: "${card.line}"`);
        if (lockedN && !/unlock/.test(card.line)) fails.push(`the card does not mention the ${lockedN} locked question(s): "${card.line}"`);
        if (card.wide) fails.push('the Review page is wider than the window with the bank card');
        await shot('route-review-bank');
        /* 2. prerequisites: a question that names lessons is not drawn while they are unfinished */
        const drawn = await page.evaluate(() => ZQ.select.bankDeck({ n: 500 }).then(a => a.map(x => x.uid)));
        if (drawn.length !== open.length) fails.push(`the deck can draw ${drawn.length} questions, ${open.length} expected (${lockedN} locked by requires)`);
        const fams = await page.evaluate(() => ZQ.select.bankDeck({ n: 500 }).then(a => a.map(x => x.family)));
        let adj = 0; for (let k = 1; k < Math.min(fams.length, 8) ; k++) if (fams[k] === fams[k - 1]) adj++;
        if (new Set(fams).size > 1 && adj > 1) fails.push(`families are not mixed: ${adj} neighbours share a family`);
        /* 3. a deck sitting: the second item "takes" its pace plus 20 s, the rest 3 s; the summary has the pace line */
        await installDeals();
        await go('review');
        await page.evaluate(() => { delete window.ZQ.test; });
        await go('bank');
        await page.waitForFunction(() => window.ZQ && ZQ.test && ZQ.test.current().kind === 'start', null, { timeout: opt.timeout });
        await shot('bank-start');
        await page.evaluate(() => ZQ.test.continue());
        await page.waitForFunction(() => ZQ.test.current().kind === 'item', null, { timeout: opt.timeout });
        /* B2-E2: the second item "takes" its own pace plus 20 s (200 s when it has none), so exactly one item is over pace whatever the paces are (a code item has 240 to 480) */
        const deal0 = await page.evaluate(() => window.__deals[window.__deals.length - 1]);
        const pace2 = await page.evaluate((u) => window.__paces[u], deal0[1]);
        const long2 = typeof pace2 === 'number' && pace2 > 0 ? pace2 + 20 : 200;
        let n = 0, guard = 0;
        while ((await page.evaluate(() => ZQ.test.current().kind)) !== 'done' && ++guard < 60) {
          const c = await page.evaluate(() => ZQ.test.current());
          if (c.kind === 'item' && (c.state === 'idle' || c.state === 'engaged')) {
            await skew(n === 1 ? long2 : 3); n++;
            /* a code item needs Python; without it (no --local-cdn and no network) the item is not held against the deck */
            const needPy = await page.evaluate(() => !!document.querySelector('.wd-py')), pyBad = needPy ? await waitPython() : null;
            await page.evaluate(() => ZQ.test.answerCorrect());
            const r = await page.evaluate(async () => { const r = await ZQ.test.check(); return r ? { ok: !!r.ok, seconds: r.seconds } : null; });
            if (pyBad) console.log(`note  deck item ${n} is a code item and Python did not load (${pyBad.slice(0, 60)}): not held against the deck`);
            else if (!r || !r.ok) fails.push(`deck item ${n}: not correct`);
            else if (typeof r.seconds !== 'number') fails.push(`deck item ${n}: no seconds on the result`);
            else if (n === 2 && r.seconds < long2 - 10) fails.push(`deck item 2 should have taken about ${long2} s (its pace plus 20), read ${r.seconds}`);
          }
          await page.evaluate(() => ZQ.test.continue());
          await page.waitForTimeout(100);
        }
        const sum = await page.evaluate(() => ({ pace: (document.querySelector('.hw-pace') || {}).textContent || '', note: (document.querySelector('.hw-redo') || {}).textContent || '', rows: document.querySelectorAll('.hw-res li').length, wide: document.documentElement.scrollWidth > window.innerWidth + 1 }));
        if (!/Average .* a question/.test(sum.pace)) fails.push(`the summary has no average pace: "${sum.pace}"`);
        if (typeof pace2 === 'number' && pace2 > 0 && !/Over pace: 1 of /.test(sum.pace)) fails.push(`the summary does not name the one item over pace (item 2, pace ${pace2} s): "${sum.pace}"`);
        if (new Set(docs.flatMap(d => d.items.map(it => it.tags[0]))).size > 1 && !/Slowest famil/.test(sum.pace)) fails.push(`the summary does not name the slowest families: "${sum.pace}"`);
        if (!/tomorrow|in 3 days|in 7 days|in 30 days/.test(sum.note)) fails.push(`the summary does not say when questions return: "${sum.note}"`);
        if (sum.wide) fails.push('the bank summary is wider than the window');
        await shot('bank-done');
        /* 4. the schedule: each answered item has its own entry in box 3 days (new, then right), timing is logged */
        const st = await page.evaluate(() => { const b = ZQ.state.bank.list(), d = Date.now(); return { n: Object.keys(b).length, boxes: Object.values(b).map(r => r.box), off: Object.values(b).map(r => Math.round((r.due - d) / 86400000 * 10) / 10), fam: Object.keys(ZQ.state.timing.families).length, secs: Object.values(b).filter(r => typeof r.secs === 'number').length }; });
        const want = Math.min(8, open.length);
        if (st.n !== want) fails.push(`${st.n} schedule entries after the deck, ${want} expected`);
        if (st.boxes.some(b => b !== 3)) fails.push(`first right answers should sit in the 3-day box: ${JSON.stringify(st.boxes)}`);
        if (st.off.some(o => Math.abs(o - 3) > 0.1)) fails.push(`due dates are not 3 days ahead: ${JSON.stringify(st.off)}`);
        if (!st.fam) fails.push('no per-family timing was logged');
        if (st.secs !== st.n) fails.push('not every schedule entry kept its seconds');
        /* 5. a miss goes back to box 1, due in a day; two days on it is due again and others are not; 40 days on all are due */
        const miss = await page.evaluate(() => { const uid = Object.keys(ZQ.state.bank.list())[0]; ZQ.state.bankResult({ results: [{ uid, ok: false, seconds: 9, family: 'x' }] }); const r = ZQ.state.bank.entry(uid); return { uid, box: r.box, miss: r.miss, days: Math.round((r.due - Date.now()) / 8640000) / 10 }; });
        if (miss.box !== 1 || miss.miss !== 1 || Math.abs(miss.days - 1) > 0.1) fails.push(`a miss should be box 1, due in 1 day: ${JSON.stringify(miss)}`);
        await skew(2 * 86400);
        const two = await page.evaluate(() => ZQ.select.bankDeck({ n: 500 }).then(a => ({ first: a.map(x => x.uid), due: ZQ.state.bank.due() })));
        if (two.due.length !== 1 || two.due[0] !== miss.uid) fails.push(`two days on, only the missed item should be due: ${JSON.stringify(two.due)}`);
        if (!two.first.includes(miss.uid)) fails.push('the due item is not in the next deck');
        await skew(40 * 86400);
        const all = await page.evaluate(() => ({ due: ZQ.state.bank.due().length, n: Object.keys(ZQ.state.bank.list()).length }));
        if (all.due !== all.n) fails.push(`40 days on every scheduled item should be due: ${all.due} of ${all.n}`);
        /* 6. an old save with no bank or timing loads and still works */
        const old = await page.evaluate(() => { const d = JSON.parse(ZQ.state.export()); delete d.bank; delete d.timing; const r = ZQ.state.import(JSON.stringify(d)); const b = ZQ.state.bank.list(); ZQ.state.bankResult({ results: [{ uid: 'bank/x/x', ok: true, seconds: 2, family: 'f' }] }); return { ok: r.ok, empty: Object.keys(b).length === 0, after: Object.keys(ZQ.state.bank.list()).length, fam: Object.keys(ZQ.state.timing.families).length }; });
        if (!old.ok || !old.empty || old.after !== 1 || old.fam !== 1) fails.push(`an old save without bank or timing did not load cleanly: ${JSON.stringify(old)}`);
        await unskew();
        console.log(`${fails.length ? 'FAIL' : 'ok  '} #bank  ${open.length} drawable of ${items.length} in ${docs.length} files (${lockedN} locked), deck, pace line, schedule, miss, old save, ${((Date.now() - t0) / 1000).toFixed(1)} s`);
      } catch (e) {
        fails.push('threw: ' + String(e.message || e).split('\n')[0]);
        console.log('FAIL #bank  threw');
      }
      try { await unskew(); } catch { /* page gone */ }
      fails.forEach(f => failures.push(`#bank: ${f}`));
    };

    /* ---------- --bank <file>: every item of one bank file, dealt through the deck and answered right from its key ----------
       Items still locked by `requires` are unlocked by importing a save with those lessons finished; every other drawable item is
       walked to the 30-day box so the deck holds only the file's items (the schedule is cleared before each file). Reports pass or fail per item.
       B2-E1: a Python `code` item (or part) is first graded with its untouched starter, which must fail its hidden tests, then with its `solution` pasted
       (answerCorrect), which must pass every one. B2-E3: with --mobile (or --narrow, --tablet) the whole loop repeats at each extra viewport and fails on
       sideways scroll. B2-E6: a longform item's row on the result list shows its widget.prompt.
       --why (ENGINE-BACKLOG 926): each item with named slips is dealt once more per `wrong[]` id and per distractor, alone in the deck, answered with that slip
       (ZQ.test.answerWrong(id)); the shown feedback must be that id's feedback.byKey line, else the option's `why`, else the generic line. */
    const bankPlay = async (ids) => {
      const dir = path.join(CONTENT, 'bank');
      const all = fs.existsSync(dir) ? fs.readdirSync(dir).filter(f => /^[a-z0-9-]+\.json$/.test(f)).map(f => f.replace(/\.json$/, '')).sort() : [];
      const names = all.filter(n => readJSON(path.join(dir, n + '.json')).sample !== true);   // sample files are never dealt
      const want = ids.includes('all') ? names : ids;
      for (const id of want) if (!names.includes(id)) die(`--bank ${id}: no such file in content/bank (${names.join(', ')})`);
      let tot = 0, bad = 0;
      const bankFailed = new Set();
      const wideNow = () => page.evaluate(WIDE_PROBE);
      const textOf = (x) => String(x || '').replace(/\$|\\[a-z]+|[*_`{}\\]/g, '').replace(/\s+/g, ' ').trim().toLowerCase();
      /* the slips of an item (or of its part): [{ id, what }] from wrong[] and the distractors of a choice */
      const slipsOf = (w) => (!w ? [] : [...(w.wrong || []).filter(x => x && x.id).map(x => ({ id: x.id, what: 'wrong' })), ...((w.kind === 'choice' || w.kind === 'multi') ? (w.options || []).filter(o => !o.correct && o.id).map(o => ({ id: o.id, what: 'option', why: o.why })) : [])]);
      for (const vp of [DESKTOP, ...EXTRA]) {
        if (curVp !== vp) await setVp(vp, 300);
        const tag = vp === DESKTOP ? '' : ` at ${vp.w} px`;
        for (const id of want) {
          where = `#bank/${id}${tag}`;
          const doc = readJSON(path.join(dir, id + '.json')), t0 = Date.now();
          const byUid = {}; doc.items.forEach(it => { byUid[`bank/${doc.id}/${it.id}`] = it; });
          const mine = Object.keys(byUid), reqs = [...new Set(doc.items.flatMap(it => it.requires || []))];
          const res = {}, note = (uid, msg) => { if (!res[uid]) res[uid] = msg; };
          let codeN = 0, slipN = 0;
          /* an untouched starter must fail its hidden tests; Python must be up first */
          const starterFails = async (uid, at) => {
            const py = await waitPython();
            if (py) { note(uid, `${at}${py}`); return; }
            const pr = await page.evaluate(() => (ZQ.test.probe ? ZQ.test.probe() : null));
            if (!pr || pr.pending) note(uid, `${at}the starter could not be graded`);
            else if (pr.ok) note(uid, `${at}the untouched starter passes every hidden test`);
            else codeN++;
          };
          /* a save with the file's `requires` lessons finished and every drawable item but `keepOnly` walked to the 30-day box */
          const unlockAndClear = async (keepOnly) => {
            const imp = await page.evaluate((reqs) => { const d = JSON.parse(ZQ.state.export()); delete d.bank; d.lessons = d.lessons || {}; reqs.forEach(r => { if (!d.lessons[r] || !d.lessons[r].done) d.lessons[r] = { attempts: 1, done: true, firstTry: true, xp: 0, bestQuiz: 1, mastered: false, perfect: false, completedAt: Date.now(), secondsSpent: 600, position: null, positionAt: null }; }); return ZQ.state.import(JSON.stringify(d)); }, reqs);
            if (!imp || !imp.ok) throw new Error('could not import the unlocking save');
            const drawable = await page.evaluate(() => ZQ.select.bankDeck({ n: 2000 }).then(a => a.map(x => x.uid)));
            const others = drawable.filter(u => !keepOnly.includes(u));
            await page.evaluate((us) => { for (let k = 0; k < 4; k++) ZQ.state.bankResult({ results: us.map(uid => ({ uid, ok: true, seconds: 1, family: 'x' })) }); }, others);
            return drawable;
          };
          const sitStart = async () => {
            await go('review');
            await page.evaluate(() => { delete window.ZQ.test; });
            await go('bank');
            await page.waitForFunction(() => window.ZQ && ZQ.test && ZQ.test.current().kind === 'start', null, { timeout: opt.timeout });
            await page.evaluate(() => ZQ.test.continue());
            await page.waitForFunction(() => ZQ.test.current().kind === 'item', null, { timeout: opt.timeout });
            return page.evaluate(() => window.__deals[window.__deals.length - 1]);
          };
          try {
            const drawable = await unlockAndClear(mine);
            mine.filter(u => !drawable.includes(u)).forEach(u => note(u, 'not drawable after unlocking its requires'));
            await installDeals();
            const played = new Set(), todo = () => mine.filter(u => !played.has(u) && !res[u]);
            for (let sit = 0; sit < Math.ceil(mine.length / 8) + 4 && todo().length; sit++) {
              const deal = await sitStart();
              let guard = 0;
              while ((await page.evaluate(() => ZQ.test.current().kind)) !== 'done' && ++guard < 40) {
                const c = await page.evaluate(() => ZQ.test.current());
                if (c.kind === 'item' && (c.state === 'idle' || c.state === 'engaged')) {
                  const uid = deal[c.screenIndex], it = byUid[uid];
                  if (!it) { await page.evaluate(() => ZQ.test.answerCorrect()); await page.evaluate(() => ZQ.test.check()); }
                  else {
                    const w0 = it.widget || (it.parts && it.parts[0].widget) || {};
                    if (w0.kind === 'code' && (w0.language || 'python') === 'python') await starterFails(uid, it.parts ? 'part 1: ' : '');
                    if (!(await page.evaluate(() => ZQ.test.answerCorrect()))) note(uid, 'answerCorrect had nothing to answer');
                    if (await wideNow()) note(uid, `the page is wider than the ${vp.w} px window`);
                    let r = await page.evaluate(() => ZQ.test.check().then(r => r && { ok: !!r.ok }));
                    let why = r && !r.ok && w0.kind === 'code' ? await codeWhy() : '';
                    /* an item with parts: part k+1 opens on continue once part k is checked; the item is right when every part is */
                    for (let q = 1; it.parts && q < it.parts.length; q++) {
                      await page.evaluate(() => ZQ.test.continue());
                      const wq = it.parts[q].widget || {};
                      if (wq.kind === 'code' && (wq.language || 'python') === 'python') await starterFails(uid, `part ${q + 1}: `);
                      await page.evaluate(() => ZQ.test.answerCorrect());
                      const rq = await page.evaluate(() => ZQ.test.check().then(r => r && { ok: !!r.ok }));
                      if (rq && !rq.ok && !why && wq.kind === 'code') why = await codeWhy();
                      r = { ok: !!(r && r.ok && rq && rq.ok) };
                    }
                    if (w0.kind === 'longform') {
                      await page.evaluate(() => { [...document.querySelectorAll('input[type=checkbox]')].filter(n => n.offsetParent && !n.checked).forEach(b => b.click()); });
                      const r2 = await page.evaluate(() => ZQ.test.check().then(r => r && { ok: !!r.ok }));
                      const last = await page.evaluate(() => { const x = ZQ.test.results(); return x.length ? !!x[x.length - 1].ok : false; });
                      r = { ok: (r2 && r2.ok) || (r && r.ok) || last };
                    }
                    if (await wideNow()) note(uid, `the page is wider than the ${vp.w} px window after checking`);
                    if (!r || !r.ok) note(uid, `the right answer was not accepted${why}`); else played.add(uid);
                  }
                }
                await page.evaluate(() => ZQ.test.continue());
                await page.waitForTimeout(100);
              }
              /* the result list: nothing is wider than the window, and a longform row shows its widget.prompt (B2-E6) */
              if (await wideNow()) deal.filter(u => byUid[u]).forEach(u => note(u, `the result page is wider than the ${vp.w} px window`));
              const rows = await page.evaluate(() => [...document.querySelectorAll('.hw-res li')].map(n => n.textContent || ''));
              deal.forEach((u, k) => { const it = byUid[u], pr = it && it.widget && it.widget.kind === 'longform' && it.widget.prompt; if (pr && rows[k] !== undefined && !textOf(rows[k]).includes(textOf(pr).slice(0, 24))) note(u, `its result row does not show the widget.prompt: "${String(rows[k]).replace(/\s+/g, ' ').slice(0, 70)}"`); });
            }
            mine.filter(u => !played.has(u)).forEach(u => note(u, 'never dealt'));
            /* --why: each named slip, dealt alone */
            if (opt.why) {
              for (const uid of mine) {
                const it = byUid[uid];
                if (!it || res[uid]) continue;
                const parts = it.parts || [it];
                for (let k = 0; k < parts.length; k++) {
                  const w = parts[k].widget || {}, fb = parts[k].feedback || it.feedback || {};
                  if (w.kind === 'code' || w.kind === 'longform') continue;
                  for (const sl of slipsOf(w)) {
                    if (res[uid]) break;
                    await unlockAndClear([uid]);
                    const deal = await sitStart();
                    if (deal.length !== 1 || deal[0] !== uid) { note(uid, `--why: the deck dealt ${JSON.stringify(deal)} for the slip "${sl.id}"`); break; }
                    for (let q = 0; q < k; q++) { await page.evaluate(() => ZQ.test.answerCorrect()); await page.evaluate(() => ZQ.test.check()); await page.evaluate(() => ZQ.test.continue()); }
                    const put = await page.evaluate((x) => ZQ.test.answerWrong(x, true), sl.id);
                    if (!put) { note(uid, `--why: could not give the slip "${sl.id}"`); break; }
                    const r = await page.evaluate(() => ZQ.test.check().then(r => r && { ok: !!r.ok, line: r.line || '' }));
                    const exp = (fb.byKey && fb.byKey[sl.id]) || sl.why || fb.generic || '';
                    if (!r) note(uid, `--why: the slip "${sl.id}" could not be checked`);
                    else if (r.ok) note(uid, `--why: the slip "${sl.id}" was marked right`);
                    else if (textOf(r.line) !== textOf(exp)) note(uid, `--why: the slip "${sl.id}" showed "${String(r.line).slice(0, 70)}", not its own line "${String(exp).slice(0, 70)}"`);
                    else slipN++;
                    await page.evaluate(() => ZQ.test.continue());
                  }
                }
              }
            }
            if (opt.shots) await shot(`bank-${id}`);
          } catch (e) { mine.forEach(u => note(u, 'threw: ' + String(e.message || e).split('\n')[0])); }
          const badN = mine.filter(u => res[u]).length;
          mine.forEach(u => { if (res[u]) { console.log(`FAIL ${u}${tag}: ${res[u]}`); failures.push(`#bank/${id}${tag}: ${u}: ${res[u]}`); } });
          console.log(`${badN ? 'FAIL' : 'ok  '} --bank ${id}${tag}  ${mine.length - badN} of ${mine.length} items right from the key${codeN ? `, ${codeN} starter${codeN === 1 ? '' : 's'} fail first` : ''}${opt.why ? `, ${slipN} slip lines shown` : ''}${reqs.length ? `, ${reqs.length} requires lessons unlocked` : ''}, ${((Date.now() - t0) / 1000).toFixed(1)} s`);
          tot += mine.length; bad += badN; if (badN || !mine.length) bankFailed.add(id);
        }
      }
      if (curVp !== DESKTOP) await setVp(DESKTOP, 300);
      want.forEach(id => { if (!bankFailed.has(id)) noteGreen('bank', id); });
      console.log(`bank total: ${tot - bad} of ${tot} items passed in ${want.length} file${want.length === 1 ? '' : 's'}${EXTRA.length ? ` at ${[DESKTOP, ...EXTRA].map(v => v.w).join(', ')} px` : ''}`);
    };
    /* An exam sat with Date.now skewed: item 3 takes 90 s, the others 4 s. The result has a pace line and per-question
       seconds, and the attempt keeps itemSeconds, one per question. Time never changes the marks (everything is right). */
    const paceExamChecks = async (ex) => {
      const doc = readJSON(path.join(CONTENT, 'exams', ex + '.json'));
      await playSet(xr(ex), `${ex}-pace`, async () => {
        const c = await page.evaluate(() => ZQ.test.current());
        if (c.kind !== 'done') return { fail: 'the result page was not reached' };
        const r = await page.evaluate((id) => { const a = ((ZQ.state.exams[id] || {}).attempts || []).slice(-1)[0] || {}; return { secs: a.itemSeconds || null, line: (document.querySelector('.exm-pace') || {}).textContent || '', meta: [...document.querySelectorAll('.exm-ri-meta')].filter(n => / s(\b| of)/.test(n.textContent)).length, fam: Object.keys(ZQ.state.timing.families).length, wide: document.documentElement.scrollWidth > window.innerWidth + 1 }; }, ex);
        const bad = [];
        if (!r.secs || r.secs.length !== c.total) bad.push(`itemSeconds has ${r.secs ? r.secs.length : 'none'}, ${c.total} questions`);
        else if (Math.max(...r.secs) < 85) bad.push(`no question shows the 90 s one: ${Math.max(...r.secs)}`);
        if (!/Average .* a question/.test(r.line)) bad.push(`no pace line on the result: "${r.line}"`);
        if (!r.meta) bad.push('no question shows its seconds');
        if (!r.fam) bad.push('no per-family timing was logged from the exam');
        if (r.wide) bad.push('the result page is wider than the window');
        if (!c.passed || c.score !== c.total) bad.push(`time changed the marks: ${c.score} of ${c.total}`);
        await shot(`${ex}-pace-result`);
        return { fail: bad.length ? bad.join('; ') : null, note: `pace line "${r.line.slice(0, 60)}..."` };
      }, 1, async (c, n) => { await skew(n === 2 ? 90 : 4); });
      await unskew();
      void doc;
    };

    /* ---------- Drill library (ENGINE-BACKLOG 472): --drill <id>, --drills, --session ----------
       Each drill is opened at #drill/<id>: the starter (touched, so it can be submitted) must fail, the model solution must
       pass every hidden test and verify the drill, the stopwatch must read and be recorded with the result (Date.now is
       moved on 130 s while the drill is open; no real minutes are waited), and with --mobile, --narrow or --tablet the whole run repeats at each of those sizes
       with no sideways scroll. --session sits the sample session (content/drills/sessions/sample-session.json): both
       drills with their model solutions, minutes per drill from a moved clock, the result screen, what a lesson reads as
       {{carry.session.*}}, a session whose clock is moved to zero, and one that survives leaving the page. */
    const drillIdsAll = () => fs.readdirSync(path.join(CONTENT, 'drills')).filter(f => f.endsWith('.json') && f !== 'index.json').map(f => f.replace(/\.json$/, '')).sort();
    const skewBy = (ms) => page.evaluate((n) => { if (!window.__zqNow) { window.__zqNow = Date.now.bind(Date); window.__zqSkew = 0; Date.now = () => window.__zqNow() + window.__zqSkew; } window.__zqSkew += n; }, ms);
    const unskewClock = () => page.evaluate(() => { if (window.__zqNow) { Date.now = window.__zqNow; delete window.__zqNow; delete window.__zqSkew; } });
    const wide = () => page.evaluate(() => document.documentElement.scrollWidth > window.innerWidth + 1);
    /* ENGINE-BACKLOG 864: the Python drill page clips its brief column sideways (overflow-x: hidden), so a long span runs off unseen and the document is not wider.
       An element of the brief that ends past the right edge of the nearest ancestor that clips it (and does not scroll) is overflow too. Returns its text, or '' */
    const briefClipped = () => page.evaluate(() => {
      const root = document.querySelector('.drl, .drlc');
      if (!root) return '';
      const say = (e, r, lim) => `${(e.textContent || e.tagName).trim().slice(0, 60)}" (${e.tagName.toLowerCase()} in ${(() => { const c = []; for (let n = e.parentElement; n && c.length < 4 && n !== root; n = n.parentElement) c.push(n.tagName.toLowerCase() + (n.className && typeof n.className === 'string' ? '.' + n.className.trim().split(/\s+/).slice(0, 2).join('.') : '')); return c.join(' < '); })()}; right ${Math.round(r.right)} past ${Math.round(lim)}`;
      for (const e of root.querySelectorAll('.drl-brief-in *, .drlc-in *')) {
        const r = e.getBoundingClientRect();
        /* .katex svg: a radical's path is 400000 units wide and clipped by its own overflow-hidden box by design (its rect is the unclipped geometry); the rest of the formula is still checked */
        if (!r.width || e.closest('.drl-hl, .drl-sh-code, .drl-ed-main, .drl-gut, .drlc-code, .drl-sh, .katex-mathml, .katex svg')) continue;
        for (let n = e.parentElement; n && n !== document.body; n = n.parentElement) {
          const ox = getComputedStyle(n).overflowX;
          if (ox === 'visible') continue;
          if ((ox === 'hidden' || ox === 'clip') && r.right > n.getBoundingClientRect().right + 1) return say(e, r, n.getBoundingClientRect().right);
          break;
        }
        if (r.right > window.innerWidth + 1) return say(e, r, window.innerWidth);
      }
      return '';
    });
    const drillReady = async (cpp) => {
      const wait = cpp ? 300000 : 90000;
      try { await page.waitForFunction(() => window.ZQDrill && ZQDrill.status() === 'ready', null, { timeout: Math.max(opt.timeout, wait) }); return null; }
      catch { greenOff = true; return `${cpp ? 'The C++ compiler' : 'Python'} did not become ready within ${wait / 1000} s`; }
    };
    /* submit through the hook and wait until the run has finished; resolves to { ok, passed, total } */
    const drillSubmit = async () => {
      await page.evaluate(() => { window.__zqSub = ZQDrill.submit(); });
      await page.waitForFunction(() => { const r = ZQDrill.results(); return r && r.mode === 'submit' && (r.res ? r.res.every(x => !['pending', 'running'].includes(x.status)) : true); }, null, { timeout: 180000 });
      await page.evaluate(() => window.__zqSub);
      return page.evaluate(() => { const r = ZQDrill.results(); return r.res ? { ok: r.res.every(x => x.status === 'pass'), passed: r.res.filter(x => x.status === 'pass').length, total: r.res.length } : { ok: r.ok, passed: r.passed, total: r.total }; });
    };
    const drillOne = async (id) => {
      const file = readJSON(path.join(CONTENT, 'drills', id + '.json')), cpp = file.language === 'cpp', mine = [];
      where = '#drill/' + id;
      const before = consoleErrors.length;
      try {
        /* item 512: every pass starts from an unsolved drill. A solved one reopens on Continue (Submit leaves the page when the code is the verified code), so a second viewport pass would leave the drill on its first Submit */
        await page.evaluate((id2) => { delete ZQ.state.drills.get()[id2]; ZQ.store.set(`drill.${id2}.state`, null); }, id);
        await go('drill/' + id);
        await page.waitForFunction(() => window.ZQDrill, null, { timeout: opt.timeout });
        const bad = await drillReady(cpp);
        if (bad) { mine.push(bad); throw new Error(bad); }
        if (ANY_EXTRA && await wide()) mine.push(`the page is wider than the ${curVp.w} px window`);
        if (ANY_EXTRA) { const c = await briefClipped(); if (c) mine.push(`the brief runs past the right edge at ${curVp.w} px: "${c})`); }
        const pill0 = await page.evaluate(() => { const t = document.querySelector('.drl-sw-t'); return t ? t.textContent : null; });
        if (!pill0 || !/^\d+:\d\d$/.test(pill0)) mine.push(`the stopwatch pill is missing or unreadable (${pill0})`);
        await shot('drill-' + id);
        const lang = await page.evaluate(() => ZQDrill.language);
        if (lang !== (cpp ? 'cpp' : 'python')) mine.push(`opened as ${lang}, the file says ${cpp ? 'cpp' : 'python'}`);
        /* the starter, touched so Submit accepts it, must fail */
        await page.evaluate((s) => ZQDrill.setCode(s), file.starter + (cpp ? '\n// starter check\n' : '\n# starter check\n'));
        const st = await drillSubmit();
        if (st.ok) mine.push('the starter passes every hidden test');
        /* the model solution must pass every test, with the stopwatch moved on */
        await skewBy(130000);
        await page.evaluate((s) => ZQDrill.setCode(s), file.solution);
        const ref = await drillSubmit();
        if (!ref.ok) mine.push(`the model solution passes ${ref.passed} of ${ref.total} hidden tests${await codeWhy()}`);
        const want = (file.tests || []).length;
        if (ref.total !== want) mine.push(`${ref.total} tests ran, the file has ${want}`);
        const info = await page.evaluate((id2) => ({ verified: ZQDrill.verified(), seconds: ZQDrill.seconds(), rec: ZQ.state.drills.get(id2), pill: (document.querySelector('.drl-sw-t') || {}).textContent, over: !!document.querySelector('.drl-sw.is-over') }), id);
        if (!info.verified) mine.push('the drill is not marked verified after the model solution');
        if (info.seconds < 129) mine.push(`the stopwatch read ${info.seconds} s after the clock moved 130 s`);
        const run = info.rec && info.rec.runs && info.rec.runs[info.rec.runs.length - 1];
        if (!run || !run.ok || run.seconds < 129 || run.total !== want) mine.push(`the record holds ${JSON.stringify(run)}; expected a passing run of ${want} tests after 129 s or more`);
        if (!info.rec || !info.rec.verified || typeof info.rec.best !== 'number' || info.rec.best < 129) mine.push(`the record has no best time (${JSON.stringify(info.rec && { verified: info.rec.verified, best: info.rec.best })})`);
        if (file.pace && file.pace < 125 && !info.over) mine.push('the stopwatch is not marked over a pace shorter than its reading');
        const m = /^(\d+):(\d\d)$/.exec(info.pill || '');
        if (!m || +m[1] * 60 + +m[2] < 129) mine.push(`the stopwatch pill shows ${info.pill}`);
        await shot('drill-' + id + '-verified');
        if (ANY_EXTRA && await wide()) mine.push(`after the run the page is wider than the ${curVp.w} px window`);
        console.log(`${mine.length ? 'FAIL' : 'ok  '} --drill ${id}  ${cpp ? 'C++' : 'Python'}, ${ref.passed} of ${ref.total} tests with the model solution, starter fails: ${!st.ok}`);
      } catch (e) { if (!mine.length) mine.push('threw ' + String(e.message || e).split('\n')[0]); console.log(`FAIL --drill ${id}  ${mine[0]}`); if (process.env.ZQDBG) console.log(e.stack, await page.evaluate(() => ({ h: location.hash, z: !!window.ZQDrill, t: document.body.innerText.slice(0, 300) }))); }
      mine.forEach(x => failures.push(`drill ${id}: ${x}`));
      if (consoleErrors.length > before) console.log(`ERR  ${where}`);
      await page.evaluate(() => { location.hash = '#today'; });
      await page.waitForTimeout(300);
    };
    const sessionPlay = async () => {
      const SID = 'sample-session';
      if (!fs.existsSync(path.join(CONTENT, 'drills', 'sessions', SID + '.json'))) { failures.push('session: content/drills/sessions/sample-session.json is missing'); return; }
      const sdoc = readJSON(path.join(CONTENT, 'drills', 'sessions', SID + '.json'));
      const files = sdoc.drills.map(i => readJSON(path.join(CONTENT, 'drills', i + '.json')));
      const bad = (m) => { failures.push('session: ' + m); console.log('FAIL --session  ' + m); };
      const probs = failures.length;
      where = '#drill/session';
      try {
        await page.evaluate(() => { ZQ.store.set('drill.session', null); });
        await go('drill/session/' + SID);
        await page.waitForSelector('[data-start]', { timeout: opt.timeout });
        const picks = await page.evaluate(() => [...document.querySelectorAll('.drls-pick .t-label')].map(x => x.textContent));
        if (picks.length !== 2 || picks[0] !== files[0].name || picks[1] !== files[1].name) bad(`the setup shows ${JSON.stringify(picks)}, the file lists ${JSON.stringify(files.map(f => f.name))}`);
        if (ANY_EXTRA && await wide()) bad(`the setup page is wider than the ${curVp.w} px window`);
        await shot('session-setup');
        await page.click('[data-start]');
        await page.waitForFunction(() => window.ZQSession && ZQSession.state && ZQSession.state().ids, null, { timeout: opt.timeout });
        const s0 = await page.evaluate(() => ZQSession.state());
        if (s0.cur !== 0 || s0.ids.join() !== sdoc.drills.join() || s0.left > 3600 || s0.left < 3590) bad(`a fresh session reads ${JSON.stringify(s0)}`);
        /* leaving the page keeps the clock and the session */
        await go('today');
        await go('drill/session');
        await page.waitForFunction(() => window.ZQSession && ZQSession.state && ZQSession.state().ids, null, { timeout: opt.timeout });
        for (let i = 0; i < 2; i++) {
          if (i === 1) await page.evaluate(() => ZQSession.switchTo(1));
          await page.waitForFunction((id) => window.ZQDrill && ZQDrill.problem() === id, sdoc.drills[i], { timeout: opt.timeout });
          const rd = await drillReady(files[i].language === 'cpp');
          if (rd) { bad(rd); return; }
          if (i === 0 && ANY_EXTRA && await wide()) bad(`the session page is wider than the ${curVp.w} px window`);
          if (i === 0) await shot('session-running');
          const sw = await page.evaluate(() => !!document.querySelector('.drl-sw'));
          if (sw) bad('a session drill shows its own stopwatch beside the session clock');
          await skewBy(i === 0 ? 600000 : 900000);
          await page.evaluate((s) => ZQDrill.setCode(s), files[i].solution);
          const r = await drillSubmit();
          if (!r.ok) bad(`drill ${i + 1} (${sdoc.drills[i]}): the model solution passes ${r.passed} of ${r.total}`);
        }
        const s1 = await page.evaluate(() => ZQSession.state());
        const [a, b] = s1.per;
        if (!(a.seconds >= 595 && a.seconds <= 900) || !(s1.left < 3600 - 1490) || !a.ok || !b.ok || a.passed !== a.total || b.passed !== b.total || !a.total || !b.total) bad(`before finishing the session reads ${JSON.stringify(s1)}`);
        await page.evaluate(() => ZQSession.finish());
        await page.waitForSelector('.drls-table', { timeout: opt.timeout });
        const res = await page.evaluate(() => ({ h: document.querySelector('h1').textContent, rows: [...document.querySelectorAll('.drls-table tbody tr')].map(r => r.innerText.replace(/\s+/g, ' ')), sum: (document.querySelector('.drls-sum') || {}).textContent, rec: ZQ.state.drills.sessions(), R: ZQSession.result() }));
        if (!/^2 of 2 drills solved$/.test(res.h)) bad(`the result says "${res.h}"`);
        const mins = (r) => +((/(\d+) min/.exec(r) || [])[1] || 0);
        if (res.rows.length !== 2 || !res.rows[0].includes(files[0].name) || mins(res.rows[0]) < 10 || mins(res.rows[0]) > 14 || mins(res.rows[1]) < 15 || mins(res.rows[1]) > 19 || !res.rows.every(r => /(\d+) of \1/.test(r))) bad(`the result rows read ${JSON.stringify(res.rows)}`);
        const usedMin = +((/used (\d+) min/.exec(res.sum || '') || [])[1] || 0);
        if (usedMin < 25 || usedMin > 34) bad(`the result summary reads "${res.sum}"`);
        const last = res.rec[res.rec.length - 1];
        if (!last || last.drills.length !== 2 || last.drills[0].id !== sdoc.drills[0] || !last.drills.every(d => d.ok && d.total > 0 && d.passed === d.total) || last.minutes !== 60) bad(`the state holds ${JSON.stringify(last)}`);
        if (ANY_EXTRA && await wide()) bad(`the result page is wider than the ${curVp.w} px window`);
        await shot('session-result');
        const carry = await page.evaluate(() => { ZQ.player.carryReset(); return ZQ.carry.session; });
        if (!carry || !(carry.minutes1 >= 10 && carry.minutes1 < 14.5) || !(carry.minutes2 >= 15 && carry.minutes2 < 19.5) || carry.solved !== 2 || carry.passed1 !== carry.total1 || !carry.total2) bad(`a lesson would read carry.session = ${JSON.stringify(carry)}`);
        /* a session whose clock is moved to zero closes itself and keeps what was done */
        await go('drill/session/' + SID);
        await page.waitForSelector('[data-start]', { timeout: opt.timeout });
        await page.click('[data-start]');
        await page.waitForFunction(() => window.ZQSession && ZQSession.state && ZQSession.state().ids, null, { timeout: opt.timeout });
        await page.evaluate(() => ZQSession.setRemaining(2));
        await page.waitForSelector('.drls-table', { timeout: 15000 });
        const out = await page.evaluate(() => ({ h: document.querySelector('h1').textContent, sum: (document.querySelector('.drls-sum') || {}).textContent, n: ZQ.state.drills.sessions().length }));
        if (!/0 of 2 drills solved/.test(out.h) || !/the clock ran out/.test(out.sum || '')) bad(`an expired session reads "${out.h}" / "${out.sum}"`);
        if (out.n !== res.rec.length + 1) bad(`${out.n} sessions are kept after two were sat, expected ${res.rec.length + 1}`);
        console.log(`${failures.length > probs ? 'FAIL' : 'ok  '} --session  sample session: both model solutions, minutes per drill ${(a.seconds / 60).toFixed(1)} and ${(b.seconds / 60).toFixed(1)}, result, carry, expiry, resume`);
      } catch (e) { bad('threw ' + String(e.message || e).split('\n')[0]); }
      await page.evaluate(() => { ZQ.store.set('drill.session', null); location.hash = '#today'; });
      await page.waitForTimeout(300);
    };
    /* the cheap checks, part of --routes-only: filters, the session setup and what the list hides */
    const drillRouteChecks = async () => {
      const listed = readJSON(path.join(CONTENT, 'drills', 'index.json')).map(d => d.id || d);
      const meta = listed.map(i => readJSON(path.join(CONTENT, 'drills', i + '.json')));
      const fails = [];
      where = '#drill (filters)';
      try {
        await page.evaluate(() => ZQ.store.set('drill.filters', null));
        await go('drill');
        await page.waitForSelector('.drlf', { timeout: opt.timeout });
        const count = () => page.evaluate(() => document.querySelectorAll('.drl-l-item').length);
        if (await count() !== listed.length) fails.push(`the list shows ${await count()} drills, index.json has ${listed.length}`);
        const hidden = await page.evaluate(() => !!document.querySelector('a[href^="#drill/sample-"]'));
        if (hidden) fails.push('a sample drill is listed');
        await page.selectOption('[data-f="min"]', '4');
        const hard = meta.filter(d => (d.difficulty || 2) >= 4).length;
        if (await count() !== hard) fails.push(`difficulty 4 to 5 lists ${await count()} drills, ${hard} qualify`);
        await page.selectOption('[data-f="max"]', '3');
        const clamp = await page.evaluate(() => ({ min: document.querySelector('[data-f="min"]').value, max: document.querySelector('[data-f="max"]').value }));
        if (+clamp.min > +clamp.max) fails.push(`the difficulty range is upside down (${clamp.min} to ${clamp.max})`);
        await page.selectOption('[data-f="language"]', 'cpp');
        if (await count() !== meta.filter(d => d.language === 'cpp' && (d.difficulty || 2) >= +clamp.min && (d.difficulty || 2) <= +clamp.max).length) fails.push('the language filter C++ lists the wrong drills');
        const msg = await page.evaluate(() => /No drill matches/.test(document.querySelector('.drl-l-groups').textContent));
        if (!msg && await count() === 0) fails.push('an empty filter result gives no message');
        if (ANY_EXTRA && await wide()) fails.push(`the filtered list is wider than the ${curVp.w} px window`);
        await shot('route-drill-filtered');
        const logic = await page.evaluate(() => {
          const L = ZQ.drillLib, list = [{ id: 'a', pattern: 'bits', difficulty: 2 }, { id: 'b', pattern: 'intervals', difficulty: 4, language: 'cpp' }, { id: 'c', pattern: 'intervals', difficulty: 3 }];
          const f = (o) => L.filterList(list, { pattern: '', min: 1, max: 5, language: '', ...o }).map(x => x.id).join('');
          return [f({}), f({ pattern: 'intervals' }), f({ language: 'cpp' }), f({ language: 'python' }), f({ min: 3, max: 3 }), f({ pattern: 'intervals', min: 4 })];
        });
        if (logic.join('|') !== 'abc|bc|b|ac|c|b') fails.push(`filterList gave ${logic.join('|')}`);
        await page.evaluate(() => ZQ.store.set('drill.filters', null));
        /* the session setup: a pick of two for any filters, and the set session when named */
        await go('drill/session/new');
        await page.waitForSelector('[data-start]', { timeout: opt.timeout });
        const n = await page.evaluate(() => document.querySelectorAll('.drls-pick').length);
        if (n !== 2) fails.push(`the session setup picks ${n} drills`);
        if (ANY_EXTRA && await wide()) fails.push(`the session setup is wider than the ${curVp.w} px window`);
        await shot('route-drill-session');
        await go('drill/sample-cpp-row-sums');
        await page.waitForFunction(() => window.ZQDrill, null, { timeout: opt.timeout });
        await page.evaluate(() => { location.hash = '#today'; });
      } catch (e) { fails.push('threw ' + String(e.message || e).split('\n')[0]); }
      fails.forEach(x => failures.push('drill library: ' + x));
      console.log(`${fails.length ? 'FAIL' : 'ok  '} drill filters and session setup`);
    };
    /* item 844: --planted. The starter and every `planted` wrong solution of a drill must fail at least one hidden test, and the model solution must pass them all.
       One line per problem ("PLANTED-FAIL <id> | <what>") and one "PLANTED-OK <id> | <n> planted" per clean drill; tools/planted-check.mjs reads them. */
    const plantedOne = async (id) => {
      const file = readJSON(path.join(CONTENT, 'drills', id + '.json')), cpp = file.language === 'cpp', pl = Array.isArray(file.planted) ? file.planted : [], bad = [];
      where = '#drill/' + id;
      try {
        await page.evaluate((id2) => { delete ZQ.state.drills.get()[id2]; ZQ.store.set(`drill.${id2}.state`, null); }, id);
        await go('drill/' + id);
        await page.waitForFunction(() => window.ZQDrill, null, { timeout: opt.timeout });
        const rdy = await drillReady(cpp);
        if (rdy) throw new Error(rdy);
        /* a timed-out run restarts Python: wait for ready, and read the results only after this submit's own promise settles, never a stale panel */
        const drillSubmit = async () => {
          const again = await drillReady(cpp);
          if (again) throw new Error(again);
          await page.evaluate(() => { window.__zqSub = ZQDrill.submit(); });
          await page.evaluate(() => window.__zqSub);
          await page.waitForFunction(() => { const r = ZQDrill.results(); return r && r.mode === 'submit' && (r.res ? r.res.every(x => !['pending', 'running'].includes(x.status)) : true); }, null, { timeout: 180000 });
          return page.evaluate(() => { const r = ZQDrill.results(); return r.res ? { ok: r.res.every(x => x.status === 'pass'), passed: r.res.filter(x => x.status === 'pass').length, total: r.res.length } : { ok: r.ok, passed: r.passed, total: r.total }; });
        };
        const tag = cpp ? '\n// planted check\n' : '\n# planted check\n';
        await page.evaluate((s2) => ZQDrill.setCode(s2), file.starter + tag);
        const st = await drillSubmit();
        if (st.ok) bad.push('the starter passes every hidden test');
        for (let i = 0; i < pl.length; i++) {
          await page.evaluate((s2) => ZQDrill.setCode(s2), pl[i].code + tag);
          const r = await drillSubmit();
          if (r.ok) bad.push(`${pl[i].nearMiss === true ? 'near-miss ' : ''}planted[${i}] passes all ${r.total} hidden tests (slip: ${pl[i].slip})`);
        }
        await page.evaluate((s2) => ZQDrill.setCode(s2), file.solution);
        const ref = await drillSubmit();
        if (!ref.ok) bad.push(`the model solution passes ${ref.passed} of ${ref.total} hidden tests${await codeWhy()}`);
      } catch (e) { bad.push('threw ' + String(e.message || e).split('\n')[0]); }
      if (bad.length) bad.forEach(x => { console.log(`PLANTED-FAIL ${id} | ${x}`); failures.push(`planted ${id}: ${x}`); });
      else console.log(`PLANTED-OK ${id} | ${pl.length} planted`);
      await page.evaluate(() => { location.hash = '#today'; });
      await page.waitForTimeout(300);
    };
    const drillPhase = drillRun && (opt.planted ? drillSel.length : (drillSel.length || runSession));
    if (drillPhase && opt.planted) {
      const ids = drillSel;
      for (const id of ids) if (!drillIdsAll().includes(id)) die(`--drill ${id}: no such file in content/drills`);
      for (const id of ids) { await plantedOne(id); noteGreen('drill-planted', id); }
    } else if (drillPhase) {
      const ids = drillSel;
      for (const id of ids) if (!drillIdsAll().includes(id)) die(`--drill ${id}: no such file in content/drills`);
      for (const v of ANY_EXTRA ? EXTRA : [DESKTOP]) {
        if (ANY_EXTRA) await setVp(v);
        for (const id of ids) await drillOne(id);
        if (runSession) await sessionPlay();
        await unskewClock();
      }
      ids.forEach(id => noteGreen('drill', id));
      if (runSession && !failures.some(f => /^session:/.test(f)) && !consoleErrors.some(e => e.where === '#drill/session')) noteGreen('session', 'sample-session');
      if (ANY_EXTRA) await setVp(DESKTOP, 200);
    }
    /* Engine samples ("sample": true) load by route but appear in no learner-facing list or count (ENGINE-BACKLOG 467, 468) */
    const sampleChecks = async () => {
      const mf = JSON.parse(fs.readFileSync(path.join(CONTENT, 'manifest.json'), 'utf8')), samples = mf.samples || [];
      if (!samples.length) return;
      where = '#review';
      const fails = [], t0 = Date.now();
      try {
        const names = samples.filter(f => /^(exams|bank|drills)\//.test(f)).map(f => readJSON(path.join(CONTENT, f)).name).filter(Boolean);
        const got = await page.evaluate((files) => ({ flagged: files.filter(f => !ZQ.content.isSample(f)), mocks: ZQ.content.mocks(), banks: ZQ.content.bankIds(), drills: ZQ.content.drills().map(d => d.id || d) }), samples);
        if (got.flagged.length) fails.push(`the engine does not know these as samples: ${got.flagged.join(', ')}`);
        samples.forEach(f => {
          const id = f.replace(/^[a-z]+\//, '').replace(/\.json$/, '');
          if (/^exams\//.test(f) && got.mocks.includes(id)) fails.push(`${f} is listed among the mock assessments`);
          if (/^bank\//.test(f) && got.banks.includes(id)) fails.push(`${f} is listed among the bank files`);
          if (/^drills\//.test(f) && got.drills.includes(id)) fails.push(`${f} is listed among the drills`);
        });
        for (const r of ['review', 'drill', 'you']) {
          await go(r);
          /* A sample leaks only as a whole entry: a line of the page text or a leaf element (card title, list item, link) equal to its name.
             A real item whose name merely contains the sample's name ("Longest run with equal zeros and ones") is not a leak (ENGINE-BACKLOG 499). */
          const entries = new Set(await page.evaluate(() => {
            const root = document.querySelector('#app'), out = root.innerText.split('\n').map(x => x.trim());
            root.querySelectorAll('*').forEach(el => { if (!el.children.length) out.push((el.textContent || '').trim()); });
            return out.filter(Boolean);
          }));
          names.forEach(n => { if (entries.has(n.trim())) fails.push(`#${r} shows the sample "${n}"`); });
        }
        console.log(`${fails.length ? 'FAIL' : 'ok  '} samples  ${samples.length} hidden from mocks, bank, drills and the Review, Drill and You pages, ${((Date.now() - t0) / 1000).toFixed(1)} s`);
      } catch (e) {
        fails.push('threw: ' + String(e.message || e).split('\n')[0]);
        console.log('FAIL samples  threw');
      }
      fails.forEach(f => failures.push(`samples: ${f}`));
    };


    /* ---------- Prerequisite gating (ENGINE-BACKLOG 490): part of --routes-only ----------
       The profile is swapped for a fresh one (and put back at the end). Checks: the first Stage 0 lesson is open; a Stage 3 lesson (a level 2 lesson
       of a Stage 3 course, so it holds before and after the requires lists are written) is locked, with a correct card, "Start here" opening, no "Open
       anyway" under Strict mode; outside Strict it shows and records the override; a test-out unlocks, and a failed one waits 24 hours; an old save with
       finished lessons is grandfathered; the course map draws the lock; Today names a locked course. */
    const gatingChecks = async () => {
      where = '#lesson (locked)';
      const fails = [], t0 = Date.now();
      const cur = readJSON(path.join(CONTENT, 'curriculum.json'));
      const firstLesson = (c, lvN) => { const cf = path.join(CONTENT, 'courses', c, 'course.json'); if (!fs.existsSync(cf)) return null; const lv = (readJSON(cf).levels || []).find(l => lvN == null || l.n === lvN); return lv ? (lv.lessons || []).find(l => fs.existsSync(path.join(CONTENT, 'courses', c, l + '.json'))) || null : null; };
      const firstOf = (stageId, lvN) => { for (const st of cur.stages.filter(x => x.id === stageId)) for (const t of st.topics) for (const c of t.courses || []) { const l = firstLesson(c, lvN); if (l) return `${c}/${l}`; } return null; };
      const allOf = (stageId, lvN) => { const out = []; for (const st of cur.stages.filter(x => x.id === stageId)) for (const t of st.topics) for (const c of t.courses || []) { const l = firstLesson(c, lvN); if (l) out.push(`${c}/${l}`); } return out; };
      /* the fixture is the first level 2 lesson (Stage 3, then Stage 2) that is locked on the fresh profile; a course optional for the role is advisory under Strict (ENGINE-BACKLOG 583) */
      const lockedCands = [...allOf(3, 2), ...allOf(2, 2)];
      const open0 = firstOf(0, 1);
      let locked3 = lockedCands[0] || null;
      if (!open0 || !locked3) { console.log('skip gating  no written Stage 0 level 1 lesson or Stage 2 or 3 level 2 lesson to check'); return; }
      const [oc, ol] = open0.split('/');
      let lc, ll;
      const widths = [DESKTOP, ...EXTRA];
      let saved = null;
      const evalOnly = (fn, arg) => page.evaluate(fn, arg);
      const importDoc = (patch) => page.evaluate((p) => {
        const d = JSON.parse(ZQ.state.export());
        d.lessons = {}; d.reviews = {}; d.homework = {}; d.exams = {}; d.redo = [];
        d.prereq = { met: {}, testouts: {}, opened: {}, grandfathered: true };
        d.settings.strictPrereqs = true; d.flags.setupDone = true;
        const r = ZQ.state.import(Object.assign(d, p || {}));
        return r && r.ok;
      }, patch);
      const route = async (r) => { await page.evaluate(() => { delete window.ZQ.test; }); await go('today'); await go(r); await page.waitForTimeout(500); };
      try {
        saved = await evalOnly(() => ZQ.state.export());
        if (!(await importDoc())) throw new Error('could not import a fresh profile');
        const lockedNow = await evalOnly((cs) => cs.filter(x => { const [c, l] = [x.split('/')[0], x.split('/')[1]]; return ZQ.prereq.lessonLocked(c, l); }), lockedCands);
        locked3 = lockedNow[0] || lockedCands[0];
        [lc, ll] = locked3.split('/');
        /* 1. Stage 0: open */
        await route(`lesson/${oc}/${ol}`);
        let st = await evalOnly(([c, l]) => ({ locked: ZQ.prereq.lessonLocked(c, l), card: !!document.querySelector('.lk'), lesson: !!document.querySelector('.lsn') }), [oc, ol]);
        if (st.locked || st.card || !st.lesson) fails.push(`${open0}: a Stage 0 first lesson should open on a fresh profile (locked ${st.locked}, card ${st.card}, lesson ${st.lesson})`);
        /* 2. Stage 3 lesson: locked, correct card */
        for (const wv of widths) {
          const w = wv.w;
          if (wv !== DESKTOP) await setVp(wv);
          await route(`lesson/${lc}/${ll}`);
          const c = await evalOnly(([c, l]) => {
            const m = ZQ.prereq.missingFor(c, l), q = (s) => [...document.querySelectorAll(s)];
            const direct = q('#lk-direct-h ~ details .lk-row').map(r => r.dataset.ref), indirectRows = q('.lk-more .lk-row').length;
            const startBtn = document.querySelector('.lk-start'), start = startBtn ? startBtn.dataset.start : null;
            const sm = start && /^lesson\/([^/]+)\/([^/]+)/.exec(start);
            return {
              locked: ZQ.prereq.lessonLocked(c, l), card: !!document.querySelector('.lk'), lesson: !!document.querySelector('.lsn'), title: (document.querySelector('.lk h1') || {}).textContent || '',
              want: m.direct.map(n => n.ref).sort(), direct: direct.sort(), allUnmet: m.direct.concat(m.indirect).every(n => !ZQ.prereq.refMet(n.ref)),
              nIndirect: m.indirect.length, indirectRows, hasMore: q('.lk-more').length, start, startOpens: sm ? !ZQ.prereq.lessonLocked(sm[1], sm[2]) : null,
              countText: (document.querySelector('#lk-direct-h .lk-n') || {}).textContent, openBtn: !!document.querySelector('[data-open]'), strictNote: !!document.querySelector('.lk-strict'),
              testouts: q('.lk-testout').length, wide: document.documentElement.scrollWidth > window.innerWidth + 1,
            };
          }, [lc, ll]);
          if (!c.locked) fails.push(`${locked3}: not locked on a fresh profile`);
          if (!c.card || c.lesson) fails.push(`${locked3} at ${w} px: the route should show the locked card, not the lesson`);
          if (!/is locked/.test(c.title)) fails.push(`${locked3}: the card title is "${c.title}"`);
          if (JSON.stringify(c.want) !== JSON.stringify(c.direct)) fails.push(`${locked3}: the card lists ${JSON.stringify(c.direct)} as direct, the rules give ${JSON.stringify(c.want)}`);
          if (!c.allUnmet) fails.push(`${locked3}: the card lists something already met`);
          if (c.countText !== String(c.want.length)) fails.push(`${locked3}: the direct count reads ${c.countText}, expected ${c.want.length}`);
          if (c.nIndirect && !c.hasMore) fails.push(`${locked3}: ${c.nIndirect} indirect prerequisites but no collapsed line`);
          if (c.hasMore && c.indirectRows !== c.nIndirect) fails.push(`${locked3}: ${c.indirectRows} indirect rows drawn, ${c.nIndirect} expected`);
          if (!c.start) fails.push(`${locked3}: no "Start here" button`); else if (!c.startOpens) fails.push(`${locked3}: "Start here" leads to ${c.start}, which is itself locked`);
          if (c.openBtn || !c.strictNote) fails.push(`${locked3}: Strict mode should hide "Open anyway" and say why`);
          if (c.wide) fails.push(`${locked3} at ${w} px: the locked card is wider than the window`);
          if (w === 1280) await shot('gate-locked-card');
          if (wv !== DESKTOP) await setVp(DESKTOP, 150);
        }
        /* 3. The course map draws the lock; Today names a locked course for a learner who started at Stage 3 */
        await route(`course/${lc}`);
        const mp = await evalOnly(([c, l]) => ({ n: document.querySelectorAll('.zc-node.s-locked').length, id: !!document.querySelector(`.zc-node.s-locked[data-id="${l}"]`) }), [lc, ll]);
        if (!mp.n || !mp.id) fails.push(`#course/${lc}: the locked lesson is not drawn locked (${mp.n} locked nodes)`);
        await evalOnly((l) => { const n = document.querySelector(`.zc-node.s-locked[data-id="${l}"]`); if (n) n.scrollIntoView({ block: 'center' }); }, ll);
        await shot('gate-course-map');
        await importDoc({ profile: Object.assign(JSON.parse(await evalOnly(() => ZQ.state.export())).profile, { startStage: 3 }) });
        await route('today');
        const td = await evalOnly(() => ({ line: !!document.querySelector('.lk-line'), start: !!document.querySelector('.lk-line [data-go]') }));
        if (!td.line && !(await evalOnly(() => ZQ.content.courses().some(c => c.stage >= 3 && ZQ.prereq.courseLocked(c.id) === false)))) fails.push('#today: a Stage 3 start with everything locked should say so');
        else if (td.line && !td.start) fails.push('#today: the locked line has no Start here');
        await importDoc();
        /* 4. Outside Strict mode: Open anyway shows, opens and records the override; the count shows on You */
        await evalOnly(() => ZQ.state.settings.set({ strictPrereqs: false }));
        await route(`lesson/${lc}/${ll}`);
        const ob = await evalOnly(() => ({ open: !!document.querySelector('[data-open]'), strictNote: !!document.querySelector('.lk-strict') }));
        if (!ob.open || ob.strictNote) fails.push(`${locked3}: outside Strict mode "Open anyway" should show`);
        else {
          await page.click('[data-open]'); await page.waitForTimeout(700);
          const op = await evalOnly(() => ({ lesson: !!document.querySelector('.lsn'), card: !!document.querySelector('.lk'), n: ZQ.prereq.openedCount() }));
          if (!op.lesson || op.card || op.n !== 1) fails.push(`${locked3}: Open anyway should open the lesson and record one override (lesson ${op.lesson}, card ${op.card}, recorded ${op.n})`);
          await route('you');
          if (!(await evalOnly(() => /opened early/i.test(document.querySelector('#app').innerText)))) fails.push('#you: the opened-early count is not shown');
        }
        await importDoc();
        await route('you');
        const sw = await evalOnly(() => { const b = document.querySelector('#yu-strictprereqs'); return b ? b.checked : null; });
        if (sw !== true) fails.push(`#you: the "Strict prerequisites" switch should be on by default (found ${sw})`);
        /* 5. A failed test-out waits 24 hours; a passed one unlocks */
        /* ENGINE-BACKLOG 704: the probe must have a written review and no gating performance task (a pass there is a badge only, 529) */
        const pick = await evalOnly(([c, l]) => { const n = ZQ.prereq.missingFor(c, l).direct.find(x => x.kind === 'level' && x.testOut.can && !x.perf); return n ? { c: n.course, n: n.n } : null; }, [lc, ll]);
        if (!pick) console.log('     gating: no direct prerequisite with a written review to test out of; the test-out checks are skipped');
        else {
          await evalOnly((p) => ZQ.state.prereq.testout({ key: `${p.c}/L${p.n}`, score: 0, items: 5, passed: false, missed: [] }), pick);
          await route(`testout/${pick.c}/${pick.n}`);
          const wait = await evalOnly(() => (document.querySelector('.rvs-empty') || {}).innerText || '');
          if (!/Try again later/i.test(wait)) fails.push(`#testout/${pick.c}/${pick.n}: a failed test-out should wait 24 hours (page says "${wait.replace(/\s+/g, ' ').slice(0, 80)}")`);
          await importDoc();
          await playSet(`testout/${pick.c}/${pick.n}`, `testout ${pick.c}/L${pick.n}`, async () => {
            const r = await evalOnly((p) => ({ met: ZQ.prereq.levelMet(p.c, p.n), rec: ZQ.state.prereq.get().testouts[`${p.c}/L${p.n}`] || null, still: ZQ.prereq.missingFor(p.c, p.n).count }), pick);
            if (!r.met || !r.rec || !r.rec.passed) return { fail: `a passed test-out should mark the level met (met ${r.met}, record ${JSON.stringify(r.rec)})` };
            return { note: `${r.rec.score} of ${r.rec.items} right, level met` };
          });
          const after = await evalOnly(([c, l, p]) => ZQ.prereq.missingFor(c, l).direct.some(n => n.ref === `${p.c}/L${p.n}`), [lc, ll, pick]);
          if (after) fails.push(`${locked3}: the card still lists ${pick.c}/L${pick.n} after it was tested out`);
          await importDoc();
        }
        /* 5b. A passed test-out on a level with a gating performance task is a badge: recorded as passed, level still unmet, the card says why */
        const gp = await evalOnly((cs) => { for (const x of cs) { const [c, l] = x.split('/'); const n = ZQ.prereq.missingFor(c, l).direct.find(y => y.kind === 'level' && y.testOut.can && y.perf); if (n) return { c: n.course, n: n.n, dc: c, dl: l }; } return null; }, lockedCands);
        if (!gp) console.log('     gating: no gating performance task on a testable direct prerequisite; the badge check is skipped');
        else {
          await playSet(`testout/${gp.c}/${gp.n}`, `testout ${gp.c}/L${gp.n} (performance task)`, async () => {
            const r = await evalOnly((p) => ({ met: ZQ.prereq.levelMet(p.c, p.n), rec: ZQ.state.prereq.get().testouts[`${p.c}/L${p.n}`] || null }), gp);
            if (!r.rec || !r.rec.passed) return { fail: `a passed test-out should be recorded as passed (record ${JSON.stringify(r.rec)})` };
            if (r.met) return { fail: 'a passed test-out on a level with a gating performance task should stay unmet until the task is passed' };
            return { note: 'badge only, level unmet' };
          });
          await route(`lesson/${gp.dc}/${gp.dl}`);
          const card = await evalOnly((g) => { const r = document.querySelector(`.lk-row[data-ref="${g.c}/L${g.n}"]`); return r ? r.innerText : null; }, gp);
          if (!card || !/performance task not passed/.test(card)) fails.push(`${gp.dc}/${gp.dl}: the card should list ${gp.c}/L${gp.n} as "performance task not passed" after a badge-only test-out (row: ${JSON.stringify(card)})`);
          await importDoc();
        }
        /* 6. An old save (no prereq record, every lesson of the level before it finished) is grandfathered once */
        const lv1 = readJSON(path.join(CONTENT, 'courses', lc, 'course.json')).levels.find(l => l.n === 1);
        const doneL = (lv1.lessons || []).filter(l => fs.existsSync(path.join(CONTENT, 'courses', lc, l + '.json')));
        const old = await evalOnly(([c, ls]) => {
          const d = JSON.parse(ZQ.state.export());
          d.lessons = {}; ls.forEach(l => { d.lessons[`${c}/${l}`] = { attempts: 1, done: true, firstTry: null, xp: 0, bestQuiz: null, mastered: false, perfect: false, completedAt: Date.now(), secondsSpent: 0, position: null, positionAt: null }; });
          d.reviews = {}; d.exams = {}; d.homework = {}; delete d.prereq; d.flags.setupDone = true;
          const r = ZQ.state.import(d);
          return { ok: r && r.ok, met: !!ZQ.state.prereq.get().met[`${c}/L1`], grand: ZQ.state.prereq.get().grandfathered, unlocked: !ZQ.prereq.lessonLocked(c, (ZQ.content.courseLessons(c).find(x => x.level === 2 && x.kind === 'lesson') || {}).id) };
        }, [lc, doneL]);
        if (!old.ok || !old.met || !old.grand) fails.push(`an old save with ${lc} level 1 finished was not grandfathered (${JSON.stringify(old)})`);
        else if (!old.unlocked && !readJSON(path.join(CONTENT, 'courses', lc, 'course.json')).levels.find(l => l.n === 2).requires) fails.push(`${lc} level 2 should be open for an old save that finished level 1`);
        /* 7. Engine pass E fix pass (ENGINE-BACKLOG 491 to 498) */
        /* 7a. The Refresh chip shows above a lesson's first screen whatever its kind (not only a title screen) */
        const chipCand = (() => {
          for (const st of cur.stages) for (const t of st.topics) for (const c of t.courses || []) {
            const cf = path.join(CONTENT, 'courses', c, 'course.json'); if (!fs.existsSync(cf)) continue;
            const lvs = readJSON(cf).levels || [];
            for (const [i, lv] of lvs.entries()) {
              if (i === 0 && !Array.isArray(lv.requires)) continue;
              const refs = Array.isArray(lv.requires) ? lv.requires : [`${c}/L${lvs[i - 1].n}`];
              for (const e of refs) {
                const r = typeof e === 'string' ? e : (e && e.gate !== false ? e.ref : null); if (!r) continue; /* object entries (ENGINE-BACKLOG 551); a diagnostic never gates */
                const m = /^([^/]+)\/L(\d+)$/.exec(r); if (!m) continue;
                const rf = path.join(CONTENT, 'courses', m[1], 'course.json'); if (!fs.existsSync(rf)) continue;
                const rl = (readJSON(rf).levels || []).find(x => x.n === +m[2]);
                if (!rl || !rl.review || !fs.existsSync(path.join(CONTENT, 'courses', m[1], rl.review + '.json'))) continue;
                for (const l of lv.lessons || []) {
                  const lf = path.join(CONTENT, 'courses', c, l + '.json'); if (!fs.existsSync(lf)) continue;
                  const first = ((readJSON(lf).screens || [])[0] || {}).type;
                  if (first && first !== 'title') return { c, l, ref: `${m[1]}/L${m[2]}`, first };
                }
              }
            }
          }
          return null;
        })();
        if (!chipCand) console.log('     gating: no lesson with a non-title first screen and a reviewed prerequisite; the Refresh chip check is skipped');
        else {
          const old = Date.now() - 31 * 86400000;
          await importDoc({ prereq: { met: { [chipCand.ref]: { at: old, how: 'testout' } }, testouts: {}, opened: {}, grandfathered: true } });
          await evalOnly(([c, l]) => ZQ.prereq.unlock(c, l), [chipCand.c, chipCand.l]);
          for (const wv of widths) {
          const w = wv.w;
            if (wv !== DESKTOP) await setVp(wv);
            await route(`lesson/${chipCand.c}/${chipCand.l}`);
            const ch = await evalOnly(() => { const a = document.querySelector('.lsn .rf-chip'); return { chip: !!a, href: a ? a.getAttribute('href') : '', wide: document.documentElement.scrollWidth > window.innerWidth + 1 }; });
            if (!ch.chip) fails.push(`${chipCand.c}/${chipCand.l} (first screen "${chipCand.first}") at ${w} px: no Refresh chip after ${chipCand.ref} was met 31 days ago`);
            else if (!/^#review\//.test(ch.href)) fails.push(`the Refresh chip links to ${ch.href}`);
            if (ch.wide) fails.push(`${chipCand.c}/${chipCand.l} at ${w} px: the Refresh chip made the page wider than the window`);
            if (wv !== DESKTOP) await setVp(DESKTOP, 150);
          }
          const lk = await evalOnly((ref) => { const c = ref.split('/')[0], n = +ref.split('/L')[1]; const lv = ZQ.content.course(c).levels.find(x => x.n === n); return { review: lv.review, locked: ZQ.prereq.itemLocked(c, lv.review) }; }, chipCand.ref);
          if (lk.locked) fails.push(`the Refresh link target ${chipCand.ref} ${lk.review} is locked`);
        }
        /* 7b. A level that is met is open as a place to work even when its own references are unmet */
        await importDoc();
        const mt = await evalOnly(() => {
          const L = ZQ.content.allCourses().flatMap(c => (c.levels || []).map(lv => ({ c: c.id, lv }))).find(({ c, lv }) => lv.review && ZQ.content.exists(c, lv.review) !== false && (lv.lessons || []).some(id => ZQ.content.exists(c, id) !== false) && ZQ.prereq.levelLocked(c, lv.n));
          return L ? { c: L.c, n: L.lv.n, review: L.lv.review, hw: L.lv.homework || '', lessons: L.lv.lessons } : null;
        });
        if (!mt) console.log('     gating: no locked level with a written review on a fresh profile; the met-level checks are skipped');
        else {
          await evalOnly((m) => ZQ.state.prereq.testout({ key: `${m.c}/L${m.n}`, score: 5, items: 5, passed: true, missed: [] }), mt);
          const r = await evalOnly((m) => ({ met: ZQ.prereq.levelMet(m.c, m.n), level: ZQ.prereq.levelLocked(m.c, m.n), review: ZQ.prereq.itemLocked(m.c, m.review), hw: m.hw ? ZQ.prereq.itemLocked(m.c, m.hw) : false, lessons: m.lessons.filter(id => ZQ.content.exists(m.c, id) !== false && ZQ.prereq.lessonLocked(m.c, id)) }), mt);
          if (!r.met || r.level || r.review || r.hw || r.lessons.length) fails.push(`${mt.c}/L${mt.n} tested out but not open: ${JSON.stringify(r)}`);
          await route(`review/${mt.c}/${mt.review}`);
          if (await evalOnly(() => !!document.querySelector('.lk'))) fails.push(`#review/${mt.c}/${mt.review}: a level that is met showed the locked card`);
          await importDoc();
        }
        /* 7b2. Readiness contract (PLAN 2c item 2): a trader is never offered graphs-dp or contests as Today's next work, and edges into an
           optional course are advisory (brainteasers L3 needs contests/L2; the graphs-dp edges into brainteasers L2 and game-theory L2 are diagnostics since item 8); a developer and an undecided learner still block. */
        {
          const OPT = ['graphs-dp', 'contests'];
          const todayCourse = async () => { await route('today'); return evalOnly(() => { const h = document.querySelector('.zt-hero'); return h ? h.getAttribute('aria-label') || '' : ''; }); };
          const optNames = await evalOnly((ids) => ids.map(i => ZQ.content.course(i).name), OPT);
          await importDoc({ profile: Object.assign(JSON.parse(await evalOnly(() => ZQ.state.export())).profile, { track: 'Trader', startStage: 0 }) });
          const fresh = await todayCourse();
          if (optNames.some(n => fresh.startsWith(n + ','))) fails.push(`a fresh trader was offered "${fresh}" on Today`);
          /* every written lesson of a required or recommended course done: Today must still not offer an optional course */
          await evalOnly(() => {
            const d = JSON.parse(ZQ.state.export()); d.profile.track = 'Trader';
            for (const c of ZQ.content.allCourses()) {
              if (ZQ.content.readiness.status(c.id, 'trader') === 'optional') continue;
              for (const x of ZQ.content.courseLessons(c.id)) if (x.kind === 'lesson' && x.written === true) d.lessons[`${c.id}/${x.id}`] = { attempts: 1, done: true, firstTry: null, xp: 0, bestQuiz: null, mastered: true, perfect: false, completedAt: Date.now(), secondsSpent: 0, position: null };
            }
            ZQ.state.import(d);
          });
          const after = await todayCourse();
          if (optNames.some(n => after.startsWith(n + ','))) fails.push(`a trader with all required and recommended work done was offered "${after}" on Today`);
          await importDoc({ profile: Object.assign(JSON.parse(await evalOnly(() => ZQ.state.export())).profile, { track: 'Trader' }) });
          const adv = (track) => evalOnly((t) => {
            ZQ.state.profile.set({ track: t });
            ZQ.prereq.unlockRefs(['brainteasers/L1', 'game-theory/L1', 'micro/L3', 'limits/L4', 'brainteasers/L2', 'mental/L3', 'series/L2', 'exp-log/L3']);
            const rest = ZQ.prereq.missingFor('brainteasers', ZQ.content.course('brainteasers').levels.find(l => l.n === 3).lessons[0]);
            return { bt: ZQ.prereq.levelLocked('brainteasers', 3), gt: ZQ.prereq.levelLocked('game-theory', 2), note: ZQ.prereq.advisoryForLevel('brainteasers', 3).length, direct: rest.direct.map(n => n.ref) };
          }, track);
          const tr = await adv('Trader');
          if (tr.bt || tr.gt) fails.push(`trader: brainteasers L3 locked ${tr.bt}, game-theory L2 locked ${tr.gt}; edges into contests should be advisory and graphs-dp diagnostics never lock`);
          if (!tr.note) fails.push('trader: brainteasers L3 shows no advisory note for contests/L2');
          await importDoc(); await evalOnly(() => ZQ.prereq.unlockRefs(['brainteasers/L1', 'game-theory/L1', 'micro/L3', 'limits/L4', 'brainteasers/L2', 'mental/L3', 'series/L2', 'exp-log/L3']));
          await evalOnly(() => ZQ.state.profile.set({ track: 'Trader' }));
          await route(`lesson/brainteasers/${await evalOnly(() => ZQ.content.course('brainteasers').levels.find(l => l.n === 3).lessons[0])}`);
          if (await evalOnly(() => !!document.querySelector('.lk') || !document.querySelector('.lsn'))) fails.push('trader: brainteasers L3 first lesson did not open without contests met');
          for (const t of ['Developer', 'Undecided']) {
            await importDoc(); await evalOnly(() => ZQ.prereq.unlockRefs(['brainteasers/L1', 'brainteasers/L2', 'mental/L3', 'series/L2', 'exp-log/L3']));
            const r = await evalOnly((t) => { ZQ.state.profile.set({ track: t }); return ZQ.prereq.levelLocked('brainteasers', 3); }, t);
            if (!r) fails.push(`${t}: brainteasers L3 should still lock while contests/L2 is unmet`);
          }
          await importDoc();
        }
        /* 7c. A started level (one lesson finished) keeps its other lessons open, and does not count as met */
        const sl = await evalOnly(() => {
          const L = ZQ.content.allCourses().flatMap(c => (c.levels || []).map(lv => ({ c: c.id, lv }))).find(({ c, lv }) => (lv.lessons || []).filter(id => ZQ.content.exists(c, id) !== false).length >= 2 && ZQ.prereq.levelLocked(c, lv.n));
          return L ? { c: L.c, n: L.lv.n, ids: L.lv.lessons.filter(id => ZQ.content.exists(L.c, id) !== false) } : null;
        });
        if (!sl) console.log('     gating: no locked level with two written lessons; the started-level check is skipped');
        else {
          const sr = await evalOnly((m) => {
            const d = JSON.parse(ZQ.state.export());
            d.lessons = { [`${m.c}/${m.ids[0]}`]: { attempts: 1, done: true, firstTry: null, xp: 0, bestQuiz: null, mastered: false, perfect: false, completedAt: Date.now(), secondsSpent: 0, position: null, positionAt: null } };
            d.prereq = { met: {}, testouts: {}, opened: {}, grandfathered: true }; d.reviews = {}; d.exams = {};
            ZQ.state.import(d); ZQ.prereq.sync();
            return { open: m.ids.map(id => !ZQ.prereq.lessonLocked(m.c, id)), met: ZQ.prereq.levelMet(m.c, m.n), started: !!ZQ.state.prereq.get().started[`${m.c}/L${m.n}`] };
          }, sl);
          if (!sr.started || !sr.open.every(Boolean) || sr.met) fails.push(`${sl.c}/L${sl.n}: a level with one finished lesson should stay open and not count as met (${JSON.stringify(sr)})`);
          await importDoc();
        }
        /* 7d. Direct and indirect grouping does not depend on list order; the card's closure equals one computed here from course.json */
        const ord = await evalOnly(([c, l]) => {
          const m = ZQ.prereq.missingFor(c, l), d = m.direct[0], e = d && d.refs.map(r => ZQ.prereq.missingRefs([r]).direct[0]).find(Boolean);
          if (!d || !e) return null;
          const a = ZQ.prereq.missingRefs([d.ref, e.ref]), b = ZQ.prereq.missingRefs([e.ref, d.ref]);
          return { a: a.direct.map(n => n.ref).sort(), b: b.direct.map(n => n.ref).sort(), want: [d.ref, e.ref].sort() };
        }, [lc, ll]);
        if (ord && (JSON.stringify(ord.a) !== JSON.stringify(ord.want) || JSON.stringify(ord.b) !== JSON.stringify(ord.want))) fails.push(`missingRefs groups by list order: ${JSON.stringify(ord)}`);
        {
          const closure = new Set(), cache = {}, courseDoc = (c) => (cache[c] = cache[c] || readJSON(path.join(CONTENT, 'courses', c, 'course.json')));
          const { refsOf } = (await import('node:module')).createRequire(import.meta.url)('../js/prereq.js');   // the one requires normaliser (ENGINE-BACKLOG 551): gating strings, objects allowed
          const refsOfLevel = (c, n) => { const lvs = courseDoc(c).levels, lv = lvs.find(x => x.n === n), i = lvs.indexOf(lv); return Array.isArray(lv.requires) ? refsOf(lv.requires) : i > 0 ? [`${c}/L${lvs[i - 1].n}`] : []; };
          const walk = (refs) => refs.forEach(r => {
            const m = /^([^/]+)\/(.+)$/.exec(r), c = m[1];
            const n = /^L\d+$/.test(m[2]) ? +m[2].slice(1) : courseDoc(c).levels.find(x => (x.lessons || []).includes(m[2])).n;
            const k = `${c}/L${n}`;
            if (closure.has(k)) return;
            closure.add(k); walk(refsOfLevel(c, n));
          });
          const lcd = courseDoc(lc), llv = lcd.levels.find(x => (x.lessons || []).includes(ll));
          walk((lcd.lessonRequires && lcd.lessonRequires[ll] && refsOf(lcd.lessonRequires[ll])) || refsOfLevel(lc, llv.n));
          const got = await evalOnly(([c, l]) => { const m = ZQ.prereq.missingFor(c, l); return m.direct.concat(m.indirect).map(n => `${n.course}/L${n.n}`); }, [lc, ll]);
          if (JSON.stringify([...closure].sort()) !== JSON.stringify([...new Set(got)].sort())) fails.push(`${locked3}: the card lists ${new Set(got).size} levels, the closure computed from course.json has ${closure.size}`);
        }
        /* 7d2. Route limitation (ENGINE-BACKLOG 551): the gating closure of a course (gate: false left out, own course excluded) reaches courses with a level that has no
           written lesson; the engine's list equals one computed here from course.json and the lesson files, and Learn shows "Route limited:" on such a course's card */
        {
          const cache = {}, courseDoc = (c) => (cache[c] = cache[c] || (fs.existsSync(path.join(CONTENT, 'courses', c, 'course.json')) ? readJSON(path.join(CONTENT, 'courses', c, 'course.json')) : null));
          const { refsOf } = (await import('node:module')).createRequire(import.meta.url)('../js/prereq.js');
          const written = (c, lv) => (lv.lessons || []).some(id => fs.existsSync(path.join(CONTENT, 'courses', c, id + '.json')));
          const levelRefs = (c, lv, i, lvs) => (Array.isArray(lv.requires) ? refsOf(lv.requires) : i > 0 ? [`${c}/L${lvs[i - 1].n}`] : []).concat((lv.lessons || []).flatMap(l => (courseDoc(c).lessonRequires && courseDoc(c).lessonRequires[l]) ? refsOf(courseDoc(c).lessonRequires[l]) : []));
          const expect = (self) => {
            const seen = new Set(), bad = new Set();
            const visit = (ref) => {
              const m = /^([^/]+)\/(.+)$/.exec(ref), c = m && m[1], d = c && courseDoc(c);
              if (!d) return;
              const lvs = d.levels || [], i = lvs.findIndex(x => /^L\d+$/.test(m[2]) ? x.n === +m[2].slice(1) : (x.lessons || []).includes(m[2]));
              if (i < 0 || seen.has(`${c}/${lvs[i].n}`)) return;
              seen.add(`${c}/${lvs[i].n}`);
              if (c !== self && !written(c, lvs[i])) bad.add(c);
              levelRefs(c, lvs[i], i, lvs).forEach(visit);
            };
            const sd = courseDoc(self);
            (sd.levels || []).forEach((lv, i, lvs) => levelRefs(self, lv, i, lvs).forEach(visit));
            return [...bad].sort();
          };
          const ids = cur.stages.flatMap(st => st.topics.flatMap(t => t.courses || [])).filter(c => courseDoc(c));
          const got = await evalOnly((cs) => Object.fromEntries(cs.map(c => [c, ZQ.prereq.routeLimitsForCourse(c).map(x => x.course).sort()])), ids);
          const diff = ids.filter(c => JSON.stringify(got[c]) !== JSON.stringify(expect(c)));
          if (diff.length) fails.push(`route limitation differs from course.json for ${diff.slice(0, 5).join(', ')}${diff.length > 5 ? ` and ${diff.length - 5} more` : ''} (engine ${JSON.stringify(got[diff[0]])}, files ${JSON.stringify(expect(diff[0]))})`);
          const lim = ids.includes('pdes') && got.pdes.length ? 'pdes' : ids.find(c => got[c].length);
          if (lim) {
            await route('learn');
            const stg = cur.stages.find(st => st.topics.some(t => (t.courses || []).includes(lim)));
            await evalOnly((n) => { const b = (sel) => document.querySelector(sel); if (b('.zl-view [data-view="courses"]')) b('.zl-view [data-view="courses"]').click(); if (b('.zl-tab[data-tab="all"]')) b('.zl-tab[data-tab="all"]').click(); if (b(`.zl-stages [data-stage="${n}"]`)) b(`.zl-stages [data-stage="${n}"]`).click(); }, stg.id);
            await page.waitForTimeout(400);
            const card = await evalOnly((c) => { const el = document.querySelector(`.zl-card[data-course="${c}"] .zl-route`); return el ? el.textContent : null; }, lim);
            if (card === null || !/^Route limited: .+ unwritten$/.test(card)) fails.push(`Learn: the ${lim} card should show "Route limited: <course> unwritten" (got ${JSON.stringify(card)})`);
          }
        }
        /* 7e. A test-out remembers the items it showed, across attempts */
        const sn = await evalOnly(() => { const k = 'gating-probe/L1'; ZQ.state.prereq.testout({ key: k, score: 0, items: 2, passed: false, seen: ['a', 'b'] }); ZQ.state.prereq.testout({ key: k, score: 0, items: 2, passed: false, seen: ['b', 'c'] }); return ZQ.state.prereq.get().testouts[k].seen; });
        if (JSON.stringify(sn) !== JSON.stringify(['a', 'b', 'c'])) fails.push(`a test-out should remember the items shown on every attempt (got ${JSON.stringify(sn)})`);
        await importDoc();
        /* 7f. A top-level requires on any exam file (here a stand-in topic exam) shows the locked card */
        await evalOnly(([c, l]) => {
          const ref = ZQ.prereq.missingFor(c, l).direct[0].ref, real = ZQ.content.exam;
          window.__realExam = real;
          ZQ.content.exam = (id) => (id === 'topic-gating-probe' ? Promise.resolve({ id, name: 'Gating probe', requires: [ref], items: [] }) : real.call(ZQ.content, id));
        }, [lc, ll]);
        await route('exam/topic-gating-probe');
        const ex = await evalOnly(() => ({ card: !!document.querySelector('.lk'), title: (document.querySelector('.lk h1') || {}).textContent || '' }));
        await evalOnly(() => { ZQ.content.exam = window.__realExam; delete window.__realExam; });
        if (!ex.card || !/is locked/.test(ex.title)) fails.push(`#exam/topic-gating-probe: an exam file with requires should show the locked card (card ${ex.card}, title "${ex.title}")`);
        await importDoc();
        /* 7g. ENGINE-BACKLOG 1403: Learn and Review list the AI strand's topics under an "AI strand" heading after the stage's others, and the strand switch removes heading and topics */
        {
          const aiSt = await evalOnly(() => { const st = ZQ.content.allStages().find(x => x.topics.some(t => ZQ.content.topicStrand(t) === 'ai')); return st ? st.id : null; });
          if (aiSt != null) {
            const learnProbe = async () => {
              await route('learn');
              return evalOnly((n) => {
                const b = (sel) => document.querySelector(sel);
                if (b('.zl-view [data-view="courses"]')) b('.zl-view [data-view="courses"]').click();
                if (b('.zl-tab[data-tab="all"]')) b('.zl-tab[data-tab="all"]').click();
                if (b(`.zl-stages [data-stage="${n}"]`)) b(`.zl-stages [data-stage="${n}"]`).click();
                return new Promise(res => setTimeout(() => {
                  const kids = [...document.querySelectorAll('.zl-topics > *')], h = kids.findIndex(e => e.matches('[data-strand-h="ai"]'));
                  res({ h, n: kids.length, after: h < 0 ? 0 : kids.slice(h + 1).filter(e => e.matches('.zl-topic')).length, before: (h < 0 ? kids : kids.slice(0, h)).filter(e => e.matches('.zl-topic')).length, text: h < 0 ? '' : kids[h].textContent });
                }, 600));
              }, aiSt);
            };
            const reviewProbe = async () => { await route('review'); await page.waitForTimeout(800); return evalOnly(() => ({ h: document.querySelectorAll('[data-exams] [data-strand-h="ai"]').length, rows: document.querySelectorAll('[data-exams] [data-strand-h="ai"] + .rv-exs .rv-ex').length })); };
            await evalOnly(() => ZQ.state.settings.set({ aiStrand: true, quantOnly: false }));
            const on = await learnProbe(), rOn = await reviewProbe();
            if (on.h < 0 || on.after < 1 || on.before < 0 || !/AI strand/.test(on.text)) fails.push(`Learn: stage ${aiSt} should list its AI topics after an "AI strand" heading (heading at ${on.h} of ${on.n}, ${on.after} AI sections after it)`);
            if (rOn.h !== 1 || rOn.rows < 1) fails.push(`Review: the AI topic exams should sit under one "AI strand" heading (headings ${rOn.h}, rows ${rOn.rows})`);
            await evalOnly(() => ZQ.state.settings.set({ aiStrand: false }));
            const off = await learnProbe(), rOff = await reviewProbe();
            if (off.h >= 0) fails.push('Learn: the AI strand heading should disappear with the strand switch off');
            if (rOff.h) fails.push('Review: the AI strand heading should disappear with the strand switch off');
            await evalOnly(() => ZQ.state.settings.set({ aiStrand: true }));
          }
        }
        console.log(`${fails.length ? 'FAIL' : 'ok  '} gating  Stage 0 open, ${locked3} locked with its card${ANY_EXTRA ? ' at ' + [DESKTOP, ...EXTRA].map(v => v.w).join(', ') + ' px' : ''}, Strict, Open anyway, test-out, old save, Refresh chip, met level open, started level, exam requires, ${((Date.now() - t0) / 1000).toFixed(1)} s`);
      } catch (e) {
        fails.push('threw: ' + String(e.message || e).split('\n')[0]);
        console.log('FAIL gating  threw');
      } finally {
        if (saved) { try { await evalOnly((d) => ZQ.state.import(d), saved); } catch { /* the run ends anyway */ } }
      }
      fails.forEach(f => failures.push(`gating: ${f}`));
    };

    /* ---------- Result provenance (PLAN 2c item 3, N01): part of --routes-only ----------
       (a) a homework of only longform items, all ticked in full, moves no prerequisite and no mastery-map cell (skills elo, mp, seen, correct) and
       the You screen shows it under Self-marked; (b) an old save without `how`, `passedAuto` or `selfMarked` imports and migrates as AUTHORING.md
       says: a met record is kept, an old exam pass cannot meet a level; (c) a topic exam passed only on self rows does not meet its levels,
       and the same pass on auto rows does. */
    const provenanceChecks = async () => {
      where = '#you (self-marked)';
      const fails = [], t0 = Date.now();
      let saved = null;
      try {
        saved = await page.evaluate(() => ZQ.state.export());
        const base = (p) => page.evaluate((patch) => {
          const d = JSON.parse(ZQ.state.export());
          d.lessons = {}; d.reviews = {}; d.homework = {}; d.exams = {}; d.redo = []; d.skills = {}; delete d.selfMarked;
          d.prereq = { met: {}, testouts: {}, opened: {}, started: {}, grandfathered: true };
          d.settings.strictPrereqs = true; d.flags.setupDone = true;
          return ZQ.state.import(Object.assign(d, patch || {})).ok;
        }, p);
        /* a homework with a longform item, and the course that holds it */
        const hw = await page.evaluate(async () => {
          for (const c of ZQ.content.courses()) {
            for (const lv of (c.levels || [])) {
              if (!lv.homework) continue;
              const D = await ZQ.content.homework(c.id, lv.homework).catch(() => null);
              const long = D && Array.isArray(D.items) ? D.items.filter(it => ZQ.state.provenance(it) === 'self') : [];
              if (long.length) return { cid: c.id, n: lv.n, id: lv.homework, items: long.map(it => ({ id: it.id, difficulty: it.difficulty || 3, skills: it.skills || [] })) };
            }
          }
          return null;
        });
        if (!hw) { console.log('skip provenance  no homework with a longform item'); return; }
        /* (a) */
        if (!(await base())) throw new Error('could not import a fresh profile');
        await page.evaluate(() => ZQ.prereq.sync());
        const before = await page.evaluate(() => ({ met: JSON.stringify(ZQ.state.prereq.get().met), skills: JSON.stringify(ZQ.state.skills), mp: ZQ.state.summary().mp }));
        await page.evaluate((h) => {
          ZQ.state.homeworkAssigned({ course: h.cid, level: h.n });
          ZQ.state.homeworkSubmitted({ course: h.cid, level: h.n, id: h.id, items: h.items.length, selfMarks: {}, results: h.items.map(it => ({ id: it.id, ok: true, difficulty: it.difficulty, skills: it.skills, how: ZQ.state.provenance({ kind: 'longform' }), ref: { course: h.cid, lesson: h.id, item: it.id } })) });
          ZQ.prereq.sync();
        }, hw);
        const after = await page.evaluate(() => ({ met: JSON.stringify(ZQ.state.prereq.get().met), skills: JSON.stringify(ZQ.state.skills), mp: ZQ.state.summary().mp, self: JSON.stringify(ZQ.state.selfMarked) }));
        if (after.met !== before.met) fails.push('a longform-only homework changed the prerequisite met records');
        if (after.skills !== before.skills) fails.push('a longform-only homework changed a mastery-map skill record (elo, mp, seen or correct)');
        if (after.mp !== before.mp) fails.push(`a longform-only homework added mastery points (${before.mp} to ${after.mp})`);
        const skillIds = [...new Set(hw.items.flatMap(it => it.skills))];
        if (skillIds.length && !skillIds.every(k => JSON.parse(after.self)[k])) fails.push('the self-marked skills are not stored in state.selfMarked');
        await go('today'); await go('you'); await page.waitForTimeout(400);
        const you = await page.evaluate(() => { const c = document.querySelector('[data-card="selfmarked"]'); return { shown: !!c && !c.hidden, text: c ? c.innerText : '', cells: document.querySelectorAll('.yu-cell:not(.b0)').length }; });
        if (skillIds.length && (!you.shown || !/Self-marked/.test(you.text))) fails.push('the You screen does not show the Self-marked block');
        if (you.cells) fails.push(`${you.cells} mastery-map cell(s) are shaded after a longform-only homework`);
        /* (b) an old save: no how, no passedAuto, no selfMarked */
        const key = `${hw.cid}/L${hw.n}`;
        const old = await page.evaluate(([h, k]) => {
          const d = JSON.parse(ZQ.state.export());
          d.lessons = {}; d.homework = {}; delete d.selfMarked; d.redo = [];
          d.skills = { 'old-skill': { mp: 4, elo: 1040, seen: 3, correct: 2, lastAt: 1 } };
          d.reviews = { [`${h.cid}/old-review`]: { score: 8, items: 10, at: 1, passed: true } };
          d.exams = { 'topic-9.9': { attempts: [{ at: 1, score: 9, items: 10, passed: true, bySkill: {} }] } };
          d.prereq = { met: { [k]: { at: 1, how: 'derived' } }, testouts: {}, opened: {}, started: {}, grandfathered: true };
          const r = ZQ.state.import(JSON.stringify(d));
          return { ok: r.ok, self: JSON.stringify(ZQ.state.selfMarked), skills: JSON.stringify(ZQ.state.skills['old-skill']), kept: ZQ.prereq.levelMet(h.cid, h.n), attempt: ZQ.state.exams['topic-9.9'].attempts[0].passedAuto, review: ZQ.state.reviews[`${h.cid}/old-review`].passedAuto };
        }, [hw, key]);
        if (!old.ok) fails.push('an old save without provenance fields did not import');
        if (old.self !== '{}') fails.push(`an old save should migrate to an empty selfMarked, got ${old.self}`);
        if (old.skills !== JSON.stringify({ mp: 4, elo: 1040, seen: 3, correct: 2, lastAt: 1 })) fails.push('an old skills record was altered by the import');
        if (!old.kept) fails.push('an existing met record was lost on import');
        if (old.attempt !== undefined || old.review !== undefined) fails.push('the import invented a passedAuto on an old record');
        /* (c) a topic exam passed on self rows only */
        const topic = await page.evaluate(() => { for (const s of ZQ.content.allStages()) for (const t of s.topics) { const c = (t.courses || []).find(id => (ZQ.content.course(id) || {}).levels && ZQ.content.course(id).levels.length); if (c) return { id: t.id, cid: c, n: ZQ.content.course(c).levels[0].n }; } return null; });
        if (!topic) fails.push('no topic with a course to test the exam rule on');
        else {
          await base();
          /* PLAN 2c item 4 (rule 4): the pass meets a level only when its auto rows cover the level's essential skills (the review's item skills) at the floor, so the rows carry them */
          const rule = (passedAuto) => page.evaluate(async (t) => {
            const lv0 = ZQ.content.course(t.t.cid).levels.find(l => l.n === t.t.n), RV = await ZQ.content.review(t.t.cid, lv0.review);
            const ess = [...new Set(((RV && RV.items) || []).flatMap(it => it.skills || []))];
            const rows = [...ess.map((sk, i) => ({ id: 'a' + i, ok: !!t.pa, how: 'auto', skills: [sk] })), { id: 'b', ok: true, how: 'self', skills: [] }, { id: 'c', ok: true, how: 'self', skills: [] }];
            const x = { id: 'topic-' + t.t.id, score: 2, items: rows.length, passed: true, results: rows };
            ZQ.state.examFinished(Object.assign(x, { passedAuto: t.pa }));
            ZQ.prereq.sync();
            const a = ZQ.state.exams[x.id].attempts.slice(-1)[0];
            return { met: ZQ.prereq.levelMet(t.t.cid, t.t.n), passedAuto: a.passedAuto, passed: a.passed };
          }, { t: topic, pa: passedAuto });
          const self = await rule(false);
          if (self.met) fails.push(`a topic exam passed only on self rows met ${topic.cid} level ${topic.n}`);
          await base();
          const auto = await rule(true);
          if (!auto.met && auto.passedAuto !== true) fails.push('a recorded passedAuto of true was not stored');
          else if (!auto.met) fails.push(`a topic exam passed on auto rows did not meet ${topic.cid} level ${topic.n}`);
        }
        /* (d) an old passed attempt with no passedAuto: fully auto on an exam with no self item (topic-1.5), not counted on one with longform (topic-1.1).
           Under rule 4 it holds no per-skill record, so even where it counts as a pass (topicPassed) it meets no level. */
        for (const [tid, want] of [['1.5', true], ['1.1', false]]) {
          await base();
          const got = await page.evaluate((t) => {
            const T = ZQ.content.topic(t), c = (T.courses || []).find(id => (ZQ.content.course(id) || {}).levels && ZQ.content.course(id).levels.length);
            if (!c) return null;
            const d = JSON.parse(ZQ.state.export());
            d.exams = { ['topic-' + t]: { attempts: [{ at: 1, score: 9, items: 10, passed: true, bySkill: {} }] } };
            ZQ.state.import(JSON.stringify(d)); ZQ.prereq.sync();
            return { met: ZQ.prereq.levelMet(c, ZQ.content.course(c).levels[0].n), passed: ZQ.content.topicPassed(t) };
          }, tid);
          if (!got) fails.push(`topic ${tid} has no course with levels to test an old attempt`);
          else if (got.met !== false || got.passed !== want) fails.push(`an old passed attempt with no passedAuto on topic-${tid} should ${want ? '' : 'not '}count as a pass and meet no level (met ${got.met}, topicPassed ${got.passed})`);
        }
        console.log(`${fails.length ? 'FAIL' : 'ok  '} provenance  ${hw.id}: longform-only homework moves no met record or map cell, shown as Self-marked; old save migrates; self-only exam pass meets nothing, ${((Date.now() - t0) / 1000).toFixed(1)} s`);
      } catch (e) {
        fails.push('threw: ' + String(e.message || e).split('\n')[0]);
        console.log('FAIL provenance  threw');
      } finally {
        if (saved) { try { await page.evaluate((d) => ZQ.state.import(d), saved); } catch { /* the run ends anyway */ } }
      }
      fails.forEach(f => failures.push(`provenance: ${f}`));
    };

    /* ---------- Capstone card and role verdicts (PLAN 2c item 8, F06, ENGINE-BACKLOG 564, 566): part of --routes-only ----------
       A fresh profile: no role is ready (ZQ.content.readiness.roleState), Today never says "ready" as a role verdict, and the You screen draws the Capstone card
       with one read-only block per role, the learner's own role first, no sideways scroll, and a note that the reviewer fills content/capstones.json. */
    const capstoneChecks = async () => {
      where = '#you (capstone)';
      const fails = [];
      let saved = null;
      try {
        saved = await page.evaluate(() => ZQ.state.export());
        await page.evaluate(() => {
          const d = JSON.parse(ZQ.state.export());
          d.lessons = {}; d.reviews = {}; d.homework = {}; d.exams = {}; d.redo = []; d.skills = {}; d.flags.setupDone = true;
          d.prereq = { met: {}, testouts: {}, opened: {}, started: {}, grandfathered: true };
          d.profile = Object.assign(d.profile || {}, { track: 'Researcher' });
          ZQ.state.import(d); ZQ.prereq.sync(); ZQ.content._setCapstones([]);
        });
        const roles = await page.evaluate(() => ['trader', 'researcher', 'developer', 'strats', 'strats-deriv'].map(r => ({ r, ready: ZQ.content.readiness.roleState(r).ready, v: ZQ.content.readiness.verdict(r) })));
        roles.filter(x => x.ready || /^ready/i.test(x.v)).forEach(x => fails.push(`a fresh profile shows ${x.r} as ready`));
        await go('today'); await page.waitForTimeout(400);
        const today = await page.evaluate(() => (document.querySelector('.screen-today') || document.body).innerText);
        if (/\bready\b/i.test(today)) fails.push(`Today says "ready" for a fresh profile: ${(today.match(/.{0,30}\bready\b.{0,20}/i) || [''])[0].replace(/\s+/g, ' ')}`);
        await go('you'); await page.waitForTimeout(400);
        const you = await page.evaluate(() => { const c = document.querySelector('[data-card="capstone"]'); return { has: !!c, text: c ? c.innerText : '', roles: c ? [...c.querySelectorAll('.yu-cp')].map(n => n.dataset.role) : [], aiText: c && c.querySelector('.yu-cp-ai') ? c.querySelector('.yu-cp-ai').innerText : null, wide: document.documentElement.scrollWidth > window.innerWidth + 1, vw: window.innerWidth }; });
        if (!you.has) fails.push('the You screen has no Capstone card');
        else {
          if (you.roles.join(',') !== 'researcher,trader,developer,strats,strats-deriv,ml-research') fails.push(`capstone roles in order ${you.roles.join(',')}, expected the learner's role first, then the AI record last`);
          if (!you.aiText || !/AI strand/.test(you.aiText) || !/optional/.test(you.aiText) || !/Not done/.test(you.aiText)) fails.push(`the ml-research record is not labelled "AI strand", "optional" and "Not done": ${you.aiText}`);
          await page.evaluate(() => { ZQ.state.settings.set({ aiStrand: false }); }); await go('today'); await go('you'); await page.waitForTimeout(300);
          const off = await page.evaluate(() => [...document.querySelectorAll('[data-card="capstone"] .yu-cp')].map(n => n.dataset.role));
          await page.evaluate(() => { ZQ.state.settings.set({ aiStrand: true }); });
          if (off.join(',') !== 'researcher,trader,developer,strats,strats-deriv') fails.push(`with the AI strand off the capstone roles are ${off.join(',')}, expected the five quant roles only`);
          if (!/content\/capstones\.json/.test(you.text)) fails.push('the Capstone card does not say the reviewer fills content/capstones.json');
          if (/\bready\b/i.test(you.text.replace(/A role is ready only[^.]*\./i, ''))) fails.push('the Capstone card shows "ready" as a verdict');
          if (you.wide) fails.push(`the You screen scrolls sideways with the Capstone card at ${you.vw} px`);
        }
        console.log(`${fails.length ? 'FAIL' : 'ok  '} capstone  fresh profile: no role ready, Today clear of "ready", You card for ${you.roles.length} roles, no sideways scroll`);
      } catch (e) {
        fails.push('threw: ' + String(e.message || e).split('\n')[0]);
        console.log('FAIL capstone  threw');
      } finally {
        if (saved) { try { await page.evaluate((d) => ZQ.state.import(d), saved); } catch { /* the run ends anyway */ } }
      }
      fails.forEach(f => failures.push(`capstone: ${f}`));
    };

    /* Every other route once */
    if (bankSel.length) await bankPlay(bankSel);
    /* ENGINE-BACKLOG 828: the weekly mixed review on Today. A fresh profile with six levels met (six courses): nothing is due on the first day; with the
       state clock moved eight days on, the card appears in Due, above the fluency practice rows; "Not today" keeps it due; the review is played right
       through (twenty items, at most four from one course), recorded, and the card clears; it is due again seven days after that. */
    /* ---------- AI figures (ENGINE-BACKLOG 1438): the Today card and the figures round, beside the quant warm-up; part of --routes-only ----------
       content/warmup-ai.json is written by a content agent, so this check injects a config through the test hook (ZQ.content._setWarmupAi): every kind of
       tools/fixtures/mini-app/content/warmup-ai.json tied to the first lesson of the first AI course, with 6-second rounds. With the strand and aiToday on:
       a locked line and no button until that lesson is finished, then the card with a button; the round answers a demo (not saved) and a full round (saved
       to state.warmupAi, minutes to mental with source warmup-ai, state.warmup untouched); no stage line or target; no sideways scroll at any viewport.
       With aiToday off: no card. The quant warm-up's demo round runs too, unchanged (target line, nothing saved). */
    const figuresChecks = async () => {
      where = '#warmup-ai';
      const fails = [];
      let saved = null;
      try {
        saved = await page.evaluate(() => ZQ.state.export());
        await freshSetup();
        const info = await page.evaluate(() => { const c = ZQ.content.allCourses().find(x => x.strand === 'ai'); return c ? { course: c.id, lesson: ((c.levels || [])[0] || {}).lessons[0] } : null; });
        if (!info) { fails.push('no AI-strand course to tie the figures to'); throw new Error('no ai course'); }
        const fixture = readJSON(path.join(APP, 'tools', 'fixtures', 'mini-app', 'content', 'warmup-ai.json'));
        fixture.kinds.forEach(k => { k.lesson = `${info.course}/${info.lesson}`; });
        fixture.seconds = 6; fixture.demoSeconds = 5;
        await page.evaluate((d) => { ZQ.content._setWarmupAi(d); ZQ.state.settings.set({ aiStrand: true, aiToday: false }); ZQ.state.flags.set({ setupDone: true }); }, fixture);
        const card = () => page.evaluate(() => { const c = document.querySelector('[data-part="figs"]'); return c ? { text: c.innerText.replace(/\s+/g, ' '), button: !!c.querySelector('[data-go="warmup-ai"]') } : null; });
        const today = async () => { await page.evaluate(() => { delete window.ZQ.test; }); await go('review'); await go('today'); await page.waitForTimeout(250); };
        const wideNow = () => page.evaluate(WIDE_PROBE);
        const wideAt = async (what) => { const why = await wideNow(); if (why) fails.push(`${what} at ${(await page.viewportSize()).width} px: ${why}`); };
        const text = () => page.evaluate(() => (document.querySelector('#app') || {}).innerText || '');
        /* ENGINE-BACKLOG 1441: the widest prompt of every entry, measured. Every entry of the fixture and of content/warmup-ai.json (when present) is drawn
           WIDE_SEEDS times with ZQ.figures.draw; each distinct tex is set into the real ready-screen cell (or the drill's problem box) and the widest kept,
           by the width the browser lays out, not by string length. That tex then goes into a row of its own (or the box) and is checked: the text stays
           inside its cell and its row, clear of the words beside it, and nothing makes the page scroll sideways. A failure names the entry, the tex and the viewport. */
        const WIDE_SEEDS = 300;
        const contentFile = path.join(APP, 'content', 'warmup-ai.json');
        const entries = [...fixture.kinds.map(e => ({ label: `fixture ${e.id}`, e })),
          ...(fs.existsSync(contentFile) ? (readJSON(contentFile).kinds || []).map(e => ({ label: `content ${e.id}`, e })) : [])];
        const widestOf = (mode) => page.evaluate(({ entries, mode, seeds }) => {
          const host = document.querySelector(mode === 'cell' ? '.zw-kinds li .zw-ex' : '.zw-prob');
          return entries.map(({ label, e }) => {
            const rng = ZQ.figures.rng(11), seen = new Set(); let best = null;
            for (let i = 0; i < seeds; i++) {
              let p; try { p = ZQ.figures.draw(e, rng); } catch (x) { return { label, error: String(x.message || x) }; }
              if (seen.has(p.tex)) continue;
              seen.add(p.tex);
              host.innerHTML = ZQ.tex(p.tex);
              const w = Math.max(host.scrollWidth, ...[...host.querySelectorAll('.katex')].filter(k => !k.parentElement.closest('.katex')).map(k => k.getBoundingClientRect().width));
              if (!best || w > best.w) best = { w, tex: p.tex, plain: p.plain };
            }
            return { label, ...best };
          });
        }, { entries, mode, seeds: WIDE_SEEDS });
        const widestCells = async (at) => {
          const wide = await widestOf('cell');
          const bad = await page.evaluate((wide) => {
            const ul = document.querySelector('.zw-kinds'), proto = ul.querySelector('li'), out = [];
            ul.innerHTML = '';
            wide.forEach(w => { if (w.error) return; const li = proto.cloneNode(true); li.querySelector('.zw-ex').innerHTML = ZQ.tex(w.tex); li.querySelector('.t-body').textContent = w.plain; ul.appendChild(li); });
            const rows = [...ul.querySelectorAll('li')]; let k = 0;
            wide.forEach(w => {
              if (w.error) { out.push(`${w.label}: could not be drawn (${w.error})`); return; }
              const li = rows[k++], ex = li.querySelector('.zw-ex'), words = li.querySelector('.t-body');
              const a = ex.getBoundingClientRect(), b = words.getBoundingClientRect(), l = li.getBoundingClientRect();
              const kt = [...ex.querySelectorAll('.katex')].filter(x => !x.parentElement.closest('.katex')).map(x => x.getBoundingClientRect());
              const inkR = Math.max(a.right, ...kt.map(r => r.right));
              let why = '';
              if (ex.scrollWidth > ex.clientWidth + 3 || inkR > a.right + 3) why = `runs out of its cell (${Math.round(Math.max(ex.scrollWidth, inkR - a.left))} px of ${Math.round(a.width)} px)`;
              else if (inkR > l.right) why = 'runs out of its row';
              else if (a.right > b.left + 1 && a.bottom > b.top + 1 && a.top < b.bottom - 1) why = 'overlaps the words beside it';
              if (why) out.push(`${w.label} "${w.tex}" ${why}`);
            });
            return out;
          }, wide);
          bad.forEach(b => fails.push(`the ready screen at ${at}: ${b}`));
          await wideAt(`the ready screen with every entry's widest prompt`);
        };
        const widestProblems = async (at) => {
          const wide = await widestOf('prob');
          for (const w of wide) {
            if (w.error) { fails.push(`the round at ${at}: ${w.label} could not be drawn (${w.error})`); continue; }
            const r = await page.evaluate((tex) => {
              const box = document.querySelector('.zw-prob'); box.innerHTML = ZQ.tex(tex);
              const vw = window.innerWidth, k = [...box.querySelectorAll('.katex')].filter(x => !x.parentElement.closest('.katex')).map(x => x.getBoundingClientRect());
              const l = Math.min(box.getBoundingClientRect().left, ...k.map(x => x.left)), rr = Math.max(...k.map(x => x.right));
              return box.scrollWidth > box.clientWidth + 3 ? 'runs out of the problem box' : (rr > vw + 1 || l < -1) ? 'runs past the window' : '';
            }, w.tex);
            const probe = await wideNow();
            if (r || probe) fails.push(`the round at ${at}: ${w.label} "${w.tex}" ${r || probe}`);
          }
        };
        /* one pass: everything that depends on the viewport */
        const pass = async (vp) => {
          const at = vp === DESKTOP ? 'desktop' : `${vp.w} px`;
          if (vp !== DESKTOP) await setVp(vp, 250);
          await page.evaluate(() => { ZQ.state.settings.set({ aiToday: false }); ZQ.state.reset(); ZQ.state.flags.set({ setupDone: true }); ZQ.state.settings.set({ aiToday: false }); });
          await today();
          if (await card()) fails.push(`${at}: the AI figures card is on Today with aiToday off`);
          await page.evaluate(() => ZQ.state.settings.set({ aiToday: true }));
          await today();
          let c = await card();
          if (!c) fails.push(`${at}: no AI figures card with aiToday on`);
          else {
            if (!/Finish .+ to unlock the first figures/.test(c.text) || c.button) fails.push(`${at}: the locked card should name the first lesson and have no button: ${c.text}`);
            await shot('figures-today-locked'); await wideAt('Today with the locked AI figures card');
          }
          await page.evaluate((i) => ZQ.state.lessonFinished({ course: i.course, lesson: i.lesson }), info);
          await today();
          c = await card();
          if (!c || !c.button || !/No rounds yet/.test(c.text)) fails.push(`${at}: after the lesson the card should show "No rounds yet" and a start button: ${c && c.text}`);
          await shot('figures-today'); await wideAt('Today with the AI figures card');
          const arithBefore = await page.evaluate(() => ZQ.state.warmup.list().length);
          /* the round: ready, demo, full */
          await page.click('[data-part="figs"] [data-go="warmup-ai"]');
          await page.waitForSelector('[data-start]', { timeout: opt.timeout });
          let t = await text();
          if (!/AI figures/.test(t) || /Stage [03]/.test(t)) fails.push(`${at}: the figures ready screen should be titled AI figures with no stage line: ${t.replace(/\s+/g, ' ').slice(0, 160)}`);
          const nEx = await page.evaluate(() => document.querySelectorAll('.zw-kinds li').length);
          if (nEx !== fixture.kinds.length) fails.push(`${at}: the ready screen lists ${nEx} example figures, expected ${fixture.kinds.length}`);
          await shot('figures-ready'); await wideAt('the AI figures ready screen');
          await widestCells(at);
          /* the round's problem box needs a round that outlasts the probe: a long demo, left by going back to Today */
          await page.evaluate((d) => ZQ.content._setWarmupAi({ ...d, demoSeconds: 600 }), fixture);
          await page.click('[data-demo]');
          await page.waitForSelector('[data-answer]', { timeout: opt.timeout });
          await widestProblems(at);
          await page.evaluate((d) => ZQ.content._setWarmupAi(d), fixture);
          await go('today'); await go('warmup-ai');
          await page.waitForSelector('[data-start]', { timeout: opt.timeout });
          const play = async (n, label) => {
            let seenKinds = new Set();
            for (let i = 0; i < n; i++) {
              const cur = await page.evaluate(() => ZQ.test.current());
              if (cur.state !== 'run' || cur.ans == null) { fails.push(`${at}: ${label}: not running at answer ${i + 1} (${cur.state})`); return; }
              if (!/^[^$]*$/.test(cur.tex) || !cur.tex.trim()) fails.push(`${at}: ${label}: an empty or dollar-wrapped problem ${JSON.stringify(cur.tex)}`);
              seenKinds.add(cur.id);
              await page.fill('[data-answer]', String(cur.ans));
              await page.waitForTimeout(40);
              const after = await page.evaluate(() => ZQ.test.current());
              if (after.score !== i + 1) { fails.push(`${at}: ${label}: a right answer ${cur.ans} for ${cur.tex} did not score (${after.score})`); return; }
            }
            return seenKinds;
          };
          await page.click('[data-demo]');
          await page.waitForSelector('[data-answer]', { timeout: opt.timeout });
          await wideAt('the AI figures drill'); await shot('figures-drill');
          await play(3, 'demo');
          await page.waitForSelector('.zw-end', { timeout: 15000 });
          await page.waitForTimeout(900);
          t = await text();
          if (!/Round complete/.test(t) || !/not saved/.test(t)) fails.push(`${at}: the demo end screen should say it is not saved: ${t.replace(/\s+/g, ' ').slice(0, 160)}`);
          if (await page.evaluate(() => ZQ.state.warmupAi.list().length)) fails.push(`${at}: a demo round was saved to state.warmupAi`);
          await page.click('[data-again]');
          await page.waitForSelector('[data-answer]', { timeout: opt.timeout });
          const kinds = await play(2, 'full round');
          await page.waitForSelector('.zw-end', { timeout: 15000 });
          await page.waitForTimeout(900);
          t = await text();
          if (!/Round complete/.test(t) || /Stage 3|Stage 0|dashed line/.test(t)) fails.push(`${at}: the figures end screen has a stage line or target: ${t.replace(/\s+/g, ' ').slice(0, 200)}`);
          if (await page.evaluate(() => !!document.querySelector('.zw-target, .zw-tlabel'))) fails.push(`${at}: the figures chart draws a target line`);
          if (!(await page.evaluate(() => !!document.querySelector('.zw-chart svg')))) fails.push(`${at}: the figures end screen has no chart`);
          await shot('figures-end'); await wideAt('the AI figures end screen');
          const rec = await page.evaluate(() => ({ ai: ZQ.state.warmupAi.list(), arith: ZQ.state.warmup.list().length, mental: ZQ.state.hours.filter(h => h.block === 'mental').map(h => ({ source: h.source, minutes: h.minutes })) }));
          if (rec.ai.length !== 1 || rec.ai[0].score !== 2 || rec.ai[0].seconds !== 6 || !Array.isArray(rec.ai[0].kinds) || !rec.ai[0].kinds.length || !rec.ai[0].kinds.every(k => fixture.kinds.some(e => e.id === k))) fails.push(`${at}: the full round record is ${JSON.stringify(rec.ai)}`);
          if (kinds && rec.ai[0] && [...kinds].some(k => !rec.ai[0].kinds.includes(k))) fails.push(`${at}: the record's kinds ${JSON.stringify(rec.ai[0].kinds)} miss one shown (${[...kinds]})`);
          if (rec.arith !== arithBefore) fails.push(`${at}: an AI round changed state.warmup`);
          if (rec.mental.length !== 1 || rec.mental[0].source !== 'warmup-ai' || Math.abs(rec.mental[0].minutes - 0.1) > 1e-9) fails.push(`${at}: the minutes should be one 'warmup-ai' entry of 0.1 in the mental block: ${JSON.stringify(rec.mental)}`);
          await page.click('[data-done]');
          await page.waitForTimeout(500);
          await today();
          c = await card();
          if (!c || !/Last score/.test(c.text) || !/\b2\b/.test(c.text)) fails.push(`${at}: Today's figures card after a round should show the last score 2: ${c && c.text}`);
          await wideAt('Today with a figures score');
          /* aiToday off again: card gone, route says why */
          await page.evaluate(() => ZQ.state.settings.set({ aiToday: false }));
          await today();
          if (await card()) fails.push(`${at}: the figures card stays on Today after aiToday goes off`);
          await go('warmup-ai'); await page.waitForTimeout(300);
          t = await text();
          if (!/AI strand is on Today/.test(t) || !/Back to Today/.test(t)) fails.push(`${at}: #warmup-ai with aiToday off should say why: ${t.replace(/\s+/g, ' ').slice(0, 160)}`);
          /* the quant warm-up, unchanged: demo round, a target line, nothing saved */
          await go('warmup');
          await page.waitForSelector('[data-demo]', { timeout: opt.timeout });
          t = await text();
          if (!/Mental arithmetic/.test(t) || !/Stage 0 asks for|Stage 3 asks for/.test(t)) fails.push(`${at}: the quant warm-up ready screen changed: ${t.replace(/\s+/g, ' ').slice(0, 160)}`);
          await page.click('[data-demo]');
          await page.waitForSelector('[data-answer]', { timeout: opt.timeout });
          await play(3, 'quant demo');
          await page.waitForSelector('.zw-end', { timeout: 20000 });
          await page.waitForTimeout(900);
          t = await text();
          if (!/Round complete/.test(t) || !/Stage 3 mark of/.test(t)) fails.push(`${at}: the quant warm-up end screen lost its Stage 3 line: ${t.replace(/\s+/g, ' ').slice(0, 200)}`);
          if (!(await page.evaluate(() => !!document.querySelector('.zw-target') && !!document.querySelector('.zw-tlabel')))) fails.push(`${at}: the quant warm-up chart lost its target line`);
          await wideAt('the quant warm-up end screen');
          const after = await page.evaluate(() => ({ arith: ZQ.state.warmup.list().length, ai: ZQ.state.warmupAi.list().length }));
          if (after.arith !== arithBefore || after.ai !== 1) fails.push(`${at}: after the quant demo state.warmup has ${after.arith} (was ${arithBefore}) and warmupAi ${after.ai}`);
          await page.evaluate(() => { delete window.ZQ.test; });
        };
        for (const vp of [DESKTOP, ...EXTRA]) await pass(vp);
        if (EXTRA.length) await setVp(DESKTOP, 150);
        console.log(`${fails.length ? 'FAIL' : 'ok  '} figures  Today card (strand and aiToday on and off), demo and full round, record, minutes, quant warm-up unchanged${EXTRA.length ? ', at every viewport' : ''}`);
      } catch (e) {
        if (!fails.length || !/no ai course/.test(String(e.message))) fails.push('threw: ' + String(e.message || e).split('\n')[0]);
        console.log('FAIL figures  threw');
      } finally {
        try { await page.evaluate(() => { ZQ.content._setWarmupAi(null); }); } catch { /* the run ends anyway */ }
        if (saved) { try { await page.evaluate((d) => ZQ.state.import(d), saved); } catch { /* the run ends anyway */ } }
      }
      fails.forEach(f => failures.push(`figures: ${f}`));
    };

    const cumulativeChecks = async () => {
      where = '#weekly';
      const fails = [];
      const DAYMS = 86400000;
      try {
        await freshSetup();
        const keys = await page.evaluate(() => {
          const out = [], seen = new Set();
          for (const c of ZQ.content.allCourses()) {
            if (seen.has(c.id)) continue;
            const lv = (c.levels || []).find(l => l.review && ZQ.content.exists(c.id, l.review) === true && (l.lessons || []).length && l.lessons.every(id => ZQ.content.exists(c.id, id) === true));
            if (lv) { seen.add(c.id); out.push(`${c.id}/L${lv.n}`); }
            if (out.length === 6) break;
          }
          ZQ.state.prereq.mark(out, 'test');
          return out;
        });
        if (keys.length < 6) fails.push(`only ${keys.length} written levels to meet`);
        const rowIn = () => page.evaluate(() => { const b = document.querySelector('.zt-due [data-go="weekly"]'); return b ? b.innerText.replace(/\s+/g, ' ').trim() : null; });
        const todayAgain = async () => { await page.evaluate(() => { delete window.ZQ.test; }); await go('review'); await go('today'); };
        const wideNow = () => page.evaluate(WIDE_PROBE);
        const overflowAt = async (what) => {
          for (const v of [DESKTOP, ...EXTRA]) { if (v !== DESKTOP) await setVp(v, 250); const why = await wideNow(); if (why) fails.push(`${what} at ${v.w} px: ${why}`); }
          if (EXTRA.length) await setVp(DESKTOP, 150);
        };
        await todayAgain();
        if (await rowIn()) fails.push('the weekly review is on Today on the day the first level was met');
        await page.evaluate((d) => ZQ.state._setClock(() => Date.now() + d), 8 * DAYMS);
        await todayAgain();
        const row = await rowIn();
        if (!row) fails.push('the weekly review is not on Today eight days after the first level was met');
        else if (!/Weekly mixed review/.test(row)) fails.push(`the weekly row reads "${row}"`);
        await shot('weekly-today');
        await overflowAt('Today with the weekly review');
        /* above the optional practice: a fluency set (the fixture, through the test hook) whose lesson is done */
        const fx = readJSON(path.join(APP, 'tools', 'fixtures', 'fluency', 'fluency-l3-opening-brackets.json'));
        await page.evaluate((d) => { ZQ.content._addFluency([{ course: d.course, doc: d }]); if (!(ZQ.state.lesson(d.course, d.lesson) || {}).done) ZQ.state.lessonFinished({ course: d.course, lesson: d.lesson, firstTry: [1, 1], perfect: false, seconds: 60 }); }, fx);
        await todayAgain();
        const order = await page.evaluate(() => { const w = document.querySelector('.zt-due [data-go="weekly"]'), p = document.querySelector('.zt-due [data-fluency-rows]'); return w && p ? !!(w.compareDocumentPosition(p) & Node.DOCUMENT_POSITION_FOLLOWING) : null; });
        if (order === null) fails.push('the weekly row or the practice rows are missing from the Due card');
        else if (!order) fails.push('the weekly review is not above the practice rows');
        await overflowAt('Today with the weekly review and a practice row');
        /* the start card, then "Not today": back on Today, still due, marked postponed */
        await page.evaluate(() => { delete window.ZQ.test; });
        await go('weekly');
        await page.waitForFunction(() => window.ZQ && ZQ.test && ZQ.test.current().kind === 'start', null, { timeout: opt.timeout });
        const intro = await page.evaluate(() => (document.querySelector('.hw-intro') || {}).innerText || '');
        if (!/Weekly mixed review/.test(intro) || !/Twenty questions/.test(intro)) fails.push(`the start card: ${intro.replace(/\s+/g, ' ').slice(0, 140)}`);
        if (await page.evaluate(() => !!document.querySelector('.hw-ov'))) fails.push('the start card lists every question before the review begins');
        await shot('weekly-start');
        await overflowAt('the weekly review start card');
        await page.click('[data-later]');
        await page.waitForTimeout(500);
        if (!/#today$/.test(await page.evaluate(() => location.hash))) fails.push('"Not today" did not return to Today');
        const post = await rowIn();
        if (!post) fails.push('after "Not today" the weekly review is no longer due on Today');
        else if (!/Postponed/.test(post)) fails.push(`after "Not today" the row reads "${post}"`);
        if (!(await page.evaluate(() => ZQ.state.cumulative.status().due))) fails.push('postponing made it not due');
        /* the review itself */
        await page.evaluate(() => { delete window.ZQ.test; });
        await go('review');
        await go('weekly');
        await page.waitForFunction(() => window.ZQ && ZQ.test && ZQ.test.current().kind === 'start', null, { timeout: opt.timeout });
        await page.evaluate(() => ZQ.test.continue());
        await page.waitForTimeout(150);
        let guard = 0, n = 0;
        while (++guard < 200) {
          const c = await page.evaluate(() => ZQ.test.current());
          if (c.kind === 'done') break;
          if (c.kind !== 'item') { fails.push(`unexpected state ${c.kind} in the weekly review`); break; }
          if (c.state === 'idle' || c.state === 'engaged') {
            const applied = await page.evaluate(() => ZQ.test.answerCorrect());
            const r = await page.evaluate(async () => { const x = await ZQ.test.check(); return x ? { ok: !!x.ok, key: x.key ?? null, pending: !!x.pending } : null; });
            n++;
            if (!applied) { fails.push(`item ${c.screenIndex + 1}: the authored answer could not be typed`); break; }
            if (!r || r.pending || !r.ok) { fails.push(`item ${c.screenIndex + 1}: not correct, key ${r ? JSON.stringify(r.key) : 'none'}`); }
          }
          await page.evaluate(() => ZQ.test.continue());
          await page.waitForTimeout(100);
        }
        if (n !== 20) fails.push(`the weekly review had ${n} items, not 20`);
        await shot('weekly-done');
        await overflowAt('the weekly review result page');
        const rec = await page.evaluate(() => { const h = ZQ.state.cumulative.history(); return { rows: h.length, score: h[0] && h[0].score, n: h[0] && h[0].n, due: ZQ.state.cumulative.status().due, last: ZQ.state.cumulative.status().last, seen: Object.keys(ZQ.state.cumulative.seen()).length }; });
        if (rec.rows !== 1 || rec.n !== 20 || rec.score !== 20) fails.push(`the save after the review: ${JSON.stringify(rec)}`);
        if (rec.due) fails.push('the review is still due after it was finished');
        await todayAgain();
        if (await rowIn()) fails.push('the weekly row is still on Today after the review was finished');
        /* seven days after it: due again, not before */
        await page.evaluate((d) => ZQ.state._setClock(() => Date.now() + d), 14 * DAYMS);
        if (await page.evaluate(() => ZQ.state.cumulative.status().due)) fails.push('due again only six days after the last review');
        await page.evaluate((d) => ZQ.state._setClock(() => Date.now() + d), 15.2 * DAYMS);
        await todayAgain();
        if (!(await rowIn())) fails.push('not due again seven days after the last review');
        console.log(`${fails.length ? 'FAIL' : 'ok  '} #weekly  ${n} items, due after 8 days, postponed, finished, cleared, due again after 7 days`);
      } catch (e) {
        fails.push('threw: ' + String(e.message || e).split('\n')[0]);
        console.log('FAIL #weekly  threw');
      } finally {
        try { await page.evaluate(() => ZQ.state._setClock(null)); } catch { /* the page is gone */ }
      }
      fails.forEach(f => failures.push(`#weekly: ${f}`));
    };
    if (runRoutes) {
      const routeF0 = failures.length, routeE0 = consoleErrors.length;
      /* the route checks (bank counts, samples hidden from You) assume a fresh profile; after played items (--all, shard 1) start one */
      if (played > 0) await freshSetup();
      const exams = fs.existsSync(path.join(CONTENT, 'exams')) ? fs.readdirSync(path.join(CONTENT, 'exams')).filter(f => /^topic-.*\.json$/.test(f)).map(f => f.replace(/\.json$/, '')) : [];
      const drills = fs.existsSync(path.join(CONTENT, 'drills', 'index.json')) ? readJSON(path.join(CONTENT, 'drills', 'index.json')).map(d => d.id || d) : [];
      /* The Prepare for page (ENGINE-BACKLOG 455): the default path, then one deep link for each kind of path in content/prep.json */
      const prepFile = path.join(CONTENT, 'prep.json');
      const prepPaths = fs.existsSync(prepFile) ? (readJSON(prepFile).paths || []) : [];
      const prepRoutes = prepPaths.length ? ['prepare', ...['general', 'stage', 'firm'].map(k => prepPaths.find(p => p.kind === k)).filter(Boolean).map(p => `prepare/${p.id}`)] : [];
      const routes = ['today', 'learn', ...courses.map(c => `course/${c}`), 'review', ...prepRoutes, 'you', 'system', 'drill',
        ...drills.slice(0, 1).map(d => `drill/${d}`), ...(exams.includes('topic-1.5') ? ['exam/topic-1.5'] : exams.slice(0, 1).map(e => `exam/${e}`)), 'setup'];
      for (const r of routes) {
        where = '#' + r;
        const before = consoleErrors.length;
        try {
          await go(r);
          const blank = await page.evaluate(() => { const a = document.querySelector('#app'); return !a || a.innerText.trim().length < 20 || /This screen failed to render/.test(a.innerText); });
          if (blank) failures.push(`#${r}: the screen is empty or failed to render`);
          if (/^prepare(\/|$)/.test(r)) {
            /* Prepare for: the chosen path lists every step, and nothing spills sideways (also at every --mobile, --narrow and --tablet width) */
            const pid = r.split('/')[1] || (['general', 'stage', 'firm'].map(k => prepPaths.find(p => p.kind === k)).find(Boolean) || {}).id, want = ((prepPaths.find(p => p.id === pid) || {}).steps || []).length;
            const probe = () => page.evaluate(() => ({ steps: document.querySelectorAll('.pp-step').length, wide: document.documentElement.scrollWidth > window.innerWidth + 1, bad: document.querySelectorAll('.pp-step a[href="#course/undefined"]').length }));
            for (const wv of [DESKTOP, ...EXTRA]) {
              const w = wv.w;
              if (wv !== DESKTOP) await setVp(wv);
              const got = await probe();
              if (got.steps !== want) failures.push(`#${r} at ${w} px: ${got.steps} steps drawn, ${want} in prep.json`);
              if (got.wide) failures.push(`#${r} at ${w} px: the page is wider than the window`);
              if (got.bad) failures.push(`#${r}: a step links to an unknown course`);
              if (wv !== DESKTOP) await setVp(DESKTOP, 150);
            }
          }
          /* In-app hours apart from outside study (ENGINE-BACKLOG 746): Learn's header and each course page show both figures, in-app first */
          if (r === 'learn' || /^course\//.test(r)) {
            const txt = await page.evaluate((sel) => { const el = document.querySelector(sel); return el ? el.textContent.replace(/\s+/g, ' ') : null; }, r === 'learn' ? '.zl-desc' : '.zc-hours');
            const re = /about [\d,.]+ h in the app, about [\d,.]+ h of outside study/;
            if (txt === null) { if (r === 'learn') failures.push('#learn: the header line is missing'); }
            else if (!re.test(txt)) failures.push(`#${r}: hours should read "about N h in the app, about M h of outside study" (got ${JSON.stringify(txt.slice(0, 120))})`);
          }
          await shot('route-' + r);
        } catch (e) { failures.push(`#${r}: threw ${String(e.message || e).split('\n')[0]}`); }
        console.log(`${consoleErrors.length > before ? 'ERR ' : 'ok  '} #${r}`);
      }
      /* The interview bank deck and per-item timing (ENGINE-BACKLOG 456, 457), then an exam sat with a skewed clock */
      await bankChecks();
      await drillRouteChecks();
      await sampleChecks();
      await gatingChecks();
      await provenanceChecks();
      await capstoneChecks();
      await figuresChecks();
      await cumulativeChecks();
      if (!exams.includes('mock-oa-code')) await holdoutChecks('mock-oa-code');
      await versionChecks();
      const paceExam = fs.existsSync(path.join(CONTENT, 'exams', 'mock-sample.json')) ? 'mock-sample' : exams.includes('topic-1.5') ? 'topic-1.5' : null;
      if (paceExam) await paceExamChecks(paceExam);
      if (failures.length === routeF0 && consoleErrors.length === routeE0) noteGreen('routes', 'routes');
    }
  } finally {
    await cleanup();
  }
  flushGreens(true);

  /* Report */
  const byWhere = {};
  consoleErrors.forEach(e => (byWhere[e.where] = byWhere[e.where] || []).push(e.text));
  Object.entries(byWhere).forEach(([w, list]) => Array.from(new Set(list)).forEach(t => failures.push(`${w}: console error: ${t}`)));
  if (failures.length) {
    console.log(`\n${failures.length} problem${failures.length === 1 ? '' : 's'}:`);
    failures.forEach(f => console.log('  - ' + f));
    console.log(`\nbrowser relaunches: ${relaunches}`);
    process.exit(1);
  }
  console.log(`\nbrowser relaunches: ${relaunches}`);
  console.log('All passed.');
};
main().catch((e) => { console.error(e); process.exit(2); });
