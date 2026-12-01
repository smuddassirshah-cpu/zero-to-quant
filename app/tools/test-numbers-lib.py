#!/usr/bin/env python3
"""Test for numbers_lib.py (ENGINE-BACKLOG 573) against the real odes level 3 files. Run: python3 app/tools/test-numbers-lib.py
Real values must pass; a deliberately wrong value, a missing path and a wrong format must fail. Exit 0 when all behave."""
import ast, contextlib, io, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from numbers_lib import Level, normalise

lv = Level('odes', 3)
T = 'l10'
good = [
    lv.expect(T, 'screens[3].widget.answer', 3),
    lv.expect(T, 'screens[3].prose', -0.5),                       # "$-0.5$" with a LaTeX minus sign
    lv.expect(T, 'screens[3].prose', 0.5),
    lv.expect(T, 'screens[3].widget.wrong[1].value', 5.3333),
    lv.expect(T, 'screens[3].feedback.byKey.inv', 1.5),
    lv.expect(T, 'screens[3].explain', '(-2, -1.5)'),             # verbatim string
    lv.expect(T, 'screens[3].explain', -1.5, fmt='{:.1f}'),       # exact text
    lv.expect(T, 'screens[3]', 5.3333),                           # search below an object
]
cv = Level('convex', 1)
fr = [
    cv.expect('l4', 'screens', 0.5), cv.expect('l4', 'screens', 0.095),    # \\tfrac12 and a decimal
]
assert abs(__import__('numbers_lib')._numbers(r'$\\frac{3}{4}$ and $\\dfrac{a}{b}$')[-1] - 0.75) < 1e-12
assert 3.0 in __import__('numbers_lib')._numbers(r'$\\tfrac{3}{4}$') and 4.0 in __import__('numbers_lib')._numbers(r'$\\tfrac{3}{4}$')
good += fr
assert normalise('£1{,}214 and −3') == '1214 and -3'
# ENGINE-BACKLOG 582: check_wrongs on a synthetic file (clean wrong, in-tolerance wrong, byKey stating another number), then the real level
sy = Level('odes', 3)
sy.files = {'lx': {'screens': [{'widget': {'kind': 'numeric', 'answer': 10, 'tol': {'abs': 0.5}, 'wrong': [
    {'id': 'clean', 'value': 12}, {'id': 'inside', 'value': 10.4}, {'id': 'rel', 'value': 15, 'tol': {'abs': 0.1}}]},
    'feedback': {'byKey': {'clean': 'You added 3, giving 13.', 'inside': 'Near.', 'rel': 'You made 15.'}}}]}}
with contextlib.redirect_stdout(io.StringIO()):
    hand = sy.check_wrongs()
res = {r[1].split('"')[1]: r[0] for r in sy.results}
ok_w = res == {'clean': True, 'inside': False, 'rel': True} and len(hand) == 1 and '"clean"' in hand[0]
buf2, buf3 = io.StringIO(), io.StringIO()
with contextlib.redirect_stdout(buf2):
    sy.check_wrongs()
with contextlib.redirect_stdout(buf3):
    sy.check_wrongs(verbose=True)
ok_w = ok_w and 'check by hand: 1 byKey' in buf2.getvalue() and 'states' not in buf2.getvalue() and 'states' in buf3.getvalue()
pb = Level('counting-chance', 1)
with contextlib.redirect_stdout(io.StringIO()):
    got = pb.expect('problems', 'items[0].parts[0].widget.answer', 24)
    pb.check_wrongs('problems')
ok_w = ok_w and 'problems-1' in pb.files and got and any(r[0] and 'problems-1' in r[1] for r in pb.results)
print(f"{'PASS' if ok_w else 'FAIL'} check_wrongs: clean passes, in-tolerance fails, other-number byKey listed by hand")
with contextlib.redirect_stdout(io.StringIO()):
    real = Level('odes', 3)
    real.check_wrongs()
ok_w = ok_w and any(r[0] for r in real.results)
if not ok_w:
    sys.exit(1)
# Session V pass 7 (606): hyphenated keys, public claim, stated.
with contextlib.redirect_stdout(io.StringIO()):
    al = Level('alpha', 1)
    h1 = al.expect('l1', 'screens[6].feedback.byKey.test-1', 60)
    c1, c2 = al.claim(1 < 2, 'one below two'), al.claim(2 < 1, 'two below one')
    s_missing = al.stated('l1', 'screens[6].feedback.byKey.test-1', 'a sentence that is not in the text', False)
    s_false = al.stated('l1', 'screens[6].feedback.byKey.test-1', 'no share has 60 days', False)
    s_true = al.stated('l1', 'screens[6].feedback.byKey.test-1', 'no share has 60 days', True)
