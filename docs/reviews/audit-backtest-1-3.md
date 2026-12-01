# Concept audit: backtest L1 to L3, round 1 (blind)

Blind commit: base 8585b9b, branch `audit-s15-backtest-1-3`. No review, audit, author report or inbox entry of this course was opened before the ledger and findings below were written.

## Files read

All content of levels 1 to 3 (topic 2.3, Stage 2, full ledger): `l1-one-bar-at-a-time`, `l2-data-layer`, `l3-signal-to-position`, `l4-accounting`, `review-1`, `homework-1`; `l5-next-open`, `l6-commissions-and-spread`, `l7-slippage`, `l8-catching-look-ahead`, `review-2`, `homework-2`; `l9-sharpe`, `l10-drawdown-calmar`, `l11-turnover`, `l12-benchmark`, `review-3`, `homework-3`. The course has no problem sets or fluency files for these lessons. Pointers into `git`, `pytest`, `micro`, `fin-ml`, `validation` and `plotting` were checked against those courses' files.

## Sources

- Chan, *Quantitative Trading*, ch. 3 (backtesting: look-ahead bias, transaction costs).
- López de Prado, *Advances in Financial Machine Learning*, ch. 10 (bet sizing), ch. 11 (the dangers of backtesting), ch. 12 (backtesting through cross-validation), ch. 14 (backtest statistics: drawdown, time under water, Sharpe, turnover).
- Sharpe (1994), "The Sharpe Ratio", *Journal of Portfolio Management*: the ratio is defined on excess returns.
- Lo (2002), "The Statistics of Sharpe Ratios", *Financial Analysts Journal*: standard error for IID returns, and the failure of √q scaling under autocorrelation.
- Bailey and López de Prado (2014), "The Deflated Sharpe Ratio": a Sharpe ratio is an estimate with a sampling distribution (used for l9 and homework-3).
- Grinold and Kahn, *Active Portfolio Management*, ch. 5 (information ratio), ch. 16 (transaction costs, turnover, the square-root cost model).
- Almgren, Thum, Hauptmann and Li (2005) and Tóth et al. (2011) on the square-root impact law.
- Young (1991) for the Calmar ratio; Magdon-Ismail et al. (2004) on the growth of maximum drawdown with sample length.
- Harris, *Trading and Exchanges*, ch. 4 to 6 (market orders, the spread, opening auctions).
- pandas and NumPy documentation for `iloc`, `rolling(center=True)`, `pct_change`, `shift`, `cummax`, `np.round`, `np.busday_count`.

## Ledger and script summary

- Ledger `docs/reports/audit-backtest-1-3-ledger.md`: 2,633 rows. Verdicts: correct 2,594, wrong 22, imprecise 16, misleading 1. The 16 imprecise rows are 12 findings (four findings touch two rows each).
- Script `docs/reports/backtest-L1-3-concepts.py` (with `backtest_L1_3_mutants.py`, `backtest-L1-3-concepts-mutants.mjs`, `backtest_L1_3_pytest_harness.py`): 502 checks, 35 failing, exit 1. Every check reads the JSON. Each failure is a finding below; none is a script fault.
  - Section A: 76 graded numeric keys and their 150 slips recomputed from the mistake each line names, plus 7 table keys. All hold. Five more keys that are read off a chart are recomputed in section B.
  - Section B: the course's own functions are exec'd from the JSON and run on `make_bars()`. Every printed strategy figure in l5 to l12 is reproduced (20.38, 0.82, 0.57, £495,327, 3.17 bp, both capacity tables, the l8 tables, rule A and B, the tear sheet).
  - Section C: Monte Carlo for Lo's standard error (20,000 paths), √12 scaling under AR(1), maximum drawdown (20,000 five-year paths at three Sharpes), and 40 fresh seeds of `make_bars` for every keyed claim about a strategy.
  - Section D: 94 wrong programs for 28 of the 35 code widgets, run through the page grader under Pyodide (`tools/code-runner.mjs`, as `grade-all --code` does). Each of the 72 `byKey.test-N` lines has a mutant that makes the mistake it names. The l8 pytest widget cannot run in node, so its six mutants run through the same prelude, postlude and tests natively.

## Verdict

| severity | serious | minor | total |
|---|---|---|---|
| wrong | 0 | 22 | 22 |
| imprecise | 1 | 11 | 12 |
| misleading | 0 | 1 | 1 |
| total | 1 | 34 | 35 |

