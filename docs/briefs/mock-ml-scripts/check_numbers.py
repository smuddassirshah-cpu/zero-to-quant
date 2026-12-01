"""Recompute every number stated in the ML bank family (bank/ml-1 to ml-4) and the two ML research mocks, and check each at its JSON path.

Run through the CI runner (from app/): node tools/run-number-scripts.mjs --python <venv>/bin/python --only mock-ml
Direct: ZQ_NUMBERS_STRICT=1 OPENBLAS_NUM_THREADS=1 <venv>/bin/python docs/briefs/mock-ml-scripts/check_numbers.py

Route A is gen_items.py and gen_mocks.py (closed forms in floats), whose results sit in the JSON. Route B is here, written apart:
exact Fractions, NumPy arrays, central differences, enumeration, bisection, a schedule simulation, scikit-learn, or a seeded
simulation with a stated tolerance. Every expect compares a route-B value with the text on screen. Every code item's hidden tests
are run against its solution, its starter and each recorded mutant through ZQ_LIB, as the page runs them, and each expected value is
recomputed by an independent implementation.
"""
import itertools
import json
import math
import os
import shutil
import sys
import tempfile
from fractions import Fraction as Fr

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.join(HERE, '..', '..', '..', 'app')
sys.path.insert(0, os.path.join(APP, 'tools'))
from numbers_lib import Bank, Level, ZQ_LIB  # noqa: E402


class Exam(Level):
    """One mock exam file, read like a bank file: paths are parts[k].items[<item id>]..."""

    def __init__(self, exam_id, coverage='strict'):
        self.course, self.n, self.id, self.results, self.coverage = 'exam', 0, exam_id, [], coverage
        with open(os.path.join(APP, 'content', 'exams', f'{exam_id}.json'), encoding='utf8') as f:
            self.files = {exam_id: json.load(f)}

    def _file(self, ref):
        return self.id, self.files[self.id]

    def expect(self, path, value, fmt=None):
        return Level.expect(self, None, path, value, fmt=fmt)


B = {k: Bank(k, coverage='strict') for k in ('ml-1', 'ml-2', 'ml-3', 'ml-4')}
E1, E2 = Exam('mock-ml-research'), Exam('mock-ml-research-2')
ALL = list(B.values()) + [E1, E2]


def X(obj, path, *vals):
    for v in vals:
        obj.expect(path, v)


def key(obj, path, value):
    obj.expect(path + '.widget.answer', value)


def wr(obj, path, *vals):
    for i, v in enumerate(vals):
        obj.expect(f'{path}.widget.wrong[{i}].value', v)


def agree(obj, label, a, b, tol=1e-9, covers=()):
    return obj.claim(abs(a - b) <= tol, f'{label}: routes agree ({a!r} and {b!r})', covers=list(covers))


def cdiff(f, x, i, h=1e-6):
    xp, xm = list(x), list(x)
    xp[i] += h
    xm[i] -= h
    return (f(xp) - f(xm)) / (2 * h)


def r(x, d):
    return round(float(x), d)


def softmax(z):
    z = np.asarray(z, float)
    e = np.exp(z - z.max())
    return e / e.sum()


# ================================================================== ml-1
b = B['ml-1']
P = 'items[ml1-broadcast-bug]'
n = int(np.prod(np.broadcast_shapes((256, 1), (256,))))
key(b, P, n)
X(b, P, 256, 65536)
wr(b, P, 256, 256 + 256)

