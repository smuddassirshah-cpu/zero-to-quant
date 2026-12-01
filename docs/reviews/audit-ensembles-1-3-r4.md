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

- Ledger: `docs/reports/audit-ensembles-1-3-r4-ledger.md`, 3,740 rows. Verdicts: correct 3,731, imprecise 9, wrong 0, misleading 0, unverified 0. The 9 imprecise rows are the sites of findings 2, 3 and 4. (At the blind commit `c3ce2b3` the count was 3,729 and 11; the two extra rows belonged to findings 1 and 5, withdrawn below.)
- Concepts script: `docs/reports/ensembles-L1-3-concepts-r4.py`, 318 checks, each reading the JSON at its path. It takes about five minutes on one thread. Exit code 1: 8 checks fail, all on content (finding 2, finding 3 and the six `how` lines of finding 4).
- Named mistakes: every `byKey.test-N` line (14 lines in 8 widgets) was replayed twice. Once under Pyodide 0.27.7 through the page grader (`grade-all --code` on temporary copies carrying my own mutants), and once in section E of the script. Each line is reached by a program that first fails the test it names. There is no `byKey.error` line.

## Verdict

| severity | serious | minor | total |
|---|---|---|---|
| wrong | 0 | 0 | 0 |
| imprecise | 0 | 3 | 3 |
| misleading | 0 | 0 | 0 |

No `wrong` in the three levels, and none in the round 3 fix. Three minor imprecisions: a "has 16 leaves" that is an upper bound, an option about an attribute the lesson's model does not have, and six `how` lines whose breakdown of the tests misreads. Two blind findings (1 and 5) are withdrawn and not counted; their text is kept below with the reason.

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
5. `how` lines: the stated test count of all 44 code widgets against `tests`, and every stated count of trees, models, stumps and seconds (61, 150, 300, 200 trees; 15 and 6 models; at most 200 trees per fit; up to 300 stumps). Seconds were read from `grade-all --code --timing --jobs 1` under Pyodide; the first run shared the machine with my simulations, so its figures are upper bounds (see finding 5).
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
| same line | "a few seconds in all" (phrase kept by the fix) | correct | 1.3, 1.1, 1.0 and 0.4 s under Pyodide on an idle machine, 3.8 s in all. My blind figure of 10.7 s was taken under load; see finding 5, withdrawn. |
| `l4-predicting-numbers.json` `screens[5].widget.options[3].why` | On fresh seeds the line wins on `make_linear` about 19 times in 20; the tree wins on `make_step` about 9 in 10 | correct | 95.7% and 87.8% over 2,000 fresh seeds each. |
| `l4-predicting-numbers.json` `screens[7].widget.tests[3]`, `widget.how` | 4 hidden tests; a training row exactly at the threshold; the split at 26.0 matches scikit-learn's root | correct | Solution passes, starter fails; scikit-learn's root threshold is 26.02, the same partition. |
| `l4-predicting-numbers.json` `screens[7].feedback.byKey.test-4` | The row at $x = 2$ belongs to the left leaf only; the right leaf is just 100 | correct | Building the right leaf with `>=` first fails test 4 (grade-all, script E). |
| `l5-bagging.json` `screens[7].hints[1].text` | Whatever the resample, every stump splits on leverage and calls the high side riskier | correct | 1,000 bootstrap stumps, no exception. |
| `l5-bagging.json` `screens[7].explain.text` | Their vote is one cut: 0.2660 to 0.2585 | correct | Refit: single stump 0.2660, 100 bagged stumps 0.2585. |
| `l6-random-forest.json` `screens[8].widget.options[2].why` | "Look at the last row: a mean vote of 0.934 against 96% defaulted." | correct | The 0.9 to 1.0 row is the last of the table. |
| `l7-out-of-bag.json` `screens[7].widget.how` | The longest test grows 300 trees and takes a few seconds at most | correct | 50 + 5 × 50 = 300; 0.9 s by the fixer's timing, 2.1 s on my loaded run. |

