# Concept audit, round 2 (blind): post-train L1 to L4

Auditor: session AO, round 2, branch `ao-audit-post-train-r2`. Binding brief: `docs/briefs/concept-audit.md` with `docs/briefs/ai-audit-ao.md`. Read blind: no earlier review, audit, ledger, concepts script or author report of this course was opened before the ledger and the findings below were written and committed.

Scope: all 16 lessons, `review-1` to `review-4`, `homework-1` to `homework-4`, `problems-1` to `problems-4`, and the modules `post_ops_l1.py` to `post_ops_l4.py` with the two data files the widgets load. Stage 2 course (topic 2.9).

Outputs: this file, the ledger `docs/reports/audit-post-train-1-4-r2-ledger.md` (267 rows) and the simulation script `docs/reports/post-train-concepts-r2.py` (149 checks, 6 notes).

## Result

- Ledger: 267 rows. 250 `correct`, 3 `wrong`, 9 `imprecise`, 0 `misleading`, 5 `unverified`.
- Findings: 10. 3 `wrong` (all `minor`), 7 `imprecise` (all `minor`), 0 `misleading`. Serious 0, minor 10.
- No finding touches a definition, a theorem, a method, a convention or a graded key. Every graded key, slip value and wrong option was recomputed; none is wrong and no slip value is right under a valid alternative method.
- Two ledger rows are `imprecise` or `unverified` without a finding: l11 S[9].explain ("the binomial sum is the best case", true for the positively correlated judges the lesson teaches) and the five paper figures listed below.

## Gates run

| gate | result |
|---|---|
| `node tools/validate.mjs` | 0 errors (manifest restored afterwards) |
| number scripts `post-train-L1` to `L4`, `ZQ_NUMBERS_STRICT=1`, through `run-number-scripts.mjs` with the venv | 4 of 4 passed |
| `node tools/grade-all.mjs --file <path> --code --local-cdn <pkgs>` on all 28 content files | exit 0 on every file: each solution passes, each starter fails, each mutant fails |
| `docs/reports/post-train-concepts-r2.py` (venv, one BLAS thread, 45 s) | exit 1: 146 checks pass, 3 fail, all three being finding 1 (one line per prompt). It exits 0 once finding 1 is fixed |
| playthrough | not run: SESSION PROTOCOL 5 gives the second read `grade-all.mjs --file` with no browser, and no content file was changed |

## Findings

Pattern: `N. file | JSON path | severity, tag | problem | evidence and basis | exact fix`.

1. `l1-base-or-assistant.json` | `screens[1].widget.options[1].why` | wrong, minor | "Capitals together get under a tenth." is false. | A forward pass of the shipped base weights (concepts script C1) gives the 26 capitals together 0.190, 0.228 and 0.221 on the three prompts. Only the four capitals on the canvas (W, A, H, T) sum under a tenth: 0.084, 0.093, 0.078. The key (a new line is the likeliest) is unaffected. | Replace the `why` with: `The four capitals shown get under a tenth between them, and all 26 about a fifth. A blank line comes first.` The number script should check the new sentence (sum over the capitals of `gpt_ops_l2.VOCAB`).

2. `l4-a-fine-tuning-run.json` | `screens[5].widget.how` | wrong, minor | "Submit runs 4 hidden tests." The widget has 5 tests, and the same line describes "Test 5". | `len(tests) == 5`; `grade-all.mjs` runs five. A learner counting rows sees a fifth the line did not announce. | Replace `Submit runs 4 hidden tests.` with `Submit runs 5 hidden tests.`

3. `l8-dpo.json` | `screens[5].widget.how` | wrong, minor | "Submit runs 6 hidden tests." The widget has 7 tests, and the same line describes "Test 7". | `len(tests) == 7`. | Replace `Submit runs 6 hidden tests.` with `Submit runs 7 hidden tests.`

