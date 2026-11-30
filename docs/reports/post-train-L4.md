# post-train level 4: Evaluation as statistics (report)

Author: content agent, wave 9, branch `ai-w9-post-train` from 3994b15b. Brief: `docs/briefs/post-train.md` Level 4. Skill `post-eval` throughout; ids, names and objectives from `course.json`. This is the one home of benchmark method (F4). Performance report: `docs/reports/post-train-4-perf.md`.

## Files

| File | Screens or items | Quiz | Code widgets (mutants) |
|---|---|---|---|
| `l13-error-bars.json` | 11 | 4 | `accuracy_se` + `clustered_se` + `questions_needed` (6) |
| `l14-comparing-two-models.json` | 12 | 3 | `paired_diff` + `mcnemar` + `unpaired_se` (6) |
| `l15-has-it-seen-the-test.json` | 12 | 3 | `ngrams` + `overlap_share` + `split_by_contamination` (6) |
| `l16-judges-and-many-benchmarks.json` | 12 | 3 | `family_error` + `bonferroni` + `benjamini_hochberg` + `selection_inflation` (6) |
| `review-4.json` | 10 items, `pass` 0.8 | | difficulty 2 to 4, each lesson two or three times |
| `homework-4.json` | 6 items | | `h4-report` performance task (6), `significant_benchmarks` (4), order from results to a paired $z$ with 2 distractors, longform critique (10-point rubric), numeric, choice |
| `problems-4.json` | 3 problems, 12 parts | | a release's paired gain to a Bonferroni decision (d5), a flagged subset to a clean score and its error (d4), a judge's debiased win rate to its error and selection inflation (d3) |
| `app/content/data/ai/post_ops_l4.py` | module v1.0 | | |

Canvases: `number-line` with `intervals` (score bars against $n$ by a control; two score intervals that overlap while the paired test says the models differ; the paired and independent intervals for the gap by a frames control; Wald against Wilson near 100%), `matrix` (the 2 by 2 table of both right, A only, B only, both wrong), `bars` (ten per-benchmark gains with 95% error bars as `exact` dashes; their $z$ scores with a 1.96 and a Bonferroni 2.81 line), `array` (a 5-word window stepped along a 12-word question, found windows coloured), `table`.

## Self-check (SESSION PROTOCOL 4)

1. Validator: 0 errors; remaining warnings on these files are advisory (sentences of 20 to 35 words, ladder canvas-kind changes).
2. Voice: `voice-scan.py 35` on the course folder: 0 over 35 words, 0 explanations over three sentences, 0 lesson ids in code spans, 0 doubled words.
3. Numbers: `node tools/run-number-scripts.mjs --python <venv> --only post-train-L4`: passed; strict coverage, 0 uncovered, 7 literals with reasons; 516 checks.
4. Playthrough with `--local-cdn` and `--why`, desktop and `--mobile`: all seven files passed.

Also `grade-all.mjs --file <each> --code --strict-feedback --local-cdn`: 0 failures (6 Python widgets, 44 mutants after the fix pass, each first failing its named test, every `byKey` test line reached). `same-course-reuse.mjs --all`: no error line for the course. `fresh-check.mjs --file problems-4.json`: 0 hits. `perf-reports.mjs`: no gap for post-train.

## What is real and what is invented

- Every benchmark, model, score and question set is invented or seeded and says so where it could be mistaken for a real one ("Bench A, Bench B and Bench C (invented benchmarks)"; the names were MathBench, CodeBench and LawBench until the fix pass, which collided with real benchmarks). No real benchmark or paper is quoted beyond the brief; the canary screen describes the practice without naming any benchmark. Miller 2024 is the brief's optional reference and is not cited on screen.
- Seeded data, all from `post_ops_l4.py` with Python's `random` (the same in CPython and Pyodide), shipped to the widgets as literals in the `prelude`, so no learner case imports a module or NumPy: 500 passage questions (`make_clustered(50, 10, 0.8, 0.3, seed 32)`, score 0.802, naive SE 0.0178, clustered 0.0340, ratio 1.91 against the design effect's 1.92); a pair of models on 1,000 shared questions (`make_paired(1000, 0.80, 0.78, 0.8, seed 0)`, paired SE 0.00927 against 0.01858, ratio 0.50); ten benchmarks (`make_paired` seeds 120 to 129, real gains planted on 3 and 7, a false win at $z = 2.31$ on 2); the homework's 60 and 32 template questions.

## Numbers and sources (two routes each, in the script)

- The planner's figures, all reproduced: SE 0.01789 at $p = 0.8$, $n = 500$ (half-width 0.0351), 0.00894 at 2,000, 0.01581 at $p = 0.5$, $n = 1{,}000$; design effect 3.7 and factor 1.92; paired gap 0.02 with SE 0.00998 ($z = 2.00$) against 0.01754 ($z = 1.14$); McNemar 4.0, $p = 0.0455$; exact binomial 0.0569; $1 - 0.95^{20} = 0.6415$; Bonferroni 0.0025, $|z| > 3.02$; overlaps 0.7, 0.625 and 0.4. Trap: SE 0.0164 at 0.841 on 500.
- Routes: post_ops_l4 against NumPy (standard errors, `np.bincount` cluster sums), statsmodels (CR1 cluster SE rescaled to CR0, Wilson interval, McNemar, `multipletests` for Bonferroni and Benjamini-Hochberg), SciPy (`norm.ppf`, `binomtest`, `ttest_rel`, `binom.pmf`) and a substring search for n-gram overlap. Every wrong value is recomputed from its named slip. Every hidden test's expected value is reproduced by the model solution and by the module, and the module's `eval_report` passes the homework's tests.
- Other figures: power 6,280 questions per model for a 0.02 gain at 0.8 (one-sided slip 4,947, single-score slip 3,140); Wald upper end 1.0018 and Wilson 0.9568 to 0.9949 for 197 of 200; hit rate 140 of 250 at $z = 1.90$; transfer $z = 2.25$ paired against 0.82; run-to-run SE 0.0021 from five runs; $0.99^{50} = 0.6050$; selection inflation $0.0158\sqrt{2\ln 20} = 0.0387$; best of 200 noise Sharpes over 4 years 1.63.

