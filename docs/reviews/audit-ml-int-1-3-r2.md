# Concept audit, round 2: ml-int levels 1 to 3 (session AO)

Auditor: Fable, blind. Scope: every file in `app/content/courses/ml-int/` (12 lessons, 3 reviews, 3 homework sets, 3 problem sets), the six `app/content/drills/mi-*.json`, and `app/content/data/ai/ml-int-case-daily-mse.csv`. Ledger: `docs/reports/audit-ml-int-1-3-r2-ledger.md` (261 rows). Simulations: `docs/reports/ml-int-concepts-r2.py` (34 numbered checks).

Blind rule: the earlier reviews, the round 1 audit, its ledger and the author reports were not opened before the ledger and the findings below were committed. One slip: looking up how a concepts script is run, I printed the first 60 lines of round 1's `docs/reports/ml-int-concepts.py` (docstring and five passing l1 checks). It showed no finding.

## Result

261 ledger rows: 249 correct, 3 wrong, 8 imprecise, 0 misleading, 1 unverified. Eleven findings: 3 wrong (1 serious, 2 minor) and 8 imprecise (1 serious, 7 minor).

The serious pair is one screen, l11 s9. It keys "deeper trees or more rounds, with early stopping" as a way to make the trees catch up on world B. On that world, with the lesson's own generator and settings, deeper trees score lower on 7 of 8 seeds and extra rounds change nothing. The same course says the opposite in problems-3. The other keyed option on that screen, a linear start for boosting, shows no gain in the form the option names first.

## Findings

1. `l11-when-the-net-wins.json` | `screens[9].widget.options[1]` (id `depth`, keyed correct), `screens[9].hints[2]`, `screens[9].feedback.correct`, `screens[9].explain.text` | wrong, serious | The screen grades "Allow deeper trees or more rounds, with early stopping" as a way to make the trees catch up on world B, and explains that "more depth gives finer steps". On world B that is false, and a learner who leaves it out is marked wrong. | Sim S30, eight panel seeds, the lesson's `panel` and settings (200 rounds, rate 0.05, 15 leaves): 63 leaves with early stopping change test R² by -0.0019 on average and lower it on 7 of 8 seeds (31 leaves: -0.0005, lower on 10 of 12 in a longer run). 1,000 rounds with early stopping give exactly the baseline, because early stopping already halts at 54 to 110 of 200 rounds. 1,000 rounds without it: -0.0149. With 4% of signal, finer steps fit noise first. The course says so itself in `problems-3.json` items[1].parts[4], where "Deeper boosting with many more rounds" is a distractor ("on a noisy panel deep trees fit noise first"), and in l9 s6. | Make `depth` a distractor: remove `"correct": true` and add `"why": "On world B deeper trees score lower on most seeds, and early stopping already halts before round 200. With this much noise, finer steps fit noise first."` Replace `hints[2].text` with `Rotated inputs, or the linear fit as a feature.` Replace `feedback.correct` with `Give the trees the diagonal, or the linear fit as a feature.` Replace `explain.text` with `Trees lack the oblique direction and the slope. Rotated inputs give them the direction, and a linear fit added as a feature gives both. Deeper trees do not help here: with this much noise, finer steps fit noise first.` Add the eight-seed comparison to `docs/reports/ml-int-L3-numbers.py`.

2. `l2-why-adam.json` | `screens[1].hints[0].text` | wrong, minor | "Read the lower curve at $t = 1$, or compute it." The question asks for the factor on $v$. The $v$ series (id `cv`, 1000 at $t = 1$) is the upper curve on the chart; the lower curve is $m$'s and reads 10, which is the slip `m-factor`. The hint sends the learner to the wrong answer. | Series values in the same screen: `cm` starts at 10, `cv` at 1000 (sim S4). | `Read the upper curve at $t = 1$, or compute it.`

3. `l7-k-means-against-the-clock.json` | `screens[2].explain.text` | wrong, minor | "The centre is $(20/4, 17/4) = (4, 4.25)$." The four x-coordinates are 0, 5, 5 and 6, which sum to 16; and $20/4$ is 5, not 4. The stated centre is right, the working is not. | Sum of x over $(0,1)$, $(5,5)$, $(5,6)$, $(6,5)$ (sim S17). | `The centre is $(16/4, 17/4) = (4, 4.25)$. The stray point $(0, 1)$ drags it towards the origin, and on pass 2 that point leaves.`

