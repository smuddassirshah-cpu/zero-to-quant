#!/usr/bin/env python3
"""Concept audit, limits levels 4 and 5, round 3 (blind).

Recomputes every graded key, every numeric wrong[] slip from the mistake its feedback line names, every printed
figure, and simulates every empirical claim. Exits 0 when the content is correct. A check that fails because the
content is wrong stays failing and is a finding; checks listed in FINDING_CHECKS record a finding without failing
the run only where the audit classes the item imprecise (true under a reading the item does not state).

Run: <venv>/bin/python docs/reports/limits-L4-5-concepts-r3.py
"""
import json, math, os, sys, itertools
import numpy as np
from scipy import optimize, stats

HERE = os.path.dirname(os.path.abspath(__file__))
C = os.path.join(HERE, '..', '..', 'app', 'content', 'courses', 'limits')
def L(name):
    if name not in _CACHE:
        with open(os.path.join(C, name + '.json'), encoding='utf-8') as f:
            _CACHE[name] = json.load(f)
    return _CACHE[name]

fails, n_checks, notes = [], 0, []
COVERED = set()
_CACHE = {}
def chk(label, got, want, tol=1e-9):
    global n_checks
    n_checks += 1
    ok = (got == want) if isinstance(want, (str, bool, list, tuple)) else abs(got - want) <= tol
    if not ok:
        fails.append(f'{label}: computed {got!r}, content {want!r} (tol {tol})')
def true(label, cond):
    global n_checks
    n_checks += 1
    if not cond:
        fails.append(f'{label}: false')
def note(s):
    notes.append(s)

def W(widget):
    return {w['id']: w for w in widget.get('wrong', [])}
def key(label, widget, value, extra=0.0):
    """the stored answer equals the recomputed value, inside the widget's own tolerance"""
    tol = widget.get('tol', {}).get('abs', 0) if isinstance(widget.get('tol'), dict) else widget.get('tol', 0)
    chk(label + ' key', value, widget['answer'], tol + extra + 1e-9)
def slip(label, widget, wid, value):
    """the wrong[] value equals the value the named mistake gives, inside that entry's own tolerance"""
    w = W(widget)[wid]
    COVERED.add((id(widget), wid))
    chk(f'{label} slip {wid}', value, w['value'], w.get('tol', {}).get('abs', 0) + 1e-9)
def distinct(label, widget):
    """no wrong[] band overlaps the answer band"""
    tol = widget.get('tol', {}).get('abs', 0)
    for w in widget.get('wrong', []):
        if 'value' in w:
            true(f'{label} wrong {w["id"]} band clear of answer',
                 abs(w['value'] - widget['answer']) > tol + w.get('tol', {}).get('abs', 0))

e, pi, ln, exp, sqrt = math.e, math.pi, math.log, math.exp, math.sqrt
rng = np.random.default_rng(20261201)

# ----------------------------------------------------------------------------------------------- l13
d = L('l13-peaks-and-troughs'); S = d['screens']; Q = d['quiz']
f = lambda x: x**3 - 3*x; fp = lambda x: 3*x*x - 3
chk('l13 S0 hint slope -1.5', fp(-1.5), 3.75); chk('l13 S0 hint slope -0.5', fp(-0.5), -2.25)
chk('l13 S1 slopes A,C,E', [fp(-2), fp(0), fp(2)], [9, -3, 9])
true('l13 S1 answer B,D flat', fp(-1) == 0 and fp(1) == 0 and S[1]['widget']['answer'] == ['B', 'D'])
g = lambda x: x**3 - 6*x*x + 9*x + 1; gp = lambda x: 3*x*x - 12*x + 9; gpp = lambda x: 6*x - 12
r = S[2]['widget']['rows']
chk('l13 S2 table', [r[0][1]['answer'], r[0][2]['answer'], r[1][1]['answer'], r[1][2]['answer']], [1, g(1), 3, g(3)])
true('l13 S2 stationary', gp(1) == 0 and gp(3) == 0)
chk('l13 S3 slopes', [gp(0.5), gp(1.5)], [3.75, -2.25])
chk('l13 S4 g\'\'(3), g\'\'(1)', [gpp(3), gpp(1)], [6, -6])
key('l13 S6', S[6]['widget'], max(g(0), g(1), g(3), g(5)))
slip('l13 S6', S[6]['widget'], 'local-max', g(1)); slip('l13 S6', S[6]['widget'], 'smallest', min(g(0), g(3)))
true('l13 S6 smallest at 0 and 3', g(0) == 1 and g(3) == 1)
xs = np.linspace(0, 5, 50001); true('l13 S6 dense max', abs(g(xs).max() - 21) < 1e-9)
V = lambda w: 0.04*w*w + 0.09*(1-w)**2; Vp = lambda w: 0.26*w - 0.18
w9 = S[9]['widget']
key('l13 S9', w9, 9/13); slip('l13 S9', w9, 'inverse-vol', (1/0.2)/(1/0.2 + 1/0.3)); slip('l13 S9', w9, 'all-a', 1); slip('l13 S9', w9, 'equal', 0.5)
chk('l13 S9 slope at 1', Vp(1), 0.08); chk('l13 S9 V(0.5)', V(0.5), 0.0325); chk('l13 S9 slope at 0.5', Vp(0.5), -0.05)
chk('l13 S9 min variance', V(9/13), 0.0277, 5e-5); chk('l13 S9 vol', sqrt(V(9/13)), 0.166, 5e-4)
chk('l13 S9 inverse variance weight', (1/0.04)/(1/0.04 + 1/0.09), 0.09/0.13)
chk('l13 S9 start point', V(0.2), 0.0592); distinct('l13 S9', w9)
# simulation: two uncorrelated assets, vols 20% and 30%: the sample variance is lowest near w = 9/13
a = rng.normal(0, 0.2, 400000); b = rng.normal(0, 0.3, 400000)
grid = np.round(np.arange(0, 1.0001, 0.01), 2)
sv = np.array([np.var(w*a + (1-w)*b) for w in grid])
true('l13 S9 MC argmin near 9/13', abs(grid[sv.argmin()] - 9/13) <= 0.02)
true('l13 S9 MC below either stock', sv.min() < 0.04 and abs(sv.min() - 0.02769) < 6e-4)
q = Q[0]['widget']; h = lambda x: x**3 - 12*x
key('l13 q0', q, -2); slip('l13 q0', q, 'min', 2); slip('l13 q0', q, 'zero', 0)
true('l13 q0 f\'\'', 6*(-2) == -12 and h(-2) == 16 and h(0) == 0)
h = lambda x: x**4 - 4*x**3; hp = lambda x: 4*x**3 - 12*x*x
true('l13 q1 f\' negative both sides of 0', hp(-0.1) < 0 and hp(0.1) < 0 and 12*9 - 24*3 == 36)
q = Q[2]['widget']; h = lambda x: x*x - 4*x
key('l13 q2', q, max(h(0), h(2), h(5))); slip('l13 q2', q, 'stationary', h(2)); slip('l13 q2', q, 'left-end', h(0))
q = Q[3]['widget']; key('l13 q3', q, 1/e); slip('l13 q3', q, 'x-value', 1); slip('l13 q3', q, 'e', e)
true('l13 q3 accept 0.368 inside band', abs(0.368 - q['answer']) <= q['tol']['abs'])
res = optimize.minimize_scalar(lambda x: -x*exp(-x), bounds=(0, 50), method='bounded'); chk('l13 q3 numeric max', -res.fun, 1/e, 1e-6)

# ----------------------------------------------------------------------------------------------- l14
d = L('l14-best-value'); S = d['screens']; Q = d['quiz']
A = lambda w: w*(40 - 2*w)
ws = np.arange(1, 19.01, 0.5); chk('l14 S0 slider best', float(ws[np.argmax(A(ws))]), S[0]['widget']['answer'])
chk('l14 S0 area', A(10), 200); chk('l14 S0 square', (40/3)**2, 178, 0.5)
true('l14 S0 wrong band holds the square', S[0]['widget']['wrong'][0]['from'] <= 40/3 <= S[0]['widget']['wrong'][0]['to'])
chk('l14 S1 slope at 0', 40 - 4*0, 40); chk('l14 S1 slope at 10', 40 - 4*10, 0)
Vb = lambda x: x*(30 - 2*x)**2
w = S[2]['widget']; xs = np.linspace(0, 15, 150001); key('l14 S2', w, float(xs[np.argmax(Vb(xs))]), 1e-3)
slip('l14 S2', w, 'other-root', 15); chk('l14 S2 quarter volume', Vb(7.5), 1687.5); chk('l14 S2 volume', Vb(5), 2000)
true('l14 S2 V\' factor', all(abs(((30-2*x)**2 - 4*x*(30-2*x)) - (30-2*x)*(30-6*x)) < 1e-9 for x in (1, 4.2, 9)))
Sx = lambda x: x*x + 128000/x
w = S[4]['widget']; key('l14 S4', w, 64000**(1/3)); slip('l14 S4', w, 'forgot-2', 128000**(1/3)); slip('l14 S4', w, 'height', 32000/40**2)
chk('l14 S4 card', Sx(40), 4800); chk('l14 S5 S\'\'(40)', 2 + 256000/40**3, 6)
xs = np.linspace(1, 400, 400001); true('l14 S5 global least', abs(xs[np.argmin(Sx(xs))] - 40) < 1e-2)
for s3 in ('x^2+128000/x',): true('l14 S3 key', abs((7.0**2 + 4*7*32000/7**2) - Sx(7)) < 1e-9)
w = S[6]['widget']; ws = np.linspace(12, 20, 80001); key('l14 S6', w, float(ws[np.argmax(A(ws))]))
slip('l14 S6', w, 'stationary', 10); slip('l14 S6', w, 'wall', 16); chk('l14 S6 area', A(12), 192); chk('l14 S6 side', 40 - 2*12, 16)
chk('l14 S8 best area L=40', (40/4)*(40/2), 200); chk('l14 S8 L^2/8', 40**2/8, 200)
G = lambda f, p=0.6, b=1.0: p*ln(1 + b*f) + (1 - p)*ln(1 - f)
w = S[9]['widget']; res = optimize.minimize_scalar(lambda f: -G(f), bounds=(0, 0.99), method='bounded')
key('l14 S9', w, res.x, 1e-5); slip('l14 S9', w, 'p', 0.6); slip('l14 S9', w, 'all', 1); slip('l14 S9', w, 'half-p', 0.3)
chk('l14 S9 G(0.6)', G(0.6), -0.085, 6e-4); true('l14 S9 G(0.5) negative', G(0.5) < 0); true('l14 S9 G(0.4) negative', G(0.4) < 0)
true('l14 S9 slope at 0.3 negative', 0.6/1.3 - 0.4/0.7 < 0)
chk('l14 S9 start y', G(0.05), 0.008757, 1e-6); chk('l14 S9 explain y', G(0.2), 0.020136, 1e-6)
# simulation: long-run growth per bet for the 0.6 even-money bet
N = 4_000_000; wins = rng.random(N) < 0.6
for fr, lo, hi in ((0.2, 0.0195, 0.0208), (0.4, -0.0040, -0.0010), (0.6, -0.0865, -0.0825), (0.1, 0.0140, 0.0152), (0.3, 0.0140, 0.0155)):
    m = np.where(wins, ln(1 + fr), ln(1 - fr)).mean(); true(f'l14 S9 MC growth f={fr}', lo < m < hi)
