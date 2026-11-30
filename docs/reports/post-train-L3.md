# post-train level 3: Constitutional AI and AI feedback (report)

Author: content agent, wave 8, branch `ai-w8-post-train`. Brief: `docs/briefs/post-train.md` Level 3. Skill `post-cai` throughout; ids, names and objectives from `course.json`. This is the one home of constitutional methods (F4). Performance report: `docs/reports/post-train-3-perf.md`.

## Files

| File | Screens or items | Quiz | Code widgets (mutants) |
|---|---|---|---|
| `l9-writing-the-rules-down.json` | 10 | 3 | `check` + `revise` + `pass_rate` (4) |
| `l10-feedback-from-a-model.json` | 12 | 3 | `observed_rate` + `corrected_gap` + `estimate_flip_rate` (4) |
| `l11-many-judges.json` | 11 | 3 | `majority_accuracy` + `position_bias` + `debias` (4) |
| `l12-helpful-and-harmless.json` | 10 | 3 | `refusal_rates` + `best_threshold` (4) |
| `review-3.json` | 10 items, `pass` 0.8 | | difficulty 2 to 4, every lesson at least twice |
| `homework-3.json` | 6 items | | `h-pipeline` performance task (4), `frontier` + `pick` (3), order of the two CAI stages with 2 distractors, longform (10-point rubric), numeric, choice |
| `problems-3.json` | 3 problems, 10 parts | | flip rate to observed rate to fitted and corrected gap (d5), a panel as one noisy judge (d4), refusal rates and their cost (d3) |
| `app/content/data/ai/post_ops_l3.py` | module v1.0 | | |

Canvases: `graph` (critique, revise, fine-tune, directed, with the repeat loop), `table` (tap rows that break a principle), `plane` (true and judge-reported preference against the gap, with an $\epsilon$ slider; the refusal frontier with a threshold frame control), `bars` (majority accuracy against the number of judges, independent and shared-error frames).

## Self-check (SESSION PROTOCOL 4)

1. Validator: 0 errors; remaining warnings on these files are advisory (sentences of 20 to 35 words, ladder canvas-kind changes).
2. Voice: `voice-scan.py 35` on the course folder: 0 over 35 words, 0 explanations over three sentences, 0 lesson ids in code spans, 0 doubled words.
3. Numbers: `node tools/run-number-scripts.mjs --python <venv> --only post-train-L3`: passed, 5 s; strict coverage, 0 uncovered (8 literals with reasons).
4. Playthrough with `--local-cdn` and `--why`, desktop and `--mobile`, all seven files: all passed.

Also `grade-all.mjs --file <each> --code --strict-feedback --local-cdn`: 0 failures (6 Python widgets, 23 mutants). `same-course-reuse.mjs --all`: nothing for the course (problem 3 was reworded after a `retold` hit against review item `r-rate`, and problem 1 part 4 after one against `h-correct`). `fresh-check.mjs --file problems-3.json`: 0 hits.

## What the toys show and what they do not

- The lessons say in the first screen that real systems use a language model in each role (answerer, critic, reviser, judge) and that this level replaces each by a function or a seeded simulation with the same statistics.
- Claims about Bai et al. (2022) kept to the paper: a short written constitution; a supervised stage in which the model critiques and revises its own answers against principles drawn at random, over several rounds, and is fine-tuned on the revisions; a reinforcement stage in which a model compares pairs of answers against the principles, those AI labels train a preference model, and RL runs against it (RL from AI feedback); the paper's finding that the result was more harmless and less evasive than its human-feedback baseline is reported as their finding.
- Exact: the planner's noise figures (0.7285 and 0.9869 at $d = 2$, $\epsilon = 0.2$; 0.6848 and 0.7761 at $d = 1$, $\epsilon = 0.1$; inversion recovers $d$), majority votes (0.7, 0.784, 0.8369, 0.9012; even panels with coin ties equal the odd one below), debiasing (exactly 0.5).
- Seeded: pass rates of the three principles on 200 invented answers (0.15 before revision, 1.0 after), 2,000 noisy and clean verdicts (fits 1.07 and 2.14), a gold set of 200 (flip rate 0.235, standard error 0.0300), correlated panels (9 judges sharing a verdict on half the items: 0.80), refusal rates and thresholds on 150 benign and 50 unsafe invented prompts.

## Numbers and sources (two ways each, in the script)

Checks (post_ops_l3 and regular expressions); noise (closed form and a million seeded verdicts); gaps (formula, `scipy.special.logit`, a root finder); majorities (binomial sum, `scipy.stats.binom`, a million seeded votes; correlated panels against the mixture $\rho\,0.7 + (1 - \rho)$ binomial); refusal rates and the best threshold (post_ops_l3 and NumPy); the homework pipeline (post_ops_l3 and a second loop) on every planted set.

## Shared code: `post_ops_l3.py` v1.0 (frozen once merged)


Contract notes from the second read (no change to the frozen file): odd panels only; an even panel's tie goes to B in `label_pipeline` and counts as wrong in `correlated_majority`, so a later course must not import either for an even panel. `make_prompts` rounds its scores to 3 places, which leaves 5 duplicate scores in the lesson's 200 (`best_threshold` uses distinct scores, so nothing changes).
`HEDGES`; `check(answer, principle)` ("hedge", "private", "source", "short"); `revise_once(answer, principle)`; `revise(answer, principles, max_rounds=10) -> (text, rounds)`; `pass_rate(answers, principles)`; `make_answers(n, seed)`; `observed_rate(d, eps)`; `fitted_gap(p)`; `corrected_gap(p_obs, eps)`; `estimate_flip_rate(labels, gold) -> (e, se)`; `noisy_labels(d, eps, n, seed)`; `majority_accuracy(p, k)` (coin-split ties); `correlated_majority(p, k, rho, n, seed)`; `position_bias(judgements)`; `debias(judge, a, b)`; `make_prompts(n_benign, n_unsafe, seed) -> (scores, labels)`; `refusal_rates(scores, labels, t) -> (over-refusal, harmful compliance)`; `best_threshold(scores, labels, cost_ratio)`; `make_verdicts(n, d, k, eps, bias, seed) -> (verdicts, truth)`; `label_pipeline(verdicts, gold) -> (eps_hat, gap)`. Pure Python and NumPy, no other module. `ai-safety` L3 can import it for oversight.

## Data

No data file: every set is generated by a seeded function of `post_ops_l3.py` (the invented answers, verdicts and prompts are labelled invented on screen).

## Brief deviations

- Position bias: the brief's 65% is the judge's rate on equal pairs; the measured screen uses 400 seeded verdicts at that rate, which came out 271 of 400 (0.6775), while the debias screen uses the 0.65 itself.
- `debias(judge, a, b)` takes the two answers as arguments (the brief writes `debias(judge, pair)`).
- l10 has 12 screens (the brief's ladder plus the $\epsilon = 0.5$ edge case as its own screen).

## Proposed course.json change

None.

## Backlog

None: no engine limitation bent a teaching idea in this level.
