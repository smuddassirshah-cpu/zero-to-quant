# Concept audit, round 2 (blind): ensembles, levels 1 to 3

Blind commit: `9e29f82`. Branch `audit-s15-ensembles-r2`. Auditor: Fable, round 2. No earlier review, audit, ledger or author report of this course was opened before the ledger, the script and the findings below were written and committed. The round-1 concepts script was run, not read.

## Files read

All 21 content files of levels 1 to 3 in `app/content/courses/ensembles/`: lessons `l1-yes-no-questions` to `l12-trees-on-returns`, `review-1` to `review-3`, `homework-1` to `homework-3`, `problems-1` to `problems-3`. The course has no fluency files. Stage 2 (topic 2.1), so the ledger is full: every key, slip, accept line, option, hint, why, explain and feedback line has a row.

## Sources

- Hastie, Tibshirani and Friedman, *The Elements of Statistical Learning*, 2nd ed. (ESL): 7.2, 7.10.2, 7.11, 8.7, 9.2.1 to 9.2.4, 10.1, 10.2, 10.7, 10.10 to 10.13, 15.1 to 15.4.
- James, Witten, Hastie, Tibshirani and Taylor, *An Introduction to Statistical Learning with Applications in Python* (ISLP): 8.1, 8.2, algorithm 8.2.
- Breiman, Friedman, Olshen and Stone, *Classification and Regression Trees* (1984): ch. 2 to 4 (splits, pruning, impurity).
- Breiman, "Bagging predictors" (1996); "Out-of-bag estimation" (1996b); "Random forests" (2001), sec. 3 and 10.
- Friedman, "Greedy function approximation" (2001), sec. 3, 4.5, 5 and 8; "Stochastic gradient boosting" (2002).
- Strobl, Boulesteix, Zeileis and Hothorn (2007) on the bias of impurity importance; Fayyad and Irani (1992) on cut-points at class boundaries; Raileanu and Stoffel (2004) on Gini against information gain.
- Niculescu-Mizil and Caruana (2005) and Caruana and Niculescu-Mizil (2006) on calibration of forests and boosted trees.
- Lopez de Prado, *Advances in Financial Machine Learning* (2018), ch. 7 (overlapping labels, purging).
- scikit-learn 1.6.1 user guide 1.10, 1.11 and 4.2, and the source read through its behaviour (`_compute_oob_predictions`, pruning at `ccp_alpha`, tie-breaking by `random_state`), each behaviour run in the script.

## Ledger and script

- Ledger: `docs/reports/audit-ensembles-1-3-r2-ledger.md`, 3,828 rows: 3,811 correct, 1 wrong, 16 imprecise, 0 misleading, 0 unverified.
- Script: `docs/reports/ensembles-L1-3-concepts-r2.py`, run with `OMP_NUM_THREADS=1`: 1,093 checks, 13 failing, about 125 s, exit 1. Each failing check is one finding below; none fails for another reason.
- Every check loads the JSON and tests the value or string at its path. The table `EXPECT` recomputes 109 numeric keys and their 279 slip values from the mistake each line names; the answer tables are recomputed beside it.
- Monte Carlo, fixed seeds: test-set tuning (300 books), Gini against entropy (300 books at two sizes), tree against line (200 seeds), one resampled tree (150 trees), $m = 2$ against bagging and calibration (24 books), $\rho$ and $\sigma^2$ (200 books), OOB on noise (20 series), importance on noise columns (12 books), stumps against depth 4 (60 seeds), interaction panels (20 seeds), boosted calibration (20 books), best of $k$ unskilled models (200,000 draws).
- Code widgets: all 44 Python widgets run natively through the page's compare rules (solution passes, starter fails, 3 recorded mutants). A further 55 wrong programs were run, among them test-set tuning, shuffled folds, look-ahead features and a dropped purge gap: each fails a hidden test, except two noted under finding 12. All 11 `byKey.test-N` lines are reached by a wrong program that first fails that test. The course has no `byKey.error` line.

## Verdict

| severity | serious | minor | total |
|---|---|---|---|
| wrong | 0 | 1 | 1 |
| imprecise | 0 | 12 | 12 |
| misleading | 0 | 0 | 0 |

One `wrong`, minor (finding 11). No finding changes a graded key, a slip value or a method. Every stated number of the twelve lessons that a seed fixes was reproduced exactly, including all canvas series.

## What was checked

- Level 1: split counts, Gini and entropy keys, weighted gain, scikit-learn's own tree on the 12 and 40 loans, the depth curves, the pruning path and `ccp_alpha` semantics, the two bootstrap trees (reproduced with `default_rng(11)`), regression trees, extrapolation, and tree against line on fresh seeds.
- Level 2: the bagging curve (100 points), stumps against deep trees, the $1 - e^{-1}$ argument, the variance formula and its derivation, root splits of the forest, the $m$ curve, the calibration table, OOB curves and uncovered rows, scikit-learn's class-0 scoring, OOB against CV, OOB on overlapping labels, both importances, ablation, partial dependence.
- Level 3: residual fitting by hand, stage errors, depth 4 against stumps, the learning-rate curves, the subsampling table, the 16-cell grid, pseudo-residuals, early stopping traces, the time-ordered stop, monotone constraints, and lesson 12's study: hit rates, AUC, fold table, P&L after costs, shuffled folds.
- Conventions: value `<=` threshold goes left; population standard deviation in lesson 12 (stated); log-odds scale for boosting (stated); base rate as the better constant (stated in homework 3).
- Course pointers: nine lesson titles and two lesson numbers in other courses, all found in their `course.json`.

