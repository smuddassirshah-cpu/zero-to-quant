# Concept audit, round 2 (blind): Statistical Learning, Level 4

Blind commit: `4e11d30`. Auditor branch: `audit-s15-stat-learning-4-r2`. Stage 2 course (`app/content/curriculum.json`), so the full ledger applies.
Nothing of this course's earlier reviews, audits, ledgers or author reports was opened before the ledger and the findings below were committed.

## Files read

All of Level 4, every line: `l15-widest-street.json`, `l16-groups-nobody-labelled.json`, `l17-a-small-network.json`, `l18-bending-the-line.json`, `l19-which-learner.json`, `review-4.json`, `homework-4.json`, `problems-4.json`, and the fluency files of l15, l16, l17 and l18 (l19 has none). Canvas captions, table cells, drawn segments and control frames were read as content.

## Sources

- James, Witten, Hastie, Tibshirani, Taylor, *An Introduction to Statistical Learning with Applications in Python* (ISLP): ch. 2.2 (training and test error, bias and variance), ch. 5.1 (validation), ch. 7.4, 7.5, 7.7 (regression splines, smoothing splines, additive models), ch. 9.1 to 9.3 (maximal margin classifier, support vector classifier, kernels), ch. 10.1 and 10.7 (single layer networks, gradient descent and backpropagation), ch. 12.4.1 and 12.4.2 (k-means, hierarchical clustering).
- Hastie, Tibshirani, Friedman, *The Elements of Statistical Learning* (ESL): 2.5 (curse of dimension), 5.2 (splines), 7.2 and 7.10 (model selection), 12.2 and 12.3 (support vector machines), 14.3.6 (k-means).
- Goodfellow, Bengio, Courville, *Deep Learning*: 6.1 (XOR), 6.5 (backpropagation).
- Casella and Berger, *Statistical Inference*, 10.3 (the score statistic for a proportion, used for every hit-rate $t$).
- scikit-learn 1.6.1 reference for `SVC`, `KMeans`, `MLPClassifier`, `SplineTransformer`; SciPy `cluster.hierarchy.linkage`.
- Almgren, Thum, Hauptmann, Li (2005) for the square-root impact law of l18.

## Ledger and script

- Ledger: `docs/reports/audit-stat-learning-4-r2-ledger.md`, 1652 rows: correct 1647, imprecise 3, misleading 2, wrong 0, unverified 0. The five rows that are not `correct` are the four findings (Finding 3 has two sites).
- Script: `docs/reports/stat-learning-L4-concepts-r2.py`. It reads the JSON for every check: 918 checks with `--pyodide`, 4 failing, each of them a finding below (exit 1 until they are fixed; the other 914 pass), and 7 notes. The earlier round's script `stat-learning-L4-concepts.py` was run once, unread: 600 checks, 0 failed, exit 0.
- Monte Carlo, fixed seeds, on fresh seed pairs as well as the lesson's: the $C$ table (25 fresh samples), the $\gamma$ tie rule (25 pairs), the unscaled column (20), raw against scaled k-means (40), the 465-parameter network on noise (12), nested knots (200 cases), the additive model with an interaction (25 pairs), and the five rows of the l19 table (15 to 40 pairs each).
- Code widgets (14): each solution run natively and by `grade-all --code` in Pyodide 0.27.7. Eleven wrong programs were replayed in the page grader (`tools/code-runner.mjs`, Pyodide), one or more for every `byKey.test-N` line; the three authored mutants first fail the test they claim. Every network figure the lessons print (29 values) was recomputed in Pyodide and matches exactly.

## Verdict

No `wrong` claim was found in Level 4, and none in the round 1 fix. Four minor findings, none of which changes a graded answer.

| severity | serious | minor |
|---|---:|---:|
| wrong | 0 | 0 |
| imprecise | 0 | 2 |
| misleading | 0 | 2 |

