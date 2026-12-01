"""info level 1 (surprise, entropy, codes): every stated number computed twice and found in the JSON.
Method A uses math.log2; method B uses natural logs divided by ln 2, or a second algorithm where named.
Code widgets: each solution is run in CPython on its hidden tests (and each starter must fail one).
Run from the repo root or anywhere: <venv>/bin/python docs/reports/info-L1-numbers.py"""
import sys, os, math, heapq, zlib, json, shutil, tempfile, contextlib, io
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'app', 'tools'))
from numbers_lib import Level

APP = os.path.join(HERE, '..', '..', 'app')
lv = Level('info', 1, coverage='strict')
L2, LN2 = math.log2, math.log(2)


def two(a, b, places, label):
    """Two methods must agree to the stated places; returns the rounded value."""
    ok = round(a, places) == round(b, places)
    lv.claim(ok, f'{label}: {a!r} and {b!r} agree to {places} places')
    return round(a, places)


def s_bits(p):            # A
    return -L2(p)


def s_bits_b(p):          # B
    return -math.log(p) / LN2


def H(ps):                # A
    return -sum(p * L2(p) for p in ps if p > 0)


def H_b(ps):              # B: natural logs, converted
    return -sum(p * math.log(p) for p in ps if p > 0) / LN2


def huff_avg(ps):         # A: heap with lengths
    h = [(p, i, [i]) for i, p in enumerate(ps)]
    heapq.heapify(h)
    L = [0] * len(ps)
    c = len(ps)
    while len(h) > 1:
        a, b = heapq.heappop(h), heapq.heappop(h)
        for i in a[2] + b[2]:
            L[i] += 1
        heapq.heappush(h, (a[0] + b[0], c, a[2] + b[2]))
        c += 1
    return sum(p * l for p, l in zip(ps, L)), L


def huff_avg_b(ps):       # B: the average equals the sum of the merged weights
    q, tot = sorted(ps), 0.0
    while len(q) > 1:
        a, b = q[0], q[1]
        q = sorted(q[2:] + [a + b])
        tot += a + b
    return tot


# ---------------- l1 ----------------
lv.expect('l1', 'screens[0].widget.answer', two(L2(8), math.log(8) / LN2, 6, 'log2 8'))
lv.expect('l1', 'screens[2].widget.answer', two(s_bits(0.5), s_bits_b(0.5), 3, 'surprise 1/2'))
lv.expect('l1', 'screens[2].widget.wrong[1].value', two(-math.log(0.5), LN2, 3, 'nats of 1/2'))
v = two(s_bits(1 / 6), s_bits_b(1 / 6), 3, 'surprise 1/6')
lv.expect('l1', 'screens[3].widget.answer', v)
lv.expect('l1', 'screens[3].widget.wrong', two(math.log(6), -math.log(1 / 6), 3, 'ln 6'))
lv.expect('l1', 'screens[3].widget.wrong', two(math.log10(6), math.log(6) / math.log(10), 3, 'log10 6'))
lv.expect('l1', 'screens[3].explain.text', two(math.log(6), math.log(2) + math.log(3), 4, 'ln 6 to 4'))
lv.expect('l1', 'screens[3].explain.text', two(LN2, math.log1p(1), 4, 'ln 2'))
v = two(s_bits(0.9), s_bits_b(0.9), 3, 'surprise 0.9')
lv.expect('l1', 'screens[4].widget.answer', v)
lv.expect('l1', 'screens[4].widget.wrong[0].value', two(s_bits(0.1), s_bits_b(0.1), 3, 'surprise 0.1'))
lv.expect('l1', 'screens[4].widget.wrong[1].value', two(-math.log(0.9), -math.log1p(-0.1), 3, 'nats 0.9'))
lv.expect('l1', 'screens[4].explain.text', two(-math.log(0.9), -math.log1p(-0.1), 4, 'nats 0.9 4dp'))
v = two(s_bits(1 / 12), 1 + s_bits(1 / 6), 3, 'surprise 1/12 as 1 + 2.585')
lv.expect('l1', 'screens[5].widget.answer', v)
lv.expect('l1', 'screens[5].widget.wrong[0].value', two(1 * s_bits(1 / 6), s_bits_b(1 / 6), 3, 'multiplied surprises'))
lv.expect('l1', 'screens[5].widget.wrong[1].value', two(1 / 12, 0.5 / 6, 3, 'chance 1/12'))
lv.expect('l1', 'screens[5].widget.wrong[2].value', two(math.log(12), math.log(3) + 2 * LN2, 3, 'ln 12'))
lv.expect('l1', 'screens[6].explain.text', two(-math.log(0.5), LN2, 3, 'ln 0.5'))
lv.expect('l1', 'screens[7].explain.text', two(s_bits(0.001), s_bits_b(0.001), 2, 'surprise 0.001'))
lv.claim(round(s_bits(0.001)) == 10, 'chance 0.001 is about 10 bits')
lv.expect('l1', 'screens[8].widget.options', two(s_bits(1 / 32), s_bits_b(1 / 32), 0, 'surprise 1/32'))
lv.expect('l1', 'screens[8].widget.options', two(math.log(32), 5 * LN2, 3, 'ln 32'))
v = two(s_bits(0.0005), s_bits_b(0.0005), 2, 'halt')
lv.expect('l1', 'screens[10].widget.answer', v)
lv.expect('l1', 'screens[10].widget.wrong[0].value', two(-math.log(0.0005), math.log(2000), 2, 'halt nats'))
lv.expect('l1', 'screens[10].widget.wrong[1].value', two(-math.log10(0.0005), math.log(2000) / math.log(10), 2, 'halt log10'))
lv.expect('l1', 'screens[10].widget.wrong[2].value', two(s_bits(0.98), s_bits_b(0.98), 2, 'tick'))
lv.expect('l1', 'screens[10].explain.text', two(-math.log(0.0005), math.log(2000), 4, 'halt nats 4dp'))
lv.claim(abs(0.98 + 0.0195 + 0.0005 - 1) < 1e-12, 'feed chances add to 1')
lv.expect('l1', 'quiz[0].widget.options', two(math.log(4), 2 * LN2, 3, 'ln 4'))
v = two(s_bits(0.05), s_bits_b(0.05), 2, 'surprise 0.05')
lv.expect('l1', 'quiz[1].widget.answer', v)
lv.expect('l1', 'quiz[1].widget.wrong[0].value', two(-math.log(0.05), math.log(20), 2, 'nats 0.05'))
lv.expect('l1', 'quiz[1].widget.wrong[1].value', two(-math.log10(0.05), math.log(20) / math.log(10), 2, 'log10 0.05'))
lv.expect('l1', 'quiz[1].widget.wrong[2].value', two(s_bits(0.95), s_bits_b(0.95), 2, 'quiet day'))
lv.expect('l1', 'quiz[2].widget.options', two(s_bits(0.2), s_bits_b(0.2), 2, 'surprise 0.2'))
lv.expect('l1', 'quiz[3].widget.answer', two(math.log(8) / LN2, L2(8), 2, 'ln 8 in bits'))
lv.expect('l1', 'quiz[3].prose', two(math.log(8), 3 * LN2, 4, 'ln 8'))
lv.expect('l1', 'quiz[3].widget.wrong[0].value', two(math.log(8) * LN2, 3 * LN2 * LN2, 2, 'times ln2'))
lv.expect('l1', 'quiz[3].explain.text', two(1 / LN2, L2(math.e), 4, 'bits per nat'))
lv.claim(round((2 * 2 + 4 * 3) / 6, 3) == 2.667 and 2 < L2(6) < 3, 'die halving plan between 2 and 3 questions')

