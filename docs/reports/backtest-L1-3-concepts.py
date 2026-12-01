#!/usr/bin/env python3
"""Concept checks for backtest L1 to L3 (lessons l1 to l12, review-1..3, homework-1..3), blind audit round 1.
Fix pass: the conditional checks now also test the corrected sentences; mutant targets moved to the lines that now name them.

Every check reads the content JSON (the value or sentence at its path) and tests it against an independent
recomputation, a simulation on the course's own engine (the widget preludes and solutions are exec'd from the JSON),
a Monte Carlo with fixed seeds, or a wrong program (mutant) run through the page grader under Pyodide.
Exit 0 only when every check holds. A check that fails because the content is wrong stays failing: see
docs/reviews/audit-backtest-1-3.md for the finding each failure belongs to.

    python docs/reports/backtest-L1-3-concepts.py [--no-mutants] [--pkgs <local cdn dir>]
Mutants need node and the local Pyodide (--pkgs or ZQ_LOCAL_CDN); without them that section is skipped and says so.
"""
import importlib.util, json, math, os, re, subprocess, sys, tempfile, warnings
import numpy as np, pandas as pd
warnings.filterwarnings('ignore')

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
C = os.path.join(ROOT, 'app', 'content', 'courses', 'backtest')
DEFAULT_PKGS = '/tmp/claude-0/-home-user-zero-to-quant/5a37bca5-f5ff-5199-98f0-6f6522aba56a/scratchpad/pkgs'

_cache, FAILS, N = {}, [], [0]
def load(f):
    if f not in _cache: _cache[f] = json.load(open(os.path.join(C, f + '.json')))
    return _cache[f]
def get(f, path):
    o = load(f)
    for part in re.findall(r'[^.\[\]]+|\[\d+\]', path):
        o = o[int(part[1:-1])] if part.startswith('[') else o[part]
    return o
def check(cid, cond, msg):
    N[0] += 1
    if not cond:
        FAILS.append(cid); print(f'FAIL {cid}: {msg}')
def near(a, b, rel=5e-3, ab=1e-9): return abs(a - b) <= max(ab, rel * abs(b))
def has(f, path, *subs):
    s = get(f, path)
    for sub in subs: check(f'{f}|{path}|text', sub in s, f'expected "{sub}" in the sentence, by recomputation')
def ns_from(f, idx, key='screens'):
    w = load(f)[key][idx]['widget']; ns = {}
    exec(w.get('prelude', ''), ns); exec(w['solution'], ns)
    return ns