New `wrong` for the convergence rule: 0 (fix-pass read included).

## What was checked

- **Every graded number and slip.** Each key was derived again and each `wrong[]` value recomputed from the mistake its line names (margins, distances, decision values, k-means rounds and inertias, linkage heights, forward passes, parameter counts, chain-rule slopes by finite difference, gradient steps, spline values and slopes, basis counts, hit-rate $t$ statistics, the row count for $t \ge 3$). All agree. The 13 fluency families were drawn 150 times each against an independent calculation.
- **Every printed fit.** All tables, bars and inline scores of l15 to l19 were refitted from the makers in the preludes: SVC rows, the six $\gamma$ bars, 44 and 298 support vectors, the circle $x_1^2 + x_2^2 \approx 1.99$, raw and scaled k-means (842.33, 842.15, 75%, 73%, 14.16), the noise inertias, the spline bars and validation scores (0.9495 against 0.9494), 85.13 and 216.23 at size 55, the ridge fit 0.8868, the additive table, the saving curve's crossing at 3.02, and the 25 cells of the l19 table.
- **Fresh seeds.** Each keyed claim about a learner's effect on a data panel holds on fresh seeds: small $C$ gives the widest street with the most support vectors on 25 of 25 samples; scaling restores the planted groups (raw purity 0.62 to 0.77, scaled 0.98 to 1.00 over 40 seeds); an unscaled column costs the RBF machine more than 0.05 of accuracy on 20 of 20 samples; more knots lower the additive model's test $R^2$ under an interaction on average (0.27, 0.24, 0.18) and the product column repairs it (0.96); nearest neighbours averages 0.86 and is last or tied last on 39 of 40 wide pairs; logistic and additive models sit at a coin on the quadrants.
- **Conventions.** scikit-learn's cost $C$ against ISLP's budget $C$ is stated where it first matters (l15 s4). The hit-rate $t$ uses the base rate in the standard error throughout, and the slip `own-rate` is offered where it matters. `SplineTransformer`'s `n_knots` counts the boundary knots, stated in l18 s3.
- **Code behaviour.** `byKey.error` is reached only by a load failure (a syntax error and a failing top-level line both key `error`; an exception inside the function keys `test-1`), so the 14 load-only lines are accurate. `max_iter` left out passes all seven tests of l17 s8, as its `how` text says the bands cannot check everything.
- **Runtime differences.** l17 s9 says scores moved by up to four rows in 300 between runtimes: against this venv its three rows differ by 3, 4 and 0 rows. The l19 noise cell of the network differs by 8 rows (0.5367 in Pyodide, 0.5633 natively); l19 states no size, so this is noted, not a finding.
- **One reading stated plainly.** l17 `screens[8].feedback.byKey.test-6` ("Pass `random_state=seed`") is ruled `correct`: the seed argument left unused (`random_state=0`) first fails test 6 in the page grader. The other form of that mistake, `random_state` left out altogether, is not repeatable and fails test 2 or 3 first in 30 of 30 simulated runs of the script (59 of 60 in a second run); it is shown the generic line, which is Finding 2. A stricter reading would call the test-6 line `wrong` under the session 14 ruling; the orchestrator may prefer that count.

## Fix-pass read (round 1 fix)

Range `8ea982c^..a1f72b7`, content strings of the course folder only. Every new or changed sentence is also a ledger row.

