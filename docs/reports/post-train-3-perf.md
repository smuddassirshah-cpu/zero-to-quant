# post-train level 3: performance task

`homework-3.json`, `h-pipeline`, item 1 of 6. Kind `code` (Python), difficulty 5.

Matched objective: l9-writing-the-rules-down "Build a critique-and-revise pipeline driven by written principles." (also l10-feedback-from-a-model "Derive how noisy AI labels shrink a fitted reward gap, and correct for it." and l11-many-judges "Code a majority vote of judges and measure and remove position bias.").

Task: from a stub starter, `label_pipeline(verdicts, gold)` takes seeded judge outputs (for each pair, each judge's chance that the first-shown answer wins, with A first and with B first), removes position bias by averaging both orders, takes a majority vote per pair, estimates the flip rate on a gold subset, and returns `(eps_hat, gap)` with the gap corrected for that flip rate. The planted data come from `post_ops_l3.make_verdicts`: judges that flip a quarter of the time and lean 0.25 towards the first slot, so a pipeline that skips the debias votes for whichever answer is shown first.

Tests: 6 hidden, 1 example. A 10-pair case and the 2,000-pair case compared exactly (relative $10^{-9}$); two planted sets of 2,000 pairs with true gap 1.5 that need the corrected gap within 0.3 (the number script finds 1.44 and 1.35); a noiseless panel (flip rate exactly 0, its gap exact). Mutants: reading only the A-first verdict (test 1), "any vote" instead of a majority (test 1), dividing disagreements by all pairs (test 2), no noise correction (test 2).

Gates:
1. `cd app && node tools/validate.mjs 2>&1 | tail -5`: 0 errors.
2. `VOICE_BASE=app/content/courses/post-train/ python3 docs/reviews/voice-scan.py 35`: 0 over 35 words, 0 explanations over three sentences.
3. Numbers script: `node tools/run-number-scripts.mjs --python <venv> --only post-train-L3`: passed (strict coverage).
4. Playthrough: `node tools/playthrough.mjs --set post-train/homework-3 --local-cdn <pkgs>`, with and without `--mobile`: all passed, the starter fails; `grade-all.mjs --file ... --code --strict-feedback`: 0 failures.

Overlapping screens: l10-feedback-from-a-model screens[7] (`corrected_gap`, `estimate_flip_rate`) and l11-many-judges screens[6] (`majority_accuracy`, `debias`). New here: the four steps chained on raw judge outputs, written from nothing, with a planted slot bias that only the debias step removes.
