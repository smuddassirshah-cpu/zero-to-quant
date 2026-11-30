# post-train level 2: Reward models, RLHF and DPO (report)

Author: content agent, wave 8, branch `ai-w8-post-train`. Brief: `docs/briefs/post-train.md` Level 2. Skill `post-pref` throughout; ids, names and objectives from `course.json`. Performance report: `docs/reports/post-train-2-perf.md`.

## Files

| File | Screens or items | Quiz | Code widgets (mutants) |
|---|---|---|---|
| `l5-learning-from-comparisons.json` | 11 | 3 | `bt_prob` + `elo_to_bt` + `fit_bt` (4) |
| `l6-a-reward-model.json` | 11 | 3 | `pair_features` + `fit_reward` + `reward_accuracy` (4) |
| `l7-reward-on-a-leash.json` | 11 | 3 | `optimal_policy` + `kl` + `rlhf_toy` (5) |
| `l8-dpo.json` | 11 | 3 | `dpo_loss` + `dpo_toy` (4) |
| `review-2.json` | 10 items, `pass` 0.8 | | difficulty 2 to 4, every lesson at least twice |
| `homework-2.json` | 6 items | | `h-reward-policy` performance task (4), `dpo_rewards` (3), order with 2 distractors (RLHF objective to DPO loss), longform (10-point rubric), numeric, choice |
| `problems-2.json` | 3 problems, 10 parts | | two replies from reward gap to optimal policy and KL (d5), Elo to odds (d4), a DPO margin and loss (d4) |
| `app/content/data/ai/post_ops_l2.py` | module v1.0 | | |
| `app/content/data/ai/post-train-pairs.json` | 300 training and 100 test pairs, 52,265 bytes | | |

Derivations as `order` widgets with a justification per line and one distractor each: Bradley-Terry from strengths (l5), the KL-penalised optimum (l7), the DPO loss (l8, and again in other words in the homework).

## Self-check (SESSION PROTOCOL 4)

1. Validator: 0 errors; remaining warnings on these files are advisory (sentences of 20 to 35 words, two point hints on screens with no highlight target).
2. Voice: `voice-scan.py 35` on the course folder: 0 over 35 words, 0 explanations over three sentences, 0 lesson ids in code spans, 0 doubled words.
3. Numbers: `node tools/run-number-scripts.mjs --python <venv> --only post-train-L2`: passed, 5 s; strict coverage, 0 uncovered (11 literals with reasons).
4. Playthrough with `--local-cdn` and `--why`, desktop and `--mobile`, all seven files: all passed.

Also `grade-all.mjs --file <each> --code --strict-feedback --local-cdn`: 0 failures (6 Python widgets, 24 mutants). `same-course-reuse.mjs --all`: nothing for the course.

## What the toys show and what they do not

- Shown, exactly: Bradley-Terry values (0.7311, 0.8808, 0.5, 0.2689), Elo's 200 points as 1.1513 and 0.7597, odds $e^2 = 7.39$; the planner's $\pi^*$ at $\beta = 0.5, 1, 2$ with rewards, KLs and objectives, each objective equal to $\beta \ln Z$; DPO's 0.5759 and $\ln 2$.
- Shown by seeded simulation: a linear reward model recovers (1.41, 0.66, −1.02) from 300 pairs drawn with (1.5, 0.5, −1), 0.73 held out against the true weights' 0.74 and 0.82 on its own training pairs; REINFORCE with the penalty in the reward reaches $\pi^*$ within 0.003; DPO on 4,000 Bradley-Terry pairs reaches it within 0.004 and recovers the rewards (0, 1, 2, −1) as implicit rewards.
- Not shown: any language model. The lessons say that InstructGPT's reward model is a language model with a scalar head trained on rankings of 4 to 9 answers, that its RL stage used PPO (named, not built), and that DPO's log-probabilities are sums over tokens. The KL penalty is taught as a fixed-reference leash (total drift), with PPO's clip named as the separate per-step limit, as `docs/reviews/review-rl-45.md` requires.

## Runtime

CPython, one BLAS thread: `rlhf_toy` 2,000 steps 0.14 to 0.30 s; `dpo_toy` on 4,000 pairs, 200 steps, 0.006 s counted (the starter tells the learner to count repeated pairs; a plain loop over 4,000 pairs costs about 1.5 s in CPython). The long cases carry `budget` 10,000. Everything else is a closed form or a short loop.

## Numbers and sources (two ways each, in the script)

Sigmoids (two formulas); Elo (base 10 and converted gap); Bradley-Terry scores 0, −0.8704, −1.4427, −2.0536 (gradient ascent and Newton); reward weights (gradient ascent and scikit-learn with $C = 10^6$; $C = 1$ gives the shrunk (1.3832, 0.6454, −0.9966)); accuracies by direct count; $\pi^*$ (closed form and BFGS on the objective), its objective and $\beta \ln Z$; REINFORCE and DPO (module and loops written out); the frontier points and frames; review, homework and problem arithmetic.

## Shared code: `post_ops_l2.py` v1.0 (frozen once merged)

`sigmoid(z)`; `bt_prob(ra, rb)`; `elo_to_bt(points)`; `fit_bt(wins, steps=5000, lr=0.01) -> list` (first score pinned at 0); `make_pairs(w, n, seed) -> [(x_w, x_l)]` (3 standard-normal features, Bradley-Terry labels); `pair_features(x_w, x_l)`; `fit_reward(pairs, lr=0.5, steps=500) -> list`; `reward_accuracy(w, pairs)` (ties one half); `optimal_policy(pi_ref, r, beta) -> list`; `kl(p, q)`; `rlhf_toy(pi_ref, r, beta, steps, lr, seed, batch=32) -> list`; `dpo_loss(lp_w, lpref_w, lp_l, lpref_l, beta)`; `dpo_pairs(r, n, seed) -> [(w, l)]`; `dpo_toy(pairs, pi_ref, beta, steps, lr) -> list`. Pure NumPy, no other module. Level 3 builds its AI-judge labels on `make_pairs`-style Bradley-Terry pairs and imports this module.

## Data file and credit line (for `app/content/data/ai/README.md`)

- `post-train-pairs.json`: "Invented for this course: Bradley-Terry preference pairs of 3-feature answers." Written by `docs/reports/post-train-L2-numbers.py --write`; its `credit` field says the same.

## Brief deviations

- `fit_bt` takes `steps` and `lr` (defaults 5,000 and 0.01) so the learning-loop rule can compare 3 steps exactly; converged scores are compared within $10^{-4}$, and the number script checks convergence against Newton's method.
- `fit_reward` is full-batch gradient ascent at rate 0.5 for 500 steps; the brief's `tol` on $w$ is $10^{-4}$ against the converged fit.
- `rlhf_toy` takes a `batch` argument (default 32) with a batch-mean baseline; the brief's threshold of 0.02 is kept.
- The homework's second code item returns DPO's implicit rewards rather than the policy, so it is not a copy of l8's `dpo_toy`.

## Proposed course.json change

None.

## Backlog

None: no engine limitation bent a teaching idea in this level.

## Fix pass note

Frozen module `post_ops_l2.py`: the scalar `sigmoid` path uses `math.exp(-z)`, which raises `OverflowError` for z below -709, so `dpo_loss` on a margin of -800 raises instead of returning 800. No graded case comes near; the module is not edited. Later levels should pass large margins through `np.logaddexp(0, -m)` in their own module.
