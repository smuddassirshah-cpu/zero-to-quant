#!/usr/bin/env python3
"""Concept audit checks for multivar levels 4 and 5 (l13 to l20, review, homework, problems).

Every recomputed key, slip value and printed figure, plus the empirical claims.
Exits 0 on correct content. A check that fails because the content is wrong stays
failing and is a finding in docs/reviews/audit-multivar-4-5.md (the finding number
is in the label).
"""
import json, math, os, random, sys
import numpy as np
import sympy as sp
from scipy import integrate, special

HERE = os.path.dirname(os.path.abspath(__file__))
C = os.path.join(HERE, '..', '..', 'app', 'content', 'courses', 'multivar')
def load(n): return json.load(open(os.path.join(C, n + '.json')))

fails = []; n_checks = 0
def chk(label, got, want, tol=6e-4):
    global n_checks; n_checks += 1
    ok = abs(got - want) <= tol
    if not ok: fails.append(f'{label}: content {want}, recomputed {got:.6g}')
def truth(label, cond):
    global n_checks; n_checks += 1
    if not cond: fails.append(label)

pi, e, ln, sqrt, exp = math.pi, math.e, math.log, math.sqrt, math.exp
x, y, z, u, v, r, t = sp.symbols('x y z u v r t', real=True)
I2 = lambda f, a, b, c, d: float(sp.integrate(sp.integrate(f, a), b)) if False else None

def wrongs(w): return {k['id']: k.get('value') for k in w.get('wrong', [])}
def screens(doc): return doc['screens']

# ---------------------------------------------------------------- l13
d = load('l13-volume'); s = screens(d)
chk('l13 s0 key', 1.25+3.75+.75+2.25+.25+.75, s[0]['widget']['answer'])
w = wrongs(s[0]['widget']); chk('l13 s0 tallest', 6*3.75, w['tallest']); chk('l13 s0 mean', 9/6, w['mean'])
vol = float(sp.integrate(x*y, (x, 0, 2), (y, 0, 3))); chk('l13 s4 key', vol, 9)
w = wrongs(s[4]['widget']); chk('l13 s4 dropped-y', 2*3, w['dropped-y']); chk('l13 s4 x-limits', 4, w['x-limits']); chk('l13 s4 no-half', 2*9, w['no-half'])
chk('l13 s6 key', float(sp.integrate(x*sp.exp(y), (x, 0, 2), (y, 0, sp.log(4)))), s[6]['widget']['answer'])
w = wrongs(s[6]['widget']); chk('l13 s6 added', 2+3, w['added']); chk('l13 s6 no-lower', 2*4, w['no-lower'])
chk('l13 s7 key 15', float(sp.integrate(x+y, (x, 0, 2), (y, 0, 3))), 15)
chk('l13 s7 dropped 10.5', float(sp.integrate(2+y, (y, 0, 3))), 10.5)
chk('l13 s7 y-limits 27', float(sp.integrate(x+y, (x, 0, 3), (y, 0, 3))), 27)
# Finding 1: the "mismatch" distractor of s8 has the same value as the key
# (fix pass: the check hard-coded the old integrand xy, so it could never pass; it now reads the integrand from the question)
o8 = {o['id']: o for o in s[8]['widget']['options']}
truth('[F1] l13 s8 question and key use the integrand xy^2', 'xy^2' in s[8]['question'] and 'xy^2\\,dy\\,dx' in o8['right']['text'])
key8 = float(sp.integrate(x*y**2, (y, 0, 3), (x, 0, 2))); mism = float(sp.integrate(x*y**2, (x, 0, 3), (y, 0, 2)))
truth(f'[F1] l13 s8 distractor "mismatch" must not equal the key {key8} (it is {mism})', abs(mism - key8) > 1e-9 and 'xy^2\\,dx\\,dy' in o8['mismatch']['text'])
chk('[F1] l13 s8 key 18 quoted', key8, 18); chk('[F1] l13 s8 mismatch 12 quoted', mism, 12)
chk('[F1] l13 s8 sum 11 quoted', float(sp.integrate(x, (x, 0, 2)) + sp.integrate(y**2, (y, 0, 3))), 11)
chk('l13 s10 key', vol/6, s[10]['widget']['answer']); chk('l13 s10 added', 1+1.5, wrongs(s[10]['widget'])['added'])
q = d['quiz']
chk('l13 q0', float(sp.integrate(x+y, (x, 0, 2), (y, 0, 1))), q[0]['widget']['answer'])
chk('l13 q0 dropped', float(sp.integrate(2+y, (y, 0, 1))), wrongs(q[0]['widget'])['dropped'])
truth('l13 q1 52x', sp.simplify(sp.integrate(6*x*y**2, (y, 1, 3)) - 52*x) == 0)
truth('l13 q1 no-third 156x', sp.simplify(6*x*(27-1) - 156*x) == 0)
chk('l13 q2', float(sp.integrate(x*sp.sin(y), (x, 0, 1), (y, 0, sp.pi))), 1)