## Downstream

- `llm-apps` L2 (l5 and review-2) assumes word n-grams counted by position, $L - n + 1$ of them, with the share of those found (a 16-word story repeating its first 12 words: 8 of 12 five-grams). `overlap_share` is exactly that, after lower-casing and keeping runs of letters and digits (`words`). No difference to record.
- `ai-safety` L2 and `ai-papers` L3 can import `post_ops_l4` (signatures below); `eval_report` gives the whole report in one call.

## Brief deviations

- `questions_needed(p, delta, power, alpha)` is the per-model count for two independently scored models near $p$ (variance $2p(1-p)/n$, two-sided), as the lesson states; the brief does not fix the variance.
- `clustered_se` is the cluster-robust error without a small-sample factor (CR0), which equals the naive error when every question is its own cluster; the screen and `how` say so.
- `split_by_contamination(items, train_text, n, threshold)` takes `(text, 0/1 result)` pairs and returns `(clean score, contaminated score)`, `nan` for an empty subset; "contaminated" is a share at least the threshold.
- The explore screen of l16 shows $z$ bars with a patchable threshold line, because `bars` `exact` cannot be switched by a frame (backlog); the per-benchmark error bars as `exact` dashes are on the hook screen.
- SciPy is optional everywhere: every solution is pure Python (`statistics.NormalDist`, `math.erfc`). l14's `how` names `scipy.stats.chi2.sf` and its load time, measured under Node with the local wheels: about 3 s to load SciPy and 3 s to import `scipy.stats`.

## Proposed course.json change

None.

## Backlog

4 bullets in `docs/BACKLOG-INBOX.md` under "Raised later (post-train level 4)": `matrix` column labels that run together, `number-line` point labels under interval rows, `bars` `exact` not patchable, and the data README line for `post_ops_l4.py`.

## Shared code: `post_ops_l4.py` v1.0 (frozen once merged)

Pure Python (`math`, `random`, `re`, `statistics`). Results are lists of 0 and 1.

- `accuracy(results)`; `accuracy_se(results)` = $\sqrt{p(1-p)/n}$; `wilson(k, n, z=1.959964) -> (low, high)`; `design_effect(m, rho)` = $1 + (m-1)\rho$
- `clustered_se(results, cluster_ids)` = $\sqrt{\sum_g (\sum_{i \in g} (y_i - \hat p))^2}/n$ (CR0)
- `questions_needed(p, delta, power=0.8, alpha=0.05)` = ceil$(2p(1-p)(z_{1-\alpha/2} + z_{\text{power}})^2/\delta^2)$
- `paired_diff(a, b) -> (d, se, z)` (sd with $n - 1$; $z = 0$ when se is 0); `unpaired_se(a, b)`; `mcnemar(a, b) -> (statistic, p)` ($(0, 1)$ with no discordant question); `mcnemar_exact(a, b)` (two-sided binomial)
- `words(text)`; `ngrams(tokens, n)`; `overlap_share(test_item, train_ngrams, n)` (0.0 below $n$ words); `split_by_contamination(items, train_text, n, threshold) -> (clean, contaminated)`
- `family_error(alpha, m)`; `bonferroni(pvalues, alpha)`; `benjamini_hochberg(pvalues, q)` (booleans in input order); `selection_inflation(n_checkpoints, se)` = se $\sqrt{2\ln N}$ (a ceiling on the expected best of $N$ equal scores, not the expected best: that is 1.63, 1.87, 2.25 and 2.75 standard errors for $N$ = 12, 20, 50 and 200)
- `eval_report(a, b, clusters, train_text, items, n=5, threshold=0.5) -> dict` (score_a, se_a, score_b, se_b, diff, se_diff, p_mcnemar, diff_clean)
- Generators: `make_clustered(n_passages, per, p, rho, seed) -> (results, cluster_ids)`; `make_paired(n, p_a, p_b, shared, seed) -> (a, b)`; `from_table(n11, n10, n01, n00) -> (a, b)`

### Contract notes for callers (second read, fix pass; the module is unchanged)

- `paired_diff` returns $z = 0$ whenever every difference is equal, including all +1 or all -1 (`paired_diff([1, 1, 1], [0, 0, 0])` gives `(1.0, 0.0, 0.0)`): check the mean difference before reading $z$.
- `clustered_se` is CR0 and understates with few clusters (8 passages: CR1 is $\sqrt{8/7} = 1.069$ times larger). `paired_diff` and `eval_report` raise at $n = 1$. `selection_inflation` is the upper-end rule of thumb, not the expected best of $N$.
