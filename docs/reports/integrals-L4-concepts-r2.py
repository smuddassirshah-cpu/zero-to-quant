#!/usr/bin/env python3
"""Concept audit, integrals level 4, round 2 (blind): every recomputed key, slip, accept figure and printed figure,
and every empirical claim, for l14 to l17, review-4, homework-4, problems-4 and fluency-l14.

Run from anywhere with the venv Python:  python docs/reports/integrals-L4-concepts-r2.py
Set ZQ_LOCAL_CDN=<pkgs> to also grade the code-widget sweep through the page harness (tools/code-runner.mjs, Pyodide 0.27.7).
Exit 0 on correct content. A check that fails because the content is wrong stays failing and is a finding
(the audit file names each one)."""
import json, math, os, subprocess, sys, tempfile, itertools
from math import log, pi, sqrt, sin, cos, atan, asin, exp, erf
import numpy as np
from scipy import integrate, stats
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.normpath(os.path.join(HERE, '..', '..', 'app'))
DIR = os.path.join(APP, 'content', 'courses', 'integrals')
J = {}
RAW = {}
for f in ['l14-splitting-fractions', 'l15-circles-and-powers', 'l16-infinite-height', 'l17-solids-of-revolution',
          'review-4', 'homework-4', 'problems-4', 'fluency-l14-splitting-fractions']:
    RAW[f] = open(os.path.join(DIR, f + '.json'), encoding='utf8').read()
    J[f] = json.loads(RAW[f])

fails = []
n_checks = 0


def check(name, ok, detail=''):
    global n_checks
    n_checks += 1
    if not ok:
        fails.append(name)
        print('FAIL', name, detail)


def get(f, path):
    o = J[f]
    for p in path:
        o = o[p]
    return o


def key(f, path, value, dp):
    """The authored key at path equals value rounded to dp places."""
    k = get(f, path + ['widget', 'answer'])
    check(f'{f} {path} key', abs(k - round(value, dp)) < 1e-9 or abs(k - value) < 1e-12, f'key {k} computed {value}')


def slip(f, path, sid, value, dp):
    """The wrong[] entry sid at path equals value (the mistake its feedback line names) rounded to dp places."""
    ws = {w['id']: w for w in get(f, path + ['widget', 'wrong'])}
    check(f'{f} {path} slip {sid} present', sid in ws)
    if sid in ws:
        v = ws[sid]['value']
        check(f'{f} {path} slip {sid}', abs(v - round(value, dp)) < 1e-9 or abs(v - value) < 1e-12, f'slip {v} computed {value}')
        check(f'{f} {path} slip {sid} has a line', sid in get(f, path + ['feedback', 'byKey']))


def fig(f, printed, value, tol, note=''):
    """A printed figure appears in the file and agrees with value to tol (half a unit of its last place)."""
    check(f'{f} prints "{printed}" {note}', printed in RAW[f] or printed.replace('\\', '\\\\') in RAW[f], 'text not found')
    num = float(printed.replace(',', '').split()[0]) if isinstance(printed, str) and note != 'raw' else None
    if num is not None:
        check(f'{f} figure {printed} {note}', abs(num - value) <= tol, f'printed {num} computed {value}')


def quad(fn, a, b, **kw):
    return integrate.quad(fn, a, b, limit=200, **kw)[0]


x = sp.symbols('x', positive=True)

# ---------------------------------------------------------------- l14 partial fractions
F = 'l14-splitting-fractions'
S = lambda i: ['screens', i]
Q = lambda i: ['quiz', i]
xx = sp.symbols('xx')
# screen 0: the two failed moves
u = sp.symbols('u', positive=True)
check('l14 s0 substitution form', sp.simplify(1 / (xx**2 - 1) * sp.diff(sp.sqrt(u + 1), u) - 1 / (2 * u * sp.sqrt(u + 1))).subs(xx, sp.sqrt(u + 1)) == 0)
check('l14 s0 parts form', sp.simplify(sp.diff(xx / (xx**2 - 1), xx) + 2 * xx**2 / (xx**2 - 1)**2 - 1 / (xx**2 - 1)) == 0)
# screens 1, 2: A = 1/2, B = -1/2
check('l14 s1 split', sp.simplify(1 / (xx**2 - 1) - sp.Rational(1, 2) * (1 / (xx - 1) - 1 / (xx + 1))) == 0)
check('l14 s1 key', get(F, S(1) + ['widget', 'answer']) == {'A': 0.5, 'B': -0.5})
check('l14 s1 caption value at 2', abs((0.5 + -0.5 / 3) - 1 / 3) < 1e-12)
key(F, S(2), -0.5, 3); slip(F, S(2), 'sign', 0.5, 3); slip(F, S(2), 'flipped', -2 / 1, 3)
# screen 3
v = quad(lambda t: 1 / (t * t - 1), 2, 3)
check('l14 s3 closed form', abs(v - 0.5 * log(1.5)) < 1e-10)
key(F, S(3), v, 4)
slip(F, S(3), 'log-of-bottom', log(8) - log(3), 4)
slip(F, S(3), 'lost-half', log(1.5), 4)
slip(F, S(3), 'plus-sign', 0.5 * (log(2) + log(4)) - 0.5 * (log(1) + log(3)), 4)
fig(F, '0.125', 1 / 8, 1e-9); fig(F, '0.333', 1 / 3, 5e-4)
# screen 4: repeated factor
check('l14 s4 split', sp.simplify(1 / (xx**2 * (xx + 1)) - (-1 / xx + 1 / xx**2 + 1 / (xx + 1))) == 0)
check('l14 s4 key', get(F, S(4) + ['widget', 'answer']) == -1)
check('l14 s4 zero slip: gap is 1/x', sp.simplify((0 / xx + 1 / xx**2 + 1 / (xx + 1)) - 1 / (xx**2 * (xx + 1)) - 1 / xx) == 0)
check('l14 s4 plus-one slip: gap is 2/x', sp.simplify((1 / xx + 1 / xx**2 + 1 / (xx + 1)) - 1 / (xx**2 * (xx + 1)) - 2 / xx) == 0)
# screen 5: irreducible quadratic
check('l14 s5 split', sp.simplify(1 / (xx * (xx**2 + 1)) - (1 / xx - xx / (xx**2 + 1))) == 0)
check('l14 s5 antiderivative', sp.simplify(sp.diff(sp.log(x) - sp.log(x**2 + 1) / 2, x) - 1 / (x * (x**2 + 1))) == 0)
for w, e in [('no-half', sp.log(x) - sp.log(x**2 + 1)), ('arctan', sp.log(x) - sp.atan(x))]:
    check(f'l14 s5 wrong {w} is wrong', sp.simplify(sp.diff(e, x) - 1 / (x * (x**2 + 1))) != 0)
