#!/usr/bin/env python3
"""Concept audit, multivar levels 4 and 5, round 3 (blind read at 341cbde).

Recomputes every graded key, every numeric slip from the mistake its feedback line names, and every
printed figure of l13 to l20, review-4/5, homework-4/5 and problems-4/5. Empirical claims get a Monte
Carlo check. Exit 0 means every check passed. A check that fails because the content is wrong stays
failing and is a finding in docs/reviews/audit-multivar-4-5-r3.md.

Run from the repo root with the venv Python:  python docs/reports/multivar-L4-5-concepts-r3.py
"""
import json, math, os, random, re, sys
import numpy as np
from scipy import integrate, special

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
CDIR = os.path.join(ROOT, 'app', 'content', 'courses')
pi, e, sqrt, exp, log = math.pi, math.e, math.sqrt, math.exp, math.log
FAILS, N = [], [0]


def load(name, course='multivar'):
    with open(os.path.join(CDIR, course, name + '.json'), encoding='utf-8') as f:
        return json.load(f)


def text(name):
    with open(os.path.join(CDIR, 'multivar', name + '.json'), encoding='utf-8') as f:
        return json.dumps(json.load(f), ensure_ascii=False)


def ok(cond, label):
    N[0] += 1
    if not cond:
        FAILS.append(label)
        print('FAIL', label)


def key(label, widget, mine, slips=None):
    """The widget's key against my value (inside the widget's own tolerance), then each slip."""
    tol = (widget.get('tol') or {}).get('abs', 0)
    ok(abs(widget['answer'] - mine) <= tol + 1e-9, f'{label} key {widget["answer"]} vs {mine:.6g}')
    have = {w['id']: w for w in widget.get('wrong', [])}
    slips = slips or {}
    ok(set(have) == set(slips), f'{label} slip ids {sorted(have)} vs {sorted(slips)}')
    for sid, val in slips.items():
        if sid in have:
            t = (have[sid].get('tol') or {}).get('abs', 0)
            ok(abs(have[sid]['value'] - val) <= t + 1e-9, f'{label} slip {sid} {have[sid]["value"]} vs {val:.6g}')
            ok(abs(val - mine) > tol + t, f'{label} slip {sid} separate from key')


def fig(name, printed, mine, dp=None):
    """A printed figure: the string is in the file and equals my value at its printed precision."""
    s = str(printed)
    if dp is None:
        dp = len(s.split('.')[1]) if '.' in s else 0
    ok(s in text(name), f'{name} prints {s}')
    ok(abs(float(s) - mine) <= 0.5 * 10 ** (-dp) + 1e-12, f'{name} figure {s} vs {mine:.8g}')


def opt(screen, oid):
    return next(o for o in screen['widget']['options'] if o['id'] == oid)


def dbl(f, a, b, g, h):
    return integrate.dblquad(f, a, b, g, h, epsabs=1e-11)[0]


rng = np.random.default_rng(20261201)
M = 2_000_000

# ---------------------------------------------------------------- l13
L = load('l13-volume'); S = L['screens']; Q = L['quiz']
cells = [[float(c) for c in r] for r in S[0]['canvas']['params']['cells']]
for r, y in zip(cells, (2.5, 1.5, 0.5)):
    for c, x in zip(r, (0.5, 1.5)):
        ok(abs(c - x * y) < 1e-12, 'l13 grid cell')
key('l13 s0', S[0]['widget'], sum(map(sum, cells)), {'area': 6, 'tallest': 6 * 3.75, 'mean': 9 / 6})
ok(S[1]['widget']['answer'] == ['r2c1', 'r2c2'] and sum(cells[1]) == 3, 'l13 s1 slab')
ok([sum(r) for r in cells] == [5, 3, 1], 'l13 rows 5 3 1')
key('l13 s4', S[4]['widget'], integrate.quad(lambda y: 2 * y, 0, 3)[0],
    {'dropped-y': 2 * 3, 'x-limits': integrate.quad(lambda y: 2 * y, 0, 2)[0], 'no-half': 2 * 9})
ok(abs(dbl(lambda y, x: x * y, 0, 2, 0, 3) - 9) < 1e-9, 'l13 Fubini 9 both orders')
key('l13 s6', S[6]['widget'], dbl(lambda x, y: x * exp(y), 0, log(4), 0, 2), {'added': 2 + 3, 'no-lower': 2 * 4})
v = dbl(lambda x, y: x + y, 0, 3, 0, 2)
ok(abs(v - 15) < 1e-9 and opt(S[7], 'right')['text'] == '$15$', 'l13 s7 15')
ok(abs(integrate.quad(lambda y: 2 + y, 0, 3)[0] - 10.5) < 1e-9, 'l13 s7 dropped 10.5')
ok(abs(dbl(lambda x, y: x + y, 0, 3, 0, 3) - 27) < 1e-9, 'l13 s7 y-limits 27')
ok(abs(dbl(lambda x, y: x * y * y, 0, 2, 0, 3) - 12) < 1e-9, 'l13 s8 mismatch 12')
ok(abs(dbl(lambda y, x: x * y * y, 0, 2, 0, 3) - 18) < 1e-9 and 2 + 9 == 11, 'l13 s8 18 and 11')
key('l13 s10', S[10]['widget'], 9 / 6, {'no-density': 9, 'added': 1 + 1.5})
x = rng.uniform(0, 2, M); y = rng.uniform(0, 3, M)
ok(abs((x * y).mean() - 1.5) < 0.005, 'l13 MC E[XY] = 1.5')
key('l13 q0', Q[0]['widget'], dbl(lambda x, y: x + y, 0, 1, 0, 2),
    {'dropped': integrate.quad(lambda y: 2 + y, 0, 1)[0], 'stopped': 2})
ok(6 * (27 - 1) / 3 == 52 and 6 * 26 == 156 and 6 * 27 / 3 == 54, 'l13 q1 52x, 156x, 54x')
ok(abs(dbl(lambda x, y: x * math.sin(y), 0, pi, 0, 1) - 1) < 1e-9, 'l13 q2 1')
ok(abs(0.5 * (math.cos(pi) - math.cos(0)) + 1) < 1e-12 and 0.5 + 2 == 2.5 and 1 * 2 == 2, 'l13 q2 slips')