true('l14 S9 MC 0.2 beats 0.1 and 0.3', G(0.2) > G(0.1) and G(0.2) > G(0.3))
q = Q[0]['widget']; key('l14 q0', q, 15*30); slip('l14 q0', q, 'square', 20*20); slip('l14 q0', q, 'width-sq', 15*15)
q = Q[1]['widget']; prof = lambda x: 0.05*x - 0.000002*x*x
key('l14 q1', q, 0.05/0.000004); slip('l14 q1', q, 'forgot-2', 0.05/0.000002); chk('l14 q1 profit', prof(12500), 312.5); chk('l14 q1 profit 25000', prof(25000), 0, 1e-9)
chk('l14 q1 slope 6250', 0.05 - 0.000004*6250, 0.025); slip('l14 q1', q, 'quarter', 6250)
q = Q[2]['widget']; key('l14 q2', q, 0.55 - 0.45/2); slip('l14 q2', q, 'p-minus-q', 0.55 - 0.45); slip('l14 q2', q, 'edge', 0.55*2 - 0.45); slip('l14 q2', q, 'p', 0.55)
res = optimize.minimize_scalar(lambda f: -G(f, 0.55, 2.0), bounds=(0, 0.99), method='bounded'); chk('l14 q2 Kelly formula', res.x, 0.325, 1e-5)
q = Q[3]['widget']; cst = lambda x: x + 100/x; xs = np.linspace(1, 5, 40001)
key('l14 q3', q, float(cst(xs).min())); slip('l14 q3', q, 'outside', cst(10)); slip('l14 q3', q, 'left-end', cst(1))

# ----------------------------------------------------------------------------------------------- l15
d = L('l15-sensitivity'); S = d['screens']; Q = d['quiz']
P = lambda y: sum(4/(1+y)**t for t in range(1, 6)) + 100/(1+y)**5
Pp = lambda y: -(sum(4*t/(1+y)**(t+1) for t in range(1, 6)) + 500/(1+y)**6)
Ppp = lambda y: sum(4*t*(t+1)/(1+y)**(t+2) for t in range(1, 6)) + 3000/(1+y)**7
for y, v in ((0.02, 109.4269), (0.05, 95.6705), (0.06, 91.5753), (0.08, 84.0292), (0.10, 77.2553)): chk(f'l15 P({y})', P(y), v, 6e-5)
chk('l15 slope 2%', Pp(0.02), -498.7, 0.06); chk('l15 slope 10%', Pp(0.10), -321.0, 0.06); chk('l15 slope 5%', Pp(0.05), -420.98, 0.006)
true('l15 numeric derivative agrees', abs((P(0.05 + 1e-6) - P(0.05 - 1e-6))/2e-6 - Pp(0.05)) < 1e-4)
w = S[1]['widget']; key('l15 S1', w, P(0.05) - P(0.06)); slip('l15 S1', w, 'one-percent', 0.01*P(0.05)); chk('l15 S1 4.3%', (P(0.05)-P(0.06))/P(0.05), 0.043, 5e-4)
true('l15 S1 hint 4.09 inside band', abs(4.09 - w['answer']) <= w['tol']['abs'] and abs(4.10 - w['answer']) <= w['tol']['abs'])
w = S[3]['widget']; key('l15 S3', w, Pp(0.05)*0.01); slip('l15 S3', w, 'no-dy', Pp(0.05)); slip('l15 S3', w, 'tenth', Pp(0.05)*0.1); slip('l15 S3', w, 'sign', -Pp(0.05)*0.01)
chk('l15 S3 overstates by 11p', -Pp(0.05)*0.01 - (P(0.05) - P(0.06)), 0.11, 0.005); chk('l15 S3 tangent 91.46', P(0.05) + Pp(0.05)*0.01, 91.46, 0.005)
w = S[4]['widget']; t8 = P(0.05) + Pp(0.05)*0.03
key('l15 S4', w, P(0.08) - t8); chk('l15 S4 tangent', t8, 83.0411, 6e-5); slip('l15 S4', w, 'tripled', 3*(-Pp(0.05)*0.01 - (P(0.05) - P(0.06))))
slip('l15 S4', w, 'small', -Pp(0.05)*0.01 - (P(0.05) - P(0.06))); slip('l15 S4', w, 'estimate', -Pp(0.05)*0.03); distinct('l15 S4', w)
true('l15 S4 about 9 times', 8 < (P(0.08) - t8)/(-Pp(0.05)*0.01 - (P(0.05) - P(0.06))) < 10)
chk('l15 S5 fall', P(0.05) - P(0.08), 11.64, 0.005); chk('l15 S5 gain', P(0.02) - P(0.05), 13.76, 0.005); chk('l15 S5 tangent left', P(0.05) - Pp(0.05)*0.03, 108.30, 0.005)
true('l15 convex: curve above tangent both sides', all(P(0.05 + h) > P(0.05) + Pp(0.05)*h for h in np.linspace(-0.05, 0.07, 25) if abs(h) > 1e-9))
Dm = -Pp(0.05)/P(0.05); chk('l15 S6 D', Dm, 4.40, 0.005); chk('l15 S7 Macaulay', Dm*1.05, 4.62, 0.005)
mac = sum(t*(4 + (100 if t == 5 else 0))/1.05**t for t in range(1, 6))/P(0.05); chk('l15 S7 Macaulay direct', mac, Dm*1.05, 1e-9)
w = S[8]['widget']; key('l15 S8', w, -4.40*1e6*0.001); slip('l15 S8', w, 'ten-x', -4.40*1e6*0.01); slip('l15 S8', w, 'macaulay', -4.62*1e6*0.001); slip('l15 S8', w, 'sign', 4400)
chk('l15 S8 reprice', 1e6*(P(0.051)/P(0.05) - 1), -4388, 0.6)
Vx = lambda X: 100000/X; w = S[9]['widget']
key('l15 S9', w, -100000/1.25**2*0.01); slip('l15 S9', w, 'sign', 640); slip('l15 S9', w, 'one-x', -100000/1.25*0.01); slip('l15 S9', w, 'tenth', -64000*0.1)
chk('l15 S9 exact', Vx(1.26) - Vx(1.25), -634.92, 0.005)
q = Q[0]['widget']; key('l15 q0', q, -380*-0.002); slip('l15 q0', q, 'sign', -0.76); slip('l15 q0', q, 'no-dy', -380)
q = Q[1]['widget']; key('l15 q1', q, -7*102*0.005); slip('l15 q1', q, 'no-price', -7*0.005); slip('l15 q1', q, 'ten-x', -7*102*0.05); slip('l15 q1', q, 'sign', 3.57)
q = Q[3]['widget']; key('l15 q3', q, -200000/1.15**2*0.02); slip('l15 q3', q, 'sign', 200000/1.15**2*0.02); slip('l15 q3', q, 'one-x', -200000/1.15*0.02)
chk('l15 q3 slope', -200000/1.15**2, -151228.73, 0.005)

# ----------------------------------------------------------------------------------------------- l16
d = L('l16-both-to-zero'); S = d['screens']; Q = d['quiz']
rows = S[0]['canvas']['params']['rows']
for row, x in ((rows[0], -0.1), (rows[1], -0.01), (rows[3], 0.01), (rows[4], 0.1)):
    chk(f'l16 S0 sin row {x}', math.sin(x)/x, float(row[1]), 5.1e-7); chk(f'l16 S0 exp row {x}', (exp(x) - 1)/x, float(row[2]), 5.1e-7)
true('l16 S0 hint within 0.006', max(abs((exp(x)-1)/x - 1) for x in (0.01, -0.01)) < 0.006)
rt = lambda x: (exp(2*x) - 1)/math.sin(x)
chk('l16 S1 ratio 0.5', rt(0.5), 3.58, 0.005); chk('l16 S1 ratio 0.1', rt(0.1), 2.22, 0.005); chk('l16 S1 ratio 0.01', rt(0.01), 2.020, 0.0005)
def lim(fn, a, side=1):
    return fn(a + side*1e-6)