# ---------------------------------------------------------------- l14
d = load('l14-other-regions'); s = screens(d)
A = float(sp.integrate(1, (y, x**2, x), (x, 0, 1))); chk('l14 s3 key', A, s[3]['widget']['answer'])
chk('l14 s4 key', float(sp.integrate(x, (y, x**2, x), (x, 0, 1))), s[4]['widget']['answer'])
chk('l14 s4 mean x', (1/12)/(1/6), 0.5)
chk('l14 s5 key order', float(sp.integrate(1, (x, y, sp.sqrt(y)), (y, 0, 1))), 1/6)
# Finding 2: the "square" distractor of s5 has the same value as the key
# (fix pass: the check hard-coded the old option; it now reads which option the screen carries)
o5 = {o['id']: o for o in s[5]['widget']['options']}
truth('[F2] l14 s5 the mirror-image option "square" is gone', 'square' not in o5)
sq = float(sp.integrate(1, (x, y, 1), (y, 0, 1)))
truth(f'[F2] l14 s5 distractor "to-edge" must not equal the area 1/6 (it is {sq:.4f})', 'to-edge' in o5 and '{y}^{1}' in o5['to-edge']['text'] and abs(sq - 1/6) > 1e-9)
chk('[F2] l14 s5 to-edge value 1/2 quoted', sq, .5)
chk('l14 s6 key 1/24', float(sp.integrate(x*y, (y, x**2, x), (x, 0, 1))), 1/24)
chk('l14 s6 square 1/4', float(sp.integrate(x*y, (y, 0, 1), (x, 0, 1))), 0.25)
chk('l14 s9 key', 1 - 0.75**2, s[9]['widget']['answer'])
rng = np.random.default_rng(14); a = rng.random((400000, 2))
chk('l14 s9 MC band', float(np.mean(np.abs(a[:, 0]-a[:, 1]) <= 0.25)), 0.4375, 4e-3)
q = d['quiz']
chk('l14 q0', float(sp.integrate(1, (y, x**3, x), (x, 0, 1))), q[0]['widget']['answer'])
chk('l14 q2', float(sp.integrate(y, (y, x**2, x), (x, 0, 1))), q[2]['widget']['answer'])
chk('l14 q3 MC', float(np.mean(a[:, 1] < a[:, 0]**2)), 1/3, 4e-3)

# ---------------------------------------------------------------- l15
d = load('l15-polar'); s = screens(d)
cell = lambda R: 0.5*((R+.15)**2-(R-.15)**2)*math.radians(15)
chk('l15 s0 ratio', cell(2)/cell(.5), 4); chk('l15 s0 areas', cell(.5), 0.0393); chk('l15 s0 areas', cell(2), 0.1571)
chk('l15 s3 key', pi*(1-exp(-1)), s[3]['widget']['answer'])
num, _ = integrate.dblquad(lambda yy, xx: exp(-(xx*xx+yy*yy)), -1, 1, lambda xx: -sqrt(1-xx*xx), lambda xx: sqrt(1-xx*xx))
chk('l15 s3 numeric quadrature', num, 1.9859)
w = wrongs(s[3]['widget']); chk('l15 s3 no-half', 2*pi*(1-exp(-1)), w['no-half']); chk('l15 s3 no-theta', .5*(1-exp(-1)), w['no-theta'])
chk('l15 s4 pi/2', float(sp.integrate(r**3, (r, 0, 1))*2*sp.pi), pi/2); chk('l15 s4 2pi/3', 2*pi/3, 2*pi/3)
near, far = (0.5**2-0.25**2)/2, (1-0.75**2)/2; truth('l15 s4 far over twice near', far/near > 2)
chk('l15 s5 key', 3*pi/4, s[5]['widget']['answer']); w = wrongs(s[5]['widget'])
chk('l15 s5 no-r', pi/2, w['no-r']); chk('l15 s5 full', 3*pi, w['full']); chk('l15 s5 quarter-disc', pi, w['quarter-disc'])
chk('l15 s8 key', exp(-2.25), s[8]['widget']['answer']); w = wrongs(s[8]['widget'])
chk('l15 s8 inside', 1-exp(-2.25), w['inside']); chk('l15 s8 not-squared', exp(-1.5), w['not-squared']); chk('l15 s8 no-half', 2*exp(-2.25), w['no-half'])
g = np.random.default_rng(15).normal(0, sqrt(.5), (400000, 3))
chk('l15 s8 MC breach', float(np.mean(g[:, 0]**2+g[:, 1]**2 > 2.25)), 0.1054, 3e-3)
q = d['quiz']
chk('l15 q0', 1.5*pi, q[0]['widget']['answer']); chk('l15 q0 disc', 9*pi, wrongs(q[0]['widget'])['disc'])
chk('l15 q1', 2*pi*ln(2), q[1]['widget']['answer']); chk('l15 q1 no-r', pi, wrongs(q[1]['widget'])['no-r'])
chk('l15 q3', 1/3, q[3]['widget']['answer'])

# ---------------------------------------------------------------- l16
d = load('l16-bell-curve-area'); s = screens(d)
chk('l16 s0 key', sqrt(pi)/2*special.erf(3), s[0]['widget']['answer'], 1.5e-3)
chk('l16 s0 at-one', sqrt(pi)/2*special.erf(1), wrongs(s[0]['widget'])['at-one'], 1.5e-3)
chk('l16 s1 key', 1.7725**2, s[1]['widget']['answer'])
# Finding 9: s3 explain prints 1.7725^2 as 3.1416
truth('[F9] l16 s3 explain: 1.7725^2 rounds to 3.1418, not the 3.1416 printed', '1.7725^2 \\approx 3.1416' not in s[3]['explain']['text'])
I1 = sqrt(pi)*special.erf(1)
chk('l16 s4 square', I1**2, 2.2310); chk('l16 s4 lower', pi*(1-exp(-1)), 1.9859); chk('l16 s4 upper', pi*(1-exp(-2)), 2.7165)
chk('l16 s7 key', sqrt(2*pi), s[7]['widget']['answer']); chk('l16 s7 divided', sqrt(pi/2), wrongs(s[7]['widget'])['divided'])
chk('l16 s8 c', 1/(2*sqrt(2*pi)), 0.1995)
tot, _ = integrate.quad(lambda xx: exp(-(xx-50)**2/80000)/(200*sqrt(pi)), -5000, 5000)
chk('l16 s9 key', tot, s[9]['widget']['answer'])
q = d['quiz']; chk('l16 q0', sqrt(pi)/2, q[0]['widget']['answer']); chk('l16 q1', sqrt(pi/3), q[1]['widget']['answer'])
w = wrongs(q[1]['widget']); chk('l16 q1 times', sqrt(3*pi), w['times']); chk('l16 q1 over-three', sqrt(pi)/3, w['over-three'])

