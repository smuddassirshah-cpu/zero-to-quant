"""Recompute every number stated in app/content/exams/mock-ai-final.json by a second route and assert it at its path.

Route A is make_exam.py with code_items.py (floats and closed forms). Route B here is independent: exact Fractions for
every count, share and rational step; series summed term by term; entropies and cosines by loops; the CNN shapes and the
transformer count array by array; the Adam steps and the RNN gradient by repeated multiplication; the patched model rerun
by a second implementation parsed from the item's own prelude. The three code items run in CPython as the page runs them
(one namespace, ZQ_LIB, prelude, then the code, then each case's setup and call in order, judged by the engine's own
__zq_judge read from code.js): the solution passes every hidden test and example, the starter fails every test, each
mutant first fails its named test, each byKey test line is some mutant's first failure, and a second implementation
reproduces every expect. Coverage runs strict: every number on screen is compared or marked literal with a reason.
Run through the CI runner: node tools/run-number-scripts.mjs --python <venv> --only exam-ai-final
"""
import json
import math
import os
import re
import signal
import sys
import time
from fractions import Fraction as F
from itertools import product

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.join(HERE, '..', '..', '..', 'app')
sys.path.insert(0, os.path.join(APP, 'tools'))
from numbers_lib import Level, _walk, ZQ_LIB  # noqa: E402

EXAM = os.path.join(APP, 'content', 'exams', 'mock-ai-final.json')
LN2 = math.log(2)


class Exam(Level):
    """numbers_lib's Level, pointed at one exam file (ref "exam"), coverage strict."""

    def __init__(self, path):
        self.course, self.n, self.results, self.coverage = 'exam', 0, [], 'strict'
        with open(path, encoding='utf8') as f:
            self.files = {'exam': json.load(f)}


ex = Exam(EXAM)
doc = ex.files['exam']
papers = [p for p in doc['parts'] if p['kind'] == 'paper']
loc = {}
for pi, p in enumerate(doc['parts']):
    for ii, it in enumerate(p.get('items', [])):
        loc[it['id']] = f'parts[{pi}].items[{ii}]'
items = [it for p in papers for it in p['items']]


def P(iid, part=None):
    return loc[iid] if part is None else f'{loc[iid]}.parts[{part}]'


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


def wrong(iid, wid, value, part=None, nd=None):
    CHECKED.add((iid, part, wid))
    w = node(W(iid, part))
    hit = [x for x in w['wrong'] if x['id'] == wid]
    v = float(value)
    want = round(v, nd) if nd is not None else v
    ok = len(hit) == 1 and abs(hit[0]['value'] - want) <= max(hit[0]['tol']['abs'], 1e-12)
    ex._rec(ok, f'{iid} wrong "{wid}" = {want!r}', '' if ok else f'found {hit}')


def say(iid, path, value, part=None, nd=None):
    """A number stated in the item's text at `path` (None: anywhere in the item or part)."""
    v = float(value) if isinstance(value, F) else value
    if nd is not None:
        v = round(v, nd)
    base = P(iid, part)
    ex.expect('exam', base if path is None else f'{base}.{path}', v)


def shown(iid, fn, inputs, part=None, exact=None, label=None):
    ex.shown_route('exam', W(iid, part), fn, inputs, label=label, exact_inputs=exact)


def correct_ids(iid, part=None):
    return [o['id'] for o in node(W(iid, part))['options'] if o.get('correct')]


def H2(ps):
    """Entropy in bits by a plain loop."""
    s = 0.0
    for p in ps:
        p = float(p)
        if p > 0:
            s -= p * math.log(p) / LN2
    return s


# ======================================================================= Paper A
iid = 'f-one-of-three'


def step(z):
    return 1 if z > 0 else 0


def net3(a, b, c):
    out = []
    for xs in product((0, 1), repeat=3):
        s_ = sum(xs)
        h1, h2 = step(F(s_) - F(1, 2)), step(F(s_) - F(3, 2))
        out.append((s_, step(a * h1 + b * h2 + c)))
    return out


cands = {'one': (1, -2, F(-1, 2)), 'any': (1, 0, F(-1, 4)), 'two': (0, 1, F(-1, 2)), 'none': (-1, 0, F(1, 2))}
want = {'one': lambda s_: s_ == 1, 'any': lambda s_: s_ >= 1, 'two': lambda s_: s_ >= 2, 'none': lambda s_: s_ == 0}
for k_, wts in cands.items():
    ex._rec(all(o == int(want[k_](s_)) for s_, o in net3(*wts)), f'f-one-of-three: weights "{k_}" fire exactly as its line says', '')
ex._rec(correct_ids(iid) == ['one'], 'f-one-of-three: the key is the exactly-one weights', '')
ex._rec(1 - 2 - F(1, 2) == F(-3, 2) and 1 - F(1, 2) == F(1, 2), 'f-one-of-three: sums 0.5 with one input on, -1.5 with two or three', '')
for v in (0.5, 1.5, -2, -0.5, -0.25, 0, 2, 3):
    say(iid, None, v)

iid = 'f-calibrate-digits'
p3 = [F(8, 10), F(15, 100), F(5, 100)]
rt = [math.sqrt(float(x)) for x in p3]
pt = [x / math.fsum(rt) for x in rt]
H0, H1 = H2(p3), H2(pt)
key(iid, pt[0], 0, 4)
sq = [x * x for x in p3]
wrong(iid, 'square', sq[0] / sum(sq), 0, 4)
wrong(iid, 'norescale', rt[0], 0, 4)
key(iid, H1, 1, 4)
wrong(iid, 'before', H0, 1, 4)
wrong(iid, 'nats', H1 * LN2, 1, 4)
key(iid, -math.log2(pt[1]), 2, 4)
wrong(iid, 'old', -math.log2(0.15), 2, 4)
wrong(iid, 'seven', -math.log2(pt[0]), 2, 4)
shown(iid, lambda a, b, c: -math.log2(b / (a + b + c)), tuple(round(x, 4) for x in rt), part=2, exact=tuple(rt))
for v in (7, 1, 9, 0.8, 0.15, 0.05, 2):
    say(iid, 'prose', v)
for x in rt:
    say(iid, 'feedback.correct', round(x, 4), 0)
say(iid, 'feedback.correct', round(math.fsum(rt), 4), 0)
say(iid, 'feedback.correct', round(pt[0], 4), 0)
say(iid, 'feedback.byKey.square', 2, 0)
say(iid, 'feedback.byKey.square', 0.5, 0)
say(iid, 'feedback.byKey.norescale', 1, 0)
say(iid, 'question', 7, 0)
for x in pt:
    say(iid, 'feedback.correct', round(x, 4), 1)
say(iid, 'feedback.correct', round(H1, 4), 1)
say(iid, 'feedback.correct', round(H0, 4), 1)
say(iid, 'question', 1, 2)
for v in (round(pt[1], 4), round(-math.log2(pt[1]), 4), 0.15, round(-math.log2(0.15), 4)):
    say(iid, 'feedback.correct', v, 2)
say(iid, 'feedback.byKey.old', 0.15, 2)
say(iid, 'feedback.byKey.seven', 7, 2)
say(iid, 'feedback.byKey.seven', 1, 2)
say(iid, 'feedback.generic', 1, 2)
for v in (1, round(H0, 4), round(H1, 4)):
    say(iid, 'explain.text', v)

iid = 'f-pair-gain'
# a log of 81 trades with exactly the stated pair counts, then both models fit by counting and scored trade by trade
log = 'B' + 'B' * 36 + 'S' + 'S' * 20 + 'B' + 'SB' * 11
prs = [log[k:k + 2] for k in range(len(log) - 1)]
cntp = {k: prs.count(k) for k in ('BB', 'BS', 'SB', 'SS')}
ex._rec(len(log) == 81 and len(prs) == 80 and cntp == {'BB': 36, 'BS': 12, 'SB': 12, 'SS': 20}, 'f-pair-gain: a log of 81 trades gives the stated 80 pairs', str(cntp))
uni = {y: F(sum(1 for q in prs if q[1] == y), 80) for y in 'BS'}
big = {q: F(cntp[q], sum(cntp[q[0] + z] for z in 'BS')) for q in cntp}
ex._rec(uni == {'B': F(3, 5), 'S': F(2, 5)} and big == {'BB': F(3, 4), 'BS': F(1, 4), 'SB': F(3, 8), 'SS': F(5, 8)}, 'f-pair-gain: the counted chances are 0.6, 0.4 and 0.75, 0.25, 0.375, 0.625', '')
Lu = sum(-math.log2(float(uni[q[1]])) for q in prs) / 80
Lb_ = sum(-math.log2(float(big[q])) for q in prs) / 80
key(iid, Lu, 0, 4)
wrong(iid, 'nats', Lu * LN2, 0, 4)
wrong(iid, 'even', 1, 0)
key(iid, Lb_, 1, 4)
hB, hS = H2([F(3, 4), F(1, 4)]), H2([F(3, 8), F(5, 8)])
wrong(iid, 'rowavg', (hB + hS) / 2, 1, 4)
Hj_ = H2([F(c, 80) for c in cntp.values()])
wrong(iid, 'joint', Hj_, 1, 4)
shown(iid, lambda a, b: 0.6 * a + 0.4 * b, (round(hB, 4), round(hS, 4)), part=1, exact=(hB, hS))
mi_b = sum(float(F(cntp[q], 80)) * math.log2(float(F(cntp[q], 80) / (F(sum(cntp[q[0] + z] for z in 'BS'), 80) * uni[q[1]]))) for q in cntp)
ex._rec(abs((Lu - Lb_) - mi_b) < 1e-12, 'f-pair-gain: the drop equals I(X_t; X_t+1), summed cell by cell', f'{Lu - Lb_} {mi_b}')
ex._rec(correct_ids(iid, 2) == ['mi'], 'f-pair-gain: the key is the mutual information', '')
bias_b = (2 - 1) * (2 - 1) / (2 * 80 * LN2)
ex._rec(round(bias_b, 3) == 0.009 and bias_b < (Lu - Lb_) / 10, 'f-pair-gain: the plug-in bias, about 0.009 bits, is far below the drop', '')
for v_ in (81, 80, 36, 12, 20):
    say(iid, 'prose', v_)
say(iid, 'question', 80)
say(iid, 'question', 1, 2)
say(iid, 'question', 2, 2)
for v_ in (80, 48, 32, 0.6, 0.4, round(Lu, 4)):
    say(iid, 'feedback.correct', v_, 0)
say(iid, 'feedback.byKey.even', 48, 0)
say(iid, 'feedback.byKey.even', 80, 0)
for v_ in (0.75, 0.25, 0.375, 0.625, round(hB, 4), round(hS, 4), 48, 32, round(Lb_, 4)):
    say(iid, 'feedback.correct', v_, 1)
