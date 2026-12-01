# Concept audit, round 2 (blind): Hypothesis Testing, levels 1 to 3

- Commit read: `4ddfec4` (branch `audit14-testing-1-3-r2`). Round 1 and its fix pass are in this base.
- Scope: topic 1.6, Stage 1, full ledger. Lessons `l1-could-be-luck` to `l12-data-snooping`, `review-1` to `review-3`, `homework-1` to `homework-3`, `problems-1` to `problems-3`, `fluency-l2-measuring-surprise`, `fluency-l4-t-test` (23 files).
- Blind rule: no earlier review, audit, ledger, concepts script or author report of this course was opened before the ledger and the findings below were committed. The overlap table was filled afterwards.
- Ledger: `docs/reports/audit-testing-1-3-r2-ledger.md` (2,996 rows). Script: `docs/reports/testing-L1-3-concepts-r2.py` (879 checks, 29 of them Monte Carlo).
- Sources: Casella and Berger, *Statistical Inference*, 2nd ed. (5.3, 5.5.3, 8.1 to 8.3); Wasserman, *All of Statistics*, ch. 10; Lehmann and Romano, *Testing Statistical Hypotheses*, 3rd ed., ch. 9; Benjamini and Hochberg (1995); Welch (1947); Lo (2002); Harvey, Liu and Zhu (2016); White (2000); Wasserstein and Lazar (2016); Gelman and Stern (2006); Petersen (2009); `docs/AUTHORING.md` for the widget rules.

## Verdict

The three levels teach the definitions, the tests and the corrections correctly. Every graded key and every `wrong[]` slip value recomputes from the mistake its feedback line names. Every statistical claim that the script simulates holds. The findings are one class of printed p-value that is false in its fourth decimal place, at two sites, and seven places where a condition, a convention or a feedback route is left loose. None changes a definition, a method or a graded decision, so all eight are minor.

| severity | serious | minor | total |
|---|---|---|---|
| wrong | 0 | 1 | 1 |
| imprecise | 0 | 5 | 5 |
| misleading | 0 | 2 | 2 |
| total | 0 | 8 | 8 |

Ledger rows: 2,996. Verdicts: correct 2,971, wrong 8 (the rows of finding 1, both sites), imprecise 12, misleading 5, unverified 0.

## Findings

Pattern: `N. file | JSON path | severity | problem | evidence and basis | exact fix`.

**1. Printed p-values false at their printed precision (one class, two sites) | wrong, minor.** Both sites double a tail read off a four-place $\Phi$ and print the result to four places, where the exact p-value differs in the last place. Round 1's finding 3 was the neighbouring class (a sum that its own printed inputs do not give). Here the printed inputs do give the result, and the result is not the p-value, so the validator's `[shown-arithmetic]` rule cannot see it. Counted as one `wrong`, as round 1 counted its eight sites as one; counted by site it is two.

**1a. `review-1.json` | `items[2]` (`r-two-sided-2`): `prose`, `widget.answer`, `widget.accept`, `feedback.correct`, `explain.text` |** The item prints the two-sided p-value for $z = 2.0$ as 0.0456. The value is 0.04550, which is 0.0455 at four decimal places. The 0.0456 comes from doubling a tail read off $\Phi(2.0) = 0.9772$, a four-place table value. Lesson 12 and `review-3` print the same quantity, $P(|Z| > 2)$, as 0.0455, so the course gives two values for one number. | Evidence: `2 * norm.sf(2.0) = 0.045500`; script check `r1.2 printed two-sided p-value`. Basis: watch list, a printed figure false at its printed precision. | Fix (the band keeps 0.0456 accepted for a learner with a four-place table):
  - `prose`: `The trade-size test gave $z = 2.0$, two-sided. You are told $\Phi(2.0) = 0.97725$.`
  - `widget.answer`: `0.0455` (keep `tol.abs` 0.0003)
  - `widget.accept`: `0.0455 (± 0.0003): $2(1 - 0.97725)$`
  - `feedback.correct`: `$2 \times 0.02275 = 0.0455$: reject at 5%.`
  - `explain.text`: `One tail beyond 2.0 holds $1 - 0.97725 = 0.02275$, so two tails hold 0.0455. That is below 0.05, so we reject $H_0$ at 5%. Luck alone gives a $z$ this far out about one time in 22.`

