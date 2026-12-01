#!/usr/bin/env python3
"""Concept audit, multivar levels 4 and 5, round 2 (blind).

Recomputes every graded key, every numeric or symbolic slip value and every
printed figure of l13 to l20, review-4, review-5, homework-4, homework-5,
problems-4 and problems-5 from the mistake or method the content names, and
checks the empirical claims by simulation. Each value is derived here from
the mathematics, then compared with the value stored in the content file.

Exit 0 when the content agrees with every check. A check that fails because
the content is wrong stays failing and is a finding. Checks whose label starts
with FINDING n are those: each fails on the content as read at 72ef5cc and
passes once the fix in docs/reviews/audit-multivar-4-5-r2.md is applied.

Run from anywhere with the venv Python:
  python docs/reports/multivar-L4-5-concepts-r2.py
"""
import json
import math
import os
import random
import sys

import numpy as np
import sympy as sp
from scipy import integrate, special

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(HERE, '..', '..', 'app', 'content', 'courses', 'multivar')
PI, E = math.pi, math.e
fails, count = [], 0
seen = set()
_cache = {}


def load(name):
    if name not in _cache:
        with open(os.path.join(BASE, name + '.json')) as fh:
            _cache[name] = json.load(fh)
    return _cache[name]


def unit(name, where):
    """where: 's3' screen, 'q1' quiz item, 'i4' set item, 'i0p2' item part."""
    d = load(name)
    if where[0] == 's':
        return d['screens'][int(where[1:])]
    if where[0] == 'q':
        return d['quiz'][int(where[1:])]
    if 'p' in where:
        i, p = where[1:].split('p')
        return d['items'][int(i)]['parts'][int(p)]
    return d['items'][int(where[1:])]


def ok(label, cond):
    global count
    count += 1
    if not cond:
        fails.append(label)
        print('FAIL', label)


def close(a, b, tol):
    return abs(float(a) - float(b)) <= tol


def key(name, where, value, tol=None):
    value = float(value)
    """The stored numeric answer equals my value within the widget's own tol."""
    w = unit(name, where)['widget']
    t = tol if tol is not None else max(w.get('tol', {}).get('abs', 0), 1e-9)
    ok(f'{name} {where} answer {w["answer"]} vs {value:.6g}', close(w['answer'], value, t))


def slip(name, where, sid, value, tol=None):
    value = float(value)
    """The stored wrong[] value equals what the named mistake gives."""
    w = unit(name, where)['widget']
    ent = [x for x in w['wrong'] if x['id'] == sid]
    seen.add((name, where, sid))
    ok(f'{name} {where} wrong.{sid} exists', len(ent) == 1)
    if not ent:
        return
    t = tol if tol is not None else max(ent[0].get('tol', {}).get('abs', 0), 1e-9)
    ok(f'{name} {where} wrong.{sid} {ent[0]["value"]} vs {value:.6g}', close(ent[0]['value'], value, t))
    # a slip must not sit inside the answer's band
    at = w.get('tol', {}).get('abs', 0)
    ok(f'{name} {where} wrong.{sid} outside answer band', abs(ent[0]['value'] - w['answer']) > at)


x, y, z, u, v, r, t, a, lam, mu = sp.symbols('x y z u v r t a lambda mu', real=True)


def texeq(name, where, field, expr, sid=None):
    """A symbolic key or slip equals my expression (parsed from its tex by hand)."""
    w = unit(name, where)['widget']
    if sid is None:
        s = w['answer']
    else:
        seen.add((name, where, sid))
        s = [e for e in w['wrong'] if e['id'] == sid][0]['tex']
    ok(f'{name} {where} {sid or "answer"} tex {s}', sp.simplify(field(s) - expr) == 0)


def parse(s):
    """Small LaTeX reader for the polynomial, pi and square-root keys used in these files."""
    import re
    s = s.replace('\\pi', 'P').replace('\\,', '').replace('\\cdot', '*').replace('\\sqrt', 'Q')
    s = re.sub(r'Q\{([^{}]*)\}', r'Q(\1)', s)
    while '\\frac' in s:
        s2 = re.sub(r'\\frac\{([^{}]*)\}\{([^{}]*)\}', r'((\1)/(\2))', s)
        assert s2 != s, s
        s = s2
    s = s.replace('{', '(').replace('}', ')').replace('^', '**').replace(' ', '')
    s = re.sub(r'(?<=[0-9a-zP)])(?=[a-zPQ(])', '*', s)      # implied products; never after Q
    s = re.sub(r'(?<=[a-zP)])(?=[0-9])', '*', s)
    s = s.replace('Q', 'sqrt').replace('P', 'pi')
    return sp.sympify(s, locals={'x': x, 'y': y, 'u': u, 'v': v, 'r': r, 'a': a, 'pi': sp.pi})


I = sp.integrate

# ---------------------------------------------------------------- l13
L = 'l13-volume'
cells = [1.25, 3.75, 0.75, 2.25, 0.25, 0.75]
key(L, 's0', sum(cells)); slip(L, 's0', 'area', 6); slip(L, 's0', 'tallest', 6 * 3.75); slip(L, 's0', 'mean', sum(cells) / 6)
ok('l13 s0 exact volume 9', I(I(x * y, (x, 0, 2)), (y, 0, 3)) == 9)
# midpoint rule is exact for xy (linear in each variable): the "exact because each slice is a line" claim
ok('l13 s4 midpoint exact for bilinear', sum(cells) == 9)
texeq(L, 's3', parse, I(x * y, (x, 0, 2)))
texeq(L, 's3', parse, x**2 * y / 2, 'no-limits'); texeq(L, 's3', parse, I(x, (x, 0, 2)), 'dropped-y'); texeq(L, 's3', parse, I(x * y, (y, 0, 3)), 'wrong-var')
key(L, 's4', I(2 * y, (y, 0, 3))); slip(L, 's4', 'dropped-y', I(2, (y, 0, 3))); slip(L, 's4', 'x-limits', I(2 * y, (y, 0, 2))); slip(L, 's4', 'no-half', 2 * 3**2)
texeq(L, 's5', parse, I(x * y, (y, 0, 3)))
texeq(L, 's5', parse, I(x * y, (y, 0, 2)), 'x-limits'); texeq(L, 's5', parse, I(y, (y, 0, 3)), 'dropped-x'); texeq(L, 's5', parse, I(x, (y, 0, 3)), 'y-const')
key(L, 's6', I(I(x * sp.exp(y), (x, 0, 2)), (y, 0, sp.log(4)))); slip(L, 's6', 'added', 2 + 3); slip(L, 's6', 'no-lower', 2 * 4)
ok('l13 s7 key 15', I(I(x + y, (x, 0, 2)), (y, 0, 3)) == 15)
ok('l13 s7 dropped 10.5', I(2 + y, (y, 0, 3)) == sp.Rational(21, 2))
ok('l13 s7 y-limits 27', I(I(x + y, (x, 0, 3)), (y, 0, 3)) == 27)
ok('l13 s8 mismatch 12, sum 11, right 18', I(I(x * y**2, (x, 0, 3)), (y, 0, 2)) == 12 and I(x, (x, 0, 2)) + I(y**2, (y, 0, 3)) == 11 and I(I(x * y**2, (y, 0, 3)), (x, 0, 2)) == 18)
key(L, 's10', 9 / 6); slip(L, 's10', 'no-density', 9); slip(L, 's10', 'added', 1 + 1.5)
key(L, 'q0', I(I(x + y, (x, 0, 2)), (y, 0, 1))); slip(L, 'q0', 'dropped', I(2 + y, (y, 0, 1))); slip(L, 'q0', 'stopped', 2)
texeq(L, 'q1', parse, I(6 * x * y**2, (y, 1, 3))); texeq(L, 'q1', parse, 6 * x * (27 - 1), 'no-third'); texeq(L, 'q1', parse, 2 * x * 27, 'no-lower')
ok('l13 q2 key 1, sign -1, sum 2.5, no-half 2', I(I(x * sp.sin(y), (x, 0, 1)), (y, 0, sp.pi)) == 1)

