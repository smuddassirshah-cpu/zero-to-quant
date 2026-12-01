# Concept audit (blind): nn-train L1 to L4

Auditor: Fable reader, 1 Dec 2026, session AO, worktree branch `ao-audit-nn-train` at `47d9ab0`. Scope: every file in `app/content/courses/nn-train/` (`l1` to `l16`, `review-1` to `review-4`, `homework-1` to `homework-4` with the four performance tasks, `problems-1` to `problems-4`) and `app/content/data/ai/nn-train-seeds.json`. Stage 2, topic 2.7, strand `ai`, full ledger depth.

Blind rule kept: the ledger, the findings below and the concepts script were written and committed before `docs/reviews/review-nn-train.md`, `docs/reviews/review-nn-train-4.md` or any `docs/reports/nn-train-L*.md` or `nn-train-*-perf.md` file was opened. The four number scripts were run through the runner; one was grepped for the double-descent parameters and none was read otherwise.

## Result

- Ledger: `docs/reports/audit-nn-train-1-4-ledger.md`, 215 rows: 203 correct, 9 imprecise, 1 misleading, 2 unverified, 0 wrong. A row groups the hints, feedback and slips of a screen with its key where they state one claim; every line was read and judged.
- Findings: 10. 0 `wrong`, 9 `imprecise`, 1 `misleading`. 3 `serious`, 7 `minor`.
- No definition, update rule, derivation or code solution is wrong. The three serious findings are a justification that does not support the rule it introduces (linear scaling), a claim about where the double-descent peak sits that is false for the model the lesson fits, and a graded key that is right only if the error shrinks by exactly the asymptotic rate each step.

## Method

- `docs/reports/nn-train-concepts.py`, 68 checks, venv Python, one BLAS thread. 64 pass; 4 are written as the content's own claim and fail because the claim does not hold (Findings 2, 3, 6, 7), so the script exits 1 until those are fixed. It covers: the sd and bias of a minibatch mean; the SGD band against the step and against (step, batch) pairs; step and cosine decay over 400 seeds; the heavy ball on the lesson's bowl (best beta at a fixed step, the optimal pair against a grid of spectral radii, the lag behind rate^k, the steps the iterates need at kappa = 19); Adam's correction factors and scale invariance; the ten-layer sigmoid gradient norms; variance through linear and ReLU layers over 200 seeds; the batch-norm and layer-norm backward formulas against central differences; decayed descent against ridge; Adam with the penalty in the loss against AdamW over 4,000 steps; early stopping against ridge along the whole path; inverted dropout's mean and its p = 1 case; double descent over 60 seeds at three noise levels, with and without ridge; descent from zero against the pseudoinverse; every level 4 statistic recomputed from the shipped runs with SciPy; the size, coverage and power of the paired test against Welch on runs that share seed noise (20,000 replications); the family-wise error with a shared baseline; the seeds needed by the noncentral t.
- All 32 Python code widgets were run with `node tools/grade-all.mjs --file <path> --code --local-cdn <pkgs>`: every solution passes, every starter fails, every mutant fails its named test.
- Every hand computation, table key, `wrong[]` value and slip feedback was recomputed. Each slip value is the named wrong method and none equals a valid alternative answer. Numeric keys that depend on unrounded figures (l16 `screens[2]`, `[5]`, `[8]`; problems-4 `items[0]`) accept the answer from the rounded figures on screen; tolerances were checked.
- Conventions checked and found stated where they first matter: sample sd with n - 1 across seeds (l13 `screens[2]`); batch-norm and layer-norm variance over N and D (l7 `screens[1]`, l8 `screens[1]`); ReLU slope 0 at 0 (l5 `screens[4]`); the penalty as (lambda/2) norm squared (l9 `screens[0]`); the ablation effect as without minus full (l14 `screens[2]`); the interaction as A's effect with B on minus with B off (l14 `screens[8]`); two-sided tests (l16).

Claims that pass but deserve a note:

- l7 `screens[3]`: the running variance averages the batch variance divided by N. Ioffe and Szegedy's Algorithm 2 and PyTorch feed the running estimate the N - 1 variance; Keras uses N. The lesson states its own convention, so the row is correct.
- l3 `summary.ideas[1]`: "3.16 to 6.53 times too big". The factor peaks at 6.58 at step 12; 6.53 is the step 10 value on screen. Immaterial.
- l6 `screens[3]` to homework-2 `items[2]`: the homework states correctly that ReLU halves the second moment and that Var(h) is smaller still. Finding 5 is the one lesson line that blurs this.
- l3 `screens[8].widget.mutants[3].symptom` says "a rate ten times too small" for 0.2 against 0.5. The page ignores the field (AUTHORING line 1311), so it is not a finding; correct it when the file is next edited.

Unverified, for a networked session (the sandbox cannot reach these):

- l1 `screens[7]`, homework-1 `items[4]`: that the linear scaling rule is used "after a warm-up and only up to a limit" (Goyal et al. 2017). No figure is quoted.
- l15 `screens[4]`, `summary.ideas[1]`: that the four steps (data, overfit one small batch, regularise, tune) are steps of Karpathy's recipe in that order. From memory they are, with one liberty: the recipe's own "overfit" step is about a model large enough to fit the training set, and overfitting one batch is a check inside its second step.