| site | claim | verdict | basis |
|---|---|---|---|
| 14 code widgets, `feedback.byKey.error` (l15 s3, s6, s8; l16 s4, s8; l17 s4, s7, s8; l18 s4, s7; l19 s7, s8; homework items 6, 7) | "Your code did not load, so no test ran ... a line outside the function that fails" | correct | Page grader in Pyodide: a syntax error and a failing top-level import key `error`; an exception inside the function keys `test-1`. |
| 13 `feedback.generic` lines, each given the hint its old error line held | for example "`lstsq` returns four things; take the first", "`linkage` needs `squareform(D)`", "An empty group's mean is `nan`" | correct | NumPy and SciPy behaviour checked; each hint fits a program that fails a test. |
| l15 `screens[8].prose` | "as we chose $\lambda$ for ridge" | correct | l7 chooses $\lambda$ on a validation block ("Choose $\lambda$ on a validation block, then score once"). |
| l15 `screens[8]` test 6, mutant, `byKey.test-6`, `how` | a fixed 100-row split ignores `n_val`; expected `[0.1, 0.9667]` | correct | Refitted at $C = 0.1$ with 30 validation rows; the mutant first fails test 6 natively and in Pyodide. |
| l16 `screens[4]` test 11, mutant, `byKey.test-11`, `how` | inertia must use the labels given; 2968 | correct | $576 + 484 + 400 + 324 + 400 + 784 = 2968$; the mutant first fails test 11. |
| l16 `screens[9].feedback.byKey.x1` | "the mean, 34 for 30, 32, 40, whose median is 32" | correct | Arithmetic; the median minimises the sum of absolute distances. |
| l17 `screens[7]` test 6, mutant, `byKey.test-6`, `how` | $x = -2$, $w_1 = -0.5$ gives a live unit; `[-0.9, 2.1, 0.3042]` | correct | Recomputed by hand and in the script; the mutant first fails test 6. |
| l17 `screens[8].prose` | bars are "at seed 0, as this app's Python computes it" | correct | Pyodide: 0.6567, 0.6467, 0.82, 0.97, 0.97. |
| l17 `screens[8].feedback.correct` | over seeds 0 to 19: two units 0.51 to 0.84, three 0.77 to 0.97, eight 0.95 to 0.97 | correct | Pyodide: 0.5067 to 0.8367, 0.7667 to 0.9733, 0.9533 to 0.9733. |
| l17 `screens[8].explain.text` | three units: seed 0 stops at 0.82, seed 1 reaches 0.97; eight units 0.97, 0.9667, 0.96 | correct | Pyodide, exact. |
| l18 `screens[5].widget.options[0].text` and `options[1].why` | training $R^2$ "rises at each bar"; "across these bars, while test fit falls after 3 knots" | correct | Bars refitted: training 0.9575 to 0.9652 rising, test peaks at 3 knots. |
| l18 `summary.ideas[1]` | "Adding knots to those already there never lowers training $R^2$" | correct | Nested column spaces; 0 of 200 random nested cases lower it. (`n_knots` 3 to 6 are not nested, and training $R^2$ falls somewhere in 24 of 60 samples, so the restriction is needed.) |
| l19 `screens[6].question` | "Without a scaler in front, does each learner's fit change ..." | correct | Refitted with one feature times 1000: four fits change, the spline basis does not (difference under $10^{-12}$). |
| l19 `screens[7].feedback.byKey.test-6` | "you did not build exactly one model per cell" | correct | One model reused across problems and two builds per cell both first fail test 6 in Pyodide. |
| l19 `summary.ideas[1]` | "hurt nearest neighbours most, on average over samples" | correct | 40 fresh wide pairs: k-NN mean 0.86, the others 0.91 to 0.93. |

No `wrong`, `imprecise` or `misleading` row in the fix.

## Findings

1. `l19-which-learner.json` | `screens[6].canvas.params.rows[3][1]` | misleading, minor | The table's "must tune" column gives the network "width, penalty, seed". A seed is not a setting to tune: choosing the seed that validates best selects on noise. | l17 `quiz[2]` teaches the opposite ("Reporting only the best of three picks on the test rows. Report the range"), and l17 s8 shows three units scoring 0.77 to 0.97 across seeds. ISLP 10.7 treats the starting weights as random. | Replace the cell with: `width, penalty (run several seeds)`. Basis: the two tuned settings stay, and the seed becomes something to repeat, as l17 says.