**1b. `problems-2.json` | `items[1].parts[2]` and `parts[3].question` (`p-tyre-brands`) |** Part 3 prints and keys the two-sided p-value for $t = 2.52$ as 0.0118. The value is 0.01174, which is 0.0117 at the four decimal places the part asks for. Again the cause is $\Phi(2.52) = 0.9941$ rounded to four places before the tail is doubled. | Evidence: `2 * norm.sf(2.52) = 0.011736`; with the unrounded $t = 2.5198$ it is 0.011742; script check `p2.tyre printed two-sided p-value`. | Fix (the band 0.0117 ± 0.0001 still accepts 0.0118):
  - `parts[2].question`: `With 90 cars, treat $t$ as standard normal. Using $t = 2.520$ from part 2 and $\Phi(2.52) = 0.99413$, what is the two-sided p-value? Give 4 decimal places.`
  - `parts[2].widget.answer`: `0.0117`; `wrong[inside].value`: `0.9883`
  - `parts[2].feedback.correct`: `$p = 2\left(1 - \Phi(2.52)\right) = 2 \times 0.00587 = 0.0117$.`
  - `parts[2].explain.text`: `Each tail beyond 2.52 holds $1 - 0.99413 = 0.00587$, and a two-sided test counts both: $p = 0.0117$.`
  - `parts[3].question`: `Using $p = 0.0117$ from part 3, which statement is right?`

**2. `l3-p-value.json` `screens[8]`, `l4-t-test.json` `screens[8]`, `homework-1.json` `items[5]`, `homework-2.json` `items[4]` | `feedback.byKey.error` | misleading, minor |** Each line says the code stopped with an error and tells the learner to replace the `...`. In these four widgets the starter loads cleanly, because `...` sits inside a function body. Leaving it in place fails inside test 1, so the learner sees the `test-1` line or the generic line, never this one. The line is shown only for a load failure such as a syntax error, where its advice is wrong. | Evidence: page grader run of each starter gives key `test-1` (table below); a syntax error gives `error`. Basis: `docs/AUTHORING.md`, engine pass 7 remainder, package 1 (2); session 14 ruling. `l6-power` and `l8-two-groups` are fine: their starters call the function at load, so `error` does fire. | Fix: in all four, set `feedback.byKey.error` to `Your code did not load, so no test ran. Look for a syntax error, such as a missing colon or bracket.`

**3. `l2-measuring-surprise.json` `screens[6].widget`, `l6-power.json` `screens[7].widget`, `homework-3.json` `items[1].widget` | order widgets | imprecise, minor |** Each marks a valid order of the argument wrong. In `l2` the mean of $\bar X$ (line `s1`) and its variance (`s2`) are independent facts. In `l6` the shifted form of $z$ under $H_1$ (`s2`) may be written before the definition of power (`s1`). In `homework-3` Markov's line, $P(V \ge 1) \le E[V]$, holds as soon as $V$ is defined, so it may stand before $E[V]$ is found. A learner who writes such an order is told "Not quite right". | Evidence: script checks `l2.s6 order`, `l6.s7 order`, `h3.1 order`. Basis: `docs/AUTHORING.md` section on `order` ("a correct proof is never marked wrong"). | Fix:
  - `l2` `screens[6].widget`: add `"same": [["s1", "s2"]]`.
  - `l6` `screens[7].widget`: add `"same": [["s1", "s2"]]`; `feedback.byKey.s1`: `The definition of power comes before the lines that rewrite it.`
  - `homework-3` `items[1].widget`: add `"after": { "each": ["ind"], "lin": ["each"], "markov": ["ind"], "end": ["lin", "markov"] }`; `feedback.byKey.markov`: `Markov's bound is about $V$, so define $V$ first.`

**4. `l9-twenty-tests.json` | `screens[6].prose` and `screens[10].prose` | imprecise, minor |** Both screens key the product rule, $1 - 0.98^{20}$ and $1 - 0.95^{50}$, without saying the tests are independent. Screen 4 states the rule "for $N$ independent tests", and every quiz, review and homework item that uses it says so. Twenty indicators scanned on one data set are the textbook case of dependent tests. | Evidence: with equicorrelated statistics, $\rho = 0.5$, the chance that the smallest of 20 p-values is at most 0.02 is 0.21, not 0.332 (script `MC l9.s6`). Basis: Lehmann and Romano 9.1. | Fix:
  - `screens[6].prose`: `A researcher scans 20 indicators on data where none works. Treat the 20 tests as independent. Indicator 7 has the smallest $p$-value, 0.02. Her note says: only a 2% chance this is luck. The curve is $1 - 0.98^N$.`
  - `screens[10].prose`: `A signal vendor backtests 50 random signals, none with any edge. Each backtest is an independent test at 5%. The brochure shows only the best one, with $p = 0.03$.`