# ---------------- l2 ----------------
v = two(H([0.9, 0.1]), H_b([0.9, 0.1]), 3, 'H(0.9, 0.1)')
lv.expect('l2', 'screens[0].widget.answer', v)
lv.expect('l2', 'screens[0].prose', two(s_bits(0.9), s_bits_b(0.9), 3, 's 0.9'))
lv.expect('l2', 'screens[0].prose', two(s_bits(0.1), s_bits_b(0.1), 3, 's 0.1'))
lv.expect('l2', 'screens[0].widget.wrong[0].value', two((0.152 + 3.322) / 2, (s_bits(0.9) + s_bits(0.1)) / 2, 3, 'unweighted mean'))
lv.expect('l2', 'screens[0].widget.wrong[1].value', two(0.152 + 3.322, s_bits(0.9) + s_bits(0.1), 3, 'summed'))
lv.expect('l2', 'screens[0].explain.text', two(0.9 * 0.152, 0.9 * s_bits(0.9), 3, 'term 1'))
lv.expect('l2', 'screens[0].explain.text', two(0.1 * 3.322, 0.1 * s_bits(0.1), 3, 'term 2'))
v = two(H([.5, .25, .125, .125]), H_b([.5, .25, .125, .125]), 3, 'H weather')
lv.expect('l2', 'screens[2].widget.answer', v)
lv.expect('l2', 'screens[2].widget.wrong[0].value', two((1 + 2 + 3 + 3) / 4, sum(s_bits(p) for p in [.5, .25, .125, .125]) / 4, 3, 'unweighted weather'))
lv.expect('l2', 'screens[3].widget.answer', two(H([.25] * 4), L2(4), 3, 'H equal 4'))
lv.expect('l2', 'screens[4].widget.rows[1][2].answer', two(0.3 * s_bits(0.3), 0.3 * s_bits_b(0.3), 3, 'term 0.3'))
lv.expect('l2', 'screens[4].widget.rows[3][2].answer', two(0.1 * s_bits(0.1), 0.1 * s_bits_b(0.1), 3, 'term 0.1'))
lv.expect('l2', 'screens[4].widget.rows[4][2].answer', two(H([.4, .3, .2, .1]), H_b([.4, .3, .2, .1]), 3, 'H 0.4..0.1'))
lv.expect('l2', 'screens[4].widget.rows[4][2].wrong[0].value', two(sum(s_bits(p) for p in [.4, .3, .2, .1]) / 4, sum(s_bits_b(p) for p in [.4, .3, .2, .1]) / 4, 3, 'unweighted 0.4..0.1'))
for i, p in enumerate([.4, .3, .2, .1]):
    lv.expect('l2', f'screens[4].widget.rows[{i}][1]', two(s_bits(p), s_bits_b(p), 3, f'table surprise {p}'))
lv.expect('l2', 'screens[4].widget.rows[0][2]', two(0.4 * s_bits(0.4), 0.4 * s_bits_b(0.4), 3, 'term 0.4'))
lv.expect('l2', 'screens[4].widget.rows[2][2]', two(0.2 * s_bits(0.2), 0.2 * s_bits_b(0.2), 3, 'term 0.2'))
lv.expect('l2', 'screens[5].explain.text', two(H([.7, .1, .1, .1]), H_b([.7, .1, .1, .1]), 3, 'H 0.7 0.1 0.1 0.1'))
lv.expect('l2', 'screens[5].widget.options', two(H([.4, .3, .2, .1]), H_b([.4, .3, .2, .1]), 3, 'H C option'))
lv.expect('l2', 'screens[6].widget.options', two(L2(100), 2 * math.log(10) / LN2, 3, 'log2 100'))
lv.expect('l2', 'screens[7].widget.options', two(L2(3), math.log(3) / LN2, 3, 'log2 3'))
lv.expect('l2', 'screens[8].widget.options', two(H([.5, .25, .25]), H_b([.5, .25, .25]), 1, 'H 1/2 1/4 1/4'))
lv.expect('l2', 'screens[8].widget.options', two((1 + 2 + 2) / 3, sum(s_bits(p) for p in [.5, .25, .25]) / 3, 3, 'unweighted three-way'))
v = two(H([.6, .3, .1]), H_b([.6, .3, .1]), 3, 'H 0.6 0.3 0.1')
lv.expect('l2', 'screens[10].widget.answer', v)
lv.expect('l2', 'screens[10].widget.wrong[1].value', two(H([.6, .3, .1]) * LN2, -sum(p * math.log(p) for p in [.6, .3, .1]), 3, 'nats'))
lv.expect('l2', 'screens[10].widget.wrong[2].value', two(H([.6, .3, .1]) * math.log10(2), -sum(p * math.log10(p) for p in [.6, .3, .1]), 3, 'log10'))
for p in [.6, .3]:
    lv.expect('l2', 'screens[10].explain.text', two(p * s_bits(p), p * s_bits_b(p), 3, f'transfer term {p}'))
lv.expect('l2', 'quiz[0].widget.options', two(6 * s_bits(1 / 6), 6 * s_bits_b(1 / 6), 2, 'summed die'))
lv.expect('l2', 'quiz[0].widget.options', two(s_bits(1 / 6) / 6, s_bits_b(1 / 6) / 6, 3, 'one die term'))
v = two(H([.8, .2]), H_b([.8, .2]), 3, 'H 0.8 0.2')
lv.expect('l2', 'quiz[1].widget.answer', v)
lv.expect('l2', 'quiz[1].widget.wrong[0].value', two(H([.8, .2]) * LN2, -(0.8 * math.log(.8) + .2 * math.log(.2)), 3, 'nats 0.8'))
lv.expect('l2', 'quiz[1].widget.wrong[1].value', two(H([.8, .2]) * math.log10(2), -(0.8 * math.log10(.8) + .2 * math.log10(.2)), 3, 'log10 0.8'))
lv.expect('l2', 'quiz[1].widget.wrong[2].value', two((s_bits(.8) + s_bits(.2)) / 2, (s_bits_b(.8) + s_bits_b(.2)) / 2, 3, 'unweighted 0.8'))
lv.expect('l2', 'quiz[2].explain.text', two(H([.98, .01, .01]), H_b([.98, .01, .01]), 3, 'H 0.98'))
v = two(L2(5), math.log(5) / LN2, 3, 'log2 5')
lv.expect('l2', 'quiz[3].widget.answer', v)

