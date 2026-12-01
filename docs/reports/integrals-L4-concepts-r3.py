#!/usr/bin/env python3
"""Concept audit, integrals level 4, round 3 (blind).
Recomputes every graded key, numeric slip, printed table figure and empirical claim in
l14 to l17, review-4, homework-4, problems-4 and fluency-l14. Exits 0 on correct content.
Run: <venv>/bin/python docs/reports/integrals-L4-concepts-r3.py
"""
import json, math, os, sys, random
import numpy as np
from scipy import integrate, stats, special

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'app', 'content', 'courses', 'integrals')
def load(n): return json.load(open(os.path.join(ROOT, n + '.json')))
L14, L15, L16, L17 = load('l14-splitting-fractions'), load('l15-circles-and-powers'), load('l16-infinite-height'), load('l17-solids-of-revolution')
REV, HW, PR, FL = load('review-4'), load('homework-4'), load('problems-4'), load('fluency-l14-splitting-fractions')
fails = []; n_checks = 0
def ck(name, ok, detail=''):
    global n_checks; n_checks += 1
    if not ok: fails.append(name + ' ' + str(detail)); print('FAIL', name, detail)
def near(name, got, want, tol=6e-4):
    ck(name, abs(got - want) <= tol, f'got {got!r} want {want!r}')
pi, ln, sqrt = math.pi, math.log, math.sqrt
Q = lambda f, a, b: integrate.quad(f, a, b, limit=200)[0]

SEEN = [0]
def key(w): return w['answer']
def slips(w): return {x['id']: x['value'] for x in w.get('wrong', []) if 'value' in x}
def widget(doc, kind, i):
    if kind == 's': return doc['screens'][i]['widget']
    if kind == 'q': return doc['quiz'][i]['widget']
    return doc['items'][i]['widget']
def chk(tag, w, truth, slipmap, tol=6e-4):
    """Key against an independent value; every slip against the mistake its feedback names."""
    near(tag + ' key', key(w), truth, tol)
    s = slips(w); SEEN[0] += len(s)
    ck(tag + ' slip ids', set(s) == set(slipmap), f'{sorted(s)} vs {sorted(slipmap)}')
    for k, v in slipmap.items():
        if k in s: near(f'{tag} slip {k}', s[k], v, tol)

# ---------------- l14 ----------------
f = lambda x: 1/(x*x - 1)
chk('l14 s2', widget(L14,'s',2), -0.5, {'sign': 0.5, 'flipped': -2})
chk('l14 s3', widget(L14,'s',3), Q(f,2,3), {'log-of-bottom': ln(8)-ln(3), 'lost-half': ln(1.5),
    'plus-sign': 0.5*(ln(2)+ln(4)) - 0.5*(ln(1)+ln(3))})