# screen 6: divide first
v = quad(lambda t: (t * t + 1) / (t * t - 1), 2, 3)
key(F, S(6), v, 4); check('l14 s6 closed form', abs(v - (1 + log(1.5))) < 1e-10)
slip(F, S(6), 'no-division', quad(lambda t: 1 / (t - 1) - 1 / (t + 1), 2, 3), 4)
slip(F, S(6), 'whole-part', 1, 4)
check('l14 s6 cover-up values', sp.limit((xx**2 + 1) / (xx + 1), xx, 1) == 1 and sp.limit((xx**2 + 1) / (xx - 1), xx, -1) == -1)
check('l14 s6 gap segment', abs((17 / 15) - 1.1333) < 5e-5 and abs((1 / 3 - 1 / 5) - 0.1333) < 5e-5)
# screen 7: count of constants
pf = sp.apart(1 / (xx * (xx - 2)**2 * (xx**2 + 1)), xx)
check('l14 s7 five constants', sp.degree(sp.denom(sp.together(1 / (xx * (xx - 2)**2 * (xx**2 + 1)))), xx) == 5 and len(pf.args) == 4)
# screen 9: logit
check('l14 s9 derivative of log-odds', sp.simplify(sp.diff(sp.log(xx / (1 - xx)), xx) - 1 / (xx * (1 - xx))) == 0)
v = quad(lambda p: 1 / (p * (1 - p)), 0.2, 0.8)
key(F, S(9), v, 4); check('l14 s9 closed form', abs(v - 2 * log(4)) < 1e-10)
slip(F, S(9), 'one-side', log(4), 4)
slip(F, S(9), 'sign-slip', (log(0.8) + log(0.2)) - (log(0.2) + log(0.8)), 4)
fig(F, '1.3863', log(4), 5e-5)
# screen 10: logistic
tt = log(9) / 0.5
key(F, S(10), tt, 2)
s_of = lambda t: 1 / (1 + 9 * exp(-0.5 * t))
check('l14 s10 solution curve', abs(s_of(0) - 0.1) < 1e-12 and abs(s_of(tt) - 0.5) < 1e-12)
h = 1e-6
check('l14 s10 curve solves s\' = 0.5 s (1 - s)', all(abs((s_of(t + h) - s_of(t - h)) / (2 * h) - 0.5 * s_of(t) * (1 - s_of(t))) < 1e-8 for t in (0, 2, 5, 9)))
slip(F, S(10), 'forgot-k', log(9), 2); slip(F, S(10), 'times-k', log(9) * 0.5, 2); slip(F, S(10), 'ratio', log(5) / 0.5, 2)
fig(F, '2.1972', log(9), 5e-5)
# quiz
v = quad(lambda t: 1 / (t * (t + 1)), 1, 2)
key(F, Q(0), v, 4); check('l14 q0 closed', abs(v - log(4 / 3)) < 1e-10)
slip(F, Q(0), 'log-of-bottom', log(6) - log(2), 4); slip(F, Q(0), 'one-piece', log(2), 4)
check('l14 q0 derivative quoted', sp.simplify(sp.diff(sp.log(x * (x + 1)), x) - (2 * x + 1) / (x * (x + 1))) == 0)
check('l14 q1 lone B/x^2 form has no solution', sp.solve(sp.Poly(sp.symbols('A') * (xx + 1) + sp.symbols('B') * xx**2 - 1, xx).coeffs(), dict=True) == [])
check('l14 q2 split', sp.simplify(1 / (xx**2 + 3 * xx + 2) - (1 / (xx + 1) - 1 / (xx + 2))) == 0)
v = quad(lambda t: (3 * t + 5) / ((t + 1) * (t + 2)), 0, 1)
key(F, Q(3), v, 4); check('l14 q3 closed', abs(v - log(6)) < 1e-10)
check('l14 q3 split', sp.simplify((3 * xx + 5) / ((xx + 1) * (xx + 2)) - (2 / (xx + 1) + 1 / (xx + 2))) == 0)
slip(F, Q(3), 'first-only', 2 * log(2), 4); slip(F, Q(3), 'swapped', log(2) + 2 * log(1.5), 4)
fig(F, '0.4055', log(1.5), 5e-5)

# ---------------------------------------------------------------- l15 trigonometric integrals and substitution
F = 'l15-circles-and-powers'
g = lambda t: sqrt(max(0.0, 1 - t * t))
def trap(fn, a, b, n):
    hh = (b - a) / n
    return hh * (fn(a) / 2 + sum(fn(a + i * hh) for i in range(1, n)) + fn(b) / 2)
rows = get(F, S(0) + ['canvas', 'params', 'rows'])
errs = []
for r in rows:
    n = int(r[0]); T = trap(g, 0, 1, n); errs.append(pi / 4 - T)
    check(f'l15 s0 T_{n}', abs(float(r[1]) - T) < 5.1e-5, f'{r[1]} vs {T}')
    check(f'l15 s0 error {n}', abs(float(r[2]) - (pi / 4 - T)) < 5.1e-5, f'{r[2]} vs {pi / 4 - T}')
ratios = [errs[i] / errs[i + 1] for i in range(3)]
check('l15 s0 "factor of about 2.8 per doubling"', all(abs(r - 2.8) < 0.06 for r in ratios), str(ratios))
check('l15 s0 parts form', sp.simplify(sp.diff(x * sp.sqrt(1 - x**2), x) + x**2 / sp.sqrt(1 - x**2) - sp.sqrt(1 - x**2)) == 0)
# screen 1
check('l15 s1 point P', abs(sin(0.8) - 0.7174) < 5e-5 and abs(cos(0.8) - 0.6967) < 5e-5)
check('l15 s1 quoted readings', abs(sin(0.8) - 0.717) < 5e-4 and abs(cos(0.8) - 0.697) < 5e-4 and abs(1 - sin(0.8) - 0.283) < 5e-4)
ctl = get(F, S(1) + ['canvas', 'controls', 0])
check('l15 s1 slider can show theta = 0.8', abs(round((0.8 - ctl['min']) / ctl['step']) * ctl['step'] + ctl['min'] - 0.8) < 1e-9 and ctl['min'] <= 0.8 <= ctl['max'])
# screen 2
v = quad(lambda t: sin(t)**2, 0, pi)
key(F, S(2), v, 4); slip(F, S(2), 'box', pi, 4); slip(F, S(2), 'quarter', v / 2, 4); slip(F, S(2), 'power-rule', sin(pi)**3 / 3 - 0, 4)
# screen 3
anti = -sp.cos(x) + sp.cos(x)**3 / 3
check('l15 s3 antiderivative', sp.simplify(sp.diff(anti, x) - sp.sin(x)**3) == 0)
for w, e in [('power-rule', sp.sin(x)**4 / 4), ('sign', sp.cos(x) - sp.cos(x)**3 / 3), ('no-third', -sp.cos(x) + sp.cos(x)**3)]:
    check(f'l15 s3 wrong {w} is wrong', sp.simplify(sp.diff(e, x) - sp.sin(x)**3) != 0)
