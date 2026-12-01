# Concept audit, round 2 (blind): stat-learning L1 to L3

Blind commit: `9e29f82` (branch `audit-s15-stat-learning-r2`). Auditor: Fable, with no sight of the earlier reviews, audits, ledgers, author reports or the inbox until the ledger, script and findings below were committed.

## Files read

All 23 content files of levels 1 to 3 (`course.json` maps them): `l1-predict-or-explain`, `l2-training-error-lies`, `l3-bias-variance`, `l4-nearest-neighbours`, `review-1`, `homework-1`, `problems-1`; `l5-linear-as-learner`, `l6-making-features`, `l7-shrinking`, `l8-setting-to-zero`, `l9-scale-first`, `review-2`, `homework-2`, `problems-2`; `l10-predicting-a-probability`, `l11-the-boundary`, `l12-accuracy-not-enough`, `l13-calibration`, `l14-up-or-down`, `review-3`, `homework-3`, `problems-3`. The course is Stage 2 (topic 2.1), so the ledger is full. The fluency files belong to level 4 and are out of scope.

## Sources

- James, Witten, Hastie and Tibshirani, *An Introduction to Statistical Learning*, 2nd ed. (ISLR2): §2.1 to §2.2 (prediction and inference, training and test MSE, bias and variance, k-NN), §3.1 to §3.3 and §3.5, §4.3 to §4.4 (logistic regression, thresholds, ROC), §5.1, §6.1 to §6.2 (ridge, lasso, scaling), §7.1.
- Hastie, Tibshirani and Friedman, *The Elements of Statistical Learning*, 2nd ed. (ESL): §2.3 to §2.5, §3.2, §3.4.1 to §3.4.3, §3.8.6, §4.4, §7.2 to §7.3, §7.10.2.
- Casella and Berger, *Statistical Inference*: §7.3.1 (MSE of an estimator), §10.3 (large-sample test of a proportion).
- Papers: Hoerl and Kennard (1970); Tibshirani (1996); Friedman, Hastie and Tibshirani (2010); Zou and Hastie (2005); Elkan (2001), *The Foundations of Cost-Sensitive Learning*; Fawcett (2006), *An Introduction to ROC Analysis*; Hanley and McNeil (1982); Davis and Goadrich (2006); Brier (1950); Murphy (1973); Niculescu-Mizil and Caruana (2005); Kelly (1956); McNemar (1947); Pesaran and Timmermann (1992); Albert and Anderson (1984); Campbell and Thompson (2008); Gu, Kelly and Xiu (2020); Shmueli (2010).
- López de Prado, *Advances in Financial Machine Learning* (AFML): ch. 7 and ch. 11. scikit-learn 1.6.1, run in the session venv, for every claim about its behaviour.

## Ledger and script

- Ledger `docs/reports/audit-stat-learning-1-3-r2-ledger.md`: 4,203 rows. Verdicts: correct 4,192, wrong 1, imprecise 10, misleading 0, unverified 0. The 10 imprecise rows belong to 8 findings (finding 4 covers three lines).
- Script `docs/reports/stat-learning-L1-3-concepts-r2.py`: 317 checks, each reading the JSON at its path. 316 pass and 1 fails; the failing check is finding 1 and stays failing until the content changes. It prints 10 NOTE lines, the measurements behind the imprecise findings. Runtime about 40 seconds, fixed seeds.
- Simulations in the script: 40,000 training sets for lesson 3 at 1 hour, and 8,000 at 300 days; 40,000 runs of lesson 1's process; 1,000 panels for lesson 7's tuned-on-test screen; 200 to 400 fresh panels each for lessons 6, 9 and homework 1; 20 fresh seeds for lesson 13; 4,000,000 points for the 10-dimensional ball; 400,000 calibrated loans for the cost threshold; 300 runs of 200 pure-noise signals.
- Code widgets: `grade-all.mjs --code --file` on all 23 files, 0 failures. In the script the same hidden tests run in Python: every solution passes, every starter fails, all 12 authored mutants first fail the test they name, and every `byKey.test-N` line is reached. Nine wrong programs of my own (fit on all rows, test rows rescaled by their own range, `ddof=1`, alpha scored on training rows, test rows scaled by their own statistics, strict `>`, a tie counted as a win, a slice to `t + 2`, a test-mean baseline) all fail.

## Verdict

| severity | serious | minor | total |
|---|---|---|---|
| wrong | 0 | 1 | 1 |
| imprecise | 0 | 8 | 8 |
| misleading | 0 | 0 | 0 |

One `wrong`, minor, in a homework explanation. No graded key, slip value or accept line is wrong. The fix-pass read of round 1 finds no `wrong`; two of its sentences are `imprecise` and are findings 2 and 3 here.

## What was checked

**First check: lesson 3, `screens[0]`, the variance claim and the drawing.**