## Findings

1. `l1-noisy-steps.json` | `screens[7].prose` | misleading, serious | The prose says "The noise a step adds to the weights is about $\eta \cdot \sigma/\sqrt{B}$, so the step size and the batch size set it together", then introduces the linear scaling rule. Holding $\eta\sigma/\sqrt B$ fixed gives the square-root rule, which `feedback.byKey.sqrt` on the same screen calls "another rule". A learner who checks finds that batch 8 times larger with a step 8 times larger raises the stated noise by $\sqrt 8$, and the screen gives no way to resolve it. | The quantity the linear rule holds fixed is the band of `screens[4]`: the stationary excess goes as $\eta\sigma^2/B$ (per-step variance $\eta^2\sigma^2/B$ balanced against a pull that scales with $\eta$). Script check "l1 s[7]": band 0.00085 at (0.02, batch 4), 0.00087 at (0.08, batch 16), 0.00043 at the square-root pair (0.04, batch 16). Goyal et al. 2017 section 2.1 argues the rule from k small steps matching one large one, the same $\eta/B$. | Replace the first sentence of `screens[7].prose` with: "The band of the fifth screen grows with the step and shrinks with the batch: its height goes as $\eta\sigma^2/B$. So the step size and the batch size set it together." Replace "grows $\eta$ in proportion to $B$, after a warm-up and only up to a limit" with "keeps $\eta/B$ fixed by growing $\eta$ in proportion to $B$, after a warm-up and only up to a limit". The key, slips and explain stand.

2. `l12-double-descent.json` | `screens[2].explain.text`, `screens[4].widget.options[0].text`, `screens[7].widget.options[1].why`, `screens[7].explain.text`, `summary.trap` | imprecise, serious | Five lines say the peak "moves with the noise" (`summary.trap`: "The peak at $p = n$ is real and moves with the noise", which contradicts itself). For minimum-norm least squares, the model this lesson fits, the peak sits at $p = n$ at every noise level; the noise sets its height. What does move is the worst point of one seed's curve on a grid of $p$. | Script check "FINDING l12": median test error over 60 seeds peaks at $p = 40$ for noise sd 0.1, 0.5 and 2.0, with heights 6.5, 24 and 447; on single seeds the worst grid point ranges from 36 to 46. Theory: Hastie, Montanari, Rosset and Tibshirani 2022, section 3 (variance term diverges at $p/n = 1$ in proportion to the noise variance). For deep nets the threshold does move with label noise and data size, which is why homework-3 `items[5]` is left as it is. | `screens[2].explain.text`, last sentence: "The peak grows with the noise and shrinks with the penalty." `screens[4].widget.options[0].text`: "The peak is real, and noise makes it taller; a penalty stays the safer default". `screens[7].widget.options[1].why`: "Fine on average past the peak, but near $p = n$ it swings wildly, and the peak grows with the noise." `screens[7].explain.text`, first sentence: "The minimum-norm fit can be good past the peak but is dangerous near it, and on one data set the worst $p$ can sit a little either side of $n$." `summary.trap`: "The peak at $p = n$ is real and grows with the noise: a penalty is still the safe default."

3. `l2-momentum.json` | `screens[8].question`, `screens[8].feedback.correct`, `screens[8].explain.text` | imprecise, serious | The key 15 (tolerance 0) is $\lceil \ln 1000/\ln(1/\rho)\rceil$, which is right only if the error shrinks by exactly $\rho$ each step. `screens[3]` of the same lesson says the iterates lag $\rho^k$ by a factor that grows like the step count, and the explain here states "The heavy ball's rate 0.6268 needs 15 steps, a quarter of plain descent's 66" as what the method does. | Script check "FINDING l2 s[8]": the best heavy ball at $\kappa = 19$ from 200 random starts needs 20 to 23 steps (median 22) before the error stays below a thousandth; plain descent needs 66. Cause: at the optimal pair both modes have a repeated eigenvalue, so the error is $(a + bk)\rho^k$ (Polyak 1964; Goh 2017). problems-1 `items[0].parts[3]` already words its question correctly ("The error shrinks by a factor of 0.6 each step"). | `screens[8].question`: "Suppose the error shrank by exactly the best heavy ball's rate, $(\sqrt\kappa - 1)/(\sqrt\kappa + 1)$, each step. How many steps would cut it a thousandfold?" `screens[8].feedback.correct`: "$\rho = 0.6268$ and $6.908/0.4671 = 14.79$, so 15 steps at that rate, against 66." `screens[8].explain.text`: "At the rate 0.6268, 15 steps would do it. The real iterates carry the extra factor of the fourth screen and need about 22, still a third of plain descent's 66. That is why momentum is the cheap fix for correlated features, before any second-order method."

