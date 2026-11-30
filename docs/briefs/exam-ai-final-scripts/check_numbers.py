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


cands = {'one': (1, -2, F(-1, 2)), 'any': (1, 0, F(-1, 2)), 'two': (0, 1, F(-1, 2)), 'none': (-1, 0, F(1, 2))}
want = {'one': lambda s_: s_ == 1, 'any': lambda s_: s_ >= 1, 'two': lambda s_: s_ >= 2, 'none': lambda s_: s_ == 0}
for k_, wts in cands.items():
    ex._rec(all(o == int(want[k_](s_)) for s_, o in net3(*wts)), f'f-one-of-three: weights "{k_}" fire exactly as its line says', '')
ex._rec(correct_ids(iid) == ['one'], 'f-one-of-three: the key is the exactly-one weights', '')
ex._rec(1 - 2 - F(1, 2) == F(-3, 2) and 1 - F(1, 2) == F(1, 2), 'f-one-of-three: sums 0.5 with one input on, -1.5 with two or three', '')
for v in (0.5, 1.5, -2, -0.5, 0, 2, 3):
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

iid = 'f-move-pairs'
alpha = ['U', 'D', '.']
cnt = {}
for wd in ('UDD', 'UD', 'DUU'):
    s = '.' + wd + '.'
    for k in range(len(s) - 1):
        cnt[s[k:k + 2]] = cnt.get(s[k:k + 2], 0) + 1


def p_sm(x, y):
    row = sum(cnt.get(x + z, 0) for z in alpha)
    return F(cnt.get(x + y, 0) + 1, row + 3)


ex._rec(sum(cnt.get('D' + z, 0) for z in alpha) == 4 and cnt['DU'] == 1 and cnt['DD'] == 1 and cnt['D.'] == 2,
        'f-move-pairs: after D come D once, U once and . twice', str(cnt))
key(iid, p_sm('D', 'U'), 0, 4)
wrong(iid, 'raw', F(cnt['DU'], 4), 0)
wrong(iid, 'plusone', F(cnt['DU'] + 1, 4 + 1), 0)
seq = '.DDU.'
ch = [p_sm(seq[k], seq[k + 1]) for k in range(4)]
ex._rec(ch == [F(1, 3), F(2, 7), F(2, 7), F(2, 7)], 'f-move-pairs: the four smoothed chances are 1/3, 2/7, 2/7, 2/7', str(ch))
bits = [-math.log2(float(c)) for c in ch]
mb = sum(bits) / 4
key(iid, mb, 1, 4)
wrong(iid, 'nats', mb * LN2, 1, 4)
wrong(iid, 'sum', sum(bits), 1, 4)
ppl = 2 ** mb
key(iid, ppl, 2, 3)
wrong(iid, 'e', math.exp(mb), 2, 3)
ex._rec(ppl > 3, 'f-move-pairs: the perplexity is above 3, worse than a blind guess among 3 symbols', '')
shown(iid, lambda b: 2 ** b, (round(mb, 5),), part=2, exact=(mb,))
say(iid, 'prose', 1)
say(iid, 'prose', 3)
for v in (1, 4, 3, round(float(p_sm('D', 'U')), 4)):
    say(iid, 'feedback.correct', v, 0)
say(iid, 'feedback.byKey.raw', '1/4', 0)
say(iid, 'feedback.byKey.plusone', 3, 0)
say(iid, 'feedback.byKey.plusone', 1, 0)
say(iid, 'question', 4, 1)
for v in ('\\tfrac13', '\\tfrac27', round(bits[0], 4), round(bits[1], 4), round(mb, 4)):
    say(iid, 'feedback.correct', v, 1)
say(iid, 'feedback.byKey.sum', 4, 1)
say(iid, 'feedback.correct', round(mb, 5), 2)
say(iid, 'feedback.correct', round(ppl, 3), 2)
say(iid, 'feedback.byKey.e', 2, 2)
say(iid, 'feedback.generic', 2, 2)
say(iid, 'explain.text', round(ppl, 3))
say(iid, 'explain.text', 3)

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

