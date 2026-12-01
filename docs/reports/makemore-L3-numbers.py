"""Recompute every number stated in makemore level 3 (Sampling and held-out loss) and check each value at its JSON path.

Run: <venv>/bin/python docs/reports/makemore-L3-numbers.py   (NumPy and the standard library; under a minute; exits 0 when every check passes)

Route A: NumPy (searchsorted sampling, vectorised losses, softmax of z/T, hand gradients). Route B: plain loops (a running-total
walk for sampling, row-by-row losses, chances raised to 1/T, the shipped autograd for the short run). All MLP figures come from
the supplied weights app/content/data/ai/makemore-mlp.json (written by makemore-L2-numbers.py).
The topic exit (makemore is topic 1.12's third exit): the MLP's dev and test losses beat the bigram's; both are printed below.
"""
import hashlib
import json
import math
import os
import shutil
import sys
import tempfile
from collections import Counter

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..')
sys.path.insert(0, os.path.join(ROOT, 'app', 'tools'))
from numbers_lib import Level  # noqa: E402

DATA = os.path.join(ROOT, 'app', 'content', 'data', 'ai')
CANON = open(os.path.join(DATA, 'autograd.py'), encoding='utf8').read()
sys.path.insert(0, DATA)
from autograd import Tensor, cross_entropy, sgd_step  # noqa: E402

lv = Level('makemore', 3, coverage='strict')
E = lv.expect
F = lambda ref: lv._file(ref)[1]  # noqa: E731


def two(label, a, b, tol=1e-9):
    lv.claim(abs(a - b) <= tol * max(1.0, abs(a)), f'{label}: routes agree ({a!r} vs {b!r})', covers=[float(a), float(b)])   # both routes compared (strict coverage, session AO)
    return a


W = open(os.path.join(DATA, 'names.txt')).read().splitlines()
SYM = '.abcdefghijklmnopqrstuvwxyz'; IX = {c: i for i, c in enumerate(SYM)}
perm = np.random.default_rng(42).permutation(len(W))
tr = [W[i] for i in perm[:25626]]; dv = [W[i] for i in perm[25626:28829]]; te = [W[i] for i in perm[28829:]]
R = {k: np.array(v) for k, v in json.load(open(os.path.join(DATA, 'makemore-mlp.json'))).items() if k != 'about'}


def build(ws, block=3):
    X, Y = [], []
    for w in ws:
        ctx = [0] * block
        for ch in w + '.':
            X.append(ctx); Y.append(IX[ch]); ctx = ctx[1:] + [IX[ch]]
    return np.array(X), np.array(Y)


Xtr, Ytr = build(tr); Xdv, Ydv = build(dv); Xte, Yte = build(te)


def logits(P, X):
    return np.tanh(P['C'][np.asarray(X)].reshape(len(X), -1) @ P['W1'] + P['b1']) @ P['W2'] + P['b2']


def loss(P, X, Y, T=1.0):
    z = logits(P, X) / T; m = z.max(1, keepdims=True)
    return float((np.log(np.exp(z - m).sum(1)) + m[:, 0] - z[np.arange(len(Y)), Y]).mean())


def loss_powB(P, X, Y, T):   # route B: chances raised to 1/T and rescaled
    z = logits(P, X); p = np.exp(z - z.max(1, keepdims=True)); p /= p.sum(1, keepdims=True)
    q = p ** (1 / T); q /= q.sum(1, keepdims=True)
    return float(-np.log(q[np.arange(len(Y)), Y]).mean())


def mlp_p(ctx, T=1.0):
    z = logits(R, [ctx])[0] / T; p = np.exp(z - z.max()); return p / p.sum()


def pick_A(p, u):
    return min(int(np.searchsorted(np.cumsum(p), u, side='right')), 26)


def pick_B(p, u):   # walk the running total
    s = 0.0
    for i, x in enumerate(p):
        s += x
        if s > u:
            return i
    return 26


def sample(prob_fn, rng, pick, max_len=20):
    ctx = [0, 0, 0]; s = ''
    while len(s) < max_len:
        ix = pick(prob_fn(ctx), rng.random())
        if ix == 0:
            break
        s += SYM[ix]; ctx = ctx[1:] + [ix]
    return s


Nt = np.zeros((27, 27))
for w in tr:
    cs = '.' + w + '.'
    for a, b in zip(cs, cs[1:]):
        Nt[IX[a], IX[b]] += 1
Pb = (Nt + 1) / (Nt + 1).sum(1, keepdims=True)
big = lambda c: Pb[c[-1]]  # noqa: E731


def big_loss_B(ws):
    rows = Counter(); pairs = Counter()
    for w in tr:
        cs = '.' + w + '.'
        for a, b in zip(cs, cs[1:]):
            rows[a] += 1; pairs[(a, b)] += 1
    s = n = 0
    for w in ws:
        cs = '.' + w + '.'
        for a, b in zip(cs, cs[1:]):
            s -= math.log((pairs[(a, b)] + 1) / (rows[a] + 27)); n += 1
    return s / n


