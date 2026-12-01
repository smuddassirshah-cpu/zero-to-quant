#!/usr/bin/env python3
"""Concept audit, round 2 (blind): Hypothesis Testing levels 1 to 3 (l1 to l12, review-1..3, homework-1..3,
problems-1..3, fluency-l2, fluency-l4).

Every check reads the key, slip or sentence from the JSON at run time and tests the claim, so a correct fix
passes without editing this file. A check that fails because the content is wrong stays failing and is a
finding in docs/reviews/audit-testing-1-3-r2.md. Exit 0 only when every check passes.

Run: <venv>/bin/python docs/reports/testing-L1-3-concepts-r2.py [-v]
"""
import json, math, os, re, sys
import numpy as np
from scipy import stats, integrate, optimize

HERE = os.path.dirname(os.path.abspath(__file__))
DIR = os.path.join(HERE, '..', '..', 'app', 'content', 'courses', 'testing')
VERBOSE = '-v' in sys.argv
RNG = np.random.default_rng(20261201)
N01 = stats.norm
Phi = N01.cdf
sf = N01.sf

results = []          # (tag, ok, detail)
skips = []


def J(name):
    with open(os.path.join(DIR, name + '.json'), encoding='utf-8') as fh:
        return json.load(fh)


def ck(tag, ok, detail=''):
    results.append((tag, bool(ok), detail))
    if VERBOSE or not ok:
        print(('ok   ' if ok else 'FAIL ') + tag + (('  ' + str(detail)) if detail else ''))


def strings(node):
    out = []
    if isinstance(node, str):
        out.append(node)
    elif isinstance(node, dict):
        for v in node.values():
            out.extend(strings(v))
    elif isinstance(node, list):
        for v in node:
            out.extend(strings(v))
    return out


def T(node):
    return '\n'.join(strings(node))


def tol_of(w):
    t = w.get('tol', 0)
    if isinstance(t, dict):
        if 'abs' in t:
            return float(t['abs'])
        if 'rel' in t:
            return abs(float(w.get('answer', w.get('value', 0)))) * float(t['rel'])
    return float(t or 0)


def key(tag, w, val, exact=None):
    """The graded key equals the recomputed value within the widget's own tolerance (and the exact value, when the
    key is built from rounded given figures, is also accepted)."""
    a, t = float(w['answer']), tol_of(w)
    ck(tag + ' key', abs(a - val) <= t + 1e-9, f'key {a}, recomputed {val:.6g}, tol {t}')
    if exact is not None:
        ck(tag + ' key accepts exact', abs(a - exact) <= t + 1e-9, f'key {a}, exact {exact:.6g}, tol {t}')


def slip(tag, w, sid, val):
    """The wrong[] value is the number the named mistake gives (inside that slip's own band, or equal at the
    slip's printed precision)."""
    for s in w.get('wrong', []):
        if s.get('id') == sid:
            if 'value' in s:
                v = float(s['value']); t = tol_of(s)
                dp = len(str(s['value']).split('.')[1]) if '.' in str(s['value']) else 0
                ok = abs(v - val) <= max(t, 0.5 * 10 ** (-dp)) + 1e-9
                ck(f'{tag} slip {sid}', ok, f'slip {v}, mistake gives {val:.6g}, band {t}')
            elif 'from' in s:
                ck(f'{tag} slip {sid}', s['from'] - 1e-9 <= val <= s['to'] + 1e-9, f'band {s["from"]}..{s["to"]}, mistake gives {val:.6g}')
            return
    skips.append(f'{tag}: slip {sid} not present')


def fig(tag, text, pattern, val, rel=None):
    """A printed figure, found by its context, equals the recomputed value at its printed precision."""
    m = re.search(pattern, text)
    if not m:
        skips.append(f'{tag}: pattern not found /{pattern}/')
        return
    raw = m.group(1).replace('{,}', '').replace(',', '').replace('−', '-').rstrip('.')
    p = float(raw)
    dp = len(raw.split('.')[1]) if '.' in raw else 0
    half = 0.5 * 10 ** (-dp)
    ok = abs(p - val) <= half * (1 + 1e-6) + 1e-12 if rel is None else abs(p - val) <= rel * abs(val)
    ck(f'{tag} fig {raw}', ok, f'printed {raw}, recomputed {val:.6g}')


def correct_id(w):
    return [o['id'] for o in w['options'] if o.get('correct')]


def order_allows(w, perm):
    ans = w['answer']
    if perm == ans:
        return True
    if 'after' in w:
        pos = {x: i for i, x in enumerate(perm)}
        return all(pos[a] > pos[b] for a, bs in w['after'].items() for b in bs)
    same = w.get('same')
    if same:
        groups = same if isinstance(same[0], list) else [same]
        grp = {}
        for gi, g in enumerate(groups):
            for x in g:
                grp[x] = gi
        return all(p == a or (p in grp and a in grp and grp[p] == grp[a]) for p, a in zip(perm, ans))
    return False


def EX(t):
    e = t['expect']
    return eval(e) if isinstance(e, str) else e


def emax(n):
    return integrate.quad(lambda x: x * n * N01.pdf(x) * N01.cdf(x) ** (n - 1), -10, 12)[0]


def binom_sf(k, n, p):
    return float(stats.binom.sf(k - 1, n, p))


# ------------------------------------------------------------------------------------------------ l1
L = J('l1-could-be-luck'); S = L['screens']; Q = L['quiz']
p14 = binom_sf(14, 20, 0.5)
fig('l1.s0', T(S[0]), r'P\(W \\ge 14\) = ([0-9.]+)', p14)
fig('l1.s0 orders', T(S[0]), r'in ([0-9,]+) different orders', math.comb(20, 14))
fig('l1.s0 P(W>=12)', T(S[0]), r'12 or more wins, ([0-9.]+)', binom_sf(12, 20, 0.5))
ck('l1.s0 one in 17', abs(1 / p14 - 17) < 0.5, 1 / p14)
ck('l1.s0 key is 1 in 17', correct_id(S[0]['widget']) == ['right'])
ck('l1.s0 more than half reach 10', binom_sf(10, 20, 0.5) > 0.5)
w = S[1]['widget']; key('l1.s1', w, p14)
slip('l1.s1', w, 'one-bar', stats.binom.pmf(14, 20, 0.5)); slip('l1.s1', w, 'rest', 1 - p14); slip('l1.s1', w, 'percent', 100 * p14)
m = re.search(r'from ([0-9]+\.[0-9]+) to ([0-9]+\.[0-9]+)', w['accept'])
if m:
    ck('l1.s1 accept band', abs(float(m.group(1)) - (w['answer'] - tol_of(w))) < 1e-9 and abs(float(m.group(2)) - (w['answer'] + tol_of(w))) < 1e-9)
exact_vals = [e['y'] for e in S[1]['canvas']['params']['exact']]
ck('l1.s1 exact line', all(abs(y - stats.binom.pmf(k, 20, 0.5)) <= 5.1e-5 for k, y in enumerate(exact_vals)))
ck('l1.s3 two-sided set', sorted(S[3]['widget']['answer'], key=lambda s: int(s[1:])) == [f'x{k}' for k in range(21) if abs(k - 10) >= 4])
for k in (7, 8, 9, 11, 12, 13):
    fig(f'l1.s3 x{k}', S[3]['feedback']['byKey'][f'x{k}'].replace('three', '3'), r'is ([0-9]) from 10', abs(k - 10))
w = S[4]['widget']; key('l1.s4', w, 2 * p14)
slip('l1.s4', w, 'one-tail', p14); slip('l1.s4', w, 'half', p14 / 2); slip('l1.s4', w, 'inside', 1 - 2 * p14)
fig('l1.s5 P(W>=10)', T(S[5]), r'P\(W \\ge 10\) = ([0-9.]+)', binom_sf(10, 20, 0.5))
fig('l1.s5 p=0.55', S[5]['explain']['text'], r'with chance ([0-9.]+), so it fits', binom_sf(10, 20, 0.55))
ck('l1.s5 three in four', abs(binom_sf(10, 20, 0.55) - 0.75) < 0.02)
ck('l1.s5 key: no evidence, not proof', correct_id(S[5]['widget']) == ['right'])
ck('l1.s2 key H0 p=0.5 vs H1 p>0.5', '= 0.5' in S[2]['widget']['options'][0]['text'] and S[2]['widget']['options'][0].get('correct'))
fig('l1.summary', L['summary']['formula']['tex'], r'= ([0-9.]+)$', p14)
w = Q[2]['widget']; key('l1.q2', w, float(stats.binom.cdf(6, 20, 0.5)))
slip('l1.q2', w, 'complement', 1 - stats.binom.cdf(6, 20, 0.5)); slip('l1.q2', w, 'both', 2 * stats.binom.cdf(6, 20, 0.5))

# ------------------------------------------------------------------------------------------------ l2
L = J('l2-measuring-surprise'); S = L['screens']; Q = L['quiz']
txt = T(S[0])
fig('l2.s0 seB', txt, r'5\\%/\\sqrt\{12\} \\approx ([0-9.]+)', 5 / math.sqrt(12))
fig('l2.s0 zB', txt, r'2/1.44 \\approx ([0-9.]+)', 2 / (5 / math.sqrt(12)))
ck('l2.s0 A more surprising', correct_id(S[0]['widget']) == ['A'] and 0.3 / 0.1 > 2 / (5 / math.sqrt(12)))
w = S[1]['widget']; key('l2.s1', w, 0.20 / 0.1)
fig('l2.s1 tail at 0.20', T(S[1]), r'tail is ([0-9.]+)', sf(2.0))
ck('l2.s1 first slider stop under 0.025 is 0.20', sf(0.19 / 0.1) > 0.025 > sf(0.20 / 0.1))
w = S[2]['widget']; se = 1 / math.sqrt(64); key('l2.s2', w, 0.25 / se)
slip('l2.s2', w, 'sigma', 0.25 / 1); slip('l2.s2', w, 'over-n', 0.25 / (1 / 64)); slip('l2.s2', w, 'times-root', 0.25 / (1 * 8))
fig('l2.s2 tail', S[2]['explain']['text'], r'chance ([0-9.]+)', sf(2))
w = S[3]['widget']; ck('l2.s3 key', abs(w['answer'] - (2 - 1.96 * 0.5)) <= w['tol'] + 1e-9)
slip('l2.s3', w, 'above', 2 + 1.96 * 0.5); slip('l2.s3', w, 'one-se', 2 - 0.5)
ck('l2.s4 middle 95%', abs(Phi(1.96) - Phi(-1.96) - 0.95) < 5e-4)
zs = {'a': 2.30, 'b': -2.10, 'c': 1.90, 'd': -1.50, 'e': 3.00, 'f': 0.08}
ck('l2.s4 multi key', sorted(o['id'] for o in S[4]['widget']['options'] if o.get('correct')) == sorted(k for k, z in zs.items() if abs(z) > 1.96))
w = S[5]['widget']; se = 1.2 / math.sqrt(400); key('l2.s5', w, 0.15 / se)
slip('l2.s5', w, 'sigma', 0.15 / 1.2); slip('l2.s5', w, 'over-n', 0.15 / (1.2 / 400)); slip('l2.s5', w, 'centre', 0.0)
w = S[7]['widget']; se = 1.2 / math.sqrt(250); key('l2.s7', w, 0.08 / se)
slip('l2.s7', w, 'sigma', 0.08 / 1.2); slip('l2.s7', w, 'over-n', 0.08 / (1.2 / 250)); slip('l2.s7', w, 'times-root', 0.08 / (1.2 * math.sqrt(250)))
fig('l2.s7 se', S[7]['explain']['text'], r'\\approx ([0-9.]+)\\%', se)
w = S[8]['widget']; se0 = math.sqrt(0.6 * 0.4 / 1000); key('l2.s8', w, 0.03 / se0)
slip('l2.s8', w, 'phat', 0.03 / math.sqrt(0.63 * 0.37 / 1000)); slip('l2.s8', w, 'no-n', 0.03 / math.sqrt(0.24))
w = Q[0]['widget']; key('l2.q0', w, (0.41 - 0.50) / (0.40 / 8)); slip('l2.q0', w, 'flipped', 1.8); slip('l2.q0', w, 'sigma', -0.09 / 0.40)
w = Q[1]['widget']; key('l2.q1', w, -5 / 2); slip('l2.q1', w, 'sign', 2.5); slip('l2.q1', w, 'percent', -0.05 / 2)
ck('l2.q2 z doubles', correct_id(Q[2]['widget']) == ['right'])
# CLT claim of s6 (Casella and Berger 5.5.3): z from skewed returns, n = 100, is close to N(0, 1)
x = RNG.exponential(1.0, size=(200000, 100)) - 1.0
z = x.mean(axis=1) / (1.0 / 10)
r = np.mean(np.abs(z) > 1.96)
ck('MC l2.s6 CLT: P(|Z|>1.96) near 0.05 for skewed data, n=100', abs(r - 0.05) < 0.006, f'{r:.4f}')
# order widget s6: mean and variance of the sample mean are independent steps, so either order is a valid argument
w = S[6]['widget']; alt = ['s2', 's1', 's3', 's4', 's5']
ck('l2.s6 order: variance-then-mean is also accepted', order_allows(w, alt), 'no same/after rule for s1, s2')

