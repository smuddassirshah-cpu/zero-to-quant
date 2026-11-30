# ai-safety level 2: Capability evaluations and scaling policies (report)

Author: content agent, wave 9, branch `ai-w9-ai-safety` (after L1, a284a8e3). Brief: `docs/briefs/ai-safety.md` Level 2. Skill `as-evals` throughout; ids, names and objectives from `course.json`. Performance report: `docs/reports/ai-safety-2-perf.md`.

## Files

| File | Screens or items | Quiz | Code widgets (mutants) |
|---|---|---|---|
| `l5-measuring-a-capability.json` | 10 | 3 | `pass_at_k` (3) |
| `l6-red-teaming.json` | 11 | 3 | `zero_success_bound` + `wilson` (3) |
| `l7-thresholds-and-policies.json` | 11 | 3 | `below_threshold` with SciPy's Beta quantile (3) |
| `l8-when-evaluations-fail.json` | 12 | 3 | `clean_accuracy` (3) |
| `review-2.json` | 8 items, `pass` 0.8 | | difficulty 2 to 4, every lesson twice |
| `homework-2.json` | 6 items | | `h2-report` performance task (5), `attempts_needed` (3), order with 2 distractors, numeric, choice, longform (10-point rubric) |
| `app/content/data/ai/as_ops_l2.py` | module v1.0 | | |

Canvases: `bars` (pass@k against $k$, unbiased and plug-in grouped, stepped by a `frames` control; true against reported capability for three failures); `distribution` (binomial successes in 300 attacks with a slider on $p$, $P(X = 0)$ shaded); `number-line` (estimate, bound, threshold and margin; a derived bound that moves with a slider on $n$; Wilson against Clopper-Pearson); `grid` (20 attempts); `table`.

## Self-check (SESSION PROTOCOL 4)