w = S[2]['widget']; key('l16 S2', w, lim(lambda x: (x*x - 4)/(x - 2), 2), 1e-5); slip('l16 S2', w, 'quotient', 1)
w = S[3]['widget']; key('l16 S3', w, lim(lambda x: (exp(3*x) - 1)/math.sin(2*x), 0), 1e-5); slip('l16 S3', w, 'no-chain', 1); slip('l16 S3', w, 'flipped', 2/3)
w = S[4]['widget']; key('l16 S4', w, lim(lambda x: (1 - math.cos(x))/x**2, 0, 1e3), 1e-5); slip('l16 S4', w, 'sign', -0.5)
chk('l16 S5 ln(100)/100', ln(100)/100, 0.046, 5e-4); chk('l16 S5 ln(1e6)', ln(1e6), 13.8, 0.05); chk('l16 S5 at a million', ln(1e6)/1e6, 0.0000138, 5e-8)
w = S[6]['widget']; key('l16 S6', w, (0 + math.cos(0))/(0 + 2)); slip('l16 S6', w, 'lhopital', (1 - math.sin(0))/1); slip('l16 S6', w, 'cos-zero', 0)
chk('l16 S7 right option limit', lim(lambda x: math.sin(x)/(x*x + x), 0), 1, 1e-5)
true('l16 S7 only one option is 0/0', math.cos(0) != 0 and ln(1) == 0 and 1 != 0 and exp(0) == 1)
tbl = S[9]['canvas']['params']['rows']
for row in tbl: chk(f'l16 S9 table n={row[0]}', 1000*(1 + 0.05/int(row[0]))**int(row[0]), float(row[1].replace(',', '')), 0.00501)
w = S[9]['widget']; key('l16 S9', w, 1000*exp(0.05)); slip('l16 S9', w, 'simple', 1050); slip('l16 S9', w, 'monthly', 1000*(1 + 0.05/12)**12); slip('l16 S9', w, 'e', 1000*e)
chk('l16 S9 large n', 1000*(1 + 0.05/1e7)**1e7, 1000*exp(0.05), 1e-3)
q = Q[0]['widget']; key('l16 q0', q, lim(lambda x: (exp(4*x) - 1)/x, 0), 1e-4)
q = Q[1]['widget']; key('l16 q1', q, lim(lambda x: (x*x - 9)/(x - 3), 3), 1e-4)
q = Q[2]['widget']; key('l16 q2', q, (1 + 0)/(1 + 1)); slip('l16 q2', q, 'lhopital', (1 + 1)/1)
q = Q[3]['widget']; key('l16 q3', q, lim(lambda x: (exp(0.06*x) - 1)/x, 0), 1e-6)

# ----------------------------------------------------------------------------------------------- l17
d = L('l17-somewhere-in-between'); S = d['screens']; Q = d['quiz']
pr = lambda x: 100 + 2*x + 0.8*math.sin(2*pi*x/3); prp = lambda x: 2 + 0.8*(2*pi/3)*math.cos(2*pi*x/3)
chk('l17 S0 ends', [pr(0), round(pr(3), 9)], [100, 106]); chk('l17 S0 slope 0.75', prp(0.75), 2, 1e-12); chk('l17 S0 slope 2.25', prp(2.25), 2, 1e-12)
chk('l17 S0 show', pr(0.75), 102.3, 1e-9); chk('l17 S0 P2', pr(2.25), 103.7, 1e-9); chk('l17 S0 start', pr(0.2), 100.7254, 5e-5)
tol0 = S[0]['widget']['points'][0]['tol']
acc0 = [round(float(x), 2) for x in np.arange(0, 3.0001, 0.05) if abs(math.cos(2*pi*x/3)) <= tol0 + 1e-9]
lab0 = {x: round(prp(x), 2) for x in acc0}
if any(abs(v - 2) > 0.005 for v in lab0.values()):
    note(f'FINDING l17 S0: the grader accepts snapped x {acc0} with slope labels {lab0}; the correct line says the tangent runs parallel to the average line at each')
chk('l17 S1 crossing slopes', [round(fp(sqrt(3)), 9), fp(0)], [6, -3])
c2 = 2/sqrt(3); chk('l17 S2 label at 1.15', round(fp(1.15), 2), 0.97); chk('l17 S2 explain point', f(1.1547), -1.9245, 5e-5)
tol2 = S[2]['widget']['points'][0]['tol']
acc2 = [round(float(x), 2) for x in np.arange(0, 2.0001, 0.05) if abs(x - 1.1547) <= tol2 + 1e-9]
if len(acc2) > 1:
    note(f'FINDING l17 S2: the grader accepts snapped x {acc2}, where the tangent label reads {[round(fp(x), 2) for x in acc2]}; the line has slope 1')
w = S[3]['widget']; key('l17 S3', w, c2); slip('l17 S3', w, 'midpoint', 1); slip('l17 S3', w, 'one-third', sqrt(1/3)); slip('l17 S3', w, 'squared', 4/3)
if abs(round(c2, 2) - w['answer']) > w['tol']['abs']: note('FINDING l17 S3: 1.15 (2 d.p.) falls outside the band and no precision is asked')
chk('l17 S4', (106 - 100)/3, 2)
w = S[7]['widget']; key('l17 S7', w, 5 + 3*2); slip('l17 S7', w, 'rate', 3); slip('l17 S7', w, 'no-start', 6); slip('l17 S7', w, 'double', 5 + 3*3)
w = S[8]['widget']; key('l17 S8', w, fp(1)); slip('l17 S8', w, 'secant', (f(2) - f(0))/2); slip('l17 S8', w, 'height', f(1)); slip('l17 S8', w, 'neg', fp(0))
true('l17 S8 parabola midpoint works', all(abs((2*a*((p+q)/2) + b) - ((a*q*q + b*q) - (a*p*p + b*p))/(q - p)) < 1e-9 for a, b, p, q in ((1, 2, 0, 3), (-2, 1, -1, 4))))
r = S[10]['widget']['rows']; chk('l17 S10', [r[0][1]['answer'], r[1][1]['answer']], [0.4*10, 0.6*10])
q = Q[0]['widget']; key('l17 q0', q, sqrt(13/3)); slip('l17 q0', q, 'midpoint', 2); slip('l17 q0', q, 'sq', 13/3); slip('l17 q0', q, 'thirteen', 13); chk('l17 q0 f\'(2)', 3*4, 12)
true('l17 q1 |x-1| ends level, slopes -1, +1', abs(0 - 1) == abs(2 - 1))
q = Q[2]['widget']; key('l17 q2', q, (2900 - 2000)/6); slip('l17 q2', q, 'total', 900); slip('l17 q2', q, 'nine', 900/9)
q = Q[3]['widget']; key('l17 q3', q, 1 + 2*4); slip('l17 q3', q, 'noshift', 8); slip('l17 q3', q, 'bound', 2)

# ----------------------------------------------------------------------------------------------- l18
d = L('l18-rates-in-step'); S = d['screens']; Q = d['quiz']
top = lambda t: sqrt(25 - (0.5*t)**2)
for t, v in ((5, 4.330), (7, 3.571), (5.8, 4.073), (6.2, 3.923)): chk(f'l18 S0 top({t})', top(t), v, 5e-4)
chk('l18 S0 0.38', (top(5) - top(7))/2, 0.38, 0.005); chk('l18 S0 0.375', (top(5.8) - top(6.2))/0.4, 0.375, 5e-4)
chk('l18 S0 exact rate', -(top(6 + 1e-6) - top(6 - 1e-6))/2e-6, 0.375, 1e-6); chk('l18 S0 two3 at x=4', 4*0.5/3, 0.67, 0.005)
w = S[2]['widget']; key('l18 S2', w, -3*0.5/4); slip('l18 S2', w, 'sign', 0.375); slip('l18 S2', w, 'matched', -0.5); slip('l18 S2', w, 'flipped', -4*0.5/3); slip('l18 S2', w, 'halved', -0.5/2)
w = S[3]['widget']; key('l18 S3', w, -50*20 + 1000*0.01); slip('l18 S3', w, 'one-term', -50*20); slip('l18 S3', w, 'other-term', 1000*0.01); slip('l18 S3', w, 'sign', -1000 - 10); slip('l18 S3', w, 'sign2', 990)
w = S[4]['widget']; key('l18 S4', w, 0.004/(2*0.2)); slip('l18 S4', w, 'forgot-two', 0.004/0.2); slip('l18 S4', w, 'same-rate', 0.004); slip('l18 S4', w, 'used-variance', 0.004/(2*0.04))
chk('l18 S4 next-day vol', sqrt(0.044), 0.21, 0.005)
w = S[5]['widget']; dP = -500/1.04**6
chk('l18 S5 price', 100/1.04**5, 82.19, 0.005); chk('l18 S5 dP/dy', dP, -395.16, 0.005); key('l18 S5', w, dP*0.0002); slip('l18 S5', w, 'per-yield', dP); slip('l18 S5', w, 'sign', -dP*0.0002); slip('l18 S5', w, 'percent', dP*0.02)
w = S[6]['widget']; key('l18 S6', w, -5*1/12); slip('l18 S6', w, 'early', 0); slip('l18 S6', w, 'sign', 5/12); slip('l18 S6', w, 'flipped', -12/5); slip('l18 S6', w, 'matched', -1)
if abs(round(-5/12, 2) - w['answer']) > w['tol']['abs']: note('FINDING l18 S6: -0.42 (2 d.p.) falls outside the band and no precision is asked')
w = S[7]['widget']; x7 = sqrt(25 - 0.01); chk('l18 S7 x', x7, 4.999, 5e-4); key('l18 S7', w, -x7*0.5/0.1); slip('l18 S7', w, 'sign', 25); slip('l18 S7', w, 'matched', -0.5); slip('l18 S7', w, 'reused', -0.375)
w = S[10]['widget']; key('l18 S10', w, -7*1e7*0.0003); slip('l18 S10', w, 'sign', 21000); slip('l18 S10', w, 'bp', -7*1e7*0.003); slip('l18 S10', w, 'small', -7*1e7*0.00003)
q = Q[0]['widget']; key('l18 q0', q, 2*pi*10*2); slip('l18 q0', q, 'forgot-two', pi*10*2); slip('l18 q0', q, 'area', pi*100); slip('l18 q0', q, 'no-pi', 40)
q = Q[1]['widget']; key('l18 q1', q, 500*-0.30); slip('l18 q1', q, 'sign', 150); slip('l18 q1', q, 'price', -0.3)
q = Q[2]['widget']; key('l18 q2', q, 0.006/(2*0.3)); slip('l18 q2', q, 'forgot-two', 0.006/0.3); slip('l18 q2', q, 'same-rate', 0.006)
q = Q[3]['widget']; key('l18 q3', q, -6*1.5/8); slip('l18 q3', q, 'sign', 1.125); slip('l18 q3', q, 'flipped', -8*1.5/6); slip('l18 q3', q, 'early', 0)

