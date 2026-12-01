# Concept audit: backtest L1 to L3, round 2 (blind)

Blind commit: `3981fd4` (branch `audit-s15-backtest-r2`, base `claude/concept-audit-session-15-bo9h7d`). No earlier review, audit, ledger, author report or inbox of this course was opened before the first commit of this round. Earlier scripts were not read.

## Files read

All 18 files of levels 1 to 3, in full: `l1-one-bar-at-a-time`, `l2-data-layer`, `l3-signal-to-position`, `l4-accounting`, `review-1`, `homework-1`, `l5-next-open`, `l6-commissions-and-spread`, `l7-slippage`, `l8-catching-look-ahead`, `review-2`, `homework-2`, `l9-sharpe`, `l10-drawdown-calmar`, `l11-turnover`, `l12-benchmark`, `review-3`, `homework-3`. The course has no fluency file for these lessons. Stage 2 (`curriculum.json`, topic 2.3), so the full ledger applies.

## Sources

- Chan, *Quantitative Trading*, ch. 3 (backtesting: look-ahead bias, transaction costs).
- López de Prado, *Advances in Financial Machine Learning*, ch. 11 and 12 (dangers of backtesting).
- Sharpe (1994), "The Sharpe Ratio", *Journal of Portfolio Management* (excess-return definition).
- Lo (2002), "The Statistics of Sharpe Ratios", *Financial Analysts Journal* (iid standard error, autocorrelation and annualisation).
- Grinold and Kahn, *Active Portfolio Management*, ch. 5 (information ratio) and ch. 16 (transaction costs, turnover); Almgren, Thum, Hauptmann and Li (2005), "Direct Estimation of Equity Market Impact" (square-root impact).
- Harris, *Trading and Exchanges*, ch. 4 to 6 (orders, auctions) and ch. 21 (transaction cost measurement).
- Bacon, *Practical Portfolio Performance Measurement and Attribution*, ch. 3 to 6 (drawdown, Calmar, beta, alpha); Young (1991) for the Calmar ratio; Magdon-Ismail, Atiya, Pratap and Abu-Mostafa (2004), "On the Maximum Drawdown of a Brownian Motion"; Jensen (1968) for alpha.
- pandas reference for `rolling(center=True)`, `shift`, `pct_change`, `cummax`, `sort_index(kind="stable")`; NumPy reference for `np.round` (half to even), `np.allclose`, `np.busday_count`.

## Ledger and script

- Ledger: `docs/reports/audit-backtest-1-3-r2-ledger.md`, 2,971 rows: correct 2,964, wrong 3, imprecise 4 (two rows for finding 3), misleading 0, unverified 0.
- Script: `docs/reports/backtest-L1-3-concepts-r2.py`, 278 checks. Every check reads the JSON at its path. It exits 1 with 7 failing checks, which are findings 1 to 5 (findings 1 and 2 fail two checks each). Finding 6 is a reading of prose and has no check.
- Simulations in the script, all with fixed seeds: Lo's standard error and the tail below 0 (40,000 paths at 1, 3 and 4 years); the five-year maximum drawdown at a median of −12% (12,000 paths at three Sharpe levels); √12 against autocorrelated monthly returns (20,000 paths); beta of a random half-time holder (400 paths).
- Fresh seeds: the leak and honest Sharpes, the next-open fill, the lookback 1 to lookback 2 share ratio, the look-ahead verdicts and the capacity table were rerun on `make_bars(seed=1..40)`, and the capacity claim again on seeds 2302 to 2341.

## Verdict

| severity | serious | minor | total |
|---|---|---|---|
| wrong | 0 | 3 | 3 |
| imprecise | 0 | 3 | 3 |
| misleading | 0 | 0 | 0 |

No definition, method, convention or graded key in these three levels is wrong. Look-ahead, cost and annualisation conventions are stated and used consistently: decide at the close, fill at the next open; half the spread per fill; signal-day volume in the impact; √252 with the sample sd; the risk-free rate as 0, said in l9. Every quoted strategy figure reproduces on the lesson seed, and every claim that is not tied to the seed holds on fresh seeds. The three `wrong` are two feedback lines that their named mistake does not reach, and one line of a wrong option that misnames what `pct_change(-5)` returns. The fix-pass read of the round 1 fix found no `wrong`.

## What was checked