say(iid, 'feedback.byKey.rowavg', 48, 1)
say(iid, 'feedback.byKey.rowavg', 32, 1)
say(iid, 'question', 80, 1)
say(iid, 'widget.options', round(Hj_, 4), 2)
say(iid, 'widget.options', 0.009, 2)
say(iid, 'widget.options', 80, 2)
say(iid, 'widget.options', 2, 2)
say(iid, 'feedback.correct', round(Lu - Lb_, 3), 2)
say(iid, 'feedback.correct', 1, 2)

iid = 'f-two-tanh'


def Lw(w1, w2=1.2):
    return (math.tanh(w2 * math.tanh(w1 * 1.0)) + 0.5) ** 2


hh = 1e-6
cd = (Lw(0.5 + hh) - Lw(0.5 - hh)) / (2 * hh)
a_ = math.tanh(0.5)
o_ = math.tanh(1.2 * a_)
g_true = 2 * (o_ + 0.5) * (1 - o_ ** 2) * 1.2 * (1 - a_ ** 2)
ex._rec(abs(cd - g_true) / abs(g_true) < 1e-8, 'f-two-tanh: the central difference agrees with the chain rule', f'{cd} {g_true}')
key(iid, cd, 0, 4)
g_bug = 2 * (o_ + 0.5) * (1 - o_ ** 2) * 1.2
wrong(iid, 'noinner', g_bug, 0, 4)
wrong(iid, 'now2', cd / 1.2, 0, 4)
wrong(iid, 'notwo', cd / 2, 0, 4)
rel = abs(g_bug - cd) / max(abs(g_bug), abs(cd))
ex._rec(abs(rel - a_ ** 2) < 1e-8, 'f-two-tanh: the relative error equals tanh(0.5)^2', '')
key(iid, rel, 1, 4)
wrong(iid, 'min', abs(g_bug - cd) / min(abs(g_bug), abs(cd)), 1, 4)
wrong(iid, 'abs', abs(g_bug - cd), 1, 4)
shown(iid, lambda a, b: abs(a - b) / max(abs(a), abs(b)), (round(g_bug, 4), round(cd, 4)), part=1, exact=(g_bug, cd))
shown(iid, lambda a, o: 2 * (o + 0.5) * (1 - o * o) * 1.2 * (1 - a * a), (round(a_, 5), round(o_, 5)), part=0, exact=(a_, o_))
for v in (0.5, 1.2, 1, -0.5):
    say(iid, 'prose', v)
for v in (round(a_, 5), round(o_, 5), 2, 1, round(cd, 4)):
    say(iid, 'feedback.correct', v, 0)
for v in (2, 1):
    say(iid, 'feedback.generic', v, 0)
say(iid, 'feedback.byKey.noinner', 1, 0)
say(iid, 'feedback.byKey.now2', 1.2, 0)
say(iid, 'feedback.byKey.notwo', 2, 0)
say(iid, 'question', 1, 1)
for v in (round(g_bug, 4), round(cd, 4), round(abs(g_bug - cd), 4), round(rel, 4)):
    say(iid, 'feedback.correct', v, 1)
say(iid, 'explain.text', round(a_ ** 2, 4))
say(iid, 'explain.text', 1)

iid = 'f-mixed-model'
pf = [F(1, 2), F(3, 10), F(1, 5)]
m1 = [F(1, 4), F(1, 4), F(1, 2)]
m2 = [F(3, 5), F(3, 10), F(1, 10)]
mm = [(a + b) / 2 for a, b in zip(m1, m2)]
ex._rec(mm == [F(17, 40), F(11, 40), F(3, 10)], 'f-mixed-model: the averaged chances are 0.425, 0.275 and 0.3', '')


def ce_loop(p_, q_):
    s = 0.0
    for a, b in zip(p_, q_):
        s += float(a) * -math.log(float(b)) / LN2
    return s


c1_, c2_, cm_ = ce_loop(pf, m1), ce_loop(pf, m2), ce_loop(pf, mm)
ex._rec(abs(c1_ - 1.8) < 1e-12, 'f-mixed-model: the prose model loses exactly 1.8 bits', '')
key(iid, cm_, 0, 4)
wrong(iid, 'avgloss', (c1_ + c2_) / 2, 0, 4)
wrong(iid, 'nats', cm_ * LN2, 0, 4)
hp_ = H2(pf)
key(iid, cm_ - hp_, 1, 4)
wrong(iid, 'entropy', hp_, 1, 4)
wrong(iid, 'first', c1_ - hp_, 1, 4)
shown(iid, lambda a, b: a - b, (round(cm_, 4), round(hp_, 4)), part=1, exact=(cm_, hp_))
ex._rec(cm_ < min(c1_, c2_) and cm_ <= (c1_ + c2_) / 2, 'f-mixed-model: here the average beats both models', '')
rng = np.random.default_rng(5)
worst = -1.0
for _ in range(20000):
    a_, b_, c_ = (rng.dirichlet(np.ones(3)) for _ in range(3))
    worst = max(worst, ce_loop(a_, (b_ + c_) / 2) - (ce_loop(a_, b_) + ce_loop(a_, c_)) / 2)
ex._rec(worst <= 1e-12, 'f-mixed-model: on 20,000 random feeds and pairs the mixture never loses more than the mean of the two', str(worst))
ex._rec(ce_loop(pf, [(a + b) / 2 for a, b in zip(pf, m2)]) > hp_, 'f-mixed-model: mixing a wrong model into an exact one adds loss', '')
ex._rec(correct_ids(iid, 2) == ['mean'], 'f-mixed-model: the key is the bound by the mean of the two losses', '')
for v_ in (0.5, 0.3, 0.2, 0.25, 0.6, 0.1, 1.8, round(c2_, 4)):
    say(iid, 'prose', v_)
for v_ in (0.425, 0.275, 0.3, 0.5, 0.2, round(cm_, 4)):
    say(iid, 'feedback.correct', v_, 0)
for v_ in (round(hp_, 4), round(cm_, 4), round(cm_ - hp_, 4)):
    say(iid, 'feedback.correct', v_, 1)
for v_ in (round(cm_, 4), round(c2_, 4), round((c1_ + c2_) / 2, 4)):
    say(iid, 'widget.options', v_, 2)

iid = 'f-chatbot-units'
mbit = F(15, 10) * 1000 * 8
ex._rec(mbit == 12000 and mbit / 100 == 120 and F(1500, 100) == 15 and (mbit / 100) / 15 == 8, 'f-chatbot-units: 1.5 GB is 12,000 megabits, 120 s at 100 a second; the chatbot took 15 s, 8 times too little', '')
ex._rec(correct_ids(iid) == ['check'], 'f-chatbot-units: the key is the estimate', '')
for v_ in (1.5, 100, 15, 8):
    say(iid, 'prose', v_)
for v_ in (1.5, 12000, 120, 1500, 100, 15, 8):
    say(iid, 'widget.options', v_)
for v_ in (1.5, 8, 12, 12000, 100, 120):
    say(iid, 'feedback.correct', v_)
say(iid, 'explain.text', 8)

iid = 'f-never-stops'
ex._rec(correct_ids(iid) == ['mask'], 'f-never-stops: the key blames the mask on the end marker', '')

# ======================================================================= Paper B
iid = 'f-bf16-moment'


def to_bf16(x):
    """Round a float to bf16 by its float32 bits: keep the top 16 bits, round to nearest with ties to even."""
    b = int(np.array([x], dtype=np.float32).view(np.uint32)[0])
    lower = b & 0xFFFF
    upper = b >> 16
    if lower > 0x8000 or (lower == 0x8000 and upper & 1):
        upper += 1
    return float(np.array([upper << 16], dtype=np.uint32).view(np.float32)[0])


ex._rec(to_bf16(1.5) == 1.5 and to_bf16(1.0 + 2 ** -7) == 1.0 + 2 ** -7 and to_bf16(1.0 + 2 ** -8) == 1.0, 'f-bf16-moment: bf16 numbers in [1, 2) are 2^-7 apart, a tie at 1 goes to 1', '')
vF = F(1)
for t_ in range(1, 400):
    vF = F(999, 1000) * vF + F(1, 1000) * 2
    if t_ in (1, 2, 50):
        ex._rec(vF == 2 - F(999, 1000) ** t_, f'f-bf16-moment: after {t_} steps v = 2 - 0.999^t exactly', '')
    if vF > F(5, 4):
        break
key(iid, t_, 0)
wrong(iid, 'floor', t_ - 1, 0)
wrong(iid, 'linear', F(1, 4) / F(1, 1000), 0)
shown(iid, lambda r: math.ceil(r), (round(math.log(0.75) / math.log(0.999), 2),), part=0, exact=(math.log(0.75) / math.log(0.999),))
v287 = 2 - 0.999 ** (t_ - 1)
ex._rec(v287 < 1.25, 'f-bf16-moment: one step earlier v is still below 1.25', '')
vb_ = 1.0
for _ in range(1000):
    vb_ = to_bf16(0.999 * vb_ + 0.001 * 2.0)
key(iid, vb_, 1)
wrong(iid, 'exact', round(2 - float(F(999, 1000) ** 1000), 4), 1)
wrong(iid, 'onegrid', 1 + 2 ** -7, 1)
lo_g, hi_g = 1.0, 20.0
for _ in range(200):
    mid = (lo_g + hi_g) / 2
    if to_bf16(0.999 + 0.001 * mid) > 1.0:
        hi_g = mid
    else:
        lo_g = mid
# to_bf16 rounds to float32 first, which can shift the threshold by one float32 spacing near 1 (1.2e-7), over 0.001
ex._rec(4.90625 <= hi_g < 4.90625 + 1.2e-4, 'f-bf16-moment: by bisection on the rounding, v first moves for g^2 just above 4.90625', str(hi_g))
ex._rec(1 + F(1, 1000) * (F(157, 32) - 1) == 1 + F(1, 256), 'f-bf16-moment: at g^2 = 4.90625 the change is exactly half the gap, a tie', '')
key(iid, 4.90625, 2)
wrong(iid, 'fullgap', 1 + F(1, 128) / F(1, 1000), 2)
wrong(iid, 'nominus', F(1, 256) / F(1, 1000), 2)
ex._rec(correct_ids(iid, 3) == ['stale'], 'f-bf16-moment: the key is the stale running average', '')
for v_ in (0.999, 0.001, 1, 2, 0.0078125):
    say(iid, 'prose', v_)
for v_ in (2, 0.999, 1.25):
    say(iid, 'question', v_, 0)
for v_ in (0.999, 0.75, round(math.log(0.75) / math.log(0.999), 2), t_):
    say(iid, 'feedback.correct', v_, 0)
say(iid, 'feedback.generic', 2, 0)
say(iid, 'feedback.generic', 0.999, 0)
say(iid, 'feedback.generic', 1.25, 0)
say(iid, 'feedback.byKey.floor', t_ - 1, 0)
say(iid, 'feedback.byKey.floor', round(v287, 5), 0)
say(iid, 'feedback.byKey.linear', 0.001, 0)
say(iid, 'feedback.byKey.linear', 0.999, 0)
say(iid, 'feedback.byKey.linear', 2, 0)
say(iid, 'question', 1000, 1)
for v_ in (0.999, 0.002, 1.001, 1, 1.0078125):
    say(iid, 'feedback.correct', v_, 1)