**5. `l8-two-groups.json` `screens[4]` and `quiz[0]`, `review-1.json` `items[4]`, `review-2.json` `items[5]`, `homework-1.json` `items[4]` | small-sample $t$ without normality | imprecise, minor |** Lesson 4 states that $t_{n-1}$ is exact only for independent normal data, and the three problem sets say "treat ... as independent draws from a normal distribution". These five items use a $t$ cut-off or a $t$ p-value with 6 to 10 observations and leave the condition out: a paired test on 8 differences ($p = 0.007$ with 7 df), Welch with a 10-day group ($p = 0.09$), six monthly returns against 2.571 (twice), and ten paired days ($p = 0.032$ with 9 df). | Evidence: a two-sided 5% $t$ test on 6 skewed (shifted exponential) observations rejects a true null 11.3% of the time; on 6 normal ones, 5.0% (script `MC l4`). Basis: Casella and Berger, Theorem 5.3.1. Two larger samples also leave it out and are noted, not counted: `l4` `quiz[2]` (25 months) and `homework-1` `items[7]` (24 months, where the decision turns on $P(T_{23} \ge 1.796) = 0.0428$). | Fix:
  - `l8` `screens[4].prose`: append ` Treat the 8 savings as independent normal draws.`
  - `l8` `quiz[0].prose`: `Group 1: 10 days, mean 4, sd 5. Group 2: 40 days, mean 1, sd 1. Both are independent normal samples. A pooled test gives $t = 3.62$.`
  - `review-1` `items[4].prose`: `A new fund’s 6 monthly returns have mean 2.0% and sample sd 2.5%. Treat them as independent normal draws. The two-sided 5% cut-off for 5 degrees of freedom is 2.571.`
  - `review-2` `items[5].prose`: append ` Treat the ten savings as independent normal draws.`
  - `homework-1` `items[4].prose`: `A new fund’s six monthly returns, in per cent: 2.1, −0.8, 3.4, 1.2, 0.5, 2.6. Treat them as independent normal draws. Test $H_0: \mu = 0$ with a $t$ test. The two-sided 5% cut-off for 5 degrees of freedom is 2.571.`
  - Optional, same class: `homework-1` `items[7].prompt`, after "sample sd 3.0%.", add ` Treat the months as independent normal draws.`

**6. `l4-t-test.json` | `screens[7].prose` | imprecise, minor |** "With $\sigma$ known, $z$ ... is $N(0, 1)$" is exact only for normal data. Lessons 2 and 3 say "close to $N(0, 1)$", by the central limit theorem, and the next sentence of this screen does name normal data for $t$. Read together, the screen says $z$ needs no condition. | Evidence: for 8 skewed observations with known $\sigma$, $P(z > 1.645) = 0.064$, not 0.05 (script `MC l4.s7`). Basis: Casella and Berger 5.5.3. | Fix, first sentence of `screens[7].prose`: `With $\sigma$ known, $z = (\bar x - \mu_0)/(\sigma/\sqrt n)$ is close to $N(0, 1)$, and exactly so for normal data.`

**7. `l7-what-p-is-not.json` | `screens[5].prose` | misleading, minor |** "The study pools 100,000 stock-days" and then $z = \bar x/(s/\sqrt n)$ with $n = 100{,}000$ treats pooled stock-days as independent draws. Stocks move together on a day, so the honest standard error is far larger. The screen's point, size against significance, is right, but the set-up shows a habit that factor research warns against. | Evidence: 100 days of 1,000 stocks with a cross-sectional correlation of 0.1 and no true effect: the naive pooled $z$ passes $|z| > 1.96$ in 84% of samples (script `MC l7.s5`). Basis: Petersen (2009), "Estimating Standard Errors in Finance Panel Data Sets". | Fix, `screens[5].prose`: `A factor earns 0.01% a day on average, with an sd of 1%. The study pools 100,000 stock-days; treat them as independent.`

**8. `l11-is-sharpe-real.json` | `screens[8].explain.text` | imprecise, minor |** "The bound says the max of $N$ noise $t$ statistics seldom passes $\sqrt{2\ln N}$." At $x = \sqrt{2\ln N}$ the bound $N e^{-x^2/2}$ equals 1, so it says nothing there. The order line itself is careful ("seldom goes far past it"). The statement is true, but not by this bound. | Evidence: bound at $\sqrt{2\ln 100}$ is 1.000; the true chance is $1 - \Phi(3.035)^{100} = 0.11$ (script `l11.s8`). Basis: derivation. | Fix, first sentence of `screens[8].explain.text`: `The bound says the max of $N$ noise $t$ statistics seldom goes far past $\sqrt{2\ln N}$: 3.03 for $N = 100$.`

## Watch list

