"""Concept audit checks for functions level 4 (l14 to l18, review-4, homework-4, problems-4). Audit session 14, round 1.

Blind read at commit 704bd68. Every graded key, numeric slip and printed figure is recomputed here from the
mistake or rule the content names, and every rule-level claim that can be tested is tested on sample functions.
Checks tagged FINDING fail on the content as read; they are findings in docs/reviews/audit-functions-4.md and
pass once the wording is fixed. Exit 0 only when every check passes.

    python docs/reports/functions-L4-concepts.py
"""
import json, math, os, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'app', 'content', 'courses', 'functions')
load = lambda n: json.load(open(os.path.join(ROOT, n + '.json'), encoding='utf-8'))
L14, L15, L16, L17, L18 = (load(n) for n in ('l14-sliding', 'l15-stretching', 'l16-machine-after-machine',
                                             'l17-running-backwards', 'l18-payoff-is-a-function'))
REV, HW, PR = load('review-4'), load('homework-4'), load('problems-4')

fails, count = [], 0


def ok(cond, name, finding=False):
    global count
    count += 1
    if not cond:
        fails.append(('FINDING ' if finding else 'FAIL ') + name)


def close(a, b, tol=1e-9):
    return abs(a - b) <= tol


def key(w, want, name):
    ok(close(w['answer'], want, 1e-9 + w.get('tol', {}).get('abs', 0) * 0), name + ' key')
    acc = w.get('accept')
    if isinstance(acc, str):
        digits = acc.replace('−', '-').replace('£', '').replace(',', '').split()[0]
        ok(close(float(digits), w['answer'], w['tol']['abs'] + 1e-12), name + ' accept inside its own tolerance')


def slips(w, want, name):
    got = {s['id']: s['value'] for s in w.get('wrong', [])}
    ok(set(got) == set(want), name + ' slip ids ' + str(sorted(got)))
    for s in w.get('wrong', []):
        if s['id'] in want:
            ok(close(s['value'], want[s['id']], s.get('tol', {}).get('abs', 0) + 1e-9), f"{name} slip {s['id']}")
            ok(not close(s['value'], w['answer'], s.get('tol', {}).get('abs', 0) + w['tol']['abs']), f"{name} slip {s['id']} clear of the key")


def correct(w):
    return next(o['text'] for o in w['options'] if o.get('correct'))


def by_id(d, i):
    return next(x for x in d if x['id'] == i)


ln = math.log
S14, S15, S16, S17, S18 = (x['screens'] for x in (L14, L15, L16, L17, L18))

# ---------------- rules, tested on sample functions ----------------
fs = [lambda x: x * x, lambda x: abs(x), lambda x: 4 - (x - 1) ** 2, lambda x: x ** 3 - 2 * x, lambda x: 2 * x]
xs = [-3.5, -1, 0, 0.5, 2, 4.25]
for f in fs:
    for a in (-4, -1.5, 2, 3):
        # (x, y) on f  =>  (x, y + a) on f(x) + a; (x - a, y) on f(x + a): translations (0, a) and (-a, 0)
        ok(all(close((lambda t: f(t) + a)(x), f(x) + a) for x in xs), 'vertical shift')
        ok(all(close((lambda t: f(t + a))(x - a), f(x)) for x in xs), 'f(x + a) is f moved left by a')
        # (x, y) on f => (x, a y) on a f(x); (x / b, y) on f(b x)
        ok(all(close((lambda t: a * f(t))(x), a * f(x)) for x in xs), 'vertical stretch')
        ok(all(close((lambda t: f(a * t))(x / a), f(x)) for x in xs), 'f(bx) scales widths by 1/b')
    ok(all(close((lambda t: f(-t))(-x), f(x)) for x in xs), 'f(-x) reflects in the y-axis')
