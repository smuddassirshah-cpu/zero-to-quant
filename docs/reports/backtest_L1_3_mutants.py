"""Wrong programs (mutants) for the backtest L1 to L3 code widgets, audit round 1.

Each entry: (id, file, key, idx, target, how, note)
  target  N: the 1-based test of a feedback.byKey["test-N"] line; the mutant is the mistake that line describes and
             the check holds only if the mutant first fails test N (so the learner sees that line);
          "caught": a wrong program the lesson itself warns against; the check fails if it passes every hidden test;
          "fail": a wrong method that some test must catch (no line named);
          "infoN": another reading of a line, recorded with the test it first fails today; "error": stops before the tests.
  how     a list of (old, new) replacements on the widget's own solution (read from the JSON), or a full source string.
Fix pass: each target below is the byKey line that now names the mistake (the course widgets record the same mistakes as `mutants`).
Imported by backtest-L1-3-concepts.py, which runs them through the page grader (backtest-L1-3-concepts-mutants.mjs).
"""

M = []
def add(id, file, key, idx, target, how, note): M.append(dict(id=id, file=file, key=key, idx=idx, target=target, how=how, note=note))

L1, L2, L3, L4 = 'l1-one-bar-at-a-time', 'l2-data-layer', 'l3-signal-to-position', 'l4-accounting'
L5, L6, L7, L8 = 'l5-next-open', 'l6-commissions-and-spread', 'l7-slippage', 'l8-catching-look-ahead'
H1, H2 = 'homework-1', 'homework-2'
S = 'screens'; I = 'items'