- **Slip values.** The ledger has 397 slip rows. The script recomputes 306 of the values from the mistake their `byKey` line names (`slip` checks), and none is off its band. The other 91 are tap sets, drag regions, expression forms and slips that restate a number given in the prompt (such as $\alpha$ or an earlier answer); each was read against its line. Carried slips in the problem sets recompute from the earlier part's slip (`-13.8`, `3.399`, `-2.2678`, `0.4709`, `1.801`, `3.046`, `-4.243`, `22`, `0.16`, `0.6028`).
- **Keys, accept lines and printed figures.** Every key was recomputed; every accept range matches its own tolerance. Printed figures were checked at their printed precision against exact values, not the rounded table values the items supply. Two fail (finding 1, sites a and b). The validator shows no `[shown-arithmetic]` warning on these files; one `[wrong-band]` warning (`l12` `screens[3]`, slip `one`) is a band narrower than the asked rounding and changes nothing a learner would type.
- **Seeded runs.** The explanations that quote a seeded simulation were replayed with the engine's own `js/engine/sim.js`: `l1` 57 of 1,000; `l9` 0.642; `l11` 1.12 and 0.724; `l12` top 1.00, bottom 0.03. All sit inside their accept ranges at 1,000, 1,100, 1,110 and 2,000 runs. The Python-seeded data were reproduced: the `l9` grid (`random`, seed 30), the `l9` code caption (seed 15: 0.011, then 0.076), and the `l12` Sharpe ratios (0.86 and −0.03 from the plotted curve).
- **Canvas hints that quote a label or position.** `l9` `screens[4]`: the drag point has `snapX: 1`, so 13, 14, 20 and 10 are reachable and the caption shows 0.487, 0.512, 0.642 and 0.401 as quoted. `l11` `screens[5]`: the canvas draws the bar with a rational approximation; at $N = 50$ the caption reads 1.38, the key, and at $N = 20$ it reads 1.26, inside the `rule` slip's band. `l5` `screens[4]`: slider step 0.005 reaches 1.22 and the caption there reads $\beta = 0.100$. `l2` `screens[1]`: the first slider stop with a tail under 0.025 is 0.20.
- **Code widgets.** `grade-all.mjs --file <path> --code` passes on all nine files. Sixty-seven programs of my own were run under the page grader (`code-runner.mjs`); the table lists the ones tied to a feedback line. Every `test-N` line is reached by the mistake it names. No wrong program passed every hidden test, apart from `<` in place of `<=` in `l10`, which differs only at an exact tie with the bar. Correct alternatives (`erfc`, `t.cdf`, `scipy.stats.ttest_ind`, `statistics.variance`, the sum-of-small-probabilities binomial p-value) all pass.

| widget | program | first failing key | feedback line reached |
|---|---|---|---|
| `l3` s8 | starter (`...` left in) | `test-1` | `test-1`, not `error` (finding 2) |
| `l3` s8 | syntax error | `error` | `error` |
| `l3` s8 | one-sided value for both | `test-1` | `test-1` names it |
| `l3` s8 | no `abs` | `test-4` | `test-4` names it |
| `l4` s8 | starter | `test-1` | not `error` (finding 2) |
| `l4` s8 | divides by `sd` | `test-1` | `test-1` names it |
| `l4` s8 | one tail, or df $= n$, or normal p | `test-2` | `test-2` names the doubling and $n - 1$ |
| `l4` s8 | no `abs` | `test-6` | `test-6` names it |
| `l6` s8 | starter | `error` | `error` names it |
| `l8` s8 | starter | `error` | `error` names it |
| `l8` s8 | pooled variance | `test-4` | generic line |
| `l9` s8 | hard-coded 0.05 | `test-8` | generic line |
| `l10` s9 | stops at the first failing rank | `test-3` | generic line names it |
| `homework-1` 5 | starter | `test-1` | not `error` (finding 2) |
| `homework-1` 5 | doubles the upper tail | `test-3` | `test-3` names it |
| `homework-1` 5 | no cap at 1 | `test-4` | `test-4` names it |
| `homework-2` 4 | starter | `test-1` | not `error` (finding 2) |
| `homework-2` 4 | no length check | `test-5` | generic line names it |
| `homework-3` 5 | no running minimum | `test-1` | generic line names it |