# ---------------- l3 ----------------
lv.expect('l3', 'screens[0].widget.answer', two(4 * 1 + 2 * 2 + 3 + 3, sum(n * len(w) for n, w in [(4, '0'), (2, '10'), (1, '110'), (1, '111')]), 0, '8 reports'))
lv.expect('l3', 'screens[3].widget.answer', two(.5 + .5 + .375 + .375, sum(p * l for p, l in zip([.5, .25, .125, .125], [1, 2, 3, 3])), 3, 'weather average'))
a, Ls = huff_avg([.4, .3, .2, .1])
lv.claim(Ls == [1, 2, 3, 3], 'Huffman lengths 1, 2, 3, 3 for 0.4..0.1')
lv.expect('l3', 'screens[5].widget.answer', two(a, huff_avg_b([.4, .3, .2, .1]), 3, 'Huffman 0.4..0.1'))
lv.expect('l3', 'screens[5].widget.wrong[1].value', two(H([.4, .3, .2, .1]), H_b([.4, .3, .2, .1]), 3, 'entropy wrong'))
lv.expect('l3', 'screens[6].widget.options', two(.5 + .25 + .25 + .125, sum(2 ** -l for l in [1, 2, 2, 3]), 3, 'Kraft 1 2 2 3'))
lv.expect('l3', 'screens[7].prose', two(.5 * 1 + .25 * 1 + .125 * 2 + .125 * 2, sum(p * len(w) for p, w in zip([.5, .25, .125, .125], ['0', '1', '01', '10'])), 2, 'non-prefix average'))
a, _ = huff_avg([.7, .1, .1, .1])
lv.expect('l3', 'screens[8].widget.answer', two(a, huff_avg_b([.7, .1, .1, .1]), 3, 'Huffman ties'))
lv.claim(abs((.7 + .1 * 3 + .1 * 3 + .1 * 2) - 1.5) < 1e-12, 'other tie break also 1.5')
lv.expect('l3', 'screens[8].widget.wrong[0].value', two(H([.7, .1, .1, .1]), H_b([.7, .1, .1, .1]), 3, 'entropy ties'))
a, Ls = huff_avg([.5, .3, .15, .05])
lv.claim(Ls == [1, 2, 3, 3], 'feed lengths')
lv.expect('l3', 'screens[11].widget.answer', two(a, huff_avg_b([.5, .3, .15, .05]), 3, 'feed Huffman'))
lv.expect('l3', 'screens[11].widget.wrong[1].value', two(H([.5, .3, .15, .05]), H_b([.5, .3, .15, .05]), 3, 'feed entropy'))
lv.expect('l3', 'screens[11].feedback.correct', two((2 - a) * 1e6, (2 - huff_avg_b([.5, .3, .15, .05])) * 1e6, 0, 'saved on a million'))
lv.expect('l3', 'quiz[0].widget.answer', two(.6 + .4 + .3 + .3, sum(p * l for p, l in zip([.6, .2, .1, .1], [1, 2, 3, 3])), 3, 'quiz average'))
lv.expect('l3', 'quiz[2].explain.text', two(3 / 4 + 1 / 8, sum(2 ** -l for l in [2, 2, 2, 3]), 3, 'Kraft 2 2 2 3'))

# ---------------- l4 (the names file, read twice) ----------------
NAMES = os.path.join(APP, 'content', 'data', 'ai', 'names.txt')
raw = open(NAMES, 'rb').read()
words = raw.decode().splitlines()
seq = ''.join(w + '.' for w in words)
N = len(seq)
cnt = Counter(seq)
lv.expect('l4', 'screens[0].prose', two(len(words), raw.count(b'\n') + 1, 0, 'names'))
lv.expect('l4', 'screens[0].prose', two(N, len(raw) + 1, 0, 'symbols (bytes plus the final end mark)'))
lv.expect('l4', 'screens[0].prose', two(len(cnt), len(set(raw.decode().replace('\n', ''))) + 1, 0, 'distinct symbols'))
lv.expect('l4', 'screens[0].widget.answer', two(L2(27), math.log(27) / LN2, 3, 'log2 27'))
lv.expect('l4', 'screens[0].widget.wrong[1].value', two(math.log(27), 3 * math.log(3), 3, 'ln 27'))
lv.expect('l4', 'screens[0].widget.wrong[2].value', two(math.log10(27), 3 * math.log10(3), 3, 'log10 27'))
lv.expect('l4', 'screens[0].explain.text', two(math.log(27), 3 * math.log(3), 4, 'ln 27 4dp'))
lv.expect('l4', 'screens[1].feedback.correct', two(cnt['a'], seq.count('a'), 0, 'count of a'))
lv.expect('l4', 'screens[1].widget.options', two(100 * cnt['a'] / N, 100 * seq.count('a') / N, 1, 'share of a'))
lv.expect('l4', 'screens[1].widget.options', two(100 * cnt['.'] / N, 100 * len(words) / N, 1, 'share of end'))
lv.expect('l4', 'screens[1].widget.options', two(100 * cnt['e'] / N, 100 * seq.count('e') / N, 1, 'share of e'))
lv.expect('l4', 'screens[1].widget.options', two(100 / 27, 100 * (1 / 27), 1, 'equal share'))
lv.expect('l4', 'screens[1].explain.text', two(100 * cnt['q'] / N, 100 * seq.count('q') / N, 1, 'share of q'))
lv.claim(cnt.most_common(1)[0][0] == 'a', 'a is the most common symbol')
Huni = H([c / N for c in cnt.values()])
Huni_b = (N * L2(N) - sum(c * L2(c) for c in cnt.values())) / N
hu = two(Huni, Huni_b, 4, 'letter entropy')
lv.expect('l4', 'screens[2].widget.tests[0].expect', hu)
lv.expect('l4', 'screens[2].feedback.correct', two(L2(27) - Huni, L2(27) - Huni_b, 2, 'saving on equal'))
# bigram with add-one smoothing (the makemore model), counts by pairs (A) and by a 27 x 27 table (B)
pairs = Counter()
for w in words:
    ch = ['.'] + list(w) + ['.']
    pairs.update(zip(ch, ch[1:]))
first = Counter()
for (x, y), c in pairs.items():
    first[x] += c
nll = -sum(c * math.log((c + 1) / (first[x] + 27)) for (x, y), c in pairs.items()) / sum(pairs.values())
syms = sorted(cnt)
idx = {s: i for i, s in enumerate(syms)}
T = [[1] * 27 for _ in range(27)]
for (x, y), c in pairs.items():
    T[idx[x]][idx[y]] += c
nll_b, nb = 0.0, 0
for w in words:
    ch = ['.'] + list(w) + ['.']
    for x, y in zip(ch, ch[1:]):
        r = T[idx[x]]
        nll_b -= math.log(r[idx[y]] / sum(r))
        nb += 1
