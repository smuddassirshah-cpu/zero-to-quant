"""Number check for ai-basics level 1 (l1 to l4, review-1, homework-1, problems-1).
Every count is found twice: method A counts agreements between a threshold rule and the labels, method B counts the
mistakes (false alarms plus misses) and subtracts from the total. Shares are checked as exact fractions. Every code
widget's hidden tests are checked twice: the expected value is recomputed by method B, and the widget's own solution
is run in CPython and must reproduce it, while the starter must fail at least one test.
Run: python3 docs/reports/ai-basics-L1-numbers.py   (exits 0 when every check passes)
"""
import os
import re
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'app', 'tools'))
from numbers_lib import Level

lv = Level("ai-basics", 1, coverage="strict")


def right_a(t, xs, ys, strict=False):
    return sum(((x > t) if strict else (x >= t)) == bool(y) for x, y in zip(xs, ys))


def right_b(t, xs, ys, strict=False):
    false_alarm = sum(1 for x, y in zip(xs, ys) if ((x > t) if strict else (x >= t)) and y == 0)
    missed = sum(1 for x, y in zip(xs, ys) if not ((x > t) if strict else (x >= t)) and y == 1)
    return len(xs) - false_alarm - missed


def two(label, a, b):
    lv.claim(a == b, f'{label}: method A {a} = method B {b}')
    return a


def right(t, xs, ys, strict=False, label=''):
    return two(f'{label} t={t}', right_a(t, xs, ys, strict), right_b(t, xs, ys, strict))


def scr(f, title):
    doc = lv.files[[k for k in lv.files if k.startswith(f)][0]]
    for i, s in enumerate(doc['screens']):
        if s.get('title') == title:
            return f'screens[{i}]'
    raise KeyError(title)


def item(f, iid):
    doc = lv.files[[k for k in lv.files if k.startswith(f)][0]]
    for i, s in enumerate(doc['items']):
        if s.get('id') == iid:
            return f'items[{i}]'
    raise KeyError(iid)


def quiz(f, qid):
    doc = lv.files[[k for k in lv.files if k.startswith(f)][0]]
    for i, s in enumerate(doc['quiz']):
        if s.get('id') == qid:
            return f'quiz[{i}]'
    raise KeyError(qid)


def run_code(f, path):
    doc = lv.files[[k for k in lv.files if k.startswith(f)][0]]
    node = doc
    for part in path.replace(']', '').replace('[', '.').split('.'):
        node = node[int(part)] if part.isdigit() else node[part]
    w = node['widget']
    ok_all, starter_fails = True, False
    for src, want_pass in ((w['solution'], True), (w['starter'], False)):
        ns = {}
        exec(src, ns)
        for t in w['tests']:
            try:
                got = eval(t['call'], ns)
                exp = eval(t['expect'])
                ok = abs(got - exp) <= 1e-9 * max(1, abs(exp)) if t.get('compare') == 'isclose' else got == exp
            except Exception:
                ok = False
            if want_pass and not ok:
                ok_all = False
            if not want_pass and not ok:
                starter_fails = True
    lv.claim(ok_all, f'{f} {path}: solution passes every hidden test')
    lv.claim(starter_fails, f'{f} {path}: starter fails a hidden test')
    return w


# ---------------- the course data ----------------
TR = [0, 1, 1, 2, 3, 4, 5, 6, 7, 9]; SP = [0, 0, 0, 1, 0, 0, 1, 1, 1, 1]; FR = [0, 0, 1, 1, 0, 0, 0, 1, 0, 1]
TE = [0, 2, 4, 5, 8, 10]; TS = [0, 0, 1, 1, 1, 1]
counts = [right(t, TR, SP, label='course data') for t in range(11)]
lv.claim(counts == [5, 6, 8, 7, 8, 9, 8, 7, 6, 6, 5], f'course counts {counts}')
lv.claim(counts.count(9) == 1 and counts.index(9) == 5, 't = 5 is the unique best, 9 of 10')
for t, c in enumerate(counts):
    lv.expect('l3', scr('l3', 'Learning is choosing') + f'.canvas.state.values.{t}', c)