# ------------------------------------------------------------------------------------------------ l3
L = J('l3-p-value'); S = L['screens']; Q = L['quiz']
zl = 0.08 / (1.2 / math.sqrt(250))
fig('l3.s0 area', S[0]['explain']['text'], r'area is ([0-9.]+)', sf(zl))
ck('l3.s0 one in seven', abs(1 / sf(zl) - 7) < 0.5)
w = S[1]['widget']; key('l3.s1', w, N01.ppf(0.95)); slip('l3.s1', w, 'two-sided', 1.96); slip('l3.s1', w, 'tail', 0.05)
fig('l3.s1 1.64', S[1]['hints'][2]['text'], r'At 1.64 the tail is ([0-9.]+)', sf(1.64)); fig('l3.s1 1.65', S[1]['hints'][2]['text'], r'at 1.65 it is ([0-9.]+)', sf(1.65))
ck('l3.s1 accept 1.64 and 1.65', abs(1.64 - w['answer']) <= tol_of(w) and abs(1.65 - w['answer']) <= tol_of(w))
w = S[2]['widget']; key('l3.s2', w, sf(zl)); slip('l3.s2', w, 'phi', Phi(zl)); slip('l3.s2', w, 'doubled', 2 * sf(zl))
w = S[3]['widget']; key('l3.s3', w, 2 * sf(zl)); slip('l3.s3', w, 'one-tail', sf(zl)); slip('l3.s3', w, 'halved', sf(zl) / 2); slip('l3.s3', w, 'middle', 1 - 2 * sf(zl))
zf = 0.03 / math.sqrt(0.24 / 1000)
fig('l3.s4 p', S[4]['prose'], r'= ([0-9.]+)\$\.$', 2 * sf(1.936))
fig('l3.s4 one-sided', T(S[4]['widget']), r'one-sided p-value is ([0-9.]+)', sf(1.936))
fig('l3.s4 tail', S[4]['hints'][1]['text'], r'holds ([0-9.]+);', sf(1.936))
ck('l3.s4 decision', correct_id(S[4]['widget']) == ['right'] and 2 * sf(1.936) > 0.05)
ck('l3.s5 p=1 at z=0', S[5]['widget']['answer'] == 0)
ck('l3.s6 key', correct_id(S[6]['widget']) == ['right'])
txt = T(S[7])
fig('l3.s7 upper', txt, r'about ([0-9.]+)\. A two-sided', sf(-2.2)); fig('l3.s7 one', txt, r'one tail, ([0-9.]+)', Phi(-2.2)); fig('l3.s7 p', txt, r'\\Phi\(2\.2\)\) = ([0-9.]+)', 2 * sf(2.2))
w = S[8]['widget']; ns = {}; exec(w['solution'], ns)
for t in w['tests'] + w['examples']:
    ck('l3.s8 solution ' + t['call'], math.isclose(eval(t['call'], ns), EX(t), rel_tol=1e-9))
ck('l3.s8 solution is the two-sided normal p', math.isclose(ns['p_value'](-1.3), 2 * sf(1.3), rel_tol=1e-9) and math.isclose(ns['p_value'](-1.3, two_sided=False), sf(-1.3), rel_tol=1e-9))
fig('l3.s8 mutant symptom', w['mutants'][0]['symptom'], r'([0-9.]+) at', 2 * (1 - Phi(-1.936)))
fig('l3.s8 explain', S[8]['explain']['text'], r'gives ([0-9.]+):', sf(-1.054))
w = S[9]['widget']; zc = 3.5 / math.sqrt(5); key('l3.s9', w, 1 - 0.9412, exact=sf(zc))
slip('l3.s9', w, 'no-correction', sf(4 / math.sqrt(5))); slip('l3.s9', w, 'exact', p14); slip('l3.s9', w, 'phi', Phi(zc))
ck('l3.s9 corrected approximation closer than uncorrected', abs(sf(zc) - p14) < abs(sf(4 / math.sqrt(5)) - p14))
w = Q[0]['widget']; key('l3.q0', w, 1 - 0.9901, exact=sf(2.33)); slip('l3.q0', w, 'phi', 0.9901); slip('l3.q0', w, 'doubled', 2 * sf(2.33))
w = Q[1]['widget']; key('l3.q1', w, 2 * (1 - 0.9332), exact=2 * sf(1.5)); slip('l3.q1', w, 'one-tail', sf(1.5)); slip('l3.q1', w, 'middle', 1 - 2 * sf(1.5))
ck('l3.q3 decision', correct_id(Q[3]['widget']) == ['right'])

# ------------------------------------------------------------------------------------------------ l4
L = J('l4-t-test'); S = L['screens']; Q = L['quiz']
for row in S[0]['canvas']['params']['rows']:
    xb, s = float(row[1].rstrip('%')), float(row[2].rstrip('%'))
    ck(f'l4.s0 row {row[0]} t', abs(float(row[3]) - xb / (s / math.sqrt(8))) < 0.006); ck(f'l4.s0 row {row[0]} z', abs(float(row[4]) - xb / (5 / math.sqrt(8))) < 0.006)
fig('l4.s0 9.1%', S[0]['explain']['text'], r'happens ([0-9.]+)\% of the time', 100 * 2 * stats.t.sf(1.96, 7))
x = RNG.normal(0, 5, size=(400000, 8)); tt = x.mean(axis=1) / (x.std(axis=1, ddof=1) / math.sqrt(8))
r = np.mean(np.abs(tt) > 1.96)
ck('MC l4.s0 |t|>1.96 with n=8 normal months is about 9.1%, more than 5%', abs(r - 2 * stats.t.sf(1.96, 7)) < 0.003 and r > 0.05, f'{r:.4f}')
w = S[1]['widget']; key('l4.s1', w, stats.t.sf(1.96, 9)); slip('l4.s1', w, 'normal', sf(1.96)); slip('l4.s1', w, 'two', 2 * stats.t.sf(1.96, 9)); slip('l4.s1', w, 'df10', stats.t.sf(1.96, 10))
fig('l4.s1 both tails', S[1]['explain']['text'], r'Both tails hold ([0-9.]+)', 2 * stats.t.sf(1.96, 9))
w = S[2]['widget']; t2 = 1.2 / (1.5 / math.sqrt(10)); key('l4.s2', w, t2)
slip('l4.s2', w, 's', 1.2 / 1.5); slip('l4.s2', w, 'root-df', 1.2 / (1.5 / 3)); slip('l4.s2', w, 'over-n', 1.2 / (1.5 / 10))
fig('l4.s2 tail', S[2]['explain']['text'], r'beyond 2.530 is ([0-9.]+)', stats.t.sf(t2, 9))
w = S[3]['widget']; ck('l4.s3 key', abs(w['answer'] - stats.t.ppf(0.975, 9)) <= w['tol'])
fig('l4.s3 2.26', S[3]['hints'][2]['text'], r'is ([0-9.]+) at 2.26', stats.t.sf(2.26, 9)); fig('l4.s3 2.27', S[3]['hints'][2]['text'], r'and ([0-9.]+) at 2.27', stats.t.sf(2.27, 9))
fig('l4.s3 p', S[3]['explain']['text'], r'p-value is ([0-9.]+)', 2 * stats.t.sf(t2, 9))
w = S[4]['widget']; key('l4.s4', w, 2 * stats.t.sf(1.96, 1)); slip('l4.s4', w, 'one-tail', stats.t.sf(1.96, 1)); slip('l4.s4', w, 'normal', 0.05)
fig('l4.s4 cutoff', S[4]['explain']['text'], r'cut-off is ([0-9.]+)', stats.t.ppf(0.975, 1))
for row in S[5]['canvas']['params']['rows']:
    if row[1]:
        ck(f'l4.s5 cutoff df {row[1]}', abs(float(row[2]) - stats.t.ppf(0.975, int(row[1]))) < 6e-4)
fig('l4.s5 p30', S[5]['explain']['text'], r'p-value is ([0-9.]+); with', 2 * stats.t.sf(2.1, 29)); fig('l4.s5 p10', S[5]['explain']['text'], r'it is ([0-9.]+)\.', 2 * stats.t.sf(2.1, 9))
t6 = 1.0 / (1.3 / math.sqrt(8))
fig('l4.s6 t', S[6]['prose'], r'= ([0-9.]+)\$\. She', t6); txt = T(S[6])
fig('l4.s6 cut7', txt, r'freedom the cut-off is ([0-9.]+)\n', stats.t.ppf(0.975, 7)); fig('l4.s6 cut8', txt, r'8 degrees of freedom the cut-off is ([0-9.]+)', stats.t.ppf(0.975, 8))
fig('l4.s6 one tail', txt, r'one side only: ([0-9.]+)', stats.t.sf(t6, 7)); fig('l4.s6 normal', txt, r'would give ([0-9.]+) and', 2 * sf(t6))
w = S[8]['widget']; ns = {}; exec(w['solution'], ns)
for t in w['tests']:
    ck('l4.s8 solution ' + t['call'], math.isclose(eval(t['call'], ns), EX(t), rel_tol=1e-9, abs_tol=1e-12))
fig('l4.s8 normal p', S[8]['explain']['text'], r'would give \$p = ([0-9.]+)\$', 2 * sf(0.9 / (2.5 / math.sqrt(12))))
w = S[9]['widget']; key('l4.s9', w, 0.8 * math.sqrt(5)); slip('l4.s9', w, 'times-t', 0.8 * 5); slip('l4.s9', w, 'over-root', 0.8 / math.sqrt(5)); slip('l4.s9', w, 'sr', 0.8)
fig('l4.s9 years', S[9]['explain']['text'], r'= ([0-9.]+)\$ years', (2 / 0.8) ** 2)
ck('l4.s9 monthly Sharpe times sqrt 12 is the t statistic', abs(0.36 * math.sqrt(12) - 0.9 / (2.5 / math.sqrt(12))) < 1e-9)
ck('l4.q0 df', Q[0]['widget']['answer'] == 14)
fig('l4.q2 cut', Q[2]['prose'], r'freedom is ([0-9.]+)\.', stats.t.ppf(0.975, 24)); fig('l4.q3 cut', Q[3]['prose'], r'is ([0-9.]+)\.', stats.t.ppf(0.975, 399))
# t_{n-1} is exact for normal data and off for skewed data with small n (the summary note); this is why the small-n
# items below must say "normal"
def t_reject(draw, n, reps=400000):
    x = draw((reps, n)); t = x.mean(axis=1) / (x.std(axis=1, ddof=1) / math.sqrt(n))
    return float(np.mean(np.abs(t) > stats.t.ppf(0.975, n - 1)))
rn = t_reject(lambda sh: RNG.normal(0, 1, sh), 6); rs = t_reject(lambda sh: RNG.exponential(1, sh) - 1, 6)
ck('MC l4 t test holds 5% for normal data, n=6', abs(rn - 0.05) < 0.003, f'{rn:.4f}')
ck('MC l4 t test is well off 5% for skewed data, n=6 (summary note)', rs > 0.08, f'{rs:.4f}')
# s7: "with sigma known, z is N(0, 1)" is exact only for normal data; elsewhere the course says "close to"
sent = [s for s in re.split(r'(?<=[.)]) ', S[7]['prose']) if 'known' in s][:1]
ck('l4.s7 known-sigma z statement carries "close to" or "normal"', bool(sent) and ('close' in sent[0] or 'normal' in sent[0]), sent[0][:90] if sent else '')
x = RNG.exponential(1.0, size=(400000, 8)) - 1.0; z = x.mean(axis=1) / (1 / math.sqrt(8))
ck('MC l4.s7 known-sigma z is not exactly N(0,1) for skewed data, n=8', abs(np.mean(z > 1.645) - 0.05) > 0.004, f'{np.mean(z > 1.645):.4f}')

# ------------------------------------------------------------------------------------------------ l5
L = J('l5-two-ways-wrong'); S = L['screens']; Q = L['quiz']
ck('l5.s0 mistakes', sorted(S[0]['widget']['answer']) == ['r0c1', 'r1c2'])
rows = S[2]['widget']['rows']; c, mm = 1.645, 2.5
for (i, j, v) in [(0, 1, sf(c)), (0, 2, sf(c - mm)), (1, 1, Phi(c)), (1, 2, Phi(c - mm))]:
    ck(f'l5.s2 cell r{i}c{j}', abs(rows[i][j]['answer'] - v) <= rows[i][j]['tol']['abs'], f'{rows[i][j]["answer"]} vs {v:.4f}')
ck('l5.s3 alpha=0 gives beta=1', correct_id(S[3]['widget']) == ['one'])
w = S[4]['widget']; c10 = mm + N01.ppf(0.10); ck('l5.s4 key', abs(w['answer'] - c10) <= w['tol'], f'{c10:.4f}')
fig('l5.s4 alpha', S[4]['explain']['text'], r'to ([0-9.]+)\. One', sf(c10))
w = S[5]['widget']; key('l5.s5', w, Phi(2.326 - mm)); slip('l5.s5', w, 'power', sf(2.326 - mm)); slip('l5.s5', w, 'alpha', 0.01); slip('l5.s5', w, 'old', Phi(c - mm))
ck('l5.s5 more than doubled', Phi(2.326 - mm) / Phi(c - mm) > 2)
w = S[6]['widget']; key('l5.s6', w, (0.05 * 900 + 0.2 * 100) / 1000)
slip('l5.s6', w, 'five', 0.05); slip('l5.s6', w, 'only-type-one', 45 / 1000); slip('l5.s6', w, 'only-type-two', 20 / 1000); slip('l5.s6', w, 'share-of-trades', 45 / 125)
fig('l5.s7', S[7]['explain']['text'], r'that is ([0-9.]+)\.', sf(c - mm))
ck('l5.s8 order is a chain', S[8]['widget']['answer'] == ['s1', 's2', 's3', 's4', 's5'])
A = 0.05 * 9980 * 4 + 0.20 * 20 * 250; B = 0.01 * 9980 * 4 + 0.43 * 20 * 250
fig('l5.s9 A', S[9]['explain']['text'], r'missed fraud: £([0-9,]+)\.', A); fig('l5.s9 B', S[9]['explain']['text'], r'£2,150: £([0-9,.]+[0-9])', B)
ck('l5.s9 B cheaper', correct_id(S[9]['widget']) == ['b'] and B < A)
w = Q[2]['widget']; key('l5.q2', w, Phi(1.645 - 3)); slip('l5.q2', w, 'power', sf(1.645 - 3))
w = Q[3]['widget']; key('l5.q3', w, (0.05 * 180 + 0.5 * 20) / 200); slip('l5.q3', w, 'five', 0.05); slip('l5.q3', w, 'type1', 9 / 200)
z1 = RNG.normal(mm, 1, 400000); z0 = RNG.normal(0, 1, 400000)
ck('MC l5 alpha and beta at cut-off 1.645', abs(np.mean(z0 > c) - 0.05) < 0.003 and abs(np.mean(z1 <= c) - Phi(c - mm)) < 0.003)