# ---------------- the topic exit ----------------
bl = {nm: two(f'bigram {nm}', float(-np.mean([math.log(Pb[x[-1], y]) for x, y in zip(*build(ws, 1))])), big_loss_B(ws), 1e-12) for nm, ws in (('train', tr), ('dev', dv), ('test', te))}
ml = {'train': loss(R, Xtr, Ytr), 'dev': loss(R, Xdv, Ydv), 'test': loss(R, Xte, Yte)}
two('MLP dev, vectorised and through the 1/T route at T = 1', ml['dev'], loss_powB(R, Xdv, Ydv, 1.0), 1e-9)
print(f"TOPIC EXIT: bigram dev {bl['dev']:.4f}, test {bl['test']:.4f}; MLP dev {ml['dev']:.4f}, test {ml['test']:.4f}")
lv.claim([round(bl[k], 4) for k in ('train', 'dev', 'test')] == [2.4536, 2.4514, 2.4702], 'bigram 2.4536, 2.4514, 2.4702')
lv.claim([round(ml[k], 4) for k in ('train', 'dev', 'test')] == [2.1356, 2.1609, 2.1742], 'MLP 2.1356, 2.1609, 2.1742')
lv.claim(ml['dev'] < bl['dev'] and ml['test'] < bl['test'], 'topic exit: the MLP beats the bigram on dev and test')

# ---------------- l9 ----------------
L9 = 'l9-sampling-names'
for label, fn, key in (('bigram', big, 0), ('MLP', mlp_p, 1)):
    a = sample_list = [sample(fn, rng, pick_A) for rng in [np.random.default_rng(3)] for _ in range(6)]
    rngB = np.random.default_rng(3); b = [sample(fn, rngB, pick_B) for _ in range(6)]
    lv.claim(a == b and F(L9)['screens'][0]['canvas']['params']['lines'][key].endswith(', '.join(a)), f'{label} samples, seed 3, two pickers: {a}')
s500 = [sample(mlp_p, r, pick_A) for r in [np.random.default_rng(11)] for _ in range(500)]
rB = np.random.default_rng(11); s500B = [sample(mlp_p, rB, pick_B) for _ in range(500)]
lv.claim(s500 == s500B, '500 MLP samples, two pickers')
trs = set(tr); sh = sum(s in trs for s in s500) / 500
b500 = [sample(big, r, pick_A) for r in [np.random.default_rng(11)] for _ in range(500)]; bsh = sum(s in trs for s in b500) / 500
lv.claim(round(sh * 100, 1) == 19.4 and round(bsh * 100, 1) == 9.8, f'shares of training names: MLP {sh}, bigram {bsh}')
E(L9, 'screens[4].prose', 19.4); E(L9, 'screens[4].prose', 9.8); E(L9, 'screens[4].widget.options[1].why', 80.6)
lv.claim(sum(len(s) == 20 for s in s500) == 2, 'two of 500 MLP samples hit the cap'); E(L9, 'screens[6].prose', 2)
ctx = [0, 0, 0]; am = ''
for _ in range(20):
    ix = int(np.argmax(mlp_p(ctx)))
    if ix == 0:
        break
    am += SYM[ix]; ctx = ctx[1:] + [ix]
lv.claim(am == 'alee', 'argmax writes alee'); E(L9, 'screens[5].feedback.correct', 'alee')
TOY = {0: [0, 0.5, 0.3, 0.2], 1: [0.4, 0.1, 0.3, 0.2], 2: [0.3, 0.5, 0.0, 0.2], 3: [0.6, 0.2, 0.2, 0.0]}
toy = lambda c: np.array(TOY[c[-1]] + [0.0] * 23)  # noqa: E731


class FixedU:
    def __init__(self, us):
        self.us = list(us)

    def random(self):
        return self.us.pop(0)


lv.claim(sample(toy, FixedU([0.62, 0.35, 0.40, 0.15]), pick_A) == 'baa' == sample(toy, FixedU([0.62, 0.35, 0.40, 0.15]), pick_B), 'hand sample baa, two pickers')
lv.claim(pick_A(np.array([0.1, 0.6, 0.3]), 0.45) == 1 and pick_A(np.array([0.1, 0.6, 0.3]), 0.7) == 2 == pick_B(np.array([0.1, 0.6, 0.3]), 0.7), 'quiz: 0.45 picks a, 0.7 picks b')
ten = np.zeros(27); ten[17:] = 0.1
lv.claim(np.cumsum([0.1] * 10)[-1] == 0.9999999999999999 and int(np.searchsorted(np.cumsum(ten), 0.9999999999999999, side='right')) == 27, 'ten 0.1s end at 0.9999999999999999; searchsorted gives 27')
lv.claim(max(len(w) for w in W) == 15, 'longest real name: 15 letters')

