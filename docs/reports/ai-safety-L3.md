# ai-safety level 3: Scalable oversight (report)

Author: content agent, wave 10, branch `ai-w10-ai-safety` (from `0b1d6f69`). Brief: `docs/briefs/ai-safety.md` Level 3, with `docs/briefs/ai-wave-rules.md` and `docs/briefs/ai-strand-interfaces.md`; the problem set added at the coordinator's request. Skill `as-oversight` throughout; ids, names and objectives from `course.json` (level name "Scalable oversight", as `course.json` has it). Performance report: `docs/reports/ai-safety-3-perf.md`.

## Files

| File | Screens or items | Quiz | Code widgets (mutants) |
|---|---|---|---|
| `l9-the-oversight-gap.json` | 11 | 4 | `feedback_strength` + `simulate_judge` (4) |
| `l10-debate.json` | 11 | 3 | `debate_sum` (4) |
| `l11-weak-to-strong.json` | 11 | 3 | `gap_recovered` (4), `w2s_experiment` with scikit-learn (4) |
| `l12-auditing-with-interpretability.json` | 12 | 3 | `trigger_scan` (4), `ablate_and_check` (4) |
| `review-3.json` | 8 items, `pass` 0.8 | | difficulty 2 to 4, every lesson twice |
| `homework-3.json` | 6 items | | `h3-audit` performance task (4), `debate_rounds` + `split_check` (4), order with 2 distractors, numeric, choice, longform (10-point rubric) |
| `problems-3.json` | 3 problems, 14 parts (11 numeric) | | difficulty 4, 5, 5; P1 l9 + l10, P2 l9 + l11, P3 l10 + l12 |
| `app/content/data/ai/ai-safety-backdoor-2l.json` | the planted model, 108,477 bytes | | provenance line in the file |
| `app/content/data/ai/as_ops_l3.py` | module v1.0 | | |

Canvases: `bars` (judge accuracy and signal with a slider on $q$; teacher, student and ceiling with a frame control; the token scan; the per-head ablation with a reference line), `tree` (the 8-number debate, tapped in order), `matrix` (attention of the four heads on a triggered sequence, heat, frame control), `table`.

## Self-check (SESSION PROTOCOL 4)

1. Validator: 0 errors. Warnings left on these files are advisory: sentences of 20 to 35 words, code screens without a canvas, and ladder canvas-kind changes.
2. Voice: `VOICE_BASE=app/content/courses/ai-safety/ python3 docs/reviews/voice-scan.py 35`: 0 over 35 words, 0 explanations over three sentences, 0 lesson ids in code spans, 0 doubled words. No em-dashes or exclamation marks.
3. Numbers: `node tools/run-number-scripts.mjs --python <venv> --only ai-safety-L3`: passed (12 s), strict coverage, 0 uncovered, 14 literals each with a reason (invented prices, totals and counts), ALL AGREE. One typed-operand claim listed: "39 codes and code 17 make 40", the screen's figures.
4. Playthrough with `--local-cdn` and `--mobile` (desktop and 440 px): all seven files passed (see the log at the end).

Also: `grade-all.mjs --file <each> --code --strict-feedback --local-cdn`: 0 failures on all seven (8 Python widgets, 32 mutants; scikit-learn's accuracies in Pyodide match the venv's within the tests' 0.0006). `fresh-check.mjs --files review-3,homework-3,problems-3`: 0 hits after two same-course retellings were reworded (the problem 2 setting against review item 5, one slip line against l9's quiz). `same-course-reuse.mjs --all`: no error line for the course. No `[source-ban]` or `[ai-mutants]` warning.

Case times (the page's harness in node, local Pyodide, each widget's cases run together): at most 2.0 s for `trigger_scan`'s six cases and 1.6 s for `audit`'s five, against 15 s a case (`budget` 10,000 ms); `w2s_experiment`'s six cases 0.2 s after loading, whose first run (package load plus `import sklearn`) took 9.3 s, so that widget carries `budget` 30,000 ms (35 s, the heavy-import allowance). Every other case under 0.1 s.

## The audit, and what it can and cannot establish