4. `l1-noisy-steps.json` | `screens[4].explain.text` | imprecise, minor | "Each step adds noise in proportion to $\eta$. The mean excess goes 0.0022 to 0.0045 ..." The premise does not give the conclusion: noise in the weights in proportion to $\eta$ would make the excess loss, which is quadratic in the weight error, grow with $\eta^2$. The right number is reached by an incomplete reason. | Stationary variance of the weights is proportional to $\eta$, not $\eta^2$, because the pull back to the minimum also scales with $\eta$; script check "l1 s[4]" (0.0011, 0.0023, 0.0049 over 200 seeds). | Replace the first sentence with: "A larger step throws the weights further each time but also pulls them back faster, and the two leave a band whose height grows in proportion to $\eta$."

5. `l6-initialisation.json` | `screens[3].feedback.correct` | imprecise, minor | "ReLU layers at that sd keep their sd near 1 (1.05 at layer 10)". He initialisation keeps the second moment $E[h^2]$ steady, not the sd; the sd of the outputs then sits near $\sqrt{1 - 1/\pi} = 0.83$, and at width 100 it wanders by about 0.19 across seeds. 1.05 is one draw. | Script line "INFO l6 s[3]": mean 0.80 over 200 seeds, sd 0.19. homework-2 `items[2].widget.lines[5].why` states the distinction correctly. | Replace with: "$\sqrt{0.02} = 0.1414$. ReLU layers at that sd keep their second moment steady, so the outputs' sd stays of order 1 (1.05 at layer 10 on this seed), where sd 0.1 fades to 0.033."

6. `l9-weight-decay.json` | `quiz[1].explain.text` | imprecise, minor | "A constant at the training mean scores about the variance of the targets (0.5183) plus the gap between the two means: 0.5702." The excess is the squared gap. The gap between the means is 0.228; its square is 0.0519. | $E[(y - c)^2] = \operatorname{Var}(y) + (c - \bar y)^2$; script check "FINDING l9 q[1]". | Replace the first sentence with: "A constant at the training mean scores the variance of the validation targets (0.5183) plus the squared gap between the two means (0.0519): 0.5702."

7. `l11-dropout.json` | `quiz[2].explain.text`, `quiz[2].feedback.correct` | imprecise, minor | "With $p = 1$ every mask entry is 0 and the scale is $1/0$, so the layer passes nothing." In the lesson's own mask, `(rng.random(x.shape) >= p) / (1 - p)`, every entry is $0/0$, which NumPy returns as `nan` (l3 `screens[6]` says so of $0/0$). The layer passes `nan`, which then spreads through the net. The keyed option ("Every unit is dropped: no signal passes") stands. | Script check "FINDING l11 q[2]". | `quiz[2].explain.text`: "With $p = 1$ every unit is dropped and the scale $1/(1 - p)$ divides by 0. Our mask then holds $0/0$, which NumPy returns as `nan`, so no signal passes. Rates are kept well below 1." `quiz[2].feedback.correct`: "$p = 1$ drops everything and divides by 0: no signal, and `nan` in code."

8. `l16-paired-seeds.json` | `screens[6].explain.text` | imprecise, minor | "Tests against one shared baseline are not quite independent, so the true chance is a little lower." The direction is right; the size is not. Twenty differences from one baseline correlate at about 0.5 when every set-up is equally noisy, and the chance of any false win falls from 64% to about 45%. | Script line "INFO l16 s[6]": 0.448 over 20,000 replications of twenty paired tests on ten seeds. | Replace the second sentence with: "Tests against one shared baseline rise and fall together, so the true chance is lower: about 45% when every set-up is equally noisy."

9. `l1-noisy-steps.json` | `screens[6].widget.options[2].why` | imprecise, minor | "The same rows give batch 8 thirteen times the steps." The screen's own counts are 50 steps against 4, a ratio of 12.5. Thirteen is the steps per epoch at batch 32 on `screens[3]`. | $400/8 = 50$, $\lceil 400/128\rceil = 4$. | Replace with: "The same rows give batch 8 over twelve times the steps: 50 against 4."

10. `l10-early-stopping.json` | `screens[3].feedback.byKey.p3` (slip 7) | imprecise, minor | "That is where patience 3 stops, after finding 0.18 at evaluation 5." With patience 3 the rule has not fired at evaluation 7, which is only two past the best; the list ends there. | Traced with the lesson's `early_stop`: it returns `(7, 5)` from the fall-through line, not from the patience test. | Replace with: "That is the last evaluation. Patience 3 finds 0.18 at evaluation 5 and is still waiting when the list ends."

## Gates run

- Validator: `node tools/validate.mjs`, 0 errors.
- Number scripts through the runner with the venv: `nn-train-L1-numbers`, `-L2-`, `-L3-`, `-L4-`, each exit 0.
- `node tools/grade-all.mjs --file <path> --code --local-cdn <pkgs>` on all 28 content files: exit 0 on every file, 32 Python code widgets run, 0 failures.
- Concepts script: `OMP_NUM_THREADS=1 <venv>/python docs/reports/nn-train-concepts.py`, exit 1 with 4 failing checks, each a finding above (2, 3, 6, 7). It exits 0 once those four lines are corrected and the four `FINDING` checks are rewritten as the corrected claims.
- Playthrough: not run. This audit edits no content and the reader chain runs no browser (CLAUDE.md protocol 5).