No `wrong`, `imprecise` or `misleading` in the fix pass: all 14 rows are correct.

## Findings

1. **Withdrawn after the overlap read (not counted).** The blind text is kept for the record. `l2-good-split.json` | `screens[7].feedback.byKey.sum` | ~~imprecise, minor~~ | The line says "You subtracted 0.811 without weighting each side by one half". Read as $1 - 0.811 - 0.811$ that gives $-0.622$, not the slip value 0.378. | Reason for withdrawal: the line goes on "$1 - 0.811$, not $2 - 2 \times 0.811$". It names the learner's computation itself, each side's drop from 1 added without the halves, and that is 0.378. Rounds 2 and 3 passed the row on that reading, and it is the natural one. The script now checks that the quoted computation gives the slip value; the ledger row is `correct`.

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

5. **Withdrawn after the overlap read (not counted).** `l12-trees-on-returns.json` | `screens[4].widget.how` | ~~imprecise, minor~~ | Blind text: "a few seconds in all" against 3.6, 3.2, 2.8 and 1.1 s, 10.7 s in all, from `grade-all --code --timing`. | Reason for withdrawal: that run shared the machine with my own Monte Carlo runs. The round 3 fixer had timed the same four cases at 1.05, 1.06, 0.87 and 0.36 s. Rerun alone, they take 1.29, 1.13, 0.97 and 0.37 s, 3.8 s in all. The phrase is true. The other timing lines hold on the loaded run, so they hold with room on a quiet one.

No finding needs more than a sentence, and none changes a graded answer.

Smaller observations, not findings: the measured $\rho$ and $\sigma^2$ of lesson 6 screen 4 (0.11, 0.146; 0.04, 0.175) come out at 0.10, 0.157 and 0.038, 0.184 on my 200 books; the floors agree to the printed precision, and the lesson presents the numbers as one measurement. In lesson 12 screen 10 the cells 0.579 and 0.513 give $t = 4.13$ by hand against the printed 4.09, which is exact from the unrounded rates; no key depends on it. `l2-good-split.json` `screens[9].feedback.byKey.test-4` names no mistake and is reached by a program that treats a one-row side as no split (script E).

## Overlap with earlier reads

Read after commit `c3ce2b3` (ledger, script and findings committed blind): `audit-ensembles-1-3.md` (round 1 and its fix pass), `audit-ensembles-1-3-r2.md` (round 2), `audit-ensembles-1-3-r3.md` (round 3, its "Checked and left alone" list and its fix pass), `review-problems-ensembles-1-3.md`, the ensembles lines of `review-2.1.md`, the three earlier ledgers at the rows of my findings, and the ensembles rows of `docs/reports/concept-audit-log.md`.

| This round's finding | Earlier reads |
|---|---|
| 1, l2 `screens[7]` `byKey.sum` (withdrawn) | Rounds 2 and 3 pass the row as `correct`, "slip value recomputed from the mistake its line names". They are right: the line quotes $2 - 2 \times 0.811$. Withdrawn. |
| 2, l9 `screens[6].explain.text`, "has 16 leaves" | Rounds 2 and 3 pass the row as `correct`, on the curves and the training MSE. Neither counts the leaves. New here, imprecise. |
| 3, l11 `quiz[3]` option "stored in the model" | Rounds 2 and 3 pass both rows as `correct` on Strobl et al. and the user guide. No read names the missing attribute of `HistGradientBoostingClassifier`. New here, imprecise. |
| 4, six `how` lines "N hidden tests on ... and one ..." | Round 3 lists the same six lines under "Checked and left alone": the count includes the extra case and equals the number of tests. I agree on the count and still rate the wording imprecise, because the breakdown it gives is not the tests' and the course's colon form avoids it. Not a finding of any earlier read. |
| 5, l12 `screens[4].widget.how`, "a few seconds in all" (withdrawn) | Round 3 finding 3 corrected the model counts in this sentence; its fixer timed the cases at 3.3 s in all. My blind timing was taken under load. Withdrawn. |

