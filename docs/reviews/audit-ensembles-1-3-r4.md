# Concept audit: ensembles (Trees and Ensembles), levels 1 to 3, round 4 (blind)

Blind commit: `45832e0`. Branch `audit-s15-ensembles-r4`. Stage 2 course (topic 2.1), so the full ledger applies.
Auditor: Fable reader with no sight of the earlier reviews, audits, ledgers, author reports or inbox until the ledger, script and findings below were committed.

## Files read

All 21 content files of levels 1 to 3, every screen, quiz item, part, hint, feedback line, hidden test and mutant:
`l1-yes-no-questions`, `l2-good-split`, `l3-memorising`, `l4-predicting-numbers`, `review-1`, `homework-1`, `problems-1`;
`l5-bagging`, `l6-random-forest`, `l7-out-of-bag`, `l8-which-features`, `review-2`, `homework-2`, `problems-2`;
`l9-fixing-mistakes`, `l10-small-steps`, `l11-gradient-boosting`, `l12-trees-on-returns`, `review-3`, `homework-3`, `problems-3`.
Also `course.json` (level map), `app/content/curriculum.json` (stage) and the lesson names of the courses the text points to. The course has no fluency files.

## Sources

- James, Witten, Hastie, Tibshirani and Taylor, *An Introduction to Statistical Learning with Applications in Python* (ISLP), ch. 8: 8.1 trees, 8.2.1 bagging, 8.2.2 random forests, 8.2.3 boosting, algorithms 8.1 and 8.2.
- Hastie, Tibshirani and Friedman, *The Elements of Statistical Learning*, 2nd ed. (ESL): ch. 7.10 (selection bias), 9.2 (trees, impurity, pruning), 10 (boosting: 10.3, 10.10 with algorithm 10.3 and table 10.2, 10.11, 10.12, 10.13), 15 (random forests: eq. 15.1, 15.3.1 out-of-bag, 15.3.2 importance, 15.3.4 overfitting).
- Breiman, Friedman, Olshen and Stone (1984), *Classification and Regression Trees*, ch. 3 (cost-complexity pruning) and ch. 4 (splitting rules).
- Breiman (1996), Bagging predictors; Breiman (2001), Random forests; Friedman (2001), Greedy function approximation; Friedman (2002), Stochastic gradient boosting.
- Strobl, Boulesteix, Zeileis and Hothorn (2007), Bias in random forest variable importance measures. Niculescu-Mizil and Caruana (2005), Predicting good probabilities with supervised learning.
- López de Prado, *Advances in Financial Machine Learning*, ch. 7 (purging, embargo, leakage through overlapping labels). Efron and Tibshirani (1993), ch. 17 (the 0.632 share).
- scikit-learn 1.6 user guide: 1.10 Decision trees, 1.11 Ensembles (bagging, forests, gradient boosting, histogram boosting, monotonic constraints), 3.1 Cross-validation, 4.2 Permutation feature importance. Behaviour checked against scikit-learn 1.6.1 itself.

## Ledger and script summary

- Ledger: `docs/reports/audit-ensembles-1-3-r4-ledger.md`, 3,740 rows. Verdicts: correct 3,729, imprecise 11, wrong 0, misleading 0, unverified 0. The 11 imprecise rows are the sites of the five findings below.
- Concepts script: `docs/reports/ensembles-L1-3-concepts-r4.py`, 318 checks, each reading the JSON at its path. It takes about five minutes on one thread. Exit code 1: 9 checks fail, all on content (findings 1 to 4, six of them the six `how` lines of finding 4). Finding 5 is a timing claim and is measured with `grade-all --timing`, not in the script.
- Named mistakes: every `byKey.test-N` line (14 lines in 8 widgets) was replayed twice. Once under Pyodide 0.27.7 through the page grader (`grade-all --code` on temporary copies carrying my own mutants), and once in section E of the script. Each named mistake first fails the test its line names. There is no `byKey.error` line.

## Verdict

| severity | serious | minor | total |
|---|---|---|---|
| wrong | 0 | 0 | 0 |
| imprecise | 0 | 5 | 5 |
| misleading | 0 | 0 | 0 |

No `wrong` in the three levels, and none in the round 3 fix. Five minor imprecisions: one slip line whose words do not give its value, one "has 16 leaves" that is an upper bound, one option about an attribute the lesson's model does not have, six `how` lines whose test breakdown misreads, and one timing phrase.

## What was checked