nll_b /= nb
big = two(nll / LN2, nll_b / LN2, 4, 'bigram bits')
lv.expect('l4', 'screens[3].prose', big)
kb = two(N * big / 8 / 1000, N * nll_b / LN2 / 8 / 1000, 0, 'bigram thousand bytes')
lv.expect('l4', 'screens[3].widget.answer', kb)
lv.expect('l4', 'screens[3].widget.wrong[0].value', two(N * big / 1000, N * nll / LN2 / 1000, 0, 'thousand bits'))
lv.expect('l4', 'screens[3].widget.wrong[1].value', two(N * hu / 8000, N * Huni_b / 8000, 0, 'letters KB'))
lv.claim(abs(N * L2(27) / 8000 - 136) < 0.5, 'equal chances about 136 thousand bytes')
lv.expect('l4', 'screens[3].explain.text', two(N * big, N * 3.5412, 0, 'bits at 3.5412'))
lv.expect('l4', 'screens[3].explain.text', two(N * big / 8, N * 3.5412 / 8, 0, 'bytes at 3.5412'))
z = len(zlib.compress(raw, 9))
lv.expect('l4', 'screens[4].feedback.correct', two(z, len(zlib.compress(bytes(raw), 9)), 0, 'zlib bytes'))
zb = two(z * 8 / len(raw), z * 8 / 228145, 4, 'zlib bits per byte')
lv.expect('l4', 'screens[4].widget.tests[0].expect', zb)
lv.expect('l4', 'screens[5].prose', zb)
lv.claim(big < zb < hu, 'zlib sits between the bigram and the letter counts')
lv.expect('l4', 'screens[6].explain.text', two(len(zlib.compress(b'a' * 1000, 9)), len(zlib.compress(bytes(1000 * [97]), 9)), 0, 'zlib of 1000 a'))
lv.expect('l4', 'screens[6].feedback.correct', two(L2(10000), 4 * math.log(10) / LN2, 1, 'log2 10000'))
lv.claim(math.ceil(L2(10000)) == 14, 'about 14 bits for the length')
up = 132 / 250
lv.expect('l4', 'screens[8].widget.answer', two(H([up, 1 - up]), H_b([up, 1 - up]), 3, 'sign entropy'))
lv.expect('l4', 'screens[8].explain.text', two(s_bits(up), s_bits_b(up), 3, 's up'))
lv.expect('l4', 'screens[8].explain.text', two(s_bits(1 - up), s_bits_b(1 - up), 3, 's down'))
lv.expect('l4', 'screens[8].widget.wrong[0].value', two(H([up, 1 - up]) * LN2, -(up * math.log(up) + (1 - up) * math.log(1 - up)), 3, 'sign nats'))
lv.expect('l4', 'quiz[1].widget.answer', two(2e6 * 2.5 / 8 / 1000, 2e6 / 8 * 2.5 / 1000, 0, 'log file KB'))
lv.expect('l4', 'quiz[0].widget.options', two(math.log(32), 5 * LN2, 3, 'ln 32'))

# ---------------- review ----------------
lv.expect('review', 'items[0].widget.answer', two(L2(64), math.log(64) / LN2, 3, 'log2 64'))
lv.expect('review', 'items[0].widget.wrong[1].value', two(math.log(64), 6 * LN2, 3, 'ln 64'))
lv.expect('review', 'items[0].widget.wrong[2].value', two(math.log10(64), 6 * math.log10(2), 3, 'log10 64'))
lv.expect('review', 'items[1].widget.answer', two(H([.5, .3, .2]), H_b([.5, .3, .2]), 3, 'H 0.5 0.3 0.2'))
lv.expect('review', 'items[1].widget.wrong[1].value', two(H([.5, .3, .2]) * LN2, -sum(p * math.log(p) for p in [.5, .3, .2]), 3, 'nats'))
lv.expect('review', 'items[1].widget.wrong[2].value', two(sum(s_bits(p) for p in [.5, .3, .2]) / 3, sum(s_bits_b(p) for p in [.5, .3, .2]) / 3, 3, 'unweighted'))
a, Ls = huff_avg([.45, .25, .2, .1])
lv.expect('review', 'items[3].widget.answer', two(a, huff_avg_b([.45, .25, .2, .1]), 2, 'Huffman 0.45'))
lv.expect('review', 'items[3].widget.wrong[1].value', two(H([.45, .25, .2, .1]), H_b([.45, .25, .2, .1]), 3, 'H 0.45'))
lv.expect('review', 'items[4].widget.answer', two(2 * s_bits(1 / 6), L2(36), 2, 'double six'))
lv.expect('review', 'items[4].widget.wrong[1].value', two(s_bits(1 / 6) ** 2, s_bits_b(1 / 6) ** 2, 2, 'multiplied'))
lv.expect('review', 'items[4].widget.wrong[2].value', two(math.log(36), 2 * math.log(6), 2, 'ln 36'))
lv.expect('review', 'items[5].widget.answer', two(.5 + 4 / 8, sum(2 ** -l for l in [1, 3, 3, 3, 3]), 3, 'Kraft 1 3 3 3 3'))
lv.expect('review', 'items[6].explain.text', two(L2(3), math.log(3) / LN2, 3, 'log2 3'))
lv.claim(max([(H(d), d) for d in ([.6, .2, .2], [.5, .5, 0], [.35, .3, .35], [.8, .1, .1])])[1] == [.35, .3, .35], 'flattest wins')
lv.expect('review', 'items[7].widget.answer', two(50000 * 3.2 / 8, 50000 / 8 * 3.2, 0, 'bytes floor'))
lv.expect('review', 'items[8].widget.answer', two(H([.6, .4, 0]), H_b([.6, .4]), 3, 'H 0.6 0.4 0'))
lv.expect('review', 'items[8].widget.wrong[1].value', two(H([.6, .4]) * LN2, -(.6 * math.log(.6) + .4 * math.log(.4)), 3, 'nats 0.6'))

