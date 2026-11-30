# post-train level 4: performance task

`homework-4.json`, `h4-report`, item 1 of 6. Kind `code` (Python), difficulty 5.

Matched objective: l14-comparing-two-models "Write a paired comparison of two models on the same questions." (also l15-has-it-seen-the-test "Code an n-gram overlap check for contamination between training text and a test set." and l13-error-bars "Compute a benchmark score's standard error, including for clustered questions.").

Task: from a one-line stub, `report(a, b, clusters, train_text, items)` returns a dict with each model's score and clustered standard error, the paired difference with its standard error, McNemar's $p$, and the difference on the questions whose word 5-gram overlap with the training text is under one half. The planted data are 60 invented finance questions in passages of 5 (ten copied into the training text, reformatted three ways: capitalised with a question mark, numbered and upper-cased, punctuated) and 32 more in passages of 4 with one question at an overlap of exactly one half. Model A is right on every copied question, so the overall gap (0.1167, $p = 0.0348$) is mostly memorisation; the clean gap is 0.06.

Tests: 8 hidden, 1 example, all exact (relative $10^{-9}$): the keys, the two scores, the two clustered errors, the paired gap and error, McNemar's $p$, the clean gap, the whole dict on the second set, and two identical answer sheets ($p = 1$). Mutants (6, each first failing its named test): naive error (3), independent error for the gap (4), McNemar over all questions (5), tokenising by spaces so reformatted copies look clean (6), a share of exactly one half counted clean (7), no guard when the models never disagree (8).

Gates:
1. `cd app && node tools/validate.mjs 2>&1 | tail -5`: 0 errors.
2. `VOICE_BASE=app/content/courses/post-train/ python3 docs/reviews/voice-scan.py 35`: 0 over 35 words, 0 explanations over three sentences.
3. Numbers script: `node tools/run-number-scripts.mjs --python <venv> --only post-train-L4`: passed (strict coverage); it recomputes every expected value of this item with statsmodels, NumPy and a substring search.
4. Playthrough: `node tools/playthrough.mjs --set post-train/homework-4 --local-cdn <pkgs>`, with and without `--mobile`: all passed, the starter fails; `grade-all.mjs --file content/courses/post-train/homework-4.json --code --strict-feedback`: 0 failures.

Overlapping screens: l13-error-bars screens[6] (`clustered_se`), l14-comparing-two-models screens[5] (`paired_diff`, `mcnemar`) and l15-has-it-seen-the-test screens[5] (`overlap_share`, `split_by_contamination`). New here: the four steps in one function written from nothing, a 5-gram check on reformatted copies, and a gap that shrinks once the copied questions are set aside.
