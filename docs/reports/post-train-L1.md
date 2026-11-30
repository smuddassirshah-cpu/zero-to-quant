# post-train level 1: Supervised fine-tuning (report)

Author: content agent, wave 8, branch `ai-w8-post-train`. Brief: `docs/briefs/post-train.md` Level 1 with `docs/briefs/ai-strand-interfaces.md`. Skill `post-sft` throughout; ids, names and objectives from `course.json`. Performance report: `docs/reports/post-train-1-perf.md`.

## Files

| File | Screens or items | Quiz | Code widgets (mutants) |
|---|---|---|---|
| `l1-base-or-assistant.json` | 10 | 3 | `continue_text` + `format_examples` (4) |
| `l2-the-chat-format.json` | 11 | 3 | `apply_template` + `stop_at_end` (4), `resize_embeddings` (4) |
| `l3-loss-masking.json` | 10 | 3 | `loss_mask` + `masked_loss` (4), `batch_masked_loss` (3) |
| `l4-a-fine-tuning-run.json` | 11 | 3 | `sft_step` (3), `sft_run` (4), `forgetting` (3) |
| `review-1.json` | 10 items, `pass` 0.8 | | difficulty 2 to 4, every lesson at least twice |
| `homework-1.json` | 6 items | | `h-sft-loss` performance task (4), `apply_template_sys` (3), order with 2 distractors, longform (10-point rubric), numeric, choice |
| `problems-1.json` | 3 problems, 10 parts | | a conversation from ids to masked and unmasked loss (d5), resizing and forgetting (d4), a batch with an empty row (d3) |
| `app/content/data/ai/post_ops_l1.py` | module v1.0 | | |
| `app/content/data/ai/post-train-chat.json` | 144 training, 51 held-out conversations, 20,529 bytes | | |
| `app/content/data/ai/post-train-w-sft-embed.json`, `post-train-w-sft-block0.json` | the fine-tuned tiny GPT at 68 ids | | |

## Self-check (SESSION PROTOCOL 4)

1. Validator: 0 errors. Remaining warnings on these files are advisory only (sentences of 20 to 35 words, ladder canvas-kind changes between a table and an array).
2. Voice: `voice-scan.py 35` on the course folder: 0 over 35 words, 0 explanations over three sentences, 0 lesson ids in code spans, 0 doubled words.
3. Numbers: `node tools/run-number-scripts.mjs --python <venv> --only post-train-L1`: passed, about 60 s; strict coverage, 0 uncovered (12 literals with reasons).
4. Playthrough with `--local-cdn` and `--why`, desktop and `--mobile`, all seven files: all passed (lessons 13 to 14 checks, review 10 of 10, homework 6 of 6 with the performance starter failing and the longform marked, problems 10 parts with 16 slips routed). The four files edited after the first run were played again on both sizes.

Also `grade-all.mjs --file <each> --code --strict-feedback --local-cdn`: 0 failures (10 Python widgets, 36 mutants). `same-course-reuse.mjs --all`: nothing for the course. `fresh-check.mjs --file problems-1.json`: 0 hits.

## What the tiny model shows and what it does not

- Shown: a base model continues documents (a question in a play is followed by a speaker name, the new line at 0.76 to 0.80); SFT with a masked loss teaches the reply format and the stop (after the assistant marker, the first reply letter goes from 0.0041 to 0.9944); fine-tuning costs plain-text loss (1.69 to 2.20 nats at step 1,000); a high rate over-fits (rate 0.0003: held out 1.68 at step 300, 2.34 at 2,000).
- Not shown: real assistants. The tiny GPT (18,212 numbers, one block) never learns to copy the name it is asked about, even for names it trained on, so every content answer is a guess in the right frame. The lessons use that as the hallucination demonstration and say that real models are far larger. The papers' claims are stated as theirs: InstructGPT's three stages, about 13,000 SFT prompts, the SFT checkpoint chosen by a reward model's score (Ouyang et al. 2022); 300 billion pretraining tokens (Brown et al. 2020); LIMA's 1,000 examples and its hypothesis that SFT selects a style (Zhou et al. 2023), stated as a finding, not a law.

## Runtime

Measured in CPython (one BLAS thread): one SFT step with 8 conversations about 10 ms. The graded long case, `sft_run` for 60 steps, took 0.4 to 0.5 s in CPython; with the gpt L3 ratio (Pyodide 56 ms against about 10 ms a step) that is about 3.5 s, so the two cases carry `budget` 12,000 and the widget 20,000. Every other case is a forward pass or one or two steps.

