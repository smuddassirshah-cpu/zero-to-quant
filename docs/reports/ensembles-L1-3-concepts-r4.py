#!/usr/bin/env python3
"""Concept checks for ensembles L1 to L3, audit round 4 (blind).

Every check READS THE JSON: it loads the content file, pulls the string or value at its path and tests it
against a recomputation or a Monte Carlo run with fixed seeds. Nothing here hard-codes a sentence.
A check that fails because the content is wrong stays failing (it is then a finding).

Run from the repo root (about 8 minutes, one thread):
    OMP_NUM_THREADS=1 <venv python> docs/reports/ensembles-L1-3-concepts-r4.py
Prints one line per failure and one count line. Exit 0 when every check passes. At the blind commit 8 checks fail, all on content: findings 2, 3 and 4 of
docs/reviews/audit-ensembles-1-3-r4.md (one, one and six sites).

Sections: A decision trees (l1 to l4, review-1, homework-1, problems-1); B averaging (l5 to l8, review-2,
homework-2, problems-2); C boosting (l9 to l12, review-3, homework-3, problems-3); D how-line counts of every
code widget; E named mistakes replayed against the hidden tests (CPython copy of the page's first-failing-test
rule; the same mutants were also run under Pyodide with grade-all --code, see the audit file).
"""
import json, math, os, re, sys, warnings
import numpy as np

warnings.filterwarnings('ignore')
from sklearn.tree import DecisionTreeClassifier, DecisionTreeRegressor, export_text
from sklearn.ensemble import (BaggingClassifier, RandomForestClassifier, GradientBoostingRegressor,
                              GradientBoostingClassifier, HistGradientBoostingClassifier)
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import cross_val_score, TimeSeriesSplit, KFold
from sklearn.inspection import permutation_importance
from sklearn.metrics import mean_squared_error, log_loss, roc_auc_score

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CDIR = os.path.join(ROOT, 'app', 'content', 'courses', 'ensembles')
FILES = {}


def J(name):
    if name not in FILES:
        FILES[name] = json.load(open(os.path.join(CDIR, name + '.json')))
    return FILES[name]


def at(name, *path):
    o = J(name)
    for k in path:
        o = o[k]
    return o


def nums(s):
    """All numbers in a string, with unicode minus and thousands commas handled."""
    s = str(s).replace('−', '-').replace('{,}', '').replace('£', '')
    s = re.sub(r'(?<=\d),(?=\d{3}\b)', '', s)
    return [float(x) for x in re.findall(r'(?<![\w.])-?\d+(?:\.\d+)?', s)]


FAILS, N = [], 0


def check(cid, cond, detail=''):
    global N
    N += 1
    if not cond:
        FAILS.append(cid)
        print(f'FAIL {cid}: {detail}')


def has(name, path, *values, tol=None):
    """The string at path quotes each value (to the precision it is printed with)."""
    s = at(name, *path)
    got = nums(s)
    for v in values:
        t = tol if tol is not None else 0.5 * 10 ** (-max((len(str(g).split('.')[1]) if '.' in str(g) and not str(g).endswith('.0') else 0) for g in [v]))
        ok = any(abs(g - v) <= (tol if tol is not None else 1e-9) for g in got)
        check(f'{name}:{".".join(map(str, path))} quotes {v}', ok, f'numbers found {got[:14]}')


def close(a, b, tol):
    return abs(a - b) <= tol


def wrong_by_id(w):
    return {x['id']: x for x in w.get('wrong', [])}


def gini(c):
    n = sum(c)
    return 1 - sum((k / n) ** 2 for k in c) if n else 0.0


def ent(c):
    n = sum(c)
    return -sum(k / n * math.log2(k / n) for k in c if k) if n else 0.0


def sse(v):
    v = np.asarray(v, float)
    return float(((v - v.mean()) ** 2).sum()) if len(v) else 0.0


def ns_of(name, key, idx):
    """Namespace with the prelude of a code widget executed (the generators the lesson defines)."""
    ns = {}
    exec('import numpy as np\n' + at(name, key, idx, 'widget').get('prelude', ''), ns)
    return ns


# ============================== A. decision trees ==============================
l1, l2, l3, l4 = 'l1-yes-no-questions', 'l2-good-split', 'l3-memorising', 'l4-predicting-numbers'
A = ns_of(l1, 'screens', 9)
X12, y12, make_loans2 = np.array(A['X12']), np.array(A['y12']), A['make_loans']

# l1 screen 1: the loans the rule gets wrong, from the table itself
rows = at(l1, 'screens', 0, 'canvas', 'params', 'rows')
miss = sorted(f'r{i}' for i, r in enumerate(rows) if (float(r[1]) > 3) != (r[3] == 'Default'))
check('l1.s0 key = rows the rule misses', miss == sorted(at(l1, 'screens', 0, 'widget', 'answer')), miss)
# l1 screen 2: mistakes per candidate question; the key is the fewest
r2 = at(l1, 'screens', 1, 'canvas', 'params', 'rows')
mist = [sum(min(nums(side)) for side in r[1:]) for r in r2]
check('l1.s1 key = fewest mistakes', f'r{int(np.argmin(mist))}' in at(l1, 'screens', 1, 'widget', 'answer') and mist == [2, 5, 3, 3], mist)
check('l1.s1 step hint quotes the four totals', [n for n in nums(at(l1, 'screens', 1, 'hints', 2, 'text')) if n in (2, 5, 3)][:1] == [2.0])
# rows of the table equal the counts on the 12 loans
def side_counts(f, t, below):
    m = (X12[:, f] < t) if below else (X12[:, f] > t)
    return (int(y12[m].sum()), int((1 - y12[m]).sum()), int(y12[~m].sum()), int((1 - y12[~m]).sum()))
check('l1.s1 table rows match the 12 loans', [side_counts(0, 3, False), side_counts(1, 2.7, True), side_counts(0, 4.25, False), side_counts(1, 1.65, True)] == [tuple(int(v) for v in nums(r[1]) + nums(r[2])) for r in r2])
# l1: scikit-learn grows the hand tree; scale invariance; copies tie
t = DecisionTreeClassifier(max_depth=2, random_state=0).fit(X12, y12)
txt = export_text(t, feature_names=['leverage', 'cover'])
check('l1.s9 console tree is scikit-learn\'s', [l for l in txt.strip().split('\n')] == at(l1, 'screens', 9, 'canvas', 'params', 'lines')[4:], txt)
t100 = export_text(DecisionTreeClassifier(max_depth=2, random_state=0).fit(X12 * [100, 1], y12), feature_names=['leverage_pct', 'cover'])
check('l1.q-scale threshold 300.00 as quoted', 'leverage_pct <= 300.00' in t100 and 'leverage_pct <= 300.00' in at(l1, 'quiz', 1, 'explain', 'text'))
Xc = np.column_stack([X12[:, 0], X12[:, 0], X12[:, 1]])
picks = [int(DecisionTreeClassifier(max_depth=1, random_state=s).fit(Xc, y12).tree_.feature[0]) for s in range(40)]
q0 = at(l1, 'quiz', 0, 'explain', 'text')
check('l1.q-copies seed 0 picks the copy, other seeds the original, never cover', picks[0] == 1 and 0 in picks and 2 not in picks and '`lev_copy` here' in q0 and 'some other seeds pick `lev`' in q0, picks[:8])
# l1 screen 8/9 explain figures
def scan(x, y):
    y = list(y); wr = lambda L: len(L) - max(L.count(0), L.count(1)) if L else 0
    best = (None, wr(y)); vals = sorted(set(x))
    for a, b in zip(vals, vals[1:]):
        th = round((a + b) / 2, 6); m = wr([l for v, l in zip(x, y) if v <= th]) + wr([l for v, l in zip(x, y) if v > th])
        if m < best[1]: best = (th, m)
    return best
check('l1.s8 explain: 3.0 with 2 and 1.65 with 3', scan(list(X12[:, 0]), list(y12)) == (3.0, 2) and scan(list(X12[:, 1]), list(y12)) == (1.65, 3) and {3.0, 2.0, 1.65}.issubset(set(nums(at(l1, 'screens', 8, 'explain', 'text')))))
check('l1.s10 key refer', at(l1, 'screens', 10, 'widget', 'options', 0, 'correct') is True and 4.2 > 3.5 and 3.4 > 3.0)

# l2 numerics, each key and slip from the mistake its line names
w = at(l2, 'screens', 0, 'widget'); v = at(l2, 'screens', 0, 'canvas', 'state', 'values')
bl, br = (v['D']['bl'], v['R']['bl']), (v['D']['br'], v['R']['br'])
check('l2.s0 key', w['answer'] == min(bl) + min(br) and wrong_by_id(w)['twenty']['value'] == bl[1] and wrong_by_id(w)['zero']['value'] == min(br))
w = at(l2, 'screens', 1, 'widget'); al = (v['D']['al'], v['R']['al'])
check('l2.s1 key and slips', close(w['answer'], gini(al), 1e-9) and close(wrong_by_id(w)['nosq']['value'], 1 - .75 - .25, 1e-9) and close(wrong_by_id(w)['err']['value'], min(al) / sum(al), 1e-9) and close(wrong_by_id(w)['sumsq']['value'], 1 - gini(al), 1e-9))
w = at(l2, 'screens', 2, 'widget')
check('l2.s2 entropy at 0.2 and slips', close(w['answer'], ent([2, 8]), 5e-4) and close(wrong_by_id(w)['gini']['value'], gini([2, 8]), 1e-9) and wrong_by_id(w)['half']['value'] == ent([5, 5]))
tb = at(l2, 'screens', 3, 'widget', 'rows'); cell = lambda i: tb[i][2]['answer']
wA, wB = gini(al), (30 * gini(bl) + 10 * gini(br)) / 40
check('l2.s3 table', close(cell(3), wA, 1e-4) and close(cell(4), gini(bl), 1e-4) and cell(5) == 0 and close(cell(6), wB, 1e-4) and cell(7) == 'B')
has(l2, ['screens', 3, 'explain', 'text'], 0.125, 0.167)
check('l2.s3 gains', close(0.5 - wA, 0.125, 1e-9) and close(0.5 - wB, 0.1667, 1e-4))
wC = 39 / 40 * gini([19, 20])
check('l2.s4 C weighted 0.487, gain 0.013, naive 0.25', close(wC, 0.487, 5e-4) and close(0.5 - wC, 0.013, 5e-4) and close(gini([19, 20]) / 2, 0.25, 5e-4) and 0.487 in nums(at(l2, 'screens', 4, 'widget', 'options', 0, 'text')) and 0.013 in nums(at(l2, 'screens', 4, 'explain', 'text')))
w = at(l2, 'screens', 5, 'widget'); g5 = gini([30, 10]) - 22 / 40 * gini([12, 10])
check('l2.s5 key and slips', close(w['answer'], g5, 5e-5) and close(wrong_by_id(w)['unw']['value'], gini([30, 10]) - gini([12, 10]) / 2, 5e-4) and wrong_by_id(w)['zero']['value'] == 0)
w = at(l2, 'screens', 6, 'widget')
check('l2.s6 key, slips, ceilings', close(w['answer'], gini([10, 6, 4]), 1e-9) and close(wrong_by_id(w)['sumsq']['value'], 1 - gini([10, 6, 4]), 1e-9) and {0.667, 1.585}.issubset(set(nums(at(l2, 'screens', 6, 'explain', 'text')))) and close(math.log2(3), 1.585, 5e-4))
w = at(l2, 'screens', 7, 'widget'); hA = ent([15, 5]); igB = 1 - (30 * ent([10, 20]) + 10 * 0) / 40
check('l2.s7 key and slips', close(w['answer'], 1 - hA, 5e-4) and close(wrong_by_id(w)['sum']['value'], 2 - 2 * round(hA, 3), 5e-4) and close(wrong_by_id(w)['child']['value'], hA, 5e-4))
check('l2.s7 B information gain 0.311 quoted', close(igB, 0.311, 5e-4) and 0.311 in nums(at(l2, 'screens', 7, 'feedback', 'correct')) and 0.311 in nums(at(l2, 'screens', 7, 'explain', 'text')))
# the slip line for 0.378 quotes the computation it attributes to the learner; that computation gives the slip value
# (blind finding 1 read the words alone, 1 - 0.811 - 0.811; withdrawn after the overlap read: the line's own formula is 2 - 2 x 0.811)
fb = at(l2, 'screens', 7, 'feedback', 'byKey', 'sum'); mfb = re.search(r'not \$(\d) - (\d) \\times ([\d.]+)\$', fb)
check('l2.s7 byKey.sum quotes a computation that yields its slip value 0.378', bool(mfb) and close(int(mfb.group(1)) - int(mfb.group(2)) * float(mfb.group(3)), wrong_by_id(w)['sum']['value'], 5e-4) and close(2 * (1 - round(hA, 3)), wrong_by_id(w)['sum']['value'], 5e-4), fb)
# l2 s7 explain: Monte Carlo of the two empirical rates on the lesson's own loan generator
def gains_all(X, y):
    out = []; n = len(y); P = [n - y.sum(), y.sum()]
    for f in range(X.shape[1]):
        o = np.argsort(X[:, f], kind='stable'); xs = X[o, f]; c1 = np.cumsum(y[o])
        for i in range(n - 1):
            if xs[i] == xs[i + 1]: continue
            l = [i + 1 - c1[i], c1[i]]; r = [P[0] - l[0], P[1] - l[1]]
            out.append((gini(P) - ((i + 1) * gini(l) + (n - i - 1) * gini(r)) / n, ent(P) - ((i + 1) * ent(l) + (n - i - 1) * ent(r)) / n))
    return np.array(out)
rng = np.random.default_rng(20261201); agree = tot = 0; diff = []
for b in range(120):
    for n in (150, 200, 300):
        g = gains_all(*make_loans2(40000 + 3 * b + n, n))
        diff.append(int(np.argmax(g[:, 0]) != np.argmax(g[:, 1])))
        if n == 200:
            i, j = rng.integers(0, len(g), (2, 300)); k = (g[i, 0] != g[j, 0]) & (g[i, 1] != g[j, 1]) & (i != j)
            agree += int(((g[i, 0] > g[j, 0]) == (g[i, 1] > g[j, 1]))[k].sum()); tot += int(k.sum())
ex = at(l2, 'screens', 7, 'explain', 'text')
check('l2.s7 explain: pairs ranked alike about 97 in 100 (MC)', 97 in nums(ex) and 0.955 < agree / tot < 0.985, agree / tot)
check('l2.s7 explain: root split differs about one time in five (MC, 150 to 300 loans)', 'one time in five' in ex and 0.13 < np.mean(diff) < 0.27, np.mean(diff))
check('l2.q-criterion why quotes the same 97', 97 in nums(at(l2, 'quiz', 2, 'widget', 'options', 1, 'why')))
B40 = ns_of(l2, 'screens', 10)
Xa, ya = make_loans2(4, 40)
check('l2.s10 X40 is make_loans(4, 40)', np.allclose(Xa, B40['X40']) and list(ya) == B40['y40'])
for Xs, ys, ti in ((X12, y12, 0), (Xa, ya, 1)):
    tr = DecisionTreeClassifier(max_depth=1, random_state=0).fit(Xs, ys).tree_
    drop = tr.impurity[0] - (tr.weighted_n_node_samples[1] * tr.impurity[1] + tr.weighted_n_node_samples[2] * tr.impurity[2]) / tr.weighted_n_node_samples[0]
    exp = eval(at(l2, 'screens', 10, 'widget', 'tests', ti, 'expect'))
    check(f'l2.s10 test {ti + 1} equals scikit-learn\'s root', exp[0] == tr.feature[0] and close(exp[1], tr.threshold[0], 1e-4) and close(exp[2], drop, 1e-6), (exp, tr.feature[0], tr.threshold[0], drop))
