# Concept audit, round 3 (blind): validation levels 1 to 3

Blind commit: `74a1efe` on branch `audit-s15-validation-r3`, base `8741223`. This file, the ledger and the concepts script were written before any earlier review, audit, ledger or author report of this course was opened. Finding 9 and the sections from "Changes after the blind commit" on were added afterwards.

Auditor: Fable, audit session 15, 1 December 2026. Stage 2 code course (`app/content/curriculum.json`, topic 2.1), so the ledger is the full one.

## Files read

All 21 content files of levels 1 to 3, every line: `l1-holding-back`, `l2-rotating-folds`, `l3-tuning`, `l4-nested`, `review-1`, `homework-1`, `problems-1`; `l5-shuffling-lies`, `l6-walking-forward`, `l7-purging`, `l8-regime-shift`, `review-2`, `homework-2`, `problems-2`; `l9-knows-the-answer`, `l10-scaling-with-future`, `l11-dead-companies`, `l12-too-many-models`, `review-3`, `homework-3`, `problems-3`. The course has no fluency files. `course.json` was read for the level map only.

## Sources

- Hastie, Tibshirani and Friedman, *The Elements of Statistical Learning*, 2nd ed.: §7.2 (training, validation and test sets), §7.10.1 (K-fold cross-validation, the one-standard-error rule), §7.10.2 (the wrong and right way to do cross-validation), §7.12 (what cross-validation estimates), §3.4.1 (ridge, effective degrees of freedom).
- James, Witten, Hastie and Tibshirani, *An Introduction to Statistical Learning*, ch. 5 §5.1 (validation set, LOOCV, k-fold).
- Bengio and Grandvalet (2004), "No unbiased estimator of the variance of K-fold cross-validation", JMLR 5.
- Varma and Simon (2006), "Bias in error estimation when using cross-validation for model selection"; Cawley and Talbot (2010), "On over-fitting in model selection and subsequent selection bias in performance evaluation", JMLR 11, §4 and §5.
- Bergmeir and Benítez (2012), "On the use of cross-validation for time series predictor evaluation"; Hyndman and Athanasopoulos, *Forecasting: Principles and Practice*, 3rd ed., §5.10.
- López de Prado, *Advances in Financial Machine Learning* (2018): ch. 2 (point-in-time data), ch. 4 (overlapping labels), ch. 7 §7.4 (purging and embargo), ch. 11 (backtest overfitting); Bailey and López de Prado (2014), "The deflated Sharpe ratio"; Bailey, Borwein, López de Prado and Zhu (2014), "Pseudo-mathematics and financial charlatanism".
- Kaufman, Rosset, Perlich and Stitelman (2012), "Leakage in data mining", §2 and §3.
- Brown, Goetzmann, Ibbotson and Ross (1992), "Survivorship bias in performance studies"; Elton, Gruber and Blake (1996); Malkiel (1995); Shumway (1997), "The delisting bias in CRSP data".
- Lo (2002), "The statistics of Sharpe ratios"; Harvey, Liu and Zhu (2016); Gelman and Loken (2013), "The garden of forking paths".
- Chow (1960); Andrews (1993), "Tests for parameter instability and structural change with unknown change point"; Pesaran and Timmermann (2007).
- Casella and Berger, *Statistical Inference*, §5.3 (chi-square moments) and §10.1 (binomial standard error); David and Nagaraja, *Order Statistics*, ch. 4 (expected maximum of normals); Boucheron, Lugosi and Massart, *Concentration Inequalities*, §2.5 (maximal inequality).
- scikit-learn 1.6.1 source and user guide (`KFold`, `StratifiedKFold`, `TimeSeriesSplit`, `check_cv`, `GridSearchCV`, `cross_val_score`, `Pipeline`, `train_test_split`); pandas 2.2.3 `rolling(center=True)`.

## Ledger and script