4. `l4-deep-learning-quickfire.json` | `screens[2].canvas.params.rows[0]` | imprecise, minor | The table gives "Xavier (tanh): 1 / fan-in". Glorot and Bengio's rule is $2/(n_{\text{in}} + n_{\text{out}})$; $1/n_{\text{in}}$ is LeCun's rule, often called the fan-in form of Xavier. They agree only for a square layer. An interviewer who asks for Xavier may expect the average of the two fans. | Glorot and Bengio (2010) eq. 12 and 16; LeCun et al. (1998), "Efficient BackProp" §4.6; He et al. (2015) §2.2 compares against the fan-in form. | Row text: `["Xavier, fan-in form (tanh)", "1 / fan-in"]`. Append to `screens[2].explain.text`: `Glorot's own rule averages the two fans, $2/(n_{\text{in}} + n_{\text{out}})$; the table shows its fan-in form.`

5. `l3-double-descent.json` | `screens[5].hints[2].text` | imprecise, minor | "The trade-off still holds; what fails is variance rising with the parameter count." The screen's key says the decomposition still holds. The trade-off, read as error that must rise with model size past the sweet spot, is exactly what fails. The hint contradicts the key it leads to. | Hastie, Montanari, Rosset and Tibshirani (2022) §1.1; sim S7 (variance peaks at $p = n$ and falls). | `The decomposition still holds; what fails is the idea that variance keeps rising with the parameter count.`

6. `l6-attention-from-scratch.json` | `screens[5].explain.text`, third sentence | imprecise, minor | "Zeroing after the softmax and renormalising would also work, but masking first is the norm: it avoids exponentiating scores that are thrown away." The two routes agree only in exact arithmetic. In floats a large future score underflows every kept weight to 0, and renormalising divides 0 by 0. The stated reason (saved exponentials) is not the reason, and the additive mask still calls `exp` on every entry. | Sim S14: a future score of 900 beside scores near 0 gives nan by the renormalising route and finite weights by masking first. | Replace the third sentence with `Renormalising afterwards matches on paper, but a large future score underflows the kept weights to 0 over 0, so mask first.`

7. `l2-why-adam.json` | `quiz[2].explain.text`, second sentence | imprecise, minor | "AdamW subtracts $\eta\lambda w$ from the weight after the Adam step." Loshchilov and Hutter apply both terms to the old weight in one line, as l2 s7 and the homework solution do; PyTorch applies the decay first. No standard form decays after the step with the updated weight. The difference is of order $\eta^2\lambda$, so this is wording. | Loshchilov and Hutter (2019) algorithm 2, line 12; `torch.optim.AdamW`. | `AdamW subtracts $\eta\lambda w$ from the weight directly, beside the Adam step.`

8. `l11-when-the-net-wins.json` | `screens[0].explain.text`, first sentence | imprecise, minor | "World A is two thresholds on two of eight features." The supplied `panel` uses three: 0.8 on feature 1, and $-0.8$ and 0.5 on feature 2. The signal takes four levels, which the left chart shows ($-0.6$, 0, 0.6, 1.0). | `panel` in l11 s8 prelude; sim S34. | `World A is three thresholds on two of eight features, with heavy-tailed noise.`

9. `l10-a-fair-comparison.json` | `screens[5].explain.text`, second sentence | imprecise, minor | "15,000 rows hold about 150 independent pieces of evidence." That is the worst case. The effective count is $N/(1 + (m - 1)\rho)$ for $m$ stocks a day with within-day correlation $\rho$: 150 only when the shared shock dominates. The habit taught (test over days) is right; the number is not a rule. | Kish (1965) design effect; Cameron and Miller (2015) §II. Sim S24: with $\rho = 0.083$ the rows are worth about 1,600, and the pooled test still rejects a true null half the time. | `In real data, stocks on one day share market shocks, so 15,000 rows hold far fewer independent pieces of evidence, as few as 150.`

10. `l12-the-case-aloud.json` | `screens[3].explain.text` third sentence, `summary.formula.note` | imprecise, minor | The rule $k \ge (2s/\bar{g})^2$ is given as the answer to "how many seeds would you run". It sizes the run so that the expected $t$ sits at the bar, which clears it about half the time. The lesson adds the small-sample bar but not the power. `problems-3.json` items[2].parts[2] and [3] use the same rule and need no change beyond this note. | Sim S28: true gap 0.003, sd 0.004, eight seeds clear 2.36 in 0.45 of runs; 16 seeds give 0.80. Cohen (1988) ch. 2: plan with $z_{0.975} + z_{0.80} = 2.8$. | Replace the third sentence of the explain with `That $k$ clears the bar only about half the time if the true gap is $0.003$; for four runs in five, plan about twice as many, 16.` Note: `For per-seed gaps of mean $\bar{g}$ and sd $s$, to reach $t \ge 2$. With few seeds the $t$ bar is above 2, and this $k$ reaches it only about half the time.`