# ------------------------------------------------------------------------------------------------ l6
L = J('l6-power'); S = L['screens']; Q = L['quiz']
pw = lambda n, d=0.2, s=1.0, za=1.645: float(Phi(d * math.sqrt(n) / s - za))
fig('l6.s0', S[0]['explain']['text'], r'= ([0-9.]+)\$\. With', pw(25))
txt = T(S[1]['widget'])
fig('l6.s1 40', txt, r'near ([0-9.]+)\. Keep', pw(40)); fig('l6.s1 100', txt, r'about ([0-9.]+)\. You', pw(100)); fig('l6.s1 400', txt, r'chance is ([0-9.]+)\. 80', pw(400))
ck('l6.s1 155 is the first n at 80%', pw(154) < 0.80 <= pw(155))
w = S[2]['widget']; key('l6.s2', w, pw(100)); slip('l6.s2', w, 'beta', 1 - pw(100)); slip('l6.s2', w, 'no-cutoff', Phi(2)); slip('l6.s2', w, 'alpha', 0.05)
w = S[3]['widget']; key('l6.s3', w, pw(100, d=0)); slip('l6.s3', w, 'zero', 0); slip('l6.s3', w, 'keep', 0.95); slip('l6.s3', w, 'old', pw(100))
w = S[4]['widget']; n80 = ((1.645 + 0.842) / 0.2) ** 2; key('l6.s4', w, math.ceil(n80))
slip('l6.s4', w, 'no-square', (1.645 + 0.842) / 0.2); slip('l6.s4', w, 'no-zbeta', (1.645 / 0.2) ** 2); slip('l6.s4', w, 'flipped', ((1.645 + 0.842) * 0.2) ** 2); slip('l6.s4', w, 'rounded-down', math.floor(n80))
fig('l6.s4 power 155', S[4]['explain']['canvas']['caption'], r'power = ([0-9.]+)', pw(155))
fig('l6.s5 beta', T(S[5]), r'missed ([0-9]+)\% of the time', 100 * (1 - pw(25)))
w = S[6]['widget']; key('l6.s6', w, (1.645 + 0.842) ** 2); slip('l6.s6', w, 'no-square', 1.645 + 0.842); slip('l6.s6', w, 'sum-squares', 1.645 ** 2 + 0.842 ** 2)
fig('l6.s6 unrounded', S[6]['explain']['text'], r'or ([0-9.]+) with unrounded', (N01.ppf(0.95) + N01.ppf(0.80)) ** 2)
w = S[8]['widget']; ns = {}; exec(w['solution'].split('for n in')[0], ns)
for t in w['tests']:
    ck('l6.s8 solution ' + t['call'], math.isclose(eval(t['call'], ns), EX(t), rel_tol=1e-9))
ck('l6.s8 printed powers', all(f'{pw(n):.3f}' in S[8]['explain']['text'] for n in (25, 100, 155, 400)))
w = S[9]['widget']; key('l6.s9', w, 6.18 * 400, exact=(N01.ppf(0.95) + N01.ppf(0.80)) ** 2 * 400)
slip('l6.s9', w, 'no-square', 6.18 * 20); slip('l6.s9', w, 'root', math.sqrt(6.18 * 400)); slip('l6.s9', w, 'flipped', 6.18 * 0.05 ** 2)
fig('l6.s9 years', S[9]['explain']['text'], r'about ([0-9.]+) years', 2472 / 252); fig('l6.s9 400 days', S[9]['explain']['canvas']['caption'], r'power = ([0-9.]+)', pw(400, d=0.05))
w = Q[0]['widget']; key('l6.q0', w, pw(200)); slip('l6.q0', w, 'doubled', 2 * 0.639); slip('l6.q0', w, 'old', pw(100)); slip('l6.q0', w, 'beta', 1 - pw(200))
w = Q[1]['widget']; key('l6.q1', w, 6.18 * 0.24 / 0.01 ** 2); slip('l6.q1', w, 'no-square', 6.18 * math.sqrt(0.24) / 0.01); slip('l6.q1', w, 'delta-unsquared', 6.18 * 0.24 / 0.01)
nq = Q[1]['widget']['answer']; pfill = sf((0.60 + 1.645 * math.sqrt(0.24 / nq) - 0.61) / math.sqrt(0.61 * 0.39 / nq))
ck('l6.q1 fill-rate n gives about 80% power with the exact binomial sds', abs(pfill - 0.80) < 0.01, f'{pfill:.4f}')
w = Q[2]['widget']; key('l6.q2', w, 400 * 4); slip('l6.q2', w, 'doubled', 800); slip('l6.q2', w, 'halved', 200)
fig('l6.q3', T(Q[3]), r'= ([0-9.]+)\$\n', pw(100, za=1.282))
# Monte Carlo power of the z test on real samples (Casella and Berger 8.3.1)
for n in (25, 155):
    xb = RNG.normal(0.2, 1 / math.sqrt(n), 400000); r = np.mean(xb / (1 / math.sqrt(n)) > 1.645)
    ck(f'MC l6 power at n={n}', abs(r - pw(n)) < 0.004, f'{r:.4f} vs {pw(n):.4f}')
xb = RNG.normal(0.0, 1 / 10, 400000)
ck('MC l6.s3 power equals alpha when delta = 0', abs(np.mean(xb * 10 > 1.645) - 0.05) < 0.003)
# order widget s7: "under H1, z = shift + Z" and "power = P(z > z_alpha | H1)" are independent starting lines
w = S[7]['widget']
ck('l6.s7 order: shifted statistic before the definition is also accepted', order_allows(w, ['s2', 's1', 's3', 's4']), 'no same/after rule for s1, s2')

# ------------------------------------------------------------------------------------------------ l7
L = J('l7-what-p-is-not'); S = L['screens']; Q = L['quiz']
ppv = lambda b, power=0.8, a=0.05: power * b / (power * b + a * (1 - b))
ck('l7.s0 true statements', sorted(S[0]['widget']['answer']) == ['r0', 'r4'])
fig('l7.s1 30%', S[1]['explain']['text'], r'([0-9]+) of the 275', 1000 * 0.3 * 0.8); fig('l7.s1 1%', S[1]['explain']['text'], r'only 8 of ([0-9.]+)', 8 + 990 * 0.05)
w = S[2]['widget']; key('l7.s2', w, 1 - ppv(0.1)); slip('l7.s2', w, 'alpha', 0.05); slip('l7.s2', w, 'real', ppv(0.1)); slip('l7.s2', w, 'prior', 0.9)
w = S[3]['widget']; key('l7.s3', w, ppv(0.01)); slip('l7.s3', w, 'one-minus-p', 0.95); slip('l7.s3', w, 'old', ppv(0.1)); slip('l7.s3', w, 'power', 0.8)
ck('l7.s3 six passes in seven are noise', abs((1 - ppv(0.01)) - 6 / 7) < 0.01)
ck('l7.s4 one-sided p of 1.655 and 1.635', abs(sf(1.655) - 0.049) < 5e-4 and abs(sf(1.635) - 0.051) < 5e-4)
w = S[5]['widget']; z5 = 0.0001 / (0.01 / math.sqrt(100000)); key('l7.s5', w, z5)
slip('l7.s5', w, 'no-n', 0.0001 / 0.01); slip('l7.s5', w, 'n-not-root', 0.0001 / (0.01 / 100000)); slip('l7.s5', w, 'percent-mix', 0.01 / (0.01 / math.sqrt(100000)))
fig('l7.s5 p', S[5]['explain']['text'], r'p \\approx ([0-9.]+)', sf(z5))
ck('l7.s5 stock-days are said to be treated as independent', 'independent' in S[5]['prose'] + S[5]['explain']['text'], 'the z of 3.16 needs 100,000 independent observations')
# what pooling correlated stock-days does: 100 days x 1,000 stocks with a common daily factor (cross-sectional rho 0.1)
days, stocks, rho = 100, 1000, 0.1
f = RNG.normal(0, 1, (4000, days, 1)); e = RNG.normal(0, 1, (4000, days, 40))   # 40 stocks stand in for the cross-section mean
m = (math.sqrt(rho) * f[:, :, 0] + math.sqrt(1 - rho) * RNG.normal(0, 1, (4000, days)) / math.sqrt(stocks)).mean(axis=1)
zn = m / (1 / math.sqrt(days * stocks)); r = np.mean(np.abs(zn) > 1.96)
ck('MC l7.s5 naive z on pooled correlated stock-days rejects far above 5% under H0', r > 0.5, f'{r:.3f}')
w = S[7]['widget']; key('l7.s7', w, ppv(0.2, power=0.5)); slip('l7.s7', w, 'one-minus-alpha', 0.95); slip('l7.s7', w, 'power', 0.5); slip('l7.s7', w, 'no-prior', 10 / 11)
fig('l7.s8', S[8]['explain']['text'], r'= ([0-9.]+)\$', 1 - 0.95 ** 20)
ck('l7.s9 multi key', sorted(o['id'] for o in S[9]['widget']['options'] if o.get('correct')) == ['oos', 'size', 'tries'])
w = Q[1]['widget']; key('l7.q1', w, ppv(0.2)); slip('l7.q1', w, 'one-minus-alpha', 0.95); slip('l7.q1', w, 'prior', 0.2)
ck('l7.q2 both z = 3', abs(0.3 * 10 - 3) < 1e-9 and abs(0.003 * 1000 - 3) < 1e-9 and round(sf(3), 3) == 0.001)
real = RNG.random(2000000) < 0.1; sig = np.where(real, RNG.random(2000000) < 0.8, RNG.random(2000000) < 0.05)
ck('MC l7 P(H0 | significant) = 0.36 at a 10% base rate', abs(np.mean(~real[sig]) - 0.36) < 0.005, f'{np.mean(~real[sig]):.4f}')

# ------------------------------------------------------------------------------------------------ l8
L = J('l8-two-groups'); S = L['screens']; Q = L['quiz']
se60 = math.sqrt((41 ** 2 + 28 ** 2) / 60)
ck('l8.s1 se param', abs(S[1]['canvas']['params']['params']['se'] - se60) < 1e-4)
txt = T(S[1])
fig('l8.s1 t60', txt, r't = ([0-9.]+)\$\. The gap', 9.3 / se60); fig('l8.s1 se110', txt, r'SE\} = ([0-9.]+)', math.sqrt(2465 / 110)); fig('l8.s1 t250', txt, r'near ([0-9.]+), well', 9.3 / math.sqrt(2465 / 250))
ck('l8.s1 110 days gives t = 1.96', abs(9.3 / math.sqrt(2465 / 110) - 1.96) < 0.01)
w = S[2]['widget']; tw = 9300 / math.sqrt(41000 ** 2 / 60 + 28000 ** 2 / 60); key('l8.s2', w, tw)
slip('l8.s2', w, 'no-n', 9300 / math.sqrt(41000 ** 2 + 28000 ** 2)); slip('l8.s2', w, 'added-sds', 9300 / ((41000 + 28000) / math.sqrt(60))); slip('l8.s2', w, 'a-alone', 12400 / (41000 / math.sqrt(60)))
v1, v2 = 41000 ** 2 / 60, 28000 ** 2 / 60; dfw = (v1 + v2) ** 2 / (v1 ** 2 / 59 + v2 ** 2 / 59)
fig('l8.s2 df', S[2]['explain']['text'], r'With ([0-9]+) degrees', dfw); fig('l8.s2 p', S[2]['explain']['text'], r'\$p\$ is ([0-9.]+)', 2 * stats.t.sf(tw, dfw))
ck('l8.s3 identical samples', correct_id(S[3]['widget']) == ['right'])
pts = S[4]['canvas']['state']['points']
old = np.array([p['y'] for p in pts if p['id'].startswith('po')]); new = np.array([p['y'] for p in pts if p['id'].startswith('pn')]); d = old - new
ck('l8.s4 data match the stated mean and sd', abs(d.mean() - 0.95) < 5e-3 and abs(d.std(ddof=1) - 0.707) < 5e-4)
w = S[4]['widget']; tp = 0.95 / (0.707 / math.sqrt(8)); key('l8.s4', w, tp)
slip('l8.s4', w, 'no-root-n', 0.95 / 0.707); slip('l8.s4', w, 'n-not-root', 0.95 / (0.707 / 8)); slip('l8.s4', w, 'unpaired', stats.ttest_ind(old, new, equal_var=False).statistic)
txt = S[4]['explain']['text']
fig('l8.s4 p paired', txt, r'p = ([0-9.]+)\$ with 7', stats.ttest_rel(old, new).pvalue); fig('l8.s4 p unpaired', txt, r'p = ([0-9.]+)\$\. The two', stats.ttest_ind(old, new, equal_var=False).pvalue)
fig('l8.s7 correlation', S[7]['explain']['text'], r'correlation ([0-9.]+)', np.corrcoef(old, new)[0, 1])
ck('l8.s4 small-sample paired t (n = 8, p from t_7) states normal differences', 'normal' in S[4]['prose'] + S[4]['question'] + S[4]['explain']['text'], 'p = 0.007 with 7 df is exact only for normal differences')
txt = T(S[5])
fig('l8.s5 pA', txt, r'has \$p = ([0-9.]+)\$ and desk B', 2 * stats.t.sf(12400 / (41000 / math.sqrt(60)), 59)); fig('l8.s5 pB', txt, r"B's has \$p = ([0-9.]+)\$", 2 * stats.t.sf(3100 / (28000 / math.sqrt(60)), 59))
w = S[8]['widget']; ns = {}; exec(w['prelude'], ns); exec(w['solution'].split('print(')[0], ns)
a, b = np.array(ns['desk_a']), np.array(ns['desk_b']); res = stats.ttest_ind(a, b, equal_var=False)
for t in w['tests']:
    ck('l8.s8 solution ' + t['call'][:28], math.isclose(eval(t['call'], ns), EX(t), rel_tol=1e-9, abs_tol=1e-12))