# ---------------------------------------------------------------- l17
d = load('l17-stretching-the-grid'); s = screens(d)
chk('l17 s1 pieces', 1.5+1+1+1+1+1.5, 7); chk('l17 s1 key', 3*2-1*1, s[1]['widget']['answer'])
J = sp.Matrix([[(u+v)/2, (u-v)/2]]).jacobian([u, v]).T.det(); chk('l17 s2 key', float(J), s[2]['widget']['answer'])
chk('l17 s3 key', float(sp.integrate(u**2/2, (u, -1, 1), (v, -1, 1))), s[3]['widget']['answer'])
w = wrongs(s[3]['widget']); chk('l17 s3 inverse', 2/3*2*2, w['inverse']); chk('l17 s3 nodv', 1/3, w['nodv'])
chk('l17 s3 diamond x^2', float(sp.integrate(x**2*2*(1-sp.Abs(x)), (x, -1, 1))), 1/3)
truth('l17 s4 polar J = r', sp.simplify(sp.Matrix([r*sp.cos(t), r*sp.sin(t)]).jacobian([r, t]).det() - r) == 0)
chk('l17 s5 key', 6*pi, s[5]['widget']['answer'], 0.02); chk('l17 s5 sum', 5*pi, wrongs(s[5]['widget'])['sum'], 0.02)
chk('l17 s6 key', float(sp.integrate(2*sp.Abs(u), (u, -1, 1), (v, -1, 1))), s[6]['widget']['answer'])
chk('l17 s10 key', 1/(2*pi), s[10]['widget']['answer']); chk('l17 s10 inverse', 2/pi, wrongs(s[10]['widget'])['inverse'])
U, V = g[:, 0]+g[:, 1], g[:, 0]-g[:, 1]
chk('l17 s10 MC corr(U,V)', float(np.corrcoef(U, V)[0, 1]), 0, 6e-3); chk('l17 s10 MC var U', float(U.var()), 1, 1e-2)
chk('l17 s10 MC corr(U^2,V^2) (independence, not only zero correlation)', float(np.corrcoef(U*U, V*V)[0, 1]), 0, 6e-3)
q = d['quiz']; chk('l17 q0', abs(2*3-1*1), q[0]['widget']['answer']); chk('l17 q2', 2*pi, q[2]['widget']['answer'], .01)
chk('l17 q2 sum', 4.5*pi, wrongs(q[2]['widget'])['sum'], .01)

# ---------------------------------------------------------------- l18
d = load('l18-three-inputs'); s = screens(d)
chk('l18 s0 key', 1-sqrt(0.04), s[0]['widget']['answer'])
chk('l18 s1 key', float(sp.integrate((1-z)**2/2, (z, 0, 1))), s[1]['widget']['answer'])
chk('l18 s2 key', float(sp.integrate(x*y*z, (x, 0, 1), (y, 0, 2), (z, 0, 3))), s[2]['widget']['answer'])
chk('l18 s3 corner 1/6', float(sp.integrate(1, (z, 0, 1-x-y), (y, 0, 1-x), (x, 0, 1))), 1/6)
chk('l18 s7 wedge 1/3', float(sp.integrate(1, (z, 0, 1-x), (y, 0, 1-x), (x, 0, 1))), 1/3)
# code widget: the solution under CPython's Mersenne Twister (the generator Pyodide uses)
ns = {}; exec(s[4]['widget']['solution'], ns); mc = ns['mc_volume']
for tcase in s[4]['widget']['tests']:
    got = eval(tcase['call'], {'mc_volume': mc}); want = float(tcase['expect'])
    tol = tcase.get('tol', {}).get('abs', 1e-9); chk('l18 s4 test ' + tcase['call'], got, want, tol)
ns2 = {}; exec(s[4]['widget']['starter'], ns2)
truth('l18 s4 starter fails test 1', abs(ns2['mc_volume'](10, 1) - 0.2) > 1e-9)
def w_order(n, seed):  # draws z, y, x: same count, the sum is symmetric
    rg = random.Random(seed); return sum(1 for _ in range(n) if (lambda c, b, a: a+b+c <= 1)(rg.random(), rg.random(), rg.random()))/n
def w_strict(n, seed):
    rg = random.Random(seed); return sum(1 for _ in range(n) if rg.random()+rg.random()+rg.random() < 1)/n
def w_uniform(n, seed):
    rg = random.Random(seed); return sum(1 for _ in range(n) if rg.uniform(0, 1)+rg.uniform(0, 1)+rg.uniform(0, 1) <= 1)/n