11. `l11-when-the-net-wins.json` | `screens[9].widget.options[2]` (id `lin`, keyed correct) | imprecise, serious | "Start boosting from a linear model, or add one as a base learner." The form named first, boosting the residuals of a linear fit, does not move the trees on world B. The form that works is the linear fit's prediction given to the trees as a feature. A graded key should name the one that holds. | Sim S32, eight seeds: ridge residuals then boosting, +0.0004 on average and ahead on 4 of 8 (12-seed run: +0.0001, 5 of 12). Ridge prediction as a ninth feature: +0.0043, ahead on 8 of 8, and above the network's mean. | Option text: `Fit a linear model first and give its prediction to the trees as an extra feature.` Keep `"correct": true`.

## Checked and correct, worth recording

- l3: the variance of the minimum-norm fit over training sets peaks at $p = n$ and falls past it (S7); the peak moves to 60 features with 60 points (S6); gradient descent from zero lands on the pseudo-inverse solution (S8).
- problems-1 item 3 part 4: Adam from zero on one equation fits exactly and is not the minimum-norm fit (S5: it ends at $(10/7, 10/7)$, norm 2.02).
- l5 s8: the nan in `log(softmax)` comes from the backward pass multiplying 0 by infinity at a wrong class whose probability underflowed (S13).
- l10 quiz 3: five Newey-West lags move world B seed 1's $t$ from $-1.91$ to $-2.43$ (S21, and `statsmodels` HAC agrees).
- homework-3 item 2: optional stopping at $|t| \ge 2$ decides in 0.439 of null runs of up to 8 seeds; per-$k$ quantiles in 0.178 (S27).
- problems-3 item 1: Bartlett factor 6.7, full long-run factor $h = 10$ (S26); with 10-day overlap the plain $t$ rejects a true null in 0.54 of runs (S25).

## For a networked session

No claim rests on a paper's exact figure. These attributions were judged from what the papers are known to say and should be confirmed against the sources: Kingma and Ba (2015) §2.1 and §3; Loshchilov and Hutter (2019) §2 and algorithm 2; Wilson et al. (2017); Reddi, Kale and Kumar (2018); Belkin et al. (2019); Nakkiran et al. (2019) on model-wise, epoch-wise and sample-wise double descent; Grinsztajn, Oyallon and Varoquaux (2022) §5; Arthur and Vassilvitskii (2007) theorem 1.1; scikit-learn 1.6 `HistGradientBoostingRegressor(early_stopping='auto')` threshold of 10,000 samples (behaviour confirmed by S33). Unverified: l12 s8, "Chip Huyen's Introduction to Machine Learning Interviews is free online" (ledger row 241).

## Runs (step 8)

- Validator, from `app/`: `node tools/validate.mjs`, 0 errors (6,447 warnings across the repo); `content/manifest.json` restored afterwards.
- Number scripts: `ZQ_NUMBERS_STRICT=1 node tools/run-number-scripts.mjs --python <venv> --only ml-int-L`, 3 of 3 passed, exit 0.
- `node tools/grade-all.mjs --file <each of the 21 course files and 6 drills> --code --local-cdn <pkgs>`: 222 widgets, 22 Python code widgets, 0 failures, exit 0.
- `node tools/planted-check.mjs --drill <id> --local-cdn <pkgs>` on the six drills: 19 planted solutions, 0 failures.
- `docs/reports/ml-int-concepts-r2.py` (venv, one BLAS thread, about 30 seconds): 4 expected failures (S4, S17, S30, S32: findings 2, 3, 1 and 11), 0 unexpected, exit 1 by design until the fix pass.
- Playthrough: not run. No content file changed, and the session protocol has readers work without a browser.

## Overlap with earlier reads

Read after the commit of the findings and ledger (cb83eb9): `docs/reviews/review-ml-int.md` (second read and its fix pass), `docs/reviews/audit-ml-int-1-3.md` (round 1 audit, its fix pass and fix-pass read), `docs/reports/audit-ml-int-1-3-ledger.md`, and the author reports. Conceptual findings only.

| | count |
|---|---|
| Found by this audit only | 11 |
| Found by earlier reads only | 39 (second read 22, round 1 audit 16, fix-pass read 1; all fixed before this read) |
| Found by both | 0 |