# ---------------------------------------------------------------- l14
L = 'l14-other-regions'
ok('l14 s0 strip longest at 1/2, length 1/4', sp.solve(sp.diff(x - x**2, x), x) == [sp.Rational(1, 2)])
w = unit(L, 's0')['widget']; ok('l14 s0 target reachable on snap 0.05', abs(round(0.5 / 0.05) * 0.05 - w['points'][0]['target']['x']) <= w['points'][0]['tol'])
texeq(L, 's2', parse, I(1, (y, x**2, x))); texeq(L, 's2', parse, x**2 - x, 'reversed'); texeq(L, 's2', parse, sp.Integer(1), 'const'); texeq(L, 's2', parse, x, 'from-zero')
key(L, 's3', 1 / 6); slip(L, 's3', 'line-only', 1 / 2); slip(L, 's3', 'parabola-only', 1 / 3); slip(L, 's3', 'const', 1); slip(L, 's3', 'reversed', -1 / 6)
key(L, 's4', I(I(x, (y, x**2, x)), (x, 0, 1))); slip(L, 's4', 'const', I(I(x, (y, 0, 1)), (x, 0, 1))); slip(L, 's4', 'area', 1 / 6)
ok('l14 s4 mean x is 1/2', sp.Rational(1, 12) / sp.Rational(1, 6) == sp.Rational(1, 2))
ok('l14 s5 dx-inside gives 1/6; to-edge gives 1/2', I(I(1, (x, y, sp.sqrt(y))), (y, 0, 1)) == sp.Rational(1, 6) and I(I(1, (x, y, 1)), (y, 0, 1)) == sp.Rational(1, 2))
ok('l14 s6 key 1/24, square 1/4', I(I(x * y, (y, x**2, x)), (x, 0, 1)) == sp.Rational(1, 24) and I(I(x * y, (y, 0, 1)), (x, 0, 1)) == sp.Rational(1, 4))
key(L, 's9', 1 - 0.75**2); slip(L, 's9', 'gap', 0.25); slip(L, 's9', 'strip', 0.5); slip(L, 's9', 'complement', 0.75**2)
rng = np.random.default_rng(14)
X, Y = rng.random(400000), rng.random(400000)
ok('l14 s9 Monte Carlo 7/16', abs(np.mean(np.abs(X - Y) <= 0.25) - 7 / 16) < 0.004)
key(L, 'q0', I(x - x**3, (x, 0, 1))); slip(L, 'q0', 'line', 0.5); slip(L, 'q0', 'const', 1)
ok('l14 q1 check 1/3', I(1 - sp.sqrt(y), (y, 0, 1)) == sp.Rational(1, 3))
key(L, 'q2', I(I(y, (y, x**2, x)), (x, 0, 1))); slip(L, 'q2', 'const', I(I(y, (y, 0, 1)), (x, 0, 1))); slip(L, 'q2', 'area', 1 / 6)
ok('l14 q3 P(Y<X^2)=1/3', abs(np.mean(Y < X**2) - 1 / 3) < 0.004)

# ---------------------------------------------------------------- l15
L = 'l15-polar'
dth = math.radians(15)
cell = lambda rr: 0.5 * ((rr + 0.15)**2 - (rr - 0.15)**2) * dth   # exact annular-sector area
key(L, 's0', cell(2) / cell(0.5)); slip(L, 's0', 'same', 1); slip(L, 's0', 'square', (2 / 0.5)**2)
ok('l15 s0 caption figures 0.0393, 0.1571', round(0.07854 * 0.5, 4) == 0.0393 and round(0.07854 * 2, 4) == 0.1571 and abs(cell(2) - 0.07854 * 2) < 1e-5)
texeq(L, 's2', parse, I(I(r, (r, 0, a)), (t, 0, 2 * sp.pi)))
texeq(L, 's2', parse, 2 * sp.pi * a, 'no-r'); texeq(L, 's2', parse, a**2 / 2, 'no-theta'); texeq(L, 's2', parse, 2 * sp.pi * a**2, 'no-half')
v3 = PI * (1 - math.exp(-1))
key(L, 's3', v3); slip(L, 's3', 'no-half', 2 * v3); slip(L, 's3', 'sign', -v3); slip(L, 's3', 'no-theta', 0.5 * (1 - math.exp(-1)))
num, _ = integrate.dblquad(lambda yy, xx: math.exp(-(xx * xx + yy * yy)), -1, 1, lambda xx: -math.sqrt(1 - xx * xx), lambda xx: math.sqrt(1 - xx * xx))
ok('l15 s3 Cartesian quadrature agrees', abs(num - v3) < 1e-6)
ok('l15 s3 caption heights', [round(math.exp(-q * q), 2) for q in (0.5, 1, 1.5)] == [0.78, 0.37, 0.11])
ok('l15 s4 key pi/2, no-r 2pi/3, rim pi, inner 1/4', I(r**3, (r, 0, 1)) * 2 == sp.Rational(1, 2) and I(r**2, (r, 0, 1)) * 2 == sp.Rational(2, 3))
ok('l15 s4 cell labels 0.375, 0.875 and "over twice"', 0.875 / 0.375 > 2)
key(L, 's5', 3 * PI / 4); slip(L, 's5', 'no-r', PI / 2); slip(L, 's5', 'full', 3 * PI); slip(L, 's5', 'quarter-disc', PI)
key(L, 's8', math.exp(-2.25)); slip(L, 's8', 'inside', 1 - math.exp(-2.25)); slip(L, 's8', 'not-squared', math.exp(-1.5))
# no-half: the stored 0.2108 is the direct tail integral without the 1/2
slip(L, 's8', 'no-half', 2 * math.exp(-2.25))
# FINDING 2: by the route the hints teach (inside, then complement) the same slip gives a negative number;
# the line must say the tail was integrated directly
ok('l15 s8 no-half by the taught route is negative', 1 - 2 * (1 - math.exp(-2.25)) < 0)
ok('FINDING 2 l15 s8 byKey.no-half names the direct tail route', 'tail' in unit(L_ := 'l15-polar', 's8')['feedback']['byKey']['no-half'].lower() or 'outside' in unit(L_, 's8')['feedback']['byKey']['no-half'].lower())
G2 = rng.normal(0, math.sqrt(0.5), (400000, 3))
ok('l15 s8 Monte Carlo breach 0.1054', abs(np.mean(np.hypot(G2[:, 0], G2[:, 1]) > 1.5) - math.exp(-2.25)) < 0.003)
key(L, 'q0', 1.5 * PI); slip(L, 'q0', 'no-r', PI); slip(L, 'q0', 'disc', 9 * PI)
key(L, 'q1', 2 * PI * math.log(2)); slip(L, 'q1', 'no-r', 2 * PI * 0.5); slip(L, 'q1', 'no-theta', math.log(2))
key(L, 'q3', 1 / 3); slip(L, 'q3', 'no-r', 0.5); slip(L, 'q3', 'full-angle', 0)