ck('l8.s8 data match the lesson (means 12,400 and 3,100, sds 41,000 and 28,000)', abs(a.mean() - 12400) < 1 and abs(b.mean() - 3100) < 1 and abs(a.std(ddof=1) - 41000) < 5 and abs(b.std(ddof=1) - 28000) < 5)
txt = S[8]['explain']['text']
fig('l8.s8 stat', txt, r'statistic=([0-9.]+)', res.statistic); fig('l8.s8 p', txt, r'pvalue=([0-9.]+)', res.pvalue); fig('l8.s8 df', txt, r'df=([0-9.]+)', res.df)
# "with equal sizes a pooled test gives the same t; pooling only changes t when sizes and variances both differ"
def pooled(m1, s1, n1, m2, s2, n2):
    sp2 = ((n1 - 1) * s1 ** 2 + (n2 - 1) * s2 ** 2) / (n1 + n2 - 2); return (m1 - m2) / math.sqrt(sp2 * (1 / n1 + 1 / n2))
def welch(m1, s1, n1, m2, s2, n2):
    return (m1 - m2) / math.sqrt(s1 ** 2 / n1 + s2 ** 2 / n2)
ck('l8.s8 pooled = Welch t for equal sizes, and for equal variances', abs(pooled(4, 5, 30, 1, 1, 30) - welch(4, 5, 30, 1, 1, 30)) < 1e-12 and abs(pooled(4, 2, 10, 1, 2, 40) - welch(4, 2, 10, 1, 2, 40)) < 1e-12 and abs(pooled(4, 5, 10, 1, 1, 40) - welch(4, 5, 10, 1, 1, 40)) > 1)
w = Q[0]['widget']; key('l8.q0', w, welch(4, 5, 10, 1, 1, 40)); slip('l8.q0', w, 'pooled', pooled(4, 5, 10, 1, 1, 40)); slip('l8.q0', w, 'no-n', 3 / math.sqrt(26))
dfq = (2.5 + 0.025) ** 2 / (2.5 ** 2 / 9 + 0.025 ** 2 / 39)
fig('l8.q0 p welch', Q[0]['explain']['text'], r'p = ([0-9.]+)\$\. Pooling', 2 * stats.t.sf(welch(4, 5, 10, 1, 1, 40), dfq)); fig('l8.q0 p pooled', Q[0]['explain']['text'], r'3.62, \$p = ([0-9.]+)', 2 * stats.t.sf(pooled(4, 5, 10, 1, 1, 40), 48))
ck('l8.q0 Welch p with 10 noisy days (9 df) states normal data', 'normal' in Q[0]['prose'] + Q[0]['explain']['text'], 'p = 0.09 comes from a t curve with about 9 df')
w = Q[2]['widget']; key('l8.q2', w, welch(0.08, 1.1, 250, 0.03, 0.9, 250)); slip('l8.q2', w, 'added-sds', 0.05 / ((1.1 + 0.9) / math.sqrt(250))); slip('l8.q2', w, 'p-alone', 0.08 / (1.1 / math.sqrt(250)))
w = Q[3]['widget']; key('l8.q3', w, math.sqrt(4 + 4 - 2 * 0.9 * 4)); slip('l8.q3', w, 'independent', math.sqrt(8)); slip('l8.q3', w, 'variance', 0.8)
# Monte Carlo: pooled test over-rejects when the small group is the noisy one; Welch holds its level (Welch 1947)
x1 = RNG.normal(0, 5, (200000, 10)); x2 = RNG.normal(0, 1, (200000, 40))
m1, m2, s1, s2 = x1.mean(1), x2.mean(1), x1.var(1, ddof=1), x2.var(1, ddof=1)
tw_ = (m1 - m2) / np.sqrt(s1 / 10 + s2 / 40); dfw_ = (s1 / 10 + s2 / 40) ** 2 / ((s1 / 10) ** 2 / 9 + (s2 / 40) ** 2 / 39)
tp_ = (m1 - m2) / np.sqrt((9 * s1 + 39 * s2) / 48 * (1 / 10 + 1 / 40))
rw, rp = np.mean(2 * stats.t.sf(np.abs(tw_), dfw_) < 0.05), np.mean(2 * stats.t.sf(np.abs(tp_), 48) < 0.05)
ck('MC l8.q0 Welch holds 5%; pooled far above it when the small group is noisy', abs(rw - 0.05) < 0.01 and rp > 0.2, f'welch {rw:.3f}, pooled {rp:.3f}')
# Monte Carlo: pairing raises power when partners share noise (s4, s6, quiz 1)
common = RNG.normal(0, 3, (100000, 8)); xo = common + RNG.normal(0, 0.5, (100000, 8)) + 0.95; xn = common + RNG.normal(0, 0.5, (100000, 8))
dd = xo - xn; tpair = dd.mean(1) / (dd.std(1, ddof=1) / math.sqrt(8)); tun = (xo.mean(1) - xn.mean(1)) / np.sqrt(xo.var(1, ddof=1) / 8 + xn.var(1, ddof=1) / 8)
ck('MC l8 paired test has far more power than the unpaired one on shared-noise pairs', np.mean(np.abs(tpair) > stats.t.ppf(0.975, 7)) > 0.8 and np.mean(np.abs(tun) > 2.2) < 0.2)

# ------------------------------------------------------------------------------------------------ l9
L = J('l9-twenty-tests'); S = L['screens']; Q = L['quiz']
vals = S[0]['canvas']['state']['values']
ck('l9.s0 one bar above 1.96, signal 18', [k for k, v in vals.items() if v > 1.96] == ['x18'])
fig('l9.s0 p', S[0]['canvas']['state']['caption'], r'p = ([0-9.]+)', 2 * sf(vals['x18']))
w = S[1]['widget']; fw = lambda n, a=0.05: 1 - (1 - a) ** n; key('l9.s1', w, fw(20))
slip('l9.s1', w, 'one-bar', stats.binom.pmf(1, 20, 0.05)); slip('l9.s1', w, 'none', 0.95 ** 20); slip('l9.s1', w, 'alpha', 0.05)
cells = S[2]['canvas']['params']['cells']
passing = sorted(f'r{i + 1}c{j + 1}' for i, r in enumerate(cells) for j, c in enumerate(r) if float(c) < 0.05)
ck('l9.s2 tap key is every cell below 0.05', sorted(S[2]['widget']['answer']) == passing, passing)
for k, line in S[2]['feedback']['byKey'].items():
    i, j = map(int, re.match(r'r(\d+)c(\d+)', k).groups()); fig(f'l9.s2 {k}', line, r'p = ([0-9.]+)', float(cells[i - 1][j - 1]))
import random as _random
_random.seed(30); ck('l9.s2 grid is Python random, seed 30', [f'{_random.random():.2f}' for _ in range(100)] == [c for r in cells for c in r])
w = S[3]['widget']; key('l9.s3', w, fw(20)); slip('l9.s3', w, 'added', 20 * 0.05); slip('l9.s3', w, 'none', 0.95 ** 20); slip('l9.s3', w, 'alpha', 0.05)
w = S[4]['widget']; nmin = next(n for n in range(1, 100) if fw(n) > 0.5)
ck('l9.s4 key', w['points'][0]['target']['x'] == nmin, nmin)
txt = T(S[4])
fig('l9.s4 13', txt, r'At 13 tests the FWER is ([0-9.]+)', fw(13)); fig('l9.s4 14', txt, r'at 14 it is ([0-9.]+)', fw(14)); fig('l9.s4 10', txt, r'At 10 tests the FWER is ([0-9.]+)', fw(10)); fig('l9.s4 N', txt, r'= ([0-9.]+)\$\. So from', math.log(0.5) / math.log(0.95))
ck('l9.s4 drag point snaps to whole N and the wrong regions hold 13, 20 and 10', S[4]['canvas']['state']['points'][0].get('snapX') == 1 and all(r['region']['x'][0] < n < r['region']['x'][1] for r, n in zip(w['wrong'], (13, 20, 10))))
ck('l9.s5 N=1', correct_id(S[5]['widget']) == ['right']); fig('l9.s5 two', T(S[5]['widget']), r'\n(0\.0975)\n', fw(2))
w = S[6]['widget']; key('l9.s6', w, fw(20, 0.02)); slip('l9.s6', w, 'single', 0.02); slip('l9.s6', w, 'added', 0.4); slip('l9.s6', w, 'none', 0.98 ** 20)
ck('l9.s6 the product rule is used with independence stated', 'independent' in S[6]['prose'] + S[6]['question'], '1 - 0.98^20 needs 20 independent tests')
ck('l9.s10 the product rule is used with independence stated', 'independent' in S[10]['prose'] + S[10]['question'], '1 - 0.95^50 needs 50 independent backtests')
w = S[8]['widget']; ns = {}; exec(w['prelude'], ns); exec(w['solution'].split('rng = ')[0], ns)
for t in w['tests']:
    ck('l9.s8 solution ' + t['call'][:34], eval(t['call'], ns) == EX(t) or math.isclose(eval(t['call'], ns), EX(t), rel_tol=1e-9))
ps = sorted(ns['p_value'](x) for x in ns['_noise'](15))
fig('l9.s8 smallest p', S[8]['canvas']['state']['caption'], r'it is ([0-9.]+)\)', ps[0]); fig('l9.s8 next p', S[8]['canvas']['state']['caption'], r'next smallest is ([0-9.]+)', ps[1])
cnt = [ns['count_significant'](ns['_noise'](s)) for s in range(1000, 4000)]
ck('MC l9.s8 about 64% of seeded families of 20 give at least one pass; one pass is the most common count', abs(np.mean(np.array(cnt) >= 1) - fw(20)) < 0.03 and np.bincount(cnt).argmax() in (0, 1) and stats.binom.pmf(1, 20, 0.05) > stats.binom.pmf(0, 20, 0.05))
w = S[9]['widget']; ck('l9.s9 paths', w['answer'] == 2 ** 4); fig('l9.s9 fwer', S[9]['explain']['text'], r'0\.95\^\{16\} = ([0-9.]+)', fw(16))
w = S[10]['widget']; key('l9.s10', w, fw(50)); slip('l9.s10', w, 'single', 0.05); slip('l9.s10', w, 'count', 2.5); slip('l9.s10', w, 'none', 0.95 ** 50); slip('l9.s10', w, 'brochure', 0.03)
w = Q[0]['widget']; key('l9.q0', w, 5); slip('l9.q0', w, 'fwer', fw(100))
w = Q[1]['widget']; key('l9.q1', w, fw(10)); slip('l9.q1', w, 'added', 0.5); slip('l9.q1', w, 'none', 0.95 ** 10)
w = Q[3]['widget']; key('l9.q3', w, fw(20, 0.01)); slip('l9.q3', w, 'added', 0.2); slip('l9.q3', w, 'five', fw(20))
# Monte Carlo: FWER of independent tests; overlapping (equicorrelated) tests give a lower rate that is still far above 5%
def fwer_corr(n, rho, cut, reps=200000):
    f = RNG.normal(0, 1, (reps, 1)); z = math.sqrt(rho) * f + math.sqrt(1 - rho) * RNG.normal(0, 1, (reps, n))
    return float(np.mean((np.abs(z) > cut).any(axis=1)))
r0 = fwer_corr(20, 0.0, 1.96); ck('MC l9 FWER of 20 independent 5% tests is 0.64', abs(r0 - fw(20)) < 0.006, f'{r0:.4f}')
r5, r9 = fwer_corr(16, 0.5, 1.96), fwer_corr(16, 0.9, 1.96)
ck('MC l9.s9 sixteen overlapping paths: FWER below 0.56 but far above 5% (rho 0.5 and 0.9)', 0.10 < r9 < r5 < fw(16), f'rho .5 {r5:.3f}, rho .9 {r9:.3f}')
r6 = fwer_corr(20, 0.5, N01.ppf(0.99))
ck('MC l9.s6 with correlated indicators the smallest-p chance is not 0.332 (so independence must be stated)', abs(r6 - fw(20, 0.02)) > 0.05, f'rho .5 gives {r6:.3f}')

# ------------------------------------------------------------------------------------------------ l10
L = J('l10-correcting'); S = L['screens']; Q = L['quiz']
w = S[0]['widget']; grid = [round(k * 0.0005, 4) for k in range(0, 101)]
ck('l10.s0 key is the largest slider stop with family chance <= 0.05', abs(w['answer'] - max(t for t in grid if fw(20, t) <= 0.05)) < 1e-9)
fig('l10.s0 0.0025', S[0]['explain']['text'], r'= ([0-9.]+)\$\. The next', fw(20, 0.0025)); fig('l10.s0 0.003', S[0]['explain']['text'], r'gives ([0-9.]+)\.', fw(20, 0.003))
sid = lambda n, a=0.05: 1 - (1 - a) ** (1 / n)
fig('l10.s1 sidak20', S[1]['prose'], r': ([0-9.]+) for', sid(20))
w = S[1]['widget']; key('l10.s1', w, 0.05 / 50); slip('l10.s1', w, 'times', 0.05 * 50); slip('l10.s1', w, 'twenty', 0.05 / 20)
fig('l10.s1 fwer', S[1]['explain']['text'], r'= ([0-9.]+)\$\. Šidák', fw(50, 0.001)); fig('l10.s1 sidak50', S[1]['explain']['text'], r'allow ([0-9.]+)', sid(50))
pv = [float(r[2]) for r in S[2]['canvas']['params']['rows']]
def bh(p, q):
    o = sorted(p); k = 0
    for r, x in enumerate(o, 1):
        if x <= r * q / len(p) + 1e-15: k = r
    return k
