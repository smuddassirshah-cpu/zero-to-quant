# Concept audit: alpha (Alpha Signal Research), levels 1 to 3, round 2 (blind)

Blind commit: `b37a2a6` (base `claude/concept-audit-session-15-bo9h7d`). Branch `audit-s15-alpha-r2`. Stage 2, code course.
Auditor: a Fable reader who had not opened any earlier review, audit, ledger, author report or the inbox of this course before the first commit of this file.

## Files read

All 18 files of levels 1 to 3 in `app/content/courses/alpha/`, every string of every screen, quiz item and set item, with each code widget's starter, solution, tests, prelude and mutants:
`l1-choosing-a-universe`, `l2-splits-and-dividends`, `l3-including-the-dead`, `l4-returns-panel`, `review-1`, `homework-1`;
`l5-momentum-signal`, `l6-reversal-signal`, `l7-ranks-and-z`, `l8-neutralising`, `review-2`, `homework-2`;
`l9-information-coefficient`, `l10-decay`, `l11-quintiles`, `l12-combining`, `review-3`, `homework-3`.
The course has no problem sets or fluency files for these levels. `course.json` and `curriculum.json` were read for the level map and the stage. Pointers to other courses were checked against `fin-ml/l7-ranking-across-stocks.json` (percentile rank) and `validation/l11-dead-companies.json` (survivorship).

## Sources