No graded key, slip value or printed strategy figure is wrong. The mathematics of fills, costs, impact, Sharpe, drawdown, Calmar, turnover and beta is sound and consistently applied, and the look-ahead material (next-open fills, signal-day volume, the cut test) teaches the right habit. Twenty of the 22 `wrong` findings are one class: a code feedback line (`byKey.test-N`) whose named mistake first fails another test, so the learner never sees it (ruling of session 14). The other two are a stray figure (412 for 337) and a false remark about the participation cap. The one serious finding is the Sharpe definition given on raw returns at the screen that defines it.

## What was checked

- Look-ahead: every signal, fill and cost in the engine code reads only rows up to `t`; the fill is at `O[t+1]`; impact uses `vols[t - 1]`; `adv_shares` is shifted; `cummax` not `max`. Mutants that use the fill day's volume or the same bar's close fail the tests.
- Conventions: 252 days; sample sd (`ddof=1`); raw or excess returns (finding 1); simple returns on equity from l9 against equity change over £1m in l6 (finding 33); two-sided turnover with the entry counted, one-sided noted; drawdown negative, with the `pytest` l11 sign difference noted; Calmar on CAGR over the whole sample, the 36-month classic noted; half spread per fill.
- Every keyed claim about a strategy on `make_bars()` was rerun on 40 fresh seeds. The leak claims hold on every seed. The claim that impact erases the edge at £1m holds on 39 of 40. The small-book Sharpe does not (finding 32).
- Every `byKey.test-N` line of every code widget was tested with the mistake it names.
- Dates and facts: 27 May 2019 and 29 August 2022 were UK bank holidays; 10 March 2020 was a Tuesday in a leap year; row 600 of `make_bars()` is Tuesday 20 April 2021; 783 business days from 2 January 2019 to 31 December 2021.

## Fix-pass read (round N-1 fix)

Round 1: there is no previous fix. Nothing to read.

## Findings

Pattern: N. file | JSON path | severity, serious or minor | problem | evidence and basis | exact fix.

### Serious

1. `l9-sharpe` | `screens[2].prose` and `summary.ideas[0]` | imprecise, serious | The screen that names and defines the Sharpe ratio gives it as "the mean return over its standard deviation". The standard definition uses returns in excess of the risk-free rate. Only `summary.formula.note` says the rate is taken as 0. | Sharpe (1994): mean and sd of the excess return. With cash rates of 4% to 5% the two differ by a third of a point at 15% volatility, and "define the Sharpe ratio" is a stock interview question. s4 and s11 quote fund factsheets, which are on excess returns. | `screens[2].prose`: "That ratio, the mean return over its standard deviation, is the **Sharpe ratio**. Strictly it uses returns in excess of the risk-free rate; this course takes that rate as 0. Compute it for these ten days. Use the sample sd: divide the squared deviations by $n - 1 = 9$." `summary.ideas[0]`: "The Sharpe ratio is mean excess return over its sample sd (risk-free rate 0 here): return per unit of risk, unchanged by leverage."

### Wrong, minor: figures and remarks

2. `l1-one-bar-at-a-time` | `quiz[3].widget.options[2].why` | wrong, minor | The line says "not 412"; the prose says the engines disagree on 337 bars. | A `shift(-1)` in `vector_targets(close, 3)` disagrees with the loop on exactly 337 of 1,260 bars of `make_bars()` (script B). | "That explains at most three bars, not 337."

3. `l7-slippage` | `screens[8].prose` | wrong, minor | "its largest test book, £10m, flips about 200,000 shares, about 10% of volume, so a cap would barely bite." A 10% cap on an order that is 10% of median volume binds on about half the days. | On `make_bars()` the cap would cut 52% of the £10m book's 612 orders and leave 21% of each cut order unfilled, 11% of all shares (script B). | Replace the last sentence with: "This engine leaves the cap out to keep the code short. At its largest test book, £10m, a flip is about 200,000 shares, and a 10% cap would cut about half of them, so read that row as optimistic."

### Wrong, minor: code feedback lines never shown for the mistake they name

For each line the mutant named in the script (section D, `backtest_L1_3_mutants.py`) is the mistake the line describes. The page grader keys feedback on the first failing test.

4. `l1-one-bar-at-a-time` | `screens[3].feedback.byKey.test-5` | wrong, minor | "A call saw a bar after `t`" is never shown for a slice past bar `t`. | `iloc[: t + 2]` and the whole frame both first fail test 1 (mutants `l1s3-t5-ahead`, `l1s3-all`). | Delete `test-5`. Add `test-1`: "Your targets differ on the hand frame. Hand `decide` bars 0 to `t` and no more: `bars.iloc[: t + 1]`. A longer slice is look-ahead; a shorter one lags a day."