iid = 'f-shifted-text'
pp, qq = [F(5, 10), F(3, 10), F(2, 10)], [F(1, 4), F(1, 4), F(1, 2)]
CE = sum(float(a) * -math.log2(float(b)) for a, b in zip(pp, qq))
ex._rec(abs(CE - 1.8) < 1e-12, 'f-shifted-text: the loss is exactly 1 + 0.6 + 0.2 = 1.8 bits', '')
Hp = H2(pp)
KL = sum(float(a) * math.log2(float(a / b)) for a, b in zip(pp, qq))
ex._rec(abs(CE - Hp - KL) < 1e-12, 'f-shifted-text: loss = entropy + KL', '')
key(iid, CE, 0, 4)
wrong(iid, 'entropy', Hp, 0, 4)
wrong(iid, 'swap', sum(float(b) * -math.log2(float(a)) for a, b in zip(pp, qq)), 0, 4)
key(iid, KL, 1, 4)
wrong(iid, 'reverse', sum(float(b) * math.log2(float(b / a)) for a, b in zip(pp, qq)), 1, 4)
for v in (0.25, 0.5, 0.3, 0.2):
    say(iid, 'prose', v)
for v in (0.5, 4, 0.3, 0.2, 2, 1, 0.6, 1.8):
    say(iid, 'feedback.correct', v, 0)
for v in (0.5, 0.3, 0.2):
    say(iid, 'feedback.byKey.swap', v, 0)
for v in (round(Hp, 4), 1.8, round(KL, 4)):
    say(iid, 'feedback.correct', v, 1)
for v in (1.8, round(Hp, 4), round(KL, 4)):
    say(iid, 'explain.text', v)

iid = 'f-chatbot-sum'
good = F(2400) * F(105, 100) ** 3
simple = 2400 + 3 * F(5, 100) * 2400
ex._rec(good == F(277830, 100) and simple == 2760 and good - simple == F(1830, 100), 'f-chatbot-sum: compound £2,778.30, simple £2,760, a gap of £18.30', '')
ex._rec(correct_ids(iid) == ['check'], 'f-chatbot-sum: the key recomputes the sum', '')
for v in (2400, 3, 5, 2760):
    say(iid, 'prose', v)
for v in (2400, 1.05, 2778.30, 5):
    say(iid, 'feedback.correct', v)
say(iid, 'widget.options', 18.30)
say(iid, 'widget.options', 2778.30)

iid = 'f-never-stops'
ex._rec(correct_ids(iid) == ['mask'], 'f-never-stops: the key blames the mask on the end marker', '')

# ======================================================================= Paper B
iid = 'f-bf16-steps'


def to_bf16(x):
    """Round a float to bf16 by its float32 bits: keep the top 16 bits, round to nearest with ties to even."""
    b = int(np.array([x], dtype=np.float32).view(np.uint32)[0])
    lower = b & 0xFFFF
    upper = b >> 16
    if lower > 0x8000 or (lower == 0x8000 and upper & 1):
        upper += 1
    return float(np.array([upper << 16], dtype=np.uint32).view(np.float32)[0])


ex._rec(to_bf16(1.5) == 1.5 and to_bf16(1.0 + 2 ** -7) == 1.0 + 2 ** -7 and to_bf16(1.0 + 2 ** -8) == 1.0, 'f-bf16-steps: bf16 numbers in [1, 2) are 2^-7 apart', '')
wb = F(3, 2)
for _ in range(10):
    wb = F(to_bf16(float(wb - F(2, 1000))))
key(iid, wb, 0)
wrong(iid, 'exact', F(3, 2) - 10 * F(2, 1000), 0)
wrong(iid, 'onegrid', F(3, 2) - F(1, 128), 0)
wm = F(3, 2) - 10 * F(2, 1000)
used = to_bf16(float(wm))
key(iid, used, 1)
ex._rec(used == 1.4765625 and abs(1.48 - 1.4765625) < abs(1.484375 - 1.48), 'f-bf16-steps: 1.48 rounds to 1.4765625, not 1.484375', '')
wrong(iid, 'stuck', 1.5, 1)
wrong(iid, 'exact', wm, 1)
lost = [k for k in range(1, 2000) if to_bf16(1.5 - k * 2 ** -16) == 1.5]
ex._rec(max(lost) * 2 ** -16 == 2 ** -8, 'f-bf16-steps: the largest lost step is 2^-8 (a tie, rounded to the even 1.5)', '')
key(iid, 1000 * max(lost) * 2 ** -16, 2, 3)
wrong(iid, 'gap', 1000 * 2 ** -7, 2, 3)
for v_ in (0.002, 1.5, 1, 2, 0.0078125):
    say(iid, 'prose', v_)
