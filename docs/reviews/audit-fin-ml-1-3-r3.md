# Concept audit, round 3 (blind): fin-ml L1 to L3

Blind commit: `1786ebd` (branch `audit-s15-fin-ml-r3`). Stage 2 course, so the full ledger applies. Nothing in `docs/reviews/review-*fin-ml*`, `docs/reviews/audit-fin-ml*`, the earlier ledgers, the author reports or the inbox was opened before the ledger, the script and the findings below were committed. The two earlier concepts scripts were run, not read.

## Files read

All 21 content files of the three levels, every string: `l1-fixed-horizon` to `l12-end-to-end` (136 screens, 45 quiz items), `review-1` to `review-3` (25 items), `homework-1` to `homework-3` (24 items) and `problems-1` to `problems-3` (12 problems, 54 parts). 46 Python code widgets, 289 hidden tests.

## Sources

- López de Prado, *Advances in Financial Machine Learning* (2018), cited as AFML: ch. 3 (3.2 fixed-time horizon, 3.3 dynamic thresholds, 3.4 triple barrier, 3.6 and 3.7 meta-labelling), ch. 4 (4.2 to 4.5 concurrency, average uniqueness, sequential bootstrap; 4.10 return attribution), ch. 5 (5.4 and 5.5 fractional differencing, fixed-width window), ch. 6 (6.3, 6.4 bagging and out-of-bag), ch. 7 (7.3, 7.4 leakage, purging and embargo), ch. 10 (10.3, 10.4, 10.6 bet size, averaging active bets, discretisation), ch. 14 (14.7 PSR and DSR).
- Bailey and López de Prado (2012), "The Sharpe ratio efficient frontier" (PSR); Bailey and López de Prado (2014), "The deflated Sharpe ratio" (expected maximum, DSR); Mertens (2002) and Lo (2002) for the standard error of a Sharpe ratio.
- Kelly (1956); Thorp (2006), "The Kelly criterion in blackjack, sports betting and the stock market", sections 2 and 3 (growth curve, fractional and double Kelly).
- Hamilton, *Time Series Analysis*, ch. 3 (stationarity), ch. 15 and 17 (unit roots, Dickey-Fuller; table B.6); MacKinnon (2010) critical values; Lo and MacKinlay (1988) for the variance ratio; Hosking (1981) for the binomial expansion of $(1 - B)^d$.
- Hastie, Tibshirani and Friedman, *The Elements of Statistical Learning*, 7.2, 7.10.2 (the wrong way to do cross-validation), 9.2 (trees), 15.3 (out-of-bag); James et al., *ISLR*, 4.4.2 (confusion matrix, null classifier); Efron and Tibshirani, *An Introduction to the Bootstrap*, ch. 8.
- Grinold and Kahn, *Active Portfolio Management*, ch. 14 and 16 (cross-sectional signals, transaction costs and turnover); Almgren et al. (2005) and Torre (1997) for square-root impact; Jegadeesh and Titman (1993) for the 12-1 momentum sort.
- pandas, NumPy, SciPy, scikit-learn and statsmodels reference behaviour, each run (pandas 2.2.3, scikit-learn 1.6.1, statsmodels 0.15.0; code widgets under Pyodide 0.27.7 through the page grader).

## Ledger and script