1. Every graded number, accept line and slip value was recomputed from the mistake its line names (ledger basis column; the `key` and `slip` checks of the script, the rest by hand).
2. Engine figures were rebuilt from the lessons' own code, executed from the JSON: l1 (337 bars), l5 (20.38, 0.82, 0.57, £221, the slider's eleven points), l6 (£495,327, £61,150, £1.37bn, 3.17 bp, the ten bars of screen 9), l7 (the six-row capacity table, the half of flips above a 10% cap), l8 (0.60 twice, 9.78, 1.218% and 1.228%, both tables), l9 (rules A and B), l10 (peak, trough, −23.1%, 346 bars), l11 (three lines, 3.33 bp, 0.97, the table at two constants), l12 (beta, alpha, information ratio, the eight-row table, 0.66 against 0.60).
3. Look-ahead: the engine reads `bars.iloc[: t + 1]`; fills use `orders.iloc[t - 1]` at `open[t]`; impact uses `vols[t - 1]`; `adv_shares` is shifted one bar; `drawdown` uses `cummax`. The homework repair that reads the next close says so and is run before the loop. A same-close fill passes `lookahead_check`, as l8 says.
4. Code widgets: `grade-all.mjs --code --strict-feedback` under Pyodide on the 14 code files other than l8 exits 0 (33 widgets), and on l8 with the pytest widget set aside. For the widgets with no authored mutants, 23 wrong programs were written for this round and run through the page grader on scratch copies: each first fails the test its `byKey` line names, except the two truncating programs in l3 (finding 1). The script replays the same programs natively with the widgets' own tests.
5. The l8 `screens[7]` pytest widget cannot run in node (Pyodide stops on `fsync`). It was replayed natively with the widget's own prelude, postlude and seven tests under pytest: the solution passes; the starter and a cut at the end first fail test 2, a cut outside the data test 1, a Sharpe threshold test 3, a second test on `engine` test 5, a merged function test 7. A missing or misnamed second function first fails test 5 (finding 2). Observation, not a finding: a test with one middle cut, or one that compares only the last target before the cut, passes all seven checks, since no hidden engine leaks late. The model solution's cuts (100, 200, 300) would not catch `late_engine` either, so no hidden test is proposed.
6. Cross-course pointers were opened and hold: micro l2, l6, l12; fin-ml l10 (turnover over n − 1 changes, 7.31 bp and 0.927, twice the expected cost); validation l9 (`centred_vs_trailing`) and l10; pytest l11 (0.25) and l12; git l10 and l12; plotting (negative drawdowns).
7. l5's 20.38 counts day 0 as a flat day with return 0. On the 1,259 defined returns alone it is 20.40. That is the course's own rule from l9 (every day the capital was committed), so it is passed as correct and noted here.

## Fix-pass read (round 1 fix)

Range `4c1ac92..8410189`, course folder only. One row per changed claim.