- *Is the claim true for the generator?* Yes, as a statement about variance. Over 40,000 training sets from `make_train`, the prediction at 1 hour has variance 0.51 at degree 1 and above 20 at degree 9. The degree-9 figure is heavy-tailed and unstable: 22.9 on this run of 40,000, about 129 on another of 200,000. Bias² is 5.83 at degree 1 and below 0.01 at degree 9, and degree 5 has the lowest total, 0.57. So the key ("average moves close to the truth, but they spread out more"), the U and the choice of degree 5 all hold on the generator.
- *How is it true?* Only through the tail. The typical degree-9 fit is tighter than the degree-1 line: IQR 0.58 against 0.91 bp, and the central 95% is 2.54 against 2.79 bp wide. The variance sits in the 1.7% of training sets whose fit misses by more than 3 bp, the sets with no early snapshot. In fresh batches of 200 sets, the degree-9 sd beats the degree-1 sd in 88% of batches and the degree-9 IQR is below the degree-1 IQR in every batch.
- *The lesson's 200 sets.* The arrays are exactly 200 sets from `default_rng(0)`. The sd of 0.87 at degree 9 rests on two sets (nos. 65 and 149, first snapshots at 1.53 and 1.55 hours). Without them it is 0.51 against 0.69 at degree 1. A fresh batch of 200 puts the degree-9 sd between 0.57 and 9.8 bp (5% to 95%), median 1.36; the lesson's 0.87 is at the 26th percentile, so the table's 0.750 and 1.111 are low draws of a quantity that 200 sets cannot pin down.
- *Is the drawing honest?* Partly. The 20 curves on `screens[0]` are real fits, nos. 60 to 79 of the 200, and nothing is doctored. The block was picked to contain the far-off fit no. 65 (prediction −0.73 bp); a random 20 holds such a fit with chance 0.29. The prose says only "20 of the curves are drawn". The why line and the explain do say that most degree-9 curves bunch and that a rare set sends one far off, which is the truth. Screens 1 and 2 still draw fits 0 to 19, where the degree-9 curves are the tighter set (sd 0.36 against 0.65). Verdict: the key is correct; the prose is `imprecise` because it does not say the block was chosen (finding 2), and the reliability sentence on `screens[4]` is `imprecise` because it gives no range (finding 3).

**Everything else.** Each of the 14 lessons, 3 review sets, 3 homework sets and 3 problem sets was read line by line. Every graded number and slip was recomputed from the mistake its line names, by hand in the read and again in the script for the keys. Checked in particular: nested-model arguments for training error (L1, L2, L5); the bias-variance derivation and its independence step; the k-NN tie rule and the ball volumes; minimum-norm OLS and the constant column in scikit-learn; ridge and lasso closed forms, the diamond geometry, `alpha_max` and `lambda = 2 n alpha`; unit invariance of OLS and trees; the cost threshold against 400,000 simulated calibrated loans; AUC as the pair count and as the area; `roc_curve`, `calibration_curve`, `log_loss` and `CalibratedClassifierCV` behaviour as stated; Murphy's decomposition on the k = 3 model; Kelly growth; the direction lesson's features, P&L and t statistics. Keyed claims about a model's effect were rerun on fresh seeds (lessons 3, 6, 7, 9, 13 and homework 1), following the session-14 ruling.

## Fix-pass read (round 1 fix)

Range `5b9f3c2..818eee2`, course folder, content strings. One row per changed claim. No `wrong`; two `imprecise` (findings 2 and 3).