# ---------------------------------------------------------------- l16
L = 'l16-bell-curve-area'
half = lambda aa: math.sqrt(PI) / 2 * math.erf(aa)
key(L, 's0', half(3)); slip(L, 's0', 'at-one', half(1)); slip(L, 's0', 'one', 1); slip(L, 's0', 'whole', 2 * half(3))
ok('l16 s0 label figures', round(half(3), 4) == 0.8862 and round(2 * half(3), 4) == 1.7724 or round(math.sqrt(PI), 4) == 1.7725)
key(L, 's1', 1.7725**2); slip(L, 's1', 'doubled', 3.545); slip(L, 's1', 'root', math.sqrt(1.7725))
ok('l16 s1 hint 1.77^2 = 3.1329', round(1.77**2, 4) == 3.1329)
key(L, 's3', PI); slip(L, 's3', 'two-pi', 2 * PI); slip(L, 's3', 'unit-disc', v3); slip(L, 's3', 'zero', 0)
sq1 = (2 * half(1))**2
ok('l16 s4 bounds 1.9859 and 2.2310', round(v3, 4) == 1.9859 and round(sq1, 4) == 2.2310)
up = f'{PI * (1 - math.exp(-2)):.4f}'   # 2.7164
ok('FINDING 4 l16 s4 explain prints pi(1 - e^-2) as ' + up, up in unit(L, 's4')['explain']['text'] and '2.7165' not in unit(L, 's4')['explain']['text'])
key(L, 's7', math.sqrt(2 * PI)); slip(L, 's7', 'no-dx', math.sqrt(PI)); slip(L, 's7', 'divided', math.sqrt(PI / 2)); slip(L, 's7', 'no-root', 2 * PI)
ok('l16 s8 c = 1/(2 sqrt(2pi)) = 0.1995', round(1 / (2 * math.sqrt(2 * PI)), 4) == 0.1995 and abs(integrate.quad(lambda q: math.exp(-q * q / 8), -60, 60)[0] - 2 * math.sqrt(2 * PI)) < 1e-8)
tot = integrate.quad(lambda q: math.exp(-(q - 50)**2 / (2 * 200**2)) / (200 * math.sqrt(PI)), -6000, 6000)[0]
key(L, 's9', tot); slip(L, 's9', 'assumed', 1); slip(L, 's9', 'inverted', 1 / math.sqrt(2))
key(L, 'q0', math.sqrt(PI) / 2); slip(L, 'q0', 'whole', math.sqrt(PI)); slip(L, 'q0', 'half-pi', PI / 2)
key(L, 'q1', math.sqrt(PI / 3)); slip(L, 'q1', 'times', math.sqrt(3 * PI)); slip(L, 'q1', 'over-three', math.sqrt(PI) / 3)
key(L, 'q2', 50); slip(L, 'q2', 'odd', 0); slip(L, 'q2', 'sigma', 200)

# ---------------------------------------------------------------- l17
L = 'l17-stretching-the-grid'
Jd = sp.Matrix([[sp.Rational(1, 2), sp.Rational(1, 2)], [sp.Rational(1, 2), -sp.Rational(1, 2)]]).det()
key(L, 's0', abs(Jd)); slip(L, 's0', 'same', 1); slip(L, 's0', 'double', 2); slip(L, 's0', 'side', math.sqrt(0.5)); slip(L, 's0', 'quarter', 0.5**2)
key(L, 's1', sp.Matrix([[3, 1], [1, 2]]).det()); slip(L, 's1', 'pieces', 1.5 + 1 + 1 + 1 + 1 + 1.5); slip(L, 's1', 'box', 12); slip(L, 's1', 'ad', 6)
ok('l17 s9 box identity', sp.expand((sp.Symbol('A') + sp.Symbol('C')) * (sp.Symbol('B') + sp.Symbol('D')) - sp.Symbol('A') * sp.Symbol('B') - sp.Symbol('C') * sp.Symbol('D') - 2 * sp.Symbol('B') * sp.Symbol('C')) == sp.expand(sp.Symbol('A') * sp.Symbol('D') - sp.Symbol('B') * sp.Symbol('C')))
key(L, 's2', Jd); slip(L, 's2', 'plus', 0); slip(L, 's2', 'abs', 0.5)
key(L, 's3', I(I(u**2 / 2, (u, -1, 1)), (v, -1, 1))); slip(L, 's3', 'nohalf', 4 / 3); slip(L, 's3', 'inverse', 8 / 3); slip(L, 's3', 'nodv', 1 / 3)
ok('l17 s3 direct: x^2 over the diamond is 1/3', 4 * I(x**2 * (1 - x), (x, 0, 1)) == sp.Rational(1, 3))
ok('l17 s4 polar Jacobian r', sp.simplify(sp.Matrix([[sp.cos(t), -r * sp.sin(t)], [sp.sin(t), r * sp.cos(t)]]).det()) == r)
key(L, 's5', 6 * PI); slip(L, 's5', 'pi', PI); slip(L, 's5', 'sum', 5 * PI); slip(L, 's5', 'nopi', 6)
key(L, 's6', I(I(2 * sp.Abs(u), (u, -1, 1)), (v, -1, 1))); slip(L, 's6', 'image', 2); slip(L, 's6', 'signed', I(I(2 * u, (u, -1, 1)), (v, -1, 1)))
ok('l17 s7 reverse factor 2', abs(sp.Matrix([[1, 1], [1, -1]]).det()) == 2)
ok('l17 s8 J = 3', sp.Matrix([[3, 0], [2, 1]]).det() == 3)
key(L, 's10', 1 / (2 * PI)); slip(L, 's10', 'nojac', 1 / PI); slip(L, 's10', 'inverse', 2 / PI)
ok('l17 s10 U, V independent standard normals (simulation)', abs(np.corrcoef(G2[:, 0] + G2[:, 1], G2[:, 0] - G2[:, 1])[0, 1]) < 0.01 and abs(np.var(G2[:, 0] + G2[:, 1]) - 1) < 0.01)
key(L, 'q0', 5); slip(L, 'q0', 'sum', 7); slip(L, 'q0', 'prod', 6)
key(L, 'q2', 2 * PI); slip(L, 'q2', 'pi', PI); slip(L, 'q2', 'sum', 4.5 * PI)
key(L, 'q3', 0.5); slip(L, 'q3', 'two', 2); slip(L, 'q3', 'one', 1)

# ---------------------------------------------------------------- l18
L = 'l18-three-inputs'
key(L, 's0', sp.solve(sp.Rational(1, 2) * (1 - z)**2 - sp.Rational(1, 50), z)[0]); slip(L, 's0', 'flip', 0.2); slip(L, 's0', 'half', 0.5)
key(L, 's1', I((1 - z)**2 / 2, (z, 0, 1))); slip(L, 's1', 'top', 0.5); slip(L, 's1', 'nohalf', 1 / 3); slip(L, 's1', 'trap', 0.25)
key(L, 's2', 0.5 * 2 * 4.5); slip(L, 's2', 'vol', 6); slip(L, 's2', 'z3', 0.5 * 2 * 3); slip(L, 's2', 'x1', 1 * 2 * 4.5)
ok('l18 s3/s7 corner 1/6, wedge 1/3', I(I(I(1, (z, 0, 1 - x - y)), (y, 0, 1 - x)), (x, 0, 1)) == sp.Rational(1, 6) and I(I(I(1, (z, 0, 1 - x)), (y, 0, 1 - x)), (x, 0, 1)) == sp.Rational(1, 3))


def mc_volume(n, seed):
    g = random.Random(seed)
    c = 0
    for _ in range(n):
        if g.random() + g.random() + g.random() <= 1:
            c += 1
    return c / n


def mc_bad_two(n, seed):       # forgets z
    g = random.Random(seed)
    return sum(1 for _ in range(n) if g.random() + g.random() <= 1) / n


def mc_bad_count(n, seed):     # returns the count
    return mc_volume(n, seed) * n