say(iid, 'question', 10, 0)
for v_ in (1.5, 0.002, 1.498, 1.4921875):
    say(iid, 'feedback.correct', v_, 0)
say(iid, 'feedback.byKey.onegrid', 0.002, 0)
say(iid, 'question', 10, 1)
for v_ in (1.5, 10, 0.002, 1.48, 1.4765625, 1.484375):
    say(iid, 'feedback.correct', v_, 1)
say(iid, 'feedback.generic', 10, 1)
say(iid, 'feedback.byKey.exact', 1.48, 1)
say(iid, 'question', 1.5, 2)
say(iid, 'question', '10^{-3}', 2)
say(iid, 'feedback.correct', 0.00390625, 2)
say(iid, 'feedback.correct', 1.5, 2)
say(iid, 'feedback.generic', 1.5, 2)
say(iid, 'feedback.byKey.gap', 0.0078125, 2)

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
V, T, d, Lb = 80, 128, 112, 3
arrays = {'qkv_w': d * 3 * d, 'qkv_b': 3 * d, 'proj_w': d * d, 'proj_b': d, 'fc_w': d * 4 * d, 'fc_b': 4 * d,
          'out_w': 4 * d * d, 'out_b': d, 'ln1': 2 * d, 'ln2': 2 * d}
blk = sum(arrays.values())
ex._rec(blk == 12 * d * d + 13 * d == 151984, 'f-tiny-budget: one block holds 151,984 numbers, array by array', str(blk))
N = Lb * blk + V * d + T * d + 2 * d
key(iid, N, 0)
wrong(iid, 'untied', N + V * d, 0)
wrong(iid, 'rule', 12 * Lb * d * d, 0)
wrong(iid, 'noemb', Lb * blk + 2 * d, 0)
D = 2000 * 32 * 128
Cf = F(6 * N * D, 10 ** 13)
key(iid, Cf, 1, 3)
wrong(iid, 'fwd', F(2 * N * D, 10 ** 13), 1, 3)
wrong(iid, 'nowin', F(6 * N * 2000 * 32, 10 ** 13), 1, 4)
Lpred = 1.2 + 9.6 * math.exp(-0.2 * math.log(N))
key(iid, Lpred, 2, 3)
wrong(iid, 'noE', Lpred - 1.2, 2, 3)
shown(iid, lambda r: 1.2 + 9.6 / r, (round(N ** 0.2, 3),), part=2, exact=(N ** 0.2,))
fac = math.exp(-0.2 * LN2)
key(iid, fac, 3, 4)
wrong(iid, 'up', 1 / fac, 3, 4)
wrong(iid, 'half', 0.5, 3)
for v_ in (80, 128, 112, 3, 4):
    say(iid, 'prose', v_)
for v_ in (blk, Lb * blk, (V + T) * d, 80, 128, 112, 224, N, 12, 13):
    say(iid, 'feedback.correct', v_, 0)
for v_ in (4, 8, 5):
    say(iid, 'feedback.generic', v_, 0)
say(iid, 'feedback.byKey.rule', 12, 0)
for v_ in (80, 128, 112):
    say(iid, 'feedback.byKey.noemb', v_, 0)
for v_ in (2000, 32, 128, 6, '10^{13}'):
    say(iid, 'question', v_, 1)
for v_ in (2000, 32, 128, D, round(float(Cf), 3)):
    say(iid, 'feedback.correct', v_, 1)
say(iid, 'feedback.correct', f'{float(Cf) / 1:.3f} \\times 10^{{13}}', 1)
say(iid, 'feedback.generic', 6, 1)
say(iid, 'feedback.byKey.fwd', 2, 1)
say(iid, 'feedback.byKey.nowin', 128, 1)
for v_ in (20, 1.2, 9.6, -0.2):
    say(iid, 'question', v_, 2)
for v_ in (0.2, round(N ** 0.2, 3), 1.2, 9.6, round(Lpred, 3)):
    say(iid, 'feedback.correct', v_, 2)
say(iid, 'feedback.byKey.noE', 1.2, 2)
for v_ in (1.2, 4):
    say(iid, 'question', v_, 3)
for v_ in (-0.2, round(fac, 4), round(100 * (1 - fac))):
    say(iid, 'feedback.correct', v_, 3)