2. `l17-a-small-network.json` | `screens[8].feedback.generic` | misleading, minor | The line reads "Some tests failed. Width 8 should score between 0.93 and 0.99 on the test rows." A program that leaves `random_state` out is the likeliest slip on this screen. It is not repeatable, fails test 2 or 3 first, and is shown this line, though its width 8 score is in the band. | The script simulates 30 runs of the seven tests with `random_state` omitted: first failure at test 2 in 22 and test 3 in 8. A second run of 60 gave test 2 in 45, test 3 in 14 and test 6 in 1. One run in the page grader failed test 3. The `test-6` line that names the seed is reached only by a fixed seed of 0. | Replace with: `Some tests failed. With seed 0, two units should score under 0.75 and eight between 0.93 and 0.99. If your scores change from run to run, pass \`random_state=seed\`.` Basis: tests 2 and 4 as written; an unseeded `MLPClassifier` draws new starting weights each run.

3. `l19-which-learner.json` | `screens[1].explain.text` (and `quiz[0].prose`) | imprecise, minor | "Two more seed pairs give the flexible learners 0.96 to 0.98" names no seeds, and reads as the range to expect. Wider sampling gives a wider range. | The two pairs are `make_rings(300, 9)` with `(300, 10)` and `(300, 11)` with `(300, 12)`: they reproduce the quiz's eight scores exactly in Pyodide. Over 30 fresh pairs (seeds 500 to 529, tested on 1500 to 1529) the four flexible learners score 0.9433 to 0.9933. Session 14 ruling: a reliability claim names its seeds or states the fresh-seed range. | In `screens[1].explain.text` replace the last sentence with: `Seed pairs 9, 10 and 11, 12 give the flexible learners 0.96 to 0.98; over 30 fresh pairs they run 0.94 to 0.99.` In `quiz[0].prose` replace the first sentence with: `You re-run the rings row on two more pairs of seeds: 9 with 10, then 11 with 12.`

4. `l16-groups-nobody-labelled.json` | `quiz[0].widget.options[0].text` | imprecise, minor | The keyed option says "There is none: inertia falls smoothly, as it does for any data when $k$ grows". Read literally it says inertia falls smoothly for any data, which the lesson's own shares contradict. | The scaled shares fall 120, 62.39, 14.16, 11.24: drops of 57.6, 48.2 and 2.9, an elbow at 3 (l16 s8 and this quiz's own explain). What holds for any data is only that the best inertia falls (ISLP 12.4.1). | Replace the option text with: `There is none: each drop is a little smaller than the last, with no sharp bend`. Basis: the drops 198, 125, 62, 37, 30 and 20 that the explain already lists.

## Overlap with earlier reads

Read after commit `49b06f3`: `docs/reviews/audit-stat-learning-4.md` (round 1: 10 findings, 3 of them `wrong`, with its fix pass), `docs/reviews/review-stat-learning-4.md` (34 findings with its fix pass) and `docs/reviews/review-delta-stat-learning-4.md` (13 findings with its fix pass). The reuse, holes and delta reviews that touch `problems-4` or the fluency files (`review-holes-1.6-2.1.md`, `review-delta-ae-1.md`, `review-delta-af-1.md`, `review-pass8-hits.md`, `review-reuse-af-hits.md`) were searched for the four sites below and name none of them.

| found by | count |
|---|---:|
| this audit only | 4 |
| earlier reads only | 57 |
| both | 0 |

- All 57 earlier findings were fixed or ruled before the blind commit, and this read found none of them still standing. The ten of round 1 are covered row by row in the fix-pass read above.
- All four findings here are new: no earlier read named the same defect at the same site. None is a `wrong`, so the new `wrong` count of this round is 0.
- Finding 4 shares a site with the first review's finding 8 (l16 `quiz[0]` option a), which was a different defect: "always falls" said of one run where only the best inertia must fall. Its fix did not touch the word "smoothly".
- Finding 3 shares a site with the first review's finding 28 (l19 `screens[1].explain`), again a different defect ("The additive model wins here" by one row).
- Finding 2 is near, but not the same as, the first review's finding 18 and the delta review's finding 8, which dealt with the hidden tests of l17 `screens[8]` and their missing lines. Neither replayed the program that omits `random_state`, and neither questioned the generic line.
- Finding 1 (the seed in the "must tune" column) was in the content at all three earlier reads and was passed.