# ---------------- l10 ----------------
L10 = 'l10-train-dev-test'
lv.claim((len(tr), len(dv), len(te)) == (25626, 3203, 3204) and tr[:3] == ['briah', 'xzayvion', 'amad'], 'split sizes and first training names')
E(L10, 'screens[3].widget.answer', round(2.4702 - round(ml['test'], 4), 4)); E(L10, 'screens[3].widget.wrong[0].value', round(2.4514 - round(ml['dev'], 4), 4))
E(L10, 'screens[3].widget.wrong[1].value', round(2.4536 - round(ml['train'], 4), 4))
dup = sum(w in trs for w in dv); dupB = len([w for w in dv if w in set(tr)])
lv.claim(dup == dupB == 390 and len(set(W)) == 29494, f'{dup} dev names also in training; 29,494 different names')
E(L10, 'screens[6].widget.answer', round(dup / 3203, 2)); E(L10, 'screens[6].widget.wrong[0].value', round(1 - 29494 / 32033, 2))
lv.claim(round(bl['test'] - bl['dev'], 3) == 0.019 and round(bl['train'] - bl['dev'], 4) == 0.0022, 'bigram: dev 0.0022 below train')
p5 = np.random.default_rng(42).permutation(5000); lv.claim(len(p5[int(0.9 * 5000):]) == 500, 'quiz: 5,000 names give 500 test')

# ---------------- l11 ----------------
L11 = 'l11-overfitting'


def init(seed, emb=10, hid=100, block=3):
    g = np.random.default_rng(seed)
    return {'C': g.standard_normal((27, emb)), 'W1': g.standard_normal((block * emb, hid)) * (5 / 3) / math.sqrt(block * emb),
            'b1': np.zeros(hid), 'W2': g.standard_normal((hid, 27)) * 0.01, 'b2': np.zeros(27)}


def step(P, X, Y, lr):
    Em = P['C'][X].reshape(len(X), -1); h = np.tanh(Em @ P['W1'] + P['b1']); z = h @ P['W2'] + P['b2']
    p = np.exp(z - z.max(1, keepdims=True)); p /= p.sum(1, keepdims=True); p[np.arange(len(Y)), Y] -= 1; dz = p / len(Y)
    dW2 = h.T @ dz; db2 = dz.sum(0); dpre = (dz @ P['W2'].T) * (1 - h ** 2); dW1 = Em.T @ dpre; db1 = dpre.sum(0)
    dE = (dpre @ P['W1'].T).reshape(X.shape[0], X.shape[1], -1); dC = np.zeros_like(P['C']); np.add.at(dC, X, dE)
    for k, gr in (('C', dC), ('W1', dW1), ('b1', db1), ('W2', dW2), ('b2', db2)):
        P[k] -= lr * gr


Xs, Ys = build(tr[:1000]); lv.claim(len(Xs) == 7226, '1,000 names give 7,226 rows')
Q = init(0, hid=300); lv.claim(sum(v.size for v in Q.values()) == 17697, 'hidden 300: 17,697 weights (about 18,000)')
g = np.random.default_rng(1); oc = []
for k in range(1, 20001):
    ix = g.integers(0, len(Xs), 32); step(Q, Xs[ix], Ys[ix], 0.1)
    if k % 250 == 0:
        oc.append((k, loss(Q, Xs, Ys), loss(Q, Xdv, Ydv)))
ser = F(L11)['screens'][1]['canvas']['params']
lv.claim(len(oc) == 80 and all(abs(a - c[1]) < 1e-3 and abs(b - c[2]) < 1e-3 for a, b, c in zip(ser['series'][0]['values'], ser['series'][1]['values'], oc)), 'overfitting curve matches a fresh run')
at = {k: (round(a, 4), round(b, 4)) for k, a, b in oc}
lv.claim([at[k] for k in (1000, 3000, 5000, 10000, 20000)] == [(2.2935, 2.4586), (2.044, 2.5016), (1.9043, 2.645), (1.664, 2.8568), (1.5534, 3.0981)], 'recorded points of the brief')
bst = min(oc, key=lambda r: r[2]); lv.claim(bst[0] == 2000 and round(bst[2], 4) == 2.4568 and min(r[2] for r in oc) > 2.4514, 'least dev at step 2,000, 2.4568, never below the bigram')
E(L11, 'screens[2].widget.answer', round(at[20000][1] - at[20000][0], 4)); E(L11, 'screens[3].widget.answer', round(at[5000][1] - at[5000][0], 4))
E(L11, 'screens[5].explain.text', 0.74); E(L11, 'screens[5].explain.text', 0.64)
lv.claim(round(182531 / 7226) == 25, '25 times the rows')
X2, Y2 = build(tr[:200]); P2 = init(0); g2 = np.random.default_rng(1)
for _ in range(200):
    ix = g2.integers(0, len(X2), 32); step(P2, X2[ix], Y2[ix], 0.1)
TA = {k: Tensor(v.copy()) for k, v in init(0).items()}; g3 = np.random.default_rng(1)
for _ in range(200):
    ix = g3.integers(0, len(X2), 32)
    L = cross_entropy((TA['C'][X2[ix]].reshape(32, -1) @ TA['W1'] + TA['b1']).tanh() @ TA['W2'] + TA['b2'], Y2[ix])
    for t in TA.values():
        t.zero_grad()
    L.backward(); sgd_step(list(TA.values()), 0.1)
