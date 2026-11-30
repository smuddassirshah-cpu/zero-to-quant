"""Recompute every number stated in app/content/exams/topic-2.9.json by a second route and assert it at its path.

Route A is build.py (floats and closed forms). Route B here is independent: exact Fractions for every count, share and
product the data allow; the shipped modules of the three courses (gpt_ops_l2 for the forward pass and the shapes, gpt_ops_l3
for the held-out losses, gpt_ops_l5 for bf16 by float32 bits, n_params and the roofline, post_ops_l1 for the chat template,
post_ops_l2 for Bradley-Terry, the leashed optimum and DPO, post_ops_l3 for the noisy judge and the panel, post_ops_l4 for
the paired z and the multiple tests); a BPE trainer written here on byte strings; scikit-learn's TfidfVectorizer for the IDF
items; numpy.linalg.lstsq for the power law; array-by-array counts for the parameter totals; a step-by-step harness for the
loop question. Both code items run in CPython as the page runs them (one namespace, ZQ_LIB, prelude, then the code, then each
case's setup and call in order, judged by the engine's own __zq_judge read from code.js): the solution passes every hidden
test and example, the starter fails every test, each mutant first fails its named test, and each byKey test line is some
mutant's first failure. The exit item's expects are recomputed by the shipped gpt_ops_l2.forward_logits and gpt_ops_l3.
Coverage runs strict: every number on screen is compared or marked literal with a reason.
Run through the CI runner: node tools/run-number-scripts.mjs --python <venv> --only exam-2.9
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


def sci(m, e):
    """The text of m times 10 to the e as the item writes it: 3.742 \\times 10^{-4}."""
    return f'{m} \\times 10^{{{e}}}' if not (isinstance(e, int) and 0 <= e < 10) else f'{m} \\times 10^{e}'


HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.join(HERE, '..', '..', '..', 'app')
sys.path.insert(0, os.path.join(APP, 'tools'))
from numbers_lib import Level, _walk, ZQ_LIB  # noqa: E402

EXAM = os.path.join(APP, 'content', 'exams', 'topic-2.9.json')
DATA = os.path.join(APP, 'content', 'data', 'ai')
sys.path.insert(0, DATA)
_here0 = os.getcwd()
os.chdir(DATA)
import gpt_ops_l2 as G  # noqa: E402  the shipped modules, read only
import gpt_ops_l3 as G3  # noqa: E402
import gpt_ops_l5 as G5  # noqa: E402
import post_ops_l1 as P1  # noqa: E402
import post_ops_l2 as P2  # noqa: E402
import post_ops_l3 as P3  # noqa: E402
import post_ops_l4 as P4  # noqa: E402
os.chdir(_here0)
LN2 = math.log(2)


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


def say(iid, path, value, part=None, nd=None):
    """A number stated in the item's text at `path` (None: anywhere in the item or part)."""
    v = float(value) if isinstance(value, F) else value
    if nd is not None:
        v = round(v, nd)
    base = P(iid, part)
    ex.expect('exam', base if path is None else f'{base}.{path}', v)


def shown(iid, fn, inputs, part=None, exact=None, label=None):
    ex.shown_route('exam', W(iid, part), fn, inputs, label=label, exact_inputs=exact)


def correct_id(iid, part=None):
    return [o['id'] for o in node(W(iid, part))['options'] if o.get('correct')]


def sig(z):
    return 1 / (1 + math.exp(-z))


# ------------------------------------------------------------------ difficulty 2
iid = 'e-utf8-label'
lab = 'Łódź €4'


def utf8_len(cp):
    return 1 if cp < 128 else 2 if cp < 2048 else 3 if cp < 65536 else 4


cps = [ord(c) for c in lab]
nb = sum(utf8_len(c) for c in cps)
ex._rec(nb == len(lab.encode('utf-8')) == 12, 'e-utf8-label: the byte table and .encode agree on 12', '')
key(iid, nb)
wrong(iid, 'chars', len(cps))
wrong(iid, 'euro2', sum(min(utf8_len(c), 2) for c in cps))
wrong(iid, 'three', sum(3 if c >= 128 else 1 for c in cps))
for c in cps:
    say(iid, 'prose', c)
say(iid, 'prose', 8364)
small = [c for c in cps if 128 <= c < 2048]
ex._rec(len(small) == 3 and sum(utf8_len(c) for c in small) == 6 and utf8_len(8364) == 3
        and sum(utf8_len(c) for c in cps if c < 128) == 3, 'e-utf8-label: 3 two-byte letters (6), the euro (3), 3 one-byte', '')
for v in (2048, 8364, 6, 3, 12):
    say(iid, 'feedback.correct', v)
for v in (128, 2048, 65536):
    say(iid, 'feedback.generic', v)
    say(iid, 'explain.text', v)
say(iid, 'feedback.byKey.chars', len(cps))
say(iid, 'feedback.byKey.euro2', 8364)
say(iid, 'feedback.byKey.euro2', 2048)
say(iid, 'feedback.byKey.three', 2048)
say(iid, 'explain.text', 7)
say(iid, 'explain.text', 12)

iid = 'e-kv-batch'
kvb = G5.kv_cache_bytes(28, 3072, 8192, 2, 4)
gib = F(kvb, 2 ** 30)
ex._rec(gib == F(21, 2), 'e-kv-batch: the cache is exactly 10.5 GiB (gpt_ops_l5.kv_cache_bytes)', str(gib))
key(iid, gib, nd=4)
wrong(iid, 'nokv', gib / 2)
wrong(iid, 'nobatch', F(G5.kv_cache_bytes(28, 3072, 8192, 2, 1), 2 ** 30))
wrong(iid, 'gb', F(kvb, 10 ** 9))
wrong(iid, 'fp32', F(G5.kv_cache_bytes(28, 3072, 8192, 4, 4), 2 ** 30))
for v in (28, 3072, 4, 8192, 2):
    say(iid, 'prose', v)
say(iid, 'question', '2^{30}')
for v in (28, 3072, 8192, kvb, 10.5):
    say(iid, 'feedback.correct', v)
say(iid, 'feedback.byKey.gb', 2 ** 30)
say(iid, 'feedback.byKey.gb', '10^9')
say(iid, 'feedback.byKey.nobatch', 4)
say(iid, 'feedback.byKey.fp32', 4)
say(iid, 'explain.text', 8192)
say(iid, 'explain.text', 10.5)

iid = 'e-clean-share'
n, cut, buf = 2268, 1701, 63
clean = sum(1 for day in range(1, n + 1) if day > cut + buf)     # count the days one by one
key(iid, F(clean, n), nd=4)
wrong(iid, 'nobuf', F(n - cut, n))
wrong(iid, 'before', F(cut, n))
for v in (2268, 1701, 63):
    say(iid, 'prose', v)
for v in (2268, 1701, 63, clean, round(clean / n, 4)):
    say(iid, 'feedback.correct', v)
say(iid, 'feedback.byKey.nobuf', 63)
say(iid, 'feedback.byKey.before', 0.75)
ex._rec(F(cut, n) == F(3, 4) and F(clean, 252) == 2 and F(n, 252) == 9, 'e-clean-share: 0.75 before; 2 clean years of 9', '')
say(iid, 'explain.text', round(clean / n, 4))
say(iid, 'explain.text', 252)
say(iid, 'explain.text', 2)
say(iid, 'explain.text', 9)

