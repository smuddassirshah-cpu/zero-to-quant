#!/usr/bin/env node
/* DOM test of the canvas label fixes of ENGINE-BACKLOG 1277 (engine pass AL): graph edge `labelAt`, distribution `hlines`, matrix column labels that
   widen their columns, number-line point labels clear of raised interval bars. Mounts canvases with ZQ.canvas.create on the index page (nothing under
   app/content is touched) at 1280 px and 440 px. Each fix is checked on, and the same canvas without the new key is checked unchanged.
   Usage: node tools/test-canvas-labels.mjs [--local-cdn <dir>]   Exit 0 when all pass, 1 on a failure, 2 on a setup problem. */
import { spawn, execSync } from 'node:child_process';
import fs from 'node:fs';
import net from 'node:net';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const APP = path.resolve(HERE, '..');
const argv = process.argv.slice(2);
const li = argv.indexOf('--local-cdn');
const localCdn = li >= 0 && argv[li + 1] && !argv[li + 1].startsWith('--') ? path.resolve(argv[li + 1]) : process.env.ZQ_LOCAL_CDN ? path.resolve(process.env.ZQ_LOCAL_CDN) : null;
const die = (m) => { console.error('test-canvas-labels: ' + m); process.exit(2); };
const loadPlaywright = async () => {
  try { return await import('playwright'); } catch { /* not local */ }
  const roots = [];
  try { roots.push(execSync('npm root -g', { encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'] }).trim()); } catch { /* no npm */ }
  (process.env.NODE_PATH || '').split(path.delimiter).filter(Boolean).forEach(p => roots.push(p));
  for (const r of roots) { const f = path.join(r, 'playwright', 'index.mjs'); if (fs.existsSync(f)) return import(pathToFileURL(f).href); }
  die('Playwright is not installed (npm i -g playwright)');
};
const freePort = () => new Promise((res, rej) => { const s = net.createServer(); s.unref(); s.on('error', rej); s.listen(0, '127.0.0.1', () => { const p = s.address().port; s.close(() => res(p)); }); });
const MIME = { '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.wasm': 'application/wasm' };
const cdnFile = (u) => {
  let m;
  if (!localCdn) return null;
  if ((m = u.pathname.match(/^\/npm\/(@[^/]+\/[^@/]+|[^@/]+)@([^/]+)\/(.*)$/))) return path.join(localCdn, `${m[1].replace(/^@/, '').replace('/', '-')}-${m[2]}`, 'package', m[3]);
  return null;
};

const NODES = [{ id: 'a', label: 'a', x: 0.1, y: 0.2 }, { id: 'b', label: 'b', x: 0.1, y: 0.8 }, { id: 'c', label: 'c', x: 0.9, y: 0.2 }, { id: 'd', label: 'd', x: 0.9, y: 0.8 }];
const SPECS = {
  edgesDefault: { kind: 'graph', params: { nodes: NODES, edges: [{ from: 'a', to: 'd', w: 0.5 }, { from: 'b', to: 'c', w: -1 }] } },
  edgesAt: { kind: 'graph', params: { nodes: NODES, edges: [{ from: 'a', to: 'd', w: 0.5, labelAt: 0.25 }, { from: 'b', to: 'c', w: -1, labelAt: 0.75 }] } },
  edgesHalf: { kind: 'graph', params: { nodes: NODES, edges: [{ from: 'a', to: 'd', w: 0.5, labelAt: 0.5 }, { from: 'b', to: 'c', w: -1 }] } },
  distPlain: { kind: 'distribution', params: { family: 'binomial', params: { n: 10, p: 0.3 } } },
  distLine: { kind: 'distribution', params: { family: 'binomial', params: { n: 10, p: 0.3 }, hlines: [{ id: 'target', y: 0.05, label: 'target 0.05' }] } },
  matShort: { kind: 'matrix', params: { matrices: [{ id: 'A', rows: [[12, 34], [56, 78]], colLabels: ['$x$', '$y$'] }] } },
  matNone: { kind: 'matrix', params: { matrices: [{ id: 'A', rows: [[12, 34], [56, 78]] }] } },
  matWide: { kind: 'matrix', params: { matrices: [{ id: 'A', rows: [[3, 4], [5, 6]], colLabels: ['B right', 'B wrong'] }] } },
  nlPlain: { kind: 'number-line', params: { min: 0, max: 1, step: 0.25 }, state: { points: [{ id: 'p', x: 0.5, label: 'A' }], intervals: [{ id: 'i0', from: 0.2, to: 0.9, label: 'wide' }] } },
  nlRaised: { kind: 'number-line', params: { min: 0, max: 1, step: 0.25 }, state: { points: [{ id: 'p', x: 0.5, label: 'A' }], intervals: [{ id: 'i0', from: 0.1, to: 0.3 }, { id: 'i1', from: 0.2, to: 0.9, label: 'wide', row: 1 }] } },
  nlRaisedAway: { kind: 'number-line', params: { min: 0, max: 1, step: 0.25 }, state: { points: [{ id: 'p', x: 0.05, label: 'A' }], intervals: [{ id: 'i0', from: 0.1, to: 0.3 }, { id: 'i1', from: 0.2, to: 0.9, label: 'wide', row: 1 }] } },
  nlAway2: { kind: 'number-line', params: { min: 0, max: 1, step: 0.25 }, state: { points: [{ id: 'p', x: 0.05, label: 'A' }], intervals: [{ id: 'i0', from: 0.1, to: 0.3 }] } },
};

const main = async () => {
  const { chromium } = await loadPlaywright();
  const port = await freePort();
  const proc = spawn('python3', ['-m', 'http.server', String(port), '--bind', '127.0.0.1', '--directory', APP], { stdio: 'ignore' });
  const base = `http://127.0.0.1:${port}`;
  for (let i = 0; i < 100; i++) { try { if ((await fetch(base + '/index.html')).ok) break; } catch { /* not up */ } await new Promise(r => setTimeout(r, 100)); }
  const browser = await chromium.launch();
  const fails = [];
  const check = (name, ok, detail = '') => { console.log(`${ok ? 'ok  ' : 'FAIL'} ${name}${ok ? '' : '  ' + String(detail).slice(0, 400)}`); if (!ok) fails.push(name); };
  try {
    for (const width of [1280, 440]) {
      const ctx = await browser.newContext({ viewport: { width, height: 900 }, reducedMotion: 'reduce' });
      await ctx.route(/^https:\/\/cdn\.jsdelivr\.net\//, async (route) => {
        const f = cdnFile(new URL(route.request().url()));
        if (f && fs.existsSync(f) && fs.statSync(f).isFile()) return route.fulfill({ status: 200, body: fs.readFileSync(f), headers: { 'content-type': MIME[path.extname(f)] || 'application/octet-stream' } });
        return route.abort('blockedbyclient');
      });
      await ctx.route(/^https:\/\/fonts\.(googleapis|gstatic)\.com\//, r => r.fulfill({ status: 200, body: '', headers: { 'content-type': 'text/css' } }));
      const page = await ctx.newPage();
      await page.goto(base + '/#today');
      await page.waitForFunction(() => window.ZQ && ZQ.canvas && ZQ.canvas.create, null, { timeout: 30000 });
      const tag = `${width}px`;
      const out = await page.evaluate(async (specs) => {
        const res = {}, hosts = [];
        const mount = (key) => { const host = document.createElement('div'); host.style.cssText = 'width:100%;max-width:560px;margin:8px auto'; document.body.prepend(host); hosts.push(host); const api = ZQ.canvas.create(host, JSON.parse(JSON.stringify(specs[key]))); return { host, api }; };
        const pills = (host) => [...host.querySelectorAll('.cvb-wpill')].map((r) => { const b = r.getBoundingClientRect(); return [Math.round(b.left + b.width / 2), Math.round(b.top + b.height / 2)]; });
        res.edges = {};
        for (const k of ['edgesDefault', 'edgesAt', 'edgesHalf']) res.edges[k] = pills(mount(k).host);
        let { host } = mount('distPlain');
        res.distPlain = host.querySelectorAll('.cvb-hline').length;
        ({ host } = mount('distLine'));
        const ln = host.querySelector('.cvb-hline line'), sv = host.querySelector('svg').getBoundingClientRect();
        const lb = ln ? ln.getBoundingClientRect() : null;
        res.distLine = { n: host.querySelectorAll('.cvb-hline').length, label: (host.querySelector('.cvb-hline') || { textContent: '' }).textContent, inside: !!lb && lb.top > sv.top && lb.bottom < sv.bottom, dashed: !!ln && ln.classList.contains('cvb-dash') };
        const cells = (h) => [...h.querySelectorAll('.cvb-cell-o')].map((o) => { const b = o.getBoundingClientRect(); return Math.round(b.left); });
        res.matShort = cells(mount('matShort').host); res.matNone = cells(mount('matNone').host);
        ({ host } = mount('matWide'));
        const labs = [...host.querySelectorAll('.cvb-mat text')].filter((t) => /^B (right|wrong)$/.test(t.textContent)).map((t) => t.getBoundingClientRect());
        res.matWide = { n: labs.length, gap: labs.length === 2 ? Math.round(labs[1].left - labs[0].right) : null };
        const lab = (h) => { const t = h.querySelector('.cv-ptlabel'); const b = t.getBoundingClientRect(); return { top: b.top, bottom: b.bottom, txt: t.textContent }; };
        const bars = (h) => [...h.querySelectorAll('.cv-intervals .cv-obj')].map((o) => { const e = o.querySelector('rect, line, path'); if (!e) return null; const b = e.getBoundingClientRect(); return { top: b.top, bottom: b.bottom }; }).filter(Boolean);
        res.nl = {};
        for (const k of ['nlPlain', 'nlRaised', 'nlRaisedAway', 'nlAway2']) { const m = mount(k); const ax = m.host.querySelector('.cv-axis line, .cv-axis path'); res.nl[k] = { lab: lab(m.host), bars: bars(m.host), axis: ax ? ax.getBoundingClientRect().top : null }; }
        hosts.forEach(h => h.remove());
        return res;
      }, SPECS);
      const E = out.edges, same = (a, b) => JSON.stringify(a) === JSON.stringify(b);
      check(`${tag}: graph edges without labelAt put both labels at their midpoints (crossing)`, E.edgesDefault.length === 2 && Math.abs(E.edgesDefault[0][0] - E.edgesDefault[1][0]) <= 1 && Math.abs(E.edgesDefault[0][1] - E.edgesDefault[1][1]) <= 1, JSON.stringify(E.edgesDefault));
      check(`${tag}: labelAt 0.25 and 0.75 pull the two labels apart along their own edges`, E.edgesAt.length === 2 && Math.abs(E.edgesAt[0][0] - E.edgesAt[1][0]) > 40 && E.edgesAt[0][0] < E.edgesDefault[0][0] && E.edgesAt[1][0] > E.edgesDefault[1][0], JSON.stringify(E.edgesAt));
      check(`${tag}: labelAt 0.5 is the default position`, same(E.edgesHalf[0], E.edgesDefault[0]) && same(E.edgesHalf[1], E.edgesDefault[1]), JSON.stringify([E.edgesHalf, E.edgesDefault]));
      check(`${tag}: a distribution without hlines draws none`, out.distPlain === 0, String(out.distPlain));
      check(`${tag}: a distribution hline is drawn inside the frame, dashed, with its label`, out.distLine.n === 1 && /target 0\.05/.test(out.distLine.label) && out.distLine.inside && out.distLine.dashed, JSON.stringify(out.distLine));
      check(`${tag}: short matrix column labels leave the cells in the same columns`, same(out.matShort, out.matNone) && out.matNone.length === 4, JSON.stringify([out.matShort, out.matNone]));
      check(`${tag}: wide matrix column labels no longer run together (a gap of 2 px or more)`, out.matWide.n === 2 && out.matWide.gap >= 2, JSON.stringify(out.matWide));
      const n = out.nl, raisedBar = n.nlRaised.bars.reduce((m, b) => (b.top < m ? b.top : m), Infinity);
      check(`${tag}: a number-line point label over a row-1 bar sits above the bar`, n.nlRaised.lab.txt.includes('A') && n.nlRaised.lab.bottom <= raisedBar + 1, JSON.stringify([n.nlRaised.lab, n.nlRaised.bars]));
      check(`${tag}: a label over a row-0 interval, or off every raised bar, is placed as before (same distance above the axis)`, Math.abs((n.nlPlain.lab.bottom - n.nlPlain.axis) - (n.nlRaisedAway.lab.bottom - n.nlRaisedAway.axis)) < 14 && Math.abs((n.nlAway2.lab.bottom - n.nlAway2.axis) - (n.nlRaisedAway.lab.bottom - n.nlRaisedAway.axis)) < 14, JSON.stringify([n.nlPlain.lab, n.nlRaisedAway.lab, n.nlAway2.lab]));
      await ctx.close();
    }
  } finally {
    await browser.close();
    proc.kill();
  }
  if (fails.length) { console.error(`test-canvas-labels: ${fails.length} failed`); process.exit(1); }
  console.log('test-canvas-labels: all passed');
};
main().catch((e) => { console.error(e); process.exit(2); });