4. `l6-a-reward-model.json` | `screens[5].explain.text`, `summary.ideas[2]` | imprecise, minor | The lesson presents 0.74 as the ceiling that noisy labels set. 0.74 is the true weights' score on one draw of 100 test pairs. The ceiling of this generator is higher. | Concepts script C5: on 400,000 fresh pairs from `make_pairs` the true weights score 0.819. On 100 pairs that estimate has standard error $\sqrt{0.82 \times 0.18/100} = 0.038$, so 0.74 is two standard errors low. The idea (labels cap accuracy; the fit sits at the true weights' level) is right, and `screens[6]` already says the 0.80 against 0.74 is luck. Level 4 of this course teaches the error bar that is missing here. | `screens[5].explain.text`: `The worse answer wins with chance 0.3775. Close pairs are near coin flips, so no model can call them reliably. Over many pairs the true weights score about 0.82, the ceiling; on these 100 they score 0.74, a draw with standard error 0.04.` `summary.ideas[2]`: `Noisy labels cap accuracy: the true weights score 0.74 on the 100 test pairs and about 0.82 over many. Accuracy on training pairs (0.82 for the fit) flatters the model.` Add the 0.82 to the L2 number script as a seeded simulation with a tolerance.

5. `l16-judges-and-many-benchmarks.json` | `screens[8].feedback.byKey.fine` | imprecise, minor | "three of 20 can easily be chance" overstates it. | With 20 independent benchmarks and no real change, three or more significant wins has chance $P(\mathrm{Bin}(20, 0.025) \ge 3) = 0.013$; counting significant changes either way, 0.075 (concepts script C15, note). One false win is likely (0.40), three are not. The trap itself (selective reporting hides the family) stands. | Replace the line with: `That is the trap: reporting only the benchmarks that improved. Without the 17 others no correction is possible, and one of the three may well be chance.`

6. `l8-dpo.json` | `screens[6].explain.text`, `screens[6].widget.options[1].why`, `screens[9].widget.options[1].why`; `review-2.json` | `items[9].widget.options[0].text` | imprecise, minor | "Drop them and nothing stops the policy drifting", "there is no leash", "the policy can drift as far as the pairs push it". Without the reference terms the loss still has a finite optimum. What is lost is the tie to the SFT model. | Derivation: without $\pi_{\text{ref}}$ the loss is $-\ln\sigma(\beta[\ln\pi(y_w) - \ln\pi(y_l)])$, whose optimum under Bradley-Terry labels is $\pi \propto e^{r/\beta}$: lesson 7's optimum with a uniform reference (an entropy bonus). Concepts script C7 confirms it from two starting points: $(0.087, 0.237, 0.644, 0.032)$ at $\beta = 1$, against $\pi^* = (0.147, 0.299, 0.541, 0.013)$. The graded keys (DPO needs the frozen reference; the optimum is no longer $\pi^*$) are right. | `l8 screens[6].explain.text`: `The reference log-ratios are where the KL penalty went. Drop them and the policy settles at $\pi \propto e^{r/\beta}$, whatever the SFT model said. Nothing then ties it to the reference.` `l8 screens[6].widget.options[1].why`: `The margin compares policy and reference on both answers. Without $\pi_{\text{ref}}$ nothing ties the policy to the SFT model.` `l8 screens[9].widget.options[1].why`: `Without the reference ratio nothing ties the policy to the SFT model.` `review-2 items[9].widget.options[0].text`: `The tie to the SFT model is gone: the pairs alone set the policy`.

7. `l16-judges-and-many-benchmarks.json` | `screens[11].prose`, `screens[11].explain.text` | imprecise, minor | "the best Sharpe ratio of 200 would average about 1.37" and "beats it about one time in nine" hold for independent strategies only. The screen says "noise" and drops "independent", which `screens[7]` states for checkpoints. | Concepts script C15: 200 independent noise strategies over 4 years give 1.37 and 1 in 9; with pairwise correlation 0.5 the best averages 0.97. A fund's 200 strategies usually share positions. The bound 1.63 holds under any dependence. | `screens[11].prose`, second sentence: `If the strategies were independent noise, the best Sharpe ratio of 200 would average about 1.37, under the bound $\sqrt{2\ln N}/\sqrt T$ (T in years).` `screens[11].explain.text`: `The bound gives 1.63; the best of 200 independent noise strategies beats it about one time in nine. Ten winners of 200 are the benchmarks a model card reports: ask for the 200.`