# screen 4
v = quad(lambda t: cos(t)**2, 0, pi / 2)
key(F, S(4), v, 4); check('l15 s4 equals quarter disc', abs(v - quad(g, 0, 1)) < 1e-7)
slip(F, S(4), 'forgot-half', quad(lambda t: 1 + cos(2 * t), 0, pi / 2), 4); slip(F, S(4), 'forgot-dx', quad(cos, 0, pi / 2), 4)
# screen 5
v = quad(lambda t: 1 / (1 + t * t), 0, sqrt(3))
key(F, S(5), v, 4); check('l15 s5 closed', abs(v - pi / 3) < 1e-10)
slip(F, S(5), 'just-dx', sqrt(3), 4); slip(F, S(5), 'log', 0.5 * log(1 + 3), 4)
check('l15 s5 area from 0 to 1 is pi/4', abs(quad(lambda t: 1 / (1 + t * t), 0, 1) - pi / 4) < 1e-10)
# screen 6
v = quad(lambda t: 1 / sqrt(4 - t * t), 0, 1)
key(F, S(6), v, 4); check('l15 s6 closed', abs(v - pi / 6) < 1e-10)
slip(F, S(6), 'forgot-a', asin(1), 4); slip(F, S(6), 'extra-half', pi / 12, 4)
check('l15 s6 derivative check', sp.simplify(sp.diff(sp.asin(x / 2), x) - 1 / sp.sqrt(4 - x**2)) == 0)
# screen 7
v = quad(g, 0, sqrt(3) / 2)
key(F, S(7), v, 4); check('l15 s7 closed', abs(v - (pi / 6 + sqrt(3) / 8)) < 1e-9)
G = lambda t: t / 2 + sin(2 * t) / 4
kept_exact = G(sqrt(3) / 2) - G(0)       # the limits 0 and sqrt(3)/2 kept for theta
kept_866 = G(0.866) - G(0)               # the same with the rounded 0.866 the feedback quotes
ws = {w['id']: w for w in get(F, S(7) + ['widget', 'wrong'])}
check('l15 s7 kept-limits slip is caught by its band', abs(ws['kept-limits']['value'] - kept_exact) <= ws['kept-limits']['tol']['abs'] and abs(ws['kept-limits']['value'] - kept_866) <= ws['kept-limits']['tol']['abs'])
# Finding 1 (fixed): the printed kept-limits figure must be the 4-place rounding of both computations.
# Fix pass: read the figure from the content instead of a hardcoded copy of the old sentence.
import re as _re
_m = _re.search(r'Keeping the old limits gives (0\.\d{4})', get(F, S(7) + ['explain', 'text']))
_kp = float(_m.group(1)) if _m else float('nan')
check('l15 s7 printed "Keeping the old limits gives ..." is the 4-place rounding', abs(_kp - round(kept_exact, 4)) < 1e-9 and abs(_kp - round(kept_866, 4)) < 1e-9 and ws['kept-limits']['value'] == _kp, f'printed {_kp}, computed {kept_exact:.6f} (exact limit) and {kept_866:.6f} (0.866)')
slip(F, S(7), 'forgot-dx', quad(cos, 0, pi / 3), 4)
# screen 8, quiz 1: the three substitutions
th = sp.symbols('theta', positive=True)
check('l15 s8 sine row', sp.simplify(sp.sqrt(9 - (3 * sp.sin(th))**2).subs(th, 0.7) - 3 * sp.cos(0.7)) < 1e-12)
check('l15 s8 tangent row', abs(sqrt(9 + (3 * math.tan(0.7))**2) - 3 / cos(0.7)) < 1e-12)
check('l15 s8 secant row', abs(sqrt((3 / cos(0.7))**2 - 9) - 3 * math.tan(0.7)) < 1e-12)
# screen 9
check('l15 s9 arcsin derivative', sp.simplify(sp.diff(sp.asin(x), x) - 1 / sp.sqrt(1 - x**2)) == 0)
# screen 10: Cauchy
cau = stats.cauchy()
key(F, S(10), cau.cdf(1) - cau.cdf(-1), 3)
slip(F, S(10), 'normal-habit', stats.norm.cdf(1) - stats.norm.cdf(-1), 4); slip(F, S(10), 'one-side', cau.cdf(1) - cau.cdf(0), 3)
slip(F, S(10), 'no-pi', atan(1) - atan(-1), 4)
check('l15 s10 total area 1', abs(quad(lambda t: 1 / (pi * (1 + t * t)), -np.inf, np.inf) - 1) < 1e-9)
sig = 1 / stats.norm.ppf(0.75)
check('l15 s10 normal with quartiles +-1 puts under 0.1% beyond +-5', 2 * stats.norm.sf(5 / sig) < 0.001, str(2 * stats.norm.sf(5 / sig)))
check('l15 s10 Cauchy puts 12.6% beyond +-5', abs(2 * cau.sf(5) - 0.126) < 5e-4, str(2 * cau.sf(5)))
# screen 11: the mean integral
rows = get(F, S(11) + ['canvas', 'params', 'rows'])
vals = []
for r in rows:
    b = float(r[0].replace(',', '')); val = log(1 + b * b) / (2 * pi); vals.append(val)
    check(f'l15 s11 row b={r[0]}', abs(float(r[1]) - val) < 5.1e-5, f'{r[1]} vs {val}')
    check(f'l15 s11 row b={r[0]} by quadrature', abs(quad(lambda t: t / (pi * (1 + t * t)), 0, b) - val) < 1e-6)
steps = [float(rows[i + 1][1]) - float(rows[i][1]) for i in range(3)]
# Finding 6 (fixed): the caption now says each tenfold step "adds about 0.73"; the printed steps are 0.7314, 0.7329, 0.7329.
# Fix pass: check the claim the caption now makes, read from the content.
_cap = get(F, S(11) + ['canvas', 'state', 'caption'])
check('l15 s11 caption: each tenfold step in the printed column adds about 0.73', 'adds about 0.73' in _cap and 'same amount' not in _cap and all(abs(s - 0.73) < 5e-3 for s in steps), str([round(s, 4) for s in steps]))
check('l15 s11 ln10/pi = 0.733', abs(log(10) / pi - 0.733) < 5e-4)
check('l15 s11 "value at b = 100 is about 1.47"', abs(vals[1] - 1.47) < 5e-3)
# quiz
v = quad(lambda t: sin(t)**3, 0, pi / 2)
key(F, Q(0), v, 4); slip(F, Q(0), 'power-rule', 1 / 4, 4); slip(F, Q(0), 'no-third', (-cos(pi / 2) + cos(pi / 2)**3) - (-1 + 1), 4)
slip(F, Q(0), 'whole-arch', quad(lambda t: sin(t)**3, 0, pi), 4)
check('l15 q2 key', sp.simplify(sp.diff(sp.log(1 + x**2) / 2, x) - x / (1 + x**2)) == 0)
v = quad(lambda t: 1 / (4 + t * t), 0, 2)
key(F, Q(3), v, 4); check('l15 q3 closed', abs(v - pi / 8) < 1e-10)
slip(F, Q(3), 'forgot-half', atan(1), 4); slip(F, Q(3), 'no-a', atan(2), 4)

# ---------------------------------------------------------------- l16 integrands that blow up
F = 'l16-infinite-height'
stops = get(F, S(0) + ['canvas', 'controls', 0, 'stops'])
cap = lambda a: 2 - 2 * sqrt(a)
check('l16 s0 stops include the quoted a', all(a in stops for a in (0.25, 0.01, 0.001, 0.0001)))
for a, pr in [(0.25, 1.0000), (0.01, 1.8000), (0.001, 1.9368), (0.0001, 1.9800)]:
    check(f'l16 s0 caption at {a}', abs(round(cap(a), 4) - pr) < 1e-9)
    check(f'l16 s0 caption is the integral at {a}', abs(quad(lambda t: t**-0.5, a, 1) - cap(a)) < 1e-8)