- Ledger: `docs/reports/audit-validation-1-3-r3-ledger.md`, 3,970 rows: correct 3,958, imprecise 7, wrong 2 (one finding at two sites), misleading 0, unverified 3 (finding 9, at three sites). At the blind commit the three unverified rows stood as correct; see "Changes after the blind commit".
- Concepts script: `docs/reports/validation-L1-3-concepts-r3.py`, 433 checks (431 at the blind commit). Every check loads the JSON and tests the string or value at its path. It exits 1 at the base commit with 9 failing checks, one per finding below (finding 2's two sites share a check). It exits 0 once the nine fixes are in.
- Monte Carlo and fresh-seed checks in the script, fixed seeds: spread of a test MSE (40,000 draws); LOO against 5-fold spread (3,000 datasets); fold sd against the true sd of a CV mean (2,000 datasets); nested gaps over seeds 0 to 19 and fresh seeds 300 to 319; shuffled against ordered kNN and ridge on 60 fresh volatility seeds; rolling against expanding on 40 fresh seeds; purging on 40 (h = 5) and 24 (h = 20) fresh seeds; the regime flip on 60 fresh seeds; overlap hit rates (200,000 share-months); target encoding (20 panels); the scaling leak on 400 fresh seeds; feature selection on seeds 1 to 20 and 40 fresh seeds; survivorship on 60 fresh panels; correlated searches (200,000 draws); resplits of 3,000 flats (200 datasets).
- Code feedback: the script replays every code widget (44) in the venv through the page's test order and compare rules: solution, starter, the 41 mutants in the JSON and 27 mutants of my own for the 26 `byKey.test-N` lines that had none. The same 68 mutants were also run under Pyodide through the page grader (`grade-all --code`, with my mutants injected into a scratch copy of the course): no `mutant-wrong-test`, no `mutant-passes`. Every `byKey.test-N` line is reached by a wrong program that first fails test N.

## Verdict

| Severity | Serious | Minor |
|---|---|---|
| wrong | 0 | 1 |
| imprecise | 0 | 7 |
| misleading | 0 | 0 |
| unverified | 0 | 1 |

No finding changes a graded key, a slip value, a definition or a method. The one `wrong` is a duration stated at whole-year precision (finding 2), counted under the session 14 ruling on printed figures. The `unverified` row is the target-encoding bar of lesson 10, which no script can rebuild (finding 9); it is not a pass.

## What was checked

- Every graded number, slip and accept line was recomputed from the item's own printed inputs, and each slip from the mistake its line names (all 21 files; script sections L1 to L12 and "reviews, homework, problems").
- Every canvas was checked against the numbers and keys of its screen: the 20 resplit bars and the share curve (l1), the fold grid and shuffled order (l2), the ridge curve, error bars and limit line (l3), the 15 noise bars and six nested bars (l4), the fold row, the two error bars and the fix-pass shading (l5), the `TimeSeriesSplit` blocks and both walk-forward lines (l6), the label-overlap pictures (l7), fold hit rates and block slopes (l8), the overlap slider and the two rolling windows (l9), the volume strip and the leak bars (l10), both wealth lines and the firm count (l11), the exact and rule-of-thumb curves (l12).
- Keyed claims about a model's effect on a data panel were replayed on fresh seeds as well as the lesson's: shuffling flatters kNN (always, 176 seeds); ridge is flattered less than kNN (40 of 40); no memory, no gap (median ratio 1.02); rolling beats expanding after a rule change and loses without one (40 of 40 each); purging raises the kNN error (40 of 40, more for h = 20); the flipped signal's last two folds fall below the base rate (59 of 60) and the full-history coefficient stays positive (60 of 60); the scaling leak's sign is luck (leaky lower on about 56% of 400 seeds, median gap 0.4%); selection on all rows scores above 0 and inside the fold below 0; survivors beat the whole market on 60 of 60 panels; the nested gap grows with the search.
- Library behaviour was run, not recalled: `KFold` sizes and shuffle, integer `cv`, tie-breaking in `GridSearchCV`, `TimeSeriesSplit` sizes with `test_size` and `gap`, `n_splits=1`, `train_test_split` default shuffle, `rolling(center=True)` for odd and even windows.
- Course pointers: testing l9 is "Twenty tests, one false alarm"; testing l11 gives 1.12 for the best of 100 over 5 years and the one-sided Bonferroni bar; conditional l25 is the survivorship lesson with the gap identity; fin-ml l11 is "The deflated Sharpe ratio". All four hold.
- The known limit of l6 `screens[7]` hidden test 6 was not raised: correct code that imports `TimeSeriesSplit` inside the function fails only test 6, and the `how` and `byKey.test-6` lines say so (script check "l6 S7 known limit").

## Fix-pass read (round 2 fix)

Range `a8b6f97..0354ab2`, course folder only: three changed claims.

| Site | Claim | Verdict | Basis |
|---|---|---|---|
| `l12-too-many-models` `screens[7].prose` | "The rule runs high: the true average is over two fifths below it for 3 tries, and about a fifth below it for 40." | correct | $E[\max_3 Z] = 0.8463$ against $\sqrt{2\ln 3} = 1.4823$: 42.9% below. $E[\max_{40} Z] = 2.1608$ against 2.7162: 20.5% below. Numerical integration, script check "l12 S7 prose (fix pass)". |
| `l5-shuffling-lies` `screens[7].explain.canvas.shade` | Test block shaded as days 4 to 6 (fold 2), the nine later days 7 to 15 as the future | correct | The question is about fold 2 as the test block and the key is 9: days 7 to 15. The state canvas shades the same test block. Script check "l5 S7 key and slips; explain shading". |
| `l6-walking-forward` `screens[6].widget.options[1].why` | "Expanding wins narrowly in folds 2 to 7, up to and including the fold that holds the change. All six train only on days before the change, so more data gives steadier coefficients." | correct | Fold MSEs reproduced: expanding is lower in folds 2 to 7 (1.4678 < 1.4859, ..., 3.3607 < 3.3958) and higher in folds 8 to 10. `TimeSeriesSplit(10)` on 1,500 days: fold 7 tests days 956 to 1,091 and trains on days 0 to 955, so folds 2 to 7 all train before day 1,000. Script check "l6 S6 always.why (fix pass)". |

No `wrong` in the fix pass.

## Findings

1. `l5-shuffling-lies.json` | `screens[3].widget.options[3].why` | imprecise, minor | "Across 16 seeds the gap ranges from 1.2 to 3.4 times, always the same way." The 16 seeds are not named, and the range is not the fresh-seed range. | Seeds 0 to 15 give 1.22 to 3.36, which is the printed range. Fresh seeds 100 to 159 give 1.18 to 5.65 and seeds 200 to 299 give 1.09 to 4.30. The direction holds on all 176 seeds. The session 14 ruling asks a reliability claim to name its seeds or state the fresh-seed range. Script check "l5 S3 reliability claim". | Replace the line with: "You blamed the test period. Real trading always faces a new period; the shuffled test never does. Across seeds 0 to 15 the gap ranges from 1.2 to 3.4 times, always the same way."

2. `l6-walking-forward.json` | `quiz[0].widget.options[1].why` and `quiz[0].explain.text` | wrong, minor | "one never refitted for six years" and "predicting six years". The item's own prose says the fit predicts the other 1,360 days. | 1,360 trading days are 5.4 years at 250 or 252 days a year. The whole sample of 1,500 days is six years; the unrefitted stretch is not. A figure false at its printed precision counts as `wrong` under the session 14 ruling; nothing else on the item depends on it. Script check "l6 quiz1 six years". | `why`: "It is honest, but it measures a model nobody would trade, one never refitted in over five years." `explain`: "A walk-forward refits on the data available at each step, as the desk would. Fitting once on 140 days and predicting the next 1,360 measures a stale, small model, hence 2.24 against 1.74."

3. `l7-purging.json` | `screens[10].explain.text` | imprecise, minor | "On our volatility data the same change for a 20-day label raised the error from 10.31 to 14.47." The change on this screen is `gap=19` in a walk-forward. The two figures are from screen 8: blocked 50-fold CV, purged on both sides with an embargo of 5. | Replayed on `make_vol(7, h=20)` with the 5-neighbour model and `TimeSeriesSplit(n_splits=40, test_size=20)`: `gap=0` scores 9.22 and `gap=19` scores 14.07. The direction and size agree, but the printed pair belongs to another scheme. Script check "l7 S10". | "On our volatility data, purging a 20-day label in blocked folds raised the error from 10.31 to 14.47. A hit rate earned partly from overlapping labels should be rerun before anyone trades it."

4. `l9-knows-the-answer.json` | `screens[4].explain.text` | imprecise, minor | "For a day-0 prediction, a centred `vol_20d` leaks 10 days of the label." Ten days is right for the 21-day window drawn on the canvas. `vol_20d` is 20 returns (screen 2: "daily returns, days −19 to 0"). | pandas centres a window with offset $(w - 1) // 2$. `rolling(20, center=True)` covers days −10 to 9, so 9 label days; `rolling(21, center=True)` covers days −10 to 10, so 10. Run on pandas 2.2.3 for $w$ = 4, 5, 20 and 21. Script check "l9 S4 explain". | Last sentence: "For a day-0 prediction, this centred 21-day window leaks 10 days of the label."

5. `l9-knows-the-answer.json` | `screens[4].feedback.correct` | imprecise, minor | "The centred column is the trailing one moved $w // 2$ days earlier." True for odd $w$ only. | Same pandas run: $w = 20$ moves 9 days and $w = 4$ moves 1, which is $(w - 1) // 2$. The hidden tests use $w$ = 3, 5 and 21, all odd, so the grading is unaffected. Script check "l9 S4 fb.correct". | "The centred column is the trailing one moved $(w - 1) // 2$ days earlier: 10 days for $w = 21$."

6. `l10-scaling-with-future.json` | `screens[5].explain.text` | imprecise, minor | "test labels enter the features: 0.45 and 0.74 of $R^2$ from nothing." The bars are the leaky score minus the honest one. The sentence reads as if the leaky scores themselves were 0.45 and 0.74. | Selection, `make_noise` seeds 1 to 20 (the mean inflation 0.739 matches the bar): the leaky CV $R^2$ averages 0.26 and the honest one −0.48. The next two screens show leaky scores of 0.14 to 0.40, never 0.74. Script check "l10 S5 explain". | Middle sentence: "Target encoding and selection use $y$, so test labels enter the features: their scores sit 0.45 and 0.74 above the honest ones, 0.26 against −0.48 for selection."

7. `l11-dead-companies.json` | `screens[1].explain.text` | imprecise, minor | "by month 29 today's 45 lead by 13%. The first firm is delisted in month 30 and the last in month 114". Month 29 is a slider month; months 30 and 114 are panel rows, a convention the next screen introduces. | Slider month $m$ is the value after $m$ monthly returns. F48's −50% is in panel row 30, so it lands at slider month 31, and the caption's firm count stays 60 until month 32. The last delisting is row 114, slider month 115. The 13% lead is at slider month 29 (12.7%). Script check "l11 S1 explain". | Second sentence: "The first delisting loss lands at month 31 and the last at month 115, leaving 45."

8. `l12-too-many-models.json` | `screens[8].prose` | imprecise, minor | "The largest of $N$ standard normals seldom passes $\sqrt{2 \ln N}$." The bound holds for the mean of the largest. The largest itself passes it in one search in five to nine. | $P(\max_N Z > \sqrt{2\ln N}) = 1 - \Phi(\sqrt{2\ln N})^N$: 0.19 at $N = 3$, 0.12 at 40, 0.11 at 100, 0.10 at 1,000. $E[\max_N Z] \le \sqrt{2 \ln N}$ is the maximal inequality (Boucheron, Lugosi and Massart §2.5). Script check "l12 S8". | Third sentence: "The largest of $N$ standard normals averages less than $\sqrt{2 \ln N}$, and for $N = 40$ passes it about one time in eight."

### Checked and left as correct

- `l8-regime-shift` `quiz[1]`: "about 1.2 standard errors" is 0.04 / 0.032 = 1.25 by the item's printed standard error.
- `homework-1` `items[6]`: "about a third of the sd" is 0.0104 / 0.027 = 0.39, a loose gloss that changes no reading.
- `problems-3` `items[0]`: 4.49 and 2.31 sds follow from the printed sds 1.780 and 3.579 (exact values round to 4.50 and 2.30); true as stated under the printed-input ruling.
- `l2-rotating-folds` `screens[6]`: the extrapolation reading rests on the chart (both end folds high, shuffled folds level). The generator is not on the page, so the row's basis is the chart's own consistency.

9. `l10-scaling-with-future.json` | `screens[5].canvas.state.values.te`, `screens[5].canvas.state.caption`, `screens[5].explain.text`; quoted by `homework-3.json` `items[8].widget.model` | unverified, minor (added after the overlap read) | "Target encoding: 0.45", "a mean over 20 seeded datasets". No widget on the page and no committed number script builds those datasets, so the figure cannot be rebuilt. | In a design of my own (200 rows of noise, 50 columns, a category of equal groups encoded by its mean label, 5 shuffled folds, seeds 1 to 20) the inflation is 0.23 with 20 groups, 0.53 with 40 and 1.33 with 100. The scale leak is 0.00 and the PCA leak −0.01 in the same design. So the direction and ranking of the bars hold, and 0.45 is plausible, but its value depends on a design nobody can see. The selection bar is rebuilt: 0.739 over `make_noise` seeds 1 to 20. Script checks "l10 S5 own design" (passes) and "l10 S5 target-encoding bar 0.45 has a generator" (fails). | This needs more than a sentence. Either commit a number script that names the generator and seeds behind the scale, PCA and target-encoding bars, so the 0.45 is asserted. Or adopt the 40-group design above (`te_design` in the concepts script) and print its values: caption "Scale: 0.00. PCA: −0.01. Target encoding: 0.53. Selection: 0.74."; bar values −0.01 and 0.53; "0.53 and 0.74" in `screens[5].explain.text` (and in finding 6's fix); "added 0.53 to CV $R^2$" in `homework-3` `items[8]`; "its leak rounded to −0.01" in `review-3` `items[1]` option `pca` and "their leaks round to 0.00 and −0.01" in the explain.

## Changes after the blind commit

Blind commit `74a1efe`. After it I read `audit-validation-1-3.md`, `audit-validation-1-3-r2.md`, `review-2.1.md` (validation section), `review-problems-validation-1-3.md`, `review-holes-1.6-2.1.md` and `review-reuse-af-hits-reauthor-validation.md`.

- Finding 9 was added. Rounds 1 and 2 both marked the 0.45 bar `unverified` and asked for a number script. My blind ledger had passed the row on the basis "the course's number script, run and green". That basis does not hold: no number script names this lesson's target-encoding design. The three ledger rows are now `unverified`, the "left as correct" note on this screen is removed, and the script gained two checks (own design; generator present).
- Nothing else in the blind findings, verdicts or fixes was changed.

## Overlap with earlier reads

| | Count | Which |
|---|---|---|
| Found by this round only | 8 | findings 1 to 8: 1 wrong minor (finding 2), 7 imprecise minor |
| Found by both, same defect at the same site | 0 | |
| Found by earlier reads only, fixed before this round | 43 | round 1: 19 findings (20 less the withdrawn 15) and 4 observations; `review-2.1` 5 and `review-problems` 6; round 2: 6 new findings and the 3 follow-ups of its fix-pass read |
| Found by earlier reads only, still standing | 1 | the unverified 0.45 (rounds 1 and 2), not found blind here; now finding 9 |

Notes on the lineage.

- No earlier read names any of findings 1 to 8 at its site. Searched for: "16 seeds", "six years", "the same change", "vol_20d", "w // 2", "from nothing", "month 30", "seldom".
- Finding 7 sits in a sentence the round 1 fix pass wrote, at a site round 1 named for another defect (its finding 5: the lines part from the first months, not from month 30). The fixer's own note counts "chart month 29", so the two conventions were already mixed there.
- Finding 4's sentence and finding 5's line are original text. Round 1 noted that a trailing window shifted back `w // 2` passes every test of that widget, as an alternative solution, without testing even windows.
- Finding 2, the one `wrong`, is original text in a quiz item; no earlier read names it.
- The known limit of l6 test 6 (round 2 finding 1) was checked and not raised: its lines are true.

New `wrong` in this round: 1 (finding 2), and none from the fix-pass read. That is at the convergence limit of one new `wrong` per three levels.

## Gates

Run at the blind commit's content (base `8741223`; no content file was edited).

- Validator (`node tools/validate.mjs`): 0 errors, 6,503 warnings, exit 0. `content/manifest.json` unchanged.
- Number scripts (`run-number-scripts --only validation`): 4 of 4 passed, exit 0.
- Concepts scripts: `validation-L1-3-concepts.py` 375 checks, 0 failed, exit 0; `validation-L1-3-concepts-r2.py` 196 checks, 0 failed, exit 0; `validation-L1-3-concepts-r3.py` 433 checks, 9 failed, exit 1 (findings 1 to 9).
- `grade-all --code --file`, one run per code file under Pyodide (`l1` to `l12`, `homework-1` to `homework-3`): 0 failures, exit 0 for all 15. With my 27 mutants injected into a scratch copy of the course (`--root`): no `mutant-wrong-test` and no `mutant-passes`. A deliberately mislabelled mutant was caught, so the check was live.
- Voice (`voice-scan.py 35`, course folder): 0 sentences over 35 words, 0 explanations over three sentences.
- No playthrough: no content file was changed.

## Inbox

Two bullets appended blind to `docs/BACKLOG-INBOX.md` under "Raised later (audit validation r3)": the mutant-reach check runs on ai-strand files only (26 `byKey.test-N` lines here had no mutant; mine are in the concepts script), and a "seeded datasets" figure needs a number script that names its generator (finding 9, third round).


## Fix pass

Opus fixer, audit session 15, branch `fix-s15-validation-r3`, base `d0c2c60`. Each basis below is my own run or derivation; run files are in the round folder `validation-r3-fix`.

1. fixed differently | "Across data seeds 0 to 15 the gap ranges from 1.2 to 3.4 times, always the same way." "Data seeds" because screen 2 also names a shuffle seed (0). | The lesson's own `make_vol` prelude and `shuffled_vs_ordered` solution, shuffle seed 0: data seeds 0 to 15 give ratios 1.221 to 3.355, all above 1. Shuffle seeds 0 to 15 on data seed 7 give 2.19 to 2.30, so the printed range belongs to the data seeds.
2. fixed | True as stated: `wrong`. 1,360 / 252 = 5.40 years (5.44 at 250); the whole 1,500 days is 5.95 (6.00). `why`: "one never refitted in over five years"; explain: "predicting the next 1,360", the count in the item's own prose.
3. fixed differently | "On our volatility data, purging a 20-day label in blocked folds, with an embargo of 5, raised the error from 10.31 to 14.47." The embargo is named because screen 8's figures come from `purged_cv_mse(X, y, 50, 20, 5)` on `make_vol(7, h=20)`, expect `[10.3097, 14.467]` (its hidden test 4).
4. fixed | "For a day-0 prediction, this centred 21-day window leaks 10 days of the label." pandas 2.2.3: `rolling(21, center=True)` at day 0 covers days −10 to 10, so label days 1 to 10 of the label's 1 to 21; `rolling(20, center=True)` covers −10 to 9 (9 days).
5. fixed | "The centred column is the trailing one moved $(w - 1) // 2$ days earlier: 10 days for $w = 21$." Same pandas run: the shift is 1, 1, 2, 9, 10 for $w$ = 3, 4, 5, 20, 21, which is $(w - 1) // 2$; $w // 2$ fails at 4 and 20.
6. fixed differently | Middle sentence: "Target encoding and selection use $y$, so test labels enter the features and lift their scores 0.45 and 0.74 above the honest ones." I left out the "0.26 against −0.48" pair: the bar is the difference, which the new number script computes; the levels add a figure the screen does not need. The first sentence changed with finding 9.
7. fixed | "The first delisting loss lands at month 31 and the last at month 115, leaving 45." The lesson's `make_panel()`: the 15 dead firms' last returns (all −0.5) are in rows 30, 41, ..., 114; the panel's compounded all-firm mean reproduces the slider's `ia` line, where index $m$ is the value after rows 0 to $m - 1$. So the losses land at slider months 31 and 115; `cnt` reads 46 at month 115 and 45 from 116. The 13% lead at month 29 is 145.59 / 129.14 = 1.127.
8. fixed | "The largest of $N$ standard normals averages less than $\sqrt{2 \ln N}$, and for $N = 40$ passes it about one time in eight." $1 - \Phi(\sqrt{2 \ln 40})^{40} = 0.1239$, one in 8.1. $E[\max_N Z]$ by numerical integration: 0.8463 < 1.4823 ($N = 3$), 2.1608 < 2.7162 (40), 2.5076 < 3.0349 (100).
9. fixed differently | The bar now has a generator. New number script `docs/reports/validation-l10-leak-bars-numbers.py` uses the lesson's own `make_noise` (screen 7 prelude), seeds 1 to 20, unshuffled `KFold(5)`; each bar is CV $R^2$ with the step fitted on all rows minus CV $R^2$ with it refitted in each training fold. Selection: `make_noise(seed)`, 100 rows and 500 columns, `SelectKBest(f_regression, k=10)` then `LinearRegression`: 0.7390. The other three: `make_noise(seed, n=200, p=50)`. Scale (`StandardScaler`, `Ridge()`): 0.0001. PCA (`PCA(3)`, `LinearRegression`): −0.0134. Target encoding, a category of 40 groups of 5 rows (row $i$ in group $i$ mod 40, so each test fold holds one row of every group), each row mapped to its group's mean label: 0.4452, positive on every seed (0.40 to 0.48); fresh seeds 100 to 139 give a mean of 0.449, range 0.40 to 0.48. Two routes agree to 1e-9: target encoding by a dict of group means and by `np.bincount`; scale and PCA by scikit-learn and by plain NumPy (closed-form ridge, SVD). So 0.45 holds as printed. The PCA bar does not: it is −0.01, not 0.00. Changed with it: bar value `pca` −0.01; caption "Scale: 0.00. PCA: −0.01. Target encoding: 0.45. Selection: 0.74."; prose "Each is a mean over seeds 1 to 20 of pure noise, where target encoding uses 40 groups of 5 rows."; explain "their bars are 0.00 and −0.01: no inflation"; option `many` why and `byKey.many` "PCA uses all 50 columns and (still) does not inflate the score here" (the old "leaks nothing" also sat against screen 9's "Fitted on all rows, it has seen the test rows"); `review-3` `r-noise-select` option `pca` why "On the noise data of Lesson 10 it did not inflate the score: its bar was −0.01." `homework-3` `items[8]` "added 0.45 to CV $R^2$ on noise" is unchanged and asserted. The script asserts every one of these sites.

Course-wide search for the changed figures: "16 seeds" (problems-1 is the 3,000-flat resplit, another setting), "six years" (l6 `screens[10]`, 72 monthly blocks, correct), "10.31" (l7 screen 8, unchanged), "month 30" / "month 114" (l11 `screens[2]`, `quiz[0]` and `quiz[1]` count panel rows, the convention screen 2 sets), "0.45" and "0.00" for Lesson 10 (homework-3, review-3: handled above).

Keys and slips changed: none. The PCA bar is a canvas value, not a graded key. Tests added: none (no code finding).

Checks that read old text, updated to read the new: `validation-L1-3-concepts.py` l5.S3 (numbers after "ranges from"); `-r2.py` l5.s3.16-seeds ("seeds 0 to 15"), l10.s5.qualitative (|PCA bar| ≤ 0.01), l11.s1.explain (months first + 1 and last + 1); `-r3.py` l11 S1 explain (reads the new wording and checks 31, 115 and the count). `-r3.py` gained six "fix" checks, one per new sentence of findings 1 to 5 and 8.

Gates at the fix commit.

- Concepts scripts: `validation-L1-3-concepts.py` 375 checks, 0 failed, exit 0; `-r2.py` 196, 0 failed, exit 0; `-r3.py` 439, 0 failed, exit 0.
- New number script `validation-l10-leak-bars-numbers.py`: 11 checks, exit 0, about 3 s.
- `run-number-scripts --changed d0c2c60`: 19 of 19 passed, 0 new failures (run with `--timeout 600`; a first run at the default 150 s, beside the three concepts scripts and the playthroughs, timed out 3 scripts, which then passed).
- Validator: 0 errors, 6,503 warnings (as at the base). `content/manifest.json` not committed.
- Voice (`voice-scan.py 35`, course folder): 0 sentences over 35 words, 0 explanations over three sentences.
- `grade-all --code --file` on l5, l6, l7, l9, l10, l11, l12: 0 failures each (no code was edited).
- Playthrough desktop and `--mobile` of l5, l6, l7, l9, l10, l11, l12 and `review-3`: all passed.

Counts: fixed 5 (2, 4, 5, 7, 8), fixed differently 4 (1, 3, 6, 9), disputed 0.

## Fix-pass read

Range `d0c2c60..b6fe230`, course folder plus `docs/reports/validation-l10-leak-bars-numbers.py` and the changed lines of the three `validation-L1-3-concepts*.py` scripts. Read blind (nothing above this heading opened). Method: every changed string is a row; each figure was rebuilt with the venv Python from the lesson's own generator by a route that does not import the fixer's script (plain NumPy folds, least squares and SVD for the l10 bars; the lesson preludes for l5, l7 and l11; SciPy quadrature for l12; pandas for l9). Then the fixer's scripts were run: the new number script exits 0 (12 checks), `validation-L1-3-concepts-r3.py` exits 0 (439 checks, 0 failed). Validator 0 errors; voice scan 0 and 0.

The l10 bars, own rebuild (`make_noise(seed, 200, 50)` for scale, PCA and target encoding; `make_noise(seed)` for selection; unshuffled 5 folds; leaky minus honest mean $R^2$):

| Seeds | Scale | PCA | Target encoding | Selection |
|---|---|---|---|---|
| 1 to 20 (the lesson's) | 0.0001 | −0.0134 | 0.4452 | 0.7390 |
| 21 to 60 (fresh) | 0.0002 | −0.0121 | 0.4386 | 0.6863 |
| 101 to 140 (fresh) | 0.0001 | −0.0113 | 0.4484 | 0.6945 |

Per seed over all 100: scale within ±0.0006; PCA from −0.047 to 0.025; target encoding from 0.39 to 0.48; selection from 0.30 to 1.18. On seeds 1 to 20 the leaky and honest means are 0.14 and −0.31 for target encoding and 0.26 and −0.48 for selection, so "above the honest ones" is the accurate wording and "from nothing" was rightly dropped. The keyed claim (the two large leaks read $y$) holds on every fresh seed.

| # | Site | Claim | Verdict | Basis |
|---|---|---|---|---|
| 1 | l10 `screens[5].prose` | Each bar is a mean over seeds 1 to 20 of pure noise; target encoding uses 40 groups of 5 rows | correct | Own rebuild on seeds 1 to 20 gives the four bars; 40 groups of 5 is 200 rows, and each unshuffled test fold holds one row of every group. The seeds are named, as the ruling asks. |
| 2 | l10 `screens[5].canvas.state.values.pca` | −0.01 | correct | Mean −0.0134 on seeds 1 to 20; −0.012 and −0.011 on fresh seeds. |
| 3 | l10 `screens[5].canvas.state.caption` | Scale 0.00, PCA −0.01, target encoding 0.45, selection 0.74 | correct | 0.0001, −0.0134, 0.4452, 0.7390; matches the bar values and the prose. |
| 4 | l10 `screens[5].widget.options[many].why` | PCA uses all 50 columns and does not inflate the score here | correct | PCA mean is below zero on all three seed sets; "here" limits it to the bar. |
| 5 | l10 `screens[5].feedback.byKey.many` | Same claim | correct | As row 4. |
| 6 | l10 `screens[5].explain.text` | Scale and PCA bars are 0.00 and −0.01, no inflation; target encoding and selection lift their scores 0.45 and 0.74 above the honest ones | correct | Rebuild; leaky minus honest is what the bars plot. |
| 7 | l11 `screens[1].explain.text` | The first delisting loss lands at month 31 and the last at month 115, leaving 45 | correct | `make_panel()`: the first −50% return is in panel row 30 and the last in row 114; slider month m compounds rows 0 to m − 1, so they land at months 31 and 115. The caption count is 46 at month 115 and 45 from month 116. |
| 8 | l12 `screens[8].prose` | The largest of $N$ standard normals averages less than $\sqrt{2 \ln N}$, and for $N = 40$ passes it about one time in eight | correct | $E[\max] \le \sqrt{2 \ln N}$ for every $N$ (Jensen on the moment generating function); by quadrature 2.161 against 2.716 at $N = 40$. $1 - \Phi(2.716)^{40} = 0.1239$, one in 8.07. |
| 9 | l5 `screens[3].widget.options[luck].why` | Across data seeds 0 to 15 the gap ranges from 1.2 to 3.4 times, always the same way | correct | Lesson's `shuffled_vs_ordered(*make_vol(s), 0)`: ratios 1.221 to 3.355 on seeds 0 to 15; above 1 on all 60 fresh seeds 200 to 259 (1.09 to 4.26). |
| 10 | l6 `quiz[0].widget.options[fine].why` | Never refitted in over five years | correct | 1,360 days at 252 a year is 5.40 years; the lesson calls its 1,500 days six years. |
| 11 | l6 `quiz[0].explain.text` | Fitting once on 140 days and predicting the next 1,360 | correct | 1,500 − 140 = 1,360, as in the prose. |
| 12 | l7 `screens[10].explain.text` | Purging a 20-day label in blocked folds, with an embargo of 5, raised the error from 10.31 to 14.47 | correct | Screen 8 hidden test `purged_cv_mse(X, y, 50, 20, 5)` on `make_vol(7, h=20)` expects [10.3097, 14.467]; that function is blocked `KFold` with the purge and embargo. The wording now separates it from the walk-forward `gap=19` of this item. |
| 13 | l9 `screens[4].feedback.correct` | The centred column is the trailing one moved $(w - 1) // 2$ days earlier: 10 days for $w = 21$ | correct | pandas 2.2.3: `rolling(w, center=True).std().shift((w - 1) // 2)` equals the trailing column for w = 3, 4, 5, 20, 21; the old `w // 2` fails for even w. |
| 14 | l9 `screens[4].explain.text` | For a day-0 prediction, this centred 21-day window leaks 10 days of the label | correct | Window is days −10 to 10; the label covers days 1 to 21 (stated in the lesson); overlap is days 1 to 10. Naming the 21-day window removes the clash with `vol_20d`. |
| 15 | review-3 `r-noise-select` option `pca` why | On the noise data of Lesson 10 PCA did not inflate the score: its bar was −0.01 | correct | Rows 2 and 4. |
| 16 | review-3 `r-noise-select.explain.text` (unchanged, quotes the bar) | In Lesson 10, 10 of 500 inflated CV $R^2$ by 0.74 on average | correct | 0.7390 on seeds 1 to 20; fresh-seed means are 0.69, so "in Lesson 10" is the right scope. |
| 17 | homework-3 `items[8]` model answer (unchanged, quotes the bar) | Lesson 10's target-encoding leak added 0.45 to CV $R^2$ on noise | correct | 0.4452; 0.44 and 0.45 on fresh seeds. |
| 18 | `validation-l10-leak-bars-numbers.py` (new) | Asserts the four bars, caption, prose, explain, the two PCA lines, and the review-3 and homework-3 quotes | correct | Read in full: bars are pinned to the rounded means by equality, not a tolerance band; PCA line needs the rounded bar at or below zero; quoted strings are matched with the computed figures. Two routes per bar. It agrees with my rebuild to four places. Nothing weaker than the prose. |
| 19 | `validation-L1-3-concepts.py` l5.S3 line | Parses the range after "ranges from" | correct | The seed numbers 0 and 15 no longer shift the parsed figures; the check still compares 1.2 and 3.4 with the run. |
| 20 | `validation-L1-3-concepts-r2.py` three lines | l5 matches "seeds 0 to 15"; l10 allows a PCA bar within 0.01; l11 matches months first + 1 and last + 1 | correct | Each follows its content row; the l10 line is looser than the bar but row 18 pins the value. |
| 21 | `validation-L1-3-concepts-r3.py` l11 line and fix block | l11 months and counts 46 then 45; l5, l6, l7, l9, l12 fix sentences | correct | Ran: exit 0. Each assertion states the sentence and recomputes its figure (1,360 / 252, the screen 8 test, the pandas shift, $1 - \Phi^{40}$). |

Counts: 21 rows; 21 correct, 0 wrong, 0 imprecise, 0 misleading, 0 unverified.

Follow-ups: none. One note, not a finding: the new number script runs only seeds 1 to 20. The fresh-seed table above is the evidence that the keyed claim holds beyond them.