te = DecisionTreeClassifier(max_depth=1, criterion='entropy', random_state=0).fit(X12, y12).tree_
dre = te.impurity[0] - (te.weighted_n_node_samples[1] * te.impurity[1] + te.weighted_n_node_samples[2] * te.impurity[2]) / 12
check('l2.s9 12-loan entropy gain is scikit-learn\'s drop', te.feature[0] == 0 and close(float(at(l2, 'screens', 9, 'widget', 'tests', 8, 'expect')), dre, 1e-6), dre)
w = at(l2, 'screens', 11, 'widget'); vv = at(l2, 'screens', 11, 'canvas', 'state', 'values')
L11, R11 = (vv['D']['l'], vv['R']['l']), (vv['D']['r'], vv['R']['r']); P11 = (vv['D']['p'], vv['R']['p'])
ch = (sum(L11) * gini(L11) + sum(R11) * gini(R11)) / sum(P11)
check('l2.s11 key and slips', close(w['answer'], gini(P11) - ch, 5e-5) and close(wrong_by_id(w)['child']['value'], ch, 5e-5) and close(wrong_by_id(w)['unw']['value'], gini(P11) - (gini(L11) + gini(R11)) / 2, 5e-5) and 47 in nums(at(l2, 'screens', 11, 'explain', 'text')) and close((gini(P11) - ch) / gini(P11), 0.47, 0.005))
q = at(l2, 'quiz', 0, 'widget'); wq = 0.5 * gini([8, 2]) + 0.5 * gini([1, 9])
check('l2.q-weighted', close(q['answer'], wq, 1e-9) and close(wrong_by_id(q)['parent']['value'], gini([9, 11]), 1e-9) and close(wrong_by_id(q)['gain']['value'], gini([9, 11]) - wq, 1e-9))
q = at(l2, 'quiz', 3, 'widget')
check('l2.q-three', close(q['answer'], gini([4, 4, 4]), 5e-5) and wrong_by_id(q)['half']['value'] == 0.5 and close(wrong_by_id(q)['third']['value'], 1 / 3, 5e-5))

# l3: every quoted model figure on the lesson's seed, then fresh seeds
X, y = make_loans2(3, 500); Xtr, ytr, Xte, yte = X[:300], y[:300], X[300:], y[300:]
tr_e, te_e = [], []
for d in list(range(1, 15)) + [None]:
    m = DecisionTreeClassifier(max_depth=d, random_state=0).fit(Xtr, ytr); tr_e.append(round(1 - m.score(Xtr, ytr), 4)); te_e.append(round(1 - m.score(Xte, yte), 4))
ser = at(l3, 'screens', 0, 'canvas', 'params', 'series')
check('l3.s0 curves are the fitted trees', tr_e == ser[0]['values'] and te_e == ser[1]['values'])
w = at(l3, 'screens', 0, 'widget')
check('l3.s0 key depth 2, slips 15 and 3', w['answer'] == int(np.argmin(te_e)) + 1 and wrong_by_id(w)['train']['value'] == int(np.argmin(tr_e)) + 1 and wrong_by_id(w)['three']['value'] == int(np.argsort(te_e)[1]) + 1)
check('l3.s5 test accuracy curve is 1 minus the error curve', np.allclose(at(l3, 'screens', 5, 'canvas', 'params', 'series', 0, 'values'), 1 - np.array(te_e)))
X120, y120 = Xtr[:120], ytr[:120]; acc120 = {}
for d in (1, 3, None):
    m = DecisionTreeClassifier(max_depth=d, random_state=0).fit(X120, y120); acc120[d] = (m.get_n_leaves(), m.score(X120, y120), m.score(Xte, yte))