8. `l13-error-bars.json` | `screens[7]` (prose, option 0, hints 0 to 2, feedback, explain), `summary.trap` | imprecise, minor | A score of 0.841 on 500 questions cannot occur: $0.841 \times 500 = 420.5$. | 420 right is 0.840 and 421 is 0.842. The lesson's own point is that a score is a mean of 0/1 outcomes on $n$ questions. | In `screens[7]` and `summary.trap` replace `0.841` by `0.840`, `0.159` by `0.160` and `0.005` by `0.004`. Everything else on the screen stays true: $\sqrt{0.840 \times 0.160/500} = 0.0164$; the gap's standard error is $\sqrt{0.840 \times 0.160/500 + 0.836 \times 0.164/500} = 0.0233$; $0.004/0.0164 = 0.24$ is "under a third"; 0.0164 is "more than three times the gap". Update the L4 number script's literals to match.

9. `l1-base-or-assistant.json` | `screens[8].widget.options[2].why` | imprecise, minor | "Only three embedding rows are added" leaves out the head. | Lesson 2 `screens[3]` adds, per new id, a row of `wte`, a column of `head_w` and an entry of `head_b`: 195 numbers, of which 96 are embedding rows. The option's point (no layer is added) is right. | Replace with: `No layer is added: only three embedding rows and three head outputs, for the special markers of the next lesson.`

10. `l3-loss-masking.json` | `screens[6].explain.text`, `screens[8].explain.text`, `summary.ideas[1]` | imprecise, minor | "With 8 it is 2.05 whatever the question", "only the reply decides the loss", "a longer question never changes a reply's score". The reply's token losses are conditional on the question, so the masked loss does change with the question's content. Only its length drops out of the denominator. | $\ell_i = -\ln p_\theta(y_i \mid x, y_{<i})$ depends on $x$. Concepts script C2 (note): on the shipped fine-tuned weights the reply "I know Romeo." has masked loss 0.907 after "Who is Romeo?", 0.959 after "Who is Pistol?" and 1.165 after "Speak.", with the same 14 marked targets each time. | `screens[6].explain.text`: `With 19 in the denominator the same reply losses score 0.86, and a longer question would push it lower still. With 8 they give 2.05 however long the question is.` `screens[8].explain.text`: `The denominator counts the ones in the mask, so the question's length cannot change the average.` `summary.ideas[1]`: `The masked loss divides by the mask's sum, so the question's length never enters the average: 2.05, not 0.86.`

## Checked and passed (points an auditor would expect to fail)

- Conventions are stated where they first matter: nats throughout; $\mathrm{KL}(\pi\|\pi_{\text{ref}})$ with the direction named and the reverse offered as a slip; Elo's "expected score" with a draw at one half; the plug-in $\hat p(1-\hat p)/n$ for a score and $n - 1$ for $s_d$, each written on the screen that uses it; two-sided tests named; McNemar's uncorrected form written out before it is asked.
- Hypotheses kept: majority voting and the binomial sum need independent judges (stated, and the trap tests it); swap-and-average needs a slot bias that adds the same amount to the chance in both orders (stated; C10 shows a log-odds bias does not cancel exactly); Benjamini-Hochberg's guarantee is given for independent or positively dependent tests; Bonferroni for any dependence; the label-noise correction assumes one flip rate for every pair; DPO's optimum equals RLHF's "under Bradley-Terry labels".
- Finite sample against asymptotic: the Wald interval's failure near 1 is taught with Wilson's; the `sqrt(2 ln N)` figure is called a bound and the exact average for 20 independent scores (1.87) is given beside it; the reward-model fit is separated from sampling luck (0.02 of the 0.09 gap).
- Code that passes but teaches a wrong method: none found. The reward model is scored on held-out pairs; the SFT checkpoint is chosen on held-out conversations; `clustered_se` sums by cluster id, not by runs; `benjamini_hochberg` is the step-up rule; the REINFORCE toy puts the penalty inside the reward, which is an unbiased direction because $E[\nabla\ln\pi] = 0$.
- Explanations that reach the right number by wrong reasoning: none found.