ck('l10.s2 Bonferroni rejects', S[2]['widget']['answer'] == [f'r{i}' for i, x in enumerate(pv) if x <= 0.05 / 8])
for i, row in enumerate(S[3]['widget']['rows']):
    ck(f'l10.s3 bar {i + 1}', abs(row[2]['answer'] - (i + 1) * 0.05 / 8) < 1e-9)
ck('l10.s4 BH rejects', S[4]['widget']['answer'] == [f'p{i + 1}' for i in range(bh(pv, 0.05))], bh(pv, 0.05))
ck('l10.s5 key: average share', correct_id(S[5]['widget']) == ['right'])
ck('l10.s6 N=1', correct_id(S[6]['widget']) == ['right'] and abs(sid(1) - 0.05) < 1e-12)
p500 = [float(r[2]) for r in S[8]['canvas']['params']['rows']]
w = S[8]['widget']; kk = max(k for k, x in enumerate(p500, 1) if x <= k * 0.10 / 500 + 1e-15); key('l10.s8', w, kk)
slip('l10.s8', w, 'bonf', sum(x <= 0.10 / 500 + 1e-15 for x in p500)); slip('l10.s8', w, 'all', 6); slip('l10.s8', w, 'first', 1)
w = S[9]['widget']; ns = {}; exec(w['solution'].split('print(')[0], ns)
for t in w['tests']:
    loc = dict(ns)
    if t.get('setup'): exec(t['setup'], loc)
    ck('l10.s9 solution ' + t['call'][:30], eval(t['call'], loc) == EX(t))
w = Q[0]['widget']; key('l10.q0', w, bh([0.003, 0.014, 0.017, 0.30, 0.5, 0.6, 0.7, 0.9], 0.05)); slip('l10.q0', w, 'stop', 1)
w = Q[1]['widget']; key('l10.q1', w, 0.05 / 40); slip('l10.q1', w, 'times', 2)
w = Q[3]['widget']; key('l10.q3', w, sid(10)); slip('l10.q3', w, 'bonf', 0.005); slip('l10.q3', w, 'pow', 1 - 0.95 ** 10); slip('l10.q3', w, 'pow-only', 0.95 ** 10)
# Monte Carlo (Benjamini and Hochberg 1995; Lehmann and Romano ch. 9)
def mt_sim(m, m1, shift, q, rho=0.0, reps=20000):
    f = RNG.normal(0, 1, (reps, 1)) if rho else 0
    z = math.sqrt(rho) * f + math.sqrt(1 - rho) * RNG.normal(0, 1, (reps, m)); z[:, :m1] += shift
    p = sf(z); o = np.sort(p, axis=1); idx = np.argsort(p, axis=1)
    passk = o <= (np.arange(1, m + 1) * q / m); k = np.where(passk.any(1), m - np.argmax(passk[:, ::-1], axis=1), 0)
    rej = np.zeros_like(p, dtype=bool); ranks = np.argsort(idx, axis=1); rej = ranks < k[:, None]
    V = rej[:, m1:].sum(1); R = rej.sum(1)
    bonf = (p[:, m1:] <= q / m).any(1); sidk = (p[:, m1:] <= 1 - (1 - q) ** (1 / m)).any(1)
    return float(np.mean(V / np.maximum(R, 1))), float(np.mean(V >= 1)), float(np.mean(bonf)), float(np.mean(sidk))
fdr, fwer_bh, fb, fs = mt_sim(20, 0, 0, 0.05)
ck('MC l10 all nulls, independent: Bonferroni FWER 0.0488 (at or below 5%), Sidak 0.05', abs(fb - fw(20, 0.0025)) < 0.006 and abs(fs - 0.05) < 0.006, f'bonf {fb:.4f}, sidak {fs:.4f}')
fdr, fwer_bh, fb, fs = mt_sim(20, 0, 0, 0.05, rho=0.9)
ck('MC l10.s7 Bonferroni holds under strong dependence, with slack', fb < 0.05 - 0.01, f'{fb:.4f}')
fdr, fwer_bh, fb, fs = mt_sim(40, 12, 3.0, 0.05)
ck('MC l10.s5 BH keeps the FDR at or below q for independent tests', fdr <= 0.05 * 28 / 40 + 0.004, f'FDR {fdr:.4f}, bound {0.05 * 28 / 40:.4f}')
ck('MC l10.s5 BH does not keep the FWER at q (the trap): P(any false rejection) far above 5%', fwer_bh > 0.15, f'{fwer_bh:.3f}')

# ------------------------------------------------------------------------------------------------ l11
L = J('l11-is-sharpe-real'); S = L['screens']; Q = L['quiz']
txt = T(S[0])
fig('l11.s0 tail', txt, r'P\(Z \\ge 2.12\) = ([0-9.]+)', sf(1.5 * math.sqrt(2))); ck('l11.s0 1 in 60', abs(1 / sf(1.5 * math.sqrt(2)) - 60) < 2)
fig('l11.s0 spread for 1 in 4', txt, r'spread near ([0-9.]+)', 1.5 / N01.ppf(0.75))
w = S[1]['widget']; key('l11.s1', w, next(T_ for T_ in range(1, 17) if 1.5 * math.sqrt(T_) >= 3 - 1e-12))
fig('l11.s1 3 years', T(S[1]), r'is ([0-9.]+) spreads out, short', 1.5 * math.sqrt(3))
w = S[2]['widget']; key('l11.s2', w, 0.8 * 3); slip('l11.s2', w, 'times', 7.2); slip('l11.s2', w, 'divide', 0.8 / 3); slip('l11.s2', w, 'divT', 0.8 / 9)
fig('l11.s2 p', S[2]['explain']['text'], r'= ([0-9.]+)\$\. For', sf(2.4))
e100 = emax(100); w = S[3]['widget']; key('l11.s3', w, e100 / math.sqrt(5)); slip('l11.s3', w, 'se', 1 / math.sqrt(5))
fig('l11.s3 Emax', w['accept'], r'= ([0-9.]+) /', e100)
w = S[4]['widget']; key('l11.s4', w, 1 - Phi(math.sqrt(5)) ** 100); slip('l11.s4', w, 'one', sf(math.sqrt(5))); slip('l11.s4', w, 'rest', Phi(math.sqrt(5)) ** 100)
bar = lambda n, T_: N01.ppf(1 - 0.05 / n) / math.sqrt(T_)
w = S[5]['widget']; key('l11.s5', w, bar(50, 5)); slip('l11.s5', w, 'one', bar(1, 5)); slip('l11.s5', w, 't', N01.ppf(0.999)); slip('l11.s5', w, 'rule', bar(20, 5))
def canvas_bar(n, T_):   # the canvas draws the bar with the Abramowitz and Stegun 26.2.23 approximation
    t = math.sqrt(-2 * math.log(0.05 / n))
    return (t - (2.515517 + 0.802853 * t + 0.010328 * t * t) / (1 + 1.432788 * t + 0.189269 * t * t + 0.001308 * t ** 3)) / math.sqrt(T_)
ck('l11.s5 canvas caption at N = 50 shows the key', f'{canvas_bar(50, 5):.2f}' == f'{w["answer"]:.2f}' and max(abs(canvas_bar(n, 5) - bar(n, 5)) for n in range(1, 101)) < 2e-3)
ck('l11.s6 point', abs(S[6]['canvas']['state']['points'][0]['y'] - bar(50, 2)) < 2e-3 and bar(50, 2) > 1.5 and correct_id(S[6]['widget']) == ['right'])
w = S[7]['widget']; key('l11.s7', w, 0.5 * 5); fig('l11.s7 p', S[7]['explain']['text'], r'p = ([0-9.]+)', sf(2.5))
txt = S[8]['explain']['text']
fig('l11.s8 sqrt', txt, r': ([0-9.]+) for', math.sqrt(2 * math.log(100))); fig('l11.s8 mean', txt, r'lower, ([0-9.]+),', e100); fig('l11.s8 5 years', txt, r'= ([0-9.]+)\$, against', math.sqrt(2 * math.log(100)) / math.sqrt(5))
xs = np.linspace(0, 6, 601); ck('l11.s8 normal tail bound P(Z > x) <= exp(-x^2/2) for x >= 0', bool(np.all(sf(xs) <= np.exp(-xs ** 2 / 2))))
x0 = math.sqrt(2 * math.log(100)); bound_at = 100 * math.exp(-x0 ** 2 / 2); p_pass = 1 - Phi(x0) ** 100
ck('l11.s8 the max of 100 passes sqrt(2 ln N) in about 11% of searches', 0.08 < p_pass < 0.14, f'{p_pass:.3f}')
ck('l11.s8 explain does not credit the union bound with "seldom passes sqrt(2 ln N)" (the bound equals 1 there)', not (re.search(r'bound says[^.]*seldom passes', txt) and abs(bound_at - 1) < 1e-9), f'bound at sqrt(2 ln 100) = {bound_at:.3f}')
w = S[9]['widget']; key('l11.s9', w, math.sqrt(2 * math.log(30) / 3)); slip('l11.s9', w, 'nosqrt', math.sqrt(2 * math.log(30))); slip('l11.s9', w, 'se', 1 / math.sqrt(3))
fig('l11.s9 simulated mean', S[9]['explain']['text'], r'mean best of ([0-9.]+)', emax(30) / math.sqrt(3))
z30 = N01.ppf(1 - 0.05 / 30); w = S[10]['widget']; key('l11.s10', w, (z30 / 1.2) ** 2); slip('l11.s10', w, 'nosquare', z30 / 1.2); slip('l11.s10', w, 'one-test', (1.645 / 1.2) ** 2)
fig('l11.s10 bar', S[10]['prose'], r'= ([0-9.]+)\$\. Suppose', z30)
w = Q[0]['widget']; key('l11.q0', w, 0.5)
fig('l11.q1 bar', Q[1]['prose'], r'z_\{0\.9975\} = ([0-9.]+)', N01.ppf(1 - 0.05 / 20))
w = Q[2]['widget']; key('l11.q2', w, math.sqrt(2 * math.log(50)) / 2); slip('l11.q2', w, 'nosqrt', math.sqrt(2 * math.log(50))); slip('l11.q2', w, 'T', math.sqrt(2 * math.log(50)) / 4)
fig('l11.q2 mean', Q[2]['explain']['text'], r'lower, \$([0-9.]+) / 2', emax(50))
txt = T(Q[3]); fig('l11.q3 bar10', txt, r'bar ([0-9.]+)\n.*big Sharpe', N01.ppf(1 - 0.05 / 10)); fig('l11.q3 bar5', txt, r't = 2.12\$, bar ([0-9.]+)', N01.ppf(1 - 0.05 / 5))
# Monte Carlo: a no-skill Sharpe measured on daily returns (Lo 2002: se about sqrt((1 + SR^2/2)/T), 1/sqrt(T) at SR = 0)
def sharpe_mc(sr, years, reps):
    out = np.empty(reps)
    for i in range(0, reps, 5000):
        r = RNG.normal(sr / 252, 1 / math.sqrt(252), (min(5000, reps - i), 252 * years))
        out[i:i + r.shape[0]] = r.mean(1) / r.std(1, ddof=1) * math.sqrt(252)
    return out
s2 = sharpe_mc(0.0, 2, 60000)
ck('MC l11 no-skill annualised Sharpe over 2 years has sd about 0.71 and P(SR >= 1.5) about 0.017', abs(s2.std() - 1 / math.sqrt(2)) < 0.01 and abs(np.mean(s2 >= 1.5) - sf(1.5 * math.sqrt(2))) < 0.003, f'sd {s2.std():.3f}, tail {np.mean(s2 >= 1.5):.4f}')
zz = RNG.normal(0, 1, (100000, 100)).max(1) / math.sqrt(5)
ck('MC l11.s3 and s4 best of 100 noise strategies over 5 years: mean 1.12, share at 1.0 or more 0.72', abs(zz.mean() - 1.12) < 0.01 and abs(np.mean(zz >= 1.0) - 0.72) < 0.01, f'{zz.mean():.3f}, {np.mean(zz >= 1.0):.3f}')
s6 = sharpe_mc(1.2, 6, 20000)
ck('MC l11.s10 a true Sharpe of 1.2 clears the best-of-30 bar about half the time after 6 years', abs(np.mean(s6 * math.sqrt(6) >= z30) - 0.5) < 0.05, f'{np.mean(s6 * math.sqrt(6) >= z30):.3f}')