# ---- l1 s3 run_loop
add('l1s3-t3-window', L1, S, 3, 3, [('bars.iloc[: t + 1]', 'bars.iloc[max(0, t - 1): t + 1]')], 'only the last two rows handed over: right targets, wrong row counts')
add('l1s3-short', L1, S, 3, 1, [('bars.iloc[: t + 1]', 'bars.iloc[:t]')], 'history one row short (the line: "use iloc[: t + 1]")')
add('l1s3-t5-ahead', L1, S, 3, 1, [('bars.iloc[: t + 1]', 'bars.iloc[: t + 2]')], 'history reaches bar t + 1 (the line: "a call saw a bar after t")')
add('l1s3-all', L1, S, 3, 1, [('bars.iloc[: t + 1]', 'bars')], 'whole frame handed over')
# ---- l1 s5 vector_targets
add('l1s5-t7-nan', L1, S, 5, 1, [('np.sign(ret).fillna(0)', 'np.sign(ret)')], 'NaN targets left in')
add('l1s5-t5-shift', L1, S, 5, 1, [('close.pct_change(lookback)', 'close.pct_change(lookback).shift(-1)')], 'a shift (the line: "with no shift")')
add('l1s5-lag', L1, S, 5, 1, [('close.pct_change(lookback)', 'close.pct_change(lookback).shift(1)')], 'a lagging shift')
# ---- l2 s2 cached_fetch
add('l2s2-t1', L2, S, 2, 1, [('    if os.path.exists(path):                 # the file is already there\n        return pd.read_csv(path, index_col=0, parse_dates=True)\n', '')], 'no cache check: downloads twice')
add('l2s2-t4', L2, S, 2, 4, [('index_col=0, parse_dates=True', 'index_col=0')], 'dates read back as text')
add('l2s2-t6', L2, S, 2, 6, [('    if df.empty:                             # an empty frame is never written\n        return df\n', '')], 'empty frame cached')
# ---- l2 s5 validate_bars
add('l2s5-caught-close', L2, S, 5, 'caught', [('(df["high"] < top)', '(df["high"] < df["close"])')], 'high compared with the close alone, which review-1 item 3 says would miss an impossible bar')
add('l2s5-t2-close', L2, S, 5, 12, [('(df["high"] < top)', '(df["high"] < df["close"])')], 'high compared with the close alone (the mistake the line names)')
add('l2s5-t13-lowclose', L2, S, 5, 13, [('(df["low"] > bottom)', '(df["low"] > df["close"])')], 'low compared with the close alone (fix pass: test 13)')
add('l2s5-t9', L2, S, 5, 9, [('    if (np.busday_count(days[:-1], days[1:]) > 5).any():\n        problems.add("gap")\n', '')], 'gap check missing')
# ---- l2 s8 dated cached_fetch
add('l2s8-t3', L2, S, 8, 1, [('name = f"{ticker}_{start}_{end}.csv" if dated else f"{ticker}.csv"', 'name = f"{ticker}.csv"')], 'dates not in the file name (the mistake the line names)')
add('l2s8-t7', L2, S, 8, 7, [('name = f"{ticker}_{start}_{end}.csv" if dated else f"{ticker}.csv"', 'name = f"{ticker}_{start}_{end}.csv"')], 'undated call writes AAPL_None_None.csv')
add('l2s8-caught-nodates-to-fetch', L2, S, 8, 9, [('df = fetch(ticker, start, end) if dated else fetch(ticker)', 'df = fetch(ticker)')], 'dated name, but the dates are never passed to fetch: every file holds the full range')
# ---- l3
add('l3s3-t6', L3, S, 3, 1, [('.fillna(0)', '')], 'NaN signals left in')
add('l3s5-t1-nan', L3, S, 5, 1, [('s.fillna(0).clip(-1, 1)', 's.clip(-1, 1)')], 'NaN not filled')
add('l3s5-t1-clip', L3, S, 5, 1, [('s.fillna(0).clip(-1, 1)', 's.fillna(0)')], 'no cap')
add('l3s5-trunc', L3, S, 5, 2, [('np.round(s * max_units).astype(int)', '(s * max_units).astype(int)')], 'astype(int) truncation (audit r2 finding 1 fix: byKey.test-2 names it)')
add('l3s5-t4-floor', L3, S, 5, 4, [('np.round(s * max_units)', 'np.floor(s * max_units)')], 'floors instead of rounding')
add('l3s6-t2', L3, S, 6, 2, [('orders = t.diff()\n    orders.iloc[0] = t.iloc[0]            # day 0 builds its target from nothing', 'orders = t.diff().fillna(0)')], 'day 0 order left at 0')
add('l3s6-t4-flip', L3, S, 6, 1, [('    return orders', '    flip = (t * t.shift(1)) < 0\n    orders[flip] = t[flip]\n    return orders')], 'a flip trades only the new target, -10,000 (the mistake the line names)')
# ---- l4 s6 Portfolio
add('l4s6-t5', L4, S, 6, 5, [('        if qty == 0:\n            return                          # no trade, no cost\n', '')], 'zero fill pays the cost')
add('l4s6-t7-sign', L4, S, 6, 1, [('self.cash -= qty * price + cost', 'self.cash -= abs(qty) * price + cost')], 'a sale lowers cash (the sign mistake the line names)')
add('l4s6-cost', L4, S, 6, 1, [('self.cash -= qty * price + cost', 'self.cash -= qty * price - cost')], 'cost added to cash')
# ---- l5 s5 fill_at_next_open
add('l5s5-t1', L5, S, 5, 1, [('np.flatnonzero(o != 0) + 1', 'np.flatnonzero(o != 0)')], 'fills on the order row')
add('l5s5-t2', L5, S, 5, 2, [('index=bars.index[t]', 'index=bars.index[t - 1]')], 'indexed by the order date')
add('l5s5-t4', L5, S, 5, 1, [('o = np.asarray(orders)[:-1]', 'o = np.asarray(orders)'), ('np.flatnonzero(o != 0) + 1', 'np.minimum(np.flatnonzero(o != 0) + 1, len(o) - 1)')], 'the last row order fills at its own open (the mistake the line names)')
# ---- l5 s6 backtest
add('l5s6-t1', L5, S, 6, 1, [('int(orders.iloc[t - 1])', 'int(orders.iloc[t])')], "today's order filled")
add('l5s6-t3-cash0', L5, S, 6, 'info1', [('pf = Portfolio(cash0)', 'pf = Portfolio(1_000_000)')], 'cash0 ignored (the only mistake found that could move a no-trade equity)')
add('l5s6-t4', L5, S, 6, 4, [('cost = 0.0 if costs is None else costs(qty, price)', 'cost = 0.0')], 'cost function ignored')
add('l5s6-t5-close', L5, S, 6, 1, [('price = fills[date]               # today\'s open', 'price = close')], 'fills at the close (the wrong-price mistake the line names)')
add('l5s6-t8-prev', L5, S, 6, 1, [('price = fills[date]               # today\'s open', 'price = bars["open"].iloc[t - 1]')], "fills at the signal row's open (wrong price on make_bars)")
add('l5s6-direct', L5, S, 6, 5, [('pf.fill(qty, price, cost)', 'pf.cash -= qty * price + cost\n            pf.shares += qty')], 'cash and shares moved by hand, not through pf.fill: the rows are right and the spy sees no fill (what does reach test 5)')
# ---- l6 s6 trade_cost
add('l6s6-t3', L6, S, 6, 3, [('    if qty == 0:\n        return 0.0                      # no trade, no minimum\n', '')], 'zero order pays the minimum')
add('l6s6-t4', L6, S, 6, 4, [('q = abs(qty)', 'q = qty')], 'no abs')
add('l6s6-t5-buyonly', L6, S, 6, 5, [('commission = max(per_share * q, minimum)', 'commission = max(per_share * q, minimum) if qty > 0 else per_share * q')], 'minimum applied to buys only')
add('l6s6-natural', L6, S, 6, 'info4', [('commission = max(per_share * q, minimum)', 'commission = max(per_share * qty, minimum)')], 'max applied to the signed quantity')
add('l6s6-t11-neg', L6, S, 6, 4, [('    return commission + spread', '    return (commission + spread) * (1 if qty > 0 else -1)')], 'negative cost on a sale (the mistake the line names)')
# ---- l6 s7 net_sharpe_table
add('l6s7-t1', L6, S, 7, 1, [('daily = equity.diff().dropna() / 1_000_000', 'daily = equity.pct_change().dropna()')], "returns on yesterday's equity, not on the starting £1m")
add('l6s7-t2', L6, S, 7, 2, [('pd.DataFrame(table, index=list(lookbacks))', 'pd.DataFrame(table)')], 'index not set')
add('l6s7-t5', L6, S, 7, 1, [('trade_cost(q, p, half_spread_bp=h)', 'trade_cost(q, p)')], "column's h not passed (the mistake the line names)")
# ---- l7 s7
add('l7s7-t3', L7, S, 7, 3, [('abs(qty) / adv_shares', 'qty / adv_shares')], 'no abs: a sale raises')
add('l7s7-t8', L7, S, 7, 8, [('int(np.sign(qty)) * min(abs(int(qty)), cap)', 'min(abs(int(qty)), cap)')], 'sign lost')
add('l7s7-t10', L7, S, 7, 10, [('cap = int(max_participation * volume)          # whole shares', 'cap = max(int(max_participation * volume), 1)')], 'cap never 0')
# ---- l7 s8 backtest_with_impact
add('l7s8-t1', L7, S, 8, 1, [('vols[t - 1], sigma, c)', 'vols[t], sigma, c)')], "fill day's volume (look-ahead)")
add('l7s8-t3', L7, S, 8, 1, [('pf.fill(q, price, trade_cost(q, price))', 'pf.fill(q, price)')], 'fees not charged (the mistake the line names)')
add('l7s8-t5', L7, S, 8, 1, [('(1 + np.sign(q) * bp / 10_000)', '(1 + bp / 10_000)')], "a sale's price moved up (the mistake the line names)")
# ---- l8 s4 lookahead_check
add('l8s4-t1', L8, S, 4, 1, [('full = run(bars).iloc[:cut]', 'full = run(bars)')], 'full run not cut')
add('l8s4-t2', L8, S, 4, 2, [('a.to_numpy(float), b.to_numpy(float)', 'a["equity"].to_numpy(float), b["equity"].to_numpy(float)')], 'equity only')
add('l8s4-t3', L8, S, 4, 9, [('rtol=0, atol=1e-9', 'rtol=0.05, atol=0')], 'a loose tolerance (the mistake the line names: "to within 1e-9")')
add('l8s4-t7', L8, S, 4, 7, [('return a.shape == b.shape and bool(np.allclose(a.to_numpy(float), b.to_numpy(float), rtol=0, atol=1e-9))', 'return bool(((a - b).abs().max().max() or 0) < 1e-9)')], 'pandas alignment hides a missing row')
add('l8s4-caught-cut-only', L8, S, 4, 8, [('return same(part, full) and same(noisy, full)', 'return same(part, full)')], 'the noise form is never used')
add('l8s4-noise-only', L8, S, 4, 'info2', [('return same(part, full) and same(noisy, full)', 'return same(noisy, full)')], 'the cut form is never used')
# ---- l8 s7 pytest tests
SRC7 = '''from engine_lib import make_bars, lookahead_check, engine, engine_with_costs


def test_engine_does_not_peek():
    bars = make_bars(400)
    for cut in %s:
        assert %s


def test_engine_with_costs_does_not_peek():
    bars = make_bars(400)
    for cut in %s:
        assert lookahead_check(%s, bars, cut)
'''
add('l8s7-t1', L8, S, 7, 1, SRC7 % ('(100, 200, 500)', 'lookahead_check(engine, bars, cut)', '(100, 200, 500)', 'engine_with_costs'), 'a cut outside the data')
add('l8s7-t2', L8, S, 7, 2, SRC7 % ('(400,)', 'lookahead_check(engine, bars, cut)', '(400,)', 'engine_with_costs'), 'cut at the end only')
add('l8s7-t3', L8, S, 7, 3, 'from engine_lib import *\n\n\ndef test_engine_does_not_peek():\n    m = engine(make_bars(400))\n    assert sharpe(m["equity"].diff().dropna() / 1e6) < 2\n\n\ndef test_engine_with_costs_does_not_peek():\n    bars = make_bars(400)\n    for cut in (100, 200, 300):\n        assert lookahead_check(engine_with_costs, bars, cut)\n', 'first test reads the Sharpe instead of calling lookahead_check')
add('l8s7-t5', L8, S, 7, 5, SRC7 % ('(100, 200, 300)', 'lookahead_check(engine, bars, cut)', '(100, 200, 300)', 'engine'), 'second test checks engine again')
add('l8s7-t7', L8, S, 7, 7, 'from engine_lib import make_bars, lookahead_check, engine, engine_with_costs\n\n\ndef test_engines_do_not_peek():\n    bars = make_bars(400)\n    for cut in (100, 200, 300):\n        assert lookahead_check(engine, bars, cut)\n        assert lookahead_check(engine_with_costs, bars, cut)\n', 'one test function for both engines')
add('l8s7-error', L8, S, 7, 'error', 'from engine_lib import no_such_name\n', 'an import that fails before the tests')
# ---- homework-1 item 0
add('h1i0-t2', H1, I, 0, 2, [('p.fill(order, price, fee if order != 0 else 0.0)', 'p.cash -= order * price + fee\n        p.shares += order')], 'fee charged on days with no order')
add('h1i0-t7-mark-first', H1, I, 0, 2, [('        p.fill(order, price, fee if order != 0 else 0.0)\n        equity.append(p.equity(price))', '        equity.append(p.equity(price))\n        p.fill(order, price, fee if order != 0 else 0.0)')], 'marks before the fill (the mistake the line names)')
add('h1i0-open', H1, I, 0, 'info1', [('equity.append(p.equity(price))', 'equity.append(p.equity(bars["open"].iloc[t]))')], "marks at the bar's open")
# ---- homework-1 item 1
add('h1i1-t4', H1, I, 1, 4, [('duplicated(keep="last")', 'duplicated(keep="first")')], 'keeps the first print')
add('h1i1-t7', H1, I, 1, 7, [('lone = c.isna() & c.shift(1).notna() & c.shift(-1).notna()', 'lone = c.isna() & c.shift(1).notna()')], 'fills the first of a run of two')
add('h1i1-t9', H1, I, 1, 9, [('out = df.copy()', 'out = df')], 'no copy')
# ---- homework-1 item 8 (performance)
add('h1i8-t3', H1, I, 8, 3, [('if seen[t] > max(window):', 'if seen[t] >= max(window):'), ('elif seen[t] < min(window):', 'elif seen[t] <= min(window):'), ('np.where(c > hi, 1.0, np.where(c < lo, -1.0, np.nan))', 'np.where(c >= hi, 1.0, np.where(c <= lo, -1.0, np.nan))')], 'equal counts as a breakout')
add('h1i8-t7-ahead', H1, I, 8, 1, [('window = seen[t - n : t]          # the n closes before this one', 'window = close[t - n + 1 : t + 2]')], 'the loop reads the next close (the mistake the line names)')
add('h1i8-t8-ahead', H1, I, 8, 2, [('c.rolling(n).max().shift(1)', 'c.rolling(n).max().shift(-1)'), ('c.rolling(n).min().shift(1)', 'c.rolling(n).min().shift(-1)')], 'the channel is shifted forward (the mistake the line names)')
add('h1i8-t9', H1, I, 8, 9, [('    c = pd.Series(close, dtype=float)\n    hi = c.rolling(n).max().shift(1)          # the n closes before bar t\n    lo = c.rolling(n).min().shift(1)\n    step = np.where(c > hi, 1.0, np.where(c < lo, -1.0, np.nan))\n    target = pd.Series(step).ffill().fillna(0.0)\n    ret = c.pct_change().fillna(0.0)\n    return (target.shift(1).fillna(0.0) * ret).tolist()', '    return [x for x in breakout_loop(close, n)]')], 'a Python loop in the vector version')
add('h1i8-t12', H1, I, 8, 12, [('    a = np.asarray(loop_fn(close, n), dtype=float)\n    b = np.asarray(vector_fn(close, n), dtype=float)\n    return a.shape == b.shape and bool(np.allclose(a, b, rtol=0, atol=1e-9))', '    return all(abs(x - y) <= 1e-9 for x, y in zip(loop_fn(close, n), vector_fn(close, n)))')], 'zip without a length check')
add('h1i8-t13', H1, I, 8, 13, [('    return a.shape == b.shape and bool(np.allclose(a, b, rtol=0, atol=1e-9))', '    return a.shape == b.shape and bool((a == b).all())')], 'exact equality')
add('h1i8-t14', H1, I, 8, 14, [('np.allclose(a, b, rtol=0, atol=1e-9)', 'np.allclose(a, b)')], 'default allclose tolerance')
add('h1i8-t15', H1, I, 8, 15, [('def breakout_loop(close, n):', 'def breakout_loop(close, n):\n    return _ref(close, n)\n\ndef _unused(close, n):')], "calls the checker's helper")
# ---- homework-2 item 0 execution_report
add('h2i0-t1', H2, I, 0, 1, [('slippage_bp(q, vols[t - 1], 0.012, c)', 'slippage_bp(q, vols[t], 0.012, c)')], "fill day's volume")
add('h2i0-t3-fixedc', H2, I, 0, 3, [('impact += q * (price - o)', 'impact += abs(q) * o * slippage_bp(q, vols[t - 1], 0.012, 1.0) / 10_000')], 'impact tallied at c = 1 whatever c is')
add('h2i0-t5-zero-rate', H2, I, 0, 5, [('comm = max(per_share * abs(q), 1.0)', 'comm = max(per_share * abs(q), 1.0) if per_share > 0 else 0.0')], 'a zero rate read as no commission at all')
add('h2i0-nomin', H2, I, 0, 'info1', [('comm = max(per_share * abs(q), 1.0)', 'comm = per_share * abs(q)')], 'no £1 minimum anywhere')
add('h2i0-t8-buyonly', H2, I, 0, 1, [('impact += q * (price - o)', 'impact += max(q, 0) * (price - o)')], 'impact counted on buys only (the mistake the line names)')
# ---- homework-2 item 1 leaky_or_not
add('h2i1-t1', H2, I, 1, 1, [('if not lookahead_check(run, bars, cut):', 'if lookahead_check(run, bars, cut):')], 'returns a cut that passes')
add('h2i1-reverse', H2, I, 1, 'info2', [('for cut in [n * k // 6 for k in range(1, 6)]:', 'for cut in [n * k // 6 for k in range(5, 0, -1)]:')], 'cuts tried last first')
add('h2i1-t5-three', H2, I, 1, 5, [('for cut in [n * k // 6 for k in range(1, 6)]:', 'for cut in [n * k // 6 for k in range(1, 4)]:')], 'only the first three cuts')
add('h2i1-t7', H2, I, 1, 7, [('for cut in [n * k // 6 for k in range(1, 6)]:', 'for cut in [66, 133, 200, 266, 333]:')], 'cuts hard-coded for 400 bars')
# ---- homework-2 item 9 (performance)
add('h2i9-t3', H2, I, 9, 3, [('full = engine(bars)', 'full = clean_engine(bars)')], 'compares with clean_engine itself')
add('h2i9-t5', H2, I, 9, 5, [('for cut in range(1, len(bars)):', 'for cut in (50, 100, 150):')], 'a handful of cuts')
add('h2i9-t8', H2, I, 9, 8, [('        assert np.allclose(run[settled].iloc[cut].to_numpy(),\n                           full[settled].iloc[cut].to_numpy(),\n                           rtol=0, atol=1e-9), f"row {cut} settled after its open"\n', '')], "no check on bar t's own shares and cash")
add('h2i9-t9', H2, I, 9, 9, [('rtol=0, atol=1e-9', 'rtol=1e-5, atol=1e-8')], 'relative tolerance')
# ---- wrong methods that a test must catch (no byKey line)
add('l9s9-fail-ddof0', 'l9-sharpe', S, 9, 'fail', [('r.std(ddof=1)', 'r.std(ddof=0)')], 'population sd')
add('l9s9-fail-x252', 'l9-sharpe', S, 9, 'fail', [('math.sqrt(periods) * r.mean()', 'periods * r.mean()')], 'annualised by 252')
add('l10s8-fail-minmax', 'l10-drawdown-calmar', S, 8, 'fail', [('e / e.cummax() - 1', 'e / e.max() - 1')], 'full-sample peak')
add('l10s9-fail-n', 'l10-drawdown-calmar', S, 9, 'fail', [('n = len(e) - 1', 'n = len(e)')], 'n = values')
add('l11s8-fail-n1', 'l11-turnover', S, 8, 'fail', [('return total / n if n else 0.0', 'return total / (n - 1) if n > 1 else 0.0')], 'divides by n - 1')
add('l12s8-fail-free-bench', 'l12-benchmark', S, 8, 'fail', [(' - trade_cost(shares, o0)', '')], 'benchmark pays no cost')
