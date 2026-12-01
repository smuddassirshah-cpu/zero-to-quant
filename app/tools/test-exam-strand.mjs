#!/usr/bin/env node
/* The `strand` field on an exam file (ENGINE-BACKLOG 1305 to 1307, docs/AUTHORING.md section 5 "Mock assessment").
   An AI-strand mock (strand "ai") stays out of every quant figure and hides with the AI strand, yet a direct link still works.
     validator    accepts strand "ai" (a mock with no models and no style: 0 errors), rejects an unknown strand, rejects a strand on a topic or stage exam,
                  writes manifest.examStrand, and still wants a style on a mock with no strand
     content.js   mocks() lists the AI mock while the strand shows, drops it with the AI switch off or "Quant path only", keeps a mock with no strand,
                  and examWritten/exam() still find it; ZQ.mock.style("ai") reads "AI strand"
     census       the quant "Exams (non-sample)" count leaves it out and the AI line names it
   Run: node tools/test-exam-strand.mjs. One FAIL line per failure, exit 1. */
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import vm from 'node:vm';
import { execFileSync } from 'node:child_process';
import { openHarness, TOOLS, APP } from './lib/validate-harness.mjs';

let fails = 0, n = 0;
const ok = (c, m, d = '') => { n++; if (!c) { fails++; console.log(`FAIL ${m}${d ? '  ' + d : ''}`); } };
const rd = (p) => JSON.parse(fs.readFileSync(p, 'utf8'));

const h = openHarness({ name: 'exam-strand' });
const base = rd(h.path('content/exams/mock-oa-trader.json'));
const put = (id, over, drop = []) => { const d = { ...base, id, ...over }; drop.forEach((k) => delete d[k]); fs.writeFileSync(h.path(`content/exams/${id}.json`), JSON.stringify(d, null, 2)); };

/* ---- 1. The validator ---- */
{
  let r = h.validate();
  ok(r.code === 0, 'the fixture alone: 0 errors', r.errors.slice(0, 3).join(' | '));
  put('mock-ai-x', { strand: 'ai', name: 'AI strand final' }, ['style', 'models']);
  r = h.validate([]);
  ok(r.code === 0 && !r.errors.some((l) => /mock-ai-x/.test(l)), 'strand "ai" with no style and no models: 0 errors', r.errors.slice(0, 3).join(' | '));
  const man = rd(h.path('content/manifest.json'));
  ok(man.examStrand && man.examStrand['mock-ai-x'] === 'ai' && Object.keys(man.examStrand).length === 1, 'manifest.examStrand names the ai mock only', JSON.stringify(man.examStrand));
  put('mock-ai-x', { strand: 'ai', style: 'ai', models: 'One line.', name: 'AI strand final' });
  r = h.validate(); ok(r.code === 0, 'style "ai" with a models line is accepted', r.errors.slice(0, 3).join(' | '));
  put('mock-ai-x', { strand: 'quant', name: 'AI strand final' });
  r = h.validate(); ok(r.errors.some((l) => /mock-ai-x.*strand is one of ai/.test(l)), 'an unknown strand is an error', r.errors.slice(0, 3).join('|'));
  put('mock-ai-x', { name: 'AI strand final' }, ['style']);
  r = h.validate(); ok(r.errors.some((l) => /mock-ai-x.*needs a style/.test(l)), 'a mock with neither style nor strand is an error', r.errors.slice(0, 3).join('|'));
  h.reset();
  const t = rd(h.path('content/exams/topic-0.7.json')); t.strand = 'ai'; fs.writeFileSync(h.path('content/exams/topic-0.7.json'), JSON.stringify(t, null, 2));
  r = h.validate(); ok(r.errors.some((l) => /topic-0\.7.*only a mock exam carries a strand/.test(l)), 'a strand on a topic exam is an error', r.errors.slice(0, 3).join('|'));
  h.reset();
}