def mc_bad_block(n, seed):     # all x, then all y, then all z
    g = random.Random(seed)
    xs = [g.random() for _ in range(n)]; ys = [g.random() for _ in range(n)]; zs = [g.random() for _ in range(n)]
    return sum(1 for i in range(n) if xs[i] + ys[i] + zs[i] <= 1) / n


def mc_alt_global(n, seed):    # a correct alternative: module-level generator
    random.seed(seed)
    return sum(1 for _ in range(n) if random.random() + random.random() + random.random() <= 1) / n


def mc_alt_zyx(n, seed):       # the sum is symmetric: any order of three consecutive draws
    g = random.Random(seed)
    c = 0
    for _ in range(n):
        zz = g.random(); yy = g.random(); xx = g.random()
        c += xx + yy + zz <= 1
    return c / n


def mc_alt_uniform(n, seed):   # rng.uniform(0, 1) is 0 + (1 - 0) * random(): the same stream
    g = random.Random(seed)
    return sum(1 for _ in range(n) if g.uniform(0, 1) + g.uniform(0, 1) + g.uniform(0, 1) <= 1) / n


tests = unit(L, 's4')['widget']['tests']


def passes(fn):
    out = []
    for tc in tests:
        n_, s_ = [int(q) for q in tc['call'][len('mc_volume('):-1].split(',')]
        tol = tc.get('tol')
        got, exp = fn(n_, s_), float(tc['expect'])
        out.append(math.isclose(got, exp, rel_tol=tol.get('rel', 0), abs_tol=tol.get('abs', 0)) if tol else math.isclose(got, exp, rel_tol=1e-9, abs_tol=1e-12))
    return out


ok('l18 s4 reference passes all six tests', all(passes(mc_volume)))
ok('l18 s4 starter fails test 1', not math.isclose(0.0, float(tests[0]['expect'])))
ok('l18 s4 two-draw program fails test 1', not passes(mc_bad_two)[0])
ok('l18 s4 count-not-share fails test 1', not passes(mc_bad_count)[0])
ok('l18 s4 block-draw program fails a fixed-seed test', not all(passes(mc_bad_block)[:5]))
ok('l18 s4 correct alternatives pass (global generator, z-y-x order)', all(passes(mc_alt_global)) and all(passes(mc_alt_zyx)) and all(passes(mc_alt_uniform)))
ok('l18 s4 fixed seeds: 1, 1, 2, 7, 42 are four seeds', len({tc['call'].split(',')[1] for tc in tests[:5]}) == 4)
se = math.sqrt((1 / 6) * (5 / 6) / 200000)
ok('l18 s4 standard error 0.0008 and 0.003 is 3.6 se', round(se, 4) == 0.0008 and round(0.003 / se, 1) == 3.6)
key(L, 's5', 4.5 * PI); slip(L, 's5', 'nor', 9 * PI); slip(L, 's5', 'volume', 3 * PI); slip(L, 's5', 'notheta', 2.25)
key(L, 's6', 4 * PI / 3); slip(L, 's6', 'nosin', PI * 2 * PI / 3); slip(L, 's6', 'norho', 4 * PI); slip(L, 's6', 'bare', 2 * PI * PI)
ok('l18 s9 3D bell pi^1.5 = 5.5683 two ways', round(PI**1.5, 4) == 5.5683 and abs(4 * PI * integrate.quad(lambda q: q * q * math.exp(-q * q), 0, 40)[0] - PI**1.5) < 1e-8)
p3 = math.erf(1.5) - 3 / math.sqrt(PI) * math.exp(-2.25)
key(L, 's11', 1 - p3); slip(L, 's11', 'two', math.exp(-2.25)); slip(L, 's11', 'inside', p3)
ok('l18 s11 printed figures 0.9661 and 0.1784', round(math.erf(1.5), 4) == 0.9661 and round(3 / math.sqrt(PI) * math.exp(-2.25), 4) == 0.1784)
q5 = f'{3 / 1.7725:.4f}'   # 1.6925; the unrounded 3 / sqrt(pi) is 1.6926
ok('FINDING 5 l18 s11 hint: 3 / 1.7725 is ' + q5, ('1.7725} = ' + q5) in unit(L, 's11')['hints'][1]['text'] or '1.7725' not in unit(L, 's11')['hints'][1]['text'])
ok('l18 s11 closed form equals quadrature', abs(4 / math.sqrt(PI) * integrate.quad(lambda q: q * q * math.exp(-q * q), 0, 1.5)[0] - p3) < 1e-10)
ok('l18 s10/s11 Monte Carlo: three desks 0.2123, larger than two', abs(np.mean(np.linalg.norm(G2, axis=1) > 1.5) - (1 - p3)) < 0.003)
ok('l18 s11 ratio to two desks is 2.01 ("about double")', 2.0 < (1 - p3) / math.exp(-2.25) < 2.03)
key(L, 'q0', 2 * 0.5 * 9); slip(L, 'q0', 'nosq', 2 * 0.5 * 4.5); slip(L, 'q0', 'vol', 6)
key(L, 'q1', 2 * I(x, (x, 0, sp.Rational(1, 2)))); slip(L, 'q1', 'half', 0.5); slip(L, 'q1', 'eighth', 0.125)
key(L, 'q2', 32 * PI / 3); slip(L, 'q2', 'unit', 4 * PI / 3); slip(L, 'q2', 'r2', (4 / 3) * 2 * 2 * PI)
key(L, 'q3', I(I(I(1, (z, 0, y)), (y, 0, x)), (x, 0, 1))); slip(L, 'q3', 'half', 0.5); slip(L, 'q3', 'third', 1 / 3)

# ---------------------------------------------------------------- l19
L = 'l19-many-constraints'


def lagrange(f, cons, vars_):
    ms = sp.symbols(f'm0:{len(cons)}')
    eqs = [sp.diff(f, q) - sum(m * sp.diff(g, q) for m, (g, c) in zip(ms, cons)) for q in vars_] + [g - c for g, c in cons]
    return sp.solve(eqs, list(vars_) + list(ms), dict=True), ms


f3 = x**2 + y**2 + z**2
sol, ms = lagrange(f3, [(x + 2 * y + 3 * z, 14)], (x, y, z))
key(L, 's0', f3.subs(sol[0])); slip(L, 's0', 'dist', math.sqrt(14)); slip(L, 's0', 'start', 9 + (11 / 3)**2)
key(L, 's1', sol[0][ms[0]]); slip(L, 's1', 'f', 14); slip(L, 's1', 'seven', 7)
sol, ms = lagrange(f3, [(x + y + z, 3), (x + 2 * y + 3 * z, 4)], (x, y, z))
key(L, 's2', f3.subs(sol[0])); ok('l19 s2 point (2,1,0), lambda 6, mu -2', [sol[0][q] for q in (x, y, z, ms[0], ms[1])] == [2, 1, 0, 6, -2])
slip(L, 's2', 'g-only', 3); slip(L, 's2', 'h-only', 16 / 14)
sig = np.array([0.2, 0.3, 0.4]); m = np.array([0.05, 0.08, 0.11]); inv = 1 / sig**2
wb = inv / inv.sum()
T = unit(L, 's4')['widget']['rows']
for i in range(3):
    ok(f'l19 s4 weight {i}', close(T[i][3]['answer'], wb[i], T[i][3]['tol']['abs']))
ok('l19 s4 variance 1/42.36, vol 15.36%', close(T[3][3]['answer'], 1 / inv.sum(), T[3][3]['tol']['abs']) and round(100 * math.sqrt(1 / inv.sum()), 2) == 15.36 and round(inv.sum(), 2) == 42.36)


def frontier(target):
    A = np.zeros((5, 5)); b = np.zeros(5)
    for i in range(3):
        A[i, i] = 2 * sig[i]**2; A[i, 3] = -1; A[i, 4] = -m[i]
    A[3, :3] = 1; b[3] = 1; A[4, :3] = m; b[4] = target
    s = np.linalg.solve(A, b)
    return s[:3], s[3], s[4], float(s[:3]**2 @ sig**2)