ok_c = h1 and c1 and not c2 and s_missing and not s_false and s_true
print(f"{'PASS' if ok_c else 'FAIL'} hyphenated key reads, claim records, stated fails only while the false wording is present")
if not ok_c:
    sys.exit(1)
# ENGINE-BACKLOG 1029: check_slips, a slip expression that gives its value, one that gives another, one that does not read, a rounded value
from numbers_lib import slip_eval
sl = Level('odes', 3)
sl.files = {'lx': {'screens': [{'widget': {'kind': 'numeric', 'answer': 1.73, 'tol': {'abs': 0.005}, 'wrong': [
    {'id': 'good', 'value': 0.43, 'tol': {'abs': 0.005}, 'slip': '0.25 * 1.2^3'}, {'id': 'rounded', 'value': 1.4142, 'slip': 'sqrt(2)'},
    {'id': 'bad', 'value': 0.5, 'tol': {'abs': 0.005}, 'slip': '0.25 * 1.2^3'}, {'id': 'prose', 'value': 0.4, 'slip': 'a quarter of it'},
    {'id': 'none', 'value': 9}]}}]}}
with contextlib.redirect_stdout(io.StringIO()):
    n_sl = sl.check_slips()
rs = {r[1].split('"')[1]: r[0] for r in sl.results}
ok_s = n_sl == 4 and rs == {'good': True, 'rounded': True, 'bad': False, 'prose': False} and slip_eval('2^3 + max(1, 2)') == 10 and slip_eval('__import__("os")') is None and slip_eval('1/0') is None
print(f"{'PASS' if ok_s else 'FAIL'} check_slips: matching and rounded expressions pass, a wrong value and unreadable text fail, nothing else is read")
if not ok_s:
    sys.exit(1)
# ENGINE-BACKLOG 1081: slip(), every route of one slip inside its band and outside the key band
sp = Level('odes', 3)
sp.files = {'problems-3': {'items': [{'parts': [{'widget': {'kind': 'numeric', 'answer': 76945, 'tol': {'abs': 5}, 'wrong': [
    {'id': 'inverted', 'value': 59425, 'tol': {'abs': 5}}, {'id': 'near', 'value': 76948, 'tol': {'abs': 1}}]},
    'feedback': {'byKey': {'inverted': 'You divided.'}}}]}]}}
with contextlib.redirect_stdout(io.StringIO()):
    s1 = sp.slip('problems', 'items[0].parts[0]', 'inverted', ('printed', 59425.3), ('unrounded', 59424.1))
    s2 = sp.slip('problems', 'items[0].parts[0]', 'inverted', ('printed', 59425.3), ('from the printed error', 59432))
    s3 = sp.slip('problems', 'items[0].parts[0]', 'near', 76948)
    s4 = sp.slip('problems', 'items[0].parts[0]', 'missing', 1)
    s5 = sp.slip('problems', 'items[0].parts[0].widget', 'inverted', 59425)
ok_p = s1 and not s2 and not s3 and not s4 and s5
print(f"{'PASS' if ok_p else 'FAIL'} slip: routes inside the band pass, a route outside it, a band meeting the key band and an unknown id fail")
if not ok_p:
    sys.exit(1)
# B2-E4: Bank("<file id>") reads items[<item id>] paths; expect with and without the file argument, a wrong id and a missing item fail, check_wrongs runs
from numbers_lib import Bank
with contextlib.redirect_stdout(io.StringIO()):
    bk = Bank('probability-1')
    b1 = bk.expect('items[dice-ev-ten-sided-reroll].widget.answer', 6.75)
    b2 = bk.expect('probability-1', 'items[dice-ev-ten-sided-reroll].widget.answer', 6.75)
    b3 = bk.expect('items[dice-ev-ten-sided-reroll].widget.answer', 6.5)
    b4 = bk.expect('items[no-such-item].widget.answer', 1)
    b5 = bk.expect('items[*].difficulty', 3)
    bk.check_wrongs()
    b6 = bk.claim(True, 'a claim') and not bk.claim(False, 'a false claim')
    b7 = bk.stated('items[dice-ev-ten-sided-reroll].question', 'a sentence that is not in the text', False)