## Gates

- Validator (`node tools/validate.mjs`): 0 errors, 6,501 warnings; exit 0. `content/manifest.json` unchanged.
- Number scripts (`run-number-scripts.mjs --only stat-learning`): 8 of 514 scripts, 8 passed, 0 new failures; exit 0.
- This round's concepts script `docs/reports/stat-learning-L4-concepts-r2.py --pyodide <pkgs>`: 918 checks, 4 failed, 7 notes; exit 1. The four failures are findings 1 to 4; every Pyodide check (11 wrong programs, 29 network figures) passes.
- Round 1 concepts script `docs/reports/stat-learning-L4-concepts.py`, run once and unread: 600 checks, 0 failed, 4 notes; exit 0. The L1 to L3 scripts cover no level 4 file and were not run.
- `grade-all.mjs --code --file` on l15 to l19, review-4, homework-4, problems-4 and the four fluency files, one run: 254 widgets and 14 Python code widgets, 0 failures; exit 0.
- No content was edited, so no voice scan or playthrough was due.
- Inbox: 1 bullet appended blind to `docs/BACKLOG-INBOX.md` under "Raised later (audit stat-learning 4 r2)".

## Fix pass

Fixer branch `fix-s15-stat-learning-4-r2`, base `7b0b941`, first fix commit `7e27a79`. Content strings changed in `l16`, `l17` and `l19` only.

1. fixed. l19 `screens[6].canvas.params.rows[3][1]` now reads "width, penalty (run several seeds)", the auditor's text. Basis: l17 `quiz[2]` ("Report the range") and l17 s8, where three units score 0.7667 to 0.9733 over seeds 0 to 19 in Pyodide; picking the seed that validates best selects on noise (ISLP 5.1, 10.7). Auditor's severity true as stated.
2. fixed differently. Per the orchestrator ruling, the test-6 line and the generic line stay, and tests 2 and 3 get `byKey` lines: "With seed 0, one and two units should both score under 0.75." and "With seed 0, three units should score within 0.03 of 0.82.", each followed by "If you left out `random_state`, each run starts from new weights: pass `random_state=seed`." Basis: the solution with `random_state` left out, replayed 30 times in the page grader (`tools/code-runner.mjs`, Pyodide 0.27.7), first failed test 2 in 27 runs and test 3 in 3, so none now sees the generic line. scikit-learn's `random_state=None` draws the starting weights from NumPy's global generator, so each fit differs. Two `mutants` pin that program with `np.random.seed(0)` (first fails test 2) and `np.random.seed(2)` (first fails test 3); each gave the same key on two replays and in `grade-all --code`. The first sentence of each line restates its test (test 2: both scores under 0.75 at seed 0; test 3: `isclose` to 0.82 with `abs` 0.03), so it is true for any program shown it.
3. fixed differently (wording only). l19 `screens[1].explain.text` ends "Two more seed pairs, 9 with 10 and 11 with 12, give the flexible learners 0.96 to 0.98; 30 fresh pairs give 0.94 to 0.99." (one sentence, so the explanation stays at three). `quiz[0].prose` begins "You re-run the rings row twice more: train on 9 and test on 10, then 11 and 12." Basis: in Pyodide, seeds 9 and 10 give 0.98, 0.98, 0.9733, 0.9833 and seeds 11 and 12 give 0.9633, 0.9667, 0.9567, 0.9567 (k-NN, SVM, network, additive), the quiz's eight scores exactly; seeds 500 to 529 tested on 1500 to 1529 give 0.9433 to 0.9933 over the four flexible learners in Pyodide and natively, which is 0.94 to 0.99.
4. fixed. l16 `quiz[0].widget.options[0].text` now reads "There is none: each drop is a little smaller than the last, with no sharp bend", the auditor's text. Basis: the explain's drops 198, 125, 62, 37, 30 and 20 each shrink (script check on the bars), while the scaled shares drop 57.6, 48.2 and 2.9, so "falls smoothly ... for any data" was false as stated. The key stays option a.