near('l14 s3 = half ln 3/2', Q(f,2,3), 0.5*ln(1.5), 1e-9)
x0 = 2.3; u0 = x0*x0 - 1
near('l14 s0 sub form', 1/(x0*x0-1), (1/(2*u0*sqrt(u0+1)))*2*x0, 1e-12)
near('l14 s0 parts form', Q(f,2,3), (3/8 - 2/3) + Q(lambda x: 2*x*x/(x*x-1)**2, 2, 3), 1e-9)
for x in (1.5, 2, 4): near('l14 s1 split', 0.5/(x-1) - 0.5/(x+1), f(x), 1e-12)
ck('l14 s1 answer', widget(L14,'s',1)['answer'] == {'A': 0.5, 'B': -0.5})
for x in (0.5, 1, 3): near('l14 s4 split', -1/x + 1/x**2 + 1/(x+1), 1/(x*x*(x+1)), 1e-12)
ck('l14 s4 answer', widget(L14,'s',4)['answer'] == -1)
near('l14 s4 gap at A=0 is 1/x', (1/4 + 1/3) - 1/(4*3), 1/2, 1e-12)
for x in (0.7, 2): near('l14 s5 split', 1/x - x/(x*x+1), 1/(x*(x*x+1)), 1e-12)
near('l14 s5 antiderivative', (ln(3) - 0.5*ln(10)) - (ln(1) - 0.5*ln(2)), Q(lambda x: 1/(x*(x*x+1)), 1, 3), 1e-9)
g = lambda x: (x*x+1)/(x*x-1)
chk('l14 s6', widget(L14,'s',6), Q(g,2,3), {'no-division': ln(1.5), 'whole-part': 1})
near('l14 s6 gap seg low', 1/3 - 1/5, 0.1333, 1e-4); near('l14 s6 gap seg high', g(4), 1.1333, 1e-4)
near('l14 s6 cover-up A', (1+1)/(1+1), 1, 0); near('l14 s6 cover-up B', (1+1)/(-1-1), -1, 0)
ck('l14 s7 five constants', [o['id'] for o in widget(L14,'s',7)['options'] if o.get('correct')] == ['five'] and 1+2+2 == 5)
lo = lambda p: ln(p/(1-p))
chk('l14 s9', widget(L14,'s',9), lo(0.8)-lo(0.2), {'one-side': ln(4), 'sign-slip': ln(.8*.2)-ln(.2*.8)}, 1e-3)
near('l14 s9 integral', Q(lambda p: 1/(p*(1-p)), .2, .8), 2*ln(4), 1e-9)
chk('l14 s10', widget(L14,'s',10), ln(9)/0.5, {'forgot-k': ln(9), 'times-k': ln(9)*0.5, 'ratio': ln(5)/0.5}, 1e-2)
s = lambda t: 1/(1+9*math.exp(-0.5*t))
near('l14 s10 s(0)', s(0), 0.1, 1e-12); near('l14 s10 s(T)', s(ln(9)/0.5), 0.5, 1e-12)
h = 1e-6; t0 = 2.0; near('l14 s10 ode', (s(t0+h)-s(t0-h))/(2*h), 0.5*s(t0)*(1-s(t0)), 1e-8)
# finding 4: under logistic growth the odds grow exponentially (steady percentage rate), not linearly
odds = lambda t: s(t)/(1-s(t))
near('l14 s10 odds grow by a constant factor per month', odds(3)/odds(2), math.exp(0.5), 1e-9)
ck('l14 s10 odds do not rise by a constant amount', abs((odds(3)-odds(2)) - (odds(2)-odds(1))) > 0.05)
chk('l14 q0', widget(L14,'q',0), Q(lambda x: 1/(x*(x+1)),1,2), {'log-of-bottom': ln(6)-ln(2), 'one-piece': ln(2)})
chk('l14 q3', widget(L14,'q',3), Q(lambda x: (3*x+5)/((x+1)*(x+2)),0,1), {'first-only': 2*ln(2), 'swapped': ln(2)+2*ln(1.5)})
near('l14 q3 = ln 6', Q(lambda x: (3*x+5)/((x+1)*(x+2)),0,1), ln(6), 1e-9)

# ---------------- l15 ----------------
c = lambda x: sqrt(max(0.0, 1 - x*x))
def trap(fn, a, b, n):
    hh = (b-a)/n; return sum(hh*(fn(a+i*hh)+fn(a+(i+1)*hh))/2 for i in range(n))
errs = []
for r in L15['screens'][0]['canvas']['params']['rows']:
    n = int(r[0]); T = trap(c, 0, 1, n); errs.append(pi/4 - T)
    near(f'l15 s0 T_{n}', float(r[1]), T, 6e-5); near(f'l15 s0 err_{n}', float(r[2]), pi/4 - T, 6e-5)