# the vertical gap between f and f + a is a signed a; its length is |a| (l14 screen 1, slider runs from -4 to 4)
ctl = S14[1]['canvas']['controls'][0]
ok(ctl['min'] < 0, 'l14 s1 slider reaches negative a')
ok('length $a$' not in S14[1]['explain']['text'] and 'length $a$' not in json.dumps(S14[1]['widget'], ensure_ascii=False),
   'l14 screens[1]: "length a" is false for the negative a the slider offers (length is |a|)', finding=True)
# a line: sideways shift equals a vertical shift, at the rate of the gradient
ok(all(close(2 * (x + 1), 2 * x + 2) for x in xs), 'l14 s6 line shift')
ok(all(close(3 * (x - 2), 3 * x - 6) for x in xs), 'l14 quiz line shift')
# composition: order matters for add/double, square/add; two additions commute
ok(all(close(2 * (x + 3) - (2 * x + 3), 3) for x in xs), 'l16 orders differ by 3 at every input')
ok(all(close((x + 3) - 5, (x - 5) + 3) for x in xs), 'l16 two additions commute')
ok((3 ** 2) + 1 == 10 and (3 + 1) ** 2 == 16, 'l16 square and add 1 do not commute')
# inverse: swap of coordinates, reflection in y = x
inv = lambda y: (y - 3) / 2
ok(all(close(inv(2 * x + 3), x) for x in xs), 'l17 inverse of 2x + 3')
ok(close(2 * -3 + 3, -3), 'l17 s1 f meets y = x at (-3, -3)')
ok(all(close(2 * (0.5 * x + 1) - 2, x) for x in xs), 'l17 s3 inverse of x/2 + 1 is 2x - 2')
ok(all(close(((5 * x - 2) + 2) / 5, x) for x in xs), 'l17 s7 inverse of 5x - 2')
ok(2 ** 2 + 1 == (-2) ** 2 + 1, 'l17 quiz x^2 + 1 is not one to one')
# payoffs
call = lambda S, K=100: max(S - K, 0)
put = lambda S, K=100: max(K - S, 0)
ok(all(close(put(S), call(200 - S)) for S in (80, 93, 100, 104, 120)), 'l18 s3 put is the call reflected in S = 100')
ok(all(close(call(S, 105), call(S - 5)) for S in (90, 100, 105, 112)), 'l18 s1 moving K is a horizontal shift')

# ---------------- l14 ----------------
ok(S14[0]['widget']['points'][0]['target'] == [0, 3], 'l14 s0 target')
ok(correct(S14[2]['widget']) == '$(-2, -1)$' and abs(-2) - 3 == -1, 'l14 s2')
key(S14[3]['widget'], -3, 'l14 s3'); slips(S14[3]['widget'], {'right': 3, 'height': 3 ** 2}, 'l14 s3')
ok([r[2]['answer'] for r in S14[4]['widget']['rows']] == [(x + 3) ** 2 for x in (-5, -3, 0)], 'l14 s4 table')
f5 = lambda x: 4 - (x - 1) ** 2
ok(correct(S14[5]['widget']) == '$(-3, 4)$' and f5(-3 + 4) == 4 and f5(5 + 4) == -60, 'l14 s5 peak of f(x + 4)')
ok(all(close(f5(x + 4), 4 - (x + 3) ** 2) for x in xs), 'l14 s5 explain curve')
key(S14[6]['widget'], 2, 'l14 s6'); slips(S14[6]['widget'], {'one': 1, 'down': -2}, 'l14 s6')
ok(correct(S14[7]['widget']) == '$f(x - 4) - 1$', 'l14 s7')
ok(all(close((x - 3) ** 2 + 2, x * x - 6 * x + 11) for x in xs), 'l14 s8 accepted expanded form')
key(S14[9]['widget'], 100 + 3.5, 'l14 s9'); slips(S14[9]['widget'], {'kink': 100, 'left': 100 - 3.5, 'premium': 3.5}, 'l14 s9')
c = S14[9]['canvas']['controls'][0]
ok(close((3.5 - c['min']) / c['step'], round((3.5 - c['min']) / c['step'])) and c['max'] >= 3.5, 'l14 s9 slider reaches 3.50')
q = {x['id']: x for x in L14['quiz']}
ok(correct(q['q-up-five']['widget']) == '$(3, 12)$' and correct(q['q-minus-five']['widget']) == '$(5, 0)$', 'l14 quiz choices')
key(q['q-early']['widget'], 6 - 2, 'l14 q-early'); slips(q['q-early']['widget'], {'added': 6 + 2, 'same': 6}, 'l14 q-early')
key(q['q-line-shift']['widget'], 3 * 2, 'l14 q-line-shift'); slips(q['q-line-shift']['widget'], {'two': 2, 'up': -6}, 'l14 q-line-shift')
# summary idea 3: "the break-even sits to the right of the strike" holds for a bought call, not for a bought put
put_be = 100 - 3  # l18 screens[8]: put, strike 100, premium 3
ok(put_be < 100 and close(put(put_be) - 3, 0), 'a bought put breaks even left of the strike')
ok('call' in L14['summary']['ideas'][2].lower(),
   'l14 summary.ideas[2]: break-even "to the right of the strike" stated for any payoff; a put (l18 s8, 97 < 100) is a counterexample', finding=True)