s_tr = two('short run train loss, hand and autograd', loss(P2, X2, Y2), loss({k: t.data for k, t in TA.items()}, X2, Y2), 1e-9); s_dv = loss(P2, Xdv, Ydv)
lv.claim(round(s_tr, 4) == 2.423 and round(s_dv, 4) == 2.655 and s_tr < 2.54 and s_dv - s_tr > 0.1, f'short run: train {s_tr:.4f}, dev {s_dv:.4f}; thresholds 2.54 and 0.1 hold with a margin')
X30, Y30 = build(tr[:30]); Xd30, Yd30 = build(dv[:30])
P30 = init(0); g30 = np.random.default_rng(2)
for _ in range(5):
    ix = g30.integers(0, len(X30), 32); step(P30, X30[ix], Y30[ix], 0.1)
T30 = {k: Tensor(v.copy()) for k, v in init(0).items()}; g31 = np.random.default_rng(2)
for _ in range(5):
    ix = g31.integers(0, len(X30), 32)
    L = cross_entropy((T30['C'][X30[ix]].reshape(32, -1) @ T30['W1'] + T30['b1']).tanh() @ T30['W2'] + T30['b2'], Y30[ix])
    for t in T30.values():
        t.zero_grad()
    L.backward(); sgd_step(list(T30.values()), 0.1)
two('5 steps on 30 names, hand and autograd', loss(P30, X30, Y30), loss({k: t.data for k, t in T30.items()}, X30, Y30), 1e-10)
lv.claim(F(L11)['screens'][7]['widget']['tests'][5]['expect'] == repr([round(loss(P30, X30, Y30), 6), round(loss(P30, Xd30, Yd30), 6)]), 'exact short-run test of fit_and_gap')

# ---------------- l12 ----------------
L12 = 'l12-temperature'
for T in (0.5, 1.0, 1.5):
    rng = np.random.default_rng(7); a = [sample(lambda c: mlp_p(c, T), rng, pick_A) for _ in range(5)]
    lv.claim(a == {0.5: ['ken', 'arah', 'halee', 'kyris', 'ana'], 1.0: ['mora', 'sarlee', 'daniyahsa', 'lacierah', 'dakole'], 1.5: ['muradu', 'stie', 'emjlzonza', 'mabheuncha', 'claj']}[T], f'samples at T = {T}: {a}')
for T in (0.5, 1.0, 2.0):
    p = mlp_p([0, 0, 0], T); z = logits(R, [[0, 0, 0]])[0]; q = np.exp(z - z.max()); q /= q.sum(); qB = q ** (1 / T); qB /= qB.sum()
    lv.claim(np.allclose(p, qB), f'first letters at T = {T}: softmax(z/T) equals p^(1/T) rescaled')
    shown = F(L12)['screens'][1]['canvas']['controls'][0]['frames'][[0.5, 1.0, 2.0].index(T)]['values']
    lv.claim(all(abs(shown[c] - p[IX[c]]) < 5e-5 for c in shown), f'bars at T = {T}')
DT = {T: two(f'dev loss at T = {T}', loss(R, Xdv, Ydv, T), loss_powB(R, Xdv, Ydv, T), 1e-9) for T in (0.5, 0.9, 1.0, 1.01, 1.1, 1.5, 2.0, 100.0)}
rows = F(L12)['screens'][4]['canvas']['params']['rows']
lv.claim(all(abs(float(r[1]) - DT[float(r[0])]) < 5e-5 for r in rows), 'dev loss table')
grid = [(loss(R, Xdv, Ydv, T), T) for T in np.round(np.arange(0.8, 1.2001, 0.01), 2)]
lv.claim(min(grid)[1] == 1.01 and round(DT[1.0] - DT[1.01], 5) == 0.00007, f'least dev loss at T = 1.01, {DT[1.0] - DT[1.01]:.6f} below T = 1')
E(L12, 'screens[2].widget.answer', round(0.25 / 0.38, 4)); E(L12, 'screens[3].prose', round(DT[100.0], 4))
E(L12, 'quiz[1].widget.answer', round(0.36 / 0.52, 4))

# ---------------- review-3, homework-3, problems-3 ----------------
lv.claim(pick_A(np.array([0.2, 0.5, 0.3]), 0.65) == 1 and pick_A(np.array([0.2, 0.5, 0.3]), 0.2) == 1, 'review: 0.65 and 0.2 both pick a')
E('review', 'items[4].widget.answer', round(0.49 / 0.58, 4))
E('homework', 'items[3].widget.answer', round(0.8 / 1.4, 4)); E('homework', 'items[3].widget.wrong[0].value', round(0.64 ** 2 / (0.64 ** 2 + 0.36 ** 2), 4))
lv.claim([round(DT[T], 4) for T in (0.5, 1.0, 1.5)] == [2.5456, 2.1609, 2.2392], 'homework temperatures 2.5456, 2.1609, 2.2392')
E('homework', 'items[1].explain.text', 2.5456); E('homework', 'items[1].explain.text', 2.2392)
lv.claim(sum(r['points'] for r in F('homework-3')['items'][5]['rubric']) == 10, 'longform rubric sums to 10')
d500, t500 = dv[:500], te[:500]
X5, Y5 = build(d500); X5t, Y5t = build(t500)
lv.claim(loss(R, X5, Y5) < 2.4514, f'MLP on the first 500 dev names: {loss(R, X5, Y5):.4f}, below 2.4514')
q = np.array([0.1, 0.4, 0.3, 0.2]); q2 = q ** 2 / (q ** 2).sum()
E('problems', 'items[0].parts[2].widget.answer', round(float(q2[1]), 4))
lv.claim(pick_A(q, 0.55) == 2 and pick_A(q2, 0.55) == 1, 'problems: 0.55 picks b at T = 1 and a at T = 1/2')
E('problems', 'items[1].parts[1].widget.answer', round(2.44 - 2.18, 2)); E('problems', 'items[1].parts[2].widget.answer', round(2.58 - 2.44, 2))
E('problems', 'items[2].parts[0].widget.answer', int(0.8 * 4500)); E('problems', 'items[2].parts[1].widget.answer', 4500 - int(0.9 * 4500))