- **Lesson pointers.** "Last lesson's strategy had $z = 1.054$" (`l3` s0) is `l2` screen 8. "Level 3 shows how to correct for it" (`l7` s8) is right. The cross-course pointers exist under the names quoted: *How many trades until skill shows?* (limits-thm `l12`, which also sets the risk-free rate to 0 for the Sharpe ratio), *The rules every probability obeys* (counting-chance `l11`, union bound), *Survivorship bias* (conditional `l25`), the base-rates lesson of Conditional Probability (`l8`).
- **Hypotheses a learner would drop.** Findings 4, 5 and 6. Stated where they matter: normal data for $t$ (`l4` s0, s1, s2, summary, quiz 1; all three problem sets), independent returns for $1/\sqrt T$ (`l11` s2 and summary; `review-1` item 6), independent tests for the FWER and for BH (`l9` s3, s7; `l10` s1, s5, s6; `problems-3`), "treat $t$ as standard normal" for 90 cars (`problems-2`).
- **Conventions.** One-sided or two-sided is stated in every graded item. Reject when $p \le \alpha$ is set in `l3` and used throughout; `l9` screen 2 and its code use $p < 0.05$, which differs only on a set of probability 0 and on no cell of the grid. Sample sd divides by $n - 1$ everywhere it is computed. Sharpe ratios are annualised with $T$ in years (`l11` s2), and monthly where a family says so (`fluency-l4`). The year has 252 trading days where a count is turned into years.
- **Small-sample $t$, every use.** Stated: `l4` (lesson-wide), `problems-1` phone and pizza, `problems-2` shoes. Not stated: the five items of finding 5, and the two larger samples noted there. Not needed: `l8` desks (60 days each, 104 df), `problems-2` tyres (normal approximation stated), `homework-2` item 6 (asks the learner to name an assumption).

## Overlap with earlier reads

Read after commit `96abd11` (the blind findings, ledger and script): `docs/reviews/audit-testing-1-3.md` (round 1, its 13 findings and fix pass), `docs/reviews/review-1.6.md` (testing notes), `docs/reviews/review-problems-1.6-b.md` (`problems-1` to `problems-3`). `review-problems-1.6-a.md` and `review-holes-1.6-2.1.md` cover other files.

| Conceptual findings on this scope | count |
|---|---|
| Found by this audit only | 8 |
| Found by an earlier read only (round 1: 13; second reads: 5; all fixed before this read) | 18 |
| Found by both at the same site | 0 |

No earlier finding survives in the text I read: all 18 are `correct` rows in this ledger, and the fix-pass read below finds the fixed sentences sound.

Same class, different site (three of the eight):

- Finding 1 (printed figure false at its printed precision) is the class of round 1's finding 3 and of the "$6.18 \times 400$" note in `review-1.6.md`. Neither site was raised before, and no file under `docs/reviews` mentions 0.0456 or 0.0118. The `wrong` is new to every earlier read.
- Finding 5 (small-sample $t$ without normality) is the third sighting of its class: `review-problems-1.6-b.md` finding 7 fixed `problems-1` and `problems-2`, round 1's finding 4 fixed `l4`, and the five sites here are in `l8`, `review-1`, `review-2` and `homework-1`. Each read fixed the files in front of it. Under session protocol 6 the class now needs a validator rule (inbox).
- Finding 4 (independence for the product rule) is the class of one part of `review-problems-1.6-b.md` finding 7 (`problems-3`).

Findings 2, 3, 6, 7 and 8 have no earlier sighting in this course. Finding 6 sits beside a sentence the round 1 fixer edited (`l4` `screens[7]`): the fix gave "normal data" to $t$ and left "$z$ is $N(0, 1)$" bare, which sharpens the contrast.

`wrong` findings new to every earlier read: 1 (finding 1; two sites, eight ledger rows). The fix-pass read of the round 1 fix adds none.

## Gates

- `node tools/validate.mjs`: 0 errors, 6,433 warnings (none new; the manifest is unchanged).
- `node tools/run-number-scripts.mjs --only testing`: 4 of 507 scripts, 4 passed, exit 0.
- `node tools/grade-all.mjs --file <path> --code --local-cdn <pkgs>` on `l3`, `l4`, `l6`, `l8`, `l9`, `l10`, `homework-1`, `homework-2`, `homework-3`: 0 failures each.
- `docs/reports/testing-L1-3-concepts-r2.py`: 879 checks, 860 pass, 19 fail, exit 1. The 19 failing checks are the rows of findings 1 to 8 and stay failing until the content is fixed.
- No playthrough was run: no content file changed.

## Fix pass

Fixer: Opus, branch `fix14-testing-1-3-r2` from `21b82e1`. Each basis is my own; the auditor's text was used only where I re-derived it.