5. `l1-one-bar-at-a-time` | `screens[5].feedback.byKey.test-7` | wrong, minor | NaN targets first fail test 1 (`l1s5-t7-nan`). | As above. | Delete `test-7`; see 6.

6. `l1-one-bar-at-a-time` | `screens[5].feedback.byKey.test-5` | wrong, minor | A shift, forward or back, first fails test 1 (`l1s5-t5-shift`, `l1s5-lag`). | As above. | Delete `test-5`. Add `test-1`: "Your targets differ on the hand series. Take `np.sign(close.pct_change(lookback))` with no shift, then `fillna(0)` so no target is NaN."

7. `l2-data-layer` | `screens[5].feedback.byKey.test-2` | wrong, minor | The line blames clean bars failing on comparing "the high with the close alone". That mistake makes the check too lax, never too strict, and it passes all 11 tests (`l2s5-t2-close`). No mistake found reaches test 2. | Clean bars always have high ≥ close. | Delete `test-2`. See finding 25 for the test and line that catch the mistake.

8. `l2-data-layer` | `screens[8].feedback.byKey.test-3` | wrong, minor | A file name without dates first fails test 1, the folder listing (`l2s8-t3`). | As above. | Rename the key to `test-1` with: "Both requests wrote the same file: the dates are not in the file name yet."

9. `l3-signal-to-position` | `screens[3].feedback.byKey.test-6` | wrong, minor | NaN signals first fail test 1 (`l3s3-t6`). | As above. | Rename the key to `test-1` with: "Check the first bar. A bar with no history yet has no opinion, so its signal is 0, not NaN."

10. `l3-signal-to-position` | `screens[6].feedback.byKey.test-4` | wrong, minor | Test 1 holds the same flip, so a flip traded as −10,000 first fails test 1 (`l3s6-t4-flip`). | As above. | Rename the key to `test-1` with: "Your orders differ on the screen's example. Each is today's target minus yesterday's, so the flip from +10,000 to −10,000 is −20,000."

11. `l4-accounting` | `screens[6].feedback.byKey.test-7` | wrong, minor | A wrong sign on a sale, or on the cost, first fails test 1, the ledger (`l4s6-t7-sign`, `l4s6-cost`). | As above. | Rename the key to `test-1` with: "The five-day ledger differs. Check the sign: a sale has negative `qty`, so `cash -= qty * price + cost` raises cash."

12. `l5-next-open` | `screens[5].feedback.byKey.test-4` | wrong, minor | Test 1's orders end with a last-row order, so filling it first fails test 1 (`l5s5-t4`). | As above. | Delete `test-4`. Set `test-1` to: "Your prices differ on the hand frame. Each should be the open of the row after the order: 101.0, 102.0, 101.5. The last row's order has no next bar, so drop it."

13. `l5-next-open` | `screens[6].feedback.byKey.test-5` | wrong, minor | A fill at a wrong price first fails test 1 (`l5s6-t5-close`). Test 5 is reached by moving cash and shares without `pf.fill` (`l5s6-direct`), which the line does not describe. | As above. | "The spy saw no fill, or a wrong one. Book every trade through `pf.fill(qty, price, cost)`."

14. `l5-next-open` | `screens[6].feedback.byKey.test-8` | wrong, minor | A wrong price first fails test 1; the hand-booked case stops at test 5 (`l5s6-t8-prev`). | As above. | Delete `test-8`.

15. `l5-next-open` | `screens[6].feedback.byKey.test-3` | misleading, minor | No mistake found leaves the hand frame right and moves a no-trade equity, so the line is never shown (`l5s6-t3-cash0` first fails test 1). | As above. | Delete `test-3`.

16. `l6-commissions-and-spread` | `screens[6].feedback.byKey.test-11` | wrong, minor | A negative cost on a sale first fails test 4 (`l6s6-t11-neg`), whose line already says to use `abs(qty)`. | As above. | Delete `test-11`.

17. `l6-commissions-and-spread` | `screens[7].feedback.byKey.test-5` | wrong, minor | Ignoring the column's `h` first fails test 1 (`l6s7-t5`), whose line already names the fix. | As above. | Delete `test-5`.

18. `l7-slippage` | `screens[8].feedback.byKey.test-3` | wrong, minor | Leaving the fees out first fails test 1 (`l7s8-t3`). | As above. | Delete `test-3`; see 19.

19. `l7-slippage` | `screens[8].feedback.byKey.test-5` | wrong, minor | Moving a sale's price up first fails test 1, which holds a sale (`l7s8-t5`). | As above. | Delete `test-5`. Set `test-1` to: "Your rows differ on the hand frame. Use the signal day's volume, `vols[t - 1]`. Move a buy's price up and a sale's down, and charge `trade_cost(q, price)` on each fill."