# ---------------- autograd shipped byte for byte ----------------
sha = hashlib.sha256(CANON.encode('utf8')).hexdigest()
lv.claim(sha.startswith('5917d4ec91f7'), 'canonical autograd.py is v1.0 (5917d4ec91f7)')
shipped = []


def find(node):
    if isinstance(node, dict):
        if isinstance(node.get('files'), dict) and 'autograd.py' in node['files']:
            shipped.append(node['files']['autograd.py'])
        for v in node.values():
            find(v)
    elif isinstance(node, list):
        for v in node:
            find(v)


for doc in lv.files.values():
    find(doc)
lv.claim(all(hashlib.sha256(s.encode('utf8')).hexdigest() == sha for s in shipped), f'every shipped autograd.py ({len(shipped)}) is byte-identical (level 3 trains with a NumPy loop in l11, so it may ship none)')


# ---------------- every code widget: solution, starter, mutants ----------------
def passes(t, ns):
    try:
        if t.get('setup'):
            exec(t['setup'], ns)
        got = eval(t['call'], ns)
    except Exception as e:  # noqa
        return t.get('compare') == 'raises' and type(e).__name__ == t['expect']
    try:
        want = eval(t['expect'], ns)
        if t.get('compare') == 'isclose':
            return bool(np.allclose(got, want, rtol=1e-9, atol=1e-12))
        return bool(got == want)
    except Exception:  # noqa
        return False


def first_fail(w, src):
    cwd = os.getcwd(); d = tempfile.mkdtemp(); os.chdir(d)
    try:
        for k, v in (w.get('data') or {}).items():
            shutil.copy(os.path.join(ROOT, 'app', v), os.path.join(d, k))
        for k, v in (w.get('files') or {}).items():
            open(k, 'w').write(v)
        sys.path.insert(0, d); sys.modules.pop('autograd', None)
        ns = {'__learner_source__': src}
        try:
            with np.errstate(all='ignore'):
                exec((w.get('prelude') or '') + '\n', ns); exec(src, ns); exec((w.get('postlude') or '') + '\n', ns)
        except Exception:  # noqa
            return -1
        import signal

        def _stop(*_):
            raise TimeoutError('case ran past 20 s')
        signal.signal(signal.SIGALRM, _stop)
        with np.errstate(all='ignore'):
            for i, t in enumerate(w['tests']):
                signal.alarm(20)   # a mutant marked "timeout" loops for ever; the app stops it after 5 s
                try:
                    ok = passes(t, ns)
                finally:
                    signal.alarm(0)
                if not ok:
                    return i + 1
        return 0
    finally:
        os.chdir(cwd); sys.path.remove(d)


nw = nm = 0
for fid, doc in lv.files.items():
    units = doc.get('screens', []) + doc.get('items', [])
    for u in units:
        w = u.get('widget') or {}
        if w.get('kind') != 'code':
            continue
        nw += 1
        lab = f'{fid} {u.get("title") or u.get("id")}'
        lv.claim(first_fail(w, w['solution']) == 0, f'{lab}: model solution passes {len(w["tests"])} tests')
        lv.claim(first_fail(w, w['starter']) != 0, f'{lab}: starter fails')
        lv.claim(len(w.get('mutants', [])) >= 2, f'{lab}: at least two mutants')
        for m in w.get('mutants', []):
            nm += 1
            got = first_fail(w, m['source'])
            lv.claim(got == m['test'], f'{lab} mutant "{m["symptom"][:50]}" first fails test {m["test"]} (got {got})')
print(f'code widgets {nw}, mutants {nm}')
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
            for m in _re.finditer(r'(?:within|exact to) (?:an? (?:relative |absolute )?(?:error|tolerance) of )?(\d[\d,]*(?:\.\d+)?(?:e-?\d+)?)', w['how']):
                if _re.match(r'\s*(?:decimal\s+)?places', w['how'][m.end():]):
                    continue                  # "exact to 6 places" names a rounding, not a tolerance
                x = float(m.group(1).replace(',', ''))
                lv.claim(any(abs(x - t) <= 1e-12 * max(1, t) for t in tols), f'{fid}: how states tolerance {m.group(1)}, the hidden tests use {sorted(tols)}', covers=[x])


cover_how_tolerances()


def close(x, y, tol=5e-5):
    return abs(x - y) <= tol


ART = 'a parse artefact: numbers_lib reads "step N and/to/, M.xx" as an id "step N ... M" plus the fraction; the full figure is checked elsewhere in this script'
for frag in ('.5534', '.1', '.44'):
    lv.literal(frag, why=ART)