1. Definitions and results against the sources: Gini and entropy (ISLP eq. 8.6 and 8.7), weighted impurity gain, cost-complexity pruning and the weakest link (CART ch. 3), leaf means and the squared-error criterion, the 0.632 share, the variance of an equicorrelated average (ESL eq. 15.1) and its derivation, random features per split and scikit-learn's defaults, the out-of-bag estimate, impurity and permutation importance, partial dependence, boosting on residuals (ISLP algorithm 8.2), shrinkage and subsampling, depth as interaction order, pseudo-residuals for squared error and log loss, the Newton leaf step, early stopping, histogram binning, monotonic constraints, walk-forward splits with a gap, and the standard error of a hit rate.
2. Every graded key, table cell, slip value and accept line recomputed, each slip from the mistake its feedback line names (script sections A to C).
3. Every quoted model figure refitted on the lesson's own seed with scikit-learn 1.6.1. All reproduce: the depth curves and pruning path of lesson 3, the volatility trees of lesson 4, the bagging curve and stump figures of lesson 5, the root-split table, error by $m$ and calibration table of lesson 6, the OOB curve and OOB against CV of lesson 7, both importance charts, the ablation and the partial dependence of lesson 8, the stump and depth-4 curves of lesson 9, the three learning-rate curves, seed table and 16-cell grid of lesson 10, the early-stopping and monotone figures of lesson 11, and the hit rates, AUC, P&L, shuffled-fold column and fold table of lesson 12.
4. Fresh seeds for every keyed or stated effect of a model on a panel:
   - lesson 2: Gini and entropy rank a pair of splits alike in 97.1% of 59,786 pairs; the root split differs in 18% to 20% of books of 150 to 300 loans.
   - lesson 3: the unlimited tree is worse than the best limited depth on 100 of 100 books; CV picks depth 1 on 91% of 200 one-threshold books.
   - lesson 4: over 2,000 seeds the line wins on `make_linear` 95.7% of the time and the tree on `make_step` 87.8%; the tree beats the line on `make_vol` on 300 of 300.
   - lesson 5: one bootstrap tree is 0.99 points worse than the tree on all rows (standard error 0.11, 300 books); every one of 500 bootstrap stumps on book 1 and 500 on fresh books splits on leverage with the high side riskier.
   - lesson 6: pairs of trees on 200 fresh books give $\rho = 0.10$, $\sigma^2 = 0.157$, floor 0.0157 for bagged trees and $\rho = 0.038$, $\sigma^2 = 0.184$, floor 0.0071 for $m = 2$. The lesson prints 0.11, 0.146, 0.016 and 0.04, 0.175, 0.007. $m = 2$ beats $m = 8$ by 0.72 points on average (standard error 0.05) and on 83.5% of 200 books. Low votes overstate and high votes understate default on 40 of 40 books.
   - lesson 7: OOB accuracy is 1.2 points below test accuracy on average (60 books). On pure-noise returns with 10-day labels OOB averages 0.71 and walk-forward 0.49; the labels' lag-one correlation is 0.70 against $(2/\pi)\arcsin 0.9 = 0.713$.
   - lesson 8: on 30 fresh books the random id takes 0.15 of the impurity credit and nothing on new loans, looks important on training rows every time, and dropping both cover columns always costs more than 5 points.
   - lesson 9: depth-4 boosting ends worse than 20 stumps on 99% of 200 seeds.
   - lesson 10: stumps score 0.91 to 1.48 times the variance of $y$ on 60 `make_regime` seeds; depth 2 is below them on all.
   - lesson 11: the right monotone rule costs at most 0.004 of log loss on 40 seeds and the reversed rule at least 0.06; with a random validation fraction on noise the later test is worse than the base rate on 30 of 30 series.
   - lesson 12: on 30 threshold panels the forest beats logistic on 80% and boosting on 77%; the best tree clears two standard errors on 30%.
5. `how` lines: the stated test count of all 44 code widgets against `tests`, and every stated count of trees, models, stumps and seconds (61, 150, 300, 200 trees; 15 and 6 models; at most 200 trees per fit; up to 300 stumps). Seconds were read from `grade-all --code --timing --jobs 1` under Pyodide.
6. scikit-learn behaviour stated in the text: tie-breaking by `random_state`, `<=` goes left, stratified unshuffled folds for an integer `cv`, `ccp_alpha` pruning at a break-even value, the OOB warning and rows of zeros, classifier and regressor `max_features` defaults, `validation_score_` and `n_iter_`, `monotonic_cst`, `TimeSeriesSplit` with `gap`.
7. Course pointers: the nine lesson titles the text cites exist in the named courses (estimation l11, limits-thm l9, stat-learning l2, l9, l13, l14, validation l5, l6, l7, l9, l12), and every "screen N", "part N" and "lesson N" pointer inside the course leads to the screen it describes.
8. Code that teaches a method: no solution tunes on the test set or looks ahead; homework-1 and homework-2 tune on training rows only, lesson 12 stops boosting in time order.