ok('pmatrix' not in S14[7]['prose'] or 'top' in S14[7]['prose'].lower(),
   'l14 screens[7]: column vectors used with no reading (first use in Stage 0 topics 0.1 and 0.2)', finding=True)

# ---------------- l15 ----------------
hill = lambda x: 4 - (x - 2) ** 2
ok(S15[0]['widget']['points'][0]['target'] == [2, 2 * hill(2)], 'l15 s0 target')
ok(hill(0) == 0 and hill(4) == 0, 'l15 s1 zeros at 0 and 4')
ok(hill(1) == 3 and correct(S15[2]['widget']) == '$(1, 9)$', 'l15 s2')
ok(S15[3]['widget']['points'][0]['target'] == [2, -hill(2)], 'l15 s3')
ok(S15[4]['widget']['points'][0]['target'] == [-2, 4] and hill(-(-2)) == 4, 'l15 s4')
w = S15[5]['widget']
ok(w['answer'] == 2 and hill(2 * 1) == 4 and hill(0.5 * 4) == 4, 'l15 s5 b = 2; b = 0.5 puts the top at x = 4')
ok(correct(S15[6]['widget']) == '$f(\\tfrac{1}{2}x)$' and hill(0.5 * 4) == 4 and hill(0.5 * 0) == 0 and hill(0.5 * 8) == 0, 'l15 s6 twice as wide')
key(S15[7]['widget'], 25 / 2, 'l15 s7'); slips(S15[7]['widget'], {'double': 50, 'same': 25}, 'l15 s7')
ok(close(25 / 5, 5) and close(2 * 12.5 / 5, 5), 'l15 s7 canvas lines')
ok(correct(S15[8]['widget']) == '$(-3, 5)$', 'l15 s8')
g9 = lambda x: x * x - 4 * x
ok(all(close(g9(-x), x * x + 4 * x) for x in xs) and g9(2) == -4 and (-2) ** 2 + 4 * -2 == -4, 'l15 s9')
P = lambda S: 100 * (S - 24.5)
key(S15[10]['widget'], 2 * P(26.1), 'l15 s10'); slips(S15[10]['widget'], {'single': P(26.1), 'price': 2 * 26.1}, 'l15 s10')
q = {x['id']: x for x in L15['quiz']}
ok(correct(q['q-flip-output']['widget']) == '$(4, 2)$' and correct(q['q-squash-three']['widget']) == '$(2, 3)$', 'l15 quiz choices')
key(q['q-roots-stay']['widget'], 3, 'l15 q-roots'); slips(q['q-roots-stay']['widget'], {'times': 15}, 'l15 q-roots')
key(q['q-cyclist']['widget'], 60 / 3, 'l15 q-cyclist'); slips(q['q-cyclist']['widget'], {'times': 180, 'same': 60}, 'l15 q-cyclist')