20. `l8-catching-look-ahead` | `screens[4].feedback.byKey.test-3` | wrong, minor | The mistake named, a tolerance looser than 1e-9, passes all 7 tests: with `rtol=0.05` the noisy run still moves engine B by more than 5% (`l8s4-t3`). So a check with a 5% tolerance is accepted. | As above. | Delete `test-3`. Add hidden test 9: setup `b = make_bars(500)`, call `lookahead_check(lambda x: honest_engine(x) * (1 + 1e-6 * (len(x) == 500)), b, 250)`, expect `False`, compare `equal`. Add `test-9`: "A leak of one part in a million passed. Compare to within 1e-9, with `rtol=0`." Checked natively: the model solution gives False, the 5% mutant True; the starter does not run. Number it after finding 27's test.

21. `homework-1` | `items[0].feedback.byKey.test-7` | wrong, minor | Marking before the fill first fails test 2; marking at the open first fails test 1 (`h1i0-t7-mark-first`, `h1i0-open`). | As above. | Delete `test-7`. Set `test-2` to: "With a fee, only bars that trade pay it, and the bar is marked after the fill. Days with an order of 0 must not be charged."

22. `homework-1` | `items[8].feedback.byKey.test-7` | wrong, minor | A loop that reads the next close first fails test 1 (`h1i8-t7-ahead`). | As above. | Delete `test-7`. Add `test-1`: "Test 1 is the hand series through the loop. Check that each bar reads only closes up to itself, and that a target earns the next bar's return, not its own."

23. `homework-1` | `items[8].feedback.byKey.test-8` | wrong, minor | A channel shifted forward first fails test 2 (`h1i8-t8-ahead`). | As above. | Delete `test-8`. Add `test-2`: "Test 2 is the hand series through the vector version. Look for a window that reaches forward, such as `shift(-1)`, or a target that earns its own bar."

24. `homework-2` | `items[0].feedback.byKey.test-8` | wrong, minor | Impact counted wrongly first fails test 1; test 8 repeats data whose exact values test 7 already checks (`h2i0-t8-buyonly`). | As above. | Delete `test-8`. Set `test-1` to: "Your hand-frame report differs. Use the signal day's volume, `vols[t - 1]`, charge the spread on the moved price, and count impact as `q * (price - open)` on every fill."

### Imprecise, minor

25. `l2-data-layer` | `screens[5].widget.tests` (ledger row `screens[5].widget.how`) | imprecise, minor | A `validate_bars` that compares the high with the close alone passes every hidden test (`l2s5-caught-close`), though `review-1` item 3 teaches that it misses an impossible bar. The planted high sits below the close, never between close and open. | Script D. | Add hidden tests 12 and 13. Test 12: setup `df = make_bars(30); df.iloc[7, df.columns.get_loc('open')] = df['high'].iloc[7] + 0.5`, call `validate_bars(df)`, expect `["high-below-body"]`. Test 13: setup `df = make_bars(30); df.iloc[9, df.columns.get_loc('open')] = df['low'].iloc[9] - 0.5`, same call, expect `["low-above-body"]`. Add `test-12`: "An open above the high was missed. Compare the high with the larger of open and close, not with the close alone." Checked natively: solution passes, starter returns `[]`, the close-alone program returns `[]`. Update `how` to "13 hidden tests".

26. `l2-data-layer` | `screens[8].widget.tests` (ledger row `screens[8].widget.how`) | imprecise, minor | A program that puts the dates in the file name but calls `fetch(ticker)` passes all 8 tests (`l2s8-caught-nodates-to-fetch`): no test reads the first request's last date. | Script D. | Add hidden test 9 with test 1's setup, call `str(x.index[-1].date())`, expect `"2021-12-31"`. Add `test-9`: "The 2019 to 2021 request came back ending in 2023. Pass `start` and `end` on to `fetch`." Checked natively: solution 2021-12-31, the wrong program 2023-10-31. Update `how` to "9 hidden tests".

27. `l8-catching-look-ahead` | `screens[4].widget.tests` (ledger row `screens[4].widget.how`) | imprecise, minor | A `lookahead_check` that never runs the noisy form passes all 7 tests (`l8s4-caught-cut-only`), though the screen and homework-2 item 8 teach that the noisy form matters. | Script D. | Add hidden test 8: setup `b = make_bars(500); pad = lambda x: _run(x, target_positions(np.sign(x['close'].shift(-1) / x['close'] - 1).ffill().fillna(0.0), 10_000))`, call `lookahead_check(pad, b, 250)`, expect `False`. Add `test-8`: "An engine that pads its last signal passed. Run the noisy form too: `run(noise_after(bars, cut)).iloc[:cut]`." Checked natively: the solution gives False, the cut-only program True. Update `how` to count the new tests.