| site | claim | verdict | basis |
|---|---|---|---|
| l1 `screens[3].feedback.byKey.test-1` | a longer or shorter slice differs on the hand frame | correct | authored mutants `t + 2`, whole frame, `:t` first fail test 1 (page grader) |
| l1 `screens[5].feedback.byKey.test-1` | no shift, then `fillna(0)` | correct | mutants NaN, `shift(-1)`, `shift(1)` first fail test 1 |
| l1 `quiz[3].widget.options[2].why` | at most three bars, not 337 | correct | script `l1.q3.337`, `l1.q3.why` |
| l2 `screens[5].feedback.byKey.test-12`, `test-13` and `how` | an open above the high or below the low is missed by a close-only check | correct | mutants first fail tests 12 and 13; the two new hidden tests pass the solution |
| l2 `screens[8].feedback.byKey.test-1`, `test-9` and `how` | same file written; dates not passed on | correct | mutants first fail tests 1 and 9; `ranged_fetch(ticker)` returns all five years |
| l3 `screens[3].feedback.byKey.test-1` | first bar is 0, not NaN | correct | mutant first fails test 1 |
| l3 `screens[6].feedback.byKey.test-1` | a flip from +10,000 to −10,000 is −20,000 | correct | mutant first fails test 1 |
| l4 `screens[6].feedback.byKey.test-1` | signs in `cash -= qty * price + cost` | correct | mutants `abs(qty)` and `- cost` first fail test 1 |
| l5 `screens[5].feedback.byKey.test-1` | drop the last row's order | correct | both mutants first fail test 1 |
| l5 `screens[6].feedback.byKey.test-5` | book every trade through `pf.fill` | correct | mutant first fails test 5 |
| l7 `screens[8].prose` | at £10m a 10% cap would cut about half of the flips | correct | script `l7.s8.half`: 52% |
| l7 `screens[8].feedback.byKey.test-1` | signal-day volume, signed price move, fees | correct | three mutants first fail test 1 |
| l7 `screens[10].explain.text` | gone by £100k on these bars; 0.28 within noise | correct | script `l7.s10` rows; standard error about 0.45 over five years (Lo 2002) |
| l8 `screens[4].feedback.byKey.test-8`, `test-9` and `how` | padded leak needs the noisy form; one part in a million needs 1e-9 | correct | mutants first fail tests 8 and 9; both new hidden tests pass the solution |
| l8 `screens[5].explain.text` | neither end cut can catch a leak | correct | derivation; test 6 of screen 4 |
| l8 `quiz[2]` feedback and explain | an empty comparison catches nothing; engines stop on an empty frame | correct | script `l8.q2.empty` |
| l9 `screens[2].prose`, `summary.ideas[0]` | Sharpe is mean excess return over the sd of excess return; risk-free 0 here | correct | Sharpe (1994) |
| l9 `screens[8].prose` | Lo's standard error holds for independent, normal returns | correct | Lo (2002); script `l9.mc.se1`, `se3`, `se4` |
| l10 `screens[9].prose` | a flat curve also gets `math.inf` | correct | `calmar` returns inf when the drawdown is 0; the warning to screen is sound |
| l10 `screens[11].explain.text` | about half of such paths fall further; a cut 3 points below triggers on roughly one in four | correct | script `l10.s11.mc`: 0.20 to 0.28 at Sharpe 0.5 to 2 |
| l11 `screens[11].explain.text` | a loss by £1m on 39 of 40 fresh seeds; £10,000 from −0.90 to 1.23 | correct | script `l11.s11.fresh`: seeds 1 to 40 give exactly these; seeds 2302 to 2341 give 38 of 40 |
| l12 `screens[9].explain.text`, `screens[11].widget.options[3].why` | 0.66 on equity returns against 0.60 on the starting £1m | correct | script `l12.s11.gross`: 0.6582 and 0.6036 |
| homework-1 `items[0].feedback.byKey.test-2` | each bar is marked after its fill | correct | both mutants first fail test 2 |
| homework-1 `items[1].prose` | run the repair once before the loop: it reads the next close | correct | the solution uses `c.shift(-1)`; statement is accurate |
| homework-1 `items[8].feedback.byKey.test-1`, `test-2` | a target earns the next bar's return | correct | mutants first fail tests 1 and 2 |
| homework-2 `items[0].feedback.byKey.test-1` | impact as `q * (price - open)` on every fill | correct | mutants first fail test 1 |
| homework-2 `items[7].widget.model` | each slice priced as a fresh order; carried impact shrinks the saving | correct | Almgren et al. (2005): impact of a sliced order is not independent across slices |

Fix-pass `wrong`: 0.

## Findings

1. `l3-signal-to-position.json` | `screens[5].feedback.byKey.test-4` | wrong, minor | The line says "Round, do not truncate", but truncation never reaches it. | Replay through the page grader and script checks `mut.l3.s5.t4.astype` and `mut.l3.s5.t4.trunc`: `(s * max_units).astype(int)` and `np.trunc` first fail test 2 (−666.67 becomes −666), so the learner sees the generic line. Only `np.floor` first fails test 4. Ruling: a `test-N` line whose named mistake first fails another test is `wrong`. | Add `"test-2": "−0.66667 × 1,000 = −666.67 should be −667 shares. `astype(int)` alone cuts towards zero, so call `np.round` first."` and change test-4 to `"0.5 × 7 = 3.5 rounds to 4 here and 0.123 × 7 = 0.861 rounds to 1. Round to the nearest share, do not round down."` Add two mutants: `(s * max_units).astype(int)` at test 2 and `np.floor(s * max_units).astype(int)` at test 4.