# ---------------- l16 ----------------
key(S16[0]['widget'], 2 * (5 + 3), 'l16 s0'); slips(S16[0]['widget'], {'order': 2 * 5 + 3, 'skip-add': 10, 'skip-double': 8}, 'l16 s0')
key(S16[2]['widget'], 2 * 4 + 3, 'l16 s2'); slips(S16[2]['widget'], {'swap': 2 * (4 + 3), 'f-only': 7, 'g-only': 8}, 'l16 s2')
ok([int(r[2]) for r in S16[2]['canvas']['params']['rows'][:2]] == [2 * 1 + 3, 2 * 3 + 3], 'l16 s2 table')
ok([int(r[1]) for r in S16[3]['canvas']['params']['rows']] == [2 * (x + 3) for x in (0, 1, 2, 5)] and correct(S16[3]['widget']) == '$2x + 6$', 'l16 s3')
key(S16[4]['widget'], (1 - 4) ** 2, 'l16 s4'); slips(S16[4]['widget'], {'swap': 1 ** 2 - 4, 'neg-square': -9}, 'l16 s4')
ok(correct(S16[5]['widget']) == '10' and (3 + 1) ** 2 == 16 and (3 + 1) * 3 ** 2 == 36, 'l16 s5')
key(S16[7]['widget'], 3 * 4 - 2, 'l16 s7'); slips(S16[7]['widget'], {'swap': 3 * (4 - 2)}, 'l16 s7')
rows = S16[9]['canvas']['params']['rows']
for n, r in enumerate(rows):
    ok(close(float(r[1]), 100 * 1.1 ** n, 0.005), f'l16 s9 price day {n}')
    if r[2] != '?':
        ok(close(float(r[2]), ln(100 * 1.1 ** n), 5e-5), f'l16 s9 ln day {n}')
key(S16[9]['widget'], round(ln(146.41), 4), 'l16 s9')
ok(close(4.8911 + 0.0953, S16[9]['widget']['answer'], 1e-9) and close(ln(1.1), 0.0953, 5e-5), 'l16 s9 step route gives the key')
slips(S16[9]['widget'], {'times': round(4.8911 * 1.1, 4), 'same': 4.8911}, 'l16 s9')
q = {x['id']: x for x in L16['quiz']}
key(q['q-g-of-f']['widget'], 4 * (10 - 7), 'l16 q1'); slips(q['q-g-of-f']['widget'], {'swap': 4 * 10 - 7}, 'l16 q1')
key(q['q-solve-composite']['widget'], 7, 'l16 q3'); slips(q['q-solve-composite']['widget'], {'stopped': 4, 'negative': -1}, 'l16 q3')
ok((7 - 3) ** 2 == 16 and (-1 - 3) ** 2 == 16, 'l16 q3 both roots')
ok(close(ln(0.8), -0.2231, 5e-5), 'l16 q4 ln 0.8')
p = [100 * 0.8 ** n for n in range(4)]
ok(all(close(ln(p[i + 1]) - ln(p[i]), ln(0.8)) for i in range(3)) and p[0] - p[1] > p[1] - p[2] > p[2] - p[3], 'l16 q4 equal log steps, shrinking pound falls')