# ------------------------------------------------------------------------------------------------ l12
L = J('l12-data-snooping'); S = L['screens']; Q = L['quiz']
ins = [float(r[1]) for r in S[0]['canvas']['params']['rows']]; oos = [float(str(S[0]['explain']['canvas']['values'][f'r{i}c2']).replace('−', '-')) for i in range(12)]
ck('l12.s0 table: 3-month is the in-sample winner, 7-month the worst, 1-month best out of sample', ins.index(max(ins)) == 2 and ins.index(min(ins)) == 6 and oos.index(max(oos)) == 0)
fig('l12.s0 winner oos', S[0]['explain']['text'].replace('$-', '$−').replace('−', '-'), r'made \$(-?[0-9.]+)\$', oos[2]); fig('l12.s0 best oos', S[0]['explain']['text'], r'best, at ([0-9.]+)', oos[0])
ser = S[2]['canvas']['params']['series']; vi = [v for v in ser[0]['values'] if v is not None]; vo = [v for v in ser[1]['values'] if v is not None]
shp = lambda v: (lambda r: r.mean() / r.std(ddof=1) * math.sqrt(12))(np.diff(v) / np.array(v[:-1]))
ck('l12.s2 curve has 96 in-sample and 84 out-of-sample months', len(vi) == 97 and len(vo) == 85)
fig('l12.s2 in-sample Sharpe from the curve', S[2]['canvas']['state']['caption'], r'in-sample Sharpe ([0-9.]+)', shp(vi)); fig('l12.s2 out-of-sample Sharpe from the curve', S[2]['canvas']['state']['caption'].replace('−', '-'), r'out-of-sample Sharpe (-?[0-9.]+)', shp(vo))
ck('l12.s2 table agrees with the curve', abs(ins[2] - shp(vi)) < 0.006 and abs(oos[2] - shp(vo)) < 0.006)
p2, p3 = 2 * sf(2), 2 * sf(3)
fig('l12.s3 P(|Z|>2)', S[3]['prose'], r'P\(\|Z\| > 2\) = ([0-9.]+)', p2); fig('l12.s4 P(|Z|>3)', S[4]['prose'], r'P\(\|Z\| > 3\) = ([0-9.]+)', p3)
w = S[3]['widget']; key('l12.s3', w, 300 * 0.0455, exact=300 * p2); slip('l12.s3', w, 'five', 15); slip('l12.s3', w, 'one', 0.0455)
w = S[4]['widget']; key('l12.s4', w, 300 * 0.0027, exact=300 * p3); slip('l12.s4', w, 'two', 13.65)
fig('l12.s4 Bonferroni 300', S[4]['explain']['text'], r'\|t\| > ([0-9.]+)', N01.ppf(1 - 0.05 / 600))
bars5 = S[5]['canvas']['state']['values']; best = max(bars5, key=bars5.get)
fig('l12.s5 best attempt', S[5]['prose'], r'attempt ([0-9]+)', int(best[1:])); fig('l12.s5 test Sharpe', S[5]['prose'], r'Sharpe of ([0-9.]+)', bars5[best])
e20 = emax(20); fig('l12.s5 Emax 20', S[5]['explain']['text'], r'\$([0-9.]+) / \\sqrt 5', e20); fig('l12.s5 best of 20', S[5]['explain']['text'], r'= ([0-9.]+)\$, so', e20 / math.sqrt(5))
ck('l12.s6 place key', [s['accepts'] for s in S[6]['widget']['slots']] == [['t1'], ['t2'], ['t3']])
fig('l12.s7 p', S[7]['explain']['text'], r'p = ([0-9.]+)', sf(2.3))
txt = T(S[9]); fig('l12.s9 t', txt, r'= ([0-9.]+)\$\. The one-sided', 0.9 * math.sqrt(10)); fig('l12.s9 bar', txt, r'z_\{0.999\} = ([0-9.]+)', N01.ppf(0.999)); fig('l12.s9 sharpe bar', txt, r'= ([0-9.]+)\$ over 10', N01.ppf(0.999) / math.sqrt(10)); fig('l12.s9 12 years', txt, r't = ([0-9.]+)\$ and pass', 0.9 * math.sqrt(12))
ck('l12.s9 decision and 12-year claim', correct_id(S[9]['widget']) == ['right'] and 0.9 * math.sqrt(10) < N01.ppf(0.999) < 0.9 * math.sqrt(12))
w = Q[1]['widget']; key('l12.q1', w, 500 * 0.0027, exact=500 * p3); slip('l12.q1', w, 'two', 500 * 0.0455)
txt = T(Q[2]); fig('l12.q2 t', txt, r'= ([0-9.]+)\$\. It was', ins[2] * math.sqrt(8)); fig('l12.q2 bar', txt, r'\} = ([0-9.]+)\$\.', N01.ppf(1 - 0.05 / 12)); fig('l12.q2 p (from the printed t)', txt, r'p = ([0-9.]+)\$', sf(round(ins[2] * math.sqrt(8), 2)))
# Monte Carlo: the winner of 50 noise rules has an in-sample Sharpe near 1.0 and a fresh-data Sharpe centred on 0
zi = RNG.normal(0, 1, (100000, 50)) / math.sqrt(5); zo = RNG.normal(0, 1, (100000, 50)) / math.sqrt(5); win = zi.argmax(1)
ck('MC l12.s1 selection bias: winner in sample about 1.0, same winner out of sample about 0', abs(zi.max(1).mean() - emax(50) / math.sqrt(5)) < 0.01 and abs(zo[np.arange(100000), win].mean()) < 0.01)
zf = RNG.normal(0, 1, (20000, 300))
ck('MC l12.s3 and s4 300 noise factors: about 13.65 clear |t| > 2 and 0.81 clear |t| > 3', abs((np.abs(zf) > 2).sum(1).mean() - 13.65) < 0.1 and abs((np.abs(zf) > 3).sum(1).mean() - 0.81) < 0.03)

# ------------------------------------------------------------------------------------------------ review-1
I = J('review-1')['items']
w = I[1]['widget']; key('r1.1', w, 40 / (300 / 15)); slip('r1.1', w, 'sigma', 40 / 300); slip('r1.1', w, 'over-n', 40 / (300 / 225))
w = I[2]['widget']; key('r1.2', w, 2 * (1 - 0.9772), exact=2 * sf(2.0)); slip('r1.2', w, 'one-tail', sf(2)); slip('r1.2', w, 'phi', Phi(2))
# a printed figure must be true at its printed precision: the two-sided p for z = 2.0 is 0.0455 (and l12 prints 0.0455)
ck('r1.2 printed two-sided p-value for z = 2.0 is true at 4 decimal places', f'{w["answer"]:.4f}' == f'{2 * sf(2.0):.4f}', f'printed {w["answer"]}, exact {2 * sf(2.0):.5f}; l12 prints P(|Z| > 2) = 0.0455')
t4 = 2.0 / (2.5 / math.sqrt(6)); txt = T(I[4])
fig('r1.4 t', txt, r't = ([0-9.]+)\$ is below 2.571', t4); fig('r1.4 cut5', I[4]['prose'], r'freedom is ([0-9.]+)', stats.t.ppf(0.975, 5)); fig('r1.4 cut6', txt, r'6 degrees of freedom is ([0-9.]+)', stats.t.ppf(0.975, 6)); fig('r1.4 p', txt, r'p-value is ([0-9.]+)', 2 * stats.t.sf(t4, 5))
ck('r1.4 small-sample t (n = 6) states normal returns', 'normal' in I[4]['prose'] + I[4]['question'], 'the 2.571 cut-off is exact only for normal months')
fig('r1.5 tail', I[5]['prose'], r'P\(W \\ge 15\) = ([0-9.]+)', binom_sf(15, 20, 0.5))
w = I[5]['widget']; key('r1.5', w, 2 * binom_sf(15, 20, 0.5)); slip('r1.5', w, 'one-tail', binom_sf(15, 20, 0.5)); slip('r1.5', w, 'inside', 1 - 2 * binom_sf(15, 20, 0.5))
w = I[6]['widget']; key('r1.6', w, 1.5 * math.sqrt(3)); slip('r1.6', w, 'times-t', 4.5); slip('r1.6', w, 'over-root', 1.5 / math.sqrt(3))
z7 = 0.02 / math.sqrt(0.24 / 2500); w = I[7]['widget']; key('r1.7', w, 1 - 0.9794, exact=sf(z7)); slip('r1.7', w, 'two', 2 * sf(z7)); slip('r1.7', w, 'phi', Phi(z7))
w = I[8]['widget']; key('r1.8', w, math.ceil((1.645 * 1.5 / 0.1) ** 2)); slip('r1.8', w, 'no-square', 1.645 * 1.5 / 0.1); slip('r1.8', w, 'two-sided', math.ceil((1.96 * 1.5 / 0.1) ** 2))

# ------------------------------------------------------------------------------------------------ review-2
I = J('review-2')['items']
w = I[1]['widget']; key('r2.1', w, welch(0.12, 0.8, 200, 0.05, 1.2, 150)); slip('r2.1', w, 'no-n', 0.07 / math.sqrt(0.64 + 1.44))
w = I[2]['widget']; key('r2.2', w, pw(144, d=0.1, s=0.8)); slip('r2.2', w, 'beta', 1 - pw(144, d=0.1, s=0.8))
w = I[4]['widget']; key('r2.4', w, Phi(1.282 - 2.5)); slip('r2.4', w, 'power', sf(1.282 - 2.5)); slip('r2.4', w, 'old', Phi(1.645 - 2.5)); slip('r2.4', w, 'alpha', 0.10)
w = I[5]['widget']; t5 = 1.2 / (1.5 / math.sqrt(10)); key('r2.5', w, t5); slip('r2.5', w, 'no-root', 0.8); slip('r2.5', w, 'n-not-root', 1.2 / (1.5 / 10))
fig('r2.5 p', I[5]['explain']['text'], r'9 df is ([0-9.]+)', 2 * stats.t.sf(t5, 9))
ck('r2.5 small-sample paired t (n = 10, p from t_9) states normal differences', 'normal' in I[5]['prose'] + I[5]['question'] + I[5]['explain']['text'], 'p = 0.032 with 9 df is exact only for normal differences')
w = I[6]['widget']; key('r2.6', w, ppv(0.05, power=0.6)); slip('r2.6', w, 'one-minus-alpha', 0.95); slip('r2.6', w, 'power', 0.6); slip('r2.6', w, 'prior', 0.05)
w = I[7]['widget']; key('r2.7', w, 6.18 * 30 ** 2); slip('r2.7', w, 'no-square', 6.18 * 30); slip('r2.7', w, 'flipped', 6.18 / 900)
fig('r2.7 years', I[7]['explain']['text'], r'about ([0-9]+) years', 5562 / 252)

# ------------------------------------------------------------------------------------------------ review-3
I = J('review-3')['items']
w = I[0]['widget']; key('r3.0', w, fw(30)); slip('r3.0', w, 'added', 1.5); slip('r3.0', w, 'none', 0.95 ** 30)
w = I[1]['widget']; p6 = [0.001, 0.009, 0.020, 0.030, 0.12, 0.40]; key('r3.1', w, bh(p6, 0.05)); slip('r3.1', w, 'bonf', sum(x <= 0.05 / 6 for x in p6))
w = I[2]['widget']; key('r3.2', w, 0.7 * 4); fig('r3.2 p', I[2]['explain']['text'], r'p = ([0-9.]+)', sf(2.8))
w = I[4]['widget']; key('r3.4', w, 200 * 0.01); slip('r3.4', w, 'five', 200 * 0.05); fig('r3.4 fwer', I[4]['explain']['text'], r'= ([0-9.]+)\$\.', fw(200, 0.01))
z20 = N01.ppf(1 - 0.05 / 20); fig('r3.6 bar', I[6]['prose'], r'= ([0-9.]+)\$', z20)
w = I[6]['widget']; key('r3.6', w, z20 / 2); slip('r3.6', w, 't', z20); slip('r3.6', w, 'one', 1.645 / 2); slip('r3.6', w, 'T', z20 / 4)
txt = T(I[7]); fig('r3.7 count 2', txt, r'0.0455 = ([0-9]+)\$', 400 * p2); fig('r3.7 count 2.6', txt, r'0.0093 = ([0-9.]+)\$ show', 400 * 2 * sf(2.6)); fig('r3.7 p', txt, r'p = ([0-9.]+)\$ is below', 2 * sf(2.6))

# ------------------------------------------------------------------------------------------------ homework-1
I = J('homework-1')['items']
w = I[0]['widget']; key('h1.0', w, binom_sf(16, 20, 0.5)); slip('h1.0', w, 'one-term', stats.binom.pmf(16, 20, 0.5)); slip('h1.0', w, 'two', 2 * binom_sf(16, 20, 0.5))
fig('h1.0 count', I[0]['explain']['text'], r'sum to ([0-9]+)', sum(math.comb(20, k) for k in range(16, 21))); ck('h1.0 once in 170', abs(1 / binom_sf(16, 20, 0.5) - 170) < 2)
z1 = 0.06 / (0.9 / math.sqrt(500)); w = I[1]['widget']; key('h1.1', w, 2 * (1 - 0.9320), exact=2 * sf(z1)); slip('h1.1', w, 'one-tail', sf(z1)); slip('h1.1', w, 'sigma', 2 * sf(0.06 / 0.9))
import sympy as sp
xs_, ns_ = sp.symbols('x n', positive=True)
ck('h1.2 expression key', sp.simplify(2 * sp.sqrt(ns_) * (xs_ - sp.Rational(1, 2)) - (xs_ - sp.Rational(1, 2)) / (sp.Rational(1, 2) / sp.sqrt(ns_))) == 0 and '2\\sqrt{n}' in I[2]['widget']['answer'])
fig('h1.2 example', I[2]['explain']['text'], r'= ([0-9.]+)\$\.$', 2 * 10 * 0.08)
fig('h1.3 days', T(I[3]), r'\\approx ([0-9{},]+)\$ days', (1.96 * 1 / 0.05) ** 2)
data = [float(x.replace('−', '-')) for x in re.findall(r'[−-]?\d+\.\d', I[4]['prose'].split(':')[1].split('Test')[0])]
w = I[4]['widget']; xb, sd = np.mean(data), np.std(data, ddof=1); key('h1.4', w, xb / (sd / math.sqrt(6)))
slip('h1.4', w, 'pop-sd', xb / (np.std(data) / math.sqrt(6))); slip('h1.4', w, 'no-root', xb / sd)
fig('h1.4 squares', I[4]['explain']['text'], r'sum to ([0-9.]+)', float(np.sum((np.array(data) - xb) ** 2)))
ck('h1.4 small-sample t (n = 6) states normal returns', 'normal' in I[4]['prose'] + I[4]['question'], 'the 2.571 cut-off is exact only for normal months')
w = I[5]['widget']; ns = {}; exec(w['solution'], ns)
for t in w['tests']:
    ck('h1.5 solution ' + t['call'], math.isclose(eval(t['call'], ns), EX(t), rel_tol=1e-9))