for a, b in zip(errs, errs[1:]): ck('l15 s0 ratio about 2.8', 2.7 < a/b < 2.9, a/b)
near('l15 s0 parts identity', Q(lambda x: x*x/sqrt(1-x*x), 0, 0.9), Q(lambda x: 1/sqrt(1-x*x), 0, 0.9) - Q(c, 0, 0.9), 1e-9)
near('l15 s1 P.x', math.sin(0.8), 0.7174, 5e-5); near('l15 s1 P.y', math.cos(0.8), 0.6967, 5e-5); near('l15 s1 1-sin', 1-math.sin(0.8), 0.283, 5e-4)
chk('l15 s2', widget(L15,'s',2), Q(lambda x: math.sin(x)**2, 0, pi), {'box': pi, 'quarter': pi/4, 'power-rule': math.sin(pi)**3/3 - 0})
F3 = lambda x: -math.cos(x) + math.cos(x)**3/3
near('l15 s3 antiderivative', F3(1.3)-F3(0.2), Q(lambda x: math.sin(x)**3, 0.2, 1.3), 1e-9)
chk('l15 s4', widget(L15,'s',4), Q(lambda t: math.cos(t)**2, 0, pi/2), {'forgot-half': pi/2, 'forgot-dx': 1})
near('l15 s4 quarter disc', Q(c, 0, 1), pi/4, 1e-8)
chk('l15 s5', widget(L15,'s',5), Q(lambda x: 1/(1+x*x), 0, sqrt(3)), {'just-dx': sqrt(3), 'log': 0.5*ln(4)})
chk('l15 s6', widget(L15,'s',6), Q(lambda x: 1/sqrt(4-x*x), 0, 1), {'forgot-a': math.asin(1), 'extra-half': pi/12})
G = lambda t: t/2 + math.sin(2*t)/4
chk('l15 s7', widget(L15,'s',7), Q(c, 0, sqrt(3)/2), {'kept-limits': G(sqrt(3)/2), 'forgot-dx': math.sin(pi/3)})
near('l15 s7 closed form', pi/6 + sqrt(3)/8, Q(c, 0, sqrt(3)/2), 1e-9)
# finding 1: sec is 1/cos and tan' = 1/cos^2 (the facts l15 uses without stating)
th = 0.7; near('sec^2 = 1 + tan^2 with sec = 1/cos', 1/math.cos(th)**2, 1 + math.tan(th)**2, 1e-12)
near("tan' = 1/cos^2", (math.tan(th+1e-6)-math.tan(th-1e-6))/2e-6, 1/math.cos(th)**2, 1e-6)
cau = lambda x: 1/(pi*(1+x*x))
chk('l15 s10', widget(L15,'s',10), Q(cau,-1,1), {'normal-habit': stats.norm.cdf(1)-stats.norm.cdf(-1), 'one-side': 0.25, 'no-pi': pi/2}, 1e-3)
near('l15 s10 total area', integrate.quad(cau, -np.inf, np.inf)[0], 1, 1e-9)
sig = 1/stats.norm.ppf(0.75)
ck('l15 s10 normal beyond 5 under 0.1%', 2*stats.norm.sf(5/sig) < 0.001, 2*stats.norm.sf(5/sig))
near('l15 s10 Cauchy beyond 5', 2*stats.cauchy.sf(5), 0.126, 5e-4)
for r in L15['screens'][11]['canvas']['params']['rows']:
    b = float(r[0].replace(',', '')); near(f'l15 s11 row {b}', float(r[1]), ln(1+b*b)/(2*pi), 6e-5)
near('l15 s11 step', ln(10)/pi, 0.733, 5e-4)
chk('l15 q0', widget(L15,'q',0), Q(lambda x: math.sin(x)**3, 0, pi/2), {'power-rule': 0.25, 'no-third': (-0+0) - (-1+1), 'whole-arch': 4/3})
chk('l15 q3', widget(L15,'q',3), Q(lambda x: 1/(4+x*x), 0, 2), {'forgot-half': pi/4, 'no-a': math.atan(2)})
# empirical: Cauchy sample means do not settle (l15 s11 and homework model (c))
rng = np.random.default_rng(14)
m = stats.cauchy.rvs(size=(4000, 2000), random_state=rng).mean(axis=1)
q1, q3 = np.quantile(m, [.25, .75])
ck('MC mean of 2000 Cauchy draws is still Cauchy (quartiles near -1, +1)', abs(q1+1) < 0.12 and abs(q3-1) < 0.12, (q1, q3))
zm = rng.standard_normal((4000, 2000)).mean(axis=1)
ck('MC contrast: normal means shrink', np.quantile(zm, .75) < 0.03)

# ---------------- l16 ----------------
near('l16 s0 caption 0.0001', 2-2*sqrt(0.0001), 1.98, 1e-9); near('l16 s0 0.1', 2-2*sqrt(0.1), 1.3675, 5e-5); near('l16 s0 0.001', 2-2*sqrt(0.001), 1.9368, 5e-5)
stops = L16['screens'][0]['canvas']['controls'][0]['stops']
ck('l16 s0 hint stops exist', all(v in stops for v in (0.25, 0.1, 0.01, 0.001, 0.0001)))
chk('l16 s1', widget(L16,'s',1), Q(lambda x: x**(-1/3), 0, 1), {'multiplied': 2/3, 'l11-rule': 1/(1/3 - 1)}, 1e-3)
chk('l16 s2', widget(L16,'s',2), Q(math.log, 0, 1), {'sign': 1, 'forgot-minus-x': 0}, 1e-3)
near('l16 s2 a ln a -> 0', 1e-9*ln(1e-9), 0, 1e-7)
near('l16 s3 exact', Q(lambda x: math.exp(-x)/sqrt(x), 0, 1), sqrt(pi)*special.erf(1), 1e-7)
near('l16 s3 printed', sqrt(pi)*special.erf(1), 1.4936, 5e-5); near('l16 s3 lower', 2/math.e, 0.7358, 5e-5)
def midpoint(fn, a, b, n):
    hh = (b-a)/n; return hh*sum(fn(a+(i+0.5)*hh) for i in range(n))