# ---------------------------------------------------------------- l14
L = load('l14-other-regions'); S = L['screens']; Q = L['quiz']
ok(S[0]['widget']['points'][0]['target']['x'] == 0.5, 'l14 s0 longest strip at 0.5')
ok(abs(0.5 / 0.05 - round(0.5 / 0.05)) < 1e-9 and abs(0.8 / 0.05 - 16) < 1e-9, 'l14 snap 0.05 reaches 0.5 and 0.8')
ok(abs(0.36 / 0.04 - 9) < 1e-9, 'l14 s5 snap 0.04 starts on 0.36')
R = lambda f: dbl(f, 0, 1, lambda x: x * x, lambda x: x)
key('l14 s3', S[3]['widget'], R(lambda y, x: 1),
    {'line-only': 0.5, 'parabola-only': 1 / 3, 'const': 1, 'reversed': -1 / 6})
key('l14 s4', S[4]['widget'], R(lambda y, x: x), {'const': 0.5, 'area': 1 / 6})
ok(abs(R(lambda y, x: x) / R(lambda y, x: 1) - 0.5) < 1e-9, 'l14 average x is 1/2')
ok(abs(dbl(lambda x, y: 1, 0, 1, lambda y: y, lambda y: sqrt(y)) - 1 / 6) < 1e-9, 'l14 s5 other order 1/6')
ok(abs(dbl(lambda x, y: 1, 0, 1, lambda y: y, lambda y: 1) - 0.5) < 1e-9, 'l14 s5 to-edge 1/2')
ok(abs(R(lambda y, x: x * y) - 1 / 24) < 1e-10 and abs(0.25 / (1 / 24) - 6) < 1e-9, 'l14 s6 1/24, square six times')
key('l14 s9', S[9]['widget'], 1 - 0.75 ** 2, {'gap': 0.25, 'strip': 0.5, 'complement': 0.75 ** 2})
a = rng.random(M); b = rng.random(M)
ok(abs((np.abs(a - b) <= 0.25).mean() - 0.4375) < 0.002, 'l14 MC band 0.4375')
ok(abs((b < a * a).mean() - 1 / 3) < 0.002, 'l14 MC P(Y < X^2) = 1/3')
key('l14 q0', Q[0]['widget'], dbl(lambda y, x: 1, 0, 1, lambda x: x ** 3, lambda x: x), {'line': 0.5, 'const': 1})
ok(abs(integrate.quad(lambda y: 1 - sqrt(y), 0, 1)[0] - 1 / 3) < 1e-9, 'l14 q1 check 1/3')
key('l14 q2', Q[2]['widget'], R(lambda y, x: y), {'const': 0.5, 'area': 1 / 6})

# ---------------------------------------------------------------- l15
L = load('l15-polar'); S = L['screens']; Q = L['quiz']
dth = math.radians(15)
cell = lambda r: 0.5 * ((r + 0.15) ** 2 - (r - 0.15) ** 2) * dth
key('l15 s0', S[0]['widget'], cell(2) / cell(0.5), {'same': 1, 'square': 16})
fig('l15-polar', '0.0393', cell(0.5)); fig('l15-polar', '0.1571', cell(2))
c = S[0]['canvas']['controls'][0]
ok(c['min'] == 0.5 and c['max'] == 2 and (2 - 0.5) / c['step'] == 6, 'l15 slider reaches 0.5 and 2')
bump = lambda Rr: 2 * pi * integrate.quad(lambda r: exp(-r * r) * r, 0, Rr)[0]
key('l15 s3', S[3]['widget'], bump(1), {'no-half': 2 * bump(1), 'sign': -bump(1), 'no-theta': bump(1) / (2 * pi)})
ok(abs(2 * pi * integrate.quad(lambda r: r ** 3, 0, 1)[0] - pi / 2) < 1e-9, 'l15 s4 pi/2')
ok(abs(2 * pi * integrate.quad(lambda r: r ** 2, 0, 1)[0] - 2 * pi / 3) < 1e-9, 'l15 s4 no-r 2pi/3')
ok(abs(0.875 / 0.375 - 7 / 3) < 1e-12, 'l15 s4 far cell over twice the near')
key('l15 s5', S[5]['widget'], 3 * pi / 4, {'no-r': pi / 2, 'full': 3 * pi, 'quarter-disc': pi})
key('l15 s8', S[8]['widget'], exp(-2.25),
    {'inside': 1 - exp(-2.25), 'not-squared': exp(-1.5), 'no-half': 2 * exp(-2.25)})
g = rng.normal(0, sqrt(0.5), (M, 3))
r2 = (g[:, :2] ** 2).sum(1)
ok(abs((r2 > 2.25).mean() - exp(-2.25)) < 0.001, 'l15 MC two-desk breach 0.1054')
key('l15 q0', Q[0]['widget'], 4.5 * pi / 3, {'no-r': 3 * pi / 3, 'disc': 9 * pi})
key('l15 q1', Q[1]['widget'], 2 * pi * log(2), {'no-r': 2 * pi * 0.5, 'no-theta': log(2)})
key('l15 q3', Q[3]['widget'], 1 / 3, {'no-r': 0.5, 'full-angle': 0})

# ---------------------------------------------------------------- l16
L = load('l16-bell-curve-area'); S = L['screens']; Q = L['quiz']
half = lambda a: integrate.quad(lambda x: exp(-x * x), 0, a)[0]
key('l16 s0', S[0]['widget'], half(3), {'at-one': half(1), 'one': 1, 'whole': 2 * half(3)})
fig('l16-bell-curve-area', '0.8862', half(3)); fig('l16-bell-curve-area', '1.7725', sqrt(pi))
key('l16 s1', S[1]['widget'], 1.7725 ** 2, {'doubled': 3.545, 'root': sqrt(1.7725)})
fig('l16-bell-curve-area', '3.1329', 1.77 ** 2)
key('l16 s3', S[3]['widget'], pi, {'two-pi': 2 * pi, 'unit-disc': pi * (1 - exp(-1)), 'zero': 0})
sq = (2 * half(1)) ** 2
fig('l16-bell-curve-area', '1.9859', pi * (1 - exp(-1))); fig('l16-bell-curve-area', '2.2310', sq)
fig('l16-bell-curve-area', '2.7164', pi * (1 - exp(-2)))
for Rr in (0.5, 1, 2, 3):
    ok(pi * (1 - exp(-Rr * Rr)) <= (2 * half(Rr)) ** 2 <= pi * (1 - exp(-2 * Rr * Rr)), f'l16 squeeze at R={Rr}')