w = at(l3, 'screens', 1, 'widget')
check('l3.s1 key 100%, slips 72.5% and 80%, leaves 2, 8, 32', w['answer'] == acc120[None][1] and close(wrong_by_id(w)['d1']['value'], acc120[1][1], 1e-9) and close(wrong_by_id(w)['d3']['value'], acc120[3][1], 1e-9) and at(l3, 'screens', 1, 'canvas', 'params', 'nl') == [acc120[1][0], acc120[3][0], acc120[None][0]])
check('l3.s1 explain: 32 rectangles, 71% on test = the repaid share', {32.0, 71.0}.issubset(set(nums(at(l3, 'screens', 1, 'explain', 'text')))) and close(acc120[None][2], 0.71, 1e-9) and close(1 - yte.mean(), 0.71, 1e-9))
m20 = DecisionTreeClassifier(min_samples_leaf=20, random_state=0).fit(Xtr, ytr); m151 = DecisionTreeClassifier(min_samples_leaf=151, random_state=0).fit(Xtr, ytr)
check('l3.s2 key 15, fitted 10 leaves, 77% against 66%', at(l3, 'screens', 2, 'widget', 'answer') == 300 // 20 and m20.get_n_leaves() == 10 and close(m20.score(Xte, yte), 0.77, 1e-9) and close(1 - te_e[-1], 0.66, 1e-9) and {10.0, 15.0, 77.0, 66.0}.issubset(set(nums(at(l3, 'screens', 2, 'explain', 'text')))))
check('l3.s3 key 1 leaf, 71%', at(l3, 'screens', 3, 'widget', 'answer') == m151.get_n_leaves() and close(m151.score(Xte, yte), 0.71, 1e-9) and 71 in nums(at(l3, 'screens', 3, 'explain', 'text')))
cvt = [round(cross_val_score(DecisionTreeClassifier(max_depth=d, random_state=0), Xtr, ytr, cv=5).mean(), 4) for d in (1, 2, 3, 4, 6, 8)]
check('l3.s6 CV table', cvt == [float(v) for v in at(l3, 'screens', 6, 'canvas', 'params', 'rows', 0)[1:]], cvt)
mot = ns_of(l3, 'screens', 6)['make_one_threshold']
Xo, yo = mot(2); cvo = [round(cross_val_score(DecisionTreeClassifier(max_depth=d, random_state=0), Xo, yo, cv=5).mean(), 3) for d in (1, 2, 3, 4, 6)]
check('l3.s6 explain 77.0, 80.5, 89.3, 89.0', {77.0, 80.5, 89.3, 89.0}.issubset(set(nums(at(l3, 'screens', 6, 'explain', 'text')))) and close(1 - te_e[2], 0.805, 1e-9) and cvo[:2] == [0.893, 0.89])
check('l3.q-depth1 figures 85.7, 89.3, 89.0, 87.0', cvo == [0.893, 0.89, 0.87, 0.86, 0.857] and 85.7 in nums(at(l3, 'quiz', 3, 'widget', 'options', 1, 'why')) and {89.3, 89.0, 87.0}.issubset(set(nums(at(l3, 'quiz', 3, 'explain', 'text')))))
path = DecisionTreeClassifier(random_state=0).cost_complexity_pruning_path(Xtr, ytr)
cons = at(l3, 'screens', 8, 'canvas', 'params', 'lines', 2)
check('l3.s8 console: 35 alphas and the last four', nums(cons) == [35.0] + [float(v) for v in path.ccp_alphas[-4:].round(4)] and len(path.ccp_alphas) == 35, cons)
mp = DecisionTreeClassifier(ccp_alpha=0.01, random_state=0).fit(Xtr, ytr)
check('l3.s8 explain: 5 leaves, 79.3%, 66% to 80.5%', mp.get_n_leaves() == 5 and close(mp.score(Xtr, ytr), 0.793, 5e-4) and close(mp.score(Xte, yte), 0.805, 1e-9) and {5.0, 79.3, 66.0, 80.5}.issubset(set(nums(at(l3, 'screens', 8, 'explain', 'text')))))
# prune rule 'at most alpha': a break-even alpha itself prunes its branch
a_mid = float(path.ccp_alphas[-3])
check('l3.s8 prose: break-even at most alpha is pruned', DecisionTreeClassifier(ccp_alpha=a_mid, random_state=0).fit(Xtr, ytr).get_n_leaves() < DecisionTreeClassifier(ccp_alpha=a_mid * (1 - 1e-9), random_state=0).fit(Xtr, ytr).get_n_leaves())
w = at(l3, 'screens', 7, 'widget')
check('l3.s7 break-even alpha and slips', close(w['answer'], (0.040 - 0.012) / 2, 1e-9) and close(wrong_by_id(w)['nodiv']['value'], 0.028, 1e-9) and close(wrong_by_id(w)['three']['value'], 0.028 / 3, 5e-5))
w = at(l3, 'screens', 10, 'widget')
check('l3.s10 key and slips', close(w['answer'], 300 / 2 ** 14, 5e-5) and close(wrong_by_id(w)['lin']['value'], 300 / 14, 0.05) and wrong_by_id(w)['half']['value'] == 150)
# l3 s9: the two sample trees are the first two bootstrap draws of default_rng(11) from the 120 loans
r11 = np.random.default_rng(11); left = at(l3, 'screens', 9, 'canvas', 'left', 'params'); right = at(l3, 'screens', 9, 'canvas', 'right', 'params'); grown = []
for side, feat in ((left, 0), (right, 1)):
    idx = r11.integers(0, 120, 120); tb1 = DecisionTreeClassifier(max_depth=2, random_state=0).fit(X120[idx], y120[idx]).tree_
    grown.append(DecisionTreeClassifier(random_state=0).fit(X120[idx], y120[idx]).get_n_leaves())
    check(f'l3.s9 sample tree on feature {feat}: root question and class counts are a bootstrap tree of the 120 loans', tb1.feature[0] == feat and nums(side['nodes'][0]['p'])[0] == round(float(tb1.threshold[0]), 2) and nums(side['rootLabel']) == [y120[idx].sum(), 120 - y120[idx].sum()], (tb1.feature[0], tb1.threshold[0]))
check('l3.s9 explain: grown to full depth they have 23 and 21 leaves', grown == [23, 21] and [v for v in nums(at(l3, 'screens', 9, 'explain', 'text')) if v in (23, 21)] == [23.0, 21.0], grown)
def adds(p):
    ok = True
    def rec(lbl, kids):
        nonlocal ok
        if kids:
            ok &= nums(lbl) == list(np.sum([nums(k['label']) for k in kids], axis=0))
            for k in kids: rec(k['label'], k.get('children'))
    rec(p['rootLabel'], p['nodes']); return ok
check('l3.s9 node counts add up in both trees', adds(left) and adds(right))
# fresh seeds: unlimited tree always worse than the best limited depth; one-threshold book picks depth 1
gap, bd = [], []
for s in range(100, 160):
    Xs, ys = make_loans2(s, 500)
    acc = [DecisionTreeClassifier(max_depth=d, random_state=0).fit(Xs[:300], ys[:300]).score(Xs[300:], ys[300:]) for d in (1, 2, 3, 4, 6, None)]
    gap.append(max(acc[:-1]) - acc[-1]); bd.append(int(np.argmax(acc)))
check('l3 fresh seeds: test error is U-shaped (best depth small, unlimited worse)', np.mean(np.array(gap) > 0) > 0.95 and np.mean(np.array(bd) <= 2) > 0.7, (np.mean(gap), np.bincount(bd)))
def best_depth(Xs, ys, depths):
    b, bs = None, -1
    for d in depths:
        sc = cross_val_score(DecisionTreeClassifier(max_depth=d, random_state=0), Xs, ys, cv=5).mean()
        if sc > bs: b, bs = d, sc
    return b
pk = [best_depth(*mot(s), [1, 2, 3, 4, 5, 6]) for s in range(100, 160)]
check('l3.q-depth1 fresh seeds: CV chooses depth 1 on a one-threshold book', np.mean(np.array(pk) == 1) > 0.8, np.bincount(pk))

# l4
xs = [p['x'] for p in at(l4, 'screens', 0, 'canvas', 'state', 'points') if p['id'] != 'L']; ys_ = [p['y'] for p in at(l4, 'screens', 0, 'canvas', 'state', 'points') if p['id'] != 'L']
check('l4.s0 target is the left mean, right level its mean', at(l4, 'screens', 0, 'widget', 'points', 0, 'target')[1] == np.mean(ys_[:4]) and at(l4, 'screens', 0, 'canvas', 'state', 'segments', 1, 'from')[1] == np.mean(ys_[4:]) and sse(ys_[:4]) == 14 and 14 in nums(at(l4, 'screens', 0, 'feedback', 'correct')))
rws = at(l4, 'screens', 1, 'canvas', 'params', 'rows')
tab = [round(sse([b for a, b in zip(xs, ys_) if a <= nums(r[0])[0]]) + sse([b for a, b in zip(xs, ys_) if a > nums(r[0])[0]]), 1) for r in rws]
check('l4.s1 table, key, 270 and 242', tab == [float(r[1]) for r in rws] and at(l4, 'screens', 1, 'widget', 'answer') == [f'r{int(np.argmin(tab))}'] and sse(ys_) == 270 and {270.0, 28.0, 242.0}.issubset(set(nums(at(l4, 'screens', 1, 'explain', 'text')))))
check('l4.s1 scikit-learn regressor splits at 20.5', DecisionTreeRegressor(max_depth=1).fit(np.array(xs).reshape(-1, 1), ys_).tree_.threshold[0] == 20.5)
V = ns_of(l4, 'screens', 9); make_vol4, make_linear, make_step = V['make_vol'], V['make_linear'], V['make_step']
Xv, yv = make_vol4(1, 300); X1tr, y1tr, X1te, y1te = Xv[:200, :1], yv[:200], Xv[200:, :1], yv[200:]
mse_d = {d: round(mean_squared_error(y1te, DecisionTreeRegressor(max_depth=d, random_state=0).fit(X1tr, y1tr).predict(X1te)), 2) for d in (2, 3, 4)}
check('l4.s2 leaves per depth and test MSE 7.04, 7.02, 7.80', [DecisionTreeRegressor(max_depth=d, random_state=0).fit(X1tr, y1tr).get_n_leaves() for d in (1, 2, 3, 4)] == at(l4, 'screens', 2, 'canvas', 'params', 'nl') and [mse_d[2], mse_d[3], mse_d[4]] == [7.04, 7.02, 7.8] and {7.04, 7.02, 7.8}.issubset(set(nums(at(l4, 'screens', 2, 'explain', 'text')))) and at(l4, 'screens', 2, 'widget', 'answer') == 8)
ms = {k: DecisionTreeRegressor(min_samples_leaf=k, random_state=0).fit(X1tr, y1tr) for k in (1, 10, 40)}
check('l4.s3 197, 16, 4 leaves; train 0.16, test 13.9; floor 40 test 7.04', [ms[k].get_n_leaves() for k in (1, 10, 40)] == at(l4, 'screens', 3, 'canvas', 'params', 'nl') and close(mean_squared_error(y1tr, ms[1].predict(X1tr)), 0.16, 5e-3) and close(mean_squared_error(y1te, ms[1].predict(X1te)), 13.9, 0.05) and close(mean_squared_error(y1te, ms[40].predict(X1te)), 7.04, 5e-3) and {197.0, 0.16, 13.9, 7.04}.issubset(set(nums(at(l4, 'screens', 3, 'explain', 'text')))))
m3 = DecisionTreeRegressor(max_depth=3, random_state=0).fit(X1tr, y1tr); lin = LinearRegression().fit(X1tr, y1tr)
o4 = at(l4, 'screens', 4, 'widget', 'options')
check('l4.s4 tree 35.71 at 60 and at 40; line 53.19; largest day 38.82', close(m3.predict([[60]])[0], 35.71, 5e-3) and m3.predict([[60]])[0] == m3.predict([[40]])[0] and 35.71 in nums(o4[0]['text']) and close(lin.predict([[60]])[0], 53.19, 5e-3) and 53.19 in nums(at(l4, 'screens', 4, 'explain', 'text')) and close(y1tr.max(), 38.82, 1e-9) and 38.82 in nums(o4[3]['text']) and nums(at(l4, 'screens', 4, 'prose'))[-2:] == [round(lin.intercept_, 3), round(lin.coef_[0], 4)])
def tvl(mk, s):
    Xs, ys = mk(s); t_ = DecisionTreeRegressor(max_depth=3, random_state=0).fit(Xs[:60], ys[:60]); l_ = LinearRegression().fit(Xs[:60], ys[:60])
    return mean_squared_error(ys[60:], t_.predict(Xs[60:])), mean_squared_error(ys[60:], l_.predict(Xs[60:]))
rw5 = at(l4, 'screens', 5, 'canvas', 'params', 'rows')
check('l4.s5 table on seed 1', [round(v, 2) for v in tvl(make_linear, 1)] == [float(v) for v in rw5[0][1:]] and [round(v, 2) for v in tvl(make_step, 1)] == [float(v) for v in rw5[1][1:]])
a = np.array([tvl(make_linear, s) for s in range(100, 900)]); b = np.array([tvl(make_step, s) for s in range(100, 900)])
why5 = at(l4, 'screens', 5, 'widget', 'options', 3, 'why')
check('l4.s5 fresh seeds: line wins on make_linear about 19 in 20 (MC)', '19 times in 20' in why5 and 0.925 < np.mean(a[:, 1] < a[:, 0]) < 0.975, np.mean(a[:, 1] < a[:, 0]))
check('l4.s5 fresh seeds: tree wins on make_step about 9 in 10 (MC)', '9 in 10' in why5 and 0.84 < np.mean(b[:, 0] < b[:, 1]) < 0.95, np.mean(b[:, 0] < b[:, 1]))
m2 = DecisionTreeRegressor(max_depth=2, random_state=0).fit(Xv[:200], yv[:200]); w = at(l4, 'screens', 10, 'widget')
leaf = [float(v) for line in at(l4, 'screens', 10, 'canvas', 'params', 'lines') if 'value' in line for v in nums(line)]
check('l4.s10 console tree, key 31.21, slips, range 3 to 39', leaf == sorted([round(float(v[0][0]), 1) for v, c in zip(m2.tree_.value, m2.tree_.children_left) if c == -1], key=leaf.index) and close(w['answer'] * 100, m2.predict([[80, 4]])[0], 5e-3) and close(wrong_by_id(w)['max']['value'] * 100, max(leaf), 1e-9) and wrong_by_id(w)['eighty']['value'] == 0.8 and round(yv[:200].min()) == 3 and round(yv[:200].max()) == 39 and 38.8 in nums(at(l4, 'screens', 10, 'explain', 'text')))
q = at(l4, 'quiz', 1, 'widget')
check('l4.q-leafmean', close(q['answer'] * 100, np.mean([18, 22, 19, 25]), 1e-9) and close(wrong_by_id(q)['median']['value'] * 100, np.median([18, 22, 19, 25]), 1e-9) and close(wrong_by_id(q)['mid']['value'] * 100, (18 + 25) / 2, 1e-9))
check('l4.s9 explain 7.45 against 16.09 are test 3', [round(float(v), 2) for v in eval(at(l4, 'screens', 9, 'widget', 'tests', 2, 'expect'))] == [7.45, 16.09] and {7.45, 16.09}.issubset(set(nums(at(l4, 'screens', 9, 'explain', 'text')))))
fresh_few = []
for s in range(100, 300):
    Xs, ys = make_linear(s, 240); fresh_few.append(mean_squared_error(ys[40:], DecisionTreeRegressor(max_depth=4, random_state=0).fit(Xs[:40], ys[:40]).predict(Xs[40:])) > mean_squared_error(ys[40:], LinearRegression().fit(Xs[:40], ys[:40]).predict(Xs[40:])))
check('l4.q-few fresh seeds: the line beats a depth-4 tree on 40 linear rows', np.mean(fresh_few) > 0.95, np.mean(fresh_few))

# review-1, homework-1, problems-1
r1 = 'review-1'
w = at(r1, 'items', 1, 'widget'); check('r1.gini', close(w['answer'], gini([6, 2]), 1e-9) and close(wrong_by_id(w)['err']['value'], 0.25, 1e-9) and close(wrong_by_id(w)['sumsq']['value'], 1 - gini([6, 2]), 1e-9))
gy = 0.5 - (12 * gini([9, 3]) + 8 * gini([1, 7])) / 20
check('r1.pure-vs-even 0.1875 and 0.3125', close(gy, 0.1875, 1e-9) and 0.1875 in nums(at(r1, 'items', 2, 'widget', 'options', 0, 'text')) and 0.3125 in nums(at(r1, 'items', 2, 'widget', 'options', 2, 'text')) and gini([5, 5]) == 0.5)
w = at(r1, 'items', 3, 'widget'); check('r1.leaf', close(w['answer'] * 100, np.mean([14, 15, 18, 15, 23]), 1e-9) and close(wrong_by_id(w)['median']['value'] * 100, 15, 1e-9))
check('r1.minleaf', at(r1, 'items', 4, 'widget', 'answer') == 200 // 25)
w = at(r1, 'items', 7, 'widget'); check('r1.sse', w['answer'] == sse([2, 4, 10, 12]) - sse([2, 4]) - sse([10, 12]) and wrong_by_id(w)['parent']['value'] == sse([2, 4, 10, 12]) and wrong_by_id(w)['child']['value'] == sse([2, 4]) + sse([10, 12]))
w = at(r1, 'items', 8, 'widget'); check('r1.alpha', close(w['answer'], (0.05 - 0.02) / 3, 1e-9) and close(wrong_by_id(w)['nodiv']['value'], 0.03, 1e-9) and close(wrong_by_id(w)['four']['value'], 0.03 / 4, 1e-9))
h1 = 'homework-1'
w = at(h1, 'items', 0, 'widget'); check('h1.infogain', close(w['answer'], 1 - ent([6, 2]), 5e-5) and close(wrong_by_id(w)['child']['value'], ent([6, 2]), 5e-5) and close(wrong_by_id(w)['gini']['value'], 0.5 - gini([6, 2]), 1e-9))
yy = [3, 5, 4, 12, 14, 13]; drops = [sse(yy) - sse(yy[:k]) - sse(yy[k:]) for k in range(1, 6)]
w = at(h1, 'items', 2, 'widget'); check('h1.sse', w['answer'] == max(drops) and wrong_by_id(w)['parent']['value'] == sse(yy) and wrong_by_id(w)['left']['value'] == sse(yy) - max(drops) and int(np.argmax(drops)) == 2)
# homework-1 builder: expected values are scikit-learn's own tree (all but the tie)
wb = at(h1, 'items', 4, 'widget'); nb = ns_of(h1, 'items', 4)
def sk_tree(Xs, ys, Xq):
    t_ = DecisionTreeClassifier(max_depth=2, random_state=0).fit(np.array(Xs, float), np.array(ys)); T = t_.tree_
    def node(i):
        if T.children_left[i] == -1: return {"leaf": int(t_.classes_[int(np.argmax(T.value[i][0]))])}
        return {"feature": int(T.feature[i]), "threshold": round(float(T.threshold[i]), 6), "left": node(T.children_left[i]), "right": node(T.children_right[i])}
    return node(0), [int(v) for v in t_.predict(np.array(Xq, float))]
okb = []
for i, ts in enumerate(wb['tests']):
    env = dict(nb); env['build_tree_depth2'] = sk_tree
    if ts.get('setup'): exec(ts['setup'], env)
    got = eval(ts['call'], env); exp = eval(ts['expect'], {})
    okb.append((list(got) if isinstance(got, tuple) else got) == (list(exp) if isinstance(exp, tuple) else exp))
check('h1.builder: every expected value but the tie (test 8) is scikit-learn\'s own', all(o for i, o in enumerate(okb) if i != 7), okb)
nh = ns_of(h1, 'items', 5); Xu, yu = nh['make_updays'](3)
check('h1.honest explain: 52% always-down rate on the 100 test days', close(1 - yu[300:].mean(), 0.52, 1e-9) and {57.0, 52.0, 81.5}.issubset(set(nums(at(h1, 'items', 5, 'explain', 'text')))))
Xu, yu = nh['make_updays'](7)
ta = [DecisionTreeClassifier(max_depth=d, random_state=0).fit(Xu[:300], yu[:300]).score(Xu[300:], yu[300:]) for d in (1, 2, 3, 5, 8)]
ca = [cross_val_score(DecisionTreeClassifier(max_depth=d, random_state=0), Xu[:300], yu[:300], cv=TimeSeriesSplit(5)).mean() for d in (1, 2, 3, 5, 8)]
check('h1.honest byKey.test-4: test rows prefer depth 8, walk-forward CV picks 2', int(np.argmax(ta)) == 4 and int(np.argmax(ca)) == 1)
p1 = 'problems-1'
P = lambda i, j: at(p1, 'items', i, 'parts', j, 'widget')
yes, no = [14, 8], [4, 34]
check('p1.spoof', P(0, 0)['answer'] == min(yes) + min(no) and close(P(0, 1)['answer'], gini([18, 42]), 1e-9) and close(P(0, 2)['answer'], (22 * gini(yes) + 38 * gini(no)) / 60, 5e-4) and close(P(0, 3)['answer'], 0.42 - 0.289, 1e-9) and P(0, 4)['answer'] == 1 + 2 + 4)
wr = wrong_by_id(P(0, 2)); check('p1.spoof slips', close(wr['unweighted']['value'], (gini(yes) + gini(no)) / 2, 5e-4) and close(wr['yes-only']['value'], gini(yes), 5e-4) and close(wrong_by_id(P(0, 3))['carried']['value'], 0.42 - 0.326, 1e-9) and close(wrong_by_id(P(0, 3))['mistakes']['value'], 6 / 60, 1e-9))
cost = [5, 7, 6, 13, 9, 20]; dr = [sse(cost) - sse(cost[:k]) - sse(cost[k:]) for k in range(1, 6)]
check('p1.repo', P(1, 0)['answer'] == sse(cost) and P(1, 1)['answer'] == max(dr) and P(1, 2)['answer'] == 20 and P(1, 3)['answer'] == max(dr[1:4]) and P(1, 4)['answer'] == np.mean(cost[3:]) and dr == [30, 48, 96, 60.75, 120] and wrong_by_id(P(1, 0))['median']['value'] == sum((c - 8) ** 2 for c in cost) and wrong_by_id(P(1, 0))['unsquared']['value'] == sum(abs(c - 10) for c in cost))
R27, R20, R5 = 27 / 400 * gini([18, 9]), 20 / 400 * gini([18, 2]), 5 / 400 * gini([3, 2])
check('p1.broker', close(P(2, 0)['answer'], gini([18, 9]), 5e-5) and close(P(2, 1)['answer'], R27, 1e-9) and close(P(2, 2)['answer'], R20 - R5, 1e-9) and close(P(2, 3)['answer'], R27 - R20, 1e-9) and P(2, 4)['answer'] == 10 and (R20 - R5) < (R27 - R5) / 2 and close(wrong_by_id(P(2, 3))['three-leaves']['value'], (R27 - R5) / 2, 1e-9))
gaps = [(-1.4, 0), (-0.9, 0), (-0.6, 0), (-0.2, 0), (0.5, 0), (2.4, 0), (0.3, 1), (0.9, 1), (1.2, 1), (1.7, 1)]; gaps.sort()
lab = [l for _, l in gaps]
def gsplit(k, f): return f([lab.count(0), lab.count(1)]) - (k * f([lab[:k].count(0), lab[:k].count(1)]) + (10 - k) * f([lab[k:].count(0), lab[k:].count(1)])) / 10
gg = [gsplit(k, gini) for k in range(1, 10)]
check('p1.gaps', P(3, 0)['answer'] == 9 and close(P(3, 1)['answer'], gsplit(4, gini), 5e-4) and close(P(3, 2)['answer'], gsplit(6, gini), 5e-4) and close(P(3, 3)['answer'], gsplit(4, ent), 5e-4) and int(np.argmax(gg)) == 3 and P(3, 4)['answer'] == 1 + sum(a != b for a, b in zip(lab, lab[1:])) and close(wrong_by_id(P(3, 3))['other']['value'], gsplit(6, ent), 5e-4))
ug = DecisionTreeClassifier(random_state=0).fit(np.array([g for g, _ in gaps]).reshape(-1, 1), lab)
check('p1.gaps unlimited tree has 5 leaves in scikit-learn', ug.get_n_leaves() == P(3, 4)['answer'])

# ============================== B. averaging trees ==============================
l5, l6, l7, l8 = 'l5-bagging', 'l6-random-forest', 'l7-out-of-bag', 'l8-which-features'
make_loans = ns_of(l5, 'screens', 10)['make_loans']
Xb, yb = make_loans(1, 400); Xn, yn = make_loans(2, 2000)
ser5 = at(l5, 'screens', 1, 'canvas', 'params', 'series', 0, 'values')
exp5 = eval(at(l5, 'screens', 10, 'widget', 'tests', 1, 'expect'))
check('l5.s1 curve agrees with the code test at B = 1, 10, 50', np.allclose([1 - ser5[0], 1 - ser5[9], 1 - ser5[49]], exp5))
one = round(1 - DecisionTreeClassifier(random_state=0).fit(Xb, yb).score(Xn, yn), 4); stump1 = round(1 - DecisionTreeClassifier(max_depth=1, random_state=0).fit(Xb, yb).score(Xn, yn), 4)
vals7 = at(l5, 'screens', 7, 'canvas', 'state', 'values')
check('l5.s2/s7 single tree 0.2595, stump 0.2660', one == 0.2595 == vals7['one']['deep'] == at(l5, 'screens', 1, 'canvas', 'params', 'series', 1, 'values')[0] and stump1 == vals7['one']['stump'])
check('l5.s1 figures quoted: 0.2965, 0.2290, 0.2160, 0.2075', [ser5[0], ser5[19], ser5[49], ser5[99]] == [0.2965, 0.229, 0.216, 0.2075] and {0.2965, 0.229, 0.2075}.issubset(set(nums(at(l5, 'screens', 1, 'explain', 'text')))) and vals7['bag']['deep'] == ser5[99])
check('l5.s8 0.2045 at 93 trees is the curve minimum; 0.003 is 6 loans', ser5[92] == 0.2045 == min(ser5) and round((ser5[99] - ser5[92]) * 2000) == 6 and max(ser5[40:]) < ser5[0] - 0.07)
bst = {B: round(1 - BaggingClassifier(DecisionTreeClassifier(max_depth=1), n_estimators=B, random_state=0).fit(Xb, yb).score(Xn, yn), 4) for B in (2, 10, 20, 30, 50, 70, 100)}
check('l5.s7 bagged stumps: 0.2585 at 100 as at 2; between about 0.24 and 0.26 from 10 to 100', bst[100] == vals7['bag']['stump'] == bst[2] and all(0.235 <= v <= 0.265 for B, v in bst.items() if B >= 10) and 0.2585 in nums(at(l5, 'screens', 7, 'widget', 'options', 3, 'why')), bst)
def stump_info(Xs, ys, seed):
    ii = np.random.default_rng(seed).integers(0, len(ys), len(ys)); t_ = DecisionTreeClassifier(max_depth=1, random_state=0).fit(Xs[ii], ys[ii]).tree_
    return t_.feature[0] == 0 and t_.value[2][0][1] > t_.value[1][0][1]
check('l5.s7 hint/explain (fix pass): every bootstrap stump splits on leverage, high side riskier (book 1 and fresh books)', 'every stump splits on leverage' in at(l5, 'screens', 7, 'hints', 1, 'text') and all(stump_info(Xb, yb, s) for s in range(300)) and all(stump_info(*make_loans(1000 + s, 400), s) for s in range(300)))
# the vote of bagged stumps is one cut on leverage (homework-2 stumps explain, fix pass)
bs100 = BaggingClassifier(DecisionTreeClassifier(max_depth=1), n_estimators=100, random_state=0).fit(Xb, yb)
grid = np.zeros((400, 8)); grid[:, 0] = np.linspace(-3, 3, 400); vote = bs100.predict(grid)
check('h2.stumps explain: the vote of bagged stumps is one cut on the strong feature', int(np.abs(np.diff(vote)).sum()) == 1 and 'one cut' in at('homework-2', 'items', 6, 'explain', 'text'))
dd = []
for s in range(200):
    Xa_, ya_ = make_loans(2000 + s, 400); ii = np.random.default_rng(s).integers(0, 400, 400)
    dd.append(DecisionTreeClassifier(random_state=0).fit(Xa_[ii], ya_[ii]).score(Xn, yn) - DecisionTreeClassifier(random_state=0).fit(Xa_, ya_).score(Xn, yn))
check('l5.s2 fresh seeds: one bootstrap tree is worse on average than the tree on all rows', np.mean(dd) + 3 * np.std(dd) / np.sqrt(len(dd)) < 0, (np.mean(dd), np.std(dd) / np.sqrt(len(dd))))
res = [int(c['label']) for c in at(l5, 'screens', 3, 'canvas', 'params', 'containers', 1, 'items')]
check('l5.s3 key = loans never drawn; slip = drawn twice; resample is bootstrap_indices(10, 10)', sorted(at(l5, 'screens', 3, 'widget', 'answer')) == [f'k{i}' for i in range(10) if i not in res] and sorted(wrong_by_id(at(l5, 'screens', 3, 'widget'))['dups']['set']) == [f'k{i}' for i in range(10) if res.count(i) == 2] and res == list(np.random.default_rng(10).integers(0, 10, 10)))
has(l5, ['screens', 4, 'explain', 'text'], 0.349, 0.367, 0.368)
check('l5.s4 miss chances', close(0.9 ** 10, 0.349, 5e-4) and close((1 - 1 / 400) ** 400, 0.367, 5e-4) and close(math.exp(-1), 0.368, 5e-4) and close(400 * (1 - (1 - 1 / 400) ** 400), 253, 0.5) and 253 in nums(at(l5, 'screens', 2, 'explain', 'text')))
check('l5.s5 0.634 for 100,000 rows', close(len(np.unique(np.random.default_rng(7).integers(0, 100000, 100000))) / 100000, 0.634, 5e-4) and 0.634 in nums(at(l5, 'screens', 5, 'feedback', 'correct')))
w = at(l5, 'screens', 9, 'widget'); check('l5.s9 key and slips', close(w['answer'], 0.3 / 3, 1e-9) and close(wrong_by_id(w)['overB']['value'], 0.3 / 9, 5e-5) and close(wrong_by_id(w)['var']['value'], 0.09 / 9, 1e-9))
check('l5.s11 independent consensus 0.57', close(4 / math.sqrt(50), 0.57, 5e-3) and at(l5, 'screens', 11, 'canvas', 'state', 'values', 'ind') == 0.57)
q = at(l5, 'quiz', 1, 'widget'); check('l5.q-distinct', close(q['answer'], 1000 * (1 - math.exp(-1)), 0.5) and close(wrong_by_id(q)['miss']['value'], 1000 * math.exp(-1), 0.5))
check('l5.q-soft average 0.55', close((0.95 + 4 * 0.45) / 5, 0.55, 1e-9) and 0.55 in nums(at(l5, 'quiz', 2, 'widget', 'options', 0, 'text')))

# l6 on book 9
X9, y9 = make_loans(9, 400)
fb_, f2_ = RandomForestClassifier(n_estimators=100, max_features=None, random_state=0).fit(X9, y9), RandomForestClassifier(n_estimators=100, max_features=2, random_state=0).fit(X9, y9)
names = ns_of(l5, 'screens', 10)['NAMES']
rws = at(l6, 'screens', 0, 'canvas', 'params', 'rows')
rt = lambda e: f"{names[e.tree_.feature[0]]} ≤ {e.tree_.threshold[0]:.2f}".replace('-', '−')
check('l6.s0 table of root splits', [[str(i + 1), rt(fb_.estimators_[i]), rt(f2_.estimators_[i])] for i in range(6)] == rws, [rt(e) for e in f2_.estimators_[:6]])
cnt = lambda f: sum(e.tree_.feature[0] == 0 for e in f.estimators_)
check('l6.s0/s5 all 100 bagged roots on leverage; 25 of 100 with m = 2', cnt(fb_) == 100 and cnt(f2_) == 25 and 25 in nums(at(l6, 'screens', 5, 'canvas', 'state', 'caption')) and 'All 100' in at(l6, 'screens', 0, 'canvas', 'state', 'caption'))
w = at(l6, 'screens', 1, 'widget'); check('l6.s1 floor and slips', w['answer'] == 0.5 and close(wrong_by_id(w)['b100']['value'], 0.5 + 0.5 / 100, 1e-9))
pr = at(l6, 'screens', 3, 'prose'); (rho_b, rho_r), (s2_b, s2_r) = [float(v) for v in re.findall(r'\\rho = ([\d.]+)', pr)], [float(v) for v in re.findall(r'\\sigma\^2 = ([\d.]+)', pr)]
w = at(l6, 'screens', 3, 'widget'); check('l6.s3 key 0.007 and slip 0.016 from the quoted rho and sigma2', close(w['answer'], rho_r * s2_r, 1e-9) and close(wrong_by_id(w)['bag']['value'], rho_b * s2_b, 1e-4))
# Monte Carlo of the four measured numbers: pairs of trees on 200 fresh books, class predictions at 2,000 fixed loans
mc = {}
for mf in (None, 2):
    A1, B1 = [], []
    for b in range(200):
        Xa_, ya_ = make_loans(5000 + b, 400); r_ = np.random.default_rng(b); i1, i2 = r_.integers(0, 400, 400), r_.integers(0, 400, 400)
        A1.append(DecisionTreeClassifier(max_features=mf, random_state=2 * b).fit(Xa_[i1], ya_[i1]).predict(Xn)); B1.append(DecisionTreeClassifier(max_features=mf, random_state=2 * b + 1).fit(Xa_[i2], ya_[i2]).predict(Xn))
    A1, B1 = np.array(A1, float), np.array(B1, float); s2 = (A1.var(0, ddof=1).mean() + B1.var(0, ddof=1).mean()) / 2
    cov = (((A1 - A1.mean(0)) * (B1 - B1.mean(0))).sum(0) / (len(A1) - 1)).mean(); mc[mf] = (cov / s2, s2, cov)
check('l6.s3 MC: bagged trees rho about 0.11, sigma2 about 0.146', abs(mc[None][0] - rho_b) < 0.03 and abs(mc[None][1] - s2_b) < 0.02, mc[None])
check('l6.s3 MC: restricted trees rho about 0.04, sigma2 about 0.175', abs(mc[2][0] - rho_r) < 0.02 and abs(mc[2][1] - s2_r) < 0.02, mc[2])
check('l6.s3 MC: noisier trees, lower correlation, floor less than half', mc[2][1] > mc[None][1] and mc[2][0] < mc[None][0] and mc[2][2] < 0.5 * mc[None][2] and abs(mc[None][2] - 0.016) < 0.003 and abs(mc[2][2] - 0.007) < 0.002, (mc[None][2], mc[2][2]))
av = lambda s2, r, B: r * s2 + (1 - r) * s2 / B
check('l6.s4 0.0174 and 0.0087, half', close(av(s2_b, rho_b, 100), 0.0174, 5e-5) and close(av(s2_r, rho_r, 100), 0.0087, 5e-5) and {0.0174, 0.0087}.issubset(set(nums(at(l6, 'screens', 4, 'feedback', 'correct')))) and close(av(s2_r, rho_r, 100) / av(s2_b, rho_b, 100), 0.5, 0.01))
w = at(l6, 'screens', 5, 'widget'); check('l6.s5 key and slips', close(w['answer'], 1 - math.comb(7, 2) / math.comb(8, 2), 1e-9) and close(wrong_by_id(w)['pair']['value'], 1 / 28, 5e-5) and wrong_by_id(w)['one']['value'] == 1 / 8)
errs = [round(1 - RandomForestClassifier(n_estimators=100, max_features=m, random_state=0).fit(X9, y9).score(Xn, yn), 4) for m in range(1, 9)]
check('l6.s6 error by m; best m = 2; 1.6 points', errs == at(l6, 'screens', 6, 'canvas', 'params', 'series', 0, 'values') and int(np.argmin(errs)) == 1 and 1.6 in nums(at(l6, 'screens', 6, 'explain', 'text')) and 1.5 <= (errs[7] - errs[1]) * 100 <= 1.6, errs)
check('l6.s6 default m is int(sqrt(p)) = 2', RandomForestClassifier(n_estimators=3, random_state=0).fit(X9, y9).estimators_[0].max_features_ == 2)
dm = []
for b in range(80):
    Xa_, ya_ = make_loans(7000 + b, 400); Xt_, yt_ = make_loans(9000 + b, 2000)
    dm.append(RandomForestClassifier(n_estimators=100, max_features=2, random_state=0).fit(Xa_, ya_).score(Xt_, yt_) - RandomForestClassifier(n_estimators=100, max_features=8, random_state=0).fit(Xa_, ya_).score(Xt_, yt_))
dm = np.array(dm); ex6 = at(l6, 'screens', 6, 'explain', 'text')
check('l6.s6 fresh books: m = 2 gains about 0.8 points on average (MC)', '0.8 points' in ex6 and 0.5 < 100 * dm.mean() < 1.1, 100 * dm.mean())
check('l6.s6 fresh books: m = 2 wins on about five in six (MC)', 'five in six' in ex6 and 0.72 < np.mean(dm > 0) < 0.93, np.mean(dm > 0))
p2 = f2_.predict_proba(Xn)[:, 1]; cal = []
for lo, hi in ((0, .1), (.1, .3), (.3, .5), (.5, .7), (.7, .9), (.9, 1.01)):
    k = (p2 >= lo) & (p2 < hi); cal.append([str(int(k.sum())), f'{p2[k].mean():.3f}', f'{yn[k].mean():.3f}'])
check('l6.s8 calibration table', cal == [r[1:] for r in at(l6, 'screens', 8, 'canvas', 'params', 'rows')], cal)
check('l6.s8 (fix pass) the last row is the 0.934 against 96% row', at(l6, 'screens', 8, 'canvas', 'params', 'rows')[-1][2:] == ['0.934', '0.960'] and 'last row' in at(l6, 'screens', 8, 'widget', 'options', 2, 'why'))
lo_, hi_, m1_ = [], [], []
for b in range(30):
    Xa_, ya_ = make_loans(11000 + b, 400); Xt_, yt_ = make_loans(12000 + b, 2000)
    pp = RandomForestClassifier(n_estimators=100, max_features=2, random_state=0).fit(Xa_, ya_).predict_proba(Xt_)[:, 1]
    k = (pp >= 0.1) & (pp < 0.3); lo_.append(pp[k].mean() - yt_[k].mean()); k = (pp >= 0.7) & (pp < 0.9); hi_.append(pp[k].mean() - yt_[k].mean())
    m1_.append([RandomForestClassifier(n_estimators=100, max_depth=3, max_features=m, random_state=0).fit(Xa_, ya_).score(Xt_, yt_) for m in (1, 2)])
check('l6.s8 fresh books: low votes overstate default and high votes understate it', np.mean(np.array(lo_) > 0) > 0.95 and np.mean(np.array(hi_) < 0) > 0.95)
qm = [RandomForestClassifier(n_estimators=100, max_depth=3, max_features=m, random_state=0).fit(X9, y9).score(Xn, yn) for m in (1, 2, 8)]
check('l6.q-m1 figures on book 9 and direction on fresh books', qm == [v for v in nums(at(l6, 'quiz', 2, 'prose')) if 0.5 < v < 1] and np.mean(np.array(m1_)[:, 0] < np.array(m1_)[:, 1]) > 0.7, qm)
w = at(l6, 'screens', 10, 'widget'); check('l6.s10 key and slips', close(w['answer'], 5 / 30, 5e-5) and close(wrong_by_id(w)['sqrt']['value'], math.sqrt(30) / 30, 5e-5) and int(math.sqrt(30)) == 5)
q = at(l6, 'quiz', 3, 'widget'); check('l6.q-avgvar', close(q['answer'], av(0.04, 0.3, 50), 1e-9) and close(wrong_by_id(q)['ind']['value'], 0.04 / 50, 1e-9) and close(av(0.04, 0.3, 50) - av(0.04, 0.3, 100), 0.00028, 1e-9))

# l7
tb = at(l7, 'screens', 0, 'canvas', 'params', 'rows')
zeros = sorted(f'r{i}c{j}' for i, r in enumerate(tb) for j in range(1, 5) if r[j] == '0'); ones = sorted(f'r{i}c{j}' for i, r in enumerate(tb) for j in range(1, 5) if r[j] == '1')
check('l7.s0 key = the zeros; slip = the ones; each tree drew 6', zeros == sorted(at(l7, 'screens', 0, 'widget', 'answer')) and ones == sorted(wrong_by_id(at(l7, 'screens', 0, 'widget'))['ones']['set']) and all(sum(int(r[j]) for r in tb) == 6 for j in range(1, 5)) and close((5 / 6) ** 6, 0.335, 5e-4) and 33.5 in nums(at(l7, 'screens', 0, 'feedback', 'correct')))
rw = at(l7, 'screens', 1, 'widget', 'rows'); pred, bad = [], 0
for i, r in enumerate(rw[:6]):
    oob_trees = [int(x) for x in re.findall(r'T(\d)', r[2])]; votes = [int(x) for x in re.findall(r': (\d)', r[2])]
    check(f'l7.s1 loan {i + 1}: listed OOB trees are its zeros', oob_trees == [j for j in range(1, 5) if tb[i][j] == '0'])
    p_ = int(np.mean(votes) > 0.5); pred.append(p_); bad += p_ != int(r[1]); check(f'l7.s1 loan {i + 1} key', r[3]['answer'] == p_)
check('l7.s1 OOB error key', close(rw[6][3]['answer'], bad / 6, 5e-4))
so = at(l7, 'screens', 2, 'canvas', 'params', 'series', 0, 'values'); zz = at(l7, 'screens', 2, 'canvas', 'params', 'params', 'z')
with warnings.catch_warnings(record=True) as wl:
    warnings.simplefilter('always'); f5 = RandomForestClassifier(n_estimators=5, oob_score=True, random_state=0).fit(X9, y9); msg = ' '.join(str(x.message) for x in wl)
warnings.filterwarnings('ignore')
d5 = f5.oob_decision_function_; zr = d5.sum(1) == 0
check('l7.s3 scikit-learn 1.6: warning text, rows of zeros, scored as class 0; 36 loans', 'Some inputs do not have OOB scores' in msg and 'Some inputs do not have OOB scores' in at(l7, 'screens', 3, 'prose') and not np.isnan(d5).any() and int(zr.sum()) == 36 == zz[4] and close(f5.oob_score_, np.mean(d5.argmax(1) == y9), 1e-12) and close(1 - f5.oob_score_, so[4], 1e-9))
check('l7.s3 scoring them as class 0 inflates the error', np.mean(y9[zr] != 0) > 1 - np.mean(d5[~zr].argmax(1) == y9[~zr]))
w = at(l7, 'screens', 3, 'widget'); check('l7.s3 key and slips', close(w['answer'], 0.632 ** 5, 5e-4) and close(wrong_by_id(w)['oob5']['value'], 0.368 ** 5, 1e-4) and close(wrong_by_id(w)['miss']['value'], 1 - 0.632 ** 5, 5e-4) and 1e-11 < 0.632 ** 50 < 1e-9)
f100 = RandomForestClassifier(n_estimators=100, oob_score=True, random_state=0).fit(X9, y9)
check('l7.s2 OOB curve at 100 trees is the forest\'s; settles near 0.23 from about 75', close(1 - f100.oob_score_, so[99], 1e-9) and all(0.215 <= v <= 0.245 for v in so[74:]) and max(so[:40]) > 0.3)
vo = at(l7, 'screens', 6, 'canvas', 'state', 'values'); gaps7 = []
for m in (1, 2, 4, 8):
    f_ = RandomForestClassifier(n_estimators=100, max_features=m, oob_score=True, random_state=0).fit(X9, y9); cv_ = cross_val_score(RandomForestClassifier(n_estimators=100, max_features=m, random_state=0), X9, y9, cv=5).mean()
    check(f'l7.s6 OOB and CV at m = {m}', close(f_.oob_score_, vo['oob'][f'm{m}'], 1e-9) and close(cv_, vo['cv'][f'm{m}'], 1e-9), (f_.oob_score_, cv_)); gaps7.append(abs(vo['oob'][f'm{m}'] - vo['cv'][f'm{m}']))
w = at(l7, 'screens', 6, 'widget'); check('l7.s6 key = largest gap; standard error near 0.02', close(w['answer'], max(gaps7), 1e-9) and close(math.sqrt(0.77 * 0.23 / 400), 0.02, 0.002))
ddo = []
for b in range(40):
    Xa_, ya_ = make_loans(13000 + b, 400); Xt_, yt_ = make_loans(14000 + b, 2000); f_ = RandomForestClassifier(n_estimators=100, oob_score=True, random_state=0).fit(Xa_, ya_); ddo.append(f_.oob_score_ - f_.score(Xt_, yt_))
check('l7.s9 fresh books: OOB runs slightly pessimistic and close to the test score', -0.03 < np.mean(ddo) < 0 and np.mean(ddo) + 2 * np.std(ddo) / np.sqrt(len(ddo)) < 0, np.mean(ddo))
# l7 s8: OOB on pure-noise returns with 10-day labels flatters; walk-forward is a coin; label correlation near 0.7
def daily(seed, n=500, h=10):
    r_ = 0.01 * np.random.default_rng(seed).standard_normal(n + 40 + h); rows_, ys_2 = [], []
    for t_ in range(29, 29 + n):
        w_ = r_[t_ - 19:t_ + 1]; rows_.append([w_.sum(), w_.std(), r_[t_ - 4:t_ + 1].sum(), r_[t_ - 9:t_ + 1].sum()]); ys_2.append(int(r_[t_ + 1:t_ + 1 + h].sum() > 0))
    return np.array(rows_), np.array(ys_2)
oo, wf, cc = [], [], []
for s in range(12):
    Xd_, yd_ = daily(s); oo.append(RandomForestClassifier(n_estimators=100, oob_score=True, random_state=0).fit(Xd_[:300], yd_[:300]).oob_score_); cc.append(np.corrcoef(yd_[:-1], yd_[1:])[0, 1])
    wf.append(np.mean([RandomForestClassifier(n_estimators=100, random_state=0).fit(Xd_[:a_ - 10], yd_[:a_ - 10]).score(Xd_[a_:a_ + 50], yd_[a_:a_ + 50]) for a_ in range(300, 500, 50)]))
vals8 = at(l7, 'screens', 8, 'canvas', 'state', 'values')
check('l7.s8 MC: OOB on noise with overlapping labels is far above a coin, walk-forward is not', np.mean(oo) > 0.62 and abs(np.mean(wf) - 0.5) < 0.05 and vals8['oob'] > 0.62 and abs(vals8['wf'] - 0.5) < 0.05, (np.mean(oo), np.mean(wf)))
check('l7.s8 label correlation 0.73 is near the Gaussian value (2/pi) asin(0.9)', abs(np.mean(cc) - 2 / math.pi * math.asin(0.9)) < 0.05 and abs(0.73 - 2 / math.pi * math.asin(0.9)) < 0.05 and 0.73 in nums(at(l7, 'screens', 8, 'explain', 'text')))
q = at(l7, 'quiz', 0, 'widget'); check('l7.q-share', close(q['answer'], 200 * math.exp(-1), 0.1) and close(wrong_by_id(q)['in']['value'], 200 * (1 - math.exp(-1)), 0.1))
q = at(l7, 'quiz', 2, 'widget'); check('l7.q-b3', close(q['answer'], 500 * 0.632 ** 3, 0.5) and close(wrong_by_id(q)['miss']['value'], 500 * 0.368 ** 3, 0.5) and close(wrong_by_id(q)['one']['value'], 500 * 0.632, 0.5))

# l8 on make_book(1, 400), scored on make_book(2, 2000)
make_book = ns_of(l8, 'screens', 3)['make_book']; cols = ns_of(l8, 'screens', 3)['COLS']
Xk, yk = make_book(1, 400); Xt, yt = make_book(2, 2000)
f8 = RandomForestClassifier(n_estimators=100, random_state=0).fit(Xk, yk)
imp = at(l8, 'screens', 1, 'canvas', 'left', 'state', 'values'); pim = at(l8, 'screens', 1, 'canvas', 'right', 'state', 'values')
pi_te = permutation_importance(f8, Xt, yt, n_repeats=10, random_state=0); pi_tr = permutation_importance(f8, Xk, yk, n_repeats=10, random_state=0)
check('l8.s1 both charts', np.allclose([imp[c] for c in cols], f8.feature_importances_.round(4)) and np.allclose([pim[c] for c in cols], pi_te.importances_mean.round(4)) and close(f8.score(Xt, yt), 0.76, 1e-9))
ra = np.argsort(np.argsort(-np.array([imp[c] for c in cols]), kind='stable'), kind='stable'); rb = np.argsort(np.argsort(-np.array([pim[c] for c in cols]), kind='stable'), kind='stable')
check('l8.s1 key = feature whose rank moves most', at(l8, 'screens', 1, 'widget', 'answer') == [cols[int(np.argmax(np.abs(ra - rb)))]] and [int(r) + 1 for r in ra] == [int(r[2]) for r in at(l8, 'screens', 9, 'canvas', 'params', 'rows')] and [int(r) + 1 for r in rb] == [int(r[4]) for r in at(l8, 'screens', 9, 'canvas', 'params', 'rows')])
w = at(l8, 'screens', 0, 'widget'); check('l8.s0 key and slips', close(w['answer'], 0.12 / 0.18, 5e-5) and close(wrong_by_id(w)['ratio']['value'], 0.12 / 0.04, 1e-9))
w = at(l8, 'screens', 2, 'widget'); check('l8.s2 key and slips', close(w['answer'], 0.76 - 0.5992, 1e-9) and close(wrong_by_id(w)['ratio']['value'], 0.1608 / 0.76, 5e-5) and close(pi_te.importances_mean[0], w['answer'], 5e-5))
v5 = at(l8, 'screens', 5, 'canvas', 'state', 'values'); sc = {}
for nm, cs in (('ttm', [0, 1, 3, 4, 5, 6]), ('cov', [0, 2, 3, 4, 5, 6]), ('both', [0, 3, 4, 5, 6])):
    g_ = RandomForestClassifier(n_estimators=100, random_state=0).fit(Xk[:, cs], yk); sc[nm] = g_.score(Xt[:, cs], yt)
    if nm == 'ttm': cover_alone = permutation_importance(g_, Xt[:, cs], yt, n_repeats=10, random_state=0).importances_mean[1]
check('l8.s5 ablation: 0.7695, 0.7655, 0.6645; cover alone 0.087; correlation 0.92', close(sc['ttm'], v5['ttm'], 1e-9) and close(sc['cov'], v5['cov'], 1e-9) and close(sc['both'], at(l8, 'screens', 5, 'explain', 'canvas', 'values', 'both'), 1e-9) and close(cover_alone, 0.087, 5e-4) and close(np.corrcoef(Xk[:, 1], Xk[:, 2])[0, 1], 0.92, 5e-3) and {0.7695, 0.7655, 0.6645, 0.087}.issubset(set(nums(at(l8, 'screens', 5, 'explain', 'text')))))
tv = at(l8, 'screens', 6, 'canvas', 'left', 'state', 'values')
check('l8.s6 training-row chart; forest is 100% on its own rows; standard error near 0.003', np.allclose([tv[c] for c in cols], pi_tr.importances_mean.round(4)) and f8.score(Xk, yk) == 1.0 and close(pi_tr.importances_std[4] / math.sqrt(10), 0.003, 0.0015))
pdv = []
for v_ in (-2.5, -1, 1, 2.5):
    Xp = Xt.copy(); Xp[:, 0] = v_; pdv.append(f8.predict_proba(Xp)[:, 1].mean())
w = at(l8, 'screens', 7, 'widget'); check('l8.s7 key, slips, 17 loans above 1.5', close(w['answer'], pdv[2] - pdv[1], 5e-4) and close(wrong_by_id(w)['end']['value'], pdv[2], 5e-4) and close(wrong_by_id(w)['full']['value'], pdv[3] - pdv[0], 5e-4) and int((Xk[:, 0] > 1.5).sum()) == 17 and 17 in nums(at(l8, 'screens', 7, 'explain', 'text')))
check('l8.s4 feedback: loan_id 0.156 with 50 trees', close(eval(at(l8, 'screens', 4, 'widget', 'tests', 1, 'expect'))[4], 0.156, 5e-4) and 0.156 in nums(at(l8, 'screens', 4, 'feedback', 'correct')))
fr = []
for s in range(20):
    Xa_, ya_ = make_book(100 + s, 400); Xb_, yb_ = make_book(500 + s, 2000); g_ = RandomForestClassifier(n_estimators=100, random_state=0).fit(Xa_, ya_)
    pt = permutation_importance(g_, Xb_, yb_, n_repeats=5, random_state=0).importances_mean; ptr = permutation_importance(g_, Xa_, ya_, n_repeats=5, random_state=0).importances_mean
    both = RandomForestClassifier(n_estimators=100, random_state=0).fit(Xa_[:, [0, 3, 4, 5, 6]], ya_).score(Xb_[:, [0, 3, 4, 5, 6]], yb_)
    fr.append([g_.feature_importances_[4], g_.feature_importances_[5], pt[4], ptr[4], g_.score(Xb_, yb_) - both, pt[1] + pt[2]])
fr = np.array(fr)
check('l8 fresh books: the random id gets large impurity credit, more than the random bit, and nothing on new loans', fr[:, 0].min() > 0.1 and np.all(fr[:, 0] > fr[:, 1]) and abs(fr[:, 2].mean()) < 0.01)
check('l8 fresh books: on training rows the random id looks important', fr[:, 3].min() > 0.03)
check('l8 fresh books: dropping both cover columns costs far more than the sum of their importances', np.all(fr[:, 4] > 0.04) and fr[:, 4].mean() > fr[:, 5].mean())
check('l11.q-imp: histogram boosting stores no impurity importance (finding 3 if the line says it does)', hasattr(HistGradientBoostingClassifier(max_iter=3).fit(Xk, yk), 'feature_importances_') or 'histogram' in at('l11-gradient-boosting', 'quiz', 3, 'widget', 'options', 1, 'why').lower(), 'HistGradientBoostingClassifier has no feature_importances_; the lesson\'s credit model is one')

# review-2, homework-2, problems-2
r2 = 'review-2'
w = at(r2, 'items', 0, 'widget'); check('r2.left-out', close(w['answer'], (49 / 50) ** 50, 5e-5) and close(wrong_by_id(w)['in']['value'], 1 - (49 / 50) ** 50, 5e-5))
w = at(r2, 'items', 1, 'widget'); check('r2.floor', close(w['answer'], av(0.2, 0.25, 200), 1e-9) and close(wrong_by_id(w)['ind']['value'], 0.2 / 200, 1e-9))
tb = at(r2, 'items', 2, 'canvas', 'params', 'rows'); w = at(r2, 'items', 2, 'widget')
check('r2.oob-table', close(w['answer'], np.mean([(float(r[2]) > 0.5) != (r[1] == '1') for r in tb]), 1e-9))
w = at(r2, 'items', 7, 'widget'); rho_i = (2.9 ** 2 - 16 / 50) / (16 - 16 / 50)
check('r2.implied-rho', close(w['answer'], rho_i, 5e-4) and close(wrong_by_id(w)['ratio']['value'], 2.9 / 4, 1e-9) and close(wrong_by_id(w)['sq']['value'], 2.9 ** 2 / 16, 5e-5) and close(4 * math.sqrt(rho_i), 2.87, 5e-3))
check('r2.regressor default max_features is 1.0', __import__('sklearn').ensemble.RandomForestRegressor().max_features == 1.0)
h2 = 'homework-2'
w = at(h2, 'items', 0, 'widget'); check('h2.no-oob', close(w['answer'], 1000 * 0.632 ** 10, 0.05) and close(wrong_by_id(w)['miss']['value'], 1000 * 0.368 ** 10, 1e-3))
w = at(h2, 'items', 1, 'widget'); check('h2.how-many-trees', w['answer'] == math.ceil(0.89 / (0.05 * 0.11)) and wrong_by_id(w)['floor']['value'] == math.floor(0.89 / (0.05 * 0.11)) and close(wrong_by_id(w)['ratio']['value'], 0.89 / 0.11, 0.1))
check('h2.scratch explain: 100 deep trees reach about 0.82 OOB on book 1', close(RandomForestClassifier(n_estimators=100, oob_score=True, random_state=0).fit(Xb, yb).oob_score_, 0.82, 0.006) and 0.82 in nums(at(h2, 'items', 3, 'explain', 'text')))
md = at(h2, 'items', 8, 'widget', 'model')
check('h2.floor-derive model figures', {8.32, 8.032, 0.288, 4.046, 19.33, 18.67, 15.5, 3.986}.issubset(set(nums(md))) and close(av(40, 0.2, 100), 8.32, 1e-9) and close(av(40, 0.2, 1000), 8.032, 1e-9) and close(av(50, 0.08, 1000), 4.046, 1e-9) and close(av(50, 0.08, 3), 19.33, 5e-3) and close(av(40, 0.2, 3), 18.67, 5e-3) and av(50, 0.08, 4) < av(40, 0.2, 4) and close(0.288 / 8.32, 0.035, 5e-4))
p2n = 'problems-2'; P = lambda i, j: at(p2n, 'items', i, 'parts', j, 'widget')
check('p2.bonds', close(P(0, 0)['answer'], 0.96 ** 25, 5e-5) and close(P(0, 1)['answer'], 8 * 0.3604, 5e-3) and close(P(0, 2)['answer'], 25 * 0.6396 ** 8, 5e-3) and close(P(0, 3)['answer'], 6 / 25, 1e-9) and close(wrong_by_id(P(0, 3))['skipped']['value'], 5 / 24, 5e-4) and close(wrong_by_id(P(0, 2))['all-missed']['value'], 25 * 0.3604 ** 8, 5e-3))
check('p2.ipo', P(1, 0)['answer'] == int(math.sqrt(10)) / 10 and close(P(1, 1)['answer'], av(0.12, 0.15, 50), 5e-5) and close(P(1, 2)['answer'], av(0.15, 0.06, 50), 5e-5) and P(1, 3)['answer'] == next(B for B in range(1, 99) if av(0.15, 0.06, B) < av(0.12, 0.15, B)) and close(wrong_by_id(P(1, 2))['swapped']['value'], av(0.15, 0.15, 50), 1e-9))
pd20 = [0.72, 0.84, 0.66, 0.14, 0.22, 0.12]; pd5 = [0.28, 0.36, 0.20, 0.10, 0.14, 0.12]
check('p2.partial dependence', close(P(2, 0)['answer'], np.mean([0.60, 0.80, 0.70, 0.78]), 1e-9) and close(P(2, 1)['answer'], np.mean(pd20), 1e-9) and close(P(2, 2)['answer'], np.mean(pd20) - np.mean(pd5), 1e-9) and close(P(2, 3)['answer'], np.mean(pd20[:3]) - np.mean(pd5[:3]), 1e-9) and close(np.mean(pd20[3:]) - np.mean(pd5[3:]), 0.04, 1e-9))
xi = np.array([-0.6, -0.4, -0.3, 0.2, 0.6, 0.8]); mv = np.array([-4, -1, -2, 1, 4, 4.]); A_, B_ = [0, 0, 1, 3, 4, 4], [1, 2, 2, 3, 5, 5]
sa, sb_ = DecisionTreeRegressor(max_depth=1).fit(xi[A_].reshape(-1, 1), mv[A_]), DecisionTreeRegressor(max_depth=1).fit(xi[B_].reshape(-1, 1), mv[B_])
oobA, oobB = [i for i in range(6) if i not in A_], [i for i in range(6) if i not in B_]
oob_mse = np.mean([(sa.predict([[xi[i]]])[0] - mv[i]) ** 2 for i in oobA] + [(sb_.predict([[xi[i]]])[0] - mv[i]) ** 2 for i in oobB])
check('p2.stumps (scikit-learn stumps on the two resamples)', sorted(P(3, 0)['answers']) == oobA and close(P(3, 1)['answer'], sa.predict([[xi[5]]])[0], 1e-9) and close(P(3, 2)['answer'], sb_.predict([[xi[0]]])[0], 1e-9) and close(P(3, 3)['answer'], oob_mse, 1e-9) and close(P(3, 4)['answer'], (sa.predict([[0.3]])[0] + sb_.predict([[0.3]])[0]) / 2, 1e-9) and close(sa.tree_.threshold[0], -0.1, 1e-6) and close(sb_.tree_.threshold[0], 0.5, 1e-6))

# ============================== C. boosting ==============================
l9, l10, l11, l12 = 'l9-fixing-mistakes', 'l10-small-steps', 'l11-gradient-boosting', 'l12-trees-on-returns'
make_trades = ns_of(l9, 'screens', 3)['make_trades']
sz, sl = np.arange(1, 7.), np.array([float(r[1]) for r in at(l9, 'screens', 0, 'widget', 'rows')])
def boost(x_, y_, xv_, yv_, R, depth=1, lr=1.0):
    X_, Xv_ = x_.reshape(-1, 1), xv_.reshape(-1, 1); p_, pv_ = np.zeros(len(y_)), np.zeros(len(yv_)); tr_, te_, trees_, preds = [], [], [], []
    for _ in range(R):
        t_ = DecisionTreeRegressor(max_depth=depth, random_state=0).fit(X_, y_ - p_); p_ = p_ + lr * t_.predict(X_); pv_ = pv_ + lr * t_.predict(Xv_)
        tr_.append(np.mean((y_ - p_) ** 2)); te_.append(np.mean((yv_ - pv_) ** 2)); trees_.append(t_); preds.append(p_.copy())
    return np.array(tr_), np.array(te_), trees_, preds
_, _, t6, p6 = boost(sz, sl, sz, sl, 3)
check('l9.s0 table: first stump and residuals', [r[2]['answer'] for r in at(l9, 'screens', 0, 'widget', 'rows')] == list(p6[0]) and [r[3]['answer'] for r in at(l9, 'screens', 0, 'widget', 'rows')] == list(sl - p6[0]) and t6[0].tree_.threshold[0] == 5.5)
check('l9.s1 table: second stump and the sum; 14 then 2', [r[3]['answer'] for r in at(l9, 'screens', 1, 'widget', 'rows')] == list(p6[1] - p6[0]) and [r[4]['answer'] for r in at(l9, 'screens', 1, 'widget', 'rows')] == list(p6[1]) and t6[1].tree_.threshold[0] == 2.5 and ((sl - p6[0]) ** 2).sum() == 14 and ((sl - p6[1]) ** 2).sum() == 2)
check('l9.s3 explain: round 3 splits at 5.5 again', t6[2].tree_.threshold[0] == 5.5 and np.allclose(p6[2], [3.2, 3.2, 6.2, 6.2, 6.2, 11]))
xt_, yt9 = make_trades(7); xv9, yv9 = make_trades(107, n=400)
tr9, te9, trees9, _ = boost(xt_, yt9, xv9, yv9, 100); tr4, te4, _, _ = boost(xt_, yt9, xv9, yv9, 30, depth=4)
pp9 = at(l9, 'screens', 2, 'canvas', 'params', 'params')
check('l9.s2 train and test MSE at 1, 5, 20, 100 stumps; key 20 stumps', np.allclose(np.round(tr9[[0, 4, 19, 99]], 2), pp9['tr']) and np.allclose(np.round(te9[[0, 4, 19, 99]], 2), pp9['te']) and at(l9, 'screens', 2, 'widget', 'options', int(np.argmin(pp9['te'])), 'correct') is True)
s9 = at(l9, 'screens', 6, 'canvas', 'params', 'series')
check('l9.s6 both test curves; depth 4 worse from round 3 on; 0.05 and 6.53; 9.86', np.allclose(np.round(te9[:30], 2), s9[0]['values']) and np.allclose(np.round(te4, 2), s9[1]['values']) and all(te4[k] > te9[k] for k in range(2, 30)) and te4[1] < te9[1] and close(tr4[5], 0.05, 5e-3) and close(tr9[4], 6.53, 5e-3) and close(te9.min(), 9.86, 5e-3))
p50 = trees9[49].predict(xt_.reshape(-1, 1))
lv4 = []; p_ = np.zeros(len(yt9))
for _ in range(6):
    t_ = DecisionTreeRegressor(max_depth=4, random_state=0).fit(xt_.reshape(-1, 1), yt9 - p_); p_ = p_ + t_.predict(xt_.reshape(-1, 1)); lv4.append(int(t_.get_n_leaves()))
ex96 = at(l9, 'screens', 6, 'explain', 'text')
check('l9.s6 explain: the depth-4 trees have 16 leaves each as stated (finding 2 unless the line says up to 16)', lv4 == [16] * 6 or 'up to 16' in ex96 or 'at most 16' in ex96, f'leaves of the six depth-4 trees on make_trades(7): {lv4}')
check('l9.q-weak-tree: 50th stump between -0.4 and +0.1; impact from 2 to 27', round(p50.min(), 1) == -0.4 and round(p50.max(), 1) == 0.1 and round(yt9.min()) == 2 and round(yt9.max()) == 27)
fw, frise = [], []
for s in range(60):
    xa_, ya_ = make_trades(1000 + s); xb_, yb_2 = make_trades(5000 + s, n=400); _, a_, _, _ = boost(xa_, ya_, xb_, yb_2, 100); _, b_, _, _ = boost(xa_, ya_, xb_, yb_2, 30, depth=4)
    fw.append(b_[-1] > a_[19]); frise.append(a_[99] > a_.min() + 0.2)
check('l9 fresh seeds: depth-4 boosting ends worse than 20 stumps; stumps\' test error falls then rises', np.mean(fw) > 0.9 and np.mean(frise) > 0.9, (np.mean(fw), np.mean(frise)))
w = at(l9, 'screens', 8, 'widget'); check('l9.s8 key and slips', close(w['answer'], 1 / (1 + math.exp(-0.3)), 5e-5) and close(wrong_by_id(w)['raw']['value'], 0.10 + 0.35 - 0.15, 1e-9) and close(wrong_by_id(w)['add-p']['value'], 0.5 + 0.3, 1e-9) and 0.4256 in nums(at(l9, 'screens', 8, 'explain', 'text')))
check('l9.s9 0.85 and 0.43', close(1.20 - 0.35, 0.85, 1e-9) and 0.85 in nums(at(l9, 'screens', 9, 'widget', 'options', 0, 'text')) and round((1.20 - 0.35) / 2 + 1e-9, 2) == 0.43)
q = at(l9, 'quiz', 3, 'widget'); rs = [-0.2, -0.2, -0.2, -0.2, 0.8, 0]
check('l9.q-sse', close(q['answer'], sum(v * v for v in rs), 1e-9) and close(wrong_by_id(q)['sum']['value'], sum(rs), 1e-9) and close(wrong_by_id(q)['abs']['value'], sum(abs(v) for v in rs), 1e-9))

N10 = {}; exec('import numpy as np\n' + at(l10, 'screens', 2, 'widget', 'prelude') + '\n' + at(l10, 'screens', 6, 'widget', 'prelude'), N10)
Xg, yg = N10['make_vol'](11); Xgt, ygt, Xgv, ygv = Xg[:300], yg[:300], Xg[300:], yg[300:]
def curve(lr, n, d=2, rs=0, sub=1.0):
    m_ = GradientBoostingRegressor(learning_rate=lr, n_estimators=n, max_depth=d, random_state=rs, subsample=sub).fit(Xgt, ygt)
    return np.array([np.mean((ygv - p_) ** 2) for p_ in m_.staged_predict(Xgv)]), m_
sr = at(l10, 'screens', 0, 'canvas', 'params', 'series'); cv3 = {}
for i, lr in enumerate((1, 0.1, 0.01)):
    cv3[lr] = curve(lr, 200); check(f'l10.s0 curve nu = {lr}', np.allclose(np.round(cv3[lr][0], 3), sr[i]['values']))
rw = at(l10, 'screens', 1, 'widget', 'rows')
check('l10.s1 table: best stage and best MSE per learning rate', [(r[1]['answer'], r[2]['answer']) for r in rw] == [(int(cv3[lr][0].argmin()) + 1, round(float(cv3[lr][0].min()), 2)) for lr in (1, 0.1, 0.01)] and at(l10, 'screens', 0, 'widget', 'options', 1, 'correct') is True)
check('l10.s0 option figures 16.91, 21.46, 14.63', close(cv3[1][0][-1], 21.46, 5e-3) and 21.46 in nums(at(l10, 'screens', 0, 'widget', 'options', 0, 'why')) and 14.63 in nums(at(l10, 'screens', 0, 'widget', 'options', 2, 'why')))
w = at(l10, 'screens', 7, 'widget'); c_long = curve(0.01, 1200)[0]
check('l10.s7 key 21.75 at 55 trees; slips; tuned again 571 trees and 12.67', close(w['answer'], cv3[0.01][0][54], 5e-3) and close(wrong_by_id(w)['same']['value'], cv3[0.1][0].min(), 5e-3) and close(wrong_by_id(w)['best']['value'], cv3[0.01][0][199], 5e-3) and int(c_long.argmin()) + 1 == 571 and close(c_long.min(), 12.67, 5e-3) and {571.0, 12.67}.issubset(set(nums(at(l10, 'screens', 7, 'explain', 'text')))))
tb = at(l10, 'screens', 4, 'canvas', 'params', 'rows'); sub = [(round(curve(0.1, 200, rs=s)[0].min(), 2), round(curve(0.1, 200, rs=s, sub=0.5)[0].min(), 2)) for s in range(5)]
check('l10.s4 seed table, means, spread 1.15, gap 0.05', [[float(r[1]), float(r[2])] for r in tb[:5]] == [list(v_) for v_ in sub] and [float(tb[5][1]), float(tb[5][2])] == [round(np.mean([a_ for a_, _ in sub]), 2), round(np.mean([b_ for _, b_ in sub]), 2)] and close(max(b_ for _, b_ in sub) - min(b_ for _, b_ in sub), 1.15, 5e-3) and 1.15 in nums(at(l10, 'screens', 4, 'widget', 'options', 0, 'text')))
cells = at(l10, 'screens', 8, 'canvas', 'params', 'cells'); gr = [[curve(lr, 200, d=d)[0] for lr in (1, 0.3, 0.1, 0.03)] for d in (1, 2, 3, 4)]
check('l10.s8 grid cells', [[f'{c_.min():.2f} ({int(c_.argmin()) + 1})' for c_ in row] for row in gr] == cells)
best = min(((float(nums(c_)[0]), i, j) for i, row in enumerate(cells) for j, c_ in enumerate(row)))
check('l10.s8 key is the smallest cell', at(l10, 'screens', 8, 'widget', 'answer') == [f'r{best[1] + 1}c{best[2] + 1}'])
check('l10.q-train-loss: training MSE 0.007 and 6.66', close(np.mean((ygt - cv3[1][1].predict(Xgt)) ** 2), 0.007, 5e-4) and close(np.mean((ygt - curve(0.1, 55)[1].predict(Xgt)) ** 2), 6.66, 5e-3) and {0.007, 6.66}.issubset(set(nums(at(l10, 'quiz', 0, 'prose')))))
mr = N10['make_regime']; Xr, yr = mr(3)
check('l10.s5 guessing the mean scores 4.61 on the test rows', close(np.mean((yr[300:] - yr[:300].mean()) ** 2), 4.61, 5e-3) and 4.61 in nums(at(l10, 'screens', 5, 'explain', 'text')))
rg = []
for s in range(100, 140):
    Xs, ys = mr(s); o_ = [np.mean((ys[300:] - GradientBoostingRegressor(learning_rate=0.1, n_estimators=200, max_depth=d, random_state=0).fit(Xs[:300], ys[:300]).predict(Xs[300:])) ** 2) for d in (1, 2)]; rg.append(o_ + [np.var(ys[300:])])
rg = np.array(rg)
check('l10.s6 fresh seeds: stumps score near the variance of y or worse on every seed; depth 2 far below', (rg[:, 0] / rg[:, 2]).min() > 0.85 and np.all(rg[:, 1] < 0.8 * rg[:, 0]), ((rg[:, 0] / rg[:, 2]).min(), (rg[:, 1] / rg[:, 0]).max()))

N11 = {}; exec('import numpy as np\n' + at(l11, 'screens', 4, 'widget', 'prelude') + '\n' + at(l11, 'screens', 7, 'widget', 'prelude'), N11)
make_credit, make_daily = N11['make_credit'], N11['make_daily']
w = at(l11, 'screens', 0, 'widget'); check('l11.s0 slope at F = 0 and slips', w['answer'] == 1 / (1 + math.exp(0)) - 1 and close(wrong_by_id(w)['loss']['value'], math.log(2), 5e-4))
rw = at(l11, 'screens', 1, 'widget', 'rows'); want = []
for r in rw:
    yv_ = nums(r[1])[0]; fv_ = nums(r[2])[-1]; want.append(yv_ - fv_)
check('l11.s1 targets are y - F and y - p', np.allclose([r[3]['answer'] for r in rw], want), want)
Xc_, yc_ = make_credit(1)
hm = HistGradientBoostingClassifier(early_stopping=True, validation_fraction=0.2, n_iter_no_change=10, random_state=0).fit(Xc_[:1500], yc_[:1500]); vs = -hm.validation_score_
ex4 = at(l11, 'screens', 4, 'explain', 'text')
check('l11.s4 explain: bottom 0.3582 after 14 trees, stop at 24, 0.4341 before any tree; base rate 0.1555', close(vs.min(), 0.3582, 5e-5) and int(vs.argmin()) == 14 and hm.n_iter_ == 24 and close(vs[0], 0.4341, 5e-5) and len(vs) == 25 and {0.3582, 14.0, 24.0, 0.4341}.issubset(set(nums(ex4))) and close(yc_.mean(), 0.1555, 1e-9))
check('l11.q-never: learning rate 0.01 runs to max_iter = 100', HistGradientBoostingClassifier(early_stopping=True, learning_rate=0.01, random_state=0).fit(Xc_, yc_).n_iter_ == 100)
def mono(Xs, ys, cst):
    m_ = HistGradientBoostingClassifier(monotonic_cst=cst, max_depth=2, max_iter=100, early_stopping=False, random_state=0).fit(Xs[:1000], ys[:1000]); return log_loss(ys[1000:], m_.predict_proba(Xs[1000:])[:, 1])
check('l11.s8 explain: wrong rule 0.4570, base rate 0.4400', close(mono(Xc_, yc_, [-1, 0, 0, 0, 0]), 0.457, 5e-5) and close(log_loss(yc_[1000:], [yc_[:1000].mean()] * 1000), 0.44, 5e-5) and {0.457, 0.44}.issubset(set(nums(at(l11, 'screens', 8, 'explain', 'text')))))
mo = np.array([[mono(*make_credit(s), c_) for c_ in ([1, 0, 0, 0, 0], None, [-1, 0, 0, 0, 0])] for s in range(100, 125)])
check('l11.s8 fresh seeds: the right constraint costs little, the wrong one a lot', np.max(mo[:, 0] - mo[:, 1]) < 0.01 and np.min(mo[:, 2] - mo[:, 1]) > 0.04, (np.max(mo[:, 0] - mo[:, 1]), np.min(mo[:, 2] - mo[:, 1])))
Xd, yd = make_daily(4)
hd = HistGradientBoostingClassifier(early_stopping=True, validation_fraction=0.2, n_iter_no_change=10, random_state=0).fit(Xd[:1200], yd[:1200])
con = at(l11, 'screens', 6, 'canvas', 'params', 'lines')
check('l11.s6 console: 24 trees, 0.6897 to 0.6629, test 0.8038, base rate 0.6654', nums(con[4]) == [hd.n_iter_] and nums(con[6]) == list(np.round(-hd.validation_score_[[0, -1]], 4)) and nums(con[8]) == [round(log_loss(yd[1200:], hd.predict_proba(Xd[1200:])[:, 1]), 4)] and nums(con[10]) == [round(log_loss(yd[1200:], [yd[:1200].mean()] * 300), 4)])
gd = GradientBoostingClassifier(n_estimators=100, learning_rate=0.1, max_depth=2, random_state=0).fit(Xd[:960], yd[:960]); lsd = [log_loss(yd[960:1200], p_[:, 1], labels=[0, 1]) for p_ in gd.staged_predict_proba(Xd[960:1200])]
g2 = GradientBoostingClassifier(n_estimators=2, learning_rate=0.1, max_depth=2, random_state=0).fit(Xd[:1200], yd[:1200])
check('l11.s7 explain: best 2 trees at 0.6922, 0.8744 after 100, refit test 0.6697', int(np.argmin(lsd)) + 1 == 2 and close(min(lsd), 0.6922, 5e-5) and close(lsd[-1], 0.8744, 5e-5) and close(log_loss(yd[1200:], g2.predict_proba(Xd[1200:])[:, 1]), 0.6697, 5e-5) and {0.6922, 0.8744, 0.6697, 0.6654}.issubset(set(nums(at(l11, 'screens', 7, 'explain', 'text')))))
fd = []
for s in range(100, 120):
    Xa_, ya_ = make_daily(s); h_ = HistGradientBoostingClassifier(early_stopping=True, validation_fraction=0.2, n_iter_no_change=10, random_state=0).fit(Xa_[:1200], ya_[:1200]); v_ = -h_.validation_score_
    fd.append([v_[0] - v_[-1], log_loss(ya_[1200:], h_.predict_proba(Xa_[1200:])[:, 1], labels=[0, 1]) - log_loss(ya_[1200:], [ya_[:1200].mean()] * 300, labels=[0, 1])])
fd = np.array(fd)
check('l11.s6 fresh seeds: on noise a random validation fraction improves on average while the later test is worse than the base rate', fd[:, 0].mean() > 0 and np.mean(fd[:, 1] > 0) > 0.9, (fd[:, 0].mean(), np.mean(fd[:, 1] > 0)))
w = at(l11, 'screens', 5, 'widget'); check('l11.s5 key 254 and about 4,000 times fewer', w['answer'] == 255 - 1 and round(999999 / 254, -3) == 4000)

N12 = {}; exec(at(l12, 'screens', 4, 'widget', 'prelude'), N12); make_study, boost_fit = N12['make_study'], N12['boost_fit']
Xs4, ys4, nxt4 = make_study(4)
v2 = at(l12, 'screens', 2, 'canvas', 'state', 'values'); hi = Xs4[:, 1] > 0.012; big = np.abs(Xs4[:, 0]) > 0.015
check('l12.s2 shares of up days and counts', [round(ys4[~hi].mean(), 3), round(ys4[hi & ~big].mean(), 3), round(ys4[hi & big].mean(), 3)] == [v2['lo'], v2['hs'], v2['hb']] and nums(at(l12, 'screens', 2, 'canvas', 'state', 'caption')) == [int((~hi).sum()), int((hi & ~big).sum()), int((hi & big).sum())])
sp = list(TimeSeriesSplit(n_splits=5, test_size=50, gap=1).split(Xs4))
w = at(l12, 'screens', 3, 'widget'); check('l12.s3 key 728 and the fold table', w['answer'] == sp[0][0][-1] and wrong_by_id(w)['nogap']['value'] == sp[0][1][0] - 1 and [[r[1], r[2]] for r in at(l12, 'screens', 3, 'canvas', 'params', 'rows')][1:] == [[f'0 to {tr_[-1]}', f'{te_[0]} to {te_[-1]}'] for tr_, te_ in sp[1:]])
def fit3(Xtr_, ytr_):
    return [make_pipeline(StandardScaler(), LogisticRegression()).fit(Xtr_, ytr_), RandomForestClassifier(n_estimators=30, max_depth=3, min_samples_leaf=20, random_state=0).fit(Xtr_, ytr_), boost_fit(Xtr_, ytr_)]
def run(Xs, ys, splits):
    P_, T_, I_ = [[], [], []], [], []
    for tr_, te_ in splits:
        for j, m_ in enumerate(fit3(Xs[tr_], ys[tr_])): P_[j].extend(m_.predict_proba(Xs[te_])[:, 1])
        T_.extend(ys[te_]); I_.extend(te_)
    return np.array(P_), np.array(T_), np.array(I_)
Pw, Tw, Iw = run(Xs4, ys4, sp); hit = [float(np.mean((p_ > 0.5) == Tw)) for p_ in Pw]; base = max(Tw.mean(), 1 - Tw.mean()); se = math.sqrt(base * (1 - base) / len(Tw))
t6 = at(l12, 'screens', 6, 'canvas', 'params', 'rows')
check('l12.s6 results table: hit rates and AUC; base rate 0.516', [[f'{h_:.3f}', f'{roc_auc_score(Tw, p_):.3f}'] for h_, p_ in zip(hit, Pw)] == [r[1:] for r in t6[:3]] and close(base, 0.516, 1e-9))
rw = at(l12, 'screens', 6, 'widget', 'rows')
check('l12.s6 edges and t statistics', all(close(r[1]['answer'], h_ - 0.516, 1e-9) and close(r[2]['answer'], (h_ - base) / se, 0.006) for r, h_ in zip(rw, hit)))
ft = at(l12, 'screens', 10, 'canvas', 'params', 'rows')
check('l12.s10 fold table', [[f'{np.mean((p_[k * 50:(k + 1) * 50] > 0.5) == Tw[k * 50:(k + 1) * 50]):.2f}' for p_ in Pw] + [f'{Tw[k * 50:(k + 1) * 50].mean():.2f}'] for k in range(5)] == [r[1:] for r in ft])
fo = [float(r[2]) - max(float(r[4]), 1 - float(r[4])) for r in ft]; o10 = at(l12, 'screens', 10, 'widget', 'options', 0, 'text')
check('l12.s10 key: +12 and +8 in folds 2 and 3, -6 in fold 4, standard error 7 points', [round(100 * v_) for v_ in fo] == [4, 12, 8, -6, 0] and {12.0, 8.0, 6.0, 7.0}.issubset(set(nums(o10))) and round(100 * math.sqrt(0.25 / 50)) == 7)
r_ = nxt4[Iw]; pnl = {}
for nm, p_ in zip('LFB', Pw):
    pos = np.where(p_ > 0.5, 1.0, -1.0); prev = np.concatenate([[0.0], pos[:-1]]); gross = (pos * r_).sum() * 1000; cost_ = (0.001 * np.abs(pos - prev)).sum() * 1000; pnl[nm] = (round(gross), round(cost_), round(gross - cost_), np.round(np.cumsum(pos * r_ - 0.001 * np.abs(pos - prev)) * 1000, 1), int((np.abs(pos - prev) == 2).sum()))
s7 = at(l12, 'screens', 7, 'canvas', 'params', 'series')
check('l12.s7 P&L curves', all(np.allclose(pnl[nm][3], s_['values'], atol=0.11) for nm, s_ in zip('LFB', s7)), [float(np.abs(pnl[nm][3] - np.array(s_['values'])).max()) for nm, s_ in zip('LFB', s7)])
check('l12.s7 P&L figures: 13/217/-204, 201/121/80, 171/69/102; logistic turns most', [pnl[k][:3] for k in 'LFB'] == [(13, 217, -204), (201, 121, 80), (171, 69, 102)] and pnl['L'][4] > pnl['F'][4] > pnl['B'][4] and {102.0, 80.0}.issubset(set(nums(at(l12, 'screens', 7, 'widget', 'options', 0, 'text')))) and {217.0, 13.0, 204.0}.issubset(set(nums(at(l12, 'screens', 7, 'widget', 'options', 2, 'why')))))
Pk, Tk, _ = run(Xs4, ys4, list(KFold(5, shuffle=True, random_state=0).split(Xs4))); bk = max(Tk.mean(), 1 - Tk.mean()); sek = math.sqrt(bk * (1 - bk) / len(Tk))
t9 = at(l12, 'screens', 9, 'canvas', 'params', 'rows')
check('l12.s9 shuffled-fold column', [nums(t9[0][2])[0], nums(t9[1][2])[0]] == [round(bk, 3), round(float(np.mean((Pk[0] > 0.5) == Tk)), 3)] and nums(t9[2][2]) == [round(float(np.mean((Pk[1] > 0.5) == Tk)), 3), round((np.mean((Pk[1] > 0.5) == Tk) - bk) / sek, 2)] and nums(t9[3][2]) == [round(float(np.mean((Pk[2] > 0.5) == Tk)), 3), round((np.mean((Pk[2] > 0.5) == Tk) - bk) / sek, 2)])
ff = []
for s in range(100, 120):
    Xs, ys, _ = make_study(s); Ps, Ts, _ = run(Xs, ys, list(TimeSeriesSplit(n_splits=5, test_size=50, gap=1).split(Xs))); bb = max(Ts.mean(), 1 - Ts.mean())
    ff.append([np.mean((p_ > 0.5) == Ts) for p_ in Ps] + [bb])
ff = np.array(ff)
check('l12 fresh seeds: on the threshold signal both tree models beat logistic on average, and the margin is usually within two standard errors', ff[:, 1].mean() > ff[:, 0].mean() + 0.02 and ff[:, 2].mean() > ff[:, 0].mean() + 0.02 and np.mean((np.maximum(ff[:, 1], ff[:, 2]) - ff[:, 3]) / np.sqrt(ff[:, 3] * (1 - ff[:, 3]) / 250) > 2) < 0.5, ff.mean(0))
q = at(l12, 'quiz', 1, 'widget', 'options')
check('l12.q-none 0.1 and 1.6 standard errors', close((0.516 - 0.512) / math.sqrt(0.512 * 0.488 / 250), 0.1, 0.05) and close((0.512 - 0.46) / math.sqrt(0.512 * 0.488 / 250), 1.6, 0.05) and 0.1 in nums(q[1]['why']) and 1.6 in nums(q[2]['why']))
check('l12.q-auc flip 0.544', close(1 - 0.456, 0.544, 1e-9) and 0.544 in nums(at(l12, 'quiz', 3, 'widget', 'options', 1, 'why')))

r3 = 'review-3'
w = at(r3, 'items', 0, 'widget'); check('r3.residual', w['answer'] == 9 - np.mean([9, 11]) and wrong_by_id(w)['flip']['value'] == 1 and wrong_by_id(w)['all']['value'] == 9 - np.mean([2, 4, 9, 11]))
w = at(r3, 'items', 4, 'widget'); check('r3.grad', close(w['answer'], 1 - 0.15, 1e-9) and close(wrong_by_id(w)['grad']['value'], 0.15 - 1, 1e-9))
w = at(r3, 'items', 6, 'widget'); check('r3.tstat', close(w['answer'], 0.03 / math.sqrt(0.52 * 0.48 / 400), 5e-3) and close(wrong_by_id(w)['sd']['value'], 0.03 / 0.5, 1e-9) and close(wrong_by_id(w)['fifty']['value'], 0.05 / math.sqrt(0.25 / 400), 1e-9))
w = at(r3, 'items', 7, 'widget'); check('r3.pnl', w['answer'] == 1e6 * (0.01 + 0.004) - 1e6 * 0.001 * 3 and wrong_by_id(w)['gross']['value'] == 14000 and wrong_by_id(w)['onecost']['value'] == 14000 - 2000)
h3 = 'homework-3'
w = at(h3, 'items', 3, 'widget'); check('h3.t-58', close(w['answer'], 0.08 / math.sqrt(0.25 / 120), 5e-3) and close(wrong_by_id(w)['sd']['value'], 0.08 / 0.5, 1e-9) and close(wrong_by_id(w)['n250']['value'], 0.08 / math.sqrt(0.25 / 250), 5e-3))
w = at(h3, 'items', 4, 'widget'); check('h3.f0', close(w['answer'], math.log(0.2 / 0.8), 5e-5) and close(wrong_by_id(w)['odds']['value'], 0.25, 1e-9))
p3 = 'problems-3'; P = lambda i, j: at(p3, 'items', i, 'parts', j, 'widget')
ft_ = np.array([4, 5, 9, 16, 21.]); f0 = ft_.mean(); res = ft_ - f0; ssk = [sse(res[:k]) + sse(res[k:]) for k in range(1, 5)]
F1 = f0 + 0.1 * np.where(np.arange(5) < 3, res[:3].mean(), res[3:].mean()); res1 = ft_ - F1; ssk1 = [sse(res1[:k]) + sse(res1[k:]) for k in range(1, 5)]
check('p3.fill', P(0, 0)['answer'] == f0 and P(0, 1)['answer'] == res[:3].mean() and int(np.argmin(ssk)) == 2 and close(P(0, 2)['answer'], F1[0], 1e-9) and close(P(0, 3)['answer'], (res1 ** 2).sum(), 1e-9) and int(np.argmin(ssk1)) == 2 and close(P(0, 4)['answer'], F1[0] + 0.1 * res1[:3].mean(), 1e-9) and wrong_by_id(P(0, 3))['before']['value'] == (res ** 2).sum() and wrong_by_id(P(0, 3))['full-step']['value'] == min(ssk))
F0 = math.log(0.25 / 0.75); newton = (0.75 + 0.75 - 0.25) / (3 * 0.25 * 0.75); F1c = round(F0, 4) + 0.1 * round(newton, 4)
check('p3.callable', close(P(1, 0)['answer'], F0, 5e-5) and P(1, 1)['answer'] == 0.75 and close(P(1, 2)['answer'], newton, 5e-5) and close(P(1, 3)['answer'], F1c, 5e-5) and close(P(1, 4)['answer'], 1 / (1 + math.exp(-F1c)), 5e-5) and close(wrong_by_id(P(1, 2))['mean-residual']['value'], 1.25 / 3, 5e-5) and close(wrong_by_id(P(1, 4))['carried']['value'], 1 / (1 + math.exp(-(round(F0, 4) + round(newton, 4)))), 5e-5))
spf = list(TimeSeriesSplit(n_splits=4, test_size=60, gap=2).split(np.zeros((700, 1)))); hb, bb = 138 / 240, 126 / 240
check('p3.futures', P(2, 0)['answer'] == spf[0][0][-1] and spf[0][1][0] == 460 and close(P(2, 1)['answer'], (hb - bb) / math.sqrt(bb * (1 - bb) / 240), 5e-3) and close(P(2, 2)['answer'], (2 * hb - 1) * 0.008 * 2e6, 1e-6) and close(P(2, 3)['answer'], 2400 - 0.25 * 2 * 0.0007 * 2e6, 1e-6) and close(wrong_by_id(P(2, 1))['hit-se']['value'], (hb - bb) / math.sqrt(hb * (1 - hb) / 240), 5e-3) and close((2 * bb - 1) * 16000 - 700, 100, 1e-6))
cellv = np.array([14, -10, 2, 2.]); c0 = cellv.mean(); pos_leaf = (cellv[[0, 2]] - c0).mean(); fc = np.array([c0 + pos_leaf, c0 - pos_leaf, c0 + pos_leaf, c0 - pos_leaf])
check('p3.drift', P(3, 0)['answer'] == c0 and P(3, 1)['answer'] == pos_leaf and P(3, 2)['answer'] == c0 + pos_leaf and P(3, 3)['answer'] == np.mean((cellv - fc) ** 2) and wrong_by_id(P(3, 3))['before']['value'] == np.mean((cellv - c0) ** 2) and np.mean((cellv - fc)[[0, 1]]) == 0 and np.mean((cellv - fc)[[0, 2]]) == 0)

# ============================== D. how-line counts against the hidden tests ==============================
CODE = []
for fn in sorted(os.listdir(CDIR)):
    if fn == 'course.json': continue
    d = J(fn[:-5])
    for key in ('screens', 'items'):
        for i, it in enumerate(d.get(key, [])):
            w = it.get('widget')
            if isinstance(w, dict) and w.get('kind') == 'code': CODE.append((fn[:-5], key, i, it))
check('D: 44 Python code widgets in L1 to L3', len(CODE) == 44, len(CODE))
for name, key, i, it in CODE:
    w = it['widget']; m = re.search(r'Check runs (\d+) hidden tests', w.get('how', ''))
    check(f'D: {name}.{key}[{i}] how-line test count', bool(m) and int(m.group(1)) == len(w['tests']), (w.get('how', '')[:60], len(w['tests'])))
def how(name, key, i): return at(name, key, i, 'widget', 'how')
def tests(name, key, i): return at(name, key, i, 'widget', 'tests')
grown = lambda ts, f: max(f(t_) for t_ in ts)
check('D: l5.s10 longest test fits 61 trees', 61 in nums(how(l5, 'screens', 10)) and grown(tests(l5, 'screens', 10), lambda t_: sum(eval(re.search(r'(\[[^\]]*\])\)$', t_['call']).group(1)))) == 61)
check('D: l6.s7 longest test grows 150 trees', 150 in nums(how(l6, 'screens', 7)) and grown(tests(l6, 'screens', 7), lambda t_: 50 * len(eval(re.search(r'(\[[^\]]*\])\)$', t_['call']).group(1)))) == 150)
check('D: l7.s7 (fix pass) longest test grows 300 trees', 300 in nums(how(l7, 'screens', 7)) and grown(tests(l7, 'screens', 7), lambda t_: 6 * int(re.search(r', (\d+)\)\)$', t_['call']).group(1))) == 300)
check('D: h2.honest longest test grows 200 trees', 200 in nums(how(h2, 'items', 4)) and grown(tests(h2, 'items', 4), lambda t_: 50 * np.prod([len(eval(x)) for x in re.findall(r'\[[^\]]*\]', t_['call'])[-2:]])) == 200)
check('D: l12.s4 (fix pass) tests 1 to 3 fit 15 models, test 4 fits 6', [3 * int(re.search(r', (\d+)\)$', t_['call']).group(1)) for t_ in tests(l12, 'screens', 4)] == [15, 15, 15, 6] and {15.0, 6.0}.issubset(set(nums(how(l12, 'screens', 4)))))
check('D: l10.s2 each fit has at most 200 trees', max(int(re.search(r', (\d+)\)$', t_['setup']).group(1)) for t_ in tests(l10, 'screens', 2)) == 200 and 200 in nums(how(l10, 'screens', 2)))
check('D: h3.scratch uses up to 300 stumps', max(int(re.search(r', (\d+)\)$', t_['call']).group(1)) for t_ in tests(h3, 'items', 0)) == 300 and 300 in nums(how(h3, 'items', 0)))
check('D: h1.builder (fix pass) 9 tests: 2 + 2 rules and predictions, 2 books, pure, tie, threshold', len(tests(h1, 'items', 4)) == 9 and 'queries exactly on a threshold' in how(h1, 'items', 4))
check('D: l4.s7 (fix pass) fourth test has a training row exactly at the threshold', 2 in eval(re.search(r'\((\[[^\]]*\])', tests(l4, 'screens', 7)[3]['call']).group(1)) and ', 2, ' in tests(l4, 'screens', 7)[3]['call'])
# the 'N hidden tests on A and one B' how-lines: N is the total, so only N - 1 tests are on A (finding 4 while the wording stands)
for name, key, i, needle, n_on in ((l1, 'screens', 7, 'X12', 5), (l5, 'screens', 10, 'make_loans', 3), (l6, 'screens', 7, 'make_loans', 3), (l6, 'screens', 9, 'make_loans', 4), (l9, 'screens', 5, 'fit_stumps', 4), (l11, 'screens', 7, 'make_daily', 3)):
    h_ = how(name, key, i); m = re.search(r'Check runs (\d+) hidden tests on ', h_); on = sum(needle in (t_.get('setup', '') + t_['call']) for t_ in tests(name, key, i))
    check(f'D: {name}.{key}[{i}] how line: number of tests said to be on {needle} data', on == n_on and not (m and int(m.group(1)) != on), f'says {m.group(1) if m else "?"} tests on {needle}, {on} are; the count is the total')

# ============================== E. named mistakes against the hidden tests ==============================
def iscl(a, b):
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)): return len(a) == len(b) and all(iscl(x, y_) for x, y_ in zip(a, b))
    if isinstance(a, (int, float, np.floating, np.integer)) and isinstance(b, (int, float)) and not isinstance(a, bool): return math.isclose(float(a), float(b), rel_tol=1e-6, abs_tol=1e-9)
    return a == b