# ---------------- homework ----------------
lv.expect('homework', 'items[0].widget.answer', two(s_bits(.5) + s_bits(.2) + s_bits(.8), s_bits_b(.5 * .2 * .8), 3, 'three days'))
lv.expect('homework', 'items[0].widget.wrong[1].value', two(-math.log(.08), -(math.log(.5) + math.log(.2) + math.log(.8)), 3, 'three days nats'))
a, Ls = huff_avg([.35, .25, .2, .15, .05])
lv.expect('homework', 'items[2].widget.lines', two(a, huff_avg_b([.35, .25, .2, .15, .05]), 1, 'five-symbol Huffman'))
lv.claim(sorted(Ls) == [2, 2, 2, 3, 3], 'five-symbol lengths 2, 2, 2, 3, 3')
lv.expect('homework', 'items[2].explain.text', two(H([.35, .25, .2, .15, .05]), H_b([.35, .25, .2, .15, .05]), 3, 'five-symbol entropy'))
lv.expect('homework', 'items[2].explain.text', two(a - H([.35, .25, .2, .15, .05]), huff_avg_b([.35, .25, .2, .15, .05]) - H_b([.35, .25, .2, .15, .05]), 3, 'five-symbol gap'))
k = 1 / 2 + 1 / 4 + 3 / 16
lv.expect('homework', 'items[3].widget.answer', two((1 - k) * 16, (1 - sum(2 ** -l for l in [1, 2, 4, 4, 4])) / 2 ** -4, 0, 'room for words of length 4'))
lv.expect('homework', 'items[4].widget.model', two(H([.4, .3, .2, .1]), H_b([.4, .3, .2, .1]), 3, 'model answer entropy'))
lv.expect('homework', 'items[7].widget.answer', two(L2(12), 2 + L2(3), 3, 'log2 12'))
lv.expect('homework', 'items[7].widget.wrong[1].value', two(math.log(12), math.log(3) + 2 * LN2, 3, 'ln 12'))
lv.expect('homework', 'items[7].widget.wrong[2].value', two(math.log10(12), math.log10(3) + 2 * math.log10(2), 3, 'log10 12'))

# ---------------- problem set ----------------
R5 = [.5, .2, .15, .1, .05]
h1 = two(H(R5), H_b(R5), 3, 'router entropy')
lv.expect('problems', 'items[0].parts[0].widget.answer', h1)
lv.expect('problems', 'items[0].parts[0].widget.wrong[0].value', two(L2(5), math.log(5) / LN2, 3, 'log2 5'))
lv.expect('problems', 'items[0].parts[0].widget.wrong[1].value', two(H(R5) * LN2, -sum(p * math.log(p) for p in R5), 3, 'router nats'))
a, Ls = huff_avg(R5)
h2 = two(a, huff_avg_b(R5), 2, 'router Huffman')
lv.claim(Ls == [1, 2, 3, 4, 4], 'router lengths')
lv.expect('problems', 'items[0].parts[1].widget.answer', h2)
lv.expect('problems', 'items[0].parts[1].widget.wrong[1].value', two(sum(Ls) / 5, (1 + 2 + 3 + 4 + 4) / 5, 1, 'router unweighted'))
lv.expect('problems', 'items[0].parts[2].widget.answer', two(h2 - h1, a - H_b(R5), 3, 'router gap'))
lv.expect('problems', 'items[0].parts[3].widget.answer', two((3 - h2) * 1000, (3 - huff_avg_b(R5)) * 1000, 0, 'bits saved'))
lv.expect('problems', 'items[0].parts[3].widget.wrong[0].value', two((3 - H(R5)) * 1000, (3 - H_b(R5)) * 1000, 0, 'vs entropy'))
for p in R5:
    lv.expect('problems', 'items[0].parts[0].explain.text', two(s_bits(p), s_bits_b(p), 3, f'router surprise {p}'))
M = [.45, .15, .4]
lv.expect('problems', 'items[1].parts[0].widget.answer', two(s_bits(.15), s_bits_b(.15), 3, 'flat'))
lv.expect('problems', 'items[1].parts[0].widget.wrong[0].value', two(-math.log(.15), math.log(20 / 3), 3, 'flat nats'))
lv.expect('problems', 'items[1].parts[1].widget.answer', two(s_bits(.15) + s_bits(.45), s_bits_b(.15 * .45), 3, 'flat then up'))
lv.expect('problems', 'items[1].parts[1].widget.wrong[0].value', two(s_bits(.15) * s_bits(.45), s_bits_b(.15) * s_bits_b(.45), 3, 'multiplied'))
hm = two(H(M), H_b(M), 3, 'move entropy')
lv.expect('problems', 'items[1].parts[2].widget.answer', hm)
lv.expect('problems', 'items[1].parts[3].widget.answer', two(H(M) * LN2, -sum(p * math.log(p) for p in M), 3, 'move nats'))
lv.expect('problems', 'items[1].parts[3].widget.wrong[0].value', two(H(M) / LN2, H_b(M) / LN2, 3, 'divided'))
S6, L6 = [.3, .25, .2, .1, .1, .05], [2, 2, 2, 3, 4, 4]
lv.expect('problems', 'items[2].parts[0].widget.answer', two(sum(2 ** -l for l in L6), 3 / 4 + 1 / 8 + 2 / 16, 3, 'Kraft six'))
avg6 = two(sum(p * l for p, l in zip(S6, L6)), .6 + .5 + .4 + .3 + .4 + .2, 1, 'six average')
lv.expect('problems', 'items[2].parts[1].widget.answer', avg6)
lv.expect('problems', 'items[2].parts[1].widget.wrong[0].value', two(sum(L6) / 6, 17 / 6, 3, 'six unweighted'))
h6 = two(H(S6), H_b(S6), 3, 'six entropy')
lv.expect('problems', 'items[2].parts[2].widget.answer', h6)
lv.expect('problems', 'items[2].parts[2].widget.wrong[1].value', two(H(S6) * LN2, -sum(p * math.log(p) for p in S6), 3, 'six nats'))
a, _ = huff_avg(S6)
lv.expect('problems', 'items[2].parts[3].widget.answer', two(sum(p * l for p, l in zip(S6, L6)) - a, avg6 - huff_avg_b(S6), 3, 'Huffman saves nothing'))
lv.expect('problems', 'items[2].parts[3].widget.wrong[0].value', two(avg6 - H(S6), 2.4 - H_b(S6), 3, 'six gap to entropy'))
lv.expect('problems', 'items[3].parts[0].widget.answer', two(L2(16), 4 * LN2 / LN2, 3, 'log2 16'))
lv.expect('problems', 'items[3].parts[1].widget.answer', two(4e5 * 3.1 / 8 / 1000, 4e5 / 8 * 3.1 / 1000, 0, 'log floor'))
lv.expect('problems', 'items[3].parts[2].widget.answer', two(1.6e5 * 8 / 4e5, 1.6e5 / 4e5 * 8, 1, 'zlib bits per char'))
lv.expect('problems', 'items[3].parts[3].widget.answer', two(160 - 4e5 * 3.1 / 8000, (1.6e5 * 8 - 4e5 * 3.1) / 8000, 0, 'zlib above floor'))


# ---------------- code widgets: solution passes, starter fails, in CPython ----------------
def code_widgets():
    for fid, doc in lv.files.items():
        def walk(n, p):
            if isinstance(n, dict):
                if n.get('kind') == 'code':
                    yield fid, p, n
                for k, v in n.items():
                    yield from walk(v, f'{p}.{k}')
            elif isinstance(n, list):
                for i, v in enumerate(n):
                    yield from walk(v, f'{p}[{i}]')
        yield from walk(doc, '')


