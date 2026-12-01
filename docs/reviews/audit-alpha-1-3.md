# Concept audit: alpha (Alpha Signal Research), levels 1 to 3, round 1 (blind)

Blind commit: `8585b9b`. Branch `audit-s15-alpha-1-3`. Stage 2 code course (topic 2.3), full ledger. No earlier review, audit, ledger, author report or inbox was opened before the ledger and findings below were written.

## Files read

All 18 content files of levels 1 to 3, every string: `l1-choosing-a-universe`, `l2-splits-and-dividends`, `l3-including-the-dead`, `l4-returns-panel`, `review-1`, `homework-1`, `l5-momentum-signal`, `l6-reversal-signal`, `l7-ranks-and-z`, `l8-neutralising`, `review-2`, `homework-2`, `l9-information-coefficient`, `l10-decay`, `l11-quintiles`, `l12-combining`, `review-3`, `homework-3`, plus `course.json` (levels, requires). The course has no problem sets or fluency files for these levels.

## Sources

- Grinold and Kahn, *Active Portfolio Management*, 2nd ed.: ch. 3 (residual return), ch. 6 (fundamental law, IR = IC √breadth), ch. 10 and 11 (forecasting, combining signals).
- Tulchinsky et al., *Finding Alphas*: ch. 5 and 6 (data and universe, look-ahead), ch. 11 (quantile tests).
- López de Prado, *Advances in Financial Machine Learning*: ch. 11 and 12 (backtest dangers, selection on the scoring sample).
- Fama and French (1993), portfolio sorts with breakpoints from each date. Jegadeesh and Titman (1993), momentum. Jegadeesh (1990) and Lehmann (1990), short-term reversal. Roll (1984), bid-ask bounce. Shumway (1997), delisting returns. Newey and West (1987), Bartlett kernel. Hansen and Hodrick (1980), overlapping observations. Greene, *Econometric Analysis*, ch. 3 (least squares residuals).
- Derivations where a row needs one: telescoping log sum, AR(1) half-life and lagged covariance, variance of an overlapping mean, IC of a weighted sum, the bound (n − 1)/√n on a sample z-score.
- Simulation: `docs/reports/alpha-L1-3-concepts.py`.

## Ledger and script

Ledger `docs/reports/audit-alpha-1-3-ledger.md`: 3,100 rows. Correct 3,050, wrong 32, imprecise 16, misleading 2, unverified 0. Every non-correct row belongs to one of the 18 findings below.