| Conceptual findings | Count |
|---|---|
| Found by this round only (findings 2, 3 and 4) | 3 |
| Found by earlier reads only (43 before round 3 and 6 of round 3; all fixed before `45832e0` and read as correct here) | 49 |
| Found by both | 0 |

New `wrong` this round that no earlier read found: **0**, in the audit and in the fix-pass read. Under the convergence rule (at most one new `wrong` per three levels, fix-pass read done) the course meets the count for closing.

None of this round's findings contradicts an earlier fix. The six fixes of round 3 read as correct, and the two hidden tests it added are each first failed by the mistake their new line names.

## Gates

All Python runs with `OMP_NUM_THREADS=1`, at `45832e0` content.

- Validator: `node tools/validate.mjs`, 0 errors, 6,509 warnings (`content/manifest.json` restored, not committed).
- Number scripts: `run-number-scripts.mjs --only ensembles`, 3 of 3 passed, exit 0.
- Voice: `voice-scan.py 35` on the course, 0 sentences over 35 words, 0 explanations over three sentences.
- This round's concepts script: `ensembles-L1-3-concepts-r4.py`, 318 checks, 8 failing, exit 1. The eight are findings 2, 3 and 4 (six sites).
- Earlier concepts scripts: `ensembles-L1-3-concepts.py` 248 checks, 0 failing, exit 0; `-r2.py` 1,116 checks, 0 failing, exit 0; `-r3.py` 359 checks, 0 failing, exit 0 (its Pyodide replay is skipped without `--local-cdn` and not counted).
- `grade-all.mjs --code --file` on each of the 15 files with code widgets (l1 to l12, homework-1 to homework-3): 137 widgets and 44 Python code widgets, 0 failures, exit 0 each.
- Named-mistake replay under Pyodide: 21 programs in 8 temporary widget copies. 16 first fail the test their line names. The other five are controls: two equivalent programs pass every test, a swapped-weights program first fails test 1 of l2 screen 10 (its own line), and two leaks in homework-1 item 6 first fail tests 2 and 3, which carry no line.
- Playthrough: not run. No content was changed.
- Inbox: no engine limit met; nothing appended to `docs/BACKLOG-INBOX.md`.

## Fix pass

Opus fixer, branch `fix-s15-ensembles-r4` from `ed0523d`; content commit `5ab9031`. All Python runs with `OMP_NUM_THREADS=1`, scikit-learn 1.6.1. Withdrawn findings 1 and 5 left alone.

2. fixed differently. `l9-fixing-mistakes.json` `screens[6].explain.text`, first sentence now: "A depth-4 tree has up to 16 leaves, against 2 for a stump, so a few rounds fit the 40 trades almost exactly." "Has 16 leaves" is false as stated: the code is `DecisionTreeRegressor(max_depth=4, random_state=0)` on residuals, not a `max_leaf_nodes=16` cap (no `max_leaf_nodes` anywhere in the course or its scripts). My refit on `make_trades(7)` reproduces the canvas's depth-4 curve exactly and gives 14, 10, 10, 11, 7 and 8 leaves in rounds 1 to 6, each of depth 4; a `max_leaf_nodes=16` fit does not reproduce the curve. $2^4 = 16$ is the bound (ISLP 8.1.1). "A few rounds ... almost exactly": training MSE is 3.495, 2.065, 0.769 after rounds 1 to 3 and 0.049 after round 6, matching the prose's 0.05 and the step hint. I dropped "two or three rounds memorise them" because 2.07 after two rounds is not memorised.
3. fixed. `l11-gradient-boosting.json` `quiz[3].widget.options[1]`: text "The impurity importance, where the model stores one"; why "Histogram boosting in scikit-learn stores none. Where a model has one, it is measured on training rows and favours features with many split points, as in lesson 8." Basis: in scikit-learn 1.6.1 a fitted `HistGradientBoostingClassifier` has no `feature_importances_` (and no attribute containing "import"), a fitted `GradientBoostingClassifier` has one; the lesson's credit model is the monotone, early-stopped histogram model. The second sentence keeps the earlier-passed claim (user guide 1.10 and 4.2; Strobl et al. 2007). The why line opens with "Histogram boosting" rather than the auditor's lowercase "scikit-learn's"; the meaning is the same. The option stays wrong and permutation importance stays the key.
4. fixed. The six `how` lines now read "Check runs N hidden tests: K on A ... and one ..." exactly as the auditor pasted them. Basis: I listed each `tests` array: l1 s7 five on `X12` and one 3-row case; l5 s10 three on `make_loans`, one with `[]` for $B$; l6 s7 three on `make_loans`, one with `[]`; l6 s9 four on `make_loans`, one on an all-zero `y`; l9 s5 four on `fit_stumps` stumps, one on `[]` (third in order); l11 s7 three on `make_daily`, one on an 8-row series with `y` equal to the feature.