# ----------------------------------------------------------------------------------------------- l19
d = L('l19-running-backwards'); S = d['screens']; Q = d['quiz']
fc = lambda x: x**3 + x; fcp = lambda x: 3*x*x + 1
def inv(fn, y, lo=-50, hi=50): return optimize.brentq(lambda x: fn(x) - y, lo, hi)
def dinv(fn, y, h=1e-6): return (inv(fn, y + h) - inv(fn, y - h))/(2*h)
w = S[1]['widget']; key('l19 S1', w, dinv(fc, 2), 1e-6); slip('l19 S1', w, 'no-flip', fcp(1)); slip('l19 S1', w, 'wrong-point', 1/fcp(2)); slip('l19 S1', w, 'height', 1/2)
chk('l19 S2', dinv(fc, 10), 1/13, 1e-6); chk('l19 S2 wrong-point', fcp(10), 301)
chk('l19 S4 sec^2', 1/math.cos(pi/4)**2, 2, 1e-12)
w = S[4]['widget']; key('l19 S4', w, dinv(math.tan, 1, 1e-6) if False else 1/(1 + 1)); slip('l19 S4', w, 'no-flip', 2); slip('l19 S4', w, 'height', math.atan(1)); slip('l19 S4', w, 'one', 1)
chk('l19 S4 numeric arctan slope', (math.atan(1 + 1e-6) - math.atan(1 - 1e-6))/2e-6, 0.5, 1e-8)
for x in (-2.0, 0.3, 1.7): chk(f'l19 S5 arctan\' {x}', (math.atan(x + 1e-6) - math.atan(x - 1e-6))/2e-6, 1/(1 + x*x), 1e-7)
w = S[6]['widget']; key('l19 S6', w, (math.asin(0.6 + 1e-7) - math.asin(0.6 - 1e-7))/2e-7, 1e-5); slip('l19 S6', w, 'flipped', 0.8); slip('l19 S6', w, 'arctan-formula', 1/sqrt(1 + 0.36)); slip('l19 S6', w, 'no-root', 1/0.64)
chk('l19 S6 point', math.asin(0.6), 0.6435, 5e-5); chk('l19 S6 arccos', (math.acos(0.3 + 1e-7) - math.acos(0.3 - 1e-7))/2e-7, -1/sqrt(1 - 0.09), 1e-6)
for x in (-0.8, 0.2, 1.3): chk(f'l19 S7 key {x}', (math.atan(2*(x + 1e-6)) - math.atan(2*(x - 1e-6)))/2e-6, 2/(1 + 4*x*x), 1e-7)
fe = lambda x: x + exp(x); w = S[8]['widget']
key('l19 S8', w, dinv(fe, 1), 1e-6); slip('l19 S8', w, 'wrong-point', 1/(1 + e)); slip('l19 S8', w, 'no-flip', 2); slip('l19 S8', w, 'one', 1)
w = S[10]['widget']; key('l19 S10', w, 0.10/0.40); slip('l19 S10', w, 'multiplied', 0.10*0.40); slip('l19 S10', w, 'vega', 0.4); slip('l19 S10', w, 'wrong-units', 1/0.40)
w = S[11]['widget']; q99 = stats.norm.ppf(0.99)
chk('l19 S11 q', q99, 2.3263, 5e-5); chk('l19 S11 density', stats.norm.pdf(q99), 0.02665, 5e-6); key('l19 S11', w, 1/stats.norm.pdf(q99))
chk('l19 S11 numeric slope', (stats.norm.ppf(0.99 + 1e-7) - stats.norm.ppf(0.99 - 1e-7))/2e-7, 1/stats.norm.pdf(q99), 1e-3)
slip('l19 S11', w, 'density', stats.norm.pdf(q99)); slip('l19 S11', w, 'quantile', q99); slip('l19 S11', w, 'tail', 1/(1 - 0.99))
chk('l19 S11 99.0 to 99.1', stats.norm.ppf(0.991) - q99, 0.04, 0.005); chk('l19 S11 slope at 0.5', 1/stats.norm.pdf(0), 2.5, 0.05); chk('l19 S11 about 15 times', stats.norm.pdf(0)/stats.norm.pdf(q99), 15, 0.5)
fq = lambda x: 2*x + x**3; q = Q[0]['widget']; key('l19 q0', q, dinv(fq, 3), 1e-6); slip('l19 q0', q, 'no-flip', 5); slip('l19 q0', q, 'wrong-point', 1/(2 + 27))
for x in (-1.2, 0.4, 1.9): chk(f'l19 q1 key {x}', (math.asin((x + 1e-6)/2) - math.asin((x - 1e-6)/2))/2e-6, 1/sqrt(4 - x*x), 1e-6)
chk('l19 q2 derivative of 1/sin', (1/math.sin(0.7 + 1e-6) - 1/math.sin(0.7 - 1e-6))/2e-6, -(1/math.sin(0.7))*(math.cos(0.7)/math.sin(0.7)), 1e-6)
q = Q[3]['widget']; key('l19 q3', q, 1/(1 + 9)); slip('l19 q3', q, 'flat', 1/(1 + 3)); slip('l19 q3', q, 'three', 1/3)

# ----------------------------------------------------------------------------------------------- l20
d = L('l20-which-way-it-bends'); S = d['screens']; Q = d['quiz']
chk('l20 S0 gap', 0.02*10**2, 2); chk('l20 S0 explain y', 10 + 0.5*10 + 0.02*100, 17.0)
fx = lambda x: x*exp(-x); fxpp = lambda x: (x - 2)*exp(-x)
for x in (0.5, 1.5, 3.3): chk(f'l20 S1 f\'\' {x}', (fx(x + 1e-4) - 2*fx(x) + fx(x - 1e-4))/1e-8, fxpp(x), 1e-5)
chk('l20 S1 start', fx(0.8), 0.3595, 5e-5); chk('l20 S1 Q start', fxpp(0.8), -0.5392, 5e-5); chk('l20 S1 f\'\'(1)', fxpp(1), -0.37, 0.005)
xs = np.linspace(0.4, 6, 56001); true('l20 S1 f\'\' highest at 3', abs(xs[np.argmax((xs - 2)*np.exp(-xs))] - 3) < 1e-3)
w = S[1]['widget']; key('l20 S1', w, 2); slip('l20 S1', w, 'peak', 1); slip('l20 S1', w, 'max', 3)
w = S[2]['widget']; key('l20 S2', w, 2*exp(-2)); slip('l20 S2', w, 'peak', exp(-1)); slip('l20 S2', w, 'x-value', 2); slip('l20 S2', w, 'forgot-x', exp(-2))
xs = np.linspace(1, 6, 50001); true('l20 S2 steepest fall at 2', abs(xs[np.argmin((1 - xs)*np.exp(-xs))] - 2) < 1e-3)
gg = lambda x: x*x/(x*x - 1); ggpp = lambda x: 2*(3*x*x + 1)/(x*x - 1)**3
for x in (-2.5, -0.4, 0.0, 0.7, 3.0): chk(f'l20 S4 g\'\' {x}', (gg(x + 1e-4) - 2*gg(x) + gg(x - 1e-4))/1e-8, ggpp(x), 2e-4)
chk('l20 S5 g\'\'(0)', ggpp(0), -2); true('l20 S4 signs', ggpp(2) > 0 and ggpp(-2) > 0 and ggpp(0.5) < 0)
nine = [gg(x) for x in np.linspace(-0.8, 0.8, 9)]; chk('l20 S6 nine points', [round(v, 2) + 0.0 for v in nine], [-1.78, -0.56, -0.19, -0.04, 0, -0.04, -0.19, -0.56, -1.78])
cr = lambda x: math.copysign(abs(x)**(1/3), x)
for x in (-0.7, 0.9): chk(f'l20 S8 f\'\' {x}', (cr(x + 1e-4) - 2*cr(x) + cr(x - 1e-4))/1e-8, -(2/9)*math.copysign(abs(x)**(-5/3), x), 1e-4)
w = S[10]['widget']; eu = 0.5*ln(120) + 0.5*ln(80)
chk('l20 S10 EU', eu, 4.5848, 5e-5); key('l20 S10', w, exp(eu)); chk('l20 S10 geometric mean', sqrt(120*80), exp(eu), 1e-9); slip('l20 S10', w, 'fair', 100); slip('l20 S10', w, 'log-value', eu); slip('l20 S10', w, 'worst', 80)
chk('l20 S10 ln 100', ln(100), 4.6052, 5e-5); chk('l20 S10 ln 80', ln(80), 4.382, 5e-4); chk('l20 S10 ln 120', ln(120), 4.7875, 5e-5); chk('l20 S10 premium', 100 - exp(eu), 2.02, 0.005)
nb = lambda x: exp(-x*x/2)
for x in (-1.7, 0.2, 1.0, 2.4): chk(f'l20 S11 key {x}', (nb(x + 1e-4) - 2*nb(x) + nb(x - 1e-4))/1e-8, (x*x - 1)*nb(x), 1e-5)
q = Q[0]['widget']; key('l20 q0', q, 12/6); slip('l20 q0', q, 'stationary', 4); slip('l20 q0', q, 'zero', 0); true('l20 q0 4 is a trough', 6*4 - 12 > 0 and 3*16 - 48 == 0)
q = Q[3]['widget']; key('l20 q3', q, 2); slip('l20 q3', q, 'smaller', 0); slip('l20 q3', q, 'stationary', 3)
true('l20 q3 signs', 12*(-1)*(-3) > 0 and 12*1*(-1) < 0 and 12*3*1 > 0)