lv.expect('l3', scr('l3', 'Drag the threshold') + '.widget.answer', max(counts))
lv.expect('l3', scr('l3', 'Drag the threshold') + '.explain.text', 9)
lv.expect('l3', scr('l3', 'Learning is choosing') + '.widget.answer', float(F(9, 10)))
lv.expect('l3', scr('l3', 'Learning is choosing') + '.feedback.correct', 90)
lv.expect('l3', scr('l3', 'Count it by hand: t = 3') + '.widget.answer', counts[3])
lv.expect('l3', scr('l3', 'Count it by hand: t = 3') + '.feedback.correct', 7)
lv.expect('l3', scr('l3', 'Count it by hand: t = 6') + '.widget.answer', counts[6])
lv.expect('l3', scr('l3', 'Count it by hand: t = 6') + '.explain.text', 8)
lv.claim(right(3, TR, SP, strict=True) == 8, 'l3 slip: reading t = 3 as "more than 3" gives 8 (wrong id strict)')
lv.expect('l3', scr('l3', 'Count it by hand: t = 3') + '.widget.wrong[2].value', 8)
# the derived caption on the explore plane counts exactly method A for every t
cap = lv.files['l3-learning-a-rule']['screens'][0]['canvas']['derive']['caption']
expr = cap.split('{{')[-1].split('}}')[0]
terms = re.findall(r'\((\d+)<t\.x\?(\d):(\d)\)', expr)
lv.claim(len(terms) == 10, f'l3 explore caption has one term per email ({len(terms)})')
for t in range(11):
    val = sum(int(b) if int(x) < t else int(c) for x, b, c in terms)
    lv.claim(val == counts[t], f'l3 explore caption formula gives {val} at t = {t}')
# second feature: links >= 5 or says free
orr = sum(((l >= 5) or f == 1) == bool(s) for l, f, s in zip(TR, FR, SP))
orr_b = 10 - sum(1 for l, f, s in zip(TR, FR, SP) if ((l >= 5) or f == 1) != bool(s))
lv.claim(two('or rule', orr, orr_b) == 9, 'links >= 5 or free gets 9')
lv.expect('l3', scr('l3', 'A second feature') + '.widget.answer', 9)
# trap: t = 4 splits 5 and 5, scores 8; mean of links 3.8
lv.claim(sum(1 for x in TR if x < 4) == 5 and sum(1 for x in TR if x >= 4) == 5, 't = 4 puts five emails each side')
lv.claim(F(sum(TR), len(TR)) == F(38, 10), 'mean link count is 3.8')
lv.expect('l3', scr('l3', 'Half and half') + '.widget.options', 3.8)
lv.claim(counts[4] == 8 and counts[10] == 5, 't = 4 scores 8, t = 10 scores 5')
# tie inbox
TL = [0, 1, 2, 3, 4, 5]; TSP = [0, 0, 1, 0, 1, 1]
tc = [right(t, TL, TSP, label='tie inbox') for t in range(7)]
lv.claim(tc == [3, 4, 5, 4, 5, 4, 3], f'tie inbox counts {tc}: 2 and 4 tie at 5, 3 gets 4')
# desk transfer
SG = [0.2, 0.9, 0.4, 1.3, 0.7, 1.1, 0.1, 1.6]; UP = [0, 0, 1, 1, 0, 1, 0, 1]
dc = {c: right(c, SG, UP, strict=True, label='desk') for c in (0.5, 1.0, 1.5)}
lv.claim(dc == {0.5: 5, 1.0: 7, 1.5: 5}, f'desk cut-offs {dc}')
lv.expect('l3', scr('l3', "A desk's signal") + '.widget.options', 7)
lv.expect('l3', scr('l3', "A desk's signal") + '.explain.text', 7)
# l3 quiz
lv.claim(right(2, [0, 1, 3, 4, 6], [0, 0, 0, 1, 1]) == 4, 'q-count-t2: 4 right')
lv.expect('l3', quiz('l3', 'q-count-t2') + '.widget.answer', 4)
lv.claim(F(17, 20) == F(85, 100), 'q-accuracy 17/20 = 85%')
lv.expect('l3', quiz('l3', 'q-accuracy') + '.widget.answer', 0.85)
# l3 code
w = run_code('l3', scr('l3', 'Count in code'))
for tcase, (t, xs, ys) in zip(w['tests'], [(0, TR, SP), (5, TR, SP), (10, TR, SP), (3, TR, SP), (6, [2, 8, 5], [0, 1, 1]), (4, [4, 4, 1], [1, 0, 0])]):
    lv.claim(int(tcase['expect']) == right_b(t, xs, ys), f"count_correct test {tcase['call']} = {tcase['expect']} (method B)")
