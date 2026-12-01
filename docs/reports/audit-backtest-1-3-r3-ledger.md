# Claim ledger: backtest L1 to L3, round 3 (blind)

Blind commit `10bec57`. One row per key, slip, accept line, option and its why, hint, feedback line, explain, summary line,
table, hidden-test set and authored mutant of the 18 level files. Basis tags: **A** key or slip recomputed, **B** slip window against
the key's, **C** quoted figure recomputed with the course's own engine code, **D** seeded Monte Carlo or fresh seeds, **E** wrong
program run through the page grader (Pyodide) or native pytest; all in `docs/reports/backtest-L1-3-concepts-r3.py`.
"grade-all" is `node tools/grade-all.mjs --code --strict-feedback` (solution, starter and authored mutants).

Rows: 2878. Verdicts: correct 2869, imprecise 6, misleading 1, wrong 2. No row is left `unverified`.

| file | JSON path | claim | verdict | basis |
|---|---|---|---|---|
| l1 | `screens[0].prose` | We build a backtesting engine one function per code screen, and later screens load your earlier ones. At th... | correct | López de Prado, AFML (2018) ch. 11 and ch. 12 are the backtesting chapters |
| l1 | `screens[1].prose` | Twelve daily bars of one share, oldest first, prices in £. Our first rule: **buy when today's close is abov... | correct | table read: row 1 close 100.28 > 99.59; decision after the close (Chan, Quantitative Trading (2009) ch. 3) |
| l1 | `screens[1].canvas.rows` | table: 2019-01-02 100.05 100.21 98.70 99.59 2.42m; 2019-01-03 99.87 101.29 99.50 100.28 2.67m; 2019-01-04 9... | correct | table read: row 1 close 100.28 > 99.59; decision after the close (Chan, Quantitative Trading (2009) ch. 3) |
| l1 | `screens[1].widget.answer` | key ['r1'] | correct | table read: row 1 close 100.28 > 99.59; decision after the close (Chan, Quantitative Trading (2009) ch. 3) |
| l1 | `screens[1].hints[0]` | The rule compares two closes. Which row is the first to have a yesterday? | correct | table read: row 1 close 100.28 > 99.59; decision after the close (Chan, Quantitative Trading (2009) ch. 3) |
| l1 | `screens[1].hints[1]` | Row 0 is the first bar we have. Nothing comes before it. | correct | table read: row 1 close 100.28 > 99.59; decision after the close (Chan, Quantitative Trading (2009) ch. 3) |
| l1 | `screens[1].hints[2]` | Row 1 has row 0 as its yesterday, and 100.28 beats 99.59. | correct | table read: row 1 close 100.28 > 99.59; decision after the close (Chan, Quantitative Trading (2009) ch. 3) |
| l1 | `screens[1].feedback.correct` | Row 1: the first bar with a yesterday, and its close beats it. | correct | table read: row 1 close 100.28 > 99.59; decision after the close (Chan, Quantitative Trading (2009) ch. 3) |
| l1 | `screens[1].feedback.generic` | Not quite right. Find the first row whose close can be compared with the close before it. | correct | table read: row 1 close 100.28 > 99.59; decision after the close (Chan, Quantitative Trading (2009) ch. 3) |
| l1 | `screens[1].feedback.byKey.r0` | Row 0 has no yesterday in the data, so the rule has nothing to compare it with. | correct | table read: row 1 close 100.28 > 99.59; decision after the close (Chan, Quantitative Trading (2009) ch. 3) |
| l1 | `screens[1].feedback.byKey.r2` | Row 2 is where the trade can first be filled, at its open. The rule itself spoke a row earlier, at row 1's ... | correct | table read: row 1 close 100.28 > 99.59; decision after the close (Chan, Quantitative Trading (2009) ch. 3) |
| l1 | `screens[1].explain.text` | Row 1 is the first bar with a yesterday, and its close of 100.28 beats 99.59. The decision comes after row ... | correct | table read: row 1 close 100.28 > 99.59; decision after the close (Chan, Quantitative Trading (2009) ch. 3) |
| l1 | `screens[1].explain.canvas.caption` | Decide at row 1's close; fill no earlier than row 2's open. | correct | table read: row 1 close 100.28 > 99.59; decision after the close (Chan, Quantitative Trading (2009) ch. 3) |
| l1 | `screens[2].prose` | The same twelve closes as cells. Move the slider to step the pointer `now` forward one bar at a time. The b... | correct | count: bars 0..7 are 8 rows; A recomputed |
| l1 | `screens[2].canvas.caption` | Bar {{t}}: the strategy sees {{t + 1}} of the 12 bars, 0 to {{t}}. | correct | count: bars 0..7 are 8 rows; A recomputed |
| l1 | `screens[2].widget.answer` | key 8 (tol 0) | correct | count: bars 0..7 are 8 rows; A recomputed; key recomputed |
| l1 | `screens[2].widget.accept` | 8: bars 0 to 7, today's bar included. | correct | count: bars 0..7 are 8 rows; A recomputed |
| l1 | `screens[2].widget.wrong.seven` | slip seven = 7 (tol 0) | correct | count: bars 0..7 are 8 rows; A recomputed; slip recomputed from its named mistake; window clear of the key (B) |
| l1 | `screens[2].widget.wrong.all` | slip all = 12 (tol 0) | correct | count: bars 0..7 are 8 rows; A recomputed; slip recomputed from its named mistake; window clear of the key (B) |
| l1 | `screens[2].hints[0]` | Count the lit cells when the pointer is on bar 7. | correct | count: bars 0..7 are 8 rows; A recomputed |
| l1 | `screens[2].hints[1]` | Bars are numbered from 0, so bar 7 is the eighth bar. | correct | count: bars 0..7 are 8 rows; A recomputed |
| l1 | `screens[2].hints[2]` | Bars 0, 1, ..., 7 make 8 rows. | correct | count: bars 0..7 are 8 rows; A recomputed |
| l1 | `screens[2].feedback.correct` | Eight rows: bars 0 to 7. | correct | count: bars 0..7 are 8 rows; A recomputed |
| l1 | `screens[2].feedback.generic` | Not quite right. Count every lit cell, including the one under the pointer. | correct | count: bars 0..7 are 8 rows; A recomputed |
| l1 | `screens[2].feedback.byKey.seven` | You left out bar 7 itself. The strategy decides after bar 7's close, so that bar is history too. | correct | count: bars 0..7 are 8 rows; A recomputed |
| l1 | `screens[2].feedback.byKey.all` | You counted the greyed bars as well. Bars 8 to 11 are the future at bar 7. | correct | count: bars 0..7 are 8 rows; A recomputed |
| l1 | `screens[2].explain.text` | At bar 7 the strategy reads bars 0 to 7, eight rows, and nothing after. Each step adds one row to the histo... | correct | count: bars 0..7 are 8 rows; A recomputed |
| l1 | `screens[3].prose` | What you just did with the slider is an **event loop**: for each bar, hand the strategy the history up to a... | correct | derivation: iloc[: t + 1] holds rows 0..t; E mutants reach tests 1 and 3 (grade-all) |
| l1 | `screens[3].canvas.lines` | >>> b = hand_bars() # 5 bars, closes 100, 102, 101, 99, 103 / >>> run_loop(b, up_day) # 1 when today's clos... | correct | derivation: iloc[: t + 1] holds rows 0..t; E mutants reach tests 1 and 3 (grade-all) |
| l1 | `screens[3].widget.solution` | solution: return targets | correct | derivation: iloc[: t + 1] holds rows 0..t; E mutants reach tests 1 and 3 (grade-all); solution passes, starter fails (grade-all --code; l8 under my runs) |
| l1 | `screens[3].widget.tests` | 7 hidden tests, e.g. run_loop(hand_bars(), up_day) -> [0, 1, 0, 0, 1] | correct | derivation: iloc[: t + 1] holds rows 0..t; E mutants reach tests 1 and 3 (grade-all) |
| l1 | `screens[3].widget.how` | Check runs 7 hidden tests on `hand_bars()` and `make_bars(n)`, both already defined, with `up_day`, a 3-day... | correct | derivation: iloc[: t + 1] holds rows 0..t; E mutants reach tests 1 and 3 (grade-all) |
| l1 | `screens[3].widget.mutants[0]` | mutant: history reaches bar t + 1 first fails test 1 | correct | derivation: iloc[: t + 1] holds rows 0..t; E mutants reach tests 1 and 3 (grade-all); replayed under Pyodide |
| l1 | `screens[3].widget.mutants[1]` | mutant: the whole frame handed over first fails test 1 | correct | derivation: iloc[: t + 1] holds rows 0..t; E mutants reach tests 1 and 3 (grade-all); replayed under Pyodide |
| l1 | `screens[3].widget.mutants[2]` | mutant: history one row short first fails test 1 | correct | derivation: iloc[: t + 1] holds rows 0..t; E mutants reach tests 1 and 3 (grade-all); replayed under Pyodide |
| l1 | `screens[3].widget.mutants[3]` | mutant: only the last two rows handed over first fails test 3 | correct | derivation: iloc[: t + 1] holds rows 0..t; E mutants reach tests 1 and 3 (grade-all); replayed under Pyodide |
| l1 | `screens[3].hints[0]` | `bars.iloc[a:b]` takes rows by position, from `a` up to but not including `b`. | correct | derivation: iloc[: t + 1] holds rows 0..t; E mutants reach tests 1 and 3 (grade-all) |
| l1 | `screens[3].hints[1]` | Bar `t` must be in the history, so the slice ends at `t + 1`. | correct | derivation: iloc[: t + 1] holds rows 0..t; E mutants reach tests 1 and 3 (grade-all) |
| l1 | `screens[3].hints[2]` | `history = bars.iloc[: t + 1]`, then `targets.append(decide(history))`. | correct | derivation: iloc[: t + 1] holds rows 0..t; E mutants reach tests 1 and 3 (grade-all) |
| l1 | `screens[3].feedback.correct` | The loop passes, and the spy saw 1, 2, 3, 4 and 5 rows: never a bar ahead. | correct | derivation: iloc[: t + 1] holds rows 0..t; E mutants reach tests 1 and 3 (grade-all) |
| l1 | `screens[3].feedback.generic` | Some tests failed. Slice `bars.iloc[: t + 1]` at each step and append what `decide` returns. | correct | derivation: iloc[: t + 1] holds rows 0..t; E mutants reach tests 1 and 3 (grade-all) |
| l1 | `screens[3].feedback.byKey.test-1` | Your targets differ on the hand frame. Hand `decide` bars 0 to `t` and no more: `bars.iloc[: t + 1]`. A lon... | correct | derivation: iloc[: t + 1] holds rows 0..t; E mutants reach tests 1 and 3 (grade-all); E: its named mistake first fails this test |
| l1 | `screens[3].feedback.byKey.test-3` | The spy saw the wrong number of rows. At bar `t` the history holds `t + 1` rows: use `iloc[: t + 1]`. | correct | derivation: iloc[: t + 1] holds rows 0..t; E mutants reach tests 1 and 3 (grade-all); E: its named mistake first fails this test |
| l1 | `screens[3].explain.text` | The slice `bars.iloc[: t + 1]` is the only line that matters: it hands over bars 0 to `t` and nothing else.... | correct | derivation: iloc[: t + 1] holds rows 0..t; E mutants reach tests 1 and 3 (grade-all) |
| l1 | `screens[4].prose` | Same loop, real calendar. It is Tuesday 10 March, just after the close, and `decide` is running for that ba... | correct | point-in-time rule; calendar check C (10 March 2020 is a Tuesday, February 2020 has 29 days) |
| l1 | `screens[4].canvas.caption` | The loop is at Tuesday's bar. | correct | point-in-time rule; calendar check C (10 March 2020 is a Tuesday, February 2020 has 29 days) |
| l1 | `screens[4].widget.options.high` | KEY: Tuesday's high | correct | point-in-time rule; calendar check C (10 March 2020 is a Tuesday, February 2020 has 29 days) |
| l1 | `screens[4].widget.options.vol` | KEY: Tuesday's volume | correct | point-in-time rule; calendar check C (10 March 2020 is a Tuesday, February 2020 has 29 days) |
| l1 | `screens[4].widget.options.close` | KEY: Tuesday's close | correct | point-in-time rule; calendar check C (10 March 2020 is a Tuesday, February 2020 has 29 days) |
| l1 | `screens[4].widget.options.open` | wrong option: Wednesday's open | correct | point-in-time rule; calendar check C (10 March 2020 is a Tuesday, February 2020 has 29 days) |
| l1 | `screens[4].widget.options.open.why` | Wednesday's open happens tomorrow morning. You can trade at it, but you cannot read it tonight. | correct | point-in-time rule; calendar check C (10 March 2020 is a Tuesday, February 2020 has 29 days) |
| l1 | `screens[4].widget.options.feb` | wrong option: February's figure | correct | point-in-time rule; calendar check C (10 March 2020 is a Tuesday, February 2020 has 29 days) |
| l1 | `screens[4].widget.options.feb.why` | February's figure is published on 15 March, five days from now. Using it on the 10th is look-ahead. | correct | point-in-time rule; calendar check C (10 March 2020 is a Tuesday, February 2020 has 29 days) |
| l1 | `screens[4].widget.options.jan` | KEY: January's figure | correct | point-in-time rule; calendar check C (10 March 2020 is a Tuesday, February 2020 has 29 days) |
| l1 | `screens[4].hints[0]` | For each item ask: has it been printed by Tuesday evening? | correct | point-in-time rule; calendar check C (10 March 2020 is a Tuesday, February 2020 has 29 days) |
| l1 | `screens[4].hints[1]` | Every number in Tuesday's own bar is final once the market shuts. | correct | point-in-time rule; calendar check C (10 March 2020 is a Tuesday, February 2020 has 29 days) |
| l1 | `screens[4].hints[2]` | Tuesday's high, volume and close, plus January's figure (published 15 February). Not Wednesday's open, not ... | correct | point-in-time rule; calendar check C (10 March 2020 is a Tuesday, February 2020 has 29 days) |
| l1 | `screens[4].feedback.correct` | Tuesday's bar and January's figure; tomorrow's open and February's figure are still in the future. | correct | point-in-time rule; calendar check C (10 March 2020 is a Tuesday, February 2020 has 29 days) |
| l1 | `screens[4].feedback.generic` | Not quite right. Keep only what has been published by Tuesday evening. | correct | point-in-time rule; calendar check C (10 March 2020 is a Tuesday, February 2020 has 29 days) |
| l1 | `screens[4].feedback.byKey.open` | Wednesday's open is tomorrow's price. The order can fill there, but the decision cannot read it. | correct | point-in-time rule; calendar check C (10 March 2020 is a Tuesday, February 2020 has 29 days) |
| l1 | `screens[4].feedback.byKey.feb` | February's figure describes the past, but it is not published until 15 March. What matters is when a number... | correct | point-in-time rule; calendar check C (10 March 2020 is a Tuesday, February 2020 has 29 days) |
| l1 | `screens[4].explain.text` | A value is usable at bar `t` when it was known by then, not when the thing it describes happened. February ... | correct | point-in-time rule; calendar check C (10 March 2020 is a Tuesday, February 2020 has 29 days) |
| l1 | `screens[4].explain.canvas.caption` | Known on Tuesday evening: Tuesday's bar and anything published by then. | correct | point-in-time rule; calendar check C (10 March 2020 is a Tuesday, February 2020 has 29 days) |
| l1 | `screens[5].prose` | The loop calls `decide` once per bar, so it is slow. Pandas does a whole column at once: `close.pct_change(... | correct | pandas documentation: pct_change, shift; E mutants reach test 1 (grade-all) |
| l1 | `screens[5].canvas.lines` | >>> s = pd.Series([100, 102, 101, 101, 104.0]) / >>> vector_targets(s, 1).tolist() / [0.0, 1.0, -1.0, 0.0, ... | correct | pandas documentation: pct_change, shift; E mutants reach test 1 (grade-all) |
| l1 | `screens[5].widget.solution` | solution: return np.sign(ret).fillna(0) | correct | pandas documentation: pct_change, shift; E mutants reach test 1 (grade-all); solution passes, starter fails (grade-all --code; l8 under my runs) |
| l1 | `screens[5].widget.tests` | 7 hidden tests, e.g. vector_targets(pd.Series([100, 102, 101, 101, 104.0]), 1).tolist() -> [0.0, 1.0, -1.0,... | correct | pandas documentation: pct_change, shift; E mutants reach test 1 (grade-all) |
| l1 | `screens[5].widget.how` | Check runs 7 hidden tests: a five-bar hand series at lookbacks 1, 2 and 5 (longer than the data), then thre... | correct | pandas documentation: pct_change, shift; E mutants reach test 1 (grade-all) |
| l1 | `screens[5].widget.mutants[0]` | mutant: NaN targets left in first fails test 1 | correct | pandas documentation: pct_change, shift; E mutants reach test 1 (grade-all); replayed under Pyodide |
| l1 | `screens[5].widget.mutants[1]` | mutant: shift(-1): reads the next bar first fails test 1 | correct | pandas documentation: pct_change, shift; E mutants reach test 1 (grade-all); replayed under Pyodide |
| l1 | `screens[5].widget.mutants[2]` | mutant: shift(1): lags a bar first fails test 1 | correct | pandas documentation: pct_change, shift; E mutants reach test 1 (grade-all); replayed under Pyodide |
| l1 | `screens[5].hints[0]` | `np.sign` of a Series is a Series of −1, 0 and 1, and NaN stays NaN. | correct | pandas documentation: pct_change, shift; E mutants reach test 1 (grade-all) |
| l1 | `screens[5].hints[1]` | The first `lookback` returns are NaN: there is no bar that far back. | correct | pandas documentation: pct_change, shift; E mutants reach test 1 (grade-all) |
| l1 | `screens[5].hints[2]` | `ret = close.pct_change(lookback)`, then `return np.sign(ret).fillna(0)`. | correct | pandas documentation: pct_change, shift; E mutants reach test 1 (grade-all) |
| l1 | `screens[5].feedback.correct` | The fast version agrees with the loop, bar for bar. | correct | pandas documentation: pct_change, shift; E mutants reach test 1 (grade-all) |
| l1 | `screens[5].feedback.generic` | Some tests failed. Take `np.sign(close.pct_change(lookback))` and replace the NaNs with 0. | correct | pandas documentation: pct_change, shift; E mutants reach test 1 (grade-all) |
| l1 | `screens[5].feedback.byKey.test-1` | Your targets differ on the hand series. Take `np.sign(close.pct_change(lookback))` with no shift, then `fil... | correct | pandas documentation: pct_change, shift; E mutants reach test 1 (grade-all); E: its named mistake first fails this test |
| l1 | `screens[5].explain.text` | One line does what the loop does in sixty calls. But the line can reach forward: `close.pct_change(lookback... | correct | pandas documentation: pct_change, shift; E mutants reach test 1 (grade-all) |
| l1 | `screens[6].prose` | Edge case. The rule now uses a 5-day lookback: the sign of the return from bar $t - 5$ to bar $t$. The cell... | correct | derivation: bar t needs bar t-5, so bars 0..4 have none |
| l1 | `screens[6].widget.answer` | key ['c0', 'c1', 'c2', 'c3', 'c4'] | correct | derivation: bar t needs bar t-5, so bars 0..4 have none |
| l1 | `screens[6].widget.wrong.four` | slip set ['c0', 'c1', 'c2', 'c3'] | correct | derivation: bar t needs bar t-5, so bars 0..4 have none |
| l1 | `screens[6].widget.wrong.six` | slip set ['c0', 'c1', 'c2', 'c3', 'c4', 'c5'] | correct | derivation: bar t needs bar t-5, so bars 0..4 have none |
| l1 | `screens[6].hints[0]` | At bar $t$ the rule needs the close at bar $t - 5$. | correct | derivation: bar t needs bar t-5, so bars 0..4 have none |
| l1 | `screens[6].hints[1]` | Bar 5 can look back to bar 0. Bar 4 would need bar −1. | correct | derivation: bar t needs bar t-5, so bars 0..4 have none |
| l1 | `screens[6].hints[2]` | Bars 0 to 4 have no 5-day return: five bars, target 0 each. | correct | derivation: bar t needs bar t-5, so bars 0..4 have none |
| l1 | `screens[6].feedback.correct` | Bars 0 to 4: five bars with no signal, each holding 0. | correct | derivation: bar t needs bar t-5, so bars 0..4 have none |
| l1 | `screens[6].feedback.generic` | Not quite right. Shade each bar that cannot reach five bars back. | correct | derivation: bar t needs bar t-5, so bars 0..4 have none |
| l1 | `screens[6].feedback.byKey.four` | You stopped at bar 3. Bar 4 needs the close at bar −1, which does not exist. | correct | derivation: bar t needs bar t-5, so bars 0..4 have none |
| l1 | `screens[6].feedback.byKey.six` | Bar 5 can use bar 0 as its start, so its 5-day return exists. | correct | derivation: bar t needs bar t-5, so bars 0..4 have none |
| l1 | `screens[6].explain.text` | The first `lookback` bars have no signal, so their target is 0, never NaN. A NaN target would spread throug... | correct | derivation: bar t needs bar t-5, so bars 0..4 have none |
| l1 | `screens[6].explain.canvas.caption` | Bars 0 to 4: no 5-day return yet. | correct | derivation: bar t needs bar t-5, so bars 0..4 have none |
| l1 | `screens[7].prose` | A colleague's rule: buy when the close is above `df["close"].rolling(5, center=True).mean()`. It backtests ... | correct | pandas documentation: rolling(center=True); C perturbation check: 5-bar window is t-2..t+2 |
| l1 | `screens[7].widget.answer` | key ['c5', 'c6', 'c7', 'c8', 'c9'] | correct | pandas documentation: rolling(center=True); C perturbation check: 5-bar window is t-2..t+2 |
| l1 | `screens[7].widget.wrong.trailing` | slip set ['c3', 'c4', 'c5', 'c6', 'c7'] | correct | pandas documentation: rolling(center=True); C perturbation check: 5-bar window is t-2..t+2 |
| l1 | `screens[7].hints[0]` | `center=True` puts the label in the middle of the window, not at its end. | correct | pandas documentation: rolling(center=True); C perturbation check: 5-bar window is t-2..t+2 |
| l1 | `screens[7].hints[1]` | A 5-bar window centred on bar 7 has two bars on each side. | correct | pandas documentation: rolling(center=True); C perturbation check: 5-bar window is t-2..t+2 |
| l1 | `screens[7].hints[2]` | Bars 5, 6, 7, 8 and 9. | correct | pandas documentation: rolling(center=True); C perturbation check: 5-bar window is t-2..t+2 |
| l1 | `screens[7].feedback.correct` | Bars 5 to 9: two of them are after bar 7. | correct | pandas documentation: rolling(center=True); C perturbation check: 5-bar window is t-2..t+2 |
| l1 | `screens[7].feedback.generic` | Not quite right. Put bar 7 in the middle of five bars. | correct | pandas documentation: rolling(center=True); C perturbation check: 5-bar window is t-2..t+2 |
| l1 | `screens[7].feedback.byKey.trailing` | You picked the trailing window, bars 3 to 7. With `center=True` pandas centres the window on bar 7, so it r... | correct | pandas documentation: rolling(center=True); C perturbation check: 5-bar window is t-2..t+2 |
| l1 | `screens[7].explain.text` | The centred mean at bar 7 averages bars 5 to 9, so the rule compares today with two closes it cannot have s... | correct | pandas documentation: rolling(center=True); C perturbation check: 5-bar window is t-2..t+2 |
| l1 | `screens[7].explain.canvas.caption` | Bars 8 and 9 are greyed: the loop never hands them over. | correct | pandas documentation: rolling(center=True); C perturbation check: 5-bar window is t-2..t+2 |
| l1 | `screens[8].prose` | You wrote both halves of the design. The rule is $\text{target}_t = f(\text{bar}_0, \ldots, \text{bar}_t)$,... | correct | design claim: the loop is the reference (Chan, Quantitative Trading (2009) ch. 3, look-ahead bias) |
| l1 | `screens[8].widget.options.ref` | KEY: It cannot see the future by construction, so it is the reference the fast version must match | correct | design claim: the loop is the reference (Chan, Quantitative Trading (2009) ch. 3, look-ahead bias) |
| l1 | `screens[8].widget.options.fast` | wrong option: It is faster on long histories | correct | design claim: the loop is the reference (Chan, Quantitative Trading (2009) ch. 3, look-ahead bias) |
| l1 | `screens[8].widget.options.fast.why` | You picked speed, but the loop is the slow one: it slices the history and calls `decide` once per bar. | correct | design claim: the loop is the reference (Chan, Quantitative Trading (2009) ch. 3, look-ahead bias) |
| l1 | `screens[8].widget.options.sharpe` | wrong option: It gives a more realistic, lower Sharpe ratio | correct | design claim: the loop is the reference (Chan, Quantitative Trading (2009) ch. 3, look-ahead bias) |
| l1 | `screens[8].widget.options.sharpe.why` | Run on the same honest rule, both give the same targets and so the same Sharpe. A difference means one of t... | correct | design claim: the loop is the reference (Chan, Quantitative Trading (2009) ch. 3, look-ahead bias) |
| l1 | `screens[8].widget.options.fill` | wrong option: It fills orders at better prices | correct | design claim: the loop is the reference (Chan, Quantitative Trading (2009) ch. 3, look-ahead bias) |
| l1 | `screens[8].widget.options.fill.why` | Neither version fills anything yet. Both only produce targets; fills come in lesson 5. | correct | design claim: the loop is the reference (Chan, Quantitative Trading (2009) ch. 3, look-ahead bias) |
| l1 | `screens[8].feedback.correct` | The loop is the honest reference; the fast version is checked against it. | correct | design claim: the loop is the reference (Chan, Quantitative Trading (2009) ch. 3, look-ahead bias) |
| l1 | `screens[8].feedback.generic` | Not quite right. Think about which version could read tomorrow by mistake. | correct | design claim: the loop is the reference (Chan, Quantitative Trading (2009) ch. 3, look-ahead bias) |
| l1 | `screens[8].explain.text` | The loop hands over bars 0 to `t` and nothing else, so no rule run through it can peek. The vectorised vers... | correct | design claim: the loop is the reference (Chan, Quantitative Trading (2009) ch. 3, look-ahead bias) |
| l1 | `screens[9].prose` | The loop's safety rests on one slice. Each candidate below runs without an error on a DataFrame of bars. | correct | derivation: iloc stops before its end |
| l1 | `screens[9].widget.options.right` | KEY: `bars.iloc[: t + 1]` | correct | derivation: iloc stops before its end |
| l1 | `screens[9].widget.options.lag` | wrong option: `bars.iloc[:t]` | correct | derivation: iloc stops before its end |
| l1 | `screens[9].widget.options.lag.why` | You left out bar `t` itself. Its close is known when we decide after the close, so this throws a day away a... | correct | derivation: iloc stops before its end |
| l1 | `screens[9].widget.options.ahead` | wrong option: `bars.iloc[: t + 2]` | correct | derivation: iloc stops before its end |
| l1 | `screens[9].widget.options.ahead.why` | You included bar `t + 1`, tomorrow's bar. The strategy would read tomorrow's close today. | correct | derivation: iloc stops before its end |
| l1 | `screens[9].widget.options.from` | wrong option: `bars.iloc[t:]` | correct | derivation: iloc stops before its end |
| l1 | `screens[9].widget.options.from.why` | You took bar `t` and everything after it: the whole future and none of the past. | correct | derivation: iloc stops before its end |
| l1 | `screens[9].hints[0]` | `iloc[a:b]` stops before position `b`. | correct | derivation: iloc stops before its end |
| l1 | `screens[9].hints[1]` | We want positions 0, 1, ..., `t`, so the stop is `t + 1`. | correct | derivation: iloc stops before its end |
| l1 | `screens[9].hints[2]` | `bars.iloc[: t + 1]` holds `t + 1` rows, ending at bar `t`. | correct | derivation: iloc stops before its end |
| l1 | `screens[9].feedback.correct` | Positions 0 to `t`: today included, tomorrow excluded. | correct | derivation: iloc stops before its end |
| l1 | `screens[9].feedback.generic` | Not quite right. Find the slice that ends exactly at bar `t`. | correct | derivation: iloc stops before its end |
| l1 | `screens[9].feedback.byKey.lag` | That slice is safe but late: it drops today's bar, which is known at the close. | correct | derivation: iloc stops before its end |
| l1 | `screens[9].feedback.byKey.ahead` | That slice reaches tomorrow: one row of look-ahead. | correct | derivation: iloc stops before its end |
| l1 | `screens[9].explain.text` | `iloc` stops before its end, so `: t + 1` ends at bar `t`. One less is a needless one-day lag; one more is ... | correct | derivation: iloc stops before its end |
| l1 | `screens[10].prose` | A desk's researcher prototypes a rule in vectorised pandas on five years of bars: annualised Sharpe 1.3. Be... | correct | Chan, Quantitative Trading (2009) ch. 3 lists look-ahead bias first |
| l1 | `screens[10].widget.options.right` | KEY: Trust the replay, and find where the vectorised code uses data the loop never hands over | correct | Chan, Quantitative Trading (2009) ch. 3 lists look-ahead bias first |
| l1 | `screens[10].widget.options.avg` | wrong option: Report the average, 0.85 | correct | Chan, Quantitative Trading (2009) ch. 3 lists look-ahead bias first |
| l1 | `screens[10].widget.options.avg.why` | You averaged a correct number with a wrong one. The two engines should agree exactly on the same rule; a ga... | correct | Chan, Quantitative Trading (2009) ch. 3 lists look-ahead bias first |
| l1 | `screens[10].widget.options.proto` | wrong option: Trust the prototype: the replay is slower and adds noise | correct | Chan, Quantitative Trading (2009) ch. 3 lists look-ahead bias first |
| l1 | `screens[10].widget.options.proto.why` | You treated the replay as noisy. With the same rule and data it is deterministic; it is lower because it ca... | correct | Chan, Quantitative Trading (2009) ch. 3 lists look-ahead bias first |
| l1 | `screens[10].widget.options.seed` | wrong option: Rerun both with a new random seed | correct | Chan, Quantitative Trading (2009) ch. 3 lists look-ahead bias first |
| l1 | `screens[10].widget.options.seed.why` | Neither engine is random. The same bars give the same targets every time, so a rerun gives 1.3 and 0.4 again. | correct | Chan, Quantitative Trading (2009) ch. 3 lists look-ahead bias first |
| l1 | `screens[10].hints[0]` | Both engines saw the same rule and the same bars. | correct | Chan, Quantitative Trading (2009) ch. 3 lists look-ahead bias first |
| l1 | `screens[10].hints[1]` | Only one of them can hand the rule a bar from the future. | correct | Chan, Quantitative Trading (2009) ch. 3 lists look-ahead bias first |
| l1 | `screens[10].hints[2]` | The replay is the reference. A higher prototype Sharpe points to a peek, such as a `shift(-1)` or a centred... | correct | Chan, Quantitative Trading (2009) ch. 3 lists look-ahead bias first |
| l1 | `screens[10].feedback.correct` | The replay is the reference; the gap is a bug to find. | correct | Chan, Quantitative Trading (2009) ch. 3 lists look-ahead bias first |
| l1 | `screens[10].feedback.generic` | Not quite right. Ask which engine could have read a bar it should not have. | correct | Chan, Quantitative Trading (2009) ch. 3 lists look-ahead bias first |
| l1 | `screens[10].feedback.byKey.avg` | Averaging hides the bug. Find the line where the two disagree. | correct | Chan, Quantitative Trading (2009) ch. 3 lists look-ahead bias first |
| l1 | `screens[10].feedback.byKey.proto` | Speed has nothing to do with it. The replay is lower because it cannot see ahead. | correct | Chan, Quantitative Trading (2009) ch. 3 lists look-ahead bias first |
| l1 | `screens[10].explain.text` | When an interviewer asks about an "event-driven backtester", they mean this loop: bars arrive one at a time... | correct | Chan, Quantitative Trading (2009) ch. 3 lists look-ahead bias first |
| l1 | `quiz[0].prose` | `run_loop` is at the very first bar, $t = 0$. | correct | iloc[:1] is one row; A |
| l1 | `quiz[0].widget.answer` | key 1 (tol 0) | correct | iloc[:1] is one row; A; key recomputed |
| l1 | `quiz[0].widget.accept` | 1: bar 0 itself. | correct | iloc[:1] is one row; A |
| l1 | `quiz[0].widget.wrong.zero` | slip zero = 0 (tol 0) | correct | iloc[:1] is one row; A; slip recomputed from its named mistake; window clear of the key (B) |
| l1 | `quiz[0].feedback.correct` | One row: bar 0. | correct | iloc[:1] is one row; A |
| l1 | `quiz[0].feedback.generic` | Not quite right. `bars.iloc[: 0 + 1]` holds one row. | correct | iloc[:1] is one row; A |
| l1 | `quiz[0].feedback.byKey.zero` | You left out bar 0 itself. Its close is known when we decide. | correct | iloc[:1] is one row; A |
| l1 | `quiz[0].explain.text` | `bars.iloc[:1]` is the first row alone. The strategy decides after bar 0's close with one bar of history. M... | correct | iloc[:1] is one row; A |
| l1 | `quiz[1].prose` | `vector_targets(close, 20)` runs on 1,260 daily bars. | correct | C: pct_change(20) has 20 NaN; A |
| l1 | `quiz[1].widget.answer` | key 20 (tol 0) | correct | C: pct_change(20) has 20 NaN; A; key recomputed |
| l1 | `quiz[1].widget.accept` | 20: bars 0 to 19. | correct | C: pct_change(20) has 20 NaN; A |
| l1 | `quiz[1].widget.wrong.nineteen` | slip nineteen = 19 (tol 0) | correct | C: pct_change(20) has 20 NaN; A; slip recomputed from its named mistake; window clear of the key (B) |
| l1 | `quiz[1].widget.wrong.twentyone` | slip twentyone = 21 (tol 0) | correct | C: pct_change(20) has 20 NaN; A; slip recomputed from its named mistake; window clear of the key (B) |
| l1 | `quiz[1].feedback.correct` | Bars 0 to 19 have no bar 20 days earlier. | correct | C: pct_change(20) has 20 NaN; A |
| l1 | `quiz[1].feedback.generic` | Not quite right. Bar $t$ needs bar $t - 20$. | correct | C: pct_change(20) has 20 NaN; A |
| l1 | `quiz[1].feedback.byKey.nineteen` | Bar 19 would need bar −1. It has no signal either. | correct | C: pct_change(20) has 20 NaN; A |
| l1 | `quiz[1].feedback.byKey.twentyone` | Bar 20 can use bar 0, so its return exists. | correct | C: pct_change(20) has 20 NaN; A |
| l1 | `quiz[1].explain.text` | `pct_change(20)` is NaN for bars 0 to 19 and defined from bar 20. Those 20 NaNs become targets of 0. A long... | correct | C: pct_change(20) has 20 NaN; A |
| l1 | `quiz[2].prose` | Four ways to compute a column from `close` in pandas. | correct | pandas documentation; C: centred 10 is t-5..t+4, trailing 10 is t-9..t |
| l1 | `quiz[2].widget.options.centre` | KEY: `close.rolling(10, center=True).mean()` | correct | pandas documentation; C: centred 10 is t-5..t+4, trailing 10 is t-9..t |
| l1 | `quiz[2].widget.options.trail` | wrong option: `close.rolling(10).mean()` | correct | pandas documentation; C: centred 10 is t-5..t+4, trailing 10 is t-9..t |
| l1 | `quiz[2].widget.options.trail.why` | A plain rolling window ends at bar $t$: it averages bars $t - 9$ to $t$. | correct | pandas documentation; C: centred 10 is t-5..t+4, trailing 10 is t-9..t |
| l1 | `quiz[2].widget.options.lag` | wrong option: `close.shift(1)` | correct | pandas documentation; C: centred 10 is t-5..t+4, trailing 10 is t-9..t |
| l1 | `quiz[2].widget.options.lag.why` | `shift(1)` moves yesterday's close down to today. It looks back, not ahead; `shift(-1)` would peek. | correct | pandas documentation; C: centred 10 is t-5..t+4, trailing 10 is t-9..t |
| l1 | `quiz[2].widget.options.exp` | wrong option: `close.expanding().mean()` | correct | pandas documentation; C: centred 10 is t-5..t+4, trailing 10 is t-9..t |
| l1 | `quiz[2].widget.options.exp.why` | An expanding mean averages bars 0 to $t$, everything so far and nothing after. | correct | pandas documentation; C: centred 10 is t-5..t+4, trailing 10 is t-9..t |
| l1 | `quiz[2].feedback.correct` | The centred window reaches four bars ahead. | correct | pandas documentation; C: centred 10 is t-5..t+4, trailing 10 is t-9..t |
| l1 | `quiz[2].feedback.generic` | Not quite right. Look for a window that does not end at bar $t$. | correct | pandas documentation; C: centred 10 is t-5..t+4, trailing 10 is t-9..t |
| l1 | `quiz[2].explain.text` | With `center=True` a 10-bar window at bar $t$ covers bars $t - 5$ to $t + 4$ in pandas. The other three end... | correct | pandas documentation; C: centred 10 is t-5..t+4, trailing 10 is t-9..t |
| l1 | `quiz[3].prose` | On `make_bars()`, your `vector_targets(close, 3)` and `run_loop` with the matching rule disagree on 337 of ... | correct | C recomputed: 337 of 1,260 disagree under shift(-1) |
| l1 | `quiz[3].widget.options.right` | KEY: The vectorised line reads a bar the loop never hands over, such as a `shift(-1)` | correct | C recomputed: 337 of 1,260 disagree under shift(-1) |
| l1 | `quiz[3].widget.options.float` | wrong option: Floating-point rounding in `pct_change` | correct | C recomputed: 337 of 1,260 disagree under shift(-1) |
| l1 | `quiz[3].widget.options.float.why` | Both compute the same division. Rounding cannot flip the sign of hundreds of returns. | correct | C recomputed: 337 of 1,260 disagree under shift(-1) |
| l1 | `quiz[3].widget.options.nan` | wrong option: The first three bars are NaN | correct | C recomputed: 337 of 1,260 disagree under shift(-1) |
| l1 | `quiz[3].widget.options.nan.why` | That explains at most three bars, not 337. | correct | C recomputed: 337 of 1,260 disagree under shift(-1) |
| l1 | `quiz[3].widget.options.slow` | wrong option: The loop ran out of time | correct | C recomputed: 337 of 1,260 disagree under shift(-1) |
| l1 | `quiz[3].widget.options.slow.why` | A slow loop is still a correct loop. It returns the same targets, just later. | correct | C recomputed: 337 of 1,260 disagree under shift(-1) |
| l1 | `quiz[3].feedback.correct` | Hundreds of disagreements mean a timing bug. | correct | C recomputed: 337 of 1,260 disagree under shift(-1) |
| l1 | `quiz[3].feedback.generic` | Not quite right. Think about what could change hundreds of targets at once. | correct | C recomputed: 337 of 1,260 disagree under shift(-1) |
| l1 | `quiz[3].explain.text` | The two should agree on every bar. A shift of one bar changes the target wherever the sign changes, which i... | correct | C recomputed: 337 of 1,260 disagree under shift(-1) |
| l1 | `summary.ideas[0]` | An event loop hands the strategy bars 0 to $t$, records its target and moves on, so it cannot read the future. | correct | restates s2 to s9 |
| l1 | `summary.ideas[1]` | A value is usable at bar $t$ only if it was known by then: today's bar yes, tomorrow's open and unpublished... | correct | restates s2 to s9 |
| l1 | `summary.ideas[2]` | The vectorised version is fast but one `shift(-1)` from peeking, so a test checks that it agrees with the l... | correct | restates s2 to s9 |
| l1 | `summary.formula` | \text{history}_t = (\text{bar}_0, \text{bar}_1, \ldots, \text{bar}_t) / In pandas: `bars.iloc[: t + 1]`. | correct | restates s2 to s9 |
| l1 | `summary.trap` | `rolling(5, center=True)` looks two bars ahead. Any window, shift or statistic must end at bar $t$. | correct | restates s2 to s9 |
| l2 | `screens[0].prose` | A research notebook starts by downloading five years of one share. Today it was re-run 40 times while the r... | correct | count of the log: one distinct request; A |
| l2 | `screens[0].canvas.lines` | [09:02] fetch AAPL 2019-01-02..2023-10-31 network 1.9 s / [09:05] fetch AAPL 2019-01-02..2023-10-31 network... | correct | count of the log: one distinct request; A |
| l2 | `screens[0].widget.answer` | key 1 (tol 0) | correct | count of the log: one distinct request; A; key recomputed |
| l2 | `screens[0].widget.accept` | 1: the data did not change between runs. | correct | count of the log: one distinct request; A |
| l2 | `screens[0].widget.wrong.all` | slip all = 40 (tol 0) | correct | count of the log: one distinct request; A; slip recomputed from its named mistake; window clear of the key (B) |
| l2 | `screens[0].widget.wrong.none` | slip none = 0 (tol 0) | correct | count of the log: one distinct request; A; slip recomputed from its named mistake; window clear of the key (B) |
| l2 | `screens[0].hints[0]` | Did 2019 to 2023 change between 09:02 and 15:47? | correct | count of the log: one distinct request; A |
| l2 | `screens[0].hints[1]` | Every line asks for the same ticker and the same dates. | correct | count of the log: one distinct request; A |
| l2 | `screens[0].hints[2]` | One download, saved, answers all 40 runs. | correct | count of the log: one distinct request; A |
| l2 | `screens[0].feedback.correct` | One download; the other 39 fetched the same bytes again. | correct | count of the log: one distinct request; A |
| l2 | `screens[0].feedback.generic` | Not quite right. Count the different requests, not the lines. | correct | count of the log: one distinct request; A |
| l2 | `screens[0].feedback.byKey.all` | Every run asked for the same ticker and dates. Past prices do not change between runs, so 39 were repeats. | correct | count of the log: one distinct request; A |
| l2 | `screens[0].feedback.byKey.none` | The first run has to get the data from somewhere: one download. | correct | count of the log: one distinct request; A |
| l2 | `screens[0].explain.text` | Past bars do not change, so one download could have served every run. Fetch once, write the frame to disk, ... | correct | count of the log: one distinct request; A |
| l2 | `screens[1].prose` | The same research script, now with a cache, run three times. The second run also adds a second share. Tap l... | correct | log read: lines 2 and 6 say network |
| l2 | `screens[1].canvas.lines` | $ python research.py / fetch AAPL ... network 1.9 s / write cache/AAPL.csv / $ python research.py | correct | log read: lines 2 and 6 say network |
| l2 | `screens[1].widget.answer` | key ['l2', 'l6'] | correct | log read: lines 2 and 6 say network |
| l2 | `screens[1].hints[0]` | Writing and reading a file happen on your own disk. | correct | log read: lines 2 and 6 say network |
| l2 | `screens[1].hints[1]` | Look for the word `network`. | correct | log read: lines 2 and 6 say network |
| l2 | `screens[1].hints[2]` | Lines 2 and 6: the first AAPL and the first MSFT. | correct | log read: lines 2 and 6 say network |
| l2 | `screens[1].feedback.correct` | Two downloads in three runs: one per share. | correct | log read: lines 2 and 6 say network |
| l2 | `screens[1].feedback.generic` | Not quite right. Mark only the lines that downloaded. | correct | log read: lines 2 and 6 say network |
| l2 | `screens[1].feedback.byKey.l3` | Writing `cache/AAPL.csv` is a local file write, not a download. | correct | log read: lines 2 and 6 say network |
| l2 | `screens[1].feedback.byKey.l5` | A cache hit reads the file in a hundredth of a second. No network. | correct | log read: lines 2 and 6 say network |
| l2 | `screens[1].feedback.byKey.l9` | A cache hit reads the file in a hundredth of a second. No network. | correct | log read: lines 2 and 6 say network |
| l2 | `screens[1].explain.text` | Each share is downloaded once, then read from disk on every later run. Adding MSFT cost one more download, ... | correct | log read: lines 2 and 6 say network |
| l2 | `screens[2].prose` | `fetch(ticker)` returns a DataFrame of bars with dates as the index. Save it as CSV, which needs nothing be... | correct | pandas documentation: read_csv(index_col, parse_dates), DataFrame.empty; E my mutants reach tests 1, 4 and 6 |
| l2 | `screens[2].canvas.lines` | >>> calls = []; f = counting_fetch(calls) / >>> a = cached_fetch("AAPL", f, d) # fetches / >>> b = cached_f... | correct | pandas documentation: read_csv(index_col, parse_dates), DataFrame.empty; E my mutants reach tests 1, 4 and 6 |
| l2 | `screens[2].widget.solution` | solution: return df | correct | pandas documentation: read_csv(index_col, parse_dates), DataFrame.empty; E my mutants reach tests 1, 4 and 6; solution passes, starter fails (grade-all --code; l8 under my runs) |
| l2 | `screens[2].widget.tests` | 9 hidden tests, e.g. len(calls) -> 1 | correct | pandas documentation: read_csv(index_col, parse_dates), DataFrame.empty; E my mutants reach tests 1, 4 and 6 |
| l2 | `screens[2].widget.how` | Check runs 9 hidden tests with `counting_fetch(calls)`, which is already defined: a fake download that reco... | correct | pandas documentation: read_csv(index_col, parse_dates), DataFrame.empty; E my mutants reach tests 1, 4 and 6 |
| l2 | `screens[2].hints[0]` | `os.path.exists(path)` says whether the file is there. | correct | pandas documentation: read_csv(index_col, parse_dates), DataFrame.empty; E my mutants reach tests 1, 4 and 6 |
| l2 | `screens[2].hints[1]` | Read with `pd.read_csv(path, index_col=0, parse_dates=True)`; write with `df.to_csv(path)`. | correct | pandas documentation: read_csv(index_col, parse_dates), DataFrame.empty; E my mutants reach tests 1, 4 and 6 |
| l2 | `screens[2].hints[2]` | After `df = fetch(ticker)`, add `if df.empty: return df` before writing. | correct | pandas documentation: read_csv(index_col, parse_dates), DataFrame.empty; E my mutants reach tests 1, 4 and 6 |
| l2 | `screens[2].feedback.correct` | One download per ticker, the same frame back, and no empty files. | correct | pandas documentation: read_csv(index_col, parse_dates), DataFrame.empty; E my mutants reach tests 1, 4 and 6 |
| l2 | `screens[2].feedback.generic` | Some tests failed. Return the file when it exists; otherwise fetch, and write only a frame that is not empty. | correct | pandas documentation: read_csv(index_col, parse_dates), DataFrame.empty; E my mutants reach tests 1, 4 and 6 |
| l2 | `screens[2].feedback.byKey.test-1` | Your function downloaded twice. Check for the file first and return it without calling `fetch`. | correct | pandas documentation: read_csv(index_col, parse_dates), DataFrame.empty; E my mutants reach tests 1, 4 and 6; E: its named mistake first fails this test |
| l2 | `screens[2].feedback.byKey.test-4` | The index came back as text. Pass `index_col=0, parse_dates=True` so the dates are dates again. | correct | pandas documentation: read_csv(index_col, parse_dates), DataFrame.empty; E my mutants reach tests 1, 4 and 6; E: its named mistake first fails this test |
| l2 | `screens[2].feedback.byKey.test-6` | An empty frame was written. Next time the cache would serve that empty file instead of trying again. | correct | pandas documentation: read_csv(index_col, parse_dates), DataFrame.empty; E my mutants reach tests 1, 4 and 6; E: its named mistake first fails this test |
| l2 | `screens[2].explain.text` | The empty-frame line is the edge case that matters. Without it one failed download is cached forever, and e... | correct | pandas documentation: read_csv(index_col, parse_dates), DataFrame.empty; E my mutants reach tests 1, 4 and 6 |
| l2 | `screens[3].prose` | The engine is ready for its first commit. The data vendor's API key sits in `.env`, which the script reads ... | correct | practice: secrets and rebuildable data stay out of git (git l12, pointer checked) |
| l2 | `screens[3].canvas.lines` | $ git status --short / ?? .env / ?? cache/ / ?? engine.py | correct | practice: secrets and rebuildable data stay out of git (git l12, pointer checked) |
| l2 | `screens[3].widget.answer` | key ['l2', 'l3'] | correct | practice: secrets and rebuildable data stay out of git (git l12, pointer checked) |
| l2 | `screens[3].hints[0]` | One holds a secret; one can be rebuilt from the network. | correct | practice: secrets and rebuildable data stay out of git (git l12, pointer checked) |
| l2 | `screens[3].hints[1]` | `.env` holds the key; `cache/` holds downloaded files. | correct | practice: secrets and rebuildable data stay out of git (git l12, pointer checked) |
| l2 | `screens[3].hints[2]` | Both go in `.gitignore`: `.env` and `cache/`. | correct | practice: secrets and rebuildable data stay out of git (git l12, pointer checked) |
| l2 | `screens[3].feedback.correct` | `.env` and `cache/` go in `.gitignore`. | correct | practice: secrets and rebuildable data stay out of git (git l12, pointer checked) |
| l2 | `screens[3].feedback.generic` | Not quite right. Keep out what is secret or can be rebuilt. | correct | practice: secrets and rebuildable data stay out of git (git l12, pointer checked) |
| l2 | `screens[3].feedback.byKey.l4` | `engine.py` is the code. It is exactly what the repository is for. | correct | practice: secrets and rebuildable data stay out of git (git l12, pointer checked) |
| l2 | `screens[3].feedback.byKey.l5` | Tests belong in the repository: they are how a reader knows the engine works. | correct | practice: secrets and rebuildable data stay out of git (git l12, pointer checked) |
| l2 | `screens[3].feedback.byKey.l6` | The README is the first thing a reader opens. Commit it. | correct | practice: secrets and rebuildable data stay out of git (git l12, pointer checked) |
| l2 | `screens[3].explain.text` | The cache is rebuilt by the first run, and vendor data is often not yours to publish, so `cache/` goes in `... | correct | practice: secrets and rebuildable data stay out of git (git l12, pointer checked) |
| l2 | `screens[4].prose` | Before anything uses a frame, check it: dates rising and unique, no missing closes, the high at or above bo... | correct | C recomputed: rows 3, 5, 7, 9, 10 break a check |
| l2 | `screens[4].canvas.rows` | table: 2019-01-02 100.05 100.21 98.70 99.59 2,424; 2019-01-03 99.87 101.29 99.50 100.28 2,670; 2019-01-04 9... | correct | C recomputed: rows 3, 5, 7, 9, 10 break a check |
| l2 | `screens[4].widget.answer` | key ['r3', 'r5', 'r7', 'r9', 'r10'] | correct | C recomputed: rows 3, 5, 7, 9, 10 break a check |
| l2 | `screens[4].widget.wrong.first-dup` | slip set ['r2', 'r5', 'r7', 'r9', 'r10'] | correct | C recomputed: rows 3, 5, 7, 9, 10 break a check |
| l2 | `screens[4].hints[0]` | Check each row for one rule at a time: date, close, high, low, volume. | correct | C recomputed: rows 3, 5, 7, 9, 10 break a check |
| l2 | `screens[4].hints[1]` | Row 7's high is below its open; row 9's low is above its open. | correct | C recomputed: rows 3, 5, 7, 9, 10 break a check |
| l2 | `screens[4].hints[2]` | Rows 3 (a repeated date), 5 (no close), 7, 9 and 10 (negative volume). | correct | C recomputed: rows 3, 5, 7, 9, 10 break a check |
| l2 | `screens[4].feedback.correct` | Five rows: a repeated date, a missing close, a high below the body, a low above it, and negative volume. | correct | C recomputed: rows 3, 5, 7, 9, 10 break a check |
| l2 | `screens[4].feedback.generic` | Not quite right. Test every row against each of the five checks. | correct | C recomputed: rows 3, 5, 7, 9, 10 break a check |
| l2 | `screens[4].feedback.byKey.first-dup` | Row 2 is the first 4 January and is fine on its own. The repeat in row 3 is the problem. | correct | C recomputed: rows 3, 5, 7, 9, 10 break a check |
| l2 | `screens[4].feedback.byKey.r4` | Row 4 skips 7 January, but one missing business day is not a gap worth stopping for. | correct | C recomputed: rows 3, 5, 7, 9, 10 break a check |
| l2 | `screens[4].feedback.byKey.r8` | Row 8's high, 99.47, is above both its open and its close. It passes. | correct | C recomputed: rows 3, 5, 7, 9, 10 break a check |
| l2 | `screens[4].explain.text` | Row 7's high of 97.70 is below its open of 97.75, which no real trade can produce. Row 9's low of 98.43 is ... | correct | C recomputed: rows 3, 5, 7, 9, 10 break a check |
| l2 | `screens[5].prose` | Return a sorted list of problem codes: `"dates-not-rising"`, `"duplicate-date"`, `"nan-close"`, `"high-belo... | correct | NumPy busday_count; C: gap is 8; E mutants reach tests 9, 12, 13 (grade-all) |
| l2 | `screens[5].canvas.lines` | >>> validate_bars(make_bars(30)) / [] / >>> validate_bars(planted("nan-close", "gap")) / ['gap', 'nan-close'] | correct | NumPy busday_count; C: gap is 8; E mutants reach tests 9, 12, 13 (grade-all) |
| l2 | `screens[5].widget.solution` | solution: return sorted(problems) | correct | NumPy busday_count; C: gap is 8; E mutants reach tests 9, 12, 13 (grade-all); solution passes, starter fails (grade-all --code; l8 under my runs) |
| l2 | `screens[5].widget.tests` | 13 hidden tests, e.g. validate_bars(make_bars(30)) -> [] | correct | NumPy busday_count; C: gap is 8; E mutants reach tests 9, 12, 13 (grade-all) |
| l2 | `screens[5].widget.how` | Check runs 13 hidden tests: clean `make_bars(30)`, `make_bars()` and a single bar, then `planted(...)` copi... | correct | NumPy busday_count; C: gap is 8; E mutants reach tests 9, 12, 13 (grade-all) |
| l2 | `screens[5].widget.mutants[0]` | mutant: gap check missing first fails test 9 | correct | NumPy busday_count; C: gap is 8; E mutants reach tests 9, 12, 13 (grade-all); replayed under Pyodide |
| l2 | `screens[5].widget.mutants[1]` | mutant: high compared with the close alone first fails test 12 | correct | NumPy busday_count; C: gap is 8; E mutants reach tests 9, 12, 13 (grade-all); replayed under Pyodide |
| l2 | `screens[5].widget.mutants[2]` | mutant: low compared with the close alone first fails test 13 | correct | NumPy busday_count; C: gap is 8; E mutants reach tests 9, 12, 13 (grade-all); replayed under Pyodide |
| l2 | `screens[5].hints[0]` | Each check is a boolean Series followed by `.any()`. | correct | NumPy busday_count; C: gap is 8; E mutants reach tests 9, 12, 13 (grade-all) |
| l2 | `screens[5].hints[1]` | `idx.duplicated().any()`, `df["close"].isna().any()`, and `top = df[["open", "close"]].max(axis=1)`. | correct | NumPy busday_count; C: gap is 8; E mutants reach tests 9, 12, 13 (grade-all) |
| l2 | `screens[5].hints[2]` | For the gap: `(np.busday_count(days[:-1], days[1:]) > 5).any()`. | correct | NumPy busday_count; C: gap is 8; E mutants reach tests 9, 12, 13 (grade-all) |
| l2 | `screens[5].feedback.correct` | Every planted problem is caught, and clean bars pass. | correct | NumPy busday_count; C: gap is 8; E mutants reach tests 9, 12, 13 (grade-all) |
| l2 | `screens[5].feedback.generic` | Some tests failed. Check each code on its own planted frame, and return `sorted(problems)`. | correct | NumPy busday_count; C: gap is 8; E mutants reach tests 9, 12, 13 (grade-all) |
| l2 | `screens[5].feedback.byKey.test-9` | The gap was missed. Seven business days are missing between two rows, so `busday_count` there is 8. | correct | NumPy busday_count; C: gap is 8; E mutants reach tests 9, 12, 13 (grade-all); E: its named mistake first fails this test |
| l2 | `screens[5].feedback.byKey.test-12` | An open above the high was missed. Compare the high with the larger of open and close, not with the close a... | correct | NumPy busday_count; C: gap is 8; E mutants reach tests 9, 12, 13 (grade-all); E: its named mistake first fails this test |
| l2 | `screens[5].feedback.byKey.test-13` | An open below the low was missed. Compare the low with the smaller of open and close, not with the close al... | correct | NumPy busday_count; C: gap is 8; E mutants reach tests 9, 12, 13 (grade-all); E: its named mistake first fails this test |
| l2 | `screens[5].explain.text` | Each code is a question a bad download can answer yes to. A function that returns codes, rather than raisin... | correct | NumPy busday_count; C: gap is 8; E mutants reach tests 9, 12, 13 (grade-all) |
| l2 | `screens[6].prose` | Last month you cached AAPL for 2019 to 2021 with your `cached_fetch`. Today you ask for 2019 to 2023. | correct | derivation: the key holds the ticker only |
| l2 | `screens[6].canvas.lines` | $ python research.py --start 2019-01-02 --end 2023-10-31 / cache hit cache/AAPL.csv 0.01 s / bars: 783 firs... | correct | derivation: the key holds the ticker only |
| l2 | `screens[6].widget.options.right` | KEY: The file is keyed by ticker only, so last month's 2019 to 2021 file answers | correct | derivation: the key holds the ticker only |
| l2 | `screens[6].widget.options.vendor` | wrong option: The vendor has no AAPL data after the end of 2021 | correct | derivation: the key holds the ticker only |
| l2 | `screens[6].widget.options.vendor.why` | You blamed the vendor, but the log shows no download at all: the cache answered before the network was asked. | correct | derivation: the key holds the ticker only |
| l2 | `screens[6].widget.options.nan` | wrong option: Rows with a missing close were dropped on reading | correct | derivation: the key holds the ticker only |
| l2 | `screens[6].widget.options.nan.why` | Dropping a few bad rows cannot remove two whole years. The file simply ends in 2021. | correct | derivation: the key holds the ticker only |
| l2 | `screens[6].widget.options.csv` | wrong option: Reading the CSV back lost the later rows | correct | derivation: the key holds the ticker only |
| l2 | `screens[6].widget.options.csv.why` | A CSV gives back what was written. The file was written last month, with last month's range. | correct | derivation: the key holds the ticker only |
| l2 | `screens[6].hints[0]` | Look at the second line: what did the run read? | correct | derivation: the key holds the ticker only |
| l2 | `screens[6].hints[1]` | The file name holds `AAPL` and nothing about dates. | correct | derivation: the key holds the ticker only |
| l2 | `screens[6].hints[2]` | Any AAPL request finds `cache/AAPL.csv`, whatever dates it asked for. | correct | derivation: the key holds the ticker only |
| l2 | `screens[6].feedback.correct` | The key ignored the dates, so a stale file answered a new question. | correct | derivation: the key holds the ticker only |
| l2 | `screens[6].feedback.generic` | Not quite right. Ask what the file name says about the request. | correct | derivation: the key holds the ticker only |
| l2 | `screens[6].feedback.byKey.vendor` | Nothing was downloaded: the cache hit came first. The vendor was never asked about 2022 or 2023. | correct | derivation: the key holds the ticker only |
| l2 | `screens[6].explain.text` | A cache key must hold everything that changes the answer. Keyed by ticker alone, the file from the first re... | correct | derivation: the key holds the ticker only |
| l2 | `screens[7].prose` | The rule behind every cache you wrote: same key, same data. So the key must name every input that changes t... | correct | derivation: a key that changes every run never matches |
| l2 | `screens[7].widget.options.right` | KEY: No later run ever finds its file, so every run downloads again | correct | derivation: a key that changes every run never matches |
| l2 | `screens[7].widget.options.safe` | wrong option: The cache becomes safer and just as fast | correct | derivation: a key that changes every run never matches |
| l2 | `screens[7].widget.options.safe.why` | You treated more in the key as always safer. A key that changes every run never matches, so the cache never... | correct | derivation: a key that changes every run never matches |
| l2 | `screens[7].widget.options.stale` | wrong option: Stale files are served more often | correct | derivation: a key that changes every run never matches |
| l2 | `screens[7].widget.options.stale.why` | The opposite: no file is ever reused, stale or not. | correct | derivation: a key that changes every run never matches |
| l2 | `screens[7].feedback.correct` | Too little in the key serves stale data; too much never hits. | correct | derivation: a key that changes every run never matches |
| l2 | `screens[7].feedback.generic` | Not quite right. Think about whether a later run can ever produce the same name. | correct | derivation: a key that changes every run never matches |
| l2 | `screens[7].explain.text` | The key should change exactly when the answer would. Ticker and dates change the bars; the time of the down... | correct | derivation: a key that changes every run never matches |
| l2 | `screens[8].prose` | Extend `cached_fetch` with optional `start` and `end`. When either is given, they go into the file name and... | correct | E mutants reach tests 1, 7, 9 (grade-all) |
| l2 | `screens[8].canvas.lines` | >>> cached_fetch("AAPL", f, d, start="2019-01-02", end="2021-12-31") / >>> cached_fetch("AAPL", f, d, start... | correct | E mutants reach tests 1, 7, 9 (grade-all) |
| l2 | `screens[8].widget.solution` | solution: return df | correct | E mutants reach tests 1, 7, 9 (grade-all); solution passes, starter fails (grade-all --code; l8 under my runs) |
| l2 | `screens[8].widget.tests` | 9 hidden tests, e.g. sorted(os.listdir(d)) -> ['AAPL_2019-01-02_2021-12-31.csv', 'AAPL_2019-01-02_2023-10-3... | correct | E mutants reach tests 1, 7, 9 (grade-all) |
| l2 | `screens[8].widget.how` | Check runs 9 hidden tests with two fakes that are already defined: `ranged_fetch(calls)`, whose `fetch(tick... | correct | E mutants reach tests 1, 7, 9 (grade-all) |
| l2 | `screens[8].widget.mutants[0]` | mutant: dates not in the file name first fails test 1 | correct | E mutants reach tests 1, 7, 9 (grade-all); replayed under Pyodide |
| l2 | `screens[8].widget.mutants[1]` | mutant: undated call writes AAPL_None_None.csv first fails test 7 | correct | E mutants reach tests 1, 7, 9 (grade-all); replayed under Pyodide |
| l2 | `screens[8].widget.mutants[2]` | mutant: dates in the name but never passed to fetch first fails test 9 | correct | E mutants reach tests 1, 7, 9 (grade-all); replayed under Pyodide |
| l2 | `screens[8].hints[0]` | Two lines change: the name and the call. | correct | E mutants reach tests 1, 7, 9 (grade-all) |
| l2 | `screens[8].hints[1]` | `name = f"{ticker}_{start}_{end}.csv" if dated else f"{ticker}.csv"`. | correct | E mutants reach tests 1, 7, 9 (grade-all) |
| l2 | `screens[8].hints[2]` | `df = fetch(ticker, start, end) if dated else fetch(ticker)`. | correct | E mutants reach tests 1, 7, 9 (grade-all) |
| l2 | `screens[8].feedback.correct` | Two ranges, two files, and the 2023 request ends in 2023. | correct | E mutants reach tests 1, 7, 9 (grade-all) |
| l2 | `screens[8].feedback.generic` | Some tests failed. Build the name from ticker, start and end when dated, and pass the dates to `fetch`. | correct | E mutants reach tests 1, 7, 9 (grade-all) |
| l2 | `screens[8].feedback.byKey.test-1` | Both requests wrote the same file: the dates are not in the file name yet. | correct | E mutants reach tests 1, 7, 9 (grade-all); E: its named mistake first fails this test |
| l2 | `screens[8].feedback.byKey.test-7` | Undated calls must still write `AAPL.csv`, so code from earlier screens keeps working. | correct | E mutants reach tests 1, 7, 9 (grade-all); E: its named mistake first fails this test |
| l2 | `screens[8].feedback.byKey.test-9` | The 2019 to 2021 request came back ending in 2023. Pass `start` and `end` on to `fetch`. | correct | E mutants reach tests 1, 7, 9 (grade-all); E: its named mistake first fails this test |
| l2 | `screens[8].explain.text` | The 2021 file and the 2023 file now sit side by side, and each request finds its own. The old call without ... | correct | E mutants reach tests 1, 7, 9 (grade-all) |
| l2 | `screens[9].prose` | In level 4 the seeded bars are replaced by real ones with this same function, through `fetch = lambda t, s,... | correct | yfinance documentation (auto_adjust; Close is split-adjusted, Adj Close also dividend-adjusted) |
| l2 | `screens[9].widget.options.right` | KEY: One cache was filled by a yfinance version that adjusted prices for dividends and splits by default, t... | correct | yfinance documentation (auto_adjust; Close is split-adjusted, Adj Close also dividend-adjusted) |
| l2 | `screens[9].widget.options.revise` | wrong option: The exchange revised its 2019 prices | correct | yfinance documentation (auto_adjust; Close is split-adjusted, Adj Close also dividend-adjusted) |
| l2 | `screens[9].widget.options.revise.why` | Exchanges do not rewrite five-year-old trades. A few per cent across a whole year points to an adjustment. | correct | yfinance documentation (auto_adjust; Close is split-adjusted, Adj Close also dividend-adjusted) |
| l2 | `screens[9].widget.options.csv` | wrong option: CSV rounding | correct | yfinance documentation (auto_adjust; Close is split-adjusted, Adj Close also dividend-adjusted) |
| l2 | `screens[9].widget.options.csv.why` | A CSV keeps every digit pandas writes. Rounding cannot move prices by per cents. | correct | yfinance documentation (auto_adjust; Close is split-adjusted, Adj Close also dividend-adjusted) |
| l2 | `screens[9].widget.options.tz` | wrong option: A time-zone shift in the dates | correct | yfinance documentation (auto_adjust; Close is split-adjusted, Adj Close also dividend-adjusted) |
| l2 | `screens[9].widget.options.tz.why` | A time-zone slip moves a bar by a day, not every close by the same few per cent. | correct | yfinance documentation (auto_adjust; Close is split-adjusted, Adj Close also dividend-adjusted) |
| l2 | `screens[9].hints[0]` | Prices that differ by a smooth few per cent look scaled, not wrong. | correct | yfinance documentation (auto_adjust; Close is split-adjusted, Adj Close also dividend-adjusted) |
| l2 | `screens[9].hints[1]` | Dividends and splits rescale past prices when adjusted. | correct | yfinance documentation (auto_adjust; Close is split-adjusted, Adj Close also dividend-adjusted) |
| l2 | `screens[9].hints[2]` | `auto_adjust`'s default has changed between yfinance versions, so the two caches hold different kinds of pr... | correct | yfinance documentation (auto_adjust; Close is split-adjusted, Adj Close also dividend-adjusted) |
| l2 | `screens[9].feedback.correct` | Set `auto_adjust` explicitly, and put it in the cache key. | correct | yfinance documentation (auto_adjust; Close is split-adjusted, Adj Close also dividend-adjusted) |
| l2 | `screens[9].feedback.generic` | Not quite right. Think about what would rescale every old close at once. | correct | yfinance documentation (auto_adjust; Close is split-adjusted, Adj Close also dividend-adjusted) |
| l2 | `screens[9].explain.text` | `auto_adjust`'s default has changed between yfinance versions, so the same call can return raw or adjusted ... | imprecise | yfinance Close with auto_adjust=False is split-adjusted, not raw (yfinance documentation; Yahoo historical data note) (finding 7) |
| l2 | `quiz[0].prose` | A download fails and `fetch` returns an empty DataFrame. | correct | derivation from s2 |
| l2 | `quiz[0].widget.options.right` | KEY: Return it without writing a file, so the next run tries again | correct | derivation from s2 |
| l2 | `quiz[0].widget.options.write` | wrong option: Write it like any other frame | correct | derivation from s2 |
| l2 | `quiz[0].widget.options.write.why` | Then every later run reads the empty file as a cache hit and never downloads again. | correct | derivation from s2 |
| l2 | `quiz[0].widget.options.raise` | wrong option: Delete the whole cache folder | correct | derivation from s2 |
| l2 | `quiz[0].widget.options.raise.why` | The other files are good. One failed ticker says nothing about them. | correct | derivation from s2 |
| l2 | `quiz[0].feedback.correct` | A failure is never cached. | correct | derivation from s2 |
| l2 | `quiz[0].feedback.generic` | Not quite right. Think about the next run. | correct | derivation from s2 |
| l2 | `quiz[0].explain.text` | Caching the empty frame would turn one bad minute into a permanent hole in the data. Returning it unwritten... | correct | derivation from s2 |
| l2 | `quiz[1].prose` | A dated cache (ticker, start and end in the key) starts empty. Requests in order: AAPL 2019 to 2021, AAPL 2... | correct | count of distinct keys; A |
| l2 | `quiz[1].widget.answer` | key 3 (tol 0) | correct | count of distinct keys; A; key recomputed |
| l2 | `quiz[1].widget.accept` | 3: one per different key. | correct | count of distinct keys; A |
| l2 | `quiz[1].widget.wrong.tickers` | slip tickers = 2 (tol 0) | correct | count of distinct keys; A; slip recomputed from its named mistake; window clear of the key (B) |
| l2 | `quiz[1].widget.wrong.all` | slip all = 5 (tol 0) | correct | count of distinct keys; A; slip recomputed from its named mistake; window clear of the key (B) |
| l2 | `quiz[1].feedback.correct` | Three different keys, three downloads. | correct | count of distinct keys; A |
| l2 | `quiz[1].feedback.generic` | Not quite right. Count the different (ticker, start, end) triples. | correct | count of distinct keys; A |
| l2 | `quiz[1].feedback.byKey.tickers` | You counted tickers. With dates in the key, the two AAPL ranges are different files. | correct | count of distinct keys; A |
| l2 | `quiz[1].feedback.byKey.all` | The last two requests repeat earlier keys, so they are cache hits. | correct | count of distinct keys; A |
| l2 | `quiz[1].explain.text` | The keys are AAPL 2019 to 2021, AAPL 2019 to 2023 and MSFT 2019 to 2023. The fourth and fifth requests repe... | correct | count of distinct keys; A |
| l2 | `quiz[2].prose` | In a frame of daily bars, one row is dated Friday 6 March 2020 and the next Friday 20 March 2020. | correct | C: busday_count 6 to 20 March 2020 = 10, both Fridays |
| l2 | `quiz[2].widget.options.right` | KEY: `"gap"` | correct | C: busday_count 6 to 20 March 2020 = 10, both Fridays |
| l2 | `quiz[2].widget.options.dup` | wrong option: `"duplicate-date"` | correct | C: busday_count 6 to 20 March 2020 = 10, both Fridays |
| l2 | `quiz[2].widget.options.dup.why` | The two dates are different. A duplicate is the same date twice. | correct | C: busday_count 6 to 20 March 2020 = 10, both Fridays |
| l2 | `quiz[2].widget.options.rise` | wrong option: `"dates-not-rising"` | correct | C: busday_count 6 to 20 March 2020 = 10, both Fridays |
| l2 | `quiz[2].widget.options.rise.why` | 20 March is after 6 March, so the dates still rise. | correct | C: busday_count 6 to 20 March 2020 = 10, both Fridays |
| l2 | `quiz[2].widget.options.none` | wrong option: Nothing: weekends are allowed | correct | C: busday_count 6 to 20 March 2020 = 10, both Fridays |
| l2 | `quiz[2].widget.options.none.why` | Weekends are skipped, but this is two weeks: 10 business days. | correct | C: busday_count 6 to 20 March 2020 = 10, both Fridays |
| l2 | `quiz[2].feedback.correct` | 10 business days apart, more than 5. | correct | C: busday_count 6 to 20 March 2020 = 10, both Fridays |
| l2 | `quiz[2].feedback.generic` | Not quite right. Count the business days between the two dates. | correct | C: busday_count 6 to 20 March 2020 = 10, both Fridays |
| l2 | `quiz[2].explain.text` | `np.busday_count` from 6 March to 20 March is 10. Nine trading days are missing, so a backtest would jump a... | correct | C: busday_count 6 to 20 March 2020 = 10, both Fridays |
| l2 | `quiz[3].prose` | Your project folder holds `engine.py`, `tests/`, `README.md`, `RESULTS.md`, `cache/` and `.env` with the ve... | correct | restates s3 |
| l2 | `quiz[3].widget.options.right` | KEY: `cache/` and `.env` | correct | restates s3 |
| l2 | `quiz[3].widget.options.env` | wrong option: Only `.env` | correct | restates s3 |
| l2 | `quiz[3].widget.options.env.why` | The key must stay out, but so should the cache: it is rebuilt by the first run and vendor data is often not... | correct | restates s3 |
| l2 | `quiz[3].widget.options.tests` | wrong option: `cache/`, `.env` and `tests/` | correct | restates s3 |
| l2 | `quiz[3].widget.options.tests.why` | Tests are part of the project. A reader wants to run them. | correct | restates s3 |
| l2 | `quiz[3].feedback.correct` | Secrets and rebuildable data stay out. | correct | restates s3 |
| l2 | `quiz[3].feedback.generic` | Not quite right. Keep out what is secret or can be rebuilt. | correct | restates s3 |
| l2 | `quiz[3].explain.text` | The repository holds code, tests, the README and the results note. The cache is rebuilt by running the code... | correct | restates s3 |
| l2 | `summary.ideas[0]` | Fetch once, write to disk, read the file after that: one download per question, and no rate limits. | correct | restates s2 to s9 |
| l2 | `summary.ideas[1]` | A cache key names every input that changes the data: ticker, start and end. Too little serves stale files; ... | correct | restates s2 to s9 |
| l2 | `summary.ideas[2]` | Validate a frame before anything uses it, and never cache an empty download. The cache folder and API keys ... | correct | restates s2 to s9 |
| l2 | `summary.formula` | \text{key} = (\text{ticker}, \text{start}, \text{end}) / Add any setting that changes the answer, such as `... | correct | restates s2 to s9 |
| l2 | `summary.trap` | A cache keyed by ticker alone answers a 2019 to 2023 request with last month's 2019 to 2021 file, silently. | correct | restates s2 to s9 |
| l3 | `screens[0].prose` | Left: a signal over 20 days, from −1 (fully short) to +1 (fully long). Right: the holding it implies for a ... | correct | arithmetic: 0.4 x 10,000 - 0.25 x 10,000; A |
| l3 | `screens[0].widget.answer` | key 1500 (tol 0) | correct | arithmetic: 0.4 x 10,000 - 0.25 x 10,000; A; key recomputed |
| l3 | `screens[0].widget.accept` | 1,500: from 2,500 shares to 4,000. | correct | arithmetic: 0.4 x 10,000 - 0.25 x 10,000; A |
| l3 | `screens[0].widget.wrong.target` | slip target = 4000 (tol 0) | correct | arithmetic: 0.4 x 10,000 - 0.25 x 10,000; A; slip recomputed from its named mistake; window clear of the key (B) |
| l3 | `screens[0].widget.wrong.signal` | slip signal = 0.4 (tol 0.001) | correct | arithmetic: 0.4 x 10,000 - 0.25 x 10,000; A; slip recomputed from its named mistake; window clear of the key (B) |
| l3 | `screens[0].hints[0]` | On day 8 the engine already holds the day-8 position. | correct | arithmetic: 0.4 x 10,000 - 0.25 x 10,000; A |
| l3 | `screens[0].hints[1]` | Day 8: 0.25 × 10,000 = 2,500 shares. Day 9: 4,000. | correct | arithmetic: 0.4 x 10,000 - 0.25 x 10,000; A |
| l3 | `screens[0].hints[2]` | 4,000 − 2,500 = 1,500 shares. | correct | arithmetic: 0.4 x 10,000 - 0.25 x 10,000; A |
| l3 | `screens[0].feedback.correct` | 1,500 shares: the gap between what we hold and what we want. | correct | arithmetic: 0.4 x 10,000 - 0.25 x 10,000; A |
| l3 | `screens[0].feedback.generic` | Not quite right. Work out the holding on day 8 and on day 9, then subtract. | correct | arithmetic: 0.4 x 10,000 - 0.25 x 10,000; A |
| l3 | `screens[0].feedback.byKey.target` | 4,000 is what we want to hold. We already own 2,500, so buying 4,000 more would leave us with 6,500. | correct | arithmetic: 0.4 x 10,000 - 0.25 x 10,000; A |
| l3 | `screens[0].feedback.byKey.signal` | 0.4 is the opinion, not a number of shares. Scale it by 10,000 first. | correct | arithmetic: 0.4 x 10,000 - 0.25 x 10,000; A |
| l3 | `screens[0].explain.text` | You turned one number into three. The **signal** is an opinion, +0.4, and the **target position** is how mu... | correct | arithmetic: 0.4 x 10,000 - 0.25 x 10,000; A |
| l3 | `screens[1].prose` | The book still holds 2,500 shares. Move the signal and watch each layer follow. The target is the signal ti... | correct | arithmetic: -5,000 - 2,500; A |
| l3 | `screens[1].canvas.caption` | {{round(s * 10000) - 2500 > 0 ? 'Buy ' + fixed(round(s * 10000) - 2500, 0) + ' shares' : (round(s * 10000) ... | correct | arithmetic: -5,000 - 2,500; A |
| l3 | `screens[1].canvas.rows` | table: Signal 0.40; Target (shares) 4000; Holding now 2500; Order (shares) 1500 | correct | arithmetic: -5,000 - 2,500; A |
| l3 | `screens[1].widget.answer` | key -7500 (tol 0) | correct | arithmetic: -5,000 - 2,500; A; key recomputed |
| l3 | `screens[1].widget.accept` | −7,500: from +2,500 to −5,000. | correct | arithmetic: -5,000 - 2,500; A |
| l3 | `screens[1].widget.wrong.target` | slip target = -5000 (tol 0) | correct | arithmetic: -5,000 - 2,500; A; slip recomputed from its named mistake; window clear of the key (B) |
| l3 | `screens[1].widget.wrong.sign` | slip sign = 7500 (tol 0) | correct | arithmetic: -5,000 - 2,500; A; slip recomputed from its named mistake; window clear of the key (B) |
| l3 | `screens[1].hints[0]` | Read the order row at a signal of −0.50. | correct | arithmetic: -5,000 - 2,500; A |
| l3 | `screens[1].hints[1]` | The target is −5,000; the book holds +2,500. | correct | arithmetic: -5,000 - 2,500; A |
| l3 | `screens[1].hints[2]` | −5,000 − 2,500 = −7,500: sell 7,500. | correct | arithmetic: -5,000 - 2,500; A |
| l3 | `screens[1].feedback.correct` | Sell 7,500: close the 2,500 long and open a 5,000 short. | correct | arithmetic: -5,000 - 2,500; A |
| l3 | `screens[1].feedback.generic` | Not quite right. The order is the target minus the holding. | correct | arithmetic: -5,000 - 2,500; A |
| l3 | `screens[1].feedback.byKey.target` | −5,000 is the target. The book is long 2,500, so it must sell those first: 7,500 in all. | correct | arithmetic: -5,000 - 2,500; A |
| l3 | `screens[1].feedback.byKey.sign` | Right size, wrong side. Going from long to short is a sale, so the order is negative. | correct | arithmetic: -5,000 - 2,500; A |
| l3 | `screens[1].explain.text` | The order crosses zero in one trade: sell the 2,500 we hold and 5,000 more. A slider move changes the signa... | correct | arithmetic: -5,000 - 2,500; A |
| l3 | `screens[2].prose` | Every backtest engine, and every live trading system, is one chain. The bars come in at one end; the portfo... | correct | pipeline definition; the order line itself reads target and holding |
| l3 | `screens[2].widget.answer` | key ['data', 'signal', 'target', 'order', 'fill', 'port'] | correct | pipeline definition; the order line itself reads target and holding |
| l3 | `screens[2].widget.lines.data` | Data: validated daily bars | correct | pipeline definition; the order line itself reads target and holding |
| l3 | `screens[2].widget.lines.signal` | Signal: an opinion from −1 to +1 | correct | pipeline definition; the order line itself reads target and holding |
| l3 | `screens[2].widget.lines.target` | Target: shares we want to hold, after sizing and limits | correct | pipeline definition; the order line itself reads target and holding |
| l3 | `screens[2].widget.lines.order` | Order: target minus current holding | correct | pipeline definition; the order line itself reads target and holding |
| l3 | `screens[2].widget.lines.fill` | Fill: the price and quantity actually traded | correct | pipeline definition; the order line itself reads target and holding |
| l3 | `screens[2].widget.lines.port` | Portfolio: cash, shares and equity | correct | pipeline definition; the order line itself reads target and holding |
| l3 | `screens[2].hints[0]` | Each layer needs the one before it as input. | correct | pipeline definition; the order line itself reads target and holding |
| l3 | `screens[2].hints[1]` | An order needs both a target and the current holding. | correct | pipeline definition; the order line itself reads target and holding |
| l3 | `screens[2].hints[2]` | Data, signal, target, order, fill, portfolio. | correct | pipeline definition; the order line itself reads target and holding |
| l3 | `screens[2].feedback.correct` | Data, signal, target, order, fill, portfolio. | correct | pipeline definition; the order line itself reads target and holding |
| l3 | `screens[2].feedback.generic` | Not quite right. Ask what each layer needs to exist before it can run. | correct | pipeline definition; the order line itself reads target and holding |
| l3 | `screens[2].explain.text` | Each layer reads only the one before it. The signal never knows how many shares we hold; the order never kn... | imprecise | the order layer reads the target and the holding, as its own line and hint 2 say (finding 8) |
| l3 | `screens[3].prose` | First box after the data. In lesson 1 your `vector_targets` returned a sign and called it a target. Here th... | correct | E mutant reaches test 1 (grade-all) |
| l3 | `screens[3].canvas.lines` | >>> momentum_signal(pd.Series([100, 102, 101, 101, 104.0]), 1).tolist() / [0.0, 1.0, -1.0, 0.0, 1.0] | correct | E mutant reaches test 1 (grade-all) |
| l3 | `screens[3].widget.solution` | solution: return np.sign(close.pct_change(lookback)).fillna(0) | correct | E mutant reaches test 1 (grade-all); solution passes, starter fails (grade-all --code; l8 under my runs) |
| l3 | `screens[3].widget.tests` | 6 hidden tests, e.g. momentum_signal(pd.Series([100, 102, 101, 101, 104.0]), 1).tolist() -> [0.0, 1.0, -1.0... | correct | E mutant reaches test 1 (grade-all) |
| l3 | `screens[3].widget.how` | Check runs 6 hidden tests: a five-bar hand series at lookbacks 1 and 3, `make_bars(40)` (already defined) a... | correct | E mutant reaches test 1 (grade-all) |
| l3 | `screens[3].widget.mutants[0]` | mutant: NaN signals left in first fails test 1 | correct | E mutant reaches test 1 (grade-all); replayed under Pyodide |
| l3 | `screens[3].hints[0]` | The same line as lesson 1's `vector_targets`. | correct | E mutant reaches test 1 (grade-all) |
| l3 | `screens[3].hints[1]` | `close.pct_change(lookback)` is NaN for the first `lookback` bars. | correct | E mutant reaches test 1 (grade-all) |
| l3 | `screens[3].hints[2]` | `return np.sign(close.pct_change(lookback)).fillna(0)`. | correct | E mutant reaches test 1 (grade-all) |
| l3 | `screens[3].feedback.correct` | The signal layer: sign only, dated like the bars. | correct | E mutant reaches test 1 (grade-all) |
| l3 | `screens[3].feedback.generic` | Some tests failed. Take the sign of `close.pct_change(lookback)` and fill the NaNs with 0. | correct | E mutant reaches test 1 (grade-all) |
| l3 | `screens[3].feedback.byKey.test-1` | Check the first bar. A bar with no history yet has no opinion, so its signal is 0, not NaN. | correct | E mutant reaches test 1 (grade-all); E: its named mistake first fails this test |
| l3 | `screens[3].explain.text` | Keeping the dates as the index matters for the next layers: a target or an order always belongs to a bar. T... | correct | E mutant reaches test 1 (grade-all) |
| l3 | `screens[4].prose` | Seven days of targets for one share. The engine starts flat. Each day it trades only the difference between... | correct | A table recomputed with orders_from_targets |
| l3 | `screens[4].widget.rows` | keys [0, 4000, 0, 6000, -20000, 0, 10000] | correct | A table recomputed with orders_from_targets; cells recomputed |
| l3 | `screens[4].hints[0]` | Order = today's target − yesterday's target. | correct | A table recomputed with orders_from_targets |
| l3 | `screens[4].hints[1]` | Day 4 goes from +10,000 to −10,000. | correct | A table recomputed with orders_from_targets |
| l3 | `screens[4].hints[2]` | 0, 4,000, 0, 6,000, −20,000, 0, 10,000. | correct | A table recomputed with orders_from_targets |
| l3 | `screens[4].feedback.correct` | Unchanged targets trade nothing, and the flip trades twice the position. | correct | A table recomputed with orders_from_targets |
| l3 | `screens[4].feedback.generic` | Not quite right. Subtract yesterday's target from today's, starting from 0. | correct | A table recomputed with orders_from_targets |
| l3 | `screens[4].explain.text` | Day 4's flip from long 10,000 to short 10,000 is an order of 20,000 shares: twice the position, and twice t... | correct | A table recomputed with orders_from_targets |
| l3 | `screens[5].prose` | Now the sizing box. Turn signals into whole shares: signal times `max_units`, rounded. A signal above 1 or ... | correct | NumPy round (half to even), astype(int) truncates; E mutants reach tests 1, 2, 4 (grade-all; fix-pass) |
| l3 | `screens[5].canvas.lines` | >>> target_positions(pd.Series([0.4, -1, np.nan, 1.7]), 10_000).tolist() / [4000, -10000, 0, 10000] | correct | NumPy round (half to even), astype(int) truncates; E mutants reach tests 1, 2, 4 (grade-all; fix-pass) |
| l3 | `screens[5].widget.solution` | solution: return np.round(s * max_units).astype(int) | correct | NumPy round (half to even), astype(int) truncates; E mutants reach tests 1, 2, 4 (grade-all; fix-pass); solution passes, starter fails (grade-all --code; l8 under my runs) |
| l3 | `screens[5].widget.tests` | 6 hidden tests, e.g. target_positions(pd.Series([0.4, -1, np.nan, 1.7]), 10_000).tolist() -> [4000, -10000,... | correct | NumPy round (half to even), astype(int) truncates; E mutants reach tests 1, 2, 4 (grade-all; fix-pass) |
| l3 | `screens[5].widget.how` | Check runs 6 hidden tests on short signal lists: values inside ±1, beyond it, NaN, and sizes that need roun... | correct | NumPy round (half to even), astype(int) truncates; E mutants reach tests 1, 2, 4 (grade-all; fix-pass) |
| l3 | `screens[5].widget.mutants[0]` | mutant: no cap at ±1 first fails test 1 | correct | NumPy round (half to even), astype(int) truncates; E mutants reach tests 1, 2, 4 (grade-all; fix-pass); replayed under Pyodide |
| l3 | `screens[5].widget.mutants[1]` | mutant: truncated towards zero with astype(int) first fails test 2 | correct | NumPy round (half to even), astype(int) truncates; E mutants reach tests 1, 2, 4 (grade-all; fix-pass); replayed under Pyodide |
| l3 | `screens[5].widget.mutants[2]` | mutant: rounded down with np.floor first fails test 4 | correct | NumPy round (half to even), astype(int) truncates; E mutants reach tests 1, 2, 4 (grade-all; fix-pass); replayed under Pyodide |
| l3 | `screens[5].hints[0]` | Three steps: fill NaN with 0, clip to −1 and 1, then scale and round. | correct | NumPy round (half to even), astype(int) truncates; E mutants reach tests 1, 2, 4 (grade-all; fix-pass) |
| l3 | `screens[5].hints[1]` | `s.fillna(0).clip(-1, 1)`. | correct | NumPy round (half to even), astype(int) truncates; E mutants reach tests 1, 2, 4 (grade-all; fix-pass) |
| l3 | `screens[5].hints[2]` | `return np.round(s.fillna(0).clip(-1, 1) * max_units).astype(int)`. | correct | NumPy round (half to even), astype(int) truncates; E mutants reach tests 1, 2, 4 (grade-all; fix-pass) |
| l3 | `screens[5].feedback.correct` | Whole shares, capped, and 0 before any signal. | correct | NumPy round (half to even), astype(int) truncates; E mutants reach tests 1, 2, 4 (grade-all; fix-pass) |
| l3 | `screens[5].feedback.generic` | Some tests failed. Fill NaN with 0, clip to ±1, multiply by `max_units`, round to whole shares. | correct | NumPy round (half to even), astype(int) truncates; E mutants reach tests 1, 2, 4 (grade-all; fix-pass) |
| l3 | `screens[5].feedback.byKey.test-1` | Check the NaN (it must become 0) and the 1.7 (it must stop at 10,000). | correct | NumPy round (half to even), astype(int) truncates; E mutants reach tests 1, 2, 4 (grade-all; fix-pass); E: its named mistake first fails this test |
| l3 | `screens[5].feedback.byKey.test-2` | 333.33 should be 333 shares and −666.67 should be −667: round to the nearest share. `astype(int)` alone cut... | correct | NumPy round (half to even), astype(int) truncates; E mutants reach tests 1, 2, 4 (grade-all; fix-pass); E: its named mistake first fails this test |
| l3 | `screens[5].feedback.byKey.test-4` | 0.5 × 7 = 3.5 rounds to 4 here and 0.123 × 7 = 0.861 rounds to 1. Round to the nearest share, do not round ... | correct | NumPy round (half to even), astype(int) truncates; E mutants reach tests 1, 2, 4 (grade-all; fix-pass); E: its named mistake first fails this test |
| l3 | `screens[5].explain.text` | Capping at the target layer means no signal, however strong, can size past the limit. A NaN signal becomes ... | correct | NumPy round (half to even), astype(int) truncates; E mutants reach tests 1, 2, 4 (grade-all; fix-pass) |
| l3 | `screens[6].prose` | Last box before the fill. An order is today's target minus yesterday's, and on day 0 it is the first target... | correct | pandas diff; E mutants reach tests 1 and 2; my NaN-day-0 mutant also lands on test 1 |
| l3 | `screens[6].canvas.lines` | >>> orders_from_targets([0, 4000, 4000, 10000, -10000]).tolist() / [0.0, 4000.0, 0.0, 6000.0, -20000.0] | correct | pandas diff; E mutants reach tests 1 and 2; my NaN-day-0 mutant also lands on test 1 |
| l3 | `screens[6].widget.solution` | solution: return orders | correct | pandas diff; E mutants reach tests 1 and 2; my NaN-day-0 mutant also lands on test 1; solution passes, starter fails (grade-all --code; l8 under my runs) |
| l3 | `screens[6].widget.tests` | 6 hidden tests, e.g. orders_from_targets([0, 4000, 4000, 10000, -10000]).tolist() -> [0, 4000, 0, 6000, -20... | correct | pandas diff; E mutants reach tests 1 and 2; my NaN-day-0 mutant also lands on test 1 |
| l3 | `screens[6].widget.how` | Check runs 6 hidden tests: a flip, a single day, a run of unchanged targets, repeated flips, a check that t... | correct | pandas diff; E mutants reach tests 1 and 2; my NaN-day-0 mutant also lands on test 1 |
| l3 | `screens[6].widget.mutants[0]` | mutant: a flip trades only the new target first fails test 1 | correct | pandas diff; E mutants reach tests 1 and 2; my NaN-day-0 mutant also lands on test 1; replayed under Pyodide |
| l3 | `screens[6].widget.mutants[1]` | mutant: day 0 order left at 0 first fails test 2 | correct | pandas diff; E mutants reach tests 1 and 2; my NaN-day-0 mutant also lands on test 1; replayed under Pyodide |
| l3 | `screens[6].hints[0]` | `Series.diff()` is today minus yesterday, with NaN on day 0. | correct | pandas diff; E mutants reach tests 1 and 2; my NaN-day-0 mutant also lands on test 1 |
| l3 | `screens[6].hints[1]` | Replace that NaN with the first target: `orders.iloc[0] = t.iloc[0]`. | correct | pandas diff; E mutants reach tests 1 and 2; my NaN-day-0 mutant also lands on test 1 |
| l3 | `screens[6].hints[2]` | `orders = t.diff()`, then `orders.iloc[0] = t.iloc[0]`, then return it. | correct | pandas diff; E mutants reach tests 1 and 2; my NaN-day-0 mutant also lands on test 1 |
| l3 | `screens[6].feedback.correct` | Orders that add back up to the targets. | correct | pandas diff; E mutants reach tests 1 and 2; my NaN-day-0 mutant also lands on test 1 |
| l3 | `screens[6].feedback.generic` | Some tests failed. Take `t.diff()` and set day 0's order to the first target. | correct | pandas diff; E mutants reach tests 1 and 2; my NaN-day-0 mutant also lands on test 1 |
| l3 | `screens[6].feedback.byKey.test-1` | Your orders differ on the screen's example. Each is today's target minus yesterday's, so the flip from +10,... | misleading | E: the plain t.diff() (day 0 NaN) first fails test 1 and is told about the flip (finding 4) |
| l3 | `screens[6].feedback.byKey.test-2` | A single target must be bought in full on day 0, from flat. | correct | pandas diff; E mutants reach tests 1 and 2; my NaN-day-0 mutant also lands on test 1; E: its named mistake first fails this test |
| l3 | `screens[6].explain.text` | The cumulative sum of the orders is the target path, which is the test that the layer is honest. Day 0 star... | correct | pandas diff; E mutants reach tests 1 and 2; my NaN-day-0 mutant also lands on test 1 |
| l3 | `screens[7].prose` | A colleague's engine skips the order layer: each day it sends the target itself as the order. The signal si... | correct | arithmetic: 10 x 4,000; A |
| l3 | `screens[7].widget.answer` | key 40000 (tol 0) | correct | arithmetic: 10 x 4,000; A; key recomputed |
| l3 | `screens[7].widget.accept` | 40,000: 4,000 bought on each of 10 days. | correct | arithmetic: 10 x 4,000; A |
| l3 | `screens[7].widget.wrong.intended` | slip intended = 4000 (tol 0) | correct | arithmetic: 10 x 4,000; A; slip recomputed from its named mistake; window clear of the key (B) |
| l3 | `screens[7].widget.wrong.zero` | slip zero = 0 (tol 0) | correct | arithmetic: 10 x 4,000; A; slip recomputed from its named mistake; window clear of the key (B) |
| l3 | `screens[7].hints[0]` | Each day it buys 4,000 more, whatever it already holds. | correct | arithmetic: 10 x 4,000; A |
| l3 | `screens[7].hints[1]` | Day 1: 4,000. Day 2: 8,000. | correct | arithmetic: 10 x 4,000; A |
| l3 | `screens[7].hints[2]` | 10 days × 4,000 = 40,000 shares. | correct | arithmetic: 10 x 4,000; A |
| l3 | `screens[7].feedback.correct` | 40,000 shares, ten times the intended position, and still growing. | correct | arithmetic: 10 x 4,000; A |
| l3 | `screens[7].feedback.generic` | Not quite right. Add up the orders: the engine buys the whole target each day. | correct | arithmetic: 10 x 4,000; A |
| l3 | `screens[7].feedback.byKey.intended` | 4,000 is what we wanted to hold. Sending the target as the order buys 4,000 more every day, so the holding ... | correct | arithmetic: 10 x 4,000; A |
| l3 | `screens[7].explain.text` | Sending the target as the order adds it to the holding every day, so the position grows without limit. A ba... | correct | arithmetic: 10 x 4,000; A |
| l3 | `screens[8].prose` | Each day you computed three numbers from the signal $s_t$, the size limit $N$ and the holding $h_{t-1}$: $$... | correct | design claim: limits belong to sizing |
| l3 | `screens[8].widget.options.right` | KEY: The target layer: clip the target at ±3,000 | correct | design claim: limits belong to sizing |
| l3 | `screens[8].widget.options.signal` | wrong option: The signal layer: scale the signal down | correct | design claim: limits belong to sizing |
| l3 | `screens[8].widget.options.signal.why` | You edited research's opinion to fit a risk rule. The research log would then show a view nobody holds, and... | correct | design claim: limits belong to sizing |
| l3 | `screens[8].widget.options.order` | wrong option: The order layer: never send an order above 3,000 | correct | design claim: limits belong to sizing |
| l3 | `screens[8].widget.options.order.why` | Capping orders lets the holding creep past the limit: 3,000 today, 3,000 more tomorrow. | correct | design claim: limits belong to sizing |
| l3 | `screens[8].widget.options.fill` | wrong option: The fill layer: fill at most 3,000 | correct | design claim: limits belong to sizing |
| l3 | `screens[8].widget.options.fill.why` | Fills are what the market gave. Clipping them hides the problem and leaves the engine's holding wrong. | correct | design claim: limits belong to sizing |
| l3 | `screens[8].feedback.correct` | Limits are sizing, so they live in the target. | correct | design claim: limits belong to sizing |
| l3 | `screens[8].feedback.generic` | Not quite right. Ask which layer says how much we want to hold. | correct | design claim: limits belong to sizing |
| l3 | `screens[8].explain.text` | A cap is a statement about how much to hold, which is exactly the target. The signal stays as research prod... | correct | design claim: limits belong to sizing |
| l3 | `screens[9].prose` | A portfolio manager runs a £50m book in a £100 share, so `max_units = 500_000`. The risk limit: no position... | correct | arithmetic: 0.4 x 500,000 = 200,000; 5% of 2,000,000 = 100,000 |
| l3 | `screens[9].widget.options.right` | KEY: The target: the 5% limit, 100,000 shares, was never applied | correct | arithmetic: 0.4 x 500,000 = 200,000; 5% of 2,000,000 = 100,000 |
| l3 | `screens[9].widget.options.signal` | wrong option: The signal: it should have read +0.20 | correct | arithmetic: 0.4 x 500,000 = 200,000; 5% of 2,000,000 = 100,000 |
| l3 | `screens[9].widget.options.signal.why` | You moved the limit into the opinion. The signal is research's view and stays +0.4; the cap is a sizing rule. | correct | arithmetic: 0.4 x 500,000 = 200,000; 5% of 2,000,000 = 100,000 |
| l3 | `screens[9].widget.options.order` | wrong option: The order: it should have been 100,000 with the target left at 200,000 | correct | arithmetic: 0.4 x 500,000 = 200,000; 5% of 2,000,000 = 100,000 |
| l3 | `screens[9].widget.options.order.why` | Then tomorrow the engine would buy another 100,000 to reach its target, and break the limit anyway. | correct | arithmetic: 0.4 x 500,000 = 200,000; 5% of 2,000,000 = 100,000 |
| l3 | `screens[9].widget.options.none` | wrong option: None: 200,000 is below `max_units` | correct | arithmetic: 0.4 x 500,000 = 200,000; 5% of 2,000,000 = 100,000 |
| l3 | `screens[9].widget.options.none.why` | `max_units` is the book's size limit. The volume limit is tighter: 5% of 2,000,000 is 100,000. | correct | arithmetic: 0.4 x 500,000 = 200,000; 5% of 2,000,000 = 100,000 |
| l3 | `screens[9].hints[0]` | 5% of 2,000,000 shares is the most we may hold. | correct | arithmetic: 0.4 x 500,000 = 200,000; 5% of 2,000,000 = 100,000 |
| l3 | `screens[9].hints[1]` | The limit is 100,000; the logged target is 200,000. | correct | arithmetic: 0.4 x 500,000 = 200,000; 5% of 2,000,000 = 100,000 |
| l3 | `screens[9].hints[2]` | The target layer should have clipped 200,000 to 100,000. The signal and the order arithmetic are fine. | correct | arithmetic: 0.4 x 500,000 = 200,000; 5% of 2,000,000 = 100,000 |
| l3 | `screens[9].feedback.correct` | The target broke the limit; the other two layers did their jobs. | correct | arithmetic: 0.4 x 500,000 = 200,000; 5% of 2,000,000 = 100,000 |
| l3 | `screens[9].feedback.generic` | Not quite right. Find the first logged number that breaks the limit. | correct | arithmetic: 0.4 x 500,000 = 200,000; 5% of 2,000,000 = 100,000 |
| l3 | `screens[9].explain.text` | The signal of +0.4 times 500,000 gives 200,000, and the 5% cap of 100,000 should have clipped it there. The... | correct | arithmetic: 0.4 x 500,000 = 200,000; 5% of 2,000,000 = 100,000 |
| l3 | `quiz[0].prose` | A signal of +0.6 with `max_units = 5_000`. | correct | A |
| l3 | `quiz[0].widget.answer` | key 3000 (tol 0) | correct | A; key recomputed |
| l3 | `quiz[0].widget.accept` | 3,000: 0.6 × 5,000. | correct | A |
| l3 | `quiz[0].widget.wrong.max` | slip max = 5000 (tol 0) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| l3 | `quiz[0].feedback.correct` | 0.6 × 5,000 = 3,000 shares. | correct | A |
| l3 | `quiz[0].feedback.generic` | Not quite right. Multiply the signal by `max_units`. | correct | A |
| l3 | `quiz[0].feedback.byKey.max` | 5,000 is the cap, held only at a signal of ±1. | correct | A |
| l3 | `quiz[0].explain.text` | The signal scales the limit: +0.6 asks for 60% of the 5,000 shares. A signal of 1 or more would hold all 5,... | correct | A |
| l3 | `quiz[1].prose` | The engine holds 2,000 shares. Today's target is −3,000. | correct | A |
| l3 | `quiz[1].widget.answer` | key -5000 (tol 0) | correct | A; key recomputed |
| l3 | `quiz[1].widget.accept` | −5,000: sell 2,000 and short 3,000. | correct | A |
| l3 | `quiz[1].widget.wrong.target` | slip target = -3000 (tol 0) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| l3 | `quiz[1].widget.wrong.add` | slip add = -1000 (tol 0) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| l3 | `quiz[1].widget.wrong.sign` | slip sign = 5000 (tol 0) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| l3 | `quiz[1].feedback.correct` | Sell 5,000 shares. | correct | A |
| l3 | `quiz[1].feedback.generic` | Not quite right. Order = target − holding. | correct | A |
| l3 | `quiz[1].feedback.byKey.target` | That sends the target as the order. The 2,000 long must be sold first. | correct | A |
| l3 | `quiz[1].feedback.byKey.add` | You added the holding. Subtract it: −3,000 − 2,000. | correct | A |
| l3 | `quiz[1].feedback.byKey.sign` | −3,000 − 2,000 is −5,000, which is a sale. The question asks for a sale as a negative number, and +5,000 wo... | correct | A |
| l3 | `quiz[1].explain.text` | −3,000 − 2,000 = −5,000. The first 2,000 shares close the long; the next 3,000 open the short. | correct | A |
| l3 | `quiz[2].prose` | On the first day of a 20-day lookback the signal is NaN: there is no data yet. | correct | restates s5 |
| l3 | `quiz[2].widget.options.right` | KEY: 0 shares | correct | restates s5 |
| l3 | `quiz[2].widget.options.nan` | wrong option: NaN shares | correct | restates s5 |
| l3 | `quiz[2].widget.options.nan.why` | NaN would flow into the order, the cash and the equity, and every number after it would be NaN. | correct | restates s5 |
| l3 | `quiz[2].widget.options.max` | wrong option: `max_units`, to be invested from day one | correct | restates s5 |
| l3 | `quiz[2].widget.options.max.why` | No signal means no opinion. Holding the maximum is an opinion the data never gave. | correct | restates s5 |
| l3 | `quiz[2].feedback.correct` | No signal, no position. | correct | restates s5 |
| l3 | `quiz[2].feedback.generic` | Not quite right. Think about what NaN does downstream. | correct | restates s5 |
| l3 | `quiz[2].explain.text` | Filling a NaN signal with 0 keeps every later number defined. The first 20 days hold nothing, which is hone... | correct | restates s5 |
| l3 | `quiz[3].prose` | Targets over six days, starting flat: 0, 3,000, 3,000, −2,000, −2,000, 1,000. | correct | A recomputed |
| l3 | `quiz[3].widget.answer` | key 11000 (tol 0) | correct | A recomputed; key recomputed |
| l3 | `quiz[3].widget.accept` | 11,000: 3,000 + 5,000 + 3,000. | correct | A recomputed |
| l3 | `quiz[3].widget.wrong.sum` | slip sum = 1000 (tol 0) | correct | A recomputed; slip recomputed from its named mistake; window clear of the key (B) |
| l3 | `quiz[3].widget.wrong.noflip` | slip noflip = 8000 (tol 0) | correct | A recomputed; slip recomputed from its named mistake; window clear of the key (B) |
| l3 | `quiz[3].feedback.correct` | Orders of 3,000, −5,000 and +3,000: 11,000 shares. | correct | A recomputed |
| l3 | `quiz[3].feedback.generic` | Not quite right. Add the absolute sizes of the orders. | correct | A recomputed |
| l3 | `quiz[3].feedback.byKey.sum` | That adds the orders with their signs, which gives the final holding. Costs follow the size of every trade. | correct | A recomputed |
| l3 | `quiz[3].feedback.byKey.noflip` | The move from 3,000 to −2,000 is a sale of 5,000, not 2,000. | correct | A recomputed |
| l3 | `quiz[3].explain.text` | The orders are 0, 3,000, 0, −5,000, 0 and 3,000. Their sizes add to 11,000 shares. Lesson 6 charges costs o... | correct | A recomputed |
| l3 | `summary.ideas[0]` | The signal is an opinion from −1 to +1; the target is whole shares after sizing and limits; the order is ta... | correct | restates s0 to s8 |
| l3 | `summary.ideas[1]` | Limits and caps edit the target, never the signal, and the engine trades only orders. | correct | restates s0 to s8 |
| l3 | `summary.ideas[2]` | A flip trades twice the position, an unchanged target trades nothing, and a NaN signal means a target of 0. | correct | restates s0 to s8 |
| l3 | `summary.formula` | \text{order}_t = \text{target}_t - \text{target}_{t-1}, \quad \text{target}_{-1} = 0 / The orders add back ... | correct | restates s0 to s8 |
| l3 | `summary.trap` | Sending the target as the order adds it to the holding every day, so the position grows without limit. | correct | restates s0 to s8 |
| l4 | `screens[0].prose` | A £10,000 account trades one share whose close starts at £50.00. Each row is one day: the fill happens duri... | correct | A table recomputed with Portfolio (mark to market: Hull, OFOD ch. 2, daily settlement) |
| l4 | `screens[0].widget.rows` | keys [4989, 10029, 4989, 9969] | correct | A table recomputed with Portfolio (mark to market: Hull, OFOD ch. 2, daily settlement); cells recomputed |
| l4 | `screens[0].hints[0]` | The buy pays 100 × £50.10 plus the £1 fee out of cash. | correct | A table recomputed with Portfolio (mark to market: Hull, OFOD ch. 2, daily settlement) |
| l4 | `screens[0].hints[1]` | Day 1 cash: 10,000 − 5,010 − 1 = 4,989. | correct | A table recomputed with Portfolio (mark to market: Hull, OFOD ch. 2, daily settlement) |
| l4 | `screens[0].hints[2]` | Equity is cash + 100 × close: 4,989 + 5,040 = 10,029, then 4,989 + 4,980 = 9,969. | correct | A table recomputed with Portfolio (mark to market: Hull, OFOD ch. 2, daily settlement) |
| l4 | `screens[0].feedback.correct` | Cash moves only when we trade; equity moves every day with the close. | correct | A table recomputed with Portfolio (mark to market: Hull, OFOD ch. 2, daily settlement) |
| l4 | `screens[0].feedback.generic` | Not quite right. Cash falls by the shares' price plus the fee; equity is cash plus shares times the close. | correct | A table recomputed with Portfolio (mark to market: Hull, OFOD ch. 2, daily settlement) |
| l4 | `screens[0].explain.text` | The buy turned £5,011 of cash into 100 shares and a £1 fee. On day 2 nothing traded, so cash stayed at £4,9... | correct | A table recomputed with Portfolio (mark to market: Hull, OFOD ch. 2, daily settlement) |
| l4 | `screens[1].prose` | Day 1 again, just after the fill: cash £4,989 and 100 shares. Slide the day's close and watch equity. | correct | A: (10,000 - 4,989)/100 |
| l4 | `screens[1].canvas.caption` | Equity minus the starting £10,000: {{money(4989 + 100 * c - 10000, '£', 2)}} | correct | A: (10,000 - 4,989)/100 |
| l4 | `screens[1].canvas.rows` | table: Cash £4,989.00; Shares 100; Close £50.40; Equity £10,029.00 | correct | A: (10,000 - 4,989)/100 |
| l4 | `screens[1].widget.answer` | key 50.11 (tol 0.005) | correct | A: (10,000 - 4,989)/100; key recomputed |
| l4 | `screens[1].widget.accept` | £50.11: 4,989 + 100 × 50.11 = 10,000. | correct | A: (10,000 - 4,989)/100 |
| l4 | `screens[1].widget.wrong.fill` | slip fill = 50.1 (tol 0.004) | correct | A: (10,000 - 4,989)/100; slip recomputed from its named mistake; window clear of the key (B) |
| l4 | `screens[1].widget.wrong.start` | slip start = 50.0 (tol 0.004) | correct | A: (10,000 - 4,989)/100; slip recomputed from its named mistake; window clear of the key (B) |
| l4 | `screens[1].hints[0]` | Slide until the caption reads £0.00. | correct | A: (10,000 - 4,989)/100 |
| l4 | `screens[1].hints[1]` | Solve 4,989 + 100 × close = 10,000. | correct | A: (10,000 - 4,989)/100 |
| l4 | `screens[1].hints[2]` | Close = 5,011 / 100 = £50.11. | correct | A: (10,000 - 4,989)/100 |
| l4 | `screens[1].feedback.correct` | £50.11: the fill price plus 1p a share for the fee. | correct | A: (10,000 - 4,989)/100 |
| l4 | `screens[1].feedback.generic` | Not quite right. Find the close where cash plus 100 shares makes £10,000. | correct | A: (10,000 - 4,989)/100 |
| l4 | `screens[1].feedback.byKey.fill` | At the fill price, £50.10, equity is £9,999: the £1 fee is still missing. | correct | A: (10,000 - 4,989)/100 |
| l4 | `screens[1].feedback.byKey.start` | At £50.00 equity is £9,989. The fill was 10p above that, and the fee is on top. | correct | A: (10,000 - 4,989)/100 |
| l4 | `screens[1].explain.text` | Equity is £10,000 at a close of £50.11. The fill moved £5,010 from cash into shares worth £5,010, and the £... | correct | A: (10,000 - 4,989)/100 |
| l4 | `screens[2].prose` | Mark the shares at the fill price itself, the instant after the day-1 buy of 100 at £50.10 with a £1 fee. B... | correct | derivation E' = E - c; A |
| l4 | `screens[2].canvas.rows` | table: Before 10,000.00 0 10,000.00; After 4,989.00 100 ? | correct | derivation E' = E - c; A |
| l4 | `screens[2].widget.answer` | key -1 (tol 0.005) | correct | derivation E' = E - c; A; key recomputed |
| l4 | `screens[2].widget.accept` | −£1: only the fee leaves the account. | correct | derivation E' = E - c; A |
| l4 | `screens[2].widget.wrong.cash` | slip cash = -5011 (tol 0.5) | correct | derivation E' = E - c; A; slip recomputed from its named mistake; window clear of the key (B) |
| l4 | `screens[2].widget.wrong.zero` | slip zero = 0 (tol 0.005) | correct | derivation E' = E - c; A; slip recomputed from its named mistake; window clear of the key (B) |
| l4 | `screens[2].widget.wrong.sign` | slip sign = 1 (tol 0.005) | correct | derivation E' = E - c; A; slip recomputed from its named mistake; window clear of the key (B) |
| l4 | `screens[2].hints[0]` | After the fill, equity = 4,989 + 100 × 50.10. | correct | derivation E' = E - c; A |
| l4 | `screens[2].hints[1]` | 100 × 50.10 = 5,010. | correct | derivation E' = E - c; A |
| l4 | `screens[2].hints[2]` | 4,989 + 5,010 = 9,999, one pound below 10,000. | correct | derivation E' = E - c; A |
| l4 | `screens[2].feedback.correct` | Equity falls by the fee and nothing else. | correct | derivation E' = E - c; A |
| l4 | `screens[2].feedback.generic` | Not quite right. Compute equity after the fill at £50.10 and compare it with £10,000. | correct | derivation E' = E - c; A |
| l4 | `screens[2].feedback.byKey.cash` | That is the change in cash. The £5,010 did not vanish: it became 100 shares worth £5,010. | correct | derivation E' = E - c; A |
| l4 | `screens[2].feedback.byKey.zero` | The shares are worth what was paid, but the £1 fee is gone. | correct | derivation E' = E - c; A |
| l4 | `screens[2].feedback.byKey.sign` | Only the £1 fee leaves, so equity falls from £10,000 to £9,999. A positive £1 reads the fee as an addition ... | correct | derivation E' = E - c; A |
| l4 | `screens[2].explain.text` | At the fill price, the shares are worth exactly the cash paid for them, so the fill moves value between two... | correct | derivation E' = E - c; A |
| l4 | `screens[3].prose` | Days 3 and 4. Day 3 buys 50 more at £49.70; day 4 sells all 150 at £50.60. Each trade pays a £1 fee. Edge c... | correct | A table recomputed |
| l4 | `screens[3].widget.rows` | keys [2503, 10033, 10092, 0, 10092] | correct | A table recomputed; cells recomputed |
| l4 | `screens[3].hints[0]` | A sale adds the proceeds to cash, then subtracts the fee. | correct | A table recomputed |
| l4 | `screens[3].hints[1]` | Day 3: 4,989 − 50 × 49.70 − 1 = 2,503. Day 4: 2,503 + 150 × 50.60 − 1. | correct | A table recomputed |
| l4 | `screens[3].hints[2]` | Day 3 equity 2,503 + 150 × 50.20 = 10,033. Day 4 cash 10,092, 0 shares, equity 10,092. | correct | A table recomputed |
| l4 | `screens[3].feedback.correct` | Flat after day 4: equity is all cash, £10,092. | correct | A table recomputed |
| l4 | `screens[3].feedback.generic` | Not quite right. A buy spends price × shares plus the fee; a sale receives price × shares minus the fee. | correct | A table recomputed |
| l4 | `screens[3].explain.text` | With 0 shares, equity is the cash and the close no longer matters: day 4's close of £50.90 adds nothing. Th... | correct | A table recomputed |
| l4 | `screens[4].prose` | Day 5: from flat, sell 80 shares we do not own at £51.00, with a £1 fee. This is a **short**: cash goes up,... | correct | A table recomputed; short sale books proceeds and a negative holding (Hull, OFOD ch. 5.2) |
| l4 | `screens[4].widget.rows` | keys [14171, -80, 10067] | correct | A table recomputed; short sale books proceeds and a negative holding (Hull, OFOD ch. 5.2); cells recomputed |
| l4 | `screens[4].hints[0]` | The sale brings in 80 × £51.00, less the fee. | correct | A table recomputed; short sale books proceeds and a negative holding (Hull, OFOD ch. 5.2) |
| l4 | `screens[4].hints[1]` | Cash 10,092 + 4,080 − 1 = 14,171; shares −80. | correct | A table recomputed; short sale books proceeds and a negative holding (Hull, OFOD ch. 5.2) |
| l4 | `screens[4].hints[2]` | Equity = 14,171 + (−80) × 51.30 = 14,171 − 4,104 = 10,067. | correct | A table recomputed; short sale books proceeds and a negative holding (Hull, OFOD ch. 5.2) |
| l4 | `screens[4].feedback.correct` | Cash £14,171, shares −80, equity £10,067. | correct | A table recomputed; short sale books proceeds and a negative holding (Hull, OFOD ch. 5.2) |
| l4 | `screens[4].feedback.generic` | Not quite right. A short sale adds the proceeds to cash, and the negative shares are marked at the close. | correct | A table recomputed; short sale books proceeds and a negative holding (Hull, OFOD ch. 5.2) |
| l4 | `screens[4].explain.text` | The £4,080 in cash is not profit: we owe 80 shares, worth −£4,104 at the close. Equity fell £25: the £1 fee... | correct | A table recomputed; short sale books proceeds and a negative holding (Hull, OFOD ch. 5.2) |
| l4 | `screens[5].prose` | Day 6: no trade. The account is short 80 shares, and the close falls from £51.30 to £50.80. Cash does not m... | correct | A: -80 x (-0.50); C: 10,107 |
| l4 | `screens[5].widget.answer` | key 40 (tol 0.005) | correct | A: -80 x (-0.50); C: 10,107; key recomputed |
| l4 | `screens[5].widget.accept` | +£40: −80 × (50.80 − 51.30). | correct | A: -80 x (-0.50); C: 10,107 |
| l4 | `screens[5].widget.wrong.sign` | slip sign = -40 (tol 0.005) | correct | A: -80 x (-0.50); C: 10,107; slip recomputed from its named mistake; window clear of the key (B) |
| l4 | `screens[5].widget.wrong.cash` | slip cash = 0 (tol 0.005) | correct | A: -80 x (-0.50); C: 10,107; slip recomputed from its named mistake; window clear of the key (B) |
| l4 | `screens[5].hints[0]` | With no trade, only shares × the price change moves equity. | correct | A: -80 x (-0.50); C: 10,107 |
| l4 | `screens[5].hints[1]` | The price change is −£0.50, and shares are −80. | correct | A: -80 x (-0.50); C: 10,107 |
| l4 | `screens[5].hints[2]` | −80 × (−0.50) = +£40. | correct | A: -80 x (-0.50); C: 10,107 |
| l4 | `screens[5].feedback.correct` | A falling price makes a short £40 richer. | correct | A: -80 x (-0.50); C: 10,107 |
| l4 | `screens[5].feedback.generic` | Not quite right. Multiply the shares held by the change in close. | correct | A: -80 x (-0.50); C: 10,107 |
| l4 | `screens[5].feedback.byKey.sign` | You treated the short as a long. With −80 shares, a 50p fall is a gain: −80 × −0.50 = +40. | correct | A: -80 x (-0.50); C: 10,107 |
| l4 | `screens[5].feedback.byKey.cash` | Cash did not move, but the shares owed got cheaper, so equity did. | correct | A: -80 x (-0.50); C: 10,107 |
| l4 | `screens[5].explain.text` | On a day with no trade, the change in equity is shares held times the change in close: $-80 \times (-0.50) ... | correct | A: -80 x (-0.50); C: 10,107 |
| l4 | `screens[6].prose` | Write the portfolio the engine fills. `fill(qty, price, cost)` buys `qty` shares at `price` (a sale when `q... | correct | E mutants reach tests 1 and 5 (grade-all) |
| l4 | `screens[6].canvas.lines` | >>> p = Portfolio(10_000) / >>> p.fill(100, 50.10, 1.0) / >>> p.cash, p.shares, p.equity(50.40) / (4989.0, ... | correct | E mutants reach tests 1 and 5 (grade-all) |
| l4 | `screens[6].widget.solution` | solution: return self.cash + self.shares * price | correct | E mutants reach tests 1 and 5 (grade-all); solution passes, starter fails (grade-all --code; l8 under my runs) |
| l4 | `screens[6].widget.tests` | 7 hidden tests, e.g. run_ledger(Portfolio) -> [10029.0, 9969.0, 10033.0, 10092.0, 10067.0] | correct | E mutants reach tests 1 and 5 (grade-all) |
| l4 | `screens[6].widget.how` | Check runs 7 hidden tests: the lesson's five-day ledger (`run_ledger`, equities to 2 places), a new account... | correct | E mutants reach tests 1 and 5 (grade-all) |
| l4 | `screens[6].widget.mutants[0]` | mutant: a sale lowers cash first fails test 1 | correct | E mutants reach tests 1 and 5 (grade-all); replayed under Pyodide |
| l4 | `screens[6].widget.mutants[1]` | mutant: cost added to cash first fails test 1 | correct | E mutants reach tests 1 and 5 (grade-all); replayed under Pyodide |
| l4 | `screens[6].widget.mutants[2]` | mutant: a zero fill pays the cost first fails test 5 | correct | E mutants reach tests 1 and 5 (grade-all); replayed under Pyodide |
| l4 | `screens[6].hints[0]` | A buy spends `qty * price`; a sale has negative `qty`, so the same line raises cash. | correct | E mutants reach tests 1 and 5 (grade-all) |
| l4 | `screens[6].hints[1]` | `self.cash -= qty * price + cost`, then `self.shares += qty`. | correct | E mutants reach tests 1 and 5 (grade-all) |
| l4 | `screens[6].hints[2]` | Start `fill` with `if qty == 0: return`, and return `self.cash + self.shares * price` from `equity`. | correct | E mutants reach tests 1 and 5 (grade-all) |
| l4 | `screens[6].feedback.correct` | The ledger matches, and 200 random fills each cost exactly their fee. | correct | E mutants reach tests 1 and 5 (grade-all) |
| l4 | `screens[6].feedback.generic` | Some tests failed. One line moves cash by `qty * price + cost`; one moves shares by `qty`. | correct | E mutants reach tests 1 and 5 (grade-all) |
| l4 | `screens[6].feedback.byKey.test-1` | The five-day ledger differs. Check the signs in `cash -= qty * price + cost`: a sale has negative `qty`, so... | correct | E mutants reach tests 1 and 5 (grade-all); E: its named mistake first fails this test |
| l4 | `screens[6].feedback.byKey.test-5` | A zero-quantity fill changed the account. No trade means no fee. | correct | E mutants reach tests 1 and 5 (grade-all); E: its named mistake first fails this test |
| l4 | `screens[6].explain.text` | One signed line handles buys, sales, shorts and covers: `cash -= qty * price + cost`. The conservation test... | correct | E mutants reach tests 1 and 5 (grade-all) |
| l4 | `screens[7].prose` | Back to day 1: buy 100 at £50.10 with a £1 fee, close £50.40. Four colleagues report the day's closing equity. | correct | A options recomputed |
| l4 | `screens[7].widget.options.right` | KEY: £10,029 | correct | A options recomputed |
| l4 | `screens[7].widget.options.fillpx` | wrong option: £9,999 | correct | A options recomputed |
| l4 | `screens[7].widget.options.fillpx.why` | You marked the shares at the fill price. The day ends at the close, £50.40, so the shares are worth £5,040. | correct | A options recomputed |
| l4 | `screens[7].widget.options.twice` | wrong option: £10,028 | correct | A options recomputed |
| l4 | `screens[7].widget.options.twice.why` | You charged the £1 fee twice: once in cash and once more off equity. Cash already paid it. | correct | A options recomputed |
| l4 | `screens[7].widget.options.nofee` | wrong option: £10,030 | correct | A options recomputed |
| l4 | `screens[7].widget.options.nofee.why` | You left out the £1 fee. Cash paid £5,011, not £5,010. | correct | A options recomputed |
| l4 | `screens[7].hints[0]` | Equity at the end of the day uses the close. | correct | A options recomputed |
| l4 | `screens[7].hints[1]` | Cash is 10,000 − 5,010 − 1 = 4,989. | correct | A options recomputed |
| l4 | `screens[7].hints[2]` | 4,989 + 100 × 50.40 = 10,029. | correct | A options recomputed |
| l4 | `screens[7].feedback.correct` | Cash £4,989 plus 100 shares at £50.40. | correct | A options recomputed |
| l4 | `screens[7].feedback.generic` | Not quite right. Take cash after the fee, then mark the shares at the close. | correct | A options recomputed |
| l4 | `screens[7].feedback.byKey.fillpx` | That marks at the fill price, which is right only at the instant of the fill. Mark-to-market uses the close. | correct | A options recomputed |
| l4 | `screens[7].feedback.byKey.twice` | The fee comes out of cash once. Subtracting it again from equity counts it twice. | correct | A options recomputed |
| l4 | `screens[7].explain.text` | The fill price sets the cash; the close sets the value of the shares. Mixing them up makes every day's P&L ... | correct | A options recomputed |
| l4 | `screens[8].prose` | Every row you filled obeyed one identity: equity is cash plus shares times price, $E = C + S\,p$. A fill of... | correct | algebra: (C - qp - c) + (S + q)p = E - c |
| l4 | `screens[8].widget.answer` | key ['a', 'b', 'c', 'd', 'e'] | correct | algebra: (C - qp - c) + (S + q)p = E - c |
| l4 | `screens[8].widget.lines.a` | $E = C + S\,p$: equity before the fill, marked at the fill price | correct | algebra: (C - qp - c) + (S + q)p = E - c |
| l4 | `screens[8].widget.lines.b` | $E' = C' + S'\,p$: equity after the fill, at the same price | correct | algebra: (C - qp - c) + (S + q)p = E - c |
| l4 | `screens[8].widget.lines.c` | $E' = (C - qp - c) + (S + q)\,p$: substitute the new cash and shares | correct | algebra: (C - qp - c) + (S + q)p = E - c |
| l4 | `screens[8].widget.lines.d` | $E' = C + Sp - c$: the $-qp$ and $+qp$ cancel | correct | algebra: (C - qp - c) + (S + q)p = E - c |
| l4 | `screens[8].widget.lines.e` | $E' = E - c$: the first two terms are $E$ | correct | algebra: (C - qp - c) + (S + q)p = E - c |
| l4 | `screens[8].hints[0]` | Start from the two definitions of equity, before and after. | correct | algebra: (C - qp - c) + (S + q)p = E - c |
| l4 | `screens[8].hints[1]` | Then substitute $C'$ and $S'$ into $E'$. | correct | algebra: (C - qp - c) + (S + q)p = E - c |
| l4 | `screens[8].hints[2]` | a and b, then c, d, e. | correct | algebra: (C - qp - c) + (S + q)p = E - c |
| l4 | `screens[8].feedback.correct` | A fill changes equity by $-c$ and nothing else. | correct | algebra: (C - qp - c) + (S + q)p = E - c |
| l4 | `screens[8].feedback.generic` | Not quite right. Write both equities, substitute, then cancel. | correct | algebra: (C - qp - c) + (S + q)p = E - c |
| l4 | `screens[8].feedback.byKey.e` | $E' = E - c$ is the conclusion. It comes after the $qp$ terms cancel. | correct | algebra: (C - qp - c) + (S + q)p = E - c |
| l4 | `screens[8].explain.text` | The $qp$ paid in cash reappears as $q$ shares worth $p$ each, so they cancel. What is left is $E' = E - c$,... | correct | algebra: (C - qp - c) + (S + q)p = E - c |
| l4 | `screens[9].prose` | After a year of paper trading, the broker's statement shows £1,000,000 less £61,240 of commissions over 3,0... | correct | arithmetic: 61,240 / 3,062 = 20; reconciliation practice |
| l4 | `screens[9].widget.options.right` | KEY: The engine's `fill` never subtracts the cost; a daily reconciliation of cash against the broker catche... | correct | arithmetic: 61,240 / 3,062 = 20; reconciliation practice |
| l4 | `screens[9].widget.options.sharpe` | wrong option: A look-ahead leak; a Sharpe above 2 would have flagged it | correct | arithmetic: 61,240 / 3,062 = 20; reconciliation practice |
| l4 | `screens[9].widget.options.sharpe.why` | A missing fee adds a steady £20 per trade, which looks like a slightly better strategy. The Sharpe stays or... | correct | arithmetic: 61,240 / 3,062 = 20; reconciliation practice |
| l4 | `screens[9].widget.options.close` | wrong option: Marking at the fill price; the drawdown would have shown it | correct | arithmetic: 61,240 / 3,062 = 20; reconciliation practice |
| l4 | `screens[9].widget.options.close.why` | That bug moves each day's P&L up or down by the fill-to-close gap. It would not add up to exactly the commi... | correct | arithmetic: 61,240 / 3,062 = 20; reconciliation practice |
| l4 | `screens[9].widget.options.none` | wrong option: No bug: the broker overcharged | correct | arithmetic: 61,240 / 3,062 = 20; reconciliation practice |
| l4 | `screens[9].widget.options.none.why` | The gap equals the commission total to the pound. The engine is the one leaving something out. | correct | arithmetic: 61,240 / 3,062 = 20; reconciliation practice |
| l4 | `screens[9].hints[0]` | The gap is exactly the total commission. | correct | arithmetic: 61,240 / 3,062 = 20; reconciliation practice |
| l4 | `screens[9].hints[1]` | £61,240 over 3,062 trades is £20 a trade. | correct | arithmetic: 61,240 / 3,062 = 20; reconciliation practice |
| l4 | `screens[9].hints[2]` | Costs are missing from cash. Only comparing cash and shares with an outside record finds that. | correct | arithmetic: 61,240 / 3,062 = 20; reconciliation practice |
| l4 | `screens[9].feedback.correct` | Reconcile cash and shares, not just the curve's shape. | correct | arithmetic: 61,240 / 3,062 = 20; reconciliation practice |
| l4 | `screens[9].feedback.generic` | Not quite right. Look at what the gap equals. | correct | arithmetic: 61,240 / 3,062 = 20; reconciliation practice |
| l4 | `screens[9].explain.text` | A dropped cost makes every trade £20 too profitable, a smooth bias that no Sharpe or drawdown check can see... | correct | arithmetic: 61,240 / 3,062 = 20; reconciliation practice |
| l4 | `quiz[0].prose` | An account with £10,000 cash and no shares buys 200 shares at £25.05, paying a £1 fee. | correct | A |
| l4 | `quiz[0].widget.answer` | key 4989 (tol 0.005) | correct | A; key recomputed |
| l4 | `quiz[0].widget.accept` | £4,989.00: 10,000 − 5,010 − 1. | correct | A |
| l4 | `quiz[0].widget.wrong.nofee` | slip nofee = 4990 (tol 0.005) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| l4 | `quiz[0].widget.wrong.addfee` | slip addfee = 4991 (tol 0.005) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| l4 | `quiz[0].feedback.correct` | £4,989. | correct | A |
| l4 | `quiz[0].feedback.generic` | Not quite right. Cash falls by 200 × £25.05 and by the fee. | correct | A |
| l4 | `quiz[0].feedback.byKey.nofee` | You left out the £1 fee. | correct | A |
| l4 | `quiz[0].feedback.byKey.addfee` | The fee is paid, so it comes off cash too. | correct | A |
| l4 | `quiz[0].explain.text` | 200 × £25.05 = £5,010, and the fee makes it £5,011. £10,000 − £5,011 = £4,989. | correct | A |
| l4 | `quiz[1].prose` | Same account: £4,989 cash and 200 shares. The day closes at £25.30. | correct | A |
| l4 | `quiz[1].widget.answer` | key 10049 (tol 0.005) | correct | A; key recomputed |
| l4 | `quiz[1].widget.accept` | £10,049.00: 4,989 + 200 × 25.30. | correct | A |
| l4 | `quiz[1].widget.wrong.fill` | slip fill = 9999 (tol 0.005) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| l4 | `quiz[1].feedback.correct` | £10,049. | correct | A |
| l4 | `quiz[1].feedback.generic` | Not quite right. Add the shares at the close to the cash. | correct | A |
| l4 | `quiz[1].feedback.byKey.fill` | You marked at the fill price, £25.05. The day's equity uses the close. | correct | A |
| l4 | `quiz[1].explain.text` | 200 × £25.30 = £5,060, plus £4,989 of cash. The £49 gain over £10,000 is 25p a share of market move less th... | correct | A |
| l4 | `quiz[2].prose` | A flat account with £20,000 cash sells short 100 shares at £40.00 with a £2 fee. | correct | A: 20,000 + 4,000 - 2 |
| l4 | `quiz[2].widget.options.right` | KEY: Cash rises to £23,998, shares go to −100, and equity at £40 falls to £19,998 | correct | A: 20,000 + 4,000 - 2 |
| l4 | `quiz[2].widget.options.profit` | wrong option: Equity rises by £4,000 to £24,000 | correct | A: 20,000 + 4,000 - 2 |
| l4 | `quiz[2].widget.options.profit.why` | You counted the proceeds as profit. The account owes 100 shares, worth −£4,000, which cancel them. | correct | A: 20,000 + 4,000 - 2 |
| l4 | `quiz[2].widget.options.cashdown` | wrong option: Cash falls by £4,002, because shares were traded | correct | A: 20,000 + 4,000 - 2 |
| l4 | `quiz[2].widget.options.cashdown.why` | A sale, short or not, brings cash in. Cash falls only on a buy. | correct | A: 20,000 + 4,000 - 2 |
| l4 | `quiz[2].feedback.correct` | Proceeds in, negative shares, equity down by the fee. | correct | A: 20,000 + 4,000 - 2 |
| l4 | `quiz[2].feedback.generic` | Not quite right. Apply cash − qp − c with q = −100. | correct | A: 20,000 + 4,000 - 2 |
| l4 | `quiz[2].explain.text` | With $q = -100$: cash becomes 20,000 + 4,000 − 2 = 23,998 and shares −100. Equity at £40 is 23,998 − 4,000 ... | correct | A: 20,000 + 4,000 - 2 |
| l4 | `quiz[3].prose` | An account is short 120 shares. On a day with no trade the close moves from £36.75 to £37.10. | correct | A |
| l4 | `quiz[3].widget.answer` | key -42 (tol 0.005) | correct | A; key recomputed |
| l4 | `quiz[3].widget.accept` | −£42: −120 × (+0.35). | correct | A |
| l4 | `quiz[3].widget.wrong.sign` | slip sign = 42 (tol 0.005) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| l4 | `quiz[3].feedback.correct` | −£42: the short loses as the price rises. | correct | A |
| l4 | `quiz[3].feedback.generic` | Not quite right. Multiply the shares held by the change in price. | correct | A |
| l4 | `quiz[3].feedback.byKey.sign` | A short loses when the price rises: −120 × 0.35 is −42. | correct | A |
| l4 | `quiz[3].explain.text` | With no trade, cash is fixed and only the shares are re-marked. −120 × (37.10 − 36.75) = −£42. | correct | A |
| l4 | `summary.ideas[0]` | Equity is cash plus shares times price, marked to market at every close. | correct | restates s0 to s8 |
| l4 | `summary.ideas[1]` | A fill moves value between cash and shares; at the fill price it changes equity only by its cost. | correct | restates s0 to s8 |
| l4 | `summary.ideas[2]` | One signed line covers buys, sales, shorts and covers; a zero order changes nothing; a flat account's equit... | correct | restates s0 to s8 |
| l4 | `summary.formula` | E = C + S\,p, \qquad \text{fill: } C' = C - qp - c,\; S' = S + q \;\Rightarrow\; E' = E - c / Mark at the c... | correct | restates s0 to s8 |
| l4 | `summary.trap` | Marking at the fill price, or charging the cost twice, gives a smooth, wrong equity curve that no metric ca... | correct | restates s0 to s8 |
| l5 | `screens[0].prose` | A rule on `make_bars()`, the course's five years of seeded bars. Each day it holds +1 unit if today's log r... | correct | C recomputed: 20.38 and 0.82, £17.95m and £221; D9 fresh seeds: the leak is above 15 on all 200 |
| l5 | `screens[0].canvas.caption` | £100 grows to £17.95m. The dashed line trades a bar later and ends at £221. | correct | C recomputed: 20.38 and 0.82, £17.95m and £221; D9 fresh seeds: the leak is above 15 on all 200 |
| l5 | `screens[0].widget.options.peek` | KEY: It earns day $t$'s move with a position chosen from day $t$'s close. | correct | C recomputed: 20.38 and 0.82, £17.95m and £221; D9 fresh seeds: the leak is above 15 on all 200 |
| l5 | `screens[0].widget.options.edge` | wrong option: The planted momentum in `make_bars()` is a strong edge. | correct | C recomputed: 20.38 and 0.82, £17.95m and £221; D9 fresh seeds: the leak is above 15 on all 200 |
| l5 | `screens[0].widget.options.edge.why` | You credited the planted edge. It is small: the dashed line, the same rule a bar later, has a Sharpe of 0.82. | correct | C recomputed: 20.38 and 0.82, £17.95m and £221; D9 fresh seeds: the leak is above 15 on all 200 |
| l5 | `screens[0].widget.options.costs` | wrong option: No costs are charged. | correct | C recomputed: 20.38 and 0.82, £17.95m and £221; D9 fresh seeds: the leak is above 15 on all 200 |
| l5 | `screens[0].widget.options.costs.why` | You blamed the missing costs. Costs shrink an edge, but the dashed line is cost-free too and ends at £221. | correct | C recomputed: 20.38 and 0.82, £17.95m and £221; D9 fresh seeds: the leak is above 15 on all 200 |
| l5 | `screens[0].widget.options.short` | wrong option: Five years is too short a sample to trust. | correct | C recomputed: 20.38 and 0.82, £17.95m and £221; D9 fresh seeds: the leak is above 15 on all 200 |
| l5 | `screens[0].widget.options.short.why` | You blamed the sample length. A short sample makes a Sharpe noisy, not 25 times too big. | correct | C recomputed: 20.38 and 0.82, £17.95m and £221; D9 fresh seeds: the leak is above 15 on all 200 |
| l5 | `screens[0].hints[0]` | When is $r_t$ known? | correct | C recomputed: 20.38 and 0.82, £17.95m and £221; D9 fresh seeds: the leak is above 15 on all 200 |
| l5 | `screens[0].hints[1]` | $r_t$ is the move from yesterday's close to today's close. | correct | C recomputed: 20.38 and 0.82, £17.95m and £221; D9 fresh seeds: the leak is above 15 on all 200 |
| l5 | `screens[0].hints[2]` | To earn $r_t$ you must already hold the share at yesterday's close. The rule only decides at today's close. | correct | C recomputed: 20.38 and 0.82, £17.95m and £221; D9 fresh seeds: the leak is above 15 on all 200 |
| l5 | `screens[0].feedback.correct` | The rule earns a move it could only see after the move was over. | correct | C recomputed: 20.38 and 0.82, £17.95m and £221; D9 fresh seeds: the leak is above 15 on all 200 |
| l5 | `screens[0].feedback.generic` | Not quite right. Ask when the position for day $t$ is chosen, and which move it earns. | correct | C recomputed: 20.38 and 0.82, £17.95m and £221; D9 fresh seeds: the leak is above 15 on all 200 |
| l5 | `screens[0].explain.text` | To earn $r_t$ the position must be on from yesterday's close. The rule learns the sign of $r_t$ only at tod... | correct | C recomputed: 20.38 and 0.82, £17.95m and £221; D9 fresh seeds: the leak is above 15 on all 200 |
| l5 | `screens[1].prose` | The honest rule decides at the close and trades after. A close-to-close backtest fills it at that same clos... | correct | C canvas values recomputed; D9: next open keeps less on average, about nothing at 1.0 |
| l5 | `screens[1].canvas.caption` | Overnight share {{fixed(f, 1)}}: next-open Sharpe {{fixed(nx[round(f * 10)], 2)}} | correct | C canvas values recomputed; D9: next open keeps less on average, about nothing at 1.0 |
| l5 | `screens[1].widget.answer` | key 0.57 (tol 0.01) | correct | C canvas values recomputed; D9: next open keeps less on average, about nothing at 1.0; key recomputed |
| l5 | `screens[1].widget.accept` | 0.57 (0.5656 to four places), against 0.82 at the signal's close. | correct | C canvas values recomputed; D9: next open keeps less on average, about nothing at 1.0 |
| l5 | `screens[1].widget.wrong.close` | slip close = 0.82 (tol 0.01) | correct | C canvas values recomputed; D9: next open keeps less on average, about nothing at 1.0; slip recomputed from its named mistake; window clear of the key (B) |
| l5 | `screens[1].widget.wrong.leak` | slip leak = 20.38 (tol 0.1) | correct | C canvas values recomputed; D9: next open keeps less on average, about nothing at 1.0; slip recomputed from its named mistake; window clear of the key (B) |
| l5 | `screens[1].hints[0]` | Read the right-hand bar with the slider at 0.5. | correct | C canvas values recomputed; D9: next open keeps less on average, about nothing at 1.0 |
| l5 | `screens[1].feedback.correct` | At 0.5 the next-open fill keeps 0.57 of the 0.82. | correct | C canvas values recomputed; D9: next open keeps less on average, about nothing at 1.0 |
| l5 | `screens[1].feedback.generic` | Not quite right. Read the next-open bar, the right-hand one, at an overnight share of 0.5. | correct | C canvas values recomputed; D9: next open keeps less on average, about nothing at 1.0 |
| l5 | `screens[1].feedback.byKey.close` | You read the close bar. That fill trades at the very price the signal read, which a real order cannot do. | correct | C canvas values recomputed; D9: next open keeps less on average, about nothing at 1.0 |
| l5 | `screens[1].feedback.byKey.leak` | That is the same-bar rule from the last screen, not either honest fill. | correct | C canvas values recomputed; D9: next open keeps less on average, about nothing at 1.0 |
| l5 | `screens[1].explain.text` | By the next open, the price has already moved part of the way to the next close. A next-open fill pays that... | correct | C canvas values recomputed; D9: next open keeps less on average, about nothing at 1.0 |
| l5 | `screens[2].prose` | A fill must happen at a price that exists after the order does. Here are three days of one share. | correct | timing rule: an order fills after it exists (Chan, Quantitative Trading (2009) ch. 3) |
| l5 | `screens[2].canvas.rows` | table: Mon 100.20 100.40; Tue 101.10 100.90; Wed 100.70 101.30 | correct | timing rule: an order fills after it exists (Chan, Quantitative Trading (2009) ch. 3) |
| l5 | `screens[2].widget.answer` | key ['r1c1'] | correct | timing rule: an order fills after it exists (Chan, Quantitative Trading (2009) ch. 3) |
| l5 | `screens[2].hints[0]` | The signal exists only once Monday's close has printed. | correct | timing rule: an order fills after it exists (Chan, Quantitative Trading (2009) ch. 3) |
| l5 | `screens[2].hints[1]` | Which price is the first one after Monday's close? | correct | timing rule: an order fills after it exists (Chan, Quantitative Trading (2009) ch. 3) |
| l5 | `screens[2].hints[2]` | Monday's close is gone by the time the signal exists. Tuesday's open is next. | correct | timing rule: an order fills after it exists (Chan, Quantitative Trading (2009) ch. 3) |
| l5 | `screens[2].feedback.correct` | Tuesday's open, £101.10, is the first price after the signal. | correct | timing rule: an order fills after it exists (Chan, Quantitative Trading (2009) ch. 3) |
| l5 | `screens[2].feedback.generic` | Not quite right. Find the first price printed after Monday's close. | correct | timing rule: an order fills after it exists (Chan, Quantitative Trading (2009) ch. 3) |
| l5 | `screens[2].feedback.byKey.r0c2` | You filled at Monday's close, the price the signal read. Once the close has printed, nobody can trade at it... | correct | timing rule: an order fills after it exists (Chan, Quantitative Trading (2009) ch. 3) |
| l5 | `screens[2].feedback.byKey.r0c1` | Monday's open came before the signal. An order cannot fill before it exists. | correct | timing rule: an order fills after it exists (Chan, Quantitative Trading (2009) ch. 3) |
| l5 | `screens[2].feedback.byKey.r1c2` | Tuesday's close is a whole day late. Tuesday's open comes first. | correct | timing rule: an order fills after it exists (Chan, Quantitative Trading (2009) ch. 3) |
| l5 | `screens[2].feedback.byKey.r2c1` | Wednesday's open is two bars late. Tuesday's open comes first. | correct | timing rule: an order fills after it exists (Chan, Quantitative Trading (2009) ch. 3) |
| l5 | `screens[2].feedback.byKey.r2c2` | Wednesday's close is two bars late. Tuesday's open comes first. | correct | timing rule: an order fills after it exists (Chan, Quantitative Trading (2009) ch. 3) |
| l5 | `screens[2].explain.text` | Our engine **fills at the next open**: an order decided at the close of bar $t$ trades at the open of bar $... | correct | timing rule: an order fills after it exists (Chan, Quantitative Trading (2009) ch. 3) |
| l5 | `screens[3].prose` | Same ticket. The signal at Monday's close of £100.40 says buy 1,000 shares. News overnight: Tuesday opens a... | correct | A: 1,000 x 0.70 |
| l5 | `screens[3].canvas.rows` | table: Mon 100.20 100.40; Tue 101.10 100.90; Wed 100.70 101.30 | correct | A: 1,000 x 0.70 |
| l5 | `screens[3].widget.answer` | key 700 (tol 0.5) | correct | A: 1,000 x 0.70; key recomputed |
| l5 | `screens[3].widget.accept` | £700: $1{,}000 \times (101.10 - 100.40)$. | correct | A: 1,000 x 0.70 |
| l5 | `screens[3].widget.wrong.tue-close` | slip tue-close = 500 (tol 0.5) | correct | A: 1,000 x 0.70; slip recomputed from its named mistake; window clear of the key (B) |
| l5 | `screens[3].widget.wrong.intraday` | slip intraday = 200 (tol 0.5) | correct | A: 1,000 x 0.70; slip recomputed from its named mistake; window clear of the key (B) |
| l5 | `screens[3].widget.wrong.per-share` | slip per-share = 0.7 (tol 0.001) | correct | A: 1,000 x 0.70; slip recomputed from its named mistake; window clear of the key (B) |
| l5 | `screens[3].hints[0]` | Compare the two prices for the same 1,000 shares. | correct | A: 1,000 x 0.70 |
| l5 | `screens[3].hints[1]` | The fill is at £101.10; the price the signal read was £100.40. | correct | A: 1,000 x 0.70 |
| l5 | `screens[3].hints[2]` | $1{,}000 \times (101.10 - 100.40)$. | correct | A: 1,000 x 0.70 |
| l5 | `screens[3].feedback.correct` | The gap costs £700 that a same-close fill never pays. | correct | A: 1,000 x 0.70 |
| l5 | `screens[3].feedback.generic` | Not quite right. Multiply the share count by the gap between Tuesday's open and Monday's close. | correct | A: 1,000 x 0.70 |
| l5 | `screens[3].feedback.byKey.tue-close` | You used Tuesday's close. The order fills at Tuesday's open, £101.10. | correct | A: 1,000 x 0.70 |
| l5 | `screens[3].feedback.byKey.intraday` | You measured from Tuesday's open to its close. The gap is from Monday's close to Tuesday's open. | correct | A: 1,000 x 0.70 |
| l5 | `screens[3].feedback.byKey.per-share` | That is the gap per share. The order is for 1,000 shares. | correct | A: 1,000 x 0.70 |
| l5 | `screens[3].explain.text` | The fill pays £101,100 instead of £100,400. Gaps run both ways, but this rule buys after rises. In `make_ba... | correct | A: 1,000 x 0.70 |
| l5 | `screens[4].prose` | Monday 27 May 2019 was a UK bank holiday, so the file has no bar for it. The last bar in the file is Wednes... | correct | C calendar: 27 May 2019 is a Monday; next row rule |
| l5 | `screens[4].canvas.rows` | table: Thu 23 May 98.40 98.90; Fri 24 May 99.10 99.60; Tue 28 May 100.30 100.10; Wed 29 May 99.80 99.20 | correct | C calendar: 27 May 2019 is a Monday; next row rule |
| l5 | `screens[4].widget.answer` | key ['r2c1'] | correct | C calendar: 27 May 2019 is a Monday; next row rule |
| l5 | `screens[4].hints[0]` | The next bar is the next row in the file, whatever its date. | correct | C calendar: 27 May 2019 is a Monday; next row rule |
| l5 | `screens[4].hints[1]` | Friday's order waits over the weekend and the holiday. Wednesday's order has no row after it. | correct | C calendar: 27 May 2019 is a Monday; next row rule |
| l5 | `screens[4].hints[2]` | Friday's order fills at Tuesday's open. Wednesday's order never fills. | correct | C calendar: 27 May 2019 is a Monday; next row rule |
| l5 | `screens[4].feedback.correct` | Friday's order fills on Tuesday; Wednesday's order never fills. | correct | C calendar: 27 May 2019 is a Monday; next row rule |
| l5 | `screens[4].feedback.generic` | Not quite right. Each order fills at the open of the next row, if there is one. | correct | C calendar: 27 May 2019 is a Monday; next row rule |
| l5 | `screens[4].feedback.byKey.r3c2` | You filled the last order at its own close. There is no bar after Wednesday, so that order never fills. | correct | C calendar: 27 May 2019 is a Monday; next row rule |
| l5 | `screens[4].feedback.byKey.r3c1` | Wednesday's open came before Wednesday's order. That order has no next bar, so it never fills. | correct | C calendar: 27 May 2019 is a Monday; next row rule |
| l5 | `screens[4].feedback.byKey.r1c2` | You filled Friday's order at Friday's close, the price its signal read. It waits for the next bar. | correct | C calendar: 27 May 2019 is a Monday; next row rule |
| l5 | `screens[4].feedback.byKey.r2c2` | Tuesday's close is a bar late. Friday's order fills at Tuesday's open. | correct | C calendar: 27 May 2019 is a Monday; next row rule |
| l5 | `screens[4].explain.text` | The next bar is the next row, so Friday's order waits four days and takes Tuesday's gap. The last row's ord... | correct | C calendar: 27 May 2019 is a Monday; next row rule |
| l5 | `screens[5].prose` | Now in code. `orders` is a Series of share quantities on the bars' dates, decided at each close. Each non-z... | correct | E mutants reach tests 1 and 2 (grade-all) |
| l5 | `screens[5].canvas.lines` | >>> hb = hand_bars() / >>> orders = pd.Series([300, 0, -500, 0, 200, 100], index=hb.index) / >>> fill_at_ne... | correct | E mutants reach tests 1 and 2 (grade-all) |
| l5 | `screens[5].widget.solution` | solution: return pd.Series(bars["open"].to_numpy()[t], index=bars.index[t]) | correct | E mutants reach tests 1 and 2 (grade-all); solution passes, starter fails (grade-all --code; l8 under my runs) |
| l5 | `screens[5].widget.tests` | 8 hidden tests, e.g. fill_at_next_open(orders, hb).round(6).tolist() -> [101.0, 102.0, 101.5] | correct | E mutants reach tests 1 and 2 (grade-all) |
| l5 | `screens[5].widget.how` | Check runs 8 hidden tests: a hand frame (`hand_bars()` is already defined), no orders, an order on the last... | correct | E mutants reach tests 1 and 2 (grade-all) |
| l5 | `screens[5].widget.mutants[0]` | mutant: fills on the order row first fails test 1 | correct | E mutants reach tests 1 and 2 (grade-all); replayed under Pyodide |
| l5 | `screens[5].widget.mutants[1]` | mutant: the last row's order fills at its own open first fails test 1 | correct | E mutants reach tests 1 and 2 (grade-all); replayed under Pyodide |
| l5 | `screens[5].widget.mutants[2]` | mutant: indexed by the order date first fails test 2 | correct | E mutants reach tests 1 and 2 (grade-all); replayed under Pyodide |
| l5 | `screens[5].hints[0]` | Drop the last order first: it has no next bar. | correct | E mutants reach tests 1 and 2 (grade-all) |
| l5 | `screens[5].hints[1]` | `np.flatnonzero(o != 0)` gives the rows with an order; add 1 for the fill rows. | correct | E mutants reach tests 1 and 2 (grade-all) |
| l5 | `screens[5].hints[2]` | `t = np.flatnonzero(np.asarray(orders)[:-1] != 0) + 1`, then a Series of `bars['open'].to_numpy()[t]` on `b... | correct | E mutants reach tests 1 and 2 (grade-all) |
| l5 | `screens[5].feedback.correct` | Three fills, each on the row after its order; the last order is dropped. | correct | E mutants reach tests 1 and 2 (grade-all) |
| l5 | `screens[5].feedback.generic` | Not quite right. Check that each fill sits on the row after its order, and that the last order is dropped. | correct | E mutants reach tests 1 and 2 (grade-all) |
| l5 | `screens[5].feedback.byKey.test-1` | Your prices differ on the hand frame. Each should be the open of the row after the order: 101.0, 102.0, 101... | correct | E mutants reach tests 1 and 2 (grade-all); E: its named mistake first fails this test |
| l5 | `screens[5].feedback.byKey.test-2` | Your dates differ. Index each fill by the day it happens, the row after the order. | correct | E mutants reach tests 1 and 2 (grade-all); E: its named mistake first fails this test |
| l5 | `screens[5].explain.text` | The `+ 1` is the whole lesson in one character. Dropping the last order before searching keeps `t + 1` insi... | correct | E mutants reach tests 1 and 2 (grade-all) |
| l5 | `screens[6].prose` | Now the engine. It turns targets into orders with your level 1 `orders_from_targets`, fills them with `fill... | correct | C: hand frame ends short 100 at £10,350; E mutants reach tests 1, 4, 5 (grade-all) |
| l5 | `screens[6].canvas.rows` | table: Mon 4 0 0 –; Tue 5 100 +100 Wed 6 open, £99.50; Wed 6 100 0 –; Thu 7 −100 −200 Fri 8 open, £103.00 | correct | C: hand frame ends short 100 at £10,350; E mutants reach tests 1, 4, 5 (grade-all) |
| l5 | `screens[6].widget.solution` | solution: return pd.DataFrame(rows, columns=["shares", "cash", "equity"], index=bars.index) | correct | C: hand frame ends short 100 at £10,350; E mutants reach tests 1, 4, 5 (grade-all); solution passes, starter fails (grade-all --code; l8 under my runs) |
| l5 | `screens[6].widget.tests` | 8 hidden tests, e.g. backtest(hb, tg, 10_000).round(2).values.tolist() -> [[0.0, 10000.0, 10000.0], [0.0, 1... | correct | C: hand frame ends short 100 at £10,350; E mutants reach tests 1, 4, 5 (grade-all) |
| l5 | `screens[6].widget.how` | Check runs 8 hidden tests on `hand_bars()` and `make_bars(60)`: every row of shares, cash and equity (round... | correct | C: hand frame ends short 100 at £10,350; E mutants reach tests 1, 4, 5 (grade-all) |
| l5 | `screens[6].widget.mutants[0]` | mutant: today's order filled first fails test 1 | correct | C: hand frame ends short 100 at £10,350; E mutants reach tests 1, 4, 5 (grade-all); replayed under Pyodide |
| l5 | `screens[6].widget.mutants[1]` | mutant: fills at the close first fails test 1 | correct | C: hand frame ends short 100 at £10,350; E mutants reach tests 1, 4, 5 (grade-all); replayed under Pyodide |
| l5 | `screens[6].widget.mutants[2]` | mutant: fills at the signal row's open first fails test 1 | correct | C: hand frame ends short 100 at £10,350; E mutants reach tests 1, 4, 5 (grade-all); replayed under Pyodide |
| l5 | `screens[6].widget.mutants[3]` | mutant: cost function ignored first fails test 4 | correct | C: hand frame ends short 100 at £10,350; E mutants reach tests 1, 4, 5 (grade-all); replayed under Pyodide |
| l5 | `screens[6].widget.mutants[4]` | mutant: cash and shares moved by hand, not through pf.fill first fails test 5 | correct | C: hand frame ends short 100 at £10,350; E mutants reach tests 1, 4, 5 (grade-all); replayed under Pyodide |
| l5 | `screens[6].hints[0]` | On each date, fill first, then mark at the close. | correct | C: hand frame ends short 100 at £10,350; E mutants reach tests 1, 4, 5 (grade-all) |
| l5 | `screens[6].hints[1]` | The order that fills today is yesterday's: `orders.iloc[t - 1]`, at `fills[date]`. | correct | C: hand frame ends short 100 at £10,350; E mutants reach tests 1, 4, 5 (grade-all) |
| l5 | `screens[6].hints[2]` | `if date in fills.index:` take `qty = int(orders.iloc[t - 1])`, `price = fills[date]`, the cost, then `pf.f... | correct | C: hand frame ends short 100 at £10,350; E mutants reach tests 1, 4, 5 (grade-all) |
| l5 | `screens[6].feedback.correct` | Every fill is at the next open, and equity is marked at every close. | correct | C: hand frame ends short 100 at £10,350; E mutants reach tests 1, 4, 5 (grade-all) |
| l5 | `screens[6].feedback.generic` | Not quite right. Read the first failing test: it names the row that went wrong. | correct | C: hand frame ends short 100 at £10,350; E mutants reach tests 1, 4, 5 (grade-all) |
| l5 | `screens[6].feedback.byKey.test-1` | Your rows differ on the hand frame. Fill the order of row $t-1$ at row $t$'s open, then mark at row $t$'s c... | correct | C: hand frame ends short 100 at £10,350; E mutants reach tests 1, 4, 5 (grade-all); E: its named mistake first fails this test |
| l5 | `screens[6].feedback.byKey.test-4` | Your cash ignores the cost function. Pass `costs(qty, price)` as the fill's cost. | correct | C: hand frame ends short 100 at £10,350; E mutants reach tests 1, 4, 5 (grade-all); E: its named mistake first fails this test |
| l5 | `screens[6].feedback.byKey.test-5` | The spy saw no fill, or a wrong one. Book every trade through `pf.fill(qty, price, cost)`. | correct | C: hand frame ends short 100 at £10,350; E mutants reach tests 1, 4, 5 (grade-all); E: its named mistake first fails this test |
| l5 | `screens[6].explain.text` | Filling before marking matters: the shares bought at Wednesday's open earn Wednesday's open-to-close move. ... | correct | C: hand frame ends short 100 at £10,350; E mutants reach tests 1, 4, 5 (grade-all) |
| l5 | `screens[7].prose` | A colleague's vectorised backtest has `r`, the daily close-to-close log returns, and `signal`, the sign of ... | correct | C: sign(r) r = /r/; 20.38 against 0.82 |
| l5 | `screens[7].canvas.lines` | pnl = signal * r # theirs / pnl = signal.shift(1) * r # with the shift | correct | C: sign(r) r = /r/; 20.38 against 0.82 |
| l5 | `screens[7].widget.options.huge` | KEY: It jumps from 0.82 to 20.38: every position earns the return it was computed from. | correct | C: sign(r) r = /r/; 20.38 against 0.82 |
| l5 | `screens[7].widget.options.small` | wrong option: It moves a little, from 0.82 to about 0.9. | correct | C: sign(r) r = /r/; 20.38 against 0.82 |
| l5 | `screens[7].widget.options.small.why` | You treated one bar as a small timing error. Without the shift each position meets its own return, which is... | correct | C: sign(r) r = /r/; 20.38 against 0.82 |
| l5 | `screens[7].widget.options.first-row` | wrong option: Nothing much: the shift only changes the first row. | correct | C: sign(r) r = /r/; 20.38 against 0.82 |
| l5 | `screens[7].widget.options.first-row.why` | You read `shift(1)` as dropping a row. It moves every position a day later, so each one earns the next day'... | correct | C: sign(r) r = /r/; 20.38 against 0.82 |
| l5 | `screens[7].widget.options.lower` | wrong option: It falls, because trades happen a day early. | correct | C: sign(r) r = /r/; 20.38 against 0.82 |
| l5 | `screens[7].widget.options.lower.why` | You expected trading early to hurt. Trading before the move you predicted is exactly what makes the curve t... | correct | C: sign(r) r = /r/; 20.38 against 0.82 |
| l5 | `screens[7].hints[0]` | What is `signal * r` on a day when $r_t < 0$? | correct | C: sign(r) r = /r/; 20.38 against 0.82 |
| l5 | `screens[7].hints[1]` | `signal` is the sign of $r_t$, so the product is $\operatorname{sign}(r_t)\,r_t$. | correct | C: sign(r) r = /r/; 20.38 against 0.82 |
| l5 | `screens[7].hints[2]` | $\operatorname{sign}(r_t)\,r_t = /r_t/$, a gain every day. That is the 20.38 from the first screen. | correct | C: sign(r) r = /r/; 20.38 against 0.82 |
| l5 | `screens[7].feedback.correct` | One bar is the difference between a leak and a strategy. | correct | C: sign(r) r = /r/; 20.38 against 0.82 |
| l5 | `screens[7].feedback.generic` | Not quite right. Work out `signal * r` on a down day. | correct | C: sign(r) r = /r/; 20.38 against 0.82 |
| l5 | `screens[7].feedback.byKey.small` | You treated the missing shift as a one-bar timing slip. It pairs every position with its own return: a win ... | correct | C: sign(r) r = /r/; 20.38 against 0.82 |
| l5 | `screens[7].feedback.byKey.first-row` | You read `shift(1)` as dropping one row. It moves every position, so each meets the next day's return. | correct | C: sign(r) r = /r/; 20.38 against 0.82 |
| l5 | `screens[7].feedback.byKey.lower` | You expected trading a day early to hurt. Trading before the move you predicted is what makes it too good. | correct | C: sign(r) r = /r/; 20.38 against 0.82 |
| l5 | `screens[7].explain.text` | `signal * r` is $/r_t/$, a win on every day: the 20.38 from the first screen. With `.shift(1)` each day ear... | correct | C: sign(r) r = /r/; 20.38 against 0.82 |
| l5 | `screens[8].prose` | Everything on this lesson's tickets follows one rule. With $C_t$ the close and $O_{t+1}$ the next open: $$q... | correct | derivation: any field of bar t is final at its close |
| l5 | `screens[8].widget.options.next-open` | KEY: At the open of day $t + 1$. | correct | derivation: any field of bar t is final at its close |
| l5 | `screens[8].widget.options.at-high` | wrong option: At the high of day $t$. | correct | derivation: any field of bar t is final at its close |
| l5 | `screens[8].widget.options.at-high.why` | You filled at the price the signal read. The high is known only once the day is over, so no order could tra... | correct | derivation: any field of bar t is final at its close |
| l5 | `screens[8].widget.options.same-close` | wrong option: At the close of day $t$. | correct | derivation: any field of bar t is final at its close |
| l5 | `screens[8].widget.options.same-close.why` | You filled on the bar the signal read. The high is not final until the close has printed, so the order come... | correct | derivation: any field of bar t is final at its close |
| l5 | `screens[8].feedback.correct` | The high is final only at the close, so the open of day $t+1$ is first. | correct | derivation: any field of bar t is final at its close |
| l5 | `screens[8].feedback.generic` | Not quite right. Ask when the high of day $t$ is known for certain. | correct | derivation: any field of bar t is final at its close |
| l5 | `screens[8].explain.text` | A day's high is final only when the day ends. Any field of bar $t$ is known at the close of $t$, so the ord... | correct | derivation: any field of bar t is final at its close |
| l5 | `screens[9].prose` | On a desk, a daily strategy's orders go in overnight as **market-on-open** orders. They join the opening au... | correct | market-on-open orders fill in the opening auction (Harris ch. 4 and 6; micro l12, pointer checked) |
| l5 | `screens[9].canvas.rows` | table: Signal from the close Mon 16:30; Order sent, market on open Mon evening; Opening auction Tue 08:00; ... | correct | market-on-open orders fill in the opening auction (Harris ch. 4 and 6; micro l12, pointer checked) |
| l5 | `screens[9].widget.options.auction` | KEY: It is sent after the close, and the auction gives it one real price. | correct | market-on-open orders fill in the opening auction (Harris ch. 4 and 6; micro l12, pointer checked) |
| l5 | `screens[9].widget.options.better` | wrong option: The open is usually a better price than the close. | correct | market-on-open orders fill in the opening auction (Harris ch. 4 and 6; micro l12, pointer checked) |
| l5 | `screens[9].widget.options.better.why` | You assumed the open favours the trader. Gaps run both ways, and for this rule they often run against it. | correct | market-on-open orders fill in the opening auction (Harris ch. 4 and 6; micro l12, pointer checked) |
| l5 | `screens[9].widget.options.free` | wrong option: Auction fills carry no costs, so the backtest can skip them. | correct | market-on-open orders fill in the opening auction (Harris ch. 4 and 6; micro l12, pointer checked) |
| l5 | `screens[9].widget.options.free.why` | You treated the auction as free. Commission and impact still apply; l6 and l7 charge them. | correct | market-on-open orders fill in the opening auction (Harris ch. 4 and 6; micro l12, pointer checked) |
| l5 | `screens[9].widget.options.signal` | wrong option: It is the same price the signal read. | correct | market-on-open orders fill in the opening auction (Harris ch. 4 and 6; micro l12, pointer checked) |
| l5 | `screens[9].widget.options.signal.why` | You mixed up the two prices. The signal read Monday's close; the fill is Tuesday's auction. | correct | market-on-open orders fill in the opening auction (Harris ch. 4 and 6; micro l12, pointer checked) |
| l5 | `screens[9].hints[0]` | When can the order be sent, and what happens at 08:00? | correct | market-on-open orders fill in the opening auction (Harris ch. 4 and 6; micro l12, pointer checked) |
| l5 | `screens[9].hints[1]` | The signal exists after Monday's close; the auction is the first chance to trade after that. | correct | market-on-open orders fill in the opening auction (Harris ch. 4 and 6; micro l12, pointer checked) |
| l5 | `screens[9].hints[2]` | The order exists in time, and the auction sets one real price for every order in it. | correct | market-on-open orders fill in the opening auction (Harris ch. 4 and 6; micro l12, pointer checked) |
| l5 | `screens[9].feedback.correct` | The order exists in time, and the auction gives it one real price. | correct | market-on-open orders fill in the opening auction (Harris ch. 4 and 6; micro l12, pointer checked) |
| l5 | `screens[9].feedback.generic` | Not quite right. Ask whether the order could exist before the auction, and what the auction offers. | correct | market-on-open orders fill in the opening auction (Harris ch. 4 and 6; micro l12, pointer checked) |
| l5 | `screens[9].explain.text` | The order is placed after the close it reads and before the auction it fills in. The auction sets one price... | correct | market-on-open orders fill in the opening auction (Harris ch. 4 and 6; micro l12, pointer checked) |
| l5 | `quiz[0].prose` | A signal is computed at the close of Friday 26 August 2022. The next bar in the file is Tuesday 30 August, ... | correct | C calendar: 26 August 2022 is a Friday; next row rule |
| l5 | `quiz[0].widget.options.tue-open` | KEY: At Tuesday's open | correct | C calendar: 26 August 2022 is a Friday; next row rule |
| l5 | `quiz[0].widget.options.fri-close` | wrong option: At Friday's close | correct | C calendar: 26 August 2022 is a Friday; next row rule |
| l5 | `quiz[0].widget.options.fri-close.why` | You filled at the close the signal read. The order exists only after it. | correct | C calendar: 26 August 2022 is a Friday; next row rule |
| l5 | `quiz[0].widget.options.mon` | wrong option: At Monday's open | correct | C calendar: 26 August 2022 is a Friday; next row rule |
| l5 | `quiz[0].widget.options.mon.why` | You assumed a bar on every weekday. The holiday has no bar, so the next one is Tuesday. | correct | C calendar: 26 August 2022 is a Friday; next row rule |
| l5 | `quiz[0].feedback.correct` | The next bar is the next row, whatever its date. | correct | C calendar: 26 August 2022 is a Friday; next row rule |
| l5 | `quiz[0].feedback.generic` | Not quite right. Find the next row in the file. | correct | C calendar: 26 August 2022 is a Friday; next row rule |
| l5 | `quiz[0].explain.text` | There is no bar on the holiday, so the next row is Tuesday. The order waits and takes Tuesday's opening pri... | correct | C calendar: 26 August 2022 is a Friday; next row rule |
| l5 | `quiz[1].prose` | At Thursday's close of £50.00 a rule decides to sell 2,000 shares. Friday opens at £49.60. | correct | A |
| l5 | `quiz[1].widget.answer` | key 99200 (tol 0.5) | correct | A; key recomputed |
| l5 | `quiz[1].widget.accept` | £99,200: $2{,}000 \times 49.60$. | correct | A |
| l5 | `quiz[1].widget.wrong.close` | slip close = 100000 (tol 0.5) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| l5 | `quiz[1].feedback.correct` | The fill is at Friday's open: £99,200. | correct | A |
| l5 | `quiz[1].feedback.generic` | Not quite right. Multiply the shares by the price the order fills at. | correct | A |
| l5 | `quiz[1].feedback.byKey.close` | You sold at Thursday's close, the price the signal read. The fill is at Friday's open. | correct | A |
| l5 | `quiz[1].explain.text` | The order fills at £49.60, the next open. The overnight fall of 40p costs £800 against a same-close fill. | correct | A |
| l5 | `quiz[2].prose` | `r` holds daily close-to-close returns and `signal` is decided at each close. | correct | pandas documentation: shift(1) lags |
| l5 | `quiz[2].widget.options.s1` | KEY: `signal.shift(1) * r` | correct | pandas documentation: shift(1) lags |
| l5 | `quiz[2].widget.options.s0` | wrong option: `signal * r` | correct | pandas documentation: shift(1) lags |
| l5 | `quiz[2].widget.options.s0.why` | You paired each signal with the return it was computed from. That is the same-bar leak. | correct | pandas documentation: shift(1) lags |
| l5 | `quiz[2].widget.options.sm1` | wrong option: `signal.shift(-1) * r` | correct | pandas documentation: shift(1) lags |
| l5 | `quiz[2].widget.options.sm1.why` | You shifted the wrong way. `shift(-1)` pairs today's return with tomorrow's signal, which is not known unti... | correct | pandas documentation: shift(1) lags |
| l5 | `quiz[2].feedback.correct` | Each signal earns the next day's return. | correct | pandas documentation: shift(1) lags |
| l5 | `quiz[2].feedback.generic` | Not quite right. A signal from day $t$ may earn only returns after day $t$. | correct | pandas documentation: shift(1) lags |
| l5 | `quiz[2].explain.text` | `shift(1)` moves each signal to the next row, so it meets the return of the day after it was made. Our engi... | correct | pandas documentation: shift(1) lags |
| l5 | `quiz[3].prose` | Over a 250-row file, a rule makes 40 non-zero orders. One of them is on the last row. | correct | A |
| l5 | `quiz[3].widget.answer` | key 39 (tol 0) | correct | A; key recomputed |
| l5 | `quiz[3].widget.accept` | 39: the last row's order has no next bar. | correct | A |
| l5 | `quiz[3].widget.wrong.all` | slip all = 40 (tol 0) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| l5 | `quiz[3].feedback.correct` | 39 fills: the last order is dropped. | correct | A |
| l5 | `quiz[3].feedback.generic` | Not quite right. Which order has no next bar? | correct | A |
| l5 | `quiz[3].feedback.byKey.all` | You filled the last row's order. There is no bar after it, so it never fills. | correct | A |
| l5 | `quiz[3].explain.text` | Every order fills on the row after it, except the one on the last row. There is no price to fill it at, so ... | correct | A |
| l5 | `summary.ideas[0]` | An order decided at the close of bar $t$ can first trade at the open of bar $t+1$; the engine fills it there. | correct | restates s0 to s7; figures C |
| l5 | `summary.ideas[1]` | Filling on the same bar is a leak: on `make_bars()` it turns a Sharpe of 0.82 into 20.38. One bar of lag is... | correct | restates s0 to s7; figures C |
| l5 | `summary.ideas[2]` | The next open gives up the overnight part of the next move, so an honest Sharpe falls again, to 0.57 here; ... | correct | restates s0 to s7; figures C |
| l5 | `summary.formula` | q_t = \text{target}_t - \text{target}_{t-1}, \qquad \text{fill}_t = O_{t+1} / The last row's order never fi... | correct | restates s0 to s7; figures C |
| l5 | `summary.trap` | `pnl = signal * r` without `.shift(1)`: each position earns the return it was computed from. | correct | restates s0 to s7; figures C |
| l6 | `screens[0].prose` | The engine from l5 filled every order at the open, as if shares were free to trade. Here is a real book for... | correct | A; half-spread cost of a market order (Harris, Trading and Exchanges (2003) ch. 14) |
| l6 | `screens[0].widget.answer` | key 10 (tol 0.005) | correct | A; half-spread cost of a market order (Harris, Trading and Exchanges (2003) ch. 14); key recomputed |
| l6 | `screens[0].widget.accept` | £10.00: $500 \times (100.02 - 100.00)$. | correct | A; half-spread cost of a market order (Harris, Trading and Exchanges (2003) ch. 14) |
| l6 | `screens[0].widget.wrong.full` | slip full = 20 (tol 0.005) | correct | A; half-spread cost of a market order (Harris, Trading and Exchanges (2003) ch. 14); slip recomputed from its named mistake; window clear of the key (B) |
| l6 | `screens[0].widget.wrong.per-share` | slip per-share = 0.02 (tol 0.0005) | correct | A; half-spread cost of a market order (Harris, Trading and Exchanges (2003) ch. 14); slip recomputed from its named mistake; window clear of the key (B) |
| l6 | `screens[0].widget.wrong.total` | slip total = 50010 (tol 0.5) | correct | A; half-spread cost of a market order (Harris, Trading and Exchanges (2003) ch. 14); slip recomputed from its named mistake; window clear of the key (B) |
| l6 | `screens[0].hints[0]` | A market buy takes the best ask. | correct | A; half-spread cost of a market order (Harris, Trading and Exchanges (2003) ch. 14) |
| l6 | `screens[0].hints[1]` | The best ask is £100.02, with 700 shares: enough for the whole order. | correct | A; half-spread cost of a market order (Harris, Trading and Exchanges (2003) ch. 14) |
| l6 | `screens[0].hints[2]` | Each share pays 2p over the mid: $500 \times £0.02$. | correct | A; half-spread cost of a market order (Harris, Trading and Exchanges (2003) ch. 14) |
| l6 | `screens[0].feedback.correct` | Each share pays 2p over the mid: £10.00 in all. | correct | A; half-spread cost of a market order (Harris, Trading and Exchanges (2003) ch. 14) |
| l6 | `screens[0].feedback.generic` | Not quite right. Compare the price paid with the mid, then multiply by the shares. | correct | A; half-spread cost of a market order (Harris, Trading and Exchanges (2003) ch. 14) |
| l6 | `screens[0].feedback.byKey.full` | You charged the whole spread, 4p. A buy pays only from the mid up to the ask. | correct | A; half-spread cost of a market order (Harris, Trading and Exchanges (2003) ch. 14) |
| l6 | `screens[0].feedback.byKey.per-share` | That is the cost per share. The order is for 500 shares. | correct | A; half-spread cost of a market order (Harris, Trading and Exchanges (2003) ch. 14) |
| l6 | `screens[0].feedback.byKey.total` | That is the whole bill. The question asks for the part above the mid. | correct | A; half-spread cost of a market order (Harris, Trading and Exchanges (2003) ch. 14) |
| l6 | `screens[0].explain.text` | The order fills at £100.02, two pence above the mid. That is £10.00 on 500 shares, before any commission. S... | correct | A; half-spread cost of a market order (Harris, Trading and Exchanges (2003) ch. 14) |
| l6 | `screens[1].prose` | The lookback-1 rule from l5, on `make_bars()` with 10,000 shares, made £495,327 gross. It traded £1.37bn of... | correct | C recomputed: £495,327, £1.37bn, £61,150, 0.60, line and 3.17 bp |
| l6 | `screens[1].canvas.caption` | Half spread {{fixed(p1.x, 2)}} bp: net {{money(1000 * (434.177 - 136.858 * p1.x), "£", 0)}} | correct | C recomputed: £495,327, £1.37bn, £61,150, 0.60, line and 3.17 bp |
| l6 | `screens[1].canvas.functions` | 434.177 - 136.858*x | correct | C recomputed: £495,327, £1.37bn, £61,150, 0.60, line and 3.17 bp |
| l6 | `screens[1].widget.answer` | key 3.17 (tol 0.05) | correct | C recomputed: £495,327, £1.37bn, £61,150, 0.60, line and 3.17 bp; key recomputed |
| l6 | `screens[1].widget.accept` | 3.17 bp: $434{,}177 / 136{,}858 = 3.17$. | correct | C recomputed: £495,327, £1.37bn, £61,150, 0.60, line and 3.17 bp |
| l6 | `screens[1].widget.wrong.no-comm` | slip no-comm = 3.62 (tol 0.05) | correct | C recomputed: £495,327, £1.37bn, £61,150, 0.60, line and 3.17 bp; slip recomputed from its named mistake; window clear of the key (B) |
| l6 | `screens[1].hints[0]` | Drag the dot until the caption's net P&L reaches zero. | correct | C recomputed: £495,327, £1.37bn, £61,150, 0.60, line and 3.17 bp |
| l6 | `screens[1].feedback.correct` | At about 3.17 bp the rule's edge is used up. | correct | C recomputed: £495,327, £1.37bn, £61,150, 0.60, line and 3.17 bp |
| l6 | `screens[1].feedback.generic` | Not quite right. Find where the line crosses zero. | correct | C recomputed: £495,327, £1.37bn, £61,150, 0.60, line and 3.17 bp |
| l6 | `screens[1].feedback.byKey.no-comm` | You left the commission out: £495,327 over £136,858 a bp is 3.62. The £61,150 commission comes off first. | correct | C recomputed: £495,327, £1.37bn, £61,150, 0.60, line and 3.17 bp |
| l6 | `screens[1].explain.text` | Net P&L is a straight line: £434,177 after commission, less £136,858 for each bp. It crosses zero at 3.17 b... | correct | C recomputed: £495,327, £1.37bn, £61,150, 0.60, line and 3.17 bp |
| l6 | `screens[2].prose` | Our engine charges two things on every fill. A **commission** of £0.005 a share, at least £1, as a stand-in... | correct | A table |
| l6 | `screens[2].canvas.rows` | table: Buy 500 £100.00 £0.005 a share, min £1 2 bp | correct | A table |
| l6 | `screens[2].widget.rows` | keys [2.5, 10, 12.5] | correct | A table; cells recomputed |
| l6 | `screens[2].hints[0]` | Commission is per share; the spread charge is a share of the traded value. | correct | A table |
| l6 | `screens[2].hints[1]` | The traded value is $500 \times £100 = £50{,}000$; 2 bp of it is $£50{,}000 \times 0.0002$. | correct | A table |
| l6 | `screens[2].hints[2]` | Commission $500 \times 0.005 = £2.50$, spread $£10.00$, total $£12.50$. | correct | A table |
| l6 | `screens[2].feedback.correct` | £2.50 commission plus £10.00 spread: £12.50. | correct | A table |
| l6 | `screens[2].feedback.generic` | Not quite right. Commission is £0.005 a share; the half spread is 2 bp of £50,000. | correct | A table |
| l6 | `screens[2].explain.text` | The spread charge is the £10.00 you met on the first screen, now written as 2 bp of £50,000. The commission... | correct | A table |
| l6 | `screens[3].prose` | Same share, same tariff. Now the order is to buy 100 shares at £100.00. | correct | A |
| l6 | `screens[3].canvas.rows` | table: Buy 100 £100.00 £0.005 a share, min £1 2 bp | correct | A |
| l6 | `screens[3].widget.answer` | key 3 (tol 0.005) | correct | A; key recomputed |
| l6 | `screens[3].widget.accept` | £3.00: commission $\max(0.50, 1) = £1.00$ plus spread $£2.00$. | correct | A |
| l6 | `screens[3].widget.wrong.no-min` | slip no-min = 2.5 (tol 0.005) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| l6 | `screens[3].widget.wrong.min-only` | slip min-only = 1 (tol 0.005) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| l6 | `screens[3].hints[0]` | Work out the commission before the minimum, then apply it. | correct | A |
| l6 | `screens[3].hints[1]` | $100 \times £0.005 = £0.50$, below the £1 minimum. | correct | A |
| l6 | `screens[3].hints[2]` | Commission £1.00, spread $£10{,}000 \times 0.0002 = £2.00$. | correct | A |
| l6 | `screens[3].feedback.correct` | The minimum lifts the commission to £1: £3.00 in all. | correct | A |
| l6 | `screens[3].feedback.generic` | Not quite right. Apply the £1 minimum to the commission, then add the spread. | correct | A |
| l6 | `screens[3].feedback.byKey.no-min` | You charged £0.50 commission. The tariff has a £1 minimum. | correct | A |
| l6 | `screens[3].feedback.byKey.min-only` | You charged the commission only. The spread is 2 bp of £10,000, another £2. | correct | A |
| l6 | `screens[3].explain.text` | £0.50 of commission is below the £1 floor, so the floor applies. The spread still costs 2 bp of £10,000. On... | correct | A |
| l6 | `screens[4].prose` | The engine calls the cost function on every order it fills, buys and sells alike. | correct | arithmetic of both ticked options; cost uses /q/ |
| l6 | `screens[4].canvas.rows` | table: £0.005 a share, min £1 2 bp | correct | arithmetic of both ticked options; cost uses /q/ |
| l6 | `screens[4].widget.options.sell` | KEY: Sell 300 at £100.00: £1.50 + £6.00 = £7.50 | correct | arithmetic of both ticked options; cost uses /q/ |
| l6 | `screens[4].widget.options.big` | KEY: Buy 1,000 at £50.00: £5.00 + £10.00 = £15.00 | correct | arithmetic of both ticked options; cost uses /q/ |
| l6 | `screens[4].widget.options.zero` | wrong option: An order of 0 shares: £1.00, the minimum | correct | arithmetic of both ticked options; cost uses /q/ |
| l6 | `screens[4].widget.options.zero.why` | You applied the minimum to an order that never trades. No trade means no ticket and no cost. | correct | arithmetic of both ticked options; cost uses /q/ |
| l6 | `screens[4].widget.options.free-sell` | wrong option: Sell 300 at £100.00: £0, since a sale brings cash in | correct | arithmetic of both ticked options; cost uses /q/ |
| l6 | `screens[4].widget.options.free-sell.why` | You let sales off. A seller hits the bid, half a spread below the mid, and pays commission too. | correct | arithmetic of both ticked options; cost uses /q/ |
| l6 | `screens[4].hints[0]` | Every trade pays commission and half the spread; a non-trade pays nothing. | correct | arithmetic of both ticked options; cost uses /q/ |
| l6 | `screens[4].hints[1]` | A sale costs exactly what a buy of the same size costs. | correct | arithmetic of both ticked options; cost uses /q/ |
| l6 | `screens[4].hints[2]` | Check the two sums: $300 \times 0.005 + 300 \times 100 \times 0.0002$, and $1{,}000 \times 0.005 + 50{,}000... | correct | arithmetic of both ticked options; cost uses /q/ |
| l6 | `screens[4].feedback.correct` | Sales cost the same as buys, and a zero order costs nothing. | correct | arithmetic of both ticked options; cost uses /q/ |
| l6 | `screens[4].feedback.generic` | Not quite right. Charge every trade by its size, whichever way it goes, and nothing for no trade. | correct | arithmetic of both ticked options; cost uses /q/ |
| l6 | `screens[4].feedback.byKey.zero` | You charged the minimum on a zero order. Nothing trades, so nothing is charged. | correct | arithmetic of both ticked options; cost uses /q/ |
| l6 | `screens[4].feedback.byKey.free-sell` | You let a sale off. It crosses half the spread and pays commission like a buy. | correct | arithmetic of both ticked options; cost uses /q/ |
| l6 | `screens[4].explain.text` | The model uses $/q/$, so direction does not matter. A zero order is the edge case: the target did not chang... | correct | arithmetic of both ticked options; cost uses /q/ |
| l6 | `screens[5].prose` | You buy 500 shares at £100.00 and later sell all 500 at £100.00; the mid did not move. Same tariff, half sp... | correct | A options; a round trip pays the whole spread once (Harris, Trading and Exchanges (2003) ch. 14) |
| l6 | `screens[5].canvas.rows` | table: Buy 500 £100.00; Sell 500 £100.00 | correct | A options; a round trip pays the whole spread once (Harris, Trading and Exchanges (2003) ch. 14) |
| l6 | `screens[5].widget.options.right` | KEY: £25.00 | correct | A options; a round trip pays the whole spread once (Harris, Trading and Exchanges (2003) ch. 14) |
| l6 | `screens[5].widget.options.full` | wrong option: £45.00 | correct | A options; a round trip pays the whole spread once (Harris, Trading and Exchanges (2003) ch. 14) |
| l6 | `screens[5].widget.options.full.why` | You charged the full 4 bp spread on each leg. Each leg crosses only from the mid to one side: half the spread. | correct | A options; a round trip pays the whole spread once (Harris, Trading and Exchanges (2003) ch. 14) |
| l6 | `screens[5].widget.options.buys` | wrong option: £15.00 | correct | A options; a round trip pays the whole spread once (Harris, Trading and Exchanges (2003) ch. 14) |
| l6 | `screens[5].widget.options.buys.why` | You charged the spread on the buy only. The sale hits the bid, half a spread below the mid. | correct | A options; a round trip pays the whole spread once (Harris, Trading and Exchanges (2003) ch. 14) |
| l6 | `screens[5].widget.options.one` | wrong option: £12.50 | correct | A options; a round trip pays the whole spread once (Harris, Trading and Exchanges (2003) ch. 14) |
| l6 | `screens[5].widget.options.one.why` | You costed one leg. A round trip is two fills, and each pays. | correct | A options; a round trip pays the whole spread once (Harris, Trading and Exchanges (2003) ch. 14) |
| l6 | `screens[5].hints[0]` | How many fills is a round trip? | correct | A options; a round trip pays the whole spread once (Harris, Trading and Exchanges (2003) ch. 14) |
| l6 | `screens[5].hints[1]` | Each fill costs what the £12.50 ticket cost. | correct | A options; a round trip pays the whole spread once (Harris, Trading and Exchanges (2003) ch. 14) |
| l6 | `screens[5].hints[2]` | Two fills of £12.50 each. | correct | A options; a round trip pays the whole spread once (Harris, Trading and Exchanges (2003) ch. 14) |
| l6 | `screens[5].feedback.correct` | Two fills at £12.50: the round trip pays the whole spread once, plus two commissions. | correct | A options; a round trip pays the whole spread once (Harris, Trading and Exchanges (2003) ch. 14) |
| l6 | `screens[5].feedback.generic` | Not quite right. Cost each leg as its own fill. | correct | A options; a round trip pays the whole spread once (Harris, Trading and Exchanges (2003) ch. 14) |
| l6 | `screens[5].feedback.byKey.full` | You charged the full spread on both legs, so the spread is counted twice. Each leg crosses half of it. | correct | A options; a round trip pays the whole spread once (Harris, Trading and Exchanges (2003) ch. 14) |
| l6 | `screens[5].feedback.byKey.buys` | You charged the spread on the buy only. The sale crosses the other half. | correct | A options; a round trip pays the whole spread once (Harris, Trading and Exchanges (2003) ch. 14) |
| l6 | `screens[5].feedback.byKey.one` | You costed one leg. The sale is a second fill with its own cost. | correct | A options; a round trip pays the whole spread once (Harris, Trading and Exchanges (2003) ch. 14) |
| l6 | `screens[5].explain.text` | Each leg pays £2.50 commission and £10.00 of half spread. Together the two halves make the whole 4p spread ... | correct | A options; a round trip pays the whole spread once (Harris, Trading and Exchanges (2003) ch. 14) |
| l6 | `screens[6].prose` | Put the model in code. `qty` is negative for a sale. The engine from l5 already calls `costs(qty, price)` o... | correct | C: £62,274.03, mostly spread; E mutants reach tests 3, 4, 5 (grade-all) |
| l6 | `screens[6].canvas.lines` | >>> trade_cost(500, 100.0) / 12.5 / >>> trade_cost(100, 100.0) / 3.0 | correct | C: £62,274.03, mostly spread; E mutants reach tests 3, 4, 5 (grade-all) |
| l6 | `screens[6].widget.solution` | solution: return commission + spread | correct | C: £62,274.03, mostly spread; E mutants reach tests 3, 4, 5 (grade-all); solution passes, starter fails (grade-all --code; l8 under my runs) |
| l6 | `screens[6].widget.tests` | 12 hidden tests, e.g. round(trade_cost(500, 100.0), 6) -> 12.5 | correct | C: £62,274.03, mostly spread; E mutants reach tests 3, 4, 5 (grade-all) |
| l6 | `screens[6].widget.how` | Check runs 12 hidden tests. Ten are costs (a zero order, sales, the minimum, other tariffs), each rounded t... | correct | C: £62,274.03, mostly spread; E mutants reach tests 3, 4, 5 (grade-all) |
| l6 | `screens[6].widget.mutants[0]` | mutant: a zero order pays the minimum first fails test 3 | correct | C: £62,274.03, mostly spread; E mutants reach tests 3, 4, 5 (grade-all); replayed under Pyodide |
| l6 | `screens[6].widget.mutants[1]` | mutant: no abs first fails test 4 | correct | C: £62,274.03, mostly spread; E mutants reach tests 3, 4, 5 (grade-all); replayed under Pyodide |
| l6 | `screens[6].widget.mutants[2]` | mutant: a negative cost on a sale first fails test 4 | correct | C: £62,274.03, mostly spread; E mutants reach tests 3, 4, 5 (grade-all); replayed under Pyodide |
| l6 | `screens[6].widget.mutants[3]` | mutant: minimum applied to buys only first fails test 5 | correct | C: £62,274.03, mostly spread; E mutants reach tests 3, 4, 5 (grade-all); replayed under Pyodide |
| l6 | `screens[6].hints[0]` | Return 0.0 straight away for a zero order. | correct | C: £62,274.03, mostly spread; E mutants reach tests 3, 4, 5 (grade-all) |
| l6 | `screens[6].hints[1]` | Use `abs(qty)` for both parts; apply `max(..., minimum)` to the commission only. | correct | C: £62,274.03, mostly spread; E mutants reach tests 3, 4, 5 (grade-all) |
| l6 | `screens[6].hints[2]` | `max(per_share * q, minimum) + q * price * half_spread_bp / 10_000` with `q = abs(qty)`. | correct | C: £62,274.03, mostly spread; E mutants reach tests 3, 4, 5 (grade-all) |
| l6 | `screens[6].feedback.correct` | Every case passes, and on `make_bars(250)` the rule paid £62,274.03 in costs. | correct | C: £62,274.03, mostly spread; E mutants reach tests 3, 4, 5 (grade-all) |
| l6 | `screens[6].feedback.generic` | Not quite right. Read the first failing case: zero orders, sales and the minimum are the usual culprits. | correct | C: £62,274.03, mostly spread; E mutants reach tests 3, 4, 5 (grade-all) |
| l6 | `screens[6].feedback.byKey.test-3` | A zero order should cost 0.0. Return before the minimum is applied. | correct | C: £62,274.03, mostly spread; E mutants reach tests 3, 4, 5 (grade-all); E: its named mistake first fails this test |
| l6 | `screens[6].feedback.byKey.test-4` | A sale costs the same as a buy. Use `abs(qty)`. | correct | C: £62,274.03, mostly spread; E mutants reach tests 3, 4, 5 (grade-all); E: its named mistake first fails this test |
| l6 | `screens[6].feedback.byKey.test-5` | A small sale should hit the £1 minimum. Apply `max` to the commission, using `abs(qty)`. | correct | C: £62,274.03, mostly spread; E mutants reach tests 3, 4, 5 (grade-all); E: its named mistake first fails this test |
| l6 | `screens[6].explain.text` | The early return is the edge case: without it, a zero order pays £1. With `abs(qty)` a sale pays like a buy... | correct | C: £62,274.03, mostly spread; E mutants reach tests 3, 4, 5 (grade-all) |
| l6 | `screens[7].prose` | Now report the rule at several costs, as `fin-ml` l10 does. The engine holds a fixed 10,000 shares, not a f... | correct | E mutants reach tests 1 and 2 (grade-all); returns on the fixed £1m stated |
| l6 | `screens[7].canvas.lines` | >>> net_sharpe_table(make_bars(500), [1, 2], [0.0, 2.5, 10.0]) / 0.0 2.5 10.0 / 1 ... ... ... / 2 ... ... ... | correct | E mutants reach tests 1 and 2 (grade-all); returns on the fixed £1m stated |
| l6 | `screens[7].widget.solution` | solution: return pd.DataFrame(table, index=list(lookbacks)) | correct | E mutants reach tests 1 and 2 (grade-all); returns on the fixed £1m stated; solution passes, starter fails (grade-all --code; l8 under my runs) |
| l6 | `screens[7].widget.tests` | 5 hidden tests, e.g. t.values.tolist() -> [[0.082, -0.352, -1.645], [0.349, 0.132, -0.518]] | correct | E mutants reach tests 1 and 2 (grade-all); returns on the fixed £1m stated |
| l6 | `screens[7].widget.how` | Check runs 5 hidden tests on `make_bars(500)` and `make_bars(300)`: the table's values, its index and colum... | correct | E mutants reach tests 1 and 2 (grade-all); returns on the fixed £1m stated |
| l6 | `screens[7].widget.mutants[0]` | mutant: returns on yesterday's equity first fails test 1 | correct | E mutants reach tests 1 and 2 (grade-all); returns on the fixed £1m stated; replayed under Pyodide |
| l6 | `screens[7].widget.mutants[1]` | mutant: the column's h not passed first fails test 1 | correct | E mutants reach tests 1 and 2 (grade-all); returns on the fixed £1m stated; replayed under Pyodide |
| l6 | `screens[7].widget.mutants[2]` | mutant: index not set first fails test 2 | correct | E mutants reach tests 1 and 2 (grade-all); returns on the fixed £1m stated; replayed under Pyodide |
| l6 | `screens[7].hints[0]` | Each cell is one engine run with its own cost function. | correct | E mutants reach tests 1 and 2 (grade-all); returns on the fixed £1m stated |
| l6 | `screens[7].hints[1]` | `costs = lambda q, p: trade_cost(q, p, half_spread_bp=h)`; then `backtest(bars, targets, costs=costs)['equi... | correct | E mutants reach tests 1 and 2 (grade-all); returns on the fixed £1m stated |
| l6 | `screens[7].hints[2]` | `daily = equity.diff().dropna() / 1_000_000`. | correct | E mutants reach tests 1 and 2 (grade-all); returns on the fixed £1m stated |
| l6 | `screens[7].feedback.correct` | One row per lookback, one column per cost, and every cost lowers the Sharpe. | correct | E mutants reach tests 1 and 2 (grade-all); returns on the fixed £1m stated |
| l6 | `screens[7].feedback.generic` | Not quite right. Check that each run uses its own half spread and that returns are equity changes over £1m. | correct | E mutants reach tests 1 and 2 (grade-all); returns on the fixed £1m stated |
| l6 | `screens[7].feedback.byKey.test-1` | Your table's values differ. Run the engine once per cell with `trade_cost(q, p, half_spread_bp=h)`, and div... | correct | E mutants reach tests 1 and 2 (grade-all); returns on the fixed £1m stated; E: its named mistake first fails this test |
| l6 | `screens[7].feedback.byKey.test-2` | Your index or columns differ. Rows are lookbacks, columns are half spreads. | correct | E mutants reach tests 1 and 2 (grade-all); returns on the fixed £1m stated; E: its named mistake first fails this test |
| l6 | `screens[7].explain.text` | Each cell is a full engine run, so the cost goes through the same fills as the trades. Even the 0.0 column ... | correct | E mutants reach tests 1 and 2 (grade-all); returns on the fixed £1m stated |
| l6 | `screens[8].prose` | Every ticket in this lesson used one formula. For an order of $q$ shares at price $p$, with commission $c_s... | correct | A |
| l6 | `screens[8].widget.answer` | key 15 (tol 0.005) | correct | A; key recomputed |
| l6 | `screens[8].widget.accept` | £15.00: $\max(5, 1) + 20{,}000 \times 0.0005$. | correct | A |
| l6 | `screens[8].widget.wrong.no-comm` | slip no-comm = 10 (tol 0.005) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| l6 | `screens[8].feedback.correct` | £5.00 commission plus £10.00 spread. | correct | A |
| l6 | `screens[8].feedback.generic` | Not quite right. Commission is $0.005 \times 1{,}000$; the spread is 5 bp of £20,000. | correct | A |
| l6 | `screens[8].feedback.byKey.no-comm` | You left out the commission of $1{,}000 \times £0.005 = £5$. | correct | A |
| l6 | `screens[8].explain.text` | The commission is $\max(5, 1) = £5$. The spread part is 5 bp of £20,000, £10. Both follow $/q/$, so the sal... | correct | A |
| l6 | `screens[9].prose` | A desk rule from `fin-ml` l10: a signal must survive twice its expected cost. This share's half spread is a... | correct | C bars recomputed; ratio of shares traded 1.58; D10 fresh seeds |
| l6 | `screens[9].widget.options.right` | KEY: Lookback 2 is better at 2.5 bp, but at 5 bp neither keeps an edge. | correct | C bars recomputed; ratio of shares traded 1.58; D10 fresh seeds |
| l6 | `screens[9].widget.options.gross` | wrong option: Lookback 1 is the one to trade: it has the higher Sharpe. | correct | C bars recomputed; ratio of shares traded 1.58; D10 fresh seeds |
| l6 | `screens[9].widget.options.gross.why` | You read the gross bars. Lookback 1 trades about 1.6 times as many shares, so costs take its lead away by 1... | correct | C bars recomputed; ratio of shares traded 1.58; D10 fresh seeds |
| l6 | `screens[9].widget.options.both` | wrong option: Both pass: their Sharpes are positive at 2.5 bp. | correct | C bars recomputed; ratio of shares traded 1.58; D10 fresh seeds |
| l6 | `screens[9].widget.options.both.why` | You tested at the expected cost. The rule asks for twice it, 5 bp, where lookback 1 is at −0.30 and lookbac... | correct | C bars recomputed; ratio of shares traded 1.58; D10 fresh seeds |
| l6 | `screens[9].widget.options.neither` | wrong option: Neither ever had an edge. | correct | C bars recomputed; ratio of shares traded 1.58; D10 fresh seeds |
| l6 | `screens[9].widget.options.neither.why` | You ignored the gross bars. Both are positive before costs; the edge is real but small. | correct | C bars recomputed; ratio of shares traded 1.58; D10 fresh seeds |
| l6 | `screens[9].hints[0]` | Find the 5 bp pair of bars. | correct | C bars recomputed; ratio of shares traded 1.58; D10 fresh seeds |
| l6 | `screens[9].hints[1]` | Lookback 1 is at −0.30 there; lookback 2 at 0.01. | correct | C bars recomputed; ratio of shares traded 1.58; D10 fresh seeds |
| l6 | `screens[9].hints[2]` | A Sharpe of 0.01 is no edge. At the expected 2.5 bp, lookback 2 keeps 0.24 against 0.11. | correct | C bars recomputed; ratio of shares traded 1.58; D10 fresh seeds |
| l6 | `screens[9].feedback.correct` | The edge is real but thin, and twice the expected cost erases it. | correct | C bars recomputed; ratio of shares traded 1.58; D10 fresh seeds |
| l6 | `screens[9].feedback.generic` | Not quite right. Compare the two lookbacks at 2.5 bp, then at 5 bp. | correct | C bars recomputed; ratio of shares traded 1.58; D10 fresh seeds |
| l6 | `screens[9].explain.text` | Lookback 1 wins gross, 0.60 against 0.51, but trades about 1.6 times as many shares. By 1 bp the order flip... | correct | C bars recomputed; ratio of shares traded 1.58; D10 fresh seeds |
| l6 | `screens[10].prose` | The rule's typical order is a flip of 20,000 shares at about £100. Broker A charges £0.005 a share and your... | correct | A |
| l6 | `screens[10].canvas.rows` | table: A £0.005 a share, min £1 2 bp; B none 3 bp | correct | A |
| l6 | `screens[10].widget.answer` | key 100 (tol 0.5) | correct | A; key recomputed |
| l6 | `screens[10].widget.accept` | £100: A costs $100 + 400 = £500$, B costs $£600$. | correct | A |
| l6 | `screens[10].widget.wrong.minus` | slip minus = -100 (tol 0.5) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| l6 | `screens[10].widget.wrong.spread-only` | slip spread-only = 200 (tol 0.5) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| l6 | `screens[10].hints[0]` | Cost one flip at each broker with the same formula. | correct | A |
| l6 | `screens[10].hints[1]` | The traded value is £2,000,000. A: commission £100 plus 2 bp; B: 3 bp. | correct | A |
| l6 | `screens[10].hints[2]` | A: $100 + 400 = £500$. B: $£600$. | correct | A |
| l6 | `screens[10].feedback.correct` | The free broker costs £100 more on every flip. | correct | A |
| l6 | `screens[10].feedback.generic` | Not quite right. Cost each broker's flip in full, then take B minus A. | correct | A |
| l6 | `screens[10].feedback.byKey.minus` | You took A minus B. B is the dearer one. | correct | A |
| l6 | `screens[10].feedback.byKey.spread-only` | You compared spreads only. A also charges £100 of commission. | correct | A |
| l6 | `screens[10].explain.text` | On £2m traded, 1 bp is £200, while A's commission is only £100. A wider fill outweighs a missing commission... | correct | A |
| l6 | `quiz[0].prose` | A buy of 2,000 shares at £25.00. Commission £0.005 a share, minimum £1; half spread 4 bp. | correct | A |
| l6 | `quiz[0].widget.answer` | key 30 (tol 0.005) | correct | A; key recomputed |
| l6 | `quiz[0].widget.accept` | £30.00: $10 + 50{,}000 \times 0.0004$. | correct | A |
| l6 | `quiz[0].widget.wrong.full` | slip full = 50 (tol 0.005) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| l6 | `quiz[0].feedback.correct` | £10 commission plus £20 spread. | correct | A |
| l6 | `quiz[0].feedback.generic` | Not quite right. Commission per share, then 4 bp of the traded value. | correct | A |
| l6 | `quiz[0].feedback.byKey.full` | You charged 8 bp, the whole spread. Each fill crosses half of it. | correct | A |
| l6 | `quiz[0].explain.text` | Commission is $2{,}000 \times 0.005 = £10$. The traded value is £50,000 and 4 bp of it is £20. | correct | A |
| l6 | `quiz[1].prose` | Today's target equals yesterday's, so the order is 0 shares. | correct | restates s4 |
| l6 | `quiz[1].widget.options.zero` | KEY: 0.0 | correct | restates s4 |
| l6 | `quiz[1].widget.options.min` | wrong option: 1.0 | correct | restates s4 |
| l6 | `quiz[1].widget.options.min.why` | You applied the minimum to a non-trade. No order is sent, so nothing is charged. | correct | restates s4 |
| l6 | `quiz[1].widget.options.spread` | wrong option: 0.02 | correct | restates s4 |
| l6 | `quiz[1].widget.options.spread.why` | You charged a spread on no shares. Both parts scale with $/q/$, which is 0. | correct | restates s4 |
| l6 | `quiz[1].feedback.correct` | No trade, no cost. | correct | restates s4 |
| l6 | `quiz[1].feedback.generic` | Not quite right. Does anything trade? | correct | restates s4 |
| l6 | `quiz[1].explain.text` | A zero order never reaches the broker. The function returns 0.0 before it applies the minimum. | correct | restates s4 |
| l6 | `quiz[2].prose` | A round trip of 1,000 shares at £50.00, with £0.005 a share (minimum £1) and a 2 bp half spread. | correct | A |
| l6 | `quiz[2].widget.answer` | key 30 (tol 0.005) | correct | A; key recomputed |
| l6 | `quiz[2].widget.accept` | £30.00: two fills of $5 + 10$. | correct | A |
| l6 | `quiz[2].widget.wrong.one` | slip one = 15 (tol 0.005) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| l6 | `quiz[2].widget.wrong.full` | slip full = 50 (tol 0.005) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| l6 | `quiz[2].feedback.correct` | Two fills of £15. | correct | A |
| l6 | `quiz[2].feedback.generic` | Not quite right. Cost each leg, then add. | correct | A |
| l6 | `quiz[2].feedback.byKey.one` | You costed one leg. A round trip has two. | correct | A |
| l6 | `quiz[2].feedback.byKey.full` | You charged the whole spread on each leg. | correct | A |
| l6 | `quiz[2].explain.text` | Each leg: £5 commission and 2 bp of £50,000, £10. Two legs make £30. | correct | A |
| l6 | `quiz[3].prose` | A rule made £30,000 after commission, before any spread. It traded £60m of shares. | correct | A |
| l6 | `quiz[3].widget.answer` | key 5 (tol 0.01) | correct | A; key recomputed |
| l6 | `quiz[3].widget.accept` | 5 bp: $30{,}000 / 60{,}000{,}000 \times 10^4$. | correct | A |
| l6 | `quiz[3].widget.wrong.pct` | slip pct = 0.05 (tol 0.001) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| l6 | `quiz[3].feedback.correct` | Each £1 traded carries 5 bp of edge. | correct | A |
| l6 | `quiz[3].feedback.generic` | Not quite right. Divide the P&L by the traded value and write it in bp. | correct | A |
| l6 | `quiz[3].feedback.byKey.pct` | That is the break-even as a percentage. 1 bp is 0.01%, so 0.05% is 5 bp. | correct | A |
| l6 | `quiz[3].explain.text` | £30,000 over £60m is 0.0005 of what it traded, which is 5 bp. Any half spread above that makes it lose. | correct | A |
| l6 | `summary.ideas[0]` | Every fill pays a commission (here £0.005 a share, at least £1) and half the spread in bp of the traded val... | correct | restates s0 to s9; figures C |
| l6 | `summary.ideas[1]` | A round trip pays the whole spread once: half on the buy, half on the sale. | correct | restates s0 to s9; figures C |
| l6 | `summary.ideas[2]` | Costs follow units traded: the lookback-1 rule's £434,177 after commission is gone at a half spread of 3.17... | correct | restates s0 to s9; figures C |
| l6 | `summary.formula` | \text{cost}(q, p) = \max(c_s /q/, m) + /q/\,p\,\dfrac{h}{10^4}, \quad \text{cost}(0, p) = 0 / Use $/q/$: sa... | correct | restates s0 to s9; figures C |
| l6 | `summary.trap` | Charging the full spread on each leg, or charging only buys. Each fill crosses half the spread, whichever w... | correct | restates s0 to s9; figures C |
| l7 | `screens[0].prose` | A bigger order now. The rule wants 6,000 shares at once with a market buy. The best ask has only 2,000 shar... | correct | A: £600,190 / 6,000; walking the book (micro l2, pointer checked) |
| l7 | `screens[0].widget.answer` | key 100.0317 (tol 0.0005) | correct | A: £600,190 / 6,000; walking the book (micro l2, pointer checked); key recomputed |
| l7 | `screens[0].widget.accept` | £100.0317: $(2{,}000 \times 100.02 + 2{,}500 \times 100.03 + 1{,}500 \times 100.05) / 6{,}000$. | correct | A: £600,190 / 6,000; walking the book (micro l2, pointer checked) |
| l7 | `screens[0].widget.wrong.best` | slip best = 100.02 (tol 0.0005) | correct | A: £600,190 / 6,000; walking the book (micro l2, pointer checked); slip recomputed from its named mistake; window clear of the key (B) |
| l7 | `screens[0].widget.wrong.plain-mean` | slip plain-mean = 100.0333 (tol 0.0005) | correct | A: £600,190 / 6,000; walking the book (micro l2, pointer checked); slip recomputed from its named mistake; window clear of the key (B) |
| l7 | `screens[0].widget.wrong.last` | slip last = 100.05 (tol 0.0005) | correct | A: £600,190 / 6,000; walking the book (micro l2, pointer checked); slip recomputed from its named mistake; window clear of the key (B) |
| l7 | `screens[0].hints[0]` | Fill level by level until 6,000 shares are bought. | correct | A: £600,190 / 6,000; walking the book (micro l2, pointer checked) |
| l7 | `screens[0].hints[1]` | 2,000 at £100.02, 2,500 at £100.03, and the last 1,500 at £100.05. | correct | A: £600,190 / 6,000; walking the book (micro l2, pointer checked) |
| l7 | `screens[0].hints[2]` | Total paid £600,190; divide by 6,000. | correct | A: £600,190 / 6,000; walking the book (micro l2, pointer checked) |
| l7 | `screens[0].feedback.correct` | The order pays £100.0317 on average, above the best ask. | correct | A: £600,190 / 6,000; walking the book (micro l2, pointer checked) |
| l7 | `screens[0].feedback.generic` | Not quite right. Weight each level's price by the shares bought there. | correct | A: £600,190 / 6,000; walking the book (micro l2, pointer checked) |
| l7 | `screens[0].feedback.byKey.best` | You priced every share at the best ask. Only 2,000 were there. | correct | A: £600,190 / 6,000; walking the book (micro l2, pointer checked) |
| l7 | `screens[0].feedback.byKey.plain-mean` | You averaged the three prices equally. Weight each by the shares bought at it. | correct | A: £600,190 / 6,000; walking the book (micro l2, pointer checked) |
| l7 | `screens[0].feedback.byKey.last` | That is the last level's price. Only 1,500 shares paid it. | correct | A: £600,190 / 6,000; walking the book (micro l2, pointer checked) |
| l7 | `screens[0].explain.text` | The order took 2,000 at £100.02, 2,500 at £100.03 and 1,500 at £100.05: £600,190 in all. That averages £100... | correct | A: £600,190 / 6,000; walking the book (micro l2, pointer checked) |
| l7 | `screens[1].prose` | Our l6 model assumed every share filled at the best ask, £100.02: the mid plus half the spread. The gap bet... | correct | A: slippage is fill minus assumed price |
| l7 | `screens[1].widget.answer` | key 1.1667 (tol 0.01) | correct | A: slippage is fill minus assumed price; key recomputed |
| l7 | `screens[1].widget.accept` | 1.17 bp: $(100.0317 - 100.02) / 100 \times 10^4$. | correct | A: slippage is fill minus assumed price |
| l7 | `screens[1].widget.wrong.from-mid` | slip from-mid = 3.1667 (tol 0.01) | correct | A: slippage is fill minus assumed price; slip recomputed from its named mistake; window clear of the key (B) |
| l7 | `screens[1].widget.wrong.pence` | slip pence = 0.0117 (tol 0.0005) | correct | A: slippage is fill minus assumed price; slip recomputed from its named mistake; window clear of the key (B) |
| l7 | `screens[1].hints[0]` | Compare the average fill with £100.02, not with the mid. | correct | A: slippage is fill minus assumed price |
| l7 | `screens[1].hints[1]` | The gap is £100.0317 − £100.02 = £0.0117 a share. | correct | A: slippage is fill minus assumed price |
| l7 | `screens[1].hints[2]` | £0.0117 on £100 is 0.000117, which is 1.17 bp. | correct | A: slippage is fill minus assumed price |
| l7 | `screens[1].feedback.correct` | 1.17 bp the cost model did not charge. | correct | A: slippage is fill minus assumed price |
| l7 | `screens[1].feedback.generic` | Not quite right. Measure from the price the model assumed, £100.02, and write the gap in bp of £100. | correct | A: slippage is fill minus assumed price |
| l7 | `screens[1].feedback.byKey.from-mid` | You measured from the mid. The model already charged the 2 bp half spread; slippage is what it missed. | correct | A: slippage is fill minus assumed price |
| l7 | `screens[1].feedback.byKey.pence` | That is the gap in pounds per share. Divide by £100 and multiply by 10,000 for bp. | correct | A: slippage is fill minus assumed price |
| l7 | `screens[1].explain.text` | The l6 model charged 2 bp; the order really paid 3.17 bp over the mid. The missing 1.17 bp is slippage. It ... | correct | A: slippage is fill minus assumed price |
| l7 | `screens[2].prose` | Desks estimate impact with the **square-root model** from `micro` l6: impact in bp $= c\,\sigma\sqrt{Q/V} \... | correct | square-root model (Grinold and Kahn, Active Portfolio Management (2000) ch. 16; Almgren et al. 2005); A |
| l7 | `screens[2].canvas.caption` | $c = {{fixed(c, 1)}}$: an order of {{fixed(p1.x, 1)}}% of volume costs {{fixed(c * 12 * sqrt(p1.x), 1)}} bp | correct | square-root model (Grinold and Kahn, Active Portfolio Management (2000) ch. 16; Almgren et al. 2005); A |
| l7 | `screens[2].canvas.functions` | c*12*sqrt(x) | correct | square-root model (Grinold and Kahn, Active Portfolio Management (2000) ch. 16; Almgren et al. 2005); A |
| l7 | `screens[2].widget.answer` | key 12 (tol 0.05) | correct | square-root model (Grinold and Kahn, Active Portfolio Management (2000) ch. 16; Almgren et al. 2005); A; key recomputed |
| l7 | `screens[2].widget.accept` | 12 bp: $0.012 \times \sqrt{0.01} \times 10^4$. | correct | square-root model (Grinold and Kahn, Active Portfolio Management (2000) ch. 16; Almgren et al. 2005); A |
| l7 | `screens[2].widget.wrong.no-root` | slip no-root = 1.2 (tol 0.01) | correct | square-root model (Grinold and Kahn, Active Portfolio Management (2000) ch. 16; Almgren et al. 2005); A; slip recomputed from its named mistake; window clear of the key (B) |
| l7 | `screens[2].widget.wrong.linear` | slip linear = 120 (tol 0.5) | correct | square-root model (Grinold and Kahn, Active Portfolio Management (2000) ch. 16; Almgren et al. 2005); A; slip recomputed from its named mistake; window clear of the key (B) |
| l7 | `screens[2].hints[0]` | Set $c$ to 1 and drag the dot to 1% of volume. | correct | square-root model (Grinold and Kahn, Active Portfolio Management (2000) ch. 16; Almgren et al. 2005); A |
| l7 | `screens[2].feedback.correct` | 12 bp: six times the l6 half spread, on an order of only 1%. | correct | square-root model (Grinold and Kahn, Active Portfolio Management (2000) ch. 16; Almgren et al. 2005); A |
| l7 | `screens[2].feedback.generic` | Not quite right. Read the caption with $c = 1$ and the dot at 1%. | correct | square-root model (Grinold and Kahn, Active Portfolio Management (2000) ch. 16; Almgren et al. 2005); A |
| l7 | `screens[2].feedback.byKey.no-root` | You multiplied $\sigma$ by 0.01 without the square root. $\sqrt{0.01} = 0.1$. | correct | square-root model (Grinold and Kahn, Active Portfolio Management (2000) ch. 16; Almgren et al. 2005); A |
| l7 | `screens[2].feedback.byKey.linear` | You used 1 instead of 0.01 for $Q/V$. | correct | square-root model (Grinold and Kahn, Active Portfolio Management (2000) ch. 16; Almgren et al. 2005); A |
| l7 | `screens[2].explain.text` | $\sqrt{0.01} = 0.1$, so impact is a tenth of $\sigma$: 0.0012, or 12 bp. Four times the order costs only tw... | correct | square-root model (Grinold and Kahn, Active Portfolio Management (2000) ch. 16; Almgren et al. 2005); A |
| l7 | `screens[3].prose` | The lookback-1 rule flips its whole position about every other day. On a £1m book at £100 a share a flip is... | correct | A; C: flips on about half the days |
| l7 | `screens[3].canvas.caption` | $c = {{fixed(c, 1)}}$: an order of {{fixed(p1.x, 1)}}% of volume costs {{fixed(c * 12 * sqrt(p1.x), 1)}} bp | correct | A; C: flips on about half the days |
| l7 | `screens[3].canvas.functions` | c*12*sqrt(x) | correct | A; C: flips on about half the days |
| l7 | `screens[3].widget.answer` | key 120 (tol 0.5) | correct | A; C: flips on about half the days; key recomputed |
| l7 | `screens[3].widget.accept` | 120 bp: $0.012 \times \sqrt{1} \times 10^4$, ten times the 12 bp of the £1m book. | correct | A; C: flips on about half the days |
| l7 | `screens[3].widget.wrong.linear` | slip linear = 1200 (tol 1) | correct | A; C: flips on about half the days; slip recomputed from its named mistake; window clear of the key (B) |
| l7 | `screens[3].widget.wrong.same` | slip same = 12 (tol 0.1) | correct | A; C: flips on about half the days; slip recomputed from its named mistake; window clear of the key (B) |
| l7 | `screens[3].hints[0]` | Work out $Q/V$ for the big book first. | correct | A; C: flips on about half the days |
| l7 | `screens[3].hints[1]` | 2,000,000 shares against 2,000,000 traded: $Q/V = 1$. | correct | A; C: flips on about half the days |
| l7 | `screens[3].hints[2]` | $0.012 \times \sqrt{1} \times 10^4 = 120$ bp. | correct | A; C: flips on about half the days |
| l7 | `screens[3].feedback.correct` | 100 times the book costs $\sqrt{100} = 10$ times as much per share. | correct | A; C: flips on about half the days |
| l7 | `screens[3].feedback.generic` | Not quite right. Find $Q/V$, take its square root, then multiply by $\sigma \times 10^4$. | correct | A; C: flips on about half the days |
| l7 | `screens[3].feedback.byKey.linear` | You scaled the impact with the order. It grows with the square root: 100 times the size is 10 times the bp. | correct | A; C: flips on about half the days |
| l7 | `screens[3].feedback.byKey.same` | You kept the £1m figure. A bigger order pushes the price further. | correct | A; C: flips on about half the days |
| l7 | `screens[3].explain.text` | Per share the cost is 10 times higher, on 100 times as many shares: 1,000 times the £. The same rule that p... | correct | A; C: flips on about half the days |
| l7 | `screens[4].prose` | Trading the whole day's volume is not realistic. A careful engine caps each day's fill at 10% of the day's ... | correct | A |
| l7 | `screens[4].canvas.caption` | $c = {{fixed(c, 1)}}$: an order of {{fixed(p1.x, 1)}}% of volume costs {{fixed(c * 12 * sqrt(p1.x), 1)}} bp | correct | A |
| l7 | `screens[4].canvas.functions` | c*12*sqrt(x) | correct | A |
| l7 | `screens[4].widget.answer` | key 100000 (tol 0) | correct | A; key recomputed |
| l7 | `screens[4].widget.accept` | 100,000: the cap is $0.1 \times 2{,}000{,}000 = 200{,}000$. | correct | A |
| l7 | `screens[4].widget.wrong.filled` | slip filled = 200000 (tol 0) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| l7 | `screens[4].widget.wrong.none` | slip none = 0 (tol 0) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| l7 | `screens[4].hints[0]` | Find the cap for the day. | correct | A |
| l7 | `screens[4].hints[1]` | 10% of 2,000,000 is 200,000. | correct | A |
| l7 | `screens[4].hints[2]` | 300,000 − 200,000. | correct | A |
| l7 | `screens[4].feedback.correct` | 200,000 fill today and 100,000 wait. | correct | A |
| l7 | `screens[4].feedback.generic` | Not quite right. Work out the cap, then what is left. | correct | A |
| l7 | `screens[4].feedback.byKey.filled` | That is what fills today. The question asks for the rest. | correct | A |
| l7 | `screens[4].feedback.byKey.none` | You filled the whole order. The cap stops at 200,000. | correct | A |
| l7 | `screens[4].explain.text` | The cap is 200,000 shares, so a third of the order waits a day. On a day with no volume, nothing fills at a... | correct | A |
| l7 | `screens[5].prose` | A colleague charges a fixed 1p a share of slippage on every order, whatever its size. Take two orders in ou... | correct | A options: 53.7 bp, 2.7p, £10.73 |
| l7 | `screens[5].canvas.caption` | $c = {{fixed(c, 1)}}$: an order of {{fixed(p1.x, 1)}}% of volume costs {{fixed(c * 12 * sqrt(p1.x), 1)}} bp | correct | A options: 53.7 bp, 2.7p, £10.73 |
| l7 | `screens[5].canvas.functions` | c*12*sqrt(x) | correct | A options: 53.7 bp, 2.7p, £10.73 |
| l7 | `screens[5].widget.options.right` | KEY: About 54p | correct | A options: 53.7 bp, 2.7p, £10.73 |
| l7 | `screens[5].widget.options.fixed` | wrong option: 1p | correct | A options: 53.7 bp, 2.7p, £10.73 |
| l7 | `screens[5].widget.options.fixed.why` | You kept the fixed charge. At 20% of volume the model says 53.7 bp, about 54p a share. | correct | A options: 53.7 bp, 2.7p, £10.73 |
| l7 | `screens[5].widget.options.small` | wrong option: About 2.7p | correct | A options: 53.7 bp, 2.7p, £10.73 |
| l7 | `screens[5].widget.options.small.why` | You used the 1,000-share order's figure. The big order is 400 times larger. | correct | A options: 53.7 bp, 2.7p, £10.73 |
| l7 | `screens[5].widget.options.linear` | wrong option: About £10.73 | correct | A options: 53.7 bp, 2.7p, £10.73 |
| l7 | `screens[5].widget.options.linear.why` | You scaled linearly, 400 times 2.7p. The cost grows with the square root: $\sqrt{400} = 20$ times. | correct | A options: 53.7 bp, 2.7p, £10.73 |
| l7 | `screens[5].hints[0]` | Work out $Q/V$ for the big order. | correct | A options: 53.7 bp, 2.7p, £10.73 |
| l7 | `screens[5].hints[1]` | 400,000 / 2,000,000 = 20%. | correct | A options: 53.7 bp, 2.7p, £10.73 |
| l7 | `screens[5].hints[2]` | $12 \times \sqrt{20} = 53.7$ bp; 53.7 bp of £100 is 53.7p. | correct | A options: 53.7 bp, 2.7p, £10.73 |
| l7 | `screens[5].feedback.correct` | About 54p a share: the fixed 1p understates it 50 times. | correct | A options: 53.7 bp, 2.7p, £10.73 |
| l7 | `screens[5].feedback.generic` | Not quite right. Use $Q/V = 0.2$ in the square-root model. | correct | A options: 53.7 bp, 2.7p, £10.73 |
| l7 | `screens[5].feedback.byKey.fixed` | You kept the fixed 1p, the size-blind charge. At 20% of volume the model says about 54p. | correct | A options: 53.7 bp, 2.7p, £10.73 |
| l7 | `screens[5].feedback.byKey.small` | You used the small order's 2.7p. Size changes the charge. | correct | A options: 53.7 bp, 2.7p, £10.73 |
| l7 | `screens[5].feedback.byKey.linear` | You scaled the charge with the size. Per share it grows with the square root: 20 times, not 400. | correct | A options: 53.7 bp, 2.7p, £10.73 |
| l7 | `screens[5].explain.text` | The small order costs 2.7p a share and the big one 53.7p. A fixed 1p is too high for one and far too low fo... | correct | A options: 53.7 bp, 2.7p, £10.73 |
| l7 | `screens[6].prose` | We found that 100 times the book costs 1,000 times as much. Derive it. $p$ is the price and every other sym... | correct | algebra: Q x sqrt(Q) = Q^(3/2) |
| l7 | `screens[6].widget.answer` | key ['s1', 's2', 's3', 's4'] | correct | algebra: Q x sqrt(Q) = Q^(3/2) |
| l7 | `screens[6].widget.lines.s1` | Impact per share, as a fraction of price: $c\,\sigma\sqrt{Q/V}$ (the square-root model) | correct | algebra: Q x sqrt(Q) = Q^(3/2) |
| l7 | `screens[6].widget.lines.s2` | Cost of the order: $Q\,p \times c\,\sigma\sqrt{Q/V}$ (shares times price times the fraction) | correct | algebra: Q x sqrt(Q) = Q^(3/2) |
| l7 | `screens[6].widget.lines.s3` | Collect the powers of $Q$: cost $= p\,c\,\sigma\,V^{-1/2}\,Q^{3/2}$ | correct | algebra: Q x sqrt(Q) = Q^(3/2) |
| l7 | `screens[6].widget.lines.s4` | Scale $Q$ by 100: cost scales by $100^{3/2} = 1{,}000$ | correct | algebra: Q x sqrt(Q) = Q^(3/2) |
| l7 | `screens[6].hints[0]` | Start from the cost of one share. | correct | algebra: Q x sqrt(Q) = Q^(3/2) |
| l7 | `screens[6].hints[1]` | Multiply by the number of shares and their price. | correct | algebra: Q x sqrt(Q) = Q^(3/2) |
| l7 | `screens[6].hints[2]` | $Q \times Q^{1/2} = Q^{3/2}$. | correct | algebra: Q x sqrt(Q) = Q^(3/2) |
| l7 | `screens[6].feedback.correct` | Cost grows like $Q^{3/2}$. | correct | algebra: Q x sqrt(Q) = Q^(3/2) |
| l7 | `screens[6].feedback.generic` | Not quite right. Go from one share, to the whole order, to the power of $Q$, to the scaling. | correct | algebra: Q x sqrt(Q) = Q^(3/2) |
| l7 | `screens[6].explain.text` | Each share's impact grows like $\sqrt{Q}$ and there are $Q$ of them. So total cost grows like $Q^{3/2}$, an... | correct | algebra: Q x sqrt(Q) = Q^(3/2) |
| l7 | `screens[7].prose` | Two pieces for the engine. `slippage_bp` is the square-root model; it uses $/q/$, so sales pay too. `capped... | correct | E my mutants reach tests 3, 8 and 10 |
| l7 | `screens[7].canvas.lines` | >>> slippage_bp(20_000, 2_000_000, 0.012) / 12.0 / >>> capped_qty(300_000, 2_000_000) / 200000 | correct | E my mutants reach tests 3, 8 and 10 |
| l7 | `screens[7].widget.solution` | solution: return int(np.sign(qty)) * min(abs(int(qty)), cap) | correct | E my mutants reach tests 3, 8 and 10; solution passes, starter fails (grade-all --code; l8 under my runs) |
| l7 | `screens[7].widget.tests` | 13 hidden tests, e.g. round(slippage_bp(20_000, 2_000_000, 0.012), 6) -> 12.0 | correct | E my mutants reach tests 3, 8 and 10 |
| l7 | `screens[7].widget.how` | Check runs 13 hidden tests. Six are impacts (zero and negative orders, a smaller $c$), rounded to 6 places ... | correct | E my mutants reach tests 3, 8 and 10 |
| l7 | `screens[7].hints[0]` | Both functions work on the size, then put the sign back. | correct | E my mutants reach tests 3, 8 and 10 |
| l7 | `screens[7].hints[1]` | `math.sqrt(abs(qty) / adv_shares)`; the cap is `int(max_participation * volume)`. | correct | E my mutants reach tests 3, 8 and 10 |
| l7 | `screens[7].hints[2]` | `return int(np.sign(qty)) * min(abs(int(qty)), cap)`. | correct | E my mutants reach tests 3, 8 and 10 |
| l7 | `screens[7].feedback.correct` | Both pass, including a sale and a day with no volume. | correct | E my mutants reach tests 3, 8 and 10 |
| l7 | `screens[7].feedback.generic` | Not quite right. Read the first failing case. | correct | E my mutants reach tests 3, 8 and 10 |
| l7 | `screens[7].feedback.byKey.test-3` | A sale raised an error or a negative impact. Use `abs(qty)`. | correct | E my mutants reach tests 3, 8 and 10; E: its named mistake first fails this test |
| l7 | `screens[7].feedback.byKey.test-8` | A capped sale lost its sign. Cap the size, then multiply by `np.sign(qty)`. | correct | E my mutants reach tests 3, 8 and 10; E: its named mistake first fails this test |
| l7 | `screens[7].feedback.byKey.test-10` | On a day with no volume nothing fills: the cap is 0. | correct | E my mutants reach tests 3, 8 and 10; E: its named mistake first fails this test |
| l7 | `screens[7].explain.text` | `abs(qty)` makes sales pay impact like buys. The cap is the edge case: with no volume it is 0, so nothing f... | correct | E my mutants reach tests 3, 8 and 10 |
| l7 | `screens[8].prose` | Now the engine. `book_scale` multiplies the targets and the starting cash. Each fill moves against us by it... | correct | C: 38 bp, half the days under 2m shares; E mutants reach test 1 (grade-all) |
| l7 | `screens[8].canvas.rows` | table: £1m 20,000 1% 12 bp; £10m 200,000 10% 38 bp | correct | C: 38 bp, half the days under 2m shares; E mutants reach test 1 (grade-all) |
| l7 | `screens[8].widget.solution` | solution: return pd.DataFrame(rows, columns=["shares", "cash", "equity"], index=bars.index) | correct | C: 38 bp, half the days under 2m shares; E mutants reach test 1 (grade-all); solution passes, starter fails (grade-all --code; l8 under my runs) |
| l7 | `screens[8].widget.tests` | 7 hidden tests, e.g. backtest_with_impact(hb, tg, 10_000, 1).round(2).values.tolist() -> [[0.0, 10000.0, 10... | correct | C: 38 bp, half the days under 2m shares; E mutants reach test 1 (grade-all) |
| l7 | `screens[8].widget.how` | Check runs 7 hidden tests: every row of `hand_bars()` at two book sizes and with no impact, and a run with ... | correct | C: 38 bp, half the days under 2m shares; E mutants reach test 1 (grade-all) |
| l7 | `screens[8].widget.mutants[0]` | mutant: the fill day's volume first fails test 1 | correct | C: 38 bp, half the days under 2m shares; E mutants reach test 1 (grade-all); replayed under Pyodide |
| l7 | `screens[8].widget.mutants[1]` | mutant: fees not charged first fails test 1 | correct | C: 38 bp, half the days under 2m shares; E mutants reach test 1 (grade-all); replayed under Pyodide |
| l7 | `screens[8].widget.mutants[2]` | mutant: a sale's price moved up first fails test 1 | correct | C: 38 bp, half the days under 2m shares; E mutants reach test 1 (grade-all); replayed under Pyodide |
| l7 | `screens[8].hints[0]` | Impact first, then the moved price, then the fill with its fees. | correct | C: 38 bp, half the days under 2m shares; E mutants reach test 1 (grade-all) |
| l7 | `screens[8].hints[1]` | `bp = slippage_bp(q, vols[t - 1], sigma, c)`; the price moves by `np.sign(q) * bp / 10_000`. | correct | C: 38 bp, half the days under 2m shares; E mutants reach test 1 (grade-all) |
| l7 | `screens[8].hints[2]` | `price = opens[t] * (1 + np.sign(q) * bp / 10_000)`, then `pf.fill(q, price, trade_cost(q, price))`. | correct | C: 38 bp, half the days under 2m shares; E mutants reach test 1 (grade-all) |
| l7 | `screens[8].feedback.correct` | Fills now cost more as the book grows. | correct | C: 38 bp, half the days under 2m shares; E mutants reach test 1 (grade-all) |
| l7 | `screens[8].feedback.generic` | Not quite right. Check the volume you divide by and the sign of the price move. | correct | C: 38 bp, half the days under 2m shares; E mutants reach test 1 (grade-all) |
| l7 | `screens[8].feedback.byKey.test-1` | Your rows differ on the hand frame. Use the signal day's volume, `vols[t - 1]`. Move a buy's price up and a... | correct | C: 38 bp, half the days under 2m shares; E mutants reach test 1 (grade-all); E: its named mistake first fails this test |
| l7 | `screens[8].explain.text` | Using `vols[t - 1]` keeps the model honest: the fill day's volume is known only after it ends. Moving the p... | correct | C: 38 bp, half the days under 2m shares; E mutants reach test 1 (grade-all) |
| l7 | `screens[9].prose` | A portfolio manager wants to buy £2m of a share that trades £40m a day, with daily volatility 1.5%. The exe... | correct | A |
| l7 | `screens[9].canvas.rows` | table: £2m £40m 1.5% 1 | correct | A |
| l7 | `screens[9].widget.answer` | key 6708.2 (tol 5) | correct | A; key recomputed |
| l7 | `screens[9].widget.accept` | About £6,708: $0.015 \times \sqrt{0.05} = 33.5$ bp of £2m. | correct | A |
| l7 | `screens[9].widget.wrong.no-root` | slip no-root = 1500 (tol 5) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| l7 | `screens[9].widget.wrong.bp` | slip bp = 33.54 (tol 0.1) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| l7 | `screens[9].hints[0]` | $Q/V$ can be in £ as well as shares. | correct | A |
| l7 | `screens[9].hints[1]` | £2m / £40m = 0.05; $\sqrt{0.05} = 0.2236$. | correct | A |
| l7 | `screens[9].hints[2]` | $0.015 \times 0.2236 = 0.003354$, times £2m. | correct | A |
| l7 | `screens[9].feedback.correct` | About 33.5 bp, or £6,708, before the spread and commission. | correct | A |
| l7 | `screens[9].feedback.generic` | Not quite right. Work out $Q/V$, the impact as a fraction, then times £2m. | correct | A |
| l7 | `screens[9].feedback.byKey.no-root` | You used $Q/V$ without the square root. | correct | A |
| l7 | `screens[9].feedback.byKey.bp` | That is the impact in bp. The desk quotes it in £. | correct | A |
| l7 | `screens[9].explain.text` | The order is 5% of the day, so impact is $0.015 \times \sqrt{0.05} = 0.0034$. On £2m that is about £6,708. ... | correct | A |
| l7 | `screens[10].prose` | We ran your `backtest_with_impact` on `make_bars()` with the lookback-2 rule, the one that did best in l6 o... | correct | C table recomputed row by row; D10 fresh seeds: Sharpe falls with the book |
| l7 | `screens[10].canvas.rows` | table: £10k 0.28 0.17; £30k 0.28 0.09; £100k 0.28 −0.07; £300k 0.28 −0.33 | correct | C table recomputed row by row; D10 fresh seeds: Sharpe falls with the book |
| l7 | `screens[10].widget.options.right` | KEY: The edge survives only below about £100k; at any useful size impact turns it into a loss. | correct | C table recomputed row by row; D10 fresh seeds: Sharpe falls with the book |
| l7 | `screens[10].widget.options.any` | wrong option: It runs at any size with a Sharpe of 0.28. | correct | C table recomputed row by row; D10 fresh seeds: Sharpe falls with the book |
| l7 | `screens[10].widget.options.any.why` | You read the fees-only column. Without impact, size is free, which no market allows. | correct | C table recomputed row by row; D10 fresh seeds: Sharpe falls with the book |
| l7 | `screens[10].widget.options.scale` | wrong option: It works best at £10m, where profits are largest. | correct | C table recomputed row by row; D10 fresh seeds: Sharpe falls with the book |
| l7 | `screens[10].widget.options.scale.why` | You assumed profit scales with the book. Impact grows faster than the book, so losses grow fastest at £10m. | correct | C table recomputed row by row; D10 fresh seeds: Sharpe falls with the book |
| l7 | `screens[10].widget.options.fix` | wrong option: A smaller $c$ would fix it, so the capacity is unknown. | correct | C table recomputed row by row; D10 fresh seeds: Sharpe falls with the book |
| l7 | `screens[10].widget.options.fix.why` | You changed the model to suit the result. $c$ near 1 is the desk's estimate; choosing it after the fact is ... | correct | C table recomputed row by row; D10 fresh seeds: Sharpe falls with the book |
| l7 | `screens[10].hints[0]` | Find where the impact column turns negative. | correct | C table recomputed row by row; D10 fresh seeds: Sharpe falls with the book |
| l7 | `screens[10].hints[1]` | Between £30k and £100k. | correct | C table recomputed row by row; D10 fresh seeds: Sharpe falls with the book |
| l7 | `screens[10].hints[2]` | Fees-only says size is free; impact says it is not. | correct | C table recomputed row by row; D10 fresh seeds: Sharpe falls with the book |
| l7 | `screens[10].feedback.correct` | A size-blind backtest reports a capacity the rule does not have. | correct | C table recomputed row by row; D10 fresh seeds: Sharpe falls with the book |
| l7 | `screens[10].feedback.generic` | Not quite right. Read the impact column, not the fees-only one. | correct | C table recomputed row by row; D10 fresh seeds: Sharpe falls with the book |
| l7 | `screens[10].explain.text` | Without impact, the Sharpe never changes with size, so the backtest claims unlimited capacity. With impact ... | correct | C table recomputed row by row; D10 fresh seeds: Sharpe falls with the book |
| l7 | `quiz[0].prose` | An order of 50,000 shares in a share that trades 1,000,000 a day, with $\sigma$ = 2% and $c = 1$. | correct | A |
| l7 | `quiz[0].widget.answer` | key 44.72 (tol 0.05) | correct | A; key recomputed |
| l7 | `quiz[0].widget.accept` | 44.7 bp: $0.02 \times \sqrt{0.05} \times 10^4$. | correct | A |
| l7 | `quiz[0].widget.wrong.no-root` | slip no-root = 10 (tol 0.05) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| l7 | `quiz[0].feedback.correct` | About 44.7 bp. | correct | A |
| l7 | `quiz[0].feedback.generic` | Not quite right. $Q/V = 0.05$; take its square root. | correct | A |
| l7 | `quiz[0].feedback.byKey.no-root` | You used $Q/V$ without the square root. | correct | A |
| l7 | `quiz[0].explain.text` | $\sqrt{0.05} = 0.224$, and $0.02 \times 0.224 = 0.00447$, which is 44.7 bp. | wrong | printed inputs give 0.02 x 0.224 = 0.00448, not 0.00447; unrounded 0.004472 (finding 2) |
| l7 | `quiz[1].prose` | The best ask holds 5,000 shares. You buy 300 with a market order. | correct | C: 1.5 bp on 300 shares |
| l7 | `quiz[1].widget.options.none` | KEY: Nothing: it fills at the best ask, which the half spread already covers. | correct | C: 1.5 bp on 300 shares |
| l7 | `quiz[1].widget.options.sqrt` | wrong option: A square-root impact on top of the half spread | correct | C: 1.5 bp on 300 shares |
| l7 | `quiz[1].widget.options.sqrt.why` | You applied the large-order model to a tiny one. It is a fit over many trades; this order never leaves the ... | correct | C: 1.5 bp on 300 shares |
| l7 | `quiz[1].widget.options.walk` | wrong option: The next level's price on part of the order | correct | C: 1.5 bp on 300 shares |
| l7 | `quiz[1].widget.options.walk.why` | You walked the book. 300 shares fit inside the 5,000 at the best ask. | correct | C: 1.5 bp on 300 shares |
| l7 | `quiz[1].feedback.correct` | An order inside the best level pays just the half spread. | correct | C: 1.5 bp on 300 shares |
| l7 | `quiz[1].feedback.generic` | Not quite right. Does the order fit in the best level? | correct | C: 1.5 bp on 300 shares |
| l7 | `quiz[1].explain.text` | All 300 shares fill at the best ask, half a spread above the mid. That is exactly what l6 charges, so there... | correct | C: 1.5 bp on 300 shares |
| l7 | `quiz[2].prose` | A sale of 250,000 shares on a day that trades 1,500,000, with a 10% participation cap. | correct | A |
| l7 | `quiz[2].widget.answer` | key -150000 (tol 0) | correct | A; key recomputed |
| l7 | `quiz[2].widget.accept` | −150,000: the cap is 150,000 and the sign is kept. | correct | A |
| l7 | `quiz[2].widget.wrong.sign` | slip sign = 150000 (tol 0) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| l7 | `quiz[2].widget.wrong.left` | slip left = -100000 (tol 0) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| l7 | `quiz[2].feedback.correct` | 150,000 sold today; 100,000 wait. | correct | A |
| l7 | `quiz[2].feedback.generic` | Not quite right. Cap the size at 10% of the volume and keep the sign. | correct | A |
| l7 | `quiz[2].feedback.byKey.sign` | You dropped the sign. It is a sale. | correct | A |
| l7 | `quiz[2].feedback.byKey.left` | That is what is left for tomorrow. | correct | A |
| l7 | `quiz[2].explain.text` | The cap is $0.1 \times 1{,}500{,}000 = 150{,}000$. The sale fills that much today, with its minus sign, and... | correct | A |
| l7 | `quiz[3].prose` | Under the square-root model an order of 10,000 shares costs £1,200 in impact. | correct | A |
| l7 | `quiz[3].widget.answer` | key 9600 (tol 1) | correct | A; key recomputed |
| l7 | `quiz[3].widget.accept` | £9,600: $4^{3/2} = 8$ times £1,200. | correct | A |
| l7 | `quiz[3].widget.wrong.linear` | slip linear = 4800 (tol 1) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| l7 | `quiz[3].widget.wrong.per-share` | slip per-share = 2400 (tol 1) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| l7 | `quiz[3].feedback.correct` | Eight times as much. | correct | A |
| l7 | `quiz[3].feedback.generic` | Not quite right. Cost grows like $Q^{3/2}$. | correct | A |
| l7 | `quiz[3].feedback.byKey.linear` | You scaled the cost with the size. Each share also costs more, by $\sqrt{4} = 2$. | correct | A |
| l7 | `quiz[3].feedback.byKey.per-share` | You doubled the cost per share but forgot there are four times the shares. | correct | A |
| l7 | `quiz[3].explain.text` | Four times the shares, each paying twice the impact: $4 \times 2 = 8$ times £1,200, £9,600. | correct | A |
| l7 | `summary.ideas[0]` | Slippage is the gap between the real fill and the price the model assumed; large orders walk the book and p... | correct | restates s0 to s8 |
| l7 | `summary.ideas[1]` | The square-root model prices impact at $c\,\sigma\sqrt{Q/V}$: 12 bp for 1% of volume at $\sigma$ = 1.2%. Co... | correct | restates s0 to s8 |
| l7 | `summary.ideas[2]` | A participation cap fills at most 10% of the day's volume and carries the rest; a backtest without impact c... | correct | restates s0 to s8 |
| l7 | `summary.formula` | b = c\,\sigma\sqrt{\dfrac{Q}{V}} \times 10^4 \text{ bp}, \qquad \text{fill} = O_{t+1}\left(1 \pm \dfrac{b}{... | correct | restates s0 to s8 |
| l7 | `summary.trap` | A fixed slippage per share, whatever the size: too high for small orders and far too low for big ones. | correct | restates s0 to s8 |
| l8 | `screens[0].prose` | Two engines run the lookback-1 rule on `make_bars()`. Engine A holds 10,000 shares. Engine B holds $10{,}00... | correct | C: both engines 0.60; a constant scale leaves a Sharpe unchanged (D10) |
| l8 | `screens[0].canvas.caption` | Same rule, same Sharpe of 0.60. B's positions are smaller. | correct | C: both engines 0.60; a constant scale leaves a Sharpe unchanged (D10) |
| l8 | `screens[0].widget.options.cut` | KEY: Run each on the data up to a date and on all of it, and compare the rows before that date. | correct | C: both engines 0.60; a constant scale leaves a Sharpe unchanged (D10) |
| l8 | `screens[0].widget.options.higher` | wrong option: The one with the higher Sharpe peeks. | correct | C: both engines 0.60; a constant scale leaves a Sharpe unchanged (D10) |
| l8 | `screens[0].widget.options.higher.why` | You looked for the leak in the result. Both Sharpes are 0.60, and a small leak can leave a Sharpe ordinary. | correct | C: both engines 0.60; a constant scale leaves a Sharpe unchanged (D10) |
| l8 | `screens[0].widget.options.below2` | wrong option: Neither peeks: both Sharpes are below 2. | correct | C: both engines 0.60; a constant scale leaves a Sharpe unchanged (D10) |
| l8 | `screens[0].widget.options.below2.why` | You trusted a Sharpe below 2. That rule catches loud leaks only; a quiet one passes it. | correct | C: both engines 0.60; a constant scale leaves a Sharpe unchanged (D10) |
| l8 | `screens[0].widget.options.seed` | wrong option: Run both on a new seed and see which one fails. | correct | C: both engines 0.60; a constant scale leaves a Sharpe unchanged (D10) |
| l8 | `screens[0].widget.options.seed.why` | You changed the data. A leaky engine runs happily on any seed; it just keeps peeking. | correct | C: both engines 0.60; a constant scale leaves a Sharpe unchanged (D10) |
| l8 | `screens[0].hints[0]` | Which engine's past would change if the future changed? | correct | C: both engines 0.60; a constant scale leaves a Sharpe unchanged (D10) |
| l8 | `screens[0].hints[1]` | B's vol is computed over the whole series, including the years after each trade. | correct | C: both engines 0.60; a constant scale leaves a Sharpe unchanged (D10) |
| l8 | `screens[0].hints[2]` | Cut the data: an honest engine's early rows cannot depend on rows that are not there. | correct | C: both engines 0.60; a constant scale leaves a Sharpe unchanged (D10) |
| l8 | `screens[0].feedback.correct` | The curves cannot tell you; cutting the data can. | correct | C: both engines 0.60; a constant scale leaves a Sharpe unchanged (D10) |
| l8 | `screens[0].feedback.generic` | Not quite right. Both results look the same, so the test must change the data, not read the result. | correct | C: both engines 0.60; a constant scale leaves a Sharpe unchanged (D10) |
| l8 | `screens[0].explain.text` | B's vol uses every close in five years, so its size in 2019 depends on prices from 2023. Its Sharpe is the ... | correct | C: both engines 0.60; a constant scale leaves a Sharpe unchanged (D10) |
| l8 | `screens[1].prose` | Start with a loud leak. Engine C signs tomorrow's return: `np.sign(close.shift(-1) / close - 1)`. We run it... | correct | C table and date recomputed |
| l8 | `screens[1].canvas.rows` | table: 14 Apr −10,000 −10,000 −10k −10k; 15 Apr 10,000 10,000 −10k −10k; 16 Apr 10,000 10,000 10k 10k; 19 A... | correct | C table and date recomputed |
| l8 | `screens[1].widget.answer` | key ['r4'] | correct | C table and date recomputed |
| l8 | `screens[1].hints[0]` | Compare the target columns, then the shares columns. | correct | C table and date recomputed |
| l8 | `screens[1].feedback.correct` | Only the last row before the cut disagrees, and only in its target. | correct | C table and date recomputed |
| l8 | `screens[1].feedback.generic` | Not quite right. Compare the two target columns and the two shares columns row by row. | correct | C table and date recomputed |
| l8 | `screens[1].feedback.byKey.r1` | Thursday's targets agree: both runs saw Friday's close. Its shares agree too. | correct | C table and date recomputed |
| l8 | `screens[1].feedback.byKey.r0` | Wednesday agrees in both columns. | correct | C table and date recomputed |
| l8 | `screens[1].feedback.byKey.r2` | Friday agrees in both columns. | correct | C table and date recomputed |
| l8 | `screens[1].feedback.byKey.r3` | Monday agrees in both columns. | correct | C table and date recomputed |
| l8 | `screens[1].explain.text` | On 20 April the full run reads 21 April's close and targets 10,000; the cut run has no 21 April, so it targ... | correct | C table and date recomputed |
| l8 | `screens[2].prose` | What you just did is a **look-ahead check**: run the engine on the data before a cut and on all of it. An h... | correct | C: 9.78; the fill lands after the cut |
| l8 | `screens[2].canvas.rows` | table: 14 Apr −10,000 −10,000 −10k −10k; 15 Apr 10,000 10,000 −10k −10k; 16 Apr 10,000 10,000 10k 10k; 19 A... | correct | C: 9.78; the fill lands after the cut |
| l8 | `screens[2].widget.options.fill` | KEY: The leaky target on 20 April fills at the next open, 21 April, after the cut. | correct | C: 9.78; the fill lands after the cut |
| l8 | `screens[2].widget.options.small` | wrong option: The leak is too small to move equity. | correct | C: 9.78; the fill lands after the cut |
| l8 | `screens[2].widget.options.small.why` | You judged it by size. Engine C's Sharpe is 9.78; the leak is huge, it just shows up a row later. | correct | C: 9.78; the fill lands after the cut |
| l8 | `screens[2].widget.options.rounding` | wrong option: The difference is lost in rounding. | correct | C: 9.78; the fill lands after the cut |
| l8 | `screens[2].widget.options.rounding.why` | You blamed rounding. The targets differ by 10,000 shares, not by a fraction. | correct | C: 9.78; the fill lands after the cut |
| l8 | `screens[2].widget.options.noise` | wrong option: The check should have used noise instead. | correct | C: 9.78; the fill lands after the cut |
| l8 | `screens[2].widget.options.noise.why` | You switched tests. Noise after the cut would change the same row, and the shares would still agree. | correct | C: 9.78; the fill lands after the cut |
| l8 | `screens[2].hints[0]` | When does a target decided on 20 April become shares? | correct | C: 9.78; the fill lands after the cut |
| l8 | `screens[2].hints[1]` | Orders fill at the next open (l5). | correct | C: 9.78; the fill lands after the cut |
| l8 | `screens[2].hints[2]` | The shares move on 21 April, which the cut run never reaches. | correct | C: 9.78; the fill lands after the cut |
| l8 | `screens[2].feedback.correct` | So the check compares every column the engine produces, the targets included. | correct | C: 9.78; the fill lands after the cut |
| l8 | `screens[2].feedback.generic` | Not quite right. Ask on which row the 20 April target turns into shares. | correct | C: 9.78; the fill lands after the cut |
| l8 | `screens[2].explain.text` | A decision on row $t$ becomes shares on row $t+1$. At the cut, that row is not there. So the check must com... | correct | C: 9.78; the fill lands after the cut |
| l8 | `screens[3].prose` | A second form of the check keeps the rows after the cut but replaces their prices with seeded noise; the fi... | correct | C table, vols 1.218% and 1.228%, both forms fail (validation l10, pointer checked) |
| l8 | `screens[3].canvas.rows` | table: 14 Apr −4,106 −4,070 1,083.7 1,083.0; 15 Apr −4,106 −4,070 1,081.8 1,081.1; 16 Apr 4,106 4,070 1,076... | correct | C table, vols 1.218% and 1.228%, both forms fail (validation l10, pointer checked) |
| l8 | `screens[3].widget.options.vol` | KEY: Its scale uses the vol of the whole series, so every day's size depends on the future. | correct | C table, vols 1.218% and 1.228%, both forms fail (validation l10, pointer checked) |
| l8 | `screens[3].widget.options.shift` | wrong option: It reads tomorrow's close, like engine C. | correct | C table, vols 1.218% and 1.228%, both forms fail (validation l10, pointer checked) |
| l8 | `screens[3].widget.options.shift.why` | You took B for C. C changes only the last row; B uses one number from every row. | correct | C table, vols 1.218% and 1.228%, both forms fail (validation l10, pointer checked) |
| l8 | `screens[3].widget.options.costs` | wrong option: It charges costs differently in the two runs. | correct | C table, vols 1.218% and 1.228%, both forms fail (validation l10, pointer checked) |
| l8 | `screens[3].widget.options.costs.why` | You looked at costs. Neither run charges any; the targets differ before any fill. | correct | C table, vols 1.218% and 1.228%, both forms fail (validation l10, pointer checked) |
| l8 | `screens[3].widget.options.bug` | wrong option: The cut run is wrong, not the engine. | correct | C table, vols 1.218% and 1.228%, both forms fail (validation l10, pointer checked) |
| l8 | `screens[3].widget.options.bug.why` | You trusted the full run. The cut run sees only what was known then: it is the honest one. | correct | C table, vols 1.218% and 1.228%, both forms fail (validation l10, pointer checked) |
| l8 | `screens[3].hints[0]` | Compare 4,106 and 4,070 with the scale $0.005 / \text{vol}$. | correct | C table, vols 1.218% and 1.228%, both forms fail (validation l10, pointer checked) |
| l8 | `screens[3].hints[1]` | Over five years vol is 1.218%; over the first 600 rows it is 1.228%. | correct | C table, vols 1.218% and 1.228%, both forms fail (validation l10, pointer checked) |
| l8 | `screens[3].hints[2]` | Each target uses a vol computed from rows that include the future. | correct | C table, vols 1.218% and 1.228%, both forms fail (validation l10, pointer checked) |
| l8 | `screens[3].feedback.correct` | One full-sample number reaches back into every row. | correct | C table, vols 1.218% and 1.228%, both forms fail (validation l10, pointer checked) |
| l8 | `screens[3].feedback.generic` | Not quite right. Look at what the targets are scaled by. | correct | C table, vols 1.218% and 1.228%, both forms fail (validation l10, pointer checked) |
| l8 | `screens[3].explain.text` | Five years give vol 1.218% and a size of 4,106; 600 rows give 1.228% and 4,070. Every target before the cut... | correct | C table, vols 1.218% and 1.228%, both forms fail (validation l10, pointer checked) |
| l8 | `screens[4].prose` | Now both forms in one function. `run(bars)` returns a DataFrame: one row per bar, columns `target`, `shares... | correct | E authored mutants replayed under Pyodide: tests 1, 2, 7, 8, 9 |
| l8 | `screens[4].canvas.lines` | >>> b = make_bars(500) / >>> lookahead_check(honest_engine, b, 250) / True / >>> lookahead_check(peek_engin... | correct | E authored mutants replayed under Pyodide: tests 1, 2, 7, 8, 9 |
| l8 | `screens[4].widget.solution` | solution: return same(part, full) and same(noisy, full) | correct | E authored mutants replayed under Pyodide: tests 1, 2, 7, 8, 9; solution passes, starter fails (grade-all --code; l8 under my runs) |
| l8 | `screens[4].widget.tests` | 9 hidden tests, e.g. [lookahead_check(honest_engine, b, c) for c in (100, 250, 400)] -> [True, True, True] | correct | E authored mutants replayed under Pyodide: tests 1, 2, 7, 8, 9 |
| l8 | `screens[4].widget.how` | Check runs 9 hidden tests on `make_bars(500)`: the honest engine with and without costs (True at cuts 100, ... | correct | E authored mutants replayed under Pyodide: tests 1, 2, 7, 8, 9 |
| l8 | `screens[4].widget.mutants[0]` | mutant: full run not cut first fails test 1 | correct | E authored mutants replayed under Pyodide: tests 1, 2, 7, 8, 9; replayed under Pyodide |
| l8 | `screens[4].widget.mutants[1]` | mutant: equity only first fails test 2 | correct | E authored mutants replayed under Pyodide: tests 1, 2, 7, 8, 9; replayed under Pyodide |
| l8 | `screens[4].widget.mutants[2]` | mutant: pandas alignment hides a missing row first fails test 7 | correct | E authored mutants replayed under Pyodide: tests 1, 2, 7, 8, 9; replayed under Pyodide |
| l8 | `screens[4].widget.mutants[3]` | mutant: the noisy form is never used first fails test 8 | correct | E authored mutants replayed under Pyodide: tests 1, 2, 7, 8, 9; replayed under Pyodide |
| l8 | `screens[4].widget.mutants[4]` | mutant: a 5% relative tolerance first fails test 9 | correct | E authored mutants replayed under Pyodide: tests 1, 2, 7, 8, 9; replayed under Pyodide |
| l8 | `screens[4].widget.mutants[5]` | mutant: np.allclose's default tolerance first fails test 9 | correct | E authored mutants replayed under Pyodide: tests 1, 2, 7, 8, 9; replayed under Pyodide |
| l8 | `screens[4].hints[0]` | Three runs: all the data, the data before the cut, and the noisy data. | correct | E authored mutants replayed under Pyodide: tests 1, 2, 7, 8, 9 |
| l8 | `screens[4].hints[1]` | `part = run(bars.iloc[:cut])` and `noisy = run(noise_after(bars, cut)).iloc[:cut]`. | correct | E authored mutants replayed under Pyodide: tests 1, 2, 7, 8, 9 |
| l8 | `screens[4].hints[2]` | `same` is `a.shape == b.shape and np.allclose(a.to_numpy(float), b.to_numpy(float), rtol=0, atol=1e-9)`. | correct | E authored mutants replayed under Pyodide: tests 1, 2, 7, 8, 9 |
| l8 | `screens[4].feedback.correct` | True for the honest engines, False for every leak. | correct | E authored mutants replayed under Pyodide: tests 1, 2, 7, 8, 9 |
| l8 | `screens[4].feedback.generic` | Not quite right. Read the first failing case: it names the engine your check misjudged. | correct | E authored mutants replayed under Pyodide: tests 1, 2, 7, 8, 9 |
| l8 | `screens[4].feedback.byKey.test-1` | The honest engine failed your check. Compare only the first `cut` rows of each run. | correct | E authored mutants replayed under Pyodide: tests 1, 2, 7, 8, 9; E: its named mistake first fails this test |
| l8 | `screens[4].feedback.byKey.test-2` | Engine C passed. Compare every column, the targets included. | correct | E authored mutants replayed under Pyodide: tests 1, 2, 7, 8, 9; E: its named mistake first fails this test |
| l8 | `screens[4].feedback.byKey.test-7` | An engine with a row missing passed. Check that the shapes match before the values. | correct | E authored mutants replayed under Pyodide: tests 1, 2, 7, 8, 9; E: its named mistake first fails this test |
| l8 | `screens[4].feedback.byKey.test-8` | A leaky engine passed the cut form by chance: its padded last signal matched. Run the noisy form too: `run(... | correct | E authored mutants replayed under Pyodide: tests 1, 2, 7, 8, 9; E: its named mistake first fails this test |
| l8 | `screens[4].feedback.byKey.test-9` | A leak of one part in a million passed. Compare to within 1e-9, with `rtol=0`. | correct | E authored mutants replayed under Pyodide: tests 1, 2, 7, 8, 9; E: its named mistake first fails this test |
| l8 | `screens[4].explain.text` | `rtol=0` makes the tolerance absolute: 1e-9 of a share or a pound. The shape check stops a short output pas... | correct | E authored mutants replayed under Pyodide: tests 1, 2, 7, 8, 9 |
| l8 | `screens[5].prose` | A colleague's test runs the check once per engine, with `cut = len(bars)`. It passes on all three, engine C... | correct | derivation: nothing after the cut to hide |
| l8 | `screens[5].canvas.lines` | $ pytest -q test_cut.py / ... / 3 passed in 0.41s /  | correct | derivation: nothing after the cut to hide |
| l8 | `screens[5].widget.options.nothing` | KEY: With nothing after the cut, both runs see the same data, so even a leak agrees. | correct | derivation: nothing after the cut to hide |
| l8 | `screens[5].widget.options.fixed` | wrong option: Engine C was fixed since the last screen. | correct | derivation: nothing after the cut to hide |
| l8 | `screens[5].widget.options.fixed.why` | You assumed the engine changed. It did not; the test cannot see it at this cut. | correct | derivation: nothing after the cut to hide |
| l8 | `screens[5].widget.options.noise` | wrong option: The noise was too weak to matter. | correct | derivation: nothing after the cut to hide |
| l8 | `screens[5].widget.options.noise.why` | You blamed the noise. At `len(bars)` there are no rows after the cut to replace. | correct | derivation: nothing after the cut to hide |
| l8 | `screens[5].widget.options.lucky` | wrong option: It got lucky with the seed. | correct | derivation: nothing after the cut to hide |
| l8 | `screens[5].widget.options.lucky.why` | You blamed chance. At the last row, any engine passes every time. | correct | derivation: nothing after the cut to hide |
| l8 | `screens[5].hints[0]` | What is after the cut when `cut = len(bars)`? | correct | derivation: nothing after the cut to hide |
| l8 | `screens[5].hints[1]` | Nothing, so the cut run and the full run read the same frame. | correct | derivation: nothing after the cut to hide |
| l8 | `screens[5].hints[2]` | Cut in the middle, at several places. | correct | derivation: nothing after the cut to hide |
| l8 | `screens[5].feedback.correct` | A cut at either end proves nothing; cut in the middle, more than once. | correct | derivation: nothing after the cut to hide |
| l8 | `screens[5].feedback.generic` | Not quite right. Ask what each run can see when the cut is at the end. | correct | derivation: nothing after the cut to hide |
| l8 | `screens[5].explain.text` | At the last row nothing is hidden, and at the first nothing is compared. Neither cut can catch a leak. Cut ... | correct | derivation: nothing after the cut to hide |
| l8 | `screens[6].prose` | Another colleague guards against look-ahead with a test that the Sharpe is below 2, the course's rule. It p... | correct | C: B reports 0.60, C 9.78 |
| l8 | `screens[6].canvas.lines` | def test_not_too_good(): / m = scaled_engine(make_bars()) / assert sharpe(m.equity.diff().dropna() / 1e6) <... | correct | C: B reports 0.60, C 9.78 |
| l8 | `screens[6].widget.options.nothing` | KEY: Nothing about look-ahead: B leaks yet reports an ordinary 0.60. | correct | C: B reports 0.60, C 9.78 |
| l8 | `screens[6].widget.options.clean` | wrong option: B has no look-ahead, because its Sharpe is below 2. | correct | C: B reports 0.60, C 9.78 |
| l8 | `screens[6].widget.options.clean.why` | You read a modest Sharpe as proof of honesty. B's leak only rescales its positions, so its Sharpe barely mo... | correct | C: B reports 0.60, C 9.78 |
| l8 | `screens[6].widget.options.small` | wrong option: B leaks, but too little to matter. | correct | C: B reports 0.60, C 9.78 |
| l8 | `screens[6].widget.options.small.why` | You judged the leak by its effect today. On real data a full-sample scale can hide a regime the strategy ne... | correct | C: B reports 0.60, C 9.78 |
| l8 | `screens[6].widget.options.raise` | wrong option: The bar should be 1 instead of 2. | correct | C: B reports 0.60, C 9.78 |
| l8 | `screens[6].widget.options.raise.why` | You tightened the threshold. A leak can produce any Sharpe; no threshold separates them. | correct | C: B reports 0.60, C 9.78 |
| l8 | `screens[6].hints[0]` | What Sharpe did engine B report on the first screen? | correct | C: B reports 0.60, C 9.78 |
| l8 | `screens[6].hints[1]` | 0.60, the same as the honest engine. | correct | C: B reports 0.60, C 9.78 |
| l8 | `screens[6].hints[2]` | A Sharpe test can flag a loud leak, never prove there is none. | correct | C: B reports 0.60, C 9.78 |
| l8 | `screens[6].feedback.correct` | A Sharpe test catches loud leaks only; the cut test catches the quiet ones. | correct | C: B reports 0.60, C 9.78 |
| l8 | `screens[6].feedback.generic` | Not quite right. Recall engine B's Sharpe. | correct | C: B reports 0.60, C 9.78 |
| l8 | `screens[6].feedback.byKey.clean` | You read a Sharpe below 2 as proof of honesty. B leaks and still reports 0.60. | correct | C: B reports 0.60, C 9.78 |
| l8 | `screens[6].feedback.byKey.small` | You judged the leak by today's effect. A test must say whether the engine reads the future, not how much it... | correct | C: B reports 0.60, C 9.78 |
| l8 | `screens[6].feedback.byKey.raise` | You tightened the threshold. A leak can give any Sharpe, so no threshold proves its absence. | correct | C: B reports 0.60, C 9.78 |
| l8 | `screens[6].explain.text` | Engine B's leak changes its size, not its direction, so its Sharpe stays at 0.60. A threshold test catches ... | correct | C: B reports 0.60, C 9.78 |
| l8 | `screens[7].prose` | Put the check in the project's `tests/` folder. Write two pytest tests that call `lookahead_check` at sever... | correct | E native pytest: mutants reach tests 1, 2, 3, 5, 7 and the error key |
| l8 | `screens[7].canvas.lines` | $ pytest -q test_mine.py / .. / 2 passed | correct | E native pytest: mutants reach tests 1, 2, 3, 5, 7 and the error key |
| l8 | `screens[7].widget.solution` | solution: assert lookahead_check(engine_with_costs, bars, cut) | correct | E native pytest: mutants reach tests 1, 2, 3, 5, 7 and the error key; solution passes, starter fails (grade-all --code; l8 under my runs) |
| l8 | `screens[7].widget.tests` | 7 hidden tests, e.g. outcome() -> 'passed' | correct | E native pytest: mutants reach tests 1, 2, 3, 5, 7 and the error key |
| l8 | `screens[7].widget.how` | Check runs 7 hidden tests. The first runs your tests on the honest engines: they must pass. Tests 2 to 6 sw... | correct | E native pytest: mutants reach tests 1, 2, 3, 5, 7 and the error key |
| l8 | `screens[7].hints[0]` | Each test is a loop over cuts with one `assert` inside. | correct | E native pytest: mutants reach tests 1, 2, 3, 5, 7 and the error key |
| l8 | `screens[7].hints[1]` | Use the module's names `engine` and `engine_with_costs`, so the hidden checks can swap them. | correct | E native pytest: mutants reach tests 1, 2, 3, 5, 7 and the error key |
| l8 | `screens[7].hints[2]` | `for cut in (100, 200, 300): assert lookahead_check(engine, bars, cut)`. | correct | E native pytest: mutants reach tests 1, 2, 3, 5, 7 and the error key |
| l8 | `screens[7].feedback.correct` | Your tests pass on the honest engines and fail on all five leaks. | correct | E native pytest: mutants reach tests 1, 2, 3, 5, 7 and the error key |
| l8 | `screens[7].feedback.generic` | Not quite right. Read the first failing check: it names the engine your tests let through. | correct | E native pytest: mutants reach tests 1, 2, 3, 5, 7 and the error key |
| l8 | `screens[7].feedback.byKey.test-1` | Your tests fail on the honest engines. Check the cuts are inside the data. | correct | E native pytest: mutants reach tests 1, 2, 3, 5, 7 and the error key; E: its named mistake first fails this test |
| l8 | `screens[7].feedback.byKey.test-2` | Engine C passed your tests. Use cuts in the middle of the data, not at its ends. | correct | E native pytest: mutants reach tests 1, 2, 3, 5, 7 and the error key; E: its named mistake first fails this test |
| l8 | `screens[7].feedback.byKey.test-3` | Engine B passed your tests. Call `lookahead_check`, which compares every row. | correct | E native pytest: mutants reach tests 1, 2, 3, 5, 7 and the error key; E: its named mistake first fails this test |
| l8 | `screens[7].feedback.byKey.test-5` | A leaky engine with costs passed. Write a second test that checks `engine_with_costs`, and name it `test_..... | correct | E native pytest: mutants reach tests 1, 2, 3, 5, 7 and the error key; E: its named mistake first fails this test |
| l8 | `screens[7].feedback.byKey.test-7` | Only one test was collected. Split the two checks into two functions, each named `test_...`. | correct | E native pytest: mutants reach tests 1, 2, 3, 5, 7 and the error key; E: its named mistake first fails this test |
| l8 | `screens[7].feedback.byKey.error` | Your code stopped before the tests ran. Read the error below the editor. | correct | E native pytest: mutants reach tests 1, 2, 3, 5, 7 and the error key |
| l8 | `screens[7].explain.text` | Using the names `engine` and `engine_with_costs` makes the tests about the engine, not about one function. ... | correct | E native pytest: mutants reach tests 1, 2, 3, 5, 7 and the error key |
| l8 | `screens[8].prose` | Both forms test one property. Write the engine as a function $f$ of the bars $x_1, \dots, x_n$, giving rows... | correct | derivation: a same-close fill reads row t only |
| l8 | `screens[8].widget.options.no` | KEY: No: it reads only rows up to $t$, so it passes, though its fills are still too good. | correct | derivation: a same-close fill reads row t only |
| l8 | `screens[8].widget.options.yes` | wrong option: Yes: a same-close fill is look-ahead, so the check fails it. | correct | derivation: a same-close fill reads row t only |
| l8 | `screens[8].widget.options.yes.why` | You expected the check to catch every timing error. This one uses no future rows; l5's fill rule, not this ... | correct | derivation: a same-close fill reads row t only |
| l8 | `screens[8].widget.options.sometimes` | wrong option: Only at some cuts. | correct | derivation: a same-close fill reads row t only |
| l8 | `screens[8].widget.options.sometimes.why` | You treated it as a late leak. It reads nothing after row $t$ at any cut. | correct | derivation: a same-close fill reads row t only |
| l8 | `screens[8].feedback.correct` | The check proves no future rows are read, and nothing more. | correct | derivation: a same-close fill reads row t only |
| l8 | `screens[8].feedback.generic` | Not quite right. Does a same-close fill read any row after $t$? | correct | derivation: a same-close fill reads row t only |
| l8 | `screens[8].explain.text` | The property is about which rows a decision reads. A fill at the signal's close reads row $t$ only, so it p... | correct | derivation: a same-close fill reads row t only |
| l8 | `screens[9].prose` | In the project repository the two tests live in `tests/test_lookahead.py` and run on every push (`pytest` l... | correct | pytest l12 and git l10 pointers checked |
| l8 | `screens[9].canvas.lines` | $ pytest -q tests/ / ........ / 8 passed in 2.31s | correct | pytest l12 and git l10 pointers checked |
| l8 | `screens[9].widget.options.right` | KEY: A test cuts the data at several dates and replaces the future with noise, on every push | correct | pytest l12 and git l10 pointers checked |
| l8 | `screens[9].widget.options.sharpe` | wrong option: Its Sharpe is below 2, so it cannot be peeking at the future | correct | pytest l12 and git l10 pointers checked |
| l8 | `screens[9].widget.options.sharpe.why` | You offered the Sharpe as proof. Engine B leaked at 0.60. | correct | pytest l12 and git l10 pointers checked |
| l8 | `screens[9].widget.options.careful` | wrong option: I was careful to use `shift(1)` everywhere in the code | correct | pytest l12 and git l10 pointers checked |
| l8 | `screens[9].widget.options.careful.why` | You offered care instead of a test. One missed shift is a typo away, which is why the check exists. | correct | pytest l12 and git l10 pointers checked |
| l8 | `screens[9].widget.options.never` | wrong option: It is impossible to know without seeing live results | correct | pytest l12 and git l10 pointers checked |
| l8 | `screens[9].widget.options.never.why` | You gave up too soon. You cannot prove every bug absent, but this property you can test directly. | correct | pytest l12 and git l10 pointers checked |
| l8 | `screens[9].hints[0]` | What would convince a sceptic who has not read your code? | correct | pytest l12 and git l10 pointers checked |
| l8 | `screens[9].hints[1]` | A test that changes the future and shows the past does not move. | correct | pytest l12 and git l10 pointers checked |
| l8 | `screens[9].hints[2]` | Name the test, how it cuts, and when it runs. | correct | pytest l12 and git l10 pointers checked |
| l8 | `screens[9].feedback.correct` | Evidence a reviewer can rerun, not a promise. | correct | pytest l12 and git l10 pointers checked |
| l8 | `screens[9].feedback.generic` | Not quite right. Pick the answer a sceptic could check for themselves. | correct | pytest l12 and git l10 pointers checked |
| l8 | `screens[9].explain.text` | The honest answer names a test anyone can rerun. A complete one also says what it does not cover: the fill ... | correct | pytest l12 and git l10 pointers checked |
| l8 | `quiz[0].prose` | An engine fills at the next open. Its signal on row $t$ reads the close of row $t + 1$. | correct | restates s2 |
| l8 | `quiz[0].widget.options.target` | KEY: The target | correct | restates s2 |
| l8 | `quiz[0].widget.options.equity` | wrong option: The equity | correct | restates s2 |
| l8 | `quiz[0].widget.options.equity.why` | You looked at the result. The order from row $c - 1$ fills on row $c$, after the cut. | correct | restates s2 |
| l8 | `quiz[0].widget.options.none` | wrong option: None: the leak is invisible | correct | restates s2 |
| l8 | `quiz[0].widget.options.none.why` | You missed the decision column. The target on row $c - 1$ differs between the runs. | correct | restates s2 |
| l8 | `quiz[0].feedback.correct` | The decision differs; the fill is after the cut. | correct | restates s2 |
| l8 | `quiz[0].feedback.generic` | Not quite right. Which column is decided on row $c - 1$ itself? | correct | restates s2 |
| l8 | `quiz[0].explain.text` | The target on row $c - 1$ reads row $c$, which the cut run lacks. Its fill lands on row $c$, outside the co... | correct | restates s2 |
| l8 | `quiz[1].prose` | Four bugs in four engines. | correct | restates s8 |
| l8 | `quiz[1].widget.options.shift` | KEY: A signal from `close.shift(-1)` | correct | restates s8 |
| l8 | `quiz[1].widget.options.centre` | KEY: A signal from `rolling(5, center=True).mean()` | correct | restates s8 |
| l8 | `quiz[1].widget.options.sign` | wrong option: Costs added to cash instead of taken off | correct | restates s8 |
| l8 | `quiz[1].widget.options.sign.why` | You treated a cost bug as look-ahead. It reads no future rows, so the check passes it. | correct | restates s8 |
| l8 | `quiz[1].widget.options.close` | wrong option: Fills at the close of the signal bar | correct | restates s8 |
| l8 | `quiz[1].widget.options.close.why` | You treated a bad fill as look-ahead. It reads only row $t$, so the check passes it. | correct | restates s8 |
| l8 | `quiz[1].feedback.correct` | The check catches reads of future rows, and only those. | correct | restates s8 |
| l8 | `quiz[1].feedback.generic` | Not quite right. Ask which bugs read a row after $t$. | correct | restates s8 |
| l8 | `quiz[1].explain.text` | A shifted or centred window reads rows after $t$, so cutting the data changes earlier rows. A wrong cost si... | correct | restates s8 |
| l8 | `quiz[2].prose` | A test runs `lookahead_check(engine, bars, 0)`. | correct | C: the engines raise on an empty frame |
| l8 | `quiz[2].widget.options.nothing` | KEY: Nothing: it compares no rows | correct | C: the engines raise on an empty frame |
| l8 | `quiz[2].widget.options.all` | wrong option: Every leak, since every row is after the cut | correct | C: the engines raise on an empty frame |
| l8 | `quiz[2].widget.options.all.why` | You counted the rows after the cut. The check compares the rows before it, and there are none. | correct | C: the engines raise on an empty frame |
| l8 | `quiz[2].widget.options.first` | wrong option: Leaks in the first row only | correct | C: the engines raise on an empty frame |
| l8 | `quiz[2].widget.options.first.why` | With `cut = 0`, even the first row is outside the comparison. | correct | C: the engines raise on an empty frame |
| l8 | `quiz[2].feedback.correct` | An empty comparison catches nothing. | correct | C: the engines raise on an empty frame |
| l8 | `quiz[2].feedback.generic` | Not quite right. How many rows lie before the cut? | correct | C: the engines raise on an empty frame |
| l8 | `quiz[2].explain.text` | With the cut at 0 there are no rows to compare, so nothing can be caught. Our engines even stop with an err... | correct | C: the engines raise on an empty frame |
| l8 | `summary.ideas[0]` | Cut the data: an honest engine's rows before the cut are identical whether or not the later rows exist, or ... | correct | restates s1 to s6 |
| l8 | `summary.ideas[1]` | Compare every column, the decisions included: a leak at the cut shows in the target a row before it reaches... | correct | restates s1 to s6 |
| l8 | `summary.ideas[2]` | A Sharpe below 2 proves nothing: a full-sample scaling leak reports an ordinary 0.60. The check runs in `te... | correct | restates s1 to s6 |
| l8 | `summary.formula` | f(x_{1:c}) = f(x_{1:n})_{1:c} \quad \text{for every } 1 < c < n / And the same with the rows after $c$ repl... | correct | restates s1 to s6 |
| l8 | `summary.trap` | Testing that the Sharpe is not too high. A quiet leak, such as a full-sample volatility, leaves the Sharpe ... | correct | restates s1 to s6 |
| l9 | `screens[0].prose` | Two rules ran through our engine on `make_bars()`, five years of seeded daily bars, each from £1m. Rule A i... | correct | C: both end near £1.16m; vols 15.5% and 10.4%; falls 23% and 14.5% |
| l9 | `screens[0].widget.options.b` | KEY: B: it reached the same place with smaller swings. | correct | C: both end near £1.16m; vols 15.5% and 10.4%; falls 23% and 14.5% |
| l9 | `screens[0].widget.options.a-trades` | wrong option: A: it traded more, so its result rests on more trades. | correct | C: both end near £1.16m; vols 15.5% and 10.4%; falls 23% and 14.5% |
| l9 | `screens[0].widget.options.a-trades.why` | Trading more does not make a result more reliable. Look at how far A fell on the way. | correct | C: both end near £1.16m; vols 15.5% and 10.4%; falls 23% and 14.5% |
| l9 | `screens[0].widget.options.same` | wrong option: Neither: the same final value means the same quality. | correct | C: both end near £1.16m; vols 15.5% and 10.4%; falls 23% and 14.5% |
| l9 | `screens[0].widget.options.same.why` | The final value hides the path. A fell 23% from its peak at one point; B never fell more than 14.5%. | correct | C: both end near £1.16m; vols 15.5% and 10.4%; falls 23% and 14.5% |
| l9 | `screens[0].widget.options.a-swings` | wrong option: A: bigger swings show it took more opportunities. | correct | C: both end near £1.16m; vols 15.5% and 10.4%; falls 23% and 14.5% |
| l9 | `screens[0].widget.options.a-swings.why` | Bigger swings are risk you carried. Here they bought no extra return. | correct | C: both end near £1.16m; vols 15.5% and 10.4%; falls 23% and 14.5% |
| l9 | `screens[0].hints[0]` | Both end in the same place. What else differs between the lines? | correct | C: both end near £1.16m; vols 15.5% and 10.4%; falls 23% and 14.5% |
| l9 | `screens[0].hints[1]` | Compare how far each line drops from its highs. | correct | C: both end near £1.16m; vols 15.5% and 10.4%; falls 23% and 14.5% |
| l9 | `screens[0].hints[2]` | Same return, less risk along the way: pick the steadier line. | correct | C: both end near £1.16m; vols 15.5% and 10.4%; falls 23% and 14.5% |
| l9 | `screens[0].feedback.correct` | Same 16% gain, smaller swings. | correct | C: both end near £1.16m; vols 15.5% and 10.4%; falls 23% and 14.5% |
| l9 | `screens[0].feedback.generic` | Not quite right. Same end point, so compare the paths. | correct | C: both end near £1.16m; vols 15.5% and 10.4%; falls 23% and 14.5% |
| l9 | `screens[0].feedback.byKey.same` | You judged by the end point alone. The paths carried very different risk. | correct | C: both end near £1.16m; vols 15.5% and 10.4%; falls 23% and 14.5% |
| l9 | `screens[0].explain.text` | Both turned £1m into £1.16m. A's daily returns had an annual volatility of 15.5%, B's 10.4%. Return per uni... | correct | C: both end near £1.16m; vols 15.5% and 10.4%; falls 23% and 14.5% |
| l9 | `screens[1].prose` | Ten daily returns of one strategy. Leverage multiplies every return: twice the position, twice the gain or ... | correct | D4: leverage scales mean and sd alike |
| l9 | `screens[1].canvas.caption` | Leverage {{k}}: mean {{fixed(m, 3)}}%, sd {{fixed(s, 3)}}% | correct | D4: leverage scales mean and sd alike |
| l9 | `screens[1].widget.options.same` | KEY: It stays the same | correct | D4: leverage scales mean and sd alike |
| l9 | `screens[1].widget.options.triples` | wrong option: It triples | correct | D4: leverage scales mean and sd alike |
| l9 | `screens[1].widget.options.triples.why` | You tripled the mean, but the sd tripled too. Divide the caption's two numbers at 1 and at 3. | correct | D4: leverage scales mean and sd alike |
| l9 | `screens[1].widget.options.third` | wrong option: It falls to a third | correct | D4: leverage scales mean and sd alike |
| l9 | `screens[1].widget.options.third.why` | Leverage scales the mean up, not down. Both numbers grow by the same factor. | correct | D4: leverage scales mean and sd alike |
| l9 | `screens[1].widget.options.root` | wrong option: It grows by $\sqrt{3}$ | correct | D4: leverage scales mean and sd alike |
| l9 | `screens[1].widget.options.root.why` | That is how the sd grows with time, not with leverage. Here both grow by exactly 3. | correct | D4: leverage scales mean and sd alike |
| l9 | `screens[1].hints[0]` | Read the mean and the sd at leverage 1, then at 3. | correct | D4: leverage scales mean and sd alike |
| l9 | `screens[1].hints[1]` | Divide each pair. Day 3 shows the scaling: 0.8 becomes 2.4. | correct | D4: leverage scales mean and sd alike |
| l9 | `screens[1].feedback.correct` | Mean and sd scale together, so the ratio does not move. | correct | D4: leverage scales mean and sd alike |
| l9 | `screens[1].feedback.generic` | Not quite right. Divide the mean by the sd at two leverages. | correct | D4: leverage scales mean and sd alike |
| l9 | `screens[1].explain.text` | At 1 the ratio is $0.150 / 0.455 = 0.33$; at 3 it is $0.450 / 1.366 = 0.33$. Leverage changes the size of t... | correct | D4: leverage scales mean and sd alike |
| l9 | `screens[2].prose` | That ratio is the **Sharpe ratio**. Strictly, it is the mean return in excess of the risk-free rate, over t... | correct | Sharpe (1994); sample sd n-1 (Casella and Berger 5.3); A table |
| l9 | `screens[2].canvas.caption` | Squared deviations from the mean add to 1.865 (%²). | correct | Sharpe (1994); sample sd n-1 (Casella and Berger 5.3); A table |
| l9 | `screens[2].widget.rows` | keys [0.15, 0.4552, 0.3295] | correct | Sharpe (1994); sample sd n-1 (Casella and Berger 5.3); A table; cells recomputed |
| l9 | `screens[2].hints[0]` | The ten returns add to 1.5. | correct | Sharpe (1994); sample sd n-1 (Casella and Berger 5.3); A table |
| l9 | `screens[2].hints[1]` | The sd is $\sqrt{1.865 / 9}$. | correct | Sharpe (1994); sample sd n-1 (Casella and Berger 5.3); A table |
| l9 | `screens[2].hints[2]` | Mean 0.15, sd 0.4552, ratio $0.15 / 0.4552$. | correct | Sharpe (1994); sample sd n-1 (Casella and Berger 5.3); A table |
| l9 | `screens[2].feedback.correct` | Daily Sharpe 0.33: mean 0.15% over sd 0.455%. | correct | Sharpe (1994); sample sd n-1 (Casella and Berger 5.3); A table |
| l9 | `screens[2].feedback.generic` | Not quite right. The mean is the sum over 10; the sd divides 1.865 by 9, then takes the root. | correct | Sharpe (1994); sample sd n-1 (Casella and Berger 5.3); A table |
| l9 | `screens[2].explain.text` | You divided 1.5 by 10, then took $\sqrt{1.865/9} = 0.455$. The ratio $0.15/0.455 = 0.33$ is per day. Dividi... | correct | Sharpe (1994); sample sd n-1 (Casella and Berger 5.3); A table |
| l9 | `screens[2].explain.canvas.caption` | Mean 0.15%, sample sd 0.455%, daily Sharpe 0.33 | correct | Sharpe (1994); sample sd n-1 (Casella and Berger 5.3); A table |
| l9 | `screens[3].prose` | A daily Sharpe ratio is a small number. To compare across data, we **annualise**: multiply by $\sqrt{252}$,... | correct | A; C table recomputed |
| l9 | `screens[3].canvas.rows` | table: A 0.0166% 0.978%; B 0.0139% 0.652% | correct | A; C table recomputed |
| l9 | `screens[3].widget.answer` | key 0.3384 (tol 0.006) | correct | A; C table recomputed; key recomputed |
| l9 | `screens[3].widget.accept` | 0.34 (from $0.0139/0.652 = 0.0213$ times 15.87), within 0.006 | correct | A; C table recomputed |
| l9 | `screens[3].widget.wrong.x252` | slip x252 = 5.372 (tol 0.05) | correct | A; C table recomputed; slip recomputed from its named mistake; window clear of the key (B) |
| l9 | `screens[3].widget.wrong.daily` | slip daily = 0.0213 (tol 0.002) | correct | A; C table recomputed; slip recomputed from its named mistake; window clear of the key (B) |
| l9 | `screens[3].widget.wrong.ruleA` | slip ruleA = 0.27 (tol 0.006) | correct | A; C table recomputed; slip recomputed from its named mistake; window clear of the key (B) |
| l9 | `screens[3].hints[0]` | Start with B's daily mean over daily sd. | correct | A; C table recomputed |
| l9 | `screens[3].hints[1]` | Use row B only. | correct | A; C table recomputed |
| l9 | `screens[3].hints[2]` | $0.0139 / 0.652 = 0.0213$; times 15.87. | correct | A; C table recomputed |
| l9 | `screens[3].feedback.correct` | 0.34 a year, against 0.27 for A. | correct | A; C table recomputed |
| l9 | `screens[3].feedback.generic` | Not quite right. Divide B's mean by its sd, then multiply by $\sqrt{252}$. | correct | A; C table recomputed |
| l9 | `screens[3].feedback.byKey.x252` | You multiplied by 252. The sd grows with the square root of time, so the ratio scales by $\sqrt{252}$. | correct | A; C table recomputed |
| l9 | `screens[3].feedback.byKey.daily` | That is the daily ratio. Multiply by $\sqrt{252} = 15.87$ to annualise it. | correct | A; C table recomputed |
| l9 | `screens[3].feedback.byKey.ruleA` | That is rule A. Use row B. | correct | A; C table recomputed |
| l9 | `screens[3].explain.text` | B's daily ratio is $0.0139/0.652 = 0.0213$, and $0.0213 \times 15.87 = 0.34$. A's is $0.0166/0.978 \times 1... | correct | A; C table recomputed |
| l9 | `screens[4].prose` | A fund reports **monthly** returns: mean 0.8% a month, sd 3.5% a month. The rule is the same; only the numb... | correct | A |
| l9 | `screens[4].canvas.rows` | table: Daily 0.0139% 0.652% 252; Monthly 0.8% 3.5% ? | correct | A |
| l9 | `screens[4].widget.answer` | key 0.7918 (tol 0.006) | correct | A; key recomputed |
| l9 | `screens[4].widget.accept` | 0.79 ($0.8/3.5 \times \sqrt{12}$), within 0.006 | correct | A |
| l9 | `screens[4].widget.wrong.x252` | slip x252 = 3.628 (tol 0.02) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| l9 | `screens[4].widget.wrong.x12` | slip x12 = 2.743 (tol 0.02) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| l9 | `screens[4].hints[0]` | How many months are in a year? | correct | A |
| l9 | `screens[4].hints[1]` | The missing cell is 12. | correct | A |
| l9 | `screens[4].hints[2]` | $0.8/3.5 = 0.229$; times $\sqrt{12} = 3.46$. | correct | A |
| l9 | `screens[4].feedback.correct` | 0.79: the same rule with 12 periods a year. | correct | A |
| l9 | `screens[4].feedback.generic` | Not quite right. Monthly ratio, times the square root of 12. | correct | A |
| l9 | `screens[4].feedback.byKey.x252` | You used $\sqrt{252}$, the daily factor. These are monthly returns: use $\sqrt{12}$. | correct | A |
| l9 | `screens[4].feedback.byKey.x12` | You multiplied by 12. The sd grows with $\sqrt{12}$, so the ratio does too. | correct | A |
| l9 | `screens[4].explain.text` | The monthly ratio is $0.8/3.5 = 0.229$. Twelve months a year gives $0.229 \times \sqrt{12} = 0.79$. The fac... | correct | A |
| l9 | `screens[5].prose` | A rule is in the market half the year and flat the other half. A colleague computes its Sharpe on the 126 d... | correct | A options; C: all-days sd 0.708%; D8 sqrt(2) |
| l9 | `screens[5].canvas.rows` | table: In the market 126 0.08% 1.00%; Flat (return 0) 126 0 0; All days 252 0.04% 0.708% | correct | A options; C: all-days sd 0.708%; D8 sqrt(2) |
| l9 | `screens[5].widget.options.all` | KEY: 0.90 | correct | A options; C: all-days sd 0.708%; D8 sqrt(2) |
| l9 | `screens[5].widget.options.active` | wrong option: 1.27 | correct | A options; C: all-days sd 0.708%; D8 sqrt(2) |
| l9 | `screens[5].widget.options.active.why` | That uses only the days in the market. Your money sat idle on the flat days too, earning 0. | correct | A options; C: all-days sd 0.708%; D8 sqrt(2) |
| l9 | `screens[5].widget.options.half` | wrong option: 0.63 | correct | A options; C: all-days sd 0.708%; D8 sqrt(2) |
| l9 | `screens[5].widget.options.half.why` | You halved the mean but kept the active days' sd. The zeros shrink the sd as well. | correct | A options; C: all-days sd 0.708%; D8 sqrt(2) |
| l9 | `screens[5].widget.options.double` | wrong option: 1.79 | correct | A options; C: all-days sd 0.708%; D8 sqrt(2) |
| l9 | `screens[5].widget.options.double.why` | You doubled instead of averaging in the zeros. Flat days lower the mean. | correct | A options; C: all-days sd 0.708%; D8 sqrt(2) |
| l9 | `screens[5].hints[0]` | Which days did the capital exist on? | correct | A options; C: all-days sd 0.708%; D8 sqrt(2) |
| l9 | `screens[5].hints[1]` | Use the all-days row. | correct | A options; C: all-days sd 0.708%; D8 sqrt(2) |
| l9 | `screens[5].hints[2]` | $0.04 / 0.708 \times 15.87$. | correct | A options; C: all-days sd 0.708%; D8 sqrt(2) |
| l9 | `screens[5].feedback.correct` | 0.90, from all 252 days. | correct | A options; C: all-days sd 0.708%; D8 sqrt(2) |
| l9 | `screens[5].feedback.generic` | Not quite right. Compute it on every day, the flat ones included. | correct | A options; C: all-days sd 0.708%; D8 sqrt(2) |
| l9 | `screens[5].feedback.byKey.active` | You dropped the flat days. That overstates the Sharpe by about $\sqrt{2}$ here. | correct | A options; C: all-days sd 0.708%; D8 sqrt(2) |
| l9 | `screens[5].explain.text` | On all days the mean is 0.04% and the sd 0.708%, so $0.04/0.708 \times 15.87 = 0.90$. Dropping the zeros gi... | correct | A options; C: all-days sd 0.708%; D8 sqrt(2) |
| l9 | `screens[6].prose` | A colleague's strategy has a daily Sharpe ratio of 0.05. Their report says 12.6 a year. The chart shows bot... | correct | A options |
| l9 | `screens[6].canvas.functions` | 0.05*x; 0.05*sqrt(x) | correct | A options |
| l9 | `screens[6].widget.options.root` | KEY: 0.79 | correct | A options |
| l9 | `screens[6].widget.options.lin` | wrong option: 12.6 | correct | A options |
| l9 | `screens[6].widget.options.lin.why` | You multiplied by 252. The mean grows by 252 but the sd only by $\sqrt{252}$. | correct | A options |
| l9 | `screens[6].widget.options.cal` | wrong option: 0.96 | correct | A options |
| l9 | `screens[6].widget.options.cal.why` | You used $\sqrt{365}$, calendar days. Returns come on about 252 trading days. | correct | A options |
| l9 | `screens[6].widget.options.none` | wrong option: 0.05 | correct | A options |
| l9 | `screens[6].widget.options.none.why` | That is the daily figure. It needs scaling to a year to compare with anything. | correct | A options |
| l9 | `screens[6].hints[0]` | How does a year's sd relate to a day's? | correct | A options |
| l9 | `screens[6].hints[1]` | Read the solid curve at 252. | correct | A options |
| l9 | `screens[6].hints[2]` | $0.05 \times \sqrt{252} = 0.05 \times 15.87$. | correct | A options |
| l9 | `screens[6].feedback.correct` | 0.79. A Sharpe of 12.6 would be a miracle or a bug. | correct | A options |
| l9 | `screens[6].feedback.generic` | Not quite right. Scale by the square root of 252. | correct | A options |
| l9 | `screens[6].feedback.byKey.lin` | You scaled by 252, the trap. That treats the sd as growing as fast as the mean. | correct | A options |
| l9 | `screens[6].explain.text` | Over 252 days the mean grows 252 times and the sd $\sqrt{252}$ times. Their ratio grows by $\sqrt{252} = 15... | correct | A options |
| l9 | `screens[7].prose` | Now the rule you used, line by line. Take daily returns that are independent, each with mean $\mu$ and sd $... | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: time aggregation by sqrt(q) for IID returns; D3 |
| l9 | `screens[7].widget.answer` | key ['s1', 's2', 's3', 's4', 's5'] | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: time aggregation by sqrt(q) for IID returns; D3 |
| l9 | `screens[7].widget.lines.s1` | A year's return is about the sum: $R \approx r_1 + r_2 + \cdots + r_{252}$ | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: time aggregation by sqrt(q) for IID returns; D3 |
| l9 | `screens[7].widget.lines.s2` | Means add: $E[R] = 252\,\mu$ | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: time aggregation by sqrt(q) for IID returns; D3 |
| l9 | `screens[7].widget.lines.s3` | Variances of independent returns add: $Var(R) = 252\,\sigma^2$ | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: time aggregation by sqrt(q) for IID returns; D3 |
| l9 | `screens[7].widget.lines.s4` | Take the root for the yearly sd: $\sqrt{252}\,\sigma$ | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: time aggregation by sqrt(q) for IID returns; D3 |
| l9 | `screens[7].widget.lines.s5` | Divide: $\dfrac{252\,\mu}{\sqrt{252}\,\sigma} = \sqrt{252}\,\dfrac{\mu}{\sigma}$ | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: time aggregation by sqrt(q) for IID returns; D3 |
| l9 | `screens[7].hints[0]` | Start from what a year's return is made of. | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: time aggregation by sqrt(q) for IID returns; D3 |
| l9 | `screens[7].hints[1]` | The mean and the variance lines can come in either order. | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: time aggregation by sqrt(q) for IID returns; D3 |
| l9 | `screens[7].hints[2]` | Sum, mean, variance, root, ratio. | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: time aggregation by sqrt(q) for IID returns; D3 |
| l9 | `screens[7].feedback.correct` | Sum, then mean and variance, then the root, then the ratio. | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: time aggregation by sqrt(q) for IID returns; D3 |
| l9 | `screens[7].feedback.generic` | Not quite right. Each line needs the one before it. | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: time aggregation by sqrt(q) for IID returns; D3 |
| l9 | `screens[7].feedback.byKey.s4` | The yearly sd is the root of the yearly variance, so it comes after the variance line. | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: time aggregation by sqrt(q) for IID returns; D3 |
| l9 | `screens[7].feedback.byKey.s5` | The ratio needs both the yearly mean and the yearly sd, so it is last. | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: time aggregation by sqrt(q) for IID returns; D3 |
| l9 | `screens[7].explain.text` | Means add and variances of independent days add. So the mean scales by 252 and the sd by its root. The inde... | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: time aggregation by sqrt(q) for IID returns; D3 |
| l9 | `screens[8].prose` | A measured Sharpe ratio is an estimate. For independent, normally distributed returns, Lo (2002) gives its ... | imprecise | Lo (2002), The Statistics of Sharpe Ratios, IID case is a large-sample result; the lesson states it without that condition (finding 3) |
| l9 | `screens[8].canvas.caption` | Years of daily data: {{n}}. Standard error {{fixed(sqrt((1 + 1 / 504) / n), 2)}} | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: asymptotic variance (1 + SR^2/2)/T; D1 simulation |
| l9 | `screens[8].widget.answer` | key 4 (tol 0) | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: asymptotic variance (1 + SR^2/2)/T; D1 simulation; key recomputed |
| l9 | `screens[8].widget.accept` | 4 years: the standard error is 0.50, and $P(\text{below } 0) = 2.3\%$ | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: asymptotic variance (1 + SR^2/2)/T; D1 simulation |
| l9 | `screens[8].widget.wrong.one` | slip one = 1 (tol 0) | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: asymptotic variance (1 + SR^2/2)/T; D1 simulation; slip recomputed from its named mistake; window clear of the key (B) |
| l9 | `screens[8].widget.wrong.three` | slip three = 3 (tol 0) | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: asymptotic variance (1 + SR^2/2)/T; D1 simulation; slip recomputed from its named mistake; window clear of the key (B) |
| l9 | `screens[8].hints[0]` | Slide the years and watch the shaded tail's probability. | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: asymptotic variance (1 + SR^2/2)/T; D1 simulation |
| l9 | `screens[8].hints[1]` | You need 0 to sit about 2 standard errors below 1. | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: asymptotic variance (1 + SR^2/2)/T; D1 simulation |
| l9 | `screens[8].hints[2]` | $1/\sqrt{n} \le 0.5$ needs $n \ge 4$. | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: asymptotic variance (1 + SR^2/2)/T; D1 simulation |
| l9 | `screens[8].feedback.correct` | Four years: only then is 0 two standard errors away. | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: asymptotic variance (1 + SR^2/2)/T; D1 simulation |
| l9 | `screens[8].feedback.generic` | Not quite right. Slide until the shaded probability drops under 0.025. | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: asymptotic variance (1 + SR^2/2)/T; D1 simulation |
| l9 | `screens[8].feedback.byKey.one` | With one year the standard error is about 1, so a true Sharpe of 1 measures below 0 about 16% of the time. | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: asymptotic variance (1 + SR^2/2)/T; D1 simulation |
| l9 | `screens[8].feedback.byKey.three` | At 3 years the tail is still 4.2%. Try one more year. | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: asymptotic variance (1 + SR^2/2)/T; D1 simulation |
| l9 | `screens[8].explain.text` | One year gives a standard error near 1, so a Sharpe of 1 cannot be told from 0. At 4 years it is 0.50 and t... | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: asymptotic variance (1 + SR^2/2)/T; D1 simulation |
| l9 | `screens[9].prose` | Now the engine's first metric. `returns` may be a list or a pandas Series and may hold NaN, such as the fir... | correct | C: constant series sd is about 5e-20, not 0; solution and starter (grade-all) |
| l9 | `screens[9].canvas.lines` | >>> sharpe([0.01, -0.005, 0.007, 0.002, -0.003]) / 5.474264 / >>> sharpe([0.0003] * 252) / 0.0 | correct | C: constant series sd is about 5e-20, not 0; solution and starter (grade-all) |
| l9 | `screens[9].widget.solution` | solution: return float(math.sqrt(periods) * r.mean() / sd) | correct | C: constant series sd is about 5e-20, not 0; solution and starter (grade-all); solution passes, starter fails (grade-all --code; l8 under my runs) |
| l9 | `screens[9].widget.tests` | 10 hidden tests, e.g. round(sharpe([0.01, -0.005, 0.007, 0.002, -0.003]), 6) -> 5.474264 | correct | C: constant series sd is about 5e-20, not 0; solution and starter (grade-all) |
| l9 | `screens[9].widget.how` | Check runs 10 hidden tests: hand lists (one daily with `periods=1`, one monthly), flat series, NaN, a Serie... | correct | C: constant series sd is about 5e-20, not 0; solution and starter (grade-all) |
| l9 | `screens[9].hints[0]` | `dropna()` first, then `std(ddof=1)`. | correct | C: constant series sd is about 5e-20, not 0; solution and starter (grade-all) |
| l9 | `screens[9].hints[1]` | A constant list of 252 values can give an sd of about 1e-19, not 0. | correct | C: constant series sd is about 5e-20, not 0; solution and starter (grade-all) |
| l9 | `screens[9].hints[2]` | `return float(math.sqrt(periods) * r.mean() / sd)` after the two guards. | correct | C: constant series sd is about 5e-20, not 0; solution and starter (grade-all) |
| l9 | `screens[9].feedback.correct` | Rule A's net Sharpe is 0.27, as the daily table for rules A and B gave. | correct | C: constant series sd is about 5e-20, not 0; solution and starter (grade-all) |
| l9 | `screens[9].feedback.generic` | Not quite right. Read the first failing test: is it a guard or the formula? | correct | C: constant series sd is about 5e-20, not 0; solution and starter (grade-all) |
| l9 | `screens[9].explain.text` | The guard compares with `1e-12`, not `== 0`. Pandas sums floats in a way that leaves about 1e-19 of noise o... | correct | C: constant series sd is about 5e-20, not 0; solution and starter (grade-all) |
| l9 | `screens[10].prose` | Two helpers. `sharpe_se` is Lo's standard error: turn the annual Sharpe into a per-period one, apply $\sqrt... | correct | C: 1.001, 1.22, -0.69 recomputed |
| l9 | `screens[10].canvas.lines` | >>> sharpe_se(1.0, 1) / 1.000992 / >>> sharpe_se(1.0, 1, periods=1) / 1.224745 | correct | C: 1.001, 1.22, -0.69 recomputed |
| l9 | `screens[10].widget.solution` | solution: return roll.mean() / roll.std(ddof=1) * math.sqrt(periods) | correct | C: 1.001, 1.22, -0.69 recomputed; solution passes, starter fails (grade-all --code; l8 under my runs) |
| l9 | `screens[10].widget.tests` | 10 hidden tests, e.g. round(sharpe_se(1.0, 1), 6) -> 1.000992 | correct | C: 1.001, 1.22, -0.69 recomputed |
| l9 | `screens[10].widget.how` | Check runs 10 hidden tests. Five are standard errors (daily, yearly and monthly data); five are rolling che... | correct | C: 1.001, 1.22, -0.69 recomputed |
| l9 | `screens[10].hints[0]` | `sr = sr_annual / math.sqrt(periods)` and `T = n_years * periods`. | correct | C: 1.001, 1.22, -0.69 recomputed |
| l9 | `screens[10].hints[1]` | `r.rolling(window)` gives `.mean()` and `.std(ddof=1)`. | correct | C: 1.001, 1.22, -0.69 recomputed |
| l9 | `screens[10].hints[2]` | Return `roll.mean() / roll.std(ddof=1) * math.sqrt(periods)`; pandas leaves NaN until the window fills. | correct | C: 1.001, 1.22, -0.69 recomputed |
| l9 | `screens[10].feedback.correct` | With daily data the standard error is about $1/\sqrt{\text{years}}$; the $SR^2$ term barely moves it. | correct | C: 1.001, 1.22, -0.69 recomputed |
| l9 | `screens[10].feedback.generic` | Not quite right. Check the per-period conversion first: the formula works in periods, not years. | correct | C: 1.001, 1.22, -0.69 recomputed |
| l9 | `screens[10].explain.text` | For one year of daily data the error is 1.001; on one yearly observation it is 1.22. The $SR^2/2$ term matt... | correct | C: 1.001, 1.22, -0.69 recomputed |
| l9 | `screens[11].prose` | A fund's monthly factsheet quotes a Sharpe ratio of 1.4 from 18 months of monthly returns. On a desk, a "Sh... | correct | A by Lo (2002), The Statistics of Sharpe Ratios, IID case; D2: simulated sd at T = 18 is 0.91 |
| l9 | `screens[11].widget.answer` | key 0.8492 (tol 0.015) | correct | A by Lo (2002), The Statistics of Sharpe Ratios, IID case; D2: simulated sd at T = 18 is 0.91; key recomputed |
| l9 | `screens[11].widget.accept` | 0.85: per-month Sharpe $1.4/\sqrt{12} = 0.404$, $\sqrt{(1 + 0.404^2/2)/18} = 0.245$, times $\sqrt{12}$ | correct | A by Lo (2002), The Statistics of Sharpe Ratios, IID case; D2: simulated sd at T = 18 is 0.91 |
| l9 | `screens[11].widget.wrong.yearly` | slip yearly = 1.149 (tol 0.015) | correct | A by Lo (2002), The Statistics of Sharpe Ratios, IID case; D2: simulated sd at T = 18 is 0.91; slip recomputed from its named mistake; window clear of the key (B) |
| l9 | `screens[11].widget.wrong.noroot` | slip noroot = 0.245 (tol 0.01) | correct | A by Lo (2002), The Statistics of Sharpe Ratios, IID case; D2: simulated sd at T = 18 is 0.91; slip recomputed from its named mistake; window clear of the key (B) |
| l9 | `screens[11].hints[0]` | Here periods = 12 and years = 1.5, so $T = 18$. | correct | A by Lo (2002), The Statistics of Sharpe Ratios, IID case; D2: simulated sd at T = 18 is 0.91 |
| l9 | `screens[11].hints[1]` | The monthly Sharpe is $1.4/\sqrt{12} = 0.404$. | correct | A by Lo (2002), The Statistics of Sharpe Ratios, IID case; D2: simulated sd at T = 18 is 0.91 |
| l9 | `screens[11].hints[2]` | $\sqrt{(1 + 0.0817)/18} = 0.245$; times 3.46. | correct | A by Lo (2002), The Statistics of Sharpe Ratios, IID case; D2: simulated sd at T = 18 is 0.91 |
| l9 | `screens[11].feedback.correct` | About 0.85: the true Sharpe could plausibly be anywhere from below 0 to about 3. | correct | A by Lo (2002), The Statistics of Sharpe Ratios, IID case; D2: simulated sd at T = 18 is 0.91 |
| l9 | `screens[11].feedback.generic` | Not quite right. Work in months: $T = 18$, then annualise the error. | correct | A by Lo (2002), The Statistics of Sharpe Ratios, IID case; D2: simulated sd at T = 18 is 0.91 |
| l9 | `screens[11].feedback.byKey.yearly` | You treated 1.5 years as 1.5 yearly observations. The fund reported 18 monthly ones. | correct | A by Lo (2002), The Statistics of Sharpe Ratios, IID case; D2: simulated sd at T = 18 is 0.91 |
| l9 | `screens[11].feedback.byKey.noroot` | That is the monthly error. Multiply by $\sqrt{12}$ to put it in annual units. | correct | A by Lo (2002), The Statistics of Sharpe Ratios, IID case; D2: simulated sd at T = 18 is 0.91 |
| l9 | `screens[11].explain.text` | The error is 0.85, so 1.4 is only $1.4/0.85 = 1.65$ errors from zero. That falls short of the usual 2. Eigh... | imprecise | D2: with 18 monthly returns the simulated sd is 0.91, 7% above the formula's 0.85 (finding 3) |
| l9 | `quiz[0].prose` | A strategy's daily returns have mean 0.03% and sd 0.9%. | correct | A |
| l9 | `quiz[0].widget.answer` | key 0.5292 (tol 0.006) | correct | A; key recomputed |
| l9 | `quiz[0].widget.accept` | 0.53 ($0.03/0.9 \times \sqrt{252}$) | correct | A |
| l9 | `quiz[0].widget.wrong.x252` | slip x252 = 8.4 (tol 0.05) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| l9 | `quiz[0].widget.wrong.daily` | slip daily = 0.0333 (tol 0.004) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| l9 | `quiz[0].feedback.correct` | 0.53. | correct | A |
| l9 | `quiz[0].feedback.generic` | Not quite right. Daily ratio times $\sqrt{252}$. | correct | A |
| l9 | `quiz[0].feedback.byKey.x252` | You multiplied by 252. Use $\sqrt{252}$. | correct | A |
| l9 | `quiz[0].feedback.byKey.daily` | That is the daily ratio. Annualise it. | correct | A |
| l9 | `quiz[0].explain.text` | $0.03/0.9 = 0.0333$ a day, and $0.0333 \times 15.87 = 0.53$ a year. | correct | A |
| l9 | `quiz[1].prose` | A weekly rebalanced strategy has a Sharpe ratio of 0.1 per week. | correct | A options |
| l9 | `quiz[1].widget.options.a` | KEY: 0.72 | correct | A options |
| l9 | `quiz[1].widget.options.b` | wrong option: 5.2 | correct | A options |
| l9 | `quiz[1].widget.options.b.why` | You multiplied by 52. The ratio scales by $\sqrt{52}$. | correct | A options |
| l9 | `quiz[1].widget.options.c` | wrong option: 1.59 | correct | A options |
| l9 | `quiz[1].widget.options.c.why` | You used $\sqrt{252}$, the daily factor, on weekly data. | correct | A options |
| l9 | `quiz[1].widget.options.d` | wrong option: 0.1 | correct | A options |
| l9 | `quiz[1].widget.options.d.why` | That is still per week. | correct | A options |
| l9 | `quiz[1].feedback.correct` | $0.1 \times \sqrt{52} = 0.72$. | correct | A options |
| l9 | `quiz[1].feedback.generic` | Not quite right. Use the square root of the weeks in a year. | correct | A options |
| l9 | `quiz[1].explain.text` | Fifty-two weeks a year gives a factor of $\sqrt{52} = 7.21$, so 0.1 becomes 0.72. | correct | A options |
| l9 | `quiz[2].prose` | A rule never trades, so every daily return is exactly 0. | correct | convention (fin-ml sharpe returns 0.0, pointer checked) |
| l9 | `quiz[2].widget.options.a` | KEY: `0.0` | correct | convention (fin-ml sharpe returns 0.0, pointer checked) |
| l9 | `quiz[2].widget.options.b` | wrong option: It should raise `ZeroDivisionError` | correct | convention (fin-ml sharpe returns 0.0, pointer checked) |
| l9 | `quiz[2].widget.options.b.why` | A rule that never trades is a normal input. A crash would stop a whole parameter sweep. | correct | convention (fin-ml sharpe returns 0.0, pointer checked) |
| l9 | `quiz[2].widget.options.c` | wrong option: `nan` | correct | convention (fin-ml sharpe returns 0.0, pointer checked) |
| l9 | `quiz[2].widget.options.c.why` | NaN spreads through every later sum and sort. A flat rule earned nothing per unit of risk: 0. | correct | convention (fin-ml sharpe returns 0.0, pointer checked) |
| l9 | `quiz[2].widget.options.d` | wrong option: `math.inf` | correct | convention (fin-ml sharpe returns 0.0, pointer checked) |
| l9 | `quiz[2].widget.options.d.why` | Infinite return per unit of risk would rank it first. It earned nothing. | correct | convention (fin-ml sharpe returns 0.0, pointer checked) |
| l9 | `quiz[2].feedback.correct` | 0.0: no return and no risk. | correct | convention (fin-ml sharpe returns 0.0, pointer checked) |
| l9 | `quiz[2].feedback.generic` | Not quite right. What did the rule earn? | correct | convention (fin-ml sharpe returns 0.0, pointer checked) |
| l9 | `quiz[2].explain.text` | With no spread the ratio is 0/0. The course's convention, shared with fin-ml, returns 0.0 so a flat rule ra... | correct | convention (fin-ml sharpe returns 0.0, pointer checked) |
| l9 | `quiz[3].prose` | A backtest on two years of daily data shows an annualised Sharpe of 0.8. | correct | C: 1/sqrt(2) = 0.71 |
| l9 | `quiz[3].widget.options.a` | KEY: The standard error is about 0.71, so it is not clearly above 0. | correct | C: 1/sqrt(2) = 0.71 |
| l9 | `quiz[3].widget.options.b` | wrong option: It is 0.8 standard errors from zero, since the error is 1. | correct | C: 1/sqrt(2) = 0.71 |
| l9 | `quiz[3].widget.options.b.why` | One year gives an error near 1. Two years give $1/\sqrt{2} = 0.71$. | correct | C: 1/sqrt(2) = 0.71 |
| l9 | `quiz[3].widget.options.c` | wrong option: Two years is 504 returns, so the error is tiny. | correct | C: 1/sqrt(2) = 0.71 |
| l9 | `quiz[3].widget.options.c.why` | The error shrinks with the square root of years, not of days: $1/\sqrt{2}$. | correct | C: 1/sqrt(2) = 0.71 |
| l9 | `quiz[3].widget.options.d` | wrong option: It is significant because it is above 0.5. | correct | C: 1/sqrt(2) = 0.71 |
| l9 | `quiz[3].widget.options.d.why` | Significance compares the Sharpe with its error, not with a fixed number. | correct | C: 1/sqrt(2) = 0.71 |
| l9 | `quiz[3].feedback.correct` | 0.8 is about 1.1 errors from zero. | correct | C: 1/sqrt(2) = 0.71 |
| l9 | `quiz[3].feedback.generic` | Not quite right. Compute $1/\sqrt{2}$ and compare. | correct | C: 1/sqrt(2) = 0.71 |
| l9 | `quiz[3].explain.text` | The error is about $1/\sqrt{2} = 0.71$ in annual units. A Sharpe of 0.8 sits only 1.1 errors above 0, short... | correct | C: 1/sqrt(2) = 0.71 |
| l9 | `summary.ideas[0]` | The Sharpe ratio is the mean excess return over its sample sd; this course takes the risk-free rate as 0. I... | correct | restates s1 to s8 |
| l9 | `summary.ideas[1]` | Annualise by $\sqrt{\text{periods a year}}$: the mean grows with time, the sd with its square root. | correct | restates s1 to s8 |
| l9 | `summary.ideas[2]` | Its standard error is about $1/\sqrt{\text{years}}$, so one year cannot tell a Sharpe of 1 from 0. | correct | restates s1 to s8 |
| l9 | `summary.formula` | SR = \sqrt{252}\,\dfrac{\bar r}{s_r}, \qquad SE(SR) \approx \sqrt{\dfrac{1 + SR_d^2/2}{T}}\,\sqrt{252} / Us... | correct | restates s1 to s8 |
| l9 | `summary.trap` | Multiplying a daily Sharpe by 252 instead of $\sqrt{252}$ turns 0.05 into 12.6. | correct | restates s1 to s8 |
| l10 | `screens[0].prose` | Rule A's equity from the last lesson: 1-day momentum on `make_bars()`, net of costs, from £1m. Investors re... | correct | C: £1,397k to £1,074k is -23.1% |
| l10 | `screens[0].widget.answer` | key ['m4', 'm5'] | correct | C: £1,397k to £1,074k is -23.1% |
| l10 | `screens[0].widget.wrong.range` | slip set ['m1', 'm4'] | correct | C: £1,397k to £1,074k is -23.1% |
| l10 | `screens[0].widget.wrong.second` | slip set ['m2', 'm3'] | correct | C: £1,397k to £1,074k is -23.1% |
| l10 | `screens[0].hints[0]` | A fall starts at a high and ends at a later low. | correct | C: £1,397k to £1,074k is -23.1% |
| l10 | `screens[0].hints[1]` | Look after the highest point of the curve. | correct | C: £1,397k to £1,074k is -23.1% |
| l10 | `screens[0].hints[2]` | From July 2022's high to August 2023's low. | correct | C: £1,397k to £1,074k is -23.1% |
| l10 | `screens[0].feedback.correct` | July 2022 to August 2023: the worst fall from a high. | correct | C: £1,397k to £1,074k is -23.1% |
| l10 | `screens[0].feedback.generic` | Not quite right. Pick a high, then the lowest point after it. | correct | C: £1,397k to £1,074k is -23.1% |
| l10 | `screens[0].feedback.byKey.range` | Those are the lowest and highest points overall, but the low came first. From November 2019 to July 2022 th... | correct | C: £1,397k to £1,074k is -23.1% |
| l10 | `screens[0].feedback.byKey.second` | February to April 2020 is a fall of 15%. A later one is deeper. | correct | C: £1,397k to £1,074k is -23.1% |
| l10 | `screens[0].feedback.byKey.m0` | The start is a high only until the curve rises above it. | correct | C: £1,397k to £1,074k is -23.1% |
| l10 | `screens[0].explain.text` | From £1,397k in July 2022 the equity fell to £1,074k in August 2023, a fall of 23.1%. Every other fall from... | correct | C: £1,397k to £1,074k is -23.1% |
| l10 | `screens[1].prose` | Slide today along the curve. The dashed line is the **running peak**: the highest equity so far. The captio... | correct | A; drawdown from the running peak (López de Prado, AFML ch. 14.5) |
| l10 | `screens[1].canvas.caption` | {{params.dates[now.i]}}: equity £{{fixed(v[now.i], 1)}}k, running peak £{{fixed(pk, 1)}}k, drawdown {{fixed... | correct | A; drawdown from the running peak (López de Prado, AFML ch. 14.5) |
| l10 | `screens[1].widget.answer` | key -0.2311 (tol 0.006) | correct | A; drawdown from the running peak (López de Prado, AFML ch. 14.5); key recomputed |
| l10 | `screens[1].widget.accept` | −23.1%, within 0.6 points | correct | A; drawdown from the running peak (López de Prado, AFML ch. 14.5) |
| l10 | `screens[1].widget.wrong.positive` | slip positive = 0.2311 (tol 0.006) | correct | A; drawdown from the running peak (López de Prado, AFML ch. 14.5); slip recomputed from its named mistake; window clear of the key (B) |
| l10 | `screens[1].widget.wrong.range` | slip range = -0.3731 (tol 0.006) | correct | A; drawdown from the running peak (López de Prado, AFML ch. 14.5); slip recomputed from its named mistake; window clear of the key (B) |
| l10 | `screens[1].widget.wrong.early` | slip early = -0.1503 (tol 0.006) | correct | A; drawdown from the running peak (López de Prado, AFML ch. 14.5); slip recomputed from its named mistake; window clear of the key (B) |
| l10 | `screens[1].hints[0]` | The running peak only moves up. Where is the gap below it widest? | correct | A; drawdown from the running peak (López de Prado, AFML ch. 14.5) |
| l10 | `screens[1].hints[1]` | Try August 2023. | correct | A; drawdown from the running peak (López de Prado, AFML ch. 14.5) |
| l10 | `screens[1].hints[2]` | Slide to 28 August 2023 and read the caption. | correct | A; drawdown from the running peak (López de Prado, AFML ch. 14.5) |
| l10 | `screens[1].feedback.correct` | −23.1%: the **maximum drawdown**. | correct | A; drawdown from the running peak (López de Prado, AFML ch. 14.5) |
| l10 | `screens[1].feedback.generic` | Not quite right. Find the day where the caption's drawdown is most negative. | correct | A; drawdown from the running peak (López de Prado, AFML ch. 14.5) |
| l10 | `screens[1].feedback.byKey.positive` | Right size, wrong sign. The course writes drawdowns as negative fractions: −0.231. | correct | A; drawdown from the running peak (López de Prado, AFML ch. 14.5) |
| l10 | `screens[1].feedback.byKey.range` | That compares the overall low with the overall high. The low came before the high. | correct | A; drawdown from the running peak (López de Prado, AFML ch. 14.5) |
| l10 | `screens[1].feedback.byKey.early` | That is the April 2020 fall. A deeper one comes later. | correct | A; drawdown from the running peak (López de Prado, AFML ch. 14.5) |
| l10 | `screens[1].explain.text` | The **drawdown** each day is equity over the running peak, minus 1: 0 at a new high, negative below it. Its... | correct | A; drawdown from the running peak (López de Prado, AFML ch. 14.5) |
| l10 | `screens[2].prose` | The sample ends on 31 October 2023 with rule A at £1,160,461. It never got back to its July 2022 peak of £1... | correct | A; C: 346 bars |
| l10 | `screens[2].widget.answer` | key -0.1694 (tol 0.002) | correct | A; C: 346 bars; key recomputed |
| l10 | `screens[2].widget.accept` | −16.9% ($1{,}160{,}461 / 1{,}397{,}068 - 1$) | correct | A; C: 346 bars |
| l10 | `screens[2].widget.wrong.zero` | slip zero = 0 (tol 0.001) | correct | A; C: 346 bars; slip recomputed from its named mistake; window clear of the key (B) |
| l10 | `screens[2].widget.wrong.gain` | slip gain = 0.1605 (tol 0.003) | correct | A; C: 346 bars; slip recomputed from its named mistake; window clear of the key (B) |
| l10 | `screens[2].widget.wrong.sign` | slip sign = 0.1694 (tol 0.003) | correct | A; C: 346 bars; slip recomputed from its named mistake; window clear of the key (B) |
| l10 | `screens[2].hints[0]` | Compare the last value with the running peak, not with the start. | correct | A; C: 346 bars |
| l10 | `screens[2].hints[1]` | The peak is the dashed line. | correct | A; C: 346 bars |
| l10 | `screens[2].hints[2]` | $1{,}160{,}461 / 1{,}397{,}068 - 1$. | correct | A; C: 346 bars |
| l10 | `screens[2].feedback.correct` | −16.9%: still under water at the end. | correct | A; C: 346 bars |
| l10 | `screens[2].feedback.generic` | Not quite right. Divide the last equity by the July 2022 peak and subtract 1. | correct | A; C: 346 bars |
| l10 | `screens[2].feedback.byKey.zero` | A drawdown that has not recovered still counts. Rule A ends 16.9% below its peak. | correct | A; C: 346 bars |
| l10 | `screens[2].feedback.byKey.gain` | That is the gain since the start. Drawdown compares with the peak. | correct | A; C: 346 bars |
| l10 | `screens[2].feedback.byKey.sign` | The final £1,160,461 is below the £1,397,068 peak, so the ratio less 1 is negative. A positive 16.94% books... | correct | A; C: 346 bars |
| l10 | `screens[2].explain.text` | $1{,}160{,}461 / 1{,}397{,}068 - 1 = -0.169$. A fall that has not recovered by the end still counts in the ... | correct | A; C: 346 bars |
| l10 | `screens[3].prose` | Two curves from £100 built from the **same ten daily returns**: five days of +3% and five of −2%. Same mean... | correct | A: 0.98^5 - 1; D5 |
| l10 | `screens[3].widget.answer` | key -0.0961 (tol 0.0015) | correct | A: 0.98^5 - 1; D5; key recomputed |
| l10 | `screens[3].widget.accept` | −9.6% ($0.98^5 - 1$) | correct | A: 0.98^5 - 1; D5 |
| l10 | `screens[3].widget.wrong.x` | slip x = -0.02 (tol 0.001) | correct | A: 0.98^5 - 1; D5; slip recomputed from its named mistake; window clear of the key (B) |
| l10 | `screens[3].widget.wrong.sum` | slip sum = -0.1 (tol 0.001) | correct | A: 0.98^5 - 1; D5; slip recomputed from its named mistake; window clear of the key (B) |
| l10 | `screens[3].widget.wrong.sign` | slip sign = 0.0961 (tol 0.001) | correct | A: 0.98^5 - 1; D5; slip recomputed from its named mistake; window clear of the key (B) |
| l10 | `screens[3].hints[0]` | Where is Y's peak? | correct | A: 0.98^5 - 1; D5 |
| l10 | `screens[3].hints[1]` | After the fifth gain. | correct | A: 0.98^5 - 1; D5 |
| l10 | `screens[3].hints[2]` | Five falls of 2% compound: $0.98^5 - 1$. | correct | A: 0.98^5 - 1; D5 |
| l10 | `screens[3].feedback.correct` | −9.6% for Y against −2.0% for X, with the same Sharpe. | correct | A: 0.98^5 - 1; D5 |
| l10 | `screens[3].feedback.generic` | Not quite right. Y peaks after five gains, then falls five times by 2%. | correct | A: 0.98^5 - 1; D5 |
| l10 | `screens[3].feedback.byKey.x` | That is X's drawdown: one 2% fall at a time. Y's losses run together. | correct | A: 0.98^5 - 1; D5 |
| l10 | `screens[3].feedback.byKey.sum` | You added five 2% falls. They compound: $0.98^5 = 0.904$. | correct | A: 0.98^5 - 1; D5 |
| l10 | `screens[3].feedback.byKey.sign` | 0.98⁵ − 1 is below zero, because five losing days in a row take value off the peak. A positive 9.6% books t... | correct | A: 0.98^5 - 1; D5 |
| l10 | `screens[3].explain.text` | Y peaks at £115.93, then falls to £104.79: $0.98^5 - 1 = -9.6\%$. X never falls more than 2%. The Sharpe ra... | correct | A: 0.98^5 - 1; D5 |
| l10 | `screens[4].prose` | The **Calmar ratio** is yearly growth per unit of worst fall: $\text{CAGR} / /\text{max drawdown}/$. CAGR i... | correct | A table; Calmar (Young 1991, 36 months); C: 30% and 8.8 years (fix-pass) |
| l10 | `screens[4].canvas.rows` | table: First equity £1,000,000; Last equity £1,160,461; Daily returns $n$ 1,259; Maximum drawdown −23.11% | correct | A table; Calmar (Young 1991, 36 months); C: 30% and 8.8 years (fix-pass) |
| l10 | `screens[4].widget.rows` | keys [0.0302, 0.1308] | correct | A table; Calmar (Young 1991, 36 months); C: 30% and 8.8 years (fix-pass); cells recomputed |
| l10 | `screens[4].hints[0]` | The power $252/1259 = 0.2002$ turns five years of growth into one. | correct | A table; Calmar (Young 1991, 36 months); C: 30% and 8.8 years (fix-pass) |
| l10 | `screens[4].hints[1]` | Use the last two rows. | correct | A table; Calmar (Young 1991, 36 months); C: 30% and 8.8 years (fix-pass) |
| l10 | `screens[4].hints[2]` | $1.160461^{0.2002} - 1 = 0.0302$; then $0.0302/0.2311$. | correct | A table; Calmar (Young 1991, 36 months); C: 30% and 8.8 years (fix-pass) |
| l10 | `screens[4].feedback.correct` | CAGR 3.0% a year, Calmar 0.13. | correct | A table; Calmar (Young 1991, 36 months); C: 30% and 8.8 years (fix-pass) |
| l10 | `screens[4].feedback.generic` | Not quite right. Raise the growth factor to the power $252/1259$, subtract 1, then divide by 0.2311. | correct | A table; Calmar (Young 1991, 36 months); C: 30% and 8.8 years (fix-pass) |
| l10 | `screens[4].explain.text` | $1.160461^{252/1259} - 1 = 0.0302$, and $0.0302 / 0.2311 = 0.131$. Rule A grows 3% a year and once fell 23%... | correct | A table; Calmar (Young 1991, 36 months); C: 30% and 8.8 years (fix-pass) |
| l10 | `screens[5].prose` | A colleague computes rule A's maximum drawdown as `equity.min() / equity.max() - 1` and reports −37.3%: the... | correct | C: -37.3%, 59.5%, low before high |
| l10 | `screens[5].widget.options.order` | KEY: The lowest point came before the highest, so nobody lost that much from a peak. | correct | C: -37.3%, 59.5%, low before high |
| l10 | `screens[5].widget.options.nothing` | wrong option: Nothing: the biggest gap between high and low is the drawdown. | correct | C: -37.3%, 59.5%, low before high |
| l10 | `screens[5].widget.options.nothing.why` | You compared two points in the wrong order. A drawdown is a fall from an earlier peak to a later low. | correct | C: -37.3%, 59.5%, low before high |
| l10 | `screens[5].widget.options.divide` | wrong option: It should divide by the minimum, giving 59.5%. | correct | C: -37.3%, 59.5%, low before high |
| l10 | `screens[5].widget.options.divide.why` | Dividing by the low measures the rise back, not the fall. The issue is order, not the denominator. | correct | C: -37.3%, 59.5%, low before high |
| l10 | `screens[5].widget.options.sign` | wrong option: It should be +37.3%. | correct | C: -37.3%, 59.5%, low before high |
| l10 | `screens[5].widget.options.sign.why` | The sign is a convention. The number itself is wrong because the low came first. | correct | C: -37.3%, 59.5%, low before high |
| l10 | `screens[5].hints[0]` | Which comes first in time, the lowest or the highest point? | correct | C: -37.3%, 59.5%, low before high |
| l10 | `screens[5].hints[1]` | Compare the two markers' dates. | correct | C: -37.3%, 59.5%, low before high |
| l10 | `screens[5].hints[2]` | A fall must start at a high and end later. | correct | C: -37.3%, 59.5%, low before high |
| l10 | `screens[5].feedback.correct` | The low of November 2019 came before the high of July 2022. The real worst fall is −23.1%. | correct | C: -37.3%, 59.5%, low before high |
| l10 | `screens[5].feedback.generic` | Not quite right. Look at the order of the two points. | correct | C: -37.3%, 59.5%, low before high |
| l10 | `screens[5].feedback.byKey.nothing` | That is the trap. Min over max ignores time, so a rise can be reported as a fall. | correct | C: -37.3%, 59.5%, low before high |
| l10 | `screens[5].explain.text` | From November 2019 to July 2022 the equity rose 60%. Min over max ignores that order. The running peak, `cu... | correct | C: -37.3%, 59.5%, low before high |
| l10 | `screens[6].prose` | Edge case. A rule's equity only rises: £100, £101, £103, £106, £108. Its maximum drawdown is 0, so the Calm... | correct | convention stated; positive over zero is unbounded |
| l10 | `screens[6].widget.options.inf` | KEY: `math.inf`, and the report says why | correct | convention stated; positive over zero is unbounded |
| l10 | `screens[6].widget.options.zero` | wrong option: `0.0` | correct | convention stated; positive over zero is unbounded |
| l10 | `screens[6].widget.options.zero.why` | Zero would rank it with a rule that earns nothing. It earned 8% with no fall at all. | correct | convention stated; positive over zero is unbounded |
| l10 | `screens[6].widget.options.raise` | wrong option: Raise `ZeroDivisionError` | correct | convention stated; positive over zero is unbounded |
| l10 | `screens[6].widget.options.raise.why` | A crash would stop a whole parameter sweep on a perfectly good input. | correct | convention stated; positive over zero is unbounded |
| l10 | `screens[6].widget.options.cagr` | wrong option: The CAGR itself | correct | convention stated; positive over zero is unbounded |
| l10 | `screens[6].widget.options.cagr.why` | That divides by 1, as if the curve had fallen 100%. It has not fallen at all. | correct | convention stated; positive over zero is unbounded |
| l10 | `screens[6].hints[0]` | Growth over no fall: how big is that ratio? | correct | convention stated; positive over zero is unbounded |
| l10 | `screens[6].hints[1]` | The curve never dips. | correct | convention stated; positive over zero is unbounded |
| l10 | `screens[6].hints[2]` | Positive over zero is unbounded. | correct | convention stated; positive over zero is unbounded |
| l10 | `screens[6].feedback.correct` | Unbounded, and labelled as such. | correct | convention stated; positive over zero is unbounded |
| l10 | `screens[6].feedback.generic` | Not quite right. A positive CAGR divided by a fall of 0 has no upper limit. | correct | convention stated; positive over zero is unbounded |
| l10 | `screens[6].explain.text` | A positive CAGR over a zero drawdown is unbounded, so we return `math.inf` and say so in the note. Five day... | correct | convention stated; positive over zero is unbounded |
| l10 | `screens[7].prose` | What you measured, as formulas. With $M_t = \max_{s \le t} E_s$, the running peak: $$D_t = \frac{E_t}{M_t} ... | correct | pandas documentation: cummax looks back only |
| l10 | `screens[7].widget.options.cummax` | KEY: `equity.cummax()` | correct | pandas documentation: cummax looks back only |
| l10 | `screens[7].widget.options.max` | wrong option: `equity.max()` | correct | pandas documentation: cummax looks back only |
| l10 | `screens[7].widget.options.max.why` | That is one number, the highest value of the whole series. On day 10 it reads a peak from the future. | correct | pandas documentation: cummax looks back only |
| l10 | `screens[7].widget.options.rolling` | wrong option: `equity.rolling(252).max()` | correct | pandas documentation: cummax looks back only |
| l10 | `screens[7].widget.options.rolling.why` | That forgets a peak after a year, so an old high stops counting while you are still below it. | correct | pandas documentation: cummax looks back only |
| l10 | `screens[7].widget.options.cummin` | wrong option: `equity.cummin()` | correct | pandas documentation: cummax looks back only |
| l10 | `screens[7].widget.options.cummin.why` | That is the running low. A drawdown is measured from the high. | correct | pandas documentation: cummax looks back only |
| l10 | `screens[7].feedback.correct` | `cummax` is the highest value up to each day. | correct | pandas documentation: cummax looks back only |
| l10 | `screens[7].feedback.generic` | Not quite right. You need the highest value so far, on each day. | correct | pandas documentation: cummax looks back only |
| l10 | `screens[7].explain.text` | `cummax` looks only backwards, as an event loop would. `equity.max()` is the full-sample peak: look-ahead h... | correct | pandas documentation: cummax looks back only |
| l10 | `screens[8].prose` | `drawdown(equity)` returns a Series the same length as `equity` (a list or a Series, index kept): 0 at a ne... | correct | C: -0.2311 and -0.1694; grade-all |
| l10 | `screens[8].canvas.lines` | >>> list(drawdown([100, 120, 90, 110, 130]).round(4)) / [0.0, 0.0, -0.25, -0.0833, 0.0] / >>> max_drawdown(... | correct | C: -0.2311 and -0.1694; grade-all |
| l10 | `screens[8].widget.solution` | solution: return float(drawdown(equity).min()) | correct | C: -0.2311 and -0.1694; grade-all; solution passes, starter fails (grade-all --code; l8 under my runs) |
| l10 | `screens[8].widget.tests` | 9 hidden tests, e.g. [round(x, 6) for x in drawdown([100, 120, 90, 110, 130])] -> [0.0, 0.0, -0.25, -0.0833... | correct | C: -0.2311 and -0.1694; grade-all |
| l10 | `screens[8].widget.how` | Check runs 9 hidden tests: hand curves (rising, one value, starting at the peak), the sign, the index kept,... | correct | C: -0.2311 and -0.1694; grade-all |
| l10 | `screens[8].hints[0]` | Divide by the running peak and subtract 1. | correct | C: -0.2311 and -0.1694; grade-all |
| l10 | `screens[8].hints[1]` | `e.cummax()` is the running peak. | correct | C: -0.2311 and -0.1694; grade-all |
| l10 | `screens[8].hints[2]` | `return e / e.cummax() - 1`, and `float(drawdown(equity).min())`. | correct | C: -0.2311 and -0.1694; grade-all |
| l10 | `screens[8].feedback.correct` | Rule A: −0.2311 at worst, −0.1694 on the last day. | correct | C: -0.2311 and -0.1694; grade-all |
| l10 | `screens[8].feedback.generic` | Not quite right. Check the sign and that you used the running peak, not `max()`. | correct | C: -0.2311 and -0.1694; grade-all |
| l10 | `screens[8].explain.text` | `e / e.cummax() - 1` is the whole function. A positive drawdown here and a negative one elsewhere would mak... | correct | C: -0.2311 and -0.1694; grade-all |
| l10 | `screens[9].prose` | `cagr(equity, periods=252)` uses $n$ = number of returns, one fewer than the values. `calmar(equity, period... | correct | C: 0.0302, 0.1308, 4.9%; grade-all |
| l10 | `screens[9].canvas.lines` | >>> cagr([100, 110], periods=1) / 0.10000000000000009 / >>> calmar([100, 101, 103, 106]) / inf | correct | C: 0.0302, 0.1308, 4.9%; grade-all |
| l10 | `screens[9].widget.solution` | solution: return cagr(equity, periods) / abs(mdd) | correct | C: 0.0302, 0.1308, 4.9%; grade-all; solution passes, starter fails (grade-all --code; l8 under my runs) |
| l10 | `screens[9].widget.tests` | 8 hidden tests, e.g. round(cagr([100, 110], periods=1), 6) -> 0.1 | correct | C: 0.0302, 0.1308, 4.9%; grade-all |
| l10 | `screens[9].widget.how` | Check runs 8 hidden tests: hand curves with `periods=1` (each value a year), a curve of length 2, a rising ... | correct | C: 0.0302, 0.1308, 4.9%; grade-all |
| l10 | `screens[9].hints[0]` | Four values make three returns. | correct | C: 0.0302, 0.1308, 4.9%; grade-all |
| l10 | `screens[9].hints[1]` | `n = len(e) - 1`. | correct | C: 0.0302, 0.1308, 4.9%; grade-all |
| l10 | `screens[9].hints[2]` | `(e[-1] / e[0]) ** (periods / n) - 1`; Calmar is that over `abs(mdd)`, or `math.inf` when `mdd == 0`. | correct | C: 0.0302, 0.1308, 4.9%; grade-all |
| l10 | `screens[9].feedback.correct` | Rule A: CAGR 0.0302, Calmar 0.1308. | correct | C: 0.0302, 0.1308, 4.9%; grade-all |
| l10 | `screens[9].feedback.generic` | Not quite right. Is your $n$ the number of returns or the number of values? | correct | C: 0.0302, 0.1308, 4.9%; grade-all |
| l10 | `screens[9].explain.text` | With $n$ = values instead of returns, the sample looks one period longer: `cagr([100, 110], periods=1)` wou... | correct | C: 0.0302, 0.1308, 4.9%; grade-all |
| l10 | `screens[10].prose` | Depth is one half of the pain; length is the other. `longest_underwater(equity)` returns the most bars in a... | correct | C: 346 bars, about 16 months; grade-all |
| l10 | `screens[10].canvas.lines` | >>> longest_underwater([100, 90, 95, 101, 99, 98, 97, 102]) / 3 / >>> longest_underwater([100, 101, 103, 10... | correct | C: 346 bars, about 16 months; grade-all |
| l10 | `screens[10].widget.solution` | solution: return best | correct | C: 346 bars, about 16 months; grade-all; solution passes, starter fails (grade-all --code; l8 under my runs) |
| l10 | `screens[10].widget.tests` | 7 hidden tests, e.g. longest_underwater([100, 90, 95, 101, 99, 98, 97, 102]) -> 3 | correct | C: 346 bars, about 16 months; grade-all |
| l10 | `screens[10].widget.how` | Check runs 7 hidden tests: hand curves (two spells, none, one still open, a return exactly to the peak, a s... | correct | C: 346 bars, about 16 months; grade-all |
| l10 | `screens[10].hints[0]` | Keep the peak so far and the length of the current spell. | correct | C: 346 bars, about 16 months; grade-all |
| l10 | `screens[10].hints[1]` | `x >= peak` ends a spell. | correct | C: 346 bars, about 16 months; grade-all |
| l10 | `screens[10].hints[2]` | On a new high reset `run` to 0; otherwise add 1 and keep the largest `run`. | correct | C: 346 bars, about 16 months; grade-all |
| l10 | `screens[10].feedback.correct` | Rule A has been under its July 2022 peak for 346 bars, still open at the end. | correct | C: 346 bars, about 16 months; grade-all |
| l10 | `screens[10].feedback.generic` | Not quite right. Check the test where the curve returns exactly to its peak. | correct | C: 346 bars, about 16 months; grade-all |
| l10 | `screens[10].explain.text` | One pass with the peak and a counter is enough. Rule A's 346 bars are about 16 months: an investor would ha... | correct | C: 346 bars, about 16 months; grade-all |
| l10 | `screens[11].prose` | An allocator will cut any manager whose live drawdown reaches −15%. A manager shows a five-year daily backt... | correct | D6 Monte Carlo: half fall further, 20% to 27% reach -15%; MDD grows with length (Magdon-Ismail et al. 2004) |
| l10 | `screens[11].widget.options.sample` | KEY: It is the worst of one five-year path; the next five years can easily fall further. | correct | D6 Monte Carlo: half fall further, 20% to 27% reach -15%; MDD grows with length (Magdon-Ismail et al. 2004) |
| l10 | `screens[11].widget.options.bound` | wrong option: It is the worst the strategy can do, so the −15% rule is safe. | correct | D6 Monte Carlo: half fall further, 20% to 27% reach -15%; MDD grows with length (Magdon-Ismail et al. 2004) |
| l10 | `screens[11].widget.options.bound.why` | A maximum drawdown is a sample maximum. A different five years would give a different worst, often deeper. | correct | D6 Monte Carlo: half fall further, 20% to 27% reach -15%; MDD grows with length (Magdon-Ismail et al. 2004) |
| l10 | `screens[11].widget.options.average` | wrong option: It is the typical fall, so falls of −15% are rare. | correct | D6 Monte Carlo: half fall further, 20% to 27% reach -15%; MDD grows with length (Magdon-Ismail et al. 2004) |
| l10 | `screens[11].widget.options.average.why` | The maximum is the extreme of one path, not the typical fall. | correct | D6 Monte Carlo: half fall further, 20% to 27% reach -15%; MDD grows with length (Magdon-Ismail et al. 2004) |
| l10 | `screens[11].widget.options.shrinks` | wrong option: Longer live trading will make drawdowns smaller. | correct | D6 Monte Carlo: half fall further, 20% to 27% reach -15%; MDD grows with length (Magdon-Ismail et al. 2004) |
| l10 | `screens[11].widget.options.shrinks.why` | The longer you run, the more chances for a deep fall. Maximum drawdown grows with the length of the sample. | correct | D6 Monte Carlo: half fall further, 20% to 27% reach -15%; MDD grows with length (Magdon-Ismail et al. 2004) |
| l10 | `screens[11].hints[0]` | Is −12% a law of the strategy or a result of one history? | correct | D6 Monte Carlo: half fall further, 20% to 27% reach -15%; MDD grows with length (Magdon-Ismail et al. 2004) |
| l10 | `screens[11].hints[1]` | The cut sits only 3 points below the backtest. | correct | D6 Monte Carlo: half fall further, 20% to 27% reach -15%; MDD grows with length (Magdon-Ismail et al. 2004) |
| l10 | `screens[11].hints[2]` | The worst of one path is one draw; the next path has its own worst. | correct | D6 Monte Carlo: half fall further, 20% to 27% reach -15%; MDD grows with length (Magdon-Ismail et al. 2004) |
| l10 | `screens[11].feedback.correct` | A maximum drawdown is one sample's extreme. | correct | D6 Monte Carlo: half fall further, 20% to 27% reach -15%; MDD grows with length (Magdon-Ismail et al. 2004) |
| l10 | `screens[11].feedback.generic` | Not quite right. Think of the backtest as one of many possible five-year paths. | correct | D6 Monte Carlo: half fall further, 20% to 27% reach -15%; MDD grows with length (Magdon-Ismail et al. 2004) |
| l10 | `screens[11].explain.text` | The backtest's −12% is the worst of one path; another five years would give a different worst. If −12% is t... | correct | D6 Monte Carlo: half fall further, 20% to 27% reach -15%; MDD grows with length (Magdon-Ismail et al. 2004) |
| l10 | `quiz[0].prose` | Equity goes £200k, £250k, £200k, £300k, £240k. | correct | A |
| l10 | `quiz[0].widget.answer` | key -0.2 (tol 0.001) | correct | A; key recomputed |
| l10 | `quiz[0].widget.accept` | −20% (both falls are 20%) | correct | A |
| l10 | `quiz[0].widget.wrong.range` | slip range = -0.3333 (tol 0.002) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| l10 | `quiz[0].widget.wrong.pos` | slip pos = 0.2 (tol 0.001) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| l10 | `quiz[0].feedback.correct` | Both falls are −20%: 250 to 200 and 300 to 240. | correct | A |
| l10 | `quiz[0].feedback.generic` | Not quite right. Measure each fall from the high before it. | correct | A |
| l10 | `quiz[0].feedback.byKey.range` | You compared the lowest with the highest. The £200k low came before the £300k high. | correct | A |
| l10 | `quiz[0].feedback.byKey.pos` | Right size; the course writes drawdowns as negative. | correct | A |
| l10 | `quiz[0].explain.text` | $200/250 - 1 = -0.2$ and $240/300 - 1 = -0.2$. The £200k values are not falls from £300k: they came first. | correct | A |
| l10 | `quiz[1].prose` | A strategy grows 8% a year compounded and its maximum drawdown is −20%. | correct | A option |
| l10 | `quiz[1].widget.options.a` | KEY: 0.4 | correct | A option |
| l10 | `quiz[1].widget.options.b` | wrong option: −0.4 | correct | A option |
| l10 | `quiz[1].widget.options.b.why` | Calmar divides by the size of the drawdown, so a gaining strategy has a positive Calmar. | correct | A option |
| l10 | `quiz[1].widget.options.c` | wrong option: 2.5 | correct | A option |
| l10 | `quiz[1].widget.options.c.why` | That is drawdown over growth, upside down. | correct | A option |
| l10 | `quiz[1].widget.options.d` | wrong option: 1.6 | correct | A option |
| l10 | `quiz[1].widget.options.d.why` | You multiplied. Calmar divides growth by the fall. | correct | A option |
| l10 | `quiz[1].feedback.correct` | $0.08/0.20 = 0.4$. | correct | A option |
| l10 | `quiz[1].feedback.generic` | Not quite right. CAGR over the absolute drawdown. | correct | A option |
| l10 | `quiz[1].explain.text` | $0.08 / /-0.20/ = 0.4$: each year's growth is 0.4 of the worst fall. | correct | A option |
| l10 | `quiz[2].prose` | Edge case: equity goes £100, £95, £97, £99 and the sample ends. | correct | restates s10 on a hand curve |
| l10 | `quiz[2].widget.options.a` | KEY: Maximum drawdown −5%, underwater for 3 bars, not recovered. | correct | restates s10 on a hand curve |
| l10 | `quiz[2].widget.options.b` | wrong option: No drawdown: the first value is not a peak. | correct | restates s10 on a hand curve |
| l10 | `quiz[2].widget.options.b.why` | The first value is the running peak until something beats it. | correct | restates s10 on a hand curve |
| l10 | `quiz[2].widget.options.c` | wrong option: Maximum drawdown −1%: it ends at £99. | correct | restates s10 on a hand curve |
| l10 | `quiz[2].widget.options.c.why` | The worst point is £95, not the last one. | correct | restates s10 on a hand curve |
| l10 | `quiz[2].widget.options.d` | wrong option: Underwater for 2 bars, since £99 nearly recovers. | correct | restates s10 on a hand curve |
| l10 | `quiz[2].widget.options.d.why` | Nearly is not back. Every bar below £100 counts. | correct | restates s10 on a hand curve |
| l10 | `quiz[2].feedback.correct` | −5% at £95, and 3 bars below £100. | correct | restates s10 on a hand curve |
| l10 | `quiz[2].feedback.generic` | Not quite right. Treat £100 as the peak. | correct | restates s10 on a hand curve |
| l10 | `quiz[2].explain.text` | The curve starts at its peak, £100. It falls to £95 (−5%) and is still below £100 three bars later. | correct | restates s10 on a hand curve |
| l10 | `quiz[3].prose` | `max_drawdown` returns 0.25 for a 25% fall in one module and −0.25 in another. A filter keeps strategies wi... | correct | evaluates 0.4 > -0.3 |
| l10 | `quiz[3].widget.options.a` | KEY: It keeps it, because 0.4 > −0.3. | correct | evaluates 0.4 > -0.3 |
| l10 | `quiz[3].widget.options.b` | wrong option: It drops it, because 40% is worse than 30%. | correct | evaluates 0.4 > -0.3 |
| l10 | `quiz[3].widget.options.b.why` | That is what you meant. The code compares 0.4 with −0.3 and keeps it. | correct | evaluates 0.4 > -0.3 |
| l10 | `quiz[3].widget.options.c` | wrong option: It raises an error. | correct | evaluates 0.4 > -0.3 |
| l10 | `quiz[3].widget.options.c.why` | Comparing two floats never raises. The mistake is silent. | correct | evaluates 0.4 > -0.3 |
| l10 | `quiz[3].widget.options.d` | wrong option: It drops every strategy. | correct | evaluates 0.4 > -0.3 |
| l10 | `quiz[3].widget.options.d.why` | Positive drawdowns are all above −0.3, so they all pass. | correct | evaluates 0.4 > -0.3 |
| l10 | `quiz[3].feedback.correct` | Silently kept: one sign convention, everywhere. | correct | evaluates 0.4 > -0.3 |
| l10 | `quiz[3].feedback.generic` | Not quite right. Evaluate `0.4 > -0.3`. | correct | evaluates 0.4 > -0.3 |
| l10 | `quiz[3].explain.text` | With the positive convention every strategy passes the filter. Mixed signs fail silently, which is why the ... | correct | evaluates 0.4 > -0.3 |
| l10 | `summary.ideas[0]` | Drawdown is equity over its running peak, minus 1: zero at a new high, negative below it. | correct | restates s1 to s7 |
| l10 | `summary.ideas[1]` | Maximum drawdown is the worst fall from an earlier peak; the Sharpe ratio ignores the order of returns, dra... | correct | restates s1 to s7 |
| l10 | `summary.ideas[2]` | Calmar is CAGR over the size of the maximum drawdown: $\infty$ for a curve that never falls. | correct | restates s1 to s7 |
| l10 | `summary.formula` | D_t = \frac{E_t}{\max_{s \le t} E_s} - 1, \qquad \text{Calmar} = \frac{(E_n/E_0)^{252/n} - 1}{/\min_t D_t/}... | correct | restates s1 to s7 |
| l10 | `summary.trap` | Lowest over highest ignores time: if the low came first, it reports a fall nobody suffered. | correct | restates s1 to s7 |
| l11 | `screens[0].prose` | Two rules have the same gross Sharpe ratio, 1.0, and the same volatility, 15% a year. Rule D changes its wh... | correct | C: 12.6% and 0.63% a year; 0.16 and 0.96 |
| l11 | `screens[0].canvas.rows` | table: D (daily) 1.0 15% 1.00 × book; M (monthly) 1.0 15% 0.05 × book | correct | C: 12.6% and 0.63% a year; 0.16 and 0.96 |
| l11 | `screens[0].widget.options.m` | KEY: Only M | correct | C: 12.6% and 0.63% a year; 0.16 and 0.96 |
| l11 | `screens[0].widget.options.d` | wrong option: Only D | correct | C: 12.6% and 0.63% a year; 0.16 and 0.96 |
| l11 | `screens[0].widget.options.d.why` | D trades twenty times as much, so it pays twenty times the cost on the same gross edge. | correct | C: 12.6% and 0.63% a year; 0.16 and 0.96 |
| l11 | `screens[0].widget.options.both` | wrong option: Both: 5 bp is tiny | correct | C: 12.6% and 0.63% a year; 0.16 and 0.96 |
| l11 | `screens[0].widget.options.both.why` | 5 bp a day on the whole book is 12.6% a year for D, almost its whole 15% of gross return. | correct | C: 12.6% and 0.63% a year; 0.16 and 0.96 |
| l11 | `screens[0].widget.options.neither` | wrong option: Neither | correct | C: 12.6% and 0.63% a year; 0.16 and 0.96 |
| l11 | `screens[0].widget.options.neither.why` | M pays only 0.63% a year in costs, which barely dents a 15% gross return. | correct | C: 12.6% and 0.63% a year; 0.16 and 0.96 |
| l11 | `screens[0].hints[0]` | Yearly cost = traded a day × 252 × 5 bp. | correct | C: 12.6% and 0.63% a year; 0.16 and 0.96 |
| l11 | `screens[0].hints[1]` | Compare the last column. | correct | C: 12.6% and 0.63% a year; 0.16 and 0.96 |
| l11 | `screens[0].hints[2]` | D: $1 \times 252 \times 0.0005 = 12.6\%$ a year. M: 0.63%. Divide each by 15%. | correct | C: 12.6% and 0.63% a year; 0.16 and 0.96 |
| l11 | `screens[0].feedback.correct` | M keeps 0.96; D falls to 0.16. | correct | C: 12.6% and 0.63% a year; 0.16 and 0.96 |
| l11 | `screens[0].feedback.generic` | Not quite right. Work out each rule's yearly cost and take it off a 15% return. | correct | C: 12.6% and 0.63% a year; 0.16 and 0.96 |
| l11 | `screens[0].explain.text` | D pays $1.00 \times 252 \times 5\text{ bp} = 12.6\%$ a year, cutting its Sharpe by $12.6/15 = 0.84$ to 0.16... | correct | C: 12.6% and 0.63% a year; 0.16 and 0.96 |
| l11 | `screens[1].prose` | The vectorised path from l1 on `make_bars()`: momentum with lookbacks 1, 5 and 20, fills at the next open, ... | correct | A; C lines recomputed; printed quotient scanned |
| l11 | `screens[1].canvas.caption` | Lookback 1 at {{fixed(p.x, 2)}} bp: net Sharpe {{fixed(p.y, 3)}} | correct | A; C lines recomputed; printed quotient scanned |
| l11 | `screens[1].canvas.functions` | 0.5658 - 0.16438*x; -0.6596 - 0.06959*x; -0.1601 - 0.03368*x | correct | A; C lines recomputed; printed quotient scanned |
| l11 | `screens[1].widget.answer` | key 3.439 (tol 0.05) | correct | A; C lines recomputed; printed quotient scanned; key recomputed |
| l11 | `screens[1].widget.accept` | 3.4 bp, to one decimal place | correct | A; C lines recomputed; printed quotient scanned |
| l11 | `screens[1].widget.wrong.gross` | slip gross = 3.33 (tol 0.04) | correct | A; C lines recomputed; printed quotient scanned; slip recomputed from its named mistake; window clear of the key (B) |
| l11 | `screens[1].hints[0]` | Drag until the caption's Sharpe changes sign. | correct | A; C lines recomputed; printed quotient scanned |
| l11 | `screens[1].hints[1]` | Watch where the lookback-1 line crosses 0. | correct | A; C lines recomputed; printed quotient scanned |
| l11 | `screens[1].hints[2]` | Between 3 and 4 bp: about 3.4. | correct | A; C lines recomputed; printed quotient scanned |
| l11 | `screens[1].feedback.correct` | About 3.4 bp: the **break-even cost**. | correct | A; C lines recomputed; printed quotient scanned |
| l11 | `screens[1].feedback.generic` | Not quite right. Find where the lookback-1 line crosses the zero line. | correct | A; C lines recomputed; printed quotient scanned |
| l11 | `screens[1].feedback.byKey.gross` | That is the gross edge per day in bp. Divide it by the units traded a day to get the cost that wipes it out. | correct | A; C lines recomputed; printed quotient scanned |
| l11 | `screens[1].explain.text` | Lookback 1 earns 3.33 bp a day gross and trades 0.97 of the book a day, so it breaks even at $3.33/0.97 = 3... | wrong | printed inputs give 3.33/0.97 = 3.433, not 3.44; unrounded 3.3347/0.9698 = 3.4385 (finding 1) |
| l11 | `screens[2].prose` | The slope of each line is set by how much the rule trades: its **turnover**, the mean absolute daily change... | correct | A; turnover definition (Grinold and Kahn, Active Portfolio Management (2000) ch. 16); fin-ml l10 pointer checked |
| l11 | `screens[2].widget.answer` | key 0.6667 (tol 0.002) | correct | A; turnover definition (Grinold and Kahn, Active Portfolio Management (2000) ch. 16); fin-ml l10 pointer checked; key recomputed |
| l11 | `screens[2].widget.accept` | 0.667 ($4/6$) | correct | A; turnover definition (Grinold and Kahn, Active Portfolio Management (2000) ch. 16); fin-ml l10 pointer checked |
| l11 | `screens[2].widget.wrong.flip-one` | slip flip-one = 0.5 (tol 0.002) | correct | A; turnover definition (Grinold and Kahn, Active Portfolio Management (2000) ch. 16); fin-ml l10 pointer checked; slip recomputed from its named mistake; window clear of the key (B) |
| l11 | `screens[2].widget.wrong.n-1` | slip n-1 = 0.8 (tol 0.002) | correct | A; turnover definition (Grinold and Kahn, Active Portfolio Management (2000) ch. 16); fin-ml l10 pointer checked; slip recomputed from its named mistake; window clear of the key (B) |
| l11 | `screens[2].hints[0]` | List $/w_t - w_{t-1}/$ for each day, with $w_0 = 0$ before day 1. | correct | A; turnover definition (Grinold and Kahn, Active Portfolio Management (2000) ch. 16); fin-ml l10 pointer checked |
| l11 | `screens[2].hints[1]` | The flip on day 4 moves the position by 2. | correct | A; turnover definition (Grinold and Kahn, Active Portfolio Management (2000) ch. 16); fin-ml l10 pointer checked |
| l11 | `screens[2].hints[2]` | Changes 0, 1, 0, 2, 0, 1: total 4 over 6 days. | correct | A; turnover definition (Grinold and Kahn, Active Portfolio Management (2000) ch. 16); fin-ml l10 pointer checked |
| l11 | `screens[2].feedback.correct` | 4 units over 6 days: 0.667. | correct | A; turnover definition (Grinold and Kahn, Active Portfolio Management (2000) ch. 16); fin-ml l10 pointer checked |
| l11 | `screens[2].feedback.generic` | Not quite right. Add the absolute changes, the flip counting 2, and divide by 6. | correct | A; turnover definition (Grinold and Kahn, Active Portfolio Management (2000) ch. 16); fin-ml l10 pointer checked |
| l11 | `screens[2].feedback.byKey.flip-one` | You counted the flip from +1 to −1 as one unit. It sells 1 to get flat and 1 more to go short: 2. | correct | A; turnover definition (Grinold and Kahn, Active Portfolio Management (2000) ch. 16); fin-ml l10 pointer checked |
| l11 | `screens[2].feedback.byKey.n-1` | You divided by 5 changes. The course divides by all 6 days, the entry counted from 0. | correct | A; turnover definition (Grinold and Kahn, Active Portfolio Management (2000) ch. 16); fin-ml l10 pointer checked |
| l11 | `screens[2].explain.text` | From 0: +1 on day 2, −2 on day 4, +1 on day 6. That is 4 units traded over 6 days, so 0.667. fin-ml's `turn... | correct | A; turnover definition (Grinold and Kahn, Active Portfolio Management (2000) ch. 16); fin-ml l10 pointer checked |
| l11 | `screens[3].prose` | A long-only book never goes short; it rebalances between levels of exposure. Here it starts flat and holds ... | correct | A |
| l11 | `screens[3].widget.answer` | key 0.18 (tol 0.002) | correct | A; key recomputed |
| l11 | `screens[3].widget.accept` | 0.18 ($0.9/5$) | correct | A |
| l11 | `screens[3].widget.wrong.no-entry` | slip no-entry = 0.08 (tol 0.002) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| l11 | `screens[3].widget.wrong.mean-pos` | slip mean-pos = 0.52 (tol 0.002) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| l11 | `screens[3].hints[0]` | Start from 0 before day 1. | correct | A |
| l11 | `screens[3].hints[1]` | Day 1's entry is 0.5 on its own. | correct | A |
| l11 | `screens[3].hints[2]` | Changes 0.5, 0.1, 0, 0.2, 0.1: total 0.9. | correct | A |
| l11 | `screens[3].feedback.correct` | 0.9 over 5 days: 0.18. | correct | A |
| l11 | `screens[3].feedback.generic` | Not quite right. Add the absolute daily changes, entry included, and divide by 5. | correct | A |
| l11 | `screens[3].feedback.byKey.no-entry` | You left out the entry on day 1. Buying 0.5 of the book costs money too. | correct | A |
| l11 | `screens[3].feedback.byKey.mean-pos` | That is the average position, not the average change. | correct | A |
| l11 | `screens[3].explain.text` | Changes of 0.5, 0.1, 0, 0.2 and 0.1 add to 0.9, so turnover is 0.18 a day. Most of it is the entry; over a ... | correct | A |
| l11 | `screens[4].prose` | Cost drag is the yearly cost of trading: turnover × 252 × cost per unit traded. A rule flips from +1 to −1 ... | correct | A; entry slip 15/8 x 252 x 2.5 bp (fix-pass) |
| l11 | `screens[4].widget.answer` | key 0.126 (tol 0.001) | correct | A; entry slip 15/8 x 252 x 2.5 bp (fix-pass); key recomputed |
| l11 | `screens[4].widget.accept` | 12.6% ($2 \times 252 \times 0.00025$) | correct | A; entry slip 15/8 x 252 x 2.5 bp (fix-pass) |
| l11 | `screens[4].widget.wrong.one` | slip one = 0.063 (tol 0.001) | correct | A; entry slip 15/8 x 252 x 2.5 bp (fix-pass); slip recomputed from its named mistake; window clear of the key (B) |
| l11 | `screens[4].widget.wrong.daily` | slip daily = 0.0005 (tol 0.0001) | correct | A; entry slip 15/8 x 252 x 2.5 bp (fix-pass); slip recomputed from its named mistake; window clear of the key (B) |
| l11 | `screens[4].widget.wrong.entry` | slip entry = 0.1181 (tol 0.0006) | correct | A; entry slip 15/8 x 252 x 2.5 bp (fix-pass); slip recomputed from its named mistake; window clear of the key (B) |
| l11 | `screens[4].hints[0]` | What is the turnover when every day is a flip? | correct | A; entry slip 15/8 x 252 x 2.5 bp (fix-pass) |
| l11 | `screens[4].hints[1]` | Each flip moves the position by 2. | correct | A; entry slip 15/8 x 252 x 2.5 bp (fix-pass) |
| l11 | `screens[4].hints[2]` | $2 \times 252 \times 2.5 / 10{,}000 = 0.126$. | correct | A; entry slip 15/8 x 252 x 2.5 bp (fix-pass) |
| l11 | `screens[4].feedback.correct` | 12.6% a year, at only 2.5 bp a trade. | correct | A; entry slip 15/8 x 252 x 2.5 bp (fix-pass) |
| l11 | `screens[4].feedback.generic` | Not quite right. Turnover is 2 a day; multiply by 252 and by 0.00025. | correct | A; entry slip 15/8 x 252 x 2.5 bp (fix-pass) |
| l11 | `screens[4].feedback.byKey.one` | You counted each flip as one unit. Each moves the position by 2. | correct | A; entry slip 15/8 x 252 x 2.5 bp (fix-pass) |
| l11 | `screens[4].feedback.byKey.daily` | That is one day's cost. Multiply by 252 for the year. | correct | A; entry slip 15/8 x 252 x 2.5 bp (fix-pass) |
| l11 | `screens[4].feedback.byKey.entry` | You counted the entry from 0 over the eight days drawn: 15 units in 8 days. Over a long run every day is a ... | correct | A; entry slip 15/8 x 252 x 2.5 bp (fix-pass) |
| l11 | `screens[4].explain.text` | Turnover is 2 a day, so the drag is $2 \times 252 \times 0.00025 = 0.126$: 12.6% a year. A rule needs a 12.... | correct | A; entry slip 15/8 x 252 x 2.5 bp (fix-pass) |
| l11 | `screens[4].explain.canvas.caption` | Turnover 2 a day: 504 units of the book a year | correct | A; entry slip 15/8 x 252 x 2.5 bp (fix-pass) |
| l11 | `screens[5].prose` | Lookback 1 on `make_bars()` holds +1 or −1 of the book. It changes position on 48.5% of days, and every cha... | correct | C: 48.5% of days, 0.97; one-sided is half |
| l11 | `screens[5].canvas.rows` | table: Days with a trade 48.5%; Size of each trade 2 units; Book £1m, about 10,000 shares | correct | C: 48.5% of days, 0.97; one-sided is half |
| l11 | `screens[5].widget.options.right` | KEY: 0.97 | correct | C: 48.5% of days, 0.97; one-sided is half |
| l11 | `screens[5].widget.options.flips` | wrong option: 0.49 | correct | C: 48.5% of days, 0.97; one-sided is half |
| l11 | `screens[5].widget.options.flips.why` | You counted each flip as one trade of one unit. A flip moves the position by 2. | correct | C: 48.5% of days, 0.97; one-sided is half |
| l11 | `screens[5].widget.options.shares` | wrong option: 9,698 shares | correct | C: 48.5% of days, 0.97; one-sided is half |
| l11 | `screens[5].widget.options.shares.why` | Shares depend on the book and the price. Turnover as a fraction of equity compares across both. | correct | C: 48.5% of days, 0.97; one-sided is half |
| l11 | `screens[5].widget.options.yearly` | wrong option: 244 | correct | C: 48.5% of days, 0.97; one-sided is half |
| l11 | `screens[5].widget.options.yearly.why` | That is units traded in a year. The course reports turnover per day. | correct | C: 48.5% of days, 0.97; one-sided is half |
| l11 | `screens[5].hints[0]` | How many units does one flip trade? | correct | C: 48.5% of days, 0.97; one-sided is half |
| l11 | `screens[5].hints[1]` | Combine the first two rows. | correct | C: 48.5% of days, 0.97; one-sided is half |
| l11 | `screens[5].hints[2]` | $0.485 \times 2 \approx 0.97$. | correct | C: 48.5% of days, 0.97; one-sided is half |
| l11 | `screens[5].feedback.correct` | 0.97 of the book a day. | correct | C: 48.5% of days, 0.97; one-sided is half |
| l11 | `screens[5].feedback.generic` | Not quite right. Days with a trade times the size of each trade. | correct | C: 48.5% of days, 0.97; one-sided is half |
| l11 | `screens[5].feedback.byKey.flips` | That is the trap: it halves the cost drag. At 2.5 bp the true drag is 6.1% a year, not 3.1%. | correct | C: 48.5% of days, 0.97; one-sided is half |
| l11 | `screens[5].explain.text` | Trades on 48.5% of days, each of 2 units, give 0.97 a day. Counting flips as one unit halves every cost est... | correct | C: 48.5% of days, 0.97; one-sided is half |
| l11 | `screens[6].prose` | Edge cases. A rule that never trades has turnover 0 and no cost drag. Buy and hold trades once: it buys the... | correct | A |
| l11 | `screens[6].widget.answer` | key 0.5 (tol 0.02) | correct | A; key recomputed |
| l11 | `screens[6].widget.accept` | 0.5 bp ($\tfrac{1}{1260} \times 252 \times 2.5$) | correct | A |
| l11 | `screens[6].widget.wrong.whole` | slip whole = 2.5 (tol 0.02) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| l11 | `screens[6].widget.wrong.daily-all` | slip daily-all = 630 (tol 1) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| l11 | `screens[6].hints[0]` | Turnover is one unit over 1,260 days. | correct | A |
| l11 | `screens[6].hints[1]` | The buy-and-hold point sits almost at 0. | correct | A |
| l11 | `screens[6].hints[2]` | $\tfrac{1}{1260} \times 252 \times 2.5 = 0.5$. | correct | A |
| l11 | `screens[6].feedback.correct` | Half a basis point a year: the entry, spread over five years. | correct | A |
| l11 | `screens[6].feedback.generic` | Not quite right. Turnover is $1/1260$; multiply by 252 and by 2.5 bp. | correct | A |
| l11 | `screens[6].feedback.byKey.whole` | That is the whole entry cost, paid once. Per year over five years it is a fifth of that. | correct | A |
| l11 | `screens[6].feedback.byKey.daily-all` | That charges the full book every day. Buy and hold trades only once. | correct | A |
| l11 | `screens[6].explain.text` | Buying once costs 2.5 bp in total, which is 0.5 bp a year over five years. The benchmark's costs are tiny b... | correct | A |
| l11 | `screens[7].prose` | What you computed, as formulas, for positions $w_t$ as fractions of equity with $w_0 = 0$: $$\tau = \frac{1... | correct | A options; C: 3.54 and 0.61; 7.31/0.927 = 7.9 |
| l11 | `screens[7].widget.options.a` | KEY: 5.8 bp | correct | A options; C: 3.54 and 0.61; 7.31/0.927 = 7.9 |
| l11 | `screens[7].widget.options.b` | wrong option: 2.2 bp | correct | A options; C: 3.54 and 0.61; 7.31/0.927 = 7.9 |
| l11 | `screens[7].widget.options.b.why` | You multiplied: $3.54 \times 0.61$. Break-even divides the edge by the turnover. | correct | A options; C: 3.54 and 0.61; 7.31/0.927 = 7.9 |
| l11 | `screens[7].widget.options.c` | wrong option: 0.17 bp | correct | A options; C: 3.54 and 0.61; 7.31/0.927 = 7.9 |
| l11 | `screens[7].widget.options.c.why` | You divided the turnover by the edge: the ratio is upside down. | correct | A options; C: 3.54 and 0.61; 7.31/0.927 = 7.9 |
| l11 | `screens[7].widget.options.d` | wrong option: 3.54 bp | correct | A options; C: 3.54 and 0.61; 7.31/0.927 = 7.9 |
| l11 | `screens[7].widget.options.d.why` | That ignores how much it trades. Each unit traded pays the cost. | correct | A options; C: 3.54 and 0.61; 7.31/0.927 = 7.9 |
| l11 | `screens[7].feedback.correct` | $3.54/0.61 = 5.8$ bp: more room than lookback 1's 3.4. | correct | A options; C: 3.54 and 0.61; 7.31/0.927 = 7.9 |
| l11 | `screens[7].feedback.generic` | Not quite right. Edge per day over units traded per day. | correct | A options; C: 3.54 and 0.61; 7.31/0.927 = 7.9 |
| l11 | `screens[7].explain.text` | $c^* = 3.54/0.61 = 5.8$ bp. Lookback 2 earns about the same per day as lookback 1 but trades a third less, ... | correct | A options; C: 3.54 and 0.61; 7.31/0.927 = 7.9 |
| l11 | `screens[8].prose` | `turnover(positions)` takes positions as fractions of equity (a list or a Series) and returns the mean abso... | correct | grade-all |
| l11 | `screens[8].canvas.lines` | >>> turnover([0, 1, 1, -1, -1, 0]) / 0.6666666666666666 / >>> cost_drag(2.0, 2.5) / 0.126 | correct | grade-all |
| l11 | `screens[8].widget.solution` | solution: return turnover_per_day * periods * cost_bp / 10_000 | correct | grade-all; solution passes, starter fails (grade-all --code; l8 under my runs) |
| l11 | `screens[8].widget.tests` | 11 hidden tests, e.g. round(turnover([0, 1, 1, -1, -1, 0]), 6) -> 0.666667 | correct | grade-all |
| l11 | `screens[8].widget.how` | Check runs 11 hidden tests: seven turnovers (a flip, a long-only book, daily flips, no trading, buy and hol... | correct | grade-all |
| l11 | `screens[8].hints[0]` | Add `abs(p - prev)` each day, then move `prev` on. | correct | grade-all |
| l11 | `screens[8].hints[1]` | Divide by the number of days, not of changes. | correct | grade-all |
| l11 | `screens[8].hints[2]` | `cost_drag` is `turnover_per_day * periods * cost_bp / 10_000`. | correct | grade-all |
| l11 | `screens[8].feedback.correct` | Turnover and drag, in the course's convention. | correct | grade-all |
| l11 | `screens[8].feedback.generic` | Not quite right. Check the entry from 0 and the division by $n$. | correct | grade-all |
| l11 | `screens[8].explain.text` | Starting `prev` at 0 makes the entry count. Buy and hold over 1,260 days gets $1/1260$, and a rule that nev... | correct | grade-all |
| l11 | `screens[9].prose` | Impact grows with size: $c\,\sigma\sqrt{Q/V}$ from l7, with $\sigma = 1.2\%$ and $V$ the 20-day average vol... | correct | C table recomputed; drops grow 1.9 to 3.1 times |
| l11 | `screens[9].canvas.rows` | table: £10,000 0.278 0.365; £100,000 0.026 0.302; £1,000,000 -0.766 0.103; £10,000,000 -3.125 -0.524 | correct | C table recomputed; drops grow 1.9 to 3.1 times |
| l11 | `screens[9].widget.answer` | key ['r0'] | correct | C table recomputed; drops grow 1.9 to 3.1 times |
| l11 | `screens[9].widget.wrong.c25` | slip set ['r0', 'r1'] | correct | C table recomputed; drops grow 1.9 to 3.1 times |
| l11 | `screens[9].hints[0]` | Half of 0.394 is 0.197. | correct | C table recomputed; drops grow 1.9 to 3.1 times |
| l11 | `screens[9].hints[1]` | Read the $c = 1$ column. | correct | C table recomputed; drops grow 1.9 to 3.1 times |
| l11 | `screens[9].hints[2]` | Only rows at or above 0.197 count. | correct | C table recomputed; drops grow 1.9 to 3.1 times |
| l11 | `screens[9].feedback.correct` | Only the smallest book. This edge has almost no capacity. | correct | C table recomputed; drops grow 1.9 to 3.1 times |
| l11 | `screens[9].feedback.generic` | Not quite right. Keep rows whose $c = 1$ value is at least 0.197. | correct | C table recomputed; drops grow 1.9 to 3.1 times |
| l11 | `screens[9].feedback.byKey.c25` | You read the $c = 1/4$ column. With the course's $c = 1$, the £100,000 book is already below half. | correct | C table recomputed; drops grow 1.9 to 3.1 times |
| l11 | `screens[9].feedback.byKey.r2` | At £1m the net Sharpe is negative. | correct | C table recomputed; drops grow 1.9 to 3.1 times |
| l11 | `screens[9].explain.text` | Impact grows like $\sqrt{\text{book}}$, so each tenfold rise in the book costs roughly two to three times a... | correct | C table recomputed; drops grow 1.9 to 3.1 times |
| l11 | `screens[10].prose` | Now the table in code. `unit_positions(bars, lookback)`, `open_returns(bars)`, `adv_shares(bars)` and `shar... | correct | grade-all |
| l11 | `screens[10].canvas.lines` | >>> capacity_table(bars, 2, [1e4, 1e6], 1.0) / [0.278, -0.766] | correct | grade-all |
| l11 | `screens[10].widget.solution` | solution: return out | correct | grade-all; solution passes, starter fails (grade-all --code; l8 under my runs) |
| l11 | `screens[10].widget.tests` | 7 hidden tests, e.g. capacity_table(bars, 2, [1e4, 1e6], 1.0) -> [0.278, -0.766] | correct | grade-all |
| l11 | `screens[10].widget.how` | Check runs 7 hidden tests on `bars = make_bars()` and on `make_bars(250)`, at lookbacks 1 and 2. They use $... | correct | grade-all |
| l11 | `screens[10].hints[0]` | Shares traded: `q = dp * book / bars["open"]`. | correct | grade-all |
| l11 | `screens[10].hints[1]` | Impact in bp: `c * sigma * np.sqrt(q / adv) * 10_000`. | correct | grade-all |
| l11 | `screens[10].hints[2]` | `net = p * r - dp * (half_spread_bp + impact) / 10_000`, then `round(sharpe(net.iloc[:-1]), 3)`. | correct | grade-all |
| l11 | `screens[10].feedback.correct` | Net Sharpe by book size, from the same vectorised path. | correct | grade-all |
| l11 | `screens[10].feedback.generic` | Not quite right. Check the units: impact in bp per unit traded, divided by 10,000. | correct | grade-all |
| l11 | `screens[10].explain.text` | With $c = 0$ every book gives the spread-only Sharpe, which is a good self-check. Impact is charged per uni... | correct | grade-all |
| l11 | `screens[11].prose` | A portfolio manager reads your study of lookback 2. They ask: "How much can this run before it stops workin... | correct | D10: 39 of 40 on seeds 1 to 40, range -0.90 to 1.23 reproduced |
| l11 | `screens[11].canvas.rows` | table: £10,000 0.278; £100,000 0.026; £1,000,000 -0.766 | correct | D10: 39 of 40 on seeds 1 to 40, range -0.90 to 1.23 reproduced |
| l11 | `screens[11].widget.options.honest` | KEY: Under about £100k at $c = 1$; beyond that, impact erases the edge. | correct | D10: 39 of 40 on seeds 1 to 40, range -0.90 to 1.23 reproduced |
| l11 | `screens[11].widget.options.gross` | wrong option: It can run £100m: the gross Sharpe does not depend on size. | correct | D10: 39 of 40 on seeds 1 to 40, range -0.90 to 1.23 reproduced |
| l11 | `screens[11].widget.options.gross.why` | Gross Sharpe ignores cost, and cost grows with size. The PM asked about money that trades. | correct | D10: 39 of 40 on seeds 1 to 40, range -0.90 to 1.23 reproduced |
| l11 | `screens[11].widget.options.c25` | wrong option: It can run £1m, using $c = 0.25$. | correct | D10: 39 of 40 on seeds 1 to 40, range -0.90 to 1.23 reproduced |
| l11 | `screens[11].widget.options.c25.why` | Choosing the friendliest impact constant to get a bigger number is the bias the note should avoid. | correct | D10: 39 of 40 on seeds 1 to 40, range -0.90 to 1.23 reproduced |
| l11 | `screens[11].widget.options.none` | wrong option: Capacity is not something a backtest can say. | correct | D10: 39 of 40 on seeds 1 to 40, range -0.90 to 1.23 reproduced |
| l11 | `screens[11].widget.options.none.why` | A backtest with an impact model can give an estimate. State the model and its constant. | correct | D10: 39 of 40 on seeds 1 to 40, range -0.90 to 1.23 reproduced |
| l11 | `screens[11].hints[0]` | Which book sizes still have a positive edge? | correct | D10: 39 of 40 on seeds 1 to 40, range -0.90 to 1.23 reproduced |
| l11 | `screens[11].hints[1]` | Look at the £1m row. | correct | D10: 39 of 40 on seeds 1 to 40, range -0.90 to 1.23 reproduced |
| l11 | `screens[11].hints[2]` | Say the size, the impact model and its constant in one line. | correct | D10: 39 of 40 on seeds 1 to 40, range -0.90 to 1.23 reproduced |
| l11 | `screens[11].feedback.correct` | A number, the model behind it and a verdict. | correct | D10: 39 of 40 on seeds 1 to 40, range -0.90 to 1.23 reproduced |
| l11 | `screens[11].feedback.generic` | Not quite right. Answer with a size, at the stated cost model. | correct | D10: 39 of 40 on seeds 1 to 40, range -0.90 to 1.23 reproduced |
| l11 | `screens[11].explain.text` | The honest line names a size, the model and the constant. Here impact turns the rule into a loss by £1m, an... | correct | D10: 39 of 40 on seeds 1 to 40, range -0.90 to 1.23 reproduced |
| l11 | `quiz[0].prose` | From flat, a book holds 1, 1, 0, 0 of equity over four days. | correct | A |
| l11 | `quiz[0].widget.answer` | key 0.5 (tol 0.002) | correct | A; key recomputed |
| l11 | `quiz[0].widget.accept` | 0.5 ($2/4$) | correct | A |
| l11 | `quiz[0].widget.wrong.no-entry` | slip no-entry = 0.25 (tol 0.002) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| l11 | `quiz[0].widget.wrong.n-1` | slip n-1 = 0.6667 (tol 0.003) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| l11 | `quiz[0].feedback.correct` | Buy 1, sell 1: 2 units over 4 days. | correct | A |
| l11 | `quiz[0].feedback.generic` | Not quite right. Count the entry from 0 and the exit. | correct | A |
| l11 | `quiz[0].feedback.byKey.no-entry` | You missed the entry on day 1. | correct | A |
| l11 | `quiz[0].feedback.byKey.n-1` | You divided by 3 changes. Divide by the 4 days. | correct | A |
| l11 | `quiz[0].explain.text` | Changes 1, 0, 1, 0 from a flat start: 2 units over 4 days, 0.5 a day. | correct | A |
| l11 | `quiz[1].prose` | A rule has turnover 0.4 a day and pays 5 bp per unit traded. | correct | A option |
| l11 | `quiz[1].widget.options.a` | KEY: 5.04% | correct | A option |
| l11 | `quiz[1].widget.options.b` | wrong option: 0.02% | correct | A option |
| l11 | `quiz[1].widget.options.b.why` | That is one day's cost. Multiply by 252. | correct | A option |
| l11 | `quiz[1].widget.options.c` | wrong option: 2.52% | correct | A option |
| l11 | `quiz[1].widget.options.c.why` | You halved it. The 0.4 is already two-sided turnover. | correct | A option |
| l11 | `quiz[1].widget.options.d` | wrong option: 50.4% | correct | A option |
| l11 | `quiz[1].widget.options.d.why` | You used 50 bp. 5 bp is 0.0005. | correct | A option |
| l11 | `quiz[1].feedback.correct` | $0.4 \times 252 \times 0.0005 = 0.0504$. | correct | A option |
| l11 | `quiz[1].feedback.generic` | Not quite right. Turnover × 252 × cost. | correct | A option |
| l11 | `quiz[1].explain.text` | $0.4 \times 252 = 100.8$ units a year, each costing 0.05%: 5.04% a year. | correct | A option |
| l11 | `quiz[2].prose` | A signal earns 2 bp a day gross with turnover 0.25. | correct | A |
| l11 | `quiz[2].widget.answer` | key 8 (tol 0.05) | correct | A; key recomputed |
| l11 | `quiz[2].widget.accept` | 8 bp ($2/0.25$) | correct | A |
| l11 | `quiz[2].widget.wrong.mult` | slip mult = 0.5 (tol 0.01) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| l11 | `quiz[2].feedback.correct` | 8 bp. | correct | A |
| l11 | `quiz[2].feedback.generic` | Not quite right. Gross per day over turnover. | correct | A |
| l11 | `quiz[2].feedback.byKey.mult` | You multiplied. Divide the edge by the turnover. | correct | A |
| l11 | `quiz[2].explain.text` | Each day it trades a quarter of the book, so each unit traded carries $2/0.25 = 8$ bp of edge. | correct | A |
| l11 | `quiz[3].prose` | Under the square-root impact model, a rule's impact cost per unit traded is 4 bp on a £10m book. | correct | A option |
| l11 | `quiz[3].widget.options.a` | KEY: 8 bp | correct | A option |
| l11 | `quiz[3].widget.options.b` | wrong option: 16 bp | correct | A option |
| l11 | `quiz[3].widget.options.b.why` | That is linear in size. Impact grows with the square root. | correct | A option |
| l11 | `quiz[3].widget.options.c` | wrong option: 4 bp | correct | A option |
| l11 | `quiz[3].widget.options.c.why` | Bigger orders move the price more. | correct | A option |
| l11 | `quiz[3].widget.options.d` | wrong option: 2 bp | correct | A option |
| l11 | `quiz[3].widget.options.d.why` | Impact rises with size, not falls. | correct | A option |
| l11 | `quiz[3].feedback.correct` | $4 \times \sqrt{4} = 8$ bp. | correct | A option |
| l11 | `quiz[3].feedback.generic` | Not quite right. Four times the size, square root. | correct | A option |
| l11 | `quiz[3].explain.text` | Order sizes scale by 4, so $\sqrt{Q/V}$ scales by 2: 8 bp per unit traded. | correct | A option |
| l11 | `summary.ideas[0]` | Turnover is the mean absolute daily change in position as a fraction of equity, the entry counted from 0; a... | correct | restates s2 to s9 |
| l11 | `summary.ideas[1]` | Cost drag is $252 \times$ turnover $\times$ cost per unit; the break-even cost is gross return per day over... | correct | restates s2 to s9 |
| l11 | `summary.ideas[2]` | Impact grows with the square root of size, so net Sharpe falls with the book: capacity is where it stops be... | correct | restates s2 to s9 |
| l11 | `summary.formula` | \tau = \frac{1}{n}\sum_{t=1}^{n}/w_t - w_{t-1}/, \quad \text{drag} = 252\,\tau\,c, \quad c^* = \frac{\bar g... | correct | restates s2 to s9 |
| l11 | `summary.trap` | Counting a flip from +1 to −1 as one unit halves the turnover and every cost estimate built on it. | correct | restates s2 to s9 |
| l12 | `screens[0].prose` | Rule A turned £1m into £1.16m over five years, net of costs. Over the same five years, buying the share on ... | correct | C: £947k, 21 points, 0.27 |
| l12 | `screens[0].widget.options.fair` | KEY: A beat the simplest alternative, but a Sharpe of 0.27 is still a weak result. | correct | C: £947k, 21 points, 0.27 |
| l12 | `screens[0].widget.options.great` | wrong option: A is a strong strategy: it beat the market by 21 points. | correct | C: £947k, 21 points, 0.27 |
| l12 | `screens[0].widget.options.great.why` | Beating a share that lost money is a low bar. A's own Sharpe is 0.27, with a 23% drawdown. | correct | C: £947k, 21 points, 0.27 |
| l12 | `screens[0].widget.options.unfair` | wrong option: The comparison is unfair: buy and hold trades far less. | correct | C: £947k, 21 points, 0.27 |
| l12 | `screens[0].widget.options.unfair.why` | Trading less is part of what we are testing. Same money, same data, same costs: that is the fair test. | correct | C: £947k, 21 points, 0.27 |
| l12 | `screens[0].widget.options.lost` | wrong option: A lost to buy and hold. | correct | C: £947k, 21 points, 0.27 |
| l12 | `screens[0].widget.options.lost.why` | Read the end of the lines: A ends at £1.16m, buy and hold at £947k. | correct | C: £947k, 21 points, 0.27 |
| l12 | `screens[0].hints[0]` | Two questions: did A beat the alternative, and was A good on its own? | correct | C: £947k, 21 points, 0.27 |
| l12 | `screens[0].hints[1]` | Compare the two line ends. | correct | C: £947k, 21 points, 0.27 |
| l12 | `screens[0].hints[2]` | A wins the comparison, yet its own Sharpe is only 0.27. | correct | C: £947k, 21 points, 0.27 |
| l12 | `screens[0].feedback.correct` | A beat buy and hold, and is still poor. | correct | C: £947k, 21 points, 0.27 |
| l12 | `screens[0].feedback.generic` | Not quite right. Judge A against the alternative and on its own numbers. | correct | C: £947k, 21 points, 0.27 |
| l12 | `screens[0].explain.text` | That comparison is the **benchmark**: the result of the simplest thing with the same money and data. A beat... | correct | C: £947k, 21 points, 0.27 |
| l12 | `screens[1].prose` | A long-or-flat version of rule A: long after an up day, flat after a down day. Each dot is one day of 2020:... | correct | A: OLS slope 0.4847, through the origin 0.4851; beta definition (Bodie, Kane and Marcus, Investments ch. 8) |
| l12 | `screens[1].widget.answer` | key 0.4847 (tol 0.06) | correct | A: OLS slope 0.4847, through the origin 0.4851; beta definition (Bodie, Kane and Marcus, Investments ch. 8); key recomputed |
| l12 | `screens[1].widget.accept` | 0.48, within 0.06 | correct | A: OLS slope 0.4847, through the origin 0.4851; beta definition (Bodie, Kane and Marcus, Investments ch. 8) |
| l12 | `screens[1].widget.wrong.one` | slip one = 1 (tol 0.05) | correct | A: OLS slope 0.4847, through the origin 0.4851; beta definition (Bodie, Kane and Marcus, Investments ch. 8); slip recomputed from its named mistake; window clear of the key (B) |
| l12 | `screens[1].widget.wrong.zero` | slip zero = 0 (tol 0.05) | correct | A: OLS slope 0.4847, through the origin 0.4851; beta definition (Bodie, Kane and Marcus, Investments ch. 8); slip recomputed from its named mistake; window clear of the key (B) |
| l12 | `screens[1].hints[0]` | Watch the SSE as you move the slope. | correct | A: OLS slope 0.4847, through the origin 0.4851; beta definition (Bodie, Kane and Marcus, Investments ch. 8) |
| l12 | `screens[1].hints[1]` | Flat days sit on the axis; long days scatter around the diagonal, off it on the days the rule enters or exi... | correct | A: OLS slope 0.4847, through the origin 0.4851; beta definition (Bodie, Kane and Marcus, Investments ch. 8) |
| l12 | `screens[1].hints[2]` | Somewhere near a half. | correct | A: OLS slope 0.4847, through the origin 0.4851; beta definition (Bodie, Kane and Marcus, Investments ch. 8) |
| l12 | `screens[1].feedback.correct` | About 0.48: the rule's **beta**. | correct | A: OLS slope 0.4847, through the origin 0.4851; beta definition (Bodie, Kane and Marcus, Investments ch. 8) |
| l12 | `screens[1].feedback.generic` | Not quite right. Move the slope until the SSE stops falling. | correct | A: OLS slope 0.4847, through the origin 0.4851; beta definition (Bodie, Kane and Marcus, Investments ch. 8) |
| l12 | `screens[1].feedback.byKey.one` | A slope of 1 fits only the days it is long. The flat days pull the fit down. | correct | A: OLS slope 0.4847, through the origin 0.4851; beta definition (Bodie, Kane and Marcus, Investments ch. 8) |
| l12 | `screens[1].feedback.byKey.zero` | A flat line fits only the flat days. | correct | A: OLS slope 0.4847, through the origin 0.4851; beta definition (Bodie, Kane and Marcus, Investments ch. 8) |
| l12 | `screens[1].explain.text` | The least-squares slope is 0.48. That slope of the strategy's returns on the benchmark's is **beta**: how m... | correct | A: OLS slope 0.4847, through the origin 0.4851; beta definition (Bodie, Kane and Marcus, Investments ch. 8) |
| l12 | `screens[2].prose` | Now a rule that holds the share every day. Its daily returns are buy and hold's. The intercept of the fitte... | correct | regression of y = x |
| l12 | `screens[2].widget.options.a` | KEY: Beta 1, alpha 0 | correct | regression of y = x |
| l12 | `screens[2].widget.options.b` | wrong option: Beta 0, alpha 1 | correct | regression of y = x |
| l12 | `screens[2].widget.options.b.why` | You swapped them. The dots sit on the line $y = x$: slope 1, intercept 0. | correct | regression of y = x |
| l12 | `screens[2].widget.options.c` | wrong option: Beta 1, alpha equal to its return | correct | regression of y = x |
| l12 | `screens[2].widget.options.c.why` | Its whole return is the market's, carried by beta. Nothing is left for alpha. | correct | regression of y = x |
| l12 | `screens[2].widget.options.d` | wrong option: Beta 0.5, alpha 0 | correct | regression of y = x |
| l12 | `screens[2].widget.options.d.why` | That was the long-or-flat rule. This one is always long. | correct | regression of y = x |
| l12 | `screens[2].hints[0]` | Where do the dots lie? | correct | regression of y = x |
| l12 | `screens[2].hints[1]` | The line through them is $y = x$. | correct | regression of y = x |
| l12 | `screens[2].hints[2]` | Slope 1, intercept 0. | correct | regression of y = x |
| l12 | `screens[2].feedback.correct` | All market, no alpha. | correct | regression of y = x |
| l12 | `screens[2].feedback.generic` | Not quite right. Read the slope and the intercept of $y = x$. | correct | regression of y = x |
| l12 | `screens[2].explain.text` | A rule that only holds the share has beta 1 and alpha 0: its "skill" is the market. Any return it shows cam... | correct | regression of y = x |
| l12 | `screens[3].prose` | Rule A itself goes long or short, so it is not a bet on the market. Over five years its daily mean return i... | correct | A; C: beta 0.0138, alpha 4.2%, IR 0.13 |
| l12 | `screens[3].widget.answer` | key 0.0417 (tol 0.001) | correct | A; C: beta 0.0138, alpha 4.2%, IR 0.13; key recomputed |
| l12 | `screens[3].widget.accept` | 4.2% ($(0.0166 - 0.0138 \times 0.0035) \times 252$) | correct | A; C: beta 0.0138, alpha 4.2%, IR 0.13 |
| l12 | `screens[3].widget.wrong.daily` | slip daily = 0.000165 (tol 0.0002) | correct | A; C: beta 0.0138, alpha 4.2%, IR 0.13; slip recomputed from its named mistake; window clear of the key (B) |
| l12 | `screens[3].widget.wrong.excess` | slip excess = 0.033 (tol 0.001) | correct | A; C: beta 0.0138, alpha 4.2%, IR 0.13; slip recomputed from its named mistake; window clear of the key (B) |
| l12 | `screens[3].hints[0]` | Alpha per day is the mean minus beta times the benchmark's mean. | correct | A; C: beta 0.0138, alpha 4.2%, IR 0.13 |
| l12 | `screens[3].hints[1]` | The fit line is nearly flat. | correct | A; C: beta 0.0138, alpha 4.2%, IR 0.13 |
| l12 | `screens[3].hints[2]` | $(0.0166 - 0.00005) \times 252$. | correct | A; C: beta 0.0138, alpha 4.2%, IR 0.13 |
| l12 | `screens[3].feedback.correct` | About 4.2% a year, almost all of A's return. | correct | A; C: beta 0.0138, alpha 4.2%, IR 0.13 |
| l12 | `screens[3].feedback.generic` | Not quite right. Take beta times the benchmark's mean off A's mean, then multiply by 252. | correct | A; C: beta 0.0138, alpha 4.2%, IR 0.13 |
| l12 | `screens[3].feedback.byKey.daily` | That is alpha per day. Multiply by 252. | correct | A; C: beta 0.0138, alpha 4.2%, IR 0.13 |
| l12 | `screens[3].feedback.byKey.excess` | That is the plain excess return. Alpha removes only beta times the benchmark. | correct | A; C: beta 0.0138, alpha 4.2%, IR 0.13 |
| l12 | `screens[3].explain.text` | With beta 0.01, almost none of A's return is market: alpha is 4.2% a year. A flat fit line is what a market... | correct | A; C: beta 0.0138, alpha 4.2%, IR 0.13 |
| l12 | `screens[4].prose` | The **hit rate** is the share of days with a position on which the strategy made money. Days with no positi... | correct | A; C: the table's held days checked against position x return |
| l12 | `screens[4].canvas.rows` | table: 1 +1 +0.8% +0.5%; 2 +1 −0.4% +0.2%; 3 0 0 −0.6%; 4 −1 +0.7% −0.7% | imprecise | days 2 and 8: a held +1 position shows -0.4% and -0.1% against the share's +0.2% and -0.2% (finding 6) |
| l12 | `screens[4].widget.answer` | key 0.5 (tol 0.002) | correct | A; C: the table's held days checked against position x return; key recomputed |
| l12 | `screens[4].widget.accept` | 0.5: 3 hits on 6 active days | correct | A; C: the table's held days checked against position x return |
| l12 | `screens[4].widget.wrong.all` | slip all = 0.375 (tol 0.002) | correct | A; C: the table's held days checked against position x return; slip recomputed from its named mistake; window clear of the key (B) |
| l12 | `screens[4].widget.wrong.bench` | slip bench = 0.625 (tol 0.002) | correct | A; C: the table's held days checked against position x return; slip recomputed from its named mistake; window clear of the key (B) |
| l12 | `screens[4].hints[0]` | Which days have a position? | correct | A; C: the table's held days checked against position x return |
| l12 | `screens[4].hints[1]` | Days 3 and 6 are flat. | correct | A; C: the table's held days checked against position x return |
| l12 | `screens[4].hints[2]` | Positive strategy returns on active days: 1, 4, 7. That is 3 of 6. | correct | A; C: the table's held days checked against position x return |
| l12 | `screens[4].feedback.correct` | 3 hits on 6 active days. | correct | A; C: the table's held days checked against position x return |
| l12 | `screens[4].feedback.generic` | Not quite right. Count positive strategy returns among the six days with a position. | correct | A; C: the table's held days checked against position x return |
| l12 | `screens[4].feedback.byKey.all` | You divided by all 8 days. Flat days are left out. | correct | A; C: the table's held days checked against position x return |
| l12 | `screens[4].feedback.byKey.bench` | You counted buy and hold's up days. Use the strategy's column. | correct | A; C: the table's held days checked against position x return |
| l12 | `screens[4].explain.text` | Days 1, 4 and 7 made money; days 2, 5 and 8 lost. That is 0.5 on six active days. A short on day 4 is a hit... | correct | A; C: the table's held days checked against position x return |
| l12 | `screens[5].prose` | A pitch shows a long-only rule with a Sharpe ratio of 1.1 over a bull market, and calls it skill. Over the ... | correct | reading of the table; like-for-like comparison (fix-pass) |
| l12 | `screens[5].canvas.rows` | table: Sharpe 1.1 1.2; Beta 0.95 1; Alpha a year −0.5% 0 | correct | reading of the table; like-for-like comparison (fix-pass) |
| l12 | `screens[5].widget.options.beta` | KEY: The market's return, carried by a beta of 0.95; the rule added nothing. | correct | reading of the table; like-for-like comparison (fix-pass) |
| l12 | `screens[5].widget.options.skill` | wrong option: Skill: any Sharpe above 1 is good. | correct | reading of the table; like-for-like comparison (fix-pass) |
| l12 | `screens[5].widget.options.skill.why` | A Sharpe above 1 is what holding the index gave. The rule's alpha is negative. | correct | reading of the table; like-for-like comparison (fix-pass) |
| l12 | `screens[5].widget.options.almost` | wrong option: Almost the index's skill, so a good rule. | correct | reading of the table; like-for-like comparison (fix-pass) |
| l12 | `screens[5].widget.options.almost.why` | The index has no skill to match. It is the thing a rule must beat. | correct | reading of the table; like-for-like comparison (fix-pass) |
| l12 | `screens[5].widget.options.half` | wrong option: Half skill, half market. | correct | reading of the table; like-for-like comparison (fix-pass) |
| l12 | `screens[5].widget.options.half.why` | Alpha is −0.5%: none of it is skill. | correct | reading of the table; like-for-like comparison (fix-pass) |
| l12 | `screens[5].hints[0]` | What would holding the index have given? | correct | reading of the table; like-for-like comparison (fix-pass) |
| l12 | `screens[5].hints[1]` | Compare the Sharpe row. | correct | reading of the table; like-for-like comparison (fix-pass) |
| l12 | `screens[5].hints[2]` | Beta near 1 and alpha below 0: the market, minus a little. | correct | reading of the table; like-for-like comparison (fix-pass) |
| l12 | `screens[5].feedback.correct` | Beta explains the Sharpe. | correct | reading of the table; like-for-like comparison (fix-pass) |
| l12 | `screens[5].feedback.generic` | Not quite right. Look at beta and alpha before the Sharpe. | correct | reading of the table; like-for-like comparison (fix-pass) |
| l12 | `screens[5].feedback.byKey.skill` | That is the trap: a high Sharpe that the benchmark explains. | correct | reading of the table; like-for-like comparison (fix-pass) |
| l12 | `screens[5].explain.text` | With beta 0.95 the rule is the index, minus 0.5% a year. Its Sharpe comes from the bull market. The same tr... | correct | reading of the table; like-for-like comparison (fix-pass) |
| l12 | `screens[6].prose` | Edge case: a rule that is flat every day. Its returns are all 0. The benchmark moves as usual. | correct | derivation: covariance 0, no active days |
| l12 | `screens[6].widget.options.a` | KEY: Beta 0, hit rate `nan` | correct | derivation: covariance 0, no active days |
| l12 | `screens[6].widget.options.b` | wrong option: Beta 0, hit rate 0 | correct | derivation: covariance 0, no active days |
| l12 | `screens[6].widget.options.b.why` | 0 says every trade lost. There were no trades to win or lose. | correct | derivation: covariance 0, no active days |
| l12 | `screens[6].widget.options.c` | wrong option: Beta `nan`, hit rate 0.5 | correct | derivation: covariance 0, no active days |
| l12 | `screens[6].widget.options.c.why` | The benchmark varies, so the slope is defined: 0. A hit rate of 0.5 invents trades. | correct | derivation: covariance 0, no active days |
| l12 | `screens[6].widget.options.d` | wrong option: Raise an error | correct | derivation: covariance 0, no active days |
| l12 | `screens[6].widget.options.d.why` | A flat rule is a normal result of a parameter sweep. Report it. | correct | derivation: covariance 0, no active days |
| l12 | `screens[6].hints[0]` | The dots all sit on the flat axis. | correct | derivation: covariance 0, no active days |
| l12 | `screens[6].hints[1]` | The fitted slope is 0. | correct | derivation: covariance 0, no active days |
| l12 | `screens[6].hints[2]` | No active days means no hit rate. | correct | derivation: covariance 0, no active days |
| l12 | `screens[6].feedback.correct` | Beta 0; the hit rate is undefined, so `nan`. | correct | derivation: covariance 0, no active days |
| l12 | `screens[6].feedback.generic` | Not quite right. Ask which of the two can be computed. | correct | derivation: covariance 0, no active days |
| l12 | `screens[6].explain.text` | The covariance with the benchmark is 0, so beta is 0. The hit rate divides by the number of active days, 0,... | correct | derivation: covariance 0, no active days |
| l12 | `screens[7].prose` | What you fitted, as formulas. Regress the strategy's daily returns on the benchmark's: $$r_t = a + \beta\, ... | correct | A options |
| l12 | `screens[7].widget.options.a` | KEY: 6.3% | correct | A options |
| l12 | `screens[7].widget.options.b` | wrong option: 2.5% | correct | A options |
| l12 | `screens[7].widget.options.b.why` | You took the whole benchmark mean off: $0.04 - 0.03$. Take off only beta times it. | correct | A options |
| l12 | `screens[7].widget.options.c` | wrong option: 0.025% | correct | A options |
| l12 | `screens[7].widget.options.c.why` | That is alpha per day. Multiply by 252. | correct | A options |
| l12 | `screens[7].widget.options.d` | wrong option: 10.1% | correct | A options |
| l12 | `screens[7].widget.options.d.why` | That is the whole return, $0.04 \times 252$, with nothing removed. | correct | A options |
| l12 | `screens[7].feedback.correct` | $(0.04 - 0.5 \times 0.03) \times 252 = 6.3\%$. | correct | A options |
| l12 | `screens[7].feedback.generic` | Not quite right. Daily mean minus beta times the benchmark's, times 252. | correct | A options |
| l12 | `screens[7].explain.text` | $0.04 - 0.015 = 0.025\%$ a day of return the market does not explain, so $0.025 \times 252 = 6.3\%$ a year. | correct | A options |
| l12 | `screens[8].prose` | `buy_and_hold(bars, cash0)` buys as many whole shares as `cash0` buys at the first open, pays `trade_cost` ... | correct | C: £947,384.39, 200 shares and £3; grade-all |
| l12 | `screens[8].canvas.lines` | >>> [round(x, 2) for x in buy_and_hold(hand, 10_000)] / [10097.0, 9997.0, 10397.0] / >>> beta_alpha([0.02, ... | correct | C: £947,384.39, 200 shares and £3; grade-all |
| l12 | `screens[8].widget.solution` | solution: return round(float(beta), 4), round(float(alpha), 4) | correct | C: £947,384.39, 200 shares and £3; grade-all; solution passes, starter fails (grade-all --code; l8 under my runs) |
| l12 | `screens[8].widget.tests` | 8 hidden tests, e.g. [round(x, 2) for x in buy_and_hold(hand, 10_000)] -> [10097.0, 9997.0, 10397.0] | correct | C: £947,384.39, 200 shares and £3; grade-all |
| l12 | `screens[8].widget.how` | Check runs 8 hidden tests: two use hand frames: `hand` has opens £50, £51, £49 and closes £50.50, £50, £52.... | correct | C: £947,384.39, 200 shares and £3; grade-all |
| l12 | `screens[8].hints[0]` | `int(cash0 // o0)` shares. | correct | C: £947,384.39, 200 shares and £3; grade-all |
| l12 | `screens[8].hints[1]` | `trade_cost(shares, o0)` is the one entry cost. | correct | C: £947,384.39, 200 shares and £3; grade-all |
| l12 | `screens[8].hints[2]` | Beta: `d["s"].cov(d["b"]) / d["b"].var()`; alpha: `(d["s"].mean() - beta * d["b"].mean()) * periods`. | correct | C: £947,384.39, 200 shares and £3; grade-all |
| l12 | `screens[8].feedback.correct` | Buy and hold ends at £947,384.39; rule A's beta is 0.0138. | correct | C: £947,384.39, 200 shares and £3; grade-all |
| l12 | `screens[8].feedback.generic` | Not quite right. Check the entry cost and the rounding of the pair. | correct | C: £947,384.39, 200 shares and £3; grade-all |
| l12 | `screens[8].explain.text` | 200 shares at £50 cost £10,000 plus £3 (£1 commission, £2 spread), so cash is −£3. The benchmark pays its c... | correct | C: £947,384.39, 200 shares and £3; grade-all |
| l12 | `screens[9].prose` | One dict for the tear sheet. `positions[t]` is the exposure held over day `t`; the three inputs line up by ... | correct | C: 0.2692, -0.2311, 1.0351, 0.0138; grade-all |
| l12 | `screens[9].canvas.lines` | >>> sorted(metrics(equity, positions, bench)) / ['ann_return', 'ann_vol', 'beta', 'calmar', 'hit_rate', 'ma... | correct | C: 0.2692, -0.2311, 1.0351, 0.0138; grade-all |
| l12 | `screens[9].widget.solution` | solution: } | correct | C: 0.2692, -0.2311, 1.0351, 0.0138; grade-all; solution passes, starter fails (grade-all --code; l8 under my runs) |
| l12 | `screens[9].widget.tests` | 6 hidden tests, e.g. sorted(metrics([100, 102, 101, 104, 103], [0, 1, 1, 1, 0], [100, 101, 100, 102, 103]))... | correct | C: 0.2692, -0.2311, 1.0351, 0.0138; grade-all |
| l12 | `screens[9].widget.how` | Check runs 6 hidden tests: the key set, two hand cases, a rule that never trades (hit rate `nan`, beta 0) a... | correct | C: 0.2692, -0.2311, 1.0351, 0.0138; grade-all |
| l12 | `screens[9].hints[0]` | `active = r[pos.iloc[1:] != 0]`. | correct | C: 0.2692, -0.2311, 1.0351, 0.0138; grade-all |
| l12 | `screens[9].hints[1]` | `hit = float((active > 0).mean())` if there are active days. | correct | C: 0.2692, -0.2311, 1.0351, 0.0138; grade-all |
| l12 | `screens[9].hints[2]` | Each value is a call to an earlier function, rounded to 4 places. | correct | C: 0.2692, -0.2311, 1.0351, 0.0138; grade-all |
| l12 | `screens[9].feedback.correct` | The course's metric set in one call. | correct | C: 0.2692, -0.2311, 1.0351, 0.0138; grade-all |
| l12 | `screens[9].feedback.generic` | Not quite right. Find the first key that differs and check its function. | correct | C: 0.2692, -0.2311, 1.0351, 0.0138; grade-all |
| l12 | `screens[9].explain.text` | On the full data rule A gives Sharpe 0.2692, maximum drawdown −0.2311, turnover 1.0351 and beta 0.0138. Eve... | correct | C: 0.2692, -0.2311, 1.0351, 0.0138; grade-all |
| l12 | `screens[10].prose` | The tear sheet's picture: `plot_tearsheet(equity, bench)` returns a figure with two axes. The top, titled "... | correct | grade-all |
| l12 | `screens[10].widget.solution` | solution: return fig | correct | grade-all; solution passes, starter fails (grade-all --code; l8 under my runs) |
| l12 | `screens[10].widget.tests` | 7 hidden tests, e.g. len(fig.axes) -> 2 | correct | grade-all |
| l12 | `screens[10].widget.how` | Check runs 7 hidden tests on the figure your function returns: the number of axes and lines, the titles, th... | correct | grade-all |
| l12 | `screens[10].hints[0]` | Two `plot` calls on `top`, one on `bottom`. | correct | grade-all |
| l12 | `screens[10].hints[1]` | `bottom.plot(list(drawdown(equity)))`. | correct | grade-all |
| l12 | `screens[10].hints[2]` | Add `label=` to each top line and `set_title` on both axes. | correct | grade-all |
| l12 | `screens[10].feedback.correct` | Equity against the benchmark above, drawdown below. | correct | grade-all |
| l12 | `screens[10].feedback.generic` | Not quite right. Read which test failed: the count, a title or the values. | correct | grade-all |
| l12 | `screens[10].explain.text` | A reviewer reads this figure before any number: does the strategy beat the benchmark, and how deep and long... | correct | grade-all |
| l12 | `screens[11].prose` | The first table of a strategy pitch: rule A against buy and hold on `make_bars()`, from `metrics`, net of c... | correct | C table recomputed from metrics; gross 0.66 |
| l12 | `screens[11].canvas.rows` | table: Annual return 3.0% -1.0%; Volatility 15.5% 19.3%; Sharpe 0.27 0.05; Max drawdown -23.11% -39.75% | correct | C table recomputed from metrics; gross 0.66 |
| l12 | `screens[11].widget.options.honest` | KEY: Net Sharpe 0.27 (buy and hold 0.05), drawdown −23%, beta 0.01: weak. | correct | C table recomputed from metrics; gross 0.66 |
| l12 | `screens[11].widget.options.return` | wrong option: Beat buy and hold by 4 points a year over the five years. | correct | C table recomputed from metrics; gross 0.66 |
| l12 | `screens[11].widget.options.return.why` | True, but it leaves out risk and drawdown. A reviewer reads that as hiding them. | correct | C table recomputed from metrics; gross 0.66 |
| l12 | `screens[11].widget.options.hit` | wrong option: Right on half of all days, the same hit rate as buy and hold. | correct | C table recomputed from metrics; gross 0.66 |
| l12 | `screens[11].widget.options.hit.why` | A hit rate of 0.50 says nothing about how big the wins and losses are. | correct | C table recomputed from metrics; gross 0.66 |
| l12 | `screens[11].widget.options.gross` | wrong option: Gross Sharpe 0.66 over five years of daily data. | correct | C table recomputed from metrics; gross 0.66 |
| l12 | `screens[11].widget.options.gross.why` | That is before costs. The table is net, and the note must lead with net. It reads 0.66, not l6's 0.60, beca... | correct | C table recomputed from metrics; gross 0.66 |
| l12 | `screens[11].hints[0]` | What does a reviewer check first? | correct | C table recomputed from metrics; gross 0.66 |
| l12 | `screens[11].hints[1]` | Net Sharpe, drawdown and beta are on the table. | correct | C table recomputed from metrics; gross 0.66 |
| l12 | `screens[11].hints[2]` | Net of costs, against the benchmark, with drawdown. | correct | C table recomputed from metrics; gross 0.66 |
| l12 | `screens[11].feedback.correct` | Net, against the benchmark, with drawdown and beta. | correct | C table recomputed from metrics; gross 0.66 |
| l12 | `screens[11].feedback.generic` | Not quite right. Lead with the net risk-adjusted result and its context. | correct | C table recomputed from metrics; gross 0.66 |
| l12 | `screens[11].explain.text` | A reviewer looks first at the net Sharpe beside the benchmark's, then the drawdown, then beta to see where ... | correct | C table recomputed from metrics; gross 0.66 |
| l12 | `quiz[0].prose` | A strategy holds the share half the days and is flat the rest, choosing days at random. | correct | D7 simulation: 0.5 |
| l12 | `quiz[0].widget.options.a` | KEY: 0.5 | correct | D7 simulation: 0.5 |
| l12 | `quiz[0].widget.options.b` | wrong option: 1 | correct | D7 simulation: 0.5 |
| l12 | `quiz[0].widget.options.b.why` | On flat days its return is 0 whatever the market does. That halves the slope. | correct | D7 simulation: 0.5 |
| l12 | `quiz[0].widget.options.c` | wrong option: 0 | correct | D7 simulation: 0.5 |
| l12 | `quiz[0].widget.options.c.why` | On half the days it moves one for one with the market. | correct | D7 simulation: 0.5 |
| l12 | `quiz[0].widget.options.d` | wrong option: 2 | correct | D7 simulation: 0.5 |
| l12 | `quiz[0].widget.options.d.why` | Beta above 1 needs leverage. | correct | D7 simulation: 0.5 |
| l12 | `quiz[0].feedback.correct` | Average exposure 0.5, so beta about 0.5. | correct | D7 simulation: 0.5 |
| l12 | `quiz[0].feedback.generic` | Not quite right. Average the exposure over the days. | correct | D7 simulation: 0.5 |
| l12 | `quiz[0].explain.text` | Beta is the average exposure to the market when the choice of days is unrelated to returns: half the days a... | correct | D7 simulation: 0.5 |
| l12 | `quiz[1].prose` | Daily means: strategy 0.05%, benchmark 0.04%. Beta is 1.2. | correct | A |
| l12 | `quiz[1].widget.answer` | key 0.00504 (tol 0.0003) | correct | A; key recomputed |
| l12 | `quiz[1].widget.accept` | 0.504% a year: $(0.05 - 1.2 \times 0.04) \times 252$ | correct | A |
| l12 | `quiz[1].widget.wrong.excess` | slip excess = 0.0252 (tol 0.0005) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| l12 | `quiz[1].feedback.correct` | About 0.5% a year: most of the return is beta. | correct | A |
| l12 | `quiz[1].feedback.generic` | Not quite right. Mean minus beta times the benchmark's mean, times 252. | correct | A |
| l12 | `quiz[1].feedback.byKey.excess` | That subtracts the benchmark once. Beta is 1.2, so subtract 1.2 times it. | correct | A |
| l12 | `quiz[1].explain.text` | $0.05 - 1.2 \times 0.04 = 0.002\%$ a day, times 252 is 0.504% a year. Most of the return is beta. | correct | A |
| l12 | `quiz[2].prose` | A strategy is active on 200 days and makes money on 110 of them. It is flat on 52 more days. | correct | A options |
| l12 | `quiz[2].widget.options.a` | KEY: 0.55 | correct | A options |
| l12 | `quiz[2].widget.options.b` | wrong option: 0.44 | correct | A options |
| l12 | `quiz[2].widget.options.b.why` | You divided by all 252 days. Flat days are left out. | correct | A options |
| l12 | `quiz[2].widget.options.c` | wrong option: 0.64 | correct | A options |
| l12 | `quiz[2].widget.options.c.why` | You counted the flat days as hits: 162 of 252. | correct | A options |
| l12 | `quiz[2].widget.options.d` | wrong option: 1.22 | correct | A options |
| l12 | `quiz[2].widget.options.d.why` | You divided hits by misses: 110 over 90. Use hits over active days: 110 over 200. | correct | A options |
| l12 | `quiz[2].feedback.correct` | 110 of 200 active days. | correct | A options |
| l12 | `quiz[2].feedback.generic` | Not quite right. Hits over active days. | correct | A options |
| l12 | `quiz[2].explain.text` | $110/200 = 0.55$. The 52 flat days are neither hits nor misses. | correct | A options |
| l12 | `quiz[3].prose` | A report compares a strategy's gross equity curve with buy and hold net of its entry cost. | correct | restates s5 |
| l12 | `quiz[3].widget.options.a` | KEY: The strategy pays no costs in the comparison while the benchmark does, which flatters the strategy. | correct | restates s5 |
| l12 | `quiz[3].widget.options.b` | wrong option: Nothing: the benchmark should always pay costs. | correct | restates s5 |
| l12 | `quiz[3].widget.options.b.why` | It should, and so should the strategy. Compare both net. | correct | restates s5 |
| l12 | `quiz[3].widget.options.c` | wrong option: Buy and hold should be gross too, so it is fair the other way. | correct | restates s5 |
| l12 | `quiz[3].widget.options.c.why` | Both gross hides the strategy's much larger cost bill. | correct | restates s5 |
| l12 | `quiz[3].widget.options.d` | wrong option: Benchmarks never trade. | correct | restates s5 |
| l12 | `quiz[3].widget.options.d.why` | Buy and hold trades once, at the entry. | correct | restates s5 |
| l12 | `quiz[3].feedback.correct` | Net against net. | correct | restates s5 |
| l12 | `quiz[3].feedback.generic` | Not quite right. Who pays costs in this comparison? | correct | restates s5 |
| l12 | `quiz[3].explain.text` | The strategy trades every day and the benchmark once. Leaving the strategy's costs out hides the largest di... | correct | restates s5 |
| l12 | `summary.ideas[0]` | The benchmark is the simplest thing done with the same money, data and costs: here, buy and hold of the share. | correct | restates s1 to s7 |
| l12 | `summary.ideas[1]` | Beta is the slope of the strategy's daily returns on the benchmark's; alpha is the annualised intercept, wh... | correct | restates s1 to s7 |
| l12 | `summary.ideas[2]` | A tear sheet leads with net Sharpe against the benchmark's, maximum drawdown and beta. | correct | restates s1 to s7 |
| l12 | `summary.formula` | \beta = \frac{\text{Cov}(r, b)}{Var(b)}, \qquad \alpha = 252\,(\bar r - \beta\,\bar b) / Hit rate counts on... | correct | restates s1 to s7 |
| l12 | `summary.trap` | A high Sharpe whose beta explains it is the market's return, not the strategy's skill. | correct | restates s1 to s7 |
| review-1 | `items[0].prose` | `run_loop` runs over 250 daily bars. At each bar it hands `decide` the history `bars.iloc[: t + 1]`. | correct | A: 250 x 251 / 2 |
| review-1 | `items[0].widget.answer` | key 31375 (tol 0) | correct | A: 250 x 251 / 2; key recomputed |
| review-1 | `items[0].widget.accept` | 31,375: 1 + 2 + ... + 250 = 250 × 251 / 2. | correct | A: 250 x 251 / 2 |
| review-1 | `items[0].widget.wrong.n` | slip n = 250 (tol 0) | correct | A: 250 x 251 / 2; slip recomputed from its named mistake; window clear of the key (B) |
| review-1 | `items[0].widget.wrong.sq` | slip sq = 62500 (tol 0) | correct | A: 250 x 251 / 2; slip recomputed from its named mistake; window clear of the key (B) |
| review-1 | `items[0].widget.wrong.off` | slip off = 31125 (tol 0) | correct | A: 250 x 251 / 2; slip recomputed from its named mistake; window clear of the key (B) |
| review-1 | `items[0].feedback.correct` | 31,375 rows: the loop's work grows with the square of the history. | correct | A: 250 x 251 / 2 |
| review-1 | `items[0].feedback.generic` | Not quite right. Call $t$ hands over $t + 1$ rows; add them up. | correct | A: 250 x 251 / 2 |
| review-1 | `items[0].feedback.byKey.n` | 250 is the number of calls. Each call hands over more rows than the last. | correct | A: 250 x 251 / 2 |
| review-1 | `items[0].feedback.byKey.sq` | That counts 250 rows on every call. The first call sees 1 row, the last 250. | correct | A: 250 x 251 / 2 |
| review-1 | `items[0].feedback.byKey.off` | That adds 0 to 249. Bar $t$'s history includes bar $t$, so the counts run 1 to 250. | correct | A: 250 x 251 / 2 |
| review-1 | `items[0].explain.text` | The sizes are 1, 2, ..., 250, which sum to $250 \times 251 / 2 = 31{,}375$. That is why the loop is slow on... | correct | A: 250 x 251 / 2 |
| review-1 | `items[1].prose` | Four candidate vectorised momentum rules with a 5-day lookback, meant to match the event loop. | correct | pandas documentation; C: pct_change(-5) = c_t / c_(t+5) - 1 (fix-pass) |
| review-1 | `items[1].widget.options.right` | KEY: `np.sign(close.pct_change(5)).fillna(0)` | correct | pandas documentation; C: pct_change(-5) = c_t / c_(t+5) - 1 (fix-pass) |
| review-1 | `items[1].widget.options.shift` | wrong option: `np.sign(close.pct_change(5).shift(-1)).fillna(0)` | correct | pandas documentation; C: pct_change(-5) = c_t / c_(t+5) - 1 (fix-pass) |
| review-1 | `items[1].widget.options.shift.why` | `shift(-1)` moves tomorrow's value up to today. The loop cannot see tomorrow, so the two disagree wherever ... | correct | pandas documentation; C: pct_change(-5) = c_t / c_(t+5) - 1 (fix-pass) |
| review-1 | `items[1].widget.options.neg` | wrong option: `np.sign(close.pct_change(-5)).fillna(0)` | correct | pandas documentation; C: pct_change(-5) = c_t / c_(t+5) - 1 (fix-pass) |
| review-1 | `items[1].widget.options.neg.why` | `pct_change(-5)` is today's close over the close five bars ahead, minus 1. That reads the future, which the... | correct | pandas documentation; C: pct_change(-5) = c_t / c_(t+5) - 1 (fix-pass) |
| review-1 | `items[1].widget.options.nan` | wrong option: `np.sign(close.pct_change(5))` | correct | pandas documentation; C: pct_change(-5) = c_t / c_(t+5) - 1 (fix-pass) |
| review-1 | `items[1].widget.options.nan.why` | Without `fillna(0)` the first five targets are NaN, where the loop returns 0. | correct | pandas documentation; C: pct_change(-5) = c_t / c_(t+5) - 1 (fix-pass) |
| review-1 | `items[1].feedback.correct` | A trailing return, NaN filled with 0. | correct | pandas documentation; C: pct_change(-5) = c_t / c_(t+5) - 1 (fix-pass) |
| review-1 | `items[1].feedback.generic` | Not quite right. Find the rule that uses only bars up to $t$ and has no NaN. | correct | pandas documentation; C: pct_change(-5) = c_t / c_(t+5) - 1 (fix-pass) |
| review-1 | `items[1].explain.text` | Only `np.sign(close.pct_change(5)).fillna(0)` uses bars $t - 5$ to $t$ and fills the warm-up with 0. Two of... | correct | pandas documentation; C: pct_change(-5) = c_t / c_(t+5) - 1 (fix-pass) |
| review-1 | `items[2].prose` | A rule runs after the close on Thursday 14 May. It may use a company's quarterly sales, published on 30 Apr... | correct | point-in-time rule; 14 May 2020 is a Thursday |
| review-1 | `items[2].widget.options.right` | KEY: Thursday's bar and the quarterly sales, but not the May survey | correct | point-in-time rule; 14 May 2020 is a Thursday |
| review-1 | `items[2].widget.options.all` | wrong option: All three: the May survey describes a month that has started | correct | point-in-time rule; 14 May 2020 is a Thursday |
| review-1 | `items[2].widget.options.all.why` | You went by the period the survey covers. It is not published until 1 June, so on 14 May nobody could read it. | correct | point-in-time rule; 14 May 2020 is a Thursday |
| review-1 | `items[2].widget.options.bar` | wrong option: Only Thursday's bar | correct | point-in-time rule; 14 May 2020 is a Thursday |
| review-1 | `items[2].widget.options.bar.why` | The quarterly sales were published on 30 April, two weeks earlier. They are known on 14 May. | correct | point-in-time rule; 14 May 2020 is a Thursday |
| review-1 | `items[2].feedback.correct` | Known by then is what counts. | correct | point-in-time rule; 14 May 2020 is a Thursday |
| review-1 | `items[2].feedback.generic` | Not quite right. For each input, ask when it was published. | correct | point-in-time rule; 14 May 2020 is a Thursday |
| review-1 | `items[2].explain.text` | A value is usable when it is published, not when the period it describes happens. The sales came out on 30 ... | correct | point-in-time rule; 14 May 2020 is a Thursday |
| review-1 | `items[3].prose` | A bar from a download: open 101.50, high 101.20, low 100.40, close 100.90, volume 1,850,000. | correct | body is 100.90 to 101.50; high 101.20 inside it |
| review-1 | `items[3].widget.options.right` | KEY: `"high-below-body"` | correct | body is 100.90 to 101.50; high 101.20 inside it |
| review-1 | `items[3].widget.options.low` | wrong option: `"low-above-body"` | correct | body is 100.90 to 101.50; high 101.20 inside it |
| review-1 | `items[3].widget.options.low.why` | The low, 100.40, is below both the open and the close. It passes. | correct | body is 100.90 to 101.50; high 101.20 inside it |
| review-1 | `items[3].widget.options.none` | wrong option: None: the high is above the close | correct | body is 100.90 to 101.50; high 101.20 inside it |
| review-1 | `items[3].widget.options.none.why` | You compared the high with the close only. The open, 101.50, is above the high, which no trade can do. | correct | body is 100.90 to 101.50; high 101.20 inside it |
| review-1 | `items[3].feedback.correct` | The open is above the high. | correct | body is 100.90 to 101.50; high 101.20 inside it |
| review-1 | `items[3].feedback.generic` | Not quite right. Compare the high with both the open and the close. | correct | body is 100.90 to 101.50; high 101.20 inside it |
| review-1 | `items[3].explain.text` | The body runs from 100.90 to 101.50. A high of 101.20 sits inside it, so the bar is impossible. Checking ag... | correct | body is 100.90 to 101.50; high 101.20 inside it |
| review-1 | `items[4].prose` | A cache keyed by ticker only starts empty. Requests, in order: MSFT 2020 to 2022, AAPL 2019 to 2023, MSFT 2... | correct | restates l2 s6 |
| review-1 | `items[4].widget.options.right` | KEY: The 2020 to 2022 MSFT file, with no download | correct | restates l2 s6 |
| review-1 | `items[4].widget.options.fresh` | wrong option: A fresh 2018 to 2023 download | correct | restates l2 s6 |
| review-1 | `items[4].widget.options.fresh.why` | The cache finds `MSFT.csv` and returns it before the network is asked. Dates are not in the key. | correct | restates l2 s6 |
| review-1 | `items[4].widget.options.error` | wrong option: An error, because the file starts in 2020 | correct | restates l2 s6 |
| review-1 | `items[4].widget.options.error.why` | Nothing compares the dates: the file name matched, so it is served silently. | correct | restates l2 s6 |
| review-1 | `items[4].feedback.correct` | A stale file answers a wider question. | correct | restates l2 s6 |
| review-1 | `items[4].feedback.generic` | Not quite right. Ask what the file name holds. | correct | restates l2 s6 |
| review-1 | `items[4].explain.text` | Keyed by ticker alone, `MSFT.csv` answers every MSFT request with the range cached first. The backtest sile... | correct | restates l2 s6 |
| review-1 | `items[5].prose` | A signal of −0.25 with `max_units = 8_000`. The engine holds 1,000 shares. | correct | A |
| review-1 | `items[5].widget.answer` | key -3000 (tol 0) | correct | A; key recomputed |
| review-1 | `items[5].widget.accept` | −3,000: target −2,000 minus the 1,000 held. | correct | A |
| review-1 | `items[5].widget.wrong.target` | slip target = -2000 (tol 0) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| review-1 | `items[5].widget.wrong.add` | slip add = -1000 (tol 0) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| review-1 | `items[5].widget.wrong.sign` | slip sign = 3000 (tol 0) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| review-1 | `items[5].feedback.correct` | Sell 3,000: close the long and open a 2,000 short. | correct | A |
| review-1 | `items[5].feedback.generic` | Not quite right. Find the target, then subtract the holding. | correct | A |
| review-1 | `items[5].feedback.byKey.target` | −2,000 is the target. The 1,000 long must be sold too. | correct | A |
| review-1 | `items[5].feedback.byKey.add` | You added the holding to the target. Subtract it. | correct | A |
| review-1 | `items[5].feedback.byKey.sign` | The target is −2,000 and the engine holds +1,000, so the order is −2,000 − 1,000 = −3,000, a sale. A positi... | correct | A |
| review-1 | `items[5].explain.text` | The target is $-0.25 \times 8{,}000 = -2{,}000$ shares. The order is $-2{,}000 - 1{,}000 = -3{,}000$. | correct | A |
| review-1 | `items[6].prose` | A desk adds a rule: halve every position on days when the market's volatility is above 30%. Research's sign... | correct | restates l3 s8 |
| review-1 | `items[6].widget.options.right` | KEY: In the target layer, between the signal and the order | correct | restates l3 s8 |
| review-1 | `items[6].widget.options.signal` | wrong option: Inside `momentum_signal` | correct | restates l3 s8 |
| review-1 | `items[6].widget.options.signal.why` | That mixes a risk rule into research's opinion. The research log would then show a view nobody holds. | correct | restates l3 s8 |
| review-1 | `items[6].widget.options.order` | wrong option: In `orders_from_targets`, by halving each order | correct | restates l3 s8 |
| review-1 | `items[6].widget.options.order.why` | Halving orders does not halve the holding: over several days the position still reaches the full target. | correct | restates l3 s8 |
| review-1 | `items[6].feedback.correct` | Sizing and limits edit the target. | correct | restates l3 s8 |
| review-1 | `items[6].feedback.generic` | Not quite right. Ask which layer says how much we hold. | correct | restates l3 s8 |
| review-1 | `items[6].explain.text` | A rule about how much to hold edits the target. The signal stays research's view, and the order layer still... | correct | restates l3 s8 |
| review-1 | `items[7].prose` | A flat account with £12,000 cash sells short 150 shares at £40.00 with a £1.50 fee. The day closes at £39.20. | correct | A |
| review-1 | `items[7].widget.answer` | key 12118.5 (tol 0.005) | correct | A; key recomputed |
| review-1 | `items[7].widget.accept` | £12,118.50: cash 17,998.50 minus 150 × 39.20. | correct | A |
| review-1 | `items[7].widget.wrong.cash` | slip cash = 17998.5 (tol 0.005) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| review-1 | `items[7].widget.wrong.long` | slip long = 23878.5 (tol 0.005) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| review-1 | `items[7].widget.wrong.fill` | slip fill = 11998.5 (tol 0.005) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| review-1 | `items[7].feedback.correct` | £12,118.50: the 80p fall made the short £120, less the fee. | correct | A |
| review-1 | `items[7].feedback.generic` | Not quite right. Cash = 12,000 + 6,000 − 1.50; then add −150 × 39.20. | correct | A |
| review-1 | `items[7].feedback.byKey.cash` | That is the cash alone. The account owes 150 shares, worth −£5,880 at the close. | correct | A |
| review-1 | `items[7].feedback.byKey.long` | You added the shares owed to the cash. A short owes 150 shares, so they count as −£5,880. | correct | A |
| review-1 | `items[7].feedback.byKey.fill` | That marks at the fill price. The day's equity uses the close, £39.20. | correct | A |
| review-1 | `items[7].explain.text` | Cash rises to £17,998.50 and shares go to −150. At £39.20 the shares owed are worth −£5,880, so equity is £... | correct | A |
| review-1 | `items[8].prose` | An engine's equity curve tracks the broker's closely, but sits £3 higher after every trade, and the gap onl... | correct | restates l4 s9 |
| review-1 | `items[8].widget.options.right` | KEY: `self.cash -= qty * price`, with the cost left out | correct | restates l4 s9 |
| review-1 | `items[8].widget.options.sign` | wrong option: `self.cash += qty * price + cost` | correct | restates l4 s9 |
| review-1 | `items[8].widget.options.sign.why` | A wrong sign on the trade would move cash by twice the trade's value, thousands of pounds, not £3. | correct | restates l4 s9 |
| review-1 | `items[8].widget.options.shares` | wrong option: `self.shares += qty` | correct | restates l4 s9 |
| review-1 | `items[8].widget.options.shares.why` | A wrong share count would show up as P&L that follows the price, not a steady £3 a trade. | correct | restates l4 s9 |
| review-1 | `items[8].widget.options.mark` | wrong option: `return self.cash + self.shares * price` | correct | restates l4 s9 |
| review-1 | `items[8].widget.options.mark.why` | Marking is the same with or without fees. The gap appears only when a trade happens. | correct | restates l4 s9 |
| review-1 | `items[8].feedback.correct` | The cost never reaches cash. | correct | restates l4 s9 |
| review-1 | `items[8].feedback.generic` | Not quite right. The gap is exactly one fee per trade. | correct | restates l4 s9 |
| review-1 | `items[8].explain.text` | A gap of exactly one fee per trade means the cost is computed but never taken from cash. The curve looks ri... | correct | restates l4 s9 |
| review-2 | `items[0].prose` | At Thursday's close a rule decides to sell 500 shares. Friday opens at £48.30 and closes at £48.90. | correct | A |
| review-2 | `items[0].widget.answer` | key 24150 (tol 0.5) | correct | A; key recomputed |
| review-2 | `items[0].widget.accept` | £24,150: $500 \times 48.30$, Friday's open. | correct | A |
| review-2 | `items[0].widget.wrong.close` | slip close = 24450 (tol 0.5) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| review-2 | `items[0].feedback.correct` | The sale fills at Friday's open. | correct | A |
| review-2 | `items[0].feedback.generic` | Not quite right. Which price is the first after Thursday's close? | correct | A |
| review-2 | `items[0].feedback.byKey.close` | You filled at Friday's close. The order fills at the first price after it exists, Friday's open. | correct | A |
| review-2 | `items[0].explain.text` | Thursday's order trades at Friday's open, £48.30, so it brings in £24,150. Friday's close comes after the f... | correct | A |
| review-2 | `items[1].prose` | A buy of 800 shares at £60.00. Commission £0.005 a share, minimum £1; half spread 3 bp. | correct | A |
| review-2 | `items[1].widget.answer` | key 18.4 (tol 0.005) | correct | A; key recomputed |
| review-2 | `items[1].widget.accept` | £18.40: $4 + 48{,}000 \times 0.0003$. | correct | A |
| review-2 | `items[1].widget.wrong.full` | slip full = 32.8 (tol 0.005) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| review-2 | `items[1].widget.wrong.min` | slip min = 15.4 (tol 0.005) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| review-2 | `items[1].feedback.correct` | £4.00 commission and £14.40 spread. | correct | A |
| review-2 | `items[1].feedback.generic` | Not quite right. Commission per share, then 3 bp of the traded value. | correct | A |
| review-2 | `items[1].feedback.byKey.full` | You charged 6 bp, the whole spread. One fill crosses half of it. | correct | A |
| review-2 | `items[1].feedback.byKey.min` | You charged the £1 minimum, but $800 \times 0.005 = £4$ is above it. | correct | A |
| review-2 | `items[1].explain.text` | Commission is $800 \times 0.005 = £4$. The traded value is £48,000 and 3 bp of it is £14.40. | correct | A |
| review-2 | `items[2].prose` | An order of 72,000 shares in a share that trades 800,000 a day. Daily volatility is 1.5% and $c = 1$. | correct | A |
| review-2 | `items[2].widget.answer` | key 45 (tol 0.05) | correct | A; key recomputed |
| review-2 | `items[2].widget.accept` | 45 bp: $0.015 \times \sqrt{0.09} \times 10^4$. | correct | A |
| review-2 | `items[2].widget.wrong.linear` | slip linear = 13.5 (tol 0.05) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| review-2 | `items[2].widget.wrong.pct` | slip pct = 450 (tol 0.5) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| review-2 | `items[2].feedback.correct` | 45 bp. | correct | A |
| review-2 | `items[2].feedback.generic` | Not quite right. $Q/V = 0.09$; use its square root. | correct | A |
| review-2 | `items[2].feedback.byKey.linear` | You used $Q/V = 0.09$ without the square root. | correct | A |
| review-2 | `items[2].feedback.byKey.pct` | You used 9 for $Q/V$ instead of 0.09. | correct | A |
| review-2 | `items[2].explain.text` | $Q/V = 72{,}000 / 800{,}000 = 0.09$ and $\sqrt{0.09} = 0.3$. So the impact is $0.015 \times 0.3 = 0.0045$, ... | correct | A |
| review-2 | `items[3].prose` | An engine reads `close.shift(-1)` only from row 300 on; before that it is honest. A colleague's test runs `... | correct | C: late_engine passes cuts 100 and 200, fails 333 |
| review-2 | `items[3].widget.options.pass` | KEY: It passes: every row it compares, before row 200, is honest | correct | C: late_engine passes cuts 100 and 200, fails 333 |
| review-2 | `items[3].widget.options.fail` | wrong option: It fails at cut 200, where the leak shows in the target | correct | C: late_engine passes cuts 100 and 200, fails 333 |
| review-2 | `items[3].widget.options.fail.why` | You expected the leak to reach back. Rows before 200 never read the future, so both runs agree there. | correct | C: late_engine passes cuts 100 and 200, fails 333 |
| review-2 | `items[3].widget.options.noise` | wrong option: It fails in the noise form, which replaces every row after the cut | correct | C: late_engine passes cuts 100 and 200, fails 333 |
| review-2 | `items[3].widget.options.noise.why` | You expected the noise to reach the leak. Both forms compare only rows before the cut, and those rows are h... | correct | C: late_engine passes cuts 100 and 200, fails 333 |
| review-2 | `items[3].feedback.correct` | A leak that starts late passes early cuts. | correct | C: late_engine passes cuts 100 and 200, fails 333 |
| review-2 | `items[3].feedback.generic` | Not quite right. Which rows does each cut compare? | correct | C: late_engine passes cuts 100 and 200, fails 333 |
| review-2 | `items[3].explain.text` | Each cut compares only the rows before it, and every row before 300 is honest. Cuts at 100 and 200 both pas... | correct | C: late_engine passes cuts 100 and 200, fails 333 |
| review-2 | `items[4].prose` | A slow rule keeps the same target on 200 of its 250 days. | correct | A |
| review-2 | `items[4].widget.answer` | key 0 (tol 0.005) | correct | A; key recomputed |
| review-2 | `items[4].widget.accept` | £0: an order of 0 shares is never sent. | correct | A |
| review-2 | `items[4].widget.wrong.min` | slip min = 200 (tol 0.005) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| review-2 | `items[4].feedback.correct` | No trade, no cost. | correct | A |
| review-2 | `items[4].feedback.generic` | Not quite right. What order does an unchanged target make? | correct | A |
| review-2 | `items[4].feedback.byKey.min` | You charged the minimum on days with no order. Nothing is sent, so nothing is charged. | correct | A |
| review-2 | `items[4].explain.text` | An unchanged target gives an order of 0. `trade_cost(0, p)` is 0, so the minimum never applies. | correct | A |
| review-2 | `items[5].prose` | A buy of 180,000 shares arrives on a day that trades 1,200,000. A careful engine fills at most 10% of each ... | correct | A |
| review-2 | `items[5].widget.answer` | key 20000 (tol 0) | correct | A; key recomputed |
| review-2 | `items[5].widget.accept` | 20,000: 120,000 on day 1, 40,000 on day 2. | correct | A |
| review-2 | `items[5].widget.wrong.one` | slip one = 60000 (tol 0) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| review-2 | `items[5].widget.wrong.none` | slip none = 0 (tol 0) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| review-2 | `items[5].feedback.correct` | 120,000 then 40,000: 20,000 still to buy. | correct | A |
| review-2 | `items[5].feedback.generic` | Not quite right. Take 10% of each day's volume, one day at a time. | correct | A |
| review-2 | `items[5].feedback.byKey.one` | That is what is left after the first day. The second day fills 10% of 400,000, another 40,000. | correct | A |
| review-2 | `items[5].feedback.byKey.none` | You filled the rest on day 2. Its cap is 40,000, not 60,000. | correct | A |
| review-2 | `items[5].explain.text` | Day 1 fills 10% of 1,200,000, which is 120,000, and leaves 60,000. Day 2 fills 10% of 400,000, which is 40,... | correct | A |
| review-2 | `items[6].prose` | A rule made £120,000 gross over five years, paid £20,000 commission and traded £400m of shares. | correct | A |
| review-2 | `items[6].widget.answer` | key 2.5 (tol 0.01) | correct | A; key recomputed |
| review-2 | `items[6].widget.accept` | 2.5 bp: $(120{,}000 - 20{,}000) / 400{,}000{,}000 \times 10^4$. | correct | A |
| review-2 | `items[6].widget.wrong.no-comm` | slip no-comm = 3 (tol 0.01) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| review-2 | `items[6].feedback.correct` | 2.5 bp of edge per £ traded, after commission. | correct | A |
| review-2 | `items[6].feedback.generic` | Not quite right. Take off the commission, then divide by the traded value. | correct | A |
| review-2 | `items[6].feedback.byKey.no-comm` | You left the commission in. It is paid whatever the spread. | correct | A |
| review-2 | `items[6].explain.text` | After commission the rule kept £100,000 on £400m traded, 0.00025 of it, which is 2.5 bp. A wider half sprea... | correct | A |
| review-2 | `items[7].prose` | Four engines, four bugs. | correct | restates l8 s8 |
| review-2 | `items[7].widget.options.vol` | KEY: Positions scaled by `close.pct_change().std()` over the whole series | correct | restates l8 s8 |
| review-2 | `items[7].widget.options.centre` | KEY: A signal from a centred rolling mean | correct | restates l8 s8 |
| review-2 | `items[7].widget.options.cost` | wrong option: Costs added to cash instead of taken off | correct | restates l8 s8 |
| review-2 | `items[7].widget.options.cost.why` | You treated a cost bug as look-ahead. It reads no later rows, so cutting the data changes nothing. | correct | restates l8 s8 |
| review-2 | `items[7].widget.options.close` | wrong option: Fills at the close of the signal bar | correct | restates l8 s8 |
| review-2 | `items[7].widget.options.close.why` | You treated an optimistic fill as look-ahead. It reads only row $t$; l5's fill rule guards against it. | correct | restates l8 s8 |
| review-2 | `items[7].feedback.correct` | The check catches reads of later rows, and nothing else. | correct | restates l8 s8 |
| review-2 | `items[7].feedback.generic` | Not quite right. Which bugs read rows after $t$? | correct | restates l8 s8 |
| review-2 | `items[7].explain.text` | A full-sample vol and a centred window both read rows after $t$, so a cut changes earlier rows. The other t... | correct | restates l8 s8 |
| review-2 | `items[8].prose` | On `make_bars()`, `signal.shift(1) * r` gives a Sharpe of 0.82 and `signal * r` gives 20.38. Filled at the ... | correct | C figures; D9 |
| review-2 | `items[8].widget.options.overnight` | KEY: The overnight half of each move is paid, not earned | correct | C figures; D9 |
| review-2 | `items[8].widget.options.costs` | wrong option: The engine charges commission and spread | correct | C figures; D9 |
| review-2 | `items[8].widget.options.costs.why` | You blamed costs. These figures are all before costs. | correct | C figures; D9 |
| review-2 | `items[8].widget.options.leak` | wrong option: The engine still leaks a little of the future | correct | C figures; D9 |
| review-2 | `items[8].widget.options.leak.why` | You suspected a leak. The next-open fill is the most honest of the three; it is lower because it trades later. | correct | C figures; D9 |
| review-2 | `items[8].feedback.correct` | Trading later gives up the part of the move that has already happened. | correct | C figures; D9 |
| review-2 | `items[8].feedback.generic` | Not quite right. What happens between the close and the next open? | correct | C figures; D9 |
| review-2 | `items[8].explain.text` | In `make_bars()` half of each move is overnight. By the open the price has moved towards the next close, so... | correct | C figures; D9 |
| review-3 | `items[0].prose` | A fund's monthly returns have mean 1.2% and sd 4%. | correct | A |
| review-3 | `items[0].widget.answer` | key 1.0392 (tol 0.006) | correct | A; key recomputed |
| review-3 | `items[0].widget.accept` | 1.04 ($0.3 \times \sqrt{12}$) | correct | A |
| review-3 | `items[0].widget.wrong.x12` | slip x12 = 3.6 (tol 0.02) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| review-3 | `items[0].widget.wrong.x252` | slip x252 = 4.76 (tol 0.05) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| review-3 | `items[0].feedback.correct` | 1.04. | correct | A |
| review-3 | `items[0].feedback.generic` | Not quite right. Monthly ratio times $\sqrt{12}$. | correct | A |
| review-3 | `items[0].feedback.byKey.x12` | You multiplied by 12. The sd grows with $\sqrt{12}$, so the ratio does too. | correct | A |
| review-3 | `items[0].feedback.byKey.x252` | You used the daily factor on monthly data. | correct | A |
| review-3 | `items[0].explain.text` | $1.2/4 = 0.3$ a month; twelve months a year gives $0.3 \times 3.46 = 1.04$. | correct | A |
| review-3 | `items[1].prose` | Equity at five month-ends: £100k, £130k, £117k, £140k, £98k. | correct | A |
| review-3 | `items[1].widget.answer` | key -0.3 (tol 0.001) | correct | A; key recomputed |
| review-3 | `items[1].widget.accept` | −30% (£140k to £98k) | correct | A |
| review-3 | `items[1].widget.wrong.first` | slip first = -0.1 (tol 0.001) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| review-3 | `items[1].widget.wrong.range` | slip range = -0.2462 (tol 0.002) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| review-3 | `items[1].widget.wrong.pos` | slip pos = 0.3 (tol 0.001) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| review-3 | `items[1].feedback.correct` | −30%, from £140k to £98k. | correct | A |
| review-3 | `items[1].feedback.generic` | Not quite right. Measure each fall from the highest value before it. | correct | A |
| review-3 | `items[1].feedback.byKey.first` | That is the first fall, from £130k. A deeper one comes later. | correct | A |
| review-3 | `items[1].feedback.byKey.range` | You compared the last value with the first high. Use the running peak, £140k. | correct | A |
| review-3 | `items[1].feedback.byKey.pos` | Right size; the course writes drawdowns as negative. | correct | A |
| review-3 | `items[1].explain.text` | The running peak reaches £140k before the fall to £98k: $98/140 - 1 = -0.30$. The fall from £130k to £117k ... | correct | A |
| review-3 | `items[2].prose` | A rule has a gross Sharpe ratio of 1.2 and volatility of 12% a year. Its turnover is 0.5 a day and each uni... | correct | A: 1.2 - 6.3/12 |
| review-3 | `items[2].widget.answer` | key 0.675 (tol 0.006) | correct | A: 1.2 - 6.3/12; key recomputed |
| review-3 | `items[2].widget.accept` | 0.68: drag $0.5 \times 252 \times 0.0005 = 6.3\%$, and $1.2 - 6.3/12$ | correct | A: 1.2 - 6.3/12 |
| review-3 | `items[2].widget.wrong.flip` | slip flip = 0.9375 (tol 0.006) | correct | A: 1.2 - 6.3/12; slip recomputed from its named mistake; window clear of the key (B) |
| review-3 | `items[2].widget.wrong.daily` | slip daily = 1.198 (tol 0.003) | correct | A: 1.2 - 6.3/12; slip recomputed from its named mistake; window clear of the key (B) |
| review-3 | `items[2].feedback.correct` | 0.68: costs take 0.53 off the Sharpe. | correct | A: 1.2 - 6.3/12 |
| review-3 | `items[2].feedback.generic` | Not quite right. Yearly drag over yearly volatility is the fall in Sharpe. | correct | A: 1.2 - 6.3/12 |
| review-3 | `items[2].feedback.byKey.flip` | You halved the turnover. 0.5 is already the two-sided figure. | correct | A: 1.2 - 6.3/12 |
| review-3 | `items[2].feedback.byKey.daily` | You took one day's cost off. Drag is a yearly number: multiply by 252. | correct | A: 1.2 - 6.3/12 |
| review-3 | `items[2].explain.text` | The drag is $0.5 \times 252 \times 0.0005 = 6.3\%$ a year. Dividing by the 12% volatility gives 0.525 off t... | correct | A: 1.2 - 6.3/12 |
| review-3 | `items[3].prose` | Regressing a strategy's daily returns on the index's gives intercept 0.012% and slope 0.8. | correct | A |
| review-3 | `items[3].widget.answer` | key 0.03024 (tol 0.0006) | correct | A; key recomputed |
| review-3 | `items[3].widget.accept` | 3.0% ($0.012 \times 252$) | correct | A |
| review-3 | `items[3].widget.wrong.daily` | slip daily = 0.00012 (tol 0.0002) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| review-3 | `items[3].widget.wrong.root` | slip root = 0.0019 (tol 0.0002) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| review-3 | `items[3].feedback.correct` | 3.0% a year. | correct | A |
| review-3 | `items[3].feedback.generic` | Not quite right. Alpha is the intercept, a daily figure: annualise it. | correct | A |
| review-3 | `items[3].feedback.byKey.daily` | That is alpha per day. Multiply by 252. | correct | A |
| review-3 | `items[3].feedback.byKey.root` | You multiplied by $\sqrt{252}$. A mean scales by 252, not by its root. | correct | A |
| review-3 | `items[3].explain.text` | Alpha is the intercept, annualised: $0.012\% \times 252 = 3.0\%$ a year. The slope, beta, has already taken... | correct | A |
| review-3 | `items[4].prose` | Two strategies have exactly the same daily returns over a year, in a different order. In B the losing days ... | correct | D5 |
| review-3 | `items[4].widget.options.a` | KEY: Same Sharpe ratio, B has the deeper maximum drawdown. | correct | D5 |
| review-3 | `items[4].widget.options.b` | wrong option: B has the lower Sharpe ratio, because its losses cluster. | correct | D5 |
| review-3 | `items[4].widget.options.b.why` | The Sharpe uses only the mean and sd of the returns, which the order does not change. | correct | D5 |
| review-3 | `items[4].widget.options.c` | wrong option: Same Sharpe and same drawdown, since the returns are the same. | correct | D5 |
| review-3 | `items[4].widget.options.c.why` | Drawdown depends on the path. A run of losses compounds into one deep fall. | correct | D5 |
| review-3 | `items[4].widget.options.d` | wrong option: B ends lower, because losses compound. | correct | D5 |
| review-3 | `items[4].widget.options.d.why` | Multiplication does not care about order: the final value is the same. | correct | D5 |
| review-3 | `items[4].feedback.correct` | Order changes drawdown, not Sharpe or the final value. | correct | D5 |
| review-3 | `items[4].feedback.generic` | Not quite right. Which numbers depend on the order of returns? | correct | D5 |
| review-3 | `items[4].explain.text` | The mean, the sd and the product of $(1 + r)$ ignore order. The running peak does not: a run of losses comp... | correct | D5 |
| review-3 | `items[5].prose` | A backtest on three years of daily data shows an annualised Sharpe ratio of 0.9. Use Lo's standard error. | correct | A by Lo (2002), The Statistics of Sharpe Ratios, IID case |
| review-3 | `items[5].widget.answer` | key 0.5778 (tol 0.01) | correct | A by Lo (2002), The Statistics of Sharpe Ratios, IID case; key recomputed |
| review-3 | `items[5].widget.accept` | 0.58 ($\sqrt{(1 + 0.9^2/504)/3}$); 0.9 is only about 1.6 errors from 0 | correct | A by Lo (2002), The Statistics of Sharpe Ratios, IID case |
| review-3 | `items[5].widget.wrong.yearly` | slip yearly = 0.684 (tol 0.01) | correct | A by Lo (2002), The Statistics of Sharpe Ratios, IID case; slip recomputed from its named mistake; window clear of the key (B) |
| review-3 | `items[5].widget.wrong.days` | slip days = 0.0364 (tol 0.005) | correct | A by Lo (2002), The Statistics of Sharpe Ratios, IID case; slip recomputed from its named mistake; window clear of the key (B) |
| review-3 | `items[5].feedback.correct` | About 0.58: 0.9 is 1.6 errors from zero. | correct | A by Lo (2002), The Statistics of Sharpe Ratios, IID case |
| review-3 | `items[5].feedback.generic` | Not quite right. With daily data the error is about $1/\sqrt{\text{years}}$. | correct | A by Lo (2002), The Statistics of Sharpe Ratios, IID case |
| review-3 | `items[5].feedback.byKey.yearly` | You treated the data as three yearly returns. They are 756 daily ones. | correct | A by Lo (2002), The Statistics of Sharpe Ratios, IID case |
| review-3 | `items[5].feedback.byKey.days` | That is the per-day error. Annualise it: multiply by $\sqrt{252}$. | correct | A by Lo (2002), The Statistics of Sharpe Ratios, IID case |
| review-3 | `items[5].explain.text` | The daily Sharpe is $0.9/\sqrt{252} = 0.057$, so $SE = \sqrt{(1 + 0.057^2/2)/756} \times \sqrt{252} = 0.58$... | correct | A by Lo (2002), The Statistics of Sharpe Ratios, IID case |
| review-3 | `items[6].prose` | A strategy turns £1m into £1.5m over four years of daily data (1,008 returns). Its maximum drawdown is −25%. | correct | A |
| review-3 | `items[6].widget.answer` | key 0.4267 (tol 0.006) | correct | A; key recomputed |
| review-3 | `items[6].widget.accept` | 0.43 (CAGR $1.5^{1/4} - 1 = 10.7\%$, over 0.25) | correct | A |
| review-3 | `items[6].widget.wrong.simple` | slip simple = 0.5 (tol 0.006) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| review-3 | `items[6].widget.wrong.total` | slip total = 2.0 (tol 0.01) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| review-3 | `items[6].feedback.correct` | CAGR 10.7%, Calmar 0.43. | correct | A |
| review-3 | `items[6].feedback.generic` | Not quite right. Compound the growth to a yearly rate first. | correct | A |
| review-3 | `items[6].feedback.byKey.simple` | You divided 50% by 4 years. Growth compounds: $1.5^{1/4} - 1 = 10.7\%$. | correct | A |
| review-3 | `items[6].feedback.byKey.total` | You used the total 50% return. Calmar uses the yearly rate. | correct | A |
| review-3 | `items[6].explain.text` | $1.5^{252/1008} - 1 = 0.1067$ a year, and $0.1067/0.25 = 0.43$. | correct | A |
| review-3 | `items[7].prose` | A report plots a daily-trading strategy's **gross** equity against buy and hold, and says it beat the marke... | correct | C: 7.6% |
| review-3 | `items[7].widget.options.a` | KEY: Compare net with net: costs of about 7.6% a year erase the 6% lead. | correct | C: 7.6% |
| review-3 | `items[7].widget.options.b` | wrong option: Fair enough: buy and hold is shown gross too. | correct | C: 7.6% |
| review-3 | `items[7].widget.options.b.why` | Buy and hold trades once; the strategy trades 1.2 of the book every day. Gross against gross hides that dif... | correct | C: 7.6% |
| review-3 | `items[7].widget.options.c` | wrong option: Costs of 2.5 bp are too small to matter. | correct | C: 7.6% |
| review-3 | `items[7].widget.options.c.why` | Small per trade, large per year: $1.2 \times 252 \times 2.5$ bp is 7.6%. | correct | C: 7.6% |
| review-3 | `items[7].widget.options.d` | wrong option: Add the costs to buy and hold instead. | correct | C: 7.6% |
| review-3 | `items[7].widget.options.d.why` | Buy and hold pays one entry cost. The strategy must pay its own. | correct | C: 7.6% |
| review-3 | `items[7].feedback.correct` | Net against net, and the lead disappears. | correct | C: 7.6% |
| review-3 | `items[7].feedback.generic` | Not quite right. Compute the strategy's yearly cost drag. | correct | C: 7.6% |
| review-3 | `items[7].explain.text` | The drag is $1.2 \times 252 \times 0.00025 = 7.6\%$ a year, more than the 6% lead. Comparing gross with gro... | correct | C: 7.6% |
| review-3 | `items[8].prose` | A rule's daily P&L over ten days: +£40, −£25, 0, +£10, 0, −£5, +£30, 0, −£15, +£20. A 0 is a flat day. | correct | A |
| review-3 | `items[8].widget.answer` | key 0.5714 (tol 0.006) | correct | A; key recomputed |
| review-3 | `items[8].widget.accept` | 0.57 (4 of 7 active days) | correct | A |
| review-3 | `items[8].widget.wrong.all` | slip all = 0.4 (tol 0.002) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| review-3 | `items[8].widget.wrong.flat-hits` | slip flat-hits = 0.7 (tol 0.002) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| review-3 | `items[8].feedback.correct` | 4 of 7 active days. | correct | A |
| review-3 | `items[8].feedback.generic` | Not quite right. Hits over days with a position. | correct | A |
| review-3 | `items[8].feedback.byKey.all` | You divided by all 10 days. Flat days are left out. | correct | A |
| review-3 | `items[8].feedback.byKey.flat-hits` | You counted flat days as hits. | correct | A |
| review-3 | `items[8].explain.text` | Four days made money out of seven with a position: $4/7 = 0.57$. The three flat days are neither hits nor m... | correct | A |
| homework-1 | `items[0].prose` | Join the level's pieces into one engine. At each bar, `decide` sees bars 0 to $t$ and returns a target in s... | correct | C: 14 trades; E mutants reach test 2 (grade-all) |
| homework-1 | `items[0].widget.solution` | solution: return equity | correct | C: 14 trades; E mutants reach test 2 (grade-all); solution passes, starter fails (grade-all --code; l8 under my runs) |
| homework-1 | `items[0].widget.tests` | 8 hidden tests, e.g. [round(x, 2) for x in run_loop_with_portfolio(hand_bars(), lambda h: 100 * up_day(h), ... | correct | C: 14 trades; E mutants reach test 2 (grade-all) |
| homework-1 | `items[0].widget.how` | Check runs 8 hidden tests. `hand_bars()` runs with the up-day rule, with and without a fee, and with a rule... | correct | C: 14 trades; E mutants reach test 2 (grade-all) |
| homework-1 | `items[0].widget.mutants[0]` | mutant: fee charged on days with no order first fails test 2 | correct | C: 14 trades; E mutants reach test 2 (grade-all); replayed under Pyodide |
| homework-1 | `items[0].widget.mutants[1]` | mutant: marks before the fill first fails test 2 | correct | C: 14 trades; E mutants reach test 2 (grade-all); replayed under Pyodide |
| homework-1 | `items[0].feedback.correct` | The level's engine: 14 trades on `make_bars(60)`, each £1 dearer with the fee. | correct | C: 14 trades; E mutants reach test 2 (grade-all) |
| homework-1 | `items[0].feedback.generic` | Not quite right. Each bar: target from `decide(bars.iloc[: t + 1])`, order = target − shares, fill at the c... | correct | C: 14 trades; E mutants reach test 2 (grade-all) |
| homework-1 | `items[0].feedback.byKey.test-2` | With a fee, only bars that trade pay it, and each bar is marked after its fill. Days with an order of 0 mus... | correct | C: 14 trades; E mutants reach test 2 (grade-all); E: its named mistake first fails this test |
| homework-1 | `items[0].explain.text` | Each bar does four things in order: decide on the history, compute the order, fill and pay, then mark. With... | correct | C: 14 trades; E mutants reach test 2 (grade-all) |
| homework-1 | `items[1].prose` | Some problems `validate_bars` finds can be repaired safely. Sort by date with a stable sort, and drop repea... | correct | pandas documentation: sort_index(kind='stable'), duplicated(keep='last'); E my mutants reach tests 4, 7, 9 |
| homework-1 | `items[1].widget.solution` | solution: return out, actions | correct | pandas documentation: sort_index(kind='stable'), duplicated(keep='last'); E my mutants reach tests 4, 7, 9; solution passes, starter fails (grade-all --code; l8 under my runs) |
| homework-1 | `items[1].widget.tests` | 10 hidden tests, e.g. validate_and_repair(make_bars(12))[1] -> [] | correct | pandas documentation: sort_index(kind='stable'), duplicated(keep='last'); E my mutants reach tests 4, 7, 9 |
| homework-1 | `items[1].widget.how` | Check runs 10 hidden tests on `messy(...)`, which is already defined. It makes copies of `make_bars(12)` wi... | correct | pandas documentation: sort_index(kind='stable'), duplicated(keep='last'); E my mutants reach tests 4, 7, 9 |
| homework-1 | `items[1].feedback.correct` | Three repairs, each recorded, and the input untouched. | correct | pandas documentation: sort_index(kind='stable'), duplicated(keep='last'); E my mutants reach tests 4, 7, 9 |
| homework-1 | `items[1].feedback.generic` | Not quite right. Sort stably, drop duplicates with `keep="last"`, then fill only closes whose neighbours ar... | correct | pandas documentation: sort_index(kind='stable'), duplicated(keep='last'); E my mutants reach tests 4, 7, 9 |
| homework-1 | `items[1].feedback.byKey.test-4` | The repeated date kept the wrong row. Sort with `kind="stable"` and use `duplicated(keep="last")`, so the l... | correct | pandas documentation: sort_index(kind='stable'), duplicated(keep='last'); E my mutants reach tests 4, 7, 9; E: its named mistake first fails this test |
| homework-1 | `items[1].feedback.byKey.test-7` | A run of two missing closes was filled. Only a lone gap may be filled; a longer one stays missing for `vali... | correct | pandas documentation: sort_index(kind='stable'), duplicated(keep='last'); E my mutants reach tests 4, 7, 9; E: its named mistake first fails this test |
| homework-1 | `items[1].feedback.byKey.test-9` | The input frame changed. Work on `df.copy()`. | correct | pandas documentation: sort_index(kind='stable'), duplicated(keep='last'); E my mutants reach tests 4, 7, 9; E: its named mistake first fails this test |
| homework-1 | `items[1].explain.text` | Each repair is safe only within limits: a stable sort keeps the later print later, and one day's missing cl... | correct | pandas documentation: sort_index(kind='stable'), duplicated(keep='last'); E my mutants reach tests 4, 7, 9 |
| homework-1 | `items[2].prose` | You are writing the engine's README. It describes what happens on one bar of the event loop, from the bar a... | correct | restates l3 s2 and l4 |
| homework-1 | `items[2].widget.answer` | key ['s1', 's2', 's3', 's4', 's5', 's6'] | correct | restates l3 s2 and l4 |
| homework-1 | `items[2].widget.lines.s1` | Receive bar $t$ and append it to the history | correct | restates l3 s2 and l4 |
| homework-1 | `items[2].widget.lines.s2` | Call `decide(bars.iloc[: t + 1])` for the signal | correct | restates l3 s2 and l4 |
| homework-1 | `items[2].widget.lines.s3` | Size the signal into a target in whole shares, with limits | correct | restates l3 s2 and l4 |
| homework-1 | `items[2].widget.lines.s4` | Order = target − shares held | correct | restates l3 s2 and l4 |
| homework-1 | `items[2].widget.lines.s5` | Fill the order and pay its cost (at the next open, from lesson 5) | correct | restates l3 s2 and l4 |
| homework-1 | `items[2].widget.lines.s6` | Update cash and shares, then mark equity at the close | correct | restates l3 s2 and l4 |
| homework-1 | `items[2].feedback.correct` | Bar, signal, target, order, fill, mark. | correct | restates l3 s2 and l4 |
| homework-1 | `items[2].feedback.generic` | Not quite right. Each step needs the output of the one before. | correct | restates l3 s2 and l4 |
| homework-1 | `items[2].explain.text` | Nothing can decide before the bar exists, size before there is a signal, or trade before there is a target.... | correct | restates l3 s2 and l4 |
| homework-1 | `items[3].prose` | `max_units = 5_000`. Signals over seven days, starting flat: NaN, NaN, 0.4, 0.4, −0.6, 1.3, 0. | correct | A recomputed with target_positions and orders_from_targets |
| homework-1 | `items[3].widget.answer` | key 20000 (tol 0) | correct | A recomputed with target_positions and orders_from_targets; key recomputed |
| homework-1 | `items[3].widget.accept` | 20,000: targets 0, 0, 2,000, 2,000, −3,000, 5,000, 0; orders 2,000, −5,000, +8,000, −5,000. | correct | A recomputed with target_positions and orders_from_targets |
| homework-1 | `items[3].widget.wrong.noclip` | slip noclip = 23000 (tol 0) | correct | A recomputed with target_positions and orders_from_targets; slip recomputed from its named mistake; window clear of the key (B) |
| homework-1 | `items[3].widget.wrong.signed` | slip signed = 0 (tol 0) | correct | A recomputed with target_positions and orders_from_targets; slip recomputed from its named mistake; window clear of the key (B) |
| homework-1 | `items[3].widget.wrong.noflip` | slip noflip = 17000 (tol 0) | correct | A recomputed with target_positions and orders_from_targets; slip recomputed from its named mistake; window clear of the key (B) |
| homework-1 | `items[3].feedback.correct` | 20,000 shares across four orders. | correct | A recomputed with target_positions and orders_from_targets |
| homework-1 | `items[3].feedback.generic` | Not quite right. Turn each signal into a target (NaN is 0, cap at ±1), then add the sizes of the orders. | correct | A recomputed with target_positions and orders_from_targets |
| homework-1 | `items[3].feedback.byKey.noclip` | You sized 1.3 as 6,500 shares. The target is capped at 5,000. | correct | A recomputed with target_positions and orders_from_targets |
| homework-1 | `items[3].feedback.byKey.signed` | That adds the orders with their signs, which gives the final holding of 0. | correct | A recomputed with target_positions and orders_from_targets |
| homework-1 | `items[3].feedback.byKey.noflip` | A move from −3,000 to +5,000 is a buy of 8,000, not 5,000. | correct | A recomputed with target_positions and orders_from_targets |
| homework-1 | `items[3].explain.text` | The targets are 0, 0, 2,000, 2,000, −3,000, 5,000 and 0, with 1.3 capped at 5,000. The orders are 2,000, 0,... | correct | A recomputed with target_positions and orders_from_targets |
| homework-1 | `items[4].prose` | Six columns a colleague computed from `close` for a daily rule. | correct | pandas documentation; C: centred 20 reads nine ahead |
| homework-1 | `items[4].widget.options.centre` | KEY: `close.rolling(20, center=True).mean()` | correct | pandas documentation; C: centred 20 reads nine ahead |
| homework-1 | `items[4].widget.options.shift` | KEY: `close.pct_change().shift(-1)` | correct | pandas documentation; C: centred 20 reads nine ahead |
| homework-1 | `items[4].widget.options.z` | KEY: `(close - close.mean()) / close.std()` | correct | pandas documentation; C: centred 20 reads nine ahead |
| homework-1 | `items[4].widget.options.ewm` | wrong option: `close.ewm(span=10).mean()` | correct | pandas documentation; C: centred 20 reads nine ahead |
| homework-1 | `items[4].widget.options.ewm.why` | An exponential average weights bars 0 to $t$ only. It looks back. | correct | pandas documentation; C: centred 20 reads nine ahead |
| homework-1 | `items[4].widget.options.pct` | wrong option: `close.pct_change(5)` | correct | pandas documentation; C: centred 20 reads nine ahead |
| homework-1 | `items[4].widget.options.pct.why` | The 5-day return ends at bar $t$. It is the signal you built. | correct | pandas documentation; C: centred 20 reads nine ahead |
| homework-1 | `items[4].widget.options.max` | wrong option: `close.expanding().max()` | correct | pandas documentation; C: centred 20 reads nine ahead |
| homework-1 | `items[4].widget.options.max.why` | The running maximum covers bars 0 to $t$, everything so far and nothing after. | correct | pandas documentation; C: centred 20 reads nine ahead |
| homework-1 | `items[4].feedback.correct` | A centred window, a negative shift and a full-sample statistic. | correct | pandas documentation; C: centred 20 reads nine ahead |
| homework-1 | `items[4].feedback.generic` | Not quite right. For each column, ask whether bar $t$'s value could change if a later bar changed. | correct | pandas documentation; C: centred 20 reads nine ahead |
| homework-1 | `items[4].explain.text` | The centred window reads nine bars ahead and `shift(-1)` reads one. The z-score uses the mean and sd of the... | correct | pandas documentation; C: centred 20 reads nine ahead |
| homework-1 | `items[5].prose` | A £25,000 account. Day 1: buy 300 shares at £40.20, £2 fee; close £40.50. Day 2: sell 500 at £41.00, £2 fee... | correct | A |
| homework-1 | `items[5].widget.answer` | key 25316 (tol 0.005) | correct | A; key recomputed |
| homework-1 | `items[5].widget.accept` | £25,316.00: cash 33,436 and −200 shares at £40.60. | correct | A |
| homework-1 | `items[5].widget.wrong.cash` | slip cash = 33436 (tol 0.005) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| homework-1 | `items[5].widget.wrong.fill` | slip fill = 25236 (tol 0.005) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| homework-1 | `items[5].widget.wrong.long` | slip long = 41556 (tol 0.005) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| homework-1 | `items[5].feedback.correct` | £25,316: the sale crossed through zero into a 200-share short. | correct | A |
| homework-1 | `items[5].feedback.generic` | Not quite right. Day 1 cash 12,938; day 2 adds 20,500 and takes the £2 fee, and shares go to −200. | correct | A |
| homework-1 | `items[5].feedback.byKey.cash` | That is the cash. The account is short 200 shares, worth −£8,120 at the close. | correct | A |
| homework-1 | `items[5].feedback.byKey.fill` | That marks the short at the fill price, £41.00. Use the close, £40.60. | correct | A |
| homework-1 | `items[5].feedback.byKey.long` | You added the 200 shares instead of subtracting them: the account owes them. | correct | A |
| homework-1 | `items[5].explain.text` | Day 1 cash: 25,000 − 12,060 − 2 = 12,938. Day 2 cash: 12,938 + 20,500 − 2 = 33,436, with shares 300 − 500 =... | correct | A |
| homework-1 | `items[6].prompt` | A colleague's notebook computes positions with ```python pos = (df["close"].pct_change().shift(-1) > 0).ast... | correct | C: honest long-or-flat rule 0.60 here; shift(-1) is tomorrow's return |
| homework-1 | `items[6].model (paragraph 1)` | **What is wrong.** `df["close"].pct_change().shift(-1)` at row $t$ is the return from $t$ to $t + 1$: tomor... | correct | C: honest long-or-flat rule 0.60 here; shift(-1) is tomorrow's return |
| homework-1 | `items[6].model (paragraph 2)` | **Which layer.** The signal layer. The data are fine and the sizing and orders follow mechanically; the opi... | correct | C: honest long-or-flat rule 0.60 here; shift(-1) is tomorrow's return |
| homework-1 | `items[6].model (paragraph 3)` | **The test.** Run the same rule through the event loop, where `decide` sees only `bars.iloc[: t + 1]`, and ... | correct | C: honest long-or-flat rule 0.60 here; shift(-1) is tomorrow's return |
| homework-1 | `items[6].model (paragraph 4)` | **The README sentence.** "Every position at bar $t$ uses only bars 0 to $t$; `tests/test_no_peek.py` checks... | correct | C: honest long-or-flat rule 0.60 here; shift(-1) is tomorrow's return |
| homework-1 | `items[6].model (paragraph 5)` | **The honest version.** `pos = (df["close"].pct_change() > 0).astype(int)` held over the next day, `strat =... | correct | C: honest long-or-flat rule 0.60 here; shift(-1) is tomorrow's return |
| homework-1 | `items[6].rubric[0]` | Says that `shift(-1)` puts tomorrow's return into today's position: the rule trades on the answer | correct | C: honest long-or-flat rule 0.60 here; shift(-1) is tomorrow's return |
| homework-1 | `items[6].rubric[1]` | Treats a Sharpe of 9 for a simple daily rule as a sign of a bug, not of skill | correct | C: honest long-or-flat rule 0.60 here; shift(-1) is tomorrow's return |
| homework-1 | `items[6].rubric[2]` | Places the bug in the signal layer and says the other layers only pass it on | correct | C: honest long-or-flat rule 0.60 here; shift(-1) is tomorrow's return |
| homework-1 | `items[6].rubric[3]` | Names an agreement test against the event loop, or a truncation test, that would fail on this code | correct | C: honest long-or-flat rule 0.60 here; shift(-1) is tomorrow's return |
| homework-1 | `items[6].rubric[4]` | Gives a README sentence stating that positions use only bars up to $t$ and naming the test | correct | C: honest long-or-flat rule 0.60 here; shift(-1) is tomorrow's return |
| homework-1 | `items[6].rubric[5]` | Gives the corrected code, with the position applied to the next day's return | correct | C: honest long-or-flat rule 0.60 here; shift(-1) is tomorrow's return |
| homework-1 | `items[7].prose` | Your dated cache writes `AAPL_2019-01-02_2023-10-31.csv`. A colleague's `fetch` now takes an `interval` arg... | correct | restates l2 s7 |
| homework-1 | `items[7].widget.options.right` | KEY: Add the interval to the key, so daily and hourly bars get separate files | correct | restates l2 s7 |
| homework-1 | `items[7].widget.options.nothing` | wrong option: Nothing: ticker and dates already identify the data | correct | restates l2 s7 |
| homework-1 | `items[7].widget.options.nothing.why` | The same ticker and dates return different bars at a different interval. A key must name every input that c... | correct | restates l2 s7 |
| homework-1 | `items[7].widget.options.time` | wrong option: Add today's date to the key | correct | restates l2 s7 |
| homework-1 | `items[7].widget.options.time.why` | Then no later run finds its file, and the cache never hits. | correct | restates l2 s7 |
| homework-1 | `items[7].widget.options.clear` | wrong option: Clear the cache before every run | correct | restates l2 s7 |
| homework-1 | `items[7].widget.options.clear.why` | That throws the cache away and brings back the rate limits. | correct | restates l2 s7 |
| homework-1 | `items[7].feedback.correct` | Every input that changes the data goes in the key. | correct | restates l2 s7 |
| homework-1 | `items[7].feedback.generic` | Not quite right. Ask what makes two requests return different prices. | correct | restates l2 s7 |
| homework-1 | `items[7].explain.text` | Hourly bars for the same dates are a different frame, with several rows a day instead of one. With the inte... | correct | restates l2 s7 |
| homework-1 | `items[8].prose` | A breakout rule watches a channel: the highest and lowest of the $n$ closes before today. At bar $t$'s clos... | correct | E mutants reach tests 1, 2, 3, 9, 12 to 15 (grade-all); NumPy allclose: /a - b/ <= atol + rtol /b/, defaults 1e-8 and 1e-5 |
| homework-1 | `items[8].widget.solution` | solution: return a.shape == b.shape and bool(np.allclose(a, b, rtol=0, atol=1e-9)) | correct | E mutants reach tests 1, 2, 3, 9, 12 to 15 (grade-all); NumPy allclose: /a - b/ <= atol + rtol /b/, defaults 1e-8 and 1e-5; solution passes, starter fails (grade-all --code; l8 under my runs) |
| homework-1 | `items[8].widget.tests` | 15 hidden tests, e.g. breakout_loop(HAND, 3) -> [0.0, 0.0, 0.0, 0.0, 0.0, 0.1, -0.111111111111, -0.1, 0.181... | correct | E mutants reach tests 1, 2, 3, 9, 12 to 15 (grade-all); NumPy allclose: /a - b/ <= atol + rtol /b/, defaults 1e-8 and 1e-5 |
| homework-1 | `items[8].widget.how` | Check runs 15 hidden tests on all three functions, including `agree` on pairs of functions that should and ... | correct | E mutants reach tests 1, 2, 3, 9, 12 to 15 (grade-all); NumPy allclose: /a - b/ <= atol + rtol /b/, defaults 1e-8 and 1e-5 |
| homework-1 | `items[8].widget.mutants[0]` | mutant: the loop reads the next close first fails test 1 | correct | E mutants reach tests 1, 2, 3, 9, 12 to 15 (grade-all); NumPy allclose: /a - b/ <= atol + rtol /b/, defaults 1e-8 and 1e-5; replayed under Pyodide |
| homework-1 | `items[8].widget.mutants[1]` | mutant: the channel is shifted forward first fails test 2 | correct | E mutants reach tests 1, 2, 3, 9, 12 to 15 (grade-all); NumPy allclose: /a - b/ <= atol + rtol /b/, defaults 1e-8 and 1e-5; replayed under Pyodide |
| homework-1 | `items[8].widget.mutants[2]` | mutant: equal counts as a breakout first fails test 3 | correct | E mutants reach tests 1, 2, 3, 9, 12 to 15 (grade-all); NumPy allclose: /a - b/ <= atol + rtol /b/, defaults 1e-8 and 1e-5; replayed under Pyodide |
| homework-1 | `items[8].widget.mutants[3]` | mutant: a Python loop in breakout_vector first fails test 9 | correct | E mutants reach tests 1, 2, 3, 9, 12 to 15 (grade-all); NumPy allclose: /a - b/ <= atol + rtol /b/, defaults 1e-8 and 1e-5; replayed under Pyodide |
| homework-1 | `items[8].widget.mutants[4]` | mutant: zip without a length check first fails test 12 | correct | E mutants reach tests 1, 2, 3, 9, 12 to 15 (grade-all); NumPy allclose: /a - b/ <= atol + rtol /b/, defaults 1e-8 and 1e-5; replayed under Pyodide |
| homework-1 | `items[8].widget.mutants[5]` | mutant: exact equality first fails test 13 | correct | E mutants reach tests 1, 2, 3, 9, 12 to 15 (grade-all); NumPy allclose: /a - b/ <= atol + rtol /b/, defaults 1e-8 and 1e-5; replayed under Pyodide |
| homework-1 | `items[8].widget.mutants[6]` | mutant: default allclose tolerance first fails test 14 | correct | E mutants reach tests 1, 2, 3, 9, 12 to 15 (grade-all); NumPy allclose: /a - b/ <= atol + rtol /b/, defaults 1e-8 and 1e-5; replayed under Pyodide |
| homework-1 | `items[8].widget.mutants[7]` | mutant: calls the checker's helper first fails test 15 | correct | E mutants reach tests 1, 2, 3, 9, 12 to 15 (grade-all); NumPy allclose: /a - b/ <= atol + rtol /b/, defaults 1e-8 and 1e-5; replayed under Pyodide |
| homework-1 | `items[8].feedback.correct` | Both engines agree, neither reads ahead, and `agree` catches the ones that drift. | correct | E mutants reach tests 1, 2, 3, 9, 12 to 15 (grade-all); NumPy allclose: /a - b/ <= atol + rtol /b/, defaults 1e-8 and 1e-5 |
| homework-1 | `items[8].feedback.generic` | Not quite right. Check the first failing test. | correct | E mutants reach tests 1, 2, 3, 9, 12 to 15 (grade-all); NumPy allclose: /a - b/ <= atol + rtol /b/, defaults 1e-8 and 1e-5 |
| homework-1 | `items[8].feedback.byKey.test-1` | Test 1 is the hand series through the loop. Each bar may read only closes up to itself. A target earns the ... | correct | E mutants reach tests 1, 2, 3, 9, 12 to 15 (grade-all); NumPy allclose: /a - b/ <= atol + rtol /b/, defaults 1e-8 and 1e-5; E: its named mistake first fails this test |
| homework-1 | `items[8].feedback.byKey.test-2` | Test 2 is the hand series through the vector version. Look for a window that reaches forward, such as `shif... | correct | E mutants reach tests 1, 2, 3, 9, 12 to 15 (grade-all); NumPy allclose: /a - b/ <= atol + rtol /b/, defaults 1e-8 and 1e-5; E: its named mistake first fails this test |
| homework-1 | `items[8].feedback.byKey.test-3` | Test 3 has closes equal to the channel's edge. Equal is not above or below, so the target is kept. | correct | E mutants reach tests 1, 2, 3, 9, 12 to 15 (grade-all); NumPy allclose: /a - b/ <= atol + rtol /b/, defaults 1e-8 and 1e-5; E: its named mistake first fails this test |
| homework-1 | `items[8].feedback.byKey.test-9` | Test 9 found a Python loop in `breakout_vector`, or a call to a function that has one. | correct | E mutants reach tests 1, 2, 3, 9, 12 to 15 (grade-all); NumPy allclose: /a - b/ <= atol + rtol /b/, defaults 1e-8 and 1e-5; E: its named mistake first fails this test |
| homework-1 | `items[8].feedback.byKey.test-12` | Test 12 gave `agree` lists of different lengths. `zip` stops at the shorter one, so compare the lengths first. | correct | E mutants reach tests 1, 2, 3, 9, 12 to 15 (grade-all); NumPy allclose: /a - b/ <= atol + rtol /b/, defaults 1e-8 and 1e-5; E: its named mistake first fails this test |
| homework-1 | `items[8].feedback.byKey.test-13` | Test 13 gave `agree` lists that differ by $10^{-12}$. Compare within 1e-9, not with `==`. | correct | E mutants reach tests 1, 2, 3, 9, 12 to 15 (grade-all); NumPy allclose: /a - b/ <= atol + rtol /b/, defaults 1e-8 and 1e-5; E: its named mistake first fails this test |
| homework-1 | `items[8].feedback.byKey.test-14` | Test 14 gave `agree` lists that differ by $5 \times 10^{-9}$. A default `np.allclose` tolerance (relative 1... | imprecise | NumPy allclose: at entries equal to 0 only atol = 1e-8 accepts 5e-9; rtol=0 alone still fails test 14 (finding 5) |
| homework-1 | `items[8].feedback.byKey.test-15` | Test 15 found a helper of the checker in your code, such as `_ref`. Write both engines and `agree` yourself. | correct | E mutants reach tests 1, 2, 3, 9, 12 to 15 (grade-all); NumPy allclose: /a - b/ <= atol + rtol /b/, defaults 1e-8 and 1e-5; E: its named mistake first fails this test |
| homework-1 | `items[8].explain.text` | The loop books the day's return before it updates the target, so a signal only earns the next bar. The vect... | correct | E mutants reach tests 1, 2, 3, 9, 12 to 15 (grade-all); NumPy allclose: /a - b/ <= atol + rtol /b/, defaults 1e-8 and 1e-5 |
| homework-2 | `items[0].prose` | A desk wants to know where a backtest's money went. Write `execution_report`: run the trades twice, once fi... | correct | C: impact is the largest part; E mutants reach tests 1, 3, 5 (grade-all) |
| homework-2 | `items[0].widget.solution` | solution: "net_pnl": round(net.equity(end) - cash0, 2)} | correct | C: impact is the largest part; E mutants reach tests 1, 3, 5 (grade-all); solution passes, starter fails (grade-all --code; l8 under my runs) |
| homework-2 | `items[0].widget.tests` | 9 hidden tests, e.g. execution_report(hb, tg, 10_000, 0.005, 2.0, 1.0) -> {'gross_pnl': 350.0, 'commission'... | correct | C: impact is the largest part; E mutants reach tests 1, 3, 5 (grade-all) |
| homework-2 | `items[0].widget.how` | Check runs 9 hidden tests on `hand_bars()` and `make_bars(250)`. They compare whole reports with ==, the ke... | correct | C: impact is the largest part; E mutants reach tests 1, 3, 5 (grade-all) |
| homework-2 | `items[0].widget.mutants[0]` | mutant: the fill day's volume first fails test 1 | correct | C: impact is the largest part; E mutants reach tests 1, 3, 5 (grade-all); replayed under Pyodide |
| homework-2 | `items[0].widget.mutants[1]` | mutant: impact counted on buys only first fails test 1 | correct | C: impact is the largest part; E mutants reach tests 1, 3, 5 (grade-all); replayed under Pyodide |
| homework-2 | `items[0].widget.mutants[2]` | mutant: impact tallied at c = 1 first fails test 3 | correct | C: impact is the largest part; E mutants reach tests 1, 3, 5 (grade-all); replayed under Pyodide |
| homework-2 | `items[0].widget.mutants[3]` | mutant: a zero rate read as no commission first fails test 5 | correct | C: impact is the largest part; E mutants reach tests 1, 3, 5 (grade-all); replayed under Pyodide |
| homework-2 | `items[0].feedback.correct` | Every pound between gross and net is accounted for. | correct | C: impact is the largest part; E mutants reach tests 1, 3, 5 (grade-all) |
| homework-2 | `items[0].feedback.generic` | Not quite right. Read the first failing test. | correct | C: impact is the largest part; E mutants reach tests 1, 3, 5 (grade-all) |
| homework-2 | `items[0].feedback.byKey.test-1` | Your hand-frame report differs. Use the signal day's volume, `vols[t - 1]`, charge the spread on the moved ... | correct | C: impact is the largest part; E mutants reach tests 1, 3, 5 (grade-all); E: its named mistake first fails this test |
| homework-2 | `items[0].feedback.byKey.test-3` | With $c = 0$ the impact must be 0. | correct | C: impact is the largest part; E mutants reach tests 1, 3, 5 (grade-all); E: its named mistake first fails this test |
| homework-2 | `items[0].feedback.byKey.test-5` | With every rate at 0, the £1 minimum commission still applies on each fill. | correct | C: impact is the largest part; E mutants reach tests 1, 3, 5 (grade-all); E: its named mistake first fails this test |
| homework-2 | `items[0].explain.text` | Both runs hold the same shares, so the gap between them is exactly what the fills paid. Impact is `q * (pri... | correct | C: impact is the largest part; E mutants reach tests 1, 3, 5 (grade-all) |
| homework-2 | `items[1].prose` | A single cut can miss a leak that starts late. Write `leaky_or_not(run, bars)`: try the five cuts $\lfloor ... | correct | E my mutants reach tests 1, 5 and 7 |
| homework-2 | `items[1].widget.solution` | solution: return None | correct | E my mutants reach tests 1, 5 and 7; solution passes, starter fails (grade-all --code; l8 under my runs) |
| homework-2 | `items[1].widget.tests` | 8 hidden tests, e.g. leaky_or_not(honest_engine, b) -> None | correct | E my mutants reach tests 1, 5 and 7 |
| homework-2 | `items[1].widget.how` | Check runs 8 hidden tests on `make_bars(400)` and `make_bars(600)`: two honest engines (None) and four leak... | correct | E my mutants reach tests 1, 5 and 7 |
| homework-2 | `items[1].feedback.correct` | The late leak is found at the first cut past row 300. | correct | E my mutants reach tests 1, 5 and 7 |
| homework-2 | `items[1].feedback.generic` | Not quite right. Check the five cuts and the order you try them in. | correct | E my mutants reach tests 1, 5 and 7 |
| homework-2 | `items[1].feedback.byKey.test-1` | The honest engine should give None. | correct | E my mutants reach tests 1, 5 and 7; E: its named mistake first fails this test |
| homework-2 | `items[1].feedback.byKey.test-5` | The late engine should fail first at cut 333, the first cut after its leak starts. | correct | E my mutants reach tests 1, 5 and 7; E: its named mistake first fails this test |
| homework-2 | `items[1].feedback.byKey.test-7` | On 600 bars the late engine fails first at cut 400. | correct | E my mutants reach tests 1, 5 and 7; E: its named mistake first fails this test |
| homework-2 | `items[1].explain.text` | Integer division keeps the cuts whole and away from both ends. The late engine passes at 66, 133, 200 and 2... | correct | E my mutants reach tests 1, 5 and 7 |
| homework-2 | `items[2].prose` | Our engine, one decision from start to finish. | correct | restates l5 s8 and l7 |
| homework-2 | `items[2].widget.answer` | key ['e1', 'e2', 'e3', 'e4', 'e5'] | correct | restates l5 s8 and l7 |
| homework-2 | `items[2].widget.lines.e1` | Bar $t$ closes; the signal reads its close | correct | restates l5 s8 and l7 |
| homework-2 | `items[2].widget.lines.e2` | The target is set and the order $q_t = \text{target}_t - \text{target}_{t-1}$ is queued | correct | restates l5 s8 and l7 |
| homework-2 | `items[2].widget.lines.e3` | Bar $t+1$ opens; the order fills at $O_{t+1}$, moved by its impact | correct | restates l5 s8 and l7 |
| homework-2 | `items[2].widget.lines.e4` | Commission and half the spread come off cash | correct | restates l5 s8 and l7 |
| homework-2 | `items[2].widget.lines.e5` | Bar $t+1$ closes; equity is marked at $C_{t+1}$ | correct | restates l5 s8 and l7 |
| homework-2 | `items[2].feedback.correct` | Decide at one close, fill at the next open, mark at the next close. | correct | restates l5 s8 and l7 |
| homework-2 | `items[2].feedback.generic` | Not quite right. Nothing can use a price before it prints. | correct | restates l5 s8 and l7 |
| homework-2 | `items[2].explain.text` | The signal needs the close, the order needs the signal, and the fill needs the next open. Costs belong to t... | correct | restates l5 s8 and l7 |
| homework-2 | `items[3].prose` | At Wednesday's close of £80.00 a rule decides to sell 5,000 shares. Thursday opens at £79.20. | correct | A |
| homework-2 | `items[3].widget.answer` | key 4000 (tol 0.5) | correct | A; key recomputed |
| homework-2 | `items[3].widget.accept` | £4,000: $5{,}000 \times 0.80$. | correct | A |
| homework-2 | `items[3].widget.wrong.per-share` | slip per-share = 0.8 (tol 0.001) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| homework-2 | `items[3].widget.wrong.sign` | slip sign = -4000 (tol 0.5) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| homework-2 | `items[3].feedback.correct` | The overnight fall costs £4,000. | correct | A |
| homework-2 | `items[3].feedback.generic` | Not quite right. Multiply the shares by the gap. | correct | A |
| homework-2 | `items[3].feedback.byKey.per-share` | That is per share; there are 5,000 shares. | correct | A |
| homework-2 | `items[3].feedback.byKey.sign` | The question asks how much less, as a positive amount. | correct | A |
| homework-2 | `items[3].explain.text` | The sale gets £79.20 instead of £80.00, 80p less on each of 5,000 shares. A same-close backtest would book ... | correct | A |
| homework-2 | `items[4].prose` | A flip buys 20,000 shares at an open of £100.00. The signal day traded 2,000,000 shares; $\sigma$ = 1.2%, $... | correct | A |
| homework-2 | `items[4].widget.answer` | key 2900.48 (tol 0.05) | correct | A; key recomputed |
| homework-2 | `items[4].widget.accept` | £2,900.48: impact £2,400, commission £100, spread $2{,}002{,}400 \times 0.0002 = £400.48$. | correct | A |
| homework-2 | `items[4].widget.wrong.no-impact` | slip no-impact = 500 (tol 0.05) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| homework-2 | `items[4].widget.wrong.mid-spread` | slip mid-spread = 2900 (tol 0.005) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| homework-2 | `items[4].feedback.correct` | Impact is most of the bill. | correct | A |
| homework-2 | `items[4].feedback.generic` | Not quite right. Impact first (12 bp moves the price to £100.12), then commission, then the spread on the m... | correct | A |
| homework-2 | `items[4].feedback.byKey.no-impact` | You charged l6's model only. At 1% of volume, impact adds 12 bp. | correct | A |
| homework-2 | `items[4].feedback.byKey.mid-spread` | Close: you charged the spread on £100.00. It is charged on the moved price, £100.12. | correct | A |
| homework-2 | `items[4].explain.text` | $Q/V = 1\%$ gives 12 bp, so the price moves to £100.12: £2,400 of impact. Commission is £100 and the spread... | correct | A |
| homework-2 | `items[5].prose` | A rule's gross edge is 6 bp per unit traded. Its orders are flips of $Q$ shares in a share with $V$ = 2,000... | correct | A; C: £250,000 |
| homework-2 | `items[5].widget.answer` | key 5000 (tol 1) | correct | A; C: £250,000; key recomputed |
| homework-2 | `items[5].widget.accept` | 5,000 shares: $12\sqrt{100\,Q/V} = 6$ gives $Q/V = 0.25\%$. | correct | A; C: £250,000 |
| homework-2 | `items[5].widget.wrong.linear` | slip linear = 100000 (tol 1) | correct | A; C: £250,000; slip recomputed from its named mistake; window clear of the key (B) |
| homework-2 | `items[5].widget.wrong.pct` | slip pct = 50000 (tol 1) | correct | A; C: £250,000; slip recomputed from its named mistake; window clear of the key (B) |
| homework-2 | `items[5].feedback.correct` | Above 5,000 shares a flip, impact costs more than the edge. | correct | A; C: £250,000 |
| homework-2 | `items[5].feedback.generic` | Not quite right. Solve $0.012\sqrt{Q/V} \times 10^4 = 6$ for $Q$. | correct | A; C: £250,000 |
| homework-2 | `items[5].feedback.byKey.linear` | You solved as if impact were linear: $0.012 \times (Q/V) \times 10^4 = 6$ gives $Q/V = 5\%$, 100,000 shares... | correct | A; C: £250,000 |
| homework-2 | `items[5].feedback.byKey.pct` | You used 2.5% for $Q/V$. It is $0.05^2 = 0.0025$, a quarter of a percent. | correct | A; C: £250,000 |
| homework-2 | `items[5].explain.text` | $0.012\sqrt{Q/V} = 0.0006$, so $\sqrt{Q/V} = 0.05$ and $Q/V = 0.0025$. With $V$ = 2,000,000 that is 5,000 s... | correct | A; C: £250,000 |
| homework-2 | `items[6].prose` | A colleague's engine fills at the next open, as ours does, but works out each fill's spread cost from that ... | correct | derivation: the close read is on the fill's own row |
| homework-2 | `items[6].widget.options.right` | KEY: The check cannot see it: the close it reads is on the fill's own row | correct | derivation: the close read is on the fill's own row |
| homework-2 | `items[6].widget.options.fine` | wrong option: The cost is honest, since the engine passed the check | correct | derivation: the close read is on the fill's own row |
| homework-2 | `items[6].widget.options.fine.why` | You read the check as proof of every kind of honesty. A cost worked out from a price printed after the trad... | correct | derivation: the close read is on the fill's own row |
| homework-2 | `items[6].widget.options.fails` | wrong option: The check should fail it, since the close comes after the fill | correct | derivation: the close read is on the fill's own row |
| homework-2 | `items[6].widget.options.fails.why` | You expected the check to see times within a row. It compares rows, and this engine reads nothing past the ... | correct | derivation: the close read is on the fill's own row |
| homework-2 | `items[6].feedback.correct` | Each test guards one thing; a fill-ticket test catches this. | correct | derivation: the close read is on the fill's own row |
| homework-2 | `items[6].feedback.generic` | Not quite right. What exactly does the check compare? | correct | derivation: the close read is on the fill's own row |
| homework-2 | `items[6].explain.text` | The fill happens at the open and the cost reads the same row's close, a price printed hours later. Cutting ... | correct | derivation: the close read is on the fill's own row |
| homework-2 | `items[7].widget.prompt` | A colleague's backtest fills each order at the close of its signal bar, charges no spread or commission, an... | correct | C: 316 bp, £1.58m, 25 days, 63 bp, £316k |
| homework-2 | `items[7].widget.model (paragraph 1)` | **Problems.** | correct | C: 316 bp, £1.58m, 25 days, 63 bp, £316k |
| homework-2 | `items[7].widget.model (paragraph 2)` | 1. *Fill timing.* Filling at the close of the signal bar uses a price no order could get: the close has pri... | correct | C: 316 bp, £1.58m, 25 days, 63 bp, £316k |
| homework-2 | `items[7].widget.model (paragraph 3)` | **Impact.** All at once: $c\,\sigma\sqrt{Q/V} = 0.02 \times \sqrt{2.5} = 0.0316$, about 316 bp, or about £1... | correct | C: 316 bp, £1.58m, 25 days, 63 bp, £316k |
| homework-2 | `items[7].widget.model (paragraph 4)` | **Corrected Sharpe.** A daily rule whose gross edge is a few bp per unit traded cannot pay 63 bp a side. Th... | correct | C: 316 bp, £1.58m, 25 days, 63 bp, £316k |
| homework-2 | `items[7].widget.model (paragraph 5)` | **Results note.** "Fills at the next open, with commission, half spread and square-root impact. At £50m the... | correct | C: 316 bp, £1.58m, 25 days, 63 bp, £316k |
| homework-2 | `items[7].widget.rubric[0]` | Names the same-close fill as unrealistic, says to fill at the next open, and notes the look-ahead check doe... | correct | C: 316 bp, £1.58m, 25 days, 63 bp, £316k |
| homework-2 | `items[7].widget.rubric[1]` | Names the missing spread and commission, with half the spread per fill | correct | C: 316 bp, £1.58m, 25 days, 63 bp, £316k |
| homework-2 | `items[7].widget.rubric[2]` | Computes $Q/V = 2.5$ and about 316 bp for the whole order at once | correct | C: 316 bp, £1.58m, 25 days, 63 bp, £316k |
| homework-2 | `items[7].widget.rubric[3]` | Applies a 10% cap: 25 days of £2m, about 63 bp per slice, and mentions the risk of trading over 25 days | correct | C: 316 bp, £1.58m, 25 days, 63 bp, £316k |
| homework-2 | `items[7].widget.rubric[4]` | Concludes the corrected net Sharpe is near zero or negative at this size, with capacity as the binding limit | correct | C: 316 bp, £1.58m, 25 days, 63 bp, £316k |
| homework-2 | `items[7].widget.rubric[5]` | Gives a results-note sentence that states fills, costs and capacity | correct | C: 316 bp, £1.58m, 25 days, 63 bp, £316k |
| homework-2 | `items[7].feedback.correct` | Compare your answer with the model answer and mark it against the rubric. | correct | C: 316 bp, £1.58m, 25 days, 63 bp, £316k |
| homework-2 | `items[7].feedback.generic` | Compare your answer with the model answer and mark it against the rubric. | correct | C: 316 bp, £1.58m, 25 days, 63 bp, £316k |
| homework-2 | `items[7].explain.text` | Three separate problems: when the fill happens, what it costs, and how much can trade. Size dominates: at 2... | correct | C: 316 bp, £1.58m, 25 days, 63 bp, £316k |
| homework-2 | `items[8].prose` | `noise_after(bars, cut)` replaces every price after the cut with a noisy copy, and the check compares the f... | correct | restates l8 s4 test 8 |
| homework-2 | `items[8].widget.options.fill` | KEY: An engine that pads missing future rows with a default value | correct | restates l8 s4 test 8 |
| homework-2 | `items[8].widget.options.shift` | wrong option: A plain `shift(-1)` signal on tomorrow's close | correct | restates l8 s4 test 8 |
| homework-2 | `items[8].widget.options.shift.why` | You picked a leak both forms catch. Cutting the data already changes the last target. | correct | restates l8 s4 test 8 |
| homework-2 | `items[8].widget.options.cost` | wrong option: Costs added to cash with the wrong sign | correct | restates l8 s4 test 8 |
| homework-2 | `items[8].widget.options.cost.why` | You picked a bug that reads no later rows. Neither form catches it. | correct | restates l8 s4 test 8 |
| homework-2 | `items[8].feedback.correct` | Changing the future, not just removing it, closes that gap. | correct | restates l8 s4 test 8 |
| homework-2 | `items[8].feedback.generic` | Not quite right. When could removing rows change nothing while reading them still matters? | correct | restates l8 s4 test 8 |
| homework-2 | `items[8].explain.text` | An engine can pad a short frame so the cut run happens to match. Replacing the future with noise changes wh... | correct | restates l8 s4 test 8 |
| homework-2 | `items[9].prose` | Our engine decides at each close and fills at the next open. Costs are worked out from the fill price. `eng... | correct | E my mutants reach tests 3, 5, 8 and 9; C: cash moves by £0.93 |
| homework-2 | `items[9].widget.solution` | solution: rtol=0, atol=1e-9), f"row {cut} settled after its open" | correct | E my mutants reach tests 3, 5, 8 and 9; C: cash moves by £0.93; solution passes, starter fails (grade-all --code; l8 under my runs) |
| homework-2 | `items[9].widget.tests` | 9 hidden tests, e.g. verdict(clean_engine) -> 'passed' | correct | E my mutants reach tests 3, 5, 8 and 9; C: cash moves by £0.93 |
| homework-2 | `items[9].widget.how` | Check runs 9 hidden tests. Each calls `verdict` on one engine: three keep the contract and must pass, six b... | correct | E my mutants reach tests 3, 5, 8 and 9; C: cash moves by £0.93 |
| homework-2 | `items[9].feedback.correct` | Your test passes every honest engine and fails every leak, including the ones that read no later row. | correct | E my mutants reach tests 3, 5, 8 and 9; C: cash moves by £0.93 |
| homework-2 | `items[9].feedback.generic` | Not quite right. Check the first failing test. | correct | E my mutants reach tests 3, 5, 8 and 9; C: cash moves by £0.93 |
| homework-2 | `items[9].feedback.byKey.test-3` | Test 3 is an honest engine with other settings. A test that compares with `clean_engine` itself fails it. | correct | E my mutants reach tests 3, 5, 8 and 9; C: cash moves by £0.93; E: its named mistake first fails this test |
| homework-2 | `items[9].feedback.byKey.test-5` | Test 5 peeks on a few bars only. A test that tries a handful of cuts misses it; try every cut. | correct | E my mutants reach tests 3, 5, 8 and 9; C: cash moves by £0.93; E: its named mistake first fails this test |
| homework-2 | `items[9].feedback.byKey.test-8` | Test 8 fills at the close it decided on. It reads no later row, so only a check on bar $t$'s own shares and... | correct | E my mutants reach tests 3, 5, 8 and 9; C: cash moves by £0.93; E: its named mistake first fails this test |
| homework-2 | `items[9].feedback.byKey.test-9` | Test 9 prices each fill's cost from that bar's close. Change the close and the cash on the fill's row moves... | correct | E my mutants reach tests 3, 5, 8 and 9; C: cash moves by £0.93; E: its named mistake first fails this test |
| homework-2 | `items[9].explain.text` | Cutting the data, or replacing what follows a cut, protects the rows before it. A same-close fill leaves th... | correct | E my mutants reach tests 3, 5, 8 and 9; C: cash moves by £0.93 |
| homework-3 | `items[0].prose` | Monthly returns are independent, each with mean $\mu$ and sd $\sigma$. Over a year, small returns roughly add. | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: time aggregation; D3 |
| homework-3 | `items[0].widget.answer` | key ['a1', 'a2', 'a3', 'a4', 'a5', 'a6'] | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: time aggregation; D3 |
| homework-3 | `items[0].widget.lines.a1` | A year's return is about the sum of 12 monthly returns: $R \approx r_1 + \cdots + r_{12}$ | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: time aggregation; D3 |
| homework-3 | `items[0].widget.lines.a2` | Expectation is linear: $E[R] = 12\mu$ | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: time aggregation; D3 |
| homework-3 | `items[0].widget.lines.a3` | Independent returns have no covariance terms, so $Var(R) = 12\sigma^2$ | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: time aggregation; D3 |
| homework-3 | `items[0].widget.lines.a4` | The yearly sd is the root of the variance: $\sqrt{12}\,\sigma$ | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: time aggregation; D3 |
| homework-3 | `items[0].widget.lines.a5` | So $SR_{year} = 12\mu / (\sqrt{12}\,\sigma) = \sqrt{12}\,SR_{month}$ | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: time aggregation; D3 |
| homework-3 | `items[0].widget.lines.a6` | With positive autocorrelation the covariance terms are positive, so $\sqrt{12}$ overstates the annual Sharpe | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: time aggregation; D3 |
| homework-3 | `items[0].feedback.correct` | Sum, mean and variance, root, ratio, then the assumption's limit. | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: time aggregation; D3 |
| homework-3 | `items[0].feedback.generic` | Not quite right. Each line uses the one before it; the caveat comes last. | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: time aggregation; D3 |
| homework-3 | `items[0].feedback.byKey.a6` | The caveat says when the result fails, so it follows the result. | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: time aggregation; D3 |
| homework-3 | `items[0].explain.text` | The mean scales by 12 and the variance by 12 only because the covariance terms vanish. When returns trend, ... | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: time aggregation; D3 |
| homework-3 | `items[1].prose` | A strategy trades 1.8 of its book a day and pays 3 bp per unit traded. | correct | A |
| homework-3 | `items[1].widget.answer` | key 0.13608 (tol 0.0006) | correct | A; key recomputed |
| homework-3 | `items[1].widget.accept` | 13.6% ($1.8 \times 252 \times 0.0003$) | correct | A |
| homework-3 | `items[1].widget.wrong.half` | slip half = 0.06804 (tol 0.0006) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| homework-3 | `items[1].feedback.correct` | 13.6% a year. | correct | A |
| homework-3 | `items[1].feedback.generic` | Not quite right. Turnover × 252 × cost. | correct | A |
| homework-3 | `items[1].feedback.byKey.half` | You halved the turnover. 1.8 is the two-sided figure. | correct | A |
| homework-3 | `items[1].explain.text` | $1.8 \times 252 = 453.6$ units of the book a year, each costing 0.03%: 13.6%. | correct | A |
| homework-3 | `items[2].prose` | A researcher believes a rule's true annual Sharpe ratio is 0.5. Daily data; use $SE \approx 1/\sqrt{\text{y... | correct | A |
| homework-3 | `items[2].widget.answer` | key 16 (tol 0) | correct | A; key recomputed |
| homework-3 | `items[2].widget.accept` | 16: $2/\sqrt{n} = 0.5$ gives $n = 16$ | correct | A |
| homework-3 | `items[2].widget.wrong.four` | slip four = 4 (tol 0) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| homework-3 | `items[2].widget.wrong.eight` | slip eight = 8 (tol 0) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| homework-3 | `items[2].feedback.correct` | Sixteen years: longer than most clean data sets. | correct | A |
| homework-3 | `items[2].feedback.generic` | Not quite right. Solve $0.5 = 2/\sqrt{n}$. | correct | A |
| homework-3 | `items[2].feedback.byKey.four` | Four years is enough for a Sharpe of 1. Halving the Sharpe needs four times the data. | correct | A |
| homework-3 | `items[2].feedback.byKey.eight` | The years grow with the square of $2/SR$, not linearly. | correct | A |
| homework-3 | `items[2].explain.text` | $0.5 = 2/\sqrt{n}$ gives $\sqrt{n} = 4$, $n = 16$. A modest edge cannot be confirmed by a backtest of norma... | correct | A |
| homework-3 | `items[3].prose` | A rule earns 10 bp a day gross with turnover 0.5. Its cost per unit traded is a 2 bp half spread plus impac... | correct | A |
| homework-3 | `items[3].widget.answer` | key 90 (tol 0.5) | correct | A; key recomputed |
| homework-3 | `items[3].widget.accept` | £90m: break-even cost $10/0.5 = 20$ bp, so $6\sqrt{B/10} = 18$ | correct | A |
| homework-3 | `items[3].widget.wrong.nospread` | slip nospread = 111.1 (tol 1) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| homework-3 | `items[3].widget.wrong.linear` | slip linear = 30 (tol 0.5) | correct | A; slip recomputed from its named mistake; window clear of the key (B) |
| homework-3 | `items[3].feedback.correct` | £90m. | correct | A |
| homework-3 | `items[3].feedback.generic` | Not quite right. Find the break-even cost first, then solve for $B$. | correct | A |
| homework-3 | `items[3].feedback.byKey.nospread` | You left out the 2 bp half spread: impact has only 18 bp to use. | correct | A |
| homework-3 | `items[3].feedback.byKey.linear` | You treated impact as linear in $B$. It grows with the square root. | correct | A |
| homework-3 | `items[3].explain.text` | Break-even cost is $10/0.5 = 20$ bp. Impact can use $20 - 2 = 18$ bp, so $\sqrt{B/10} = 3$ and $B = 90$. At... | correct | A |
| homework-3 | `items[4].prose` | Rule P is right on 40% of its active days, but its average winning day is three times its average losing day. | correct | arithmetic: 0.4 x 3 - 0.6 x 1 |
| homework-3 | `items[4].widget.options.a` | KEY: Its expected daily P&L is positive, so the low hit rate alone says nothing bad. | correct | arithmetic: 0.4 x 3 - 0.6 x 1 |
| homework-3 | `items[4].widget.options.b` | wrong option: It loses money: it is wrong more often than right. | correct | arithmetic: 0.4 x 3 - 0.6 x 1 |
| homework-3 | `items[4].widget.options.b.why` | Size matters as well as frequency: $0.4 \times 3 - 0.6 \times 1 = 0.6$ units a day. | correct | arithmetic: 0.4 x 3 - 0.6 x 1 |
| homework-3 | `items[4].widget.options.c` | wrong option: Its Sharpe ratio must be below 0.4. | correct | arithmetic: 0.4 x 3 - 0.6 x 1 |
| homework-3 | `items[4].widget.options.c.why` | The Sharpe ratio is not the hit rate. It depends on mean and sd. | correct | arithmetic: 0.4 x 3 - 0.6 x 1 |
| homework-3 | `items[4].widget.options.d` | wrong option: A hit rate below 0.5 is a sign of look-ahead. | correct | arithmetic: 0.4 x 3 - 0.6 x 1 |
| homework-3 | `items[4].widget.options.d.why` | Look-ahead tends to give hit rates that are too high, not too low. | correct | arithmetic: 0.4 x 3 - 0.6 x 1 |
| homework-3 | `items[4].feedback.correct` | Payoff size matters as much as hit rate. | correct | arithmetic: 0.4 x 3 - 0.6 x 1 |
| homework-3 | `items[4].feedback.generic` | Not quite right. Weigh each outcome by its size. | correct | arithmetic: 0.4 x 3 - 0.6 x 1 |
| homework-3 | `items[4].explain.text` | With wins of 3 and losses of 1, the expected day is $0.4 \times 3 - 0.6 \times 1 = 0.6$. Report the hit rat... | correct | arithmetic: 0.4 x 3 - 0.6 x 1 |
| homework-3 | `items[5].prose` | A tear sheet lists the worst falls. `drawdown_table(equity, k)` returns the `k` deepest drawdown spells, de... | correct | C: rule A's worst spell; grade-all |
| homework-3 | `items[5].widget.solution` | solution: return rows[:k] | correct | C: rule A's worst spell; grade-all; solution passes, starter fails (grade-all --code; l8 under my runs) |
| homework-3 | `items[5].widget.tests` | 6 hidden tests, e.g. drawdown_table(eq, 2) -> [('2024-01-02', '2024-01-03', '2024-01-05', -0.1), ('2024-01-... | correct | C: rule A's worst spell; grade-all |
| homework-3 | `items[5].widget.how` | Check runs 6 hidden tests: an eight-day hand curve with two spells (one still open) at k = 1, 2 and 5, a ri... | correct | C: rule A's worst spell; grade-all |
| homework-3 | `items[5].feedback.correct` | Rule A's worst spell is still open: July 2022, August 2023, no recovery. | correct | C: rule A's worst spell; grade-all |
| homework-3 | `items[5].feedback.generic` | Not quite right. Check where a spell starts and what ends it. | correct | C: rule A's worst spell; grade-all |
| homework-3 | `items[5].explain.text` | One pass keeps the current peak and the lowest point since it. A return to the peak closes the spell; one s... | correct | C: rule A's worst spell; grade-all |
| homework-3 | `items[6].prose` | Put level 3 together. `tear_sheet` runs the momentum rule through `backtest` and returns `{"strategy": ...,... | correct | C: -0.204; equity below zero at c = 1; grade-all |
| homework-3 | `items[6].widget.solution` | solution: "buy_and_hold": metrics(bench, bpos, bench)} | correct | C: -0.204; equity below zero at c = 1; grade-all; solution passes, starter fails (grade-all --code; l8 under my runs) |
| homework-3 | `items[6].widget.tests` | 7 hidden tests, e.g. tear_sheet(bars, 1, c=0.25)['strategy'] -> {'ann_return': -0.0559, 'ann_vol': 0.192, '... | correct | C: -0.204; equity below zero at c = 1; grade-all |
| homework-3 | `items[6].widget.how` | Check runs 6 hidden tests on `bars = make_bars()` and `make_bars(300)`, at lookbacks 1, 2, 5 and 20. They u... | correct | C: -0.204; equity below zero at c = 1; grade-all |
| homework-3 | `items[6].feedback.correct` | Even at $c = 0.25$, rule A's net Sharpe falls to −0.204. At $c = 1$ its equity goes below zero: the engine ... | correct | C: -0.204; equity below zero at c = 1; grade-all |
| homework-3 | `items[6].feedback.generic` | Not quite right. Compare one key at a time: the cost function is the usual culprit. | correct | C: -0.204; equity below zero at c = 1; grade-all |
| homework-3 | `items[6].explain.text` | One cost function charges both sides, so the comparison is net against net. The positions are shifted one d... | correct | C: -0.204; equity below zero at c = 1; grade-all |
| homework-3 | `items[7].widget.prompt` | A strategy is pitched as "market-neutral alpha" with this backtest of six years of daily data: annualised S... | correct | C: 0.41, 2.7, 0.43, 11.3%, 22.7% |
| homework-3 | `items[7].widget.model (paragraph 1)` | **Sharpe 1.1.** Good if it is net of costs; first ask whether it is. With six years of daily data its stand... | correct | C: 0.41, 2.7, 0.43, 11.3%, 22.7% |
| homework-3 | `items[7].widget.model (paragraph 2)` | **Maximum drawdown −38%.** Very deep for a Sharpe of 1.1. At a typical 15% volatility the return would be a... | correct | C: 0.41, 2.7, 0.43, 11.3%, 22.7% |
| homework-3 | `items[7].widget.model (paragraph 3)` | **Turnover 1.8 a day.** At 2.5 bp per unit traded the drag is $1.8 \times 252 \times 0.00025 = 11.3\%$ a ye... | correct | C: 0.41, 2.7, 0.43, 11.3%, 22.7% |
| homework-3 | `items[7].widget.model (paragraph 4)` | **Beta 0.9.** This contradicts "market-neutral": the strategy carries 90% of the market. Much of its Sharpe... | correct | C: 0.41, 2.7, 0.43, 11.3%, 22.7% |
| homework-3 | `items[7].widget.model (paragraph 5)` | **Ask for:** net and gross figures at a stated cost, and the index's Sharpe and drawdown over the same year... | correct | C: 0.41, 2.7, 0.43, 11.3%, 22.7% |
| homework-3 | `items[7].widget.model (paragraph 6)` | **First line of the note:** net Sharpe against the benchmark's, maximum drawdown −38%, beta 0.9. For exampl... | correct | C: 0.41, 2.7, 0.43, 11.3%, 22.7% |
| homework-3 | `items[7].widget.rubric[0]` | Asks whether the Sharpe is net of costs | correct | C: 0.41, 2.7, 0.43, 11.3%, 22.7% |
| homework-3 | `items[7].widget.rubric[1]` | Gives the standard error, about 0.4 for six years, and reads 1.1 against it | correct | C: 0.41, 2.7, 0.43, 11.3%, 22.7% |
| homework-3 | `items[7].widget.rubric[2]` | Reads −38% as deep for the Sharpe, with Calmar or years-of-gains reasoning | correct | C: 0.41, 2.7, 0.43, 11.3%, 22.7% |
| homework-3 | `items[7].widget.rubric[3]` | Computes the cost drag from turnover 1.8 (about 11% a year at 2.5 bp) and links it to net Sharpe or capacity | correct | C: 0.41, 2.7, 0.43, 11.3%, 22.7% |
| homework-3 | `items[7].widget.rubric[4]` | Names beta 0.9 as the number that contradicts market-neutral, and says the Sharpe and drawdown may be the m... | correct | C: 0.41, 2.7, 0.43, 11.3%, 22.7% |
| homework-3 | `items[7].widget.rubric[5]` | Asks for the benchmark's figures over the same years and an alpha | correct | C: 0.41, 2.7, 0.43, 11.3%, 22.7% |
| homework-3 | `items[7].widget.rubric[6]` | First line has net Sharpe against the benchmark, maximum drawdown and beta | correct | C: 0.41, 2.7, 0.43, 11.3%, 22.7% |
| homework-3 | `items[7].feedback.correct` | Compare your note with the model answer and mark it against the rubric. | correct | C: 0.41, 2.7, 0.43, 11.3%, 22.7% |
| homework-3 | `items[7].feedback.generic` | Compare your note with the model answer and mark it against the rubric. | correct | C: 0.41, 2.7, 0.43, 11.3%, 22.7% |
| homework-3 | `items[7].explain.text` | Each number answers a different question: is it real, how much can it hurt, what does it cost, and where do... | correct | C: 0.41, 2.7, 0.43, 11.3%, 22.7% |