28. `l8-catching-look-ahead` | `quiz[2].explain.text` and `screens[5].explain.text` | imprecise, minor | "With the cut at 0 ... it always passes" and "Both pass trivially" hold only for an engine that accepts an empty frame. The course's engines raise `IndexError` there (`orders.iloc[0]` on no rows), so a test with `cut = 0` fails for every engine. | Script B: `lookahead_check(honest_engine, make_bars(500), 0)` raises. | `quiz[2].explain.text`: "With the cut at 0 there are no rows to compare, so nothing can be caught. Our engines even stop with an error on the empty frame. Cuts belong in the middle of the data." `screens[5].explain.text`: "At the last row nothing is hidden, and at the first nothing is compared. Neither cut can catch a leak. Cut at several points in the middle, so a leak that starts late is still caught."

29. `l9-sharpe` | `screens[8].prose` | imprecise, minor | Lo's standard error is quoted without its condition. The formula is his IID case; with autocorrelated returns both it and the √252 factor change, which is the paper's main point. | Lo (2002); the Monte Carlo in script C confirms the formula for independent returns. | Start the second sentence: "For independent returns, Lo (2002) gives its standard error: $\sqrt{(1 + SR_d^2/2)/T}$ for $T$ daily returns, times $\sqrt{252}$ to annualise."

30. `l10-drawdown-calmar` | `screens[9].prose` (with `screens[9].widget.solution`) | imprecise, minor | `calmar` returns `math.inf` whenever the maximum drawdown is 0, so a rule that never trades (flat equity, CAGR 0) scores infinity and ranks first. `l9` quiz 2 rules out exactly that score for a flat rule. | Script B: `calmar([100.0, 100.0, 100.0])` is `inf`. | Add to the prose: "A flat curve also has a drawdown of 0, so it returns `math.inf` here too: screen out rules that never trade before you rank by Calmar."

31. `l10-drawdown-calmar` | `screens[11].explain.text` | imprecise, minor | "A cut only 3 points below it is likely to trigger." With the same edge and −12% as the typical five-year worst, the next five years reach −15% on about one path in four. "Deeper ones are common" is right: about half. | Script C: P(MDD ≤ −15%) is 0.22 to 0.28 at Sharpe 0.5 to 1.5; P(deeper than −12%) is 0.50. | "The backtest's −12% is the worst of one path. Another five years, with the same edge, would give a different worst, and about half would be deeper. A cut only 3 points below it triggers on roughly one such path in four."

32. `l11-turnover` | `screens[11].explain.text` (and `l7-slippage` `screens[10].explain.text`) | imprecise, minor | "The edge survives only at toy sizes" reads the small-book Sharpe as real. On 40 fresh seeds the £10,000 figure is positive on 23 and runs from −0.90 to 1.23; only the loss at £1m is robust (39 of 40). The ruling asks a reliability claim to state its fresh-seed range. | Script C. | `l11` `screens[11].explain.text`: "The honest line names a size, the model and the constant. Here impact turns the rule into a loss by £1m, and that holds on 39 of 40 fresh seeds. The 0.28 at £10,000 is one draw: on fresh seeds it runs from −0.90 to 1.23." `l7` `screens[10].explain.text`: "Without impact, the Sharpe never changes with size, so the backtest claims unlimited capacity. With impact the edge is gone by £100k on these bars. The honest line in the note: a few tens of thousands of pounds at best, since the 0.28 itself is within noise."

33. `l12-benchmark` | `screens[11].widget.options[3]` and `screens[9].explain.text` | imprecise, minor | The same rule's gross Sharpe is 0.60 in `l6` and 0.66 here, and its net Sharpe is 0.195 from l6's `net_sharpe_table` at 2 bp and 0.269 from `metrics`. l6 divides each day's equity change by the starting £1m; l9 onwards uses `pct_change` of equity. Neither l9 nor l12 says the convention changed, and s9 claims "two reports can never disagree". | Script B. | `screens[11].widget.options[3].why`: "That is before costs. The table is net, and the note must lead with net. It reads 0.66, not l6's 0.60, because `metrics` uses returns on equity where l6 divided by the starting £1m." `screens[9].explain.text`, last sentence: "Every number on a tear sheet now comes from one tested function. l6's `net_sharpe_table` divides by the starting £1m instead, so its Sharpes differ a little: quote one convention in the note."