W = widget(L16,'s',4)
for _t in W['tests']:
    if isinstance(_t['expect'], str): _t['expect'] = float(eval(_t['expect']))
env = {}; exec(W['solution'], env)
for i, t in enumerate(W['tests']):
    near(f'l16 s4 test {i+1}', eval(t['call'], {'midpoint': midpoint, 'math': math}), t['expect'], 1e-9*max(1, abs(t['expect'])))
    near(f'l16 s4 solution test {i+1}', eval(t['call'], env), t['expect'], 1e-9*max(1, abs(t['expect'])))
def first_fail(src):
    e = {}
    try: exec(W.get('prelude', '') + src, e)
    except Exception: return 'load'
    for i, t in enumerate(W['tests']):
        try:
            if not math.isclose(eval(t['call'], e), t['expect'], rel_tol=1e-9): return i+1
        except Exception: return i+1
    return 0
ck('l16 s4 starter fails', first_fail(W['starter']) == 1, first_fail(W['starter']))
for mu in W['mutants']: ck('l16 s4 mutant fails test 1', first_fail(mu['source']) == mu['test'] == 1)
near('l16 s4 left ends', 0.25*(0+.0625+.25+.5625), 0.21875, 0); near('l16 s4 right ends', 0.25*(.0625+.25+.5625+1), 0.46875, 0); near('l16 s4 trap', (0.21875+0.46875)/2, 0.34375, 0)
mine = {  # my own programs: (source, test that must fail first; 0 = passes all)
 'peeks at f(a)': ("def midpoint(f, a, b, n):\n    h=(b-a)/n\n    lo=f(a)\n    return h*sum(f(a+(i+0.5)*h) for i in range(n))\n", 6),
 'ignores a':     ("def midpoint(f, a, b, n):\n    h=(b-a)/n\n    return h*sum(f((i+0.5)*h) for i in range(n))\n", 5),
 'n+1 strips':    ("def midpoint(f, a, b, n):\n    h=(b-a)/n\n    return h*sum(f(a+(i+0.5)*h) for i in range(n+1))\n", 1),
 'no h':          ("def midpoint(f, a, b, n):\n    h=(b-a)/n\n    return sum(f(a+(i+0.5)*h) for i in range(n))\n", 1),
 'floor h':       ("def midpoint(f, a, b, n):\n    h=(b-a)//n\n    return h*sum(f(a+(i+0.5)*h) for i in range(n))\n", 1),
 'left ends':     ("def midpoint(f, a, b, n):\n    h=(b-a)/n\n    return h*sum(f(a+i*h) for i in range(n))\n", 1),
 'running x (correct)': ("def midpoint(f, a, b, n):\n    h=(b-a)/n\n    x=a+h/2\n    t=0.0\n    for _ in range(n):\n        t+=f(x); x+=h\n    return h*t\n", 0),
 'centre as mean of ends (correct)': ("def midpoint(f, a, b, n):\n    h=(b-a)/n\n    t=0.0\n    for i in range(n):\n        l=a+i*h; r=l+h\n        t+=f((l+r)/2)\n    return h*t\n", 0),
}
for nm, (src, want) in mine.items(): ck(f'l16 s4 own program [{nm}] first fail {want}', first_fail(src) == want, first_fail(src))
try:
    (0.0) ** -0.5; ck('l16 s4 console: 0.0**-0.5 raises', False)
except ZeroDivisionError: ck('l16 s4 console error class', True)
isq = lambda x: x**-0.5
for r in L16['screens'][5]['canvas']['params']['rows']:
    n = int(r[0]); M = midpoint(isq, 0, 1, n)
    near(f'l16 s5 M_{n}', float(r[1]), M, 6e-5); near(f'l16 s5 err_{n}', float(r[2]), 2-M, 6e-5)
    ec = abs(math.sin(1) - midpoint(math.cos, 0, 1, n)); unit = 10.0**(-2*len(r[0]))
    ck(f'l16 s5 cos err n={n}', abs(ec - 3.5*unit) < 0.06*unit, ec)
