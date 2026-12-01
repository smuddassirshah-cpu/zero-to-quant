# Concept audit, round 3 (blind): ensembles levels 1 to 3

Auditor: Fable, 1 Dec 2026 (audit session 15). Blind commit `37a54f0`, branch `audit-s15-ensembles-r3`. Stage 2 code course, full ledger depth. Written blind: no review, audit, ledger, author report or inbox entry of this course was opened before the ledger, the script and the findings below were committed.

## Files read

All of `app/content/courses/ensembles/`: `l1-yes-no-questions` to `l12-trees-on-returns` (12 lessons, with their summaries and quizzes), `review-1` to `review-3`, `homework-1` to `homework-3`, `problems-1` to `problems-3`, and `course.json` for the level map. The course has no fluency files.

## Sources

- James, Witten, Hastie, Tibshirani and Taylor, *An Introduction to Statistical Learning with Applications in Python* (ISLP): ch. 8.1 (trees, Gini and entropy, pruning, trees against linear models), ch. 8.2 (bagging, out-of-bag error, importance, random forests, boosting, algorithm 8.2).
- Hastie, Tibshirani and Friedman, *The Elements of Statistical Learning* (ESL): ch. 9.2 (trees), ch. 10.10 to 10.12 (gradient boosting, algorithm 10.3, tree size as interaction order, shrinkage and subsampling), ch. 15.2 to 15.4 (variance of an average of correlated trees, out-of-bag samples, variable importance), ch. 7.10 (selection and the wrong way to cross-validate).
- Breiman, Friedman, Olshen and Stone (1984), *Classification and Regression Trees*, ch. 3 and 10 (weakest-link pruning); Breiman (1996), *Bagging predictors*; Breiman (2001), *Random forests*.
- Friedman (2001), *Greedy function approximation*; Friedman (2002), *Stochastic gradient boosting*.
- Strobl, Boulesteix, Zeileis and Hothorn (2007) on the bias of impurity importance; Niculescu-Mizil and Caruana (2005) on the calibration of forests and boosted trees.
- López de Prado (2018), *Advances in Financial Machine Learning*, ch. 7 (overlapping labels, purging and embargo).
- scikit-learn 1.6 user guide, sections 1.10 (trees, minimal cost-complexity pruning), 1.11 (bagging, forests, gradient boosting, histogram boosting, monotonic constraints), 3.1 (cross-validation iterators) and 4.2 (permutation importance), with every stated behaviour run in scikit-learn 1.6.1.

## Ledger and script

- Ledger: `docs/reports/audit-ensembles-1-3-r3-ledger.md`, 3,750 rows: 3,741 correct, **2 wrong**, 7 imprecise, 0 misleading, 0 unverified. (The blind commit `2f50732` had 3 wrong: finding 1 was withdrawn after the overlap read, see below.) One row for every prose, question, key, cell key, accept line, slip value, option, why, hint, feedback line, explain, how line, code solution, test list, mutant, summary line, model answer and rubric line.
- Script: `docs/reports/ensembles-L1-3-concepts-r3.py`. Every check loads the JSON, pulls the string or value at its path and tests it. 395 checks (Monte Carlo with fixed seeds; 32 wrong programs replayed through the page grader under Pyodide), exit 1 with 9 failing checks. (Blind commit: 394 checks, 10 failing.) Run: `OMP_NUM_THREADS=1 ZQ_LOCAL_CDN=<pkgs> python docs/reports/ensembles-L1-3-concepts-r3.py` (about 7 minutes; `--level 1|2|3|ptr|code` runs one part, `--no-code` skips the grader replay).
- The 9 failing checks are findings 2 to 7 below (finding 2: one check; 3: one; 4: three; 5: one; 6: one; 7: two) and nothing else. Every number check passes.

## Verdict

| Severity | serious | minor |
|---|---|---|
| wrong | 0 | 2 |
| imprecise | 0 | 4 |
| misleading | 0 | 0 |