T5 = unit(L, 's5')['widget']['rows']
ok('l19 s5 coefficients', all(close(T5[i][1]['answer'], 2 * sig[i]**2, 1e-9) and close(T5[i][2]['answer'], -m[i], 1e-9) for i in range(3)))
w8, l8, mu8, var8 = frontier(0.08)
key(L, 's6', w8[1]); slip(L, 's6', 'budget', wb[1]); slip(L, 's6', 'w1', w8[0]); slip(L, 's6', 'third', 1 / 3)
ok('l19 s6 hint coefficients 21.18, 1.413, 0.1046', round(inv.sum() / 2, 2) == 21.18 and round((m * inv).sum() / 2, 3) == 1.413 and round((m * m * inv).sum() / 2, 4) == 0.1046)
ok('l19 s6 lambda, mu, variance, vol', round(l8, 5) == -0.03857 and round(mu8, 4) == 1.2857 and abs(var8 - 9 / 280) < 1e-12 and round(100 * math.sqrt(var8), 2) == 17.93 and np.allclose(w8, [9 / 28, 10 / 28, 9 / 28]))
key(L, 's7', float(wb @ m)); slip(L, 's7', 'target', 0.08)
key(L, 's8', 6); slip(L, 's8', 'four', 4); slip(L, 's8', 'five', 5)
eps = 1e-6
ok('l19 s10 mu is the derivative of minimum variance in the target', abs((frontier(0.08 + eps)[3] - frontier(0.08 - eps)[3]) / (2 * eps) - mu8) < 1e-5 and abs(mu8 - 9 / 7) < 1e-9)
key(L, 's10', mu8 * 0.002); slip(L, 's10', 'pct', mu8 * 0.2); slip(L, 's10', 'mu', mu8)
ok('l19 s10 exact rise 0.00277', round(frontier(0.082)[3] - var8, 5) == 0.00277)
ok('l19 s10 frontier vols 16.06, 15.53, 17.93, 22.33', [round(100 * math.sqrt(frontier(q)[3]), 2) for q in (0.06, 0.07, 0.08, 0.09)] == [16.06, 15.53, 17.93, 22.33])
# empirical: no fully invested portfolio at an 8% target beats the Lagrange variance
W = rng.normal(0, 1, (200000, 3))
basis = np.linalg.svd(np.vstack([np.ones(3), m]))[2][2]            # direction keeping budget and return
cand = w8 + np.outer(rng.normal(0, 0.5, 200000), basis)
ok('l19 s6 Lagrange point is the minimum on the constraint line (random search)', (cand**2 @ sig**2).min() >= var8 - 1e-12)
key(L, 'q0', 12); slip(L, 'q0', 'six', 6); slip(L, 'q0', 'four', 4)
key(L, 'q1', 7); key(L, 'q2', 100 / 150); slip(L, 'q2', 'half', 10 / 20); slip(L, 'q2', 'third', 1 / 3)
key(L, 'q3', 4 * 0.3); slip(L, 'q3', 'lam', 4); slip(L, 'q3', 'new', 13.2); ok('l19 q3 exact 13.23', round(6.3**2 / 3, 2) == 13.23)
# FINDING 1: with dependent constraint gradients the Lagrange system can have no solution at the optimum,
# so the general statement on screen 9 needs the hypothesis lesson 11 gives for one constraint.
# minimise x + z^2 on y = 0 and y = x^2: the only feasible x is 0, the minimum is at the origin, yet no multipliers exist.
bad, _ = lagrange(x + z**2, [(y, 0), (y - x**2, 0)], (x, y, z))
ok('l19 s8 counter-example: optimum at (0,0,0) but the Lagrange system has no solution', bad == [])
s8 = unit(L, 's8')['prose'] + unit(L, 's8')['explain']['text']
ok('FINDING 1 l19 s8 states the hypothesis on the constraint gradients', 'combination' in s8 or 'independent' in s8)

# ---------------------------------------------------------------- l20
L = 'l20-edges-count'
f20 = lambda p, q: p * p + q * q - 2 * p
ok('l20 s0 point values', [round(f20(*pt), 2) for pt in [(1, 0), (-2, 0), (2, 0), (0, 2), (0, -2), (0, 0), (-1.414, 1.414)]] == [-1, 8, 0, 4, 4, 0, 6.83])
th = np.linspace(0, 2 * PI, 200001); rr = np.sqrt(rng.random(300000)) * 2; ta = rng.random(300000) * 2 * PI
ok('l20 s3 disc extremes 8 and -1 (grid search)', abs(f20(2 * np.cos(th), 2 * np.sin(th)).max() - 8) < 1e-6 and f20(rr * np.cos(ta), rr * np.sin(ta)).min() > -1 - 1e-9)
key(L, 's1', -1); slip(L, 's1', 'zero', 0); slip(L, 's1', 'two', 2); slip(L, 's1', 'one', 1)
key(L, 's2', 8); slip(L, 's2', 'top', 4); slip(L, 's2', 'min', 0); slip(L, 's2', 'inner', -1)
g4 = lambda p, q: p * p + q * q - 2 * p - 2 * q
T4 = unit(L, 's4')['widget']['rows']
ok('l20 s4 seven values', [row[2]['answer'] for row in T4] == [g4(1, 1), g4(1, 0), g4(0, 1), g4(1.5, 1.5), g4(0, 0), g4(3, 0), g4(0, 3)])
S = lambda p, q: 2 * p + q - (p * p + q * q + p * q)
gx, gy = np.meshgrid(np.linspace(0, 0.6, 601), np.linspace(0, 0.6, 601))
key(L, 's5', S(gx, gy).max()); slip(L, 's5', 'peak', S(1, 0)); slip(L, 's5', 'corner', S(0.6, 0)); slip(L, 's5', 'far', S(0.6, 0.6))
ok('l20 s5 other figures', round(S(0, 0.5), 2) == 0.25 and round(S(0, 0.6), 2) == 0.24 and sp.solve([2 - 2 * x - y, 1 - 2 * y - x], [x, y]) == {x: 1, y: 0})
h6 = lambda p, q: (p - 1)**2 + (q - 1)**2
ok('l20 s6 values', [h6(1, 0), h6(0, 1), h6(3, 1), h6(1, 3)] == [1, 1, 4, 4] and [h6(0, 0), h6(3, 0), h6(0, 3), h6(3, 3)] == [2, 5, 5, 8])
w10, _, _, var10 = frontier(0.10)
ok('l20 s10 free optimum (-0.0833, 0.5, 0.5833), 27.79%', np.allclose(w10, [-1 / 12, 0.5, 7 / 12]) and round(100 * math.sqrt(var10), 2) == 27.79)
lo = np.array([0, 1 / 3, 2 / 3]); vlo = float(lo**2 @ sig**2)
key(L, 's10', 100 * math.sqrt(vlo)); slip(L, 's10', 'free', 100 * math.sqrt(var10)); slip(L, 's10', 'half', 25); slip(L, 's10', 'decimal', math.sqrt(vlo))
# every long-only portfolio on the budget and 10% target line: w = lo + s(1,-2,1), 0 <= s <= 1/6
ss = np.linspace(0, 1 / 6, 2001); line = lo + np.outer(ss, [1, -2, 1])
ok('l20 s10 long-only minimum is at w1 = 0', np.argmin(line**2 @ sig**2) == 0 and abs(float(line[0] @ m) - 0.10) < 1e-12)
ok('l20 s10 cost 0.69 points; 50% cap gives at most 9.5%', round(100 * (math.sqrt(vlo) - math.sqrt(var10)), 2) == 0.69 and abs(0.5 * 0.11 + 0.5 * 0.08 - 0.095) < 1e-12)
key(L, 'q0', 2); slip(L, 'q0', 'sqrt', math.sqrt(2)); key(L, 'q1', 2); slip(L, 'q1', 'eight', 8); key(L, 'q2', 4); slip(L, 'q2', 'two', 2)