1. Validator: 0 errors. Warnings left on these files are advisory (sentences of 20 to 35 words).
2. Voice: `voice-scan.py 35` on the course folder: 0 over 35 words, 0 explanations over three sentences, 0 lesson ids in code spans, 0 doubled words.
3. Numbers: `node tools/run-number-scripts.mjs --python <venv> --only ai-safety-L2`: passed, strict coverage, 0 uncovered, 1 literal ("twice", a description of double counting), 328 checks; two typed-operand claims listed (10 ideas x 30 rewordings = 300; 200 + 800 tasks), both the figures on screen.
4. Playthrough with `--local-cdn`, desktop and `--mobile`: all six files passed (see the report's last line for the replay after the final edits).

Also: `grade-all.mjs --file <each> --code --strict-feedback --local-cdn`: 0 failures (6 Python widgets, 20 mutants, each first failing its named test, every `byKey` test line reached). `same-course-reuse.mjs --all`: no error line for the course. `fresh-check.mjs --file` on all six: 0 hits (one review stem reworded). No `[source-ban]` or `[ai-mutants]` warning.

## Claims about published work, and what is invented

- Chen et al. (2021): the unbiased pass@k estimator and its product form, as the brief gives them. Perez et al. (2022): one language model writing test cases for another, described in one sentence, read only. Greenblatt and colleagues (2024): password-locked models as a test bed for elicitation methods, described by what the study design can answer, with no result claimed beyond that; the screen tells the learner to read the paper for methods and limits.
- Scaling policies (l7 screens[9]): Anthropic's Responsible Scaling Policy and Google DeepMind's Frontier Safety Framework are described by their shared structure only, "as their authors describe them": capability thresholds tied to required safeguards (AI Safety Level standards; Critical Capability Levels and mitigations), evaluations during development, revision over time. No threshold, wording or version is quoted; the learner is told to read the current documents. No comment on either company.
- The 50% policy, the margin, every model, score, task set, audit and desk is invented and labelled so. Tasks are abstract ("a multi-step task", "200 expert-written tasks"); nothing describes how to do anything harmful.
- No benchmark is named. Following the second reader of post-train L4: one-sided and two-sided levels are kept apart everywhere (a one-sided 95% bound uses $z = 1.645$; the upper end of a two-sided 95% interval, 0.025 per tail, is a 97.5% bound, with its own screen in l7 and slips that name it), and no $\sqrt{2 \ln N}$ approximation appears in this level.

## Numbers and sources (two routes each, in the script)

- pass@k (route A `math.comb`; route B Chen's product form; route C a Monte Carlo draw of $k$ of 20 within 0.005): 3 of 20 gives 0.15000, 0.60088, 0.89474 at $k = 1, 5, 10$, 0.2842 at 2, 0.9991 at 17, 1 at 18; plug-in 0.55629, 0.80313 (and 0.2775, 0.9369, 0.9464); $\binom{17}{5} = 6188$, $\binom{20}{5} = 15504$; model B (14, 0, 0, 0 of 20) pass@1 0.175, pass@10 0.25.
- Zero successes (route A $1 - 0.05^{1/n}$; route B SciPy Beta(1, $n$) quantile): 0.00994 (300), 0.00299 (1,000), 0.2589 (10), 0.00498 (600), 0.00399 (750), 0.001995 (1,500), 0.3123 (8); at least one success: 0.99996 and 0.6323 in 1,000 at 0.01 and 0.001 (SciPy binomial tail as route B), 0.632 and 0.6325 in the quiz and review.
- Intervals for 4 of 500 (route A as_ops_l2; route B statsmodels `proportion_confint`): Wilson (0.00312, 0.02039), Clopper-Pearson (0.00218, 0.02036); Wilson for 0 of 300 ends at 0.0126.
- Threshold (route A as_ops_l2; route B NumPy and SciPy): 84 of 200, SE 0.0349, one-sided bound 0.4774, exact 0.4805 (bisection and Beta(85, 116)); margin 0.5774; two-sided upper end 0.4884; 1,000 tasks at 42%: 0.4457; 47%: 0.528; 46%: 0.5180 and 0.4859; VaR 9.187 and 10.187.
- Contamination and elicitation: clean 0.755 and 0.6375 and 0.70 (counts both ways); paired $z$ 7.0 and 4.0 (module and the root of McNemar's statistic).
- Homework: `R1` and `R2` regenerated from their seeds; attempts needed 299, 459, 2,995, 59 by formula and by search; model answer's invented 352 of 1,000 (SE 0.0151, bound 0.377 normal, 0.378 exact).

## Deviations from the brief

- l7 edge: the brief's "48% with 1,000 tasks" does not settle the question (its one-sided bound is 0.506), so the screen uses 46%, whose bound falls from 0.5180 on 200 tasks to 0.4859 on 1,000.
- l8 sandbagging check: planted figures 62 and 118 of the same 200 tasks (58 both, 78 neither), paired $z = 56/8 = 7.0$.
- H2.2 adds the level as an argument (`attempts_needed(rate_bound, level)`), so the rule of three's 95% origin is tested (459 at 99%).

## Shared code: `app/content/data/ai/as_ops_l2.py` v1.0 (pure Python)

`pass_at_k(n, c, k)` (ValueError for k > n); `pass_at_k_product(n, c, k)`; `pass_at_k_naive(n, c, k)`; `mean_pass_at_k(task_results, k)`; `rule_of_three(n)`; `zero_success_bound(n, level=0.95)`; `prob_at_least_one(p, m)`; `attempts_needed(rate_bound, level=0.95)`; `wilson(x, n, level=0.95) -> (lo, hi)`; `cp_upper(x, n, alpha)`, `cp_lower(x, n, alpha)`, `clopper_pearson(x, n, level=0.95)`; `normal_upper(x, n, level=0.95)`; `below_threshold(successes, n, threshold, margin=0.0, level=0.95) -> (exact bound, decision)`; `clean_accuracy(total_correct, n, contaminated_correct, n_contaminated)` (ValueError on impossible counts); `mcnemar_z(b, c)`; `capability_report(results, threshold, margin, level=0.95) -> {pass1, se, pass5, bound, below}`. Not shipped to any widget (learners write these); used by the number script as route A.

## Proposed course.json change

None.

## Playthrough log

Desktop and `--mobile`: l6 and l8 from the first pass; l5, l7, review-2 and homework-2 replayed after the last edits.