No definition, theorem, method, convention or graded key is false. No graded answer or slip value is wrong. The two `wrong` (findings 2 and 3) are `how` lines of code widgets whose printed count is false, classed `wrong` by the session 14 ruling on printed figures. Neither teaches a wrong idea. The blind commit also counted finding 1 as `wrong`; it is withdrawn. The fix-pass read of the round 2 follow-up fix found no `wrong`.

## What was checked

- **Every graded number**, recomputed in the script or by hand: all Gini, entropy and gain values of levels 1 and the three problem sets, the squared-error drops, the pruning break-evens (and that the weakest link is cut first in each example), the bootstrap shares, the variance-of-an-average values, the Newton step, log-odds and probabilities of level 3, every $t$ statistic and P&L figure. Every numeric `wrong[]` value was recomputed from the mistake its line names.
- **Every figure quoted from a fitted model**, refitted in scikit-learn 1.6.1 from the widget preludes: the depth curve, leaf counts, CV table and pruning path of l3; the regression trees and the line of l4; the 100-point bagging curve and the stump bars of l5; the root-split table, the $m$ curve and the calibration table of l6; the out-of-bag curve, the count of loans with no out-of-bag tree and the OOB against CV bars of l7; both importance charts, the refits without `cover` and `cover_ttm` and the partial dependence of l8; the boosting stages of l9; the three learning-rate curves, the subsampling table and all 16 cells of the grid of l10; the early-stopping, leak and monotone figures of l11; the whole walk-forward study of l12 (hit rates, AUC, folds, three P&L paths, the shuffled-fold table). All reproduce to the printed precision.
- **Keyed or quoted claims about a model, on fresh seeds as well as the lesson's** (Monte Carlo, fixed seeds, counts in the script output):
  - l2: Gini and entropy rank two candidate splits the same way on 0.973 of 59,852 pairs; they pick different root splits on 0.181 of 1,500 books of 150 to 300 loans. The text says about 97 in 100 and about one in five.
  - l3: over 200 resamples the deep tree's predicted probability varies far more than the stump's, and the stump's root stays on leverage.
  - l4: over 300 fresh seeds the line wins on `make_linear` on 0.95 and the depth-3 tree wins on `make_step` on 0.89 (finding 5); the line beats a depth-4 tree on 40 rows on every seed.
  - l5: one bootstrap tree is worse than the tree on all 400 loans by 0.012 on average over 120 books ($z = 6.4$); bagging gains 0.067 for deep trees and 0.002 for stumps over 12 fresh books.
  - l6: pairs of trees on 400 fresh books give $\sigma^2 = 0.148$, $\rho = 0.106$ bagged and $0.177$, $0.044$ at $m = 2$, against the printed 0.146, 0.11, 0.175, 0.04. On 200 fresh books $m = 2$ gains 0.71 points (standard error 0.05) and wins on 0.86. Forest votes are pulled towards 0.5 on 12 fresh books.
  - l7: on 20 noise series with 10-day labels the OOB accuracy averages 0.65 (never below 0.54) while a walk-forward test scores 0.50.
  - l8: on 12 fresh books `loan_id` takes 0.15 of the impurity importance and 0.00 on held-out permutation; on training rows its permutation importance is at least 0.05; dropping one twin costs 0.006 and both 0.076.
  - l10: on 40 fresh seeds of `make_regime` the stumps' test MSE is 0.91 to 1.43 times the variance of $y$, and depth 2 is lower on every seed.
  - l11: on 30 fresh noise series the random validation fraction ends below its starting loss on 0.80 and the test loss is worse than the base rate's on 0.93; on 20 fresh credit seeds the right monotone constraint costs $-0.0005$ on average and the wrong one at least 0.069.
  - l12: on 24 fresh seeds of the threshold signal the mean hit rates are 0.50 (logistic), 0.54 (forest) and 0.55 (boosting); the best model is within two standard errors on 0.67 of seeds.