34. `homework-1` | `items[1].prose` | imprecise, minor | The lone-gap rule fills a missing close only when the next close exists, so a repaired value depends on a later row. An engine fed this function inside the loop would fail the course's own cut test at that row. The item does not say where the repair may run. | Script B: the fill at row 4 happens on the full frame and not on its first five rows. | Add after "A run of two or more stays missing.": "Run it once on the stored file, before the event loop: the lone-gap test reads the next close."

35. `homework-2` | `items[7].widget.model` | imprecise, minor | The capped estimate prices each day's £2m slice as a fresh order at 63 bp. That assumes no impact carries over between days. In the metaorder form of the square-root law the total impact of the £50m is close to the 316 bp however it is sliced, since σ and V both scale with the horizon. | Tóth et al. (2011); Almgren et al. (2005) for the participation-rate view, where slower trading does cut the temporary part. | After "so about £316k on the £50m, each way." add: "That prices each day's slice as a fresh order; if impact carries over from day to day, the saving is smaller."

## Overlap with earlier reads

Read after the blind commit 59994b5: `docs/reviews/review-backtest-1-2.md` (levels 1 and 2, with its fix pass) and the level 3 part of `docs/reviews/review-backtest-3-4.md` (l9 to l12, review-3, homework-3, with its fix pass). There is no earlier audit of this course.

| | count | which |
|---|---|---|
| Found by this audit only | 34 | findings 1 and 3 to 35 |
| Found by both | 1 | finding 2: review-backtest-1-2 finding 3 named the 412 at `quiz[3].prose`; its fix changed the prose to 337 and left the same figure in `options[2].why` |
| Found by earlier reads only (conceptual, in scope) | 36 | review-backtest-1-2 findings 1, 2, 4 to 22 and 27 to 29 (24, all fixed); review-backtest-3-4 findings 2 to 4, 10 to 15, 21, 23 and 28 (12, all fixed) |

Notes on the count.

- Finding 2 is counted as "both" because the defect (412 for 337) and the item are the same. Counted strictly by JSON path it is new, since no read named `options[2].why`. New `wrong` findings: 21, or 22 by path.
- Finding 3 is new and comes from fix-pass text: the fix of review-backtest-1-2 finding 14 wrote "so a cap would barely bite", which no reader then checked.
- Finding 33 (0.60 against 0.66) is the same class as review-backtest-1-2 finding 28 (0.57 against 0.60) and review-backtest-3-4 finding 35 (0.27 against 0.26), at a site neither named.
- Every earlier fix in scope still holds: the script reproduces 337, 1.6 times, 48.5%, 1.79, 0.64 and 1.22, 4.9%, nine bars ahead, the Easter and bank holiday dates, and the linear slip of 100,000.
- The 20 feedback-line findings are a class no earlier read looked for: neither review ran wrong programs through the grader.

## Gates

At the audit's final commit, content unchanged from base 8585b9b.

- Validator (`node tools/validate.mjs`): 0 errors (6,503 warnings, none new: no content was edited). `content/manifest.json` restored, not committed.
- Number scripts (`run-number-scripts.mjs --only backtest`): 7 of 7 passed, 0 new failures.
- Concepts script (`docs/reports/backtest-L1-3-concepts.py`): exit 1, 502 checks, 35 failing. Each failure is one of findings 1 to 35 and should pass once that finding is fixed. There are no earlier concepts scripts for this course.
- `grade-all --code --file`, one run per file:

| file | code widgets | result |
|---|---|---|
| l1-one-bar-at-a-time | 2 | 0 failures |
| l2-data-layer | 3 | 0 failures |
| l3-signal-to-position | 3 | 0 failures |
| l4-accounting | 1 | 0 failures |
| l5-next-open | 2 | 0 failures |
| l6-commissions-and-spread | 2 | 0 failures |
| l7-slippage | 2 | 0 failures |
| l8-catching-look-ahead | 2 | 2 failures at `screens[7]`: solution-fails, examples-fail (Pyodide `fd` error, then no numpy) |
| l9-sharpe | 2 | 0 failures |
| l10-drawdown-calmar | 3 | 0 failures |
| l11-turnover | 2 | 0 failures |
| l12-benchmark | 3 | 0 failures |
| review-1 | 0 | 0 failures |
| review-2 | 0 | 0 failures |
| review-3 | 0 | 0 failures |
| homework-1 | 3 | 0 failures |
| homework-2 | 3 | 0 failures |
| homework-3 | 2 | 0 failures |