## For a networked session (paper not reachable from the sandbox)

These rest on a paper's exact figure or wording. I recall each as stated in the content, and none is contradicted by anything I could derive, but the brief does not allow a pass from memory.

| file | path | figure | source to check |
|---|---|---|---|
| l1 | `screens[4].prose` | about 13,000 SFT prompts; 300 billion pretraining tokens | Ouyang et al. 2022, table 6; Brown et al. 2020, section 2.2 |
| l1 | `screens[4].explain.text` | LIMA fine-tuned on 1,000 examples | Zhou et al. 2023, abstract |
| l4 | `screens[6].explain.text` | SFT trained for 16 epochs, past the validation-loss minimum | Ouyang et al. 2022, section 3.5 |
| l6 | `screens[9].explain.text` | labellers ranked between 4 and 9 answers per prompt | Ouyang et al. 2022, section 3.5 |
| homework-3 | `items[2].widget.lines[6].why` | the RL stage of Constitutional AI keeps a KL penalty to a reference | Bai et al. 2022 (Constitutional AI), section 4, and the RLHF paper it follows |

## Engine and inbox bullets (for the main session to copy to `docs/BACKLOG-INBOX.md`)

- Validator: when a code widget's `how` says "Submit runs N hidden tests", N must equal `tests.length` (findings 2 and 3; both lines also name a test number above N).
- Validator or number-script lint: a stated score `p` "on n questions" should make `p * n` a whole number to the decimals shown (finding 8).

## Overlap with earlier reads

Read after the blind part was committed (1ada12a): `docs/reviews/review-post-train-12.md`, `review-post-train-3.md`, `review-post-train-4.md`, `docs/reviews/audit-post-train-1-4.md` (round 1, with its fix pass and fix-pass read), its ledger, `docs/reports/post-train-concepts.py` and the author reports. Earlier counts are taken from round 1's own overlap table (27 review-only, 15 audit-only, 1 both) plus the 2 findings of its fix-pass read: 45 distinct conceptual findings. "Both" needs the same defect, not only the same sentence.

| Level | This audit only | Earlier reads only | Both |
|---|---|---|---|
| 1 | 4 (findings 1, 2, 9, 10) | 13 | 0 |
| 2 | 3 (3, 4, 6) | 7 | 0 |
| 3 | 0 | 10 | 0 |
| 4 | 3 (5, 7, 8) | 15 | 0 |
| Total | 10 | 45 | 0 |

New `wrong` that no earlier read found: 3 (findings 1, 2 and 3), all `minor`. None was passed by an earlier read under a different reading: no earlier read has a row for the capitals sentence, and none counted the tests in a `how` line.

Against the convergence rule (at most one new `wrong` per three levels): by the letter this round is over the limit, three on four levels. The main session should weigh what the three are. Finding 1 is a false number in the feedback of a wrong option. Findings 2 and 3 are a miscounted test total in a `how` line, which round 1's overlap table would have left out as hygiene, not concept. Counting only finding 1, the round is within the rule. Serious findings this round: 0, against 3 in round 1.

Notes on the overlap:

- Every sentence an earlier read corrected was read here in its fixed form and is `correct` in this ledger: the direction of the input-mask shift (l3, review-1, homework-1), the tokeniser default (l2 quiz), the Elo "expected score" wording, "fixes can disturb one another" (l9), the gold-label caveat (l10), the swap-and-average condition (l11), the 83% reading of an interval (l13), "clean only from $n = 4$ up" (l15), Benjamini-Hochberg's dependence condition and the bound-against-average wording (l16), and the clustering caveat in homework-4.
- Finding 4 sits beside round 1's finding 7 (same screen pair, l6 `screens[5]` and `screens[6]`). Round 1 corrected how the 0.82 against 0.73 gap is explained. It left the 0.74 standing as "the ceiling", which is the defect here. Different defect, so not "both".
- Finding 7 is on text the round 1 fix pass wrote: its `screens[11]` sentences added the 1.37 average and "one time in nine", both of which need independence. Fix-pass text again, as the brief's fix-pass read warns.
- Round 1's ledger has rows that pass four of the sentences raised here as `correct`: l1 s8 o2 (finding 9, with the remark "rows is loose"), l3 s6 (finding 10, read as arithmetic on the denominator), l6 s5 (finding 4, "the labels set the ceiling") and l13 s7 (finding 8, read as arithmetic). All four are `imprecise` here, none `wrong`, so the rule's clause on a `wrong` passed under a different reading does not come into play. Its row for the DPO trap (finding 6) passes the key, which is right, and gives the explanation's wording no row. Its l1 s1 row covers the 0.76 to 0.80 figure, not the capitals sentence of finding 1.
- Round 1 and this round agree on the five `unverified` paper figures; none has been checked by a networked session yet.

## Fix pass

Fixer: session AO, Opus, branch `ao-audit-post-train-r2`. Each fix was established on its own basis before it was applied. Hidden tests, graded keys, slip values and wrong options are unchanged.