def first_fail(name, key, i, src):
    w = at(name, key, i, 'widget'); env = {}
    exec(w.get('prelude', '') + '\n' + src, env)
    for k, t_ in enumerate(w['tests']):
        try:
            e2 = env
            if t_.get('setup'): exec(t_['setup'], e2)
            got = eval(t_['call'], e2); exp = eval(t_['expect'], {'np': np})
            ok = iscl(got, exp) if t_.get('compare') == 'isclose' else (got == exp or (isinstance(got, np.ndarray) and list(got) == exp))
        except Exception:
            ok = False
        if not ok: return k + 1
    return None
def mutant(name, key, i, a, b, n=1):
    s = at(name, key, i, 'widget', 'solution'); assert a in s, a
    return s.replace(a, b, n)
for name, key, i in ((l1, 'screens', 7), (l1, 'screens', 8), (l2, 'screens', 8), (l2, 'screens', 9), (l2, 'screens', 10), (l4, 'screens', 7), (h1, 'items', 4), (h1, 'items', 5)):
    check(f'E: {name}.{key}[{i}] solution passes this harness', first_fail(name, key, i, at(name, key, i, 'widget', 'solution')) is None)
    for j, mu in enumerate(at(name, key, i, 'widget').get('mutants', [])):
        check(f'E: {name}.{key}[{i}] authored mutant {j} first fails test {mu["test"]}', first_fail(name, key, i, mu['source']) == mu['test'])