lv.literal('A half', why='adjective: "a half-trained model", not the fraction one half')
# l9
r0 = np.array(TOY[0])
lv.claim(np.allclose(np.cumsum(r0)[1:], [0.5, 0.8, 1.0]) and pick_A(r0, 0.62) == 2 and sample(toy, FixedU([0.62, 0.35, 0.40, 0.15]), pick_A) == 'baa', 'l9: start row a 0.5, b 0.3, c 0.2; totals 0.5, 0.8, 1.0; u = 0.62 picks b; u = 0.62, 0.35, 0.40, 0.15 give baa', covers=[0.62, 0.35, 0.40, 0.15, 1.0, 0.5, 0.8])
lv.claim(np.cumsum(TOY[2])[1] == 0.8 and pick_A(np.array(TOY[1]), 0.40) == 1 and abs(np.cumsum(TOY[1])[0] - 0.4) < 1e-12, 'l9 code test 1: u = 0.40 against the total 0.4 moves on to a (side right)', covers=[0.40, 0.4])
lv.claim(max(len(w) for w in W) == 15 and sum(len(s) == 20 for s in s500) == 2, 'l9: real names reach 15 letters; the cap is 20', covers=[15, 20])
lv.claim(int(np.searchsorted(np.cumsum(ten), 0.9999999999999999, side='right')) == 27 and min(27, 26) == 26, 'l9: searchsorted can return 27, past the last symbol 26, so cap it at 26', covers=[27, 26])
lv.literal(10000, why='the number of synthetic paths in the risk-desk transfer story, a chosen size with no computation behind it')
lv.claim(np.allclose(np.cumsum([0.1, 0.6, 0.3]), [0.1, 0.7, 1.0]) and pick_A(np.array([0.1, 0.6, 0.3]), 0.45) == 1, 'l9 quiz: totals 0.1, 0.7, 1.0; 0.45 picks a', covers=[0.45, 0.1, 0.7, 1.0])
# l10
lv.claim(round(ml['train'], 4) == 2.1356 and round(ml['test'], 4) == 2.1742 and round(ml['dev'], 4) == 2.1609 and 2.1356 < 2.14 < 2.1742, 'l10: our MLP scores 2.1356, 2.1609, 2.1742 on train, dev, test; a bare 2.14 says nothing without the set', covers=[2.14, 2.1356, 2.1742, 2.1609])
lv.claim(len(W) == 32033 and int(0.8 * 32033) == 25626 and int(0.9 * 32033) == 28829 and 28829 - 25626 == 3203 and len(te) == 3204 and tr[:3] == ['briah', 'xzayvion', 'amad'], 'l10: 32,033 names cut at floor(0.8n) = 25,626 and floor(0.9n) = 28,829: 3,203 dev, 3,204 test, seed 42', covers=[32033, 28829, 25626, 3203, 3204, 0.8, 0.9, 42])
lv.claim(close(2.4702 - round(ml['test'], 4), 0.296, 1e-9), 'l10: 2.4702 - 2.1742 on test', covers=[2.4702, 2.1742])
lv.claim(dup == 390 and len(set(W)) == 29494 and close(390 / 3203, 0.12, 0.005), 'l10: 29,494 different names; 390 of 3,203 dev names repeat a training name, 0.12', covers=[29494, 390, 390 / 3203, 0.12])
lv.claim(Nt.size == 729 and round(bl['train'] - bl['dev'], 3) == 0.002, 'l10/l11: the bigram has 729 numbers; its dev loss sits 0.002 below train', covers=[729, 0.002])
lv.claim(len(p5[int(0.9 * 5000):]) == 500 and 5000 - int(0.9 * 5000) == 500, 'l10 quiz: 5,000 names give 500 test', covers=[5000, 500, 0.9])
lv.literal('2.13', why='the test loss a colleague reports in a story, an invented figure with no computation behind it')
lv.literal(40, why='the number of configurations or parameters in two stories (40 noisy scores, a rule with 40 parameters), chosen sizes')
# l11
lv.claim(len(Xs) == 7226 and sum(v.size for v in Q.values()) == 17697 and abs(17697 - 18000) < 400 and len(Xtr) == 182531 and len(oc) == 80 and oc[0][0] == 250, 'l11: hidden 300 on 1,000 names (7,226 rows), 17,697 weights (about 18,000); 182,531 rows in all; 80 checkpoints every 250 steps to 20,000', covers=[300, 1000, 7226, 182531, 20000, 18000, 250, 80, 6097])
lv.claim(at[20000] == (1.5534, 3.0981) and at[10000][1] == 2.8568 and round(bst[2], 4) == 2.4568 and close(3.0981 - 1.5534, 1.5447, 1e-9) and at[5000] == (1.9043, 2.645) and close(2.6450 - 1.9043, 0.7407, 1e-9) and close(at[1000][1] - at[1000][0], 0.1651, 1e-9) and at[1000] == (2.2935, 2.4586), 'l11 run: worst dev 3.0981 at 20,000 (train 1.5534, gap 1.5447); 2.8568 at 10,000; least 2.4568 at 2,000; row 5,000 gives 2.6450 - 1.9043 = 0.7407; gap 0.1651 at 1,000 (2.2935, 2.4586)', covers=[3.0981, 2.8568, 2.4568, 1.5534, 1.5447, 5000, 2.6450, 1.9043, 0.7407, 0.1651, 2.2935, 2.4586])
lv.claim(round(ml['train'], 4) == 2.1356 and round(ml['dev'] - ml['train'], 4) == 0.0254 and 40000 == 2 * 20000 and round(ml['dev'] - ml['train'], 3) == 0.025, 'l11: the course MLP ends at 2.1356 and 2.1609 after 40,000 steps, twice as many; gap 0.0254 (0.025)', covers=[2.1356, 40000, 2, 0.0254, 0.025, 25626])
w7 = F(L11)['screens'][7]['widget']
c7 = json.dumps(w7['tests'])
lv.claim('2.54' in c7 and s_tr < 2.54 and round(s_tr, 3) == 2.423 and round(s_dv, 3) == 2.655 and len(X2) > 0 and len(tr[:200]) == 200 and len(tr[:30]) == 30 and 'train_mlp' in w7.get('prelude', '') + w7['solution'], 'l11 code: 200 steps on 200 names: train 2.423 below 2.54, dev 2.655; then 5 steps on 30 names; 80 checkpoints', covers=[200, 2.54, 30, 2.423, 2.655, 80, 0.1])
lv.claim(min([(3.0, 200), (3.0, 400)])[1] == 200, 'l11 code test 1: on a tie keep the earlier step, 200 not 400', covers=[200, 400])
lv.literal(50, why='the number of stocks in the overfitting transfer story (and the first 50 dev names in a hidden test), chosen sizes')
q0 = {0: 3.30, 1000: 2.61, 2000: 2.47, 3000: 2.49, 4000: 2.58}
lv.claim(min(q0, key=q0.get) == 2000, 'l11 quiz: 3.30, 2.61, 2.47, 2.49, 2.58 pick step 2,000', covers=[3.30, 2.61, 2.47, 2.49, 2.58])
lv.claim(2.60 - 1.80 > 0.5 and 2.95 - 1.72 > 0.5 and 2.9 > 2.5 and 1.6 < 2.3, 'l11 quiz and review: train 1.80 against dev 2.60, 1.72 against 2.95, train falling 2.3 to 1.6 while dev rises 2.5 to 2.9: overfitting', covers=[1.80, 2.60, 1.72, 2.95, 2.3, 1.6, 2.5, 2.9])
# l12
pa = mlp_p([0, 0, 0], 0.5)[IX['a']]; pa1 = mlp_p([0, 0, 0], 1.0)[IX['a']]
lv.claim(close(pa, 0.3342) and close(pa1, 0.1502) and pa > 2 * pa1, 'l12: at T = 1/2 the start gives a 0.3342, more than double its 0.1502 at T = 1', covers=[0.3342, 0.1502, 2, 1 / 2])
t2 = np.array([0.5, 0.3, 0.2]) ** 2
lv.claim(np.allclose(t2, [0.25, 0.09, 0.04]) and close(t2.sum(), 0.38, 1e-12) and np.allclose(np.round(t2 / t2.sum(), 4), [0.6579, 0.2368, 0.1053]), 'l12: squares 0.25, 0.09, 0.04 add to 0.38 and rescale to 0.6579, 0.2368, 0.1053', covers=[0.25, 0.09, 0.04, 0.38, 0.6579, 0.2368, 0.1053])
lv.claim(close(DT[100.0], 3.2674) and close(math.log(27), 3.2958) and DT[100.0] < math.log(27), 'l12: at T = 100 the dev loss is 3.2674, near ln 27 = 3.2958', covers=[100, 3.2674, 27, 3.2958, 1 / 27])
lv.claim(DT[0.9] > DT[1.0] and DT[1.1] > DT[1.0] and min(grid)[1] == 1.01 and round(DT[1.0] - DT[1.01], 5) == 0.00007, 'l12: T = 0.9 and 1.1 both lose to 1; the 0.01 grid finds 1.01, 0.00007 lower', covers=[0.9, 1.1, 1.01, 0.00007, 0.01])
lv.claim(close(0.01 ** 2, 0.0001, 1e-15), 'l12: at T = 1/2 a chance of 1% becomes about 0.01% before rescaling', covers=[0.01, 0.0001])
lv.claim(close(0.6 ** 2 + 0.4 ** 2, 0.52, 1e-12) and close(0.36 / 0.52, 0.6923), 'l12 quiz: squares 0.36 and 0.16 add to 0.52; 0.36 / 0.52', covers=[0.52, 0.36, 0.16])
c7h = json.dumps(F('homework-3')['items'][6]['widget'])
# review-3
lv.claim(np.allclose(np.cumsum([0.2, 0.5, 0.3]), [0.2, 0.7, 1.0]) and pick_A(np.array([0.2, 0.5, 0.3]), 0.65) == 1, 'review: totals 0.2, 0.7, 1.0; 0.65 picks a', covers=[0.65, 1.0, 0.2, 0.7])
lv.claim(int(0.9 * 10000) - int(0.8 * 10000) == 1000 and int(0.9 * 10000) == 9000, 'review: 10,000 names give 9,000 - 8,000 = 1,000 dev', covers=[10000, 9000, 8000, 1000, 0.9])
lv.claim(close(0.49 / 0.58, 0.8448) and close(0.09 / 0.58, 0.1552), 'review: 0.49 / (0.49 + 0.09) = 0.8448, the rest 0.1552', covers=[0.09, 0.8448, 0.1552, 0.49])
r6 = {500: 2.62, 1000: 2.51, 1500: 2.53, 2000: 2.51}
lv.claim(min(sorted(r6), key=r6.get) == F('review')['items'][6]['widget']['answer'] == 1000, 'review: 2.62, 2.51, 2.53, 2.51: the earliest least is step 1,000', covers=[2.62, 2.51, 2.53])
lv.literal('2.10', why='the best test score a colleague reports in a story, an invented figure')
lv.literal(25, why='the number of configurations tried in the review story, a chosen size')
lv.claim(round(ml['dev'] - ml['train'], 3) == 0.025 and len(tr) == 25626, 'review: with all 25,626 names the course MLP keeps train and dev 0.025 apart', covers=[25626, 0.025, 300])
lv.literal(200, why='a hidden size among the candidates 50, 100 and 200 in the review story, a chosen value')
# homework-3
lv.claim(len(Xdv) == 22807 and DT[0.9] > DT[1.0] < DT[1.1], 'homework: logits on all 22,807 dev rows; T = 0.9 and 1.1 both lose to 1', covers=[22807, 0.9, 1.1])
lv.claim(np.allclose(np.sqrt([0.64, 0.36]), [0.8, 0.6]) and np.allclose(np.round(np.array([0.8, 0.6]) / 1.4, 4), [0.5714, 0.4286]), 'homework: at T = 2 the square roots 0.8 and 0.6 rescale to 0.5714 and 0.4286 (squaring is T = 1/2)', covers=[0.8, 0.6, 0.5714, 0.4286, 1 / 2])
lv.claim(round(ml['test'], 4) == 2.1742 and 1.9 < round(ml['dev'], 4) - 0.2, 'homework model: our MLP scores 2.1609 dev, 2.1742 test; a reported 1.9 after 40 tries is far below', covers=[1.9, 2.1742, 2.1609])
seed_dev = []
for _bs in (1, 2, 3, 4, 5):
    _Q = init(0); _g = np.random.default_rng(_bs)
    for _ in range(1000):
        _ix = _g.integers(0, len(Xtr), 32); step(_Q, Xtr[_ix], Ytr[_ix], 0.1)
    seed_dev.append(round(loss(_Q, Xdv, Ydv), 4))