## Fix-pass read (round 3 fix)

Range `1896024..b486dfe`, content strings only. Every new or changed sentence is also a ledger row.

| site | claim | verdict | basis |
|---|---|---|---|
| `homework-1.json` `items[4].prose` | "A row exactly at a threshold goes left." "One test checks the tie rule." | correct | scikit-learn sends `x <= threshold` left; test 8 is the two-feature tie. |
| `homework-1.json` `items[4].widget.how` | 9 hidden tests; a pure node, a tie and queries exactly on a threshold; every expected value but the tie's is scikit-learn's own tree | correct | 9 tests counted; tests 1 to 7 and 9 equal scikit-learn's depth-2 tree, test 8 is the stated exception (script `h1.builder`). |
| `homework-1.json` `items[4].widget.tests[8]`, `mutants[3]` | Queries (3.0, 1.0), (3.0, 2.0), (4.0, 4.0) give 1, 0, 1 | correct | Solution passes, starter fails, `<` in `predict_one` first fails test 9 (grade-all, script E). 3.0, 4.0 and 1.5 are exact in float32, so scikit-learn agrees. |
| `homework-1.json` `items[4].feedback.byKey.test-9` | A query exactly at a threshold goes left: test with `<=` in `predict_one` | correct | Named mistake replayed: first failing test is 9. |
| `homework-2.json` `items[6].explain.text` | Every stump splits on the same strong feature, risk rising the same way; the vote of 500 is one cut on it | correct | 100 bagged stumps on book 1: the vote changes once along a leverage grid (script `h2.stumps`); all bootstrap stumps split on leverage. |
| `l12-trees-on-returns.json` `screens[4].widget.how` | Tests 1 to 3 each fit 15 small models and test 4 fits 6 | correct | 5 folds by 3 models, and 2 folds by 3 models (script D). |
| same line | "a few seconds in all" (phrase kept by the fix) | imprecise, minor | 3.6, 3.2, 2.8 and 1.1 s under Pyodide, 10.7 s in all. Finding 5. |
| `l4-predicting-numbers.json` `screens[5].widget.options[3].why` | On fresh seeds the line wins on `make_linear` about 19 times in 20; the tree wins on `make_step` about 9 in 10 | correct | 95.7% and 87.8% over 2,000 fresh seeds each. |
| `l4-predicting-numbers.json` `screens[7].widget.tests[3]`, `widget.how` | 4 hidden tests; a training row exactly at the threshold; the split at 26.0 matches scikit-learn's root | correct | Solution passes, starter fails; scikit-learn's root threshold is 26.02, the same partition. |
| `l4-predicting-numbers.json` `screens[7].feedback.byKey.test-4` | The row at $x = 2$ belongs to the left leaf only; the right leaf is just 100 | correct | Building the right leaf with `>=` first fails test 4 (grade-all, script E). |
| `l5-bagging.json` `screens[7].hints[1].text` | Whatever the resample, every stump splits on leverage and calls the high side riskier | correct | 1,000 bootstrap stumps, no exception. |
| `l5-bagging.json` `screens[7].explain.text` | Their vote is one cut: 0.2660 to 0.2585 | correct | Refit: single stump 0.2660, 100 bagged stumps 0.2585. |
| `l6-random-forest.json` `screens[8].widget.options[2].why` | "Look at the last row: a mean vote of 0.934 against 96% defaulted." | correct | The 0.9 to 1.0 row is the last of the table. |
| `l7-out-of-bag.json` `screens[7].widget.how` | The longest test grows 300 trees and takes a few seconds at most | correct | 50 + 5 × 50 = 300; 2.1 s under Pyodide. |

No `wrong` in the fix pass. One minor imprecision, a phrase the fix left in place.

## Findings

1. `l2-good-split.json` | `screens[7].feedback.byKey.sum` | imprecise, minor | The line says "You subtracted 0.811 without weighting each side by one half". That mistake gives $1 - 0.811 - 0.811 = -0.622$, not the slip value 0.378. | The slip 0.378 is $2 - 2 \times 0.811$, the two sides' separate drops added, as the line's own formula admits. Recomputed in the script (`l2.s7 byKey.sum`). The key 0.189 and the other slip are right. | Paste: "You added the two sides' drops, $(1 - 0.811) + (1 - 0.811)$. Weight each side by one half instead: the gain is $1 - 0.811$." Basis: $(1 - 0.811) + (1 - 0.811) = 0.378$.

