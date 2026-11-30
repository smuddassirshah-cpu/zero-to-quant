# interp level 3: performance task

`homework-3.json`, `h-sparsity-sweep`, item 1 of 6. Kind `code` (Python).

Matched objective: l10-the-toy-model "Build and train the ReLU toy model of superposition in NumPy, with its gradient checked." (also l11 "Replicate the toy-models figure: how many features a 2-D model stores as sparsity rises.").

Task: from a stub, `sparsity_sweep(sparsities, seeds, steps, batch)` is the core of the replication. For each sparsity it trains every seed with `interp_ops_l3.train_toy` and scores each run on one fixed batch (20,000 samples from seed 99). It keeps the lowest-loss run and reports `{'S', 'seed', 'count', 'loss'}`. The module (shipped byte-identical) gives `train_toy`, `toy_eval_loss` and `count_represented`. The learner writes the keep rule and the bookkeeping.

Tests: 4 hidden, 1 example.
1. The kept seed and its loss after 5 steps at S = 0.9, compared exactly to $10^{-6}$ relative (the learning-loop rule).
2. S = 0, 0.7 and 0.9 with seeds 0 and 1, 1,000 steps of 256 each, with `budget` 10,000: counts 2, at least 4, and 5.
3. The seeds kept, [0, 0, 0].
4. The keys of each result.

Mutants:
- keep the last seed (test 2: S = 0.7 seed 1 stores 3);
- score each seed on its own samples (test 1);
- keep the highest loss (test 1).

The sweep is 0.48 s natively (6 runs). The whole homework, Pyodide start-up included, played in 14.6 s, so the case sits well under a third of its 15 s limit.

Gates:
1. `cd app && node tools/validate.mjs 2>&1 | tail -5`: 0 errors.
2. `VOICE_BASE=app/content/courses/interp/ python3 docs/reviews/voice-scan.py 35`: 0 over 35 words and 0 explanations over three sentences.
3. Numbers script: `node tools/run-number-scripts.mjs --python <venv> --only interp-L3`: passed (strict coverage, ALL AGREE).
4. Playthrough: `node tools/playthrough.mjs --set interp/homework-3 --local-cdn <pkgs> --mobile`: all passed; the starter fails and the longform is marked. `grade-all.mjs --file ... --code --strict-feedback`: 0 failures.

Overlapping screens: l10-the-toy-model screens[7] (`train_toy`) and l11-the-pentagon screens[5] (`count_represented`) and screens[6] (the seed trap). New here: the keep rule over seeds on a common evaluation batch, across sparsities, returning a record per sparsity.