# ---------------------------------------------------------------- A. graded numbers and slips, recomputed
def table_answers(w): return [c['answer'] for row in w['rows'] for c in row if isinstance(c, dict) and 'answer' in c]
R252, R12 = math.sqrt(252), math.sqrt(12)
lo = lambda sr, yrs, per=252: math.sqrt((1 + (sr / math.sqrt(per)) ** 2 / 2) / (yrs * per)) * math.sqrt(per)
ten = [0.5, -0.3, 0.8, 0.1, -0.6, 0.4, 0.2, -0.1, 0.7, -0.2]
book = (2000 * 100.02 + 2500 * 100.03 + 1500 * 100.05) / 6000
NUM = [  # (file, widget path, key, [slip values in wrong[] order])
 ('l1-one-bar-at-a-time', 'screens[2].widget', 7 + 1, [7, 12]), ('l1-one-bar-at-a-time', 'quiz[0].widget', 1, [0]), ('l1-one-bar-at-a-time', 'quiz[1].widget', 20, [19, 21]),
 ('l2-data-layer', 'screens[0].widget', 1, [40, 0]), ('l2-data-layer', 'quiz[1].widget', 3, [2, 5]),
 ('l3-signal-to-position', 'screens[0].widget', 0.4e4 - 0.25e4, [4000, 0.4]), ('l3-signal-to-position', 'screens[1].widget', -5000 - 2500, [-5000, 7500]),
 ('l3-signal-to-position', 'screens[7].widget', 10 * 4000, [4000, 0]), ('l3-signal-to-position', 'quiz[0].widget', 0.6 * 5000, [5000]),
 ('l3-signal-to-position', 'quiz[1].widget', -3000 - 2000, [-3000, -3000 + 2000, 5000]), ('l3-signal-to-position', 'quiz[3].widget', 3000 + 5000 + 3000, [3000 - 5000 + 3000, 3000 + 2000 + 3000]),
 ('l4-accounting', 'screens[1].widget', (10000 - 4989) / 100, [50.10, 50.00]), ('l4-accounting', 'screens[2].widget', (4989 + 100 * 50.10) - 10000, [-5011, 0, 1]),
 ('l4-accounting', 'screens[5].widget', -80 * (50.80 - 51.30), [80 * (50.80 - 51.30), 0]), ('l4-accounting', 'quiz[0].widget', 10000 - 200 * 25.05 - 1, [4990, 4991]),
 ('l4-accounting', 'quiz[1].widget', 4989 + 200 * 25.30, [4989 + 200 * 25.05]), ('l4-accounting', 'quiz[3].widget', -120 * (37.10 - 36.75), [42]),
 ('l5-next-open', 'screens[3].widget', 1000 * (101.10 - 100.40), [1000 * (100.90 - 100.40), 1000 * (101.10 - 100.90), 0.7]),
 ('l5-next-open', 'quiz[1].widget', 2000 * 49.60, [2000 * 50]), ('l5-next-open', 'quiz[3].widget', 39, [40]),
 ('l6-commissions-and-spread', 'screens[0].widget', 500 * 0.02, [500 * 0.04, 0.02, 500 * 100.02]), ('l6-commissions-and-spread', 'screens[3].widget', 1 + 2, [0.5 + 2, 1]),
 ('l6-commissions-and-spread', 'screens[8].widget', 5 + 10, [10]), ('l6-commissions-and-spread', 'screens[10].widget', 600 - 500, [-100, 200]),
 ('l6-commissions-and-spread', 'quiz[0].widget', 10 + 20, [10 + 40]), ('l6-commissions-and-spread', 'quiz[2].widget', 2 * 15, [15, 2 * (5 + 20)]), ('l6-commissions-and-spread', 'quiz[3].widget', 30000 / 60e6 * 1e4, [0.05]),
 ('l7-slippage', 'screens[0].widget', book, [100.02, (100.02 + 100.03 + 100.05) / 3, 100.05]), ('l7-slippage', 'screens[1].widget', (book - 100.02) * 100, [(book - 100) * 100, book - 100.02]),
 ('l7-slippage', 'screens[2].widget', 0.012 * 0.1 * 1e4, [0.012 * 0.01 * 1e4, 0.012 * 1e4]), ('l7-slippage', 'screens[3].widget', 120, [12 * 100, 12]),
 ('l7-slippage', 'screens[4].widget', 300000 - 200000, [200000, 0]), ('l7-slippage', 'screens[9].widget', 0.015 * math.sqrt(0.05) * 2e6, [0.015 * 0.05 * 2e6, 0.015 * math.sqrt(0.05) * 1e4]),
 ('l7-slippage', 'quiz[0].widget', 0.02 * math.sqrt(0.05) * 1e4, [0.02 * 0.05 * 1e4]), ('l7-slippage', 'quiz[2].widget', -150000, [150000, -100000]), ('l7-slippage', 'quiz[3].widget', 1200 * 4 ** 1.5, [4800, 2400]),
 ('l9-sharpe', 'screens[3].widget', 0.0139 / 0.652 * R252, [0.0139 / 0.652 * 252, 0.0139 / 0.652, 0.0166 / 0.978 * R252]), ('l9-sharpe', 'screens[4].widget', 0.8 / 3.5 * R12, [0.8 / 3.5 * R252, 0.8 / 3.5 * 12]),
 ('l9-sharpe', 'screens[11].widget', lo(1.4, 1.5, 12), [math.sqrt((1 + 1.4 ** 2 / 2) / 1.5), lo(1.4, 1.5, 12) / R12]), ('l9-sharpe', 'quiz[0].widget', 0.03 / 0.9 * R252, [0.03 / 0.9 * 252, 0.03 / 0.9]),
 ('l10-drawdown-calmar', 'screens[2].widget', 1160461 / 1397068 - 1, [0, 1160461 / 1e6 - 1, 1 - 1160461 / 1397068]), ('l10-drawdown-calmar', 'screens[3].widget', 0.98 ** 5 - 1, [-0.02, -0.1, 1 - 0.98 ** 5]),
 ('l10-drawdown-calmar', 'quiz[0].widget', 200 / 250 - 1, [200 / 300 - 1, 0.2]),
 ('l11-turnover', 'screens[2].widget', 4 / 6, [3 / 6, 4 / 5]), ('l11-turnover', 'screens[3].widget', 0.9 / 5, [0.4 / 5, 2.6 / 5]), ('l11-turnover', 'screens[4].widget', 2 * 252 * 2.5e-4, [252 * 2.5e-4, 2 * 2.5e-4, 15 / 8 * 252 * 2.5e-4]),
 ('l11-turnover', 'screens[6].widget', 252 / 1260 * 2.5, [2.5, 252 * 2.5]), ('l11-turnover', 'quiz[0].widget', 2 / 4, [1 / 4, 2 / 3]), ('l11-turnover', 'quiz[2].widget', 2 / 0.25, [2 * 0.25]),
 ('l12-benchmark', 'screens[3].widget', (0.0166 - 0.0138 * 0.0035) / 100 * 252, [(0.0166 - 0.0138 * 0.0035) / 100, (0.0166 - 0.0035) / 100 * 252]),
 ('l12-benchmark', 'screens[4].widget', 3 / 6, [3 / 8, 5 / 8]), ('l12-benchmark', 'quiz[1].widget', (0.05 - 1.2 * 0.04) / 100 * 252, [(0.05 - 0.04) / 100 * 252]),
 ('review-1', 'items[0].widget', 250 * 251 / 2, [250, 250 * 250, 249 * 250 / 2]), ('review-1', 'items[5].widget', -2000 - 1000, [-2000, -2000 + 1000, 3000]),
 ('review-1', 'items[7].widget', 17998.5 - 150 * 39.2, [17998.5, 17998.5 + 150 * 39.2, 17998.5 - 150 * 40]),
 ('review-2', 'items[0].widget', 500 * 48.30, [500 * 48.90]), ('review-2', 'items[1].widget', 4 + 14.4, [4 + 28.8, 1 + 14.4]), ('review-2', 'items[2].widget', 0.015 * 0.3 * 1e4, [0.015 * 0.09 * 1e4, 0.015 * 3 * 1e4]),
 ('review-2', 'items[4].widget', 0, [200]), ('review-2', 'items[5].widget', 180000 - 120000 - 40000, [60000, 0]), ('review-2', 'items[6].widget', 100000 / 400e6 * 1e4, [120000 / 400e6 * 1e4]),
 ('review-3', 'items[0].widget', 0.3 * R12, [0.3 * 12, 0.3 * R252]), ('review-3', 'items[1].widget', 98 / 140 - 1, [117 / 130 - 1, 98 / 130 - 1, 0.3]),
 ('review-3', 'items[2].widget', 1.2 - 0.5 * 252 * 5e-4 / 0.12, [1.2 - 0.25 * 252 * 5e-4 / 0.12, 1.2 - 0.5 * 5e-4 / 0.12]), ('review-3', 'items[3].widget', 0.012 / 100 * 252, [0.012 / 100, 0.012 / 100 * R252]),
 ('review-3', 'items[5].widget', lo(0.9, 3), [math.sqrt((1 + 0.9 ** 2 / 2) / 3), lo(0.9, 3) / R252]), ('review-3', 'items[6].widget', (1.5 ** 0.25 - 1) / 0.25, [0.125 / 0.25, 0.5 / 0.25]),
 ('review-3', 'items[8].widget', 4 / 7, [4 / 10, 7 / 10]),
 ('homework-1', 'items[3].widget', 2000 + 5000 + 8000 + 5000, [2000 + 5000 + 9500 + 6500, 0, 2000 + 5000 + 5000 + 5000]),
 ('homework-1', 'items[5].widget', 33436 - 200 * 40.6, [33436, 33436 - 200 * 41, 33436 + 200 * 40.6]),
 ('homework-2', 'items[3].widget', 5000 * 0.8, [0.8, -4000]), ('homework-2', 'items[4].widget', 2400 + 100 + 2002400 * 2e-4, [500, 2400 + 100 + 400]),
 ('homework-2', 'items[5].widget', (6 / 120) ** 2 * 2e6, [6 / 120 * 2e6, 0.025 * 2e6]),
 ('homework-3', 'items[1].widget', 1.8 * 252 * 3e-4, [0.9 * 252 * 3e-4]), ('homework-3', 'items[2].widget', (2 / 0.5) ** 2, [4, 8]), ('homework-3', 'items[3].widget', 10 * (18 / 6) ** 2, [10 * (20 / 6) ** 2, 10 * 18 / 6]),
]
for f, p, key, slips in NUM:
    w = get(f, p)
    check(f'{f}|{p}.answer', near(w['answer'], key), f'key {w["answer"]} against recomputed {key:.6g}')
    wr = w.get('wrong', [])
    check(f'{f}|{p}.wrong|count', len(wr) == len(slips), f'{len(wr)} slips in the file, {len(slips)} recomputed')
    for i, (x, s) in enumerate(zip(wr, slips)):
        check(f'{f}|{p}.wrong[{i}]', near(x['value'], s), f'slip {x["value"]} against the named mistake {s:.6g}')
