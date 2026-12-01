# Claim ledger: backtest L1 to L3, audit round 2 (blind)

Rows: 2971. Verdicts: correct 2964, imprecise 4, wrong 3, unverified 0.

One row per prose, question, key, accept line, slip value, wrong option, hint, why, explain, feedback, summary, model-answer and rubric string of the 18 files. Code widgets have one row for the model solution; their `byKey.test-N` lines are rows of their own. Canvas data and hidden tests are checked by the script and the page grader and are not rows. `script check X` names a check in `docs/reports/backtest-L1-3-concepts-r2.py`, which reads the JSON at the path and recomputes it. `page grader exit 0` is `grade-all.mjs --code --strict-feedback` under Pyodide. The fix-pass rows of the round 1 fix are in the audit file.

| file | JSON path | claim | verdict | basis |
|---|---|---|---|---|
| l1-one-bar-at-a-time.json | `objectives[0]` | Design an event loop that can only see past data. | correct | Chan, Quantitative Trading ch. 3 (look-ahead bias); event-loop design, derivation from bars.iloc[: t + 1] |
| l1-one-bar-at-a-time.json | `objectives[1]` | Write the loop and a vectorised version, and test that they agree. | correct | Chan, Quantitative Trading ch. 3 (look-ahead bias); event-loop design, derivation from bars.iloc[: t + 1] |
| l1-one-bar-at-a-time.json | `screens[0].prose` | We build a backtesting engine one function per code screen, and later screens load your... | correct | López de Prado, AFML ch. 11 and 12 are on backtest dangers and CV backtests: pointer checked |
| l1-one-bar-at-a-time.json | `screens[1].prose` | Twelve daily bars of one share, oldest first, prices in £. Our first rule: **buy when t... | correct | table read: row 1 close 100.28 > 99.59; fill at row 2 open 98.81 |
| l1-one-bar-at-a-time.json | `screens[1].question` | Tap the first row on which the rule can act. | correct | table read: row 1 close 100.28 > 99.59; fill at row 2 open 98.81 |
| l1-one-bar-at-a-time.json | `screens[1].widget.answer` | ["r1"] | correct | table read: row 1 close 100.28 > 99.59; fill at row 2 open 98.81 |
| l1-one-bar-at-a-time.json | `screens[1].hints[0].text` | The rule compares two closes. Which row is the first to have a yesterday? | correct | table read: row 1 close 100.28 > 99.59; fill at row 2 open 98.81 |
| l1-one-bar-at-a-time.json | `screens[1].hints[1].text` | Row 0 is the first bar we have. Nothing comes before it. | correct | table read: row 1 close 100.28 > 99.59; fill at row 2 open 98.81 |
| l1-one-bar-at-a-time.json | `screens[1].hints[2].text` | Row 1 has row 0 as its yesterday, and 100.28 beats 99.59. | correct | table read: row 1 close 100.28 > 99.59; fill at row 2 open 98.81 |
| l1-one-bar-at-a-time.json | `screens[1].feedback.correct` | Row 1: the first bar with a yesterday, and its close beats it. | correct | table read: row 1 close 100.28 > 99.59; fill at row 2 open 98.81 |
| l1-one-bar-at-a-time.json | `screens[1].feedback.generic` | Not quite right. Find the first row whose close can be compared with the close before it. | correct | table read: row 1 close 100.28 > 99.59; fill at row 2 open 98.81 |
| l1-one-bar-at-a-time.json | `screens[1].feedback.byKey.r0` | Row 0 has no yesterday in the data, so the rule has nothing to compare it with. | correct | table read: row 1 close 100.28 > 99.59; fill at row 2 open 98.81 |
| l1-one-bar-at-a-time.json | `screens[1].feedback.byKey.r2` | Row 2 is where the trade can first be filled, at its open. The rule itself spoke a row ... | correct | table read: row 1 close 100.28 > 99.59; fill at row 2 open 98.81 |
| l1-one-bar-at-a-time.json | `screens[1].explain.text` | Row 1 is the first bar with a yesterday, and its close of 100.28 beats 99.59. The decis... | correct | table read: row 1 close 100.28 > 99.59; fill at row 2 open 98.81 |
| l1-one-bar-at-a-time.json | `screens[2].prose` | The same twelve closes as cells. Move the slider to step the pointer `now` forward one ... | correct | script check l1.s2: bars 0..7 are 8 rows |
| l1-one-bar-at-a-time.json | `screens[2].question` | Step to bar 7. How many rows of history can the strategy read there? | correct | script check l1.s2: bars 0..7 are 8 rows |
| l1-one-bar-at-a-time.json | `screens[2].widget.answer` | 8 | correct | script check l1.s2: bars 0..7 are 8 rows |
| l1-one-bar-at-a-time.json | `screens[2].widget.accept` | 8: bars 0 to 7, today's bar included. | correct | script check l1.s2: bars 0..7 are 8 rows |
| l1-one-bar-at-a-time.json | `screens[2].widget.wrong[0].value` | 7 | correct | script check l1.s2: bars 0..7 are 8 rows |
| l1-one-bar-at-a-time.json | `screens[2].widget.wrong[1].value` | 12 | correct | script check l1.s2: bars 0..7 are 8 rows |
| l1-one-bar-at-a-time.json | `screens[2].hints[0].text` | Count the lit cells when the pointer is on bar 7. | correct | script check l1.s2: bars 0..7 are 8 rows |
| l1-one-bar-at-a-time.json | `screens[2].hints[1].text` | Bars are numbered from 0, so bar 7 is the eighth bar. | correct | script check l1.s2: bars 0..7 are 8 rows |
| l1-one-bar-at-a-time.json | `screens[2].hints[2].text` | Bars 0, 1, ..., 7 make 8 rows. | correct | script check l1.s2: bars 0..7 are 8 rows |
| l1-one-bar-at-a-time.json | `screens[2].feedback.correct` | Eight rows: bars 0 to 7. | correct | script check l1.s2: bars 0..7 are 8 rows |
| l1-one-bar-at-a-time.json | `screens[2].feedback.generic` | Not quite right. Count every lit cell, including the one under the pointer. | correct | script check l1.s2: bars 0..7 are 8 rows |
| l1-one-bar-at-a-time.json | `screens[2].feedback.byKey.seven` | You left out bar 7 itself. The strategy decides after bar 7's close, so that bar is his... | correct | script check l1.s2: bars 0..7 are 8 rows |
| l1-one-bar-at-a-time.json | `screens[2].feedback.byKey.all` | You counted the greyed bars as well. Bars 8 to 11 are the future at bar 7. | correct | script check l1.s2: bars 0..7 are 8 rows |
| l1-one-bar-at-a-time.json | `screens[2].explain.text` | At bar 7 the strategy reads bars 0 to 7, eight rows, and nothing after. Each step adds ... | correct | script check l1.s2: bars 0..7 are 8 rows |
| l1-one-bar-at-a-time.json | `screens[3].prose` | What you just did with the slider is an **event loop**: for each bar, hand the strategy... | correct | page grader (Pyodide) exit 0; authored mutants first fail tests 1 and 3; spy design reads what decide saw |
| l1-one-bar-at-a-time.json | `screens[3].question` | Complete `run_loop(bars, decide)`. | correct | page grader (Pyodide) exit 0; authored mutants first fail tests 1 and 3; spy design reads what decide saw |
| l1-one-bar-at-a-time.json | `screens[3].widget.solution` | model solution passes every hidden test; the starter fails | correct | page grader (Pyodide) exit 0; authored mutants first fail tests 1 and 3; spy design reads what decide saw |
| l1-one-bar-at-a-time.json | `screens[3].widget.how` | Check runs 7 hidden tests on `hand_bars()` and `make_bars(n)`, both already defined, wi... | correct | page grader (Pyodide) exit 0; authored mutants first fail tests 1 and 3; spy design reads what decide saw |
| l1-one-bar-at-a-time.json | `screens[3].hints[0].text` | `bars.iloc[a:b]` takes rows by position, from `a` up to but not including `b`. | correct | page grader (Pyodide) exit 0; authored mutants first fail tests 1 and 3; spy design reads what decide saw |
| l1-one-bar-at-a-time.json | `screens[3].hints[1].text` | Bar `t` must be in the history, so the slice ends at `t + 1`. | correct | page grader (Pyodide) exit 0; authored mutants first fail tests 1 and 3; spy design reads what decide saw |
| l1-one-bar-at-a-time.json | `screens[3].hints[2].text` | `history = bars.iloc[: t + 1]`, then `targets.append(decide(history))`. | correct | page grader (Pyodide) exit 0; authored mutants first fail tests 1 and 3; spy design reads what decide saw |
| l1-one-bar-at-a-time.json | `screens[3].feedback.correct` | The loop passes, and the spy saw 1, 2, 3, 4 and 5 rows: never a bar ahead. | correct | page grader (Pyodide) exit 0; authored mutants first fail tests 1 and 3; spy design reads what decide saw |
| l1-one-bar-at-a-time.json | `screens[3].feedback.generic` | Some tests failed. Slice `bars.iloc[: t + 1]` at each step and append what `decide` ret... | correct | page grader (Pyodide) exit 0; authored mutants first fail tests 1 and 3; spy design reads what decide saw |
| l1-one-bar-at-a-time.json | `screens[3].feedback.byKey.test-1` | Your targets differ on the hand frame. Hand `decide` bars 0 to `t` and no more: `bars.i... | correct | page grader (Pyodide) exit 0; authored mutants first fail tests 1 and 3; spy design reads what decide saw |
| l1-one-bar-at-a-time.json | `screens[3].feedback.byKey.test-3` | The spy saw the wrong number of rows. At bar `t` the history holds `t + 1` rows: use `i... | correct | page grader (Pyodide) exit 0; authored mutants first fail tests 1 and 3; spy design reads what decide saw |
| l1-one-bar-at-a-time.json | `screens[3].explain.text` | The slice `bars.iloc[: t + 1]` is the only line that matters: it hands over bars 0 to `... | correct | page grader (Pyodide) exit 0; authored mutants first fail tests 1 and 3; spy design reads what decide saw |
| l1-one-bar-at-a-time.json | `screens[4].prose` | Same loop, real calendar. It is Tuesday 10 March, just after the close, and `decide` is... | correct | point-in-time rule (Chan, Quantitative Trading ch. 3 (look-ahead bias)); script check l1.s4.calendar: 10 March 2020 is a Tuesday in a leap year; 15 March is 5 days on |
| l1-one-bar-at-a-time.json | `screens[4].question` | Which can `decide` use on Tuesday 10 March? Select all that apply. | correct | point-in-time rule (Chan, Quantitative Trading ch. 3 (look-ahead bias)); script check l1.s4.calendar: 10 March 2020 is a Tuesday in a leap year; 15 March is 5 days on |
| l1-one-bar-at-a-time.json | `screens[4].widget.options[0].text` | Tuesday's high | correct | point-in-time rule (Chan, Quantitative Trading ch. 3 (look-ahead bias)); script check l1.s4.calendar: 10 March 2020 is a Tuesday in a leap year; 15 March is 5 days on |
| l1-one-bar-at-a-time.json | `screens[4].widget.options[1].text` | Tuesday's volume | correct | point-in-time rule (Chan, Quantitative Trading ch. 3 (look-ahead bias)); script check l1.s4.calendar: 10 March 2020 is a Tuesday in a leap year; 15 March is 5 days on |
| l1-one-bar-at-a-time.json | `screens[4].widget.options[2].text` | Tuesday's close | correct | point-in-time rule (Chan, Quantitative Trading ch. 3 (look-ahead bias)); script check l1.s4.calendar: 10 March 2020 is a Tuesday in a leap year; 15 March is 5 days on |
| l1-one-bar-at-a-time.json | `screens[4].widget.options[3].text` | Wednesday's open | correct | point-in-time rule (Chan, Quantitative Trading ch. 3 (look-ahead bias)); script check l1.s4.calendar: 10 March 2020 is a Tuesday in a leap year; 15 March is 5 days on |
| l1-one-bar-at-a-time.json | `screens[4].widget.options[3].why` | Wednesday's open happens tomorrow morning. You can trade at it, but you cannot read it ... | correct | point-in-time rule (Chan, Quantitative Trading ch. 3 (look-ahead bias)); script check l1.s4.calendar: 10 March 2020 is a Tuesday in a leap year; 15 March is 5 days on |
| l1-one-bar-at-a-time.json | `screens[4].widget.options[4].text` | February's figure | correct | point-in-time rule (Chan, Quantitative Trading ch. 3 (look-ahead bias)); script check l1.s4.calendar: 10 March 2020 is a Tuesday in a leap year; 15 March is 5 days on |
| l1-one-bar-at-a-time.json | `screens[4].widget.options[4].why` | February's figure is published on 15 March, five days from now. Using it on the 10th is... | correct | point-in-time rule (Chan, Quantitative Trading ch. 3 (look-ahead bias)); script check l1.s4.calendar: 10 March 2020 is a Tuesday in a leap year; 15 March is 5 days on |
| l1-one-bar-at-a-time.json | `screens[4].widget.options[5].text` | January's figure | correct | point-in-time rule (Chan, Quantitative Trading ch. 3 (look-ahead bias)); script check l1.s4.calendar: 10 March 2020 is a Tuesday in a leap year; 15 March is 5 days on |
| l1-one-bar-at-a-time.json | `screens[4].hints[0].text` | For each item ask: has it been printed by Tuesday evening? | correct | point-in-time rule (Chan, Quantitative Trading ch. 3 (look-ahead bias)); script check l1.s4.calendar: 10 March 2020 is a Tuesday in a leap year; 15 March is 5 days on |
| l1-one-bar-at-a-time.json | `screens[4].hints[1].text` | Every number in Tuesday's own bar is final once the market shuts. | correct | point-in-time rule (Chan, Quantitative Trading ch. 3 (look-ahead bias)); script check l1.s4.calendar: 10 March 2020 is a Tuesday in a leap year; 15 March is 5 days on |
| l1-one-bar-at-a-time.json | `screens[4].hints[2].text` | Tuesday's high, volume and close, plus January's figure (published 15 February). Not We... | correct | point-in-time rule (Chan, Quantitative Trading ch. 3 (look-ahead bias)); script check l1.s4.calendar: 10 March 2020 is a Tuesday in a leap year; 15 March is 5 days on |
| l1-one-bar-at-a-time.json | `screens[4].feedback.correct` | Tuesday's bar and January's figure; tomorrow's open and February's figure are still in ... | correct | point-in-time rule (Chan, Quantitative Trading ch. 3 (look-ahead bias)); script check l1.s4.calendar: 10 March 2020 is a Tuesday in a leap year; 15 March is 5 days on |
| l1-one-bar-at-a-time.json | `screens[4].feedback.generic` | Not quite right. Keep only what has been published by Tuesday evening. | correct | point-in-time rule (Chan, Quantitative Trading ch. 3 (look-ahead bias)); script check l1.s4.calendar: 10 March 2020 is a Tuesday in a leap year; 15 March is 5 days on |
| l1-one-bar-at-a-time.json | `screens[4].feedback.byKey.open` | Wednesday's open is tomorrow's price. The order can fill there, but the decision cannot... | correct | point-in-time rule (Chan, Quantitative Trading ch. 3 (look-ahead bias)); script check l1.s4.calendar: 10 March 2020 is a Tuesday in a leap year; 15 March is 5 days on |
| l1-one-bar-at-a-time.json | `screens[4].feedback.byKey.feb` | February's figure describes the past, but it is not published until 15 March. What matt... | correct | point-in-time rule (Chan, Quantitative Trading ch. 3 (look-ahead bias)); script check l1.s4.calendar: 10 March 2020 is a Tuesday in a leap year; 15 March is 5 days on |
| l1-one-bar-at-a-time.json | `screens[4].explain.text` | A value is usable at bar `t` when it was known by then, not when the thing it describes... | correct | point-in-time rule (Chan, Quantitative Trading ch. 3 (look-ahead bias)); script check l1.s4.calendar: 10 March 2020 is a Tuesday in a leap year; 15 March is 5 days on |
| l1-one-bar-at-a-time.json | `screens[5].prose` | The loop calls `decide` once per bar, so it is slow. Pandas does a whole column at once... | correct | pandas reference (rolling/shift/pct_change/cummax); page grader exit 0; mutants NaN, shift(-1), shift(1) first fail test 1 |
| l1-one-bar-at-a-time.json | `screens[5].question` | Complete `vector_targets(close, lookback)`. | correct | pandas reference (rolling/shift/pct_change/cummax); page grader exit 0; mutants NaN, shift(-1), shift(1) first fail test 1 |
| l1-one-bar-at-a-time.json | `screens[5].widget.solution` | model solution passes every hidden test; the starter fails | correct | pandas reference (rolling/shift/pct_change/cummax); page grader exit 0; mutants NaN, shift(-1), shift(1) first fail test 1 |
| l1-one-bar-at-a-time.json | `screens[5].widget.how` | Check runs 7 hidden tests: a five-bar hand series at lookbacks 1, 2 and 5 (longer than ... | correct | pandas reference (rolling/shift/pct_change/cummax); page grader exit 0; mutants NaN, shift(-1), shift(1) first fail test 1 |
| l1-one-bar-at-a-time.json | `screens[5].hints[0].text` | `np.sign` of a Series is a Series of −1, 0 and 1, and NaN stays NaN. | correct | pandas reference (rolling/shift/pct_change/cummax); page grader exit 0; mutants NaN, shift(-1), shift(1) first fail test 1 |
| l1-one-bar-at-a-time.json | `screens[5].hints[1].text` | The first `lookback` returns are NaN: there is no bar that far back. | correct | pandas reference (rolling/shift/pct_change/cummax); page grader exit 0; mutants NaN, shift(-1), shift(1) first fail test 1 |
| l1-one-bar-at-a-time.json | `screens[5].hints[2].text` | `ret = close.pct_change(lookback)`, then `return np.sign(ret).fillna(0)`. | correct | pandas reference (rolling/shift/pct_change/cummax); page grader exit 0; mutants NaN, shift(-1), shift(1) first fail test 1 |
| l1-one-bar-at-a-time.json | `screens[5].feedback.correct` | The fast version agrees with the loop, bar for bar. | correct | pandas reference (rolling/shift/pct_change/cummax); page grader exit 0; mutants NaN, shift(-1), shift(1) first fail test 1 |
| l1-one-bar-at-a-time.json | `screens[5].feedback.generic` | Some tests failed. Take `np.sign(close.pct_change(lookback))` and replace the NaNs with 0. | correct | pandas reference (rolling/shift/pct_change/cummax); page grader exit 0; mutants NaN, shift(-1), shift(1) first fail test 1 |
| l1-one-bar-at-a-time.json | `screens[5].feedback.byKey.test-1` | Your targets differ on the hand series. Take `np.sign(close.pct_change(lookback))` with... | correct | pandas reference (rolling/shift/pct_change/cummax); page grader exit 0; mutants NaN, shift(-1), shift(1) first fail test 1 |
| l1-one-bar-at-a-time.json | `screens[5].explain.text` | One line does what the loop does in sixty calls. But the line can reach forward: `close... | correct | pandas reference (rolling/shift/pct_change/cummax); page grader exit 0; mutants NaN, shift(-1), shift(1) first fail test 1 |
| l1-one-bar-at-a-time.json | `screens[6].prose` | Edge case. The rule now uses a 5-day lookback: the sign of the return from bar $t - 5$ ... | correct | derivation: bar t needs bar t-5, so bars 0..4 have no 5-day return |
| l1-one-bar-at-a-time.json | `screens[6].question` | Tap every bar whose target must be 0 because the 5-day return does not exist yet. | correct | derivation: bar t needs bar t-5, so bars 0..4 have no 5-day return |
| l1-one-bar-at-a-time.json | `screens[6].widget.answer` | ["c0", "c1", "c2", "c3", "c4"] | correct | derivation: bar t needs bar t-5, so bars 0..4 have no 5-day return |
| l1-one-bar-at-a-time.json | `screens[6].widget.wrong[0].set` | ["c0", "c1", "c2", "c3"] | correct | derivation: bar t needs bar t-5, so bars 0..4 have no 5-day return |
| l1-one-bar-at-a-time.json | `screens[6].widget.wrong[1].set` | ["c0", "c1", "c2", "c3", "c4", "c5"] | correct | derivation: bar t needs bar t-5, so bars 0..4 have no 5-day return |
| l1-one-bar-at-a-time.json | `screens[6].hints[0].text` | At bar $t$ the rule needs the close at bar $t - 5$. | correct | derivation: bar t needs bar t-5, so bars 0..4 have no 5-day return |
| l1-one-bar-at-a-time.json | `screens[6].hints[1].text` | Bar 5 can look back to bar 0. Bar 4 would need bar −1. | correct | derivation: bar t needs bar t-5, so bars 0..4 have no 5-day return |
| l1-one-bar-at-a-time.json | `screens[6].hints[2].text` | Bars 0 to 4 have no 5-day return: five bars, target 0 each. | correct | derivation: bar t needs bar t-5, so bars 0..4 have no 5-day return |
| l1-one-bar-at-a-time.json | `screens[6].feedback.correct` | Bars 0 to 4: five bars with no signal, each holding 0. | correct | derivation: bar t needs bar t-5, so bars 0..4 have no 5-day return |
| l1-one-bar-at-a-time.json | `screens[6].feedback.generic` | Not quite right. Shade each bar that cannot reach five bars back. | correct | derivation: bar t needs bar t-5, so bars 0..4 have no 5-day return |
| l1-one-bar-at-a-time.json | `screens[6].feedback.byKey.four` | You stopped at bar 3. Bar 4 needs the close at bar −1, which does not exist. | correct | derivation: bar t needs bar t-5, so bars 0..4 have no 5-day return |
| l1-one-bar-at-a-time.json | `screens[6].feedback.byKey.six` | Bar 5 can use bar 0 as its start, so its 5-day return exists. | correct | derivation: bar t needs bar t-5, so bars 0..4 have no 5-day return |
| l1-one-bar-at-a-time.json | `screens[6].explain.text` | The first `lookback` bars have no signal, so their target is 0, never NaN. A NaN target... | correct | derivation: bar t needs bar t-5, so bars 0..4 have no 5-day return |
| l1-one-bar-at-a-time.json | `screens[7].prose` | A colleague's rule: buy when the close is above `df["close"].rolling(5, center=True).me... | correct | script check l1.s7.centre5: rolling(5, center=True) at 7 reads 5..9; validation l9 holds centred_vs_trailing |
| l1-one-bar-at-a-time.json | `screens[7].question` | Tap the closes that the average at bar 7 uses. | correct | script check l1.s7.centre5: rolling(5, center=True) at 7 reads 5..9; validation l9 holds centred_vs_trailing |
| l1-one-bar-at-a-time.json | `screens[7].widget.answer` | ["c5", "c6", "c7", "c8", "c9"] | correct | script check l1.s7.centre5: rolling(5, center=True) at 7 reads 5..9; validation l9 holds centred_vs_trailing |
| l1-one-bar-at-a-time.json | `screens[7].widget.wrong[0].set` | ["c3", "c4", "c5", "c6", "c7"] | correct | script check l1.s7.centre5: rolling(5, center=True) at 7 reads 5..9; validation l9 holds centred_vs_trailing |
| l1-one-bar-at-a-time.json | `screens[7].hints[0].text` | `center=True` puts the label in the middle of the window, not at its end. | correct | script check l1.s7.centre5: rolling(5, center=True) at 7 reads 5..9; validation l9 holds centred_vs_trailing |
| l1-one-bar-at-a-time.json | `screens[7].hints[1].text` | A 5-bar window centred on bar 7 has two bars on each side. | correct | script check l1.s7.centre5: rolling(5, center=True) at 7 reads 5..9; validation l9 holds centred_vs_trailing |
| l1-one-bar-at-a-time.json | `screens[7].hints[2].text` | Bars 5, 6, 7, 8 and 9. | correct | script check l1.s7.centre5: rolling(5, center=True) at 7 reads 5..9; validation l9 holds centred_vs_trailing |
| l1-one-bar-at-a-time.json | `screens[7].feedback.correct` | Bars 5 to 9: two of them are after bar 7. | correct | script check l1.s7.centre5: rolling(5, center=True) at 7 reads 5..9; validation l9 holds centred_vs_trailing |
| l1-one-bar-at-a-time.json | `screens[7].feedback.generic` | Not quite right. Put bar 7 in the middle of five bars. | correct | script check l1.s7.centre5: rolling(5, center=True) at 7 reads 5..9; validation l9 holds centred_vs_trailing |
| l1-one-bar-at-a-time.json | `screens[7].feedback.byKey.trailing` | You picked the trailing window, bars 3 to 7. With `center=True` pandas centres the wind... | correct | script check l1.s7.centre5: rolling(5, center=True) at 7 reads 5..9; validation l9 holds centred_vs_trailing |
| l1-one-bar-at-a-time.json | `screens[7].explain.text` | The centred mean at bar 7 averages bars 5 to 9, so the rule compares today with two clo... | correct | script check l1.s7.centre5: rolling(5, center=True) at 7 reads 5..9; validation l9 holds centred_vs_trailing |
| l1-one-bar-at-a-time.json | `screens[8].prose` | You wrote both halves of the design. The rule is $\text{target}_t = f(\text{bar}_0, \ld... | correct | derivation: the loop slices to t; same rule gives same targets |
| l1-one-bar-at-a-time.json | `screens[8].question` | Why does the engine keep the slow loop once the fast version exists? | correct | derivation: the loop slices to t; same rule gives same targets |
| l1-one-bar-at-a-time.json | `screens[8].widget.options[0].text` | It cannot see the future by construction, so it is the reference the fast version must ... | correct | derivation: the loop slices to t; same rule gives same targets |
| l1-one-bar-at-a-time.json | `screens[8].widget.options[1].text` | It is faster on long histories | correct | derivation: the loop slices to t; same rule gives same targets |
| l1-one-bar-at-a-time.json | `screens[8].widget.options[1].why` | You picked speed, but the loop is the slow one: it slices the history and calls `decide... | correct | derivation: the loop slices to t; same rule gives same targets |
| l1-one-bar-at-a-time.json | `screens[8].widget.options[2].text` | It gives a more realistic, lower Sharpe ratio | correct | derivation: the loop slices to t; same rule gives same targets |
| l1-one-bar-at-a-time.json | `screens[8].widget.options[2].why` | Run on the same honest rule, both give the same targets and so the same Sharpe. A diffe... | correct | derivation: the loop slices to t; same rule gives same targets |
| l1-one-bar-at-a-time.json | `screens[8].widget.options[3].text` | It fills orders at better prices | correct | derivation: the loop slices to t; same rule gives same targets |
| l1-one-bar-at-a-time.json | `screens[8].widget.options[3].why` | Neither version fills anything yet. Both only produce targets; fills come in lesson 5. | correct | derivation: the loop slices to t; same rule gives same targets |
| l1-one-bar-at-a-time.json | `screens[8].feedback.correct` | The loop is the honest reference; the fast version is checked against it. | correct | derivation: the loop slices to t; same rule gives same targets |
| l1-one-bar-at-a-time.json | `screens[8].feedback.generic` | Not quite right. Think about which version could read tomorrow by mistake. | correct | derivation: the loop slices to t; same rule gives same targets |
| l1-one-bar-at-a-time.json | `screens[8].explain.text` | The loop hands over bars 0 to `t` and nothing else, so no rule run through it can peek.... | correct | derivation: the loop slices to t; same rule gives same targets |
| l1-one-bar-at-a-time.json | `screens[9].prose` | The loop's safety rests on one slice. Each candidate below runs without an error on a D... | correct | iloc is end-exclusive (pandas); derivation |
| l1-one-bar-at-a-time.json | `screens[9].question` | Which slice is the history at bar `t`? | correct | iloc is end-exclusive (pandas); derivation |
| l1-one-bar-at-a-time.json | `screens[9].widget.options[0].text` | `bars.iloc[: t + 1]` | correct | iloc is end-exclusive (pandas); derivation |
| l1-one-bar-at-a-time.json | `screens[9].widget.options[1].text` | `bars.iloc[:t]` | correct | iloc is end-exclusive (pandas); derivation |
| l1-one-bar-at-a-time.json | `screens[9].widget.options[1].why` | You left out bar `t` itself. Its close is known when we decide after the close, so this... | correct | iloc is end-exclusive (pandas); derivation |
| l1-one-bar-at-a-time.json | `screens[9].widget.options[2].text` | `bars.iloc[: t + 2]` | correct | iloc is end-exclusive (pandas); derivation |
| l1-one-bar-at-a-time.json | `screens[9].widget.options[2].why` | You included bar `t + 1`, tomorrow's bar. The strategy would read tomorrow's close today. | correct | iloc is end-exclusive (pandas); derivation |
| l1-one-bar-at-a-time.json | `screens[9].widget.options[3].text` | `bars.iloc[t:]` | correct | iloc is end-exclusive (pandas); derivation |
| l1-one-bar-at-a-time.json | `screens[9].widget.options[3].why` | You took bar `t` and everything after it: the whole future and none of the past. | correct | iloc is end-exclusive (pandas); derivation |
| l1-one-bar-at-a-time.json | `screens[9].hints[0].text` | `iloc[a:b]` stops before position `b`. | correct | iloc is end-exclusive (pandas); derivation |
| l1-one-bar-at-a-time.json | `screens[9].hints[1].text` | We want positions 0, 1, ..., `t`, so the stop is `t + 1`. | correct | iloc is end-exclusive (pandas); derivation |
| l1-one-bar-at-a-time.json | `screens[9].hints[2].text` | `bars.iloc[: t + 1]` holds `t + 1` rows, ending at bar `t`. | correct | iloc is end-exclusive (pandas); derivation |
| l1-one-bar-at-a-time.json | `screens[9].feedback.correct` | Positions 0 to `t`: today included, tomorrow excluded. | correct | iloc is end-exclusive (pandas); derivation |
| l1-one-bar-at-a-time.json | `screens[9].feedback.generic` | Not quite right. Find the slice that ends exactly at bar `t`. | correct | iloc is end-exclusive (pandas); derivation |
| l1-one-bar-at-a-time.json | `screens[9].feedback.byKey.lag` | That slice is safe but late: it drops today's bar, which is known at the close. | correct | iloc is end-exclusive (pandas); derivation |
| l1-one-bar-at-a-time.json | `screens[9].feedback.byKey.ahead` | That slice reaches tomorrow: one row of look-ahead. | correct | iloc is end-exclusive (pandas); derivation |
| l1-one-bar-at-a-time.json | `screens[9].explain.text` | `iloc` stops before its end, so `: t + 1` ends at bar `t`. One less is a needless one-d... | correct | iloc is end-exclusive (pandas); derivation |
| l1-one-bar-at-a-time.json | `screens[10].prose` | A desk's researcher prototypes a rule in vectorised pandas on five years of bars: annua... | correct | Chan, Quantitative Trading ch. 3 (look-ahead bias): event-driven replay is the reference; both engines deterministic |
| l1-one-bar-at-a-time.json | `screens[10].question` | What should the desk conclude? | correct | Chan, Quantitative Trading ch. 3 (look-ahead bias): event-driven replay is the reference; both engines deterministic |
| l1-one-bar-at-a-time.json | `screens[10].widget.options[0].text` | Trust the replay, and find where the vectorised code uses data the loop never hands over | correct | Chan, Quantitative Trading ch. 3 (look-ahead bias): event-driven replay is the reference; both engines deterministic |
| l1-one-bar-at-a-time.json | `screens[10].widget.options[1].text` | Report the average, 0.85 | correct | Chan, Quantitative Trading ch. 3 (look-ahead bias): event-driven replay is the reference; both engines deterministic |
| l1-one-bar-at-a-time.json | `screens[10].widget.options[1].why` | You averaged a correct number with a wrong one. The two engines should agree exactly on... | correct | Chan, Quantitative Trading ch. 3 (look-ahead bias): event-driven replay is the reference; both engines deterministic |
| l1-one-bar-at-a-time.json | `screens[10].widget.options[2].text` | Trust the prototype: the replay is slower and adds noise | correct | Chan, Quantitative Trading ch. 3 (look-ahead bias): event-driven replay is the reference; both engines deterministic |
| l1-one-bar-at-a-time.json | `screens[10].widget.options[2].why` | You treated the replay as noisy. With the same rule and data it is deterministic; it is... | correct | Chan, Quantitative Trading ch. 3 (look-ahead bias): event-driven replay is the reference; both engines deterministic |
| l1-one-bar-at-a-time.json | `screens[10].widget.options[3].text` | Rerun both with a new random seed | correct | Chan, Quantitative Trading ch. 3 (look-ahead bias): event-driven replay is the reference; both engines deterministic |
| l1-one-bar-at-a-time.json | `screens[10].widget.options[3].why` | Neither engine is random. The same bars give the same targets every time, so a rerun gi... | correct | Chan, Quantitative Trading ch. 3 (look-ahead bias): event-driven replay is the reference; both engines deterministic |
| l1-one-bar-at-a-time.json | `screens[10].hints[0].text` | Both engines saw the same rule and the same bars. | correct | Chan, Quantitative Trading ch. 3 (look-ahead bias): event-driven replay is the reference; both engines deterministic |
| l1-one-bar-at-a-time.json | `screens[10].hints[1].text` | Only one of them can hand the rule a bar from the future. | correct | Chan, Quantitative Trading ch. 3 (look-ahead bias): event-driven replay is the reference; both engines deterministic |
| l1-one-bar-at-a-time.json | `screens[10].hints[2].text` | The replay is the reference. A higher prototype Sharpe points to a peek, such as a `shi... | correct | Chan, Quantitative Trading ch. 3 (look-ahead bias): event-driven replay is the reference; both engines deterministic |
| l1-one-bar-at-a-time.json | `screens[10].feedback.correct` | The replay is the reference; the gap is a bug to find. | correct | Chan, Quantitative Trading ch. 3 (look-ahead bias): event-driven replay is the reference; both engines deterministic |
| l1-one-bar-at-a-time.json | `screens[10].feedback.generic` | Not quite right. Ask which engine could have read a bar it should not have. | correct | Chan, Quantitative Trading ch. 3 (look-ahead bias): event-driven replay is the reference; both engines deterministic |
| l1-one-bar-at-a-time.json | `screens[10].feedback.byKey.avg` | Averaging hides the bug. Find the line where the two disagree. | correct | Chan, Quantitative Trading ch. 3 (look-ahead bias): event-driven replay is the reference; both engines deterministic |
| l1-one-bar-at-a-time.json | `screens[10].feedback.byKey.proto` | Speed has nothing to do with it. The replay is lower because it cannot see ahead. | correct | Chan, Quantitative Trading ch. 3 (look-ahead bias): event-driven replay is the reference; both engines deterministic |
| l1-one-bar-at-a-time.json | `screens[10].explain.text` | When an interviewer asks about an "event-driven backtester", they mean this loop: bars ... | correct | Chan, Quantitative Trading ch. 3 (look-ahead bias): event-driven replay is the reference; both engines deterministic |
| l1-one-bar-at-a-time.json | `summary.ideas[0]` | An event loop hands the strategy bars 0 to $t$, records its target and moves on, so it ... | correct | restates s1 to s7; script check l1.s7.centre5 |
| l1-one-bar-at-a-time.json | `summary.ideas[1]` | A value is usable at bar $t$ only if it was known by then: today's bar yes, tomorrow's ... | correct | restates s1 to s7; script check l1.s7.centre5 |
| l1-one-bar-at-a-time.json | `summary.ideas[2]` | The vectorised version is fast but one `shift(-1)` from peeking, so a test checks that ... | correct | restates s1 to s7; script check l1.s7.centre5 |
| l1-one-bar-at-a-time.json | `summary.formula.name` | History at bar $t$ | correct | restates s1 to s7; script check l1.s7.centre5 |
| l1-one-bar-at-a-time.json | `summary.formula.tex` | \text{history}_t = (\text{bar}_0, \text{bar}_1, \ldots, \text{bar}_t) | correct | restates s1 to s7; script check l1.s7.centre5 |
| l1-one-bar-at-a-time.json | `summary.formula.note` | In pandas: `bars.iloc[: t + 1]`. | correct | restates s1 to s7; script check l1.s7.centre5 |
| l1-one-bar-at-a-time.json | `summary.trap` | `rolling(5, center=True)` looks two bars ahead. Any window, shift or statistic must end... | correct | restates s1 to s7; script check l1.s7.centre5 |
| l1-one-bar-at-a-time.json | `quiz[0].prose` | `run_loop` is at the very first bar, $t = 0$. | correct | bars.iloc[:1] is one row |
| l1-one-bar-at-a-time.json | `quiz[0].question` | How many rows does `decide` receive? | correct | bars.iloc[:1] is one row |
| l1-one-bar-at-a-time.json | `quiz[0].widget.answer` | 1 | correct | bars.iloc[:1] is one row |
| l1-one-bar-at-a-time.json | `quiz[0].widget.accept` | 1: bar 0 itself. | correct | bars.iloc[:1] is one row |
| l1-one-bar-at-a-time.json | `quiz[0].widget.wrong[0].value` | 0 | correct | bars.iloc[:1] is one row |
| l1-one-bar-at-a-time.json | `quiz[0].feedback.correct` | One row: bar 0. | correct | bars.iloc[:1] is one row |
| l1-one-bar-at-a-time.json | `quiz[0].feedback.generic` | Not quite right. `bars.iloc[: 0 + 1]` holds one row. | correct | bars.iloc[:1] is one row |
| l1-one-bar-at-a-time.json | `quiz[0].feedback.byKey.zero` | You left out bar 0 itself. Its close is known when we decide. | correct | bars.iloc[:1] is one row |
| l1-one-bar-at-a-time.json | `quiz[0].explain.text` | `bars.iloc[:1]` is the first row alone. The strategy decides after bar 0's close with o... | correct | bars.iloc[:1] is one row |
| l1-one-bar-at-a-time.json | `quiz[1].prose` | `vector_targets(close, 20)` runs on 1,260 daily bars. | correct | script check l1.q1: pct_change(20) has 20 NaN |
| l1-one-bar-at-a-time.json | `quiz[1].question` | How many targets at the start are 0 because there is no 20-day return yet? | correct | script check l1.q1: pct_change(20) has 20 NaN |
| l1-one-bar-at-a-time.json | `quiz[1].widget.answer` | 20 | correct | script check l1.q1: pct_change(20) has 20 NaN |
| l1-one-bar-at-a-time.json | `quiz[1].widget.accept` | 20: bars 0 to 19. | correct | script check l1.q1: pct_change(20) has 20 NaN |
| l1-one-bar-at-a-time.json | `quiz[1].widget.wrong[0].value` | 19 | correct | script check l1.q1: pct_change(20) has 20 NaN |
| l1-one-bar-at-a-time.json | `quiz[1].widget.wrong[1].value` | 21 | correct | script check l1.q1: pct_change(20) has 20 NaN |
| l1-one-bar-at-a-time.json | `quiz[1].feedback.correct` | Bars 0 to 19 have no bar 20 days earlier. | correct | script check l1.q1: pct_change(20) has 20 NaN |
| l1-one-bar-at-a-time.json | `quiz[1].feedback.generic` | Not quite right. Bar $t$ needs bar $t - 20$. | correct | script check l1.q1: pct_change(20) has 20 NaN |
| l1-one-bar-at-a-time.json | `quiz[1].feedback.byKey.nineteen` | Bar 19 would need bar −1. It has no signal either. | correct | script check l1.q1: pct_change(20) has 20 NaN |
| l1-one-bar-at-a-time.json | `quiz[1].feedback.byKey.twentyone` | Bar 20 can use bar 0, so its return exists. | correct | script check l1.q1: pct_change(20) has 20 NaN |
| l1-one-bar-at-a-time.json | `quiz[1].explain.text` | `pct_change(20)` is NaN for bars 0 to 19 and defined from bar 20. Those 20 NaNs become ... | correct | script check l1.q1: pct_change(20) has 20 NaN |
| l1-one-bar-at-a-time.json | `quiz[2].prose` | Four ways to compute a column from `close` in pandas. | correct | script check l1.q2.centre10: window t-5..t+4 |
| l1-one-bar-at-a-time.json | `quiz[2].question` | Which one uses a close after bar $t$ in its value at bar $t$? | correct | script check l1.q2.centre10: window t-5..t+4 |
| l1-one-bar-at-a-time.json | `quiz[2].widget.options[0].text` | `close.rolling(10, center=True).mean()` | correct | script check l1.q2.centre10: window t-5..t+4 |
| l1-one-bar-at-a-time.json | `quiz[2].widget.options[1].text` | `close.rolling(10).mean()` | correct | script check l1.q2.centre10: window t-5..t+4 |
| l1-one-bar-at-a-time.json | `quiz[2].widget.options[1].why` | A plain rolling window ends at bar $t$: it averages bars $t - 9$ to $t$. | correct | script check l1.q2.centre10: window t-5..t+4 |
| l1-one-bar-at-a-time.json | `quiz[2].widget.options[2].text` | `close.shift(1)` | correct | script check l1.q2.centre10: window t-5..t+4 |
| l1-one-bar-at-a-time.json | `quiz[2].widget.options[2].why` | `shift(1)` moves yesterday's close down to today. It looks back, not ahead; `shift(-1)`... | correct | script check l1.q2.centre10: window t-5..t+4 |
| l1-one-bar-at-a-time.json | `quiz[2].widget.options[3].text` | `close.expanding().mean()` | correct | script check l1.q2.centre10: window t-5..t+4 |
| l1-one-bar-at-a-time.json | `quiz[2].widget.options[3].why` | An expanding mean averages bars 0 to $t$, everything so far and nothing after. | correct | script check l1.q2.centre10: window t-5..t+4 |
| l1-one-bar-at-a-time.json | `quiz[2].feedback.correct` | The centred window reaches four bars ahead. | correct | script check l1.q2.centre10: window t-5..t+4 |
| l1-one-bar-at-a-time.json | `quiz[2].feedback.generic` | Not quite right. Look for a window that does not end at bar $t$. | correct | script check l1.q2.centre10: window t-5..t+4 |
| l1-one-bar-at-a-time.json | `quiz[2].explain.text` | With `center=True` a 10-bar window at bar $t$ covers bars $t - 5$ to $t + 4$ in pandas.... | correct | script check l1.q2.centre10: window t-5..t+4 |
| l1-one-bar-at-a-time.json | `quiz[3].prose` | On `make_bars()`, your `vector_targets(close, 3)` and `run_loop` with the matching rule... | correct | script check l1.q3.337: 337 of 1,260 bars disagree under shift(-1) |
| l1-one-bar-at-a-time.json | `quiz[3].question` | What is the most likely cause? | correct | script check l1.q3.337: 337 of 1,260 bars disagree under shift(-1) |
| l1-one-bar-at-a-time.json | `quiz[3].widget.options[0].text` | The vectorised line reads a bar the loop never hands over, such as a `shift(-1)` | correct | script check l1.q3.337: 337 of 1,260 bars disagree under shift(-1) |
| l1-one-bar-at-a-time.json | `quiz[3].widget.options[1].text` | Floating-point rounding in `pct_change` | correct | script check l1.q3.337: 337 of 1,260 bars disagree under shift(-1) |
| l1-one-bar-at-a-time.json | `quiz[3].widget.options[1].why` | Both compute the same division. Rounding cannot flip the sign of hundreds of returns. | correct | script check l1.q3.337: 337 of 1,260 bars disagree under shift(-1) |
| l1-one-bar-at-a-time.json | `quiz[3].widget.options[2].text` | The first three bars are NaN | correct | script check l1.q3.337: 337 of 1,260 bars disagree under shift(-1) |
| l1-one-bar-at-a-time.json | `quiz[3].widget.options[2].why` | That explains at most three bars, not 337. | correct | script check l1.q3.337: 337 of 1,260 bars disagree under shift(-1) |
| l1-one-bar-at-a-time.json | `quiz[3].widget.options[3].text` | The loop ran out of time | correct | script check l1.q3.337: 337 of 1,260 bars disagree under shift(-1) |
| l1-one-bar-at-a-time.json | `quiz[3].widget.options[3].why` | A slow loop is still a correct loop. It returns the same targets, just later. | correct | script check l1.q3.337: 337 of 1,260 bars disagree under shift(-1) |
| l1-one-bar-at-a-time.json | `quiz[3].feedback.correct` | Hundreds of disagreements mean a timing bug. | correct | script check l1.q3.337: 337 of 1,260 bars disagree under shift(-1) |
| l1-one-bar-at-a-time.json | `quiz[3].feedback.generic` | Not quite right. Think about what could change hundreds of targets at once. | correct | script check l1.q3.337: 337 of 1,260 bars disagree under shift(-1) |
| l1-one-bar-at-a-time.json | `quiz[3].explain.text` | The two should agree on every bar. A shift of one bar changes the target wherever the s... | correct | script check l1.q3.337: 337 of 1,260 bars disagree under shift(-1) |
| l2-data-layer.json | `objectives[0]` | Build a data layer that caches prices to disk. | correct | caching design: key = every input that changes the answer; derivation |
| l2-data-layer.json | `objectives[1]` | Validate bars before the engine uses them. | correct | caching design: key = every input that changes the answer; derivation |
| l2-data-layer.json | `screens[0].prose` | A research notebook starts by downloading five years of one share. Today it was re-run ... | correct | count of distinct requests: 1 |
| l2-data-layer.json | `screens[0].question` | How many of those 40 downloads did the research need? | correct | count of distinct requests: 1 |
| l2-data-layer.json | `screens[0].widget.answer` | 1 | correct | count of distinct requests: 1 |
| l2-data-layer.json | `screens[0].widget.accept` | 1: the data did not change between runs. | correct | count of distinct requests: 1 |
| l2-data-layer.json | `screens[0].widget.wrong[0].value` | 40 | correct | count of distinct requests: 1 |
| l2-data-layer.json | `screens[0].widget.wrong[1].value` | 0 | correct | count of distinct requests: 1 |
| l2-data-layer.json | `screens[0].hints[0].text` | Did 2019 to 2023 change between 09:02 and 15:47? | correct | count of distinct requests: 1 |
| l2-data-layer.json | `screens[0].hints[1].text` | Every line asks for the same ticker and the same dates. | correct | count of distinct requests: 1 |
| l2-data-layer.json | `screens[0].hints[2].text` | One download, saved, answers all 40 runs. | correct | count of distinct requests: 1 |
| l2-data-layer.json | `screens[0].feedback.correct` | One download; the other 39 fetched the same bytes again. | correct | count of distinct requests: 1 |
| l2-data-layer.json | `screens[0].feedback.generic` | Not quite right. Count the different requests, not the lines. | correct | count of distinct requests: 1 |
| l2-data-layer.json | `screens[0].feedback.byKey.all` | Every run asked for the same ticker and dates. Past prices do not change between runs, ... | correct | count of distinct requests: 1 |
| l2-data-layer.json | `screens[0].feedback.byKey.none` | The first run has to get the data from somewhere: one download. | correct | count of distinct requests: 1 |
| l2-data-layer.json | `screens[0].explain.text` | Past bars do not change, so one download could have served every run. Fetch once, write... | correct | count of distinct requests: 1 |
| l2-data-layer.json | `screens[1].prose` | The same research script, now with a cache, run three times. The second run also adds a... | correct | log read: lines 2 and 6 hit the network |
| l2-data-layer.json | `screens[1].question` | Tap every line that went to the network. | correct | log read: lines 2 and 6 hit the network |
| l2-data-layer.json | `screens[1].widget.answer` | ["l2", "l6"] | correct | log read: lines 2 and 6 hit the network |
| l2-data-layer.json | `screens[1].hints[0].text` | Writing and reading a file happen on your own disk. | correct | log read: lines 2 and 6 hit the network |
| l2-data-layer.json | `screens[1].hints[1].text` | Look for the word `network`. | correct | log read: lines 2 and 6 hit the network |
| l2-data-layer.json | `screens[1].hints[2].text` | Lines 2 and 6: the first AAPL and the first MSFT. | correct | log read: lines 2 and 6 hit the network |
| l2-data-layer.json | `screens[1].feedback.correct` | Two downloads in three runs: one per share. | correct | log read: lines 2 and 6 hit the network |
| l2-data-layer.json | `screens[1].feedback.generic` | Not quite right. Mark only the lines that downloaded. | correct | log read: lines 2 and 6 hit the network |
| l2-data-layer.json | `screens[1].feedback.byKey.l3` | Writing `cache/AAPL.csv` is a local file write, not a download. | correct | log read: lines 2 and 6 hit the network |
| l2-data-layer.json | `screens[1].feedback.byKey.l5` | A cache hit reads the file in a hundredth of a second. No network. | correct | log read: lines 2 and 6 hit the network |
| l2-data-layer.json | `screens[1].feedback.byKey.l9` | A cache hit reads the file in a hundredth of a second. No network. | correct | log read: lines 2 and 6 hit the network |
| l2-data-layer.json | `screens[1].explain.text` | Each share is downloaded once, then read from disk on every later run. Adding MSFT cost... | correct | log read: lines 2 and 6 hit the network |
| l2-data-layer.json | `screens[2].prose` | `fetch(ticker)` returns a DataFrame of bars with dates as the index. Save it as CSV, wh... | correct | page grader exit 0; script check mut.l2.s2.t1/t4/t6: no cache check, no parse_dates, empty written first fail tests 1, 4, 6 |
| l2-data-layer.json | `screens[2].question` | Complete `cached_fetch(ticker, fetch, cache_dir="cache")`. | correct | page grader exit 0; script check mut.l2.s2.t1/t4/t6: no cache check, no parse_dates, empty written first fail tests 1, 4, 6 |
| l2-data-layer.json | `screens[2].widget.solution` | model solution passes every hidden test; the starter fails | correct | page grader exit 0; script check mut.l2.s2.t1/t4/t6: no cache check, no parse_dates, empty written first fail tests 1, 4, 6 |
| l2-data-layer.json | `screens[2].widget.how` | Check runs 9 hidden tests with `counting_fetch(calls)`, which is already defined: a fak... | correct | page grader exit 0; script check mut.l2.s2.t1/t4/t6: no cache check, no parse_dates, empty written first fail tests 1, 4, 6 |
| l2-data-layer.json | `screens[2].hints[0].text` | `os.path.exists(path)` says whether the file is there. | correct | page grader exit 0; script check mut.l2.s2.t1/t4/t6: no cache check, no parse_dates, empty written first fail tests 1, 4, 6 |
| l2-data-layer.json | `screens[2].hints[1].text` | Read with `pd.read_csv(path, index_col=0, parse_dates=True)`; write with `df.to_csv(pat... | correct | page grader exit 0; script check mut.l2.s2.t1/t4/t6: no cache check, no parse_dates, empty written first fail tests 1, 4, 6 |
| l2-data-layer.json | `screens[2].hints[2].text` | After `df = fetch(ticker)`, add `if df.empty: return df` before writing. | correct | page grader exit 0; script check mut.l2.s2.t1/t4/t6: no cache check, no parse_dates, empty written first fail tests 1, 4, 6 |
| l2-data-layer.json | `screens[2].feedback.correct` | One download per ticker, the same frame back, and no empty files. | correct | page grader exit 0; script check mut.l2.s2.t1/t4/t6: no cache check, no parse_dates, empty written first fail tests 1, 4, 6 |
| l2-data-layer.json | `screens[2].feedback.generic` | Some tests failed. Return the file when it exists; otherwise fetch, and write only a fr... | correct | page grader exit 0; script check mut.l2.s2.t1/t4/t6: no cache check, no parse_dates, empty written first fail tests 1, 4, 6 |
| l2-data-layer.json | `screens[2].feedback.byKey.test-1` | Your function downloaded twice. Check for the file first and return it without calling ... | correct | page grader exit 0; script check mut.l2.s2.t1/t4/t6: no cache check, no parse_dates, empty written first fail tests 1, 4, 6 |
| l2-data-layer.json | `screens[2].feedback.byKey.test-4` | The index came back as text. Pass `index_col=0, parse_dates=True` so the dates are date... | correct | page grader exit 0; script check mut.l2.s2.t1/t4/t6: no cache check, no parse_dates, empty written first fail tests 1, 4, 6 |
| l2-data-layer.json | `screens[2].feedback.byKey.test-6` | An empty frame was written. Next time the cache would serve that empty file instead of ... | correct | page grader exit 0; script check mut.l2.s2.t1/t4/t6: no cache check, no parse_dates, empty written first fail tests 1, 4, 6 |
| l2-data-layer.json | `screens[2].explain.text` | The empty-frame line is the edge case that matters. Without it one failed download is c... | correct | page grader exit 0; script check mut.l2.s2.t1/t4/t6: no cache check, no parse_dates, empty written first fail tests 1, 4, 6 |
| l2-data-layer.json | `screens[3].prose` | The engine is ready for its first commit. The data vendor's API key sits in `.env`, whi... | correct | git l12 (keeping data and secrets out): pointer checked |
| l2-data-layer.json | `screens[3].question` | Tap the lines git should never track. | correct | git l12 (keeping data and secrets out): pointer checked |
| l2-data-layer.json | `screens[3].widget.answer` | ["l2", "l3"] | correct | git l12 (keeping data and secrets out): pointer checked |
| l2-data-layer.json | `screens[3].hints[0].text` | One holds a secret; one can be rebuilt from the network. | correct | git l12 (keeping data and secrets out): pointer checked |
| l2-data-layer.json | `screens[3].hints[1].text` | `.env` holds the key; `cache/` holds downloaded files. | correct | git l12 (keeping data and secrets out): pointer checked |
| l2-data-layer.json | `screens[3].hints[2].text` | Both go in `.gitignore`: `.env` and `cache/`. | correct | git l12 (keeping data and secrets out): pointer checked |
| l2-data-layer.json | `screens[3].feedback.correct` | `.env` and `cache/` go in `.gitignore`. | correct | git l12 (keeping data and secrets out): pointer checked |
| l2-data-layer.json | `screens[3].feedback.generic` | Not quite right. Keep out what is secret or can be rebuilt. | correct | git l12 (keeping data and secrets out): pointer checked |
| l2-data-layer.json | `screens[3].feedback.byKey.l4` | `engine.py` is the code. It is exactly what the repository is for. | correct | git l12 (keeping data and secrets out): pointer checked |
| l2-data-layer.json | `screens[3].feedback.byKey.l5` | Tests belong in the repository: they are how a reader knows the engine works. | correct | git l12 (keeping data and secrets out): pointer checked |
| l2-data-layer.json | `screens[3].feedback.byKey.l6` | The README is the first thing a reader opens. Commit it. | correct | git l12 (keeping data and secrets out): pointer checked |
| l2-data-layer.json | `screens[3].explain.text` | The cache is rebuilt by the first run, and vendor data is often not yours to publish, s... | correct | git l12 (keeping data and secrets out): pointer checked |
| l2-data-layer.json | `screens[4].prose` | Before anything uses a frame, check it: dates rising and unique, no missing closes, the... | correct | script check l2.s4.rows, l2.s4.r7, r8, r9: OHLC consistency of each row |
| l2-data-layer.json | `screens[4].question` | Tap every row that breaks a check. | correct | script check l2.s4.rows, l2.s4.r7, r8, r9: OHLC consistency of each row |
| l2-data-layer.json | `screens[4].widget.answer` | ["r3", "r5", "r7", "r9", "r10"] | correct | script check l2.s4.rows, l2.s4.r7, r8, r9: OHLC consistency of each row |
| l2-data-layer.json | `screens[4].widget.wrong[0].set` | ["r2", "r5", "r7", "r9", "r10"] | correct | script check l2.s4.rows, l2.s4.r7, r8, r9: OHLC consistency of each row |
| l2-data-layer.json | `screens[4].hints[0].text` | Check each row for one rule at a time: date, close, high, low, volume. | correct | script check l2.s4.rows, l2.s4.r7, r8, r9: OHLC consistency of each row |
| l2-data-layer.json | `screens[4].hints[1].text` | Row 7's high is below its open; row 9's low is above its open. | correct | script check l2.s4.rows, l2.s4.r7, r8, r9: OHLC consistency of each row |
| l2-data-layer.json | `screens[4].hints[2].text` | Rows 3 (a repeated date), 5 (no close), 7, 9 and 10 (negative volume). | correct | script check l2.s4.rows, l2.s4.r7, r8, r9: OHLC consistency of each row |
| l2-data-layer.json | `screens[4].feedback.correct` | Five rows: a repeated date, a missing close, a high below the body, a low above it, and... | correct | script check l2.s4.rows, l2.s4.r7, r8, r9: OHLC consistency of each row |
| l2-data-layer.json | `screens[4].feedback.generic` | Not quite right. Test every row against each of the five checks. | correct | script check l2.s4.rows, l2.s4.r7, r8, r9: OHLC consistency of each row |
| l2-data-layer.json | `screens[4].feedback.byKey.first-dup` | Row 2 is the first 4 January and is fine on its own. The repeat in row 3 is the problem. | correct | script check l2.s4.rows, l2.s4.r7, r8, r9: OHLC consistency of each row |
| l2-data-layer.json | `screens[4].feedback.byKey.r4` | Row 4 skips 7 January, but one missing business day is not a gap worth stopping for. | correct | script check l2.s4.rows, l2.s4.r7, r8, r9: OHLC consistency of each row |
| l2-data-layer.json | `screens[4].feedback.byKey.r8` | Row 8's high, 99.47, is above both its open and its close. It passes. | correct | script check l2.s4.rows, l2.s4.r7, r8, r9: OHLC consistency of each row |
| l2-data-layer.json | `screens[4].explain.text` | Row 7's high of 97.70 is below its open of 97.75, which no real trade can produce. Row ... | correct | script check l2.s4.rows, l2.s4.r7, r8, r9: OHLC consistency of each row |
| l2-data-layer.json | `screens[5].prose` | Return a sorted list of problem codes: `"dates-not-rising"`, `"duplicate-date"`, `"nan-... | correct | page grader exit 0; mutants first fail tests 9, 12, 13; script check l2.s5.t9: busday_count is 8 |
| l2-data-layer.json | `screens[5].question` | Complete `validate_bars(df)`. | correct | page grader exit 0; mutants first fail tests 9, 12, 13; script check l2.s5.t9: busday_count is 8 |
| l2-data-layer.json | `screens[5].widget.solution` | model solution passes every hidden test; the starter fails | correct | page grader exit 0; mutants first fail tests 9, 12, 13; script check l2.s5.t9: busday_count is 8 |
| l2-data-layer.json | `screens[5].widget.how` | Check runs 13 hidden tests: clean `make_bars(30)`, `make_bars()` and a single bar, then... | correct | page grader exit 0; mutants first fail tests 9, 12, 13; script check l2.s5.t9: busday_count is 8 |
| l2-data-layer.json | `screens[5].hints[0].text` | Each check is a boolean Series followed by `.any()`. | correct | page grader exit 0; mutants first fail tests 9, 12, 13; script check l2.s5.t9: busday_count is 8 |
| l2-data-layer.json | `screens[5].hints[1].text` | `idx.duplicated().any()`, `df["close"].isna().any()`, and `top = df[["open", "close"]].... | correct | page grader exit 0; mutants first fail tests 9, 12, 13; script check l2.s5.t9: busday_count is 8 |
| l2-data-layer.json | `screens[5].hints[2].text` | For the gap: `(np.busday_count(days[:-1], days[1:]) > 5).any()`. | correct | page grader exit 0; mutants first fail tests 9, 12, 13; script check l2.s5.t9: busday_count is 8 |
| l2-data-layer.json | `screens[5].feedback.correct` | Every planted problem is caught, and clean bars pass. | correct | page grader exit 0; mutants first fail tests 9, 12, 13; script check l2.s5.t9: busday_count is 8 |
| l2-data-layer.json | `screens[5].feedback.generic` | Some tests failed. Check each code on its own planted frame, and return `sorted(problem... | correct | page grader exit 0; mutants first fail tests 9, 12, 13; script check l2.s5.t9: busday_count is 8 |
| l2-data-layer.json | `screens[5].feedback.byKey.test-9` | The gap was missed. Seven business days are missing between two rows, so `busday_count`... | correct | page grader exit 0; mutants first fail tests 9, 12, 13; script check l2.s5.t9: busday_count is 8 |
| l2-data-layer.json | `screens[5].feedback.byKey.test-12` | An open above the high was missed. Compare the high with the larger of open and close, ... | correct | page grader exit 0; mutants first fail tests 9, 12, 13; script check l2.s5.t9: busday_count is 8 |
| l2-data-layer.json | `screens[5].feedback.byKey.test-13` | An open below the low was missed. Compare the low with the smaller of open and close, n... | correct | page grader exit 0; mutants first fail tests 9, 12, 13; script check l2.s5.t9: busday_count is 8 |
| l2-data-layer.json | `screens[5].explain.text` | Each code is a question a bad download can answer yes to. A function that returns codes... | correct | page grader exit 0; mutants first fail tests 9, 12, 13; script check l2.s5.t9: busday_count is 8 |
| l2-data-layer.json | `screens[6].prose` | Last month you cached AAPL for 2019 to 2021 with your `cached_fetch`. Today you ask for... | correct | script check l2.s6.783: 783 business days 2019-01-02..2021-12-31 |
| l2-data-layer.json | `screens[6].question` | Why does the backtest stop at the end of 2021? | correct | script check l2.s6.783: 783 business days 2019-01-02..2021-12-31 |
| l2-data-layer.json | `screens[6].widget.options[0].text` | The file is keyed by ticker only, so last month's 2019 to 2021 file answers | correct | script check l2.s6.783: 783 business days 2019-01-02..2021-12-31 |
| l2-data-layer.json | `screens[6].widget.options[1].text` | The vendor has no AAPL data after the end of 2021 | correct | script check l2.s6.783: 783 business days 2019-01-02..2021-12-31 |
| l2-data-layer.json | `screens[6].widget.options[1].why` | You blamed the vendor, but the log shows no download at all: the cache answered before ... | correct | script check l2.s6.783: 783 business days 2019-01-02..2021-12-31 |
| l2-data-layer.json | `screens[6].widget.options[2].text` | Rows with a missing close were dropped on reading | correct | script check l2.s6.783: 783 business days 2019-01-02..2021-12-31 |
| l2-data-layer.json | `screens[6].widget.options[2].why` | Dropping a few bad rows cannot remove two whole years. The file simply ends in 2021. | correct | script check l2.s6.783: 783 business days 2019-01-02..2021-12-31 |
| l2-data-layer.json | `screens[6].widget.options[3].text` | Reading the CSV back lost the later rows | correct | script check l2.s6.783: 783 business days 2019-01-02..2021-12-31 |
| l2-data-layer.json | `screens[6].widget.options[3].why` | A CSV gives back what was written. The file was written last month, with last month's r... | correct | script check l2.s6.783: 783 business days 2019-01-02..2021-12-31 |
| l2-data-layer.json | `screens[6].hints[0].text` | Look at the second line: what did the run read? | correct | script check l2.s6.783: 783 business days 2019-01-02..2021-12-31 |
| l2-data-layer.json | `screens[6].hints[1].text` | The file name holds `AAPL` and nothing about dates. | correct | script check l2.s6.783: 783 business days 2019-01-02..2021-12-31 |
| l2-data-layer.json | `screens[6].hints[2].text` | Any AAPL request finds `cache/AAPL.csv`, whatever dates it asked for. | correct | script check l2.s6.783: 783 business days 2019-01-02..2021-12-31 |
| l2-data-layer.json | `screens[6].feedback.correct` | The key ignored the dates, so a stale file answered a new question. | correct | script check l2.s6.783: 783 business days 2019-01-02..2021-12-31 |
| l2-data-layer.json | `screens[6].feedback.generic` | Not quite right. Ask what the file name says about the request. | correct | script check l2.s6.783: 783 business days 2019-01-02..2021-12-31 |
| l2-data-layer.json | `screens[6].feedback.byKey.vendor` | Nothing was downloaded: the cache hit came first. The vendor was never asked about 2022... | correct | script check l2.s6.783: 783 business days 2019-01-02..2021-12-31 |
| l2-data-layer.json | `screens[6].explain.text` | A cache key must hold everything that changes the answer. Keyed by ticker alone, the fi... | correct | script check l2.s6.783: 783 business days 2019-01-02..2021-12-31 |
| l2-data-layer.json | `screens[7].prose` | The rule behind every cache you wrote: same key, same data. So the key must name every ... | correct | derivation: a key that changes every run never hits |
| l2-data-layer.json | `screens[7].question` | A colleague proposes adding the download time to the file name, "to be safe". What happ... | correct | derivation: a key that changes every run never hits |
| l2-data-layer.json | `screens[7].widget.options[0].text` | No later run ever finds its file, so every run downloads again | correct | derivation: a key that changes every run never hits |
| l2-data-layer.json | `screens[7].widget.options[1].text` | The cache becomes safer and just as fast | correct | derivation: a key that changes every run never hits |
| l2-data-layer.json | `screens[7].widget.options[1].why` | You treated more in the key as always safer. A key that changes every run never matches... | correct | derivation: a key that changes every run never hits |
| l2-data-layer.json | `screens[7].widget.options[2].text` | Stale files are served more often | correct | derivation: a key that changes every run never hits |
| l2-data-layer.json | `screens[7].widget.options[2].why` | The opposite: no file is ever reused, stale or not. | correct | derivation: a key that changes every run never hits |
| l2-data-layer.json | `screens[7].feedback.correct` | Too little in the key serves stale data; too much never hits. | correct | derivation: a key that changes every run never hits |
| l2-data-layer.json | `screens[7].feedback.generic` | Not quite right. Think about whether a later run can ever produce the same name. | correct | derivation: a key that changes every run never hits |
| l2-data-layer.json | `screens[7].explain.text` | The key should change exactly when the answer would. Ticker and dates change the bars; ... | correct | derivation: a key that changes every run never hits |
| l2-data-layer.json | `screens[8].prose` | Extend `cached_fetch` with optional `start` and `end`. When either is given, they go in... | correct | page grader exit 0; mutants first fail tests 1, 7, 9; script check l2.s8.end |
| l2-data-layer.json | `screens[8].question` | Complete the dated `cached_fetch`. | correct | page grader exit 0; mutants first fail tests 1, 7, 9; script check l2.s8.end |
| l2-data-layer.json | `screens[8].widget.solution` | model solution passes every hidden test; the starter fails | correct | page grader exit 0; mutants first fail tests 1, 7, 9; script check l2.s8.end |
| l2-data-layer.json | `screens[8].widget.how` | Check runs 9 hidden tests with two fakes that are already defined: `ranged_fetch(calls)... | correct | page grader exit 0; mutants first fail tests 1, 7, 9; script check l2.s8.end |
| l2-data-layer.json | `screens[8].hints[0].text` | Two lines change: the name and the call. | correct | page grader exit 0; mutants first fail tests 1, 7, 9; script check l2.s8.end |
| l2-data-layer.json | `screens[8].hints[1].text` | `name = f"{ticker}_{start}_{end}.csv" if dated else f"{ticker}.csv"`. | correct | page grader exit 0; mutants first fail tests 1, 7, 9; script check l2.s8.end |
| l2-data-layer.json | `screens[8].hints[2].text` | `df = fetch(ticker, start, end) if dated else fetch(ticker)`. | correct | page grader exit 0; mutants first fail tests 1, 7, 9; script check l2.s8.end |
| l2-data-layer.json | `screens[8].feedback.correct` | Two ranges, two files, and the 2023 request ends in 2023. | correct | page grader exit 0; mutants first fail tests 1, 7, 9; script check l2.s8.end |
| l2-data-layer.json | `screens[8].feedback.generic` | Some tests failed. Build the name from ticker, start and end when dated, and pass the d... | correct | page grader exit 0; mutants first fail tests 1, 7, 9; script check l2.s8.end |
| l2-data-layer.json | `screens[8].feedback.byKey.test-1` | Both requests wrote the same file: the dates are not in the file name yet. | correct | page grader exit 0; mutants first fail tests 1, 7, 9; script check l2.s8.end |
| l2-data-layer.json | `screens[8].feedback.byKey.test-7` | Undated calls must still write `AAPL.csv`, so code from earlier screens keeps working. | correct | page grader exit 0; mutants first fail tests 1, 7, 9; script check l2.s8.end |
| l2-data-layer.json | `screens[8].feedback.byKey.test-9` | The 2019 to 2021 request came back ending in 2023. Pass `start` and `end` on to `fetch`. | correct | page grader exit 0; mutants first fail tests 1, 7, 9; script check l2.s8.end |
| l2-data-layer.json | `screens[8].explain.text` | The 2021 file and the 2023 file now sit side by side, and each request finds its own. T... | correct | page grader exit 0; mutants first fail tests 1, 7, 9; script check l2.s8.end |
| l2-data-layer.json | `screens[9].prose` | In level 4 the seeded bars are replaced by real ones with this same function, through `... | correct | yfinance changelog: auto_adjust default changed to True (0.2.51, 2025); adjusted and raw closes differ by a factor |
| l2-data-layer.json | `screens[9].question` | What is the likeliest cause? | correct | yfinance changelog: auto_adjust default changed to True (0.2.51, 2025); adjusted and raw closes differ by a factor |
| l2-data-layer.json | `screens[9].widget.options[0].text` | One cache was filled by a yfinance version that adjusted prices for dividends and split... | correct | yfinance changelog: auto_adjust default changed to True (0.2.51, 2025); adjusted and raw closes differ by a factor |
| l2-data-layer.json | `screens[9].widget.options[1].text` | The exchange revised its 2019 prices | correct | yfinance changelog: auto_adjust default changed to True (0.2.51, 2025); adjusted and raw closes differ by a factor |
| l2-data-layer.json | `screens[9].widget.options[1].why` | Exchanges do not rewrite five-year-old trades. A few per cent across a whole year point... | correct | yfinance changelog: auto_adjust default changed to True (0.2.51, 2025); adjusted and raw closes differ by a factor |
| l2-data-layer.json | `screens[9].widget.options[2].text` | CSV rounding | correct | yfinance changelog: auto_adjust default changed to True (0.2.51, 2025); adjusted and raw closes differ by a factor |
| l2-data-layer.json | `screens[9].widget.options[2].why` | A CSV keeps every digit pandas writes. Rounding cannot move prices by per cents. | correct | yfinance changelog: auto_adjust default changed to True (0.2.51, 2025); adjusted and raw closes differ by a factor |
| l2-data-layer.json | `screens[9].widget.options[3].text` | A time-zone shift in the dates | correct | yfinance changelog: auto_adjust default changed to True (0.2.51, 2025); adjusted and raw closes differ by a factor |
| l2-data-layer.json | `screens[9].widget.options[3].why` | A time-zone slip moves a bar by a day, not every close by the same few per cent. | correct | yfinance changelog: auto_adjust default changed to True (0.2.51, 2025); adjusted and raw closes differ by a factor |
| l2-data-layer.json | `screens[9].hints[0].text` | Prices that differ by a smooth few per cent look scaled, not wrong. | correct | yfinance changelog: auto_adjust default changed to True (0.2.51, 2025); adjusted and raw closes differ by a factor |
| l2-data-layer.json | `screens[9].hints[1].text` | Dividends and splits rescale past prices when adjusted. | correct | yfinance changelog: auto_adjust default changed to True (0.2.51, 2025); adjusted and raw closes differ by a factor |
| l2-data-layer.json | `screens[9].hints[2].text` | `auto_adjust`'s default has changed between yfinance versions, so the two caches hold d... | correct | yfinance changelog: auto_adjust default changed to True (0.2.51, 2025); adjusted and raw closes differ by a factor |
| l2-data-layer.json | `screens[9].feedback.correct` | Set `auto_adjust` explicitly, and put it in the cache key. | correct | yfinance changelog: auto_adjust default changed to True (0.2.51, 2025); adjusted and raw closes differ by a factor |
| l2-data-layer.json | `screens[9].feedback.generic` | Not quite right. Think about what would rescale every old close at once. | correct | yfinance changelog: auto_adjust default changed to True (0.2.51, 2025); adjusted and raw closes differ by a factor |
| l2-data-layer.json | `screens[9].explain.text` | `auto_adjust`'s default has changed between yfinance versions, so the same call can ret... | correct | yfinance changelog: auto_adjust default changed to True (0.2.51, 2025); adjusted and raw closes differ by a factor |
| l2-data-layer.json | `summary.ideas[0]` | Fetch once, write to disk, read the file after that: one download per question, and no ... | correct | restates s2 to s8 |
| l2-data-layer.json | `summary.ideas[1]` | A cache key names every input that changes the data: ticker, start and end. Too little ... | correct | restates s2 to s8 |
| l2-data-layer.json | `summary.ideas[2]` | Validate a frame before anything uses it, and never cache an empty download. The cache ... | correct | restates s2 to s8 |
| l2-data-layer.json | `summary.formula.name` | Cache key | correct | restates s2 to s8 |
| l2-data-layer.json | `summary.formula.tex` | \text{key} = (\text{ticker}, \text{start}, \text{end}) | correct | restates s2 to s8 |
| l2-data-layer.json | `summary.formula.note` | Add any setting that changes the answer, such as `auto_adjust`. | correct | restates s2 to s8 |
| l2-data-layer.json | `summary.trap` | A cache keyed by ticker alone answers a 2019 to 2023 request with last month's 2019 to ... | correct | restates s2 to s8 |
| l2-data-layer.json | `quiz[0].prose` | A download fails and `fetch` returns an empty DataFrame. | correct | restates s2 |
| l2-data-layer.json | `quiz[0].question` | What should `cached_fetch` do with it? | correct | restates s2 |
| l2-data-layer.json | `quiz[0].widget.options[0].text` | Return it without writing a file, so the next run tries again | correct | restates s2 |
| l2-data-layer.json | `quiz[0].widget.options[1].text` | Write it like any other frame | correct | restates s2 |
| l2-data-layer.json | `quiz[0].widget.options[1].why` | Then every later run reads the empty file as a cache hit and never downloads again. | correct | restates s2 |
| l2-data-layer.json | `quiz[0].widget.options[2].text` | Delete the whole cache folder | correct | restates s2 |
| l2-data-layer.json | `quiz[0].widget.options[2].why` | The other files are good. One failed ticker says nothing about them. | correct | restates s2 |
| l2-data-layer.json | `quiz[0].feedback.correct` | A failure is never cached. | correct | restates s2 |
| l2-data-layer.json | `quiz[0].feedback.generic` | Not quite right. Think about the next run. | correct | restates s2 |
| l2-data-layer.json | `quiz[0].explain.text` | Caching the empty frame would turn one bad minute into a permanent hole in the data. Re... | correct | restates s2 |
| l2-data-layer.json | `quiz[1].prose` | A dated cache (ticker, start and end in the key) starts empty. Requests in order: AAPL ... | correct | three distinct (ticker, start, end) keys |
| l2-data-layer.json | `quiz[1].question` | How many downloads happen? | correct | three distinct (ticker, start, end) keys |
| l2-data-layer.json | `quiz[1].widget.answer` | 3 | correct | three distinct (ticker, start, end) keys |
| l2-data-layer.json | `quiz[1].widget.accept` | 3: one per different key. | correct | three distinct (ticker, start, end) keys |
| l2-data-layer.json | `quiz[1].widget.wrong[0].value` | 2 | correct | three distinct (ticker, start, end) keys |
| l2-data-layer.json | `quiz[1].widget.wrong[1].value` | 5 | correct | three distinct (ticker, start, end) keys |
| l2-data-layer.json | `quiz[1].feedback.correct` | Three different keys, three downloads. | correct | three distinct (ticker, start, end) keys |
| l2-data-layer.json | `quiz[1].feedback.generic` | Not quite right. Count the different (ticker, start, end) triples. | correct | three distinct (ticker, start, end) keys |
| l2-data-layer.json | `quiz[1].feedback.byKey.tickers` | You counted tickers. With dates in the key, the two AAPL ranges are different files. | correct | three distinct (ticker, start, end) keys |
| l2-data-layer.json | `quiz[1].feedback.byKey.all` | The last two requests repeat earlier keys, so they are cache hits. | correct | three distinct (ticker, start, end) keys |
| l2-data-layer.json | `quiz[1].explain.text` | The keys are AAPL 2019 to 2021, AAPL 2019 to 2023 and MSFT 2019 to 2023. The fourth and... | correct | three distinct (ticker, start, end) keys |
| l2-data-layer.json | `quiz[2].prose` | In a frame of daily bars, one row is dated Friday 6 March 2020 and the next Friday 20 M... | correct | script check l2.q2.busday: 10; Friday 6 March 2020 |
| l2-data-layer.json | `quiz[2].question` | Which code does `validate_bars` report? | correct | script check l2.q2.busday: 10; Friday 6 March 2020 |
| l2-data-layer.json | `quiz[2].widget.options[0].text` | `"gap"` | correct | script check l2.q2.busday: 10; Friday 6 March 2020 |
| l2-data-layer.json | `quiz[2].widget.options[1].text` | `"duplicate-date"` | correct | script check l2.q2.busday: 10; Friday 6 March 2020 |
| l2-data-layer.json | `quiz[2].widget.options[1].why` | The two dates are different. A duplicate is the same date twice. | correct | script check l2.q2.busday: 10; Friday 6 March 2020 |
| l2-data-layer.json | `quiz[2].widget.options[2].text` | `"dates-not-rising"` | correct | script check l2.q2.busday: 10; Friday 6 March 2020 |
| l2-data-layer.json | `quiz[2].widget.options[2].why` | 20 March is after 6 March, so the dates still rise. | correct | script check l2.q2.busday: 10; Friday 6 March 2020 |
| l2-data-layer.json | `quiz[2].widget.options[3].text` | Nothing: weekends are allowed | correct | script check l2.q2.busday: 10; Friday 6 March 2020 |
| l2-data-layer.json | `quiz[2].widget.options[3].why` | Weekends are skipped, but this is two weeks: 10 business days. | correct | script check l2.q2.busday: 10; Friday 6 March 2020 |
| l2-data-layer.json | `quiz[2].feedback.correct` | 10 business days apart, more than 5. | correct | script check l2.q2.busday: 10; Friday 6 March 2020 |
| l2-data-layer.json | `quiz[2].feedback.generic` | Not quite right. Count the business days between the two dates. | correct | script check l2.q2.busday: 10; Friday 6 March 2020 |
| l2-data-layer.json | `quiz[2].explain.text` | `np.busday_count` from 6 March to 20 March is 10. Nine trading days are missing, so a b... | correct | script check l2.q2.busday: 10; Friday 6 March 2020 |
| l2-data-layer.json | `quiz[3].prose` | Your project folder holds `engine.py`, `tests/`, `README.md`, `RESULTS.md`, `cache/` an... | correct | restates s3 |
| l2-data-layer.json | `quiz[3].question` | What goes in `.gitignore`? | correct | restates s3 |
| l2-data-layer.json | `quiz[3].widget.options[0].text` | `cache/` and `.env` | correct | restates s3 |
| l2-data-layer.json | `quiz[3].widget.options[1].text` | Only `.env` | correct | restates s3 |
| l2-data-layer.json | `quiz[3].widget.options[1].why` | The key must stay out, but so should the cache: it is rebuilt by the first run and vend... | correct | restates s3 |
| l2-data-layer.json | `quiz[3].widget.options[2].text` | `cache/`, `.env` and `tests/` | correct | restates s3 |
| l2-data-layer.json | `quiz[3].widget.options[2].why` | Tests are part of the project. A reader wants to run them. | correct | restates s3 |
| l2-data-layer.json | `quiz[3].feedback.correct` | Secrets and rebuildable data stay out. | correct | restates s3 |
| l2-data-layer.json | `quiz[3].feedback.generic` | Not quite right. Keep out what is secret or can be rebuilt. | correct | restates s3 |
| l2-data-layer.json | `quiz[3].explain.text` | The repository holds code, tests, the README and the results note. The cache is rebuilt... | correct | restates s3 |
| l3-signal-to-position.json | `objectives[0]` | Separate signals, target positions and orders. | correct | signal, target, order layering: derivation order_t = target_t - holding |
| l3-signal-to-position.json | `objectives[1]` | Size targets in whole shares and turn them into orders. | correct | signal, target, order layering: derivation order_t = target_t - holding |
| l3-signal-to-position.json | `screens[0].prose` | Left: a signal over 20 days, from −1 (fully short) to +1 (fully long). Right: the holdi... | correct | script check l3.s0: 4,000 - 2,500 |
| l3-signal-to-position.json | `screens[0].question` | How many shares must the engine buy on day 9? | correct | script check l3.s0: 4,000 - 2,500 |
| l3-signal-to-position.json | `screens[0].widget.answer` | 1500 | correct | script check l3.s0: 4,000 - 2,500 |
| l3-signal-to-position.json | `screens[0].widget.accept` | 1,500: from 2,500 shares to 4,000. | correct | script check l3.s0: 4,000 - 2,500 |
| l3-signal-to-position.json | `screens[0].widget.wrong[0].value` | 4000 | correct | script check l3.s0: 4,000 - 2,500 |
| l3-signal-to-position.json | `screens[0].widget.wrong[1].value` | 0.4 | correct | script check l3.s0: 4,000 - 2,500 |
| l3-signal-to-position.json | `screens[0].hints[0].text` | On day 8 the engine already holds the day-8 position. | correct | script check l3.s0: 4,000 - 2,500 |
| l3-signal-to-position.json | `screens[0].hints[1].text` | Day 8: 0.25 × 10,000 = 2,500 shares. Day 9: 4,000. | correct | script check l3.s0: 4,000 - 2,500 |
| l3-signal-to-position.json | `screens[0].hints[2].text` | 4,000 − 2,500 = 1,500 shares. | correct | script check l3.s0: 4,000 - 2,500 |
| l3-signal-to-position.json | `screens[0].feedback.correct` | 1,500 shares: the gap between what we hold and what we want. | correct | script check l3.s0: 4,000 - 2,500 |
| l3-signal-to-position.json | `screens[0].feedback.generic` | Not quite right. Work out the holding on day 8 and on day 9, then subtract. | correct | script check l3.s0: 4,000 - 2,500 |
| l3-signal-to-position.json | `screens[0].feedback.byKey.target` | 4,000 is what we want to hold. We already own 2,500, so buying 4,000 more would leave u... | correct | script check l3.s0: 4,000 - 2,500 |
| l3-signal-to-position.json | `screens[0].feedback.byKey.signal` | 0.4 is the opinion, not a number of shares. Scale it by 10,000 first. | correct | script check l3.s0: 4,000 - 2,500 |
| l3-signal-to-position.json | `screens[0].explain.text` | You turned one number into three. The **signal** is an opinion, +0.4, and the **target ... | correct | script check l3.s0: 4,000 - 2,500 |
| l3-signal-to-position.json | `screens[1].prose` | The book still holds 2,500 shares. Move the signal and watch each layer follow. The tar... | correct | script check l3.s1: -5,000 - 2,500 |
| l3-signal-to-position.json | `screens[1].question` | Set the signal to −0.5. How many shares does the engine trade? Give a sale as a negativ... | correct | script check l3.s1: -5,000 - 2,500 |
| l3-signal-to-position.json | `screens[1].widget.answer` | -7500 | correct | script check l3.s1: -5,000 - 2,500 |
| l3-signal-to-position.json | `screens[1].widget.accept` | −7,500: from +2,500 to −5,000. | correct | script check l3.s1: -5,000 - 2,500 |
| l3-signal-to-position.json | `screens[1].widget.wrong[0].value` | -5000 | correct | script check l3.s1: -5,000 - 2,500 |
| l3-signal-to-position.json | `screens[1].widget.wrong[1].value` | 7500 | correct | script check l3.s1: -5,000 - 2,500 |
| l3-signal-to-position.json | `screens[1].hints[0].text` | Read the order row at a signal of −0.50. | correct | script check l3.s1: -5,000 - 2,500 |
| l3-signal-to-position.json | `screens[1].hints[1].text` | The target is −5,000; the book holds +2,500. | correct | script check l3.s1: -5,000 - 2,500 |
| l3-signal-to-position.json | `screens[1].hints[2].text` | −5,000 − 2,500 = −7,500: sell 7,500. | correct | script check l3.s1: -5,000 - 2,500 |
| l3-signal-to-position.json | `screens[1].feedback.correct` | Sell 7,500: close the 2,500 long and open a 5,000 short. | correct | script check l3.s1: -5,000 - 2,500 |
| l3-signal-to-position.json | `screens[1].feedback.generic` | Not quite right. The order is the target minus the holding. | correct | script check l3.s1: -5,000 - 2,500 |
| l3-signal-to-position.json | `screens[1].feedback.byKey.target` | −5,000 is the target. The book is long 2,500, so it must sell those first: 7,500 in all. | correct | script check l3.s1: -5,000 - 2,500 |
| l3-signal-to-position.json | `screens[1].feedback.byKey.sign` | Right size, wrong side. Going from long to short is a sale, so the order is negative. | correct | script check l3.s1: -5,000 - 2,500 |
| l3-signal-to-position.json | `screens[1].explain.text` | The order crosses zero in one trade: sell the 2,500 we hold and 5,000 more. A slider mo... | correct | script check l3.s1: -5,000 - 2,500 |
| l3-signal-to-position.json | `screens[2].prose` | Every backtest engine, and every live trading system, is one chain. The bars come in at... | correct | each layer needs the one before: derivation |
| l3-signal-to-position.json | `screens[2].question` | Put the six layers in the order data flows through them. | correct | each layer needs the one before: derivation |
| l3-signal-to-position.json | `screens[2].widget.lines[0].text` | Data: validated daily bars | correct | each layer needs the one before: derivation |
| l3-signal-to-position.json | `screens[2].widget.lines[1].text` | Signal: an opinion from −1 to +1 | correct | each layer needs the one before: derivation |
| l3-signal-to-position.json | `screens[2].widget.lines[2].text` | Target: shares we want to hold, after sizing and limits | correct | each layer needs the one before: derivation |
| l3-signal-to-position.json | `screens[2].widget.lines[3].text` | Order: target minus current holding | correct | each layer needs the one before: derivation |
| l3-signal-to-position.json | `screens[2].widget.lines[4].text` | Fill: the price and quantity actually traded | correct | each layer needs the one before: derivation |
| l3-signal-to-position.json | `screens[2].widget.lines[5].text` | Portfolio: cash, shares and equity | correct | each layer needs the one before: derivation |
| l3-signal-to-position.json | `screens[2].widget.answer` | ["data", "signal", "target", "order", "fill", "port"] | correct | each layer needs the one before: derivation |
| l3-signal-to-position.json | `screens[2].hints[0].text` | Each layer needs the one before it as input. | correct | each layer needs the one before: derivation |
| l3-signal-to-position.json | `screens[2].hints[1].text` | An order needs both a target and the current holding. | correct | each layer needs the one before: derivation |
| l3-signal-to-position.json | `screens[2].hints[2].text` | Data, signal, target, order, fill, portfolio. | correct | each layer needs the one before: derivation |
| l3-signal-to-position.json | `screens[2].feedback.correct` | Data, signal, target, order, fill, portfolio. | correct | each layer needs the one before: derivation |
| l3-signal-to-position.json | `screens[2].feedback.generic` | Not quite right. Ask what each layer needs to exist before it can run. | correct | each layer needs the one before: derivation |
| l3-signal-to-position.json | `screens[2].explain.text` | Each layer reads only the one before it. The signal never knows how many shares we hold... | correct | each layer needs the one before: derivation |
| l3-signal-to-position.json | `screens[3].prose` | First box after the data. In lesson 1 your `vector_targets` returned a sign and called ... | correct | page grader exit 0; mutant NaN left in first fails test 1 |
| l3-signal-to-position.json | `screens[3].question` | Complete `momentum_signal(close, lookback)`. | correct | page grader exit 0; mutant NaN left in first fails test 1 |
| l3-signal-to-position.json | `screens[3].widget.solution` | model solution passes every hidden test; the starter fails | correct | page grader exit 0; mutant NaN left in first fails test 1 |
| l3-signal-to-position.json | `screens[3].widget.how` | Check runs 6 hidden tests: a five-bar hand series at lookbacks 1 and 3, `make_bars(40)`... | correct | page grader exit 0; mutant NaN left in first fails test 1 |
| l3-signal-to-position.json | `screens[3].hints[0].text` | The same line as lesson 1's `vector_targets`. | correct | page grader exit 0; mutant NaN left in first fails test 1 |
| l3-signal-to-position.json | `screens[3].hints[1].text` | `close.pct_change(lookback)` is NaN for the first `lookback` bars. | correct | page grader exit 0; mutant NaN left in first fails test 1 |
| l3-signal-to-position.json | `screens[3].hints[2].text` | `return np.sign(close.pct_change(lookback)).fillna(0)`. | correct | page grader exit 0; mutant NaN left in first fails test 1 |
| l3-signal-to-position.json | `screens[3].feedback.correct` | The signal layer: sign only, dated like the bars. | correct | page grader exit 0; mutant NaN left in first fails test 1 |
| l3-signal-to-position.json | `screens[3].feedback.generic` | Some tests failed. Take the sign of `close.pct_change(lookback)` and fill the NaNs with 0. | correct | page grader exit 0; mutant NaN left in first fails test 1 |
| l3-signal-to-position.json | `screens[3].feedback.byKey.test-1` | Check the first bar. A bar with no history yet has no opinion, so its signal is 0, not ... | correct | page grader exit 0; mutant NaN left in first fails test 1 |
| l3-signal-to-position.json | `screens[3].explain.text` | Keeping the dates as the index matters for the next layers: a target or an order always... | correct | page grader exit 0; mutant NaN left in first fails test 1 |
| l3-signal-to-position.json | `screens[4].prose` | Seven days of targets for one share. The engine starts flat. Each day it trades only th... | correct | script check l3.s4: diff of the targets from flat |
| l3-signal-to-position.json | `screens[4].question` | Fill in each day's order. Give sales as negative numbers. | correct | script check l3.s4: diff of the targets from flat |
| l3-signal-to-position.json | `screens[4].widget.rows[0][2].answer` | 0 | correct | script check l3.s4: diff of the targets from flat |
| l3-signal-to-position.json | `screens[4].widget.rows[1][2].answer` | 4000 | correct | script check l3.s4: diff of the targets from flat |
| l3-signal-to-position.json | `screens[4].widget.rows[2][2].answer` | 0 | correct | script check l3.s4: diff of the targets from flat |
| l3-signal-to-position.json | `screens[4].widget.rows[3][2].answer` | 6000 | correct | script check l3.s4: diff of the targets from flat |
| l3-signal-to-position.json | `screens[4].widget.rows[4][2].answer` | -20000 | correct | script check l3.s4: diff of the targets from flat |
| l3-signal-to-position.json | `screens[4].widget.rows[5][2].answer` | 0 | correct | script check l3.s4: diff of the targets from flat |
| l3-signal-to-position.json | `screens[4].widget.rows[6][2].answer` | 10000 | correct | script check l3.s4: diff of the targets from flat |
| l3-signal-to-position.json | `screens[4].hints[0].text` | Order = today's target − yesterday's target. | correct | script check l3.s4: diff of the targets from flat |
| l3-signal-to-position.json | `screens[4].hints[1].text` | Day 4 goes from +10,000 to −10,000. | correct | script check l3.s4: diff of the targets from flat |
| l3-signal-to-position.json | `screens[4].hints[2].text` | 0, 4,000, 0, 6,000, −20,000, 0, 10,000. | correct | script check l3.s4: diff of the targets from flat |
| l3-signal-to-position.json | `screens[4].feedback.correct` | Unchanged targets trade nothing, and the flip trades twice the position. | correct | script check l3.s4: diff of the targets from flat |
| l3-signal-to-position.json | `screens[4].feedback.generic` | Not quite right. Subtract yesterday's target from today's, starting from 0. | correct | script check l3.s4: diff of the targets from flat |
| l3-signal-to-position.json | `screens[4].explain.text` | Day 4's flip from long 10,000 to short 10,000 is an order of 20,000 shares: twice the p... | correct | script check l3.s4: diff of the targets from flat |
| l3-signal-to-position.json | `screens[5].prose` | Now the sizing box. Turn signals into whole shares: signal times `max_units`, rounded. ... | correct | page grader exit 0; np.round(3.5) = 4 (half to even); script check mut.l3.s5.t1, t4.floor |
| l3-signal-to-position.json | `screens[5].question` | Complete `target_positions(signal, max_units)`. | correct | page grader exit 0; np.round(3.5) = 4 (half to even); script check mut.l3.s5.t1, t4.floor |
| l3-signal-to-position.json | `screens[5].widget.solution` | model solution passes every hidden test; the starter fails | correct | page grader exit 0; np.round(3.5) = 4 (half to even); script check mut.l3.s5.t1, t4.floor |
| l3-signal-to-position.json | `screens[5].widget.how` | Check runs 6 hidden tests on short signal lists: values inside ±1, beyond it, NaN, and ... | correct | page grader exit 0; np.round(3.5) = 4 (half to even); script check mut.l3.s5.t1, t4.floor |
| l3-signal-to-position.json | `screens[5].hints[0].text` | Three steps: fill NaN with 0, clip to −1 and 1, then scale and round. | correct | page grader exit 0; np.round(3.5) = 4 (half to even); script check mut.l3.s5.t1, t4.floor |
| l3-signal-to-position.json | `screens[5].hints[1].text` | `s.fillna(0).clip(-1, 1)`. | correct | page grader exit 0; np.round(3.5) = 4 (half to even); script check mut.l3.s5.t1, t4.floor |
| l3-signal-to-position.json | `screens[5].hints[2].text` | `return np.round(s.fillna(0).clip(-1, 1) * max_units).astype(int)`. | correct | page grader exit 0; np.round(3.5) = 4 (half to even); script check mut.l3.s5.t1, t4.floor |
| l3-signal-to-position.json | `screens[5].feedback.correct` | Whole shares, capped, and 0 before any signal. | correct | page grader exit 0; np.round(3.5) = 4 (half to even); script check mut.l3.s5.t1, t4.floor |
| l3-signal-to-position.json | `screens[5].feedback.generic` | Some tests failed. Fill NaN with 0, clip to ±1, multiply by `max_units`, round to whole... | correct | page grader exit 0; np.round(3.5) = 4 (half to even); script check mut.l3.s5.t1, t4.floor |
| l3-signal-to-position.json | `screens[5].feedback.byKey.test-1` | Check the NaN (it must become 0) and the 1.7 (it must stop at 10,000). | correct | page grader exit 0; np.round(3.5) = 4 (half to even); script check mut.l3.s5.t1, t4.floor |
| l3-signal-to-position.json | `screens[5].feedback.byKey.test-4` | 0.5 × 7 = 3.5 rounds to 4 here and 0.123 × 7 = 0.861 rounds to 1. Round, do not truncate. | wrong | FINDING 1: truncation (astype(int), np.trunc) first fails test 2; only np.floor reaches test 4 (script check mut.l3.s5.t4.astype, t4.trunc; page grader replay) |
| l3-signal-to-position.json | `screens[5].explain.text` | Capping at the target layer means no signal, however strong, can size past the limit. A... | correct | page grader exit 0; np.round(3.5) = 4 (half to even); script check mut.l3.s5.t1, t4.floor |
| l3-signal-to-position.json | `screens[6].prose` | Last box before the fill. An order is today's target minus yesterday's, and on day 0 it... | correct | page grader exit 0; mutants first fail tests 1 and 2; cumsum of orders is the target path |
| l3-signal-to-position.json | `screens[6].question` | Complete `orders_from_targets(targets)`. | correct | page grader exit 0; mutants first fail tests 1 and 2; cumsum of orders is the target path |
| l3-signal-to-position.json | `screens[6].widget.solution` | model solution passes every hidden test; the starter fails | correct | page grader exit 0; mutants first fail tests 1 and 2; cumsum of orders is the target path |
| l3-signal-to-position.json | `screens[6].widget.how` | Check runs 6 hidden tests: a flip, a single day, a run of unchanged targets, repeated f... | correct | page grader exit 0; mutants first fail tests 1 and 2; cumsum of orders is the target path |
| l3-signal-to-position.json | `screens[6].hints[0].text` | `Series.diff()` is today minus yesterday, with NaN on day 0. | correct | page grader exit 0; mutants first fail tests 1 and 2; cumsum of orders is the target path |
| l3-signal-to-position.json | `screens[6].hints[1].text` | Replace that NaN with the first target: `orders.iloc[0] = t.iloc[0]`. | correct | page grader exit 0; mutants first fail tests 1 and 2; cumsum of orders is the target path |
| l3-signal-to-position.json | `screens[6].hints[2].text` | `orders = t.diff()`, then `orders.iloc[0] = t.iloc[0]`, then return it. | correct | page grader exit 0; mutants first fail tests 1 and 2; cumsum of orders is the target path |
| l3-signal-to-position.json | `screens[6].feedback.correct` | Orders that add back up to the targets. | correct | page grader exit 0; mutants first fail tests 1 and 2; cumsum of orders is the target path |
| l3-signal-to-position.json | `screens[6].feedback.generic` | Some tests failed. Take `t.diff()` and set day 0's order to the first target. | correct | page grader exit 0; mutants first fail tests 1 and 2; cumsum of orders is the target path |
| l3-signal-to-position.json | `screens[6].feedback.byKey.test-1` | Your orders differ on the screen's example. Each is today's target minus yesterday's, s... | correct | page grader exit 0; mutants first fail tests 1 and 2; cumsum of orders is the target path |
| l3-signal-to-position.json | `screens[6].feedback.byKey.test-2` | A single target must be bought in full on day 0, from flat. | correct | page grader exit 0; mutants first fail tests 1 and 2; cumsum of orders is the target path |
| l3-signal-to-position.json | `screens[6].explain.text` | The cumulative sum of the orders is the target path, which is the test that the layer i... | correct | page grader exit 0; mutants first fail tests 1 and 2; cumsum of orders is the target path |
| l3-signal-to-position.json | `screens[7].prose` | A colleague's engine skips the order layer: each day it sends the target itself as the ... | correct | script check l3.s7: 10 x 4,000 |
| l3-signal-to-position.json | `screens[7].question` | How many shares does the colleague's engine hold after day 10? | correct | script check l3.s7: 10 x 4,000 |
| l3-signal-to-position.json | `screens[7].widget.answer` | 40000 | correct | script check l3.s7: 10 x 4,000 |
| l3-signal-to-position.json | `screens[7].widget.accept` | 40,000: 4,000 bought on each of 10 days. | correct | script check l3.s7: 10 x 4,000 |
| l3-signal-to-position.json | `screens[7].widget.wrong[0].value` | 4000 | correct | script check l3.s7: 10 x 4,000 |
| l3-signal-to-position.json | `screens[7].widget.wrong[1].value` | 0 | correct | script check l3.s7: 10 x 4,000 |
| l3-signal-to-position.json | `screens[7].hints[0].text` | Each day it buys 4,000 more, whatever it already holds. | correct | script check l3.s7: 10 x 4,000 |
| l3-signal-to-position.json | `screens[7].hints[1].text` | Day 1: 4,000. Day 2: 8,000. | correct | script check l3.s7: 10 x 4,000 |
| l3-signal-to-position.json | `screens[7].hints[2].text` | 10 days × 4,000 = 40,000 shares. | correct | script check l3.s7: 10 x 4,000 |
| l3-signal-to-position.json | `screens[7].feedback.correct` | 40,000 shares, ten times the intended position, and still growing. | correct | script check l3.s7: 10 x 4,000 |
| l3-signal-to-position.json | `screens[7].feedback.generic` | Not quite right. Add up the orders: the engine buys the whole target each day. | correct | script check l3.s7: 10 x 4,000 |
| l3-signal-to-position.json | `screens[7].feedback.byKey.intended` | 4,000 is what we wanted to hold. Sending the target as the order buys 4,000 more every ... | correct | script check l3.s7: 10 x 4,000 |
| l3-signal-to-position.json | `screens[7].explain.text` | Sending the target as the order adds it to the holding every day, so the position grows... | correct | script check l3.s7: 10 x 4,000 |
| l3-signal-to-position.json | `screens[8].prose` | Each day you computed three numbers from the signal $s_t$, the size limit $N$ and the h... | correct | derivation: a cap is a statement about holdings, so it edits the target |
| l3-signal-to-position.json | `screens[8].question` | A risk manager caps every position at 3,000 shares. Which layer changes? | correct | derivation: a cap is a statement about holdings, so it edits the target |
| l3-signal-to-position.json | `screens[8].widget.options[0].text` | The target layer: clip the target at ±3,000 | correct | derivation: a cap is a statement about holdings, so it edits the target |
| l3-signal-to-position.json | `screens[8].widget.options[1].text` | The signal layer: scale the signal down | correct | derivation: a cap is a statement about holdings, so it edits the target |
| l3-signal-to-position.json | `screens[8].widget.options[1].why` | You edited research's opinion to fit a risk rule. The research log would then show a vi... | correct | derivation: a cap is a statement about holdings, so it edits the target |
| l3-signal-to-position.json | `screens[8].widget.options[2].text` | The order layer: never send an order above 3,000 | correct | derivation: a cap is a statement about holdings, so it edits the target |
| l3-signal-to-position.json | `screens[8].widget.options[2].why` | Capping orders lets the holding creep past the limit: 3,000 today, 3,000 more tomorrow. | correct | derivation: a cap is a statement about holdings, so it edits the target |
| l3-signal-to-position.json | `screens[8].widget.options[3].text` | The fill layer: fill at most 3,000 | correct | derivation: a cap is a statement about holdings, so it edits the target |
| l3-signal-to-position.json | `screens[8].widget.options[3].why` | Fills are what the market gave. Clipping them hides the problem and leaves the engine's... | correct | derivation: a cap is a statement about holdings, so it edits the target |
| l3-signal-to-position.json | `screens[8].feedback.correct` | Limits are sizing, so they live in the target. | correct | derivation: a cap is a statement about holdings, so it edits the target |
| l3-signal-to-position.json | `screens[8].feedback.generic` | Not quite right. Ask which layer says how much we want to hold. | correct | derivation: a cap is a statement about holdings, so it edits the target |
| l3-signal-to-position.json | `screens[8].explain.text` | A cap is a statement about how much to hold, which is exactly the target. The signal st... | correct | derivation: a cap is a statement about holdings, so it edits the target |
| l3-signal-to-position.json | `screens[9].prose` | A portfolio manager runs a £50m book in a £100 share, so `max_units = 500_000`. The ris... | correct | script check l3.s9: 5% of 2,000,000 = 100,000; 0.4 x 500,000 = 200,000 |
| l3-signal-to-position.json | `screens[9].question` | Which layer has the bug? | correct | script check l3.s9: 5% of 2,000,000 = 100,000; 0.4 x 500,000 = 200,000 |
| l3-signal-to-position.json | `screens[9].widget.options[0].text` | The target: the 5% limit, 100,000 shares, was never applied | correct | script check l3.s9: 5% of 2,000,000 = 100,000; 0.4 x 500,000 = 200,000 |
| l3-signal-to-position.json | `screens[9].widget.options[1].text` | The signal: it should have read +0.20 | correct | script check l3.s9: 5% of 2,000,000 = 100,000; 0.4 x 500,000 = 200,000 |
| l3-signal-to-position.json | `screens[9].widget.options[1].why` | You moved the limit into the opinion. The signal is research's view and stays +0.4; the... | correct | script check l3.s9: 5% of 2,000,000 = 100,000; 0.4 x 500,000 = 200,000 |
| l3-signal-to-position.json | `screens[9].widget.options[2].text` | The order: it should have been 100,000 with the target left at 200,000 | correct | script check l3.s9: 5% of 2,000,000 = 100,000; 0.4 x 500,000 = 200,000 |
| l3-signal-to-position.json | `screens[9].widget.options[2].why` | Then tomorrow the engine would buy another 100,000 to reach its target, and break the l... | correct | script check l3.s9: 5% of 2,000,000 = 100,000; 0.4 x 500,000 = 200,000 |
| l3-signal-to-position.json | `screens[9].widget.options[3].text` | None: 200,000 is below `max_units` | correct | script check l3.s9: 5% of 2,000,000 = 100,000; 0.4 x 500,000 = 200,000 |
| l3-signal-to-position.json | `screens[9].widget.options[3].why` | `max_units` is the book's size limit. The volume limit is tighter: 5% of 2,000,000 is 1... | correct | script check l3.s9: 5% of 2,000,000 = 100,000; 0.4 x 500,000 = 200,000 |
| l3-signal-to-position.json | `screens[9].hints[0].text` | 5% of 2,000,000 shares is the most we may hold. | correct | script check l3.s9: 5% of 2,000,000 = 100,000; 0.4 x 500,000 = 200,000 |
| l3-signal-to-position.json | `screens[9].hints[1].text` | The limit is 100,000; the logged target is 200,000. | correct | script check l3.s9: 5% of 2,000,000 = 100,000; 0.4 x 500,000 = 200,000 |
| l3-signal-to-position.json | `screens[9].hints[2].text` | The target layer should have clipped 200,000 to 100,000. The signal and the order arith... | correct | script check l3.s9: 5% of 2,000,000 = 100,000; 0.4 x 500,000 = 200,000 |
| l3-signal-to-position.json | `screens[9].feedback.correct` | The target broke the limit; the other two layers did their jobs. | correct | script check l3.s9: 5% of 2,000,000 = 100,000; 0.4 x 500,000 = 200,000 |
| l3-signal-to-position.json | `screens[9].feedback.generic` | Not quite right. Find the first logged number that breaks the limit. | correct | script check l3.s9: 5% of 2,000,000 = 100,000; 0.4 x 500,000 = 200,000 |
| l3-signal-to-position.json | `screens[9].explain.text` | The signal of +0.4 times 500,000 gives 200,000, and the 5% cap of 100,000 should have c... | correct | script check l3.s9: 5% of 2,000,000 = 100,000; 0.4 x 500,000 = 200,000 |
| l3-signal-to-position.json | `summary.ideas[0]` | The signal is an opinion from −1 to +1; the target is whole shares after sizing and lim... | correct | restates s0 to s8 |
| l3-signal-to-position.json | `summary.ideas[1]` | Limits and caps edit the target, never the signal, and the engine trades only orders. | correct | restates s0 to s8 |
| l3-signal-to-position.json | `summary.ideas[2]` | A flip trades twice the position, an unchanged target trades nothing, and a NaN signal ... | correct | restates s0 to s8 |
| l3-signal-to-position.json | `summary.formula.name` | Order | correct | restates s0 to s8 |
| l3-signal-to-position.json | `summary.formula.tex` | \text{order}_t = \text{target}_t - \text{target}_{t-1}, \quad \text{target}_{-1} = 0 | correct | restates s0 to s8 |
| l3-signal-to-position.json | `summary.formula.note` | The orders add back up to the targets. | correct | restates s0 to s8 |
| l3-signal-to-position.json | `summary.trap` | Sending the target as the order adds it to the holding every day, so the position grows... | correct | restates s0 to s8 |
| l3-signal-to-position.json | `quiz[0].prose` | A signal of +0.6 with `max_units = 5_000`. | correct | script check l3.q0 |
| l3-signal-to-position.json | `quiz[0].question` | What is the target position, in shares? | correct | script check l3.q0 |
| l3-signal-to-position.json | `quiz[0].widget.answer` | 3000 | correct | script check l3.q0 |
| l3-signal-to-position.json | `quiz[0].widget.accept` | 3,000: 0.6 × 5,000. | correct | script check l3.q0 |
| l3-signal-to-position.json | `quiz[0].widget.wrong[0].value` | 5000 | correct | script check l3.q0 |
| l3-signal-to-position.json | `quiz[0].feedback.correct` | 0.6 × 5,000 = 3,000 shares. | correct | script check l3.q0 |
| l3-signal-to-position.json | `quiz[0].feedback.generic` | Not quite right. Multiply the signal by `max_units`. | correct | script check l3.q0 |
| l3-signal-to-position.json | `quiz[0].explain.text` | The signal scales the limit: +0.6 asks for 60% of the 5,000 shares. A signal of 1 or mo... | correct | script check l3.q0 |
| l3-signal-to-position.json | `quiz[1].prose` | The engine holds 2,000 shares. Today's target is −3,000. | correct | script check l3.q1 |
| l3-signal-to-position.json | `quiz[1].question` | What order does it send? Give a sale as a negative number. | correct | script check l3.q1 |
| l3-signal-to-position.json | `quiz[1].widget.answer` | -5000 | correct | script check l3.q1 |
| l3-signal-to-position.json | `quiz[1].widget.accept` | −5,000: sell 2,000 and short 3,000. | correct | script check l3.q1 |
| l3-signal-to-position.json | `quiz[1].widget.wrong[0].value` | -3000 | correct | script check l3.q1 |
| l3-signal-to-position.json | `quiz[1].widget.wrong[1].value` | -1000 | correct | script check l3.q1 |
| l3-signal-to-position.json | `quiz[1].widget.wrong[2].value` | 5000 | correct | script check l3.q1 |
| l3-signal-to-position.json | `quiz[1].feedback.correct` | Sell 5,000 shares. | correct | script check l3.q1 |
| l3-signal-to-position.json | `quiz[1].feedback.generic` | Not quite right. Order = target − holding. | correct | script check l3.q1 |
| l3-signal-to-position.json | `quiz[1].feedback.byKey.target` | That sends the target as the order. The 2,000 long must be sold first. | correct | script check l3.q1 |
| l3-signal-to-position.json | `quiz[1].feedback.byKey.add` | You added the holding. Subtract it: −3,000 − 2,000. | correct | script check l3.q1 |
| l3-signal-to-position.json | `quiz[1].feedback.byKey.sign` | −3,000 − 2,000 is −5,000, which is a sale. The question asks for a sale as a negative n... | correct | script check l3.q1 |
| l3-signal-to-position.json | `quiz[1].explain.text` | −3,000 − 2,000 = −5,000. The first 2,000 shares close the long; the next 3,000 open the... | correct | script check l3.q1 |
| l3-signal-to-position.json | `quiz[2].prose` | On the first day of a 20-day lookback the signal is NaN: there is no data yet. | correct | NaN propagates through arithmetic (IEEE 754) |
| l3-signal-to-position.json | `quiz[2].question` | What should `target_positions` give for that day? | correct | NaN propagates through arithmetic (IEEE 754) |
| l3-signal-to-position.json | `quiz[2].widget.options[0].text` | 0 shares | correct | NaN propagates through arithmetic (IEEE 754) |
| l3-signal-to-position.json | `quiz[2].widget.options[1].text` | NaN shares | correct | NaN propagates through arithmetic (IEEE 754) |
| l3-signal-to-position.json | `quiz[2].widget.options[1].why` | NaN would flow into the order, the cash and the equity, and every number after it would... | correct | NaN propagates through arithmetic (IEEE 754) |
| l3-signal-to-position.json | `quiz[2].widget.options[2].text` | `max_units`, to be invested from day one | correct | NaN propagates through arithmetic (IEEE 754) |
| l3-signal-to-position.json | `quiz[2].widget.options[2].why` | No signal means no opinion. Holding the maximum is an opinion the data never gave. | correct | NaN propagates through arithmetic (IEEE 754) |
| l3-signal-to-position.json | `quiz[2].feedback.correct` | No signal, no position. | correct | NaN propagates through arithmetic (IEEE 754) |
| l3-signal-to-position.json | `quiz[2].feedback.generic` | Not quite right. Think about what NaN does downstream. | correct | NaN propagates through arithmetic (IEEE 754) |
| l3-signal-to-position.json | `quiz[2].explain.text` | Filling a NaN signal with 0 keeps every later number defined. The first 20 days hold no... | correct | NaN propagates through arithmetic (IEEE 754) |
| l3-signal-to-position.json | `quiz[3].prose` | Targets over six days, starting flat: 0, 3,000, 3,000, −2,000, −2,000, 1,000. | correct | script check l3.q3, l3.q3.sum; noflip 3,000+2,000+3,000 |
| l3-signal-to-position.json | `quiz[3].question` | How many shares are traded in total, buys and sales together? | correct | script check l3.q3, l3.q3.sum; noflip 3,000+2,000+3,000 |
| l3-signal-to-position.json | `quiz[3].widget.answer` | 11000 | correct | script check l3.q3, l3.q3.sum; noflip 3,000+2,000+3,000 |
| l3-signal-to-position.json | `quiz[3].widget.accept` | 11,000: 3,000 + 5,000 + 3,000. | correct | script check l3.q3, l3.q3.sum; noflip 3,000+2,000+3,000 |
| l3-signal-to-position.json | `quiz[3].widget.wrong[0].value` | 1000 | correct | script check l3.q3, l3.q3.sum; noflip 3,000+2,000+3,000 |
| l3-signal-to-position.json | `quiz[3].widget.wrong[1].value` | 8000 | correct | script check l3.q3, l3.q3.sum; noflip 3,000+2,000+3,000 |
| l3-signal-to-position.json | `quiz[3].feedback.correct` | Orders of 3,000, −5,000 and +3,000: 11,000 shares. | correct | script check l3.q3, l3.q3.sum; noflip 3,000+2,000+3,000 |
| l3-signal-to-position.json | `quiz[3].feedback.generic` | Not quite right. Add the absolute sizes of the orders. | correct | script check l3.q3, l3.q3.sum; noflip 3,000+2,000+3,000 |
| l3-signal-to-position.json | `quiz[3].feedback.byKey.sum` | That adds the orders with their signs, which gives the final holding. Costs follow the ... | correct | script check l3.q3, l3.q3.sum; noflip 3,000+2,000+3,000 |
| l3-signal-to-position.json | `quiz[3].feedback.byKey.noflip` | The move from 3,000 to −2,000 is a sale of 5,000, not 2,000. | correct | script check l3.q3, l3.q3.sum; noflip 3,000+2,000+3,000 |
| l3-signal-to-position.json | `quiz[3].explain.text` | The orders are 0, 3,000, 0, −5,000, 0 and 3,000. Their sizes add to 11,000 shares. Less... | correct | script check l3.q3, l3.q3.sum; noflip 3,000+2,000+3,000 |
| l4-accounting.json | `objectives[0]` | Track cash, holdings and equity correctly through every trade. | correct | double-entry identity E = C + S p; a fill changes E by -c: derivation in s8 |
| l4-accounting.json | `objectives[1]` | Show that a fill changes equity only by its cost. | correct | double-entry identity E = C + S p; a fill changes E by -c: derivation in s8 |
| l4-accounting.json | `screens[0].prose` | A £10,000 account trades one share whose close starts at £50.00. Each row is one day: t... | correct | script check l4.s0 ledger replay with the lesson's Portfolio |
| l4-accounting.json | `screens[0].question` | Fill in the cash and the equity at the end of days 1 and 2. | correct | script check l4.s0 ledger replay with the lesson's Portfolio |
| l4-accounting.json | `screens[0].widget.rows[0]` | ["Start", "", "10000.00", "0", "10000.00"] | correct | script check l4.s0 ledger replay with the lesson's Portfolio |
| l4-accounting.json | `screens[0].widget.rows[1][2].answer` | 4989 | correct | script check l4.s0 ledger replay with the lesson's Portfolio |
| l4-accounting.json | `screens[0].widget.rows[1][4].answer` | 10029 | correct | script check l4.s0 ledger replay with the lesson's Portfolio |
| l4-accounting.json | `screens[0].widget.rows[2][2].answer` | 4989 | correct | script check l4.s0 ledger replay with the lesson's Portfolio |
| l4-accounting.json | `screens[0].widget.rows[2][4].answer` | 9969 | correct | script check l4.s0 ledger replay with the lesson's Portfolio |
| l4-accounting.json | `screens[0].hints[0].text` | The buy pays 100 × £50.10 plus the £1 fee out of cash. | correct | script check l4.s0 ledger replay with the lesson's Portfolio |
| l4-accounting.json | `screens[0].hints[1].text` | Day 1 cash: 10,000 − 5,010 − 1 = 4,989. | correct | script check l4.s0 ledger replay with the lesson's Portfolio |
| l4-accounting.json | `screens[0].hints[2].text` | Equity is cash + 100 × close: 4,989 + 5,040 = 10,029, then 4,989 + 4,980 = 9,969. | correct | script check l4.s0 ledger replay with the lesson's Portfolio |
| l4-accounting.json | `screens[0].feedback.correct` | Cash moves only when we trade; equity moves every day with the close. | correct | script check l4.s0 ledger replay with the lesson's Portfolio |
| l4-accounting.json | `screens[0].feedback.generic` | Not quite right. Cash falls by the shares' price plus the fee; equity is cash plus shar... | correct | script check l4.s0 ledger replay with the lesson's Portfolio |
| l4-accounting.json | `screens[0].explain.text` | The buy turned £5,011 of cash into 100 shares and a £1 fee. On day 2 nothing traded, so... | correct | script check l4.s0 ledger replay with the lesson's Portfolio |
| l4-accounting.json | `screens[1].prose` | Day 1 again, just after the fill: cash £4,989 and 100 shares. Slide the day's close and... | correct | script check l4.s1: (10,000 - 4,989)/100 |
| l4-accounting.json | `screens[1].question` | At what close is equity back to exactly £10,000? | correct | script check l4.s1: (10,000 - 4,989)/100 |
| l4-accounting.json | `screens[1].widget.answer` | 50.11 | correct | script check l4.s1: (10,000 - 4,989)/100 |
| l4-accounting.json | `screens[1].widget.accept` | £50.11: 4,989 + 100 × 50.11 = 10,000. | correct | script check l4.s1: (10,000 - 4,989)/100 |
| l4-accounting.json | `screens[1].widget.wrong[0].value` | 50.1 | correct | script check l4.s1: (10,000 - 4,989)/100 |
| l4-accounting.json | `screens[1].widget.wrong[1].value` | 50.0 | correct | script check l4.s1: (10,000 - 4,989)/100 |
| l4-accounting.json | `screens[1].hints[0].text` | Slide until the caption reads £0.00. | correct | script check l4.s1: (10,000 - 4,989)/100 |
| l4-accounting.json | `screens[1].hints[1].text` | Solve 4,989 + 100 × close = 10,000. | correct | script check l4.s1: (10,000 - 4,989)/100 |
| l4-accounting.json | `screens[1].hints[2].text` | Close = 5,011 / 100 = £50.11. | correct | script check l4.s1: (10,000 - 4,989)/100 |
| l4-accounting.json | `screens[1].feedback.correct` | £50.11: the fill price plus 1p a share for the fee. | correct | script check l4.s1: (10,000 - 4,989)/100 |
| l4-accounting.json | `screens[1].feedback.generic` | Not quite right. Find the close where cash plus 100 shares makes £10,000. | correct | script check l4.s1: (10,000 - 4,989)/100 |
| l4-accounting.json | `screens[1].feedback.byKey.fill` | At the fill price, £50.10, equity is £9,999: the £1 fee is still missing. | correct | script check l4.s1: (10,000 - 4,989)/100 |
| l4-accounting.json | `screens[1].explain.text` | Equity is £10,000 at a close of £50.11. The fill moved £5,010 from cash into shares wor... | correct | script check l4.s1: (10,000 - 4,989)/100 |
| l4-accounting.json | `screens[2].prose` | Mark the shares at the fill price itself, the instant after the day-1 buy of 100 at £50... | correct | script check l4.s2: 9,999 - 10,000 |
| l4-accounting.json | `screens[2].question` | By how much does equity change at the moment of the fill, in £? | correct | script check l4.s2: 9,999 - 10,000 |
| l4-accounting.json | `screens[2].widget.answer` | -1 | correct | script check l4.s2: 9,999 - 10,000 |
| l4-accounting.json | `screens[2].widget.accept` | −£1: only the fee leaves the account. | correct | script check l4.s2: 9,999 - 10,000 |
| l4-accounting.json | `screens[2].widget.wrong[0].value` | -5011 | correct | script check l4.s2: 9,999 - 10,000 |
| l4-accounting.json | `screens[2].widget.wrong[1].value` | 0 | correct | script check l4.s2: 9,999 - 10,000 |
| l4-accounting.json | `screens[2].widget.wrong[2].value` | 1 | correct | script check l4.s2: 9,999 - 10,000 |
| l4-accounting.json | `screens[2].hints[0].text` | After the fill, equity = 4,989 + 100 × 50.10. | correct | script check l4.s2: 9,999 - 10,000 |
| l4-accounting.json | `screens[2].hints[1].text` | 100 × 50.10 = 5,010. | correct | script check l4.s2: 9,999 - 10,000 |
| l4-accounting.json | `screens[2].hints[2].text` | 4,989 + 5,010 = 9,999, one pound below 10,000. | correct | script check l4.s2: 9,999 - 10,000 |
| l4-accounting.json | `screens[2].feedback.correct` | Equity falls by the fee and nothing else. | correct | script check l4.s2: 9,999 - 10,000 |
| l4-accounting.json | `screens[2].feedback.generic` | Not quite right. Compute equity after the fill at £50.10 and compare it with £10,000. | correct | script check l4.s2: 9,999 - 10,000 |
| l4-accounting.json | `screens[2].feedback.byKey.cash` | That is the change in cash. The £5,010 did not vanish: it became 100 shares worth £5,010. | correct | script check l4.s2: 9,999 - 10,000 |
| l4-accounting.json | `screens[2].feedback.byKey.zero` | The shares are worth what was paid, but the £1 fee is gone. | correct | script check l4.s2: 9,999 - 10,000 |
| l4-accounting.json | `screens[2].feedback.byKey.sign` | Only the £1 fee leaves, so equity falls from £10,000 to £9,999. A positive £1 reads the... | correct | script check l4.s2: 9,999 - 10,000 |
| l4-accounting.json | `screens[2].explain.text` | At the fill price, the shares are worth exactly the cash paid for them, so the fill mov... | correct | script check l4.s2: 9,999 - 10,000 |
| l4-accounting.json | `screens[3].prose` | Days 3 and 4. Day 3 buys 50 more at £49.70; day 4 sells all 150 at £50.60. Each trade p... | correct | script check l4.s3 ledger replay |
| l4-accounting.json | `screens[3].question` | Fill in cash, shares and equity for days 3 and 4. | correct | script check l4.s3 ledger replay |
| l4-accounting.json | `screens[3].widget.rows[0]` | ["2", "none", "4989.00", "100", "9969.00"] | correct | script check l4.s3 ledger replay |
| l4-accounting.json | `screens[3].widget.rows[1][2].answer` | 2503 | correct | script check l4.s3 ledger replay |
| l4-accounting.json | `screens[3].widget.rows[1][4].answer` | 10033 | correct | script check l4.s3 ledger replay |
| l4-accounting.json | `screens[3].widget.rows[2][2].answer` | 10092 | correct | script check l4.s3 ledger replay |
| l4-accounting.json | `screens[3].widget.rows[2][3].answer` | 0 | correct | script check l4.s3 ledger replay |
| l4-accounting.json | `screens[3].widget.rows[2][4].answer` | 10092 | correct | script check l4.s3 ledger replay |
| l4-accounting.json | `screens[3].hints[0].text` | A sale adds the proceeds to cash, then subtracts the fee. | correct | script check l4.s3 ledger replay |
| l4-accounting.json | `screens[3].hints[1].text` | Day 3: 4,989 − 50 × 49.70 − 1 = 2,503. Day 4: 2,503 + 150 × 50.60 − 1. | correct | script check l4.s3 ledger replay |
| l4-accounting.json | `screens[3].hints[2].text` | Day 3 equity 2,503 + 150 × 50.20 = 10,033. Day 4 cash 10,092, 0 shares, equity 10,092. | correct | script check l4.s3 ledger replay |
| l4-accounting.json | `screens[3].feedback.correct` | Flat after day 4: equity is all cash, £10,092. | correct | script check l4.s3 ledger replay |
| l4-accounting.json | `screens[3].feedback.generic` | Not quite right. A buy spends price × shares plus the fee; a sale receives price × shar... | correct | script check l4.s3 ledger replay |
| l4-accounting.json | `screens[3].explain.text` | With 0 shares, equity is the cash and the close no longer matters: day 4's close of £50... | correct | script check l4.s3 ledger replay |
| l4-accounting.json | `screens[4].prose` | Day 5: from flat, sell 80 shares we do not own at £51.00, with a £1 fee. This is a **sh... | correct | script check l4.s4 ledger replay; short marked at close |
| l4-accounting.json | `screens[4].question` | Fill in cash, shares and equity at the end of day 5. | correct | script check l4.s4 ledger replay; short marked at close |
| l4-accounting.json | `screens[4].widget.rows[0]` | ["4", "sell 150 at 50.60", "10092.00", "0", "10092.00"] | correct | script check l4.s4 ledger replay; short marked at close |
| l4-accounting.json | `screens[4].widget.rows[1][2].answer` | 14171 | correct | script check l4.s4 ledger replay; short marked at close |
| l4-accounting.json | `screens[4].widget.rows[1][3].answer` | -80 | correct | script check l4.s4 ledger replay; short marked at close |
| l4-accounting.json | `screens[4].widget.rows[1][4].answer` | 10067 | correct | script check l4.s4 ledger replay; short marked at close |
| l4-accounting.json | `screens[4].hints[0].text` | The sale brings in 80 × £51.00, less the fee. | correct | script check l4.s4 ledger replay; short marked at close |
| l4-accounting.json | `screens[4].hints[1].text` | Cash 10,092 + 4,080 − 1 = 14,171; shares −80. | correct | script check l4.s4 ledger replay; short marked at close |
| l4-accounting.json | `screens[4].hints[2].text` | Equity = 14,171 + (−80) × 51.30 = 14,171 − 4,104 = 10,067. | correct | script check l4.s4 ledger replay; short marked at close |
| l4-accounting.json | `screens[4].feedback.correct` | Cash £14,171, shares −80, equity £10,067. | correct | script check l4.s4 ledger replay; short marked at close |
| l4-accounting.json | `screens[4].feedback.generic` | Not quite right. A short sale adds the proceeds to cash, and the negative shares are ma... | correct | script check l4.s4 ledger replay; short marked at close |
| l4-accounting.json | `screens[4].explain.text` | The £4,080 in cash is not profit: we owe 80 shares, worth −£4,104 at the close. Equity ... | correct | script check l4.s4 ledger replay; short marked at close |
| l4-accounting.json | `screens[5].prose` | Day 6: no trade. The account is short 80 shares, and the close falls from £51.30 to £50... | correct | script check l4.s5: -80 x (-0.50) |
| l4-accounting.json | `screens[5].question` | By how much does equity change on day 6, in £? | correct | script check l4.s5: -80 x (-0.50) |
| l4-accounting.json | `screens[5].widget.answer` | 40 | correct | script check l4.s5: -80 x (-0.50) |
| l4-accounting.json | `screens[5].widget.accept` | +£40: −80 × (50.80 − 51.30). | correct | script check l4.s5: -80 x (-0.50) |
| l4-accounting.json | `screens[5].widget.wrong[0].value` | -40 | correct | script check l4.s5: -80 x (-0.50) |
| l4-accounting.json | `screens[5].widget.wrong[1].value` | 0 | correct | script check l4.s5: -80 x (-0.50) |
| l4-accounting.json | `screens[5].hints[0].text` | With no trade, only shares × the price change moves equity. | correct | script check l4.s5: -80 x (-0.50) |
| l4-accounting.json | `screens[5].hints[1].text` | The price change is −£0.50, and shares are −80. | correct | script check l4.s5: -80 x (-0.50) |
| l4-accounting.json | `screens[5].hints[2].text` | −80 × (−0.50) = +£40. | correct | script check l4.s5: -80 x (-0.50) |
| l4-accounting.json | `screens[5].feedback.correct` | A falling price makes a short £40 richer. | correct | script check l4.s5: -80 x (-0.50) |
| l4-accounting.json | `screens[5].feedback.generic` | Not quite right. Multiply the shares held by the change in close. | correct | script check l4.s5: -80 x (-0.50) |
| l4-accounting.json | `screens[5].feedback.byKey.sign` | You treated the short as a long. With −80 shares, a 50p fall is a gain: −80 × −0.50 = +40. | correct | script check l4.s5: -80 x (-0.50) |
| l4-accounting.json | `screens[5].feedback.byKey.cash` | Cash did not move, but the shares owed got cheaper, so equity did. | correct | script check l4.s5: -80 x (-0.50) |
| l4-accounting.json | `screens[5].explain.text` | On a day with no trade, the change in equity is shares held times the change in close: ... | correct | script check l4.s5: -80 x (-0.50) |
| l4-accounting.json | `screens[6].prose` | Write the portfolio the engine fills. `fill(qty, price, cost)` buys `qty` shares at `pr... | correct | page grader exit 0; mutants first fail tests 1, 1, 5; conservation over 200 seeded fills |
| l4-accounting.json | `screens[6].question` | Complete the class `Portfolio`. | correct | page grader exit 0; mutants first fail tests 1, 1, 5; conservation over 200 seeded fills |
| l4-accounting.json | `screens[6].widget.solution` | model solution passes every hidden test; the starter fails | correct | page grader exit 0; mutants first fail tests 1, 1, 5; conservation over 200 seeded fills |
| l4-accounting.json | `screens[6].widget.how` | Check runs 7 hidden tests: the lesson's five-day ledger (`run_ledger`, equities to 2 pl... | correct | page grader exit 0; mutants first fail tests 1, 1, 5; conservation over 200 seeded fills |
| l4-accounting.json | `screens[6].hints[0].text` | A buy spends `qty * price`; a sale has negative `qty`, so the same line raises cash. | correct | page grader exit 0; mutants first fail tests 1, 1, 5; conservation over 200 seeded fills |
| l4-accounting.json | `screens[6].hints[1].text` | `self.cash -= qty * price + cost`, then `self.shares += qty`. | correct | page grader exit 0; mutants first fail tests 1, 1, 5; conservation over 200 seeded fills |
| l4-accounting.json | `screens[6].hints[2].text` | Start `fill` with `if qty == 0: return`, and return `self.cash + self.shares * price` f... | correct | page grader exit 0; mutants first fail tests 1, 1, 5; conservation over 200 seeded fills |
| l4-accounting.json | `screens[6].feedback.correct` | The ledger matches, and 200 random fills each cost exactly their fee. | correct | page grader exit 0; mutants first fail tests 1, 1, 5; conservation over 200 seeded fills |
| l4-accounting.json | `screens[6].feedback.generic` | Some tests failed. One line moves cash by `qty * price + cost`; one moves shares by `qty`. | correct | page grader exit 0; mutants first fail tests 1, 1, 5; conservation over 200 seeded fills |
| l4-accounting.json | `screens[6].feedback.byKey.test-1` | The five-day ledger differs. Check the signs in `cash -= qty * price + cost`: a sale ha... | correct | page grader exit 0; mutants first fail tests 1, 1, 5; conservation over 200 seeded fills |
| l4-accounting.json | `screens[6].feedback.byKey.test-5` | A zero-quantity fill changed the account. No trade means no fee. | correct | page grader exit 0; mutants first fail tests 1, 1, 5; conservation over 200 seeded fills |
| l4-accounting.json | `screens[6].explain.text` | One signed line handles buys, sales, shorts and covers: `cash -= qty * price + cost`. T... | correct | page grader exit 0; mutants first fail tests 1, 1, 5; conservation over 200 seeded fills |
| l4-accounting.json | `screens[7].prose` | Back to day 1: buy 100 at £50.10 with a £1 fee, close £50.40. Four colleagues report th... | correct | s0 ledger: 10,029; 9,999 at the fill price; 10,028 fee twice; 10,030 no fee |
| l4-accounting.json | `screens[7].question` | Which figure is right? | correct | s0 ledger: 10,029; 9,999 at the fill price; 10,028 fee twice; 10,030 no fee |
| l4-accounting.json | `screens[7].widget.options[0].text` | £10,029 | correct | s0 ledger: 10,029; 9,999 at the fill price; 10,028 fee twice; 10,030 no fee |
| l4-accounting.json | `screens[7].widget.options[1].text` | £9,999 | correct | s0 ledger: 10,029; 9,999 at the fill price; 10,028 fee twice; 10,030 no fee |
| l4-accounting.json | `screens[7].widget.options[1].why` | You marked the shares at the fill price. The day ends at the close, £50.40, so the shar... | correct | s0 ledger: 10,029; 9,999 at the fill price; 10,028 fee twice; 10,030 no fee |
| l4-accounting.json | `screens[7].widget.options[2].text` | £10,028 | correct | s0 ledger: 10,029; 9,999 at the fill price; 10,028 fee twice; 10,030 no fee |
| l4-accounting.json | `screens[7].widget.options[2].why` | You charged the £1 fee twice: once in cash and once more off equity. Cash already paid it. | correct | s0 ledger: 10,029; 9,999 at the fill price; 10,028 fee twice; 10,030 no fee |
| l4-accounting.json | `screens[7].widget.options[3].text` | £10,030 | correct | s0 ledger: 10,029; 9,999 at the fill price; 10,028 fee twice; 10,030 no fee |
| l4-accounting.json | `screens[7].widget.options[3].why` | You left out the £1 fee. Cash paid £5,011, not £5,010. | correct | s0 ledger: 10,029; 9,999 at the fill price; 10,028 fee twice; 10,030 no fee |
| l4-accounting.json | `screens[7].hints[0].text` | Equity at the end of the day uses the close. | correct | s0 ledger: 10,029; 9,999 at the fill price; 10,028 fee twice; 10,030 no fee |
| l4-accounting.json | `screens[7].hints[1].text` | Cash is 10,000 − 5,010 − 1 = 4,989. | correct | s0 ledger: 10,029; 9,999 at the fill price; 10,028 fee twice; 10,030 no fee |
| l4-accounting.json | `screens[7].hints[2].text` | 4,989 + 100 × 50.40 = 10,029. | correct | s0 ledger: 10,029; 9,999 at the fill price; 10,028 fee twice; 10,030 no fee |
| l4-accounting.json | `screens[7].feedback.correct` | Cash £4,989 plus 100 shares at £50.40. | correct | s0 ledger: 10,029; 9,999 at the fill price; 10,028 fee twice; 10,030 no fee |
| l4-accounting.json | `screens[7].feedback.generic` | Not quite right. Take cash after the fee, then mark the shares at the close. | correct | s0 ledger: 10,029; 9,999 at the fill price; 10,028 fee twice; 10,030 no fee |
| l4-accounting.json | `screens[7].feedback.byKey.fillpx` | That marks at the fill price, which is right only at the instant of the fill. Mark-to-m... | correct | s0 ledger: 10,029; 9,999 at the fill price; 10,028 fee twice; 10,030 no fee |
| l4-accounting.json | `screens[7].feedback.byKey.twice` | The fee comes out of cash once. Subtracting it again from equity counts it twice. | correct | s0 ledger: 10,029; 9,999 at the fill price; 10,028 fee twice; 10,030 no fee |
| l4-accounting.json | `screens[7].explain.text` | The fill price sets the cash; the close sets the value of the shares. Mixing them up ma... | correct | s0 ledger: 10,029; 9,999 at the fill price; 10,028 fee twice; 10,030 no fee |
| l4-accounting.json | `screens[8].prose` | Every row you filled obeyed one identity: equity is cash plus shares times price, $E = ... | correct | algebra: E' = C - qp - c + (S + q)p = E - c |
| l4-accounting.json | `screens[8].question` | Put the lines of the derivation in order. | correct | algebra: E' = C - qp - c + (S + q)p = E - c |
| l4-accounting.json | `screens[8].widget.lines[0].text` | $E = C + S\,p$: equity before the fill, marked at the fill price | correct | algebra: E' = C - qp - c + (S + q)p = E - c |
| l4-accounting.json | `screens[8].widget.lines[1].text` | $E' = C' + S'\,p$: equity after the fill, at the same price | correct | algebra: E' = C - qp - c + (S + q)p = E - c |
| l4-accounting.json | `screens[8].widget.lines[2].text` | $E' = (C - qp - c) + (S + q)\,p$: substitute the new cash and shares | correct | algebra: E' = C - qp - c + (S + q)p = E - c |
| l4-accounting.json | `screens[8].widget.lines[3].text` | $E' = C + Sp - c$: the $-qp$ and $+qp$ cancel | correct | algebra: E' = C - qp - c + (S + q)p = E - c |
| l4-accounting.json | `screens[8].widget.lines[4].text` | $E' = E - c$: the first two terms are $E$ | correct | algebra: E' = C - qp - c + (S + q)p = E - c |
| l4-accounting.json | `screens[8].widget.answer` | ["a", "b", "c", "d", "e"] | correct | algebra: E' = C - qp - c + (S + q)p = E - c |
| l4-accounting.json | `screens[8].widget.same[0]` | ["a", "b"] | correct | algebra: E' = C - qp - c + (S + q)p = E - c |
| l4-accounting.json | `screens[8].hints[0].text` | Start from the two definitions of equity, before and after. | correct | algebra: E' = C - qp - c + (S + q)p = E - c |
| l4-accounting.json | `screens[8].hints[1].text` | Then substitute $C'$ and $S'$ into $E'$. | correct | algebra: E' = C - qp - c + (S + q)p = E - c |
| l4-accounting.json | `screens[8].hints[2].text` | a and b, then c, d, e. | correct | algebra: E' = C - qp - c + (S + q)p = E - c |
| l4-accounting.json | `screens[8].feedback.correct` | A fill changes equity by $-c$ and nothing else. | correct | algebra: E' = C - qp - c + (S + q)p = E - c |
| l4-accounting.json | `screens[8].feedback.generic` | Not quite right. Write both equities, substitute, then cancel. | correct | algebra: E' = C - qp - c + (S + q)p = E - c |
| l4-accounting.json | `screens[8].feedback.byKey.e` | $E' = E - c$ is the conclusion. It comes after the $qp$ terms cancel. | correct | algebra: E' = C - qp - c + (S + q)p = E - c |
| l4-accounting.json | `screens[8].explain.text` | The $qp$ paid in cash reappears as $q$ shares worth $p$ each, so they cancel. What is l... | correct | algebra: E' = C - qp - c + (S + q)p = E - c |
| l4-accounting.json | `screens[9].prose` | After a year of paper trading, the broker's statement shows £1,000,000 less £61,240 of ... | correct | script check l4.s9: 61,240/3,062 = 20; reconciliation practice (Harris, Trading and Exchanges ch. 4 to 6 and 21) |
| l4-accounting.json | `screens[9].question` | What is the likeliest bug, and what would have caught it? | correct | script check l4.s9: 61,240/3,062 = 20; reconciliation practice (Harris, Trading and Exchanges ch. 4 to 6 and 21) |
| l4-accounting.json | `screens[9].widget.options[0].text` | The engine's `fill` never subtracts the cost; a daily reconciliation of cash against th... | correct | script check l4.s9: 61,240/3,062 = 20; reconciliation practice (Harris, Trading and Exchanges ch. 4 to 6 and 21) |
| l4-accounting.json | `screens[9].widget.options[1].text` | A look-ahead leak; a Sharpe above 2 would have flagged it | correct | script check l4.s9: 61,240/3,062 = 20; reconciliation practice (Harris, Trading and Exchanges ch. 4 to 6 and 21) |
| l4-accounting.json | `screens[9].widget.options[1].why` | A missing fee adds a steady £20 per trade, which looks like a slightly better strategy.... | correct | script check l4.s9: 61,240/3,062 = 20; reconciliation practice (Harris, Trading and Exchanges ch. 4 to 6 and 21) |
| l4-accounting.json | `screens[9].widget.options[2].text` | Marking at the fill price; the drawdown would have shown it | correct | script check l4.s9: 61,240/3,062 = 20; reconciliation practice (Harris, Trading and Exchanges ch. 4 to 6 and 21) |
| l4-accounting.json | `screens[9].widget.options[2].why` | That bug moves each day's P&L up or down by the fill-to-close gap. It would not add up ... | correct | script check l4.s9: 61,240/3,062 = 20; reconciliation practice (Harris, Trading and Exchanges ch. 4 to 6 and 21) |
| l4-accounting.json | `screens[9].widget.options[3].text` | No bug: the broker overcharged | correct | script check l4.s9: 61,240/3,062 = 20; reconciliation practice (Harris, Trading and Exchanges ch. 4 to 6 and 21) |
| l4-accounting.json | `screens[9].widget.options[3].why` | The gap equals the commission total to the pound. The engine is the one leaving somethi... | correct | script check l4.s9: 61,240/3,062 = 20; reconciliation practice (Harris, Trading and Exchanges ch. 4 to 6 and 21) |
| l4-accounting.json | `screens[9].hints[0].text` | The gap is exactly the total commission. | correct | script check l4.s9: 61,240/3,062 = 20; reconciliation practice (Harris, Trading and Exchanges ch. 4 to 6 and 21) |
| l4-accounting.json | `screens[9].hints[1].text` | £61,240 over 3,062 trades is £20 a trade. | correct | script check l4.s9: 61,240/3,062 = 20; reconciliation practice (Harris, Trading and Exchanges ch. 4 to 6 and 21) |
| l4-accounting.json | `screens[9].hints[2].text` | Costs are missing from cash. Only comparing cash and shares with an outside record find... | correct | script check l4.s9: 61,240/3,062 = 20; reconciliation practice (Harris, Trading and Exchanges ch. 4 to 6 and 21) |
| l4-accounting.json | `screens[9].feedback.correct` | Reconcile cash and shares, not just the curve's shape. | correct | script check l4.s9: 61,240/3,062 = 20; reconciliation practice (Harris, Trading and Exchanges ch. 4 to 6 and 21) |
| l4-accounting.json | `screens[9].feedback.generic` | Not quite right. Look at what the gap equals. | correct | script check l4.s9: 61,240/3,062 = 20; reconciliation practice (Harris, Trading and Exchanges ch. 4 to 6 and 21) |
| l4-accounting.json | `screens[9].explain.text` | A dropped cost makes every trade £20 too profitable, a smooth bias that no Sharpe or dr... | correct | script check l4.s9: 61,240/3,062 = 20; reconciliation practice (Harris, Trading and Exchanges ch. 4 to 6 and 21) |
| l4-accounting.json | `summary.ideas[0]` | Equity is cash plus shares times price, marked to market at every close. | correct | restates s0 to s8 |
| l4-accounting.json | `summary.ideas[1]` | A fill moves value between cash and shares; at the fill price it changes equity only by... | correct | restates s0 to s8 |
| l4-accounting.json | `summary.ideas[2]` | One signed line covers buys, sales, shorts and covers; a zero order changes nothing; a ... | correct | restates s0 to s8 |
| l4-accounting.json | `summary.formula.name` | Equity | correct | restates s0 to s8 |
| l4-accounting.json | `summary.formula.tex` | E = C + S\,p, \qquad \text{fill: } C' = C - qp - c,\; S' = S + q \;\Rightarrow\; E' = E... | correct | restates s0 to s8 |
| l4-accounting.json | `summary.formula.note` | Mark at the close for the day's equity; at the fill price only to check the identity. | correct | restates s0 to s8 |
| l4-accounting.json | `summary.trap` | Marking at the fill price, or charging the cost twice, gives a smooth, wrong equity cur... | correct | restates s0 to s8 |
| l4-accounting.json | `quiz[0].prose` | An account with £10,000 cash and no shares buys 200 shares at £25.05, paying a £1 fee. | correct | script check l4.q0 |
| l4-accounting.json | `quiz[0].question` | What is the cash afterwards, in £? | correct | script check l4.q0 |
| l4-accounting.json | `quiz[0].widget.answer` | 4989 | correct | script check l4.q0 |
| l4-accounting.json | `quiz[0].widget.accept` | £4,989.00: 10,000 − 5,010 − 1. | correct | script check l4.q0 |
| l4-accounting.json | `quiz[0].widget.wrong[0].value` | 4990 | correct | script check l4.q0 |
| l4-accounting.json | `quiz[0].widget.wrong[1].value` | 4991 | correct | script check l4.q0 |
| l4-accounting.json | `quiz[0].feedback.correct` | £4,989. | correct | script check l4.q0 |
| l4-accounting.json | `quiz[0].feedback.generic` | Not quite right. Cash falls by 200 × £25.05 and by the fee. | correct | script check l4.q0 |
| l4-accounting.json | `quiz[0].feedback.byKey.nofee` | You left out the £1 fee. | correct | script check l4.q0 |
| l4-accounting.json | `quiz[0].feedback.byKey.addfee` | The fee is paid, so it comes off cash too. | correct | script check l4.q0 |
| l4-accounting.json | `quiz[0].explain.text` | 200 × £25.05 = £5,010, and the fee makes it £5,011. £10,000 − £5,011 = £4,989. | correct | script check l4.q0 |
| l4-accounting.json | `quiz[1].prose` | Same account: £4,989 cash and 200 shares. The day closes at £25.30. | correct | script check l4.q1 |
| l4-accounting.json | `quiz[1].question` | What is the closing equity, in £? | correct | script check l4.q1 |
| l4-accounting.json | `quiz[1].widget.answer` | 10049 | correct | script check l4.q1 |
| l4-accounting.json | `quiz[1].widget.accept` | £10,049.00: 4,989 + 200 × 25.30. | correct | script check l4.q1 |
| l4-accounting.json | `quiz[1].widget.wrong[0].value` | 9999 | correct | script check l4.q1 |
| l4-accounting.json | `quiz[1].feedback.correct` | £10,049. | correct | script check l4.q1 |
| l4-accounting.json | `quiz[1].feedback.generic` | Not quite right. Add the shares at the close to the cash. | correct | script check l4.q1 |
| l4-accounting.json | `quiz[1].feedback.byKey.fill` | You marked at the fill price, £25.05. The day's equity uses the close. | correct | script check l4.q1 |
| l4-accounting.json | `quiz[1].explain.text` | 200 × £25.30 = £5,060, plus £4,989 of cash. The £49 gain over £10,000 is 25p a share of... | correct | script check l4.q1 |
| l4-accounting.json | `quiz[2].prose` | A flat account with £20,000 cash sells short 100 shares at £40.00 with a £2 fee. | correct | cash 20,000 + 4,000 - 2; equity at 40 falls by the fee |
| l4-accounting.json | `quiz[2].question` | What happens at the moment of the fill? | correct | cash 20,000 + 4,000 - 2; equity at 40 falls by the fee |
| l4-accounting.json | `quiz[2].widget.options[0].text` | Cash rises to £23,998, shares go to −100, and equity at £40 falls to £19,998 | correct | cash 20,000 + 4,000 - 2; equity at 40 falls by the fee |
| l4-accounting.json | `quiz[2].widget.options[1].text` | Equity rises by £4,000 to £24,000 | correct | cash 20,000 + 4,000 - 2; equity at 40 falls by the fee |
| l4-accounting.json | `quiz[2].widget.options[1].why` | You counted the proceeds as profit. The account owes 100 shares, worth −£4,000, which c... | correct | cash 20,000 + 4,000 - 2; equity at 40 falls by the fee |
| l4-accounting.json | `quiz[2].widget.options[2].text` | Cash falls by £4,002, because shares were traded | correct | cash 20,000 + 4,000 - 2; equity at 40 falls by the fee |
| l4-accounting.json | `quiz[2].widget.options[2].why` | A sale, short or not, brings cash in. Cash falls only on a buy. | correct | cash 20,000 + 4,000 - 2; equity at 40 falls by the fee |
| l4-accounting.json | `quiz[2].feedback.correct` | Proceeds in, negative shares, equity down by the fee. | correct | cash 20,000 + 4,000 - 2; equity at 40 falls by the fee |
| l4-accounting.json | `quiz[2].feedback.generic` | Not quite right. Apply cash − qp − c with q = −100. | correct | cash 20,000 + 4,000 - 2; equity at 40 falls by the fee |
| l4-accounting.json | `quiz[2].explain.text` | With $q = -100$: cash becomes 20,000 + 4,000 − 2 = 23,998 and shares −100. Equity at £4... | correct | cash 20,000 + 4,000 - 2; equity at 40 falls by the fee |
| l4-accounting.json | `quiz[3].prose` | An account is short 120 shares. On a day with no trade the close moves from £36.75 to £... | correct | script check l4.q3 |
| l4-accounting.json | `quiz[3].question` | How does equity change, in £? | correct | script check l4.q3 |
| l4-accounting.json | `quiz[3].widget.answer` | -42 | correct | script check l4.q3 |
| l4-accounting.json | `quiz[3].widget.accept` | −£42: −120 × (+0.35). | correct | script check l4.q3 |
| l4-accounting.json | `quiz[3].widget.wrong[0].value` | 42 | correct | script check l4.q3 |
| l4-accounting.json | `quiz[3].feedback.correct` | −£42: the short loses as the price rises. | correct | script check l4.q3 |
| l4-accounting.json | `quiz[3].feedback.generic` | Not quite right. Multiply the shares held by the change in price. | correct | script check l4.q3 |
| l4-accounting.json | `quiz[3].feedback.byKey.sign` | A short loses when the price rises: −120 × 0.35 is −42. | correct | script check l4.q3 |
| l4-accounting.json | `quiz[3].explain.text` | With no trade, cash is fixed and only the shares are re-marked. −120 × (37.10 − 36.75) ... | correct | script check l4.q3 |
| review-1.json | `items[0].prose` | `run_loop` runs over 250 daily bars. At each bar it hands `decide` the history `bars.il... | correct | script check rev1.calls: 250 x 251/2 |
| review-1.json | `items[0].question` | How many rows does it hand over in total, across all 250 calls? | correct | script check rev1.calls: 250 x 251/2 |
| review-1.json | `items[0].widget.answer` | 31375 | correct | script check rev1.calls: 250 x 251/2 |
| review-1.json | `items[0].widget.accept` | 31,375: 1 + 2 + ... + 250 = 250 × 251 / 2. | correct | script check rev1.calls: 250 x 251/2 |
| review-1.json | `items[0].widget.wrong[0].value` | 250 | correct | script check rev1.calls: 250 x 251/2 |
| review-1.json | `items[0].widget.wrong[1].value` | 62500 | correct | script check rev1.calls: 250 x 251/2 |
| review-1.json | `items[0].widget.wrong[2].value` | 31125 | correct | script check rev1.calls: 250 x 251/2 |
| review-1.json | `items[0].feedback.correct` | 31,375 rows: the loop's work grows with the square of the history. | correct | script check rev1.calls: 250 x 251/2 |
| review-1.json | `items[0].feedback.generic` | Not quite right. Call $t$ hands over $t + 1$ rows; add them up. | correct | script check rev1.calls: 250 x 251/2 |
| review-1.json | `items[0].feedback.byKey.n` | 250 is the number of calls. Each call hands over more rows than the last. | correct | script check rev1.calls: 250 x 251/2 |
| review-1.json | `items[0].feedback.byKey.sq` | That counts 250 rows on every call. The first call sees 1 row, the last 250. | correct | script check rev1.calls: 250 x 251/2 |
| review-1.json | `items[0].feedback.byKey.off` | That adds 0 to 249. Bar $t$'s history includes bar $t$, so the counts run 1 to 250. | correct | script check rev1.calls: 250 x 251/2 |
| review-1.json | `items[0].explain.text` | The sizes are 1, 2, ..., 250, which sum to $250 \times 251 / 2 = 31{,}375$. That is why... | correct | script check rev1.calls: 250 x 251/2 |
| review-1.json | `items[1].prose` | Four candidate vectorised momentum rules with a 5-day lookback, meant to match the even... | correct | pandas reference (rolling/shift/pct_change/cummax); pct_change(-5) is close[t]/close[t+5] - 1 (script check rev1.vector.neg) |
| review-1.json | `items[1].question` | Which one agrees with `run_loop` on every bar? | correct | pandas reference (rolling/shift/pct_change/cummax); pct_change(-5) is close[t]/close[t+5] - 1 (script check rev1.vector.neg) |
| review-1.json | `items[1].widget.options[0].text` | `np.sign(close.pct_change(5)).fillna(0)` | correct | pandas reference (rolling/shift/pct_change/cummax); pct_change(-5) is close[t]/close[t+5] - 1 (script check rev1.vector.neg) |
| review-1.json | `items[1].widget.options[1].text` | `np.sign(close.pct_change(5).shift(-1)).fillna(0)` | correct | pandas reference (rolling/shift/pct_change/cummax); pct_change(-5) is close[t]/close[t+5] - 1 (script check rev1.vector.neg) |
| review-1.json | `items[1].widget.options[1].why` | `shift(-1)` moves tomorrow's value up to today. The loop cannot see tomorrow, so the tw... | correct | pandas reference (rolling/shift/pct_change/cummax); pct_change(-5) is close[t]/close[t+5] - 1 (script check rev1.vector.neg) |
| review-1.json | `items[1].widget.options[2].text` | `np.sign(close.pct_change(-5)).fillna(0)` | correct | pandas reference (rolling/shift/pct_change/cummax); pct_change(-5) is close[t]/close[t+5] - 1 (script check rev1.vector.neg) |
| review-1.json | `items[1].widget.options[2].why` | A negative period compares today with five bars ahead. That is the future return, not t... | wrong | FINDING 5: pct_change(-5) is close[t]/close[t+5] - 1, opposite in sign to the future return on every bar (script check rev1.vector.neg) |
| review-1.json | `items[1].widget.options[3].text` | `np.sign(close.pct_change(5))` | correct | pandas reference (rolling/shift/pct_change/cummax); pct_change(-5) is close[t]/close[t+5] - 1 (script check rev1.vector.neg) |
| review-1.json | `items[1].widget.options[3].why` | Without `fillna(0)` the first five targets are NaN, where the loop returns 0. | correct | pandas reference (rolling/shift/pct_change/cummax); pct_change(-5) is close[t]/close[t+5] - 1 (script check rev1.vector.neg) |
| review-1.json | `items[1].feedback.correct` | A trailing return, NaN filled with 0. | correct | pandas reference (rolling/shift/pct_change/cummax); pct_change(-5) is close[t]/close[t+5] - 1 (script check rev1.vector.neg) |
| review-1.json | `items[1].feedback.generic` | Not quite right. Find the rule that uses only bars up to $t$ and has no NaN. | correct | pandas reference (rolling/shift/pct_change/cummax); pct_change(-5) is close[t]/close[t+5] - 1 (script check rev1.vector.neg) |
| review-1.json | `items[1].explain.text` | Only `np.sign(close.pct_change(5)).fillna(0)` uses bars $t - 5$ to $t$ and fills the wa... | correct | pandas reference (rolling/shift/pct_change/cummax); pct_change(-5) is close[t]/close[t+5] - 1 (script check rev1.vector.neg) |
| review-1.json | `items[2].prose` | A rule runs after the close on Thursday 14 May. It may use a company's quarterly sales,... | correct | script check rev1.known; point-in-time rule |
| review-1.json | `items[2].question` | Which inputs can `decide` use on 14 May? | correct | script check rev1.known; point-in-time rule |
| review-1.json | `items[2].widget.options[0].text` | Thursday's bar and the quarterly sales, but not the May survey | correct | script check rev1.known; point-in-time rule |
| review-1.json | `items[2].widget.options[1].text` | All three: the May survey describes a month that has started | correct | script check rev1.known; point-in-time rule |
| review-1.json | `items[2].widget.options[1].why` | You went by the period the survey covers. It is not published until 1 June, so on 14 Ma... | correct | script check rev1.known; point-in-time rule |
| review-1.json | `items[2].widget.options[2].text` | Only Thursday's bar | correct | script check rev1.known; point-in-time rule |
| review-1.json | `items[2].widget.options[2].why` | The quarterly sales were published on 30 April, two weeks earlier. They are known on 14... | correct | script check rev1.known; point-in-time rule |
| review-1.json | `items[2].feedback.correct` | Known by then is what counts. | correct | script check rev1.known; point-in-time rule |
| review-1.json | `items[2].feedback.generic` | Not quite right. For each input, ask when it was published. | correct | script check rev1.known; point-in-time rule |
| review-1.json | `items[2].explain.text` | A value is usable when it is published, not when the period it describes happens. The s... | correct | script check rev1.known; point-in-time rule |
| review-1.json | `items[3].prose` | A bar from a download: open 101.50, high 101.20, low 100.40, close 100.90, volume 1,850... | correct | open 101.50 above high 101.20 |
| review-1.json | `items[3].question` | Which code does `validate_bars` report for it? | correct | open 101.50 above high 101.20 |
| review-1.json | `items[3].widget.options[0].text` | `"high-below-body"` | correct | open 101.50 above high 101.20 |
| review-1.json | `items[3].widget.options[1].text` | `"low-above-body"` | correct | open 101.50 above high 101.20 |
| review-1.json | `items[3].widget.options[1].why` | The low, 100.40, is below both the open and the close. It passes. | correct | open 101.50 above high 101.20 |
| review-1.json | `items[3].widget.options[2].text` | None: the high is above the close | correct | open 101.50 above high 101.20 |
| review-1.json | `items[3].widget.options[2].why` | You compared the high with the close only. The open, 101.50, is above the high, which n... | correct | open 101.50 above high 101.20 |
| review-1.json | `items[3].feedback.correct` | The open is above the high. | correct | open 101.50 above high 101.20 |
| review-1.json | `items[3].feedback.generic` | Not quite right. Compare the high with both the open and the close. | correct | open 101.50 above high 101.20 |
| review-1.json | `items[3].explain.text` | The body runs from 100.90 to 101.50. A high of 101.20 sits inside it, so the bar is imp... | correct | open 101.50 above high 101.20 |
| review-1.json | `items[4].prose` | A cache keyed by ticker only starts empty. Requests, in order: MSFT 2020 to 2022, AAPL ... | correct | ticker-only key: derivation |
| review-1.json | `items[4].question` | What does the third request return? | correct | ticker-only key: derivation |
| review-1.json | `items[4].widget.options[0].text` | The 2020 to 2022 MSFT file, with no download | correct | ticker-only key: derivation |
| review-1.json | `items[4].widget.options[1].text` | A fresh 2018 to 2023 download | correct | ticker-only key: derivation |
| review-1.json | `items[4].widget.options[1].why` | The cache finds `MSFT.csv` and returns it before the network is asked. Dates are not in... | correct | ticker-only key: derivation |
| review-1.json | `items[4].widget.options[2].text` | An error, because the file starts in 2020 | correct | ticker-only key: derivation |
| review-1.json | `items[4].widget.options[2].why` | Nothing compares the dates: the file name matched, so it is served silently. | correct | ticker-only key: derivation |
| review-1.json | `items[4].feedback.correct` | A stale file answers a wider question. | correct | ticker-only key: derivation |
| review-1.json | `items[4].feedback.generic` | Not quite right. Ask what the file name holds. | correct | ticker-only key: derivation |
| review-1.json | `items[4].explain.text` | Keyed by ticker alone, `MSFT.csv` answers every MSFT request with the range cached firs... | correct | ticker-only key: derivation |
| review-1.json | `items[5].prose` | A signal of −0.25 with `max_units = 8_000`. The engine holds 1,000 shares. | correct | script check rev1.order |
| review-1.json | `items[5].question` | What order does it send? Give a sale as a negative number. | correct | script check rev1.order |
| review-1.json | `items[5].widget.answer` | -3000 | correct | script check rev1.order |
| review-1.json | `items[5].widget.accept` | −3,000: target −2,000 minus the 1,000 held. | correct | script check rev1.order |
| review-1.json | `items[5].widget.wrong[0].value` | -2000 | correct | script check rev1.order |
| review-1.json | `items[5].widget.wrong[1].value` | -1000 | correct | script check rev1.order |
| review-1.json | `items[5].widget.wrong[2].value` | 3000 | correct | script check rev1.order |
| review-1.json | `items[5].feedback.correct` | Sell 3,000: close the long and open a 2,000 short. | correct | script check rev1.order |
| review-1.json | `items[5].feedback.generic` | Not quite right. Find the target, then subtract the holding. | correct | script check rev1.order |
| review-1.json | `items[5].feedback.byKey.target` | −2,000 is the target. The 1,000 long must be sold too. | correct | script check rev1.order |
| review-1.json | `items[5].feedback.byKey.add` | You added the holding to the target. Subtract it. | correct | script check rev1.order |
| review-1.json | `items[5].feedback.byKey.sign` | The target is −2,000 and the engine holds +1,000, so the order is −2,000 − 1,000 = −3,0... | correct | script check rev1.order |
| review-1.json | `items[5].explain.text` | The target is $-0.25 \times 8{,}000 = -2{,}000$ shares. The order is $-2{,}000 - 1{,}00... | correct | script check rev1.order |
| review-1.json | `items[6].prose` | A desk adds a rule: halve every position on days when the market's volatility is above ... | correct | restates l3 s8 |
| review-1.json | `items[6].question` | Where does the rule belong? | correct | restates l3 s8 |
| review-1.json | `items[6].widget.options[0].text` | In the target layer, between the signal and the order | correct | restates l3 s8 |
| review-1.json | `items[6].widget.options[1].text` | Inside `momentum_signal` | correct | restates l3 s8 |
| review-1.json | `items[6].widget.options[1].why` | That mixes a risk rule into research's opinion. The research log would then show a view... | correct | restates l3 s8 |
| review-1.json | `items[6].widget.options[2].text` | In `orders_from_targets`, by halving each order | correct | restates l3 s8 |
| review-1.json | `items[6].widget.options[2].why` | Halving orders does not halve the holding: over several days the position still reaches... | correct | restates l3 s8 |
| review-1.json | `items[6].feedback.correct` | Sizing and limits edit the target. | correct | restates l3 s8 |
| review-1.json | `items[6].feedback.generic` | Not quite right. Ask which layer says how much we hold. | correct | restates l3 s8 |
| review-1.json | `items[6].explain.text` | A rule about how much to hold edits the target. The signal stays research's view, and t... | correct | restates l3 s8 |
| review-1.json | `items[7].prose` | A flat account with £12,000 cash sells short 150 shares at £40.00 with a £1.50 fee. The... | correct | script check rev1.short, rev1.short.fill |
| review-1.json | `items[7].question` | What is the closing equity, in £? | correct | script check rev1.short, rev1.short.fill |
| review-1.json | `items[7].widget.answer` | 12118.5 | correct | script check rev1.short, rev1.short.fill |
| review-1.json | `items[7].widget.accept` | £12,118.50: cash 17,998.50 minus 150 × 39.20. | correct | script check rev1.short, rev1.short.fill |
| review-1.json | `items[7].widget.wrong[0].value` | 17998.5 | correct | script check rev1.short, rev1.short.fill |
| review-1.json | `items[7].widget.wrong[1].value` | 23878.5 | correct | script check rev1.short, rev1.short.fill |
| review-1.json | `items[7].widget.wrong[2].value` | 11998.5 | correct | script check rev1.short, rev1.short.fill |
| review-1.json | `items[7].feedback.correct` | £12,118.50: the 80p fall made the short £120, less the fee. | correct | script check rev1.short, rev1.short.fill |
| review-1.json | `items[7].feedback.generic` | Not quite right. Cash = 12,000 + 6,000 − 1.50; then add −150 × 39.20. | correct | script check rev1.short, rev1.short.fill |
| review-1.json | `items[7].feedback.byKey.cash` | That is the cash alone. The account owes 150 shares, worth −£5,880 at the close. | correct | script check rev1.short, rev1.short.fill |
| review-1.json | `items[7].feedback.byKey.long` | You added the shares owed to the cash. A short owes 150 shares, so they count as −£5,880. | correct | script check rev1.short, rev1.short.fill |
| review-1.json | `items[7].feedback.byKey.fill` | That marks at the fill price. The day's equity uses the close, £39.20. | correct | script check rev1.short, rev1.short.fill |
| review-1.json | `items[7].explain.text` | Cash rises to £17,998.50 and shares go to −150. At £39.20 the shares owed are worth −£5... | correct | script check rev1.short, rev1.short.fill |
| review-1.json | `items[8].prose` | An engine's equity curve tracks the broker's closely, but sits £3 higher after every tr... | correct | restates l4 s9 |
| review-1.json | `items[8].question` | Which line of `Portfolio.fill` is the likeliest culprit? | correct | restates l4 s9 |
| review-1.json | `items[8].widget.options[0].text` | `self.cash -= qty * price`, with the cost left out | correct | restates l4 s9 |
| review-1.json | `items[8].widget.options[1].text` | `self.cash += qty * price + cost` | correct | restates l4 s9 |
| review-1.json | `items[8].widget.options[1].why` | A wrong sign on the trade would move cash by twice the trade's value, thousands of poun... | correct | restates l4 s9 |
| review-1.json | `items[8].widget.options[2].text` | `self.shares += qty` | correct | restates l4 s9 |
| review-1.json | `items[8].widget.options[2].why` | A wrong share count would show up as P&L that follows the price, not a steady £3 a trade. | correct | restates l4 s9 |
| review-1.json | `items[8].widget.options[3].text` | `return self.cash + self.shares * price` | correct | restates l4 s9 |
| review-1.json | `items[8].widget.options[3].why` | Marking is the same with or without fees. The gap appears only when a trade happens. | correct | restates l4 s9 |
| review-1.json | `items[8].feedback.correct` | The cost never reaches cash. | correct | restates l4 s9 |
| review-1.json | `items[8].feedback.generic` | Not quite right. The gap is exactly one fee per trade. | correct | restates l4 s9 |
| review-1.json | `items[8].explain.text` | A gap of exactly one fee per trade means the cost is computed but never taken from cash... | correct | restates l4 s9 |
| homework-1.json | `items[0].prose` | Join the level's pieces into one engine. At each bar, `decide` sees bars 0 to $t$ and r... | correct | page grader exit 0; mutants first fail test 2; script check hw1.trades, hw1.fee: 14 trades, £14 |
| homework-1.json | `items[0].question` | Complete `run_loop_with_portfolio(bars, decide, cash0, fee=0.0)`. | correct | page grader exit 0; mutants first fail test 2; script check hw1.trades, hw1.fee: 14 trades, £14 |
| homework-1.json | `items[0].widget.solution` | model solution passes every hidden test; the starter fails | correct | page grader exit 0; mutants first fail test 2; script check hw1.trades, hw1.fee: 14 trades, £14 |
| homework-1.json | `items[0].widget.how` | Check runs 8 hidden tests. `hand_bars()` runs with the up-day rule, with and without a ... | correct | page grader exit 0; mutants first fail test 2; script check hw1.trades, hw1.fee: 14 trades, £14 |
| homework-1.json | `items[0].feedback.correct` | The level's engine: 14 trades on `make_bars(60)`, each £1 dearer with the fee. | correct | page grader exit 0; mutants first fail test 2; script check hw1.trades, hw1.fee: 14 trades, £14 |
| homework-1.json | `items[0].feedback.generic` | Not quite right. Each bar: target from `decide(bars.iloc[: t + 1])`, order = target − s... | correct | page grader exit 0; mutants first fail test 2; script check hw1.trades, hw1.fee: 14 trades, £14 |
| homework-1.json | `items[0].feedback.byKey.test-2` | With a fee, only bars that trade pay it, and each bar is marked after its fill. Days wi... | correct | page grader exit 0; mutants first fail test 2; script check hw1.trades, hw1.fee: 14 trades, £14 |
| homework-1.json | `items[0].explain.text` | Each bar does four things in order: decide on the history, compute the order, fill and ... | correct | page grader exit 0; mutants first fail test 2; script check hw1.trades, hw1.fee: 14 trades, £14 |
| homework-1.json | `items[1].prose` | Some problems `validate_bars` finds can be repaired safely. Sort by date with a stable ... | correct | page grader exit 0; script check mut.hw1.repair.t4/t7/t9; the lone-gap repair reads the next close and is run once before the loop, as stated |
| homework-1.json | `items[1].question` | Complete `validate_and_repair(df)`. | correct | page grader exit 0; script check mut.hw1.repair.t4/t7/t9; the lone-gap repair reads the next close and is run once before the loop, as stated |
| homework-1.json | `items[1].widget.solution` | model solution passes every hidden test; the starter fails | correct | page grader exit 0; script check mut.hw1.repair.t4/t7/t9; the lone-gap repair reads the next close and is run once before the loop, as stated |
| homework-1.json | `items[1].widget.how` | Check runs 10 hidden tests on `messy(...)`, which is already defined. It makes copies o... | correct | page grader exit 0; script check mut.hw1.repair.t4/t7/t9; the lone-gap repair reads the next close and is run once before the loop, as stated |
| homework-1.json | `items[1].feedback.correct` | Three repairs, each recorded, and the input untouched. | correct | page grader exit 0; script check mut.hw1.repair.t4/t7/t9; the lone-gap repair reads the next close and is run once before the loop, as stated |
| homework-1.json | `items[1].feedback.generic` | Not quite right. Sort stably, drop duplicates with `keep="last"`, then fill only closes... | correct | page grader exit 0; script check mut.hw1.repair.t4/t7/t9; the lone-gap repair reads the next close and is run once before the loop, as stated |
| homework-1.json | `items[1].feedback.byKey.test-4` | The repeated date kept the wrong row. Sort with `kind="stable"` and use `duplicated(kee... | correct | page grader exit 0; script check mut.hw1.repair.t4/t7/t9; the lone-gap repair reads the next close and is run once before the loop, as stated |
| homework-1.json | `items[1].feedback.byKey.test-7` | A run of two missing closes was filled. Only a lone gap may be filled; a longer one sta... | correct | page grader exit 0; script check mut.hw1.repair.t4/t7/t9; the lone-gap repair reads the next close and is run once before the loop, as stated |
| homework-1.json | `items[1].feedback.byKey.test-9` | The input frame changed. Work on `df.copy()`. | correct | page grader exit 0; script check mut.hw1.repair.t4/t7/t9; the lone-gap repair reads the next close and is run once before the loop, as stated |
| homework-1.json | `items[1].explain.text` | Each repair is safe only within limits: a stable sort keeps the later print later, and ... | correct | page grader exit 0; script check mut.hw1.repair.t4/t7/t9; the lone-gap repair reads the next close and is run once before the loop, as stated |
| homework-1.json | `items[2].prose` | You are writing the engine's README. It describes what happens on one bar of the event ... | correct | restates l3 s2 and l5 |
| homework-1.json | `items[2].question` | Put the steps in order. | correct | restates l3 s2 and l5 |
| homework-1.json | `items[2].widget.lines[0].text` | Receive bar $t$ and append it to the history | correct | restates l3 s2 and l5 |
| homework-1.json | `items[2].widget.lines[1].text` | Call `decide(bars.iloc[: t + 1])` for the signal | correct | restates l3 s2 and l5 |
| homework-1.json | `items[2].widget.lines[2].text` | Size the signal into a target in whole shares, with limits | correct | restates l3 s2 and l5 |
| homework-1.json | `items[2].widget.lines[3].text` | Order = target − shares held | correct | restates l3 s2 and l5 |
| homework-1.json | `items[2].widget.lines[4].text` | Fill the order and pay its cost (at the next open, from lesson 5) | correct | restates l3 s2 and l5 |
| homework-1.json | `items[2].widget.lines[5].text` | Update cash and shares, then mark equity at the close | correct | restates l3 s2 and l5 |
| homework-1.json | `items[2].widget.answer` | ["s1", "s2", "s3", "s4", "s5", "s6"] | correct | restates l3 s2 and l5 |
| homework-1.json | `items[2].feedback.correct` | Bar, signal, target, order, fill, mark. | correct | restates l3 s2 and l5 |
| homework-1.json | `items[2].feedback.generic` | Not quite right. Each step needs the output of the one before. | correct | restates l3 s2 and l5 |
| homework-1.json | `items[2].explain.text` | Nothing can decide before the bar exists, size before there is a signal, or trade befor... | correct | restates l3 s2 and l5 |
| homework-1.json | `items[3].prose` | `max_units = 5_000`. Signals over seven days, starting flat: NaN, NaN, 0.4, 0.4, −0.6, ... | correct | script check hw1.traded, hw1.traded.noclip; noflip 17,000 |
| homework-1.json | `items[3].question` | How many shares are traded in total, buys and sales together? | correct | script check hw1.traded, hw1.traded.noclip; noflip 17,000 |
| homework-1.json | `items[3].widget.answer` | 20000 | correct | script check hw1.traded, hw1.traded.noclip; noflip 17,000 |
| homework-1.json | `items[3].widget.accept` | 20,000: targets 0, 0, 2,000, 2,000, −3,000, 5,000, 0; orders 2,000, −5,000, +8,000, −5,... | correct | script check hw1.traded, hw1.traded.noclip; noflip 17,000 |
| homework-1.json | `items[3].widget.wrong[0].value` | 23000 | correct | script check hw1.traded, hw1.traded.noclip; noflip 17,000 |
| homework-1.json | `items[3].widget.wrong[1].value` | 0 | correct | script check hw1.traded, hw1.traded.noclip; noflip 17,000 |
| homework-1.json | `items[3].widget.wrong[2].value` | 17000 | correct | script check hw1.traded, hw1.traded.noclip; noflip 17,000 |
| homework-1.json | `items[3].feedback.correct` | 20,000 shares across four orders. | correct | script check hw1.traded, hw1.traded.noclip; noflip 17,000 |
| homework-1.json | `items[3].feedback.generic` | Not quite right. Turn each signal into a target (NaN is 0, cap at ±1), then add the siz... | correct | script check hw1.traded, hw1.traded.noclip; noflip 17,000 |
| homework-1.json | `items[3].feedback.byKey.noclip` | You sized 1.3 as 6,500 shares. The target is capped at 5,000. | correct | script check hw1.traded, hw1.traded.noclip; noflip 17,000 |
| homework-1.json | `items[3].feedback.byKey.signed` | That adds the orders with their signs, which gives the final holding of 0. | correct | script check hw1.traded, hw1.traded.noclip; noflip 17,000 |
| homework-1.json | `items[3].feedback.byKey.noflip` | A move from −3,000 to +5,000 is a buy of 8,000, not 5,000. | correct | script check hw1.traded, hw1.traded.noclip; noflip 17,000 |
| homework-1.json | `items[3].explain.text` | The targets are 0, 0, 2,000, 2,000, −3,000, 5,000 and 0, with 1.3 capped at 5,000. The ... | correct | script check hw1.traded, hw1.traded.noclip; noflip 17,000 |
| homework-1.json | `items[4].prose` | Six columns a colleague computed from `close` for a daily rule. | correct | script check hw1.peek.nine; full-sample mean and sd read every bar |
| homework-1.json | `items[4].question` | Which use data from after bar $t$ in their value at bar $t$? Select all that apply. | correct | script check hw1.peek.nine; full-sample mean and sd read every bar |
| homework-1.json | `items[4].widget.options[0].text` | `close.rolling(20, center=True).mean()` | correct | script check hw1.peek.nine; full-sample mean and sd read every bar |
| homework-1.json | `items[4].widget.options[1].text` | `close.pct_change().shift(-1)` | correct | script check hw1.peek.nine; full-sample mean and sd read every bar |
| homework-1.json | `items[4].widget.options[2].text` | `(close - close.mean()) / close.std()` | correct | script check hw1.peek.nine; full-sample mean and sd read every bar |
| homework-1.json | `items[4].widget.options[3].text` | `close.ewm(span=10).mean()` | correct | script check hw1.peek.nine; full-sample mean and sd read every bar |
| homework-1.json | `items[4].widget.options[3].why` | An exponential average weights bars 0 to $t$ only. It looks back. | correct | script check hw1.peek.nine; full-sample mean and sd read every bar |
| homework-1.json | `items[4].widget.options[4].text` | `close.pct_change(5)` | correct | script check hw1.peek.nine; full-sample mean and sd read every bar |
| homework-1.json | `items[4].widget.options[4].why` | The 5-day return ends at bar $t$. It is the signal you built. | correct | script check hw1.peek.nine; full-sample mean and sd read every bar |
| homework-1.json | `items[4].widget.options[5].text` | `close.expanding().max()` | correct | script check hw1.peek.nine; full-sample mean and sd read every bar |
| homework-1.json | `items[4].widget.options[5].why` | The running maximum covers bars 0 to $t$, everything so far and nothing after. | correct | script check hw1.peek.nine; full-sample mean and sd read every bar |
| homework-1.json | `items[4].feedback.correct` | A centred window, a negative shift and a full-sample statistic. | correct | script check hw1.peek.nine; full-sample mean and sd read every bar |
| homework-1.json | `items[4].feedback.generic` | Not quite right. For each column, ask whether bar $t$'s value could change if a later b... | correct | script check hw1.peek.nine; full-sample mean and sd read every bar |
| homework-1.json | `items[4].explain.text` | The centred window reads nine bars ahead and `shift(-1)` reads one. The z-score uses th... | correct | script check hw1.peek.nine; full-sample mean and sd read every bar |
| homework-1.json | `items[5].prose` | A £25,000 account. Day 1: buy 300 shares at £40.20, £2 fee; close £40.50. Day 2: sell 5... | correct | script check hw1.ledger, hw1.ledger.fill; long 33,436 + 8,120 |
| homework-1.json | `items[5].question` | What is the equity at the end of day 2, in £? | correct | script check hw1.ledger, hw1.ledger.fill; long 33,436 + 8,120 |
| homework-1.json | `items[5].widget.answer` | 25316 | correct | script check hw1.ledger, hw1.ledger.fill; long 33,436 + 8,120 |
| homework-1.json | `items[5].widget.accept` | £25,316.00: cash 33,436 and −200 shares at £40.60. | correct | script check hw1.ledger, hw1.ledger.fill; long 33,436 + 8,120 |
| homework-1.json | `items[5].widget.wrong[0].value` | 33436 | correct | script check hw1.ledger, hw1.ledger.fill; long 33,436 + 8,120 |
| homework-1.json | `items[5].widget.wrong[1].value` | 25236 | correct | script check hw1.ledger, hw1.ledger.fill; long 33,436 + 8,120 |
| homework-1.json | `items[5].widget.wrong[2].value` | 41556 | correct | script check hw1.ledger, hw1.ledger.fill; long 33,436 + 8,120 |
| homework-1.json | `items[5].feedback.correct` | £25,316: the sale crossed through zero into a 200-share short. | correct | script check hw1.ledger, hw1.ledger.fill; long 33,436 + 8,120 |
| homework-1.json | `items[5].feedback.generic` | Not quite right. Day 1 cash 12,938; day 2 adds 20,500 and takes the £2 fee, and shares ... | correct | script check hw1.ledger, hw1.ledger.fill; long 33,436 + 8,120 |
| homework-1.json | `items[5].feedback.byKey.cash` | That is the cash. The account is short 200 shares, worth −£8,120 at the close. | correct | script check hw1.ledger, hw1.ledger.fill; long 33,436 + 8,120 |
| homework-1.json | `items[5].feedback.byKey.fill` | That marks the short at the fill price, £41.00. Use the close, £40.60. | correct | script check hw1.ledger, hw1.ledger.fill; long 33,436 + 8,120 |
| homework-1.json | `items[5].feedback.byKey.long` | You added the 200 shares instead of subtracting them: the account owes them. | correct | script check hw1.ledger, hw1.ledger.fill; long 33,436 + 8,120 |
| homework-1.json | `items[5].explain.text` | Day 1 cash: 25,000 − 12,060 − 2 = 12,938. Day 2 cash: 12,938 + 20,500 − 2 = 33,436, wit... | correct | script check hw1.ledger, hw1.ledger.fill; long 33,436 + 8,120 |
| homework-1.json | `items[6].prompt` | A colleague's notebook computes positions with ```python pos = (df["close"].pct_change(... | correct | script check hw1.longform.below1 (0.60 on make_bars()), hw1.longform.cut; Chan, Quantitative Trading ch. 3 (look-ahead bias) |
| homework-1.json | `items[6].model` | **What is wrong.** `df["close"].pct_change().shift(-1)` at row $t$ is the return from $... | correct | script check hw1.longform.below1 (0.60 on make_bars()), hw1.longform.cut; Chan, Quantitative Trading ch. 3 (look-ahead bias) |
| homework-1.json | `items[6].rubric[0].text` | Says that `shift(-1)` puts tomorrow's return into today's position: the rule trades on ... | correct | script check hw1.longform.below1 (0.60 on make_bars()), hw1.longform.cut; Chan, Quantitative Trading ch. 3 (look-ahead bias) |
| homework-1.json | `items[6].rubric[1].text` | Treats a Sharpe of 9 for a simple daily rule as a sign of a bug, not of skill | correct | script check hw1.longform.below1 (0.60 on make_bars()), hw1.longform.cut; Chan, Quantitative Trading ch. 3 (look-ahead bias) |
| homework-1.json | `items[6].rubric[2].text` | Places the bug in the signal layer and says the other layers only pass it on | correct | script check hw1.longform.below1 (0.60 on make_bars()), hw1.longform.cut; Chan, Quantitative Trading ch. 3 (look-ahead bias) |
| homework-1.json | `items[6].rubric[3].text` | Names an agreement test against the event loop, or a truncation test, that would fail o... | correct | script check hw1.longform.below1 (0.60 on make_bars()), hw1.longform.cut; Chan, Quantitative Trading ch. 3 (look-ahead bias) |
| homework-1.json | `items[6].rubric[4].text` | Gives a README sentence stating that positions use only bars up to $t$ and naming the test | correct | script check hw1.longform.below1 (0.60 on make_bars()), hw1.longform.cut; Chan, Quantitative Trading ch. 3 (look-ahead bias) |
| homework-1.json | `items[6].rubric[5].text` | Gives the corrected code, with the position applied to the next day's return | correct | script check hw1.longform.below1 (0.60 on make_bars()), hw1.longform.cut; Chan, Quantitative Trading ch. 3 (look-ahead bias) |
| homework-1.json | `items[7].prose` | Your dated cache writes `AAPL_2019-01-02_2023-10-31.csv`. A colleague's `fetch` now tak... | correct | restates l2 s7 |
| homework-1.json | `items[7].question` | What should change? | correct | restates l2 s7 |
| homework-1.json | `items[7].widget.options[0].text` | Add the interval to the key, so daily and hourly bars get separate files | correct | restates l2 s7 |
| homework-1.json | `items[7].widget.options[1].text` | Nothing: ticker and dates already identify the data | correct | restates l2 s7 |
| homework-1.json | `items[7].widget.options[1].why` | The same ticker and dates return different bars at a different interval. A key must nam... | correct | restates l2 s7 |
| homework-1.json | `items[7].widget.options[2].text` | Add today's date to the key | correct | restates l2 s7 |
| homework-1.json | `items[7].widget.options[2].why` | Then no later run finds its file, and the cache never hits. | correct | restates l2 s7 |
| homework-1.json | `items[7].widget.options[3].text` | Clear the cache before every run | correct | restates l2 s7 |
| homework-1.json | `items[7].widget.options[3].why` | That throws the cache away and brings back the rate limits. | correct | restates l2 s7 |
| homework-1.json | `items[7].feedback.correct` | Every input that changes the data goes in the key. | correct | restates l2 s7 |
| homework-1.json | `items[7].feedback.generic` | Not quite right. Ask what makes two requests return different prices. | correct | restates l2 s7 |
| homework-1.json | `items[7].explain.text` | Hourly bars for the same dates are a different frame, with several rows a day instead o... | correct | restates l2 s7 |
| homework-1.json | `items[8].prose` | A breakout rule watches a channel: the highest and lowest of the $n$ closes before toda... | correct | page grader exit 0 with 8 authored mutants on tests 1, 2, 3, 9, 12 to 15; script check hw1.breakout.hand, hw1.breakout.t14 |
| homework-1.json | `items[8].question` | Write `breakout_loop(close, n)`, `breakout_vector(close, n)` and `agree(loop_fn, vector... | correct | page grader exit 0 with 8 authored mutants on tests 1, 2, 3, 9, 12 to 15; script check hw1.breakout.hand, hw1.breakout.t14 |
| homework-1.json | `items[8].widget.solution` | model solution passes every hidden test; the starter fails | correct | page grader exit 0 with 8 authored mutants on tests 1, 2, 3, 9, 12 to 15; script check hw1.breakout.hand, hw1.breakout.t14 |
| homework-1.json | `items[8].widget.how` | Check runs 15 hidden tests on all three functions, including `agree` on pairs of functi... | correct | page grader exit 0 with 8 authored mutants on tests 1, 2, 3, 9, 12 to 15; script check hw1.breakout.hand, hw1.breakout.t14 |
| homework-1.json | `items[8].feedback.correct` | Both engines agree, neither reads ahead, and `agree` catches the ones that drift. | correct | page grader exit 0 with 8 authored mutants on tests 1, 2, 3, 9, 12 to 15; script check hw1.breakout.hand, hw1.breakout.t14 |
| homework-1.json | `items[8].feedback.generic` | Not quite right. Check the first failing test. | correct | page grader exit 0 with 8 authored mutants on tests 1, 2, 3, 9, 12 to 15; script check hw1.breakout.hand, hw1.breakout.t14 |
| homework-1.json | `items[8].feedback.byKey.test-1` | Test 1 is the hand series through the loop. Each bar may read only closes up to itself.... | correct | page grader exit 0 with 8 authored mutants on tests 1, 2, 3, 9, 12 to 15; script check hw1.breakout.hand, hw1.breakout.t14 |
| homework-1.json | `items[8].feedback.byKey.test-2` | Test 2 is the hand series through the vector version. Look for a window that reaches fo... | correct | page grader exit 0 with 8 authored mutants on tests 1, 2, 3, 9, 12 to 15; script check hw1.breakout.hand, hw1.breakout.t14 |
| homework-1.json | `items[8].feedback.byKey.test-3` | Test 3 has closes equal to the channel's edge. Equal is not above or below, so the targ... | correct | page grader exit 0 with 8 authored mutants on tests 1, 2, 3, 9, 12 to 15; script check hw1.breakout.hand, hw1.breakout.t14 |
| homework-1.json | `items[8].feedback.byKey.test-9` | Test 9 found a Python loop in `breakout_vector`, or a call to a function that has one. | correct | page grader exit 0 with 8 authored mutants on tests 1, 2, 3, 9, 12 to 15; script check hw1.breakout.hand, hw1.breakout.t14 |
| homework-1.json | `items[8].feedback.byKey.test-12` | Test 12 gave `agree` lists of different lengths. `zip` stops at the shorter one, so com... | correct | page grader exit 0 with 8 authored mutants on tests 1, 2, 3, 9, 12 to 15; script check hw1.breakout.hand, hw1.breakout.t14 |
| homework-1.json | `items[8].feedback.byKey.test-13` | Test 13 gave `agree` lists that differ by $10^{-12}$. Compare within 1e-9, not with `==`. | correct | page grader exit 0 with 8 authored mutants on tests 1, 2, 3, 9, 12 to 15; script check hw1.breakout.hand, hw1.breakout.t14 |
| homework-1.json | `items[8].feedback.byKey.test-14` | Test 14 gave `agree` lists that differ by $5 \times 10^{-9}$. A default `np.allclose` t... | correct | page grader exit 0 with 8 authored mutants on tests 1, 2, 3, 9, 12 to 15; script check hw1.breakout.hand, hw1.breakout.t14 |
| homework-1.json | `items[8].feedback.byKey.test-15` | Test 15 found a helper of the checker in your code, such as `_ref`. Write both engines ... | correct | page grader exit 0 with 8 authored mutants on tests 1, 2, 3, 9, 12 to 15; script check hw1.breakout.hand, hw1.breakout.t14 |
| homework-1.json | `items[8].explain.text` | The loop books the day's return before it updates the target, so a signal only earns th... | correct | page grader exit 0 with 8 authored mutants on tests 1, 2, 3, 9, 12 to 15; script check hw1.breakout.hand, hw1.breakout.t14 |
| l5-next-open.json | `objectives[0]` | Fill orders at a price the strategy could really have got. | correct | fill timing: an order decided at close t first trades at open t+1 (Harris, Trading and Exchanges ch. 4 to 6 and 21; Chan, Quantitative Trading ch. 3 (look-ahead bias)) |
| l5-next-open.json | `objectives[1]` | Explain why a same-bar fill turns a weak edge into a Sharpe of 20. | correct | fill timing: an order decided at close t first trades at open t+1 (Harris, Trading and Exchanges ch. 4 to 6 and 21; Chan, Quantitative Trading ch. 3 (look-ahead bias)) |
| l5-next-open.json | `screens[0].prose` | A rule on `make_bars()`, the course's five years of seeded bars. Each day it holds +1 u... | correct | script check l5.leak, l5.honest, l5.25x, l5.221 (day 0 flat); fresh seeds l5.fresh.leak |
| l5-next-open.json | `screens[0].question` | Why does it do so well? | correct | script check l5.leak, l5.honest, l5.25x, l5.221 (day 0 flat); fresh seeds l5.fresh.leak |
| l5-next-open.json | `screens[0].widget.options[0].text` | It earns day $t$'s move with a position chosen from day $t$'s close. | correct | script check l5.leak, l5.honest, l5.25x, l5.221 (day 0 flat); fresh seeds l5.fresh.leak |
| l5-next-open.json | `screens[0].widget.options[1].text` | The planted momentum in `make_bars()` is a strong edge. | correct | script check l5.leak, l5.honest, l5.25x, l5.221 (day 0 flat); fresh seeds l5.fresh.leak |
| l5-next-open.json | `screens[0].widget.options[1].why` | You credited the planted edge. It is small: the dashed line, the same rule a bar later,... | correct | script check l5.leak, l5.honest, l5.25x, l5.221 (day 0 flat); fresh seeds l5.fresh.leak |
| l5-next-open.json | `screens[0].widget.options[2].text` | No costs are charged. | correct | script check l5.leak, l5.honest, l5.25x, l5.221 (day 0 flat); fresh seeds l5.fresh.leak |
| l5-next-open.json | `screens[0].widget.options[2].why` | You blamed the missing costs. Costs shrink an edge, but the dashed line is cost-free to... | correct | script check l5.leak, l5.honest, l5.25x, l5.221 (day 0 flat); fresh seeds l5.fresh.leak |
| l5-next-open.json | `screens[0].widget.options[3].text` | Five years is too short a sample to trust. | correct | script check l5.leak, l5.honest, l5.25x, l5.221 (day 0 flat); fresh seeds l5.fresh.leak |
| l5-next-open.json | `screens[0].widget.options[3].why` | You blamed the sample length. A short sample makes a Sharpe noisy, not 25 times too big. | correct | script check l5.leak, l5.honest, l5.25x, l5.221 (day 0 flat); fresh seeds l5.fresh.leak |
| l5-next-open.json | `screens[0].hints[0].text` | When is $r_t$ known? | correct | script check l5.leak, l5.honest, l5.25x, l5.221 (day 0 flat); fresh seeds l5.fresh.leak |
| l5-next-open.json | `screens[0].hints[1].text` | $r_t$ is the move from yesterday's close to today's close. | correct | script check l5.leak, l5.honest, l5.25x, l5.221 (day 0 flat); fresh seeds l5.fresh.leak |
| l5-next-open.json | `screens[0].hints[2].text` | To earn $r_t$ you must already hold the share at yesterday's close. The rule only decid... | correct | script check l5.leak, l5.honest, l5.25x, l5.221 (day 0 flat); fresh seeds l5.fresh.leak |
| l5-next-open.json | `screens[0].feedback.correct` | The rule earns a move it could only see after the move was over. | correct | script check l5.leak, l5.honest, l5.25x, l5.221 (day 0 flat); fresh seeds l5.fresh.leak |
| l5-next-open.json | `screens[0].feedback.generic` | Not quite right. Ask when the position for day $t$ is chosen, and which move it earns. | correct | script check l5.leak, l5.honest, l5.25x, l5.221 (day 0 flat); fresh seeds l5.fresh.leak |
| l5-next-open.json | `screens[0].explain.text` | To earn $r_t$ the position must be on from yesterday's close. The rule learns the sign ... | correct | script check l5.leak, l5.honest, l5.25x, l5.221 (day 0 flat); fresh seeds l5.fresh.leak |
| l5-next-open.json | `screens[1].prose` | The honest rule decides at the close and trades after. A close-to-close backtest fills ... | correct | script check l5.s1.nx, l5.s1.cc, l5.s1.key, l5.s1.monotone; fresh seeds l5.fresh.nextopen |
| l5-next-open.json | `screens[1].question` | Set the share back to 0.5, as in `make_bars()`. What Sharpe does the next-open fill keep? | correct | script check l5.s1.nx, l5.s1.cc, l5.s1.key, l5.s1.monotone; fresh seeds l5.fresh.nextopen |
| l5-next-open.json | `screens[1].widget.answer` | 0.57 | correct | script check l5.s1.nx, l5.s1.cc, l5.s1.key, l5.s1.monotone; fresh seeds l5.fresh.nextopen |
| l5-next-open.json | `screens[1].widget.accept` | 0.57 (0.5656 to four places), against 0.82 at the signal's close. | correct | script check l5.s1.nx, l5.s1.cc, l5.s1.key, l5.s1.monotone; fresh seeds l5.fresh.nextopen |
| l5-next-open.json | `screens[1].widget.wrong[0].value` | 0.82 | correct | script check l5.s1.nx, l5.s1.cc, l5.s1.key, l5.s1.monotone; fresh seeds l5.fresh.nextopen |
| l5-next-open.json | `screens[1].widget.wrong[1].value` | 20.38 | correct | script check l5.s1.nx, l5.s1.cc, l5.s1.key, l5.s1.monotone; fresh seeds l5.fresh.nextopen |
| l5-next-open.json | `screens[1].hints[0].text` | Read the right-hand bar with the slider at 0.5. | correct | script check l5.s1.nx, l5.s1.cc, l5.s1.key, l5.s1.monotone; fresh seeds l5.fresh.nextopen |
| l5-next-open.json | `screens[1].feedback.correct` | At 0.5 the next-open fill keeps 0.57 of the 0.82. | correct | script check l5.s1.nx, l5.s1.cc, l5.s1.key, l5.s1.monotone; fresh seeds l5.fresh.nextopen |
| l5-next-open.json | `screens[1].feedback.generic` | Not quite right. Read the next-open bar, the right-hand one, at an overnight share of 0.5. | correct | script check l5.s1.nx, l5.s1.cc, l5.s1.key, l5.s1.monotone; fresh seeds l5.fresh.nextopen |
| l5-next-open.json | `screens[1].feedback.byKey.close` | You read the close bar. That fill trades at the very price the signal read, which a rea... | correct | script check l5.s1.nx, l5.s1.cc, l5.s1.key, l5.s1.monotone; fresh seeds l5.fresh.nextopen |
| l5-next-open.json | `screens[1].feedback.byKey.leak` | That is the same-bar rule from the last screen, not either honest fill. | correct | script check l5.s1.nx, l5.s1.cc, l5.s1.key, l5.s1.monotone; fresh seeds l5.fresh.nextopen |
| l5-next-open.json | `screens[1].explain.text` | By the next open, the price has already moved part of the way to the next close. A next... | correct | script check l5.s1.nx, l5.s1.cc, l5.s1.key, l5.s1.monotone; fresh seeds l5.fresh.nextopen |
| l5-next-open.json | `screens[2].prose` | A fill must happen at a price that exists after the order does. Here are three days of ... | correct | first price printed after Monday's close is Tuesday's open |
| l5-next-open.json | `screens[2].question` | Monday's close gives a buy signal. Tap the first price the order can fill at. | correct | first price printed after Monday's close is Tuesday's open |
| l5-next-open.json | `screens[2].widget.answer` | ["r1c1"] | correct | first price printed after Monday's close is Tuesday's open |
| l5-next-open.json | `screens[2].hints[0].text` | The signal exists only once Monday's close has printed. | correct | first price printed after Monday's close is Tuesday's open |
| l5-next-open.json | `screens[2].hints[1].text` | Which price is the first one after Monday's close? | correct | first price printed after Monday's close is Tuesday's open |
| l5-next-open.json | `screens[2].hints[2].text` | Monday's close is gone by the time the signal exists. Tuesday's open is next. | correct | first price printed after Monday's close is Tuesday's open |
| l5-next-open.json | `screens[2].feedback.correct` | Tuesday's open, £101.10, is the first price after the signal. | correct | first price printed after Monday's close is Tuesday's open |
| l5-next-open.json | `screens[2].feedback.generic` | Not quite right. Find the first price printed after Monday's close. | correct | first price printed after Monday's close is Tuesday's open |
| l5-next-open.json | `screens[2].feedback.byKey.r0c2` | You filled at Monday's close, the price the signal read. Once the close has printed, no... | correct | first price printed after Monday's close is Tuesday's open |
| l5-next-open.json | `screens[2].feedback.byKey.r0c1` | Monday's open came before the signal. An order cannot fill before it exists. | correct | first price printed after Monday's close is Tuesday's open |
| l5-next-open.json | `screens[2].feedback.byKey.r1c2` | Tuesday's close is a whole day late. Tuesday's open comes first. | correct | first price printed after Monday's close is Tuesday's open |
| l5-next-open.json | `screens[2].feedback.byKey.r2c1` | Wednesday's open is two bars late. Tuesday's open comes first. | correct | first price printed after Monday's close is Tuesday's open |
| l5-next-open.json | `screens[2].feedback.byKey.r2c2` | Wednesday's close is two bars late. Tuesday's open comes first. | correct | first price printed after Monday's close is Tuesday's open |
| l5-next-open.json | `screens[2].explain.text` | Our engine **fills at the next open**: an order decided at the close of bar $t$ trades ... | correct | first price printed after Monday's close is Tuesday's open |
| l5-next-open.json | `screens[3].prose` | Same ticket. The signal at Monday's close of £100.40 says buy 1,000 shares. News overni... | correct | script check l5.s3: 1,000 x 0.70; make_bars gap = 0.5 r + noise |
| l5-next-open.json | `screens[3].question` | How much more does the fill cost than it would at Monday's close, in £? | correct | script check l5.s3: 1,000 x 0.70; make_bars gap = 0.5 r + noise |
| l5-next-open.json | `screens[3].widget.answer` | 700 | correct | script check l5.s3: 1,000 x 0.70; make_bars gap = 0.5 r + noise |
| l5-next-open.json | `screens[3].widget.accept` | £700: $1{,}000 \times (101.10 - 100.40)$. | correct | script check l5.s3: 1,000 x 0.70; make_bars gap = 0.5 r + noise |
| l5-next-open.json | `screens[3].widget.wrong[0].value` | 500 | correct | script check l5.s3: 1,000 x 0.70; make_bars gap = 0.5 r + noise |
| l5-next-open.json | `screens[3].widget.wrong[1].value` | 200 | correct | script check l5.s3: 1,000 x 0.70; make_bars gap = 0.5 r + noise |
| l5-next-open.json | `screens[3].widget.wrong[2].value` | 0.7 | correct | script check l5.s3: 1,000 x 0.70; make_bars gap = 0.5 r + noise |
| l5-next-open.json | `screens[3].hints[0].text` | Compare the two prices for the same 1,000 shares. | correct | script check l5.s3: 1,000 x 0.70; make_bars gap = 0.5 r + noise |
| l5-next-open.json | `screens[3].hints[1].text` | The fill is at £101.10; the price the signal read was £100.40. | correct | script check l5.s3: 1,000 x 0.70; make_bars gap = 0.5 r + noise |
| l5-next-open.json | `screens[3].hints[2].text` | $1{,}000 \times (101.10 - 100.40)$. | correct | script check l5.s3: 1,000 x 0.70; make_bars gap = 0.5 r + noise |
| l5-next-open.json | `screens[3].feedback.correct` | The gap costs £700 that a same-close fill never pays. | correct | script check l5.s3: 1,000 x 0.70; make_bars gap = 0.5 r + noise |
| l5-next-open.json | `screens[3].feedback.generic` | Not quite right. Multiply the share count by the gap between Tuesday's open and Monday'... | correct | script check l5.s3: 1,000 x 0.70; make_bars gap = 0.5 r + noise |
| l5-next-open.json | `screens[3].feedback.byKey.tue-close` | You used Tuesday's close. The order fills at Tuesday's open, £101.10. | correct | script check l5.s3: 1,000 x 0.70; make_bars gap = 0.5 r + noise |
| l5-next-open.json | `screens[3].feedback.byKey.intraday` | You measured from Tuesday's open to its close. The gap is from Monday's close to Tuesda... | correct | script check l5.s3: 1,000 x 0.70; make_bars gap = 0.5 r + noise |
| l5-next-open.json | `screens[3].feedback.byKey.per-share` | That is the gap per share. The order is for 1,000 shares. | correct | script check l5.s3: 1,000 x 0.70; make_bars gap = 0.5 r + noise |
| l5-next-open.json | `screens[3].explain.text` | The fill pays £101,100 instead of £100,400. Gaps run both ways, but this rule buys afte... | correct | script check l5.s3: 1,000 x 0.70; make_bars gap = 0.5 r + noise |
| l5-next-open.json | `screens[4].prose` | Monday 27 May 2019 was a UK bank holiday, so the file has no bar for it. The last bar i... | correct | script check l5.s4.holiday: 27 May 2019 a Monday bank holiday; next row rule |
| l5-next-open.json | `screens[4].question` | Tap every price at which one of the two orders fills. | correct | script check l5.s4.holiday: 27 May 2019 a Monday bank holiday; next row rule |
| l5-next-open.json | `screens[4].widget.answer` | ["r2c1"] | correct | script check l5.s4.holiday: 27 May 2019 a Monday bank holiday; next row rule |
| l5-next-open.json | `screens[4].hints[0].text` | The next bar is the next row in the file, whatever its date. | correct | script check l5.s4.holiday: 27 May 2019 a Monday bank holiday; next row rule |
| l5-next-open.json | `screens[4].hints[1].text` | Friday's order waits over the weekend and the holiday. Wednesday's order has no row aft... | correct | script check l5.s4.holiday: 27 May 2019 a Monday bank holiday; next row rule |
| l5-next-open.json | `screens[4].hints[2].text` | Friday's order fills at Tuesday's open. Wednesday's order never fills. | correct | script check l5.s4.holiday: 27 May 2019 a Monday bank holiday; next row rule |
| l5-next-open.json | `screens[4].feedback.correct` | Friday's order fills on Tuesday; Wednesday's order never fills. | correct | script check l5.s4.holiday: 27 May 2019 a Monday bank holiday; next row rule |
| l5-next-open.json | `screens[4].feedback.generic` | Not quite right. Each order fills at the open of the next row, if there is one. | correct | script check l5.s4.holiday: 27 May 2019 a Monday bank holiday; next row rule |
| l5-next-open.json | `screens[4].feedback.byKey.r3c2` | You filled the last order at its own close. There is no bar after Wednesday, so that or... | correct | script check l5.s4.holiday: 27 May 2019 a Monday bank holiday; next row rule |
| l5-next-open.json | `screens[4].feedback.byKey.r3c1` | Wednesday's open came before Wednesday's order. That order has no next bar, so it never... | correct | script check l5.s4.holiday: 27 May 2019 a Monday bank holiday; next row rule |
| l5-next-open.json | `screens[4].feedback.byKey.r1c2` | You filled Friday's order at Friday's close, the price its signal read. It waits for th... | correct | script check l5.s4.holiday: 27 May 2019 a Monday bank holiday; next row rule |
| l5-next-open.json | `screens[4].feedback.byKey.r2c2` | Tuesday's close is a bar late. Friday's order fills at Tuesday's open. | correct | script check l5.s4.holiday: 27 May 2019 a Monday bank holiday; next row rule |
| l5-next-open.json | `screens[4].explain.text` | The next bar is the next row, so Friday's order waits four days and takes Tuesday's gap... | correct | script check l5.s4.holiday: 27 May 2019 a Monday bank holiday; next row rule |
| l5-next-open.json | `screens[5].prose` | Now in code. `orders` is a Series of share quantities on the bars' dates, decided at ea... | correct | page grader exit 0; mutants first fail tests 1, 1, 2 |
| l5-next-open.json | `screens[5].question` | Complete `fill_at_next_open(orders, bars)`. | correct | page grader exit 0; mutants first fail tests 1, 1, 2 |
| l5-next-open.json | `screens[5].widget.solution` | model solution passes every hidden test; the starter fails | correct | page grader exit 0; mutants first fail tests 1, 1, 2 |
| l5-next-open.json | `screens[5].widget.how` | Check runs 8 hidden tests: a hand frame (`hand_bars()` is already defined), no orders, ... | correct | page grader exit 0; mutants first fail tests 1, 1, 2 |
| l5-next-open.json | `screens[5].hints[0].text` | Drop the last order first: it has no next bar. | correct | page grader exit 0; mutants first fail tests 1, 1, 2 |
| l5-next-open.json | `screens[5].hints[1].text` | `np.flatnonzero(o != 0)` gives the rows with an order; add 1 for the fill rows. | correct | page grader exit 0; mutants first fail tests 1, 1, 2 |
| l5-next-open.json | `screens[5].hints[2].text` | `t = np.flatnonzero(np.asarray(orders)[:-1] != 0) + 1`, then a Series of `bars['open'].... | correct | page grader exit 0; mutants first fail tests 1, 1, 2 |
| l5-next-open.json | `screens[5].feedback.correct` | Three fills, each on the row after its order; the last order is dropped. | correct | page grader exit 0; mutants first fail tests 1, 1, 2 |
| l5-next-open.json | `screens[5].feedback.generic` | Not quite right. Check that each fill sits on the row after its order, and that the las... | correct | page grader exit 0; mutants first fail tests 1, 1, 2 |
| l5-next-open.json | `screens[5].feedback.byKey.test-1` | Your prices differ on the hand frame. Each should be the open of the row after the orde... | correct | page grader exit 0; mutants first fail tests 1, 1, 2 |
| l5-next-open.json | `screens[5].feedback.byKey.test-2` | Your dates differ. Index each fill by the day it happens, the row after the order. | correct | page grader exit 0; mutants first fail tests 1, 1, 2 |
| l5-next-open.json | `screens[5].explain.text` | The `+ 1` is the whole lesson in one character. Dropping the last order before searchin... | correct | page grader exit 0; mutants first fail tests 1, 1, 2 |
| l5-next-open.json | `screens[6].prose` | Now the engine. It turns targets into orders with your level 1 `orders_from_targets`, f... | correct | page grader exit 0; mutants first fail tests 1, 1, 1, 4, 5; script check l5.s6.hand: ends £10,350 |
| l5-next-open.json | `screens[6].question` | Complete the loop in `backtest`. | correct | page grader exit 0; mutants first fail tests 1, 1, 1, 4, 5; script check l5.s6.hand: ends £10,350 |
| l5-next-open.json | `screens[6].widget.solution` | model solution passes every hidden test; the starter fails | correct | page grader exit 0; mutants first fail tests 1, 1, 1, 4, 5; script check l5.s6.hand: ends £10,350 |
| l5-next-open.json | `screens[6].widget.how` | Check runs 8 hidden tests on `hand_bars()` and `make_bars(60)`: every row of shares, ca... | correct | page grader exit 0; mutants first fail tests 1, 1, 1, 4, 5; script check l5.s6.hand: ends £10,350 |
| l5-next-open.json | `screens[6].hints[0].text` | On each date, fill first, then mark at the close. | correct | page grader exit 0; mutants first fail tests 1, 1, 1, 4, 5; script check l5.s6.hand: ends £10,350 |
| l5-next-open.json | `screens[6].hints[1].text` | The order that fills today is yesterday's: `orders.iloc[t - 1]`, at `fills[date]`. | correct | page grader exit 0; mutants first fail tests 1, 1, 1, 4, 5; script check l5.s6.hand: ends £10,350 |
| l5-next-open.json | `screens[6].hints[2].text` | `if date in fills.index:` take `qty = int(orders.iloc[t - 1])`, `price = fills[date]`, ... | correct | page grader exit 0; mutants first fail tests 1, 1, 1, 4, 5; script check l5.s6.hand: ends £10,350 |
| l5-next-open.json | `screens[6].feedback.correct` | Every fill is at the next open, and equity is marked at every close. | correct | page grader exit 0; mutants first fail tests 1, 1, 1, 4, 5; script check l5.s6.hand: ends £10,350 |
| l5-next-open.json | `screens[6].feedback.generic` | Not quite right. Read the first failing test: it names the row that went wrong. | correct | page grader exit 0; mutants first fail tests 1, 1, 1, 4, 5; script check l5.s6.hand: ends £10,350 |
| l5-next-open.json | `screens[6].feedback.byKey.test-1` | Your rows differ on the hand frame. Fill the order of row $t-1$ at row $t$'s open, then... | correct | page grader exit 0; mutants first fail tests 1, 1, 1, 4, 5; script check l5.s6.hand: ends £10,350 |
| l5-next-open.json | `screens[6].feedback.byKey.test-4` | Your cash ignores the cost function. Pass `costs(qty, price)` as the fill's cost. | correct | page grader exit 0; mutants first fail tests 1, 1, 1, 4, 5; script check l5.s6.hand: ends £10,350 |
| l5-next-open.json | `screens[6].feedback.byKey.test-5` | The spy saw no fill, or a wrong one. Book every trade through `pf.fill(qty, price, cost)`. | correct | page grader exit 0; mutants first fail tests 1, 1, 1, 4, 5; script check l5.s6.hand: ends £10,350 |
| l5-next-open.json | `screens[6].explain.text` | Filling before marking matters: the shares bought at Wednesday's open earn Wednesday's ... | correct | page grader exit 0; mutants first fail tests 1, 1, 1, 4, 5; script check l5.s6.hand: ends £10,350 |
| l5-next-open.json | `screens[7].prose` | A colleague's vectorised backtest has `r`, the daily close-to-close log returns, and `s... | correct | sign(r) r = |r|: derivation; script check l5.leak |
| l5-next-open.json | `screens[7].question` | What does the missing shift do to the Sharpe on `make_bars()`? | correct | sign(r) r = |r|: derivation; script check l5.leak |
| l5-next-open.json | `screens[7].widget.options[0].text` | It jumps from 0.82 to 20.38: every position earns the return it was computed from. | correct | sign(r) r = |r|: derivation; script check l5.leak |
| l5-next-open.json | `screens[7].widget.options[1].text` | It moves a little, from 0.82 to about 0.9. | correct | sign(r) r = |r|: derivation; script check l5.leak |
| l5-next-open.json | `screens[7].widget.options[1].why` | You treated one bar as a small timing error. Without the shift each position meets its ... | correct | sign(r) r = |r|: derivation; script check l5.leak |
| l5-next-open.json | `screens[7].widget.options[2].text` | Nothing much: the shift only changes the first row. | correct | sign(r) r = |r|: derivation; script check l5.leak |
| l5-next-open.json | `screens[7].widget.options[2].why` | You read `shift(1)` as dropping a row. It moves every position a day later, so each one... | correct | sign(r) r = |r|: derivation; script check l5.leak |
| l5-next-open.json | `screens[7].widget.options[3].text` | It falls, because trades happen a day early. | correct | sign(r) r = |r|: derivation; script check l5.leak |
| l5-next-open.json | `screens[7].widget.options[3].why` | You expected trading early to hurt. Trading before the move you predicted is exactly wh... | correct | sign(r) r = |r|: derivation; script check l5.leak |
| l5-next-open.json | `screens[7].hints[0].text` | What is `signal * r` on a day when $r_t < 0$? | correct | sign(r) r = |r|: derivation; script check l5.leak |
| l5-next-open.json | `screens[7].hints[1].text` | `signal` is the sign of $r_t$, so the product is $\operatorname{sign}(r_t)\,r_t$. | correct | sign(r) r = |r|: derivation; script check l5.leak |
| l5-next-open.json | `screens[7].hints[2].text` | $\operatorname{sign}(r_t)\,r_t = \|r_t\|$, a gain every day. That is the 20.38 from the... | correct | sign(r) r = |r|: derivation; script check l5.leak |
| l5-next-open.json | `screens[7].feedback.correct` | One bar is the difference between a leak and a strategy. | correct | sign(r) r = |r|: derivation; script check l5.leak |
| l5-next-open.json | `screens[7].feedback.generic` | Not quite right. Work out `signal * r` on a down day. | correct | sign(r) r = |r|: derivation; script check l5.leak |
| l5-next-open.json | `screens[7].feedback.byKey.small` | You treated the missing shift as a one-bar timing slip. It pairs every position with it... | correct | sign(r) r = |r|: derivation; script check l5.leak |
| l5-next-open.json | `screens[7].feedback.byKey.first-row` | You read `shift(1)` as dropping one row. It moves every position, so each meets the nex... | correct | sign(r) r = |r|: derivation; script check l5.leak |
| l5-next-open.json | `screens[7].feedback.byKey.lower` | You expected trading a day early to hurt. Trading before the move you predicted is what... | correct | sign(r) r = |r|: derivation; script check l5.leak |
| l5-next-open.json | `screens[7].explain.text` | `signal * r` is $\|r_t\|$, a win on every day: the 20.38 from the first screen. With `.... | correct | sign(r) r = |r|: derivation; script check l5.leak |
| l5-next-open.json | `screens[8].prose` | Everything on this lesson's tickets follows one rule. With $C_t$ the close and $O_{t+1}... | correct | a bar's high is final only at its close |
| l5-next-open.json | `screens[8].question` | A rule reads the **high** of day $t$. When can its order first fill? | correct | a bar's high is final only at its close |
| l5-next-open.json | `screens[8].widget.options[0].text` | At the open of day $t + 1$. | correct | a bar's high is final only at its close |
| l5-next-open.json | `screens[8].widget.options[1].text` | At the high of day $t$. | correct | a bar's high is final only at its close |
| l5-next-open.json | `screens[8].widget.options[1].why` | You filled at the price the signal read. The high is known only once the day is over, s... | correct | a bar's high is final only at its close |
| l5-next-open.json | `screens[8].widget.options[2].text` | At the close of day $t$. | correct | a bar's high is final only at its close |
| l5-next-open.json | `screens[8].widget.options[2].why` | You filled on the bar the signal read. The high is not final until the close has printe... | correct | a bar's high is final only at its close |
| l5-next-open.json | `screens[8].feedback.correct` | The high is final only at the close, so the open of day $t+1$ is first. | correct | a bar's high is final only at its close |
| l5-next-open.json | `screens[8].feedback.generic` | Not quite right. Ask when the high of day $t$ is known for certain. | correct | a bar's high is final only at its close |
| l5-next-open.json | `screens[8].explain.text` | A day's high is final only when the day ends. Any field of bar $t$ is known at the clos... | correct | a bar's high is final only at its close |
| l5-next-open.json | `screens[9].prose` | On a desk, a daily strategy's orders go in overnight as **market-on-open** orders. They... | correct | LSE opening auction 07:50 to 08:00, uncrossing at one price (Harris, Trading and Exchanges ch. 4 to 6 and 21 ch. 5); micro l12 is venues and auctions |
| l5-next-open.json | `screens[9].question` | Why is the next open a fair fill price for a daily backtest? | correct | LSE opening auction 07:50 to 08:00, uncrossing at one price (Harris, Trading and Exchanges ch. 4 to 6 and 21 ch. 5); micro l12 is venues and auctions |
| l5-next-open.json | `screens[9].widget.options[0].text` | It is sent after the close, and the auction gives it one real price. | correct | LSE opening auction 07:50 to 08:00, uncrossing at one price (Harris, Trading and Exchanges ch. 4 to 6 and 21 ch. 5); micro l12 is venues and auctions |
| l5-next-open.json | `screens[9].widget.options[1].text` | The open is usually a better price than the close. | correct | LSE opening auction 07:50 to 08:00, uncrossing at one price (Harris, Trading and Exchanges ch. 4 to 6 and 21 ch. 5); micro l12 is venues and auctions |
| l5-next-open.json | `screens[9].widget.options[1].why` | You assumed the open favours the trader. Gaps run both ways, and for this rule they oft... | correct | LSE opening auction 07:50 to 08:00, uncrossing at one price (Harris, Trading and Exchanges ch. 4 to 6 and 21 ch. 5); micro l12 is venues and auctions |
| l5-next-open.json | `screens[9].widget.options[2].text` | Auction fills carry no costs, so the backtest can skip them. | correct | LSE opening auction 07:50 to 08:00, uncrossing at one price (Harris, Trading and Exchanges ch. 4 to 6 and 21 ch. 5); micro l12 is venues and auctions |
| l5-next-open.json | `screens[9].widget.options[2].why` | You treated the auction as free. Commission and impact still apply; l6 and l7 charge them. | correct | LSE opening auction 07:50 to 08:00, uncrossing at one price (Harris, Trading and Exchanges ch. 4 to 6 and 21 ch. 5); micro l12 is venues and auctions |
| l5-next-open.json | `screens[9].widget.options[3].text` | It is the same price the signal read. | correct | LSE opening auction 07:50 to 08:00, uncrossing at one price (Harris, Trading and Exchanges ch. 4 to 6 and 21 ch. 5); micro l12 is venues and auctions |
| l5-next-open.json | `screens[9].widget.options[3].why` | You mixed up the two prices. The signal read Monday's close; the fill is Tuesday's auct... | correct | LSE opening auction 07:50 to 08:00, uncrossing at one price (Harris, Trading and Exchanges ch. 4 to 6 and 21 ch. 5); micro l12 is venues and auctions |
| l5-next-open.json | `screens[9].hints[0].text` | When can the order be sent, and what happens at 08:00? | correct | LSE opening auction 07:50 to 08:00, uncrossing at one price (Harris, Trading and Exchanges ch. 4 to 6 and 21 ch. 5); micro l12 is venues and auctions |
| l5-next-open.json | `screens[9].hints[1].text` | The signal exists after Monday's close; the auction is the first chance to trade after ... | correct | LSE opening auction 07:50 to 08:00, uncrossing at one price (Harris, Trading and Exchanges ch. 4 to 6 and 21 ch. 5); micro l12 is venues and auctions |
| l5-next-open.json | `screens[9].hints[2].text` | The order exists in time, and the auction sets one real price for every order in it. | correct | LSE opening auction 07:50 to 08:00, uncrossing at one price (Harris, Trading and Exchanges ch. 4 to 6 and 21 ch. 5); micro l12 is venues and auctions |
| l5-next-open.json | `screens[9].feedback.correct` | The order exists in time, and the auction gives it one real price. | correct | LSE opening auction 07:50 to 08:00, uncrossing at one price (Harris, Trading and Exchanges ch. 4 to 6 and 21 ch. 5); micro l12 is venues and auctions |
| l5-next-open.json | `screens[9].feedback.generic` | Not quite right. Ask whether the order could exist before the auction, and what the auc... | correct | LSE opening auction 07:50 to 08:00, uncrossing at one price (Harris, Trading and Exchanges ch. 4 to 6 and 21 ch. 5); micro l12 is venues and auctions |
| l5-next-open.json | `screens[9].explain.text` | The order is placed after the close it reads and before the auction it fills in. The au... | correct | LSE opening auction 07:50 to 08:00, uncrossing at one price (Harris, Trading and Exchanges ch. 4 to 6 and 21 ch. 5); micro l12 is venues and auctions |
| l5-next-open.json | `summary.ideas[0]` | An order decided at the close of bar $t$ can first trade at the open of bar $t+1$; the ... | correct | restates s0 to s7 |
| l5-next-open.json | `summary.ideas[1]` | Filling on the same bar is a leak: on `make_bars()` it turns a Sharpe of 0.82 into 20.3... | correct | restates s0 to s7 |
| l5-next-open.json | `summary.ideas[2]` | The next open gives up the overnight part of the next move, so an honest Sharpe falls a... | correct | restates s0 to s7 |
| l5-next-open.json | `summary.formula.name` | Next-open fill | correct | restates s0 to s7 |
| l5-next-open.json | `summary.formula.tex` | q_t = \text{target}_t - \text{target}_{t-1}, \qquad \text{fill}_t = O_{t+1} | correct | restates s0 to s7 |
| l5-next-open.json | `summary.formula.note` | The last row's order never fills. | correct | restates s0 to s7 |
| l5-next-open.json | `summary.trap` | `pnl = signal * r` without `.shift(1)`: each position earns the return it was computed ... | correct | restates s0 to s7 |
| l5-next-open.json | `quiz[0].prose` | A signal is computed at the close of Friday 26 August 2022. The next bar in the file is... | correct | script check l5.s4.holiday: 26 and 30 August 2022 |
| l5-next-open.json | `quiz[0].question` | Where does the order fill? | correct | script check l5.s4.holiday: 26 and 30 August 2022 |
| l5-next-open.json | `quiz[0].widget.options[0].text` | At Tuesday's open | correct | script check l5.s4.holiday: 26 and 30 August 2022 |
| l5-next-open.json | `quiz[0].widget.options[1].text` | At Friday's close | correct | script check l5.s4.holiday: 26 and 30 August 2022 |
| l5-next-open.json | `quiz[0].widget.options[1].why` | You filled at the close the signal read. The order exists only after it. | correct | script check l5.s4.holiday: 26 and 30 August 2022 |
| l5-next-open.json | `quiz[0].widget.options[2].text` | At Monday's open | correct | script check l5.s4.holiday: 26 and 30 August 2022 |
| l5-next-open.json | `quiz[0].widget.options[2].why` | You assumed a bar on every weekday. The holiday has no bar, so the next one is Tuesday. | correct | script check l5.s4.holiday: 26 and 30 August 2022 |
| l5-next-open.json | `quiz[0].feedback.correct` | The next bar is the next row, whatever its date. | correct | script check l5.s4.holiday: 26 and 30 August 2022 |
| l5-next-open.json | `quiz[0].feedback.generic` | Not quite right. Find the next row in the file. | correct | script check l5.s4.holiday: 26 and 30 August 2022 |
| l5-next-open.json | `quiz[0].explain.text` | There is no bar on the holiday, so the next row is Tuesday. The order waits and takes T... | correct | script check l5.s4.holiday: 26 and 30 August 2022 |
| l5-next-open.json | `quiz[1].prose` | At Thursday's close of £50.00 a rule decides to sell 2,000 shares. Friday opens at £49.60. | correct | script check l5.q1 |
| l5-next-open.json | `quiz[1].question` | How much cash does the sale bring in, before costs, in £? | correct | script check l5.q1 |
| l5-next-open.json | `quiz[1].widget.answer` | 99200 | correct | script check l5.q1 |
| l5-next-open.json | `quiz[1].widget.accept` | £99,200: $2{,}000 \times 49.60$. | correct | script check l5.q1 |
| l5-next-open.json | `quiz[1].widget.wrong[0].value` | 100000 | correct | script check l5.q1 |
| l5-next-open.json | `quiz[1].feedback.correct` | The fill is at Friday's open: £99,200. | correct | script check l5.q1 |
| l5-next-open.json | `quiz[1].feedback.generic` | Not quite right. Multiply the shares by the price the order fills at. | correct | script check l5.q1 |
| l5-next-open.json | `quiz[1].feedback.byKey.close` | You sold at Thursday's close, the price the signal read. The fill is at Friday's open. | correct | script check l5.q1 |
| l5-next-open.json | `quiz[1].explain.text` | The order fills at £49.60, the next open. The overnight fall of 40p costs £800 against ... | correct | script check l5.q1 |
| l5-next-open.json | `quiz[2].prose` | `r` holds daily close-to-close returns and `signal` is decided at each close. | correct | restates s7 |
| l5-next-open.json | `quiz[2].question` | Which P&L line is honest? | correct | restates s7 |
| l5-next-open.json | `quiz[2].widget.options[0].text` | `signal.shift(1) * r` | correct | restates s7 |
| l5-next-open.json | `quiz[2].widget.options[1].text` | `signal * r` | correct | restates s7 |
| l5-next-open.json | `quiz[2].widget.options[1].why` | You paired each signal with the return it was computed from. That is the same-bar leak. | correct | restates s7 |
| l5-next-open.json | `quiz[2].widget.options[2].text` | `signal.shift(-1) * r` | correct | restates s7 |
| l5-next-open.json | `quiz[2].widget.options[2].why` | You shifted the wrong way. `shift(-1)` pairs today's return with tomorrow's signal, whi... | correct | restates s7 |
| l5-next-open.json | `quiz[2].feedback.correct` | Each signal earns the next day's return. | correct | restates s7 |
| l5-next-open.json | `quiz[2].feedback.generic` | Not quite right. A signal from day $t$ may earn only returns after day $t$. | correct | restates s7 |
| l5-next-open.json | `quiz[2].explain.text` | `shift(1)` moves each signal to the next row, so it meets the return of the day after i... | correct | restates s7 |
| l5-next-open.json | `quiz[3].prose` | Over a 250-row file, a rule makes 40 non-zero orders. One of them is on the last row. | correct | script check l5.q3 |
| l5-next-open.json | `quiz[3].question` | How many fills does `fill_at_next_open` return? | correct | script check l5.q3 |
| l5-next-open.json | `quiz[3].widget.answer` | 39 | correct | script check l5.q3 |
| l5-next-open.json | `quiz[3].widget.accept` | 39: the last row's order has no next bar. | correct | script check l5.q3 |
| l5-next-open.json | `quiz[3].widget.wrong[0].value` | 40 | correct | script check l5.q3 |
| l5-next-open.json | `quiz[3].feedback.correct` | 39 fills: the last order is dropped. | correct | script check l5.q3 |
| l5-next-open.json | `quiz[3].feedback.generic` | Not quite right. Which order has no next bar? | correct | script check l5.q3 |
| l5-next-open.json | `quiz[3].feedback.byKey.all` | You filled the last row's order. There is no bar after it, so it never fills. | correct | script check l5.q3 |
| l5-next-open.json | `quiz[3].explain.text` | Every order fills on the row after it, except the one on the last row. There is no pric... | correct | script check l5.q3 |
| l6-commissions-and-spread.json | `objectives[0]` | Charge commissions and half the bid-ask spread on every trade. | correct | cost model: commission max(c_s |q|, m) plus half spread in bp of traded value (Harris, Trading and Exchanges ch. 4 to 6 and 21 ch. 21) |
| l6-commissions-and-spread.json | `objectives[1]` | Report net Sharpe at several costs and judge a signal against twice its expected cost. | correct | cost model: commission max(c_s |q|, m) plus half spread in bp of traded value (Harris, Trading and Exchanges ch. 4 to 6 and 21 ch. 21) |
| l6-commissions-and-spread.json | `screens[0].prose` | The engine from l5 filled every order at the open, as if shares were free to trade. Her... | correct | script check l6.s0: 500 x 2p |
| l6-commissions-and-spread.json | `screens[0].question` | How much more than the mid do the 500 shares cost in total, in £? | correct | script check l6.s0: 500 x 2p |
| l6-commissions-and-spread.json | `screens[0].widget.answer` | 10 | correct | script check l6.s0: 500 x 2p |
| l6-commissions-and-spread.json | `screens[0].widget.accept` | £10.00: $500 \times (100.02 - 100.00)$. | correct | script check l6.s0: 500 x 2p |
| l6-commissions-and-spread.json | `screens[0].widget.wrong[0].value` | 20 | correct | script check l6.s0: 500 x 2p |
| l6-commissions-and-spread.json | `screens[0].widget.wrong[1].value` | 0.02 | correct | script check l6.s0: 500 x 2p |
| l6-commissions-and-spread.json | `screens[0].widget.wrong[2].value` | 50010 | correct | script check l6.s0: 500 x 2p |
| l6-commissions-and-spread.json | `screens[0].hints[0].text` | A market buy takes the best ask. | correct | script check l6.s0: 500 x 2p |
| l6-commissions-and-spread.json | `screens[0].hints[1].text` | The best ask is £100.02, with 700 shares: enough for the whole order. | correct | script check l6.s0: 500 x 2p |
| l6-commissions-and-spread.json | `screens[0].hints[2].text` | Each share pays 2p over the mid: $500 \times £0.02$. | correct | script check l6.s0: 500 x 2p |
| l6-commissions-and-spread.json | `screens[0].feedback.correct` | Each share pays 2p over the mid: £10.00 in all. | correct | script check l6.s0: 500 x 2p |
| l6-commissions-and-spread.json | `screens[0].feedback.generic` | Not quite right. Compare the price paid with the mid, then multiply by the shares. | correct | script check l6.s0: 500 x 2p |
| l6-commissions-and-spread.json | `screens[0].feedback.byKey.full` | You charged the whole spread, 4p. A buy pays only from the mid up to the ask. | correct | script check l6.s0: 500 x 2p |
| l6-commissions-and-spread.json | `screens[0].feedback.byKey.per-share` | That is the cost per share. The order is for 500 shares. | correct | script check l6.s0: 500 x 2p |
| l6-commissions-and-spread.json | `screens[0].feedback.byKey.total` | That is the whole bill. The question asks for the part above the mid. | correct | script check l6.s0: 500 x 2p |
| l6-commissions-and-spread.json | `screens[0].explain.text` | The order fills at £100.02, two pence above the mid. That is £10.00 on 500 shares, befo... | correct | script check l6.s0: 500 x 2p |
| l6-commissions-and-spread.json | `screens[1].prose` | The lookback-1 rule from l5, on `make_bars()` with 10,000 shares, made £495,327 gross. ... | correct | script check l6.s1.gross, l6.s1.key, l6.s1.nocomm, l6.s1.060 |
| l6-commissions-and-spread.json | `screens[1].question` | At what half spread, in bp, does the rule stop making money? | correct | script check l6.s1.gross, l6.s1.key, l6.s1.nocomm, l6.s1.060 |
| l6-commissions-and-spread.json | `screens[1].widget.answer` | 3.17 | correct | script check l6.s1.gross, l6.s1.key, l6.s1.nocomm, l6.s1.060 |
| l6-commissions-and-spread.json | `screens[1].widget.accept` | 3.17 bp: $434{,}177 / 136{,}858 = 3.17$. | correct | script check l6.s1.gross, l6.s1.key, l6.s1.nocomm, l6.s1.060 |
| l6-commissions-and-spread.json | `screens[1].widget.wrong[0].value` | 3.62 | correct | script check l6.s1.gross, l6.s1.key, l6.s1.nocomm, l6.s1.060 |
| l6-commissions-and-spread.json | `screens[1].hints[0].text` | Drag the dot until the caption's net P&L reaches zero. | correct | script check l6.s1.gross, l6.s1.key, l6.s1.nocomm, l6.s1.060 |
| l6-commissions-and-spread.json | `screens[1].feedback.correct` | At about 3.17 bp the rule's edge is used up. | correct | script check l6.s1.gross, l6.s1.key, l6.s1.nocomm, l6.s1.060 |
| l6-commissions-and-spread.json | `screens[1].feedback.generic` | Not quite right. Find where the line crosses zero. | correct | script check l6.s1.gross, l6.s1.key, l6.s1.nocomm, l6.s1.060 |
| l6-commissions-and-spread.json | `screens[1].feedback.byKey.no-comm` | You left the commission out: £495,327 over £136,858 a bp is 3.62. The £61,150 commissio... | correct | script check l6.s1.gross, l6.s1.key, l6.s1.nocomm, l6.s1.060 |
| l6-commissions-and-spread.json | `screens[1].explain.text` | Net P&L is a straight line: £434,177 after commission, less £136,858 for each bp. It cr... | correct | script check l6.s1.gross, l6.s1.key, l6.s1.nocomm, l6.s1.060 |
| l6-commissions-and-spread.json | `screens[2].prose` | Our engine charges two things on every fill. A **commission** of £0.005 a share, at lea... | correct | 500 x 0.005 = 2.50; 2 bp of 50,000 = 10 |
| l6-commissions-and-spread.json | `screens[2].question` | Fill in the three costs, in £. | correct | 500 x 0.005 = 2.50; 2 bp of 50,000 = 10 |
| l6-commissions-and-spread.json | `screens[2].widget.rows[0][1].answer` | 2.5 | correct | 500 x 0.005 = 2.50; 2 bp of 50,000 = 10 |
| l6-commissions-and-spread.json | `screens[2].widget.rows[1][1].answer` | 10 | correct | 500 x 0.005 = 2.50; 2 bp of 50,000 = 10 |
| l6-commissions-and-spread.json | `screens[2].widget.rows[2][1].answer` | 12.5 | correct | 500 x 0.005 = 2.50; 2 bp of 50,000 = 10 |
| l6-commissions-and-spread.json | `screens[2].hints[0].text` | Commission is per share; the spread charge is a share of the traded value. | correct | 500 x 0.005 = 2.50; 2 bp of 50,000 = 10 |
| l6-commissions-and-spread.json | `screens[2].hints[1].text` | The traded value is $500 \times £100 = £50{,}000$; 2 bp of it is $£50{,}000 \times 0.00... | correct | 500 x 0.005 = 2.50; 2 bp of 50,000 = 10 |
| l6-commissions-and-spread.json | `screens[2].hints[2].text` | Commission $500 \times 0.005 = £2.50$, spread $£10.00$, total $£12.50$. | correct | 500 x 0.005 = 2.50; 2 bp of 50,000 = 10 |
| l6-commissions-and-spread.json | `screens[2].feedback.correct` | £2.50 commission plus £10.00 spread: £12.50. | correct | 500 x 0.005 = 2.50; 2 bp of 50,000 = 10 |
| l6-commissions-and-spread.json | `screens[2].feedback.generic` | Not quite right. Commission is £0.005 a share; the half spread is 2 bp of £50,000. | correct | 500 x 0.005 = 2.50; 2 bp of 50,000 = 10 |
| l6-commissions-and-spread.json | `screens[2].explain.text` | The spread charge is the £10.00 you met on the first screen, now written as 2 bp of £50... | correct | 500 x 0.005 = 2.50; 2 bp of 50,000 = 10 |
| l6-commissions-and-spread.json | `screens[3].prose` | Same share, same tariff. Now the order is to buy 100 shares at £100.00. | correct | script check l6.s3 |
| l6-commissions-and-spread.json | `screens[3].question` | What does the fill cost in total, in £? | correct | script check l6.s3 |
| l6-commissions-and-spread.json | `screens[3].widget.answer` | 3 | correct | script check l6.s3 |
| l6-commissions-and-spread.json | `screens[3].widget.accept` | £3.00: commission $\max(0.50, 1) = £1.00$ plus spread $£2.00$. | correct | script check l6.s3 |
| l6-commissions-and-spread.json | `screens[3].widget.wrong[0].value` | 2.5 | correct | script check l6.s3 |
| l6-commissions-and-spread.json | `screens[3].widget.wrong[1].value` | 1 | correct | script check l6.s3 |
| l6-commissions-and-spread.json | `screens[3].hints[0].text` | Work out the commission before the minimum, then apply it. | correct | script check l6.s3 |
| l6-commissions-and-spread.json | `screens[3].hints[1].text` | $100 \times £0.005 = £0.50$, below the £1 minimum. | correct | script check l6.s3 |
| l6-commissions-and-spread.json | `screens[3].hints[2].text` | Commission £1.00, spread $£10{,}000 \times 0.0002 = £2.00$. | correct | script check l6.s3 |
| l6-commissions-and-spread.json | `screens[3].feedback.correct` | The minimum lifts the commission to £1: £3.00 in all. | correct | script check l6.s3 |
| l6-commissions-and-spread.json | `screens[3].feedback.generic` | Not quite right. Apply the £1 minimum to the commission, then add the spread. | correct | script check l6.s3 |
| l6-commissions-and-spread.json | `screens[3].feedback.byKey.no-min` | You charged £0.50 commission. The tariff has a £1 minimum. | correct | script check l6.s3 |
| l6-commissions-and-spread.json | `screens[3].feedback.byKey.min-only` | You charged the commission only. The spread is 2 bp of £10,000, another £2. | correct | script check l6.s3 |
| l6-commissions-and-spread.json | `screens[3].explain.text` | £0.50 of commission is below the £1 floor, so the floor applies. The spread still costs... | correct | script check l6.s3 |
| l6-commissions-and-spread.json | `screens[4].prose` | The engine calls the cost function on every order it fills, buys and sells alike. | correct | trade_cost on |q|: 7.50 and 15.00; zero order costs 0 |
| l6-commissions-and-spread.json | `screens[4].question` | Which of these costs are right under our model? Select all that apply. | correct | trade_cost on |q|: 7.50 and 15.00; zero order costs 0 |
| l6-commissions-and-spread.json | `screens[4].widget.options[0].text` | Sell 300 at £100.00: £1.50 + £6.00 = £7.50 | correct | trade_cost on |q|: 7.50 and 15.00; zero order costs 0 |
| l6-commissions-and-spread.json | `screens[4].widget.options[1].text` | Buy 1,000 at £50.00: £5.00 + £10.00 = £15.00 | correct | trade_cost on |q|: 7.50 and 15.00; zero order costs 0 |
| l6-commissions-and-spread.json | `screens[4].widget.options[2].text` | An order of 0 shares: £1.00, the minimum | correct | trade_cost on |q|: 7.50 and 15.00; zero order costs 0 |
| l6-commissions-and-spread.json | `screens[4].widget.options[2].why` | You applied the minimum to an order that never trades. No trade means no ticket and no ... | correct | trade_cost on |q|: 7.50 and 15.00; zero order costs 0 |
| l6-commissions-and-spread.json | `screens[4].widget.options[3].text` | Sell 300 at £100.00: £0, since a sale brings cash in | correct | trade_cost on |q|: 7.50 and 15.00; zero order costs 0 |
| l6-commissions-and-spread.json | `screens[4].widget.options[3].why` | You let sales off. A seller hits the bid, half a spread below the mid, and pays commiss... | correct | trade_cost on |q|: 7.50 and 15.00; zero order costs 0 |
| l6-commissions-and-spread.json | `screens[4].hints[0].text` | Every trade pays commission and half the spread; a non-trade pays nothing. | correct | trade_cost on |q|: 7.50 and 15.00; zero order costs 0 |
| l6-commissions-and-spread.json | `screens[4].hints[1].text` | A sale costs exactly what a buy of the same size costs. | correct | trade_cost on |q|: 7.50 and 15.00; zero order costs 0 |
| l6-commissions-and-spread.json | `screens[4].hints[2].text` | Check the two sums: $300 \times 0.005 + 300 \times 100 \times 0.0002$, and $1{,}000 \ti... | correct | trade_cost on |q|: 7.50 and 15.00; zero order costs 0 |
| l6-commissions-and-spread.json | `screens[4].feedback.correct` | Sales cost the same as buys, and a zero order costs nothing. | correct | trade_cost on |q|: 7.50 and 15.00; zero order costs 0 |
| l6-commissions-and-spread.json | `screens[4].feedback.generic` | Not quite right. Charge every trade by its size, whichever way it goes, and nothing for... | correct | trade_cost on |q|: 7.50 and 15.00; zero order costs 0 |
| l6-commissions-and-spread.json | `screens[4].feedback.byKey.zero` | You charged the minimum on a zero order. Nothing trades, so nothing is charged. | correct | trade_cost on |q|: 7.50 and 15.00; zero order costs 0 |
| l6-commissions-and-spread.json | `screens[4].feedback.byKey.free-sell` | You let a sale off. It crosses half the spread and pays commission like a buy. | correct | trade_cost on |q|: 7.50 and 15.00; zero order costs 0 |
| l6-commissions-and-spread.json | `screens[4].explain.text` | The model uses $\|q\|$, so direction does not matter. A zero order is the edge case: th... | correct | trade_cost on |q|: 7.50 and 15.00; zero order costs 0 |
| l6-commissions-and-spread.json | `screens[5].prose` | You buy 500 shares at £100.00 and later sell all 500 at £100.00; the mid did not move. ... | correct | script check l6.s5: two fills of 12.50 |
| l6-commissions-and-spread.json | `screens[5].question` | What does the round trip cost under our model? | correct | script check l6.s5: two fills of 12.50 |
| l6-commissions-and-spread.json | `screens[5].widget.options[0].text` | £25.00 | correct | script check l6.s5: two fills of 12.50 |
| l6-commissions-and-spread.json | `screens[5].widget.options[1].text` | £45.00 | correct | script check l6.s5: two fills of 12.50 |
| l6-commissions-and-spread.json | `screens[5].widget.options[1].why` | You charged the full 4 bp spread on each leg. Each leg crosses only from the mid to one... | correct | script check l6.s5: two fills of 12.50 |
| l6-commissions-and-spread.json | `screens[5].widget.options[2].text` | £15.00 | correct | script check l6.s5: two fills of 12.50 |
| l6-commissions-and-spread.json | `screens[5].widget.options[2].why` | You charged the spread on the buy only. The sale hits the bid, half a spread below the ... | correct | script check l6.s5: two fills of 12.50 |
| l6-commissions-and-spread.json | `screens[5].widget.options[3].text` | £12.50 | correct | script check l6.s5: two fills of 12.50 |
| l6-commissions-and-spread.json | `screens[5].widget.options[3].why` | You costed one leg. A round trip is two fills, and each pays. | correct | script check l6.s5: two fills of 12.50 |
| l6-commissions-and-spread.json | `screens[5].hints[0].text` | How many fills is a round trip? | correct | script check l6.s5: two fills of 12.50 |
| l6-commissions-and-spread.json | `screens[5].hints[1].text` | Each fill costs what the £12.50 ticket cost. | correct | script check l6.s5: two fills of 12.50 |
| l6-commissions-and-spread.json | `screens[5].hints[2].text` | Two fills of £12.50 each. | correct | script check l6.s5: two fills of 12.50 |
| l6-commissions-and-spread.json | `screens[5].feedback.correct` | Two fills at £12.50: the round trip pays the whole spread once, plus two commissions. | correct | script check l6.s5: two fills of 12.50 |
| l6-commissions-and-spread.json | `screens[5].feedback.generic` | Not quite right. Cost each leg as its own fill. | correct | script check l6.s5: two fills of 12.50 |
| l6-commissions-and-spread.json | `screens[5].feedback.byKey.full` | You charged the full spread on both legs, so the spread is counted twice. Each leg cros... | correct | script check l6.s5: two fills of 12.50 |
| l6-commissions-and-spread.json | `screens[5].feedback.byKey.buys` | You charged the spread on the buy only. The sale crosses the other half. | correct | script check l6.s5: two fills of 12.50 |
| l6-commissions-and-spread.json | `screens[5].feedback.byKey.one` | You costed one leg. The sale is a second fill with its own cost. | correct | script check l6.s5: two fills of 12.50 |
| l6-commissions-and-spread.json | `screens[5].explain.text` | Each leg pays £2.50 commission and £10.00 of half spread. Together the two halves make ... | correct | script check l6.s5: two fills of 12.50 |
| l6-commissions-and-spread.json | `screens[6].prose` | Put the model in code. `qty` is negative for a sale. The engine from l5 already calls `... | correct | page grader exit 0; mutants first fail tests 3, 4, 4, 5; script check l6.s6.paid |
| l6-commissions-and-spread.json | `screens[6].question` | Complete `trade_cost`. | correct | page grader exit 0; mutants first fail tests 3, 4, 4, 5; script check l6.s6.paid |
| l6-commissions-and-spread.json | `screens[6].widget.solution` | model solution passes every hidden test; the starter fails | correct | page grader exit 0; mutants first fail tests 3, 4, 4, 5; script check l6.s6.paid |
| l6-commissions-and-spread.json | `screens[6].widget.how` | Check runs 12 hidden tests. Ten are costs (a zero order, sales, the minimum, other tari... | correct | page grader exit 0; mutants first fail tests 3, 4, 4, 5; script check l6.s6.paid |
| l6-commissions-and-spread.json | `screens[6].hints[0].text` | Return 0.0 straight away for a zero order. | correct | page grader exit 0; mutants first fail tests 3, 4, 4, 5; script check l6.s6.paid |
| l6-commissions-and-spread.json | `screens[6].hints[1].text` | Use `abs(qty)` for both parts; apply `max(..., minimum)` to the commission only. | correct | page grader exit 0; mutants first fail tests 3, 4, 4, 5; script check l6.s6.paid |
| l6-commissions-and-spread.json | `screens[6].hints[2].text` | `max(per_share * q, minimum) + q * price * half_spread_bp / 10_000` with `q = abs(qty)`. | correct | page grader exit 0; mutants first fail tests 3, 4, 4, 5; script check l6.s6.paid |
| l6-commissions-and-spread.json | `screens[6].feedback.correct` | Every case passes, and on `make_bars(250)` the rule paid £62,274.03 in costs. | correct | page grader exit 0; mutants first fail tests 3, 4, 4, 5; script check l6.s6.paid |
| l6-commissions-and-spread.json | `screens[6].feedback.generic` | Not quite right. Read the first failing case: zero orders, sales and the minimum are th... | correct | page grader exit 0; mutants first fail tests 3, 4, 4, 5; script check l6.s6.paid |
| l6-commissions-and-spread.json | `screens[6].feedback.byKey.test-3` | A zero order should cost 0.0. Return before the minimum is applied. | correct | page grader exit 0; mutants first fail tests 3, 4, 4, 5; script check l6.s6.paid |
| l6-commissions-and-spread.json | `screens[6].feedback.byKey.test-4` | A sale costs the same as a buy. Use `abs(qty)`. | correct | page grader exit 0; mutants first fail tests 3, 4, 4, 5; script check l6.s6.paid |
| l6-commissions-and-spread.json | `screens[6].feedback.byKey.test-5` | A small sale should hit the £1 minimum. Apply `max` to the commission, using `abs(qty)`. | correct | page grader exit 0; mutants first fail tests 3, 4, 4, 5; script check l6.s6.paid |
| l6-commissions-and-spread.json | `screens[6].explain.text` | The early return is the edge case: without it, a zero order pays £1. With `abs(qty)` a ... | correct | page grader exit 0; mutants first fail tests 3, 4, 4, 5; script check l6.s6.paid |
| l6-commissions-and-spread.json | `screens[7].prose` | Now report the rule at several costs, as `fin-ml` l10 does. The engine holds a fixed 10... | correct | page grader exit 0; mutants first fail tests 1, 1, 2; Sharpe on £ P&L over fixed £1m stated; fin-ml l10 pointer checked |
| l6-commissions-and-spread.json | `screens[7].question` | Complete `net_sharpe_table`. | correct | page grader exit 0; mutants first fail tests 1, 1, 2; Sharpe on £ P&L over fixed £1m stated; fin-ml l10 pointer checked |
| l6-commissions-and-spread.json | `screens[7].widget.solution` | model solution passes every hidden test; the starter fails | correct | page grader exit 0; mutants first fail tests 1, 1, 2; Sharpe on £ P&L over fixed £1m stated; fin-ml l10 pointer checked |
| l6-commissions-and-spread.json | `screens[7].widget.how` | Check runs 5 hidden tests on `make_bars(500)` and `make_bars(300)`: the table's values,... | correct | page grader exit 0; mutants first fail tests 1, 1, 2; Sharpe on £ P&L over fixed £1m stated; fin-ml l10 pointer checked |
| l6-commissions-and-spread.json | `screens[7].hints[0].text` | Each cell is one engine run with its own cost function. | correct | page grader exit 0; mutants first fail tests 1, 1, 2; Sharpe on £ P&L over fixed £1m stated; fin-ml l10 pointer checked |
| l6-commissions-and-spread.json | `screens[7].hints[1].text` | `costs = lambda q, p: trade_cost(q, p, half_spread_bp=h)`; then `backtest(bars, targets... | correct | page grader exit 0; mutants first fail tests 1, 1, 2; Sharpe on £ P&L over fixed £1m stated; fin-ml l10 pointer checked |
| l6-commissions-and-spread.json | `screens[7].hints[2].text` | `daily = equity.diff().dropna() / 1_000_000`. | correct | page grader exit 0; mutants first fail tests 1, 1, 2; Sharpe on £ P&L over fixed £1m stated; fin-ml l10 pointer checked |
| l6-commissions-and-spread.json | `screens[7].feedback.correct` | One row per lookback, one column per cost, and every cost lowers the Sharpe. | correct | page grader exit 0; mutants first fail tests 1, 1, 2; Sharpe on £ P&L over fixed £1m stated; fin-ml l10 pointer checked |
| l6-commissions-and-spread.json | `screens[7].feedback.generic` | Not quite right. Check that each run uses its own half spread and that returns are equi... | correct | page grader exit 0; mutants first fail tests 1, 1, 2; Sharpe on £ P&L over fixed £1m stated; fin-ml l10 pointer checked |
| l6-commissions-and-spread.json | `screens[7].feedback.byKey.test-1` | Your table's values differ. Run the engine once per cell with `trade_cost(q, p, half_sp... | correct | page grader exit 0; mutants first fail tests 1, 1, 2; Sharpe on £ P&L over fixed £1m stated; fin-ml l10 pointer checked |
| l6-commissions-and-spread.json | `screens[7].feedback.byKey.test-2` | Your index or columns differ. Rows are lookbacks, columns are half spreads. | correct | page grader exit 0; mutants first fail tests 1, 1, 2; Sharpe on £ P&L over fixed £1m stated; fin-ml l10 pointer checked |
| l6-commissions-and-spread.json | `screens[7].explain.text` | Each cell is a full engine run, so the cost goes through the same fills as the trades. ... | correct | page grader exit 0; mutants first fail tests 1, 1, 2; Sharpe on £ P&L over fixed £1m stated; fin-ml l10 pointer checked |
| l6-commissions-and-spread.json | `screens[8].prose` | Every ticket in this lesson used one formula. For an order of $q$ shares at price $p$, ... | correct | script check l6.s8 |
| l6-commissions-and-spread.json | `screens[8].question` | What does an order of 1,000 shares at £20.00 cost with $h = 5$ bp, in £? | correct | script check l6.s8 |
| l6-commissions-and-spread.json | `screens[8].widget.answer` | 15 | correct | script check l6.s8 |
| l6-commissions-and-spread.json | `screens[8].widget.accept` | £15.00: $\max(5, 1) + 20{,}000 \times 0.0005$. | correct | script check l6.s8 |
| l6-commissions-and-spread.json | `screens[8].widget.wrong[0].value` | 10 | correct | script check l6.s8 |
| l6-commissions-and-spread.json | `screens[8].feedback.correct` | £5.00 commission plus £10.00 spread. | correct | script check l6.s8 |
| l6-commissions-and-spread.json | `screens[8].feedback.generic` | Not quite right. Commission is $0.005 \times 1{,}000$; the spread is 5 bp of £20,000. | correct | script check l6.s8 |
| l6-commissions-and-spread.json | `screens[8].feedback.byKey.no-comm` | You left out the commission of $1{,}000 \times £0.005 = £5$. | correct | script check l6.s8 |
| l6-commissions-and-spread.json | `screens[8].explain.text` | The commission is $\max(5, 1) = £5$. The spread part is 5 bp of £20,000, £10. Both foll... | correct | script check l6.s8 |
| l6-commissions-and-spread.json | `screens[9].prose` | A desk rule from `fin-ml` l10: a signal must survive twice its expected cost. This shar... | correct | script check l6.s9.lb1, l6.s9.lb2, l6.s9.ratio, l6.s9.flip; fresh seeds l6.fresh.ratio; fin-ml l10 states the twice-cost rule |
| l6-commissions-and-spread.json | `screens[9].question` | What do the bars support? | correct | script check l6.s9.lb1, l6.s9.lb2, l6.s9.ratio, l6.s9.flip; fresh seeds l6.fresh.ratio; fin-ml l10 states the twice-cost rule |
| l6-commissions-and-spread.json | `screens[9].widget.options[0].text` | Lookback 2 is better at 2.5 bp, but at 5 bp neither keeps an edge. | correct | script check l6.s9.lb1, l6.s9.lb2, l6.s9.ratio, l6.s9.flip; fresh seeds l6.fresh.ratio; fin-ml l10 states the twice-cost rule |
| l6-commissions-and-spread.json | `screens[9].widget.options[1].text` | Lookback 1 is the one to trade: it has the higher Sharpe. | correct | script check l6.s9.lb1, l6.s9.lb2, l6.s9.ratio, l6.s9.flip; fresh seeds l6.fresh.ratio; fin-ml l10 states the twice-cost rule |
| l6-commissions-and-spread.json | `screens[9].widget.options[1].why` | You read the gross bars. Lookback 1 trades about 1.6 times as many shares, so costs tak... | correct | script check l6.s9.lb1, l6.s9.lb2, l6.s9.ratio, l6.s9.flip; fresh seeds l6.fresh.ratio; fin-ml l10 states the twice-cost rule |
| l6-commissions-and-spread.json | `screens[9].widget.options[2].text` | Both pass: their Sharpes are positive at 2.5 bp. | correct | script check l6.s9.lb1, l6.s9.lb2, l6.s9.ratio, l6.s9.flip; fresh seeds l6.fresh.ratio; fin-ml l10 states the twice-cost rule |
| l6-commissions-and-spread.json | `screens[9].widget.options[2].why` | You tested at the expected cost. The rule asks for twice it, 5 bp, where lookback 1 is ... | correct | script check l6.s9.lb1, l6.s9.lb2, l6.s9.ratio, l6.s9.flip; fresh seeds l6.fresh.ratio; fin-ml l10 states the twice-cost rule |
| l6-commissions-and-spread.json | `screens[9].widget.options[3].text` | Neither ever had an edge. | correct | script check l6.s9.lb1, l6.s9.lb2, l6.s9.ratio, l6.s9.flip; fresh seeds l6.fresh.ratio; fin-ml l10 states the twice-cost rule |
| l6-commissions-and-spread.json | `screens[9].widget.options[3].why` | You ignored the gross bars. Both are positive before costs; the edge is real but small. | correct | script check l6.s9.lb1, l6.s9.lb2, l6.s9.ratio, l6.s9.flip; fresh seeds l6.fresh.ratio; fin-ml l10 states the twice-cost rule |
| l6-commissions-and-spread.json | `screens[9].hints[0].text` | Find the 5 bp pair of bars. | correct | script check l6.s9.lb1, l6.s9.lb2, l6.s9.ratio, l6.s9.flip; fresh seeds l6.fresh.ratio; fin-ml l10 states the twice-cost rule |
| l6-commissions-and-spread.json | `screens[9].hints[1].text` | Lookback 1 is at −0.30 there; lookback 2 at 0.01. | correct | script check l6.s9.lb1, l6.s9.lb2, l6.s9.ratio, l6.s9.flip; fresh seeds l6.fresh.ratio; fin-ml l10 states the twice-cost rule |
| l6-commissions-and-spread.json | `screens[9].hints[2].text` | A Sharpe of 0.01 is no edge. At the expected 2.5 bp, lookback 2 keeps 0.24 against 0.11. | correct | script check l6.s9.lb1, l6.s9.lb2, l6.s9.ratio, l6.s9.flip; fresh seeds l6.fresh.ratio; fin-ml l10 states the twice-cost rule |
| l6-commissions-and-spread.json | `screens[9].feedback.correct` | The edge is real but thin, and twice the expected cost erases it. | correct | script check l6.s9.lb1, l6.s9.lb2, l6.s9.ratio, l6.s9.flip; fresh seeds l6.fresh.ratio; fin-ml l10 states the twice-cost rule |
| l6-commissions-and-spread.json | `screens[9].feedback.generic` | Not quite right. Compare the two lookbacks at 2.5 bp, then at 5 bp. | correct | script check l6.s9.lb1, l6.s9.lb2, l6.s9.ratio, l6.s9.flip; fresh seeds l6.fresh.ratio; fin-ml l10 states the twice-cost rule |
| l6-commissions-and-spread.json | `screens[9].explain.text` | Lookback 1 wins gross, 0.60 against 0.51, but trades about 1.6 times as many shares. By... | correct | script check l6.s9.lb1, l6.s9.lb2, l6.s9.ratio, l6.s9.flip; fresh seeds l6.fresh.ratio; fin-ml l10 states the twice-cost rule |
| l6-commissions-and-spread.json | `screens[10].prose` | The rule's typical order is a flip of 20,000 shares at about £100. Broker A charges £0.... | correct | script check l6.s10: 600 - 500 |
| l6-commissions-and-spread.json | `screens[10].question` | How much more does broker B cost per flip, in £? | correct | script check l6.s10: 600 - 500 |
| l6-commissions-and-spread.json | `screens[10].widget.answer` | 100 | correct | script check l6.s10: 600 - 500 |
| l6-commissions-and-spread.json | `screens[10].widget.accept` | £100: A costs $100 + 400 = £500$, B costs $£600$. | correct | script check l6.s10: 600 - 500 |
| l6-commissions-and-spread.json | `screens[10].widget.wrong[0].value` | -100 | correct | script check l6.s10: 600 - 500 |
| l6-commissions-and-spread.json | `screens[10].widget.wrong[1].value` | 200 | correct | script check l6.s10: 600 - 500 |
| l6-commissions-and-spread.json | `screens[10].hints[0].text` | Cost one flip at each broker with the same formula. | correct | script check l6.s10: 600 - 500 |
| l6-commissions-and-spread.json | `screens[10].hints[1].text` | The traded value is £2,000,000. A: commission £100 plus 2 bp; B: 3 bp. | correct | script check l6.s10: 600 - 500 |
| l6-commissions-and-spread.json | `screens[10].hints[2].text` | A: $100 + 400 = £500$. B: $£600$. | correct | script check l6.s10: 600 - 500 |
| l6-commissions-and-spread.json | `screens[10].feedback.correct` | The free broker costs £100 more on every flip. | correct | script check l6.s10: 600 - 500 |
| l6-commissions-and-spread.json | `screens[10].feedback.generic` | Not quite right. Cost each broker's flip in full, then take B minus A. | correct | script check l6.s10: 600 - 500 |
| l6-commissions-and-spread.json | `screens[10].feedback.byKey.minus` | You took A minus B. B is the dearer one. | correct | script check l6.s10: 600 - 500 |
| l6-commissions-and-spread.json | `screens[10].feedback.byKey.spread-only` | You compared spreads only. A also charges £100 of commission. | correct | script check l6.s10: 600 - 500 |
| l6-commissions-and-spread.json | `screens[10].explain.text` | On £2m traded, 1 bp is £200, while A's commission is only £100. A wider fill outweighs ... | correct | script check l6.s10: 600 - 500 |
| l6-commissions-and-spread.json | `summary.ideas[0]` | Every fill pays a commission (here £0.005 a share, at least £1) and half the spread in ... | correct | restates s0 to s9 |
| l6-commissions-and-spread.json | `summary.ideas[1]` | A round trip pays the whole spread once: half on the buy, half on the sale. | correct | restates s0 to s9 |
| l6-commissions-and-spread.json | `summary.ideas[2]` | Costs follow units traded: the lookback-1 rule's £434,177 after commission is gone at a... | correct | restates s0 to s9 |
| l6-commissions-and-spread.json | `summary.formula.name` | Cost of a fill | correct | restates s0 to s9 |
| l6-commissions-and-spread.json | `summary.formula.tex` | \text{cost}(q, p) = \max(c_s \|q\|, m) + \|q\|\,p\,\dfrac{h}{10^4}, \quad \text{cost}(0... | correct | restates s0 to s9 |
| l6-commissions-and-spread.json | `summary.formula.note` | Use $\|q\|$: sales pay like buys. | correct | restates s0 to s9 |
| l6-commissions-and-spread.json | `summary.trap` | Charging the full spread on each leg, or charging only buys. Each fill crosses half the... | correct | restates s0 to s9 |
| l6-commissions-and-spread.json | `quiz[0].prose` | A buy of 2,000 shares at £25.00. Commission £0.005 a share, minimum £1; half spread 4 bp. | correct | script check l6.q0 |
| l6-commissions-and-spread.json | `quiz[0].question` | What is the cost, in £? | correct | script check l6.q0 |
| l6-commissions-and-spread.json | `quiz[0].widget.answer` | 30 | correct | script check l6.q0 |
| l6-commissions-and-spread.json | `quiz[0].widget.accept` | £30.00: $10 + 50{,}000 \times 0.0004$. | correct | script check l6.q0 |
| l6-commissions-and-spread.json | `quiz[0].widget.wrong[0].value` | 50 | correct | script check l6.q0 |
| l6-commissions-and-spread.json | `quiz[0].feedback.correct` | £10 commission plus £20 spread. | correct | script check l6.q0 |
| l6-commissions-and-spread.json | `quiz[0].feedback.generic` | Not quite right. Commission per share, then 4 bp of the traded value. | correct | script check l6.q0 |
| l6-commissions-and-spread.json | `quiz[0].feedback.byKey.full` | You charged 8 bp, the whole spread. Each fill crosses half of it. | correct | script check l6.q0 |
| l6-commissions-and-spread.json | `quiz[0].explain.text` | Commission is $2{,}000 \times 0.005 = £10$. The traded value is £50,000 and 4 bp of it ... | correct | script check l6.q0 |
| l6-commissions-and-spread.json | `quiz[1].prose` | Today's target equals yesterday's, so the order is 0 shares. | correct | restates s4 |
| l6-commissions-and-spread.json | `quiz[1].question` | What does `trade_cost(0, 100.0)` return? | correct | restates s4 |
| l6-commissions-and-spread.json | `quiz[1].widget.options[0].text` | 0.0 | correct | restates s4 |
| l6-commissions-and-spread.json | `quiz[1].widget.options[1].text` | 1.0 | correct | restates s4 |
| l6-commissions-and-spread.json | `quiz[1].widget.options[1].why` | You applied the minimum to a non-trade. No order is sent, so nothing is charged. | correct | restates s4 |
| l6-commissions-and-spread.json | `quiz[1].widget.options[2].text` | 0.02 | correct | restates s4 |
| l6-commissions-and-spread.json | `quiz[1].widget.options[2].why` | You charged a spread on no shares. Both parts scale with $\|q\|$, which is 0. | correct | restates s4 |
| l6-commissions-and-spread.json | `quiz[1].feedback.correct` | No trade, no cost. | correct | restates s4 |
| l6-commissions-and-spread.json | `quiz[1].feedback.generic` | Not quite right. Does anything trade? | correct | restates s4 |
| l6-commissions-and-spread.json | `quiz[1].explain.text` | A zero order never reaches the broker. The function returns 0.0 before it applies the m... | correct | restates s4 |
| l6-commissions-and-spread.json | `quiz[2].prose` | A round trip of 1,000 shares at £50.00, with £0.005 a share (minimum £1) and a 2 bp hal... | correct | script check l6.q2 |
| l6-commissions-and-spread.json | `quiz[2].question` | What does the round trip cost, in £? | correct | script check l6.q2 |
| l6-commissions-and-spread.json | `quiz[2].widget.answer` | 30 | correct | script check l6.q2 |
| l6-commissions-and-spread.json | `quiz[2].widget.accept` | £30.00: two fills of $5 + 10$. | correct | script check l6.q2 |
| l6-commissions-and-spread.json | `quiz[2].widget.wrong[0].value` | 15 | correct | script check l6.q2 |
| l6-commissions-and-spread.json | `quiz[2].widget.wrong[1].value` | 50 | correct | script check l6.q2 |
| l6-commissions-and-spread.json | `quiz[2].feedback.correct` | Two fills of £15. | correct | script check l6.q2 |
| l6-commissions-and-spread.json | `quiz[2].feedback.generic` | Not quite right. Cost each leg, then add. | correct | script check l6.q2 |
| l6-commissions-and-spread.json | `quiz[2].feedback.byKey.one` | You costed one leg. A round trip has two. | correct | script check l6.q2 |
| l6-commissions-and-spread.json | `quiz[2].feedback.byKey.full` | You charged the whole spread on each leg. | correct | script check l6.q2 |
| l6-commissions-and-spread.json | `quiz[2].explain.text` | Each leg: £5 commission and 2 bp of £50,000, £10. Two legs make £30. | correct | script check l6.q2 |
| l6-commissions-and-spread.json | `quiz[3].prose` | A rule made £30,000 after commission, before any spread. It traded £60m of shares. | correct | script check l6.q3 |
| l6-commissions-and-spread.json | `quiz[3].question` | At what half spread, in bp, does it break even? | correct | script check l6.q3 |
| l6-commissions-and-spread.json | `quiz[3].widget.answer` | 5 | correct | script check l6.q3 |
| l6-commissions-and-spread.json | `quiz[3].widget.accept` | 5 bp: $30{,}000 / 60{,}000{,}000 \times 10^4$. | correct | script check l6.q3 |
| l6-commissions-and-spread.json | `quiz[3].widget.wrong[0].value` | 0.05 | correct | script check l6.q3 |
| l6-commissions-and-spread.json | `quiz[3].feedback.correct` | Each £1 traded carries 5 bp of edge. | correct | script check l6.q3 |
| l6-commissions-and-spread.json | `quiz[3].feedback.generic` | Not quite right. Divide the P&L by the traded value and write it in bp. | correct | script check l6.q3 |
| l6-commissions-and-spread.json | `quiz[3].feedback.byKey.pct` | That is the break-even as a percentage. 1 bp is 0.01%, so 0.05% is 5 bp. | correct | script check l6.q3 |
| l6-commissions-and-spread.json | `quiz[3].explain.text` | £30,000 over £60m is 0.0005 of what it traded, which is 5 bp. Any half spread above tha... | correct | script check l6.q3 |
| l7-slippage.json | `objectives[0]` | Add slippage that grows with order size. | correct | Grinold and Kahn, Active Portfolio Management ch. 16; Almgren et al. (2005) square-root impact |
| l7-slippage.json | `objectives[1]` | Cap participation and say what size a rule can really trade. | correct | Grinold and Kahn, Active Portfolio Management ch. 16; Almgren et al. (2005) square-root impact |
| l7-slippage.json | `screens[0].prose` | A bigger order now. The rule wants 6,000 shares at once with a market buy. The best ask... | correct | script check l7.s0: book walk, 600,190/6,000 |
| l7-slippage.json | `screens[0].question` | What is the average price paid per share, in £? | correct | script check l7.s0: book walk, 600,190/6,000 |
| l7-slippage.json | `screens[0].widget.answer` | 100.0317 | correct | script check l7.s0: book walk, 600,190/6,000 |
| l7-slippage.json | `screens[0].widget.accept` | £100.0317: $(2{,}000 \times 100.02 + 2{,}500 \times 100.03 + 1{,}500 \times 100.05) / 6... | correct | script check l7.s0: book walk, 600,190/6,000 |
| l7-slippage.json | `screens[0].widget.wrong[0].value` | 100.02 | correct | script check l7.s0: book walk, 600,190/6,000 |
| l7-slippage.json | `screens[0].widget.wrong[1].value` | 100.0333 | correct | script check l7.s0: book walk, 600,190/6,000 |
| l7-slippage.json | `screens[0].widget.wrong[2].value` | 100.05 | correct | script check l7.s0: book walk, 600,190/6,000 |
| l7-slippage.json | `screens[0].hints[0].text` | Fill level by level until 6,000 shares are bought. | correct | script check l7.s0: book walk, 600,190/6,000 |
| l7-slippage.json | `screens[0].hints[1].text` | 2,000 at £100.02, 2,500 at £100.03, and the last 1,500 at £100.05. | correct | script check l7.s0: book walk, 600,190/6,000 |
| l7-slippage.json | `screens[0].hints[2].text` | Total paid £600,190; divide by 6,000. | correct | script check l7.s0: book walk, 600,190/6,000 |
| l7-slippage.json | `screens[0].feedback.correct` | The order pays £100.0317 on average, above the best ask. | correct | script check l7.s0: book walk, 600,190/6,000 |
| l7-slippage.json | `screens[0].feedback.generic` | Not quite right. Weight each level's price by the shares bought there. | correct | script check l7.s0: book walk, 600,190/6,000 |
| l7-slippage.json | `screens[0].feedback.byKey.best` | You priced every share at the best ask. Only 2,000 were there. | correct | script check l7.s0: book walk, 600,190/6,000 |
| l7-slippage.json | `screens[0].feedback.byKey.plain-mean` | You averaged the three prices equally. Weight each by the shares bought at it. | correct | script check l7.s0: book walk, 600,190/6,000 |
| l7-slippage.json | `screens[0].feedback.byKey.last` | That is the last level's price. Only 1,500 shares paid it. | correct | script check l7.s0: book walk, 600,190/6,000 |
| l7-slippage.json | `screens[0].explain.text` | The order took 2,000 at £100.02, 2,500 at £100.03 and 1,500 at £100.05: £600,190 in all... | correct | script check l7.s0: book walk, 600,190/6,000 |
| l7-slippage.json | `screens[1].prose` | Our l6 model assumed every share filled at the best ask, £100.02: the mid plus half the... | correct | script check l7.s1: (100.0317 - 100.02) in bp |
| l7-slippage.json | `screens[1].question` | What was the slippage on this order, in bp of the £100.00 mid? | correct | script check l7.s1: (100.0317 - 100.02) in bp |
| l7-slippage.json | `screens[1].widget.answer` | 1.1667 | correct | script check l7.s1: (100.0317 - 100.02) in bp |
| l7-slippage.json | `screens[1].widget.accept` | 1.17 bp: $(100.0317 - 100.02) / 100 \times 10^4$. | correct | script check l7.s1: (100.0317 - 100.02) in bp |
| l7-slippage.json | `screens[1].widget.wrong[0].value` | 3.1667 | correct | script check l7.s1: (100.0317 - 100.02) in bp |
| l7-slippage.json | `screens[1].widget.wrong[1].value` | 0.0117 | correct | script check l7.s1: (100.0317 - 100.02) in bp |
| l7-slippage.json | `screens[1].hints[0].text` | Compare the average fill with £100.02, not with the mid. | correct | script check l7.s1: (100.0317 - 100.02) in bp |
| l7-slippage.json | `screens[1].hints[1].text` | The gap is £100.0317 − £100.02 = £0.0117 a share. | correct | script check l7.s1: (100.0317 - 100.02) in bp |
| l7-slippage.json | `screens[1].hints[2].text` | £0.0117 on £100 is 0.000117, which is 1.17 bp. | correct | script check l7.s1: (100.0317 - 100.02) in bp |
| l7-slippage.json | `screens[1].feedback.correct` | 1.17 bp the cost model did not charge. | correct | script check l7.s1: (100.0317 - 100.02) in bp |
| l7-slippage.json | `screens[1].feedback.generic` | Not quite right. Measure from the price the model assumed, £100.02, and write the gap i... | correct | script check l7.s1: (100.0317 - 100.02) in bp |
| l7-slippage.json | `screens[1].feedback.byKey.from-mid` | You measured from the mid. The model already charged the 2 bp half spread; slippage is ... | correct | script check l7.s1: (100.0317 - 100.02) in bp |
| l7-slippage.json | `screens[1].feedback.byKey.pence` | That is the gap in pounds per share. Divide by £100 and multiply by 10,000 for bp. | correct | script check l7.s1: (100.0317 - 100.02) in bp |
| l7-slippage.json | `screens[1].explain.text` | The l6 model charged 2 bp; the order really paid 3.17 bp over the mid. The missing 1.17... | correct | script check l7.s1: (100.0317 - 100.02) in bp |
| l7-slippage.json | `screens[2].prose` | Desks estimate impact with the **square-root model** from `micro` l6: impact in bp $= c... | correct | script check l7.s2: 0.012 x sqrt(0.01); micro l6 is impact |
| l7-slippage.json | `screens[2].question` | With $c = 1$, what does an order of 1% of the day's volume cost, in bp? | correct | script check l7.s2: 0.012 x sqrt(0.01); micro l6 is impact |
| l7-slippage.json | `screens[2].widget.answer` | 12 | correct | script check l7.s2: 0.012 x sqrt(0.01); micro l6 is impact |
| l7-slippage.json | `screens[2].widget.accept` | 12 bp: $0.012 \times \sqrt{0.01} \times 10^4$. | correct | script check l7.s2: 0.012 x sqrt(0.01); micro l6 is impact |
| l7-slippage.json | `screens[2].widget.wrong[0].value` | 1.2 | correct | script check l7.s2: 0.012 x sqrt(0.01); micro l6 is impact |
| l7-slippage.json | `screens[2].widget.wrong[1].value` | 120 | correct | script check l7.s2: 0.012 x sqrt(0.01); micro l6 is impact |
| l7-slippage.json | `screens[2].hints[0].text` | Set $c$ to 1 and drag the dot to 1% of volume. | correct | script check l7.s2: 0.012 x sqrt(0.01); micro l6 is impact |
| l7-slippage.json | `screens[2].feedback.correct` | 12 bp: six times the l6 half spread, on an order of only 1%. | correct | script check l7.s2: 0.012 x sqrt(0.01); micro l6 is impact |
| l7-slippage.json | `screens[2].feedback.generic` | Not quite right. Read the caption with $c = 1$ and the dot at 1%. | correct | script check l7.s2: 0.012 x sqrt(0.01); micro l6 is impact |
| l7-slippage.json | `screens[2].feedback.byKey.no-root` | You multiplied $\sigma$ by 0.01 without the square root. $\sqrt{0.01} = 0.1$. | correct | script check l7.s2: 0.012 x sqrt(0.01); micro l6 is impact |
| l7-slippage.json | `screens[2].feedback.byKey.linear` | You used 1 instead of 0.01 for $Q/V$. | correct | script check l7.s2: 0.012 x sqrt(0.01); micro l6 is impact |
| l7-slippage.json | `screens[2].explain.text` | $\sqrt{0.01} = 0.1$, so impact is a tenth of $\sigma$: 0.0012, or 12 bp. Four times the... | correct | script check l7.s2: 0.012 x sqrt(0.01); micro l6 is impact |
| l7-slippage.json | `screens[3].prose` | The lookback-1 rule flips its whole position about every other day. On a £1m book at £1... | correct | script check l7.s3: Q/V = 1 |
| l7-slippage.json | `screens[3].question` | What does each flip cost in impact on the £100m book, in bp? | correct | script check l7.s3: Q/V = 1 |
| l7-slippage.json | `screens[3].widget.answer` | 120 | correct | script check l7.s3: Q/V = 1 |
| l7-slippage.json | `screens[3].widget.accept` | 120 bp: $0.012 \times \sqrt{1} \times 10^4$, ten times the 12 bp of the £1m book. | correct | script check l7.s3: Q/V = 1 |
| l7-slippage.json | `screens[3].widget.wrong[0].value` | 1200 | correct | script check l7.s3: Q/V = 1 |
| l7-slippage.json | `screens[3].widget.wrong[1].value` | 12 | correct | script check l7.s3: Q/V = 1 |
| l7-slippage.json | `screens[3].hints[0].text` | Work out $Q/V$ for the big book first. | correct | script check l7.s3: Q/V = 1 |
| l7-slippage.json | `screens[3].hints[1].text` | 2,000,000 shares against 2,000,000 traded: $Q/V = 1$. | correct | script check l7.s3: Q/V = 1 |
| l7-slippage.json | `screens[3].hints[2].text` | $0.012 \times \sqrt{1} \times 10^4 = 120$ bp. | correct | script check l7.s3: Q/V = 1 |
| l7-slippage.json | `screens[3].feedback.correct` | 100 times the book costs $\sqrt{100} = 10$ times as much per share. | correct | script check l7.s3: Q/V = 1 |
| l7-slippage.json | `screens[3].feedback.generic` | Not quite right. Find $Q/V$, take its square root, then multiply by $\sigma \times 10^4$. | correct | script check l7.s3: Q/V = 1 |
| l7-slippage.json | `screens[3].feedback.byKey.linear` | You scaled the impact with the order. It grows with the square root: 100 times the size... | correct | script check l7.s3: Q/V = 1 |
| l7-slippage.json | `screens[3].explain.text` | Per share the cost is 10 times higher, on 100 times as many shares: 1,000 times the £. ... | correct | script check l7.s3: Q/V = 1 |
| l7-slippage.json | `screens[4].prose` | Trading the whole day's volume is not realistic. A careful engine caps each day's fill ... | correct | script check l7.s4: cap 200,000 |
| l7-slippage.json | `screens[4].question` | How many shares are left to trade the next day? | correct | script check l7.s4: cap 200,000 |
| l7-slippage.json | `screens[4].widget.answer` | 100000 | correct | script check l7.s4: cap 200,000 |
| l7-slippage.json | `screens[4].widget.accept` | 100,000: the cap is $0.1 \times 2{,}000{,}000 = 200{,}000$. | correct | script check l7.s4: cap 200,000 |
| l7-slippage.json | `screens[4].widget.wrong[0].value` | 200000 | correct | script check l7.s4: cap 200,000 |
| l7-slippage.json | `screens[4].widget.wrong[1].value` | 0 | correct | script check l7.s4: cap 200,000 |
| l7-slippage.json | `screens[4].hints[0].text` | Find the cap for the day. | correct | script check l7.s4: cap 200,000 |
| l7-slippage.json | `screens[4].hints[1].text` | 10% of 2,000,000 is 200,000. | correct | script check l7.s4: cap 200,000 |
| l7-slippage.json | `screens[4].hints[2].text` | 300,000 − 200,000. | correct | script check l7.s4: cap 200,000 |
| l7-slippage.json | `screens[4].feedback.correct` | 200,000 fill today and 100,000 wait. | correct | script check l7.s4: cap 200,000 |
| l7-slippage.json | `screens[4].feedback.generic` | Not quite right. Work out the cap, then what is left. | correct | script check l7.s4: cap 200,000 |
| l7-slippage.json | `screens[4].feedback.byKey.filled` | That is what fills today. The question asks for the rest. | correct | script check l7.s4: cap 200,000 |
| l7-slippage.json | `screens[4].feedback.byKey.none` | You filled the whole order. The cap stops at 200,000. | correct | script check l7.s4: cap 200,000 |
| l7-slippage.json | `screens[4].explain.text` | The cap is 200,000 shares, so a third of the order waits a day. On a day with no volume... | correct | script check l7.s4: cap 200,000 |
| l7-slippage.json | `screens[5].prose` | A colleague charges a fixed 1p a share of slippage on every order, whatever its size. T... | correct | script check l7.s5, l7.s5.small: 53.7 bp and 2.7 bp |
| l7-slippage.json | `screens[5].question` | For the 400,000-share order, about how much a share does the square-root model charge? | correct | script check l7.s5, l7.s5.small: 53.7 bp and 2.7 bp |
| l7-slippage.json | `screens[5].widget.options[0].text` | About 54p | correct | script check l7.s5, l7.s5.small: 53.7 bp and 2.7 bp |
| l7-slippage.json | `screens[5].widget.options[1].text` | 1p | correct | script check l7.s5, l7.s5.small: 53.7 bp and 2.7 bp |
| l7-slippage.json | `screens[5].widget.options[1].why` | You kept the fixed charge. At 20% of volume the model says 53.7 bp, about 54p a share. | correct | script check l7.s5, l7.s5.small: 53.7 bp and 2.7 bp |
| l7-slippage.json | `screens[5].widget.options[2].text` | About 2.7p | correct | script check l7.s5, l7.s5.small: 53.7 bp and 2.7 bp |
| l7-slippage.json | `screens[5].widget.options[2].why` | You used the 1,000-share order's figure. The big order is 400 times larger. | correct | script check l7.s5, l7.s5.small: 53.7 bp and 2.7 bp |
| l7-slippage.json | `screens[5].widget.options[3].text` | About £10.73 | correct | script check l7.s5, l7.s5.small: 53.7 bp and 2.7 bp |
| l7-slippage.json | `screens[5].widget.options[3].why` | You scaled linearly, 400 times 2.7p. The cost grows with the square root: $\sqrt{400} =... | correct | script check l7.s5, l7.s5.small: 53.7 bp and 2.7 bp |
| l7-slippage.json | `screens[5].hints[0].text` | Work out $Q/V$ for the big order. | correct | script check l7.s5, l7.s5.small: 53.7 bp and 2.7 bp |
| l7-slippage.json | `screens[5].hints[1].text` | 400,000 / 2,000,000 = 20%. | correct | script check l7.s5, l7.s5.small: 53.7 bp and 2.7 bp |
| l7-slippage.json | `screens[5].hints[2].text` | $12 \times \sqrt{20} = 53.7$ bp; 53.7 bp of £100 is 53.7p. | correct | script check l7.s5, l7.s5.small: 53.7 bp and 2.7 bp |
| l7-slippage.json | `screens[5].feedback.correct` | About 54p a share: the fixed 1p understates it 50 times. | correct | script check l7.s5, l7.s5.small: 53.7 bp and 2.7 bp |
| l7-slippage.json | `screens[5].feedback.generic` | Not quite right. Use $Q/V = 0.2$ in the square-root model. | correct | script check l7.s5, l7.s5.small: 53.7 bp and 2.7 bp |
| l7-slippage.json | `screens[5].feedback.byKey.fixed` | You kept the fixed 1p, the size-blind charge. At 20% of volume the model says about 54p. | correct | script check l7.s5, l7.s5.small: 53.7 bp and 2.7 bp |
| l7-slippage.json | `screens[5].feedback.byKey.small` | You used the small order's 2.7p. Size changes the charge. | correct | script check l7.s5, l7.s5.small: 53.7 bp and 2.7 bp |
| l7-slippage.json | `screens[5].feedback.byKey.linear` | You scaled the charge with the size. Per share it grows with the square root: 20 times,... | correct | script check l7.s5, l7.s5.small: 53.7 bp and 2.7 bp |
| l7-slippage.json | `screens[5].explain.text` | The small order costs 2.7p a share and the big one 53.7p. A fixed 1p is too high for on... | correct | script check l7.s5, l7.s5.small: 53.7 bp and 2.7 bp |
| l7-slippage.json | `screens[6].prose` | We found that 100 times the book costs 1,000 times as much. Derive it. $p$ is the price... | correct | algebra: Q p c sigma sqrt(Q/V) scales as Q^(3/2) |
| l7-slippage.json | `screens[6].question` | Put the steps in order. | correct | algebra: Q p c sigma sqrt(Q/V) scales as Q^(3/2) |
| l7-slippage.json | `screens[6].widget.lines[0].text` | Impact per share, as a fraction of price: $c\,\sigma\sqrt{Q/V}$ (the square-root model) | correct | algebra: Q p c sigma sqrt(Q/V) scales as Q^(3/2) |
| l7-slippage.json | `screens[6].widget.lines[1].text` | Cost of the order: $Q\,p \times c\,\sigma\sqrt{Q/V}$ (shares times price times the frac... | correct | algebra: Q p c sigma sqrt(Q/V) scales as Q^(3/2) |
| l7-slippage.json | `screens[6].widget.lines[2].text` | Collect the powers of $Q$: cost $= p\,c\,\sigma\,V^{-1/2}\,Q^{3/2}$ | correct | algebra: Q p c sigma sqrt(Q/V) scales as Q^(3/2) |
| l7-slippage.json | `screens[6].widget.lines[3].text` | Scale $Q$ by 100: cost scales by $100^{3/2} = 1{,}000$ | correct | algebra: Q p c sigma sqrt(Q/V) scales as Q^(3/2) |
| l7-slippage.json | `screens[6].widget.answer` | ["s1", "s2", "s3", "s4"] | correct | algebra: Q p c sigma sqrt(Q/V) scales as Q^(3/2) |
| l7-slippage.json | `screens[6].hints[0].text` | Start from the cost of one share. | correct | algebra: Q p c sigma sqrt(Q/V) scales as Q^(3/2) |
| l7-slippage.json | `screens[6].hints[1].text` | Multiply by the number of shares and their price. | correct | algebra: Q p c sigma sqrt(Q/V) scales as Q^(3/2) |
| l7-slippage.json | `screens[6].hints[2].text` | $Q \times Q^{1/2} = Q^{3/2}$. | correct | algebra: Q p c sigma sqrt(Q/V) scales as Q^(3/2) |
| l7-slippage.json | `screens[6].feedback.correct` | Cost grows like $Q^{3/2}$. | correct | algebra: Q p c sigma sqrt(Q/V) scales as Q^(3/2) |
| l7-slippage.json | `screens[6].feedback.generic` | Not quite right. Go from one share, to the whole order, to the power of $Q$, to the sca... | correct | algebra: Q p c sigma sqrt(Q/V) scales as Q^(3/2) |
| l7-slippage.json | `screens[6].explain.text` | Each share's impact grows like $\sqrt{Q}$ and there are $Q$ of them. So total cost grow... | correct | algebra: Q p c sigma sqrt(Q/V) scales as Q^(3/2) |
| l7-slippage.json | `screens[7].prose` | Two pieces for the engine. `slippage_bp` is the square-root model; it uses $\|q\|$, so ... | correct | page grader exit 0; script check mut.l7.s7.t3, t3b, t8, t10 |
| l7-slippage.json | `screens[7].question` | Complete `slippage_bp` and `capped_qty`. | correct | page grader exit 0; script check mut.l7.s7.t3, t3b, t8, t10 |
| l7-slippage.json | `screens[7].widget.solution` | model solution passes every hidden test; the starter fails | correct | page grader exit 0; script check mut.l7.s7.t3, t3b, t8, t10 |
| l7-slippage.json | `screens[7].widget.how` | Check runs 13 hidden tests. Six are impacts (zero and negative orders, a smaller $c$), ... | correct | page grader exit 0; script check mut.l7.s7.t3, t3b, t8, t10 |
| l7-slippage.json | `screens[7].hints[0].text` | Both functions work on the size, then put the sign back. | correct | page grader exit 0; script check mut.l7.s7.t3, t3b, t8, t10 |
| l7-slippage.json | `screens[7].hints[1].text` | `math.sqrt(abs(qty) / adv_shares)`; the cap is `int(max_participation * volume)`. | correct | page grader exit 0; script check mut.l7.s7.t3, t3b, t8, t10 |
| l7-slippage.json | `screens[7].hints[2].text` | `return int(np.sign(qty)) * min(abs(int(qty)), cap)`. | correct | page grader exit 0; script check mut.l7.s7.t3, t3b, t8, t10 |
| l7-slippage.json | `screens[7].feedback.correct` | Both pass, including a sale and a day with no volume. | correct | page grader exit 0; script check mut.l7.s7.t3, t3b, t8, t10 |
| l7-slippage.json | `screens[7].feedback.generic` | Not quite right. Read the first failing case. | correct | page grader exit 0; script check mut.l7.s7.t3, t3b, t8, t10 |
| l7-slippage.json | `screens[7].feedback.byKey.test-3` | A sale raised an error or a negative impact. Use `abs(qty)`. | correct | page grader exit 0; script check mut.l7.s7.t3, t3b, t8, t10 |
| l7-slippage.json | `screens[7].feedback.byKey.test-8` | A capped sale lost its sign. Cap the size, then multiply by `np.sign(qty)`. | correct | page grader exit 0; script check mut.l7.s7.t3, t3b, t8, t10 |
| l7-slippage.json | `screens[7].feedback.byKey.test-10` | On a day with no volume nothing fills: the cap is 0. | correct | page grader exit 0; script check mut.l7.s7.t3, t3b, t8, t10 |
| l7-slippage.json | `screens[7].explain.text` | `abs(qty)` makes sales pay impact like buys. The cap is the edge case: with no volume i... | correct | page grader exit 0; script check mut.l7.s7.t3, t3b, t8, t10 |
| l7-slippage.json | `screens[8].prose` | Now the engine. `book_scale` multiplies the targets and the starting cash. Each fill mo... | correct | page grader exit 0; mutants first fail test 1; script check l7.s8.half, l7.s8.far; signal-day volume is known at the close |
| l7-slippage.json | `screens[8].question` | Complete the fill inside `backtest_with_impact`. | correct | page grader exit 0; mutants first fail test 1; script check l7.s8.half, l7.s8.far; signal-day volume is known at the close |
| l7-slippage.json | `screens[8].widget.solution` | model solution passes every hidden test; the starter fails | correct | page grader exit 0; mutants first fail test 1; script check l7.s8.half, l7.s8.far; signal-day volume is known at the close |
| l7-slippage.json | `screens[8].widget.how` | Check runs 7 hidden tests: every row of `hand_bars()` at two book sizes and with no imp... | correct | page grader exit 0; mutants first fail test 1; script check l7.s8.half, l7.s8.far; signal-day volume is known at the close |
| l7-slippage.json | `screens[8].hints[0].text` | Impact first, then the moved price, then the fill with its fees. | correct | page grader exit 0; mutants first fail test 1; script check l7.s8.half, l7.s8.far; signal-day volume is known at the close |
| l7-slippage.json | `screens[8].hints[1].text` | `bp = slippage_bp(q, vols[t - 1], sigma, c)`; the price moves by `np.sign(q) * bp / 10_... | correct | page grader exit 0; mutants first fail test 1; script check l7.s8.half, l7.s8.far; signal-day volume is known at the close |
| l7-slippage.json | `screens[8].hints[2].text` | `price = opens[t] * (1 + np.sign(q) * bp / 10_000)`, then `pf.fill(q, price, trade_cost... | correct | page grader exit 0; mutants first fail test 1; script check l7.s8.half, l7.s8.far; signal-day volume is known at the close |
| l7-slippage.json | `screens[8].feedback.correct` | Fills now cost more as the book grows. | correct | page grader exit 0; mutants first fail test 1; script check l7.s8.half, l7.s8.far; signal-day volume is known at the close |
| l7-slippage.json | `screens[8].feedback.generic` | Not quite right. Check the volume you divide by and the sign of the price move. | correct | page grader exit 0; mutants first fail test 1; script check l7.s8.half, l7.s8.far; signal-day volume is known at the close |
| l7-slippage.json | `screens[8].feedback.byKey.test-1` | Your rows differ on the hand frame. Use the signal day's volume, `vols[t - 1]`. Move a ... | correct | page grader exit 0; mutants first fail test 1; script check l7.s8.half, l7.s8.far; signal-day volume is known at the close |
| l7-slippage.json | `screens[8].explain.text` | Using `vols[t - 1]` keeps the model honest: the fill day's volume is known only after i... | correct | page grader exit 0; mutants first fail test 1; script check l7.s8.half, l7.s8.far; signal-day volume is known at the close |
| l7-slippage.json | `screens[9].prose` | A portfolio manager wants to buy £2m of a share that trades £40m a day, with daily vola... | correct | script check l7.s9: 33.5 bp of £2m |
| l7-slippage.json | `screens[9].question` | What impact cost should the desk quote, in £? | correct | script check l7.s9: 33.5 bp of £2m |
| l7-slippage.json | `screens[9].widget.answer` | 6708.2 | correct | script check l7.s9: 33.5 bp of £2m |
| l7-slippage.json | `screens[9].widget.accept` | About £6,708: $0.015 \times \sqrt{0.05} = 33.5$ bp of £2m. | correct | script check l7.s9: 33.5 bp of £2m |
| l7-slippage.json | `screens[9].widget.wrong[0].value` | 1500 | correct | script check l7.s9: 33.5 bp of £2m |
| l7-slippage.json | `screens[9].widget.wrong[1].value` | 33.54 | correct | script check l7.s9: 33.5 bp of £2m |
| l7-slippage.json | `screens[9].hints[0].text` | $Q/V$ can be in £ as well as shares. | correct | script check l7.s9: 33.5 bp of £2m |
| l7-slippage.json | `screens[9].hints[1].text` | £2m / £40m = 0.05; $\sqrt{0.05} = 0.2236$. | correct | script check l7.s9: 33.5 bp of £2m |
| l7-slippage.json | `screens[9].hints[2].text` | $0.015 \times 0.2236 = 0.003354$, times £2m. | correct | script check l7.s9: 33.5 bp of £2m |
| l7-slippage.json | `screens[9].feedback.correct` | About 33.5 bp, or £6,708, before the spread and commission. | correct | script check l7.s9: 33.5 bp of £2m |
| l7-slippage.json | `screens[9].feedback.generic` | Not quite right. Work out $Q/V$, the impact as a fraction, then times £2m. | correct | script check l7.s9: 33.5 bp of £2m |
| l7-slippage.json | `screens[9].feedback.byKey.no-root` | You used $Q/V$ without the square root. | correct | script check l7.s9: 33.5 bp of £2m |
| l7-slippage.json | `screens[9].feedback.byKey.bp` | That is the impact in bp. The desk quotes it in £. | correct | script check l7.s9: 33.5 bp of £2m |
| l7-slippage.json | `screens[9].explain.text` | The order is 5% of the day, so impact is $0.015 \times \sqrt{0.05} = 0.0034$. On £2m th... | correct | script check l7.s9: 33.5 bp of £2m |
| l7-slippage.json | `screens[10].prose` | We ran your `backtest_with_impact` on `make_bars()` with the lookback-2 rule, the one t... | correct | script check l7.s10 rows (fees only 0.28 at every size to 3 places); fresh seeds l7.fresh.monotone |
| l7-slippage.json | `screens[10].question` | What should the results note say about capacity? | correct | script check l7.s10 rows (fees only 0.28 at every size to 3 places); fresh seeds l7.fresh.monotone |
| l7-slippage.json | `screens[10].widget.options[0].text` | The edge survives only below about £100k; at any useful size impact turns it into a loss. | correct | script check l7.s10 rows (fees only 0.28 at every size to 3 places); fresh seeds l7.fresh.monotone |
| l7-slippage.json | `screens[10].widget.options[1].text` | It runs at any size with a Sharpe of 0.28. | correct | script check l7.s10 rows (fees only 0.28 at every size to 3 places); fresh seeds l7.fresh.monotone |
| l7-slippage.json | `screens[10].widget.options[1].why` | You read the fees-only column. Without impact, size is free, which no market allows. | correct | script check l7.s10 rows (fees only 0.28 at every size to 3 places); fresh seeds l7.fresh.monotone |
| l7-slippage.json | `screens[10].widget.options[2].text` | It works best at £10m, where profits are largest. | correct | script check l7.s10 rows (fees only 0.28 at every size to 3 places); fresh seeds l7.fresh.monotone |
| l7-slippage.json | `screens[10].widget.options[2].why` | You assumed profit scales with the book. Impact grows faster than the book, so losses g... | correct | script check l7.s10 rows (fees only 0.28 at every size to 3 places); fresh seeds l7.fresh.monotone |
| l7-slippage.json | `screens[10].widget.options[3].text` | A smaller $c$ would fix it, so the capacity is unknown. | correct | script check l7.s10 rows (fees only 0.28 at every size to 3 places); fresh seeds l7.fresh.monotone |
| l7-slippage.json | `screens[10].widget.options[3].why` | You changed the model to suit the result. $c$ near 1 is the desk's estimate; choosing i... | correct | script check l7.s10 rows (fees only 0.28 at every size to 3 places); fresh seeds l7.fresh.monotone |
| l7-slippage.json | `screens[10].hints[0].text` | Find where the impact column turns negative. | correct | script check l7.s10 rows (fees only 0.28 at every size to 3 places); fresh seeds l7.fresh.monotone |
| l7-slippage.json | `screens[10].hints[1].text` | Between £30k and £100k. | correct | script check l7.s10 rows (fees only 0.28 at every size to 3 places); fresh seeds l7.fresh.monotone |
| l7-slippage.json | `screens[10].hints[2].text` | Fees-only says size is free; impact says it is not. | correct | script check l7.s10 rows (fees only 0.28 at every size to 3 places); fresh seeds l7.fresh.monotone |
| l7-slippage.json | `screens[10].feedback.correct` | A size-blind backtest reports a capacity the rule does not have. | correct | script check l7.s10 rows (fees only 0.28 at every size to 3 places); fresh seeds l7.fresh.monotone |
| l7-slippage.json | `screens[10].feedback.generic` | Not quite right. Read the impact column, not the fees-only one. | correct | script check l7.s10 rows (fees only 0.28 at every size to 3 places); fresh seeds l7.fresh.monotone |
| l7-slippage.json | `screens[10].explain.text` | Without impact, the Sharpe never changes with size, so the backtest claims unlimited ca... | correct | script check l7.s10 rows (fees only 0.28 at every size to 3 places); fresh seeds l7.fresh.monotone |
| l7-slippage.json | `summary.ideas[0]` | Slippage is the gap between the real fill and the price the model assumed; large orders... | correct | restates s0 to s10 |
| l7-slippage.json | `summary.ideas[1]` | The square-root model prices impact at $c\,\sigma\sqrt{Q/V}$: 12 bp for 1% of volume at... | correct | restates s0 to s10 |
| l7-slippage.json | `summary.ideas[2]` | A participation cap fills at most 10% of the day's volume and carries the rest; a backt... | correct | restates s0 to s10 |
| l7-slippage.json | `summary.formula.name` | Square-root impact | correct | restates s0 to s10 |
| l7-slippage.json | `summary.formula.tex` | b = c\,\sigma\sqrt{\dfrac{Q}{V}} \times 10^4 \text{ bp}, \qquad \text{fill} = O_{t+1}\l... | correct | restates s0 to s10 |
| l7-slippage.json | `summary.formula.note` | Use the signal day's volume, which is known at its close. | correct | restates s0 to s10 |
| l7-slippage.json | `summary.trap` | A fixed slippage per share, whatever the size: too high for small orders and far too lo... | correct | restates s0 to s10 |
| l7-slippage.json | `quiz[0].prose` | An order of 50,000 shares in a share that trades 1,000,000 a day, with $\sigma$ = 2% an... | correct | script check l7.q0 |
| l7-slippage.json | `quiz[0].question` | What is the impact, in bp? | correct | script check l7.q0 |
| l7-slippage.json | `quiz[0].widget.answer` | 44.72 | correct | script check l7.q0 |
| l7-slippage.json | `quiz[0].widget.accept` | 44.7 bp: $0.02 \times \sqrt{0.05} \times 10^4$. | correct | script check l7.q0 |
| l7-slippage.json | `quiz[0].widget.wrong[0].value` | 10 | correct | script check l7.q0 |
| l7-slippage.json | `quiz[0].feedback.correct` | About 44.7 bp. | correct | script check l7.q0 |
| l7-slippage.json | `quiz[0].feedback.generic` | Not quite right. $Q/V = 0.05$; take its square root. | correct | script check l7.q0 |
| l7-slippage.json | `quiz[0].feedback.byKey.no-root` | You used $Q/V$ without the square root. | correct | script check l7.q0 |
| l7-slippage.json | `quiz[0].explain.text` | $\sqrt{0.05} = 0.224$, and $0.02 \times 0.224 = 0.00447$, which is 44.7 bp. | correct | script check l7.q0 |
| l7-slippage.json | `quiz[1].prose` | The best ask holds 5,000 shares. You buy 300 with a market order. | correct | script check l7.q1: 1.5 bp |
| l7-slippage.json | `quiz[1].question` | What does the order pay beyond the l6 model? | correct | script check l7.q1: 1.5 bp |
| l7-slippage.json | `quiz[1].widget.options[0].text` | Nothing: it fills at the best ask, which the half spread already covers. | correct | script check l7.q1: 1.5 bp |
| l7-slippage.json | `quiz[1].widget.options[1].text` | A square-root impact on top of the half spread | correct | script check l7.q1: 1.5 bp |
| l7-slippage.json | `quiz[1].widget.options[1].why` | You applied the large-order model to a tiny one. It is a fit over many trades; this ord... | correct | script check l7.q1: 1.5 bp |
| l7-slippage.json | `quiz[1].widget.options[2].text` | The next level's price on part of the order | correct | script check l7.q1: 1.5 bp |
| l7-slippage.json | `quiz[1].widget.options[2].why` | You walked the book. 300 shares fit inside the 5,000 at the best ask. | correct | script check l7.q1: 1.5 bp |
| l7-slippage.json | `quiz[1].feedback.correct` | An order inside the best level pays just the half spread. | correct | script check l7.q1: 1.5 bp |
| l7-slippage.json | `quiz[1].feedback.generic` | Not quite right. Does the order fit in the best level? | correct | script check l7.q1: 1.5 bp |
| l7-slippage.json | `quiz[1].explain.text` | All 300 shares fill at the best ask, half a spread above the mid. That is exactly what ... | correct | script check l7.q1: 1.5 bp |
| l7-slippage.json | `quiz[2].prose` | A sale of 250,000 shares on a day that trades 1,500,000, with a 10% participation cap. | correct | cap 150,000, sign kept |
| l7-slippage.json | `quiz[2].question` | What does `capped_qty(-250_000, 1_500_000)` return? | correct | cap 150,000, sign kept |
| l7-slippage.json | `quiz[2].widget.answer` | -150000 | correct | cap 150,000, sign kept |
| l7-slippage.json | `quiz[2].widget.accept` | −150,000: the cap is 150,000 and the sign is kept. | correct | cap 150,000, sign kept |
| l7-slippage.json | `quiz[2].widget.wrong[0].value` | 150000 | correct | cap 150,000, sign kept |
| l7-slippage.json | `quiz[2].widget.wrong[1].value` | -100000 | correct | cap 150,000, sign kept |
| l7-slippage.json | `quiz[2].feedback.correct` | 150,000 sold today; 100,000 wait. | correct | cap 150,000, sign kept |
| l7-slippage.json | `quiz[2].feedback.generic` | Not quite right. Cap the size at 10% of the volume and keep the sign. | correct | cap 150,000, sign kept |
| l7-slippage.json | `quiz[2].feedback.byKey.sign` | You dropped the sign. It is a sale. | correct | cap 150,000, sign kept |
| l7-slippage.json | `quiz[2].feedback.byKey.left` | That is what is left for tomorrow. | correct | cap 150,000, sign kept |
| l7-slippage.json | `quiz[2].explain.text` | The cap is $0.1 \times 1{,}500{,}000 = 150{,}000$. The sale fills that much today, with... | correct | cap 150,000, sign kept |
| l7-slippage.json | `quiz[3].prose` | Under the square-root model an order of 10,000 shares costs £1,200 in impact. | correct | script check l7.q3: 4^(3/2) = 8 |
| l7-slippage.json | `quiz[3].question` | What does an order of 40,000 shares in the same share cost, in £? | correct | script check l7.q3: 4^(3/2) = 8 |
| l7-slippage.json | `quiz[3].widget.answer` | 9600 | correct | script check l7.q3: 4^(3/2) = 8 |
| l7-slippage.json | `quiz[3].widget.accept` | £9,600: $4^{3/2} = 8$ times £1,200. | correct | script check l7.q3: 4^(3/2) = 8 |
| l7-slippage.json | `quiz[3].widget.wrong[0].value` | 4800 | correct | script check l7.q3: 4^(3/2) = 8 |
| l7-slippage.json | `quiz[3].widget.wrong[1].value` | 2400 | correct | script check l7.q3: 4^(3/2) = 8 |
| l7-slippage.json | `quiz[3].feedback.correct` | Eight times as much. | correct | script check l7.q3: 4^(3/2) = 8 |
| l7-slippage.json | `quiz[3].feedback.generic` | Not quite right. Cost grows like $Q^{3/2}$. | correct | script check l7.q3: 4^(3/2) = 8 |
| l7-slippage.json | `quiz[3].feedback.byKey.linear` | You scaled the cost with the size. Each share also costs more, by $\sqrt{4} = 2$. | correct | script check l7.q3: 4^(3/2) = 8 |
| l7-slippage.json | `quiz[3].feedback.byKey.per-share` | You doubled the cost per share but forgot there are four times the shares. | correct | script check l7.q3: 4^(3/2) = 8 |
| l7-slippage.json | `quiz[3].explain.text` | Four times the shares, each paying twice the impact: $4 \times 2 = 8$ times £1,200, £9,... | correct | script check l7.q3: 4^(3/2) = 8 |
| l8-catching-look-ahead.json | `objectives[0]` | Write a test that fails if the engine ever peeks at the future. | correct | non-anticipation: f(x[1:c]) = f(x[1:n])[1:c] (Chan, Quantitative Trading ch. 3 (look-ahead bias); López de Prado, AFML ch. 11) |
| l8-catching-look-ahead.json | `objectives[1]` | Explain why a modest Sharpe proves nothing about look-ahead. | correct | non-anticipation: f(x[1:c]) = f(x[1:n])[1:c] (Chan, Quantitative Trading ch. 3 (look-ahead bias); López de Prado, AFML ch. 11) |
| l8-catching-look-ahead.json | `screens[0].prose` | Two engines run the lookback-1 rule on `make_bars()`. Engine A holds 10,000 shares. Eng... | correct | script check l8.060.honest_engine, l8.060.scaled_engine; a constant scale leaves a Sharpe unchanged |
| l8-catching-look-ahead.json | `screens[0].question` | How could you tell which engine peeks? | correct | script check l8.060.honest_engine, l8.060.scaled_engine; a constant scale leaves a Sharpe unchanged |
| l8-catching-look-ahead.json | `screens[0].widget.options[0].text` | Run each on the data up to a date and on all of it, and compare the rows before that date. | correct | script check l8.060.honest_engine, l8.060.scaled_engine; a constant scale leaves a Sharpe unchanged |
| l8-catching-look-ahead.json | `screens[0].widget.options[1].text` | The one with the higher Sharpe peeks. | correct | script check l8.060.honest_engine, l8.060.scaled_engine; a constant scale leaves a Sharpe unchanged |
| l8-catching-look-ahead.json | `screens[0].widget.options[1].why` | You looked for the leak in the result. Both Sharpes are 0.60, and a small leak can leav... | correct | script check l8.060.honest_engine, l8.060.scaled_engine; a constant scale leaves a Sharpe unchanged |
| l8-catching-look-ahead.json | `screens[0].widget.options[2].text` | Neither peeks: both Sharpes are below 2. | correct | script check l8.060.honest_engine, l8.060.scaled_engine; a constant scale leaves a Sharpe unchanged |
| l8-catching-look-ahead.json | `screens[0].widget.options[2].why` | You trusted a Sharpe below 2. That rule catches loud leaks only; a quiet one passes it. | correct | script check l8.060.honest_engine, l8.060.scaled_engine; a constant scale leaves a Sharpe unchanged |
| l8-catching-look-ahead.json | `screens[0].widget.options[3].text` | Run both on a new seed and see which one fails. | correct | script check l8.060.honest_engine, l8.060.scaled_engine; a constant scale leaves a Sharpe unchanged |
| l8-catching-look-ahead.json | `screens[0].widget.options[3].why` | You changed the data. A leaky engine runs happily on any seed; it just keeps peeking. | correct | script check l8.060.honest_engine, l8.060.scaled_engine; a constant scale leaves a Sharpe unchanged |
| l8-catching-look-ahead.json | `screens[0].hints[0].text` | Which engine's past would change if the future changed? | correct | script check l8.060.honest_engine, l8.060.scaled_engine; a constant scale leaves a Sharpe unchanged |
| l8-catching-look-ahead.json | `screens[0].hints[1].text` | B's vol is computed over the whole series, including the years after each trade. | correct | script check l8.060.honest_engine, l8.060.scaled_engine; a constant scale leaves a Sharpe unchanged |
| l8-catching-look-ahead.json | `screens[0].hints[2].text` | Cut the data: an honest engine's early rows cannot depend on rows that are not there. | correct | script check l8.060.honest_engine, l8.060.scaled_engine; a constant scale leaves a Sharpe unchanged |
| l8-catching-look-ahead.json | `screens[0].feedback.correct` | The curves cannot tell you; cutting the data can. | correct | script check l8.060.honest_engine, l8.060.scaled_engine; a constant scale leaves a Sharpe unchanged |
| l8-catching-look-ahead.json | `screens[0].feedback.generic` | Not quite right. Both results look the same, so the test must change the data, not read... | correct | script check l8.060.honest_engine, l8.060.scaled_engine; a constant scale leaves a Sharpe unchanged |
| l8-catching-look-ahead.json | `screens[0].explain.text` | B's vol uses every close in five years, so its size in 2019 depends on prices from 2023... | correct | script check l8.060.honest_engine, l8.060.scaled_engine; a constant scale leaves a Sharpe unchanged |
| l8-catching-look-ahead.json | `screens[1].prose` | Start with a loud leak. Engine C signs tomorrow's return: `np.sign(close.shift(-1) / cl... | correct | script check l8.s1.rows: only the last row's target differs |
| l8-catching-look-ahead.json | `screens[1].question` | Tap every row where the two runs disagree. | correct | script check l8.s1.rows: only the last row's target differs |
| l8-catching-look-ahead.json | `screens[1].widget.answer` | ["r4"] | correct | script check l8.s1.rows: only the last row's target differs |
| l8-catching-look-ahead.json | `screens[1].hints[0].text` | Compare the target columns, then the shares columns. | correct | script check l8.s1.rows: only the last row's target differs |
| l8-catching-look-ahead.json | `screens[1].feedback.correct` | Only the last row before the cut disagrees, and only in its target. | correct | script check l8.s1.rows: only the last row's target differs |
| l8-catching-look-ahead.json | `screens[1].feedback.generic` | Not quite right. Compare the two target columns and the two shares columns row by row. | correct | script check l8.s1.rows: only the last row's target differs |
| l8-catching-look-ahead.json | `screens[1].feedback.byKey.r1` | Thursday's targets agree: both runs saw Friday's close. Its shares agree too. | correct | script check l8.s1.rows: only the last row's target differs |
| l8-catching-look-ahead.json | `screens[1].feedback.byKey.r0` | Wednesday agrees in both columns. | correct | script check l8.s1.rows: only the last row's target differs |
| l8-catching-look-ahead.json | `screens[1].feedback.byKey.r2` | Friday agrees in both columns. | correct | script check l8.s1.rows: only the last row's target differs |
| l8-catching-look-ahead.json | `screens[1].feedback.byKey.r3` | Monday agrees in both columns. | correct | script check l8.s1.rows: only the last row's target differs |
| l8-catching-look-ahead.json | `screens[1].explain.text` | On 20 April the full run reads 21 April's close and targets 10,000; the cut run has no ... | correct | script check l8.s1.rows: only the last row's target differs |
| l8-catching-look-ahead.json | `screens[2].prose` | What you just did is a **look-ahead check**: run the engine on the data before a cut an... | correct | script check l8.978, l8.s1.rows: shares agree before the cut |
| l8-catching-look-ahead.json | `screens[2].question` | A check that compared only shares, cash and equity would have missed engine C at this c... | correct | script check l8.978, l8.s1.rows: shares agree before the cut |
| l8-catching-look-ahead.json | `screens[2].widget.options[0].text` | The leaky target on 20 April fills at the next open, 21 April, after the cut. | correct | script check l8.978, l8.s1.rows: shares agree before the cut |
| l8-catching-look-ahead.json | `screens[2].widget.options[1].text` | The leak is too small to move equity. | correct | script check l8.978, l8.s1.rows: shares agree before the cut |
| l8-catching-look-ahead.json | `screens[2].widget.options[1].why` | You judged it by size. Engine C's Sharpe is 9.78; the leak is huge, it just shows up a ... | correct | script check l8.978, l8.s1.rows: shares agree before the cut |
| l8-catching-look-ahead.json | `screens[2].widget.options[2].text` | The difference is lost in rounding. | correct | script check l8.978, l8.s1.rows: shares agree before the cut |
| l8-catching-look-ahead.json | `screens[2].widget.options[2].why` | You blamed rounding. The targets differ by 10,000 shares, not by a fraction. | correct | script check l8.978, l8.s1.rows: shares agree before the cut |
| l8-catching-look-ahead.json | `screens[2].widget.options[3].text` | The check should have used noise instead. | correct | script check l8.978, l8.s1.rows: shares agree before the cut |
| l8-catching-look-ahead.json | `screens[2].widget.options[3].why` | You switched tests. Noise after the cut would change the same row, and the shares would... | correct | script check l8.978, l8.s1.rows: shares agree before the cut |
| l8-catching-look-ahead.json | `screens[2].hints[0].text` | When does a target decided on 20 April become shares? | correct | script check l8.978, l8.s1.rows: shares agree before the cut |
| l8-catching-look-ahead.json | `screens[2].hints[1].text` | Orders fill at the next open (l5). | correct | script check l8.978, l8.s1.rows: shares agree before the cut |
| l8-catching-look-ahead.json | `screens[2].hints[2].text` | The shares move on 21 April, which the cut run never reaches. | correct | script check l8.978, l8.s1.rows: shares agree before the cut |
| l8-catching-look-ahead.json | `screens[2].feedback.correct` | So the check compares every column the engine produces, the targets included. | correct | script check l8.978, l8.s1.rows: shares agree before the cut |
| l8-catching-look-ahead.json | `screens[2].feedback.generic` | Not quite right. Ask on which row the 20 April target turns into shares. | correct | script check l8.978, l8.s1.rows: shares agree before the cut |
| l8-catching-look-ahead.json | `screens[2].explain.text` | A decision on row $t$ becomes shares on row $t+1$. At the cut, that row is not there. S... | correct | script check l8.978, l8.s1.rows: shares agree before the cut |
| l8-catching-look-ahead.json | `screens[3].prose` | A second form of the check keeps the rows after the cut but replaces their prices with ... | correct | script check l8.vol, l8.s3.rows; validation l10 is scaling with future data |
| l8-catching-look-ahead.json | `screens[3].question` | Why does engine B disagree on every row, not just the last? | correct | script check l8.vol, l8.s3.rows; validation l10 is scaling with future data |
| l8-catching-look-ahead.json | `screens[3].widget.options[0].text` | Its scale uses the vol of the whole series, so every day's size depends on the future. | correct | script check l8.vol, l8.s3.rows; validation l10 is scaling with future data |
| l8-catching-look-ahead.json | `screens[3].widget.options[1].text` | It reads tomorrow's close, like engine C. | correct | script check l8.vol, l8.s3.rows; validation l10 is scaling with future data |
| l8-catching-look-ahead.json | `screens[3].widget.options[1].why` | You took B for C. C changes only the last row; B uses one number from every row. | correct | script check l8.vol, l8.s3.rows; validation l10 is scaling with future data |
| l8-catching-look-ahead.json | `screens[3].widget.options[2].text` | It charges costs differently in the two runs. | correct | script check l8.vol, l8.s3.rows; validation l10 is scaling with future data |
| l8-catching-look-ahead.json | `screens[3].widget.options[2].why` | You looked at costs. Neither run charges any; the targets differ before any fill. | correct | script check l8.vol, l8.s3.rows; validation l10 is scaling with future data |
| l8-catching-look-ahead.json | `screens[3].widget.options[3].text` | The cut run is wrong, not the engine. | correct | script check l8.vol, l8.s3.rows; validation l10 is scaling with future data |
| l8-catching-look-ahead.json | `screens[3].widget.options[3].why` | You trusted the full run. The cut run sees only what was known then: it is the honest one. | correct | script check l8.vol, l8.s3.rows; validation l10 is scaling with future data |
| l8-catching-look-ahead.json | `screens[3].hints[0].text` | Compare 4,106 and 4,070 with the scale $0.005 / \text{vol}$. | correct | script check l8.vol, l8.s3.rows; validation l10 is scaling with future data |
| l8-catching-look-ahead.json | `screens[3].hints[1].text` | Over five years vol is 1.218%; over the first 600 rows it is 1.228%. | correct | script check l8.vol, l8.s3.rows; validation l10 is scaling with future data |
| l8-catching-look-ahead.json | `screens[3].hints[2].text` | Each target uses a vol computed from rows that include the future. | correct | script check l8.vol, l8.s3.rows; validation l10 is scaling with future data |
| l8-catching-look-ahead.json | `screens[3].feedback.correct` | One full-sample number reaches back into every row. | correct | script check l8.vol, l8.s3.rows; validation l10 is scaling with future data |
| l8-catching-look-ahead.json | `screens[3].feedback.generic` | Not quite right. Look at what the targets are scaled by. | correct | script check l8.vol, l8.s3.rows; validation l10 is scaling with future data |
| l8-catching-look-ahead.json | `screens[3].explain.text` | Five years give vol 1.218% and a size of 4,106; 600 rows give 1.228% and 4,070. Every t... | correct | script check l8.vol, l8.s3.rows; validation l10 is scaling with future data |
| l8-catching-look-ahead.json | `screens[4].prose` | Now both forms in one function. `run(bars)` returns a DataFrame: one row per bar, colum... | correct | page grader exit 0; six mutants first fail tests 1, 2, 7, 8, 9, 9; script check l8.check.lesson, l8.fresh |
| l8-catching-look-ahead.json | `screens[4].question` | Complete `lookahead_check`. | correct | page grader exit 0; six mutants first fail tests 1, 2, 7, 8, 9, 9; script check l8.check.lesson, l8.fresh |
| l8-catching-look-ahead.json | `screens[4].widget.solution` | model solution passes every hidden test; the starter fails | correct | page grader exit 0; six mutants first fail tests 1, 2, 7, 8, 9, 9; script check l8.check.lesson, l8.fresh |
| l8-catching-look-ahead.json | `screens[4].widget.how` | Check runs 9 hidden tests on `make_bars(500)`: the honest engine with and without costs... | correct | page grader exit 0; six mutants first fail tests 1, 2, 7, 8, 9, 9; script check l8.check.lesson, l8.fresh |
| l8-catching-look-ahead.json | `screens[4].hints[0].text` | Three runs: all the data, the data before the cut, and the noisy data. | correct | page grader exit 0; six mutants first fail tests 1, 2, 7, 8, 9, 9; script check l8.check.lesson, l8.fresh |
| l8-catching-look-ahead.json | `screens[4].hints[1].text` | `part = run(bars.iloc[:cut])` and `noisy = run(noise_after(bars, cut)).iloc[:cut]`. | correct | page grader exit 0; six mutants first fail tests 1, 2, 7, 8, 9, 9; script check l8.check.lesson, l8.fresh |
| l8-catching-look-ahead.json | `screens[4].hints[2].text` | `same` is `a.shape == b.shape and np.allclose(a.to_numpy(float), b.to_numpy(float), rto... | correct | page grader exit 0; six mutants first fail tests 1, 2, 7, 8, 9, 9; script check l8.check.lesson, l8.fresh |
| l8-catching-look-ahead.json | `screens[4].feedback.correct` | True for the honest engines, False for every leak. | correct | page grader exit 0; six mutants first fail tests 1, 2, 7, 8, 9, 9; script check l8.check.lesson, l8.fresh |
| l8-catching-look-ahead.json | `screens[4].feedback.generic` | Not quite right. Read the first failing case: it names the engine your check misjudged. | correct | page grader exit 0; six mutants first fail tests 1, 2, 7, 8, 9, 9; script check l8.check.lesson, l8.fresh |
| l8-catching-look-ahead.json | `screens[4].feedback.byKey.test-1` | The honest engine failed your check. Compare only the first `cut` rows of each run. | correct | page grader exit 0; six mutants first fail tests 1, 2, 7, 8, 9, 9; script check l8.check.lesson, l8.fresh |
| l8-catching-look-ahead.json | `screens[4].feedback.byKey.test-2` | Engine C passed. Compare every column, the targets included. | correct | page grader exit 0; six mutants first fail tests 1, 2, 7, 8, 9, 9; script check l8.check.lesson, l8.fresh |
| l8-catching-look-ahead.json | `screens[4].feedback.byKey.test-7` | An engine with a row missing passed. Check that the shapes match before the values. | correct | page grader exit 0; six mutants first fail tests 1, 2, 7, 8, 9, 9; script check l8.check.lesson, l8.fresh |
| l8-catching-look-ahead.json | `screens[4].feedback.byKey.test-8` | A leaky engine passed the cut form by chance: its padded last signal matched. Run the n... | correct | page grader exit 0; six mutants first fail tests 1, 2, 7, 8, 9, 9; script check l8.check.lesson, l8.fresh |
| l8-catching-look-ahead.json | `screens[4].feedback.byKey.test-9` | A leak of one part in a million passed. Compare to within 1e-9, with `rtol=0`. | correct | page grader exit 0; six mutants first fail tests 1, 2, 7, 8, 9, 9; script check l8.check.lesson, l8.fresh |
| l8-catching-look-ahead.json | `screens[4].explain.text` | `rtol=0` makes the tolerance absolute: 1e-9 of a share or a pound. The shape check stop... | correct | page grader exit 0; six mutants first fail tests 1, 2, 7, 8, 9, 9; script check l8.check.lesson, l8.fresh |
| l8-catching-look-ahead.json | `screens[5].prose` | A colleague's test runs the check once per engine, with `cut = len(bars)`. It passes on... | correct | derivation: at cut = n both runs read the same frame |
| l8-catching-look-ahead.json | `screens[5].question` | Why did engine C pass? | correct | derivation: at cut = n both runs read the same frame |
| l8-catching-look-ahead.json | `screens[5].widget.options[0].text` | With nothing after the cut, both runs see the same data, so even a leak agrees. | correct | derivation: at cut = n both runs read the same frame |
| l8-catching-look-ahead.json | `screens[5].widget.options[1].text` | Engine C was fixed since the last screen. | correct | derivation: at cut = n both runs read the same frame |
| l8-catching-look-ahead.json | `screens[5].widget.options[1].why` | You assumed the engine changed. It did not; the test cannot see it at this cut. | correct | derivation: at cut = n both runs read the same frame |
| l8-catching-look-ahead.json | `screens[5].widget.options[2].text` | The noise was too weak to matter. | correct | derivation: at cut = n both runs read the same frame |
| l8-catching-look-ahead.json | `screens[5].widget.options[2].why` | You blamed the noise. At `len(bars)` there are no rows after the cut to replace. | correct | derivation: at cut = n both runs read the same frame |
| l8-catching-look-ahead.json | `screens[5].widget.options[3].text` | It got lucky with the seed. | correct | derivation: at cut = n both runs read the same frame |
| l8-catching-look-ahead.json | `screens[5].widget.options[3].why` | You blamed chance. At the last row, any engine passes every time. | correct | derivation: at cut = n both runs read the same frame |
| l8-catching-look-ahead.json | `screens[5].hints[0].text` | What is after the cut when `cut = len(bars)`? | correct | derivation: at cut = n both runs read the same frame |
| l8-catching-look-ahead.json | `screens[5].hints[1].text` | Nothing, so the cut run and the full run read the same frame. | correct | derivation: at cut = n both runs read the same frame |
| l8-catching-look-ahead.json | `screens[5].hints[2].text` | Cut in the middle, at several places. | correct | derivation: at cut = n both runs read the same frame |
| l8-catching-look-ahead.json | `screens[5].feedback.correct` | A cut at either end proves nothing; cut in the middle, more than once. | correct | derivation: at cut = n both runs read the same frame |
| l8-catching-look-ahead.json | `screens[5].feedback.generic` | Not quite right. Ask what each run can see when the cut is at the end. | correct | derivation: at cut = n both runs read the same frame |
| l8-catching-look-ahead.json | `screens[5].explain.text` | At the last row nothing is hidden, and at the first nothing is compared. Neither cut ca... | correct | derivation: at cut = n both runs read the same frame |
| l8-catching-look-ahead.json | `screens[6].prose` | Another colleague guards against look-ahead with a test that the Sharpe is below 2, the... | correct | script check l8.060.scaled_engine, l8.978 |
| l8-catching-look-ahead.json | `screens[6].question` | What does the pass tell you about engine B? | correct | script check l8.060.scaled_engine, l8.978 |
| l8-catching-look-ahead.json | `screens[6].widget.options[0].text` | Nothing about look-ahead: B leaks yet reports an ordinary 0.60. | correct | script check l8.060.scaled_engine, l8.978 |
| l8-catching-look-ahead.json | `screens[6].widget.options[1].text` | B has no look-ahead, because its Sharpe is below 2. | correct | script check l8.060.scaled_engine, l8.978 |
| l8-catching-look-ahead.json | `screens[6].widget.options[1].why` | You read a modest Sharpe as proof of honesty. B's leak only rescales its positions, so ... | correct | script check l8.060.scaled_engine, l8.978 |
| l8-catching-look-ahead.json | `screens[6].widget.options[2].text` | B leaks, but too little to matter. | correct | script check l8.060.scaled_engine, l8.978 |
| l8-catching-look-ahead.json | `screens[6].widget.options[2].why` | You judged the leak by its effect today. On real data a full-sample scale can hide a re... | correct | script check l8.060.scaled_engine, l8.978 |
| l8-catching-look-ahead.json | `screens[6].widget.options[3].text` | The bar should be 1 instead of 2. | correct | script check l8.060.scaled_engine, l8.978 |
| l8-catching-look-ahead.json | `screens[6].widget.options[3].why` | You tightened the threshold. A leak can produce any Sharpe; no threshold separates them. | correct | script check l8.060.scaled_engine, l8.978 |
| l8-catching-look-ahead.json | `screens[6].hints[0].text` | What Sharpe did engine B report on the first screen? | correct | script check l8.060.scaled_engine, l8.978 |
| l8-catching-look-ahead.json | `screens[6].hints[1].text` | 0.60, the same as the honest engine. | correct | script check l8.060.scaled_engine, l8.978 |
| l8-catching-look-ahead.json | `screens[6].hints[2].text` | A Sharpe test can flag a loud leak, never prove there is none. | correct | script check l8.060.scaled_engine, l8.978 |
| l8-catching-look-ahead.json | `screens[6].feedback.correct` | A Sharpe test catches loud leaks only; the cut test catches the quiet ones. | correct | script check l8.060.scaled_engine, l8.978 |
| l8-catching-look-ahead.json | `screens[6].feedback.generic` | Not quite right. Recall engine B's Sharpe. | correct | script check l8.060.scaled_engine, l8.978 |
| l8-catching-look-ahead.json | `screens[6].feedback.byKey.clean` | You read a Sharpe below 2 as proof of honesty. B leaks and still reports 0.60. | correct | script check l8.060.scaled_engine, l8.978 |
| l8-catching-look-ahead.json | `screens[6].feedback.byKey.small` | You judged the leak by today's effect. A test must say whether the engine reads the fut... | correct | script check l8.060.scaled_engine, l8.978 |
| l8-catching-look-ahead.json | `screens[6].feedback.byKey.raise` | You tightened the threshold. A leak can give any Sharpe, so no threshold proves its abs... | correct | script check l8.060.scaled_engine, l8.978 |
| l8-catching-look-ahead.json | `screens[6].explain.text` | Engine B's leak changes its size, not its direction, so its Sharpe stays at 0.60. A thr... | correct | script check l8.060.scaled_engine, l8.978 |
| l8-catching-look-ahead.json | `screens[7].prose` | Put the check in the project's `tests/` folder. Write two pytest tests that call `looka... | correct | native pytest replay with the widget's prelude and postlude: script check mut.l8.s7.t1, t2, t3, t5, t7.merged |
| l8-catching-look-ahead.json | `screens[7].question` | Write `test_engine_does_not_peek` and `test_engine_with_costs_does_not_peek`. | correct | native pytest replay with the widget's prelude and postlude: script check mut.l8.s7.t1, t2, t3, t5, t7.merged |
| l8-catching-look-ahead.json | `screens[7].widget.solution` | model solution passes every hidden test; the starter fails | correct | native pytest replay with the widget's prelude and postlude: script check mut.l8.s7.t1, t2, t3, t5, t7.merged |
| l8-catching-look-ahead.json | `screens[7].widget.how` | Check runs 7 hidden tests. The first runs your tests on the honest engines: they must p... | correct | native pytest replay with the widget's prelude and postlude: script check mut.l8.s7.t1, t2, t3, t5, t7.merged |
| l8-catching-look-ahead.json | `screens[7].hints[0].text` | Each test is a loop over cuts with one `assert` inside. | correct | native pytest replay with the widget's prelude and postlude: script check mut.l8.s7.t1, t2, t3, t5, t7.merged |
| l8-catching-look-ahead.json | `screens[7].hints[1].text` | Use the module's names `engine` and `engine_with_costs`, so the hidden checks can swap ... | correct | native pytest replay with the widget's prelude and postlude: script check mut.l8.s7.t1, t2, t3, t5, t7.merged |
| l8-catching-look-ahead.json | `screens[7].hints[2].text` | `for cut in (100, 200, 300): assert lookahead_check(engine, bars, cut)`. | correct | native pytest replay with the widget's prelude and postlude: script check mut.l8.s7.t1, t2, t3, t5, t7.merged |
| l8-catching-look-ahead.json | `screens[7].feedback.correct` | Your tests pass on the honest engines and fail on all five leaks. | correct | native pytest replay with the widget's prelude and postlude: script check mut.l8.s7.t1, t2, t3, t5, t7.merged |
| l8-catching-look-ahead.json | `screens[7].feedback.generic` | Not quite right. Read the first failing check: it names the engine your tests let through. | correct | native pytest replay with the widget's prelude and postlude: script check mut.l8.s7.t1, t2, t3, t5, t7.merged |
| l8-catching-look-ahead.json | `screens[7].feedback.byKey.test-1` | Your tests fail on the honest engines. Check the cuts are inside the data. | correct | native pytest replay with the widget's prelude and postlude: script check mut.l8.s7.t1, t2, t3, t5, t7.merged |
| l8-catching-look-ahead.json | `screens[7].feedback.byKey.test-2` | Engine C passed your tests. Use cuts in the middle of the data, not at its ends. | correct | native pytest replay with the widget's prelude and postlude: script check mut.l8.s7.t1, t2, t3, t5, t7.merged |
| l8-catching-look-ahead.json | `screens[7].feedback.byKey.test-3` | Engine B passed your tests. Call `lookahead_check`, which compares every row. | correct | native pytest replay with the widget's prelude and postlude: script check mut.l8.s7.t1, t2, t3, t5, t7.merged |
| l8-catching-look-ahead.json | `screens[7].feedback.byKey.test-5` | A leaky engine with costs passed. Your second test should check `engine_with_costs`. | correct | native pytest replay with the widget's prelude and postlude: script check mut.l8.s7.t1, t2, t3, t5, t7.merged |
| l8-catching-look-ahead.json | `screens[7].feedback.byKey.test-7` | Write both test functions, each named `test_...`. | wrong | FINDING 2: a missing or misnamed second function first fails test 5; only a merged function reaches test 7 (script check mut.l8.s7.t7.missing, t7.misnamed) |
| l8-catching-look-ahead.json | `screens[7].feedback.byKey.error` | Your code stopped before the tests ran. Read the error below the editor. | correct | native pytest replay with the widget's prelude and postlude: script check mut.l8.s7.t1, t2, t3, t5, t7.merged |
| l8-catching-look-ahead.json | `screens[7].explain.text` | Using the names `engine` and `engine_with_costs` makes the tests about the engine, not ... | correct | native pytest replay with the widget's prelude and postlude: script check mut.l8.s7.t1, t2, t3, t5, t7.merged |
| l8-catching-look-ahead.json | `screens[8].prose` | Both forms test one property. Write the engine as a function $f$ of the bars $x_1, \dot... | correct | script check l8.s8.sameclose: a same-close fill passes the check |
| l8-catching-look-ahead.json | `screens[8].question` | A fourth engine fills at the close of the signal bar instead of the next open. Does the... | correct | script check l8.s8.sameclose: a same-close fill passes the check |
| l8-catching-look-ahead.json | `screens[8].widget.options[0].text` | No: it reads only rows up to $t$, so it passes, though its fills are still too good. | correct | script check l8.s8.sameclose: a same-close fill passes the check |
| l8-catching-look-ahead.json | `screens[8].widget.options[1].text` | Yes: a same-close fill is look-ahead, so the check fails it. | correct | script check l8.s8.sameclose: a same-close fill passes the check |
| l8-catching-look-ahead.json | `screens[8].widget.options[1].why` | You expected the check to catch every timing error. This one uses no future rows; l5's ... | correct | script check l8.s8.sameclose: a same-close fill passes the check |
| l8-catching-look-ahead.json | `screens[8].widget.options[2].text` | Only at some cuts. | correct | script check l8.s8.sameclose: a same-close fill passes the check |
| l8-catching-look-ahead.json | `screens[8].widget.options[2].why` | You treated it as a late leak. It reads nothing after row $t$ at any cut. | correct | script check l8.s8.sameclose: a same-close fill passes the check |
| l8-catching-look-ahead.json | `screens[8].feedback.correct` | The check proves no future rows are read, and nothing more. | correct | script check l8.s8.sameclose: a same-close fill passes the check |
| l8-catching-look-ahead.json | `screens[8].feedback.generic` | Not quite right. Does a same-close fill read any row after $t$? | correct | script check l8.s8.sameclose: a same-close fill passes the check |
| l8-catching-look-ahead.json | `screens[8].explain.text` | The property is about which rows a decision reads. A fill at the signal's close reads r... | correct | script check l8.s8.sameclose: a same-close fill passes the check |
| l8-catching-look-ahead.json | `screens[9].prose` | In the project repository the two tests live in `tests/test_lookahead.py` and run on ev... | correct | pytest l12 (every push) and git l10 (review): pointers checked |
| l8-catching-look-ahead.json | `screens[9].question` | Which answer is honest and complete? | correct | pytest l12 (every push) and git l10 (review): pointers checked |
| l8-catching-look-ahead.json | `screens[9].widget.options[0].text` | A test cuts the data at several dates and replaces the future with noise, on every push | correct | pytest l12 (every push) and git l10 (review): pointers checked |
| l8-catching-look-ahead.json | `screens[9].widget.options[1].text` | Its Sharpe is below 2, so it cannot be peeking at the future | correct | pytest l12 (every push) and git l10 (review): pointers checked |
| l8-catching-look-ahead.json | `screens[9].widget.options[1].why` | You offered the Sharpe as proof. Engine B leaked at 0.60. | correct | pytest l12 (every push) and git l10 (review): pointers checked |
| l8-catching-look-ahead.json | `screens[9].widget.options[2].text` | I was careful to use `shift(1)` everywhere in the code | correct | pytest l12 (every push) and git l10 (review): pointers checked |
| l8-catching-look-ahead.json | `screens[9].widget.options[2].why` | You offered care instead of a test. One missed shift is a typo away, which is why the c... | correct | pytest l12 (every push) and git l10 (review): pointers checked |
| l8-catching-look-ahead.json | `screens[9].widget.options[3].text` | It is impossible to know without seeing live results | correct | pytest l12 (every push) and git l10 (review): pointers checked |
| l8-catching-look-ahead.json | `screens[9].widget.options[3].why` | You gave up too soon. You cannot prove every bug absent, but this property you can test... | correct | pytest l12 (every push) and git l10 (review): pointers checked |
| l8-catching-look-ahead.json | `screens[9].hints[0].text` | What would convince a sceptic who has not read your code? | correct | pytest l12 (every push) and git l10 (review): pointers checked |
| l8-catching-look-ahead.json | `screens[9].hints[1].text` | A test that changes the future and shows the past does not move. | correct | pytest l12 (every push) and git l10 (review): pointers checked |
| l8-catching-look-ahead.json | `screens[9].hints[2].text` | Name the test, how it cuts, and when it runs. | correct | pytest l12 (every push) and git l10 (review): pointers checked |
| l8-catching-look-ahead.json | `screens[9].feedback.correct` | Evidence a reviewer can rerun, not a promise. | correct | pytest l12 (every push) and git l10 (review): pointers checked |
| l8-catching-look-ahead.json | `screens[9].feedback.generic` | Not quite right. Pick the answer a sceptic could check for themselves. | correct | pytest l12 (every push) and git l10 (review): pointers checked |
| l8-catching-look-ahead.json | `screens[9].explain.text` | The honest answer names a test anyone can rerun. A complete one also says what it does ... | correct | pytest l12 (every push) and git l10 (review): pointers checked |
| l8-catching-look-ahead.json | `summary.ideas[0]` | Cut the data: an honest engine's rows before the cut are identical whether or not the l... | correct | restates s0 to s8 |
| l8-catching-look-ahead.json | `summary.ideas[1]` | Compare every column, the decisions included: a leak at the cut shows in the target a r... | correct | restates s0 to s8 |
| l8-catching-look-ahead.json | `summary.ideas[2]` | A Sharpe below 2 proves nothing: a full-sample scaling leak reports an ordinary 0.60. T... | correct | restates s0 to s8 |
| l8-catching-look-ahead.json | `summary.formula.name` | No look-ahead | correct | restates s0 to s8 |
| l8-catching-look-ahead.json | `summary.formula.tex` | f(x_{1:c}) = f(x_{1:n})_{1:c} \quad \text{for every } 1 < c < n | correct | restates s0 to s8 |
| l8-catching-look-ahead.json | `summary.formula.note` | And the same with the rows after $c$ replaced by noise. | correct | restates s0 to s8 |
| l8-catching-look-ahead.json | `summary.trap` | Testing that the Sharpe is not too high. A quiet leak, such as a full-sample volatility... | correct | restates s0 to s8 |
| l8-catching-look-ahead.json | `quiz[0].prose` | An engine fills at the next open. Its signal on row $t$ reads the close of row $t + 1$. | correct | script check l8.s1.rows |
| l8-catching-look-ahead.json | `quiz[0].question` | At a cut $c$, which column of row $c - 1$ shows the leak? | correct | script check l8.s1.rows |
| l8-catching-look-ahead.json | `quiz[0].widget.options[0].text` | The target | correct | script check l8.s1.rows |
| l8-catching-look-ahead.json | `quiz[0].widget.options[1].text` | The equity | correct | script check l8.s1.rows |
| l8-catching-look-ahead.json | `quiz[0].widget.options[1].why` | You looked at the result. The order from row $c - 1$ fills on row $c$, after the cut. | correct | script check l8.s1.rows |
| l8-catching-look-ahead.json | `quiz[0].widget.options[2].text` | None: the leak is invisible | correct | script check l8.s1.rows |
| l8-catching-look-ahead.json | `quiz[0].widget.options[2].why` | You missed the decision column. The target on row $c - 1$ differs between the runs. | correct | script check l8.s1.rows |
| l8-catching-look-ahead.json | `quiz[0].feedback.correct` | The decision differs; the fill is after the cut. | correct | script check l8.s1.rows |
| l8-catching-look-ahead.json | `quiz[0].feedback.generic` | Not quite right. Which column is decided on row $c - 1$ itself? | correct | script check l8.s1.rows |
| l8-catching-look-ahead.json | `quiz[0].explain.text` | The target on row $c - 1$ reads row $c$, which the cut run lacks. Its fill lands on row... | correct | script check l8.s1.rows |
| l8-catching-look-ahead.json | `quiz[1].prose` | Four bugs in four engines. | correct | restates s8 |
| l8-catching-look-ahead.json | `quiz[1].question` | Which does the look-ahead check catch? Select all that apply. | correct | restates s8 |
| l8-catching-look-ahead.json | `quiz[1].widget.options[0].text` | A signal from `close.shift(-1)` | correct | restates s8 |
| l8-catching-look-ahead.json | `quiz[1].widget.options[1].text` | A signal from `rolling(5, center=True).mean()` | correct | restates s8 |
| l8-catching-look-ahead.json | `quiz[1].widget.options[2].text` | Costs added to cash instead of taken off | correct | restates s8 |
| l8-catching-look-ahead.json | `quiz[1].widget.options[2].why` | You treated a cost bug as look-ahead. It reads no future rows, so the check passes it. | correct | restates s8 |
| l8-catching-look-ahead.json | `quiz[1].widget.options[3].text` | Fills at the close of the signal bar | correct | restates s8 |
| l8-catching-look-ahead.json | `quiz[1].widget.options[3].why` | You treated a bad fill as look-ahead. It reads only row $t$, so the check passes it. | correct | restates s8 |
| l8-catching-look-ahead.json | `quiz[1].feedback.correct` | The check catches reads of future rows, and only those. | correct | restates s8 |
| l8-catching-look-ahead.json | `quiz[1].feedback.generic` | Not quite right. Ask which bugs read a row after $t$. | correct | restates s8 |
| l8-catching-look-ahead.json | `quiz[1].explain.text` | A shifted or centred window reads rows after $t$, so cutting the data changes earlier r... | correct | restates s8 |
| l8-catching-look-ahead.json | `quiz[2].prose` | A test runs `lookahead_check(engine, bars, 0)`. | correct | script check l8.q2.empty |
| l8-catching-look-ahead.json | `quiz[2].question` | What can it catch? | correct | script check l8.q2.empty |
| l8-catching-look-ahead.json | `quiz[2].widget.options[0].text` | Nothing: it compares no rows | correct | script check l8.q2.empty |
| l8-catching-look-ahead.json | `quiz[2].widget.options[1].text` | Every leak, since every row is after the cut | correct | script check l8.q2.empty |
| l8-catching-look-ahead.json | `quiz[2].widget.options[1].why` | You counted the rows after the cut. The check compares the rows before it, and there ar... | correct | script check l8.q2.empty |
| l8-catching-look-ahead.json | `quiz[2].widget.options[2].text` | Leaks in the first row only | correct | script check l8.q2.empty |
| l8-catching-look-ahead.json | `quiz[2].widget.options[2].why` | With `cut = 0`, even the first row is outside the comparison. | correct | script check l8.q2.empty |
| l8-catching-look-ahead.json | `quiz[2].feedback.correct` | An empty comparison catches nothing. | correct | script check l8.q2.empty |
| l8-catching-look-ahead.json | `quiz[2].feedback.generic` | Not quite right. How many rows lie before the cut? | correct | script check l8.q2.empty |
| l8-catching-look-ahead.json | `quiz[2].explain.text` | With the cut at 0 there are no rows to compare, so nothing can be caught. Our engines e... | correct | script check l8.q2.empty |
| review-2.json | `items[0].prose` | At Thursday's close a rule decides to sell 500 shares. Friday opens at £48.30 and close... | correct | 500 x 48.30 |
| review-2.json | `items[0].question` | How much cash does the sale bring in, before costs, in £? | correct | 500 x 48.30 |
| review-2.json | `items[0].widget.answer` | 24150 | correct | 500 x 48.30 |
| review-2.json | `items[0].widget.accept` | £24,150: $500 \times 48.30$, Friday's open. | correct | 500 x 48.30 |
| review-2.json | `items[0].widget.wrong[0].value` | 24450 | correct | 500 x 48.30 |
| review-2.json | `items[0].feedback.correct` | The sale fills at Friday's open. | correct | 500 x 48.30 |
| review-2.json | `items[0].feedback.generic` | Not quite right. Which price is the first after Thursday's close? | correct | 500 x 48.30 |
| review-2.json | `items[0].feedback.byKey.close` | You filled at Friday's close. The order fills at the first price after it exists, Frida... | correct | 500 x 48.30 |
| review-2.json | `items[0].explain.text` | Thursday's order trades at Friday's open, £48.30, so it brings in £24,150. Friday's clo... | correct | 500 x 48.30 |
| review-2.json | `items[1].prose` | A buy of 800 shares at £60.00. Commission £0.005 a share, minimum £1; half spread 3 bp. | correct | script check rev2.cost; full 32.80; min 15.40 |
| review-2.json | `items[1].question` | What does the fill cost, in £? | correct | script check rev2.cost; full 32.80; min 15.40 |
| review-2.json | `items[1].widget.answer` | 18.4 | correct | script check rev2.cost; full 32.80; min 15.40 |
| review-2.json | `items[1].widget.accept` | £18.40: $4 + 48{,}000 \times 0.0003$. | correct | script check rev2.cost; full 32.80; min 15.40 |
| review-2.json | `items[1].widget.wrong[0].value` | 32.8 | correct | script check rev2.cost; full 32.80; min 15.40 |
| review-2.json | `items[1].widget.wrong[1].value` | 15.4 | correct | script check rev2.cost; full 32.80; min 15.40 |
| review-2.json | `items[1].feedback.correct` | £4.00 commission and £14.40 spread. | correct | script check rev2.cost; full 32.80; min 15.40 |
| review-2.json | `items[1].feedback.generic` | Not quite right. Commission per share, then 3 bp of the traded value. | correct | script check rev2.cost; full 32.80; min 15.40 |
| review-2.json | `items[1].feedback.byKey.full` | You charged 6 bp, the whole spread. One fill crosses half of it. | correct | script check rev2.cost; full 32.80; min 15.40 |
| review-2.json | `items[1].explain.text` | Commission is $800 \times 0.005 = £4$. The traded value is £48,000 and 3 bp of it is £1... | correct | script check rev2.cost; full 32.80; min 15.40 |
| review-2.json | `items[2].prose` | An order of 72,000 shares in a share that trades 800,000 a day. Daily volatility is 1.5... | correct | script check rev2.impact |
| review-2.json | `items[2].question` | What impact does the square-root model give, in bp? | correct | script check rev2.impact |
| review-2.json | `items[2].widget.answer` | 45 | correct | script check rev2.impact |
| review-2.json | `items[2].widget.accept` | 45 bp: $0.015 \times \sqrt{0.09} \times 10^4$. | correct | script check rev2.impact |
| review-2.json | `items[2].widget.wrong[0].value` | 13.5 | correct | script check rev2.impact |
| review-2.json | `items[2].widget.wrong[1].value` | 450 | correct | script check rev2.impact |
| review-2.json | `items[2].feedback.correct` | 45 bp. | correct | script check rev2.impact |
| review-2.json | `items[2].feedback.generic` | Not quite right. $Q/V = 0.09$; use its square root. | correct | script check rev2.impact |
| review-2.json | `items[2].feedback.byKey.linear` | You used $Q/V = 0.09$ without the square root. | correct | script check rev2.impact |
| review-2.json | `items[2].feedback.byKey.pct` | You used 9 for $Q/V$ instead of 0.09. | correct | script check rev2.impact |
| review-2.json | `items[2].explain.text` | $Q/V = 72{,}000 / 800{,}000 = 0.09$ and $\sqrt{0.09} = 0.3$. So the impact is $0.015 \t... | correct | script check rev2.impact |
| review-2.json | `items[3].prose` | An engine reads `close.shift(-1)` only from row 300 on; before that it is honest. A col... | correct | script check rev2.late |
| review-2.json | `items[3].question` | What does the test report? | correct | script check rev2.late |
| review-2.json | `items[3].widget.options[0].text` | It passes: every row it compares, before row 200, is honest | correct | script check rev2.late |
| review-2.json | `items[3].widget.options[1].text` | It fails at cut 200, where the leak shows in the target | correct | script check rev2.late |
| review-2.json | `items[3].widget.options[1].why` | You expected the leak to reach back. Rows before 200 never read the future, so both run... | correct | script check rev2.late |
| review-2.json | `items[3].widget.options[2].text` | It fails in the noise form, which replaces every row after the cut | correct | script check rev2.late |
| review-2.json | `items[3].widget.options[2].why` | You expected the noise to reach the leak. Both forms compare only rows before the cut, ... | correct | script check rev2.late |
| review-2.json | `items[3].feedback.correct` | A leak that starts late passes early cuts. | correct | script check rev2.late |
| review-2.json | `items[3].feedback.generic` | Not quite right. Which rows does each cut compare? | correct | script check rev2.late |
| review-2.json | `items[3].explain.text` | Each cut compares only the rows before it, and every row before 300 is honest. Cuts at ... | correct | script check rev2.late |
| review-2.json | `items[4].prose` | A slow rule keeps the same target on 200 of its 250 days. | correct | trade_cost(0, p) = 0 |
| review-2.json | `items[4].question` | What do those 200 unchanged days cost in commission under our tariff (minimum £1)? | correct | trade_cost(0, p) = 0 |
| review-2.json | `items[4].widget.answer` | 0 | correct | trade_cost(0, p) = 0 |
| review-2.json | `items[4].widget.accept` | £0: an order of 0 shares is never sent. | correct | trade_cost(0, p) = 0 |
| review-2.json | `items[4].widget.wrong[0].value` | 200 | correct | trade_cost(0, p) = 0 |
| review-2.json | `items[4].feedback.correct` | No trade, no cost. | correct | trade_cost(0, p) = 0 |
| review-2.json | `items[4].feedback.generic` | Not quite right. What order does an unchanged target make? | correct | trade_cost(0, p) = 0 |
| review-2.json | `items[4].explain.text` | An unchanged target gives an order of 0. `trade_cost(0, p)` is 0, so the minimum never ... | correct | trade_cost(0, p) = 0 |
| review-2.json | `items[5].prose` | A buy of 180,000 shares arrives on a day that trades 1,200,000. A careful engine fills ... | correct | script check rev2.cap |
| review-2.json | `items[5].question` | How many shares are still to buy after the second day? | correct | script check rev2.cap |
| review-2.json | `items[5].widget.answer` | 20000 | correct | script check rev2.cap |
| review-2.json | `items[5].widget.accept` | 20,000: 120,000 on day 1, 40,000 on day 2. | correct | script check rev2.cap |
| review-2.json | `items[5].widget.wrong[0].value` | 60000 | correct | script check rev2.cap |
| review-2.json | `items[5].widget.wrong[1].value` | 0 | correct | script check rev2.cap |
| review-2.json | `items[5].feedback.correct` | 120,000 then 40,000: 20,000 still to buy. | correct | script check rev2.cap |
| review-2.json | `items[5].feedback.generic` | Not quite right. Take 10% of each day's volume, one day at a time. | correct | script check rev2.cap |
| review-2.json | `items[5].feedback.byKey.one` | That is what is left after the first day. The second day fills 10% of 400,000, another ... | correct | script check rev2.cap |
| review-2.json | `items[5].feedback.byKey.none` | You filled the rest on day 2. Its cap is 40,000, not 60,000. | correct | script check rev2.cap |
| review-2.json | `items[5].explain.text` | Day 1 fills 10% of 1,200,000, which is 120,000, and leaves 60,000. Day 2 fills 10% of 4... | correct | script check rev2.cap |
| review-2.json | `items[6].prose` | A rule made £120,000 gross over five years, paid £20,000 commission and traded £400m of... | correct | script check rev2.breakeven |
| review-2.json | `items[6].question` | At what half spread, in bp, does it break even? | correct | script check rev2.breakeven |
| review-2.json | `items[6].widget.answer` | 2.5 | correct | script check rev2.breakeven |
| review-2.json | `items[6].widget.accept` | 2.5 bp: $(120{,}000 - 20{,}000) / 400{,}000{,}000 \times 10^4$. | correct | script check rev2.breakeven |
| review-2.json | `items[6].widget.wrong[0].value` | 3 | correct | script check rev2.breakeven |
| review-2.json | `items[6].feedback.correct` | 2.5 bp of edge per £ traded, after commission. | correct | script check rev2.breakeven |
| review-2.json | `items[6].feedback.generic` | Not quite right. Take off the commission, then divide by the traded value. | correct | script check rev2.breakeven |
| review-2.json | `items[6].feedback.byKey.no-comm` | You left the commission in. It is paid whatever the spread. | correct | script check rev2.breakeven |
| review-2.json | `items[6].explain.text` | After commission the rule kept £100,000 on £400m traded, 0.00025 of it, which is 2.5 bp... | correct | script check rev2.breakeven |
| review-2.json | `items[7].prose` | Four engines, four bugs. | correct | restates l8 s8 and quiz 1 |
| review-2.json | `items[7].question` | Which bugs does the look-ahead check catch? Select all that apply. | correct | restates l8 s8 and quiz 1 |
| review-2.json | `items[7].widget.options[0].text` | Positions scaled by `close.pct_change().std()` over the whole series | correct | restates l8 s8 and quiz 1 |
| review-2.json | `items[7].widget.options[1].text` | A signal from a centred rolling mean | correct | restates l8 s8 and quiz 1 |
| review-2.json | `items[7].widget.options[2].text` | Costs added to cash instead of taken off | correct | restates l8 s8 and quiz 1 |
| review-2.json | `items[7].widget.options[2].why` | You treated a cost bug as look-ahead. It reads no later rows, so cutting the data chang... | correct | restates l8 s8 and quiz 1 |
| review-2.json | `items[7].widget.options[3].text` | Fills at the close of the signal bar | correct | restates l8 s8 and quiz 1 |
| review-2.json | `items[7].widget.options[3].why` | You treated an optimistic fill as look-ahead. It reads only row $t$; l5's fill rule gua... | correct | restates l8 s8 and quiz 1 |
| review-2.json | `items[7].feedback.correct` | The check catches reads of later rows, and nothing else. | correct | restates l8 s8 and quiz 1 |
| review-2.json | `items[7].feedback.generic` | Not quite right. Which bugs read rows after $t$? | correct | restates l8 s8 and quiz 1 |
| review-2.json | `items[7].explain.text` | A full-sample vol and a centred window both read rows after $t$, so a cut changes earli... | correct | restates l8 s8 and quiz 1 |
| review-2.json | `items[8].prose` | On `make_bars()`, `signal.shift(1) * r` gives a Sharpe of 0.82 and `signal * r` gives 2... | correct | script check l5.s1.nx, l5.honest |
| review-2.json | `items[8].question` | Why is the next-open figure lower than 0.82? | correct | script check l5.s1.nx, l5.honest |
| review-2.json | `items[8].widget.options[0].text` | The overnight half of each move is paid, not earned | correct | script check l5.s1.nx, l5.honest |
| review-2.json | `items[8].widget.options[1].text` | The engine charges commission and spread | correct | script check l5.s1.nx, l5.honest |
| review-2.json | `items[8].widget.options[1].why` | You blamed costs. These figures are all before costs. | correct | script check l5.s1.nx, l5.honest |
| review-2.json | `items[8].widget.options[2].text` | The engine still leaks a little of the future | correct | script check l5.s1.nx, l5.honest |
| review-2.json | `items[8].widget.options[2].why` | You suspected a leak. The next-open fill is the most honest of the three; it is lower b... | correct | script check l5.s1.nx, l5.honest |
| review-2.json | `items[8].feedback.correct` | Trading later gives up the part of the move that has already happened. | correct | script check l5.s1.nx, l5.honest |
| review-2.json | `items[8].feedback.generic` | Not quite right. What happens between the close and the next open? | correct | script check l5.s1.nx, l5.honest |
| review-2.json | `items[8].explain.text` | In `make_bars()` half of each move is overnight. By the open the price has moved toward... | correct | script check l5.s1.nx, l5.honest |
| homework-2.json | `items[0].prose` | A desk wants to know where a backtest's money went. Write `execution_report`: run the t... | correct | page grader exit 0; mutants first fail tests 1, 1, 3, 5; script check hw2.report |
| homework-2.json | `items[0].question` | Complete `execution_report`. | correct | page grader exit 0; mutants first fail tests 1, 1, 3, 5; script check hw2.report |
| homework-2.json | `items[0].widget.solution` | model solution passes every hidden test; the starter fails | correct | page grader exit 0; mutants first fail tests 1, 1, 3, 5; script check hw2.report |
| homework-2.json | `items[0].widget.how` | Check runs 9 hidden tests on `hand_bars()` and `make_bars(250)`. They compare whole rep... | correct | page grader exit 0; mutants first fail tests 1, 1, 3, 5; script check hw2.report |
| homework-2.json | `items[0].feedback.correct` | Every pound between gross and net is accounted for. | correct | page grader exit 0; mutants first fail tests 1, 1, 3, 5; script check hw2.report |
| homework-2.json | `items[0].feedback.generic` | Not quite right. Read the first failing test. | correct | page grader exit 0; mutants first fail tests 1, 1, 3, 5; script check hw2.report |
| homework-2.json | `items[0].feedback.byKey.test-1` | Your hand-frame report differs. Use the signal day's volume, `vols[t - 1]`, charge the ... | correct | page grader exit 0; mutants first fail tests 1, 1, 3, 5; script check hw2.report |
| homework-2.json | `items[0].feedback.byKey.test-3` | With $c = 0$ the impact must be 0. | correct | page grader exit 0; mutants first fail tests 1, 1, 3, 5; script check hw2.report |
| homework-2.json | `items[0].feedback.byKey.test-5` | With every rate at 0, the £1 minimum commission still applies on each fill. | correct | page grader exit 0; mutants first fail tests 1, 1, 3, 5; script check hw2.report |
| homework-2.json | `items[0].explain.text` | Both runs hold the same shares, so the gap between them is exactly what the fills paid.... | correct | page grader exit 0; mutants first fail tests 1, 1, 3, 5; script check hw2.report |
| homework-2.json | `items[1].prose` | A single cut can miss a leak that starts late. Write `leaky_or_not(run, bars)`: try the... | correct | page grader exit 0; script check mut.hw2.leaky.t1, t5, t7 |
| homework-2.json | `items[1].question` | Complete `leaky_or_not`. | correct | page grader exit 0; script check mut.hw2.leaky.t1, t5, t7 |
| homework-2.json | `items[1].widget.solution` | model solution passes every hidden test; the starter fails | correct | page grader exit 0; script check mut.hw2.leaky.t1, t5, t7 |
| homework-2.json | `items[1].widget.how` | Check runs 8 hidden tests on `make_bars(400)` and `make_bars(600)`: two honest engines ... | correct | page grader exit 0; script check mut.hw2.leaky.t1, t5, t7 |
| homework-2.json | `items[1].feedback.correct` | The late leak is found at the first cut past row 300. | correct | page grader exit 0; script check mut.hw2.leaky.t1, t5, t7 |
| homework-2.json | `items[1].feedback.generic` | Not quite right. Check the five cuts and the order you try them in. | correct | page grader exit 0; script check mut.hw2.leaky.t1, t5, t7 |
| homework-2.json | `items[1].feedback.byKey.test-1` | The honest engine should give None. | correct | page grader exit 0; script check mut.hw2.leaky.t1, t5, t7 |
| homework-2.json | `items[1].feedback.byKey.test-5` | The late engine should fail first at cut 333, the first cut after its leak starts. | correct | page grader exit 0; script check mut.hw2.leaky.t1, t5, t7 |
| homework-2.json | `items[1].feedback.byKey.test-7` | On 600 bars the late engine fails first at cut 400. | correct | page grader exit 0; script check mut.hw2.leaky.t1, t5, t7 |
| homework-2.json | `items[1].explain.text` | Integer division keeps the cuts whole and away from both ends. The late engine passes a... | correct | page grader exit 0; script check mut.hw2.leaky.t1, t5, t7 |
| homework-2.json | `items[2].prose` | Our engine, one decision from start to finish. | correct | restates l5 to l7 |
| homework-2.json | `items[2].question` | Put the events in the order they happen. | correct | restates l5 to l7 |
| homework-2.json | `items[2].widget.lines[0].text` | Bar $t$ closes; the signal reads its close | correct | restates l5 to l7 |
| homework-2.json | `items[2].widget.lines[1].text` | The target is set and the order $q_t = \text{target}_t - \text{target}_{t-1}$ is queued | correct | restates l5 to l7 |
| homework-2.json | `items[2].widget.lines[2].text` | Bar $t+1$ opens; the order fills at $O_{t+1}$, moved by its impact | correct | restates l5 to l7 |
| homework-2.json | `items[2].widget.lines[3].text` | Commission and half the spread come off cash | correct | restates l5 to l7 |
| homework-2.json | `items[2].widget.lines[4].text` | Bar $t+1$ closes; equity is marked at $C_{t+1}$ | correct | restates l5 to l7 |
| homework-2.json | `items[2].widget.answer` | ["e1", "e2", "e3", "e4", "e5"] | correct | restates l5 to l7 |
| homework-2.json | `items[2].feedback.correct` | Decide at one close, fill at the next open, mark at the next close. | correct | restates l5 to l7 |
| homework-2.json | `items[2].feedback.generic` | Not quite right. Nothing can use a price before it prints. | correct | restates l5 to l7 |
| homework-2.json | `items[2].explain.text` | The signal needs the close, the order needs the signal, and the fill needs the next ope... | correct | restates l5 to l7 |
| homework-2.json | `items[3].prose` | At Wednesday's close of £80.00 a rule decides to sell 5,000 shares. Thursday opens at £... | correct | 5,000 x 0.80 |
| homework-2.json | `items[3].question` | How much less cash does the next-open fill bring in than a fill at Wednesday's close, i... | correct | 5,000 x 0.80 |
| homework-2.json | `items[3].widget.answer` | 4000 | correct | 5,000 x 0.80 |
| homework-2.json | `items[3].widget.accept` | £4,000: $5{,}000 \times 0.80$. | correct | 5,000 x 0.80 |
| homework-2.json | `items[3].widget.wrong[0].value` | 0.8 | correct | 5,000 x 0.80 |
| homework-2.json | `items[3].widget.wrong[1].value` | -4000 | correct | 5,000 x 0.80 |
| homework-2.json | `items[3].feedback.correct` | The overnight fall costs £4,000. | correct | 5,000 x 0.80 |
| homework-2.json | `items[3].feedback.generic` | Not quite right. Multiply the shares by the gap. | correct | 5,000 x 0.80 |
| homework-2.json | `items[3].feedback.byKey.per-share` | That is per share; there are 5,000 shares. | correct | 5,000 x 0.80 |
| homework-2.json | `items[3].feedback.byKey.sign` | The question asks how much less, as a positive amount. | correct | 5,000 x 0.80 |
| homework-2.json | `items[3].explain.text` | The sale gets £79.20 instead of £80.00, 80p less on each of 5,000 shares. A same-close ... | correct | 5,000 x 0.80 |
| homework-2.json | `items[4].prose` | A flip buys 20,000 shares at an open of £100.00. The signal day traded 2,000,000 shares... | correct | script check hw2.flip |
| homework-2.json | `items[4].question` | What does the fill cost in all, impact included, in £? | correct | script check hw2.flip |
| homework-2.json | `items[4].widget.answer` | 2900.48 | correct | script check hw2.flip |
| homework-2.json | `items[4].widget.accept` | £2,900.48: impact £2,400, commission £100, spread $2{,}002{,}400 \times 0.0002 = £400.48$. | correct | script check hw2.flip |
| homework-2.json | `items[4].widget.wrong[0].value` | 500 | correct | script check hw2.flip |
| homework-2.json | `items[4].widget.wrong[1].value` | 2900 | correct | script check hw2.flip |
| homework-2.json | `items[4].feedback.correct` | Impact is most of the bill. | correct | script check hw2.flip |
| homework-2.json | `items[4].feedback.generic` | Not quite right. Impact first (12 bp moves the price to £100.12), then commission, then... | correct | script check hw2.flip |
| homework-2.json | `items[4].feedback.byKey.no-impact` | You charged l6's model only. At 1% of volume, impact adds 12 bp. | correct | script check hw2.flip |
| homework-2.json | `items[4].feedback.byKey.mid-spread` | Close: you charged the spread on £100.00. It is charged on the moved price, £100.12. | correct | script check hw2.flip |
| homework-2.json | `items[4].explain.text` | $Q/V = 1\%$ gives 12 bp, so the price moves to £100.12: £2,400 of impact. Commission is... | correct | script check hw2.flip |
| homework-2.json | `items[5].prose` | A rule's gross edge is 6 bp per unit traded. Its orders are flips of $Q$ shares in a sh... | correct | script check hw2.capacity; a flip is twice the book |
| homework-2.json | `items[5].question` | At what order size $Q$ does impact use up the whole edge? | correct | script check hw2.capacity; a flip is twice the book |
| homework-2.json | `items[5].widget.answer` | 5000 | correct | script check hw2.capacity; a flip is twice the book |
| homework-2.json | `items[5].widget.accept` | 5,000 shares: $12\sqrt{100\,Q/V} = 6$ gives $Q/V = 0.25\%$. | correct | script check hw2.capacity; a flip is twice the book |
| homework-2.json | `items[5].widget.wrong[0].value` | 100000 | correct | script check hw2.capacity; a flip is twice the book |
| homework-2.json | `items[5].widget.wrong[1].value` | 50000 | correct | script check hw2.capacity; a flip is twice the book |
| homework-2.json | `items[5].feedback.correct` | Above 5,000 shares a flip, impact costs more than the edge. | correct | script check hw2.capacity; a flip is twice the book |
| homework-2.json | `items[5].feedback.generic` | Not quite right. Solve $0.012\sqrt{Q/V} \times 10^4 = 6$ for $Q$. | correct | script check hw2.capacity; a flip is twice the book |
| homework-2.json | `items[5].feedback.byKey.linear` | You solved as if impact were linear: $0.012 \times (Q/V) \times 10^4 = 6$ gives $Q/V = ... | correct | script check hw2.capacity; a flip is twice the book |
| homework-2.json | `items[5].feedback.byKey.pct` | You used 2.5% for $Q/V$. It is $0.05^2 = 0.0025$, a quarter of a percent. | correct | script check hw2.capacity; a flip is twice the book |
| homework-2.json | `items[5].explain.text` | $0.012\sqrt{Q/V} = 0.0006$, so $\sqrt{Q/V} = 0.05$ and $Q/V = 0.0025$. With $V$ = 2,000... | correct | script check hw2.capacity; a flip is twice the book |
| homework-2.json | `items[6].prose` | A colleague's engine fills at the next open, as ours does, but works out each fill's sp... | correct | the check compares rows, not times within a row: derivation |
| homework-2.json | `items[6].question` | What follows? | correct | the check compares rows, not times within a row: derivation |
| homework-2.json | `items[6].widget.options[0].text` | The check cannot see it: the close it reads is on the fill's own row | correct | the check compares rows, not times within a row: derivation |
| homework-2.json | `items[6].widget.options[1].text` | The cost is honest, since the engine passed the check | correct | the check compares rows, not times within a row: derivation |
| homework-2.json | `items[6].widget.options[1].why` | You read the check as proof of every kind of honesty. A cost worked out from a price pr... | correct | the check compares rows, not times within a row: derivation |
| homework-2.json | `items[6].widget.options[2].text` | The check should fail it, since the close comes after the fill | correct | the check compares rows, not times within a row: derivation |
| homework-2.json | `items[6].widget.options[2].why` | You expected the check to see times within a row. It compares rows, and this engine rea... | correct | the check compares rows, not times within a row: derivation |
| homework-2.json | `items[6].feedback.correct` | Each test guards one thing; a fill-ticket test catches this. | correct | the check compares rows, not times within a row: derivation |
| homework-2.json | `items[6].feedback.generic` | Not quite right. What exactly does the check compare? | correct | the check compares rows, not times within a row: derivation |
| homework-2.json | `items[6].explain.text` | The fill happens at the open and the cost reads the same row's close, a price printed h... | correct | the check compares rows, not times within a row: derivation |
| homework-2.json | `items[7].question` | Write your review of the backtest. | correct | script check hw2.longform: 316 bp, 25 days, 63 bp; Grinold and Kahn, Active Portfolio Management ch. 16; Almgren et al. (2005) square-root impact |
| homework-2.json | `items[7].widget.prompt` | A colleague's backtest fills each order at the close of its signal bar, charges no spre... | correct | script check hw2.longform: 316 bp, 25 days, 63 bp; Grinold and Kahn, Active Portfolio Management ch. 16; Almgren et al. (2005) square-root impact |
| homework-2.json | `items[7].widget.model` | **Problems.** 1. *Fill timing.* Filling at the close of the signal bar uses a price no ... | correct | script check hw2.longform: 316 bp, 25 days, 63 bp; Grinold and Kahn, Active Portfolio Management ch. 16; Almgren et al. (2005) square-root impact |
| homework-2.json | `items[7].widget.rubric[0].text` | Names the same-close fill as unrealistic, says to fill at the next open, and notes the ... | correct | script check hw2.longform: 316 bp, 25 days, 63 bp; Grinold and Kahn, Active Portfolio Management ch. 16; Almgren et al. (2005) square-root impact |
| homework-2.json | `items[7].widget.rubric[1].text` | Names the missing spread and commission, with half the spread per fill | correct | script check hw2.longform: 316 bp, 25 days, 63 bp; Grinold and Kahn, Active Portfolio Management ch. 16; Almgren et al. (2005) square-root impact |
| homework-2.json | `items[7].widget.rubric[2].text` | Computes $Q/V = 2.5$ and about 316 bp for the whole order at once | correct | script check hw2.longform: 316 bp, 25 days, 63 bp; Grinold and Kahn, Active Portfolio Management ch. 16; Almgren et al. (2005) square-root impact |
| homework-2.json | `items[7].widget.rubric[3].text` | Applies a 10% cap: 25 days of £2m, about 63 bp per slice, and mentions the risk of trad... | correct | script check hw2.longform: 316 bp, 25 days, 63 bp; Grinold and Kahn, Active Portfolio Management ch. 16; Almgren et al. (2005) square-root impact |
| homework-2.json | `items[7].widget.rubric[4].text` | Concludes the corrected net Sharpe is near zero or negative at this size, with capacity... | correct | script check hw2.longform: 316 bp, 25 days, 63 bp; Grinold and Kahn, Active Portfolio Management ch. 16; Almgren et al. (2005) square-root impact |
| homework-2.json | `items[7].widget.rubric[5].text` | Gives a results-note sentence that states fills, costs and capacity | correct | script check hw2.longform: 316 bp, 25 days, 63 bp; Grinold and Kahn, Active Portfolio Management ch. 16; Almgren et al. (2005) square-root impact |
| homework-2.json | `items[7].feedback.correct` | Compare your answer with the model answer and mark it against the rubric. | correct | script check hw2.longform: 316 bp, 25 days, 63 bp; Grinold and Kahn, Active Portfolio Management ch. 16; Almgren et al. (2005) square-root impact |
| homework-2.json | `items[7].feedback.generic` | Compare your answer with the model answer and mark it against the rubric. | correct | script check hw2.longform: 316 bp, 25 days, 63 bp; Grinold and Kahn, Active Portfolio Management ch. 16; Almgren et al. (2005) square-root impact |
| homework-2.json | `items[7].explain.text` | Three separate problems: when the fill happens, what it costs, and how much can trade. ... | correct | script check hw2.longform: 316 bp, 25 days, 63 bp; Grinold and Kahn, Active Portfolio Management ch. 16; Almgren et al. (2005) square-root impact |
| homework-2.json | `items[8].prose` | `noise_after(bars, cut)` replaces every price after the cut with a noisy copy, and the ... | correct | restates l8 s4 test 8 |
| homework-2.json | `items[8].question` | Which leak does this form catch that cutting the data might miss? | correct | restates l8 s4 test 8 |
| homework-2.json | `items[8].widget.options[0].text` | An engine that pads missing future rows with a default value | correct | restates l8 s4 test 8 |
| homework-2.json | `items[8].widget.options[1].text` | A plain `shift(-1)` signal on tomorrow's close | correct | restates l8 s4 test 8 |
| homework-2.json | `items[8].widget.options[1].why` | You picked a leak both forms catch. Cutting the data already changes the last target. | correct | restates l8 s4 test 8 |
| homework-2.json | `items[8].widget.options[2].text` | Costs added to cash with the wrong sign | correct | restates l8 s4 test 8 |
| homework-2.json | `items[8].widget.options[2].why` | You picked a bug that reads no later rows. Neither form catches it. | correct | restates l8 s4 test 8 |
| homework-2.json | `items[8].feedback.correct` | Changing the future, not just removing it, closes that gap. | correct | restates l8 s4 test 8 |
| homework-2.json | `items[8].feedback.generic` | Not quite right. When could removing rows change nothing while reading them still matters? | correct | restates l8 s4 test 8 |
| homework-2.json | `items[8].explain.text` | An engine can pad a short frame so the cut run happens to match. Replacing the future w... | correct | restates l8 s4 test 8 |
| homework-2.json | `items[9].prose` | Our engine decides at each close and fills at the next open. Costs are worked out from ... | correct | page grader exit 0; script check mut.hw2.peeks.t3, t5, t8, t9, hw2.t9.size |
| homework-2.json | `items[9].question` | Write `test_never_peeks(engine)`. | correct | page grader exit 0; script check mut.hw2.peeks.t3, t5, t8, t9, hw2.t9.size |
| homework-2.json | `items[9].widget.solution` | model solution passes every hidden test; the starter fails | correct | page grader exit 0; script check mut.hw2.peeks.t3, t5, t8, t9, hw2.t9.size |
| homework-2.json | `items[9].widget.how` | Check runs 9 hidden tests. Each calls `verdict` on one engine: three keep the contract ... | correct | page grader exit 0; script check mut.hw2.peeks.t3, t5, t8, t9, hw2.t9.size |
| homework-2.json | `items[9].feedback.correct` | Your test passes every honest engine and fails every leak, including the ones that read... | correct | page grader exit 0; script check mut.hw2.peeks.t3, t5, t8, t9, hw2.t9.size |
| homework-2.json | `items[9].feedback.generic` | Not quite right. Check the first failing test. | correct | page grader exit 0; script check mut.hw2.peeks.t3, t5, t8, t9, hw2.t9.size |
| homework-2.json | `items[9].feedback.byKey.test-3` | Test 3 is an honest engine with other settings. A test that compares with `clean_engine... | correct | page grader exit 0; script check mut.hw2.peeks.t3, t5, t8, t9, hw2.t9.size |
| homework-2.json | `items[9].feedback.byKey.test-5` | Test 5 peeks on a few bars only. A test that tries a handful of cuts misses it; try eve... | correct | page grader exit 0; script check mut.hw2.peeks.t3, t5, t8, t9, hw2.t9.size |
| homework-2.json | `items[9].feedback.byKey.test-8` | Test 8 fills at the close it decided on. It reads no later row, so only a check on bar ... | correct | page grader exit 0; script check mut.hw2.peeks.t3, t5, t8, t9, hw2.t9.size |
| homework-2.json | `items[9].feedback.byKey.test-9` | Test 9 prices each fill's cost from that bar's close. Change the close and the cash on ... | correct | page grader exit 0; script check mut.hw2.peeks.t3, t5, t8, t9, hw2.t9.size |
| homework-2.json | `items[9].explain.text` | Cutting the data, or replacing what follows a cut, protects the rows before it. A same-... | correct | page grader exit 0; script check mut.hw2.peeks.t3, t5, t8, t9, hw2.t9.size |
| l9-sharpe.json | `objectives[0]` | Compute an annualised Sharpe ratio correctly. | correct | Sharpe (1994); Lo (2002) Financial Analysts Journal |
| l9-sharpe.json | `objectives[1]` | Say how far one year of data can be trusted. | correct | Sharpe (1994); Lo (2002) Financial Analysts Journal |
| l9-sharpe.json | `screens[0].prose` | Two rules ran through our engine on `make_bars()`, five years of seeded daily bars, eac... | correct | script check l9.s0.end, l9.s0.vol, l9.s0.dd |
| l9-sharpe.json | `screens[0].question` | Which result would you rather have had? | correct | script check l9.s0.end, l9.s0.vol, l9.s0.dd |
| l9-sharpe.json | `screens[0].widget.options[0].text` | B: it reached the same place with smaller swings. | correct | script check l9.s0.end, l9.s0.vol, l9.s0.dd |
| l9-sharpe.json | `screens[0].widget.options[1].text` | A: it traded more, so its result rests on more trades. | correct | script check l9.s0.end, l9.s0.vol, l9.s0.dd |
| l9-sharpe.json | `screens[0].widget.options[1].why` | Trading more does not make a result more reliable. Look at how far A fell on the way. | correct | script check l9.s0.end, l9.s0.vol, l9.s0.dd |
| l9-sharpe.json | `screens[0].widget.options[2].text` | Neither: the same final value means the same quality. | correct | script check l9.s0.end, l9.s0.vol, l9.s0.dd |
| l9-sharpe.json | `screens[0].widget.options[2].why` | The final value hides the path. A fell 23% from its peak at one point; B never fell mor... | correct | script check l9.s0.end, l9.s0.vol, l9.s0.dd |
| l9-sharpe.json | `screens[0].widget.options[3].text` | A: bigger swings show it took more opportunities. | correct | script check l9.s0.end, l9.s0.vol, l9.s0.dd |
| l9-sharpe.json | `screens[0].widget.options[3].why` | Bigger swings are risk you carried. Here they bought no extra return. | correct | script check l9.s0.end, l9.s0.vol, l9.s0.dd |
| l9-sharpe.json | `screens[0].hints[0].text` | Both end in the same place. What else differs between the lines? | correct | script check l9.s0.end, l9.s0.vol, l9.s0.dd |
| l9-sharpe.json | `screens[0].hints[1].text` | Compare how far each line drops from its highs. | correct | script check l9.s0.end, l9.s0.vol, l9.s0.dd |
| l9-sharpe.json | `screens[0].hints[2].text` | Same return, less risk along the way: pick the steadier line. | correct | script check l9.s0.end, l9.s0.vol, l9.s0.dd |
| l9-sharpe.json | `screens[0].feedback.correct` | Same 16% gain, smaller swings. | correct | script check l9.s0.end, l9.s0.vol, l9.s0.dd |
| l9-sharpe.json | `screens[0].feedback.generic` | Not quite right. Same end point, so compare the paths. | correct | script check l9.s0.end, l9.s0.vol, l9.s0.dd |
| l9-sharpe.json | `screens[0].explain.text` | Both turned £1m into £1.16m. A's daily returns had an annual volatility of 15.5%, B's 1... | correct | script check l9.s0.end, l9.s0.vol, l9.s0.dd |
| l9-sharpe.json | `screens[1].prose` | Ten daily returns of one strategy. Leverage multiplies every return: twice the position... | correct | mean and sd both scale with leverage: 0.150/0.455 = 0.450/1.366 |
| l9-sharpe.json | `screens[1].question` | As leverage goes from 1 to 3, what happens to mean ÷ sd? | correct | mean and sd both scale with leverage: 0.150/0.455 = 0.450/1.366 |
| l9-sharpe.json | `screens[1].widget.options[0].text` | It stays the same | correct | mean and sd both scale with leverage: 0.150/0.455 = 0.450/1.366 |
| l9-sharpe.json | `screens[1].widget.options[1].text` | It triples | correct | mean and sd both scale with leverage: 0.150/0.455 = 0.450/1.366 |
| l9-sharpe.json | `screens[1].widget.options[1].why` | You tripled the mean, but the sd tripled too. Divide the caption's two numbers at 1 and... | correct | mean and sd both scale with leverage: 0.150/0.455 = 0.450/1.366 |
| l9-sharpe.json | `screens[1].widget.options[2].text` | It falls to a third | correct | mean and sd both scale with leverage: 0.150/0.455 = 0.450/1.366 |
| l9-sharpe.json | `screens[1].widget.options[2].why` | Leverage scales the mean up, not down. Both numbers grow by the same factor. | correct | mean and sd both scale with leverage: 0.150/0.455 = 0.450/1.366 |
| l9-sharpe.json | `screens[1].widget.options[3].text` | It grows by $\sqrt{3}$ | correct | mean and sd both scale with leverage: 0.150/0.455 = 0.450/1.366 |
| l9-sharpe.json | `screens[1].widget.options[3].why` | That is how the sd grows with time, not with leverage. Here both grow by exactly 3. | correct | mean and sd both scale with leverage: 0.150/0.455 = 0.450/1.366 |
| l9-sharpe.json | `screens[1].hints[0].text` | Read the mean and the sd at leverage 1, then at 3. | correct | mean and sd both scale with leverage: 0.150/0.455 = 0.450/1.366 |
| l9-sharpe.json | `screens[1].hints[1].text` | Divide each pair. Day 3 shows the scaling: 0.8 becomes 2.4. | correct | mean and sd both scale with leverage: 0.150/0.455 = 0.450/1.366 |
| l9-sharpe.json | `screens[1].feedback.correct` | Mean and sd scale together, so the ratio does not move. | correct | mean and sd both scale with leverage: 0.150/0.455 = 0.450/1.366 |
| l9-sharpe.json | `screens[1].feedback.generic` | Not quite right. Divide the mean by the sd at two leverages. | correct | mean and sd both scale with leverage: 0.150/0.455 = 0.450/1.366 |
| l9-sharpe.json | `screens[1].explain.text` | At 1 the ratio is $0.150 / 0.455 = 0.33$; at 3 it is $0.450 / 1.366 = 0.33$. Leverage c... | correct | mean and sd both scale with leverage: 0.150/0.455 = 0.450/1.366 |
| l9-sharpe.json | `screens[2].prose` | That ratio is the **Sharpe ratio**. Strictly, it is the mean return in excess of the ri... | correct | script check l9.s2, l9.s2.pop; excess-return definition is Sharpe (1994) |
| l9-sharpe.json | `screens[2].question` | Fill in the mean, the sample sd and the daily Sharpe ratio. | correct | script check l9.s2, l9.s2.pop; excess-return definition is Sharpe (1994) |
| l9-sharpe.json | `screens[2].widget.rows[0][1].answer` | 0.15 | correct | script check l9.s2, l9.s2.pop; excess-return definition is Sharpe (1994) |
| l9-sharpe.json | `screens[2].widget.rows[1][1].answer` | 0.4552 | correct | script check l9.s2, l9.s2.pop; excess-return definition is Sharpe (1994) |
| l9-sharpe.json | `screens[2].widget.rows[2][1].answer` | 0.3295 | correct | script check l9.s2, l9.s2.pop; excess-return definition is Sharpe (1994) |
| l9-sharpe.json | `screens[2].hints[0].text` | The ten returns add to 1.5. | correct | script check l9.s2, l9.s2.pop; excess-return definition is Sharpe (1994) |
| l9-sharpe.json | `screens[2].hints[1].text` | The sd is $\sqrt{1.865 / 9}$. | correct | script check l9.s2, l9.s2.pop; excess-return definition is Sharpe (1994) |
| l9-sharpe.json | `screens[2].hints[2].text` | Mean 0.15, sd 0.4552, ratio $0.15 / 0.4552$. | correct | script check l9.s2, l9.s2.pop; excess-return definition is Sharpe (1994) |
| l9-sharpe.json | `screens[2].feedback.correct` | Daily Sharpe 0.33: mean 0.15% over sd 0.455%. | correct | script check l9.s2, l9.s2.pop; excess-return definition is Sharpe (1994) |
| l9-sharpe.json | `screens[2].feedback.generic` | Not quite right. The mean is the sum over 10; the sd divides 1.865 by 9, then takes the... | correct | script check l9.s2, l9.s2.pop; excess-return definition is Sharpe (1994) |
| l9-sharpe.json | `screens[2].explain.text` | You divided 1.5 by 10, then took $\sqrt{1.865/9} = 0.455$. The ratio $0.15/0.455 = 0.33... | correct | script check l9.s2, l9.s2.pop; excess-return definition is Sharpe (1994) |
| l9-sharpe.json | `screens[3].prose` | A daily Sharpe ratio is a small number. To compare across data, we **annualise**: multi... | correct | script check l9.s3.table, l9.s3 |
| l9-sharpe.json | `screens[3].question` | What is rule B's annualised Sharpe ratio? Give 2 decimal places. | correct | script check l9.s3.table, l9.s3 |
| l9-sharpe.json | `screens[3].widget.answer` | 0.3384 | correct | script check l9.s3.table, l9.s3 |
| l9-sharpe.json | `screens[3].widget.accept` | 0.34 (from $0.0139/0.652 = 0.0213$ times 15.87), within 0.006 | correct | script check l9.s3.table, l9.s3 |
| l9-sharpe.json | `screens[3].widget.wrong[0].value` | 5.372 | correct | script check l9.s3.table, l9.s3 |
| l9-sharpe.json | `screens[3].widget.wrong[1].value` | 0.0213 | correct | script check l9.s3.table, l9.s3 |
| l9-sharpe.json | `screens[3].widget.wrong[2].value` | 0.27 | correct | script check l9.s3.table, l9.s3 |
| l9-sharpe.json | `screens[3].hints[0].text` | Start with B's daily mean over daily sd. | correct | script check l9.s3.table, l9.s3 |
| l9-sharpe.json | `screens[3].hints[1].text` | Use row B only. | correct | script check l9.s3.table, l9.s3 |
| l9-sharpe.json | `screens[3].hints[2].text` | $0.0139 / 0.652 = 0.0213$; times 15.87. | correct | script check l9.s3.table, l9.s3 |
| l9-sharpe.json | `screens[3].feedback.correct` | 0.34 a year, against 0.27 for A. | correct | script check l9.s3.table, l9.s3 |
| l9-sharpe.json | `screens[3].feedback.generic` | Not quite right. Divide B's mean by its sd, then multiply by $\sqrt{252}$. | correct | script check l9.s3.table, l9.s3 |
| l9-sharpe.json | `screens[3].feedback.byKey.x252` | You multiplied by 252. The sd grows with the square root of time, so the ratio scales b... | correct | script check l9.s3.table, l9.s3 |
| l9-sharpe.json | `screens[3].feedback.byKey.daily` | That is the daily ratio. Multiply by $\sqrt{252} = 15.87$ to annualise it. | correct | script check l9.s3.table, l9.s3 |
| l9-sharpe.json | `screens[3].feedback.byKey.ruleA` | That is rule A. Use row B. | correct | script check l9.s3.table, l9.s3 |
| l9-sharpe.json | `screens[3].explain.text` | B's daily ratio is $0.0139/0.652 = 0.0213$, and $0.0213 \times 15.87 = 0.34$. A's is $0... | correct | script check l9.s3.table, l9.s3 |
| l9-sharpe.json | `screens[4].prose` | A fund reports **monthly** returns: mean 0.8% a month, sd 3.5% a month. The rule is the... | correct | script check l9.s4 |
| l9-sharpe.json | `screens[4].question` | What is the fund's annualised Sharpe ratio? Give 2 decimal places. | correct | script check l9.s4 |
| l9-sharpe.json | `screens[4].widget.answer` | 0.7918 | correct | script check l9.s4 |
| l9-sharpe.json | `screens[4].widget.accept` | 0.79 ($0.8/3.5 \times \sqrt{12}$), within 0.006 | correct | script check l9.s4 |
| l9-sharpe.json | `screens[4].widget.wrong[0].value` | 3.628 | correct | script check l9.s4 |
| l9-sharpe.json | `screens[4].widget.wrong[1].value` | 2.743 | correct | script check l9.s4 |
| l9-sharpe.json | `screens[4].hints[0].text` | How many months are in a year? | correct | script check l9.s4 |
| l9-sharpe.json | `screens[4].hints[1].text` | The missing cell is 12. | correct | script check l9.s4 |
| l9-sharpe.json | `screens[4].hints[2].text` | $0.8/3.5 = 0.229$; times $\sqrt{12} = 3.46$. | correct | script check l9.s4 |
| l9-sharpe.json | `screens[4].feedback.correct` | 0.79: the same rule with 12 periods a year. | correct | script check l9.s4 |
| l9-sharpe.json | `screens[4].feedback.generic` | Not quite right. Monthly ratio, times the square root of 12. | correct | script check l9.s4 |
| l9-sharpe.json | `screens[4].feedback.byKey.x252` | You used $\sqrt{252}$, the daily factor. These are monthly returns: use $\sqrt{12}$. | correct | script check l9.s4 |
| l9-sharpe.json | `screens[4].feedback.byKey.x12` | You multiplied by 12. The sd grows with $\sqrt{12}$, so the ratio does too. | correct | script check l9.s4 |
| l9-sharpe.json | `screens[4].explain.text` | The monthly ratio is $0.8/3.5 = 0.229$. Twelve months a year gives $0.229 \times \sqrt{... | correct | script check l9.s4 |
| l9-sharpe.json | `screens[5].prose` | A rule is in the market half the year and flat the other half. A colleague computes its... | correct | script check l9.s5: mixture sd 0.708 |
| l9-sharpe.json | `screens[5].question` | Which annualised Sharpe ratio is the honest one? | correct | script check l9.s5: mixture sd 0.708 |
| l9-sharpe.json | `screens[5].widget.options[0].text` | 0.90 | correct | script check l9.s5: mixture sd 0.708 |
| l9-sharpe.json | `screens[5].widget.options[1].text` | 1.27 | correct | script check l9.s5: mixture sd 0.708 |
| l9-sharpe.json | `screens[5].widget.options[1].why` | That uses only the days in the market. Your money sat idle on the flat days too, earnin... | correct | script check l9.s5: mixture sd 0.708 |
| l9-sharpe.json | `screens[5].widget.options[2].text` | 0.63 | correct | script check l9.s5: mixture sd 0.708 |
| l9-sharpe.json | `screens[5].widget.options[2].why` | You halved the mean but kept the active days' sd. The zeros shrink the sd as well. | correct | script check l9.s5: mixture sd 0.708 |
| l9-sharpe.json | `screens[5].widget.options[3].text` | 1.79 | correct | script check l9.s5: mixture sd 0.708 |
| l9-sharpe.json | `screens[5].widget.options[3].why` | You doubled instead of averaging in the zeros. Flat days lower the mean. | correct | script check l9.s5: mixture sd 0.708 |
| l9-sharpe.json | `screens[5].hints[0].text` | Which days did the capital exist on? | correct | script check l9.s5: mixture sd 0.708 |
| l9-sharpe.json | `screens[5].hints[1].text` | Use the all-days row. | correct | script check l9.s5: mixture sd 0.708 |
| l9-sharpe.json | `screens[5].hints[2].text` | $0.04 / 0.708 \times 15.87$. | correct | script check l9.s5: mixture sd 0.708 |
| l9-sharpe.json | `screens[5].feedback.correct` | 0.90, from all 252 days. | correct | script check l9.s5: mixture sd 0.708 |
| l9-sharpe.json | `screens[5].feedback.generic` | Not quite right. Compute it on every day, the flat ones included. | correct | script check l9.s5: mixture sd 0.708 |
| l9-sharpe.json | `screens[5].feedback.byKey.active` | You dropped the flat days. That overstates the Sharpe by about $\sqrt{2}$ here. | correct | script check l9.s5: mixture sd 0.708 |
| l9-sharpe.json | `screens[5].explain.text` | On all days the mean is 0.04% and the sd 0.708%, so $0.04/0.708 \times 15.87 = 0.90$. D... | correct | script check l9.s5: mixture sd 0.708 |
| l9-sharpe.json | `screens[6].prose` | A colleague's strategy has a daily Sharpe ratio of 0.05. Their report says 12.6 a year.... | correct | script check l9.s6 |
| l9-sharpe.json | `screens[6].question` | What should the report say? | correct | script check l9.s6 |
| l9-sharpe.json | `screens[6].widget.options[0].text` | 0.79 | correct | script check l9.s6 |
| l9-sharpe.json | `screens[6].widget.options[1].text` | 12.6 | correct | script check l9.s6 |
| l9-sharpe.json | `screens[6].widget.options[1].why` | You multiplied by 252. The mean grows by 252 but the sd only by $\sqrt{252}$. | correct | script check l9.s6 |
| l9-sharpe.json | `screens[6].widget.options[2].text` | 0.96 | correct | script check l9.s6 |
| l9-sharpe.json | `screens[6].widget.options[2].why` | You used $\sqrt{365}$, calendar days. Returns come on about 252 trading days. | correct | script check l9.s6 |
| l9-sharpe.json | `screens[6].widget.options[3].text` | 0.05 | correct | script check l9.s6 |
| l9-sharpe.json | `screens[6].widget.options[3].why` | That is the daily figure. It needs scaling to a year to compare with anything. | correct | script check l9.s6 |
| l9-sharpe.json | `screens[6].hints[0].text` | How does a year's sd relate to a day's? | correct | script check l9.s6 |
| l9-sharpe.json | `screens[6].hints[1].text` | Read the solid curve at 252. | correct | script check l9.s6 |
| l9-sharpe.json | `screens[6].hints[2].text` | $0.05 \times \sqrt{252} = 0.05 \times 15.87$. | correct | script check l9.s6 |
| l9-sharpe.json | `screens[6].feedback.correct` | 0.79. A Sharpe of 12.6 would be a miracle or a bug. | correct | script check l9.s6 |
| l9-sharpe.json | `screens[6].feedback.generic` | Not quite right. Scale by the square root of 252. | correct | script check l9.s6 |
| l9-sharpe.json | `screens[6].feedback.byKey.lin` | You scaled by 252, the trap. That treats the sd as growing as fast as the mean. | correct | script check l9.s6 |
| l9-sharpe.json | `screens[6].explain.text` | Over 252 days the mean grows 252 times and the sd $\sqrt{252}$ times. Their ratio grows... | correct | script check l9.s6 |
| l9-sharpe.json | `screens[7].prose` | Now the rule you used, line by line. Take daily returns that are independent, each with... | correct | variance of a sum of independent returns: derivation; Lo (2002) section on autocorrelation |
| l9-sharpe.json | `screens[7].question` | Put the derivation of the $\sqrt{252}$ factor in order. | correct | variance of a sum of independent returns: derivation; Lo (2002) section on autocorrelation |
| l9-sharpe.json | `screens[7].widget.lines[0].text` | A year's return is about the sum: $R \approx r_1 + r_2 + \cdots + r_{252}$ | correct | variance of a sum of independent returns: derivation; Lo (2002) section on autocorrelation |
| l9-sharpe.json | `screens[7].widget.lines[1].text` | Means add: $E[R] = 252\,\mu$ | correct | variance of a sum of independent returns: derivation; Lo (2002) section on autocorrelation |
| l9-sharpe.json | `screens[7].widget.lines[2].text` | Variances of independent returns add: $Var(R) = 252\,\sigma^2$ | correct | variance of a sum of independent returns: derivation; Lo (2002) section on autocorrelation |
| l9-sharpe.json | `screens[7].widget.lines[3].text` | Take the root for the yearly sd: $\sqrt{252}\,\sigma$ | correct | variance of a sum of independent returns: derivation; Lo (2002) section on autocorrelation |
| l9-sharpe.json | `screens[7].widget.lines[4].text` | Divide: $\dfrac{252\,\mu}{\sqrt{252}\,\sigma} = \sqrt{252}\,\dfrac{\mu}{\sigma}$ | correct | variance of a sum of independent returns: derivation; Lo (2002) section on autocorrelation |
| l9-sharpe.json | `screens[7].widget.answer` | ["s1", "s2", "s3", "s4", "s5"] | correct | variance of a sum of independent returns: derivation; Lo (2002) section on autocorrelation |
| l9-sharpe.json | `screens[7].widget.same[0]` | ["s2", "s3"] | correct | variance of a sum of independent returns: derivation; Lo (2002) section on autocorrelation |
| l9-sharpe.json | `screens[7].hints[0].text` | Start from what a year's return is made of. | correct | variance of a sum of independent returns: derivation; Lo (2002) section on autocorrelation |
| l9-sharpe.json | `screens[7].hints[1].text` | The mean and the variance lines can come in either order. | correct | variance of a sum of independent returns: derivation; Lo (2002) section on autocorrelation |
| l9-sharpe.json | `screens[7].hints[2].text` | Sum, mean, variance, root, ratio. | correct | variance of a sum of independent returns: derivation; Lo (2002) section on autocorrelation |
| l9-sharpe.json | `screens[7].feedback.correct` | Sum, then mean and variance, then the root, then the ratio. | correct | variance of a sum of independent returns: derivation; Lo (2002) section on autocorrelation |
| l9-sharpe.json | `screens[7].feedback.generic` | Not quite right. Each line needs the one before it. | correct | variance of a sum of independent returns: derivation; Lo (2002) section on autocorrelation |
| l9-sharpe.json | `screens[7].feedback.byKey.s4` | The yearly sd is the root of the yearly variance, so it comes after the variance line. | correct | variance of a sum of independent returns: derivation; Lo (2002) section on autocorrelation |
| l9-sharpe.json | `screens[7].feedback.byKey.s5` | The ratio needs both the yearly mean and the yearly sd, so it is last. | correct | variance of a sum of independent returns: derivation; Lo (2002) section on autocorrelation |
| l9-sharpe.json | `screens[7].explain.text` | Means add and variances of independent days add. So the mean scales by 252 and the sd b... | correct | variance of a sum of independent returns: derivation; Lo (2002) section on autocorrelation |
| l9-sharpe.json | `screens[8].prose` | A measured Sharpe ratio is an estimate. For independent, normally distributed returns, ... | correct | Lo (2002) iid normal standard error; script check l9.s8, l9.s8.tail1/3/4, Monte Carlo l9.mc.se1/3/4 |
| l9-sharpe.json | `screens[8].question` | How many whole years until a true Sharpe of 1 measures below 0 less than 2.5% of the time? | correct | Lo (2002) iid normal standard error; script check l9.s8, l9.s8.tail1/3/4, Monte Carlo l9.mc.se1/3/4 |
| l9-sharpe.json | `screens[8].widget.answer` | 4 | correct | Lo (2002) iid normal standard error; script check l9.s8, l9.s8.tail1/3/4, Monte Carlo l9.mc.se1/3/4 |
| l9-sharpe.json | `screens[8].widget.accept` | 4 years: the standard error is 0.50, and $P(\text{below } 0) = 2.3\%$ | correct | Lo (2002) iid normal standard error; script check l9.s8, l9.s8.tail1/3/4, Monte Carlo l9.mc.se1/3/4 |
| l9-sharpe.json | `screens[8].widget.wrong[0].value` | 1 | correct | Lo (2002) iid normal standard error; script check l9.s8, l9.s8.tail1/3/4, Monte Carlo l9.mc.se1/3/4 |
| l9-sharpe.json | `screens[8].widget.wrong[1].value` | 3 | correct | Lo (2002) iid normal standard error; script check l9.s8, l9.s8.tail1/3/4, Monte Carlo l9.mc.se1/3/4 |
| l9-sharpe.json | `screens[8].hints[0].text` | Slide the years and watch the shaded tail's probability. | correct | Lo (2002) iid normal standard error; script check l9.s8, l9.s8.tail1/3/4, Monte Carlo l9.mc.se1/3/4 |
| l9-sharpe.json | `screens[8].hints[1].text` | You need 0 to sit about 2 standard errors below 1. | correct | Lo (2002) iid normal standard error; script check l9.s8, l9.s8.tail1/3/4, Monte Carlo l9.mc.se1/3/4 |
| l9-sharpe.json | `screens[8].hints[2].text` | $1/\sqrt{n} \le 0.5$ needs $n \ge 4$. | correct | Lo (2002) iid normal standard error; script check l9.s8, l9.s8.tail1/3/4, Monte Carlo l9.mc.se1/3/4 |
| l9-sharpe.json | `screens[8].feedback.correct` | Four years: only then is 0 two standard errors away. | correct | Lo (2002) iid normal standard error; script check l9.s8, l9.s8.tail1/3/4, Monte Carlo l9.mc.se1/3/4 |
| l9-sharpe.json | `screens[8].feedback.generic` | Not quite right. Slide until the shaded probability drops under 0.025. | correct | Lo (2002) iid normal standard error; script check l9.s8, l9.s8.tail1/3/4, Monte Carlo l9.mc.se1/3/4 |
| l9-sharpe.json | `screens[8].feedback.byKey.one` | With one year the standard error is about 1, so a true Sharpe of 1 measures below 0 abo... | correct | Lo (2002) iid normal standard error; script check l9.s8, l9.s8.tail1/3/4, Monte Carlo l9.mc.se1/3/4 |
| l9-sharpe.json | `screens[8].feedback.byKey.three` | At 3 years the tail is still 4.2%. Try one more year. | correct | Lo (2002) iid normal standard error; script check l9.s8, l9.s8.tail1/3/4, Monte Carlo l9.mc.se1/3/4 |
| l9-sharpe.json | `screens[8].explain.text` | One year gives a standard error near 1, so a Sharpe of 1 cannot be told from 0. At 4 ye... | correct | Lo (2002) iid normal standard error; script check l9.s8, l9.s8.tail1/3/4, Monte Carlo l9.mc.se1/3/4 |
| l9-sharpe.json | `screens[9].prose` | Now the engine's first metric. `returns` may be a list or a pandas Series and may hold ... | correct | page grader exit 0; script check l9.s9.noise |
| l9-sharpe.json | `screens[9].question` | Complete `sharpe(returns, periods=252)`. | correct | page grader exit 0; script check l9.s9.noise |
| l9-sharpe.json | `screens[9].widget.solution` | model solution passes every hidden test; the starter fails | correct | page grader exit 0; script check l9.s9.noise |
| l9-sharpe.json | `screens[9].widget.how` | Check runs 10 hidden tests: hand lists (one daily with `periods=1`, one monthly), flat ... | correct | page grader exit 0; script check l9.s9.noise |
| l9-sharpe.json | `screens[9].hints[0].text` | `dropna()` first, then `std(ddof=1)`. | correct | page grader exit 0; script check l9.s9.noise |
| l9-sharpe.json | `screens[9].hints[1].text` | A constant list of 252 values can give an sd of about 1e-19, not 0. | correct | page grader exit 0; script check l9.s9.noise |
| l9-sharpe.json | `screens[9].hints[2].text` | `return float(math.sqrt(periods) * r.mean() / sd)` after the two guards. | correct | page grader exit 0; script check l9.s9.noise |
| l9-sharpe.json | `screens[9].feedback.correct` | Rule A's net Sharpe is 0.27, as the daily table for rules A and B gave. | correct | page grader exit 0; script check l9.s9.noise |
| l9-sharpe.json | `screens[9].feedback.generic` | Not quite right. Read the first failing test: is it a guard or the formula? | correct | page grader exit 0; script check l9.s9.noise |
| l9-sharpe.json | `screens[9].explain.text` | The guard compares with `1e-12`, not `== 0`. Pandas sums floats in a way that leaves ab... | correct | page grader exit 0; script check l9.s9.noise |
| l9-sharpe.json | `screens[10].prose` | Two helpers. `sharpe_se` is Lo's standard error: turn the annual Sharpe into a per-peri... | correct | page grader exit 0; script check l9.s10.last; Lo (2002) |
| l9-sharpe.json | `screens[10].question` | Complete `sharpe_se(sr_annual, n_years, periods=252)` and `rolling_sharpe(returns, wind... | correct | page grader exit 0; script check l9.s10.last; Lo (2002) |
| l9-sharpe.json | `screens[10].widget.solution` | model solution passes every hidden test; the starter fails | correct | page grader exit 0; script check l9.s10.last; Lo (2002) |
| l9-sharpe.json | `screens[10].widget.how` | Check runs 10 hidden tests. Five are standard errors (daily, yearly and monthly data); ... | correct | page grader exit 0; script check l9.s10.last; Lo (2002) |
| l9-sharpe.json | `screens[10].hints[0].text` | `sr = sr_annual / math.sqrt(periods)` and `T = n_years * periods`. | correct | page grader exit 0; script check l9.s10.last; Lo (2002) |
| l9-sharpe.json | `screens[10].hints[1].text` | `r.rolling(window)` gives `.mean()` and `.std(ddof=1)`. | correct | page grader exit 0; script check l9.s10.last; Lo (2002) |
| l9-sharpe.json | `screens[10].hints[2].text` | Return `roll.mean() / roll.std(ddof=1) * math.sqrt(periods)`; pandas leaves NaN until t... | correct | page grader exit 0; script check l9.s10.last; Lo (2002) |
| l9-sharpe.json | `screens[10].feedback.correct` | With daily data the standard error is about $1/\sqrt{\text{years}}$; the $SR^2$ term ba... | correct | page grader exit 0; script check l9.s10.last; Lo (2002) |
| l9-sharpe.json | `screens[10].feedback.generic` | Not quite right. Check the per-period conversion first: the formula works in periods, n... | correct | page grader exit 0; script check l9.s10.last; Lo (2002) |
| l9-sharpe.json | `screens[10].explain.text` | For one year of daily data the error is 1.001; on one yearly observation it is 1.22. Th... | correct | page grader exit 0; script check l9.s10.last; Lo (2002) |
| l9-sharpe.json | `screens[11].prose` | A fund's monthly factsheet quotes a Sharpe ratio of 1.4 from 18 months of monthly retur... | correct | script check l9.s11, l9.s11.yearly |
| l9-sharpe.json | `screens[11].question` | What is the standard error of that 1.4? Give 2 decimal places. | correct | script check l9.s11, l9.s11.yearly |
| l9-sharpe.json | `screens[11].widget.answer` | 0.8492 | correct | script check l9.s11, l9.s11.yearly |
| l9-sharpe.json | `screens[11].widget.accept` | 0.85: per-month Sharpe $1.4/\sqrt{12} = 0.404$, $\sqrt{(1 + 0.404^2/2)/18} = 0.245$, ti... | correct | script check l9.s11, l9.s11.yearly |
| l9-sharpe.json | `screens[11].widget.wrong[0].value` | 1.149 | correct | script check l9.s11, l9.s11.yearly |
| l9-sharpe.json | `screens[11].widget.wrong[1].value` | 0.245 | correct | script check l9.s11, l9.s11.yearly |
| l9-sharpe.json | `screens[11].hints[0].text` | Here periods = 12 and years = 1.5, so $T = 18$. | correct | script check l9.s11, l9.s11.yearly |
| l9-sharpe.json | `screens[11].hints[1].text` | The monthly Sharpe is $1.4/\sqrt{12} = 0.404$. | correct | script check l9.s11, l9.s11.yearly |
| l9-sharpe.json | `screens[11].hints[2].text` | $\sqrt{(1 + 0.0817)/18} = 0.245$; times 3.46. | correct | script check l9.s11, l9.s11.yearly |
| l9-sharpe.json | `screens[11].feedback.correct` | About 0.85: the true Sharpe could plausibly be anywhere from below 0 to about 3. | correct | script check l9.s11, l9.s11.yearly |
| l9-sharpe.json | `screens[11].feedback.generic` | Not quite right. Work in months: $T = 18$, then annualise the error. | correct | script check l9.s11, l9.s11.yearly |
| l9-sharpe.json | `screens[11].feedback.byKey.yearly` | You treated 1.5 years as 1.5 yearly observations. The fund reported 18 monthly ones. | correct | script check l9.s11, l9.s11.yearly |
| l9-sharpe.json | `screens[11].feedback.byKey.noroot` | That is the monthly error. Multiply by $\sqrt{12}$ to put it in annual units. | correct | script check l9.s11, l9.s11.yearly |
| l9-sharpe.json | `screens[11].explain.text` | The error is 0.85, so 1.4 is only $1.4/0.85 = 1.65$ errors from zero. That falls short ... | correct | script check l9.s11, l9.s11.yearly |
| l9-sharpe.json | `summary.ideas[0]` | The Sharpe ratio is the mean excess return over its sample sd; this course takes the ri... | correct | restates s1 to s8 |
| l9-sharpe.json | `summary.ideas[1]` | Annualise by $\sqrt{\text{periods a year}}$: the mean grows with time, the sd with its ... | correct | restates s1 to s8 |
| l9-sharpe.json | `summary.ideas[2]` | Its standard error is about $1/\sqrt{\text{years}}$, so one year cannot tell a Sharpe o... | correct | restates s1 to s8 |
| l9-sharpe.json | `summary.formula.name` | Annualised Sharpe ratio | correct | restates s1 to s8 |
| l9-sharpe.json | `summary.formula.tex` | SR = \sqrt{252}\,\dfrac{\bar r}{s_r}, \qquad SE(SR) \approx \sqrt{\dfrac{1 + SR_d^2/2}{... | correct | restates s1 to s8 |
| l9-sharpe.json | `summary.formula.note` | Use every day the capital was committed, flat days included; the risk-free rate is 0 he... | correct | restates s1 to s8 |
| l9-sharpe.json | `summary.trap` | Multiplying a daily Sharpe by 252 instead of $\sqrt{252}$ turns 0.05 into 12.6. | correct | restates s1 to s8 |
| l9-sharpe.json | `quiz[0].prose` | A strategy's daily returns have mean 0.03% and sd 0.9%. | correct | script check l9.q0 |
| l9-sharpe.json | `quiz[0].question` | What is its annualised Sharpe ratio? Give 2 decimal places. | correct | script check l9.q0 |
| l9-sharpe.json | `quiz[0].widget.answer` | 0.5292 | correct | script check l9.q0 |
| l9-sharpe.json | `quiz[0].widget.accept` | 0.53 ($0.03/0.9 \times \sqrt{252}$) | correct | script check l9.q0 |
| l9-sharpe.json | `quiz[0].widget.wrong[0].value` | 8.4 | correct | script check l9.q0 |
| l9-sharpe.json | `quiz[0].widget.wrong[1].value` | 0.0333 | correct | script check l9.q0 |
| l9-sharpe.json | `quiz[0].feedback.correct` | 0.53. | correct | script check l9.q0 |
| l9-sharpe.json | `quiz[0].feedback.generic` | Not quite right. Daily ratio times $\sqrt{252}$. | correct | script check l9.q0 |
| l9-sharpe.json | `quiz[0].feedback.byKey.x252` | You multiplied by 252. Use $\sqrt{252}$. | correct | script check l9.q0 |
| l9-sharpe.json | `quiz[0].feedback.byKey.daily` | That is the daily ratio. Annualise it. | correct | script check l9.q0 |
| l9-sharpe.json | `quiz[0].explain.text` | $0.03/0.9 = 0.0333$ a day, and $0.0333 \times 15.87 = 0.53$ a year. | correct | script check l9.q0 |
| l9-sharpe.json | `quiz[1].prose` | A weekly rebalanced strategy has a Sharpe ratio of 0.1 per week. | correct | 0.1 x sqrt(52) = 0.72 |
| l9-sharpe.json | `quiz[1].question` | What is it a year? | correct | 0.1 x sqrt(52) = 0.72 |
| l9-sharpe.json | `quiz[1].widget.options[0].text` | 0.72 | correct | 0.1 x sqrt(52) = 0.72 |
| l9-sharpe.json | `quiz[1].widget.options[1].text` | 5.2 | correct | 0.1 x sqrt(52) = 0.72 |
| l9-sharpe.json | `quiz[1].widget.options[1].why` | You multiplied by 52. The ratio scales by $\sqrt{52}$. | correct | 0.1 x sqrt(52) = 0.72 |
| l9-sharpe.json | `quiz[1].widget.options[2].text` | 1.59 | correct | 0.1 x sqrt(52) = 0.72 |
| l9-sharpe.json | `quiz[1].widget.options[2].why` | You used $\sqrt{252}$, the daily factor, on weekly data. | correct | 0.1 x sqrt(52) = 0.72 |
| l9-sharpe.json | `quiz[1].widget.options[3].text` | 0.1 | correct | 0.1 x sqrt(52) = 0.72 |
| l9-sharpe.json | `quiz[1].widget.options[3].why` | That is still per week. | correct | 0.1 x sqrt(52) = 0.72 |
| l9-sharpe.json | `quiz[1].feedback.correct` | $0.1 \times \sqrt{52} = 0.72$. | correct | 0.1 x sqrt(52) = 0.72 |
| l9-sharpe.json | `quiz[1].feedback.generic` | Not quite right. Use the square root of the weeks in a year. | correct | 0.1 x sqrt(52) = 0.72 |
| l9-sharpe.json | `quiz[1].explain.text` | Fifty-two weeks a year gives a factor of $\sqrt{52} = 7.21$, so 0.1 becomes 0.72. | correct | 0.1 x sqrt(52) = 0.72 |
| l9-sharpe.json | `quiz[2].prose` | A rule never trades, so every daily return is exactly 0. | correct | course convention for 0/0, stated |
| l9-sharpe.json | `quiz[2].question` | What should `sharpe` return? | correct | course convention for 0/0, stated |
| l9-sharpe.json | `quiz[2].widget.options[0].text` | `0.0` | correct | course convention for 0/0, stated |
| l9-sharpe.json | `quiz[2].widget.options[1].text` | It should raise `ZeroDivisionError` | correct | course convention for 0/0, stated |
| l9-sharpe.json | `quiz[2].widget.options[1].why` | A rule that never trades is a normal input. A crash would stop a whole parameter sweep. | correct | course convention for 0/0, stated |
| l9-sharpe.json | `quiz[2].widget.options[2].text` | `nan` | correct | course convention for 0/0, stated |
| l9-sharpe.json | `quiz[2].widget.options[2].why` | NaN spreads through every later sum and sort. A flat rule earned nothing per unit of ri... | correct | course convention for 0/0, stated |
| l9-sharpe.json | `quiz[2].widget.options[3].text` | `math.inf` | correct | course convention for 0/0, stated |
| l9-sharpe.json | `quiz[2].widget.options[3].why` | Infinite return per unit of risk would rank it first. It earned nothing. | correct | course convention for 0/0, stated |
| l9-sharpe.json | `quiz[2].feedback.correct` | 0.0: no return and no risk. | correct | course convention for 0/0, stated |
| l9-sharpe.json | `quiz[2].feedback.generic` | Not quite right. What did the rule earn? | correct | course convention for 0/0, stated |
| l9-sharpe.json | `quiz[2].explain.text` | With no spread the ratio is 0/0. The course's convention, shared with fin-ml, returns 0... | correct | course convention for 0/0, stated |
| l9-sharpe.json | `quiz[3].prose` | A backtest on two years of daily data shows an annualised Sharpe of 0.8. | correct | 1/sqrt(2) = 0.71; 0.8/0.71 = 1.1 |
| l9-sharpe.json | `quiz[3].question` | Which statement is fair? | correct | 1/sqrt(2) = 0.71; 0.8/0.71 = 1.1 |
| l9-sharpe.json | `quiz[3].widget.options[0].text` | The standard error is about 0.71, so it is not clearly above 0. | correct | 1/sqrt(2) = 0.71; 0.8/0.71 = 1.1 |
| l9-sharpe.json | `quiz[3].widget.options[1].text` | It is 0.8 standard errors from zero, since the error is 1. | correct | 1/sqrt(2) = 0.71; 0.8/0.71 = 1.1 |
| l9-sharpe.json | `quiz[3].widget.options[1].why` | One year gives an error near 1. Two years give $1/\sqrt{2} = 0.71$. | correct | 1/sqrt(2) = 0.71; 0.8/0.71 = 1.1 |
| l9-sharpe.json | `quiz[3].widget.options[2].text` | Two years is 504 returns, so the error is tiny. | correct | 1/sqrt(2) = 0.71; 0.8/0.71 = 1.1 |
| l9-sharpe.json | `quiz[3].widget.options[2].why` | The error shrinks with the square root of years, not of days: $1/\sqrt{2}$. | correct | 1/sqrt(2) = 0.71; 0.8/0.71 = 1.1 |
| l9-sharpe.json | `quiz[3].widget.options[3].text` | It is significant because it is above 0.5. | correct | 1/sqrt(2) = 0.71; 0.8/0.71 = 1.1 |
| l9-sharpe.json | `quiz[3].widget.options[3].why` | Significance compares the Sharpe with its error, not with a fixed number. | correct | 1/sqrt(2) = 0.71; 0.8/0.71 = 1.1 |
| l9-sharpe.json | `quiz[3].feedback.correct` | 0.8 is about 1.1 errors from zero. | correct | 1/sqrt(2) = 0.71; 0.8/0.71 = 1.1 |
| l9-sharpe.json | `quiz[3].feedback.generic` | Not quite right. Compute $1/\sqrt{2}$ and compare. | correct | 1/sqrt(2) = 0.71; 0.8/0.71 = 1.1 |
| l9-sharpe.json | `quiz[3].explain.text` | The error is about $1/\sqrt{2} = 0.71$ in annual units. A Sharpe of 0.8 sits only 1.1 e... | correct | 1/sqrt(2) = 0.71; 0.8/0.71 = 1.1 |
| l10-drawdown-calmar.json | `objectives[0]` | Compute maximum drawdown and the Calmar ratio. | correct | Bacon, Practical Portfolio Performance Measurement ch. 3 to 6; Young (1991) Calmar; Magdon-Ismail et al. (2004) |
| l10-drawdown-calmar.json | `objectives[1]` | Measure how long a strategy stays below its peak. | correct | Bacon, Practical Portfolio Performance Measurement ch. 3 to 6; Young (1991) Calmar; Magdon-Ismail et al. (2004) |
| l10-drawdown-calmar.json | `screens[0].prose` | Rule A's equity from the last lesson: 1-day momentum on `make_bars()`, net of costs, fr... | correct | script check l10.s0 |
| l10-drawdown-calmar.json | `screens[0].question` | Tap the two markers that start and end the worst fall: the high it fell from and the lo... | correct | script check l10.s0 |
| l10-drawdown-calmar.json | `screens[0].widget.answer` | ["m4", "m5"] | correct | script check l10.s0 |
| l10-drawdown-calmar.json | `screens[0].widget.wrong[0].set` | ["m1", "m4"] | correct | script check l10.s0 |
| l10-drawdown-calmar.json | `screens[0].widget.wrong[1].set` | ["m2", "m3"] | correct | script check l10.s0 |
| l10-drawdown-calmar.json | `screens[0].hints[0].text` | A fall starts at a high and ends at a later low. | correct | script check l10.s0 |
| l10-drawdown-calmar.json | `screens[0].hints[1].text` | Look after the highest point of the curve. | correct | script check l10.s0 |
| l10-drawdown-calmar.json | `screens[0].hints[2].text` | From July 2022's high to August 2023's low. | correct | script check l10.s0 |
| l10-drawdown-calmar.json | `screens[0].feedback.correct` | July 2022 to August 2023: the worst fall from a high. | correct | script check l10.s0 |
| l10-drawdown-calmar.json | `screens[0].feedback.generic` | Not quite right. Pick a high, then the lowest point after it. | correct | script check l10.s0 |
| l10-drawdown-calmar.json | `screens[0].feedback.byKey.range` | Those are the lowest and highest points overall, but the low came first. From November ... | correct | script check l10.s0 |
| l10-drawdown-calmar.json | `screens[0].feedback.byKey.second` | February to April 2020 is a fall of 15%. A later one is deeper. | correct | script check l10.s0 |
| l10-drawdown-calmar.json | `screens[0].feedback.byKey.m0` | The start is a high only until the curve rises above it. | correct | script check l10.s0 |
| l10-drawdown-calmar.json | `screens[0].explain.text` | From £1,397k in July 2022 the equity fell to £1,074k in August 2023, a fall of 23.1%. E... | correct | script check l10.s0 |
| l10-drawdown-calmar.json | `screens[1].prose` | Slide today along the curve. The dashed line is the **running peak**: the highest equit... | correct | script check l10.s1, l10.s1.range; pytest l11 and plotting sign conventions checked |
| l10-drawdown-calmar.json | `screens[1].question` | Slide to the deepest point below the running peak. What is the drawdown there, in %? | correct | script check l10.s1, l10.s1.range; pytest l11 and plotting sign conventions checked |
| l10-drawdown-calmar.json | `screens[1].widget.answer` | -0.2311 | correct | script check l10.s1, l10.s1.range; pytest l11 and plotting sign conventions checked |
| l10-drawdown-calmar.json | `screens[1].widget.accept` | −23.1%, within 0.6 points | correct | script check l10.s1, l10.s1.range; pytest l11 and plotting sign conventions checked |
| l10-drawdown-calmar.json | `screens[1].widget.wrong[0].value` | 0.2311 | correct | script check l10.s1, l10.s1.range; pytest l11 and plotting sign conventions checked |
| l10-drawdown-calmar.json | `screens[1].widget.wrong[1].value` | -0.3731 | correct | script check l10.s1, l10.s1.range; pytest l11 and plotting sign conventions checked |
| l10-drawdown-calmar.json | `screens[1].widget.wrong[2].value` | -0.1503 | correct | script check l10.s1, l10.s1.range; pytest l11 and plotting sign conventions checked |
| l10-drawdown-calmar.json | `screens[1].hints[0].text` | The running peak only moves up. Where is the gap below it widest? | correct | script check l10.s1, l10.s1.range; pytest l11 and plotting sign conventions checked |
| l10-drawdown-calmar.json | `screens[1].hints[1].text` | Try August 2023. | correct | script check l10.s1, l10.s1.range; pytest l11 and plotting sign conventions checked |
| l10-drawdown-calmar.json | `screens[1].hints[2].text` | Slide to 28 August 2023 and read the caption. | correct | script check l10.s1, l10.s1.range; pytest l11 and plotting sign conventions checked |
| l10-drawdown-calmar.json | `screens[1].feedback.correct` | −23.1%: the **maximum drawdown**. | correct | script check l10.s1, l10.s1.range; pytest l11 and plotting sign conventions checked |
| l10-drawdown-calmar.json | `screens[1].feedback.generic` | Not quite right. Find the day where the caption's drawdown is most negative. | correct | script check l10.s1, l10.s1.range; pytest l11 and plotting sign conventions checked |
| l10-drawdown-calmar.json | `screens[1].feedback.byKey.positive` | Right size, wrong sign. The course writes drawdowns as negative fractions: −0.231. | correct | script check l10.s1, l10.s1.range; pytest l11 and plotting sign conventions checked |
| l10-drawdown-calmar.json | `screens[1].feedback.byKey.range` | That compares the overall low with the overall high. The low came before the high. | correct | script check l10.s1, l10.s1.range; pytest l11 and plotting sign conventions checked |
| l10-drawdown-calmar.json | `screens[1].feedback.byKey.early` | That is the April 2020 fall. A deeper one comes later. | correct | script check l10.s1, l10.s1.range; pytest l11 and plotting sign conventions checked |
| l10-drawdown-calmar.json | `screens[1].explain.text` | The **drawdown** each day is equity over the running peak, minus 1: 0 at a new high, ne... | correct | script check l10.s1, l10.s1.range; pytest l11 and plotting sign conventions checked |
| l10-drawdown-calmar.json | `screens[2].prose` | The sample ends on 31 October 2023 with rule A at £1,160,461. It never got back to its ... | correct | script check l10.s2 |
| l10-drawdown-calmar.json | `screens[2].question` | What is the drawdown on the last day, in %? | correct | script check l10.s2 |
| l10-drawdown-calmar.json | `screens[2].widget.answer` | -0.1694 | correct | script check l10.s2 |
| l10-drawdown-calmar.json | `screens[2].widget.accept` | −16.9% ($1{,}160{,}461 / 1{,}397{,}068 - 1$) | correct | script check l10.s2 |
| l10-drawdown-calmar.json | `screens[2].widget.wrong[0].value` | 0 | correct | script check l10.s2 |
| l10-drawdown-calmar.json | `screens[2].widget.wrong[1].value` | 0.1605 | correct | script check l10.s2 |
| l10-drawdown-calmar.json | `screens[2].widget.wrong[2].value` | 0.1694 | correct | script check l10.s2 |
| l10-drawdown-calmar.json | `screens[2].hints[0].text` | Compare the last value with the running peak, not with the start. | correct | script check l10.s2 |
| l10-drawdown-calmar.json | `screens[2].hints[1].text` | The peak is the dashed line. | correct | script check l10.s2 |
| l10-drawdown-calmar.json | `screens[2].hints[2].text` | $1{,}160{,}461 / 1{,}397{,}068 - 1$. | correct | script check l10.s2 |
| l10-drawdown-calmar.json | `screens[2].feedback.correct` | −16.9%: still under water at the end. | correct | script check l10.s2 |
| l10-drawdown-calmar.json | `screens[2].feedback.generic` | Not quite right. Divide the last equity by the July 2022 peak and subtract 1. | correct | script check l10.s2 |
| l10-drawdown-calmar.json | `screens[2].feedback.byKey.zero` | A drawdown that has not recovered still counts. Rule A ends 16.9% below its peak. | correct | script check l10.s2 |
| l10-drawdown-calmar.json | `screens[2].feedback.byKey.gain` | That is the gain since the start. Drawdown compares with the peak. | correct | script check l10.s2 |
| l10-drawdown-calmar.json | `screens[2].feedback.byKey.sign` | The final £1,160,461 is below the £1,397,068 peak, so the ratio less 1 is negative. A p... | correct | script check l10.s2 |
| l10-drawdown-calmar.json | `screens[2].explain.text` | $1{,}160{,}461 / 1{,}397{,}068 - 1 = -0.169$. A fall that has not recovered by the end ... | correct | script check l10.s2 |
| l10-drawdown-calmar.json | `screens[3].prose` | Two curves from £100 built from the **same ten daily returns**: five days of +3% and fi... | correct | script check l10.s3: 0.98^5 - 1 |
| l10-drawdown-calmar.json | `screens[3].question` | What is Y's maximum drawdown, in %? Give 1 decimal place. | correct | script check l10.s3: 0.98^5 - 1 |
| l10-drawdown-calmar.json | `screens[3].widget.answer` | -0.0961 | correct | script check l10.s3: 0.98^5 - 1 |
| l10-drawdown-calmar.json | `screens[3].widget.accept` | −9.6% ($0.98^5 - 1$) | correct | script check l10.s3: 0.98^5 - 1 |
| l10-drawdown-calmar.json | `screens[3].widget.wrong[0].value` | -0.02 | correct | script check l10.s3: 0.98^5 - 1 |
| l10-drawdown-calmar.json | `screens[3].widget.wrong[1].value` | -0.1 | correct | script check l10.s3: 0.98^5 - 1 |
| l10-drawdown-calmar.json | `screens[3].widget.wrong[2].value` | 0.0961 | correct | script check l10.s3: 0.98^5 - 1 |
| l10-drawdown-calmar.json | `screens[3].hints[0].text` | Where is Y's peak? | correct | script check l10.s3: 0.98^5 - 1 |
| l10-drawdown-calmar.json | `screens[3].hints[1].text` | After the fifth gain. | correct | script check l10.s3: 0.98^5 - 1 |
| l10-drawdown-calmar.json | `screens[3].hints[2].text` | Five falls of 2% compound: $0.98^5 - 1$. | correct | script check l10.s3: 0.98^5 - 1 |
| l10-drawdown-calmar.json | `screens[3].feedback.correct` | −9.6% for Y against −2.0% for X, with the same Sharpe. | correct | script check l10.s3: 0.98^5 - 1 |
| l10-drawdown-calmar.json | `screens[3].feedback.generic` | Not quite right. Y peaks after five gains, then falls five times by 2%. | correct | script check l10.s3: 0.98^5 - 1 |
| l10-drawdown-calmar.json | `screens[3].feedback.byKey.x` | That is X's drawdown: one 2% fall at a time. Y's losses run together. | correct | script check l10.s3: 0.98^5 - 1 |
| l10-drawdown-calmar.json | `screens[3].feedback.byKey.sum` | You added five 2% falls. They compound: $0.98^5 = 0.904$. | correct | script check l10.s3: 0.98^5 - 1 |
| l10-drawdown-calmar.json | `screens[3].feedback.byKey.sign` | 0.98⁵ − 1 is below zero, because five losing days in a row take value off the peak. A p... | correct | script check l10.s3: 0.98^5 - 1 |
| l10-drawdown-calmar.json | `screens[3].explain.text` | Y peaks at £115.93, then falls to £104.79: $0.98^5 - 1 = -9.6\%$. X never falls more th... | correct | script check l10.s3: 0.98^5 - 1 |
| l10-drawdown-calmar.json | `screens[4].prose` | The **Calmar ratio** is yearly growth per unit of worst fall: $\text{CAGR} / \|\text{ma... | correct | script check l10.s4 |
| l10-drawdown-calmar.json | `screens[4].question` | Fill in rule A's CAGR (as a decimal) and its Calmar ratio. | correct | script check l10.s4 |
| l10-drawdown-calmar.json | `screens[4].widget.rows[0][1].answer` | 0.0302 | correct | script check l10.s4 |
| l10-drawdown-calmar.json | `screens[4].widget.rows[1][1].answer` | 0.1308 | correct | script check l10.s4 |
| l10-drawdown-calmar.json | `screens[4].hints[0].text` | The power $252/1259 = 0.2002$ turns five years of growth into one. | correct | script check l10.s4 |
| l10-drawdown-calmar.json | `screens[4].hints[1].text` | Use the last two rows. | correct | script check l10.s4 |
| l10-drawdown-calmar.json | `screens[4].hints[2].text` | $1.160461^{0.2002} - 1 = 0.0302$; then $0.0302/0.2311$. | correct | script check l10.s4 |
| l10-drawdown-calmar.json | `screens[4].feedback.correct` | CAGR 3.0% a year, Calmar 0.13. | correct | script check l10.s4 |
| l10-drawdown-calmar.json | `screens[4].feedback.generic` | Not quite right. Raise the growth factor to the power $252/1259$, subtract 1, then divi... | correct | script check l10.s4 |
| l10-drawdown-calmar.json | `screens[4].explain.text` | $1.160461^{252/1259} - 1 = 0.0302$, and $0.0302 / 0.2311 = 0.131$. Rule A grows 3% a ye... | imprecise | FINDING 4: eight years is the drawdown over the CAGR, 7.6; digging out of -23.1% at 3.02% takes 8.8 years (script check l10.s4.digout) |
| l10-drawdown-calmar.json | `screens[5].prose` | A colleague computes rule A's maximum drawdown as `equity.min() / equity.max() - 1` and... | correct | script check l10.s5.rise, l10.s1.range |
| l10-drawdown-calmar.json | `screens[5].question` | What is wrong with −37.3%? | correct | script check l10.s5.rise, l10.s1.range |
| l10-drawdown-calmar.json | `screens[5].widget.options[0].text` | The lowest point came before the highest, so nobody lost that much from a peak. | correct | script check l10.s5.rise, l10.s1.range |
| l10-drawdown-calmar.json | `screens[5].widget.options[1].text` | Nothing: the biggest gap between high and low is the drawdown. | correct | script check l10.s5.rise, l10.s1.range |
| l10-drawdown-calmar.json | `screens[5].widget.options[1].why` | You compared two points in the wrong order. A drawdown is a fall from an earlier peak t... | correct | script check l10.s5.rise, l10.s1.range |
| l10-drawdown-calmar.json | `screens[5].widget.options[2].text` | It should divide by the minimum, giving 59.5%. | correct | script check l10.s5.rise, l10.s1.range |
| l10-drawdown-calmar.json | `screens[5].widget.options[2].why` | Dividing by the low measures the rise back, not the fall. The issue is order, not the d... | correct | script check l10.s5.rise, l10.s1.range |
| l10-drawdown-calmar.json | `screens[5].widget.options[3].text` | It should be +37.3%. | correct | script check l10.s5.rise, l10.s1.range |
| l10-drawdown-calmar.json | `screens[5].widget.options[3].why` | The sign is a convention. The number itself is wrong because the low came first. | correct | script check l10.s5.rise, l10.s1.range |
| l10-drawdown-calmar.json | `screens[5].hints[0].text` | Which comes first in time, the lowest or the highest point? | correct | script check l10.s5.rise, l10.s1.range |
| l10-drawdown-calmar.json | `screens[5].hints[1].text` | Compare the two markers' dates. | correct | script check l10.s5.rise, l10.s1.range |
| l10-drawdown-calmar.json | `screens[5].hints[2].text` | A fall must start at a high and end later. | correct | script check l10.s5.rise, l10.s1.range |
| l10-drawdown-calmar.json | `screens[5].feedback.correct` | The low of November 2019 came before the high of July 2022. The real worst fall is −23.1%. | correct | script check l10.s5.rise, l10.s1.range |
| l10-drawdown-calmar.json | `screens[5].feedback.generic` | Not quite right. Look at the order of the two points. | correct | script check l10.s5.rise, l10.s1.range |
| l10-drawdown-calmar.json | `screens[5].feedback.byKey.nothing` | That is the trap. Min over max ignores time, so a rise can be reported as a fall. | correct | script check l10.s5.rise, l10.s1.range |
| l10-drawdown-calmar.json | `screens[5].explain.text` | From November 2019 to July 2022 the equity rose 60%. Min over max ignores that order. T... | correct | script check l10.s5.rise, l10.s1.range |
| l10-drawdown-calmar.json | `screens[6].prose` | Edge case. A rule's equity only rises: £100, £101, £103, £106, £108. Its maximum drawdo... | correct | CAGR > 0 over a zero drawdown is unbounded; convention stated |
| l10-drawdown-calmar.json | `screens[6].question` | What should `calmar` return for it? | correct | CAGR > 0 over a zero drawdown is unbounded; convention stated |
| l10-drawdown-calmar.json | `screens[6].widget.options[0].text` | `math.inf`, and the report says why | correct | CAGR > 0 over a zero drawdown is unbounded; convention stated |
| l10-drawdown-calmar.json | `screens[6].widget.options[1].text` | `0.0` | correct | CAGR > 0 over a zero drawdown is unbounded; convention stated |
| l10-drawdown-calmar.json | `screens[6].widget.options[1].why` | Zero would rank it with a rule that earns nothing. It earned 8% with no fall at all. | correct | CAGR > 0 over a zero drawdown is unbounded; convention stated |
| l10-drawdown-calmar.json | `screens[6].widget.options[2].text` | Raise `ZeroDivisionError` | correct | CAGR > 0 over a zero drawdown is unbounded; convention stated |
| l10-drawdown-calmar.json | `screens[6].widget.options[2].why` | A crash would stop a whole parameter sweep on a perfectly good input. | correct | CAGR > 0 over a zero drawdown is unbounded; convention stated |
| l10-drawdown-calmar.json | `screens[6].widget.options[3].text` | The CAGR itself | correct | CAGR > 0 over a zero drawdown is unbounded; convention stated |
| l10-drawdown-calmar.json | `screens[6].widget.options[3].why` | That divides by 1, as if the curve had fallen 100%. It has not fallen at all. | correct | CAGR > 0 over a zero drawdown is unbounded; convention stated |
| l10-drawdown-calmar.json | `screens[6].hints[0].text` | Growth over no fall: how big is that ratio? | correct | CAGR > 0 over a zero drawdown is unbounded; convention stated |
| l10-drawdown-calmar.json | `screens[6].hints[1].text` | The curve never dips. | correct | CAGR > 0 over a zero drawdown is unbounded; convention stated |
| l10-drawdown-calmar.json | `screens[6].hints[2].text` | Positive over zero is unbounded. | correct | CAGR > 0 over a zero drawdown is unbounded; convention stated |
| l10-drawdown-calmar.json | `screens[6].feedback.correct` | Unbounded, and labelled as such. | correct | CAGR > 0 over a zero drawdown is unbounded; convention stated |
| l10-drawdown-calmar.json | `screens[6].feedback.generic` | Not quite right. A positive CAGR divided by a fall of 0 has no upper limit. | correct | CAGR > 0 over a zero drawdown is unbounded; convention stated |
| l10-drawdown-calmar.json | `screens[6].explain.text` | A positive CAGR over a zero drawdown is unbounded, so we return `math.inf` and say so i... | correct | CAGR > 0 over a zero drawdown is unbounded; convention stated |
| l10-drawdown-calmar.json | `screens[7].prose` | What you measured, as formulas. With $M_t = \max_{s \le t} E_s$, the running peak: $$D_... | correct | pandas reference (rolling/shift/pct_change/cummax): cummax is causal, max is full-sample |
| l10-drawdown-calmar.json | `screens[7].question` | Which line computes $M_t$ for a Series `equity`? | correct | pandas reference (rolling/shift/pct_change/cummax): cummax is causal, max is full-sample |
| l10-drawdown-calmar.json | `screens[7].widget.options[0].text` | `equity.cummax()` | correct | pandas reference (rolling/shift/pct_change/cummax): cummax is causal, max is full-sample |
| l10-drawdown-calmar.json | `screens[7].widget.options[1].text` | `equity.max()` | correct | pandas reference (rolling/shift/pct_change/cummax): cummax is causal, max is full-sample |
| l10-drawdown-calmar.json | `screens[7].widget.options[1].why` | That is one number, the highest value of the whole series. On day 10 it reads a peak fr... | correct | pandas reference (rolling/shift/pct_change/cummax): cummax is causal, max is full-sample |
| l10-drawdown-calmar.json | `screens[7].widget.options[2].text` | `equity.rolling(252).max()` | correct | pandas reference (rolling/shift/pct_change/cummax): cummax is causal, max is full-sample |
| l10-drawdown-calmar.json | `screens[7].widget.options[2].why` | That forgets a peak after a year, so an old high stops counting while you are still bel... | correct | pandas reference (rolling/shift/pct_change/cummax): cummax is causal, max is full-sample |
| l10-drawdown-calmar.json | `screens[7].widget.options[3].text` | `equity.cummin()` | correct | pandas reference (rolling/shift/pct_change/cummax): cummax is causal, max is full-sample |
| l10-drawdown-calmar.json | `screens[7].widget.options[3].why` | That is the running low. A drawdown is measured from the high. | correct | pandas reference (rolling/shift/pct_change/cummax): cummax is causal, max is full-sample |
| l10-drawdown-calmar.json | `screens[7].feedback.correct` | `cummax` is the highest value up to each day. | correct | pandas reference (rolling/shift/pct_change/cummax): cummax is causal, max is full-sample |
| l10-drawdown-calmar.json | `screens[7].feedback.generic` | Not quite right. You need the highest value so far, on each day. | correct | pandas reference (rolling/shift/pct_change/cummax): cummax is causal, max is full-sample |
| l10-drawdown-calmar.json | `screens[7].explain.text` | `cummax` looks only backwards, as an event loop would. `equity.max()` is the full-sampl... | correct | pandas reference (rolling/shift/pct_change/cummax): cummax is causal, max is full-sample |
| l10-drawdown-calmar.json | `screens[8].prose` | `drawdown(equity)` returns a Series the same length as `equity` (a list or a Series, in... | correct | page grader exit 0 |
| l10-drawdown-calmar.json | `screens[8].question` | Complete `drawdown(equity)` and `max_drawdown(equity)`. | correct | page grader exit 0 |
| l10-drawdown-calmar.json | `screens[8].widget.solution` | model solution passes every hidden test; the starter fails | correct | page grader exit 0 |
| l10-drawdown-calmar.json | `screens[8].widget.how` | Check runs 9 hidden tests: hand curves (rising, one value, starting at the peak), the s... | correct | page grader exit 0 |
| l10-drawdown-calmar.json | `screens[8].hints[0].text` | Divide by the running peak and subtract 1. | correct | page grader exit 0 |
| l10-drawdown-calmar.json | `screens[8].hints[1].text` | `e.cummax()` is the running peak. | correct | page grader exit 0 |
| l10-drawdown-calmar.json | `screens[8].hints[2].text` | `return e / e.cummax() - 1`, and `float(drawdown(equity).min())`. | correct | page grader exit 0 |
| l10-drawdown-calmar.json | `screens[8].feedback.correct` | Rule A: −0.2311 at worst, −0.1694 on the last day. | correct | page grader exit 0 |
| l10-drawdown-calmar.json | `screens[8].feedback.generic` | Not quite right. Check the sign and that you used the running peak, not `max()`. | correct | page grader exit 0 |
| l10-drawdown-calmar.json | `screens[8].explain.text` | `e / e.cummax() - 1` is the whole function. A positive drawdown here and a negative one... | correct | page grader exit 0 |
| l10-drawdown-calmar.json | `screens[9].prose` | `cagr(equity, periods=252)` uses $n$ = number of returns, one fewer than the values. `c... | correct | page grader exit 0; cagr([100, 110], periods=1) with n = 2 gives 4.9% |
| l10-drawdown-calmar.json | `screens[9].question` | Complete `cagr(equity, periods=252)` and `calmar(equity, periods=252)`. | correct | page grader exit 0; cagr([100, 110], periods=1) with n = 2 gives 4.9% |
| l10-drawdown-calmar.json | `screens[9].widget.solution` | model solution passes every hidden test; the starter fails | correct | page grader exit 0; cagr([100, 110], periods=1) with n = 2 gives 4.9% |
| l10-drawdown-calmar.json | `screens[9].widget.how` | Check runs 8 hidden tests: hand curves with `periods=1` (each value a year), a curve of... | correct | page grader exit 0; cagr([100, 110], periods=1) with n = 2 gives 4.9% |
| l10-drawdown-calmar.json | `screens[9].hints[0].text` | Four values make three returns. | correct | page grader exit 0; cagr([100, 110], periods=1) with n = 2 gives 4.9% |
| l10-drawdown-calmar.json | `screens[9].hints[1].text` | `n = len(e) - 1`. | correct | page grader exit 0; cagr([100, 110], periods=1) with n = 2 gives 4.9% |
| l10-drawdown-calmar.json | `screens[9].hints[2].text` | `(e[-1] / e[0]) ** (periods / n) - 1`; Calmar is that over `abs(mdd)`, or `math.inf` wh... | correct | page grader exit 0; cagr([100, 110], periods=1) with n = 2 gives 4.9% |
| l10-drawdown-calmar.json | `screens[9].feedback.correct` | Rule A: CAGR 0.0302, Calmar 0.1308. | correct | page grader exit 0; cagr([100, 110], periods=1) with n = 2 gives 4.9% |
| l10-drawdown-calmar.json | `screens[9].feedback.generic` | Not quite right. Is your $n$ the number of returns or the number of values? | correct | page grader exit 0; cagr([100, 110], periods=1) with n = 2 gives 4.9% |
| l10-drawdown-calmar.json | `screens[9].explain.text` | With $n$ = values instead of returns, the sample looks one period longer: `cagr([100, 1... | correct | page grader exit 0; cagr([100, 110], periods=1) with n = 2 gives 4.9% |
| l10-drawdown-calmar.json | `screens[10].prose` | Depth is one half of the pain; length is the other. `longest_underwater(equity)` return... | correct | page grader exit 0; script check l10.s10: 346 bars |
| l10-drawdown-calmar.json | `screens[10].question` | Complete `longest_underwater(equity)`. | correct | page grader exit 0; script check l10.s10: 346 bars |
| l10-drawdown-calmar.json | `screens[10].widget.solution` | model solution passes every hidden test; the starter fails | correct | page grader exit 0; script check l10.s10: 346 bars |
| l10-drawdown-calmar.json | `screens[10].widget.how` | Check runs 7 hidden tests: hand curves (two spells, none, one still open, a return exac... | correct | page grader exit 0; script check l10.s10: 346 bars |
| l10-drawdown-calmar.json | `screens[10].hints[0].text` | Keep the peak so far and the length of the current spell. | correct | page grader exit 0; script check l10.s10: 346 bars |
| l10-drawdown-calmar.json | `screens[10].hints[1].text` | `x >= peak` ends a spell. | correct | page grader exit 0; script check l10.s10: 346 bars |
| l10-drawdown-calmar.json | `screens[10].hints[2].text` | On a new high reset `run` to 0; otherwise add 1 and keep the largest `run`. | correct | page grader exit 0; script check l10.s10: 346 bars |
| l10-drawdown-calmar.json | `screens[10].feedback.correct` | Rule A has been under its July 2022 peak for 346 bars, still open at the end. | correct | page grader exit 0; script check l10.s10: 346 bars |
| l10-drawdown-calmar.json | `screens[10].feedback.generic` | Not quite right. Check the test where the curve returns exactly to its peak. | correct | page grader exit 0; script check l10.s10: 346 bars |
| l10-drawdown-calmar.json | `screens[10].explain.text` | One pass with the peak and a counter is enough. Rule A's 346 bars are about 16 months: ... | correct | page grader exit 0; script check l10.s10: 346 bars |
| l10-drawdown-calmar.json | `screens[11].prose` | An allocator will cut any manager whose live drawdown reaches −15%. A manager shows a f... | correct | maximum drawdown is a sample extreme that grows with horizon (Magdon-Ismail et al. 2004); Monte Carlo script check l10.s11.mc |
| l10-drawdown-calmar.json | `screens[11].question` | Which is the fair reading of the −12%? | correct | maximum drawdown is a sample extreme that grows with horizon (Magdon-Ismail et al. 2004); Monte Carlo script check l10.s11.mc |
| l10-drawdown-calmar.json | `screens[11].widget.options[0].text` | It is the worst of one five-year path; the next five years can easily fall further. | correct | maximum drawdown is a sample extreme that grows with horizon (Magdon-Ismail et al. 2004); Monte Carlo script check l10.s11.mc |
| l10-drawdown-calmar.json | `screens[11].widget.options[1].text` | It is the worst the strategy can do, so the −15% rule is safe. | correct | maximum drawdown is a sample extreme that grows with horizon (Magdon-Ismail et al. 2004); Monte Carlo script check l10.s11.mc |
| l10-drawdown-calmar.json | `screens[11].widget.options[1].why` | A maximum drawdown is a sample maximum. A different five years would give a different w... | correct | maximum drawdown is a sample extreme that grows with horizon (Magdon-Ismail et al. 2004); Monte Carlo script check l10.s11.mc |
| l10-drawdown-calmar.json | `screens[11].widget.options[2].text` | It is the typical fall, so falls of −15% are rare. | correct | maximum drawdown is a sample extreme that grows with horizon (Magdon-Ismail et al. 2004); Monte Carlo script check l10.s11.mc |
| l10-drawdown-calmar.json | `screens[11].widget.options[2].why` | The maximum is the extreme of one path, not the typical fall. | correct | maximum drawdown is a sample extreme that grows with horizon (Magdon-Ismail et al. 2004); Monte Carlo script check l10.s11.mc |
| l10-drawdown-calmar.json | `screens[11].widget.options[3].text` | Longer live trading will make drawdowns smaller. | correct | maximum drawdown is a sample extreme that grows with horizon (Magdon-Ismail et al. 2004); Monte Carlo script check l10.s11.mc |
| l10-drawdown-calmar.json | `screens[11].widget.options[3].why` | The longer you run, the more chances for a deep fall. Maximum drawdown grows with the l... | correct | maximum drawdown is a sample extreme that grows with horizon (Magdon-Ismail et al. 2004); Monte Carlo script check l10.s11.mc |
| l10-drawdown-calmar.json | `screens[11].hints[0].text` | Is −12% a law of the strategy or a result of one history? | correct | maximum drawdown is a sample extreme that grows with horizon (Magdon-Ismail et al. 2004); Monte Carlo script check l10.s11.mc |
| l10-drawdown-calmar.json | `screens[11].hints[1].text` | The cut sits only 3 points below the backtest. | correct | maximum drawdown is a sample extreme that grows with horizon (Magdon-Ismail et al. 2004); Monte Carlo script check l10.s11.mc |
| l10-drawdown-calmar.json | `screens[11].hints[2].text` | The worst of one path is one draw; the next path has its own worst. | correct | maximum drawdown is a sample extreme that grows with horizon (Magdon-Ismail et al. 2004); Monte Carlo script check l10.s11.mc |
| l10-drawdown-calmar.json | `screens[11].feedback.correct` | A maximum drawdown is one sample's extreme. | correct | maximum drawdown is a sample extreme that grows with horizon (Magdon-Ismail et al. 2004); Monte Carlo script check l10.s11.mc |
| l10-drawdown-calmar.json | `screens[11].feedback.generic` | Not quite right. Think of the backtest as one of many possible five-year paths. | correct | maximum drawdown is a sample extreme that grows with horizon (Magdon-Ismail et al. 2004); Monte Carlo script check l10.s11.mc |
| l10-drawdown-calmar.json | `screens[11].explain.text` | The backtest's −12% is the worst of one path; another five years would give a different... | correct | maximum drawdown is a sample extreme that grows with horizon (Magdon-Ismail et al. 2004); Monte Carlo script check l10.s11.mc |
| l10-drawdown-calmar.json | `summary.ideas[0]` | Drawdown is equity over its running peak, minus 1: zero at a new high, negative below it. | correct | restates s0 to s9 |
| l10-drawdown-calmar.json | `summary.ideas[1]` | Maximum drawdown is the worst fall from an earlier peak; the Sharpe ratio ignores the o... | correct | restates s0 to s9 |
| l10-drawdown-calmar.json | `summary.ideas[2]` | Calmar is CAGR over the size of the maximum drawdown: $\infty$ for a curve that never f... | correct | restates s0 to s9 |
| l10-drawdown-calmar.json | `summary.formula.name` | Drawdown and Calmar | correct | restates s0 to s9 |
| l10-drawdown-calmar.json | `summary.formula.tex` | D_t = \frac{E_t}{\max_{s \le t} E_s} - 1, \qquad \text{Calmar} = \frac{(E_n/E_0)^{252/n... | correct | restates s0 to s9 |
| l10-drawdown-calmar.json | `summary.formula.note` | $n$ is the number of daily returns; a drawdown still open at the end counts. | correct | restates s0 to s9 |
| l10-drawdown-calmar.json | `summary.trap` | Lowest over highest ignores time: if the low came first, it reports a fall nobody suffe... | correct | restates s0 to s9 |
| l10-drawdown-calmar.json | `quiz[0].prose` | Equity goes £200k, £250k, £200k, £300k, £240k. | correct | script check l10.q0 |
| l10-drawdown-calmar.json | `quiz[0].question` | What is the maximum drawdown, in %? | correct | script check l10.q0 |
| l10-drawdown-calmar.json | `quiz[0].widget.answer` | -0.2 | correct | script check l10.q0 |
| l10-drawdown-calmar.json | `quiz[0].widget.accept` | −20% (both falls are 20%) | correct | script check l10.q0 |
| l10-drawdown-calmar.json | `quiz[0].widget.wrong[0].value` | -0.3333 | correct | script check l10.q0 |
| l10-drawdown-calmar.json | `quiz[0].widget.wrong[1].value` | 0.2 | correct | script check l10.q0 |
| l10-drawdown-calmar.json | `quiz[0].feedback.correct` | Both falls are −20%: 250 to 200 and 300 to 240. | correct | script check l10.q0 |
| l10-drawdown-calmar.json | `quiz[0].feedback.generic` | Not quite right. Measure each fall from the high before it. | correct | script check l10.q0 |
| l10-drawdown-calmar.json | `quiz[0].feedback.byKey.range` | You compared the lowest with the highest. The £200k low came before the £300k high. | correct | script check l10.q0 |
| l10-drawdown-calmar.json | `quiz[0].feedback.byKey.pos` | Right size; the course writes drawdowns as negative. | correct | script check l10.q0 |
| l10-drawdown-calmar.json | `quiz[0].explain.text` | $200/250 - 1 = -0.2$ and $240/300 - 1 = -0.2$. The £200k values are not falls from £300... | correct | script check l10.q0 |
| l10-drawdown-calmar.json | `quiz[1].prose` | A strategy grows 8% a year compounded and its maximum drawdown is −20%. | correct | 0.08/0.20 |
| l10-drawdown-calmar.json | `quiz[1].question` | What is its Calmar ratio? | correct | 0.08/0.20 |
| l10-drawdown-calmar.json | `quiz[1].widget.options[0].text` | 0.4 | correct | 0.08/0.20 |
| l10-drawdown-calmar.json | `quiz[1].widget.options[1].text` | −0.4 | correct | 0.08/0.20 |
| l10-drawdown-calmar.json | `quiz[1].widget.options[1].why` | Calmar divides by the size of the drawdown, so a gaining strategy has a positive Calmar. | correct | 0.08/0.20 |
| l10-drawdown-calmar.json | `quiz[1].widget.options[2].text` | 2.5 | correct | 0.08/0.20 |
| l10-drawdown-calmar.json | `quiz[1].widget.options[2].why` | That is drawdown over growth, upside down. | correct | 0.08/0.20 |
| l10-drawdown-calmar.json | `quiz[1].widget.options[3].text` | 1.6 | correct | 0.08/0.20 |
| l10-drawdown-calmar.json | `quiz[1].widget.options[3].why` | You multiplied. Calmar divides growth by the fall. | correct | 0.08/0.20 |
| l10-drawdown-calmar.json | `quiz[1].feedback.correct` | $0.08/0.20 = 0.4$. | correct | 0.08/0.20 |
| l10-drawdown-calmar.json | `quiz[1].feedback.generic` | Not quite right. CAGR over the absolute drawdown. | correct | 0.08/0.20 |
| l10-drawdown-calmar.json | `quiz[1].explain.text` | $0.08 / \|-0.20\| = 0.4$: each year's growth is 0.4 of the worst fall. | correct | 0.08/0.20 |
| l10-drawdown-calmar.json | `quiz[2].prose` | Edge case: equity goes £100, £95, £97, £99 and the sample ends. | correct | running peak 100; trough 95 |
| l10-drawdown-calmar.json | `quiz[2].question` | Which is right? | correct | running peak 100; trough 95 |
| l10-drawdown-calmar.json | `quiz[2].widget.options[0].text` | Maximum drawdown −5%, underwater for 3 bars, not recovered. | correct | running peak 100; trough 95 |
| l10-drawdown-calmar.json | `quiz[2].widget.options[1].text` | No drawdown: the first value is not a peak. | correct | running peak 100; trough 95 |
| l10-drawdown-calmar.json | `quiz[2].widget.options[1].why` | The first value is the running peak until something beats it. | correct | running peak 100; trough 95 |
| l10-drawdown-calmar.json | `quiz[2].widget.options[2].text` | Maximum drawdown −1%: it ends at £99. | correct | running peak 100; trough 95 |
| l10-drawdown-calmar.json | `quiz[2].widget.options[2].why` | The worst point is £95, not the last one. | correct | running peak 100; trough 95 |
| l10-drawdown-calmar.json | `quiz[2].widget.options[3].text` | Underwater for 2 bars, since £99 nearly recovers. | correct | running peak 100; trough 95 |
| l10-drawdown-calmar.json | `quiz[2].widget.options[3].why` | Nearly is not back. Every bar below £100 counts. | correct | running peak 100; trough 95 |
| l10-drawdown-calmar.json | `quiz[2].feedback.correct` | −5% at £95, and 3 bars below £100. | correct | running peak 100; trough 95 |
| l10-drawdown-calmar.json | `quiz[2].feedback.generic` | Not quite right. Treat £100 as the peak. | correct | running peak 100; trough 95 |
| l10-drawdown-calmar.json | `quiz[2].explain.text` | The curve starts at its peak, £100. It falls to £95 (−5%) and is still below £100 three... | correct | running peak 100; trough 95 |
| l10-drawdown-calmar.json | `quiz[3].prose` | `max_drawdown` returns 0.25 for a 25% fall in one module and −0.25 in another. A filter... | correct | 0.4 > -0.3 is True |
| l10-drawdown-calmar.json | `quiz[3].question` | What does the filter do with a 40% fall from the first module? | correct | 0.4 > -0.3 is True |
| l10-drawdown-calmar.json | `quiz[3].widget.options[0].text` | It keeps it, because 0.4 > −0.3. | correct | 0.4 > -0.3 is True |
| l10-drawdown-calmar.json | `quiz[3].widget.options[1].text` | It drops it, because 40% is worse than 30%. | correct | 0.4 > -0.3 is True |
| l10-drawdown-calmar.json | `quiz[3].widget.options[1].why` | That is what you meant. The code compares 0.4 with −0.3 and keeps it. | correct | 0.4 > -0.3 is True |
| l10-drawdown-calmar.json | `quiz[3].widget.options[2].text` | It raises an error. | correct | 0.4 > -0.3 is True |
| l10-drawdown-calmar.json | `quiz[3].widget.options[2].why` | Comparing two floats never raises. The mistake is silent. | correct | 0.4 > -0.3 is True |
| l10-drawdown-calmar.json | `quiz[3].widget.options[3].text` | It drops every strategy. | correct | 0.4 > -0.3 is True |
| l10-drawdown-calmar.json | `quiz[3].widget.options[3].why` | Positive drawdowns are all above −0.3, so they all pass. | correct | 0.4 > -0.3 is True |
| l10-drawdown-calmar.json | `quiz[3].feedback.correct` | Silently kept: one sign convention, everywhere. | correct | 0.4 > -0.3 is True |
| l10-drawdown-calmar.json | `quiz[3].feedback.generic` | Not quite right. Evaluate `0.4 > -0.3`. | correct | 0.4 > -0.3 is True |
| l10-drawdown-calmar.json | `quiz[3].explain.text` | With the positive convention every strategy passes the filter. Mixed signs fail silentl... | correct | 0.4 > -0.3 is True |
| l11-turnover.json | `objectives[0]` | Measure turnover and estimate what it costs. | correct | two-sided turnover and cost drag: Grinold and Kahn, Active Portfolio Management ch. 16; Almgren et al. (2005) square-root impact |
| l11-turnover.json | `objectives[1]` | Estimate how large a book a rule can run before impact erases its edge. | correct | two-sided turnover and cost drag: Grinold and Kahn, Active Portfolio Management ch. 16; Almgren et al. (2005) square-root impact |
| l11-turnover.json | `screens[0].prose` | Two rules have the same gross Sharpe ratio, 1.0, and the same volatility, 15% a year. R... | correct | script check l11.s0: 12.6% and 0.63% off 15% |
| l11-turnover.json | `screens[0].question` | Which rule still has a Sharpe ratio above 0.5 after costs? | correct | script check l11.s0: 12.6% and 0.63% off 15% |
| l11-turnover.json | `screens[0].widget.options[0].text` | Only M | correct | script check l11.s0: 12.6% and 0.63% off 15% |
| l11-turnover.json | `screens[0].widget.options[1].text` | Only D | correct | script check l11.s0: 12.6% and 0.63% off 15% |
| l11-turnover.json | `screens[0].widget.options[1].why` | D trades twenty times as much, so it pays twenty times the cost on the same gross edge. | correct | script check l11.s0: 12.6% and 0.63% off 15% |
| l11-turnover.json | `screens[0].widget.options[2].text` | Both: 5 bp is tiny | correct | script check l11.s0: 12.6% and 0.63% off 15% |
| l11-turnover.json | `screens[0].widget.options[2].why` | 5 bp a day on the whole book is 12.6% a year for D, almost its whole 15% of gross return. | correct | script check l11.s0: 12.6% and 0.63% off 15% |
| l11-turnover.json | `screens[0].widget.options[3].text` | Neither | correct | script check l11.s0: 12.6% and 0.63% off 15% |
| l11-turnover.json | `screens[0].widget.options[3].why` | M pays only 0.63% a year in costs, which barely dents a 15% gross return. | correct | script check l11.s0: 12.6% and 0.63% off 15% |
| l11-turnover.json | `screens[0].hints[0].text` | Yearly cost = traded a day × 252 × 5 bp. | correct | script check l11.s0: 12.6% and 0.63% off 15% |
| l11-turnover.json | `screens[0].hints[1].text` | Compare the last column. | correct | script check l11.s0: 12.6% and 0.63% off 15% |
| l11-turnover.json | `screens[0].hints[2].text` | D: $1 \times 252 \times 0.0005 = 12.6\%$ a year. M: 0.63%. Divide each by 15%. | correct | script check l11.s0: 12.6% and 0.63% off 15% |
| l11-turnover.json | `screens[0].feedback.correct` | M keeps 0.96; D falls to 0.16. | correct | script check l11.s0: 12.6% and 0.63% off 15% |
| l11-turnover.json | `screens[0].feedback.generic` | Not quite right. Work out each rule's yearly cost and take it off a 15% return. | correct | script check l11.s0: 12.6% and 0.63% off 15% |
| l11-turnover.json | `screens[0].explain.text` | D pays $1.00 \times 252 \times 5\text{ bp} = 12.6\%$ a year, cutting its Sharpe by $12.... | correct | script check l11.s0: 12.6% and 0.63% off 15% |
| l11-turnover.json | `screens[1].prose` | The vectorised path from l1 on `make_bars()`: momentum with lookbacks 1, 5 and 20, fill... | correct | script check l11.s1.f1, f5, f20, l11.s1.key, l11.s1.ex |
| l11-turnover.json | `screens[1].question` | At what cost per unit traded does lookback 1's net Sharpe reach 0? Give 1 decimal place. | correct | script check l11.s1.f1, f5, f20, l11.s1.key, l11.s1.ex |
| l11-turnover.json | `screens[1].widget.answer` | 3.439 | correct | script check l11.s1.f1, f5, f20, l11.s1.key, l11.s1.ex |
| l11-turnover.json | `screens[1].widget.accept` | 3.4 bp, to one decimal place | correct | script check l11.s1.f1, f5, f20, l11.s1.key, l11.s1.ex |
| l11-turnover.json | `screens[1].widget.wrong[0].value` | 3.33 | correct | script check l11.s1.f1, f5, f20, l11.s1.key, l11.s1.ex |
| l11-turnover.json | `screens[1].hints[0].text` | Drag until the caption's Sharpe changes sign. | correct | script check l11.s1.f1, f5, f20, l11.s1.key, l11.s1.ex |
| l11-turnover.json | `screens[1].hints[1].text` | Watch where the lookback-1 line crosses 0. | correct | script check l11.s1.f1, f5, f20, l11.s1.key, l11.s1.ex |
| l11-turnover.json | `screens[1].hints[2].text` | Between 3 and 4 bp: about 3.4. | correct | script check l11.s1.f1, f5, f20, l11.s1.key, l11.s1.ex |
| l11-turnover.json | `screens[1].feedback.correct` | About 3.4 bp: the **break-even cost**. | correct | script check l11.s1.f1, f5, f20, l11.s1.key, l11.s1.ex |
| l11-turnover.json | `screens[1].feedback.generic` | Not quite right. Find where the lookback-1 line crosses the zero line. | correct | script check l11.s1.f1, f5, f20, l11.s1.key, l11.s1.ex |
| l11-turnover.json | `screens[1].feedback.byKey.gross` | That is the gross edge per day in bp. Divide it by the units traded a day to get the co... | correct | script check l11.s1.f1, f5, f20, l11.s1.key, l11.s1.ex |
| l11-turnover.json | `screens[1].explain.text` | Lookback 1 earns 3.33 bp a day gross and trades 0.97 of the book a day, so it breaks ev... | correct | script check l11.s1.f1, f5, f20, l11.s1.key, l11.s1.ex |
| l11-turnover.json | `screens[2].prose` | The slope of each line is set by how much the rule trades: its **turnover**, the mean a... | correct | script check l11.s2; fin-ml l10 divides by n - 1: checked |
| l11-turnover.json | `screens[2].question` | What is the turnover of these six days of positions? Give 3 decimal places. | correct | script check l11.s2; fin-ml l10 divides by n - 1: checked |
| l11-turnover.json | `screens[2].widget.answer` | 0.6667 | correct | script check l11.s2; fin-ml l10 divides by n - 1: checked |
| l11-turnover.json | `screens[2].widget.accept` | 0.667 ($4/6$) | correct | script check l11.s2; fin-ml l10 divides by n - 1: checked |
| l11-turnover.json | `screens[2].widget.wrong[0].value` | 0.5 | correct | script check l11.s2; fin-ml l10 divides by n - 1: checked |
| l11-turnover.json | `screens[2].widget.wrong[1].value` | 0.8 | correct | script check l11.s2; fin-ml l10 divides by n - 1: checked |
| l11-turnover.json | `screens[2].hints[0].text` | List $\|w_t - w_{t-1}\|$ for each day, with $w_0 = 0$ before day 1. | correct | script check l11.s2; fin-ml l10 divides by n - 1: checked |
| l11-turnover.json | `screens[2].hints[1].text` | The flip on day 4 moves the position by 2. | correct | script check l11.s2; fin-ml l10 divides by n - 1: checked |
| l11-turnover.json | `screens[2].hints[2].text` | Changes 0, 1, 0, 2, 0, 1: total 4 over 6 days. | correct | script check l11.s2; fin-ml l10 divides by n - 1: checked |
| l11-turnover.json | `screens[2].feedback.correct` | 4 units over 6 days: 0.667. | correct | script check l11.s2; fin-ml l10 divides by n - 1: checked |
| l11-turnover.json | `screens[2].feedback.generic` | Not quite right. Add the absolute changes, the flip counting 2, and divide by 6. | correct | script check l11.s2; fin-ml l10 divides by n - 1: checked |
| l11-turnover.json | `screens[2].feedback.byKey.flip-one` | You counted the flip from +1 to −1 as one unit. It sells 1 to get flat and 1 more to go... | correct | script check l11.s2; fin-ml l10 divides by n - 1: checked |
| l11-turnover.json | `screens[2].feedback.byKey.n-1` | You divided by 5 changes. The course divides by all 6 days, the entry counted from 0. | correct | script check l11.s2; fin-ml l10 divides by n - 1: checked |
| l11-turnover.json | `screens[2].explain.text` | From 0: +1 on day 2, −2 on day 4, +1 on day 6. That is 4 units traded over 6 days, so 0... | correct | script check l11.s2; fin-ml l10 divides by n - 1: checked |
| l11-turnover.json | `screens[3].prose` | A long-only book never goes short; it rebalances between levels of exposure. Here it st... | correct | script check l11.s3 |
| l11-turnover.json | `screens[3].question` | What is its turnover per day? | correct | script check l11.s3 |
| l11-turnover.json | `screens[3].widget.answer` | 0.18 | correct | script check l11.s3 |
| l11-turnover.json | `screens[3].widget.accept` | 0.18 ($0.9/5$) | correct | script check l11.s3 |
| l11-turnover.json | `screens[3].widget.wrong[0].value` | 0.08 | correct | script check l11.s3 |
| l11-turnover.json | `screens[3].widget.wrong[1].value` | 0.52 | correct | script check l11.s3 |
| l11-turnover.json | `screens[3].hints[0].text` | Start from 0 before day 1. | correct | script check l11.s3 |
| l11-turnover.json | `screens[3].hints[1].text` | Day 1's entry is 0.5 on its own. | correct | script check l11.s3 |
| l11-turnover.json | `screens[3].hints[2].text` | Changes 0.5, 0.1, 0, 0.2, 0.1: total 0.9. | correct | script check l11.s3 |
| l11-turnover.json | `screens[3].feedback.correct` | 0.9 over 5 days: 0.18. | correct | script check l11.s3 |
| l11-turnover.json | `screens[3].feedback.generic` | Not quite right. Add the absolute daily changes, entry included, and divide by 5. | correct | script check l11.s3 |
| l11-turnover.json | `screens[3].feedback.byKey.no-entry` | You left out the entry on day 1. Buying 0.5 of the book costs money too. | correct | script check l11.s3 |
| l11-turnover.json | `screens[3].feedback.byKey.mean-pos` | That is the average position, not the average change. | correct | script check l11.s3 |
| l11-turnover.json | `screens[3].explain.text` | Changes of 0.5, 0.1, 0, 0.2 and 0.1 add to 0.9, so turnover is 0.18 a day. Most of it i... | correct | script check l11.s3 |
| l11-turnover.json | `screens[4].prose` | Cost drag is the yearly cost of trading: turnover × 252 × cost per unit traded. A rule ... | imprecise | FINDING 3: does not say the entry is ignored |
| l11-turnover.json | `screens[4].question` | What is its cost drag per year, in %? | correct | 2 x 252 x 2.5 bp |
| l11-turnover.json | `screens[4].widget.answer` | 0.126 | imprecise | FINDING 3: right at turnover 2 a day; the eight days drawn, entry from 0 as s2 and s3 teach, give 1.875 and 11.8% (script check l11.s4.convention) |
| l11-turnover.json | `screens[4].widget.accept` | 12.6% ($2 \times 252 \times 0.00025$) | correct | 2 x 252 x 2.5 bp |
| l11-turnover.json | `screens[4].widget.wrong[0].value` | 0.063 | correct | 2 x 252 x 2.5 bp |
| l11-turnover.json | `screens[4].widget.wrong[1].value` | 0.0005 | correct | 2 x 252 x 2.5 bp |
| l11-turnover.json | `screens[4].hints[0].text` | What is the turnover when every day is a flip? | correct | 2 x 252 x 2.5 bp |
| l11-turnover.json | `screens[4].hints[1].text` | Each flip moves the position by 2. | correct | 2 x 252 x 2.5 bp |
| l11-turnover.json | `screens[4].hints[2].text` | $2 \times 252 \times 2.5 / 10{,}000 = 0.126$. | correct | 2 x 252 x 2.5 bp |
| l11-turnover.json | `screens[4].feedback.correct` | 12.6% a year, at only 2.5 bp a trade. | correct | 2 x 252 x 2.5 bp |
| l11-turnover.json | `screens[4].feedback.generic` | Not quite right. Turnover is 2 a day; multiply by 252 and by 0.00025. | correct | 2 x 252 x 2.5 bp |
| l11-turnover.json | `screens[4].feedback.byKey.one` | You counted each flip as one unit. Each moves the position by 2. | correct | 2 x 252 x 2.5 bp |
| l11-turnover.json | `screens[4].feedback.byKey.daily` | That is one day's cost. Multiply by 252 for the year. | correct | 2 x 252 x 2.5 bp |
| l11-turnover.json | `screens[4].explain.text` | Turnover is 2 a day, so the drag is $2 \times 252 \times 0.00025 = 0.126$: 12.6% a year... | correct | 2 x 252 x 2.5 bp |
| l11-turnover.json | `screens[5].prose` | Lookback 1 on `make_bars()` holds +1 or −1 of the book. It changes position on 48.5% of... | correct | script check l11.s5.days: 611 flips in 1,260 days |
| l11-turnover.json | `screens[5].question` | What is the course's turnover for lookback 1? | correct | script check l11.s5.days: 611 flips in 1,260 days |
| l11-turnover.json | `screens[5].widget.options[0].text` | 0.97 | correct | script check l11.s5.days: 611 flips in 1,260 days |
| l11-turnover.json | `screens[5].widget.options[1].text` | 0.49 | correct | script check l11.s5.days: 611 flips in 1,260 days |
| l11-turnover.json | `screens[5].widget.options[1].why` | You counted each flip as one trade of one unit. A flip moves the position by 2. | correct | script check l11.s5.days: 611 flips in 1,260 days |
| l11-turnover.json | `screens[5].widget.options[2].text` | 9,698 shares | correct | script check l11.s5.days: 611 flips in 1,260 days |
| l11-turnover.json | `screens[5].widget.options[2].why` | Shares depend on the book and the price. Turnover as a fraction of equity compares acro... | correct | script check l11.s5.days: 611 flips in 1,260 days |
| l11-turnover.json | `screens[5].widget.options[3].text` | 244 | correct | script check l11.s5.days: 611 flips in 1,260 days |
| l11-turnover.json | `screens[5].widget.options[3].why` | That is units traded in a year. The course reports turnover per day. | correct | script check l11.s5.days: 611 flips in 1,260 days |
| l11-turnover.json | `screens[5].hints[0].text` | How many units does one flip trade? | correct | script check l11.s5.days: 611 flips in 1,260 days |
| l11-turnover.json | `screens[5].hints[1].text` | Combine the first two rows. | correct | script check l11.s5.days: 611 flips in 1,260 days |
| l11-turnover.json | `screens[5].hints[2].text` | $0.485 \times 2 \approx 0.97$. | correct | script check l11.s5.days: 611 flips in 1,260 days |
| l11-turnover.json | `screens[5].feedback.correct` | 0.97 of the book a day. | correct | script check l11.s5.days: 611 flips in 1,260 days |
| l11-turnover.json | `screens[5].feedback.generic` | Not quite right. Days with a trade times the size of each trade. | correct | script check l11.s5.days: 611 flips in 1,260 days |
| l11-turnover.json | `screens[5].feedback.byKey.flips` | That is the trap: it halves the cost drag. At 2.5 bp the true drag is 6.1% a year, not ... | correct | script check l11.s5.days: 611 flips in 1,260 days |
| l11-turnover.json | `screens[5].explain.text` | Trades on 48.5% of days, each of 2 units, give 0.97 a day. Counting flips as one unit h... | correct | script check l11.s5.days: 611 flips in 1,260 days |
| l11-turnover.json | `screens[6].prose` | Edge cases. A rule that never trades has turnover 0 and no cost drag. Buy and hold trad... | correct | script check l11.s6 |
| l11-turnover.json | `screens[6].question` | What is buy and hold's cost drag per year at 2.5 bp, in bp? | correct | script check l11.s6 |
| l11-turnover.json | `screens[6].widget.answer` | 0.5 | correct | script check l11.s6 |
| l11-turnover.json | `screens[6].widget.accept` | 0.5 bp ($\tfrac{1}{1260} \times 252 \times 2.5$) | correct | script check l11.s6 |
| l11-turnover.json | `screens[6].widget.wrong[0].value` | 2.5 | correct | script check l11.s6 |
| l11-turnover.json | `screens[6].widget.wrong[1].value` | 630 | correct | script check l11.s6 |
| l11-turnover.json | `screens[6].hints[0].text` | Turnover is one unit over 1,260 days. | correct | script check l11.s6 |
| l11-turnover.json | `screens[6].hints[1].text` | The buy-and-hold point sits almost at 0. | correct | script check l11.s6 |
| l11-turnover.json | `screens[6].hints[2].text` | $\tfrac{1}{1260} \times 252 \times 2.5 = 0.5$. | correct | script check l11.s6 |
| l11-turnover.json | `screens[6].feedback.correct` | Half a basis point a year: the entry, spread over five years. | correct | script check l11.s6 |
| l11-turnover.json | `screens[6].feedback.generic` | Not quite right. Turnover is $1/1260$; multiply by 252 and by 2.5 bp. | correct | script check l11.s6 |
| l11-turnover.json | `screens[6].feedback.byKey.whole` | That is the whole entry cost, paid once. Per year over five years it is a fifth of that. | correct | script check l11.s6 |
| l11-turnover.json | `screens[6].feedback.byKey.daily-all` | That charges the full book every day. Buy and hold trades only once. | correct | script check l11.s6 |
| l11-turnover.json | `screens[6].explain.text` | Buying once costs 2.5 bp in total, which is 0.5 bp a year over five years. The benchmar... | correct | script check l11.s6 |
| l11-turnover.json | `screens[7].prose` | What you computed, as formulas, for positions $w_t$ as fractions of equity with $w_0 = ... | correct | script check l11.s7; fin-ml l10 prints 7.31 and 0.927 |
| l11-turnover.json | `screens[7].question` | Lookback 2 on `make_bars()` earns 3.54 bp a day gross with turnover 0.61. What is its b... | correct | script check l11.s7; fin-ml l10 prints 7.31 and 0.927 |
| l11-turnover.json | `screens[7].widget.options[0].text` | 5.8 bp | correct | script check l11.s7; fin-ml l10 prints 7.31 and 0.927 |
| l11-turnover.json | `screens[7].widget.options[1].text` | 2.2 bp | correct | script check l11.s7; fin-ml l10 prints 7.31 and 0.927 |
| l11-turnover.json | `screens[7].widget.options[1].why` | You multiplied: $3.54 \times 0.61$. Break-even divides the edge by the turnover. | correct | script check l11.s7; fin-ml l10 prints 7.31 and 0.927 |
| l11-turnover.json | `screens[7].widget.options[2].text` | 0.17 bp | correct | script check l11.s7; fin-ml l10 prints 7.31 and 0.927 |
| l11-turnover.json | `screens[7].widget.options[2].why` | You divided the turnover by the edge: the ratio is upside down. | correct | script check l11.s7; fin-ml l10 prints 7.31 and 0.927 |
| l11-turnover.json | `screens[7].widget.options[3].text` | 3.54 bp | correct | script check l11.s7; fin-ml l10 prints 7.31 and 0.927 |
| l11-turnover.json | `screens[7].widget.options[3].why` | That ignores how much it trades. Each unit traded pays the cost. | correct | script check l11.s7; fin-ml l10 prints 7.31 and 0.927 |
| l11-turnover.json | `screens[7].feedback.correct` | $3.54/0.61 = 5.8$ bp: more room than lookback 1's 3.4. | correct | script check l11.s7; fin-ml l10 prints 7.31 and 0.927 |
| l11-turnover.json | `screens[7].feedback.generic` | Not quite right. Edge per day over units traded per day. | correct | script check l11.s7; fin-ml l10 prints 7.31 and 0.927 |
| l11-turnover.json | `screens[7].explain.text` | $c^* = 3.54/0.61 = 5.8$ bp. Lookback 2 earns about the same per day as lookback 1 but t... | correct | script check l11.s7; fin-ml l10 prints 7.31 and 0.927 |
| l11-turnover.json | `screens[8].prose` | `turnover(positions)` takes positions as fractions of equity (a list or a Series) and r... | correct | page grader exit 0 |
| l11-turnover.json | `screens[8].question` | Complete `turnover(positions)` and `cost_drag(turnover_per_day, cost_bp, periods=252)`. | correct | page grader exit 0 |
| l11-turnover.json | `screens[8].widget.solution` | model solution passes every hidden test; the starter fails | correct | page grader exit 0 |
| l11-turnover.json | `screens[8].widget.how` | Check runs 11 hidden tests: seven turnovers (a flip, a long-only book, daily flips, no ... | correct | page grader exit 0 |
| l11-turnover.json | `screens[8].hints[0].text` | Add `abs(p - prev)` each day, then move `prev` on. | correct | page grader exit 0 |
| l11-turnover.json | `screens[8].hints[1].text` | Divide by the number of days, not of changes. | correct | page grader exit 0 |
| l11-turnover.json | `screens[8].hints[2].text` | `cost_drag` is `turnover_per_day * periods * cost_bp / 10_000`. | correct | page grader exit 0 |
| l11-turnover.json | `screens[8].feedback.correct` | Turnover and drag, in the course's convention. | correct | page grader exit 0 |
| l11-turnover.json | `screens[8].feedback.generic` | Not quite right. Check the entry from 0 and the division by $n$. | correct | page grader exit 0 |
| l11-turnover.json | `screens[8].explain.text` | Starting `prev` at 0 makes the entry count. Buy and hold over 1,260 days gets $1/1260$,... | correct | page grader exit 0 |
| l11-turnover.json | `screens[9].prose` | Impact grows with size: $c\,\sigma\sqrt{Q/V}$ from l7, with $\sigma = 1.2\%$ and $V$ th... | correct | script check l11.s9.table, l11.s9.base, l11.s9.key, l11.s9.ratio |
| l11-turnover.json | `screens[9].question` | With $c = 1$, tap every book size at which net Sharpe is still at least half the spread... | correct | script check l11.s9.table, l11.s9.base, l11.s9.key, l11.s9.ratio |
| l11-turnover.json | `screens[9].widget.answer` | ["r0"] | correct | script check l11.s9.table, l11.s9.base, l11.s9.key, l11.s9.ratio |
| l11-turnover.json | `screens[9].widget.wrong[0].set` | ["r0", "r1"] | correct | script check l11.s9.table, l11.s9.base, l11.s9.key, l11.s9.ratio |
| l11-turnover.json | `screens[9].hints[0].text` | Half of 0.394 is 0.197. | correct | script check l11.s9.table, l11.s9.base, l11.s9.key, l11.s9.ratio |
| l11-turnover.json | `screens[9].hints[1].text` | Read the $c = 1$ column. | correct | script check l11.s9.table, l11.s9.base, l11.s9.key, l11.s9.ratio |
| l11-turnover.json | `screens[9].hints[2].text` | Only rows at or above 0.197 count. | correct | script check l11.s9.table, l11.s9.base, l11.s9.key, l11.s9.ratio |
| l11-turnover.json | `screens[9].feedback.correct` | Only the smallest book. This edge has almost no capacity. | correct | script check l11.s9.table, l11.s9.base, l11.s9.key, l11.s9.ratio |
| l11-turnover.json | `screens[9].feedback.generic` | Not quite right. Keep rows whose $c = 1$ value is at least 0.197. | correct | script check l11.s9.table, l11.s9.base, l11.s9.key, l11.s9.ratio |
| l11-turnover.json | `screens[9].feedback.byKey.c25` | You read the $c = 1/4$ column. With the course's $c = 1$, the £100,000 book is already ... | correct | script check l11.s9.table, l11.s9.base, l11.s9.key, l11.s9.ratio |
| l11-turnover.json | `screens[9].feedback.byKey.r2` | At £1m the net Sharpe is negative. | correct | script check l11.s9.table, l11.s9.base, l11.s9.key, l11.s9.ratio |
| l11-turnover.json | `screens[9].explain.text` | Impact grows like $\sqrt{\text{book}}$, so each tenfold rise in the book costs roughly ... | correct | script check l11.s9.table, l11.s9.base, l11.s9.key, l11.s9.ratio |
| l11-turnover.json | `screens[10].prose` | Now the table in code. `unit_positions(bars, lookback)`, `open_returns(bars)`, `adv_sha... | correct | page grader exit 0; ADV shifted one bar, so known before the open |
| l11-turnover.json | `screens[10].question` | Complete `capacity_table(bars, lookback, book_sizes, c=1.0, half_spread_bp=2.0, sigma=0... | correct | page grader exit 0; ADV shifted one bar, so known before the open |
| l11-turnover.json | `screens[10].widget.solution` | model solution passes every hidden test; the starter fails | correct | page grader exit 0; ADV shifted one bar, so known before the open |
| l11-turnover.json | `screens[10].widget.how` | Check runs 7 hidden tests on `bars = make_bars()` and on `make_bars(250)`, at lookbacks... | correct | page grader exit 0; ADV shifted one bar, so known before the open |
| l11-turnover.json | `screens[10].hints[0].text` | Shares traded: `q = dp * book / bars["open"]`. | correct | page grader exit 0; ADV shifted one bar, so known before the open |
| l11-turnover.json | `screens[10].hints[1].text` | Impact in bp: `c * sigma * np.sqrt(q / adv) * 10_000`. | correct | page grader exit 0; ADV shifted one bar, so known before the open |
| l11-turnover.json | `screens[10].hints[2].text` | `net = p * r - dp * (half_spread_bp + impact) / 10_000`, then `round(sharpe(net.iloc[:-... | correct | page grader exit 0; ADV shifted one bar, so known before the open |
| l11-turnover.json | `screens[10].feedback.correct` | Net Sharpe by book size, from the same vectorised path. | correct | page grader exit 0; ADV shifted one bar, so known before the open |
| l11-turnover.json | `screens[10].feedback.generic` | Not quite right. Check the units: impact in bp per unit traded, divided by 10,000. | correct | page grader exit 0; ADV shifted one bar, so known before the open |
| l11-turnover.json | `screens[10].explain.text` | With $c = 0$ every book gives the spread-only Sharpe, which is a good self-check. Impac... | correct | page grader exit 0; ADV shifted one bar, so known before the open |
| l11-turnover.json | `screens[11].prose` | A portfolio manager reads your study of lookback 2. They ask: "How much can this run be... | correct | script check l11.s11.fresh (seeds 1 to 40), l11.s11.fresh2 |
| l11-turnover.json | `screens[11].question` | Which line belongs in the results note? | correct | script check l11.s11.fresh (seeds 1 to 40), l11.s11.fresh2 |
| l11-turnover.json | `screens[11].widget.options[0].text` | Under about £100k at $c = 1$; beyond that, impact erases the edge. | correct | script check l11.s11.fresh (seeds 1 to 40), l11.s11.fresh2 |
| l11-turnover.json | `screens[11].widget.options[1].text` | It can run £100m: the gross Sharpe does not depend on size. | correct | script check l11.s11.fresh (seeds 1 to 40), l11.s11.fresh2 |
| l11-turnover.json | `screens[11].widget.options[1].why` | Gross Sharpe ignores cost, and cost grows with size. The PM asked about money that trades. | correct | script check l11.s11.fresh (seeds 1 to 40), l11.s11.fresh2 |
| l11-turnover.json | `screens[11].widget.options[2].text` | It can run £1m, using $c = 0.25$. | correct | script check l11.s11.fresh (seeds 1 to 40), l11.s11.fresh2 |
| l11-turnover.json | `screens[11].widget.options[2].why` | Choosing the friendliest impact constant to get a bigger number is the bias the note sh... | correct | script check l11.s11.fresh (seeds 1 to 40), l11.s11.fresh2 |
| l11-turnover.json | `screens[11].widget.options[3].text` | Capacity is not something a backtest can say. | correct | script check l11.s11.fresh (seeds 1 to 40), l11.s11.fresh2 |
| l11-turnover.json | `screens[11].widget.options[3].why` | A backtest with an impact model can give an estimate. State the model and its constant. | correct | script check l11.s11.fresh (seeds 1 to 40), l11.s11.fresh2 |
| l11-turnover.json | `screens[11].hints[0].text` | Which book sizes still have a positive edge? | correct | script check l11.s11.fresh (seeds 1 to 40), l11.s11.fresh2 |
| l11-turnover.json | `screens[11].hints[1].text` | Look at the £1m row. | correct | script check l11.s11.fresh (seeds 1 to 40), l11.s11.fresh2 |
| l11-turnover.json | `screens[11].hints[2].text` | Say the size, the impact model and its constant in one line. | correct | script check l11.s11.fresh (seeds 1 to 40), l11.s11.fresh2 |
| l11-turnover.json | `screens[11].feedback.correct` | A number, the model behind it and a verdict. | correct | script check l11.s11.fresh (seeds 1 to 40), l11.s11.fresh2 |
| l11-turnover.json | `screens[11].feedback.generic` | Not quite right. Answer with a size, at the stated cost model. | correct | script check l11.s11.fresh (seeds 1 to 40), l11.s11.fresh2 |
| l11-turnover.json | `screens[11].explain.text` | The honest line names a size, the model and the constant. Here impact turns the rule in... | correct | script check l11.s11.fresh (seeds 1 to 40), l11.s11.fresh2 |
| l11-turnover.json | `summary.ideas[0]` | Turnover is the mean absolute daily change in position as a fraction of equity, the ent... | correct | restates s0 to s9 |
| l11-turnover.json | `summary.ideas[1]` | Cost drag is $252 \times$ turnover $\times$ cost per unit; the break-even cost is gross... | correct | restates s0 to s9 |
| l11-turnover.json | `summary.ideas[2]` | Impact grows with the square root of size, so net Sharpe falls with the book: capacity ... | correct | restates s0 to s9 |
| l11-turnover.json | `summary.formula.name` | Turnover, drag and break-even | correct | restates s0 to s9 |
| l11-turnover.json | `summary.formula.tex` | \tau = \frac{1}{n}\sum_{t=1}^{n}\|w_t - w_{t-1}\|, \quad \text{drag} = 252\,\tau\,c, \q... | correct | restates s0 to s9 |
| l11-turnover.json | `summary.formula.note` | Two-sided turnover, with $w_0 = 0$; one-sided turnover is half of it. | correct | restates s0 to s9 |
| l11-turnover.json | `summary.trap` | Counting a flip from +1 to −1 as one unit halves the turnover and every cost estimate b... | correct | restates s0 to s9 |
| l11-turnover.json | `quiz[0].prose` | From flat, a book holds 1, 1, 0, 0 of equity over four days. | correct | 2 units over 4 days |
| l11-turnover.json | `quiz[0].question` | What is its turnover per day? | correct | 2 units over 4 days |
| l11-turnover.json | `quiz[0].widget.answer` | 0.5 | correct | 2 units over 4 days |
| l11-turnover.json | `quiz[0].widget.accept` | 0.5 ($2/4$) | correct | 2 units over 4 days |
| l11-turnover.json | `quiz[0].widget.wrong[0].value` | 0.25 | correct | 2 units over 4 days |
| l11-turnover.json | `quiz[0].widget.wrong[1].value` | 0.6667 | correct | 2 units over 4 days |
| l11-turnover.json | `quiz[0].feedback.correct` | Buy 1, sell 1: 2 units over 4 days. | correct | 2 units over 4 days |
| l11-turnover.json | `quiz[0].feedback.generic` | Not quite right. Count the entry from 0 and the exit. | correct | 2 units over 4 days |
| l11-turnover.json | `quiz[0].feedback.byKey.no-entry` | You missed the entry on day 1. | correct | 2 units over 4 days |
| l11-turnover.json | `quiz[0].feedback.byKey.n-1` | You divided by 3 changes. Divide by the 4 days. | correct | 2 units over 4 days |
| l11-turnover.json | `quiz[0].explain.text` | Changes 1, 0, 1, 0 from a flat start: 2 units over 4 days, 0.5 a day. | correct | 2 units over 4 days |
| l11-turnover.json | `quiz[1].prose` | A rule has turnover 0.4 a day and pays 5 bp per unit traded. | correct | 0.4 x 252 x 5 bp |
| l11-turnover.json | `quiz[1].question` | What is its cost drag per year? | correct | 0.4 x 252 x 5 bp |
| l11-turnover.json | `quiz[1].widget.options[0].text` | 5.04% | correct | 0.4 x 252 x 5 bp |
| l11-turnover.json | `quiz[1].widget.options[1].text` | 0.02% | correct | 0.4 x 252 x 5 bp |
| l11-turnover.json | `quiz[1].widget.options[1].why` | That is one day's cost. Multiply by 252. | correct | 0.4 x 252 x 5 bp |
| l11-turnover.json | `quiz[1].widget.options[2].text` | 2.52% | correct | 0.4 x 252 x 5 bp |
| l11-turnover.json | `quiz[1].widget.options[2].why` | You halved it. The 0.4 is already two-sided turnover. | correct | 0.4 x 252 x 5 bp |
| l11-turnover.json | `quiz[1].widget.options[3].text` | 50.4% | correct | 0.4 x 252 x 5 bp |
| l11-turnover.json | `quiz[1].widget.options[3].why` | You used 50 bp. 5 bp is 0.0005. | correct | 0.4 x 252 x 5 bp |
| l11-turnover.json | `quiz[1].feedback.correct` | $0.4 \times 252 \times 0.0005 = 0.0504$. | correct | 0.4 x 252 x 5 bp |
| l11-turnover.json | `quiz[1].feedback.generic` | Not quite right. Turnover × 252 × cost. | correct | 0.4 x 252 x 5 bp |
| l11-turnover.json | `quiz[1].explain.text` | $0.4 \times 252 = 100.8$ units a year, each costing 0.05%: 5.04% a year. | correct | 0.4 x 252 x 5 bp |
| l11-turnover.json | `quiz[2].prose` | A signal earns 2 bp a day gross with turnover 0.25. | correct | 2/0.25 |
| l11-turnover.json | `quiz[2].question` | What is its break-even cost per unit traded, in bp? | correct | 2/0.25 |
| l11-turnover.json | `quiz[2].widget.answer` | 8 | correct | 2/0.25 |
| l11-turnover.json | `quiz[2].widget.accept` | 8 bp ($2/0.25$) | correct | 2/0.25 |
| l11-turnover.json | `quiz[2].widget.wrong[0].value` | 0.5 | correct | 2/0.25 |
| l11-turnover.json | `quiz[2].feedback.correct` | 8 bp. | correct | 2/0.25 |
| l11-turnover.json | `quiz[2].feedback.generic` | Not quite right. Gross per day over turnover. | correct | 2/0.25 |
| l11-turnover.json | `quiz[2].feedback.byKey.mult` | You multiplied. Divide the edge by the turnover. | correct | 2/0.25 |
| l11-turnover.json | `quiz[2].explain.text` | Each day it trades a quarter of the book, so each unit traded carries $2/0.25 = 8$ bp o... | correct | 2/0.25 |
| l11-turnover.json | `quiz[3].prose` | Under the square-root impact model, a rule's impact cost per unit traded is 4 bp on a £... | correct | sqrt(4) = 2 |
| l11-turnover.json | `quiz[3].question` | What is it on a £40m book, trading the same fractions of the book? | correct | sqrt(4) = 2 |
| l11-turnover.json | `quiz[3].widget.options[0].text` | 8 bp | correct | sqrt(4) = 2 |
| l11-turnover.json | `quiz[3].widget.options[1].text` | 16 bp | correct | sqrt(4) = 2 |
| l11-turnover.json | `quiz[3].widget.options[1].why` | That is linear in size. Impact grows with the square root. | correct | sqrt(4) = 2 |
| l11-turnover.json | `quiz[3].widget.options[2].text` | 4 bp | correct | sqrt(4) = 2 |
| l11-turnover.json | `quiz[3].widget.options[2].why` | Bigger orders move the price more. | correct | sqrt(4) = 2 |
| l11-turnover.json | `quiz[3].widget.options[3].text` | 2 bp | correct | sqrt(4) = 2 |
| l11-turnover.json | `quiz[3].widget.options[3].why` | Impact rises with size, not falls. | correct | sqrt(4) = 2 |
| l11-turnover.json | `quiz[3].feedback.correct` | $4 \times \sqrt{4} = 8$ bp. | correct | sqrt(4) = 2 |
| l11-turnover.json | `quiz[3].feedback.generic` | Not quite right. Four times the size, square root. | correct | sqrt(4) = 2 |
| l11-turnover.json | `quiz[3].explain.text` | Order sizes scale by 4, so $\sqrt{Q/V}$ scales by 2: 8 bp per unit traded. | correct | sqrt(4) = 2 |
| l12-benchmark.json | `objectives[0]` | Compare a strategy with buy and hold on the same data. | correct | Bacon, Practical Portfolio Performance Measurement ch. 3 to 6; Jensen (1968) alpha; Grinold and Kahn ch. 5 (information ratio) |
| l12-benchmark.json | `objectives[1]` | Report beta, alpha and hit rate beside the Sharpe ratio. | correct | Bacon, Practical Portfolio Performance Measurement ch. 3 to 6; Jensen (1968) alpha; Grinold and Kahn ch. 5 (information ratio) |
| l12-benchmark.json | `screens[0].prose` | Rule A turned £1m into £1.16m over five years, net of costs. Over the same five years, ... | correct | script check l12.s0.bh; A at £1.16m |
| l12-benchmark.json | `screens[0].question` | Which reading is fair? | correct | script check l12.s0.bh; A at £1.16m |
| l12-benchmark.json | `screens[0].widget.options[0].text` | A beat the simplest alternative, but a Sharpe of 0.27 is still a weak result. | correct | script check l12.s0.bh; A at £1.16m |
| l12-benchmark.json | `screens[0].widget.options[1].text` | A is a strong strategy: it beat the market by 21 points. | correct | script check l12.s0.bh; A at £1.16m |
| l12-benchmark.json | `screens[0].widget.options[1].why` | Beating a share that lost money is a low bar. A's own Sharpe is 0.27, with a 23% drawdown. | correct | script check l12.s0.bh; A at £1.16m |
| l12-benchmark.json | `screens[0].widget.options[2].text` | The comparison is unfair: buy and hold trades far less. | correct | script check l12.s0.bh; A at £1.16m |
| l12-benchmark.json | `screens[0].widget.options[2].why` | Trading less is part of what we are testing. Same money, same data, same costs: that is... | correct | script check l12.s0.bh; A at £1.16m |
| l12-benchmark.json | `screens[0].widget.options[3].text` | A lost to buy and hold. | correct | script check l12.s0.bh; A at £1.16m |
| l12-benchmark.json | `screens[0].widget.options[3].why` | Read the end of the lines: A ends at £1.16m, buy and hold at £947k. | correct | script check l12.s0.bh; A at £1.16m |
| l12-benchmark.json | `screens[0].hints[0].text` | Two questions: did A beat the alternative, and was A good on its own? | correct | script check l12.s0.bh; A at £1.16m |
| l12-benchmark.json | `screens[0].hints[1].text` | Compare the two line ends. | correct | script check l12.s0.bh; A at £1.16m |
| l12-benchmark.json | `screens[0].hints[2].text` | A wins the comparison, yet its own Sharpe is only 0.27. | correct | script check l12.s0.bh; A at £1.16m |
| l12-benchmark.json | `screens[0].feedback.correct` | A beat buy and hold, and is still poor. | correct | script check l12.s0.bh; A at £1.16m |
| l12-benchmark.json | `screens[0].feedback.generic` | Not quite right. Judge A against the alternative and on its own numbers. | correct | script check l12.s0.bh; A at £1.16m |
| l12-benchmark.json | `screens[0].explain.text` | That comparison is the **benchmark**: the result of the simplest thing with the same mo... | correct | script check l12.s0.bh; A at £1.16m |
| l12-benchmark.json | `screens[1].prose` | A long-or-flat version of rule A: long after an up day, flat after a down day. Each dot... | correct | script check l12.s1, l12.s1.origin |
| l12-benchmark.json | `screens[1].question` | What slope fits the cloud best? Give 2 decimal places. | correct | script check l12.s1, l12.s1.origin |
| l12-benchmark.json | `screens[1].widget.answer` | 0.4847 | correct | script check l12.s1, l12.s1.origin |
| l12-benchmark.json | `screens[1].widget.accept` | 0.48, within 0.06 | correct | script check l12.s1, l12.s1.origin |
| l12-benchmark.json | `screens[1].widget.wrong[0].value` | 1 | correct | script check l12.s1, l12.s1.origin |
| l12-benchmark.json | `screens[1].widget.wrong[1].value` | 0 | correct | script check l12.s1, l12.s1.origin |
| l12-benchmark.json | `screens[1].hints[0].text` | Watch the SSE as you move the slope. | correct | script check l12.s1, l12.s1.origin |
| l12-benchmark.json | `screens[1].hints[1].text` | Flat days sit on the axis; long days scatter around the diagonal, off it on the days th... | correct | script check l12.s1, l12.s1.origin |
| l12-benchmark.json | `screens[1].hints[2].text` | Somewhere near a half. | correct | script check l12.s1, l12.s1.origin |
| l12-benchmark.json | `screens[1].feedback.correct` | About 0.48: the rule's **beta**. | correct | script check l12.s1, l12.s1.origin |
| l12-benchmark.json | `screens[1].feedback.generic` | Not quite right. Move the slope until the SSE stops falling. | correct | script check l12.s1, l12.s1.origin |
| l12-benchmark.json | `screens[1].feedback.byKey.one` | A slope of 1 fits only the days it is long. The flat days pull the fit down. | correct | script check l12.s1, l12.s1.origin |
| l12-benchmark.json | `screens[1].feedback.byKey.zero` | A flat line fits only the flat days. | correct | script check l12.s1, l12.s1.origin |
| l12-benchmark.json | `screens[1].explain.text` | The least-squares slope is 0.48. That slope of the strategy's returns on the benchmark'... | correct | script check l12.s1, l12.s1.origin |
| l12-benchmark.json | `screens[2].prose` | Now a rule that holds the share every day. Its daily returns are buy and hold's. The in... | correct | points on y = x: slope 1, intercept 0 |
| l12-benchmark.json | `screens[2].question` | What are this rule's beta and alpha? | correct | points on y = x: slope 1, intercept 0 |
| l12-benchmark.json | `screens[2].widget.options[0].text` | Beta 1, alpha 0 | correct | points on y = x: slope 1, intercept 0 |
| l12-benchmark.json | `screens[2].widget.options[1].text` | Beta 0, alpha 1 | correct | points on y = x: slope 1, intercept 0 |
| l12-benchmark.json | `screens[2].widget.options[1].why` | You swapped them. The dots sit on the line $y = x$: slope 1, intercept 0. | correct | points on y = x: slope 1, intercept 0 |
| l12-benchmark.json | `screens[2].widget.options[2].text` | Beta 1, alpha equal to its return | correct | points on y = x: slope 1, intercept 0 |
| l12-benchmark.json | `screens[2].widget.options[2].why` | Its whole return is the market's, carried by beta. Nothing is left for alpha. | correct | points on y = x: slope 1, intercept 0 |
| l12-benchmark.json | `screens[2].widget.options[3].text` | Beta 0.5, alpha 0 | correct | points on y = x: slope 1, intercept 0 |
| l12-benchmark.json | `screens[2].widget.options[3].why` | That was the long-or-flat rule. This one is always long. | correct | points on y = x: slope 1, intercept 0 |
| l12-benchmark.json | `screens[2].hints[0].text` | Where do the dots lie? | correct | points on y = x: slope 1, intercept 0 |
| l12-benchmark.json | `screens[2].hints[1].text` | The line through them is $y = x$. | correct | points on y = x: slope 1, intercept 0 |
| l12-benchmark.json | `screens[2].hints[2].text` | Slope 1, intercept 0. | correct | points on y = x: slope 1, intercept 0 |
| l12-benchmark.json | `screens[2].feedback.correct` | All market, no alpha. | correct | points on y = x: slope 1, intercept 0 |
| l12-benchmark.json | `screens[2].feedback.generic` | Not quite right. Read the slope and the intercept of $y = x$. | correct | points on y = x: slope 1, intercept 0 |
| l12-benchmark.json | `screens[2].explain.text` | A rule that only holds the share has beta 1 and alpha 0: its "skill" is the market. Any... | correct | points on y = x: slope 1, intercept 0 |
| l12-benchmark.json | `screens[3].prose` | Rule A itself goes long or short, so it is not a bet on the market. Over five years its... | correct | script check l12.s3.inputs, l12.s3, l12.s3.ir |
| l12-benchmark.json | `screens[3].question` | What is rule A's annual alpha, in %? Give 1 decimal place. | correct | script check l12.s3.inputs, l12.s3, l12.s3.ir |
| l12-benchmark.json | `screens[3].widget.answer` | 0.0417 | correct | script check l12.s3.inputs, l12.s3, l12.s3.ir |
| l12-benchmark.json | `screens[3].widget.accept` | 4.2% ($(0.0166 - 0.0138 \times 0.0035) \times 252$) | correct | script check l12.s3.inputs, l12.s3, l12.s3.ir |
| l12-benchmark.json | `screens[3].widget.wrong[0].value` | 0.000165 | correct | script check l12.s3.inputs, l12.s3, l12.s3.ir |
| l12-benchmark.json | `screens[3].widget.wrong[1].value` | 0.033 | correct | script check l12.s3.inputs, l12.s3, l12.s3.ir |
| l12-benchmark.json | `screens[3].hints[0].text` | Alpha per day is the mean minus beta times the benchmark's mean. | correct | script check l12.s3.inputs, l12.s3, l12.s3.ir |
| l12-benchmark.json | `screens[3].hints[1].text` | The fit line is nearly flat. | correct | script check l12.s3.inputs, l12.s3, l12.s3.ir |
| l12-benchmark.json | `screens[3].hints[2].text` | $(0.0166 - 0.00005) \times 252$. | correct | script check l12.s3.inputs, l12.s3, l12.s3.ir |
| l12-benchmark.json | `screens[3].feedback.correct` | About 4.2% a year, almost all of A's return. | correct | script check l12.s3.inputs, l12.s3, l12.s3.ir |
| l12-benchmark.json | `screens[3].feedback.generic` | Not quite right. Take beta times the benchmark's mean off A's mean, then multiply by 252. | correct | script check l12.s3.inputs, l12.s3, l12.s3.ir |
| l12-benchmark.json | `screens[3].feedback.byKey.daily` | That is alpha per day. Multiply by 252. | correct | script check l12.s3.inputs, l12.s3, l12.s3.ir |
| l12-benchmark.json | `screens[3].feedback.byKey.excess` | That is the plain excess return. Alpha removes only beta times the benchmark. | correct | script check l12.s3.inputs, l12.s3, l12.s3.ir |
| l12-benchmark.json | `screens[3].explain.text` | With beta 0.01, almost none of A's return is market: alpha is 4.2% a year. A flat fit l... | correct | script check l12.s3.inputs, l12.s3, l12.s3.ir |
| l12-benchmark.json | `screens[4].prose` | The **hit rate** is the share of days with a position on which the strategy made money.... | correct | script check l12.s4 |
| l12-benchmark.json | `screens[4].question` | What is the hit rate over these eight days? Give 3 decimal places. | correct | script check l12.s4 |
| l12-benchmark.json | `screens[4].widget.answer` | 0.5 | correct | script check l12.s4 |
| l12-benchmark.json | `screens[4].widget.accept` | 0.5: 3 hits on 6 active days | correct | script check l12.s4 |
| l12-benchmark.json | `screens[4].widget.wrong[0].value` | 0.375 | correct | script check l12.s4 |
| l12-benchmark.json | `screens[4].widget.wrong[1].value` | 0.625 | correct | script check l12.s4 |
| l12-benchmark.json | `screens[4].hints[0].text` | Which days have a position? | correct | script check l12.s4 |
| l12-benchmark.json | `screens[4].hints[1].text` | Days 3 and 6 are flat. | correct | script check l12.s4 |
| l12-benchmark.json | `screens[4].hints[2].text` | Positive strategy returns on active days: 1, 4, 7. That is 3 of 6. | correct | script check l12.s4 |
| l12-benchmark.json | `screens[4].feedback.correct` | 3 hits on 6 active days. | correct | script check l12.s4 |
| l12-benchmark.json | `screens[4].feedback.generic` | Not quite right. Count positive strategy returns among the six days with a position. | correct | script check l12.s4 |
| l12-benchmark.json | `screens[4].feedback.byKey.all` | You divided by all 8 days. Flat days are left out. | correct | script check l12.s4 |
| l12-benchmark.json | `screens[4].feedback.byKey.bench` | You counted buy and hold's up days. Use the strategy's column. | correct | script check l12.s4 |
| l12-benchmark.json | `screens[4].explain.text` | Days 1, 4 and 7 made money; days 2, 5 and 8 lost. That is 0.5 on six active days. A sho... | correct | script check l12.s4 |
| l12-benchmark.json | `screens[5].prose` | A pitch shows a long-only rule with a Sharpe ratio of 1.1 over a bull market, and calls... | correct | beta 0.95, alpha -0.5%: the index minus a little |
| l12-benchmark.json | `screens[5].question` | What does the Sharpe of 1.1 show? | correct | beta 0.95, alpha -0.5%: the index minus a little |
| l12-benchmark.json | `screens[5].widget.options[0].text` | The market's return, carried by a beta of 0.95; the rule added nothing. | correct | beta 0.95, alpha -0.5%: the index minus a little |
| l12-benchmark.json | `screens[5].widget.options[1].text` | Skill: any Sharpe above 1 is good. | correct | beta 0.95, alpha -0.5%: the index minus a little |
| l12-benchmark.json | `screens[5].widget.options[1].why` | A Sharpe above 1 is what holding the index gave. The rule's alpha is negative. | correct | beta 0.95, alpha -0.5%: the index minus a little |
| l12-benchmark.json | `screens[5].widget.options[2].text` | Almost the index's skill, so a good rule. | correct | beta 0.95, alpha -0.5%: the index minus a little |
| l12-benchmark.json | `screens[5].widget.options[2].why` | The index has no skill to match. It is the thing a rule must beat. | correct | beta 0.95, alpha -0.5%: the index minus a little |
| l12-benchmark.json | `screens[5].widget.options[3].text` | Half skill, half market. | correct | beta 0.95, alpha -0.5%: the index minus a little |
| l12-benchmark.json | `screens[5].widget.options[3].why` | Alpha is −0.5%: none of it is skill. | correct | beta 0.95, alpha -0.5%: the index minus a little |
| l12-benchmark.json | `screens[5].hints[0].text` | What would holding the index have given? | correct | beta 0.95, alpha -0.5%: the index minus a little |
| l12-benchmark.json | `screens[5].hints[1].text` | Compare the Sharpe row. | correct | beta 0.95, alpha -0.5%: the index minus a little |
| l12-benchmark.json | `screens[5].hints[2].text` | Beta near 1 and alpha below 0: the market, minus a little. | correct | beta 0.95, alpha -0.5%: the index minus a little |
| l12-benchmark.json | `screens[5].feedback.correct` | Beta explains the Sharpe. | correct | beta 0.95, alpha -0.5%: the index minus a little |
| l12-benchmark.json | `screens[5].feedback.generic` | Not quite right. Look at beta and alpha before the Sharpe. | correct | beta 0.95, alpha -0.5%: the index minus a little |
| l12-benchmark.json | `screens[5].feedback.byKey.skill` | That is the trap: a high Sharpe that the benchmark explains. | correct | beta 0.95, alpha -0.5%: the index minus a little |
| l12-benchmark.json | `screens[5].explain.text` | With beta 0.95 the rule is the index, minus 0.5% a year. Its Sharpe comes from the bull... | imprecise | FINDING 6: a net strategy against a gross benchmark understates the strategy; the flattering trap is gross strategy against net benchmark (quiz[3]) |
| l12-benchmark.json | `screens[6].prose` | Edge case: a rule that is flat every day. Its returns are all 0. The benchmark moves as... | correct | cov with a constant is 0; 0/0 hit rate is undefined |
| l12-benchmark.json | `screens[6].question` | What should `metrics` report for its beta and hit rate? | correct | cov with a constant is 0; 0/0 hit rate is undefined |
| l12-benchmark.json | `screens[6].widget.options[0].text` | Beta 0, hit rate `nan` | correct | cov with a constant is 0; 0/0 hit rate is undefined |
| l12-benchmark.json | `screens[6].widget.options[1].text` | Beta 0, hit rate 0 | correct | cov with a constant is 0; 0/0 hit rate is undefined |
| l12-benchmark.json | `screens[6].widget.options[1].why` | 0 says every trade lost. There were no trades to win or lose. | correct | cov with a constant is 0; 0/0 hit rate is undefined |
| l12-benchmark.json | `screens[6].widget.options[2].text` | Beta `nan`, hit rate 0.5 | correct | cov with a constant is 0; 0/0 hit rate is undefined |
| l12-benchmark.json | `screens[6].widget.options[2].why` | The benchmark varies, so the slope is defined: 0. A hit rate of 0.5 invents trades. | correct | cov with a constant is 0; 0/0 hit rate is undefined |
| l12-benchmark.json | `screens[6].widget.options[3].text` | Raise an error | correct | cov with a constant is 0; 0/0 hit rate is undefined |
| l12-benchmark.json | `screens[6].widget.options[3].why` | A flat rule is a normal result of a parameter sweep. Report it. | correct | cov with a constant is 0; 0/0 hit rate is undefined |
| l12-benchmark.json | `screens[6].hints[0].text` | The dots all sit on the flat axis. | correct | cov with a constant is 0; 0/0 hit rate is undefined |
| l12-benchmark.json | `screens[6].hints[1].text` | The fitted slope is 0. | correct | cov with a constant is 0; 0/0 hit rate is undefined |
| l12-benchmark.json | `screens[6].hints[2].text` | No active days means no hit rate. | correct | cov with a constant is 0; 0/0 hit rate is undefined |
| l12-benchmark.json | `screens[6].feedback.correct` | Beta 0; the hit rate is undefined, so `nan`. | correct | cov with a constant is 0; 0/0 hit rate is undefined |
| l12-benchmark.json | `screens[6].feedback.generic` | Not quite right. Ask which of the two can be computed. | correct | cov with a constant is 0; 0/0 hit rate is undefined |
| l12-benchmark.json | `screens[6].explain.text` | The covariance with the benchmark is 0, so beta is 0. The hit rate divides by the numbe... | correct | cov with a constant is 0; 0/0 hit rate is undefined |
| l12-benchmark.json | `screens[7].prose` | What you fitted, as formulas. Regress the strategy's daily returns on the benchmark's: ... | correct | script check l12.s7; risk-free 0 from l9 |
| l12-benchmark.json | `screens[7].question` | A rule's daily mean is 0.04%, the benchmark's is 0.03% and beta is 0.5. What is its ann... | correct | script check l12.s7; risk-free 0 from l9 |
| l12-benchmark.json | `screens[7].widget.options[0].text` | 6.3% | correct | script check l12.s7; risk-free 0 from l9 |
| l12-benchmark.json | `screens[7].widget.options[1].text` | 2.5% | correct | script check l12.s7; risk-free 0 from l9 |
| l12-benchmark.json | `screens[7].widget.options[1].why` | You took the whole benchmark mean off: $0.04 - 0.03$. Take off only beta times it. | correct | script check l12.s7; risk-free 0 from l9 |
| l12-benchmark.json | `screens[7].widget.options[2].text` | 0.025% | correct | script check l12.s7; risk-free 0 from l9 |
| l12-benchmark.json | `screens[7].widget.options[2].why` | That is alpha per day. Multiply by 252. | correct | script check l12.s7; risk-free 0 from l9 |
| l12-benchmark.json | `screens[7].widget.options[3].text` | 10.1% | correct | script check l12.s7; risk-free 0 from l9 |
| l12-benchmark.json | `screens[7].widget.options[3].why` | That is the whole return, $0.04 \times 252$, with nothing removed. | correct | script check l12.s7; risk-free 0 from l9 |
| l12-benchmark.json | `screens[7].feedback.correct` | $(0.04 - 0.5 \times 0.03) \times 252 = 6.3\%$. | correct | script check l12.s7; risk-free 0 from l9 |
| l12-benchmark.json | `screens[7].feedback.generic` | Not quite right. Daily mean minus beta times the benchmark's, times 252. | correct | script check l12.s7; risk-free 0 from l9 |
| l12-benchmark.json | `screens[7].explain.text` | $0.04 - 0.015 = 0.025\%$ a day of return the market does not explain, so $0.025 \times ... | correct | script check l12.s7; risk-free 0 from l9 |
| l12-benchmark.json | `screens[8].prose` | `buy_and_hold(bars, cash0)` buys as many whole shares as `cash0` buys at the first open... | correct | page grader exit 0; 200 shares at £50 cost £3 |
| l12-benchmark.json | `screens[8].question` | Complete `buy_and_hold(bars, cash0)` and `beta_alpha(strat_returns, bench_returns, peri... | correct | page grader exit 0; 200 shares at £50 cost £3 |
| l12-benchmark.json | `screens[8].widget.solution` | model solution passes every hidden test; the starter fails | correct | page grader exit 0; 200 shares at £50 cost £3 |
| l12-benchmark.json | `screens[8].widget.how` | Check runs 8 hidden tests: two use hand frames: `hand` has opens £50, £51, £49 and clos... | correct | page grader exit 0; 200 shares at £50 cost £3 |
| l12-benchmark.json | `screens[8].hints[0].text` | `int(cash0 // o0)` shares. | correct | page grader exit 0; 200 shares at £50 cost £3 |
| l12-benchmark.json | `screens[8].hints[1].text` | `trade_cost(shares, o0)` is the one entry cost. | correct | page grader exit 0; 200 shares at £50 cost £3 |
| l12-benchmark.json | `screens[8].hints[2].text` | Beta: `d["s"].cov(d["b"]) / d["b"].var()`; alpha: `(d["s"].mean() - beta * d["b"].mean(... | correct | page grader exit 0; 200 shares at £50 cost £3 |
| l12-benchmark.json | `screens[8].feedback.correct` | Buy and hold ends at £947,384.39; rule A's beta is 0.0138. | correct | page grader exit 0; 200 shares at £50 cost £3 |
| l12-benchmark.json | `screens[8].feedback.generic` | Not quite right. Check the entry cost and the rounding of the pair. | correct | page grader exit 0; 200 shares at £50 cost £3 |
| l12-benchmark.json | `screens[8].explain.text` | 200 shares at £50 cost £10,000 plus £3 (£1 commission, £2 spread), so cash is −£3. The ... | correct | page grader exit 0; 200 shares at £50 cost £3 |
| l12-benchmark.json | `screens[9].prose` | One dict for the tear sheet. `positions[t]` is the exposure held over day `t`; the thre... | correct | page grader exit 0; script check l12.s9.ex |
| l12-benchmark.json | `screens[9].question` | Complete `metrics(equity, positions, bench_equity)`. | correct | page grader exit 0; script check l12.s9.ex |
| l12-benchmark.json | `screens[9].widget.solution` | model solution passes every hidden test; the starter fails | correct | page grader exit 0; script check l12.s9.ex |
| l12-benchmark.json | `screens[9].widget.how` | Check runs 6 hidden tests: the key set, two hand cases, a rule that never trades (hit r... | correct | page grader exit 0; script check l12.s9.ex |
| l12-benchmark.json | `screens[9].hints[0].text` | `active = r[pos.iloc[1:] != 0]`. | correct | page grader exit 0; script check l12.s9.ex |
| l12-benchmark.json | `screens[9].hints[1].text` | `hit = float((active > 0).mean())` if there are active days. | correct | page grader exit 0; script check l12.s9.ex |
| l12-benchmark.json | `screens[9].hints[2].text` | Each value is a call to an earlier function, rounded to 4 places. | correct | page grader exit 0; script check l12.s9.ex |
| l12-benchmark.json | `screens[9].feedback.correct` | The course's metric set in one call. | correct | page grader exit 0; script check l12.s9.ex |
| l12-benchmark.json | `screens[9].feedback.generic` | Not quite right. Find the first key that differs and check its function. | correct | page grader exit 0; script check l12.s9.ex |
| l12-benchmark.json | `screens[9].explain.text` | On the full data rule A gives Sharpe 0.2692, maximum drawdown −0.2311, turnover 1.0351 ... | correct | page grader exit 0; script check l12.s9.ex |
| l12-benchmark.json | `screens[10].prose` | The tear sheet's picture: `plot_tearsheet(equity, bench)` returns a figure with two axe... | correct | page grader exit 0 |
| l12-benchmark.json | `screens[10].question` | Complete `plot_tearsheet(equity, bench)`. | correct | page grader exit 0 |
| l12-benchmark.json | `screens[10].widget.solution` | model solution passes every hidden test; the starter fails | correct | page grader exit 0 |
| l12-benchmark.json | `screens[10].widget.how` | Check runs 7 hidden tests on the figure your function returns: the number of axes and l... | correct | page grader exit 0 |
| l12-benchmark.json | `screens[10].hints[0].text` | Two `plot` calls on `top`, one on `bottom`. | correct | page grader exit 0 |
| l12-benchmark.json | `screens[10].hints[1].text` | `bottom.plot(list(drawdown(equity)))`. | correct | page grader exit 0 |
| l12-benchmark.json | `screens[10].hints[2].text` | Add `label=` to each top line and `set_title` on both axes. | correct | page grader exit 0 |
| l12-benchmark.json | `screens[10].feedback.correct` | Equity against the benchmark above, drawdown below. | correct | page grader exit 0 |
| l12-benchmark.json | `screens[10].feedback.generic` | Not quite right. Read which test failed: the count, a title or the values. | correct | page grader exit 0 |
| l12-benchmark.json | `screens[10].explain.text` | A reviewer reads this figure before any number: does the strategy beat the benchmark, a... | correct | page grader exit 0 |
| l12-benchmark.json | `screens[11].prose` | The first table of a strategy pitch: rule A against buy and hold on `make_bars()`, from... | correct | script check l12.s11.table, l12.s11.gross |
| l12-benchmark.json | `screens[11].question` | Which first line of the results note is honest? | correct | script check l12.s11.table, l12.s11.gross |
| l12-benchmark.json | `screens[11].widget.options[0].text` | Net Sharpe 0.27 (buy and hold 0.05), drawdown −23%, beta 0.01: weak. | correct | script check l12.s11.table, l12.s11.gross |
| l12-benchmark.json | `screens[11].widget.options[1].text` | Beat buy and hold by 4 points a year over the five years. | correct | script check l12.s11.table, l12.s11.gross |
| l12-benchmark.json | `screens[11].widget.options[1].why` | True, but it leaves out risk and drawdown. A reviewer reads that as hiding them. | correct | script check l12.s11.table, l12.s11.gross |
| l12-benchmark.json | `screens[11].widget.options[2].text` | Right on half of all days, the same hit rate as buy and hold. | correct | script check l12.s11.table, l12.s11.gross |
| l12-benchmark.json | `screens[11].widget.options[2].why` | A hit rate of 0.50 says nothing about how big the wins and losses are. | correct | script check l12.s11.table, l12.s11.gross |
| l12-benchmark.json | `screens[11].widget.options[3].text` | Gross Sharpe 0.66 over five years of daily data. | correct | script check l12.s11.table, l12.s11.gross |
| l12-benchmark.json | `screens[11].widget.options[3].why` | That is before costs. The table is net, and the note must lead with net. It reads 0.66,... | correct | script check l12.s11.table, l12.s11.gross |
| l12-benchmark.json | `screens[11].hints[0].text` | What does a reviewer check first? | correct | script check l12.s11.table, l12.s11.gross |
| l12-benchmark.json | `screens[11].hints[1].text` | Net Sharpe, drawdown and beta are on the table. | correct | script check l12.s11.table, l12.s11.gross |
| l12-benchmark.json | `screens[11].hints[2].text` | Net of costs, against the benchmark, with drawdown. | correct | script check l12.s11.table, l12.s11.gross |
| l12-benchmark.json | `screens[11].feedback.correct` | Net, against the benchmark, with drawdown and beta. | correct | script check l12.s11.table, l12.s11.gross |
| l12-benchmark.json | `screens[11].feedback.generic` | Not quite right. Lead with the net risk-adjusted result and its context. | correct | script check l12.s11.table, l12.s11.gross |
| l12-benchmark.json | `screens[11].explain.text` | A reviewer looks first at the net Sharpe beside the benchmark's, then the drawdown, the... | correct | script check l12.s11.table, l12.s11.gross |
| l12-benchmark.json | `summary.ideas[0]` | The benchmark is the simplest thing done with the same money, data and costs: here, buy... | correct | restates s0 to s7 |
| l12-benchmark.json | `summary.ideas[1]` | Beta is the slope of the strategy's daily returns on the benchmark's; alpha is the annu... | correct | restates s0 to s7 |
| l12-benchmark.json | `summary.ideas[2]` | A tear sheet leads with net Sharpe against the benchmark's, maximum drawdown and beta. | correct | restates s0 to s7 |
| l12-benchmark.json | `summary.formula.name` | Beta and alpha | correct | restates s0 to s7 |
| l12-benchmark.json | `summary.formula.tex` | \beta = \frac{\text{Cov}(r, b)}{Var(b)}, \qquad \alpha = 252\,(\bar r - \beta\,\bar b) | correct | restates s0 to s7 |
| l12-benchmark.json | `summary.formula.note` | Hit rate counts only days with a position; with none it is undefined. | correct | restates s0 to s7 |
| l12-benchmark.json | `summary.trap` | A high Sharpe whose beta explains it is the market's return, not the strategy's skill. | correct | restates s0 to s7 |
| l12-benchmark.json | `quiz[0].prose` | A strategy holds the share half the days and is flat the rest, choosing days at random. | correct | Monte Carlo script check l12.q0.mc |
| l12-benchmark.json | `quiz[0].question` | About what is its beta? | correct | Monte Carlo script check l12.q0.mc |
| l12-benchmark.json | `quiz[0].widget.options[0].text` | 0.5 | correct | Monte Carlo script check l12.q0.mc |
| l12-benchmark.json | `quiz[0].widget.options[1].text` | 1 | correct | Monte Carlo script check l12.q0.mc |
| l12-benchmark.json | `quiz[0].widget.options[1].why` | On flat days its return is 0 whatever the market does. That halves the slope. | correct | Monte Carlo script check l12.q0.mc |
| l12-benchmark.json | `quiz[0].widget.options[2].text` | 0 | correct | Monte Carlo script check l12.q0.mc |
| l12-benchmark.json | `quiz[0].widget.options[2].why` | On half the days it moves one for one with the market. | correct | Monte Carlo script check l12.q0.mc |
| l12-benchmark.json | `quiz[0].widget.options[3].text` | 2 | correct | Monte Carlo script check l12.q0.mc |
| l12-benchmark.json | `quiz[0].widget.options[3].why` | Beta above 1 needs leverage. | correct | Monte Carlo script check l12.q0.mc |
| l12-benchmark.json | `quiz[0].feedback.correct` | Average exposure 0.5, so beta about 0.5. | correct | Monte Carlo script check l12.q0.mc |
| l12-benchmark.json | `quiz[0].feedback.generic` | Not quite right. Average the exposure over the days. | correct | Monte Carlo script check l12.q0.mc |
| l12-benchmark.json | `quiz[0].explain.text` | Beta is the average exposure to the market when the choice of days is unrelated to retu... | correct | Monte Carlo script check l12.q0.mc |
| l12-benchmark.json | `quiz[1].prose` | Daily means: strategy 0.05%, benchmark 0.04%. Beta is 1.2. | correct | script check l12.q1 |
| l12-benchmark.json | `quiz[1].question` | What is the annual alpha? | correct | script check l12.q1 |
| l12-benchmark.json | `quiz[1].widget.answer` | 0.00504 | correct | script check l12.q1 |
| l12-benchmark.json | `quiz[1].widget.accept` | 0.504% a year: $(0.05 - 1.2 \times 0.04) \times 252$ | correct | script check l12.q1 |
| l12-benchmark.json | `quiz[1].widget.wrong[0].value` | 0.0252 | correct | script check l12.q1 |
| l12-benchmark.json | `quiz[1].feedback.correct` | About 0.5% a year: most of the return is beta. | correct | script check l12.q1 |
| l12-benchmark.json | `quiz[1].feedback.generic` | Not quite right. Mean minus beta times the benchmark's mean, times 252. | correct | script check l12.q1 |
| l12-benchmark.json | `quiz[1].feedback.byKey.excess` | That subtracts the benchmark once. Beta is 1.2, so subtract 1.2 times it. | correct | script check l12.q1 |
| l12-benchmark.json | `quiz[1].explain.text` | $0.05 - 1.2 \times 0.04 = 0.002\%$ a day, times 252 is 0.504% a year. Most of the retur... | correct | script check l12.q1 |
| l12-benchmark.json | `quiz[2].prose` | A strategy is active on 200 days and makes money on 110 of them. It is flat on 52 more ... | correct | 110/200 |
| l12-benchmark.json | `quiz[2].question` | What is its hit rate? | correct | 110/200 |
| l12-benchmark.json | `quiz[2].widget.options[0].text` | 0.55 | correct | 110/200 |
| l12-benchmark.json | `quiz[2].widget.options[1].text` | 0.44 | correct | 110/200 |
| l12-benchmark.json | `quiz[2].widget.options[1].why` | You divided by all 252 days. Flat days are left out. | correct | 110/200 |
| l12-benchmark.json | `quiz[2].widget.options[2].text` | 0.64 | correct | 110/200 |
| l12-benchmark.json | `quiz[2].widget.options[2].why` | You counted the flat days as hits: 162 of 252. | correct | 110/200 |
| l12-benchmark.json | `quiz[2].widget.options[3].text` | 1.22 | correct | 110/200 |
| l12-benchmark.json | `quiz[2].widget.options[3].why` | You divided hits by misses: 110 over 90. Use hits over active days: 110 over 200. | correct | 110/200 |
| l12-benchmark.json | `quiz[2].feedback.correct` | 110 of 200 active days. | correct | 110/200 |
| l12-benchmark.json | `quiz[2].feedback.generic` | Not quite right. Hits over active days. | correct | 110/200 |
| l12-benchmark.json | `quiz[2].explain.text` | $110/200 = 0.55$. The 52 flat days are neither hits nor misses. | correct | 110/200 |
| l12-benchmark.json | `quiz[3].prose` | A report compares a strategy's gross equity curve with buy and hold net of its entry cost. | correct | restates s5 and s8 |
| l12-benchmark.json | `quiz[3].question` | What is wrong? | correct | restates s5 and s8 |
| l12-benchmark.json | `quiz[3].widget.options[0].text` | The strategy pays no costs in the comparison while the benchmark does, which flatters t... | correct | restates s5 and s8 |
| l12-benchmark.json | `quiz[3].widget.options[1].text` | Nothing: the benchmark should always pay costs. | correct | restates s5 and s8 |
| l12-benchmark.json | `quiz[3].widget.options[1].why` | It should, and so should the strategy. Compare both net. | correct | restates s5 and s8 |
| l12-benchmark.json | `quiz[3].widget.options[2].text` | Buy and hold should be gross too, so it is fair the other way. | correct | restates s5 and s8 |
| l12-benchmark.json | `quiz[3].widget.options[2].why` | Both gross hides the strategy's much larger cost bill. | correct | restates s5 and s8 |
| l12-benchmark.json | `quiz[3].widget.options[3].text` | Benchmarks never trade. | correct | restates s5 and s8 |
| l12-benchmark.json | `quiz[3].widget.options[3].why` | Buy and hold trades once, at the entry. | correct | restates s5 and s8 |
| l12-benchmark.json | `quiz[3].feedback.correct` | Net against net. | correct | restates s5 and s8 |
| l12-benchmark.json | `quiz[3].feedback.generic` | Not quite right. Who pays costs in this comparison? | correct | restates s5 and s8 |
| l12-benchmark.json | `quiz[3].explain.text` | The strategy trades every day and the benchmark once. Leaving the strategy's costs out ... | correct | restates s5 and s8 |
| review-3.json | `items[0].prose` | A fund's monthly returns have mean 1.2% and sd 4%. | correct | script check rev3.monthly |
| review-3.json | `items[0].question` | What is its annualised Sharpe ratio? Give 2 decimal places. | correct | script check rev3.monthly |
| review-3.json | `items[0].widget.answer` | 1.0392 | correct | script check rev3.monthly |
| review-3.json | `items[0].widget.accept` | 1.04 ($0.3 \times \sqrt{12}$) | correct | script check rev3.monthly |
| review-3.json | `items[0].widget.wrong[0].value` | 3.6 | correct | script check rev3.monthly |
| review-3.json | `items[0].widget.wrong[1].value` | 4.76 | correct | script check rev3.monthly |
| review-3.json | `items[0].feedback.correct` | 1.04. | correct | script check rev3.monthly |
| review-3.json | `items[0].feedback.generic` | Not quite right. Monthly ratio times $\sqrt{12}$. | correct | script check rev3.monthly |
| review-3.json | `items[0].feedback.byKey.x12` | You multiplied by 12. The sd grows with $\sqrt{12}$, so the ratio does too. | correct | script check rev3.monthly |
| review-3.json | `items[0].feedback.byKey.x252` | You used the daily factor on monthly data. | correct | script check rev3.monthly |
| review-3.json | `items[0].explain.text` | $1.2/4 = 0.3$ a month; twelve months a year gives $0.3 \times 3.46 = 1.04$. | correct | script check rev3.monthly |
| review-3.json | `items[1].prose` | Equity at five month-ends: £100k, £130k, £117k, £140k, £98k. | correct | script check rev3.dd |
| review-3.json | `items[1].question` | What is the maximum drawdown, in %? | correct | script check rev3.dd |
| review-3.json | `items[1].widget.answer` | -0.3 | correct | script check rev3.dd |
| review-3.json | `items[1].widget.accept` | −30% (£140k to £98k) | correct | script check rev3.dd |
| review-3.json | `items[1].widget.wrong[0].value` | -0.1 | correct | script check rev3.dd |
| review-3.json | `items[1].widget.wrong[1].value` | -0.2462 | correct | script check rev3.dd |
| review-3.json | `items[1].widget.wrong[2].value` | 0.3 | correct | script check rev3.dd |
| review-3.json | `items[1].feedback.correct` | −30%, from £140k to £98k. | correct | script check rev3.dd |
| review-3.json | `items[1].feedback.generic` | Not quite right. Measure each fall from the highest value before it. | correct | script check rev3.dd |
| review-3.json | `items[1].feedback.byKey.first` | That is the first fall, from £130k. A deeper one comes later. | correct | script check rev3.dd |
| review-3.json | `items[1].feedback.byKey.range` | You compared the last value with the first high. Use the running peak, £140k. | correct | script check rev3.dd |
| review-3.json | `items[1].feedback.byKey.pos` | Right size; the course writes drawdowns as negative. | correct | script check rev3.dd |
| review-3.json | `items[1].explain.text` | The running peak reaches £140k before the fall to £98k: $98/140 - 1 = -0.30$. The fall ... | correct | script check rev3.dd |
| review-3.json | `items[2].prose` | A rule has a gross Sharpe ratio of 1.2 and volatility of 12% a year. Its turnover is 0.... | correct | script check rev3.drag |
| review-3.json | `items[2].question` | What is its net Sharpe ratio? Give 2 decimal places. | correct | script check rev3.drag |
| review-3.json | `items[2].widget.answer` | 0.675 | correct | script check rev3.drag |
| review-3.json | `items[2].widget.accept` | 0.68: drag $0.5 \times 252 \times 0.0005 = 6.3\%$, and $1.2 - 6.3/12$ | correct | script check rev3.drag |
| review-3.json | `items[2].widget.wrong[0].value` | 0.9375 | correct | script check rev3.drag |
| review-3.json | `items[2].widget.wrong[1].value` | 1.198 | correct | script check rev3.drag |
| review-3.json | `items[2].feedback.correct` | 0.68: costs take 0.53 off the Sharpe. | correct | script check rev3.drag |
| review-3.json | `items[2].feedback.generic` | Not quite right. Yearly drag over yearly volatility is the fall in Sharpe. | correct | script check rev3.drag |
| review-3.json | `items[2].feedback.byKey.flip` | You halved the turnover. 0.5 is already the two-sided figure. | correct | script check rev3.drag |
| review-3.json | `items[2].feedback.byKey.daily` | You took one day's cost off. Drag is a yearly number: multiply by 252. | correct | script check rev3.drag |
| review-3.json | `items[2].explain.text` | The drag is $0.5 \times 252 \times 0.0005 = 6.3\%$ a year. Dividing by the 12% volatili... | correct | script check rev3.drag |
| review-3.json | `items[3].prose` | Regressing a strategy's daily returns on the index's gives intercept 0.012% and slope 0.8. | correct | script check rev3.alpha |
| review-3.json | `items[3].question` | What is its annual alpha, in %? Give 1 decimal place. | correct | script check rev3.alpha |
| review-3.json | `items[3].widget.answer` | 0.03024 | correct | script check rev3.alpha |
| review-3.json | `items[3].widget.accept` | 3.0% ($0.012 \times 252$) | correct | script check rev3.alpha |
| review-3.json | `items[3].widget.wrong[0].value` | 0.00012 | correct | script check rev3.alpha |
| review-3.json | `items[3].widget.wrong[1].value` | 0.0019 | correct | script check rev3.alpha |
| review-3.json | `items[3].feedback.correct` | 3.0% a year. | correct | script check rev3.alpha |
| review-3.json | `items[3].feedback.generic` | Not quite right. Alpha is the intercept, a daily figure: annualise it. | correct | script check rev3.alpha |
| review-3.json | `items[3].feedback.byKey.daily` | That is alpha per day. Multiply by 252. | correct | script check rev3.alpha |
| review-3.json | `items[3].feedback.byKey.root` | You multiplied by $\sqrt{252}$. A mean scales by 252, not by its root. | correct | script check rev3.alpha |
| review-3.json | `items[3].explain.text` | Alpha is the intercept, annualised: $0.012\% \times 252 = 3.0\%$ a year. The slope, bet... | correct | script check rev3.alpha |
| review-3.json | `items[4].prose` | Two strategies have exactly the same daily returns over a year, in a different order. I... | correct | mean, sd and product ignore order; the running peak does not |
| review-3.json | `items[4].question` | Which is true? | correct | mean, sd and product ignore order; the running peak does not |
| review-3.json | `items[4].widget.options[0].text` | Same Sharpe ratio, B has the deeper maximum drawdown. | correct | mean, sd and product ignore order; the running peak does not |
| review-3.json | `items[4].widget.options[1].text` | B has the lower Sharpe ratio, because its losses cluster. | correct | mean, sd and product ignore order; the running peak does not |
| review-3.json | `items[4].widget.options[1].why` | The Sharpe uses only the mean and sd of the returns, which the order does not change. | correct | mean, sd and product ignore order; the running peak does not |
| review-3.json | `items[4].widget.options[2].text` | Same Sharpe and same drawdown, since the returns are the same. | correct | mean, sd and product ignore order; the running peak does not |
| review-3.json | `items[4].widget.options[2].why` | Drawdown depends on the path. A run of losses compounds into one deep fall. | correct | mean, sd and product ignore order; the running peak does not |
| review-3.json | `items[4].widget.options[3].text` | B ends lower, because losses compound. | correct | mean, sd and product ignore order; the running peak does not |
| review-3.json | `items[4].widget.options[3].why` | Multiplication does not care about order: the final value is the same. | correct | mean, sd and product ignore order; the running peak does not |
| review-3.json | `items[4].feedback.correct` | Order changes drawdown, not Sharpe or the final value. | correct | mean, sd and product ignore order; the running peak does not |
| review-3.json | `items[4].feedback.generic` | Not quite right. Which numbers depend on the order of returns? | correct | mean, sd and product ignore order; the running peak does not |
| review-3.json | `items[4].explain.text` | The mean, the sd and the product of $(1 + r)$ ignore order. The running peak does not: ... | correct | mean, sd and product ignore order; the running peak does not |
| review-3.json | `items[5].prose` | A backtest on three years of daily data shows an annualised Sharpe ratio of 0.9. Use Lo... | correct | script check rev3.se; Lo (2002) |
| review-3.json | `items[5].question` | What is the standard error? Give 2 decimal places. | correct | script check rev3.se; Lo (2002) |
| review-3.json | `items[5].widget.answer` | 0.5778 | correct | script check rev3.se; Lo (2002) |
| review-3.json | `items[5].widget.accept` | 0.58 ($\sqrt{(1 + 0.9^2/504)/3}$); 0.9 is only about 1.6 errors from 0 | correct | script check rev3.se; Lo (2002) |
| review-3.json | `items[5].widget.wrong[0].value` | 0.684 | correct | script check rev3.se; Lo (2002) |
| review-3.json | `items[5].widget.wrong[1].value` | 0.0364 | correct | script check rev3.se; Lo (2002) |
| review-3.json | `items[5].feedback.correct` | About 0.58: 0.9 is 1.6 errors from zero. | correct | script check rev3.se; Lo (2002) |
| review-3.json | `items[5].feedback.generic` | Not quite right. With daily data the error is about $1/\sqrt{\text{years}}$. | correct | script check rev3.se; Lo (2002) |
| review-3.json | `items[5].feedback.byKey.yearly` | You treated the data as three yearly returns. They are 756 daily ones. | correct | script check rev3.se; Lo (2002) |
| review-3.json | `items[5].feedback.byKey.days` | That is the per-day error. Annualise it: multiply by $\sqrt{252}$. | correct | script check rev3.se; Lo (2002) |
| review-3.json | `items[5].explain.text` | The daily Sharpe is $0.9/\sqrt{252} = 0.057$, so $SE = \sqrt{(1 + 0.057^2/2)/756} \time... | correct | script check rev3.se; Lo (2002) |
| review-3.json | `items[6].prose` | A strategy turns £1m into £1.5m over four years of daily data (1,008 returns). Its maxi... | correct | script check rev3.calmar |
| review-3.json | `items[6].question` | What is its Calmar ratio? Give 2 decimal places. | correct | script check rev3.calmar |
| review-3.json | `items[6].widget.answer` | 0.4267 | correct | script check rev3.calmar |
| review-3.json | `items[6].widget.accept` | 0.43 (CAGR $1.5^{1/4} - 1 = 10.7\%$, over 0.25) | correct | script check rev3.calmar |
| review-3.json | `items[6].widget.wrong[0].value` | 0.5 | correct | script check rev3.calmar |
| review-3.json | `items[6].widget.wrong[1].value` | 2.0 | correct | script check rev3.calmar |
| review-3.json | `items[6].feedback.correct` | CAGR 10.7%, Calmar 0.43. | correct | script check rev3.calmar |
| review-3.json | `items[6].feedback.generic` | Not quite right. Compound the growth to a yearly rate first. | correct | script check rev3.calmar |
| review-3.json | `items[6].feedback.byKey.simple` | You divided 50% by 4 years. Growth compounds: $1.5^{1/4} - 1 = 10.7\%$. | correct | script check rev3.calmar |
| review-3.json | `items[6].feedback.byKey.total` | You used the total 50% return. Calmar uses the yearly rate. | correct | script check rev3.calmar |
| review-3.json | `items[6].explain.text` | $1.5^{252/1008} - 1 = 0.1067$ a year, and $0.1067/0.25 = 0.43$. | correct | script check rev3.calmar |
| review-3.json | `items[7].prose` | A report plots a daily-trading strategy's **gross** equity against buy and hold, and sa... | correct | 1.2 x 252 x 2.5 bp = 7.56% |
| review-3.json | `items[7].question` | What should the reviewer say? | correct | 1.2 x 252 x 2.5 bp = 7.56% |
| review-3.json | `items[7].widget.options[0].text` | Compare net with net: costs of about 7.6% a year erase the 6% lead. | correct | 1.2 x 252 x 2.5 bp = 7.56% |
| review-3.json | `items[7].widget.options[1].text` | Fair enough: buy and hold is shown gross too. | correct | 1.2 x 252 x 2.5 bp = 7.56% |
| review-3.json | `items[7].widget.options[1].why` | Buy and hold trades once; the strategy trades 1.2 of the book every day. Gross against ... | correct | 1.2 x 252 x 2.5 bp = 7.56% |
| review-3.json | `items[7].widget.options[2].text` | Costs of 2.5 bp are too small to matter. | correct | 1.2 x 252 x 2.5 bp = 7.56% |
| review-3.json | `items[7].widget.options[2].why` | Small per trade, large per year: $1.2 \times 252 \times 2.5$ bp is 7.6%. | correct | 1.2 x 252 x 2.5 bp = 7.56% |
| review-3.json | `items[7].widget.options[3].text` | Add the costs to buy and hold instead. | correct | 1.2 x 252 x 2.5 bp = 7.56% |
| review-3.json | `items[7].widget.options[3].why` | Buy and hold pays one entry cost. The strategy must pay its own. | correct | 1.2 x 252 x 2.5 bp = 7.56% |
| review-3.json | `items[7].feedback.correct` | Net against net, and the lead disappears. | correct | 1.2 x 252 x 2.5 bp = 7.56% |
| review-3.json | `items[7].feedback.generic` | Not quite right. Compute the strategy's yearly cost drag. | correct | 1.2 x 252 x 2.5 bp = 7.56% |
| review-3.json | `items[7].explain.text` | The drag is $1.2 \times 252 \times 0.00025 = 7.6\%$ a year, more than the 6% lead. Comp... | correct | 1.2 x 252 x 2.5 bp = 7.56% |
| review-3.json | `items[8].prose` | A rule's daily P&L over ten days: +£40, −£25, 0, +£10, 0, −£5, +£30, 0, −£15, +£20. A 0... | correct | script check rev3.hit |
| review-3.json | `items[8].question` | What is its hit rate? Give 2 decimal places. | correct | script check rev3.hit |
| review-3.json | `items[8].widget.answer` | 0.5714 | correct | script check rev3.hit |
| review-3.json | `items[8].widget.accept` | 0.57 (4 of 7 active days) | correct | script check rev3.hit |
| review-3.json | `items[8].widget.wrong[0].value` | 0.4 | correct | script check rev3.hit |
| review-3.json | `items[8].widget.wrong[1].value` | 0.7 | correct | script check rev3.hit |
| review-3.json | `items[8].feedback.correct` | 4 of 7 active days. | correct | script check rev3.hit |
| review-3.json | `items[8].feedback.generic` | Not quite right. Hits over days with a position. | correct | script check rev3.hit |
| review-3.json | `items[8].feedback.byKey.all` | You divided by all 10 days. Flat days are left out. | correct | script check rev3.hit |
| review-3.json | `items[8].feedback.byKey.flat-hits` | You counted flat days as hits. | correct | script check rev3.hit |
| review-3.json | `items[8].explain.text` | Four days made money out of seven with a position: $4/7 = 0.57$. The three flat days ar... | correct | script check rev3.hit |
| homework-3.json | `items[0].prose` | Monthly returns are independent, each with mean $\mu$ and sd $\sigma$. Over a year, sma... | correct | Lo (2002): positive autocorrelation; Monte Carlo script check hw3.mc.autocorr |
| homework-3.json | `items[0].question` | Put the steps that turn a monthly Sharpe ratio into an annual one in order. | correct | Lo (2002): positive autocorrelation; Monte Carlo script check hw3.mc.autocorr |
| homework-3.json | `items[0].widget.lines[0].text` | A year's return is about the sum of 12 monthly returns: $R \approx r_1 + \cdots + r_{12}$ | correct | Lo (2002): positive autocorrelation; Monte Carlo script check hw3.mc.autocorr |
| homework-3.json | `items[0].widget.lines[1].text` | Expectation is linear: $E[R] = 12\mu$ | correct | Lo (2002): positive autocorrelation; Monte Carlo script check hw3.mc.autocorr |
| homework-3.json | `items[0].widget.lines[2].text` | Independent returns have no covariance terms, so $Var(R) = 12\sigma^2$ | correct | Lo (2002): positive autocorrelation; Monte Carlo script check hw3.mc.autocorr |
| homework-3.json | `items[0].widget.lines[3].text` | The yearly sd is the root of the variance: $\sqrt{12}\,\sigma$ | correct | Lo (2002): positive autocorrelation; Monte Carlo script check hw3.mc.autocorr |
| homework-3.json | `items[0].widget.lines[4].text` | So $SR_{year} = 12\mu / (\sqrt{12}\,\sigma) = \sqrt{12}\,SR_{month}$ | correct | Lo (2002): positive autocorrelation; Monte Carlo script check hw3.mc.autocorr |
| homework-3.json | `items[0].widget.lines[5].text` | With positive autocorrelation the covariance terms are positive, so $\sqrt{12}$ oversta... | correct | Lo (2002): positive autocorrelation; Monte Carlo script check hw3.mc.autocorr |
| homework-3.json | `items[0].widget.answer` | ["a1", "a2", "a3", "a4", "a5", "a6"] | correct | Lo (2002): positive autocorrelation; Monte Carlo script check hw3.mc.autocorr |
| homework-3.json | `items[0].widget.same[0]` | ["a2", "a3"] | correct | Lo (2002): positive autocorrelation; Monte Carlo script check hw3.mc.autocorr |
| homework-3.json | `items[0].feedback.correct` | Sum, mean and variance, root, ratio, then the assumption's limit. | correct | Lo (2002): positive autocorrelation; Monte Carlo script check hw3.mc.autocorr |
| homework-3.json | `items[0].feedback.generic` | Not quite right. Each line uses the one before it; the caveat comes last. | correct | Lo (2002): positive autocorrelation; Monte Carlo script check hw3.mc.autocorr |
| homework-3.json | `items[0].feedback.byKey.a6` | The caveat says when the result fails, so it follows the result. | correct | Lo (2002): positive autocorrelation; Monte Carlo script check hw3.mc.autocorr |
| homework-3.json | `items[0].explain.text` | The mean scales by 12 and the variance by 12 only because the covariance terms vanish. ... | correct | Lo (2002): positive autocorrelation; Monte Carlo script check hw3.mc.autocorr |
| homework-3.json | `items[1].prose` | A strategy trades 1.8 of its book a day and pays 3 bp per unit traded. | correct | script check hw3.drag |
| homework-3.json | `items[1].question` | What is its cost drag per year, in %? Give 1 decimal place. | correct | script check hw3.drag |
| homework-3.json | `items[1].widget.answer` | 0.13608 | correct | script check hw3.drag |
| homework-3.json | `items[1].widget.accept` | 13.6% ($1.8 \times 252 \times 0.0003$) | correct | script check hw3.drag |
| homework-3.json | `items[1].widget.wrong[0].value` | 0.06804 | correct | script check hw3.drag |
| homework-3.json | `items[1].feedback.correct` | 13.6% a year. | correct | script check hw3.drag |
| homework-3.json | `items[1].feedback.generic` | Not quite right. Turnover × 252 × cost. | correct | script check hw3.drag |
| homework-3.json | `items[1].feedback.byKey.half` | You halved the turnover. 1.8 is the two-sided figure. | correct | script check hw3.drag |
| homework-3.json | `items[1].explain.text` | $1.8 \times 252 = 453.6$ units of the book a year, each costing 0.03%: 13.6%. | correct | script check hw3.drag |
| homework-3.json | `items[2].prose` | A researcher believes a rule's true annual Sharpe ratio is 0.5. Daily data; use $SE \ap... | correct | script check hw3.years |
| homework-3.json | `items[2].question` | How many years of data until 0.5 is two standard errors above zero? | correct | script check hw3.years |
| homework-3.json | `items[2].widget.answer` | 16 | correct | script check hw3.years |
| homework-3.json | `items[2].widget.accept` | 16: $2/\sqrt{n} = 0.5$ gives $n = 16$ | correct | script check hw3.years |
| homework-3.json | `items[2].widget.wrong[0].value` | 4 | correct | script check hw3.years |
| homework-3.json | `items[2].widget.wrong[1].value` | 8 | correct | script check hw3.years |
| homework-3.json | `items[2].feedback.correct` | Sixteen years: longer than most clean data sets. | correct | script check hw3.years |
| homework-3.json | `items[2].feedback.generic` | Not quite right. Solve $0.5 = 2/\sqrt{n}$. | correct | script check hw3.years |
| homework-3.json | `items[2].feedback.byKey.four` | Four years is enough for a Sharpe of 1. Halving the Sharpe needs four times the data. | correct | script check hw3.years |
| homework-3.json | `items[2].feedback.byKey.eight` | The years grow with the square of $2/SR$, not linearly. | correct | script check hw3.years |
| homework-3.json | `items[2].explain.text` | $0.5 = 2/\sqrt{n}$ gives $\sqrt{n} = 4$, $n = 16$. A modest edge cannot be confirmed by... | correct | script check hw3.years |
| homework-3.json | `items[3].prose` | A rule earns 10 bp a day gross with turnover 0.5. Its cost per unit traded is a 2 bp ha... | correct | script check hw3.capacity |
| homework-3.json | `items[3].question` | At what book size does it break even, in £m? | correct | script check hw3.capacity |
| homework-3.json | `items[3].widget.answer` | 90 | correct | script check hw3.capacity |
| homework-3.json | `items[3].widget.accept` | £90m: break-even cost $10/0.5 = 20$ bp, so $6\sqrt{B/10} = 18$ | correct | script check hw3.capacity |
| homework-3.json | `items[3].widget.wrong[0].value` | 111.1 | correct | script check hw3.capacity |
| homework-3.json | `items[3].widget.wrong[1].value` | 30 | correct | script check hw3.capacity |
| homework-3.json | `items[3].feedback.correct` | £90m. | correct | script check hw3.capacity |
| homework-3.json | `items[3].feedback.generic` | Not quite right. Find the break-even cost first, then solve for $B$. | correct | script check hw3.capacity |
| homework-3.json | `items[3].feedback.byKey.nospread` | You left out the 2 bp half spread: impact has only 18 bp to use. | correct | script check hw3.capacity |
| homework-3.json | `items[3].feedback.byKey.linear` | You treated impact as linear in $B$. It grows with the square root. | correct | script check hw3.capacity |
| homework-3.json | `items[3].explain.text` | Break-even cost is $10/0.5 = 20$ bp. Impact can use $20 - 2 = 18$ bp, so $\sqrt{B/10} =... | correct | script check hw3.capacity |
| homework-3.json | `items[4].prose` | Rule P is right on 40% of its active days, but its average winning day is three times i... | correct | 0.4 x 3 - 0.6 x 1 = 0.6 |
| homework-3.json | `items[4].question` | Which is true? | correct | 0.4 x 3 - 0.6 x 1 = 0.6 |
| homework-3.json | `items[4].widget.options[0].text` | Its expected daily P&L is positive, so the low hit rate alone says nothing bad. | correct | 0.4 x 3 - 0.6 x 1 = 0.6 |
| homework-3.json | `items[4].widget.options[1].text` | It loses money: it is wrong more often than right. | correct | 0.4 x 3 - 0.6 x 1 = 0.6 |
| homework-3.json | `items[4].widget.options[1].why` | Size matters as well as frequency: $0.4 \times 3 - 0.6 \times 1 = 0.6$ units a day. | correct | 0.4 x 3 - 0.6 x 1 = 0.6 |
| homework-3.json | `items[4].widget.options[2].text` | Its Sharpe ratio must be below 0.4. | correct | 0.4 x 3 - 0.6 x 1 = 0.6 |
| homework-3.json | `items[4].widget.options[2].why` | The Sharpe ratio is not the hit rate. It depends on mean and sd. | correct | 0.4 x 3 - 0.6 x 1 = 0.6 |
| homework-3.json | `items[4].widget.options[3].text` | A hit rate below 0.5 is a sign of look-ahead. | correct | 0.4 x 3 - 0.6 x 1 = 0.6 |
| homework-3.json | `items[4].widget.options[3].why` | Look-ahead tends to give hit rates that are too high, not too low. | correct | 0.4 x 3 - 0.6 x 1 = 0.6 |
| homework-3.json | `items[4].feedback.correct` | Payoff size matters as much as hit rate. | correct | 0.4 x 3 - 0.6 x 1 = 0.6 |
| homework-3.json | `items[4].feedback.generic` | Not quite right. Weigh each outcome by its size. | correct | 0.4 x 3 - 0.6 x 1 = 0.6 |
| homework-3.json | `items[4].explain.text` | With wins of 3 and losses of 1, the expected day is $0.4 \times 3 - 0.6 \times 1 = 0.6$... | correct | 0.4 x 3 - 0.6 x 1 = 0.6 |
| homework-3.json | `items[5].prose` | A tear sheet lists the worst falls. `drawdown_table(equity, k)` returns the `k` deepest... | correct | page grader exit 0 |
| homework-3.json | `items[5].question` | Complete `drawdown_table(equity, k)`. | correct | page grader exit 0 |
| homework-3.json | `items[5].widget.solution` | model solution passes every hidden test; the starter fails | correct | page grader exit 0 |
| homework-3.json | `items[5].widget.how` | Check runs 6 hidden tests: an eight-day hand curve with two spells (one still open) at ... | correct | page grader exit 0 |
| homework-3.json | `items[5].feedback.correct` | Rule A's worst spell is still open: July 2022, August 2023, no recovery. | correct | page grader exit 0 |
| homework-3.json | `items[5].feedback.generic` | Not quite right. Check where a spell starts and what ends it. | correct | page grader exit 0 |
| homework-3.json | `items[5].explain.text` | One pass keeps the current peak and the lowest point since it. A return to the peak clo... | correct | page grader exit 0 |
| homework-3.json | `items[6].prose` | Put level 3 together. `tear_sheet` runs the momentum rule through `backtest` and return... | correct | page grader exit 0; script check hw3.below0, hw3.c025 |
| homework-3.json | `items[6].question` | Complete `tear_sheet(bars, lookback, cash0=1_000_000, half_spread_bp=2.0, c=1.0, adv=2_... | correct | page grader exit 0; script check hw3.below0, hw3.c025 |
| homework-3.json | `items[6].widget.solution` | model solution passes every hidden test; the starter fails | correct | page grader exit 0; script check hw3.below0, hw3.c025 |
| homework-3.json | `items[6].widget.how` | Check runs 6 hidden tests on `bars = make_bars()` and `make_bars(300)`, at lookbacks 1,... | correct | page grader exit 0; script check hw3.below0, hw3.c025 |
| homework-3.json | `items[6].feedback.correct` | Even at $c = 0.25$, rule A's net Sharpe falls to −0.204. At $c = 1$ its equity goes bel... | correct | page grader exit 0; script check hw3.below0, hw3.c025 |
| homework-3.json | `items[6].feedback.generic` | Not quite right. Compare one key at a time: the cost function is the usual culprit. | correct | page grader exit 0; script check hw3.below0, hw3.c025 |
| homework-3.json | `items[6].explain.text` | One cost function charges both sides, so the comparison is net against net. The positio... | correct | page grader exit 0; script check hw3.below0, hw3.c025 |
| homework-3.json | `items[7].question` | Write the reviewer's note on this pitch. | correct | script check hw3.pitch; Bacon, Practical Portfolio Performance Measurement ch. 3 to 6 |
| homework-3.json | `items[7].widget.prompt` | A strategy is pitched as "market-neutral alpha" with this backtest of six years of dail... | correct | script check hw3.pitch; Bacon, Practical Portfolio Performance Measurement ch. 3 to 6 |
| homework-3.json | `items[7].widget.model` | **Sharpe 1.1.** Good if it is net of costs; first ask whether it is. With six years of ... | correct | script check hw3.pitch; Bacon, Practical Portfolio Performance Measurement ch. 3 to 6 |
| homework-3.json | `items[7].widget.rubric[0].text` | Asks whether the Sharpe is net of costs | correct | script check hw3.pitch; Bacon, Practical Portfolio Performance Measurement ch. 3 to 6 |
| homework-3.json | `items[7].widget.rubric[1].text` | Gives the standard error, about 0.4 for six years, and reads 1.1 against it | correct | script check hw3.pitch; Bacon, Practical Portfolio Performance Measurement ch. 3 to 6 |
| homework-3.json | `items[7].widget.rubric[2].text` | Reads −38% as deep for the Sharpe, with Calmar or years-of-gains reasoning | correct | script check hw3.pitch; Bacon, Practical Portfolio Performance Measurement ch. 3 to 6 |
| homework-3.json | `items[7].widget.rubric[3].text` | Computes the cost drag from turnover 1.8 (about 11% a year at 2.5 bp) and links it to n... | correct | script check hw3.pitch; Bacon, Practical Portfolio Performance Measurement ch. 3 to 6 |
| homework-3.json | `items[7].widget.rubric[4].text` | Names beta 0.9 as the number that contradicts market-neutral, and says the Sharpe and d... | correct | script check hw3.pitch; Bacon, Practical Portfolio Performance Measurement ch. 3 to 6 |
| homework-3.json | `items[7].widget.rubric[5].text` | Asks for the benchmark's figures over the same years and an alpha | correct | script check hw3.pitch; Bacon, Practical Portfolio Performance Measurement ch. 3 to 6 |
| homework-3.json | `items[7].widget.rubric[6].text` | First line has net Sharpe against the benchmark, maximum drawdown and beta | correct | script check hw3.pitch; Bacon, Practical Portfolio Performance Measurement ch. 3 to 6 |
| homework-3.json | `items[7].feedback.correct` | Compare your note with the model answer and mark it against the rubric. | correct | script check hw3.pitch; Bacon, Practical Portfolio Performance Measurement ch. 3 to 6 |
| homework-3.json | `items[7].feedback.generic` | Compare your note with the model answer and mark it against the rubric. | correct | script check hw3.pitch; Bacon, Practical Portfolio Performance Measurement ch. 3 to 6 |
| homework-3.json | `items[7].explain.text` | Each number answers a different question: is it real, how much can it hurt, what does i... | correct | script check hw3.pitch; Bacon, Practical Portfolio Performance Measurement ch. 3 to 6 |