1. fixed (both sites). Printed value judged against each item's own printed inputs: 1a `review-1` `r-two-sided-2`, 0.0456 is **true as stated**, since $2(1 - 0.9772) = 0.0456$ exactly with the printed $\Phi(2.0) = 0.9772$; the exact p-value $2(1 - \Phi(2))$ is 0.045500264. 1b `problems-2` `p-tyre-brands` part 3, 0.0118 is **true as stated**, since $2(1 - 0.9941) = 0.0118$ exactly with the printed $\Phi(2.52) = 0.9941$; the exact value is 0.011735483 at $t = 2.52$ (0.011742153 at the unrounded $t = 2.5198$). So this is imprecision from a four-place table, not a `wrong`. Fixed anyway, because the course prints $P(|Z| > 2)$ as 0.0455 elsewhere: $\Phi(2.0) = 0.97725$ and $\Phi(2.52) = 0.99413$ (mpmath, 30 digits: 0.977249868 and 0.994132258) now give 0.0455 and 0.0117, equal to the exact values at 4 places. Keys changed 0.0456 to 0.0455 and 0.0118 to 0.0117; slip `inside` 0.9882 to 0.9883 ($1 - 0.01174$); tolerances unchanged, and both old answers stay inside the bands. `docs/reports/problems-testing-numbers.py` now reads the 5-place $\Phi$ (it asserted the old printed 0.9941, so it was checking the old text, not wrong).
2. fixed. `code.js` line 695 and AUTHORING engine pass 7 package 1 (2): key `error` comes only from a load failure or an unfinished run; a function body of `...` returns `Ellipsis` and fails inside test 1. All four `byKey.error` lines now name a load failure (syntax error).
3. fixed differently. Grammar checked in `order.js` (`same` compares group keys place by place; `after` is precedence, `same` ignored). Every permutation replayed against my own dependency graph (`scratchpad/testing-1-3-r2-fix/orders.py`): `l2` 2 valid, 2 accepted; `l6` 2 and 2; `homework-3` 4 and 4; 0 mismatches. `l2` and `l6` take `same: [["s1", "s2"]]` as proposed; `l6` also gets a generic line that no longer says each line rewrites the one before, and a `s3` line naming both missing lines. `homework-3` differs from the audit: the prose already defines $V$ as a count, so Markov's line needs nothing above it and may even stand first; rule `after: { each: [ind], lin: [each], end: [lin, markov] }`, no `markov` precedence. The `markov` byKey line (now unreachable and untrue) is removed; new `each` and `end` lines cover the keys the rule can return.
4. fixed. $P(\min p \le a) = 1 - (1 - a)^N$ is the product of $N$ marginals, which needs independence; for dependent tests only the union bound $Na$ holds. Both screens now say the tests are independent.
5. fixed (five sites plus the optional `homework-1` item 8 prompt). Casella and Berger Theorem 5.3.1: $\bar X$ and $S^2$ independent with $(n-1)S^2/\sigma^2 \sim \chi^2_{n-1}$ only for normal samples, so $t_{n-1}$ is exact only then. Condition stated at each site: `l8` `screens[4]` (8 savings, independent normal), `l8` `quiz[0]` (both groups independent normal samples), `review-1` `items[4]` and `homework-1` `items[4]` (six months, independent normal draws), `review-2` `items[5]` (ten savings, independent normal draws).
6. fixed. For known $\sigma$, $z \sim N(0, 1)$ exactly when $\bar X$ is normal, which needs normal data for small $n$; otherwise only approximately by the CLT. First sentence now says "close to, and exactly so for normal data".
7. fixed. Stock returns on one day are cross-correlated, so the naive pooled standard error assumes away the dependence (Petersen 2009). The screen keeps its point and now says to treat the stock-days as independent.
8. fixed. With $x = \sqrt{2 \ln N}$, $N e^{-x^2/2} = N \cdot N^{-1} = 1$, so the bound is silent there; it is below 1 only beyond. The explain now says "seldom goes far past", matching the `solve` line.

Gates: validator 0 errors, 6,433 warnings (unchanged; no `shown-arithmetic` or `float-example` line in `testing/`); concepts script 875 checks, 0 failed, exit 0 (879 before: the four `byKey.error` checks run only while the line names `...`); `run-number-scripts --only testing` 4 of 4 passed; voice scan 35: 0 and 0.
Playthrough, desktop and `--mobile`, `--local-cdn`: `l2`, `l3`, `l4`, `l6`, `l7`, `l8`, `l9`, `l11`, `homework-1` to `homework-3`, `review-1`, `review-2`, `problems-2` (`--problems`): all passed. `grade-all.mjs --file <path> --code` on `l3`, `l4`, `l6`, `l8`, `l9`, `homework-1` to `homework-3`: 0 failures each.

## Fix-pass read