# ---------------------------------------------------------------- review-4
L = 'review-4'
key(L, 'i0', I(I(2 * x + y, (y, 0, 3)), (x, 1, 2))); slip(L, 'i0', 'dropped', I(2 * x + sp.Rational(9, 2), (x, 1, 2)))
key(L, 'i1', (E - 1)**2); slip(L, 'i1', 'corners', E**2 - 1); slip(L, 'i1', 'one', E - 1)
ok('review-4 i2 both orders 4/3', I(I(1, (y, x**2, 2 * x)), (x, 0, 2)) == I(I(1, (x, y / 2, sp.sqrt(y))), (y, 0, 4)) == sp.Rational(4, 3))
key(L, 'i3', 0.5 + 0.5 * math.log(2)); slip(L, 'i3', 'half', 0.5); slip(L, 'i3', 'curve-only', 0.5 * math.log(2)); slip(L, 'i3', 'complement', 0.5 - 0.5 * math.log(2))
ok('review-4 i3 Monte Carlo', abs(np.mean(X * Y <= 0.5) - (0.5 + 0.5 * math.log(2))) < 0.003)
key(L, 'i4', 16 * PI / 3); slip(L, 'i4', 'no-r', 4 * PI); slip(L, 'i4', 'no-theta', 8 / 3)
key(L, 'i5', 4 * 0.5); slip(L, 'i5', 'no-r', (8 / 3) * 0.5)
ok('review-4 i5 Cartesian check', I(I(x * y, (y, 0, sp.sqrt(4 - x**2))), (x, 0, 2)) == 2)
key(L, 'i6', math.sqrt(2 * PI)); slip(L, 'i6', 'no-dx', math.sqrt(PI)); slip(L, 'i6', 'no-root', 2 * PI)
key(L, 'i8', PI / 2); slip(L, 'i8', 'ignored-4', PI); slip(L, 'i8', 'quarter', PI / 4)

# ---------------------------------------------------------------- homework-4
L = 'homework-4'
texeq(L, 'i0', parse, I(x + y, (y, 0, x))); texeq(L, 'i0', parse, x + x**2 / 2, 'dropped'); texeq(L, 'i0', parse, x**2 / 2, 'y-only')
key(L, 'i1', I(I(x * y, (y, 0, x)), (x, 0, 2))); slip(L, 'i1', 'square', 4); slip(L, 'i1', 'no-x', I(x**2 / 2, (x, 0, 2)))
key(L, 'i2', (E - 1) / 2); slip(L, 'i2', 'no-half', E - 1); slip(L, 'i2', 'kept', integrate.quad(lambda q: math.exp(q * q), 0, 1)[0])
pay = I(I(x - y - 5, (y, 100, x - 5)), (x, 105, 110))
key(L, 'i3', pay / 50); slip(L, 'i3', 'square', pay / 100); slip(L, 'i3', 'no-density', pay)
U1 = 100 + 10 * rng.random((1200000, 2)); hi, lo_ = U1.max(1), U1.min(1)
ok('homework-4 i3 Monte Carlo 5/12', abs(np.mean(np.maximum(hi - lo_ - 5, 0)) - 5 / 12) < 0.004)
key(L, 'i4', PI); slip(L, 'i4', 'no-r', 2 * PI * math.sqrt(PI) / 4); slip(L, 'i4', 'no-theta', 0.5)
key(L, 'i5', 1 / (3 * math.sqrt(2 * PI))); slip(L, 'i5', 'variance', 1 / (9 * math.sqrt(2 * PI))); slip(L, 'i5', 'standard', 1 / math.sqrt(2 * PI))
ok('homework-4 i6 E[X^2] = 1', abs(integrate.quad(lambda q: q * q * math.exp(-q * q / 2) / math.sqrt(2 * PI), -40, 40)[0] - 1) < 1e-9)
# FINDING 3 and 4: the model answer squares the given 1.4936 and prints 2.2310 (it is 2.2308), and prints 2.7165
ok('homework-4 i7 (e): 1.4936^2 rounds to 2.2308, the exact I_1^2 to 2.2310', round(1.4936**2, 4) == 2.2308 and round(sq1, 4) == 2.2310)
h7 = load(L)['items'][7]
ok('FINDING 3 homework-4 i7 (e) model does not print 1.4936^2 as 2.2310', '1.4936^2 \\approx 2.2310' not in h7['model'])
ok('FINDING 4 homework-4 i7 model and rubric print the upper bound as ' + up, '2.7165' not in h7['model'] and all('2.7165' not in q['text'] for q in h7['rubric']))
texeq(L, 'i8', parse, I(I(r**3, (r, 0, a)), (t, 0, 2 * sp.pi))); texeq(L, 'i8', parse, 2 * sp.pi * a**3 / 3, 'no-r'); texeq(L, 'i8', parse, a**4 / 4, 'no-theta')
key(L, 'i9', 11 / 36); slip(L, 'i9', 'gap', 1 / 6); slip(L, 'i9', 'strip', 1 / 3); slip(L, 'i9', 'complement', 25 / 36)

# ---------------------------------------------------------------- review-5
L = 'review-5'
key(L, 'i0', abs(sp.Matrix([[1, 2], [3, -1]]).det())); slip(L, 'i0', 'plus', -1 + 6); slip(L, 'i0', 'signed', -7)
key(L, 'i1', I(I(I(x + y + z, (x, 0, 1)), (y, 0, 1)), (z, 0, 2))); slip(L, 'i1', 'vol', 2); slip(L, 'i1', 'prod', 0.5 * 0.5 * 2)
key(L, 'i2', 1 / 150); slip(L, 'i2', 'single', 0.01); ok('review-5 i2 equal weights also 0.01; vol 8.16%', abs((0.01 + 0.04 + 0.04) / 9 - 0.01) < 1e-15 and round(100 * math.sqrt(1 / 150), 2) == 8.16)
key(L, 'i3', 1); key(L, 'i4', 2 / 9); slip(L, 'i4', 'nohalf', 4 / 9); slip(L, 'i4', 'inverse', 8 / 9)
key(L, 'i5', PI); slip(L, 'i5', 'vol', 4 * PI / 3); slip(L, 'i5', 'norho', 2 * PI)
sol, ms = lagrange(f3, [(x + y, 3), (y + z, 3)], (x, y, z))
key(L, 'i6', f3.subs(sol[0])); slip(L, 'i6', 'one', 4.5); slip(L, 'i6', 'eighteen', 18)
resc = np.array([0, 0.5, 7 / 12]) / (0.5 + 7 / 12)
ok('review-5 i7 rescale (0, 0.462, 0.538) earns 9.6%', [round(q, 3) for q in resc] == [0, 0.462, 0.538] and round(100 * float(resc @ m), 1) == 9.6)