key('l16 s7', S[7]['widget'], integrate.quad(lambda x: exp(-x * x / 2), -40, 40)[0],
    {'no-dx': sqrt(pi), 'divided': sqrt(pi) / sqrt(2), 'no-root': 2 * pi})
ok(abs(integrate.quad(lambda x: exp(-x * x / 8), -80, 80)[0] - 2 * sqrt(2 * pi)) < 1e-8, 'l16 s8 sigma 2')
fig('l16-bell-curve-area', '0.1995', 1 / (2 * sqrt(2 * pi)))
f9 = integrate.quad(lambda x: exp(-(x - 50) ** 2 / 80000) / (200 * sqrt(pi)), -8000, 8000, points=[50])[0]
key('l16 s9', S[9]['widget'], f9, {'assumed': 1, 'inverted': 1 / sqrt(2)})
ok(abs(f9 - 1.41421356) < 1e-6 and round((sqrt(2) - 1) * 100) == 41, 'l16 s9 41% too high')
key('l16 q0', Q[0]['widget'], sqrt(pi) / 2, {'whole': sqrt(pi), 'half-pi': pi / 2})
key('l16 q1', Q[1]['widget'], integrate.quad(lambda x: exp(-3 * x * x), -20, 20)[0],
    {'times': sqrt(3) * sqrt(pi), 'over-three': sqrt(pi) / 3})
key('l16 q2', Q[2]['widget'], 50, {'odd': 0, 'sigma': 200})
# Pointer in the s9 explanation: the normal density is used in limits-thm, not in random-vars (finding 1).
def uses_normal(course):
    n = 0
    d = os.path.join(CDIR, course)
    for fn in os.listdir(d):
        t = open(os.path.join(d, fn), encoding='utf-8').read()
        if re.search(r'normal density|sqrt\{2\\\\pi\}|sqrt\{2 ?\\\\pi', t):
            n += 1
    return n
ok(uses_normal('limits-thm') >= 3, 'limits-thm uses the normal density')
if 'throughout the `random-vars` course' in text('l16-bell-curve-area'):
    ok(uses_normal('random-vars') > 0, 'l16 s9 pointer: random-vars uses the normal density "throughout" (finding 1)')

# ---------------------------------------------------------------- review-4, homework-4, problems-4
I = load('review-4')['items']
key('r4 i0', I[0]['widget'], dbl(lambda y, x: 2 * x + y, 1, 2, 0, 3), {'dropped': integrate.quad(lambda x: 2 * x + 4.5, 1, 2)[0]})
key('r4 i1', I[1]['widget'], (e - 1) ** 2, {'corners': e ** 2 - 1, 'one': e - 1})
ok(abs(dbl(lambda y, x: 1, 0, 2, lambda x: x * x, lambda x: 2 * x) - 4 / 3) < 1e-9
   and abs(dbl(lambda x, y: 1, 0, 4, lambda y: y / 2, lambda y: sqrt(y)) - 4 / 3) < 1e-9, 'r4 i2 both orders 4/3')
key('r4 i3', I[3]['widget'], 0.5 + 0.5 * log(2), {'half': 0.5, 'curve-only': 0.5 * log(2), 'complement': 0.5 - 0.5 * log(2)})
ok(abs((a * b <= 0.5).mean() - (0.5 + 0.5 * log(2))) < 0.002, 'r4 MC P(XY <= 0.5)')
key('r4 i4', I[4]['widget'], 16 * pi / 3, {'no-r': 2 * pi * 2, 'no-theta': 8 / 3})
key('r4 i5', I[5]['widget'], dbl(lambda y, x: x * y, 0, 2, 0, lambda x: sqrt(4 - x * x)), {'no-r': (8 / 3) * 0.5})
key('r4 i6', I[6]['widget'], sqrt(2 * pi), {'no-dx': sqrt(pi), 'no-root': 2 * pi})
key('r4 i8', I[8]['widget'], sqrt(pi) * sqrt(pi) / 2, {'ignored-4': pi, 'quarter': pi / 4})

I = load('homework-4')['items']
key('h4 i1', I[1]['widget'], dbl(lambda y, x: x * y, 0, 2, 0, lambda x: x), {'square': 4, 'no-x': integrate.quad(lambda x: x * x / 2, 0, 2)[0]})
ok(abs(integrate.quad(lambda y: y * (4 - y * y) / 2, 0, 2)[0] - 2) < 1e-9, 'h4 i1 other order')
key('h4 i2', I[2]['widget'], (e - 1) / 2, {'no-half': e - 1, 'kept': integrate.quad(lambda y: exp(y * y), 0, 1)[0]})
pay = dbl(lambda y, x: max(x - y - 5, 0), 100, 110, 100, lambda x: x)
key('h4 i3', I[3]['widget'], pay / 50, {'square': pay / 100, 'no-density': pay})
xx = rng.uniform(100, 110, M); yy = rng.uniform(100, 110, M); keep = yy <= xx
ok(abs(np.maximum(xx - yy - 5, 0)[keep].mean() - 5 / 12) < 0.004, 'h4 MC spread call 0.4167')
key('h4 i4', I[4]['widget'], 2 * pi * integrate.quad(lambda r: r ** 3 * exp(-r * r), 0, 30)[0],
    {'no-r': 2 * pi * integrate.quad(lambda r: r ** 2 * exp(-r * r), 0, 30)[0], 'no-theta': 0.5})
key('h4 i5', I[5]['widget'], 1 / integrate.quad(lambda x: exp(-(x - 1) ** 2 / 18), -200, 200)[0],
    {'variance': 1 / (9 * sqrt(2 * pi)), 'standard': 1 / sqrt(2 * pi)})
ok(abs(integrate.quad(lambda x: x * x * exp(-x * x / 2) / sqrt(2 * pi), -40, 40)[0] - 1) < 1e-9, 'h4 i6 E[X^2] = 1')
fig('homework-4', '2.2310', 1.49365 ** 2)
key('h4 i9', I[9]['widget'], 1 - (5 / 6) ** 2, {'gap': 1 / 6, 'strip': 2 / 6, 'complement': 25 / 36})
ok(abs((np.abs(a - b) <= 1 / 6).mean() - 11 / 36) < 0.002, 'h4 MC ten-second band')
ok(sum(r['points'] for r in I[7]['rubric']) == 10, 'h4 longform rubric sums to 10')