def w_two(n, seed):  # wrong program: forgets z
    rg = random.Random(seed); c = 0
    for _ in range(n):
        a, b, _c = rg.random(), rg.random(), rg.random(); c += a+b <= 1
    return c/n
def w_count(n, seed):  # wrong program: returns the count
    return w_strict(n, seed)*n
def w_reseed(n, seed):  # wrong program: three generators with the same seed, so x = y = z
    r1, r2, r3 = random.Random(seed), random.Random(seed), random.Random(seed)
    return sum(1 for _ in range(n) if r1.random()+r2.random()+r3.random() <= 1)/n
def passes(f):
    out = []
    for tcase in s[4]['widget']['tests']:
        a_ = tcase['call'][len('mc_volume('):-1].split(','); got = f(int(a_[0]), int(a_[1]))
        out.append(abs(got-float(tcase['expect'])) <= tcase.get('tol', {}).get('abs', 1e-9) + 1e-9*abs(float(tcase['expect'])))
    return out
truth('l18 s4 correct alternatives pass (any draw order, strict <, uniform(0,1))', all(passes(w_order)) and all(passes(w_strict)) and all(passes(w_uniform)))
for nm, f in (('forgets z', w_two), ('returns count', w_count), ('same seed thrice', w_reseed)):
    truth(f'l18 s4 wrong program "{nm}" fails a hidden test', not all(passes(f)))
pts = s[4]['canvas']['params']['points']
truth('l18 s4 scatter: every "inside" point has x + y <= 1', all(p[0]+p[1] <= 1 for p in pts if p[2] == 'inside'))
n_in = sum(p[2] == 'inside' for p in pts); truth(f'l18 s4 scatter: inside count {n_in} of 300 is within 3 sd of 50', abs(n_in-50) <= 3*sqrt(300/6*5/6))
chk('l18 s4 se', sqrt(1/6*5/6/200000), 0.0008, 5e-5); chk('l18 s4 3.6 se', 0.003/sqrt(1/6*5/6/200000), 3.6, 0.05)
chk('l18 s5 key', 4.5*pi, s[5]['widget']['answer'], .01); w = wrongs(s[5]['widget'])
chk('l18 s5 nor', 9*pi, w['nor'], .01); chk('l18 s5 notheta', 2.25, w['notheta'], .01)
chk('l18 s6 key', 4*pi/3, s[6]['widget']['answer']); w = wrongs(s[6]['widget'])
chk('l18 s6 nosin', 2*pi*pi/3, w['nosin']); chk('l18 s6 norho', 4*pi, w['norho']); chk('l18 s6 bare', 2*pi*pi, w['bare'])
chk('l18 s9 pi^1.5', pi**1.5, 5.5683); chk('l18 s9 by parts', integrate.quad(lambda p: p*p*exp(-p*p), 0, 50)[0], sqrt(pi)/4)
P3 = special.erf(1.5) - 3/sqrt(pi)*exp(-2.25)
chk('l18 s11 key', 1-P3, s[11]['widget']['answer']); chk('l18 s11 erf', special.erf(1.5), 0.9661); chk('l18 s11 0.1784', 3/sqrt(pi)*exp(-2.25), 0.1784)
chk('l18 s11 MC three desks', float(np.mean((g**2).sum(1) > 2.25)), 0.2123, 3e-3)
# Finding 5: uncorrelated N(0, 1/2) marginals without independence give a different breach chance
gx = g[:, 0]; sgn = np.where(np.abs(gx) < 1.5382/sqrt(2), 1.0, -1.0)  # Y = X inside a band, -X outside: N(0, 1/2) marginal, corr about 0
gy = sgn*gx
truth('[F5 support] uncorrelated normal marginals: construction has |corr| < 0.02', abs(float(np.corrcoef(gx, gy)[0, 1])) < 0.02)
chk('[F5 support] gy is N(0, 1/2): variance', float(gy.var()), .5, 5e-3)
truth('[F5 support] and its breach chance (about 0.134) differs from e^-2.25 = 0.105 by more than 0.02', abs(float(np.mean(gx**2+gy**2 > 2.25)) - exp(-2.25)) > 0.02)
q = d['quiz']
chk('l18 q0', 2*.5*9, q[0]['widget']['answer']); chk('l18 q1', 2*float(sp.integrate(x, (x, 0, sp.Rational(1, 2)))), q[1]['widget']['answer'])
chk('l18 q2', 32*pi/3, q[2]['widget']['answer'], .01); chk('l18 q2 r2', 4/3*2*2*pi, wrongs(q[2]['widget'])['r2'], .01)
chk('l18 q3', float(sp.integrate(1, (z, 0, y), (y, 0, x), (x, 0, 1))), q[3]['widget']['answer'])
# Finding 10: the mistake named for 0.5 ("stopped after the inner integral") gives y, not 0.5
truth('[F10] l18 quiz[3] byKey.half names a mistake that gives 0.5', 'stopped after the inner integral' not in q[3]['feedback']['byKey']['half'])

