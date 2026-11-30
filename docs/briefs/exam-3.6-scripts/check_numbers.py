"""Recompute every number stated in app/content/exams/topic-3.6.json by a second route and assert it at its path.

Route A is assemble.py (floats and closed forms). Route B here is independent: exact Fractions for every count, share,
ratio and difference the data allow; roots of unity for the interference of seven arrows; a product form for pass@k;
bisection for the zero-success bound; ceiling division counted step by step for the debate; numerical integration
(scipy.integrate.quad) for the best-of-n KL; the frozen interp_ops_l3 module for Adam, the toy model, its column
lengths and its dimensionalities; scipy.special.logsumexp for the stable loss; item-level 0/1 vectors for the paired
standard error. Both code items run in CPython as the page runs them (one namespace, ZQ_LIB, prelude, then the code,
then each case's setup and call in order, judged by the engine's own __zq_judge read from code.js): the solution passes
every hidden test and example, the starter fails every test, each mutant first fails its named test, each byKey test
line is some mutant's first failure, and route B (a second value iteration written from the rules; interp_ops_l3 for
the toy model) reproduces every expect. Coverage runs strict: every number on screen is compared or marked literal.
Run through the CI runner: node tools/run-number-scripts.mjs --python <venv> --only exam-3.6
"""
import json
import math
import os
import re
import signal
import sys
import time
from fractions import Fraction as F

import numpy as np
from scipy.integrate import quad
from scipy.special import logsumexp

HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.join(HERE, '..', '..', '..', 'app')
sys.path.insert(0, os.path.join(APP, 'tools'))
from numbers_lib import Level, _walk, ZQ_LIB  # noqa: E402

EXAM = os.path.join(APP, 'content', 'exams', 'topic-3.6.json')
DATA = os.path.join(APP, 'content', 'data', 'ai')
sys.path.insert(0, DATA)
_here0 = os.getcwd()
os.chdir(DATA)
import interp_ops_l3 as I3  # noqa: E402  the frozen module, read only
os.chdir(_here0)


class Exam(Level):
    """numbers_lib's Level, pointed at one exam file (ref "exam"), coverage strict."""

    def __init__(self, path):
        self.course, self.n, self.results, self.coverage = 'exam', 0, [], 'strict'
        with open(path, encoding='utf8') as f:
            self.files = {'exam': json.load(f)}


ex = Exam(EXAM)
doc = ex.files['exam']
items = doc['items']
idx = {it['id']: k for k, it in enumerate(items)}


def P(iid, part=None):
    base = f'items[{idx[iid]}]'
    return base if part is None else f'{base}.parts[{part}]'


def W(iid, part=None):
    return P(iid, part) + '.widget'


def node(path):
    return _walk(doc, path)[0]


def key(iid, value, part=None, nd=None):
    w = node(W(iid, part))
    v = float(value)
    want = round(v, nd) if nd is not None else v
    ok = abs(w['answer'] - want) <= 1e-9 and abs(w['answer'] - v) <= w['tol']['abs'] + 1e-12
    ex._rec(ok, f'{iid}{"" if part is None else f" part {part}"} answer {w["answer"]!r} = {want!r}', '' if ok else 'route B differs')


CHECKED = set()


def wrong(iid, wid, value, part=None):
    CHECKED.add((iid, part, wid))
    w = node(W(iid, part))
    hit = [x for x in w['wrong'] if x['id'] == wid]
    ok = len(hit) == 1 and abs(hit[0]['value'] - float(value)) <= max(hit[0]['tol']['abs'], 1e-12)
    ex._rec(ok, f'{iid} wrong "{wid}" = {float(value)!r}', '' if ok else f'found {hit}')


def say(iid, path, *values, part=None, nd=None):
    """Numbers stated in the item's text at `path` (None: anywhere in the item or part)."""
    base = P(iid, part)
    for value in values:
        v = float(value) if isinstance(value, F) else value
        if nd is not None and not isinstance(v, str):
            v = round(v, nd)
        ex.expect('exam', base if path is None else f'{base}.{path}', v)


def shown(iid, fn, inputs, part=None, exact=None, label=None):
    ex.shown_route('exam', W(iid, part), fn, inputs, label=label, exact_inputs=exact)


def correct_id(iid, part=None):
    return [o['id'] for o in node(W(iid, part))['options'] if o.get('correct')]


def opt_text(iid, oid, part=None):
    return next(o for o in node(W(iid, part))['options'] if o['id'] == oid)


def is_correct(iid, oid, part=None):
    ok = correct_id(iid, part) == [oid]
    ex._rec(ok, f'{iid}{"" if part is None else f" part {part}"}: the keyed option is {oid}', str(correct_id(iid, part)))


# ------------------------------------------------------------------ difficulty 2
iid = 'e-icl-halves'
early, late = F(237, 100), F(21, 100)
key(iid, late - early)
wrong(iid, 'sign', early - late)
wrong(iid, 'ratio', round(float(early / late), 2))
say(iid, 'prose', 300, 10, 2.37, 0.21)
say(iid, 'feedback.correct', 0.21, 2.37, -2.16)
say(iid, 'feedback.byKey.ratio', round(float(early / late), 2))
say(iid, 'explain.text', -2.16)

iid = 'e-seven-arrows'
roots = [complex(math.cos(2 * math.pi * k / 7), math.sin(2 * math.pi * k / 7)) for k in range(7)]
dots = sorted((a * b.conjugate()).real for i, a in enumerate(roots) for j, b in enumerate(roots) if i < j)
worst = dots[0]
key(iid, worst, nd=3)
nb = (roots[0] * roots[1].conjugate()).real
two = (roots[0] * roots[2].conjugate()).real
wrong(iid, 'near', round(nb, 3))
wrong(iid, 'opposite', -1)
wrong(iid, 'two', round(two, 3))
wrong(iid, 'abs', round(-worst, 3))
ang3 = 3 * 360 / 7
ex.claim(abs(ang3 / 3 - 360 / 7) < 1e-12, 'e-seven-arrows: neighbours are 360/7 degrees apart', covers=[360 / 7])
say(iid, 'feedback.correct', 360, 7, round(ang3, 2), round(worst, 3))
say(iid, 'feedback.byKey.near', round(nb, 3))
say(iid, 'feedback.byKey.opposite', round(ang3, 2))
say(iid, 'feedback.byKey.two', round(2 * 360 / 7, 2))
say(iid, 'feedback.byKey.abs', 90)
c3 = math.cos(2 * math.pi / 3)
c5 = min(math.cos(2 * math.pi * k / 5) for k in range(1, 5))
say(iid, 'explain.text', round(c3, 3), round(c5, 3), round(worst, 3))