ok_b = b1 and b2 and not b3 and not b4 and b5 and b6 and b7 and any(r[0] for r in bk.results)
print(f"{'PASS' if ok_b else 'FAIL'} Bank: item-id paths, optional file argument, wrong value and missing item fail, claim, stated, check_wrongs")
try:
    Bank('no-such-file')
    ok_b = False
except SystemExit:
    pass
if not ok_b:
    sys.exit(1)
# ENGINE-BACKLOG 1267: coverage of on-screen numbers
def cov_level(**kw):
    c = Level('odes', 3, **kw)
    c.files = {'lx': {'id': 'lx', 'screens': [{'type': 'learn', 'prose': 'In 1999 the fee was £12,500 and the rate 25%. Lesson 3 uses `x = 77` and 2^5.',
        'hints': [{'text': 'Add 4 + 4 + 0 to get 8.'}], 'explain': {'text': 'That is \\tfrac{2}{3}, about 0.67, or 11,000 in round terms.', 'canvas': {'values': {'a': 91}}},
        'widget': {'kind': 'numeric', 'answer': 8, 'starter': 'x = 12345', 'feedback': 'ignored'},
        'canvas': {'params': {'xLabel': 'Day 365', 'points': [{'x': 61, 'label': 'p 0.5'}]}}}]}}
    return c
c = cov_level()
shown = {s_ for _, _, s_ in c.uncovered()}
ok_v = {'12500', '25', '4', '0', '2/3', '0.67', '11000'} <= shown and not ({'1999', '3', '77', '5', '2', '12345', '91', '61', '8', '365', '0.5'} & shown)
with contextlib.redirect_stdout(io.StringIO()):
    c.expect('lx', 'screens[0].prose', 12500)
    c.expect('lx', 'screens[0].prose', 0.25)                           # 25% by value x 100 too
    c.expect('lx', 'screens[0].hints', 4)
    c.claim(8 + 0 == 8, 'sum', covers=[8, 0, 2 / 3])                         # 2/3 covers "2/3" and "0.67" within the stated precision
c.literal('365', why='a day count from the lesson context')
c.literal(0.5, why='a label read off the chart, not computed')
ok_v = ok_v and {s_ for _, _, s_ in c.uncovered()} == {'11000'}
c.claim(11018 > 0, 'round', covers=[11018])                                 # 11,000 reads to the thousand
ok_v = ok_v and c.uncovered() == []
# the narrowed filter (1267 follow-up): bare small whole numbers, axis labels and table headers are not claims; words for fractions and multiples, money, units, decimals and arithmetic are
from numbers_lib import _stated
def claims(txt):
    return sorted(round(v, 4) for v, _, _, _, strong in _stated(txt) if strong)
ok_f = (claims('There are 3 emails and 7 words in step 2.') == []
        and claims('That is a third fewer, twice as many, and six times the size.') == [0.3333, 2, 6]
        and claims('It costs £5 and takes 4 bits, 40 ms and 12 s.') == [4, 5, 12, 40]
        and claims('Then 3 + 4 = 7 and 0.5 or 2/3 or 150.') == [0.5, 0.6667, 3, 4, 7, 150]
        and claims('Two thirds of it, a quarter of that.') == [0.25, 0.6667])
ft = Level('odes', 3)
ft.files = {'a': {'screens': [{'prose': 'About a third of it.', 'canvas': {'params': {'xLabel': 'Day 41', 'rows': [['Day', '17']]}}, 'explain': 'It is 31 in all, 3 + 4.'}]},
            'b': {'screens': [{'prose': 'Nothing here.'}]}}
with contextlib.redirect_stdout(io.StringIO()):
    ft.expect('b', 'screens[0].prose', 0.3333)        # a fraction or word must be covered in its own file: file b does not cover file a
    left_f = {s_ for _, _, s_ in ft.uncovered()}
ok_f = ok_f and left_f == {'a third', '31', '3', '4'}
print(f"{'PASS' if ok_f else 'FAIL'} coverage filter: claims are decimals, fractions, words, money, units, arithmetic and big numbers; a fraction is covered in its own file only")
if not ok_f:
    sys.exit(1)