# ---------------- l17 ----------------
key(S17[0]['widget'], (17 - 3) / 2, 'l17 s0'); slips(S17[0]['widget'], {'forward': 2 * 17 + 3, 'order': 17 / 2 - 3, 'half': 17 / 2, 'sub': 14}, 'l17 s0')
ok(S17[1]['widget']['points'][0]['target'] == [-3, -3], 'l17 s1 target')
sx = S17[1]['canvas']['state']['points'][0]['snapX']
ok(close(-3 / sx, round(-3 / sx)), 'l17 s1 snapped P can sit at x = -3')
key(S17[2]['widget'], (11 - 3) / 2, 'l17 s2'); slips(S17[2]['widget'], {'forward': 25, 'order': 11 / 2 - 3, 'recip': 1 / 25}, 'l17 s2')
ok(S17[3]['widget']['points'][0]['target'] == [3, 4] and 0.5 * 4 + 1 == 3, 'l17 s3')
key(S17[4]['widget'], 6 - 4, 'l17 s4'); slips(S17[4]['widget'], {'recip': 1 / 10, 'recip-input': round(1 / 6, 4), 'forward': 10}, 'l17 s4')
ok('3 or $-3$' in correct(S17[5]['widget']), 'l17 s5')
ok(correct(S17[6]['widget']) == '$(9, 2)$', 'l17 s6')
PL = lambda S: 250 * (S - 8.4) - 12.5
key(S17[8]['widget'], (300 + 12.5) / 250 + 8.4, 'l17 s8')
slips(S17[8]['widget'], {'nofee': 300 / 250 + 8.4, 'subfee': (300 - 12.5) / 250 + 8.4, 'forward': PL(300)}, 'l17 s8')
ok(close(PL(9.65), 300), 'l17 s8 check')
q = {x['id']: x for x in L17['quiz']}
key(q['q-inverse-13']['widget'], (13 + 5) / 3, 'l17 q1'); slips(q['q-inverse-13']['widget'], {'forward': 3 * 13 - 5, 'order': 13 / 3 + 5}, 'l17 q1')
key(q['q-inverse-quarter']['widget'], (10 - 6) * 4, 'l17 q4'); slips(q['q-inverse-quarter']['widget'], {'forward': 10 / 4 + 6, 'order': 10 * 4 - 6}, 'l17 q4')
ok(correct(q['q-swap-point']['widget']) == '$(-1, 5)$' and correct(q['q-no-inverse']['widget']) == '$f(x) = x^2 + 1$', 'l17 quiz choices')

# ---------------- l18 ----------------
key(S18[0]['widget'], call(93), 'l18 s0'); slips(S18[0]['widget'], {'neg': 93 - 100, 'pos': 100 - 93}, 'l18 s0')
ok([float(r[1]) for r in S18[0]['canvas']['params']['rows'][:3]] == [call(112), call(104), call(100)], 'l18 s0 table')
key(S18[1]['widget'], call(112, 105), 'l18 s1'); slips(S18[1]['widget'], {'old': call(112), 'strike': 105}, 'l18 s1')
key(S18[4]['widget'], 100 + 4, 'l18 s4'); slips(S18[4]['widget'], {'kink': 100, 'minus': 96}, 'l18 s4')
ok(correct(S18[5]['widget']) == '−£4.00' and call(60) - 4 == -4 and 60 - 104 == -44 and 60 - 100 == -40, 'l18 s5')
key(S18[6]['widget'], 0, 'l18 s6'); slips(S18[6]['widget'], {'ten': 10, 'half': 5}, 'l18 s6')
lo, hi = S18[6]['canvas']['params']['functions']
ok(lo['endpoints'][1] == 'closed' and hi['endpoints'][0] == 'open', 'l18 s6 filled dot on the lower piece at 100')
ok(correct(S18[7]['widget']) == '$\\max(100 - S, 0) - 3$' and min(put(S) - 3 for S in range(60, 141)) == -3, 'l18 s7')
ok(S18[8]['widget']['answer'] == ['a', 'b', 'c', 'd', 'e'] and put(97) - 3 == 0, 'l18 s8')
key(S18[9]['widget'], 9.95 / 0.001, 'l18 s9'); slips(S18[9]['widget'], {'percent': 9.95 / 0.01, 'rounded': 10000}, 'l18 s9')
ok(close(max(9.95, 0.001 * 15000), 15), 'l18 s9 fee on 15,000')
q = {x['id']: x for x in L18['quiz']}
key(q['q-call-pl']['widget'], call(56, 50) - 2.5, 'l18 q1'); slips(q['q-call-pl']['widget'], {'nopremium': 6, 'added': 8.5}, 'l18 q1')
key(q['q-put-above']['widget'], put(86, 80), 'l18 q2'); slips(q['q-put-above']['widget'], {'neg': 80 - 86, 'pos': 86 - 80}, 'l18 q2')
ok(correct(q['q-boundary']['widget']) == '7', 'l18 q3')
key(q['q-min-fee']['widget'], max(5, 0.002 * 1800), 'l18 q4'); slips(q['q-min-fee']['widget'], {'percent': 0.002 * 1800}, 'l18 q4')