# ---------------------------------------------------------------- l19
d = load('l19-many-constraints'); s = screens(d)
chk('l19 s0 start', 9+0+(11/3)**2, wrongs(s[0]['widget'])['start'], .01)
lam = sp.symbols('lam mu'); L, M = lam
sol = sp.solve([2*x-L, 2*y-2*L, 2*z-3*L, x+2*y+3*z-14], [x, y, z, L], dict=True)[0]
chk('l19 s1 lambda', float(sol[L]), s[1]['widget']['answer']); chk('l19 s0 key', float(sol[x]**2+sol[y]**2+sol[z]**2), 14)
sol = sp.solve([2*x-L-M, 2*y-L-2*M, 2*z-L-3*M, x+y+z-3, x+2*y+3*z-4], [x, y, z, L, M], dict=True)[0]
chk('l19 s2 key', float(sol[x]**2+sol[y]**2+sol[z]**2), s[2]['widget']['answer']); chk('l19 s2 lambda', float(sol[L]), 6); chk('l19 s2 mu', float(sol[M]), -2)
chk('l19 s2 h-only', 16/14, wrongs(s[2]['widget'])['h-only'])
sig2 = np.array([.04, .09, .16]); m = np.array([.05, .08, .11]); inv = 1/sig2
wmv = inv/inv.sum()
for i, rrow in enumerate(s[4]['widget']['rows'][:3]): chk(f'l19 s4 w{i}', wmv[i], rrow[3]['answer'])
chk('l19 s4 var', 1/inv.sum(), s[4]['widget']['rows'][3][3]['answer'], 2e-4); chk('l19 s4 vol', sqrt(1/inv.sum()), .1536, 1e-4)
def frontier(target):
    K = np.zeros((5, 5)); K[:3, :3] = np.diag(2*sig2); K[:3, 3] = -1; K[:3, 4] = -m; K[3, :3] = 1; K[4, :3] = m
    solv = np.linalg.solve(K, np.array([0, 0, 0, 1, target])); return solv[:3], solv[3], solv[4]
w8, l8, m8 = frontier(.08)
chk('l19 s6 key w2', w8[1], s[6]['widget']['answer']); chk('l19 s6 lambda', l8, -0.03857, 1e-5); chk('l19 s6 mu', m8, 1.2857, 1e-4)
chk('l19 s6 var', float(sig2@w8**2), 9/280, 1e-6); chk('l19 s6 vol', sqrt(float(sig2@w8**2)), .1793, 1e-4)
chk('l19 s6 hint 21.18', (1/(2*sig2)).sum(), 21.18, 1e-2); chk('l19 s6 hint 1.413', (m/(2*sig2)).sum(), 1.413, 1e-3); chk('l19 s6 hint 0.1046', (m*m/(2*sig2)).sum(), .1046, 1e-4)
chk('l19 s7 key', float(wmv@m), s[7]['widget']['answer'])
# brute-force check that the Lagrange point is the constrained minimum
rg = np.random.default_rng(19); best = 1
for _ in range(20000):
    a_ = rg.normal(0, .3); wt = w8 + a_*np.array([1, -2, 1])  # direction that keeps both constraints
    best = min(best, float(sig2@wt**2))
truth('l19 s6 no feasible portfolio beats 9/280', best >= 9/280 - 1e-12)
var = lambda tgt: float(sig2@frontier(tgt)[0]**2)
chk('l19 s10 key', m8*.002, s[10]['widget']['answer'], 3e-4); chk('l19 s10 exact rise', var(.082)-var(.08), .00277, 1e-5)
chk('l19 s10 mu is d var / d target', (var(.0801)-var(.0799))/.0002, m8, 1e-3)
for tg, vv in ((.06, 16.06), (.07, 15.53), (.08, 17.93), (.09, 22.33)): chk(f'l19 s10 frontier {tg}', 100*sqrt(var(tg)), vv, 6e-3)
# Finding 6: the curve drawn as "the efficient frontier" has a dominated branch
truth('[F6 support] 6% target has more risk and less return than 7% (dominated, so not efficient)', var(.06) > var(.07))
q = d['quiz']; chk('l19 q0', 12, q[0]['widget']['answer']); chk('l19 q2', 100/150, q[2]['widget']['answer']); chk('l19 q3 exact', 6.3**2/3-12, 1.23, 1e-2)

# ---------------------------------------------------------------- l20
d = load('l20-edges-count'); s = screens(d)
f = lambda a, b: a*a+b*b-2*a
chk('l20 s0 G', f(-1.414, 1.414), 6.83, 1e-2); chk('l20 s0 B', f(-2, 0), 8); chk('l20 s1 key', f(1, 0), -1)
th = np.linspace(0, 2*pi, 20001); chk('l20 s2 edge max', float(f(2*np.cos(th), 2*np.sin(th)).max()), 8)
# Finding 11: the mistake named for 2 (dropped sign or square) does not give 2
truth('[F11] l20 s1 byKey.two names a mistake that gives 2', 'sign or the square' not in s[1]['feedback']['byKey']['two'])
f4 = lambda a, b: a*a+b*b-2*a-2*b
for rrow, p in zip(s[4]['widget']['rows'], [(1, 1), (1, 0), (0, 1), (1.5, 1.5), (0, 0), (3, 0), (0, 3)]): chk('l20 s4 ' + str(p), f4(*p), rrow[2]['answer'])
S = lambda a, b: 2*a+b-(a*a+b*b+a*b)
gg = np.linspace(0, .6, 601); AA, BB = np.meshgrid(gg, gg); chk('l20 s5 key (grid search)', float(S(AA, BB).max()), s[5]['widget']['answer'], 1e-5)
w = wrongs(s[5]['widget']); chk('l20 s5 peak', S(1, 0), w['peak']); chk('l20 s5 corner', S(.6, 0), w['corner']); chk('l20 s5 far', S(.6, .6), w['far'])
# Finding 7: "The other edges peak at corners" is false on the edge w1 = 0
edge0 = S(0*gg, gg); i0 = int(edge0.argmax())
truth(f'[F7] l20 s5 explain: every other edge peaks at a corner (edge w1 = 0 peaks at w2 = {gg[i0]:.2f} with S = {edge0[i0]:.2f})',
      not ('other edges peak at corners' in s[5]['explain']['text'] and 0 < i0 < 600))
