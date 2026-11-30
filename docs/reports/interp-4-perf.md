# interp level 4: performance task

`homework-4.json`, `h-find-circuit`, item 1 of 6. Kind `code` (Python).

Matched objective: l15-patching-the-tiny-gpt "Design a clean and corrupted prompt pair for the tiny GPT and patch layer by layer." (the verb rule matches "design"; the other objectives start with ablate, patch and read). Design is graded as `code` where it runs: the learner designs the search that combines both of the level's interventions.

Task: from a stub, with only `interp_ops_l2` shipped, `find_circuit(model, seqs, pairs, min_share=0.4, min_rise=1.0)` returns the heads whose clean output, patched into the corrupted run, recovers a mean share of at least `min_share` of the logit difference at position 15, and whose zero ablation raises the second-half loss by at least `min_rise` nats, sorted. The learner writes the ablation hook, the patch and the share from a blank start.

Tests: 5 hidden, 1 example, on the 200 sequences and 100 pairs of the lessons.
1. Default thresholds: [(0, 0), (1, 0)].
2. `min_share=0.9`: [(1, 0)] (the share rule bites).
3. `min_rise=2.35`: [(0, 0)] (the loss rule bites; L1H0 protects 2.3426).
4. `min_share=0.001, min_rise=-0.01`: [(0, 0), (0, 1), (1, 0)] (signed thresholds).
5. `min_share=-1, min_rise=0.005`: [(0, 0), (1, 0)] (the decoys' rises are negative).

Mutants (each first fails its test, in CPython and in `grade-all --code`):
- patching corrupted into clean (test 1);
- either rule instead of both (test 2);
- the ablated loss instead of its rise over the full model (test 3);
- the size of the rise without its sign (test 5).

Each case takes about 0.6 s under the app's runner in node (Pyodide 0.27.7); the widget carries `budget` 10,000 ms, so the limit is 45 s.

Gates:
1. `cd app && node tools/validate.mjs 2>&1 | tail -5`: 0 errors.
2. `VOICE_BASE=app/content/courses/interp/ python3 docs/reviews/voice-scan.py 35`: 0 over 35 words and 0 explanations over three sentences.
3. Numbers script: `node tools/run-number-scripts.mjs --python <venv> --only interp-L4`: passed (strict coverage, ALL AGREE); it checks the five expected lists from the recomputed shares and rises.
4. Playthrough: `node tools/playthrough.mjs --set interp/homework-4 --local-cdn <pkgs> --mobile --tablet`: all passed; the performance starter fails and the longform is marked. `grade-all.mjs --file ... --code --strict-feedback`: 0 failures.

Overlapping screens: l13-knocking-out-a-head screens[3] (`run_with_ablation`) and l14-activation-patching screens[3] and [5] (`share_recovered`, `patch_head`). New here: both tests in one search, thresholds with signs, and no helper module beyond `interp_ops_l2`.