w = run_code('l3', scr('l3', 'Choose in code'))


def best_b(xs, ys, ts):
    sc = {t: right_b(t, xs, ys) for t in ts}
    m = max(sc.values())
    return min(t for t in ts if sc[t] == m)


for tcase, args in zip(w['tests'], [(TR, SP, range(11)), (TL, TSP, range(7)), (TL, TSP, range(7)), ([3], [1], range(5)), ([3], [0], range(5)), (TR, SP, [7, 3, 6])]):
    lv.claim(int(tcase['expect']) == best_b(*args), f"best_threshold test {tcase['call'][:40]} = {tcase['expect']} (method B)")

# ---------------- l1 ----------------
SIX = [(1, 6, 1), (0, 0, 0), (1, 1, 0), (0, 7, 1), (0, 1, 0), (0, 5, 1)]   # (says free, links, spam)
free_wrong = [i for i, (f, l, s) in enumerate(SIX) if (f == 1) != bool(s)]
lv.claim(free_wrong == [2, 3, 5], 'l1: "free" rule wrong on C, D, F')
lv.claim(lv.files['l1-rules-or-examples']['screens'][0]['widget']['answer'] == ['r2', 'r3', 'r5'], 'l1 hook answer rows C, D, F')
for name, pred, n in (("free", lambda f, l: f == 1, 3), ("links >= 1", lambda f, l: l >= 1, 2), ("links >= 5", lambda f, l: l >= 5, 0), ("links >= 8", lambda f, l: l >= 8, 3)):
    m = sum(1 for f, l, s in SIX if pred(f, l) != bool(s))
    lv.claim(m == n, f'l1 explore rule {name}: {m} mistakes')
frames = lv.files['l1-rules-or-examples']['screens'][1]['canvas']['controls'][0]['frames']
lv.claim([len(fr['highlight']['rows']) for fr in frames] == [3, 2, 0, 3], 'l1 explore frames mark 3, 2, 0, 3 mistakes')
lv.claim(sum(1 for x in [0, 2, 4, 6, 8] if (x >= 4) != (x in (6, 8))) == 1, 'l1 quiz: links >= 4 wrong on 1 of 0, 2, 4, 6, 8')
lv.expect('l1', quiz('l1', 'q-rule-mistakes') + '.widget.answer', 1)

# ---------------- l2 ----------------
lv.expect('l2', scr('l2', 'Features, labels, examples') + '.widget.answer', len(TR))
lv.expect('l2', scr('l2', 'Count the features') + '.widget.answer', 4 - 1)
lv.expect('l2', scr('l2', 'The pattern') + '.widget.answer', 6 - 1)
lv.expect('l2', quiz('l2', 'q-count-examples') + '.widget.answer', 48)

# ---------------- l4 ----------------
memo = {}
for l, s in zip(TR, SP):
    lv.claim(memo.get(l, s) == s, f'memoriser: link count {l} has one label')
    memo[l] = s