e10, e100, e1000 = (2-midpoint(isq,0,1,n) for n in (10,100,1000))
ck('l16 s5 ratios near sqrt 10', abs(e10/e100-3.16) < 0.02 and abs(e100/e1000-3.17) < 0.02, (e10/e100, e100/e1000))
first = lambda n: 2*sqrt(1/n) - sqrt(2/n)
ck('l16 s5 first strip holds almost all the error', first(100)/e100 > 0.95, first(100)/e100)
near('l16 s5 0.59', 2-sqrt(2), 0.59, 5e-3)
near('l16 s6 caption at 0.02', 1/0.02-1, 49, 1e-9)
chk('l16 s7', widget(L16,'s',7), 2*Q(lambda x: x**-0.5, 0, 1), {'one-half': 2, 'cancel': 0}, 1e-3)
near('l16 s8 table p=3/2 at infinity', integrate.quad(lambda x: x**-1.5, 1, np.inf)[0], 2, 1e-7); near('l16 s8 p=2', integrate.quad(lambda x: x**-2.0, 1, np.inf)[0], 1, 1e-7)
chi = lambda x: x**-0.5*math.exp(-x/2)/sqrt(2*pi)
chk('l16 s10', widget(L16,'s',10), Q(chi,0,1), {'one-side': stats.norm.cdf(1)-0.5, 'no-exp': 2/sqrt(2*pi)}, 1e-3)
near('l16 s10 chi-square(1) cdf', stats.chi2.cdf(1, 1), Q(chi, 0, 1), 1e-7)
zz = rng.standard_normal(400000); ck('MC P(Z^2 <= 1) near 0.6827', abs((zz*zz <= 1).mean() - 0.6827) < 0.004)
arc = lambda x: 1/(pi*sqrt(x*(1-x)))
chk('l16 s11', widget(L16,'s',11), 2/pi*math.asin(sqrt(0.1)), {'uniform-habit': 0.1, 'no-two-pi': math.asin(sqrt(0.1))})
near('l16 s11 quad', Q(arc, 0, 0.1), 2/pi*math.asin(sqrt(0.1)), 1e-7)
# empirical: arcsine law for the share of time a fair walk is positive (Feller vol 1, III.4)
steps = rng.choice(np.array([-1, 1], dtype=np.int8), size=(20000, 2000)); pos = np.cumsum(steps, axis=1, dtype=np.int32)
prev = np.concatenate([np.zeros((20000, 1), dtype=np.int32), pos[:, :-1]], axis=1)
share = ((pos > 0) | ((pos == 0) & (prev > 0))).mean(axis=1)
p10 = (share <= 0.1).mean(); se = sqrt(0.2048*0.7952/20000)
ck('MC arcsine law P(share <= 0.1) near 0.2048, far from uniform 0.1', abs(p10-0.2048) < 5*se + 0.01 and p10 > 0.17, p10)
ck('MC symmetric: P(share >= 0.9)', abs((share >= 0.9).mean() - 0.2048) < 5*se + 0.01, (share >= 0.9).mean())
chk('l16 q0', widget(L16,'q',0), Q(lambda x: x**-0.8, 0, 1), {'l11-rule': 1/(0.8-1), 'p-times': 0.8}, 1e-3)
chk('l16 q2', widget(L16,'q',2), Q(lambda x: x**-0.5, 0, 9), {'no-two': 3, 'no-root': 18}, 1e-3)
near('l16 q3 exact pi/2', Q(lambda x: 1/(sqrt(x)*(1+x)), 0, 1), pi/2, 1e-7)