## Long runs (number script)

The shipped model: Adam 0.0001, 8 conversations a step from `default_rng(0)`, 1,000 steps from the gpt L2 weights resized to 68 ids (`resize_embeddings(W, 3, 0)`). The script retrains it with its own loop (route B) and matches the float32 file to $10^{-4}$. The three recorded runs of l4 (rates 0.0003, 0.0001, 0.00003, 2,000 steps, losses every 100) are re-run and compared with the canvases to 3 places.

## Numbers and sources (two ways each, in the script)

18,017 and 18,212 (array sum and formula); 30, 44, 19, 22, 28 ids (template and count); 2,560,000 pretraining characters and 2,306 assistant targets; the next-character bars (gpt_ops_l2 forward and seq_ops_l4.lm_logits); every greedy reply (post_ops_l1 and route B); the 20-id conversation's 19 losses, masked 2.0499 and unmasked 2.4436; 16.4, 2.05, 0.8632; the one-step losses 4.0666 and 3.4863 on 108 marked targets; Adam's first step 0.001; forgetting 0.5108 (eval_loss and window loop); 60-step held-out losses 1.78 and 1.78 against the 2.1 threshold; review, homework and problem arithmetic.

## Shared code: `post_ops_l1.py` v1.0 (frozen once merged)

`USER, ASSISTANT, END = 65, 66, 67`; `NAMES`; `ROLE`; `apply_template(messages) -> ids`; `render(ids) -> str`; `resize_embeddings(weights, n_new=3, seed=0, sd=0.02) -> new dict` (wte rows drawn first, then head columns; head_b zeros); `loss_mask(ids) -> list` (over the `len(ids) - 1` targets); `token_losses(weights, ids) -> array`; `masked_loss(weights, ids, mask) -> float` (nan on an all-zero mask); `pad_batch(convs, T=32) -> (X, Y, M)` (padded with END, mask 0); `sft_loss_and_grads(weights, X, Y, M) -> (float, {name: grad})` (pooled over the batch's marked targets); `sft_step(weights, state, X, Y, M, lr) -> (loss before, new weights)`; `sft_train(weights, convs, steps, lr, B=8, seed=0) -> (weights, losses)`; `assistant_loss(weights, convs) -> float` (pooled); `reply(weights, messages, n=30) -> ids` (greedy, stops at END). Imports `autograd`, `seq_ops_l4`, `gpt_ops_l2`, `gpt_ops_l3` (ship `nt_ops_l1`, `nt_ops_l2`, `seq_ops_l2`, `seq_ops_l3` with them). Name: the brief's `post_ops`, per level, since a hyphen cannot be imported.

## Data files and credit lines (for `app/content/data/ai/README.md`, which content agents do not edit)

- `post-train-chat.json`: "Invented for this course: question-and-answer pairs on Shakespeare names and short lines of Tiny Shakespeare (public domain)." Written by `docs/reports/post-train-L1-numbers.py --write`; its `credit` field says the same.
- `post-train-w-sft-embed.json`, `post-train-w-sft-block0.json`: "The tiny GPT fine-tuned by this course on its invented chat set (base weights trained on Shakespeare's plays, public domain)."

## Brief deviations

- Special tokens 65, 66, 67 as the brief suggests; the hook prompt is "QUESTION: what is thy name?" plus a new line.
- The SFT set mixes name questions with "Speak." answered by real short lines, which reduced the forgetting in trial runs; conversations are single exchanges because the context is 32.
- Our alphabet has no "<" or "|", so a user message containing "<|end|>" cannot be encoded; `apply_template` raises `KeyError` there, and test 7 checks that typed text never becomes a role id. The lesson says a real tokeniser would encode it as characters.
- `batch_masked_loss` averages per conversation (the brief's empty-row edge case); the training step pools all marked targets, and l3 says the two averages differ.
- System messages: the homework folds the system text into the first user turn (as Llama 2's template does), keeping 68 ids.

## Proposed course.json change

None.

## Backlog

Two bullets under "Raised later (post-train level 1)" in `docs/BACKLOG-INBOX.md`.

## Fix pass note

After the second read: l3 screens[4] pointers and text now put ASST at input 11 (checked in the script); review-1 `r-adam` uses rate 0.001; the l4 `sft_run` test 5 and five new mutants (l4, l8) pin the held-out score and beta placement.