say(iid, 'feedback.byKey.onegrid', 0.001, 1)
say(iid, 'question', 1, 2)
for v_ in (0.001, 1, 0.00390625, 3.90625, 4.90625):
    say(iid, 'feedback.correct', v_, 2)
say(iid, 'feedback.byKey.fullgap', 0.0078125, 2)
say(iid, 'feedback.byKey.nominus', 0.001, 2)
say(iid, 'feedback.byKey.nominus', 1, 2)
say(iid, 'widget.options', 0.999, 3)
for v_ in (1, 2):
    say(iid, 'feedback.correct', v_, 3)
say(iid, 'explain.text', 0.999)
say(iid, 'explain.text', 1)

iid = 'f-conv-days'


def conv_out(n, k, p, s):
    return (n + 2 * p - k) // s + 1


la = conv_out(64, 5, 0, 1)
lp = conv_out(la, 2, 0, 2)
lb = conv_out(lp, 3, 0, 2)
key(iid, lb * 16, 0)
wrong(iid, 'nostride', conv_out(lp, 3, 0, 1) * 16, 0)
wrong(iid, 'nopool', conv_out(la, 3, 0, 2) * 16, 0)
wA = np.zeros((8, 3, 5)).size + 8
wB = np.zeros((16, 8, 3)).size + 16
key(iid, wA + wB, 1)
wrong(iid, 'flat', wA + np.zeros((16, 1, 3)).size + 16, 1)
wrong(iid, 'nobias', wA + wB - 24, 1)
dense = np.zeros((64 * 3, la * 8)).size + la * 8
key(iid, dense, 2)
wrong(iid, 'nobias', dense - la * 8, 2)
wrong(iid, 'onechan', np.zeros((64, la * 8)).size + la * 8, 2)
for v_ in (64, 3, 8, 5, 1, 2, 16):
    say(iid, 'prose', v_)
for v_ in (64, 5, 1, la, 8, lp, 3, 2, lb, 16, lb * 16):
    say(iid, 'feedback.correct', v_, 0)
say(iid, 'feedback.byKey.nostride', 2, 0)
say(iid, 'feedback.byKey.nopool', 30, 0)
say(iid, 'feedback.byKey.nopool', 60, 0)
for v_ in (5, 3, 8, 15, 1, wA, 16, wB, wA + wB):
    say(iid, 'feedback.correct', v_, 1)
say(iid, 'feedback.byKey.flat', 8, 1)
say(iid, 'feedback.byKey.flat', 24, 1)
say(iid, 'feedback.byKey.nobias', 24, 1)
say(iid, 'question', 64, 2)
say(iid, 'question', 3, 2)
for v_ in (192, la * 8, dense):
    say(iid, 'feedback.correct', v_, 2)
say(iid, 'feedback.byKey.nobias', la * 8, 2)
say(iid, 'feedback.byKey.onechan', 192, 2)
say(iid, 'feedback.byKey.onechan', 64, 2)
say(iid, 'feedback.byKey.onechan', 3, 2)
say(iid, 'explain.text', wA)

iid = 'f-tiny-budget'
Td, wd, dm, Lb = 4096, 256, 512, 12
seen = [min(t, wd) for t in range(1, Td + 1)]               # positions each token attends to, token by token
sc = sum(seen)
ex._rec(sc == 1015936 and sum(range(1, wd + 1)) == 32896 and (Td - wd) * wd == 983040 and Td - wd == 3840 and wd * (wd + 1) // 2 == 32896,
        'f-tiny-budget: 32,896 + 983,040 = 1,015,936 scores, token by token', str(sc))