- Campbell, Lo and MacKinlay, *The Econometrics of Financial Markets*: ch. 1.4 (simple and log returns), ch. 3.2 (bid-ask bounce).
- Grinold and Kahn, *Active Portfolio Management*, 2nd ed.: ch. 6 (fundamental law, breadth), ch. 10 and 11 (IC, standardising and combining signals), ch. 13 (information horizon), ch. 16 (transactions costs and turnover).
- Bali, Engle and Murray, *Empirical Asset Pricing*: ch. 5 (portfolio sorts, breakpoints from each period's cross-section).
- Jegadeesh and Titman (1993), *J. Finance* 48; Jegadeesh (1990), *J. Finance* 45; Lehmann (1990), *QJE* 105; Daniel and Moskowitz (2016), *J. Financial Economics* 122; Moskowitz, Ooi and Pedersen (2012).
- Shumway (1997), "The Delisting Bias in CRSP Data", *J. Finance* 52. Roll (1984), *J. Finance* 39.
- Fama and French (1992, 1993) for sorts. Lo (2002) for annualising a Sharpe ratio.
- Hansen and Hodrick (1980) and Newey and West (1987), *Econometrica* 55, for overlapping observations; statsmodels 0.15 HAC as the reference implementation.
- Greene, *Econometric Analysis*, ch. 3 (normal equations, residual orthogonality). Kendall and Gibbons, *Rank Correlation Methods*, ch. 1 (Spearman's formula). Casella and Berger, *Statistical Inference*, ch. 5.3 and 8.3.
- Hastie, Tibshirani and Friedman, *The Elements of Statistical Learning*, ch. 7.10 (selection on the scoring data).
- pandas 2.2 and yfinance documentation for the code-behaviour claims; every code claim was also replayed under Pyodide 0.27.7.

## Ledger and script

- Ledger `docs/reports/audit-alpha-1-3-r2-ledger.md`: 3,067 rows. Verdicts: correct 3,050, wrong 4, imprecise 13, misleading 0, unverified 0. A finding can cover several rows (finding 1 has six, finding 2 two, finding 3 four), so 17 rows that are not `correct` make 8 findings.
- Script `docs/reports/alpha-L1-3-concepts-r2.py`: 201 checks with the Pyodide replay (`--pyodide <pkgs>`; 188 without it), 10 failing, each of them one of the 8 findings below. It exits 1 until they are fixed. Every check reads the JSON at its path.
  - Part A, 101 checks (1 failing): keys, slips and printed figures recomputed from the item's own inputs, the Newey-West tests against statsmodels, the Bartlett-weight shortfall, the IC by horizon of an AR(1) component.
  - Part C, 74 checks (2 failing): the count in each `how` against its tests (32 code widgets, all agree), every `byKey.test-N` against an existing test, and 12 extra wrong programs replayed through the page grader, one per mistake a line names that no recorded mutant covers.
  - Part B, 26 checks (7 failing): Monte Carlo on 120 fresh seeds (1 to 120) of the lessons' own `make_panel()`, run with the lessons' own solutions pulled from the JSON. The whole script takes about two minutes. The pipeline reproduces the printed figures of seed 2310 (0.0061, 0.0348, Sharpe 1.69 and 1.10, 14 to 83 shares, 0.0356), so the fresh-seed figures measure the same quantities.
- The page grader (`grade-all --code`) ran on all 18 files: 32 Python widgets, 42 recorded mutants, 0 failures.

## Verdict

| severity | serious | minor | total |
|---|---|---|---|
| wrong | 1 | 2 | 3 |
| imprecise | 0 | 5 | 5 |
| misleading | 0 | 0 | 0 |
| total | 1 | 7 | 8 |

Levels 1 and 2 are sound: every definition, convention, key and slip holds, and the round 1 rewrite of the neutralisation screens holds on fresh seeds. The serious finding is in level 3. The panel of seed 2310 flatters momentum (monthly IC 0.033 against a fresh-seed mean of 0.021) and starves reversal at 21 days (0.006 against 0.019). Lesson 12 keys a rule on that accident: that a monthly date leaves reversal with almost nothing to add. On fresh seeds the monthly mix gains a third over momentum alone.

## What was checked

- Definitions and conventions: point-in-time universe, split adjustment and total return, delisting return, forward return (starts the day after, compounds simple returns, carries a death), 12-minus-1 momentum as a sum of logs, five-day reversal with its sign, rank score and clipped z-score (`ddof=1`), sector demeaning and the neutralising regression, rank IC as Spearman, IC information ratio and t (sample sd, annualised by the periods in a year), half-life, quantile buckets by $\lceil qr/n \rceil$, the mix formula, Newey-West with Bartlett weights and $\gamma_k$ over $n$. Each is stated where it first matters and matches practitioner usage. The third-decimal gap between 0.0325 and 0.0334 (summed logs against compounded returns) is explained at l5 s6 and l9 s5; l6 quotes reversal's 0.0243 (t 4.52) under the first convention without saying so, which was judged below a finding.
- Hypotheses a learner could drop: independence behind the t statistic (stated, with the overlap correction), persistence behind $IC_h \approx IC_1\sqrt h$ (stated), the fundamental law as an upper bound (stated), the condition for an equal mix to beat both signals (not stated: finding 8).
- Every graded key, slip and accept line was recomputed from the mistake its line names (part A). No slip is a correct answer under a valid alternative method. No key depends on an unstated convention.
- Every keyed or quoted claim about a signal was run on fresh seeds (part B): the skip month, the best look-back, neutralisation, the overlap inflation of t, the IC by horizon of both signals, the lagged IC and its half-life, quintile and decile spreads, whole-sample cut points, the correlation of the two signals, weekly and monthly mixes, and the leak of a forward return that includes day $t$.
- Code: no solution teaches a wrong method. Signals end on or before their row, forward returns start the day after, betas are trailing, cut points are per date, weights are chosen before they are scored. Each of the 29 `byKey.test-N` lines is reached by a wrong program that makes the mistake it names; two lines miss a sibling mistake (findings 6 and 7).
- Course pointers: fin-ml's percentile rank $(r - 1)/(n - 1)$ on 0 to 1 (l7), the validation course's survivorship lesson (l3) and tuning (l12), the homework pointers of l8 s6 and l9 s7, and the level 4 pointers all name the right place.

Fresh-seed figures used below (120 seeds, mean with its standard error where it matters):

| quantity | seed 2310 | fresh seeds |
|---|---|---|
| momentum IC, 47 monthly dates | 0.0334 | 0.0209 |
| momentum IC, 12-minus-0 | 0.0296 (summed logs) | 0.0181, lower on 77% of seeds |
| neutral momentum IC | 0.0255 | 0.0215; change +0.0006 (se 0.0007), up on 57% of seeds |
| reversal IC at 1, 5, 21, 63 days | 0.0202, 0.0242, 0.0069, −0.0135 | 0.0190, 0.0282, 0.0192 (se 0.0009), 0.0073 |
| reversal IC, 47 monthly dates | 0.0061 | 0.0189 (se 0.0009); at or below 0.0061 on 12% of seeds |
| momentum IC at 1, 5, 21, 63 days | 0.0081, 0.0200, 0.0341, 0.0672 | 0.0045, 0.0100, 0.0207, 0.0310 |
| lagged reversal IC falls below half | between lags 1 and 2 | at lag 2.7; by lag 2 on 15% of seeds |
| monthly mix, best fixed weight | 0.0348 at 0.8 (momentum 0.0334) | 0.0283 at 0.5 (momentum 0.0209) |
| weekly equal mix | 0.0309 (0.0200 and 0.0242 alone) | 0.0272 (0.0100 and 0.0282 alone); beats both on 36% of seeds |
| quintile spread Sharpe, per-date and whole-sample cuts | 1.69 and 1.10 | 0.81 and 0.73; lower on 58% of seeds |
| mean daily t over mean monthly t | 12.62 / 2.76 = 4.6 | 8.0 / 1.76 = 4.5 |

## Fix-pass read (round 1 fix)

Range `45832e0..246dcee`, content strings of `app/content/courses/alpha/` only. No `wrong` in the fix text.

| site | claim | verdict | basis |
|---|---|---|---|
| l8 `screens[7]` title, question, `options[0]` | The IC moves a little, up or down by luck, and the signal keeps most of its order | correct | fresh seeds: change +0.0006 (se 0.0007), up on 57% of 120 seeds; the neutral signal correlates 0.933 with the raw one |
| l8 `screens[7].options[2]` text and why | "It rises on any panel" is wrong: it rises only about as often as it falls; the removed tilts carry no edge | correct | same run; sector and market returns are drawn independently each day in `make_panel()`, so the tilts have no expected IC |
| l8 `screens[7].options[3]`, `[4]` | "Falls by about a fifth on any panel" is wrong, here it fell by a fifth by luck; "stays exactly 0.0325" is wrong | correct | 0.0255/0.0325 = 0.785; neutralising reorders shares, so the rank IC moves |
| l8 `screens[7]` hint 3, `feedback.correct`, explain | Those parts carry no planted edge; on fresh seeds the IC falls about as often as it rises | correct | up on 57% and down on 43% of 120 seeds |
| l8 `screens[9]` `options[0]`, `options[1].why`, hint 3, `feedback.correct`, explain | Exposures near zero; the IC may go either way; the fifth lost here was luck | correct | same run; residuals are orthogonal to beta and the dummies (Greene ch. 3) |
| l10 `screens[1].explain` | On this panel a reversal signal two days old has lost over half its information | correct | 0.0111 < 0.0264/2; now labelled as this panel |
| l10 `screens[2].explain` | On this seed the IC halved within two days, but on fresh seeds it halves at about lag 3, as planted | correct | mean lagged IC over 120 seeds crosses half at lag 2.7; derivation: the lagged covariance is $\sigma_u^2\phi^k(1 - \phi^5)^2$ less a small drift term |
| l10 `screens[5]` question, accept, `feedback.correct`, explain | A 1,260-row panel holds 20 dates 63 rows apart; the last has no 63-day return, so 19 carry an IC; momentum gets 15 | correct | `len(range(0, 1260, 63)) = 20`; rows 252 to 1134 give 15 |
| l10 `screens[9].prose` | On this panel it halves within two days | correct | as l10 `screens[1]`; the unlabelled 21-day figures of this screen are finding 3, not fix text |
| l11 `screens[7].explain` | Here the Sharpe fell to 1.10, but on fresh seeds it falls only about half the time: the fault is the look-ahead | correct | lower on 58% of 120 seeds and 48% of the first 60 (mean 0.73 against 0.81) |
| l12 `screens[7].hints[1]` | Reversal's edge halves in about three days | correct | $\ln 0.5/\ln 0.8 = 3.1$; fresh-seed crossing at lag 2.7 |
| l9 `quiz[0].feedback.byKey.half` | 0.9 comes from 3 in place of 6 | correct | $1 - 3 \times 4/120 = 0.9$ |
| l1 `screens[2]` table | A, B, D and E have traded 88 days on 3 May 2019 | correct | 3 May is row 87 of the toy panel, so 88 rows |
| l2 `screens[9]` console | `yf.download(..., auto_adjust=False, actions=True)` | correct | yfinance returns the Dividends column of `download` only with `actions=True` |
| review-3 `items[5]` explain and `options[1]` | Deciles: every bucket holds a tenth; "the whole sample's median instead of its deciles" | correct | the item is a decile study |
| homework-3 `items[1].explain` | The Newey-West t makes most of the same correction from the data | correct | with $L = h - 1$ lags the Bartlett weights recover two thirds of the overlap variance |
| homework-3 `items[5].explain` | 20 lags leave the standard error about a fifth too small; with 0 lags the t is 1.98, not 1.77 | correct | $[1 + 2\sum_{k=1}^{20}(1 - k/21)^2]/21 = 0.667$, and $\sqrt{0.667} = 0.82$; $1.7728\sqrt{5/4} = 1.98$; tests match statsmodels HAC |
| homework-3 `items[7].widget.model` | Twenty lags still leave that t about a fifth too high | correct | $1/0.82 = 1.22$ |
| 20 rerouted `byKey.test-N` lines (l1 s6, s7; l2 s6; l4 s6; homework-1 `items[0]`, `items[7]`; homework-2 `items[7]`) with 42 mutants | Each line names the mistake that first fails its test | correct | `grade-all --code`: every recorded mutant first fails the test it names; each line's wording matches its mutants' symptoms |
| five new hidden tests (l5 s4 test 9, l9 s3 test 9, l9 s5 test 7, l11 s3 test 8, l11 s6 test 6) and their `how` lines | Counts 9, 9, 7, 8 and 6; each catches the named boundary mistake | correct | solution passes, starter fails, the recorded mutant first fails the new test; `how` counts agree with the tests |

## Findings

1. `l12-combining.json` | `screens[7].widget.options[0].text` (key), with `prose`, `options[2].why`, `hints[2].text`, `feedback.correct`, `explain.text` | wrong, serious | The key says a monthly date holds reversal after its edge is spent, "so it adds almost nothing". That is true of seed 2310 only. A learner carries away that reversal is worthless at a monthly rebalance and that the faster signal does not survive the slower clock. | On 120 fresh seeds reversal's IC on the 47 monthly dates averages 0.0189 (se 0.0009) against 0.0282 at 5 days; it is at or below this panel's 0.0061 on 12% of seeds. The best fixed monthly weight, 0.5, lifts the mean IC from 0.0209 for momentum alone to 0.0283. Derivation: the covariance of the signal with the next $h$ days is $\sigma_u^2(1 - \phi^5)(1 - \phi^h)$, which is complete after about a week, while the noise grows like $\sqrt h$; so the 21-day IC is about two thirds of the 5-day one, not zero. What a monthly date costs is bets: information a year $IC_h\sqrt{252/h}$ falls from 0.20 weekly to 0.07 monthly. | This needs more than a sentence: rewrite screen 7 as follows, keeping its chart and its other options. `prose`: "Momentum is a monthly signal and reversal a weekly one. Combine them only on the 47 monthly dates against the next 21 days, and on this panel reversal's IC falls to 0.0061. On fresh seeds it averages about 0.019, against 0.028 at 5 days. The best monthly mix here scores 0.0348, against momentum's 0.0334 alone." Key `options[0].text`: "It gives reversal one bet a month where a weekly book has four, after the unwinding is over, so most of its yearly information is lost". `options[2].why`: "That is momentum's square-root pattern. Reversal's IC falls: from 0.024 to 0.006 here, and from about 0.028 to 0.019 on fresh seeds." `hints[2].text`: "At monthly dates reversal brings 0.006 here and about 0.019 on fresh seeds, once a month where a weekly book collects it four times." `feedback.correct`: "The slower signal sets the clock, and reversal gets one bet a month where it could have four." `explain.text`: "Reversal unwinds within a week, so a monthly date collects one unwinding where a weekly book collects four. On fresh seeds its 21-day IC averages about 0.019, so its information a year falls from about 0.20 to 0.07. The 0.006 here is this panel's bad luck; desks run a fast signal in its own, faster book."

2. `l12-combining.json` | `screens[9].prose` and `screens[9].explain.text` | wrong, minor | "In that period reversal scored 0.022 at 21 days, by luck" and "The research period had rewarded reversal by luck, and the weight followed the luck." The luck is the other way round. The moral of the screen (a weight scored on the data that chose it is optimistic) is unaffected. | On fresh seeds the 21-day reversal IC averages 0.0189 with an sd of 0.0102 across panels, and is 0.022 or more on 37% of seeds. So 0.022 is typical, and the −0.014 after the split is the unusual figure. | `prose`, last two sentences: "In that period reversal scored 0.022 at 21 days. After the split it scored −0.014." `explain.text`: "After the split the chosen mix scored 0.0063, while momentum alone scored 0.0352. Reversal's 21-day IC swung from 0.022 to −0.014 between the periods (fresh seeds average 0.019), and the weight had followed the first. Choose weights on a research period, as the validation course tunes models, and report what happens after."

3. `l10-decay.json` | `screens[9].hints[2].text`, `screens[9].widget.options[1].why`, `screens[9].feedback.byKey.monthly`, `screens[9].explain.text` | imprecise, minor | "Monthly has almost nothing left", "its 21-day IC is 0.007" and "0.02 monthly" give seed 2310's figure as the rule, with no seed named. The key (test daily and weekly, compared after costs) holds on fresh seeds. | Fresh seeds: IC 0.0190 at 1 day, 0.0282 at 5 and 0.0192 at 21, so information a year is about 0.30 daily, 0.20 weekly and 0.07 monthly. Monthly gathers a third of weekly, not an eighth. Ruling: a reliability claim names its seeds or states the fresh-seed range. | `hints[2].text`: "Costs decide between daily and weekly; monthly gathers far less, 0.02 here and about 0.07 on fresh seeds." `options[1].why` and `feedback.byKey.monthly`: "Monthly makes one bet where weekly makes four, after the unwinding is over. Its 21-day IC is 0.007 here and about 0.019 on fresh seeds." `explain.text`: "Information a year is about $IC_h\sqrt{252/h}$: 0.32 daily, 0.17 weekly and 0.02 monthly here, and about 0.30, 0.20 and 0.07 on fresh seeds. Daily trades five times as often as weekly, so costs decide between them. Level 4 measures that turnover and charges for it."

4. `l4-returns-panel.json` | `screens[8].explain.text` | wrong, minor | "Momentum leaks less this way, 0.0334 against 0.0356, because it skips the last month." Momentum does not leak at all through that window. Its signal ends at $t - 21$, so it shares no day with a forward window that starts on $t$ or on $t + 1$. The 0.0022 is the noise of moving the window by one day, read as a small leak. | On 120 fresh seeds the early window changes momentum's IC by −0.0001 (se 0.0002). For the five-day signal the same shift takes the IC from −0.028 to +0.166. | Replace the third sentence with: "Momentum skips the last month, so it shares no day with either window: its 0.0334 against 0.0356 is noise, not a leak."

5. `review-3.json` | `items[2].explain.text` | imprecise, minor | "Its IC should rise with the horizon up to a few weeks, then flatten." For a component that keeps 0.97 a day the IC by horizon peaks and then falls, as l10 `screens[8]` says of a decaying edge ("its $IC_h$ peaks, then falls"). It is the cumulative edge that flattens. | $IC_h \propto (1 - \phi^h)/((1 - \phi)\sqrt h)$ with $\phi = 0.97$ peaks at $h = 41$ trading days and is 57% of its peak at 252 days. | Replace the last sentence with: "Its IC should rise with the horizon for about two months, then fall slowly, like $1/\sqrt h$."

6. `l4-returns-panel.json` | `screens[7].feedback.byKey.test-1` | imprecise, minor | "Sort by date, then name: S000 comes before S001 on 2 January." The line is reached by a program that does not sort. A program that sorts by name and then date, the other mistake the line names, passes tests 1 to 5 and first fails test 6, so it sees only the generic line. | Replay under Pyodide: `long.reset_index(drop=True)` first fails test 1; `sort_values(["name", "date"])` first fails test 6. On the hand frame `wl` the two sort orders give the same rows. | Add `feedback.byKey.test-6`: "On `small` the first three rows are 2 January for S000, S001 and S002. Sort by date first, then by name." Add the mutant `return long.sort_values(["name", "date"]).reset_index(drop=True)` with `"test": 6`.

7. `homework-1.json` | `items[1].feedback.byKey.test-1` | imprecise, minor | "January to February: C enters, so 1 of 3. February to March: B leaves, so 1 of 4." The line teaches the divisor, but test 1 cannot see a wrong one: dividing by the later month's size gives 1 of 4 and 1 of 3, the same mean of 0.2917. That program first fails test 4 and gets the generic line, which does not mention the divisor. | Replay under Pyodide: counting only entries first fails test 1; `/ b.sum()` first fails test 4 (0.1667 against 0.125). | Add `feedback.byKey.test-4`: "With C always in, only B leaves, in March: 1 of the 4 names at the end of February, so the mean is 0.125. Divide by the earlier month end's size, not the later one's." Add the mutant with `/ b.sum())` in place of `/ a.sum())` and `"test": 4`.

8. `l12-combining.json` | `screens[2].explain.text` (with `screens[2].prose`) | imprecise, minor | "That is the whole gain, and it vanishes when the signals are perfectly correlated." The screen says an equal mix beats both signals and names one condition. The other is dropped: the weaker IC must be large enough. On this panel momentum's 5-day IC of 0.0200 is twice its fresh-seed mean, which is why the equal mix wins here. | $(IC_1 + IC_2)/\sqrt2 > IC_1$ needs $IC_2 > (\sqrt2 - 1)IC_1 = 0.41\,IC_1$. On 120 fresh seeds the weekly ICs average 0.0100 and 0.0282, a ratio of 0.35; the equal mix averages 0.0272 and beats both on 36% of seeds. The formula itself holds (it predicts 0.0271). | Replace the third sentence with: "That is the whole gain: it vanishes when the signals are perfectly correlated, and an equal mix beats both only if the weaker IC is above 0.41 of the stronger."

## Overlap with earlier reads

Read only after the blind commit `5b5a4f1`: `docs/reviews/audit-alpha-1-3.md` (round 1 audit, 18 findings, fix pass applied), `docs/reviews/review-alpha-1-2.md` and `docs/reviews/review-alpha-3-4.md` (second readers, fix passes applied). Conceptual findings (wrong, imprecise, misleading) in the level 1 to 3 files:

| found by | count | which |
|---|---|---|
| this audit only | 8 | findings 1 to 8 |
| earlier reads only | 44 | round 1 audit findings 1 to 18; review-alpha-1-2 findings 1 to 16; review-alpha-3-4 findings 1, 2, 12 and 14 to 20 (the round 1 audit's count of 26 for the two reviews). All were fixed before the base commit, so a blind read of the base could not see them. |
| both | 0 | |

Strict count: all 3 `wrong` findings are new, 1 serious (finding 1) and 2 minor (findings 2 and 4). No earlier read named the same defect at the same site. No `wrong` came from the fix-pass read.

Sites an earlier read touched for a different defect:

- Findings 1 and 2 (l12 `screens[7]`, `screens[9]`): review-alpha-3-4 finding 14 reworded "month-ends" there, and finding 23 wrote option 3 of screen 7 with "an IC of 0.006, the weakest on the chart". The round 1 audit's finding 2 corrected the hint of screen 7 (halving in two days). Each took the 21-day figure of seed 2310 as the rule; none ran reversal at 21 days on fresh seeds.
- Finding 3 (l10 `screens[9]`): the round 1 audit's finding 2 labelled the halving in its prose as this panel's. The 21-day figures stayed unlabelled.
- Finding 4 (l4 `screens[8].explain.text`): review-alpha-1-2 finding 10 recomputed the screen's ICs, and its fix wrote "momentum leak 0.0356". The reading of that difference as a leak comes from that fix.
- Findings 6 and 7: the round 1 audit rerouted `byKey.test-N` lines on eight other widgets (its findings 5 to 12). The widgets with no recorded mutants (l2 s5, l3 s6, l4 s7, homework-1 `items[1]`) were not replayed there; here their eight lines were, and two miss a sibling mistake.

Under the convergence rule (at most one new `wrong` per three levels) this round does not close the course: three new `wrong`, one of them serious.

## Gates

No content was edited, so no voice scan or playthrough was due.

- Validator (`node tools/validate.mjs`): 0 errors; `content/manifest.json` restored.
- Number scripts (`run-number-scripts.mjs --only alpha`): 8 scripts, 8 passed, exit 0.
- `docs/reports/alpha-L1-3-concepts-r2.py --pyodide <pkgs>`: exit 1, 201 checks, 10 failed (part A 1 of 101, part C 2 of 74, part B 7 of 26). The 10 are findings 1 to 8 (finding 2 and finding 3 fail two checks each). It stays failing until the fix pass.
- Round 1 concepts script `docs/reports/alpha-L1-3-concepts.py`: exit 0.
- `grade-all.mjs --code --file` on all 18 files (15 with code widgets, 3 review sets): 32 Python code widgets and 175 other widgets, 0 failures, exit 0.
- Inbox: two bullets under "Raised later (audit alpha r2)".

## Fix pass

Opus fixer, branch `fix-s15-alpha-r2` from `7863d55`. Fresh-seed basis: the fixer's own run of the lesson's `make_panel()` with the solutions pulled from l12 `screens[8]` (prelude and `best_weight`). It used two seed sets, 1 to 120 and 1001 to 1100, 220 panels in all. Seed 2310 reproduces the printed 0.0061, 0.0334, 0.0348 at $w = 0.8$, 0.022, −0.014, 0.0404 and 0.0063. Seeds 1 to 120 reproduce the auditor's table exactly. Where the two sets differ, the screens quote the pooled figure.

| quantity | seeds 1 to 120 | seeds 1001 to 1100 | pooled 220 |
|---|---|---|---|
| reversal IC, 47 monthly dates | 0.0189 | 0.0162 | 0.0177 (se 0.0007); at or below 0.0061 on 15%; below 0 on 4% |
| reversal IC at 1, 5, 21 days (dates $h$ apart) | 0.0190, 0.0282, 0.0192 | 0.0190, 0.0284, 0.0170 | 0.0190, 0.0283, 0.0182 |
| information a year, daily, weekly, monthly | 0.30, 0.20, 0.067 | 0.30, 0.20, 0.059 | 0.30, 0.20, 0.063; monthly under half of weekly on 82% |
| monthly mix, best fixed weight | 0.0283 at 0.5 (momentum 0.0209) | 0.0271 at 0.6 (momentum 0.0217) | 0.0276 at 0.5 (momentum 0.0213); gain 0.0064 (se 0.0006), positive on 75%, under 0.002 on 30% |
| reversal 21-day IC, research months (26) | 0.022 or more on 43% | on 31% | on 38% (mean 0.0182, sd 0.0159) |
| reversal 21-day IC, months after (21) | −0.014 or less on 2% | on 3% | on 3% |
| weekly equal mix beats both signals | 36% | 46% | 40% (ICs 0.0102 and 0.0281, ratio 0.36) |

1. fixed differently. True as stated: at monthly dates reversal lifts the best mix from 0.0213 to 0.0276 (gain 0.0064, ten standard errors), so "adds almost nothing" holds on about 30% of panels, not as a rule. Basis: the run above, both seed sets separately. Rewrote l12 `screens[7]` prose, `options[0].text`, `options[2].why`, `options[3]` text and why, `hints[2]`, `feedback.correct` and `explain`. Every seed-2310 figure now says "on this panel" or "here", and every fresh-seed figure is pooled. Key: `stale` stays keyed, with new text "It gives reversal one bet a month where a weekly book has four, each held long past its unwinding, so most of its information a year is lost". It holds on both seed sets: monthly information a year 0.065 and 0.056 against weekly 0.200 and 0.201. `alone` stays a wrong option but its text changed. "It leaves reversal as the stronger of the two signals" is true on 44% of fresh panels (reversal's monthly IC is below momentum's on only 56%), so it is no longer a fair distractor. The new text is "It turns reversal into a losing signal", false on 96% of panels, with a why that points to the 63-day sign change. `nothing` and `stronger` keep their text (reversal's monthly IC is below its 5-day IC on 80% of panels, mean 0.0177 against 0.0283). Departures from the audit text: 0.018 and 0.06 (pooled) for the audit's 0.019 and 0.07 (seeds 1 to 120); the explain adds that reversal still adds at monthly dates.
2. fixed differently. True as stated: on 220 panels a research-period 21-day reversal IC of 0.022 or more occurs on 38%, and −0.014 or less after occurs on 3%. So the "luck" is in the months after, not in the research months. Prose: "by luck" removed. Explain: "Reversal's 21-day IC swung from a typical 0.022 to an unusually poor −0.014 (fresh seeds average 0.018), and the weight had followed the first period." The moral holds: the chosen weight's in-sample IC beats its later IC by 0.0090 on average (se 0.0016).
3. fixed differently. True as stated (imprecise). l10 `screens[9]`: the prose now opens "On this panel", and hint 1 opens "Here". Hint 3, `options[1].why`, `byKey.monthly` and the explain give this panel's figure and the pooled fresh-seed one (0.018 at 21 days; 0.30, 0.20 and 0.06 a year). The why now gives the mechanism (one bet where weekly makes four, held long past the unwinding) and no longer says the edge has gone.
4. fixed. True as stated. Basis, a derivation: `momentum_12_1` at row $t$ sums days $t - 251$ to $t - 21$ (a 231-day window shifted 21), so it shares no day with $t + 1 \ldots t + 21$ or with $t \ldots t + 20$. The new sentence: "Momentum skips the last month, so it shares no day with either window: its 0.0334 against 0.0356 on 21-day windows is noise, not a leak."
5. fixed. True as stated. Basis: $IC_h \propto (1 - \phi^h)/\sqrt h$, whose maximum solves $2x = e^x - 1$ with $x = -h\ln\phi$, so $x = 1.256$ and $h = 41.2$ days for $\phi = 0.97$. At 252 days it is 57% of the peak, and it tends to $1/\sqrt h$. Audit text applied.
6. fixed. Basis: the page grader. Sorting by name then date first fails test 6 (on `wl` both orders give the same three rows). Added `byKey.test-6`, "On `small` the first three rows are 2 January for S000, S001 and S002. Sort by date first, then by name." Added three `mutants`: no sort (test 1), name then date (test 6), and no `reset_index` (test 3).
7. fixed differently. Basis: by hand on test 4's frame. Month-end sizes are 4, 4 and 3, so the turnover is $(0/4 + 1/4)/2 = 0.125$, and dividing by the later size gives $(0/4 + 1/3)/2 = 0.1667$. Test 1 gives 0.2917 either way. The new `byKey.test-4` names both month pairs: "With C always in, nothing changes from January to February, and B leaves in March: 1 of the 4 names at the end of February. The mean of 0 and 0.25 is 0.125: divide by the earlier month end's size." Added two `mutants`: entries only (test 1) and the later month's size (test 4).
8. fixed differently. Basis: with $\rho = 0$, $(IC_1 + IC_2)/\sqrt2 > IC_1$ exactly when $IC_2 > (\sqrt2 - 1)IC_1$. The explain now ends "That is the whole gain: it vanishes when the signals are perfectly correlated, and for unrelated signals an equal mix beats both only if the weaker IC is above $\sqrt2 - 1 = 0.41$ of the stronger." It names the hypothesis $\rho = 0$, which the audit text dropped. The prose now reads "On this panel's 207 weeks", because 0.0200 is twice the fresh-seed mean.

Course search for sentences quoting or relying on the changed claims: "almost nothing", "edge has gone / is spent", "by luck", "faster book", "flatten", 0.006/0.0061/0.007, monthly reversal, across all 33 alpha files. The two l10 `screens[0]` lines ("spent within a week") are about the unwinding and are correct. review-3 `items[7]` and the l12 summary label 0.0404 to 0.0063 as the course's panel. review-4 `items[1]` (momentum does not contain the rebalance day) agrees with finding 4. l14 and l16 quote reversal and combination Sharpes, not the monthly IC claim. No other sentence relied on the old text.

Keys and slips changed: no numeric key or slip changed. One choice key's text changed (l12 `screens[7]` `stale`, still keyed) and one wrong option's text (`alone`), each checked on both seed sets as above. No hidden tests were added. Five mutants were added (l4 `screens[7]` three, homework-1 `items[1]` two).

Checks updated: `alpha-L1-3-concepts-r2.py` part B now records the research-month and later-month reversal ICs. It checks each new fresh-seed sentence, gated on the new text: 0.018 and 0.028; 0.30, 0.20 and 0.06; the key's "under half"; `alone` false; `stronger` false; the mix lift from 0.021 to 0.028; 0.022 typical and −0.014 unusual; momentum's early-window change within three standard errors of 0. Part A checks review-3's new peak (41 days). In part C the two named mistakes point to tests 6 and 4, and each `EXTRA` mistake must have its own `byKey` line in the JSON. The old checks stay, gated on the old text.

Gates:
- Validator: 0 errors; `content/manifest.json` restored.
- Voice (`voice-scan.py 35`, alpha): 0 doubled words, 0 explanations over three sentences, 0 sentences over 35 words.
- `alpha-L1-3-concepts-r2.py --pyodide <pkgs>`: exit 0, 221 checks, 0 failed (part A 101, part C 88, part B 32). Round 1 `alpha-L1-3-concepts.py --local-cdn <pkgs>`: exit 0, 122 checks.
- Number scripts `--only alpha`: 8 of 8 passed (`--changed 7863d55` before the commit selects none, since it reads committed changes; the alpha scripts are the ones that name the edited files).
- `grade-all --code --file` on l4, homework-1, l10, l12 and review-3: 0 failures, the five new mutants included (each first fails its named test).
- Playthrough of l4, l10, l12, review-3 and homework-1, desktop and `--mobile`: all passed.