## Fix-pass read (round 1 fix)

Diff `ca38f4d..41f0d27`, course folder, content strings. One row per changed claim.

| site | claim | verdict | basis |
|---|---|---|---|
| homework-1 `items[3].explain.text` | every training loan keeps its prediction; only a new loan between the two loans beside a threshold could switch | correct | midpoint of logs is not the log of the midpoint; partitions of training rows unchanged |
| homework-1 `items[5]` test 4, `how`, mutant, `byKey.test-4` | on `make_updays(7)` the test rows prefer depth 8 and walk-forward CV picks 2 | correct | script "homework-1 h-honest byKey test-4"; recorded mutant first fails test 4 |
| homework-1 `items[6].model` | the greedy tree "need not be" the best depth-3 tree | correct | ESL 9.2.2 |
| homework-2 `items[6].widget.options[1].why` | bagged stumps show no trend after about 10 trees | imprecise | finding 13 |
| l1 `screens[8]` mutant, `byKey.test-1`, `byKey.test-4` | sorting one list alone fails test 1; a tie rule fails test 4 | correct | script: recorded mutant and `<=` mutant |
| l1 `quiz[0].explain.text` | some other seeds pick `lev` | correct | script "L1.q0": seeds 1, 2, 5, 7, 8, 9 |
| l10 `screens[2].explain.text` | bagging's curve has no best stage to pick | correct | ESL 15.3.4 |
| l11 `screens[7].prose` | a real run would also drop the last 10 training days | correct | row 950's label ends on day 960, the first day of the later block; AFML ch. 7 |
| l12 `screens[7].widget.options[2].why` | costs of £217k turn a £13k gain into a £204k loss | correct | script "L12.s7": 12.8, 217.0, -204.2 |
| l12 `screens[9]` option text, hint 3, `byKey.fine`, `byKey.seed`, explain | shuffled folds train on later days; 980 scored days halve the standard error of 250 | correct | $\sqrt{250/980} = 0.505$; script "L12.s9" |
| l12 `screens[11].widget.options[0].text` | the edge comes mostly from two of five folds | correct | script "L12.s10": +12, +8, +4, 0, -6 against the best constant |
| l12 `summary.trap` | shuffled-fold statistics describe no strategy a desk could have run | correct | AFML ch. 7 |
| l12 `quiz[2].explain.text` | $0.04/\sqrt{0.25/250} = 1.26$ | correct | 1.2649 |
| l2 `screens[1].explain.text` | two loans drawn with replacement | correct | $1 - \sum p_k^2$ |
| l2 `screens[9]` mutant, `byKey.test-1`, `byKey.test-4` | unweighted average gives 0.2778 on split B; split C tests the weights | correct | script: recorded mutant first fails test 1; a size typo first fails test 4 |
| l4 `screens[1].feedback.byKey.r4` | 24% puts the day at 22% with the four calm days | correct | the day at 22 went on to 24 |
| l4 `screens[3]` option 1, hint 3 | days that share a vol share a leaf | correct | 197 leaves for 200 days |
| l5 `screens[7].widget.options[3].why` | stumps wobble between 0.24 and 0.26, with no trend | imprecise | finding 13 |
| l6 `quiz[1].widget.options[0].text` | one feature drawn at random, even the weaker one | correct | `max_features=1` |
| l7 `screens[5].explain.text` | scikit-learn scores skipped rows as class 0 | correct | script "L7.s3" |
| l7 `quiz[2]` accept and explain | $0.632^3 = 0.252$ | correct | 0.2524 |
| l8 `screens[6].widget.options[3].why` | standard error near 0.003 | correct | script "L8.s6": 0.0031 |
| l8 `screens[7].explain.text` | only 17 of 400 training loans have leverage above 1.5 | correct | script "L8.s7" |
| l9 `screens[8].feedback.byKey.add-p` | $0.5 + 0.30 = 0.8$ | correct | slip recomputed |
| review-1 `items[2].explain.text` | $1 - 0.015625 - 0.765625 = 0.21875$ | correct | exact |

The fix pass introduced no `wrong`. It left one `imprecise` pair (finding 13).

## Findings

1. `l2-good-split.json` | `screens[7].explain.text`, `quiz[2].widget.options[1].why`, `quiz[2].feedback.correct` | imprecise, minor | "They nearly always choose the same split" and "the two rarely disagree" are true of ranking two given splits, not of the split a tree chooses. | On 300 books of `make_loans`, Gini and entropy rank a random pair of candidate splits the same way 97% of the time (Raileanu and Stoffel 2004 report 98%). The chosen root split is the same on only 81% of books of 150 loans and 79% of books of 300. The summary line ("rank splits the same way") is right. | Fix, explain: "A gains 0.189 bits and B 0.311, the same order as Gini's 0.125 and 0.167. The two curves have nearly the same shape, so they rank two given splits the same way about 97 times in 100. Among many close candidates the winner can still differ: on books from `make_loans`, about one root in five." Option why: "Entropy's scale is larger, but the two scores rank a given pair of splits the same way about 97 times in 100." Feedback: "Gini is the default, and the two rarely rank two splits differently."