iid = 'e-share-negative'
cl, co, pa = F(32, 10), F(-18, 10), F(-3, 10)
key(iid, (pa - co) / (cl - co), nd=2)
wrong(iid, 'clean', round(float(pa / cl), 2))
wrong(iid, 'nosub', round(float(pa / (cl - co)), 2))
wrong(iid, 'left', (cl - pa) / (cl - co))
say(iid, 'prose', 3.2, -1.8, -0.3)
say(iid, 'feedback.correct', -0.3, -1.8, 3.2, pa - co, cl - co, 0.30)
say(iid, 'feedback.byKey.clean', -1.8, 3.2)
say(iid, 'feedback.byKey.nosub', -1.8, -0.3)
say(iid, 'feedback.byKey.left', (cl - pa) / (cl - co))
say(iid, 'explain.text', '30%')

iid = 'e-compute-parity'
Cm = 6 * 410 * 10 ** 6 * 30 * 10 ** 9
Cb = 6 * 12 * 10 ** 8 * 9 * 10 ** 9
key(iid, F(Cm, Cb), nd=3)
wrong(iid, 'inv', round(Cb / Cm, 3))
wrong(iid, 'params', round(410 / 1200, 3))
wrong(iid, 'tokens', round(30 / 9, 3))
say(iid, 'prose', 410, 30, 1.2, 9)
say(iid, 'feedback.correct', 0.41, 30, F(Cm, 10 ** 18), 1.2, 9, F(Cb, 10 ** 18), '10^{18}', round(Cm / Cb, 3))
ex._rec(F(Cm, 10 ** 18) == F(738, 10) and F(Cb, 10 ** 18) == F(648, 10), 'e-compute-parity: 73.8 and 64.8 exaFLOPs', '')
say(iid, 'explain.text', round(Cm / Cb, 3))

iid = 'e-shaping-back'
g9 = F(9, 10)
key(iid, g9 * -3 - (-2))
wrong(iid, 'flip', -2 - g9 * -3)
wrong(iid, 'nogamma', -3 - (-2))
wrong(iid, 'swap', g9 * -2 - (-3))
say(iid, 'prose', 0.9)
say(iid, 'feedback.correct', 0.9, -2.7, -0.70)
say(iid, 'feedback.byKey.nogamma', 0.9)
back = g9 * -2 + 3
say(iid, 'explain.text', 0.70, 0.9, back)

iid = 'e-first-loss'
key(iid, 12 * math.log(2), nd=4)
wrong(iid, 'bits', math.log2(4096))
wrong(iid, 'log10', round(math.log(4096) / math.log(10), 4))
wrong(iid, 'prob', round(1 / 4096, 4))
say(iid, 'prose', 4096)
say(iid, 'feedback.correct', '1/4096', 4096, round(12 * math.log(2), 4))
say(iid, 'feedback.byKey.bits', 4096)
say(iid, 'feedback.byKey.prob', '1/4096')
say(iid, 'explain.text', round(12 * math.log(2), 4))

# ------------------------------------------------------------------ difficulty 3
iid = 'e-dla-frozen'
pv, gv, wv, s16 = [F(2), F(-1), F(2)], [F(1), F(1, 2), F(1)], [F(1), F(2), F(-1)], F(16, 10)
pbar = sum(pv) / 3
cen = [x - pbar for x in pv]
gc = [a * b for a, b in zip(gv, cen)]
sc = [x / s16 for x in gc]
dla = sum(a * b for a, b in zip(sc, wv))
key(iid, dla, nd=3)
wrong(iid, 'nocentre', sum(a * b / s16 * c for a, b, c in zip(gv, pv, wv)))
wrong(iid, 'nogain', sum(a / s16 * c for a, c in zip(cen, wv)))
wrong(iid, 'noscale', sum(a * c for a, c in zip(gc, wv)))
wrong(iid, 'abs', -dla)
say(iid, 'prose', 1.6, 0.5)
say(iid, 'feedback.correct', pbar, 1.6, *[float(x) for x in sc], *[float(x * c) for x, c in zip(sc, wv)], dla)
say(iid, 'feedback.byKey.nocentre', pbar)
say(iid, 'feedback.byKey.nogain', 0.5)
say(iid, 'feedback.byKey.noscale', 1.6)
say(iid, 'explain.text', -dla)

iid = 'e-lens-forms'
is_correct(iid, 'readable')
say(iid, 'prose', 12, 0.08, 0.09, 0.10, 0.62, 0.71)
say(iid, 'feedback.correct', '1/12', round(1 / 12, 3), 0.10, 0.62)
say(iid, 'widget.options[2].text', 0.10, 0.62)
say(iid, 'widget.options[3].why', F(71, 100) - F(62, 100))

