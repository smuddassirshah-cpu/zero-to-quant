#!/usr/bin/env node
// Test for engine pass AM (ENGINE-BACKLOG 1308, 1309, 1314): fresh-check.mjs holds an exam item against the course by option set and by stem (hard hit for an option set,
// advisory for a stem until current content is cleared), runs the cross-numbers check by default for --exam and --bank, and lists a code solution that matches a lesson's after renaming.
// Synthetic trees in a temporary content folder. Run from app/: node tools/test-fresh-check-am.mjs
import { mkdtempSync, mkdirSync, writeFileSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { spawnSync } from 'node:child_process';

const TOOL = join(dirname(fileURLToPath(import.meta.url)), 'fresh-check.mjs');
const root = mkdtempSync(join(tmpdir(), 'fresh-check-am-'));
const put = (rel, obj) => { const p = join(root, rel); mkdirSync(dirname(p), { recursive: true }); writeFileSync(p, JSON.stringify(obj)); };
const run = (args) => spawnSync('node', [TOOL, '--content', root, ...args], { encoding: 'utf8' });
let fails = 0;
const check = (name, ok, detail = '') => { console.log(`${ok ? 'ok  ' : 'FAIL'} ${name}${ok ? '' : ` ${String(detail).slice(0, 700)}`}`); if (!ok) fails++; };
const opts = (texts) => texts.map((t, i) => ({ id: `o${i}`, text: t, ...(i === 0 ? { correct: true } : {}) }));
const choice = (texts) => ({ kind: 'choice', options: opts(texts) });
const num = (n) => ({ kind: 'numeric', answer: n, tol: { abs: 0.01 } });

const OPTS = ['It keeps the stream in its usual range.', 'It always gives the larger loss.', 'It needs no forward pass at all.', 'It equals the true effect with no assumptions.'];
put('courses/c1/course.json', { id: 'c1' });
put('courses/c1/l1.json', { id: 'l1', screens: [
  { type: 'ladder', title: 'Range', prose: 'Zeroing a head gives one loss and its mean gives another.', question: 'Why do many studies prefer mean ablation to zero ablation?', widget: choice(OPTS) },
  { type: 'ladder', title: 'Trio', prose: 'A quick check.', question: 'Which is it?', widget: choice(['Yes', 'No', 'Maybe']) },
  { type: 'ladder', title: 'Fractions', prose: 'A quick check.', question: 'Which is the chance?', widget: choice(['1/2', '1/3', '1/4', '1/6']) }] });

// 1308: the same four options, shuffled and with other markup, under a different stem
put('exams/a.json', { id: 'a', items: [{ id: 'x', prose: 'A different story about ablating a head in a small model.', question: 'Which reason favours the mean?', widget: choice([OPTS[2], OPTS[0].toUpperCase(), OPTS[3] + ' ', OPTS[1]]) }] });
let r = run(['--exam', 'a']);
check('an option set shared with a lesson item, order and case ignored, is a hard hit (exit 1)', r.status === 1 && /same option set/.test(r.stdout), r.stdout);
// a set of three options with only two non-trivial, and a numeric-only set, do not trigger
put('exams/b.json', { id: 'b', items: [{ id: 'y', prose: 'Another story.', question: 'Which holds in the case at hand?', widget: choice(['Yes', 'No', 'Maybe']) }, { id: 'y2', prose: 'Yet another story.', question: 'Which is the chance in this case?', widget: choice(['1/2', '1/3', '1/4', '1/6']) }] });
r = run(['--exam', 'b']);
check('a yes/no/maybe set and a numeric-only set do not hit', r.status === 0 && !/same option set/.test(r.stdout), r.stdout);
// one changed option is a different set
put('exams/c.json', { id: 'c', items: [{ id: 'z', prose: 'A different story about ablating a head.', question: 'Which reason favours the mean?', widget: choice([OPTS[0], OPTS[1], OPTS[2], 'It removes the head from the residual stream by projection.']) }] });
check('a set with one option changed is clean', run(['--exam', 'c']).status === 0);
// a part of an item with parts is read as well
put('exams/d.json', { id: 'd', items: [{ id: 'w', prose: 'A story with parts.', parts: [{ question: 'Which reason favours the mean?', widget: choice(OPTS) }] }] });
check('a part holding the same option set is a hard hit', run(['--exam', 'd']).status === 1);

// 1308: the same long stem is advisory by default, an error with --strict-stem; a short stem never counts
put('exams/e.json', { id: 'e', items: [{ id: 'e1', prose: 'An unrelated setting about a fresh model.', question: 'Why do many studies prefer mean ablation to zero ablation?', widget: choice(['It is cheaper to run.', 'It hides the writes.', 'It is exact.']) }, { id: 'e2', prose: 'Short.', question: 'Which is it?', widget: choice(['Cheaper', 'Faster', 'Lighter']) }] });
r = run(['--exam', 'e', '--no-cross-numbers']);
check('the same stem lists as advisory and exits 0', r.status === 0 && /same stem after normalisation/.test(r.stdout) && /e1|items\[0\]/.test(r.stdout), r.stdout);
check('a short stem ("Which is it?") does not list', !/items\[1\]\s+<-/.test(r.stdout), r.stdout);
check('--strict-stem makes the same stem an error', run(['--exam', 'e', '--no-cross-numbers', '--strict-stem']).status === 1);
put('exams/e2.json', { id: 'e2', items: [{ id: 'e1', prose: 'An unrelated setting about a fresh model.', question: 'WHY do many studies prefer $mean$ ablation to zero ablation?!', widget: choice(['It is cheaper to run.', 'It hides the writes.', 'It is exact.']) }] });
check('the stem is compared after case, punctuation and maths delimiters are dropped', /same stem/.test(run(['--exam', 'e2', '--no-cross-numbers']).stdout));

// 1309: cross-numbers by default for --exam and --bank
const story = (a, b, c) => `A book holds ${a} lots at ${b} each with a fee of ${c}.`;
put('courses/c1/l2.json', { id: 'l2', screens: [{ type: 'ladder', title: 'Book', prose: story('17.35', '4.82', '91.6'), question: 'What is the total?', widget: num(1) }] });
put('exams/f.json', { id: 'f', items: [{ id: 'f1', prose: 'Some desk sells stock in a new venue with prices 17.35, 4.82 and 91.6 in play.', question: 'Name the figure?', widget: num(2) }] });
put('bank/f.json', { id: 'f', items: [{ id: 'f2', prose: 'Some desk sells stock in a new venue with prices 17.35, 4.82 and 91.6 in play.', question: 'Name the figure?', widget: num(2) }] });
r = run(['--exam', 'f']);
check('--exam lists shared distinctive numbers without a flag', /3 shared numbers/.test(r.stdout) && r.status === 0, r.stdout);
check('--bank does too', /3 shared numbers/.test(run(['--bank', 'f']).stdout));
check('--no-cross-numbers switches it off', !/\d shared numbers \(/.test(run(['--exam', 'f', '--no-cross-numbers']).stdout));

// 1314: a code solution under new names
const sol = (f, a, b, c) => `def ${f}(${a}, ${b}):\n    """Docstring."""\n    ${c} = 0.0\n    out = []\n    for x in reversed(${a}):\n        ${c} = x + ${b} * ${c}\n        out.append(${c})\n    out.reverse()\n    return out\n`;
const codeW = (f, a, b, c) => ({ kind: 'code', language: 'python', starter: `def ${f}(${a}, ${b}):\n    pass\n`, solution: sol(f, a, b, c), tests: [{ call: `${f}([1, 2], 0.5)`, expect: '[2.0, 2.0]' }] });
put('courses/c1/l3.json', { id: 'l3', screens: [{ type: 'code', title: 'Returns', prose: 'Write it.', widget: codeW('returns_from_episode', 'rewards', 'gamma', 'g') }] });
put('exams/g.json', { id: 'g', items: [{ id: 'g1', prose: 'A game story.', widget: codeW('returns_to_go', 'r', 'discount', 'acc') }] });
r = run(['--exam', 'g']);
check('a solution renamed throughout is listed as advisory (exit 0)', r.status === 0 && /reference solution matches after renaming/.test(r.stdout), r.stdout);
put('exams/h.json', { id: 'h', items: [{ id: 'h1', prose: 'Another story.', widget: { kind: 'code', language: 'python', starter: 'def pick(xs):\n    pass\n', solution: 'def pick(xs):\n    best = None\n    for i, x in enumerate(xs):\n        if best is None or x > xs[best]:\n            best = i\n    return best if best is not None else -1\n', tests: [{ call: 'pick([1, 3])', expect: '1' }] } }] });
check('a different algorithm is not listed', !/reference solution/.test(run(['--exam', 'h']).stdout));
check('--no-code-sim switches it off', !/reference solution/.test(run(['--exam', 'g', '--no-code-sim']).stdout));

// 1401: the syntax-tree check. A pair that differs in method and module names at every call (which the lexical check keeps) has the same tree; an unrelated algorithm does not.
const solA = (m) => `def tidy(rows):\n    out = []\n    for r in rows:\n        a = r.${m[0]}().${m[1]}().${m[2]}()\n        b = a.${m[3]}(",").${m[4]}()\n        if b.${m[5]}() > 2:\n            out.${m[6]}(b.${m[7]}().${m[8]}())\n        else:\n            out.${m[6]}(a.${m[9]}().${m[10]}())\n    for k in range(len(out)):\n        out[k] = out[k].${m[11]}().${m[12]}().${m[13]}()\n    return out\n`;
const codeAst = (s) => ({ kind: 'code', language: 'python', starter: 'def tidy(rows):\n    pass\n', solution: s, tests: [{ call: 'tidy([" A"])', expect: '[]' }] });
put('courses/c1/l4.json', { id: 'l4', screens: [{ type: 'code', title: 'Tidy', prose: 'Write it.', widget: codeAst(solA(['strip', 'lower', 'title', 'split', 'copy', 'count', 'append', 'pop', 'strip', 'casefold', 'rstrip', 'swapcase', 'isdigit', 'index'])) }] });
put('exams/i.json', { id: 'i', items: [{ id: 'i1', prose: 'A text story.', widget: codeAst(solA(['lstrip', 'upper', 'rsplit', 'rpartition', 'items', 'bit_length', 'add', 'remove', 'encode', 'keys', 'values', 'zfill', 'center', 'expandtabs'])) }] });
r = run(['--exam', 'i', '--no-code-sim']);
check('a solution with other method names but the same tree is listed by shape (exit 0)', r.status === 0 && /same syntax-tree shape/.test(r.stdout), r.stdout);
check('the lexical check alone misses that pair', !/reference solution matches after renaming/.test(run(['--exam', 'i', '--no-ast-sim']).stdout), run(['--exam', 'i', '--no-ast-sim']).stdout);
check('an unrelated algorithm is not listed by shape', !/same syntax-tree shape/.test(run(['--exam', 'h']).stdout) && !/same syntax-tree shape/.test(run(['--exam', 'h', '--no-code-sim']).stdout));
check('--no-ast-sim switches it off', !/same syntax-tree shape/.test(run(['--exam', 'i', '--no-ast-sim']).stdout));
r = run(['--exam', 'i', '--python', '/nonexistent/python']);
check('without Python the check is skipped with one note and exit 0', r.status === 0 && !/same syntax-tree shape/.test(r.stdout) && (r.stderr.match(/note: no Python/g) || []).length === 1, r.stdout + r.stderr);

rmSync(root, { recursive: true, force: true });
console.log(fails ? `${fails} failure(s)` : 'all passed');
process.exitCode = fails ? 1 : 0;