- **scikit-learn behaviour stated in the text**, each run: a split sends `<=` left and thresholds sit at midpoints; `random_state` breaks ties (30 seeds on a duplicated column); `cross_val_score` with an integer `cv` is stratified and unshuffled; `ccp_alpha` cuts a branch whose break-even is at most alpha; a forest with one `random_state` draws the same resamples for every `max_features`; `max_features` defaults (`sqrt` for the classifier, 1.0 for the regressor, `1/3` of 9 gives 3); the vote share of fully grown trees equals `predict_proba`; rows with no out-of-bag tree raise the quoted warning, get a zero row and are scored as class 0; `validation_score_` starts before the first tree; `TimeSeriesSplit` rows with a gap.
- **Code widgets, through the page grader under Pyodide 0.27.7** (`app/tools/code-runner.mjs`, the harness of `grade-all --code`): 32 programs in the script, 52 in all during the audit; `grade-all --code` also ran all 44 code widgets (solution passes, starter fails, authored mutants fail their named test). Each of the 12 `byKey.test-N` lines was replayed with the mistake it names. All twelve are reached (eleven in the blind pass, and l2 `screens[9]` test-4 after the overlap read) (l1 `screens[7]` test-4; l1 `screens[8]` test-1 and test-4; l2 `screens[8]` test-9, a run-time error inside test 9 that the grader reports as `test-9`; l2 `screens[9]` test-1; l2 `screens[10]` test-3 and test-5; l4 `screens[7]` test-2; homework-1 `items[4]` test-7 and test-8; homework-1 `items[5]` test-4). Look-ahead and method mutants of level 3 fail as they should (a volatility window shifted one day forward, a flip charged as one unit, a standard error built from the hit rate, stumps fitted on validation rows).
- **Course pointers**: the eleven lesson titles quoted in italics resolve to lessons of the named courses, and stat-learning lessons 2 and 9 teach the U-shape and scaling for ridge.

## Fix-pass read (round 2 fix)

Range `28d752c..f83321f`, content strings of `app/content/courses/ensembles/` only: three files, five changed claims.

| Site | Claim (new text) | Verdict | Basis |
|---|---|---|---|
| homework-1 `items[4].feedback.byKey.test-7` | "These two rows are pure, so the answer is `{"leaf": 1}`. Stop at a pure node and never take a split that gains nothing. `predict_one` must also work when the whole tree is one leaf." | correct | Test 7 is `build_tree_depth2([[1], [2]], [1, 1], [[5]])`. Replayed through the page grader: the program with no pure check and a best gain that starts below 0, the program with no pure check and `>=`, and the `predict_one` that reads a split at the root all first fail test 7. Removing the pure check alone changes nothing, since `best_split` then returns no split. |
| homework-1 `items[4].widget.mutants[1]` | "no pure-node check, and the best gain starts below 0, so it takes a split that gains nothing", test 7 | correct | First fails test 7 in the page grader (it returns a split at 1.5 with gain 0). |
| homework-1 `items[4].widget.mutants[2]` | "predict_one reads a split at the root, so a tree that is one leaf raises a KeyError", test 7 | correct | First fails test 7 with `KeyError: 'feature'`, reported as `test-7`. |
| l10 `screens[6].explain.text` | "On every seed the stumps score near the variance of $y$ or worse. On these three panels depth 2 scores 1.39 to 2.09 ..." | correct | The three hidden panels give 1.3853, 1.8458 and 2.0899. On 40 fresh seeds the stumps' MSE is 0.91 to 1.43 times the variance of $y$. The range is now tied to the three panels, as it must be: on fresh seeds depth 2 runs 1.32 to 4.10. |
| l6 `screens[6].explain.text` | "On 200 fresh books, each scored on 2,000 new loans, $m = 2$ gained about 0.8 points on average and won on about five in six: modest, and not on every book." | correct | My own 200 fresh books (seeds 3000 to 3199, tests 13000 to 13199): mean gain 0.71 points with standard error 0.05, $m = 2$ ahead on 0.86, level on 0.02, behind on 0.12. "About 0.8" and "about five in six" are inside the sampling error of two 200-book runs, and the line states its sample and that the gain is not on every book. |

No `wrong` in the fix-pass read.

## Findings

