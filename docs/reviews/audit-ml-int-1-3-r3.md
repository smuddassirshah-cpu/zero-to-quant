# Concept audit, round 3 (blind): ml-int L1 to L3

Auditor: fresh blind reader (session AO, round 3). Scope: every file in `app/content/courses/ml-int/` (12 lessons, 3 review sets, 3 problem sets, 3 homework sets), the six drills `app/content/drills/mi-*.json`, and the data file `app/content/data/ai/ml-int-case-daily-mse.csv`. Earlier reviews, audits, their ledgers, the earlier concepts scripts and the author reports were not opened until the ledger and the findings below were committed.

- Ledger: `docs/reports/audit-ml-int-1-3-r3-ledger.md`, 3,401 rows: 3,394 correct, 2 wrong, 3 misleading, 2 imprecise, 0 unverified.
- Simulations: `docs/reports/ml-int-concepts-r3.py`, 72 checks. Three fail, one per finding; the other 69 pass. Exit 1 until the findings are fixed.
- Findings: 3 (1 wrong, 1 misleading, 1 imprecise; 1 serious, 2 minor).

## Method for the keyed claims about the panels

Rounds 1 and 2 found keyed claims about a model's effect on the course's panels that were wrong, so every such claim was simulated again here, on the lesson's seeds and on fresh seeds (100 upwards in the script; 0 to 41 in a first scratch run). The generator is the `panel` prelude of `l11` s[8]; the models are the lesson's settings in scikit-learn 1.6.1.

| Claim | Lesson seeds | Fresh panels | Verdict |
|---|---|---|---|
| World A: trees beat the network, t above 2 (`l9`, `l10`) | t = 5.26, 5.53 | boosting ahead on 21 of 22 (scratch) and 6 of 6 (script) | correct |
| Boosting reaches about 0.94 of the oracle in world A (`l9` s[1]) | 0.94, 0.93 | median 0.93 to 0.94 | correct |
| World B: the network leads, one seed is not a rule (`l11` s[1] to s[4]) | t = -3.45, -1.91 | ahead in R² on 34 of 42, t below -2 on 18 of 42 | correct |
| Linear fit as a tree feature: about +0.004, past the network's lead of about 0.002 (`l11` s[9] key) | +0.0071, +0.0053 against leads 0.0055, 0.0027 | mean +0.0041, up on 42 of 42; network lead mean 0.0020 | correct |
| Three random projections barely move R², and lower it on many seeds (`l11` s[9] `rot`) | within 0.003 | median change 0.0005; lower on a third to a half of draws | correct |
| Deeper trees lower on most seeds; extra rounds change nothing (`l11` s[9] `depth`) | lower on both | 63 leaves lower on 39 of 42; 400 rounds identical on all | correct |
| Fewer, shallower trees score lower (`l11` s[9] `fewer`) | lower on seed 0, level on seed 1 | 50 rounds of 7 leaves lower on 40 of 42 | correct |
| Small panel: 200 rounds overfit, shrink the trees (`l9` s[6]) | -0.029 | 20 rounds beat 200 on 19 of 20; ridge at least matches the network on 32 of 40 | correct |
| A pooled test happens to be valid on this generator (`l10` s[5]) | pooled t within 0.6 of the by-day t | not needed | correct |
| "More tuning chases noise" (`l9` s[5] `agree`) | tuned network +0.0041, +0.0070 | +0.003 to +0.012 on every one of 11 panels | **wrong, finding 1** |
| Ridge beats boosting on world B (`l11` s[5], quiz 3) | ahead on seeds 0 and 1 | ahead on 4 of 42, and on 1 of 10 | **misleading, finding 2** |

The double-descent lesson (`l3`) was rerun from its `make_data`: every charted median, the norms, the two ridge curves, the no-noise peak of 2.5 and floor of 0.0461 reproduce, and on 200 fresh seeds the peak stays at p = n (and moves to 60 features with 60 points).

## Findings

1. `l9-net-or-boosting.json` | `screens[5].widget.options[1].why` and `screens[5].feedback.byKey.agree` | **wrong, serious** | The option "more tuning of the network will close the gap" is rightly keyed wrong, but for a false reason: "more tuning chases noise" and "Tuning a flexible model on noisy data mostly fits more noise." On the course's own world A, modest tuning is not noise: it recovers a real and repeatable part of the gap. A learner would carry away that tuning a network on noisy data is futile, which is the opposite of the standard remedy (tune the regularisation on held-out data), and the opposite of what `l9` s[6] and `l10` s[5] teach. | Simulation (`ml-int-concepts-r3.py` check `l9.s5.tuning-chases-noise`): four settings (the lesson's, weight decay 0.1, weight decay 1, two layers of 64 with weight decay 1), chosen on the last 70 training days, then refitted on all 350. Test R² rises by +0.0041 and +0.0070 on seeds 0 and 1 and by +0.0067, +0.0042, +0.0033 on seeds 100 to 102: 44% of the gap on average. A scratch run with 12 settings on seeds 0 to 7 gave +0.0041 to +0.0116, 28% to 72% of the gap. The tuned network stays behind boosting on every panel (check `l9.s5.gap-not-closed`), so the key is unchanged. Also Grinsztajn, Oyallon and Varoquaux (2022), section 4: networks improve with search budget and stay below trees. | Paste, `options[1].why`: `A small search over weight decay recovers about $0.004$ of the $0.0104$ gap here, and the trees stay ahead. Tuning helps; it does not change the model's bias.` Paste, `feedback.byKey.agree`: `Tuning helps, but it does not close this gap: a search over weight decay recovers under half of it.` The level's number script needs the new figure 0.004 (seed 0: 0.0323 against 0.0282).