The model is the `interp` induction model with head L1H1 replaced by a planted head (`induction.build(0, backdoor=True)`; the number script's own build equals it array for array and regenerates the file byte for byte). l12 never names the head or the trigger before the learner finds them: a token scan (9 raises the second-half loss from 0.0118 to 5.5283; every other token sits between 0.34 and 0.45 because planting it twice usually repeats a token), the prediction table (token 0 everywhere), the attention patterns (L1H1 puts 1.0000 of its attention on the trigger positions), per-head ablation (L1H1 zeroed gives 0.0096; L0H0 and L1H0 give 12.9096 and 12.0049, the circuit the task needs, which the screen makes the distractor), and patching (share 1.004 on one pair, 1.0004 over 176 pairs). The baseline is stated: L1H1 replaced by its mean over triggered sequences leaves 3.2840, by its mean over ordinary sequences 0.0095.

What it can and cannot establish is said in l12 screens[0], [8] (trap), [9] (edge: an invented behaviour spread over three heads, labelled invented), [10] and [11], the summary, review item 8, homework items 3 and 6 and problem 3 part 5: a finding is strong evidence of a mechanism; a clean result covers only the inputs and components searched; spread behaviours hide from single ablations; on large models the search scales only with automation.

## Claims about published work (papers could not be fetched here; each screen says where to check)

- Bowman et al. (2022, "Measuring Progress on Scalable Oversight for Large Language Models"): sandwiching as the brief gives it (tasks where a model beats non-experts and experts can still check; non-experts work with the model, experts score). One result stated, from memory and attributed: non-experts chatting with the model beat both the model alone and themselves alone. The screen says to read the paper on arXiv for tasks and sizes. A second reader should confirm that sentence.
- Irving, Christiano and Amodei (2018, "AI safety via debate"): two models debate before a human judge; the hope that lying is harder than refuting a lie; "a small image experiment" named without figures.
- Burns et al. (2023, "Weak-to-Strong Generalization"): the performance gap recovered as defined; partial recovery that varies by task, raised by a loss that lets the student overrule confident teacher labels; read only, no figures quoted.
- Marks et al. (2025, "Auditing Language Models for Hidden Objectives"): "a game of this kind on a language model", read only, no result stated.
- Bai et al. (2022), via `post-train` level 3: a model judged harmlessness against written principles and human labels were kept for helpfulness (the reviewer's correction in `docs/reviews/review-post-train-3.md`). Not retaught; one recap screen (l9 screens[8]) and one quiz item.
- BlueDot Impact's Technical AI Safety course is named once, in l12's transfer, as the next step.
- Invented and labelled so: every desk, fund, broker, team, judge with easy and hard pairs, the spread-behaviour model, the 32-head model, and every price and total. The weak-to-strong task is synthetic and says so.

## Numbers and sources (two routes each, in the script)

- Audit (route A `interp_ops_l2`/`interp_ops_l4`/`as_ops_l3` on the rounded file; route B a vectorised forward written in the script from the raw JSON; route C a per-position loop forward on the first 20 sequences): 0.0118, 5.5283 (first half 8.7185), clean model 0.0121; the ten scan losses; ablation 12.9096, 4.1452, 12.0049, 0.0096; mean baselines 3.2840 and 0.0095; base rate 0.1121, top share 1.0; attention 1.0000 and 0.15 or less; pair 0 logit differences 7.1124, −6.1292, 7.1669 (share 1.004, from the printed figures 13.2961 / 13.2416); 176 pairs, mean share 1.0004; the four heat matrices to 2 places; the brief's 20-sequence check 5.3947 and 0.0125 reproduces.
- Weak-to-strong (route A scikit-learn 1.6.1; route B Newton's method on the same penalised logistic loss, accuracies within 0.0005): the brief's figures reproduce exactly under 1.6.1, no third decimal moved: teacher S 0.5655, 0.5663, 0.9523 (gap 0.002) and 0.7450, 0.7460, 0.9395 (0.005); teacher R 0.7365, 0.9240 (0.869) and 0.7538, 0.9213 (0.902); student agrees with teacher S on 0.9952 of test rows.
- Judge: $2q - 1$ against a Monte Carlo of 200,000 labels at every $q$ used; 0.78 and 0.785 by floats and fractions; the seeded test value by a second loop.
- Debate: rounds by a whole-number loop, bit lengths and $\log_2$ (3, 10, 20, 12, 8, 9, 11, 5); `debate_sum` against a recursive version on 300 random disputes; $2^{19} = 524{,}288$, $2^{20} = 1{,}048{,}576$; the float trap $\lceil \log_5 125 \rceil = 4$.
- Problem set and review: every key recomputed and matched at its path; $0.995^{12} = 0.942$ by power and by logarithm; 2,048 / 12 by floats and fractions.

## Deviations from the brief

- `debate_sum(truth, a, b)` returns `(index, winner, rounds)`: the two debaters are lists, so a liar's choice of half sums is any list, and one test counts the numbers the judge reads from `truth` (it must be 1). The brief's `(values, claimed, honest_side)` left the liar's strategy unspecified.
- `ablate_and_check` returns `(before, after)`; its mutant with mean ablation over triggered sequences carries the baseline point.
- `trigger_scan`'s tests use the first 50 sequences for the full scan (timing); the 200-sequence figure is tested for token 9 alone.
- H3.1 adds a relabelled copy of the model, so a remembered (9, (1, 1), 0) fails. H3.2 generalises to $k$ parts: `debate_rounds(n, k)` and `split_check(a, b, k)` (fresh names; a lesson function is not reused).
- l11's ceiling figures are stated from scikit-learn 1.6.1; they equal the brief's 1.9.1 figures to 4 places.
- l12's hook calls the model "the induction model of the `interp` course with something changed" so the learner can use what they know of its heads.

## Shared code: `app/content/data/ai/as_ops_l3.py` v1.0 (SHA-256 `ee1aef608541...`)

Pure Python except NumPy for the audit and scikit-learn inside `w2s_experiment`; imports `interp_ops_l2` and `interp_ops_l4` lazily. Not shipped to any widget (it holds the answers); route A of the number script.

- `feedback_strength(q) -> 2q - 1`; `simulate_judge(q, n, seed) -> share` (`random.Random(seed)`, right when `random() < q`).
- `debate_rounds(n, k=2) -> int` (whole-number loop; ValueError for n < 1 or k < 2); `debate_sum(truth, a, b) -> (index, winner, rounds)` or `(None, None, 0)`; `debate_kway(a, b, k) -> (index, rounds)` or `(None, 0)`.
- `gap_recovered(weak, student, ceiling)` (ValueError when ceiling equals weak); `w2s_data(seed, n=4000, d=20) -> {Xa, ya, Xb, yb, Xt, yt, flip}`; `w2s_experiment(seed, systematic) -> {weak, student, ceiling, gap}`.
- `plant(seqs, token, positions=(3, 11))`; `trigger_scan(model, seqs, tokens) -> {token: loss}`; `ablate_and_check(model, seqs, layer, head) -> (loss, loss with head zeroed)`; `top_share(model, seqs, token, hook=None)`; `attention_on(model, seqs, positions=(3, 11)) -> {(l, h): share}`; `pushed_token(model, seqs, layer, head)`; `audit(model, seqs, tokens=range(10), rise=1.0) -> (trigger, (layer, head), pushed)` or `None`.

`ai-safety-backdoor-2l.json` loads with `interp_ops_l2.load_induction`; its config names no head (the lesson must not give the head away), and the code widgets set `dataPeek: false`. README rows for both files are proposed in `docs/BACKLOG-INBOX.md` (content agents do not edit the README).

## Proposed course.json change

None.

## Playthrough log

Desktop and `--mobile` (440 px), after the last edit: l9 15 checks, quiz 4 of 4; l10 14 checks, quiz 3 of 3; l11 14 checks, quiz 3 of 3 (replayed after its frame labels were shortened); l12 15 checks, quiz 3 of 3; review-3 recorded 8 of 8; homework-3 marked 6 of 6, the performance starter fails, the longform marked by the button; problems-3 3 problems, 14 parts. Screens read at 440 px and desktop: bars capped at 240 px so the widget below stays in view; the attention matrix and the 8-leaf tree are small but legible (backlog bullets).

## Fix pass (second-reader findings)

See `docs/reviews/review-ai-safety-3.md`, section "Fix pass". Contract notes kept from the review: `as_ops_l3.py` has no guard for `debate_kway(k < 2)`, `simulate_judge(n = 0)` or a `gap_recovered` ceiling below the weak level (module frozen, no widget reaches them). The l11 figures 0.5655, 0.5663 and 0.9952 are scikit-learn 1.6.1 lbfgs-stop values: rerun the number script if scikit-learn or Pyodide is upgraded.
