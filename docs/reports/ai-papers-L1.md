# ai-papers level 1: How to read an ML paper (report)

Author: content agent, wave 8, branch `ai-w8-ai-papers` (from `1b9eb7c5`, merged `0839139d`). Brief: `docs/briefs/ai-papers.md` Level 1. Skill `ap-read` throughout; ids, names and objectives from `course.json`. Every paper in the lessons is invented and labelled so on screen; real papers are named as further reading only, described in our own words, with no quoted text.

## Files

| File | Screens or items | Quiz | Code widgets (mutants) |
|---|---|---|---|
| `l1-the-claim.json` | 9 | 3 | none (counts read from abstracts, as the brief says) |
| `l2-baselines.json` | 9 | 3 | `training_flops` + `parity_table` (5) |
| `l3-ablations.json` | 10 | 3 | `ablation_effects` (4) |
| `l4-plots-on-log-axes.json` | 9 | 3 | `loglog_slope` + `slope_after_offset` (4) |
| `review-1.json` | 9 items, `pass` 0.8 | | difficulty 2 to 4, every lesson at least twice |
| `homework-1.json` | 6 items | | `extract_claims` (d5, 5 mutants), `interaction_from_table` (pandas, 3), `h-fit-exponent` performance task (4), order with a distractor, longform (10-point rubric), numeric |
| `app/content/data/ai/ai_papers_ops_l1.py` | module v1.0 | | shipped to `extract_claims` through `data` |