TAB = [('l3-signal-to-position', 'screens[4].widget', [0, 4000, 0, 6000, -20000, 0, 10000]), ('l4-accounting', 'screens[0].widget', [4989, 10029, 4989, 9969]),
       ('l4-accounting', 'screens[3].widget', [2503, 2503 + 150 * 50.2, 10092, 0, 10092]), ('l4-accounting', 'screens[4].widget', [14171, -80, 14171 - 80 * 51.3]),
       ('l6-commissions-and-spread', 'screens[2].widget', [2.5, 10, 12.5]),
       ('l9-sharpe', 'screens[2].widget', [np.mean(ten), np.std(ten, ddof=1), np.mean(ten) / np.std(ten, ddof=1)]),
       ('l10-drawdown-calmar', 'screens[4].widget', [1.160461 ** (252 / 1259) - 1, (1.160461 ** (252 / 1259) - 1) / 0.2311])]
for f, p, exp in TAB:
    got = table_answers(get(f, p))
    check(f'{f}|{p}.rows', len(got) == len(exp) and all(near(a, b) for a, b in zip(got, exp)), f'table key {got} against {[round(float(x), 4) for x in exp]}')
check('l9-sharpe|screens[1].canvas.state.values', [get('l9-sharpe', 'screens[1].canvas.state.values')[str(i)] for i in range(1, 11)] == ten, 'the ten returns')
for f, p, n, slips in [('l9-sharpe', 'screens[8].widget', 4, [1, 3])]:
    from statistics import NormalDist
    tail = lambda y: NormalDist().cdf(-1 / lo(1.0, y))
    w = get(f, p)
    check(f'{f}|{p}.answer', w['answer'] == min(y for y in range(1, 11) if tail(y) < 0.025), 'first whole year with tail under 2.5%')
    has(f, 'screens[8].feedback.byKey.three', f'{tail(3) * 100:.1f}%'); has(f, 'screens[8].widget.accept', f'{tail(4) * 100:.1f}')
# sentences with a figure that the same file contradicts
q3 = get('l1-one-bar-at-a-time', 'quiz[3]')
n_prose = int(re.search(r'disagree on (\d+) of', q3['prose']).group(1))
n_why = [int(x) for o in q3['widget']['options'] for x in re.findall(r'not (\d+)\b', o.get('why', ''))]
check('l1-one-bar-at-a-time|quiz[3].widget.options[2].why', all(x == n_prose for x in n_why), f'the option says {n_why}, the prose says {n_prose} bars')