ck('h1.5 doubled smaller tail equals the exact two-sided binomial p under p = 0.5', all(abs(ns['binomial_p_value'](k, 20, 'two-sided') - stats.binomtest(k, 20, 0.5).pvalue) < 1e-12 for k in range(21)))
# switching sides after seeing the sign doubles the false-alarm rate (item 6)
z = RNG.normal(0, 1, 2000000); ck('MC h1.6 picking the side after the data gives a 10% false-alarm rate', abs(np.mean(sf(np.abs(z)) <= 0.05) - 0.10) < 0.002)
M = I[7]['model']; t7 = 1.1 / (3.0 / math.sqrt(24))
fig('h1.7 t', M, r'\\approx ([0-9.]+),\$\$', t7); fig('h1.7 p', M, r'= ([0-9.]+)\$\. It is', stats.t.sf(1.796, 23)); fig('h1.7 cut', I[7]['prompt'], r'cut-off is ([0-9.]+)', stats.t.ppf(0.95, 23))
fig('h1.7 two-sided', M, r'= ([0-9.]+) > 0.05', 2 * stats.t.sf(1.796, 23)); fig('h1.7 z p', M, r'1 - \\Phi\(1.796\) = ([0-9.]+)', sf(1.796)); fig('h1.7 SR', M, r'\\approx ([0-9.]+)\$\. With', 1.1 / 3.0 * math.sqrt(12))

# ------------------------------------------------------------------------------------------------ homework-2
I = J('homework-2')['items']
w = I[0]['widget']; key('h2.0', w, 0.02 * 998 * 15 + 0.10 * 2 * 8000); slip('h2.0', w, 'alarms-only', 0.02 * 998 * 15); slip('h2.0', w, 'misses-only', 1600); slip('h2.0', w, 'all-trades', 0.02 * 1000 * 15)
nn = ((2.326 + 1.282) * 4) ** 2; w = I[1]['widget']; key('h2.1', w, math.ceil(nn)); slip('h2.1', w, 'no-zbeta', (2.326 * 4) ** 2); slip('h2.1', w, 'default', 6.18 * 16); slip('h2.1', w, 'down', math.floor(nn))
ck('h2.1 208 falls just short of 90%, 209 reaches it', pw(208, d=0.25, za=2.326) < 0.90 <= pw(209, d=0.25, za=2.326) + 5e-4)
odds = (2 / 98) * 18 * 18; w = I[3]['widget']; key('h2.3', w, odds / (1 + odds)); slip('h2.3', w, 'single', (2 / 98 * 18) / (1 + 2 / 98 * 18)); slip('h2.3', w, 'one-minus-alpha-sq', 1 - 0.05 ** 2); slip('h2.3', w, 'power-sq', 0.81)
w = I[4]['widget']; ns = {}; exec(w['solution'], ns)
for t in w['tests'][:4]:
    ck('h2.4 solution ' + t['call'][:26], math.isclose(eval(t['call'], ns), EX(t), rel_tol=1e-9))
ck('h2.4 matches scipy.stats.ttest_rel', math.isclose(ns['paired_t']([3, 5, 4, 6], [1, 2, 2, 5]), stats.ttest_rel([3, 5, 4, 6], [1, 2, 2, 5]).statistic, rel_tol=1e-9))
p5 = pw(504, d=1 / math.sqrt(252)); w = I[5]['widget']; key('h2.5', w, 0.1 * p5 / (0.1 * p5 + 0.9 * 0.05)); slip('h2.5', w, 'power', p5); slip('h2.5', w, 'full-power', ppv(0.1))
M = I[6]['model']; fig('h2.6 crit', M, r'critical value is ([0-9.]+)', stats.t.ppf(0.975, dfw)); fig('h2.6 n', M, r'\\approx ([0-9]+) \\text\{ days each', ((1.96 + 0.842) * math.sqrt(41000 ** 2 + 28000 ** 2) / 9300) ** 2, rel=0.01)
lo, hi = 9300 - 1.98 * 6410, 9300 + 1.98 * 6410; ck('h2.6 interval about -3,400 to 22,000', abs(lo + 3400) < 60 and abs(hi - 22000) < 60, f'{lo:.0f} to {hi:.0f}')

# ------------------------------------------------------------------------------------------------ homework-3
I = J('homework-3')['items']
w = I[0]['widget']; key('h3.0', w, sid(100)); slip('h3.0', w, 'bonf', 0.0005); slip('h3.0', w, 'pow', 0.95 ** 100)
fig('h3.0 ratio', I[0]['explain']['text'], r'is ([0-9.]+)\% larger', 100 * (sid(100) / 0.0005 - 1))
p10 = [0.0008, 0.009, 0.0165, 0.019, 0.022, 0.08, 0.2, 0.35, 0.6, 0.9]; w = I[2]['widget']; key('h3.2', w, bh(p10, 0.05)); slip('h3.2', w, 'stop', 2); slip('h3.2', w, 'bonf', sum(x <= 0.005 for x in p10))
z100 = N01.ppf(1 - 0.05 / 100); fig('h3.3 bar', I[3]['prose'], r'= ([0-9.]+)\$', z100)
w = I[3]['widget']; key('h3.3', w, z100 ** 2); slip('h3.3', w, 'nosq', z100); slip('h3.3', w, 'one', 1.645 ** 2)
w = I[4]['widget']; key('h3.4', w, fw(32)); slip('h3.4', w, 'five', fw(5)); slip('h3.4', w, 'count', 32 * 0.05)
w = I[5]['widget']; ns = {}; exec(w['solution'], ns)
for t in w['tests']:
    ck('h3.5 solution ' + t['call'][:40], eval(t['call'], ns) == EX(t))
adj = ns['bh_adjusted'](pv); ck('h3.5 adjusted p-values agree with BH at every level', all(sum(a <= q for a in adj) == bh(pv, q) for q in (0.01, 0.033, 0.043, 0.05, 0.09, 0.2, 0.6)))
fig('h3.5 first', I[5]['prose'], r'come out at ([0-9.]+),', adj[0]); fig('h3.5 second', I[5]['prose'], r', ([0-9.]+) and', adj[1])
ck('h3.5 matches scipy false_discovery_control', np.allclose(adj, stats.false_discovery_control(pv, method='bh')))
w = I[6]['widget']; key('h3.6', w, 0.10 * 40)
w = I[7]['widget']; key('h3.7', w, math.sqrt(2 * math.log(1000) / 10)); slip('h3.7', w, 'nosqrt', math.sqrt(2 * math.log(1000))); slip('h3.7', w, 'T', math.sqrt(2 * math.log(1000)) / 10)
fig('h3.7 exact mean', I[7]['explain']['text'], r'lower, ([0-9.]+)\.', emax(1000) / math.sqrt(10))
M = I[8]['widget']['model']; z200 = N01.ppf(1 - 0.05 / 200)
fig('h3.8 t', M, r'= ([0-9.]+)\$, and', 1.6 * math.sqrt(3)); fig('h3.8 p', M, r'= ([0-9.]+)\$\. The vendor', sf(2.77)); fig('h3.8 rule', M, r'= ([0-9.]+)\$\. The exact', math.sqrt(2 * math.log(200) / 3)); fig('h3.8 Emax', M, r'\$([0-9.]+) / \\sqrt 3 = 1', emax(200)); fig('h3.8 exact', M, r'\\sqrt 3 = ([0-9.]+)\$\. Either', emax(200) / math.sqrt(3))
fig('h3.8 bar', M, r'z_\{0.99975\} = ([0-9.]+)', z200); fig('h3.8 sharpe bar', M, r'\\sqrt 3 = ([0-9.]+)\$\. Equiv', z200 / math.sqrt(3)); fig('h3.8 adj p', M, r'0.0028 = ([0-9.]+)', 200 * sf(2.77)); fig('h3.8 years', M, r'\^2 = ([0-9.]+)\$ years', (z200 / 1.6) ** 2)
# order widget: Markov's inequality P(V >= 1) <= E[V] holds as soon as V is defined, so it may stand before E[V] is found
w = I[1]['widget']
ck('h3.1 order: Markov line before the expectation lines is also accepted', order_allows(w, ['ind', 'markov', 'each', 'lin', 'end']), 'no same/after rule')

# ------------------------------------------------------------------------------------------------ problems-1
I = J('problems-1')['items']
P = I[0]['parts']
w = P[1]['widget']; key('p1.cereal se', w, 18 / 6); slip('p1.cereal', w, 'over-n', 18 / 36); slip('p1.cereal', w, 'variance', 18 ** 2 / 36)
w = P[2]['widget']; key('p1.cereal z', w, (743.1 - 750) / 3); slip('p1.cereal z', w, 'sign', 2.3); slip('p1.cereal z', w, 'over-sd', -6.9 / 18); slip('p1.cereal z', w, 'carried', -6.9 / 0.5)
w = P[3]['widget']; key('p1.cereal p', w, 1 - 0.9893, exact=Phi(-2.3)); slip('p1.cereal p', w, 'upper-tail', Phi(2.3)); slip('p1.cereal p', w, 'two-sided', 2 * Phi(-2.3))
ck('p1.cereal decision', correct_id(P[4]['widget']) == ['fail'] and Phi(-2.3) > 0.01)
hrs = np.array([15, 19, 20, 17, 18, 16, 21, 18.0]); P = I[1]['parts']
w = P[0]['widget']; key('p1.phone mean', w, hrs.mean()); slip('p1.phone mean', w, 'n-minus-one', hrs.sum() / 7)
w = P[1]['widget']; key('p1.phone s', w, hrs.std(ddof=1)); slip('p1.phone s', w, 'divide-by-n', hrs.std()); slip('p1.phone s', w, 'variance', hrs.var(ddof=1)); slip('p1.phone s', w, 'carried', math.sqrt(np.sum((hrs - hrs.sum() / 7) ** 2) / 7))
w = P[2]['widget']; se = 2 / math.sqrt(8); key('p1.phone t', w, -1.5 / se)
slip('p1.phone t', w, 'root-seven', -1.5 / (2 / math.sqrt(7))); slip('p1.phone t', w, 'over-s', -0.75); slip('p1.phone t', w, 'sign', 1.5 / se); slip('p1.phone t', w, 'carried', -1.5 / (hrs.std() / math.sqrt(8)))
fig('p1.phone cut 1', P[3]['question'], r'and ([0-9.]+) for \$t_7', stats.t.ppf(0.95, 7)); fig('p1.phone cut 2', P[3]['question'], r't_7\$ is ([0-9.]+)', stats.t.ppf(0.975, 7))
ck('p1.phone normality stated', 'normal distribution' in I[1]['prose'])
w = P[4]['widget']; key('p1.phone advert', w, 18 + 1.895 * se)
slip('p1.phone advert', w, 'normal', 18 + 1.645 * se); slip('p1.phone advert', w, 'two-sided', 18 + 2.365 * se); slip('p1.phone advert', w, 'wrong-side', 18 - 1.895 * se); slip('p1.phone advert', w, 'sd-not-se', 18 + 1.895 * 2)
P = I[2]['parts']; c = lambda k: sum(math.comb(12, j) for j in range(k, 13)) / 4096
w = P[0]['widget']; key('p1.wine 11', w, c(11)); slip('p1.wine 11', w, 'eleven-only', 12 / 4096); slip('p1.wine 11', w, 'twelve-only', 1 / 4096)
w = P[1]['widget']; key('p1.wine 10', w, c(10)); slip('p1.wine 10', w, 'exactly-ten', 66 / 4096); slip('p1.wine 10', w, 'carried', 78 / 4096)
w = P[2]['widget']; key('p1.wine 9', w, c(9)); slip('p1.wine 9', w, 'exactly-nine', 220 / 4096); slip('p1.wine 9', w, 'carried', 0.0537 + 0.0161)
w = P[3]['widget']; key('p1.wine k', w, next(k for k in range(13) if c(k) <= 0.05)); ck('p1.wine 11 needed at 1%', c(11) <= 0.01 < c(10))
P = I[3]['parts']
w = P[0]['widget']; key('p1.pizza z', w, 3.5 / 2); slip('p1.pizza z', w, 'over-sd', 3.5 / 8); slip('p1.pizza z', w, 'over-n', 3.5 / (8 / 16)); slip('p1.pizza z', w, 'no-null', 33.5 / 2)
w = P[1]['widget']; key('p1.pizza p', w, 1 - 0.9599, exact=sf(1.75)); slip('p1.pizza p', w, 'two-sided', 2 * sf(1.75))
w = P[2]['widget']; key('p1.pizza t', w, 3.5 / (9.6 / 4)); slip('p1.pizza t', w, 'flipped', 1.75 * 9.6 / 8); slip('p1.pizza t', w, 'over-s', 3.5 / 9.6)
fig('p1.pizza cut', P[3]['question'], r'is ([0-9.]+)\.', stats.t.ppf(0.95, 15)); ck('p1.pizza normality stated', 'normal distribution' in I[3]['prose'])