c2 = cov_level()
c2.claim(12480 > 0, 'near', covers=[12480])                                 # 12,500 reads to the hundred: 12480 does not cover it
ok_v = ok_v and '12500' in {s_ for _, _, s_ in c2.uncovered()}
try:
    c2.literal('1', why='')
    ok_v = False
except ValueError:
    pass
print(f"{'PASS' if ok_v else 'FAIL'} coverage: counts uncovered numbers, skips years, ids, code and exponents, expect, claim covers and literal cover them by precision")
if not ok_v:
    sys.exit(1)
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    cov_level().report()                                               # default: prints, never fails
out1 = buf.getvalue()
ok_r = 'coverage:' in out1 and 'uncovered lx' in out1
with contextlib.redirect_stdout(io.StringIO()):
    try:
        cov_level(coverage='strict').report()
        ok_r = False
    except SystemExit as e:
        ok_r = ok_r and e.code == 1
    os.environ['ZQ_NUMBERS_STRICT'] = '1'
    try:
        cov_level().report()
        ok_r = False
    except SystemExit as e:
        ok_r = ok_r and e.code == 1
    del os.environ['ZQ_NUMBERS_STRICT']
    off = cov_level(coverage='off')
    off.report()
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    off.report()
ok_r = ok_r and 'coverage' not in buf.getvalue()
print(f"{'PASS' if ok_r else 'FAIL'} coverage: warns by default, strict (argument or ZQ_NUMBERS_STRICT=1) fails, off is silent")
if not ok_r:
    sys.exit(1)
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    bad = [
        lv.expect(T, 'screens[3].widget.answer', 4),               # wrong value
        lv.expect(T, 'screens[3].prose', 0.6),
        lv.expect(T, 'screens[99].prose', 1),                      # missing path
        lv.expect(T, 'screens[3].explain', -1.5, fmt='{:.3f}'),    # wrong format
    ]
ok = all(good) and not any(bad)
print(f"{'PASS' if ok else 'FAIL'} numbers_lib: {sum(good)} of {len(good)} real checks pass, {4 - sum(bad)} of 4 wrong checks fail")
try:
    lv.results = [r for r in lv.results if r[0]] + [(False, 'x', '')]
    with contextlib.redirect_stdout(io.StringIO()):
        lv.report()
    ok = False
except SystemExit as e:
    ok = ok and e.code == 1
print(f"{'PASS' if ok else 'FAIL'} report() exits 1 on a failure")
# claim(True, covers=...) covers numbers by fiat: refused (session AK, review-nn-train); a real condition still covers
with contextlib.redirect_stdout(io.StringIO()):
    fiat = lv.claim(True, 'by fiat', covers=[3.5])
    real = lv.claim(3.5 > 3, 'real', covers=[3.5])
ok_f = (not fiat) and real
print(f"{'PASS' if ok_f else 'FAIL'} claim(True, covers=...) fails; a computed condition with covers passes")

# ENGINE-BACKLOG 1270: shown_route (key reached from the rounded inputs on screen) and the shown-arithmetic aid
def _syn(tol, explain='Divide: 0.0414/0.0079 = 5.26.'):
    x = Level('odes', 3)
    x.files = {'lx': {'screens': [{'explain': explain, 'widget': {'kind': 'numeric', 'answer': 5.2603, 'tol': tol}}]}}
    return x
def _route(x, inputs, **kw):
    with contextlib.redirect_stdout(io.StringIO()):
        return x.shown_route('lx', 'screens[0]', lambda a, b: a / b, inputs, **kw)
r_bad = _route(_syn({'abs': 0.005}), (0.0414, 0.0079), exact_inputs=(0.04155, 0.0079))      # 5.2405 against 5.2603 +- 0.005
r_wide = _route(_syn({'abs': 0.03}), (0.0414, 0.0079))                                        # widened band
r_more = _route(_syn({'abs': 0.005}), (0.04155, 0.0079))                                      # more places shown: 5.2595
buf = io.StringIO()
x = _syn({'abs': 0.005})
with contextlib.redirect_stdout(buf):
    x.shown_route('lx', 'screens[0]', lambda a, b: a / b, (0.0414, 0.0079), exact_inputs=(0.04155, 0.0079))