# ---------------------------------------------------------------- B. the course's engine on make_bars(): printed figures
g = ns_from('l12-benchmark', 9)
g['longest_underwater'] = ns_from('l10-drawdown-calmar', 10)['longest_underwater']
g7, g8, g11 = ns_from('l7-slippage', 8), ns_from('l8-catching-look-ahead', 4), ns_from('l11-turnover', 10)
sh, bt, tp, ms, tc, mb = g['sharpe'], g['backtest'], g['target_positions'], g['momentum_signal'], g['trade_cost'], g['make_bars']
bars = mb(); c, o = bars['close'], bars['open']
r = np.log(c).diff().fillna(0); sig = np.sign(r)   # the lesson's convention: day 0 has return 0 and stays in the sample
same_bar, cc, nx = sh(sig * r), sh(sig.shift(1).fillna(0) * r), sh(sig.shift(1) * np.log(o).diff().shift(-1))
has('l5-next-open', 'screens[0].prose', f'{same_bar:.2f}'); has('l5-next-open', 'screens[0].widget.options[1].why', f'{cc:.2f}')
has('l5-next-open', 'screens[0].widget.options[2].why', f'£{100 * math.exp((sig.shift(1) * r).sum()):.0f}')
check('l5-next-open|screens[1].widget.answer', near(get('l5-next-open', 'screens[1].widget.answer'), nx, 1e-2), f'next-open Sharpe {nx:.4f}')
check('l5-next-open|screens[1].canvas.params.params.nx[5]', near(get('l5-next-open', 'screens[1].canvas.params.params.nx')[5], nx, 1e-3), f'{nx:.4f}')
has('review-2', 'items[8].prose', f'{cc:.2f}', f'{same_bar:.2f}', f'{nx:.2f}')
# l1 quiz 3: a shift(-1) in vector_targets against the loop
vt = np.sign(c.pct_change(3)).fillna(0)
dis = int((np.sign(c.pct_change(3).shift(-1)).fillna(0) != vt).sum())
check('l1-one-bar-at-a-time|quiz[3].prose', dis == n_prose, f'a shift(-1) disagrees with the loop on {dis} bars, the prose says {n_prose}')
# l6: the fixed-share engine
tg1 = tp(ms(c, 1), 10000); gross = bt(bars, tg1); od = np.asarray(g['orders_from_targets'](tg1))[:-1]; nz = od != 0
fills = g['fill_at_next_open'](g['orders_from_targets'](tg1), bars)
traded = float((np.abs(od[nz]) * fills.values).sum()); comm = sum(max(0.005 * abs(x), 1) for x in od[nz]); gp = gross['equity'].iloc[-1] - 1e6
p1 = get('l6-commissions-and-spread', 'screens[1].prose')
has('l6-commissions-and-spread', 'screens[1].prose', f'£{gp:,.0f}', f'£{comm:,.0f}', f'{sh(gross["equity"].diff().dropna() / 1e6):.2f}')
check('l6-commissions-and-spread|screens[1].widget.answer', near(get('l6-commissions-and-spread', 'screens[1].widget.answer'), (gp - comm) / (traded * 1e-4)), 'break-even half spread')
check('l6-commissions-and-spread|screens[1].widget.wrong[0]', near(get('l6-commissions-and-spread', 'screens[1].widget.wrong[0].value'), gp / (traded * 1e-4)), 'slip without commission')
def eng_sharpe(lb, h=None, shares=10000):
    t = tp(ms(c, lb), shares)
    e = bt(bars, t)['equity'] if h is None else bt(bars, t, costs=lambda q, p: tc(q, p, half_spread_bp=h))['equity']
    return sh(e.diff().dropna() / 1e6)
s9 = get('l6-commissions-and-spread', 'screens[9]')
for txt, vals in ((s9['widget']['options'][2]['why'], [eng_sharpe(1, 5), eng_sharpe(2, 5)]), (s9['hints'][2]['text'], [eng_sharpe(2, 2.5), eng_sharpe(1, 2.5)]), (s9['explain']['text'], [eng_sharpe(1), eng_sharpe(2)])):
    for v in vals: check('l6-commissions-and-spread|screens[9]|figures', f'{v:.2f}'.replace('-', '−') in txt, f'{v:.2f} expected in "{txt[:50]}"')
b250 = mb(250); t250 = tp(ms(b250['close'], 1), 10000)
paid = bt(b250, t250)['equity'].iloc[-1] - bt(b250, t250, costs=tc)['equity'].iloc[-1]
has('l6-commissions-and-spread', 'screens[6].feedback.correct', f'£{paid:,.2f}')
# l7 capacity table, and the cap at the £10m book
rows = get('l7-slippage', 'screens[10].canvas.params.rows'); tg2 = tp(ms(c, 2), 10000)
for row, scale in zip(rows, (0.01, 0.03, 0.1, 0.3, 1, 10)):
    v = sh(g7['backtest_with_impact'](bars, tg2, 1_000_000, scale)['equity'].diff().dropna() / (1e6 * scale))
    fee = sh(bt(bars, np.round(np.asarray(tg2) * scale).astype(int), cash0=1e6 * scale, costs=tc)['equity'].diff().dropna() / (1e6 * scale))
    check(f'l7-slippage|screens[10].canvas.params.rows|{row[0]}', row[2].replace('−', '-') == f'{v:.2f}' and row[1] == f'{fee:.2f}', f'{row} against impact {v:.2f}, fees {fee:.2f}')
od10 = np.diff(np.asarray(tg1) * 10, prepend=0)[:-1]; v10 = bars['volume'].to_numpy()[:-1]; m10 = od10 != 0
capped = float((np.abs(od10[m10]) > 0.1 * v10[m10]).mean())
p8 = get('l7-slippage', 'screens[8].prose')
check('l7-slippage|screens[8].prose|cap', 'barely bite' not in p8 and ('about half' not in p8 or 0.4 < capped < 0.6) and ('10% of a typical day' not in p8 or 0.09 < np.median(np.abs(od10[m10])) / np.median(v10) < 0.11),
      f'a 10% cap would cut {capped:.0%} of the £10m book\'s orders; a flip is {np.median(np.abs(od10[m10])) / np.median(v10):.1%} of median volume')