# ----------------------------------------------------------------------------------------------- review-4
I = {it['id']: it for it in L('review-4')['items']}
h = lambda x: 2*x**3 - 3*x*x - 12*x + 5; w = I['r-local-min']['widget']
key('r4 local-min', w, 2); slip('r4 local-min', w, 'max', -1); slip('r4 local-min', w, 'value', h(2)); true('r4 f\'\'', 12*2 - 6 == 18 and 12*-1 - 6 == -18 and 6*4 - 12 - 12 == 0)
w = I['r-sin5x']['widget']; key('r4 sin5x', w, lim(lambda x: math.sin(5*x)/x, 0), 1e-5); slip('r4 sin5x', w, 'flipped', 1/5)
w = I['r-mod-duration']['widget']; key('r4 duration', w, 250/98); slip('r4 duration', w, 'slope', 250); slip('r4 duration', w, 'flipped', 98/250)
w = I['r-impact-profit']['widget']; pf = lambda x: 0.03*x - 0.0000015*x*x
key('r4 impact', w, pf(0.03/0.000003)); slip('r4 impact', w, 'size', 10000); slip('r4 impact', w, 'no-cost', 0.03*10000); chk('r4 impact zero at 20000', pf(20000), 0, 1e-9)
w = I['r-cos2x']['widget']; key('r4 cos2x', w, lim(lambda x: (1 - math.cos(2*x))/x**2, 0, 1e3), 1e-5); slip('r4 cos2x', w, 'no-chain', 0.5)
w = I['r-kelly-b3']['widget']; key('r4 kelly', w, 0.3 - 0.7/3); slip('r4 kelly', w, 'p-minus-q', 0.3 - 0.7); slip('r4 kelly', w, 'edge', 0.3*3 - 0.7); slip('r4 kelly', w, 'p', 0.3)
res = optimize.minimize_scalar(lambda x: -G(x, 0.3, 3.0), bounds=(0, 0.99), method='bounded'); chk('r4 kelly optimum', res.x, 1/15, 1e-5); true('r4 kelly accept inside band', abs(0.067 - w['answer']) <= w['tol']['abs'])
chk('r4 convex tangent', 100 + (-450)*(-0.02), 109)
w = I['r-endpoint-cubic']['widget']; xs = np.linspace(-2, 3, 50001); key('r4 endpoint', w, float(f(xs).max())); slip('r4 endpoint', w, 'local-max', f(-1)); slip('r4 endpoint', w, 'left-end', f(-2)); true('r4 tie', f(-2) == f(1) == -2)
w = I['r-compound-10']['widget']; key('r4 compound', w, exp(0.1)); slip('r4 compound', w, 'simple', 1.1); slip('r4 compound', w, 'e', e); true('r4 compound accept inside band', abs(1.1052 - w['answer']) <= w['tol']['abs'])

# ----------------------------------------------------------------------------------------------- review-5
I = {it['id']: it for it in L('review-5')['items']}
w = I['r-mvt-recip']['widget']; key('r5 recip', w, sqrt(1/0.25)); slip('r5 recip', w, 'midpoint', 2.5); slip('r5 recip', w, 'neg', -2); slip('r5 recip', w, 'quarter', 4); chk('r5 f\'(2.5)', -1/2.5**2, -0.16)
chk('r5 secant', (1/4 - 1)/(4 - 1), -0.25)
w = I['r-mvt-lower']['widget']; key('r5 lower', w, 5 + 1*4); slip('r5 lower', w, 'slope', 1); slip('r5 lower', w, 'no-start', 4); slip('r5 lower', w, 'too-far', 5 + 6)
w = I['r-rates-units']['widget']; key('r5 units', w, -100*95 + 10000*-0.2); slip('r5 units', w, 'one-term', -9500); slip('r5 units', w, 'price-only', -2000); slip('r5 units', w, 'sign', -9500 + 2000); slip('r5 units', w, 'sign2', 11500)
w = I['r-rates-plane']['widget']; key('r5 plane', w, 12*-300/13); slip('r5 plane', w, 'sign', 12*300/13); slip('r5 plane', w, 'same', -300); slip('r5 plane', w, 'flipped', -300*13/12)
sl = lambda x: sqrt(x*x + 25); chk('r5 plane numeric', (sl(12 - 300e-7) - sl(12 + 300e-7))/2e-7, 12*-300/13, 1e-3)
fq5 = lambda x: x**5 + x; w = I['r-inv-quintic']['widget']; key('r5 inverse', w, dinv(fq5, 2), 1e-6); slip('r5 inverse', w, 'no-flip', 6); slip('r5 inverse', w, 'wrong-point', 1/81)
if abs(round(1/6, 2) - w['answer']) > w['tol']['abs']: note('FINDING review-5 r-inv-quintic: 0.17 (2 d.p.) falls outside the band and no precision is asked')
for x in (-2.0, 0.5, 4.0): chk(f'r5 arctan key {x}', (math.atan((x + 1e-6)/3) - math.atan((x - 1e-6)/3))/2e-6, 3/(9 + x*x), 1e-7)
w = I['r-quintic-infl']['widget']; f2 = lambda x: 20*x**3 - 60*x*x
key('r5 inflections', w, sum(1 for a in (0, 3) if f2(a - 0.01)*f2(a + 0.01) < 0))

# ----------------------------------------------------------------------------------------------- homework-4
I = {it['id']: it for it in L('homework-4')['items']}
w = I['h-x2-exp']['widget']; res = optimize.minimize_scalar(lambda x: -x*x*exp(-x), bounds=(0.5, 30), method='bounded'); key('h4 x2exp', w, -res.fun, 1e-6); slip('h4 x2exp', w, 'x-value', 2)
hq = lambda x: 3*x**4 - 4*x**3; xs = np.linspace(-5, 5, 100001); chk('h4 quartic min', float(hq(xs).min()), -1, 1e-6); true('h4 quartic f\'\'(1)', 36 - 24 == 12)
true('h4 quartic options', [o.get('correct', False) for o in I['h-quartic-multi']['widget']['options']] == [True, True, False, False, True])
for Lc in (30.0, 7.0):
    xs = np.linspace(0, Lc/2, 200001); v = xs*(Lc - 2*xs)**2; chk(f'h4 box L={Lc}', float(xs[v.argmax()]), Lc/6, 1e-4); chk(f'h4 box volume L={Lc}', float(v.max()), 2*Lc**3/27, 1e-6)
for p, b in ((0.6, 1.0), (0.55, 2.0), (0.3, 3.0), (0.7, 0.5)):
    res = optimize.minimize_scalar(lambda x: -G(x, p, b), bounds=(0, 0.999), method='bounded'); chk(f'h4 Kelly p={p} b={b}', res.x, p - (1 - p)/b, 2e-5)
P3 = lambda y: 6/(1+y) + 6/(1+y)**2 + 106/(1+y)**3; w = I['h-par-duration']['widget']
chk('h4 par price', P3(0.06), 100, 1e-9); d3 = -(P3(0.06 + 1e-7) - P3(0.06 - 1e-7))/2e-7/P3(0.06)
key('h4 par duration', w, d3, 1e-5); slip('h4 par duration', w, 'macaulay', d3*1.06); slip('h4 par duration', w, 'slope', d3*100)
chk('h4 par terms', [round(6/1.06**2, 3), round(12/1.06**3, 3), round(318/1.06**4, 3)], [5.340, 10.075, 251.886])
w = I['h-second-order']['widget']; chk('h4 P\'\'(0.05)', Ppp(0.05), 2341.29, 0.006)
chk('h4 P\'\' numeric', (P(0.05 + 1e-4) - 2*P(0.05) + P(0.05 - 1e-4))/1e-8, Ppp(0.05), 0.01)
so = 95.6705 - 420.98*0.03 + 0.5*2341.29*0.03**2; key('h4 second-order', w, so); slip('h4 second-order', w, 'linear', 95.6705 - 420.98*0.03); slip('h4 second-order', w, 'no-half', 95.6705 - 420.98*0.03 + 2341.29*0.03**2)
chk('h4 second-order error 6.5p', so - P(0.08), 0.065, 0.001); chk('h4 convexity term', 0.5*2341.29*0.0009, 1.05, 0.005)
w = I['h-x-minus-sin']['widget']; key('h4 x-sin', w, (0.01 - math.sin(0.01))/0.01**3, 1e-5); slip('h4 x-sin', w, 'third', 1/3)
chk('h4 xlnx at 0.001', 0.001*ln(0.001), -0.0069, 5e-5); true('h4 xlnx tends to 0', abs(1e-9*ln(1e-9)) < 1e-7)
Gh = lambda x: G(x, 0.55, 1.0)
chk('h4 Kelly G(0.1)', Gh(0.1), 0.0050, 5e-5); chk('h4 Kelly G(0.2)', Gh(0.2), -0.00014, 5e-6)
chk('h4 Kelly logs', [round(ln(1.1), 5), round(ln(0.9), 5), round(ln(1.2), 5), round(ln(0.8), 5)], [0.09531, -0.10536, 0.18232, -0.22314])
chk('h4 Kelly products', [round(0.55*0.09531, 5), round(0.45*0.10536, 5), round(0.55*0.18232, 5), round(0.45*0.22314, 5)], [0.05242, 0.04741, 0.10028, 0.10041])
# simulation: twice Kelly has (slightly) negative long-run growth; needs about 1e10 bets to separate -0.00014 from 0
NB = 20_000_000_000; wn = int(rng.binomial(NB, 0.55))
g2 = (wn*ln(1.2) + (NB - wn)*ln(0.8))/NB; g1 = (wn*ln(1.1) + (NB - wn)*ln(0.9))/NB
true('h4 Kelly MC G(0.2) negative', -0.00016 < g2 < -0.00012); true('h4 Kelly MC G(0.1)', 0.00499 < g1 < 0.00503)
# simulation: the model answer's "over 1,000 bets the bankroll grows by a factor of about e^5 = 150"
wn = rng.binomial(1000, 0.55, 400000); lw = wn*ln(1.1) + (1000 - wn)*ln(0.9); fac = np.exp(lw)
med, mean, p16, p84 = float(np.median(fac)), float(fac.mean()), float(np.percentile(fac, 16)), float(np.percentile(fac, 84))
true('h4 Kelly MC median factor about 150', 120 < med < 185)
if mean > 20*med: note(f'FINDING homework-4 h-long-kelly (c): over 1,000 bets the median factor is {med:.0f} (e^5 = 148), the mean is {mean:.0f} (1.01^1000 = {1.01**1000:.0f}) and the middle 68% of runs span {p16:.0f} to {p84:.0f}; "grows by a factor of about 150" holds only for the median run')
Cc = lambda x, dd=8.0: 500*sqrt(9 + x*x) + 300*(dd - x)
res = optimize.minimize_scalar(Cc, bounds=(0, 8), method='bounded'); chk('h4 cable x', res.x, 2.25, 1e-5); chk('h4 cable cost', res.fun, 3600, 1e-6)
chk('h4 cable ends', [Cc(0), round(Cc(8))], [3900, 4272]); chk('h4 cable runs', [sqrt(9 + 2.25**2), 8 - 2.25], [3.75, 5.75])
xs = np.linspace(0, 2, 20001); cc = np.array([Cc(x, 2.0) for x in xs]); chk('h4 cable (c) argmin', float(xs[cc.argmin()]), 2.0); chk('h4 cable (c) cost', float(cc.min()), 1802.8, 0.05); chk('h4 cable (c) other end', Cc(0, 2.0), 2100)
for dd in (1.0, 2.25, 2.3, 5.0):
    xs = np.linspace(0, dd, 40001); cc = np.array([Cc(x, dd) for x in xs]); true(f'h4 cable optional d={dd}', (xs[cc.argmin()] < dd - 1e-3) == (dd > 2.25))