ok_s = (not r_bad) and r_wide and r_more and '5.24051' in buf.getvalue() and '5.2603' in buf.getvalue() and 'exact inputs give 5.25949' in buf.getvalue()
print(f"{'PASS' if ok_s else 'FAIL'} shown_route fails a key unreachable from rounded inputs, passes with a wider band or more places, names both and the exact route")
with contextlib.redirect_stdout(io.StringIO()):
    w_flag = _syn({'abs': 0.005}).check_shown_arithmetic()
    w_wide = _syn({'abs': 0.03}).check_shown_arithmetic()
    w_skip = _syn({'abs': 0.005}, 'Divide the (a+b) by 5.24 and get 5.26, using x * 3 = 5.26 or the ratio of the two rates.').check_shown_arithmetic()
    w_exp = _syn({'abs': 0.005}, 'Here e^{1.65} = 5.26 on the page.').check_shown_arithmetic()
ok_a = len(w_flag) == 1 and '0.0414/0.0079' in w_flag[0] and not w_wide and not w_skip and len(w_exp) == 1
print(f"{'PASS' if ok_a else 'FAIL'} check_shown_arithmetic flags a constructed example, stays silent when the band holds or the text cannot be parsed")
if not (ok_s and ok_a):
    sys.exit(1)

# ENGINE-BACKLOG 1272: the typed-operand listing covers claims over literals only (abs(...), and/or, multi-line calls), not claims that read a figure
def _typed(fn):
    x = Level('odes', 3)
    x.files = {'lx': {'screens': [{'prose': 'It is 0.7 and 0.55.'}]}}
    fn(x)
    return len(getattr(x, '_const_claims', []))
def _t1(x):
    x.claim(abs(0.70 - 0.55 - 0.15) < 1e-12, 'abs of literals', covers=(0.7,))
def _t2(x):
    x.claim((6 * 11 + 2 * 2) / 8 == 8.75, 'grouped literals', covers=(8.75,))
def _t3(x):
    x.claim(
        abs(0.3 / 20 - 0.015) < 1e-12 and 225 / 45 == 5.0,
        'multi-line and-claim', covers=(0.015,))
def _t4(x):
    v = 0.7
    x.claim(abs(v - 0.55 - 0.15) < 1e-12, 'a variable is a computed figure', covers=(0.7,))
def _t5(x):
    x.claim_text('lx', 'screens[0].prose', 'It is', abs(1 - 0.58 - 0.42) < 1e-12, covers=(0.7,))
n = [_typed(f) for f in (_t1, _t2, _t3, _t4, _t5)]
ok_t = n == [1, 1, 1, 0, 1]
print(f"{'PASS' if ok_t else 'FAIL'} typed-operand listing: literal-only claims are listed, a claim with a variable is not ({n})")
if not ok_t:
    sys.exit(1)

# ENGINE-BACKLOG 1274: a power of ten past float range is skipped, not an OverflowError
import numbers_lib as _nl
try:
    _big = _nl._stated('So $10^{434}$ digits, $2 \\times 10^{-400}$ and 1e500, but $10^{3}$ stays.')
    ok_o = any(abs(v - 1000) < 1e-6 for v, *_ in _big) and not any(v > 1e300 for v, *_ in _big)
except OverflowError:
    ok_o = False
print(f"{'PASS' if ok_o else 'FAIL'} _stated survives 10^434 and keeps 10^3")
if not ok_o:
    sys.exit(1)

# ENGINE-BACKLOG 1311 (engine pass AM): a number written straight after \\sqrt{ is read by _numbers and _stated
_sq = _nl._numbers(r'$\\sqrt{0.81 \\times 0.19/300}$ and $\\sqrt{18}$')
_sqs = [v for v, *_ in _nl._stated(r'The error is $\\sqrt{0.81 \\times 0.19/300} = 0.0226$.')]
ok_s = all(any(abs(x - y) < 1e-9 for x in _sq) for y in (0.81, 0.19, 300.0, 18.0)) and any(abs(v - 0.81) < 1e-9 for v in _sqs) and any(abs(v - 0.19) < 1e-9 for v in _sqs)
print(f"{'PASS' if ok_s else 'FAIL'} numbers after \\sqrt{{ are read (1311)")
if not ok_s:
    sys.exit(1)