# ---------------- l17 ----------------
chk('l17 s0', widget(L17,'s',0), pi*(1/36+9/36+25/36), {'right-edges': pi*(1/9+4/9+1), 'no-pi': 35/36, 'whole-cylinder': 3*pi})
chk('l17 s1', widget(L17,'s',1), Q(lambda x: pi*(x/3)**2, 0, 3), {'no-pi': 1, 'not-squared': Q(lambda x: pi*x/3, 0, 3)})
near('l17 s1 12 discs', pi*midpoint(lambda x: (x/3)**2, 0, 3, 12), 3.136, 5e-4)
chk('l17 s2', widget(L17,'s',2), Q(lambda x: pi*x, 0, 4), {'no-pi': 8, 'lost-half': 16*pi}, 1e-2)
chk('l17 s3', widget(L17,'s',3), Q(lambda x: pi*(x*x - x**4), 0, 1), {'squared-gap': Q(lambda x: pi*(x-x*x)**2, 0, 1), 'no-pi': 2/15, 'ignored-hole': pi/3})
chk('l17 s4', widget(L17,'s',4), Q(lambda x: 2*pi*x**3, 0, 1), {'discs-in-x': pi/5, 'lost-two': pi/4, 'no-pi': 0.5})
chk('l17 s5', widget(L17,'s',5), Q(lambda x: pi*x**4, 0, 2), {'squared-integral': pi*(8/3)**2, 'not-squared': pi*8/3}, 1e-2)
c1, c2 = math.hypot(2, 2**1.5), math.hypot(2, 8-2**1.5)
chk('l17 s6', widget(L17,'s',6), c1+c2, {'one-chord': sqrt(80), 'run-plus-rise': 12, 'rise-only': 8})
near('l17 s6 chord 1', c1, 3.4641, 5e-5); near('l17 s6 chord 2', c2, 5.5448, 5e-5)
Ltrue = Q(lambda x: sqrt(1+9*x/4), 0, 4)
chk('l17 s7', widget(L17,'s',7), Ltrue, {'no-one': 8, 'no-root': Q(lambda x: 1+9*x/4, 0, 4)})
near('l17 s7 closed form', 8/27*(10*sqrt(10)-1), Ltrue, 1e-9); ck('l17 s7 chords under curve', c1+c2 < Ltrue)
near('l17 s8 shell volume', Q(lambda x: 2*pi*x*sqrt(x), 0, 4), 80.42, 5e-3)
# finding 5: one solid, both slicings (the cone of s0 and s1), and the two table rows are different solids
near('l17 s9 fix: the cone by shells in y', Q(lambda y: 2*pi*y*(3-3*y), 0, 1), pi, 1e-9)
ck('l17 s8 rows 0 and 1 are different solids', abs(Q(lambda x: pi*x, 0, 4) - Q(lambda x: 2*pi*x*sqrt(x), 0, 4)) > 50)
chk('l17 s10', widget(L17,'s',10), integrate.quad(lambda x: pi/x**2, 1, np.inf)[0], {'no-pi': 1, 'double': 2*pi})
chk('l17 s11', widget(L17,'s',11), integrate.quad(lambda r: 2*pi*r*math.exp(-r*r), 0, np.inf)[0], {'forgot-2pi': 0.5, 'half': pi/2})
near('l17 s11 seg height', math.exp(-0.64), 0.5273, 5e-5)
near('l17 s11 N(0,1/2) density', stats.norm.pdf(0.3, scale=sqrt(.5))*stats.norm.pdf(-0.7, scale=sqrt(.5)), math.exp(-(0.09+0.49))/pi, 1e-12)
chk('l17 q0', widget(L17,'q',0), Q(lambda x: pi*4*x*x, 0, 1), {'not-squared': pi, 'no-pi': 4/3})
near('l17 q1', Q(lambda x: 2*pi*x**4, 0, 1), 1.2566, 5e-5)
chk('l17 q2', widget(L17,'q',2), Q(lambda x: 2*pi*x*(2-x*x), 0, 1), {'discs-in-x': Q(lambda x: pi*(2-x*x)**2, 0, 1), 'lost-two': 3*pi/4})
chk('l17 q3', widget(L17,'q',3), Q(lambda x: sqrt(1+x), 0, 3), {'no-one': Q(sqrt, 0, 3), 'chord': math.hypot(3, 2/3*3**1.5)})

# ---------------- review-4 ----------------
chk('rev 0', widget(REV,'i',0), Q(lambda x: 1/(x*(x+2)), 1, 3), {'lost-half': ln(9/5), 'log-of-bottom': ln(15)-ln(3)})
near('rev 0 accept form', ln(3)-0.5*ln(5), 0.5*ln(9/5), 1e-12)
chk('rev 1', widget(REV,'i',1), stats.cauchy.sf(1), {'half': 0.5, 'three-quarters': 0.75}, 1e-3)
chk('rev 2', widget(REV,'i',2), Q(lambda x: x**-0.75, 0, 4), {'unit-interval': 4, 'l11-rule': -4*sqrt(2)})
chk('rev 3', widget(REV,'i',3), Q(lambda x: 2*pi*x**3, 0, 2), {'discs-in-x': 32*pi/5, 'lost-two': 4*pi}, 1e-2)
chk('rev 6', widget(REV,'i',6), integrate.quad(f, 2, np.inf)[0], {'forgot-lower': 0, 'lost-half': ln(3)})
chk('rev 7', widget(REV,'i',7), Q(lambda x: sqrt(4-x*x), 0, 2), {'kept-limits': 4*G(2), 'forgot-dx': Q(lambda t: 2*math.cos(t), 0, pi/2)})
chk('rev 8', widget(REV,'i',8), Q(lambda x: 1/sqrt(1-x*x), 0, 1), {'area': pi/4, 'whole-circle': pi})