iid = 'e-half-life'
w4 = math.exp(-1.25 * LN2)
key(iid, w4, nd=4)
wrong(iid, 'exp', math.exp(-2.5 / 2))
wrong(iid, 'inv', math.exp(-(2 / 2.5) * LN2))
say(iid, 'prose', 0.5)
say(iid, 'prose', 2)
say(iid, 'question', 2.5)
for v in (2.5, 1.25, round(w4, 4), 0.5):
    say(iid, 'feedback.correct', v)
say(iid, 'feedback.generic', 0.5)
say(iid, 'feedback.byKey.exp', 0.5)
say(iid, 'feedback.byKey.inv', 1.25)
say(iid, 'explain.text', round(w4, 4))

iid = 'e-new-ids'
Wsmall = {'wte': np.zeros((65, 40)), 'head_w': np.zeros((40, 65)), 'head_b': np.zeros(65)}
Wbig = {'wte': np.zeros((68, 40)), 'head_w': np.zeros((40, 68)), 'head_b': np.zeros(68)}
gain = sum(a.size for a in Wbig.values()) - sum(a.size for a in Wsmall.values())
key(iid, gain)
wrong(iid, 'tied', Wbig['wte'].size - Wsmall['wte'].size)
wrong(iid, 'nobias', gain - 3)
wrong(iid, 'one', gain // 3)
for v in (40, 3):
    say(iid, 'prose', v)
for v in (40, 1, 81, 243, 3):
    say(iid, 'feedback.correct', v)
say(iid, 'feedback.byKey.tied', 120)
say(iid, 'feedback.byKey.one', 81)
say(iid, 'explain.text', 243)

iid = 'e-bt-chance'
p6 = P2.bt_prob(0.4, -0.9)
key(iid, p6, nd=4)
wrong(iid, 'flip', P2.bt_prob(-0.9, 0.4))
wrong(iid, 'odds', p6 / (1 - p6))
wrong(iid, 'gap', F(4, 10) - F(-9, 10))
say(iid, 'prose', 0.4)
say(iid, 'prose', -0.9)
for v in (0.4, -0.9, 1.3, round(p6, 4)):
    say(iid, 'feedback.correct', v)
say(iid, 'feedback.byKey.odds', round(math.exp(1.3), 4))
say(iid, 'feedback.byKey.odds', 1.3)
say(iid, 'feedback.byKey.gap', 1.3)
say(iid, 'explain.text', round(p6, 4))

# ------------------------------------------------------------------ difficulty 3
iid = 'e-bpe-ticket'


def bpe_tokens(text, n_merges):
    """Byte-pair encoding on byte strings: count every start position, ties to the earliest pair."""
    seq = [bytes([b]) for b in text.encode('utf-8')]
    merged = []
    for _ in range(n_merges):
        first, cnt = {}, {}
        for i in range(len(seq) - 1):
            pr = (seq[i], seq[i + 1])
            cnt[pr] = cnt.get(pr, 0) + 1
            first.setdefault(pr, i)
        top = max(cnt.values())
        if top < 2:
            break
        pr = min((p for p in cnt if cnt[p] == top), key=lambda p: first[p])
        merged.append(pr)
        out, i = [], 0
        while i < len(seq):
            if i + 1 < len(seq) and (seq[i], seq[i + 1]) == pr:
                out.append(seq[i] + seq[i + 1])
                i += 2
            else:
                out.append(seq[i])
                i += 1
        seq = out
    return merged, seq


text7 = 'tick ticket tickets'
m5, seq5 = bpe_tokens(text7, 5)
ex._rec(len(text7.encode()) == 19, 'e-bpe-ticket: the text is 19 bytes', '')
ex._rec(correct_id(iid, 0) == ['ti'] and m5[0] == (b't', b'i'), 'e-bpe-ticket: the first merge is t then i', str(m5[0]))
cnt0 = {}
for a, b in zip(text7, text7[1:]):
    cnt0[a + b] = cnt0.get(a + b, 0) + 1
ex._rec(cnt0['ti'] == cnt0['ic'] == cnt0['ck'] == 3 and cnt0['ke'] == 2, 'e-bpe-ticket: ti, ic, ck occur 3 times, ke twice', '')
key(iid, len(seq5), part=1)
wrong(iid, 'four', len(bpe_tokens(text7, 4)[1]), part=1)
wrong(iid, 'six', len(bpe_tokens(text7, 6)[1]), part=1)
ex._rec([a + b for a, b in m5] == [b'ti', b'tic', b'tick', b' tick', b' ticke'] and
        seq5 == [b'tick', b' ticke', b't', b' ticke', b't', b's'], 'e-bpe-ticket: the five merges and the six tokens as stated', str(seq5))
say(iid, 'prose', 19)
say(iid, None, 3, part=0)
say(iid, 'feedback.correct', 3, part=0)
say(iid, 'feedback.correct', 6, part=1)
say(iid, 'feedback.byKey.four', 8, part=1)
say(iid, 'feedback.byKey.six', 4, part=1)

iid = 'e-bpb-back'
L8 = 1.15 * 4.0 / math.log2(math.e)
key(iid, L8, nd=4)
wrong(iid, 'noln', F(115, 100) * 4)
wrong(iid, 'log2', 1.15 * 4.0 * math.log2(math.e))
wrong(iid, 'perbyte', 1.15 / math.log2(math.e))
wrong(iid, 'divb', 1.15 / math.log2(math.e) / 4)
say(iid, 'prose', 1.15)
say(iid, 'prose', 4.0)
for v in (1.15, 4.0, round(L8, 4)):
    say(iid, 'feedback.correct', v)
say(iid, 'feedback.byKey.noln', 4.6)
say(iid, 'feedback.byKey.perbyte', round(1.15 * LN2, 4))
say(iid, 'feedback.byKey.perbyte', 4.0)
say(iid, 'explain.text', 4.0)
say(iid, 'explain.text', round(L8, 4))

iid = 'e-desk-count'
cfg9 = {"V": 72, "T": 64, "d": 24, "n_layer": 3, "mlp": 96}
sh9 = dict(G.shapes(cfg9))
N9 = sum(int(np.prod(s)) for s in sh9.values())
blk9 = sum(int(np.prod(s)) for k, s in sh9.items() if k.startswith('h0.'))
ex._rec(N9 == G5.n_params(72, 64, 24, 3, 96), 'e-desk-count: gpt_ops_l2.shapes and gpt_ops_l5.n_params agree', str(N9))
key(iid, N9)
wrong(iid, 'oneblock', N9 - 2 * blk9)
wrong(iid, 'tied', G5.n_params(72, 64, 24, 3, 96, tied=True))
wrong(iid, 'rule', 12 * 3 * 24 ** 2)
for v in (72, 64, 24, 3, 96):
    say(iid, 'prose', v)
emb9 = int(np.prod(sh9['wte'])) + int(np.prod(sh9['wpe']))
head9 = int(np.prod(sh9['head_w'])) + int(np.prod(sh9['head_b']))
ex._rec(blk9 == 2304 + 4608 + 216 + 96 == 7224 and emb9 == 3264 and head9 == 1800 and N9 == 26784,
        'e-desk-count: block 7,224 from its four terms, embeddings 3,264, head 1,800, total 26,784', '')
for v in (2304, 4608, 216, 96, blk9, emb9, 48, head9, N9):
    say(iid, 'feedback.correct', v)
say(iid, 'feedback.byKey.oneblock', 3)
say(iid, 'feedback.byKey.oneblock', blk9)
say(iid, 'feedback.byKey.tied', 24)
say(iid, 'feedback.byKey.tied', 72)
say(iid, 'explain.text', 24)
say(iid, 'explain.text', emb9 + head9)
say(iid, 'explain.text', N9)

iid = 'e-topk-temp'
z = np.array([2.0, 1.2, 0.4, -1.0])
zt = z / 0.5
kth = np.sort(zt)[-2]
zk = np.where(zt >= kth, zt, -np.inf)
pk = np.exp(zk - zk.max())
pk = pk / pk.sum()
key(iid, pk[0], nd=4)
pa = np.exp(zt - zt.max())
wrong(iid, 'nok', (pa / pa.sum())[0])
z2 = np.where(z >= np.sort(z)[-2], z, -np.inf)
wrong(iid, 'notau', (np.exp(z2 - z2.max()) / np.exp(z2 - z2.max()).sum())[0])
z3 = np.where(z * 0.5 >= np.sort(z * 0.5)[-2], z * 0.5, -np.inf)
wrong(iid, 'times', (np.exp(z3 - z3.max()) / np.exp(z3 - z3.max()).sum())[0])
for v in (2.0, 1.2, 0.4, -1.0, 0.5, 2):
    say(iid, 'prose', v)
for v in (0.5, 4.0, 2.4, -1.6, round(pk[0], 4)):
    say(iid, 'feedback.correct', v)
say(iid, 'feedback.generic', 2)
say(iid, 'feedback.byKey.nok', 2)
say(iid, 'feedback.byKey.notau', 0.5)
say(iid, 'explain.text', round(pk[0], 4))

iid = 'e-grad-rel'
ga = [F(25, 100), F(-5, 10), F(1)]
gn = [F(2501, 10000), F(-4998, 10000), F(10003, 10000)]
d2 = sum((a - b) ** 2 for a, b in zip(ga, gn))
ex._rec(d2 == F(14, 10 ** 8), 'e-grad-rel: the squared difference is exactly 14e-8', str(d2))
na, nn = math.sqrt(sum(a * a for a in ga)), math.sqrt(sum(b * b for b in gn))
rel = math.sqrt(d2) / (na + nn)
key(iid, rel * 1e4, nd=3)
wrong(iid, 'noden', math.sqrt(d2) * 1e4)
wrong(iid, 'one', math.sqrt(d2) / na * 1e4)
for v in (0.25, -0.5, 1.0, 0.2501, -0.4998, 1.0003):
    say(iid, 'prose', v)
say(iid, 'question', '10^{-4}')
for v in (-0.0001, -0.0002, -0.0003, '\\sqrt{%d} \\times 10^{-4}' % round(d2 * 10 ** 8), sci(round(math.sqrt(d2) * 1e4, 3), -4),
          round(na + nn, 4), sci(round(rel * 1e4, 3), -4)):
    say(iid, 'feedback.correct', v)
say(iid, 'feedback.correct', '10^{-4}')
say(iid, 'explain.text', '10^{-6}')
say(iid, 'explain.text', round(rel * 1e4, 3))
ex._rec(rel > 1e-6, 'e-grad-rel: the error is above the 1e-6 bar', '')

iid = 'e-run-days'
C12 = 6 * F(13 * 10 ** 9) * F(260 * 10 ** 9)
rate12 = 256 * F(312 * 10 ** 12) * F(4, 10)
secs = C12 / rate12
key(iid, secs / 86400, nd=1)
wrong(iid, 'twond', secs / 3 / 86400)
wrong(iid, 'noutil', secs * F(4, 10) / 86400)
wrong(iid, 'hours', secs / 3600)
for v in (13, 260, 256, 312, 40):
    say(iid, 'prose', v)
say(iid, 'question', 6)
for v in (6, sci(1.3, 10), sci(2.6, 11), sci(float(C12) / 1e22, 22), 256, sci(312, 12), 0.4, sci(round(float(rate12) / 1e16, 3), 16), round(float(secs)),
          round(float(secs / 86400), 1)):
    say(iid, 'feedback.correct', v)
say(iid, 'feedback.byKey.noutil', 0.4)
say(iid, 'feedback.byKey.noutil', 40)
say(iid, 'feedback.byKey.hours', 24)
say(iid, 'explain.text', round(float(secs / 86400), 1))
say(iid, 'explain.text', 6)

iid = 'e-intensity-time'
F14, B14 = G5.matmul_flops(32, 8192, 8192), G5.matmul_bytes(32, 8192, 8192, 2)
I14 = F(F14, B14)
key(iid, I14, part=0, nd=1)
wrong(iid, 'noout', F(F14, 2 * (32 * 8192 + 8192 * 8192)), part=0)
wrong(iid, 'mul', I14 / 2, part=0)
tc_, tm_ = F(F14) / F(990 * 10 ** 12), F(B14) / F(335 * 10 ** 10)
key(iid, max(tc_, tm_) * 10 ** 6, part=1, nd=1)
wrong(iid, 'compute', tc_ * 10 ** 6, part=1)
wrong(iid, 'sum', (tc_ + tm_) * 10 ** 6, part=1)
ex._rec(G5.bound(float(I14), 990e12, 3.35e12) == 'memory', 'e-intensity-time: gpt_ops_l5.bound calls it memory-bound', '')
for v in (32, 8192, 2):
    say(iid, 'prose', v)
for v in (2, 32, 8192, F14, B14, round(float(I14), 1)):
    say(iid, 'feedback.correct', v, part=0)
say(iid, 'feedback.byKey.noout', 32, part=0)
say(iid, 'feedback.byKey.noout', 8192, part=0)
for v in (990, 3.35):
    say(iid, 'question', v, part=1)
for v in (B14, sci(3.35, 12), round(float(tm_) * 1e6, 1), round(float(tc_) * 1e6, 1)):
    say(iid, 'feedback.correct', v, part=1)
say(iid, 'explain.text', round(float(I14), 1))
say(iid, 'explain.text', 990)
say(iid, 'explain.text', 3.35)
say(iid, 'explain.text', round(990 / 3.35))

iid = 'e-chat-mask'
ids16 = P1.apply_template([{"role": "user", "content": "Stand, ho."}, {"role": "assistant", "content": "Who goes?"}])
mask16 = P1.loss_mask(ids16)
key(iid, len(ids16), part=0)
wrong(iid, 'chars', len('Stand, ho.') + len('Who goes?'), part=0)
wrong(iid, 'oneend', len(ids16) - 1, part=0)
nt16, nm16 = len(ids16) - 1, sum(mask16)
ex._rec(nt16 == 22 and nm16 == 10, 'e-chat-mask: post_ops_l1 gives 22 targets, 10 of them masked in', f'{nt16} {nm16}')
key(iid, F(64, 10) / nm16, part=1, nd=2)
wrong(iid, 'all', (F(64, 10) + F(198, 10)) / nt16, part=1)
wrong(iid, 'noend', F(64, 10) / (nm16 - 1), part=1)
wrong(iid, 'len', F(64, 10) / nt16, part=1)
for v in (1, 10, 1, 1, 9, 1, 23):
    say(iid, 'feedback.correct', v, part=0)
say(iid, 'feedback.byKey.chars', 19, part=0)
for v in (6.4, 19.8):
    say(iid, 'question', v, part=1)
for v in (9, 6.4, 10, 0.64):
    say(iid, 'feedback.correct', v, part=1)
say(iid, 'feedback.byKey.len', 22, part=1)
say(iid, 'feedback.byKey.len', 10, part=1)
say(iid, 'feedback.byKey.noend', 10, part=1)
say(iid, 'explain.text', 19.8)

iid = 'e-dpo-pair'
l18 = float(P2.dpo_loss(-31.0, -32.2, -27.5, -27.1, 0.25))
key(iid, l18, nd=4)
wrong(iid, 'noref', float(P2.dpo_loss(-31.0, 0.0, -27.5, 0.0, 0.25)))
wrong(iid, 'nobeta', float(P2.dpo_loss(-31.0, -32.2, -27.5, -27.1, 1.0)))
wrong(iid, 'sign', float(P2.dpo_loss(-27.5, -27.1, -31.0, -32.2, 0.25)))
for v in (0.25, -31.0, -32.2, -27.5, -27.1):
    say(iid, 'prose', v)
hw, hl = F(-310, 10) - F(-322, 10), F(-275, 10) - F(-271, 10)
ex._rec(hw == F(12, 10) and hl == F(-4, 10) and F(1, 4) * (hw - hl) == F(4, 10), 'e-dpo-pair: log-ratios 1.2 and -0.4, margin 0.4', '')
for v in (1.2, -0.4, 0.25, 1.6, 0.4, round(l18, 4)):
    say(iid, 'feedback.correct', v)
say(iid, 'feedback.byKey.nobeta', 0.25)
say(iid, 'feedback.byKey.sign', 0.4)
say(iid, 'feedback.byKey.sign', -0.4)
say(iid, 'explain.text', round(l18, 4))

iid = 'e-four-judges'
p = F(4, 5)
right = F(0)
tie = F(0)
for votes in product([1, 0], repeat=4):           # every outcome of 4 independent judges
    pr = 1
    for v in votes:
        pr *= p if v else 1 - p
    s = sum(votes)
    if s > 2:
        right += pr
    elif s == 2:
        tie += pr
four = right + tie / 2
ex._rec(abs(float(four) - P3.majority_accuracy(0.8, 4)) < 1e-12, 'e-four-judges: enumeration and post_ops_l3.majority_accuracy agree', '')
key(iid, four, nd=3)
wrong(iid, 'tielose', right)
wrong(iid, 'tiewin', right + tie)
wrong(iid, 'one', p)
three = F(0)
for votes in product([1, 0], repeat=3):
    pr = 1
    for v in votes:
        pr *= p if v else 1 - p
    three += pr if sum(votes) >= 2 else 0
ex._rec(three == four == F(112, 125), 'e-four-judges: 3 judges give the same 0.896', str(three))
say(iid, 'prose', 0.8)
say(iid, 'prose', 4)
say(iid, 'prose', 2)
for v in (0.8, 4, 0.4096, 0.2, 6, 0.1536, float(four)):
    say(iid, 'feedback.correct', v)
ex._rec(p ** 4 == F(4096, 10000) and 4 * p ** 3 * (1 - p) == F(4096, 10000) and tie == F(1536, 10000),
        'e-four-judges: 0.4096, 0.4096 and a tie of 0.1536', '')
say(iid, 'feedback.byKey.one', 0.8)
say(iid, 'explain.text', 0.8)
say(iid, 'explain.text', float(four))
say(iid, 'explain.text', 3)

iid = 'e-paired-z'
a21, b21 = P4.from_table(0, 58, 34, 808)
mz, sez, zz = P4.paired_diff(a21, b21)
ex._rec(len(a21) == 900 and abs(mz - 24 / 900) < 1e-15, 'e-paired-z: post_ops_l4 builds 900 questions with mean 24/900', '')
key(iid, zz, nd=2)
dbar = F(24, 900)
s2 = (F(92) - 900 * dbar ** 2) / 899
shown(iid, lambda d, se: d / se, (round(float(dbar), 5), round(math.sqrt(s2 / 900), 6)),
      exact=(float(dbar), math.sqrt(s2 / 900)))
wrong(iid, 'mcnemar', P4.mcnemar(a21, b21)[0])
wrong(iid, 'nosqrt', float(dbar) / math.sqrt(s2))
for v in (900, 58, 34, 1, 0):
    say(iid, 'prose', v)
for v in (24, 900, round(float(dbar), 5), 92, 899, round(float(s2), 5), round(sez, 6), round(zz, 2)):
    say(iid, 'feedback.correct', v)
say(iid, 'feedback.byKey.mcnemar', round(P4.mcnemar(a21, b21)[0], 2))
say(iid, 'feedback.byKey.mcnemar', 58)
say(iid, 'feedback.byKey.mcnemar', 34)
say(iid, 'feedback.byKey.mcnemar', 92)
say(iid, 'explain.text', 92)
say(iid, 'explain.text', 808)
say(iid, 'explain.text', round(zz, 2))
say(iid, 'explain.text', 1.96)
say(iid, 'explain.text', 5)

from sklearn.feature_extraction.text import TfidfVectorizer  # noqa: E402

iid = 'e-fold-idf'


def sk_idf(n_docs, df, word):
    docs = [f'{word} filler' if k < df else 'filler' for k in range(n_docs)]
    v = TfidfVectorizer(smooth_idf=True).fit(docs)
    return float(v.idf_[v.vocabulary_[word]])


fold = sk_idf(7, 2, 'covenant')
full = sk_idf(15, 9, 'covenant')
key(iid, fold, nd=4)
wrong(iid, 'full', full)
wrong(iid, 'nosmooth', float(TfidfVectorizer(smooth_idf=False).fit(['covenant x'] * 2 + ['x'] * 5).idf_[0]))
wrong(iid, 'noone', fold - 1)
for v in (7, 2, 15, 9, 1):
    say(iid, 'prose', v)
for v in (7, '8/3', round(fold, 4), '16/10', round(full, 4)):
    say(iid, 'feedback.correct', v)
say(iid, 'feedback.generic', 7)
say(iid, 'feedback.generic', 2)
say(iid, 'feedback.byKey.full', 15)
say(iid, 'feedback.byKey.nosmooth', 1)
say(iid, 'feedback.byKey.noone', 1)
say(iid, 'explain.text', round(fold, 4))

iid = 'e-tfidf-weight'
docs24 = ['gilt auction weak'] + ['auction weak'] * 2 + ['auction'] * 2 + ['other'] * 4
vec = TfidfVectorizer(smooth_idf=True).fit(docs24)
row = vec.transform(['gilt auction weak']).toarray()[0]
w24 = float(row[vec.vocabulary_['gilt']])
dfs = {w: sum(w in d.split() for d in docs24) for w in ('gilt', 'auction', 'weak')}
ex._rec(len(docs24) == 9 and dfs == {'gilt': 1, 'auction': 5, 'weak': 3}, 'e-tfidf-weight: the nine notes have df 1, 5 and 3', str(dfs))
key(iid, w24, nd=4)
idfs = {w: float(vec.idf_[vec.vocabulary_[w]]) for w in dfs}
ln24 = math.sqrt(sum(v * v for v in idfs.values()))
shown(iid, lambda g, ln: g / ln, (round(idfs['gilt'], 4), round(ln24, 4)), exact=(idfs['gilt'], ln24))
wrong(iid, 'nonorm', idfs['gilt'])
wrong(iid, 'tf', 1 / math.sqrt(3))
raw = {w: v - 1 for w, v in idfs.items()}
wrong(iid, 'noone', raw['gilt'] / math.sqrt(sum(v * v for v in raw.values())))
for v in (9, 1, 5, 3):
    say(iid, 'prose', v)
for v in (5, '10/6', '10/4', 1, round(idfs['gilt'], 4), round(idfs['auction'], 4), round(idfs['weak'], 4), round(ln24, 4), round(w24, 4)):
    say(iid, 'feedback.correct', v)
say(iid, 'feedback.byKey.nonorm', 1)
say(iid, 'feedback.byKey.noone', 1)
say(iid, 'explain.text', round(w24, 4))

iid = 'e-mrr-four'


def recip(ranked, relevant):
    if not relevant:
        return None
    for k, d in enumerate(ranked, 1):
        if d in relevant:
            return F(1, k)
    return F(0)


qs = [([7, 2, 9], {9}), ([4, 5, 6], {4}), ([1, 3, 8], {11, 12}), ([2, 6, 10], set())]
rr = [recip(a, b) for a, b in qs]
defined = [v for v in rr if v is not None]
key(iid, sum(defined) / len(defined), nd=4)
wrong(iid, 'q4zero', sum(defined) / len(rr))
wrong(iid, 'dropq3', sum(v for v in defined if v) / sum(1 for v in defined if v))
for v in (3, 1):
    say(iid, 'prose', v)
say(iid, 'prose', 'four')
say(iid, 'prose', 'two')
say(iid, 'feedback.correct', '1/3')
say(iid, 'feedback.correct', round(float(sum(defined) / 3), 4))
say(iid, 'feedback.generic', 1)
say(iid, 'feedback.byKey.q4zero', 0)
say(iid, 'feedback.byKey.dropq3', 0)
say(iid, 'explain.text', 0)
say(iid, 'explain.text', round(float(sum(defined) / 3), 4))

iid = 'e-repeat-count'


def run_calls(script, cap, window=3, names_only=False, check_before=False):
    """The loop of the prose, call by call: returns the number of tool calls run."""
    made = []
    for step in range(cap):
        c = script(step)
        tag = c[0] if names_only else c
        if check_before and len(made) >= window - 1 and all(m == tag for m in made[-(window - 1):]):
            return len(made)
        made.append(tag)
        if len(made) >= window and len(set(made[-window:])) == 1:
            return len(made)
    return len(made)


scr = lambda k: ('search_notes', 'debt') if k < 2 else ('search_notes', 'covenant')  # noqa: E731
key(iid, run_calls(scr, 8))
wrong(iid, 'cap', run_calls(scr, 8, window=99))
wrong(iid, 'names', run_calls(scr, 8, names_only=True))
wrong(iid, 'early', run_calls(scr, 8, check_before=True))
for v in (3, 8):
    say(iid, 'prose', v)
say(iid, 'prose', 'twice')
for v in (3, 4, 5, 8):
    say(iid, 'feedback.correct', v)
say(iid, 'feedback.generic', 3)
say(iid, 'feedback.byKey.cap', 8)
say(iid, 'feedback.byKey.names', 1)
say(iid, 'feedback.byKey.names', 2)
say(iid, 'feedback.byKey.names', 3)
say(iid, 'feedback.byKey.early', 3)
say(iid, 'explain.text', 5)

# ------------------------------------------------------------------ difficulty 4
iid = 'e-bf16-climb'
w = 12.0
path = []
for _ in range(80):
    w = G5.to_bf16(w + 0.04)
    path.append(w)
key(iid, w)
reach = path.index(16.0) + 1
ex._rec(reach == 64 and all(v == 16.0 for v in path[reach - 1:]), 'e-bf16-climb: 16 is reached at update 64 and kept', str(reach))
ex._rec(G5.to_bf16(16.0 + 0.04) == 16.0 and G5.to_bf16(12.0 + 0.04) == 12.0625, 'e-bf16-climb: gaps 0.0625 below 16, 0.125 above', '')
wrong(iid, 'exact', 12 + 80 * F(4, 100))
wrong(iid, 'nostall', 12 + 80 * F(1, 16))
wrong(iid, 'vanish', 12)
for v in (12.0, 8, 80, 0.04):
    say(iid, 'prose', v)
for v in (8, 16, '2^{-4}', 0.0625, 0.04, 64, 0.125):
    say(iid, 'feedback.correct', v)
say(iid, 'feedback.byKey.exact', 15.2)
say(iid, 'feedback.byKey.exact', 12)
say(iid, 'feedback.byKey.exact', 80)
say(iid, 'feedback.byKey.exact', 0.04)
for v in (17, 0.0625, 16, 0.125, 0.04):
    say(iid, 'feedback.byKey.nostall', v)
say(iid, 'feedback.byKey.vanish', 16)
say(iid, 'feedback.byKey.vanish', 0.0625)
ex._rec(round(0.0625 / 0.04 - 1, 2) == 0.56, 'e-bf16-climb: each step is 0.0625 for 0.04, 56% too much', '')
say(iid, 'explain.text', 56)
say(iid, 'explain.text', 16)

iid = 'e-three-runs-fit'
X = np.column_stack([np.ones(3), np.log([1e7, 1e8, 1e9])])
coef, *_ = np.linalg.lstsq(X, np.log([4.2, 3.4, 2.9]), rcond=None)
alpha = -coef[1]
ex._rec(abs(alpha - math.log(4.2 / 2.9) / (2 * math.log(10))) < 1e-12, 'e-three-runs-fit: lstsq slope equals the end-point slope for even spacing', '')
key(iid, alpha, part=0, nd=4)
wrong(iid, 'first', math.log10(4.2 / 3.4), part=0)
wrong(iid, 'last', math.log10(3.4 / 2.9), part=0)
pred = math.exp(coef[0] + coef[1] * math.log(1e10))
key(iid, pred, part=1, nd=3)
wrong(iid, 'anchor', 2.9 * 10 ** (-alpha), part=1)
wrong(iid, 'linear', F(29, 10) - (F(34, 10) - F(29, 10)), part=1)
shown(iid, lambda a: math.exp(np.mean(np.log([4.2, 3.4, 2.9])) - a * (math.log(1e10) - np.mean(np.log([1e7, 1e8, 1e9])))),
      (round(alpha, 4),), part=1, exact=(alpha,))
for v in (4.2, 3.4, 2.9, '10^7', '10^8', '10^9'):
    say(iid, 'prose', v)
for v in (2.9, 4.2, 2, 10, round(-alpha, 4), round(alpha, 4)):
    say(iid, 'feedback.correct', v, part=0)
say(iid, 'question', '10^{10}', part=1)
say(iid, 'feedback.correct', '10^{10}', part=1)
say(iid, 'feedback.correct', round(pred, 3), part=1)
say(iid, 'feedback.generic', '10^{10}', part=1)
say(iid, 'feedback.byKey.anchor', 2.9, part=1)
say(iid, 'explain.text', round(math.log10(4.2 / 3.4), 4))
say(iid, 'explain.text', round(math.log10(3.4 / 2.9), 4))

iid = 'e-leash-three'
pi_ref, rr_ = np.array([0.5, 0.3, 0.2]), np.array([1.0, 0.0, 2.0])
ps = P2.optimal_policy(pi_ref, rr_, 0.5)
key(iid, ps[2], part=0, nd=4)
wrong(iid, 'times', P2.optimal_policy(pi_ref, rr_, 2.0)[2], part=0)
wrong(iid, 'noref', P2.optimal_policy(np.ones(3) / 3, rr_, 0.5)[2], part=0)
wrong(iid, 'greedy', 1, part=0)
psh = [round(float(v), 4) for v in ps]
kl_sh = float(P2.kl(np.array(psh), pi_ref))
key(iid, kl_sh, part=1, nd=4)
shown(iid, lambda a, b, c: float(sum(x * math.log(x / y) for x, y in zip((a, b, c), (0.5, 0.3, 0.2)))), tuple(psh), part=1,
      exact=tuple(float(v) for v in ps))
wrong(iid, 'reverse', float(P2.kl(pi_ref, np.array(psh))), part=1)
wrong(iid, 'bits', kl_sh / LN2, part=1)
for v in (0.5, 0.3, 0.2, 1, 0, 2, 0.5):
    say(iid, 'prose', v)
wts = pi_ref * np.exp(rr_ / 0.5)
for v in (0.5, 2, 0.3, 0, 0.2, 4, round(float(wts[0]), 4), round(float(wts[2]), 4), round(float(wts.sum()), 4), psh[2]):
    say(iid, 'feedback.correct', v, part=0)
say(iid, 'feedback.byKey.greedy', 0.5, part=0)
for v in psh:
    say(iid, 'question', v, part=1)
say(iid, 'feedback.correct', round(kl_sh, 4), part=1)
say(iid, 'explain.text', psh[0])

iid = 'e-judge-flips'
po = P3.observed_rate(1.2, 0.15)
key(iid, po, part=0, nd=4)
wrong(iid, 'true', sig(1.2), part=0)
wrong(iid, 'oneminus', 0.85 * sig(1.2), part=0)
po_sh = round(po, 4)
fit = P3.fitted_gap(po_sh)
key(iid, fit, part=1, nd=4)
wrong(iid, 'true', 1.2, part=1)
wrong(iid, 'odds', math.exp(fit), part=1)
cg = P3.corrected_gap(po_sh, 0.15)
key(iid, cg, part=2, nd=2)
shown(iid, lambda p_, e_: P3.corrected_gap(p_, e_), (po_sh, 0.15), part=2, exact=(po, 0.15))
wrong(iid, 'noscale', P3.fitted_gap(po_sh - 0.15), part=2)
wrong(iid, 'nolog', (po_sh - 0.15) / 0.7, part=2)
say(iid, 'prose', 1.2)
say(iid, 'prose', 0.15)
for v in (1.2, round(sig(1.2), 4), 0.15, 0.7, po_sh):
    say(iid, 'feedback.correct', v, part=0)
say(iid, 'feedback.byKey.oneminus', 0.15, part=0)
say(iid, 'feedback.byKey.oneminus', 1.2, part=0)
say(iid, 'question', po_sh, part=1)
for v in (0.688, 0.312, round(fit, 4)):
    say(iid, 'feedback.correct', v, part=1)
say(iid, 'feedback.byKey.true', 1.2, part=1)
say(iid, 'question', po_sh, part=2)
say(iid, 'question', 0.15, part=2)
for v in (0.688, 0.15, 0.7, round((po_sh - 0.15) / 0.7, 4), round(cg, 2)):
    say(iid, 'feedback.correct', v, part=2)
say(iid, 'feedback.byKey.noscale', 0.7, part=2)
say(iid, 'feedback.generic', 1, part=2)
say(iid, 'feedback.generic', 2, part=2)
say(iid, 'explain.text', 1.2)
say(iid, 'explain.text', round(fit, 2))

iid = 'e-twelve-benchmarks'
fam = 1 - F(95, 100) ** 12
ex._rec(abs(float(fam) - P4.family_error(0.05, 12)) < 1e-15, 'e-twelve-benchmarks: Fraction and post_ops_l4.family_error agree', '')
key(iid, fam, part=0, nd=4)
wrong(iid, 'sum', 12 * F(5, 100), part=0)
wrong(iid, 'one', F(5, 100), part=0)
pv = [0.001, 0.006, 0.011, 0.019, 0.03, 0.043, 0.08, 0.15, 0.27, 0.41, 0.66, 0.9]
key(iid, sum(P4.benjamini_hochberg(pv, 0.05)), part=1)
wrong(iid, 'raw', sum(p_ < 0.05 for p_ in pv), part=1)
wrong(iid, 'bonf', sum(P4.bonferroni(pv, 0.05)), part=1)
say(iid, 'prose', 12)
say(iid, 'prose', 5)
for v in (0.95, 12, round(float(F(95, 100) ** 12), 4), round(float(fam), 4)):
    say(iid, 'feedback.correct', v, part=0)
say(iid, 'feedback.byKey.sum', 12, part=0)
say(iid, 'feedback.byKey.sum', 0.05, part=0)
say(iid, 'feedback.byKey.one', 0.05, part=0)
say(iid, 'feedback.byKey.one', 12, part=0)
for v in pv + [12, 0.05]:
    say(iid, 'question', v, part=1)
bars = [round(k * 0.05 / 12, 4) for k in range(1, 5)]
for v in bars + [0.05, 12, 0.011, 3]:
    say(iid, 'feedback.correct', v, part=1)
say(iid, 'feedback.byKey.raw', 6, part=1)
say(iid, 'feedback.byKey.raw', 0.05, part=1)
say(iid, 'feedback.byKey.raw', 12, part=1)
say(iid, 'feedback.byKey.bonf', 1, part=1)
say(iid, 'feedback.byKey.bonf', 0.05, part=1)
say(iid, 'feedback.byKey.bonf', 12, part=1)
say(iid, 'explain.text', 12)
say(iid, 'explain.text', round(float(fam), 4))
say(iid, 'explain.text', 3)
say(iid, 'explain.text', 0.05)

iid = 'e-honest-sharpe'
sr = (F(72, 1000) - F(15, 1000)) / F(115, 100) * math.sqrt(252)
key(iid, sr, part=0, nd=2)
wrong(iid, 'nocost', F(72, 1000) / F(115, 100) * math.sqrt(252), part=0)
wrong(iid, 'daily', (F(72, 1000) - F(15, 1000)) / F(115, 100), part=0)
wrong(iid, 'x252', (F(72, 1000) - F(15, 1000)) / F(115, 100) * 252, part=0)
allow = math.sqrt(math.log(8))                       # sqrt(2 ln 8)/sqrt(2) = sqrt(ln 8)
ex._rec(abs(allow - math.sqrt(2 * math.log(8)) / math.sqrt(2)) < 1e-15, 'e-honest-sharpe: the allowance is sqrt(ln 8)', '')
hc = round(float(sr), 2) - allow
key(iid, hc, part=1, nd=2)
shown(iid, lambda s_: s_ - math.sqrt(2 * math.log(8)) / math.sqrt(2), (0.79,), part=1, exact=(float(sr),))
wrong(iid, 'noT', 0.79 - math.sqrt(2 * math.log(8)), part=1)
wrong(iid, 'log10', 0.79 - math.sqrt(2 * math.log10(8)) / math.sqrt(2), part=1)
wrong(iid, 'sign', -hc, part=1)
ex._rec(correct_id(iid, 2) == ['none'] and hc < 0, 'e-honest-sharpe: the haircut ratio is negative, so no evidence of skill', '')
for v in (2, 0.072, 1.15, 0.015, 8):
    say(iid, 'prose', v)
say(iid, 'question', 252, part=0)
for v in (0.072, 0.015, 1.15, round(float((F(72, 1000) - F(15, 1000)) / F(115, 100)), 4), round(math.sqrt(252), 4),
          round(float(sr), 2)):
    say(iid, 'feedback.correct', v, part=0)
say(iid, 'feedback.byKey.nocost', 0.015, part=0)
say(iid, 'feedback.byKey.x252', 252, part=0)
say(iid, 'question', 0.79, part=1)
say(iid, 'question', 2, part=1)
for v in (8, 2, round(allow, 4), 0.79, round(hc, 2)):
    say(iid, 'feedback.correct', v, part=1)
say(iid, 'feedback.generic', 8, part=1)
say(iid, 'feedback.generic', 2, part=1)
say(iid, 'feedback.byKey.noT', 2, part=1)
say(iid, 'feedback.byKey.log10', round(math.log(8), 4), part=1)
say(iid, 'feedback.byKey.sign', round(allow, 4), part=1)
say(iid, 'feedback.byKey.sign', 0.79, part=1)
for v in (8, 2, 0.79, round(float(F(72, 1000) / F(115, 100) * math.sqrt(252)), 2)):
    say(iid, None, v, part=2)
say(iid, 'explain.text', 8)
say(iid, 'explain.text', 2)
say(iid, 'explain.text', round(allow, 2))
say(iid, 'explain.text', 0.79)

# ------------------------------------------------------------------ difficulty 5 (numeric)
iid = 'e-train-plan'
V_, T_, d_, L_ = 32000, 4096, 2560, 32
arrays = {'wte': (V_, d_), 'wpe': (T_, d_), 'lnf_g': (d_,), 'lnf_b': (d_,)}
for i in range(L_):
    for nm, s_ in (('ln1_g', (d_,)), ('ln1_b', (d_,)), ('qkv_w', (d_, 3 * d_)), ('qkv_b', (3 * d_,)), ('proj_w', (d_, d_)),
                   ('proj_b', (d_,)), ('ln2_g', (d_,)), ('ln2_b', (d_,)), ('fc_w', (d_, 4 * d_)), ('fc_b', (4 * d_,)),
                   ('out_w', (4 * d_, d_)), ('out_b', (d_,))):
        arrays[f'h{i}.{nm}'] = s_
NG = sum(int(np.prod(s_)) for s_ in arrays.values())
ex._rec(NG == G5.n_params(V_, T_, d_, L_, 4 * d_, tied=True), 'e-train-plan: array by array equals gpt_ops_l5.n_params(tied)', str(NG))
key(iid, F(NG, 10 ** 9), part=0, nd=2)
wrong(iid, 'rule', F(12 * L_ * d_ * d_, 10 ** 9), part=0)
wrong(iid, 'untied', F(NG + d_ * V_, 10 ** 9), part=0)
Ns = F(261, 100) * 10 ** 9
C_ = 6 * Ns * 20 * Ns
key(iid, C_ / 10 ** 20, part=1, nd=2)
shown(iid, lambda n_: 6 * n_ * 1e9 * 20 * n_ * 1e9 / 1e20, (2.61,), part=1, exact=(NG / 1e9,))
wrong(iid, 'twond', C_ / 3 / 10 ** 20, part=1)
wrong(iid, 'notok', 6 * Ns * Ns / 10 ** 20, part=1)
mem = Ns * G5.training_bytes(1, 2, 2, 8, 4) / 10 ** 9
key(iid, mem, part=2, nd=2)
wrong(iid, 'bf16', Ns * 2 / 10 ** 9, part=2)
wrong(iid, 'nomaster', Ns * G5.training_bytes(1, 2, 2, 8, 0) / 10 ** 9, part=2)
rateG = 8 * F(312 * 10 ** 12) * F(45, 100)
days = F(817, 100) * 10 ** 20 / rateG / 86400
key(iid, days, part=3, nd=1)
shown(iid, lambda c_: c_ * 1e20 / (8 * 312e12 * 0.45) / 86400, (8.17,), part=3, exact=(float(6 * NG * 20 * NG) / 1e20,))
wrong(iid, 'noutil', days * F(45, 100), part=3)
wrong(iid, 'hours', days * 24, part=3)
for v in (32000, 4096, 2560, 32, 4, 20):
    say(iid, 'prose', v)
say(iid, 'feedback.correct', NG, part=0)
say(iid, 'feedback.correct', round(NG / 1e9, 2), part=0)
for v in (12, 13, 2):
    say(iid, 'feedback.correct', v, part=0)
ex._rec(round((NG - 12 * L_ * d_ * d_) / 1e6) == 93, 'e-train-plan: 12Ld^2 misses about 93 million numbers', '')
say(iid, 'feedback.byKey.rule', 93, part=0)
say(iid, 'feedback.byKey.rule', 12, part=0)
say(iid, 'question', 2.61, part=1)
say(iid, 'question', 6, part=1)
say(iid, 'question', '10^{20}', part=1)
for v in (20, sci(2.61, 9), sci(float(20 * Ns) / 1e10, 10), 6, sci(round(float(C_ / 10 ** 20), 2), 20)):
    say(iid, 'feedback.correct', v, part=1)
say(iid, 'feedback.generic', 20, part=1)
say(iid, 'feedback.generic', 6, part=1)
say(iid, 'feedback.byKey.twond', 2, part=1)
say(iid, 'feedback.byKey.twond', 6, part=1)
say(iid, 'feedback.byKey.notok', 20, part=1)
say(iid, 'question', 2.61, part=2)
ex._rec(G5.training_bytes(1, 2, 2, 8, 4) == 16, 'e-train-plan: 2 + 2 + 4 + 4 + 4 = 16 bytes a parameter', '')
for v in (2, 4, 16, 2.61, round(float(mem), 2)):
    say(iid, 'feedback.correct', v, part=2)
say(iid, 'feedback.byKey.nomaster', 4, part=2)
for v in (8.17, '10^{20}', 8, 312, 45):
    say(iid, 'question', v, part=3)
rate_f = 8 * 312e12 * 0.45
ex._rec(abs(rate_f - 1.1232e15) < 1, 'e-train-plan: 8 GPUs at 45% give 1.1232e15 FLOP/s', '')
for v in (8, sci(312, 12), 0.45, sci(rate_f / 1e15, 15), sci(8.17, 20), round(817e18 / 1.1232e15), round(float(days), 1)):
    say(iid, 'feedback.correct', v, part=3)
say(iid, 'feedback.byKey.noutil', 45, part=3)
say(iid, 'feedback.byKey.hours', 24, part=3)
share = 100 * (NG - 12 * L_ * d_ * d_) / NG
say(iid, 'explain.text', round(share, 1))
ex._rec(round((V_ + T_) * d_ / 1e6) == 92, 'e-train-plan: the embedding tables hold 92 million numbers', '')
say(iid, 'explain.text', 92)
say(iid, 'explain.text', 12)
say(iid, 'explain.text', 2)
say(iid, 'explain.text', round(float(days), 1))
say(iid, 'explain.text', 8)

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
    after the code loads (route B puts the shipped modules or a second harness in place of the learner's functions)."""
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


def gpt_route_b(ns):
    """Replace the learner's three functions by the shipped gpt_ops_l2 forward pass and gpt_ops_l3 losses."""
    ns['gpt_logits'] = lambda W_, idx: G.forward_logits(W_, np.asarray(idx), n_head=4)
    ns['held_out_bits'] = lambda W_, ids: G3.eval_loss(W_, np.asarray(ids), T=32, n_head=4) / LN2
    ns['bigram_bits'] = lambda tr, va, al: G3.bigram_loss(np.asarray(tr), np.asarray(va), alpha=al) / LN2


iid = 'e-gpt-exit'
wg = code_checks(iid, cwd=DATA, swap=gpt_route_b)
_txt = open(os.path.join(DATA, 'tiny-shakespeare.txt'), encoding='utf8').read()
_ids = np.array(G.encode(_txt))
W2 = G.read_weights(*(os.path.join(DATA, f) for f in ('gpt-w2-embed.json', 'gpt-w2-block0.json', 'gpt-w2-block1.json')))
gb = G3.eval_loss(W2, _ids[225000:]) / LN2
bb = G3.bigram_loss(_ids[:225000], _ids[225000:], 1.0) / LN2
ex._rec(len(_txt) == 250000 and len(_ids[225000:]) == 25000 and gb < bb,
        'e-gpt-exit: the two-block GPT beats the add-one bigram on the last 25,000 characters', f'{gb} {bb}')
say(iid, 'feedback.correct', round(gb, 4))
say(iid, 'feedback.correct', round(bb, 4))
say(iid, 'feedback.correct', round(bb - gb, 4))
say(iid, 'explain.text', round(gb, 4))
say(iid, 'explain.text', round(bb, 4))
say(iid, 'explain.text', 25000)
say(iid, 'explain.text', 32)
pns = {}
os.chdir(DATA)
exec(wg['prelude'], pns)
os.chdir(_here0)
ex._rec(all(np.array_equal(pns['W2'][k], W2[k]) for k in W2) and len(pns['W2']) == len(W2) == 30,
        'e-gpt-exit: the prelude loads the same 30 arrays as gpt_ops_l2.read_weights', '')
ex._rec(np.array_equal(pns['TRAIN'], _ids[:225000]) and np.array_equal(pns['VAL'], _ids[225000:]) and pns['VOCAB'] == G.VOCAB,
        'e-gpt-exit: TRAIN and VAL are the course split', '')
cw = pns['W2']
ex._rec(cw['wte'].shape == (65, 32) and cw['wpe'].shape == (32, 32) and cw['h0.fc_w'].shape == (32, 128),
        'e-gpt-exit: vocabulary 65, context 32, width 32, MLP 128', '')
ex._rec(sum(v_.size for v_ in cw.values()) == 30721 and sum(1 for k_ in cw if k_.endswith('.qkv_w')) == 2,
        'e-gpt-exit: W2 holds 30,721 numbers in two blocks, as the prose says', '')
for v in (65, 32, 4, 128, 225000, 25000, 3, 2, 30721):
    say(iid, 'prose', v)
say(iid, 'question', 32)
say(iid, 'widget.how', '10^{-9}')
for v in (11, 25000):
    say(iid, 'widget.how', v)
say(iid, 'widget.how', 225000)
say(iid, 'feedback.byKey.test-4', 4)
say(iid, 'feedback.byKey.test-7', 32)
say(iid, 'feedback.byKey.test-8', 65)


def agent_route_b(ns):
    """A second harness, written from the item's rules step by step, in place of the learner's two functions."""
    def run(question, model, tools, max_steps):
        msgs = [{"role": "user", "content": question}]
        last = []
        status = "capped"
        steps = 0
        while steps < max_steps:
            steps += 1
            rep = model(msgs)
            msgs.append({"role": "assistant", "content": rep})
            if rep["type"] == "answer":
                status = "answered"
                break
            fn = tools.get(rep["name"])
            if fn is None:
                out = {"error": "no tool named " + rep["name"] + "; choose from " + " or ".join(tools)}
            else:
                try:
                    kw = json.loads(rep["arguments"])
                    try:
                        out = {"result": fn(**kw)}
                    except Exception as e:
                        out = {"error": repr(e)}
                except json.JSONDecodeError:
                    out = {"error": "bad JSON"}
            msgs.append({"role": "tool", "name": rep["name"], "content": out})
            last = (last + [(rep["name"], rep["arguments"])])[-3:]
            if len(last) == 3 and len(set(last)) == 1:
                status = "repeating"
                break
        return status, msgs

    def card(run_, expected, required):
        status, msgs = run_
        tool_msgs = [m for m in msgs if m["role"] == "tool"]
        ok_tools = {m["name"] for m in tool_msgs if "result" in m["content"]}
        good = status == "answered" and msgs[-1]["content"]["text"] == expected and set(required) <= ok_tools
        return good, len(tool_msgs), len(tool_msgs) - sum("result" in m["content"] for m in tool_msgs)
    ns['run_harness'] = run
    ns['scorecard'] = card


iid = 'e-agent-harness'
code_checks(iid, cwd=DATA, swap=agent_route_b)
ex._rec(abs(round(100 * (29.8 - 31.1) / 31.1, 2) - (-4.18)) < 1e-12, 'e-agent-harness: HALL moved -4.18% from 31.1 to 29.8', '')
say(iid, 'widget.how', 15)
say(iid, 'widget.how', 'Ten')
say(iid, 'widget.how', 'Four')
say(iid, 'widget.how', 'three')
say(iid, 'question', 3)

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