| site | claim | verdict | basis |
|---|---|---|---|
| homework-1 `items[0].explain.text` | On average training MSE at the chosen degree is below test MSE; above on seeds 1, 4 and 5 | correct | seeds 1, 4, 5 give 0.2836 > 0.2598, 0.3307 > 0.1963, 0.3451 > 0.2863; 400 fresh seeds: mean 0.34 against 0.39 |
| l1 `screens[0].widget.options[1].why` | test error is lower about one time in three | correct | 33.3% of 40,000 runs of `make_days` |
| l10 `screens[5].hints[2].text` | odds 0.05263 × 1.824 = 0.0960 | correct | 0.05/0.95 = 0.052632 |
| l10 `screens[6].explain.text` | `C` is the inverse: smaller `C`, stronger penalty | correct | scikit-learn 1.6 `LogisticRegression`; slope grows with `C` on separated data |
| l10 to l14, homework-3 `feedback.byKey.error` (14 lines) | "Your code did not load, so no test ran" | correct | the line names a load failure, the case in which it is shown |
| l11 `screens[0].hints[2].text` | the line moves parallel, up and to the left | correct | cover on the boundary rises as ln(t/(1 − t)) falls |
| l11 `screens[9].explain.text` | false alarm £300, missed winner £200: t = 300/(300 + 200) | correct | Elkan (2001) with c_FP = 300, c_FN = 200 |
| l12 `screens[5].widget.options[1].why` | a higher threshold usually raises precision | correct | not monotone in general (Davis and Goadrich 2006) |
| l12 `screens[7]` mutants, `byKey.test-2` | no guard fails test 2 first | correct | both mutants first fail test 2 |
| l12 `screens[8].explain.text` | `roc_curve` gives one point per distinct score with `drop_intermediate=False`; fewer by default | correct | 619 points for 618 distinct scores (one is the origin); 334 by default |
| l13 `screens[8]` mutants, `byKey.test-2` | p = 1 needs the capped bin index | correct | both mutants first fail test 2 |
| l14 `screens[1].prose` | the 5-day return is the sum of five daily returns | correct | matches the table and `make_features` |
| l14 `screens[2]` mutants, `byKey.test-1` | row count 980, loop to day n − 2 | correct | both mutants first fail test 1 |
| l14 `screens[3]` test 4, mutant, `how`, `byKey.test-4` | scaler fitted on all rows fails the test with larger late returns | correct | mutant first fails test 4; the solution gives (0.58, 0.54) |
| l14 `quiz[0]` option, why, explain | shuffled folds train on later days; flattery small for one-day labels, larger for long horizons | correct | AFML ch. 7 |
| l2 `screens[3].question`, `explain.text` | degree 29 interpolates 30 points at different times; two snapshots share 1.2 hours | correct | training rows at t = 1.2 have spreads 6.63 and 5.68 |
| l2 `screens[5].explain.text` | no fit beats 0.36 on average; the true curve scores 0.33 on these 60 days, degree 5 dips to 0.31 | correct | 0.3271 and 0.3074 |
| l2 `screens[6]` prose, test 7, mutant, `how`, `byKey.test-7`, explain | tie goes to the lower degree; the winning test MSE is flattering | correct | mutant first fails test 7; ESL §7.2 |
| l2 `summary.ideas[2]`, `formula.name`, `formula.note`, `trap` | "on average" the test error cannot fall below the noise; degree n − 1 interpolates n rows at different x | correct | E[(Y − g)²] ≥ σ²; Lagrange interpolation |
| l3 `screens[0].title`, `prose` | 200 sets fitted, 20 curves drawn | imprecise | finding 2: the 20 are a chosen block, nos. 60 to 79 |
| l3 `screens[0]` canvas (20 curves) | the drawn curves | correct | they are fits 60 to 79 of the seed-0 run, constants matched to 5e-10 |
| l3 `screens[0].canvas.derive.caption` | "over 200 training sets" | correct | arrays reproduced from seed 0 |
| l3 `screens[0].widget.options[1].why`, `feedback.byKey.better` | most degree-9 curves bunch, a rare set sends one far off | correct | IQR 0.58 against 0.91; 1.7% of sets miss by more than 3 bp |
| l3 `screens[0].widget.options[3].why` | the training sets are the same | correct | same 200 sets at every degree |
| l3 `screens[0].explain.text` | a set with no snapshot before 1.5 hours sends its curve far off | correct | the two far-off sets start at 1.53 and 1.55 hours |
| l3 `screens[4].prose` | 200 sets measure the high-degree variance poorly; the sum estimates the expected error | imprecise | finding 3: no range is given |
| l3 `screens[8].feedback.correct`, `byKey.noise` | bias² stays near 5.6 | correct | 5.562 on seed 0; 5.57 over 8,000 sets |
| l3 `summary.ideas[2]` | more data does not shrink the bias of a model too stiff for the truth | correct | ESL §7.3 |
| l4 `screens[4]` test 8, mutant, `how`, `byKey.test-8` | (2, 2) is 2.83 away, nearer than (0, 2.9); city-block picks the wrong row | correct | city-block distances 3, 4, 2.9; mutant first fails test 8 |
| l4 `screens[11].hints[0].text` | which number was fixed without checking on held-out days | correct | wording |
| l5 `screens[2]` mutants, `byKey.test-1`, `byKey.test-2` | the test mean scores 1.0 on test 1; a guess from the test rows scores 0 on test 2 | correct | both mutants first fail the tests named |
| l5 `screens[3].widget.accept` | 1 − 10.4588/10.8455; the rounded bars give 3.59% | correct | 0.03566 and 0.03594 |
| l6 `screens[1].feedback.correct` | share D is a calm share that fell | correct | mom −1.5, vol −2.0 |
| l7 `screens[8].prose` | "lesson 5's 40 candidate features" | correct | the 30-row case is on lesson 5, screen 7 |
| l7 `quiz[2].explain.text` | excess and raw returns would give different forecasts, even after the cash rate is added back | correct | a penalised intercept is not shift-equivariant |
| l7 `quiz[3].feedback.byKey.minus` | 0.15 is the part ridge removes, 0.45 × 150/450 | correct | arithmetic |
| l8 `screens[3].explain.text` | scikit-learn's lasso solver repeats the soft-threshold step | correct | Friedman, Hastie and Tibshirani (2010) |
| l8 `screens[4].feedback.byKey.E1` | B lies outside the outer ellipse | correct | Q(0.3, 0.7) = 0.91 > 0.76 |
| l8 `screens[6]` test 6, mutant, `how`, `byKey.test-6` | feature 0 starts smaller, feature 1 reaches 0 first, at alpha 0.6 | correct | OLS slopes 0.2 and 1; zero at alpha ≥ 10 and ≥ 0.5; mutant first fails test 6 |
| l9 `screens[5].explain.text`, `summary.ideas[2]` | a pipeline fitted on training rows keeps the scaler off the rest | correct | 8.7437 against 8.7447 reproduced |
| review-3 `items[9].widget.options[1].why` | each fold trains on days after its test days | correct | AFML ch. 7 |

## Findings

1. homework-1 | `items[4].explain.text` | wrong, minor | "In 10 dimensions the same 10% needs a ball of radius about 0.72." The 0.72 comes from setting the 10-ball's volume to 0.1, but that ball is wider than the cube, as the next sentence says, so part of it holds no days. | Over 4,000,000 points spread evenly in the unit cube, 10% lie within 0.731 of the centre; the ball of radius 0.7233 holds 9.1% (script check `hw1.i4.explain-10d-radius`, the one failing check). The conclusion, that neighbours stop being local, is unchanged. | Replace the explain with: "Area $\pi r^2 = 0.1$ gives $r \approx 0.178$. In 10 dimensions the same 10% needs a radius of about 0.73. That is wider than the cube's half-width 0.5, so the neighbours stop being local."