# ---------------- homework-4 ----------------
chk('hw 3', widget(HW,'i',3), Q(lambda x: 2*pi*x*(x-x*x), 0, 1), {'washers-about-x': 2*pi/15, 'lost-two': pi/12})
chk('hw 4', widget(HW,'i',4), Q(lambda x: ln(x)/sqrt(x), 0, 1), {'sign': 4, 'half': -2, 'no-second-term': 0}, 1e-3)
chk('hw 5', widget(HW,'i',5), Q(lambda x: 1/(1+x*x)**2, 0, 1), {'kept-limits': G(1), 'no-extra': pi/8})
near('hw 5 trapezium 32 strips', round(trap(lambda x: 1/(1+x*x)**2, 0, 1, 32), 4), 0.6427, 1e-9)
near('hw 6 A', Q(lambda x: x**-0.99, 0, 1), 100, 1e-3); near('hw 6 C', 1/(1.01-1), 100, 1e-9)
ck('hw 6 keys', sorted(o['id'] for o in widget(HW,'i',6)['options'] if o.get('correct')) == ['a', 'c'])
chk('hw 7', widget(HW,'i',7), 2*ln(19)/0.8, {'half': ln(19)/0.8, 'no-k': 2*ln(19)}, 1e-2)
for b, v in ((10, .73), (100, 1.47), (1e6, 4.40)): near(f'hw 8 model b={b}', ln(1+b*b)/(2*pi), v, 5e-3)
ck('hw 2 slots', all(len(sl['accepts']) == 1 for sl in widget(HW,'i',2)['slots']))
near('hw 2 split', 1/6*(1/(5-3)-1/(5+3)), 1/(25-9), 1e-12)

# ---------------- problems-4 ----------------
P = lambda i, j: PR['items'][i]['parts'][j]['widget']
w = lambda t: 1/(sqrt(t)*(1+sqrt(t))*(2+sqrt(t)))
chk('p0.1', P(0,0), Q(lambda t: 0.5/sqrt(t), 0, 4), {'no-half': 4, 'unit-rule': 1}, 1e-9)
A = lambda u: 2*ln((1+u)/(2+u))
I4 = Q(w, 0, 4); Iinf = Q(w, 0, 1) + integrate.quad(w, 1, np.inf)[0]
chk('p0.3', P(0,2), I4, {'t-limits': A(4)-A(0), 'sign': -I4, 'no-two': I4/2}, 1e-6)
near('p0.3 closed', 2*ln(1.5), I4, 1e-8)
chk('p0.4', P(0,3), Iinf, {'no-two': ln(2), 'sign': -2*ln(2), 'top-only': 0}, 1e-6)
chk('p0.5', P(0,4), I4/Iinf, {'inverse': Iinf/I4, 't-limits': (A(4)-A(0))/(2*ln(2))}, 1e-6)
ck('p0 bound', all((1+sqrt(t))*(2+sqrt(t)) > 2 for t in (1e-9, .1, 3)))
ck('p0 tail t^-1.5', abs(w(1e8)*1e12 - 1) < 1e-3)
V = lambda b: pi*Q(lambda x: 1/sqrt(1-x*x), 0, b)
chk('p1.1', P(1,0), pi*Q(lambda x: (1-x)**-0.5, 0, 1), {'no-pi': 2, 'p-plus': pi/(1+0.5)}, 1e-6)
chk('p1.2', P(1,1), V(0.5), {'x-limits': pi*0.5, 'no-pi': pi/6, 'tan-form': pi*math.atan(0.5)}, 1e-6)
chk('p1.3', P(1,2), V(1), {'no-pi': pi/2, 'tan-form': pi*pi/4, 'x-limits': pi}, 1e-6)
chk('p1.4', P(1,3), math.sin(pi/4), {'half-x': 0.5, 'no-sine': pi/4}, 1e-9)
near('p1.4 half volume', V(sqrt(2)/2), V(1)/2, 1e-7)
ff = lambda x: x/((x+1)*(x+2))
chk('p2.1', P(2,0), 2, {'sign': -2, 'top-one': 1/(-2+1)}, 0)
for x in (0.3, 1.7):
    near('p2 split', -1/(x+1)+2/(x+2), ff(x), 1e-12); near('p2 divide', 1+1/(x+1)-4/(x+2), x*x/((x+1)*(x+2)), 1e-12)
    near('p2 square', 1/(x+1)**2-4/((x+1)*(x+2))+4/(x+2)**2, ff(x)**2, 1e-12)
