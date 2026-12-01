#!/usr/bin/env node
/* Scratch cases for the AI capstone record (ENGINE-BACKLOG 1437; docs/AUTHORING.md section 15). Copies tools/fixtures/mini-app (lib/validate-harness.mjs).
     none:  a blank ml-research record; project ai-papers; equivalentOf ai-papers
     error: a wrong project; equivalentOf momentum-rep on ml-research; `tracks: ["ml-research"]` on a mock paper (the AI record is not a mock track)
   Usage: node tools/test-validate-ml-research.mjs. Exit 0 pass, 1 failure. */
import fs from 'node:fs';
import { openHarness } from './lib/validate-harness.mjs';

const h = openHarness({ name: 'ml-research' });
const capFile = h.path('content/capstones.json');
const caps = JSON.parse(fs.readFileSync(capFile, 'utf8'));
let fails = 0;
const say = (ok, name, detail = '') => { console.log(`${ok ? 'PASS' : 'FAIL'} ${name}${ok ? '' : '  ' + detail}`); if (!ok) fails++; };
const capErrors = (patch) => {
  h.reset();
  const d = JSON.parse(JSON.stringify(caps));
  Object.assign(d.find((r) => r.role === 'ml-research'), patch);
  fs.writeFileSync(capFile, JSON.stringify(d, null, 2));
  return h.validate().errors.filter((l) => /capstones\.json/.test(l));
};

say(caps.some((r) => r.role === 'ml-research'), 'the fixture holds a blank ml-research record');
let e = capErrors({});
say(e.length === 0, 'a valid blank record', e.join(' | '));
e = capErrors({ project: 'ai-papers' });
say(e.length === 0, 'project ai-papers', e.join(' | '));
e = capErrors({ project: 'my-replication', equivalentOf: 'ai-papers' });
say(e.length === 0, 'equivalentOf ai-papers', e.join(' | '));
e = capErrors({ project: 'momentum-rep' });
say(e.length === 1 && /ml-research project is "ai-papers"/.test(e[0]), 'a wrong project: error', e.join(' | '));
e = capErrors({ project: 'my-replication', equivalentOf: 'momentum-rep' });
say(e.length >= 1 && e.some((l) => /equivalentOf is "ai-papers"/.test(l)), 'equivalentOf momentum-rep on ml-research: error', e.join(' | '));

// tracks: the AI record is not a mock track id
const mockFile = 'mock-oa-strats.json';
h.reset();
const mp = h.path(`content/exams/${mockFile}`), mj = JSON.parse(fs.readFileSync(mp, 'utf8'));
const paper = Array.isArray(mj.parts) ? mj.parts.find((p) => p.kind === 'paper') : mj;
paper.tracks = ['ml-research'];
fs.writeFileSync(mp, JSON.stringify(mj, null, 2));
let r = h.validate();
say(r.code !== 0 && r.errors.some((l) => /tracks.*unknown role "ml-research"/.test(l)), 'tracks: ["ml-research"] still errors', r.errors.slice(0, 2).join(' | '));
paper.tracks = ['strats', 'researcher'];
fs.writeFileSync(mp, JSON.stringify(mj, null, 2));
r = h.validate();
say(!r.errors.some((l) => /tracks/.test(l)), 'tracks of quant roles still accepted', r.errors.join(' | '));

h.close();
console.log(fails ? `FAIL ${fails} case(s)` : 'PASS all ml-research cases');
process.exit(fails ? 1 : 0);
