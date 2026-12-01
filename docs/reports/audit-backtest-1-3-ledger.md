# Claim ledger: backtest L1 to L3, blind audit round 1

Base commit 8585b9b. Files: l1 to l12, review-1 to review-3, homework-1 to homework-3. One row for every prose claim, graded key, slip, accept line, option and its why, hint, feedback line, explanation, summary line, model answer and rubric line, plus one row per code widget for its hidden tests.

Rows: 2633. Verdicts: correct 2594, imprecise 16, misleading 1, wrong 22.

Basis shorthand: "script section A to D" is `docs/reports/backtest-L1-3-concepts.py` (A graded numbers and slips recomputed from the JSON; B the course's own engine on `make_bars()`; C Monte Carlo and 40 fresh seeds; D wrong programs through the page grader). Sources are named in full in `docs/reviews/audit-backtest-1-3.md`.

| file | JSON path | claim | verdict | basis |
|---|---|---|---|---|
| l1-one-bar-at-a-time | objectives[0] | Design an event loop that can only see past data. | correct | lesson header |
| l1-one-bar-at-a-time | objectives[1] | Write the loop and a vectorised version, and test that they agree. | correct | lesson header |
| l1-one-bar-at-a-time | screens[0].prose | We build a backtesting engine one function per code screen, and later screens load your earlier ones. At th... | correct | López de Prado, AFML ch. 11 (backtesting pitfalls), ch. 12 named; chapter titles checked |
| l1-one-bar-at-a-time | screens[1].prose | Twelve daily bars of one share, oldest first, prices in £. Our first rule: **buy when today's close is abov... | correct | rows of the table: 100.28 > 99.59; decide at the close, fill later; Chan, Quantitative Trading, ch. 3 (look-ahead bias) |
| l1-one-bar-at-a-time | screens[1].widget.answer | ["r1"] | correct | rows of the table: 100.28 > 99.59; decide at the close, fill later; Chan, Quantitative Trading, ch. 3 (look-ahead bias); key checked against the screen |
| l1-one-bar-at-a-time | screens[1].hints[0].text | The rule compares two closes. Which row is the first to have a yesterday? | correct | rows of the table: 100.28 > 99.59; decide at the close, fill later; Chan, Quantitative Trading, ch. 3 (look-ahead bias) |
| l1-one-bar-at-a-time | screens[1].hints[1].text | Row 0 is the first bar we have. Nothing comes before it. | correct | rows of the table: 100.28 > 99.59; decide at the close, fill later; Chan, Quantitative Trading, ch. 3 (look-ahead bias) |
| l1-one-bar-at-a-time | screens[1].hints[2].text | Row 1 has row 0 as its yesterday, and 100.28 beats 99.59. | correct | rows of the table: 100.28 > 99.59; decide at the close, fill later; Chan, Quantitative Trading, ch. 3 (look-ahead bias) |
| l1-one-bar-at-a-time | screens[1].feedback.generic | Not quite right. Find the first row whose close can be compared with the close before it. | correct | rows of the table: 100.28 > 99.59; decide at the close, fill later; Chan, Quantitative Trading, ch. 3 (look-ahead bias) |
| l1-one-bar-at-a-time | screens[1].feedback.byKey.r0 | Row 0 has no yesterday in the data, so the rule has nothing to compare it with. | correct | rows of the table: 100.28 > 99.59; decide at the close, fill later; Chan, Quantitative Trading, ch. 3 (look-ahead bias) |
| l1-one-bar-at-a-time | screens[1].feedback.byKey.r2 | Row 2 is where the trade can first be filled, at its open. The rule itself spoke a row earlier, at row 1's ... | correct | rows of the table: 100.28 > 99.59; decide at the close, fill later; Chan, Quantitative Trading, ch. 3 (look-ahead bias) |
| l1-one-bar-at-a-time | screens[1].explain.text | Row 1 is the first bar with a yesterday, and its close of 100.28 beats 99.59. The decision comes after row ... | correct | rows of the table: 100.28 > 99.59; decide at the close, fill later; Chan, Quantitative Trading, ch. 3 (look-ahead bias) |
| l1-one-bar-at-a-time | screens[1].explain.canvas.caption | Decide at row 1's close; fill no earlier than row 2's open. | correct | rows of the table: 100.28 > 99.59; decide at the close, fill later; Chan, Quantitative Trading, ch. 3 (look-ahead bias) |
| l1-one-bar-at-a-time | screens[2].prose | The same twelve closes as cells. Move the slider to step the pointer `now` forward one bar at a time. The b... | correct | bars 0 to 7 are 8 rows; recomputed (script section A) |
| l1-one-bar-at-a-time | screens[2].question | Step to bar 7. How many rows of history can the strategy read there? | correct | bars 0 to 7 are 8 rows; recomputed (script section A) |
| l1-one-bar-at-a-time | screens[2].widget.answer | 8 | correct | bars 0 to 7 are 8 rows; recomputed (script section A) |
| l1-one-bar-at-a-time | screens[2].widget.accept | 8: bars 0 to 7, today's bar included. | correct | bars 0 to 7 are 8 rows; recomputed (script section A) |
| l1-one-bar-at-a-time | screens[2].widget.wrong[0].value | 7 | correct | bars 0 to 7 are 8 rows; recomputed (script section A) |
| l1-one-bar-at-a-time | screens[2].widget.wrong[1].value | 12 | correct | bars 0 to 7 are 8 rows; recomputed (script section A) |
| l1-one-bar-at-a-time | screens[2].hints[0].text | Count the lit cells when the pointer is on bar 7. | correct | bars 0 to 7 are 8 rows; recomputed (script section A) |
| l1-one-bar-at-a-time | screens[2].hints[1].text | Bars are numbered from 0, so bar 7 is the eighth bar. | correct | bars 0 to 7 are 8 rows; recomputed (script section A) |
| l1-one-bar-at-a-time | screens[2].hints[2].text | Bars 0, 1, ..., 7 make 8 rows. | correct | bars 0 to 7 are 8 rows; recomputed (script section A) |
| l1-one-bar-at-a-time | screens[2].feedback.generic | Not quite right. Count every lit cell, including the one under the pointer. | correct | bars 0 to 7 are 8 rows; recomputed (script section A) |
| l1-one-bar-at-a-time | screens[2].feedback.byKey.seven | You left out bar 7 itself. The strategy decides after bar 7's close, so that bar is history too. | correct | bars 0 to 7 are 8 rows; recomputed (script section A) |
| l1-one-bar-at-a-time | screens[2].feedback.byKey.all | You counted the greyed bars as well. Bars 8 to 11 are the future at bar 7. | correct | bars 0 to 7 are 8 rows; recomputed (script section A) |
| l1-one-bar-at-a-time | screens[2].explain.text | At bar 7 the strategy reads bars 0 to 7, eight rows, and nothing after. Each step adds one row to the histo... | correct | bars 0 to 7 are 8 rows; recomputed (script section A) |
| l1-one-bar-at-a-time | screens[3].prose | What you just did with the slider is an **event loop**: for each bar, hand the strategy the history up to a... | correct | iloc[: t + 1] is rows 0..t (pandas documentation, iloc slicing); mutants through the page grader (script section D) |
| l1-one-bar-at-a-time | screens[3].widget.how | Check runs 7 hidden tests on `hand_bars()` and `make_bars(n)`, both already defined, with `up_day`, a 3-day... | correct | iloc[: t + 1] is rows 0..t (pandas documentation, iloc slicing); mutants through the page grader (script section D) |
| l1-one-bar-at-a-time | screens[3].hints[0].text | `bars.iloc[a:b]` takes rows by position, from `a` up to but not including `b`. | correct | iloc[: t + 1] is rows 0..t (pandas documentation, iloc slicing); mutants through the page grader (script section D) |
| l1-one-bar-at-a-time | screens[3].hints[1].text | Bar `t` must be in the history, so the slice ends at `t + 1`. | correct | iloc[: t + 1] is rows 0..t (pandas documentation, iloc slicing); mutants through the page grader (script section D) |
| l1-one-bar-at-a-time | screens[3].hints[2].text | `history = bars.iloc[: t + 1]`, then `targets.append(decide(history))`. | correct | iloc[: t + 1] is rows 0..t (pandas documentation, iloc slicing); mutants through the page grader (script section D) |
| l1-one-bar-at-a-time | screens[3].feedback.generic | Some tests failed. Slice `bars.iloc[: t + 1]` at each step and append what `decide` returns. | correct | iloc[: t + 1] is rows 0..t (pandas documentation, iloc slicing); mutants through the page grader (script section D) |
| l1-one-bar-at-a-time | screens[3].feedback.byKey.test-3 | The spy saw the wrong number of rows. At bar `t` the history holds `t + 1` rows: use `iloc[: t + 1]`. | correct | iloc[: t + 1] is rows 0..t (pandas documentation, iloc slicing); mutants through the page grader (script section D) |
| l1-one-bar-at-a-time | screens[3].feedback.byKey.test-5 | A call saw a bar after `t`. That is look-ahead: the slice must stop at bar `t`. | wrong | mutants through the page grader (script section D): a slice past bar t (iloc[: t + 2], or the whole frame) first fails test 1 |
| l1-one-bar-at-a-time | screens[3].explain.text | The slice `bars.iloc[: t + 1]` is the only line that matters: it hands over bars 0 to `t` and nothing else.... | correct | iloc[: t + 1] is rows 0..t (pandas documentation, iloc slicing); mutants through the page grader (script section D) |
| l1-one-bar-at-a-time | screens[4].prose | Same loop, real calendar. It is Tuesday 10 March, just after the close, and `decide` is running for that ba... | correct | point-in-time rule: a value is usable from its publication date; López de Prado, AFML ch. 11 (backtesting pitfalls); 10 March 2020 is a Tuesday, 2020 is a leap year |
| l1-one-bar-at-a-time | screens[4].question | Which can `decide` use on Tuesday 10 March? Select all that apply. | correct | point-in-time rule: a value is usable from its publication date; López de Prado, AFML ch. 11 (backtesting pitfalls); 10 March 2020 is a Tuesday, 2020 is a leap year |
| l1-one-bar-at-a-time | screens[4].widget.options[0].text | Tuesday's high | correct | point-in-time rule: a value is usable from its publication date; López de Prado, AFML ch. 11 (backtesting pitfalls); 10 March 2020 is a Tuesday, 2020 is a leap year |
| l1-one-bar-at-a-time | screens[4].widget.options[1].text | Tuesday's volume | correct | point-in-time rule: a value is usable from its publication date; López de Prado, AFML ch. 11 (backtesting pitfalls); 10 March 2020 is a Tuesday, 2020 is a leap year |
| l1-one-bar-at-a-time | screens[4].widget.options[2].text | Tuesday's close | correct | point-in-time rule: a value is usable from its publication date; López de Prado, AFML ch. 11 (backtesting pitfalls); 10 March 2020 is a Tuesday, 2020 is a leap year |
| l1-one-bar-at-a-time | screens[4].widget.options[3].text | Wednesday's open | correct | point-in-time rule: a value is usable from its publication date; López de Prado, AFML ch. 11 (backtesting pitfalls); 10 March 2020 is a Tuesday, 2020 is a leap year |
| l1-one-bar-at-a-time | screens[4].widget.options[3].why | Wednesday's open happens tomorrow morning. You can trade at it, but you cannot read it tonight. | correct | point-in-time rule: a value is usable from its publication date; López de Prado, AFML ch. 11 (backtesting pitfalls); 10 March 2020 is a Tuesday, 2020 is a leap year |
| l1-one-bar-at-a-time | screens[4].widget.options[4].text | February's figure | correct | point-in-time rule: a value is usable from its publication date; López de Prado, AFML ch. 11 (backtesting pitfalls); 10 March 2020 is a Tuesday, 2020 is a leap year |
| l1-one-bar-at-a-time | screens[4].widget.options[4].why | February's figure is published on 15 March, five days from now. Using it on the 10th is look-ahead. | correct | point-in-time rule: a value is usable from its publication date; López de Prado, AFML ch. 11 (backtesting pitfalls); 10 March 2020 is a Tuesday, 2020 is a leap year |
| l1-one-bar-at-a-time | screens[4].widget.options[5].text | January's figure | correct | point-in-time rule: a value is usable from its publication date; López de Prado, AFML ch. 11 (backtesting pitfalls); 10 March 2020 is a Tuesday, 2020 is a leap year |
| l1-one-bar-at-a-time | screens[4].hints[0].text | For each item ask: has it been printed by Tuesday evening? | correct | point-in-time rule: a value is usable from its publication date; López de Prado, AFML ch. 11 (backtesting pitfalls); 10 March 2020 is a Tuesday, 2020 is a leap year |
| l1-one-bar-at-a-time | screens[4].hints[1].text | Every number in Tuesday's own bar is final once the market shuts. | correct | point-in-time rule: a value is usable from its publication date; López de Prado, AFML ch. 11 (backtesting pitfalls); 10 March 2020 is a Tuesday, 2020 is a leap year |
| l1-one-bar-at-a-time | screens[4].hints[2].text | Tuesday's high, volume and close, plus January's figure (published 15 February). Not Wednesday's open, not ... | correct | point-in-time rule: a value is usable from its publication date; López de Prado, AFML ch. 11 (backtesting pitfalls); 10 March 2020 is a Tuesday, 2020 is a leap year |
| l1-one-bar-at-a-time | screens[4].feedback.generic | Not quite right. Keep only what has been published by Tuesday evening. | correct | point-in-time rule: a value is usable from its publication date; López de Prado, AFML ch. 11 (backtesting pitfalls); 10 March 2020 is a Tuesday, 2020 is a leap year |
| l1-one-bar-at-a-time | screens[4].feedback.byKey.open | Wednesday's open is tomorrow's price. The order can fill there, but the decision cannot read it. | correct | point-in-time rule: a value is usable from its publication date; López de Prado, AFML ch. 11 (backtesting pitfalls); 10 March 2020 is a Tuesday, 2020 is a leap year |
| l1-one-bar-at-a-time | screens[4].feedback.byKey.feb | February's figure describes the past, but it is not published until 15 March. What matters is when a number... | correct | point-in-time rule: a value is usable from its publication date; López de Prado, AFML ch. 11 (backtesting pitfalls); 10 March 2020 is a Tuesday, 2020 is a leap year |
| l1-one-bar-at-a-time | screens[4].explain.text | A value is usable at bar `t` when it was known by then, not when the thing it describes happened. February ... | correct | point-in-time rule: a value is usable from its publication date; López de Prado, AFML ch. 11 (backtesting pitfalls); 10 March 2020 is a Tuesday, 2020 is a leap year |
| l1-one-bar-at-a-time | screens[4].explain.canvas.caption | Known on Tuesday evening: Tuesday's bar and anything published by then. | correct | point-in-time rule: a value is usable from its publication date; López de Prado, AFML ch. 11 (backtesting pitfalls); 10 March 2020 is a Tuesday, 2020 is a leap year |
| l1-one-bar-at-a-time | screens[5].prose | The loop calls `decide` once per bar, so it is slow. Pandas does a whole column at once: `close.pct_change(... | correct | pct_change(k) is close/close.shift(k) - 1, NaN for the first k rows (pandas documentation); mutants through the page grader (script section D) |
| l1-one-bar-at-a-time | screens[5].widget.how | Check runs 7 hidden tests: a five-bar hand series at lookbacks 1, 2 and 5 (longer than the data), then thre... | correct | pct_change(k) is close/close.shift(k) - 1, NaN for the first k rows (pandas documentation); mutants through the page grader (script section D) |
| l1-one-bar-at-a-time | screens[5].hints[0].text | `np.sign` of a Series is a Series of −1, 0 and 1, and NaN stays NaN. | correct | pct_change(k) is close/close.shift(k) - 1, NaN for the first k rows (pandas documentation); mutants through the page grader (script section D) |
| l1-one-bar-at-a-time | screens[5].hints[1].text | The first `lookback` returns are NaN: there is no bar that far back. | correct | pct_change(k) is close/close.shift(k) - 1, NaN for the first k rows (pandas documentation); mutants through the page grader (script section D) |
| l1-one-bar-at-a-time | screens[5].hints[2].text | `ret = close.pct_change(lookback)`, then `return np.sign(ret).fillna(0)`. | correct | pct_change(k) is close/close.shift(k) - 1, NaN for the first k rows (pandas documentation); mutants through the page grader (script section D) |
| l1-one-bar-at-a-time | screens[5].feedback.generic | Some tests failed. Take `np.sign(close.pct_change(lookback))` and replace the NaNs with 0. | correct | pct_change(k) is close/close.shift(k) - 1, NaN for the first k rows (pandas documentation); mutants through the page grader (script section D) |
| l1-one-bar-at-a-time | screens[5].feedback.byKey.test-7 | Some targets are NaN. A bar with no signal yet must hold nothing: `fillna(0)`. | wrong | mutants through the page grader (script section D): targets left NaN first fail test 1 |
| l1-one-bar-at-a-time | screens[5].feedback.byKey.test-5 | Your targets differ from the loop's on `make_bars(60)`. Check that you used `pct_change(lookback)` on `clos... | wrong | mutants through the page grader (script section D): a shift, either way, first fails test 1 |
| l1-one-bar-at-a-time | screens[5].explain.text | One line does what the loop does in sixty calls. But the line can reach forward: `close.pct_change(lookback... | correct | pct_change(k) is close/close.shift(k) - 1, NaN for the first k rows (pandas documentation); mutants through the page grader (script section D) |
| l1-one-bar-at-a-time | screens[6].prose | Edge case. The rule now uses a 5-day lookback: the sign of the return from bar $t - 5$ to bar $t$. The cell... | correct | bar t needs bar t - 5, so bars 0 to 4 have no return |
| l1-one-bar-at-a-time | screens[6].question | Tap every bar whose target must be 0 because the 5-day return does not exist yet. | correct | bar t needs bar t - 5, so bars 0 to 4 have no return |
| l1-one-bar-at-a-time | screens[6].widget.answer | ["c0", "c1", "c2", "c3", "c4"] | correct | bar t needs bar t - 5, so bars 0 to 4 have no return; key checked against the screen |
| l1-one-bar-at-a-time | screens[6].widget.wrong[0].set | ["c0", "c1", "c2", "c3"] | correct | bar t needs bar t - 5, so bars 0 to 4 have no return; key checked against the screen |
| l1-one-bar-at-a-time | screens[6].widget.wrong[1].set | ["c0", "c1", "c2", "c3", "c4", "c5"] | correct | bar t needs bar t - 5, so bars 0 to 4 have no return; key checked against the screen |
| l1-one-bar-at-a-time | screens[6].hints[0].text | At bar $t$ the rule needs the close at bar $t - 5$. | correct | bar t needs bar t - 5, so bars 0 to 4 have no return |
| l1-one-bar-at-a-time | screens[6].hints[1].text | Bar 5 can look back to bar 0. Bar 4 would need bar −1. | correct | bar t needs bar t - 5, so bars 0 to 4 have no return |
| l1-one-bar-at-a-time | screens[6].hints[2].text | Bars 0 to 4 have no 5-day return: five bars, target 0 each. | correct | bar t needs bar t - 5, so bars 0 to 4 have no return |
| l1-one-bar-at-a-time | screens[6].feedback.generic | Not quite right. Shade each bar that cannot reach five bars back. | correct | bar t needs bar t - 5, so bars 0 to 4 have no return |
| l1-one-bar-at-a-time | screens[6].feedback.byKey.four | You stopped at bar 3. Bar 4 needs the close at bar −1, which does not exist. | correct | bar t needs bar t - 5, so bars 0 to 4 have no return |
| l1-one-bar-at-a-time | screens[6].feedback.byKey.six | Bar 5 can use bar 0 as its start, so its 5-day return exists. | correct | bar t needs bar t - 5, so bars 0 to 4 have no return |
| l1-one-bar-at-a-time | screens[6].explain.text | The first `lookback` bars have no signal, so their target is 0, never NaN. A NaN target would spread throug... | correct | bar t needs bar t - 5, so bars 0 to 4 have no return |
| l1-one-bar-at-a-time | screens[6].explain.canvas.caption | Bars 0 to 4: no 5-day return yet. | correct | bar t needs bar t - 5, so bars 0 to 4 have no return |
| l1-one-bar-at-a-time | screens[7].prose | A colleague's rule: buy when the close is above `df["close"].rolling(5, center=True).mean()`. It backtests ... | correct | rolling(5, center=True) at t covers t-2..t+2 (pandas documentation); Chan, Quantitative Trading, ch. 3 (look-ahead bias) |
| l1-one-bar-at-a-time | screens[7].question | Tap the closes that the average at bar 7 uses. | correct | rolling(5, center=True) at t covers t-2..t+2 (pandas documentation); Chan, Quantitative Trading, ch. 3 (look-ahead bias) |
| l1-one-bar-at-a-time | screens[7].widget.answer | ["c5", "c6", "c7", "c8", "c9"] | correct | rolling(5, center=True) at t covers t-2..t+2 (pandas documentation); Chan, Quantitative Trading, ch. 3 (look-ahead bias); key checked against the screen |
| l1-one-bar-at-a-time | screens[7].widget.wrong[0].set | ["c3", "c4", "c5", "c6", "c7"] | correct | rolling(5, center=True) at t covers t-2..t+2 (pandas documentation); Chan, Quantitative Trading, ch. 3 (look-ahead bias); key checked against the screen |
| l1-one-bar-at-a-time | screens[7].hints[0].text | `center=True` puts the label in the middle of the window, not at its end. | correct | rolling(5, center=True) at t covers t-2..t+2 (pandas documentation); Chan, Quantitative Trading, ch. 3 (look-ahead bias) |
| l1-one-bar-at-a-time | screens[7].hints[1].text | A 5-bar window centred on bar 7 has two bars on each side. | correct | rolling(5, center=True) at t covers t-2..t+2 (pandas documentation); Chan, Quantitative Trading, ch. 3 (look-ahead bias) |
| l1-one-bar-at-a-time | screens[7].hints[2].text | Bars 5, 6, 7, 8 and 9. | correct | rolling(5, center=True) at t covers t-2..t+2 (pandas documentation); Chan, Quantitative Trading, ch. 3 (look-ahead bias) |
| l1-one-bar-at-a-time | screens[7].feedback.generic | Not quite right. Put bar 7 in the middle of five bars. | correct | rolling(5, center=True) at t covers t-2..t+2 (pandas documentation); Chan, Quantitative Trading, ch. 3 (look-ahead bias) |
| l1-one-bar-at-a-time | screens[7].feedback.byKey.trailing | You picked the trailing window, bars 3 to 7. With `center=True` pandas centres the window on bar 7, so it r... | correct | rolling(5, center=True) at t covers t-2..t+2 (pandas documentation); Chan, Quantitative Trading, ch. 3 (look-ahead bias) |
| l1-one-bar-at-a-time | screens[7].explain.text | The centred mean at bar 7 averages bars 5 to 9, so the rule compares today with two closes it cannot have s... | correct | rolling(5, center=True) at t covers t-2..t+2 (pandas documentation); Chan, Quantitative Trading, ch. 3 (look-ahead bias) |
| l1-one-bar-at-a-time | screens[7].explain.canvas.caption | Bars 8 and 9 are greyed: the loop never hands them over. | correct | rolling(5, center=True) at t covers t-2..t+2 (pandas documentation); Chan, Quantitative Trading, ch. 3 (look-ahead bias) |
| l1-one-bar-at-a-time | screens[8].prose | You wrote both halves of the design. The rule is $\text{target}_t = f(\text{bar}_0, \ldots, \text{bar}_t)$,... | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias): an event loop cannot read rows it is not given |
| l1-one-bar-at-a-time | screens[8].widget.options[0].text | It cannot see the future by construction, so it is the reference the fast version must match | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias): an event loop cannot read rows it is not given |
| l1-one-bar-at-a-time | screens[8].widget.options[1].text | It is faster on long histories | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias): an event loop cannot read rows it is not given |
| l1-one-bar-at-a-time | screens[8].widget.options[1].why | You picked speed, but the loop is the slow one: it slices the history and calls `decide` once per bar. | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias): an event loop cannot read rows it is not given |
| l1-one-bar-at-a-time | screens[8].widget.options[2].text | It gives a more realistic, lower Sharpe ratio | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias): an event loop cannot read rows it is not given |
| l1-one-bar-at-a-time | screens[8].widget.options[2].why | Run on the same honest rule, both give the same targets and so the same Sharpe. A difference means one of t... | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias): an event loop cannot read rows it is not given |
| l1-one-bar-at-a-time | screens[8].widget.options[3].text | It fills orders at better prices | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias): an event loop cannot read rows it is not given |
| l1-one-bar-at-a-time | screens[8].widget.options[3].why | Neither version fills anything yet. Both only produce targets; fills come in lesson 5. | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias): an event loop cannot read rows it is not given |
| l1-one-bar-at-a-time | screens[8].feedback.generic | Not quite right. Think about which version could read tomorrow by mistake. | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias): an event loop cannot read rows it is not given |
| l1-one-bar-at-a-time | screens[8].explain.text | The loop hands over bars 0 to `t` and nothing else, so no rule run through it can peek. The vectorised vers... | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias): an event loop cannot read rows it is not given |
| l1-one-bar-at-a-time | screens[9].prose | The loop's safety rests on one slice. Each candidate below runs without an error on a DataFrame of bars. | correct | iloc slice ends (pandas documentation) |
| l1-one-bar-at-a-time | screens[9].widget.options[0].text | `bars.iloc[: t + 1]` | correct | iloc slice ends (pandas documentation) |
| l1-one-bar-at-a-time | screens[9].widget.options[1].text | `bars.iloc[:t]` | correct | iloc slice ends (pandas documentation) |
| l1-one-bar-at-a-time | screens[9].widget.options[1].why | You left out bar `t` itself. Its close is known when we decide after the close, so this throws a day away a... | correct | iloc slice ends (pandas documentation) |
| l1-one-bar-at-a-time | screens[9].widget.options[2].text | `bars.iloc[: t + 2]` | correct | iloc slice ends (pandas documentation) |
| l1-one-bar-at-a-time | screens[9].widget.options[2].why | You included bar `t + 1`, tomorrow's bar. The strategy would read tomorrow's close today. | correct | iloc slice ends (pandas documentation) |
| l1-one-bar-at-a-time | screens[9].widget.options[3].text | `bars.iloc[t:]` | correct | iloc slice ends (pandas documentation) |
| l1-one-bar-at-a-time | screens[9].widget.options[3].why | You took bar `t` and everything after it: the whole future and none of the past. | correct | iloc slice ends (pandas documentation) |
| l1-one-bar-at-a-time | screens[9].hints[0].text | `iloc[a:b]` stops before position `b`. | correct | iloc slice ends (pandas documentation) |
| l1-one-bar-at-a-time | screens[9].hints[1].text | We want positions 0, 1, ..., `t`, so the stop is `t + 1`. | correct | iloc slice ends (pandas documentation) |
| l1-one-bar-at-a-time | screens[9].hints[2].text | `bars.iloc[: t + 1]` holds `t + 1` rows, ending at bar `t`. | correct | iloc slice ends (pandas documentation) |
| l1-one-bar-at-a-time | screens[9].feedback.generic | Not quite right. Find the slice that ends exactly at bar `t`. | correct | iloc slice ends (pandas documentation) |
| l1-one-bar-at-a-time | screens[9].feedback.byKey.lag | That slice is safe but late: it drops today's bar, which is known at the close. | correct | iloc slice ends (pandas documentation) |
| l1-one-bar-at-a-time | screens[9].feedback.byKey.ahead | That slice reaches tomorrow: one row of look-ahead. | correct | iloc slice ends (pandas documentation) |
| l1-one-bar-at-a-time | screens[9].explain.text | `iloc` stops before its end, so `: t + 1` ends at bar `t`. One less is a needless one-day lag; one more is ... | correct | iloc slice ends (pandas documentation) |
| l1-one-bar-at-a-time | screens[10].prose | A desk's researcher prototypes a rule in vectorised pandas on five years of bars: annualised Sharpe 1.3. Be... | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias); deterministic engines on the same bars must agree |
| l1-one-bar-at-a-time | screens[10].widget.options[0].text | Trust the replay, and find where the vectorised code uses data the loop never hands over | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias); deterministic engines on the same bars must agree |
| l1-one-bar-at-a-time | screens[10].widget.options[1].text | Report the average, 0.85 | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias); deterministic engines on the same bars must agree |
| l1-one-bar-at-a-time | screens[10].widget.options[1].why | You averaged a correct number with a wrong one. The two engines should agree exactly on the same rule; a ga... | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias); deterministic engines on the same bars must agree |
| l1-one-bar-at-a-time | screens[10].widget.options[2].text | Trust the prototype: the replay is slower and adds noise | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias); deterministic engines on the same bars must agree |
| l1-one-bar-at-a-time | screens[10].widget.options[2].why | You treated the replay as noisy. With the same rule and data it is deterministic; it is lower because it ca... | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias); deterministic engines on the same bars must agree |
| l1-one-bar-at-a-time | screens[10].widget.options[3].text | Rerun both with a new random seed | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias); deterministic engines on the same bars must agree |
| l1-one-bar-at-a-time | screens[10].widget.options[3].why | Neither engine is random. The same bars give the same targets every time, so a rerun gives 1.3 and 0.4 again. | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias); deterministic engines on the same bars must agree |
| l1-one-bar-at-a-time | screens[10].hints[0].text | Both engines saw the same rule and the same bars. | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias); deterministic engines on the same bars must agree |
| l1-one-bar-at-a-time | screens[10].hints[1].text | Only one of them can hand the rule a bar from the future. | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias); deterministic engines on the same bars must agree |
| l1-one-bar-at-a-time | screens[10].hints[2].text | The replay is the reference. A higher prototype Sharpe points to a peek, such as a `shift(-1)` or a centred... | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias); deterministic engines on the same bars must agree |
| l1-one-bar-at-a-time | screens[10].feedback.generic | Not quite right. Ask which engine could have read a bar it should not have. | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias); deterministic engines on the same bars must agree |
| l1-one-bar-at-a-time | screens[10].feedback.byKey.avg | Averaging hides the bug. Find the line where the two disagree. | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias); deterministic engines on the same bars must agree |
| l1-one-bar-at-a-time | screens[10].feedback.byKey.proto | Speed has nothing to do with it. The replay is lower because it cannot see ahead. | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias); deterministic engines on the same bars must agree |
| l1-one-bar-at-a-time | screens[10].explain.text | When an interviewer asks about an "event-driven backtester", they mean this loop: bars arrive one at a time... | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias); deterministic engines on the same bars must agree |
| l1-one-bar-at-a-time | summary.ideas[0] | An event loop hands the strategy bars 0 to $t$, records its target and moves on, so it cannot read the future. | correct | restates screens 3 to 8 |
| l1-one-bar-at-a-time | summary.ideas[1] | A value is usable at bar $t$ only if it was known by then: today's bar yes, tomorrow's open and unpublished... | correct | restates screens 3 to 8 |
| l1-one-bar-at-a-time | summary.ideas[2] | The vectorised version is fast but one `shift(-1)` from peeking, so a test checks that it agrees with the l... | correct | restates screens 3 to 8 |
| l1-one-bar-at-a-time | summary.formula.name | History at bar $t$ | correct | restates screens 3 to 8 |
| l1-one-bar-at-a-time | summary.formula.tex | \text{history}_t = (\text{bar}_0, \text{bar}_1, \ldots, \text{bar}_t) | correct | restates screens 3 to 8 |
| l1-one-bar-at-a-time | summary.formula.note | In pandas: `bars.iloc[: t + 1]`. | correct | restates screens 3 to 8 |
| l1-one-bar-at-a-time | summary.trap | `rolling(5, center=True)` looks two bars ahead. Any window, shift or statistic must end at bar $t$. | correct | restates screens 3 to 8 |
| l1-one-bar-at-a-time | quiz[0].prose | `run_loop` is at the very first bar, $t = 0$. | correct | iloc[:1] is one row |
| l1-one-bar-at-a-time | quiz[0].widget.answer | 1 | correct | iloc[:1] is one row; key checked against the screen |
| l1-one-bar-at-a-time | quiz[0].widget.accept | 1: bar 0 itself. | correct | iloc[:1] is one row |
| l1-one-bar-at-a-time | quiz[0].widget.wrong[0].value | 0 | correct | iloc[:1] is one row; key checked against the screen |
| l1-one-bar-at-a-time | quiz[0].feedback.generic | Not quite right. `bars.iloc[: 0 + 1]` holds one row. | correct | iloc[:1] is one row |
| l1-one-bar-at-a-time | quiz[0].feedback.byKey.zero | You left out bar 0 itself. Its close is known when we decide. | correct | iloc[:1] is one row |
| l1-one-bar-at-a-time | quiz[0].explain.text | `bars.iloc[:1]` is the first row alone. The strategy decides after bar 0's close with one bar of history. M... | correct | iloc[:1] is one row |
| l1-one-bar-at-a-time | quiz[1].prose | `vector_targets(close, 20)` runs on 1,260 daily bars. | correct | pct_change(20) is NaN for rows 0..19 |
| l1-one-bar-at-a-time | quiz[1].question | How many targets at the start are 0 because there is no 20-day return yet? | correct | pct_change(20) is NaN for rows 0..19 |
| l1-one-bar-at-a-time | quiz[1].widget.answer | 20 | correct | pct_change(20) is NaN for rows 0..19; key checked against the screen |
| l1-one-bar-at-a-time | quiz[1].widget.accept | 20: bars 0 to 19. | correct | pct_change(20) is NaN for rows 0..19 |
| l1-one-bar-at-a-time | quiz[1].widget.wrong[0].value | 19 | correct | pct_change(20) is NaN for rows 0..19; key checked against the screen |
| l1-one-bar-at-a-time | quiz[1].widget.wrong[1].value | 21 | correct | pct_change(20) is NaN for rows 0..19; key checked against the screen |
| l1-one-bar-at-a-time | quiz[1].feedback.generic | Not quite right. Bar $t$ needs bar $t - 20$. | correct | pct_change(20) is NaN for rows 0..19 |
| l1-one-bar-at-a-time | quiz[1].feedback.byKey.nineteen | Bar 19 would need bar −1. It has no signal either. | correct | pct_change(20) is NaN for rows 0..19 |
| l1-one-bar-at-a-time | quiz[1].feedback.byKey.twentyone | Bar 20 can use bar 0, so its return exists. | correct | pct_change(20) is NaN for rows 0..19 |
| l1-one-bar-at-a-time | quiz[1].explain.text | `pct_change(20)` is NaN for bars 0 to 19 and defined from bar 20. Those 20 NaNs become targets of 0. A long... | correct | pct_change(20) is NaN for rows 0..19 |
| l1-one-bar-at-a-time | quiz[2].prose | Four ways to compute a column from `close` in pandas. | correct | rolling(10, center=True) covers t-5..t+4 (pandas documentation: offset (window-1)//2) |
| l1-one-bar-at-a-time | quiz[2].widget.options[0].text | `close.rolling(10, center=True).mean()` | correct | rolling(10, center=True) covers t-5..t+4 (pandas documentation: offset (window-1)//2) |
| l1-one-bar-at-a-time | quiz[2].widget.options[1].text | `close.rolling(10).mean()` | correct | rolling(10, center=True) covers t-5..t+4 (pandas documentation: offset (window-1)//2) |
| l1-one-bar-at-a-time | quiz[2].widget.options[1].why | A plain rolling window ends at bar $t$: it averages bars $t - 9$ to $t$. | correct | rolling(10, center=True) covers t-5..t+4 (pandas documentation: offset (window-1)//2) |
| l1-one-bar-at-a-time | quiz[2].widget.options[2].text | `close.shift(1)` | correct | rolling(10, center=True) covers t-5..t+4 (pandas documentation: offset (window-1)//2) |
| l1-one-bar-at-a-time | quiz[2].widget.options[2].why | `shift(1)` moves yesterday's close down to today. It looks back, not ahead; `shift(-1)` would peek. | correct | rolling(10, center=True) covers t-5..t+4 (pandas documentation: offset (window-1)//2) |
| l1-one-bar-at-a-time | quiz[2].widget.options[3].text | `close.expanding().mean()` | correct | rolling(10, center=True) covers t-5..t+4 (pandas documentation: offset (window-1)//2) |
| l1-one-bar-at-a-time | quiz[2].widget.options[3].why | An expanding mean averages bars 0 to $t$, everything so far and nothing after. | correct | rolling(10, center=True) covers t-5..t+4 (pandas documentation: offset (window-1)//2) |
| l1-one-bar-at-a-time | quiz[2].feedback.generic | Not quite right. Look for a window that does not end at bar $t$. | correct | rolling(10, center=True) covers t-5..t+4 (pandas documentation: offset (window-1)//2) |
| l1-one-bar-at-a-time | quiz[2].explain.text | With `center=True` a 10-bar window at bar $t$ covers bars $t - 5$ to $t + 4$ in pandas. The other three end... | correct | rolling(10, center=True) covers t-5..t+4 (pandas documentation: offset (window-1)//2) |
| l1-one-bar-at-a-time | quiz[3].prose | On `make_bars()`, your `vector_targets(close, 3)` and `run_loop` with the matching rule disagree on 337 of ... | correct | a shift(-1) disagrees on 337 bars (engine run on make_bars() (script section B)) |
| l1-one-bar-at-a-time | quiz[3].widget.options[0].text | The vectorised line reads a bar the loop never hands over, such as a `shift(-1)` | correct | a shift(-1) disagrees on 337 bars (engine run on make_bars() (script section B)) |
| l1-one-bar-at-a-time | quiz[3].widget.options[1].text | Floating-point rounding in `pct_change` | correct | a shift(-1) disagrees on 337 bars (engine run on make_bars() (script section B)) |
| l1-one-bar-at-a-time | quiz[3].widget.options[1].why | Both compute the same division. Rounding cannot flip the sign of hundreds of returns. | correct | a shift(-1) disagrees on 337 bars (engine run on make_bars() (script section B)) |
| l1-one-bar-at-a-time | quiz[3].widget.options[2].text | The first three bars are NaN | correct | a shift(-1) disagrees on 337 bars (engine run on make_bars() (script section B)) |
| l1-one-bar-at-a-time | quiz[3].widget.options[2].why | That explains at most three bars, not 412. | wrong | the prose says 337 bars and a shift(-1) gives 337 (script B); this line says 412 |
| l1-one-bar-at-a-time | quiz[3].widget.options[3].text | The loop ran out of time | correct | a shift(-1) disagrees on 337 bars (engine run on make_bars() (script section B)) |
| l1-one-bar-at-a-time | quiz[3].widget.options[3].why | A slow loop is still a correct loop. It returns the same targets, just later. | correct | a shift(-1) disagrees on 337 bars (engine run on make_bars() (script section B)) |
| l1-one-bar-at-a-time | quiz[3].feedback.generic | Not quite right. Think about what could change hundreds of targets at once. | correct | a shift(-1) disagrees on 337 bars (engine run on make_bars() (script section B)) |
| l1-one-bar-at-a-time | quiz[3].explain.text | The two should agree on every bar. A shift of one bar changes the target wherever the sign changes, which i... | correct | a shift(-1) disagrees on 337 bars (engine run on make_bars() (script section B)) |
| l1-one-bar-at-a-time | screens[3].widget.tests | 7 hidden tests: the model solution passes, the starter fails | correct | grade-all --code (page grader under Pyodide); mutants in script section D |
| l1-one-bar-at-a-time | screens[5].widget.tests | 7 hidden tests: the model solution passes, the starter fails | correct | grade-all --code (page grader under Pyodide); mutants in script section D |
| l2-data-layer | objectives[0] | Build a data layer that caches prices to disk. | correct | lesson header |
| l2-data-layer | objectives[1] | Validate bars before the engine uses them. | correct | lesson header |
| l2-data-layer | screens[0].prose | A research notebook starts by downloading five years of one share. Today it was re-run 40 times while the r... | correct | past bars do not change; one request repeated 40 times |
| l2-data-layer | screens[0].question | How many of those 40 downloads did the research need? | correct | past bars do not change; one request repeated 40 times |
| l2-data-layer | screens[0].widget.answer | 1 | correct | past bars do not change; one request repeated 40 times; key checked against the screen |
| l2-data-layer | screens[0].widget.accept | 1: the data did not change between runs. | correct | past bars do not change; one request repeated 40 times |
| l2-data-layer | screens[0].widget.wrong[0].value | 40 | correct | past bars do not change; one request repeated 40 times; key checked against the screen |
| l2-data-layer | screens[0].widget.wrong[1].value | 0 | correct | past bars do not change; one request repeated 40 times; key checked against the screen |
| l2-data-layer | screens[0].hints[0].text | Did 2019 to 2023 change between 09:02 and 15:47? | correct | past bars do not change; one request repeated 40 times |
| l2-data-layer | screens[0].hints[1].text | Every line asks for the same ticker and the same dates. | correct | past bars do not change; one request repeated 40 times |
| l2-data-layer | screens[0].hints[2].text | One download, saved, answers all 40 runs. | correct | past bars do not change; one request repeated 40 times |
| l2-data-layer | screens[0].feedback.generic | Not quite right. Count the different requests, not the lines. | correct | past bars do not change; one request repeated 40 times |
| l2-data-layer | screens[0].feedback.byKey.all | Every run asked for the same ticker and dates. Past prices do not change between runs, so 39 were repeats. | correct | past bars do not change; one request repeated 40 times |
| l2-data-layer | screens[0].feedback.byKey.none | The first run has to get the data from somewhere: one download. | correct | past bars do not change; one request repeated 40 times |
| l2-data-layer | screens[0].explain.text | Past bars do not change, so one download could have served every run. Fetch once, write the frame to disk, ... | correct | past bars do not change; one request repeated 40 times |
| l2-data-layer | screens[1].prose | The same research script, now with a cache, run three times. The second run also adds a second share. Tap l... | correct | console lines: only lines with "network" downloaded |
| l2-data-layer | screens[1].widget.answer | ["l2", "l6"] | correct | console lines: only lines with "network" downloaded; key checked against the screen |
| l2-data-layer | screens[1].hints[0].text | Writing and reading a file happen on your own disk. | correct | console lines: only lines with "network" downloaded |
| l2-data-layer | screens[1].hints[1].text | Look for the word `network`. | correct | console lines: only lines with "network" downloaded |
| l2-data-layer | screens[1].hints[2].text | Lines 2 and 6: the first AAPL and the first MSFT. | correct | console lines: only lines with "network" downloaded |
| l2-data-layer | screens[1].feedback.generic | Not quite right. Mark only the lines that downloaded. | correct | console lines: only lines with "network" downloaded |
| l2-data-layer | screens[1].feedback.byKey.l3 | Writing `cache/AAPL.csv` is a local file write, not a download. | correct | console lines: only lines with "network" downloaded |
| l2-data-layer | screens[1].feedback.byKey.l5 | A cache hit reads the file in a hundredth of a second. No network. | correct | console lines: only lines with "network" downloaded |
| l2-data-layer | screens[1].feedback.byKey.l9 | A cache hit reads the file in a hundredth of a second. No network. | correct | console lines: only lines with "network" downloaded |
| l2-data-layer | screens[1].explain.text | Each share is downloaded once, then read from disk on every later run. Adding MSFT cost one more download, ... | correct | console lines: only lines with "network" downloaded |
| l2-data-layer | screens[2].prose | `fetch(ticker)` returns a DataFrame of bars with dates as the index. Save it as CSV, which needs nothing be... | correct | os.path.exists, read_csv(index_col=0, parse_dates=True) (pandas documentation); mutants through the page grader (script section D) |
| l2-data-layer | screens[2].widget.how | Check runs 9 hidden tests with `counting_fetch(calls)`, which is already defined: a fake download that reco... | correct | os.path.exists, read_csv(index_col=0, parse_dates=True) (pandas documentation); mutants through the page grader (script section D) |
| l2-data-layer | screens[2].hints[0].text | `os.path.exists(path)` says whether the file is there. | correct | os.path.exists, read_csv(index_col=0, parse_dates=True) (pandas documentation); mutants through the page grader (script section D) |
| l2-data-layer | screens[2].hints[1].text | Read with `pd.read_csv(path, index_col=0, parse_dates=True)`; write with `df.to_csv(path)`. | correct | os.path.exists, read_csv(index_col=0, parse_dates=True) (pandas documentation); mutants through the page grader (script section D) |
| l2-data-layer | screens[2].hints[2].text | After `df = fetch(ticker)`, add `if df.empty: return df` before writing. | correct | os.path.exists, read_csv(index_col=0, parse_dates=True) (pandas documentation); mutants through the page grader (script section D) |
| l2-data-layer | screens[2].feedback.generic | Some tests failed. Return the file when it exists; otherwise fetch, and write only a frame that is not empty. | correct | os.path.exists, read_csv(index_col=0, parse_dates=True) (pandas documentation); mutants through the page grader (script section D) |
| l2-data-layer | screens[2].feedback.byKey.test-1 | Your function downloaded twice. Check for the file first and return it without calling `fetch`. | correct | os.path.exists, read_csv(index_col=0, parse_dates=True) (pandas documentation); mutants through the page grader (script section D) |
| l2-data-layer | screens[2].feedback.byKey.test-4 | The index came back as text. Pass `index_col=0, parse_dates=True` so the dates are dates again. | correct | os.path.exists, read_csv(index_col=0, parse_dates=True) (pandas documentation); mutants through the page grader (script section D) |
| l2-data-layer | screens[2].feedback.byKey.test-6 | An empty frame was written. Next time the cache would serve that empty file instead of trying again. | correct | os.path.exists, read_csv(index_col=0, parse_dates=True) (pandas documentation); mutants through the page grader (script section D) |
| l2-data-layer | screens[2].explain.text | The empty-frame line is the edge case that matters. Without it one failed download is cached forever, and e... | correct | os.path.exists, read_csv(index_col=0, parse_dates=True) (pandas documentation); mutants through the page grader (script section D) |
| l2-data-layer | screens[3].prose | The engine is ready for its first commit. The data vendor's API key sits in `.env`, which the script reads ... | correct | git practice: secrets and rebuildable data are ignored (git course l12 checked) |
| l2-data-layer | screens[3].widget.answer | ["l2", "l3"] | correct | git practice: secrets and rebuildable data are ignored (git course l12 checked); key checked against the screen |
| l2-data-layer | screens[3].hints[0].text | One holds a secret; one can be rebuilt from the network. | correct | git practice: secrets and rebuildable data are ignored (git course l12 checked) |
| l2-data-layer | screens[3].hints[1].text | `.env` holds the key; `cache/` holds downloaded files. | correct | git practice: secrets and rebuildable data are ignored (git course l12 checked) |
| l2-data-layer | screens[3].hints[2].text | Both go in `.gitignore`: `.env` and `cache/`. | correct | git practice: secrets and rebuildable data are ignored (git course l12 checked) |
| l2-data-layer | screens[3].feedback.generic | Not quite right. Keep out what is secret or can be rebuilt. | correct | git practice: secrets and rebuildable data are ignored (git course l12 checked) |
| l2-data-layer | screens[3].feedback.byKey.l4 | `engine.py` is the code. It is exactly what the repository is for. | correct | git practice: secrets and rebuildable data are ignored (git course l12 checked) |
| l2-data-layer | screens[3].feedback.byKey.l5 | Tests belong in the repository: they are how a reader knows the engine works. | correct | git practice: secrets and rebuildable data are ignored (git course l12 checked) |
| l2-data-layer | screens[3].feedback.byKey.l6 | The README is the first thing a reader opens. Commit it. | correct | git practice: secrets and rebuildable data are ignored (git course l12 checked) |
| l2-data-layer | screens[3].explain.text | The cache is rebuilt by the first run, and vendor data is often not yours to publish, so `cache/` goes in `... | correct | git practice: secrets and rebuildable data are ignored (git course l12 checked) |
| l2-data-layer | screens[4].prose | Before anything uses a frame, check it: dates rising and unique, no missing closes, the high at or above bo... | correct | OHLC consistency: low <= min(open, close) <= max(open, close) <= high; table rows checked by hand |
| l2-data-layer | screens[4].widget.answer | ["r3", "r5", "r7", "r9", "r10"] | correct | OHLC consistency: low <= min(open, close) <= max(open, close) <= high; table rows checked by hand; key checked against the screen |
| l2-data-layer | screens[4].widget.wrong[0].set | ["r2", "r5", "r7", "r9", "r10"] | correct | OHLC consistency: low <= min(open, close) <= max(open, close) <= high; table rows checked by hand; key checked against the screen |
| l2-data-layer | screens[4].hints[0].text | Check each row for one rule at a time: date, close, high, low, volume. | correct | OHLC consistency: low <= min(open, close) <= max(open, close) <= high; table rows checked by hand |
| l2-data-layer | screens[4].hints[1].text | Row 7's high is below its open; row 9's low is above its open. | correct | OHLC consistency: low <= min(open, close) <= max(open, close) <= high; table rows checked by hand |
| l2-data-layer | screens[4].hints[2].text | Rows 3 (a repeated date), 5 (no close), 7, 9 and 10 (negative volume). | correct | OHLC consistency: low <= min(open, close) <= max(open, close) <= high; table rows checked by hand |
| l2-data-layer | screens[4].feedback.generic | Not quite right. Test every row against each of the five checks. | correct | OHLC consistency: low <= min(open, close) <= max(open, close) <= high; table rows checked by hand |
| l2-data-layer | screens[4].feedback.byKey.first-dup | Row 2 is the first 4 January and is fine on its own. The repeat in row 3 is the problem. | correct | OHLC consistency: low <= min(open, close) <= max(open, close) <= high; table rows checked by hand |
| l2-data-layer | screens[4].feedback.byKey.r4 | Row 4 skips 7 January, but one missing business day is not a gap worth stopping for. | correct | OHLC consistency: low <= min(open, close) <= max(open, close) <= high; table rows checked by hand |
| l2-data-layer | screens[4].feedback.byKey.r8 | Row 8's high, 99.47, is above both its open and its close. It passes. | correct | OHLC consistency: low <= min(open, close) <= max(open, close) <= high; table rows checked by hand |
| l2-data-layer | screens[4].explain.text | Row 7's high of 97.70 is below its open of 97.75, which no real trade can produce. Row 9's low of 98.43 is ... | correct | OHLC consistency: low <= min(open, close) <= max(open, close) <= high; table rows checked by hand |
| l2-data-layer | screens[5].prose | Return a sorted list of problem codes: `"dates-not-rising"`, `"duplicate-date"`, `"nan-close"`, `"high-belo... | correct | np.busday_count (pandas documentation/NumPy docs); planted() drops 7 rows so the count is 8; mutants through the page grader (script section D) |
| l2-data-layer | screens[5].widget.how | Check runs 11 hidden tests: clean `make_bars(30)`, `make_bars()` and a single bar, then `planted(...)` copi... | imprecise | mutants through the page grader (script section D): a check of the high against the close alone passes every hidden test, though review-1 item 3 says it misses an impossible bar |
| l2-data-layer | screens[5].hints[0].text | Each check is a boolean Series followed by `.any()`. | correct | np.busday_count (pandas documentation/NumPy docs); planted() drops 7 rows so the count is 8; mutants through the page grader (script section D) |
| l2-data-layer | screens[5].hints[1].text | `idx.duplicated().any()`, `df["close"].isna().any()`, and `top = df[["open", "close"]].max(axis=1)`. | correct | np.busday_count (pandas documentation/NumPy docs); planted() drops 7 rows so the count is 8; mutants through the page grader (script section D) |
| l2-data-layer | screens[5].hints[2].text | For the gap: `(np.busday_count(days[:-1], days[1:]) > 5).any()`. | correct | np.busday_count (pandas documentation/NumPy docs); planted() drops 7 rows so the count is 8; mutants through the page grader (script section D) |
| l2-data-layer | screens[5].feedback.generic | Some tests failed. Check each code on its own planted frame, and return `sorted(problems)`. | correct | np.busday_count (pandas documentation/NumPy docs); planted() drops 7 rows so the count is 8; mutants through the page grader (script section D) |
| l2-data-layer | screens[5].feedback.byKey.test-2 | Your checks complain about clean bars. Compare the high with the larger of open and close, not with the clo... | wrong | mutants through the page grader (script section D): comparing the high with the close alone cannot flag a clean bar, and that program passes all 11 tests |
| l2-data-layer | screens[5].feedback.byKey.test-9 | The gap was missed. Seven business days are missing between two rows, so `busday_count` there is 8. | correct | np.busday_count (pandas documentation/NumPy docs); planted() drops 7 rows so the count is 8; mutants through the page grader (script section D) |
| l2-data-layer | screens[5].explain.text | Each code is a question a bad download can answer yes to. A function that returns codes, rather than raisin... | correct | np.busday_count (pandas documentation/NumPy docs); planted() drops 7 rows so the count is 8; mutants through the page grader (script section D) |
| l2-data-layer | screens[6].prose | Last month you cached AAPL for 2019 to 2021 with your `cached_fetch`. Today you ask for 2019 to 2023. | correct | 783 business days from 2 Jan 2019 to 31 Dec 2021 (260 + 262 + 261); cache keyed by ticker |
| l2-data-layer | screens[6].question | Why does the backtest stop at the end of 2021? | correct | 783 business days from 2 Jan 2019 to 31 Dec 2021 (260 + 262 + 261); cache keyed by ticker |
| l2-data-layer | screens[6].widget.options[0].text | The file is keyed by ticker only, so last month's 2019 to 2021 file answers | correct | 783 business days from 2 Jan 2019 to 31 Dec 2021 (260 + 262 + 261); cache keyed by ticker |
| l2-data-layer | screens[6].widget.options[1].text | The vendor has no AAPL data after the end of 2021 | correct | 783 business days from 2 Jan 2019 to 31 Dec 2021 (260 + 262 + 261); cache keyed by ticker |
| l2-data-layer | screens[6].widget.options[1].why | You blamed the vendor, but the log shows no download at all: the cache answered before the network was asked. | correct | 783 business days from 2 Jan 2019 to 31 Dec 2021 (260 + 262 + 261); cache keyed by ticker |
| l2-data-layer | screens[6].widget.options[2].text | Rows with a missing close were dropped on reading | correct | 783 business days from 2 Jan 2019 to 31 Dec 2021 (260 + 262 + 261); cache keyed by ticker |
| l2-data-layer | screens[6].widget.options[2].why | Dropping a few bad rows cannot remove two whole years. The file simply ends in 2021. | correct | 783 business days from 2 Jan 2019 to 31 Dec 2021 (260 + 262 + 261); cache keyed by ticker |
| l2-data-layer | screens[6].widget.options[3].text | Reading the CSV back lost the later rows | correct | 783 business days from 2 Jan 2019 to 31 Dec 2021 (260 + 262 + 261); cache keyed by ticker |
| l2-data-layer | screens[6].widget.options[3].why | A CSV gives back what was written. The file was written last month, with last month's range. | correct | 783 business days from 2 Jan 2019 to 31 Dec 2021 (260 + 262 + 261); cache keyed by ticker |
| l2-data-layer | screens[6].hints[0].text | Look at the second line: what did the run read? | correct | 783 business days from 2 Jan 2019 to 31 Dec 2021 (260 + 262 + 261); cache keyed by ticker |
| l2-data-layer | screens[6].hints[1].text | The file name holds `AAPL` and nothing about dates. | correct | 783 business days from 2 Jan 2019 to 31 Dec 2021 (260 + 262 + 261); cache keyed by ticker |
| l2-data-layer | screens[6].hints[2].text | Any AAPL request finds `cache/AAPL.csv`, whatever dates it asked for. | correct | 783 business days from 2 Jan 2019 to 31 Dec 2021 (260 + 262 + 261); cache keyed by ticker |
| l2-data-layer | screens[6].feedback.generic | Not quite right. Ask what the file name says about the request. | correct | 783 business days from 2 Jan 2019 to 31 Dec 2021 (260 + 262 + 261); cache keyed by ticker |
| l2-data-layer | screens[6].feedback.byKey.vendor | Nothing was downloaded: the cache hit came first. The vendor was never asked about 2022 or 2023. | correct | 783 business days from 2 Jan 2019 to 31 Dec 2021 (260 + 262 + 261); cache keyed by ticker |
| l2-data-layer | screens[6].explain.text | A cache key must hold everything that changes the answer. Keyed by ticker alone, the file from the first re... | correct | 783 business days from 2 Jan 2019 to 31 Dec 2021 (260 + 262 + 261); cache keyed by ticker |
| l2-data-layer | screens[7].prose | The rule behind every cache you wrote: same key, same data. So the key must name every input that changes t... | correct | a cache key must hold every input that changes the answer, and nothing else |
| l2-data-layer | screens[7].widget.options[0].text | No later run ever finds its file, so every run downloads again | correct | a cache key must hold every input that changes the answer, and nothing else |
| l2-data-layer | screens[7].widget.options[1].text | The cache becomes safer and just as fast | correct | a cache key must hold every input that changes the answer, and nothing else |
| l2-data-layer | screens[7].widget.options[1].why | You treated more in the key as always safer. A key that changes every run never matches, so the cache never... | correct | a cache key must hold every input that changes the answer, and nothing else |
| l2-data-layer | screens[7].widget.options[2].text | Stale files are served more often | correct | a cache key must hold every input that changes the answer, and nothing else |
| l2-data-layer | screens[7].widget.options[2].why | The opposite: no file is ever reused, stale or not. | correct | a cache key must hold every input that changes the answer, and nothing else |
| l2-data-layer | screens[7].feedback.generic | Not quite right. Think about whether a later run can ever produce the same name. | correct | a cache key must hold every input that changes the answer, and nothing else |
| l2-data-layer | screens[7].explain.text | The key should change exactly when the answer would. Ticker and dates change the bars; the time of the down... | correct | a cache key must hold every input that changes the answer, and nothing else |
| l2-data-layer | screens[8].prose | Extend `cached_fetch` with optional `start` and `end`. When either is given, they go into the file name and... | correct | mutants through the page grader (script section D) |
| l2-data-layer | screens[8].widget.how | Check runs 8 hidden tests with two fakes that are already defined: `ranged_fetch(calls)`, whose `fetch(tick... | imprecise | mutants through the page grader (script section D): a program that puts the dates in the name but never passes them to fetch passes all 8 tests |
| l2-data-layer | screens[8].hints[0].text | Two lines change: the name and the call. | correct | mutants through the page grader (script section D) |
| l2-data-layer | screens[8].hints[1].text | `name = f"{ticker}_{start}_{end}.csv" if dated else f"{ticker}.csv"`. | correct | mutants through the page grader (script section D) |
| l2-data-layer | screens[8].hints[2].text | `df = fetch(ticker, start, end) if dated else fetch(ticker)`. | correct | mutants through the page grader (script section D) |
| l2-data-layer | screens[8].feedback.generic | Some tests failed. Build the name from ticker, start and end when dated, and pass the dates to `fetch`. | correct | mutants through the page grader (script section D) |
| l2-data-layer | screens[8].feedback.byKey.test-3 | The 2019 to 2023 request came back ending in 2021: the dates are not in the file name yet. | wrong | mutants through the page grader (script section D): a name without dates first fails test 1 |
| l2-data-layer | screens[8].feedback.byKey.test-7 | Undated calls must still write `AAPL.csv`, so code from earlier screens keeps working. | correct | mutants through the page grader (script section D) |
| l2-data-layer | screens[8].explain.text | The 2021 file and the 2023 file now sit side by side, and each request finds its own. The old call without ... | correct | mutants through the page grader (script section D) |
| l2-data-layer | screens[9].prose | In level 4 the seeded bars are replaced by real ones with this same function, through `fetch = lambda t, s,... | correct | yfinance auto_adjust default changed to True in 0.2.51 (2025); split and dividend adjustment rescales past prices |
| l2-data-layer | screens[9].widget.options[0].text | One cache was filled by a yfinance version that adjusted prices for dividends and splits by default, the ot... | correct | yfinance auto_adjust default changed to True in 0.2.51 (2025); split and dividend adjustment rescales past prices |
| l2-data-layer | screens[9].widget.options[1].text | The exchange revised its 2019 prices | correct | yfinance auto_adjust default changed to True in 0.2.51 (2025); split and dividend adjustment rescales past prices |
| l2-data-layer | screens[9].widget.options[1].why | Exchanges do not rewrite five-year-old trades. A few per cent across a whole year points to an adjustment. | correct | yfinance auto_adjust default changed to True in 0.2.51 (2025); split and dividend adjustment rescales past prices |
| l2-data-layer | screens[9].widget.options[2].text | CSV rounding | correct | yfinance auto_adjust default changed to True in 0.2.51 (2025); split and dividend adjustment rescales past prices |
| l2-data-layer | screens[9].widget.options[2].why | A CSV keeps every digit pandas writes. Rounding cannot move prices by per cents. | correct | yfinance auto_adjust default changed to True in 0.2.51 (2025); split and dividend adjustment rescales past prices |
| l2-data-layer | screens[9].widget.options[3].text | A time-zone shift in the dates | correct | yfinance auto_adjust default changed to True in 0.2.51 (2025); split and dividend adjustment rescales past prices |
| l2-data-layer | screens[9].widget.options[3].why | A time-zone slip moves a bar by a day, not every close by the same few per cent. | correct | yfinance auto_adjust default changed to True in 0.2.51 (2025); split and dividend adjustment rescales past prices |
| l2-data-layer | screens[9].hints[0].text | Prices that differ by a smooth few per cent look scaled, not wrong. | correct | yfinance auto_adjust default changed to True in 0.2.51 (2025); split and dividend adjustment rescales past prices |
| l2-data-layer | screens[9].hints[1].text | Dividends and splits rescale past prices when adjusted. | correct | yfinance auto_adjust default changed to True in 0.2.51 (2025); split and dividend adjustment rescales past prices |
| l2-data-layer | screens[9].hints[2].text | `auto_adjust`'s default has changed between yfinance versions, so the two caches hold different kinds of pr... | correct | yfinance auto_adjust default changed to True in 0.2.51 (2025); split and dividend adjustment rescales past prices |
| l2-data-layer | screens[9].feedback.generic | Not quite right. Think about what would rescale every old close at once. | correct | yfinance auto_adjust default changed to True in 0.2.51 (2025); split and dividend adjustment rescales past prices |
| l2-data-layer | screens[9].explain.text | `auto_adjust`'s default has changed between yfinance versions, so the same call can return raw or adjusted ... | correct | yfinance auto_adjust default changed to True in 0.2.51 (2025); split and dividend adjustment rescales past prices |
| l2-data-layer | summary.ideas[0] | Fetch once, write to disk, read the file after that: one download per question, and no rate limits. | correct | restates screens 2 to 8 |
| l2-data-layer | summary.ideas[1] | A cache key names every input that changes the data: ticker, start and end. Too little serves stale files; ... | correct | restates screens 2 to 8 |
| l2-data-layer | summary.ideas[2] | Validate a frame before anything uses it, and never cache an empty download. The cache folder and API keys ... | correct | restates screens 2 to 8 |
| l2-data-layer | summary.formula.name | Cache key | correct | restates screens 2 to 8 |
| l2-data-layer | summary.formula.tex | \text{key} = (\text{ticker}, \text{start}, \text{end}) | correct | restates screens 2 to 8 |
| l2-data-layer | summary.formula.note | Add any setting that changes the answer, such as `auto_adjust`. | correct | restates screens 2 to 8 |
| l2-data-layer | summary.trap | A cache keyed by ticker alone answers a 2019 to 2023 request with last month's 2019 to 2021 file, silently. | correct | restates screens 2 to 8 |
| l2-data-layer | quiz[0].prose | A download fails and `fetch` returns an empty DataFrame. | correct | same rule as screen 2 |
| l2-data-layer | quiz[0].widget.options[0].text | Return it without writing a file, so the next run tries again | correct | same rule as screen 2 |
| l2-data-layer | quiz[0].widget.options[1].text | Write it like any other frame | correct | same rule as screen 2 |
| l2-data-layer | quiz[0].widget.options[1].why | Then every later run reads the empty file as a cache hit and never downloads again. | correct | same rule as screen 2 |
| l2-data-layer | quiz[0].widget.options[2].text | Delete the whole cache folder | correct | same rule as screen 2 |
| l2-data-layer | quiz[0].widget.options[2].why | The other files are good. One failed ticker says nothing about them. | correct | same rule as screen 2 |
| l2-data-layer | quiz[0].feedback.generic | Not quite right. Think about the next run. | correct | same rule as screen 2 |
| l2-data-layer | quiz[0].explain.text | Caching the empty frame would turn one bad minute into a permanent hole in the data. Returning it unwritten... | correct | same rule as screen 2 |
| l2-data-layer | quiz[1].prose | A dated cache (ticker, start and end in the key) starts empty. Requests in order: AAPL 2019 to 2021, AAPL 2... | correct | three distinct (ticker, start, end) keys |
| l2-data-layer | quiz[1].widget.answer | 3 | correct | three distinct (ticker, start, end) keys; key checked against the screen |
| l2-data-layer | quiz[1].widget.accept | 3: one per different key. | correct | three distinct (ticker, start, end) keys |
| l2-data-layer | quiz[1].widget.wrong[0].value | 2 | correct | three distinct (ticker, start, end) keys; key checked against the screen |
| l2-data-layer | quiz[1].widget.wrong[1].value | 5 | correct | three distinct (ticker, start, end) keys; key checked against the screen |
| l2-data-layer | quiz[1].feedback.generic | Not quite right. Count the different (ticker, start, end) triples. | correct | three distinct (ticker, start, end) keys |
| l2-data-layer | quiz[1].feedback.byKey.tickers | You counted tickers. With dates in the key, the two AAPL ranges are different files. | correct | three distinct (ticker, start, end) keys |
| l2-data-layer | quiz[1].feedback.byKey.all | The last two requests repeat earlier keys, so they are cache hits. | correct | three distinct (ticker, start, end) keys |
| l2-data-layer | quiz[1].explain.text | The keys are AAPL 2019 to 2021, AAPL 2019 to 2023 and MSFT 2019 to 2023. The fourth and fifth requests repe... | correct | three distinct (ticker, start, end) keys |
| l2-data-layer | quiz[2].prose | In a frame of daily bars, one row is dated Friday 6 March 2020 and the next Friday 20 March 2020. | correct | np.busday_count(2020-03-06, 2020-03-20) = 10 |
| l2-data-layer | quiz[2].widget.options[0].text | `"gap"` | correct | np.busday_count(2020-03-06, 2020-03-20) = 10 |
| l2-data-layer | quiz[2].widget.options[1].text | `"duplicate-date"` | correct | np.busday_count(2020-03-06, 2020-03-20) = 10 |
| l2-data-layer | quiz[2].widget.options[1].why | The two dates are different. A duplicate is the same date twice. | correct | np.busday_count(2020-03-06, 2020-03-20) = 10 |
| l2-data-layer | quiz[2].widget.options[2].text | `"dates-not-rising"` | correct | np.busday_count(2020-03-06, 2020-03-20) = 10 |
| l2-data-layer | quiz[2].widget.options[2].why | 20 March is after 6 March, so the dates still rise. | correct | np.busday_count(2020-03-06, 2020-03-20) = 10 |
| l2-data-layer | quiz[2].widget.options[3].text | Nothing: weekends are allowed | correct | np.busday_count(2020-03-06, 2020-03-20) = 10 |
| l2-data-layer | quiz[2].widget.options[3].why | Weekends are skipped, but this is two weeks: 10 business days. | correct | np.busday_count(2020-03-06, 2020-03-20) = 10 |
| l2-data-layer | quiz[2].feedback.generic | Not quite right. Count the business days between the two dates. | correct | np.busday_count(2020-03-06, 2020-03-20) = 10 |
| l2-data-layer | quiz[2].explain.text | `np.busday_count` from 6 March to 20 March is 10. Nine trading days are missing, so a backtest would jump a... | correct | np.busday_count(2020-03-06, 2020-03-20) = 10 |
| l2-data-layer | quiz[3].prose | Your project folder holds `engine.py`, `tests/`, `README.md`, `RESULTS.md`, `cache/` and `.env` with the ve... | correct | same rule as screen 3 |
| l2-data-layer | quiz[3].widget.options[0].text | `cache/` and `.env` | correct | same rule as screen 3 |
| l2-data-layer | quiz[3].widget.options[1].text | Only `.env` | correct | same rule as screen 3 |
| l2-data-layer | quiz[3].widget.options[1].why | The key must stay out, but so should the cache: it is rebuilt by the first run and vendor data is often not... | correct | same rule as screen 3 |
| l2-data-layer | quiz[3].widget.options[2].text | `cache/`, `.env` and `tests/` | correct | same rule as screen 3 |
| l2-data-layer | quiz[3].widget.options[2].why | Tests are part of the project. A reader wants to run them. | correct | same rule as screen 3 |
| l2-data-layer | quiz[3].feedback.generic | Not quite right. Keep out what is secret or can be rebuilt. | correct | same rule as screen 3 |
| l2-data-layer | quiz[3].explain.text | The repository holds code, tests, the README and the results note. The cache is rebuilt by running the code... | correct | same rule as screen 3 |
| l2-data-layer | screens[2].widget.tests | 9 hidden tests: the model solution passes, the starter fails | correct | grade-all --code (page grader under Pyodide); mutants in script section D |
| l2-data-layer | screens[5].widget.tests | 11 hidden tests: the model solution passes, the starter fails | correct | grade-all --code (page grader under Pyodide); mutants in script section D |
| l2-data-layer | screens[8].widget.tests | 8 hidden tests: the model solution passes, the starter fails | correct | grade-all --code (page grader under Pyodide); mutants in script section D |
| l3-signal-to-position | objectives[0] | Separate signals, target positions and orders. | correct | lesson header |
| l3-signal-to-position | objectives[1] | Size targets in whole shares and turn them into orders. | correct | lesson header |
| l3-signal-to-position | screens[0].prose | Left: a signal over 20 days, from −1 (fully short) to +1 (fully long). Right: the holding it implies for a ... | correct | £1m / £100 = 10,000 shares; 0.4 x 10,000 - 0.25 x 10,000; recomputed (script section A) |
| l3-signal-to-position | screens[0].canvas.left.params.series[0].values | [0, 0.1, 0.25, 0.25, 0.4, 0.6, 0.6, 0.3, 0.25, 0.4, 0.4, 0, -0.25, -0.5, -0.5, -0.25, 0, 0.2, 0.2, 0.2] | correct | £1m / £100 = 10,000 shares; 0.4 x 10,000 - 0.25 x 10,000; recomputed (script section A) |
| l3-signal-to-position | screens[0].canvas.left.params.x | index | correct | £1m / £100 = 10,000 shares; 0.4 x 10,000 - 0.25 x 10,000; recomputed (script section A) |
| l3-signal-to-position | screens[0].canvas.left.params.xLabel | Day | correct | £1m / £100 = 10,000 shares; 0.4 x 10,000 - 0.25 x 10,000; recomputed (script section A) |
| l3-signal-to-position | screens[0].canvas.left.params.yLabel | Signal | correct | £1m / £100 = 10,000 shares; 0.4 x 10,000 - 0.25 x 10,000; recomputed (script section A) |
| l3-signal-to-position | screens[0].canvas.left.params.y | [-1, 1] | correct | £1m / £100 = 10,000 shares; 0.4 x 10,000 - 0.25 x 10,000; recomputed (script section A) |
| l3-signal-to-position | screens[0].canvas.left.params.baseline | 0 | correct | £1m / £100 = 10,000 shares; 0.4 x 10,000 - 0.25 x 10,000; recomputed (script section A) |
| l3-signal-to-position | screens[0].canvas.left.params.height | 190 | correct | £1m / £100 = 10,000 shares; 0.4 x 10,000 - 0.25 x 10,000; recomputed (script section A) |
| l3-signal-to-position | screens[0].canvas.left.state.markers[0].i | 9 | correct | £1m / £100 = 10,000 shares; 0.4 x 10,000 - 0.25 x 10,000; recomputed (script section A) |
| l3-signal-to-position | screens[0].canvas.right.params.series[0].values | [0, 1000, 2500, 2500, 4000, 6000, 6000, 3000, 2500, 4000, 4000, 0, -2500, -5000, -5000, -2500, 0, 2000, 200... | correct | £1m / £100 = 10,000 shares; 0.4 x 10,000 - 0.25 x 10,000; recomputed (script section A) |
| l3-signal-to-position | screens[0].canvas.right.params.series[0].colour | 2 | correct | £1m / £100 = 10,000 shares; 0.4 x 10,000 - 0.25 x 10,000; recomputed (script section A) |
| l3-signal-to-position | screens[0].canvas.right.params.x | index | correct | £1m / £100 = 10,000 shares; 0.4 x 10,000 - 0.25 x 10,000; recomputed (script section A) |
| l3-signal-to-position | screens[0].canvas.right.params.xLabel | Day | correct | £1m / £100 = 10,000 shares; 0.4 x 10,000 - 0.25 x 10,000; recomputed (script section A) |
| l3-signal-to-position | screens[0].canvas.right.params.yLabel | Shares held | correct | £1m / £100 = 10,000 shares; 0.4 x 10,000 - 0.25 x 10,000; recomputed (script section A) |
| l3-signal-to-position | screens[0].canvas.right.params.y | [-10000, 10000] | correct | £1m / £100 = 10,000 shares; 0.4 x 10,000 - 0.25 x 10,000; recomputed (script section A) |
| l3-signal-to-position | screens[0].canvas.right.params.baseline | 0 | correct | £1m / £100 = 10,000 shares; 0.4 x 10,000 - 0.25 x 10,000; recomputed (script section A) |
| l3-signal-to-position | screens[0].canvas.right.params.height | 190 | correct | £1m / £100 = 10,000 shares; 0.4 x 10,000 - 0.25 x 10,000; recomputed (script section A) |
| l3-signal-to-position | screens[0].canvas.right.state.markers[0].i | 9 | correct | £1m / £100 = 10,000 shares; 0.4 x 10,000 - 0.25 x 10,000; recomputed (script section A) |
| l3-signal-to-position | screens[0].question | How many shares must the engine buy on day 9? | correct | £1m / £100 = 10,000 shares; 0.4 x 10,000 - 0.25 x 10,000; recomputed (script section A) |
| l3-signal-to-position | screens[0].widget.answer | 1500 | correct | £1m / £100 = 10,000 shares; 0.4 x 10,000 - 0.25 x 10,000; recomputed (script section A) |
| l3-signal-to-position | screens[0].widget.accept | 1,500: from 2,500 shares to 4,000. | correct | £1m / £100 = 10,000 shares; 0.4 x 10,000 - 0.25 x 10,000; recomputed (script section A) |
| l3-signal-to-position | screens[0].widget.wrong[0].value | 4000 | correct | £1m / £100 = 10,000 shares; 0.4 x 10,000 - 0.25 x 10,000; recomputed (script section A) |
| l3-signal-to-position | screens[0].widget.wrong[1].value | 0.4 | correct | £1m / £100 = 10,000 shares; 0.4 x 10,000 - 0.25 x 10,000; recomputed (script section A) |
| l3-signal-to-position | screens[0].hints[0].text | On day 8 the engine already holds the day-8 position. | correct | £1m / £100 = 10,000 shares; 0.4 x 10,000 - 0.25 x 10,000; recomputed (script section A) |
| l3-signal-to-position | screens[0].hints[1].text | Day 8: 0.25 × 10,000 = 2,500 shares. Day 9: 4,000. | correct | £1m / £100 = 10,000 shares; 0.4 x 10,000 - 0.25 x 10,000; recomputed (script section A) |
| l3-signal-to-position | screens[0].hints[2].text | 4,000 − 2,500 = 1,500 shares. | correct | £1m / £100 = 10,000 shares; 0.4 x 10,000 - 0.25 x 10,000; recomputed (script section A) |
| l3-signal-to-position | screens[0].feedback.generic | Not quite right. Work out the holding on day 8 and on day 9, then subtract. | correct | £1m / £100 = 10,000 shares; 0.4 x 10,000 - 0.25 x 10,000; recomputed (script section A) |
| l3-signal-to-position | screens[0].feedback.byKey.target | 4,000 is what we want to hold. We already own 2,500, so buying 4,000 more would leave us with 6,500. | correct | £1m / £100 = 10,000 shares; 0.4 x 10,000 - 0.25 x 10,000; recomputed (script section A) |
| l3-signal-to-position | screens[0].feedback.byKey.signal | 0.4 is the opinion, not a number of shares. Scale it by 10,000 first. | correct | £1m / £100 = 10,000 shares; 0.4 x 10,000 - 0.25 x 10,000; recomputed (script section A) |
| l3-signal-to-position | screens[0].explain.text | You turned one number into three. The **signal** is an opinion, +0.4, and the **target position** is how mu... | correct | £1m / £100 = 10,000 shares; 0.4 x 10,000 - 0.25 x 10,000; recomputed (script section A) |
| l3-signal-to-position | screens[1].prose | The book still holds 2,500 shares. Move the signal and watch each layer follow. The target is the signal ti... | correct | order = target - holding; recomputed (script section A) |
| l3-signal-to-position | screens[1].question | Set the signal to −0.5. How many shares does the engine trade? Give a sale as a negative number. | correct | order = target - holding; recomputed (script section A) |
| l3-signal-to-position | screens[1].widget.answer | -7500 | correct | order = target - holding; recomputed (script section A) |
| l3-signal-to-position | screens[1].widget.accept | −7,500: from +2,500 to −5,000. | correct | order = target - holding; recomputed (script section A) |
| l3-signal-to-position | screens[1].widget.wrong[0].value | -5000 | correct | order = target - holding; recomputed (script section A) |
| l3-signal-to-position | screens[1].widget.wrong[1].value | 7500 | correct | order = target - holding; recomputed (script section A) |
| l3-signal-to-position | screens[1].hints[0].text | Read the order row at a signal of −0.50. | correct | order = target - holding; recomputed (script section A) |
| l3-signal-to-position | screens[1].hints[1].text | The target is −5,000; the book holds +2,500. | correct | order = target - holding; recomputed (script section A) |
| l3-signal-to-position | screens[1].hints[2].text | −5,000 − 2,500 = −7,500: sell 7,500. | correct | order = target - holding; recomputed (script section A) |
| l3-signal-to-position | screens[1].feedback.generic | Not quite right. The order is the target minus the holding. | correct | order = target - holding; recomputed (script section A) |
| l3-signal-to-position | screens[1].feedback.byKey.target | −5,000 is the target. The book is long 2,500, so it must sell those first: 7,500 in all. | correct | order = target - holding; recomputed (script section A) |
| l3-signal-to-position | screens[1].feedback.byKey.sign | Right size, wrong side. Going from long to short is a sale, so the order is negative. | correct | order = target - holding; recomputed (script section A) |
| l3-signal-to-position | screens[1].explain.text | The order crosses zero in one trade: sell the 2,500 we hold and 5,000 more. A slider move changes the signa... | correct | order = target - holding; recomputed (script section A) |
| l3-signal-to-position | screens[2].prose | Every backtest engine, and every live trading system, is one chain. The bars come in at one end; the portfo... | correct | signal, target, order, fill, portfolio: standard event-driven design (Chan ch. 3; AFML ch. 10 on bet sizing as a separate step) |
| l3-signal-to-position | screens[2].widget.lines[0].text | Data: validated daily bars | correct | signal, target, order, fill, portfolio: standard event-driven design (Chan ch. 3; AFML ch. 10 on bet sizing as a separate step) |
| l3-signal-to-position | screens[2].widget.lines[1].text | Signal: an opinion from −1 to +1 | correct | signal, target, order, fill, portfolio: standard event-driven design (Chan ch. 3; AFML ch. 10 on bet sizing as a separate step) |
| l3-signal-to-position | screens[2].widget.lines[2].text | Target: shares we want to hold, after sizing and limits | correct | signal, target, order, fill, portfolio: standard event-driven design (Chan ch. 3; AFML ch. 10 on bet sizing as a separate step) |
| l3-signal-to-position | screens[2].widget.lines[3].text | Order: target minus current holding | correct | signal, target, order, fill, portfolio: standard event-driven design (Chan ch. 3; AFML ch. 10 on bet sizing as a separate step) |
| l3-signal-to-position | screens[2].widget.lines[4].text | Fill: the price and quantity actually traded | correct | signal, target, order, fill, portfolio: standard event-driven design (Chan ch. 3; AFML ch. 10 on bet sizing as a separate step) |
| l3-signal-to-position | screens[2].widget.lines[5].text | Portfolio: cash, shares and equity | correct | signal, target, order, fill, portfolio: standard event-driven design (Chan ch. 3; AFML ch. 10 on bet sizing as a separate step) |
| l3-signal-to-position | screens[2].widget.answer | ["data", "signal", "target", "order", "fill", "port"] | correct | signal, target, order, fill, portfolio: standard event-driven design (Chan ch. 3; AFML ch. 10 on bet sizing as a separate step); key checked against the screen |
| l3-signal-to-position | screens[2].hints[0].text | Each layer needs the one before it as input. | correct | signal, target, order, fill, portfolio: standard event-driven design (Chan ch. 3; AFML ch. 10 on bet sizing as a separate step) |
| l3-signal-to-position | screens[2].hints[1].text | An order needs both a target and the current holding. | correct | signal, target, order, fill, portfolio: standard event-driven design (Chan ch. 3; AFML ch. 10 on bet sizing as a separate step) |
| l3-signal-to-position | screens[2].hints[2].text | Data, signal, target, order, fill, portfolio. | correct | signal, target, order, fill, portfolio: standard event-driven design (Chan ch. 3; AFML ch. 10 on bet sizing as a separate step) |
| l3-signal-to-position | screens[2].feedback.generic | Not quite right. Ask what each layer needs to exist before it can run. | correct | signal, target, order, fill, portfolio: standard event-driven design (Chan ch. 3; AFML ch. 10 on bet sizing as a separate step) |
| l3-signal-to-position | screens[2].explain.text | Each layer reads only the one before it. The signal never knows how many shares we hold; the order never kn... | correct | signal, target, order, fill, portfolio: standard event-driven design (Chan ch. 3; AFML ch. 10 on bet sizing as a separate step) |
| l3-signal-to-position | screens[3].prose | First box after the data. In lesson 1 your `vector_targets` returned a sign and called it a target. Here th... | correct | mutants through the page grader (script section D) |
| l3-signal-to-position | screens[3].widget.how | Check runs 6 hidden tests: a five-bar hand series at lookbacks 1 and 3, `make_bars(40)` (already defined) a... | correct | mutants through the page grader (script section D) |
| l3-signal-to-position | screens[3].hints[0].text | The same line as lesson 1's `vector_targets`. | correct | mutants through the page grader (script section D) |
| l3-signal-to-position | screens[3].hints[1].text | `close.pct_change(lookback)` is NaN for the first `lookback` bars. | correct | mutants through the page grader (script section D) |
| l3-signal-to-position | screens[3].hints[2].text | `return np.sign(close.pct_change(lookback)).fillna(0)`. | correct | mutants through the page grader (script section D) |
| l3-signal-to-position | screens[3].feedback.generic | Some tests failed. Take the sign of `close.pct_change(lookback)` and fill the NaNs with 0. | correct | mutants through the page grader (script section D) |
| l3-signal-to-position | screens[3].feedback.byKey.test-6 | Some signals are NaN. A bar with no history yet has no opinion: 0. | wrong | mutants through the page grader (script section D): NaN signals first fail test 1 |
| l3-signal-to-position | screens[3].explain.text | Keeping the dates as the index matters for the next layers: a target or an order always belongs to a bar. T... | correct | mutants through the page grader (script section D) |
| l3-signal-to-position | screens[4].prose | Seven days of targets for one share. The engine starts flat. Each day it trades only the difference between... | correct | orders are first differences of targets; recomputed (script section A) |
| l3-signal-to-position | screens[4].widget.rows[0][2].answer | 0 | correct | orders are first differences of targets; recomputed (script section A) |
| l3-signal-to-position | screens[4].widget.rows[1][2].answer | 4000 | correct | orders are first differences of targets; recomputed (script section A) |
| l3-signal-to-position | screens[4].widget.rows[2][2].answer | 0 | correct | orders are first differences of targets; recomputed (script section A) |
| l3-signal-to-position | screens[4].widget.rows[3][2].answer | 6000 | correct | orders are first differences of targets; recomputed (script section A) |
| l3-signal-to-position | screens[4].widget.rows[4][2].answer | -20000 | correct | orders are first differences of targets; recomputed (script section A) |
| l3-signal-to-position | screens[4].widget.rows[5][2].answer | 0 | correct | orders are first differences of targets; recomputed (script section A) |
| l3-signal-to-position | screens[4].widget.rows[6][2].answer | 10000 | correct | orders are first differences of targets; recomputed (script section A) |
| l3-signal-to-position | screens[4].hints[0].text | Order = today's target − yesterday's target. | correct | orders are first differences of targets; recomputed (script section A) |
| l3-signal-to-position | screens[4].hints[1].text | Day 4 goes from +10,000 to −10,000. | correct | orders are first differences of targets; recomputed (script section A) |
| l3-signal-to-position | screens[4].hints[2].text | 0, 4,000, 0, 6,000, −20,000, 0, 10,000. | correct | orders are first differences of targets; recomputed (script section A) |
| l3-signal-to-position | screens[4].feedback.generic | Not quite right. Subtract yesterday's target from today's, starting from 0. | correct | orders are first differences of targets; recomputed (script section A) |
| l3-signal-to-position | screens[4].explain.text | Day 4's flip from long 10,000 to short 10,000 is an order of 20,000 shares: twice the position, and twice t... | correct | orders are first differences of targets; recomputed (script section A) |
| l3-signal-to-position | screens[5].prose | Now the sizing box. Turn signals into whole shares: signal times `max_units`, rounded. A signal above 1 or ... | correct | np.round halves to even: 3.5 -> 4 (pandas documentation/NumPy); mutants through the page grader (script section D) |
| l3-signal-to-position | screens[5].widget.how | Check runs 6 hidden tests on short signal lists: values inside ±1, beyond it, NaN, and sizes that need roun... | correct | np.round halves to even: 3.5 -> 4 (pandas documentation/NumPy); mutants through the page grader (script section D) |
| l3-signal-to-position | screens[5].hints[0].text | Three steps: fill NaN with 0, clip to −1 and 1, then scale and round. | correct | np.round halves to even: 3.5 -> 4 (pandas documentation/NumPy); mutants through the page grader (script section D) |
| l3-signal-to-position | screens[5].hints[1].text | `s.fillna(0).clip(-1, 1)`. | correct | np.round halves to even: 3.5 -> 4 (pandas documentation/NumPy); mutants through the page grader (script section D) |
| l3-signal-to-position | screens[5].hints[2].text | `return np.round(s.fillna(0).clip(-1, 1) * max_units).astype(int)`. | correct | np.round halves to even: 3.5 -> 4 (pandas documentation/NumPy); mutants through the page grader (script section D) |
| l3-signal-to-position | screens[5].feedback.generic | Some tests failed. Fill NaN with 0, clip to ±1, multiply by `max_units`, round to whole shares. | correct | np.round halves to even: 3.5 -> 4 (pandas documentation/NumPy); mutants through the page grader (script section D) |
| l3-signal-to-position | screens[5].feedback.byKey.test-1 | Check the NaN (it must become 0) and the 1.7 (it must stop at 10,000). | correct | np.round halves to even: 3.5 -> 4 (pandas documentation/NumPy); mutants through the page grader (script section D) |
| l3-signal-to-position | screens[5].feedback.byKey.test-4 | 0.5 × 7 = 3.5 rounds to 4 here and 0.123 × 7 = 0.861 rounds to 1. Round, do not truncate. | correct | np.round halves to even: 3.5 -> 4 (pandas documentation/NumPy); mutants through the page grader (script section D) |
| l3-signal-to-position | screens[5].explain.text | Capping at the target layer means no signal, however strong, can size past the limit. A NaN signal becomes ... | correct | np.round halves to even: 3.5 -> 4 (pandas documentation/NumPy); mutants through the page grader (script section D) |
| l3-signal-to-position | screens[6].prose | Last box before the fill. An order is today's target minus yesterday's, and on day 0 it is the first target... | correct | Series.diff (pandas documentation); cumulative sum of orders is the target path; mutants through the page grader (script section D) |
| l3-signal-to-position | screens[6].widget.how | Check runs 6 hidden tests: a flip, a single day, a run of unchanged targets, repeated flips, a check that t... | correct | Series.diff (pandas documentation); cumulative sum of orders is the target path; mutants through the page grader (script section D) |
| l3-signal-to-position | screens[6].hints[0].text | `Series.diff()` is today minus yesterday, with NaN on day 0. | correct | Series.diff (pandas documentation); cumulative sum of orders is the target path; mutants through the page grader (script section D) |
| l3-signal-to-position | screens[6].hints[1].text | Replace that NaN with the first target: `orders.iloc[0] = t.iloc[0]`. | correct | Series.diff (pandas documentation); cumulative sum of orders is the target path; mutants through the page grader (script section D) |
| l3-signal-to-position | screens[6].hints[2].text | `orders = t.diff()`, then `orders.iloc[0] = t.iloc[0]`, then return it. | correct | Series.diff (pandas documentation); cumulative sum of orders is the target path; mutants through the page grader (script section D) |
| l3-signal-to-position | screens[6].feedback.generic | Some tests failed. Take `t.diff()` and set day 0's order to the first target. | correct | Series.diff (pandas documentation); cumulative sum of orders is the target path; mutants through the page grader (script section D) |
| l3-signal-to-position | screens[6].feedback.byKey.test-2 | A single target must be bought in full on day 0, from flat. | correct | Series.diff (pandas documentation); cumulative sum of orders is the target path; mutants through the page grader (script section D) |
| l3-signal-to-position | screens[6].feedback.byKey.test-4 | A flip from +10,000 to −10,000 is an order of −20,000, not −10,000. | wrong | mutants through the page grader (script section D): a flip traded as -10,000 first fails test 1, which holds the same flip |
| l3-signal-to-position | screens[6].explain.text | The cumulative sum of the orders is the target path, which is the test that the layer is honest. Day 0 star... | correct | Series.diff (pandas documentation); cumulative sum of orders is the target path; mutants through the page grader (script section D) |
| l3-signal-to-position | screens[7].prose | A colleague's engine skips the order layer: each day it sends the target itself as the order. The signal si... | correct | 10 x 4,000; recomputed (script section A) |
| l3-signal-to-position | screens[7].question | How many shares does the colleague's engine hold after day 10? | correct | 10 x 4,000; recomputed (script section A) |
| l3-signal-to-position | screens[7].widget.answer | 40000 | correct | 10 x 4,000; recomputed (script section A) |
| l3-signal-to-position | screens[7].widget.accept | 40,000: 4,000 bought on each of 10 days. | correct | 10 x 4,000; recomputed (script section A) |
| l3-signal-to-position | screens[7].widget.wrong[0].value | 4000 | correct | 10 x 4,000; recomputed (script section A) |
| l3-signal-to-position | screens[7].widget.wrong[1].value | 0 | correct | 10 x 4,000; recomputed (script section A) |
| l3-signal-to-position | screens[7].hints[0].text | Each day it buys 4,000 more, whatever it already holds. | correct | 10 x 4,000; recomputed (script section A) |
| l3-signal-to-position | screens[7].hints[1].text | Day 1: 4,000. Day 2: 8,000. | correct | 10 x 4,000; recomputed (script section A) |
| l3-signal-to-position | screens[7].hints[2].text | 10 days × 4,000 = 40,000 shares. | correct | 10 x 4,000; recomputed (script section A) |
| l3-signal-to-position | screens[7].feedback.generic | Not quite right. Add up the orders: the engine buys the whole target each day. | correct | 10 x 4,000; recomputed (script section A) |
| l3-signal-to-position | screens[7].feedback.byKey.intended | 4,000 is what we wanted to hold. Sending the target as the order buys 4,000 more every day, so the holding ... | correct | 10 x 4,000; recomputed (script section A) |
| l3-signal-to-position | screens[7].explain.text | Sending the target as the order adds it to the holding every day, so the position grows without limit. A ba... | correct | 10 x 4,000; recomputed (script section A) |
| l3-signal-to-position | screens[8].prose | Each day you computed three numbers from the signal $s_t$, the size limit $N$ and the holding $h_{t-1}$: $$... | correct | position limits act on the target (AFML ch. 10) |
| l3-signal-to-position | screens[8].question | A risk manager caps every position at 3,000 shares. Which layer changes? | correct | position limits act on the target (AFML ch. 10) |
| l3-signal-to-position | screens[8].widget.options[0].text | The target layer: clip the target at ±3,000 | correct | position limits act on the target (AFML ch. 10) |
| l3-signal-to-position | screens[8].widget.options[1].text | The signal layer: scale the signal down | correct | position limits act on the target (AFML ch. 10) |
| l3-signal-to-position | screens[8].widget.options[1].why | You edited research's opinion to fit a risk rule. The research log would then show a view nobody holds, and... | correct | position limits act on the target (AFML ch. 10) |
| l3-signal-to-position | screens[8].widget.options[2].text | The order layer: never send an order above 3,000 | correct | position limits act on the target (AFML ch. 10) |
| l3-signal-to-position | screens[8].widget.options[2].why | Capping orders lets the holding creep past the limit: 3,000 today, 3,000 more tomorrow. | correct | position limits act on the target (AFML ch. 10) |
| l3-signal-to-position | screens[8].widget.options[3].text | The fill layer: fill at most 3,000 | correct | position limits act on the target (AFML ch. 10) |
| l3-signal-to-position | screens[8].widget.options[3].why | Fills are what the market gave. Clipping them hides the problem and leaves the engine's holding wrong. | correct | position limits act on the target (AFML ch. 10) |
| l3-signal-to-position | screens[8].feedback.generic | Not quite right. Ask which layer says how much we want to hold. | correct | position limits act on the target (AFML ch. 10) |
| l3-signal-to-position | screens[8].explain.text | A cap is a statement about how much to hold, which is exactly the target. The signal stays as research prod... | correct | position limits act on the target (AFML ch. 10) |
| l3-signal-to-position | screens[9].prose | A portfolio manager runs a £50m book in a £100 share, so `max_units = 500_000`. The risk limit: no position... | correct | 5% of 2,000,000 = 100,000; 0.4 x 500,000 = 200,000 |
| l3-signal-to-position | screens[9].widget.options[0].text | The target: the 5% limit, 100,000 shares, was never applied | correct | 5% of 2,000,000 = 100,000; 0.4 x 500,000 = 200,000 |
| l3-signal-to-position | screens[9].widget.options[1].text | The signal: it should have read +0.20 | correct | 5% of 2,000,000 = 100,000; 0.4 x 500,000 = 200,000 |
| l3-signal-to-position | screens[9].widget.options[1].why | You moved the limit into the opinion. The signal is research's view and stays +0.4; the cap is a sizing rule. | correct | 5% of 2,000,000 = 100,000; 0.4 x 500,000 = 200,000 |
| l3-signal-to-position | screens[9].widget.options[2].text | The order: it should have been 100,000 with the target left at 200,000 | correct | 5% of 2,000,000 = 100,000; 0.4 x 500,000 = 200,000 |
| l3-signal-to-position | screens[9].widget.options[2].why | Then tomorrow the engine would buy another 100,000 to reach its target, and break the limit anyway. | correct | 5% of 2,000,000 = 100,000; 0.4 x 500,000 = 200,000 |
| l3-signal-to-position | screens[9].widget.options[3].text | None: 200,000 is below `max_units` | correct | 5% of 2,000,000 = 100,000; 0.4 x 500,000 = 200,000 |
| l3-signal-to-position | screens[9].widget.options[3].why | `max_units` is the book's size limit. The volume limit is tighter: 5% of 2,000,000 is 100,000. | correct | 5% of 2,000,000 = 100,000; 0.4 x 500,000 = 200,000 |
| l3-signal-to-position | screens[9].hints[0].text | 5% of 2,000,000 shares is the most we may hold. | correct | 5% of 2,000,000 = 100,000; 0.4 x 500,000 = 200,000 |
| l3-signal-to-position | screens[9].hints[1].text | The limit is 100,000; the logged target is 200,000. | correct | 5% of 2,000,000 = 100,000; 0.4 x 500,000 = 200,000 |
| l3-signal-to-position | screens[9].hints[2].text | The target layer should have clipped 200,000 to 100,000. The signal and the order arithmetic are fine. | correct | 5% of 2,000,000 = 100,000; 0.4 x 500,000 = 200,000 |
| l3-signal-to-position | screens[9].feedback.generic | Not quite right. Find the first logged number that breaks the limit. | correct | 5% of 2,000,000 = 100,000; 0.4 x 500,000 = 200,000 |
| l3-signal-to-position | screens[9].explain.text | The signal of +0.4 times 500,000 gives 200,000, and the 5% cap of 100,000 should have clipped it there. The... | correct | 5% of 2,000,000 = 100,000; 0.4 x 500,000 = 200,000 |
| l3-signal-to-position | summary.ideas[0] | The signal is an opinion from −1 to +1; the target is whole shares after sizing and limits; the order is ta... | correct | restates screens 0 to 8 |
| l3-signal-to-position | summary.ideas[1] | Limits and caps edit the target, never the signal, and the engine trades only orders. | correct | restates screens 0 to 8 |
| l3-signal-to-position | summary.ideas[2] | A flip trades twice the position, an unchanged target trades nothing, and a NaN signal means a target of 0. | correct | restates screens 0 to 8 |
| l3-signal-to-position | summary.formula.name | Order | correct | restates screens 0 to 8 |
| l3-signal-to-position | summary.formula.tex | \text{order}_t = \text{target}_t - \text{target}_{t-1}, \quad \text{target}_{-1} = 0 | correct | restates screens 0 to 8 |
| l3-signal-to-position | summary.formula.note | The orders add back up to the targets. | correct | restates screens 0 to 8 |
| l3-signal-to-position | summary.trap | Sending the target as the order adds it to the holding every day, so the position grows without limit. | correct | restates screens 0 to 8 |
| l3-signal-to-position | quiz[0].prose | A signal of +0.6 with `max_units = 5_000`. | correct | recomputed (script section A) |
| l3-signal-to-position | quiz[0].widget.answer | 3000 | correct | recomputed (script section A) |
| l3-signal-to-position | quiz[0].widget.accept | 3,000: 0.6 × 5,000. | correct | recomputed (script section A) |
| l3-signal-to-position | quiz[0].widget.wrong[0].value | 5000 | correct | recomputed (script section A) |
| l3-signal-to-position | quiz[0].feedback.generic | Not quite right. Multiply the signal by `max_units`. | correct | recomputed (script section A) |
| l3-signal-to-position | quiz[0].explain.text | The signal scales the limit: +0.6 asks for 60% of the 5,000 shares. A signal of 1 or more would hold all 5,... | correct | recomputed (script section A) |
| l3-signal-to-position | quiz[1].prose | The engine holds 2,000 shares. Today's target is −3,000. | correct | recomputed (script section A) |
| l3-signal-to-position | quiz[1].widget.answer | -5000 | correct | recomputed (script section A) |
| l3-signal-to-position | quiz[1].widget.accept | −5,000: sell 2,000 and short 3,000. | correct | recomputed (script section A) |
| l3-signal-to-position | quiz[1].widget.wrong[0].value | -3000 | correct | recomputed (script section A) |
| l3-signal-to-position | quiz[1].widget.wrong[1].value | -1000 | correct | recomputed (script section A) |
| l3-signal-to-position | quiz[1].widget.wrong[2].value | 5000 | correct | recomputed (script section A) |
| l3-signal-to-position | quiz[1].feedback.generic | Not quite right. Order = target − holding. | correct | recomputed (script section A) |
| l3-signal-to-position | quiz[1].feedback.byKey.target | That sends the target as the order. The 2,000 long must be sold first. | correct | recomputed (script section A) |
| l3-signal-to-position | quiz[1].feedback.byKey.add | You added the holding. Subtract it: −3,000 − 2,000. | correct | recomputed (script section A) |
| l3-signal-to-position | quiz[1].feedback.byKey.sign | −3,000 − 2,000 is −5,000, which is a sale. The question asks for a sale as a negative number, and +5,000 wo... | correct | recomputed (script section A) |
| l3-signal-to-position | quiz[1].explain.text | −3,000 − 2,000 = −5,000. The first 2,000 shares close the long; the next 3,000 open the short. | correct | recomputed (script section A) |
| l3-signal-to-position | quiz[2].prose | On the first day of a 20-day lookback the signal is NaN: there is no data yet. | correct | NaN propagates through arithmetic |
| l3-signal-to-position | quiz[2].widget.options[0].text | 0 shares | correct | NaN propagates through arithmetic |
| l3-signal-to-position | quiz[2].widget.options[1].text | NaN shares | correct | NaN propagates through arithmetic |
| l3-signal-to-position | quiz[2].widget.options[1].why | NaN would flow into the order, the cash and the equity, and every number after it would be NaN. | correct | NaN propagates through arithmetic |
| l3-signal-to-position | quiz[2].widget.options[2].text | `max_units`, to be invested from day one | correct | NaN propagates through arithmetic |
| l3-signal-to-position | quiz[2].widget.options[2].why | No signal means no opinion. Holding the maximum is an opinion the data never gave. | correct | NaN propagates through arithmetic |
| l3-signal-to-position | quiz[2].feedback.generic | Not quite right. Think about what NaN does downstream. | correct | NaN propagates through arithmetic |
| l3-signal-to-position | quiz[2].explain.text | Filling a NaN signal with 0 keeps every later number defined. The first 20 days hold nothing, which is hone... | correct | NaN propagates through arithmetic |
| l3-signal-to-position | quiz[3].prose | Targets over six days, starting flat: 0, 3,000, 3,000, −2,000, −2,000, 1,000. | correct | recomputed (script section A) |
| l3-signal-to-position | quiz[3].widget.answer | 11000 | correct | recomputed (script section A) |
| l3-signal-to-position | quiz[3].widget.accept | 11,000: 3,000 + 5,000 + 3,000. | correct | recomputed (script section A) |
| l3-signal-to-position | quiz[3].widget.wrong[0].value | 1000 | correct | recomputed (script section A) |
| l3-signal-to-position | quiz[3].widget.wrong[1].value | 8000 | correct | recomputed (script section A) |
| l3-signal-to-position | quiz[3].feedback.generic | Not quite right. Add the absolute sizes of the orders. | correct | recomputed (script section A) |
| l3-signal-to-position | quiz[3].feedback.byKey.sum | That adds the orders with their signs, which gives the final holding. Costs follow the size of every trade. | correct | recomputed (script section A) |
| l3-signal-to-position | quiz[3].feedback.byKey.noflip | The move from 3,000 to −2,000 is a sale of 5,000, not 2,000. | correct | recomputed (script section A) |
| l3-signal-to-position | quiz[3].explain.text | The orders are 0, 3,000, 0, −5,000, 0 and 3,000. Their sizes add to 11,000 shares. Lesson 6 charges costs o... | correct | recomputed (script section A) |
| l3-signal-to-position | screens[3].widget.tests | 6 hidden tests: the model solution passes, the starter fails | correct | grade-all --code (page grader under Pyodide); mutants in script section D |
| l3-signal-to-position | screens[5].widget.tests | 6 hidden tests: the model solution passes, the starter fails | correct | grade-all --code (page grader under Pyodide); mutants in script section D |
| l3-signal-to-position | screens[6].widget.tests | 6 hidden tests: the model solution passes, the starter fails | correct | grade-all --code (page grader under Pyodide); mutants in script section D |
| l4-accounting | objectives[0] | Track cash, holdings and equity correctly through every trade. | correct | lesson header |
| l4-accounting | objectives[1] | Show that a fill changes equity only by its cost. | correct | lesson header |
| l4-accounting | screens[0].prose | A £10,000 account trades one share whose close starts at £50.00. Each row is one day: the fill happens duri... | correct | E = C + S p; recomputed (script section A) |
| l4-accounting | screens[0].canvas.maxHeight | 150 | correct | E = C + S p; recomputed (script section A) |
| l4-accounting | screens[0].question | Fill in the cash and the equity at the end of days 1 and 2. | correct | E = C + S p; recomputed (script section A) |
| l4-accounting | screens[0].widget.rows[0] | ["Start", "", "10000.00", "0", "10000.00"] | correct | E = C + S p; recomputed (script section A) |
| l4-accounting | screens[0].widget.rows[1][2].answer | 4989 | correct | E = C + S p; recomputed (script section A) |
| l4-accounting | screens[0].widget.rows[1][4].answer | 10029 | correct | E = C + S p; recomputed (script section A) |
| l4-accounting | screens[0].widget.rows[2][2].answer | 4989 | correct | E = C + S p; recomputed (script section A) |
| l4-accounting | screens[0].widget.rows[2][4].answer | 9969 | correct | E = C + S p; recomputed (script section A) |
| l4-accounting | screens[0].hints[0].text | The buy pays 100 × £50.10 plus the £1 fee out of cash. | correct | E = C + S p; recomputed (script section A) |
| l4-accounting | screens[0].hints[1].text | Day 1 cash: 10,000 − 5,010 − 1 = 4,989. | correct | E = C + S p; recomputed (script section A) |
| l4-accounting | screens[0].hints[2].text | Equity is cash + 100 × close: 4,989 + 5,040 = 10,029, then 4,989 + 4,980 = 9,969. | correct | E = C + S p; recomputed (script section A) |
| l4-accounting | screens[0].feedback.generic | Not quite right. Cash falls by the shares' price plus the fee; equity is cash plus shares times the close. | correct | E = C + S p; recomputed (script section A) |
| l4-accounting | screens[0].explain.text | The buy turned £5,011 of cash into 100 shares and a £1 fee. On day 2 nothing traded, so cash stayed at £4,9... | correct | E = C + S p; recomputed (script section A) |
| l4-accounting | screens[1].prose | Day 1 again, just after the fill: cash £4,989 and 100 shares. Slide the day's close and watch equity. | correct | recomputed (script section A) |
| l4-accounting | screens[1].question | At what close is equity back to exactly £10,000? | correct | recomputed (script section A) |
| l4-accounting | screens[1].widget.answer | 50.11 | correct | recomputed (script section A) |
| l4-accounting | screens[1].widget.accept | £50.11: 4,989 + 100 × 50.11 = 10,000. | correct | recomputed (script section A) |
| l4-accounting | screens[1].widget.wrong[0].value | 50.1 | correct | recomputed (script section A) |
| l4-accounting | screens[1].widget.wrong[1].value | 50.0 | correct | recomputed (script section A) |
| l4-accounting | screens[1].hints[0].text | Slide until the caption reads £0.00. | correct | recomputed (script section A) |
| l4-accounting | screens[1].hints[1].text | Solve 4,989 + 100 × close = 10,000. | correct | recomputed (script section A) |
| l4-accounting | screens[1].hints[2].text | Close = 5,011 / 100 = £50.11. | correct | recomputed (script section A) |
| l4-accounting | screens[1].feedback.generic | Not quite right. Find the close where cash plus 100 shares makes £10,000. | correct | recomputed (script section A) |
| l4-accounting | screens[1].feedback.byKey.fill | At the fill price, £50.10, equity is £9,999: the £1 fee is still missing. | correct | recomputed (script section A) |
| l4-accounting | screens[1].feedback.byKey.start | At £50.00 equity is £9,989. The fill was 10p above that, and the fee is on top. | correct | recomputed (script section A) |
| l4-accounting | screens[1].explain.text | Equity is £10,000 at a close of £50.11. The fill moved £5,010 from cash into shares worth £5,010, and the £... | correct | recomputed (script section A) |
| l4-accounting | screens[2].prose | Mark the shares at the fill price itself, the instant after the day-1 buy of 100 at £50.10 with a £1 fee. B... | correct | derivation: E' = E - c; recomputed (script section A) |
| l4-accounting | screens[2].widget.answer | -1 | correct | derivation: E' = E - c; recomputed (script section A) |
| l4-accounting | screens[2].widget.accept | −£1: only the fee leaves the account. | correct | derivation: E' = E - c; recomputed (script section A) |
| l4-accounting | screens[2].widget.wrong[0].value | -5011 | correct | derivation: E' = E - c; recomputed (script section A) |
| l4-accounting | screens[2].widget.wrong[1].value | 0 | correct | derivation: E' = E - c; recomputed (script section A) |
| l4-accounting | screens[2].widget.wrong[2].value | 1 | correct | derivation: E' = E - c; recomputed (script section A) |
| l4-accounting | screens[2].hints[0].text | After the fill, equity = 4,989 + 100 × 50.10. | correct | derivation: E' = E - c; recomputed (script section A) |
| l4-accounting | screens[2].hints[1].text | 100 × 50.10 = 5,010. | correct | derivation: E' = E - c; recomputed (script section A) |
| l4-accounting | screens[2].hints[2].text | 4,989 + 5,010 = 9,999, one pound below 10,000. | correct | derivation: E' = E - c; recomputed (script section A) |
| l4-accounting | screens[2].feedback.generic | Not quite right. Compute equity after the fill at £50.10 and compare it with £10,000. | correct | derivation: E' = E - c; recomputed (script section A) |
| l4-accounting | screens[2].feedback.byKey.cash | That is the change in cash. The £5,010 did not vanish: it became 100 shares worth £5,010. | correct | derivation: E' = E - c; recomputed (script section A) |
| l4-accounting | screens[2].feedback.byKey.zero | The shares are worth what was paid, but the £1 fee is gone. | correct | derivation: E' = E - c; recomputed (script section A) |
| l4-accounting | screens[2].feedback.byKey.sign | Only the £1 fee leaves, so equity falls from £10,000 to £9,999. A positive £1 reads the fee as an addition ... | correct | derivation: E' = E - c; recomputed (script section A) |
| l4-accounting | screens[2].explain.text | At the fill price, the shares are worth exactly the cash paid for them, so the fill moves value between two... | correct | derivation: E' = E - c; recomputed (script section A) |
| l4-accounting | screens[3].prose | Days 3 and 4. Day 3 buys 50 more at £49.70; day 4 sells all 150 at £50.60. Each trade pays a £1 fee. Edge c... | correct | recomputed (script section A) |
| l4-accounting | screens[3].canvas.maxHeight | 150 | correct | recomputed (script section A) |
| l4-accounting | screens[3].question | Fill in cash, shares and equity for days 3 and 4. | correct | recomputed (script section A) |
| l4-accounting | screens[3].widget.rows[0] | ["2", "none", "4989.00", "100", "9969.00"] | correct | recomputed (script section A) |
| l4-accounting | screens[3].widget.rows[1][2].answer | 2503 | correct | recomputed (script section A) |
| l4-accounting | screens[3].widget.rows[1][4].answer | 10033 | correct | recomputed (script section A) |
| l4-accounting | screens[3].widget.rows[2][2].answer | 10092 | correct | recomputed (script section A) |
| l4-accounting | screens[3].widget.rows[2][3].answer | 0 | correct | recomputed (script section A) |
| l4-accounting | screens[3].widget.rows[2][4].answer | 10092 | correct | recomputed (script section A) |
| l4-accounting | screens[3].hints[0].text | A sale adds the proceeds to cash, then subtracts the fee. | correct | recomputed (script section A) |
| l4-accounting | screens[3].hints[1].text | Day 3: 4,989 − 50 × 49.70 − 1 = 2,503. Day 4: 2,503 + 150 × 50.60 − 1. | correct | recomputed (script section A) |
| l4-accounting | screens[3].hints[2].text | Day 3 equity 2,503 + 150 × 50.20 = 10,033. Day 4 cash 10,092, 0 shares, equity 10,092. | correct | recomputed (script section A) |
| l4-accounting | screens[3].feedback.generic | Not quite right. A buy spends price × shares plus the fee; a sale receives price × shares minus the fee. | correct | recomputed (script section A) |
| l4-accounting | screens[3].explain.text | With 0 shares, equity is the cash and the close no longer matters: day 4's close of £50.90 adds nothing. Th... | correct | recomputed (script section A) |
| l4-accounting | screens[4].prose | Day 5: from flat, sell 80 shares we do not own at £51.00, with a £1 fee. This is a **short**: cash goes up,... | correct | short sale: cash up, shares negative (margin and borrow fees left out, a stated simplification); recomputed (script section A) |
| l4-accounting | screens[4].canvas.maxHeight | 150 | correct | short sale: cash up, shares negative (margin and borrow fees left out, a stated simplification); recomputed (script section A) |
| l4-accounting | screens[4].question | Fill in cash, shares and equity at the end of day 5. | correct | short sale: cash up, shares negative (margin and borrow fees left out, a stated simplification); recomputed (script section A) |
| l4-accounting | screens[4].widget.rows[0] | ["4", "sell 150 at 50.60", "10092.00", "0", "10092.00"] | correct | short sale: cash up, shares negative (margin and borrow fees left out, a stated simplification); recomputed (script section A) |
| l4-accounting | screens[4].widget.rows[1][2].answer | 14171 | correct | short sale: cash up, shares negative (margin and borrow fees left out, a stated simplification); recomputed (script section A) |
| l4-accounting | screens[4].widget.rows[1][3].answer | -80 | correct | short sale: cash up, shares negative (margin and borrow fees left out, a stated simplification); recomputed (script section A) |
| l4-accounting | screens[4].widget.rows[1][4].answer | 10067 | correct | short sale: cash up, shares negative (margin and borrow fees left out, a stated simplification); recomputed (script section A) |
| l4-accounting | screens[4].hints[0].text | The sale brings in 80 × £51.00, less the fee. | correct | short sale: cash up, shares negative (margin and borrow fees left out, a stated simplification); recomputed (script section A) |
| l4-accounting | screens[4].hints[1].text | Cash 10,092 + 4,080 − 1 = 14,171; shares −80. | correct | short sale: cash up, shares negative (margin and borrow fees left out, a stated simplification); recomputed (script section A) |
| l4-accounting | screens[4].hints[2].text | Equity = 14,171 + (−80) × 51.30 = 14,171 − 4,104 = 10,067. | correct | short sale: cash up, shares negative (margin and borrow fees left out, a stated simplification); recomputed (script section A) |
| l4-accounting | screens[4].feedback.generic | Not quite right. A short sale adds the proceeds to cash, and the negative shares are marked at the close. | correct | short sale: cash up, shares negative (margin and borrow fees left out, a stated simplification); recomputed (script section A) |
| l4-accounting | screens[4].explain.text | The £4,080 in cash is not profit: we owe 80 shares, worth −£4,104 at the close. Equity fell £25: the £1 fee... | correct | short sale: cash up, shares negative (margin and borrow fees left out, a stated simplification); recomputed (script section A) |
| l4-accounting | screens[5].prose | Day 6: no trade. The account is short 80 shares, and the close falls from £51.30 to £50.80. Cash does not m... | correct | recomputed (script section A) |
| l4-accounting | screens[5].canvas.maxHeight | 150 | correct | recomputed (script section A) |
| l4-accounting | screens[5].question | By how much does equity change on day 6, in £? | correct | recomputed (script section A) |
| l4-accounting | screens[5].widget.answer | 40 | correct | recomputed (script section A) |
| l4-accounting | screens[5].widget.accept | +£40: −80 × (50.80 − 51.30). | correct | recomputed (script section A) |
| l4-accounting | screens[5].widget.wrong[0].value | -40 | correct | recomputed (script section A) |
| l4-accounting | screens[5].widget.wrong[1].value | 0 | correct | recomputed (script section A) |
| l4-accounting | screens[5].hints[0].text | With no trade, only shares × the price change moves equity. | correct | recomputed (script section A) |
| l4-accounting | screens[5].hints[1].text | The price change is −£0.50, and shares are −80. | correct | recomputed (script section A) |
| l4-accounting | screens[5].hints[2].text | −80 × (−0.50) = +£40. | correct | recomputed (script section A) |
| l4-accounting | screens[5].feedback.generic | Not quite right. Multiply the shares held by the change in close. | correct | recomputed (script section A) |
| l4-accounting | screens[5].feedback.byKey.sign | You treated the short as a long. With −80 shares, a 50p fall is a gain: −80 × −0.50 = +40. | correct | recomputed (script section A) |
| l4-accounting | screens[5].feedback.byKey.cash | Cash did not move, but the shares owed got cheaper, so equity did. | correct | recomputed (script section A) |
| l4-accounting | screens[5].explain.text | On a day with no trade, the change in equity is shares held times the change in close: $-80 \times (-0.50) ... | correct | recomputed (script section A) |
| l4-accounting | screens[6].prose | Write the portfolio the engine fills. `fill(qty, price, cost)` buys `qty` shares at `price` (a sale when `q... | correct | mutants through the page grader (script section D); conservation identity |
| l4-accounting | screens[6].widget.how | Check runs 7 hidden tests: the lesson's five-day ledger (`run_ledger`, equities to 2 places), a new account... | correct | mutants through the page grader (script section D); conservation identity |
| l4-accounting | screens[6].hints[0].text | A buy spends `qty * price`; a sale has negative `qty`, so the same line raises cash. | correct | mutants through the page grader (script section D); conservation identity |
| l4-accounting | screens[6].hints[1].text | `self.cash -= qty * price + cost`, then `self.shares += qty`. | correct | mutants through the page grader (script section D); conservation identity |
| l4-accounting | screens[6].hints[2].text | Start `fill` with `if qty == 0: return`, and return `self.cash + self.shares * price` from `equity`. | correct | mutants through the page grader (script section D); conservation identity |
| l4-accounting | screens[6].feedback.generic | Some tests failed. One line moves cash by `qty * price + cost`; one moves shares by `qty`. | correct | mutants through the page grader (script section D); conservation identity |
| l4-accounting | screens[6].feedback.byKey.test-5 | A zero-quantity fill changed the account. No trade means no fee. | correct | mutants through the page grader (script section D); conservation identity |
| l4-accounting | screens[6].feedback.byKey.test-7 | Some fill changed equity by more or less than its cost. Check the sign: a sale adds `-qty * price` to cash. | wrong | mutants through the page grader (script section D): a wrong sign on a sale first fails test 1, the ledger |
| l4-accounting | screens[6].explain.text | One signed line handles buys, sales, shorts and covers: `cash -= qty * price + cost`. The conservation test... | correct | mutants through the page grader (script section D); conservation identity |
| l4-accounting | screens[7].prose | Back to day 1: buy 100 at £50.10 with a £1 fee, close £50.40. Four colleagues report the day's closing equity. | correct | mark to market at the close |
| l4-accounting | screens[7].canvas.maxHeight | 150 | correct | mark to market at the close |
| l4-accounting | screens[7].widget.options[0].text | £10,029 | correct | mark to market at the close |
| l4-accounting | screens[7].widget.options[1].text | £9,999 | correct | mark to market at the close |
| l4-accounting | screens[7].widget.options[1].why | You marked the shares at the fill price. The day ends at the close, £50.40, so the shares are worth £5,040. | correct | mark to market at the close |
| l4-accounting | screens[7].widget.options[2].text | £10,028 | correct | mark to market at the close |
| l4-accounting | screens[7].widget.options[2].why | You charged the £1 fee twice: once in cash and once more off equity. Cash already paid it. | correct | mark to market at the close |
| l4-accounting | screens[7].widget.options[3].text | £10,030 | correct | mark to market at the close |
| l4-accounting | screens[7].widget.options[3].why | You left out the £1 fee. Cash paid £5,011, not £5,010. | correct | mark to market at the close |
| l4-accounting | screens[7].hints[0].text | Equity at the end of the day uses the close. | correct | mark to market at the close |
| l4-accounting | screens[7].hints[1].text | Cash is 10,000 − 5,010 − 1 = 4,989. | correct | mark to market at the close |
| l4-accounting | screens[7].hints[2].text | 4,989 + 100 × 50.40 = 10,029. | correct | mark to market at the close |
| l4-accounting | screens[7].feedback.generic | Not quite right. Take cash after the fee, then mark the shares at the close. | correct | mark to market at the close |
| l4-accounting | screens[7].feedback.byKey.fillpx | That marks at the fill price, which is right only at the instant of the fill. Mark-to-market uses the close. | correct | mark to market at the close |
| l4-accounting | screens[7].feedback.byKey.twice | The fee comes out of cash once. Subtracting it again from equity counts it twice. | correct | mark to market at the close |
| l4-accounting | screens[7].explain.text | The fill price sets the cash; the close sets the value of the shares. Mixing them up makes every day's P&L ... | correct | mark to market at the close |
| l4-accounting | screens[8].prose | Every row you filled obeyed one identity: equity is cash plus shares times price, $E = C + S\,p$. A fill of... | correct | derivation: (C - qp - c) + (S + q)p = C + Sp - c |
| l4-accounting | screens[8].widget.lines[0].text | $E = C + S\,p$: equity before the fill, marked at the fill price | correct | derivation: (C - qp - c) + (S + q)p = C + Sp - c |
| l4-accounting | screens[8].widget.lines[1].text | $E' = C' + S'\,p$: equity after the fill, at the same price | correct | derivation: (C - qp - c) + (S + q)p = C + Sp - c |
| l4-accounting | screens[8].widget.lines[2].text | $E' = (C - qp - c) + (S + q)\,p$: substitute the new cash and shares | correct | derivation: (C - qp - c) + (S + q)p = C + Sp - c |
| l4-accounting | screens[8].widget.lines[3].text | $E' = C + Sp - c$: the $-qp$ and $+qp$ cancel | correct | derivation: (C - qp - c) + (S + q)p = C + Sp - c |
| l4-accounting | screens[8].widget.lines[4].text | $E' = E - c$: the first two terms are $E$ | correct | derivation: (C - qp - c) + (S + q)p = C + Sp - c |
| l4-accounting | screens[8].widget.answer | ["a", "b", "c", "d", "e"] | correct | derivation: (C - qp - c) + (S + q)p = C + Sp - c; key checked against the screen |
| l4-accounting | screens[8].hints[0].text | Start from the two definitions of equity, before and after. | correct | derivation: (C - qp - c) + (S + q)p = C + Sp - c |
| l4-accounting | screens[8].hints[1].text | Then substitute $C'$ and $S'$ into $E'$. | correct | derivation: (C - qp - c) + (S + q)p = C + Sp - c |
| l4-accounting | screens[8].hints[2].text | a and b, then c, d, e. | correct | derivation: (C - qp - c) + (S + q)p = C + Sp - c |
| l4-accounting | screens[8].feedback.generic | Not quite right. Write both equities, substitute, then cancel. | correct | derivation: (C - qp - c) + (S + q)p = C + Sp - c |
| l4-accounting | screens[8].feedback.byKey.e | $E' = E - c$ is the conclusion. It comes after the $qp$ terms cancel. | correct | derivation: (C - qp - c) + (S + q)p = C + Sp - c |
| l4-accounting | screens[8].explain.text | The $qp$ paid in cash reappears as $q$ shares worth $p$ each, so they cancel. What is left is $E' = E - c$,... | correct | derivation: (C - qp - c) + (S + q)p = C + Sp - c |
| l4-accounting | screens[9].prose | After a year of paper trading, the broker's statement shows £1,000,000 less £61,240 of commissions over 3,0... | correct | 61,240 / 3,062 = 20; daily cash and position reconciliation |
| l4-accounting | screens[9].widget.options[0].text | The engine's `fill` never subtracts the cost; a daily reconciliation of cash against the broker catches it | correct | 61,240 / 3,062 = 20; daily cash and position reconciliation |
| l4-accounting | screens[9].widget.options[1].text | A look-ahead leak; a Sharpe above 2 would have flagged it | correct | 61,240 / 3,062 = 20; daily cash and position reconciliation |
| l4-accounting | screens[9].widget.options[1].why | A missing fee adds a steady £20 per trade, which looks like a slightly better strategy. The Sharpe stays or... | correct | 61,240 / 3,062 = 20; daily cash and position reconciliation |
| l4-accounting | screens[9].widget.options[2].text | Marking at the fill price; the drawdown would have shown it | correct | 61,240 / 3,062 = 20; daily cash and position reconciliation |
| l4-accounting | screens[9].widget.options[2].why | That bug moves each day's P&L up or down by the fill-to-close gap. It would not add up to exactly the commi... | correct | 61,240 / 3,062 = 20; daily cash and position reconciliation |
| l4-accounting | screens[9].widget.options[3].text | No bug: the broker overcharged | correct | 61,240 / 3,062 = 20; daily cash and position reconciliation |
| l4-accounting | screens[9].widget.options[3].why | The gap equals the commission total to the pound. The engine is the one leaving something out. | correct | 61,240 / 3,062 = 20; daily cash and position reconciliation |
| l4-accounting | screens[9].hints[0].text | The gap is exactly the total commission. | correct | 61,240 / 3,062 = 20; daily cash and position reconciliation |
| l4-accounting | screens[9].hints[1].text | £61,240 over 3,062 trades is £20 a trade. | correct | 61,240 / 3,062 = 20; daily cash and position reconciliation |
| l4-accounting | screens[9].hints[2].text | Costs are missing from cash. Only comparing cash and shares with an outside record finds that. | correct | 61,240 / 3,062 = 20; daily cash and position reconciliation |
| l4-accounting | screens[9].feedback.generic | Not quite right. Look at what the gap equals. | correct | 61,240 / 3,062 = 20; daily cash and position reconciliation |
| l4-accounting | screens[9].explain.text | A dropped cost makes every trade £20 too profitable, a smooth bias that no Sharpe or drawdown check can see... | correct | 61,240 / 3,062 = 20; daily cash and position reconciliation |
| l4-accounting | summary.ideas[0] | Equity is cash plus shares times price, marked to market at every close. | correct | restates the identity |
| l4-accounting | summary.ideas[1] | A fill moves value between cash and shares; at the fill price it changes equity only by its cost. | correct | restates the identity |
| l4-accounting | summary.ideas[2] | One signed line covers buys, sales, shorts and covers; a zero order changes nothing; a flat account's equit... | correct | restates the identity |
| l4-accounting | summary.formula.name | Equity | correct | restates the identity |
| l4-accounting | summary.formula.tex | E = C + S\,p, \qquad \text{fill: } C' = C - qp - c,\; S' = S + q \;\Rightarrow\; E' = E - c | correct | restates the identity |
| l4-accounting | summary.formula.note | Mark at the close for the day's equity; at the fill price only to check the identity. | correct | restates the identity |
| l4-accounting | summary.trap | Marking at the fill price, or charging the cost twice, gives a smooth, wrong equity curve that no metric ca... | correct | restates the identity |
| l4-accounting | quiz[0].prose | An account with £10,000 cash and no shares buys 200 shares at £25.05, paying a £1 fee. | correct | recomputed (script section A) |
| l4-accounting | quiz[0].widget.answer | 4989 | correct | recomputed (script section A) |
| l4-accounting | quiz[0].widget.accept | £4,989.00: 10,000 − 5,010 − 1. | correct | recomputed (script section A) |
| l4-accounting | quiz[0].widget.wrong[0].value | 4990 | correct | recomputed (script section A) |
| l4-accounting | quiz[0].widget.wrong[1].value | 4991 | correct | recomputed (script section A) |
| l4-accounting | quiz[0].feedback.generic | Not quite right. Cash falls by 200 × £25.05 and by the fee. | correct | recomputed (script section A) |
| l4-accounting | quiz[0].feedback.byKey.nofee | You left out the £1 fee. | correct | recomputed (script section A) |
| l4-accounting | quiz[0].feedback.byKey.addfee | The fee is paid, so it comes off cash too. | correct | recomputed (script section A) |
| l4-accounting | quiz[0].explain.text | 200 × £25.05 = £5,010, and the fee makes it £5,011. £10,000 − £5,011 = £4,989. | correct | recomputed (script section A) |
| l4-accounting | quiz[1].prose | Same account: £4,989 cash and 200 shares. The day closes at £25.30. | correct | recomputed (script section A) |
| l4-accounting | quiz[1].widget.answer | 10049 | correct | recomputed (script section A) |
| l4-accounting | quiz[1].widget.accept | £10,049.00: 4,989 + 200 × 25.30. | correct | recomputed (script section A) |
| l4-accounting | quiz[1].widget.wrong[0].value | 9999 | correct | recomputed (script section A) |
| l4-accounting | quiz[1].feedback.generic | Not quite right. Add the shares at the close to the cash. | correct | recomputed (script section A) |
| l4-accounting | quiz[1].feedback.byKey.fill | You marked at the fill price, £25.05. The day's equity uses the close. | correct | recomputed (script section A) |
| l4-accounting | quiz[1].explain.text | 200 × £25.30 = £5,060, plus £4,989 of cash. The £49 gain over £10,000 is 25p a share of market move less th... | correct | recomputed (script section A) |
| l4-accounting | quiz[2].prose | A flat account with £20,000 cash sells short 100 shares at £40.00 with a £2 fee. | correct | q = -100: 20,000 + 4,000 - 2 = 23,998; equity 19,998 |
| l4-accounting | quiz[2].widget.options[0].text | Cash rises to £23,998, shares go to −100, and equity at £40 falls to £19,998 | correct | q = -100: 20,000 + 4,000 - 2 = 23,998; equity 19,998 |
| l4-accounting | quiz[2].widget.options[1].text | Equity rises by £4,000 to £24,000 | correct | q = -100: 20,000 + 4,000 - 2 = 23,998; equity 19,998 |
| l4-accounting | quiz[2].widget.options[1].why | You counted the proceeds as profit. The account owes 100 shares, worth −£4,000, which cancel them. | correct | q = -100: 20,000 + 4,000 - 2 = 23,998; equity 19,998 |
| l4-accounting | quiz[2].widget.options[2].text | Cash falls by £4,002, because shares were traded | correct | q = -100: 20,000 + 4,000 - 2 = 23,998; equity 19,998 |
| l4-accounting | quiz[2].widget.options[2].why | A sale, short or not, brings cash in. Cash falls only on a buy. | correct | q = -100: 20,000 + 4,000 - 2 = 23,998; equity 19,998 |
| l4-accounting | quiz[2].feedback.generic | Not quite right. Apply cash − qp − c with q = −100. | correct | q = -100: 20,000 + 4,000 - 2 = 23,998; equity 19,998 |
| l4-accounting | quiz[2].explain.text | With $q = -100$: cash becomes 20,000 + 4,000 − 2 = 23,998 and shares −100. Equity at £40 is 23,998 − 4,000 ... | correct | q = -100: 20,000 + 4,000 - 2 = 23,998; equity 19,998 |
| l4-accounting | quiz[3].prose | An account is short 120 shares. On a day with no trade the close moves from £36.75 to £37.10. | correct | recomputed (script section A) |
| l4-accounting | quiz[3].widget.answer | -42 | correct | recomputed (script section A) |
| l4-accounting | quiz[3].widget.accept | −£42: −120 × (+0.35). | correct | recomputed (script section A) |
| l4-accounting | quiz[3].widget.wrong[0].value | 42 | correct | recomputed (script section A) |
| l4-accounting | quiz[3].feedback.generic | Not quite right. Multiply the shares held by the change in price. | correct | recomputed (script section A) |
| l4-accounting | quiz[3].feedback.byKey.sign | A short loses when the price rises: −120 × 0.35 is −42. | correct | recomputed (script section A) |
| l4-accounting | quiz[3].explain.text | With no trade, cash is fixed and only the shares are re-marked. −120 × (37.10 − 36.75) = −£42. | correct | recomputed (script section A) |
| l4-accounting | screens[6].widget.tests | 7 hidden tests: the model solution passes, the starter fails | correct | grade-all --code (page grader under Pyodide); mutants in script section D |
| l5-next-open | objectives[0] | Fill orders at a price the strategy could really have got. | correct | lesson header |
| l5-next-open | objectives[1] | Explain why a same-bar fill turns a weak edge into a Sharpe of 20. | correct | lesson header |
| l5-next-open | screens[0].prose | A rule on `make_bars()`, the course's five years of seeded bars. Each day it holds +1 unit if today's log r... | correct | sign(r) r = /r/; Sharpe 20.38 same bar, 0.82 lagged, £221 (engine run on make_bars() (script section B); day 0 return 0 kept in the sample); Chan, Quantitative Trading, ch. 3 (look-ahead bias); holds on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l5-next-open | screens[0].widget.options[0].text | It earns day $t$'s move with a position chosen from day $t$'s close. | correct | sign(r) r = /r/; Sharpe 20.38 same bar, 0.82 lagged, £221 (engine run on make_bars() (script section B); day 0 return 0 kept in the sample); Chan, Quantitative Trading, ch. 3 (look-ahead bias); holds on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l5-next-open | screens[0].widget.options[1].text | The planted momentum in `make_bars()` is a strong edge. | correct | sign(r) r = /r/; Sharpe 20.38 same bar, 0.82 lagged, £221 (engine run on make_bars() (script section B); day 0 return 0 kept in the sample); Chan, Quantitative Trading, ch. 3 (look-ahead bias); holds on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l5-next-open | screens[0].widget.options[1].why | You credited the planted edge. It is small: the dashed line, the same rule a bar later, has a Sharpe of 0.82. | correct | sign(r) r = /r/; Sharpe 20.38 same bar, 0.82 lagged, £221 (engine run on make_bars() (script section B); day 0 return 0 kept in the sample); Chan, Quantitative Trading, ch. 3 (look-ahead bias); holds on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l5-next-open | screens[0].widget.options[2].text | No costs are charged. | correct | sign(r) r = /r/; Sharpe 20.38 same bar, 0.82 lagged, £221 (engine run on make_bars() (script section B); day 0 return 0 kept in the sample); Chan, Quantitative Trading, ch. 3 (look-ahead bias); holds on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l5-next-open | screens[0].widget.options[2].why | You blamed the missing costs. Costs shrink an edge, but the dashed line is cost-free too and ends at £221. | correct | sign(r) r = /r/; Sharpe 20.38 same bar, 0.82 lagged, £221 (engine run on make_bars() (script section B); day 0 return 0 kept in the sample); Chan, Quantitative Trading, ch. 3 (look-ahead bias); holds on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l5-next-open | screens[0].widget.options[3].text | Five years is too short a sample to trust. | correct | sign(r) r = /r/; Sharpe 20.38 same bar, 0.82 lagged, £221 (engine run on make_bars() (script section B); day 0 return 0 kept in the sample); Chan, Quantitative Trading, ch. 3 (look-ahead bias); holds on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l5-next-open | screens[0].widget.options[3].why | You blamed the sample length. A short sample makes a Sharpe noisy, not 25 times too big. | correct | sign(r) r = /r/; Sharpe 20.38 same bar, 0.82 lagged, £221 (engine run on make_bars() (script section B); day 0 return 0 kept in the sample); Chan, Quantitative Trading, ch. 3 (look-ahead bias); holds on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l5-next-open | screens[0].hints[0].text | When is $r_t$ known? | correct | sign(r) r = /r/; Sharpe 20.38 same bar, 0.82 lagged, £221 (engine run on make_bars() (script section B); day 0 return 0 kept in the sample); Chan, Quantitative Trading, ch. 3 (look-ahead bias); holds on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l5-next-open | screens[0].hints[1].text | $r_t$ is the move from yesterday's close to today's close. | correct | sign(r) r = /r/; Sharpe 20.38 same bar, 0.82 lagged, £221 (engine run on make_bars() (script section B); day 0 return 0 kept in the sample); Chan, Quantitative Trading, ch. 3 (look-ahead bias); holds on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l5-next-open | screens[0].hints[2].text | To earn $r_t$ you must already hold the share at yesterday's close. The rule only decides at today's close. | correct | sign(r) r = /r/; Sharpe 20.38 same bar, 0.82 lagged, £221 (engine run on make_bars() (script section B); day 0 return 0 kept in the sample); Chan, Quantitative Trading, ch. 3 (look-ahead bias); holds on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l5-next-open | screens[0].feedback.generic | Not quite right. Ask when the position for day $t$ is chosen, and which move it earns. | correct | sign(r) r = /r/; Sharpe 20.38 same bar, 0.82 lagged, £221 (engine run on make_bars() (script section B); day 0 return 0 kept in the sample); Chan, Quantitative Trading, ch. 3 (look-ahead bias); holds on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l5-next-open | screens[0].explain.text | To earn $r_t$ the position must be on from yesterday's close. The rule learns the sign of $r_t$ only at tod... | correct | sign(r) r = /r/; Sharpe 20.38 same bar, 0.82 lagged, £221 (engine run on make_bars() (script section B); day 0 return 0 kept in the sample); Chan, Quantitative Trading, ch. 3 (look-ahead bias); holds on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l5-next-open | screens[1].prose | The honest rule decides at the close and trades after. A close-to-close backtest fills it at that same clos... | correct | next-open Sharpe 0.5656 (engine run on make_bars() (script section B)); mean 0.56 against 0.74 on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l5-next-open | screens[1].question | Set the share back to 0.5, as in `make_bars()`. What Sharpe does the next-open fill keep? | correct | next-open Sharpe 0.5656 (engine run on make_bars() (script section B)); mean 0.56 against 0.74 on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l5-next-open | screens[1].widget.answer | 0.57 | correct | next-open Sharpe 0.5656 (engine run on make_bars() (script section B)); mean 0.56 against 0.74 on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l5-next-open | screens[1].widget.accept | 0.57 (0.5656 to four places), against 0.82 at the signal's close. | correct | next-open Sharpe 0.5656 (engine run on make_bars() (script section B)); mean 0.56 against 0.74 on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l5-next-open | screens[1].widget.wrong[0].value | 0.82 | correct | next-open Sharpe 0.5656 (engine run on make_bars() (script section B)); mean 0.56 against 0.74 on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l5-next-open | screens[1].widget.wrong[1].value | 20.38 | correct | next-open Sharpe 0.5656 (engine run on make_bars() (script section B)); mean 0.56 against 0.74 on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l5-next-open | screens[1].hints[0].text | Read the right-hand bar with the slider at 0.5. | correct | next-open Sharpe 0.5656 (engine run on make_bars() (script section B)); mean 0.56 against 0.74 on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l5-next-open | screens[1].feedback.generic | Not quite right. Read the next-open bar, the right-hand one, at an overnight share of 0.5. | correct | next-open Sharpe 0.5656 (engine run on make_bars() (script section B)); mean 0.56 against 0.74 on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l5-next-open | screens[1].feedback.byKey.close | You read the close bar. That fill trades at the very price the signal read, which a real order cannot do. | correct | next-open Sharpe 0.5656 (engine run on make_bars() (script section B)); mean 0.56 against 0.74 on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l5-next-open | screens[1].feedback.byKey.leak | That is the same-bar rule from the last screen, not either honest fill. | correct | next-open Sharpe 0.5656 (engine run on make_bars() (script section B)); mean 0.56 against 0.74 on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l5-next-open | screens[1].explain.text | By the next open, the price has already moved part of the way to the next close. A next-open fill pays that... | correct | next-open Sharpe 0.5656 (engine run on make_bars() (script section B)); mean 0.56 against 0.74 on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l5-next-open | screens[2].prose | A fill must happen at a price that exists after the order does. Here are three days of one share. | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias): the first tradable price after the close is the next open |
| l5-next-open | screens[2].widget.answer | ["r1c1"] | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias): the first tradable price after the close is the next open; key checked against the screen |
| l5-next-open | screens[2].hints[0].text | The signal exists only once Monday's close has printed. | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias): the first tradable price after the close is the next open |
| l5-next-open | screens[2].hints[1].text | Which price is the first one after Monday's close? | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias): the first tradable price after the close is the next open |
| l5-next-open | screens[2].hints[2].text | Monday's close is gone by the time the signal exists. Tuesday's open is next. | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias): the first tradable price after the close is the next open |
| l5-next-open | screens[2].feedback.generic | Not quite right. Find the first price printed after Monday's close. | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias): the first tradable price after the close is the next open |
| l5-next-open | screens[2].feedback.byKey.r0c2 | You filled at Monday's close, the price the signal read. Once the close has printed, nobody can trade at it... | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias): the first tradable price after the close is the next open |
| l5-next-open | screens[2].feedback.byKey.r0c1 | Monday's open came before the signal. An order cannot fill before it exists. | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias): the first tradable price after the close is the next open |
| l5-next-open | screens[2].feedback.byKey.r1c2 | Tuesday's close is a whole day late. Tuesday's open comes first. | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias): the first tradable price after the close is the next open |
| l5-next-open | screens[2].feedback.byKey.r2c1 | Wednesday's open is two bars late. Tuesday's open comes first. | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias): the first tradable price after the close is the next open |
| l5-next-open | screens[2].feedback.byKey.r2c2 | Wednesday's close is two bars late. Tuesday's open comes first. | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias): the first tradable price after the close is the next open |
| l5-next-open | screens[2].explain.text | Our engine **fills at the next open**: an order decided at the close of bar $t$ trades at the open of bar $... | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias): the first tradable price after the close is the next open |
| l5-next-open | screens[3].prose | Same ticket. The signal at Monday's close of £100.40 says buy 1,000 shares. News overnight: Tuesday opens a... | correct | recomputed (script section A); mean gap after an up day +3.9 bp, against the buyer on 53% of days, 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l5-next-open | screens[3].widget.answer | 700 | correct | recomputed (script section A); mean gap after an up day +3.9 bp, against the buyer on 53% of days, 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l5-next-open | screens[3].widget.accept | £700: $1{,}000 \times (101.10 - 100.40)$. | correct | recomputed (script section A); mean gap after an up day +3.9 bp, against the buyer on 53% of days, 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l5-next-open | screens[3].widget.wrong[0].value | 500 | correct | recomputed (script section A); mean gap after an up day +3.9 bp, against the buyer on 53% of days, 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l5-next-open | screens[3].widget.wrong[1].value | 200 | correct | recomputed (script section A); mean gap after an up day +3.9 bp, against the buyer on 53% of days, 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l5-next-open | screens[3].widget.wrong[2].value | 0.7 | correct | recomputed (script section A); mean gap after an up day +3.9 bp, against the buyer on 53% of days, 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l5-next-open | screens[3].hints[0].text | Compare the two prices for the same 1,000 shares. | correct | recomputed (script section A); mean gap after an up day +3.9 bp, against the buyer on 53% of days, 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l5-next-open | screens[3].hints[1].text | The fill is at £101.10; the price the signal read was £100.40. | correct | recomputed (script section A); mean gap after an up day +3.9 bp, against the buyer on 53% of days, 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l5-next-open | screens[3].hints[2].text | $1{,}000 \times (101.10 - 100.40)$. | correct | recomputed (script section A); mean gap after an up day +3.9 bp, against the buyer on 53% of days, 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l5-next-open | screens[3].feedback.generic | Not quite right. Multiply the share count by the gap between Tuesday's open and Monday's close. | correct | recomputed (script section A); mean gap after an up day +3.9 bp, against the buyer on 53% of days, 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l5-next-open | screens[3].feedback.byKey.tue-close | You used Tuesday's close. The order fills at Tuesday's open, £101.10. | correct | recomputed (script section A); mean gap after an up day +3.9 bp, against the buyer on 53% of days, 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l5-next-open | screens[3].feedback.byKey.intraday | You measured from Tuesday's open to its close. The gap is from Monday's close to Tuesday's open. | correct | recomputed (script section A); mean gap after an up day +3.9 bp, against the buyer on 53% of days, 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l5-next-open | screens[3].feedback.byKey.per-share | That is the gap per share. The order is for 1,000 shares. | correct | recomputed (script section A); mean gap after an up day +3.9 bp, against the buyer on 53% of days, 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l5-next-open | screens[3].explain.text | The fill pays £101,100 instead of £100,400. Gaps run both ways, but this rule buys after rises. In `make_ba... | correct | recomputed (script section A); mean gap after an up day +3.9 bp, against the buyer on 53% of days, 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l5-next-open | screens[4].prose | Monday 27 May 2019 was a UK bank holiday, so the file has no bar for it. The last bar in the file is Wednes... | correct | 27 May 2019 was the UK spring bank holiday; the next row is the next bar |
| l5-next-open | screens[4].widget.answer | ["r2c1"] | correct | 27 May 2019 was the UK spring bank holiday; the next row is the next bar; key checked against the screen |
| l5-next-open | screens[4].hints[0].text | The next bar is the next row in the file, whatever its date. | correct | 27 May 2019 was the UK spring bank holiday; the next row is the next bar |
| l5-next-open | screens[4].hints[1].text | Friday's order waits over the weekend and the holiday. Wednesday's order has no row after it. | correct | 27 May 2019 was the UK spring bank holiday; the next row is the next bar |
| l5-next-open | screens[4].hints[2].text | Friday's order fills at Tuesday's open. Wednesday's order never fills. | correct | 27 May 2019 was the UK spring bank holiday; the next row is the next bar |
| l5-next-open | screens[4].feedback.generic | Not quite right. Each order fills at the open of the next row, if there is one. | correct | 27 May 2019 was the UK spring bank holiday; the next row is the next bar |
| l5-next-open | screens[4].feedback.byKey.r3c2 | You filled the last order at its own close. There is no bar after Wednesday, so that order never fills. | correct | 27 May 2019 was the UK spring bank holiday; the next row is the next bar |
| l5-next-open | screens[4].feedback.byKey.r3c1 | Wednesday's open came before Wednesday's order. That order has no next bar, so it never fills. | correct | 27 May 2019 was the UK spring bank holiday; the next row is the next bar |
| l5-next-open | screens[4].feedback.byKey.r1c2 | You filled Friday's order at Friday's close, the price its signal read. It waits for the next bar. | correct | 27 May 2019 was the UK spring bank holiday; the next row is the next bar |
| l5-next-open | screens[4].feedback.byKey.r2c2 | Tuesday's close is a bar late. Friday's order fills at Tuesday's open. | correct | 27 May 2019 was the UK spring bank holiday; the next row is the next bar |
| l5-next-open | screens[4].explain.text | The next bar is the next row, so Friday's order waits four days and takes Tuesday's gap. The last row's ord... | correct | 27 May 2019 was the UK spring bank holiday; the next row is the next bar |
| l5-next-open | screens[5].prose | Now in code. `orders` is a Series of share quantities on the bars' dates, decided at each close. Each non-z... | correct | mutants through the page grader (script section D) |
| l5-next-open | screens[5].widget.how | Check runs 8 hidden tests: a hand frame (`hand_bars()` is already defined), no orders, an order on the last... | correct | mutants through the page grader (script section D) |
| l5-next-open | screens[5].hints[0].text | Drop the last order first: it has no next bar. | correct | mutants through the page grader (script section D) |
| l5-next-open | screens[5].hints[1].text | `np.flatnonzero(o != 0)` gives the rows with an order; add 1 for the fill rows. | correct | mutants through the page grader (script section D) |
| l5-next-open | screens[5].hints[2].text | `t = np.flatnonzero(np.asarray(orders)[:-1] != 0) + 1`, then a Series of `bars['open'].to_numpy()[t]` on `b... | correct | mutants through the page grader (script section D) |
| l5-next-open | screens[5].feedback.generic | Not quite right. Check that each fill sits on the row after its order, and that the last order is dropped. | correct | mutants through the page grader (script section D) |
| l5-next-open | screens[5].feedback.byKey.test-1 | Your prices differ on the hand frame. Each should be the open of the row after the order: 101.0, 102.0, 101.5. | correct | mutants through the page grader (script section D) |
| l5-next-open | screens[5].feedback.byKey.test-2 | Your dates differ. Index each fill by the day it happens, the row after the order. | correct | mutants through the page grader (script section D) |
| l5-next-open | screens[5].feedback.byKey.test-4 | An order on the last row produced a fill. There is no next bar, so drop it. | wrong | mutants through the page grader (script section D): a fill for the last row first fails test 1, whose orders end with one |
| l5-next-open | screens[5].explain.text | The `+ 1` is the whole lesson in one character. Dropping the last order before searching keeps `t + 1` insi... | correct | mutants through the page grader (script section D) |
| l5-next-open | screens[6].prose | Now the engine. It turns targets into orders with your level 1 `orders_from_targets`, fills them with `fill... | correct | mutants through the page grader (script section D); hand frame rows recomputed by grade-all |
| l5-next-open | screens[6].widget.how | Check runs 8 hidden tests on `hand_bars()` and `make_bars(60)`: every row of shares, cash and equity (round... | correct | mutants through the page grader (script section D); hand frame rows recomputed by grade-all |
| l5-next-open | screens[6].hints[0].text | On each date, fill first, then mark at the close. | correct | mutants through the page grader (script section D); hand frame rows recomputed by grade-all |
| l5-next-open | screens[6].hints[1].text | The order that fills today is yesterday's: `orders.iloc[t - 1]`, at `fills[date]`. | correct | mutants through the page grader (script section D); hand frame rows recomputed by grade-all |
| l5-next-open | screens[6].hints[2].text | `if date in fills.index:` take `qty = int(orders.iloc[t - 1])`, `price = fills[date]`, the cost, then `pf.f... | correct | mutants through the page grader (script section D); hand frame rows recomputed by grade-all |
| l5-next-open | screens[6].feedback.generic | Not quite right. Read the first failing test: it names the row that went wrong. | correct | mutants through the page grader (script section D); hand frame rows recomputed by grade-all |
| l5-next-open | screens[6].feedback.byKey.test-1 | Your rows differ on the hand frame. Fill the order of row $t-1$ at row $t$'s open, then mark at row $t$'s c... | correct | mutants through the page grader (script section D); hand frame rows recomputed by grade-all |
| l5-next-open | screens[6].feedback.byKey.test-3 | With no trades, equity should stay at `cash0` on every row. | misleading | mutants through the page grader (script section D): no mistake found that leaves the hand frame right and moves a no-trade equity; the line is never shown |
| l5-next-open | screens[6].feedback.byKey.test-4 | Your cash ignores the cost function. Pass `costs(qty, price)` as the fill's cost. | correct | mutants through the page grader (script section D); hand frame rows recomputed by grade-all |
| l5-next-open | screens[6].feedback.byKey.test-5 | The spy saw a fill at the wrong price. Each fill must be at the open of the row after its order. | wrong | mutants through the page grader (script section D): a fill at a wrong price first fails test 1; test 5 is reached by moving cash without pf.fill, which the line does not describe |
| l5-next-open | screens[6].feedback.byKey.test-8 | The spy saw a fill at the wrong price on `make_bars(60)`. Use `fills[date]`, the next open. | wrong | mutants through the page grader (script section D): a wrong price first fails test 1 |
| l5-next-open | screens[6].explain.text | Filling before marking matters: the shares bought at Wednesday's open earn Wednesday's open-to-close move. ... | correct | mutants through the page grader (script section D); hand frame rows recomputed by grade-all |
| l5-next-open | screens[7].prose | A colleague's vectorised backtest has `r`, the daily close-to-close log returns, and `signal`, the sign of ... | correct | signal * r pairs a position with its own return (Chan, Quantitative Trading, ch. 3 (look-ahead bias)); 20.38 and 0.82 (engine run on make_bars() (script section B)) |
| l5-next-open | screens[7].widget.options[0].text | It jumps from 0.82 to 20.38: every position earns the return it was computed from. | correct | signal * r pairs a position with its own return (Chan, Quantitative Trading, ch. 3 (look-ahead bias)); 20.38 and 0.82 (engine run on make_bars() (script section B)) |
| l5-next-open | screens[7].widget.options[1].text | It moves a little, from 0.82 to about 0.9. | correct | signal * r pairs a position with its own return (Chan, Quantitative Trading, ch. 3 (look-ahead bias)); 20.38 and 0.82 (engine run on make_bars() (script section B)) |
| l5-next-open | screens[7].widget.options[1].why | You treated one bar as a small timing error. Without the shift each position meets its own return, which is... | correct | signal * r pairs a position with its own return (Chan, Quantitative Trading, ch. 3 (look-ahead bias)); 20.38 and 0.82 (engine run on make_bars() (script section B)) |
| l5-next-open | screens[7].widget.options[2].text | Nothing much: the shift only changes the first row. | correct | signal * r pairs a position with its own return (Chan, Quantitative Trading, ch. 3 (look-ahead bias)); 20.38 and 0.82 (engine run on make_bars() (script section B)) |
| l5-next-open | screens[7].widget.options[2].why | You read `shift(1)` as dropping a row. It moves every position a day later, so each one earns the next day'... | correct | signal * r pairs a position with its own return (Chan, Quantitative Trading, ch. 3 (look-ahead bias)); 20.38 and 0.82 (engine run on make_bars() (script section B)) |
| l5-next-open | screens[7].widget.options[3].text | It falls, because trades happen a day early. | correct | signal * r pairs a position with its own return (Chan, Quantitative Trading, ch. 3 (look-ahead bias)); 20.38 and 0.82 (engine run on make_bars() (script section B)) |
| l5-next-open | screens[7].widget.options[3].why | You expected trading early to hurt. Trading before the move you predicted is exactly what makes the curve t... | correct | signal * r pairs a position with its own return (Chan, Quantitative Trading, ch. 3 (look-ahead bias)); 20.38 and 0.82 (engine run on make_bars() (script section B)) |
| l5-next-open | screens[7].hints[0].text | What is `signal * r` on a day when $r_t < 0$? | correct | signal * r pairs a position with its own return (Chan, Quantitative Trading, ch. 3 (look-ahead bias)); 20.38 and 0.82 (engine run on make_bars() (script section B)) |
| l5-next-open | screens[7].hints[1].text | `signal` is the sign of $r_t$, so the product is $\operatorname{sign}(r_t)\,r_t$. | correct | signal * r pairs a position with its own return (Chan, Quantitative Trading, ch. 3 (look-ahead bias)); 20.38 and 0.82 (engine run on make_bars() (script section B)) |
| l5-next-open | screens[7].hints[2].text | $\operatorname{sign}(r_t)\,r_t = /r_t/$, a gain every day. That is the 20.38 from the first screen. | correct | signal * r pairs a position with its own return (Chan, Quantitative Trading, ch. 3 (look-ahead bias)); 20.38 and 0.82 (engine run on make_bars() (script section B)) |
| l5-next-open | screens[7].feedback.generic | Not quite right. Work out `signal * r` on a down day. | correct | signal * r pairs a position with its own return (Chan, Quantitative Trading, ch. 3 (look-ahead bias)); 20.38 and 0.82 (engine run on make_bars() (script section B)) |
| l5-next-open | screens[7].feedback.byKey.small | You treated the missing shift as a one-bar timing slip. It pairs every position with its own return: a win ... | correct | signal * r pairs a position with its own return (Chan, Quantitative Trading, ch. 3 (look-ahead bias)); 20.38 and 0.82 (engine run on make_bars() (script section B)) |
| l5-next-open | screens[7].feedback.byKey.first-row | You read `shift(1)` as dropping one row. It moves every position, so each meets the next day's return. | correct | signal * r pairs a position with its own return (Chan, Quantitative Trading, ch. 3 (look-ahead bias)); 20.38 and 0.82 (engine run on make_bars() (script section B)) |
| l5-next-open | screens[7].feedback.byKey.lower | You expected trading a day early to hurt. Trading before the move you predicted is what makes it too good. | correct | signal * r pairs a position with its own return (Chan, Quantitative Trading, ch. 3 (look-ahead bias)); 20.38 and 0.82 (engine run on make_bars() (script section B)) |
| l5-next-open | screens[7].explain.text | `signal * r` is $/r_t/$, a win on every day: the 20.38 from the first screen. With `.shift(1)` each day ear... | correct | signal * r pairs a position with its own return (Chan, Quantitative Trading, ch. 3 (look-ahead bias)); 20.38 and 0.82 (engine run on make_bars() (script section B)) |
| l5-next-open | screens[8].prose | Everything on this lesson's tickets follows one rule. With $C_t$ the close and $O_{t+1}$ the next open: $$q... | correct | any field of bar t is final at the close of t |
| l5-next-open | screens[8].widget.options[0].text | At the open of day $t + 1$. | correct | any field of bar t is final at the close of t |
| l5-next-open | screens[8].widget.options[1].text | At the high of day $t$. | correct | any field of bar t is final at the close of t |
| l5-next-open | screens[8].widget.options[1].why | You filled at the price the signal read. The high is known only once the day is over, so no order could tra... | correct | any field of bar t is final at the close of t |
| l5-next-open | screens[8].widget.options[2].text | At the close of day $t$. | correct | any field of bar t is final at the close of t |
| l5-next-open | screens[8].widget.options[2].why | You filled on the bar the signal read. The high is not final until the close has printed, so the order come... | correct | any field of bar t is final at the close of t |
| l5-next-open | screens[8].feedback.generic | Not quite right. Ask when the high of day $t$ is known for certain. | correct | any field of bar t is final at the close of t |
| l5-next-open | screens[8].explain.text | A day's high is final only when the day ends. Any field of bar $t$ is known at the close of $t$, so the ord... | correct | any field of bar t is final at the close of t |
| l5-next-open | screens[9].prose | On a desk, a daily strategy's orders go in overnight as **market-on-open** orders. They join the opening au... | correct | Harris, Trading and Exchanges, ch. 4 to 6 (orders, spread, auctions): market-on-open orders fill at the single auction price; LSE opening auction 07:50 to 08:00 |
| l5-next-open | screens[9].widget.options[0].text | It is sent after the close, and the auction gives it one real price. | correct | Harris, Trading and Exchanges, ch. 4 to 6 (orders, spread, auctions): market-on-open orders fill at the single auction price; LSE opening auction 07:50 to 08:00 |
| l5-next-open | screens[9].widget.options[1].text | The open is usually a better price than the close. | correct | Harris, Trading and Exchanges, ch. 4 to 6 (orders, spread, auctions): market-on-open orders fill at the single auction price; LSE opening auction 07:50 to 08:00 |
| l5-next-open | screens[9].widget.options[1].why | You assumed the open favours the trader. Gaps run both ways, and for this rule they often run against it. | correct | Harris, Trading and Exchanges, ch. 4 to 6 (orders, spread, auctions): market-on-open orders fill at the single auction price; LSE opening auction 07:50 to 08:00 |
| l5-next-open | screens[9].widget.options[2].text | Auction fills carry no costs, so the backtest can skip them. | correct | Harris, Trading and Exchanges, ch. 4 to 6 (orders, spread, auctions): market-on-open orders fill at the single auction price; LSE opening auction 07:50 to 08:00 |
| l5-next-open | screens[9].widget.options[2].why | You treated the auction as free. Commission and impact still apply; l6 and l7 charge them. | correct | Harris, Trading and Exchanges, ch. 4 to 6 (orders, spread, auctions): market-on-open orders fill at the single auction price; LSE opening auction 07:50 to 08:00 |
| l5-next-open | screens[9].widget.options[3].text | It is the same price the signal read. | correct | Harris, Trading and Exchanges, ch. 4 to 6 (orders, spread, auctions): market-on-open orders fill at the single auction price; LSE opening auction 07:50 to 08:00 |
| l5-next-open | screens[9].widget.options[3].why | You mixed up the two prices. The signal read Monday's close; the fill is Tuesday's auction. | correct | Harris, Trading and Exchanges, ch. 4 to 6 (orders, spread, auctions): market-on-open orders fill at the single auction price; LSE opening auction 07:50 to 08:00 |
| l5-next-open | screens[9].hints[0].text | When can the order be sent, and what happens at 08:00? | correct | Harris, Trading and Exchanges, ch. 4 to 6 (orders, spread, auctions): market-on-open orders fill at the single auction price; LSE opening auction 07:50 to 08:00 |
| l5-next-open | screens[9].hints[1].text | The signal exists after Monday's close; the auction is the first chance to trade after that. | correct | Harris, Trading and Exchanges, ch. 4 to 6 (orders, spread, auctions): market-on-open orders fill at the single auction price; LSE opening auction 07:50 to 08:00 |
| l5-next-open | screens[9].hints[2].text | The order exists in time, and the auction sets one real price for every order in it. | correct | Harris, Trading and Exchanges, ch. 4 to 6 (orders, spread, auctions): market-on-open orders fill at the single auction price; LSE opening auction 07:50 to 08:00 |
| l5-next-open | screens[9].feedback.generic | Not quite right. Ask whether the order could exist before the auction, and what the auction offers. | correct | Harris, Trading and Exchanges, ch. 4 to 6 (orders, spread, auctions): market-on-open orders fill at the single auction price; LSE opening auction 07:50 to 08:00 |
| l5-next-open | screens[9].explain.text | The order is placed after the close it reads and before the auction it fills in. The auction sets one price... | correct | Harris, Trading and Exchanges, ch. 4 to 6 (orders, spread, auctions): market-on-open orders fill at the single auction price; LSE opening auction 07:50 to 08:00 |
| l5-next-open | summary.ideas[0] | An order decided at the close of bar $t$ can first trade at the open of bar $t+1$; the engine fills it there. | correct | restates screens 0 to 5 |
| l5-next-open | summary.ideas[1] | Filling on the same bar is a leak: on `make_bars()` it turns a Sharpe of 0.82 into 20.38. One bar of lag is... | correct | restates screens 0 to 5 |
| l5-next-open | summary.ideas[2] | The next open gives up the overnight part of the next move, so an honest Sharpe falls again, to 0.57 here; ... | correct | restates screens 0 to 5 |
| l5-next-open | summary.formula.name | Next-open fill | correct | restates screens 0 to 5 |
| l5-next-open | summary.formula.tex | q_t = \text{target}_t - \text{target}_{t-1}, \qquad \text{fill}_t = O_{t+1} | correct | restates screens 0 to 5 |
| l5-next-open | summary.formula.note | The last row's order never fills. | correct | restates screens 0 to 5 |
| l5-next-open | summary.trap | `pnl = signal * r` without `.shift(1)`: each position earns the return it was computed from. | correct | restates screens 0 to 5 |
| l5-next-open | quiz[0].prose | A signal is computed at the close of Friday 26 August 2022. The next bar in the file is Tuesday 30 August, ... | correct | 29 August 2022 was the UK summer bank holiday |
| l5-next-open | quiz[0].widget.options[0].text | At Tuesday's open | correct | 29 August 2022 was the UK summer bank holiday |
| l5-next-open | quiz[0].widget.options[1].text | At Friday's close | correct | 29 August 2022 was the UK summer bank holiday |
| l5-next-open | quiz[0].widget.options[1].why | You filled at the close the signal read. The order exists only after it. | correct | 29 August 2022 was the UK summer bank holiday |
| l5-next-open | quiz[0].widget.options[2].text | At Monday's open | correct | 29 August 2022 was the UK summer bank holiday |
| l5-next-open | quiz[0].widget.options[2].why | You assumed a bar on every weekday. The holiday has no bar, so the next one is Tuesday. | correct | 29 August 2022 was the UK summer bank holiday |
| l5-next-open | quiz[0].feedback.generic | Not quite right. Find the next row in the file. | correct | 29 August 2022 was the UK summer bank holiday |
| l5-next-open | quiz[0].explain.text | There is no bar on the holiday, so the next row is Tuesday. The order waits and takes Tuesday's opening pri... | correct | 29 August 2022 was the UK summer bank holiday |
| l5-next-open | quiz[1].prose | At Thursday's close of £50.00 a rule decides to sell 2,000 shares. Friday opens at £49.60. | correct | recomputed (script section A) |
| l5-next-open | quiz[1].widget.answer | 99200 | correct | recomputed (script section A) |
| l5-next-open | quiz[1].widget.accept | £99,200: $2{,}000 \times 49.60$. | correct | recomputed (script section A) |
| l5-next-open | quiz[1].widget.wrong[0].value | 100000 | correct | recomputed (script section A) |
| l5-next-open | quiz[1].feedback.generic | Not quite right. Multiply the shares by the price the order fills at. | correct | recomputed (script section A) |
| l5-next-open | quiz[1].feedback.byKey.close | You sold at Thursday's close, the price the signal read. The fill is at Friday's open. | correct | recomputed (script section A) |
| l5-next-open | quiz[1].explain.text | The order fills at £49.60, the next open. The overnight fall of 40p costs £800 against a same-close fill. | correct | recomputed (script section A) |
| l5-next-open | quiz[2].prose | `r` holds daily close-to-close returns and `signal` is decided at each close. | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias) |
| l5-next-open | quiz[2].widget.options[0].text | `signal.shift(1) * r` | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias) |
| l5-next-open | quiz[2].widget.options[1].text | `signal * r` | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias) |
| l5-next-open | quiz[2].widget.options[1].why | You paired each signal with the return it was computed from. That is the same-bar leak. | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias) |
| l5-next-open | quiz[2].widget.options[2].text | `signal.shift(-1) * r` | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias) |
| l5-next-open | quiz[2].widget.options[2].why | You shifted the wrong way. `shift(-1)` pairs today's return with tomorrow's signal, which is not known unti... | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias) |
| l5-next-open | quiz[2].feedback.generic | Not quite right. A signal from day $t$ may earn only returns after day $t$. | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias) |
| l5-next-open | quiz[2].explain.text | `shift(1)` moves each signal to the next row, so it meets the return of the day after it was made. Our engi... | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias) |
| l5-next-open | quiz[3].prose | Over a 250-row file, a rule makes 40 non-zero orders. One of them is on the last row. | correct | recomputed (script section A) |
| l5-next-open | quiz[3].widget.answer | 39 | correct | recomputed (script section A) |
| l5-next-open | quiz[3].widget.accept | 39: the last row's order has no next bar. | correct | recomputed (script section A) |
| l5-next-open | quiz[3].widget.wrong[0].value | 40 | correct | recomputed (script section A) |
| l5-next-open | quiz[3].feedback.generic | Not quite right. Which order has no next bar? | correct | recomputed (script section A) |
| l5-next-open | quiz[3].feedback.byKey.all | You filled the last row's order. There is no bar after it, so it never fills. | correct | recomputed (script section A) |
| l5-next-open | quiz[3].explain.text | Every order fills on the row after it, except the one on the last row. There is no price to fill it at, so ... | correct | recomputed (script section A) |
| l5-next-open | screens[5].widget.tests | 8 hidden tests: the model solution passes, the starter fails | correct | grade-all --code (page grader under Pyodide); mutants in script section D |
| l5-next-open | screens[6].widget.tests | 8 hidden tests: the model solution passes, the starter fails | correct | grade-all --code (page grader under Pyodide); mutants in script section D |
| l6-commissions-and-spread | objectives[0] | Charge commissions and half the bid-ask spread on every trade. | correct | lesson header |
| l6-commissions-and-spread | objectives[1] | Report net Sharpe at several costs and judge a signal against twice its expected cost. | correct | lesson header |
| l6-commissions-and-spread | screens[0].prose | The engine from l5 filled every order at the open, as if shares were free to trade. Here is a real book for... | correct | Harris, Trading and Exchanges, ch. 4 to 6 (orders, spread, auctions): a market buy pays the ask, half a spread over the mid; recomputed (script section A) |
| l6-commissions-and-spread | screens[0].question | How much more than the mid do the 500 shares cost in total, in £? | correct | Harris, Trading and Exchanges, ch. 4 to 6 (orders, spread, auctions): a market buy pays the ask, half a spread over the mid; recomputed (script section A) |
| l6-commissions-and-spread | screens[0].widget.answer | 10 | correct | Harris, Trading and Exchanges, ch. 4 to 6 (orders, spread, auctions): a market buy pays the ask, half a spread over the mid; recomputed (script section A) |
| l6-commissions-and-spread | screens[0].widget.accept | £10.00: $500 \times (100.02 - 100.00)$. | correct | Harris, Trading and Exchanges, ch. 4 to 6 (orders, spread, auctions): a market buy pays the ask, half a spread over the mid; recomputed (script section A) |
| l6-commissions-and-spread | screens[0].widget.wrong[0].value | 20 | correct | Harris, Trading and Exchanges, ch. 4 to 6 (orders, spread, auctions): a market buy pays the ask, half a spread over the mid; recomputed (script section A) |
| l6-commissions-and-spread | screens[0].widget.wrong[1].value | 0.02 | correct | Harris, Trading and Exchanges, ch. 4 to 6 (orders, spread, auctions): a market buy pays the ask, half a spread over the mid; recomputed (script section A) |
| l6-commissions-and-spread | screens[0].widget.wrong[2].value | 50010 | correct | Harris, Trading and Exchanges, ch. 4 to 6 (orders, spread, auctions): a market buy pays the ask, half a spread over the mid; recomputed (script section A) |
| l6-commissions-and-spread | screens[0].hints[0].text | A market buy takes the best ask. | correct | Harris, Trading and Exchanges, ch. 4 to 6 (orders, spread, auctions): a market buy pays the ask, half a spread over the mid; recomputed (script section A) |
| l6-commissions-and-spread | screens[0].hints[1].text | The best ask is £100.02, with 700 shares: enough for the whole order. | correct | Harris, Trading and Exchanges, ch. 4 to 6 (orders, spread, auctions): a market buy pays the ask, half a spread over the mid; recomputed (script section A) |
| l6-commissions-and-spread | screens[0].hints[2].text | Each share pays 2p over the mid: $500 \times £0.02$. | correct | Harris, Trading and Exchanges, ch. 4 to 6 (orders, spread, auctions): a market buy pays the ask, half a spread over the mid; recomputed (script section A) |
| l6-commissions-and-spread | screens[0].feedback.generic | Not quite right. Compare the price paid with the mid, then multiply by the shares. | correct | Harris, Trading and Exchanges, ch. 4 to 6 (orders, spread, auctions): a market buy pays the ask, half a spread over the mid; recomputed (script section A) |
| l6-commissions-and-spread | screens[0].feedback.byKey.full | You charged the whole spread, 4p. A buy pays only from the mid up to the ask. | correct | Harris, Trading and Exchanges, ch. 4 to 6 (orders, spread, auctions): a market buy pays the ask, half a spread over the mid; recomputed (script section A) |
| l6-commissions-and-spread | screens[0].feedback.byKey.per-share | That is the cost per share. The order is for 500 shares. | correct | Harris, Trading and Exchanges, ch. 4 to 6 (orders, spread, auctions): a market buy pays the ask, half a spread over the mid; recomputed (script section A) |
| l6-commissions-and-spread | screens[0].feedback.byKey.total | That is the whole bill. The question asks for the part above the mid. | correct | Harris, Trading and Exchanges, ch. 4 to 6 (orders, spread, auctions): a market buy pays the ask, half a spread over the mid; recomputed (script section A) |
| l6-commissions-and-spread | screens[0].explain.text | The order fills at £100.02, two pence above the mid. That is £10.00 on 500 shares, before any commission. S... | correct | Harris, Trading and Exchanges, ch. 4 to 6 (orders, spread, auctions): a market buy pays the ask, half a spread over the mid; recomputed (script section A) |
| l6-commissions-and-spread | screens[1].prose | The lookback-1 rule from l5, on `make_bars()` with 10,000 shares, made £495,327 gross. It traded £1.37bn of... | correct | gross £495,327, traded £1.3686bn, commission £61,150, 434,177 / 136,858 = 3.17 bp (engine run on make_bars() (script section B)) |
| l6-commissions-and-spread | screens[1].widget.answer | 3.17 | correct | gross £495,327, traded £1.3686bn, commission £61,150, 434,177 / 136,858 = 3.17 bp (engine run on make_bars() (script section B)) |
| l6-commissions-and-spread | screens[1].widget.accept | 3.17 bp: $434{,}177 / 136{,}858 = 3.17$. | correct | gross £495,327, traded £1.3686bn, commission £61,150, 434,177 / 136,858 = 3.17 bp (engine run on make_bars() (script section B)) |
| l6-commissions-and-spread | screens[1].widget.wrong[0].value | 3.62 | correct | gross £495,327, traded £1.3686bn, commission £61,150, 434,177 / 136,858 = 3.17 bp (engine run on make_bars() (script section B)) |
| l6-commissions-and-spread | screens[1].hints[0].text | Drag the dot until the caption's net P&L reaches zero. | correct | gross £495,327, traded £1.3686bn, commission £61,150, 434,177 / 136,858 = 3.17 bp (engine run on make_bars() (script section B)) |
| l6-commissions-and-spread | screens[1].feedback.generic | Not quite right. Find where the line crosses zero. | correct | gross £495,327, traded £1.3686bn, commission £61,150, 434,177 / 136,858 = 3.17 bp (engine run on make_bars() (script section B)) |
| l6-commissions-and-spread | screens[1].feedback.byKey.no-comm | You left the commission out: £495,327 over £136,858 a bp is 3.62. The £61,150 commission comes off first. | correct | gross £495,327, traded £1.3686bn, commission £61,150, 434,177 / 136,858 = 3.17 bp (engine run on make_bars() (script section B)) |
| l6-commissions-and-spread | screens[1].explain.text | Net P&L is a straight line: £434,177 after commission, less £136,858 for each bp. It crosses zero at 3.17 b... | correct | gross £495,327, traded £1.3686bn, commission £61,150, 434,177 / 136,858 = 3.17 bp (engine run on make_bars() (script section B)) |
| l6-commissions-and-spread | screens[2].prose | Our engine charges two things on every fill. A **commission** of £0.005 a share, at least £1, as a stand-in... | correct | recomputed (script section A) |
| l6-commissions-and-spread | screens[2].widget.rows[0][1].answer | 2.5 | correct | recomputed (script section A) |
| l6-commissions-and-spread | screens[2].widget.rows[1][1].answer | 10 | correct | recomputed (script section A) |
| l6-commissions-and-spread | screens[2].widget.rows[2][1].answer | 12.5 | correct | recomputed (script section A) |
| l6-commissions-and-spread | screens[2].hints[0].text | Commission is per share; the spread charge is a share of the traded value. | correct | recomputed (script section A) |
| l6-commissions-and-spread | screens[2].hints[1].text | The traded value is $500 \times £100 = £50{,}000$; 2 bp of it is $£50{,}000 \times 0.0002$. | correct | recomputed (script section A) |
| l6-commissions-and-spread | screens[2].hints[2].text | Commission $500 \times 0.005 = £2.50$, spread $£10.00$, total $£12.50$. | correct | recomputed (script section A) |
| l6-commissions-and-spread | screens[2].feedback.generic | Not quite right. Commission is £0.005 a share; the half spread is 2 bp of £50,000. | correct | recomputed (script section A) |
| l6-commissions-and-spread | screens[2].explain.text | The spread charge is the £10.00 you met on the first screen, now written as 2 bp of £50,000. The commission... | correct | recomputed (script section A) |
| l6-commissions-and-spread | screens[3].prose | Same share, same tariff. Now the order is to buy 100 shares at £100.00. | correct | recomputed (script section A) |
| l6-commissions-and-spread | screens[3].widget.answer | 3 | correct | recomputed (script section A) |
| l6-commissions-and-spread | screens[3].widget.accept | £3.00: commission $\max(0.50, 1) = £1.00$ plus spread $£2.00$. | correct | recomputed (script section A) |
| l6-commissions-and-spread | screens[3].widget.wrong[0].value | 2.5 | correct | recomputed (script section A) |
| l6-commissions-and-spread | screens[3].widget.wrong[1].value | 1 | correct | recomputed (script section A) |
| l6-commissions-and-spread | screens[3].hints[0].text | Work out the commission before the minimum, then apply it. | correct | recomputed (script section A) |
| l6-commissions-and-spread | screens[3].hints[1].text | $100 \times £0.005 = £0.50$, below the £1 minimum. | correct | recomputed (script section A) |
| l6-commissions-and-spread | screens[3].hints[2].text | Commission £1.00, spread $£10{,}000 \times 0.0002 = £2.00$. | correct | recomputed (script section A) |
| l6-commissions-and-spread | screens[3].feedback.generic | Not quite right. Apply the £1 minimum to the commission, then add the spread. | correct | recomputed (script section A) |
| l6-commissions-and-spread | screens[3].feedback.byKey.no-min | You charged £0.50 commission. The tariff has a £1 minimum. | correct | recomputed (script section A) |
| l6-commissions-and-spread | screens[3].feedback.byKey.min-only | You charged the commission only. The spread is 2 bp of £10,000, another £2. | correct | recomputed (script section A) |
| l6-commissions-and-spread | screens[3].explain.text | £0.50 of commission is below the £1 floor, so the floor applies. The spread still costs 2 bp of £10,000. On... | correct | recomputed (script section A) |
| l6-commissions-and-spread | screens[4].prose | The engine calls the cost function on every order it fills, buys and sells alike. | correct | /q/ in both terms; 300 x 0.005 + 30,000 x 0.0002 = 7.50; 5 + 10 = 15 |
| l6-commissions-and-spread | screens[4].widget.options[0].text | Sell 300 at £100.00: £1.50 + £6.00 = £7.50 | correct | /q/ in both terms; 300 x 0.005 + 30,000 x 0.0002 = 7.50; 5 + 10 = 15 |
| l6-commissions-and-spread | screens[4].widget.options[1].text | Buy 1,000 at £50.00: £5.00 + £10.00 = £15.00 | correct | /q/ in both terms; 300 x 0.005 + 30,000 x 0.0002 = 7.50; 5 + 10 = 15 |
| l6-commissions-and-spread | screens[4].widget.options[2].text | An order of 0 shares: £1.00, the minimum | correct | /q/ in both terms; 300 x 0.005 + 30,000 x 0.0002 = 7.50; 5 + 10 = 15 |
| l6-commissions-and-spread | screens[4].widget.options[2].why | You applied the minimum to an order that never trades. No trade means no ticket and no cost. | correct | /q/ in both terms; 300 x 0.005 + 30,000 x 0.0002 = 7.50; 5 + 10 = 15 |
| l6-commissions-and-spread | screens[4].widget.options[3].text | Sell 300 at £100.00: £0, since a sale brings cash in | correct | /q/ in both terms; 300 x 0.005 + 30,000 x 0.0002 = 7.50; 5 + 10 = 15 |
| l6-commissions-and-spread | screens[4].widget.options[3].why | You let sales off. A seller hits the bid, half a spread below the mid, and pays commission too. | correct | /q/ in both terms; 300 x 0.005 + 30,000 x 0.0002 = 7.50; 5 + 10 = 15 |
| l6-commissions-and-spread | screens[4].hints[0].text | Every trade pays commission and half the spread; a non-trade pays nothing. | correct | /q/ in both terms; 300 x 0.005 + 30,000 x 0.0002 = 7.50; 5 + 10 = 15 |
| l6-commissions-and-spread | screens[4].hints[1].text | A sale costs exactly what a buy of the same size costs. | correct | /q/ in both terms; 300 x 0.005 + 30,000 x 0.0002 = 7.50; 5 + 10 = 15 |
| l6-commissions-and-spread | screens[4].hints[2].text | Check the two sums: $300 \times 0.005 + 300 \times 100 \times 0.0002$, and $1{,}000 \times 0.005 + 50{,}000... | correct | /q/ in both terms; 300 x 0.005 + 30,000 x 0.0002 = 7.50; 5 + 10 = 15 |
| l6-commissions-and-spread | screens[4].feedback.generic | Not quite right. Charge every trade by its size, whichever way it goes, and nothing for no trade. | correct | /q/ in both terms; 300 x 0.005 + 30,000 x 0.0002 = 7.50; 5 + 10 = 15 |
| l6-commissions-and-spread | screens[4].feedback.byKey.zero | You charged the minimum on a zero order. Nothing trades, so nothing is charged. | correct | /q/ in both terms; 300 x 0.005 + 30,000 x 0.0002 = 7.50; 5 + 10 = 15 |
| l6-commissions-and-spread | screens[4].feedback.byKey.free-sell | You let a sale off. It crosses half the spread and pays commission like a buy. | correct | /q/ in both terms; 300 x 0.005 + 30,000 x 0.0002 = 7.50; 5 + 10 = 15 |
| l6-commissions-and-spread | screens[4].explain.text | The model uses $/q/$, so direction does not matter. A zero order is the edge case: the target did not chang... | correct | /q/ in both terms; 300 x 0.005 + 30,000 x 0.0002 = 7.50; 5 + 10 = 15 |
| l6-commissions-and-spread | screens[5].prose | You buy 500 shares at £100.00 and later sell all 500 at £100.00; the mid did not move. Same tariff, half sp... | correct | two fills of £12.50; the round trip pays the full spread once |
| l6-commissions-and-spread | screens[5].widget.options[0].text | £25.00 | correct | two fills of £12.50; the round trip pays the full spread once |
| l6-commissions-and-spread | screens[5].widget.options[1].text | £45.00 | correct | two fills of £12.50; the round trip pays the full spread once |
| l6-commissions-and-spread | screens[5].widget.options[1].why | You charged the full 4 bp spread on each leg. Each leg crosses only from the mid to one side: half the spread. | correct | two fills of £12.50; the round trip pays the full spread once |
| l6-commissions-and-spread | screens[5].widget.options[2].text | £15.00 | correct | two fills of £12.50; the round trip pays the full spread once |
| l6-commissions-and-spread | screens[5].widget.options[2].why | You charged the spread on the buy only. The sale hits the bid, half a spread below the mid. | correct | two fills of £12.50; the round trip pays the full spread once |
| l6-commissions-and-spread | screens[5].widget.options[3].text | £12.50 | correct | two fills of £12.50; the round trip pays the full spread once |
| l6-commissions-and-spread | screens[5].widget.options[3].why | You costed one leg. A round trip is two fills, and each pays. | correct | two fills of £12.50; the round trip pays the full spread once |
| l6-commissions-and-spread | screens[5].hints[0].text | How many fills is a round trip? | correct | two fills of £12.50; the round trip pays the full spread once |
| l6-commissions-and-spread | screens[5].hints[1].text | Each fill costs what the £12.50 ticket cost. | correct | two fills of £12.50; the round trip pays the full spread once |
| l6-commissions-and-spread | screens[5].hints[2].text | Two fills of £12.50 each. | correct | two fills of £12.50; the round trip pays the full spread once |
| l6-commissions-and-spread | screens[5].feedback.generic | Not quite right. Cost each leg as its own fill. | correct | two fills of £12.50; the round trip pays the full spread once |
| l6-commissions-and-spread | screens[5].feedback.byKey.full | You charged the full spread on both legs, so the spread is counted twice. Each leg crosses half of it. | correct | two fills of £12.50; the round trip pays the full spread once |
| l6-commissions-and-spread | screens[5].feedback.byKey.buys | You charged the spread on the buy only. The sale crosses the other half. | correct | two fills of £12.50; the round trip pays the full spread once |
| l6-commissions-and-spread | screens[5].feedback.byKey.one | You costed one leg. The sale is a second fill with its own cost. | correct | two fills of £12.50; the round trip pays the full spread once |
| l6-commissions-and-spread | screens[5].explain.text | Each leg pays £2.50 commission and £10.00 of half spread. Together the two halves make the whole 4p spread ... | correct | two fills of £12.50; the round trip pays the full spread once |
| l6-commissions-and-spread | screens[6].prose | Put the model in code. `qty` is negative for a sale. The engine from l5 already calls `costs(qty, price)` o... | correct | mutants through the page grader (script section D); £62,274.03 of which commission £12,650 (engine run on make_bars() (script section B)) |
| l6-commissions-and-spread | screens[6].widget.how | Check runs 12 hidden tests. Ten are costs (a zero order, sales, the minimum, other tariffs), each rounded t... | correct | mutants through the page grader (script section D); £62,274.03 of which commission £12,650 (engine run on make_bars() (script section B)) |
| l6-commissions-and-spread | screens[6].hints[0].text | Return 0.0 straight away for a zero order. | correct | mutants through the page grader (script section D); £62,274.03 of which commission £12,650 (engine run on make_bars() (script section B)) |
| l6-commissions-and-spread | screens[6].hints[1].text | Use `abs(qty)` for both parts; apply `max(..., minimum)` to the commission only. | correct | mutants through the page grader (script section D); £62,274.03 of which commission £12,650 (engine run on make_bars() (script section B)) |
| l6-commissions-and-spread | screens[6].hints[2].text | `max(per_share * q, minimum) + q * price * half_spread_bp / 10_000` with `q = abs(qty)`. | correct | mutants through the page grader (script section D); £62,274.03 of which commission £12,650 (engine run on make_bars() (script section B)) |
| l6-commissions-and-spread | screens[6].feedback.generic | Not quite right. Read the first failing case: zero orders, sales and the minimum are the usual culprits. | correct | mutants through the page grader (script section D); £62,274.03 of which commission £12,650 (engine run on make_bars() (script section B)) |
| l6-commissions-and-spread | screens[6].feedback.byKey.test-3 | A zero order should cost 0.0. Return before the minimum is applied. | correct | mutants through the page grader (script section D); £62,274.03 of which commission £12,650 (engine run on make_bars() (script section B)) |
| l6-commissions-and-spread | screens[6].feedback.byKey.test-4 | A sale costs the same as a buy. Use `abs(qty)`. | correct | mutants through the page grader (script section D); £62,274.03 of which commission £12,650 (engine run on make_bars() (script section B)) |
| l6-commissions-and-spread | screens[6].feedback.byKey.test-5 | A small sale should hit the £1 minimum. Apply `max` to the commission, using `abs(qty)`. | correct | mutants through the page grader (script section D); £62,274.03 of which commission £12,650 (engine run on make_bars() (script section B)) |
| l6-commissions-and-spread | screens[6].feedback.byKey.test-11 | Your cost changed the engine's cash wrongly. Return a positive cost in £ for every fill. | wrong | mutants through the page grader (script section D): a negative cost on a sale first fails test 4 |
| l6-commissions-and-spread | screens[6].explain.text | The early return is the edge case: without it, a zero order pays £1. With `abs(qty)` a sale pays like a buy... | correct | mutants through the page grader (script section D); £62,274.03 of which commission £12,650 (engine run on make_bars() (script section B)) |
| l6-commissions-and-spread | screens[7].prose | Now report the rule at several costs, as `fin-ml` l10 does. The engine holds a fixed 10,000 shares, not a f... | correct | mutants through the page grader (script section D); cost through the same fills |
| l6-commissions-and-spread | screens[7].widget.how | Check runs 5 hidden tests on `make_bars(500)` and `make_bars(300)`: the table's values, its index and colum... | correct | mutants through the page grader (script section D); cost through the same fills |
| l6-commissions-and-spread | screens[7].hints[0].text | Each cell is one engine run with its own cost function. | correct | mutants through the page grader (script section D); cost through the same fills |
| l6-commissions-and-spread | screens[7].hints[1].text | `costs = lambda q, p: trade_cost(q, p, half_spread_bp=h)`; then `backtest(bars, targets, costs=costs)['equi... | correct | mutants through the page grader (script section D); cost through the same fills |
| l6-commissions-and-spread | screens[7].hints[2].text | `daily = equity.diff().dropna() / 1_000_000`. | correct | mutants through the page grader (script section D); cost through the same fills |
| l6-commissions-and-spread | screens[7].feedback.generic | Not quite right. Check that each run uses its own half spread and that returns are equity changes over £1m. | correct | mutants through the page grader (script section D); cost through the same fills |
| l6-commissions-and-spread | screens[7].feedback.byKey.test-1 | Your table's values differ. Run the engine once per cell with `trade_cost(q, p, half_spread_bp=h)`, and div... | correct | mutants through the page grader (script section D); cost through the same fills |
| l6-commissions-and-spread | screens[7].feedback.byKey.test-2 | Your index or columns differ. Rows are lookbacks, columns are half spreads. | correct | mutants through the page grader (script section D); cost through the same fills |
| l6-commissions-and-spread | screens[7].feedback.byKey.test-5 | A higher cost did not lower the Sharpe. Pass the column's `h` into `trade_cost`. | wrong | mutants through the page grader (script section D): ignoring h first fails test 1 |
| l6-commissions-and-spread | screens[7].explain.text | Each cell is a full engine run, so the cost goes through the same fills as the trades. Even the 0.0 column ... | correct | mutants through the page grader (script section D); cost through the same fills |
| l6-commissions-and-spread | screens[8].prose | Every ticket in this lesson used one formula. For an order of $q$ shares at price $p$, with commission $c_s... | correct | recomputed (script section A) |
| l6-commissions-and-spread | screens[8].question | What does an order of 1,000 shares at £20.00 cost with $h = 5$ bp, in £? | correct | recomputed (script section A) |
| l6-commissions-and-spread | screens[8].widget.answer | 15 | correct | recomputed (script section A) |
| l6-commissions-and-spread | screens[8].widget.accept | £15.00: $\max(5, 1) + 20{,}000 \times 0.0005$. | correct | recomputed (script section A) |
| l6-commissions-and-spread | screens[8].widget.wrong[0].value | 10 | correct | recomputed (script section A) |
| l6-commissions-and-spread | screens[8].feedback.generic | Not quite right. Commission is $0.005 \times 1{,}000$; the spread is 5 bp of £20,000. | correct | recomputed (script section A) |
| l6-commissions-and-spread | screens[8].feedback.byKey.no-comm | You left out the commission of $1{,}000 \times £0.005 = £5$. | correct | recomputed (script section A) |
| l6-commissions-and-spread | screens[8].explain.text | The commission is $\max(5, 1) = £5$. The spread part is 5 bp of £20,000, £10. Both follow $/q/$, so the sal... | correct | recomputed (script section A) |
| l6-commissions-and-spread | screens[9].prose | A desk rule from `fin-ml` l10: a signal must survive twice its expected cost. This share's half spread is a... | correct | engine Sharpes 0.60 and 0.51 gross, 0.11 and 0.24 at 2.5 bp, -0.30 and 0.01 at 5 bp, shares 12.25m against 7.73m (engine run on make_bars() (script section B)); fin-ml l10 states the twice-the-cost rule (checked) |
| l6-commissions-and-spread | screens[9].widget.options[0].text | Lookback 2 is better at 2.5 bp, but at 5 bp neither keeps an edge. | correct | engine Sharpes 0.60 and 0.51 gross, 0.11 and 0.24 at 2.5 bp, -0.30 and 0.01 at 5 bp, shares 12.25m against 7.73m (engine run on make_bars() (script section B)); fin-ml l10 states the twice-the-cost rule (checked) |
| l6-commissions-and-spread | screens[9].widget.options[1].text | Lookback 1 is the one to trade: it has the higher Sharpe. | correct | engine Sharpes 0.60 and 0.51 gross, 0.11 and 0.24 at 2.5 bp, -0.30 and 0.01 at 5 bp, shares 12.25m against 7.73m (engine run on make_bars() (script section B)); fin-ml l10 states the twice-the-cost rule (checked) |
| l6-commissions-and-spread | screens[9].widget.options[1].why | You read the gross bars. Lookback 1 trades about 1.6 times as many shares, so costs take its lead away by 1... | correct | engine Sharpes 0.60 and 0.51 gross, 0.11 and 0.24 at 2.5 bp, -0.30 and 0.01 at 5 bp, shares 12.25m against 7.73m (engine run on make_bars() (script section B)); fin-ml l10 states the twice-the-cost rule (checked) |
| l6-commissions-and-spread | screens[9].widget.options[2].text | Both pass: their Sharpes are positive at 2.5 bp. | correct | engine Sharpes 0.60 and 0.51 gross, 0.11 and 0.24 at 2.5 bp, -0.30 and 0.01 at 5 bp, shares 12.25m against 7.73m (engine run on make_bars() (script section B)); fin-ml l10 states the twice-the-cost rule (checked) |
| l6-commissions-and-spread | screens[9].widget.options[2].why | You tested at the expected cost. The rule asks for twice it, 5 bp, where lookback 1 is at −0.30 and lookbac... | correct | engine Sharpes 0.60 and 0.51 gross, 0.11 and 0.24 at 2.5 bp, -0.30 and 0.01 at 5 bp, shares 12.25m against 7.73m (engine run on make_bars() (script section B)); fin-ml l10 states the twice-the-cost rule (checked) |
| l6-commissions-and-spread | screens[9].widget.options[3].text | Neither ever had an edge. | correct | engine Sharpes 0.60 and 0.51 gross, 0.11 and 0.24 at 2.5 bp, -0.30 and 0.01 at 5 bp, shares 12.25m against 7.73m (engine run on make_bars() (script section B)); fin-ml l10 states the twice-the-cost rule (checked) |
| l6-commissions-and-spread | screens[9].widget.options[3].why | You ignored the gross bars. Both are positive before costs; the edge is real but small. | correct | engine Sharpes 0.60 and 0.51 gross, 0.11 and 0.24 at 2.5 bp, -0.30 and 0.01 at 5 bp, shares 12.25m against 7.73m (engine run on make_bars() (script section B)); fin-ml l10 states the twice-the-cost rule (checked) |
| l6-commissions-and-spread | screens[9].hints[0].text | Find the 5 bp pair of bars. | correct | engine Sharpes 0.60 and 0.51 gross, 0.11 and 0.24 at 2.5 bp, -0.30 and 0.01 at 5 bp, shares 12.25m against 7.73m (engine run on make_bars() (script section B)); fin-ml l10 states the twice-the-cost rule (checked) |
| l6-commissions-and-spread | screens[9].hints[1].text | Lookback 1 is at −0.30 there; lookback 2 at 0.01. | correct | engine Sharpes 0.60 and 0.51 gross, 0.11 and 0.24 at 2.5 bp, -0.30 and 0.01 at 5 bp, shares 12.25m against 7.73m (engine run on make_bars() (script section B)); fin-ml l10 states the twice-the-cost rule (checked) |
| l6-commissions-and-spread | screens[9].hints[2].text | A Sharpe of 0.01 is no edge. At the expected 2.5 bp, lookback 2 keeps 0.24 against 0.11. | correct | engine Sharpes 0.60 and 0.51 gross, 0.11 and 0.24 at 2.5 bp, -0.30 and 0.01 at 5 bp, shares 12.25m against 7.73m (engine run on make_bars() (script section B)); fin-ml l10 states the twice-the-cost rule (checked) |
| l6-commissions-and-spread | screens[9].feedback.generic | Not quite right. Compare the two lookbacks at 2.5 bp, then at 5 bp. | correct | engine Sharpes 0.60 and 0.51 gross, 0.11 and 0.24 at 2.5 bp, -0.30 and 0.01 at 5 bp, shares 12.25m against 7.73m (engine run on make_bars() (script section B)); fin-ml l10 states the twice-the-cost rule (checked) |
| l6-commissions-and-spread | screens[9].explain.text | Lookback 1 wins gross, 0.60 against 0.51, but trades about 1.6 times as many shares. By 1 bp the order flip... | correct | engine Sharpes 0.60 and 0.51 gross, 0.11 and 0.24 at 2.5 bp, -0.30 and 0.01 at 5 bp, shares 12.25m against 7.73m (engine run on make_bars() (script section B)); fin-ml l10 states the twice-the-cost rule (checked) |
| l6-commissions-and-spread | screens[10].prose | The rule's typical order is a flip of 20,000 shares at about £100. Broker A charges £0.005 a share and your... | correct | recomputed (script section A) |
| l6-commissions-and-spread | screens[10].widget.answer | 100 | correct | recomputed (script section A) |
| l6-commissions-and-spread | screens[10].widget.accept | £100: A costs $100 + 400 = £500$, B costs $£600$. | correct | recomputed (script section A) |
| l6-commissions-and-spread | screens[10].widget.wrong[0].value | -100 | correct | recomputed (script section A) |
| l6-commissions-and-spread | screens[10].widget.wrong[1].value | 200 | correct | recomputed (script section A) |
| l6-commissions-and-spread | screens[10].hints[0].text | Cost one flip at each broker with the same formula. | correct | recomputed (script section A) |
| l6-commissions-and-spread | screens[10].hints[1].text | The traded value is £2,000,000. A: commission £100 plus 2 bp; B: 3 bp. | correct | recomputed (script section A) |
| l6-commissions-and-spread | screens[10].hints[2].text | A: $100 + 400 = £500$. B: $£600$. | correct | recomputed (script section A) |
| l6-commissions-and-spread | screens[10].feedback.generic | Not quite right. Cost each broker's flip in full, then take B minus A. | correct | recomputed (script section A) |
| l6-commissions-and-spread | screens[10].feedback.byKey.minus | You took A minus B. B is the dearer one. | correct | recomputed (script section A) |
| l6-commissions-and-spread | screens[10].feedback.byKey.spread-only | You compared spreads only. A also charges £100 of commission. | correct | recomputed (script section A) |
| l6-commissions-and-spread | screens[10].explain.text | On £2m traded, 1 bp is £200, while A's commission is only £100. A wider fill outweighs a missing commission... | correct | recomputed (script section A) |
| l6-commissions-and-spread | summary.ideas[0] | Every fill pays a commission (here £0.005 a share, at least £1) and half the spread in bp of the traded val... | correct | restates screens 1 to 8 |
| l6-commissions-and-spread | summary.ideas[1] | A round trip pays the whole spread once: half on the buy, half on the sale. | correct | restates screens 1 to 8 |
| l6-commissions-and-spread | summary.ideas[2] | Costs follow units traded: the lookback-1 rule's £434,177 after commission is gone at a half spread of 3.17... | correct | restates screens 1 to 8 |
| l6-commissions-and-spread | summary.formula.name | Cost of a fill | correct | restates screens 1 to 8 |
| l6-commissions-and-spread | summary.formula.tex | \text{cost}(q, p) = \max(c_s /q/, m) + /q/\,p\,\dfrac{h}{10^4}, \quad \text{cost}(0, p) = 0 | correct | restates screens 1 to 8 |
| l6-commissions-and-spread | summary.formula.note | Use $/q/$: sales pay like buys. | correct | restates screens 1 to 8 |
| l6-commissions-and-spread | summary.trap | Charging the full spread on each leg, or charging only buys. Each fill crosses half the spread, whichever w... | correct | restates screens 1 to 8 |
| l6-commissions-and-spread | quiz[0].prose | A buy of 2,000 shares at £25.00. Commission £0.005 a share, minimum £1; half spread 4 bp. | correct | recomputed (script section A) |
| l6-commissions-and-spread | quiz[0].widget.answer | 30 | correct | recomputed (script section A) |
| l6-commissions-and-spread | quiz[0].widget.accept | £30.00: $10 + 50{,}000 \times 0.0004$. | correct | recomputed (script section A) |
| l6-commissions-and-spread | quiz[0].widget.wrong[0].value | 50 | correct | recomputed (script section A) |
| l6-commissions-and-spread | quiz[0].feedback.generic | Not quite right. Commission per share, then 4 bp of the traded value. | correct | recomputed (script section A) |
| l6-commissions-and-spread | quiz[0].feedback.byKey.full | You charged 8 bp, the whole spread. Each fill crosses half of it. | correct | recomputed (script section A) |
| l6-commissions-and-spread | quiz[0].explain.text | Commission is $2{,}000 \times 0.005 = £10$. The traded value is £50,000 and 4 bp of it is £20. | correct | recomputed (script section A) |
| l6-commissions-and-spread | quiz[1].prose | Today's target equals yesterday's, so the order is 0 shares. | correct | zero order returns before the minimum |
| l6-commissions-and-spread | quiz[1].question | What does `trade_cost(0, 100.0)` return? | correct | zero order returns before the minimum |
| l6-commissions-and-spread | quiz[1].widget.options[0].text | 0.0 | correct | zero order returns before the minimum |
| l6-commissions-and-spread | quiz[1].widget.options[1].text | 1.0 | correct | zero order returns before the minimum |
| l6-commissions-and-spread | quiz[1].widget.options[1].why | You applied the minimum to a non-trade. No order is sent, so nothing is charged. | correct | zero order returns before the minimum |
| l6-commissions-and-spread | quiz[1].widget.options[2].text | 0.02 | correct | zero order returns before the minimum |
| l6-commissions-and-spread | quiz[1].widget.options[2].why | You charged a spread on no shares. Both parts scale with $/q/$, which is 0. | correct | zero order returns before the minimum |
| l6-commissions-and-spread | quiz[1].feedback.generic | Not quite right. Does anything trade? | correct | zero order returns before the minimum |
| l6-commissions-and-spread | quiz[1].explain.text | A zero order never reaches the broker. The function returns 0.0 before it applies the minimum. | correct | zero order returns before the minimum |
| l6-commissions-and-spread | quiz[2].prose | A round trip of 1,000 shares at £50.00, with £0.005 a share (minimum £1) and a 2 bp half spread. | correct | recomputed (script section A) |
| l6-commissions-and-spread | quiz[2].widget.answer | 30 | correct | recomputed (script section A) |
| l6-commissions-and-spread | quiz[2].widget.accept | £30.00: two fills of $5 + 10$. | correct | recomputed (script section A) |
| l6-commissions-and-spread | quiz[2].widget.wrong[0].value | 15 | correct | recomputed (script section A) |
| l6-commissions-and-spread | quiz[2].widget.wrong[1].value | 50 | correct | recomputed (script section A) |
| l6-commissions-and-spread | quiz[2].feedback.generic | Not quite right. Cost each leg, then add. | correct | recomputed (script section A) |
| l6-commissions-and-spread | quiz[2].feedback.byKey.one | You costed one leg. A round trip has two. | correct | recomputed (script section A) |
| l6-commissions-and-spread | quiz[2].feedback.byKey.full | You charged the whole spread on each leg. | correct | recomputed (script section A) |
| l6-commissions-and-spread | quiz[2].explain.text | Each leg: £5 commission and 2 bp of £50,000, £10. Two legs make £30. | correct | recomputed (script section A) |
| l6-commissions-and-spread | quiz[3].prose | A rule made £30,000 after commission, before any spread. It traded £60m of shares. | correct | recomputed (script section A) |
| l6-commissions-and-spread | quiz[3].widget.answer | 5 | correct | recomputed (script section A) |
| l6-commissions-and-spread | quiz[3].widget.accept | 5 bp: $30{,}000 / 60{,}000{,}000 \times 10^4$. | correct | recomputed (script section A) |
| l6-commissions-and-spread | quiz[3].widget.wrong[0].value | 0.05 | correct | recomputed (script section A) |
| l6-commissions-and-spread | quiz[3].feedback.generic | Not quite right. Divide the P&L by the traded value and write it in bp. | correct | recomputed (script section A) |
| l6-commissions-and-spread | quiz[3].feedback.byKey.pct | That is the break-even as a percentage. 1 bp is 0.01%, so 0.05% is 5 bp. | correct | recomputed (script section A) |
| l6-commissions-and-spread | quiz[3].explain.text | £30,000 over £60m is 0.0005 of what it traded, which is 5 bp. Any half spread above that makes it lose. | correct | recomputed (script section A) |
| l6-commissions-and-spread | screens[6].widget.tests | 12 hidden tests: the model solution passes, the starter fails | correct | grade-all --code (page grader under Pyodide); mutants in script section D |
| l6-commissions-and-spread | screens[7].widget.tests | 5 hidden tests: the model solution passes, the starter fails | correct | grade-all --code (page grader under Pyodide); mutants in script section D |
| l7-slippage | objectives[0] | Add slippage that grows with order size. | correct | lesson header |
| l7-slippage | objectives[1] | Cap participation and say what size a rule can really trade. | correct | lesson header |
| l7-slippage | screens[0].prose | A bigger order now. The rule wants 6,000 shares at once with a market buy. The best ask has only 2,000 shar... | correct | walking the book (Harris, Trading and Exchanges, ch. 4 to 6 (orders, spread, auctions)); recomputed (script section A) |
| l7-slippage | screens[0].widget.answer | 100.0317 | correct | walking the book (Harris, Trading and Exchanges, ch. 4 to 6 (orders, spread, auctions)); recomputed (script section A) |
| l7-slippage | screens[0].widget.accept | £100.0317: $(2{,}000 \times 100.02 + 2{,}500 \times 100.03 + 1{,}500 \times 100.05) / 6{,}000$. | correct | walking the book (Harris, Trading and Exchanges, ch. 4 to 6 (orders, spread, auctions)); recomputed (script section A) |
| l7-slippage | screens[0].widget.wrong[0].value | 100.02 | correct | walking the book (Harris, Trading and Exchanges, ch. 4 to 6 (orders, spread, auctions)); recomputed (script section A) |
| l7-slippage | screens[0].widget.wrong[1].value | 100.0333 | correct | walking the book (Harris, Trading and Exchanges, ch. 4 to 6 (orders, spread, auctions)); recomputed (script section A) |
| l7-slippage | screens[0].widget.wrong[2].value | 100.05 | correct | walking the book (Harris, Trading and Exchanges, ch. 4 to 6 (orders, spread, auctions)); recomputed (script section A) |
| l7-slippage | screens[0].hints[0].text | Fill level by level until 6,000 shares are bought. | correct | walking the book (Harris, Trading and Exchanges, ch. 4 to 6 (orders, spread, auctions)); recomputed (script section A) |
| l7-slippage | screens[0].hints[1].text | 2,000 at £100.02, 2,500 at £100.03, and the last 1,500 at £100.05. | correct | walking the book (Harris, Trading and Exchanges, ch. 4 to 6 (orders, spread, auctions)); recomputed (script section A) |
| l7-slippage | screens[0].hints[2].text | Total paid £600,190; divide by 6,000. | correct | walking the book (Harris, Trading and Exchanges, ch. 4 to 6 (orders, spread, auctions)); recomputed (script section A) |
| l7-slippage | screens[0].feedback.generic | Not quite right. Weight each level's price by the shares bought there. | correct | walking the book (Harris, Trading and Exchanges, ch. 4 to 6 (orders, spread, auctions)); recomputed (script section A) |
| l7-slippage | screens[0].feedback.byKey.best | You priced every share at the best ask. Only 2,000 were there. | correct | walking the book (Harris, Trading and Exchanges, ch. 4 to 6 (orders, spread, auctions)); recomputed (script section A) |
| l7-slippage | screens[0].feedback.byKey.plain-mean | You averaged the three prices equally. Weight each by the shares bought at it. | correct | walking the book (Harris, Trading and Exchanges, ch. 4 to 6 (orders, spread, auctions)); recomputed (script section A) |
| l7-slippage | screens[0].feedback.byKey.last | That is the last level's price. Only 1,500 shares paid it. | correct | walking the book (Harris, Trading and Exchanges, ch. 4 to 6 (orders, spread, auctions)); recomputed (script section A) |
| l7-slippage | screens[0].explain.text | The order took 2,000 at £100.02, 2,500 at £100.03 and 1,500 at £100.05: £600,190 in all. That averages £100... | correct | walking the book (Harris, Trading and Exchanges, ch. 4 to 6 (orders, spread, auctions)); recomputed (script section A) |
| l7-slippage | screens[1].prose | Our l6 model assumed every share filled at the best ask, £100.02: the mid plus half the spread. The gap bet... | correct | slippage relative to the modelled price; recomputed (script section A) |
| l7-slippage | screens[1].question | What was the slippage on this order, in bp of the £100.00 mid? | correct | slippage relative to the modelled price; recomputed (script section A) |
| l7-slippage | screens[1].widget.answer | 1.1667 | correct | slippage relative to the modelled price; recomputed (script section A) |
| l7-slippage | screens[1].widget.accept | 1.17 bp: $(100.0317 - 100.02) / 100 \times 10^4$. | correct | slippage relative to the modelled price; recomputed (script section A) |
| l7-slippage | screens[1].widget.wrong[0].value | 3.1667 | correct | slippage relative to the modelled price; recomputed (script section A) |
| l7-slippage | screens[1].widget.wrong[1].value | 0.0117 | correct | slippage relative to the modelled price; recomputed (script section A) |
| l7-slippage | screens[1].hints[0].text | Compare the average fill with £100.02, not with the mid. | correct | slippage relative to the modelled price; recomputed (script section A) |
| l7-slippage | screens[1].hints[1].text | The gap is £100.0317 − £100.02 = £0.0117 a share. | correct | slippage relative to the modelled price; recomputed (script section A) |
| l7-slippage | screens[1].hints[2].text | £0.0117 on £100 is 0.000117, which is 1.17 bp. | correct | slippage relative to the modelled price; recomputed (script section A) |
| l7-slippage | screens[1].feedback.generic | Not quite right. Measure from the price the model assumed, £100.02, and write the gap in bp of £100. | correct | slippage relative to the modelled price; recomputed (script section A) |
| l7-slippage | screens[1].feedback.byKey.from-mid | You measured from the mid. The model already charged the 2 bp half spread; slippage is what it missed. | correct | slippage relative to the modelled price; recomputed (script section A) |
| l7-slippage | screens[1].feedback.byKey.pence | That is the gap in pounds per share. Divide by £100 and multiply by 10,000 for bp. | correct | slippage relative to the modelled price; recomputed (script section A) |
| l7-slippage | screens[1].explain.text | The l6 model charged 2 bp; the order really paid 3.17 bp over the mid. The missing 1.17 bp is slippage. It ... | correct | slippage relative to the modelled price; recomputed (script section A) |
| l7-slippage | screens[2].prose | Desks estimate impact with the **square-root model** from `micro` l6: impact in bp $= c\,\sigma\sqrt{Q/V} \... | correct | square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011); recomputed (script section A) |
| l7-slippage | screens[2].question | With $c = 1$, what does an order of 1% of the day's volume cost, in bp? | correct | square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011); recomputed (script section A) |
| l7-slippage | screens[2].widget.answer | 12 | correct | square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011); recomputed (script section A) |
| l7-slippage | screens[2].widget.accept | 12 bp: $0.012 \times \sqrt{0.01} \times 10^4$. | correct | square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011); recomputed (script section A) |
| l7-slippage | screens[2].widget.wrong[0].value | 1.2 | correct | square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011); recomputed (script section A) |
| l7-slippage | screens[2].widget.wrong[1].value | 120 | correct | square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011); recomputed (script section A) |
| l7-slippage | screens[2].hints[0].text | Set $c$ to 1 and drag the dot to 1% of volume. | correct | square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011); recomputed (script section A) |
| l7-slippage | screens[2].feedback.generic | Not quite right. Read the caption with $c = 1$ and the dot at 1%. | correct | square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011); recomputed (script section A) |
| l7-slippage | screens[2].feedback.byKey.no-root | You multiplied $\sigma$ by 0.01 without the square root. $\sqrt{0.01} = 0.1$. | correct | square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011); recomputed (script section A) |
| l7-slippage | screens[2].feedback.byKey.linear | You used 1 instead of 0.01 for $Q/V$. | correct | square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011); recomputed (script section A) |
| l7-slippage | screens[2].explain.text | $\sqrt{0.01} = 0.1$, so impact is a tenth of $\sigma$: 0.0012, or 12 bp. Four times the order costs only tw... | correct | square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011); recomputed (script section A) |
| l7-slippage | screens[3].prose | The lookback-1 rule flips its whole position about every other day. On a £1m book at £100 a share a flip is... | correct | square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011); flips on 48.5% of days (engine run on make_bars() (script section B)); recomputed (script section A) |
| l7-slippage | screens[3].question | What does each flip cost in impact on the £100m book, in bp? | correct | square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011); flips on 48.5% of days (engine run on make_bars() (script section B)); recomputed (script section A) |
| l7-slippage | screens[3].widget.answer | 120 | correct | square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011); flips on 48.5% of days (engine run on make_bars() (script section B)); recomputed (script section A) |
| l7-slippage | screens[3].widget.accept | 120 bp: $0.012 \times \sqrt{1} \times 10^4$, ten times the 12 bp of the £1m book. | correct | square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011); flips on 48.5% of days (engine run on make_bars() (script section B)); recomputed (script section A) |
| l7-slippage | screens[3].widget.wrong[0].value | 1200 | correct | square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011); flips on 48.5% of days (engine run on make_bars() (script section B)); recomputed (script section A) |
| l7-slippage | screens[3].widget.wrong[1].value | 12 | correct | square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011); flips on 48.5% of days (engine run on make_bars() (script section B)); recomputed (script section A) |
| l7-slippage | screens[3].hints[0].text | Work out $Q/V$ for the big book first. | correct | square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011); flips on 48.5% of days (engine run on make_bars() (script section B)); recomputed (script section A) |
| l7-slippage | screens[3].hints[1].text | 2,000,000 shares against 2,000,000 traded: $Q/V = 1$. | correct | square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011); flips on 48.5% of days (engine run on make_bars() (script section B)); recomputed (script section A) |
| l7-slippage | screens[3].hints[2].text | $0.012 \times \sqrt{1} \times 10^4 = 120$ bp. | correct | square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011); flips on 48.5% of days (engine run on make_bars() (script section B)); recomputed (script section A) |
| l7-slippage | screens[3].feedback.generic | Not quite right. Find $Q/V$, take its square root, then multiply by $\sigma \times 10^4$. | correct | square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011); flips on 48.5% of days (engine run on make_bars() (script section B)); recomputed (script section A) |
| l7-slippage | screens[3].feedback.byKey.linear | You scaled the impact with the order. It grows with the square root: 100 times the size is 10 times the bp. | correct | square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011); flips on 48.5% of days (engine run on make_bars() (script section B)); recomputed (script section A) |
| l7-slippage | screens[3].explain.text | Per share the cost is 10 times higher, on 100 times as many shares: 1,000 times the £. The same rule that p... | correct | square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011); flips on 48.5% of days (engine run on make_bars() (script section B)); recomputed (script section A) |
| l7-slippage | screens[4].prose | Trading the whole day's volume is not realistic. A careful engine caps each day's fill at 10% of the day's ... | correct | recomputed (script section A) |
| l7-slippage | screens[4].widget.answer | 100000 | correct | recomputed (script section A) |
| l7-slippage | screens[4].widget.accept | 100,000: the cap is $0.1 \times 2{,}000{,}000 = 200{,}000$. | correct | recomputed (script section A) |
| l7-slippage | screens[4].widget.wrong[0].value | 200000 | correct | recomputed (script section A) |
| l7-slippage | screens[4].widget.wrong[1].value | 0 | correct | recomputed (script section A) |
| l7-slippage | screens[4].hints[0].text | Find the cap for the day. | correct | recomputed (script section A) |
| l7-slippage | screens[4].hints[1].text | 10% of 2,000,000 is 200,000. | correct | recomputed (script section A) |
| l7-slippage | screens[4].hints[2].text | 300,000 − 200,000. | correct | recomputed (script section A) |
| l7-slippage | screens[4].feedback.generic | Not quite right. Work out the cap, then what is left. | correct | recomputed (script section A) |
| l7-slippage | screens[4].feedback.byKey.filled | That is what fills today. The question asks for the rest. | correct | recomputed (script section A) |
| l7-slippage | screens[4].feedback.byKey.none | You filled the whole order. The cap stops at 200,000. | correct | recomputed (script section A) |
| l7-slippage | screens[4].explain.text | The cap is 200,000 shares, so a third of the order waits a day. On a day with no volume, nothing fills at a... | correct | recomputed (script section A) |
| l7-slippage | screens[5].prose | A colleague charges a fixed 1p a share of slippage on every order, whatever its size. Take two orders in ou... | correct | 12 x sqrt(20) = 53.7 bp; 12 x sqrt(0.05) = 2.68 bp |
| l7-slippage | screens[5].question | For the 400,000-share order, about how much a share does the square-root model charge? | correct | 12 x sqrt(20) = 53.7 bp; 12 x sqrt(0.05) = 2.68 bp |
| l7-slippage | screens[5].widget.options[0].text | About 54p | correct | 12 x sqrt(20) = 53.7 bp; 12 x sqrt(0.05) = 2.68 bp |
| l7-slippage | screens[5].widget.options[1].text | 1p | correct | 12 x sqrt(20) = 53.7 bp; 12 x sqrt(0.05) = 2.68 bp |
| l7-slippage | screens[5].widget.options[1].why | You kept the fixed charge. At 20% of volume the model says 53.7 bp, about 54p a share. | correct | 12 x sqrt(20) = 53.7 bp; 12 x sqrt(0.05) = 2.68 bp |
| l7-slippage | screens[5].widget.options[2].text | About 2.7p | correct | 12 x sqrt(20) = 53.7 bp; 12 x sqrt(0.05) = 2.68 bp |
| l7-slippage | screens[5].widget.options[2].why | You used the 1,000-share order's figure. The big order is 400 times larger. | correct | 12 x sqrt(20) = 53.7 bp; 12 x sqrt(0.05) = 2.68 bp |
| l7-slippage | screens[5].widget.options[3].text | About £10.73 | correct | 12 x sqrt(20) = 53.7 bp; 12 x sqrt(0.05) = 2.68 bp |
| l7-slippage | screens[5].widget.options[3].why | You scaled linearly, 400 times 2.7p. The cost grows with the square root: $\sqrt{400} = 20$ times. | correct | 12 x sqrt(20) = 53.7 bp; 12 x sqrt(0.05) = 2.68 bp |
| l7-slippage | screens[5].hints[0].text | Work out $Q/V$ for the big order. | correct | 12 x sqrt(20) = 53.7 bp; 12 x sqrt(0.05) = 2.68 bp |
| l7-slippage | screens[5].hints[1].text | 400,000 / 2,000,000 = 20%. | correct | 12 x sqrt(20) = 53.7 bp; 12 x sqrt(0.05) = 2.68 bp |
| l7-slippage | screens[5].hints[2].text | $12 \times \sqrt{20} = 53.7$ bp; 53.7 bp of £100 is 53.7p. | correct | 12 x sqrt(20) = 53.7 bp; 12 x sqrt(0.05) = 2.68 bp |
| l7-slippage | screens[5].feedback.generic | Not quite right. Use $Q/V = 0.2$ in the square-root model. | correct | 12 x sqrt(20) = 53.7 bp; 12 x sqrt(0.05) = 2.68 bp |
| l7-slippage | screens[5].feedback.byKey.fixed | You kept the fixed 1p, the size-blind charge. At 20% of volume the model says about 54p. | correct | 12 x sqrt(20) = 53.7 bp; 12 x sqrt(0.05) = 2.68 bp |
| l7-slippage | screens[5].feedback.byKey.small | You used the small order's 2.7p. Size changes the charge. | correct | 12 x sqrt(20) = 53.7 bp; 12 x sqrt(0.05) = 2.68 bp |
| l7-slippage | screens[5].feedback.byKey.linear | You scaled the charge with the size. Per share it grows with the square root: 20 times, not 400. | correct | 12 x sqrt(20) = 53.7 bp; 12 x sqrt(0.05) = 2.68 bp |
| l7-slippage | screens[5].explain.text | The small order costs 2.7p a share and the big one 53.7p. A fixed 1p is too high for one and far too low fo... | correct | 12 x sqrt(20) = 53.7 bp; 12 x sqrt(0.05) = 2.68 bp |
| l7-slippage | screens[6].prose | We found that 100 times the book costs 1,000 times as much. Derive it. $p$ is the price and every other sym... | correct | derivation: Q p c sigma sqrt(Q/V) = p c sigma V^-1/2 Q^3/2 |
| l7-slippage | screens[6].widget.lines[0].text | Impact per share, as a fraction of price: $c\,\sigma\sqrt{Q/V}$ (the square-root model) | correct | derivation: Q p c sigma sqrt(Q/V) = p c sigma V^-1/2 Q^3/2 |
| l7-slippage | screens[6].widget.lines[1].text | Cost of the order: $Q\,p \times c\,\sigma\sqrt{Q/V}$ (shares times price times the fraction) | correct | derivation: Q p c sigma sqrt(Q/V) = p c sigma V^-1/2 Q^3/2 |
| l7-slippage | screens[6].widget.lines[2].text | Collect the powers of $Q$: cost $= p\,c\,\sigma\,V^{-1/2}\,Q^{3/2}$ | correct | derivation: Q p c sigma sqrt(Q/V) = p c sigma V^-1/2 Q^3/2 |
| l7-slippage | screens[6].widget.lines[3].text | Scale $Q$ by 100: cost scales by $100^{3/2} = 1{,}000$ | correct | derivation: Q p c sigma sqrt(Q/V) = p c sigma V^-1/2 Q^3/2 |
| l7-slippage | screens[6].widget.answer | ["s1", "s2", "s3", "s4"] | correct | derivation: Q p c sigma sqrt(Q/V) = p c sigma V^-1/2 Q^3/2; key checked against the screen |
| l7-slippage | screens[6].hints[0].text | Start from the cost of one share. | correct | derivation: Q p c sigma sqrt(Q/V) = p c sigma V^-1/2 Q^3/2 |
| l7-slippage | screens[6].hints[1].text | Multiply by the number of shares and their price. | correct | derivation: Q p c sigma sqrt(Q/V) = p c sigma V^-1/2 Q^3/2 |
| l7-slippage | screens[6].hints[2].text | $Q \times Q^{1/2} = Q^{3/2}$. | correct | derivation: Q p c sigma sqrt(Q/V) = p c sigma V^-1/2 Q^3/2 |
| l7-slippage | screens[6].feedback.generic | Not quite right. Go from one share, to the whole order, to the power of $Q$, to the scaling. | correct | derivation: Q p c sigma sqrt(Q/V) = p c sigma V^-1/2 Q^3/2 |
| l7-slippage | screens[6].explain.text | Each share's impact grows like $\sqrt{Q}$ and there are $Q$ of them. So total cost grows like $Q^{3/2}$, an... | correct | derivation: Q p c sigma sqrt(Q/V) = p c sigma V^-1/2 Q^3/2 |
| l7-slippage | screens[7].prose | Two pieces for the engine. `slippage_bp` is the square-root model; it uses $/q/$, so sales pay too. `capped... | correct | mutants through the page grader (script section D) |
| l7-slippage | screens[7].widget.how | Check runs 13 hidden tests. Six are impacts (zero and negative orders, a smaller $c$), rounded to 6 places ... | correct | mutants through the page grader (script section D) |
| l7-slippage | screens[7].hints[0].text | Both functions work on the size, then put the sign back. | correct | mutants through the page grader (script section D) |
| l7-slippage | screens[7].hints[1].text | `math.sqrt(abs(qty) / adv_shares)`; the cap is `int(max_participation * volume)`. | correct | mutants through the page grader (script section D) |
| l7-slippage | screens[7].hints[2].text | `return int(np.sign(qty)) * min(abs(int(qty)), cap)`. | correct | mutants through the page grader (script section D) |
| l7-slippage | screens[7].feedback.generic | Not quite right. Read the first failing case. | correct | mutants through the page grader (script section D) |
| l7-slippage | screens[7].feedback.byKey.test-3 | A sale raised an error or a negative impact. Use `abs(qty)`. | correct | mutants through the page grader (script section D) |
| l7-slippage | screens[7].feedback.byKey.test-8 | A capped sale lost its sign. Cap the size, then multiply by `np.sign(qty)`. | correct | mutants through the page grader (script section D) |
| l7-slippage | screens[7].feedback.byKey.test-10 | On a day with no volume nothing fills: the cap is 0. | correct | mutants through the page grader (script section D) |
| l7-slippage | screens[7].explain.text | `abs(qty)` makes sales pay impact like buys. The cap is the edge case: with no volume it is 0, so nothing f... | correct | mutants through the page grader (script section D) |
| l7-slippage | screens[8].prose | Now the engine. `book_scale` multiplies the targets and the starting cash. Each fill moves against us by it... | wrong | a 10% cap would cut 52% of the £10m book's orders, leaving 21% of each unfilled (script B): "barely bite" is false |
| l7-slippage | screens[8].widget.how | Check runs 7 hidden tests: every row of `hand_bars()` at two book sizes and with no impact, and a run with ... | correct | mutants through the page grader (script section D); signal-day volume is known at its close; 12 x sqrt(10) = 38 bp |
| l7-slippage | screens[8].hints[0].text | Impact first, then the moved price, then the fill with its fees. | correct | mutants through the page grader (script section D); signal-day volume is known at its close; 12 x sqrt(10) = 38 bp |
| l7-slippage | screens[8].hints[1].text | `bp = slippage_bp(q, vols[t - 1], sigma, c)`; the price moves by `np.sign(q) * bp / 10_000`. | correct | mutants through the page grader (script section D); signal-day volume is known at its close; 12 x sqrt(10) = 38 bp |
| l7-slippage | screens[8].hints[2].text | `price = opens[t] * (1 + np.sign(q) * bp / 10_000)`, then `pf.fill(q, price, trade_cost(q, price))`. | correct | mutants through the page grader (script section D); signal-day volume is known at its close; 12 x sqrt(10) = 38 bp |
| l7-slippage | screens[8].feedback.generic | Not quite right. Check the volume you divide by and the sign of the price move. | correct | mutants through the page grader (script section D); signal-day volume is known at its close; 12 x sqrt(10) = 38 bp |
| l7-slippage | screens[8].feedback.byKey.test-1 | Your rows differ on the hand frame. Use the signal day's volume, `vols[t - 1]`, and move a buy's price up. | correct | mutants through the page grader (script section D); signal-day volume is known at its close; 12 x sqrt(10) = 38 bp |
| l7-slippage | screens[8].feedback.byKey.test-3 | With $c = 0$ only the fees should apply. Charge `trade_cost(q, price)` at the fill. | wrong | mutants through the page grader (script section D): leaving the fees out first fails test 1 |
| l7-slippage | screens[8].feedback.byKey.test-5 | Your final equity at book 0.1 differs. Check the moved price for sales: it goes down. | wrong | mutants through the page grader (script section D): moving a sale's price up first fails test 1, which holds a sale |
| l7-slippage | screens[8].explain.text | Using `vols[t - 1]` keeps the model honest: the fill day's volume is known only after it ends. Moving the p... | correct | mutants through the page grader (script section D); signal-day volume is known at its close; 12 x sqrt(10) = 38 bp |
| l7-slippage | screens[9].prose | A portfolio manager wants to buy £2m of a share that trades £40m a day, with daily volatility 1.5%. The exe... | correct | recomputed (script section A) |
| l7-slippage | screens[9].widget.answer | 6708.2 | correct | recomputed (script section A) |
| l7-slippage | screens[9].widget.accept | About £6,708: $0.015 \times \sqrt{0.05} = 33.5$ bp of £2m. | correct | recomputed (script section A) |
| l7-slippage | screens[9].widget.wrong[0].value | 1500 | correct | recomputed (script section A) |
| l7-slippage | screens[9].widget.wrong[1].value | 33.54 | correct | recomputed (script section A) |
| l7-slippage | screens[9].hints[0].text | $Q/V$ can be in £ as well as shares. | correct | recomputed (script section A) |
| l7-slippage | screens[9].hints[1].text | £2m / £40m = 0.05; $\sqrt{0.05} = 0.2236$. | correct | recomputed (script section A) |
| l7-slippage | screens[9].hints[2].text | $0.015 \times 0.2236 = 0.003354$, times £2m. | correct | recomputed (script section A) |
| l7-slippage | screens[9].feedback.generic | Not quite right. Work out $Q/V$, the impact as a fraction, then times £2m. | correct | recomputed (script section A) |
| l7-slippage | screens[9].feedback.byKey.no-root | You used $Q/V$ without the square root. | correct | recomputed (script section A) |
| l7-slippage | screens[9].feedback.byKey.bp | That is the impact in bp. The desk quotes it in £. | correct | recomputed (script section A) |
| l7-slippage | screens[9].explain.text | The order is 5% of the day, so impact is $0.015 \times \sqrt{0.05} = 0.0034$. On £2m that is about £6,708. ... | correct | recomputed (script section A) |
| l7-slippage | screens[10].prose | We ran your `backtest_with_impact` on `make_bars()` with the lookback-2 rule, the one that did best in l6 o... | correct | table reproduced (engine run on make_bars() (script section B)); net Sharpe at £1m negative on 97.5% of 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l7-slippage | screens[10].widget.options[0].text | The edge survives only below about £100k; at any useful size impact turns it into a loss. | correct | table reproduced (engine run on make_bars() (script section B)); net Sharpe at £1m negative on 97.5% of 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l7-slippage | screens[10].widget.options[1].text | It runs at any size with a Sharpe of 0.28. | correct | table reproduced (engine run on make_bars() (script section B)); net Sharpe at £1m negative on 97.5% of 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l7-slippage | screens[10].widget.options[1].why | You read the fees-only column. Without impact, size is free, which no market allows. | correct | table reproduced (engine run on make_bars() (script section B)); net Sharpe at £1m negative on 97.5% of 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l7-slippage | screens[10].widget.options[2].text | It works best at £10m, where profits are largest. | correct | table reproduced (engine run on make_bars() (script section B)); net Sharpe at £1m negative on 97.5% of 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l7-slippage | screens[10].widget.options[2].why | You assumed profit scales with the book. Impact grows faster than the book, so losses grow fastest at £10m. | correct | table reproduced (engine run on make_bars() (script section B)); net Sharpe at £1m negative on 97.5% of 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l7-slippage | screens[10].widget.options[3].text | A smaller $c$ would fix it, so the capacity is unknown. | correct | table reproduced (engine run on make_bars() (script section B)); net Sharpe at £1m negative on 97.5% of 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l7-slippage | screens[10].widget.options[3].why | You changed the model to suit the result. $c$ near 1 is the desk's estimate; choosing it after the fact is ... | correct | table reproduced (engine run on make_bars() (script section B)); net Sharpe at £1m negative on 97.5% of 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l7-slippage | screens[10].hints[0].text | Find where the impact column turns negative. | correct | table reproduced (engine run on make_bars() (script section B)); net Sharpe at £1m negative on 97.5% of 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l7-slippage | screens[10].hints[1].text | Between £30k and £100k. | correct | table reproduced (engine run on make_bars() (script section B)); net Sharpe at £1m negative on 97.5% of 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l7-slippage | screens[10].hints[2].text | Fees-only says size is free; impact says it is not. | correct | table reproduced (engine run on make_bars() (script section B)); net Sharpe at £1m negative on 97.5% of 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l7-slippage | screens[10].feedback.generic | Not quite right. Read the impact column, not the fees-only one. | correct | table reproduced (engine run on make_bars() (script section B)); net Sharpe at £1m negative on 97.5% of 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l7-slippage | screens[10].explain.text | Without impact, the Sharpe never changes with size, so the backtest claims unlimited capacity. With impact ... | imprecise | Monte Carlo and fresh seeds (script section C): the 0.28 is one draw; see the l11 row |
| l7-slippage | summary.ideas[0] | Slippage is the gap between the real fill and the price the model assumed; large orders walk the book and p... | correct | restates screens 1 to 8 |
| l7-slippage | summary.ideas[1] | The square-root model prices impact at $c\,\sigma\sqrt{Q/V}$: 12 bp for 1% of volume at $\sigma$ = 1.2%. Co... | correct | restates screens 1 to 8 |
| l7-slippage | summary.ideas[2] | A participation cap fills at most 10% of the day's volume and carries the rest; a backtest without impact c... | correct | restates screens 1 to 8 |
| l7-slippage | summary.formula.name | Square-root impact | correct | restates screens 1 to 8 |
| l7-slippage | summary.formula.tex | b = c\,\sigma\sqrt{\dfrac{Q}{V}} \times 10^4 \text{ bp}, \qquad \text{fill} = O_{t+1}\left(1 \pm \dfrac{b}{... | correct | restates screens 1 to 8 |
| l7-slippage | summary.formula.note | Use the signal day's volume, which is known at its close. | correct | restates screens 1 to 8 |
| l7-slippage | summary.trap | A fixed slippage per share, whatever the size: too high for small orders and far too low for big ones. | correct | restates screens 1 to 8 |
| l7-slippage | quiz[0].prose | An order of 50,000 shares in a share that trades 1,000,000 a day, with $\sigma$ = 2% and $c = 1$. | correct | recomputed (script section A) |
| l7-slippage | quiz[0].widget.answer | 44.72 | correct | recomputed (script section A) |
| l7-slippage | quiz[0].widget.accept | 44.7 bp: $0.02 \times \sqrt{0.05} \times 10^4$. | correct | recomputed (script section A) |
| l7-slippage | quiz[0].widget.wrong[0].value | 10 | correct | recomputed (script section A) |
| l7-slippage | quiz[0].feedback.generic | Not quite right. $Q/V = 0.05$; take its square root. | correct | recomputed (script section A) |
| l7-slippage | quiz[0].feedback.byKey.no-root | You used $Q/V$ without the square root. | correct | recomputed (script section A) |
| l7-slippage | quiz[0].explain.text | $\sqrt{0.05} = 0.224$, and $0.02 \times 0.224 = 0.00447$, which is 44.7 bp. | correct | recomputed (script section A) |
| l7-slippage | quiz[1].prose | The best ask holds 5,000 shares. You buy 300 with a market order. | correct | an order inside the best level fills at the ask |
| l7-slippage | quiz[1].question | What does the order pay beyond the l6 model? | correct | an order inside the best level fills at the ask |
| l7-slippage | quiz[1].widget.options[0].text | Nothing: it fills at the best ask, which the half spread already covers. | correct | an order inside the best level fills at the ask |
| l7-slippage | quiz[1].widget.options[1].text | A square-root impact on top of the half spread | correct | an order inside the best level fills at the ask |
| l7-slippage | quiz[1].widget.options[1].why | You applied the large-order model to a tiny one. It is a fit over many trades; this order never leaves the ... | correct | an order inside the best level fills at the ask |
| l7-slippage | quiz[1].widget.options[2].text | The next level's price on part of the order | correct | an order inside the best level fills at the ask |
| l7-slippage | quiz[1].widget.options[2].why | You walked the book. 300 shares fit inside the 5,000 at the best ask. | correct | an order inside the best level fills at the ask |
| l7-slippage | quiz[1].feedback.generic | Not quite right. Does the order fit in the best level? | correct | an order inside the best level fills at the ask |
| l7-slippage | quiz[1].explain.text | All 300 shares fill at the best ask, half a spread above the mid. That is exactly what l6 charges, so there... | correct | an order inside the best level fills at the ask |
| l7-slippage | quiz[2].prose | A sale of 250,000 shares on a day that trades 1,500,000, with a 10% participation cap. | correct | recomputed (script section A) |
| l7-slippage | quiz[2].question | What does `capped_qty(-250_000, 1_500_000)` return? | correct | recomputed (script section A) |
| l7-slippage | quiz[2].widget.answer | -150000 | correct | recomputed (script section A) |
| l7-slippage | quiz[2].widget.accept | −150,000: the cap is 150,000 and the sign is kept. | correct | recomputed (script section A) |
| l7-slippage | quiz[2].widget.wrong[0].value | 150000 | correct | recomputed (script section A) |
| l7-slippage | quiz[2].widget.wrong[1].value | -100000 | correct | recomputed (script section A) |
| l7-slippage | quiz[2].feedback.generic | Not quite right. Cap the size at 10% of the volume and keep the sign. | correct | recomputed (script section A) |
| l7-slippage | quiz[2].feedback.byKey.sign | You dropped the sign. It is a sale. | correct | recomputed (script section A) |
| l7-slippage | quiz[2].feedback.byKey.left | That is what is left for tomorrow. | correct | recomputed (script section A) |
| l7-slippage | quiz[2].explain.text | The cap is $0.1 \times 1{,}500{,}000 = 150{,}000$. The sale fills that much today, with its minus sign, and... | correct | recomputed (script section A) |
| l7-slippage | quiz[3].prose | Under the square-root model an order of 10,000 shares costs £1,200 in impact. | correct | recomputed (script section A) |
| l7-slippage | quiz[3].question | What does an order of 40,000 shares in the same share cost, in £? | correct | recomputed (script section A) |
| l7-slippage | quiz[3].widget.answer | 9600 | correct | recomputed (script section A) |
| l7-slippage | quiz[3].widget.accept | £9,600: $4^{3/2} = 8$ times £1,200. | correct | recomputed (script section A) |
| l7-slippage | quiz[3].widget.wrong[0].value | 4800 | correct | recomputed (script section A) |
| l7-slippage | quiz[3].widget.wrong[1].value | 2400 | correct | recomputed (script section A) |
| l7-slippage | quiz[3].feedback.generic | Not quite right. Cost grows like $Q^{3/2}$. | correct | recomputed (script section A) |
| l7-slippage | quiz[3].feedback.byKey.linear | You scaled the cost with the size. Each share also costs more, by $\sqrt{4} = 2$. | correct | recomputed (script section A) |
| l7-slippage | quiz[3].feedback.byKey.per-share | You doubled the cost per share but forgot there are four times the shares. | correct | recomputed (script section A) |
| l7-slippage | quiz[3].explain.text | Four times the shares, each paying twice the impact: $4 \times 2 = 8$ times £1,200, £9,600. | correct | recomputed (script section A) |
| l7-slippage | screens[7].widget.tests | 13 hidden tests: the model solution passes, the starter fails | correct | grade-all --code (page grader under Pyodide); mutants in script section D |
| l7-slippage | screens[8].widget.tests | 7 hidden tests: the model solution passes, the starter fails | correct | grade-all --code (page grader under Pyodide); mutants in script section D |
| l8-catching-look-ahead | objectives[0] | Write a test that fails if the engine ever peeks at the future. | correct | lesson header |
| l8-catching-look-ahead | objectives[1] | Explain why a modest Sharpe proves nothing about look-ahead. | correct | lesson header |
| l8-catching-look-ahead | screens[0].prose | Two engines run the lookback-1 rule on `make_bars()`. Engine A holds 10,000 shares. Engine B holds $10{,}00... | correct | both engines 0.60 (engine run on make_bars() (script section B)); a constant scale leaves a Sharpe unchanged on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l8-catching-look-ahead | screens[0].widget.options[0].text | Run each on the data up to a date and on all of it, and compare the rows before that date. | correct | both engines 0.60 (engine run on make_bars() (script section B)); a constant scale leaves a Sharpe unchanged on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l8-catching-look-ahead | screens[0].widget.options[1].text | The one with the higher Sharpe peeks. | correct | both engines 0.60 (engine run on make_bars() (script section B)); a constant scale leaves a Sharpe unchanged on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l8-catching-look-ahead | screens[0].widget.options[1].why | You looked for the leak in the result. Both Sharpes are 0.60, and a small leak can leave a Sharpe ordinary. | correct | both engines 0.60 (engine run on make_bars() (script section B)); a constant scale leaves a Sharpe unchanged on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l8-catching-look-ahead | screens[0].widget.options[2].text | Neither peeks: both Sharpes are below 2. | correct | both engines 0.60 (engine run on make_bars() (script section B)); a constant scale leaves a Sharpe unchanged on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l8-catching-look-ahead | screens[0].widget.options[2].why | You trusted a Sharpe below 2. That rule catches loud leaks only; a quiet one passes it. | correct | both engines 0.60 (engine run on make_bars() (script section B)); a constant scale leaves a Sharpe unchanged on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l8-catching-look-ahead | screens[0].widget.options[3].text | Run both on a new seed and see which one fails. | correct | both engines 0.60 (engine run on make_bars() (script section B)); a constant scale leaves a Sharpe unchanged on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l8-catching-look-ahead | screens[0].widget.options[3].why | You changed the data. A leaky engine runs happily on any seed; it just keeps peeking. | correct | both engines 0.60 (engine run on make_bars() (script section B)); a constant scale leaves a Sharpe unchanged on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l8-catching-look-ahead | screens[0].hints[0].text | Which engine's past would change if the future changed? | correct | both engines 0.60 (engine run on make_bars() (script section B)); a constant scale leaves a Sharpe unchanged on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l8-catching-look-ahead | screens[0].hints[1].text | B's vol is computed over the whole series, including the years after each trade. | correct | both engines 0.60 (engine run on make_bars() (script section B)); a constant scale leaves a Sharpe unchanged on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l8-catching-look-ahead | screens[0].hints[2].text | Cut the data: an honest engine's early rows cannot depend on rows that are not there. | correct | both engines 0.60 (engine run on make_bars() (script section B)); a constant scale leaves a Sharpe unchanged on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l8-catching-look-ahead | screens[0].feedback.generic | Not quite right. Both results look the same, so the test must change the data, not read the result. | correct | both engines 0.60 (engine run on make_bars() (script section B)); a constant scale leaves a Sharpe unchanged on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l8-catching-look-ahead | screens[0].explain.text | B's vol uses every close in five years, so its size in 2019 depends on prices from 2023. Its Sharpe is the ... | correct | both engines 0.60 (engine run on make_bars() (script section B)); a constant scale leaves a Sharpe unchanged on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l8-catching-look-ahead | screens[1].prose | Start with a loud leak. Engine C signs tomorrow's return: `np.sign(close.shift(-1) / close - 1)`. We run it... | correct | table rows reproduced (engine run on make_bars() (script section B)); row 600 is Tuesday 20 April 2021 |
| l8-catching-look-ahead | screens[1].widget.answer | ["r4"] | correct | table rows reproduced (engine run on make_bars() (script section B)); row 600 is Tuesday 20 April 2021 |
| l8-catching-look-ahead | screens[1].hints[0].text | Compare the target columns, then the shares columns. | correct | table rows reproduced (engine run on make_bars() (script section B)); row 600 is Tuesday 20 April 2021 |
| l8-catching-look-ahead | screens[1].feedback.generic | Not quite right. Compare the two target columns and the two shares columns row by row. | correct | table rows reproduced (engine run on make_bars() (script section B)); row 600 is Tuesday 20 April 2021 |
| l8-catching-look-ahead | screens[1].feedback.byKey.r1 | Thursday's targets agree: both runs saw Friday's close. Its shares agree too. | correct | table rows reproduced (engine run on make_bars() (script section B)); row 600 is Tuesday 20 April 2021 |
| l8-catching-look-ahead | screens[1].feedback.byKey.r0 | Wednesday agrees in both columns. | correct | table rows reproduced (engine run on make_bars() (script section B)); row 600 is Tuesday 20 April 2021 |
| l8-catching-look-ahead | screens[1].feedback.byKey.r2 | Friday agrees in both columns. | correct | table rows reproduced (engine run on make_bars() (script section B)); row 600 is Tuesday 20 April 2021 |
| l8-catching-look-ahead | screens[1].feedback.byKey.r3 | Monday agrees in both columns. | correct | table rows reproduced (engine run on make_bars() (script section B)); row 600 is Tuesday 20 April 2021 |
| l8-catching-look-ahead | screens[1].explain.text | On 20 April the full run reads 21 April's close and targets 10,000; the cut run has no 21 April, so it targ... | correct | table rows reproduced (engine run on make_bars() (script section B)); row 600 is Tuesday 20 April 2021 |
| l8-catching-look-ahead | screens[2].prose | What you just did is a **look-ahead check**: run the engine on the data before a cut and on all of it. An h... | correct | Sharpe 9.78 (engine run on make_bars() (script section B)); a target on row t fills on row t + 1 |
| l8-catching-look-ahead | screens[2].widget.options[0].text | The leaky target on 20 April fills at the next open, 21 April, after the cut. | correct | Sharpe 9.78 (engine run on make_bars() (script section B)); a target on row t fills on row t + 1 |
| l8-catching-look-ahead | screens[2].widget.options[1].text | The leak is too small to move equity. | correct | Sharpe 9.78 (engine run on make_bars() (script section B)); a target on row t fills on row t + 1 |
| l8-catching-look-ahead | screens[2].widget.options[1].why | You judged it by size. Engine C's Sharpe is 9.78; the leak is huge, it just shows up a row later. | correct | Sharpe 9.78 (engine run on make_bars() (script section B)); a target on row t fills on row t + 1 |
| l8-catching-look-ahead | screens[2].widget.options[2].text | The difference is lost in rounding. | correct | Sharpe 9.78 (engine run on make_bars() (script section B)); a target on row t fills on row t + 1 |
| l8-catching-look-ahead | screens[2].widget.options[2].why | You blamed rounding. The targets differ by 10,000 shares, not by a fraction. | correct | Sharpe 9.78 (engine run on make_bars() (script section B)); a target on row t fills on row t + 1 |
| l8-catching-look-ahead | screens[2].widget.options[3].text | The check should have used noise instead. | correct | Sharpe 9.78 (engine run on make_bars() (script section B)); a target on row t fills on row t + 1 |
| l8-catching-look-ahead | screens[2].widget.options[3].why | You switched tests. Noise after the cut would change the same row, and the shares would still agree. | correct | Sharpe 9.78 (engine run on make_bars() (script section B)); a target on row t fills on row t + 1 |
| l8-catching-look-ahead | screens[2].hints[0].text | When does a target decided on 20 April become shares? | correct | Sharpe 9.78 (engine run on make_bars() (script section B)); a target on row t fills on row t + 1 |
| l8-catching-look-ahead | screens[2].hints[1].text | Orders fill at the next open (l5). | correct | Sharpe 9.78 (engine run on make_bars() (script section B)); a target on row t fills on row t + 1 |
| l8-catching-look-ahead | screens[2].hints[2].text | The shares move on 21 April, which the cut run never reaches. | correct | Sharpe 9.78 (engine run on make_bars() (script section B)); a target on row t fills on row t + 1 |
| l8-catching-look-ahead | screens[2].feedback.generic | Not quite right. Ask on which row the 20 April target turns into shares. | correct | Sharpe 9.78 (engine run on make_bars() (script section B)); a target on row t fills on row t + 1 |
| l8-catching-look-ahead | screens[2].explain.text | A decision on row $t$ becomes shares on row $t+1$. At the cut, that row is not there. So the check must com... | correct | Sharpe 9.78 (engine run on make_bars() (script section B)); a target on row t fills on row t + 1 |
| l8-catching-look-ahead | screens[3].prose | A second form of the check keeps the rows after the cut but replaces their prices with seeded noise; the fi... | correct | vol 1.218% and 1.228%, targets 4,106 and 4,070 (engine run on make_bars() (script section B)); validation l10 checked |
| l8-catching-look-ahead | screens[3].widget.options[0].text | Its scale uses the vol of the whole series, so every day's size depends on the future. | correct | vol 1.218% and 1.228%, targets 4,106 and 4,070 (engine run on make_bars() (script section B)); validation l10 checked |
| l8-catching-look-ahead | screens[3].widget.options[1].text | It reads tomorrow's close, like engine C. | correct | vol 1.218% and 1.228%, targets 4,106 and 4,070 (engine run on make_bars() (script section B)); validation l10 checked |
| l8-catching-look-ahead | screens[3].widget.options[1].why | You took B for C. C changes only the last row; B uses one number from every row. | correct | vol 1.218% and 1.228%, targets 4,106 and 4,070 (engine run on make_bars() (script section B)); validation l10 checked |
| l8-catching-look-ahead | screens[3].widget.options[2].text | It charges costs differently in the two runs. | correct | vol 1.218% and 1.228%, targets 4,106 and 4,070 (engine run on make_bars() (script section B)); validation l10 checked |
| l8-catching-look-ahead | screens[3].widget.options[2].why | You looked at costs. Neither run charges any; the targets differ before any fill. | correct | vol 1.218% and 1.228%, targets 4,106 and 4,070 (engine run on make_bars() (script section B)); validation l10 checked |
| l8-catching-look-ahead | screens[3].widget.options[3].text | The cut run is wrong, not the engine. | correct | vol 1.218% and 1.228%, targets 4,106 and 4,070 (engine run on make_bars() (script section B)); validation l10 checked |
| l8-catching-look-ahead | screens[3].widget.options[3].why | You trusted the full run. The cut run sees only what was known then: it is the honest one. | correct | vol 1.218% and 1.228%, targets 4,106 and 4,070 (engine run on make_bars() (script section B)); validation l10 checked |
| l8-catching-look-ahead | screens[3].hints[0].text | Compare 4,106 and 4,070 with the scale $0.005 / \text{vol}$. | correct | vol 1.218% and 1.228%, targets 4,106 and 4,070 (engine run on make_bars() (script section B)); validation l10 checked |
| l8-catching-look-ahead | screens[3].hints[1].text | Over five years vol is 1.218%; over the first 600 rows it is 1.228%. | correct | vol 1.218% and 1.228%, targets 4,106 and 4,070 (engine run on make_bars() (script section B)); validation l10 checked |
| l8-catching-look-ahead | screens[3].hints[2].text | Each target uses a vol computed from rows that include the future. | correct | vol 1.218% and 1.228%, targets 4,106 and 4,070 (engine run on make_bars() (script section B)); validation l10 checked |
| l8-catching-look-ahead | screens[3].feedback.generic | Not quite right. Look at what the targets are scaled by. | correct | vol 1.218% and 1.228%, targets 4,106 and 4,070 (engine run on make_bars() (script section B)); validation l10 checked |
| l8-catching-look-ahead | screens[3].explain.text | Five years give vol 1.218% and a size of 4,106; 600 rows give 1.228% and 4,070. Every target before the cut... | correct | vol 1.218% and 1.228%, targets 4,106 and 4,070 (engine run on make_bars() (script section B)); validation l10 checked |
| l8-catching-look-ahead | screens[4].prose | Now both forms in one function. `run(bars)` returns a DataFrame: one row per bar, columns `target`, `shares... | correct | mutants through the page grader (script section D) |
| l8-catching-look-ahead | screens[4].widget.how | Check runs 7 hidden tests on `make_bars(500)`: the honest engine with and without costs (True at cuts 100, ... | imprecise | mutants through the page grader (script section D): a check that never runs the noisy form passes all 7 tests |
| l8-catching-look-ahead | screens[4].hints[0].text | Three runs: all the data, the data before the cut, and the noisy data. | correct | mutants through the page grader (script section D) |
| l8-catching-look-ahead | screens[4].hints[1].text | `part = run(bars.iloc[:cut])` and `noisy = run(noise_after(bars, cut)).iloc[:cut]`. | correct | mutants through the page grader (script section D) |
| l8-catching-look-ahead | screens[4].hints[2].text | `same` is `a.shape == b.shape and np.allclose(a.to_numpy(float), b.to_numpy(float), rtol=0, atol=1e-9)`. | correct | mutants through the page grader (script section D) |
| l8-catching-look-ahead | screens[4].feedback.generic | Not quite right. Read the first failing case: it names the engine your check misjudged. | correct | mutants through the page grader (script section D) |
| l8-catching-look-ahead | screens[4].feedback.byKey.test-1 | The honest engine failed your check. Compare only the first `cut` rows of each run. | correct | mutants through the page grader (script section D) |
| l8-catching-look-ahead | screens[4].feedback.byKey.test-2 | Engine C passed. Compare every column, the targets included. | correct | mutants through the page grader (script section D) |
| l8-catching-look-ahead | screens[4].feedback.byKey.test-3 | Engine B passed. Compare every row before the cut, to within 1e-9. | wrong | mutants through the page grader (script section D): a loose tolerance (rtol 0.05) passes all 7 tests, because the noisy run still moves engine B by more |
| l8-catching-look-ahead | screens[4].feedback.byKey.test-7 | An engine with a row missing passed. Check that the shapes match before the values. | correct | mutants through the page grader (script section D) |
| l8-catching-look-ahead | screens[4].explain.text | `rtol=0` makes the tolerance absolute: 1e-9 of a share or a pound. The shape check stops a short output pas... | correct | mutants through the page grader (script section D) |
| l8-catching-look-ahead | screens[5].prose | A colleague's test runs the check once per engine, with `cut = len(bars)`. It passes on all three, engine C... | correct | with cut = len(bars) the two frames are the same frame |
| l8-catching-look-ahead | screens[5].widget.options[0].text | With nothing after the cut, both runs see the same data, so even a leak agrees. | correct | with cut = len(bars) the two frames are the same frame |
| l8-catching-look-ahead | screens[5].widget.options[1].text | Engine C was fixed since the last screen. | correct | with cut = len(bars) the two frames are the same frame |
| l8-catching-look-ahead | screens[5].widget.options[1].why | You assumed the engine changed. It did not; the test cannot see it at this cut. | correct | with cut = len(bars) the two frames are the same frame |
| l8-catching-look-ahead | screens[5].widget.options[2].text | The noise was too weak to matter. | correct | with cut = len(bars) the two frames are the same frame |
| l8-catching-look-ahead | screens[5].widget.options[2].why | You blamed the noise. At `len(bars)` there are no rows after the cut to replace. | correct | with cut = len(bars) the two frames are the same frame |
| l8-catching-look-ahead | screens[5].widget.options[3].text | It got lucky with the seed. | correct | with cut = len(bars) the two frames are the same frame |
| l8-catching-look-ahead | screens[5].widget.options[3].why | You blamed chance. At the last row, any engine passes every time. | correct | with cut = len(bars) the two frames are the same frame |
| l8-catching-look-ahead | screens[5].hints[0].text | What is after the cut when `cut = len(bars)`? | correct | with cut = len(bars) the two frames are the same frame |
| l8-catching-look-ahead | screens[5].hints[1].text | Nothing, so the cut run and the full run read the same frame. | correct | with cut = len(bars) the two frames are the same frame |
| l8-catching-look-ahead | screens[5].hints[2].text | Cut in the middle, at several places. | correct | with cut = len(bars) the two frames are the same frame |
| l8-catching-look-ahead | screens[5].feedback.generic | Not quite right. Ask what each run can see when the cut is at the end. | correct | with cut = len(bars) the two frames are the same frame |
| l8-catching-look-ahead | screens[5].explain.text | At the last row nothing is hidden, and at the first nothing is compared. Both pass trivially. Cut at severa... | imprecise | at cut 0 the course engines raise IndexError on the empty frame (script B); "pass trivially" needs an engine that accepts no rows |
| l8-catching-look-ahead | screens[6].prose | Another colleague guards against look-ahead with a test that the Sharpe is below 2, the course's rule. It p... | correct | López de Prado, AFML ch. 11 (backtesting pitfalls): a plausible Sharpe does not prove an honest backtest; engine B 0.60 (engine run on make_bars() (script section B)) |
| l8-catching-look-ahead | screens[6].widget.options[0].text | Nothing about look-ahead: B leaks yet reports an ordinary 0.60. | correct | López de Prado, AFML ch. 11 (backtesting pitfalls): a plausible Sharpe does not prove an honest backtest; engine B 0.60 (engine run on make_bars() (script section B)) |
| l8-catching-look-ahead | screens[6].widget.options[1].text | B has no look-ahead, because its Sharpe is below 2. | correct | López de Prado, AFML ch. 11 (backtesting pitfalls): a plausible Sharpe does not prove an honest backtest; engine B 0.60 (engine run on make_bars() (script section B)) |
| l8-catching-look-ahead | screens[6].widget.options[1].why | You read a modest Sharpe as proof of honesty. B's leak only rescales its positions, so its Sharpe barely mo... | correct | López de Prado, AFML ch. 11 (backtesting pitfalls): a plausible Sharpe does not prove an honest backtest; engine B 0.60 (engine run on make_bars() (script section B)) |
| l8-catching-look-ahead | screens[6].widget.options[2].text | B leaks, but too little to matter. | correct | López de Prado, AFML ch. 11 (backtesting pitfalls): a plausible Sharpe does not prove an honest backtest; engine B 0.60 (engine run on make_bars() (script section B)) |
| l8-catching-look-ahead | screens[6].widget.options[2].why | You judged the leak by its effect today. On real data a full-sample scale can hide a regime the strategy ne... | correct | López de Prado, AFML ch. 11 (backtesting pitfalls): a plausible Sharpe does not prove an honest backtest; engine B 0.60 (engine run on make_bars() (script section B)) |
| l8-catching-look-ahead | screens[6].widget.options[3].text | The bar should be 1 instead of 2. | correct | López de Prado, AFML ch. 11 (backtesting pitfalls): a plausible Sharpe does not prove an honest backtest; engine B 0.60 (engine run on make_bars() (script section B)) |
| l8-catching-look-ahead | screens[6].widget.options[3].why | You tightened the threshold. A leak can produce any Sharpe; no threshold separates them. | correct | López de Prado, AFML ch. 11 (backtesting pitfalls): a plausible Sharpe does not prove an honest backtest; engine B 0.60 (engine run on make_bars() (script section B)) |
| l8-catching-look-ahead | screens[6].hints[0].text | What Sharpe did engine B report on the first screen? | correct | López de Prado, AFML ch. 11 (backtesting pitfalls): a plausible Sharpe does not prove an honest backtest; engine B 0.60 (engine run on make_bars() (script section B)) |
| l8-catching-look-ahead | screens[6].hints[1].text | 0.60, the same as the honest engine. | correct | López de Prado, AFML ch. 11 (backtesting pitfalls): a plausible Sharpe does not prove an honest backtest; engine B 0.60 (engine run on make_bars() (script section B)) |
| l8-catching-look-ahead | screens[6].hints[2].text | A Sharpe test can flag a loud leak, never prove there is none. | correct | López de Prado, AFML ch. 11 (backtesting pitfalls): a plausible Sharpe does not prove an honest backtest; engine B 0.60 (engine run on make_bars() (script section B)) |
| l8-catching-look-ahead | screens[6].feedback.generic | Not quite right. Recall engine B's Sharpe. | correct | López de Prado, AFML ch. 11 (backtesting pitfalls): a plausible Sharpe does not prove an honest backtest; engine B 0.60 (engine run on make_bars() (script section B)) |
| l8-catching-look-ahead | screens[6].feedback.byKey.clean | You read a Sharpe below 2 as proof of honesty. B leaks and still reports 0.60. | correct | López de Prado, AFML ch. 11 (backtesting pitfalls): a plausible Sharpe does not prove an honest backtest; engine B 0.60 (engine run on make_bars() (script section B)) |
| l8-catching-look-ahead | screens[6].feedback.byKey.small | You judged the leak by today's effect. A test must say whether the engine reads the future, not how much it... | correct | López de Prado, AFML ch. 11 (backtesting pitfalls): a plausible Sharpe does not prove an honest backtest; engine B 0.60 (engine run on make_bars() (script section B)) |
| l8-catching-look-ahead | screens[6].feedback.byKey.raise | You tightened the threshold. A leak can give any Sharpe, so no threshold proves its absence. | correct | López de Prado, AFML ch. 11 (backtesting pitfalls): a plausible Sharpe does not prove an honest backtest; engine B 0.60 (engine run on make_bars() (script section B)) |
| l8-catching-look-ahead | screens[6].explain.text | Engine B's leak changes its size, not its direction, so its Sharpe stays at 0.60. A threshold test catches ... | correct | López de Prado, AFML ch. 11 (backtesting pitfalls): a plausible Sharpe does not prove an honest backtest; engine B 0.60 (engine run on make_bars() (script section B)) |
| l8-catching-look-ahead | screens[7].prose | Put the check in the project's `tests/` folder. Write two pytest tests that call `lookahead_check` at sever... | correct | mutants through the page grader (script section D) (native harness: the pytest widget does not run in node) |
| l8-catching-look-ahead | screens[7].widget.how | Check runs 7 hidden tests. The first runs your tests on the honest engines: they must pass. Tests 2 to 6 sw... | correct | mutants through the page grader (script section D) (native harness: the pytest widget does not run in node) |
| l8-catching-look-ahead | screens[7].hints[0].text | Each test is a loop over cuts with one `assert` inside. | correct | mutants through the page grader (script section D) (native harness: the pytest widget does not run in node) |
| l8-catching-look-ahead | screens[7].hints[1].text | Use the module's names `engine` and `engine_with_costs`, so the hidden checks can swap them. | correct | mutants through the page grader (script section D) (native harness: the pytest widget does not run in node) |
| l8-catching-look-ahead | screens[7].hints[2].text | `for cut in (100, 200, 300): assert lookahead_check(engine, bars, cut)`. | correct | mutants through the page grader (script section D) (native harness: the pytest widget does not run in node) |
| l8-catching-look-ahead | screens[7].feedback.generic | Not quite right. Read the first failing check: it names the engine your tests let through. | correct | mutants through the page grader (script section D) (native harness: the pytest widget does not run in node) |
| l8-catching-look-ahead | screens[7].feedback.byKey.test-1 | Your tests fail on the honest engines. Check the cuts are inside the data. | correct | mutants through the page grader (script section D) (native harness: the pytest widget does not run in node) |
| l8-catching-look-ahead | screens[7].feedback.byKey.test-2 | Engine C passed your tests. Use cuts in the middle of the data, not at its ends. | correct | mutants through the page grader (script section D) (native harness: the pytest widget does not run in node) |
| l8-catching-look-ahead | screens[7].feedback.byKey.test-3 | Engine B passed your tests. Call `lookahead_check`, which compares every row. | correct | mutants through the page grader (script section D) (native harness: the pytest widget does not run in node) |
| l8-catching-look-ahead | screens[7].feedback.byKey.test-5 | A leaky engine with costs passed. Your second test should check `engine_with_costs`. | correct | mutants through the page grader (script section D) (native harness: the pytest widget does not run in node) |
| l8-catching-look-ahead | screens[7].feedback.byKey.test-7 | Write both test functions, each named `test_...`. | correct | mutants through the page grader (script section D) (native harness: the pytest widget does not run in node) |
| l8-catching-look-ahead | screens[7].feedback.byKey.error | Your code stopped before the tests ran. Read the error below the editor. | correct | mutants through the page grader (script section D) (native harness: the pytest widget does not run in node) |
| l8-catching-look-ahead | screens[7].explain.text | Using the names `engine` and `engine_with_costs` makes the tests about the engine, not about one function. ... | correct | mutants through the page grader (script section D) (native harness: the pytest widget does not run in node) |
| l8-catching-look-ahead | screens[8].prose | Both forms test one property. Write the engine as a function $f$ of the bars $x_1, \dots, x_n$, giving rows... | correct | the property constrains which rows are read, not the fill price |
| l8-catching-look-ahead | screens[8].widget.options[0].text | No: it reads only rows up to $t$, so it passes, though its fills are still too good. | correct | the property constrains which rows are read, not the fill price |
| l8-catching-look-ahead | screens[8].widget.options[1].text | Yes: a same-close fill is look-ahead, so the check fails it. | correct | the property constrains which rows are read, not the fill price |
| l8-catching-look-ahead | screens[8].widget.options[1].why | You expected the check to catch every timing error. This one uses no future rows; l5's fill rule, not this ... | correct | the property constrains which rows are read, not the fill price |
| l8-catching-look-ahead | screens[8].widget.options[2].text | Only at some cuts. | correct | the property constrains which rows are read, not the fill price |
| l8-catching-look-ahead | screens[8].widget.options[2].why | You treated it as a late leak. It reads nothing after row $t$ at any cut. | correct | the property constrains which rows are read, not the fill price |
| l8-catching-look-ahead | screens[8].feedback.generic | Not quite right. Does a same-close fill read any row after $t$? | correct | the property constrains which rows are read, not the fill price |
| l8-catching-look-ahead | screens[8].explain.text | The property is about which rows a decision reads. A fill at the signal's close reads row $t$ only, so it p... | correct | the property constrains which rows are read, not the fill price |
| l8-catching-look-ahead | screens[9].prose | In the project repository the two tests live in `tests/test_lookahead.py` and run on every push (`pytest` l... | correct | pytest l12 and git l10 checked |
| l8-catching-look-ahead | screens[9].widget.options[0].text | A test cuts the data at several dates and replaces the future with noise, on every push | correct | pytest l12 and git l10 checked |
| l8-catching-look-ahead | screens[9].widget.options[1].text | Its Sharpe is below 2, so it cannot be peeking at the future | correct | pytest l12 and git l10 checked |
| l8-catching-look-ahead | screens[9].widget.options[1].why | You offered the Sharpe as proof. Engine B leaked at 0.60. | correct | pytest l12 and git l10 checked |
| l8-catching-look-ahead | screens[9].widget.options[2].text | I was careful to use `shift(1)` everywhere in the code | correct | pytest l12 and git l10 checked |
| l8-catching-look-ahead | screens[9].widget.options[2].why | You offered care instead of a test. One missed shift is a typo away, which is why the check exists. | correct | pytest l12 and git l10 checked |
| l8-catching-look-ahead | screens[9].widget.options[3].text | It is impossible to know without seeing live results | correct | pytest l12 and git l10 checked |
| l8-catching-look-ahead | screens[9].widget.options[3].why | You gave up too soon. You cannot prove every bug absent, but this property you can test directly. | correct | pytest l12 and git l10 checked |
| l8-catching-look-ahead | screens[9].hints[0].text | What would convince a sceptic who has not read your code? | correct | pytest l12 and git l10 checked |
| l8-catching-look-ahead | screens[9].hints[1].text | A test that changes the future and shows the past does not move. | correct | pytest l12 and git l10 checked |
| l8-catching-look-ahead | screens[9].hints[2].text | Name the test, how it cuts, and when it runs. | correct | pytest l12 and git l10 checked |
| l8-catching-look-ahead | screens[9].feedback.generic | Not quite right. Pick the answer a sceptic could check for themselves. | correct | pytest l12 and git l10 checked |
| l8-catching-look-ahead | screens[9].explain.text | The honest answer names a test anyone can rerun. A complete one also says what it does not cover: the fill ... | correct | pytest l12 and git l10 checked |
| l8-catching-look-ahead | summary.ideas[0] | Cut the data: an honest engine's rows before the cut are identical whether or not the later rows exist, or ... | correct | restates screens 1 to 6 |
| l8-catching-look-ahead | summary.ideas[1] | Compare every column, the decisions included: a leak at the cut shows in the target a row before it reaches... | correct | restates screens 1 to 6 |
| l8-catching-look-ahead | summary.ideas[2] | A Sharpe below 2 proves nothing: a full-sample scaling leak reports an ordinary 0.60. The check runs in `te... | correct | restates screens 1 to 6 |
| l8-catching-look-ahead | summary.formula.name | No look-ahead | correct | restates screens 1 to 6 |
| l8-catching-look-ahead | summary.formula.tex | f(x_{1:c}) = f(x_{1:n})_{1:c} \quad \text{for every } 1 < c < n | correct | restates screens 1 to 6 |
| l8-catching-look-ahead | summary.formula.note | And the same with the rows after $c$ replaced by noise. | correct | restates screens 1 to 6 |
| l8-catching-look-ahead | summary.trap | Testing that the Sharpe is not too high. A quiet leak, such as a full-sample volatility, leaves the Sharpe ... | correct | restates screens 1 to 6 |
| l8-catching-look-ahead | quiz[0].prose | An engine fills at the next open. Its signal on row $t$ reads the close of row $t + 1$. | correct | the order from row c - 1 fills on row c |
| l8-catching-look-ahead | quiz[0].question | At a cut $c$, which column of row $c - 1$ shows the leak? | correct | the order from row c - 1 fills on row c |
| l8-catching-look-ahead | quiz[0].widget.options[0].text | The target | correct | the order from row c - 1 fills on row c |
| l8-catching-look-ahead | quiz[0].widget.options[1].text | The equity | correct | the order from row c - 1 fills on row c |
| l8-catching-look-ahead | quiz[0].widget.options[1].why | You looked at the result. The order from row $c - 1$ fills on row $c$, after the cut. | correct | the order from row c - 1 fills on row c |
| l8-catching-look-ahead | quiz[0].widget.options[2].text | None: the leak is invisible | correct | the order from row c - 1 fills on row c |
| l8-catching-look-ahead | quiz[0].widget.options[2].why | You missed the decision column. The target on row $c - 1$ differs between the runs. | correct | the order from row c - 1 fills on row c |
| l8-catching-look-ahead | quiz[0].feedback.generic | Not quite right. Which column is decided on row $c - 1$ itself? | correct | the order from row c - 1 fills on row c |
| l8-catching-look-ahead | quiz[0].explain.text | The target on row $c - 1$ reads row $c$, which the cut run lacks. Its fill lands on row $c$, outside the co... | correct | the order from row c - 1 fills on row c |
| l8-catching-look-ahead | quiz[1].prose | Four bugs in four engines. | correct | only reads of later rows change earlier rows under a cut |
| l8-catching-look-ahead | quiz[1].widget.options[0].text | A signal from `close.shift(-1)` | correct | only reads of later rows change earlier rows under a cut |
| l8-catching-look-ahead | quiz[1].widget.options[1].text | A signal from `rolling(5, center=True).mean()` | correct | only reads of later rows change earlier rows under a cut |
| l8-catching-look-ahead | quiz[1].widget.options[2].text | Costs added to cash instead of taken off | correct | only reads of later rows change earlier rows under a cut |
| l8-catching-look-ahead | quiz[1].widget.options[2].why | You treated a cost bug as look-ahead. It reads no future rows, so the check passes it. | correct | only reads of later rows change earlier rows under a cut |
| l8-catching-look-ahead | quiz[1].widget.options[3].text | Fills at the close of the signal bar | correct | only reads of later rows change earlier rows under a cut |
| l8-catching-look-ahead | quiz[1].widget.options[3].why | You treated a bad fill as look-ahead. It reads only row $t$, so the check passes it. | correct | only reads of later rows change earlier rows under a cut |
| l8-catching-look-ahead | quiz[1].feedback.generic | Not quite right. Ask which bugs read a row after $t$. | correct | only reads of later rows change earlier rows under a cut |
| l8-catching-look-ahead | quiz[1].explain.text | A shifted or centred window reads rows after $t$, so cutting the data changes earlier rows. A wrong cost si... | correct | only reads of later rows change earlier rows under a cut |
| l8-catching-look-ahead | quiz[2].prose | A test runs `lookahead_check(engine, bars, 0)`. | correct | an empty comparison |
| l8-catching-look-ahead | quiz[2].widget.options[0].text | Nothing: it compares no rows | correct | an empty comparison |
| l8-catching-look-ahead | quiz[2].widget.options[1].text | Every leak, since every row is after the cut | correct | an empty comparison |
| l8-catching-look-ahead | quiz[2].widget.options[1].why | You counted the rows after the cut. The check compares the rows before it, and there are none. | correct | an empty comparison |
| l8-catching-look-ahead | quiz[2].widget.options[2].text | Leaks in the first row only | correct | an empty comparison |
| l8-catching-look-ahead | quiz[2].widget.options[2].why | With `cut = 0`, even the first row is outside the comparison. | correct | an empty comparison |
| l8-catching-look-ahead | quiz[2].feedback.generic | Not quite right. How many rows lie before the cut? | correct | an empty comparison |
| l8-catching-look-ahead | quiz[2].explain.text | With the cut at 0 there are no rows to compare, so it always passes. Cuts belong in the middle of the data. | imprecise | lookahead_check(honest_engine, bars, 0) raises IndexError (script B), so it does not "always pass" |
| l8-catching-look-ahead | screens[4].widget.tests | 7 hidden tests: the model solution passes, the starter fails | correct | grade-all --code (page grader under Pyodide); mutants in script section D |
| l8-catching-look-ahead | screens[7].widget.tests | 7 hidden tests: the model solution passes, the starter fails | correct | grade-all --code (page grader under Pyodide); mutants in script section D |
| l9-sharpe | objectives[0] | Compute an annualised Sharpe ratio correctly. | correct | lesson header |
| l9-sharpe | objectives[1] | Say how far one year of data can be trusted. | correct | lesson header |
| l9-sharpe | screens[0].prose | Two rules ran through our engine on `make_bars()`, five years of seeded daily bars, each from £1m. Rule A i... | correct | both end at £1.16m; drawdowns 23.1% and 14.5%; vol 15.5% and 10.4% (engine run on make_bars() (script section B)) |
| l9-sharpe | screens[0].widget.options[0].text | B: it reached the same place with smaller swings. | correct | both end at £1.16m; drawdowns 23.1% and 14.5%; vol 15.5% and 10.4% (engine run on make_bars() (script section B)) |
| l9-sharpe | screens[0].widget.options[1].text | A: it traded more, so its result rests on more trades. | correct | both end at £1.16m; drawdowns 23.1% and 14.5%; vol 15.5% and 10.4% (engine run on make_bars() (script section B)) |
| l9-sharpe | screens[0].widget.options[1].why | Trading more does not make a result more reliable. Look at how far A fell on the way. | correct | both end at £1.16m; drawdowns 23.1% and 14.5%; vol 15.5% and 10.4% (engine run on make_bars() (script section B)) |
| l9-sharpe | screens[0].widget.options[2].text | Neither: the same final value means the same quality. | correct | both end at £1.16m; drawdowns 23.1% and 14.5%; vol 15.5% and 10.4% (engine run on make_bars() (script section B)) |
| l9-sharpe | screens[0].widget.options[2].why | The final value hides the path. A fell 23% from its peak at one point; B never fell more than 14.5%. | correct | both end at £1.16m; drawdowns 23.1% and 14.5%; vol 15.5% and 10.4% (engine run on make_bars() (script section B)) |
| l9-sharpe | screens[0].widget.options[3].text | A: bigger swings show it took more opportunities. | correct | both end at £1.16m; drawdowns 23.1% and 14.5%; vol 15.5% and 10.4% (engine run on make_bars() (script section B)) |
| l9-sharpe | screens[0].widget.options[3].why | Bigger swings are risk you carried. Here they bought no extra return. | correct | both end at £1.16m; drawdowns 23.1% and 14.5%; vol 15.5% and 10.4% (engine run on make_bars() (script section B)) |
| l9-sharpe | screens[0].hints[0].text | Both end in the same place. What else differs between the lines? | correct | both end at £1.16m; drawdowns 23.1% and 14.5%; vol 15.5% and 10.4% (engine run on make_bars() (script section B)) |
| l9-sharpe | screens[0].hints[1].text | Compare how far each line drops from its highs. | correct | both end at £1.16m; drawdowns 23.1% and 14.5%; vol 15.5% and 10.4% (engine run on make_bars() (script section B)) |
| l9-sharpe | screens[0].hints[2].text | Same return, less risk along the way: pick the steadier line. | correct | both end at £1.16m; drawdowns 23.1% and 14.5%; vol 15.5% and 10.4% (engine run on make_bars() (script section B)) |
| l9-sharpe | screens[0].feedback.generic | Not quite right. Same end point, so compare the paths. | correct | both end at £1.16m; drawdowns 23.1% and 14.5%; vol 15.5% and 10.4% (engine run on make_bars() (script section B)) |
| l9-sharpe | screens[0].explain.text | Both turned £1m into £1.16m. A's daily returns had an annual volatility of 15.5%, B's 10.4%. Return per uni... | correct | both end at £1.16m; drawdowns 23.1% and 14.5%; vol 15.5% and 10.4% (engine run on make_bars() (script section B)) |
| l9-sharpe | screens[1].prose | Ten daily returns of one strategy. Leverage multiplies every return: twice the position, twice the gain or ... | correct | mean and sd both scale with leverage |
| l9-sharpe | screens[1].question | As leverage goes from 1 to 3, what happens to mean ÷ sd? | correct | mean and sd both scale with leverage |
| l9-sharpe | screens[1].widget.options[0].text | It stays the same | correct | mean and sd both scale with leverage |
| l9-sharpe | screens[1].widget.options[1].text | It triples | correct | mean and sd both scale with leverage |
| l9-sharpe | screens[1].widget.options[1].why | You tripled the mean, but the sd tripled too. Divide the caption's two numbers at 1 and at 3. | correct | mean and sd both scale with leverage |
| l9-sharpe | screens[1].widget.options[2].text | It falls to a third | correct | mean and sd both scale with leverage |
| l9-sharpe | screens[1].widget.options[2].why | Leverage scales the mean up, not down. Both numbers grow by the same factor. | correct | mean and sd both scale with leverage |
| l9-sharpe | screens[1].widget.options[3].text | It grows by $\sqrt{3}$ | correct | mean and sd both scale with leverage |
| l9-sharpe | screens[1].widget.options[3].why | That is how the sd grows with time, not with leverage. Here both grow by exactly 3. | correct | mean and sd both scale with leverage |
| l9-sharpe | screens[1].hints[0].text | Read the mean and the sd at leverage 1, then at 3. | correct | mean and sd both scale with leverage |
| l9-sharpe | screens[1].hints[1].text | Divide each pair. Day 3 shows the scaling: 0.8 becomes 2.4. | correct | mean and sd both scale with leverage |
| l9-sharpe | screens[1].feedback.generic | Not quite right. Divide the mean by the sd at two leverages. | correct | mean and sd both scale with leverage |
| l9-sharpe | screens[1].explain.text | At 1 the ratio is $0.150 / 0.455 = 0.33$; at 3 it is $0.450 / 1.366 = 0.33$. Leverage changes the size of t... | correct | mean and sd both scale with leverage |
| l9-sharpe | screens[2].prose | That ratio, the mean return over its standard deviation, is the **Sharpe ratio**. Compute it for these ten ... | imprecise | Sharpe (1994), The Sharpe Ratio: the ratio is defined on returns in excess of the risk-free rate; the screen defines it on raw returns and only the summary note says the rate is taken as 0 |
| l9-sharpe | screens[2].widget.rows[0][1].answer | 0.15 | correct | Sharpe (1994), The Sharpe Ratio; sample sd with n - 1; recomputed (script section A) |
| l9-sharpe | screens[2].widget.rows[1][1].answer | 0.4552 | correct | Sharpe (1994), The Sharpe Ratio; sample sd with n - 1; recomputed (script section A) |
| l9-sharpe | screens[2].widget.rows[2][1].answer | 0.3295 | correct | Sharpe (1994), The Sharpe Ratio; sample sd with n - 1; recomputed (script section A) |
| l9-sharpe | screens[2].hints[0].text | The ten returns add to 1.5. | correct | Sharpe (1994), The Sharpe Ratio; sample sd with n - 1; recomputed (script section A) |
| l9-sharpe | screens[2].hints[1].text | The sd is $\sqrt{1.865 / 9}$. | correct | Sharpe (1994), The Sharpe Ratio; sample sd with n - 1; recomputed (script section A) |
| l9-sharpe | screens[2].hints[2].text | Mean 0.15, sd 0.4552, ratio $0.15 / 0.4552$. | correct | Sharpe (1994), The Sharpe Ratio; sample sd with n - 1; recomputed (script section A) |
| l9-sharpe | screens[2].feedback.generic | Not quite right. The mean is the sum over 10; the sd divides 1.865 by 9, then takes the root. | correct | Sharpe (1994), The Sharpe Ratio; sample sd with n - 1; recomputed (script section A) |
| l9-sharpe | screens[2].explain.text | You divided 1.5 by 10, then took $\sqrt{1.865/9} = 0.455$. The ratio $0.15/0.455 = 0.33$ is per day. Dividi... | correct | Sharpe (1994), The Sharpe Ratio; sample sd with n - 1; recomputed (script section A) |
| l9-sharpe | screens[2].explain.canvas.caption | Mean 0.15%, sample sd 0.455%, daily Sharpe 0.33 | correct | Sharpe (1994), The Sharpe Ratio; sample sd with n - 1; recomputed (script section A) |
| l9-sharpe | screens[3].prose | A daily Sharpe ratio is a small number. To compare across data, we **annualise**: multiply by $\sqrt{252}$,... | correct | recomputed (script section A); table from engine run on make_bars() (script section B) |
| l9-sharpe | screens[3].question | What is rule B's annualised Sharpe ratio? Give 2 decimal places. | correct | recomputed (script section A); table from engine run on make_bars() (script section B) |
| l9-sharpe | screens[3].widget.answer | 0.3384 | correct | recomputed (script section A); table from engine run on make_bars() (script section B) |
| l9-sharpe | screens[3].widget.accept | 0.34 (from $0.0139/0.652 = 0.0213$ times 15.87), within 0.006 | correct | recomputed (script section A); table from engine run on make_bars() (script section B) |
| l9-sharpe | screens[3].widget.wrong[0].value | 5.372 | correct | recomputed (script section A); table from engine run on make_bars() (script section B) |
| l9-sharpe | screens[3].widget.wrong[1].value | 0.0213 | correct | recomputed (script section A); table from engine run on make_bars() (script section B) |
| l9-sharpe | screens[3].widget.wrong[2].value | 0.27 | correct | recomputed (script section A); table from engine run on make_bars() (script section B) |
| l9-sharpe | screens[3].hints[0].text | Start with B's daily mean over daily sd. | correct | recomputed (script section A); table from engine run on make_bars() (script section B) |
| l9-sharpe | screens[3].hints[1].text | Use row B only. | correct | recomputed (script section A); table from engine run on make_bars() (script section B) |
| l9-sharpe | screens[3].hints[2].text | $0.0139 / 0.652 = 0.0213$; times 15.87. | correct | recomputed (script section A); table from engine run on make_bars() (script section B) |
| l9-sharpe | screens[3].feedback.generic | Not quite right. Divide B's mean by its sd, then multiply by $\sqrt{252}$. | correct | recomputed (script section A); table from engine run on make_bars() (script section B) |
| l9-sharpe | screens[3].feedback.byKey.x252 | You multiplied by 252. The sd grows with the square root of time, so the ratio scales by $\sqrt{252}$. | correct | recomputed (script section A); table from engine run on make_bars() (script section B) |
| l9-sharpe | screens[3].feedback.byKey.daily | That is the daily ratio. Multiply by $\sqrt{252} = 15.87$ to annualise it. | correct | recomputed (script section A); table from engine run on make_bars() (script section B) |
| l9-sharpe | screens[3].feedback.byKey.ruleA | That is rule A. Use row B. | correct | recomputed (script section A); table from engine run on make_bars() (script section B) |
| l9-sharpe | screens[3].explain.text | B's daily ratio is $0.0139/0.652 = 0.0213$, and $0.0213 \times 15.87 = 0.34$. A's is $0.0166/0.978 \times 1... | correct | recomputed (script section A); table from engine run on make_bars() (script section B) |
| l9-sharpe | screens[4].prose | A fund reports **monthly** returns: mean 0.8% a month, sd 3.5% a month. The rule is the same; only the numb... | correct | recomputed (script section A) |
| l9-sharpe | screens[4].question | What is the fund's annualised Sharpe ratio? Give 2 decimal places. | correct | recomputed (script section A) |
| l9-sharpe | screens[4].widget.answer | 0.7918 | correct | recomputed (script section A) |
| l9-sharpe | screens[4].widget.accept | 0.79 ($0.8/3.5 \times \sqrt{12}$), within 0.006 | correct | recomputed (script section A) |
| l9-sharpe | screens[4].widget.wrong[0].value | 3.628 | correct | recomputed (script section A) |
| l9-sharpe | screens[4].widget.wrong[1].value | 2.743 | correct | recomputed (script section A) |
| l9-sharpe | screens[4].hints[0].text | How many months are in a year? | correct | recomputed (script section A) |
| l9-sharpe | screens[4].hints[1].text | The missing cell is 12. | correct | recomputed (script section A) |
| l9-sharpe | screens[4].hints[2].text | $0.8/3.5 = 0.229$; times $\sqrt{12} = 3.46$. | correct | recomputed (script section A) |
| l9-sharpe | screens[4].feedback.generic | Not quite right. Monthly ratio, times the square root of 12. | correct | recomputed (script section A) |
| l9-sharpe | screens[4].feedback.byKey.x252 | You used $\sqrt{252}$, the daily factor. These are monthly returns: use $\sqrt{12}$. | correct | recomputed (script section A) |
| l9-sharpe | screens[4].feedback.byKey.x12 | You multiplied by 12. The sd grows with $\sqrt{12}$, so the ratio does too. | correct | recomputed (script section A) |
| l9-sharpe | screens[4].explain.text | The monthly ratio is $0.8/3.5 = 0.229$. Twelve months a year gives $0.229 \times \sqrt{12} = 0.79$. The fac... | correct | recomputed (script section A) |
| l9-sharpe | screens[5].prose | A rule is in the market half the year and flat the other half. A colleague computes its Sharpe on the 126 d... | correct | all days: mean 0.04%, sd 0.708% (0.5 x (1 + 0.0064) - 0.0016 = 0.5016) |
| l9-sharpe | screens[5].widget.options[0].text | 0.90 | correct | all days: mean 0.04%, sd 0.708% (0.5 x (1 + 0.0064) - 0.0016 = 0.5016) |
| l9-sharpe | screens[5].widget.options[1].text | 1.27 | correct | all days: mean 0.04%, sd 0.708% (0.5 x (1 + 0.0064) - 0.0016 = 0.5016) |
| l9-sharpe | screens[5].widget.options[1].why | That uses only the days in the market. Your money sat idle on the flat days too, earning 0. | correct | all days: mean 0.04%, sd 0.708% (0.5 x (1 + 0.0064) - 0.0016 = 0.5016) |
| l9-sharpe | screens[5].widget.options[2].text | 0.63 | correct | all days: mean 0.04%, sd 0.708% (0.5 x (1 + 0.0064) - 0.0016 = 0.5016) |
| l9-sharpe | screens[5].widget.options[2].why | You halved the mean but kept the active days' sd. The zeros shrink the sd as well. | correct | all days: mean 0.04%, sd 0.708% (0.5 x (1 + 0.0064) - 0.0016 = 0.5016) |
| l9-sharpe | screens[5].widget.options[3].text | 1.79 | correct | all days: mean 0.04%, sd 0.708% (0.5 x (1 + 0.0064) - 0.0016 = 0.5016) |
| l9-sharpe | screens[5].widget.options[3].why | You doubled instead of averaging in the zeros. Flat days lower the mean. | correct | all days: mean 0.04%, sd 0.708% (0.5 x (1 + 0.0064) - 0.0016 = 0.5016) |
| l9-sharpe | screens[5].hints[0].text | Which days did the capital exist on? | correct | all days: mean 0.04%, sd 0.708% (0.5 x (1 + 0.0064) - 0.0016 = 0.5016) |
| l9-sharpe | screens[5].hints[1].text | Use the all-days row. | correct | all days: mean 0.04%, sd 0.708% (0.5 x (1 + 0.0064) - 0.0016 = 0.5016) |
| l9-sharpe | screens[5].hints[2].text | $0.04 / 0.708 \times 15.87$. | correct | all days: mean 0.04%, sd 0.708% (0.5 x (1 + 0.0064) - 0.0016 = 0.5016) |
| l9-sharpe | screens[5].feedback.generic | Not quite right. Compute it on every day, the flat ones included. | correct | all days: mean 0.04%, sd 0.708% (0.5 x (1 + 0.0064) - 0.0016 = 0.5016) |
| l9-sharpe | screens[5].feedback.byKey.active | You dropped the flat days. That overstates the Sharpe by about $\sqrt{2}$ here. | correct | all days: mean 0.04%, sd 0.708% (0.5 x (1 + 0.0064) - 0.0016 = 0.5016) |
| l9-sharpe | screens[5].explain.text | On all days the mean is 0.04% and the sd 0.708%, so $0.04/0.708 \times 15.87 = 0.90$. Dropping the zeros gi... | correct | all days: mean 0.04%, sd 0.708% (0.5 x (1 + 0.0064) - 0.0016 = 0.5016) |
| l9-sharpe | screens[6].prose | A colleague's strategy has a daily Sharpe ratio of 0.05. Their report says 12.6 a year. The chart shows bot... | correct | 0.05 x sqrt(252) = 0.794 |
| l9-sharpe | screens[6].widget.options[0].text | 0.79 | correct | 0.05 x sqrt(252) = 0.794 |
| l9-sharpe | screens[6].widget.options[1].text | 12.6 | correct | 0.05 x sqrt(252) = 0.794 |
| l9-sharpe | screens[6].widget.options[1].why | You multiplied by 252. The mean grows by 252 but the sd only by $\sqrt{252}$. | correct | 0.05 x sqrt(252) = 0.794 |
| l9-sharpe | screens[6].widget.options[2].text | 0.96 | correct | 0.05 x sqrt(252) = 0.794 |
| l9-sharpe | screens[6].widget.options[2].why | You used $\sqrt{365}$, calendar days. Returns come on about 252 trading days. | correct | 0.05 x sqrt(252) = 0.794 |
| l9-sharpe | screens[6].widget.options[3].text | 0.05 | correct | 0.05 x sqrt(252) = 0.794 |
| l9-sharpe | screens[6].widget.options[3].why | That is the daily figure. It needs scaling to a year to compare with anything. | correct | 0.05 x sqrt(252) = 0.794 |
| l9-sharpe | screens[6].hints[0].text | How does a year's sd relate to a day's? | correct | 0.05 x sqrt(252) = 0.794 |
| l9-sharpe | screens[6].hints[1].text | Read the solid curve at 252. | correct | 0.05 x sqrt(252) = 0.794 |
| l9-sharpe | screens[6].hints[2].text | $0.05 \times \sqrt{252} = 0.05 \times 15.87$. | correct | 0.05 x sqrt(252) = 0.794 |
| l9-sharpe | screens[6].feedback.generic | Not quite right. Scale by the square root of 252. | correct | 0.05 x sqrt(252) = 0.794 |
| l9-sharpe | screens[6].feedback.byKey.lin | You scaled by 252, the trap. That treats the sd as growing as fast as the mean. | correct | 0.05 x sqrt(252) = 0.794 |
| l9-sharpe | screens[6].explain.text | Over 252 days the mean grows 252 times and the sd $\sqrt{252}$ times. Their ratio grows by $\sqrt{252} = 15... | correct | 0.05 x sqrt(252) = 0.794 |
| l9-sharpe | screens[7].prose | Now the rule you used, line by line. Take daily returns that are independent, each with mean $\mu$ and sd $... | correct | derivation; Lo (2002), The Statistics of Sharpe Ratios, IID case on when sqrt(q) scaling holds |
| l9-sharpe | screens[7].question | Put the derivation of the $\sqrt{252}$ factor in order. | correct | derivation; Lo (2002), The Statistics of Sharpe Ratios, IID case on when sqrt(q) scaling holds |
| l9-sharpe | screens[7].widget.lines[0].text | A year's return is about the sum: $R \approx r_1 + r_2 + \cdots + r_{252}$ | correct | derivation; Lo (2002), The Statistics of Sharpe Ratios, IID case on when sqrt(q) scaling holds |
| l9-sharpe | screens[7].widget.lines[1].text | Means add: $E[R] = 252\,\mu$ | correct | derivation; Lo (2002), The Statistics of Sharpe Ratios, IID case on when sqrt(q) scaling holds |
| l9-sharpe | screens[7].widget.lines[2].text | Variances of independent returns add: $Var(R) = 252\,\sigma^2$ | correct | derivation; Lo (2002), The Statistics of Sharpe Ratios, IID case on when sqrt(q) scaling holds |
| l9-sharpe | screens[7].widget.lines[3].text | Take the root for the yearly sd: $\sqrt{252}\,\sigma$ | correct | derivation; Lo (2002), The Statistics of Sharpe Ratios, IID case on when sqrt(q) scaling holds |
| l9-sharpe | screens[7].widget.lines[4].text | Divide: $\dfrac{252\,\mu}{\sqrt{252}\,\sigma} = \sqrt{252}\,\dfrac{\mu}{\sigma}$ | correct | derivation; Lo (2002), The Statistics of Sharpe Ratios, IID case on when sqrt(q) scaling holds |
| l9-sharpe | screens[7].widget.answer | ["s1", "s2", "s3", "s4", "s5"] | correct | derivation; Lo (2002), The Statistics of Sharpe Ratios, IID case on when sqrt(q) scaling holds; key checked against the screen |
| l9-sharpe | screens[7].hints[0].text | Start from what a year's return is made of. | correct | derivation; Lo (2002), The Statistics of Sharpe Ratios, IID case on when sqrt(q) scaling holds |
| l9-sharpe | screens[7].hints[1].text | The mean and the variance lines can come in either order. | correct | derivation; Lo (2002), The Statistics of Sharpe Ratios, IID case on when sqrt(q) scaling holds |
| l9-sharpe | screens[7].hints[2].text | Sum, mean, variance, root, ratio. | correct | derivation; Lo (2002), The Statistics of Sharpe Ratios, IID case on when sqrt(q) scaling holds |
| l9-sharpe | screens[7].feedback.generic | Not quite right. Each line needs the one before it. | correct | derivation; Lo (2002), The Statistics of Sharpe Ratios, IID case on when sqrt(q) scaling holds |
| l9-sharpe | screens[7].feedback.byKey.s4 | The yearly sd is the root of the yearly variance, so it comes after the variance line. | correct | derivation; Lo (2002), The Statistics of Sharpe Ratios, IID case on when sqrt(q) scaling holds |
| l9-sharpe | screens[7].feedback.byKey.s5 | The ratio needs both the yearly mean and the yearly sd, so it is last. | correct | derivation; Lo (2002), The Statistics of Sharpe Ratios, IID case on when sqrt(q) scaling holds |
| l9-sharpe | screens[7].explain.text | Means add and variances of independent days add. So the mean scales by 252 and the sd by its root. The inde... | correct | derivation; Lo (2002), The Statistics of Sharpe Ratios, IID case on when sqrt(q) scaling holds |
| l9-sharpe | screens[8].prose | A measured Sharpe ratio is an estimate. Lo (2002) gives its standard error: $\sqrt{(1 + SR_d^2/2)/T}$ for $... | imprecise | Lo (2002), The Statistics of Sharpe Ratios, IID case: the formula holds for independent returns; the condition is not stated here |
| l9-sharpe | screens[8].question | How many whole years until a true Sharpe of 1 measures below 0 less than 2.5% of the time? | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case; Monte Carlo and fresh seeds (script section C): sd 1.009 at 1 year, 0.502 at 4; tail 2.2% |
| l9-sharpe | screens[8].widget.answer | 4 | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case; Monte Carlo and fresh seeds (script section C): sd 1.009 at 1 year, 0.502 at 4; tail 2.2% |
| l9-sharpe | screens[8].widget.accept | 4 years: the standard error is 0.50, and $P(\text{below } 0) = 2.3\%$ | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case; Monte Carlo and fresh seeds (script section C): sd 1.009 at 1 year, 0.502 at 4; tail 2.2% |
| l9-sharpe | screens[8].widget.wrong[0].value | 1 | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case; Monte Carlo and fresh seeds (script section C): sd 1.009 at 1 year, 0.502 at 4; tail 2.2% |
| l9-sharpe | screens[8].widget.wrong[1].value | 3 | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case; Monte Carlo and fresh seeds (script section C): sd 1.009 at 1 year, 0.502 at 4; tail 2.2% |
| l9-sharpe | screens[8].hints[0].text | Slide the years and watch the shaded tail's probability. | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case; Monte Carlo and fresh seeds (script section C): sd 1.009 at 1 year, 0.502 at 4; tail 2.2% |
| l9-sharpe | screens[8].hints[1].text | You need 0 to sit about 2 standard errors below 1. | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case; Monte Carlo and fresh seeds (script section C): sd 1.009 at 1 year, 0.502 at 4; tail 2.2% |
| l9-sharpe | screens[8].hints[2].text | $1/\sqrt{n} \le 0.5$ needs $n \ge 4$. | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case; Monte Carlo and fresh seeds (script section C): sd 1.009 at 1 year, 0.502 at 4; tail 2.2% |
| l9-sharpe | screens[8].feedback.generic | Not quite right. Slide until the shaded probability drops under 0.025. | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case; Monte Carlo and fresh seeds (script section C): sd 1.009 at 1 year, 0.502 at 4; tail 2.2% |
| l9-sharpe | screens[8].feedback.byKey.one | With one year the standard error is about 1, so a true Sharpe of 1 measures below 0 about 16% of the time. | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case; Monte Carlo and fresh seeds (script section C): sd 1.009 at 1 year, 0.502 at 4; tail 2.2% |
| l9-sharpe | screens[8].feedback.byKey.three | At 3 years the tail is still 4.2%. Try one more year. | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case; Monte Carlo and fresh seeds (script section C): sd 1.009 at 1 year, 0.502 at 4; tail 2.2% |
| l9-sharpe | screens[8].explain.text | One year gives a standard error near 1, so a Sharpe of 1 cannot be told from 0. At 4 years it is 0.50 and t... | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case; Monte Carlo and fresh seeds (script section C): sd 1.009 at 1 year, 0.502 at 4; tail 2.2% |
| l9-sharpe | screens[9].prose | Now the engine's first metric. `returns` may be a list or a pandas Series and may hold NaN, such as the fir... | correct | mutants through the page grader (script section D); a constant pandas Series has sd 5e-20 |
| l9-sharpe | screens[9].question | Complete `sharpe(returns, periods=252)`. | correct | mutants through the page grader (script section D); a constant pandas Series has sd 5e-20 |
| l9-sharpe | screens[9].widget.how | Check runs 10 hidden tests: hand lists (one daily with `periods=1`, one monthly), flat series, NaN, a Serie... | correct | mutants through the page grader (script section D); a constant pandas Series has sd 5e-20 |
| l9-sharpe | screens[9].hints[0].text | `dropna()` first, then `std(ddof=1)`. | correct | mutants through the page grader (script section D); a constant pandas Series has sd 5e-20 |
| l9-sharpe | screens[9].hints[1].text | A constant list of 252 values can give an sd of about 1e-19, not 0. | correct | mutants through the page grader (script section D); a constant pandas Series has sd 5e-20 |
| l9-sharpe | screens[9].hints[2].text | `return float(math.sqrt(periods) * r.mean() / sd)` after the two guards. | correct | mutants through the page grader (script section D); a constant pandas Series has sd 5e-20 |
| l9-sharpe | screens[9].feedback.generic | Not quite right. Read the first failing test: is it a guard or the formula? | correct | mutants through the page grader (script section D); a constant pandas Series has sd 5e-20 |
| l9-sharpe | screens[9].explain.text | The guard compares with `1e-12`, not `== 0`. Pandas sums floats in a way that leaves about 1e-19 of noise o... | correct | mutants through the page grader (script section D); a constant pandas Series has sd 5e-20 |
| l9-sharpe | screens[10].prose | Two helpers. `sharpe_se` is Lo's standard error: turn the annual Sharpe into a per-period one, apply $\sqrt... | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case; values recomputed |
| l9-sharpe | screens[10].question | Complete `sharpe_se(sr_annual, n_years, periods=252)` and `rolling_sharpe(returns, window, periods=252)`. | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case; values recomputed |
| l9-sharpe | screens[10].widget.how | Check runs 10 hidden tests. Five are standard errors (daily, yearly and monthly data); five are rolling che... | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case; values recomputed |
| l9-sharpe | screens[10].hints[0].text | `sr = sr_annual / math.sqrt(periods)` and `T = n_years * periods`. | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case; values recomputed |
| l9-sharpe | screens[10].hints[1].text | `r.rolling(window)` gives `.mean()` and `.std(ddof=1)`. | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case; values recomputed |
| l9-sharpe | screens[10].hints[2].text | Return `roll.mean() / roll.std(ddof=1) * math.sqrt(periods)`; pandas leaves NaN until the window fills. | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case; values recomputed |
| l9-sharpe | screens[10].feedback.generic | Not quite right. Check the per-period conversion first: the formula works in periods, not years. | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case; values recomputed |
| l9-sharpe | screens[10].explain.text | For one year of daily data the error is 1.001; on one yearly observation it is 1.22. The $SR^2/2$ term matt... | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case; values recomputed |
| l9-sharpe | screens[11].prose | A fund's monthly factsheet quotes a Sharpe ratio of 1.4 from 18 months of monthly returns. On a desk, a "Sh... | correct | recomputed (script section A) |
| l9-sharpe | screens[11].question | What is the standard error of that 1.4? Give 2 decimal places. | correct | recomputed (script section A) |
| l9-sharpe | screens[11].widget.answer | 0.8492 | correct | recomputed (script section A) |
| l9-sharpe | screens[11].widget.accept | 0.85: per-month Sharpe $1.4/\sqrt{12} = 0.404$, $\sqrt{(1 + 0.404^2/2)/18} = 0.245$, times $\sqrt{12}$ | correct | recomputed (script section A) |
| l9-sharpe | screens[11].widget.wrong[0].value | 1.149 | correct | recomputed (script section A) |
| l9-sharpe | screens[11].widget.wrong[1].value | 0.245 | correct | recomputed (script section A) |
| l9-sharpe | screens[11].hints[0].text | Here periods = 12 and years = 1.5, so $T = 18$. | correct | recomputed (script section A) |
| l9-sharpe | screens[11].hints[1].text | The monthly Sharpe is $1.4/\sqrt{12} = 0.404$. | correct | recomputed (script section A) |
| l9-sharpe | screens[11].hints[2].text | $\sqrt{(1 + 0.0817)/18} = 0.245$; times 3.46. | correct | recomputed (script section A) |
| l9-sharpe | screens[11].feedback.generic | Not quite right. Work in months: $T = 18$, then annualise the error. | correct | recomputed (script section A) |
| l9-sharpe | screens[11].feedback.byKey.yearly | You treated 1.5 years as 1.5 yearly observations. The fund reported 18 monthly ones. | correct | recomputed (script section A) |
| l9-sharpe | screens[11].feedback.byKey.noroot | That is the monthly error. Multiply by $\sqrt{12}$ to put it in annual units. | correct | recomputed (script section A) |
| l9-sharpe | screens[11].explain.text | The error is 0.85, so 1.4 is only $1.4/0.85 = 1.65$ errors from zero. That falls short of the usual 2. Eigh... | correct | recomputed (script section A) |
| l9-sharpe | summary.ideas[0] | The Sharpe ratio is mean return over its sample sd: return per unit of risk, unchanged by leverage. | imprecise | Sharpe (1994), The Sharpe Ratio: "mean return" should be "mean excess return"; same site as screens[2] |
| l9-sharpe | summary.ideas[1] | Annualise by $\sqrt{\text{periods a year}}$: the mean grows with time, the sd with its square root. | correct | Sharpe (1994), The Sharpe Ratio; Lo (2002), The Statistics of Sharpe Ratios, IID case |
| l9-sharpe | summary.ideas[2] | Its standard error is about $1/\sqrt{\text{years}}$, so one year cannot tell a Sharpe of 1 from 0. | correct | Sharpe (1994), The Sharpe Ratio; Lo (2002), The Statistics of Sharpe Ratios, IID case |
| l9-sharpe | summary.formula.name | Annualised Sharpe ratio | correct | Sharpe (1994), The Sharpe Ratio; Lo (2002), The Statistics of Sharpe Ratios, IID case |
| l9-sharpe | summary.formula.tex | SR = \sqrt{252}\,\dfrac{\bar r}{s_r}, \qquad SE(SR) \approx \sqrt{\dfrac{1 + SR_d^2/2}{T}}\,\sqrt{252} | correct | Sharpe (1994), The Sharpe Ratio; Lo (2002), The Statistics of Sharpe Ratios, IID case |
| l9-sharpe | summary.formula.note | Use every day the capital was committed, flat days included; the risk-free rate is 0 here (subtract it from... | correct | Sharpe (1994), The Sharpe Ratio; Lo (2002), The Statistics of Sharpe Ratios, IID case |
| l9-sharpe | summary.trap | Multiplying a daily Sharpe by 252 instead of $\sqrt{252}$ turns 0.05 into 12.6. | correct | Sharpe (1994), The Sharpe Ratio; Lo (2002), The Statistics of Sharpe Ratios, IID case |
| l9-sharpe | quiz[0].prose | A strategy's daily returns have mean 0.03% and sd 0.9%. | correct | recomputed (script section A) |
| l9-sharpe | quiz[0].question | What is its annualised Sharpe ratio? Give 2 decimal places. | correct | recomputed (script section A) |
| l9-sharpe | quiz[0].widget.answer | 0.5292 | correct | recomputed (script section A) |
| l9-sharpe | quiz[0].widget.accept | 0.53 ($0.03/0.9 \times \sqrt{252}$) | correct | recomputed (script section A) |
| l9-sharpe | quiz[0].widget.wrong[0].value | 8.4 | correct | recomputed (script section A) |
| l9-sharpe | quiz[0].widget.wrong[1].value | 0.0333 | correct | recomputed (script section A) |
| l9-sharpe | quiz[0].feedback.generic | Not quite right. Daily ratio times $\sqrt{252}$. | correct | recomputed (script section A) |
| l9-sharpe | quiz[0].feedback.byKey.x252 | You multiplied by 252. Use $\sqrt{252}$. | correct | recomputed (script section A) |
| l9-sharpe | quiz[0].feedback.byKey.daily | That is the daily ratio. Annualise it. | correct | recomputed (script section A) |
| l9-sharpe | quiz[0].explain.text | $0.03/0.9 = 0.0333$ a day, and $0.0333 \times 15.87 = 0.53$ a year. | correct | recomputed (script section A) |
| l9-sharpe | quiz[1].prose | A weekly rebalanced strategy has a Sharpe ratio of 0.1 per week. | correct | 0.1 x sqrt(52) = 0.72 |
| l9-sharpe | quiz[1].widget.options[0].text | 0.72 | correct | 0.1 x sqrt(52) = 0.72 |
| l9-sharpe | quiz[1].widget.options[1].text | 5.2 | correct | 0.1 x sqrt(52) = 0.72 |
| l9-sharpe | quiz[1].widget.options[1].why | You multiplied by 52. The ratio scales by $\sqrt{52}$. | correct | 0.1 x sqrt(52) = 0.72 |
| l9-sharpe | quiz[1].widget.options[2].text | 1.59 | correct | 0.1 x sqrt(52) = 0.72 |
| l9-sharpe | quiz[1].widget.options[2].why | You used $\sqrt{252}$, the daily factor, on weekly data. | correct | 0.1 x sqrt(52) = 0.72 |
| l9-sharpe | quiz[1].widget.options[3].text | 0.1 | correct | 0.1 x sqrt(52) = 0.72 |
| l9-sharpe | quiz[1].widget.options[3].why | That is still per week. | correct | 0.1 x sqrt(52) = 0.72 |
| l9-sharpe | quiz[1].feedback.generic | Not quite right. Use the square root of the weeks in a year. | correct | 0.1 x sqrt(52) = 0.72 |
| l9-sharpe | quiz[1].explain.text | Fifty-two weeks a year gives a factor of $\sqrt{52} = 7.21$, so 0.1 becomes 0.72. | correct | 0.1 x sqrt(52) = 0.72 |
| l9-sharpe | quiz[2].prose | A rule never trades, so every daily return is exactly 0. | correct | 0/0 by convention 0.0 |
| l9-sharpe | quiz[2].widget.options[0].text | `0.0` | correct | 0/0 by convention 0.0 |
| l9-sharpe | quiz[2].widget.options[1].text | It should raise `ZeroDivisionError` | correct | 0/0 by convention 0.0 |
| l9-sharpe | quiz[2].widget.options[1].why | A rule that never trades is a normal input. A crash would stop a whole parameter sweep. | correct | 0/0 by convention 0.0 |
| l9-sharpe | quiz[2].widget.options[2].text | `nan` | correct | 0/0 by convention 0.0 |
| l9-sharpe | quiz[2].widget.options[2].why | NaN spreads through every later sum and sort. A flat rule earned nothing per unit of risk: 0. | correct | 0/0 by convention 0.0 |
| l9-sharpe | quiz[2].widget.options[3].text | `math.inf` | correct | 0/0 by convention 0.0 |
| l9-sharpe | quiz[2].widget.options[3].why | Infinite return per unit of risk would rank it first. It earned nothing. | correct | 0/0 by convention 0.0 |
| l9-sharpe | quiz[2].feedback.generic | Not quite right. What did the rule earn? | correct | 0/0 by convention 0.0 |
| l9-sharpe | quiz[2].explain.text | With no spread the ratio is 0/0. The course's convention, shared with fin-ml, returns 0.0 so a flat rule ra... | correct | 0/0 by convention 0.0 |
| l9-sharpe | quiz[3].prose | A backtest on two years of daily data shows an annualised Sharpe of 0.8. | correct | 1/sqrt(2) = 0.71 |
| l9-sharpe | quiz[3].widget.options[0].text | The standard error is about 0.71, so it is not clearly above 0. | correct | 1/sqrt(2) = 0.71 |
| l9-sharpe | quiz[3].widget.options[1].text | It is 0.8 standard errors from zero, since the error is 1. | correct | 1/sqrt(2) = 0.71 |
| l9-sharpe | quiz[3].widget.options[1].why | One year gives an error near 1. Two years give $1/\sqrt{2} = 0.71$. | correct | 1/sqrt(2) = 0.71 |
| l9-sharpe | quiz[3].widget.options[2].text | Two years is 504 returns, so the error is tiny. | correct | 1/sqrt(2) = 0.71 |
| l9-sharpe | quiz[3].widget.options[2].why | The error shrinks with the square root of years, not of days: $1/\sqrt{2}$. | correct | 1/sqrt(2) = 0.71 |
| l9-sharpe | quiz[3].widget.options[3].text | It is significant because it is above 0.5. | correct | 1/sqrt(2) = 0.71 |
| l9-sharpe | quiz[3].widget.options[3].why | Significance compares the Sharpe with its error, not with a fixed number. | correct | 1/sqrt(2) = 0.71 |
| l9-sharpe | quiz[3].feedback.generic | Not quite right. Compute $1/\sqrt{2}$ and compare. | correct | 1/sqrt(2) = 0.71 |
| l9-sharpe | quiz[3].explain.text | The error is about $1/\sqrt{2} = 0.71$ in annual units. A Sharpe of 0.8 sits only 1.1 errors above 0, short... | correct | 1/sqrt(2) = 0.71 |
| l9-sharpe | screens[9].widget.tests | 10 hidden tests: the model solution passes, the starter fails | correct | grade-all --code (page grader under Pyodide); mutants in script section D |
| l9-sharpe | screens[10].widget.tests | 10 hidden tests: the model solution passes, the starter fails | correct | grade-all --code (page grader under Pyodide); mutants in script section D |
| l10-drawdown-calmar | objectives[0] | Compute maximum drawdown and the Calmar ratio. | correct | lesson header |
| l10-drawdown-calmar | objectives[1] | Measure how long a strategy stays below its peak. | correct | lesson header |
| l10-drawdown-calmar | screens[0].prose | Rule A's equity from the last lesson: 1-day momentum on `make_bars()`, net of costs, from £1m. Investors re... | correct | peak £1,397,068 on 4 July 2022, trough £1,074,214 on 28 August 2023 (engine run on make_bars() (script section B)); López de Prado, AFML ch. 14 (backtest statistics) |
| l10-drawdown-calmar | screens[0].widget.answer | ["m4", "m5"] | correct | peak £1,397,068 on 4 July 2022, trough £1,074,214 on 28 August 2023 (engine run on make_bars() (script section B)); López de Prado, AFML ch. 14 (backtest statistics) |
| l10-drawdown-calmar | screens[0].widget.wrong[0].set | ["m1", "m4"] | correct | peak £1,397,068 on 4 July 2022, trough £1,074,214 on 28 August 2023 (engine run on make_bars() (script section B)); López de Prado, AFML ch. 14 (backtest statistics) |
| l10-drawdown-calmar | screens[0].widget.wrong[1].set | ["m2", "m3"] | correct | peak £1,397,068 on 4 July 2022, trough £1,074,214 on 28 August 2023 (engine run on make_bars() (script section B)); López de Prado, AFML ch. 14 (backtest statistics) |
| l10-drawdown-calmar | screens[0].hints[0].text | A fall starts at a high and ends at a later low. | correct | peak £1,397,068 on 4 July 2022, trough £1,074,214 on 28 August 2023 (engine run on make_bars() (script section B)); López de Prado, AFML ch. 14 (backtest statistics) |
| l10-drawdown-calmar | screens[0].hints[1].text | Look after the highest point of the curve. | correct | peak £1,397,068 on 4 July 2022, trough £1,074,214 on 28 August 2023 (engine run on make_bars() (script section B)); López de Prado, AFML ch. 14 (backtest statistics) |
| l10-drawdown-calmar | screens[0].hints[2].text | From July 2022's high to August 2023's low. | correct | peak £1,397,068 on 4 July 2022, trough £1,074,214 on 28 August 2023 (engine run on make_bars() (script section B)); López de Prado, AFML ch. 14 (backtest statistics) |
| l10-drawdown-calmar | screens[0].feedback.generic | Not quite right. Pick a high, then the lowest point after it. | correct | peak £1,397,068 on 4 July 2022, trough £1,074,214 on 28 August 2023 (engine run on make_bars() (script section B)); López de Prado, AFML ch. 14 (backtest statistics) |
| l10-drawdown-calmar | screens[0].feedback.byKey.range | Those are the lowest and highest points overall, but the low came first. From November 2019 to July 2022 th... | correct | peak £1,397,068 on 4 July 2022, trough £1,074,214 on 28 August 2023 (engine run on make_bars() (script section B)); López de Prado, AFML ch. 14 (backtest statistics) |
| l10-drawdown-calmar | screens[0].feedback.byKey.second | February to April 2020 is a fall of 15%. A later one is deeper. | correct | peak £1,397,068 on 4 July 2022, trough £1,074,214 on 28 August 2023 (engine run on make_bars() (script section B)); López de Prado, AFML ch. 14 (backtest statistics) |
| l10-drawdown-calmar | screens[0].feedback.byKey.m0 | The start is a high only until the curve rises above it. | correct | peak £1,397,068 on 4 July 2022, trough £1,074,214 on 28 August 2023 (engine run on make_bars() (script section B)); López de Prado, AFML ch. 14 (backtest statistics) |
| l10-drawdown-calmar | screens[0].explain.text | From £1,397k in July 2022 the equity fell to £1,074k in August 2023, a fall of 23.1%. Every other fall from... | correct | peak £1,397,068 on 4 July 2022, trough £1,074,214 on 28 August 2023 (engine run on make_bars() (script section B)); López de Prado, AFML ch. 14 (backtest statistics) |
| l10-drawdown-calmar | screens[1].prose | Slide today along the curve. The dashed line is the **running peak**: the highest equity so far. The captio... | correct | López de Prado, AFML ch. 14 (backtest statistics): drawdown from the running maximum; engine run on make_bars() (script section B) |
| l10-drawdown-calmar | screens[1].widget.answer | -0.2311 | correct | López de Prado, AFML ch. 14 (backtest statistics): drawdown from the running maximum; engine run on make_bars() (script section B) |
| l10-drawdown-calmar | screens[1].widget.accept | −23.1%, within 0.6 points | correct | López de Prado, AFML ch. 14 (backtest statistics): drawdown from the running maximum; engine run on make_bars() (script section B) |
| l10-drawdown-calmar | screens[1].widget.wrong[0].value | 0.2311 | correct | López de Prado, AFML ch. 14 (backtest statistics): drawdown from the running maximum; engine run on make_bars() (script section B) |
| l10-drawdown-calmar | screens[1].widget.wrong[1].value | -0.3731 | correct | López de Prado, AFML ch. 14 (backtest statistics): drawdown from the running maximum; engine run on make_bars() (script section B) |
| l10-drawdown-calmar | screens[1].widget.wrong[2].value | -0.1503 | correct | López de Prado, AFML ch. 14 (backtest statistics): drawdown from the running maximum; engine run on make_bars() (script section B) |
| l10-drawdown-calmar | screens[1].hints[0].text | The running peak only moves up. Where is the gap below it widest? | correct | López de Prado, AFML ch. 14 (backtest statistics): drawdown from the running maximum; engine run on make_bars() (script section B) |
| l10-drawdown-calmar | screens[1].hints[1].text | Try August 2023. | correct | López de Prado, AFML ch. 14 (backtest statistics): drawdown from the running maximum; engine run on make_bars() (script section B) |
| l10-drawdown-calmar | screens[1].hints[2].text | Slide to 28 August 2023 and read the caption. | correct | López de Prado, AFML ch. 14 (backtest statistics): drawdown from the running maximum; engine run on make_bars() (script section B) |
| l10-drawdown-calmar | screens[1].feedback.generic | Not quite right. Find the day where the caption's drawdown is most negative. | correct | López de Prado, AFML ch. 14 (backtest statistics): drawdown from the running maximum; engine run on make_bars() (script section B) |
| l10-drawdown-calmar | screens[1].feedback.byKey.positive | Right size, wrong sign. The course writes drawdowns as negative fractions: −0.231. | correct | López de Prado, AFML ch. 14 (backtest statistics): drawdown from the running maximum; engine run on make_bars() (script section B) |
| l10-drawdown-calmar | screens[1].feedback.byKey.range | That compares the overall low with the overall high. The low came before the high. | correct | López de Prado, AFML ch. 14 (backtest statistics): drawdown from the running maximum; engine run on make_bars() (script section B) |
| l10-drawdown-calmar | screens[1].feedback.byKey.early | That is the April 2020 fall. A deeper one comes later. | correct | López de Prado, AFML ch. 14 (backtest statistics): drawdown from the running maximum; engine run on make_bars() (script section B) |
| l10-drawdown-calmar | screens[1].explain.text | The **drawdown** each day is equity over the running peak, minus 1: 0 at a new high, negative below it. Its... | correct | López de Prado, AFML ch. 14 (backtest statistics): drawdown from the running maximum; engine run on make_bars() (script section B) |
| l10-drawdown-calmar | screens[2].prose | The sample ends on 31 October 2023 with rule A at £1,160,461. It never got back to its July 2022 peak of £1... | correct | recomputed (script section A); 346 bars (engine run on make_bars() (script section B)) |
| l10-drawdown-calmar | screens[2].widget.answer | -0.1694 | correct | recomputed (script section A); 346 bars (engine run on make_bars() (script section B)) |
| l10-drawdown-calmar | screens[2].widget.accept | −16.9% ($1{,}160{,}461 / 1{,}397{,}068 - 1$) | correct | recomputed (script section A); 346 bars (engine run on make_bars() (script section B)) |
| l10-drawdown-calmar | screens[2].widget.wrong[0].value | 0 | correct | recomputed (script section A); 346 bars (engine run on make_bars() (script section B)) |
| l10-drawdown-calmar | screens[2].widget.wrong[1].value | 0.1605 | correct | recomputed (script section A); 346 bars (engine run on make_bars() (script section B)) |
| l10-drawdown-calmar | screens[2].widget.wrong[2].value | 0.1694 | correct | recomputed (script section A); 346 bars (engine run on make_bars() (script section B)) |
| l10-drawdown-calmar | screens[2].hints[0].text | Compare the last value with the running peak, not with the start. | correct | recomputed (script section A); 346 bars (engine run on make_bars() (script section B)) |
| l10-drawdown-calmar | screens[2].hints[1].text | The peak is the dashed line. | correct | recomputed (script section A); 346 bars (engine run on make_bars() (script section B)) |
| l10-drawdown-calmar | screens[2].hints[2].text | $1{,}160{,}461 / 1{,}397{,}068 - 1$. | correct | recomputed (script section A); 346 bars (engine run on make_bars() (script section B)) |
| l10-drawdown-calmar | screens[2].feedback.generic | Not quite right. Divide the last equity by the July 2022 peak and subtract 1. | correct | recomputed (script section A); 346 bars (engine run on make_bars() (script section B)) |
| l10-drawdown-calmar | screens[2].feedback.byKey.zero | A drawdown that has not recovered still counts. Rule A ends 16.9% below its peak. | correct | recomputed (script section A); 346 bars (engine run on make_bars() (script section B)) |
| l10-drawdown-calmar | screens[2].feedback.byKey.gain | That is the gain since the start. Drawdown compares with the peak. | correct | recomputed (script section A); 346 bars (engine run on make_bars() (script section B)) |
| l10-drawdown-calmar | screens[2].feedback.byKey.sign | The final £1,160,461 is below the £1,397,068 peak, so the ratio less 1 is negative. A positive 16.94% books... | correct | recomputed (script section A); 346 bars (engine run on make_bars() (script section B)) |
| l10-drawdown-calmar | screens[2].explain.text | $1{,}160{,}461 / 1{,}397{,}068 - 1 = -0.169$. A fall that has not recovered by the end still counts in the ... | correct | recomputed (script section A); 346 bars (engine run on make_bars() (script section B)) |
| l10-drawdown-calmar | screens[3].prose | Two curves from £100 built from the **same ten daily returns**: five days of +3% and five of −2%. Same mean... | correct | recomputed (script section A) |
| l10-drawdown-calmar | screens[3].canvas.left.params.x | index | correct | recomputed (script section A) |
| l10-drawdown-calmar | screens[3].canvas.left.params.yLabel | £ | correct | recomputed (script section A) |
| l10-drawdown-calmar | screens[3].canvas.left.params.y | [96, 118] | correct | recomputed (script section A) |
| l10-drawdown-calmar | screens[3].canvas.left.params.series[0].values | [100.0, 103.0, 100.94, 103.97, 101.89, 104.95, 102.85, 105.93, 103.81, 106.93, 104.79] | correct | recomputed (script section A) |
| l10-drawdown-calmar | screens[3].canvas.right.params.x | index | correct | recomputed (script section A) |
| l10-drawdown-calmar | screens[3].canvas.right.params.yLabel | £ | correct | recomputed (script section A) |
| l10-drawdown-calmar | screens[3].canvas.right.params.y | [96, 118] | correct | recomputed (script section A) |
| l10-drawdown-calmar | screens[3].canvas.right.params.series[0].values | [100.0, 103.0, 106.09, 109.27, 112.55, 115.93, 113.61, 111.34, 109.11, 106.93, 104.79] | correct | recomputed (script section A) |
| l10-drawdown-calmar | screens[3].question | What is Y's maximum drawdown, in %? Give 1 decimal place. | correct | recomputed (script section A) |
| l10-drawdown-calmar | screens[3].widget.answer | -0.0961 | correct | recomputed (script section A) |
| l10-drawdown-calmar | screens[3].widget.accept | −9.6% ($0.98^5 - 1$) | correct | recomputed (script section A) |
| l10-drawdown-calmar | screens[3].widget.wrong[0].value | -0.02 | correct | recomputed (script section A) |
| l10-drawdown-calmar | screens[3].widget.wrong[1].value | -0.1 | correct | recomputed (script section A) |
| l10-drawdown-calmar | screens[3].widget.wrong[2].value | 0.0961 | correct | recomputed (script section A) |
| l10-drawdown-calmar | screens[3].hints[0].text | Where is Y's peak? | correct | recomputed (script section A) |
| l10-drawdown-calmar | screens[3].hints[1].text | After the fifth gain. | correct | recomputed (script section A) |
| l10-drawdown-calmar | screens[3].hints[2].text | Five falls of 2% compound: $0.98^5 - 1$. | correct | recomputed (script section A) |
| l10-drawdown-calmar | screens[3].feedback.generic | Not quite right. Y peaks after five gains, then falls five times by 2%. | correct | recomputed (script section A) |
| l10-drawdown-calmar | screens[3].feedback.byKey.x | That is X's drawdown: one 2% fall at a time. Y's losses run together. | correct | recomputed (script section A) |
| l10-drawdown-calmar | screens[3].feedback.byKey.sum | You added five 2% falls. They compound: $0.98^5 = 0.904$. | correct | recomputed (script section A) |
| l10-drawdown-calmar | screens[3].feedback.byKey.sign | 0.98⁵ − 1 is below zero, because five losing days in a row take value off the peak. A positive 9.6% books t... | correct | recomputed (script section A) |
| l10-drawdown-calmar | screens[3].explain.text | Y peaks at £115.93, then falls to £104.79: $0.98^5 - 1 = -9.6\%$. X never falls more than 2%. The Sharpe ra... | correct | recomputed (script section A) |
| l10-drawdown-calmar | screens[4].prose | The **Calmar ratio** is yearly growth per unit of worst fall: $\text{CAGR} / /\text{max drawdown}/$. CAGR i... | correct | Young (1991), Calmar ratio; CAGR; recomputed (script section A) |
| l10-drawdown-calmar | screens[4].widget.rows[0][1].answer | 0.0302 | correct | Young (1991), Calmar ratio; CAGR; recomputed (script section A) |
| l10-drawdown-calmar | screens[4].widget.rows[1][1].answer | 0.1308 | correct | Young (1991), Calmar ratio; CAGR; recomputed (script section A) |
| l10-drawdown-calmar | screens[4].hints[0].text | The power $252/1259 = 0.2002$ turns five years of growth into one. | correct | Young (1991), Calmar ratio; CAGR; recomputed (script section A) |
| l10-drawdown-calmar | screens[4].hints[1].text | Use the last two rows. | correct | Young (1991), Calmar ratio; CAGR; recomputed (script section A) |
| l10-drawdown-calmar | screens[4].hints[2].text | $1.160461^{0.2002} - 1 = 0.0302$; then $0.0302/0.2311$. | correct | Young (1991), Calmar ratio; CAGR; recomputed (script section A) |
| l10-drawdown-calmar | screens[4].feedback.generic | Not quite right. Raise the growth factor to the power $252/1259$, subtract 1, then divide by 0.2311. | correct | Young (1991), Calmar ratio; CAGR; recomputed (script section A) |
| l10-drawdown-calmar | screens[4].explain.text | $1.160461^{252/1259} - 1 = 0.0302$, and $0.0302 / 0.2311 = 0.131$. Rule A grows 3% a year and once fell 23%... | correct | Young (1991), Calmar ratio; CAGR; recomputed (script section A) |
| l10-drawdown-calmar | screens[5].prose | A colleague computes rule A's maximum drawdown as `equity.min() / equity.max() - 1` and reports −37.3%: the... | correct | min/max -37.3%, rise 59.5% (engine run on make_bars() (script section B)) |
| l10-drawdown-calmar | screens[5].question | What is wrong with −37.3%? | correct | min/max -37.3%, rise 59.5% (engine run on make_bars() (script section B)) |
| l10-drawdown-calmar | screens[5].widget.options[0].text | The lowest point came before the highest, so nobody lost that much from a peak. | correct | min/max -37.3%, rise 59.5% (engine run on make_bars() (script section B)) |
| l10-drawdown-calmar | screens[5].widget.options[1].text | Nothing: the biggest gap between high and low is the drawdown. | correct | min/max -37.3%, rise 59.5% (engine run on make_bars() (script section B)) |
| l10-drawdown-calmar | screens[5].widget.options[1].why | You compared two points in the wrong order. A drawdown is a fall from an earlier peak to a later low. | correct | min/max -37.3%, rise 59.5% (engine run on make_bars() (script section B)) |
| l10-drawdown-calmar | screens[5].widget.options[2].text | It should divide by the minimum, giving 59.5%. | correct | min/max -37.3%, rise 59.5% (engine run on make_bars() (script section B)) |
| l10-drawdown-calmar | screens[5].widget.options[2].why | Dividing by the low measures the rise back, not the fall. The issue is order, not the denominator. | correct | min/max -37.3%, rise 59.5% (engine run on make_bars() (script section B)) |
| l10-drawdown-calmar | screens[5].widget.options[3].text | It should be +37.3%. | correct | min/max -37.3%, rise 59.5% (engine run on make_bars() (script section B)) |
| l10-drawdown-calmar | screens[5].widget.options[3].why | The sign is a convention. The number itself is wrong because the low came first. | correct | min/max -37.3%, rise 59.5% (engine run on make_bars() (script section B)) |
| l10-drawdown-calmar | screens[5].hints[0].text | Which comes first in time, the lowest or the highest point? | correct | min/max -37.3%, rise 59.5% (engine run on make_bars() (script section B)) |
| l10-drawdown-calmar | screens[5].hints[1].text | Compare the two markers' dates. | correct | min/max -37.3%, rise 59.5% (engine run on make_bars() (script section B)) |
| l10-drawdown-calmar | screens[5].hints[2].text | A fall must start at a high and end later. | correct | min/max -37.3%, rise 59.5% (engine run on make_bars() (script section B)) |
| l10-drawdown-calmar | screens[5].feedback.generic | Not quite right. Look at the order of the two points. | correct | min/max -37.3%, rise 59.5% (engine run on make_bars() (script section B)) |
| l10-drawdown-calmar | screens[5].feedback.byKey.nothing | That is the trap. Min over max ignores time, so a rise can be reported as a fall. | correct | min/max -37.3%, rise 59.5% (engine run on make_bars() (script section B)) |
| l10-drawdown-calmar | screens[5].explain.text | From November 2019 to July 2022 the equity rose 60%. Min over max ignores that order. The running peak, `cu... | correct | min/max -37.3%, rise 59.5% (engine run on make_bars() (script section B)) |
| l10-drawdown-calmar | screens[6].prose | Edge case. A rule's equity only rises: £100, £101, £103, £106, £108. Its maximum drawdown is 0, so the Calm... | correct | positive over zero is unbounded |
| l10-drawdown-calmar | screens[6].widget.options[0].text | `math.inf`, and the report says why | correct | positive over zero is unbounded |
| l10-drawdown-calmar | screens[6].widget.options[1].text | `0.0` | correct | positive over zero is unbounded |
| l10-drawdown-calmar | screens[6].widget.options[1].why | Zero would rank it with a rule that earns nothing. It earned 8% with no fall at all. | correct | positive over zero is unbounded |
| l10-drawdown-calmar | screens[6].widget.options[2].text | Raise `ZeroDivisionError` | correct | positive over zero is unbounded |
| l10-drawdown-calmar | screens[6].widget.options[2].why | A crash would stop a whole parameter sweep on a perfectly good input. | correct | positive over zero is unbounded |
| l10-drawdown-calmar | screens[6].widget.options[3].text | The CAGR itself | correct | positive over zero is unbounded |
| l10-drawdown-calmar | screens[6].widget.options[3].why | That divides by 1, as if the curve had fallen 100%. It has not fallen at all. | correct | positive over zero is unbounded |
| l10-drawdown-calmar | screens[6].hints[0].text | Growth over no fall: how big is that ratio? | correct | positive over zero is unbounded |
| l10-drawdown-calmar | screens[6].hints[1].text | The curve never dips. | correct | positive over zero is unbounded |
| l10-drawdown-calmar | screens[6].hints[2].text | Positive over zero is unbounded. | correct | positive over zero is unbounded |
| l10-drawdown-calmar | screens[6].feedback.generic | Not quite right. A positive CAGR divided by a fall of 0 has no upper limit. | correct | positive over zero is unbounded |
| l10-drawdown-calmar | screens[6].explain.text | A positive CAGR over a zero drawdown is unbounded, so we return `math.inf` and say so in the note. Five day... | correct | positive over zero is unbounded |
| l10-drawdown-calmar | screens[7].prose | What you measured, as formulas. With $M_t = \max_{s \le t} E_s$, the running peak: $$D_t = \frac{E_t}{M_t} ... | correct | cummax (pandas documentation) |
| l10-drawdown-calmar | screens[7].widget.options[0].text | `equity.cummax()` | correct | cummax (pandas documentation) |
| l10-drawdown-calmar | screens[7].widget.options[1].text | `equity.max()` | correct | cummax (pandas documentation) |
| l10-drawdown-calmar | screens[7].widget.options[1].why | That is one number, the highest value of the whole series. On day 10 it reads a peak from the future. | correct | cummax (pandas documentation) |
| l10-drawdown-calmar | screens[7].widget.options[2].text | `equity.rolling(252).max()` | correct | cummax (pandas documentation) |
| l10-drawdown-calmar | screens[7].widget.options[2].why | That forgets a peak after a year, so an old high stops counting while you are still below it. | correct | cummax (pandas documentation) |
| l10-drawdown-calmar | screens[7].widget.options[3].text | `equity.cummin()` | correct | cummax (pandas documentation) |
| l10-drawdown-calmar | screens[7].widget.options[3].why | That is the running low. A drawdown is measured from the high. | correct | cummax (pandas documentation) |
| l10-drawdown-calmar | screens[7].feedback.generic | Not quite right. You need the highest value so far, on each day. | correct | cummax (pandas documentation) |
| l10-drawdown-calmar | screens[7].explain.text | `cummax` looks only backwards, as an event loop would. `equity.max()` is the full-sample peak: look-ahead h... | correct | cummax (pandas documentation) |
| l10-drawdown-calmar | screens[8].prose | `drawdown(equity)` returns a Series the same length as `equity` (a list or a Series, index kept): 0 at a ne... | correct | mutants through the page grader (script section D) |
| l10-drawdown-calmar | screens[8].widget.how | Check runs 9 hidden tests: hand curves (rising, one value, starting at the peak), the sign, the index kept,... | correct | mutants through the page grader (script section D) |
| l10-drawdown-calmar | screens[8].hints[0].text | Divide by the running peak and subtract 1. | correct | mutants through the page grader (script section D) |
| l10-drawdown-calmar | screens[8].hints[1].text | `e.cummax()` is the running peak. | correct | mutants through the page grader (script section D) |
| l10-drawdown-calmar | screens[8].hints[2].text | `return e / e.cummax() - 1`, and `float(drawdown(equity).min())`. | correct | mutants through the page grader (script section D) |
| l10-drawdown-calmar | screens[8].feedback.generic | Not quite right. Check the sign and that you used the running peak, not `max()`. | correct | mutants through the page grader (script section D) |
| l10-drawdown-calmar | screens[8].explain.text | `e / e.cummax() - 1` is the whole function. A positive drawdown here and a negative one elsewhere would mak... | correct | mutants through the page grader (script section D) |
| l10-drawdown-calmar | screens[9].prose | `cagr(equity, periods=252)` uses $n$ = number of returns, one fewer than the values. `calmar(equity, period... | imprecise | the solution returns inf for a flat curve (0 over 0), the score l9 quiz 2 rules out for a rule that never trades (script B) |
| l10-drawdown-calmar | screens[9].question | Complete `cagr(equity, periods=252)` and `calmar(equity, periods=252)`. | correct | mutants through the page grader (script section D) |
| l10-drawdown-calmar | screens[9].widget.how | Check runs 8 hidden tests: hand curves with `periods=1` (each value a year), a curve of length 2, a rising ... | correct | mutants through the page grader (script section D) |
| l10-drawdown-calmar | screens[9].hints[0].text | Four values make three returns. | correct | mutants through the page grader (script section D) |
| l10-drawdown-calmar | screens[9].hints[1].text | `n = len(e) - 1`. | correct | mutants through the page grader (script section D) |
| l10-drawdown-calmar | screens[9].hints[2].text | `(e[-1] / e[0]) ** (periods / n) - 1`; Calmar is that over `abs(mdd)`, or `math.inf` when `mdd == 0`. | correct | mutants through the page grader (script section D) |
| l10-drawdown-calmar | screens[9].feedback.generic | Not quite right. Is your $n$ the number of returns or the number of values? | correct | mutants through the page grader (script section D) |
| l10-drawdown-calmar | screens[9].explain.text | With $n$ = values instead of returns, the sample looks one period longer: `cagr([100, 110], periods=1)` wou... | correct | mutants through the page grader (script section D) |
| l10-drawdown-calmar | screens[10].prose | Depth is one half of the pain; length is the other. `longest_underwater(equity)` returns the most bars in a... | correct | mutants through the page grader (script section D); 346 bars (engine run on make_bars() (script section B)) |
| l10-drawdown-calmar | screens[10].widget.how | Check runs 7 hidden tests: hand curves (two spells, none, one still open, a return exactly to the peak, a s... | correct | mutants through the page grader (script section D); 346 bars (engine run on make_bars() (script section B)) |
| l10-drawdown-calmar | screens[10].hints[0].text | Keep the peak so far and the length of the current spell. | correct | mutants through the page grader (script section D); 346 bars (engine run on make_bars() (script section B)) |
| l10-drawdown-calmar | screens[10].hints[1].text | `x >= peak` ends a spell. | correct | mutants through the page grader (script section D); 346 bars (engine run on make_bars() (script section B)) |
| l10-drawdown-calmar | screens[10].hints[2].text | On a new high reset `run` to 0; otherwise add 1 and keep the largest `run`. | correct | mutants through the page grader (script section D); 346 bars (engine run on make_bars() (script section B)) |
| l10-drawdown-calmar | screens[10].feedback.generic | Not quite right. Check the test where the curve returns exactly to its peak. | correct | mutants through the page grader (script section D); 346 bars (engine run on make_bars() (script section B)) |
| l10-drawdown-calmar | screens[10].explain.text | One pass with the peak and a counter is enough. Rule A's 346 bars are about 16 months: an investor would ha... | correct | mutants through the page grader (script section D); 346 bars (engine run on make_bars() (script section B)) |
| l10-drawdown-calmar | screens[11].prose | An allocator will cut any manager whose live drawdown reaches −15%. A manager shows a five-year daily backt... | correct | maximum drawdown is a sample extreme that deepens with length (Magdon-Ismail et al. 2004); Monte Carlo and fresh seeds (script section C) |
| l10-drawdown-calmar | screens[11].question | Which is the fair reading of the −12%? | correct | maximum drawdown is a sample extreme that deepens with length (Magdon-Ismail et al. 2004); Monte Carlo and fresh seeds (script section C) |
| l10-drawdown-calmar | screens[11].widget.options[0].text | It is the worst of one five-year path; the next five years can easily fall further. | correct | maximum drawdown is a sample extreme that deepens with length (Magdon-Ismail et al. 2004); Monte Carlo and fresh seeds (script section C) |
| l10-drawdown-calmar | screens[11].widget.options[1].text | It is the worst the strategy can do, so the −15% rule is safe. | correct | maximum drawdown is a sample extreme that deepens with length (Magdon-Ismail et al. 2004); Monte Carlo and fresh seeds (script section C) |
| l10-drawdown-calmar | screens[11].widget.options[1].why | A maximum drawdown is a sample maximum. A different five years would give a different worst, often deeper. | correct | maximum drawdown is a sample extreme that deepens with length (Magdon-Ismail et al. 2004); Monte Carlo and fresh seeds (script section C) |
| l10-drawdown-calmar | screens[11].widget.options[2].text | It is the typical fall, so falls of −15% are rare. | correct | maximum drawdown is a sample extreme that deepens with length (Magdon-Ismail et al. 2004); Monte Carlo and fresh seeds (script section C) |
| l10-drawdown-calmar | screens[11].widget.options[2].why | The maximum is the extreme of one path, not the typical fall. | correct | maximum drawdown is a sample extreme that deepens with length (Magdon-Ismail et al. 2004); Monte Carlo and fresh seeds (script section C) |
| l10-drawdown-calmar | screens[11].widget.options[3].text | Longer live trading will make drawdowns smaller. | correct | maximum drawdown is a sample extreme that deepens with length (Magdon-Ismail et al. 2004); Monte Carlo and fresh seeds (script section C) |
| l10-drawdown-calmar | screens[11].widget.options[3].why | The longer you run, the more chances for a deep fall. Maximum drawdown grows with the length of the sample. | correct | maximum drawdown is a sample extreme that deepens with length (Magdon-Ismail et al. 2004); Monte Carlo and fresh seeds (script section C) |
| l10-drawdown-calmar | screens[11].hints[0].text | Is −12% a law of the strategy or a result of one history? | correct | maximum drawdown is a sample extreme that deepens with length (Magdon-Ismail et al. 2004); Monte Carlo and fresh seeds (script section C) |
| l10-drawdown-calmar | screens[11].hints[1].text | The cut sits only 3 points below the backtest. | correct | maximum drawdown is a sample extreme that deepens with length (Magdon-Ismail et al. 2004); Monte Carlo and fresh seeds (script section C) |
| l10-drawdown-calmar | screens[11].hints[2].text | The worst of one path is one draw; the next path has its own worst. | correct | maximum drawdown is a sample extreme that deepens with length (Magdon-Ismail et al. 2004); Monte Carlo and fresh seeds (script section C) |
| l10-drawdown-calmar | screens[11].feedback.generic | Not quite right. Think of the backtest as one of many possible five-year paths. | correct | maximum drawdown is a sample extreme that deepens with length (Magdon-Ismail et al. 2004); Monte Carlo and fresh seeds (script section C) |
| l10-drawdown-calmar | screens[11].explain.text | The backtest's −12% is the worst of one path. Another five years, with the same edge, would give a differen... | imprecise | Monte Carlo and fresh seeds (script section C): when -12% is the typical five-year worst, the next five years reach -15% with probability 0.22 to 0.28, not "likely" |
| l10-drawdown-calmar | summary.ideas[0] | Drawdown is equity over its running peak, minus 1: zero at a new high, negative below it. | correct | López de Prado, AFML ch. 14 (backtest statistics) |
| l10-drawdown-calmar | summary.ideas[1] | Maximum drawdown is the worst fall from an earlier peak; the Sharpe ratio ignores the order of returns, dra... | correct | López de Prado, AFML ch. 14 (backtest statistics) |
| l10-drawdown-calmar | summary.ideas[2] | Calmar is CAGR over the size of the maximum drawdown: $\infty$ for a curve that never falls. | correct | López de Prado, AFML ch. 14 (backtest statistics) |
| l10-drawdown-calmar | summary.formula.name | Drawdown and Calmar | correct | López de Prado, AFML ch. 14 (backtest statistics) |
| l10-drawdown-calmar | summary.formula.tex | D_t = \frac{E_t}{\max_{s \le t} E_s} - 1, \qquad \text{Calmar} = \frac{(E_n/E_0)^{252/n} - 1}{/\min_t D_t/} | correct | López de Prado, AFML ch. 14 (backtest statistics) |
| l10-drawdown-calmar | summary.formula.note | $n$ is the number of daily returns; a drawdown still open at the end counts. | correct | López de Prado, AFML ch. 14 (backtest statistics) |
| l10-drawdown-calmar | summary.trap | Lowest over highest ignores time: if the low came first, it reports a fall nobody suffered. | correct | López de Prado, AFML ch. 14 (backtest statistics) |
| l10-drawdown-calmar | quiz[0].prose | Equity goes £200k, £250k, £200k, £300k, £240k. | correct | recomputed (script section A) |
| l10-drawdown-calmar | quiz[0].widget.answer | -0.2 | correct | recomputed (script section A) |
| l10-drawdown-calmar | quiz[0].widget.accept | −20% (both falls are 20%) | correct | recomputed (script section A) |
| l10-drawdown-calmar | quiz[0].widget.wrong[0].value | -0.3333 | correct | recomputed (script section A) |
| l10-drawdown-calmar | quiz[0].widget.wrong[1].value | 0.2 | correct | recomputed (script section A) |
| l10-drawdown-calmar | quiz[0].feedback.generic | Not quite right. Measure each fall from the high before it. | correct | recomputed (script section A) |
| l10-drawdown-calmar | quiz[0].feedback.byKey.range | You compared the lowest with the highest. The £200k low came before the £300k high. | correct | recomputed (script section A) |
| l10-drawdown-calmar | quiz[0].feedback.byKey.pos | Right size; the course writes drawdowns as negative. | correct | recomputed (script section A) |
| l10-drawdown-calmar | quiz[0].explain.text | $200/250 - 1 = -0.2$ and $240/300 - 1 = -0.2$. The £200k values are not falls from £300k: they came first. | correct | recomputed (script section A) |
| l10-drawdown-calmar | quiz[1].prose | A strategy grows 8% a year compounded and its maximum drawdown is −20%. | correct | 0.08 / 0.20 |
| l10-drawdown-calmar | quiz[1].widget.options[0].text | 0.4 | correct | 0.08 / 0.20 |
| l10-drawdown-calmar | quiz[1].widget.options[1].text | −0.4 | correct | 0.08 / 0.20 |
| l10-drawdown-calmar | quiz[1].widget.options[1].why | Calmar divides by the size of the drawdown, so a gaining strategy has a positive Calmar. | correct | 0.08 / 0.20 |
| l10-drawdown-calmar | quiz[1].widget.options[2].text | 2.5 | correct | 0.08 / 0.20 |
| l10-drawdown-calmar | quiz[1].widget.options[2].why | That is drawdown over growth, upside down. | correct | 0.08 / 0.20 |
| l10-drawdown-calmar | quiz[1].widget.options[3].text | 1.6 | correct | 0.08 / 0.20 |
| l10-drawdown-calmar | quiz[1].widget.options[3].why | You multiplied. Calmar divides growth by the fall. | correct | 0.08 / 0.20 |
| l10-drawdown-calmar | quiz[1].feedback.generic | Not quite right. CAGR over the absolute drawdown. | correct | 0.08 / 0.20 |
| l10-drawdown-calmar | quiz[1].explain.text | $0.08 / /-0.20/ = 0.4$: each year's growth is 0.4 of the worst fall. | correct | 0.08 / 0.20 |
| l10-drawdown-calmar | quiz[2].prose | Edge case: equity goes £100, £95, £97, £99 and the sample ends. | correct | running peak starts at the first value |
| l10-drawdown-calmar | quiz[2].widget.options[0].text | Maximum drawdown −5%, underwater for 3 bars, not recovered. | correct | running peak starts at the first value |
| l10-drawdown-calmar | quiz[2].widget.options[1].text | No drawdown: the first value is not a peak. | correct | running peak starts at the first value |
| l10-drawdown-calmar | quiz[2].widget.options[1].why | The first value is the running peak until something beats it. | correct | running peak starts at the first value |
| l10-drawdown-calmar | quiz[2].widget.options[2].text | Maximum drawdown −1%: it ends at £99. | correct | running peak starts at the first value |
| l10-drawdown-calmar | quiz[2].widget.options[2].why | The worst point is £95, not the last one. | correct | running peak starts at the first value |
| l10-drawdown-calmar | quiz[2].widget.options[3].text | Underwater for 2 bars, since £99 nearly recovers. | correct | running peak starts at the first value |
| l10-drawdown-calmar | quiz[2].widget.options[3].why | Nearly is not back. Every bar below £100 counts. | correct | running peak starts at the first value |
| l10-drawdown-calmar | quiz[2].feedback.generic | Not quite right. Treat £100 as the peak. | correct | running peak starts at the first value |
| l10-drawdown-calmar | quiz[2].explain.text | The curve starts at its peak, £100. It falls to £95 (−5%) and is still below £100 three bars later. | correct | running peak starts at the first value |
| l10-drawdown-calmar | quiz[3].prose | `max_drawdown` returns 0.25 for a 25% fall in one module and −0.25 in another. A filter keeps strategies wi... | correct | 0.4 > -0.3 is True |
| l10-drawdown-calmar | quiz[3].question | What does the filter do with a 40% fall from the first module? | correct | 0.4 > -0.3 is True |
| l10-drawdown-calmar | quiz[3].widget.options[0].text | It keeps it, because 0.4 > −0.3. | correct | 0.4 > -0.3 is True |
| l10-drawdown-calmar | quiz[3].widget.options[1].text | It drops it, because 40% is worse than 30%. | correct | 0.4 > -0.3 is True |
| l10-drawdown-calmar | quiz[3].widget.options[1].why | That is what you meant. The code compares 0.4 with −0.3 and keeps it. | correct | 0.4 > -0.3 is True |
| l10-drawdown-calmar | quiz[3].widget.options[2].text | It raises an error. | correct | 0.4 > -0.3 is True |
| l10-drawdown-calmar | quiz[3].widget.options[2].why | Comparing two floats never raises. The mistake is silent. | correct | 0.4 > -0.3 is True |
| l10-drawdown-calmar | quiz[3].widget.options[3].text | It drops every strategy. | correct | 0.4 > -0.3 is True |
| l10-drawdown-calmar | quiz[3].widget.options[3].why | Positive drawdowns are all above −0.3, so they all pass. | correct | 0.4 > -0.3 is True |
| l10-drawdown-calmar | quiz[3].feedback.generic | Not quite right. Evaluate `0.4 > -0.3`. | correct | 0.4 > -0.3 is True |
| l10-drawdown-calmar | quiz[3].explain.text | With the positive convention every strategy passes the filter. Mixed signs fail silently, which is why the ... | correct | 0.4 > -0.3 is True |
| l10-drawdown-calmar | screens[8].widget.tests | 9 hidden tests: the model solution passes, the starter fails | correct | grade-all --code (page grader under Pyodide); mutants in script section D |
| l10-drawdown-calmar | screens[9].widget.tests | 8 hidden tests: the model solution passes, the starter fails | correct | grade-all --code (page grader under Pyodide); mutants in script section D |
| l10-drawdown-calmar | screens[10].widget.tests | 7 hidden tests: the model solution passes, the starter fails | correct | grade-all --code (page grader under Pyodide); mutants in script section D |
| l11-turnover | objectives[0] | Measure turnover and estimate what it costs. | correct | lesson header |
| l11-turnover | objectives[1] | Estimate how large a book a rule can run before impact erases its edge. | correct | lesson header |
| l11-turnover | screens[0].prose | Two rules have the same gross Sharpe ratio, 1.0, and the same volatility, 15% a year. Rule D changes its wh... | correct | 1 x 252 x 5 bp = 12.6%; (15 - 12.6) / 15 = 0.16; 0.63% |
| l11-turnover | screens[0].question | Which rule still has a Sharpe ratio above 0.5 after costs? | correct | 1 x 252 x 5 bp = 12.6%; (15 - 12.6) / 15 = 0.16; 0.63% |
| l11-turnover | screens[0].widget.options[0].text | Only M | correct | 1 x 252 x 5 bp = 12.6%; (15 - 12.6) / 15 = 0.16; 0.63% |
| l11-turnover | screens[0].widget.options[1].text | Only D | correct | 1 x 252 x 5 bp = 12.6%; (15 - 12.6) / 15 = 0.16; 0.63% |
| l11-turnover | screens[0].widget.options[1].why | D trades twenty times as much, so it pays twenty times the cost on the same gross edge. | correct | 1 x 252 x 5 bp = 12.6%; (15 - 12.6) / 15 = 0.16; 0.63% |
| l11-turnover | screens[0].widget.options[2].text | Both: 5 bp is tiny | correct | 1 x 252 x 5 bp = 12.6%; (15 - 12.6) / 15 = 0.16; 0.63% |
| l11-turnover | screens[0].widget.options[2].why | 5 bp a day on the whole book is 12.6% a year for D, almost its whole 15% of gross return. | correct | 1 x 252 x 5 bp = 12.6%; (15 - 12.6) / 15 = 0.16; 0.63% |
| l11-turnover | screens[0].widget.options[3].text | Neither | correct | 1 x 252 x 5 bp = 12.6%; (15 - 12.6) / 15 = 0.16; 0.63% |
| l11-turnover | screens[0].widget.options[3].why | M pays only 0.63% a year in costs, which barely dents a 15% gross return. | correct | 1 x 252 x 5 bp = 12.6%; (15 - 12.6) / 15 = 0.16; 0.63% |
| l11-turnover | screens[0].hints[0].text | Yearly cost = traded a day × 252 × 5 bp. | correct | 1 x 252 x 5 bp = 12.6%; (15 - 12.6) / 15 = 0.16; 0.63% |
| l11-turnover | screens[0].hints[1].text | Compare the last column. | correct | 1 x 252 x 5 bp = 12.6%; (15 - 12.6) / 15 = 0.16; 0.63% |
| l11-turnover | screens[0].hints[2].text | D: $1 \times 252 \times 0.0005 = 12.6\%$ a year. M: 0.63%. Divide each by 15%. | correct | 1 x 252 x 5 bp = 12.6%; (15 - 12.6) / 15 = 0.16; 0.63% |
| l11-turnover | screens[0].feedback.generic | Not quite right. Work out each rule's yearly cost and take it off a 15% return. | correct | 1 x 252 x 5 bp = 12.6%; (15 - 12.6) / 15 = 0.16; 0.63% |
| l11-turnover | screens[0].explain.text | D pays $1.00 \times 252 \times 5\text{ bp} = 12.6\%$ a year, cutting its Sharpe by $12.6/15 = 0.84$ to 0.16... | correct | 1 x 252 x 5 bp = 12.6%; (15 - 12.6) / 15 = 0.16; 0.63% |
| l11-turnover | screens[1].prose | The vectorised path from l1 on `make_bars()`: momentum with lookbacks 1, 5 and 20, fills at the next open, ... | correct | 3.33 bp a day gross, turnover 0.97, net Sharpe 0 at 3.439 bp (engine run on make_bars() (script section B)) |
| l11-turnover | screens[1].question | At what cost per unit traded does lookback 1's net Sharpe reach 0? Give 1 decimal place. | correct | 3.33 bp a day gross, turnover 0.97, net Sharpe 0 at 3.439 bp (engine run on make_bars() (script section B)) |
| l11-turnover | screens[1].widget.answer | 3.439 | correct | 3.33 bp a day gross, turnover 0.97, net Sharpe 0 at 3.439 bp (engine run on make_bars() (script section B)) |
| l11-turnover | screens[1].widget.accept | 3.4 bp, to one decimal place | correct | 3.33 bp a day gross, turnover 0.97, net Sharpe 0 at 3.439 bp (engine run on make_bars() (script section B)) |
| l11-turnover | screens[1].widget.wrong[0].value | 3.33 | correct | 3.33 bp a day gross, turnover 0.97, net Sharpe 0 at 3.439 bp (engine run on make_bars() (script section B)) |
| l11-turnover | screens[1].hints[0].text | Drag until the caption's Sharpe changes sign. | correct | 3.33 bp a day gross, turnover 0.97, net Sharpe 0 at 3.439 bp (engine run on make_bars() (script section B)) |
| l11-turnover | screens[1].hints[1].text | Watch where the lookback-1 line crosses 0. | correct | 3.33 bp a day gross, turnover 0.97, net Sharpe 0 at 3.439 bp (engine run on make_bars() (script section B)) |
| l11-turnover | screens[1].hints[2].text | Between 3 and 4 bp: about 3.4. | correct | 3.33 bp a day gross, turnover 0.97, net Sharpe 0 at 3.439 bp (engine run on make_bars() (script section B)) |
| l11-turnover | screens[1].feedback.generic | Not quite right. Find where the lookback-1 line crosses the zero line. | correct | 3.33 bp a day gross, turnover 0.97, net Sharpe 0 at 3.439 bp (engine run on make_bars() (script section B)) |
| l11-turnover | screens[1].feedback.byKey.gross | That is the gross edge per day in bp. Divide it by the units traded a day to get the cost that wipes it out. | correct | 3.33 bp a day gross, turnover 0.97, net Sharpe 0 at 3.439 bp (engine run on make_bars() (script section B)) |
| l11-turnover | screens[1].explain.text | Lookback 1 earns 3.33 bp a day gross and trades 0.97 of the book a day, so it breaks even at $3.33/0.97 = 3... | correct | 3.33 bp a day gross, turnover 0.97, net Sharpe 0 at 3.439 bp (engine run on make_bars() (script section B)) |
| l11-turnover | screens[2].prose | The slope of each line is set by how much the rule trades: its **turnover**, the mean absolute daily change... | correct | Grinold and Kahn, Active Portfolio Management, ch. 16 (transaction costs, turnover); two-sided turnover; recomputed (script section A) |
| l11-turnover | screens[2].question | What is the turnover of these six days of positions? Give 3 decimal places. | correct | Grinold and Kahn, Active Portfolio Management, ch. 16 (transaction costs, turnover); two-sided turnover; recomputed (script section A) |
| l11-turnover | screens[2].widget.answer | 0.6667 | correct | Grinold and Kahn, Active Portfolio Management, ch. 16 (transaction costs, turnover); two-sided turnover; recomputed (script section A) |
| l11-turnover | screens[2].widget.accept | 0.667 ($4/6$) | correct | Grinold and Kahn, Active Portfolio Management, ch. 16 (transaction costs, turnover); two-sided turnover; recomputed (script section A) |
| l11-turnover | screens[2].widget.wrong[0].value | 0.5 | correct | Grinold and Kahn, Active Portfolio Management, ch. 16 (transaction costs, turnover); two-sided turnover; recomputed (script section A) |
| l11-turnover | screens[2].widget.wrong[1].value | 0.8 | correct | Grinold and Kahn, Active Portfolio Management, ch. 16 (transaction costs, turnover); two-sided turnover; recomputed (script section A) |
| l11-turnover | screens[2].hints[0].text | List $/w_t - w_{t-1}/$ for each day, with $w_0 = 0$ before day 1. | correct | Grinold and Kahn, Active Portfolio Management, ch. 16 (transaction costs, turnover); two-sided turnover; recomputed (script section A) |
| l11-turnover | screens[2].hints[1].text | The flip on day 4 moves the position by 2. | correct | Grinold and Kahn, Active Portfolio Management, ch. 16 (transaction costs, turnover); two-sided turnover; recomputed (script section A) |
| l11-turnover | screens[2].hints[2].text | Changes 0, 1, 0, 2, 0, 1: total 4 over 6 days. | correct | Grinold and Kahn, Active Portfolio Management, ch. 16 (transaction costs, turnover); two-sided turnover; recomputed (script section A) |
| l11-turnover | screens[2].feedback.generic | Not quite right. Add the absolute changes, the flip counting 2, and divide by 6. | correct | Grinold and Kahn, Active Portfolio Management, ch. 16 (transaction costs, turnover); two-sided turnover; recomputed (script section A) |
| l11-turnover | screens[2].feedback.byKey.flip-one | You counted the flip from +1 to −1 as one unit. It sells 1 to get flat and 1 more to go short: 2. | correct | Grinold and Kahn, Active Portfolio Management, ch. 16 (transaction costs, turnover); two-sided turnover; recomputed (script section A) |
| l11-turnover | screens[2].feedback.byKey.n-1 | You divided by 5 changes. The course divides by all 6 days, the entry counted from 0. | correct | Grinold and Kahn, Active Portfolio Management, ch. 16 (transaction costs, turnover); two-sided turnover; recomputed (script section A) |
| l11-turnover | screens[2].explain.text | From 0: +1 on day 2, −2 on day 4, +1 on day 6. That is 4 units traded over 6 days, so 0.667. fin-ml's `turn... | correct | Grinold and Kahn, Active Portfolio Management, ch. 16 (transaction costs, turnover); two-sided turnover; recomputed (script section A) |
| l11-turnover | screens[3].prose | A long-only book never goes short; it rebalances between levels of exposure. Here it starts flat and holds ... | correct | recomputed (script section A) |
| l11-turnover | screens[3].widget.answer | 0.18 | correct | recomputed (script section A) |
| l11-turnover | screens[3].widget.accept | 0.18 ($0.9/5$) | correct | recomputed (script section A) |
| l11-turnover | screens[3].widget.wrong[0].value | 0.08 | correct | recomputed (script section A) |
| l11-turnover | screens[3].widget.wrong[1].value | 0.52 | correct | recomputed (script section A) |
| l11-turnover | screens[3].hints[0].text | Start from 0 before day 1. | correct | recomputed (script section A) |
| l11-turnover | screens[3].hints[1].text | Day 1's entry is 0.5 on its own. | correct | recomputed (script section A) |
| l11-turnover | screens[3].hints[2].text | Changes 0.5, 0.1, 0, 0.2, 0.1: total 0.9. | correct | recomputed (script section A) |
| l11-turnover | screens[3].feedback.generic | Not quite right. Add the absolute daily changes, entry included, and divide by 5. | correct | recomputed (script section A) |
| l11-turnover | screens[3].feedback.byKey.no-entry | You left out the entry on day 1. Buying 0.5 of the book costs money too. | correct | recomputed (script section A) |
| l11-turnover | screens[3].feedback.byKey.mean-pos | That is the average position, not the average change. | correct | recomputed (script section A) |
| l11-turnover | screens[3].explain.text | Changes of 0.5, 0.1, 0, 0.2 and 0.1 add to 0.9, so turnover is 0.18 a day. Most of it is the entry; over a ... | correct | recomputed (script section A) |
| l11-turnover | screens[4].prose | Cost drag is the yearly cost of trading: turnover × 252 × cost per unit traded. A rule flips from +1 to −1 ... | correct | recomputed (script section A) |
| l11-turnover | screens[4].widget.answer | 0.126 | correct | recomputed (script section A) |
| l11-turnover | screens[4].widget.accept | 12.6% ($2 \times 252 \times 0.00025$) | correct | recomputed (script section A) |
| l11-turnover | screens[4].widget.wrong[0].value | 0.063 | correct | recomputed (script section A) |
| l11-turnover | screens[4].widget.wrong[1].value | 0.0005 | correct | recomputed (script section A) |
| l11-turnover | screens[4].hints[0].text | What is the turnover when every day is a flip? | correct | recomputed (script section A) |
| l11-turnover | screens[4].hints[1].text | Each flip moves the position by 2. | correct | recomputed (script section A) |
| l11-turnover | screens[4].hints[2].text | $2 \times 252 \times 2.5 / 10{,}000 = 0.126$. | correct | recomputed (script section A) |
| l11-turnover | screens[4].feedback.generic | Not quite right. Turnover is 2 a day; multiply by 252 and by 0.00025. | correct | recomputed (script section A) |
| l11-turnover | screens[4].feedback.byKey.one | You counted each flip as one unit. Each moves the position by 2. | correct | recomputed (script section A) |
| l11-turnover | screens[4].feedback.byKey.daily | That is one day's cost. Multiply by 252 for the year. | correct | recomputed (script section A) |
| l11-turnover | screens[4].explain.text | Turnover is 2 a day, so the drag is $2 \times 252 \times 0.00025 = 0.126$: 12.6% a year. A rule needs a 12.... | correct | recomputed (script section A) |
| l11-turnover | screens[4].explain.canvas.caption | Turnover 2 a day: 504 units of the book a year | correct | recomputed (script section A) |
| l11-turnover | screens[5].prose | Lookback 1 on `make_bars()` holds +1 or −1 of the book. It changes position on 48.5% of days, and every cha... | correct | 611 flips in 1,260 days; turnover 0.9706 (engine run on make_bars() (script section B)) |
| l11-turnover | screens[5].question | What is the course's turnover for lookback 1? | correct | 611 flips in 1,260 days; turnover 0.9706 (engine run on make_bars() (script section B)) |
| l11-turnover | screens[5].widget.options[0].text | 0.97 | correct | 611 flips in 1,260 days; turnover 0.9706 (engine run on make_bars() (script section B)) |
| l11-turnover | screens[5].widget.options[1].text | 0.49 | correct | 611 flips in 1,260 days; turnover 0.9706 (engine run on make_bars() (script section B)) |
| l11-turnover | screens[5].widget.options[1].why | You counted each flip as one trade of one unit. A flip moves the position by 2. | correct | 611 flips in 1,260 days; turnover 0.9706 (engine run on make_bars() (script section B)) |
| l11-turnover | screens[5].widget.options[2].text | 9,698 shares | correct | 611 flips in 1,260 days; turnover 0.9706 (engine run on make_bars() (script section B)) |
| l11-turnover | screens[5].widget.options[2].why | Shares depend on the book and the price. Turnover as a fraction of equity compares across both. | correct | 611 flips in 1,260 days; turnover 0.9706 (engine run on make_bars() (script section B)) |
| l11-turnover | screens[5].widget.options[3].text | 244 | correct | 611 flips in 1,260 days; turnover 0.9706 (engine run on make_bars() (script section B)) |
| l11-turnover | screens[5].widget.options[3].why | That is units traded in a year. The course reports turnover per day. | correct | 611 flips in 1,260 days; turnover 0.9706 (engine run on make_bars() (script section B)) |
| l11-turnover | screens[5].hints[0].text | How many units does one flip trade? | correct | 611 flips in 1,260 days; turnover 0.9706 (engine run on make_bars() (script section B)) |
| l11-turnover | screens[5].hints[1].text | Combine the first two rows. | correct | 611 flips in 1,260 days; turnover 0.9706 (engine run on make_bars() (script section B)) |
| l11-turnover | screens[5].hints[2].text | $0.485 \times 2 \approx 0.97$. | correct | 611 flips in 1,260 days; turnover 0.9706 (engine run on make_bars() (script section B)) |
| l11-turnover | screens[5].feedback.generic | Not quite right. Days with a trade times the size of each trade. | correct | 611 flips in 1,260 days; turnover 0.9706 (engine run on make_bars() (script section B)) |
| l11-turnover | screens[5].feedback.byKey.flips | That is the trap: it halves the cost drag. At 2.5 bp the true drag is 6.1% a year, not 3.1%. | correct | 611 flips in 1,260 days; turnover 0.9706 (engine run on make_bars() (script section B)) |
| l11-turnover | screens[5].explain.text | Trades on 48.5% of days, each of 2 units, give 0.97 a day. Counting flips as one unit halves every cost est... | correct | 611 flips in 1,260 days; turnover 0.9706 (engine run on make_bars() (script section B)) |
| l11-turnover | screens[6].prose | Edge cases. A rule that never trades has turnover 0 and no cost drag. Buy and hold trades once: it buys the... | correct | recomputed (script section A) |
| l11-turnover | screens[6].question | What is buy and hold's cost drag per year at 2.5 bp, in bp? | correct | recomputed (script section A) |
| l11-turnover | screens[6].widget.answer | 0.5 | correct | recomputed (script section A) |
| l11-turnover | screens[6].widget.accept | 0.5 bp ($\tfrac{1}{1260} \times 252 \times 2.5$) | correct | recomputed (script section A) |
| l11-turnover | screens[6].widget.wrong[0].value | 2.5 | correct | recomputed (script section A) |
| l11-turnover | screens[6].widget.wrong[1].value | 630 | correct | recomputed (script section A) |
| l11-turnover | screens[6].hints[0].text | Turnover is one unit over 1,260 days. | correct | recomputed (script section A) |
| l11-turnover | screens[6].hints[1].text | The buy-and-hold point sits almost at 0. | correct | recomputed (script section A) |
| l11-turnover | screens[6].hints[2].text | $\tfrac{1}{1260} \times 252 \times 2.5 = 0.5$. | correct | recomputed (script section A) |
| l11-turnover | screens[6].feedback.generic | Not quite right. Turnover is $1/1260$; multiply by 252 and by 2.5 bp. | correct | recomputed (script section A) |
| l11-turnover | screens[6].feedback.byKey.whole | That is the whole entry cost, paid once. Per year over five years it is a fifth of that. | correct | recomputed (script section A) |
| l11-turnover | screens[6].feedback.byKey.daily-all | That charges the full book every day. Buy and hold trades only once. | correct | recomputed (script section A) |
| l11-turnover | screens[6].explain.text | Buying once costs 2.5 bp in total, which is 0.5 bp a year over five years. The benchmark's costs are tiny b... | correct | recomputed (script section A) |
| l11-turnover | screens[7].prose | What you computed, as formulas, for positions $w_t$ as fractions of equity with $w_0 = 0$: $$\tau = \frac{1... | correct | 3.54 / 0.61 = 5.8 (engine run on make_bars() (script section B)); fin-ml l10 figures 7.31 and 0.927 checked |
| l11-turnover | screens[7].question | Lookback 2 on `make_bars()` earns 3.54 bp a day gross with turnover 0.61. What is its break-even cost? | correct | 3.54 / 0.61 = 5.8 (engine run on make_bars() (script section B)); fin-ml l10 figures 7.31 and 0.927 checked |
| l11-turnover | screens[7].widget.options[0].text | 5.8 bp | correct | 3.54 / 0.61 = 5.8 (engine run on make_bars() (script section B)); fin-ml l10 figures 7.31 and 0.927 checked |
| l11-turnover | screens[7].widget.options[1].text | 2.2 bp | correct | 3.54 / 0.61 = 5.8 (engine run on make_bars() (script section B)); fin-ml l10 figures 7.31 and 0.927 checked |
| l11-turnover | screens[7].widget.options[1].why | You multiplied: $3.54 \times 0.61$. Break-even divides the edge by the turnover. | correct | 3.54 / 0.61 = 5.8 (engine run on make_bars() (script section B)); fin-ml l10 figures 7.31 and 0.927 checked |
| l11-turnover | screens[7].widget.options[2].text | 0.17 bp | correct | 3.54 / 0.61 = 5.8 (engine run on make_bars() (script section B)); fin-ml l10 figures 7.31 and 0.927 checked |
| l11-turnover | screens[7].widget.options[2].why | You divided the turnover by the edge: the ratio is upside down. | correct | 3.54 / 0.61 = 5.8 (engine run on make_bars() (script section B)); fin-ml l10 figures 7.31 and 0.927 checked |
| l11-turnover | screens[7].widget.options[3].text | 3.54 bp | correct | 3.54 / 0.61 = 5.8 (engine run on make_bars() (script section B)); fin-ml l10 figures 7.31 and 0.927 checked |
| l11-turnover | screens[7].widget.options[3].why | That ignores how much it trades. Each unit traded pays the cost. | correct | 3.54 / 0.61 = 5.8 (engine run on make_bars() (script section B)); fin-ml l10 figures 7.31 and 0.927 checked |
| l11-turnover | screens[7].feedback.generic | Not quite right. Edge per day over units traded per day. | correct | 3.54 / 0.61 = 5.8 (engine run on make_bars() (script section B)); fin-ml l10 figures 7.31 and 0.927 checked |
| l11-turnover | screens[7].explain.text | $c^* = 3.54/0.61 = 5.8$ bp. Lookback 2 earns about the same per day as lookback 1 but trades a third less, ... | correct | 3.54 / 0.61 = 5.8 (engine run on make_bars() (script section B)); fin-ml l10 figures 7.31 and 0.927 checked |
| l11-turnover | screens[8].prose | `turnover(positions)` takes positions as fractions of equity (a list or a Series) and returns the mean abso... | correct | mutants through the page grader (script section D) |
| l11-turnover | screens[8].question | Complete `turnover(positions)` and `cost_drag(turnover_per_day, cost_bp, periods=252)`. | correct | mutants through the page grader (script section D) |
| l11-turnover | screens[8].widget.how | Check runs 11 hidden tests: seven turnovers (a flip, a long-only book, daily flips, no trading, buy and hol... | correct | mutants through the page grader (script section D) |
| l11-turnover | screens[8].hints[0].text | Add `abs(p - prev)` each day, then move `prev` on. | correct | mutants through the page grader (script section D) |
| l11-turnover | screens[8].hints[1].text | Divide by the number of days, not of changes. | correct | mutants through the page grader (script section D) |
| l11-turnover | screens[8].hints[2].text | `cost_drag` is `turnover_per_day * periods * cost_bp / 10_000`. | correct | mutants through the page grader (script section D) |
| l11-turnover | screens[8].feedback.generic | Not quite right. Check the entry from 0 and the division by $n$. | correct | mutants through the page grader (script section D) |
| l11-turnover | screens[8].explain.text | Starting `prev` at 0 makes the entry count. Buy and hold over 1,260 days gets $1/1260$, and a rule that nev... | correct | mutants through the page grader (script section D) |
| l11-turnover | screens[9].prose | Impact grows with size: $c\,\sigma\sqrt{Q/V}$ from l7, with $\sigma = 1.2\%$ and $V$ the 20-day average vol... | correct | table reproduced (engine run on make_bars() (script section B)); square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011) |
| l11-turnover | screens[9].question | With $c = 1$, tap every book size at which net Sharpe is still at least half the spread-only value. | correct | table reproduced (engine run on make_bars() (script section B)); square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011) |
| l11-turnover | screens[9].widget.answer | ["r0"] | correct | table reproduced (engine run on make_bars() (script section B)); square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011) |
| l11-turnover | screens[9].widget.wrong[0].set | ["r0", "r1"] | correct | table reproduced (engine run on make_bars() (script section B)); square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011) |
| l11-turnover | screens[9].hints[0].text | Half of 0.394 is 0.197. | correct | table reproduced (engine run on make_bars() (script section B)); square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011) |
| l11-turnover | screens[9].hints[1].text | Read the $c = 1$ column. | correct | table reproduced (engine run on make_bars() (script section B)); square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011) |
| l11-turnover | screens[9].hints[2].text | Only rows at or above 0.197 count. | correct | table reproduced (engine run on make_bars() (script section B)); square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011) |
| l11-turnover | screens[9].feedback.generic | Not quite right. Keep rows whose $c = 1$ value is at least 0.197. | correct | table reproduced (engine run on make_bars() (script section B)); square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011) |
| l11-turnover | screens[9].feedback.byKey.c25 | You read the $c = 1/4$ column. With the course's $c = 1$, the £100,000 book is already below half. | correct | table reproduced (engine run on make_bars() (script section B)); square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011) |
| l11-turnover | screens[9].feedback.byKey.r2 | At £1m the net Sharpe is negative. | correct | table reproduced (engine run on make_bars() (script section B)); square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011) |
| l11-turnover | screens[9].explain.text | Impact grows like $\sqrt{\text{book}}$, so each tenfold rise in the book costs roughly two to three times a... | correct | table reproduced (engine run on make_bars() (script section B)); square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011) |
| l11-turnover | screens[10].prose | Now the table in code. `unit_positions(bars, lookback)`, `open_returns(bars)`, `adv_shares(bars)` and `shar... | correct | mutants through the page grader (script section D) via grade-all solution check; table reproduced (engine run on make_bars() (script section B)) |
| l11-turnover | screens[10].question | Complete `capacity_table(bars, lookback, book_sizes, c=1.0, half_spread_bp=2.0, sigma=0.012)`. | correct | mutants through the page grader (script section D) via grade-all solution check; table reproduced (engine run on make_bars() (script section B)) |
| l11-turnover | screens[10].widget.how | Check runs 7 hidden tests on `bars = make_bars()` and on `make_bars(250)`, at lookbacks 1 and 2. They use $... | correct | mutants through the page grader (script section D) via grade-all solution check; table reproduced (engine run on make_bars() (script section B)) |
| l11-turnover | screens[10].hints[0].text | Shares traded: `q = dp * book / bars["open"]`. | correct | mutants through the page grader (script section D) via grade-all solution check; table reproduced (engine run on make_bars() (script section B)) |
| l11-turnover | screens[10].hints[1].text | Impact in bp: `c * sigma * np.sqrt(q / adv) * 10_000`. | correct | mutants through the page grader (script section D) via grade-all solution check; table reproduced (engine run on make_bars() (script section B)) |
| l11-turnover | screens[10].hints[2].text | `net = p * r - dp * (half_spread_bp + impact) / 10_000`, then `round(sharpe(net.iloc[:-1]), 3)`. | correct | mutants through the page grader (script section D) via grade-all solution check; table reproduced (engine run on make_bars() (script section B)) |
| l11-turnover | screens[10].feedback.generic | Not quite right. Check the units: impact in bp per unit traded, divided by 10,000. | correct | mutants through the page grader (script section D) via grade-all solution check; table reproduced (engine run on make_bars() (script section B)) |
| l11-turnover | screens[10].explain.text | With $c = 0$ every book gives the spread-only Sharpe, which is a good self-check. Impact is charged per uni... | correct | mutants through the page grader (script section D) via grade-all solution check; table reproduced (engine run on make_bars() (script section B)) |
| l11-turnover | screens[11].prose | A portfolio manager reads your study of lookback 2. They ask: "How much can this run before it stops workin... | correct | table reproduced (engine run on make_bars() (script section B)) |
| l11-turnover | screens[11].widget.options[0].text | Under about £100k at $c = 1$; beyond that, impact erases the edge. | correct | table reproduced (engine run on make_bars() (script section B)) |
| l11-turnover | screens[11].widget.options[1].text | It can run £100m: the gross Sharpe does not depend on size. | correct | table reproduced (engine run on make_bars() (script section B)) |
| l11-turnover | screens[11].widget.options[1].why | Gross Sharpe ignores cost, and cost grows with size. The PM asked about money that trades. | correct | table reproduced (engine run on make_bars() (script section B)) |
| l11-turnover | screens[11].widget.options[2].text | It can run £1m, using $c = 0.25$. | correct | table reproduced (engine run on make_bars() (script section B)) |
| l11-turnover | screens[11].widget.options[2].why | Choosing the friendliest impact constant to get a bigger number is the bias the note should avoid. | correct | table reproduced (engine run on make_bars() (script section B)) |
| l11-turnover | screens[11].widget.options[3].text | Capacity is not something a backtest can say. | correct | table reproduced (engine run on make_bars() (script section B)) |
| l11-turnover | screens[11].widget.options[3].why | A backtest with an impact model can give an estimate. State the model and its constant. | correct | table reproduced (engine run on make_bars() (script section B)) |
| l11-turnover | screens[11].hints[0].text | Which book sizes still have a positive edge? | correct | table reproduced (engine run on make_bars() (script section B)) |
| l11-turnover | screens[11].hints[1].text | Look at the £1m row. | correct | table reproduced (engine run on make_bars() (script section B)) |
| l11-turnover | screens[11].hints[2].text | Say the size, the impact model and its constant in one line. | correct | table reproduced (engine run on make_bars() (script section B)) |
| l11-turnover | screens[11].feedback.generic | Not quite right. Answer with a size, at the stated cost model. | correct | table reproduced (engine run on make_bars() (script section B)) |
| l11-turnover | screens[11].explain.text | The honest line names a size, the model and the constant. Here the edge survives only at toy sizes. Saying ... | imprecise | Monte Carlo and fresh seeds (script section C): at £10,000 the net Sharpe is positive on 57% of 40 fresh seeds (range -0.90 to 1.23); only the loss at £1m is robust (97.5%) |
| l11-turnover | summary.ideas[0] | Turnover is the mean absolute daily change in position as a fraction of equity, the entry counted from 0; a... | correct | Grinold and Kahn, Active Portfolio Management, ch. 16 (transaction costs, turnover) |
| l11-turnover | summary.ideas[1] | Cost drag is $252 \times$ turnover $\times$ cost per unit; the break-even cost is gross return per day over... | correct | Grinold and Kahn, Active Portfolio Management, ch. 16 (transaction costs, turnover) |
| l11-turnover | summary.ideas[2] | Impact grows with the square root of size, so net Sharpe falls with the book: capacity is where it stops be... | correct | Grinold and Kahn, Active Portfolio Management, ch. 16 (transaction costs, turnover) |
| l11-turnover | summary.formula.name | Turnover, drag and break-even | correct | Grinold and Kahn, Active Portfolio Management, ch. 16 (transaction costs, turnover) |
| l11-turnover | summary.formula.tex | \tau = \frac{1}{n}\sum_{t=1}^{n}/w_t - w_{t-1}/, \quad \text{drag} = 252\,\tau\,c, \quad c^* = \frac{\bar g... | correct | Grinold and Kahn, Active Portfolio Management, ch. 16 (transaction costs, turnover) |
| l11-turnover | summary.formula.note | Two-sided turnover, with $w_0 = 0$; one-sided turnover is half of it. | correct | Grinold and Kahn, Active Portfolio Management, ch. 16 (transaction costs, turnover) |
| l11-turnover | summary.trap | Counting a flip from +1 to −1 as one unit halves the turnover and every cost estimate built on it. | correct | Grinold and Kahn, Active Portfolio Management, ch. 16 (transaction costs, turnover) |
| l11-turnover | quiz[0].prose | From flat, a book holds 1, 1, 0, 0 of equity over four days. | correct | recomputed (script section A) |
| l11-turnover | quiz[0].widget.answer | 0.5 | correct | recomputed (script section A) |
| l11-turnover | quiz[0].widget.accept | 0.5 ($2/4$) | correct | recomputed (script section A) |
| l11-turnover | quiz[0].widget.wrong[0].value | 0.25 | correct | recomputed (script section A) |
| l11-turnover | quiz[0].widget.wrong[1].value | 0.6667 | correct | recomputed (script section A) |
| l11-turnover | quiz[0].feedback.generic | Not quite right. Count the entry from 0 and the exit. | correct | recomputed (script section A) |
| l11-turnover | quiz[0].feedback.byKey.no-entry | You missed the entry on day 1. | correct | recomputed (script section A) |
| l11-turnover | quiz[0].feedback.byKey.n-1 | You divided by 3 changes. Divide by the 4 days. | correct | recomputed (script section A) |
| l11-turnover | quiz[0].explain.text | Changes 1, 0, 1, 0 from a flat start: 2 units over 4 days, 0.5 a day. | correct | recomputed (script section A) |
| l11-turnover | quiz[1].prose | A rule has turnover 0.4 a day and pays 5 bp per unit traded. | correct | 0.4 x 252 x 0.0005 |
| l11-turnover | quiz[1].widget.options[0].text | 5.04% | correct | 0.4 x 252 x 0.0005 |
| l11-turnover | quiz[1].widget.options[1].text | 0.02% | correct | 0.4 x 252 x 0.0005 |
| l11-turnover | quiz[1].widget.options[1].why | That is one day's cost. Multiply by 252. | correct | 0.4 x 252 x 0.0005 |
| l11-turnover | quiz[1].widget.options[2].text | 2.52% | correct | 0.4 x 252 x 0.0005 |
| l11-turnover | quiz[1].widget.options[2].why | You halved it. The 0.4 is already two-sided turnover. | correct | 0.4 x 252 x 0.0005 |
| l11-turnover | quiz[1].widget.options[3].text | 50.4% | correct | 0.4 x 252 x 0.0005 |
| l11-turnover | quiz[1].widget.options[3].why | You used 50 bp. 5 bp is 0.0005. | correct | 0.4 x 252 x 0.0005 |
| l11-turnover | quiz[1].feedback.generic | Not quite right. Turnover × 252 × cost. | correct | 0.4 x 252 x 0.0005 |
| l11-turnover | quiz[1].explain.text | $0.4 \times 252 = 100.8$ units a year, each costing 0.05%: 5.04% a year. | correct | 0.4 x 252 x 0.0005 |
| l11-turnover | quiz[2].prose | A signal earns 2 bp a day gross with turnover 0.25. | correct | recomputed (script section A) |
| l11-turnover | quiz[2].widget.answer | 8 | correct | recomputed (script section A) |
| l11-turnover | quiz[2].widget.accept | 8 bp ($2/0.25$) | correct | recomputed (script section A) |
| l11-turnover | quiz[2].widget.wrong[0].value | 0.5 | correct | recomputed (script section A) |
| l11-turnover | quiz[2].feedback.generic | Not quite right. Gross per day over turnover. | correct | recomputed (script section A) |
| l11-turnover | quiz[2].feedback.byKey.mult | You multiplied. Divide the edge by the turnover. | correct | recomputed (script section A) |
| l11-turnover | quiz[2].explain.text | Each day it trades a quarter of the book, so each unit traded carries $2/0.25 = 8$ bp of edge. | correct | recomputed (script section A) |
| l11-turnover | quiz[3].prose | Under the square-root impact model, a rule's impact cost per unit traded is 4 bp on a £10m book. | correct | 4 x sqrt(4) |
| l11-turnover | quiz[3].question | What is it on a £40m book, trading the same fractions of the book? | correct | 4 x sqrt(4) |
| l11-turnover | quiz[3].widget.options[0].text | 8 bp | correct | 4 x sqrt(4) |
| l11-turnover | quiz[3].widget.options[1].text | 16 bp | correct | 4 x sqrt(4) |
| l11-turnover | quiz[3].widget.options[1].why | That is linear in size. Impact grows with the square root. | correct | 4 x sqrt(4) |
| l11-turnover | quiz[3].widget.options[2].text | 4 bp | correct | 4 x sqrt(4) |
| l11-turnover | quiz[3].widget.options[2].why | Bigger orders move the price more. | correct | 4 x sqrt(4) |
| l11-turnover | quiz[3].widget.options[3].text | 2 bp | correct | 4 x sqrt(4) |
| l11-turnover | quiz[3].widget.options[3].why | Impact rises with size, not falls. | correct | 4 x sqrt(4) |
| l11-turnover | quiz[3].feedback.generic | Not quite right. Four times the size, square root. | correct | 4 x sqrt(4) |
| l11-turnover | quiz[3].explain.text | Order sizes scale by 4, so $\sqrt{Q/V}$ scales by 2: 8 bp per unit traded. | correct | 4 x sqrt(4) |
| l11-turnover | screens[8].widget.tests | 11 hidden tests: the model solution passes, the starter fails | correct | grade-all --code (page grader under Pyodide); mutants in script section D |
| l11-turnover | screens[10].widget.tests | 7 hidden tests: the model solution passes, the starter fails | correct | grade-all --code (page grader under Pyodide); mutants in script section D |
| l12-benchmark | objectives[0] | Compare a strategy with buy and hold on the same data. | correct | lesson header |
| l12-benchmark | objectives[1] | Report beta, alpha and hit rate beside the Sharpe ratio. | correct | lesson header |
| l12-benchmark | screens[0].prose | Rule A turned £1m into £1.16m over five years, net of costs. Over the same five years, buying the share on ... | correct | £1,160,461 against £947,384 (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[0].widget.options[0].text | A beat the simplest alternative, but a Sharpe of 0.27 is still a weak result. | correct | £1,160,461 against £947,384 (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[0].widget.options[1].text | A is a strong strategy: it beat the market by 21 points. | correct | £1,160,461 against £947,384 (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[0].widget.options[1].why | Beating a share that lost money is a low bar. A's own Sharpe is 0.27, with a 23% drawdown. | correct | £1,160,461 against £947,384 (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[0].widget.options[2].text | The comparison is unfair: buy and hold trades far less. | correct | £1,160,461 against £947,384 (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[0].widget.options[2].why | Trading less is part of what we are testing. Same money, same data, same costs: that is the fair test. | correct | £1,160,461 against £947,384 (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[0].widget.options[3].text | A lost to buy and hold. | correct | £1,160,461 against £947,384 (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[0].widget.options[3].why | Read the end of the lines: A ends at £1.16m, buy and hold at £947k. | correct | £1,160,461 against £947,384 (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[0].hints[0].text | Two questions: did A beat the alternative, and was A good on its own? | correct | £1,160,461 against £947,384 (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[0].hints[1].text | Compare the two line ends. | correct | £1,160,461 against £947,384 (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[0].hints[2].text | A wins the comparison, yet its own Sharpe is only 0.27. | correct | £1,160,461 against £947,384 (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[0].feedback.generic | Not quite right. Judge A against the alternative and on its own numbers. | correct | £1,160,461 against £947,384 (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[0].explain.text | That comparison is the **benchmark**: the result of the simplest thing with the same money and data. A beat... | correct | £1,160,461 against £947,384 (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[1].prose | A long-or-flat version of rule A: long after an up day, flat after a down day. Each dot is one day of 2020:... | correct | least-squares slope of the plotted points 0.4847 (script); beta of a long-or-flat rule 0.42 to 0.58 on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l12-benchmark | screens[1].question | What slope fits the cloud best? Give 2 decimal places. | correct | least-squares slope of the plotted points 0.4847 (script); beta of a long-or-flat rule 0.42 to 0.58 on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l12-benchmark | screens[1].widget.answer | 0.4847 | correct | least-squares slope of the plotted points 0.4847 (script); beta of a long-or-flat rule 0.42 to 0.58 on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l12-benchmark | screens[1].widget.accept | 0.48, within 0.06 | correct | least-squares slope of the plotted points 0.4847 (script); beta of a long-or-flat rule 0.42 to 0.58 on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l12-benchmark | screens[1].widget.wrong[0].value | 1 | correct | least-squares slope of the plotted points 0.4847 (script); beta of a long-or-flat rule 0.42 to 0.58 on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l12-benchmark | screens[1].widget.wrong[1].value | 0 | correct | least-squares slope of the plotted points 0.4847 (script); beta of a long-or-flat rule 0.42 to 0.58 on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l12-benchmark | screens[1].hints[0].text | Watch the SSE as you move the slope. | correct | least-squares slope of the plotted points 0.4847 (script); beta of a long-or-flat rule 0.42 to 0.58 on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l12-benchmark | screens[1].hints[1].text | Flat days sit on the axis; long days scatter around the diagonal, off it on the days the rule enters or exi... | correct | least-squares slope of the plotted points 0.4847 (script); beta of a long-or-flat rule 0.42 to 0.58 on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l12-benchmark | screens[1].hints[2].text | Somewhere near a half. | correct | least-squares slope of the plotted points 0.4847 (script); beta of a long-or-flat rule 0.42 to 0.58 on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l12-benchmark | screens[1].feedback.generic | Not quite right. Move the slope until the SSE stops falling. | correct | least-squares slope of the plotted points 0.4847 (script); beta of a long-or-flat rule 0.42 to 0.58 on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l12-benchmark | screens[1].feedback.byKey.one | A slope of 1 fits only the days it is long. The flat days pull the fit down. | correct | least-squares slope of the plotted points 0.4847 (script); beta of a long-or-flat rule 0.42 to 0.58 on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l12-benchmark | screens[1].feedback.byKey.zero | A flat line fits only the flat days. | correct | least-squares slope of the plotted points 0.4847 (script); beta of a long-or-flat rule 0.42 to 0.58 on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l12-benchmark | screens[1].explain.text | The least-squares slope is 0.48. That slope of the strategy's returns on the benchmark's is **beta**: how m... | correct | least-squares slope of the plotted points 0.4847 (script); beta of a long-or-flat rule 0.42 to 0.58 on 40 fresh seeds (Monte Carlo and fresh seeds (script section C)) |
| l12-benchmark | screens[2].prose | Now a rule that holds the share every day. Its daily returns are buy and hold's. The intercept of the fitte... | correct | y = x has slope 1 and intercept 0 |
| l12-benchmark | screens[2].widget.options[0].text | Beta 1, alpha 0 | correct | y = x has slope 1 and intercept 0 |
| l12-benchmark | screens[2].widget.options[1].text | Beta 0, alpha 1 | correct | y = x has slope 1 and intercept 0 |
| l12-benchmark | screens[2].widget.options[1].why | You swapped them. The dots sit on the line $y = x$: slope 1, intercept 0. | correct | y = x has slope 1 and intercept 0 |
| l12-benchmark | screens[2].widget.options[2].text | Beta 1, alpha equal to its return | correct | y = x has slope 1 and intercept 0 |
| l12-benchmark | screens[2].widget.options[2].why | Its whole return is the market's, carried by beta. Nothing is left for alpha. | correct | y = x has slope 1 and intercept 0 |
| l12-benchmark | screens[2].widget.options[3].text | Beta 0.5, alpha 0 | correct | y = x has slope 1 and intercept 0 |
| l12-benchmark | screens[2].widget.options[3].why | That was the long-or-flat rule. This one is always long. | correct | y = x has slope 1 and intercept 0 |
| l12-benchmark | screens[2].hints[0].text | Where do the dots lie? | correct | y = x has slope 1 and intercept 0 |
| l12-benchmark | screens[2].hints[1].text | The line through them is $y = x$. | correct | y = x has slope 1 and intercept 0 |
| l12-benchmark | screens[2].hints[2].text | Slope 1, intercept 0. | correct | y = x has slope 1 and intercept 0 |
| l12-benchmark | screens[2].feedback.generic | Not quite right. Read the slope and the intercept of $y = x$. | correct | y = x has slope 1 and intercept 0 |
| l12-benchmark | screens[2].explain.text | A rule that only holds the share has beta 1 and alpha 0: its "skill" is the market. Any return it shows cam... | correct | y = x has slope 1 and intercept 0 |
| l12-benchmark | screens[3].prose | Rule A itself goes long or short, so it is not a bet on the market. Over five years its daily mean return i... | correct | recomputed (script section A); beta 0.0138, information ratio 0.13 (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[3].question | What is rule A's annual alpha, in %? Give 1 decimal place. | correct | recomputed (script section A); beta 0.0138, information ratio 0.13 (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[3].widget.answer | 0.0417 | correct | recomputed (script section A); beta 0.0138, information ratio 0.13 (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[3].widget.accept | 4.2% ($(0.0166 - 0.0138 \times 0.0035) \times 252$) | correct | recomputed (script section A); beta 0.0138, information ratio 0.13 (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[3].widget.wrong[0].value | 0.000165 | correct | recomputed (script section A); beta 0.0138, information ratio 0.13 (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[3].widget.wrong[1].value | 0.033 | correct | recomputed (script section A); beta 0.0138, information ratio 0.13 (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[3].hints[0].text | Alpha per day is the mean minus beta times the benchmark's mean. | correct | recomputed (script section A); beta 0.0138, information ratio 0.13 (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[3].hints[1].text | The fit line is nearly flat. | correct | recomputed (script section A); beta 0.0138, information ratio 0.13 (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[3].hints[2].text | $(0.0166 - 0.00005) \times 252$. | correct | recomputed (script section A); beta 0.0138, information ratio 0.13 (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[3].feedback.generic | Not quite right. Take beta times the benchmark's mean off A's mean, then multiply by 252. | correct | recomputed (script section A); beta 0.0138, information ratio 0.13 (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[3].feedback.byKey.daily | That is alpha per day. Multiply by 252. | correct | recomputed (script section A); beta 0.0138, information ratio 0.13 (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[3].feedback.byKey.excess | That is the plain excess return. Alpha removes only beta times the benchmark. | correct | recomputed (script section A); beta 0.0138, information ratio 0.13 (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[3].explain.text | With beta 0.01, almost none of A's return is market: alpha is 4.2% a year. A flat fit line is what a market... | correct | recomputed (script section A); beta 0.0138, information ratio 0.13 (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[4].prose | The **hit rate** is the share of days with a position on which the strategy made money. Days with no positi... | correct | recomputed (script section A) |
| l12-benchmark | screens[4].question | What is the hit rate over these eight days? Give 3 decimal places. | correct | recomputed (script section A) |
| l12-benchmark | screens[4].widget.answer | 0.5 | correct | recomputed (script section A) |
| l12-benchmark | screens[4].widget.accept | 0.5: 3 hits on 6 active days | correct | recomputed (script section A) |
| l12-benchmark | screens[4].widget.wrong[0].value | 0.375 | correct | recomputed (script section A) |
| l12-benchmark | screens[4].widget.wrong[1].value | 0.625 | correct | recomputed (script section A) |
| l12-benchmark | screens[4].hints[0].text | Which days have a position? | correct | recomputed (script section A) |
| l12-benchmark | screens[4].hints[1].text | Days 3 and 6 are flat. | correct | recomputed (script section A) |
| l12-benchmark | screens[4].hints[2].text | Positive strategy returns on active days: 1, 4, 7. That is 3 of 6. | correct | recomputed (script section A) |
| l12-benchmark | screens[4].feedback.generic | Not quite right. Count positive strategy returns among the six days with a position. | correct | recomputed (script section A) |
| l12-benchmark | screens[4].feedback.byKey.all | You divided by all 8 days. Flat days are left out. | correct | recomputed (script section A) |
| l12-benchmark | screens[4].feedback.byKey.bench | You counted buy and hold's up days. Use the strategy's column. | correct | recomputed (script section A) |
| l12-benchmark | screens[4].explain.text | Days 1, 4 and 7 made money; days 2, 5 and 8 lost. That is 0.5 on six active days. A short on day 4 is a hit... | correct | recomputed (script section A) |
| l12-benchmark | screens[5].prose | A pitch shows a long-only rule with a Sharpe ratio of 1.1 over a bull market, and calls it skill. Over the ... | correct | CAPM regression: beta 0.95, alpha -0.5% |
| l12-benchmark | screens[5].question | What does the Sharpe of 1.1 show? | correct | CAPM regression: beta 0.95, alpha -0.5% |
| l12-benchmark | screens[5].widget.options[0].text | The market's return, carried by a beta of 0.95; the rule added nothing. | correct | CAPM regression: beta 0.95, alpha -0.5% |
| l12-benchmark | screens[5].widget.options[1].text | Skill: any Sharpe above 1 is good. | correct | CAPM regression: beta 0.95, alpha -0.5% |
| l12-benchmark | screens[5].widget.options[1].why | A Sharpe above 1 is what holding the index gave. The rule's alpha is negative. | correct | CAPM regression: beta 0.95, alpha -0.5% |
| l12-benchmark | screens[5].widget.options[2].text | Almost the index's skill, so a good rule. | correct | CAPM regression: beta 0.95, alpha -0.5% |
| l12-benchmark | screens[5].widget.options[2].why | The index has no skill to match. It is the thing a rule must beat. | correct | CAPM regression: beta 0.95, alpha -0.5% |
| l12-benchmark | screens[5].widget.options[3].text | Half skill, half market. | correct | CAPM regression: beta 0.95, alpha -0.5% |
| l12-benchmark | screens[5].widget.options[3].why | Alpha is −0.5%: none of it is skill. | correct | CAPM regression: beta 0.95, alpha -0.5% |
| l12-benchmark | screens[5].hints[0].text | What would holding the index have given? | correct | CAPM regression: beta 0.95, alpha -0.5% |
| l12-benchmark | screens[5].hints[1].text | Compare the Sharpe row. | correct | CAPM regression: beta 0.95, alpha -0.5% |
| l12-benchmark | screens[5].hints[2].text | Beta near 1 and alpha below 0: the market, minus a little. | correct | CAPM regression: beta 0.95, alpha -0.5% |
| l12-benchmark | screens[5].feedback.generic | Not quite right. Look at beta and alpha before the Sharpe. | correct | CAPM regression: beta 0.95, alpha -0.5% |
| l12-benchmark | screens[5].explain.text | With beta 0.95 the rule is the index, minus 0.5% a year. Its Sharpe comes from the bull market. The same tr... | correct | CAPM regression: beta 0.95, alpha -0.5% |
| l12-benchmark | screens[6].prose | Edge case: a rule that is flat every day. Its returns are all 0. The benchmark moves as usual. | correct | covariance with a constant is 0; 0/0 hit rate |
| l12-benchmark | screens[6].widget.options[0].text | Beta 0, hit rate `nan` | correct | covariance with a constant is 0; 0/0 hit rate |
| l12-benchmark | screens[6].widget.options[1].text | Beta 0, hit rate 0 | correct | covariance with a constant is 0; 0/0 hit rate |
| l12-benchmark | screens[6].widget.options[1].why | 0 says every trade lost. There were no trades to win or lose. | correct | covariance with a constant is 0; 0/0 hit rate |
| l12-benchmark | screens[6].widget.options[2].text | Beta `nan`, hit rate 0.5 | correct | covariance with a constant is 0; 0/0 hit rate |
| l12-benchmark | screens[6].widget.options[2].why | The benchmark varies, so the slope is defined: 0. A hit rate of 0.5 invents trades. | correct | covariance with a constant is 0; 0/0 hit rate |
| l12-benchmark | screens[6].widget.options[3].text | Raise an error | correct | covariance with a constant is 0; 0/0 hit rate |
| l12-benchmark | screens[6].widget.options[3].why | A flat rule is a normal result of a parameter sweep. Report it. | correct | covariance with a constant is 0; 0/0 hit rate |
| l12-benchmark | screens[6].hints[0].text | The dots all sit on the flat axis. | correct | covariance with a constant is 0; 0/0 hit rate |
| l12-benchmark | screens[6].hints[1].text | The fitted slope is 0. | correct | covariance with a constant is 0; 0/0 hit rate |
| l12-benchmark | screens[6].hints[2].text | No active days means no hit rate. | correct | covariance with a constant is 0; 0/0 hit rate |
| l12-benchmark | screens[6].feedback.generic | Not quite right. Ask which of the two can be computed. | correct | covariance with a constant is 0; 0/0 hit rate |
| l12-benchmark | screens[6].explain.text | The covariance with the benchmark is 0, so beta is 0. The hit rate divides by the number of active days, 0,... | correct | covariance with a constant is 0; 0/0 hit rate |
| l12-benchmark | screens[7].prose | What you fitted, as formulas. Regress the strategy's daily returns on the benchmark's: $$r_t = a + \beta\, ... | correct | OLS slope and intercept (Sharpe 1964; Jensen 1968) |
| l12-benchmark | screens[7].question | A rule's daily mean is 0.04%, the benchmark's is 0.03% and beta is 0.5. What is its annual alpha? | correct | OLS slope and intercept (Sharpe 1964; Jensen 1968) |
| l12-benchmark | screens[7].widget.options[0].text | 6.3% | correct | OLS slope and intercept (Sharpe 1964; Jensen 1968) |
| l12-benchmark | screens[7].widget.options[1].text | 2.5% | correct | OLS slope and intercept (Sharpe 1964; Jensen 1968) |
| l12-benchmark | screens[7].widget.options[1].why | You took the whole benchmark mean off: $0.04 - 0.03$. Take off only beta times it. | correct | OLS slope and intercept (Sharpe 1964; Jensen 1968) |
| l12-benchmark | screens[7].widget.options[2].text | 0.025% | correct | OLS slope and intercept (Sharpe 1964; Jensen 1968) |
| l12-benchmark | screens[7].widget.options[2].why | That is alpha per day. Multiply by 252. | correct | OLS slope and intercept (Sharpe 1964; Jensen 1968) |
| l12-benchmark | screens[7].widget.options[3].text | 10.1% | correct | OLS slope and intercept (Sharpe 1964; Jensen 1968) |
| l12-benchmark | screens[7].widget.options[3].why | That is the whole return, $0.04 \times 252$, with nothing removed. | correct | OLS slope and intercept (Sharpe 1964; Jensen 1968) |
| l12-benchmark | screens[7].feedback.generic | Not quite right. Daily mean minus beta times the benchmark's, times 252. | correct | OLS slope and intercept (Sharpe 1964; Jensen 1968) |
| l12-benchmark | screens[7].explain.text | $0.04 - 0.015 = 0.025\%$ a day of return the market does not explain, so $0.025 \times 252 = 6.3\%$ a year. | correct | OLS slope and intercept (Sharpe 1964; Jensen 1968) |
| l12-benchmark | screens[8].prose | `buy_and_hold(bars, cash0)` buys as many whole shares as `cash0` buys at the first open, pays `trade_cost` ... | correct | mutants through the page grader (script section D); 200 x £50 + £3 |
| l12-benchmark | screens[8].question | Complete `buy_and_hold(bars, cash0)` and `beta_alpha(strat_returns, bench_returns, periods=252)`. | correct | mutants through the page grader (script section D); 200 x £50 + £3 |
| l12-benchmark | screens[8].widget.how | Check runs 8 hidden tests: two use hand frames: `hand` has opens £50, £51, £49 and closes £50.50, £50, £52.... | correct | mutants through the page grader (script section D); 200 x £50 + £3 |
| l12-benchmark | screens[8].hints[0].text | `int(cash0 // o0)` shares. | correct | mutants through the page grader (script section D); 200 x £50 + £3 |
| l12-benchmark | screens[8].hints[1].text | `trade_cost(shares, o0)` is the one entry cost. | correct | mutants through the page grader (script section D); 200 x £50 + £3 |
| l12-benchmark | screens[8].hints[2].text | Beta: `d["s"].cov(d["b"]) / d["b"].var()`; alpha: `(d["s"].mean() - beta * d["b"].mean()) * periods`. | correct | mutants through the page grader (script section D); 200 x £50 + £3 |
| l12-benchmark | screens[8].feedback.generic | Not quite right. Check the entry cost and the rounding of the pair. | correct | mutants through the page grader (script section D); 200 x £50 + £3 |
| l12-benchmark | screens[8].explain.text | 200 shares at £50 cost £10,000 plus £3 (£1 commission, £2 spread), so cash is −£3. The benchmark pays its c... | correct | mutants through the page grader (script section D); 200 x £50 + £3 |
| l12-benchmark | screens[9].prose | One dict for the tear sheet. `positions[t]` is the exposure held over day `t`; the three inputs line up by ... | correct | mutants through the page grader (script section D); metrics reproduced (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[9].widget.how | Check runs 6 hidden tests: the key set, two hand cases, a rule that never trades (hit rate `nan`, beta 0) a... | correct | mutants through the page grader (script section D); metrics reproduced (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[9].hints[0].text | `active = r[pos.iloc[1:] != 0]`. | correct | mutants through the page grader (script section D); metrics reproduced (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[9].hints[1].text | `hit = float((active > 0).mean())` if there are active days. | correct | mutants through the page grader (script section D); metrics reproduced (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[9].hints[2].text | Each value is a call to an earlier function, rounded to 4 places. | correct | mutants through the page grader (script section D); metrics reproduced (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[9].feedback.generic | Not quite right. Find the first key that differs and check its function. | correct | mutants through the page grader (script section D); metrics reproduced (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[9].explain.text | On the full data rule A gives Sharpe 0.2692, maximum drawdown −0.2311, turnover 1.0351 and beta 0.0138. Eve... | imprecise | l6 net_sharpe_table gives rule A 0.195 at 2 bp and metrics gives 0.269: the two reports of the learner's own repository do disagree (script B) |
| l12-benchmark | screens[10].prose | The tear sheet's picture: `plot_tearsheet(equity, bench)` returns a figure with two axes. The top, titled "... | correct | grade-all solution check |
| l12-benchmark | screens[10].canvas.left.params.x | index | correct | grade-all solution check |
| l12-benchmark | screens[10].canvas.left.params.yLabel | £ | correct | grade-all solution check |
| l12-benchmark | screens[10].canvas.left.params.series[0].values | [100, 110, 99, 120] | correct | grade-all solution check |
| l12-benchmark | screens[10].canvas.left.params.series[1].values | [100, 105, 103, 104] | correct | grade-all solution check |
| l12-benchmark | screens[10].canvas.right.params.x | index | correct | grade-all solution check |
| l12-benchmark | screens[10].canvas.right.params.format | pct | correct | grade-all solution check |
| l12-benchmark | screens[10].canvas.right.params.series[0].values | [0, 0, -0.1, 0] | correct | grade-all solution check |
| l12-benchmark | screens[10].widget.how | Check runs 7 hidden tests on the figure your function returns: the number of axes and lines, the titles, th... | correct | grade-all solution check |
| l12-benchmark | screens[10].hints[0].text | Two `plot` calls on `top`, one on `bottom`. | correct | grade-all solution check |
| l12-benchmark | screens[10].hints[1].text | `bottom.plot(list(drawdown(equity)))`. | correct | grade-all solution check |
| l12-benchmark | screens[10].hints[2].text | Add `label=` to each top line and `set_title` on both axes. | correct | grade-all solution check |
| l12-benchmark | screens[10].feedback.generic | Not quite right. Read which test failed: the count, a title or the values. | correct | grade-all solution check |
| l12-benchmark | screens[10].explain.text | A reviewer reads this figure before any number: does the strategy beat the benchmark, and how deep and long... | correct | grade-all solution check |
| l12-benchmark | screens[11].prose | The first table of a strategy pitch: rule A against buy and hold on `make_bars()`, from `metrics`, net of c... | correct | table reproduced (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[11].widget.options[0].text | Net Sharpe 0.27 (buy and hold 0.05), drawdown −23%, beta 0.01: weak. | correct | table reproduced (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[11].widget.options[1].text | Beat buy and hold by 4 points a year over the five years. | correct | table reproduced (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[11].widget.options[1].why | True, but it leaves out risk and drawdown. A reviewer reads that as hiding them. | correct | table reproduced (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[11].widget.options[2].text | Right on half of all days, the same hit rate as buy and hold. | correct | table reproduced (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[11].widget.options[2].why | A hit rate of 0.50 says nothing about how big the wins and losses are. | correct | table reproduced (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[11].widget.options[3].text | Gross Sharpe 0.66 over five years of daily data. | imprecise | gross Sharpe is 0.60 in l6 (equity change over £1m) and 0.66 here (pct_change): two conventions for one rule, never reconciled (script B) |
| l12-benchmark | screens[11].widget.options[3].why | That is before costs. The table is net, and the note must lead with net. | correct | table reproduced (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[11].hints[0].text | What does a reviewer check first? | correct | table reproduced (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[11].hints[1].text | Net Sharpe, drawdown and beta are on the table. | correct | table reproduced (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[11].hints[2].text | Net of costs, against the benchmark, with drawdown. | correct | table reproduced (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[11].feedback.generic | Not quite right. Lead with the net risk-adjusted result and its context. | correct | table reproduced (engine run on make_bars() (script section B)) |
| l12-benchmark | screens[11].explain.text | A reviewer looks first at the net Sharpe beside the benchmark's, then the drawdown, then beta to see where ... | correct | table reproduced (engine run on make_bars() (script section B)) |
| l12-benchmark | summary.ideas[0] | The benchmark is the simplest thing done with the same money, data and costs: here, buy and hold of the share. | correct | OLS; restates screens 1 to 4 |
| l12-benchmark | summary.ideas[1] | Beta is the slope of the strategy's daily returns on the benchmark's; alpha is the annualised intercept, wh... | correct | OLS; restates screens 1 to 4 |
| l12-benchmark | summary.ideas[2] | A tear sheet leads with net Sharpe against the benchmark's, maximum drawdown and beta. | correct | OLS; restates screens 1 to 4 |
| l12-benchmark | summary.formula.name | Beta and alpha | correct | OLS; restates screens 1 to 4 |
| l12-benchmark | summary.formula.tex | \beta = \frac{\text{Cov}(r, b)}{Var(b)}, \qquad \alpha = 252\,(\bar r - \beta\,\bar b) | correct | OLS; restates screens 1 to 4 |
| l12-benchmark | summary.formula.note | Hit rate counts only days with a position; with none it is undefined. | correct | OLS; restates screens 1 to 4 |
| l12-benchmark | summary.trap | A high Sharpe whose beta explains it is the market's return, not the strategy's skill. | correct | OLS; restates screens 1 to 4 |
| l12-benchmark | quiz[0].prose | A strategy holds the share half the days and is flat the rest, choosing days at random. | correct | beta is the mean exposure when the timing is independent of returns |
| l12-benchmark | quiz[0].widget.options[0].text | 0.5 | correct | beta is the mean exposure when the timing is independent of returns |
| l12-benchmark | quiz[0].widget.options[1].text | 1 | correct | beta is the mean exposure when the timing is independent of returns |
| l12-benchmark | quiz[0].widget.options[1].why | On flat days its return is 0 whatever the market does. That halves the slope. | correct | beta is the mean exposure when the timing is independent of returns |
| l12-benchmark | quiz[0].widget.options[2].text | 0 | correct | beta is the mean exposure when the timing is independent of returns |
| l12-benchmark | quiz[0].widget.options[2].why | On half the days it moves one for one with the market. | correct | beta is the mean exposure when the timing is independent of returns |
| l12-benchmark | quiz[0].widget.options[3].text | 2 | correct | beta is the mean exposure when the timing is independent of returns |
| l12-benchmark | quiz[0].widget.options[3].why | Beta above 1 needs leverage. | correct | beta is the mean exposure when the timing is independent of returns |
| l12-benchmark | quiz[0].feedback.generic | Not quite right. Average the exposure over the days. | correct | beta is the mean exposure when the timing is independent of returns |
| l12-benchmark | quiz[0].explain.text | Beta is the average exposure to the market when the choice of days is unrelated to returns: half the days a... | correct | beta is the mean exposure when the timing is independent of returns |
| l12-benchmark | quiz[1].prose | Daily means: strategy 0.05%, benchmark 0.04%. Beta is 1.2. | correct | recomputed (script section A) |
| l12-benchmark | quiz[1].widget.answer | 0.00504 | correct | recomputed (script section A) |
| l12-benchmark | quiz[1].widget.accept | 0.504% a year: $(0.05 - 1.2 \times 0.04) \times 252$ | correct | recomputed (script section A) |
| l12-benchmark | quiz[1].widget.wrong[0].value | 0.0252 | correct | recomputed (script section A) |
| l12-benchmark | quiz[1].feedback.generic | Not quite right. Mean minus beta times the benchmark's mean, times 252. | correct | recomputed (script section A) |
| l12-benchmark | quiz[1].feedback.byKey.excess | That subtracts the benchmark once. Beta is 1.2, so subtract 1.2 times it. | correct | recomputed (script section A) |
| l12-benchmark | quiz[1].explain.text | $0.05 - 1.2 \times 0.04 = 0.002\%$ a day, times 252 is 0.504% a year. Most of the return is beta. | correct | recomputed (script section A) |
| l12-benchmark | quiz[2].prose | A strategy is active on 200 days and makes money on 110 of them. It is flat on 52 more days. | correct | 110 / 200 |
| l12-benchmark | quiz[2].widget.options[0].text | 0.55 | correct | 110 / 200 |
| l12-benchmark | quiz[2].widget.options[1].text | 0.44 | correct | 110 / 200 |
| l12-benchmark | quiz[2].widget.options[1].why | You divided by all 252 days. Flat days are left out. | correct | 110 / 200 |
| l12-benchmark | quiz[2].widget.options[2].text | 0.64 | correct | 110 / 200 |
| l12-benchmark | quiz[2].widget.options[2].why | You counted the flat days as hits: 162 of 252. | correct | 110 / 200 |
| l12-benchmark | quiz[2].widget.options[3].text | 1.22 | correct | 110 / 200 |
| l12-benchmark | quiz[2].widget.options[3].why | You divided hits by misses: 110 over 90. Use hits over active days: 110 over 200. | correct | 110 / 200 |
| l12-benchmark | quiz[2].feedback.generic | Not quite right. Hits over active days. | correct | 110 / 200 |
| l12-benchmark | quiz[2].explain.text | $110/200 = 0.55$. The 52 flat days are neither hits nor misses. | correct | 110 / 200 |
| l12-benchmark | quiz[3].prose | A report compares a strategy's gross equity curve with buy and hold net of its entry cost. | correct | net against net |
| l12-benchmark | quiz[3].widget.options[0].text | The strategy pays no costs in the comparison while the benchmark does, which flatters the strategy. | correct | net against net |
| l12-benchmark | quiz[3].widget.options[1].text | Nothing: the benchmark should always pay costs. | correct | net against net |
| l12-benchmark | quiz[3].widget.options[1].why | It should, and so should the strategy. Compare both net. | correct | net against net |
| l12-benchmark | quiz[3].widget.options[2].text | Buy and hold should be gross too, so it is fair the other way. | correct | net against net |
| l12-benchmark | quiz[3].widget.options[2].why | Both gross hides the strategy's much larger cost bill. | correct | net against net |
| l12-benchmark | quiz[3].widget.options[3].text | Benchmarks never trade. | correct | net against net |
| l12-benchmark | quiz[3].widget.options[3].why | Buy and hold trades once, at the entry. | correct | net against net |
| l12-benchmark | quiz[3].feedback.generic | Not quite right. Who pays costs in this comparison? | correct | net against net |
| l12-benchmark | quiz[3].explain.text | The strategy trades every day and the benchmark once. Leaving the strategy's costs out hides the largest di... | correct | net against net |
| l12-benchmark | screens[8].widget.tests | 8 hidden tests: the model solution passes, the starter fails | correct | grade-all --code (page grader under Pyodide); mutants in script section D |
| l12-benchmark | screens[9].widget.tests | 6 hidden tests: the model solution passes, the starter fails | correct | grade-all --code (page grader under Pyodide); mutants in script section D |
| l12-benchmark | screens[10].widget.tests | 7 hidden tests: the model solution passes, the starter fails | correct | grade-all --code (page grader under Pyodide); mutants in script section D |
| review-1 | items[0].prose | `run_loop` runs over 250 daily bars. At each bar it hands `decide` the history `bars.iloc[: t + 1]`. | correct | 250 x 251 / 2 |
| review-1 | items[0].question | How many rows does it hand over in total, across all 250 calls? | correct | 250 x 251 / 2 |
| review-1 | items[0].widget.answer | 31375 | correct | 250 x 251 / 2; key checked against the screen |
| review-1 | items[0].widget.accept | 31,375: 1 + 2 + ... + 250 = 250 × 251 / 2. | correct | 250 x 251 / 2 |
| review-1 | items[0].widget.wrong[0].value | 250 | correct | 250 x 251 / 2; key checked against the screen |
| review-1 | items[0].widget.wrong[1].value | 62500 | correct | 250 x 251 / 2; key checked against the screen |
| review-1 | items[0].widget.wrong[2].value | 31125 | correct | 250 x 251 / 2; key checked against the screen |
| review-1 | items[0].feedback.generic | Not quite right. Call $t$ hands over $t + 1$ rows; add them up. | correct | 250 x 251 / 2 |
| review-1 | items[0].feedback.byKey.n | 250 is the number of calls. Each call hands over more rows than the last. | correct | 250 x 251 / 2 |
| review-1 | items[0].feedback.byKey.sq | That counts 250 rows on every call. The first call sees 1 row, the last 250. | correct | 250 x 251 / 2 |
| review-1 | items[0].feedback.byKey.off | That adds 0 to 249. Bar $t$'s history includes bar $t$, so the counts run 1 to 250. | correct | 250 x 251 / 2 |
| review-1 | items[0].explain.text | The sizes are 1, 2, ..., 250, which sum to $250 \times 251 / 2 = 31{,}375$. That is why the loop is slow on... | correct | 250 x 251 / 2 |
| review-1 | items[1].prose | Four candidate vectorised momentum rules with a 5-day lookback, meant to match the event loop. | correct | pandas documentation; same rule as l1 |
| review-1 | items[1].widget.options[0].text | `np.sign(close.pct_change(5)).fillna(0)` | correct | pandas documentation; same rule as l1 |
| review-1 | items[1].widget.options[1].text | `np.sign(close.pct_change(5).shift(-1)).fillna(0)` | correct | pandas documentation; same rule as l1 |
| review-1 | items[1].widget.options[1].why | `shift(-1)` moves tomorrow's value up to today. The loop cannot see tomorrow, so the two disagree wherever ... | correct | pandas documentation; same rule as l1 |
| review-1 | items[1].widget.options[2].text | `np.sign(close.pct_change(-5)).fillna(0)` | correct | pandas documentation; same rule as l1 |
| review-1 | items[1].widget.options[2].why | A negative period compares today with five bars ahead. That is the future return, not the past one. | correct | pandas documentation; same rule as l1 |
| review-1 | items[1].widget.options[3].text | `np.sign(close.pct_change(5))` | correct | pandas documentation; same rule as l1 |
| review-1 | items[1].widget.options[3].why | Without `fillna(0)` the first five targets are NaN, where the loop returns 0. | correct | pandas documentation; same rule as l1 |
| review-1 | items[1].feedback.generic | Not quite right. Find the rule that uses only bars up to $t$ and has no NaN. | correct | pandas documentation; same rule as l1 |
| review-1 | items[1].explain.text | Only `np.sign(close.pct_change(5)).fillna(0)` uses bars $t - 5$ to $t$ and fills the warm-up with 0. Two of... | correct | pandas documentation; same rule as l1 |
| review-1 | items[2].prose | A rule runs after the close on Thursday 14 May. It may use a company's quarterly sales, published on 30 Apr... | correct | point-in-time rule |
| review-1 | items[2].question | Which inputs can `decide` use on 14 May? | correct | point-in-time rule |
| review-1 | items[2].widget.options[0].text | Thursday's bar and the quarterly sales, but not the May survey | correct | point-in-time rule |
| review-1 | items[2].widget.options[1].text | All three: the May survey describes a month that has started | correct | point-in-time rule |
| review-1 | items[2].widget.options[1].why | You went by the period the survey covers. It is not published until 1 June, so on 14 May nobody could read it. | correct | point-in-time rule |
| review-1 | items[2].widget.options[2].text | Only Thursday's bar | correct | point-in-time rule |
| review-1 | items[2].widget.options[2].why | The quarterly sales were published on 30 April, two weeks earlier. They are known on 14 May. | correct | point-in-time rule |
| review-1 | items[2].feedback.generic | Not quite right. For each input, ask when it was published. | correct | point-in-time rule |
| review-1 | items[2].explain.text | A value is usable when it is published, not when the period it describes happens. The sales came out on 30 ... | correct | point-in-time rule |
| review-1 | items[3].prose | A bar from a download: open 101.50, high 101.20, low 100.40, close 100.90, volume 1,850,000. | correct | body 100.90 to 101.50, high 101.20 |
| review-1 | items[3].widget.options[0].text | `"high-below-body"` | correct | body 100.90 to 101.50, high 101.20 |
| review-1 | items[3].widget.options[1].text | `"low-above-body"` | correct | body 100.90 to 101.50, high 101.20 |
| review-1 | items[3].widget.options[1].why | The low, 100.40, is below both the open and the close. It passes. | correct | body 100.90 to 101.50, high 101.20 |
| review-1 | items[3].widget.options[2].text | None: the high is above the close | correct | body 100.90 to 101.50, high 101.20 |
| review-1 | items[3].widget.options[2].why | You compared the high with the close only. The open, 101.50, is above the high, which no trade can do. | correct | body 100.90 to 101.50, high 101.20 |
| review-1 | items[3].feedback.generic | Not quite right. Compare the high with both the open and the close. | correct | body 100.90 to 101.50, high 101.20 |
| review-1 | items[3].explain.text | The body runs from 100.90 to 101.50. A high of 101.20 sits inside it, so the bar is impossible. Checking ag... | correct | body 100.90 to 101.50, high 101.20 |
| review-1 | items[4].prose | A cache keyed by ticker only starts empty. Requests, in order: MSFT 2020 to 2022, AAPL 2019 to 2023, MSFT 2... | correct | cache keyed by ticker |
| review-1 | items[4].widget.options[0].text | The 2020 to 2022 MSFT file, with no download | correct | cache keyed by ticker |
| review-1 | items[4].widget.options[1].text | A fresh 2018 to 2023 download | correct | cache keyed by ticker |
| review-1 | items[4].widget.options[1].why | The cache finds `MSFT.csv` and returns it before the network is asked. Dates are not in the key. | correct | cache keyed by ticker |
| review-1 | items[4].widget.options[2].text | An error, because the file starts in 2020 | correct | cache keyed by ticker |
| review-1 | items[4].widget.options[2].why | Nothing compares the dates: the file name matched, so it is served silently. | correct | cache keyed by ticker |
| review-1 | items[4].feedback.generic | Not quite right. Ask what the file name holds. | correct | cache keyed by ticker |
| review-1 | items[4].explain.text | Keyed by ticker alone, `MSFT.csv` answers every MSFT request with the range cached first. The backtest sile... | correct | cache keyed by ticker |
| review-1 | items[5].prose | A signal of −0.25 with `max_units = 8_000`. The engine holds 1,000 shares. | correct | recomputed (script section A) |
| review-1 | items[5].widget.answer | -3000 | correct | recomputed (script section A) |
| review-1 | items[5].widget.accept | −3,000: target −2,000 minus the 1,000 held. | correct | recomputed (script section A) |
| review-1 | items[5].widget.wrong[0].value | -2000 | correct | recomputed (script section A) |
| review-1 | items[5].widget.wrong[1].value | -1000 | correct | recomputed (script section A) |
| review-1 | items[5].widget.wrong[2].value | 3000 | correct | recomputed (script section A) |
| review-1 | items[5].feedback.generic | Not quite right. Find the target, then subtract the holding. | correct | recomputed (script section A) |
| review-1 | items[5].feedback.byKey.target | −2,000 is the target. The 1,000 long must be sold too. | correct | recomputed (script section A) |
| review-1 | items[5].feedback.byKey.add | You added the holding to the target. Subtract it. | correct | recomputed (script section A) |
| review-1 | items[5].feedback.byKey.sign | The target is −2,000 and the engine holds +1,000, so the order is −2,000 − 1,000 = −3,000, a sale. A positi... | correct | recomputed (script section A) |
| review-1 | items[5].explain.text | The target is $-0.25 \times 8{,}000 = -2{,}000$ shares. The order is $-2{,}000 - 1{,}000 = -3{,}000$. | correct | recomputed (script section A) |
| review-1 | items[6].prose | A desk adds a rule: halve every position on days when the market's volatility is above 30%. Research's sign... | correct | limits act on the target |
| review-1 | items[6].widget.options[0].text | In the target layer, between the signal and the order | correct | limits act on the target |
| review-1 | items[6].widget.options[1].text | Inside `momentum_signal` | correct | limits act on the target |
| review-1 | items[6].widget.options[1].why | That mixes a risk rule into research's opinion. The research log would then show a view nobody holds. | correct | limits act on the target |
| review-1 | items[6].widget.options[2].text | In `orders_from_targets`, by halving each order | correct | limits act on the target |
| review-1 | items[6].widget.options[2].why | Halving orders does not halve the holding: over several days the position still reaches the full target. | correct | limits act on the target |
| review-1 | items[6].feedback.generic | Not quite right. Ask which layer says how much we hold. | correct | limits act on the target |
| review-1 | items[6].explain.text | A rule about how much to hold edits the target. The signal stays research's view, and the order layer still... | correct | limits act on the target |
| review-1 | items[7].prose | A flat account with £12,000 cash sells short 150 shares at £40.00 with a £1.50 fee. The day closes at £39.20. | correct | recomputed (script section A) |
| review-1 | items[7].widget.answer | 12118.5 | correct | recomputed (script section A) |
| review-1 | items[7].widget.accept | £12,118.50: cash 17,998.50 minus 150 × 39.20. | correct | recomputed (script section A) |
| review-1 | items[7].widget.wrong[0].value | 17998.5 | correct | recomputed (script section A) |
| review-1 | items[7].widget.wrong[1].value | 23878.5 | correct | recomputed (script section A) |
| review-1 | items[7].widget.wrong[2].value | 11998.5 | correct | recomputed (script section A) |
| review-1 | items[7].feedback.generic | Not quite right. Cash = 12,000 + 6,000 − 1.50; then add −150 × 39.20. | correct | recomputed (script section A) |
| review-1 | items[7].feedback.byKey.cash | That is the cash alone. The account owes 150 shares, worth −£5,880 at the close. | correct | recomputed (script section A) |
| review-1 | items[7].feedback.byKey.long | You added the shares owed to the cash. A short owes 150 shares, so they count as −£5,880. | correct | recomputed (script section A) |
| review-1 | items[7].feedback.byKey.fill | That marks at the fill price. The day's equity uses the close, £39.20. | correct | recomputed (script section A) |
| review-1 | items[7].explain.text | Cash rises to £17,998.50 and shares go to −150. At £39.20 the shares owed are worth −£5,880, so equity is £... | correct | recomputed (script section A) |
| review-1 | items[8].prose | An engine's equity curve tracks the broker's closely, but sits £3 higher after every trade, and the gap onl... | correct | the gap is one fee per trade |
| review-1 | items[8].widget.options[0].text | `self.cash -= qty * price`, with the cost left out | correct | the gap is one fee per trade |
| review-1 | items[8].widget.options[1].text | `self.cash += qty * price + cost` | correct | the gap is one fee per trade |
| review-1 | items[8].widget.options[1].why | A wrong sign on the trade would move cash by twice the trade's value, thousands of pounds, not £3. | correct | the gap is one fee per trade |
| review-1 | items[8].widget.options[2].text | `self.shares += qty` | correct | the gap is one fee per trade |
| review-1 | items[8].widget.options[2].why | A wrong share count would show up as P&L that follows the price, not a steady £3 a trade. | correct | the gap is one fee per trade |
| review-1 | items[8].widget.options[3].text | `return self.cash + self.shares * price` | correct | the gap is one fee per trade |
| review-1 | items[8].widget.options[3].why | Marking is the same with or without fees. The gap appears only when a trade happens. | correct | the gap is one fee per trade |
| review-1 | items[8].feedback.generic | Not quite right. The gap is exactly one fee per trade. | correct | the gap is one fee per trade |
| review-1 | items[8].explain.text | A gap of exactly one fee per trade means the cost is computed but never taken from cash. The curve looks ri... | correct | the gap is one fee per trade |
| homework-1 | items[0].prose | Join the level's pieces into one engine. At each bar, `decide` sees bars 0 to $t$ and returns a target in s... | correct | mutants through the page grader (script section D) |
| homework-1 | items[0].question | Complete `run_loop_with_portfolio(bars, decide, cash0, fee=0.0)`. | correct | mutants through the page grader (script section D) |
| homework-1 | items[0].widget.how | Check runs 8 hidden tests. `hand_bars()` runs with the up-day rule, with and without a fee, and with a rule... | correct | mutants through the page grader (script section D) |
| homework-1 | items[0].feedback.generic | Not quite right. Each bar: target from `decide(bars.iloc[: t + 1])`, order = target − shares, fill at the c... | correct | mutants through the page grader (script section D) |
| homework-1 | items[0].feedback.byKey.test-2 | With a fee, only bars that trade pay it. Days with an order of 0 must not be charged. | correct | mutants through the page grader (script section D) |
| homework-1 | items[0].feedback.byKey.test-7 | Some bar's equity change does not match the holding times the price move, less the fee. Check that you mark... | wrong | mutants through the page grader (script section D): marking before the fill first fails test 2 |
| homework-1 | items[0].explain.text | Each bar does four things in order: decide on the history, compute the order, fill and pay, then mark. With... | correct | mutants through the page grader (script section D) |
| homework-1 | items[1].prose | Some problems `validate_bars` finds can be repaired safely. Sort by date with a stable sort, and drop repea... | imprecise | the lone-gap test reads the next close, so a repaired value changes when later rows are added (script B); the item does not say to repair before the loop |
| homework-1 | items[1].widget.how | Check runs 10 hidden tests on `messy(...)`, which is already defined. It makes copies of `make_bars(12)` wi... | correct | mutants through the page grader (script section D) |
| homework-1 | items[1].feedback.generic | Not quite right. Sort stably, drop duplicates with `keep="last"`, then fill only closes whose neighbours ar... | correct | mutants through the page grader (script section D) |
| homework-1 | items[1].feedback.byKey.test-4 | The repeated date kept the wrong row. Sort with `kind="stable"` and use `duplicated(keep="last")`, so the l... | correct | mutants through the page grader (script section D) |
| homework-1 | items[1].feedback.byKey.test-7 | A run of two missing closes was filled. Only a lone gap may be filled; a longer one stays missing for `vali... | correct | mutants through the page grader (script section D) |
| homework-1 | items[1].feedback.byKey.test-9 | The input frame changed. Work on `df.copy()`. | correct | mutants through the page grader (script section D) |
| homework-1 | items[1].explain.text | Each repair is safe only within limits: a stable sort keeps the later print later, and one day's missing cl... | correct | mutants through the page grader (script section D) |
| homework-1 | items[2].prose | You are writing the engine's README. It describes what happens on one bar of the event loop, from the bar a... | correct | event-loop order |
| homework-1 | items[2].widget.lines[0].text | Receive bar $t$ and append it to the history | correct | event-loop order |
| homework-1 | items[2].widget.lines[1].text | Call `decide(bars.iloc[: t + 1])` for the signal | correct | event-loop order |
| homework-1 | items[2].widget.lines[2].text | Size the signal into a target in whole shares, with limits | correct | event-loop order |
| homework-1 | items[2].widget.lines[3].text | Order = target − shares held | correct | event-loop order |
| homework-1 | items[2].widget.lines[4].text | Fill the order and pay its cost (at the next open, from lesson 5) | correct | event-loop order |
| homework-1 | items[2].widget.lines[5].text | Update cash and shares, then mark equity at the close | correct | event-loop order |
| homework-1 | items[2].widget.answer | ["s1", "s2", "s3", "s4", "s5", "s6"] | correct | event-loop order; key checked against the screen |
| homework-1 | items[2].feedback.generic | Not quite right. Each step needs the output of the one before. | correct | event-loop order |
| homework-1 | items[2].explain.text | Nothing can decide before the bar exists, size before there is a signal, or trade before there is a target.... | correct | event-loop order |
| homework-1 | items[3].prose | `max_units = 5_000`. Signals over seven days, starting flat: NaN, NaN, 0.4, 0.4, −0.6, 1.3, 0. | correct | recomputed (script section A) |
| homework-1 | items[3].widget.answer | 20000 | correct | recomputed (script section A) |
| homework-1 | items[3].widget.accept | 20,000: targets 0, 0, 2,000, 2,000, −3,000, 5,000, 0; orders 2,000, −5,000, +8,000, −5,000. | correct | recomputed (script section A) |
| homework-1 | items[3].widget.wrong[0].value | 23000 | correct | recomputed (script section A) |
| homework-1 | items[3].widget.wrong[1].value | 0 | correct | recomputed (script section A) |
| homework-1 | items[3].widget.wrong[2].value | 17000 | correct | recomputed (script section A) |
| homework-1 | items[3].feedback.generic | Not quite right. Turn each signal into a target (NaN is 0, cap at ±1), then add the sizes of the orders. | correct | recomputed (script section A) |
| homework-1 | items[3].feedback.byKey.noclip | You sized 1.3 as 6,500 shares. The target is capped at 5,000. | correct | recomputed (script section A) |
| homework-1 | items[3].feedback.byKey.signed | That adds the orders with their signs, which gives the final holding of 0. | correct | recomputed (script section A) |
| homework-1 | items[3].feedback.byKey.noflip | A move from −3,000 to +5,000 is a buy of 8,000, not 5,000. | correct | recomputed (script section A) |
| homework-1 | items[3].explain.text | The targets are 0, 0, 2,000, 2,000, −3,000, 5,000 and 0, with 1.3 capped at 5,000. The orders are 2,000, 0,... | correct | recomputed (script section A) |
| homework-1 | items[4].prose | Six columns a colleague computed from `close` for a daily rule. | correct | pandas documentation: center=True window of 20 reaches 9 bars ahead; full-sample z-score |
| homework-1 | items[4].widget.options[0].text | `close.rolling(20, center=True).mean()` | correct | pandas documentation: center=True window of 20 reaches 9 bars ahead; full-sample z-score |
| homework-1 | items[4].widget.options[1].text | `close.pct_change().shift(-1)` | correct | pandas documentation: center=True window of 20 reaches 9 bars ahead; full-sample z-score |
| homework-1 | items[4].widget.options[2].text | `(close - close.mean()) / close.std()` | correct | pandas documentation: center=True window of 20 reaches 9 bars ahead; full-sample z-score |
| homework-1 | items[4].widget.options[3].text | `close.ewm(span=10).mean()` | correct | pandas documentation: center=True window of 20 reaches 9 bars ahead; full-sample z-score |
| homework-1 | items[4].widget.options[3].why | An exponential average weights bars 0 to $t$ only. It looks back. | correct | pandas documentation: center=True window of 20 reaches 9 bars ahead; full-sample z-score |
| homework-1 | items[4].widget.options[4].text | `close.pct_change(5)` | correct | pandas documentation: center=True window of 20 reaches 9 bars ahead; full-sample z-score |
| homework-1 | items[4].widget.options[4].why | The 5-day return ends at bar $t$. It is the signal you built. | correct | pandas documentation: center=True window of 20 reaches 9 bars ahead; full-sample z-score |
| homework-1 | items[4].widget.options[5].text | `close.expanding().max()` | correct | pandas documentation: center=True window of 20 reaches 9 bars ahead; full-sample z-score |
| homework-1 | items[4].widget.options[5].why | The running maximum covers bars 0 to $t$, everything so far and nothing after. | correct | pandas documentation: center=True window of 20 reaches 9 bars ahead; full-sample z-score |
| homework-1 | items[4].feedback.generic | Not quite right. For each column, ask whether bar $t$'s value could change if a later bar changed. | correct | pandas documentation: center=True window of 20 reaches 9 bars ahead; full-sample z-score |
| homework-1 | items[4].explain.text | The centred window reads nine bars ahead and `shift(-1)` reads one. The z-score uses the mean and sd of the... | correct | pandas documentation: center=True window of 20 reaches 9 bars ahead; full-sample z-score |
| homework-1 | items[5].prose | A £25,000 account. Day 1: buy 300 shares at £40.20, £2 fee; close £40.50. Day 2: sell 500 at £41.00, £2 fee... | correct | recomputed (script section A) |
| homework-1 | items[5].question | What is the equity at the end of day 2, in £? | correct | recomputed (script section A) |
| homework-1 | items[5].widget.answer | 25316 | correct | recomputed (script section A) |
| homework-1 | items[5].widget.accept | £25,316.00: cash 33,436 and −200 shares at £40.60. | correct | recomputed (script section A) |
| homework-1 | items[5].widget.wrong[0].value | 33436 | correct | recomputed (script section A) |
| homework-1 | items[5].widget.wrong[1].value | 25236 | correct | recomputed (script section A) |
| homework-1 | items[5].widget.wrong[2].value | 41556 | correct | recomputed (script section A) |
| homework-1 | items[5].feedback.generic | Not quite right. Day 1 cash 12,938; day 2 adds 20,500 and takes the £2 fee, and shares go to −200. | correct | recomputed (script section A) |
| homework-1 | items[5].feedback.byKey.cash | That is the cash. The account is short 200 shares, worth −£8,120 at the close. | correct | recomputed (script section A) |
| homework-1 | items[5].feedback.byKey.fill | That marks the short at the fill price, £41.00. Use the close, £40.60. | correct | recomputed (script section A) |
| homework-1 | items[5].feedback.byKey.long | You added the 200 shares instead of subtracting them: the account owes them. | correct | recomputed (script section A) |
| homework-1 | items[5].explain.text | Day 1 cash: 25,000 − 12,060 − 2 = 12,938. Day 2 cash: 12,938 + 20,500 − 2 = 33,436, with shares 300 − 500 =... | correct | recomputed (script section A) |
| homework-1 | items[6].prompt | A colleague's notebook computes positions with ```python pos = (df["close"].pct_change().shift(-1) > 0).ast... | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias); rubric matches the model answer |
| homework-1 | items[6].model | **What is wrong.** `df["close"].pct_change().shift(-1)` at row $t$ is the return from $t$ to $t + 1$: tomor... | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias); rubric matches the model answer |
| homework-1 | items[6].rubric[0].text | Says that `shift(-1)` puts tomorrow's return into today's position: the rule trades on the answer | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias); rubric matches the model answer |
| homework-1 | items[6].rubric[1].text | Treats a Sharpe of 9 for a simple daily rule as a sign of a bug, not of skill | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias); rubric matches the model answer |
| homework-1 | items[6].rubric[2].text | Places the bug in the signal layer and says the other layers only pass it on | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias); rubric matches the model answer |
| homework-1 | items[6].rubric[3].text | Names an agreement test against the event loop, or a truncation test, that would fail on this code | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias); rubric matches the model answer |
| homework-1 | items[6].rubric[4].text | Gives a README sentence stating that positions use only bars up to $t$ and naming the test | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias); rubric matches the model answer |
| homework-1 | items[6].rubric[5].text | Gives the corrected code, with the position applied to the next day's return | correct | Chan, Quantitative Trading, ch. 3 (look-ahead bias); rubric matches the model answer |
| homework-1 | items[7].prose | Your dated cache writes `AAPL_2019-01-02_2023-10-31.csv`. A colleague's `fetch` now takes an `interval` arg... | correct | cache key rule |
| homework-1 | items[7].widget.options[0].text | Add the interval to the key, so daily and hourly bars get separate files | correct | cache key rule |
| homework-1 | items[7].widget.options[1].text | Nothing: ticker and dates already identify the data | correct | cache key rule |
| homework-1 | items[7].widget.options[1].why | The same ticker and dates return different bars at a different interval. A key must name every input that c... | correct | cache key rule |
| homework-1 | items[7].widget.options[2].text | Add today's date to the key | correct | cache key rule |
| homework-1 | items[7].widget.options[2].why | Then no later run finds its file, and the cache never hits. | correct | cache key rule |
| homework-1 | items[7].widget.options[3].text | Clear the cache before every run | correct | cache key rule |
| homework-1 | items[7].widget.options[3].why | That throws the cache away and brings back the rate limits. | correct | cache key rule |
| homework-1 | items[7].feedback.generic | Not quite right. Ask what makes two requests return different prices. | correct | cache key rule |
| homework-1 | items[7].explain.text | Hourly bars for the same dates are a different frame, with several rows a day instead of one. With the inte... | correct | cache key rule |
| homework-1 | items[8].prose | A breakout rule watches a channel: the highest and lowest of the $n$ closes before today. At bar $t$'s clos... | correct | mutants through the page grader (script section D) |
| homework-1 | items[8].widget.how | Check runs 15 hidden tests on all three functions, including `agree` on pairs of functions that should and ... | correct | mutants through the page grader (script section D) |
| homework-1 | items[8].feedback.generic | Not quite right. Check the first failing test. | correct | mutants through the page grader (script section D) |
| homework-1 | items[8].feedback.byKey.test-3 | Test 3 has closes equal to the channel's edge. Equal is not above or below, so the target is kept. | correct | mutants through the page grader (script section D) |
| homework-1 | items[8].feedback.byKey.test-7 | Test 7 found a past return that changed when later closes were added. The loop read a bar after the current... | wrong | mutants through the page grader (script section D): a loop that reads the next close first fails test 1 |
| homework-1 | items[8].feedback.byKey.test-8 | Test 8 found a past return that changed when later closes were added. Look for a window that reaches forwar... | wrong | mutants through the page grader (script section D): a channel shifted forward first fails test 2 |
| homework-1 | items[8].feedback.byKey.test-9 | Test 9 found a Python loop in `breakout_vector`, or a call to a function that has one. | correct | mutants through the page grader (script section D) |
| homework-1 | items[8].feedback.byKey.test-12 | Test 12 gave `agree` lists of different lengths. `zip` stops at the shorter one, so compare the lengths first. | correct | mutants through the page grader (script section D) |
| homework-1 | items[8].feedback.byKey.test-13 | Test 13 gave `agree` lists that differ by $10^{-12}$. Compare within 1e-9, not with `==`. | correct | mutants through the page grader (script section D) |
| homework-1 | items[8].feedback.byKey.test-14 | Test 14 gave `agree` lists that differ by $5 \times 10^{-9}$. A default `np.allclose` tolerance (relative 1... | correct | mutants through the page grader (script section D) |
| homework-1 | items[8].feedback.byKey.test-15 | Test 15 found a helper of the checker in your code, such as `_ref`. Write both engines and `agree` yourself. | correct | mutants through the page grader (script section D) |
| homework-1 | items[8].explain.text | The loop books the day's return before it updates the target, so a signal only earns the next bar. The vect... | correct | mutants through the page grader (script section D) |
| homework-1 | items[0].widget.tests | 8 hidden tests: the model solution passes, the starter fails | correct | grade-all --code (page grader under Pyodide); mutants in script section D |
| homework-1 | items[1].widget.tests | 10 hidden tests: the model solution passes, the starter fails | correct | grade-all --code (page grader under Pyodide); mutants in script section D |
| homework-1 | items[8].widget.tests | 15 hidden tests: the model solution passes, the starter fails | correct | grade-all --code (page grader under Pyodide); mutants in script section D |
| review-2 | items[0].prose | At Thursday's close a rule decides to sell 500 shares. Friday opens at £48.30 and closes at £48.90. | correct | recomputed (script section A) |
| review-2 | items[0].widget.answer | 24150 | correct | recomputed (script section A) |
| review-2 | items[0].widget.accept | £24,150: $500 \times 48.30$, Friday's open. | correct | recomputed (script section A) |
| review-2 | items[0].widget.wrong[0].value | 24450 | correct | recomputed (script section A) |
| review-2 | items[0].feedback.generic | Not quite right. Which price is the first after Thursday's close? | correct | recomputed (script section A) |
| review-2 | items[0].feedback.byKey.close | You filled at Friday's close. The order fills at the first price after it exists, Friday's open. | correct | recomputed (script section A) |
| review-2 | items[0].explain.text | Thursday's order trades at Friday's open, £48.30, so it brings in £24,150. Friday's close comes after the f... | correct | recomputed (script section A) |
| review-2 | items[1].prose | A buy of 800 shares at £60.00. Commission £0.005 a share, minimum £1; half spread 3 bp. | correct | recomputed (script section A) |
| review-2 | items[1].widget.answer | 18.4 | correct | recomputed (script section A) |
| review-2 | items[1].widget.accept | £18.40: $4 + 48{,}000 \times 0.0003$. | correct | recomputed (script section A) |
| review-2 | items[1].widget.wrong[0].value | 32.8 | correct | recomputed (script section A) |
| review-2 | items[1].widget.wrong[1].value | 15.4 | correct | recomputed (script section A) |
| review-2 | items[1].feedback.generic | Not quite right. Commission per share, then 3 bp of the traded value. | correct | recomputed (script section A) |
| review-2 | items[1].feedback.byKey.full | You charged 6 bp, the whole spread. One fill crosses half of it. | correct | recomputed (script section A) |
| review-2 | items[1].feedback.byKey.min | You charged the £1 minimum, but $800 \times 0.005 = £4$ is above it. | correct | recomputed (script section A) |
| review-2 | items[1].explain.text | Commission is $800 \times 0.005 = £4$. The traded value is £48,000 and 3 bp of it is £14.40. | correct | recomputed (script section A) |
| review-2 | items[2].prose | An order of 72,000 shares in a share that trades 800,000 a day. Daily volatility is 1.5% and $c = 1$. | correct | recomputed (script section A) |
| review-2 | items[2].widget.answer | 45 | correct | recomputed (script section A) |
| review-2 | items[2].widget.accept | 45 bp: $0.015 \times \sqrt{0.09} \times 10^4$. | correct | recomputed (script section A) |
| review-2 | items[2].widget.wrong[0].value | 13.5 | correct | recomputed (script section A) |
| review-2 | items[2].widget.wrong[1].value | 450 | correct | recomputed (script section A) |
| review-2 | items[2].feedback.generic | Not quite right. $Q/V = 0.09$; use its square root. | correct | recomputed (script section A) |
| review-2 | items[2].feedback.byKey.linear | You used $Q/V = 0.09$ without the square root. | correct | recomputed (script section A) |
| review-2 | items[2].feedback.byKey.pct | You used 9 for $Q/V$ instead of 0.09. | correct | recomputed (script section A) |
| review-2 | items[2].explain.text | $Q/V = 72{,}000 / 800{,}000 = 0.09$ and $\sqrt{0.09} = 0.3$. So the impact is $0.015 \times 0.3 = 0.0045$, ... | correct | recomputed (script section A) |
| review-2 | items[3].prose | An engine reads `close.shift(-1)` only from row 300 on; before that it is honest. A colleague's test runs `... | correct | late_engine passes cuts 100 and 200 (engine run on make_bars() (script section B)) |
| review-2 | items[3].widget.options[0].text | It passes: every row it compares, before row 200, is honest | correct | late_engine passes cuts 100 and 200 (engine run on make_bars() (script section B)) |
| review-2 | items[3].widget.options[1].text | It fails at cut 200, where the leak shows in the target | correct | late_engine passes cuts 100 and 200 (engine run on make_bars() (script section B)) |
| review-2 | items[3].widget.options[1].why | You expected the leak to reach back. Rows before 200 never read the future, so both runs agree there. | correct | late_engine passes cuts 100 and 200 (engine run on make_bars() (script section B)) |
| review-2 | items[3].widget.options[2].text | It fails in the noise form, which replaces every row after the cut | correct | late_engine passes cuts 100 and 200 (engine run on make_bars() (script section B)) |
| review-2 | items[3].widget.options[2].why | You expected the noise to reach the leak. Both forms compare only rows before the cut, and those rows are h... | correct | late_engine passes cuts 100 and 200 (engine run on make_bars() (script section B)) |
| review-2 | items[3].feedback.generic | Not quite right. Which rows does each cut compare? | correct | late_engine passes cuts 100 and 200 (engine run on make_bars() (script section B)) |
| review-2 | items[3].explain.text | Each cut compares only the rows before it, and every row before 300 is honest. Cuts at 100 and 200 both pas... | correct | late_engine passes cuts 100 and 200 (engine run on make_bars() (script section B)) |
| review-2 | items[4].prose | A slow rule keeps the same target on 200 of its 250 days. | correct | trade_cost(0, p) = 0 |
| review-2 | items[4].question | What do those 200 unchanged days cost in commission under our tariff (minimum £1)? | correct | trade_cost(0, p) = 0 |
| review-2 | items[4].widget.answer | 0 | correct | trade_cost(0, p) = 0; key checked against the screen |
| review-2 | items[4].widget.accept | £0: an order of 0 shares is never sent. | correct | trade_cost(0, p) = 0 |
| review-2 | items[4].widget.wrong[0].value | 200 | correct | trade_cost(0, p) = 0; key checked against the screen |
| review-2 | items[4].feedback.generic | Not quite right. What order does an unchanged target make? | correct | trade_cost(0, p) = 0 |
| review-2 | items[4].feedback.byKey.min | You charged the minimum on days with no order. Nothing is sent, so nothing is charged. | correct | trade_cost(0, p) = 0 |
| review-2 | items[4].explain.text | An unchanged target gives an order of 0. `trade_cost(0, p)` is 0, so the minimum never applies. | correct | trade_cost(0, p) = 0 |
| review-2 | items[5].prose | A buy of 180,000 shares arrives on a day that trades 1,200,000. A careful engine fills at most 10% of each ... | correct | recomputed (script section A) |
| review-2 | items[5].widget.answer | 20000 | correct | recomputed (script section A) |
| review-2 | items[5].widget.accept | 20,000: 120,000 on day 1, 40,000 on day 2. | correct | recomputed (script section A) |
| review-2 | items[5].widget.wrong[0].value | 60000 | correct | recomputed (script section A) |
| review-2 | items[5].widget.wrong[1].value | 0 | correct | recomputed (script section A) |
| review-2 | items[5].feedback.generic | Not quite right. Take 10% of each day's volume, one day at a time. | correct | recomputed (script section A) |
| review-2 | items[5].feedback.byKey.one | That is what is left after the first day. The second day fills 10% of 400,000, another 40,000. | correct | recomputed (script section A) |
| review-2 | items[5].feedback.byKey.none | You filled the rest on day 2. Its cap is 40,000, not 60,000. | correct | recomputed (script section A) |
| review-2 | items[5].explain.text | Day 1 fills 10% of 1,200,000, which is 120,000, and leaves 60,000. Day 2 fills 10% of 400,000, which is 40,... | correct | recomputed (script section A) |
| review-2 | items[6].prose | A rule made £120,000 gross over five years, paid £20,000 commission and traded £400m of shares. | correct | recomputed (script section A) |
| review-2 | items[6].widget.answer | 2.5 | correct | recomputed (script section A) |
| review-2 | items[6].widget.accept | 2.5 bp: $(120{,}000 - 20{,}000) / 400{,}000{,}000 \times 10^4$. | correct | recomputed (script section A) |
| review-2 | items[6].widget.wrong[0].value | 3 | correct | recomputed (script section A) |
| review-2 | items[6].feedback.generic | Not quite right. Take off the commission, then divide by the traded value. | correct | recomputed (script section A) |
| review-2 | items[6].feedback.byKey.no-comm | You left the commission in. It is paid whatever the spread. | correct | recomputed (script section A) |
| review-2 | items[6].explain.text | After commission the rule kept £100,000 on £400m traded, 0.00025 of it, which is 2.5 bp. A wider half sprea... | correct | recomputed (script section A) |
| review-2 | items[7].prose | Four engines, four bugs. | correct | only reads of later rows are caught |
| review-2 | items[7].widget.options[0].text | Positions scaled by `close.pct_change().std()` over the whole series | correct | only reads of later rows are caught |
| review-2 | items[7].widget.options[1].text | A signal from a centred rolling mean | correct | only reads of later rows are caught |
| review-2 | items[7].widget.options[2].text | Costs added to cash instead of taken off | correct | only reads of later rows are caught |
| review-2 | items[7].widget.options[2].why | You treated a cost bug as look-ahead. It reads no later rows, so cutting the data changes nothing. | correct | only reads of later rows are caught |
| review-2 | items[7].widget.options[3].text | Fills at the close of the signal bar | correct | only reads of later rows are caught |
| review-2 | items[7].widget.options[3].why | You treated an optimistic fill as look-ahead. It reads only row $t$; l5's fill rule guards against it. | correct | only reads of later rows are caught |
| review-2 | items[7].feedback.generic | Not quite right. Which bugs read rows after $t$? | correct | only reads of later rows are caught |
| review-2 | items[7].explain.text | A full-sample vol and a centred window both read rows after $t$, so a cut changes earlier rows. The other t... | correct | only reads of later rows are caught |
| review-2 | items[8].prose | On `make_bars()`, `signal.shift(1) * r` gives a Sharpe of 0.82 and `signal * r` gives 20.38. Filled at the ... | correct | 0.82, 20.38, 0.57 (engine run on make_bars() (script section B)) |
| review-2 | items[8].question | Why is the next-open figure lower than 0.82? | correct | 0.82, 20.38, 0.57 (engine run on make_bars() (script section B)) |
| review-2 | items[8].widget.options[0].text | The overnight half of each move is paid, not earned | correct | 0.82, 20.38, 0.57 (engine run on make_bars() (script section B)) |
| review-2 | items[8].widget.options[1].text | The engine charges commission and spread | correct | 0.82, 20.38, 0.57 (engine run on make_bars() (script section B)) |
| review-2 | items[8].widget.options[1].why | You blamed costs. These figures are all before costs. | correct | 0.82, 20.38, 0.57 (engine run on make_bars() (script section B)) |
| review-2 | items[8].widget.options[2].text | The engine still leaks a little of the future | correct | 0.82, 20.38, 0.57 (engine run on make_bars() (script section B)) |
| review-2 | items[8].widget.options[2].why | You suspected a leak. The next-open fill is the most honest of the three; it is lower because it trades later. | correct | 0.82, 20.38, 0.57 (engine run on make_bars() (script section B)) |
| review-2 | items[8].feedback.generic | Not quite right. What happens between the close and the next open? | correct | 0.82, 20.38, 0.57 (engine run on make_bars() (script section B)) |
| review-2 | items[8].explain.text | In `make_bars()` half of each move is overnight. By the open the price has moved towards the next close, so... | correct | 0.82, 20.38, 0.57 (engine run on make_bars() (script section B)) |
| homework-2 | items[0].prose | A desk wants to know where a backtest's money went. Write `execution_report`: run the trades twice, once fi... | correct | mutants through the page grader (script section D) |
| homework-2 | items[0].widget.how | Check runs 9 hidden tests on `hand_bars()` and `make_bars(250)`. They compare whole reports with ==, the ke... | correct | mutants through the page grader (script section D) |
| homework-2 | items[0].feedback.generic | Not quite right. Read the first failing test. | correct | mutants through the page grader (script section D) |
| homework-2 | items[0].feedback.byKey.test-1 | Your hand-frame report differs. Use the signal day's volume, `vols[t - 1]`, and charge the spread on the mo... | correct | mutants through the page grader (script section D) |
| homework-2 | items[0].feedback.byKey.test-3 | With $c = 0$ the impact must be 0. | correct | mutants through the page grader (script section D) |
| homework-2 | items[0].feedback.byKey.test-5 | With every rate at 0, the £1 minimum commission still applies on each fill. | correct | mutants through the page grader (script section D) |
| homework-2 | items[0].feedback.byKey.test-8 | Your parts do not add up to gross minus net. Count impact as `q * (price - open)` on every fill. | wrong | mutants through the page grader (script section D): impact counted on buys only first fails test 1 |
| homework-2 | items[0].explain.text | Both runs hold the same shares, so the gap between them is exactly what the fills paid. Impact is `q * (pri... | correct | mutants through the page grader (script section D) |
| homework-2 | items[1].prose | A single cut can miss a leak that starts late. Write `leaky_or_not(run, bars)`: try the five cuts $\lfloor ... | correct | mutants through the page grader (script section D); cuts 66..333 |
| homework-2 | items[1].widget.how | Check runs 8 hidden tests on `make_bars(400)` and `make_bars(600)`: two honest engines (None) and four leak... | correct | mutants through the page grader (script section D); cuts 66..333 |
| homework-2 | items[1].feedback.generic | Not quite right. Check the five cuts and the order you try them in. | correct | mutants through the page grader (script section D); cuts 66..333 |
| homework-2 | items[1].feedback.byKey.test-1 | The honest engine should give None. | correct | mutants through the page grader (script section D); cuts 66..333 |
| homework-2 | items[1].feedback.byKey.test-5 | The late engine should fail first at cut 333, the first cut after its leak starts. | correct | mutants through the page grader (script section D); cuts 66..333 |
| homework-2 | items[1].feedback.byKey.test-7 | On 600 bars the late engine fails first at cut 400. | correct | mutants through the page grader (script section D); cuts 66..333 |
| homework-2 | items[1].explain.text | Integer division keeps the cuts whole and away from both ends. The late engine passes at 66, 133, 200 and 2... | correct | mutants through the page grader (script section D); cuts 66..333 |
| homework-2 | items[2].prose | Our engine, one decision from start to finish. | correct | timing rule of l5 to l7 |
| homework-2 | items[2].widget.lines[0].text | Bar $t$ closes; the signal reads its close | correct | timing rule of l5 to l7 |
| homework-2 | items[2].widget.lines[1].text | The target is set and the order $q_t = \text{target}_t - \text{target}_{t-1}$ is queued | correct | timing rule of l5 to l7 |
| homework-2 | items[2].widget.lines[2].text | Bar $t+1$ opens; the order fills at $O_{t+1}$, moved by its impact | correct | timing rule of l5 to l7 |
| homework-2 | items[2].widget.lines[3].text | Commission and half the spread come off cash | correct | timing rule of l5 to l7 |
| homework-2 | items[2].widget.lines[4].text | Bar $t+1$ closes; equity is marked at $C_{t+1}$ | correct | timing rule of l5 to l7 |
| homework-2 | items[2].widget.answer | ["e1", "e2", "e3", "e4", "e5"] | correct | timing rule of l5 to l7; key checked against the screen |
| homework-2 | items[2].feedback.generic | Not quite right. Nothing can use a price before it prints. | correct | timing rule of l5 to l7 |
| homework-2 | items[2].explain.text | The signal needs the close, the order needs the signal, and the fill needs the next open. Costs belong to t... | correct | timing rule of l5 to l7 |
| homework-2 | items[3].prose | At Wednesday's close of £80.00 a rule decides to sell 5,000 shares. Thursday opens at £79.20. | correct | recomputed (script section A) |
| homework-2 | items[3].widget.answer | 4000 | correct | recomputed (script section A) |
| homework-2 | items[3].widget.accept | £4,000: $5{,}000 \times 0.80$. | correct | recomputed (script section A) |
| homework-2 | items[3].widget.wrong[0].value | 0.8 | correct | recomputed (script section A) |
| homework-2 | items[3].widget.wrong[1].value | -4000 | correct | recomputed (script section A) |
| homework-2 | items[3].feedback.generic | Not quite right. Multiply the shares by the gap. | correct | recomputed (script section A) |
| homework-2 | items[3].feedback.byKey.per-share | That is per share; there are 5,000 shares. | correct | recomputed (script section A) |
| homework-2 | items[3].feedback.byKey.sign | The question asks how much less, as a positive amount. | correct | recomputed (script section A) |
| homework-2 | items[3].explain.text | The sale gets £79.20 instead of £80.00, 80p less on each of 5,000 shares. A same-close backtest would book ... | correct | recomputed (script section A) |
| homework-2 | items[4].prose | A flip buys 20,000 shares at an open of £100.00. The signal day traded 2,000,000 shares; $\sigma$ = 1.2%, $... | correct | recomputed (script section A) |
| homework-2 | items[4].widget.answer | 2900.48 | correct | recomputed (script section A) |
| homework-2 | items[4].widget.accept | £2,900.48: impact £2,400, commission £100, spread $2{,}002{,}400 \times 0.0002 = £400.48$. | correct | recomputed (script section A) |
| homework-2 | items[4].widget.wrong[0].value | 500 | correct | recomputed (script section A) |
| homework-2 | items[4].widget.wrong[1].value | 2900 | correct | recomputed (script section A) |
| homework-2 | items[4].feedback.generic | Not quite right. Impact first (12 bp moves the price to £100.12), then commission, then the spread on the m... | correct | recomputed (script section A) |
| homework-2 | items[4].feedback.byKey.no-impact | You charged l6's model only. At 1% of volume, impact adds 12 bp. | correct | recomputed (script section A) |
| homework-2 | items[4].feedback.byKey.mid-spread | Close: you charged the spread on £100.00. It is charged on the moved price, £100.12. | correct | recomputed (script section A) |
| homework-2 | items[4].explain.text | $Q/V = 1\%$ gives 12 bp, so the price moves to £100.12: £2,400 of impact. Commission is £100 and the spread... | correct | recomputed (script section A) |
| homework-2 | items[5].prose | A rule's gross edge is 6 bp per unit traded. Its orders are flips of $Q$ shares in a share with $V$ = 2,000... | correct | recomputed (script section A) |
| homework-2 | items[5].widget.answer | 5000 | correct | recomputed (script section A) |
| homework-2 | items[5].widget.accept | 5,000 shares: $12\sqrt{100\,Q/V} = 6$ gives $Q/V = 0.25\%$. | correct | recomputed (script section A) |
| homework-2 | items[5].widget.wrong[0].value | 100000 | correct | recomputed (script section A) |
| homework-2 | items[5].widget.wrong[1].value | 50000 | correct | recomputed (script section A) |
| homework-2 | items[5].feedback.generic | Not quite right. Solve $0.012\sqrt{Q/V} \times 10^4 = 6$ for $Q$. | correct | recomputed (script section A) |
| homework-2 | items[5].feedback.byKey.linear | You solved as if impact were linear: $0.012 \times (Q/V) \times 10^4 = 6$ gives $Q/V = 5\%$, 100,000 shares... | correct | recomputed (script section A) |
| homework-2 | items[5].feedback.byKey.pct | You used 2.5% for $Q/V$. It is $0.05^2 = 0.0025$, a quarter of a percent. | correct | recomputed (script section A) |
| homework-2 | items[5].explain.text | $0.012\sqrt{Q/V} = 0.0006$, so $\sqrt{Q/V} = 0.05$ and $Q/V = 0.0025$. With $V$ = 2,000,000 that is 5,000 s... | correct | recomputed (script section A) |
| homework-2 | items[6].prose | A colleague's engine fills at the next open, as ours does, but works out each fill's spread cost from that ... | correct | the check compares rows, not times within a row |
| homework-2 | items[6].widget.options[0].text | The check cannot see it: the close it reads is on the fill's own row | correct | the check compares rows, not times within a row |
| homework-2 | items[6].widget.options[1].text | The cost is honest, since the engine passed the check | correct | the check compares rows, not times within a row |
| homework-2 | items[6].widget.options[1].why | You read the check as proof of every kind of honesty. A cost worked out from a price printed after the trad... | correct | the check compares rows, not times within a row |
| homework-2 | items[6].widget.options[2].text | The check should fail it, since the close comes after the fill | correct | the check compares rows, not times within a row |
| homework-2 | items[6].widget.options[2].why | You expected the check to see times within a row. It compares rows, and this engine reads nothing past the ... | correct | the check compares rows, not times within a row |
| homework-2 | items[6].feedback.generic | Not quite right. What exactly does the check compare? | correct | the check compares rows, not times within a row |
| homework-2 | items[6].explain.text | The fill happens at the open and the cost reads the same row's close, a price printed hours later. Cutting ... | correct | the check compares rows, not times within a row |
| homework-2 | items[7].widget.prompt | A colleague's backtest fills each order at the close of its signal bar, charges no spread or commission, an... | correct | square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011): 0.02 x sqrt(2.5) = 316 bp; 0.02 x sqrt(0.1) = 63 bp |
| homework-2 | items[7].widget.model | **Problems.** 1. *Fill timing.* Filling at the close of the signal bar uses a price no order could get: the... | imprecise | square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011): pricing each daily slice as a fresh order assumes no impact carries over; under the metaorder form of the law the total is close to the 316 bp |
| homework-2 | items[7].widget.rubric[0].text | Names the same-close fill as unrealistic, says to fill at the next open, and notes the look-ahead check doe... | correct | square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011): 0.02 x sqrt(2.5) = 316 bp; 0.02 x sqrt(0.1) = 63 bp |
| homework-2 | items[7].widget.rubric[1].text | Names the missing spread and commission, with half the spread per fill | correct | square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011): 0.02 x sqrt(2.5) = 316 bp; 0.02 x sqrt(0.1) = 63 bp |
| homework-2 | items[7].widget.rubric[2].text | Computes $Q/V = 2.5$ and about 316 bp for the whole order at once | correct | square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011): 0.02 x sqrt(2.5) = 316 bp; 0.02 x sqrt(0.1) = 63 bp |
| homework-2 | items[7].widget.rubric[3].text | Applies a 10% cap: 25 days of £2m, about 63 bp per slice, and mentions the risk of trading over 25 days | correct | square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011): 0.02 x sqrt(2.5) = 316 bp; 0.02 x sqrt(0.1) = 63 bp |
| homework-2 | items[7].widget.rubric[4].text | Concludes the corrected net Sharpe is near zero or negative at this size, with capacity as the binding limit | correct | square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011): 0.02 x sqrt(2.5) = 316 bp; 0.02 x sqrt(0.1) = 63 bp |
| homework-2 | items[7].widget.rubric[5].text | Gives a results-note sentence that states fills, costs and capacity | correct | square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011): 0.02 x sqrt(2.5) = 316 bp; 0.02 x sqrt(0.1) = 63 bp |
| homework-2 | items[7].feedback.generic | Compare your answer with the model answer and mark it against the rubric. | correct | square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011): 0.02 x sqrt(2.5) = 316 bp; 0.02 x sqrt(0.1) = 63 bp |
| homework-2 | items[7].explain.text | Three separate problems: when the fill happens, what it costs, and how much can trade. Size dominates: at 2... | correct | square-root impact law: Grinold and Kahn ch. 16; Almgren et al. (2005); Tóth et al. (2011): 0.02 x sqrt(2.5) = 316 bp; 0.02 x sqrt(0.1) = 63 bp |
| homework-2 | items[8].prose | `noise_after(bars, cut)` replaces every price after the cut with a noisy copy, and the check compares the f... | correct | noise form of the check |
| homework-2 | items[8].widget.options[0].text | An engine that pads missing future rows with a default value | correct | noise form of the check |
| homework-2 | items[8].widget.options[1].text | A plain `shift(-1)` signal on tomorrow's close | correct | noise form of the check |
| homework-2 | items[8].widget.options[1].why | You picked a leak both forms catch. Cutting the data already changes the last target. | correct | noise form of the check |
| homework-2 | items[8].widget.options[2].text | Costs added to cash with the wrong sign | correct | noise form of the check |
| homework-2 | items[8].widget.options[2].why | You picked a bug that reads no later rows. Neither form catches it. | correct | noise form of the check |
| homework-2 | items[8].feedback.generic | Not quite right. When could removing rows change nothing while reading them still matters? | correct | noise form of the check |
| homework-2 | items[8].explain.text | An engine can pad a short frame so the cut run happens to match. Replacing the future with noise changes wh... | correct | noise form of the check |
| homework-2 | items[9].prose | Our engine decides at each close and fills at the next open. Costs are worked out from the fill price. `eng... | correct | mutants through the page grader (script section D) |
| homework-2 | items[9].widget.how | Check runs 9 hidden tests. Each calls `verdict` on one engine: three keep the contract and must pass, six b... | correct | mutants through the page grader (script section D) |
| homework-2 | items[9].feedback.generic | Not quite right. Check the first failing test. | correct | mutants through the page grader (script section D) |
| homework-2 | items[9].feedback.byKey.test-3 | Test 3 is an honest engine with other settings. A test that compares with `clean_engine` itself fails it. | correct | mutants through the page grader (script section D) |
| homework-2 | items[9].feedback.byKey.test-5 | Test 5 peeks on a few bars only. A test that tries a handful of cuts misses it; try every cut. | correct | mutants through the page grader (script section D) |
| homework-2 | items[9].feedback.byKey.test-8 | Test 8 fills at the close it decided on. It reads no later row, so only a check on bar $t$'s own shares and... | correct | mutants through the page grader (script section D) |
| homework-2 | items[9].feedback.byKey.test-9 | Test 9 prices each fill's cost from that bar's close. Change the close and the cash on the fill's row moves... | correct | mutants through the page grader (script section D) |
| homework-2 | items[9].explain.text | Cutting the data, or replacing what follows a cut, protects the rows before it. A same-close fill leaves th... | correct | mutants through the page grader (script section D) |
| homework-2 | items[0].widget.tests | 9 hidden tests: the model solution passes, the starter fails | correct | grade-all --code (page grader under Pyodide); mutants in script section D |
| homework-2 | items[1].widget.tests | 8 hidden tests: the model solution passes, the starter fails | correct | grade-all --code (page grader under Pyodide); mutants in script section D |
| homework-2 | items[9].widget.tests | 9 hidden tests: the model solution passes, the starter fails | correct | grade-all --code (page grader under Pyodide); mutants in script section D |
| review-3 | items[0].prose | A fund's monthly returns have mean 1.2% and sd 4%. | correct | recomputed (script section A) |
| review-3 | items[0].question | What is its annualised Sharpe ratio? Give 2 decimal places. | correct | recomputed (script section A) |
| review-3 | items[0].widget.answer | 1.0392 | correct | recomputed (script section A) |
| review-3 | items[0].widget.accept | 1.04 ($0.3 \times \sqrt{12}$) | correct | recomputed (script section A) |
| review-3 | items[0].widget.wrong[0].value | 3.6 | correct | recomputed (script section A) |
| review-3 | items[0].widget.wrong[1].value | 4.76 | correct | recomputed (script section A) |
| review-3 | items[0].feedback.generic | Not quite right. Monthly ratio times $\sqrt{12}$. | correct | recomputed (script section A) |
| review-3 | items[0].feedback.byKey.x12 | You multiplied by 12. The sd grows with $\sqrt{12}$, so the ratio does too. | correct | recomputed (script section A) |
| review-3 | items[0].feedback.byKey.x252 | You used the daily factor on monthly data. | correct | recomputed (script section A) |
| review-3 | items[0].explain.text | $1.2/4 = 0.3$ a month; twelve months a year gives $0.3 \times 3.46 = 1.04$. | correct | recomputed (script section A) |
| review-3 | items[1].prose | Equity at five month-ends: £100k, £130k, £117k, £140k, £98k. | correct | recomputed (script section A) |
| review-3 | items[1].widget.answer | -0.3 | correct | recomputed (script section A) |
| review-3 | items[1].widget.accept | −30% (£140k to £98k) | correct | recomputed (script section A) |
| review-3 | items[1].widget.wrong[0].value | -0.1 | correct | recomputed (script section A) |
| review-3 | items[1].widget.wrong[1].value | -0.2462 | correct | recomputed (script section A) |
| review-3 | items[1].widget.wrong[2].value | 0.3 | correct | recomputed (script section A) |
| review-3 | items[1].feedback.generic | Not quite right. Measure each fall from the highest value before it. | correct | recomputed (script section A) |
| review-3 | items[1].feedback.byKey.first | That is the first fall, from £130k. A deeper one comes later. | correct | recomputed (script section A) |
| review-3 | items[1].feedback.byKey.range | You compared the last value with the first high. Use the running peak, £140k. | correct | recomputed (script section A) |
| review-3 | items[1].feedback.byKey.pos | Right size; the course writes drawdowns as negative. | correct | recomputed (script section A) |
| review-3 | items[1].explain.text | The running peak reaches £140k before the fall to £98k: $98/140 - 1 = -0.30$. The fall from £130k to £117k ... | correct | recomputed (script section A) |
| review-3 | items[2].prose | A rule has a gross Sharpe ratio of 1.2 and volatility of 12% a year. Its turnover is 0.5 a day and each uni... | correct | recomputed (script section A) |
| review-3 | items[2].question | What is its net Sharpe ratio? Give 2 decimal places. | correct | recomputed (script section A) |
| review-3 | items[2].widget.answer | 0.675 | correct | recomputed (script section A) |
| review-3 | items[2].widget.accept | 0.68: drag $0.5 \times 252 \times 0.0005 = 6.3\%$, and $1.2 - 6.3/12$ | correct | recomputed (script section A) |
| review-3 | items[2].widget.wrong[0].value | 0.9375 | correct | recomputed (script section A) |
| review-3 | items[2].widget.wrong[1].value | 1.198 | correct | recomputed (script section A) |
| review-3 | items[2].feedback.generic | Not quite right. Yearly drag over yearly volatility is the fall in Sharpe. | correct | recomputed (script section A) |
| review-3 | items[2].feedback.byKey.flip | You halved the turnover. 0.5 is already the two-sided figure. | correct | recomputed (script section A) |
| review-3 | items[2].feedback.byKey.daily | You took one day's cost off. Drag is a yearly number: multiply by 252. | correct | recomputed (script section A) |
| review-3 | items[2].explain.text | The drag is $0.5 \times 252 \times 0.0005 = 6.3\%$ a year. Dividing by the 12% volatility gives 0.525 off t... | correct | recomputed (script section A) |
| review-3 | items[3].prose | Regressing a strategy's daily returns on the index's gives intercept 0.012% and slope 0.8. | correct | recomputed (script section A) |
| review-3 | items[3].question | What is its annual alpha, in %? Give 1 decimal place. | correct | recomputed (script section A) |
| review-3 | items[3].widget.answer | 0.03024 | correct | recomputed (script section A) |
| review-3 | items[3].widget.accept | 3.0% ($0.012 \times 252$) | correct | recomputed (script section A) |
| review-3 | items[3].widget.wrong[0].value | 0.00012 | correct | recomputed (script section A) |
| review-3 | items[3].widget.wrong[1].value | 0.0019 | correct | recomputed (script section A) |
| review-3 | items[3].feedback.generic | Not quite right. Alpha is the intercept, a daily figure: annualise it. | correct | recomputed (script section A) |
| review-3 | items[3].feedback.byKey.daily | That is alpha per day. Multiply by 252. | correct | recomputed (script section A) |
| review-3 | items[3].feedback.byKey.root | You multiplied by $\sqrt{252}$. A mean scales by 252, not by its root. | correct | recomputed (script section A) |
| review-3 | items[3].explain.text | Alpha is the intercept, annualised: $0.012\% \times 252 = 3.0\%$ a year. The slope, beta, has already taken... | correct | recomputed (script section A) |
| review-3 | items[4].prose | Two strategies have exactly the same daily returns over a year, in a different order. In B the losing days ... | correct | mean, sd and product ignore order; the running peak does not |
| review-3 | items[4].widget.options[0].text | Same Sharpe ratio, B has the deeper maximum drawdown. | correct | mean, sd and product ignore order; the running peak does not |
| review-3 | items[4].widget.options[1].text | B has the lower Sharpe ratio, because its losses cluster. | correct | mean, sd and product ignore order; the running peak does not |
| review-3 | items[4].widget.options[1].why | The Sharpe uses only the mean and sd of the returns, which the order does not change. | correct | mean, sd and product ignore order; the running peak does not |
| review-3 | items[4].widget.options[2].text | Same Sharpe and same drawdown, since the returns are the same. | correct | mean, sd and product ignore order; the running peak does not |
| review-3 | items[4].widget.options[2].why | Drawdown depends on the path. A run of losses compounds into one deep fall. | correct | mean, sd and product ignore order; the running peak does not |
| review-3 | items[4].widget.options[3].text | B ends lower, because losses compound. | correct | mean, sd and product ignore order; the running peak does not |
| review-3 | items[4].widget.options[3].why | Multiplication does not care about order: the final value is the same. | correct | mean, sd and product ignore order; the running peak does not |
| review-3 | items[4].feedback.generic | Not quite right. Which numbers depend on the order of returns? | correct | mean, sd and product ignore order; the running peak does not |
| review-3 | items[4].explain.text | The mean, the sd and the product of $(1 + r)$ ignore order. The running peak does not: a run of losses comp... | correct | mean, sd and product ignore order; the running peak does not |
| review-3 | items[5].prose | A backtest on three years of daily data shows an annualised Sharpe ratio of 0.9. Use Lo's standard error. | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case; recomputed (script section A) |
| review-3 | items[5].question | What is the standard error? Give 2 decimal places. | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case; recomputed (script section A) |
| review-3 | items[5].widget.answer | 0.5778 | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case; recomputed (script section A) |
| review-3 | items[5].widget.accept | 0.58 ($\sqrt{(1 + 0.9^2/504)/3}$); 0.9 is only about 1.6 errors from 0 | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case; recomputed (script section A) |
| review-3 | items[5].widget.wrong[0].value | 0.684 | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case; recomputed (script section A) |
| review-3 | items[5].widget.wrong[1].value | 0.0364 | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case; recomputed (script section A) |
| review-3 | items[5].feedback.generic | Not quite right. With daily data the error is about $1/\sqrt{\text{years}}$. | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case; recomputed (script section A) |
| review-3 | items[5].feedback.byKey.yearly | You treated the data as three yearly returns. They are 756 daily ones. | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case; recomputed (script section A) |
| review-3 | items[5].feedback.byKey.days | That is the per-day error. Annualise it: multiply by $\sqrt{252}$. | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case; recomputed (script section A) |
| review-3 | items[5].explain.text | The daily Sharpe is $0.9/\sqrt{252} = 0.057$, so $SE = \sqrt{(1 + 0.057^2/2)/756} \times \sqrt{252} = 0.58$... | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case; recomputed (script section A) |
| review-3 | items[6].prose | A strategy turns £1m into £1.5m over four years of daily data (1,008 returns). Its maximum drawdown is −25%. | correct | recomputed (script section A) |
| review-3 | items[6].question | What is its Calmar ratio? Give 2 decimal places. | correct | recomputed (script section A) |
| review-3 | items[6].widget.answer | 0.4267 | correct | recomputed (script section A) |
| review-3 | items[6].widget.accept | 0.43 (CAGR $1.5^{1/4} - 1 = 10.7\%$, over 0.25) | correct | recomputed (script section A) |
| review-3 | items[6].widget.wrong[0].value | 0.5 | correct | recomputed (script section A) |
| review-3 | items[6].widget.wrong[1].value | 2.0 | correct | recomputed (script section A) |
| review-3 | items[6].feedback.generic | Not quite right. Compound the growth to a yearly rate first. | correct | recomputed (script section A) |
| review-3 | items[6].feedback.byKey.simple | You divided 50% by 4 years. Growth compounds: $1.5^{1/4} - 1 = 10.7\%$. | correct | recomputed (script section A) |
| review-3 | items[6].feedback.byKey.total | You used the total 50% return. Calmar uses the yearly rate. | correct | recomputed (script section A) |
| review-3 | items[6].explain.text | $1.5^{252/1008} - 1 = 0.1067$ a year, and $0.1067/0.25 = 0.43$. | correct | recomputed (script section A) |
| review-3 | items[7].prose | A report plots a daily-trading strategy's **gross** equity against buy and hold, and says it beat the marke... | correct | 1.2 x 252 x 2.5 bp = 7.56% |
| review-3 | items[7].widget.options[0].text | Compare net with net: costs of about 7.6% a year erase the 6% lead. | correct | 1.2 x 252 x 2.5 bp = 7.56% |
| review-3 | items[7].widget.options[1].text | Fair enough: buy and hold is shown gross too. | correct | 1.2 x 252 x 2.5 bp = 7.56% |
| review-3 | items[7].widget.options[1].why | Buy and hold trades once; the strategy trades 1.2 of the book every day. Gross against gross hides that dif... | correct | 1.2 x 252 x 2.5 bp = 7.56% |
| review-3 | items[7].widget.options[2].text | Costs of 2.5 bp are too small to matter. | correct | 1.2 x 252 x 2.5 bp = 7.56% |
| review-3 | items[7].widget.options[2].why | Small per trade, large per year: $1.2 \times 252 \times 2.5$ bp is 7.6%. | correct | 1.2 x 252 x 2.5 bp = 7.56% |
| review-3 | items[7].widget.options[3].text | Add the costs to buy and hold instead. | correct | 1.2 x 252 x 2.5 bp = 7.56% |
| review-3 | items[7].widget.options[3].why | Buy and hold pays one entry cost. The strategy must pay its own. | correct | 1.2 x 252 x 2.5 bp = 7.56% |
| review-3 | items[7].feedback.generic | Not quite right. Compute the strategy's yearly cost drag. | correct | 1.2 x 252 x 2.5 bp = 7.56% |
| review-3 | items[7].explain.text | The drag is $1.2 \times 252 \times 0.00025 = 7.6\%$ a year, more than the 6% lead. Comparing gross with gro... | correct | 1.2 x 252 x 2.5 bp = 7.56% |
| review-3 | items[8].prose | A rule's daily P&L over ten days: +£40, −£25, 0, +£10, 0, −£5, +£30, 0, −£15, +£20. A 0 is a flat day. | correct | recomputed (script section A) |
| review-3 | items[8].question | What is its hit rate? Give 2 decimal places. | correct | recomputed (script section A) |
| review-3 | items[8].widget.answer | 0.5714 | correct | recomputed (script section A) |
| review-3 | items[8].widget.accept | 0.57 (4 of 7 active days) | correct | recomputed (script section A) |
| review-3 | items[8].widget.wrong[0].value | 0.4 | correct | recomputed (script section A) |
| review-3 | items[8].widget.wrong[1].value | 0.7 | correct | recomputed (script section A) |
| review-3 | items[8].feedback.generic | Not quite right. Hits over days with a position. | correct | recomputed (script section A) |
| review-3 | items[8].feedback.byKey.all | You divided by all 10 days. Flat days are left out. | correct | recomputed (script section A) |
| review-3 | items[8].feedback.byKey.flat-hits | You counted flat days as hits. | correct | recomputed (script section A) |
| review-3 | items[8].explain.text | Four days made money out of seven with a position: $4/7 = 0.57$. The three flat days are neither hits nor m... | correct | recomputed (script section A) |
| homework-3 | items[0].prose | Monthly returns are independent, each with mean $\mu$ and sd $\sigma$. Over a year, small returns roughly add. | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case; Monte Carlo and fresh seeds (script section C) |
| homework-3 | items[0].widget.lines[0].text | A year's return is about the sum of 12 monthly returns: $R \approx r_1 + \cdots + r_{12}$ | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case; Monte Carlo and fresh seeds (script section C) |
| homework-3 | items[0].widget.lines[1].text | Expectation is linear: $E[R] = 12\mu$ | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case; Monte Carlo and fresh seeds (script section C) |
| homework-3 | items[0].widget.lines[2].text | Independent returns have no covariance terms, so $Var(R) = 12\sigma^2$ | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case; Monte Carlo and fresh seeds (script section C) |
| homework-3 | items[0].widget.lines[3].text | The yearly sd is the root of the variance: $\sqrt{12}\,\sigma$ | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case; Monte Carlo and fresh seeds (script section C) |
| homework-3 | items[0].widget.lines[4].text | So $SR_{year} = 12\mu / (\sqrt{12}\,\sigma) = \sqrt{12}\,SR_{month}$ | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case; Monte Carlo and fresh seeds (script section C) |
| homework-3 | items[0].widget.lines[5].text | With positive autocorrelation the covariance terms are positive, so $\sqrt{12}$ overstates the annual Sharpe | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case; Monte Carlo and fresh seeds (script section C) |
| homework-3 | items[0].widget.answer | ["a1", "a2", "a3", "a4", "a5", "a6"] | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case; Monte Carlo and fresh seeds (script section C) |
| homework-3 | items[0].feedback.generic | Not quite right. Each line uses the one before it; the caveat comes last. | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case; Monte Carlo and fresh seeds (script section C) |
| homework-3 | items[0].feedback.byKey.a6 | The caveat says when the result fails, so it follows the result. | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case; Monte Carlo and fresh seeds (script section C) |
| homework-3 | items[0].explain.text | The mean scales by 12 and the variance by 12 only because the covariance terms vanish. When returns trend, ... | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case; Monte Carlo and fresh seeds (script section C) |
| homework-3 | items[1].prose | A strategy trades 1.8 of its book a day and pays 3 bp per unit traded. | correct | recomputed (script section A) |
| homework-3 | items[1].question | What is its cost drag per year, in %? Give 1 decimal place. | correct | recomputed (script section A) |
| homework-3 | items[1].widget.answer | 0.13608 | correct | recomputed (script section A) |
| homework-3 | items[1].widget.accept | 13.6% ($1.8 \times 252 \times 0.0003$) | correct | recomputed (script section A) |
| homework-3 | items[1].widget.wrong[0].value | 0.06804 | correct | recomputed (script section A) |
| homework-3 | items[1].feedback.generic | Not quite right. Turnover × 252 × cost. | correct | recomputed (script section A) |
| homework-3 | items[1].feedback.byKey.half | You halved the turnover. 1.8 is the two-sided figure. | correct | recomputed (script section A) |
| homework-3 | items[1].explain.text | $1.8 \times 252 = 453.6$ units of the book a year, each costing 0.03%: 13.6%. | correct | recomputed (script section A) |
| homework-3 | items[2].prose | A researcher believes a rule's true annual Sharpe ratio is 0.5. Daily data; use $SE \approx 1/\sqrt{\text{y... | correct | recomputed (script section A) |
| homework-3 | items[2].question | How many years of data until 0.5 is two standard errors above zero? | correct | recomputed (script section A) |
| homework-3 | items[2].widget.answer | 16 | correct | recomputed (script section A) |
| homework-3 | items[2].widget.accept | 16: $2/\sqrt{n} = 0.5$ gives $n = 16$ | correct | recomputed (script section A) |
| homework-3 | items[2].widget.wrong[0].value | 4 | correct | recomputed (script section A) |
| homework-3 | items[2].widget.wrong[1].value | 8 | correct | recomputed (script section A) |
| homework-3 | items[2].feedback.generic | Not quite right. Solve $0.5 = 2/\sqrt{n}$. | correct | recomputed (script section A) |
| homework-3 | items[2].feedback.byKey.four | Four years is enough for a Sharpe of 1. Halving the Sharpe needs four times the data. | correct | recomputed (script section A) |
| homework-3 | items[2].feedback.byKey.eight | The years grow with the square of $2/SR$, not linearly. | correct | recomputed (script section A) |
| homework-3 | items[2].explain.text | $0.5 = 2/\sqrt{n}$ gives $\sqrt{n} = 4$, $n = 16$. A modest edge cannot be confirmed by a backtest of norma... | correct | recomputed (script section A) |
| homework-3 | items[3].prose | A rule earns 10 bp a day gross with turnover 0.5. Its cost per unit traded is a 2 bp half spread plus impac... | correct | recomputed (script section A) |
| homework-3 | items[3].widget.answer | 90 | correct | recomputed (script section A) |
| homework-3 | items[3].widget.accept | £90m: break-even cost $10/0.5 = 20$ bp, so $6\sqrt{B/10} = 18$ | correct | recomputed (script section A) |
| homework-3 | items[3].widget.wrong[0].value | 111.1 | correct | recomputed (script section A) |
| homework-3 | items[3].widget.wrong[1].value | 30 | correct | recomputed (script section A) |
| homework-3 | items[3].feedback.generic | Not quite right. Find the break-even cost first, then solve for $B$. | correct | recomputed (script section A) |
| homework-3 | items[3].feedback.byKey.nospread | You left out the 2 bp half spread: impact has only 18 bp to use. | correct | recomputed (script section A) |
| homework-3 | items[3].feedback.byKey.linear | You treated impact as linear in $B$. It grows with the square root. | correct | recomputed (script section A) |
| homework-3 | items[3].explain.text | Break-even cost is $10/0.5 = 20$ bp. Impact can use $20 - 2 = 18$ bp, so $\sqrt{B/10} = 3$ and $B = 90$. At... | correct | recomputed (script section A) |
| homework-3 | items[4].prose | Rule P is right on 40% of its active days, but its average winning day is three times its average losing day. | correct | 0.4 x 3 - 0.6 x 1 = 0.6 |
| homework-3 | items[4].widget.options[0].text | Its expected daily P&L is positive, so the low hit rate alone says nothing bad. | correct | 0.4 x 3 - 0.6 x 1 = 0.6 |
| homework-3 | items[4].widget.options[1].text | It loses money: it is wrong more often than right. | correct | 0.4 x 3 - 0.6 x 1 = 0.6 |
| homework-3 | items[4].widget.options[1].why | Size matters as well as frequency: $0.4 \times 3 - 0.6 \times 1 = 0.6$ units a day. | correct | 0.4 x 3 - 0.6 x 1 = 0.6 |
| homework-3 | items[4].widget.options[2].text | Its Sharpe ratio must be below 0.4. | correct | 0.4 x 3 - 0.6 x 1 = 0.6 |
| homework-3 | items[4].widget.options[2].why | The Sharpe ratio is not the hit rate. It depends on mean and sd. | correct | 0.4 x 3 - 0.6 x 1 = 0.6 |
| homework-3 | items[4].widget.options[3].text | A hit rate below 0.5 is a sign of look-ahead. | correct | 0.4 x 3 - 0.6 x 1 = 0.6 |
| homework-3 | items[4].widget.options[3].why | Look-ahead tends to give hit rates that are too high, not too low. | correct | 0.4 x 3 - 0.6 x 1 = 0.6 |
| homework-3 | items[4].feedback.generic | Not quite right. Weigh each outcome by its size. | correct | 0.4 x 3 - 0.6 x 1 = 0.6 |
| homework-3 | items[4].explain.text | With wins of 3 and losses of 1, the expected day is $0.4 \times 3 - 0.6 \times 1 = 0.6$. Report the hit rat... | correct | 0.4 x 3 - 0.6 x 1 = 0.6 |
| homework-3 | items[5].prose | A tear sheet lists the worst falls. `drawdown_table(equity, k)` returns the `k` deepest drawdown spells, de... | correct | grade-all solution check; rule A spells match l10 |
| homework-3 | items[5].widget.how | Check runs 6 hidden tests: an eight-day hand curve with two spells (one still open) at k = 1, 2 and 5, a ri... | correct | grade-all solution check; rule A spells match l10 |
| homework-3 | items[5].feedback.generic | Not quite right. Check where a spell starts and what ends it. | correct | grade-all solution check; rule A spells match l10 |
| homework-3 | items[5].explain.text | One pass keeps the current peak and the lowest point since it. A return to the peak closes the spell; one s... | correct | grade-all solution check; rule A spells match l10 |
| homework-3 | items[6].prose | Put level 3 together. `tear_sheet` runs the momentum rule through `backtest` and returns `{"strategy": ...,... | correct | grade-all solution check; equity below zero at c = 1 (engine run on make_bars() (script section B)) |
| homework-3 | items[6].question | Complete `tear_sheet(bars, lookback, cash0=1_000_000, half_spread_bp=2.0, c=1.0, adv=2_000_000, sigma=0.012)`. | correct | grade-all solution check; equity below zero at c = 1 (engine run on make_bars() (script section B)) |
| homework-3 | items[6].widget.how | Check runs 6 hidden tests on `bars = make_bars()` and `make_bars(300)`, at lookbacks 1, 2, 5 and 20. They u... | correct | grade-all solution check; equity below zero at c = 1 (engine run on make_bars() (script section B)) |
| homework-3 | items[6].feedback.generic | Not quite right. Compare one key at a time: the cost function is the usual culprit. | correct | grade-all solution check; equity below zero at c = 1 (engine run on make_bars() (script section B)) |
| homework-3 | items[6].explain.text | One cost function charges both sides, so the comparison is net against net. The positions are shifted one d... | correct | grade-all solution check; equity below zero at c = 1 (engine run on make_bars() (script section B)) |
| homework-3 | items[7].widget.prompt | A strategy is pitched as "market-neutral alpha" with this backtest of six years of daily data: annualised S... | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: 1/sqrt(6) = 0.41; 1.8 x 252 x 2.5 bp = 11.3%; 16.5 / 38 = 0.43 |
| homework-3 | items[7].widget.model | **Sharpe 1.1.** Good if it is net of costs; first ask whether it is. With six years of daily data its stand... | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: 1/sqrt(6) = 0.41; 1.8 x 252 x 2.5 bp = 11.3%; 16.5 / 38 = 0.43 |
| homework-3 | items[7].widget.rubric[0].text | Asks whether the Sharpe is net of costs | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: 1/sqrt(6) = 0.41; 1.8 x 252 x 2.5 bp = 11.3%; 16.5 / 38 = 0.43 |
| homework-3 | items[7].widget.rubric[1].text | Gives the standard error, about 0.4 for six years, and reads 1.1 against it | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: 1/sqrt(6) = 0.41; 1.8 x 252 x 2.5 bp = 11.3%; 16.5 / 38 = 0.43 |
| homework-3 | items[7].widget.rubric[2].text | Reads −38% as deep for the Sharpe, with Calmar or years-of-gains reasoning | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: 1/sqrt(6) = 0.41; 1.8 x 252 x 2.5 bp = 11.3%; 16.5 / 38 = 0.43 |
| homework-3 | items[7].widget.rubric[3].text | Computes the cost drag from turnover 1.8 (about 11% a year at 2.5 bp) and links it to net Sharpe or capacity | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: 1/sqrt(6) = 0.41; 1.8 x 252 x 2.5 bp = 11.3%; 16.5 / 38 = 0.43 |
| homework-3 | items[7].widget.rubric[4].text | Names beta 0.9 as the number that contradicts market-neutral, and says the Sharpe and drawdown may be the m... | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: 1/sqrt(6) = 0.41; 1.8 x 252 x 2.5 bp = 11.3%; 16.5 / 38 = 0.43 |
| homework-3 | items[7].widget.rubric[5].text | Asks for the benchmark's figures over the same years and an alpha | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: 1/sqrt(6) = 0.41; 1.8 x 252 x 2.5 bp = 11.3%; 16.5 / 38 = 0.43 |
| homework-3 | items[7].widget.rubric[6].text | First line has net Sharpe against the benchmark, maximum drawdown and beta | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: 1/sqrt(6) = 0.41; 1.8 x 252 x 2.5 bp = 11.3%; 16.5 / 38 = 0.43 |
| homework-3 | items[7].feedback.generic | Compare your note with the model answer and mark it against the rubric. | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: 1/sqrt(6) = 0.41; 1.8 x 252 x 2.5 bp = 11.3%; 16.5 / 38 = 0.43 |
| homework-3 | items[7].explain.text | Each number answers a different question: is it real, how much can it hurt, what does it cost, and where do... | correct | Lo (2002), The Statistics of Sharpe Ratios, IID case: 1/sqrt(6) = 0.41; 1.8 x 252 x 2.5 bp = 11.3%; 16.5 / 38 = 0.43 |
| homework-3 | items[5].widget.tests | 6 hidden tests: the model solution passes, the starter fails | correct | grade-all --code (page grader under Pyodide); mutants in script section D |
| homework-3 | items[6].widget.tests | 7 hidden tests: the model solution passes, the starter fails | correct | grade-all --code (page grader under Pyodide); mutants in script section D |