f6 = lambda a, b: (a-1)**2+(b-1)**2
truth('l20 s6 values', [f6(1, 0), f6(0, 1), f6(3, 1), f6(1, 3)] == [1, 1, 4, 4] and [f6(0, 0), f6(3, 0), f6(0, 3), f6(3, 3)] == [2, 5, 5, 8])
w10 = frontier(.10)[0]
for a_, b_ in zip(w10, (-.0833, .5, .5833)): chk('l20 s10 free weights', a_, b_, 1e-4)
chk('l20 s10 free vol', 100*sqrt(float(sig2@w10**2)), 27.79, 6e-3)
wl = np.array([0, 1/3, 2/3]); chk('l20 s10 key', 100*sqrt(float(sig2@wl**2)), s[10]['widget']['answer'], 6e-3)
# long-only optimum by search over the feasible segment w = (a, 1/3 - 2a, 2/3 + a), 0 <= a <= 1/6
aa = np.linspace(0, 1/6, 2001); vv = .04*aa**2+.09*(1/3-2*aa)**2+.16*(2/3+aa)**2
truth('l20 s10 long-only optimum is at w1 = 0', int(vv.argmin()) == 0)
chk('l20 s10 half', 100*sqrt(.09*.25+.16*.25), wrongs(s[10]['widget'])['half'], .02)
q = d['quiz']; chk('l20 q0', sqrt(2)*sqrt(2), q[0]['widget']['answer'])

# ---------------------------------------------------------------- review-4
it = {i['id']: i for i in load('review-4')['items']}
chk('r4 rect', float(sp.integrate(2*x+y, (y, 0, 3), (x, 1, 2))), it['r-rect-linear']['widget']['answer'])
chk('r4 rect dropped', float(sp.integrate(2*x+sp.Rational(9, 2), (x, 1, 2))), wrongs(it['r-rect-linear']['widget'])['dropped'])
chk('r4 exp', (e-1)**2, it['r-exp-product']['widget']['answer']); chk('r4 exp corners', e*e-1, wrongs(it['r-exp-product']['widget'])['corners'])
chk('r4 swap f=1 both orders', float(sp.integrate(1, (x, y/2, sp.sqrt(y)), (y, 0, 4))), 4/3)
chk('r4 fill', .5+.5*ln(2), it['r-fill-product']['widget']['answer']); chk('r4 fill MC', float(np.mean(a[:, 0]*a[:, 1] <= .5)), .8466, 4e-3)
chk('r4 polar', 16*pi/3, it['r-polar-r']['widget']['answer']); chk('r4 polar no-r', 4*pi, wrongs(it['r-polar-r']['widget'])['no-r'])
chk('r4 quarter', float(sp.integrate(x*y, (y, 0, sp.sqrt(4-x**2)), (x, 0, 2))), it['r-quarter-xy']['widget']['answer'])
chk('r4 quarter no-r', 8/3*.5, wrongs(it['r-quarter-xy']['widget'])['no-r'])
chk('r4 two bells', pi/2, it['r-two-bells']['widget']['answer'])

# ---------------------------------------------------------------- review-5
it = {i['id']: i for i in load('review-5')['items']}
chk('r5 jac', abs(1*-1-2*3), it['r-jacobian']['widget']['answer'])
chk('r5 box', float(sp.integrate(x+y+z, (x, 0, 1), (y, 0, 1), (z, 0, 2))), it['r-box-sum']['widget']['answer'])
s2 = np.array([.01, .04, .04]); chk('r5 var', 1/(1/s2).sum(), it['r-two-constraints-var']['widget']['answer'], 2e-5)
# Finding 3: the "equal" slip value
# (fix pass: the "equal" entry is removed, so the check now asserts that equal weights give the "single" value and no separate entry remains)
w3 = wrongs(it['r-two-constraints-var']['widget'])
truth('[F3] r5 r-two-constraints-var: no "equal" slip, and equal weights give the "single" value 0.01', 'equal' not in w3 and abs(float(s2.sum()/9) - w3['single']) < 2e-5 and 'equal weights' in it['r-two-constraints-var']['feedback']['byKey']['single'])
chk('r5 diamond', .5*(2/3)**2, it['r-diamond-product']['widget']['answer'])
# Finding 4: the "inverse" slip value
chk('[F4] r5 r-diamond-product wrong "inverse": factor 2 in place of 1/2', 2*(2/3)**2, wrongs(it['r-diamond-product']['widget'])['inverse'])
chk('r5 ball', 4*pi/4, it['r-ball-distance']['widget']['answer'], 1e-3); chk('r5 ball mean', pi/(4*pi/3), .75)
sol = sp.solve([2*x-L, 2*y-L-M, 2*z-M, x+y-3, y+z-3], [x, y, z, L, M], dict=True)[0]
chk('r5 two constraints', float(sol[x]**2+sol[y]**2+sol[z]**2), it['r-two-constraints']['widget']['answer'])
rs = np.array([0, .5, .5833]); rs = rs/rs.sum(); chk('r5 rescale weights', rs[1], .462, 1e-3); chk('r5 rescale return', float(rs@m), .096, 5e-4)