# ------------------------------------------------------------------------------------------------ problems-2
I = J('problems-2')['items']; P = I[0]['parts']
w = P[0]['widget']; cen = 0.45 / (1.2 / 6); key('p2.fert centre', w, cen); slip('p2.fert centre', w, 'over-sd', 0.45 / 1.2); slip('p2.fert centre', w, 'over-n', 0.45 / (1.2 / 36))
w = P[1]['widget']; pf = Phi(cen - 1.645); key('p2.fert power', w, pf); slip('p2.fert power', w, 'beta', 1 - pf); slip('p2.fert power', w, 'centre-only', Phi(cen))
w = P[2]['widget']; key('p2.fert either', w, 1 - (1 - pf) ** 2); slip('p2.fert either', w, 'both', pf ** 2); slip('p2.fert either', w, 'added', 2 * pf); slip('p2.fert either', w, 'carried', 1 - pf ** 2)
w = P[3]['widget']; p72 = Phi(cen * math.sqrt(2) - 1.645); key('p2.fert 72', w, p72); slip('p2.fert 72', w, 'beta', 1 - p72); slip('p2.fert 72', w, 'unchanged', pf); slip('p2.fert 72', w, 'centre-only', Phi(cen * math.sqrt(2)))
ck('p2.fert plan', correct_id(P[4]['widget']) == ['one-big'] and p72 > 1 - (1 - pf) ** 2 and abs(1 - 0.95 ** 2 - 0.0975) < 1e-9)
z = RNG.normal(cen, 1, (400000, 2)); zb = RNG.normal(cen * math.sqrt(2), 1, 400000)
ck('MC p2.fert either-rule power 0.926 and single 72-plot power 0.938', abs(np.mean((z > 1.645).any(1)) - 0.9257) < 0.003 and abs(np.mean(zb > 1.645) - 0.9379) < 0.003)
P = I[1]['parts']; seT = math.sqrt(0.81 / 50 + 0.36 / 40)
w = P[0]['widget']; key('p2.tyre se', w, seT); slip('p2.tyre se', w, 'sum-se', 0.9 / math.sqrt(50) + 0.6 / math.sqrt(40)); slip('p2.tyre se', w, 'variance', seT ** 2); slip('p2.tyre se', w, 'same-n', math.sqrt(0.81 / 50 + 0.36 / 50))
w = P[1]['widget']; key('p2.tyre t', w, 0.4 / seT); slip('p2.tyre t', w, 'carried', 0.4 / 0.2221); slip('p2.tyre t', w, 'over-variance', 0.4 / 0.0252)
w = P[2]['widget']; key('p2.tyre p', w, 2 * (1 - 0.9941), exact=2 * sf(2.52)); slip('p2.tyre p', w, 'one-sided', sf(2.52)); slip('p2.tyre p', w, 'inside', 1 - 2 * sf(2.52))
ck('p2.tyre printed two-sided p-value is true at 4 decimal places', f'{w["answer"]:.4f}' == f'{2 * sf(2.52):.4f}', f'printed {w["answer"]}, exact {2 * sf(2.52):.5f} (and {2 * sf(0.4 / seT):.5f} from the unrounded t)')
dsh = np.array([-7, -3, -9, -1, -4, -5, 1, -3, -5.0]); P = I[2]['parts']
w = P[0]['widget']; key('p2.shoe mean', w, dsh.mean()); slip('p2.shoe mean', w, 'n-minus-one', dsh.sum() / 8)
w = P[1]['widget']; key('p2.shoe sd', w, dsh.std(ddof=1)); slip('p2.shoe sd', w, 'divide-by-n', dsh.std()); slip('p2.shoe sd', w, 'carried', math.sqrt(np.sum((dsh + 4.5) ** 2) / 8))
w = P[2]['widget']; key('p2.shoe t', w, dsh.mean() / (dsh.std(ddof=1) / 3)); slip('p2.shoe t', w, 'over-sd', -4 / 3); slip('p2.shoe t', w, 'root-eight', -4 / (3 / math.sqrt(8))); slip('p2.shoe t', w, 'carried', -4 / (dsh.std() / 3))
fig('p2.shoe cut', P[3]['question'], r'is ([0-9.]+)\.', stats.t.ppf(0.95, 8)); ck('p2.shoe normality stated', 'normal distribution' in I[2]['prose'])
w = P[4]['widget']; key('p2.shoe n', w, math.ceil(6.18 * 4)); slip('p2.shoe n', w, 'no-square', math.ceil(6.18 * 2)); slip('p2.shoe n', w, 'carried', math.ceil(6.18 * (dsh.std() / 1.5) ** 2))
tpow = lambda n: float(stats.nct.sf(stats.t.ppf(0.95, n - 1), n - 1, 0.5 * math.sqrt(n)))
nt = next(n for n in range(5, 60) if tpow(n) >= 0.80)
ck('p2.shoe "a t test needs a couple more": the exact t test needs 26 to 28 runners', 26 <= nt <= 28 and pw(24, d=1.5, s=3) < 0.80, f't test n = {nt}')
P = I[3]['parts']; al, be = sf(1.8), Phi(-0.4)
w = P[0]['widget']; key('p2.blood alpha', w, al); slip('p2.blood alpha', w, 'lower', 1 - al); slip('p2.blood alpha', w, 'two-tail', 2 * al); slip('p2.blood alpha', w, 'disease-curve', 1 - be)
w = P[1]['widget']; key('p2.blood beta', w, be); slip('p2.blood beta', w, 'power', 1 - be); slip('p2.blood beta', w, 'healthy-curve', 1 - al)
w = P[2]['widget']; fl = 9800 * 0.0359 + 200 * 0.6554; key('p2.blood flags', w, fl); slip('p2.blood flags', w, 'true-only', 131); slip('p2.blood flags', w, 'false-only', 352); slip('p2.blood flags', w, 'beta-not-power', 9800 * 0.0359 + 200 * 0.3446)
w = P[3]['widget']; key('p2.blood share', w, 131.1 / 483); slip('p2.blood share', w, 'flipped', 1 - 131.1 / 483); slip('p2.blood share', w, 'power', 0.6554); slip('p2.blood share', w, 'carried', 200 * 0.3446 / (9800 * 0.0359 + 200 * 0.3446))

# ------------------------------------------------------------------------------------------------ problems-3
I = J('problems-3')['items']; P = I[0]['parts']
pg = [float(x) for x in re.findall(r'0\.\d+', I[0]['prose'].split('sorted, are')[1].split('The other')[0])] + [0.21] * 52
w = P[0]['widget']; key('p3.gene bar', w, 0.10 / 60); slip('p3.gene bar', w, 'times-m', 6); slip('p3.gene bar', w, 'five-percent', 0.05 / 60)
w = P[1]['widget']; key('p3.gene bonf', w, sum(x <= 0.10 / 60 for x in pg)); slip('p3.gene bonf', w, 'unadjusted', sum(x <= 0.10 for x in pg)); slip('p3.gene bonf', w, 'bh', bh(pg, 0.10))
w = P[2]['widget']; key('p3.gene bh', w, bh(pg, 0.10)); slip('p3.gene bh', w, 'first-fail', 2); slip('p3.gene bh', w, 'count-passes', sum(x <= (k + 1) * 0.10 / 60 + 1e-15 for k, x in enumerate(sorted(pg)[:8])))
w = P[3]['widget']; key('p3.gene q', w, 60 * 0.0096 / 6); slip('p3.gene q', w, 'no-divide', 60 * 0.0096); slip('p3.gene q', w, 'rank-five', 60 * 0.0090 / 5); slip('p3.gene q', w, 'bar', 0.01)
ck('p3.gene raising q to 0.20 lengthens the list', bh(pg, 0.20) > bh(pg, 0.10))
P = I[1]['parts']; w = P[0]['widget']; key('p3.fund t', w, 0.54 * 5); slip('p3.fund t', w, 'over-root', 0.54 / 5); slip('p3.fund t', w, 'times-t', 13.5)
w = P[1]['widget']; key('p3.fund p', w, 1 - 0.9965, exact=sf(2.7)); slip('p3.fund p', w, 'two-sided', 2 * sf(2.7))
others = [0.0006, 0.014, 0.052, 0.058, 0.09, 0.31, 0.62]; w = P[2]['widget']; key('p3.fund bh', w, bh(others + [0.0035], 0.10))
slip('p3.fund bh', w, 'first-fail', 3); slip('p3.fund bh', w, 'bonferroni', sum(x <= 0.0125 for x in others + [0.0035])); slip('p3.fund bh', w, 'unadjusted', sum(x <= 0.10 for x in others + [0.0035]))
ck('p3.fund bh with p taken as 0.9965 gives 2 (feedback line)', bh(others + [0.9965], 0.10) == 2)
P = I[2]['parts']; w = P[0]['widget']; key('p3.shop launches', w, 18 * 0.05); slip('p3.shop launches', w, 'one-sided', 18 * 0.025); slip('p3.shop launches', w, 'complement', 18 * 0.95)
w = P[1]['widget']; key('p3.shop cost', w, 0.9 * 4000)
w = P[2]['widget']; key('p3.shop bar', w, 0.05 / 18); slip('p3.shop bar', w, 'times-n', 0.9); slip('p3.shop bar', w, 'sidak', sid(18))
w = P[3]['widget']; key('p3.shop fwer', w, fw(18, 0.05 / 18)); slip('p3.shop fwer', w, 'no-complement', (1 - 0.05 / 18) ** 18); slip('p3.shop fwer', w, 'carried', fw(18))
fig('p3.shop waste', P[4]['question'], r'= £([0-9]+)\.', 18 * (0.05 / 18) * 4000)
P = I[3]['parts']; pr = I[3]['prose']
for cval, a_, b_ in re.findall(r'[Aa]t (?:\$c = )?([0-9.]+)\$? they are ([0-9.]+) and ([0-9.]+)', pr):
    fig(f'p3.bio null pass at {cval}', f'x {a_}', r'x ([0-9.]+)', 2 * sf(float(cval)))
shift = 2.5 + N01.ppf(0.90)
ck('p3.bio real-pass chances are one effect size throughout', all(abs(Phi(shift - cc) - pp) < 0.006 for cc, pp in ((2.5, 0.90), (2.8, 0.84), (3.1, 0.75), (3.5, 0.61))))
w = P[0]['widget']; key('p3.bio chance', w, 1 / 380); slip('p3.bio chance', w, 'over-400', 1 / 400); slip('p3.bio chance', w, 'five-percent', 0.05 / 380)
ck('p3.bio bar', correct_id(P[1]['widget']) == ['c31'] and 0.0019 <= 1 / 380 < 0.0051)
w = P[2]['widget']; key('p3.bio finds', w, 20 * 0.75)
w = P[3]['widget']; fs_ = 380 * 0.0019 / (380 * 0.0019 + 15); key('p3.bio share', w, fs_); slip('p3.bio share', w, 'true-share', 1 - fs_); slip('p3.bio share', w, 'over-400', 380 * 0.0019 / 400); slip('p3.bio share', w, 'no-power', 380 * 0.0019 / (380 * 0.0019 + 20))
fig('p3.bio any false', P[4]['feedback']['correct'], r'\\approx ([0-9.]+)', 1 - 0.9981 ** 380)
V = RNG.binomial(380, 0.0019, 400000); Sx = RNG.binomial(20, 0.75, 400000)
ck('MC p3.bio at least one false find about as likely as not; mean false share of finds near 4.6%', abs(np.mean(V >= 1) - 0.51) < 0.01 and abs(np.mean(V / np.maximum(V + Sx, 1)) - fs_) < 0.004, f'P(V>=1) {np.mean(V >= 1):.3f}, E[V/R] {np.mean(V / np.maximum(V + Sx, 1)):.4f}')

# ------------------------------------------------------------------------------------------------ fluency
for name, fams in (('fluency-l2-measuring-surprise', None), ('fluency-l4-t-test', None)):
    F = J(name)['families']
    for fi, fam in enumerate(F):
        ck(f'{name} family {fi} key formula', ('sqrt(n)' in fam['let']['key'] or '/rt' in fam['let']['key'].replace(' ', '') or 'sqrt(y)' in fam['let']['key']))
F = J('fluency-l2-measuring-surprise')['families']
for trial in range(200):
    xh = int(RNG.integers(-40, 41)) or 1; sig = float(RNG.choice(F[0]['vars']['sig']['pick'])); n_, rt = F[0]['vars']['nr']['pick'][int(RNG.integers(0, 9))]
    env = {'xh': xh, 'sig': sig, 'n': n_, 'rt': rt}
    k_ = eval(F[0]['let']['key'], {}, env); ok = abs(k_ - (xh / 100) / (sig / math.sqrt(n_))) < 1e-12 and abs(eval(F[0]['let']['bysig'], {}, env) - (xh / 100) / sig) < 1e-12 and abs(eval(F[0]['let']['byn'], {}, env) - (xh / 100) / (sig / n_)) < 1e-12
    if not ok: break
ck('fluency-l2 family 0: key and both slips are the named computations', ok)
F4 = J('fluency-l4-t-test')['families']
env = {'xh': 12, 'sh': 15, 'n': 10, 'sqrt': math.sqrt}
ck('fluency-l4 family 0: key, no-root and df-root slips are the named computations', abs(eval(F4[0]['let']['key'], {}, env) - 1.2 / (1.5 / math.sqrt(10))) < 1e-12 and abs(eval(F4[0]['let']['nort'], {}, env) - 0.8) < 1e-12 and abs(eval(F4[0]['let']['dfroot'], {}, env) - 2.4) < 1e-12)
env = {'sr': 0.8, 'y': 5, 'sqrt': math.sqrt}
ck('fluency-l4 family 1: t = SR sqrt(T) and both slips', abs(eval(F4[1]['let']['key'], {}, env) - 0.8 * math.sqrt(5)) < 1e-12 and eval(F4[1]['let']['times'], {}, env) == 4.0 and abs(eval(F4[1]['let']['over'], {}, env) - 0.8 / math.sqrt(5)) < 1e-12)

# ------------------------------------------------------------------------------------------------ code feedback reachability
# The code widget's key `error` fires only when the code fails to load (docs/AUTHORING.md, engine pass 7, package 1); an
# exception raised inside test N gives test-N. A byKey.error line that tells the learner to replace `...` is therefore
# reachable only if the starter itself fails to load.
def loads(w):
    try:
        ns = {}; exec(w.get('prelude', ''), ns); exec(w['starter'], ns); return True
    except Exception:
        return False
code_units = [('l3-p-value', lambda d: d['screens'][8]), ('l4-t-test', lambda d: d['screens'][8]), ('l6-power', lambda d: d['screens'][8]), ('l8-two-groups', lambda d: d['screens'][8]),
              ('l9-twenty-tests', lambda d: d['screens'][8]), ('l10-correcting', lambda d: d['screens'][9]), ('homework-1', lambda d: d['items'][5]), ('homework-2', lambda d: d['items'][4]), ('homework-3', lambda d: d['items'][5])]
for name, get in code_units:
    u = get(J(name)); line = (u.get('feedback', {}).get('byKey', {}) or {}).get('error')
    if line and '...' in line:
        ck(f'{name} byKey.error names the unfilled `...`, which must fail at load to be shown', not loads(u['widget']), 'the starter loads, so leaving `...` gives test-1, never `error`')

# ------------------------------------------------------------------------------------------------ summary
bad = [r for r in results if not r[1]]
print(f'\n{len(results)} checks, {len(results) - len(bad)} passed, {len(bad)} failed, {len(skips)} skipped (pattern not found)')
for s in skips:
    print('skip ' + s)
sys.exit(1 if bad else 0)