/* ---- 2. content.js ---- */
{
  put('mock-ai-x', { strand: 'ai', name: 'AI strand final' }, ['style', 'models']);
  const r = h.validate([]); ok(r.code === 0, 'scratch root with an ai mock validates', r.errors.slice(0, 3).join('|'));
  const CONTENT = h.path('content');
  const win = { ZQ: { state: { settings: {} } } };
  const fetchStub = async (url) => {
    const f = path.join(CONTENT, String(url).replace(/^content\//, '').split('?')[0]);
    if (!fs.existsSync(f)) return { ok: false, status: 404, json: async () => null };
    return { ok: true, status: 200, json: async () => JSON.parse(fs.readFileSync(f, 'utf8')) };
  };
  const ctx = vm.createContext({ window: win, fetch: fetchStub, console, document: undefined, setTimeout, clearTimeout });
  for (const f of ['js/hours.js', 'js/content.js', 'js/engine/mock.js']) vm.runInContext(fs.readFileSync(path.join(APP, f), 'utf8'), ctx);
  await win.ZQ.content.ready;
  const C = win.ZQ.content, S = win.ZQ.state.settings;
  ok(C.mocks().includes('mock-ai-x') && C.mocks().includes('mock-oa-trader'), 'mocks() lists the ai mock and a quant mock by default', C.mocks().join(','));
  ok(C.examStrand('mock-ai-x') === 'ai' && C.examStrand('mock-oa-trader') === null && !C.examHidden('mock-ai-x'), 'examStrand reads the manifest; shown by default');
  S.aiStrand = false;
  ok(!C.mocks().includes('mock-ai-x') && C.mocks().includes('mock-oa-trader'), 'the AI switch off hides the ai mock and keeps the rest', C.mocks().join(','));
  ok(C.examHidden('mock-ai-x') && !C.examHidden('mock-oa-trader'), 'examHidden is true for the ai mock only');
  ok(C.examWritten('mock-ai-x') === true && !!(await C.exam('mock-ai-x')), 'a hidden ai mock is still written and opens by its id');
  S.aiStrand = true; S.quantOnly = true;
  ok(!C.mocks().includes('mock-ai-x') && C.mocks().includes('mock-oa-trader'), '"Quant path only" hides it too');
  S.quantOnly = false;
  ok(C.mocks().includes('mock-ai-x'), 'shown again once both are off');
  const st = win.ZQ.mock.style('ai');
  ok(st.label === 'AI strand' && st.track === 'ml', 'ZQ.mock.style("ai") is "AI strand"', JSON.stringify(st));
}
h.close();

/* ---- 3. census on a scratch root ---- */
{
  const root = fs.mkdtempSync(path.join(os.tmpdir(), 'zq-exam-strand-'));
  const run = () => execFileSync('node', [path.join(root, 'app', 'tools', 'census.mjs')], { encoding: 'utf8', cwd: root });
  const setup = (withAi) => {
    fs.rmSync(path.join(root, 'app'), { recursive: true, force: true });
    fs.mkdirSync(path.join(root, 'app', 'tools'), { recursive: true });
    fs.cpSync(path.join(APP, 'js'), path.join(root, 'app', 'js'), { recursive: true });
    for (const f of ['census.mjs', 'hours-source.mjs']) fs.copyFileSync(path.join(TOOLS, f), path.join(root, 'app', 'tools', f));
    fs.cpSync(path.join(TOOLS, 'fixtures', 'mini-app', 'content'), path.join(root, 'app', 'content'), { recursive: true });
    fs.mkdirSync(path.join(root, 'docs'), { recursive: true });
    if (withAi) { const d = rd(path.join(root, 'app', 'content', 'exams', 'mock-oa-trader.json')); d.id = 'mock-ai-x'; d.strand = 'ai'; fs.writeFileSync(path.join(root, 'app', 'content', 'exams', 'mock-ai-x.json'), JSON.stringify(d)); }
  };
  const mockCount = (o) => +(/Exams \(non-sample\) \d+: .*?mock (\d+)/.exec(o) || [])[1];
  try {
    setup(false); const a = run();
    setup(true); const b = run();
    ok(mockCount(a) > 0 && mockCount(a) === mockCount(b), 'the quant mock count is unchanged by an ai mock', `${mockCount(a)} against ${mockCount(b)}`);
    ok(/AI strand .*mock exams 1 \(mock-ai-x\)/.test(b), 'the AI line names the ai mock', (b.split('\n').find((l) => /AI strand/.test(l)) || 'no AI line'));
    ok(/AI strand/.test(a) && !/mock exams/.test(a), 'with no ai mock the AI line names none');
  } catch (e) { ok(false, 'census ran on the scratch root', String(e.message).slice(0, 300)); }
  fs.rmSync(root, { recursive: true, force: true });
}

console.log(`${fails ? 'FAIL' : 'PASS'}: ${n - fails}/${n} checks`);
process.exit(fails ? 1 : 0);