answered = [l for l in TE if l in memo]
memo_right = sum(1 for l, s in zip(TE, TS) if l in memo and memo[l] == s)
lv.claim(len(answered) == 4 and memo_right == 2, f'memoriser answers {len(answered)} test emails, {memo_right} right')
lv.claim(sum(1 for l, s in zip(TR, SP) if memo[l] == s) == 10, 'memoriser 10 of 10 on training')
rt = right(5, TE, TS, label='test set')
lv.claim(rt == 5, 'rule t = 5 gets 5 of 6 test emails')
lv.expect('l4', scr('l4', 'The memoriser meets new emails') + '.widget.answer', 4)
lv.expect('l4', scr('l4', 'Training and test') + '.widget.answer', 2)
lv.expect('l4', scr('l4', 'The test score') + '.widget.answer', round(float(F(5, 6)), 4))
lv.claim(abs(float(F(5, 6)) - 0.8333) < 0.0005, '5/6 within the band of 0.8333')
lv.expect('l4', scr('l4', 'The test score') + '.feedback.correct', 83.3)
lv.claim([right(t, TE, TS) for t in (3, 4)] == [6, 6], 'tuning on the test set: t = 3 and t = 4 get 6 of 6')
lv.claim(sum(1 for x in TE if x == 4) == 1, 'the six-email test set has one email with 4 links (the two-email test has none)')
lv.claim(F(18, 24) == F(3, 4), 'l4 quiz 18/24 = 75%')
lv.expect('l4', quiz('l4', 'q-test-share') + '.widget.answer', 0.75)

# ---------------- review-1 ----------------
lv.expect('review', item('review', 'r-count-t4') + '.widget.answer', right(4, [1, 2, 4, 6, 8], [0, 1, 0, 1, 1], label='r-count-t4'))
lv.claim(right_a(4, [1, 2, 4, 6, 8], [0, 1, 0, 1, 1], strict=True) == 4, 'r-count-t4 slip "strict" gives 4')
lv.expect('review', item('review', 'r-accuracy') + '.widget.answer', float(F(14, 16)))
lv.expect('review', item('review', 'r-memo-answers') + '.widget.answer', sum(1 for x in [1, 2, 7, 8] if x in [0, 1, 3, 4, 7]))
lv.expect('review', item('review', 'r-test-score') + '.widget.answer', float(F(right(4, [3, 4, 6, 9], [1, 1, 1, 0], label='r-test-score'), 4)))

# ---------------- homework-1 ----------------
w = run_code('homework', item('homework', 'h-accuracy'))
for tcase in w['tests']:
    args = eval(tcase['call'].replace('accuracy', ''))
    p, l = args
    lv.claim(abs(float(F(sum(1 for a, b in zip(p, l) if a == b), len(l))) - float(eval(tcase['expect']))) < 1e-12, f"accuracy test {tcase['call']}")
w = run_code('homework', item('homework', 'h-split'))
w = run_code('homework', item('homework', 'h-fit-score'))


def fit_b(tx, ty, sx, sy):
    t = best_b(tx, ty, range(11))
    return [t, right_b(t, sx, sy)]


for tcase in w['tests'][:4]:
    args = eval(tcase['call'][len('list(fit_and_score'):-1])
    lv.claim(fit_b(*args) == eval(tcase['expect']), f"fit_and_score test {tcase['call'][:50]} = {tcase['expect']} (method B)")
tie = [right(t, [0, 2, 4, 6], [0, 1, 0, 1], label='h-tie-count') for t in range(8)]
lv.claim(tie == [2, 3, 3, 2, 2, 3, 3, 2], f'h-tie-count counts {tie}')
lv.expect('homework', item('homework', 'h-tie-count') + '.widget.answer', tie.count(max(tie)))