Canvases: `table` (abstracts tapped by sentence, results and ablation tables, edit-cell tables), `bars` with a control and `derive` (compute parity; gains alone and together), `plane` with `xScale` and `yScale` `"log"` (the clean law, the floored Chinchilla-shaped curve, an E slider that straightens the points, a compute axis, a vendor's plot). Performance report: `docs/reports/ai-papers-1-perf.md`.

## Self-check (SESSION PROTOCOL 4)

1. Validator: 0 errors; no `[source-ban]`, `[ai-mutants]` or `[key-length]` warning on these files (only advisory `O2-long-sentence`).
2. Voice: `VOICE_BASE=app/content/courses/ai-papers/ python3 docs/reviews/voice-scan.py 35`: 0 over 35 words, 0 explanations over three sentences, 0 lesson ids in code spans, 0 doubled words.
3. Numbers: `node tools/run-number-scripts.mjs --python <venv> --only ai-papers-L1`: passed, 1 s, strict coverage, 0 uncovered, 63 literals with reasons (invented inputs, Chinchilla constants as `gpt` L4 quotes them, powers of ten), 233 checks.
4. Playthrough, `--local-cdn`, `--why`: see the results below, desktop and `--mobile` (440 x 956) in one run per file.

Also `grade-all.mjs --file <each> --code --strict-feedback --local-cdn <pkgs>`: 0 failures on all six files (6 Python widgets, every mutant failing its named test, every byKey test line reached). `same-course-reuse.mjs --all`: nothing for the course. `perf-reports.mjs`: no gap for ai-papers. Timing: every graded case is pure Python arithmetic on a handful of numbers (well under 0.1 s); the pandas item's first import is outside the test budget.

Playthrough (`--lesson` x4, `--set` x2, `--why --mobile --local-cdn <pkgs> --shots`, desktop and 440 x 956 in one run): all passed, browser relaunches 0.
- l1-the-claim 12 checks, quiz 3/3; l2-baselines 12 checks, quiz 3/3; l3-ablations 13 checks, quiz 3/3; l4-plots-on-log-axes 12 checks, quiz 3/3.
- review-1: 9 of 9 recorded. homework-1: 6 of 6 right, 29 of 29 marks, the performance starter fails, the longform marked by the button.
- Screenshots read (hook abstracts, explore bars, ablation edit tables, the log-log planes with the E slider, the vendor plot): no overlap or overflow; the right-end tick of a log axis is unlabelled (inbox bullet).

## Numbers and sources (two routes each, in the script)

- l1: ShiftNorm gain 64.8 − 63.1 = 1.7 (untuned 2.9); Table 3 mean 1.23; 40 run, 12 reported, 28 left out; quiz 1.6 points (relative slip 2.6%).
- l2: $6ND$ by Fractions and the module: 1.875e18 and 7.5e17, ratio 2.5 (inverse 0.4), bars 18.75 and 7.5 (units of 1e17); retuned baseline 58.9 against 58.4; copied gap 1.8; quiz 1.47e19; 6.84e19 against 3.9e19, ratio 1.75 (params slip 0.58).
- l3: interaction 2.0, main effects 3.0 and 2.0, leave-one-out 4.0 and 3.0 summing to 7.0 = 5.0 + 2.0; seed sd 1.22 (numpy and by hand); transfer −0.05; quiz 1.5 and 3.0.
- l4: slopes by closed form and `np.polyfit`: −0.1; curve readings 2.4644 and 1.8518, naive −0.0621 (rise −0.1241), reduced −0.34 from 0.7744 and 0.1618; ratio 5.48 ("under a fifth"); blog's 13% from $1 - 10^{-0.062}$; compute axis $C = 120N^2$ doubles the slope; vendor factor 0.7, 6.86%; quiz −0.1003 and −0.25 (naive −0.0215).
- Review: parity 2.0172e19 / 2.016e19 = 1.00; interaction −1.0; leave-one-out 1.5; slopes −0.0995 and −0.2614 (naive −0.0358).
- Homework: planted table brute-forced with Fractions (A-B 0.7, A-E 0.3, B-E −0.4); boundary exactly 1.25; rounded readings give alpha 0.3448 (polyfit agrees); longform 2.34e20 against 1.56e20; FLOPs axis $N = \sqrt{1.2 \times 10^{21}/120} = 3.16 \times 10^9$.
- Chinchilla constants: $E = 1.69$, $A = 406.4$, $\alpha = 0.34$, as `gpt` L4 states them. The brief's $\alpha = 0.3392$ could not be checked against the PDF from this container, so the level uses `gpt` L4's 0.34 for consistency and tells the learner on screen to check the constants in the paper before citing them. With 0.34 the readings are 2.4644 and 1.8518 and the naive slope −0.0621 (the brief had 2.4759, 1.8548, −0.0627 from 0.3392).

## Brief deviations and notes

- l2 hook: the brief's footnote said "one third of the tokens", but its own figures (1 billion of 2.5 billion) are two fifths; the footnote now states the figures, and the ratio is 2.5 throughout.
- l4 trap: "about a fifth" became "under a fifth" (0.0621/0.34 = 0.18, as near a sixth as a fifth).
- l3 code returns a dict with seven entries (solo gains, interaction, main effects, leave-one-out costs), one more test than the brief listed: the identity that the leave-one-out costs add to the gain plus the interaction.
- The performance task (required: l4's objective starts with "Derive") is a `code` task, `h-fit-exponent`, the homework's sixth item beside the brief's five; it follows `gpt` L4's precedent.
- Real papers named, in our words, no figures: Keshav (How to Read a Paper), Elhage et al. 2022 (paraphrased claim), Dodge et al. 2019, Melis et al. 2018 (tuned LSTM baselines), Lipton and Steinhardt 2018, Hoffmann et al. 2022 (third approach).

## Proposed course.json change

None.

## Shared code: `app/content/data/ai/ai_papers_ops_l1.py` (v1.0, standard library)

- `training_flops(params, tokens)` → `6 * params * tokens`
- `compute_ratio(c1, c2)` → `max(c1, c2) / min(c1, c2)`
- `ablation_effects(base, a_only, b_only, both)` → dict `gain_a`, `gain_b`, `interaction`, `main_a`, `main_b`, `loo_a`, `loo_b`
- `loglog_slope(x, y)` → least-squares slope of `log10(y)` on `log10(x)`; `ValueError` under two points
- `slope_after_offset(x, y, E)` → `loglog_slope(x, [v - E for v in y])`; `ValueError` if any `y <= E`

## Backlog

Three bullets under "Raised later (ai-papers level 1)" in `docs/BACKLOG-INBOX.md`.

## Problem set (`problems-1.json`, added later)

Branch `ai-ps-ai-papers`. Four chained problems, 18 parts (14 numeric, 4 choice), skill `ap-read`, every paper and figure invented and labelled so.

| Item | Parts | Lessons drawn on | Difficulty |
|---|---|---|---|
| `p1-kitenorm-claim`: claim size, $6ND$, compute ratio 1.53, the one-line claim | 4 | l1, l2 | 3 |
| `p1-tidymix-ablation`: interaction −1.2, leave-one-out sum 1.1, main effect 1.4, 1.5 own spreads, the claim | 5 | l1, l3 | 4 |
| `p1-compute-axis-law`: $C = 180N^2$, slope against $C$ after the floor, doubled against $N$, a decade's extrapolation, the range caveat | 5 | l2, l4, l1 | 5 |
| `p1-gain-shrinks`: size as a second factor (interaction 0.06), base slope, the cut a decade on, the claim with its size | 4 | l3, l4, l1 | 4 |

Checks: validator 0 errors (advisory `O2-long-sentence` only); voice scan 0 and 0; `ai-papers-L1-numbers.py` extended (every key and every `wrong` value from its named slip, Fractions or closed forms against the module or `np.polyfit`, `shown_route` on the three keys worked from printed figures), exit 0 through the CI runner and with `ZQ_NUMBERS_STRICT=1` (343 checks, 0 uncovered); `fresh-check.mjs --file` 0 hits (3 advisories: the shared formulas $\log_{10}(L - E)$ and $I = y_{AB} - y_A - y_B + y_0$, which are the course's definitions); `same-course-reuse.mjs` no error for the course (four retold sentences reworded); `grade-all.mjs --strict-feedback` 0 failures (18 widgets); playthrough green desktop and `--mobile`, screenshots read at 440 px with no overflow.

## Fix pass (second read, ps-papers-safety)

Problem-set findings applied; see docs/reviews/review-ps-papers-safety.md "Fix pass". Number script updated where keys, tolerances or slips changed; it passes strict.