def run(src, w, case):
    ns = {}
    with contextlib.redirect_stdout(io.StringIO()):
        exec(w.get('prelude', ''), ns)
        exec(src, ns)
        exec(w.get('postlude', ''), ns)
        if case.get('setup'):
            exec(case['setup'], ns)
        if case.get('compare') == 'raises':
            try:
                eval(case['call'], ns)
            except Exception as e:
                return type(e).__name__ == case['expect'] or any(c.__name__ == case['expect'] for c in type(e).__mro__)
            return False
        got = eval(case['call'], ns)
    exp = eval(case['expect'])
    if case.get('compare') == 'equal':
        return got == exp
    tol = case.get('tol', {})
    try:
        return math.isclose(got, exp, rel_tol=tol.get('rel', 0 if 'abs' in tol else 1e-9), abs_tol=tol.get('abs', 1e-12))
    except TypeError:
        return False


cwd = os.getcwd()
tmp = tempfile.mkdtemp()
try:
    os.chdir(tmp)
    for fid, path, w in code_widgets():
        for name, src in w.get('data', {}).items():
            shutil.copy(os.path.join(APP, src), os.path.join(tmp, name))
        cases = w['tests'] + w.get('examples', [])
        res = []
        for c in cases:
            try:
                res.append(run(w['solution'], w, c))
            except Exception:
                res.append(False)
        lv.claim(all(res), f'{fid}{path}: solution passes {len(cases)} cases', f'failing cases {[i for i, r in enumerate(res) if not r]}')
        bad = []
        for c in w['tests']:
            try:
                bad.append(not run(w['starter'], w, c))
            except Exception:
                bad.append(True)
        lv.claim(any(bad), f'{fid}{path}: starter fails a hidden test')
finally:
    os.chdir(cwd)
    shutil.rmtree(tmp)

# Table totals: every canvas table whose last row is "Total" must add up (rows, columns and the grand total).
import glob as _glob


def _num(s):
    try:
        return float(str(s).replace(',', '').strip())
    except ValueError:
        return None


def _tables(o, path):
    if isinstance(o, dict):
        p = o.get('params')
        if o.get('kind') == 'table' and isinstance(p, dict) and isinstance(p.get('rows'), list):
            yield path, p
        for k, v in o.items():
            yield from _tables(v, path + [k])
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from _tables(v, path + [i])


def check_table_totals(names):
    for name in names:
        for fn in sorted(_glob.glob(os.path.join(APP, 'content', 'courses', 'info', name + '.json'))):
            d = json.load(open(fn))
            for path, p in _tables(d, []):
                rows = p['rows']
                if not rows or str(rows[-1][0]).strip().lower() != 'total':
                    continue
                grid = [[_num(c) for c in r[1:]] for r in rows]
                if any(v is None for r in grid for v in r):
                    continue
                where = f'{os.path.basename(fn)}{path}'
                body, tot = grid[:-1], grid[-1]
                for i, r in enumerate(body):
                    lv.claim(abs(sum(r[:-1]) - r[-1]) < 1e-9, f'{where}: row {i} total {r[-1]} is the sum of its cells {sum(r[:-1])}')
                for j in range(len(tot) - 1):
                    s = sum(r[j] for r in body)
                    lv.claim(abs(s - tot[j]) < 1e-9, f'{where}: column {j} total {tot[j]} is the sum of its cells {s}')
                s = sum(r[-1] for r in body)
                lv.claim(abs(s - tot[-1]) < 1e-9, f'{where}: grand total {tot[-1]} is the sum of the row totals {s}')


check_table_totals(['l1-*', 'l2-*', 'l3-*', 'l4-*', 'review-1', 'homework-1', 'problems-1'])

# ---- Strict coverage (session AO, ENGINE-BACKLOG 1267) ----
import re as _re


def _code_widgets(node):
    if isinstance(node, dict):
        if node.get('kind') == 'code' and isinstance(node.get('how'), str):
            yield node
        for v in node.values():
            yield from _code_widgets(v)
    elif isinstance(node, list):
        for v in node:
            yield from _code_widgets(v)


def cover_how_tolerances():
    """Each tolerance a code widget's `how` states ("within 1e-9", "within 0.01 bits") is read from its hidden tests:
    a case's tol {rel, abs}, the engine's isclose default rel 1e-9 (code.js) when the case names none, or a bound the widget's
    own check code compares against (`< 1e-9`, `abs_tol=`) in its prelude, postlude or a case's setup or call."""
    for fid, doc in lv.files.items():
        for w in _code_widgets(doc):
            tols = set()
            for t in w.get('tests', []):
                if t.get('compare') == 'isclose':
                    tol = t.get('tol') or {'rel': 1e-9}
                    tols.update(float(x) for x in tol.values())
                tol = t.get('tol')
                if isinstance(tol, (int, float)):
                    tols.add(float(tol))
            code = '\n'.join(str(x) for x in [w.get('prelude', ''), w.get('postlude', '')] + [t.get('setup', '') for t in w.get('tests', [])] + [t.get('call', '') for t in w.get('tests', [])])
            for m in _re.finditer(r'(?:<=?|abs_tol=|rel_tol=|atol=|rtol=)\s*(\d+(?:\.\d+)?(?:e-?\d+)?)', code):
                tols.add(float(m.group(1)))
            for m in _re.finditer(r'within (?:an? (?:relative |absolute )?(?:error|tolerance) of )?(\d[\d,]*(?:\.\d+)?(?:e-?\d+)?)', w['how']):
                x = float(m.group(1).replace(',', ''))
                lv.claim(any(abs(x - t) <= 1e-12 * max(1, t) for t in tols), f'{fid}: how states tolerance {m.group(1)}, the hidden tests use {sorted(tols)}', covers=[x])


cover_how_tolerances()


def close(a, b, tol=5e-4):
    return abs(a - b) <= tol


def code_from_lengths(ls):
    """Canonical prefix code for word lengths (shortest first): returns the words in the given order."""
    order = sorted(range(len(ls)), key=lambda i: (ls[i], i))
    words, c, prev = [None] * len(ls), 0, ls[order[0]]
    for k, i in enumerate(order):
        if k:
            c = (c + 1) << (ls[i] - prev)
        prev = ls[i]
        words[i] = format(c, f'0{ls[i]}b')
    return words


def prefix_free(words):
    return not any(a != b and b.startswith(a) for a in words for b in words)


def kraft(ls):
    return sum(2.0 ** -l for l in ls)


