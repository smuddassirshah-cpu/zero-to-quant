"""Recompute every number stated in the AI drills pack 2 (eight `mi-` drills and the set session mi-sixty-2).

Run through the CI runner (from app/): node tools/run-number-scripts.mjs --python <venv>/bin/python --only ai-drills-2
Direct: ZQ_NUMBERS_STRICT=1 <venv>/bin/python docs/reports/ai-drills-2-numbers.py

Two routes per figure. Route A is each drill's model solution (NumPy), whose output the drill's `expect` holds. Route B is written
here and shares no code with it: pure-Python loops over lists for Adam, batch norm, dropout, top-k and TD(0); scipy.signal.correlate2d
for the cross-correlation; scipy.special.rel_entr for KL; collections.Counter with a sort for the BPE merge. Every hidden test's
`expect` must equal route B, the model solution must pass every test, the starter and every planted program must fail one, and the
near miss must fail exactly one. Each number a `why`, `note`, `brief`, `hint` or constraint line states is recomputed or tied to the
call, prelude or constraint object it restates. Coverage is strict.
"""
import ast
import inspect
import json
import math
import os
import re
import sys
import warnings
from collections import Counter

import numpy as np
from scipy.signal import correlate2d
from scipy.special import rel_entr

warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.join(HERE, '..', '..', 'app')
sys.path.insert(0, os.path.join(APP, 'tools'))
from numbers_lib import Level, ZQ_LIB  # noqa: E402

IDS = ['mi-adam-update', 'mi-batchnorm-train', 'mi-inverted-dropout', 'mi-conv-valid', 'mi-bpe-one-merge', 'mi-kl-rows',
       'mi-top-k-sample-probs', 'mi-td-zero']
DR = {i: json.load(open(os.path.join(APP, 'content', 'drills', i + '.json'), encoding='utf8')) for i in IDS}
SESSION = json.load(open(os.path.join(APP, 'content', 'drills', 'sessions', 'mi-sixty-2.json'), encoding='utf8'))
INDEX = json.load(open(os.path.join(APP, 'content', 'drills', 'index.json'), encoding='utf8'))


def view(d):
    """The strings a drill page shows, under numbers_lib's text keys, so strict coverage reads every one of them."""
    return {'title': d['name'], 'prose': d['brief'], 'explain': d['definition'], 'hint': d['hint'], 'how': d['how'], 'returns': d['returns'],
            'notes': [{'text': n} for n in d['notes']] + [{'text': c} for c in d['constraints'] if isinstance(c, str)],
            'examples_': [{'note': e['note']} for e in d['examples']], 'tests_': [{'title': t['name'], 'why': t['why']} for t in d['tests']]}


class Drills(Level):
    """numbers_lib's Level pointed at the eight drill files (one view each), coverage strict."""

    def __init__(self):
        self.course, self.n, self.results, self.coverage = 'ml-int', 0, [], 'strict'
        self.files = {i: view(DR[i]) for i in IDS}
        self.files['mi-sixty-2'] = {'title': SESSION['name'], 'prose': SESSION['brief']}


lv = Drills()
C = lv.claim


# ------------------------------------------------------------------ running a program as the drill page does
def flat(x):
    return x.tolist() if hasattr(x, 'tolist') and not isinstance(x, (int, float, complex, str)) else x


def close(x, y):
    x, y = flat(x), flat(y)
    if isinstance(x, (list, tuple)) or isinstance(y, (list, tuple)):
        return isinstance(x, (list, tuple)) and isinstance(y, (list, tuple)) and len(x) == len(y) and all(close(p, q) for p, q in zip(x, y))
    if isinstance(x, str) and not isinstance(y, str):
        return False
    try:
        if x != x and y != y:
            return True
    except Exception:
        pass
    try:
        return math.isclose(float(x), float(y), rel_tol=1e-9, abs_tol=1e-12)
    except Exception:
        return x == y


def same(x, y):
    x, y = flat(x), flat(y)
    if isinstance(x, (list, tuple)) or isinstance(y, (list, tuple)):
        return isinstance(x, (list, tuple)) and isinstance(y, (list, tuple)) and len(x) == len(y) and all(same(p, q) for p, q in zip(x, y))
    return bool(x == y)


def judge(got, exp, cmp):
    return close(got, exp) if cmp == 'isclose' else same(got, exp)


def failing(d, src):
    """1-based indices of the hidden tests `src` fails (learner code first, then the drill's prelude, as on the drill page)."""
    out = []
    for i, t in enumerate(d['tests']):
        ns = {'__learner_source__': src}
        try:
            exec(ZQ_LIB, ns)
            with np.errstate(all='ignore'):
                exec(src, ns)
                exec(d.get('prelude') or '', ns)
                ok = judge(eval(t['call'], ns), eval(t['expect'], ns), t['compare'])
        except Exception:
            ok = False
        if not ok:
            out.append(i + 1)
    return out


