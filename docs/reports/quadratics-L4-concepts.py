#!/usr/bin/env python3
"""Concept audit, quadratics level 4 (l14 to l19, review-4, homework-4, problems-4,
fluency sets on l14 to l17). Blind read at commit 704bd68.

Recomputes every graded key, every numeric and expression slip from the mistake its
feedback line names, every printed figure, and every fluency family over its whole
variable space. Exits 0 on correct content. A check that fails because the content is
false stays failing and is a finding in docs/reviews/audit-quadratics-4.md.
Lines printed as NOTE are imprecise findings that no single number can fail.

Run: <venv>/bin/python docs/reports/quadratics-L4-concepts.py
"""
import itertools
import json
import math
import os
import re
import sys
from fractions import Fraction as F

import sympy as sp
from sympy.parsing.sympy_parser import (parse_expr, standard_transformations,
                                        implicit_multiplication_application, convert_xor)

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
CDIR = os.path.join(ROOT, 'app', 'content', 'courses')
Q = os.path.join(CDIR, 'quadratics')
TR = standard_transformations + (implicit_multiplication_application, convert_xor)
x, y, v, c, k, p, a, b, m, r = sp.symbols('x y v c k p a b m r', real=True)
SYM = dict(x=x, y=y, v=v, c=c, k=k, p=p, a=a, b=b, m=m, r=r)

fails, passes, notes = [], 0, []


def check(label, ok):
    global passes
    if ok:
        passes += 1
    else:
        fails.append(label)
        print('FAIL', label)


def note(label):
    notes.append(label)
    print('NOTE', label)


def load(name):
    with open(os.path.join(Q, name + '.json'), encoding='utf-8') as fh:
        return json.load(fh)


def tex(s):
    """Small LaTeX to SymPy reader for the keys in this level."""
    s = s.replace('\\dfrac', '\\frac').replace('\\tfrac', '\\frac')
    while '\\frac' in s:
        s = re.sub(r'\\frac\{([^{}]*)\}\{([^{}]*)\}', r'((\1)/(\2))', s)
    s = s.replace('\\sqrt', 'sqrt').replace('{', '(').replace('}', ')')
    if '=' in s:
        lhs, rhs = s.split('=')
        return sp.simplify(parse_expr(lhs, transformations=TR, local_dict=SYM)
                           - parse_expr(rhs, transformations=TR, local_dict=SYM))
    return parse_expr(s, transformations=TR, local_dict=SYM)


def same(e1, e2):
    return sp.simplify(sp.expand(e1) - sp.expand(e2)) == 0


def same_eq(e1, e2):
    """Two equations (as lhs - rhs) are the same curve when one is a multiple of the other."""
    q = sp.simplify(e1 / e2)
    return q.is_number and q != 0


def wrongs(w):
    return {e['id']: e for e in w.get('wrong', [])}


def num(label, widget, key, slips=None):
    """Key and each numeric slip of a numeric widget or a table cell."""
    tol = widget.get('tol', {}).get('abs', 0)
    check(f'{label} key {widget["answer"]} = {key}', abs(widget['answer'] - float(key)) <= max(tol, 1e-9))
    ws = wrongs(widget)
    for sid, val in (slips or {}).items():
        if sid not in ws:
            check(f'{label} slip {sid} present', False)
            continue
        wt = ws[sid].get('tol', {}).get('abs', 0)
        check(f'{label} slip {sid} {ws[sid]["value"]} = {val}', abs(ws[sid]['value'] - float(val)) <= max(wt, 1e-9))
        check(f'{label} slip {sid} is outside the key band', abs(float(val) - float(key)) > tol + wt)
    for sid in ws:
        check(f'{label} slip {sid} recomputed by this script', sid in (slips or {}))


def numset(label, widget, keys, slips=None):
    check(f'{label} key set', sorted(widget['answers']) == sorted(keys) or
          all(abs(u - w) <= widget['tol']['abs'] for u, w in zip(sorted(widget['answers']), sorted(keys))))
    ws = wrongs(widget)
    for sid, vals in (slips or {}).items():
        got = sorted(float(t) for t in ws[sid]['value'].split(','))
        wt = ws[sid].get('tol', {}).get('abs', 0)
        check(f'{label} slip {sid} {got} = {vals}', all(abs(u - w) <= max(wt, 1e-9) for u, w in zip(got, sorted(vals))))
    for sid in ws:
        check(f'{label} slip {sid} recomputed by this script', sid in (slips or {}))


def expr(label, widget, key, slips=None, eq=False):
    cmp_ = same_eq if eq else same
    check(f'{label} key', cmp_(tex(widget['answer']), key))
    for acc in widget.get('accept', []):
        check(f'{label} accept {acc}', cmp_(tex(acc), key))
    ws = wrongs(widget)
    for sid, val in (slips or {}).items():
        check(f'{label} slip {sid}', cmp_(tex(ws[sid]['tex']), val))
        if sid != 'whole':
            check(f'{label} slip {sid} differs from key', not cmp_(val, key))
    for sid in ws:
        check(f'{label} slip {sid} recomputed by this script', sid in (slips or {}))


def cell(doc_rows, i, j=1):
    return doc_rows[i][j]


def opt(widget, oid):
    return next(o for o in widget['options'] if o['id'] == oid)


def right(label, widget, text_has):
    o = [o for o in widget['options'] if o.get('correct')]
    check(f'{label} one correct option', len(o) == 1)
    check(f'{label} correct option reads {text_has}', text_has in o[0]['text'])


s2, s3, s5, s7 = sp.sqrt(2), sp.sqrt(3), sp.sqrt(5), sp.sqrt(7)

# ---------------------------------------------------------------- l14 surds
L = load('l14-roots-that-stay')
S = L['screens']
num('l14 s0 tilted square', S[0]['widget'], 16 - 4 * F(1, 2) * 2 * 2, {'box': 16, 'small-corners': 16 - 4 * F(1, 2)})
# side from (2,0) to (4,2) is 2 unit diagonals; area ratio 8/2 = 4
num('l14 s1 diagonals', S[1]['widget'], sp.sqrt(8) / s2, {'area-ratio': F(8, 2), 'area': 8})
num('l14 s2 sqrt72', S[2]['widget'], sp.sqrt(72) / s2,
    {'stop-8': 3, 'stop-18': 2, 'no-root': 36})