key(F, S(1), 1.5, 3); check('l16 s1 limit', abs(quad(lambda t: t**(-1 / 3), 0, 1) - 1.5) < 1e-7)
slip(F, S(1), 'multiplied', 2 / 3, 4); slip(F, S(1), 'l11-rule', 1 / (1 / 3 - 1), 3)
check('l16 s2 antiderivative', sp.simplify(sp.diff(x * sp.log(x) - x, x) - sp.log(x)) == 0)
check('l16 s2 a ln a -> 0', sp.limit(x * sp.log(x), x, 0, '+') == 0)
key(F, S(2), quad(log, 0, 1), 3); slip(F, S(2), 'sign', 1, 3); slip(F, S(2), 'forgot-minus-x', 1 * log(1) - 0, 3)
v = quad(lambda t: exp(-t) / sqrt(t), 0, 1)
check('l16 s3 value sqrt(pi) erf(1) = 1.4936', abs(v - sqrt(pi) * erf(1)) < 1e-7 and abs(v - 1.4936) < 5e-5, str(v))
check('l16 s3 bounds', 2 / math.e < v < 2 and abs(2 / math.e - 0.7358) < 5e-5)
# screen 4: the code widget, replicated in CPython in the page's order (first failing test names the key)
W = get(F, S(4) + ['widget'])
def run(src):
    ns = {}
    try:
        exec(W.get('prelude', '') + '\n' + src, ns)
    except Exception:
        return 'error'
    for i, t in enumerate(W['tests'], 1):
        try:
            r = eval(t['call'], ns)
            if not math.isclose(float(r), float(eval(t['expect'])), rel_tol=1e-9, abs_tol=1e-12):
                return f'test-{i}'
        except Exception:
            return f'test-{i}'
    return 'pass'
check('l16 s4 solution passes', run(W['solution']) == 'pass')
check('l16 s4 starter fails', run(W['starter']) != 'pass')
mk = lambda body: 'def midpoint(f, a, b, n):\n' + body + '\n'
LOOP = '    h = (b - a) / n\n    total = 0.0\n    for i in range(n):\n'
progs = {
    'left ends': ('test-1', mk(LOOP + '        total += f(a + i * h)\n    return h * total'), 0.21875),
    'right ends': ('test-1', mk(LOOP + '        total += f(a + (i + 1) * h)\n    return h * total'), 0.46875),
    'trapezium': ('test-1', mk(LOOP + '        total += (f(a + i * h) + f(a + (i + 1) * h)) / 2\n    return h * total'), 0.34375),
    'midpoint sum that also calls f at the left end': ('test-6', mk(LOOP + '        left = f(a + i * h)\n        total += f(a + (i + 0.5) * h)\n    return h * total'), None),
    'midpoint returned, trapezium computed beside it': ('test-6', mk('    h = (b - a) / n\n    total = 0.0\n    t2 = 0.0\n    for i in range(n):\n        total += f(a + (i + 0.5) * h)\n        t2 += (f(a + i * h) + f(a + (i + 1) * h)) / 2\n    return h * total'), None),
    'correct, running x': ('pass', mk('    h = (b - a) / n\n    x = a + h / 2\n    total = 0.0\n    for _ in range(n):\n        total += f(x)\n        x += h\n    return total * h'), None),
    'correct, fsum': ('pass', mk('    h = (b - a) / n\n    return h * math.fsum(f(a + (i + 0.5) * h) for i in range(n))'), None),
    'WRONG Simpson': ('fail', mk(LOOP + '        l = a + i * h\n        total += (f(l) + 4 * f(l + h / 2) + f(l + h)) / 6\n    return h * total'), None),
    'WRONG two-point Gauss': ('fail', mk('    h = (b - a) / n\n    d = h / (2 * math.sqrt(3))\n    total = 0.0\n    for i in range(n):\n        c = a + (i + 0.5) * h\n        total += (f(c - d) + f(c + d)) / 2\n    return h * total'), None),
    'WRONG centres at (i + 0.4999) h': ('fail', mk(LOOP + '        total += f(a + (i + 0.4999) * h)\n    return h * total'), None),
}
for name, (want, src, symptom) in progs.items():
    got = run(src)
    check(f'l16 s4 program "{name}" -> {want}', (got != 'pass') if want == 'fail' else got == want, got)
    if symptom is not None:
        ns = {}; exec('import math\n' + src, ns)
        check(f'l16 s4 symptom {symptom} for {name}', abs(ns['midpoint'](lambda t: t * t, 0, 1, 4) - symptom) < 1e-12)
def mid(fn, a, b, n):
    hh = (b - a) / n
    return hh * sum(fn(a + (i + 0.5) * hh) for i in range(n))
check('l16 s4 test expectations', all(math.isclose(v, float(t['expect']), rel_tol=1e-12) for v, t in zip(
    [mid(lambda t: t * t, 0, 1, 4), mid(lambda t: 2 * t + 1, 0, 3, 1), mid(lambda t: 5, 2, 7, 8), mid(cos, 0, 1, 10), mid(lambda t: t**3, -1, 2, 3),
     mid(lambda t: t**-0.5, 0, 1, 10), mid(lambda t: t**-0.5, 0, 1, 100)], W['tests'])))
try:
    (lambda t: t**-0.5)(0); msg = ''
except ZeroDivisionError as e:
    msg = str(e)
check('l16 s4 console message', msg == '0.0 cannot be raised to a negative power' and msg in RAW[F])
# screen 5
rows = get(F, S(5) + ['canvas', 'params', 'rows'])
E = []
for r in rows:
    n = int(r[0]); M = mid(lambda t: t**-0.5, 0, 1, n); E.append(2 - M)
    check(f'l16 s5 M_{n}', abs(float(r[1]) - M) < 5.1e-5 and abs(float(r[2]) - (2 - M)) < 5.1e-5, f'{M}')
    ec = sin(1) - mid(cos, 0, 1, n)
    check(f'l16 s5 cos error at {n} is 3.5e-{2 + 2 * round(math.log10(n))}', abs(abs(ec) * n * n * 100 - 3.5) < 0.05, f'{ec}')