# l1: die plan, rare outcome, feed chances, quiz
die = [2, 2, 3, 3, 3, 3]
lv.claim(close(sum(die) / 6, 16 / 6, 1e-12) and close(16 / 6, 2.67, 0.005), 'l1 die plan: (2+2+3+3+3+3)/6 = 16/6 = 2.67', covers=[16 / 6, 2.67])
lv.claim(close(s_bits(0.001), 10, 0.05), f'l1: chance 0.001 carries about 10 bits ({s_bits(0.001):.3f})', covers=[0.001])
lv.claim(close(s_bits(1 / 32), 5, 1e-12) and 1 / (1 / 32) == 32, 'l1/l4 wrong option 32 bits: the reciprocal of the chance 1/32, not its log', covers=[32])
FEED = [0.98, 0.0195, 0.0005]
lv.claim(close(sum(FEED), 1, 1e-12), 'l1 feed chances 0.98, 0.0195, 0.0005 add to 1', covers=FEED)
lv.claim(close(s_bits(1 / 4), 2, 1e-12) and close(s_bits(0.2), 2.3219, 1e-4), 'l1 quiz: chance 1/4 is 2 bits, 0.2 is rarer', covers=[1 / 4, 0.2])
lv.claim(close(1 - 0.05, 0.95, 1e-12) and close(-math.log(0.05), 2.9957) and close(-math.log(0.05) / LN2, 4.32, 0.005) and close(LN2, 0.6931, 5e-5), 'l1 quiz: quiet day 0.95; -ln 0.05 = 2.9957; / 0.6931 = 4.32', covers=[0.05, 0.95, 2.9957, 0.6931, 4.32])

# l2
W = [1 / 2, 1 / 4, 1 / 8, 1 / 8]
terms = [p * s_bits(p) for p in W]
lv.claim(close(H(W), 1.75, 1e-12) and terms == [0.5, 0.5, 0.375, 0.375], 'l2/l3 weather: terms 0.5, 0.5, 0.375, 0.375 add to 1.75', covers=W + terms + [1.75, 0.125])
lv.literal('A third', why='ordinal: "a third station", "a third outcome"; not the fraction one third')
lv.claim(close(H([0.5, 0.5, 0]), 1, 1e-12), 'l2 edge coin: the two halves give 1 bit, the edge 0', covers=[1.0, 0.5])
SIG = [0.6, 0.3, 0.1]
lv.claim(all(close(s_bits(p), v) for p, v in zip(SIG, [0.737, 1.737, 3.322])) and close(H_b(SIG), 1.295), 'l2 signal: surprises 0.737, 1.737, 3.322', covers=[0.737, 1.737, 3.322])
lv.claim(close(s_bits(1 / 6), 2.585), 'l2 quiz die: chance 1/6 each, log2 6 = 2.585', covers=[1 / 6, 2.585])
lv.claim(close(s_bits(0.8), 0.322) and close(0.8 * s_bits(0.8), 0.258) and close(0.2 * s_bits(0.2), 0.464) and close(H([0.8, 0.2]), 0.722), 'l2 quiz coin 0.8: 0.322 bits, weighted 0.258 + 0.464 = 0.722', covers=[0.322, 0.258, 0.464, 0.722, 2.322])
B = [0.98, 0.01, 0.01]
lv.claim(close(s_bits(0.98), 0.029) and close(s_bits(0.01), 6.644) and close(H(B), 0.161) and close(sum(B), 1, 1e-12), 'l2 quiz signal B: 0.98 x 0.029 + 2 x 0.01 x 6.644 = 0.161', covers=B + [0.029, 6.644, 0.161])
lv.claim(close(s_bits(1 / 5), 2.322) and close(H([0.2] * 5), math.log2(5), 1e-12), 'l2 quiz: chances 1/5 each carry log2 5 = 2.322 bits', covers=[1 / 5, 2.322])

# l3
ls_w = [1, 2, 3, 3]
DAY = [4, 2, 1, 1]
lv.claim(sum(c * l for c, l in zip(DAY, ls_w)) == 14 and sum(DAY) * 2 == 16 and DAY[0] == 4, 'l3 hook: dry came up four times; 14 bits against 16', covers=[4, 14, 16])
lv.claim(code_from_lengths([3, 1, 2, 3]) == ['110', '0', '10', '111'], 'l3: rain, dry, cloud, snow words 110 | 0 | 10 | 111', covers=[110, 111])
HU = [0.4, 0.3, 0.2, 0.1]
lv.claim(huff_avg(HU)[1] == [1, 2, 3, 3] and code_from_lengths(huff_avg(HU)[1]) == ['0', '10', '110', '111'], 'l3 Huffman 0.4, 0.3, 0.2, 0.1: A 0, B 10, C 110, D 111', covers=HU + [0.6])
dec = lambda s, words: [w for w in words if s.startswith(w)]
lv.claim(len({'0110' == ''.join(x) for x in [('0', '1', '1', '0'), ('01', '10'), ('0', '1', '10'), ('01', '1', '0')]}) == 1 and len(dec('0110', ['0', '1', '01', '10'])) == 2, 'l3 trap: 0110 parses several ways under dry 0, cloud 1, rain 01, snow 10', covers=[110])
lv.claim(close(kraft([1, 2, 2, 3]), 1.125, 1e-12), 'l3 Kraft: 1/2 + 1/4 + 1/4 + 1/8 = 1.125 > 1', covers=[1 / 2, 1 / 4, 1 / 8, 1.125])
MSG = [0.5, 0.3, 0.15, 0.05]
av, ls_m = huff_avg(MSG)
lv.claim(ls_m == [1, 2, 3, 3] and [p * l for p, l in zip(MSG, ls_m)] == [0.5, 0.6, 0.44999999999999996, 0.15000000000000002] and close(av, 1.7, 1e-12) and close(sum(MSG), 1, 1e-12), 'l3 feed: 0.5 + 0.6 + 0.45 + 0.15 = 1.7', covers=MSG + [0.45, 1.7])
lv.claim(close(kraft([2, 2, 2, 3]), 0.875, 1e-12) and close(1 - kraft([2, 2, 2, 3]), 1 / 8, 1e-12) and close(3 * 0.25, 3 / 4, 1e-12), 'l3 quiz: 3/4 + 1/8 = 0.875, 1/8 unused', covers=[3 / 4, 1 / 8, 1 / 4, 0.875])

# l4
lv.claim(close(math.log2(27), 4.7549, 5e-5), 'l4: equal chances over 27 symbols, log2 27 = 4.7549', covers=[4.7549])
lv.claim(H([v / 10000 for v in Counter('a' * 10000).values()]) == 0, 'l4: a file of 10,000 a has entropy 0', covers=[10000])
lv.claim(132 + 118 == 250 and close(132 / 250, 0.528, 1e-12) and close(118 / 250, 0.472, 1e-12), 'l4 share: 132 + 118 = 250 days, 0.528 and 0.472', covers=[132, 118, 250, 118 / 250, 0.528, 0.472])
lv.claim(32 / 2 == 16 and close(math.log2(32), 5, 1e-12), 'l4 quiz: 32 halved once is 16; five halvings reach 1', covers=[0.5, 16])
lv.claim(2_000_000 * 2.5 == 5_000_000 and 5_000_000 / 8 == 625_000, 'l4 quiz: 2,000,000 x 2.5 / 8 = 625,000 bytes', covers=[2_000_000, 5_000_000, 625_000, 2.5])
lv.claim(min([4.2, 3.7, 3.1]) == 3.1, 'l4 quiz: the 3.1 model spends the fewest bits', covers=[4.2, 3.7, 3.1])

