// Test for the playthrough's trainer run (ENGINE-BACKLOG 1271). Run from app/: node tools/test-playthrough-trainer.mjs --local-cdn <pkgs>
// (needs Pyodide; without --local-cdn or ZQ_LOCAL_CDN it says so and exits 0). Plays temporary copies of app/ in which the trainer of
// ai-safety/l2-an-agent-that-games screen 6 is replaced:
//   a loop that raises            -> the playthrough fails and names the error
//   a loop that imports a missing helper -> fails (the real-world case: a renamed helper in a shared module)
//   a loop that reports for ever  -> stopped at the budget (ZQ_TRAINER_SECONDS=2) and passes
//   the supplied loop, unchanged  -> passes
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
const HERE = path.dirname(fileURLToPath(import.meta.url)), APP = path.resolve(HERE, '..');
const argv = process.argv.slice(2), ci = argv.indexOf('--local-cdn');
const cdn = ci >= 0 ? argv[ci + 1] : process.env.ZQ_LOCAL_CDN;
if (!cdn) { console.log('test-playthrough-trainer: no local Pyodide (give --local-cdn <pkgs>); skipped'); process.exit(0); }
const LESSON = 'ai-safety/l2-an-agent-that-games', REL = 'content/courses/' + LESSON + '.json';
const base = JSON.parse(fs.readFileSync(path.join(APP, REL), 'utf8'));
const cases = [
  ['a loop that raises fails the playthrough', 'import math\nreport(0, 1.0)\nraise ValueError("boom")\n', false, /boom/],
  ['a missing helper fails the playthrough', 'from as_ops_l1 import no_such_helper\nreport(0, 1.0)\n', false, /no_such_helper|ImportError/],
  ['a loop that reports for ever is stopped at the budget and passes', 'import time\ni = 0\nwhile True:\n    i += 1\n    report(i, 1.0 / i)\n    time.sleep(0.01)\n', true, null],
  ['the supplied loop passes', null, true, null],
];
let bad = 0;
for (const [name, src, want, re] of cases) {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'zq-trainer-')), copy = path.join(tmp, 'app');
  fs.cpSync(APP, copy, { recursive: true });
  const d = JSON.parse(JSON.stringify(base));
  if (src != null) { d.screens[6].widget.starter = src; d.screens[6].widget.steps = 100000; d.screens[6].widget.maxSeconds = 120; }
  fs.writeFileSync(path.join(copy, REL), JSON.stringify(d, null, 2));
  const r = spawnSync('node', [path.join(HERE, 'playthrough.mjs'), '--lesson', LESSON, '--no-cache', '--local-cdn', path.resolve(cdn)], { env: { ...process.env, ZQ_APP_DIR: copy, ZQ_TRAINER_SECONDS: '2' }, encoding: 'utf8', timeout: 240000 });
  const out = (r.stdout || '') + (r.stderr || ''), passed = r.status === 0;
  const ok = passed === want && (!re || re.test(out));
  console.log(`${ok ? 'PASS' : 'FAIL'} ${name}${ok ? '' : '\n' + out.split('\n').slice(-8).join('\n')}`);
  if (!ok) bad++;
  fs.rmSync(tmp, { recursive: true, force: true });
}
console.log(bad ? `${bad} failed` : 'all passed');
process.exitCode = bad ? 1 : 0;