I = load('problems-4')['items']; P = I[0]['parts']
tot = dbl(lambda x, y: x * y * y, 0, 2, 0, 1)
key('p4 i0 p1', P[1]['widget'], 1 / tot, {'not-inverted': tot, 'no-third': 1 / (8 / 2), 'carried': 1 / (8 / 3)})
pr = dbl(lambda y, x: 0.75 * x * y * y, 0, 1, 0, lambda x: 2 * x)
key('p4 i0 p3', P[3]['widget'], pr, {'rect-limits': 1, 'cube-two': 0.5 / 5, 'complement': 1 - pr, 'carried': (32 / 9) / 5})
P = I[1]['parts']
inner = integrate.quad(lambda r: 9 * r - r ** 3, 0, 3)[0]
key('p4 i1 p2', P[2]['widget'], inner, {'no-r': integrate.quad(lambda r: 9 - r * r, 0, 3)[0], 'r-not-squared': integrate.quad(lambda r: 9 * r - r * r, 0, 3)[0]})
key('p4 i1 p3', P[3]['widget'], inner * pi / 2, {'full-turn': inner * 2 * pi, 'no-theta': inner, 'carried': 18 * pi / 2})
a2 = 9 - 9 / sqrt(2)
ok(abs(integrate.quad(lambda r: 9 * r - r ** 3, 0, sqrt(a2))[0] - inner / 2) < 1e-9, 'p4 i1 half the water at a')
key('p4 i1 p4', P[4]['widget'], sqrt(a2), {'half-radius': 1.5, 'no-root': a2, 'half-area': 3 / sqrt(2)})
P = I[2]['parts']
one = integrate.quad(lambda x: exp(-x * x / 32), -400, 400)[0]
key('p4 i2 p0', P[0]['widget'], one, {'no-scale': sqrt(pi), 'inverted': sqrt(pi) / (4 * sqrt(2)), 'sigma-root32': sqrt(32) * sqrt(2 * pi)})
ok(abs(one * one - 32 * pi) < 1e-7, 'p4 i2 p1 32 pi')
within = 1 - exp(-36 / 32)
key('p4 i2 p3', P[3]['widget'], within, {'r-not-squared': 1 - exp(-6 / 32), 'no-2pi': 16 * within / (32 * pi), 'outside': 1 - within})
d = rng.normal(0, 4, (M, 2))
ok(abs(((d ** 2).sum(1) <= 36).mean() - within) < 0.002, 'p4 MC drone within 6 m')
key('p4 i2 p4', P[4]['widget'], sqrt(32 * log(10)), {'no-root': 32 * log(10), 'tail-swap': sqrt(-32 * log(0.9)), 'log10': sqrt(32)})