# review-1
lv.claim(not prefix_free(['0', '10', '11', '110']), 'review: 0, 10, 11, 110 is not a prefix code (11 starts 110)', covers=[110])
R = [0.45, 0.25, 0.2, 0.1]
q, merges = sorted(R), []
while len(q) > 1:
    merges.append(round(q[0] + q[1], 10))
    q = sorted(q[2:] + [q[0] + q[1]])
lv.claim(merges == [0.3, 0.55, 1.0], f'review Huffman 0.45, 0.25, 0.2, 0.1: merges {merges}', covers=R + merges)
lv.claim(close(math.log(36), 3.58, 0.005) and close(math.log2(36), 5.17, 0.005), 'review dice: 36 outcomes, ln 36 = 3.58 nats', covers=[36, 3.58])
lv.claim(close(kraft([1, 3, 3, 3, 3]), 1, 1e-12), 'review: 1/2 + 4 x 1/8 = 1', covers=[1 / 8])
OPTS = {'c': [0.35, 0.3, 0.35], 'a': [0.6, 0.2, 0.2], 'b': [0.5, 0.5, 0], 'd': [0.8, 0.1, 0.1]}
lv.claim(max(OPTS, key=lambda k: H(OPTS[k])) == 'c' and max(abs(p - 1 / 3) for p in OPTS['c']) < 0.04 and close(H(OPTS['b']), 1, 1e-12), 'review: 0.35, 0.3, 0.35 (closest to 1/3 each) carries the most', covers=[0.35, 0.3, 1 / 3, 0.6, 0.8])
lv.claim(close(0.6 * s_bits(0.6), 0.442) and close(0.4 * s_bits(0.4), 0.529) and close(H([0.6, 0.4, 0]), 0.971), 'review: 0.6 x 0.737 + 0.4 x 1.322 = 0.442 + 0.529 = 0.971', covers=[0.737, 1.322, 0.442, 0.529, 0.971])

# homework-1
lv.claim(close(s_bits(0.5) + s_bits(0.2) + s_bits(0.8), 3.644) and close(s_bits(0.5 * 0.2 * 0.8), 3.644), 'homework: 1 + 2.322 + 0.322 = 3.644 bits', covers=[0.322, 2.322, 3.644])
HW = [0.35, 0.25, 0.2, 0.15, 0.05]
lv.claim(close(sum(HW), 1, 1e-12) and close(huff_avg(HW)[0], huff_avg_b(HW), 1e-12), 'homework Huffman on 0.35, 0.25, 0.2, 0.15, 0.05', covers=HW)
lv.claim(close(kraft([1, 2, 4, 4, 4]), 15 / 16, 1e-12) and close(1 - 15 / 16, 1 / 16, 1e-12) and close(3 / 16, 3 * 2 ** -4, 1e-12), 'homework Kraft: 1/2 + 1/4 + 3/16 = 15/16; one 1/16 word left', covers=[15 / 16, 1 / 2, 1 / 4, 3 / 16, 1 / 16])

# problems-1
P0 = [0.5, 0.2, 0.15, 0.1, 0.05]
t0 = [round(p * s_bits(p), 3) for p in P0]
av0, ls0 = huff_avg(P0)
lv.claim(t0 == [0.5, 0.464, 0.411, 0.332, 0.216] and close(H(P0), 1.923), 'problems order states: terms 0.5, 0.464, 0.411, 0.332, 0.216 = 1.923', covers=P0 + t0 + [1.923])
lv.claim(ls0 == [1, 2, 3, 4, 4] and close(av0, 1.95, 1e-12) and [round(p * l, 2) for p, l in zip(P0, ls0)] == [0.5, 0.4, 0.45, 0.4, 0.2], 'problems: Huffman 0.5 + 0.4 + 0.45 + 0.4 + 0.2 = 1.95', covers=[0.45, 0.4, 1.95])
lv.claim(close(0.5 / 0.05, 10, 1e-12) and close(0.5 * 1, 0.5, 1e-12), 'problems: filled is ten times as common as timed out; weight one half', covers=[10, 0.5])
lv.claim(1000 * math.ceil(math.log2(5)) == 3000 and close(1000 * av0, 1950, 1e-9), 'problems: fixed 3-bit code 3,000 bits on 1,000 orders; Huffman 1,950', covers=[3000, 1950, 1000])
P1 = [0.45, 0.15, 0.4]
lv.claim(close(-math.log(0.15), 1.8971, 5e-5) and close(s_bits(0.15), 2.737) and close(s_bits(0.45), 1.152) and close(s_bits(0.15) + s_bits(0.45), 3.889), 'problems: -ln 0.15 = 1.8971, 2.737 + 1.152 = 3.889', covers=P1 + [1.8971, 2.737, 1.152, 3.889])
lv.claim([round(p * s_bits(p), 3) for p in P1] == [0.518, 0.411, 0.529] and close(H(P1), 1.4577, 5e-5) and close(H(P1) * LN2, 1.010), 'problems: 0.518 + 0.411 + 0.529 = 1.458 bits; 1.4577 x 0.6931 = 1.010 nats', covers=[0.518, 0.411, 0.529, 1.458, 1.4577, 1.010])
P2, L2s = [0.3, 0.25, 0.2, 0.1, 0.1, 0.05], [2, 2, 2, 3, 4, 4]
lv.claim(close(kraft(L2s), 1, 1e-12) and close(0.3 / 0.05, 6, 1e-12), 'problems feed code: 3/4 + 1/8 + 2/16 = 1; 0.3 is six times 0.05', covers=P2 + [3 / 4, 1 / 8, 2 / 16, 6])
lv.claim([round(p * s_bits(p), 3) for p in P2] == [0.521, 0.5, 0.464, 0.332, 0.332, 0.216] and close(H(P2), 2.366), 'problems feed: six terms add to 2.366', covers=[0.521, 0.216, 2.366])
q, mg = sorted(P2), []
while len(q) > 1:
    mg.append(round(q[0] + q[1], 10))
    q = sorted(q[2:] + [q[0] + q[1]])
lv.claim(mg == [0.15, 0.25, 0.45, 0.55, 1.0] and close(sum(mg), 2.4, 1e-9) and close(sum(p * l for p, l in zip(P2, L2s)), 2.4, 1e-9), 'problems: merges 0.15 + 0.25 + 0.45 + 0.55 + 1 = 2.4, the feed code\'s own average', covers=mg + [2.4])
lv.claim(400_000 * 3.1 == 1_240_000 and 1_240_000 / 8 == 155_000 and 160_000 * 8 == 1_280_000 and 1_280_000 / 400_000 == 3.2 and 160_000 / 400_000 == 0.4 and 160 - 155 == 5, 'problems log: 1,240,000 bits = 155,000 bytes; zlib 160,000 bytes = 1,280,000 bits = 3.2 a character; 0.4 byte each; 5 thousand bytes', covers=[400_000, 3.1, 1_240_000, 155_000, 160_000, 1_280_000, 3.2, 0.4, 160, 155, 8])


lv.check_wrongs()
lv.report()