1. fixed. Own forward pass of the base weights (`gpt_ops_l2.forward_logits`, softmax over the 65-id `VOCAB`): the 26 capitals take 0.190, 0.228 and 0.221, the four shown 0.084, 0.093 and 0.078. `why` now reads as the audit proposed. L1 number script checks it by both forward passes (covers 26).
2. fixed. `len(tests) == 5` on l4 `screens[5].widget`, and the line itself describes test 5. "Submit runs 5 hidden tests."
3. fixed. `len(tests) == 7` on l8 `screens[5].widget`, and the line describes test 7. "Submit runs 7 hidden tests."
4. fixed. Derivation: with features standard normal, $\mathbf{w}\cdot(\mathbf{a}-\mathbf{b}) \sim N(0, 2\lVert\mathbf{w}\rVert^2 = 7)$, and the true weights' accuracy is $E[\sigma(|D|)] = 0.8188$ by quadrature; SE on 100 pairs 0.0385. Applied the audit's text to `screens[5].explain.text` and `summary.ideas[2]`. L2 number script adds the ceiling by quadrature and by 200,000 `make_pairs` draws (0.8173), and the SE.
5. fixed. $P(\mathrm{Bin}(20, 0.025) \ge 3) = 0.013$ and $P(\mathrm{Bin}(20, 0.05) \ge 3) = 0.076$, while one false win has chance 0.397 (SciPy). Applied the audit's line.
6. fixed. Derivation: with a uniform reference the DPO margin is $\beta(\ln\pi(y_w) - \ln\pi(y_l))$, the reference-free loss, and the population optimum under Bradley-Terry is $\pi \propto e^{r/\beta}$. Own run of `post_ops_l2.dpo_toy` on 4,000 pairs with reference $(0.25, 0.25, 0.25, 0.25)$ settles at $(0.087, 0.238, 0.644, 0.031)$ after 2,000 and 6,000 steps alike: finite, not $\pi^*$. Applied the audit's three `why` lines and review-2 option; l8 `screens[6].explain.text` adds the condition: "Under Bradley-Terry labels, drop them and the policy settles at $\pi \propto e^{r/\beta}$, whatever the SFT model said. Nothing then ties it to the reference, the leash lesson 7 kept."
7. fixed. Expected maximum of 200 independent normals 2.746, halved 1.37; $1 - \Phi(3.2552)^{200} = 0.107$. With equal correlation $\rho$ the maximum is $\sqrt\rho Z_0 + \sqrt{1-\rho}\max_i Z_i$, so at 0.5 it averages $0.707 \times 1.37 = 0.97$. The bound needs only the marginals. "independent" added in prose and explain as proposed.
8. fixed. $0.841 \times 500 = 420.5$. Now 0.840 (420 of 500): SE $\sqrt{0.840 \times 0.160/500} = 0.0164$, gap 0.004, $0.004/0.0164 = 0.24$, gap SE 0.0233. Prose, option, hints, feedback, explain and `summary.trap` changed as proposed; the canvas point moved to 0.84 and the interval to $0.840 \pm 1.96 \times 0.016395$ (0.8079 to 0.8721); option `big` now says "about four times the gap" (4.1). L4 number script rewritten for 0.840, the canvas and the whole-number check.
9. fixed. Own check of `post_ops_l1.resize_embeddings`: `wte` (65, 32) to (68, 32), `head_w` (32, 65) to (32, 68), `head_b` 65 to 68, matching l2 `screens[3]`. Applied the audit's line.
10. fixed. $\ell_i = -\ln p_\theta(y_i \mid x, y_{<i})$ depends on $x$; own run on the shipped SFT weights gives "I know Romeo." masked losses 0.907, 0.959 and 1.165 after three questions, 14 marked targets each. `screens[6].explain.text` as proposed. `screens[8].explain.text`: "The denominator counts the ones in the mask, so the question's length never enters it. The question still shapes each reply loss, as context." `summary.ideas[1]`: "... so the question's length never enters the denominator: 2.05, not 0.86." (The audit's "never enters the average" would keep a trace of the defect: a longer question also changes the context.)

Counts: 10 fixed, 0 disputed, 0 deferred. Graded answers changed: none.

Scripts: `post-train-concepts-r2.py` exit 0 (159 checks, 0 notes; the three C1 failures and the six NOTE lines are now checks of the corrected sentences); `post-train-concepts.py` exit 0 (65 checks). Number scripts L1 to L4 through `run-number-scripts.mjs` with the venv, strict: 4 of 4 passed (L1 321 checks, L2 207, L4 574).

Gates: validator 0 errors; voice scan 35: 0 explanations over three sentences, 0 sentences over 35 words; `grade-all --code --strict-feedback --jobs 1` 0 failures on all eight changed files; `same-course-reuse --all` lists nothing for post-train; playthrough of l1, l3, l4, l6, l8, l13, l16 and review-2 green with and without `--mobile`.

## Fix-pass read

Reader: session AO, Fable, fresh (audit above `## Fix pass` and earlier reviews not opened). Read: content strings of `be04a01` under `app/content/courses/post-train` (8 files, 28 changed JSON leaves). Every figure below is from my own venv run (one BLAS thread) or derivation, not the fixer's script.

Result: 28 rows, 28 `correct`, 0 `wrong`, 0 `imprecise`, 0 `misleading`, 0 `unverified`. No findings.

| # | File | JSON path | Claim (new text, short) | Verdict | Basis |
|---|---|---|---|---|---|
| 1 | l1-base-or-assistant | `screens[1].widget.options[1].why` | Four capitals shown under a tenth; all 26 about a fifth; blank line first | correct | Own `gpt_ops_l2.forward_logits` on the base weights, softmax over 65 ids, three prompts: W+A+H+T 0.0839, 0.0932, 0.0777; 26 capitals 0.1900, 0.2282, 0.2205; new line 0.7992, 0.7611, 0.7681 (bars match). |
| 2 | l1-base-or-assistant | `screens[8].widget.options[2].why` | No layer added: three embedding rows and three head outputs | correct | `post_ops_l1.resize_embeddings`: only `wte` (65,32) to (68,32), `head_w` (32,65) to (32,68), `head_b` 65 to 68 change; key set and `wpe` unchanged. |
| 3 | l3-loss-masking | `screens[6].explain.text` | Same reply losses over 19 give 0.86, lower with a longer question; over 8 give 2.05 however long the question | correct | $16.4/19 = 0.863$, $16.4/8 = 2.05$; the sentence now holds the reply losses fixed, so only the denominator moves. |
| 4 | l3-loss-masking | `screens[8].explain.text` | Question's length never enters the denominator; question still shapes each reply loss as context | correct | Denominator is $\sum_i m_i$, with $m_i = 1$ only on assistant targets and END. $\ell_i = -\ln p_\theta(y_i \mid x, y_{<i})$ (Goodfellow et al. 10.2, conditional sequence models). Own run on the shipped SFT weights: reply "I know Romeo." after three questions has mask sum 14 each and masked loss 0.914, 1.268, 2.235. |
| 5 | l3-loss-masking | `summary.ideas[1]` | Divides by the mask's sum, so the question's length never enters the denominator: 2.05, not 0.86 | correct | As rows 3 and 4. |
| 6 | l4-a-fine-tuning-run | `screens[5].widget.how` | Submit runs 5 hidden tests | correct | `len(tests) == 5`; the five calls match the line's description (losses seed 2; `< 2.1` seeds 0 and 1; length; held-out loss seed 2). A scan of every `how` with "runs N hidden" in the course finds no other mismatch. |
| 7 | l8-dpo | `screens[5].widget.how` | Submit runs 7 hidden tests | correct | `len(tests) == 7`; calls match the description, test 7 is test 3 with $\beta = 0.5$. |
| 8 | l6-a-reward-model | `screens[5].explain.text` | Over many pairs the true weights score about 0.82, the ceiling | correct | $D = \mathbf{w}\cdot(\mathbf{a}-\mathbf{b}) \sim N(0, 7)$ for $\mathbf{w} = (1.5, 0.5, -1)$; the sign of $D$ is the Bayes rule against Bradley-Terry labels (Bishop PRML 1.5.1), accuracy $E[\sigma(\lvert D\rvert)] = 0.8188$ by quadrature and 0.8188 by my own 2,000,000 simulated pairs. |
| 9 | l6-a-reward-model | `screens[5].explain.text` | On these 100 they score 0.74, a draw with standard error 0.04 | correct | `reward_accuracy(w_true, test) = 0.74`; $\sqrt{0.8188 \times 0.1812/100} = 0.0385$. (0.74 is 2.0 SE low, chance 0.03 of a draw that low; the line claims no more than the SE.) |
| 10 | l6-a-reward-model | `summary.ideas[2]` | True weights 0.74 on the 100 test pairs, about 0.82 over many; training accuracy (0.82 for the fit) flatters | correct | Rows 8 and 9. Fit trains at 0.82, true weights score 0.803 on the same pairs, and the fit's accuracy over 2,000,000 fresh pairs is 0.8165: the training figure is above both, as `screens` prose already says ("0.02 here"). |
| 11 | l8-dpo | `screens[6].explain.text` | Under Bradley-Terry labels, without the reference terms the policy settles at $\pi \propto e^{r/\beta}$, whatever the SFT model said | correct | Derivation: the expected reference-free loss is minimised where $\sigma(\beta(\ln\pi_i - \ln\pi_j)) = \sigma(r_i - r_j)$ for every pair, so $\ln \pi_i = r_i/\beta + c$; the loss is convex in the logits, so the start does not matter (Rafailov et al. 2023, section 4, with $\pi_{\text{ref}}$ uniform). Own gradient descent on the expected loss from start $(0.4, 0.3, 0.2, 0.1)$: $\beta = 1$ gives $(0.0871, 0.2369, 0.6439, 0.0321)$, $\beta = 0.5$ gives $(0.0158, 0.1171, 0.8650, 0.0021)$, each equal to $e^{r/\beta}$ normalised to 4 places. `dpo_toy` on 4,000 pairs: uniform reference $(0.087, 0.238, 0.644, 0.031)$; with the reference $(0.146, 0.300, 0.540, 0.013)$ against $\pi^* = (0.147, 0.299, 0.541, 0.013)$. The condition is needed and is stated: with one-sided labels the margin grows without limit. |
| 12 | l8-dpo | `screens[6].explain.text` | Nothing then ties it to the reference, the leash lesson 7 kept | correct | Row 11: the limit has no $\pi_{\text{ref}}$ factor, against $\pi^* \propto \pi_{\text{ref}} e^{r/\beta}$. |
| 13 | l8-dpo | `screens[6].widget.options[1].why` | Without $\pi_{\text{ref}}$ nothing ties the policy to the SFT model | correct | Row 11. |
| 14 | l8-dpo | `screens[9].widget.options[1].why` | Same line | correct | Row 11. |
| 15 | review-2 | `items[9].widget.options[0].text` | The tie to the SFT model is gone: the pairs alone set the policy | correct | Row 11; agrees with the item's `explain` ("the optimum is no longer $\pi^*$"). |
| 16 | l13-error-bars | `screens[7].prose`, `canvas.state.points[0].x` | New model 0.840, old 0.836, 500 questions each | correct | $0.840 \times 500 = 420$ and $0.836 \times 500 = 418$, whole counts; point at 0.84. |
| 17 | l13-error-bars | `screens[7].hints[0..1]`, `explain.text` | $\sqrt{0.840 \times 0.160/500} = 0.0164$ | correct | 0.016395 (Casella and Berger 10.3, binomial proportion). |
| 18 | l13-error-bars | `screens[7].widget.options[0].text`, `feedback.correct` | Gap 0.004 is under a third of one score's standard error | correct | $0.004/0.016395 = 0.244$. |
| 19 | l13-error-bars | `screens[7].widget.options[2].why` | Standard error 0.0164, about four times the gap | correct | $0.016395/0.004 = 4.10$. |
| 20 | l13-error-bars | `screens[7].explain.text` | Gap's own standard error about 0.023; a ranking by 0.004 is noise | correct | Independent samples: $\sqrt{0.016395^2 + 0.016559^2} = 0.0233$; gap is 0.17 of it. |
| 21 | l13-error-bars | `screens[7].feedback.byKey.better`, `hints[2]` | Gap 0.004; each score moves by about 0.016 | correct | Rows 17 and 18. |
| 22 | l13-error-bars | `screens[7].explain.canvas.intervals[0]` | 0.80787 to 0.87213 | correct | $0.840 \pm 1.96 \times 0.016395$; the old model's interval (unchanged) is $0.836 \pm 1.96 \times 0.016559$. |
| 23 | l13-error-bars | `summary.trap` | 0.840 against 0.836 on 500 questions is noise | correct | Rows 18 and 20. No "0.841" or "gap, 0.005" is left anywhere in the course or exams (grep). |
| 24 | l16-judges-and-many-benchmarks | `screens[8].feedback.byKey.fine` | One of the three may well be chance | correct | 20 true nulls: at least one false win has chance $1 - 0.975^{20} = 0.397$ (one side of a 5% test) or $1 - 0.95^{20} = 0.642$; three or more only 0.013 or 0.076, so the old "three of 20 can easily be chance" was the overstatement. |
| 25 | l16-judges-and-many-benchmarks | `screens[11].prose` | If the strategies were independent noise, the best Sharpe of 200 averages about 1.37 | correct | $E[\max$ of 200 iid $N(0,1)] = 2.7460$ by quadrature of the order-statistic density; annual Sharpe estimate has SE $1/\sqrt T = 0.5$, so 1.373. Independence is needed for the mean (equal correlation lowers it); the bound itself needs only the marginals (Bailey and Lopez de Prado 2014 use the same independent case). |
| 26 | l16-judges-and-many-benchmarks | `screens[11].prose` | 1.37 is under the bound $\sqrt{2\ln N}/\sqrt T$ | correct | $3.2552/2 = 1.628 > 1.373$. |
| 27 | l16-judges-and-many-benchmarks | `screens[11].explain.text` | Best of 200 independent noise strategies beats 1.63 about one time in nine | correct | $1 - \Phi(3.2552)^{200} = 0.1071$, one in 9.3; the product form needs independence, now stated. |
| 28 | l1, l3, l8, review-2 | unchanged neighbours of the edits | Changed lines agree with the keys, options and feedback beside them | correct | Read each edited screen whole: no key, slip or wrong option contradicts the new text ("KL leash" lines in l8 and review-2 still match row 12). |

Findings: none (0 serious, 0 minor). Nothing goes back to the fixer; this read adds no `wrong` to round 2's count.

Scripts: reader's own check script (forward passes, quadrature, 2,000,000-pair simulation, expected-loss gradient descent, test-count scan), venv, exit 0. Scratch only, not committed.
