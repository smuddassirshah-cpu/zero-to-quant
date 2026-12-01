#!/usr/bin/env node
// Test for the fluency baseline of tools/same-course-reuse.mjs --all (ENGINE-BACKLOG 1420). On a copy of tools/fixtures/mini-app/content a generated set has two families whose
// constant prompts each repeat a lesson sentence of the same course (a text error). Checks: with no baseline both are errors; --write-baseline lists them (set, family, kind, source);
// with it both are warnings and the run exits 0; a new reuse (a third family's sentence put into a lesson) is an error and exits 1; a fixed finding is reported as a stale entry (a warning, exit 0);
// --file still shows the raw errors. Run from app/: node tools/test-same-course-fluency.mjs   (about a minute: each run loads the corpus)
import { mkdtempSync, mkdirSync, writeFileSync, readFileSync, cpSync, rmSync, existsSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { spawnSync } from 'node:child_process';

const HERE = dirname(fileURLToPath(import.meta.url));
const SC = join(HERE, 'same-course-reuse.mjs');
let fails = 0;
const check = (name, ok, detail = '') => { console.log(`${ok ? 'ok  ' : 'FAIL'} ${name}${ok ? '' : `  ${String(detail).slice(0, 600)}`}`); if (!ok) fails++; };
const tmp = mkdtempSync(join(tmpdir(), 'zq-flu-'));
const content = join(tmp, 'content'), base = join(tmp, 'baseline.json');
cpSync(join(HERE, 'fixtures', 'mini-app', 'content'), content, { recursive: true });
const put = (rel, o) => { const p = join(content, rel); mkdirSync(dirname(p), { recursive: true }); writeFileSync(p, JSON.stringify(o)); };
const SENT = {
  a: 'A harbour tug tows a barge across the estuary while the tide pushes the barge sideways against the tow line.',
  b: 'A greenhouse fan switches on whenever the thermostat reads above the setting and off again once the air cools.',
  c: 'A reservoir gate opens when the upstream gauge passes the marked level and closes as the water falls back.',
};
const fam = (id) => ({ id, weight: 1, skill: `skill ${id}`, prompt: SENT[id], widget: { kind: 'numeric', answer: '4', tol: { abs: 0.01 } } });
put('courses/equations/fluency-l9-planted.json', { id: 'fluency-l9-planted', course: 'equations', lesson: 'l3-opening-brackets', title: 'Fluency: planted', n: 4, pass: 0.9, minutes: 5, families: [fam('a'), fam('b'), fam('c')] });
const lesson = (ids) => put('courses/equations/l20-planted.json', { id: 'l20-planted', title: 'Planted', screens: ids.map((i) => ({ type: 'ladder', title: `Screen ${i}`, prose: SENT[i], question: 'Value?', widget: { kind: 'numeric', answer: 4, tol: { abs: 0.01 } }, feedback: { correct: 'Yes.', generic: 'No.' } })) });
const run = (extra) => { const r = spawnSync('node', [SC, '--content', content, '--all', '--no-waivers', '--no-retold', '--no-extras', '--fluency-baseline', base, ...extra], { encoding: 'utf8' }); return { code: r.status, out: r.stdout + r.stderr, lines: (r.stdout || '').split('\n').filter((l) => l.includes('fluency-l9-planted')) }; };
const flu = (r) => r.lines.filter((l) => !l.includes('stale-baseline'));
try {
  lesson(['a', 'b']);
  let r = run([]);
  check('with no baseline both planted findings are errors and the run fails', r.code === 1 && flu(r).filter((l) => / error /.test(l) && /text/.test(l)).length === 2, r.out);
  r = run(['--write-baseline']);
  const doc = existsSync(base) ? JSON.parse(readFileSync(base, 'utf8')) : {};
  const ent = doc.sets?.['courses/equations/fluency-l9-planted.json'] ?? [];
  check('--write-baseline lists the two findings by family, kind and source', ent.length === 2 && ent.map((e) => e.family).sort().join() === 'a,b' && ent.every((e) => e.kind === 'text' && /l20-planted/.test(e.source)), JSON.stringify(doc));
  check('the baseline holds no drawn text', !JSON.stringify(doc).includes('harbour'));
  r = run([]);
  check('baselined findings warn and the run exits 0', r.code === 0 && flu(r).length >= 2 && flu(r).every((l) => / warn /.test(l) && /fluency-baseline/.test(l)), r.out);
  lesson(['a', 'b', 'c']);
  r = run([]);
  check('a new reuse (family c) is an error and the run fails', r.code === 1 && flu(r).filter((l) => / error /.test(l)).length === 1 && flu(r).some((l) => / error /.test(l) && /\sc-\d/.test(l)) && flu(r).filter((l) => / warn /.test(l)).length >= 2, r.out);
  lesson(['a']);
  r = run([]);
  check('a baseline entry whose finding is gone is reported stale, and the run exits 0', r.code === 0 && r.lines.filter((l) => /stale-baseline/.test(l) && /family b/.test(l)).length === 1, r.out);
  r = spawnSync('node', [SC, '--content', content, '--file', join(content, 'courses/equations/fluency-l9-planted.json'), '--no-waivers', '--no-retold', '--no-extras'], { encoding: 'utf8' });
  check('--file shows the raw finding as an error whatever the baseline', r.status === 1 && /\serror\s/.test(r.stdout), r.stdout);
} finally { rmSync(tmp, { recursive: true, force: true }); }
console.log(fails ? `${fails} FAILED` : 'all passed');
process.exit(fails ? 1 : 0);
