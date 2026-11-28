# post-train level 2: performance task

`homework-2.json`, `h-reward-policy`, item 1 of 6. Kind `code` (Python), difficulty 5.

Matched objective: l6-a-reward-model "Build a reward model as a logistic regression on preference pairs and test it on held-out pairs." (also l7-reward-on-a-leash "Derive the optimal policy under a KL penalty and compute its reward and divergence.").

Task: from a stub starter, `fit_and_score(train, test, lr=0.5, steps=500)` fits a Bradley-Terry reward model $r = \mathbf{w}\cdot\mathbf{x}$ to preference pairs by full-batch gradient ascent from 0 and returns the weights and the held-out accuracy (ties one half); `policy_from_reward(w, answers, pi_ref, beta)` returns the KL-optimal policy over the answers' features. Nothing of `post_ops_l2` is imported by the learner (the module ships only to build the planted pairs in the hidden prelude).

Tests: 8 hidden, 2 examples. Three gradient steps compared exactly (relative $10^{-9}$, the learning-loop rule); the fitted weights within $10^{-4}$ of the converged fit; the held-out accuracy 0.73 exactly; planted pairs where only the second feature matters (it must carry the largest weight, held-out accuracy above 0.75); the policy exactly at $\beta = 1$ and $\beta = 0.5$ (the planner's $\pi^*$); a huge $\beta$ returns the reference. Mutants: loser minus winner (test 1), accuracy on the training pairs (test 3), no normalisation (test 6), no division by $\beta$ (test 7).

Gates:
1. `cd app && node tools/validate.mjs 2>&1 | tail -5`: 0 errors.
2. `VOICE_BASE=app/content/courses/post-train/ python3 docs/reviews/voice-scan.py 35`: 0 over 35 words, 0 explanations over three sentences.
3. Numbers script: `node tools/run-number-scripts.mjs --python <venv> --only post-train-L2`: passed (strict coverage).
4. Playthrough: `node tools/playthrough.mjs --set post-train/homework-2 --local-cdn <pkgs>`, with and without `--mobile`: all passed, the starter fails; `grade-all.mjs --file ... --code --strict-feedback`: 0 failures.

Overlapping screens: l6-a-reward-model screens[4] (`pair_features`, `fit_reward`, `reward_accuracy`) and l7-reward-on-a-leash screens[5] (`optimal_policy`). New here: the pipeline from verdicts to a leashed policy in two functions written from nothing, answers given by features rather than by index, and planted data.
