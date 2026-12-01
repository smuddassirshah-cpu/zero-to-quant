# AI backlog, Stage 2 group (cnn, gpt, rl, sequence): strict coverage and feedback lines

Session AO, backlog agent, worktree `ao-backlog-s2`. Method: `docs/briefs/ai-wave-ao.md`, "Warn-only backlogs on merged AI levels".

## Measure (venv, `ZQ_NUMBERS_STRICT=1`, through `run-number-scripts.mjs`)

| Level | Strict coverage at start | `--strict-feedback` at start |
|---|---|---|
| cnn L1 | fail, 88 uncovered | 6 missing |
| cnn L2 | fail, 78 | 9 missing, 1 unreachable |
| cnn L3 | pass (strict) | 1 missing, 7 unreachable |
| gpt L1 | fail, 165 | 13 missing, 11 unreachable |
| gpt L2 to L5 | pass (strict) | pass |
| rl L1 | fail, 114 | 16 missing |
| rl L2 | fail, 112 | 15 missing |
| rl L3 | fail, 77 | 17 missing |
| rl L4 | fail, 93 | 17 missing |
| rl L5 | fail, 46 | 18 missing |
| sequence L1 | pass (strict) | 3 unreachable |
| sequence L2 | pass (strict) | 2 unreachable |
| sequence L3 | pass (strict) | 1 missing, 1 unreachable |
| sequence L4 | pass (strict) | pass |

## Stage A: strict coverage (8 levels, each now `Level(..., coverage="strict")`)

Each script gained a "strict coverage (session AO backlog)" block. A number is covered by `expect` at a path that states it, computed from the script's own model, data or widget tests (inputs read back from the data lists, working recomputed term by term, test parameters read from the hidden tests). Claims with `covers=` compare computed ratios; none is `claim(True, ...)`.

| Level | Uncovered before | Checks now | Literals (reason) |
|---|---|---|---|
| cnn L1 | 88 | 469 | "a seeded 30-day path" (test parameter); "double" (a "double loop", not a multiple) |
| cnn L2 | 78 | 418 | "A fifth stop" (ordinal); "Parameters double" (a wrong option's false claim); l8 repeat count and timings (measured once, device-dependent) |
| gpt L1 | 165 | 450 | "sets a third length" (ordinal); "appears twice" (stop-rule count, union counting twice) |
| rl L1 | 114 | 487 | "halved twice" (action counts) |
| rl L2 | 112 | 396 | "right three times" (moves); "two times in three" (frequencies in words); "10,000 sweeps" (longform scenario) |
| rl L3 | 77 | 317 | "Example 6.2", "Example 6.6" (book citations); "A 70-30 blend" (wrong option) |
| rl L4 | 93 | 354 | "via S twice" (visit count); homework longform scenario figures; "About 200 words" |
| rl L5 | 46 | 222 | "It stays near one half", "Neither until both have 70 visits" (wrong options); "About 200 words" |

Literals: 20. Notes: gpt L1's full Tiny Shakespeare figures (1,115,394 characters and so on) are compared with the recorded `FULL` values, recomputed only when `GPT_FULL_TEXT` is set (as the script already did). rl L3's 0.009 is recomputed by running the widget solution on the seeded 3,000 episodes. rl L5's long-run 0.39 is computed exactly (the untrained table always takes 1, against a random taker). Typed-operand claims listed by `numbers_lib` (rl L1: three, rl L2 to L5: a few) use the screen's own operands; second readers should glance at them.

### Content findings (2)

| File, path | Was | Now | Basis |
|---|---|---|---|
| `cnn/review-2.json` items[8].widget.options[3].text | "2.67 outputs" | "3.33 outputs" | The option's why says "Round 7/3 down"; the unfloored count is (10 - 3)/3 + 1 = 3.33. 2.67 matched no named slip. |
| `rl/l19-tree-search.json` screens[2].hints[2].text and feedback.correct | "0.6667 + 0.9613" | "0.66667 + 0.96135" | sqrt(2 ln 4 / 3) = 0.961351; 0.9613 was truncated. Rounded to 0.9614 the shown sum is 1.6281, outside the key 1.628 +- 0.00005; five places sum to 1.6280. `shown_route` added. |

## Stage B: feedback lines (ENGINE-BACKLOG 1269)

| Level | byKey lines added | Mutants added | Lines removed or reworded |
|---|---|---|---|
| cnn L1 | 6 | 0 | none |
| cnn L2 | 9 | 1 (l6 s10 t3: moved map built square) | l6 s10 test-3 reworded to that mistake |
| cnn L3 | 1 | 4 (hw3 calls `fit`; l11 s8 calls `block`; l9 s3 calls `cnn_logits`; l9 s5 sets a cell to 1) | removed l10 s5 t5, l11 s8 t4, l11 s9 t4 |
| gpt L1 | 13 | 6 (hw1 rounds before comparing; l1 s10 drops at most one character; l2 s10 stop rule from round 2; l4 s10 one shingle always, rounds to 4 places; l4 s9 strips lines) | removed l1 s6 t3, l2 s10 t4, l2 s9 t7, l3 s9 t3, l4 s9 t4; four lines reworded to their new mutants or shortened |
| rl L1 | 16 | 0 | none |
| rl L2 | 15 | 0 | none |
| rl L3 | 17 | 0 | none |
| rl L4 | 17 | 0 | none |
| rl L5 | 18 | 0 | none |
| sequence L1 | 0 | 1 (l1 s7 starts from 0 whatever h0) | removed hw1 i7 t10, l1 s3 t5 |
| sequence L2 | 0 | 1 (l6 s7 scores temperatures on training rows) | removed hw2 i7 t9 |
| sequence L3 | 1 | 1 (l12 s7 concatenates positions) | none |

Totals: 113 lines added, 14 mutants added, 11 lines removed. A line was removed only when its mistake first fails an earlier test that now names it, or cannot happen (the two `autograd` bans: those widgets ship no `autograd.py`). No hidden test was changed or added.

Also in cnn L3 (wording only, no number changed): five sentences over 35 words split and one four-sentence `explain` brought back to three, so the course scans 0 and 0.

## Checks (final HEAD of the worktree)

- `node tools/validate.mjs`: 0 errors (6,440 warnings, one fewer than at the start).
- Voice scan at 35 words: cnn, gpt, sequence 0 and 0; rl 0 and 0 (its 14 "doubled words" are in mutant code, pre-existing, raised in the inbox).
- Number scripts with `ZQ_NUMBERS_STRICT=1`, through the runner: all 17 of cnn, gpt, rl and sequence pass (exit 0). In one parallel run (4 jobs, host load about 11) one sequence script missed the default 150 s limit; serially (`--jobs 1`) all four sequence scripts pass in 237 s. sequence L4 alone takes about 121 s, close to the limit.
- `grade-all.mjs --code --strict-feedback`: 0 failures on every level of the four courses (one transient `solution-fails` on cnn l10 test 5 under host load, green alone).
- `same-course-reuse.mjs --all`: no error lines for the four courses.
- Playthrough of every changed file, with and without `--mobile`, local CDN: all passed.

Commits: one per stage per level, messages "<course> L<n>: strict coverage" and "<course> L<n>: feedback lines". Nothing left.
