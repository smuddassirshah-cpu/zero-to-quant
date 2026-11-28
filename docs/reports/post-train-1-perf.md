# post-train level 1: performance task

`homework-1.json`, `h-sft-loss`, item 1 of 6. Kind `code` (Python), difficulty 5.

Matched objective: l3-loss-masking "Code a loss mask so only the assistant's tokens are trained on." (also l2-the-chat-format "Write a chat template that turns a conversation into tokens with role markers.").

Task: from a stub starter (`def sft_loss(weights, conversation): ...`), apply the chat template (ids 65, 66, 67 after the 65 characters), build the loss mask over the targets, and return the masked mean of $-\ln p$ from `gpt_ops_l2.forward_logits`, or nan when no assistant turn exists. Only `gpt_ops_l2.py` and the weight files ship; `post_ops_l1.py` does not, so the learner writes the template, the mask and the loss.

Tests: 6 hidden, 1 example. Two plain exchanges on the fine-tuned weights, an empty assistant reply (its END is still trained), a two-exchange conversation, a user-only conversation (nan), and the resized base weights; all within $10^{-6}$ relative. Mutants: mask over the inputs, the marker counted, division by every target, no end ids in the template (each first fails test 1, which has the byKey line).

Gates:
1. `cd app && node tools/validate.mjs 2>&1 | tail -5`: 0 errors.
2. `VOICE_BASE=app/content/courses/post-train/ python3 docs/reviews/voice-scan.py 35`: 0 over 35 words, 0 explanations over three sentences.
3. Numbers script: `node tools/run-number-scripts.mjs --python <venv> --only post-train-L1`: passed (strict coverage).
4. Playthrough: `node tools/playthrough.mjs --set post-train/homework-1 --local-cdn <pkgs>`, with and without `--mobile`: all passed, the starter fails; `grade-all.mjs --file ... --code --strict-feedback`: 0 failures.

Overlapping screens: l2-the-chat-format screens[4] (`apply_template`), l3-loss-masking screens[5] (`loss_mask`, `masked_loss`) and screens[7] (empty rows). New here: the three steps in one function from nothing, with the empty reply and the no-reply case.