# ---------------- problems-1 ----------------
PX = [0, 1, 2, 3, 4, 6, 7, 9]; PY = [0, 1, 0, 0, 1, 1, 0, 1]
pc = [right(t, PX, PY, label='loans') for t in range(11)]
lv.claim(pc[3] == 5 and max(pc) == 6 and pc.count(6) == 1 and pc.index(6) == 4, f'loans counts {pc}')
lv.expect('problems', 'items[0].parts[0].widget.answer', pc[3])
lv.claim(right_a(3, PX, PY, strict=True) == 6, 'loans slip strict at t = 3 gives 6')
lv.expect('problems', 'items[0].parts[0].widget.wrong[1].value', 6)
lv.expect('problems', 'items[0].parts[1].widget.answer', pc.index(max(pc)))
lv.expect('problems', 'items[0].parts[2].widget.answer', float(F(6, 8)))
lv.expect('problems', 'items[0].parts[3].widget.answer', float(F(right(4, [2, 5, 8, 10], [1, 1, 1, 0], label='loan test'), 4)))
lv.expect('problems', 'items[0].parts[4].widget.answer', sum(1 for x in [2, 5, 8, 10] if x in PX))
lv.expect('problems', 'items[1].parts[3].widget.answer', 5 - 2)
lv.expect('problems', 'items[1].parts[4].widget.answer', float(F(17, 20)))
SX = [0.1, 0.3, 0.4, 0.6, 0.7, 0.9, 1.0, 0.25, 0.55, 0.85]; SY = [0, 0, 1, 0, 1, 1, 1, 0, 1, 0]
QX = [0.15, 0.45, 0.65, 0.95, 0.35]; QY = [0, 1, 0, 1, 1]
tr = {c: right(c, SX, SY, strict=True, label='signal train') for c in (0.2, 0.5, 0.8)}
te = {c: right(c, QX, QY, strict=True, label='signal test') for c in (0.2, 0.5, 0.8)}
lv.claim(tr == {0.2: 6, 0.5: 7, 0.8: 6} and te == {0.2: 4, 0.5: 2, 0.8: 3}, f'signal train {tr} test {te}')
lv.claim(sum(1 for x in SX if x > 0.2) == 9, 'nine training days above 0.2 (slip "buys")')
lv.expect('problems', 'items[2].parts[0].widget.answer', tr[0.2])
lv.expect('problems', 'items[2].parts[1].widget.answer', 0.5)
lv.expect('problems', 'items[2].parts[2].widget.answer', float(F(te[0.5], 5)))
lv.expect('problems', 'items[2].parts[3].widget.answer', float(F(max(te.values()), 5)))
lv.expect('problems', 'items[2].parts[2].widget.wrong[0].value', float(F(tr[0.5], 10)))
lv.expect('problems', 'items[2].parts[3].widget.wrong[1].value', float(F(te[0.8], 5)))

scr_index_l4 = int(scr('l4', 'Pick a model')[len('screens['):-1])
# fix pass (review-ai-basics): l4 'Pick a model' table, A scores 98% / 71% against B 85% / 82%
lv.claim((F(98 + 71, 2), F(85 + 82, 2)) == (F('84.5'), F('83.5')) and 71 < 82, 'l4 pick-a-model: A averages 84.5 > B 83.5 (the averaging slip is live) yet A tests below B (71 < 82)')
l4 = lv.files[[k for k in lv.files if k.startswith('l4')][0]]['screens'][scr_index_l4]
lv.claim(l4['canvas']['params']['rows'][0] == ['A', '98%', '71%'] and l4['widget']['options'][2]['why'].startswith('Averaging'), 'l4 table row A shows 98% and 71%')
# homework-1 items[2]: a loop over range(10) misses the best threshold 10 on this case
lv.claim(fit_b([3, 9], [0, 0], [10], [0]) == [10, 0], 'fit_and_score([3, 9], [0, 0], [10], [0]) = (10, 0): only t = 10 gets both training emails right')