check('l16 s5 true ratios are 3.16', abs(E[0] / E[1] - 3.16) < 5e-3 and abs(E[1] / E[2] - 3.16) < 5e-3, f'{E[0] / E[1]} {E[1] / E[2]}')
# Finding 2 (fixed): from the table's own figures the ratios are 0.1911 / 0.0605 = 3.16 and 0.0605 / 0.0191 = 3.17.
# Fix pass: read the two ratios the hint now prints and recompute them from the printed column.
_m = _re.search(r'The ratios are (\d\.\d\d) and (\d\.\d\d)', get(F, S(5) + ['hints', 2, 'text']))
_r = [float(_m.group(1)), float(_m.group(2))] if _m else [float('nan')] * 2
_pc = [float(r[2]) for r in rows]
check('l16 s5 hint ratios from the printed column', abs(round(_pc[0] / _pc[1], 2) - _r[0]) < 1e-9 and abs(round(_pc[1] / _pc[2], 2) - _r[1]) < 1e-9, f'printed {_r}, computed {_pc[0] / _pc[1]:.4f} {_pc[1] / _pc[2]:.4f}')
check('l16 s5 first-strip account', abs((2 - sqrt(2)) - 0.59) < 5e-3 and all(abs((2 - sqrt(2)) / sqrt(n) / e - 1) < 0.04 for n, e in zip((10, 100, 1000), E)))
check('l16 s5 "a factor of 10 would give 0.0191 at n = 100"', abs(0.1911 / 10 - 0.0191) < 5e-5)
# screens 6 to 9
check('l16 s6 half area 1/a - 1', all(abs(quad(lambda t: t**-2, a, 1) - (1 / a - 1)) < 1e-6 for a in (0.5, 0.2, 0.1, 0.05, 0.02)) and abs(1 / 0.02 - 1 - 49) < 1e-9)
check('l16 s6 stops include 0.02', 0.02 in get(F, S(6) + ['canvas', 'controls', 0, 'stops']))
key(F, S(7), 2 * quad(lambda t: t**-0.5, 0, 1), 3); slip(F, S(7), 'one-half', 2, 3); slip(F, S(7), 'cancel', 0, 3)
p = sp.symbols('p', positive=True); a_ = sp.symbols('a', positive=True)
check('l16 s8 formula', sp.simplify(sp.integrate(x**(-sp.Rational(1, 3)), (x, a_, 1)) - (1 - a_**sp.Rational(2, 3)) / sp.Rational(2, 3)) == 0)
check('l16 s8 table', abs(quad(lambda t: t**-1.5, 1, np.inf) - 2) < 1e-7 and abs(quad(lambda t: t**-2.0, 1, np.inf) - 1) < 1e-7 and abs(quad(lambda t: t**-0.5, 0, 1) - 2) < 1e-7)
# screen 10: chi-square(1)
chi = lambda t: t**-0.5 * exp(-t / 2) / sqrt(2 * pi)
v = quad(chi, 0, 1)
check('l16 s10 density is chi-square(1)', all(abs(chi(t) - stats.chi2.pdf(t, 1)) < 1e-12 for t in (0.1, 1, 3)))
key(F, S(10), v, 4); check('l16 s10 equals P(|Z| <= 1)', abs(v - (stats.norm.cdf(1) - stats.norm.cdf(-1))) < 1e-8)
slip(F, S(10), 'one-side', stats.norm.cdf(1) - 0.5, 4); slip(F, S(10), 'no-exp', quad(lambda t: t**-0.5 / sqrt(2 * pi), 0, 1), 4)
# screen 11: arcsine law
arc = lambda t: 1 / (pi * sqrt(t * (1 - t)))
v = quad(arc, 0, 0.1)
key(F, S(11), v, 4); check('l16 s11 closed', abs(v - 2 / pi * asin(sqrt(0.1))) < 1e-8)
slip(F, S(11), 'uniform-habit', 0.1, 4)
ws = {w['id']: w for w in get(F, S(11) + ['widget', 'wrong'])}
check('l16 s11 no-two-pi slip caught by its band', abs(ws['no-two-pi']['value'] - asin(sqrt(0.1))) <= ws['no-two-pi']['tol']['abs'])
check('l16 s11 whole range', abs(quad(arc, 0, 1) - 1) < 1e-7)
# quiz
key(F, Q(0), quad(lambda t: t**-0.8, 0, 1), 3); slip(F, Q(0), 'l11-rule', 1 / (0.8 - 1), 3); slip(F, Q(0), 'p-times', 0.8, 3)
check('l16 q1', abs(quad(lambda t: t**-0.9, 0, 1) - 10) < 1e-5)
key(F, Q(2), quad(lambda t: t**-0.5, 0, 9), 3); slip(F, Q(2), 'no-two', sqrt(9), 3); slip(F, Q(2), 'no-root', 2 * 9, 3)
check('l16 q3 exact value pi/2', abs(quad(lambda t: 1 / (sqrt(t) * (1 + t)), 0, 1) - pi / 2) < 1e-7)

# ---------------------------------------------------------------- l17 volumes and arc length
F = 'l17-solids-of-revolution'
key(F, S(0), pi * sum(((i + 0.5) / 3)**2 for i in range(3)), 4)
slip(F, S(0), 'right-edges', pi * sum(((i + 1) / 3)**2 for i in range(3)), 4); slip(F, S(0), 'no-pi', 35 / 36, 4); slip(F, S(0), 'whole-cylinder', pi * 3, 4)
key(F, S(1), quad(lambda t: pi * (t / 3)**2, 0, 3), 4); slip(F, S(1), 'no-pi', 1, 4); slip(F, S(1), 'not-squared', quad(lambda t: pi * t / 3, 0, 3), 4)
check('l17 s1 twelve discs give 3.136', abs(mid(lambda t: pi * (t / 3)**2, 0, 3, 12) - 3.136) < 5e-4)
key(F, S(2), quad(lambda t: pi * t, 0, 4), 2); slip(F, S(2), 'no-pi', 8, 2); slip(F, S(2), 'lost-half', pi * 16, 2)
key(F, S(3), quad(lambda t: pi * (t**2 - t**4), 0, 1), 4)
slip(F, S(3), 'squared-gap', quad(lambda t: pi * (t - t * t)**2, 0, 1), 4); slip(F, S(3), 'no-pi', 2 / 15, 4); slip(F, S(3), 'ignored-hole', pi / 3, 4)
key(F, S(4), quad(lambda t: 2 * pi * t * t * t, 0, 1), 4)
# shells against an independent slicing (washers in y): pi * (1 - y) summed over 0 <= y <= 1
check('l17 s4 shells agree with washers in y', abs(quad(lambda y: pi * (1 - y), 0, 1) - pi / 2) < 1e-10)
slip(F, S(4), 'discs-in-x', quad(lambda t: pi * t**4, 0, 1), 4); slip(F, S(4), 'lost-two', pi / 4, 4); slip(F, S(4), 'no-pi', 0.5, 4)
key(F, S(5), quad(lambda t: pi * t**4, 0, 2), 2); slip(F, S(5), 'squared-integral', pi * (8 / 3)**2, 2); slip(F, S(5), 'not-squared', pi * 8 / 3, 2)
c1 = math.hypot(2, 2**1.5); c2 = math.hypot(2, 8 - 2**1.5)
key(F, S(6), c1 + c2, 4); slip(F, S(6), 'one-chord', sqrt(80), 4); slip(F, S(6), 'run-plus-rise', 12, 4); slip(F, S(6), 'rise-only', 8, 4)
check('l17 s6 printed parts', abs(c1 - 3.4641) < 5e-5 and abs(c2 - 5.5448) < 5e-5 and abs((8 - 2**1.5) - 5.1716) < 5e-5 and abs((8 - 2**1.5)**2 - 26.745) < 5e-4)
L = quad(lambda t: sqrt(1 + 9 * t / 4), 0, 4)
key(F, S(7), L, 4); check('l17 s7 closed', abs(L - 8 / 27 * (10 * sqrt(10) - 1)) < 1e-9 and c1 + c2 < L)
slip(F, S(7), 'no-one', quad(lambda t: 1.5 * sqrt(t), 0, 4), 4); slip(F, S(7), 'no-root', quad(lambda t: 1 + 9 * t / 4, 0, 4), 4)
v = quad(lambda t: 2 * pi * t * sqrt(t), 0, 4)
check('l17 s8 128 pi / 5 = 80.42', abs(v - 128 * pi / 5) < 1e-8 and abs(v - 80.42) < 5e-3)
check('l17 s8 shells agree with washers in y', abs(quad(lambda y: pi * (16 - y**4), 0, 2) - v) < 1e-8)
key(F, S(10), quad(lambda t: pi / t**2, 1, np.inf), 4); slip(F, S(10), 'no-pi', 1, 4); slip(F, S(10), 'double', 2 * pi, 4)
key(F, S(11), quad(lambda r: 2 * pi * r * exp(-r * r), 0, np.inf), 4); slip(F, S(11), 'forgot-2pi', 0.5, 4); slip(F, S(11), 'half', pi / 2, 4)
check('l17 s11 segment height', abs(exp(-0.64) - 0.5273) < 5e-5)
# joint density of two independent N(0, 1/2): (1/pi) exp(-(x^2 + y^2))
check('l17 s11 joint normal with variance 1/2', all(abs(stats.norm.pdf(a, scale=sqrt(0.5)) * stats.norm.pdf(b, scale=sqrt(0.5)) - exp(-(a * a + b * b)) / pi) < 1e-12 for a, b in [(0, 0), (0.3, -1.1), (2, 1)]))
key(F, Q(0), quad(lambda t: pi * 4 * t * t, 0, 1), 4); slip(F, Q(0), 'not-squared', quad(lambda t: pi * 2 * t, 0, 1), 4); slip(F, Q(0), 'no-pi', 4 / 3, 4)
check('l17 q1 2 pi / 5 = 1.2566', abs(2 * pi / 5 - 1.2566) < 5e-5)
key(F, Q(2), quad(lambda t: 2 * pi * t * (2 - t * t), 0, 1), 4)
slip(F, Q(2), 'discs-in-x', quad(lambda t: pi * (2 - t * t)**2, 0, 1), 4); slip(F, Q(2), 'lost-two', 3 * pi / 4, 4)
key(F, Q(3), quad(lambda t: sqrt(1 + t), 0, 3), 4); slip(F, Q(3), 'no-one', quad(sqrt, 0, 3), 4); slip(F, Q(3), 'chord', math.hypot(3, 2 / 3 * 3**1.5), 4)