Blind read of `git diff 21b82e1..e443324 -- app/content/courses/testing/` (14 files) and the one changed number-script line. Numbers recomputed with the venv Python (scipy); orders replayed over every permutation with the grading logic copied from `app/js/engine/widgets/order.js`; tolerances tested with the engine rule `|v - a| <= abs + 1e-9` (`app/js/engine/grade.js` `within`). Both number scripts run green at `e443324` (`problems-testing-numbers.py` 1149 checks, 0 failures; `testing-L1-3-concepts-r2.py` 875 of 875).

| # | Site | Claim (new or changed) | Verdict | Basis |
|---|---|---|---|---|
| 1 | review-1 items[2] prose | $\Phi(2.0) = 0.97725$ | correct | `norm.cdf(2.0)` = 0.977250 |
| 2 | review-1 items[2] key, accept | 0.0455, accept `2(1 - 0.97725)` | correct | `2*norm.sf(2)` = 0.045500; from the printed Φ, 2 × 0.02275 = 0.0455 |
| 3 | review-1 items[2] tol ± 0.0003 | accepts both roundings, no slip | correct | accepts 0.0452 to 0.0458, so 0.0456 (from a four-place table, 0.9772) passes; 0.0451, 0.0459, 0.05, 0.0228 and 0.02275 are refused; slips `one-tail` 0.0228 ± 0.0003 catches 0.02275, `phi` 0.9772 ± 0.002 catches 0.97725 |
| 4 | review-1 items[2] feedback, explain | $2 \times 0.02275 = 0.0455$; tail $1 - 0.97725 = 0.02275$; below 0.05; one time in 22 | correct | arithmetic; 1/0.0455 = 21.98 |
| 5 | problems-2 p-tyre-brands part 3 question | $\Phi(2.52) = 0.99413$ | correct | `norm.cdf(2.52)` = 0.994132 |
| 6 | same, key | 0.0117 | correct | `2*norm.sf(2.52)` = 0.011735; from the printed Φ, 2 × 0.00587 = 0.01174; both round to 0.0117 |
| 7 | same, tol ± 0.0001 | accepts both roundings, no slip | correct | accepts 0.0116, 0.0117, 0.01174 and 0.0118 (four-place Φ 0.9941; passes on the 1e-9 slack); 0.0119, 0.012 and 0.0115 refused; no slip value is near |
| 8 | same, slip `inside` | 0.9883 ± 0.0001 | correct | 1 − 0.011735 = 0.98826; 0.9882 (from 0.0118) still caught |
| 9 | same, slip `one-sided` (unchanged 0.0059) | still matches the new working | correct | 0.00587 is inside 0.0059 ± 0.0001 |
| 10 | same, feedback, explain, part 4 question | $2 \times 0.00587 = 0.0117$; tail $1 - 0.99413 = 0.00587$; "Using $p = 0.0117$" | correct | arithmetic; part 4 carries the part 3 key |
| 11 | `problems-testing-numbers.py` line 369 | asserts Φ(2.52) to 5 places, that the string is printed, and the key from 99413/100000 | correct | script passes; `num(...)` checks key, both slips and agreement with `2*norm.sf(t)` within 0.0001 |
| 12 | `testing-L1-3-concepts-r2.py` r1.2 | asserts the review-1 key and slips | correct | `key('r1.2', w, 2*sf(2.0))`, both slips, and a 4-place equality check; passes. It does not assert the printed 0.97725 or 0.02275 (gap, see below) |
| 13 | homework-3 h-markov `after` | each after ind; lin after each; end after lin and markov | correct | replay: 4 of 120 orders accepted, exactly those with ind, each, lin in order, end last and markov anywhere before end. The Markov line needs only $V \ge 0$, defined in the prose, so it is valid in any of those places. Model order satisfies the rules |
| 14 | h-markov byKey `each` | "Each $E[I_i]$ needs the indicators, so write $V$ as their sum first." | correct | fires on 30 orders, all with `each` above `ind` |
| 15 | h-markov byKey `end` | "The conclusion needs both $E[V] = \alpha$ and Markov's bound above it." | correct | fires on 46 orders, all with `lin` or `markov` below `end` and no earlier fault |
| 16 | h-markov byKey `lin` (kept), `markov` (removed) | lin fires only when `each` is below it; markov never keys | correct | replay: keys are only end, lin, each; no unreachable byKey |
| 17 | h-markov feedback correct, generic | indicators and linearity give $E[V] = \alpha$; Markov turns it into the FWER bound | correct | $P(V \ge 1) \le E[V]/1$ (Markov), $E[V] = N \cdot \alpha/N$ |
| 18 | l2 screens[6] `same: [[s1, s2]]` | mean and variance lines interchangeable | correct | replay: accepted s1 s2 s3 s4 s5 and s2 s1 s3 s4 s5 only. Neither line uses the other. Keys s4 (40 orders) and s5 (42) have true byKey lines; key s3 (36) falls to the generic |
| 19 | l6 screens[7] `same: [[s1, s2]]` | definition of power and shifted form of $z$ interchangeable | correct | replay: accepted s1 s2 s3 s4 and s2 s1 s3 s4 only. The prose defines $z$ and $\delta$, so s2 stands alone |
| 20 | l6 byKey `s3` | "Subtracting the shift needs the definition of power and the shifted form of $z$ above it." | correct | fires on 10 orders, each with s3 in place 1 or 2, so s1 or s2 is below it |
| 21 | l6 byKey `s1` | "The definition of power comes before the lines that rewrite it." | correct | true statement, but unreachable: with `same`, s1 and s2 are never the first misplaced line (replay: keys are only s3 and s4). Dead text, see below |
| 22 | l6 generic | "State power and the shifted form of $z$, then rewrite power one step at a time." | correct | matches the accepted orders |
| 23 | homework-1 item (6 monthly returns) | "Treat them as independent normal draws." | correct | exact $t_5$ needs independent normal data; $t$ = 2.416 < 2.571 unchanged |
| 24 | homework-1 longform prompt | "Treat the months as independent normal draws." | correct | same condition for $t_{23}$; $t$ = 1.796, $P(T_{23} \ge 1.796)$ = 0.0428 |
| 25 | review-1 items[4] | "Treat them as independent normal draws." | correct | $t$ = 2.0/(2.5/√6) = 1.960 < 2.571 |
| 26 | review-2 paired item | "Treat the ten savings as independent normal draws." | correct | paired $t$ needs normal differences; $t$ = 2.530 |
| 27 | l8 paired ladder | "Treat the 8 savings as independent normal draws." | correct | $t$ = 0.95/(0.707/√8) = 3.801 |
| 28 | l8 q-pooling | "Both are independent normal samples." | correct | condition for both pooled and Welch $t$; Welch $t$ = 3/√2.525 = 1.888, pooled 3.62 |
| 29 | l7 ladder | "treat them as independent" (100,000 stock-days) | correct | se = 1/√100000 needs independence; $z$ = 3.162 |
| 30 | l9 "Only a 2% chance?" | "Treat the 20 tests as independent." | correct | $1 - 0.98^N$ is the independent-tests formula; 0.332 at $N$ = 20 |
| 31 | l9 "The brochure" | "Each backtest is an independent test at 5%." | correct | $1 - 0.97^{50}$ = 0.782, $1 - 0.95^{50}$ = 0.923 need independence |
| 32 | l4 "z or t" prose | with σ known, $z$ "is close to $N(0, 1)$, and exactly so for normal data" | correct | CLT (as l2 states it) and exact normality of $\bar X$ for normal data; read under $H_0$, as the screen is |
| 33 | l11 explain | max of $N$ noise $t$ statistics "seldom goes far past" $\sqrt{2\ln N}$: 3.03 for $N$ = 100 | correct | √(2 ln 100) = 3.035; $P(\max > 3.03) = 1 - \Phi(3.03)^{100}$ = 0.115, so "far past" is the right hedge; 3.03/√5 = 1.355 |
| 34 | code byKey `error` (homework-1, homework-2, l3, l4) | "Your code did not load, so no test ran. Look for a syntax error, such as a missing colon or bracket." | correct | `code.js` grade(): key `error` only when `r.error` is set, which is a load error, a time-out before any test, or a crash; a failure inside a test keys `test-N`. An untouched starter gets the engine's own line |

Verdict: wrong 0, imprecise 0, misleading 0 (34 rows).

Outside the diff, not counted:
- l6 screens[7] `byKey.s1` and `byKey.s2` can no longer fire now that `same` joins them. Harmless; delete both keys if tidiness matters.
- `testing-L1-3-concepts-r2.py` asserts the review-1 key but not the printed `\Phi(2.0) = 0.97725`. Paste-ready, after the r1.2 `ck` line: `ck('r1.2 prints Phi(2.0) to 5 places', '\\Phi(2.0) = 0.97725' in I[2]['prose'] and round(Phi(2.0), 5) == 0.97725, 'the key 0.0455 follows from 0.97725, not 0.9772')`.
- review-1 items[2] has no slip for the inside area 0.9545; it falls to the generic line, which is still true.
- l2 screens[6] key `s3` (CLT placed above the mean or variance line, 36 orders) has no byKey line; the generic and the `point` hint cover it.