true('h4 cable upstream and past B cost more', Cc(-0.5) > Cc(0) and 500*sqrt(9 + 8.5**2) + 300*0.5 > Cc(8))

# ----------------------------------------------------------------------------------------------- homework-5
I = {it['id']: it for it in L('homework-5')['items']}
chk('h5 sqrt101 lower', 1/(2*sqrt(101)), 0.04975, 5e-6); chk('h5 sqrt101 true', sqrt(101) - 10, 0.049876, 5e-7); true('h5 sqrt101 bracket', 1/(2*sqrt(101)) < sqrt(101) - 10 < 0.05)
for x in (-2.0, 0.7, 3.0): chk(f'h5 arctan(1/x) key {x}', (math.atan(1/(x + 1e-6)) - math.atan(1/(x - 1e-6)))/2e-6, -1/(1 + x*x), 1e-6)
chk('h5 arctan(1/x) + arctan x', math.atan(1/2.0) + math.atan(2.0), pi/2, 1e-12)
w = I['h-cone']['widget']; key('h5 cone', w, 2/(pi*16/4)); slip('h5 cone', w, 'forgot-third', 2/(3*pi*16/4)); slip('h5 cone', w, 'flipped', pi*16/(4*2)); slip('h5 cone', w, 'rate', 2)
chk('h5 cone volume', (1/3)*pi*(4/2)**2*4, pi*4**3/12, 1e-12)
w = I['h-shadow']['widget']; key('h5 shadow', w, 5/3.2*1.2); slip('h5 shadow', w, 'walk', 1.2); slip('h5 shadow', w, 'length', 5/3.2*1.2 - 1.2); slip('h5 shadow', w, 'ratio', 5/1.8*1.2)
T = 5*2.0/3.2; chk('h5 shadow triangles', T/5, (T - 2.0)/1.8, 1e-12)
w = I['h-risk']['widget']; key('h5 risk', w, -(0.08*0.3*0.01)/(0.02*0.4)); slip('h5 risk', w, 'sign', 0.03); slip('h5 risk', w, 'eq', -0.01); slip('h5 risk', w, 'flipped', -(0.02*0.4)/(0.08*0.3)*0.01)
chk('h5 risk variance', 0.04*0.09 + 0.01*0.16, 0.0052, 1e-12)
w2 = lambda w1: sqrt((0.0052 - 0.04*w1*w1)/0.01); chk('h5 risk numeric', (w2(0.3 + 1e-7) - w2(0.3 - 1e-7))/2e-7*0.01, -0.03, 1e-6)
ft = lambda x: x*exp(-x*x/2); ftpp = lambda x: x*(x*x - 3)*exp(-x*x/2)
for x in (-2.2, -0.5, 0.9, 2.6): chk(f'h5 tap f\'\' {x}', (ft(x + 1e-4) - 2*ft(x) + ft(x - 1e-4))/1e-8, ftpp(x), 1e-5)
pts = {p['id']: p for p in I['h-inflect-tap']['canvas']['state']['points']}
for p in pts.values(): chk(f'h5 tap point {p["id"]}', ft(p['x']), p['y'], 6e-5)
true('h5 tap answer', sorted(I['h-inflect-tap']['widget']['answer']) == sorted(i for i, p in pts.items() if ftpp(p['x'] - 0.05)*ftpp(p['x'] + 0.05) < 0))
true('h5 tap sign changes', ftpp(-2) < 0 < ftpp(-1) and ftpp(-0.5) > 0 > ftpp(0.5) and ftpp(1) < 0 < ftpp(2)); chk('h5 tap f\'\'(-1)', ftpp(-1), 2*exp(-0.5), 1e-12)
hh = lambda x: x/(1 + x*x)
for x in (-2.0, 0.4, 1.5, 3.0):
    chk(f'h5 sketch h\' {x}', (hh(x + 1e-6) - hh(x - 1e-6))/2e-6, (1 - x*x)/(1 + x*x)**2, 1e-7); chk(f'h5 sketch h\'\' {x}', (hh(x + 1e-4) - 2*hh(x) + hh(x - 1e-4))/1e-8, 2*x*(x*x - 3)/(1 + x*x)**3, 1e-5)
chk('h5 sketch peak', hh(1), 0.5); chk('h5 delta bounds', [0.5*5, round(0.3*13, 9), round(0.7*13, 9)], [2.5, 3.9, 9.1])

# ----------------------------------------------------------------------------------------------- problems-4
I = {it['id']: it for it in L('problems-4')['items']}
pp = I['p-spread-quote']['parts']; R = lambda s: 900*s/(2 + s)**2; Rp = lambda s: 900*(2 - s)/(2 + s)**3
for s in (0.3, 1.0, 2.7): chk(f'p4 spread R\' {s}', (R(s + 1e-6) - R(s - 1e-6))/2e-6, Rp(s), 1e-5)
ss = np.linspace(0, 50, 500001); key('p4 spread best', pp[1]['widget'], float(ss[np.argmax(R(ss))]), 1e-4); slip('p4 spread best', pp[1]['widget'], 'pole', -2)
w = pp[2]['widget']; key('p4 spread revenue', w, R(2)); slip('p4 spread revenue', w, 'no-s', 900/16); slip('p4 spread revenue', w, 'bottom-unsquared', 900*2/4); slip('p4 spread revenue', w, 'slope', Rp(2))
w = pp[3]['widget']; ss = np.linspace(0, 1, 10001); key('p4 spread capped', w, float(R(ss).max())); slip('p4 spread capped', w, 'ignored-cap', R(2)); slip('p4 spread capped', w, 'slope', Rp(1)); slip('p4 spread capped', w, 'start', R(0))
w = pp[4]['widget']; key('p4 spread estimate', w, Rp(1)*0.25); slip('p4 spread estimate', w, 'true-gain', R(1.25) - R(1)); slip('p4 spread estimate', w, 'full-cap', Rp(1)*1.25); slip('p4 spread estimate', w, 'sign', -Rp(1)*0.25); distinct('p4 spread estimate', w)
true('p4 spread concave between 1 and 1.25', R(1.25) < R(1) + Rp(1)*0.25)
pp = I['p-signal-decay']['parts']; Nn = lambda t: 60*ln(1 + t) - 3*t
w = pp[0]['widget']; key('p4 signal start', w, Nn(1e-7)/1e-7, 1e-4); slip('p4 signal start', w, 'no-cost', 60); slip('p4 signal start', w, 'cost-sign', 63)
w = pp[1]['widget']; key('p4 signal long run', w, Nn(1e12)/1e12, 1e-6); slip('p4 signal long run', w, 'start', 57); slip('p4 signal long run', w, 'cost-sign', 3)
w = pp[2]['widget']; ts = np.arange(0, 200); key('p4 signal day', w, int(ts[np.argmax([Nn(t) for t in ts])])); slip('p4 signal day', w, 'dropped-one', 60/3)
w = pp[3]['widget']; key('p4 signal profit', w, Nn(19)); slip('p4 signal profit', w, 'dropped-one', Nn(20)); slip('p4 signal profit', w, 'no-cost', 60*ln(20)); slip('p4 signal profit', w, 'log-ten', 60*math.log10(20) - 57); chk('p4 ln 20', ln(20), 2.9957, 5e-5)
pp = I['p-barbell-hedge']['parts']; Vb2 = lambda u: 50*exp(-2*u) + 50*exp(-8*u) - 100*exp(-5*u)
for u in (-0.02, 0.0, 0.03): chk(f'p4 barbell V\' {u}', (Vb2(u + 1e-6) - Vb2(u - 1e-6))/2e-6, -100*exp(-2*u) - 400*exp(-8*u) + 500*exp(-5*u), 1e-5)
w = pp[1]['widget']; key('p4 barbell V\'(0)', w, -100 - 400 + 500); slip('p4 barbell V\'(0)', w, 'short-sign', -100 - 400 - 500)
w = pp[2]['widget']; key('p4 barbell V\'\'(0)', w, 50*4 + 50*64 - 100*25); slip('p4 barbell V\'\'(0)', w, 'short-sign', 200 + 3200 + 2500); slip('p4 barbell V\'\'(0)', w, 'sign', -900); slip('p4 barbell V\'\'(0)', w, 'first-power', 0)
w = pp[3]['widget']; key('p4 barbell V(0.01)', w, 1000*Vb2(0.01)); slip('p4 barbell V(0.01)', w, 'second-order', 1000*0.5*900*0.0001); slip('p4 barbell V(0.01)', w, 'wrong-way', 1000*Vb2(-0.01)); distinct('p4 barbell V(0.01)', w)
chk('p4 barbell terms', [round(50*exp(-0.02), 5), round(50*exp(-0.08), 5), round(100*exp(-0.05), 5)], [49.00993, 46.15582, 95.12294])
us = np.linspace(-1, 1, 20001); true('p4 barbell any shift raises the value', all(Vb2(u) > 0 for u in us if abs(u) > 1e-9))
pp = I['p-level-annuity']['parts']; An = lambda r: (1 - exp(-10*r))/r
w = pp[0]['widget']; key('p4 annuity limit', w, An(1e-9), 1e-6); slip('p4 annuity limit', w, 'upside-down', 1/10); slip('p4 annuity limit', w, 'lost-inner', 1)
for r_ in (0.01, 0.2): chk(f'p4 annuity A\' {r_}', (An(r_ + 1e-6) - An(r_ - 1e-6))/2e-6, (10*r_*exp(-10*r_) - (1 - exp(-10*r_)))/r_**2, 1e-5)
w = pp[2]['widget']; key('p4 annuity slope', w, (An(1e-4) - An(-1e-4))/2e-4, 1e-4); slip('p4 annuity slope', w, 'no-two', -100); slip('p4 annuity slope', w, 'sign', 50); slip('p4 annuity slope', w, 'value', 10)
w = pp[3]['widget']; key('p4 annuity tangent', w, 10 - 50*0.02); slip('p4 annuity tangent', w, 'carried-no-two', 10 - 100*0.02); slip('p4 annuity tangent', w, 'sign', 11); slip('p4 annuity tangent', w, 'change-only', -1)
w = pp[4]['widget']; key('p4 annuity true', w, An(0.02)); slip('p4 annuity true', w, 'tangent', 9); slip('p4 annuity true', w, 'lost-ten', (1 - exp(-0.02))/0.02); slip('p4 annuity true', w, 'no-divide', 1 - exp(-0.2)); chk('p4 e^-0.2', exp(-0.2), 0.818731, 5e-7)