2. `l8-catching-look-ahead.json` | `screens[7].feedback.byKey.test-7` | wrong, minor | "Write both test functions, each named `test_...`" is shown only when both checks sit in one function. A missing second function, or one not named `test_...`, first fails test 5. | Native pytest replay, script checks `mut.l8.s7.t7.missing` and `mut.l8.s7.t7.misnamed`: both first fail test 5, whose line says the second test "should check `engine_with_costs`". A learner whose `check_engine_with_costs` does check it is not told about the name. `mut.l8.s7.t7.merged` reaches test 7. | Change test-5 to `"A leaky engine with costs passed. Write a second test that checks `engine_with_costs`, and name it `test_...` so that pytest collects it."` and test-7 to `"Only one test was collected. Split the two checks into two functions, each named `test_...`."`

3. `l11-turnover.json` | `screens[4].widget.answer` and `screens[4].prose` | imprecise, minor | The key 12.6% takes turnover as 2 a day. Screens 2 and 3 have just taught that the entry from 0 counts and that the sum is divided by all the days. On the eight days drawn that gives 15/8 = 1.875 and 11.8%, which is outside the band and has no line. | Script check `l11.s4.convention`; the lesson's own `turnover([1, -1, 1, -1, 1, -1, 1, -1])` is 1.875. The key is right only for the long run, which the item does not say. | Append to the prose: `"Over a long run the first entry from 0 no longer matters, so take its turnover as 2 a day."` Add `{"id": "entry", "value": 0.1181, "tol": {"abs": 0.0006}}` to `wrong` with `"entry": "You counted the entry from 0 over the eight days drawn: 15 units in 8 days. Over a long run every day is a flip, so use 2 a day."`

4. `l10-drawdown-calmar.json` | `screens[4].explain.text` | imprecise, minor | "About eight years of growth to dig out of its worst hole" reads the ratio 0.2311/0.0302 = 7.6 as a recovery time. Recovering from −23.1% needs a gain of 30.1%, which takes ln(1.301)/ln(1.0302) = 8.8 years at that rate. | Script check `l10.s4.digout`. Screen 9 words the same number correctly ("its worst fall was nearly eight years of its growth"). | Replace the second sentence with `"Rule A grows 3% a year and once fell 23%: the fall cost nearly eight years of growth."`

5. `review-1.json` | `items[1].widget.options[2].why` | wrong, minor | "That is the future return, not the past one." `close.pct_change(-5)` is `close[t] / close[t+5] - 1`, the return measured back from the later bar. Its sign is the opposite of the next five bars' return. | Script check `rev1.vector.neg`: on `make_bars()` the sign matches the forward return on 0% of bars. pandas reference, `pct_change(periods)`. The forward return is `close.shift(-5) / close - 1`. The option is rightly a wrong option; only its reason misnames the quantity. | `"A negative period divides today's close by the close five bars ahead. That reads the future, which the loop cannot see."`

6. `l12-benchmark.json` | `screens[5].explain.text` | imprecise, minor | "The same trap appears when a net strategy is compared with a gross benchmark" names the direction that understates the strategy. The trap of this screen, and of `quiz[3]`, is the comparison that flatters it. | Derivation: costs lower a curve, so net strategy against gross benchmark lowers the strategy's lead; gross strategy against net benchmark raises it, which `quiz[3]` keys as the error. Bacon ch. 3 on like-for-like benchmarks. | Replace the last sentence with `"The same trap appears when a gross strategy is compared with a net benchmark, or a total-return strategy with a price-only index: compare like with like."`

## Overlap with earlier reads

Read after the blind commit `316caf4`: `docs/reviews/audit-backtest-1-3.md` (round 1, with its fix pass), `docs/reviews/review-backtest-1-2.md` and the level 3 part of `docs/reviews/review-backtest-3-4.md`.

| | count | which |
|---|---|---|
| Found by this audit only | 6 | findings 1 to 6 |
| Found by both | 0 | |
| Found by earlier reads only (conceptual, in scope) | 71 | audit round 1 findings 1 to 35 (all fixed); review-backtest-1-2, 24 findings, and review-backtest-3-4, 12 findings, as counted in round 1 (all fixed) |

Notes on the count.