Vy = 2*pi*Q(lambda x: x*ff(x), 0, 2); Vx = pi*Q(lambda x: ff(x)**2, 0, 2)
chk('p2.2', P(2,1), Vy, {'no-divide': 2*pi*(ln(3)-4*ln(2)), 'no-2pi': Vy/(2*pi), 'disc': Vx}, 1e-6)
chk('p2.3', P(2,2), Vx, {'square-integral': pi*Q(ff,0,2)**2, 'no-square': pi*Q(ff,0,2), 'cross-term': pi*5/3}, 1e-6)
near('p2.3 closed', pi*(5/3+4*ln(2/3)), Vx, 1e-9); near('p2 int f', Q(ff,0,2), ln(4/3), 1e-9)
ck('p2.4 key 15 holds true ratio in tol', abs(Vy/Vx - P(2,3)['answer']) <= P(2,3)['tol']['abs'] and round(Vy/Vx) == 15, Vy/Vx)
s24 = slips(P(2,3)); near('p2.4 inverse', s24['inverse'], Vx/Vy, 1e-6); near('p2.4 sq', s24['square-integral'], Vy/(pi*ln(4/3)**2), 1e-6)
near('p2 max height', ff(sqrt(2)), 0.17, 5e-3)
chk('p3.1', P(3,0), Q(lambda t: math.cos(t)**2, -pi/2, pi/2), {'x-limits': G(4)-G(2), 'no-half': pi, 'quarter': pi/4}, 1e-6)
H = lambda t: -math.cos(t)**3/3
chk('p3.2', P(3,1), Q(lambda t: math.sin(t)*math.cos(t)**2, -pi/2, pi/2), {'half-range': 1/3, 'x-limits': H(4)-H(2)}, 1e-6)
tor = Q(lambda x: 2*pi*x*2*sqrt(max(0, 1-(x-3)**2)), 2, 4)
chk('p3.3', P(3,2), tor, {'no-half': 12*pi*pi, 'no-radius': 2*pi*pi, 'quarter': 3*pi*pi}, 1e-5)
near('p3.3 Pappus', tor, pi*2*pi*3, 1e-6)
chk('p3.5', P(3,4), 100/(2*pi*pi), {'no-half': 100/(4*pi*pi), 'area-times-R': 100/pi}, 1e-6)
near('p3.5 scale', 100/(6*pi*pi), 1.69, 5e-3)

# ---------------- fluency-l14 (sampled identities) ----------------
random.seed(4)
vals = [-4, -3, -2, -1, 1, 2, 3, 4]
for _ in range(400):
    ca, cb = (random.choice([i for i in range(-5, 6) if i]) for _ in range(2))
    a, b = random.choice(vals), random.choice(vals)
    if a == b: continue
    s_, t0_ = ca+cb, -(ca*b+cb*a); x = 0.37
    near('fl split identity', (s_*x+t0_)/((x-a)*(x-b)), ca/(x-a)+cb/(x-b), 1e-10)
    near('fl cover-up', (s_*a+t0_)/(a-b), ca, 1e-10); near('fl na', s_*a+t0_, ca*(a-b), 1e-10)
for (a, b) in [(-1,-2),(-1,-3),(-1,-4),(-2,-3),(-2,-4),(-3,-4),(-1,-5),(-2,-5)]:
    for (lo_, hi) in [(0,1),(1,2),(2,3),(0,2),(1,3)]:
        ca, cb = 3, -2; s_, t0_ = ca+cb, -(ca*b+cb*a)
        near('fl limits', ca*ln((hi-a)/(lo_-a))+cb*ln((hi-b)/(lo_-b)), Q(lambda x: (s_*x+t0_)/((x-a)*(x-b)), lo_, hi), 1e-9)
ck('fl family 2 formula', FL['families'][2]['let']['ans'] == 'ca*ln((hi - a)/(lo - a)) + cb*ln((hi - b)/(lo - b))')
ck('fl family 0 formulas', FL['families'][0]['let'] == {'s': 'ca + cb', 't0': '-(ca*b + cb*a)', 'na': 'ca*(a - b)'})

# coverage: every numeric slip in the level went through chk (or the two manual p2.4 checks)
def count_slips(o):
    if isinstance(o, dict):
        return sum(1 for x in o.get('wrong', []) if isinstance(o.get('wrong'), list) and isinstance(x, dict) and 'value' in x) + sum(count_slips(v) for v in o.values())
    if isinstance(o, list): return sum(count_slips(v) for v in o)
    return 0
total_slips = sum(count_slips(d) for d in (L14, L15, L16, L17, REV, HW, PR))
ck('every numeric slip recomputed', SEEN[0] + 2 == total_slips, (SEEN[0] + 2, total_slips))

print(f'{n_checks} checks, {len(fails)} failed')
sys.exit(1 if fails else 0)
