# interp level 1: performance task

`homework-1.json`, `h-layer-report`, item 1 of 6. Kind `code` (Python).

Matched objective: l1-the-stream-as-a-sum "Write the final residual stream as the embedding plus every head and MLP output, and check the sum in code." (the level's lesson objectives otherwise start with unembed, split and apply).

Task: from a stub, `layer_report(text)` for the two-block tiny GPT: cut the last 2,000 characters into 62 windows of 32, read the stream after the embedding and after each block with the model's final layer norm and head, and return a (3, 2) array of [share agreeing with the final top guess, mean chance of the true character]. `interp_ops_l1.py` is not shipped with this item, so the learner writes the windows, the norm, the head and both statistics; `gpt_ops_l2.py`, the weights and the text are.

Tests: 5 hidden, 1 example. Shape; the last row against the model's own figures to $10^{-9}$; all six held-out values to $10^{-6}$ relative (0.1457, 0.5232, 1; 0.1027, 0.2815, 0.3550); a rising curve ending above 0.38 on a training slice (the script measures 0.3944); every value in [0, 1]. Mutants: rows and columns swapped (test 1), no final norm (test 2), agreement with the true character (test 2), the first 2,000 characters (test 2). Longest case 0.11 s in CPython; the whole item plays in 14 s with Pyodide start-up.

Gates:
1. `cd app && node tools/validate.mjs 2>&1 | tail -5`: 0 errors.
2. `VOICE_BASE=app/content/courses/interp/ python3 docs/reviews/voice-scan.py 35`: 0 over 35 words and 0 explanations over three sentences.
3. Numbers script: `node tools/run-number-scripts.mjs --python <venv> --only interp-L1`: passed (strict coverage).
4. Playthrough: `node tools/playthrough.mjs --set interp/homework-1 --local-cdn <pkgs> --mobile`: all passed, the starter fails, the longform is marked by the button; `grade-all.mjs --file ... --code --strict-feedback`: 0 failures.

Overlapping screens: l2-the-logit-lens screens[4] (`lens_logits`) and screens[5] (`lens_curve`), l4-lens-on-the-tiny-gpt screens[4] (`first_layer_agreeing`). New here: the windows and the norm written without helpers, both statistics in one report, and a text argument rather than a cache.