# ---------------------------------------------------------------- review-4
F = 'review-4'
I = lambda i: ['items', i]
v = quad(lambda t: 1 / (t * (t + 2)), 1, 3)
key(F, I(0), v, 4); check('rv 0 closed forms agree', abs(v - (log(3) - 0.5 * log(5))) < 1e-10 and abs(v - 0.5 * log(9 / 5)) < 1e-10)
slip(F, I(0), 'lost-half', 2 * v, 4); slip(F, I(0), 'log-of-bottom', log(15) - log(3), 4)
key(F, I(1), cau.sf(1), 3); slip(F, I(1), 'half', cau.sf(0), 3); slip(F, I(1), 'three-quarters', cau.cdf(1), 3)
v = quad(lambda t: t**-0.75, 0, 4)
key(F, I(2), v, 4); slip(F, I(2), 'unit-interval', 4, 4); slip(F, I(2), 'l11-rule', 4**0.25 / (0.75 - 1), 4)
key(F, I(3), quad(lambda t: 2 * pi * t**3, 0, 2), 2); slip(F, I(3), 'discs-in-x', quad(lambda t: pi * t**4, 0, 2), 2); slip(F, I(3), 'lost-two', 4 * pi, 2)
check('rv 4 key', sp.simplify(sp.diff(sp.atan(x / 2) / 2, x) - 1 / (x**2 + 4)) == 0)
v = quad(lambda t: 1 / (t * t - 1), 2, np.inf)
key(F, I(6), v, 4); slip(F, I(6), 'forgot-lower', 0, 4); slip(F, I(6), 'lost-half', log(3), 4)
key(F, I(7), quad(lambda t: sqrt(4 - t * t), 0, 2), 4)
slip(F, I(7), 'kept-limits', 4 * (G(2) - G(0)), 4); slip(F, I(7), 'forgot-dx', quad(lambda t: 2 * cos(t), 0, pi / 2), 4)
key(F, I(8), quad(lambda t: 1 / sqrt(1 - t * t), 0, 1), 4); slip(F, I(8), 'area', pi / 4, 4); slip(F, I(8), 'whole-circle', pi, 4)

# ---------------------------------------------------------------- homework-4
F = 'homework-4'
check('hw 0 check line', sp.simplify(sp.diff(sp.log(x / (x + 1)), x) - 1 / (x * (x + 1))) == 0)
check('hw 2 split', sp.simplify(1 / (xx**2 - 9) - sp.Rational(1, 6) * (1 / (xx - 3) - 1 / (xx + 3))) == 0)
key(F, I(3), quad(lambda t: 2 * pi * t * (t - t * t), 0, 1), 4); slip(F, I(3), 'washers-about-x', 2 * pi / 15, 4); slip(F, I(3), 'lost-two', pi / 12, 4)
v = quad(lambda t: log(t) / sqrt(t), 0, 1)
key(F, I(4), v, 3); slip(F, I(4), 'sign', 4, 3); slip(F, I(4), 'half', -2, 3); slip(F, I(4), 'no-second-term', 0, 3)
check('hw 4 antiderivative', sp.simplify(sp.diff(2 * sp.sqrt(x) * sp.log(x) - 4 * sp.sqrt(x), x) - sp.log(x) / sp.sqrt(x)) == 0)
v = quad(lambda t: 1 / (1 + t * t)**2, 0, 1)
key(F, I(5), v, 4); check('hw 5 closed', abs(v - (pi / 8 + 0.25)) < 1e-10)
slip(F, I(5), 'kept-limits', G(1) - G(0), 4); slip(F, I(5), 'no-extra', pi / 8, 4)
check('hw 5 "32 trapezium strips gives 0.6427"', abs(round(trap(lambda t: 1 / (1 + t * t)**2, 0, 1, 32), 4) - 0.6427) < 1e-9)
check('hw 6 A and C are 100', abs(1 / (1 - 0.99) - 100) < 1e-9 and abs(1 / (1.01 - 1) - 100) < 1e-9)
key(F, I(7), 2 * log(19) / 0.8, 2); slip(F, I(7), 'half', log(19) / 0.8, 2); slip(F, I(7), 'no-k', 2 * log(19), 2)
check('hw 7 printed', abs(log(19) - 2.944) < 5e-4 and abs(2 * log(19) - 5.889) < 5e-4)
check('hw 8 model figures', abs(log(101) / (2 * pi) - 0.73) < 5e-3 and abs(log(1 + 1e4) / (2 * pi) - 1.47) < 5e-3 and abs(log(1 + 1e12) / (2 * pi) - 4.40) < 5e-3)