E = [
    (l1, 'screens', 7, 4, 'row[feature] <= threshold', 'row[feature] < threshold', 'a row at the threshold sent right'),
    (l1, 'screens', 8, 4, 'if m < best[1]', 'if m <= best[1]', 'the last threshold kept on a tie'),
    (l1, 'screens', 8, 1, 'y = list(y)\n', 'y = list(y)\n    x = sorted(x)\n', 'values sorted without their labels'),
    (l2, 'screens', 8, 9, ' for c in counts if c > 0', ' for c in counts', 'log2(0) on an empty class'),
    (l2, 'screens', 9, 1, 'child = (len(y_left) * impurity(y_left, criterion)\n             + len(y_right) * impurity(y_right, criterion)) / n', 'child = (impurity(y_left, criterion) + impurity(y_right, criterion)) / 2', 'sides averaged without weights'),
    (l2, 'screens', 9, 4, 'parent = list(y_left) + list(y_right)\n', 'parent = list(y_left) + list(y_right)\n    if min(len(y_left), len(y_right)) <= 1:\n        return 0.0\n', 'a one-row side treated as no split'),
    (l2, 'screens', 10, 3, 'if g > best[2]', 'if g >= best[2]', 'the last best kept on a tie'),
    (l2, 'screens', 10, 5, 'best = (None, None, 0.0)', 'best = (None, None, -1.0)', 'best gain starts below 0, so a pure node takes a split'),
    (l4, 'screens', 7, 2, 'mean_right = sum(right) / len(right)', 'mean_right = sum(right) / len(left)', 'right sum divided by the left side\'s length'),
    (l4, 'screens', 7, 4, 'right = [y for x, y in pairs if x > threshold]', 'right = [y for x, y in pairs if x >= threshold]', 'a row at the threshold counted in the right leaf'),
    (h1, 'items', 4, 8, 'if g > best[2]', 'if g >= best[2]', 'the last split kept on a tie'),
    (h1, 'items', 4, 9, 'go_left = row[node["feature"]] <= node["threshold"]', 'go_left = row[node["feature"]] < node["threshold"]', 'a query at a threshold sent right'),
    (h1, 'items', 5, 4, 'score = cross_val_score(model, X_train, y_train, cv=cv).mean()', 'score = model.fit(X_train, y_train).score(X_test, y_test)', 'depth chosen on the test rows'),
]
for name, key, i, n_, a_, b_, what in E:
    got = first_fail(name, key, i, mutant(name, key, i, a_, b_))
    check(f'E: {name}.{key}[{i}] byKey.test-{n_} ({what}) is the first failing test', got == n_ and f'test-{n_}' in at(name, key, i, 'feedback', 'byKey'), got)
# every byKey.test-N line of L1 to L3 is covered above
allk = sorted((name, key, i, int(k[5:])) for name, key, i, it in CODE for k in (it.get('feedback', {}).get('byKey') or {}) if k.startswith('test-'))
cov = sorted(set((name, key, i, n_) for name, key, i, n_, *_ in E) | {(h1, 'items', 4, 7)})
check('E: every byKey.test-N line has a replayed mistake', allk == cov, set(allk) ^ set(cov))
check('E: no byKey.error line (it would never show a run-time mistake)', not any('error' in (it.get('feedback', {}).get('byKey') or {}) for *_, it in CODE))

print(f'{N} checks, {len(FAILS)} failed')
sys.exit(1 if FAILS else 0)
