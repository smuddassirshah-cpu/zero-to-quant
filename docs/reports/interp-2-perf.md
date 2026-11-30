# interp level 2: performance task

`homework-2.json`, `h-prev-head`, item 1 of 6. Kind `code` (Python).

Matched objective: l8-how-heads-compose "Derive the induction head's key from the previous-token head's output: K-composition." The other lessons' objectives start with read, find and find.

Task: from a stub, `build_previous_token_head(T, beta)` returns $(\mathbf W_Q, \mathbf W_K)$ for a head on one-hot positions. Its query at $i$ must score the key at $i - 1$ at `beta` after the $\sqrt d$ division, and every other key at 0. Nothing is shipped. A hidden scorer applies the weights with the causal mask and returns the previous-token score.

Tests: 5 hidden, 1 example.
1. The shapes.
2. A score of at least 0.95 at T = 17 with beta 8 (the solution gives above 0.99).
3. The same at T = 9.
4. A lower score at beta 2 than at beta 8.
5. Uniform attention at beta 0 (0.4 to 15 digits, a closed form).

Mutants:
- an unshifted key (test 2);
- a key shifted the wrong way (test 2);
- no $\sqrt d$ compensation (test 2);
- beta ignored (test 4).

Cases run in milliseconds.

Gates:
1. `cd app && node tools/validate.mjs 2>&1 | tail -5`: 0 errors.
2. `VOICE_BASE=app/content/courses/interp/ python3 docs/reviews/voice-scan.py 35`: 0 over 35 words and 0 explanations over three sentences.
3. Numbers script: `node tools/run-number-scripts.mjs --python <venv> --only interp-L2`: passed (strict coverage, ALL AGREE).
4. Playthrough: `node tools/playthrough.mjs --set interp/homework-2 --local-cdn <pkgs> --mobile`: all passed; the starter fails and the longform is marked. `grade-all.mjs --file ... --code --strict-feedback`: 0 failures.

Overlapping screens: l6-previous-token-heads screens[2] (the score $c^2/\sqrt{17} = 8$ by hand) and screens[3] (`positional_qk`). New here: building the weights instead of reading them, for any T and beta, and checking them through attention rather than through the score matrix.