P = 'items[ml1-lora-count]'
mats = [np.zeros((1024, 8)), np.zeros((8, 1024))] * (2 * 24)
lora = sum(m.size for m in mats)
key(b, P, lora)
X(b, P, 24, 1024, 8, 16384, lora, 50331648)
wr(b, P, lora // 2, 24 * 2 * np.zeros((1024, 1024)).size)
b.claim(abs(lora / 50331648 - 0.0156) < 0.0005, 'adapters are about 1.6% of the frozen weights', covers=[1.6, 0.016])

P = 'items[ml1-temperature-loss]'
p_t, p_1, p_x = softmax([2 / 2, 0 / 2])[0], softmax([2, 0])[0], softmax([2 * 2, 0])[0]
key(b, P, r(-np.log(p_t), 4))
X(b, P, r(p_t, 4), r(-np.log(p_t), 4), r(-np.log(p_1), 4))
wr(b, P, r(-np.log(p_1), 4), r(-np.log(p_x), 4))
b.shown_route(None, P, lambda q: -math.log(q), (r(p_t, 4),), exact_inputs=(p_t,))

P = 'items[ml1-norm-gradient]'
g = cdiff(lambda v: math.hypot(*v), [3.0, 4.0], 0)
key(b, P, r(g, 2))
X(b, P, 0.6, 0.8, '1/10', 6, 6 / 10, math.hypot(3, 4))
wr(b, P, 2 * 3, 3)

P = 'items[ml1-knn-error]'
var_k = Fr(36, 100) / 4
e = Fr(5, 100) + var_k + Fr(36, 100)
key(b, P, float(e))
X(b, P, 0.36, 0.05, float(var_k), float(e), 4)
wr(b, P, float(Fr(5, 100) + var_k), float(Fr(5, 100) + 2 * Fr(36, 100)))
rng = np.random.default_rng(1)
sim = np.mean((0.05 ** 0.5 + rng.normal(0, 0.6, (400000, 4)).mean(1) - rng.normal(0, 0.6, 400000)) ** 2)
b.claim(abs(sim - float(e)) < 0.01, f'k-NN error by simulation {sim:.4f} within 0.01 of 0.50 (bias, 4-neighbour mean noise, fresh noise)')

P = 'items[ml1-l1-pull]'
gl1 = cdiff(lambda v: 0.01 * abs(v[0]), [0.002], 0, 1e-7)
gl2 = cdiff(lambda v: 0.005 * v[0] ** 2, [0.002], 0, 1e-7)
key(b, P, round(gl1 / gl2))
X(b, P, 0.002, 0.01, r(gl2, 5))
wr(b, P, round(gl1 / (2 * gl2)), round(gl1 / gl2 / 0.002))

P = 'items[ml1-attention-entropy]'
w = [Fr(1, 2), Fr(1, 4), Fr(1, 8), Fr(1, 8)]
H = sum(x * (x.denominator.bit_length() - 1) for x in w)
agree(b, 'entropy exact against -sum w log2 w', float(H), -sum(float(x) * math.log2(x) for x in w), 1e-12)
key(b, P, float(H))
X(b, P, 0.5, 0.75, float(H), 1.75, '1/8')
wr(b, P, math.log2(4), r(float(H) * math.log(2), 4))

P = 'items[ml1-pipeline-bubble]'
p_, m_ = 4, 12
busy = {(s, j + s) for s in range(p_) for j in range(m_)}
slots = max(t for _, t in busy) + 1
idle = Fr(slots - m_, slots)
key(b, P, float(idle))
X(b, P, slots, float(idle), 3, m_, p_)
wr(b, P, float(Fr(p_ - 1, m_)), float(Fr(p_ - 1, p_)))

P = 'items[ml1-smoothed-ce]'
X(b, P + '.prose', 1000, 0.4076)

# ================================================================== ml-2
b = B['ml-2']
P = 'items[ml2-head-index]'
x = np.arange(2 * 10 * 144).reshape(2, 10, 144)
h = x.reshape(2, 10, 3, 4, 12).transpose(2, 0, 3, 1, 4)
col = int(h[1, 0, 3, 7, 5] - x[0, 7, 0])
key(b, P, col)
X(b, P, 144, 89, 1 * 48 + 3 * 12 + 5, 12, 48, 36, 5, 4, 3, 7)
wr(b, P, 3 * 12 + 5, 3 * 36 + 1 * 12 + 5)

P = 'items[ml2-separable-saving]'
std_, sep_ = np.zeros((128, 64, 3, 3)).size, np.zeros((64, 3, 3)).size + np.zeros((128, 64)).size
key(b, P, r(std_ / sep_, 2))
X(b, P, std_, 576, 8192, sep_, r(std_ / sep_, 2), 128)
wr(b, P, r(std_ / (64 * 128), 2), r(sep_ / std_, 2))

P = 'items[ml2-mixed-confidence]'
toks = np.array([0.2] * 500 + [0.8] * 500)
jm = float(np.mean(-np.log2(toks)))
key(b, P, r(jm, 4))
X(b, P, 0.2, 0.8, r(-np.log2(0.2), 4), r(-np.log2(0.8), 4), r(jm, 4), 0.5)
wr(b, P, -math.log2(toks.mean()), r(jm * math.log(2), 4))
b.shown_route(None, P, lambda a, c: (a + c) / 2, (r(-np.log2(0.2), 4), r(-np.log2(0.8), 4)))

P = 'items[ml2-sum-not-mean]'
rng = np.random.default_rng(3)
Xb, yb, wv = rng.normal(size=(64, 3)), rng.normal(size=64), rng.normal(size=3)
g_mean = 2 * Xb.T @ (Xb @ wv - yb) / 64
g_sum = 2 * Xb.T @ (Xb @ wv - yb)
fac = float(np.mean(g_sum / g_mean))
key(b, P, round(fac))
X(b, P, 64)
wr(b, P, math.sqrt(fac), 1 / fac)

P = 'items[ml2-window-overlap]'
X(b, P, 2000, 512)
b.literal('10%', why='the share of windows held out is a setup choice in the question, not a computed figure')

P = 'items[ml2-grouped-cache]'
cache = lambda heads: 2 * 30 * 8192 * heads * 128 * 2  # noqa: E731  any layers, tokens and head size: the ratio is what matters
ratio = Fr(cache(8), cache(32))
key(b, P, float(6 * ratio))
X(b, P, 6, float(6 * ratio), '1/4', 32, 8, 4)
wr(b, P, float(6 / ratio), float(6 * Fr(1, 2)))

P = 'items[ml2-three-step-return]'
rew, gam, v3 = [1, 0, 2], Fr(9, 10), 4
G = sum(gam ** i * rr for i, rr in enumerate(rew)) + gam ** 3 * v3
key(b, P, float(G))
X(b, P, 0.9, float(gam ** 2 * 2), float(gam ** 3 * 4), float(G), 1.62, 2.916, float(gam ** 2), float(gam ** 3), 4)
wr(b, P, float(sum(gam ** i * rr for i, rr in enumerate(rew))), sum(rew) + v3)

P = 'items[ml2-probe-control]'
X(b, P, 0.91, 0.86)
b.claim(abs((0.91 - 0.86) - 0.05) < 1e-12, 'selectivity is the gap 0.91 - 0.86 = 0.05', covers=[0.05])

P = 'items[ml2-llama-params]'
X(b, P + '.prose', 1464)

# ================================================================== ml-3
b = B['ml-3']
P = 'items[ml3-inputs-from-count]'
nin = [k for k in range(1, 1000) if 80 * k + 80 == 9280]
b.claim(len(nin) == 1, 'one input count solves 80 n + 80 = 9,280')
key(b, P, nin[0])
X(b, P, 9280, 9200, nin[0])
wr(b, P, 9280 // 80, 9280 - 80)

P = 'items[ml3-batch-perplexity]'
pr = np.array([0.5, 0.25, 0.125, 0.5])
ppl = float(np.exp(np.mean(-np.log(pr))))
agree(b, 'perplexity as exp mean nats and as 1 over the geometric mean', ppl, 1 / float(np.prod(pr)) ** 0.25, 1e-12)
key(b, P, r(ppl, 4))
X(b, P, 0.5, 0.25, 0.125, float(np.mean(-np.log2(pr))), r(ppl, 4), 1.75)
wr(b, P, r(1 / pr.mean(), 4), float(np.mean(1 / pr)))

P = 'items[ml3-ratio-gradient]'
gb = cdiff(lambda v: v[0] / v[1], [6.0, 4.0], 1)
ga = cdiff(lambda v: v[0] / v[1], [6.0, 4.0], 0)
key(b, P, r(gb, 4))
X(b, P, 6, 4, 16, r(gb, 4), 0.01, r(abs(gb) * 0.01, 5), r(ga, 2))
wr(b, P, r(-gb, 4), r(ga, 2))

P = 'items[ml3-penalised-loss]'
wv = np.array([3, -4, 12])
n2 = int(wv @ wv)
pen = Fr(1, 100) / 2 * n2
key(b, P, float(Fr(42, 100) + pen))
X(b, P, 0.42, 0.01, n2, 9, 16, 144, 0.005, float(pen), float(Fr(42, 100) + pen))
wr(b, P, float(Fr(42, 100) + Fr(1, 100) * n2), r(0.42 + 0.005 * math.sqrt(n2), 3))
X(b, P, int(math.isqrt(n2)))

P = 'items[ml3-upsample-leak]'
exact = 1 - Fr(1, 5) ** 4
rng = np.random.default_rng(7)
sim = float(np.mean((rng.random((400000, 4)) < 0.8).any(axis=1)))
b.claim(abs(sim - float(exact)) < 0.001, f'leak chance by simulation {sim:.4f} within 0.001 of {float(exact)}')
key(b, P, float(exact))
X(b, P, 5, 4, float(exact), float(Fr(1, 5) ** 4), 0.2)
b.literal('80%', why='the training share of the random split is a setup choice in the question')
b.literal('20%', why='the test share of the random split is a setup choice in the question')
wr(b, P, 0.8, float(Fr(4, 5) ** 4))

P = 'items[ml3-loss-floor]'
Ls = [3.0, 2.5, 2.25]
lo, hi = 0.0, 2.2
for _ in range(200):
    mid = (lo + hi) / 2
    f = (Ls[0] - mid) * (Ls[2] - mid) - (Ls[1] - mid) ** 2
    lo, hi = (mid, hi) if f > 0 else (lo, mid)
Ef = (lo + hi) / 2
key(b, P, round(Ef, 6))
X(b, P, *Ls, 6.75, 5.25, 6.25, 5, round(Ef, 6), 1, 0.5, 0.25)
wr(b, P, Ls[2], Ls[2] - (Ls[0] - Ls[1]))

P = 'items[ml3-shifted-rewards]'
# a short path of 3 steps against wandering 20 steps: the +1 shift flips the order, the x3 scale does not
ret = lambda steps, bonus, scale: scale * (steps * bonus + 10)  # noqa: E731
b.claim(ret(3, 0, 1) == ret(20, 0, 1) and ret(20, 1, 1) > ret(3, 1, 1) and ret(3, 0, 3) == 3 * ret(3, 0, 1),
        'with gamma 1 a +1 per step favours the longer episode; scaling by 3 keeps the order')
X(b, P, 10, 3)

P = 'items[ml3-ties-win-rate]'
wrate = (Fr(120) + Fr(20, 2)) / 200
key(b, P, float(wrate))
X(b, P, 200, 120, 60, 20, 130, float(wrate), 0.6667, 0.60, 180)
wr(b, P, float(Fr(120, 200)), r(Fr(120, 180), 4))

P = 'items[ml3-adaptive-ece]'
X(b, P + '.prose', 0.25)

# ================================================================== ml-4
b = B['ml-4']
P = 'items[ml4-learning-curve]'
X(b, P, 1000, 0.10, 0.30, 4000, 0.22, 0.13)
b.claim(abs((0.30 - 0.10) - 0.20) < 1e-12 and abs((0.22 - 0.13) - 0.09) < 1e-12, 'gaps 0.20 then 0.09', covers=[0.20, 0.09])

P = 'items[ml4-clip-gradient]'
gv = np.array([6.0, -8.0, 0.0])
cl = gv * min(1, 2.5 / np.linalg.norm(gv))
key(b, P, r(cl[0], 4))
X(b, P, 2.5, float(np.linalg.norm(gv)), 0.25, r(cl[0], 4), '36 + 64', 6)
wr(b, P, 2.5, float(gv[0] / np.linalg.norm(gv)))

P = 'items[ml4-longer-context]'
att0, lin0 = 0.2, 0.8
T0 = 2048
grow = att0 * (2 * T0) ** 2 / T0 ** 2 + lin0 * (2 * T0) / T0
key(b, P, r(grow, 6))
X(b, P, 2048, 4096, 0.8, 1.6, r(grow, 6), 0.2)
b.literal('20%', why='the attention share of a forward pass at 2,048 tokens is a stated assumption of the question')
wr(b, P, 2, 4)

P = 'items[ml4-tokens-per-step]'
tok = int(np.prod([64, 8, 4, 2048]))
key(b, P, r(tok / 1e6, 2))
X(b, P, 2048, tok, r(tok / 1e6, 2))
wr(b, P, r(tok / 4 / 1e6, 2), r(tok / 64 / 1e6, 2))

P = 'items[ml4-halve-data-term]'
lo, hi = 1.0, 100.0
for _ in range(200):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if mid ** -0.3 > 0.5 else (lo, mid)
k_ = (lo + hi) / 2
key(b, P, r(k_, 2))
X(b, P, 0.3, r(k_, 2), 3.333)
wr(b, P, r(2 ** 0.3, 2), r(1 / 0.3, 2))
b.shown_route(None, P, lambda e: 2 ** e, (3.333,), exact_inputs=(1 / 0.3,))

P = 'items[ml4-steering-size]'
uA, uB = np.array([0.75, 0.0]), np.array([0.5, 0.0])
v = np.array([1.0, 0.0])
alpha = 2.0 / float(v @ (uA - uB))
key(b, P, alpha)
X(b, P, 2.0, 0.75, 0.5, float(v @ (uA - uB)), alpha)
wr(b, P, r(2.0 / 0.75, 4), 2.0 * float(v @ (uA - uB)))

P = 'items[ml4-sampling-noise]'
pq = np.array([0.9] * 100 + [0.5] * 100)
var_c = float(np.sum(pq * (1 - pq)))
se_s = math.sqrt(var_c) / 200
rng = np.random.default_rng(11)
runs = (rng.random((200000, 200)) < pq).mean(axis=1)
b.claim(abs(runs.std() - se_s) < 0.0005, f'sampling standard error by simulation {runs.std():.5f} within 0.0005 of {se_s:.5f}')
key(b, P, r(se_s, 4))
X(b, P, 200, 100, 0.9, 0.5, var_c, r(se_s, 4), 0.09, 0.25, 0.7)
wr(b, P, r(math.sqrt(0.7 * 0.3 / 200), 4), r(var_c / 200 ** 2, 5))

P = 'items[ml4-scaled-rate]'
lr = Fr(3, 10000) * Fr(2048, 256)
key(b, P, float(lr * 1000))
X(b, P, 256, 2048, 8, float(lr * 1000))
b.claim(float(lr) == 2.4e-3 and float(Fr(3, 10000)) == 3e-4, 'the scaled rate 2.4e-3 from 3e-4 and the units of 1e-3', covers=[float(lr), float(Fr(3, 10000)), 1e-3])
wr(b, P, r(0.3 * math.sqrt(8), 2), 0.3)

P = 'items[ml4-gae]'
X(b, P + '.prose', 2.3, 0.9, 0.95)

# ================================================================== mock-ml-research
e = E1
Q = 'parts[0].items'
P = f'{Q}[v1-exact-match]'
em = math.prod([0.9] * 10)
key(e, P, r(em, 4))
X(e, P, 0.9, r(em, 4), r(0.8 ** 10, 4), 10, 0.1)
wr(e, P, 0.9, 1 - 10 * 0.1)

P = f'{Q}[v1-probe-base-rate]'
se0 = math.sqrt(0.75 * 0.25 / 600)
z = 0.08 / se0
key(e, P, r(z, 2))
X(e, P, 0.83, 600, r(se0, 4), 0.08, r(z, 2), 0.75)
e.literal('Three quarters', why='the share of positive sentences is a setup figure of the question (0.75 in the working)')
wr(e, P, r(0.08 / math.sqrt(0.83 * 0.17 / 600), 2), 0.08 / se0 ** 2)
e.shown_route(None, P, lambda gap, s: gap / s, (0.08, r(se0, 4)), exact_inputs=(0.08, se0))

W = 'parts[1].items'
P = f'{W}[v1-mixture-of-experts]'
up_, down_ = np.zeros((1024, 4096)), np.zeros((4096, 1024))
pe = up_.size + down_.size
e.expect(P + '.parts[0].widget.answer', pe)
X(e, P, 1024, 4096, 8, up_.size, pe, 8 * pe)
e.expect(P + '.parts[0].widget.wrong[0].value', up_.size)
e.expect(P + '.parts[0].widget.wrong[1].value', 8 * pe)
share = Fr(2, 8)
e.expect(P + '.parts[1].widget.answer', float(share))
e.expect(P + '.parts[1].widget.wrong[0].value', float(Fr(1, 8)))
e.expect(P + '.parts[1].widget.wrong[1].value', 1)
X(e, P, float(share))

P = f'{W}[v1-noise-scale]'
bn = Fr(4) / Fr(1, 100)
e.expect(P + '.parts[0].widget.answer', float(bn))
X(e, P, 4.0, 0.01, float(bn))
e.expect(P + '.parts[0].widget.wrong[0].value', float(1 / bn))
e.expect(P + '.parts[0].widget.wrong[1].value', math.sqrt(bn))
steps = lambda bb: 1 + bn / bb  # noqa: E731
e.expect(P + '.parts[1].widget.answer', float(steps(100) / steps(400)))
X(e, P, float(steps(100)), float(steps(400)), float(steps(100) / steps(400)))
e.expect(P + '.parts[1].widget.wrong[0].value', 400 / 100)
e.expect(P + '.parts[1].widget.wrong[1].value', float(steps(100)))
ex = lambda bb: 1 + bb / bn  # noqa: E731
X(e, P, float(ex(400) / ex(100)), float(ex(400)), float(ex(100)))

P = f'{W}[v1-judge-agreement]'
tab = {('g', 'g'): 60, ('b', 'b'): 20, ('g', 'b'): 12, ('b', 'g'): 8}
N = sum(tab.values())
po = Fr(tab[('g', 'g')] + tab[('b', 'b')], N)
pa = Fr(tab[('g', 'g')] + tab[('g', 'b')], N)
pb = Fr(tab[('g', 'g')] + tab[('b', 'g')], N)
pe_ = pa * pb + (1 - pa) * (1 - pb)
kap = (po - pe_) / (1 - pe_)
# second route: chance agreement by enumerating independent draws from the two marginals
pe_enum = sum((pa if s == 'g' else 1 - pa) * (pb if t == 'g' else 1 - pb) for s, t in itertools.product('gb', repeat=2) if s == t)
agree(e, 'chance agreement by formula and by enumeration', float(pe_), float(pe_enum), 1e-15)
e.expect(P + '.parts[0].widget.answer', float(po))
e.expect(P + '.parts[1].widget.answer', r(pe_, 4))
e.expect(P + '.parts[2].widget.answer', r(kap, 4))
X(e, P, 100, 60, 20, 12, 8, 80, float(po), float(pa), float(pb), 0.28, 0.32, float(pa * pb), float((1 - pa) * (1 - pb)), float(pe_),
  r(po - pe_, 4), r(1 - pe_, 4), r(kap, 4))
for i, v in enumerate([0.6, 0.2]):
    e.expect(P + f'.parts[0].widget.wrong[{i}].value', v)
for i, v in enumerate([0.5, float(pa * pb)]):
    e.expect(P + f'.parts[1].widget.wrong[{i}].value', v)
for i, v in enumerate([r(po - pe_, 4), r((po - pe_) / po, 4)]):
    e.expect(P + f'.parts[2].widget.wrong[{i}].value', v)

P = f'{W}[v1-off-policy]'
logs = [('L', 1), ('L', 0), ('L', 1), ('R', 3)]
old, new = {'L': Fr(4, 5), 'R': Fr(1, 5)}, {'L': Fr(1, 2), 'R': Fr(1, 2)}
wts = [new[a] / old[a] for a, _ in logs]
isv = sum(wt * rr for wt, (_, rr) in zip(wts, logs)) / len(logs)
e.expect(P + '.parts[0].widget.answer', float(wts[0]))
e.expect(P + '.parts[1].widget.answer', float(isv))
X(e, P, 0.8, 0.2, 0.5, 1, 3, float(wts[0]), float(wts[3]), float(sum(wt * rr for wt, (_, rr) in zip(wts, logs))), float(isv), 4.375, 7.5, 1.25)
for i, v in enumerate([float(old['L'] / new['L']), float(new['L'])]):
    e.expect(P + f'.parts[0].widget.wrong[{i}].value', v)
for i, v in enumerate([float(Fr(sum(rr for _, rr in logs), 4)), float(sum(wt * rr for wt, (_, rr) in zip(wts, logs)) / sum(wts))]):
    e.expect(P + f'.parts[1].widget.wrong[{i}].value', v)
e.claim(float(sum(wts)) == 4.375 and float(wts[3] * 3) == 7.5, 'weights sum to 4.375 and the R episode gives 7.5')
l_only = sum(wt * rr for wt, (_, rr) in zip(wts[:3], logs[:3]))
X(e, P, float(l_only), r(l_only / 3, 2))
# unbiasedness, second route: average the estimator over every logged action drawn from the logging policy (exact expectation)
truth = sum(new[a] * Fr(mr) for a, mr in (('L', Fr(2, 3)), ('R', 3)))
expect_is = sum(old[a] * (new[a] / old[a]) * Fr(mr) for a, mr in (('L', Fr(2, 3)), ('R', 3)))
e.claim(truth == expect_is, 'ordinary importance sampling is unbiased for the new policy (exact expectation)')

P = 'parts[2].items[v1-top-p]'
X(e, P + '.prose', 0.5, 0.6)

P = 'parts[3].items[v1-one-seed-claim]'
sd = 0.4
X(e, P, 71.8, 71.2, sd, r(sd * math.sqrt(2), 2), r(sd * math.sqrt(2 / 5), 2), 0.6, 0.57, 0.25)
e.claim(abs(71.8 - 71.2 - 0.6) < 1e-9 and 0.6 / (sd * math.sqrt(2 / 5)) > 2, 'the 0.6 gap is over two standard errors with five seeds a side')

# ================================================================== mock-ml-research-2
e = E2
Q = 'parts[0].items'
P = f'{Q}[v2-direct-indirect]'
tot, direct, via_p = 2.0, 3.0, -2.5
# three paths add up to the total: direct + P + Q; solve for Q, then confirm by adding the paths back
via_q = tot - direct - via_p
agree(e, 'the three paths add up to the total', direct + via_p + via_q, tot, 1e-12)
key(e, P, via_q)
X(e, P, tot, direct, via_p, tot - direct, via_q)
wr(e, P, tot - direct, tot - direct - abs(via_p))

P = f'{Q}[v2-all-reduce]'
Ng, grad_gb = 8, 1e9 * 2 / 1e9
sent = Fr(2 * (Ng - 1), Ng) * Fr(2)
# second route: simulate a ring reduce-scatter and all-gather of N chunks and count chunks sent by one GPU
chunks_sent = (Ng - 1) + (Ng - 1)
agree(e, 'ring all-reduce bytes by formula and by counting chunks', float(sent), chunks_sent * grad_gb / Ng, 1e-12)
key(e, P, float(sent))
X(e, P, 1, 2, float(sent), '7/8')
e.claim(grad_gb * 1e9 / 2 == 1e9, 'one billion parameters at 2 bytes', covers=[1e9])
wr(e, P, float(Fr(7, 8) * 2), (Ng - 1) * grad_gb)

W = 'parts[1].items'
P = f'{W}[v2-speculative]'
acc = Fr(4, 5)
dist = {j: (acc ** j * (1 - acc) if j < 4 else acc ** 4) for j in range(5)}
mean_tok = sum((1 + j) * pj for j, pj in dist.items())
agree(e, 'tokens per pass by distribution and by geometric sum', float(mean_tok), float((1 - acc ** 5) / (1 - acc)), 1e-15)
e.expect(P + '.parts[0].widget.answer', r(mean_tok, 2))
cost = 1 + 4 * Fr(1, 10)
e.expect(P + '.parts[1].widget.answer', r(mean_tok / cost, 2))
X(e, P, 4, 0.8, 0.64, 0.512, 0.4096, r(mean_tok, 4), float(cost), 0.4, r(mean_tok / cost, 2), 0.1)
for i, v in enumerate([5, 4 * 0.8]):
    e.expect(P + f'.parts[0].widget.wrong[{i}].value', v)
for i, v in enumerate([r(mean_tok, 2), r(mean_tok / Fr(4, 10), 2)]):
    e.expect(P + f'.parts[1].widget.wrong[{i}].value', v)
half = (1 - Fr(1, 2) ** 5) / Fr(1, 2)
X(e, P, 0.5, r(half, 4), r(half / cost, 2), r(half, 2))
e.shown_route(None, P + '.parts[1]', lambda t, c: t / c, (r(mean_tok, 4), 1.4), exact_inputs=(float(mean_tok), 1.4))

P = f'{W}[v2-weight-average]'
wbar, traj = 0.0, []
for t in range(1, 400):
    wbar = 0.99 * wbar + 0.01 * 1
    traj.append(wbar)
e50 = traj[49]
n90 = next(i + 1 for i, v in enumerate(traj) if v >= 0.9)
e.expect(P + '.parts[0].widget.answer', r(e50, 3))
e.expect(P + '.parts[1].widget.answer', n90)
X(e, P, 0.99, 0.01, 1, 50, r(e50, 3), 0.9, 0.1, r(math.log(0.1) / math.log(0.99), 1), n90, 100, n90 - 1)
for i, v in enumerate([0.5, r(1 - e50, 3)]):
    e.expect(P + f'.parts[0].widget.wrong[{i}].value', v)
for i, v in enumerate([round(1 / (1 - 0.99)), n90 - 1]):
    e.expect(P + f'.parts[1].widget.wrong[{i}].value', v)
e.claim(traj[n90 - 2] < 0.9 <= traj[n90 - 1], f'the average first reaches 0.9 at step {n90}', covers=[0.999])

P = f'{W}[v2-prompts-samples]'
vb, vw, n_pr, n_sm = Fr(5, 100), Fr(20, 100), 40, 25
icc = vb / (vb + vw)
var_ps = lambda prompts, samples: vb / prompts + vw / (prompts * samples)  # noqa: E731
se_ps = math.sqrt(var_ps(n_pr, n_sm))
# second route: prompt rates from Beta(2, 2) (mean 0.5, variance 0.05, so E[p(1-p)] = 0.20), then binomial answers, simulated


def sim_se(prompts, samples, reps, seed):
    rg = np.random.default_rng(seed)
    rates = rg.beta(2, 2, (reps, prompts))
    return float((rg.binomial(samples, rates).sum(axis=1) / (prompts * samples)).std())


agree(e, 'Beta(2, 2): variance 0.05 and mean 0.5', float(np.var(np.random.default_rng(5).beta(2, 2, 2000000))), 0.05, 1e-3)
agree(e, 'standard error of the pass rate by simulation (0.0381)', sim_se(n_pr, n_sm, 200000, 11), se_ps, 6e-4, covers=[0.0381])
agree(e, 'four times the prompts: simulated standard error against the exact one', sim_se(160, n_sm, 60000, 12), math.sqrt(var_ps(160, n_sm)), 5e-4)
agree(e, 'four times the samples: simulated standard error against the exact one', sim_se(n_pr, 100, 100000, 13), math.sqrt(var_ps(n_pr, 100)), 5e-4)
e.claim(float(var_ps(160, n_sm)) == float(var_ps(n_pr, n_sm)) / 4, 'four times the prompts quarters the variance exactly (halves the standard error)')
e.expect(P + '.parts[0].widget.answer', float(icc))
e.expect(P + '.parts[1].widget.answer', r(se_ps, 4))
X(e, P, 40, 25, 1000, 0.5, 0.05, 0.20, 0.25, float(icc), float(vb / n_pr), float(vw / 1000), float(var_ps(40, 25)), r(se_ps, 4),
  r(math.sqrt(0.25 / 1000), 4), 160, 4000, 100, float(var_ps(160, 25)), r(math.sqrt(var_ps(160, 25)), 4),
  float(var_ps(40, 100)), r(math.sqrt(var_ps(40, 100)), 4), r(math.sqrt(var_ps(40, 100)), 3))
for i, v in enumerate([float(vb / vw), float(vw / (vb + vw))]):
    e.expect(P + f'.parts[0].widget.wrong[{i}].value', v)
for i, v in enumerate([r(math.sqrt(0.25 / 1000), 4), r(math.sqrt(vb / n_pr), 4)]):
    e.expect(P + f'.parts[1].widget.wrong[{i}].value', v)
e.shown_route(None, P + '.parts[1]', lambda a1, a2: math.sqrt(a1 + a2), (0.00125, 0.0002), exact_inputs=(float(vb / n_pr), float(vw / 1000)))
e.literal('1,000', why='the number of graded answers is 40 prompts times 25 samples, a setup figure of the question')

P = f'{W}[v2-lambda-return]'
rw, Vs = [1, 0, 2], {1: Fr(2), 2: Fr(1)}
lam = Fr(1, 2)
G1 = rw[0] + Vs[1]
G2 = rw[0] + rw[1] + Vs[2]
G3 = sum(rw)
wts2 = [(1 - lam), (1 - lam) * lam, lam ** 2]
Gl = wts2[0] * G1 + wts2[1] * G2 + wts2[2] * G3
# second route: the recursive form G^lam_t = r_t + (1 - lam) V(s_{t+1}) + lam G^lam_{t+1}, with gamma 1 and an ended episode
g2r = Fr(rw[2])
g1r = rw[1] + (1 - lam) * Vs[2] + lam * g2r
g0r = rw[0] + (1 - lam) * Vs[1] + lam * g1r
agree(e, 'lambda-return by weights and by recursion', float(Gl), float(g0r), 1e-15)
e.expect(P + '.parts[0].widget.answer', float(wts2[1]))
e.expect(P + '.parts[1].widget.answer', float(Gl))
X(e, P, float(G1), float(G2), G3, 0.5, 2.0, 1.0, float(wts2[1]), float(Gl), 1.5, 0.75)
for i, v in enumerate([float(lam), float(1 - lam ** 2)]):
    e.expect(P + f'.parts[0].widget.wrong[{i}].value', v)
for i, v in enumerate([r((G1 + G2 + G3) / 3, 4), float(G3)]):
    e.expect(P + f'.parts[1].widget.wrong[{i}].value', v)

P = 'parts[2].items[v2-average-precision]'
X(e, P + '.prose', 0.8333, '2/3')

P = 'parts[3].items[v2-loss-down-score-flat]'
ov, cl_, n_ov, n_cl = 0.81, 0.64, 300, 700
overall = (ov * n_ov + cl_ * n_cl) / 1000
se_gap = math.sqrt(ov * (1 - ov) / n_ov + cl_ * (1 - cl_) / n_cl)
X(e, P, 300, 1000, 0.81, 0.64, 700, 0.3, 0.7, r(overall, 3), r(ov - cl_, 2), r(se_gap, 3), r((ov - cl_) / r(se_gap, 3), 1), 0.19, 0.36, 13)
e.claim(abs((ov - cl_) / se_gap - 5.86) < 0.05, 'the gap is about 5.9 standard errors', covers=[5.9])

# ================================================================== code items: hidden tests through ZQ_LIB, mutants, independent expected values


def judge(a, ex, cmp, tl=None):
    def flat(v):
        return v.tolist() if hasattr(v, 'tolist') and not isinstance(v, (int, float, str)) else v

    def close(p, q):
        p, q = flat(p), flat(q)
        if isinstance(p, (list, tuple)) or isinstance(q, (list, tuple)):
            return isinstance(p, (list, tuple)) and isinstance(q, (list, tuple)) and len(p) == len(q) and all(close(s, t) for s, t in zip(p, q))
        if isinstance(p, (bool, str)) or isinstance(q, (bool, str)) or p is None or q is None:
            return p == q
        return math.isclose(float(p), float(q), rel_tol=1e-9, abs_tol=1e-12)
    return close(a, ex) if cmp == 'isclose' else flat(a) == flat(ex)


def first_fail(w, src):
    cwd, dd = os.getcwd(), tempfile.mkdtemp()
    os.chdir(dd)
    ns = {'__learner_source__': src}
    exec(ZQ_LIB, ns)
    try:
        try:
            exec(src, ns)
        except Exception:
            return -1
        for i, c in enumerate(w['tests']):
            try:
                if c.get('setup'):
                    exec(c['setup'], ns)
                ok = judge(eval(c['call'], ns), eval(c['expect'], ns), c.get('compare', 'isclose'))
            except Exception:
                ok = False
            if not ok:
                return i + 1
        return 0
    finally:
        os.chdir(cwd)
        shutil.rmtree(dd, ignore_errors=True)


def code_units(obj):
    doc = obj.files[obj.id]
    units = [(f'items[{u["id"]}]', u) for u in doc.get('items', [])]
    for k, p in enumerate(doc.get('parts', [])):
        units += [(f'parts[{k}].items[{u["id"]}]', u) for u in p.get('items', [])]
    return [(p, u) for p, u in units if (u.get('widget') or {}).get('kind') == 'code']


# independent implementations for the expected values
def ce_b(logits, target, eps):
    z = np.asarray(logits, float)
    logp = z - z.max() - np.log(np.exp(z - z.max()).sum())
    q = np.full(len(z), eps / len(z))
    q[target] += 1 - eps
    return float(-(q * logp).sum())


def llama_b(vocab, d, n_layers, n_heads, n_kv_heads, d_ff, tied):
    hd = d // n_heads
    shapes = [(vocab, d)] + [(d, d), (d, n_kv_heads * hd), (d, n_kv_heads * hd), (d, d), (d, d_ff), (d, d_ff), (d_ff, d), (d,), (d,)] * n_layers
    shapes += [(d,)] + ([] if tied else [(d, vocab)])
    return sum(int(np.prod(sh)) for sh in shapes)


def adaptive_b(conf, correct, nb):
    conf, correct = np.asarray(conf, float), np.asarray(correct, float)
    n = len(conf)
    srt = np.argsort(conf, kind='stable')
    edges = (np.arange(nb + 1) * n) // nb
    out = 0.0
    for lo, hi in zip(edges[:-1], edges[1:]):
        idx = srt[lo:hi]
        if len(idx):
            out += len(idx) / n * abs(correct[idx].mean() - conf[idx].mean())
    return float(out)


def gae_b(rew, val, done, last, g, lam):
    n = len(rew)
    nxt = list(val[1:]) + [last]
    delta = [rew[t] + g * nxt[t] * (1 - done[t]) - val[t] for t in range(n)]
    out = []
    for t in range(n):
        acc, coef = 0.0, 1.0
        for k in range(t, n):
            acc += coef * delta[k]
            if done[k]:
                break
            coef *= g * lam
        out.append(acc)
    return out


def topp_b(probs, p):
    best = None
    for k in range(1, len(probs) + 1):
        for S in itertools.combinations(range(len(probs)), k):
            if sum(probs[i] for i in S) >= p - 1e-12:
                rank = sorted(range(len(probs)), key=lambda i: (-probs[i], i))[:k]
                if sorted(rank) == sorted(S):
                    best = sorted(S)
                    break
        if best:
            return best
    return list(range(len(probs)))


try:
    from sklearn.metrics import average_precision_score
except ImportError:  # the CI venv pins scikit-learn 1.6.1
    average_precision_score = None


def ap_b(s, y):
    return float(average_precision_score(y, s))


INDEP = {'smoothed_ce': ce_b, 'llama_params': llama_b, 'adaptive_ece': adaptive_b, 'gae': gae_b, 'top_p_keep': topp_b, 'average_precision': ap_b}
nw = nm = 0
for obj in ALL:
    for path, u in code_units(obj):
        w = u['widget']
        nw += 1
        lab = f'{obj.id} {u["id"]}'
        obj.claim(first_fail(w, w['solution']) == 0, f'{lab}: model solution passes {len(w["tests"])} tests')
        obj.claim(first_fail(w, w['starter']) != 0, f'{lab}: starter fails')
        obj.claim(len(w.get('mutants', [])) >= 2, f'{lab}: at least two mutants')
        obj.claim(f'Submit runs {len(w["tests"])} hidden tests' in w['how'], f'{lab}: the how line counts {len(w["tests"])} tests')
        bk = (u.get('feedback') or {}).get('byKey') or {}
        hit = set()
        for mu in w['mutants']:
            nm += 1
            g = first_fail(w, mu['source'])
            obj.claim(g == mu['test'], f'{lab}: mutant "{mu["symptom"][:50]}" first fails test {mu["test"]} (got {g})')
            obj.claim(f'test-{mu["test"]}' in bk, f'{lab}: byKey line for test-{mu["test"]}')
            hit.add(f'test-{mu["test"]}')
        obj.claim(set(bk) == hit, f'{lab}: every byKey test line is reached by a mutant')
        fname = w['starter'].split('def ')[1].split('(')[0]
        ns = {'__builtins__': __builtins__}
        for t in w['tests'] + w['examples']:
            args_src = t['call']
            if not args_src.startswith(fname + '('):
                continue
            want = eval(t['expect'])
            got = eval(args_src.replace(fname + '(', '_INDEP(', 1), {'_INDEP': INDEP[fname], 'np': np})
            obj.claim(judge(got, want, 'isclose'), f'{lab}: {args_src[:60]} expected {t["expect"][:30]} matches an independent implementation')
        tail = [t for t in w['tests'] if not t['call'].startswith(fname + '(')]
        for t in tail:  # a call that indexes the result, such as returns_to_go([1.0] * 200, 0.99)[0]
            got = (1 - 0.99 ** 200) / (1 - 0.99)
            obj.claim(math.isclose(eval(t['expect']), got, rel_tol=1e-12), f'{lab}: {t["call"]} equals the geometric sum {got:.12f}')
print(f'code widgets {nw}, mutants {nm}')

for obj in ALL:
    if any((u.get('widget') or {}).get('kind') == 'code' for _, u in code_units(obj)):
        obj.literal('1e-9', why='the relative tolerance the code grader applies, quoted in the how line')
for obj in (E1, E2):
    obj.literal('250', why='the word limit of the written answer, a rule of the prompt')
X(E1, 'parts[1].items[v1-judge-agreement]', 68)

# ================================================================== wrong values outside the key bands; report every file
bad = 0
for obj in ALL:
    obj.check_wrongs()
    obj.check_slips()
    print(f'---- {obj.id}')
    obj._coverage()
    obj.check_shown_arithmetic('--verbose' in sys.argv)
    cc = getattr(obj, '_const_claims', [])
    if cc:
        print(f'numbers_lib: check by hand: {len(cc)} claim(s) with typed operands:')
        for c in cc:
            print(f'      typed: {c}')
    nb = [x for x in obj.results if not x[0]]
    print(f'numbers_lib: {obj.id}: {len(obj.results) - len(nb)} of {len(obj.results)} checks passed')
    bad += len(nb)
print('ALL AGREE' if not bad else f'{bad} FAILED')
sys.exit(1 if bad else 0)