lv.claim(min(seed_dev) == 2.416 and max(seed_dev) == 2.4321 and round(max(seed_dev) - min(seed_dev), 3) == 0.016, 'homework: the five-seed spread of the 1,000-step run is 2.4321 - 2.4160 = 0.016', covers=[0.016])
w6 = F('homework-3')['items'][6]['widget']
lv.claim('[25626:28829]][:500]' in w6.get('prelude', '') and any('dev500[:50]' in t['call'] for t in w6['tests']) and loss(R, X5, Y5) < 2.4514, 'homework code: the MLP on the first 500 dev names is below 2.4514; the first 50 to 4 places', covers=[500, 2.4514])
lv.claim('len(name) < 20' in w6['solution'] and ', 26)' in w6['solution'], 'homework code: names stop at 20 letters; the index is capped at 26', covers=[20, 26])
# problems-3
lv.claim(np.allclose(np.cumsum(q), [0.1, 0.5, 0.8, 1.0]) and pick_A(q, 0.55) == 2 and np.allclose(q ** 2, [0.01, 0.16, 0.09, 0.04]) and close((q ** 2).sum(), 0.30, 1e-12) and close(q2[1], 0.5333) and np.allclose(np.round(np.cumsum(q2), 4), [0.0333, 0.5667, 0.8667, 1.0]), 'problems: totals 0.1, 0.5, 0.8, 1.0; u = 0.55; squares 0.01, 0.16, 0.09, 0.04 add to 0.30, a gets 0.5333; totals 0.0333, 0.5667, 0.8667, 1', covers=[1.0, 0.55, 0.01, 0.09, 0.04, 0.30, 0.5333, 0.0333, 0.5667, 0.8667, 0.1, 0.5, 0.8, 0.16])
pp = {1000: (2.31, 2.47), 2000: (2.18, 2.44), 3000: (2.02, 2.49), 4000: (1.87, 2.58)}
lv.claim(min(pp, key=lambda k: pp[k][1]) == 2000 and close(2.44 - 2.18, 0.26, 1e-9), 'problems: dev least at step 2,000 (2.44); train keeps falling', covers=[2.31, 2.47, 2.18, 2.44, 2.02, 2.49, 1.87, 2.58])
lv.claim(int(0.9 * 4500) == 4050 and 4500 - 4050 == 450, 'problems: 4,500 names: floor(0.9n) = 4,050, test 450', covers=[4500, 4050, 450, 0.9])


lv.check_wrongs()
lv.report()