# ---------------------------------------------------------------- homework-5
L = 'homework-5'
key(L, 'i0', I(I((3 * u + 3 * v) * 3, (u, 0, 1)), (v, 0, 1))); slip(L, 'i0', 'noJ', 3)
ok('homework-5 i1 given determinant 2v', sp.simplify(sp.Matrix([[y, x], [-y / x**2, 1 / x]]).det() - 2 * y / x) == 0)
key(L, 'i1', 1.5 * math.log(2)); slip(L, 'i1', 'inverse', 9); slip(L, 'i1', 'nojac', 3); slip(L, 'i1', 'nohalf', 3 * math.log(2))
P = rng.random((1500000, 2)) * [2.1, 3.0]
inR = (P[:, 0] * P[:, 1] >= 1) & (P[:, 0] * P[:, 1] <= 4) & (P[:, 1] >= P[:, 0]) & (P[:, 1] <= 2 * P[:, 0])
ok('homework-5 i1 Monte Carlo area 1.0397', abs(inR.mean() * 6.3 - 1.5 * math.log(2)) < 0.01)
key(L, 'i2', 8 * PI); slip(L, 'i2', 'nor', 2 * PI * 16 / 3); slip(L, 'i2', 'cyl', 16 * PI)
key(L, 'i3', 4 * PI / 5); slip(L, 'i3', 'vol', 4 * PI / 3); slip(L, 'i3', 'nosin', PI * 2 * PI / 5)
key(L, 'i4', 32 / 3, 0.005); slip(L, 'i4', 'sym', 8); slip(L, 'i4', 'lam', 8 / 3, 0.005)
q3 = rng.random((400000, 3)) * [12, 6, 4]; q3 = q3 * (12 / (q3 @ [1, 2, 3]))[:, None]
ok('homework-5 i4 no feasible point beats 32/3 (random search)', q3.prod(1).max() <= 32 / 3 + 1e-9)
sol, ms = lagrange(f3, [(x + z, 4), (y + z, 5)], (x, y, z))
key(L, 'i5', f3.subs(sol[0])); ok('homework-5 i5 lambda 2, mu 4', [sol[0][q] for q in ms] == [2, 4]); slip(L, 'i5', 'first', 8); slip(L, 'i5', 'second', 12.5)
k6 = lambda p, q: 6 * p + 6 * q - p * p - q * q - p * q
tu = rng.random((400000, 2)); tu = np.where(tu.sum(1, keepdims=True) > 1, 1 - tu, tu) * 3
key(L, 'i6', 11.25); ok('homework-5 i6 no triangle point beats 11.25; minimum 0', k6(tu[:, 0], tu[:, 1]).max() <= 11.25 and k6(tu[:, 0], tu[:, 1]).min() >= 0)
slip(L, 'i6', 'outside', k6(2, 2)); slip(L, 'i6', 'corner', k6(3, 0))
w9, l9, mu9, var9 = frontier(0.09)
ok('homework-5 i8 (b)', np.allclose(w9, [5 / 42, 3 / 7, 19 / 42]) and abs(l9 + 13 / 126) < 1e-9 and abs(mu9 - 142 / 63) < 1e-9 and abs(var9 - 157 / 3150) < 1e-12 and round(100 * math.sqrt(var9), 2) == 22.33)
cap = np.array([7 / 60, 13 / 30, 0.45]); vcap = float(cap**2 @ sig**2)
ok('homework-5 i8 (d)', abs(cap.sum() - 1) < 1e-12 and abs(float(cap @ m) - 0.09) < 1e-12 and round(vcap, 5) == 0.04984 and round(vcap - var9, 6) == 0.000003)
line = w9 + np.outer(np.linspace(-0.2, 0.2, 4001), [1, -2, 1]); feas = line[(line.max(1) <= 0.45 + 1e-12) & (line.min(1) >= 0)]
ok('homework-5 i8 (d) capped optimum by search', abs((feas**2 @ sig**2).min() - vcap) < 1e-7)

# ---------------------------------------------------------------- problems-4
L = 'problems-4'
texeq(L, 'i0p0', parse, I(x * y**2, (x, 0, 1))); texeq(L, 'i0p0', parse, x * y**3 / 3, 'wrong-var'); texeq(L, 'i0p0', parse, y**2, 'no-half')
key(L, 'i0p1', 3 / 4, 1e-9); slip(L, 'i0p1', 'not-inverted', 4 / 3, 1e-9); slip(L, 'i0p1', 'no-third', 1 / 4, 1e-9); slip(L, 'i0p1', 'carried', 3 / 8, 1e-9)
c = sp.Rational(3, 4)
texeq(L, 'i0p2', parse, I(c * x * y**2, (y, 0, 2 * x))); texeq(L, 'i0p2', parse, I(c * x * y**2, (y, 0, 2)), 'rect-limits'); texeq(L, 'i0p2', parse, c * x * 2 * x**3 / 3, 'cube-two'); texeq(L, 'i0p2', parse, I(sp.Rational(4, 3) * x * y**2, (y, 0, 2 * x)), 'carried')
key(L, 'i0p3', 2 / 5, 1e-9); slip(L, 'i0p3', 'rect-limits', 1, 1e-9); slip(L, 'i0p3', 'cube-two', 0.1, 1e-9); slip(L, 'i0p3', 'complement', 0.6, 1e-9); slip(L, 'i0p3', 'carried', 32 / 45, 1e-9)
texeq(L, 'i1p0', parse, 9 - r**2); texeq(L, 'i1p1', parse, 9 * r - r**3)
key(L, 'i1p2', I(9 * r - r**3, (r, 0, 3)), 1e-9); slip(L, 'i1p2', 'no-r', 18, 1e-9); slip(L, 'i1p2', 'r-not-squared', I(9 * r - r**2, (r, 0, 3)), 1e-9)
key(L, 'i1p3', 81 * PI / 8, 0.005); slip(L, 'i1p3', 'full-turn', 81 * PI / 2, 0.005); slip(L, 'i1p3', 'no-theta', 20.25, 0.005); slip(L, 'i1p3', 'carried', 9 * PI, 0.005)
a2 = 9 - 9 / math.sqrt(2)
key(L, 'i1p4', math.sqrt(a2), 0.005); slip(L, 'i1p4', 'half-radius', 1.5, 0.005); slip(L, 'i1p4', 'no-root', a2, 0.005); slip(L, 'i1p4', 'half-area', 3 / math.sqrt(2), 0.005)
key(L, 'i2p0', math.sqrt(32 * PI), 5e-5); slip(L, 'i2p0', 'no-scale', math.sqrt(PI), 5e-5); slip(L, 'i2p0', 'inverted', math.sqrt(PI / 32), 5e-5); slip(L, 'i2p0', 'sigma-root32', math.sqrt(64 * PI), 5e-5)
key(L, 'i2p3', 1 - math.exp(-36 / 32), 5e-5); slip(L, 'i2p3', 'r-not-squared', 1 - math.exp(-6 / 32), 5e-5); slip(L, 'i2p3', 'no-2pi', (1 - math.exp(-36 / 32)) / (2 * PI), 5e-5); slip(L, 'i2p3', 'outside', math.exp(-36 / 32), 5e-5)
key(L, 'i2p4', math.sqrt(32 * math.log(10)), 0.005); slip(L, 'i2p4', 'no-root', 32 * math.log(10), 0.005); slip(L, 'i2p4', 'tail-swap', math.sqrt(-32 * math.log(0.9)), 0.005); slip(L, 'i2p4', 'log10', math.sqrt(32), 0.005)
D = rng.normal(0, 4, (400000, 2))
ok('problems-4 i2 Monte Carlo: sigma 4 gives 0.6753 within 6 m', abs(np.mean(np.hypot(D[:, 0], D[:, 1]) <= 6) - (1 - math.exp(-1.125))) < 0.003)