def expect_of(d, kind, i):
    ns = {'np': np}
    return eval(d[kind][i]['expect'], ns)


def call_nums(d, kind, i):
    """Every number literal in a test's or example's call (its inputs)."""
    vals = []
    for n in ast.walk(ast.parse(d[kind][i]['call'], mode='eval')):
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)) and not isinstance(n.value, bool):
            vals.append(float(n.value))
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.USub) and isinstance(n.operand, ast.Constant) and isinstance(n.operand.value, (int, float)):
            vals.append(-float(n.operand.value))
    return vals


def call_args(d, kind, i):
    """The literal positional and keyword arguments of the outermost call to the drill's function."""
    tree = ast.parse(d[kind][i]['call'], mode='eval')
    for n in ast.walk(tree):
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == d['fn']:
            pos = [ast.literal_eval(a) if not (isinstance(a, ast.Call)) else None for a in n.args]
            kw = {k.arg: ast.literal_eval(k.value) for k in n.keywords}
            return pos, kw
    raise KeyError(d[kind][i]['call'])


def said(d, kind, i, key):
    return d[kind][i][key]


def stated_nums(text):
    return [float(x.replace('−', '-').replace(',', '')) for x in re.findall(r'[−-]?\d[\d,]*\.?\d*(?:e-?\d+)?', text)]


def restates_inputs(did, kind, i, key):
    """Each number the line states that is also an input of its own call: the line restates the givens of a checked test."""
    d = DR[did]
    ins = call_nums(d, kind, i)
    shown = stated_nums(d[kind][i][key])
    hits = [v for v in shown if any(abs(v - x) <= 1e-12 * max(1, abs(x)) for x in ins)]
    if hits:
        C(all(any(abs(v - x) <= 1e-12 * max(1, abs(x)) for x in ins) for v in hits), f'{did} {kind}[{i}] restates inputs {hits} of its own call', covers=hits)


def model_fn(did):
    ns = {}
    exec(DR[did]['solution'], ns)
    return ns[DR[did]['fn']]


def default(did, name):
    return inspect.signature(model_fn(did)).parameters[name].default


def bound(did, arg, key, side):
    """A bound from the drill's machine-readable constraint object for `arg`."""
    for c in DR[did]['constraints']:
        if isinstance(c, dict) and c.get('arg') == arg:
            return c[key][side]
    raise KeyError(arg)


def nums_in(b):
    """Every finite number in a nested result (lists, tuples, arrays), booleans and None left out."""
    b = flat(b)
    if isinstance(b, (list, tuple)):
        return [x for e in b for x in nums_in(e)]
    if isinstance(b, (int, float)) and not isinstance(b, bool) and math.isfinite(b):
        return [float(b)]
    return []


def agree(did, i, b, covers=()):
    d = DR[did]
    e = expect_of(d, 'tests', i)
    ok = judge(b, e, d['tests'][i]['compare'])
    vals = nums_in(b)
    C(ok, f'{did} test {i + 1} "{d["tests"][i]["name"]}": route B agrees with expect', covers=vals + [round(v, 4) for v in vals] + list(covers))
    restates_inputs(did, 'tests', i, 'why')
    return b


def agree_ex(did, i, b, covers=()):
    d = DR[did]
    e = expect_of(d, 'examples', i)
    vals = nums_in(b)
    C(judge(b, e, d['examples'][i]['compare']), f'{did} example {i + 1}: route B agrees', covers=vals + list(covers))
    restates_inputs(did, 'examples', i, 'note')


# ------------------------------------------------------------------ program checks (all drills)
for did, d in DR.items():
    nt = len(d['tests'])
    C(failing(d, d['solution']) == [], f'{did}: model solution passes all {nt} tests')
    C(failing(d, d['starter']) != [], f'{did}: starter fails')
    C(8 <= nt <= 12 and len(d['examples']) == 2 and d['how'].startswith(f'Submit runs {nt} hidden tests'), f'{did}: 8 to 12 tests, two examples, the how line counts {nt}',
      covers=[nt])
    C(len(d['planted']) >= 2 and sum(1 for p in d['planted'] if p.get('nearMiss')) == 1, f'{did}: two or more planted, exactly one near miss')
    for p in d['planted']:
        f = failing(d, p['code'])
        if p.get('nearMiss'):
            C(len(f) == 1, f'{did}: near miss fails exactly one test (fails {f})')
        else:
            C(f != [], f'{did}: planted "{p["slip"][:50]}" fails tests {f}')
    for i, e in enumerate(d['examples']):
        ns = {}
        exec(d['solution'], ns)
        exec(d.get('prelude') or '', ns)
        with np.errstate(all='ignore'):
            C(judge(eval(e['call'], ns), eval(e['expect'], ns), e['compare']), f'{did}: example {i + 1} holds for the model solution')
    C(2 <= d['difficulty'] <= 4 and 600 <= d['pace'] <= 1200 and d['pattern'] == 'ml-from-scratch' and d['course'] == 'ml-int' and d['skills'] == ['mi-code'],
      f'{did}: difficulty 2 to 4, pace 10 to 20 minutes, ml-from-scratch, ml-int, mi-code')
    row = [r for r in INDEX if r['id'] == did]
    C(len(row) == 1 and row[0]['name'] == d['name'] and row[0]['difficulty'] == d['difficulty'], f'{did}: one index row matching the file')
    for c in d['constraints']:
        if isinstance(c, dict):
            nums = [x for k in ('len', 'range') for x in (c.get(k) or []) if x is not None]
            of = c.get('of') if isinstance(c.get('of'), dict) else {}
            nums += [x for k in ('len', 'range') for x in (of.get(k) or []) if x is not None]
            C(all(isinstance(x, (int, float)) for x in nums), f'{did}: constraint {c["arg"]} bounds {nums}', covers=nums)