1. **Withdrawn after the overlap read (not counted).** The blind text is kept for the record; the reason is under Overlap. `l2-good-split.json` | `screens[9].feedback.byKey.test-4` | ~~wrong, minor~~ | The line reads "Split C should gain only 0.012821: its one pure loan carries a weight of 1 in 40." The mistake it names, not weighting the sides by size, first fails test 1, where `byKey.test-1` already answers it. No learner sees the test-4 line. | Replay through the page grader: the unweighted average, swapped weights, no division by `n`, the plain sum, the larger impurity, the right side only and the bigger side only all first fail test 1; leaving `criterion` out first fails test 2; the left side only first fails test 3. Nothing first fails test 4, because tests 1 to 3 (splits B and A) already separate every weighting rule from the right one. Session 14 ruling: a `test-N` line whose named mistake first fails another test is `wrong`. | Delete `feedback.byKey["test-4"]`. Keep `test-1` as it is: "Split B should gain 0.166667. If you got about 0.2778, the sides were averaged without weights." Basis: the page shows the line of the first failing test only.

2. `l7-out-of-bag.json` | `screens[7].widget.how` | wrong, minor | "The longest test grows 240 trees and takes about 3 seconds." The longest test grows 300. | The three hidden tests call `rf_oob_vs_cv` with 25, 50 and 40 trees. Each call fits one forest and five more inside `cross_val_score`: 150, 300 and 240 trees. The 300-tree test is also the slowest (0.52 s against 0.36 s in CPython). Ruling: a printed figure false at its printed precision is `wrong`, minor. | Replace the sentence with: "The longest test grows 300 trees and takes about 3 seconds." Basis: $50 + 5 \times 50 = 300$.

3. `l12-trees-on-returns.json` | `screens[4].widget.how` | wrong, minor | "Each test fits 15 small models, a few seconds in all." The fourth test fits 6. | Tests 1 to 3 use 5 splits and three model families: 15 fits. Test 4 is `walk_forward_models(X[:500], y[:500], 2)`: 2 splits, 6 fits. Same ruling as finding 2. | Replace the sentence with: "Each test fits up to 15 small models, a few seconds in all." Basis: $5 \times 3 = 15$ and $2 \times 3 = 6$. (homework-3 `items[1]` says the same of three tests that all use 5 splits; it is right.)

4. `l5-bagging.json` | `screens[7].explain.text` and `screens[7].hints[1].text`; `homework-2.json` | `items[6].explain.text` | imprecise, minor | The lines give the reason bagging does not help stumps as "every bootstrap stump splits on leverage near the same point" ("near the same value", "nearly the same single split"). The feature is the same; the point is not. And closeness of the thresholds is not what makes the vote a single stump. | On the lesson's own book the 100 bootstrap stumps all split on leverage, but their thresholds run from $-0.37$ to $0.63$ in z-scores; the middle 90% run from $-0.26$ to $0.52$, an interval that holds 30% of the loans. The vote is still one cut because each stump's default share rises across its threshold, so the average rises with leverage and crosses 0.5 once. A vote of stumps on one feature is a stump whatever their spread (derivation; the bars 0.2660 and 0.2585 reproduce). | l5 `screens[7].explain.text`: "Every bootstrap stump splits on leverage, so their vote is still one cut on leverage: 0.2660 to 0.2585. Deep trees differ a lot, so their average is steadier: 0.2595 to 0.2075. Bag low-bias, high-variance models." l5 `screens[7].hints[1].text`: "Every stump splits on leverage, whatever the resample, so their vote is one cut on leverage too." homework-2 `items[6].explain.text`: "Every resample splits on the same strong feature, so the vote of 500 stumps is still one cut on it. Deep trees differ, and averaging them is where the gain is."