New `wrong` findings that no earlier read found: 3 in three levels (finding 1 serious; findings 2 and 3 minor). By the convergence rule the course is not closed: it needs the Opus fix pass, a fix-pass read and another blind audit.

Notes on the table.

- Finding 1 (l11 s9, `depth`) was read and passed by round 1: its ledger row 263 marks "more depth or rounds with early stopping, a linear base" correct on ESL 10.7 and 9.2.4. That basis says what a tree can represent, not what helps on a panel with 4% of signal. Nobody had run it. Finding 11 (`lin`) sits in the same passed row.
- Finding 8 (l11 s0, "two thresholds") was passed by round 1 under a different reading: its row 300 notes "one interaction step at x2 > 0.5" and still marks the sentence correct.
- Findings 2, 3, 4 and 7 are on author text from the first commits that no read gave a row to: a hint, a line of working in an explain, a table row and a quiz explain. Round 1's rows cover those screens by their keys only.
- Findings 5 and 6 sit on sentences the first fix pass wrote (commit 49fd1c8). Finding 5: the second read asked for "the decomposition always holds; what fails is the idea that variance rises with parameter count", and the fix pass's hint turned that into "the trade-off still holds". Finding 6: the reason I dispute ("avoids exponentiating scores that will be thrown away") is the second read's own suggested sentence, and round 1's row 158 passed it. The fix-pass read came after round 1's fix pass only, so the first fix pass's text was read once, by round 1.
- Findings 9 and 10 sit beside earlier findings that stopped short. On "about 150 independent pieces" the second read objected that the panel has no day factor, and the fix added that caveat; the count itself stayed. On $k \ge (2s/\bar{g})^2$ the second read raised the small-sample bar and round 1 passed the rule twice (its rows 268 and 306); neither asked how often that $k$ clears the bar.
- I found nothing to add to the earlier reads' fixed items. The rows where I rechecked their corrections by simulation (l2 s8 `t1`, l4 s9, l5 s8, l10 quiz 3, homework-3 item 2, problems-3 item 1) all hold.

## Inbox bullets (for `docs/BACKLOG-INBOX.md`; not written there, the auditor edits three files only)

- Number scripts: a keyed `multi` or `choice` option that claims an effect on the case's own panel ("this makes the trees catch up") needs a simulated check in the level's script. l11 s9 had none, and two of its three keys do not hold (findings 1 and 11).
- Strict number coverage does not recompute working written as a fraction: l7 s2's "(20/4, 17/4) = (4, 4.25)" passed strict. Parse `a/b` beside a stated decimal and check it.
- A hint that names a chart series by position ("the lower curve") can be checked against the series values at the marked index; l2 s1's hint points at the wrong one (finding 2).

## Fix pass