2. l3-bias-variance | `screens[0].prose` | imprecise, minor | "20 of the curves are drawn" hides that the block was chosen. The 20 are fits 60 to 79, which hold one of the two far-off degree-9 fits; the degree-9 spread a learner sees is that one curve. | Constants of the drawn curves match fits 60 to 79 of the seed-0 run. Block sd at 1 hour: 0.87 at degree 1 and 1.67 at degree 9; block 0 to 19 gives 0.65 and 0.36. A random 20 holds a fit more than 3 bp off with chance 0.29 (script notes `l3.s0.tail`, `l3.s0.drawn`). The key itself is right: population variance 0.51 against more than 20. | Replace the prose with: "The spreads from last lesson, with the true curve $f$ dashed. We drew 200 fresh training sets of 30 snapshots and fitted the same degree to each. The 20 curves drawn are sets 61 to 80, picked because they include one of the rare far-off fits. Move the degree and read the caption at $x_0 = 1$ hour."

3. l3-bias-variance | `screens[4].prose` | imprecise, minor | "200 sets measure it poorly" is a reliability claim with no range, and the table and chart print 0.750 and 1.111 for degree 9 as if settled. A learner cannot tell that the run is a low draw. | Fresh batches of 200 sets put the degree-9 sd at 1 hour between 0.57 and 9.8 bp (5% to 95%), median 1.36; the lesson's 0.87 is at the 26th percentile; the variance over 40,000 sets is above 20 (script note `l3.s0.fresh-200`). Ruling of session 14: a reliability claim names its seeds or states the fresh-seed range. Degree 5 still wins in 86% of batches, so the screen's key stands. | Replace the fourth sentence of the prose with two: "At high degree a rare training set with no early snapshot sends the curve far off, so 200 sets measure it poorly. Fresh batches of 200 put degree 9's sd anywhere from about 0.6 to 10 bp, and usually above our 0.87."

4. l2-training-error-lies | `screens[7].widget.options[1].why`, `screens[7].feedback.byKey.best`, `screens[7].hints[1].text` | imprecise, minor | "Zero error … is guaranteed with 30 terms on 30 rows" and "zero error, whatever the data" drop the condition that the 30 terms are linearly independent. The same lesson shows the exception four screens earlier. | A square design matrix solves $Xb = y$ for every $y$ only at full rank. On the lesson's own 30 rows, 30 polynomial terms leave training MSE 0.038, because two rows share $t = 1.2$ (script note `l2.s7.guaranteed`). Day-of-week and month dummies with an intercept are collinear too. | `options[1].why` and `feedback.byKey.best`: "Thirty independent terms always fit 30 rows exactly, whatever the targets. Zero error on the fitted rows says nothing about new days." `hints[1].text`: "With as many independent terms as rows, the fit interpolates: zero error, whatever the targets."

5. l5-linear-as-learner | `summary.ideas[2]` | imprecise, minor | "Extra columns always lower training error" overstates the nested-model result; the lesson's own quiz says "cannot rise". | A column in the span of the others leaves the training error unchanged (script note `l5.summary.always-lower`); ESL §7.2. | "Extra columns never raise training error, but past a point they raise test error. With more columns than rows, OLS fits the noise exactly."

6. l9-scale-first | `screens[4].explain.text` | imprecise, minor | "Index 2, size, is gone. Once every feature is in standard deviations, its tiny noise effect is not worth the charge" reads as what scaling does in general. It holds on `make_raw(2)` only. | On 300 fresh `make_raw` panels the scaled lasso at $\alpha = 0.1$ keeps size, which has no effect, in 53%; the screen's own hidden tests keep index 2 on seeds 1, 3, 4 and 5. What is reliable is the raw-lasso half of the story: it keeps size and zeroes turnover on every panel (script checks `l9.s1.raw-lasso`, note `l9.s4.size-gone`). Session-14 ruling on fresh seeds. | "On this panel index 2, size, is gone: in standard deviations its chance fit is below the charge. On other panels it survives about half the time, as in the hidden tests, because noise can clear a small $\alpha$. A pipeline is also a guard: whatever rows you fit it on are the only rows its scaler learns from."

7. l14-up-or-down | `screens[0].prose` | imprecise, minor | "Drift is 0.04% a day" names the constant `mu` of `simulate`, not the average return a learner will take it to be. | With `phi = -0.05` and `gam = -0.03` the mean daily return is $\mu/(1 - \phi - 5\gamma) = 0.0004/1.2 = 0.033\%$; 400,000 simulated days average 0.032% (script check `l14.s0.generator-mean`, note `l14.s0.drift`). | Replace the second sentence with: "The mean return is about 0.03% a day and volatility 1%, with a small pull back after rises."