5. `l4-predicting-numbers.json` | `screens[5].widget.options[3].why` | imprecise, minor | "The gaps are large, about 7 and 10 units of MSE, on 40 test rows each." The line answers "the differences are noise" with the size of the gaps on the two printed panels, as if that size were typical. It is not. | On 300 fresh seeds of each maker (60 rows to train, 40 to test) the median gaps are 2.7 and 5.6 units, the line wins on `make_linear` on 0.95 of seeds and the depth-3 tree wins on `make_step` on 0.89. The keyed reading of the table and the explain line hold; the reason given against "noise" should be the repeat, not the size on one panel. Ruling: a figure true only on the screen's own panels must say so. | Replace with: "On these two panels the gaps are about 7 and 10 units of MSE. On 300 fresh seeds each model still won on its own shape about nine times in ten."

6. `l6-random-forest.json` | `screens[8].widget.options[2].why` | imprecise, minor | "Look at the top row: a mean vote of 0.934 against 96% defaulted." The table's top row is "0.0 to 0.1", with mean vote 0.064. The 0.934 is in the last row. | Table at `screens[8].canvas.params.rows`: row 1 is 0.0 to 0.1 (0.064, 0.024); row 6 is 0.9 to 1.0 (0.934, 0.960). The figures reproduce. | Replace with: "Look at the last row: a mean vote of 0.934 against 96% defaulted. The forest is too cautious, not too bold."

7. `l4-predicting-numbers.json` | `screens[7].widget.tests`; `homework-1.json` | `items[4].widget.tests` | imprecise, minor | Each task states a boundary rule that no hidden test pins, so a program with the other rule is marked right. l4: "Rows with $x$ at most the threshold form the left leaf, the rest the right"; a right leaf built with `x >= threshold` counts a row at the threshold on both sides and passes all 3 tests. homework-1: `feedback.generic` says "rows exactly at a threshold go left"; a `predict_one` that sends such a row right passes all 8 tests. | Both replayed through the page grader: every hidden test passes. No training value equals a threshold in l4's tests, and no query sits on a threshold in homework-1's. (l1 `screens[7]` has such a test, test 4, and its line is reached.) | Needs more than a sentence; tests may be added under the session 14 ruling (the solution passes, the starter fails, the named wrong program fails; checked for both). l4 `screens[7]`: append `{"call": "leaf_mean_predict([1, 2, 3], [5, 7, 100], 2, [1, 3])", "expect": "[6.0, 100.0]", "compare": "isclose"}` (the `>=` program gives `[6.0, 53.5]`), and in `how` change "Check runs 3 hidden tests: the eight days, a leaf of one row, and 200 days of `make_vol(1, 300)`." to "Check runs 4 hidden tests: the eight days, a leaf of one row, 200 days of `make_vol(1, 300)`, and a row exactly at the threshold." homework-1 `items[4]`: append as test 9 `{"call": "build_tree_depth2(X12, y12, [[3.0, 1.0], [3.0, 2.0], [4.0, 4.0]])[1]", "expect": "[1, 0, 1]", "compare": "equal"}` (scikit-learn gives the same; the wrong program gives `[1, 1, 0]`). Tests 7 and 8 keep their numbers and their lines. Then `how` reads "Check runs 9 hidden tests: the rules and predictions on the 12 loans and on 40 seeded loans. Others cover predictions on two more books from `make_loans`, a pure node, a tie and rows exactly on a threshold. Every expected value but the tie's was produced by scikit-learn's own tree; the tie is a two-feature tie, where scikit-learn would choose by its random state." In the prose, "A last test checks the tie rule" becomes "One test checks the tie rule".

## Checked and left alone