# sketch (l18 s3): the engine curve is a uniform Catmull-Rom spline through the control points (plane.js crY)
def crY(pts, x):
    n = len(pts); x0, xn = pts[0][0], pts[-1][0]; h = (xn - x0) / (n - 1)
    if x <= x0: return pts[0][1]
    if x >= xn: return pts[-1][1]
    i = min(n - 2, int((x - x0) // h)); t = (x - pts[i][0]) / h
    y = lambda k: 2 * pts[0][1] - pts[1][1] if k < 0 else 2 * pts[-1][1] - pts[-2][1] if k >= n else pts[k][1]
    p0, p1, p2, p3 = y(i - 1), y(i), y(i + 1), y(i + 2)
    return 0.5 * (2 * p1 + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3)


sk = S18[3]['widget']
cx = [80 + 40 * i / (sk['control'] - 1) for i in range(sk['control'])]
ok(cx == [80, 90, 100, 110, 120], 'l18 s3 control points sit at the prices the hint names')
pts = [[x, put(x)] for x in cx]
grid = [80 + 40 * i / 19 for i in range(20)]
ok(max(abs(crY(pts, x) - put(x)) for x in grid) <= sk['band'], 'l18 s3 exact placement passes the band')
callpts = [[x, call(x)] for x in cx]
ok(max(abs(crY(callpts, x) - put(x)) for x in grid) > sk['band'], 'l18 s3 call sketch fails')
ok(max(abs(crY(callpts, x) - call(x)) for x in grid) <= sk['wrong'][0]['band'], 'l18 s3 call sketch routes to its slip')
dip = min(crY(pts, 100 + i / 10) for i in range(101))
print(f'note: l18 s3 exactly placed sketch dips to {dip:.3f} between 100 and 110 (spline undershoot; inbox bullet)')

# ---------------- review-4 ----------------
R = {x['id']: x for x in REV['items']}
ok(correct(R['r4-left-six']['widget']) == '$y = f(x + 6)$', 'r4 left six')
key(R['r4-minus-three-f']['widget'], -3 * 5, 'r4 -3f'); slips(R['r4-minus-three-f']['widget'], {'dropped-minus': 15, 'added': 5 - 3}, 'r4 -3f')
key(R['r4-compose-square']['widget'], (-3) ** 2 - 2, 'r4 compose'); slips(R['r4-compose-square']['widget'], {'swap': (-3 - 2) ** 2, 'sign': -9 - 2}, 'r4 compose')
key(R['r4-inverse-quarter']['widget'], 5 * 4 - 1, 'r4 inverse')
slips(R['r4-inverse-quarter']['widget'], {'forward': (5 + 1) / 4, 'order': (5 - 1) * 4, 'recip': round(1 / 1.5, 4)}, 'r4 inverse')
key(R['r4-put-pl']['widget'], put(108, 120) - 5, 'r4 put'); slips(R['r4-put-pl']['widget'], {'nopremium': 12, 'added': 17, 'flat': -5}, 'r4 put')
ok(correct(R['r4-two-moves']['widget']) == '$(5, 6)$', 'r4 two moves')
key(R['r4-slow-product']['widget'], 6 * 3, 'r4 slow'); slips(R['r4-slow-product']['widget'], {'fast': 2, 'same': 6}, 'r4 slow')
key(R['r4-two-calls']['widget'], 2 * (call(110) - 3), 'r4 two calls')
slips(R['r4-two-calls']['widget'], {'one': 7, 'once': 2 * 10 - 3, 'nopremium': 20}, 'r4 two calls')
end = 200 * 1.05 * 0.95
ok(close(end, 199.5) and ln(end) < ln(200) and close(1 - 1.05 * 0.95, 0.0025), 'r4 log round trip')

# ---------------- homework-4 ----------------
H = {x['id']: x for x in HW['items']}
ok(H['h4-flip-lift']['widget']['answer'] == '5-x^2', 'h4 flip lift')
key(H['h4-abs-roots']['widget'], 3 - 2, 'h4 abs'); slips(H['h4-abs-roots']['widget'], {'plus-right': -3 - 2, 'larger': 5}, 'h4 abs')
val = lambda x: (x - 2) ** 2 - 1
ok(H['h4-squash-lift']['widget']['points'][0]['target'] == [1, val(2 * 1) + 3], 'h4 squash lift')
key(H['h4-solve-composite']['widget'], math.sqrt((17 + 1) / 2), 'h4 composite')
slips(H['h4-solve-composite']['widget'], {'stopped': 9, 'swap': round((1 + math.sqrt(17)) / 2, 4)}, 'h4 composite')
ok(close((3 * 6 + 2) / 5, 4) and close((5 * 4 - 2) / 3, 6), 'h4 inverse order check line')
fee = lambda n: 0.5 * n if n <= 100 else 50 + 0.3 * (n - 100)
key(H['h4-tiered-fee']['widget'], fee(260), 'h4 fee'); slips(H['h4-tiered-fee']['widget'], {'all-low': 0.3 * 260, 'all-high': 0.5 * 260}, 'h4 fee')
spread = lambda S: (call(S, 95) - 7) - (call(S, 105) - 2.5)
key(H['h4-spread-breakeven']['widget'], 95 + 4.5, 'h4 spread'); ok(close(spread(99.5), 0) and close(spread(130), 5.5), 'h4 spread P&L')
slips(H['h4-spread-breakeven']['widget'], {'strike': 95, 'long-only': 102, 'wrong-sign': 97.5}, 'h4 spread')
key(H['h4-log-return']['widget'], round(ln(45 / 50), 4), 'h4 log')
slips(H['h4-log-return']['widget'], {'simple-sum': 0.20 - 0.25, 'simple': 45 / 50 - 1, 'first': round(ln(1.2), 4), 'sign': 0.1054}, 'h4 log')
ok(close(ln(1.2) + ln(0.75), ln(0.9)) and close(ln(0.75), -0.2877, 5e-5), 'h4 log moves add')
PP = lambda S, n=50: n * (call(S) - 4)
ok(PP(104) == 0 and PP(60) == -200 and PP(110) == 300 and PP(114) == 500 and PP(60, 100) == -400 and PP(110, 100) == 600 and PP(104, 100) == 0, 'h4 longform figures')
# (e): P restricted to S >= 100 is also one to one, so "only if we restrict to S > 100" is too strong
vals = [PP(100 + i / 4) for i in range(0, 81)]
ok(len(set(vals)) == len(vals), 'P is one to one on S >= 100 as well')
ok('only if we restrict to $S > 100$' not in H['h4-long-calls']['model'],
   'homework-4 h4-long-calls model (e): "only if we restrict to S > 100" (S >= 100 also has an inverse)', finding=True)

# ---------------- problems-4 ----------------
Pm = {x['id']: x['parts'] for x in PR['items']}
e_, m_ = (lambda x: 1.5 * x), (lambda x: x + 4)
ph = Pm['p-photo-mount']
key(ph[0]['widget'], m_(e_(12)), 'photo 1'); slips(ph[0]['widget'], {'order': e_(m_(12)), 'one-side': e_(12) + 2, 'no-enlarge': m_(12)}, 'photo 1')
key(ph[3]['widget'], (31 - 4) / 1.5, 'photo 4')
slips(ph[3]['widget'], {'wrong-order': 31 / 1.5 - 4, 'sign': (31 + 4) / 1.5, 'forward': 1.5 * 31 + 4, 'times': (31 - 4) * 1.5}, 'photo 4')
key(ph[4]['widget'], e_(m_(18)), 'photo 5'); slips(ph[4]['widget'], {'same': 31, 'mount-only': 22, 'one-side': e_(18 + 2)}, 'photo 5')
h_ = lambda x: 0.15 * x * (12 - x)
fj = Pm['p-fountain-jet']
key(fj[0]['widget'], h_(6), 'jet 1'); slips(fj[0]['widget'], {'no-bracket': 0.15 * 6 * 12, 'one-factor': 0.15 * 6, 'position': 6}, 'jet 1')
ok(correct(fj[1]['widget']) == '$g(x) = h(0.8x)$' and close(h_(0.8 * 15), 0) and close(12 / 1.25, 9.6) and close(1.25 * 5.4, 6.75), 'jet 2')
key(fj[2]['widget'], 6 / 0.8, 'jet 3'); slips(fj[2]['widget'], {'times': 4.8, 'same': 6, 'slide': 9}, 'jet 3')
ok(close(h_(3), 4.05) and close(h_(9), 4.05) and all(close(a, b) for a, b in zip(fj[3]['widget']['answers'], [3 / 0.8, 9 / 0.8])), 'jet 4')
C_ = lambda t: 3 if t <= 2 else 3 + 2.5 * (t - 2)
cp = Pm['p-car-park']
key(cp[0]['widget'], C_(4.5), 'park 1'); slips(cp[0]['widget'], {'no-free': 3 + 2.5 * 4.5, 'no-fee': 2.5 * 2.5, 'rate-only': 2.5 * 4.5}, 'park 1')
ok(all(close(C_(t), 2.5 * t - 2) for t in (2.5, 4.5, 5.9, 9)), 'park 2')
key(cp[2]['widget'], (12.75 + 2) / 2.5, 'park 3')
slips(cp[2]['widget'], {'sign': (12.75 - 2) / 2.5, 'order': 12.75 / 2.5 + 2, 'carried': (12.75 - 1) / 2.5, 'forward': 2.5 * 12.75 - 2}, 'park 3')
new = lambda t: 3 if t <= 3 else 3 + 2.5 * (t - 3)
ok(all(close(C_(t - 1), new(t)) for t in (1.2, 2, 3, 3.5, 5.9, 8)) and all(close(C_(t) - 2.5, new(t)) for t in (3.5, 6)) and close(C_(1.5) - 2.5, 0.5), 'park 4')
key(cp[4]['widget'], C_(5.9 - 1), 'park 5'); slips(cp[4]['widget'], {'earlier': C_(6.9), 'same': 12.75, 'outside': 11.75}, 'park 5')
B_, T_ = (lambda v: max(0.2 * (v - 500), 0)), (lambda n: 25 * n)
tb = Pm['p-ticket-bonus']
key(tb[0]['widget'], 500 / 25, 'ticket 1'); slips(tb[0]['widget'], {'times': 500 * 25, 'next': 21}, 'ticket 1')
ok(all(close(B_(T_(n)), 5 * n - 100) for n in (20, 21, 32, 60)) and close(B_(T_(15)), 0), 'ticket 2')
key(tb[3]['widget'], (60 / 1.5 + 100) / 5, 'ticket 4'); slips(tb[3]['widget'], {'old-rate': 32, 'times': (90 + 100) / 5, 'scaled': 32 / 1.5}, 'ticket 4')
ok(close(max(0.3 * (T_(28) - 500), 0), 60), 'ticket 4 check at 30%')

print(f'{count} checks, {len(fails)} failing')
for f in fails:
    print(' ', f)
sys.exit(1 if fails else 0)