# ENGINE-BACKLOG 1311 fixes: a radicand never glues to the group after it, a root is not a fraction with the next number, `\sqrt[n]{}` is left alone, `x^2/n` is no fraction 2/n
_g = _nl._numbers(r'$\tfrac{-4 \pm i\sqrt{48}}{2}$')
_f = [round(v, 6) for v, *_ in _nl._stated(r'$\sqrt{34}/200 = 0.0292$ and $\sqrt{106 - 26^2/1200}/1200$')]
_c = _nl._numbers(r'$\sqrt[3]{8}$')
ok_g = 482.0 not in _g and 48.0 in _g and 2.0 in _g and 0.17 not in _f and round(2 / 1200, 6) not in _f and 34.0 in _f and 106.0 in _f and 8.0 in _c
print(f"{'PASS' if ok_g else 'FAIL'} radicands are closed off, no root/fraction or exponent/fraction misreads (1311 fixes)")
if not ok_g:
    sys.exit(1)

# ENGINE-BACKLOG 1411: a check whose compared value is literal-only (a bare constant, typed arithmetic, a walrus self-compare) covers nothing
# under strict coverage unless its site is in the baseline of a script written before 1411; outside strict it covers and is listed
import numbers_lib as _nl2
def _lit(**kw):
    x = Level('odes', 3, **kw)
    x.files = {'lx': {'screens': [{'prose': 'It is 0.7 and 0.55, then 0.125 and 3.25.'}]}}
    return x
def _calls(x):
    E = x.expect
    E('lx', 'screens[0].prose', 0.7)                               # bare constant
    x.expect('lx', 'screens[0].prose',
             0.1 + 0.025)                                          # typed arithmetic, multi-line call
    x.claim(round(y := 0.55, 2) == y, 'walrus self-compare', covers=(0.55,))
    v = sum([1.5, 1.75])
    E('lx', 'screens[0].prose', v)                                 # computed: covers
with contextlib.redirect_stdout(io.StringIO()):
    w, st = _lit(), _lit(coverage='strict')
    _calls(w)
    _calls(st)
kinds = [(k, r) for k, _, r, *_ in st._lit_checks]
unc_w = {s_ for _, _, s_ in w.uncovered()}
unc_s = {s_ for _, _, s_ in st.uncovered()}
ok_l = kinds == [('bare', True), ('typed', True), ('typed', True)] and [r for _, _, r, *_ in w._lit_checks] == [False] * 3
ok_l = ok_l and not unc_w and unc_s == {'0.7', '0.125', '0.55'}
st.literal(0.7, why='a given of the exercise, quoted from the brief')
ok_l = ok_l and {s_ for _, _, s_ in st.uncovered()} == {'0.125', '0.55'}
key = next(k for *_, k in st._lit_checks if k)
rel = st._lit_checks[1][3]
_nl2._POS_CACHE['_b'] = {rel: {st._lit_checks[1][4]}}           # the typed sum's site is grandfathered
g = _lit(coverage='strict')
with contextlib.redirect_stdout(io.StringIO()):
    _calls(g)
ok_l = ok_l and [r for _, _, r, *_ in g._lit_checks] == [True, False, True] and {s_ for _, _, s_ in g.uncovered()} == {'0.7', '0.55'}
del _nl2._POS_CACHE['_b']
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    try:
        st.report()
    except SystemExit:
        pass
ok_l = ok_l and 'literal-only: 3 check(s)' in buf.getvalue() and 'test-numbers-lib.py:' in buf.getvalue()
_v = 0.7
with contextlib.redirect_stdout(io.StringIO()):
    _f = _lit(coverage='strict').claim(_v > 1, 'a false computed claim with covers', covers=(0.7,))     # a condition that is not True runs the old typed-claim fallback
ok_l = ok_l and _f is False
ok_l = ok_l and _nl2._literal_kind(ast.parse("'4.20'", mode='eval').body) == 'bare' and _nl2._literal_kind(ast.parse("'softmax'", mode='eval').body) is None
ok_l = ok_l and _nl2._literal_kind(ast.parse('-(x := 2.5)', mode='eval').body) == 'bare' and _nl2._literal_kind(ast.parse('round(0.1 * (-0.04 + 0.9 * 0.8896), 4)', mode='eval').body) == 'typed'
ok_l = ok_l and _nl2._literal_kind(ast.parse('round(v, 4)', mode='eval').body) is None and _nl2._literal_kind(ast.parse('f"{v:.2f}"', mode='eval').body) is None
print(f"{'PASS' if ok_l else 'FAIL'} literal-only checks: listed outside strict, cover nothing under strict, literal() or the baseline restores them (1411)")
if not ok_l:
    sys.exit(1)

sys.exit(0 if ok and ok_f else 1)