Script `docs/reports/alpha-L1-3-concepts.py` (reads the JSON, runs the lessons' own solutions): 122 checks, 44 fail, exit 1. Every failure is a finding.

| part | what | checks | fail |
|---|---|---|---|
| A | deterministic reads and the lesson's seed 2310 | 25 | 11 |
| B | Monte Carlo on fresh seeds 1 to 60, fixed | 20 | 8 |
| C | 88 mutants through the page grader under Pyodide (`tools/code-runner.mjs`, with `--local-cdn`), all 32 code widgets | 77 | 25 |

## Verdict

Not converged: 12 `wrong`, all new by definition in round 1 before the overlap read (see the overlap section for the strict count).

| severity | serious | minor | total |
|---|---|---|---|
| wrong | 2 | 10 | 12 |
| imprecise | 0 | 5 | 5 |
| misleading | 0 | 1 | 1 |
| total | 2 | 16 | 18 |

The mathematics of the three levels is sound: the split and dividend identity, the survivorship formula, forward-return alignment, the rank IC, the t statistic and its overlap inflation, the fundamental law, the √h rule and the mix formula all check out, by hand and on fresh seeds. The two serious findings are single-seed results taught as rules. Eight of the minor `wrong` findings are code feedback lines that the first failing test can never reach.

## What was checked

- Every graded key, accept line and slip value recomputed from the mistake its line names (one slip does not follow from its line: finding 16).
- Conventions: simple returns across shares and log sums over time; forward return over t + 1 to t + h; sample sd (`ddof=1`) for z-scores and IC sd; Spearman for the IC and why; 252, 52 and 12 periods a year; ex-date total return; NaN for no previous close. All stated where first used and consistent across the levels.
- Every keyed or explained claim about a signal on the panel, on the lesson's seed and on fresh seeds 1 to 60. Holding on fresh seeds: skipping the month helps momentum (72% of seeds, mean gain 0.003), the 5-day look-back is best of 1, 5 and 21 (above 90%), momentum's IC/√h is flat (0.0047, 0.0046, 0.0047, 0.0041), reversal's 63-day IC is spent, momentum and reversal are near uncorrelated (|ρ| below 0.05 on every seed), the mix formula matches measured mixes, survivors flatter both fifths, a shared day fakes a strong IC, a per-share z-score pushes the IC up, the beta tilt follows the market, daily dates inflate t by about √21 (median 4.7). Not holding: findings 1, 2 and 14.
- Code widgets: solution passes, starter fails (gates). 88 wrong programs run through the page grader. 19 `byKey.test-N` lines in eight widgets are never reached by the mistake they name (findings 5 to 12). Five wrong programs pass every hidden test (finding 18). The other 35 classic wrong programs (negative shift, no skip, raw sum instead of z-scores, Pearson for Spearman, overlapping dates, pooled cut points, weight chosen on the scoring period, missing kernel weights) are all refused.
- Course pointers: fin-ml's percentile rank (rank − 1)/(n − 1) is in `fin-ml/l7-ranking-across-stocks`; survivorship is in validation level 3 (`l11-dead-companies`); homework 2 does build `rolling_beta` with a spy. All correct.

## Fix-pass read (round 0 fix)

Round 1: there is no previous fix. Skipped as instructed.

## Findings

1. `l8-neutralising.json` | `screens[7].widget.options[0].text` (key), `screens[7].widget.options[2].why`, `screens[7].hints[2]`, `screens[7].explain.text`, `screens[9].widget.options[0].text` (key), `screens[9].widget.options[1].why`, `screens[9].hints[2]`, `screens[9].feedback.correct`, `screens[9].explain.text` | wrong, serious | The lesson keys "the IC falls a little after neutralising" and teaches "neutralising trades IC for a cleaner bet: here a fifth of it". On the panel's own design that is one seed's luck: sector and market returns are i.i.d., so the tilts carry no expected IC. The option marked wrong, "It rises, since noise was removed", is the commoner outcome. Homework 2 (`h-cost-of-neutral`) already says the lost IC is luck, so the lesson and its homework disagree. | Concepts B1 to B3: on fresh seeds 1 to 60 the neutral IC is below the raw IC on 42% and above on 58%; mean change +0.0013 (se 0.0010). Seed 2310 gives −0.007, about one sd below the mean. Basis: removing a component of the signal that is uncorrelated with future returns cannot lower the expected IC (Grinold and Kahn ch. 3 and 10). | Needs more than a sentence; rewrite screens 7 and 9 as follows. Screen 7: `title` "What neutralising does to the IC"; `question` "What happened to the IC after neutralising for beta and sector, and why?"; `options[0].text` "It fell a little, to about 0.025, by luck: the removed parts carry no planted edge"; `options[2].why` "On other seeds it often does: 58% of 60 fresh seeds. On this one the removed parts had scored by luck, so the IC fell."; `hints[2]` "Most of the IC stays. The removed parts carry no edge here, so the change is luck either way."; `feedback.correct` "Correct. It fell to 0.0255 here, by luck: on fresh seeds it rises slightly more often than it falls."; `explain.text` "Sector demeaning gives 0.0252 and the full neutralisation 0.0255, against 0.0325 raw, with t 2.52. The neutral signal still correlates 0.93 with the raw one. The lost fifth was luck: on 60 fresh seeds the neutral IC is higher on 58% and lower on 42%." Screen 9: `options[0].text` "Beta and sector exposures near zero; the IC moves a little, either way"; `options[1].why` "The exposures go, but the IC moves: here it fell from 0.0325 to 0.0255, and on other seeds it rises."; `hints[2]` "Those exposures go to about zero; on this seed the IC dropped by a fifth, by luck."; `feedback.correct` "Correct. Neutral to what we regressed on; the IC moved by luck, not by rule."; `explain.text` "Residual scores carry no beta or sector tilt, so a book built from them has small exposures to both. Size or value would need their own columns. We neutralise for a cleaner bet; the fifth of IC lost here was luck, and other seeds gain."

2. `l10-decay.json` | `screens[2].explain.text`, `screens[1].explain.text`, `screens[9].prose`; `l12-combining.json` `screens[7].hints[1].text` | wrong, serious | "The measured IC halved sooner, within two days, so the planted rate and the signal's decay are related but not the same." The lagged IC of a signal built on an AR(1) component decays at the planted rate: Cov(−(u_{t−k} − u_{t−k−5}), u_{t+5} − u_t) is proportional to 0.8^k. The two-day halving is seed 2310's noise, yet it is carried as a fact into the transfer screen and into lesson 12. | Concepts B6 to B9: on fresh seeds 1 to 60 the lagged IC is below half its lag-0 value by lag 2 on 13% of seeds. Mean ratios at lags 1 to 4 are 0.78, 0.60, 0.47, 0.37 against 0.8^k = 0.80, 0.64, 0.51, 0.41: it halves at about lag 3, the planted 3.1 days. | `l10 screens[2].explain.text`: "$0.8^k = 0.5$ gives $k = \ln 0.5/\ln 0.8 = 3.11$ days: the planted component's half-life. On this seed the measured IC halved within two days; on 60 fresh seeds it halves at about lag 3, as planted. One panel's lagged ICs are noisy, so read a half-life from several lags." `l10 screens[1].explain.text`, second sentence: "On this panel a reversal signal two days old has lost over half its information." `l10 screens[9].prose`: replace "and it halves within two days" with "and on this panel it halves within two days". `l12 screens[7].hints[1].text`: "Reversal's edge halves in about three days; a monthly date holds it for 21."

3. `l1-choosing-a-universe.json` | `screens[2].canvas.params.rows[0][2]`, `[1][2]`, `[3][2]`, `[4][2]` | wrong, minor | The table prints 87 days traded for A, B, D and E on 3 May 2019. 3 May is row 87 of `toy_panel()`, the 88th trading day (the hidden tests read `iloc[87]`). C's 58 is right, so the column mixes two counts. | Concepts A1. `pd.bdate_range("2019-01-02", periods=120)`: 22 days in January, 20 in February, 21 in March, 22 in April, then 1 to 3 May. | Set the four cells to `88`.

4. `review-3.json` | `items[5].explain.text`, `items[5].widget.options[1].text` | wrong, minor | The item is a decile study, but the explanation says "Every bucket then holds a fifth of that date's shares" and the option speaks of the whole sample's "quintiles". | Concepts A7, A8. Ten buckets hold a tenth each. | `explain.text`, second sentence: "Every bucket then holds a tenth of that date's shares, whatever the market did." `options[1].text`: "Use the whole sample's median instead of its deciles".

5. `l1-choosing-a-universe.json` | `screens[6].feedback.byKey.test-6`, `test-7` | wrong, minor | Neither line is ever shown for the mistake it names. Dropping the listed test passes every hidden test (an unlisted day has NaN volume, so the count already fails). Every look-ahead program first fails test 1 or 2. | Concepts part C: `l1s6-nolisted` passes; `l1s6-ahead-tail` and `l1s6-ahead-centre` first fail test 1; `l1s6-ahead-wholemean` first fails test 2. Ruling of session 14. | Delete `test-6` and `test-7`. `test-1`: "On 25 March 2019 the answer is empty: no share has 60 days of volume yet. Read only rows up to `date`, and require `vol.count() == window`." Add `test-2`: "On 26 March only A and D pass. Average the 60 rows that end on `date`, not the whole sample."

6. `l1-choosing-a-universe.json` | `screens[7].feedback.byKey.test-4`, `test-5`, `test-8` | wrong, minor | A whole-sample mean, a centred window and `min_periods=1` all first fail test 1, which reads rows 58 and 59. The three lines are dead. | Concepts part C: five mutants, all first fail test 1. | Delete the three lines. Add `test-1`: "Row 58 should be empty and row 59 should hold A and D. Use `rolling(window, min_periods=window)`: a whole-sample mean or a centred window reads ahead."

7. `l2-splits-and-dividends.json` | `screens[6].feedback.byKey.test-5` | wrong, minor | A value on a share's first listed day first fails test 1 (a 0 for NaN) or test 4 (a back-filled price), never test 5. | Concepts part C: `l2s6-firstday-zero` first fails test 1, `l2s6-bfill` test 4. | Delete `test-5`. Add `test-1`: "Day 1 has no previous close, so its return is NaN, not 0." Add `test-4`: "On `small`, a share's first listed day has no previous close. Leave it NaN, and do not fill prices backwards."

8. `l3-including-the-dead.json` | `screens[7].feedback.byKey.test-2` | wrong, minor | Counting a late listing as a death first fails test 1, whose line already says "C is a late listing, not a death". | Concepts part C: `l3s7-late-as-death` first fails test 1. | Delete `test-2`.

9. `l4-returns-panel.json` | `screens[6].feedback.byKey.test-7`, `test-8` | wrong, minor | A window that starts on day t first fails test 1 (h = 1), and a missing or short tail first fails test 2 (h = 5). The spy line and the tail line are never shown, so the lesson's key property gets only the generic line. | Concepts part C: four mutants. | Delete both. Add `test-1`: "With $h = 1$, row $t$ holds day $t + 1$'s return, not day $t$'s. Start the loop at `k = 1`." Add `test-2`: "With $h = 5$ only days 1 and 2 have five later days. Blank the last $h$ rows."

10. `homework-1.json` | `items[0].feedback.byKey.test-2`, `test-6` | wrong, minor | Test 1 compares the whole hand table, so a dropped last day and a missing shift both fail it first. | Concepts part C: three mutants, all first fail test 1. | Delete both. Add `test-1`: "Check the table. A return on day $t$ is kept only if the share was in the universe at $t - 1$: shift the mask one day forward. C's −80% last day stays."

11. `homework-1.json` | `items[7].feedback.byKey.test-3`, `test-4`, `test-5`, `test-6`, `test-7` | wrong, minor | Tests 1 and 2 read the first day of each list and then every day, so the five named mistakes fail there first. Only the `test-8` and `test-12` lines are reachable. | Concepts part C: review-day start and unlisted share first fail test 2; partial window, ranking on shares and two look-ahead programs first fail test 1. | Delete the five lines. Add `test-1`: "Test 1 reads the first day of each list. Rank on £ volume, close times shares, over a full window ending on the review day, and use no later day." Add `test-2`: "Test 2 reads every day. A list starts the day after its review, and a share that is no longer listed drops out at once."

12. `homework-2.json` | `items[7].feedback.byKey.test-4`, `test-5`, `test-6`, `test-7` | wrong, minor | Test 2 compares the whole frame, so no skip, a share with no price, a window one month early and a look-ahead all fail it first. Only `test-8` is reachable. | Concepts part C: four mutants, all first fail test 2. | Delete the four lines. Add `test-2`: "Test 2 reads every month. The window runs from `lookback` to `skip` months back, a share with no price at $t$ has no score, and nothing after $t$ is used."

13. `l10-decay.json` | `screens[5].question`, `widget.accept`, `feedback.correct`, `explain.text` | imprecise, minor | "At most how many non-overlapping 63-day dates fit in 1,260 days? 20." `iloc[::63]` has 20 rows, but the last has no 63-day forward return, so at most 19 carry an IC. The explanation half says so ("the last date has no full 63-day return") while keeping 20 as the count. | Concepts A6: 19 of the 20 rows have a return under the course's `forward_returns`. Momentum's 15 is 19 less the four rows before day 220. | `question`: "How many dates 63 rows apart does a 1,260-row panel hold?" `accept`: "20: $1260/63 = 20$ rows of `iloc[::63]`; the last has no 63-day return." `feedback.correct`: "20 dates, 19 with a full 63-day return; momentum gets 15 of them." `explain.text`: "$1260/63 = 20$ dates, and the last has no full 63-day return, so at most 19 carry an IC. Momentum gets 15, because its signal needs 220 days of history. A t statistic on 15 dates is fragile, so long horizons need long histories."

14. `l11-quintiles.json` | `screens[7].explain.text` | imprecise, minor | "the top bucket fills with ordinary shares and the spread shrinks" reads as a rule. The look-ahead and the bucket swing are real on every seed; the lower Sharpe is not. | Concepts B12: whole-sample cut points give a lower spread Sharpe on 47% of 60 fresh seeds (mean change −0.02, se 0.06). The top bucket swings from 4 to 101 shares on average. | "Cut points from all 47 months contain values nobody knew in December 2019: look-ahead in the breakpoints. They also let the bucket sizes follow the market: in strong years most shares clear the top cut. On this seed the Sharpe fell to 1.10; on fresh seeds it falls only about half the time, so the fault is the look-ahead, not a predictable loss."

15. `homework-3.json` | `items[5].explain.text`, `items[1].explain.text` | imprecise, minor | "t = 3.38, close to the 2.76 from 47 monthly dates" and "The Newey-West t in this homework measures the same correction directly." With L = h − 1 Bartlett lags the estimated variance is two thirds of the true overlap variance, so the t stays 1.22 times too large: 3.38/2.76 = 1.22 exactly. The aloud item in the same file says this; these two lines do not. | Concepts A13, A14: (1 + 2 Σ (1 − k/21)²)/21 = 0.67. Newey and West (1987). | `items[5].explain.text`: "With 20 lags, momentum's 1,019 daily ICs give $t = 3.38$, far from the naive 12.62 but still above the 2.76 from 47 monthly dates. The weights $1 - k/(L+1)$ shrink the far lags, so 20 lags leave the standard error about a fifth too small. With 0 lags the formula divides by $n$, not $n - 1$, so the five-date t is 1.98, not 1.77." `items[1].explain.text`, last sentence: "The Newey-West t in this homework makes most of the same correction from the data."

16. `l9-information-coefficient.json` | `quiz[0].feedback.byKey.half` | misleading, minor | The slip 0.9 is 1 − 3 × 4/120, a 3 in place of the 6. No wrong denominator gives 0.9, but the line says "Check the denominator". | Concepts A9: n³, n(n² + 1), n² − 1, n(n − 1) and others give 0.808, 0.815, 0, −0.2. | "You used 3 in place of 6: $1 - 3 \times 4/120 = 0.9$. The formula is $1 - 6\sum d^2/(n(n^2 - 1))$."

17. `l2-splits-and-dividends.json` | `screens[9].canvas.params.lines[0]` | imprecise, minor | `yf.download("XYZ", auto_adjust=False)` returns no "Dividends" column, so the next line's `df["Dividends"]` raises a KeyError. The column needs `actions=True`. | yfinance documentation, `download(..., actions=False)` by default. Concepts A15. | `>>> df = yf.download("XYZ", auto_adjust=False, actions=True)`

18. `l5-momentum-signal.json` `screens[4].widget.tests`; `l9-information-coefficient.json` `screens[3].widget.tests`, `screens[5].widget.tests`; `l11-quintiles.json` `screens[3].widget.tests`, `screens[6].widget.tests` | imprecise, minor | Five rules the lessons state and later key on are not tested, so a wrong program passes: a dead share keeps its momentum; a date with exactly `min_shares` shares is skipped; an IC of 0 counts as a hit; a date with exactly q shares is skipped; a flat step counts as a rise. | Concepts part C: the five mutants pass every hidden test. Each proposed test was run: the model solution passes and the wrong program fails; the starters already fail. | Add one hidden test to each widget, at the end (existing tests unchanged). l5 s4: setup `r = pd.DataFrame({'A': [0.01] * 260, 'B': [0.01] * 250 + [np.nan] * 10}, index=pd.bdate_range('2020-01-01', periods=260))`, call `bool(np.isnan(momentum_12_1(r)['B'].iloc[-1]))`, expect `True`. l9 s3: call `len(rank_ic(sig2, fwd2, 6))`, expect `2`. l9 s5: call `ic_summary(pd.Series([0.02, 0.0, -0.01, 0.03]), 12)['hit']`, expect `0.5`. l11 s3: call `len(quantile_returns(qsig.iloc[:, :5], qfwd.iloc[:, :5]))`, expect `1`. l11 s6: setup `qf = pd.DataFrame([[0.0, 0.01, 0.01, 0.02, 0.03], [0.0, 0.01, 0.01, 0.02, 0.04]], columns=[1, 2, 3, 4, 5])`, call `spread_stats(qf)['monotone']`, expect `False`. Update each `how` count by one.

Note for the fixer on findings 5 to 12: existing tests cannot be reordered, so the fix moves each line to the test its mistake first fails. Where a deleted line's wording is still wanted, it is folded into the new line.

## Overlap with earlier reads

Read only after the blind commit `42a5407`: `docs/reviews/review-alpha-1-2.md` (second reader, levels 1 and 2, 25 findings, fix pass applied) and `docs/reviews/review-alpha-3-4.md` (second reader, levels 3 and 4, 36 findings, fix pass applied). No earlier audit, ledger or delta audit covers alpha. Conceptual findings only (wrong, imprecise, misleading) in the level 1 to 3 files:

| found by | count | which |
|---|---|---|
| this audit only | 18 | findings 1 to 18 |
| earlier reads only | 26 | review-alpha-1-2 findings 1 to 16 (12 wrong, 4 misleading); review-alpha-3-4 findings 1, 2, 12 (wrong) and 14 to 20 (misleading). All were fixed before the base commit, so a blind read of the base could not see them. |
| both | 0 | |

Strict count: all 12 `wrong` findings are new, 2 serious and 10 minor. No earlier read named the same defect at the same site.

Three sites were touched by an earlier read for a different defect:

- Finding 3 (`l1 screens[2]` table, 87 days): review-alpha-1-2 finding 13 corrected `byKey.r2` on the same screen and wrote "3 May is row 87", but passed the 87 in the table.
- Finding 4 (`review-3 items[5]`): written by an earlier fix. Review-alpha-3-4 finding 25 turned the item into a decile study and changed the prose and one option; the explanation and option 1 kept "a fifth" and "quintiles".
- Finding 14 (`l11 screens[7].explain.text`): review-alpha-3-4 finding 15 removed "market-timing bet" there, and its fix wrote that whole-sample cuts "dilute the spread" from the one seed.

Finding 2 was also relied on by an earlier fix: review-alpha-3-4 fix 19 cites "l10 shows reversal halves in two days" as its basis.

## Gates

| gate | command | result |
|---|---|---|
| validator | `node tools/validate.mjs` | 0 errors, 6,503 warnings |
| number scripts | `node tools/run-number-scripts.mjs --python <venv> --only alpha` | 8 of 8 passed, exit 0 |
| concepts script, this round | `python docs/reports/alpha-L1-3-concepts.py --local-cdn <pkgs>` | 122 checks, 44 fail (A 11, B 8, C 25), exit 1; every failure is a finding above |
| earlier concepts scripts | none exist for alpha | not applicable |
| code widgets | `node tools/grade-all.mjs --local-cdn <pkgs> --code --file <each of the 18 files>` | 175 widgets and 32 Python code widgets, 0 failures, exit 0 |

No content was edited, so no voice scan or playthrough was due. Inbox: 2 bullets appended blind under "Raised later (audit alpha 1-3 r1)".

## Fix pass

Fixer: Opus, branch `fix-s15-alpha-1-3`, base `45832e0`. Own runs in the round folder `rounds/alpha-1-3-fix` (fresh seeds 101 to 300, independent of the audit's 1 to 60; every wrong program replayed through the page grader under Pyodide).

1. fixed differently. Basis: `make_panel` draws sector and market returns i.i.d. by day, so a past-return tilt carries no expected IC (Grinold and Kahn ch. 3). My run with l8's own convention (summed-log 21-day return, 47 month-ends) reproduces 0.0325, 0.0252, 0.0255 on seed 2310; on seeds 101 to 300 the neutral IC is below the raw one on 50.5% and above on 49.5%, mean change −0.0006 (se 0.0006). True as stated: the keyed fall is one seed's luck. I state no percentage ("about as often", checked by B1b on seeds 1 to 60). The key now teaches the mechanism instead of this seed's direction, and the old claim becomes a distractor. Screens rewritten: l8 `screens[7]` (title "What neutralising does to the IC"; question adds "and why"; key `most` "It moves a little, up or down by luck, and the signal keeps most of its order"; `up` text and why; new option `fifth` "It falls by about a fifth on any panel, since the tilts carry part of the edge"; `hints[2]`; `feedback.correct`; `explain.text`) and `screens[9]` (key `near0` "Beta and sector exposures near zero; the IC may go either way"; `options[1].why`; `hints[2]`; `feedback.correct`; last sentence of `explain.text`). Homework 2 `h-cost-of-neutral` already calls the lost IC luck and the summary line is seed-labelled; both unchanged.
2. fixed. Basis: Cov(−(u_{t−k} − u_{t−k−5}), u_{t+5} − u_t) = σ²·0.8^k·(1 − 0.8^5)², so the lagged IC decays at the planted 0.8 a day. Seeds 101 to 300: mean lagged-IC ratio at lags 1 to 5 is 0.78, 0.61, 0.47, 0.35, 0.27 (0.8^k: 0.80, 0.64, 0.51, 0.41, 0.33); half is reached by lag 2 on 13% of seeds, by lag 3 on 65%, median lag 3. Screens: l10 `screens[1].explain.text` ("On this panel a reversal signal two days old ..."), `screens[2].explain.text` (seed 2310 halved within two days; fresh seeds halve at about lag 3, as planted; read decay from several lags and samples), `screens[9].prose` ("on this panel it halves within two days"), l12 `screens[7].hints[1].text` ("Reversal's edge halves in about three days"). The l12 `screens[8]` text from review-alpha-3-4 fix 19 does not depend on two days and stands.
3. fixed. Basis: business days from 2 January 2019 are 22 + 20 + 21 + 22 + 3 = 88 to 3 May inclusive; C from row 30 has 58. Four cells set to 88.
4. fixed. Ten buckets hold a tenth each; option 1 now says deciles.
5. fixed. Replay: no count check, the whole-sample tail, and a window ending one day late first fail test 1; the whole-sample mean first fails test 2. Dropping the listed check passes every test because `daily_volume_gbp` is NaN on unlisted days, so the count check already removes D: the line names no mistake a test can show. `test-6`, `test-7` deleted; `test-1` widened and `test-2` added (audit text).
6. fixed. Whole-sample mean, centred window and `min_periods=1` first fail test 1; a 0/1 mask first fails test 2. `test-4`, `test-5`, `test-8` deleted; `test-1` added (audit text).
7. fixed differently. 0 on the first day first fails test 1, back-filled prices test 4; no split factor, no dividend and a split that divides also first fail test 1, so `test-1` names both the NaN first day and the formula $1 + R = \text{split} \times (P_t + D_t)/P_{t-1}$. `test-5` deleted, `test-4` added.
8. fixed. A late listing counted as a death and the wrong-day return both first fail test 1, whose line covers them. `test-2` deleted.
9. fixed differently. A window starting on day t first fails test 1; no blank tail, a short tail and added (not compounded) returns first fail test 2, so `test-2` says "compound the five later returns" and "only rows 0 and 1" (rows, not days). `test-7`, `test-8` deleted.
10. fixed. No shift, `shift(-1)` and a dropped last listed day first fail test 1. `test-2`, `test-6` deleted; `test-1` added (own wording, `shift(1)` named).
11. fixed differently. Ranking on shares, a partial window and a centred window first fail test 1; a list applied from the review day and a dead share kept first fail test 2. Ranking on the close alone first fails test 6, so `test-6` is kept and reworded ("not on the close: A has the highest price, but D and then E trade the most £"); `test-3`, `test-4`, `test-5`, `test-7` deleted; `test-1`, `test-2` added.
12. fixed differently. No skip, no listed check, a window one month early and a look-ahead first fail test 2; raw ranks, ranks down the dates and a reversed rank first fail test 1. `test-4` to `test-7` deleted; `test-2` and `test-1` added. `docs/reports/alpha-2-perf-numbers.py` asserted the old lines: updated (not deleted) to check that each named slip first fails its line's test and that test-4 to test-7 lines are absent.
13. fixed. `iloc[::63]` on 1,260 rows gives rows 0 to 1197; row 1197 needs day 1260, which does not exist, so 19 rows carry a 63-day return; momentum's are rows 252 to 1134, 15. Key 20 unchanged; question, accept, `feedback.correct` and explain reworded (audit text).
14. fixed differently. Seeds 101 to 300: whole-sample cut points give a lower spread Sharpe on 57% (mean −0.10, se 0.03); the audit's seeds 1 to 60 gave 47%. Seed 2310 reproduces 1.69, 1.10 and 14 to 83 shares. The text now says the Sharpe fell here but falls only about half the time on fresh seeds (B12b), and keeps the per-date sentence.
15. fixed, and extended. Basis: Bartlett weights 1 − k/21 on autocorrelations 1 − k/21 give (1 + 2Σ_{k=1}^{20}(1 − k/21)²)/21 = 14.02/21 = 0.667 of the true variance, so t is 1/√0.667 = 1.22 times too large (3.38/2.76 = 1.22); with h = 10 and 9 lags the factor is 6.7/10, a correction of √6.7 = 2.59 of √10 = 3.16, "most of" it. `items[5].explain.text` keeps "keep the variance positive"; `items[1].explain.text` last sentence per audit. Same claim in `items[7].widget.model` (corrected numbers, step 1): now "20 or more lags. Twenty lags still leave that t about a fifth too high."
16. fixed. 1 − 3 × 4/120 = 0.9; n³, n(n² + 1), n² − 1, n(n − 1) give 0.808, 0.815, 0, −0.2.
17. fixed. yfinance `download(..., actions=False)` by default; Dividends and Stock Splits columns come only with `actions=True` (yfinance `download` signature).
18. fixed. The five wrong programs pass every existing test (replayed). One hidden test added at the end of each widget (audit's tests); `grade-all --code` shows each model passes and each starter fails, and a `mutants` entry pins each wrong program to the new test (l5 s4 test 9, l9 s3 test 9, l9 s5 test 7, l11 s3 test 8, l11 s6 test 6). Each `how` count raised by one, with one sentence naming the new case.

Keys and slips: no numeric key or slip value changed. Choice keys reworded with ids kept: l8 `screens[7]` `most`, l8 `screens[9]` `near0`; one distractor added (l8 `screens[7]` `fifth`). Seed figures recomputed twice: `alpha-L2-numbers.py` and my run (0.0325, 0.0252, 0.0255); fresh-seed claims by the concepts script (seeds 1 to 60) and my runs (101 to 300).

Mutants recorded: 42 (37 in the eight widgets of findings 5 to 12, 5 for finding 18); `grade-all --code` fails if any first fails another test (checked with a planted wrong number).

Concepts script: part C names each mutant after the line it now belongs to (plus `h1u-rank-on-close` and `h2m-not-pct`); new checks B1b, B6b, B12b test the fresh-seed wording.

Gates: concepts script `--local-cdn` 122 checks, 0 failed, exit 0 (A and B alone 52, 0 failed). Number scripts `--only alpha` 8 of 8 passed; `--changed 45832e0` 65 of 68 passed, and the 3 others timed out (150 s cap) without reading any alpha file: they are picked only for the word "alpha" (a parameter name). Run alone, `gpt-L3-numbers.py` passes in 75 s; `ai-papers-L2-numbers.py` and `ml-int-L3-numbers.py` still run past 15 minutes on this loaded machine, so they are untested here, not failing on this change. Validator 0 errors. Voice 35: 0 and 0. `grade-all --code --file` on the nine edited code files: 0 failures. Playthrough of the 14 changed files (10 lessons, homework 1 to 3, review 3), desktop and `--mobile`: all passed. Inbox: 1 bullet under "Raised later (audit alpha 1-3-fix)".