The l8 failure is the tool, not the content: the pytest widget at `screens[7]` cannot start under node (inbox bullet). Its model solution passes all 7 tests in the native harness, and the starter fails.
- Voice and playthrough: not run. This audit edits no content.

Inbox: 3 bullets appended blind under "Raised later (audit backtest 1-3 r1)".

## Fix pass

Opus fixer, branch `fix-s15-backtest-1-3` from base 4c1ac92; first fix commit f007cd2. Every finding was checked independently before it was applied. Code findings were replayed under Pyodide through `grade-all --code --file`: each line's mistake is now recorded on its widget as a `mutants` entry (57 in 16 widgets), so grade-all asserts the test it first fails. Text edits were made in place, keeping each file's own indentation.

1. fixed differently | l9 `screens[2].prose` now defines the ratio on the excess return and its sd, then says the course's backtests take the risk-free rate as 0; `summary.ideas[0]` says the same. Basis: Sharpe (1994), ex-post ratio as mean over sd of the differential return against the riskless asset; Bacon, *Practical Portfolio Performance Measurement and Attribution* (Sharpe ratio section). The course's `sharpe` (l9 s9, and its copies in l6, l11, l12, l13 to l16, homework-3) takes raw returns, so rate 0 is what the code does. Later uses checked and consistent with that: l9 s3, s9 to s11 and the formula note, l10 s3, l12 s3 (information ratio on the excess over the benchmark), l14 scale invariance, review-3, homework-3.
2. fixed | "not 337". Basis: the concepts script recomputes 337 disagreeing bars of 1,260 with a `shift(-1)` in `vector_targets(close, 3)`.
3. fixed differently | Basis: on `make_bars()` the £10m book's median order is 200,000 shares against a median volume of 1.99m (10.05%), so a 10% cap binds on about half the days; rerun: 52.3% of 612 orders. New text keeps the 200,000 (asserted by `backtest-L2-numbers.py`) and says to read the £10m results as uncapped, not "optimistic": whether capped fills would raise or lower the P&L is not established.
4. fixed differently | `test-5` deleted; new `test-1` says a shorter slice "hides today's bar" rather than "lags a day". Basis: `iloc[: t + 2]`, the whole frame and `iloc[:t]` all first fail test 1 under Pyodide (mutants recorded).
5. fixed | `test-7` deleted. Basis: NaN targets first fail test 1 (Pyodide).
6. fixed | `test-5` deleted, `test-1` added. Basis: `shift(-1)` and `shift(1)` first fail test 1 (Pyodide).
7. fixed | `test-2` deleted. Basis: the close-alone high check passes tests 1 and 2 (clean bars have high at or above the close). I also tried `<=` on the high, `>=` on the low and calendar-day gaps: none reaches test 2.
8. fixed | Basis: a file name without dates first fails test 1, the folder listing (Pyodide).
9. fixed | Basis: NaN signals first fail test 1 (Pyodide).
10. fixed | Basis: the flip mistake first fails test 1, which holds +10,000 to −10,000 (Pyodide).
11. fixed differently | `test-1` also names the cost sign. Basis: both `abs(qty)` in the cash line and `- cost` first fail test 1 (Pyodide).
12. fixed | Basis: the last-row fill first fails test 1, whose orders end with a last-row order (Pyodide).
13. fixed | Basis: moving cash and shares by hand, not through `pf.fill`, first fails test 5 (Pyodide); a wrong price first fails test 1.
14. fixed | Basis: the signal row's open first fails test 1 (Pyodide).
15. fixed | Basis: ignoring `cash0` first fails test 1 (Pyodide); no recorded mistake reaches test 3.
16. fixed | Basis: a negative cost on a sale first fails test 4, whose line already says `abs(qty)` (Pyodide).
17. fixed | Basis: dropping the column's `h` first fails test 1, whose line names it (Pyodide).
18. fixed | Basis: fees left out first fail test 1 (Pyodide).
19. fixed | Basis: a sale's price moved up first fails test 1, which holds a sale (Pyodide).
20. fixed | `test-3` deleted; hidden test 9 and `test-9` added as proposed. Basis: under Pyodide the model gives False, `rtol=0.05` and `np.allclose`'s default tolerance both first fail test 9; the starter fails.
21. fixed | Basis: marking before the fill first fails test 2 (Pyodide).
22. fixed differently | `test-1` as proposed, second sentence split in two for the voice target. Basis: the loop reading the next close first fails test 1 (Pyodide).
23. fixed | Basis: a channel shifted forward first fails test 2 (Pyodide).
24. fixed | Basis: impact on buys only first fails test 1 (Pyodide).
25. fixed differently | Tests 12 and 13 as proposed, plus a `test-13` line for the low side. Basis: under Pyodide the model passes, the starter fails, the close-alone high check first fails 12 and a close-alone low check (which passes all 11 old tests) first fails 13.
26. fixed | Basis: under Pyodide the model passes test 9 (2021-12-31); dates in the name but not passed to `fetch` first fails test 9.
27. fixed differently | Test 8 as proposed, my own line ("passed the cut form by chance"). Basis: under Pyodide the model gives False and the cut-only check first fails test 8. The padded engine differs from the full run only in row 249's target, which happens to match at cut 250; the noise flips it.
28. fixed differently | Both texts as proposed, and `quiz[2].feedback.correct` "An empty comparison always agrees" became "catches nothing". Basis: `lookahead_check(honest_engine, make_bars(500), 0)` raises `IndexError` (`orders.iloc[0]` on no rows); at `cut = len(bars)` even engine C passes (script).
29. fixed differently | "For independent, normally distributed returns". Basis: Lo (2002) derives $(1 + SR^2/2)/T$ for IID normal returns; non-normal IID returns add skew and kurtosis terms (Mertens 2002), and autocorrelation changes it again (Lo, section on non-IID returns).
30. fixed | Basis: `max_drawdown` of a flat curve is 0, so the solution's `calmar` returns `math.inf` (read and run).
31. fixed differently | Conditioned on the hypothesis: "If −12% is typical for this edge, about half of such paths fall further ... roughly one in four". Basis: my own Monte Carlo (seed 2026, 20,000 five-year daily paths, vol set so the median maximum drawdown is −12%): P(deeper than −12%) 0.49, P(reach −15%) 0.26, 0.23, 0.22 at Sharpe 0.5, 1, 1.5.
32. fixed | Both texts as proposed. Basis: rerun on seeds 1 to 40 with the course's `capacity_table`: £10,000 net Sharpe −0.90 to 1.23, positive on 23; £1m negative on 39. "Within noise": a five-year Sharpe has standard error about $1/\sqrt{5} = 0.45$.
33. fixed differently | `options[3].why` as proposed; `screens[9].explain` says the Sharpes "differ", not "differ a little" (0.195 against 0.269 net). Basis: script B reproduces 0.60 (change over £1m) and 0.66 (`pct_change`) for the gross rule.
34. fixed | Basis: the fill at row 4 happens on the full frame and not on its first five rows (script B), so the repair must run before the loop.
35. fixed | Basis: under the square-root law a metaorder over $T$ days costs $\sigma\sqrt{T}\sqrt{Q/(VT)} = \sigma\sqrt{Q/V}$, independent of $T$ (Tóth et al. 2011); 63 bp a slice assumes full decay between days.