## Inbox bullets

- None for the engine. One for the fix pass: when Findings 2, 3, 6 and 7 are applied, turn the four `FINDING` checks at the end of `docs/reports/nn-train-concepts.py` into checks of the corrected sentences so the script exits 0.

## Overlap with the earlier reviews

Read after the commit `065c64a`: `docs/reviews/review-nn-train.md` (levels 1 to 3, with its fix pass) and `docs/reviews/review-nn-train-4.md` (level 4, with its fix pass). Both were applied before this audit, so this audit read the fixed text. "Conceptual" below leaves out their findings on hidden tests, slip bands, number-script coverage, module hardening and worked arithmetic.

| Conceptual findings | Count | Which |
|---|---|---|
| This audit only | 8 | Findings 1, 2, 3, 4, 6, 7, 9, 10 |
| Both | 2 | Finding 5 (the earlier review's "ReLU halves the variance" in l6; its fix corrected the prose, summary and problems-2 and left this feedback line). Finding 8 (the earlier review's l16 `screens[6]` independence note; the sentence "a little lower" is that review's own proposed text, applied by its fix pass) |
| Earlier reviews only | 17 | Levels 1 to 3 (7): l4 `screens[6]` trap explain (error); l5 dead units "no step can revive"; l5 `screens[0]` layer-1 factor; l7 `screens[2]` "exactly"; l7 `screens[7]` $\sigma$ against $s$; l4 `screens[4]` step counting; `adamw_step` decaying biases against the lesson. Level 4 (10): l14 `screens[4]` interaction sign (error); l14 `screens[7]` two sign conventions; l14 ranking on noise; l16 `screens[10]` power at 7 seeds; l16 `screens[11]` seed-only interval; l16 "on these seeds" reading of the interval; problems-4 `items[2].parts[3]` key against prose; l15 Karpathy "four steps"; l15 `screens[3]` "as much as"; l15 `screens[6]` prose against key |

Reading of the counts. All 17 earlier-only findings were fixed before this read, and the ledger rows that cover the fixed lines are `correct`, so each fix holds. Of this audit's ten, eight were on text the earlier reviews passed (the earlier review lists "15 and 66" and the double-descent hedging among its sound claims), and both "both" items are residue of an earlier fix: one line the fix missed and one sentence the fix wrote. That is the pattern the fix-pass read exists for.

New `wrong` findings that no earlier read found: 0 in four levels. The course meets the convergence count; it closes after the fix pass for the ten findings above and its fix-pass read.

## Fix pass

Fixer: Opus, session AO, worktree branch `ao-audit-nn-train`. Each basis below is my own, from a derivation or a venv run (`scratchpad/fixnn/indep.py`, one BLAS thread, seeds and set-ups separate from the auditor's), before the text was written.

Status: fixed 10, disputed 0, deferred 0. Graded keys changed: none (l2 `screens[8]` keeps 15; its question now asks for the count at exactly the rate). Hidden tests unchanged; no test added.

1. l1 `screens[7].prose`: fixed as proposed, plus one clause in `feedback.byKey.sqrt` ("holds each step's own noise, $\eta\sigma/\sqrt B$, fixed") so the learner's check resolves on the same screen. Basis: for $w_{t+1} = w_t - \eta(hw_t + \xi_t)$ with $\operatorname{Var}\xi = \sigma^2/B$ the stationary variance is $\eta\sigma^2/(hB(2 - \eta h))$, so the excess loss goes as $\eta\sigma^2/B$; simulated 0.00124 at (0.02, 4), 0.00128 at (0.08, 16), 0.00063 at the square-root pair (0.04, 16). Goyal et al. 2017 section 2.1 (k small steps against one large one) gives the same $\eta/B$.
2. l12, all five lines: fixed. `screens[2].explain`, `screens[4]` option `peak`, `screens[7]` option why, `screens[7].explain` and `summary.trap` now say the peak sits at $p = n$ and grows with the noise. In `screens[7].explain` the next sentence's "it" lost its referent, so it reads "Ridge kept the error low at every $p$ in our runs" (as `feedback.correct` says). Basis: the noise term of minimum-norm least squares is $\sigma^2\operatorname{tr}((F^\top F)^{+})$, which by the inverse-Wishart moments is $\sigma^2 p/(n - p - 1)$ below $n$ and $\sigma^2 n/(p - n - 1)$ above, diverging at $p = n$ in proportion to $\sigma^2$; simulated on a Gaussian design with $n = 40$, the median curve peaks at $p = 40$ for noise sd 0.1, 0.5 and 2.0. homework-3 `items[5]` (deep nets) left as the audit says.
3. l2 `screens[8]`: fixed as proposed (question, `feedback.correct`, `explain`); key 15 and slips 66 and 14 stand. Basis: at the optimal pair the iteration matrix has a double eigenvalue $\rho$ in each mode, so the error is $(a + bk)\rho^k$ (Polyak 1964); 300 random starts at $\kappa = 19$ need 20 to 23 steps, median 22; plain descent at $2/(\lambda_{\min} + \lambda_{\max})$ shrinks both modes by exactly 0.9, so 66 holds for its iterates. `nn-train-L1-numbers.py` now recomputes 22 from the iterates, checks the 66 for plain descent's iterates and "a third"; the old "a quarter" literal is gone.
4. l1 `screens[4].explain`: fixed as proposed. Basis: same recurrence as 1; the variance is linear in $\eta$ because the restoring factor $1 - (1 - \eta h)^2 \approx 2\eta h$ also scales with $\eta$.
5. l6 `screens[3].feedback.correct`: fixed as proposed. Basis: He keeps $E[h^2]$ steady; for $z \sim N(0, 2)$ after the ReLU the sd is $\sqrt{1 - 1/\pi} = 0.83$; simulated mean 0.80, sd 0.20 over 200 seeds of ten width-100 layers.
6. l9 `quiz[1].explain`: fixed as proposed. Basis: $E[(y - c)^2] = \operatorname{Var}(y) + (\bar y - c)^2$; from the shipped data the net's constant equals the training mean to 5 places and the squared gap is 0.05194 (gap 0.2279), so "about" was dropped. `nn-train-L3-numbers.py` now checks 0.5702 = 0.5183 + 0.0519 from the data.
7. l11 `quiz[2]`: fixed as proposed (`explain`, `feedback.correct`). Basis: venv, `(rng.random(4) >= 1.0) / (1 - 1.0)` is `[nan nan nan nan]` and so is `x * mask`.
8. l16 `screens[6].explain`: fixed as proposed. Basis: differences from one baseline with equal run noise correlate at $1/2$; twenty paired $t$ tests on ten seeds give any false win 0.442 (my seeds) and 0.446 (`nn-train-L4-numbers.py`, now a check), against 0.642 independent.
9. l1 `screens[6]` option `equal` why: fixed as proposed. Basis: $400/8 = 50$, $\lceil 400/128\rceil = 4$, ratio 12.5.
10. l10 `screens[3].feedback.byKey.p3`: fixed as proposed. Basis: traced the losses with patience 3: new bests at 4 and 5, two worse after, the list ends at 7 with the rule unfired.

Also, so that `grade-all --code --strict-feedback` passes for every changed file: the ten code widgets in these eight files had no `byKey["test-N"]` lines (ENGINE-BACKLOG 1269). I added 28, one per test a recorded mutant first fails, each naming that mutant's mistake from the model solution and the screen's spec. Tests and mutants unchanged.

Concepts script: the four `FINDING` checks are now `FIXED` checks of the corrected sentences, plus one for the 45% of item 8; exit 0, 0 failing.

Gates: concepts script exit 0; `run-number-scripts --only nn-train-L1` to `-L4` with `ZQ_NUMBERS_STRICT=1`, all pass; `grade-all --file <path> --code --strict-feedback` 0 failures on all eight changed files; voice scan at 35: 0 over, 0 explanations over three sentences; validator 0 errors; `same-course-reuse --all` nothing for nn-train; playthrough of the eight changed lessons green with and without `--mobile`.

## Fix-pass read

Reader: Fable, session AO, blind to the audit above `## Fix pass` and to earlier reviews. Read: `git show 9819e57 -- app/content/courses/nn-train` (8 files). Basis runs: venv Python, one BLAS thread, my own scripts (`scratchpad/fpr/sim.py` for the simulations, `scratchpad/fpr/mut.py` for the mutants; seeds and set-ups are mine, not the fixer's).

Result: 46 rows (18 changed content strings, 28 new `byKey["test-N"]` lines): 43 correct, 3 imprecise, 0 wrong, 0 misleading, 0 unverified. Findings: 3, all imprecise and minor. Nothing goes back to the fixer under the convergence rule.

### Ledger: changed content strings

| # | file | JSON path | claim (short) | verdict | basis |
|---|---|---|---|---|---|
| 1 | l1 | `screens[4].explain` | a larger step throws further and pulls back faster; band height in proportion to $\eta$ | correct | Derivation: $w' = w - \eta(hw + \xi)$ gives stationary variance $\eta\sigma^2/(hB(2 - \eta h))$, linear in $\eta$ for small $\eta h$. Sim on the lesson's problem (rng 7, batch 8, 55,000 steps): 0.00105, 0.00220, 0.00482, 0.01167 at 0.05 to 0.4; the 0.1 to 0.2 ratio is 2.2 on my seed, 2.0 in the lesson. The last doubling is 2.4, the $2 - \eta h$ term, and the option says "roughly". |
| 2 | l1 | `screens[6]` option `equal` why | "over twelve times the steps: 50 against 4" | correct | $400/8 = 50$, $\lceil 400/128\rceil = 4$, ratio 12.5; 400 rows is stated on `screens[3]`. |
| 3 | l1 | `screens[7].prose` | band height goes as $\eta\sigma^2/B$; linear scaling rule keeps $\eta/B$ fixed | correct | Same derivation as row 1 (excess loss $\tfrac12 h\operatorname{Var}(w) \propto \eta\sigma^2/B$); $\sigma$ is defined on `screens[1]`. Sim, same problem: (0.02, 4) 0.00082 and (0.08, 16) 0.00084; (0.05, 32) 0.00026 and (0.4, 256) 0.00032, the 24% excess being the $2 - \eta h$ term that "only up to a limit" and the explain cover. Rule as in Goyal et al. 2017, section 2.1 (paper not reachable here; the rule's statement is standard, and the argument in the prose rests on the derivation, not the paper). |
| 4 | l1 | `screens[7].feedback.byKey.sqrt` | $\sqrt 8$ holds each step's own noise $\eta\sigma/\sqrt B$ fixed; "another rule some use" | correct | $\sqrt 8\,\eta\,\sigma/\sqrt{8B} = \eta\sigma/\sqrt B$. Under it the band shrinks by $1/\sqrt 8 = 0.354$: sim 0.000097 at (0.1414, 256) against 0.000259 at (0.05, 32), ratio 0.37. Square-root scaling is in use (Krizhevsky 2014; Hoffer et al. 2017), so the slip line is right not to call it an error. |
| 5 | l10 | `screens[3].feedback.byKey.p3` | 7 is the last evaluation; patience 3 finds 0.18 at 5 and is still waiting | correct | Traced with the model `early_stop`: bests at 0, 1, 4, 5; evaluations 6 and 7 are two without a best, fewer than 3; hidden test 3 expects `(7, 5)`. |
| 6 | l11 | `quiz[2].feedback.correct` | $p = 1$: no signal, `nan` in code | correct | Venv: `(rng.random(4) >= 1.0) / (1 - 1.0)` is `[nan nan nan nan]`, and so is `x * mask`. |
| 7 | l11 | `quiz[2].explain` | mask holds $0/0$, NumPy returns `nan` | correct | Same run; the model solution builds the mask as an array over a float, so NumPy divides (no `ZeroDivisionError`). |
| 8 | l12 | `screens[2].explain` | peak grows with the noise, shrinks with the penalty | correct | Sim with the lesson's own generator, $n = 40$, 200 seeds, median test error at $p = 40$: 4.65, 5.52, 30.5, 109, 470 for noise sd 0, 0.1, 0.5, 1, 2. Ridge at $p = 40$, noise 0.5: 2.42, 0.84, 0.34 for $\lambda$ = 0.01, 0.1, 1. Theory: variance term $\sigma^2\operatorname{tr}((F^\top F)^+)$, Hastie et al. 2022, section 3. |
| 9 | l12 | `screens[4]` option `peak` | "The peak is real, and noise makes it taller" | correct | Row 8. The peak is there at noise 0 (4.65, from misspecification), so "taller", not "causes", is the right word. |
| 10 | l12 | `screens[7]` option `mn` why | near $p = n$ it swings wildly; the peak grows with the noise | correct | Row 8; the median curve peaks at $p = 40$ at all five noise levels. |
| 11 | l12 | `screens[7].explain` | on one data set the worst $p$ can sit a little either side of $n$; ridge kept the error low at every $p$ in our runs | correct | Sim, noise 0.5, 200 seeds, grid 10 to 200: per-seed worst $p$ is 40 in 89, 39 or 41 in 76, 36 to 44 in all. Ridge $\lambda = 0.1$, seeds 0 to 4: worst error over the grid 0.91 to 1.66, against 15.6 to 18,000 for the minimum-norm fit. "Low" is relative to the peak (a zero predictor scores 1.0); it matches the unchanged `feedback.correct`. |
| 12 | l12 | `summary.trap` | the peak at $p = n$ is real and grows with the noise | correct | Rows 8 and 10. |
| 13 | l16 | `screens[6].explain` | shared baseline: tests rise and fall together, true chance lower, about 45% when equally noisy | correct | Differences from one baseline correlate at $1/2$. Sim, 40,000 families of 20 paired $t$ tests at 5% two-sided: 0.450 (se 0.002) at ten seeds, the course's count; 0.479 at five, 0.430 at thirty, 0.418 in the normal limit. "About 45%" holds across that range. |
| 14 | l2 | `screens[8].question` | count at exactly the rate $(\sqrt\kappa - 1)/(\sqrt\kappa + 1)$ | correct | $\rho = 0.62679$, $\ln 1000/\ln(1/\rho) = 14.79$, so 15; $\rho^{14} = 0.00144$. See the judgement below and finding 1. |
| 15 | l2 | `screens[8].feedback.correct` | "15 steps at that rate, against 66" | correct | Row 14; plain descent at step $2/(\lambda_{\min} + \lambda_{\max})$ shrinks both modes by exactly 0.9, and my iterate run needs 66. |
| 16 | l2 | `screens[8].explain` | real iterates need about 22, a third of 66; extra factor of the fourth screen | correct | At the optimal pair each mode has a double eigenvalue $\rho$, so the error is $(a + bk)\rho^k$ (Polyak 1964). Sim, 2,000 random starts, distance to the minimum: 20 to 23 steps, median 22. $66/22 = 3$. `screens[3].explain` does name the factor. |
| 17 | l6 | `screens[3].feedback.correct` | He keeps the second moment steady; output sd of order 1 | correct | $E[\max(0,z)^2] = \tfrac12 E[z^2]$ and $\operatorname{Var}(w) = 2/n$ give $E[h^2]$ constant. Sim, 200 seeds, ten width-100 layers: rms 0.96, output sd 0.80 (theory $\sqrt{1 - 1/\pi} = 0.83$) with spread 0.19 across seeds, so 1.05 on one seed is within range; sd 0.1 gives 0.024 on average. |
| 18 | l9 | `quiz[1].explain` | variance of the validation targets (0.5183) plus squared gap of the means (0.0519) is 0.5702 | correct | $E[(y - c)^2] = \operatorname{Var}(y) + (\bar y - c)^2$, population variance; `nn-train-L3-numbers.py` line 230 recomputes it from the shipped data and passes. |

### Ledger: the 28 new feedback lines

Each mutant was run against the hidden tests in the venv with the widget's prelude and data. For all 39 mutants the first failing test equals the declared `test`, every new `byKey` key is reached by at least one mutant, and each solution passes and each starter fails at test 1. Verdict is on whether the line names the mistake of every mutant that lands on it.

| # | file, path | key | mutants landing (what they return) | verdict |
|---|---|---|---|---|
| 19 | l1 `screens[8]` | test-1 | draws with repeats (`[3, 0, 0, 0]` in a batch) | correct |
| 20 | l1 `screens[8]` | test-4 | $p + \eta g$ (`[[1.05, 1.9], 3.2]`) | correct |
| 21 | l1 `screens[8]` | test-5 | in-place update (`[0.5, 0.5]`) | correct |
| 22 | l1 `screens[8]` | test-7 | `ddof=0` (0.71901 for 0.71973); sum for mean (11.5) | correct, names both |
| 23 | l10 `screens[6]` | test-1 | waits one too many (`(7, 3)`); returns the stop as best (`(6, 6)`) | correct, names both; evaluations count from 0 as on `screens[3]` |
| 24 | l10 `screens[6]` | test-5 | tie counted as a best (`(4, 2)`) | correct |
| 25 | l10 `screens[6]` | test-6 | no $1/n$ (diverges) | correct |
| 26 | l10 `screens[6]` | test-7 | penalty against the summed loss | correct; formula matches the solution |
| 27 | l11 `screens[5]` | test-1 | no scale; keeps with chance $p$; divides by $p$ | correct, covers all three; $6/0.75 = 8$ |
| 28 | l11 `screens[5]` | test-3 | scales in eval (`[0.5, 0.5, 0.5]`) | correct |
| 29 | l11 `screens[6]` | test-1 | gradient sent to dropped units | correct |
| 30 | l11 `screens[6]` | test-3 | `=` for `+=` | correct |
| 31 | l11 `screens[6]` | test-4 | no scale (0.0620 for 0.0917); reseeds each pass (0.0) | correct, names both |
| 32 | l12 `screens[6]` | test-1 | no $1/\sqrt d$ | correct |
| 33 | l12 `screens[6]` | test-2 | small-ridge fit | correct |
| 34 | l12 `screens[6]` | test-5 | new feature seed per $p$ (86.5 at 40); training error (0 past 40) | correct, names both |
| 35 | l16 `screens[9]` | test-1 | $a - b$; unpaired se ($t = -1.41$); 1.96 for the $t$ quantile | correct, names all three |
| 36 | l16 `screens[9]` | test-5 | pairs by position | correct |
| 37 | l16 `screens[10]` | test-1 | one-sided (6); rounds to nearest (6); no square (3) | correct, names all three; $((1.960 + 0.842) \times 0.9)^2 = 6.36$, so 7 |
| 38 | l2 `screens[7]` | test-1 | old velocity (`x` unmoved); $+ s g$ (`[11, 2]`) | imprecise: finding 2 |
| 39 | l2 `screens[7]` | test-3 | start left out; velocity reset | correct, names both |
| 40 | l2 `screens[7]` | test-7 | ratio not squared (0.519); $\kappa$ for $\sqrt\kappa$ (0.669) | correct, names both |
| 41 | l6 `screens[6]` | test-1 | variance for sd; second generator | correct, names both |
| 42 | l6 `screens[6]` | test-5 | 2 outside the root (0.283) | correct |
| 43 | l6 `screens[6]` | test-6 | LeCun sd (0.0499); variance as scale (0.00499) | correct, names both |
| 44 | l9 `screens[6]` | test-1 | $1 - \lambda$ without $\eta$ (`[1.93, -0.99]`) | correct; $2 \times 0.999 - 0.05 = 1.948$ |
| 45 | l9 `screens[6]` | test-3 | AdamW as L2 Adam; decay by `lam` (0.89) | imprecise: finding 3 (the method is right: $0.99 - 0.01 \times 0.1 \times 1 = 0.989$, Loshchilov and Hutter 2019, algorithm 2) |
| 46 | l9 `screens[6]` | test-6 | picks the highest loss | correct |

### Judgement on l2 `screens[8]`

The reworded question is unambiguous: "Suppose the error shrank by exactly the rate each step" fixes the model, and under it 15 is the only answer (14.79 rounded up; 14 leaves 0.00144). It is also the natural hand calculation, the same $\rho^k \le 10^{-3}$ count the prose does for plain descent, and the real count cannot be had by hand. It is not a key kept by concealment: the explain states that the real iterates need about 22 and why, and my run confirms 20 to 23 with median 22. One residue is left, finding 1: the code screen just before hands the learner `run_momentum`, and one who runs it and enters 21 to 23 is told only to "use the heavy-ball rate".

### Findings

1. `l2-momentum.json` | `screens[8].widget.wrong`, `feedback.byKey` | imprecise, minor | A learner who measures the real iterates with `run_momentum` from `screens[7]` enters 20 to 23 and gets the generic line, which reads as if the measurement were wrong. | 2,000 random starts at $\kappa = 19$ with the optimal pair: 20 to 23 steps, median 22; none within 1 of 15, 14 or 66. | Add to `wrong`: `{"id": "real", "value": 22, "tol": {"abs": 1}}`, and to `byKey`: `"real": "That is about what the real iterates need. The question asks for the count at exactly the rate: $\\ln 1000/\\ln(1/\\rho)$, rounded up."` Key and other slips unchanged.
2. `l2-momentum.json` | `screens[7].feedback.byKey["test-1"]` | imprecise, minor | Two mutants land on test 1. The line names the order mistake but only shows the sign inside the formula, so the learner who added the gradient step (`[[11, 2], [1, 1]]`) is told about ordering. | Mutant run above. | `"Test 1 is one step from rest: set $v \\leftarrow \\beta v - s g$ first, with the minus, then move $x$ by the new $v$."`
3. `l9-weight-decay.json` | `screens[6].feedback.byKey["test-3"]` | imprecise, minor | "Plain Adam" is used twice in one sentence with two meanings: first Adam with an L2 penalty ("plain Adam adds $\lambda w$ to the gradient"), then Adam with none ("AdamW takes the plain Adam step"). Plain Adam adds nothing to the gradient. | Loshchilov and Hutter 2019, algorithm 2: line 6 is Adam with L2 regularisation, line 12 the decoupled decay on the unpenalised Adam step; the model solution does the same. | `"Test 3 compares the two: Adam with an L2 penalty adds $\\lambda w$ to the gradient, while AdamW takes the plain Adam step and then subtracts `lr * lam * w`."`

### Gates run

Validator 0 errors. `run-number-scripts --only nn-train-L` with `ZQ_NUMBERS_STRICT=1`: 4 of 4 pass. `nn-train-concepts.py`: exit 0, 0 failing. `grade-all --file <path> --code --strict-feedback`: 0 failures on each of the eight changed files. No browser run (unchanged since the fixer's playthrough).

### Status (fixer, session AO, job 1)

Each basis is my own venv run (`scratchpad/ao-fb/j1/real.py`: the correlation-0.9 Hessian itself, not its diagonal form, 5,000 starts uniform on the circle and 5,000 normal starts; `scratchpad/ao-fb/mut.py` for the mutants). Fixed 3, disputed 0 (one band widened, below), deferred 0. Graded keys unchanged; one slip added; hidden tests unchanged.

1. Fixed, with a wider band than proposed. l2 `screens[8].widget.wrong` gains `{"id": "real", "value": 22, "tol": {"abs": 2}}` and `feedback.byKey.real` the proposed line, naming `run_momentum`. Basis: at $s = 1.3929$, $\beta = 0.3929$ the iterates first reach a thousandth of the start distance after 20 (15%), 21 (16%), 22 (25%) or 23 (44%) steps, the same counts when the error must stay below; 22 ± 1 would miss the 15% who need 20, so the band is 20 to 24, which also takes a count that includes the start. It is 5 clear of the key 15 (tolerance 0) and far from 14 and 66. `nn-train-L1-numbers.py` now runs `lv.slip` on it (median 22, fewest 20, most 23 inside the band and outside the key's) and checks the 20 to 23 range.
2. Fixed. l2 `screens[7].feedback.byKey["test-1"]` now reads "first set $v \leftarrow \beta v - s g$, subtracting the gradient step, then move $x$ by the new $v$, not the old one", so it names both mutants that land there. Basis: the sign mutant returns `[[11, 2], [1, 1]]`, the order mutant `[[10, 1], [-1, -1]]`, against `[[9, 0], [-1, -1]]`.
3. Fixed as proposed. l9 `screens[6].feedback.byKey["test-3"]` now says "Adam with an L2 penalty adds $\lambda w$ to the gradient". Basis: the model solution's `l2` is `_adam(w, g + lam * w, ...)` and its `adamw` is `_adam(w, g, ...) - lr * lam * w`; the two mutants return 0.99 for both (penalty in the gradient) and 0.89 (decay by `lam`) against 0.990 and 0.989.

Gates: `grade-all --code --strict-feedback` 0 failures on l2 and l9; `run-number-scripts --only nn-train-L1` and `-L3` strict pass; voice scan at 35: 0 and 0; validator 0 errors.