# ---------------------------------------------------------------- l17
L = load('l17-stretching-the-grid'); S = L['screens']; Q = L['quiz']
def shoelace(p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / 2
T = lambda u, v: ((u + v) / 2, (u - v) / 2)
img = [T(-0.5, 0.25), T(0, 0.25), T(0, 0.75), T(-0.5, 0.75)]
key('l17 s0', S[0]['widget'], shoelace(img) / 0.25, {'same': 1, 'double': 2, 'side': math.hypot(0.25, 0.25) / 0.5, 'quarter': 0.25})
fig('l17-stretching-the-grid', '0.354', math.hypot(0.25, 0.25))
pieces = [float(p['label']) for p in S[1]['canvas']['state']['polygons'] if p['id'] != 'para']
para = next(p for p in S[1]['canvas']['state']['polygons'] if p['id'] == 'para')['points']
for p in S[1]['canvas']['state']['polygons']:
    if p['id'] != 'para':
        ok(abs(shoelace(p['points']) - float(p['label'])) < 1e-12, f'l17 s1 piece {p["id"]} area')
key('l17 s1', S[1]['widget'], shoelace(para), {'pieces': sum(pieces), 'box': 12, 'ad': 6})
ok(shoelace(para) + sum(pieces) == 12, 'l17 s1 parallelogram plus six pieces fill the box, 12')
# The first hint says "The box and the six pieces fill 12 square units together" (finding 2).
ok('The box and the six pieces fill 12' not in text('l17-stretching-the-grid'), 'l17 s1 hint: box and pieces are 12 + 7, not 12 (finding 2)')
J = 0.5 * -0.5 - 0.5 * 0.5
key('l17 s2', S[2]['widget'], J, {'plus': 0.5 * -0.5 + 0.5 * 0.5, 'abs': abs(J)})
base = dbl(lambda u, v: u * u, -1, 1, -1, 1)
key('l17 s3', S[3]['widget'], base / 2, {'nohalf': base, 'inverse': 2 * base, 'nodv': integrate.quad(lambda u: u * u, -1, 1)[0] / 2})
dia = lambda f: dbl(f, -1, 1, lambda x: -(1 - abs(x)), lambda x: 1 - abs(x))
ok(abs(dia(lambda y, x: x * x) - 1 / 3) < 1e-9 and abs(dia(lambda y, x: (x + y) ** 2) - 2 / 3) < 1e-9, 'l17 s3 direct 1/3 and 2/3')
key('l17 s5', S[5]['widget'], 6 * pi, {'pi': pi, 'sum': 5 * pi, 'nopi': 6})
key('l17 s6', S[6]['widget'], dbl(lambda u, v: 2 * abs(u), -1, 1, -1, 1), {'image': 2, 'signed': 0})
ok(abs(1 * -1 - 1 * 1) == 2, 'l17 s7 reverse factor 2')
ok(3 * 1 - 0 * 2 == 3, 'l17 s8 J = 3')
key('l17 s10', S[10]['widget'], 1 / (2 * pi), {'nojac': 1 / pi, 'inverse': 2 / pi})
uu = g[:, 0] + g[:, 1]; vv = g[:, 0] - g[:, 1]
ok(abs(np.corrcoef(uu, vv)[0, 1]) < 0.004 and abs(uu.var() - 1) < 0.01 and abs(vv.var() - 1) < 0.01, 'l17 MC U, V unit variance, uncorrelated')
ok(abs(((uu > 1) & (vv > 1)).mean() - (uu > 1).mean() * (vv > 1).mean()) < 0.001, 'l17 MC U, V joint tail factors')
key('l17 q0', Q[0]['widget'], abs(2 * 3 - 1 * 1), {'sum': 7, 'prod': 6})
key('l17 q2', Q[2]['widget'], 2 * pi, {'pi': pi, 'sum': 4.5 * pi})
key('l17 q3', Q[3]['widget'], 0.5, {'two': 2, 'one': 1})

# ---------------------------------------------------------------- l18
L = load('l18-three-inputs'); S = L['screens']; Q = L['quiz']
key('l18 s0', S[0]['widget'], 1 - sqrt(0.04), {'flip': 0.2, 'half': 0.5})
ok(abs(0.5 * 0.8 ** 2 - 0.32) < 1e-12 and 0.5 * 0.25 == 0.125, 'l18 s0 areas 0.32 and 0.125')
key('l18 s1', S[1]['widget'], integrate.quad(lambda z: 0.5 * (1 - z) ** 2, 0, 1)[0], {'top': 0.5, 'nohalf': 1 / 3, 'trap': 0.25})
key('l18 s2', S[2]['widget'], 0.5 * 2 * 4.5, {'vol': 6, 'z3': 0.5 * 2 * 3, 'x1': 1 * 2 * 4.5})
def mc_volume(n, seed):
    r = random.Random(seed); c = 0
    for _ in range(n):
        x = r.random(); y = r.random(); z = r.random()
        if x + y + z <= 1:
            c += 1
    return c / n
W = S[4]['widget']
for t in W['tests']:
    m_ = re.match(r'mc_volume\((\d+), (\d+)\)', t['call'])
    got = mc_volume(int(m_.group(1)), int(m_.group(2)))
    tol = (t.get('tol') or {}).get('abs', 1e-9)
    ok(abs(got - float(t['expect'])) <= tol, f'l18 s4 test {t["call"]} expects {t["expect"]}, got {got}')
se = sqrt((1 / 6) * (5 / 6) / 200000)
ok(round(se, 4) == 0.0008 and round(0.003 / se, 1) == 3.6, 'l18 s4 standard error 0.0008, 3.6 se')
key('l18 s5', S[5]['widget'], 4.5 * 2 * pi * 0.5, {'nor': 4.5 * 2 * pi * 1, 'volume': 3 * pi, 'notheta': 4.5 * 0.5})
key('l18 s6', S[6]['widget'], 4 * pi / 3, {'nosin': (1 / 3) * pi * 2 * pi, 'norho': 1 * 2 * 2 * pi, 'bare': 1 * pi * 2 * pi})
ok(abs(integrate.quad(lambda x: (1 - x) ** 2, 0, 1)[0] - 1 / 3) < 1e-12, 'l18 s7 wedge 1/3')
fig('l18-three-inputs', '5.5683', pi ** 1.5)
ok(abs(integrate.quad(lambda r: r * r * exp(-r * r), 0, 40)[0] - sqrt(pi) / 4) < 1e-10, 'l18 s9 radial integral')
PR = lambda a_: special.erf(a_) - 2 * a_ / sqrt(pi) * exp(-a_ * a_)
ok(abs(PR(1.5) - 4 / sqrt(pi) * integrate.quad(lambda r: r * r * exp(-r * r), 0, 1.5)[0]) < 1e-10, 'l18 s11 closed form')
key('l18 s11', S[11]['widget'], 1 - PR(1.5), {'two': exp(-2.25), 'inside': PR(1.5)})
fig('l18-three-inputs', '0.9661', special.erf(1.5)); fig('l18-three-inputs', '1.6926', 3 / sqrt(pi))
fig('l18-three-inputs', '0.1784', 3 / sqrt(pi) * exp(-2.25))
r3 = (g ** 2).sum(1)
ok(abs((r3 > 2.25).mean() - (1 - PR(1.5))) < 0.001, 'l18 MC three-desk breach 0.2123')
ok((r3 >= r2).all() and (r3 > 2.25).mean() > (r2 > 2.25).mean(), 'l18 s10 three desks breach more often')
ok(2.0 < (1 - PR(1.5)) / exp(-2.25) < 2.05, 'l18 just over double')
u3 = rng.random((M, 3))
ok(abs((u3.sum(1) <= 1).mean() - 1 / 6) < 0.001, 'l18 MC corner 1/6')
key('l18 q0', Q[0]['widget'], 2 * 0.5 * 9, {'nosq': 2 * 0.5 * 4.5, 'vol': 6})
key('l18 q1', Q[1]['widget'], integrate.quad(lambda x: min(x, 1 - x), 0, 1, points=[0.5])[0], {'half': 0.5, 'eighth': 0.125})
key('l18 q2', Q[2]['widget'], 32 * pi / 3, {'unit': 4 * pi / 3, 'r2': (4 / 3) * 2 * 2 * pi})
key('l18 q3', Q[3]['widget'], 1 / 6, {'half': 0.5, 'third': 1 / 3})

# ---------------------------------------------------------------- l19
L = load('l19-many-constraints'); S = L['screens']; Q = L['quiz']
def lag(grad_rows, rhs):
    """min x.x on A x = b: x = A^T (A A^T)^-1 b; multipliers for grad f = sum lam_k grad g_k."""
    A = np.array(grad_rows, float); b_ = np.array(rhs, float)
    lam = 2 * np.linalg.solve(A @ A.T, b_)
    xopt = A.T @ lam / 2
    return xopt, lam, float(xopt @ xopt)
x1, lam1, f1 = lag([[1, 2, 3]], [14])
key('l19 s0', S[0]['widget'], f1, {'dist': sqrt(14), 'start': 9 + 0 + (11 / 3) ** 2})
ok(np.allclose(x1, [1, 2, 3]), 'l19 s0 point (1, 2, 3)')
key('l19 s1', S[1]['widget'], lam1[0], {'f': 14, 'seven': 7})
x2, lam2, f2 = lag([[1, 1, 1], [1, 2, 3]], [3, 4])
key('l19 s2', S[2]['widget'], f2, {'g-only': lag([[1, 1, 1]], [3])[2], 'h-only': lag([[1, 2, 3]], [4])[2]})
ok(np.allclose(x2, [2, 1, 0]) and np.allclose(lam2, [6, -2]), 'l19 s2 point and multipliers')
sig = np.array([0.2, 0.3, 0.4]); m = np.array([0.05, 0.08, 0.11]); iv = 1 / sig ** 2
w0 = iv / iv.sum()
rows = S[4]['widget']['rows']
for i in range(3):
    ok(abs(rows[i][3]['answer'] - w0[i]) <= 0.0005, f'l19 s4 weight {i}')
ok(abs(rows[3][3]['answer'] - 1 / iv.sum()) <= 0.0002, 'l19 s4 variance')
fig('l19-many-constraints', '42.36', iv.sum()); fig('l19-many-constraints', '0.02361', 1 / iv.sum())
fig('l19-many-constraints', '15.36', 100 * sqrt(1 / iv.sum()))
rows = S[5]['widget']['rows']
for i in range(3):
    ok(abs(rows[i][1]['answer'] - 2 * sig[i] ** 2) < 1e-9 and abs(rows[i][2]['answer'] + m[i]) < 1e-9, f'l19 s5 row {i}')
def frontier(target):
    K = np.zeros((5, 5)); K[:3, :3] = np.diag(2 * sig ** 2); K[:3, 3] = -1; K[:3, 4] = -m; K[3, :3] = 1; K[4, :3] = m
    sol = np.linalg.solve(K, [0, 0, 0, 1, target])
    return sol[:3], sol[3], sol[4], float((sig ** 2 * sol[:3] ** 2).sum())
w8, lam8, mu8, v8 = frontier(0.08)
key('l19 s6', S[6]['widget'], w8[1], {'budget': w0[1], 'w1': w8[0], 'third': 1 / 3})
ok(np.allclose(w8, [9 / 28, 10 / 28, 9 / 28]) and abs(v8 - 9 / 280) < 1e-12, 'l19 s6 weights and variance')
fig('l19-many-constraints', '-0.03857', lam8); fig('l19-many-constraints', '1.2857', mu8)
fig('l19-many-constraints', '17.93', 100 * sqrt(v8)); fig('l19-many-constraints', '0.03214', v8)
fig('l19-many-constraints', '21.18', (1 / (2 * sig ** 2)).sum()); fig('l19-many-constraints', '1.413', (m / (2 * sig ** 2)).sum())
fig('l19-many-constraints', '0.1046', (m * m / (2 * sig ** 2)).sum())
key('l19 s7', S[7]['widget'], float(w0 @ m), {'target': 0.08})
ok(abs(m.mean() - 0.08) < 1e-12, 'l19 s7 plain average is also 8%')
key('l19 s8', S[8]['widget'], 4 + 2, {'four': 4, 'five': 5})
rise = frontier(0.082)[3] - v8
key('l19 s10', S[10]['widget'], mu8 * 0.002, {'pct': mu8 * 0.2, 'mu': mu8})
ok(abs(rise - 0.00277) < 5e-6 and abs(rise - S[10]['widget']['answer']) <= 0.0003, 'l19 s10 exact rise 0.00277, inside the tolerance')
h = 1e-6
ok(abs((frontier(0.08 + h)[3] - frontier(0.08 - h)[3]) / (2 * h) - mu8) < 1e-6, 'l19 mu is d variance / d target')
for t, vol in ((0.06, '16.06'), (0.07, '15.53'), (0.08, '17.93'), (0.09, '22.33')):
    fig('l19-many-constraints', vol, 100 * sqrt(frontier(t)[3]))
ok(abs(float(w0 @ m) - 0.0667) < 5e-5, 'l19 frontier lowest point at 6.67%')
key('l19 q0', Q[0]['widget'], lag([[1, 1, 1]], [6])[2], {'six': 6, 'four': lag([[1, 1, 1]], [6])[1][0]})
key('l19 q1', Q[1]['widget'], 7, {'five': 5, 'six': 6})
key('l19 q2', Q[2]['widget'], 100 / 150, {'half': 10 / 20, 'third': 1 / 3})
key('l19 q3', Q[3]['widget'], 4 * 0.3, {'lam': 4, 'new': 6.3 ** 2 / 3})
ok(abs(6.3 ** 2 / 3 - 12 - 1.23) < 0.005, 'l19 q3 exact rise 1.23')

# ---------------------------------------------------------------- l20
L = load('l20-edges-count'); S = L['screens']; Q = L['quiz']
f = lambda x, y: x * x + y * y - 2 * x
th = np.linspace(0, 2 * pi, 200001)
edge = f(2 * np.cos(th), 2 * np.sin(th))
ok(S[0]['widget']['answer'] == ['B'] and abs(edge.max() - 8) < 1e-8 and abs(edge.min()) < 1e-8, 'l20 edge max 8 min 0')
fig('l20-edges-count', '6.83', f(-sqrt(2), sqrt(2)))
key('l20 s1', S[1]['widget'], f(1, 0), {'zero': f(0, 0), 'two': 2, 'one': 1})
key('l20 s2', S[2]['widget'], 8, {'top': f(0, 2), 'min': 0, 'inner': -1})
f4 = lambda x, y: x * x + y * y - 2 * x - 2 * y
pts = [(1, 1), (1, 0), (0, 1), (1.5, 1.5), (0, 0), (3, 0), (0, 3)]
for r, p in zip(S[4]['widget']['rows'], pts):
    ok(abs(r[2]['answer'] - f4(*p)) < 1e-12, f'l20 s4 f{p}')
gx, gy = np.meshgrid(np.linspace(0, 3, 601), np.linspace(0, 3, 601)); msk = gx + gy <= 3 + 1e-12
ok(abs(f4(gx, gy)[msk].max() - 3) < 1e-9 and abs(f4(gx, gy)[msk].min() + 2) < 1e-9, 'l20 s4 extremes on the triangle')
Sc = lambda a_, b_: 2 * a_ + b_ - (a_ * a_ + b_ * b_ + a_ * b_)
gx, gy = np.meshgrid(np.linspace(0, 0.6, 601), np.linspace(0, 0.6, 601))
key('l20 s5', S[5]['widget'], Sc(gx, gy).max(), {'peak': Sc(1, 0), 'corner': Sc(0.6, 0), 'far': Sc(0.6, 0.6)})
ok(abs(Sc(0, 0.5) - 0.25) < 1e-12 and abs(Sc(0, 0.6) - 0.24) < 1e-12, 'l20 s5 edge and corner values')
f6 = lambda x, y: (x - 1) ** 2 + (y - 1) ** 2
ok([f6(1, 0), f6(0, 1), f6(3, 1), f6(1, 3)] == [1, 1, 4, 4] and [f6(0, 0), f6(3, 0), f6(0, 3), f6(3, 3)] == [2, 5, 5, 8], 'l20 s6 candidates')
w10, _, _, v10 = frontier(0.10)
ok(np.allclose(w10, [-1 / 12, 0.5, 7 / 12]), 'l20 s10 free optimum')
fig('l20-edges-count', '27.79', 100 * sqrt(v10))
wl = np.array([0, 1 / 3, 2 / 3]); vl = float((sig ** 2 * wl ** 2).sum())
ok(abs(wl @ m - 0.10) < 1e-12, 'l20 s10 long-only earns 10%')
# long-only feasible set is the segment w = (t, 1/3 - 2t, 2/3 + t), 0 <= t <= 1/6; variance is smallest at t = 0
ts = np.linspace(0, 1 / 6, 1001)
vs = [(sig ** 2 * np.array([t, 1 / 3 - 2 * t, 2 / 3 + t]) ** 2).sum() for t in ts]
ok(int(np.argmin(vs)) == 0, 'l20 s10 best long-only point at w1 = 0')
key('l20 s10', S[10]['widget'], 100 * sqrt(vl), {'free': 100 * sqrt(v10), 'half': 100 * sqrt(0.09 * 0.25 + 0.16 * 0.25), 'decimal': sqrt(vl)})
ok(abs(100 * (sqrt(vl) - sqrt(v10)) - 0.69) < 0.005 and abs(0.5 * 0.08 + 0.5 * 0.11 - 0.095) < 1e-12, 'l20 s10 cost 0.69 points; 9.5%')
key('l20 q0', Q[0]['widget'], (sqrt(2) * (np.cos(th) + np.sin(th))).max(), {'sqrt': sqrt(2), 'zero': 0})
key('l20 q1', Q[1]['widget'], 2, {'zero': 0, 'eight': 8})
key('l20 q2', Q[2]['widget'], 4, {'zero': 0, 'two': 2})
# Hypothesis behind "free optimum outside the limits, so the best point is on the boundary" (finding 5):
# a two-peaked function whose global peak is outside [0, 1] has its best allowed point strictly inside.
tp = lambda x: np.exp(-40 * (x - 0.5) ** 2) + 2 * np.exp(-40 * (x - 3) ** 2)
xs = np.linspace(0, 1, 100001)
ok(0.4 < xs[np.argmax(tp(xs))] < 0.6 and tp(3.0) > tp(xs).max(), 'counterexample: free peak outside, best allowed point inside')

# ---------------------------------------------------------------- review-5, homework-5, problems-5
I = load('review-5')['items']
key('r5 i0', I[0]['widget'], abs(1 * -1 - 2 * 3), {'plus': 1 * -1 + 2 * 3, 'signed': -7})
key('r5 i1', I[1]['widget'], integrate.tplquad(lambda z, y, x: x + y + z, 0, 1, 0, 1, 0, 2)[0], {'vol': 2, 'prod': 0.5 * 0.5 * 2})
key('r5 i2', I[2]['widget'], 1 / 150, {'single': 0.01})
ok(abs((0.01 + 0.04 + 0.04) / 9 - 0.01) < 1e-12 and round(100 * sqrt(1 / 150), 2) == 8.16, 'r5 i2 equal weights 0.01; 8.16%')
key('r5 i3', I[3]['widget'], (2 * np.cos(th) * np.sin(th)).max(), {'zero': 0, 'two': 2})
key('r5 i4', I[4]['widget'], dia(lambda y, x: (x + y) ** 2 * (x - y) ** 2), {'nohalf': 4 / 9, 'inverse': 8 / 9})
key('r5 i5', I[5]['widget'], 4 * pi * 0.25, {'vol': 4 * pi / 3, 'norho': 0.5 * 2 * 2 * pi})
x6, lam6, f6v = lag([[1, 1, 0], [0, 1, 1]], [3, 3])
key('r5 i6', I[6]['widget'], f6v, {'one': lag([[1, 1, 0]], [3])[2], 'eighteen': 18})
ok(np.allclose(x6, [1, 2, 1]) and np.allclose(lam6, [2, 2]), 'r5 i6 point and multipliers')
resc = np.array([0, 0.5, 7 / 12]) / (0.5 + 7 / 12)
ok(abs(resc[1] - 0.462) < 5e-4 and abs(resc[2] - 0.538) < 5e-4 and round(100 * float(resc @ m), 1) == 9.6, 'r5 i7 rescaled earns 9.6%')

I = load('homework-5')['items']
key('h5 i0', I[0]['widget'], dbl(lambda u, v: 3 * (u + v) * 3, 0, 1, 0, 1), {'noJ': dbl(lambda u, v: 3 * (u + v), 0, 1, 0, 1)})
ok(shoelace([(0, 0), (2, 1), (3, 3), (1, 2)]) == 3, 'h5 i0 area 3')
ar = dbl(lambda v, u: 1 / (2 * v), 1, 4, 1, 2)
key('h5 i1', I[1]['widget'], ar, {'inverse': dbl(lambda v, u: 2 * v, 1, 4, 1, 2), 'nojac': 3, 'nohalf': 2 * ar})
px = rng.uniform(0.5, 2.1, M); py = rng.uniform(0.9, 3.0, M)
inR = (px * py >= 1) & (px * py <= 4) & (py >= px) & (py <= 2 * px)
ok(abs(inR.mean() * 1.6 * 2.1 - ar) < 0.006, 'h5 MC area of R')
vol = 2 * pi * integrate.quad(lambda r: (4 - r * r) * r, 0, 2)[0]
key('h5 i2', I[2]['widget'], vol, {'nor': 2 * pi * integrate.quad(lambda r: 4 - r * r, 0, 2)[0], 'cyl': 16 * pi})
key('h5 i3', I[3]['widget'], 4 * pi / 5, {'vol': 4 * pi / 3, 'nosin': 0.2 * pi * 2 * pi})
key('h5 i4', I[4]['widget'], 4 * 2 * 4 / 3, {'sym': 8, 'lam': 2 * 4 / 3})
gz = np.linspace(0.01, 3.99, 400); gy_ = np.linspace(0.01, 5.99, 600)
ZZ, YY = np.meshgrid(gz, gy_); XX = 12 - 2 * YY - 3 * ZZ
ok(abs(np.where(XX > 0, XX * YY * ZZ, 0).max() - 32 / 3) < 0.01, 'h5 i4 grid maximum 32/3')
x5, lam5, f5 = lag([[1, 0, 1], [0, 1, 1]], [4, 5])
key('h5 i5', I[5]['widget'], f5, {'first': lag([[1, 0, 1]], [4])[2], 'second': lag([[0, 1, 1]], [5])[2]})
ok(np.allclose(x5, [1, 2, 3]) and np.allclose(lam5, [2, 4]), 'h5 i5 point and multipliers')
ft = lambda x, y: 6 * x + 6 * y - x * x - y * y - x * y
gx, gy = np.meshgrid(np.linspace(0, 3, 601), np.linspace(0, 3, 601)); msk = gx + gy <= 3 + 1e-12
key('h5 i6', I[6]['widget'], ft(gx, gy)[msk].max(), {'outside': ft(2, 2), 'corner': ft(3, 0)})
ok(abs(ft(gx, gy)[msk].min()) < 1e-12, 'h5 i6 minimum 0')
w9, lam9, mu9, v9 = frontier(0.09)
ok(np.allclose(w9, [5 / 42, 3 / 7, 19 / 42]) and abs(lam9 + 13 / 126) < 1e-12 and abs(mu9 - 142 / 63) < 1e-12 and abs(v9 - 157 / 3150) < 1e-12, 'h5 i8 (b)')
fig('homework-5', '22.33', 100 * sqrt(v9)); fig('homework-5', '0.04984', v9); fig('homework-5', '2.2540', mu9); fig('homework-5', '-0.1032', lam9)
wc = np.array([7 / 60, 13 / 30, 0.45]); vc = float((sig ** 2 * wc ** 2).sum())
ok(abs(wc.sum() - 1) < 1e-12 and abs(wc @ m - 0.09) < 1e-12 and wc.max() <= 0.45 + 1e-12, 'h5 i8 (d) capped weights feasible')
ok(round(vc - v9, 6) == 0.000003 and round(vc, 5) == 0.04984, 'h5 i8 (d) variance up by 0.000003')
# capped feasible set: w = (t - 1/3, 4/3 - 2t, t) with every weight <= 0.45, so 53/120 <= t <= 0.45
ts = np.linspace(53 / 120, 0.45, 1001)
vs = [(sig ** 2 * np.array([t - 1 / 3, 4 / 3 - 2 * t, t]) ** 2).sum() for t in ts]
ok(int(np.argmin(vs)) == len(ts) - 1, 'h5 i8 (d) best capped point at w3 = 0.45')
ok(sum(r['points'] for r in I[8]['rubric']) == 10, 'h5 longform rubric sums to 10')

I = load('problems-5')['items']; P = I[0]['parts']
G = lambda x, y, z: 3 * x + 2 * y + z - (x * x + y * y + z * z)
key('p5 i0 p0', P[0]['widget'], 4 / 3, {'no-two': 5 / 3, 'no-budget': 2})
key('p5 i0 p1', P[1]['widget'], (1 - 4 / 3) / 2, {'sign': 1 / 6, 'carried': 1 - 5 / 3, 'carried-budget': (1 - 2) / 2})
key('p5 i0 p3', P[3]['widget'], 0.75, {'clipped': 5 / 6, 'rescaled': (5 / 6) / (7 / 6), 'equal': 0.5})
gx, gy = np.meshgrid(np.linspace(0, 1, 1001), np.linspace(0, 1, 1001)); msk = gx + gy <= 1 + 1e-12
Gv = np.where(msk, G(gx, gy, 1 - gx - gy), -9)
key('p5 i0 p4', P[4]['widget'], Gv.max(), {'infeasible': G(5 / 6, 1 / 3, -1 / 6), 'clipped': G(5 / 6, 1 / 3, 0), 'corner': G(1, 0, 0)})
ok(abs(G(0, 0.75, 0.25) - 1.125) < 1e-12 and G(0, 1, 0) == 1 and G(0, 0, 1) == 0, 'p5 i0 other edges and corners')
P = I[1]['parts']
key('p5 i1 p0', P[0]['widget'], 2, {'inverse': 0.5, 'sum': 3})
roof = lambda y, x: 2 - (x * x + 4 * y * y) / 2
tent = dbl(roof, -2, 2, lambda x: -sqrt(max(4 - x * x, 0)) / 2, lambda x: sqrt(max(4 - x * x, 0)) / 2)
zmom = dbl(lambda y, x: roof(y, x) ** 2 / 2, -2, 2, lambda x: -sqrt(max(4 - x * x, 0)) / 2, lambda x: sqrt(max(4 - x * x, 0)) / 2)
ok(abs(tent - 2 * pi) < 1e-7 and abs(zmom - 4 * pi / 3) < 1e-7, 'p5 i1 volume 2 pi and z-moment 4 pi / 3')
ok(abs(2 * pi * integrate.quad(lambda r: 4 * (1 - r * r), 0, 1)[0] - 16 * pi / 3) < 1e-9, 'p5 i1 p2 no-r 16 pi / 3')
key('p5 i1 p4', P[4]['widget'], zmom / tent, {'roof': tent / (2 * pi), 'no-half': (8 * pi / 3) / (2 * pi), 'flipped': tent / zmom})
P = I[2]['parts']
key('p5 i2 p0', P[0]['widget'], 8, {'inverse': 0.125, 'sum': 6})
tot = dbl(lambda y, x: x * y * y, 0, 4, 0, lambda x: 2 - x / 2)
key('p5 i2 p1', P[1]['widget'], tot, {'no-jacobian': tot / 8, 'square-two': tot / 2, 'inverse': tot / 64})
key('p5 i2 p2', P[2]['widget'], tot / 4, {'uv-area': tot / 0.5, 'carried': tot / 8 / 4})
ys = np.linspace(0, 2, 2000001); best = ((4 - 2 * ys) * ys ** 2).max()
key('p5 i2 p3', P[3]['widget'], best, {'corner': 0, 'mid-edge': 2})
key('p5 i2 p4', P[4]['widget'], (tot / 4) / best, {'mid-edge': (tot / 4) / 2, 'inverted': best / (tot / 4), 'total': tot / best})

print(f'{N[0]} checks, {len(FAILS)} failing')
sys.exit(1 if FAILS else 0)