Counts: fixed 24, fixed differently 11, disputed 0.

Keys and slips changed: none. The only figure changed is the "412" in a `why` line (now 337, recomputed by the script and stated in the prose).

Hidden tests added (existing tests unchanged): l2 `screens[5]` tests 12 and 13, l2 `screens[8]` test 9, l8 `screens[4]` tests 8 and 9. Each was confirmed under Pyodide: model passes, starter fails, the named wrong program first fails it. `how` counts updated (13, 9, 9).

Checks updated: in `backtest-L1-3-concepts.py` the conditional checks for findings 3, 28, 31, 32 and 34 now also test the corrected sentences against the recomputation; the l12 convention check now reads the JSON with `£` unescaped (a script fault: `json.dumps` escaped it, so no fix could pass). `backtest_L1_3_mutants.py` targets now name the lines that carry each mistake, plus one mutant for test 13.

Gates at f007cd2:
- Concepts script with mutants (Pyodide): 505 checks, 0 failed, exit 0.
- `run-number-scripts --changed 4c1ac92`: 21 of 21 passed; `--only backtest` 7 of 7.
- Validator: 0 errors, 6,509 warnings, the same set as base 4c1ac92.
- Voice (35): 0 and 0.
- `grade-all --code --file`, every edited code file: 0 failures, except the known l8 `screens[7]` pytest widget (solution-fails, examples-fail: no numpy in node), unchanged and not edited.
- Playthrough of all 14 changed files (l1 to l12, homework-1, homework-2), desktop and `--mobile`: 28 runs, all passed, 0 browser relaunches. The l8 runs (13 checks each) play `screens[7]`, the pytest widget that cannot start under node, with its model solution in the browser: green, so that widget is checked there, not by grade-all.