# ---------------------------------------------------------------- homework-4
it = {i['id']: i for i in load('homework-4')['items']}
truth('h4 inner', sp.simplify(sp.integrate(x+y, (y, 0, x)) - sp.Rational(3, 2)*x**2) == 0)
chk('h4 triangle', float(sp.integrate(x*y, (y, 0, x), (x, 0, 2))), it['h-triangle-xy']['widget']['answer'])
chk('h4 reverse', (e-1)/2, it['h-reverse-order']['widget']['answer'])
chk('h4 reverse quadrature', integrate.dblquad(lambda yy, xx: exp(yy*yy), 0, 1, lambda xx: xx, lambda xx: 1)[0], .8591)
chk('h4 reverse kept', integrate.quad(lambda yy: exp(yy*yy), 0, 1)[0], wrongs(it['h-reverse-order']['widget'])['kept'])
chk('h4 spread', float(sp.integrate(x-y-5, (y, 100, x-5), (x, 105, 110)))/50, it['h-spread-call']['widget']['answer'])
tri = 100+10*np.sort(np.random.default_rng(4).random((400000, 2)), axis=1)
chk('h4 spread MC', float(np.maximum(tri[:, 1]-tri[:, 0]-5, 0).mean()), .4167, 6e-3)
chk('h4 polar moment', 2*pi*integrate.quad(lambda p: p**3*exp(-p*p), 0, 50)[0], it['h-polar-moment']['widget']['answer'])
chk('h4 polar moment no-r', 2*pi*sqrt(pi)/4, wrongs(it['h-polar-moment']['widget'])['no-r'])
chk('h4 const', 1/(3*sqrt(2*pi)), it['h-normal-const']['widget']['answer']); chk('h4 const variance', 1/(9*sqrt(2*pi)), wrongs(it['h-normal-const']['widget'])['variance'])
chk('h4 E[X^2]', integrate.quad(lambda xx: xx*xx*exp(-xx*xx/2)/sqrt(2*pi), -50, 50)[0], 1)
chk('h4 arrivals', 11/36, it['h-arrivals-10s']['widget']['answer']); chk('h4 arrivals MC', float(np.mean(np.abs(a[:, 0]-a[:, 1]) <= 1/6)), .3056, 4e-3)

# ---------------------------------------------------------------- homework-5
it = {i['id']: i for i in load('homework-5')['items']}
chk('h5 parallelogram', float(sp.integrate(3*(u+v)*3, (u, 0, 1), (v, 0, 1))), it['h-parallelogram']['widget']['answer'])
truth('h5 hyperbolas d(u,v)/d(x,y) = 2v', sp.simplify(sp.Matrix([x*y, y/x]).jacobian([x, y]).det() - 2*y/x) == 0)
chk('h5 hyperbolas', 1.5*ln(2), it['h-hyperbolas']['widget']['answer'])
hb = np.random.default_rng(55).random((4000000, 2))*[1.6, 2.1]+[.5, .9]; pr = hb[:, 0]*hb[:, 1]
ar = 1.6*2.1*float(np.mean((pr >= 1) & (pr <= 4) & (hb[:, 1] >= hb[:, 0]) & (hb[:, 1] <= 2*hb[:, 0])))
chk('h5 hyperbolas area by Monte Carlo in x, y', ar, 1.0397, 4e-3)
chk('h5 paraboloid', 8*pi, it['h-paraboloid']['widget']['answer'], 1e-3); chk('h5 paraboloid nor', 32*pi/3, wrongs(it['h-paraboloid']['widget'])['nor'], 1e-3)
chk('h5 ball', 4*pi/5, it['h-ball-moment']['widget']['answer'], 1e-3); chk('h5 ball nosin', 2*pi*pi/5, wrongs(it['h-ball-moment']['widget'])['nosin'], 1e-3)
chk('h5 max product', 4*2*4/3, it['h-max-product']['widget']['answer'], .01)
rg = np.random.default_rng(5); best = 0
for _ in range(200000):
    b_, c_ = rg.uniform(0, 6), rg.uniform(0, 4); a_ = 12-2*b_-3*c_
    if a_ > 0: best = max(best, a_*b_*c_)
truth('h5 max product: random search does not beat 32/3 and gets close', 10.5 < best <= 32/3 + 1e-9)
sol = sp.solve([2*x-L, 2*y-M, 2*z-L-M, x+z-4, y+z-5], [x, y, z, L, M], dict=True)[0]
chk('h5 line', float(sol[x]**2+sol[y]**2+sol[z]**2), it['h-line-closest']['widget']['answer']); chk('h5 line mu', float(sol[M]), 4)
ft = lambda a_, b_: 6*a_+6*b_-a_*a_-b_*b_-a_*b_
gg = np.linspace(0, 3, 601); AA, BB = np.meshgrid(gg, gg); FF = np.where(AA+BB <= 3+1e-12, ft(AA, BB), -1e9)
chk('h5 triangle max (grid search)', float(FF.max()), it['h-triangle']['widget']['answer'], 1e-4)
w9, l9, m9 = frontier(.09)
for a_, b_ in zip(w9, (5/42, 3/7, 19/42)): chk('h5 long w', a_, b_, 1e-9)
chk('h5 long lambda', l9, -13/126, 1e-9); chk('h5 long mu', m9, 142/63, 1e-9); chk('h5 long var', float(sig2@w9**2), 157/3150, 1e-9)
wc = np.array([7/60, 13/30, .45]); chk('h5 cap budget', wc.sum(), 1, 1e-12); chk('h5 cap return', float(wc@m), .09, 1e-12)
chk('h5 cap cost', float(sig2@wc**2)-157/3150, .000003, 5e-7)