8. l14-up-or-down | `screens[5].prose` (the same rule is keyed in `screens[10]`, review-3 `items[8]`, homework-3 `items[0]` and `items[7]`, problems-3 `items[2].parts[2]`) | imprecise, minor | The $t$ statistic treats the base rate as a known chance $p_0$ and the hits as independent draws at that chance. Here 0.54 is the up share of the same 250 days, and the model differs from "always up" only on its down calls. The keyed numbers are right for the stated formula; the formula is a rough rule and the lesson does not say so. | The exact comparison with "always up" counts the disagreements (McNemar 1947): the model is right on 55 of its 105 down calls and wrong on 50, so $(55 - 50)/\sqrt{105} = 0.49$, against the keyed 0.63. In problems-3 the paired figure is $(66 - 44)/\sqrt{110} = 2.10$ against the keyed 2.75 (script notes `l14.s5.paired`, `pr3.i2.paired`). No conclusion in the course changes. Pesaran and Timmermann (1992) is the standard test. | Add one sentence at the end of the prose: "This is a rough rule: it treats 0.54 as a known chance, though both rates come from the same 250 days." A fuller fix would teach the paired count on one new screen after `screens[5]`; it is not needed for the level.

9. homework-2 | `items[4].explain.text` | imprecise, minor | "The fall is 0.0244, here from the noise feature's estimate shrinking towards its true 0" credits one coefficient with the whole gain. | The fall is 0.0100 from the real feature (0.5 lands exactly on its true 0.4) and 0.0144 from the noise feature (script note `hw2.i4.explain`). | "Ridge gives 0.4 and 0.16, errors 0 and 0.16: $0.0256$. OLS errors 0.1 and 0.2 give $0.05$. The fall is 0.0244: 0.0100 from the first estimate landing on its true 0.4 and 0.0144 from the noise estimate shrinking towards 0."

## Overlap with earlier reads

Read after commit `8c8641e`, which holds the ledger, the script and the findings above: `audit-stat-learning-1-3.md` (round 1, its 29 findings and its fix pass) and its ledger header, and by search for the phrases and sites of each finding: `review-2.1.md`, `review-problems-stat-learning-1-3.md`, `answers-2026-11-03.md`, `review-delta-ac-3.md`, `critical-review-fable-5-2.md` and the author reports `stat-learning-1.md` to `stat-learning-3.md`. Round 1 counted 15 conceptual findings in the reads before it, so the earlier reads hold 44 on these 23 files, all fixed before this base commit. The round 1 script still passes at this commit, so those fixes hold.

| conceptual findings | count |
|---|---|
| found by this audit only | 8 |
| found by an earlier read only | 43 |
| found by both | 1 |

- **Both (1).** Finding 3 is round 1's finding 6 at the same site (`l3` `screens[4].prose`, the 200-set variances at high degree). The fix named the rare training set and said "estimated"; it gave no range, which is what remains.
- **This audit only (8).** Findings 1, 2, 4, 5, 6, 7, 8 and 9. Finding 2 is at the site of round 1's finding 5 but is a different defect: round 1 found the picture (fits 0 to 19) at odds with the caption; the fixer redrew fits 60 to 79 on purpose ("which hold fit 65") and the prose does not say so. It is text of the fix pass, counted in the fix-pass read.
- **New `wrong`: 1.** Finding 1, the 10-dimension radius. `review-2.1.md` lists "the 10-dimension radius 0.72" among the numbers it checked and passed, by the ball-volume reading. Under the strict count of session 14 it is new. Round 1 did not report it.
- **Fix-pass read.** No `wrong` in the round 1 fix text; two `imprecise` (findings 2 and 3).

So this round has one new `wrong` on three levels, and none from the fix-pass read.

## Gates

- `node tools/validate.mjs`: 0 errors, 6,491 warnings repository-wide (`content/manifest.json` restored afterwards).
- `node tools/run-number-scripts.mjs --only stat-learning`: 8 of 514 scripts, 8 passed, 0 new failures, exit 0.
- `docs/reports/stat-learning-L1-3-concepts-r2.py`: 317 checks, 316 pass, 1 fails (`hw1.i4.explain-10d-radius`, finding 1), 10 notes, exit 1. It passes once finding 1 is fixed.
- `docs/reports/stat-learning-L1-3-concepts.py` (round 1): 1,322 checks, 1,322 pass, exit 0.
- `node tools/grade-all.mjs --local-cdn <pkgs> --code --file <path>` on each of the 23 files: 0 failures on every file.
- No playthrough and no voice scan: content is unchanged. The fix texts above were written to the voice rules (British English, no em-dashes, no exclamation marks, sentences under 35 words, three-sentence explains).
- Inbox: one bullet appended to `docs/BACKLOG-INBOX.md` under "Raised later (audit stat-learning r2)": a fresh-seed helper for single-panel claims, a class now seen three times in this course's audits.

## Fix pass

Opus fixer, branch `fix-s15-stat-learning-r2`, base `182df76`, content commit `471aa7d`. Own simulations in the scratchpad round folder `stat-learning-r2-fix` (`sim_l3.py`, `sim_early.py`, `sim_ball.py`, `sim_l9_l14.py`), seeds independent of the auditor's.