2. `l6-random-forest.json` | `screens[6].explain.text` | imprecise, minor | "Across 12 books the average gain was 0.7 points: modest and steady" names no books, and "steady" does not hold on fresh ones. | Ruling of session 14: a reliability claim names its seeds or states the fresh-seed range. On 24 fresh books (seeds 100 to 123, each scored on 2,000 new loans) the mean gain of $m = 2$ over $m = 8$ is 0.54 points; $m = 2$ wins on 17 and the range is -0.7 to 1.5 points. | Fix, last sentence: "On 24 fresh books (`make_loans` seeds 100 to 123) the average gain was 0.5 points, and $m = 2$ won on 17: modest, and not on every book."

3. `l6-random-forest.json` | `quiz[2].widget.options[0].text` | imprecise, minor | The key says "with only 3 levels the trees rarely reach leverage". Half of them do. | With $m = 1$ a split draws leverage 1 time in 8. A depth-3 tree has up to 7 splits, so $1 - (7/8)^7 = 61\%$ of trees use leverage; a path has 3, so $1 - (7/8)^3 = 33\%$ of paths do. On book 9: 50% of trees and 29% of paths. The conclusion, high bias, stands. | Fix: "Each split is forced onto a random feature, and with only 3 levels two paths in three never use leverage: high bias".

4. `l7-out-of-bag.json` | `screens[0].feedback.correct` | imprecise, minor | "8 of the 24 cells, a third: close to the 36.8% we expect." A book of 6 expects 33.5%. | $(5/6)^6 = 0.335$; 36.8% is the large-book limit, as lesson 5 screen 5 itself notes for $n = 10$. The table is at its own expectation. | Fix: "8 of the 24 cells, a third. A book of 6 expects $(5/6)^6 = 33.5\%$; large books expect 36.8%."

5. `l7-out-of-bag.json` | `quiz[1].widget.options[1].why` | imprecise, minor | "Every row gets an OOB prediction." Only with enough trees. | The lesson's own 5-tree forest leaves 36 of 400 loans with none (screens[3]); quiz[2] counts 126 of 500 at 3 trees. | Fix: "With enough trees every row gets an OOB prediction. What changes is which trees make it."

6. `l8-which-features.json` | `screens[8].explain.text` | imprecise, minor | "A zero importance means this model never used the column." That is true of an exact zero under both methods, not of permutation importance alone. | In the lesson's forest every one of the 100 trees splits on loan_id (impurity share 0.158), yet its held-out permutation importance is -0.008. Zero permutation importance means the model does not rely on the column on new data (scikit-learn 4.2). Screen 3 says it well: "The model never needed loan_id on new loans." | Fix, second sentence: "A zero under both methods means this model never split on the column."

7. `l10-small-steps.json` | `screens[4].prose` | imprecise, minor | "It adds randomness, so `random_state` now changes the answer." The table beside it shows `random_state` already changing the all-rows column, 12.75 to 12.77. | With all rows the seed still breaks ties between equal splits (scikit-learn permutes the features at each split). Subsampling widens the spread from 0.02 to 1.15. | Fix, second sentence: "It adds randomness, so `random_state` now moves the answer far more; with all rows it only breaks ties between equal splits."

8. `l10-small-steps.json` | `screens[6].explain.text` | imprecise, minor | "Depth 2 lands near the noise floor of 1." It lands at about twice the floor. | The lesson's three panels give 1.85, 1.39 and 2.09. Twenty fresh seeds give 1.31 to 2.38, mean 1.89. Depth 2 is far below the stumps (about 5), but not near 1. | Fix, second sentence: "Depth 2 scores about 1.4 to 2.1, far closer to the noise floor of 1."

9. `l11-gradient-boosting.json` | `quiz[0].prose` | imprecise, minor | "On the credit data ... reports `n_iter_ = 100`" holds on all 2,000 firms of `make_credit(1)` only. | On `X[:1500]`, the rows every fit of the lesson uses, the same call stops early at `n_iter_ = 88`, so "it simply never saw 10 rounds without a gain" fails there. On the full 2,000 rows it is 100. | Fix, prose: "On all 2,000 firms of `make_credit(1)`, `HistGradientBoostingClassifier(early_stopping=True, learning_rate=0.01, random_state=0)` reports `n_iter_ = 100`."

10. `l12-trees-on-returns.json` | `screens[9].widget.options[1].why` | imprecise, minor | "The models scoring 2019 were trained on 2020." The study has 980 numbered days and no calendar years. | Neither the prose, the table nor `make_study` defines a year; the hints on the same screen speak of day 400 and days 401 to 979. | Fix: "You trusted the larger sample. The model scoring day 400 was trained on days 401 onwards: no trader ever had that."