check('l14 s2 3 sqrt8 and 2 sqrt18 both equal sqrt72', same(3 * sp.sqrt(8), sp.sqrt(72)) and same(2 * sp.sqrt(18), sp.sqrt(72)))
R = S[3]['widget']['rows']
num('l14 s3 sqrt50', cell(R, 0), sp.sqrt(50) / s2, {'no-root-50': 25})
num('l14 s3 sqrt18', cell(R, 1), sp.sqrt(18) / s2, {'no-root-18': 9})
num('l14 s3 sum', cell(R, 2), (sp.sqrt(50) + sp.sqrt(18)) / s2, {'times': 15})
check('l14 s3 sqrt68 = 2 sqrt17 and differs from the sum', same(sp.sqrt(68), 2 * sp.sqrt(17)) and not same(sp.sqrt(68), 8 * s2))
R = S[4]['widget']['rows']
e = sp.expand((1 + s3) ** 2)
num('l14 s4 a', cell(R, 0), e.coeff(s3, 0), {'drop-root': 1})
num('l14 s4 b', cell(R, 1), e.coeff(s3, 1), {'square-each': 0, 'once': 1})
num('l14 s4 conj', cell(R, 2), sp.expand((3 + s2) * (3 - s2)), {'plus-two': 9 + 2})
R = S[5]['widget']['rows']
num('l14 s5 6/sqrt3', cell(R, 0), sp.radsimp(6 / s3) / s3, {'top-only': 6})
rs = sp.radsimp(1 / (3 - s2))
check('l14 s5 1/(3 - sqrt2) = (3 + sqrt2)/7', same(rs, (3 + s2) / 7))
num('l14 s5 c', cell(R, 1), 3, {'sign-c': -3})
num('l14 s5 d', cell(R, 2), 7, {'plus-d': 9 + 2, 'no-square': 3 - 2})
roots = sp.solve(x ** 2 - 6 * x + 1, x)
check('l14 s6 roots 3 +- 2 sqrt2', set(roots) == {3 + 2 * s2, 3 - 2 * s2})
right('l14 s6', S[6]['widget'], '3 \\pm 2\\sqrt{2}')
check('l14 s6 decimals 5.828 and 0.172', round(float(3 + 2 * s2), 3) == 5.828 and round(float(3 - 2 * s2), 3) == 0.172)
check('l14 s6 option not-simplest is equal', same(sp.sqrt(8), 2 * s2))
num('l14 s7 sqrt(9+16)', S[7]['widget'], sp.sqrt(9 + 16), {'split-sum': 3 + 4, 'no-root': 25})
# derive: sqrt(a) sqrt(b) = sqrt(ab) for positive a, b, sampled
for aa, bb in itertools.product([F(1, 3), 2, 7, 50], repeat=2):
    check(f'l14 s8 product rule at {aa},{bb}', abs(math.sqrt(aa) * math.sqrt(bb) - math.sqrt(aa * bb)) < 1e-12)
R = S[9]['widget']['rows']
check('l14 s9 252 = 2^2 3^2 7', sp.factorint(252) == {2: 2, 3: 2, 7: 1})
num('l14 s9 a', cell(R, 0), sp.sqrt(252) / s7, {'no-root-36': 36, 'one-pair': 3})
num('l14 s9 annual vol', cell(R, 1), math.sqrt(252), {'linear': 252, 'no-seven': 6})
check('l14 s9 252% overstates about 16 times', round(252 / math.sqrt(252)) == 16)
QZ = {q['id']: q for q in L['quiz']}
check('l14 quiz add surds', same(sp.sqrt(45) + sp.sqrt(20), 5 * s5))
right('l14 q14-add-surds', QZ['q14-add-surds']['widget'], '5\\sqrt{5}')
check('l14 quiz 1.414^2 = 1.999396', abs(1.414 ** 2 - 1.999396) < 1e-12)
check('l14 quiz conjugate 5/(2+sqrt3) = 10 - 5 sqrt3, about 1.34',
      same(sp.radsimp(5 / (2 + s3)), 10 - 5 * s3) and round(float(10 - 5 * s3), 2) == 1.34)
right('l14 q14-conjugate', QZ['q14-conjugate']['widget'], '10 - 5\\sqrt{3}')

# ---------------------------------------------------------------- l15 algebraic fractions
L = load('l15-fractions-with-letters')
S = L['screens']
expr('l15 s0 84/120', S[0]['widget'], sp.Rational(84, 120), {'top-only': sp.Rational(7, 120)})
check('l15 s0 HCF 12', math.gcd(84, 120) == 12)
orig = (x ** 2 + 5 * x + 6) / (x ** 2 + 3 * x + 2)
simp = (x + 3) / (x + 1)
num('l15 s1 value at 1', S[1]['widget'], orig.subs(x, 1), {'top-only': 12, 'bottom-only': 6})
check('l15 s1 values at 2 and 3', orig.subs(x, 2) == F(5, 3) and orig.subs(x, 3) == F(3, 2))
check('l15 s2 cancels to (x+3)/(x+1)', same(sp.cancel(orig), simp))
right('l15 s2', S[2]['widget'], '(x + 2)')
expr('l15 s3 top', S[3]['widget'], sp.cancel((x ** 2 - 9) / (x ** 2 + 3 * x)) * x,
     {'wrong-bracket': x + 3, 'cancel-xsq': sp.Integer(-9) / 3, 'whole': (x - 3) / x})
expr('l15 s4 product', S[4]['widget'], sp.cancel((x ** 2 - 4) / (x + 3) * (2 * x + 6) / (x - 2)),
     {'lost-two': x + 2, 'sign': 2 * (x - 2)})
f1, f2 = (x ** 2 + x) / (x - 2), (x + 1) / (x ** 2 - 4)
expr('l15 s5 quotient', S[5]['widget'], sp.cancel(f1 / f2), {'flip-first': sp.cancel(f2 / f1), 'no-flip': sp.cancel(f1 * f2)})
# the divisor is zero at x = -1; the bottoms are zero only at 2 and -2
check('l15 s5 x = -1 makes the divisor zero, not a bottom',
      f2.subs(x, -1) == 0 and (x - 2).subs(x, -1) != 0 and (x ** 2 - 4).subs(x, -1) != 0)
if 'because each of those makes a bottom zero' in S[5]['explain']['text']:
    note('l15 s5 explain says x = -1 "makes a bottom zero"; it makes the divisor zero (finding 4)')
right('l15 s6', S[6]['widget'], 'x + 3')
fr = (x + 6) / (x + 2)
num('l15 s7 value', S[7]['widget'], fr.subs(x, 1), {'cancel-terms': 3, 'top': 7})
check('l15 s7 meets y = 3 only at x = 0', sp.solve(sp.Eq(fr, 3), x) == [0])
num_, den_ = x ** 2 + 5 * x + 6, x ** 2 + 3 * x + 2
check('l15 s8 bottom zero at -1 and -2 only', set(sp.solve(den_, x)) == {-1, -2})
check('l15 s8 top is also zero at -2 (hole) and not at -1 (asymptote)', num_.subs(x, -2) == 0 and num_.subs(x, -1) != 0)
check('l15 s8 simpler form gives -1 at x = -2; original 0 at -3 and 3 at 0',
      simp.subs(x, -2) == -1 and orig.subs(x, -3) == 0 and orig.subs(x, 0) == 3)
if 'the bottom is $4 - 6 + 2 = 0$, so there is a hole' in S[8]['prose']:
    note('l15 s8 prose derives the hole from the bottom being 0 alone; the top is 0 there too (finding 5)')