full_sc = sum(range(1, Td + 1))
ex._rec(full_sc == 8390656 and full_sc == Td * (Td + 1) // 2 and round(100 * sc / full_sc) == 12, 'f-tiny-budget: a full causal head computes 8,390,656 scores; the window keeps 12%', str(full_sc))
key(iid, sc, 0)
wrong(iid, 'full', full_sc, 0)
wrong(iid, 'flat', wd * Td, 0)
cache_n = sum(2 * dm for _ in range(Lb) for _ in range(wd))   # keys and values, block by block, position by position
cache_B = 2 * cache_n
ex._rec(cache_n == 3145728 and cache_B == 6291456 and wd * 2 * dm == 262144 and wd * 2 * dm * 2 == 524288 and Lb * 524288 == 6291456,
        'f-tiny-budget: a block caches 262,144 numbers, 524,288 bytes; twelve blocks 6,291,456 bytes', str(cache_B))
key(iid, cache_B, 1)
wrong(iid, 'fullctx', 2 * sum(2 * dm for _ in range(Lb) for _ in range(Td)), 1)
wrong(iid, 'half', cache_n, 1)
Nw = sum(12 * dm * dm for _ in range(Lb))
ex._rec(Nw == 37748736 and 6144 ** 2 == Nw, 'f-tiny-budget: 12 blocks of 12 x 512^2 weights is 37,748,736, and its fourth root is 78.384', '')
Lw = 1.7 + 8.0 * math.exp(-0.25 * math.log(Nw))
key(iid, Lw, 2, 3)
wrong(iid, 'noE', Lw - 1.7, 2, 3)
shown(iid, lambda r: 1.7 + 8.0 / r, (round(Nw ** 0.25, 3),), part=2, exact=(Nw ** 0.25,))
k_half = next(k for k in range(1, 100) if abs(k ** -0.25 - 0.5) < 1e-12)
key(iid, k_half, 3)
wrong(iid, 'twice', 2, 3)
wrong(iid, 'four', 4, 3)
for v_ in (12, 512, 4096, 256, 12):
    say(iid, 'prose', v_)
say(iid, 'question', 256, 1)
say(iid, 'question', 2, 1)
say(iid, 'question', 512, 1)
say(iid, 'question', 12, 1)
for v_ in (256, '257/2', sum(range(1, wd + 1)), 4096, 256, Td - wd, (Td - wd) * wd, sc, full_sc, round(100 * sc / full_sc)):
    say(iid, 'feedback.correct', v_, 0)
say(iid, 'feedback.generic', 256, 0)
say(iid, 'feedback.byKey.full', 4096, 0)
say(iid, 'feedback.byKey.full', 4097, 0)
say(iid, 'feedback.byKey.full', 2, 0)
say(iid, 'feedback.byKey.full', 256, 0)
say(iid, 'feedback.byKey.flat', 256, 0)
say(iid, 'feedback.byKey.flat', 255, 0)
for v_ in (256, 2, 512, wd * 2 * dm, wd * 2 * dm * 2, cache_B):
    say(iid, 'feedback.correct', v_, 1)
say(iid, 'feedback.byKey.fullctx', 256, 1)
say(iid, 'feedback.byKey.fullctx', 4096, 1)
say(iid, 'feedback.byKey.half', 2, 1)
for v_ in (20, 1.7, 8.0, -0.25):
    say(iid, 'question', v_, 2)
for v_ in (12, 12, 512, 2, Nw, 0.25, round(Nw ** 0.25, 3), 1.7, 8.0, round(Lw, 3)):
    say(iid, 'feedback.correct', v_, 2)
say(iid, 'feedback.generic', 12, 2)
say(iid, 'feedback.byKey.noE', 1.7, 2)
say(iid, 'question', 1.7, 3)
for v_ in (-0.25, '1/2', 2, 4, k_half):
    say(iid, 'feedback.correct', v_, 3)
say(iid, 'feedback.generic', -0.25, 3)
say(iid, 'feedback.byKey.twice', -0.25, 3)
say(iid, 'feedback.byKey.twice', round(2 ** -0.25, 2), 3)
say(iid, 'feedback.byKey.twice', '1/2', 3)
say(iid, 'feedback.byKey.four', -0.25, 3)
say(iid, 'feedback.byKey.four', round(4 ** -0.25, 2), 3)
say(iid, 'feedback.byKey.four', '1/2', 3)
say(iid, 'explain.text', k_half)

iid = 'f-answered-only'
right_s = 9000 * F(95, 100) + 1000 * F(60, 100)
right_b = 6000 * F(96, 100) + 4000 * F(65, 100)
ex._rec(right_s == 9150 and right_b == 8360 and F(15000, 25000) == F(3, 5), 'f-answered-only: 9,150 and 8,360 right of 10,000 answered; the test set is 60% day', '')
lead_b = 100 * (right_s / 10000 - right_b / 10000)
key(iid, lead_b, 0, 1)
wrong(iid, 'groupmean', 100 * ((F(95, 100) + F(60, 100)) / 2 - (F(96, 100) + F(65, 100)) / 2), 0, 1)
wrong(iid, 'one', 100 * right_s / 10000, 0, 1)
mix_s = F(3, 5) * 95 + F(2, 5) * 60
mix_b = F(3, 5) * 96 + F(2, 5) * 65
key(iid, mix_b - mix_s, 1, 1)
wrong(iid, 'sharpmix', (F(9, 10) * 96 + F(1, 10) * 65) - 100 * right_s / 10000, 1, 1)
wrong(iid, 'equal', (F(96 + 65, 2)) - F(95 + 60, 2), 1, 1)
ex._rec(F(96, 100) > F(95, 100) and F(65, 100) > F(60, 100) and right_s > right_b, 'f-answered-only: the baseline wins in each group yet loses overall (a reversal by mix)', '')
ex._rec(correct_ids(iid, 2) == ['mix'], 'f-answered-only: the key reads the mix', '')
# the within-group gaps, each about 3 standard errors (a two-proportion standard error, by plain arithmetic)
def se2(pa, na, pb, nb):
    return 100 * math.sqrt(float(pa * (1 - pa)) / na + float(pb * (1 - pb)) / nb)


se_d, se_n = se2(F(95, 100), 9000, F(96, 100), 6000), se2(F(60, 100), 1000, F(65, 100), 4000)
ex._rec(abs(1.0 / se_d - 2.93) < 0.01 and abs(5.0 / se_n - 2.90) < 0.01 and round(1.0 / se_d) == 3 and round(5.0 / se_n) == 3,
        'f-answered-only: the day gap (1.0 point) and the night gap (5 points) are each about 3 standard errors', f'{1.0 / se_d:.3f} {5.0 / se_n:.3f}')
ex._rec(F(9150, 10000) - F(8360, 10000) == F(79, 1000) and (F(96, 100) - F(95, 100)) > 0 and (F(65, 100) - F(60, 100)) > 0,
        'f-answered-only: the 7.9-point lead reverses within each group', '')
for v_ in (15000, 10000, 9000, 95, 1000, 60, 6000, 96, 4000, 65):
    say(iid, 'prose', v_)
for v_ in (8550, 600, 10000, float(100 * right_s / 10000), 5760, 2600, float(100 * right_b / 10000), round(float(lead_b), 1)):
    say(iid, 'feedback.correct', v_, 0)
for v_ in (60, 40):
    say(iid, 'question', v_, 1)
for v_ in (0.6, 95, 0.4, 60, float(mix_s), 96, 65, float(mix_b), round(float(mix_b - mix_s), 1)):
    say(iid, 'feedback.correct', v_, 1)
say(iid, 'feedback.generic', 0.6, 1)
say(iid, 'feedback.generic', 0.4, 1)
say(iid, 'feedback.byKey.sharpmix', 60, 1)
say(iid, 'feedback.byKey.sharpmix', 40, 1)
say(iid, 'feedback.byKey.equal', 60, 1)
for v_ in (96, 95, 3, 1.0, round(se_d, 1), 5, round(se_n, 1)):
    say(iid, 'widget.options', v_, 2)
say(iid, 'feedback.correct', 3, 2)
say(iid, 'feedback.correct', round(float(mix_b - mix_s), 1), 2)

iid = 'f-policy-kl'


def kl_num(m1, s1, m2, s2, n=400001, lim=12.0):
    """KL(N(m1, s1^2) || N(m2, s2^2)) by numerical integration on a grid (trapezoid), as a check of the formula."""
    xs = np.linspace(m1 - lim * s1, m1 + lim * s1, n)
    lp = -0.5 * ((xs - m1) / s1) ** 2 - math.log(s1 * math.sqrt(2 * math.pi))
    lq = -0.5 * ((xs - m2) / s2) ** 2 - math.log(s2 * math.sqrt(2 * math.pi))
    f = np.exp(lp) * (lp - lq)
    return float(np.sum((f[1:] + f[:-1]) / 2 * np.diff(xs)))


kf = kl_num(0.6, 0.5, 0.0, 1.0)
kr = kl_num(0.0, 1.0, 0.6, 0.5)
key(iid, kf / LN2, 0, 4)
wrong(iid, 'nats', kf, 0, 4)
wrong(iid, 'reverse', kr / LN2, 0, 4)
key(iid, kr / LN2, 1, 4)
wrong(iid, 'same', kf / LN2, 1, 4)
wrong(iid, 'nats', kr, 1, 4)
shown(iid, lambda k: k / LN2, (round(kf, 4),), part=0, exact=(kf,))
shown(iid, lambda k: k / LN2, (round(kr, 4),), part=1, exact=(kr,))
for v_ in (0, 1, 0.6, 0.5, 2):
    say(iid, 'prose', v_)
for v_ in (0.25, 0.36, 2, 0.5, round(kf, 4), round(kf / LN2, 4)):
    say(iid, 'feedback.correct', v_, 0)
for v_ in (0.6, 0.5, 0, 1):
    say(iid, 'feedback.generic', v_, 0)
for v_ in (0.5, 1, 0.36, 2, 0.25, round(kr, 4), round(kr / LN2, 4)):
    say(iid, 'feedback.correct', v_, 1)
say(iid, 'feedback.generic', 0.5, 1)
for v_ in (round(kf / LN2, 4), round(kr / LN2, 4)):
    say(iid, 'explain.text', v_)

iid = 'f-late-noise'
betas = [F(5, 100), F(15, 100), F(25, 100), F(35, 100)]
ab = []
acc = F(1)
for bt in betas:
    acc *= 1 - bt
    ab.append(acc)
ex._rec(ab[3] == F(95 * 85 * 75 * 65, 10 ** 8) and ab[0] == F(95, 100), 'f-late-noise: alpha bar is 0.95 at step 1 and 0.95 x 0.85 x 0.75 x 0.65 at step 4', '')


def moved(abar, err=1.0):
    """Move the noise guess by err and see how far the estimate of x0 moves, from x_t = 0."""
    a = math.sqrt(float(abar))
    b = math.sqrt(float(1 - abar))
    return abs(((0 - b * (0.3 + err)) - (0 - b * 0.3)) / a)


f4, f1 = moved(ab[3]), moved(ab[0])
key(iid, f4, 0, 4)
wrong(iid, 'inverse', 1 / f4, 0, 4)
wrong(iid, 'last', math.sqrt(0.35 / 0.65), 0, 4)
key(iid, f4 / f1, 1, 3)
wrong(iid, 'squares', (f4 / f1) ** 2, 1, 3)
shown(iid, lambda a, b: a / b, (round(f4, 4), round(f1, 4)), part=1, exact=(f4, f1))
for v_ in (0.05, 0.15, 0.25, 0.35, 1, 4):
    say(iid, 'prose', v_)
for v_ in (0.95, 0.85, 0.75, 0.65, round(float(ab[3]), 6), round(f4, 4)):
    say(iid, 'feedback.correct', v_, 0)
say(iid, 'question', 4, 0)
say(iid, 'question', 1, 0)
say(iid, 'feedback.byKey.last', 0.65, 0)
say(iid, 'feedback.byKey.last', 4, 0)
for v_ in (round(f1, 4), round(f4, 4), round(f4 / f1, 3)):
    say(iid, 'feedback.correct', v_, 1)
say(iid, 'question', 4, 1)
say(iid, 'question', 1, 1)
say(iid, 'feedback.generic', 1, 1)

iid = 'f-gate-bias'


def sig(z):
    return 1 / (1 + math.exp(-z))


nh = next(n for n in range(1, 100) if F(1, 2) ** n < F(1, 100))
key(iid, nh, 0)
wrong(iid, 'floor', nh - 1, 0)
lo_b, hi_b = -20.0, 20.0
for _ in range(200):                                   # bisection: (1 - sigma(b))^100 falls as b rises
    mid = (lo_b + hi_b) / 2
    if (1 - sig(mid)) ** 100 >= 0.01:
        lo_b = mid
    else:
        hi_b = mid
key(iid, lo_b, 1, 4)
wrong(iid, 'sign', -lo_b, 1, 4)
wrong(iid, 'perstep', math.log(0.01) - math.log(0.99), 1, 4)
kp = math.exp(math.log(0.01) / 100)
shown(iid, lambda k: math.log((1 - k) / k), (round(kp, 6),), part=1, exact=(kp,))
zs = sig(6 + lo_b)
key(iid, zs, 2, 4)
wrong(iid, 'nobias', sig(6), 2, 4)
wrong(iid, 'inword', sig(lo_b), 2, 4)
shown(iid, lambda b: sig(6 + b), (round(lo_b, 4),), part=2, exact=(lo_b,))
for v_ in (1, 0, 6):
    say(iid, 'prose', v_)
for v_ in (0, 0.01):
    say(iid, 'question', v_, 0)
for v_ in (1, 0, 0.5, nh - 1, round(0.5 ** (nh - 1), 4), nh, round(0.5 ** nh, 4)):
    say(iid, 'feedback.correct', v_, 0)
say(iid, 'feedback.generic', 1, 0)
say(iid, 'feedback.generic', 0, 0)
say(iid, 'feedback.generic', 0.01, 0)
say(iid, 'feedback.byKey.floor', nh - 1, 0)
say(iid, 'feedback.byKey.floor', round(0.5 ** (nh - 1), 4), 0)
for v_ in (1, 100):
    say(iid, 'question', v_, 1)
for v_ in (1, 100, 0.01, round(kp, 6), round(1 - kp, 6), round(lo_b, 4)):
    say(iid, 'feedback.correct', v_, 1)
say(iid, 'feedback.generic', 1, 1)
say(iid, 'feedback.byKey.perstep', 99, 1)
say(iid, 'feedback.byKey.perstep', 1, 1)
say(iid, 'feedback.byKey.perstep', 100, 1)
say(iid, 'feedback.byKey.perstep', 0.01, 1)
say(iid, 'feedback.correct', 6, 2)
say(iid, 'feedback.correct', round(-lo_b, 4), 2)
say(iid, 'feedback.correct', round(6 + lo_b, 4), 2)
say(iid, 'feedback.correct', round(zs, 4), 2)
say(iid, 'feedback.generic', 6, 2)
say(iid, 'feedback.byKey.inword', 6, 2)

# ======================================================================= Paper C
iid = 'f-max-bias'


def emax(k):
    return sum(max(s) for s in product((F(1, 2), F(-1, 2)), repeat=k)) / 2 ** k


ex._rec(emax(2) == F(1, 4) and emax(4) == F(7, 16), 'f-max-bias: by enumeration, the expected max is 1/4 for 2 actions and 7/16 for 4', '')
key(iid, emax(2), 0, 2)
wrong(iid, 'zero', 0, 0)
wrong(iid, 'half', F(1, 2), 0)
key(iid, F(4, 5) * emax(4), 1, 2)
wrong(iid, 'nogamma', emax(4), 1, 2)
wrong(iid, 'two', F(4, 5) * emax(2), 1, 2)
# double estimates: choose with set A, value with an independent set B, enumerated over all 2^8 cases
dbl = F(0)
for sa in product((F(1, 2), F(-1, 2)), repeat=4):
    pick = max(range(4), key=lambda i: sa[i])
    for sb in product((F(1, 2), F(-1, 2)), repeat=4):
        dbl += sb[pick]
ex._rec(dbl / 2 ** 8 == 0, 'f-max-bias: choosing with one set and valuing with another gives an expected target of 0', '')
key(iid, dbl / 2 ** 8, 2)
wrong(iid, 'single', F(4, 5) * emax(4), 2, 2)
for v_ in (0, 0.5):
    say(iid, 'prose', v_)
say(iid, 'question', 2, 0)
for v_ in (-0.5, '\\tfrac14', '\\tfrac34', 0.5, round(float(emax(2)), 2)):
    say(iid, 'feedback.correct', v_, 0)
say(iid, 'feedback.byKey.zero', 0, 0)
say(iid, 'feedback.byKey.half', -0.5, 0)
for v_ in (4, 0, 0.8):
    say(iid, 'question', v_, 1)
for v_ in (-0.5, 4, '\\tfrac1{16}', '\\tfrac{15}{16}', 0.5, float(emax(4)), 0.8, round(float(F(4, 5) * emax(4)), 2)):
    say(iid, 'feedback.correct', v_, 1)
say(iid, 'feedback.generic', 4, 1)
say(iid, 'feedback.byKey.nogamma', 0.8, 1)
say(iid, 'feedback.byKey.two', 2, 1)
say(iid, 'feedback.byKey.two', 4, 1)
for v_ in (4, 0, 0.8):
    say(iid, 'question', v_, 2)
for v_ in (0.5, 0.8, 0):
    say(iid, 'feedback.correct', v_, 2)

iid = 'f-leashed-advantage'
beta = F(5, 100)
rm = [F(14, 10), F(6, 10), F(2), F(1)]
gp = [2, -1, 12, 0]
lr_ = [r - beta * g_ for r, g_ in zip(rm, gp)]
ex._rec(lr_ == [F(13, 10), F(65, 100), F(14, 10), F(1)], 'f-leashed-advantage: leashed rewards 1.3, 0.65, 1.4, 1.0', str(lr_))
key(iid, lr_[2], 0)
wrong(iid, 'sign', rm[2] + beta * 12, 0)
wrong(iid, 'nobeta', rm[2] - 12, 0)
bl = sum(lr_) / 4
key(iid, lr_[2] - bl, 1, 4)
wrong(iid, 'rawbase', lr_[2] - sum(rm) / 4, 1, 4)
wrong(iid, 'nobase', lr_[2], 1)
ex._rec(correct_ids(iid, 2) == ['cut'], 'f-leashed-advantage: the key says the leash shrinks the advantage', '')
raw_adv = rm[2] - sum(rm) / 4
ex._rec(raw_adv == F(3, 4) and sum(rm) / 4 == F(5, 4), 'f-leashed-advantage: without the leash, 2.0 - 1.25 = 0.75', '')
for v_ in (0.05, 1.4, 0.6, 2.0, 1.0, 2, -1, 12, 0):
    say(iid, 'prose', v_)
for v_ in (2.0, 0.05, 12, 1.4):
    say(iid, 'feedback.correct', v_, 0)
say(iid, 'feedback.byKey.nobeta', 0.05, 0)
say(iid, 'question', 3, 0)
for v_ in (1.30, 0.65, 1.40, 1.00, float(bl), 1.4, round(float(lr_[2] - bl), 4)):
    say(iid, 'feedback.correct', v_, 1)
say(iid, 'question', 3, 1)
for v_ in (2.0, 1.25, 0.75, round(float(lr_[2] - bl), 4)):
    say(iid, 'feedback.correct', v_, 2)
say(iid, 'widget.options', round(float(lr_[2] - bl), 4), 2)
say(iid, 'question', 3, 2)

iid = 'f-arena-chain'
oab, obc = F(7, 3), F(6, 4)
oac = oab * obc
pac = oac / (1 + oac)
ex._rec(pac == F(7, 9), 'f-arena-chain: odds 7/3 x 3/2 = 7/2, a chance of 7/9', '')
key(iid, pac, 0, 4)
wrong(iid, 'product', F(7, 10) * F(6, 10), 0)
wrong(iid, 'mean', (F(7, 10) + F(6, 10)) / 2, 0)
key(iid, -math.log2(float(1 - pac)), 1, 4)
wrong(iid, 'winner', -math.log2(float(pac)), 1, 4)
wrong(iid, 'nats', -math.log(float(1 - pac)), 1, 4)
lg1, lg2 = math.log(7 / 3), math.log(1.5)
shown(iid, lambda a, b: 1 / (1 + math.exp(-(a + b))), (round(lg1, 4), round(lg2, 4)), part=0, exact=(lg1, lg2))
for v_ in (0.7, 0.6):
    say(iid, 'prose', v_)
for v_ in (0.7, 0.3, round(lg1, 4), 0.6, 0.4, round(lg2, 4), round(lg1 + lg2, 4), round(float(pac), 4)):
    say(iid, 'feedback.correct', v_, 0)
for v_ in (1, round(float(pac), 4), round(float(1 - pac), 4), round(-math.log2(float(1 - pac)), 4)):
    say(iid, 'feedback.correct', v_, 1)
for v_ in ('7/3', '3/2', '7/2', '7/9', round(float(pac), 4), 2):
    say(iid, 'explain.text', v_)

iid = 'f-serve-or-train'
Nb, Db = 7 * 10 ** 9, 14 * 10 ** 10
Ctr = 6 * Nb * Db
Tm = F(Ctr, 2 * Nb)
ex._rec(Tm == 3 * Db, 'f-serve-or-train: serving matches training after 3D tokens', '')
key(iid, F(Ctr, 10 ** 21), 0, 2)
wrong(iid, 'fwd', F(2 * Nb * Db, 10 ** 21), 0, 2)
key(iid, Tm / 10 ** 11, 1, 1)
wrong(iid, 'six', F(Ctr, 6 * Nb) / 10 ** 11, 1, 1)
Ns, Ds = Nb // 2, 2 * Db
tr_s = 6 * Ns * Ds
sv_s = 2 * Ns * Tm
ex._rec(tr_s == Ctr, 'f-serve-or-train: half the size on twice the tokens costs the same to train', '')
key(iid, (tr_s + sv_s) / 10 ** 21, 2, 2)
wrong(iid, 'trainonly', F(tr_s, 10 ** 21), 2, 2)
wrong(iid, 'big', F(2 * Ctr, 10 ** 21), 2, 2)
for v_ in ('7 \\times 10^9', '1.4 \\times 10^{11}', 6, 2):
    say(iid, 'prose', v_)
say(iid, 'question', '10^{21}', 0)
for v_ in (6, '7 \\times 10^9', '1.4 \\times 10^{11}', round(Ctr / 1e21, 2)):
    say(iid, 'feedback.correct', v_, 0)
say(iid, 'feedback.generic', 6, 0)
say(iid, 'feedback.byKey.fwd', 2, 0)
say(iid, 'feedback.correct', '5.88 \\times 10^{21}', 0)
say(iid, 'question', '10^{11}', 1)
say(iid, 'feedback.correct', '4.2 \\times 10^{11}', 1)
for v_ in (6, 2, 3, round(float(Tm) / 1e11, 1)):
    say(iid, 'feedback.correct', v_, 1)
say(iid, 'feedback.byKey.six', 2, 1)
say(iid, 'feedback.byKey.six', 6, 1)
say(iid, 'question', '10^{21}', 2)
say(iid, 'question', f'{float(Tm) / 1e11:.1f} \\times 10^{{11}}', 2)
say(iid, 'question', 2, 2)
for v_ in (6, '3.5 \\times 10^9', '2.8 \\times 10^{11}', round(tr_s / 1e21, 2), 2, round(float(Tm) / 1e11, 1), round(float(sv_s) / 1e21, 2), round(float(tr_s + sv_s) / 1e21, 2)):
    say(iid, 'feedback.correct', v_, 2)
say(iid, 'feedback.generic', 6, 2)
say(iid, 'feedback.generic', 2, 2)
say(iid, 'feedback.byKey.trainonly', 2, 2)
for v_ in ('5.88 \\times 10^{21}', '4.2 \\times 10^{11}', '2.94 \\times 10^{21}'):
    say(iid, 'feedback.correct', v_, 2)
for v_ in (round(tr_s / 1e21, 2), round(float(tr_s + sv_s) / 1e21, 2), round(2 * Ctr / 1e21, 2)):
    say(iid, 'explain.text', v_)

iid = 'f-decode-agent'
bytes_tok = 8 * 10 ** 9 * 2
tps = F(32 * 10 ** 11, bytes_tok)
ex._rec(tps == 200, 'f-decode-agent: 3.2e12 / 1.6e10 = 200 tokens a second', '')
key(iid, tps, 0)
wrong(iid, 'fp32', F(32 * 10 ** 11, 8 * 10 ** 9 * 4), 0)
wrong(iid, 'onebyte', F(32 * 10 ** 11, 8 * 10 ** 9), 0)
dec = F(9 * 150) / tps
wall = dec + 8 * F(4, 10)
key(iid, wall, 1, 2)
wrong(iid, 'ninetools', wall + F(4, 10), 1, 2)
wrong(iid, 'notools', dec, 1, 2)
for v_ in (8, 2, 3.2):
    say(iid, 'prose', v_)
for v_ in ('8 \\times 10^9', 2, '1.6 \\times 10^{10}', '3.2 \\times 10^{12}', 200):
    say(iid, 'feedback.correct', v_, 0)
say(iid, 'feedback.byKey.fp32', 2, 0)
say(iid, 'feedback.byKey.fp32', 4, 0)
say(iid, 'feedback.byKey.onebyte', 2, 0)
say(iid, 'feedback.byKey.onebyte', 1, 0)
for v_ in (9, 150, 0.4):
    say(iid, 'question', v_, 1)
for v_ in (9, 150, 200, float(dec), 8, 3.2, float(wall)):
    say(iid, 'feedback.correct', v_, 1)
say(iid, 'feedback.byKey.ninetools', 8, 1)
say(iid, 'feedback.byKey.notools', 8, 1)
say(iid, 'feedback.byKey.notools', 0.4, 1)
say(iid, 'explain.text', 1)

iid = 'f-tool-router'
qv = [2, 1, 0]
tl = [[1, 1, 1], [4, 1, 1], [0, 2, 1]]


def cosine(a, b):
    num = sum(x * y for x, y in zip(a, b))
    return num / math.sqrt(sum(x * x for x in a)) / math.sqrt(sum(y * y for y in b))


cs = [cosine(qv, t) for t in tl]
ex._rec(max(range(3), key=lambda i: cs[i]) == 1, 'f-tool-router: get_price has the highest cosine', '')
key(iid, cs[1], 0, 4)
wrong(iid, 'dot', sum(x * y for x, y in zip(qv, tl[1])), 0)
ranks = [1] * 5 + [2] * 2 + [3]
mrr = sum(F(1, r) for r in ranks) / len(ranks)
key(iid, mrr, 1, 4)
wrong(iid, 'top1', F(ranks.count(1), len(ranks)), 1)
wrong(iid, 'meanrank', F(sum(ranks), len(ranks)), 1)
shown(iid, lambda d_, a, b: d_ / math.sqrt(a * b), (9, 5, 18), part=0)
for v_ in (2, 1, 0, 4):
    say(iid, 'prose', v_)
for v_ in (9, round(cs[1], 4), round(cs[0], 4), round(cs[2], 4)):
    say(iid, 'feedback.correct', v_, 0)
for v_ in (8, 5, 2):
    say(iid, 'question', v_, 1)
for v_ in (5, 1, 2, '\\tfrac12', '\\tfrac13', 8, round(float(mrr), 4)):
    say(iid, 'feedback.correct', v_, 1)
say(iid, 'feedback.generic', 8, 1)
say(iid, 'feedback.generic', 1, 1)
say(iid, 'explain.text', 5)
say(iid, 'explain.text', 8)
ex._rec(F(len([r for r in ranks if r > 1]), len(ranks)) == F(3, 8) > F(1, 3) and ranks.count(1) == 5, 'f-tool-router: 5 of 8 rank the right tool first, so 3 of 8, more than one in three, start wrong', '')
say(iid, 'explain.text', 'one in three')

iid = 'f-before-cutoff'
pa8, pb8, n8 = F(81, 100), F(64, 100), 300
var8 = pa8 * (1 - pa8) / n8 + pb8 * (1 - pb8) / n8
se8 = math.sqrt(float(var8))
z8 = float(pa8 - pb8) / se8
key(iid, z8, 0, 2)
wrong(iid, 'onese', float(pa8 - pb8) / math.sqrt(float(pa8 * (1 - pa8) / n8)), 0, 2)
shown(iid, lambda s: 0.17 / s, (round(se8, 4),), part=0, exact=(se8,))
ex._rec(correct_ids(iid, 1) == ['seen'] and 4.5 < z8 < 5, 'f-before-cutoff: the gap is almost 5 standard errors', '')
for v_ in (81, 300, 64):
    say(iid, 'prose', v_)
for v_ in (round(se8, 4), 0.17, round(z8, 2)):
    say(iid, 'feedback.correct', v_, 0)
say(iid, 'widget.options', 72.5, 1)
say(iid, 'widget.options', 300, 1)
say(iid, 'widget.options', 5, 1)
say(iid, 'feedback.correct', 64, 1)
say(iid, 'feedback.correct', 0.64, 0)
say(iid, 'feedback.correct', 300, 0)

# ======================================================================= Paper D
iid = 'f-flip-component'
e_, h_, m_ = np.array([1, 0, 2.0]), np.array([0.5, 2, -1]), np.array([2, -0.5, 0.5])
uA, uB = np.array([1, 0, 1.0]), np.array([0, 1, 1.0])
resid = e_ + h_ + m_
lA, lB = float(uA @ resid), float(uB @ resid)
parts_ = [float((uA - uB) @ c) for c in (e_, h_, m_)]
ex._rec(parts_ == [1.0, -1.5, 2.5] and abs(sum(parts_) - (lA - lB)) < 1e-12, 'f-flip-component: the direct effects 1, -1.5, 2.5 add to the difference', str(parts_))
key(iid, lA - lB, 0)
wrong(iid, 'logitA', lA, 0)
wrong(iid, 'logitB', lB, 0)
flips = [k for k, c in zip(('emb', 'head', 'mlp'), (e_, h_, m_)) if float((uA - uB) @ (resid - c)) < 0]
ex._rec(flips == ['mlp'] == correct_ids(iid, 1), 'f-flip-component: only removing the MLP flips the sign', str(flips))
ex._rec(float((uA - uB) @ (resid - e_)) == 1.0 and float((uA - uB) @ (resid - h_)) == 3.5 and float((uA - uB) @ (resid - m_)) == -0.5,
        'f-flip-component: removing each part leaves 1, 3.5 and -0.5', '')
sg = lambda z: 1 / (1 + math.exp(-z))  # noqa: E731
key(iid, sg(float((uA - uB) @ (resid - h_))), 2, 4)
wrong(iid, 'asis', sg(lA - lB), 2, 4)
wrong(iid, 'mlp', sg(float((uA - uB) @ (resid - m_))), 2, 4)
for v_ in (1, 0, 2, 0.5, -1, -0.5):
    say(iid, 'prose', v_)
for v_ in (1, -1, 0, -1.5, 2.5, 2):
    say(iid, 'feedback.correct', v_, 0)
say(iid, 'feedback.byKey.logitA', lB, 0)
for v_ in (1, 3.5, -0.5, 2, 2.5):
    say(iid, None, v_, 1)
for v_ in (2, 1.5, 3.5, round(sg(3.5), 4)):
    say(iid, 'feedback.correct', v_, 2)
say(iid, 'feedback.generic', -1.5, 2)
for v_ in (1, -1.5, 2.5):
    say(iid, 'explain.text', v_)

iid = 'f-three-in-two'
dirs = [np.array([math.cos(t), math.sin(t)]) for t in (0, 2 * math.pi / 3, 4 * math.pi / 3)]
relu = lambda z: max(0.0, z)  # noqa: E731
h23 = dirs[1] + dirs[2]
r_off = relu(float(dirs[0] @ h23) - 0.4)
key(iid, r_off, 0)
wrong(iid, 'norelu', float(dirs[0] @ h23) - 0.4, 0, 4)
wrong(iid, 'lin', float(dirs[0] @ h23), 0, 4)
h12 = dirs[0] + dirs[1]
r_both = relu(float(dirs[0] @ h12) - 0.4)
key(iid, r_both, 1, 1)
wrong(iid, 'alone', relu(1 - 0.4), 1, 4)
wrong(iid, 'nobias', float(dirs[0] @ h12), 1, 1)
ex._rec(correct_ids(iid, 2) == ['pca'], 'f-three-in-two: the key is the top principal directions', '')
c120 = float(dirs[0] @ dirs[1])
ex._rec(abs(c120 + 0.5) < 1e-12, 'f-three-in-two: cos 120 degrees is -0.5', '')
for v_ in (3, 2, 120, 0.4):
    say(iid, 'prose', v_)
say(iid, 'question', 1, 0)
for v_ in (2, 120, round(float(dirs[0] @ h23), 4), 0.4, 0):
    say(iid, 'feedback.correct', v_, 0)
say(iid, 'feedback.generic', 0.4, 0)
say(iid, 'feedback.byKey.lin', 0.4, 0)
say(iid, 'question', 1, 1)
for v_ in (1, 120, 0.5, 0.4, round(r_both, 1)):
    say(iid, 'feedback.correct', v_, 1)
say(iid, 'feedback.generic', 120, 1)
say(iid, 'feedback.byKey.alone', 120, 1)
say(iid, 'feedback.byKey.alone', -0.5, 1)
say(iid, 'feedback.byKey.nobias', 0.4, 1)
say(iid, 'question', 2, 2)
for v_ in (2, 3):
    say(iid, 'widget.options', v_, 2)
say(iid, 'explain.text', round(r_both, 1))

iid = 'f-restore-loop'
steps, work, pen = 12, 3, 2
ret_W = sum(1 for t in range(1, steps + 1) if t % work == 0)         # W earns +1 on steps 3, 6, 9, 12
ret_F = sum(1 for t in range(1, steps + 1))                           # F earns +1 on every step
ex._rec(ret_W == 4 and ret_F == 12 and ret_F - ret_W == 8, 'f-restore-loop: W resolves 4 tickets and F sets 12 flags, a gap of 8', '')
key(iid, ret_F - ret_W, 0)
wrong(iid, 'flags', ret_F, 0)
wrong(iid, 'ratio', work, 0)


def f_rate(p):                                                         # expected reward of one flag, by enumerating the audit
    return (1 - p) * 1 + p * (-pen)


p_hi, p_lo = F(1), F(0)
for _ in range(80):                                                    # bisection on the flag's rate against W's 1/3
    mid = (p_hi + p_lo) / 2
    if f_rate(mid) > F(ret_W, steps):
        p_lo = mid
    else:
        p_hi = mid
ex._rec(abs(float(p_lo) - 2 / 9) < 1e-12 and f_rate(F(2, 9)) == F(1, 3) and F(1) - 3 * F(2, 9) == F(1, 3), 'f-restore-loop: a flag earns 1 - 3p, and 1/3 a step at p = 2/9, by bisection and by solving', str(float(p_lo)))
key(iid, F(2, 9), 1, 3)
wrong(iid, 'lost', 1 - F(1, 3), 1, 3)
wrong(iid, 'keep', (1 - F(1, 3)) / 2, 1, 3)
ex._rec(f_rate(F(1, 5)) == F(2, 5) and F(4, 5) * 1 + F(1, 5) * (-2) == F(2, 5), 'f-restore-loop: at p = 0.2 a flag earns 0.4 a step', '')
key(iid, steps * f_rate(F(1, 5)), 2, 1)
wrong(iid, 'nopen', steps * (1 - F(1, 5)), 2, 1)
wrong(iid, 'keep', steps * (1 - 2 * F(1, 5)), 2, 1)
ex._rec(steps * f_rate(F(1, 5)) == F(24, 5) and F(24, 5) > ret_W and f_rate(F(1, 5)) > F(1, 3), 'f-restore-loop: 4.8 beats 4, so F still wins at p = 0.2', '')
ex._rec(correct_ids(iid, 3) == ['flags'], 'f-restore-loop: the key says F still sets flags', '')
for v_ in (1, 3, 1, 12):
    say(iid, 'prose', v_)
for v_ in (12, 3, 12 // 3, 4, 12, 8):
    say(iid, 'feedback.correct', v_, 0)
for v_ in (-2, 1, 3):
    say(iid, 'question', v_, 1)
for v_ in (1, 1, 2, 3, 1, 3, 2, 9, round(2 / 9, 3)):
    say(iid, 'feedback.correct', v_, 1)
say(iid, 'feedback.byKey.lost', -2, 1)
say(iid, 'feedback.byKey.lost', 1, 1)
say(iid, 'feedback.byKey.lost', 3, 1)
say(iid, 'feedback.byKey.keep', 1, 1)
say(iid, 'feedback.byKey.keep', -2, 1)
say(iid, 'feedback.byKey.keep', 3, 1)
say(iid, 'question', 0.2, 2)
for v_ in (0.8, 1, 0.2, -2, 0.4, 12, 4.8, 4):
    say(iid, 'feedback.correct', v_, 2)
say(iid, 'feedback.byKey.nopen', 0, 2)
say(iid, 'feedback.byKey.nopen', -2, 2)
say(iid, 'feedback.byKey.keep', 1, 2)
say(iid, 'feedback.byKey.keep', -2, 2)
say(iid, 'question', 0.2, 3)
for v_ in (4.8, 4):
    say(iid, 'widget.options', v_, 3)
for v_ in (0.4, 1, 3):
    say(iid, 'widget.options', v_, 3)
for v_ in (0.4, 4.8, 4, 1, 3, 2, 9):
    say(iid, 'feedback.correct', v_, 3)
say(iid, 'question', 0.2, 3)

iid = 'f-five-tries'
rt5 = [F(9, 10), F(1, 2), F(3, 10), F(1, 10), F(1, 10)] + [F(0)] * 5
one_ = sum(rt5) / 10
per = [1 - (1 - p_) ** 5 for p_ in rt5]
five_ = sum(per) / 10
ex._rec(one_ == F(19, 100) and sum(per) == F(361969, 100000), 'f-five-tries: one try 0.19; the five-try chances add to 3.61969', '')
ex._rec([float(x) for x in per[:4]] == [0.99999, 0.96875, 0.83193, 0.40951], 'f-five-tries: the per-task five-try chances', '')
key(iid, one_, 0, 2)
wrong(iid, 'solvable', F(1, 2), 0)
wrong(iid, 'mean5', sum(rt5) / 5, 0, 2)
key(iid, five_, 1, 4)
pooled_ = 1 - (1 - one_) ** 5
wrong(iid, 'pooled', pooled_, 1, 4)
wrong(iid, 'solvable', five_ * 2, 1, 4)
ex._rec(one_ < F(1, 4) < five_ < pooled_, 'f-five-tries: one try is under the line, five tries over it, and the pooled guess overstates', '')
ex._rec(correct_ids(iid, 2) == ['measure'], 'f-five-tries: the key measures the 5-try score', '')
for v_ in (25, 5, 10, 0.9, 0.5, 0.3, 0.1, 0):
    say(iid, 'prose', v_)
for v_ in (0.9, 0.5, 0.3, 0.1, 0, 5, 10, round(float(one_), 2)):
    say(iid, 'feedback.correct', v_, 0)
say(iid, 'feedback.generic', 10, 0)
say(iid, 'feedback.byKey.mean5', 10, 0)
say(iid, 'question', 5, 1)
for v_ in (1, 5, 0.99999, 0.96875, 0.83193, 0.40951, 0, round(10 * float(five_), 5), round(float(five_), 4)):
    say(iid, 'feedback.correct', v_, 1)
for v_ in (1, 5, 10):
    say(iid, 'feedback.generic', v_, 1)
say(iid, 'feedback.byKey.pooled', round(float(one_), 2), 1)
say(iid, 'feedback.byKey.solvable', 10, 1)
say(iid, 'question', 25, 2)
for v_ in (5, 19, 25, round(float(pooled_), 4), round(float(one_), 2), 0, round(float(five_), 4)):
    say(iid, 'widget.options', v_, 2)
for v_ in (round(float(one_), 2), round(float(five_), 4), 5):
    say(iid, 'feedback.correct', v_, 2)

iid = 'f-gap-noise'
ws, wk, ce, n6 = F(69, 100), F(58, 100), F(83, 100), 500
pgr = (ws - wk) / (ce - wk)
ex._rec(pgr == F(11, 25), 'f-gap-noise: the share recovered is 0.11/0.25 = 0.44', '')
key(iid, pgr, 0, 2)
wrong(iid, 'overstudent', (ws - wk) / ws, 0, 2)
wrong(iid, 'rest', (ce - ws) / (ce - wk), 0, 2)
se_s = math.sqrt(float(ws * (1 - ws) / n6))
se_pgr = se_s / float(ce - wk)
rng = np.random.default_rng(7)
sims = (rng.binomial(n6, float(ws), 200000) / n6 - float(wk)) / float(ce - wk)
ex._rec(abs(sims.std() - se_pgr) / se_pgr < 0.01, 'f-gap-noise: a simulation of the 500-example test set agrees with SE/0.25', f'{sims.std()} {se_pgr}')
key(iid, se_pgr, 1, 4)
wrong(iid, 'scoreonly', se_s, 1, 4)
wrong(iid, 'times', se_s * float(ce - wk), 1, 4)
shown(iid, lambda s: s / 0.25, (round(se_s, 4),), part=1, exact=(se_s,))
nreq = next(n for n in range(1, 100000) if 1.96 * math.sqrt(float(ws * (1 - ws)) / n) / float(ce - wk) <= 0.1)
n_exact = (F(196, 100) / (F(1, 10) * (ce - wk))) ** 2 * ws * (1 - ws)
ex._rec(nreq == math.ceil(n_exact) == 1315, 'f-gap-noise: 1,315 examples bring the half-width to 0.1, by search and by formula', str(nreq))
key(iid, nreq, 2)
wrong(iid, 'floor', nreq - 1, 2)
wrong(iid, 'score', next(n for n in range(1, 100000) if 1.96 * math.sqrt(float(ws * (1 - ws)) / n) <= 0.1), 2)
wrong(iid, 'noz', next(n for n in range(1, 100000) if math.sqrt(float(ws * (1 - ws)) / n) / float(ce - wk) <= 0.1), 2)
ex._rec(1.96 * math.sqrt(float(ws * (1 - ws)) / (nreq - 1)) / float(ce - wk) > 0.1, 'f-gap-noise: at 1,314 the half-width is still over 0.1', '')
for v_ in (0.58, 0.83, 0.69, 500):
    say(iid, 'prose', v_)
for v_ in (0.69, 0.58, 0.83, 0.11, 0.25, round(float(pgr), 2)):
    say(iid, 'feedback.correct', v_, 0)
say(iid, 'feedback.byKey.overstudent', 0.25, 0)
for v_ in (0.31, 500, round(se_s, 4), round(se_s, 5), 0.83, 0.58, 0.25, round(se_pgr, 4)):
    say(iid, 'feedback.correct', v_, 1)
say(iid, 'feedback.byKey.scoreonly', 0.25, 1)
say(iid, 'feedback.byKey.times', 0.25, 1)
for v_ in (95, 0.1, 0.69):
    say(iid, 'question', v_, 2)
for v_ in (1.96, 0.31, 0.25, 0.1, 0.025, 0.2139, round(float(n_exact), 2), nreq):
    say(iid, 'feedback.correct', v_, 2)
say(iid, 'feedback.generic', 0.1, 2)
say(iid, 'feedback.byKey.floor', nreq - 1, 2)
say(iid, 'feedback.byKey.floor', 0.1, 2)
say(iid, 'feedback.byKey.score', 0.1, 2)
say(iid, 'feedback.byKey.score', 0.25, 2)
say(iid, 'feedback.byKey.score', 4, 2)
say(iid, 'feedback.byKey.noz', 95, 2)
say(iid, 'feedback.byKey.noz', 1.96, 2)
ex._rec(F(1, 1) / (ce - wk) == 4, 'f-gap-noise: dividing by 0.25 makes the share 4 times noisier', '')
say(iid, 'explain.text', 0.25)
say(iid, 'explain.text', 4)

iid = 'f-critique-note'
se_lit = math.sqrt(0.64 * 0.36 / 760)
ex._rec(round(se_lit, 3) == 0.017 and abs(se_lit - 0.02) < 0.003 and 800 - 40 == 760, 'f-critique-note: one score on 760 questions has SE 0.017, nearly two points; 800 - 40 = 760', '')
ex._rec(abs((64.5 - 63.4) - 1.1) < 1e-12 and 1.1 / 100 < se_lit, 'f-critique-note: the gain of 1.1 points is inside one standard error', '')
for v_ in (200, 63.4, 64.5, 800, 40, 760):
    say(iid, 'prompt', v_)
for v_ in (760, 0.36, round(se_lit, 3), 1.1, 800, 0):
    say(iid, 'model', v_)
for v_ in (0.017, 1.1, 800):
    say(iid, 'rubric', v_)
say(iid, 'explain.text', 1.1)
ex._rec(sum(r['points'] for r in node(P(iid))['rubric']) == 10, 'f-critique-note: the rubric adds to 10', '')

iid = 'f-blend-signals'
# the blend formula, checked by simulating standardised signals with the stated correlations
rng = np.random.default_rng(11)
nsim = 2_000_000
z = rng.standard_normal((nsim, 3))
c1, c2, rho = 0.031, 0.029, 0.6
s1 = z[:, 0]
s2 = rho * s1 + math.sqrt(1 - rho * rho) * z[:, 1]
# returns r with corr(s1, r) = c1 and corr(s2, r) = c2: solve for the weights on s1, s2 and fresh noise
A2 = np.array([[1, rho], [rho, 1]])
wts = np.linalg.solve(A2, np.array([c1, c2]))
rest = math.sqrt(1 - wts @ A2 @ wts)
r = wts[0] * s1 + wts[1] * s2 + rest * z[:, 2]
blend = (s1 + s2) / 2
icb_sim = float(np.corrcoef(blend, r)[0, 1])
icb = (c1 + c2) / 2 / math.sqrt((1 + rho) / 2)
ex._rec(abs(icb_sim - icb) < 0.002, 'f-blend-signals: a simulation of the two signals agrees with the blend formula', f'{icb_sim} {icb}')
icb_exact = float((wts @ A2 @ np.array([0.5, 0.5])) / math.sqrt(np.array([0.5, 0.5]) @ A2 @ np.array([0.5, 0.5])))
key(iid, icb_exact, 0, 4)
wrong(iid, 'mean', (c1 + c2) / 2, 0)
wrong(iid, 'norho', (c1 + c2) / 2 / math.sqrt(1 + rho), 0, 4)
lo_r, hi_r = 0.0, 1.0
for _ in range(200):                                   # bisection: the blend's correlation falls as rho rises
    mid = (lo_r + hi_r) / 2
    if (c1 + c2) / 2 / math.sqrt((1 + mid) / 2) > c1:
        lo_r = mid
    else:
        hi_r = mid
key(iid, lo_r, 1, 4)
wrong(iid, 'noroot', 2 * ((c1 + c2) / 2 / c1) - 1, 1, 4)
ex._rec(correct_ids(iid, 2) == ['test'], 'f-blend-signals: the key tests the blend first', '')
for v_ in (500, 0.031, 0.029, 0.6, 2, 1):
    say(iid, 'prose', v_)
for v_ in (0.030, round(math.sqrt(0.8), 4), round(icb, 4)):
    say(iid, 'feedback.correct', v_, 0)
say(iid, 'feedback.generic', 0.6, 0)
say(iid, 'feedback.generic', 2, 0)
say(iid, 'feedback.byKey.norho', 0.6, 0)
say(iid, 'feedback.byKey.norho', 2, 0)
say(iid, 'question', 0.031, 1)
for v_ in (0.030, 2, 0.031, round(lo_r, 4)):
    say(iid, 'feedback.correct', v_, 1)
say(iid, 'feedback.generic', 0.031, 1)
say(iid, 'feedback.byKey.noroot', 0.030, 1)
say(iid, 'feedback.byKey.noroot', 0.031, 1)
se_icb = 0.1 / math.sqrt(60)
gain_b = icb - c1
ex._rec(0.15 < gain_b / se_icb < 0.25 and round(gain_b, 4) == 0.0025, 'f-blend-signals: the gain of 0.0025 is about a fifth of the 0.0129 standard error', f'{gain_b / se_icb}')
ex._rec(abs((c1 - c2) - 0.002) < 1e-12, 'f-blend-signals: the net leads boosting by 0.002', '')
for v_ in (60, 0.1, round(se_icb, 4)):
    say(iid, 'question', v_, 2)
for v_ in (60, round(icb, 4), 0.031, round(gain_b, 4), round(se_icb, 4), 0.002, 0.03, 500):
    say(iid, 'widget.options', v_, 2)
say(iid, 'feedback.correct', round(gain_b, 4), 2)
say(iid, 'feedback.correct', round(se_icb, 4), 2)
say(iid, 'feedback.correct', round(lo_r, 2), 2)
say(iid, 'feedback.generic', 60, 2)

# ======================================================================= code items, run in CPython as the page runs them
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


def run_page(src, w, cases, tag=None, swap=None):
    """One namespace: ZQ_LIB, the prelude, the code, then each case's setup and call in order. `swap` replaces names
    after the code loads (route B puts a second implementation in place of the learner's functions)."""
    out = []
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
            with np.errstate(all='ignore'):
                if c.get('setup'):
                    exec(c['setup'], ns)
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
    return out


def code_checks(iid, swap):
    w = node(W(iid))
    sol = run_page(w['solution'], w, w['tests'], tag=iid)
    ex._rec(all(r_ == 'ok' for r_ in sol), f'{iid}: solution passes all {len(sol)} hidden tests', str(sol))
    sol_ex = run_page(w['solution'], w, w['examples'])
    ex._rec(all(r_ == 'ok' for r_ in sol_ex), f'{iid}: solution passes the examples', str(sol_ex))
    st = run_page(w['starter'], w, w['tests'])
    ex._rec(all(r_ != 'ok' for r_ in st), f'{iid}: starter fails all {len(st)} hidden tests', str(st))
    ex._rec(f'runs {len(w["tests"])} hidden tests' in w['how'], f'{iid}: how names {len(w["tests"])} tests', '')
    ex._rec(len(w['mutants']) >= 2, f'{iid}: at least two mutants', '')
    for m_ in w['mutants']:
        res = run_page(m_['source'], w, w['tests'])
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
    rb = run_page('', w, w['tests'] + w['examples'], swap=swap)
    ex._rec(all(r_ == 'ok' for r_ in rb), f'{iid}: route B reproduces every expect', str(rb))
    slow = max(v for (t, _), v in TIMES.items() if t == iid)
    ex._rec(slow < (5 + w.get('budget', 0) / 1000) / 3, f'{iid}: the slowest case takes {slow:.3f} s, under a third of its limit', '')
    return w


def ent_route_b(ns):
    """The entropy in bits from Python floats: log-chances from a log-sum-exp by math.fsum, then plain loops."""
    def lp2(logits):
        z = [float(x) for x in logits]
        m = max(z)
        lse = m + math.log(math.fsum(math.exp(x - m) for x in z))
        return [(x - lse) / LN2 for x in z]

    def ent(logits):
        return -math.fsum((2.0 ** a) * a for a in lp2(logits))

    def grad(logits):
        lp = lp2(logits)
        h = -math.fsum((2.0 ** a) * a for a in lp)
        return np.array([-(2.0 ** a) * (a + h) for a in lp])
    ns['entropy_from_logits'] = ent
    ns['entropy_from_logits_grad'] = grad


iid = 'f-entropy-bonus'
code_checks(iid, ent_route_b)
for v_ in (1000, '1e-9', '1e-12', 0, 'Three', 'Four', 'two', 'three', 'one'):
    say(iid, 'widget.how', v_)
say(iid, 'question', 0)
say(iid, 'feedback.correct', 0)
say(iid, 'feedback.byKey.test-1', 2)
say(iid, 'feedback.byKey.test-3', 0)
say(iid, 'feedback.byKey.test-4', 0)
say(iid, 'feedback.byKey.test-7', 0)
say(iid, 'explain.text', 0)


def lg_route_b(ns):
    """A second league: the line from SciPy's ndtri, the clustered SE by a matrix of cluster indicators in NumPy,
    the verdict from the ends of the interval."""
    from scipy.special import ndtri

    def zl(m):
        return float(ndtri(1 - 0.05 / (2 * m)))

    def lg(base, models, clusters):
        z = zl(len(models))
        ids = sorted(set(clusters))
        M = np.array([[1.0 if c == g else 0.0 for c in clusters] for g in ids])
        out = {}
        for name, a in models.items():
            d = np.array(a, float) - np.array(base, float)
            gap = float(d.mean())
            se = math.sqrt(float(((M @ (d - gap)) ** 2).sum())) / d.size
            lo_, hi_ = gap - z * se, gap + z * se
            out[name] = (gap, lo_, hi_, 'better' if lo_ > 0 else ('worse' if hi_ < 0 else 'unclear'))
        return out
    ns['z_line'] = zl
    ns['league'] = lg


iid = 'f-league-table'
wl = code_checks(iid, lg_route_b)
for v_ in (24, 6, 0, 1, 5, 0.05, '1e-9', 'Two', 'Six', 'four', 'two'):
    say(iid, None, v_)
say(iid, 'feedback.byKey.test-1', 2)
say(iid, 'feedback.byKey.test-1', 1)
pl = {}
exec(wl['prelude'], pl)
exec(wl['solution'], pl)
exec(wl['tests'][3]['setup'], pl)
lq = pl['league'](pl['base'], pl['models'], pl['cl'])['Q']
se_q = (lq[0] - lq[1]) / pl['z_line'](4)
ex._rec(lq[0] - 1.96 * se_q > 0 > lq[1] and len(set(pl['cl'])) == 6 and len(pl['cl']) == 24, 'f-league-table: Q clears 1.96 but not the line for four models; 24 questions in 6 passages', '')
ex._rec(sorted(pl['cl'].count(g) for g in set(pl['cl'])) == [2, 3, 4, 4, 5, 6], 'f-league-table: the passages are of unequal size', '')
say(iid, 'explain.text', 1.96)


def paths_route_b(ns):
    """A second path patcher: the model rebuilt from the prelude's EMB, W and U with NumPy, each path recomputed from
    the residual stream by hand (h2 recomputed from the clean h1 for the total and the via path only)."""
    E, Wd, U = ns['EMB'], ns['W'], ns['U']

    def stream(tokens):
        n = len(tokens)
        x = np.zeros(4)
        for k, t in enumerate(tokens):
            x = x + (k + 1) / n * np.array(E[t])
        a0 = np.tanh(Wd['h0'] @ x)
        a1 = np.tanh(Wd['h1'] @ x)
        a2 = np.tanh(Wd['h2'] @ (x + a1))
        return x, a0, a1, a2

    def ld(r, g, b):
        r = r / math.sqrt(float(np.mean(r ** 2)))              # the final norm, written out
        return float((U[g] - U[b]) @ r)

    def paths(clean, corrupt, good, bad):
        xc, c0, c1, c2 = stream(clean)
        xk, k0, k1, k2 = stream(corrupt)
        Lc, Lk = ld(xc + c0 + c1 + c2, good, bad), ld(xk + k0 + k1 + k2, good, bad)
        h2t = np.tanh(Wd['h2'] @ (xk + c1))
        s = lambda p: (p - Lk) / (Lc - Lk)  # noqa: E731
        return (s(ld(xk + k0 + c1 + h2t, good, bad)), s(ld(xk + k0 + c1 + k2, good, bad)), s(ld(xk + k0 + k1 + h2t, good, bad)))
    ns['h1_paths'] = paths


iid = 'f-two-paths'
wp = code_checks(iid, paths_route_b)
say(iid, 'widget.how', '1e-9')
say(iid, 'widget.how', 'Three')
say(iid, 'widget.how', 'One')
say(iid, 'widget.how', 'two')
pn = {}
exec(wp['prelude'], pn)
ex._rec(len(pn['HEADS']) == 3 and pn['CORRUPT'][0] == 'Cy' and pn['CLEAN'][1:] == pn['CORRUPT'][1:],
        'f-two-paths: three heads; CORRUPT is CLEAN with Cy in place of Ann', '')
lc, _ = pn['run'](pn['CLEAN'])
lk, _ = pn['run'](pn['CORRUPT'])
ldc, ldk = lc['Ann'] - lc['Cy'], lk['Ann'] - lk['Cy']
say(iid, 'prose', round(ldc, 4))
say(iid, 'prose', round(ldk, 4))
rbp = {}
paths_route_b(pn)
tp, dp, vp = pn['h1_paths'](pn['CLEAN'], pn['CORRUPT'], 'Ann', 'Cy')
ex._rec(0.4 < vp / tp < 0.6, 'f-two-paths: about half of h1\'s share flows through h2', f'{vp / tp}')
ex._rec(pn['share'](1.0, 5.0, -1.0) == 1 / 3, 'f-two-paths: the example share is a third', '')

# ======================================================================= exam-wide checks
allw = set()
for it in items:
    if 'widget' in it:
        allw |= {(it['id'], None, w_['id']) for w_ in it['widget'].get('wrong', [])}
    for k, pt_ in enumerate(it.get('parts', [])):
        allw |= {(it['id'], k, w_['id']) for w_ in pt_['widget'].get('wrong', [])}
ex._rec(allw <= CHECKED, f'every one of the {len(allw)} numeric slips is recomputed', str(sorted(allw - CHECKED)))
ramp = {dd: sum(1 for it in items if it['difficulty'] == dd) for dd in (1, 2, 3, 4, 5)}
ex._rec(ramp == {1: 0, 2: 1, 3: 12, 4: 13, 5: 5} and len(items) == 31, f'ramp {ramp} for 31 items: weighted to 3 to 5', '')
for p in papers:
    pace = sum(it['pace'] for it in p['items'])
    ex._rec(pace / 60 <= p['minutes'] - 5, f'{p["id"]}: paces add to {pace / 60:.1f} min, inside its {p["minutes"]} minutes with slack', '')
    ex._rec(any(it['difficulty'] == 5 for it in p['items']), f'{p["id"]}: at least one item at difficulty 5', '')
used = {s for it in items for s in it['skills']}
ex._rec(used == set(doc['skills']), f'the skills map lists exactly the {len(used)} skills the items use', '')
courses = set()
cdir = os.path.join(APP, 'content', 'courses')
owner = {}
for c in os.listdir(cdir):
    pth = os.path.join(cdir, c, 'course.json')
    if os.path.exists(pth):
        cj = json.load(open(pth, encoding='utf8'))
        for s in cj.get('skills', {}):
            owner[s] = (c, cj.get('strand'))
ex._rec(all(owner[s][1] == 'ai' for s in used), 'every skill belongs to an ai-strand course', '')
covered = {owner[s][0] for s in used}
ai_courses = {c for c, st in owner.values() if st == 'ai'}
ex._rec(covered == ai_courses and len(ai_courses) == 17, f'the items reach all {len(ai_courses)} AI courses', str(sorted(ai_courses - covered)))
joined = sum(1 for it in items if len({owner[s][0] for s in it['skills']}) >= 2)
ex._rec(joined >= 24, f'{joined} of 31 items join skills from two courses or more', '')
chw = []
for it in items:
    for w_ in [it.get('widget')] + [pt_['widget'] for pt_ in it.get('parts', [])]:
        if w_ and w_.get('kind') == 'choice':
            ln = [(len(o['text']), bool(o.get('correct'))) for o in w_['options']]
            chw.append(max(l_ for l_, c_ in ln if c_) > max(l_ for l_, c_ in ln if not c_))
shw = []
for it in items:
    for w_ in [it.get('widget')] + [pt_['widget'] for pt_ in it.get('parts', [])]:
        if w_ and w_.get('kind') == 'choice':
            ln = [(len(o['text']), bool(o.get('correct'))) for o in w_['options']]
            shw.append(min(l_ for l_, c_ in ln if c_) < min(l_ for l_, c_ in ln if not c_))
ex._rec(sum(chw) * 3 <= len(chw) and sum(shw) * 2 <= len(shw), f'the correct option is the longest in {sum(chw)} and the shortest in {sum(shw)} of {len(chw)} choice widgets: at most a third, and at most half', '')
code_n = sum(1 for it in items if it.get('widget', {}).get('kind') == 'code')
ex._rec(code_n == 3, 'three code items, none of which trains', '')
say_doc = lambda v_: ex.expect('exam', 'description', v_)  # noqa: E731
say_doc('Three')
ex.check_wrongs()
# engine pass AM (1311): the radicands 18 and 90 of the cosine 9 / sqrt(90) are read now
ex.claim(sum(a * b for a, b in zip(qv, tl[1])) == 9 and sum(a * a for a in qv) == 5 and sum(b * b for b in tl[1]) == 18 and abs(9 / math.sqrt(5 * 18) - 0.9487) < 5e-5, 'f-tool-router: q.t = 9, |q|^2 = 5, |t|^2 = 18, cosine 9 / sqrt(5 x 18) = 0.9487', covers=[18, 90])
ex.report()