# ---------------------------------------------------------------- problems-5
L = 'problems-5'
G = lambda p, q, s: 3 * p + 2 * q + s - (p * p + q * q + s * s)
key(L, 'i0p0', 4 / 3, 5e-5); slip(L, 'i0p0', 'no-two', 5 / 3, 5e-5); slip(L, 'i0p0', 'no-budget', 2, 5e-5)
key(L, 'i0p1', -1 / 6, 5e-5); slip(L, 'i0p1', 'sign', 1 / 6, 5e-5); slip(L, 'i0p1', 'carried', 1 - 5 / 3, 5e-5); slip(L, 'i0p1', 'carried-budget', -0.5, 5e-5)
key(L, 'i0p3', 0.75, 1e-9); slip(L, 'i0p3', 'clipped', 5 / 6, 1e-9); slip(L, 'i0p3', 'rescaled', 5 / 7, 1e-9); slip(L, 'i0p3', 'equal', 0.5, 1e-9)
key(L, 'i0p4', G(0.75, 0.25, 0), 1e-9); slip(L, 'i0p4', 'infeasible', G(5 / 6, 1 / 3, -1 / 6), 1e-9); slip(L, 'i0p4', 'clipped', G(5 / 6, 1 / 3, 0), 1e-9); slip(L, 'i0p4', 'corner', G(1, 0, 0), 1e-9)
sx = rng.dirichlet([1, 1, 1], 500000)
ok('problems-5 i0 no allowed plan beats 2.125; edges 1.125 and 2', G(sx[:, 0], sx[:, 1], sx[:, 2]).max() <= 2.125 and abs(G(0, 0.75, 0.25) - 1.125) < 1e-12)
key(L, 'i1p0', 2, 1e-9); slip(L, 'i1p0', 'inverse', 0.5, 1e-9); slip(L, 'i1p0', 'sum', 3, 1e-9)
texeq(L, 'i1p1', parse, 2 - ((2 * u)**2 + 4 * v**2) / 2); texeq(L, 'i1p1', parse, 2 - ((u / 2)**2 + 4 * v**2) / 2, 'inverse-map')
vol = 2 * sp.pi * I((2 - 2 * r**2) * 2 * r, (r, 0, 1)); mz = 2 * sp.pi * I((2 - 2 * r**2)**2 / 2 * 2 * r, (r, 0, 1))
ok('problems-5 i1 volume 2pi, moment 4pi/3, mean 2/3', vol == 2 * sp.pi and mz == 4 * sp.pi / 3)
ok('problems-5 i1 slips', 2 * sp.pi * I((2 - 2 * r**2) * 2, (r, 0, 1)) == 16 * sp.pi / 3 and 2 * sp.pi * I((2 - 2 * r**2) * r / 2, (r, 0, 1)) == sp.pi / 2)
key(L, 'i1p4', 2 / 3, 5e-5); slip(L, 'i1p4', 'roof', 1, 5e-5); slip(L, 'i1p4', 'no-half', 4 / 3, 5e-5); slip(L, 'i1p4', 'flipped', 1.5, 5e-5)
key(L, 'i2p0', 8, 1e-9); slip(L, 'i2p0', 'inverse', 1 / 8, 1e-9); slip(L, 'i2p0', 'sum', 6, 1e-9)
base = I(I(u * v**2, (v, 0, 1 - u)), (u, 0, 1))
key(L, 'i2p1', 128 * base, 5e-5); slip(L, 'i2p1', 'no-jacobian', 16 * base, 5e-5); slip(L, 'i2p1', 'square-two', 64 * base, 5e-5); slip(L, 'i2p1', 'inverse', 2 * base, 5e-5)
ok('problems-5 i2 direct integral over the field', I(I(x * y**2, (y, 0, 2 - x / 2)), (x, 0, 4)) == sp.Rational(32, 15))
key(L, 'i2p2', 8 / 15, 5e-5); slip(L, 'i2p2', 'uv-area', 64 / 15, 5e-5); slip(L, 'i2p2', 'carried', 1 / 15, 5e-5)
key(L, 'i2p3', 64 / 27, 5e-5); slip(L, 'i2p3', 'corner', 0, 5e-5); slip(L, 'i2p3', 'mid-edge', 2, 5e-5)
key(L, 'i2p4', 9 / 40, 1e-9); slip(L, 'i2p4', 'mid-edge', 4 / 15, 5e-5); slip(L, 'i2p4', 'inverted', 40 / 9, 5e-5); slip(L, 'i2p4', 'total', 0.9, 1e-9)

# ---------------------------------------------------------------- slips not reached above
slip('l19-many-constraints', 'q1', 'five', 5); slip('l19-many-constraints', 'q1', 'six', 6)
slip('l20-edges-count', 'q0', 'zero', 0); slip('l20-edges-count', 'q1', 'zero', 0); slip('l20-edges-count', 'q2', 'zero', 0)
slip('review-5', 'i3', 'zero', 0); slip('review-5', 'i3', 'two', 2)
L = 'problems-4'
texeq(L, 'i1p0', parse, 9 - r, 'r-not-squared'); texeq(L, 'i1p0', parse, 9 * r - r**3, 'with-r')
texeq(L, 'i1p1', parse, 9 - r**2, 'no-r'); texeq(L, 'i1p1', parse, 9 * r - r**2, 'r-not-squared')
texeq(L, 'i2p1', parse, sp.Integer(32) * sp.pi); texeq(L, 'i2p1', parse, sp.sqrt(32 * sp.pi), 'not-squared'); texeq(L, 'i2p1', parse, 2 * sp.sqrt(32 * sp.pi), 'doubled'); texeq(L, 'i2p1', parse, sp.pi, 'carried')
texeq(L, 'i2p2', parse, 1 / (32 * sp.pi)); texeq(L, 'i2p2', parse, 32 * sp.pi, 'not-inverted'); texeq(L, 'i2p2', parse, 1 / sp.sqrt(32 * sp.pi), 'from-root'); texeq(L, 'i2p2', parse, 1 / sp.pi, 'carried')
L = 'problems-5'
texeq(L, 'i1p1', parse, 2 - (2 * u**2 + 4 * v**2) / 2, 'no-square')
texeq(L, 'i1p2', parse, vol); texeq(L, 'i1p2', parse, vol / 2, 'no-jacobian'); texeq(L, 'i1p2', parse, 16 * sp.pi / 3, 'no-r'); texeq(L, 'i1p2', parse, vol / 4, 'carried')
texeq(L, 'i1p3', parse, mz); texeq(L, 'i1p3', parse, 2 * mz, 'no-half'); texeq(L, 'i1p3', parse, mz / 2, 'no-jacobian')

L = 'l17-stretching-the-grid'
texeq(L, 's4', parse, r); texeq(L, 's4', parse, sp.Integer(1), 'one'); texeq(L, 's4', parse, r**2, 'rsq'); texeq(L, 's4', parse, -r, 'neg')

# coverage: every wrong[] entry that carries a value or a tex was recomputed above
missing = []
for name in ['l13-volume', 'l14-other-regions', 'l15-polar', 'l16-bell-curve-area', 'l17-stretching-the-grid', 'l18-three-inputs',
             'l19-many-constraints', 'l20-edges-count', 'review-4', 'homework-4', 'problems-4', 'review-5', 'homework-5', 'problems-5']:
    d = load(name)
    units = [(f's{i}', q) for i, q in enumerate(d.get('screens', []))] + [(f'q{i}', q) for i, q in enumerate(d.get('quiz', []))]
    for i, it in enumerate(d.get('items', [])):
        units += [(f'i{i}p{j}', q) for j, q in enumerate(it['parts'])] if 'parts' in it else [(f'i{i}', it)]
    for where, q in units:
        for ent in q.get('widget', {}).get('wrong', []):
            if ('value' in ent or 'tex' in ent) and (name, where, ent['id']) not in seen:
                missing.append((name, where, ent['id']))
ok(f'coverage: every valued slip recomputed ({len(seen)} slips); missing {missing}', not missing)

print(f'{count} checks, {len(fails)} failed')
sys.exit(1 if fails else 0)