Opus fixer, session AO, worktree `ao-audit-ml-int-r2`. Each basis below is my own, worked or run before the edit. My world B simulation (`panel` copied from the l11 s8 prelude, seeds 0 to 7, the lesson's settings, venv scikit-learn 1.6.1, one thread) reproduces the case's boosting R² on seeds 0 and 1 (0.0331, 0.0231) before anything else. No hidden test was changed or added.

Status: fixed 11, disputed 0, deferred 0.

1. fixed (serious). Basis: own run, test R² minus baseline boosting over seeds 0 to 7: 63 leaves with early stopping −0.0019, lower on 7 of 8; 31 leaves −0.0004, lower on 6; 1,000 rounds with early stopping identical to the baseline on every seed, since early stopping halts at 54 to 110 of 200 rounds; 1,000 rounds without it −0.0144. Shallower or fewer trees also lose (7 leaves +0.0002, 3 leaves −0.0011, 50 rounds −0.0005), so `fewer` stays a distractor. `depth` is now a distractor with a `why`; hints[2], feedback.correct and explain rewritten to the two supported keys (wording mine, close to the auditor's, reworded away from problems-3's "deep trees fit noise first"). Consistent with problems-3 items[1].parts[4] and l9 s6. New checks in `ml-int-L3-numbers.py` simulate all three options over the eight seeds and assert the key set is {rot, lin}.
2. fixed. Basis: the `cv` series reads 1000 at $t = 1$ and `cm` reads 10 on a log axis, so $v$'s curve is the upper one. Hint now says "upper curve".
3. fixed. Basis: $0 + 5 + 5 + 6 = 16$, $16/4 = 4$; $1 + 5 + 6 + 5 = 17$. Working now reads $(16/4, 17/4)$.
4. fixed. Basis: Glorot and Bengio (2010) normalised initialisation, variance $2/(n_{\text{in}} + n_{\text{out}})$; $1/n_{\text{in}}$ is LeCun et al. (1998); Keras names them `glorot_*` and `lecun_*`. Row relabelled "Xavier, fan-in form (tanh)", one sentence added to the explain (now three). The `xavier` slip (0.0442 $= \sqrt{1/512}$) still matches the row.
5. fixed. Basis: the key says the decomposition still holds; what the chart refutes is variance rising monotonically with $p$. Hint now names the decomposition.
6. fixed. Basis: own float run, row $(0, 0.3, 900)$ with the future key last: stable softmax then zero and renormalise gives nan nan nan (0/0); masking with $-\infty$ first gives $(0.4256, 0.5744, 0)$. Third sentence rewritten in my words: matches on paper, 0/0 in floats, so mask first.
7. fixed. Basis: Loshchilov and Hutter (2019) algorithm 2 line 12 applies $\eta\lambda\theta_{t-1}$ beside the Adam term in one update; `torch.optim.AdamW` decays first. Explain now says "directly, beside the Adam step", matching l2 s7's formula.
8. fixed. Basis: the prelude splits at $x_1 > 0.8$, $x_2 < -0.8$ and $x_2 > 0.5$, giving levels $-0.6$, 0, 0.6 and 1.0. "two thresholds" is now "three thresholds".
9. fixed. Basis: Kish design effect, $N_{\text{eff}} = 15000/(1 + 99\rho)$: 150 only at $\rho = 1$, 1,627 at $\rho = 0.083$. Sentence now says "far fewer ..., as few as 150".
10. fixed. Basis: noncentral $t$, gap 0.003, sd 0.004: 8 seeds clear $t_{0.975,7} = 2.365$ with power 0.449 (200,000-run simulation 0.450); the fewest seeds for 0.8 is 16 (0.801). Replaced the explain's third sentence and extended the summary note as proposed; checks added to `ml-int-L3-numbers.py` (both routes, and 16 as the smallest $k$ with power 0.8). problems-3 items[2] unchanged, as the audit says.
11. fixed (serious). Basis: own run over seeds 0 to 7: ridge then boosting on its residuals +0.0004, ahead on 4 of 8; ridge prediction as a ninth feature +0.0043, ahead on 8 of 8 (mean 0.0332, above the network's 0.0313). Random projections, the `rot` key, +0.0015 on 8 of 8; four principal components +0.0009 on 7 of 8. `lin` text is now "Fit a linear model first and give its prediction to the trees as an extra feature." and stays keyed; option ids unchanged.

Scripts: `ml-int-concepts-r2.py` S4, S17, S30 and S32 now check the corrected wording and the simulations; it exits 0 with 0 expected failures. `ml-int-concepts.py` exits 0.

Runs: validator 0 errors; `run-number-scripts --only ml-int-L1`, `-L2`, `-L3` strict, 3 of 3 passed (L3 now 410 checks, 32 s); `grade-all --file <each changed file> --code --strict-feedback --local-cdn <pkgs>` 0 failures (10 Python code widgets); voice scan 35 on ml-int: 0 over 35 words, 0 explanations over three sentences; `same-course-reuse --all` lists nothing for ml-int; playthrough of l2, l3, l4, l6, l7, l10, l11 and l12, desktop and `--mobile`, all green.

## Fix-pass read

Fresh Fable reader, session AO, blind to the audit above `## Fix pass` and to earlier reviews. Read: `git show c32f6a8 -- app/content/courses/ml-int` (16 changed strings and one changed key in 8 files). Runs are mine, venv scikit-learn 1.6.1, one thread, `panel` executed from the l11 screens[8] prelude, the lesson's settings (boosting 200 rounds, rate 0.05, 15 leaves, `random_state=0`; time split 350 and 150 days), on seeds 0 to 7 (the fixer's) and on 40 fresh seeds 100 to 139; a mechanism run on seeds 0 to 7 and 200 to 211. My baseline reproduces the case's boosting R² on seeds 0 and 1 (0.0331, 0.0231). The audit file is the only file I may commit, so the script is not committed; every setting needed to rerun it is in this section.

Result: 17 rows; correct 12, imprecise 4, misleading 1, wrong 0, unverified 0. Findings 4: imprecise 3, misleading 1; serious 1, minor 3. No `wrong`, so nothing counts towards the convergence rule.

### World B simulation (test R² minus plain boosting; "ahead" counts seeds above plain boosting)

| variant | seeds 0 to 7 | fresh seeds 100 to 139 | above the network (fresh) |
|---|---|---|---|
| network minus boosting (the gap to close) | +0.0023, 7 of 8 | +0.0024, 35 of 40 | |
| `lin`: ridge prediction as a ninth feature | +0.0043, 8 of 8 | +0.0042, 40 of 40, t = 19 | 35 of 40 |
| `rot`: 8 random projections added | +0.0011, 5 of 8 | +0.0011, 33 of 40, t = 6.2 | 8 of 40 |
| `rot`: 8 principal components added | +0.0011, 7 of 8 | +0.0010, 36 of 40, t = 5.2 | 11 of 40 |
| `rot`: 4 principal components added | +0.0009, 7 of 8 | +0.0005, 28 of 40, t = 3.1 | 7 of 40 |
| `rot`: 3 principal components added | +0.0007, 6 of 8 | +0.0004, 27 of 40, t = 2.3 | 7 of 40 |
| `rot`: 3 random projections added | +0.0010, 7 of 8 | +0.0002, 23 of 40, t = 1.0 | 6 of 40 |
| `depth`: 63 leaves (same with 1,000 rounds and early stopping) | −0.0019, 1 of 8 | −0.0019, 2 of 40 | 0 of 40 |
| `depth`: 31 leaves | −0.0004, 2 of 8 | −0.0006, 7 of 40 | |
| `depth`: 1,000 rounds, early stopping, 15 leaves | 0 exactly, every seed | 0 exactly, every seed (halts at 51 to 120 rounds) | |
| boosting on ridge residuals | +0.0004, 4 of 8 | −0.0001, 21 of 40 | 3 of 40 |
| `fewer`: 7 leaves and 50 rounds | −0.0024, 1 of 8 | −0.0029, 0 of 40 | |
| `fewer`: 7 leaves only | +0.0002, 5 of 8 | −0.0001, 15 of 40 | |
| `drop`: 4 of 8 features | −0.0158, 0 of 8 | −0.0170, 0 of 40 | |

Mean levels on the fresh seeds: boosting 0.0304, network 0.0328, ridge 0.0280, oracle 0.0380. The fixer's figures reproduce for `lin` (+0.0043), `depth` (−0.0019) and the residual form (+0.0004). For `rot` the fixer's +0.0015 on 8 of 8 depends on its draw of the projection matrix: my draws give +0.0011 on 5 of 8, and +0.0011 on the fresh seeds.

Mechanism run (20 seeds): the ridge coefficient vector has cosine at least 0.994 with the true $\mathbf{w}$ on every seed. Adding the true $u$ as a feature gives the same gain as the ridge feature (+0.0044 and +0.0039 against +0.0043 and +0.0041). Cubing the ridge prediction before adding it gives an identical R² on every seed, as a tree's invariance to monotone maps requires. A cross-fitted ridge feature (5 blocks of days) gives +0.0042 and +0.0038, so the gain is not an in-sample leak. So the `lin` feature works by handing the trees the diagonal direction; the slope itself (the residual form) adds nothing.

Judgement on the key question. The keys are right in direction: `lin` is a real and robust gain that overtakes the network; `depth` is rightly a distractor. The sizes are small in absolute terms (R² rises from about 0.030 to 0.035 under an oracle of 0.038) and the screen states none of them. `rot` as worded ("a few principal components or random projections") is the weak key: with a few components the gain on fresh seeds is +0.0002 to +0.0005, a tenth to a fifth of the gap, and not separable from zero for three random projections; with all eight it is +0.001, under half the gap, above the network on about one seed in four. Under the prose "make the trees catch up" a learner would read `rot` and `lin` as equal remedies. They are not: one catches up, the other does not. Finding 1 sizes both in the explain. Consistency: `depth` as a distractor agrees with problems-3 items[1].parts[4] ("deep trees fit noise first") and l9's advice to shrink trees on small panels; l12 does not mention the follow-up; no other text in the course contradicts the new keys.

### Ledger

| # | file | JSON path | claim (short) | verdict | basis |
|---|---|---|---|---|---|
| 1 | l10 | screens[5].explain.text | 15,000 rows hold far fewer independent pieces, as few as 150 | correct | Kish (1965) design effect, $n/(1 + (m-1)\rho)$ with $m = 100$: 150 at $\rho = 1$, 1,627 at $\rho = 0.083$; my arithmetic |
| 2 | l11 | screens[0].explain.text | world A is three thresholds on two of eight features | correct | prelude: $x_1 > 0.8$, $x_2 < -0.8$, $x_2 > 0.5$; features 1 and 2 only |
| 3 | l11 | screens[9] options[1].correct removed (`depth` a distractor) | deeper trees or more rounds do not help | correct | table: 63 leaves −0.0019 (38 of 40 lower), 31 leaves −0.0006 (33 of 40 lower), more rounds 0; Hastie, Tibshirani and Friedman, *ESL* §10.11 (small trees, 4 to 8 leaves, as the regulariser) |
| 4 | l11 | screens[9] options[1].why, sentence 1 | deeper trees score lower on most seeds; leaves spend data on noise | correct | same run; *ESL* §10.11 |
| 5 | l11 | screens[9] options[1].why, sentence 2 | early stopping halts before round 200, so extra rounds change nothing | correct | `n_iter_` 51 to 120 on all 48 seeds; 1,000 rounds with early stopping give the identical R² on every seed |
| 6 | l11 | screens[9] options[2].text and key `lin` | ridge prediction as an extra feature makes the trees catch up | correct | table: +0.0042, 40 of 40, above the network on 35 of 40; cross-fitted +0.0038 |
| 7 | l11 | screens[9] options[0] key `rot` (kept, now one of two keys) | a few principal components or random projections make the trees catch up | imprecise | table: three or four components +0.0002 to +0.0005; eight +0.0011, under half the gap; direction agrees with Grinsztajn, Oyallon and Varoquaux (2022) §5.4 (trees are not rotation invariant) and Rodriguez et al. (2006) rotation forests. Finding 1 |
| 8 | l11 | screens[9].explain.text, sentence 1 | trees lack the oblique direction and the slope | imprecise | the direction: yes (true $u$ as a feature +0.0044). The slope: boosting on ridge residuals supplies it and gains −0.0001 on 40 seeds. Finding 2 |
| 9 | l11 | screens[9].explain.text, sentence 2a | rotated inputs give them new directions | correct | definition; gain in the table |
| 10 | l11 | screens[9].explain.text, sentence 2b | the linear fit as a feature puts the slope in one column | misleading | mechanism run: the feature carries the direction (cosine at least 0.994), and its cube gives the identical R²; a tree uses only a feature's order (l11 screens[6] says so). Finding 2 |
| 11 | l11 | screens[9].explain.text, sentence 3 | deeper trees score lower here; each extra leaf mostly fits noise | correct | row 3 |
| 12 | l11 | screens[9].feedback.correct, hints[2] | give the trees the diagonal, or the linear fit as a feature | imprecise | the linear fit is the diagonal (row 10); random rotations give other directions, not the diagonal. Finding 2 |
| 13 | l12 | screens[3].explain.text, sentence 3 | 8 seeds clear the bar about half the time at a true gap of 0.003; 16 give four in five | correct | noncentral $t$, ncp $0.75\sqrt{k}$: $k = 8$ 0.448 at the 2.365 bar (0.571 at 2); $k = 16$ 0.801, $k = 15$ 0.771; my 400,000-run simulation 0.449 and 0.801. Casella and Berger §8.3 (power) |
| 14 | l12 | summary.formula.note | this $k$ reaches the bar only about half the time | imprecise | at ncp 2 exactly: 0.50 to 0.54 for the bar 2, but 0.34 ($k = 5$), 0.41 ($k = 8$), 0.48 ($k = 20$) for the $t$ bar the same sentence names; the condition "if the true gap is $\bar{g}$" is dropped. Finding 4 |
| 15 | l2 | quiz[2].explain.text; screens[1].hints[0] | AdamW subtracts $\eta\lambda w$ directly, beside the Adam step; $v$'s curve is the upper one | correct | Loshchilov and Hutter (2019) algorithm 2, line 12; matches l2's "$1 - \eta\lambda$" and review-1. Series `cv` 1000 against `cm` 10 at $t = 1$ |
| 16 | l3, l4, l7 | l3 screens[5].hints[2]; l4 screens[2] row label and explain; l7 screens[2].explain | decomposition holds, monotone variance fails; Glorot's rule $2/(n_{\text{in}} + n_{\text{out}})$, table shows $1/n_{\text{in}}$; $(16/4, 17/4)$ | correct | Hastie, Montanari, Rosset and Tibshirani (2022) §1; Glorot and Bengio (2010) eq. 12, and the fan-in variant is LeCun et al. (1998) §4.6; $0 + 5 + 5 + 6 = 16$ |
| 17 | l6 | screens[5].explain.text, sentence 3 | renormalising matches on paper; in floats a large future score underflows kept weights to 0, giving 0/0 | correct | algebra: zeroing then dividing by the kept sum is the softmax of the kept scores. My run: scores $(0, 0.3, 900)$ in float64 and $(0, 0.3, 120)$ in float32 give nan nan nan; masking first gives $(0.4256, 0.5744, 0)$. At a gap of 80 in float32 both routes agree |

### Findings

1. l11-when-the-net-wins.json | screens[9].widget.options[0].text and screens[9].explain.text | imprecise, serious | Under "make the trees catch up", `rot` and `lin` are keyed alike and no size is stated. `lin` overtakes the network; `rot` with "a few" components barely moves the score and with a full set closes under half the gap. A learner would carry away rotation as an equal remedy, and both as large. | Table above: `lin` +0.0042 (40 of 40, above the network on 35); eight projections or components +0.0010 to +0.0011 (above the network on 8 to 11 of 40); three or four +0.0002 to +0.0005; gap +0.0024. The fixer's own +0.0015 depends on its projection draw. The key itself stands (positive on 33 to 36 of 40 seeds with eight). | options[0].text: "Add rotated features, such as eight random projections of the inputs." Explain (replaces all three sentences, and covers finding 2): "Trees lack the oblique direction. The linear fit as a feature hands them an estimate of it in one column: test $R^2$ rises by about $0.004$, past the network on most seeds. Eight rotated inputs add only about $0.001$, short of the network, and deeper trees score lower, since each extra leaf mostly fits noise." Each number is computed twice: 0.004 (fixer +0.0043; mine +0.0043 and +0.0042), 0.001 (fixer +0.0015; mine +0.0011 and +0.0011). Add a check to `ml-int-L3-numbers.py` that eight projections stay below the network's mean over seeds 0 to 7 (0.0300 to 0.0304 against 0.0313) and that `lin` is above it (0.0332).
2. l11-when-the-net-wins.json | screens[9].explain.text, hints[1].text, hints[2].text, feedback.correct | misleading, minor | "The linear fit as a feature puts the slope in one column" and "The direction, and the slope" give the wrong mechanism. A tree reads only the order of a feature, so a column cannot hand it a slope; the ridge feature works because it is the diagonal. The route that does supply the slope, boosting on ridge residuals, gains nothing. | Mechanism run: cosine of ridge coefficients with $\mathbf{w}$ at least 0.994; true $u$ as a feature +0.0044 against +0.0043; the cubed ridge feature gives the identical R² on all 20 seeds; residual form −0.0001 on 40 seeds. l11 screens[6] itself says "a tree uses only their order". | Explain as in finding 1. hints[1].text: "The direction: each split reads one feature." hints[2].text: "The linear fit as a feature, or rotated inputs." feedback.correct: "The linear fit hands the trees the diagonal; rotations offer other directions."
3. l11-when-the-net-wins.json | screens[9].widget.options[4].why | imprecise, minor | Unchanged text, but it now sits beside the new `depth` line and argues the opposite way: "coarser, the opposite of what a smooth slope needs" implies finer steps help, while `depth` says finer steps score lower. | 7 leaves alone: −0.0001 (15 of 40 ahead), no loss; 7 leaves and 50 rounds: −0.0029 (0 of 40); 63 leaves: −0.0019. The option stays a distractor. | why: "Fewer and shallower trees score lower too. The staircase gets coarser and the direction is still missing."
4. l12-the-case-aloud.json | summary.formula.note | imprecise, minor | "this $k$ reaches it only about half the time" drops the condition and, read against "the $t$ bar is above 2" in the same sentence, is nearer two in five at the lesson's $k = 8$. | Noncentral $t$ at ncp 2: 0.53 for the bar 2 and 0.41 for the bar 2.365 at $k = 8$; the lesson's own case (ncp 2.12) gives 0.57 and 0.45. | note: "For per-seed gaps of mean $\bar{g}$ and sd $s$, to reach $t \ge 2$. With few seeds the $t$ bar is above 2, and if the true gap is $\bar{g}$ this $k$ reaches it at most about half the time."

### Noted, outside the diff

- l11 screens[5] calls seed 1 an "edge case" where ridge beats the trees. That label is right: on the fresh seeds ridge is below boosting on 39 of 40 (−0.0024). Its explain ("much of world B's signal is close to linear in $u$") reads as general; finding 2's wording keeps screens[9] from leaning on it.
- The `lin` key fits ridge on the training rows and reuses those fitted values as the feature. Harmless here (8 coefficients, 35,000 rows; cross-fitted gain +0.0038 to +0.0042), but with a flexible first model the habit leaks. One clause in a later revision would cover it.