say(iid, 'feedback.generic', 2, 3)
say(iid, 'feedback.generic', 9.6, 3)
say(iid, 'feedback.byKey.half', -1, 3)
say(iid, 'feedback.byKey.half', -0.2, 3)
say(iid, 'explain.text', D)
say(iid, 'explain.text', round(D / N))
say(iid, 'explain.text', 20)
say(iid, 'explain.text', round(100 * (1 - fac)))

iid = 'f-ablation-table'
base, full = F(246, 100), F(162, 100)
share_n = (F(204, 100) - full) / (base - full)
ex._rec(share_n == F(1, 2), 'f-ablation-table: layer norm gives back exactly half the gain', '')
key(iid, share_n, 0, 4)
wrong(iid, 'overfull', (F(204, 100) - full) / full, 0, 4)
wrong(iid, 'overbase', (F(204, 100) - full) / base, 0, 4)
se2 = F(2, 100) ** 2 / 4 + F(3, 100) ** 2 / 4
se = math.sqrt(float(se2))
eff = F(166, 100) - full
key(iid, float(eff) / se, 1, 2)
wrong(iid, 'sumsd', eff / (F(2, 100) + F(3, 100)), 1, 2)
wrong(iid, 'nosqrt', float(eff) / math.sqrt(float(F(2, 100) ** 2 + F(3, 100) ** 2)), 1, 2)
shown(iid, lambda e, s: e / s, (0.04, round(se, 4)), part=1, exact=(0.04, se))
ex._rec(correct_ids(iid, 2) == ['norm'], 'f-ablation-table: the key reads layer norm as the big part', '')
for v_ in (4, 2.46, 1.62, 0.02, 1.66, 0.03, 1.63, 2.04, 0.04):
    say(iid, 'prose', v_)
for v_ in (2.46, 1.62, 0.84, 2.04, 0.42, round(float(share_n), 4)):
    say(iid, 'feedback.correct', v_, 0)
say(iid, 'feedback.byKey.overfull', 0.84, 0)
say(iid, 'feedback.byKey.overbase', 0.84, 0)
for v_ in (1.66, 1.62, 4):
    say(iid, 'question', v_, 1)
for v_ in (round(se, 4), 0.04, round(float(eff) / se, 2)):
    say(iid, 'feedback.correct', v_, 1)
say(iid, 'feedback.byKey.sumsd', 4, 1)
say(iid, 'feedback.byKey.nosqrt', 4, 1)
ex._rec(abs(float(eff) / se - 2.2) < 0.05, 'f-ablation-table: "about 2.2 standard errors"', '')
say(iid, 'feedback.correct', 2.2, 2)
say(iid, 'feedback.correct', 0.84, 2)
say(iid, 'feedback.correct', 0.04, 2)
say(iid, 'feedback.correct', 4, 2)
ex._rec(F(163, 100) - full == F(1, 100), 'f-ablation-table: warm-up moves the loss by 0.01', '')
say(iid, 'widget.options', 0.01, 2)
say(iid, 'widget.options', 2.46, 2)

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

iid = 'f-memory-horizon'
nv = next(n for n in range(1, 1000) if F(95, 100) ** n < F(1, 100))
ne = next(n for n in range(1, 1000) if F(105, 100) ** n > 100)
key(iid, nv, 0)
wrong(iid, 'floor', nv - 1, 0)
wrong(iid, 'linear', next(n for n in range(1, 100) if 1 - F(5, 100) * n < F(1, 100)), 0)
key(iid, ne, 1)
wrong(iid, 'floor', ne - 1, 1)
ex._rec(correct_ids(iid, 2) == ['explode'], 'f-memory-horizon: clipping fixes only the growth', '')
for v_ in (0.95, 0.01):
    say(iid, 'question', v_, 0)
for v_ in (0.01, 0.95, round(math.log(0.01) / math.log(0.95), 2), nv):
    say(iid, 'feedback.correct', v_, 0)
say(iid, 'feedback.generic', 0.95, 0)
say(iid, 'feedback.generic', 0.01, 0)
say(iid, 'feedback.byKey.floor', nv - 1, 0)
say(iid, 'feedback.byKey.floor', round(0.95 ** (nv - 1), 4), 0)
say(iid, 'feedback.byKey.floor', 0.01, 0)
say(iid, 'feedback.byKey.linear', 5, 0)
say(iid, 'feedback.byKey.linear', 0.95, 0)
for v_ in (1.05, 100):
    say(iid, 'question', v_, 1)