- New `wrong`, no earlier read at the same site: 3 (findings 1, 2 and 5). The fix-pass read adds 0.
- Findings 1 and 2 are the class round 1 found twenty times (a `test-N` line its named mistake does not reach). Round 1 replayed mutants at both widgets and passed both lines. At l3 `screens[5]` no truncating program was run; at l8 `screens[7]` only the merged function was. Under the strict count they are new.
- Finding 5 sits in the item that review-backtest-1-2 finding 20 edited (`items[1].explain.text`); that finding was about naming an option by place, not about `pct_change(-5)`.
- Every round 1 fix in scope holds: the round 1 concepts script now exits 0, and the fix-pass read above has no `wrong`.

## Gates

At this audit's final commit; content unchanged from base `3981fd4`.

- Validator (`node tools/validate.mjs`): 0 errors, 6,509 warnings. `content/manifest.json` unchanged, not committed.
- Number scripts (`run-number-scripts.mjs --only backtest`): 7 of 7 passed, 0 new failures.
- This round's concepts script (`docs/reports/backtest-L1-3-concepts-r2.py`): exit 1, 278 checks, 7 failing, all of them findings 1 to 5. Each should pass once its finding is fixed.
- Round 1 concepts script (`docs/reports/backtest-L1-3-concepts.py`): exit 0, 505 checks, 0 failed.
- `grade-all.mjs --code --strict-feedback --file`:

| files | code widgets | result |
|---|---|---|
| l1 to l7, l9 to l12, homework-1, homework-2, homework-3 (14 files) | 33 | 0 failures |
| l8-catching-look-ahead | 2 | 2 failures at `screens[7]`: solution-fails, examples-fail (the pytest widget cannot start under node; known tool limit) |
| review-1, review-2, review-3 | 0 | 0 failures |

  The l8 `screens[4]` widget and its six mutants pass on a scratch copy with `screens[7]` set aside. The `screens[7]` solution passes all seven tests in the native pytest replay of the script, and the starter fails.
- Voice and playthrough: not run. This audit edits no content.

Inbox: 2 bullets appended blind under "Raised later (audit backtest r2)".

## Fix pass

Opus fixer, branch `fix-s15-backtest-r2` from base `1e223a9`; first fix commit `de5f071`. Each finding was checked by my own run or derivation before it was applied.

1. fixed differently | True as stated. Basis: page grader under Pyodide (`grade-all --strict-feedback` on a scratch copy that pinned the `astype(int)` mutant to test 4 reported "first fails test 2, not 4") and the native replay: `astype(int)`, `np.trunc` and `np.ceil` first fail test 2 (−666.67 gives −666, 333.33 gives 334); only `np.floor` reaches test 4. New `test-2`: "333.33 should be 333 shares and −666.67 should be −667: round to the nearest share. `astype(int)` alone cuts towards zero, so call `np.round` first." It departs from the auditor's text so that rounding up (`np.ceil`), which also lands on test 2, is answered too. `test-4` ends "Round to the nearest share, do not round down." Mutants added to the widget: no cap (test 1), `astype(int)` (test 2), `np.floor` (test 4).
2. fixed | True as stated. Basis: native pytest replay with the widget's own prelude, postlude and seven tests (`backtest_L1_3_pytest_harness.py` and the r2 subprocess replay): a missing second function and one named `check_engine_with_costs` both first fail test 5; both checks merged into one function first fail test 7. Auditor's text applied to `test-5` and `test-7`.
3. fixed differently | True as stated. Basis: the eight days drawn trade 1 + 7 × 2 = 15 units, turnover 15/8 = 1.875, drag 1.875 × 252 × 0.00025 = 0.118125 (11.8%), outside 0.126 ± 0.001; the lesson's `turnover` gives 1.875. The prose now ends "Take a long run, where the entry from 0 no longer matters.", which states the reading without giving the turnover away (the nudge asks for it). New slip `entry` 0.1181 ± 0.0006 with the line "You counted the entry from 0 over the eight days drawn: 15 units in 8 days. Over a long run every day is a flip of 2."
4. fixed differently | True as stated. Basis: CAGR 0.03024 and maximum drawdown −23.11%; |MDD|/CAGR = 7.64, but climbing back needs 1/0.7689 − 1 = 30.06%, which takes ln(1.3006)/ln(1.03024) = 8.82 years. The auditor's "the fall cost nearly eight years of growth" still reads as a time, and in compound terms a 23% fall undoes 8.8 years of 3% growth, so the sentence now gives the recovery itself: "Rule A grows 3% a year and once fell 23%: climbing back needs a 30% gain, nearly nine years of its growth."
5. fixed differently | True as stated. Basis: pandas 2.2.3, `pct_change(periods=-5)` is `x / x.shift(-5) - 1`, so at day t it is (p_t − p_{t+5}) / p_{t+5}: the return from day t+5 back to day t (checked on `make_bars()` against that formula to 1e-12, and on a hand series). With f = p_{t+5}/p_t − 1 the forward five-day return the item means, it equals −f/(1 + f): not the forward return, opposite in sign on every bar where f ≠ 0 (agreement 0.0%) and different in size by 1/(1 + f). The option is still rightly wrong, since it reads close[t+5]. New `why`: "`pct_change(-5)` is today's close over the close five bars ahead, minus 1. That reads the future, which the loop cannot see, and its sign is opposite to the coming return."
6. fixed | True as stated. Basis: costs lower a curve, so a net strategy against a gross benchmark understates the strategy's lead, while a gross strategy against a net benchmark flatters it (the error `quiz[3]` keys); a total-return strategy against a price-only index is flattered by the dividend yield. Auditor's text applied.