# ---------------------------------------------------------------- problems-4
F = 'problems-4'
P = lambda i, j: ['items', i, 'parts', j]
w = lambda t: 1 / (sqrt(t) * (1 + sqrt(t)) * (2 + sqrt(t)))
key(F, P(0, 0), quad(lambda t: 1 / (2 * sqrt(t)), 0, 4), 6); slip(F, P(0, 0), 'no-half', 4, 6); slip(F, P(0, 0), 'unit-rule', 1, 6)
uu = sp.symbols('uu', positive=True)
check('pr 0.1 antiderivative', sp.simplify(sp.diff(2 * sp.log(1 + uu) - 2 * sp.log(2 + uu), uu) - 2 / ((1 + uu) * (2 + uu))) == 0)
i4 = quad(w, 0, 4); itot = quad(w, 0, 1) + quad(w, 1, np.inf)
key(F, P(0, 2), i4, 12); check('pr 0.2 closed', abs(i4 - 2 * log(1.5)) < 1e-8)
Fu = lambda t: 2 * log((1 + t) / (2 + t))
slip(F, P(0, 2), 't-limits', Fu(4) - Fu(0), 12); slip(F, P(0, 2), 'sign', -2 * log(1.5), 12); slip(F, P(0, 2), 'no-two', log(1.5), 12)
key(F, P(0, 3), 2 * log(2), 12); check('pr 0.3 by quadrature', abs(itot - 2 * log(2)) < 1e-6)
slip(F, P(0, 3), 'no-two', log(2), 12); slip(F, P(0, 3), 'sign', -2 * log(2), 12); slip(F, P(0, 3), 'top-only', 0, 12)
key(F, P(0, 4), log(1.5) / log(2), 12); slip(F, P(0, 4), 'inverse', log(2) / log(1.5), 12); slip(F, P(0, 4), 't-limits', log(5 / 3) / log(2), 12)
check('pr 0.4 tail like t^-3/2', abs(w(1e8) * 1e12 - 1) < 1e-3)
key(F, P(1, 0), pi * quad(lambda t: (1 - t)**-0.5, 0, 1), 9); slip(F, P(1, 0), 'no-pi', 2, 9); slip(F, P(1, 0), 'p-plus', pi / 1.5, 12)
hv = lambda b: quad(lambda t: pi / sqrt(1 - t * t), 0, b)
key(F, P(1, 1), hv(0.5), 9); slip(F, P(1, 1), 'x-limits', pi * 0.5, 12); slip(F, P(1, 1), 'no-pi', pi / 6, 12); slip(F, P(1, 1), 'tan-form', pi * atan(0.5), 12)
key(F, P(1, 2), pi * pi / 2, 12); check('pr 1.2 by quadrature', abs(hv(1) - pi * pi / 2) < 1e-6)
slip(F, P(1, 2), 'no-pi', pi / 2, 12); slip(F, P(1, 2), 'tan-form', pi * atan(1), 12); slip(F, P(1, 2), 'x-limits', pi * 1, 12)
key(F, P(1, 3), sin(pi / 4), 12); check('pr 1.3 half the volume', abs(hv(sin(pi / 4)) - pi * pi / 4) < 1e-8)
slip(F, P(1, 3), 'half-x', 0.5, 12); slip(F, P(1, 3), 'no-sine', pi / 4, 12)
ff = lambda t: t / ((t + 1) * (t + 2))
check('pr 2.0 split', sp.simplify(xx / ((xx + 1) * (xx + 2)) - (-1 / (xx + 1) + 2 / (xx + 2))) == 0)
key(F, P(2, 0), 2, 6); slip(F, P(2, 0), 'sign', -2, 6); slip(F, P(2, 0), 'top-one', 1 / (-2 + 1), 6)
Vy = quad(lambda t: 2 * pi * t * ff(t), 0, 2); Vx = quad(lambda t: pi * ff(t)**2, 0, 2)
key(F, P(2, 1), Vy, 10); check('pr 2.1 closed', abs(Vy - 2 * pi * (2 + log(3) - 4 * log(2))) < 1e-9)
slip(F, P(2, 1), 'no-divide', 2 * pi * (log(3) - 4 * log(2)), 10); slip(F, P(2, 1), 'no-2pi', Vy / (2 * pi), 10); slip(F, P(2, 1), 'disc', Vx, 10)
key(F, P(2, 2), Vx, 10); check('pr 2.2 closed', abs(Vx - pi * (5 / 3 + 4 * log(2 / 3))) < 1e-9)
slip(F, P(2, 2), 'square-integral', pi * quad(ff, 0, 2)**2, 10); slip(F, P(2, 2), 'no-square', pi * quad(ff, 0, 2), 10); slip(F, P(2, 2), 'cross-term', pi * 5 / 3, 10)
check('pr 2.2 integral of f is ln(4/3)', abs(quad(ff, 0, 2) - log(4 / 3)) < 1e-10)
key(F, P(2, 3), round(Vy / Vx), 6); check('pr 2.3 ratio 14.55', abs(Vy / Vx - 14.55) < 5e-3 and abs(2.0485 / 0.1408 - 14.55) < 5e-3)
slip(F, P(2, 3), 'inverse', Vx / Vy, 10); slip(F, P(2, 3), 'square-integral', Vy / (pi * log(4 / 3)**2), 10)
check('pr 2.3 maximum f(sqrt 2) = 0.17', abs(ff(sqrt(2)) - 0.17) < 5e-3 and all(ff(t) <= ff(sqrt(2)) + 1e-12 for t in np.linspace(0, 2, 2001)))
V = quad(lambda t: 2 * pi * t * 2 * sqrt(max(0.0, 1 - (t - 3)**2)), 2, 4)
check('pr 3 theta form equals the shell integral', abs(quad(lambda t: 4 * pi * (3 + sin(t)) * cos(t)**2, -pi / 2, pi / 2) - V) < 1e-7)
key(F, P(3, 0), quad(lambda t: cos(t)**2, -pi / 2, pi / 2), 10)
slip(F, P(3, 0), 'x-limits', G(4) - G(2), 12); slip(F, P(3, 0), 'no-half', pi, 12); slip(F, P(3, 0), 'quarter', pi / 4, 12)
key(F, P(3, 1), 0, 6); slip(F, P(3, 1), 'half-range', quad(lambda t: sin(t) * cos(t)**2, 0, pi / 2), 10); slip(F, P(3, 1), 'x-limits', -cos(4)**3 / 3 + cos(2)**3 / 3, 12)
key(F, P(3, 2), V, 6); check('pr 3.2 6 pi^2 and Pappus', abs(V - 6 * pi * pi) < 1e-6 and abs(V - pi * 2 * pi * 3) < 1e-6)
slip(F, P(3, 2), 'no-half', 12 * pi * pi, 10); slip(F, P(3, 2), 'no-radius', 2 * pi * pi, 10); slip(F, P(3, 2), 'quarter', 3 * pi * pi, 10)
key(F, P(3, 4), 50 / pi**2, 12); slip(F, P(3, 4), 'no-half', 100 / (4 * pi * pi), 12); slip(F, P(3, 4), 'area-times-R', 100 / pi, 12)
check('pr 3.4 scale 1.69', abs(100 / (6 * pi * pi) - 1.69) < 5e-3)

# ---------------------------------------------------------------- fluency-l14: every family over its whole variable grid
def fl_cover():
    bad = 0; n = 0
    for ca, cb, a, b in itertools.product(range(-5, 6), range(-5, 6), range(-4, 5), range(-4, 5)):
        if 0 in (ca, cb, a, b) or a == b:
            continue
        n += 1
        s, t0 = ca + cb, -(ca * b + cb * a)
        top = lambda t: s * t + t0
        A = top(a) / (a - b); B = top(b) / (b - a)          # cover-up, independent of the template
        if abs(A - ca) > 1e-12 or abs(B - cb) > 1e-12 or top(a) != ca * (a - b):
            bad += 1
        offered = []
        if cb != ca: offered.append(cb)
        if a - b != 1 and ca * (a - b) != cb: offered.append(ca * (a - b))
        if ca in offered or len(set(offered)) != len(offered):
            bad += 1
    return bad, n