# ---------------------------------------------------------------- problems-4
P = {i['id']: i['parts'] for i in load('problems-4')['items']}
p = P['p-weighted-rectangle']; tot = float(sp.integrate(x*y**2, (x, 0, 1), (y, 0, 2)))
chk('p4 c', 1/tot, p[1]['widget']['answer']); w = wrongs(p[1]['widget']); chk('p4 c no-third', 1/4, w['no-third']); chk('p4 c carried', 3/8, w['carried'])
truth('p4 inner 2x^4', sp.simplify(sp.integrate(sp.Rational(3, 4)*x*y**2, (y, 0, 2*x)) - 2*x**4) == 0)
chk('p4 P', .4, p[3]['widget']['answer']); chk('p4 P carried', 32/45, wrongs(p[3]['widget'])['carried'])
p = P['p-corner-sprinkler']; chk('p4 inner', float(sp.integrate(9*r-r**3, (r, 0, 3))), p[2]['widget']['answer'])
chk('p4 litres', 81*pi/8, p[3]['widget']['answer'], 5e-3); chk('p4 full-turn', 81*pi/2, wrongs(p[3]['widget'])['full-turn'], 5e-3)
a_half = sqrt(9-9/sqrt(2)); chk('p4 half radius', a_half, p[4]['widget']['answer'], 5e-3)
chk('p4 half check', (81-(9-a_half**2)**2)/4, 10.125, 1e-9); chk('p4 half-area', 3/sqrt(2), wrongs(p[4]['widget'])['half-area'], 5e-3)
p = P['p-drone-landing']; chk('p4 drone 1', sqrt(32*pi), p[0]['widget']['answer'], 5e-5)
w = wrongs(p[0]['widget']); chk('p4 drone inverted', sqrt(pi)/(4*sqrt(2)), w['inverted'], 5e-5); chk('p4 drone sigma-root32', sqrt(32)*sqrt(2*pi), w['sigma-root32'], 5e-5)
chk('p4 drone within 6', 1-exp(-36/32), p[3]['widget']['answer'], 5e-5); w = wrongs(p[3]['widget'])
chk('p4 drone r-not-squared', 1-exp(-6/32), w['r-not-squared'], 5e-5); chk('p4 drone no-2pi', (1-exp(-36/32))/(2*pi), w['no-2pi'], 5e-5); chk('p4 drone outside', exp(-36/32), w['outside'], 5e-5)
dr = np.random.default_rng(6).normal(0, 4, (400000, 2)); chk('p4 drone MC', float(np.mean((dr**2).sum(1) <= 36)), .6753, 3e-3)
chk('p4 drone 90%', sqrt(32*ln(10)), p[4]['widget']['answer'], 5e-3); chk('p4 drone tail-swap', sqrt(32*ln(1/.9)), wrongs(p[4]['widget'])['tail-swap'], 5e-3)

# ---------------------------------------------------------------- problems-5
P = {i['id']: i['parts'] for i in load('problems-5')['items']}
p = P['p-three-strategies']; G = lambda a_, b_, c_: 3*a_+2*b_+c_-(a_*a_+b_*b_+c_*c_)
chk('p5 lambda', 4/3, p[0]['widget']['answer'], 5e-5); chk('p5 z', -1/6, p[1]['widget']['answer'], 5e-5)
chk('p5 edge x', .75, p[3]['widget']['answer']); chk('p5 G', G(.75, .25, 0), p[4]['widget']['answer'])
w = wrongs(p[4]['widget']); chk('p5 G infeasible', G(5/6, 1/3, -1/6), w['infeasible']); chk('p5 G clipped', G(5/6, 1/3, 0), w['clipped'])
gg = np.linspace(0, 1, 801); AA, BB = np.meshgrid(gg, gg); CC = 1-AA-BB
chk('p5 G grid search on the simplex', float(np.where(CC >= -1e-12, G(AA, BB, CC), -9).max()), 2.125, 1e-5)
chk('p5 edge x=0 best', float(G(0*gg, gg, 1-gg).max()), 1.125, 1e-5); chk('p5 edge y=0 best', float(G(gg, 0*gg, 1-gg).max()), 2, 1e-9)
p = P['p-dome-tent']; h = 2-2*r**2
chk('p5 tent volume', float(sp.integrate(h*2*r, (r, 0, 1))*2*sp.pi), 2*pi); chk('p5 tent z', float(sp.integrate(h**2/2*2*r, (r, 0, 1))*2*sp.pi), 4*pi/3)
chk('p5 tent mean', 2/3, p[4]['widget']['answer'], 5e-5)
p = P['p-triangle-field']; tot = float(sp.integrate(x*y**2, (y, 0, 2-x/2), (x, 0, 4)))
chk('p5 field total (direct, no change of variables)', tot, p[1]['widget']['answer'], 5e-5); chk('p5 field mean', tot/4, p[2]['widget']['answer'], 5e-5)
yy = np.linspace(0, 2, 200001); chk('p5 field max', float(((4-2*yy)*yy**2).max()), p[3]['widget']['answer'], 5e-5)
chk('p5 field share', (tot/4)/(64/27), p[4]['widget']['answer'])

print(f'{n_checks} checks, {len(fails)} failing')
for f_ in fails: print('FAIL', f_)
sys.exit(1 if fails else 0)