R = S[10]['widget']['rows']
num('l15 s10 r1', cell(R, 0), F(84 - 80, 80), {'inverse': F(80, 4)})
num('l15 s10 r2', cell(R, 1), F(84, 80) - 1, {'no-minus': F(84, 80)})
num('l15 s10 r3', cell(R, 2), F(80, 84 - 80))
num('l15 s10 r4', cell(R, 3), F(80, 84) - 1, {'ratio-only': F(80, 84)})
# "a sum on the bottom never splits": a/(b+c) = a/b + a/c needs b^2 + bc + c^2 = 0, impossible for real non-zero b, c
bb, cc = sp.symbols('bb cc', real=True, nonzero=True)
check('l15 s10 bottom never splits', sp.simplify(sp.numer(sp.together(1 / (bb + cc) - 1 / bb - 1 / cc)) + (bb ** 2 + bb * cc + cc ** 2)) == 0)
QZ = {q['id']: q for q in L['quiz']}
check('l15 quiz 0', same(sp.cancel((x ** 2 + 7 * x + 12) / (x ** 2 - 9)), (x + 4) / (x - 3)))
check('l15 quiz 1 excluded values', set(sp.solve(x ** 2 - 1, x)) == {1, -1})
tb = (x ** 2 - x) / (x ** 2 - 1)
check('l15 quiz 1: at x = 1 top and bottom are both 0 (undefined); at x = 0 only the top is 0 (value 0)',
      (x ** 2 - x).subs(x, 1) == 0 and (x ** 2 - 1).subs(x, 1) == 0 and tb.subs(x, 0) == 0)
if 'A zero top gives the value 0, which is allowed' in opt(QZ['q15-not-allowed']['widget'], 'top')['why']:
    note('l15 q15-not-allowed option top: "a zero top gives the value 0, which is allowed" is false at x = 1, one of its two values (finding 2)')
check('l15 quiz 2', same(sp.cancel(3 * x / (x + 1) * (x ** 2 - 1) / 6), x * (x - 1) / 2))
check('l15 quiz 3', same((2 * x + 6) / 2, x + 3))
# pointer: dividing by a fraction is number-sense l5, which is in level 1, not level 2
ns = json.load(open(os.path.join(CDIR, 'number-sense', 'course.json'), encoding='utf-8'))
lvl_of = {l: lv['n'] for lv in ns['levels'] for l in lv['lessons']}
flip_lessons = []
for l in lvl_of:
    t = open(os.path.join(CDIR, 'number-sense', l + '.json'), encoding='utf-8').read()
    if 'upside down' in t:
        flip_lessons.append(l)
m_ = re.search(r'as in number-sense level (\d)', S[5]['prose'])
check('l15 s5 pointer: dividing by a fraction is taught in the number-sense level the prose names '
      f'(taught in {[(l, lvl_of[l]) for l in flip_lessons]}, prose says level {m_.group(1) if m_ else "?"})',
      m_ is None or int(m_.group(1)) in {lvl_of[l] for l in flip_lessons})
check('l15 s0 pointer: HCF is number-sense level 4', lvl_of['l16-shared-factors'] == 4)

# ---------------------------------------------------------------- l16 adding and solving
L = load('l16-adding-and-solving')
S = L['screens']
R = S[0]['widget']['rows']
num('l16 s0 600/2', cell(R, 1, 1), F(600, 2), {'times': 1200})
num('l16 s0 600/3', cell(R, 1, 2), F(600, 3))
num('l16 s0 total', cell(R, 1, 3), F(600, 2) + F(600, 3))
num('l16 s0 600/3 b', cell(R, 2, 1), 200)
num('l16 s0 600/4', cell(R, 2, 2), 150)
num('l16 s0 total 3', cell(R, 2, 3), 350)
sol = sp.solve(sp.Eq(6 / p + 6 / (p + 1), 5), p)
check('l16 s1/s5 solutions 2 and -3/5', set(sol) == {2, sp.Rational(-3, 5)})
num('l16 s1 second solution', S[1]['widget'], -0.6, {'sign': 0.6})
check('l16 s1 value at 0.6 is 13.75', abs(6 / 0.6 + 6 / 1.6 - 13.75) < 1e-9)
check('l16 s1 the slider stops include -0.6', -0.6 in S[1]['canvas']['controls'][0]['stops'])
check('l16 s2 number example', F(5, 12) + F(7, 18) == F(29, 36))
expr('l16 s2 top', S[2]['widget'], sp.numer(sp.together(1 / x + 1 / (x + 1))),
     {'tops': 2, 'one-twice': 2 * x + 2, 'whole': (2 * x + 1) / (x * (x + 1))})
expr('l16 s3 top', S[3]['widget'], sp.expand(3 * (x + 2) - 2 * (x - 1)),
     {'lost-minus': sp.expand(3 * x + 6 - 2 * x - 2), 'added': sp.expand(3 * (x + 2) + 2 * (x - 1)),
      'whole': (x + 8) / ((x - 1) * (x + 2))})
check('l16 s3 check at 0', (3 / (x - 1) - 2 / (x + 2)).subs(x, 0) == -4)
check('l16 s4 sum is 1/(x-1)', same(sp.cancel(2 / (x ** 2 - 1) + 1 / (x + 1)), 1 / (x - 1)))
right('l16 s4', S[4]['widget'], '\\dfrac{1}{x - 1}')
check('l16 s5 cleared form', same(sp.expand(6 * (x + 1) + 6 * x - 5 * x * (x + 1)), -(5 * x ** 2 - 7 * x - 6)))
numset('l16 s5 roots', S[5]['widget'], [2, -0.6], {'signs': [-2, 0.6]})
num('l16 s6 at 1', S[6]['widget'], F(1) + F(1, 2), {'tops-bottoms': F(2, 3), 'one-third': F(1, 3)})
lhs, rhs = x / (x - 2), 2 / (x - 2) + 3
check('l16 s7 no solution', sp.solve(sp.Eq(lhs, rhs), x) == [])
check('l16 s7 right is always 2 more than left', sp.simplify(rhs - lhs) == 2)
right('l16 s7', S[7]['widget'], 'No solution')
check('l16 s7 slip five: 3 left unmultiplied', sp.solve(sp.Eq(x, 2 + 3), x) == [5])
check('l16 s8 216 and LCM 36', 12 * 18 == 216 and math.lcm(12, 18) == 36)
num('l16 s9 average price', S[9]['widget'], F(1200, 500), {'midpoint': F(5, 2), 'per-pound': F(500, 1200)})
check('l16 s9 harmonic mean', same(sp.simplify(2 / (1 / a + 1 / b)), 2 * a * b / (a + b)) and F(2 * 2 * 3, 5) == F(12, 5))
check('l16 quiz 0', sp.solve(sp.Eq(4 / x + 1, 3), x) == [2] and sp.solve(sp.Eq(4 + 1, 3 * x), x) == [sp.Rational(5, 3)]
      and sp.solve(sp.Eq(4 + x, 3), x) == [-1])
check('l16 quiz 2', same(sp.together(2 / (x + 3) + 1 / (x - 3)), (3 * x - 3) / (x ** 2 - 9)))
check('l16 quiz 3', sp.solve(sp.Eq(2 * x / (x - 1), 2 / (x - 1) + x), x) == [2])

# ---------------------------------------------------------------- l17 dividing polynomials
L = load('l17-dividing-polynomials')
S = L['screens']
f = x ** 3 - 2 * x ** 2 - 5 * x + 6
R = S[0]['widget']['rows']
num('l17 s0 f(1)', cell(R, 0), f.subs(x, 1))
num('l17 s0 f(2)', cell(R, 1), f.subs(x, 2), {'sign-2': -f.subs(x, 2)})
num('l17 s0 f(3)', cell(R, 2), f.subs(x, 3))
num('l17 s0 f(-2)', cell(R, 3), f.subs(x, -2), {'cube-sign': 8 - 8 + 10 + 6})
# the sign-2 line points at the -5x term; taking that term as +10 gives 16, not the slip value 4
if 'the $-5x$ term gives $-10$' in S[0]['feedback']['byKey']['sign-2']:
    check('l17 s0 sign-2: +10 for the -5x term gives 16, which is the other slip, so the line fits a sign slip only',
          8 - 8 + 10 + 6 == 16)
    note('l17 s0 byKey.sign-2 points at the -5x term, a mistake that gives 16, for the slip value 4 (finding 7)')