for v_ in (100, 1.05, round(math.log(100) / math.log(1.05), 2), ne):
    say(iid, 'feedback.correct', v_, 1)
say(iid, 'feedback.generic', 1.05, 1)
say(iid, 'feedback.generic', 100, 1)
say(iid, 'feedback.byKey.floor', ne - 1, 1)
say(iid, 'feedback.byKey.floor', round(1.05 ** (ne - 1), 2), 1)
say(iid, 'feedback.byKey.floor', 100, 1)
for v_ in (1.05, 0, 0.95):
    say(iid, 'widget.options', v_, 2)
say(iid, 'explain.text', nv)
say(iid, 'explain.text', ne)
say(iid, 'explain.text', 1)

# ======================================================================= Paper C
iid = 'f-replay-order'


def replay_b(order, alpha=F(1, 2), gamma=F(9, 10), passes=1):
    """The episode as a list of transitions; each update reads the table as it stands."""
    trans = {'S1': (0, 'S2'), 'S2': (0, 'S3'), 'S3': (10, None)}
    Q = dict.fromkeys(trans, F(0))
    for _ in range(passes):
        for s in order:
            r, s2 = trans[s]
            Q[s] = Q[s] + alpha * (r + (gamma * Q[s2] if s2 else 0) - Q[s])
    return Q


qb = replay_b(['S3', 'S2', 'S1'])
ex._rec(qb == {'S1': F(81, 80), 'S2': F(9, 4), 'S3': F(5)}, 'f-replay-order: one backward pass gives 5, 2.25, 1.0125', str(qb))
key(iid, qb['S1'], 0, 4)
wrong(iid, 'forward', replay_b(['S1', 'S2', 'S3'])['S1'], 0)
wrong(iid, 'alpha1', replay_b(['S3', 'S2', 'S1'], alpha=F(1))['S1'], 0, 4)
wrong(iid, 'nogamma', replay_b(['S3', 'S2', 'S1'], gamma=F(1))['S1'], 0, 4)
nf = next(k for k in range(1, 10) if replay_b(['S1', 'S2', 'S3'], passes=k)['S1'] > 0)
key(iid, nf, 1)
wrong(iid, 'one', 1, 1)
for v_ in (10, 0, 0.5, 0.9):
    say(iid, 'prose', v_)
for v_ in (0.5, 10, 5, 0.9, 2.25, float(qb['S1'])):
    say(iid, 'feedback.correct', v_, 0)
say(iid, 'feedback.byKey.alpha1', 0.5, 0)
say(iid, 'feedback.byKey.nogamma', 0.9, 0)
say(iid, 'question', 0, 1)
for v_ in (1, 2, nf):
    say(iid, 'feedback.correct', v_, 1)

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
say(iid, 'explain.text', 0.8)
ex._rec(1 - float(mrr) < 0.25 and F(3, 8) == F(len([r for r in ranks if r > 1]), len(ranks)), 'f-tool-router: 3 of 8 requests, about one in three, pick a wrong tool first', '')
say(iid, 'explain.text', 'one request in three')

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

iid = 'f-dirt-loop'
gam = F(9, 10)
Gs = sum(gam ** (2 * k) for k in range(4000))         # term by term
Hs = 1 + gam
Gfix = sum((-1) ** k * gam ** k for k in range(4000))
key(iid, float(Gs), 0, 4)
wrong(iid, 'shift', float(sum(gam ** (2 * k + 1) for k in range(4000))), 0, 4)
wrong(iid, 'every', float(sum(gam ** k for k in range(4000))), 0, 4)
ex._rec(correct_ids(iid, 1) == ['state'], 'f-dirt-loop: the key rewards the change in clean squares', '')
g7 = F(7, 10)
ex._rec(abs(float(sum(g7 ** (2 * k) for k in range(4000))) - 1.9608) < 5e-5 and 1 + g7 == F(17, 10), 'f-dirt-loop: at gamma 0.7, G 1.9608 still beats H 1.7', '')
key(iid, float(Gfix), 2, 4)
wrong(iid, 'cancel', 0, 2)
wrong(iid, 'old', float(Gs), 2, 4)
for v_ in (1, 0.9, 2, 3, 5):
    say(iid, 'prose', v_)