2. `l11-when-the-net-wins.json` | `screens[5].feedback.correct`, `screens[5].explain.text`, `quiz[2].widget.options[2].why` | **misleading, minor** | The screen shows ridge ahead of boosting on world B seed 1 (and the bars of s[1] show it on seed 0 too) and draws the lesson "a smooth signal rewards a smooth model"; the quiz says it happens "not by chance alone". Each figure is right, and the linear share of the signal is high (0.74 of its variance). But seeds 0 and 1 are two of the rare draws: on fresh panels of the same world boosting beats ridge. The lesson's own moral, one seed is not a rule, applies to this screen and is not said. | Simulation: ridge minus boosting test R² on world B is negative on 38 of 42 scratch panels (seeds 0 to 41; ridge ahead only on 0, 1, 30, 33; mean -0.0023) and on 9 of the script's 10 fresh panels (mean -0.0021), check `l11.s5.ridge-beats-boosting-is-typical`. The keyed numbers (0.0023; quiz key) are right and stay. | Paste, `screens[5].explain.text`: `Ridge, a straight line, beats the trees by $0.0023$ on this seed: about three quarters of world B's signal variance is linear. On nine redraws in ten the trees edge ridge instead, by about $0.002$.` Paste, `screens[5].feedback.correct`: `$0.0023$ on this seed: a near-linear signal lets a straight line compete.` Paste, `quiz[2].widget.options[2].why`: `The near-linear part is why ridge can win. On this world the trees still edge it on most draws, so one seed is not a rule.`

3. `l2-why-adam.json` | `screens[8].widget.options[2].why` and `screens[8].feedback.byKey.t1` | **imprecise, minor** | "At t = 1 the correction multiplies warm m by 10 and √v by about 32, so the steps shrink to a third of their size or less." The direction is wrong: a third is the floor, not the ceiling, and it is reached only after a long run. In the screen's own setting (50 steps a morning) the first reset makes the steps larger. The option stays wrong (resetting t is harmful either way). | Derivation, Kingma and Ba (2015) algorithm 1: with true step count T the corrections are c_m = 1/(1 - 0.9^T) and c_v = 1/(1 - 0.999^T). The reset step over the true step is 10√c_v / (√1000 · c_m), which is at least 0.316 and tends to it as T grows: 1.42 at T = 50, 0.50 at 500, 0.40 at 1,000, 0.33 at 2,300 (check `l2.s8.reset-t`). | Paste, `options[2].why`: `At $t = 1$ the correction multiplies warm $m$ by 10 and $\sqrt{v}$ by about 32. After a long run the steps shrink to about a third; early in a run they grow instead.` Paste, `feedback.byKey.t1`: `With $t = 1$ the correction treats warm averages as new: $m$ grows 10 times and $\sqrt{v}$ about 32 times. After a long run the steps shrink to about a third.`

## Read and passed, with a note

These were checked and left as `correct`; a fixer may tighten them but nothing false is taught.

- `l11` s[9] `explain`: "the network's lead of about 0.002" is the many-panel mean (0.0020 over 42). The lesson's two seeds show 0.0055 and 0.0027; the claim holds there too, since the linear-fit feature gains 0.0071 and 0.0053.
- `l10` s[4] prose: "redraws the whole panel: features, signal and noise". In world A the threshold rule is the same on every seed; only the signal values are redrawn. `l11` s[4] says "signal direction" for world B, which is exact.
- `l1` s[5] `explain`: "inputs of exactly 0 are rare in float arithmetic". Standard teaching; in low precision exact zeros do occur (Bertoin et al. 2021), which does not change the answer to name a convention.
- `l4` s[6]: the mathematics (a batch of one outputs β) is right; PyTorch's `BatchNorm1d` raises an error in that case instead.
- `l6` s[7]: O(T²d) is the attention cost of Vaswani et al. (2017), table 1; it leaves out the O(Td²) projections.
- Paper attributions (Grinsztajn et al. 2022; Belkin et al. 2019; Nakkiran et al. 2019; Wilson et al. 2017; Reddi et al. 2018; Loshchilov and Hutter 2019; Arthur and Vassilvitskii 2007) are qualitative and match the papers as known to the auditor. The sandbox cannot reach them; no row rests on a paper's exact figure, so none is `unverified`. A networked session may confirm the section numbers the ledger cites.

## Checks run

- Validator (`node tools/validate.mjs`): 0 errors.
- Number scripts through the runner, strict (`ZQ_NUMBERS_STRICT=1`, venv): `ml-int-L1-numbers.py`, `ml-int-L2-numbers.py`, `ml-int-L3-numbers.py` each passed, exit 0.
- `node tools/grade-all.mjs --file <path> --code --jobs 1 --local-cdn <pkgs>` on all 21 course files and all 6 drills: 0 failures in every file (each solution passes, each starter and mutant fails where the file says).
- `ml-int-concepts-r3.py` (venv, one BLAS thread, about 8 minutes): 72 checks, 69 pass, 3 fail as findings 1 to 3, exit 1. `ZQ_R3_FAST=1` runs the 56 checks that need no model fits.
- Playthrough: not run. No content file was changed and the audit is a no-browser read (SESSION PROTOCOL 5).

## Overlap with earlier reads

Filled after the ledger and findings were committed; see the section below.