11. `homework-2.json` | `items[3].explain.text` | wrong, minor | "Thirty depth-2 trees reach an OOB accuracy of 0.7725 on book 1, close to a full forest." A full forest on book 1 scores about 0.82. | `RandomForestClassifier(n_estimators=100, oob_score=True)` on `make_loans(1, 400)` has OOB accuracy 0.8125 to 0.84 over seeds 0 to 4 (0.82 at seed 0); bagged deep trees 0.8175. The gap of about 5 points is over two standard errors of a 400-loan accuracy, and lesson 7 calls 2 points the noise. 0.7725 is the forest's OOB on book 9, which may be the source. | Fix, first sentence: "Thirty depth-2 trees reach an OOB accuracy of 0.7725 on book 1; a full forest of 100 deep trees reaches about 0.82 there."

12. `homework-1.json` | `items[4].prose`, `items[4].feedback.generic`, `items[4].widget.how` | imprecise, minor | The item says "Keep the first best split on a tie" and its generic line says "Check the strict `>` for ties", but no hidden test has a tie. A program that replaces on `>=` passes all 7 tests. The rule is also not scikit-learn's, which breaks ties by `random_state`. | Script: the `>=` program passes every test; so does a program without the pure-node stop, which is equivalent and needs no test. On `[[1, 10], [2, 20], [3, 30], [4, 40]]`, `[0, 0, 1, 1]`, scikit-learn with `random_state=0` picks feature 1. | The fix needs a test, not a sentence. Add hidden test 8 (the model solution passes, the starter fails, the `>=` program fails; checked): `{"call": "build_tree_depth2([[1, 10], [2, 20], [3, 30], [4, 40]], [0, 0, 1, 1], [[1, 40]])", "expect": "({\"feature\": 0, \"threshold\": 2.5, \"left\": {\"leaf\": 0}, \"right\": {\"leaf\": 1}}, [0])", "compare": "equal"}`. Add `byKey` "test-8": "Both features split these four rows perfectly. Strict `>` keeps feature 0, found first." In `how`, replace the first and third sentences with: "Check runs 8 hidden tests: the rules and predictions on the 12 loans and on 40 seeded loans." and "Every expected value but the last was produced by scikit-learn's own tree; the last is a two-feature tie, where scikit-learn would choose by its random state."

13. `l5-bagging.json` | `screens[7].widget.options[3].why`; `homework-2.json` | `items[6].widget.options[1].why` | imprecise, minor (fix-pass text of round 1) | "Only wobble between 0.24 and 0.26, with no trend" and "show no trend after about 10 trees". The error does not improve, but it does drift up and settle. | The bagged stump error is 0.2425 at 10 to 20 trees, 0.2455 at 30 to 40, and 0.2585 from about 70 trees to 500, the value it already had at 2 trees. Its correlation with $B$ from 10 to 100 is +0.68. The range and the conclusion are right. | Fix, lesson 5: "You blamed the count. From 10 to 100 trees the bagged stumps flip between about 0.24 and 0.26 and end at 0.2585, no better than 2 trees: every resample splits on leverage." Homework 2: "Bagged stumps do not improve after about 10 trees; the error only flips between two levels. More of them change nothing."

Notes that are not findings:

- `l11-gradient-boosting.json` `screens[7]`: the function is named `hgb_time_ordered_stop` but fits `GradientBoostingClassifier`, and its correct line sets its 2 trees against the histogram model's 24. The contrast holds: the histogram model itself is best at 1 tree on the later block (script).
- `l12-trees-on-returns.json` `screens[9]`: $t = 4.09$ and 3.39 are exact from the counts (567 and 556 of 980 against 503). From the rounded cells 0.579 and 0.513 a learner gets 4.13; no key depends on it.
- `l6-random-forest.json` `screens[3]`: the measured $\rho$ and $\sigma^2$ name no seeds. Two hundred fresh books give 0.095 and 0.151 for bagging and 0.036 and 0.181 for $m = 2$, within sampling error of the printed 0.11, 0.146, 0.04 and 0.175, and the ratio of the floors is the same.

## Overlap with earlier reads

Read after commit `bfc41b7` (ledger, script and findings committed blind): `audit-ensembles-1-3.md` (round 1, its watch list, simulation table and fix pass), `review-2.1.md`, `review-problems-ensembles-1-3.md`, the ensembles lines of `review-holes-1.6-2.1.md`, and the ensembles row of `docs/reports/concept-audit-log.md`.

| This round's finding | Earlier reads |
|---|---|
| 1, Gini and entropy "nearly always choose the same split" | Round 1 simulated the claim (`l2.agree`: same root split in more than 75% of 2,000 nodes) and passed it under that reading. Not raised. New here. |
| 2, "12 books ... steady" | Round 1 reproduced 0.7 points over 12 books of its own choosing and passed it. The missing seed list and "steady" were not raised. New here. |
| 3 to 10 | Not named by any earlier read. |
| 11, "close to a full forest" (wrong) | Not named by any earlier read. New `wrong`. |
| 12, tie rule not tested | Round 1's watch list notes that `homework-1` `test-7` is not reached by a program without the purity check. The `>=` program and the tie rule were not raised. New here. |
| 13, bagged stumps "no trend" | Round 1 finding 9, same two sites ("flat by 10 trees"). The fix replaced "flat" by "wobble, no trend", which keeps part of the defect. Found by both. |

| Conceptual findings | Count |
|---|---|
| Found by this round only | 12 |
| Found by earlier reads only (19 of round 1 and 8 before it, all fixed before `9e29f82` and read as correct here) | 27 |
| Found by both (finding 13 with round 1 finding 9) | 1 |