# ---------------- strict coverage (session AO backlog 0.8) ----------------
def grab(ref, path, pattern, label=''):
    """The figures a screen prints, read from its own text with a regex: the checks below recompute keys and sums from them, so a typo on screen fails."""
    m = re.search(pattern, lv.text(ref, path))
    lv.claim(m is not None, f'{ref} {path}: the text holds {pattern!r} {label}')
    return [float(g.replace(',', '').rstrip('.')) for g in m.groups()] if m else [float('nan')] * re.compile(pattern).groups


def node_at(ref, path):
    node = lv._file(ref)[1]
    for part in path.replace(']', '').replace('[', '.').split('.'):
        node = node[int(part)] if part.isdigit() else node[part]
    return node


def share_key(ref, path, pattern):
    """'a of b right' on screen: the key is a / b, and a and b are covered."""
    a, b = grab(ref, path + '.prose' if 'parts' not in path else path + '.question', pattern)
    key = node_at(ref, path + '.widget.answer')
    lv.claim(abs(a / b - key) < 1e-9, f'{ref} {path}: {a:g} of {b:g} gives the key {key}', covers=[a, b])

# accuracy and test shares read from the screens' own "a of b" figures
share_key('l3', quiz('l3', 'q-accuracy'), r'(\d+) of (\d+)')
share_key('l4', quiz('l4', 'q-test-share'), r'(\d+) of (\d+)')
share_key('review', item('review', 'r-accuracy'), r'(\d+) of (\d+)')
share_key('problems', 'items[1].parts[4]', r'gets (\d+) of (\d+)')
# l3 q-why-choose: 4.5 is the midpoint of the two best-scoring thresholds in the prose
qp = quiz('l3', 'q-why-choose')
th = grab('l3', qp + '.prose', r'Thresholds (\d+), (\d+) and (\d+)')
sc = grab('l3', qp + '.prose', r'score (\d+), (\d+) and (\d+)')
best2 = sorted(sorted(zip(sc, th))[-2:], key=lambda p: p[1])
mid = grab('l3', qp + '.widget.options[3].text', r'([\d.]+), the middle')[0]
lv.claim(mid == (best2[0][1] + best2[1][1]) / 2, f'l3 q-why-choose: {mid} is the middle of the best two thresholds {best2}', covers=[mid])
# l3 desk transfer: the three cut-offs named in the prose are the ones the script scored
cuts = grab('l3', scr('l3', "A desk's signal") + '.prose', r'table: (\d+\.\d+), (\d+\.\d+) and (\d+\.\d+)')
lv.claim(cuts == sorted(dc), f'l3 desk cut-offs on screen {cuts} are the scored ones {sorted(dc)}', covers=cuts)
# l4 q-keep-back: the 80 and 20 of the split option add to the 100 emails of the prose
n_all = grab('l4', quiz('l4', 'q-keep-back') + '.prose', r'(\d+) labelled')[0]
n_tr, n_te = grab('l4', quiz('l4', 'q-keep-back') + '.widget.options[0].text', r'on (\d+) emails.*other (\d+)')
lv.claim(n_tr + n_te == n_all, f'l4 q-keep-back: {n_tr:g} + {n_te:g} = {n_all:g}', covers=[n_tr, n_te, n_all])
# review-1 r-km-miles: 0.6214 is one kilometre in miles (1 mile = 1.609344 km exactly), to four places
km = grab('review', item('review', 'r-km-miles') + '.prose', r'multiplying by (\d+\.\d+)')[0]
lv.claim(round(1 / 1.609344, 4) == km, f'review-1 r-km-miles: 1/1.609344 = {1 / 1.609344:.6f} rounds to {km}', covers=[km])
# homework-1 h-accuracy byKey test-1 (the returns-the-count mutant): agreements, length and share of the hidden test's own lists
hw = node_at('homework', item('homework', 'h-accuracy'))
p1, l1l = eval(hw['widget']['tests'][0]['call'].replace('accuracy', ''))
agree, length, sh = grab('homework', item('homework', 'h-accuracy') + '.feedback.byKey.test-1', r'how many agree, (\d+), not the share: divide by the length, (\d+), to get ([\d.]+)')
lv.claim((agree, length, sh) == (sum(a == b for a, b in zip(p1, l1l)), len(p1), sum(a == b for a, b in zip(p1, l1l)) / len(p1)) == (agree, length, float(hw['widget']['tests'][0]['expect'])),
         f'homework-1 test-1 line: {agree:g} of {length:g} agree, {sh}', covers=[agree, length, sh])
