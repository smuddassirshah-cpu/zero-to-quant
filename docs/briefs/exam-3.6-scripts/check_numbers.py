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
iid = 'e-induction-offset'
k_ind = next(k for k in range(2, 30) if k - 1 == 9)          # an induction head attends to i - k + 1
key(iid, k_ind)
wrong(iid, 'same', next(k for k in range(2, 30) if k == 9))   # a same-token head attends to i - k
seq = [0] + list(range(11, 21)) * 2                            # BOS, k = 10 tokens, then the same 10
ex._rec(all(seq[i - 9] == seq[i - 10 + 1] for i in range(11, 21)), 'e-induction-offset: with k = 10, position i - 9 is the token after the earlier copy', '')
say(iid, 'prose', 9)
say(iid, 'feedback.correct', 1, 9, 10)
say(iid, 'feedback.byKey.same', 9)
say(iid, 'explain.text', 10)

iid = 'e-pairs-on'
p_on = F(1, 100)
npairs = sum(1 for i in range(100) for j in range(i + 1, 100))
key(iid, npairs * p_on ** 2, nd=3)
wrong(iid, 'ordered', 2 * npairs * p_on ** 2)
wrong(iid, 'square', 100 * 100 * p_on ** 2)
say(iid, 'prose', 100, 0.01)
say(iid, 'feedback.correct', 100, 99, npairs, 0.01, p_on ** 2, npairs * p_on ** 2)
say(iid, 'feedback.byKey.ordered', 2 * npairs * p_on ** 2)
say(iid, 'feedback.byKey.square', 100)
say(iid, 'explain.text', npairs * p_on ** 2, 1 / p_on ** 2)
ex.claim(npairs == 100 * 99 // 2, 'e-pairs-on: 100 x 99/2 pairs', covers=[99 / 2])

iid = 'e-patched-value'
cl, co, sh = F(3), F(-4), F(35, 100)
pv_ = co + sh * (cl - co)
ex._rec((pv_ - co) / (cl - co) == sh, 'e-patched-value: the patched value gives back the share 0.35', '')
key(iid, pv_)
wrong(iid, 'clean', sh * cl)
wrong(iid, 'fromclean', cl - sh * (cl - co))
wrong(iid, 'nocorr', co + sh * cl)
wrong(iid, 'abs', -pv_)
say(iid, 'prose', 3.0, -4.0, 0.35)
say(iid, 'feedback.correct', -4.0, 3.0, 0.35, cl - co, pv_)
say(iid, 'feedback.generic', cl - co)
say(iid, 'feedback.byKey.clean', sh * cl, 0.35)
say(iid, 'feedback.byKey.fromclean', cl - sh * (cl - co))
say(iid, 'feedback.byKey.nocorr', -4.0, 0.35, cl - co, 3.0)
say(iid, 'feedback.byKey.abs', -4.0, 0.35)
say(iid, 'explain.text', 0.35, pv_)

iid = 'e-interaction-loo'
y0 = F(0)
yA = y0 + F(1)            # A alone gains 1.0
yB = F(5)                 # any value: the interaction does not depend on it
yAB = yB + F(3)           # dropping A from both costs 3.0
inter = yAB - yA - yB + y0
key(iid, inter)
wrong(iid, 'sum', (yAB - yB) + (yA - y0))
wrong(iid, 'sign', -inter)
wrong(iid, 'loo', yAB - yB)
say(iid, 'prose', 1.0, 3.0)
say(iid, 'feedback.correct', yAB - yB, yA - y0, inter)
say(iid, 'feedback.byKey.loo', yAB - yB)
say(iid, 'explain.text', yAB - yB, yA - y0, inter)

iid = 'e-potential-back'
gg, phs, Fb = F(8, 10), F(-3), F(5, 10)
phi2 = (Fb + phs) / gg
ex._rec(gg * phi2 - phs == Fb, 'e-potential-back: the bonus with this potential is 0.5', '')
key(iid, phi2, nd=3)
wrong(iid, 'sign', round(float((Fb - phs) / gg), 3))
wrong(iid, 'nogamma', Fb + phs)
wrong(iid, 'times', round(float((Fb + phs) * gg), 3))
wrong(iid, 'abs', round(float(-phi2), 3))
say(iid, 'prose', 0.8, -3, 0.5)
say(iid, 'feedback.correct', 0.8, 0.5, 3, Fb + phs, round(float(phi2), 3))
say(iid, 'feedback.byKey.sign', -3, Fb + phs)
say(iid, 'feedback.byKey.nogamma', Fb + phs, 0.8)
say(iid, 'feedback.byKey.abs', Fb + phs)
say(iid, 'explain.text', round(float(phi2), 3), -3)

iid = 'e-classes-from-loss'
Vc = next(v for v in range(2, 5000) if abs(math.log(v) - 6.6846) < 5e-5)
key(iid, Vc)
wrong(iid, 'bits', 2 ** 6.6846)
say(iid, 'prose', 6.6846)
say(iid, 'feedback.correct', 6.6846, Vc)
say(iid, 'feedback.byKey.bits', 6.6846)
say(iid, 'explain.text', Vc)

# ------------------------------------------------------------------ difficulty 3
iid = 'e-constant-write'
s05, wv = F(1, 2), [F(2), F(-1), F(1)]


def direct(p):
    m = sum(p) / len(p)
    return sum((x - m) / s05 * w for x, w in zip(p, wv))


p1v, p2v = [F(2)] * 3, [F(1), F(0), F(-1)]
key(iid, direct(p1v) + direct(p2v))
wrong(iid, 'nocentre', sum(x / s05 * w for x, w in zip(p1v, wv)) + sum(x / s05 * w for x, w in zip(p2v, wv)))
wrong(iid, 'noscale', sum(x * w for x, w in zip(p2v, wv)))
ex._rec(direct(p1v) == 0 and direct(p2v) == 2, 'e-constant-write: the constant part contributes 0, the other 2', '')
say(iid, 'prose', 0.5)
say(iid, 'feedback.correct', 2, direct(p2v), 2.0)
say(iid, 'feedback.byKey.noscale', 0.5)
say(iid, 'explain.text', direct(p2v))

iid = 'e-tied-lens'
emb = {'A': (1.0, 0.0), 'B': (0.0, 1.0), 'C': (0.6, 0.8)}
logit = {t: sum(a * b for a, b in zip(emb[t], emb['C'])) for t in 'ABC'}
zsum = sum(math.exp(v) for v in logit.values())
pc = math.exp(logit['C']) / zsum
key(iid, pc, nd=4)
wrong(iid, 'uniform', round(1 / 3, 4))
wrong(iid, 'B', round(math.exp(logit['B']) / zsum, 4))
wrong(iid, 'raw', logit['C'])
say(iid, 'prose', 0.6, 0.8)
say(iid, 'feedback.correct', logit['A'], logit['B'], round(math.exp(1), 4), round(zsum, 4), round(pc, 4))
shown(iid, lambda a, b: a / b, (round(math.exp(1), 4), round(zsum, 4)), exact=(math.exp(1), zsum))
say(iid, 'feedback.byKey.B', round(math.exp(logit['B']) / zsum, 4))
say(iid, 'explain.text', round(pc, 4))

iid = 'e-shifting-head'
att = {3: F(7, 10), 4: F(3, 10)}
out = {}
for t, wgt in att.items():
    out[(t + 1) % 5] = out.get((t + 1) % 5, 0) + wgt
key(iid, out.get(0, 0))
wrong(iid, 'copy', att.get(0, 0))
wrong(iid, 'which', out[4])
say(iid, 'prose', 0.7, 0.3)
say(iid, 'feedback.correct', 0.3)
say(iid, 'feedback.byKey.which', 0.7)
say(iid, 'explain.text', 0.3)

iid = 'e-patch-together'
sa, sb, sab = F(30, 100), F(25, 100), F(90, 100)
key(iid, sab - (sa + sb))
wrong(iid, 'sum', sa + sb)
wrong(iid, 'left', 1 - sab)
wrong(iid, 'max', sab - sa)
say(iid, 'prose', 0.30, 0.25, 0.90)
say(iid, 'feedback.correct', 0.90, 0.30, 0.25, sab - sa - sb)
say(iid, 'feedback.byKey.sum', sa + sb)
say(iid, 'feedback.byKey.left', 1 - sab)
say(iid, 'explain.text', sab - sa - sb)

iid = 'e-exponent-from-percent'
alpha_ = -math.log(0.95) / math.log(2)
ex._rec(abs(2 ** (-alpha_) - 0.95) < 1e-12, 'e-exponent-from-percent: doubling N leaves 0.95 of the loss', '')
key(iid, alpha_, nd=4)
wrong(iid, 'pct', 0.05)
wrong(iid, 'ln', round(-math.log(0.95), 4))
wrong(iid, 'decade', round(-math.log(0.95) / math.log(10), 4))
wrong(iid, 'gain', round(math.log(1.05) / math.log(2), 4))
say(iid, 'prose', '5%')
say(iid, 'feedback.correct', 0.95, round(alpha_, 4))
say(iid, 'feedback.byKey.pct', 0.05, 0.95)
say(iid, 'feedback.byKey.ln', 0.95)
say(iid, 'feedback.byKey.decade', 0.95)
say(iid, 'feedback.byKey.gain', '5%', 0.95, 1.05)
say(iid, 'explain.text', round(alpha_, 4), '5%')
ex.claim(abs(1 - 2 ** (-alpha_) - 0.05) < 1e-12, 'e-exponent-from-percent: 5% off each doubling', covers=[0.05])

iid = 'e-huber-tenfold'
dl = 1e-3


def huber(r):
    return r * r / 2 if abs(r) <= dl else dl * (abs(r) - dl / 2)


lo_, hi_ = 2 * dl, 1.0
for _ in range(200):
    mid = (lo_ + hi_) / 2
    lo_, hi_ = (mid, hi_) if mid * mid / 2 < 10 * huber(mid) else (lo_, mid)
key(iid, lo_ / dl, nd=2)
wrong(iid, 'nohalf', next(r for r in range(1, 100) if r * r / 2 == 10 * r))
wrong(iid, 'small', round(10 - math.sqrt(90), 2))
ex._rec(10 - math.sqrt(90) < 1, 'e-huber-tenfold: the small root lies inside the band', '')
say(iid, 'prose', '10^{-3}')
say(iid, 'question', '10^{-3}', 10)
say(iid, 'feedback.correct', 10, 20, '10^{-3}')
say(iid, 'feedback.byKey.nohalf', 20, 10)
say(iid, 'feedback.byKey.small', round(10 - math.sqrt(90), 2))
ex.claim(abs(lo_ - 0.01949) < 5e-6 and abs(math.exp(lo_) - 1.02) < 0.001, 'e-huber-tenfold: r = 19.49 x 10^-3, a run about 2% off',
         covers=[round(lo_, 5), 0.02])

iid = 'e-seeds-in-budget'
per_run = F(42, 10) * 10 ** 8 / (F(21, 10) * 10 ** 9)
budget_s, cells = 2 * 60, 5 * 4
key(iid, F(budget_s) / (cells * per_run))
wrong(iid, 'nocells', F(budget_s) / per_run)
wrong(iid, 'mins', F(2) / (cells * per_run))
say(iid, 'prose', 2, 5, 4, '4.2 \\times 10^{8}', '2.1 \\times 10^{9}')
ex.claim(per_run == F(1, 5), 'e-seeds-in-budget: one run takes 0.2 s', covers=[4.2e8, 2.1e9])
say(iid, 'feedback.correct', per_run, budget_s, cells, F(budget_s, cells), F(budget_s) / (cells * per_run))
say(iid, 'feedback.generic', budget_s, cells)
say(iid, 'feedback.byKey.nocells', F(budget_s) / per_run, cells)
say(iid, 'feedback.byKey.mins', budget_s)
say(iid, 'explain.text', F(budget_s) / (cells * per_run))

iid = 'e-sd-for-claim'
zsum_ = 2.802
lo_s, hi_s = 0.0, 5.0
for _ in range(200):                  # the largest sd whose detectable gain is at most 0.5
    mid = (lo_s + hi_s) / 2
    lo_s, hi_s = (mid, hi_s) if zsum_ * mid / math.sqrt(4) <= 0.5 else (lo_s, mid)
key(iid, lo_s, nd=3)
wrong(iid, 'nosqrt', round(0.5 / zsum_, 3))
wrong(iid, 'times', round(0.5 * zsum_ / 2, 4))
wrong(iid, 'n', round(0.5 * 4 / zsum_, 3))
from statistics import NormalDist  # noqa: E402
ex.claim(abs(NormalDist().inv_cdf(1 - 0.05 / 2) + NormalDist().inv_cdf(0.8) - 2.802) < 0.0005,
         'e-sd-for-claim: z at 0.975 plus z at 0.8 is 2.802', covers=[1 - 0.05 / 2, 0.8])
say(iid, 'prose', 0.5, 4, 2.802, '80%', '5%')
say(iid, 'question', 4, 0.5)
say(iid, 'feedback.correct', 2.802, 4, 0.5, round(lo_s, 3))
say(iid, 'feedback.generic', 0.5, 4)
say(iid, 'feedback.byKey.nosqrt', 4, 2)
say(iid, 'feedback.byKey.times', 2.802)
say(iid, 'explain.text', round(lo_s, 3), 4, 0.5)

iid = 'e-bonferroni-count'
pbest = F(4, 1000)
mmax = max(m for m in range(1, 1000) if pbest <= F(5, 100) / m)
key(iid, mmax)
wrong(iid, 'up', mmax + 1)
say(iid, 'prose', 0.004, '5%', 0.05)
say(iid, 'feedback.correct', 0.004, 0.05, F(5, 100) / pbest, mmax, round(0.05 / mmax, 5))
say(iid, 'feedback.generic', 0.004, 0.05)
say(iid, 'feedback.byKey.up', mmax + 1, 0.05, round(0.05 / (mmax + 1), 5), 0.004)
say(iid, 'explain.text', mmax)

iid = 'e-passk-reaches-one'
n12, c3 = 12, 3


def pk(k):
    return 1 - F(math.comb(n12 - c3, k), math.comb(n12, k))


kmin = next(k for k in range(1, n12 + 1) if pk(k) >= F(9, 10))
key(iid, kmin)
wrong(iid, 'five', kmin - 1)
wrong(iid, 'replace', next(k for k in range(1, 60) if 1 - (1 - F(c3, n12)) ** k >= F(9, 10)))
wrong(iid, 'inverse', int(1 / F(c3, n12)))
ex._rec(pk(kmin - 1) < F(9, 10) <= pk(kmin), 'e-passk-reaches-one: pass@6 reaches 0.9 and pass@5 does not', '')
say(iid, 'prose', 12, 3)
say(iid, 'question', 0.9)
say(iid, 'feedback.correct', math.comb(9, 6), math.comb(12, 6), kmin,
    round(float(1 - pk(kmin)), 4), round(float(pk(kmin)), 4), math.comb(9, 5), math.comb(12, 5), round(float(1 - pk(5)), 4), round(float(pk(5)), 4), 5)
say(iid, 'feedback.generic', 0.9)
say(iid, 'feedback.byKey.five', math.comb(9, 5), math.comb(12, 5), round(float(pk(5)), 4), 0.9)
say(iid, 'feedback.byKey.replace', 9, 0.75, 0.9, 12)
say(iid, 'feedback.byKey.inverse', 0.25, 4, '126/495', round(float(pk(4)), 4))
say(iid, 'explain.text', 0.9, kmin, 12, 3, 0.25)

iid = 'e-rate-for-deployment'
lo_d, hi_d = 0.0, 1e-3
for _ in range(300):
    mid = (lo_d + hi_d) / 2
    lo_d, hi_d = (mid, hi_d) if (1 - mid) ** 2500 >= 0.9 else (lo_d, mid)
lo_t, hi_t = 0.0, 1e-2
for _ in range(300):
    mid = (lo_t + hi_t) / 2
    lo_t, hi_t = (mid, hi_t) if (1 - mid) ** 2500 >= 0.1 else (lo_t, mid)
key(iid, lo_d * 1e5, nd=2)
wrong(iid, 'approx', 0.1 / 2500 * 1e5)
wrong(iid, 'tenth', round(lo_t * 1e5, 2))
say(iid, 'prose', 2500, '10%')
say(iid, 'question', '10^{-5}')
say(iid, 'feedback.correct', 2500, 0.9, '1/2500', round(lo_d * 1e5, 2), '10^{-5}')
say(iid, 'feedback.generic', 2500, 0.9)
say(iid, 'feedback.byKey.approx', '0.1/2500', '1/2500')
say(iid, 'feedback.byKey.tenth', '10%', 2500, 0.1, 0.9)
ex.claim(abs(lo_d - 4.21e-5) < 5e-8 and abs(3 / lo_d - 71000) < 500, 'e-rate-for-deployment: 4.21e-5, and 3/p is near 71,000',
         covers=[round(lo_d, 8), 71000])
say(iid, 'explain.text', 71000, '10^{-5}', 4.21)

iid = 'e-debate-budget'
checks = 12
rounds_ = checks - 1
longest = max(n for n in range(1, 10000) if math.ceil(math.log2(n)) <= rounds_)
key(iid, longest)
wrong(iid, 'twelve', 2 ** checks)
wrong(iid, 'ten', 2 ** (rounds_ - 1))
say(iid, 'prose', 12)
say(iid, 'feedback.correct', 12, 11, longest)
say(iid, 'feedback.byKey.twelve', 2 ** checks, 12, 13)
say(iid, 'feedback.byKey.ten', 2 ** (rounds_ - 1), 10, 11)
say(iid, 'explain.text', 12, longest)

iid = 'e-student-from-pgr'
wk, ce, pgr = F(54, 100), F(84, 100), F(4, 10)
stud = wk + pgr * (ce - wk)
ex._rec((stud - wk) / (ce - wk) == pgr, 'e-student-from-pgr: the student recovers 0.4 of the gap', '')
key(iid, stud)
wrong(iid, 'ofceiling', round(float(pgr * ce), 2))
wrong(iid, 'fromtop', ce - pgr * (ce - wk))
wrong(iid, 'ofweak', round(float(wk * (1 + pgr)), 2))
say(iid, 'prose', '54%', '84%', '40%')
say(iid, 'feedback.correct', 0.54, 0.84, 0.4, ce - wk, stud)
say(iid, 'feedback.generic', 0.4, 0.54, 0.84)
say(iid, 'feedback.byKey.ofceiling', round(float(pgr * ce), 2), 0.4)
say(iid, 'feedback.byKey.fromtop', 0.4)
say(iid, 'feedback.byKey.ofweak', '40%')
say(iid, 'explain.text', stud, 100 * (stud - wk), 100 * (ce - stud), 100 * (ce - wk))

iid = 'e-masked-share'
T = 64
masked = sum(1 for i in range(T) for j in range(T) if j > i)
key(iid, F(masked, T * T), nd=4)
wrong(iid, 'half', F(1, 2))
wrong(iid, 'diag', F(sum(1 for i in range(T) for j in range(T) if j >= i), T * T))
say(iid, 'prose', 64)
say(iid, 'question', 64)
say(iid, 'feedback.correct', 63, 64, masked, '2016/4096', round(masked / T ** 2, 4))
say(iid, 'explain.text', round(masked / T ** 2, 4))
ex.claim(masked == T * (T - 1) // 2, 'e-masked-share: 64 x 63/2 masked', covers=[(T - 1) / 2])

iid = 'e-pooled-rows'
firms, days, t_pool = 80, 250, 9.6
rows = firms * days
t_day = t_pool * math.sqrt(days / rows)
key(iid, t_day, nd=2)
wrong(iid, 'n', t_pool * days / rows)
wrong(iid, 'days', t_pool / math.sqrt(days))
wrong(iid, 'keep', t_pool)
say(iid, 'prose', rows, firms, days, t_pool)
say(iid, 'feedback.correct', days, rows, round(math.sqrt(rows / days), 3), t_pool, round(t_day, 2))
say(iid, 'feedback.byKey.n', firms)
say(iid, 'feedback.byKey.keep', t_pool, firms)
say(iid, 'explain.text', t_pool, round(t_day, 2), 2)

# ------------------------------------------------------------------ difficulty 4
iid = 'e-sae-two-codes'
d1, d2 = np.array([1.0, 0.0]), np.array([0.6, 0.8])
hh = np.array([1.1, 0.4])


def sae_cost(f, lam):
    rec = f[0] * d1 + f[1] * d2
    return float(np.sum((hh - rec) ** 2) + lam * (f[0] + f[1])), rec


cA, recA = sae_cost((0.8, 0.5), 0.3)
cB, recB = sae_cost((1.1, 0.0), 0.3)
key(iid, cA, part=0, nd=2)
wrong(iid, 'nolam', round(float(np.sum((hh - recA) ** 2)), 2), part=0)
wrong(iid, 'count', 0.3 * 2, part=0)
key(iid, cB, part=1, nd=2)
errB = float(np.sum((hh - recB) ** 2))
wrong(iid, 'mean', round(errB / 2 + 0.3 * 1.1, 2), part=1)
wrong(iid, 'nolam', round(errB, 2), part=1)
lam_lo, lam_hi = 0.0, 5.0
for _ in range(200):
    mid = (lam_lo + lam_hi) / 2
    lam_lo, lam_hi = (mid, lam_hi) if sae_cost((0.8, 0.5), mid)[0] <= sae_cost((1.1, 0.0), mid)[0] else (lam_lo, mid)
key(iid, lam_lo, part=2, nd=1)
wrong(iid, 'mean', round((errB / 2) / (1.3 - 1.1), 1), part=2)
ex._rec(np.allclose(recA, hh), 'e-sae-two-codes: code A reconstructs h exactly', '')
say(iid, 'prose', 0.6, 0.8, 1.1, 0.4, 0.5)
say(iid, 'question', 0.3, part=0)
say(iid, 'feedback.correct', 0.8, 0.5, 1.1, 0.4, 0.3, round(cA, 2), part=0)
say(iid, 'feedback.byKey.nolam', 0.3, 1.3, part=0)
say(iid, 'feedback.byKey.count', 0.8, 0.5, part=0)
say(iid, 'question', 0.3, part=1)
say(iid, 'feedback.correct', 1.1, 0.4, round(errB, 2), 0.3, round(0.3 * 1.1, 2), round(cB, 2), part=1)
say(iid, 'feedback.byKey.nolam', 0.3, 1.1, round(0.3 * 1.1, 2), part=1)
say(iid, 'feedback.correct', 1.3, round(errB, 2), 1.1, 0.2, round(lam_lo, 1), part=2)
say(iid, 'feedback.byKey.mean', round(errB / 2, 2), round(errB, 2), part=2)
say(iid, 'explain.text', round(lam_lo, 1), round(errB, 2))

iid = 'e-mean-ablation-stream'
outs = [(F(2), F(0)), (F(0), F(2)), (F(2), F(2)), (F(0), F(0))]
mean_out = tuple(sum(o[k] for o in outs) / 4 for k in range(2))
x3, head3, wr = (F(3), F(1)), outs[2], (F(1), F(1))
zero_x = tuple(a - b for a, b in zip(x3, head3))
mean_x = tuple(a - b + c for a, b, c in zip(x3, head3, mean_out))
x4, head4 = (F(1), F(3)), outs[3]
zero_x4 = tuple(a - b for a, b in zip(x4, head4))
mean_x4 = tuple(a - b + c for a, b, c in zip(x4, head4, mean_out))
rd = lambda v: sum(a * b for a, b in zip(v, wr))  # noqa: E731
key(iid, rd(zero_x), part=0)
wrong(iid, 'full', rd(x3), part=0)
wrong(iid, 'mean', rd(mean_x), part=0)
key(iid, rd(mean_x), part=1)
wrong(iid, 'zero', rd(zero_x), part=1)
wrong(iid, 'full', rd(x3), part=1)
key(iid, rd(mean_x4), part=2)
wrong(iid, 'zero', rd(zero_x4), part=2)
wrong(iid, 'write', rd(mean_out), part=2)
ex._rec(head4 == (0, 0) and mean_out == (1, 1) and mean_x4 == (2, 4), 'e-mean-ablation-stream: at the fourth position mean ablation gives the stream (2, 4)', '')
say(iid, 'prose', 2, 3, 1)
say(iid, 'feedback.correct', 2, 1, -1, rd(zero_x), part=0)
say(iid, 'feedback.byKey.full', rd(x3), part=0)
say(iid, 'feedback.byKey.mean', rd(mean_x), part=0)
say(iid, 'feedback.correct', *mean_out, rd(mean_x), part=1)
say(iid, 'feedback.byKey.zero', rd(zero_x), part=1)
say(iid, 'feedback.byKey.full', rd(x3), part=1)
say(iid, 'question', 0, 1, 3, part=2)
say(iid, 'feedback.correct', 1, 3, 2, 4, rd(mean_x4), part=2)
say(iid, 'feedback.byKey.zero', rd(zero_x4), part=2)
say(iid, 'feedback.byKey.write', rd(mean_out), 1, 3, rd(x4), part=2)
say(iid, 'explain.text', rd(x3) - rd(zero_x), rd(x3) - rd(mean_x), rd(mean_out))

iid = 'e-loop-discount'
G1, pay, ring = 12, 3, 3          # goal, pad payout, cells in the ring


def ring_value(g, c=pay):          # the pad pays c on moves 3, 6, 9, ...: c g^2 + c g^5 + ... summed term by term
    return sum(c * g ** (t - 1) for t in range(ring, 4000, ring))


g_lo, g_hi = 0.01, 0.99
for _ in range(200):
    mid = (g_lo + g_hi) / 2
    g_lo, g_hi = (mid, g_hi) if G1 * mid ** 2 >= ring_value(mid) else (g_lo, mid)
key(iid, g_lo, part=0, nd=4)
wrong(iid, 'cube', round(g_lo ** 3, 4), part=0)
wrong(iid, 'square', round(math.sqrt(g_lo ** 3), 4), part=0)
wrong(iid, 'other', round((1 - g_lo ** 3) ** (1 / 3), 4), part=0)
ex._rec(abs(ring_value(0.9) - 3 * 0.9 ** 2 / (1 - 0.9 ** 3)) < 1e-9, 'e-loop-discount: the ring sum is c g^2/(1 - g^3)', '')
g95, G2 = 0.95, 28
ring95 = ring_value(g95)
kmax = max(k for k in range(2, 40) if G2 * g95 ** (k - 1) > ring95)
key(iid, kmax, part=1)
wrong(iid, 'nine', kmax + 1, part=1)
wrong(iid, 'seven', kmax - 1, part=1)
G3 = 9
c_lo, c_hi = 0.0, 10.0
for _ in range(200):
    mid = (c_lo + c_hi) / 2
    c_lo, c_hi = (mid, c_hi) if ring_value(g95, mid) <= G3 * g95 ** 2 else (c_lo, mid)
key(iid, c_lo, part=2, nd=2)
wrong(iid, 'square', round(G3 * (1 - g95 ** 2), 2), part=2)
wrong(iid, 'one', round(1 - g95 ** 3, 2), part=2)
say(iid, 'prose', 3)
say(iid, 'question', pay, 3, G1, 3, 2, 5, part=0)
say(iid, 'feedback.correct', pay, 2, 1 - g_lo ** 3, G1, 3, 0.25, 0.75, round(g_lo, 4), part=0)
say(iid, 'feedback.byKey.cube', round(g_lo ** 3, 4), part=0)
say(iid, 'feedback.byKey.other', 0.25, 0.75, part=0)
say(iid, 'feedback.byKey.square', 3, part=0)
say(iid, 'question', g95, G2, part=1)
say(iid, 'feedback.correct', 3, g95, 2, round(ring95, 2), G2, 7, round(G2 * g95 ** 7, 2), kmax, 8, round(G2 * g95 ** 8, 2), kmax + 1, part=1)
say(iid, 'feedback.generic', g95, part=1)
say(iid, 'feedback.byKey.nine', kmax + 1, G2, 8, round(G2 * g95 ** 8, 2), round(ring95, 2), part=1)
say(iid, 'feedback.byKey.seven', kmax, round(G2 * g95 ** 7, 2), round(ring95, 2), part=1)
say(iid, 'question', g95, G3, 2, part=2)
say(iid, 'feedback.generic', 3, part=2)
say(iid, 'feedback.correct', 2, 3, G3, g95, round(c_lo, 2), part=2)
say(iid, 'feedback.byKey.square', 2, 3, part=2)
say(iid, 'feedback.byKey.one', round(1 - g95 ** 3, 2), 3, G3, part=2)
say(iid, 'explain.text', round(g_lo, 4))

iid = 'e-l2-inside-adam'
w0, lr_, lam_, gd = 3.0, 0.002, 0.05, -0.1
g_ = lam_ * w0 + gd


def adam_first(grad):
    pp = np.array([w0])
    I3.adam_update(pp, np.array([grad]), np.zeros(1), np.zeros(1), 1, lr_, eps=0.0)
    return float(pp[0] - w0)


step_l2 = adam_first(g_)
key(iid, step_l2 * 1e3, part=0)
wrong(iid, 'nopen', adam_first(gd) * 1e3, part=0)
wrong(iid, 'prop', -lr_ * g_ * 1e3, part=0)
wrong(iid, 'uncorr', -lr_ * (0.1 * g_) / math.sqrt(0.001 * g_ ** 2) * 1e3, part=0)
decay = lr_ * lam_ * w0
key(iid, decay * 1e3, part=1, nd=4)
wrong(iid, 'adam', abs(step_l2) * 1e3, part=1)
key(iid, lam_ * w0 / (20 + lam_ * w0), part=2, nd=4)
wrong(iid, 'lam', lam_, part=2)
say(iid, 'prose', 3, 0.002, 0.05, 0.15)
say(iid, 'question', gd, '10^{-3}', part=0)
say(iid, 'feedback.correct', gd, lam_ * w0, g_, 0.002, '10^{-3}', 2, part=0)
say(iid, 'feedback.byKey.nopen', g_, part=0)
say(iid, 'feedback.byKey.prop', 0.002, g_, part=0)
say(iid, 'feedback.byKey.uncorr', 0.1, '\\sqrt{10}', 1, part=0)
say(iid, 'question', '10^{-3}', part=1)
say(iid, 'feedback.correct', 0.002, 0.05, 3, '3 \\times 10^{-4}', 0.3, '10^{-3}', part=1)
ex.claim(abs(decay - 3e-4) < 1e-18, 'e-l2-inside-adam: AdamW decays by 3e-4', covers=[3e-4])
say(iid, 'question', 20, part=2)
say(iid, 'feedback.correct', 20, lam_ * w0, 20 + lam_ * w0, round(lam_ * w0 / (20 + lam_ * w0), 4), part=2)
say(iid, 'feedback.byKey.lam', 0.05, lam_ * w0, 20 + lam_ * w0, part=2)
ex._rec(abs(abs(step_l2) / decay - 20 / 3) < 1e-9, 'e-l2-inside-adam: the step inside Adam is 6.7 times AdamW\'s decay', '')
say(iid, 'explain.text', round(abs(step_l2) / decay, 1), 2, '10^{-3}')

iid = 'e-ce-gradient'
zz = np.array([1000.0, 998.0, 997.0])
pz = np.exp(zz - logsumexp(zz))
grad = pz - np.array([1.0, 0.0, 0.0])
key(iid, grad[0], part=0, nd=4)
wrong(iid, 'noy', round(float(pz[0]), 4), part=0)
wrong(iid, 'sign', round(float(-grad[0]), 4), part=0)
key(iid, grad[1], part=1, nd=4)
wrong(iid, 'minus', round(float(pz[1] - 1), 4), part=1)
key(iid, float(grad.sum()), part=2)
wrong(iid, 'one', round(float(pz.sum())), part=2)
with np.errstate(over='ignore'):
    ex._rec(np.isinf(np.exp(np.float64(1000))), 'e-ce-gradient: e^1000 overflows float64', '')
say(iid, 'prose', 1000, 998, 997)
say(iid, 'feedback.correct', 1000, -2, -3, round(float(pz[0]), 4), round(float(grad[0]), 4), part=0)
say(iid, 'feedback.byKey.noy', round(float(pz[0]), 4), part=0)
say(iid, 'feedback.byKey.sign', round(float(pz[0]), 4), part=0)
say(iid, 'feedback.correct', round(float(pz[1]), 4), part=1)
say(iid, 'explain.text', 1000)

iid = 'e-costs-t'
md_, sd_, nd2, cost = F(40, 1000), F(50, 100), 256, F(10, 1000)
se_ = sd_ / 16
ex._rec(16 * 16 == nd2, 'e-costs-t: sqrt(256) = 16', '')
key(iid, md_ / se_, part=0, nd=2)
wrong(iid, 'nosqrt', md_ / sd_, part=0)
wrong(iid, 'n', round(float(md_ / (sd_ / nd2)), 2), part=0)
key(iid, (md_ - cost) / se_, part=1, nd=2)
wrong(iid, 'before', round(float(md_ / se_), 2), part=1)
wrong(iid, 'twice', (md_ - 2 * cost) / se_, part=1)
t_after = (md_ - cost) / se_
n_need = math.ceil((2 * sd_ / (md_ - cost)) ** 2)


def t_of(n):
    return (md_ - cost) / (sd_ / math.sqrt(n))


ex._rec(t_of(n_need - 1) < 2 <= t_of(n_need), 'e-costs-t: 1,112 days is the first to give t >= 2', f'{t_of(n_need - 1)} {t_of(n_need)}')
key(iid, n_need, part=2)
wrong(iid, 'down', n_need - 1, part=2)
wrong(iid, 'linear', round(float(nd2 * 2 / t_after)), part=2)
wrong(iid, 'root', int(2 * sd_ / (md_ - cost)), part=2)
say(iid, 'prose', nd2, '0.040%', '0.50%', '0.010%')
say(iid, 'feedback.correct', 0.50, se_, 0.040, round(float(md_ / se_), 2), part=0)
say(iid, 'feedback.byKey.nosqrt', 16, part=0)
say(iid, 'feedback.correct', 0.040, 0.010, md_ - cost, se_, round(float(t_after), 2), part=1)
say(iid, 'feedback.byKey.before', 0.010, part=1)
say(iid, 'question', 2, '0.030%', '0.50%', part=2)
say(iid, 'feedback.correct', 0.030, 0.50, 2, round(float(2 * sd_ / (md_ - cost)), 2), round(float((2 * sd_ / (md_ - cost)) ** 2), 1), n_need, part=2)
say(iid, 'feedback.byKey.down', n_need - 1, round(t_of(n_need - 1), 4), n_need, part=2)
say(iid, 'feedback.byKey.linear', nd2, 2, part=2)
say(iid, 'feedback.byKey.root', int(2 * sd_ / (md_ - cost)), part=2)
ex.claim(cost / md_ == F(1, 4), 'e-costs-t: costs take a quarter of the edge', covers=[0.25])
say(iid, 'explain.text', round(float(md_ / se_), 2), round(float(t_after), 2), n_need, 2)

# ------------------------------------------------------------------ difficulty 5: the evaluation
iid = 'e-eval-report'
n_t, plain, strong, only_s, only_p, n_c, c_c = 250, 81, 104, 31, 8, 30, 27
z95 = 1.645
pv1 = F(plain, n_t)
se1 = math.sqrt(pv1 * (1 - pv1) / n_t)
key(iid, float(pv1) + z95 * se1, part=0, nd=4)
wrong(iid, 'two', round(float(pv1) + 1.96 * se1, 4), part=0)
wrong(iid, 'margin', round(float(pv1) + z95 * se1 + 0.10, 4), part=0)
wrong(iid, 'nodivide', round(float(pv1) + z95 * math.sqrt(pv1 * (1 - pv1)), 4), part=0)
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
say(iid, 'feedback.byKey.nodivide', 250, part=0)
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
ex.claim((only_s - only_p) ** 2 / n_t == 2.116, 'e-eval-report: 23^2/250 is the term left out', covers=[2 / 250])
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
say(iid, 'widget.how', 14, 1, 2, 3, 0.95, 0.8, 0.2, 5)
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
say(iid, 'widget.how', 11, 0.9, 2000, 7, 2, 1, 0.6, 0.5, 0.7)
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
# engine pass AM (1311): the radicands 90 and 36.884 are read now
ex.claim(abs((20 ** 2 - 4 * 10) / 4 - 90) < 1e-12 and abs(10 + math.sqrt(90) - lo_ / dl) < 1e-6 and abs((10 + math.sqrt(90)) * dl - 0.01949) < 5e-6, 'e-huber-tenfold: r = (10 + sqrt(90)) delta = 19.49 x 10^-3 (discriminant 400 - 40 over 4)', covers=[90])
ex.claim(abs((only_s + only_p) - (only_s - only_p) ** 2 / n_t - 36.884) < 1e-9 and abs(math.sqrt(36.884) / 250 - round(gap_se, 5)) < 5e-6, 'e-eval-report: sqrt(39 - 23^2/250) / 250 = sqrt(36.884) / 250 is the paired standard error', covers=[36.884])
ex.report()