Keys or slips changed: none. Hidden tests added: none (no finding is a code finding). Checks updated: none needed; the r4 script reads the JSON and accepts the fixed wording, the r3 regex `Check runs (\d+) hidden tests` still matches, and no number or delta script quotes the old lines (the frozen fixture copies under `app/tools/fixtures/retold-af` are left unchanged).

Gates after the fix:
- Concepts scripts: `ensembles-L1-3-concepts.py` 248 checks, 0 failing, exit 0; `-r2.py` 1,116, 0 failing, exit 0; `-r3.py` 359, 0 failed, exit 0; `-r4.py` 318, 0 failed, exit 0 (its 8 finding checks now pass).
- Number scripts: `--changed ed0523d` 6 of 6 passed; `--only ensembles` 3 of 3 passed.
- Validator 0 errors (manifest restored). Voice: 0 sentences over 35 words, 0 explanations over three sentences.
- `grade-all --code --file` on l1, l5, l6, l9, l11: 16 Python code widgets, 0 failures, exit 0 each.
- Playthrough of l1, l5, l6, l9 and l11, desktop and `--mobile`: all passed.

## Fix-pass read

Range `ed0523d..7457a3f`, course folder only (8 changed strings in 5 files; no number or concepts script changed in the range). Method: blind to the audit above and to earlier reviews and ledgers; each `how` line set against a listing of its widget's `tests` array and replayed natively (scikit-learn 1.6.1, `OMP_NUM_THREADS=1`) with the model solution; the l9 sentence refitted from the lesson's `make_trades` and boosting loop; the l11 claim run on fitted estimators.