bad, n = fl_cover(); check(f'fluency cover-up family over {n} draws', bad == 0, str(bad))
def fl_limits():
    bad = 0; n = 0
    for ca, cb in itertools.product(range(-5, 6), repeat=2):
        if 0 in (ca, cb): continue
        for (a, b) in [(-1, -2), (-1, -3), (-1, -4), (-2, -3), (-2, -4), (-3, -4), (-1, -5), (-2, -5)]:
            for (lo, hi) in [(0, 1), (1, 2), (2, 3), (0, 2), (1, 3)]:
                ans = ca * log((hi - a) / (lo - a)) + cb * log((hi - b) / (lo - b))
                if abs(ans) <= 0.01: continue
                n += 1
                s, t0 = ca + cb, -(ca * b + cb * a)
                q = quad(lambda t: (s * t + t0) / ((t - a) * (t - b)), lo, hi)
                sw = cb * log((hi - a) / (lo - a)) + ca * log((hi - b) / (lo - b))
                if abs(q - ans) > 1e-8: bad += 1
                if abs(sw - ans) > 0.0002 and abs(sw + ans) > 0.0002 and abs(sw - ans) < 1.1e-4: bad += 1
                if abs(-ans - ans) < 1.1e-4: bad += 1
    return bad, n
bad, n = fl_limits(); check(f'fluency split-between-limits family over {n} draws', bad == 0, str(bad))
tv = sp.symbols('tv')
bad = 0
for ca, cb, a, d in [(2, -3, 1, 2), (-5, 4, -5, 5), (1, 3, 3, 1), (-2, -1, -1, 4)]:
    b = a + d; s, t0 = ca + cb, -(ca * b + cb * a)
    if sp.simplify(sp.diff(ca * sp.log(tv - a) + cb * sp.log(tv - b), tv) - (s * tv + t0) / ((tv - a) * (tv - b))) != 0: bad += 1
check('fluency split-integrate family', bad == 0)

# ---------------------------------------------------------------- empirical claims (Monte Carlo)
rng = np.random.default_rng(20261201)
# 1. Cauchy: the sample mean does not settle (l15 s11, hw 8): the mean of n draws is again standard Cauchy.
m = rng.standard_cauchy((20000, 400)).mean(axis=1)
q25, q75 = np.quantile(m, [0.25, 0.75])
check('MC: mean of 400 Cauchy draws still has quartiles +-1 (IQR 2)', abs(q25 + 1) < 0.06 and abs(q75 - 1) < 0.06, f'{q25:.3f} {q75:.3f}')
check('MC: P(|mean| <= 1) stays 0.5', abs(np.mean(np.abs(m) <= 1) - 0.5) < 0.015)
zn = rng.standard_normal((20000, 400)).mean(axis=1)
check('MC: a normal mean of 400 does settle (IQR about 2 * 0.6745 / 20)', abs((np.quantile(zn, 0.75) - np.quantile(zn, 0.25)) - 2 * 0.6745 / 20) < 0.004)
# 2. chi-square(1): P(Z^2 <= 1) = 0.6827 (l16 s10)
z = rng.standard_normal(400000)
check('MC: P(Z^2 <= 1) = 0.6827', abs(np.mean(z * z <= 1) - 0.6827) < 0.004)
# 3. arcsine law: share of time a long fair walk is positive (l16 s11); P(share <= 0.1) about 0.2048, and symmetric
steps_ = rng.choice(np.array([-1, 1], dtype=np.int8), size=(20000, 2000))
walk = np.cumsum(steps_, axis=1, dtype=np.int32)
prev = np.concatenate([np.zeros((walk.shape[0], 1), dtype=np.int32), walk[:, :-1]], axis=1)
pos = (walk > 0) | ((walk == 0) & (prev > 0))      # Feller's convention for the time on the positive side
share = pos.mean(axis=1)
lo_, hi_ = np.mean(share <= 0.1), np.mean(share >= 0.9)
check('MC: arcsine law P(share <= 0.1) about 0.205', abs(lo_ - 0.2048) < 0.012, f'{lo_:.4f}')
check('MC: arcsine law P(share >= 0.9) about the same', abs(hi_ - 0.2048) < 0.012, f'{hi_:.4f}')
check('MC: a share below 10% is about twice the uniform 0.1', 1.8 < lo_ / 0.1 < 2.2)
# 4. midpoint error orders (l16 s5): 1/sqrt(n) for x^-1/2, 1/n^2 for cos
e1 = [2 - mid(lambda t: t**-0.5, 0, 1, n) for n in (200, 2000)]
e2 = [abs(sin(1) - mid(cos, 0, 1, n)) for n in (20, 200)]
check('midpoint error orders', abs(e1[0] / e1[1] - sqrt(10)) < 0.01 and abs(e2[0] / e2[1] - 100) < 0.5)
# 5. logistic share (l14 s10, hw 7) by direct numerical solution of the differential equation
for k, s0, s1, t_claim in [(0.5, 0.1, 0.5, 4.39), (0.8, 0.05, 0.95, 7.36)]:
    sol = integrate.solve_ivp(lambda t, y: k * y * (1 - y), [0, 20], [s0], dense_output=True, rtol=1e-10, atol=1e-12)
    check(f'ODE: share reaches {s1} at t = {t_claim}', abs(sol.sol(t_claim)[0] - s1) < 2e-3, str(sol.sol(t_claim)[0]))

# ---------------------------------------------------------------- optional: the code-widget sweep through the page harness
SWEEP = r'''
import fs from 'node:fs'; import path from 'node:path'; import { pathToFileURL } from 'node:url';
const APP = path.resolve(process.argv[2]); const pkgs = process.argv[3];
const { makeRunner } = await import(pathToFileURL(path.join(APP, 'tools/code-runner.mjs')).href);
const runner = makeRunner({ pkgs, root: APP, jobs: 1 });
const W = JSON.parse(fs.readFileSync(path.join(APP, 'content/courses/integrals/l16-infinite-height.json'), 'utf8')).screens[4].widget;
const CASES = JSON.parse(fs.readFileSync(process.argv[4], 'utf8'));
let bad = 0;
for (const [want, label, src] of CASES) {
  const r = await runner.grade(W, src, 'tests'); const got = r.ok ? 'pass' : r.key;
  const ok = want === 'fail' ? !r.ok : got === want; if (!ok) bad++;
  console.log(`${ok ? 'ok  ' : 'BAD '} want ${want} got ${got}: ${label}`);
}
await runner.close(); process.exit(bad ? 1 : 0);
'''
pk = os.environ.get('ZQ_LOCAL_CDN')
if pk:
    d = tempfile.mkdtemp()
    open(os.path.join(d, 'sweep.mjs'), 'w').write(SWEEP)
    cases = [[want, name, 'import math\n\n' + src] for name, (want, src, _) in progs.items()]
    cases += [['pass', 'solution', W['solution']], ['test-1', 'starter', W['starter']]]
    json.dump(cases, open(os.path.join(d, 'cases.json'), 'w'))
    r = subprocess.run(['node', os.path.join(d, 'sweep.mjs'), APP, pk, os.path.join(d, 'cases.json')], capture_output=True, text=True)
    print(r.stdout[-1500:])
    check('page-harness sweep of the midpoint widget (Pyodide)', r.returncode == 0, r.stderr[-300:])
else:
    print('note: ZQ_LOCAL_CDN not set, page-harness sweep skipped (CPython replication ran)')

print(f'{n_checks} checks, {len(fails)} failing')
for f_ in fails:
    print('  failing:', f_)
sys.exit(1 if fails else 0)