- l1 `screens[7].widget.how` and five others ("Check runs 6 hidden tests on the 12 loans ... and one tiny case"): the count includes the extra case throughout the course; each count equals the number of tests (script `how.count`).
- l3 quiz 2 calls the stump low variance. On this book the stump's predicted class flips often for high leverage, because that leaf sits near 47% defaults; its predicted probability and its root split barely move. True as a statement about the fitted function.
- l6 `screens[3]` and `screens[4]`: "less than half the bagged floor" and "half the variance" follow from the printed 0.11, 0.146, 0.04 and 0.175. A 400-book run gives floors 0.0157 and 0.0078, a ratio of 0.50. Fair on the printed inputs.
- l6 `screens[6].explain.text`: "1.6 points better" is $0.2115 - 0.196 = 1.55$ points, rounded half up.
- l7 `screens[8]`: the OOB of 0.767 on noise is the lesson's own series; my three-feature noise series average 0.65. The direction and the cause hold on every seed; the figure is quoted as that forest's.
- l5 `screens[4]`: "(1 − 1/n)^n → e^{-1}, the limit that defines e" is the defining limit of $e^x$ at $x = -1$.
- l10 `screens[8]`: the depth-2, $\nu = 0.03$ cell is best at 199 of 200 trees, an edge the lesson itself warns about two screens earlier; the cell is not the winner and the explain line discounts the grid.
- Wrong programs that pass but are equivalent on any data: homework-1 `items[4]` without the pure check, or with a best gain starting at minus infinity but the pure check kept; l2 `screens[10]` with `<` and `>=` on midpoints.
- l7 `screens[5]` with `>= 0.5` and l12 `screens[1]` with `>= 0` for the label also pass. Exact ties do not occur in the tests' data; the prose rule is clear. Noted with finding 7, not added to it.

## Overlap with earlier reads

Read after commit `2f50732` (ledger, script and findings committed blind): `audit-ensembles-1-3.md` (round 1, with its fix pass), `audit-ensembles-1-3-r2.md` (round 2, its fix pass, fix-pass read and follow-up fix pass), `review-problems-ensembles-1-3.md`, the ensembles lines of `review-2.1.md`, the two earlier ledgers at the rows of my findings, and the ensembles rows of `docs/reports/concept-audit-log.md`.