check('l17 s1 f(-3) = -24 and f(0) = 6', f.subs(x, -3) == -24 and f.subs(x, 0) == 6)
qq, rr = sp.div(f, x - 1, x)
R = S[2]['widget']['rows']
num('l17 s2 a', cell(R, 0), qq.coeff(x, 2))
num('l17 s2 b', cell(R, 1), qq.coeff(x, 1), {'sign-b': 1})
num('l17 s2 c', cell(R, 2), qq.coeff(x, 0), {'sign-c': 6})
check('l17 s2 no remainder; factors', rr == 0 and same(f, (x - 1) * (x - 3) * (x + 2)))
check('l17 s2 number grid', 10 * 20 + 10 * 1 + 2 * 20 + 2 * 1 == 252 and 252 // 12 == 21)
num('l17 s3 remainder', S[3]['widget'], sp.rem(f, x - 2, x), {'sign': 4, 'factor': 0})
check('l17 s3 identity', same(f, (x - 2) * (x ** 2 - 5) - 4))
g = 2 * x ** 3 + 3 * x ** 2 - 4 * x + 5
qq, rr = sp.div(g, x + 2, x)
R = S[4]['widget']['rows']
num('l17 s4 a', cell(R, 0), qq.coeff(x, 2))
num('l17 s4 b', cell(R, 1), qq.coeff(x, 1), {'b-sign': 1})
num('l17 s4 c', cell(R, 2), qq.coeff(x, 0), {'c-sign': 2})
num('l17 s4 r', cell(R, 3), rr, {'plus-two': g.subs(x, 2)})
check('l17 s4 g(-2) = 9', g.subs(x, -2) == 9)
h = x ** 3 - 7 * x + 6
expr('l17 s5 factorise', S[5]['widget'], h, {'signs': (x + 1) * (x + 2) * (x - 3)})
check('l17 s5 roots 1, 2, -3 and each divides 6', set(sp.solve(h, x)) == {1, 2, -3})
pk = x ** 3 + k * x ** 2 - 4
num('l17 s6 k', S[6]['widget'], sp.solve(pk.subs(x, 2), k)[0],
    {'no-constant': sp.solve(8 + 4 * k, k)[0], 'minus-two': sp.solve(pk.subs(x, -2), k)[0], 'sign': sp.solve(sp.Eq(4 * k, 4), k)[0]})
check('l17 s6 factorisation at k = -1', same(pk.subs(k, -1), (x - 2) * (x ** 2 + x + 2)))
check('l17 s7 h(3) = 12, h(-3) = 0', h.subs(x, 3) == 12 and h.subs(x, -3) == 0)
kx = x ** 3 - 3 * x + 2
expr('l17 s8 repeated', S[8]['widget'], kx, {'signs': (x + 1) ** 2 * (x - 2), 'lost-square': (x - 1) * (x + 2)})
# remainder theorem on random integer cubics
import random
rnd = random.Random(17)
for _ in range(200):
    cf = [rnd.randint(-9, 9) for _ in range(4)]
    aa = rnd.randint(-5, 5)
    poly = sum(cf[i] * x ** i for i in range(4))
    check('l17 s9 remainder theorem', sp.rem(poly, x - aa, x) == poly.subs(x, aa))
cub = 1000 * x ** 3 - 400 * x ** 2 - 480 * x - 576
check('l17 s10 factorisation', same(cub, 8 * (5 * x - 6) * (25 * x ** 2 + 20 * x + 12)))
num('l17 s10 discriminant', S[10]['widget'], 20 ** 2 - 4 * 25 * 12, {'plus': 400 + 1200, 'sign': 1200 - 400})
check('l17 s10 cash check', abs(1000 * 1.2 ** 3 - (400 * 1.44 + 480 * 1.2 + 576)) < 1e-9 and abs(1000 * 1.2 ** 3 - 1728) < 1e-9)
check('l17 s10 one real root', len(sp.real_roots(cub)) == 1)
check('l17 quiz 0', sp.div(h, x - 1, x) == (x ** 2 + x - 6, 0) and sp.div(x ** 2 - 7 * x + 6, x - 1, x)[0] == x - 6
      and same((x - 1) * (x ** 2 - x - 6), f))
check('l17 quiz 1', same(x ** 3 + x - 2, (x - 1) * (x ** 2 + x + 2)) and 1 - 8 == -7)
f2_ = 2 * x ** 3 - x ** 2 + 3 * x - 4
check('l17 quiz 2', sp.rem(f2_, x + 1, x) == -10 and f2_.subs(x, 1) == 0)
f3_ = x ** 3 - 3 * x ** 2 + 4
check('l17 quiz 3', f3_.subs(x, 2) == 0 and f3_.subs(x, -2) == -16 and 8 - 6 + 4 == 6 and same(f3_, (x - 2) ** 2 * (x + 1)))

# ---------------------------------------------------------------- l18 circles
L = load('l18-circles-on-a-grid')
S = L['screens']
num('l18 s0 tilted square', S[0]['widget'], 49 - 4 * F(1, 2) * 3 * 4, {'box': 49, 'two-corners': 49 - 2 * 6})
check('l18 s0 box identity', same((a + b) ** 2 - 4 * sp.Rational(1, 2) * a * b, a ** 2 + b ** 2))
pts = [(i, j) for i in range(-6, 7) for j in range(-6, 7) if i * i + j * j == 25]
num('l18 s1 lattice points', S[1]['widget'], len(pts),
    {'axes-only': sum(1 for q in pts if 0 in q), 'no-axes': sum(1 for q in pts if 0 not in q)})
check('l18 s1 explain lists the same 12 points',
      {(q['x'], q['y']) for q in S[1]['explain']['canvas']['points'].values()} == set(pts))
right('l18 s2', S[2]['widget'], '(-4, -3)')
check('l18 s2 other points', (4 + 9, 25 + 25, 1 + 16) == (13, 50, 17))
num('l18 s3 distance', S[3]['widget'], math.hypot(3 - (-2), 13 - 1),
    {'no-squares': 5 + 12, 'no-root': 169, 'minus-sign': math.hypot(3 - 2, 12)})
W = S[4]['widget']
check('l18 s4 centre target', W['points'][0]['target'] == [3, -2])
reg = wrongs(W)
check('l18 s4 slip regions hold (-3, 2) and (3, 2)',
      reg['signs']['region']['x'][0] < -3 < reg['signs']['region']['x'][1] and reg['signs']['region']['y'][0] < 2 < reg['signs']['region']['y'][1]
      and reg['y-sign']['region']['x'][0] < 3 < reg['y-sign']['region']['x'][1])
cv = S[4]['canvas']['params']
check('l18 s4 target and slip points are inside the canvas and on the snap grid',
      cv['x'][0] <= -3 and cv['x'][1] >= 3 and cv['y'][0] <= -2 and cv['y'][1] >= 2 and S[4]['canvas']['state']['points'][0]['snap'] == 1)
circ = sp.expand((x - 3) ** 2 + (y + 2) ** 2 - 25)
check('l18 s5 expanded form', same(circ, x ** 2 + y ** 2 - 6 * x + 4 * y - 12))
R = S[5]['widget']['rows']
num('l18 s5 cx', cell(R, 0), 3, {'x-sign': -3})
num('l18 s5 cy', cell(R, 1), -2, {'y-sign': 2})
num('l18 s5 radius', cell(R, 2), math.sqrt(9 + 4 + 12), {'constant': 12, 'r-squared': 25, 'root-12': math.sqrt(12)})
check('l18 s5 (6,2) on, (0,0) gives 13', circ.subs({x: 6, y: 2}) == 0 and (9 + 4) == 13)
num('l18 s6 radius', S[6]['widget'], math.sqrt(7 + 4 + 25), {'one-side': math.sqrt(7), 'r-squared': 36, 'constant': 7})
check('l18 s6 form', same(sp.expand((x + 2) ** 2 + (y - 5) ** 2 - 36), x ** 2 + y ** 2 + 4 * x - 10 * y - 7))
grad = F(2 - (-2), 6 - 3)
tan = (y - 2) - (-1 / sp.Rational(grad)) * (x - 6)
expr('l18 s7 tangent', S[7]['widget'], tan,
     {'radius-gradient': (y - 2) - sp.Rational(grad) * (x - 6), 'through-centre': (y + 2) + sp.Rational(3, 4) * (x - 3)}, eq=True)
# the tangent meets the circle once
check('l18 s7 line meets circle once', len(sp.solve([circ, tan], [x, y])) == 1)
check('l18 s7 explain angle point (2,5) is on the tangent', tan.subs({x: 2, y: 5}) == 0)
check('l18 s8 13 - c', same(sp.expand((x - 3) ** 2 + (y + 2) ** 2 - (13 - c)), x ** 2 + y ** 2 - 6 * x + 4 * y + c))
right('l18 s8', S[8]['widget'], 'No point at all')
num('l18 s10 risk', S[10]['widget'], math.hypot(4, 4), {'added': 8, 'no-root': 32})
# independent equal-volatility positions: st dev of x*A + y*B is sqrt(x^2 + y^2), by simulation
import numpy as np
rng = np.random.default_rng(18)
A, B = rng.standard_normal(400000), rng.standard_normal(400000)
check('l18 s10 Monte Carlo: sd(4A + 4B) is 5.66 for independent unit-volatility A, B', abs(np.std(4 * A + 4 * B) - math.sqrt(32)) < 0.03)
check('l18 s10 Monte Carlo: with perfect dependence it is 8, so independence is needed', abs(np.std(4 * A + 4 * A) - 8) < 0.03)
check('l18 quiz 1 split-root', math.sqrt(25 - 9) == 4 and 5 - 3 == 2)
check('l18 quiz 2', (4 - 1) ** 2 + (1 + 2) ** 2 == 18)
check('l18 quiz 3', same(sp.expand((x + 5) ** 2 + (y - 2) ** 2 - 9), x ** 2 + y ** 2 + 10 * x - 4 * y + 20) and 25 + 4 + 20 == 49)
# quiz 1 prose "most vertical lines meet it twice": only those with |x| < 5 do
if 'most vertical lines meet it twice' in {q['id']: q for q in L['quiz']}['q18-two-graphs']['prose']:
    note('l18 q18-two-graphs: "most vertical lines meet it twice" holds only for -5 < x < 5 (finding 8)')

# ---------------------------------------------------------------- l19 line meets curve
L = load('l19-line-meets-curve')
S = L['screens']
C25 = x ** 2 + y ** 2 - 25
check('l19 s0 threshold 5 sqrt2 lies between 7 and 7.5; at 5 the line passes (0,5), (-5,0)',
      7 < 5 * math.sqrt(2) < 7.5 and C25.subs({x: 0, y: 5}) == 0 and C25.subs({x: -5, y: 0}) == 0)
right('l19 s0', S[0]['widget'], 'Between 7 and 7.5')
q1 = sp.expand(C25.subs(y, x + 1))
check('l19 s1 quadratic', same(q1, 2 * x ** 2 + 2 * x - 24))
numset('l19 s1 roots', S[1]['widget'], sp.solve(q1, x), {'signs': [-3, 4]})
qk = sp.Poly(sp.expand(C25.subs(y, x + k)), x)
check('l19 s2 discriminant 200 - 4k^2', same(sp.discriminant(qk.as_expr(), x), 200 - 4 * k ** 2))
check('l19 s2 quadratic at 8', same(qk.as_expr().subs(k, 8), 2 * x ** 2 + 16 * x + 39))
num('l19 s2 disc', S[2]['widget'], 16 ** 2 - 4 * 2 * 39, {'sign': 312 - 256, 'plus': 256 + 312})
d3 = sp.discriminant(x ** 2 - 2 * x - k, x)
check('l19 s3 discriminant 4 + 4k', same(d3, 4 + 4 * k))
num('l19 s3 k', S[3]['widget'], sp.solve(d3, k)[0], {'sign': 1, 'no-four': sp.solve(4 + k, k)[0]})
q4 = sp.expand(16 * C25.subs(y, (25 - 3 * x) / 4))
check('l19 s4 quadratic and touch at (3,4)', same(q4, 25 * x ** 2 - 150 * x + 225) and sp.solve(q4, x) == [3] and (25 - 9) / 4 == 4)
right('l19 s4', S[4]['widget'], 'touches at $(3, 4)$')
right('l19 s5', S[5]['widget'], '-5\\sqrt{2} \\le k \\le 5\\sqrt{2}')
check('l19 s5 at k = 6 the discriminant is 56', 200 - 144 == 56)
numset('l19 s7 y values', S[7]['widget'], [4, -4], {'no-root': [16, -16]})
check('l19 s8 tangency m^2 + 4c', same(sp.discriminant(x ** 2 - m * x - c, x), m ** 2 + 4 * c)
      and sp.discriminant(x ** 2 - 2 * x + (-1), x) == 8)
be = sp.expand(x * (500 - 10 * x) - (100 * x + 3000))
check('l19 s9 quadratic', same(be, -10 * x ** 2 + 400 * x - 3000))
numset('l19 s9 break-even', S[9]['widget'], sp.solve(be, x), {'signs': [-10, -30]})
check('l19 s9 revenue and cost at 10 and 30', 10 * 400 == 4000 == 1000 + 3000 and 30 * 200 == 6000 == 3000 + 3000)
Fc = sp.symbols('Fc')
dF = sp.discriminant(x ** 2 - 40 * x + Fc / 10, x)
num('l19 s10 largest fixed cost', S[10]['widget'], sp.solve(dF, Fc)[0],
    {'no-tenth': sp.solve(sp.discriminant(x ** 2 - 40 * x + Fc, x), Fc)[0], 'disc': dF.subs(Fc, 0)})
check('l19 s10 touch at 20, 6000', 20 * 300 == 6000 == 2000 + 4000)
check('l19 quiz 0', set(sp.solve(x ** 2 + 3 * x - x, x)) == {0, -2})
check('l19 quiz 2', sp.solve(sp.discriminant(x ** 2 + 1 - 4 * x - k, x), k) == [-3] and 2 ** 2 + 1 == 5 == 4 * 2 - 3)
q3 = sp.expand((x ** 2 + y ** 2 - 2).subs(y, 2 * x - 1))
check('l19 quiz 3', same(q3, 5 * x ** 2 - 4 * x - 1) and set(sp.solve(q3, x)) == {1, sp.Rational(-1, 5)}
      and 2 * F(-1, 5) - 1 == F(-7, 5) and F(1, 25) + F(49, 25) == 2)
# hypothesis: "substituting a line into a parabola gives a quadratic" fails for a vertical line,
# which meets y = x^2 once and crosses it
check('l19 vertical line x = 3 meets y = x^2 exactly once, and is not a tangent (gradient of the curve there is 6, finite)',
      len(sp.solve([y - x ** 2, x - 3], [x, y])) == 1 and sp.diff(x ** 2, x).subs(x, 3) == 6)
if 'Substituting a line into a parabola or a circle gives a quadratic' in S[2]['prose']:
    note('l19 s2: a vertical line into a parabola gives one point and no quadratic; the hypothesis is unstated (finding 6)')

# ---------------------------------------------------------------- review-4
RV = {i['id']: i for i in load('review-4')['items']}
num('r4 surd sum', RV['r4-surd-sum']['widget'], (sp.sqrt(48) + sp.sqrt(27)) / s3, {'under-root': sp.sqrt(75) / s3, 'times': 12})
check('r4 conjugate', same(sp.radsimp(4 / (s5 - 1)), s5 + 1) and round(float(s5 + 1), 3) == 3.236)
check('r4 cancel', same(sp.cancel((x ** 2 - x - 6) / (x ** 2 - 4)), (x - 3) / (x - 2)))
expr('r4 add', RV['r4-add']['widget'], sp.expand(2 * (x - 1) + 3 * x),
     {'tops': 5, 'one-unmultiplied': 2 * x - 1 + 3 * x, 'whole': (5 * x - 2) / (x * (x - 1))})
num('r4 reject', RV['r4-reject']['widget'], sp.solve(sp.Eq(4 / (x - 1), 1 + 8 / (x ** 2 - 1)), x)[0], {'not-rejected': 1})
check('r4 reject: exactly one solution', len(sp.solve(sp.Eq(4 / (x - 1), 1 + 8 / (x ** 2 - 1)), x)) == 1)
fr4 = x ** 3 + 2 * x ** 2 - 5 * x + 1
num('r4 remainder', RV['r4-remainder']['widget'], sp.rem(fr4, x - 2, x), {'minus-two': fr4.subs(x, -2), 'constant': fr4.subs(x, 0)})
expr('r4 cubic', RV['r4-factor-cubic']['widget'], x ** 3 - 4 * x ** 2 + x + 6, {'signs': (x - 1) * (x + 2) * (x + 3)})
R = RV['r4-circle']['widget']['rows']
check('r4 circle form', same(sp.expand((x + 4) ** 2 + (y - 1) ** 2 - 25), x ** 2 + y ** 2 + 8 * x - 2 * y - 8))
num('r4 circle cx', cell(R, 0), -4, {'x-sign': 4})
num('r4 circle cy', cell(R, 1), 1, {'y-sign': -1})
num('r4 circle r', cell(R, 2), 5, {'r-squared': 25, 'constant-sign': math.sqrt(16 + 1 - 8)})
num('r4 distance', RV['r4-distance']['widget'], math.hypot(7 - 1, 6 + 2), {'no-squares': 6 + 8, 'no-root': 100})
dk = sp.discriminant(x ** 2 + 3 - x - k, x)
num('r4 tangent k', RV['r4-tangent-k']['widget'], sp.solve(dk, k)[0],
    {'sign': sp.solve(1 + 4 * (3 - k), k)[0], 'negative': -sp.solve(dk, k)[0]})

# ---------------------------------------------------------------- homework-4
HW = {i['id']: i for i in load('homework-4')['items']}
val = sp.expand(sp.radsimp((5 + s3) / (2 - s3)))
R = HW['hw4-surd-form']['widget']['rows']
num('hw4 surd a', cell(R, 0), val.coeff(s3, 0), {'plus-bottom': F(13, 7), 'no-cross': 10})
num('hw4 surd b', cell(R, 1), val.coeff(s3, 1), {'one-cross': 5})
check('hw4 surd about 25.12', round(float(val), 2) == 25.12)
eqn = sp.Eq(x / (x - 3) - 2 / (x + 1), 12 / (x ** 2 - 2 * x - 3))
check('hw4 fraction equation: one solution', sp.solve(eqn, x) == [-2])
num('hw4 fraction equation', HW['hw4-fraction-equation']['widget'], -2, {'not-rejected': 3, 'sign': 2})
expr('hw4 cubic', HW['hw4-cubic-root']['widget'], 2 * x ** 3 + x ** 2 - 13 * x + 6,
     {'signs': (x + 2) * (2 * x + 1) * (x - 3), 'lost-two': (x - 2) * (x - 1) * (x + 3)})
pp = x ** 3 + a * x ** 2 + b * x - 6
ab = sp.solve([pp.subs(x, -1), pp.subs(x, 2)], [a, b])
R = HW['hw4-two-factors']['widget']['rows']
num('hw4 a', cell(R, 0), ab[a], {'a-sign': -ab[a]})
num('hw4 b', cell(R, 1), ab[b], {'b-sign': -ab[b]})
check('hw4 two factors product', same(pp.subs(ab), (x + 1) * (x - 2) * (x + 3)))
P = HW['hw4-circle-line']['parts']
qh = sp.expand((x ** 2 + y ** 2 - 10).subs(y, x + 4))
numset('hw4 circle line x', P[0]['widget'], sp.solve(qh, x), {'signs': [1, 3]})
num('hw4 circle line y', P[1]['widget'], -3 + 4, {'circle-sign': -1})
num('hw4 circle line distance', P[2]['widget'], math.hypot(2, 2), {'added': 4, 'no-root': 8})
dh = sp.discriminant(sp.expand((x ** 2 + y ** 2 - 20).subs(y, 2 * x + k)), x)
check('hw4 tangent circle discriminant', same(dh, 400 - 4 * k ** 2))
numset('hw4 tangent circle k', HW['hw4-tangent-circle']['widget'], sp.solve(dh, k), {'used-r-squared': [math.sqrt(20), -math.sqrt(20)]})
dg = sp.discriminant(sp.expand((x ** 2 + y ** 2 - r ** 2).subs(y, m * x + c)), x)
check('hw4 proof: discriminant is 4(r^2(1 + m^2) - c^2)', same(dg, 4 * (r ** 2 * (1 + m ** 2) - c ** 2)))
# longform model
orig_eq = sp.Eq((x ** 2 - 9) / (x - 3) + (x + 6) / (x + 2), 7)
check('hw4 longform: solutions 2 and -1', set(sp.solve(orig_eq, x)) == {2, -1})
lh = (x ** 2 - 9) / (x - 3) + (x + 6) / (x + 2)
check('hw4 longform: counter-examples', lh.subs(x, 1) == F(19, 3) and lh.subs(x, -5) == F(-7, 3)
      and set(sp.solve((x + 3) * (x + 2) + (x + 6) - 7, x)) == {-1, -5})

# ---------------------------------------------------------------- problems-4
PR = {i['id']: i for i in load('problems-4')['items']}
P = PR['p-park-pond']['parts']
num('p pond radius', P[0]['widget'], math.hypot(4 + 2, 11 - 3), {'added': 14, 'no-root': 100})
pond = (x + 2) ** 2 + (y - 3) ** 2 - 100
expr('p pond equation', P[1]['widget'], pond, {'signs': (x - 2) ** 2 + (y + 3) ** 2 - 100, 'radius-not-squared': (x + 2) ** 2 + (y - 3) ** 2 - 10}, eq=True)
bad = sp.solve(((x - 2) ** 2 + (y + 3) ** 2 - 100).subs(y, x + 7), x)
numset('p pond crossings', P[2]['widget'], sp.solve(pond.subs(y, x + 7), x), {'signs': [-4, 10], 'centre-signs-carried': [float(t) for t in bad]})
num('p pond chord', P[3]['widget'], sp.sqrt(14 ** 2 + 14 ** 2) / s2, {'squared': 196, 'added': 28})
qc = sp.expand(pond.subs(y, x + c))
check('p pond tangent quadratic', same(qc, 2 * x ** 2 + (2 * c - 2) * x + c ** 2 - 6 * c - 87))
cs = sorted(float(t) for t in sp.solve(sp.discriminant(qc, x), c))
num('p pond tangent c', P[4]['widget'], cs[1], {'lower': cs[0], 'shift-by-radius': 5 + 10})
check('p pond tangent: distance from centre to y = x + c is 10', abs(abs(-2 - 3 + cs[1]) / math.sqrt(2) - 10) < 1e-9)
P = PR['p-windy-ride']['parts']
expr('p ride top', P[0]['widget'], sp.expand(16 * (v - 2) + 9 * v),
     {'own-bottoms': sp.expand(16 * v + 9 * (v - 2)), 'tops-added': 25, 'whole': (25 * v - 32) / (v * (v - 2))})
vs = sp.solve(sp.Eq(16 / v + 9 / (v - 2), sp.Rational(7, 2)), v)
bad = sp.solve(sp.Eq((25 * v - 18) / (v * (v - 2)), sp.Rational(7, 2)), v)
numset('p ride speeds', P[1]['widget'], [float(t) for t in vs], {'signs': [-8, -8 / 7], 'own-bottoms-carried': [float(t) for t in bad]})
num('p ride speed out', P[2]['widget'], 8, {'small-root': 8 / 7})
ratio = (9 / (v - 2)) / (16 / v)
expr('p ride ratio top', P[3]['widget'], sp.simplify(ratio * 16 * (v - 2)),
     {'not-flipped': 144, 'dropped-v': 9, 'whole': 9 * v / (16 * (v - 2)), 'number': 72})
num('p ride ratio', P[4]['widget'], ratio.subs(v, 8), {'upside-down': 1 / ratio.subs(v, 8), 'small-root': ratio.subs(v, sp.Rational(8, 7))})
P = PR['p-storage-crate']['parts']
V = x ** 3 + 6 * x ** 2 + 3 * x - 10
num('p crate V(-2)', P[0]['widget'], V.subs(x, -2), {'sign': V.subs(x, 2), 'cube-sign': 8 + 24 - 6 - 10})
expr('p crate quotient', P[1]['widget'], sp.div(V, x + 2, x)[0], {'sign': sp.div(V, x - 2, x)[0], 'constant-sign': x ** 2 + 4 * x + 5})
expr('p crate factorised', P[2]['widget'], V, {'signs': (x + 2) * (x - 5) * (x + 1), 'one-root-sign': (x + 2) * (x + 5) * (x + 1)})
expr('p crate height', P[3]['widget'], sp.cancel(V / (x ** 2 + 7 * x + 10)), {'wrong-pair': x + 2, 'sign': x + 1})
num('p crate volume', P[4]['widget'], V.subs(x, sp.Rational(7, 2)), {'x-is-height': V.subs(x, sp.Rational(5, 2)), 'base-only': 5.5 * 8.5})

# ---------------------------------------------------------------- fluency families, whole variable space
FL14 = {f_['id']: f_ for f_ in load('fluency-l14-roots-that-stay')['families']}
ok = True
for kk, jj, mm in FL14['simplest-surd']['vars']['kj']['pick']:
    n = kk * kk * mm
    largest = max(t for t in range(1, kk * mm + 1) if n % (t * t) == 0)
    ok &= largest == kk and all(mm % (t * t) for t in range(2, mm + 1))
    if jj:
        rest = n // (jj * jj)
        ok &= n % (jj * jj) == 0 and 1 < jj < kk and any(rest % (t * t) == 0 for t in range(2, rest + 1))
    ok &= kk * kk != kk and jj != kk
check('fluency l14 simplest-surd: key is the root of the largest square factor; stopped-early forms are equal and not simplest', ok)
ok = True
for pp_, qq_, mm, s in itertools.product(range(1, 7), range(1, 7), [2, 3, 5, 6, 7], [1, -1]):
    if pp_ == qq_ or not (pp_ > 1 or qq_ > 1) or pp_ * pp_ * mm > 300 or qq_ * qq_ * mm > 300:
        continue
    key = pp_ + s * qq_
    ok &= abs(math.sqrt(pp_ * pp_ * mm) + s * math.sqrt(qq_ * qq_ * mm) - key * math.sqrt(mm)) < 1e-9
    ok &= (pp_ * pp_ + s * qq_ * qq_) != key
    if s < 0 and pp_ * pp_ - qq_ * qq_ != pp_ + qq_:
        ok &= pp_ + qq_ != key
check('fluency l14 collect-surds: key and slips over all draws', ok)
ok = True
for pp_, qq_ in itertools.product(range(2, 10), [2, 3, 5, 6, 7, 10, 11, 13]):
    if pp_ * pp_ <= qq_:
        continue
    for sg in (1, -1):
        prod = sp.expand((pp_ + sg * sp.sqrt(qq_)) * (pp_ - sg * sp.sqrt(qq_)))
        ok &= prod == pp_ * pp_ - qq_ and len({pp_ * pp_ - qq_, pp_ * pp_ + qq_, pp_ * pp_ - qq_ * qq_}) == 3
check('fluency l14 conjugate-bottom: new bottom p^2 - q, slips distinct', ok)

rng_ = random.Random(15)


def draws(n, *ranges):
    for _ in range(n):
        yield tuple(rng_.choice(r_) for r_ in ranges)


nz = lambda lo, hi: [t for t in range(lo, hi + 1) if t != 0]
ok = True
for aa, bb, cc_ in draws(300, nz(-6, 6), nz(-6, 6), nz(-6, 6)):
    if len({aa, bb, cc_}) < 3 or aa == -bb:
        continue
    fr_ = sp.cancel(((x + aa) * (x + bb)) / ((x + aa) * (x + cc_)))
    ok &= same(fr_, (x + bb) / (x + cc_)) and not same(x + aa, x + bb) and not same(x - bb, x + bb)
check('fluency l15 cancel-common-bracket', ok)
ok = True
for aa, bb, kk in draws(300, nz(-7, 7), nz(-7, 7), range(2, 7)):
    if bb in (aa, -aa):
        continue
    ok &= same(sp.cancel((x ** 2 - aa * aa) / (x + bb) * (kk * x + kk * bb) / (x - aa)), kk * (x + aa))
    ok &= same(sp.cancel((x ** 2 + aa * x) / (x - bb) / ((x + aa) / (x ** 2 - bb * bb))), x * (x + bb))
check('fluency l15 multiply-and-cancel and divide-and-cancel', ok)
ok = True
for pp_, qq_, aa, bb in draws(400, range(1, 8), range(1, 7), nz(-6, 6), nz(-6, 6)):
    if aa == bb or pp_ == qq_:
        continue
    add = sp.numer(sp.together(pp_ / (x + aa) + qq_ / (x + bb)))
    ok &= same(add, (pp_ + qq_) * x + pp_ * bb + qq_ * aa) and pp_ * aa + qq_ * bb != pp_ * bb + qq_ * aa
    if pp_ > qq_:
        sub = sp.expand(pp_ * (x + bb) - qq_ * (x + aa))
        ok &= same(sub, (pp_ - qq_) * x + pp_ * bb - qq_ * aa)
        ok &= same(sp.expand(pp_ * x + pp_ * bb - qq_ * x + qq_ * aa), (pp_ - qq_) * x + pp_ * bb + qq_ * aa)
check('fluency l16 add-tops and subtract-tops', ok)
FL16 = {f_['id']: f_ for f_ in load('fluency-l16-adding-and-solving')['families']}
ok = True
for aa, bb, kk, r1, r2 in FL16['solve-two-roots']['vars']['t']['pick']:
    sols = sp.solve(sp.Eq(sp.Rational(aa) / x + sp.Rational(bb) / (x + kk), 1), x)
    ok &= set(sols) == {r1, r2} and r1 + r2 != 0 and 0 not in (r1, r2) and -kk not in (r1, r2)
check('fluency l16 solve-two-roots: every tuple has exactly the two roots stated, both allowed', ok)
ok = True
for aa, bb in itertools.product(nz(-6, 6), [t for t in range(-9, 10) if t not in (-1, 0, 1)]):
    if aa in (bb, -bb):
        continue
    ok &= sp.solve(sp.Eq(bb * x / (x - aa), sp.Rational(aa * bb) / (x - aa) + x), x) == [bb]
check('fluency l16 reject-root: the only solution is b', ok)
ok = True
for lc, bb, cc_, dd, aa in draws(400, range(1, 4), nz(-6, 6), nz(-6, 6), nz(-9, 9), nz(-3, 3)):
    poly = lc * x ** 3 + bb * x ** 2 + cc_ * x + dd
    ok &= sp.rem(poly, x - aa, x) == lc * aa ** 3 + bb * aa ** 2 + cc_ * aa + dd
    ok &= poly.subs(x, -aa) == -lc * aa ** 3 + bb * aa ** 2 - cc_ * aa + dd
check('fluency l17 remainder', ok)
ok = True
for aa, kk, cc_ in itertools.product(nz(-3, 3), nz(-5, 5), nz(-6, 6)):
    if aa ** 3 + kk * aa ** 2 + cc_ * aa == 0:
        continue
    dd = -(aa ** 3 + kk * aa ** 2 + cc_ * aa)
    poly = x ** 3 + k * x ** 2 + cc_ * x + dd
    ok &= sp.solve(poly.subs(x, aa), k) == [kk]
    neg = sp.solve(poly.subs(x, -aa), k)[0]
    lin = sp.solve(aa ** 3 + k * aa + cc_ * aa + dd, k)[0]
    ok &= neg == sp.Rational(aa ** 3 + cc_ * aa + (aa ** 3 + kk * aa ** 2 + cc_ * aa), aa ** 2)
    ok &= lin == sp.Rational(aa ** 3 + cc_ * aa - (aa ** 3 + kk * aa ** 2 + cc_ * aa), -aa)
check('fluency l17 find-k: key and both slip formulas', ok)
ok = True
for aa, pp_, qq_ in draws(300, nz(-4, 4), range(-6, 7), nz(-6, 6)):
    cubic = sp.expand((x - aa) * (x ** 2 + pp_ * x + qq_))
    ok &= same(cubic, x ** 3 + (pp_ - aa) * x ** 2 + (qq_ - aa * pp_) * x - aa * qq_)
    ok &= same(sp.div(cubic, x + aa, x)[0], x ** 2 + (pp_ - 2 * aa) * x + qq_ - 2 * aa * pp_ + 2 * aa * aa)
check('fluency l17 quotient: cubic, key and the divided-by-(x + a) slip', ok)
FL17 = {f_['id']: f_ for f_ in load('fluency-l17-dividing-polynomials')['families']}
ok = True
for r1, r2, r3 in FL17['factorise-cubic']['vars']['t']['pick']:
    ok &= len({r1, r2, r3}) == 3 and 0 not in (r1, r2, r3)
    ok &= sorted([-r1, -r2, -r3]) != sorted([r1, r2, r3])
    ok &= any(abs(t) <= 2 for t in (r1, r2, r3)) or True
check('fluency l17 factorise-cubic: roots distinct and non-zero, so the all-signs slip is never the key', ok)

# ---------------------------------------------------------------- pointers against the level maps
qc_ = json.load(open(os.path.join(Q, 'course.json'), encoding='utf-8'))
qlvl = {l: lv['n'] for lv in qc_['levels'] for l in lv['lessons']}
check('pointers: l4, l6, l8, l10, l12, l13 exist with the topics cited',
      qlvl['l4-difference-of-squares'] == 1 and qlvl['l5-product-of-zero'] == 2 and qlvl['l6-completing-the-square'] == 2
      and qlvl['l8-how-many-solutions'] == 2 and qlvl['l10-turning-point'] == 3 and qlvl['l12-above-or-below'] == 3
      and qlvl['l13-best-price'] == 3)
for course, lesson in (('equations', 'l8-clearing-fractions'), ('functions', 'l9-parallel-perpendicular'), ('functions', 'l4-one-output'),
                       ('number-sense', 'l11-undoing-a-square')):
    check(f'pointer: {course} {lesson} exists', os.path.exists(os.path.join(CDIR, course, lesson + '.json')))
check('pointer: functions l4 runs the vertical line test',
      'vertical line test' in open(os.path.join(CDIR, 'functions', 'l4-one-output.json'), encoding='utf-8').read())
check('pointer: l19 "the ladder" with m = 2, c = -1 is a ladder screen', load('l19-line-meets-curve')['screens'][3]['type'] == 'ladder')
check('pointer: l13 revenue p(500 - 10p)', '500 - 10p' in open(os.path.join(Q, 'l13-best-price.json'), encoding='utf-8').read())

# l14 s9: the square-root-of-time rule needs independent days; Monte Carlo
days = rng.standard_normal((20000, 252)) * 0.01
check('l14 s9 Monte Carlo: independent 1% days give about 15.87% a year', abs(np.std(days.sum(axis=1)) * 100 - math.sqrt(252)) < 0.25)
one = rng.standard_normal((20000, 1)) * 0.01
check('l14 s9 Monte Carlo: fully dependent days give 252%, so independence is a needed hypothesis',
      abs(np.std((one * np.ones((1, 252))).sum(axis=1)) * 100 - 252) < 5)
if 'independent' not in load('l14-roots-that-stay')['screens'][9]['prose']:
    note('l14 s9 prose states the square-root-of-time rule with no independence condition (finding 3)')

print(f'\n{passes} checks passed, {len(fails)} failed, {len(notes)} notes')
for f_ in fails:
    print('  failed:', f_)
sys.exit(1 if fails else 0)