# ----------------------------------------------------------------------------------------------- problems-5
I = {it['id']: it for it in L('problems-5')['items']}
pp = I['p-camera-pan']['parts']
for x in (-10.0, 25.0, 40.0): chk(f'p5 camera key {x}', (math.atan((x + 1e-5)/30) - math.atan((x - 1e-5)/30))/2e-5, 30/(900 + x*x), 1e-8)
w = pp[1]['widget']; key('p5 camera rate', w, 30/(900 + 1600)*20); slip('p5 camera rate', w, 'no-speed', 30/2500); slip('p5 camera rate', w, 'lost-inner', 900/2500*20); slip('p5 camera rate', w, 'divided', 30/2500/20)
w = pp[2]['widget']; key('p5 camera average', w, (math.atan(1) - math.atan(-1))/3); slip('p5 camera average', w, 'half-sweep', math.atan(1)/3); slip('p5 camera average', w, 'per-metre', (pi/2)/60); slip('p5 camera average', w, 'degrees', 90/3); chk('p5 camera time', 60/20, 3)
w = pp[3]['widget']; key('p5 camera mvt', w, sqrt(3600/pi - 900)); slip('p5 camera mvt', w, 'carried-half', sqrt(7200/pi - 900)); slip('p5 camera mvt', w, 'time', sqrt(3600/pi - 900)/20); chk('p5 camera x^2', 3600/pi - 900, 245.92, 0.005); chk('p5 camera rate at 0', 600/900, 0.667, 5e-4)
pp = I['p-app-adoption']['parts']; Nt = lambda t: 1000/(1 + 9*exp(-t))
for t in (0.0, 1.3, 4.0): chk(f'p5 logistic ode {t}', (Nt(t + 1e-6) - Nt(t - 1e-6))/2e-6, Nt(t)*(1000 - Nt(t))/1000, 1e-5)
chk('p5 app start', Nt(0), 100)
w = pp[0]['widget']; key('p5 app rate', w, 200*800/1000); slip('p5 app rate', w, 'no-thousand', 200*800); slip('p5 app rate', w, 'one-factor', 200)
t200 = optimize.brentq(lambda t: Nt(t) - 200, 0, 10); w = pp[1]['widget']
key('p5 app N\'\'', w, (Nt(t200 + 1e-4) - 2*Nt(t200) + Nt(t200 - 1e-4))/1e-8, 1e-3); slip('p5 app N\'\'', w, 'no-rate', (1000 - 400)/1000); slip('p5 app N\'\'', w, 'one-term', 160*800/1000)
w = pp[2]['widget']; key('p5 app inflection', w, Nt(ln(9)), 1e-9); chk('p5 app ln 9', ln(9), 2.2, 0.05)
w = pp[3]['widget']; ts = np.linspace(0, 12, 120001); nn = 1000/(1 + 9*np.exp(-ts)); key('p5 app top rate', w, float((nn*(1000 - nn)/1000).max()), 1e-6); slip('p5 app top rate', w, 'users', 500); slip('p5 app top rate', w, 'no-thousand', 250000)
w = pp[4]['widget']; key('p5 app bound', w, 800/250); slip('p5 app bound', w, 'actual', optimize.brentq(lambda t: Nt(t) - 900, 0, 20)); slip('p5 app bound', w, 'from-zero', 900/250); slip('p5 app bound', w, 'carried-users', 800/500); chk('p5 ln 81', ln(81), 4.39, 0.005)
pp = I['p-impact-curve']['parts']; pq = lambda q_: 2*math.atan(q_/500); pqp = lambda q_: 1000/(250000 + q_*q_)
for q_ in (-300.0, 100.0, 500.0): chk(f'p5 impact key {q_}', (pq(q_ + 1e-3) - pq(q_ - 1e-3))/2e-3, pqp(q_), 1e-10)
w = pp[1]['widget']; key('p5 impact rate', w, pqp(500)*200); slip('p5 impact rate', w, 'no-rate', pqp(500)); slip('p5 impact rate', w, 'lost-inner', 500000/500000*200); slip('p5 impact rate', w, 'no-two', 500/500000*200)
for q_ in (-200.0, 300.0): chk(f'p5 impact p\'\' {q_}', (pqp(q_ + 1e-3) - pqp(q_ - 1e-3))/2e-3, -2000*q_/(250000 + q_*q_)**2, 1e-12)
chk('p5 impact p\'\'(500)', -2000*500/(500000**2), -1e6/2.5e11, 1e-18)
w = pp[3]['widget']; q1 = 500*math.tan(0.5); chk('p5 impact q(1)', q1, 273.15, 0.005); key('p5 impact inverse', w, 1/pqp(q1)); chk('p5 impact inverse numeric', (500*math.tan((1 + 1e-6)/2) - 500*math.tan((1 - 1e-6)/2))/2e-6, 1/pqp(q1), 1e-4)
slip('p5 impact inverse', w, 'at-y', 1/pqp(1)); slip('p5 impact inverse', w, 'at-500', 1/pqp(500)); slip('p5 impact inverse', w, 'not-inverted', pqp(q1)); chk('p5 impact p(500)', pq(500), pi/2, 1e-12)

# ----------------------------------------------------------------------------------------------- fluency l13
fam = {x['id']: x for x in L('fluency-l13-peaks-and-troughs')['families']}
def rng_(v): return v['pick'] if 'pick' in v else list(range(v['int'][0], v['int'][1] + 1))
def jsmod(a, b): return math.fmod(a, b)
cnt = {'max': 0, 'min': 0, 'val': 0, 'closed': 0}
def cubic(ka, r, g, dd):
    kb = -3*ka*(2*r + g)/2; kc = 3*ka*r*(r + g)
    return kb, kc, (lambda x: ka*x**3 + kb*x*x + kc*x + dd), (lambda x: 3*ka*x*x + 2*kb*x + kc), (lambda x: 6*ka*x + 2*kb)
for which in ('local-maximum', 'local-minimum'):
    v = fam[which]['vars']
    for ka, r, g, dd in itertools.product(rng_(v['ka']), rng_(v['r']), rng_(v['g']), rng_(v['d'])):
        sg = ka/abs(ka); mx = r + g/2 - sg*g/2; mn = r + g/2 + sg*g/2
        ans, oth = (mx, mn) if which == 'local-maximum' else (mn, mx)
        if jsmod(ka*(2*r + g), 2) != 0 or r + g > 4 or ans == 0 or oth == -ans: continue
        kb, kc, F, F1, F2 = cubic(ka, r, g, dd); cnt['max' if which == 'local-maximum' else 'min'] += 1
        ok = kb == int(kb) and F1(r) == 0 and F1(r + g) == 0 and F1(ans) == 0 and (F2(ans) < 0 if which == 'local-maximum' else F2(ans) > 0)
        ok = ok and (F2(oth) > 0 if which == 'local-maximum' else F2(oth) < 0) and len({ans, oth, -ans}) == 3
        fppc = 6*ka*ans - 3*ka*(2*r + g); ok = ok and fppc == F2(ans)
        if not ok: fails.append(f'fluency {which} instance {(ka, r, g, dd)}'); break
v = fam['minimum-value']['vars']
for ka, r, g, dd in itertools.product(rng_(v['ka']), rng_(v['r']), rng_(v['g']), rng_(v['d'])):
    kb, kc, F, F1, F2 = cubic(ka, r, g, dd); mx = r + g/2 - ka*g/2; mn = r + g/2 + ka*g/2
    if r + g > 3 or F(mn) == mn or F(mx) == mn: continue
    cnt['val'] += 1
    if not (F1(mn) == 0 and F2(mn) > 0 and F2(mx) < 0 and len({F(mn), mn, F(mx)}) == 3): fails.append(f'fluency minimum-value instance {(ka, r, g, dd)}'); break
v = fam['closed-interval-maximum']['vars']
for ka, r, g, dd, e1, e2 in itertools.product(rng_(v['ka']), rng_(v['r']), rng_(v['g']), rng_(v['d']), rng_(v['e1']), rng_(v['e2'])):
    kb, kc, F, F1, F2 = cubic(ka, r, g, dd); s_ = r + g; lo, hi = r - e1, s_ + e2
    vals = [F(lo), F(r), F(s_), F(hi)]; ans, fmin = max(vals), min(vals); mxx = r if ka > 0 else s_; fmx = F(mxx)
    xa = hi if F(hi) == ans else lo if F(lo) == ans else mxx
    if s_ + e2 > 5 or xa == fmin or not (fmx == ans or xa != fmx): continue
    cnt['closed'] += 1; xs = np.linspace(lo, hi, 4001)
    active = [ans] + ([fmx] if fmx != ans else []) + ([xa] if xa != ans else []) + [fmin]
    if not (ans - 1e-3 < float(F(xs).max()) <= ans + 1e-9 and F2(mxx) < 0 and F(xa) == ans and len(set(active)) == len(active) and lo < r < s_ < hi):
        fails.append(f'fluency closed-interval instance {(ka, r, g, dd, e1, e2)}'); break