| # | Site | Claim | Verdict | Basis |
|---|---|---|---|---|
| 1 | l1 s7 `widget.how` | 6 hidden tests: five on the 12 loans, one tiny case | correct | `tests` has 6 entries: five call `split_counts(X12, y12, ...)`, one a 3-row list. |
| 2 | l1 s7 `widget.how` | A row exactly at the threshold goes left; answers match exactly | correct | Test 4 (feature 0, threshold 3.2) has the loan with leverage 3.2 and expects it left, `([6, 2], [1, 3])`; the tiny case has value 2 at threshold 2. All six compare `equal`; solution returns all six. |
| 3 | l5 s10 `widget.how` | 4 hidden tests: three on `make_loans`, one with an empty list of $B$ | correct | 4 entries: seeds 5, 1 and 2, 3 and 4; the fourth passes `[]` and expects `[]`. |
| 4 | l5 s10 `widget.how` | Longest test fits 61 trees, about 2 seconds | correct | Test 2 uses $B$ = 1, 10, 50, so 61 trees; the others fit 22 and 31. Native 0.21 s; passes in Pyodide inside the 15,000 ms budget. |
| 5 | l6 s7 `widget.how` | 4 hidden tests: three on `make_loans`, one with an empty list | correct | 4 entries: seeds 6, 9 and 2, 4 and 5; the fourth passes `[]`. |
| 6 | l6 s7 `widget.how` | Longest test grows 150 trees | correct | Solution grows 50 trees per $m$; test 2 has three values of $m$. Native 0.31 s. |
| 7 | l6 s9 `widget.how` | 5 hidden tests: four on `make_loans`, one on a book where no loan defaulted; shares compared with isclose | correct | 5 entries, all `isclose`: three on seed 3, one on seeds 9 and 2, one with `y = [0, 0, 0, 0]` expecting 0.0. |
| 8 | l9 s5 `widget.how` | 5 hidden tests: four on stumps from `fit_stumps`, one on an empty list of trees; lists match exactly | correct | 5 entries, all `equal`: tests 1, 2, 4, 5 build `T = fit_stumps(...)`; test 3 calls `ensemble_predict([], [1, 2])`. Solution returns all five. |
| 9 | l11 s7 `widget.how` | 4 hidden tests: three on `make_daily`, one on a toy series with a perfect signal | correct | 4 entries: seeds 4, 1, 2; the fourth is 8 rows with `y` equal to the one feature. Solution returns 2, 1, 3, True. |
| 10 | l11 s7 `widget.how` | Each fit of 100 small trees takes about a second | correct | Solution fits `n_estimators=100, max_depth=2`. Native 0.23 to 0.37 s per test; all four pass in Pyodide inside the 10,000 ms budget (`grade-all --code`, 0 failures). |
| 11 | l11 `q-imp` option `imp` text | "The impurity importance, where the model stores one" | correct | Conditional wording is needed: the lesson's credit model is `HistGradientBoostingClassifier`, which has no such attribute (row 12). |
| 12 | l11 `q-imp` option `imp` why | Histogram boosting in scikit-learn stores none | correct | Run, scikit-learn 1.6.1: fitted `HistGradientBoostingClassifier` and `HistGradientBoostingRegressor` give `hasattr(m, 'feature_importances_')` False and no attribute containing "importan"; `GradientBoostingClassifier` and `RandomForestClassifier` give True. |
| 13 | l11 `q-imp` option `imp` why | Where a model has one, it is measured on training rows and favours features with many split points, as in lesson 8 | correct | Mean decrease in impurity is summed over the splits made on the fitted (training) rows; bias to many-valued features: Strobl et al. (2007), scikit-learn user guide 1.11.2.5. Pointer holds: l8 teaches both points ("Computed on training data", "favours continuous and high-cardinality columns"). |
| 14 | l9 s6 `explain.text` | A depth-4 tree has up to 16 leaves, against 2 for a stump | correct | $2^4 = 16$ is the cap for a binary tree of depth 4. Refit on `make_trades(7)`: the six depth-4 trees have 14, 10, 10, 11, 7, 8 leaves; six fresh seeds give 13 to 16 in round 1. Every stump has 2. |
| 15 | l9 s6 `explain.text` | A few rounds fit the 40 trades almost exactly | correct | Refit, seed 7, no shrinkage, start at 0: training MSE by round 3.49, 2.07, 0.77, 0.26, 0.22, 0.05, then 0.00 at round 7. The 0.05 matches the screen's prose; 5 stumps give 6.53, also as printed. Noise variance is 9 bp², so the fit is far below noise by round 3. Seeds 1, 2, 3, 11, 20, 99 give 0.002 to 0.26 after 6 rounds. |

Counts: 15 rows; 15 correct, 0 wrong, 0 imprecise, 0 misleading, 0 unverified.

Follow-ups: none.

Gates at this read: voice 0 and 0; `grade-all --code --file` on l11, 4 Python widgets, 0 failures. Scripts for the refit and the attribute run are in the round folder `ensembles-r4-read` (`l9.py`, `l11.py`).