# l3 Count in code byKey test-1 (the ">" mutant): at t = 0 the key is 5 and the strict slip gives 6
a5, a6 = grab('l3', scr('l3', 'Count in code') + '.feedback.byKey.test-1', r'only the (\d+) spam emails are right\. If you got (\d+)')
lv.claim((a5, a6) == (right(0, TR, SP), right_a(0, TR, SP, strict=True)), f'l3 count_correct test-1 line: {a5:g} right, {a6:g} with ">"', covers=[a5, a6])
# homework-1 h-long-league: a 20-team league plays each other home and away, 20 x 19 = 380 matches; the model's 300 + 80 split uses all of them
TEAMS = 20
m380 = grab('homework', item('homework', 'h-long-league') + '.prompt', r"last season's (\d+) matches")[0]
m80, m300 = grab('homework', item('homework', 'h-long-league') + '.model', r'the last (\d+) of last season[\s\S]*the other (\d+) only')
lv.claim(TEAMS * (TEAMS - 1) == m380 and m300 + m80 == m380, f'homework-1 league: {TEAMS} x {TEAMS - 1} = {m380:g} = {m300:g} + {m80:g}', covers=[m380, m300, m80])
# problems-1 items[2].parts[2]: the days the explain names, read from the part's table
tab = node_at('problems', 'items[2].parts[2].canvas.params.rows')
lv.claim([float(r[1]) for r in tab] == QX and [int(r[2] == 'yes') for r in tab] == QY, 'problems-1 kept-back table matches the script data')
buys = [int(r[0]) for r in tab if float(r[1]) > 0.5]
skips = [int(r[0]) for r in tab if float(r[1]) <= 0.5]
ex = lv.text('problems', 'items[2].parts[2].explain')
lv.claim(f'buys on days {buys[0]} and {buys[1]}' in ex and f'skips days {skips[0]}, {skips[1]} and {skips[2]}' in ex,
         f'problems-1 explain: buys {buys}, skips {skips}', covers=buys + skips)
# figures no computation states
lv.literal(100, why='the base of a percentage and pence in a pound (l1 hint, l3 byKey): a definition')
lv.literal('5,000', why='l1 q-weather: a scenario size given in the prompt')
lv.literal('1,005', why='l1 q-weather: the pressure cut-off the app was given, a scenario figure')
lv.literal(4.30, why='l2 leak option: a clock time (4.30 pm market close)')
lv.literal(500, why='l4 What a score means: a scenario size of the training rows')
lv.literal('84,000', why='l4 transfer: the in-sample profit of the chosen rule, a scenario figure')
lv.literal('12,000', why='l4 transfer: the out-of-sample loss, a scenario figure')
lv.literal('1,000', why='l4 q-memo-perfect: a scenario size of the stored emails')
lv.literal(2.40, why='review-1 r-parking: the tariff the owner sets, a scenario figure')
lv.literal(50, why='review-1: the size of a small test set in an option, a scenario figure')
lv.literal(20, why='homework-1 feature name "20-day volatility": a chosen window length')
lv.literal(300, why='problems-1 p-cafe: the number of days the model was chosen on, a scenario figure')

lv.check_wrongs()
lv.report()