for v_ in (1, 0.9, 0.81, round(float(Gs), 4), float(Hs)):
    say(iid, 'feedback.correct', v_, 0)
say(iid, 'feedback.generic', 2, 0)
say(iid, 'feedback.byKey.shift', 0, 0)
say(iid, 'feedback.byKey.shift', 1, 0)
say(iid, 'feedback.byKey.every', 2, 0)
for v_ in (1, 2, 0.7, 0.49, 1.9608, 1.7, 100, 50):
    say(iid, 'widget.options', v_, 1)
ex._rec(100 // 2 == 50, 'f-dirt-loop: within 100 steps the loop earns about 50 rewards', '')
for v_ in (1, 0.9, 0.81, round(float(Gfix), 4), 1.9):
    say(iid, 'feedback.correct', v_, 2)
say(iid, 'feedback.generic', 1, 2)
say(iid, 'feedback.byKey.cancel', 1, 2)

iid = 'f-five-tries'
p1 = F(1, 5)
fail5 = (1 - p1) ** 5
pass5 = 1 - fail5
ex._rec(pass5 == F(2101, 3125), 'f-five-tries: 1 - 0.8^5 = 2101/3125', '')
key(iid, pass5, 0, 4)
wrong(iid, 'times', 5 * p1, 0)
wrong(iid, 'all5', p1 ** 5, 0, 4)
mix = F(1, 2) * (1 - F(3, 5) ** 5) + F(1, 2) * 0
ex._rec(F(1, 2) * F(2, 5) + F(1, 2) * 0 == p1, 'f-five-tries: the mixed task set still gives 20% in one try', '')
key(iid, mix, 1, 4)
wrong(iid, 'nohalf', 1 - F(3, 5) ** 5, 1, 4)
wrong(iid, 'same', pass5, 1, 4)
ex._rec(correct_ids(iid, 2) == ['measure'] and mix > F(1, 4) and pass5 > F(1, 4), 'f-five-tries: both 5-try figures pass the 25% line', '')
for v_ in (25, 20, 5):
    say(iid, 'prose', v_)
for v_ in (0.2, 5):
    say(iid, 'question', v_, 0)
for v_ in (5, 0.8, round(float(fail5), 4), 1, round(float(pass5), 4)):
    say(iid, 'feedback.correct', v_, 0)
say(iid, 'feedback.generic', 5, 0)
say(iid, 'feedback.generic', 1, 0)
say(iid, 'feedback.byKey.times', 5, 0)
say(iid, 'feedback.byKey.times', 0.2, 0)
say(iid, 'feedback.byKey.all5', 5, 0)
for v_ in (0.4, 0, 20, 5):
    say(iid, 'question', v_, 1)
for v_ in (5, 0.6, round(float(1 - F(3, 5) ** 5), 4), 0.5, round(float(mix), 4)):
    say(iid, 'feedback.correct', v_, 1)
say(iid, 'feedback.byKey.nohalf', 0.5, 1)
say(iid, 'question', 25, 2)
for v_ in (5, round(float(mix), 4), round(float(pass5), 4), 25):
    say(iid, 'feedback.correct', v_, 2)
say(iid, 'widget.options', 20, 2)
say(iid, 'widget.options', 5, 2)

iid = 'f-gap-noise'
ws, wk, ce, n6 = F(71, 100), F(62, 100), F(86, 100), 400
pgr = (ws - wk) / (ce - wk)
ex._rec(pgr == F(3, 8), 'f-gap-noise: the stated share recovered is 0.375', '')
se_s = math.sqrt(float(ws * (1 - ws) / n6))
key(iid, se_s, 0, 4)
wrong(iid, 'nop', math.sqrt(float(ws / n6)), 0, 4)
wrong(iid, 'sd', math.sqrt(float(ws * (1 - ws))), 0, 4)
# the share is (score - 0.62)/0.24: its standard error by the delta method, checked by a simulated test set
se_pgr = se_s / float(ce - wk)
rng = np.random.default_rng(7)
sims = (rng.binomial(n6, float(ws), 200000) / n6 - float(wk)) / float(ce - wk)
ex._rec(abs(sims.std() - se_pgr) / se_pgr < 0.01, 'f-gap-noise: a simulation of the 400-example test set agrees with SE/0.24', f'{sims.std()} {se_pgr}')
key(iid, se_pgr, 1, 4)
wrong(iid, 'same', se_s, 1, 4)
wrong(iid, 'times', se_s * float(ce - wk), 1, 4)
shown(iid, lambda s: s / 0.24, (round(se_s, 5),), part=1, exact=(se_s,))
lo, hi = float(pgr) - 1.96 * se_pgr, float(pgr) + 1.96 * se_pgr
ex._rec(correct_ids(iid, 2) == ['some'] and 0 < lo and hi < 1 and round(lo, 2) == 0.19 and round(hi, 2) == 0.56,
        'f-gap-noise: the interval runs from 0.19 to 0.56, above 0 and short of claiming half with confidence', f'{lo} {hi}')
for v_ in (0.62, 0.86, 0.71, 400, 0.375):
    say(iid, 'prose', v_)
say(iid, 'feedback.correct', round(se_s, 4), 0)
say(iid, 'feedback.byKey.nop', 0.29, 0)
say(iid, 'feedback.byKey.sd', 400, 0)
say(iid, 'feedback.generic', 1, 0)
for v_ in (0.86, 0.62, 0.24, round(se_s, 5), round(se_pgr, 4)):
    say(iid, 'feedback.correct', v_, 1)
say(iid, 'feedback.generic', 0.24, 1)
say(iid, 'feedback.byKey.same', 0.24, 1)
say(iid, 'feedback.byKey.times', 0.24, 1)
for v_ in (0.19, 0.56, 37.5, 400):
    say(iid, 'widget.options', v_, 2)
ex._rec(round(1.96 * se_pgr, 2) == 0.19, 'f-gap-noise: the error bar is about 0.19 either way', '')
for v_ in (0.375, 1.96, round(se_pgr, 4), round(lo, 2), round(hi, 2)):
    say(iid, 'feedback.correct', v_, 2)
say(iid, 'feedback.generic', 95, 2)

iid = 'f-critique-note'
se_lit = math.sqrt(0.72 * 0.28 / 500)
ex._rec(round(se_lit, 3) == 0.020 and round(100 * se_lit) == 2, 'f-critique-note: one score on 500 questions has SE 0.020, about two points', '')
for v_ in (200, 71.2, 72.0, 500):
    say(iid, 'prompt', v_)
for v_ in (500, round(se_lit, 3), 0.8, 5, 0, 0.28):
    say(iid, 'model', v_)
ex._rec(abs((72.0 - 71.2) - 0.8) < 1e-12, 'f-critique-note: the gain is 0.8 points', '')
for v_ in (0.02, 0.8, 500):
    say(iid, 'rubric', v_)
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
ex._rec(correct_ids(iid, 2) == ['blend'], 'f-blend-signals: the key blends', '')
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
for v_ in (0.6, round(icb, 4), 0.031, 0.03, 500):
    say(iid, 'widget.options', v_, 2)
say(iid, 'feedback.correct', round(icb, 4), 2)
say(iid, 'feedback.correct', 0.031, 2)
say(iid, 'feedback.correct', round(lo_r, 2), 2)
say(iid, 'feedback.generic', 0.6, 2)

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


def ce_route_b(ns):
    """Cross-entropy in bits from Python floats and math.fsum, and the softmax-minus-one-hot gradient, both by plain
    loops over the logits with the largest subtracted."""
    def ce(logits, target):
        z = [float(x) for x in logits]
        m = max(z)
        return (m + math.log(math.fsum(math.exp(x - m) for x in z)) - z[target]) / LN2

    def grad(logits, target):
        z = [float(x) for x in logits]
        m = max(z)
        tot = math.fsum(math.exp(zk - m) for zk in z)
        p = [math.exp(zj - m) / tot for zj in z]
        return np.array([(pj - (1.0 if j == target else 0.0)) / LN2 for j, pj in enumerate(p)])
    ns['ce_bits'] = ce
    ns['ce_bits_grad'] = grad


iid = 'f-ce-bits'
code_checks(iid, ce_route_b)
say(iid, 'widget.how', 1000)
say(iid, 'widget.how', '1e-9')
say(iid, 'widget.how', 'Four')
say(iid, 'widget.how', 'Two')
say(iid, 'feedback.byKey.test-1', 2)
say(iid, 'feedback.byKey.test-5', 1)
say(iid, 'feedback.byKey.test-5', 2)
say(iid, 'explain.text', 2)
say(iid, 'explain.text', 0)
say(iid, 'feedback.correct', 2)


def rep_route_b(ns):
    """A second report: numpy arrays, the paired SE from np.std with ddof=1, the clustered SE by a matrix of
    cluster indicators, the verdict from the sign of the interval's ends."""
    def gr(a, b, clusters):
        d = np.array(a, float) - np.array(b, float)
        n = d.size
        gap = d.mean()
        se_p = d.std(ddof=1) / math.sqrt(n)
        ids = sorted(set(clusters))
        M = np.array([[1.0 if c == g else 0.0 for c in clusters] for g in ids])
        se_c = math.sqrt(float(((M @ (d - gap)) ** 2).sum())) / n
        return float(gap), float(se_p), se_c, float(gap) - 1.96 * se_c, float(gap) + 1.96 * se_c

    def vd(r):
        return 'A' if r[3] > 0 else ('B' if r[4] < 0 else 'unclear')
    ns['gap_report'] = gr
    ns['interval_call'] = vd


iid = 'f-gap-report'
wr = code_checks(iid, rep_route_b)
for v_ in (24, 6, 4, 1, 0, 1.96):
    say(iid, None, v_)
say(iid, 'widget.how', '1e-9')
say(iid, 'widget.how', 'Five')
say(iid, 'widget.how', 'Three')
pre = {}
exec(wr['prelude'], pre)
ex._rec(pre['blocks'](6, 3) == [0, 0, 0, 1, 1, 1] and pre['bits']('1101') == [1, 1, 0, 1], 'f-gap-report: the prelude docstrings show what the helpers return', '')
say(iid, 'feedback.byKey.test-2', 1)


def patch_route_b(ns):
    """A second patcher: the model rebuilt from the prelude's EMB, W and U with numpy, each patched run recomputed
    from the residual stream by hand (h2 recomputed only when h1 is patched)."""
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
        return float((U[g] - U[b]) @ r)

    def ldf(logits, good, bad):
        return logits[good] - logits[bad]

    def sh(p, c, k):
        return (p - k) / (c - k)

    def rec(clean, corrupt, good, bad):
        xc, c0, c1, c2 = stream(clean)
        xk, k0, k1, k2 = stream(corrupt)
        Lc, Lk = ld(xc + c0 + c1 + c2, good, bad), ld(xk + k0 + k1 + k2, good, bad)
        out = {}
        out['h0'] = sh(ld(xk + c0 + k1 + k2, good, bad), Lc, Lk)
        out['h1'] = sh(ld(xk + k0 + c1 + np.tanh(Wd['h2'] @ (xk + c1)), good, bad), Lc, Lk)
        out['h2'] = sh(ld(xk + k0 + k1 + c2, good, bad), Lc, Lk)
        return out
    ns['logit_diff'] = ldf
    ns['share'] = sh
    ns['recovered'] = rec


iid = 'f-patch-heads'
wp = code_checks(iid, patch_route_b)
say(iid, 'widget.how', '1e-9')
say(iid, 'widget.how', 'Three')
say(iid, None, 1)
say(iid, None, 0)
pn = {}
exec(wp['prelude'], pn)
ex._rec(len(pn['HEADS']) == 3 and pn['CORRUPT'][0] == 'Cy' and pn['CLEAN'][1:] == pn['CORRUPT'][1:],
        'f-patch-heads: three heads; CORRUPT is CLEAN with Cy in place of Ann', '')
lc, _ = pn['run'](pn['CLEAN'])
lk, _ = pn['run'](pn['CORRUPT'])
ldc, ldk = lc['Ann'] - lc['Cy'], lk['Ann'] - lk['Cy']
say(iid, 'prose', round(ldc, 4))
say(iid, 'prose', round(ldk, 4))
ex._rec(ldc > ldk, 'f-patch-heads: the Ann-minus-Cy difference falls from CLEAN to CORRUPT', f'{ldc} {ldk}')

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
code_n = sum(1 for it in items if it.get('widget', {}).get('kind') == 'code')
ex._rec(code_n == 3, 'three code items, none of which trains', '')
say_doc = lambda v_: ex.expect('exam', 'description', v_)  # noqa: E731
say_doc('Three')
ex.check_wrongs()
ex.report()