1. fixed | homework-1 `items[4].explain.text`: "needs a radius of about 0.73". True as stated by the auditor: the ball of volume 0.1 has radius 0.7233 ($r^{10} = 12/\pi^5$) and holds 9.14% of the cube; the 10% quantile of distance from the centre is 0.7308 on 8,000,000 uniform points (eight batches 0.7303 to 0.7313) and 0.7309 by numerical convolution of the law of $\sum u_i^2$, $u_i \sim U(-\tfrac12, \tfrac12)$.
2. fixed differently | l3 `screens[0].prose`: "The 20 curves drawn here were picked to include one of the rare training sets whose degree-9 curve swings far off." I do not number the block (sets 61 to 80) since a learner cannot use it. Basis: the drawn constants are fits 60 to 79 (0-based) of the seed-0 run; fit 65 predicts −0.73 bp at degree 9 (16.82 at degree 7; not beyond 3 bp at degree 8, hence "degree-9"). Block sd at 1 hour 0.87 at degree 1 and 1.67 at degree 9; without fit 65 it is 0.69 and 0.44. For consistency `screens[2].canvas.state.caption` now reads "Degree 5: the first 20 of the 200 fits" (it draws fits 0 to 19); screen 1 draws the same block at degree 1 and its caption names only the 200-fit statistics. Neither shows degree 9. The canvas is left alone: it is a correct picture of real fits once the prose says how they were chosen, and redrawing a random block would hide the wild fit that the key, the why lines and the explain refer to.
3. fixed differently | l3 `screens[4].prose`: the old fourth and last sentences become "At degree 9 most fits bunch more tightly than the degree-1 lines, but a rare training set with few early snapshots can send one far off. Variance averages squared distances from the average prediction, so those rare swings make degree 9's variance larger than the line's. They also make it hard to measure from 200 sets. In nine fresh batches of 200 out of ten, degree 9's sd lands between about 0.6 and 10 bp; most land above our 0.87. Bias² plus variance plus noise estimates the expected test error." Basis (ISLR2 §2.2.2 for variance as the spread of $\hat f(x_0)$ over training sets; 200,000 fresh sets, seed 77): degree-9 IQR 0.58 against 0.92 at degree 1, central 95% 2.50 against 2.79; 1.6% of sets miss by more than 3 bp and carry 99.7% of the degree-9 variance; without them the variance is 0.29 against 0.51, with them it is 45 to 149 per quarter of the run. Over 1,000 batches of 200, degree-9 sd 5% to 95% is 0.575 to 10.1 bp, 74% exceed 0.87, and degree 9 beats degree 1 in 87%. "Few early snapshots" replaces "no early snapshot": on 100,000 sets, 89% of far-off fits have at most two snapshots before 1.5 hours, but only 18% have none.
4. fixed | l2 `screens[7]` `options[1].why`, `feedback.byKey.best`, `hints[1].text`: auditor's text. Basis: a square design solves $Xb = y$ for every $y$ only at full rank (Axler ch. 3); the lesson's own 30 rows share $t = 1.2$ twice.
5. fixed | l5 `summary.ideas[2]`: "never raise". Basis: the larger model's column space contains the smaller one's, so its least-squares residual is no larger (ESL §3.2); a column in the span leaves it unchanged.
6. fixed differently | l9 `screens[4].explain.text`: "On this panel index 2, size, is gone: in standard deviations its chance link to the return is too weak to pay the charge. On other panels chance often makes that link strong enough, and size survives, as in four of the five hidden tests." I give no share, since my 600 fresh panels (seeds 1000 to 1599) keep size at $\alpha = 0.1$ in 59% against the auditor's 53% on 300. Basis: the five hidden tests' expected supports (seed 2 drops index 2; seeds 1, 3, 4, 5 keep it) rerun in scikit-learn 1.6.1; the lasso zeroes a scaled coefficient when its covariance with the partial residual is at most $\alpha$ in size (KKT condition for scikit-learn's objective) (Friedman, Hastie and Tibshirani 2010).
7. fixed differently | l14 `screens[0].prose`: "The long-run mean return is about 0.03% a day and volatility 1%, with a small pull back after rises." "Long-run" added because seed 27's own 1,000 days average 0.066%. Basis: $m = \mu/(1 - \phi - 5\gamma) = 0.0004/1.2 = 0.0333\%$ (the week sum includes the previous day); 400 runs of `simulate` average 0.0334% with sd 1.003%.
8. fixed differently | l14 `screens[5].prose`, appended: "The test is a rough guide: it treats 0.54 as a known chance, though both rates come from the same 250 days." Basis: both 0.56 and 0.54 are shares of the 250 test days ($0.0316 = \sqrt{0.25/250}$); the paired count (McNemar 1947) gives 0.49 against 0.63. The keyed sites are unchanged.
9. fixed | homework-2 `items[4].explain.text`: the fall is 0.0100 + 0.0144. Basis: OLS squared errors $0.1^2 = 0.01$ and $0.2^2 = 0.04$; ridge $0^2 = 0$ and $0.16^2 = 0.0256$; differences 0.0100 and 0.0144, total 0.0244.

Counts: fixed 4, fixed differently 5, disputed 0.

Keys and slips changed: none. Hidden tests added: none (no finding shows a wrong program passing).

Checks updated: round 1 script `h1.4.explain.ten-dimension-radius` hard-coded "0.72" from the ball volume; it now reads the radius from the JSON and compares it with the in-cube 10% quantile (2,000,000 points, seed 41).

Gates:
- `docs/reports/stat-learning-L1-3-concepts-r2.py`: 317 checks, 0 failed, exit 0.
- `docs/reports/stat-learning-L1-3-concepts.py`: 1,322 checks, 1,322 pass, exit 0.
- `run-number-scripts --changed 182df76`: 14 scripts, 14 passed, 0 new failures; `--only stat-learning`: 8 of 8 passed.
- Validator: 0 errors (6,494 warnings, +3 on base, all advisory: l3 `screens[4].prose` over 60 words (116), and a sentence of 20 words or more in l3 `screens[0].prose` and l9 `screens[4].explain.text`, each under the 35-word gate); manifest restored.
- Playthrough: l2, l3, l5, l9, l14 (`--lesson`) and homework-1, homework-2 (`--set`), desktop and `--mobile`: all passed.
- Voice scan 35: 0 sentences over 35 words, 0 explanations over three sentences.
- `grade-all --code --file`: 0 failures on each of the 7 edited files.

## Fix-pass read

Range `182df76..471aa7d` (course folder) and the changed lines of `docs/reports/stat-learning-L1-3-concepts.py` in `182df76..b73636f`, read blind by a fresh reader. Method: every changed sentence is a row; numbers recomputed with the venv Python; the l3 claims checked on the lesson's own generator (`make_train`, `np.polyfit` on `t/4.25 - 1`) with seed 0 and with 8,000 fresh batches of 200 (seeds 500000 to 503999 and 900000 to 903999); drawn curves matched to training sets by evaluating each canvas expression against the seed-0 fits. Gates at d2b5caa: validator 0 errors, voice scan 0 and 0, `run-number-scripts --only stat-learning` 8 of 8 passed.

| # | Site | Claim | Verdict | Basis |
|---|---|---|---|---|
| 1 | homework-1 `items[4].explain.text` | In 10 dimensions the same 10% needs a radius of about 0.73 | correct | Share of a uniform unit cube within r of its centre: 10% quantile 0.7310 (four seeds of 4,000,000 points: 0.7310, 0.7309, 0.7310, 0.7309) and 0.7309 by FFT convolution of the density of U². The ball formula gives 0.7233, but that ball leaves the cube (r > 0.5), so it holds less than 10%. |
| 2 | concepts script lines 376 to 379 | Comment "in-cube quantile (about 0.731), not the ball-volume radius 0.7233"; check reads the printed radius and compares within 0.006 | correct | Both figures recomputed as in row 1. The check accepts 0.73 and rejects 0.72 (off by 0.011) and 0.74 (off by 0.009). The regex matches once. |
| 3 | homework-2 `items[4].explain.text` | The fall is 0.0244: 0.0100 from the first estimate landing on its true 0.4 and 0.0144 from the noise estimate shrinking towards 0 | correct | Ridge factor 100/125 = 0.8: 0.5 to 0.4, 0.2 to 0.16. First term 0.1² − 0 = 0.0100; second 0.2² − 0.16² = 0.0144; sum 0.0244. |
| 4 | l14 `screens[0].prose` | The long-run mean return is about 0.03% a day | correct | Stationary mean μ/(1 − φ − 5γ) = 0.0004/1.2 = 0.0333%. A 400,000-day run of `simulate` gives 0.032%. |
| 5 | l14 `screens[0].prose` | Volatility 1%, with a small pull back after rises | correct | Same run: sd 1.005%; mean return after a rise −0.028%, after a fall +0.096%. |
| 6 | l14 `screens[5].prose` | The test is a rough guide: it treats 0.54 as a known chance, though both rates come from the same 250 days | correct | The base rate 135/250 and the model's 0.56 are both measured on test days 750 to 999 (screen 3 trains on 730 rows and tests on the last 250). A one-sample z test with p₀ fixed ignores the sampling error of the base rate and the pairing. Casella and Berger, section 10.3. |
| 7 | l2 `screens[7].feedback.byKey.best`, sentence 1 | Thirty independent terms always fit 30 rows exactly, whatever the targets | correct | A 30 by 30 design with linearly independent columns is invertible, so Xb = y has a solution for every y. "Independent" carries the needed hypothesis (dummies with an intercept can be collinear). |
| 8 | l2 `screens[7].feedback.byKey.best`, sentence 2 | Zero error on the fitted rows says nothing about new days | correct | Follows from row 7: the fit is exact for any targets, pure noise included. |
| 9 | l2 `screens[7].hints[1].text` | With as many independent terms as rows, the fit interpolates: zero error, whatever the targets | correct | As row 7. |
| 10 | l2 `screens[7].widget.options[1].why` | Same two sentences as rows 7 and 8 | correct | As rows 7 and 8. |
| 11 | l3 `screens[0].prose` | We drew 200 fresh training sets of 30 snapshots and fitted the same degree to each | correct | Seed 0, 200 sets: means and sds at 1 hour reproduce the canvas `M` and `S` arrays to 4 dp for all ten degrees. |
| 12 | l3 `screens[0].prose` | The 20 curves drawn here were picked to include one of the rare training sets whose degree-9 curve swings far off | imprecise | The drawn curves are sets 60 to 79 of the seed-0 batch, and set 65 (no snapshot before 1.53 hours) predicts −0.73 bp at 1 hour. At 1 hour that is rare: 1.5% of 8,000 fresh sets miss f by more than 3 bp. But the sentence does not say "at 1 hour", and on this canvas at degree 9 eleven of the 20 drawn curves leave the 0 to 9 bp frame somewhere (set 69 reaches 42.9, set 68 −39.9). About half of all degree-9 fits do so (0.485 on seed 0, 0.485 and 0.511 on two fresh runs of 4,000). See follow-up 1. |
| 13 | l3 `screens[2].canvas.state.caption` | Degree 5: the first 20 of the 200 fits | correct | The 20 expressions match sets 0 to 19 of the seed-0 batch at degrees 1, 5 and 9 (largest gap under 1e-5 on an 18-point grid). |
| 14 | l3 `screens[4].prose` | At degree 9 most fits bunch more tightly than the degree-1 lines | correct | At 1 hour, which the chart's axis names: interquartile range 0.57 bp at degree 9 against 1.08 at degree 1 on seed 0; smaller at degree 9 in all 8,000 fresh batches (medians 0.58 and 0.90). 92.5% of degree-9 predictions lie within 1 bp of their median, against 86.1% at degree 1. |
| 15 | l3 `screens[4].prose` | A rare training set with few early snapshots can send one far off | correct | 800,000 fresh sets: 1.6% lie more than 3 bp from the median. The chance is 0.93 with no snapshot before 1.5 hours, 0.43 with one, 0.06 with two and 0.0002 with five or more. |
| 16 | l3 `screens[4].prose` | Variance averages squared distances from the average prediction, so those rare swings make degree 9's variance larger than the line's | correct | Pooled over 800,000 fresh sets: degree-9 variance 137 bp² against 0.51 at degree 1. With the far-off 1.6% removed it is 0.29, below the line's 0.51, so the swings are the cause. In a single batch of 200 the degree-9 variance is the larger in 87% of batches. |
| 17 | l3 `screens[4].prose` | They also make it hard to measure from 200 sets | correct | The pooled degree-9 variance over ten blocks of 80,000 sets runs from 48 to 569 bp². |
| 18 | l3 `screens[4].prose` | In nine fresh batches of 200 out of ten, degree 9's sd lands between about 0.6 and 10 bp | correct | 5% and 95% quantiles of the batch sd: 0.585 and 9.96 (seeds 500000 on), 0.583 and 10.58 (seeds 900000 on). Share inside 0.6 to 10: 0.891 and 0.882. |
| 19 | l3 `screens[4].prose` | Most land above our 0.87 | correct | Share of fresh batches with sd above 0.8663: 0.734 and 0.730; median 1.33. |
| 20 | l3 `screens[4].prose` | Bias² plus variance plus noise estimates the expected test error | correct | E[(Y − f̂)²] = bias² + variance + σ² at fixed x₀ (Hastie, Tibshirani and Friedman, section 7.3); the series `tot` equals `b2 + var + 0.36` at every degree. |
| 21 | l5 `summary.ideas[2]` | Extra columns never raise training error | correct | Least squares over a larger column space cannot have a larger residual sum; it can be equal (a column in the span of the others), so "never raise" is right where "always lower" was not. |
| 22 | l9 `screens[4].explain.text`, sentence 1 | On this panel index 2, size, is gone: in standard deviations its chance link to the return is too weak to pay the charge | correct | `make_raw(2)`, first 300 rows, α = 0.1: support [0, 1, 3, 4]; size has no term in the generator and its sample correlation with the return is 0.036. |
| 23 | l9 `screens[4].explain.text`, sentence 2 | On other panels chance often makes that link strong enough, and size survives, as in four of the five hidden tests | imprecise | The count is right: tests 2 to 5 keep index 2. "Often" holds only at this panel's α: size survives on 0.567 of 2,000 fresh panels at α = 0.1. The four tests that keep it use α = 0.15, 0.2, 0.25 and 0.3, where the fresh rates are 0.377, 0.245, 0.148 and 0.084. They are not a typical sample, and the sentence offers them as evidence of "often" with no rate (reliability ruling). See follow-up 2. |

Rows 23: correct 21, imprecise 2, wrong 0, misleading 0, unverified 0.

### Follow-ups

1. l3-bias-variance.json | `screens[0].prose` | imprecise, minor | "Swings far off" is rare only at 1 hour; on the canvas at degree 9 eleven of the 20 drawn curves leave the frame somewhere, so the learner sees the opposite of "rare" | Row 12: 1.5% of fresh sets miss by more than 3 bp at 1 hour, while about half leave 0 to 9 bp somewhere in the window | Replace the sentence with: "The 20 curves drawn here were picked to include one of the rare training sets whose degree-9 curve swings far off at 1 hour."
2. l9-scale-first.json | `screens[4].explain.text` | imprecise, minor | "Often" is stated with no rate and backed by four tests run at other α values, where survival is the less likely outcome | Row 23: 0.567 of 2,000 fresh panels at α = 0.1; 0.377 down to 0.084 at the tests' α values | Replace the second sentence with: "On other panels chance can make that link strong enough: at $\alpha = 0.1$ size survives on more than half of fresh panels, and it survives in four of the five hidden tests." (One sentence, so the explanation stays at three.)

Scripts for this read are in the round folder `stat-learning-r2-read` (`l3sim.py`, `l3mc.py`, `l3win.py`, `l9.py`, `misc.py`).

## Orchestrator follow-ups (fix-pass read 1 and 2)

Applied by the orchestrator under the session 14 rule (one sentence each): l3 `screens[0].prose` "swings far off at 1 hour"; l9 `screens[4].explain.text` second sentence as the reader wrote it. Gates: validator 0 errors, voice 0 and 0, concepts r1 1,322 and r2 317 checks with 0 failures, `grade-all --code` on both files 0 failures, playthrough of l3 and l9 green desktop and `--mobile`.