# the set session: two drills of the pack, paces leaving time to check inside the clock
pz = [DR[x]['pace'] for x in SESSION['drills']]
C(len(SESSION['drills']) == 2 and all(x in DR for x in SESSION['drills']) and sum(pz) / 60 + 20 <= SESSION['minutes'],
  f'mi-sixty-2: two pack drills, paces {pz[0] // 60} and {pz[1] // 60} minutes leave {SESSION["minutes"] - sum(pz) // 60} of {SESSION["minutes"]}',
  covers=[SESSION['minutes'], pz[0] // 60, pz[1] // 60])
lv.literal('2', why='the set number in the session name "set 2"')

lv.literal('10^-9', why="the drill page's isclose relative tolerance, stated in each how line (js/engine/widgets/code.js)")
C(all('isclose' in t['compare'] or t['compare'] == 'equal' for d in DR.values() for t in d['tests']), 'every test compares isclose (1e-9 relative) or equal')
lv.literal('5', why="the drill page's per-test time limit in seconds (AUTHORING section 5)")

# ------------------------------------------------------------------ 1. Adam, route B: per coordinate in floats
A = 'mi-adam-update'
B1, B2, EPS = default(A, 'beta1'), default(A, 'beta2'), default(A, 'eps')


def adam_b(theta, grad, m, v, t, lr, beta1=B1, beta2=B2, eps=EPS):
    th2, m2, v2 = [], [], []
    for th, g, mm, vv in zip(theta, grad, m, v):
        mm = beta1 * mm + (1 - beta1) * g
        vv = beta2 * vv + (1 - beta2) * g ** 2
        step = lr * (mm / (1 - beta1 ** t)) / (math.sqrt(vv / (1 - beta2 ** t)) + eps)
        th2.append(th - step)
        m2.append(mm)
        v2.append(vv)
    return th2, m2, v2


def adam_call(i, kind='tests'):
    pos, kw = call_args(DR[A], kind, i)
    return adam_b(*pos, **kw), pos, kw


(r, pos, _) = adam_call(0)
agree(A, 0, r[0])
moved = [abs(a - b) for a, b, g in zip(pos[0], r[0], pos[1]) if g != 0]
C(all(abs(x - pos[5]) < 1e-6 for x in moved) and r[0][2] == pos[0][2], f'Adam test 1: each moving coordinate steps by the rate {pos[5]}; the zero gradient stays put', covers=[pos[5]])
(r, pos, _) = adam_call(1)
agree(A, 1, r[0])
C(r[0] == pos[0] and r[1] == [0.0, 0.0], 'Adam test 2: m and v stay 0 and the step is 0, not nan', covers=[r[1][0]])
(r, pos, _) = adam_call(2)
agree(A, 2, r[0])
c1, c2 = 1 - B1 ** pos[4], 1 - B2 ** pos[4]
C(round(c1, 3) == 0.271 and round(c2, 3) == 0.003, f'Adam test 3: corrections at step {pos[4]} are {c1:.3f} and {c2:.6f}', covers=[round(c1, 3), round(c2, 3), pos[4]])
(r, pos, _) = adam_call(3)
agree(A, 3, r[0])
cm, cv = 1 - B1 ** pos[4], 1 - B2 ** pos[4]
C(cm > 1 - 1e-12 and 1 / cv - 1 < 0.16 and 1 / cv - 1 > 0.15, f'Adam test 4: at step {pos[4]} m is divided by {cm:.12f} and v is raised by {100 * (1 / cv - 1):.1f}%, under 16%',
  covers=[pos[4], math.ceil(100 * (1 / cv - 1))])
# test 5: two steps on the bowl with gradient w, from the prelude's start
pre = DR[A]['prelude']
m0 = re.search(r'th, m, v = \[([-\d., ]+)\], \[([-\d., ]+)\], \[([-\d., ]+)\]', pre)
th0 = [float(x) for x in m0.group(1).split(',')]
lr5 = float(re.search(r'm, v, t, ([\d.]+)\)', pre).group(1))
th, mm, vv = th0, [0.0, 0.0], [0.0, 0.0]
for t in (1, 2):
    th, mm, vv = adam_b(th, th, mm, vv, t, lr5)
agree(A, 4, th, covers=th0 + [lr5])
C('gradient w' in DR[A]['tests'][4]['why'] and 'mi_adam_update(th, list(np.asarray(th' in pre, 'Adam test 5: the prelude feeds the parameters back as the gradient (the bowl w^2/2)')
(r, pos, _) = adam_call(5)
agree(A, 5, r[0])
step = pos[5] * pos[1][0] / (pos[1][0] + EPS)
C(abs(-step - r[0][0]) < 1e-15 and round(step, 4) == 0.0091, f'Adam test 6: 0.1 x 1e-9/(1e-9 + 1e-8) = {step:.6f}', covers=[pos[5], pos[1][0], EPS, round(step, 4)])
(r, pos, kw) = adam_call(6)
agree(A, 6, r[0])
C(abs((1 - kw['beta1'] ** pos[4]) - 0.75) < 1e-12 and abs((1 - kw['beta2'] ** pos[4]) - 0.4375) < 1e-12, 'Adam test 7: corrections 0.75 and 0.4375 at step 2',
  covers=[kw['beta1'], kw['beta2'], 1 - kw['beta1'] ** pos[4], 1 - kw['beta2'] ** pos[4]])
agree(A, 7, [[2, 3]] * 3)
agree(A, 8, True)
for i in (0, 1):
    (r, pos, _) = adam_call(i, 'examples')
    agree_ex(A, i, r[i])
C(abs((1 - B1) - 0.1) < 1e-12, 'Adam example 2: the raw first moment is (1 - beta1) = 0.1 times the gradient', covers=[1 - B1])
C(bound(A, 't', 'range', 1) == 10 ** 5, 'Adam constraint line: t up to 10^5', covers=[bound(A, 't', 'range', 1)])

# ------------------------------------------------------------------ 2. Batch norm, route B: column loops
N = 'mi-batchnorm-train'
MOM, BEPS = default(N, 'momentum'), default(N, 'eps')


def bn_b(x, gamma, beta, rm, rv, momentum=MOM, eps=BEPS):
    cols = list(zip(*x))
    mu = [sum(c) / len(c) for c in cols]
    var = [sum((a - u) ** 2 for a in c) / len(c) for c, u in zip(cols, mu)]
    out = [[g * (a - u) / math.sqrt(s + eps) + b for a, u, s, g, b in zip(row, mu, var, gamma, beta)] for row in x]
    return out, [(1 - momentum) * o + momentum * u for o, u in zip(rm, mu)], [(1 - momentum) * o + momentum * s for o, s in zip(rv, var)], mu, var


def bn_call(i, kind='tests'):
    pos, kw = call_args(DR[N], kind, i)
    return bn_b(*pos, **kw), pos, kw


(r, pos, _) = bn_call(0)
agree(N, 0, r[0])
C(r[3] == [4.0, 5.0] and abs(r[4][0] - 26 / 3) < 1e-12 and abs(r[4][1] - 7 / 6) < 1e-12, f'BN test 1: means {r[3]}, variances {r[4]} = 26/3 and 7/6',
  covers=r[3] + r[4])
(r, pos, _) = bn_call(1)
agree(N, 1, r[0])
(r, pos, _) = bn_call(2)
agree(N, 2, r[1], covers=[1 - MOM, MOM])
(r, pos, _) = bn_call(3)
agree(N, 3, r[2], covers=[round(x, 4) for x in r[2]])
(r, pos, _) = bn_call(4)
agree(N, 4, r[0])
C(all(abs(o[0] - pos[2][0]) < 1e-12 for o in r[0]), 'BN test 5: a constant feature outputs beta', covers=[pos[2][0]])
(r, pos, _) = bn_call(5)
agree(N, 5, r[0])
(r, pos, kw) = bn_call(6)
agree(N, 6, r[1])
C(r[1] == r[3], f'BN test 7: momentum 1 gives the batch means {r[3]}', covers=r[3])
agree(N, 7, [[5, 3], [3], [3]])
(r, pos, _) = bn_call(8)
agree(N, 8, r[0])
half = abs(pos[0][1][0] - pos[0][0][0]) / 2
C(abs(r[4][0] - 1e-6) < 1e-18 and abs(abs(r[0][0][0]) - half / math.sqrt(r[4][0] + BEPS)) < 1e-15 and round(abs(r[0][0][0]), 4) == 0.3015,
  'BN test 9: variance 1e-6, eps 1e-5, outputs 0.001/sqrt(1.1e-5) = 0.3015', covers=[r[4][0], BEPS, half, r[4][0] + BEPS, round(abs(r[0][0][0]), 4)])
xs = np.random.default_rng(3).normal(5.0, 2.0, size=(6, 4)).tolist()
o = bn_b(xs, [1.0] * 4, [0.0] * 4, [0.0] * 4, [1.0] * 4)[0]
cols = list(zip(*o))
agree(N, 9, all(abs(sum(c) / 6) < 1e-12 and abs(sum(a * a for a in c) / 6 - 1) < 1e-3 for c in cols))
for i in (0, 1):
    (r, pos, _) = bn_call(i, 'examples')
    agree_ex(N, i, [r[0], r[1]][i], covers=[round(r[0][0][0])] + [MOM])
C(bound(N, 'x', 'len', 1) == 64 and bound(N, 'gamma', 'len', 1) == 32, 'BN constraint line: 64 rows and 32 features', covers=[64, 32])

# ------------------------------------------------------------------ 3. Inverted dropout, route B: element loops


def drop_b(x, keep, p, train):
    def go(a, k):
        if isinstance(a, list):
            return [go(u, w) for u, w in zip(a, k)]
        return float(a) * k / (1 - p) if train else float(a)
    return go(x, keep)


D3 = 'mi-inverted-dropout'
for i in range(8):
    pos, _ = call_args(DR[D3], 'tests', i)
    r = drop_b(*pos)
    agree(D3, i, r, covers=[1 / (1 - pos[2])] if pos[3] else [])
pos, _ = call_args(DR[D3], 'tests', 0)
C(abs(1 / (1 - pos[2]) - 4 / 3) < 1e-12, 'dropout test 1: the scale at p = 0.25 is 4/3', covers=[1 / (1 - pos[2])])
pos, _ = call_args(DR[D3], 'tests', 3)
C(sum(pos[1]) / len(pos[1]) == 0.75 and 1 / (1 - pos[2]) == 2, 'dropout test 4: the mask keeps 3 of 4 (0.75) but the scale is 2', covers=[sum(pos[1]), len(pos[1]), 1 / (1 - pos[2])])
pos, _ = call_args(DR[D3], 'tests', 5)
C(abs((1 - pos[2]) - 0.9) < 1e-12, 'dropout test 6: survivors divided by 1 - 0.1 = 0.9', covers=[1 - pos[2]])
agree(D3, 8, [3, 5])
for i in (0, 1):
    pos, _ = call_args(DR[D3], 'examples', i)
    agree_ex(D3, i, drop_b(*pos), covers=[1 / (1 - pos[2])])
lv.literal('doubles', why='the scale 1/(1 - 0.5) = 2, checked in dropout test 4 and the first example')
C('0 \\le p < 1' in ''.join(c for c in DR[D3]['constraints'] if isinstance(c, str)) and bound(D3, 'p', 'range', 1) < 1, 'dropout: p below 1 in the line and the object',
  covers=[bound(D3, 'p', 'range', 0)])

# ------------------------------------------------------------------ 4. Strided valid cross-correlation, route B: scipy then subsample
V = 'mi-conv-valid'


def conv_b(img, k, stride=1):
    full = correlate2d(np.asarray(img, dtype=float), np.asarray(k, dtype=float), mode='valid')
    return full[::stride, ::stride].tolist()


for i in range(10):
    if i == 8:
        continue
    pos, kw = call_args(DR[V], 'tests', i)
    agree(V, i, conv_b(*pos, **kw))
agree(V, 8, [(10 - 3) // 2 + 1, (8 - 3) // 2 + 1])
sh = [len(range(0, n - k + 1, 2)) for n, k in ((10, 3), (8, 3))]
C(sh == [4, 3] and 'np.ones((10, 8)), np.ones((3, 3)), 2' in DR[V]['tests'][8]['call'], 'conv shape test: (10 - 3) // 2 + 1 = 4 and (8 - 3) // 2 + 1 = 3, counted as window starts',
  covers=sh + [10, 3, 2, 1, 8, 7, 5])
pos, _ = call_args(DR[V], 'tests', 1)
win, kk = np.asarray(pos[0])[:2, :2], np.asarray(pos[1])
prods, flipped = (win * kk).ravel().tolist(), (win * kk[::-1, ::-1]).ravel().tolist()
C(sum(prods) == 27 and prods == [0, 2, 9, 16] and sum(flipped) == 13 and flipped == [0, 3, 6, 4], f'conv test 2: products {prods} sum 27; flipped {flipped} sum 13',
  covers=prods + flipped + [sum(prods), sum(flipped)])
pos, kw = call_args(DR[V], 'tests', 3)
rows = list(range(0, len(pos[0]) - 3 + 1, pos[2]))
cols = list(range(0, len(pos[0][0]) - 3 + 1, pos[2]))
C(rows == [0, 2, 4] and rows[-1] + 3 == len(pos[0]) and len(cols) == 2, f'conv test 4: row starts {rows} (the last window ends on row {len(pos[0]) - 1}), {len(cols)} columns',
  covers=rows + [len(rows), len(cols)])
pos, _ = call_args(DR[V], 'tests', 4)
pr = (np.asarray(pos[0]) * np.asarray(pos[1])).ravel().tolist()
C([x for x in pr if x] == [1, -2, 6, 6] and sum(pr) == 11, 'conv test 5: 1 - 2 + 6 + 6 = 11', covers=[x for x in pr if x] + [sum(pr)])
pos, _ = call_args(DR[V], 'tests', 2)
C(conv_b(*pos) != conv_b(pos[0], np.asarray(pos[1])[::-1, ::-1], pos[2]), 'conv test 3: the kernel is not symmetric, so a flipped kernel gives a different map')
C(list(range(0, 6 - 3 + 1, pos[2])) == [0, 2], 'conv test 3: starts 0 and 2, a 2 by 2 map', covers=[0, 2])
pos, _ = call_args(DR[V], 'tests', 6)
C(np.shape(conv_b(*pos)) == (3, 3) and np.shape(pos[0]) == (4, 5) and np.shape(pos[1]) == (2, 3), 'conv test 7: a 2 by 3 kernel on 4 by 5 gives 3 by 3',
  covers=list(np.shape(pos[0])) + list(np.shape(pos[1])) + [3])
pos, kw = call_args(DR[V], 'tests', 7)
C(list(range(0, len(pos[0]) - 1 + 1, pos[2])) == [0, 3] and list(range(0, len(pos[0][0]) - 2 + 1, pos[2])) == [0, 3], 'conv test 8: starts 0 and 3 on both axes', covers=[0, 3])
for i in (0, 1):
    pos, kw = call_args(DR[V], 'examples', i)
    agree_ex(V, i, conv_b(*pos, **kw), covers=[pos[2]] if len(pos) > 2 else [])

# ------------------------------------------------------------------ 5. One BPE merge, route B: Counter, a sort, and a merge by recursion
P = 'mi-bpe-one-merge'


def bpe_b(ids, new_id):
    c = Counter(tuple(ids[i:i + 2]) for i in range(len(ids) - 1))
    if not c:
        return None, list(ids)
    (pair, n), = sorted(c.items(), key=lambda kv: (-kv[1], kv[0]))[:1]
    if n < 2:
        return None, list(ids)

    def merge(rest):
        if len(rest) < 2:
            return list(rest)
        if tuple(rest[:2]) == pair:
            return [new_id] + merge(rest[2:])
        return [rest[0]] + merge(rest[1:])
    return pair, merge(list(ids))


def counts(ids):
    return Counter(tuple(ids[i:i + 2]) for i in range(len(ids) - 1))


for i in range(10):
    if i == 7:
        continue
    pos, _ = call_args(DR[P], 'tests', i) if i != 9 else ([list('banana'.encode('utf-8')), 256], {})
    r = bpe_b(*pos)
    agree(P, i, r, covers=[x for x in (r[0] or ())])
agree(P, 7, [1, 1, 2, 1, 1])
c1 = counts(call_args(DR[P], 'tests', 0)[0][0])
C(c1[(5, 6)] == 3 and max(c1.values()) == 3, 'BPE test 1: (5, 6) occurs 3 times', covers=[c1[(5, 6)], 5, 6])
c2 = counts(call_args(DR[P], 'tests', 1)[0][0])
C(c2[(9, 2)] == c2[(4, 1)] == 2 == max(c2.values()) and (4, 1) < (9, 2), 'BPE test 2: (9, 2) and (4, 1) tie at 2 (twice); (4, 1) is smaller', covers=[2, 9, 4, 1])
c3 = counts(call_args(DR[P], 'tests', 2)[0][0])
C(c3[(8, 8)] == 3 and c3[(1, 2)] == 2, 'BPE test 3: (8, 8) three times against twice for (1, 2)', covers=[3, 2, 8, 0, 1])
c9 = counts(call_args(DR[P], 'tests', 8)[0][0])
C(c9[(256, 257)] == c9[(257, 256)] == 2, 'BPE test 9: (256, 257) and (257, 256) tie at 2', covers=[256, 257, 2])
lv.literal('255', why='the largest byte value; ids above it are merged tokens (gpt l2)')
cb = counts(list('banana'.encode('utf-8')))
C(cb[(ord('a'), ord('n'))] == cb[(ord('n'), ord('a'))] == 2 and (ord('a'), ord('n')) == (97, 110), 'BPE test 10: a n and n a tie at 2; (97, 110) is smaller',
  covers=[ord('a'), ord('n'), 2])
c5 = counts(call_args(DR[P], 'tests', 4)[0][0])
C(max(c5.values()) == 1, 'BPE test 5: every pair occurs once, none twice', covers=[1, 2])
for i in (0, 1):
    pos, _ = call_args(DR[P], 'examples', i)
    r = bpe_b(*pos)
    agree_ex(P, i, r, covers=[max(counts(pos[0]).values()), pos[1]])
C(counts([7, 7, 7])[(7, 7)] == 2 and bpe_b([7, 7, 7], 99)[1].count(99) == 1, 'BPE note: 7 7 7 holds (7, 7) twice but the merge replaces it once', covers=[7, 2, 1])
C(bound(P, 'ids', 'len', 1) == 2000 and bound(P, 'ids', 'range', 1) == 100000, 'BPE constraint line: 2,000 ids up to 100,000', covers=[2000, 100000])

# ------------------------------------------------------------------ 6. KL rows, route B: scipy.special.rel_entr
K = 'mi-kl-rows'


def kl_b(P_, Q_):
    return rel_entr(np.asarray(P_, dtype=float), np.asarray(Q_, dtype=float)).sum(axis=1).tolist()


for i in range(11):
    if i in (5, 6, 7):
        continue
    pos, _ = call_args(DR[K], 'tests', i)
    agree(K, i, kl_b(*pos))
pos, _ = call_args(DR[K], 'tests', 0)
ratios = [p / q for p, q in zip(pos[0][0], pos[1][0])]
C([round(x, 4) for x in ratios] == [1.5, 0.75, 0.5] and round(kl_b(*pos)[0], 4) == 0.0877, 'KL test 1: 0.6 ln 1.5 + 0.3 ln 0.75 + 0.1 ln 0.5 = 0.0877', covers=ratios)
ab = [kl_b([[0.8, 0.2]], [[0.5, 0.5]])[0], kl_b([[0.5, 0.5]], [[0.8, 0.2]])[0]]
agree(K, 5, ab, covers=[0.8, 0.2, 0.5])
C('[[0.8, 0.2]], [[0.5, 0.5]]' in DR[K]['tests'][5]['call'], 'KL test 6 calls both orders of (0.8, 0.2) and (0.5, 0.5)')
agree(K, 6, [4])
rs = lambda s: np.random.default_rng(s).dirichlet(np.ones(4), size=5)
agree(K, 7, bool(min(kl_b(rs(5), rs(6))) >= 0))
pos, _ = call_args(DR[K], 'tests', 3)
C(math.isinf(kl_b(*pos)[0]) and pos[0][0][0] == 0.3 and pos[1][0][0] == 0, 'KL test 4: p = 0.3 against q = 0 is infinite', covers=[0.3, 0])
pos, _ = call_args(DR[K], 'tests', 9)
H = -sum(p * math.log(p) for p in pos[0][0])
C(abs(math.log(4) - H - kl_b(*pos)[0]) < 1e-12, 'KL test 10: ln 4 minus the entropy in nats', covers=[4, round(math.log(4) - H, 4)])
pos, _ = call_args(DR[K], 'tests', 10)
rk = kl_b(*pos)
C(math.isinf(rk[0]) and abs(rk[1] - (0.6 * math.log(1.2) + 0.4 * math.log(0.8))) < 1e-12 and round(rk[1], 4) == 0.0201, 'KL test 11: row 0 infinite, row 1 = 0.6 ln 1.2 + 0.4 ln 0.8 = 0.0201', covers=[0.6, 1.2, 0.4, 0.8, round(rk[1], 4), 0, 1])
for i in (0, 1):
    pos, _ = call_args(DR[K], 'examples', i)
    agree_ex(K, i, kl_b(*pos), covers=[p / q for p, q in zip(pos[0][0], pos[1][0])])
C(DR[K]['examples'][0]['note'].count('ln(2/3)') == 1 and abs(0.5 / 0.75 - 2 / 3) < 1e-15, 'KL example 1: 0.5/0.75 = 2/3', covers=[0.5 / 0.75])

# ------------------------------------------------------------------ 7. Temperature then top-k, route B: sort indices by (-z, i), math.exp


def topk_b(logits, temperature, k):
    n = len(logits)
    if temperature == 0:
        j = max(range(n), key=lambda i: (logits[i], -i))
        return [1.0 if i == j else 0.0 for i in range(n)]
    z = [x / temperature for x in logits]
    keep = set(sorted(range(n), key=lambda i: (-z[i], i))[:n if k is None else min(k, n)])
    top = max(z[i] for i in keep)
    w = [math.exp(z[i] - top) if i in keep else 0.0 for i in range(n)]
    s = sum(w)
    return [x / s for x in w]


T = 'mi-top-k-sample-probs'
for i in range(11):
    pos, _ = call_args(DR[T], 'tests', i) if i != 9 else ([[0.0, -math.inf, 1.0], 1.0, None], {})
    agree(T, i, topk_b(*pos))
pos, _ = call_args(DR[T], 'tests', 2)
C([x / pos[1] for x in pos[0]] == [2, 6, 1, 4], 'top-k test 3: dividing by 0.5 gives (2, 6, 1, 4)', covers=[x / pos[1] for x in pos[0]])
r2 = topk_b(*call_args(DR[T], 'tests', 1)[0])
C(abs(r2[1] - 1 / (1 + math.exp(-1))) < 1e-15, 'top-k test 2: 1/(1 + e^-1) = 0.7311', covers=[round(r2[1], 4), round(r2[3], 4), 1])
pos, _ = call_args(DR[T], 'tests', 6)
kept = sorted(range(5), key=lambda i: (-pos[0][i], i))[:pos[2]]
C(sorted(kept) == [0, 1, 2], 'top-k test 7: the tie at the cut keeps index 1 and drops index 3', covers=[1, 3, 2])
pos, _ = call_args(DR[T], 'tests', 10)
C(topk_b(*pos) == [0.0, 1.0, 0.0] and pos[0][1] == pos[0][2] and pos[1] == 0, 'top-k test 11: temperature 0 on a tie keeps the lower index, 1', covers=[1])
for i in (0, 1):
    pos, _ = call_args(DR[T], 'examples', i)
    agree_ex(T, i, topk_b(*pos))
C(bound(T, 'logits', 'len', 1) == 1000, 'top-k constraint line: 1,000 logits', covers=[1000])

# ------------------------------------------------------------------ 8. TD(0), route B: a dict and a reduce over the transitions
from functools import reduce  # noqa: E402


def td_b(values, transitions, alpha, gamma):
    def step(V, tr):
        s, r, s2, done = tr
        W = dict(V)
        W[s] = V[s] + alpha * ((r if done else r + gamma * V[s2]) - V[s])
        return W
    out = reduce(step, transitions, {i: float(x) for i, x in enumerate(values)})
    return [out[i] for i in range(len(values))]


Z = 'mi-td-zero'
for i in range(10):
    if i == 8:
        continue
    pos, _ = call_args(DR[Z], 'tests', i)
    agree(Z, i, td_b(*pos))
agree(Z, 8, [0.5, 0.5])


def td_err(i, j=0):
    (V, trs, alpha, gamma), _ = call_args(DR[Z], 'tests', i)
    s, r, s2, done = trs[j]
    tgt = r if done else r + gamma * V[s2]
    return tgt, tgt - V[s], alpha


tg, de, al = td_err(0)
C(round(de, 2) == 0.68, 'TD test 1: the TD error 1 + 0.9 x 0.2 - 0.5 = 0.68', covers=[de, al])
tg, de, al = td_err(1)
C(tg == 2.0 and abs(de - 1.4) < 1e-12, 'TD test 2: target 2 alone, error 1.4, V(1) = 0.95', covers=[tg, de, al])
tg, de, al = td_err(3)
C(abs(de + 1.4) < 1e-12, 'TD test 4: error -1.4 with gamma 0', covers=[de, al])
r5 = [td_b(*call_args(DR[Z], 'tests', 4)[0][:1], call_args(DR[Z], 'tests', 4)[0][1][:n], 0.5, 1.0)[0] for n in (1, 2)]
C(r5 == [1.5, 1.75], 'TD test 5: V(0) goes 1 to 1.5, then 1.75', covers=r5)
(V6, trs6, a6, g6), _ = call_args(DR[Z], 'tests', 5)
mid = td_b(V6, trs6[:1], a6, g6)
C(mid[1] == 5.0 and td_b(V6, trs6, a6, g6)[0] == 2.5, 'TD test 6: V(1) becomes 5 first, then V(0) = 2.5', covers=[mid[1], 2.5])
(V7, trs7, a7, g7), _ = call_args(DR[Z], 'tests', 6)
C(a7 == 0.1, 'TD test 7: alpha is a tenth', covers=[a7])
tg, de, al = td_err(7)
C(abs(tg - 1.3) < 1e-12, 'TD test 8: alpha 1 sets V(0) to the target 0.5 + 0.8 = 1.3', covers=[tg])
tg, de, al = td_err(9)
C(tg == 2.0 and de == 0, 'TD test 10: the self-loop target 1 + 0.5 x 2 = 2 equals V(0)', covers=[tg, 1, 0.5])
for i in (0, 1):
    pos, _ = call_args(DR[Z], 'examples', i)
    r = td_b(*pos)
    agree_ex(Z, i, r, covers=[r[0], pos[1][0][1]])
C(bound(Z, 'values', 'len', 1) == 100 and bound(Z, 'transitions', 'len', 1) == 1000, 'TD constraint line: 100 states and 1,000 transitions', covers=[100, 1000])
C(len(DR[Z]['tests'][4]['call'].split('(0, 0.0, 1, False)')) == 3, 'TD test 5 title: the same state twice (two transitions from state 0)', covers=[2])

lv.report()