New `wrong` this round: 1 (finding 11), none of it from the fix-pass read. Under the convergence rule (at most one new `wrong` per three levels, fix-pass read done) the course meets the count for closing once this round's fix pass is read.

None of this round's findings contradicts a round 1 fix. Nineteen of the twenty round 1 fixes read as correct; the twentieth (finding 9) is finding 13.

## Gates

All at `9e29f82` content, with `OMP_NUM_THREADS=1`. Content is unchanged, so no playthrough and no voice scan.

- `node tools/validate.mjs`: 0 errors, 6,491 warnings.
- `node tools/run-number-scripts.mjs --only ensembles`: 3 of 514 scripts, 3 passed, 0 new failures.
- `docs/reports/ensembles-L1-3-concepts-r2.py` (this round): exit 1, 1,093 checks, 13 failing, one per finding, about 125 s.
- `docs/reports/ensembles-L1-3-concepts.py` (round 1, run, not read): exit 0, 248 checks, 0 failing, 101 s.
- `node tools/grade-all.mjs --code --local-cdn <pkgs> --file <each of the 21 files>`: exit 0, 0 failures; 221 widgets checked and 44 Python code widgets run under the local Pyodide.
- Inbox: two bullets appended blind to `docs/BACKLOG-INBOX.md` under "Raised later (audit ensembles r2)": a validator lead for reliability claims without a seed list, and a grade-all warning for a tie rule that no mutant tests.

## Fix pass

