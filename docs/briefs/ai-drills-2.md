# AI strand drills, pack 2 (session AP, 1 Dec; PLAN 8 A12 "more AI drills")

Binding with `docs/briefs/ml-int.md` (Level 2 section: the drill form, `pattern: "ml-from-scratch"`, constraints, planted wrongs with one `"nearMiss": true`, `pace`, freshness) and `docs/briefs/ai-wave-ao.md` (setup, venv, CDN, scratch folder, attribution). Read AUTHORING section 5 ("Drill") in full and the six existing `mi-` drills and `drills/sessions/mi-sixty.json` before writing.

## The pack

Eight self-contained drills, `course: "ml-int"`, skill `mi-code`, one per concept below. Each concept must already be taught in a strand lesson: cite that lesson in the drill's `prose` ("You met this in `nn-train` l3-adam") and in the report. If the grep and a read show a concept is not taught, use its fallback.

| Id | Task | Taught in | Fallback |
|---|---|---|---|
| `mi-adam-update` | One Adam step on a parameter array with bias correction, returning the new parameter and moments | `nn-train` l3-adam | |
| `mi-batchnorm-train` | Batch-norm forward in training mode: output and the updated running mean and variance | `nn-train` l7-batch-norm | |
| `mi-inverted-dropout` | Inverted dropout forward for a given keep mask, train and eval modes | `nn-train` l11-dropout | |
| `mi-conv-valid` | Single-channel 2-D cross-correlation with stride, no padding | `cnn` l3 and l5 | |
| `mi-bpe-one-merge` | One byte-pair merge: the most frequent adjacent pair (ties to the smallest pair), applied left to right | `gpt` l2-merging-pairs | |
| `mi-kl-rows` | KL divergence in nats between rows of two categorical distributions, with 0 log 0 = 0 and `inf` where q is 0 and p is not | `info` l6-the-extra-bits | |
| `mi-top-k-sample-probs` | Temperature then top-k: the renormalised probabilities a sampler draws from | find the lesson (`gpt`, `sequence`) | `mi-discounted-returns`: returns from rewards and done flags (`rl`) |
| `mi-td-zero` | TD(0) value updates over a list of transitions | find the lesson (`rl`) | `mi-value-iteration-sweep` (`rl` l7-value-iteration) |

Difficulty 2 to 4; `pace` 10 to 20 minutes; every case runs well under 5 s in Pyodide. Function names must differ from every strand lesson and drill (`node tools/fresh-check.mjs --file <path>` on each); prefix `mi_` where needed and say so. New numbers throughout; no lesson's worked example reused.

Each drill: hidden tests that pin the edge cases the lesson names (an empty or one-element input where the task allows it, ties, zeros, a shape check), a starter that fails them, and at least two planted wrong programs, one `"nearMiss": true` that passes all but one test. Append a row per drill to `app/content/drills/index.json`, and add one set session `drills/sessions/mi-sixty-2.json` of three of the drills (pattern `mi-sixty.json`).

## Checks

Number script `docs/reports/ai-drills-2-numbers.py` recomputing every expected value in the tests by a second method (a NumPy one-liner against a loop, or a library routine), strict coverage, run through `node tools/run-number-scripts.mjs --python <venv> --only ai-drills-2` with `ZQ_NUMBERS_STRICT=1`. Validator 0 errors; voice scan 0 and 0 (`VOICE_BASE` set to `app/content/drills/`); `node tools/grade-all.mjs --file <drill> --code --strict-feedback --local-cdn <pkgs>` for each drill; `node tools/planted-check.mjs --drill <id> --near-miss --local-cdn <pkgs>` for each; `node tools/same-course-reuse.mjs --all` lists none of your files; playthrough `--drill <id>` for each, `--drills --mobile`, and `--session mi-sixty-2`, in the foreground.

## Edit only

The eight drill files, the session file, new rows in `drills/index.json`, the number script, `docs/reports/ai-drills-2.md` (report, LEVEL-BRIEF form), `docs/BACKLOG-INBOX.md`. Commit per drill pair or all at once: "ai drills 2: <ids>". Hand back at most six lines.