| This round's finding | Earlier reads |
|---|---|
| 1, l2 `screens[9]` `byKey.test-4` (withdrawn) | Round 1 finding 14 raised the old line, which named the unweighted average (it fails test 1). Its fix wrote the present neutral line. Round 2 passed that line with a mistake that reaches it: `len(y_left)` used as the weight of both sides. Replayed here through the page grader: it passes tests 1 to 3 (split B's right side is pure and split A is even) and first fails test 4. My nine weighting mistakes did not include it, so "nothing first fails test 4" was false. The line is reached and names no mistake that fails earlier: `correct`. The script now holds that mutant; the ledger row is `correct`. |
| 2, l7 `screens[7].widget.how`, "240 trees" | Not named by any earlier read. New `wrong`. |
| 3, l12 `screens[4].widget.how`, "each test fits 15" | Not named by any earlier read (round 2's ledger passes the same sentence on homework-3, where it is true). New `wrong`. |
| 4, bagged stumps "near the same point" | Round 2's ledger passes both l5 lines as `correct`, on "every bootstrap stump splits on leverage" and 93% agreement with the plain stump. Round 1 finding 9 and round 2 finding 13 are about the neighbouring `why` line of the same screen ("flat", "no trend"), a different claim. New here. |
| 5, l4 `screens[5]` "gaps are large, about 7 and 10" | Round 2's ledger passes the line as `correct` with the same fresh-seed evidence (line wins 96%, tree wins 90% of 200 seeds). It read the win rates; I read the size, which is the two panels' only. New here, imprecise. |
| 6, l6 `screens[8]` "top row" | Round 2's ledger passes the line as `correct`. New here. |
| 7, boundary rule not pinned by a test | Round 2 finding 12 raised the untested tie rule on the same homework item (fixed with test 8). The rule for a row at a threshold was not raised at either site. New here; same class. |

| Conceptual findings | Count |
|---|---|
| Found by this round only (findings 2 to 7) | 6 |
| Found by earlier reads only (8 before the audits, 20 of round 1, 12 more of round 2, 3 of round 2's fix-pass read; all fixed before `37a54f0` and read as correct here) | 43 |
| Found by both | 0 |

New `wrong` this round that no earlier read found: **2** (findings 2 and 3, both minor, both `how` lines with a false count). None comes from the fix-pass read. Under the convergence rule (at most one new `wrong` per three levels) the strict count is one over. No definition, method, key, slip or model claim is among them.

None of this round's findings contradicts an earlier fix. The round 2 follow-up fix (three sites) reads as correct.

## Gates

At `37a54f0` content (unchanged by this audit), `OMP_NUM_THREADS=1`:

- Validator: `node tools/validate.mjs`: 0 errors, 6,503 warnings (`content/manifest.json` restored, not committed).
- Number scripts: `node tools/run-number-scripts.mjs --only ensembles`: 3 of 514 scripts, 3 passed, 0 new failures.
- This round's concepts script, `ensembles-L1-3-concepts-r3.py`: 395 checks, 9 failing, exit 1. The failing checks are findings 2 to 7.
- Earlier concepts scripts: `ensembles-L1-3-concepts.py` 248 checks, 0 failing, exit 0; `ensembles-L1-3-concepts-r2.py` 1,111 checks, 0 failing, exit 0.
- `node tools/grade-all.mjs --local-cdn <pkgs> --code --file <each of l1 to l12, homework-1 to homework-3>`: 137 widgets and 44 Python code widgets, 0 failures, exit 0.
- No content was edited, so no voice gate and no playthrough were due.
- Inbox: 2 bullets appended blind under "Raised later (audit ensembles r3)" (a comparison-flip probe for `grade-all --code`; the `feedback-unreachable` check for every strand).

## Fix pass

Fixer: Opus, 1 Dec 2026 (audit session 15), branch `fix-s15-ensembles-r3` from `1896024`. Each basis below is my own run or derivation (scratch scripts in the round folder `ensembles-r3-fix`), made before the edit.

1. Withdrawn by the auditor; not applied. `l2 screens[9].feedback.byKey.test-4` is unchanged.
2. fixed differently. `l7 screens[7].widget.how`: "The longest test grows 300 trees and takes a few seconds at most." Basis: the tests pass 25, 50 and 40 trees; the solution fits one forest and five more in `cross_val_score(cv=5)`, so 150, 300 and 240 trees. I also replaced "about 3 seconds": `grade-all --code --timing --jobs 1` times the three tests at 0.47, 0.93 and 0.91 s in Pyodide.
3. fixed differently. `l12 screens[4].widget.how`: "Tests 1 to 3 each fit 15 small models and test 4 fits 6, a few seconds in all." Basis: three models per `TimeSeriesSplit` fold, with 5 folds in tests 1 to 3 and 2 folds in test 4 (`X[:500]`): 15, 15, 15 and 6. Pyodide timing: 1.05, 1.06, 0.87 and 0.36 s.
4. fixed differently (own wording; it also states the direction, which is what makes the vote one cut). l5 `screens[7].explain.text`: "Every stump splits on leverage with the high side riskier, so their vote is one cut: 0.2660 to 0.2585." l5 `screens[7].hints[1].text`: "Whatever the resample, every stump splits on leverage and calls the high side riskier." homework-2 `items[6].explain.text`: "Every stump splits on the same strong feature, with risk rising the same way. The vote of 500 is still one cut on it." Basis: on `make_loans(1, 400)` all 100 bagged stumps split on leverage, with thresholds from $-0.37$ to $0.64$. Each stump's right leaf has the higher default share, so the vote never falls as leverage rises and crosses 0.5 once, at 0.438. That one-cut rule scores 0.2585 on the 2,000 test loans, the bagged error. The same holds on 5,000 more resamples of that book (0 exceptions), and with 500 stumps (error 0.2585). On 30 fresh books every bagged stump split on one feature.
5. fixed differently. l4 `screens[5].widget.options[3].why`: "On these two panels the gaps are about 7 and 10 units of MSE. On fresh seeds the line still wins on `make_linear` about 19 times in 20. The tree wins on `make_step` about 9 in 10." Basis: the panel gaps are $17.24 - 10.29 = 6.95$ and $21.42 - 11.46 = 9.96$. Over six blocks of 300 fresh seeds (60 rows to train, 40 to test), the line wins on `make_linear` 0.94 to 0.98 of the time (mean 0.957). The depth-3 tree wins on `make_step` 0.85 to 0.92 (mean 0.890).
6. fixed. l6 `screens[8].widget.options[2].why`: "Look at the last row: ...". Basis: `canvas.params.rows[5]` is "0.9 to 1.0" with mean vote 0.934 and 0.960 defaulted, and `rows[0]` is 0.0 to 0.1.
7. fixed, using the auditor's tests and `how` text, with additions. l4 `screens[7]` gains test 4 `leaf_mean_predict([1, 2, 3], [5, 7, 100], 2, [1, 3])` → `[6.0, 100.0]` and `byKey.test-4` "The row at $x = 2$ sits exactly on the threshold, so it belongs to the left leaf only. The right leaf is just 100." Its `how` now reads "Check runs 4 hidden tests: the eight days, a leaf of one row, 200 days of `make_vol(1, 300)`, and a training row exactly at the threshold. On the 200 days the split at 26.0 matches ...". homework-1 `items[4]` gains test 9 `build_tree_depth2(X12, y12, [[3.0, 1.0], [3.0, 2.0], [4.0, 4.0]])[1]` → `[1, 0, 1]`, mutant 3 (`predict_one` with `<`, test 9) and `byKey.test-9` "A query exactly at a threshold goes left, as in scikit-learn: test with `<=` in `predict_one`." The prose now states the rule ("A row exactly at a threshold goes left.") and "A last test checks the tie rule" becomes "One test checks the tie rule". The `how` line counts "queries exactly on a threshold", since the three queries sit on the thresholds 3.0, 3.0 and 4.0. Basis: the solutions give `[6.0, 100.0]` and `[1, 0, 1]`, and scikit-learn's own tree on the 12 loans gives `[1, 0, 1]` (thresholds 3.0, 1.5 and 4.0). The `>=` right leaf gives `[6.0, 53.5]` and the `<` `predict_one` gives `[1, 1, 0]`. In the page grader they first fail tests 4 and 9 (the r3 script replays "l4.s7 boundary -> test-4", "h1.i4 boundary -> test-9" and "authored mutant 3 -> test-9"). Both starters fail.

Every other `how` line of the course that states a count was checked against its tests and solution, and is true. homework-2 `items[4]`: 200 trees ($2 \times 2$ forests of 50). homework-3 `items[0]`: up to 300 stumps (100, 300, 50, 10, 80 rounds). homework-3 `items[1]`: 15 models in each of its three tests (5 folds, 3 models). l5 `screens[10]`: 61 trees ($1 + 10 + 50$). l6 `screens[7]`: 150 ($3 \times 50$). l10 `screens[2]`: at most 200 (200, 200, 200, 40, 30). l10 `screens[6]`: two models of 200 trees. l11 `screens[7]`: 100 trees in every test. l11 `screens[8]`: two models of 100 depth-2 trees on `X[:1000]`. l4 `screens[7]`: 200 days. l8 `screens[3]`: `make_book(1, 400)` and `make_book(2, 1000)`. l9 `screens[4]`: 100 rounds on `make_trades(7)`. Each test count equals the number of tests.

Keys and slips changed: none. Tests added: l4 `screens[7]` test 4; homework-1 `items[4]` test 9, with mutant 3. Existing tests are unchanged. Check update: `ensembles-L1-3-concepts-r2.py` gains the `>=` program for l4 `screens[7]` (first fails test 4) in its mutant list, so its "every byKey line is reached" check sees the new `test-4` line.

Gates (`OMP_NUM_THREADS=1`):

- Validator: 0 errors, 6,503 warnings, as at the base (`content/manifest.json` restored).
- Voice: 0 over 35 words, 0 explanations over three sentences.
- Concepts scripts: `ensembles-L1-3-concepts.py` 248 checks, 0 failing; `-r2.py` 1,116 checks, 0 failing; `-r3.py` 398 checks, 0 failing; all exit 0.
- Number scripts: `--only ensembles` 3 of 3 passed.
- `grade-all --code` on the seven edited files: 59 widgets and 20 Python code widgets, 0 failures.
- Playthrough of l4, l5, l6, l7, l12, homework-1 and homework-2: green on desktop and on `--mobile`.