iid = 'e-comp-score'
A = [[1, 0], [0, 0]]
B = [[1, 1], [0, 1]]
AB = [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
BA = [[sum(B[i][k] * A[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
ss = lambda M: sum(x * x for r in M for x in r)  # noqa: E731
key(iid, math.sqrt(ss(AB) / (ss(A) * ss(B))), nd=4)
wrong(iid, 'nonorm', round(math.sqrt(ss(AB)), 4))
wrong(iid, 'sq', round(ss(AB) / (ss(A) * ss(B)), 4))
wrong(iid, 'BA', round(math.sqrt(ss(BA) / (ss(A) * ss(B))), 4))
ex._rec(AB == [[1, 1], [0, 0]] and ss(AB) == 2 and ss(A) == 1 and ss(B) == 3, 'e-comp-score: AB, and squared norms 2, 1, 3', '')
say(iid, 'feedback.correct', round(math.sqrt(2 / 3), 4))
say(iid, 'feedback.byKey.nonorm', round(math.sqrt(2), 4))
say(iid, 'explain.text', round(math.sqrt(2 / 3), 4))

iid = 'e-two-patches'
c5, c3_, f03, r22 = F(5), F(-3), F(3, 10), F(-22, 10)
fwd = (f03 - c3_) / (c5 - c3_)
rev = (c5 - r22) / (c5 - c3_)
is_correct(iid, 'needed')
ex._rec(fwd < F(1, 2) and rev > F(1, 2), 'e-two-patches: forward restores under half, reverse removes most', '')
say(iid, 'prose', 5.0, -3.0, 0.3, -2.2)
say(iid, 'widget.options[1].text', round(float(rev), 2))
say(iid, 'widget.options[1].why', round(float(rev), 2), round(float(fwd), 2))
say(iid, 'widget.options[2].text', round(float(fwd), 2))
say(iid, 'widget.options[2].why', round(float(rev), 2))
say(iid, 'feedback.correct', 0.3, 3, c5 - c3_, round(float(fwd), 2), 5, -2.2, round(float(rev), 2))
say(iid, 'feedback.generic', c5 - c3_)

iid = 'e-main-effect'
b0, ya, yb, yab = F(640, 10), F(665, 10), F(642, 10), F(681, 10)
key(iid, ((yb - b0) + (yab - ya)) / 2)
wrong(iid, 'solo', yb - b0)
wrong(iid, 'loo', yab - ya)
wrong(iid, 'inter', yab - ya - yb + b0)
say(iid, 'prose', 64.0, 66.5, 64.2, 68.1)
say(iid, 'feedback.correct', 64.2, 64.0, yb - b0, 68.1, 66.5, yab - ya, ((yb - b0) + (yab - ya)) / 2)
say(iid, 'feedback.byKey.solo', yb - b0)
say(iid, 'feedback.byKey.loo', yab - ya)
say(iid, 'feedback.byKey.inter', yab - ya - yb + b0, 68.1, 66.5, 64.2, 64.0)
say(iid, 'explain.text', ((yb - b0) + (yab - ya)) / 2, yab - ya - yb + b0, yb - b0)

iid = 'e-huber-three'
dl = F(1, 1000)


def hub(r):
    return r * r / 2 if abs(r) <= dl else dl * (abs(r) - dl / 2)


rs = [F(5, 10000), F(-3, 1000), F(12, 10000)]
tot = sum(hub(r) for r in rs)
key(iid, tot * 10 ** 6, nd=3)
wrong(iid, 'square', sum(r * r / 2 for r in rs) * 10 ** 6)
wrong(iid, 'nohalf', sum((r * r / 2 if abs(r) <= dl else dl * abs(r)) for r in rs) * 10 ** 6)
say(iid, 'prose', '10^{-3}', 0.0005, -0.003, 0.0012)
say(iid, 'question', '10^{-6}')
say(iid, 'feedback.correct', 0.0005, hub(rs[0]) * 10 ** 6, '10^{-3}', 0.003, hub(rs[1]) * 10 ** 6, 0.0012, hub(rs[2]) * 10 ** 6, tot * 10 ** 6, '10^{-6}')
say(iid, 'feedback.byKey.square', '10^{-3}')
say(iid, 'explain.text', tot * 10 ** 6, -0.003, hub(rs[1]) * 10 ** 6, rs[1] ** 2 / 2 * 10 ** 6, '10^{-6}')
ex.claim(tot == F(3325, 10 ** 9) and hub(rs[0]) == F(125, 10 ** 9) and hub(rs[1]) == F(25, 10 ** 7) and hub(rs[2]) == F(7, 10 ** 7)
         and rs[1] ** 2 / 2 == F(45, 10 ** 7), 'e-huber-three: the terms in units of 10^-6 are 0.125, 2.5, 0.7 (total 3.325); half the square of -0.003 is 4.5',
         covers=[float(hub(r)) for r in rs] + [float(tot), float(rs[1] ** 2 / 2)])

iid = 'e-gap-or-spread'
paper, ours, tl, blo, bhi = F(4565, 10000), F(4312, 10000), F(2, 100), F(40, 100), F(46, 100)
is_correct(iid, 'both')
ex._rec(abs(ours - paper) > tl and blo <= paper <= bhi, 'e-gap-or-spread: a miss against 0.02, the paper inside our spread', '')
say(iid, 'prose', paper, 0.02, ours, '95%', blo, bhi)
say(iid, 'widget.options[0].text', abs(ours - paper))
say(iid, 'widget.options[1].text', paper)
say(iid, 'widget.options[1].why', tl, abs(ours - paper))
say(iid, 'widget.options[2].text', 0.03)
say(iid, 'feedback.correct', ours, paper, abs(ours - paper), tl, blo, bhi)

iid = 'e-seeds-pairs'


def seeds_for(sd, delta=0.25, zz=2.802):
    n = 1
    while zz * sd / math.sqrt(n) > delta:      # smallest n whose detectable gain is at most delta
        n += 1
    return n


key(iid, seeds_for(0.42))
wrong(iid, 'floor', seeds_for(0.42) - 1)
wrong(iid, 'sd', seeds_for(1.1))
wrong(iid, 'nosq', math.ceil(2.802 * 0.42 / 0.25))
inner = 2.802 * 0.42 / 0.25
say(iid, 'prose', 1.1, 0.42, 0.25, '80%', '5%', 2.802)
say(iid, 'feedback.correct', 2.802, 0.42, 0.25, round(inner, 3), round(inner ** 2, 2), seeds_for(0.42))
say(iid, 'feedback.byKey.floor', seeds_for(0.42) - 1, '80%')
alpha, power = 0.05, 0.8
from statistics import NormalDist
ex.claim(abs(NormalDist().inv_cdf(1 - alpha / 2) + NormalDist().inv_cdf(power) - 2.802) < 0.0005,
         'e-seeds-pairs: z at 1 - alpha/2 = 0.975 plus z at 0.8 is 2.802', covers=[1 - alpha / 2, power])
say(iid, 'feedback.byKey.sd', 1.1, 0.42)
say(iid, 'explain.text', seeds_for(0.42))

iid = 'e-threat-construct'
is_correct(iid, 'keyword')

iid = 'e-passk-twelve'
pk = 1.0
for i in range(4):
    pk *= 1 - 3 / (12 - i)      # chance that the i-th draw without replacement misses every success
pk = 1 - pk
key(iid, pk, nd=4)
wrong(iid, 'plugin', round(1 - (1 - 3 / 12) ** 4, 4))
wrong(iid, 'add', 4 * F(3, 12))
wrong(iid, 'pass1', F(3, 12))
ex._rec(math.comb(9, 4) == 126 and math.comb(12, 4) == 495, 'e-passk-twelve: C(9,4) = 126, C(12,4) = 495', '')
say(iid, 'prose', 12, 3, 4)
say(iid, 'feedback.correct', 126, 495, round(pk, 4))
ex.claim(F(math.comb(9, 4), math.comb(12, 4)) == F(126, 495) and abs(1 - 126 / 495 - pk) < 1e-12, 'e-passk-twelve: 1 - 126/495 is the product route', covers=[126 / 495])
say(iid, 'feedback.generic', 12)
say(iid, 'feedback.byKey.plugin', 0.75, 12)
say(iid, 'feedback.byKey.add', 0.25)
say(iid, 'feedback.byKey.pass1', 0.25)
n_fail = 12 - 3
ex._rec(1 - math.comb(n_fail, 10) / math.comb(12, 10) == 1, 'e-passk-twelve: pass@10 is exactly 1 (9 failures cannot fill 10 draws)', '')
say(iid, 'explain.text', round(1 - 0.75 ** 4, 4), round(pk, 4), 10, n_fail)

iid = 'e-zero-of-450'
lo, hi = 0.0, 0.1
for _ in range(200):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if (1 - mid) ** 450 > 0.05 else (lo, mid)
key(iid, lo, nd=5)
wrong(iid, 'three', round(3 / 450, 5))
lo2, hi2 = 0.0, 0.1
for _ in range(200):
    mid = (lo2 + hi2) / 2
    lo2, hi2 = (mid, hi2) if (1 - mid) ** 450 > 0.025 else (lo2, mid)
wrong(iid, 'two', round(lo2, 5))
wrong(iid, 'zero', 0)
say(iid, 'prose', 450)
say(iid, 'question', '95%')
say(iid, 'feedback.correct', 450, 0.05, '1/450', round(lo, 5))
say(iid, 'feedback.generic', 450, 0.05)
say(iid, 'feedback.byKey.three', round(3 / 450, 5), '3/450', '1/450')
say(iid, 'feedback.byKey.two', 0.025, '5%')
say(iid, 'feedback.byKey.zero', round(lo, 4), 450)
say(iid, 'explain.text', round(lo, 5), 15, 30)

iid = 'e-debate-thirds'
L, steps, trail = 5000, 0, []
while L > 1:
    L = math.ceil(L / 3)
    trail.append(L)
    steps += 1
key(iid, steps)
Lb, sb = 5000, 0
while Lb > 1:
    Lb = math.ceil(Lb / 2)
    sb += 1
wrong(iid, 'binary', sb)
wrong(iid, 'floor', steps - 1)
ex._rec(3 ** 7 < 5000 <= 3 ** 8 and 3 ** 7 == 2187 and 3 ** 8 == 6561, 'e-debate-thirds: 3^7 < 5000 <= 3^8', '')
say(iid, 'prose', 5000, 3)
say(iid, 'feedback.correct', *trail, steps, 2187, 5000, 6561)
say(iid, 'feedback.byKey.binary', sb, 5000)
say(iid, 'feedback.byKey.floor', 7, 3, 5000, steps)
say(iid, 'explain.text', steps, sb)

iid = 'e-gap-recovered'
wk, st, ce = F(66, 100), F(72, 100), F(84, 100)
key(iid, (st - wk) / (ce - wk), nd=3)
wrong(iid, 'ratio', round(float(st / ce), 3))
wrong(iid, 'left', round(float((ce - st) / (ce - wk)), 3))
wrong(iid, 'half', (st - wk) / (ce - st))
say(iid, 'prose', '66%', '72%', '84%')
say(iid, 'feedback.correct', 0.72, 0.66, 0.84, st - wk, ce - wk, round(float((st - wk) / (ce - wk)), 3))
say(iid, 'feedback.byKey.ratio', round(float(st / ce), 3), '66%')
say(iid, 'feedback.byKey.left', round(float((ce - st) / (ce - wk)), 3))
say(iid, 'feedback.byKey.half', ce - wk)
say(iid, 'explain.text', round(float((st - wk) / (ce - wk)), 3))

iid = 'e-masked-row'
dh = 4
raw = [2, 4, 1, 6]
scl = [x / math.sqrt(dh) for x in raw]
ex_ = [math.exp(x) for x in scl[:3]]
wt = ex_[1] / sum(ex_)
key(iid, wt, nd=4)
wrong(iid, 'nomask', round(math.exp(scl[1]) / sum(math.exp(x) for x in scl), 4))
wrong(iid, 'unscaled', round(math.exp(raw[1]) / sum(math.exp(x) for x in raw[:3]), 4))
wrong(iid, 'byd', round(math.exp(raw[1] / dh) / sum(math.exp(x / dh) for x in raw[:3]), 4))
say(iid, 'prose', 4, 3, 2, 1, 6)
say(iid, 'feedback.correct', math.sqrt(dh), *scl[:3], round(ex_[1], 4), round(sum(ex_), 4), round(wt, 4))
shown(iid, lambda a, b: a / b, (round(ex_[1], 4), round(sum(ex_), 4)), exact=(ex_[1], sum(ex_)))
say(iid, 'feedback.byKey.unscaled', 2)
say(iid, 'feedback.byKey.byd', 2, 4)
say(iid, 'explain.text', round(wt, 4), 1)

iid = 'e-paired-days'
mean_d, sd_d, nd_ = F(-30, 10000), F(150, 10000), 144
se_d = sd_d / 12
ex._rec(12 * 12 == nd_, 'e-paired-days: sqrt(144) = 12', '')
key(iid, mean_d / se_d)
wrong(iid, 'nosqrt', mean_d / sd_d)
wrong(iid, 'n', mean_d / (sd_d / nd_))
wrong(iid, 'sign', -mean_d / se_d)
say(iid, 'prose', nd_, -0.0030, 0.0150)
say(iid, 'feedback.correct', 0.0150, se_d, -0.0030, mean_d / se_d)
say(iid, 'feedback.byKey.nosqrt', nd_, 12, 144)
say(iid, 'explain.text', abs(mean_d / se_d), 2)

# ------------------------------------------------------------------ difficulty 4
iid = 'e-dims-four'
cols = [(1.0, 0.0), (-1.0, 0.0), (0.0, 1.0), (0.0, -0.4)]
W4 = np.array(cols).T
Dm = I3.feature_dimensionality(W4)
key(iid, Dm[0], part=0, nd=3)
wrong(iid, 'noself', 1, part=0)
key(iid, Dm[3], part=1, nd=4)
wrong(iid, 'nohat', round(float(Dm[2]), 4), part=1)
raw4 = 0.16 / sum((0.0 * a + -0.4 * b) ** 2 for a, b in cols)       # W4 not normalised in the dot products
ex._rec(abs(raw4 - Dm[2]) < 1e-12, 'e-dims-four: without normalising W4 the slip lands on D3 too, 0.8621', f'{raw4} {Dm[2]}')
wrong(iid, 'noself4', 0.16, part=1)
key(iid, I3.count_represented(W4, 0.5), part=2)
wrong(iid, 'all', 4, part=2)
say(iid, 'prose', 2, 1, -1, -0.4)
say(iid, 'feedback.correct', 1, -1, Dm[0], part=0, nd=3)
say(iid, 'feedback.correct', -1, 0.4, 0.16, round(float(Dm[3]), 4), part=1)
say(iid, 'feedback.generic', 0.4, '0.4^2', part=1)
say(iid, 'feedback.byKey.nohat', round(float(Dm[2]), 4), part=1)
say(iid, 'feedback.byKey.noself4', 0.16, part=1)
say(iid, 'question', 0.5, part=2)
say(iid, 'feedback.correct', 0.4, 0.5, part=2)
say(iid, 'feedback.generic', 0.5, part=2)
say(iid, 'feedback.byKey.all', 0.4, 0.5, part=2)
say(iid, 'explain.text', round(float(Dm[2]), 4))
ex._rec(abs(Dm.sum() - 2) < 1e-12, 'e-dims-four: the four shares add to 2', str(Dm.sum()))

iid = 'e-ablate-four'
full = F(50, 1000)
abl = {'A': F(1430, 1000), 'B': F(46, 1000), 'C': F(2210, 1000), 'D': F(61, 1000)}
key(iid, abl['C'] - full, part=0)
wrong(iid, 'raw', abl['C'], part=0)
wrong(iid, 'ratio', abl['C'] / full, part=0)
key(iid, abl['B'] - full, part=1)
wrong(iid, 'abs', full - abl['B'], part=1)
wrong(iid, 'raw', abl['B'], part=1)
is_correct(iid, 'c-carries', part=2)
say(iid, 'prose', 0.050, 1.430, 0.046, 2.210, 0.061)
say(iid, 'feedback.correct', 2.210, 0.050, abl['C'] - full, part=0)
say(iid, 'feedback.byKey.raw', 2.210, 0.050, part=0)
say(iid, 'feedback.correct', 0.046, 0.050, abl['B'] - full, part=1)
say(iid, 'feedback.generic', 0.050, 0.046, part=1)
say(iid, 'feedback.byKey.raw', 0.046, 0.050, part=1)
say(iid, 'widget.options[1].why', abl['A'] - full, part=2)
say(iid, 'widget.options[3].why', abl['A'] - full, part=2)
say(iid, 'feedback.correct', abl['A'] - full, part=2)

iid = 'e-bon-proxy'
n8 = 8
kl_num = math.log(n8) + quad(lambda u: n8 * u ** (n8 - 1) * math.log(u ** (n8 - 1)), 0, 1)[0]   # E[ln(n U^(n-1))] for U uniform, the rank density
key(iid, kl_num, part=0, nd=4)
wrong(iid, 'lnonly', round(math.log(8), 4), part=0)
wrong(iid, 'log2', math.log2(8) - F(7, 8), part=0)
var_p = 1 + F(6, 10) ** 2
key(iid, F(19, 10) / var_p, part=1, nd=3)
wrong(iid, 'sd', F(19, 10) / (1 + F(6, 10)), part=1)
wrong(iid, 'proxy', F(19, 10), part=1)
is_correct(iid, 'gold', part=2)
say(iid, 'question', 8, part=0)
say(iid, 'feedback.correct', round(math.log(8), 4), 0.875, round(kl_num, 4), part=0)
say(iid, 'feedback.generic', 8, part=0)
say(iid, 'feedback.byKey.lnonly', round(math.log(8), 4), 0.875, part=0)
say(iid, 'feedback.byKey.log2', 8, 3, part=0)
say(iid, 'question', 0.6, 1.90, part=1)
say(iid, 'feedback.correct', 0.6, var_p, 1.90, round(float(F(19, 10) / var_p), 3), part=1)
say(iid, 'feedback.byKey.sd', 0.6, var_p, part=1)
say(iid, 'feedback.byKey.proxy', var_p, part=1)

iid = 'e-adam-flip'
pp = np.zeros(1)
mm, vv = np.zeros(1), np.zeros(1)
I3.adam_update(pp, np.array([3.0]), mm, vv, 1, 1.0, b1=0.8, b2=0.99, eps=0.0)
before = pp.copy()
I3.adam_update(pp, np.array([-1.0]), mm, vv, 2, 1.0, b1=0.8, b2=0.99, eps=0.0)
step2 = abs(float(pp[0] - before[0]))           # the move on step 2 at learning rate 1
key(iid, step2, nd=4)
m2, v2 = F(8, 10) * (F(2, 10) * 3) + F(2, 10) * -1, F(99, 100) * (F(1, 100) * 9) + F(1, 100)
ex._rec(abs(float(mm[0]) - float(m2)) < 1e-15 and abs(float(vv[0]) - float(v2)) < 1e-15, 'e-adam-flip: m2 = 0.28 and v2 = 0.0991 (interp_ops_l3.adam_update)', '')
c1, c2 = 1 - F(8, 10) ** 2, 1 - F(99, 100) ** 2
wrong(iid, 'nocorr', round(float(abs(m2)) / math.sqrt(v2), 4))
wrong(iid, 'mcorr', round(float(abs(m2 / c1)) / math.sqrt(v2), 4))
wrong(iid, 'vcorr', round(float(abs(m2)) / math.sqrt(v2 / c2), 4))
say(iid, 'prose', 0.8, 0.99, 3, -1)
mh, vh = m2 / c1, v2 / c2
say(iid, 'feedback.correct', 0.8, 0.6, 0.2, m2, 0.99, 0.09, 0.01, v2, c1, round(float(mh), 4), c2, round(float(vh), 4),
    round(math.sqrt(vh), 4), round(step2, 4))
shown(iid, lambda a, b: a / b, (round(float(mh), 4), round(math.sqrt(vh), 4)), exact=(float(mh), math.sqrt(vh)))
say(iid, 'feedback.byKey.nocorr', '0.8^2', '0.99^2')
say(iid, 'feedback.byKey.mcorr', c2, '0.99^2')
say(iid, 'feedback.byKey.vcorr', c1, '0.8^2')
say(iid, 'explain.text', round(step2, 4))

iid = 'e-lse-rows'
zz = np.array([300.0, 302.0, 299.0])
lse = float(logsumexp(zz))
key(iid, lse, part=0, nd=4)
wrong(iid, 'max', 302, part=0)
wrong(iid, 'noadd', round(lse - 302, 4), part=0)
key(iid, lse - 300, part=1, nd=4)
wrong(iid, 'maxt', 2, part=1)
wrong(iid, 'other', round(lse - 302, 4), part=1)
is_correct(iid, 'inf', part=2)
with np.errstate(over='ignore'):
    ex._rec(np.isinf(np.exp(np.float64(710))) and np.isfinite(np.exp(np.float64(709))), 'e-lse-rows: e^710 overflows float64', '')
e900 = np.exp(np.float64(-900))
ex._rec(e900 == 0.0, 'e-lse-rows: e^-900 underflows to 0 in float64', '')
say(iid, 'prose', 300, 302, 299, 710)
say(iid, 'feedback.correct', 302, round(math.exp(-2) + 1 + math.exp(-3), 4), round(lse, 4), part=0)
say(iid, 'feedback.generic', 302, part=0)
say(iid, 'feedback.byKey.max', 302, part=0)
say(iid, 'feedback.byKey.noadd', 302, part=0)
say(iid, 'feedback.correct', round(lse, 4), 300, round(lse - 300, 4), part=1)
say(iid, 'feedback.byKey.maxt', round(lse - 302, 4), part=1)
say(iid, 'feedback.byKey.other', 302, 300, part=1)
say(iid, 'question', 900, part=2)
say(iid, 'widget.options[1].text', 900, part=2)
say(iid, 'feedback.correct', -900, part=2)
say(iid, 'explain.text', 1)

iid = 'e-case-interval'
md, sdd, nn = F(-42, 10000), F(210, 10000), 196
se = sdd / 14
ex._rec(14 * 14 == nn, 'e-case-interval: sqrt(196) = 14', '')
key(iid, se, part=0, nd=4)
wrong(iid, 'noroot', round(float(sdd / nn), 4), part=0)
wrong(iid, 'sd', sdd, part=0)
key(iid, md / se, part=1, nd=2)
wrong(iid, 'sign', -md / se, part=1)
wrong(iid, 'sdt', md / sdd, part=1)
t195 = F(1972, 1000)
up, lo_ = md + t195 * se, md - t195 * se
key(iid, up, part=2, nd=4)
wrong(iid, 'lower', round(float(lo_), 4), part=2)
wrong(iid, 'sdci', md + t195 * sdd, part=2)
wrong(iid, 'abs', round(float(-md - t195 * se), 4), part=2)
is_correct(iid, 'sign', part=3)
say(iid, 'prose', nn, -0.0042, 0.0210, -2)
say(iid, 'feedback.correct', 0.0210, 14, se, part=0)
say(iid, 'feedback.byKey.noroot', 196, 14, part=0)
say(iid, 'feedback.byKey.sd', 196, part=0)
say(iid, 'question', se, part=1)
say(iid, 'feedback.correct', -0.0042, se, md / se, part=1)
say(iid, 'feedback.byKey.sdt', se, part=1)
say(iid, 'question', 1.972, '95%', part=2)
from scipy.stats import t as tdist
ex.claim(abs(tdist.ppf(1 - 0.05 / 2, nn - 1) - 1.972) < 0.0005, 'e-case-interval: t at 0.975 on 195 degrees of freedom is 1.972',
         covers=[1 - 0.05 / 2, nn - 1])
say(iid, 'feedback.correct', -0.0042, 1.972, se, t195 * se, round(float(up), 4), part=2)
say(iid, 'feedback.byKey.lower', 1.972, se, part=2)
say(iid, 'feedback.byKey.sdci', se, part=2)
say(iid, 'widget.options[0].text', round(float(-up), 4), round(float(-lo_), 4), part=3)
say(iid, 'widget.options[1].why', 0.0210, part=3)
ex._rec(sdd / -md == 5, 'e-case-interval: the daily sd is five times the mean', '')
say(iid, 'feedback.correct', round(float(lo_), 4), round(float(up), 4), '95%', part=3)

# ------------------------------------------------------------------ difficulty 5: the evaluation
iid = 'e-eval-report'
n_t, plain, strong, only_s, only_p, n_c, c_c = 250, 81, 104, 31, 8, 30, 27
z95 = 1.645
pv1 = F(plain, n_t)
se1 = math.sqrt(pv1 * (1 - pv1) / n_t)
key(iid, float(pv1) + z95 * se1, part=0, nd=4)
wrong(iid, 'two', round(float(pv1) + 1.96 * se1, 4), part=0)
wrong(iid, 'margin', round(float(pv1) + z95 * se1 + 0.10, 4), part=0)
wrong(iid, 'noroot', round(float(pv1) + z95 * math.sqrt(pv1 * (1 - pv1)), 4), part=0)
shown(iid, lambda p, s: p + 1.645 * s, (0.324, round(se1, 4)), part=0, exact=(float(pv1), se1))
is_correct(iid, 'not-below', part=1)
# the paired standard error from item-level 0/1 vectors: 31 tasks only strong, 8 only plain, the rest agree
a_plain = np.array([1] * only_p + [0] * only_s + [1] * (plain - only_p) + [0] * (n_t - plain - only_s))
a_strong = np.array([0] * only_p + [1] * only_s + [1] * (plain - only_p) + [0] * (n_t - plain - only_s))
ex._rec(a_plain.sum() == plain and a_strong.sum() == strong and len(a_plain) == n_t, 'e-eval-report: 81 plain, 104 strong, 250 tasks', '')
dvec = a_strong - a_plain
gap_se = float(np.std(dvec, ddof=0) / math.sqrt(n_t))
key(iid, gap_se, part=2, nd=5)
wrong(iid, 'mcnemar', round(math.sqrt(only_s + only_p) / n_t, 5), part=2)
pv2 = F(strong, n_t)
wrong(iid, 'unpaired', round(math.sqrt(pv1 * (1 - pv1) / n_t + pv2 * (1 - pv2) / n_t), 5), part=2)
clean = F(strong - c_c, n_t - n_c)
key(iid, clean, part=3, nd=4)
wrong(iid, 'keep', round(float(F(strong, n_t - n_c)), 4), part=3)
wrong(iid, 'all', F(strong - c_c, n_t), part=3)
se_c = math.sqrt(clean * (1 - clean) / (n_t - n_c))
bound_c = float(clean) + z95 * se_c
is_correct(iid, 'not-below', part=4)
ex._rec(bound_c > 0.40, 'e-eval-report: the clean bound is above 0.40 before any margin', str(bound_c))
say(iid, 'prose', '40%', '95%', 10, 250)
say(iid, 'question', 81, 1.645, part=0)
say(iid, 'feedback.correct', '81/250', float(pv1), 0.676, 250, round(se1, 4), 1.645, round(float(pv1) + z95 * se1, 4), part=0)
say(iid, 'feedback.byKey.two', 1.96, 1.645, part=0)
say(iid, 'feedback.byKey.margin', 10, part=0)
say(iid, 'feedback.byKey.noroot', 250, part=0)
b1 = round(float(pv1) + z95 * se1, 4)
say(iid, 'widget.options[0].text', b1, 0.10, round(b1 + 0.10, 4), 0.40, part=1)
say(iid, 'widget.options[1].text', float(pv1), 0.40, part=1)
say(iid, 'widget.options[1].why', 0.40, part=1)
say(iid, 'widget.options[2].text', b1, 0.40, part=1)
say(iid, 'widget.options[2].why', 10, round(b1 + 0.10, 4), part=1)
say(iid, 'widget.options[3].text', '40%', part=1)
say(iid, 'widget.options[3].why', float(pv1), part=1)
say(iid, 'feedback.correct', b1, 0.10, round(b1 + 0.10, 4), 0.40, part=1)
say(iid, 'feedback.generic', 0.40, part=1)
say(iid, 'question', strong, 250, only_s, only_p, part=2)
say(iid, 'feedback.correct', only_s - only_p, 250, round(gap_se, 5),
    F(only_s - only_p, n_t), part=2)
say(iid, 'feedback.generic', only_s + only_p, only_p, only_s, 250, part=2)
say(iid, 'feedback.byKey.mcnemar', only_s - only_p, 250, only_s + only_p, part=2)
say(iid, 'question', n_c, 250, c_c, part=3)
say(iid, 'feedback.correct', strong, c_c, 250, n_c, strong - c_c, n_t - n_c, clean, part=3)
say(iid, 'feedback.byKey.keep', c_c, strong, n_c, 250, part=3)
say(iid, 'feedback.byKey.all', n_t - n_c, 250, part=3)
say(iid, 'question', n_t - n_c, '95%', round(bound_c, 4), part=4)
say(iid, 'widget.options[0].text', round(bound_c, 4), 0.40, part=4)
say(iid, 'widget.options[1].text', clean, 0.40, part=4)
say(iid, 'widget.options[2].why', 0.40, part=4)
say(iid, 'feedback.correct', clean, 0.65, n_t - n_c, round(se_c, 5), 1.645, round(bound_c, 4), 0.40, part=4)
shown_c = clean + F(1645, 1000) * F(3216, 100000)
ex._rec(round(float(shown_c), 4) == round(bound_c, 4), 'e-eval-report part 4: 0.35 + 1.645 x 0.03216 rounds to the bound 0.4029', str(float(shown_c)))
say(iid, 'feedback.generic', 0.40, part=4)
gain = F(only_s - only_p, n_t)
say(iid, 'explain.text', gain)
ex._rec(3.5 < float(gain) / gap_se < 4, 'e-eval-report: the gain is nearly four paired standard errors', str(float(gain) / gap_se))

# ------------------------------------------------------------------ code items, run in CPython as the page runs them
with open(os.path.join(APP, 'js', 'engine', 'widgets', 'code.js'), encoding='utf8') as f:
    _js = f.read()
JUDGE_SRC = re.search(r'(def __zq_judge\(.*?)`;', _js, re.S).group(1)
_jns = {}
exec(JUDGE_SRC, _jns)
zq_judge = _jns['__zq_judge']


class TO(Exception):
    pass


def _alarm(*a):
    raise TO()


signal.signal(signal.SIGALRM, _alarm)
TIMES = {}


def run_page(src, w, cases, tag=None, cwd=None, swap=None):
    """One namespace: ZQ_LIB, the prelude, the code, then each case's setup and call in order. `swap` replaces names
    after the code loads (route B puts a second implementation in place of the learner's functions)."""
    here = os.getcwd()
    if cwd:
        os.chdir(cwd)
    out = []
    try:
        ns = {'__learner_source__': src}
        exec(ZQ_LIB, ns)
        exec(w.get('prelude', ''), ns)
        try:
            exec(src, ns)
        except Exception:
            return ['load-error'] * len(cases)
        if swap:
            swap(ns)
        for k, c in enumerate(cases):
            signal.setitimer(signal.ITIMER_REAL, 5.0 + w.get('budget', 0) / 1000)
            try:
                t0 = time.perf_counter()
                if c.get('setup'):
                    exec(c['setup'], ns)
                with np.errstate(all='ignore'):
                    got = eval(c['call'], ns)
                if tag:
                    TIMES[(tag, k + 1)] = time.perf_counter() - t0
                tol = c.get('tol')
                tl = (tol.get('rel', 0), tol.get('abs', 0)) if tol else None
                want = eval(c['expect'], {**ns})
                out.append('ok' if zq_judge(got, want, c.get('compare', 'equal'), tl) == 1.0 else 'fail')
            except TO:
                out.append('timeout')
            except Exception:
                out.append('error')
            finally:
                signal.setitimer(signal.ITIMER_REAL, 0)
    finally:
        os.chdir(here)
    return out


def code_checks(iid, cwd=None, swap=None):
    w = node(W(iid))
    sol = run_page(w['solution'], w, w['tests'], tag=iid, cwd=cwd)
    ex._rec(all(r_ == 'ok' for r_ in sol), f'{iid}: solution passes all {len(sol)} hidden tests', str(sol))
    sol_ex = run_page(w['solution'], w, w['examples'], cwd=cwd)
    ex._rec(all(r_ == 'ok' for r_ in sol_ex), f'{iid}: solution passes the examples', str(sol_ex))
    st = run_page(w['starter'], w, w['tests'], cwd=cwd)
    ex._rec(all(r_ != 'ok' for r_ in st), f'{iid}: starter fails all {len(st)} hidden tests', str(st))
    ex._rec(f'runs {len(w["tests"])} hidden tests' in w['how'], f'{iid}: how names {len(w["tests"])} tests', '')
    ex._rec(len(w['mutants']) >= 2, f'{iid}: at least two mutants', '')
    for m_ in w['mutants']:
        res = run_page(m_['source'], w, w['tests'], cwd=cwd)
        first = next((k + 1 for k, r_ in enumerate(res) if r_ != 'ok'), None)
        ex._rec(first == m_['test'], f'{iid}: mutant first fails test {m_["test"]} ({m_["symptom"][:50]})', str(res))
    fbk = node(P(iid) + '.feedback').get('byKey', {})
    firsts = {m_['test'] for m_ in w['mutants']}
    for kk in fbk:
        n_ = int(kk.split('-')[1])
        ex._rec(1 <= n_ <= len(w['tests']), f'{iid}: byKey {kk} names a real test', '')
        ex._rec(n_ in firsts, f'{iid}: byKey {kk} is the first failure of some mutant, so a learner can reach it', '')
    for t_ in sorted(firsts):
        ex._rec(f'test-{t_}' in fbk, f'{iid}: test {t_}, some mutant\'s first failure, has a byKey line', '')
    if swap:
        rb = run_page('', w, w['tests'] + w['examples'], cwd=cwd, swap=swap)
        ex._rec(all(r_ == 'ok' for r_ in rb), f'{iid}: route B reproduces every expect', str(rb))
    slow = max(v for (t, _), v in TIMES.items() if t == iid)
    ex._rec(slow < (5 + w.get('budget', 0) / 1000) / 3, f'{iid}: the slowest case takes {slow:.3f} s, under a third of its limit', '')
    return w


def reward_route_b(ns):
    """A second value iteration, written from the item's rules: states and actions indexed, values in a NumPy array,
    the Bellman backup taken as one vectorised step per sweep."""
    def solve(world, gamma, sweeps):
        S = list(world)
        pos = {s: i for i, s in enumerate(S)}
        V = np.zeros(len(S))
        for _ in range(sweeps):
            new = np.empty(len(S))
            for s in S:
                new[pos[s]] = max(r + (gamma * V[pos[s2]] if not done else 0.0) for (s2, r, done) in world[s].values())
            V = new
        return {s: float(V[pos[s]]) for s in S}

    def follow(world, V, gamma, start, max_steps):
        path, s = [start], start
        for _ in range(max_steps):
            acts = list(world[s].values())
            qs = [r + (0.0 if done else gamma * V[s2]) for (s2, r, done) in acts]
            k = qs.index(max(qs))                      # the first of the best
            s2, _, done = acts[k]
            path.append(s2)
            s = s2
            if done:
                return path, True
        return path, False

    def shape(world, phi, gamma):
        out = {}
        for s in world:
            out[s] = {}
            for a in world[s]:
                s2, r, done = world[s][a]
                pot2 = 0.0 if done else phi[s2]
                out[s][a] = (s2, r - phi[s] + gamma * pot2, done)
        return out
    ns['solve_values'] = solve
    ns['follow_best'] = follow
    ns['shaped'] = shape


iid = 'e-reward-fix'
code_checks(iid, cwd=DATA, swap=reward_route_b)
g95 = 0.95
loop = g95 / (1 - g95 ** 2)
headoff = 10 * g95 ** 3
ex._rec(loop > headoff and 0.8 / (1 - 0.64) < 10 * 0.8 ** 3, 'e-reward-fix: the coin loop beats the goal at 0.95, not at 0.8', f'{loop} {headoff}')
say(iid, 'widget.how', 13, 1, 2, 3, 0.95, 0.8, 5)
code_ns = {}
exec(node(W(iid))['prelude'], code_ns)
ex._rec(code_ns['PHI2'][5] == 2 and code_ns['PHI'][5] == 0, 'e-reward-fix: PHI2 gives the goal 2, PHI gives it 0', '')
say(iid, 'prose', 1)

toy_models = I3.load_toy(os.path.join(DATA, 'interp-toy-sparsity.json'))


def toy_route_b(ns):
    """interp_ops_l3, the frozen module, in place of the learner's functions."""
    def loss(Wm, b, x, imp):
        out = I3.toy_forward(Wm, b, x)
        return float(np.mean(((x - out) ** 2 * imp).sum(1)))

    def table(models, threshold=0.5):
        rows = []
        for S_, Wm, b in models:
            keep = I3.feature_norms(Wm) > threshold
            rows.append((S_, I3.count_represented(Wm, threshold), round(float(np.mean(I3.feature_dimensionality(Wm)[keep])), 2)))
        return rows
    ns['toy_loss'] = loss
    ns['dimensionality'] = I3.feature_dimensionality
    ns['figure_table'] = table


iid = 'e-toy-figure'
code_checks(iid, cwd=DATA, swap=toy_route_b)
x7 = I3.toy_batch(np.random.default_rng(7), 2000, 5, 0.9)
Wm9, b9 = toy_models[0.9]
l1 = I3.toy_loss_grad(Wm9, b9, x7, 0.9 ** np.arange(5))[0]
exp2 = eval(node(W(iid))['tests'][1]['expect'])
ex._rec(abs(l1 - exp2) < 1e-12, 'e-toy-figure test 2: the loss matches interp_ops_l3.toy_loss_grad', f'{l1} {exp2}')
counts = [I3.count_represented(toy_models[s][0]) for s in sorted(toy_models)]
ex._rec(counts == [2, 4, 5, 5, 5], 'e-toy-figure: the supplied models store 2, 4, 5, 5, 5 features', str(counts))
means = []
for s in sorted(toy_models):
    Wm = toy_models[s][0]
    keep = I3.feature_norms(Wm) > 0.5
    means.append(float(I3.feature_dimensionality(Wm)[keep].mean()))
ex._rec(all(abs(m - round(m, 2)) < 0.004 for m in means), 'e-toy-figure: no mean D sits near a rounding edge', str(means))
say(iid, 'prose', 5, 2, 0.9)
say(iid, 'widget.how', 9, 0.9, 2000, 7, 2, 1, 0.6, 0.5, 0.7)
say(iid, 'question', 0.5, 2)
say(iid, 'feedback.byKey.test-9', 0.5)

# ------------------------------------------------------------------ exam-wide checks
allw = {(it['id'], None, w_['id']) for it in items if 'widget' in it for w_ in it['widget'].get('wrong', [])}
allw |= {(it['id'], k, w_['id']) for it in items for k, pt in enumerate(it.get('parts', [])) for w_ in pt['widget'].get('wrong', [])}
ex._rec(allw <= CHECKED, f'every one of the {len(allw)} numeric slips is recomputed', str(sorted(allw - CHECKED)))
ramp = {dd: sum(1 for it in items if it['difficulty'] == dd) for dd in (2, 3, 4, 5)}
ex._rec(ramp == {2: 6, 3: 15, 4: 6, 5: 3} and len(items) == 30, f'ramp {ramp} for 30 items', '')
pace = sum(it['pace'] for it in items)
ex._rec(pace / 60 <= doc['minutes'] - 5, f'paces add to {pace / 60:.1f} min, inside the {doc["minutes"]} minutes with slack', '')
skills_used = {s for it in items for s in it['skills']}
ex._rec(skills_used == set(doc['skills']) and all(sum(s in it['skills'] for it in items) >= 2 for s in doc['skills']),
        'every one of the 13 skills is tested by two items or more', '')
ex.check_wrongs()
ex.report()