Opus fixer, branch `fix-s15-ensembles-r2`, from `738039c`. Own runs in the round folder `ensembles-r2-fix` (fixer's `verify.py`, `OMP_NUM_THREADS=1`), on seeds of its own where the claim allows.

1. fixed differently. Own run: on 300 books of `make_loans` (seeds 3000 to 3299), scikit-learn's Gini and entropy stumps pick different root splits on 18% of books of 150 and 22% of books of 300; over all pairs of candidate splits on 40 books, 97.1% are ranked alike (Raileanu and Stoffel 2004: about 2% disagreement). True as stated. Explain now says "on simulated loan books they rank two candidate splits the same way about 97 times in 100" and "on books of 150 to 300 loans, they pick different root splits about one time in five"; option why and feedback as the auditor's.
2. fixed. Own run: seeds 100 to 123, each scored on 2,000 new loans: mean gain 0.544 points, 17 wins, range -0.70 to 1.50; my seeds 200 to 223 give 0.60 and 19 wins, so "not on every book" holds on fresh seeds too. True as stated. The line says "each scored on 2,000 new loans" as well.
3. fixed differently. Own run on book 9, depth 3, $m = 1$, `random_state` 0, 1, 2: 49% to 67% of trees and 29% to 35% of test paths use leverage; theory $(7/8)^3 = 0.67$ of paths miss it. Key text: "with only 3 levels most paths never use leverage: high bias" (65% to 71% never do), not "two in three".
4. fixed. $(5/6)^6 = 0.3349$, $e^{-1} = 0.3679$. Text: "A book of 6 expects $(5/6)^6$, or 33.5%; large books expect 36.8%."
5. fixed. Own run on book 9: 36 loans without an OOB tree at 5 trees, none at 20 or 50.
6. fixed differently. scikit-learn's splitter skips a constant feature, and shuffling a constant column returns it (checked: a forest with an added column of 1s never splits on it; both importances exactly 0). The sentence is scoped to the screen's case: "Here both zeros mean this model never used the column."
7. fixed. Own run: all rows give 12.747 to 12.768 over seeds 0 to 4 (spread 0.020), half rows 12.115 to 13.272 (1.157). scikit-learn `GradientBoostingRegressor` docs, `random_state`: it permutes the features at each split, so with all rows and all features it only breaks ties.
8. fixed differently. The screen's own three panels (its hidden tests) give depth 2 at 1.3853, 1.8458 and 2.0899 against stumps at 4.95 to 6.11 and a noise sd of 1 in `make_regime`. Text: "Depth 2 scores 1.39 to 2.09: far below the stumps, though still above the noise floor of 1."
9. fixed. Own run: `n_iter_` is 100 on all 2,000 firms of `make_credit(1)` and 88 on the first 1,500.
10. fixed differently. Under `KFold(5, shuffle=True, random_state=0)` the model scoring day 400 trains on 463 of days 401 to 979 (and 321 earlier days), so "trained on days 401 onwards" would be false. Text: "The model scoring day 400 was trained on most of days 401 to 979: no trader ever had that."
11. fixed. Wrong, true as stated by the auditor: own run, `RandomForestClassifier(n_estimators=100, oob_score=True)` on `make_loans(1, 400)` gives 0.8200, 0.8125, 0.8400, 0.8300, 0.8225 at seeds 0 to 4; 0.7725 is the forest's OOB on book 9. Text: "a full forest of 100 deep trees reaches about 0.82 there."
12. fixed. Test 8 as the auditor's, under Pyodide (`grade-all --code --file homework-1.json`, 0 failures): the model passes, the starter fails, and a recorded mutant (`>=` for `>`) first fails test 8; a probe copy marking that mutant as test 7 fails with `mutant-wrong-test`, so test 8 is where it fails first. Own run: scikit-learn with `random_state` 0 picks feature 1 at 25.0 (seeds 2 to 4 pick feature 0). Added `byKey.test-8` and `mutants`; `how` as the auditor's, except "a pure node and a tie"; prose now adds "A last test checks the tie rule, where scikit-learn would choose by its random state instead."; feedback correct "Your tree matches scikit-learn's on every book and keeps the first split on a tie."
13. fixed differently. Own run: from 10 to 100 trees the bagged stump error takes the values 0.2425, 0.2430, 0.2455, 0.2585 and 0.2605, so "flips between two levels" would be false; it is 0.2585 at 2 trees and at 100. Lesson 5: "From 10 to 100 trees the bagged stumps move between about 0.24 and 0.26 and end at 0.2585, the same as at 2 trees: every resample splits on leverage." Homework 2: "Bagged stumps do not improve after about 10 trees; the error only moves up and down a little. More of them change nothing."

Counts: 8 fixed, 5 fixed differently, 0 disputed.

Keys and slips: no graded key, slip value or answer changed. The keyed option text of `l6-random-forest` `quiz[2]` (option 0) was reworded; it stays the key. Tests added: `homework-1` `items[4]` hidden test 8, with `byKey.test-8` and one recorded mutant (test 8). No existing test changed.

Checks: the round 2 script gains 11 checks that read the new sentences and recompute their numbers (one per site group); its earlier checks of the old wording pass because the old phrases are gone. The round 1 script's `l5.stumps_flat` check, which looked for "wobble between 0.24 and 0.26" and "only a wobble", now looks for the new wording.

Gates (`OMP_NUM_THREADS=1`):

- `ensembles-L1-3-concepts-r2.py`: exit 0, 1,106 checks, 0 failing. `ensembles-L1-3-concepts.py`: exit 0, 248 checks, 0 failing.
- `run-number-scripts --changed 738039c`: 6 of 514 scripts, 6 passed, 0 new failures. `--only ensembles`: 3 passed.
- Validator: 0 errors, 6,495 warnings. Voice 35: 0 over 35 words, 0 explanations over three sentences.
- `grade-all --code --file`: 0 failures on all 10 edited files (30 Python code widgets run).
- Playthrough of the 8 lessons and 2 homework sets edited, desktop and `--mobile`: all 20 passed.

## Fix-pass read

Range `738039c..16d4439`, course folder plus the changed lines of `docs/reports/ensembles-L1-3-concepts.py` and `-r2.py`, read blind (audit text, reviews and ledgers unopened). Every empirical line was rerun with the venv Python (`OMP_NUM_THREADS=1`) on the lesson's generator and on fresh seeds; homework-1 `items[4]` was replayed with the model, the starter, the `>=` program and scikit-learn, and through `grade-all --code --file` (0 failures). Scripts: scratchpad `rounds/ensembles-r2-read/` (`hw1.py`, `a.py`, `l6b.py`, `l10.py`, `l11.py`). Gates at a8b6f97: validator 0 errors, voice 0 and 0, number scripts 3 of 3, both concepts scripts exit 0 (248 and 1,106 checks).

| # | Site | Claim | Verdict | Basis |
|---|---|---|---|---|
| 1 | homework-1 `items[4].prose` | a last test checks the tie rule, where scikit-learn would choose by its random state | correct | run: on the four tie rows `DecisionTreeClassifier(max_depth=2, random_state=s)` roots on feature 1 for s = 0, 1 and feature 0 for s = 2, 3 (19 of 40 seeds pick feature 1) |
| 2 | homework-1 `items[4].widget.tests[7]` | expect feature 0 at 2.5, leaves 0 and 1, query `[1, 40]` gives 0 | correct | derivation: both features reach gain 0.5 at their middle midpoint, feature 0 is met first; model passes, starter fails all 8 |
| 3 | homework-1 `items[4].widget.how` | 8 tests (4 + 2 + pure node + tie); every expected value but the last is scikit-learn's | correct | run: tests 1 to 6 reproduced from scikit-learn at `random_state=0`; test 7 is a one-class leaf |
| 4 | homework-1 `items[4].widget.mutants[0]` | the `>=` program first fails test 8 | correct | run: passes tests 1 to 7, returns feature 1 at 25.0 and `[1]` on test 8; `grade-all --code --file` 0 failures |
| 5 | homework-1 `items[4].feedback.correct` | matches scikit-learn on every book and keeps the first split on a tie | correct | rows 2 to 4 |
| 6 | homework-1 `items[4].feedback.byKey.test-8` | both features split the four rows perfectly; strict `>` keeps feature 0 | correct | run: the line is reached by the `>=` program, whose only change is `>` to `>=` |
| 7 | homework-2 `items[3].explain.text` | a full forest of 100 deep trees reaches about 0.82 on book 1 | correct | run: `RandomForestClassifier(100, oob_score=True)` on `make_loans(1)` scores 0.8200 at seed 0; seeds 0 to 9 give 0.8125 to 0.84, mean 0.8285 |
| 8 | homework-2 `items[6].widget.options[1].why` | bagged stumps do not improve after about 10 trees; the error only moves a little | correct | run: book 1 has 0.2425 at 10 trees and 0.2585 from 50 to 500; on 20 fresh books the mean error is 0.2389, 0.2401 and 0.2400 at 10, 100 and 500 trees, largest swing 0.017 |
| 9 | l10 `screens[4].prose` | with all rows the seed only breaks ties between equal splits; with half the rows it moves the answer far more | correct | run: table reproduced (spreads 0.02 and 1.15); seeds 0 and 3 first differ at tree 28 on a 4-row node where the two splits leave the same SSE to 10 places; on 12 fresh panels the half-row spread is at least 3.2 times the all-rows one |
| 10 | l10 `screens[6].explain.text` | depth 2 scores 1.39 to 2.09: far below the stumps, still above the floor of 1 | imprecise | run: true of the screen's three panels (1.8458, 1.3853, 2.0899), but the line follows "On every seed"; 30 fresh `make_regime` panels give 1.32 to 4.10. Above 1 on 30 of 30 and at most half the stump's MSE, so the comparison holds |
| 11 | l11 `quiz[0].prose` | on all 2,000 firms of `make_credit(1)` the fit reports `n_iter_ = 100` | correct | run: 100 on the 2,000 rows, validation loss still falling; 88 on the first 1,500, so the qualifier is needed |
| 12 | l12 `screens[9].widget.options[1].why` | the model scoring day 400 was trained on most of days 401 to 979 | correct | derivation: each fold trains on 784 of 980 days; run: 463 of the 579 later days at seed 0 (466 and 462 at seeds 1 and 7). Matches the hints and the 980-day table |
| 13 | l2 `screens[7].explain.text` (first claim) | Gini and entropy rank two candidate splits the same way about 97 times in 100 | correct | run: 300 fresh books each of 150, 200, 300 and 400 loans, 2,000 random pairs per book: 0.969 to 0.973 |
| 14 | l2 `screens[7].explain.text` (second claim) | on books of 150 to 300 loans they pick different root splits about one time in five | correct | run: 0.177, 0.187 and 0.183 at 150, 200 and 300 loans; scikit-learn's two criteria differ at the root on 15 to 19 of 100 books |
| 15 | l2 `quiz[2].widget.options[1].why` | the two scores rank a given pair the same way about 97 times in 100 | correct | row 13 |
| 16 | l2 `quiz[2].feedback.correct` | the two rarely rank two splits differently | correct | row 13: about 3 pairs in 100 |
| 17 | l5 `screens[7].widget.options[3].why` | from 10 to 100 trees the bagged stumps move between about 0.24 and 0.26 and end at 0.2585, as at 2 trees | correct | run: range 0.2425 to 0.2605, 0.2585 at 2 and at 100 trees (prefix vote and refit), every stump splits on leverage; the bar canvas shows 0.2585 |
| 18 | l6 `screens[6].explain.text` | on 24 fresh books (seeds 100 to 123) the average gain was 0.5 points and $m = 2$ won on 17 | imprecise | run: 0.54 and 17 only when book b is scored on `make_loans(b + 5000, 2000)` with forest seed 0, which the line does not name. Other test draws or forest seeds give 0.66 to 1.02 points and 18 to 22 wins; the lesson's own 2,000 loans give 0.92 and 24 of 24. On 200 fresh books the gain is 0.77 points (standard error 0.05) with 167 wins, 5 ties and 28 losses. "Modest, and not on every book" holds; the figures sit at the low end |
| 19 | l6 `quiz[2].widget.options[0].text` | with 3 levels most paths never use leverage | correct | derivation: $(7/8)^3 = 0.67$; run: 29% of rows on book 9 pass a leverage split (28% to 41% on 10 fresh books) |
| 20 | l7 `screens[0].feedback.correct` | a book of 6 expects $(5/6)^6$, or 33.5%; large books expect 36.8% | correct | $(5/6)^6 = 0.3349$, $e^{-1} = 0.3679$; the table has 8 zeros in 24 cells and each column sums to 6 |
| 21 | l7 `quiz[1].widget.options[1].why` | with enough trees every row gets an OOB prediction | correct | derivation: a row misses every OOB set with probability $0.632^B$; run on book 9: 36 loans without one at 5 trees, 3 at 10, none from 20 |
| 22 | l8 `screens[8].explain.text` | here both zeros mean this model never used the column | correct | derivation: a constant column has no threshold, so no split and no impurity share; a shuffle returns the same column |
| 23 | `ensembles-L1-3-concepts.py` line 587 | the check looks for the two new strings | correct | script exits 0, 248 checks |
| 24 | `ensembles-L1-3-concepts-r2.py`, 11 new checks | each reads the new string and recomputes it | correct | script exits 0, 1,106 checks; each agrees with my own run. The L6 check holds the unnamed test seeds of row 18 |

24 rows: 22 correct, 2 imprecise, 0 wrong, 0 misleading, 0 unverified. Canvases and captions on the edited screens (l5 `screens[7]`, l6 `screens[6]`, l7 `screens[0]`, l10 `screens[4]` and `screens[6]`, l12 `screens[9]`) match the new text.

Follow-ups

1. l6-random-forest.json | `screens[6].explain.text` | imprecise, minor | The 0.5 points and 17 wins depend on test books the line does not name, and they understate the usual gain. | Row 18: 0.54 and 17 need test seeds b + 5000; 200 fresh books (seeds 1000 to 1199, each scored on `make_loans(seed + 50000, 2000)`, forest seed 0) give 0.77 points and 167 wins. | Replace the last sentence with: "On 200 fresh books the average gain was about 0.8 points, and $m = 2$ won on about five in six: modest, and not on every book." Record the seeds in the concepts script's L6 check. Smaller alternative: keep the sentence and write "each scored on 2,000 new loans from seed + 5000".
2. l10-small-steps.json | `screens[6].explain.text` | imprecise, minor | "1.39 to 2.09" reads as the range on every seed; it is the range of this screen's three panels. | Row 10: fresh panels give 1.32 to 4.10. | Replace the second sentence with: "On these three panels depth 2 scores 1.39 to 2.09: far below the stumps, though still above the noise floor of 1."

Outside the range, not counted: homework-1 `items[4].feedback.byKey.test-7` names a missing pure-node check, but a program without that check passes all 8 tests (the no-gain rule already returns the leaf), so the line is reached only by other mistakes.

## Fix pass (fix-pass read follow-ups)

Opus fixer, branch `fix-s15-ensembles-r2b`, from `28d752c`. Own runs in the round folder `ensembles-r2b-fix` (`l6.py`, `l10.py`, `mut.py`, two probe copies of homework-1), `OMP_NUM_THREADS=1`.

1. fixed. Own run, two independent sets of 200 fresh books (`make_loans` 8-feature generator of l5 `screens[10]`, 400 loans each, scored on 2,000 new loans): seeds 1000 to 1199 with test seeds + 50000 and forest seed 0 give 0.774 points (standard error 0.050), 167 wins, 5 ties, 28 losses; seeds 3000 to 3199 with test seeds + 70000 and forest seed = book seed give 0.761 points (0.054), 168 wins, 3 ties, 29 losses. True as stated: 0.5 and 17 hold only for the unnamed test seeds b + 5000. Last sentence now: "On 200 fresh books, each scored on 2,000 new loans, $m = 2$ gained about 0.8 points on average and won on about five in six: modest, and not on every book." (167 / 200 = 0.835, 5 / 6 = 0.833.) One sentence, so the explanation stays at three.
2. fixed. Own run: the screen's three hidden-test panels give depth 2 at 1.8458, 1.3853 and 2.0899; 30 fresh `make_regime` panels (seeds 500 to 529) give 1.22 to 2.71. True as stated. Text: "On these three panels depth 2 scores 1.39 to 2.09: far below the stumps, though still above the noise floor of 1."
3. fixed differently (true as stated: `wrong`, minor). Under Pyodide (`grade-all --code`, probe copies): dropping the pure-node stop alone passes all 8 tests, and so does taking a split that gains nothing alone (best gain starting at `float("-inf")`). Derivation: on a pure node `gini` is exactly 0.0 and so is every child's, so every split gains exactly 0.0 and the strict `>` from 0.0 refuses it; the program then returns the same `{"leaf": majority(y)}`. No test can tell a missing pure-node check alone, so no test 9 was added. What first fails test 7, confirmed under Pyodide by a probe that recorded each as test 6 (`mutant-wrong-test: first fails test 7`): (a) no pure-node stop together with a split that gains nothing (`-inf` start, or `>=`), which returns `{"feature": 0, "threshold": 1.5, ...}`; (b) a `predict_one` that reads a split at the root, which raises a `KeyError` on a one-leaf tree. New `byKey.test-7`: "These two rows are pure, so the answer is `{\"leaf\": 1}`. Stop at a pure node and never take a split that gains nothing. `predict_one` must also work when the whole tree is one leaf." Both programs added to `mutants` with `test: 7`. The other line, `byKey.test-8`, is reached first only by the recorded `>=` mutant (rechecked: it passes tests 1 to 7). Not counted, for the next reader: a program that splits when nothing gains (with the pure-node stop) passes all 8 tests, but scikit-learn itself makes such a split (checked: on `[[1], [1], [2], [2]]`, `y = [0, 1, 0, 1]` it splits at 1.5 for every `random_state`), so the item's no-gain rule is its own and a test for it was not added.

Counts: 2 fixed, 1 fixed differently, 0 disputed.

Keys and slips: none changed. Tests: none added or changed; homework-1 `items[4]` gains two recorded mutants (test 7) and a new `byKey.test-7` line.

Checks: `ensembles-L1-3-concepts-r2.py` gains three checks (the L6 sentence recomputed on seeds 1000 to 1199, the L10 sentence's scope, the homework-1 test-7 line with its two mutants) and two recorded-mutant checks from its existing loop; its round 2 L6 check of "seeds 100 to 123" now applies only while that text is present.

Gates (`OMP_NUM_THREADS=1`):

- `ensembles-L1-3-concepts-r2.py`: exit 0, 1,111 checks, 0 failing (275 s). `ensembles-L1-3-concepts.py`: exit 0, 248 checks, 0 failing.
- Validator: 0 errors, 6,503 warnings. Voice 35: 0 over 35 words, 0 explanations over three sentences.
- `grade-all --code --file`: 0 failures on homework-1, l6 and l10 (8 Python code widgets run, the three homework-1 mutants among them).
- Playthrough of l6, l10 and homework-1, desktop and `--mobile`: all 6 passed.
- `run-number-scripts --changed 28d752c`: 6 of 514 scripts, 6 passed, 0 new failures.