true('fluency families all have instances', all(c > 20 for c in cnt.values()))


# ----------------------------------------------------------------------------------------------- claims behind the findings
# finding 1: homework-4 h-long-kelly (d) "Over-betting is far more costly than under-betting"
gu, go = Gh(0.05), Gh(0.15)
true('Kelly: equal errors either side of f* cost almost the same', abs((Gh(0.1) - gu) - (Gh(0.1) - go)) < 0.02*(Gh(0.1) - gu))
true('Kelly: staking nothing and staking twice Kelly both give about no growth', abs(Gh(0.0)) < 1e-12 and abs(Gh(0.2)) < 2e-4)
true('Kelly: only beyond twice Kelly does over-betting lose money', Gh(0.25) < 0 and Gh(0.3) < 0 and min(Gh(x) for x in np.linspace(0, 0.1, 11)) >= 0)
if abs((Gh(0.1) - gu)/(Gh(0.1) - go) - 1) < 0.02:
    note(f'FINDING homework-4 h-long-kelly (d): half Kelly loses {Gh(0.1) - gu:.6f} of growth and one and a half Kelly {Gh(0.1) - go:.6f}; "far more costly" holds only past twice Kelly')
# finding 3: l13 S9 byKey.inverse-vol "Minimum variance weights by inverse variance" needs zero correlation
rho = 0.5; cov = rho*0.2*0.3; wmv = (0.09 - cov)/(0.04 + 0.09 - 2*cov)
za = rng.normal(0, 1, 400000); zb = rho*za + sqrt(1 - rho*rho)*rng.normal(0, 1, 400000); ac, bc = 0.2*za, 0.3*zb
svc = np.array([np.var(w_*ac + (1 - w_)*bc) for w_ in grid])
true('correlated stocks: MC minimum is not at the inverse-variance weight', abs(grid[svc.argmin()] - wmv) <= 0.03 and abs(wmv - 9/13) > 0.1)
note(f'FINDING l13 S9 byKey.inverse-vol: with correlation 0.5 the minimum-variance weight is {wmv:.3f} (MC {grid[svc.argmin()]:.2f}), not the inverse-variance {9/13:.3f}; the line needs "for uncorrelated stocks"')
# finding 4: problems-4 barbell: a zero-cost book that gains on every parallel shift
true('barbell: zero cost today', abs(Vb2(0)) < 1e-12)
note('FINDING problems-4 p-barbell-hedge part 4: V(0) = 0 and V(u) > 0 for every u != 0, an arbitrage inside the parallel-shift model; the explain line states the gain without that condition')
# a twist (2-year down 1 point, 8-year up 1 point, 5-year unchanged) loses money on the same book
true('barbell: a twist can lose', 50*exp(-2*-0.01) + 50*exp(-8*0.01) - 100 < 0)
# finding 5: problems-4 spread part 2 explain: wider quotes raise revenue below 2 pence
true('spread: widening raises revenue below 2 and lowers it above', R(1.5) > R(1.0) and R(3.0) < R(2.5))
# finding 6: problems-4 spread part 1 wrong product-of-derivatives: which two derivatives
sv_ = 1.3; true('spread: u\'v\' with u = 900s, v = (2+s)^2 is not the stored wrong form', abs(900*2*(2 + sv_) - (-1800/(2 + sv_)**3)) > 1)
true('spread: the stored form is 900 times the derivative of (2+s)^-2', abs(900*(-2)*(2 + sv_)**-3 - (-1800/(2 + sv_)**3)) < 1e-12)
# accept forms of the expression widgets, at test points
for x in (0.7, 2.0, 5.5):
    chk(f'accept l14 S3 {x}', (x**3 + 128000)/x, x*x + 128000/x, 1e-6); chk(f'accept l15 S2 {x}', -520*(1 + x)**-6, (-104*5)/(1 + x)**6, 1e-12)
    chk(f'accept p4 spread {x}', 900/(2 + x)**2 - 1800*x/(2 + x)**3, Rp(x), 1e-9); chk(f'accept p4 spread b {x}', (1800 - 900*x)/(2 + x)**3, Rp(x), 1e-9)
    chk(f'accept p4 annuity {x}', ((10*x + 1)*exp(-10*x) - 1)/x**2, (10*x*exp(-10*x) - (1 - exp(-10*x)))/x**2, 1e-12)
    chk(f'accept p4 annuity b {x}', 10*exp(-10*x)/x - (1 - exp(-10*x))/x**2, (10*x*exp(-10*x) - (1 - exp(-10*x)))/x**2, 1e-12)
    chk(f'accept r5 arctan {x}', 1/(3*(1 + x*x/9)), 3/(9 + x*x), 1e-12); chk(f'accept r5 arctan b {x}', (1/3)/(1 + (x/3)**2), 3/(9 + x*x), 1e-12)
    chk(f'accept p5 camera {x}', 1/(30*(1 + x*x/900)), 30/(900 + x*x), 1e-12); chk(f'accept p5 impact {x}', 2/(500*(1 + x*x/250000)), pqp(x), 1e-15)
    chk(f'accept l20 S11 {x}', -(1 - x*x)*exp(-x*x/2), (x*x - 1)*exp(-x*x/2), 1e-12)
for x in (0.3, 1.1, 1.9): chk(f'accept l19 q1 {x}', 1/(2*sqrt(1 - x*x/4)), 1/sqrt(4 - x*x), 1e-12)
# wrong[] expression forms are not equal to their keys
x = 0.9
true('wrong forms differ from keys', all(abs(a - b) > 1e-6 for a, b in (
    (x*x + 32000/x, x*x + 128000/x), (2*x*x + 128000/x, x*x + 128000/x), (-520/(1+x)**4, -520/(1+x)**6), (-104/(1+x)**6, -520/(1+x)**6),
    (1/(1 - x*x), 1/(1 + x*x)), (1/sqrt(1 + x*x), 1/(1 + x*x)), (1/(1 + 4*x*x), 2/(1 + 4*x*x)), (2/(1 + 2*x*x), 2/(1 + 4*x*x)), (2/(1 + x*x), 2/(1 + 4*x*x)),
    ((1 - x*x)*nb(x), (x*x - 1)*nb(x)), (-x*nb(x), (x*x - 1)*nb(x)), (x*x*nb(x), (x*x - 1)*nb(x)), (1/(1 + x*x), -1/(1 + x*x)), (1/(1 + 1/x**2), -1/(1 + x*x)))))



# ----------------------------------------------------------------------------------------------- remaining slips
slip('l14 S2', L('l14-best-value')['screens'][2]['widget'], 'quarter', 30/4)
slip('l16 S0', L('l16-both-to-zero')['screens'][0]['widget'], 'e', e)
Q = L('l16-both-to-zero')['quiz']
slip('l16 q0', Q[0]['widget'], 'no-chain', exp(4*0)/1); slip('l16 q1', Q[1]['widget'], 'quotient', 1)          # d/dx (x + 3) = 1
slip('l16 q2', Q[2]['widget'], 'one', (1 + 0)/1); slip('l16 q3', Q[3]['widget'], 'no-chain', exp(0.06*0)/1)
I = {it['id']: it for it in L('review-4')['items']}
slip('r4 sin5x', I['r-sin5x']['widget'], 'no-chain', math.cos(0)/1); slip('r4 compound', I['r-compound-10']['widget'], 'one', 1.0**50)
I = {it['id']: it for it in L('review-5')['items']}
slip('r5 inflections', I['r-quintic-infl']['widget'], 'two', len({0, 3}))
slip('p4 signal day', L('problems-4')['items'][1]['parts'][2]['widget'], 'start-rate', 60 - 3)
pp = L('problems-5')['items'][1]['parts']; slip('p5 app inflection', pp[2]['widget'], 'cap', 1000); slip('p5 app inflection', pp[2]['widget'], 'start', Nt(0))

# ----------------------------------------------------------------------------------------------- coverage and precision scan
import re
def units(dd):
    for k in ('screens', 'quiz', 'items'):
        for i, u in enumerate(dd.get(k, [])):
            if 'parts' in u:
                for j, p_ in enumerate(u['parts']): yield f'{k}[{i}].parts[{j}]', p_
            else: yield f'{k}[{i}]', u
n_num = n_wrong = 0; uncovered = []; unstated = []
for name in ('l13-peaks-and-troughs', 'l14-best-value', 'l15-sensitivity', 'l16-both-to-zero', 'l17-somewhere-in-between', 'l18-rates-in-step', 'l19-running-backwards',
             'l20-which-way-it-bends', 'review-4', 'review-5', 'homework-4', 'homework-5', 'problems-4', 'problems-5'):
    for path, u in units(L(name)):
        w = u.get('widget', {})
        if w.get('kind') != 'numeric': continue
        n_num += 1
        for x_ in w.get('wrong', []):
            n_wrong += 1
            trivial = x_['value'] == 0 or x_['value'] == -w['answer']          # read 0/0 as 0, or a sign slip: nothing to recompute
            if (id(w), x_['id']) not in COVERED and not trivial: uncovered.append(f'{name} {path} {x_["id"]}')
        a_, t_ = w['answer'], w['tol']['abs']
        asks = re.search(r'decimal|penny|nearest|whole', u.get('question', '') + ' ' + u.get('prose', ''))
        if abs(round(a_, 2) - a_) > t_ + 1e-12 and abs(round(a_, 3) - a_) > 1e-12 and not asks: unstated.append(f'{name} {path} key {a_} tol {t_}')
true('every numeric wrong[] value is recomputed above (or is 0 or the sign slip)', not uncovered)
if uncovered: print('UNCOVERED', uncovered)
note(f'scan: {n_num} numeric widgets, {n_wrong} numeric wrong[] values; non-terminating keys whose 2 d.p. rounding is outside the band with no precision asked: {unstated}')

# ----------------------------------------------------------------------------------------------- report
print(f'{n_checks} checks, {len(fails)} failing; fluency instances checked {cnt}')
for s_ in notes: print(s_)
for s_ in fails: print('FAIL', s_)
sys.exit(1 if fails else 0)