2. `l9-fixing-mistakes.json` | `screens[6].explain.text` | imprecise, minor | "Each depth-4 tree has 16 leaves for 40 trades". Sixteen is the most a depth-4 tree can have, not what these trees have. | The six depth-4 trees of this run on `make_trades(7)` have 14, 10, 10, 11, 7 and 8 leaves (scikit-learn 1.6.1; script `l9.s6`). Lesson 4's own canvas shows 15 leaves at depth 4. The conclusion holds: training MSE is 3.5, 2.1 and 0.77 after rounds 1 to 3. | Paste, first sentence only: "Each depth-4 tree has up to 16 leaves for 40 trades, so two or three rounds memorise them." Basis: $2^4 = 16$ is a bound (ISLP 8.1.1).

3. `l11-gradient-boosting.json` | `quiz[3].widget.options[1].text` and `.why` | imprecise, minor | The option offers "The impurity importance stored in the model" for "the boosted credit model". The lesson's credit model is `HistGradientBoostingClassifier`, which stores none. | `HistGradientBoostingClassifier` has no `feature_importances_` in scikit-learn 1.6.1 (script `l11.q-imp`); only `GradientBoostingClassifier` has. A learner who looks for it on the lesson's model gets an `AttributeError`. The why line is true of the older estimator. | Paste, text: "The impurity importance, where the model stores one". Paste, why: "scikit-learn's histogram boosting stores none. Where a model has one, it is measured on training rows and favours features with many split points, as in lesson 8." Basis: scikit-learn 1.6 user guide 1.11.1.1 and 4.2.

4. Six `how` lines | `l1-yes-no-questions.json` `screens[7].widget.how`; `l5-bagging.json` `screens[10].widget.how`; `l6-random-forest.json` `screens[7].widget.how` and `screens[9].widget.how`; `l9-fixing-mistakes.json` `screens[5].widget.how`; `l11-gradient-boosting.json` `screens[7].widget.how` | imprecise, minor | Each reads "Check runs N hidden tests on [data] and one [other case]". N is the total, so the sentence reads as N tests on the data plus one more. | Counted against the hidden tests (script D): 5 of 6 on the 12 loans; 3 of 4 on `make_loans` (twice); 4 of 5 on `make_loans`; 4 of 5 on `fit_stumps` stumps; 3 of 4 on `make_daily`. The page then reports "of N tests", so the total is right and only the breakdown misleads. The course's other lines use a colon and are clear, for example lesson 3 screen 7. | Paste, first sentence of each, the rest unchanged:
   - l1 `screens[7]`: "Check runs 6 hidden tests: five on the 12 loans (`X12`, `y12` are loaded) and one tiny case."
   - l5 `screens[10]`: "Check runs 4 hidden tests: three on loans from `make_loans(seed, n)`, which is already defined, and one with an empty list of $B$."
   - l6 `screens[7]`: "Check runs 4 hidden tests: three on loans from `make_loans(seed, n)`, which is already defined, and one with an empty list."
   - l6 `screens[9]`: "Check runs 5 hidden tests: four on loans from `make_loans(seed, n)` and one on a book where no loan defaulted."
   - l9 `screens[5]`: "Check runs 5 hidden tests: four on stumps from `fit_stumps(x, y, n_rounds)`, which is already defined, and one on an empty list of trees."
   - l11 `screens[7]`: "Check runs 4 hidden tests: three on days from the predefined `make_daily(seed, n)`, and one on a toy series with a perfect signal."
   Basis: the `tests` arrays of the six widgets.

5. `l12-trees-on-returns.json` | `screens[4].widget.how` | imprecise, minor | "Tests 1 to 3 each fit 15 small models and test 4 fits 6, a few seconds in all." The counts are right; the time is not a few seconds in all. | `grade-all --code --timing --jobs 1` under Pyodide 0.27.7: 3,622, 3,237, 2,810 and 1,082 ms, 10.7 s in all, on a machine where the other timed lines hold (61 trees 1.1 s, 150 trees 2.4 s, 300 trees 2.1 s, 200 trees 3.3 s). The sentence was edited in the round 3 fix, which kept the phrase. | Paste, second sentence: "Tests 1 to 3 each fit 15 small models and test 4 fits 6. Each test takes a few seconds, about 10 in all." Basis: the timings above.

No finding needs more than a sentence, and none changes a graded answer.

Smaller observations, not findings: `homework-3.json` `items[0]` says its tests run "under a second"; the 300-stump test took 1.13 s here, the others 0.07 to 0.53 s, which is within timing noise. The measured $\rho$ and $\sigma^2$ of lesson 6 screen 4 (0.11, 0.146; 0.04, 0.175) come out at 0.10, 0.157 and 0.038, 0.184 on my 200 books; the floors agree to the printed precision, and the lesson presents the numbers as one measurement.