Counts: fixed 2, fixed differently 2, disputed 0.

- Keys and slips changed: none.
- Hidden tests added: none. Mutants added: 2 (l17 `screens[8]`, tests 2 and 3).
- Scripts: `docs/reports/stat-learning-L4-concepts.py` (round 1) reads the new quiz prose and replays the two mutants; `docs/reports/stat-learning-L4-concepts-r2.py` now reads the new lines (Finding 1 reads the tuned settings before the bracket; Finding 2 reads `byKey.test-2` and `test-3`; Finding 3 checks the named pairs and the printed fresh range against the refit; the quiz prose names its pairs) and replays the widget's authored mutants in Pyodide, so every `byKey.test-N` line is reached.

### Gates

- Validator: 0 errors, 6,503 warnings (6,503 at the base in this tree; one `O2-long-sentence` count moved within l19 `quiz[0].prose` and was then cut to 18 words).
- Voice scan: 0 over 35 words, 0 explanations over three sentences.
- `stat-learning-L4-concepts-r2.py --pyodide <pkgs>`: 927 checks, 0 failed, 7 notes; exit 0.
- `stat-learning-L4-concepts.py` (round 1): 606 checks, 0 failed, 5 notes; exit 0. Its first run on the fixed content failed 4 checks, all from reading the old text: the quiz prose's seed numbers were taken as scores, and the new test-2 and test-3 lines had no mutant. The script now keeps only the decimals of `quiz[0].prose` and adds the widget's two authored mutants (natively they also first fail tests 2 and 3). Its new note: the solver left at its default (`adam`) also first fails test 3 natively and sees the test-3 line, whose first sentence restates the test and whose second is conditional, so it is true for that program too.
- `stat-learning-L1-3-concepts.py`: 1322 checks, 0 failed. `stat-learning-L1-3-concepts-r2.py`: 317 checks, 0 failed.
- `run-number-scripts --changed 7b0b941`: 14 scripts, 14 passed, 0 new failures.
- `grade-all --code --file` on l16, l17 and l19: 0 failures (l17's two new mutants first fail tests 2 and 3).
- Playthrough of l16, l17 and l19, desktop and `--mobile`: all passed.

## Fix-pass read

Range `7e27a79^..9a2d59a`, course folder plus the changed lines of the two concepts scripts; read blind (nothing above this heading opened before the table was written). Method: every network figure refitted in the app's Pyodide 0.27.7 (scikit-learn 1.6.1, NumPy 2.0.2) by my own runner; the l17 lines replayed against the seven hidden tests with 13 deterministic wrong programs and with 550 unseeded runs; `grade-all --code --file` on l17 (0 failures); both concepts scripts rerun (r2 with `--pyodide`: 927 checks, 0 failed; round 1: 606 checks, 0 failed); validator 0 errors; voice 0 and 0.

| # | Site | Claim | Verdict | Basis |
|---|---|---|---|---|
| 1 | l16 `quiz[0].widget.options[0].text` | No elbow: each drop is a little smaller than the last, with no sharp bend | correct | Printed bars give drops 197.6, 124.6, 61.6, 37.2, 30.1, 20.0: strictly falling, successive ratios 0.63, 0.49, 0.60, 0.81, 0.66. The stocks' drops (120, 62.39, 14.16, 11.24) have ratio 0.23 at the bend. The removed clause ("as it does for any data") was the false part. |
| 2 | l17 `screens[8].widget.mutants[0]` (source, `test: 2`, symptom) | `random_state` omitted with `np.random.seed(0)` first fails test 2; each fit draws new weights | correct | `grade-all --code --file`: 0 failures in Pyodide (mutant first fails 2). scikit-learn `check_random_state(None)` uses the global NumPy stream, so the seed line pins the draw. |
| 3 | l17 `screens[8].widget.mutants[1]` (source, `test: 3`, symptom) | The same program under `np.random.seed(2)` first fails test 3 | correct | Same run: first fails 3, passes 1 and 2. |
| 4 | l17 `screens[8].feedback.byKey.test-2` | Seed 0: one and two units both under 0.75; if `random_state` is left out each run starts from new weights | correct | Pyodide solution: 0.6567 and 0.6467. Omitted `random_state`, 400 unseeded Pyodide runs (lbfgs): first failing test 2 in 296, 3 in 88, 6 in 5, 7 in 8, none in 3. With default `adam` and no seed, 150 runs: 2 in 49, 3 in 78, 4 in 3, 5 in 9, 6 in 11. First sentence is true of every program; the second is conditional and true. Seeded programs that reach it (width ignored, `activation="tanh"`) are told nothing false. |
| 5 | l17 `screens[8].feedback.byKey.test-3` | Seed 0: three units within 0.03 of 0.82; same conditional | correct | Pyodide solution: 0.82. True as a conditional. Note: six seeded wrong programs reach this line with `random_state=seed` passed, so the line names no cause for them: default `adam` (0.7767), `adam` with default `max_iter` (0.6767), `sgd` (0.68), a scaler in front (0.9667), logistic activation (0.9667), all defaults (0.6733). See follow-up 3. |
| 6 | l19 `screens[1].explain.text` | Seed pairs 9 with 10 and 11 with 12 give the flexible learners 0.96 to 0.98 | correct | Pyodide: (9, 10) 0.98, 0.98, 0.9733, 0.9833; (11, 12) 0.9633, 0.9667, 0.9567, 0.9567. Range 0.9567 to 0.9833. |
| 7 | l19 `screens[1].explain.text` | 30 fresh pairs give 0.94 to 0.99 | imprecise | True of the script's unnamed 30 pairs (500 to 529 against 1500 to 1529: 0.9433 to 0.9933 in Pyodide). My fresh sets: 30 pairs (3001, 3002), (3003, 3004), ... give 0.9400 to 0.9900; 30 pairs (8100 to 8129 against 9100 to 9129) give 0.9433 to 1.0000; 200 pairs (20000 to 20199 against s + 7) give 0.9333 to 0.9967. Three of 260 pairs leave the printed band. Follow-up 1. |
| 8 | l19 `screens[6].canvas.params.rows[3][1]` | Network: tune width and penalty; run several seeds | correct | The seed is not a setting to select on; the spread over seeds is reported (l17 `screens[8]` correct line: three units 0.77 to 0.97 over seeds 0 to 19). Goodfellow, Bengio and Courville, *Deep Learning*, 11.4. |
| 9 | l19 `quiz[0].prose` | Train on 9, test on 10, then 11 and 12; the eight printed scores | correct | Pyodide refit, order k-NN, SVM, network, additive: exact to four places, both network cells included. "On 9" means seed 9; the lesson's explain names the pairs. |
| 10 | `stat-learning-L4-concepts-r2.py` l17 lines | Authored mutants replayed; an omitted `random_state` meets a line naming the seed at tests 2 and 3 | correct | Runs, exit 0. The check reads tests 2 and 3 only and uses 30 runs; my 400 runs reach tests 6 and 7 in 13 and pass all seven in 3 (follow-ups 2 and 4). |
| 11 | `stat-learning-L4-concepts-r2.py` l19 lines | Pairs named, fresh range printed as the fitted range, seed out of the tuned list, quiz names its pairs | correct | Runs, exit 0; the fresh-range check is tied to seeds 500 to 529 only. |
| 12 | `stat-learning-L4-concepts.py` changed lines | Seed numbers filtered from the quiz prose; widget mutants registered | correct | All eight scores are below 1 and the seeds are not, so the filter is exact. 606 checks, 0 failed. |

Rows 12: correct 11, imprecise 1, wrong 0, misleading 0, unverified 0.

### Follow-ups

1. l19-which-learner.json | `screens[1].explain.text` | imprecise, minor | The fresh range is the range of one unnamed set of 30 pairs; other fresh pairs run a little wider. | Row 7: 260 of my own pairs give 0.9333 to 1.0000 in Pyodide. | Replace the last sentence with: "Two more seed pairs, 9 with 10 and 11 with 12, give the flexible learners 0.96 to 0.98; 30 fresh pairs give 0.94 to 0.99, and 260 more give 0.93 to 1." (31 words; the r2 script's pattern `30 fresh pairs give (0\.\d+) to (0\.\d+)` still matches.) Add the 260-pair check to the script: (s, s + 1) for s = 3001, 3003, ..., 3059; (s, s + 1000) for s = 8100 to 8129; (s, s + 7) for s = 20000 to 20199.
2. l17-a-small-network.json | `screens[8].feedback.byKey.test-7` (unchanged line, outside the diff, raised because the fix pass aimed at this slip) | imprecise, minor | A program that omits `random_state` and does pass `alpha=0.01` first fails test 7 in 8 of 400 Pyodide runs, and is told only "Pass `alpha=0.01`". | Row 4 counts. | "Seed 5 should stay under 0.85 with three units. Pass `alpha=0.01`, and `random_state=seed` if you left it out."
3. l17-a-small-network.json | `screens[8].feedback.byKey.test-3` | optional, no verdict | The default solver with the seed passed scores 0.7767 at three units and meets a line that names only the seed. | Row 5. | "With seed 0, three units should score within 0.03 of 0.82. If you left out `random_state`, each run starts from new weights: pass `random_state=seed`. Otherwise check `solver=\"lbfgs\"`." A mutant for it: the solution with `solver="lbfgs", ` removed (first fails test 3 in Pyodide, deterministic).
4. l17-a-small-network.json | `screens[8].widget.tests` | optional, no verdict (hidden tests may be added under the session 14 ruling) | An omitted `random_state` passes all seven tests in 3 of 400 Pyodide runs. | Candidate test 8: `mlp_width_report([1, 2, 3], 3) == mlp_width_report([1, 2, 3], 3)`, expect `True`. In Pyodide the solution passes ([0.6567, 0.81, 0.7967] twice), the starter still fails test 1 (it would pass test 8 alone, `None == None`), and the unseeded program fails in 300 of 300 runs (lbfgs) and 100 of 100 (adam). It needs a `byKey.test-8` line ("Two calls with one seed should agree. Pass `random_state=seed`.") and `how` changed to 8 hidden tests.

## Orchestrator follow-ups (fix-pass read 1 and 2)

Applied by the orchestrator under the session 14 rule. Follow-up 1 differently: the fresh range now names its seeds ("30 fresh pairs, seeds 500 to 529, give 0.94 to 0.99"), the form of the session 14 ruling, so the r2 script checks it as written; the reader's 260-pair figure is not added. Follow-up 2: l17 `byKey.test-7` as the reader wrote it. Optional items 3 and 4 (a solver clause, a repeatability test 8) are left: they need an Opus pass with a hidden test (KNOWN_ISSUES). Gates: validator 0 errors, voice 0 and 0, `stat-learning-L4-concepts-r2.py --pyodide` 927 checks 0 failed, `grade-all --code` l17 0 failures, playthrough of l17 and l19 green desktop and `--mobile`.