# l8
for nm, path in (('scaled_engine', 'screens[0].prose'), ('peek_engine', 'screens[2].widget.options[1].why')):
    has('l8-catching-look-ahead', path, f'{sh(g8[nm](bars)["equity"].diff().dropna() / 1e6):.2f}')
has('l8-catching-look-ahead', 'screens[3].hints[1].text', f'{c.pct_change().std() * 100:.3f}%', f'{c.iloc[:600].pct_change().std() * 100:.3f}%')
check('l8-catching-look-ahead|screens[1].prose|date', bars.index[599].strftime('%-d %B %Y') == '20 April 2021' and 'Tuesday 20 April 2021' in get('l8-catching-look-ahead', 'screens[1].prose'), 'row 600 is 20 April 2021')
check('review-2|items[3]', [g8['lookahead_check'](g8['late_engine'], mb(400), k) for k in (100, 200)] == [True, True], 'a leak from row 300 passes cuts 100 and 200')
try: cut0 = g8['lookahead_check'](g8['honest_engine'], mb(500), 0)
except Exception as e: cut0 = type(e).__name__
q2, s5x = get('l8-catching-look-ahead', 'quiz[2].explain.text'), get('l8-catching-look-ahead', 'screens[5].explain.text')
check('l8-catching-look-ahead|quiz[2].explain.text', ('always passes' not in q2 or cut0 is True) and ('error' not in q2 or cut0 is not True), f'lookahead_check(honest_engine, bars, 0) gives {cut0}')
check('l8-catching-look-ahead|screens[5].explain.text', 'trivially' not in s5x or cut0 is True, f'at cut 0 the check gives {cut0}, not a pass')
check('l8-catching-look-ahead|screens[5]|last row', g8['lookahead_check'](g8['centred_engine'], mb(500), 500) is True, 'at the last row even engine C passes')
# l9 to l12: rule A, rule B, buy and hold
A = bt(bars, tg1, costs=tc); ea = A['equity']; eb = bt(bars, tp(ms(c, 2), 6000), costs=tc)['equity']
dd = g['drawdown'](ea); ra, rb_ = ea.pct_change(), eb.pct_change()
has('l9-sharpe', 'screens[0].widget.options[2].why', f'{-dd.min() * 100:.0f}%', f'{-g["drawdown"](eb).min() * 100:.1f}%')
has('l9-sharpe', 'screens[0].explain.text', f'{ra.std() * R252 * 100:.1f}%', f'{rb_.std() * R252 * 100:.1f}%')
check('l9-sharpe|screens[3].canvas.params.rows', get('l9-sharpe', 'screens[3].canvas.params.rows') == [['A', f'{ra.mean() * 100:.4f}%', f'{ra.std() * 100:.3f}%'], ['B', f'{rb_.mean() * 100:.4f}%', f'{rb_.std() * 100:.3f}%']], 'daily table of rules A and B')
has('l9-sharpe', 'screens[9].explain.text', '1e-19'); check('l9-sharpe|screens[9]|noise', 0 < pd.Series([0.0003] * 252).std(ddof=1) < 1e-12, 'a constant series has a tiny non-zero pandas sd')
check('l10-drawdown-calmar|screens[1].widget', near(get('l10-drawdown-calmar', 'screens[1].widget.answer'), dd.min()) and near(get('l10-drawdown-calmar', 'screens[1].widget.wrong[1].value'), ea.min() / ea.max() - 1) and near(get('l10-drawdown-calmar', 'screens[1].widget.wrong[2].value'), dd['2020-01':'2020-06'].min()), 'maximum drawdown and its slips')
has('l10-drawdown-calmar', 'screens[2].prose', f'£{ea.iloc[-1]:,.0f}', f'£{ea.max():,.0f}'); has('l10-drawdown-calmar', 'screens[2].explain.text', f'{g["longest_underwater"](ea)} bars')
has('l10-drawdown-calmar', 'screens[5].explain.text', f'{(ea.max() / ea.min() - 1) * 100:.0f}%')
p1_, r1_ = g11['unit_positions'](bars, 1), g11['open_returns'](bars); dp1 = p1_.diff().fillna(p1_.iloc[0]).abs()
gbp = lambda lb: float((g11['unit_positions'](bars, lb) * r1_).iloc[:-1].mean() * 1e4)
tov = lambda lb: g['turnover'](g11['unit_positions'](bars, lb))
has('l11-turnover', 'screens[1].explain.text', f'{gbp(1):.2f} bp', f'{tov(1):.2f}'); has('l11-turnover', 'screens[7].question', f'{gbp(2):.2f} bp', f'{tov(2):.2f}')
check('l11-turnover|screens[1].widget.answer', abs(sh((p1_ * r1_ - dp1 * get('l11-turnover', 'screens[1].widget.answer') / 1e4).iloc[:-1])) < 2e-3, 'net Sharpe is 0 at the keyed cost')
t9 = get('l11-turnover', 'screens[9].canvas.params.rows'); c1 = g11['capacity_table'](bars, 2, [1e4, 1e5, 1e6, 1e7, 1e8], 1.0); c25 = g11['capacity_table'](bars, 2, [1e4, 1e5, 1e6, 1e7, 1e8], 0.25)
check('l11-turnover|screens[9].canvas.params.rows', [[float(x[1]), float(x[2])] for x in t9] == [[a, b] for a, b in zip(c1, c25)], 'capacity table')
check('l11-turnover|screens[9].widget.answer', get('l11-turnover', 'screens[9].widget.answer') == [f'r{i}' for i, v in enumerate(c1) if v >= g11['capacity_table'](bars, 2, [1e4], 0.0)[0] / 2], 'rows keeping half the spread-only Sharpe')
bh = g['buy_and_hold'](bars, 1e6); rbh = bh.pct_change(); beta, alpha = g['beta_alpha'](ra, rbh)
has('l12-benchmark', 'screens[0].prose', f'£{bh.iloc[-1] / 1e3:.0f}k'); has('l12-benchmark', 'screens[3].prose', f'{beta}', f'{rbh.mean() * 100:.4f}%')
has('l12-benchmark', 'screens[3].explain.text', f'{sh((ra - rbh).dropna()):.2f}')
pts = np.array(get('l12-benchmark', 'screens[1].canvas.params.points'), dtype=float)
check('l12-benchmark|screens[1].widget.answer', near(get('l12-benchmark', 'screens[1].widget.answer'), np.polyfit(pts[:, 0], pts[:, 1], 1)[0], 2e-3), 'least-squares slope of the plotted points')
mA = g['metrics'](ea, (A['shares'] * c / ea).shift(1).fillna(0), bh)
mB = g['metrics'](bh, (int(1e6 // o.iloc[0]) * c / bh).shift(1).fillna(0), bh)
fmt = lambda m: [f'{m["ann_return"] * 100:.1f}%', f'{m["ann_vol"] * 100:.1f}%', f'{m["sharpe"]:.2f}', f'{m["max_drawdown"] * 100:.2f}%', f'{m["calmar"]:.2f}', None, f'{m["hit_rate"]:.2f}', f'{m["beta"]:.2f}']
rows11 = get('l12-benchmark', 'screens[11].canvas.params.rows')
for i, (a, b) in enumerate(zip(fmt(mA), fmt(mB))):
    if a is not None: check(f'l12-benchmark|screens[11].canvas.params.rows[{i}]', rows11[i][1:] == [a, b], f'{rows11[i]} against {a}, {b}')
has('l12-benchmark', 'screens[9].explain.text', f'{mA["sharpe"]}', f'{mA["turnover"]}', f'{mA["max_drawdown"]}'.replace('-', '−'))
g_pct = sh(gross['equity'].pct_change()); has('l12-benchmark', 'screens[11].widget.options[3].text', f'{g_pct:.2f}')
# the same rule's gross Sharpe is printed under two return conventions (l6: equity change over £1m; l12: pct_change)
l12_all = json.dumps(load('l12-benchmark'), ensure_ascii=False) + json.dumps(load('l9-sharpe'), ensure_ascii=False)   # fix pass: keep £ unescaped
check('l12-benchmark|screens[11].widget.options[3]|convention', f'{sh(gross["equity"].diff().dropna() / 1e6):.2f}' == f'{g_pct:.2f}' or 'starting £1m' in l12_all or 'over the fixed' in l12_all,
      f'gross Sharpe is {sh(gross["equity"].diff().dropna() / 1e6):.2f} in l6 (change over £1m) and {g_pct:.2f} here (pct_change); neither l9 nor l12 says the convention changed')
# calmar of a rule that never trades, against l9's convention for sharpe
check('l10-drawdown-calmar|screens[9].widget.solution|flat', ns_from('l10-drawdown-calmar', 9, )['calmar']([100.0, 100.0, 100.0]) != math.inf or 'never trades' in json.dumps(load('l10-drawdown-calmar')['screens'][9]) or 'flat' in get('l10-drawdown-calmar', 'screens[9].prose'),
      'calmar of a flat curve is inf (0 over 0), while l9 quiz 2 rules out an infinite score for a rule that never trades; the screen does not say so')
# homework-1 item 1: the repair rule reads the next close
gr = ns_from('homework-1', 1, 'items'); df = gr['messy']('lone-nan'); full_fix = gr['validate_and_repair'](df)[0]; cut_fix = gr['validate_and_repair'](df.iloc[:5])[0]
causal = bool(np.isnan(full_fix['close'].iloc[4]) == np.isnan(cut_fix['close'].iloc[4]))
check('homework-1|items[1].explain.text|causal', causal or 'next close' in get('homework-1', 'items[1].prose') + get('homework-1', 'items[1].explain.text'), 'the lone-gap fill at row 4 happens only when row 5 exists: the repaired past changes with the future, and the item does not say to repair before the loop')

# homework-3 item 6: rule A with impact at c = 1 goes below zero equity; at c = 0.25 its Sharpe is the printed one
g6 = ns_from('homework-3', 6, 'items')
def ts_equity(cval):
    costs = lambda q, p: g6['trade_cost'](q, p, half_spread_bp=2.0) + abs(q) * p * g6['slippage_bp'](q, 2_000_000, 0.012, cval) / 10_000
    return g6['backtest'](bars, g6['target_positions'](g6['momentum_signal'](c, 1), int(1e6 // o.iloc[0])), 1_000_000, costs)['equity']
fb6 = get('homework-3', 'items[6].feedback.correct')
check('homework-3|items[6].feedback.correct|below zero', ('below zero' in fb6) == bool(ts_equity(1.0).min() < 0), f'lowest equity at c = 1 is {ts_equity(1.0).min():,.0f}')
check('homework-3|items[6].feedback.correct|sharpe', f'{sh(ts_equity(0.25).pct_change()):.3f}'.replace('-', '−') in fb6, 'net Sharpe at c = 0.25')
# conventions said where they first matter (sentences read from the JSON)
l9 = load('l9-sharpe'); s2txt = l9['screens'][2]['prose'] + l9['screens'][2]['explain']['text']
check('l9-sharpe|screens[2].prose|excess', re.search(r'risk-free|excess', s2txt) is not None, 'the screen that defines the Sharpe ratio never says the return is in excess of the risk-free rate; only the summary note does (Sharpe 1994)')
check('l9-sharpe|screens[8].prose|iid', re.search(r'independent|iid|i\.i\.d', l9['screens'][8]['prose']) is not None, "Lo's formula is quoted without its condition, independent returns (Lo 2002, section on IID returns)")
m7 = get('homework-2', 'items[7].widget.model')
check('homework-2|items[7].widget.model|slices', re.search(r'carr|fresh order|persist|permanent', m7) is not None, 'the capped estimate prices each daily slice as a fresh order (63 bp); with impact that carries over the saving is smaller, and the model answer does not say so')

# ---------------------------------------------------------------- C. Monte Carlo and fresh seeds
rng = np.random.default_rng(15)
for yrs, want in ((1, None), (4, 0.025)):
    x = rng.standard_normal((20000, 252 * yrs)) * 0.01 + 0.01 / R252
    est = x.mean(1) / x.std(1, ddof=1) * R252
    check(f'mc|lo-se|{yrs}y', near(est.std(), lo(1.0, yrs), 0.03), f'sd of the measured Sharpe {est.std():.3f} against Lo {lo(1.0, yrs):.3f}')
    if want: check('l9-sharpe|screens[8]|tail', (est < 0).mean() < want, f'P(measured below 0) at 4 years {(est < 0).mean():.4f}')
n_ = 12 * 20000; e_ = rng.standard_normal(n_) * 0.04; rr = np.empty(n_); p_ = 0.0
for t in range(n_): p_ = 0.3 * p_ + e_[t]; rr[t] = 0.01 + p_
yr = rr.reshape(-1, 12).sum(1)
check('homework-3|items[0].widget.lines[5]', rr.mean() / rr.std() * R12 > yr.mean() / yr.std() * 1.1, 'with positive autocorrelation sqrt(12) overstates the annual Sharpe')
def mdd(mu, sd, T, reps):
    eq = np.exp(np.cumsum(np.log1p(rng.standard_normal((reps, T)) * sd + mu), 1)); pk = np.maximum.accumulate(np.maximum(eq, 1), 1)
    return (eq / pk - 1).min(1)
check('l10-drawdown-calmar|screens[11].widget.options[3].why', mdd(0.1 / 252, 0.1 / R252, 252, 4000).mean() > mdd(0.1 / 252, 0.1 / R252, 2520, 4000).mean() + 0.03, 'maximum drawdown deepens with the length of the sample')
ps = []
for SR in (0.5, 1.0, 1.5):
    a_, b_ = 0.01, 0.5
    for _ in range(16):
        vol = (a_ + b_) / 2
        if np.median(mdd(SR * vol / 252, vol / R252, 1260, 3000)) < -0.12: b_ = vol
        else: a_ = vol
    m_ = mdd(SR * vol / 252, vol / R252, 1260, 20000); ps.append(float((m_ <= -0.15).mean()))
    check(f'l10-drawdown-calmar|screens[11]|deeper|SR{SR}', 0.4 < (m_ < -0.12).mean() < 0.6, 'about half of fresh five-year paths fall further than a typical -12%')
x11 = get('l10-drawdown-calmar', 'screens[11].explain.text')
check('l10-drawdown-calmar|screens[11].explain.text', ('likely to trigger' not in x11 or min(ps) > 0.5) and ('one in four' not in x11 or 0.18 < min(ps) <= max(ps) < 0.32),
      f'P(next five years reach -15%) is {min(ps):.2f} to {max(ps):.2f} when -12% is the typical worst')
res = []
for seed in range(1, 41):
    b = mb(seed=seed); cc_, oo_ = b['close'], b['open']; r_ = np.log(cc_).diff(); s_ = np.sign(r_)
    bh_ = cc_.pct_change(); lf = (s_.shift(1) > 0) * bh_   # long 1 unit after an up day, flat after a down day
    ct = g11['capacity_table'](b, 2, [1e4, 1e6], 1.0)
    eA = bt(b, tp(ms(cc_, 1), 10000))['equity']; eB = g8['scaled_engine'](b)['equity']
    res.append((sh(s_ * r_), sh(s_.shift(1) * r_), sh(s_.shift(1) * np.log(oo_).diff().shift(-1)), ct[0], ct[1], g['beta_alpha'](lf, bh_)[0],
                abs(sh(eA.diff().dropna()) - sh(eB.diff().dropna())), np.abs(np.diff(np.asarray(tp(ms(cc_, 1), 1)), prepend=0)).sum() / np.abs(np.diff(np.asarray(tp(ms(cc_, 2), 1)), prepend=0)).sum()))
a = np.array(res)
check('fresh|l5 same-bar leak', a[:, 0].min() > 15 and a[:, 1].max() < 3, f'same-bar Sharpe at least {a[:, 0].min():.1f} on 40 fresh seeds; honest at most {a[:, 1].max():.2f}')
check('fresh|l5 next-open gives up part of the move', a[:, 2].mean() < a[:, 1].mean() - 0.1 and (a[:, 2] < a[:, 1]).mean() > 0.6, f'next-open mean {a[:, 2].mean():.2f} against {a[:, 1].mean():.2f}')
check('fresh|l7, l11 impact erases the edge at £1m', (a[:, 4] < 0).mean() >= 0.95 and (a[:, 4] < a[:, 3]).all(), f'net Sharpe at £1m negative on {(a[:, 4] < 0).mean():.0%} of fresh seeds')
check('fresh|l12 long-or-flat beta near a half', a[:, 5].min() > 0.4 and a[:, 5].max() < 0.6, f'beta {a[:, 5].min():.2f} to {a[:, 5].max():.2f}')
check('fresh|l8 a constant scale leaves the Sharpe', a[:, 6].max() < 0.01, f'largest gap {a[:, 6].max():.4f}')
check('fresh|l6 lookback 1 trades about 1.4 to 1.6 times lookback 2', 1.3 < a[:, 7].min() and a[:, 7].max() < 1.8, f'{a[:, 7].min():.2f} to {a[:, 7].max():.2f}')
small_pos = float((a[:, 3] > 0).mean())
x11t = get('l11-turnover', 'screens[11].explain.text'); fm = lambda v: f'{v:.2f}'.replace('-', '−')
if 'fresh seeds' in x11t:
    check('l11-turnover|screens[11].explain.text|seeds', f'{int((a[:, 4] < 0).sum())} of 40' in x11t and fm(a[:, 3].min()) in x11t and fm(a[:, 3].max()) in x11t,
          f'£1m loss on {int((a[:, 4] < 0).sum())} of 40 seeds; £10,000 range {a[:, 3].min():.2f} to {a[:, 3].max():.2f}')
if 'fresh seeds' not in get('l11-turnover', 'screens[11].explain.text') + get('l7-slippage', 'screens[10].explain.text'):
    check('l11-turnover|screens[11].explain.text|fresh', small_pos > 0.9, f'"the edge survives at toy sizes": at £10,000 the net Sharpe is positive on only {small_pos:.0%} of 40 fresh seeds (range {a[:, 3].min():.2f} to {a[:, 3].max():.2f}); the lesson\'s 0.28 is one draw')

# ---------------------------------------------------------------- D. mutants through the page grader
def run_mutants(pkgs):
    spec = importlib.util.spec_from_file_location('mut', os.path.join(HERE, 'backtest_L1_3_mutants.py')); mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    tmp = tempfile.mkdtemp(prefix='bt-mut-', dir=os.environ.get('ZQ_SCRATCH') or None); node, native = [], []
    for e in mod.M:
        w = load(e['file'])[e['key']][e['idx']]['widget']; src = e['how'] if isinstance(e['how'], str) else w['solution']
        if not isinstance(e['how'], str):
            for old, new in e['how']:
                if old not in src: check(f'mutant|{e["id"]}|build', False, 'the solution no longer holds the line this mutant edits')
                src = src.replace(old, new)
        (native if e['id'].startswith('l8s7') else node).append(dict(e, source=src))
    json.dump([{k: m[k] for k in ('id', 'file', 'key', 'idx', 'source')} for m in node], open(os.path.join(tmp, 'm.json'), 'w'))
    out = subprocess.run(['node', os.path.join(HERE, 'backtest-L1-3-concepts-mutants.mjs'), os.path.join(tmp, 'm.json'), pkgs], capture_output=True, text=True)
    got = {}
    for line in out.stdout.splitlines():
        try: j = json.loads(line); got[j['id']] = j
        except ValueError: pass
    sys.path.insert(0, HERE); import backtest_L1_3_pytest_harness as H; cwd = os.getcwd()
    for m in native:   # the pytest widget cannot run in node (Pyodide fd error): same prelude, postlude and tests, natively
        got[m['id']] = H.run(load(m['file'])[m['key']][m['idx']]['widget'], m['source'], os.path.join(tmp, 'pyt')); os.chdir(cwd)
    for m in node + native:
        r = got.get(m['id']); site = f'{m["file"]}|{m["key"]}[{m["idx"]}]'
        if r is None or (r.get('error') or '').startswith('runner'): check(f'mutant|{m["id"]}|ran', False, 'the grader did not return a result'); continue
        first = 'pass' if r['ok'] else ('error' if r['error'] and r['first'] <= 1 and m['target'] == 'error' else r['first'])
        t = m['target']
        if t == 'caught': check(f'{site}.widget.tests|{m["id"]}', first != 'pass', f'a wrong program passes every hidden test: {m["note"]}')
        elif t == 'fail': check(f'{site}.widget.tests|{m["id"]}', first != 'pass', f'wrong method passes: {m["note"]}')
        elif t == 'error': check(f'{site}.feedback.byKey.error|{m["id"]}', first == 'error', f'got {first}')
        elif isinstance(t, str) and t.startswith('info'): check(f'{site}|{m["id"]}', str(first) == t[4:], f'first failure moved to {first} ({m["note"]})')
        else:
            parent = load(m['file'])[m['key']][m['idx']]
            if f'test-{t}' in (parent.get('feedback', {}).get('byKey', {})):
                check(f'{site}.feedback.byKey.test-{t}|{m["id"]}', first == t, f'the mistake this line names ({m["note"]}) first fails {"no test: it passes" if first == "pass" else "test " + str(first)}, so the line is not shown for it')
pkgs = None if '--no-mutants' in sys.argv else (sys.argv[sys.argv.index('--pkgs') + 1] if '--pkgs' in sys.argv else os.environ.get('ZQ_LOCAL_CDN', DEFAULT_PKGS))
if pkgs and os.path.isdir(pkgs): run_mutants(pkgs)
else: print('mutants: SKIPPED (no local Pyodide; pass --pkgs <dir>)')

print(f'backtest L1-3 concepts: {N[0]} checks, {len(FAILS)} failed')
sys.exit(1 if FAILS else 0)