- Ledger `docs/reports/audit-fin-ml-1-3-r3-ledger.md`: 3,560 rows. Verdicts: correct 3,547, wrong 6, imprecise 6, misleading 1, unverified 0. The 13 rows that are not correct are the sites of the eight findings below.
- Concepts script `docs/reports/fin-ml-L1-3-concepts-r3.py`: 453 checks, each reading its string or value from the JSON. 443 pass and 10 fail; the 10 failures are the sites of findings 1 to 6 and stay failing until the content is fixed (exit 1). Findings 7 and 8 are wording and are not scripted.
- Monte Carlo and quadrature in the script, all seeded: shuffled-fold and out-of-bag accuracy of a forest on pure noise with overlapping labels; time-outs of 3σ barriers by time limit (200,000 paths); the sum of uniqueness as a working $n$ (300 seeds of the lesson's generator: sampling sd 0.0433, $n_{\text{eff}}$ se 0.0423, naive se 0.0161); variance ratio of a walk and of noise (2,000 series); the ratio to a 200-day mean on 30 fresh seeds; the honest and leaky hit rates of l8 on 300 other seeds; the share of noise searches reaching 1.5 (400,000 searches); the standard error of a Sharpe ratio under negative skew and fat tails (150,000 samples of 60); the same error on overlapping 10-day returns (20,000 samples); the exact mean of the best of $N$ normals by quadrature for $N$ = 2, 10, 100; EMA 10 against the raw signal on 40 fresh seeds of l10's market.
- Code widgets: all 46 run through the page grader under Pyodide (`grade-all.mjs --code`): 0 failures on the content as it stands, so every solution passes, every starter fails and each of the 19 recorded mutants first fails its named test. On top of that 128 wrong programs of my own were put through the same grader on copies of the files: look-ahead windows and joins, tomorrow's volatility in a barrier, features across stock boundaries, a scaler fitted on test rows, training on test rows, selection on gross, a DSR with one trial, wrong sample sd, costs on the position instead of the change, and so on. 124 are caught. The four that pass are not findings (see What was checked).

## Verdict

| severity | serious | minor |
|---|---|---|
| wrong | 0 | 3 |
| imprecise | 0 | 4 |
| misleading | 0 | 1 |

No serious finding. The method of each lesson is right: labels, uniqueness, purging, fractional weights, ranks, the Kelly and AFML sizes, break-even cost, the Sharpe standard error, the expected maximum and the DSR all match their sources, and every graded key and slip recomputes. The three `wrong` findings are printed figures false at their precision (two) and a count left stale by the round 2 fix (one). Whether each is new is settled in Overlap with earlier reads.

## What was checked

- Every graded key, slip value, accept line and table cell was recomputed from its own printed inputs, and each slip from the mistake its feedback line names. Every seeded figure in prose, hints, feedback and explains was recomputed by running the lesson's own generators from the JSON.
- Definitions and conventions against the sources: the course's stated departures (time-out labelled 0, close-only barriers, stop on a same-day double touch, the window counted from the entry day, 0.5 for a lone rank) are each said where they first matter and used consistently in the review, homework and problem sets.
- Empirical claims by simulation, as listed above. All hold except finding 4.
- Code that passes its tests but teaches a wrong method: each solution was read line by line for look-ahead, in-sample fitting and biased estimators. None found. In `study_pipeline` and `full_study` the features end at close $t$, the position at $t$ earns the return from $t$ to $t + 1$, the purge drops the $H$ rows whose labels reach the test block, the scaler sits inside the fitted pipeline, the model is chosen on net and the DSR uses the trial count.
- The four wrong programs that pass the hidden tests, and why none is a finding: in `homework-2` items[0] a `vol_20` rolled over the whole panel is numerically identical to the grouped one (each window that crosses a boundary holds the stock's NaN first return); an `r20` differenced over the whole panel does pass, but that line is given in the starter; in `l12` screens[3] choosing the model on gross passes, but that line too is given, and `homework-3` items[6], where the learner writes it, fails it at test 13; in `l6` screens[6] calling `stat_fn` on the NaN-padded series passes because the lesson's `vr` drops NaN itself. Observation only for the last: a fixer may add a test with a statistic that does not drop NaN.
- `byKey.test-N` lines exist only in `homework-2` items[7] (12 lines). Each is reached by a recorded mutant that first fails that test under Pyodide, and each line names the mistake of its mutant. The grader's own reachability warning does not run for this course (`course.json` has no strand), so this was checked by hand; raised as an inbox bullet.
- Cross-course pointers, each opened: validation l5, l7, l10, l12; stat-learning l12, l13, l14; limits-thm l12; ensembles l4, l7; conditional l26; testing l11 (the 1.12 key and seed 77) and its $\sqrt{2\ln N}/\sqrt T$ rule; micro l6; momentum-rep, backtest and alpha; the topic 2.1 exit line in `curriculum.json`. All correct.
- The "Check runs N hidden tests" count of all 46 code widgets against `tests[]`: all agree.

## Fix-pass read (round 2 fix)

Diff `3636cf8..c6163f4`, course folder, content strings only. One row per changed claim.

| site | claim | verdict | basis |
|---|---|---|---|
| homework-1 items[3].explain | "Use about 212 as the $n$ in its standard error: a rule of thumb, not an exact count." | correct | Monte Carlo on 300 seeds: the $n_{\text{eff}}$ se is within 3% of the sampling sd; a rule of thumb is the right strength |
| homework-2 items[0] tests[9], how, mutants[0] | new test: 200 NaNs of `fd` over all stocks; "a difference that runs across stocks fails" | correct | page grader: solution passes, the whole-panel `fd` mutant first fails test 10; 10 weights at $10^{-2}$ give 10 NaNs a stock |
| homework-3 items[3].accept, explain | $E[\max] = 0.0629$ a day | correct | recomputed 0.062944 |
| homework-3 items[5].explain | "Half Kelly trades least (0.30 a day) yet earns 4.9 bp a unit traded, against the threshold rule's 7.9. Sizing cuts turnover but does not raise the edge per unit traded; a slower signal does" | correct | recomputed on the seed: turnover 0.302, 4.90 bp and 7.90 bp; AFML sizes earn 4.7 to 4.8 bp |
| homework-3 items[6] tests[12], how, mutants[0] | new test at seed 4 and 20 bp; "five runs"; "the best net and the best gross configuration differ" | correct | page grader: the gross-selection mutant first fails test 13 |
| homework-3 items[6].feedback.correct | "The full study reproduces all four runs." (unchanged line) | **wrong** | the fix raised the runs to five and changed `how` to "five runs", but left this line: finding 3 |
| l11 screens[3].explain | "about 1% high at $N = 100$ and 2% high at $N = 10$" | correct | quadrature: 0.9% and 2.3% |
| l11 screens[8].tests[1] | `sharpe_se(0.3, 60, -1, 3)` expects 0.150985 (user ruling) | correct | $\sqrt{1.345/59} = 0.150985$; matches the lesson's skewed row |
| l11 screens[9].explain | "the formula is 8% low at $N = 2$, where the exact mean is $1/\sqrt{\pi} = 0.564$" | correct | 0.5198 against 0.5642: 7.9% low |
| l12 screens[1] question, feedback, explain | "This pipeline purges its split. Tap the stage to check first for look-ahead"; "Many leaks live in the features" | correct | AFML 7.3; the claim is now "many" and "check first", which the lesson supports |
| l12 screens[3].mutants[1], [2], feedback.generic | no purge first fails test 2; purge one day short first fails test 4; "leaving out the purge changes the hit rate first" | correct | page grader: both first fail the named test; test 2 is the hit rate |
| l2 screens[1] question, accept | "smallest $k$ on the slider"; "the slider moves in steps of 0.5" | correct | first touch recomputed for $k$ = 0.5 to 3 |
| l3 screens[10].options[2].why | "The lesson's logistic regression refuses to fit, and a model that fits gives 1 to every trade." | correct | scikit-learn 1.6.1 raises ValueError on one class (run) |
| l4 screens[4], [5], [6] explains | "a working $n$ ... a rule of thumb, not an exact count"; "Stat-learning lesson 14 gave the se of a hit rate"; "The fourth and fifth tests differ only in the weights" | correct | Monte Carlo as above; stat-learning l14 holds $\sqrt{p(1-p)/n}$; tests[3] and tests[4] read |
| l6 screens[10] prose, question | "A simpler rival is the ratio of the price to a long moving average." | correct | no claim about practice remains; the table figures recompute |
| l8 screens[1] tests[8], how, mutants[0], explain | centred mean for $w = 4$; "moved back $(w - 1)//2$ days, not $w//2$" | correct | pandas checked for $w$ = 2 to 6; the $w//2$ mutant first fails test 9. The `how` sentence lacks a comma after "$w = 5, 4, 2, 1$": voice only |
| problems-1 items[2].parts[2].explain | "a working $n$ for a standard error: a rule of thumb, not an exact count" | correct | as above |

One `wrong` in the fix-pass read (the stale count). It counts in this round.

## Findings

1. `l2-triple-barrier.json` | `screens[5].widget.options[2].why`, `screens[5].feedback.byKey.same`, `screens[5].hints[2].text` | wrong, minor | The wild half's time-outs are printed as 0.4% (twice) and 0.004. The count is 1 label in 220, 0.4545%, which is 0.5% and 0.005 at those precisions; the figures were cut, not rounded. | concepts-r3 relabels entries 270 to 489 with fixed ±2% barriers and a 10-day limit: 1 time-out in 220, the 0.0045 the chart itself carries. Ruling: a printed figure false at its printed precision is `wrong`. | Paste: why: "You treated 2% as the same target. It is 3.6 calm days' noise and 1 wild day's. So 66% of calm labels time out against 0.5% of wild ones." byKey.same: "You treated 2% as the same target in both halves. Against each half's noise it is not: 66% of calm labels time out and 0.5% of wild ones." hints[2]: "Calm: 0.66 time-outs. Wild: 0.005. A feature measuring volatility would predict the class." Basis: 1/220 = 0.004545.

2. `l5-features-that-do-not-drift.json` | `screens[8].widget.options[0].why`, `screens[8].explain.text` | wrong, minor | "Its mean was under 1% for twelve years and 5% after" and "its mean jumped from under 1% to 5%". The chart's eight quarters from 2022 read 0.25, 0.75, 1.25, 2.25, 3.5, 4.25, 5.0, 5.25: their mean is 2.81%. Only the last level is above 5%. | concepts-r3 reads the series from the JSON: mean 0.45% over the 48 quarters to 2021 and 2.81% after. | Paste: why: "You took bounded for stationary. Its mean was under 1% for twelve years and 2.8% over the two years after: the distribution drifted." explain: "Stationary is necessary, not sufficient: random noise never drifts and carries no information. A rate pinned near zero is bounded, yet it rose from under 1% to 5.25% in two years. A model trained on 2010 to 2021 never saw a rate above 0.75%." Basis: the chart data.

3. `homework-3.json` | `items[6].feedback.correct` | wrong, minor (written stale by the round 2 fix) | "The full study reproduces all four runs." The hidden tests now use five runs: seed 7 at 5 bp, seed 11 at 5 and 10 bp, seed 12 at zero cost and seed 4 at 20 bp, as `how` says. | concepts-r3 counts the distinct `_run(seed, cost)` calls in `tests[]`: 5. | Paste: "The full study reproduces all five runs." Basis: the tests.

4. `l2-triple-barrier.json` | `quiz[3].prose`, `quiz[3].widget.options[0].text` | imprecise, minor | The keyed option says "In calm spells most labels time out", but the item gives no time limit. At the lesson's standing 10-day limit, barriers 3σ away (±1.5% at σ = 0.5%) time out on 47% of entries, not most; the statement holds only for limits of 9 days or fewer. The key is right only under a limit the item does not state. | Monte Carlo, 200,000 driftless paths: time-out share 0.76 at 5 days, 0.52 at 9, 0.47 at 10, 0.39 at 12. The lesson's own seeded chart agrees: at $k = 3$ and 10 days, time-outs are 0.43. At σ = 3% the barriers are hit within two days on 86% of entries, so the second half holds. | Paste, prose: "Barriers fixed at ±1.5%, with a 5-day limit, are used on a share whose 20-day volatility ranges from 0.5% to 3% over the sample." Basis: 76% of 3σ entries time out in 5 days. No other string of the item changes.

5. `l9-probability-to-position.json` | `screens[1].explain.text` | imprecise, minor | "Near 0.5 it is flat". The AFML curve has slope $4\varphi(0) = 1.60$ at $p = 0.5$, four fifths of Kelly's 2: it is at its shallowest there, not flat. A learner would carry away a dead zone around 0.5 that the curve does not have; the lesson's own figure, 0.08 at $p = 0.55$, shows it. | Derivation: $m'(p) = 2\varphi(z)z'(p)$ with $z'(0.5) = 2$; numerically 1.596 in concepts-r3. | Paste: "At 0.55 the curve gives 0.08, and below 0.5 it turns negative: a short. Near 0.5 it is at its shallowest, about 1.6 of size per unit of $p$, so weak calls get small sizes. Far from 0.5 it bends towards full size." Basis: the derivative.

6. `review-3.json` | `items[7].widget.options[1].why`, `items[7].explain.text` | imprecise, minor | "Nearly double, where growth is about zero" and "Near twice Kelly, growth is about zero". At a true 0.58 the model's stake 0.3 is 1.9 times Kelly and still grows 0.24% a bet, 18% of the Kelly growth 1.29%. "About zero" is the double-Kelly result of l9 (−0.01% a bet) carried to a case where it does not hold. | $0.58\ln 1.3 + 0.42\ln 0.7 = 0.0024$; $0.58\ln 1.16 + 0.42\ln 0.84 = 0.0129$ (concepts-r3). | Paste: why: "Sizing matters: Kelly from 0.65 is 0.3, the true Kelly 0.16. That is nearly double, where growth is under a fifth of Kelly's." explain: "Kelly from the model is $2 \times 0.65 - 1 = 0.3$; from the truth, 0.16. Near twice Kelly, growth falls to under a fifth of its best, and the bigger positions trade more units, so costs are higher too." Basis: the two growth rates.

7. `l12-end-to-end.json` | `screens[0].widget.lines[8].text`, `screens[0].feedback.generic` | imprecise, minor | The order task accepts one position for "Fix the cost levels to charge, before any P&L is seen", after sizing, and its feedback says "Each stage needs the output of the one before it". Fixing cost levels needs nothing from calibration or sizing: placing it anywhere before the walk-forward is a valid plan and is graded wrong. | The line's own condition is only "before any P&L is seen"; `homework-2` and `homework-3` use `same` for steps that can swap, this screen does not. | Paste, lines[8].text: "Charge costs on the sized positions, at levels fixed before any P&L is seen". Basis: with this wording the stage needs the sizes, so its place is forced and the feedback line is true. Nothing else changes.

8. `l12-end-to-end.json` | `screens[3].prose` | misleading, minor | The capstone study, the template for the exit project, labels with fixed ±3% barriers. Lesson 2's trap is exactly this: "Barriers fixed in per cent make the label class follow volatility rather than edge." It is harmless here only because the seeded series has one volatility, and the screen does not say so. | `make_prices` in the prelude: constant `s_eps = 0.01`; `WIDTH = 0.03` in the starter. | Paste, first sentence of the prose: "A seeded run of the whole plan: 600 days of prices, triple-barrier labels (10 days, ±3%, fixed because this series has one volatility) and three features." Basis: AFML 3.3; the rest of the prose is unchanged.

## Overlap with earlier reads

Read after the blind commit `dd162f1`: `docs/reviews/audit-fin-ml-1-3.md` (round 1, 37 findings, with its fix pass), `docs/reviews/audit-fin-ml-1-3-r2.md` (round 2, 14 findings, with its fix pass), `docs/reviews/review-2.1.md` (10 fin-ml findings) and `docs/reviews/review-problems-fin-ml-1-3.md` (7 findings), and the author reports `docs/reports/fin-ml-1.md` to `fin-ml-3.md` and `problems-fin-ml.md` by search for each of the eight sites.

| | count |
|---|---|
| found by this audit only | 7 (findings 1 to 6 and 8) |
| found by earlier reads only | 67 (36 of round 1, 14 of round 2, 10 of `review-2.1`, 7 of `review-problems-fin-ml-1-3`) |
| found by both | 1 (finding 7) |

- Finding 7 is at the site of round 1's finding 30 (`l12` `screens[0]` `lines[8]` and the order key: a valid order of the cost stage graded wrong). The round 1 fix wrote the present line, and round 2's fix-pass read passed it ("order of dependencies"). The stage's place is still not forced, so the same defect class survives at the same site: counted as both.
- New `wrong`: 3 (findings 1, 2 and 3). No earlier read names any of the three sites. Round 1 looked at `l2` `screens[5]` ("about 5.6 days each: 5.59 and 5.70", left alone) and did not test the 0.4% and 0.004 beside it; by the strict count that is new. No earlier read mentions the policy-rate figures of `l5` `screens[8]`. Finding 3 was made by the round 2 fix: its instruction changed `how` to "five runs" and did not touch `feedback.correct`.
- The other four findings (4, 5, 6, 8) are at sites no earlier read names: no hit for the `l2` quiz item, "flat", "about zero" or the fixed ±3% barrier in any of the files above.
- All 67 earlier-only findings were fixed before the commit read here, and each fix holds in this round's ledger: the 14 of round 2 are the fix-pass read above; the lines of round 1 and of the two reviews were recomputed as ordinary rows (for example `l6` screens[10] VR 1.09 "no", `l9` screens[7] "About −10% per bet", `l7` "third today", `l3` "about 36%", `l11` the skew −1 row, `problems-2` the 0.095).
- Wrong programs that pass: none of my four is among those earlier rounds found (round 1: `l3` `>=`, `l6` `<=`, `l12` entry cost, `l1` inclusive bar; round 2: whole-panel `fd`, `w // 2` centring, selection on gross in `homework-3`). All seven of those now carry hidden tests and `mutants` entries, and each first fails its named test under Pyodide.

## Gates

Run at the blind commit's content (no content file edited).

| gate | command | result |
|---|---|---|
| validator | `node tools/validate.mjs` | 0 errors (6,496 warnings); `content/manifest.json` restored |
| number scripts | `node tools/run-number-scripts.mjs --python <venv> --only fin-ml` | 3 of 514 scripts, 3 passed, 0 new failures |
| concepts script, round 3 | `docs/reports/fin-ml-L1-3-concepts-r3.py` | exit 1: 453 checks, 10 failed, all at the sites of findings 1 to 6 |
| concepts script, round 1 | `docs/reports/fin-ml-L1-3-concepts.py` | exit 0: 364 checks, 0 failed |
| concepts script, round 2 | `docs/reports/fin-ml-L1-3-concepts-r2.py` | exit 0: 310 checks, 0 failed |
| code widgets | `node tools/grade-all.mjs --local-cdn <pkgs> --code --file <each of the 21 files>` | 46 Python code widgets run, 0 failures, exit 0 |
| auditor mutants | same grader on copies carrying 128 wrong programs | 124 caught, 4 pass (none a finding, see What was checked) |
| voice (information only) | `VOICE_BASE=app/content/courses/fin-ml/ python3 docs/reviews/voice-scan.py 35 --summary` | 0 and 0 over 9,102 sentences |

Convergence: 3 new `wrong` in three levels (two printed figures and one stale count from the round 2 fix), all minor. The rule allows at most one, so the course does not close on this round.

Inbox: 2 bullets appended under "Raised later (audit fin-ml r3)".

## Fix pass

Opus fixer, branch `fix-s15-fin-ml-r3`, base `6365945`, first fix commit `8e3e078`. Each basis is my own; the course folder was searched for every other line quoting the same figure or count.

1. fixed. True as stated: the wild Time bar is 0.0045 = 1/220 = 0.4545%, so 0.4% and 0.004 are cut, not rounded. Now 0.5% (why, with "1 in 220"; byKey.same) and "0.005, 1 label in 220" (hints[2]). No other line in the course quotes the figure.
2. fixed. True as stated: the chart's eight quarters from 2022 average 2.8125% (my read of the JSON series); 48 earlier quarters average 0.45%, max 0.75%, last value 5.25%. why: "under 1% for twelve years and 2.8% over the two years after"; explain: "yet it rose from under 1% to 5.25% within two years". No other line quotes the rate.
3. fixed. True as stated: `tests[]` call `_run` on five (seed, cost) pairs, (7, 5), (11, 5), (11, 10), (12, 0), (4, 20). Now "all five runs". Searched the course for "four runs", "all four" and run counts: the only other hit (`homework-3` items[5] "all four rules") counts rules, correctly.
4. fixed differently. Monte Carlo of my own (200,000 driftless Gaussian paths, close-only ±1.5%): at σ = 0.5% the time-out share is 0.76 at 5 days, 0.48 at 10; at σ = 3% 86% of entries hit within 2 days. Prose now states the 5-day limit, split into two sentences for voice: "Barriers fixed at ±1.5%, with a 5-day limit, are used on a share. Its 20-day volatility ranges from 0.5% to 3% over the sample."
5. fixed differently. Derivative of $m(p) = 2\Phi(z) - 1$, $z = (p - 0.5)/\sqrt{p(1-p)}$: 1.596 at 0.5 (numeric), rising to 1.66 at 0.6 and 3.04 at 0.9, so 0.5 is the shallowest point, not flat. Text: "Near 0.5 the curve is shallowest, slope about 1.6 against 2 for $2p - 1$: weak calls get small sizes." (three sentences kept).
6. fixed. Growth $0.58\ln 1.3 + 0.42\ln 0.7 = 0.00237$ against $0.58\ln 1.16 + 0.42\ln 0.84 = 0.01286$ at Kelly: 18.4%, under a fifth; stake 1.875 times Kelly. why as the audit's paste; explain: "Near twice Kelly, growth falls to under a fifth of its best. The bigger positions also trade more units, so costs are higher too." The l9 "double Kelly grows at about zero" lines are at exactly double Kelly ($0.55\ln 1.2 + 0.45\ln 0.8 = -0.0001$) and stay.
7. fixed differently. The audit's wording forces the cost stage, but the same defect remains elsewhere: features need only data, so features before labels, or after the split, are valid plans graded wrong. Now `after` precedence rules (AUTHORING, order, ENGINE-BACKLOG 616): data after q; labels and features after data; split after labels; model after features and split; then calibration, sizing, cost, walk-forward, write-up in a chain. lines[8]: "Charge costs on the sized positions, at levels fixed before any P&L is seen" (the audit's text). generic: "Each stage needs the output of an earlier one."; explain: "Each stage uses an earlier one: labels and features need data, ..."; hints[2] starts "One valid order:"; byKey.split (now reached only by a split placed before the labels): "The split needs the labels first: the purge depends on how far each label reaches." (AFML 7.4). Checked with the engine's own `late` rule: the model order and two alternatives pass; cost before sizing, model before split, split before labels fail with keys cost, model, split.
8. fixed. `make_prices` has a constant `s_eps = 0.01`, so ±3% is a fixed 3σ of the noise here (AFML 3.3 is about varying volatility). Prose: "(10 days, ±3%, fixed because this series has one volatility)"; to keep the prose at 60 words, "Fill the four gaps." (repeated by the question) was cut and the blocks sentence reads "Purged 90-day walk-forward test blocks start after day 300." The same template's model write-up (`homework-3` items[7] `model`, Method) gains "The ±3% barriers are fixed, which is safe only because the noise never changes." (its Data line gives the constant 1% noise).

Counts: fixed 5, fixed differently 3, disputed 0.

Keys or slips changed: one graded key, `l12` screens[0], from one exact order to the `after` rules; the model order is unchanged and satisfies them (validator check). No numeric key or slip changed. Tests added: none (no code finding).

Checks: `fin-ml-L1-3-concepts-r3.py` lines for finding 2 now read the new patterns (mean 2.8 over the eight quarters after 2021; rise to the final 5.25 within those eight quarters, from a first 2022 value under 1%).

Gates: concepts r1 exit 0 (364 checks), r2 exit 0 (310), r3 exit 0 (455, 0 failed); `run-number-scripts --changed 6365945` 5 scripts, 0 failures; validator 0 errors; voice 0 and 0 (9,115 sentences, 0 explanations over three sentences); `grade-all --code --file` 0 failures on l2, l5, l9, l12, homework-3 (14 widgets), review-3 has none; playthrough desktop and `--mobile` all passed for l2, l5, l9, l12, review-3, homework-3.
