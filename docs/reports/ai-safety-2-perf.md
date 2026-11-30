# ai-safety level 2: performance task

`homework-2.json`, `h2-report`, item 1 of 6. Kind `code` (Python), difficulty 5.

Matched objective: l5-measuring-a-capability "Implement the unbiased pass@k estimator and say what an elicitation gap does to a capability claim." (also l7-thresholds-and-policies "Decide whether a model is below a capability threshold using a one-sided bound and a safety margin.").

Task: from a one-line stub, `capability_report(results, threshold, margin)` takes per-task lists of 0/1 samples and returns `pass1` (mean of the task rates), `se` (sample sd of the task rates over $\sqrt T$), `pass5` (mean unbiased pass@5), `bound` (`pass1` $+ 1.645$ `se`) and `below` (`bound + margin < threshold`). Planted data: `R1`, 40 invented tasks of 10 samples from `random.Random(1)` (pass@1 0.300, bound 0.3634: below 0.4 without a margin, not below with a 10-point margin); `R2`, 25 tasks with 5, 8 or 12 samples from `random.Random(101)` (pass@1 0.358 by task against 0.381 pooled).

Tests: 9 hidden, 1 example; values within $10^{-9}$, booleans exact. Mutants (5, each first failing its named test): variance divided by $T$ (3), plug-in pass@5 (4), the two-sided 1.96 (5), margin left out (7), samples pooled across tasks (8).

Gates:
1. `cd app && node tools/validate.mjs 2>&1 | tail -5`: 0 errors.
2. `VOICE_BASE=app/content/courses/ai-safety/ python3 docs/reviews/voice-scan.py 35`: 0 over 35 words, 0 explanations over three sentences.
3. Numbers script: `node tools/run-number-scripts.mjs --python <venv> --only ai-safety-L2`: passed (strict coverage); it regenerates `R1` from its seed, checks the standard error against NumPy (`ddof=1`) and runs `as_ops_l2.capability_report` against the hidden tests.
4. Playthrough: `node tools/playthrough.mjs --set ai-safety/homework-2 --local-cdn <pkgs>`, with and without `--mobile`: all passed, the starter fails; `grade-all.mjs --file content/courses/ai-safety/homework-2.json --code --strict-feedback`: 0 failures.

Overlapping screens: l5-measuring-a-capability screens[4] (`pass_at_k` for one task), l7-thresholds-and-policies screens[6] (`below_threshold`, an exact bound for one count). New here: averaging over tasks with unequal samples, a standard error across tasks, and the decision that flips with the margin, written from nothing.