Keys and slips: no key changed. One slip added, l11 `screens[4]` `wrong` `entry` = 0.1181, computed twice (15/8 × 252 × 2.5e-4 = 0.118125 by hand; the round 1 script's slip list and the r2 check `l11.s4.convention` from the lesson's `turnover`). The l3 `screens[5]` test-2 figures (333, −667) are the hidden test's own expectation.

Tests: no hidden test added; every named mistake was already caught, only routed to the wrong line. Mutants added: 3 at l3 `screens[5]`.

Checks updated to read the JSON: r2 script `mut.l3.s5.t2.astype` and `.t2.trunc` (now target test 2), `mut.l8.s7.t5.missing` and `.t5.misnamed` (target test 5), `l10.s4.digout` and `l11.s4.convention` (read the sentence, the prose and the new slip), new `rev1.vector.neg.def`, `rev1.vector.neg.sign`, `mut.l8.s7.starter`, `mut.l8.s7.t5.names`. Round 1 script: the l11 slip list adds the eight-day figure; `backtest_L1_3_mutants.py` `l3s5-trunc` moves from `info2` to target 2.

Replay of every `byKey.test-N` line. An inventory of the course finds 66 lines in 23 code widgets, each with at least one wrong program. `grade-all --code --strict-feedback` under Pyodide: the 17 files other than l8 exit 0 (45 Python widgets; feedback checks ran on every widget with mutants); l8 on a scratch copy with `screens[7]` removed, 0 failures (`screens[4]` and its six mutants); the full l8 file fails only at `screens[7]` (solution-fails, examples-fail: the Pyodide `fd` error, known tool limit). The widgets without authored mutants (l2 `screens[2]`, l7 `screens[7]`, homework-1 `items[1]`, homework-2 `items[1]` and `items[9]`) are replayed by the round 1 script's mutants through the page grader under Pyodide and natively by the r2 script. The l8 `screens[7]` pytest widget was checked in a native pytest harness (round 1 harness and the r2 replay: solution passes, starter fails, each line's mistake first fails its test) and its solution in the browser playthrough. Observation, not a finding: in homework-1 `items[1]`, `sort_index()` without `kind="stable"` passes all ten tests, since the 12-row frame sorts stably either way; `test-4` gives the stable sort as advice, not as the mistake it names.

Gates at `de5f071`:

- Concepts: `backtest-L1-3-concepts-r2.py` exit 0, 282 checks, 0 failed; `backtest-L1-3-concepts.py` (with its Pyodide mutants and pytest harness) exit 0, 506 checks, 0 failed.
- Number scripts: `--changed 1e223a9` 21 of 21 passed, 0 new failures; `--only backtest` 7 of 7 passed.
- Validator: 0 errors, 6,504 warnings (`content/manifest.json` not committed).
- Voice (`voice-scan.py 35`): 0 explanations over three sentences, 0 sentences over 35 words.
- `grade-all --code --strict-feedback`: as in the replay paragraph above (17 files 0 failures; l8 only the known `screens[7]` pytest limit).
- Playthrough, desktop and `--mobile`: l3, l8 (its `screens[7]` pytest solution runs in the browser), l10, l11, l12 and the review-1 set all pass (12 runs).

Fix-pass `wrong` count for the convergence log: 3 fixed (findings 1, 2, 5); disputed 0.
