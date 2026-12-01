# Concept audit: testing (Hypothesis Testing, topic 1.6), levels 1 to 3, round 1

- Commit read: `09e7679` (branch `audit14-testing-1-3`). Stage 1, full ledger.
- Scope: lessons `l1-could-be-luck` to `l12-data-snooping`, `review-1` to `review-3`, `homework-1` to `homework-3`, `problems-1` to `problems-3`, `fluency-l2-measuring-surprise`, `fluency-l4-t-test` (23 files).
- Read blind: no `docs/reviews/` file naming `testing` or `1.6`, and no author report, was opened before the first commit of this file, the ledger and the script.
- Ledger: `docs/reports/audit-testing-1-3-ledger.md` (4,051 rows). Script: `docs/reports/testing-L1-3-concepts.py` (391 checks, of which 64 are Monte Carlo).
- Sources: Casella and Berger, *Statistical Inference* (5.3, 8.1 to 8.3); Lehmann and Romano, *Testing Statistical Hypotheses* (9.1); Rice, *Mathematical Statistics and Data Analysis* (9.2, 11.2 to 11.3); Welch (1947); Benjamini and Hochberg (1995); Wasserstein and Lazar (2016); Lo (2002); Harvey, Liu and Zhu (2016); White (2000).

## Verdict

The three levels teach the standard material correctly. Every graded key, every one of the 395 slip values and every table figure recomputes, bar the sites below. Every statistical claim that could be simulated was simulated and holds: test size, the 9.1% and 30% rates of a borrowed 1.96, power at 25, 100 and 155 orders, the 10% false-alarm rate of a side chosen after the data, the base-rate figures, family-wise rates, Bonferroni under dependence, Benjamini-Hochberg's false discovery rate, and the best-of-N Sharpe figures.

No finding changes a graded answer that a learner following the lesson would give. Two findings are tagged serious because a learner would carry away a rule that is false in general: that a $t$ statistic follows $t_{n-1}$ whatever the data, and that a null hypothesis must name a single value.

| Severity | serious | minor | total |
|---|---|---|---|
| wrong | 0 | 3 | 3 |
| imprecise | 2 | 7 | 9 |
| misleading | 0 | 1 | 1 |
| total | 2 | 11 | 13 |

The three `wrong` findings cover 11 ledger rows: one slip value, one code example, and eight sites of printed arithmetic that is false at its printed precision (finding 3, one class; the validator already warns on seven of the eight).

## Findings

1. `l10-correcting.json` | `quiz[3].widget.wrong[1]` (`pow`) with `quiz[3].feedback.byKey.pow` | wrong, minor | The line reads "You raised 0.95 to the power 10. The power is $1/10$." A learner who makes exactly that mistake in the printed formula $1 - (1 - 0.05)^{1/10}$ types $1 - 0.95^{10} = 0.401263$. The slip stores 0.598737, which is $0.95^{10}$ with the subtraction dropped as well, so the named mistake gets the generic line. | $0.95^{10} = 0.598737$, $1 - 0.598737 = 0.401263$ (script `F1.l10.quiz3.pow`). The matching item in `homework-3` item 0 words its line correctly ("That is $0.95^{100}$"). | Replace the entry with two:
   `{"id": "pow", "value": 0.401263, "tol": {"abs": 2e-06}}, {"id": "pow-only", "value": 0.598737, "tol": {"abs": 2e-06}}`
   and add `"pow-only": "That is $0.95^{10}$. Use the power $1/10$, then subtract from 1."` to `feedback.byKey`. The `pow` line stays as it is.

2. `l3-p-value.json` | `screens[8].widget.examples[0]` | wrong, minor | The example states `p_value(1.054, two_sided=False)` gives `0.1459414585669223` and has no `compare`, so "Run examples" compares exactly. Under the page's Python (Pyodide 0.27.7) the model solution does not return that float to the last digit, so a correct program shows a failed example. | `node tools/grade-all.mjs --file content/courses/testing/l3-p-value.json --code --local-cdn <pkgs>` reports `examples-fail: the solution fails an example: test 1`; validator `[float-example]` (script `F2.l3.s8.example`). The hidden test with the same call passes because it uses `isclose`. | `{"call": "p_value(1.054, two_sided=False)", "expect": "0.1459414585669223", "compare": "isclose"}`. The same `"compare": "isclose"` is wanted on `l4-t-test.json` `screens[8].widget.examples[0]` and `homework-1.json` `items[5].widget.examples[0]`, which pass today (a rounded value and a dyadic fraction) but carry the same validator warning.

3. Printed arithmetic false at its printed precision (eight sites) | wrong, minor | Each line prints rounded inputs and a result that the printed inputs do not give. None changes a key or a band. | Recomputed in script checks `F3.*`; validator `[shown-arithmetic]` on all but the `review-3` site. | Exact replacements:
   - `l1-could-be-luck.json` `screens[4].widget.accept`: `$0.05766 + 0.05766 = 0.1153$ (0.1153 ± 0.0005)`.
   - `l1-could-be-luck.json` `screens[4].explain.text`, first sentence: `Both tails count, so the chance is $0.05766 + 0.05766 = 0.1153$.` (0.0577 + 0.0577 is 0.1154.)
   - `l3-p-value.json` `screens[4].explain.text`, first sentence: `The two tails hold $0.02643 + 0.02643 = 0.0529$, just above 0.05, so we fail to reject.` (0.0264 + 0.0264 is 0.0528.)
   - `l11-is-sharpe-real.json` `screens[0].explain.text`, second sentence: `So 1.5 sits $1.5\sqrt 2 = 2.12$ spreads above 0, and $P(Z \ge 2.12) = 0.017$.` (1.5/0.71 is 2.11.)
   - `l11-is-sharpe-real.json` `screens[10].widget.accept`: `6.0 years: $(2.94 / 1.2)^2 = 6.00$, give or take 0.15.` (5.98 comes from the unrounded 2.935.)
   - `homework-2.json` `items[2].explain.text`, last sentence: `With $z_\alpha = 1.645$ and $z_\beta = 0.842$ the constant is $2.487^2 = 6.185$, or 6.18 with unrounded $z$ values.`
   - `homework-3.json` `items[3].widget.accept`: `10.8: $(3.29 / 1.0)^2 = 10.82$, give or take 0.1.`
   - `review-3.json` `items[7].widget.options[2].why`: `That $p$ is for one test. Bonferroni over 400 makes it $400 \times 0.0093 = 3.7$, capped at 1.` (400 × 0.009 is 3.6.)

4. `l4-t-test.json` | `screens[1].prose`, `screens[2].prose`, `screens[7].prose`, `summary.ideas[0]`, `summary.formula.tex`, `screens[0].widget.options[3].why` | imprecise, serious | The lesson states six times that under $H_0$ the statistic "follows the $t$ distribution with $n - 1$ degrees of freedom" and that the answer "depends only on $n$". That is a theorem about independent normal data. The hypothesis appears only in quiz item 2 and in `problems-1`. The lesson's own examples are monthly fund returns with $n$ of 8 to 12, where it matters most. | Casella and Berger, Theorem 5.3.1 and Definition 5.3.4. Simulation (script `NOTE F4`, 200,000 replications): 8 lognormal months with true mean 0 reject 16.9% of the time in the two-sided 5% $t$ test, and 21.5% in the lower one-sided test; with normal data the same code gives 5.0% (`mc.t.size.n8`). | Two sentences, no screen to rewrite:
   - `screens[1].prose`: `Under $H_0$, and for independent returns that are close to normal, $t$ follows the **$t$ distribution**, drawn in blue; the dashed curve is $N(0, 1)$. Its shape depends on the **degrees of freedom**, $n - 1$. The shaded tail is beyond 1.96.`
   - `summary.formula.note`: `Use it when $\sigma$ is estimated by $s$; with $\sigma$ known, use $z$. The $t_{n-1}$ curve is exact for normal data. With skewed returns and a small $n$ it is only a rough guide.`

5. `l1-could-be-luck.json` | `screens[6].widget.options[0].text`, `screens[6].hints[2].text`, `screens[7].prose`, `screens[7].feedback.correct`, `screens[7].feedback.generic`, `screens[7].widget.options[1].why`; `homework-1.json` `items[7].model` and `items[7].rubric[1].text`; `problems-1.json` `items[0].parts[0].explain.text` | imprecise, serious | "A null must name one value" is taught as a rule and graded. It is the convention of this course, not a rule of testing: the usual one-sided null is the range $p \le p_0$, tested at its edge. A learner who meets $H_0: \mu \le 0$ in a text or an interview would call it invalid. The rule also sits oddly with the lesson's own desk null, $\mu_A = \mu_B$, which fixes a difference and not each mean. | Casella and Berger, Definition 8.1.3 (a hypothesis is any statement about the parameter) and Example 8.3.3 (level of a test of $H_0: \theta \le \theta_0$ is its size at $\theta_0$); Lehmann and Romano 3.4. | Keep every key. Add one sentence and soften two lines:
   - `screens[7].prose`, after "State $H_0$, which fixes one value: $p = p_0$.": `Some books write a one-sided null as a range, $p \le p_0$. It is still tested at its edge, $p = p_0$.`
   - `screens[6].hints[2].text`: `Here the null names one value. The claim we hope to show goes in $H_1$.`
   - `screens[7].feedback.generic`: `Not quite right. Here a null names one value of the true parameter.`

6. `l10-correcting.json` | `screens[8].explain.text` (last sentence); `homework-3.json` | `items[6].question`, `items[6].widget.accept`, `items[6].feedback.correct`, `items[6].explain.text` | imprecise, minor | "With FDR held at 10%, we expect at most about 0.4 of the 4 to be false" and "On average, at most how many of the 40 are false discoveries?" turn the bound into a count for one screen. BH bounds the mean of the false share over repeated screens. It gives no bound on the false count given that this screen rejected 40. The lesson's own trap (`screens[5]`, option `count`) marks this reading wrong: "a bound on an average, not a count for this study". | Benjamini and Hochberg (1995), Theorem 1: $E[V/R] \le q\,m_0/m$. Simulation (script `mc.bh.global.null`, `NOTE F6`): with every null true, 10.0% of screens reject at all and in those every rejection is false. | Keep the key 4.
   - `l10-correcting.json` `screens[8].explain.text`, last sentence: `With FDR held at 10%, at most a tenth of such rejections are false on average, taken over many screens like this one.`
   - `homework-3.json` `items[6].question`: `The FDR bound is a share of the rejections. What count of the 40 does that share come to?`
   - `items[6].feedback.correct`: `A share of 0.10 of 40 rejections is 4.`
   - `items[6].explain.text`: `BH at $q = 0.10$ bounds the average share of false discoveries among its rejections at 10%, taken over many such screens. Of 40 rejections that share is 4. It is not a promise about this one screen, and we cannot tell which are false.`

7. `review-2.json` | `items[3].widget.options[0].text` | misleading, minor | The keyed option reads "The gain is almost surely real but too small to matter". "Almost surely real" is a statement about $P(\text{real} \mid \text{data})$ read off a small $p$, the reading that `l7` spends a lesson undoing; the same item's option `certain` is marked wrong for it. | Wasserstein and Lazar (2016), principle 2; `l7-what-p-is-not.json` summary. | `"text": "The gain is statistically clear but too small to matter"`. The explanation already says "probably not zero", which is fine.

8. `l12-data-snooping.json` | `screens[3].prose` | imprecise, minor | "By 2012, journals had published over 300 return factors." Harvey, Liu and Zhu count 316 factors in 313 papers, of which 250 were in journals and 63 were working papers. | Harvey, Liu and Zhu (2016), *Review of Financial Studies* 29(1), section 1 and Table 1. | First sentence: `By 2012, researchers had reported over 300 return factors.`

9. `l7-what-p-is-not.json` | `screens[5].feedback.correct`, `screens[5].explain.text` | imprecise, minor | "$z = 3.16$, so $p \approx 0.0008$" gives the one-sided value without saying so. The two-sided value is 0.0016. The lesson's other $p$ for a $z$ (screen 4) names its side. | $1 - \Phi(3.162) = 0.00078$, $2(1 - \Phi(3.162)) = 0.00157$ (script `l7.s5.p1`). | `feedback.correct`: `$z = 3.16$, so the one-sided $p \approx 0.0008$: highly significant.` In `explain.text`: `..., so the one-sided $p \approx 0.0008$.`

10. `homework-3.json` | `items[5].explain.text` (second sentence), `items[5].widget.how` | imprecise, minor | "The cap at 1 keeps them valid probabilities" and "values capped at 1". The cap never changes a value: the minimum over ranks $j \ge k$ always includes $j = n$, which gives $n\,p_{(n)}/n = p_{(n)} \le 1$. A program with no cap passes all 10 hidden tests. | Derivation above; script `h3.i5.cap.never.binds` (20,000 random families); my no-cap program under `grade-all --code` passes every test. | `explain.text`, second sentence: `The cap at 1 is only a safeguard: the largest rank contributes $p_{(n)}$ itself, so the running minimum never passes 1.` `widget.how`, third sentence: `They include shuffled input, ties and large $p$-values.`

11. `l11-is-sharpe-real.json` | `screens[2].prose`, `summary.formula.note` | imprecise, minor | The standard error $1/\sqrt T$ is stated with no condition on screen 2, and with only "holds for modest Sharpe ratios" in the summary. It also needs returns that are independent from period to period; `review-1` item 6 says so ("3 years of independent returns"), the lesson does not. | Lo (2002), "The Statistics of Sharpe Ratios": $\sqrt{(1 + \mathrm{SR}^2/2)/T}$ for IID returns, and a different factor under serial correlation. Simulation with IID normal days: 0.707 at 2 years, 0.500 at 4 (script `mc.sharpe.se.*`). | Append to `screens[2].prose`: `The $1/\sqrt T$ assumes returns that are independent from one period to the next.` `summary.formula.note`: `SR annualised, $T$ in years. The standard error $1/\sqrt T$ holds for independent returns and modest Sharpe ratios.`

12. `l4-t-test.json` | `screens[9].prose` (last sentence) | imprecise, minor | "You met this in skill versus luck." No lesson has that name. The result is in Limit Theorems, `l12-skill-or-luck`, titled "How many trades until skill shows?". | `app/content/courses/limits-thm/course.json` lesson names. | `You met this in Limit Theorems, in *How many trades until skill shows?*`

13. `l3-p-value.json` | `screens[8].feedback.generic` | imprecise, minor | "a two-sided p-value must not change sign". Without `abs` the value for a negative $z$ does not change sign; it exceeds 1 (1.947 at $z = -1.936$). | `2 * (1 - phi(-1.936)) = 1.947`. | `Some tests failed. Check a negative $z$: a two-sided p-value must be the same for $z$ and $-z$.`

## Watch list

- **Slip values.** All 395 numeric and range `wrong[]` entries (lessons, quizzes, sets, fluency templates) were recomputed from the mistake their line names. One fails (finding 1). `problems-1` phone-battery part 2 `carried` stores 3.399 for a true 3.3995; its band of 0.005 takes it, so no finding.
- **Keys, accept lines, printed figures.** Every key recomputes. Each accept line was checked against its own tolerance. Eight printed sums or products are false at printed precision (finding 3). All 11 validator `[shown-arithmetic]`, `[float-example]` and `[wrong-band]` warnings on these files were followed: seven are in finding 3, three in finding 2, and `l12` `screens[3].widget.wrong[1]` (band 0.0005 on a slip of 0.0455) is harmless because 0.05 at two places is far from the key.
- **Canvas hints and feedback that quote a label or position.** Checked against the canvas state and slider steps: `l2` screen 1 (tail 0.0228 at $\bar x = 0.20\%$, still 0.0287 at 0.19%), `l3` screen 1 (0.0505 at 1.64, 0.0495 at 1.65, both steps inside the band), `l4` screens 1 and 3 (0.0408 at 9 degrees of freedom; 0.0251 at 2.26 and 0.0247 at 2.27), `l5` screen 4 (caption reads 0.100 at 1.22, and the `too-high` and `too-low` ranges do not touch the band), `l6` screens 1 and 4 (0.35, 0.64, 0.99; 154 short, 155 enough), `l8` screen 1 ($t$ 1.45 at 60 days, 1.96 at 110), `l9` screen 4 (drag point snaps to whole $N$; 0.487, 0.512, 0.401), `l10` screen 0 (0.049 at 0.0025, 0.058 at the next step), `l11` screen 5 (the approximation in the curve gives 1.38 at $N = 50$), `l12` screen 9 (the point `p50` the hint names exists). The four seeded simulations were replayed with the engine's own generator (`js/engine/sim.js`): 57 of 1,000 seasons, 642 of 1,000 families, mean best 1.12 with share 0.724, and winners averaging 1.00 then 0.03.
- **Code widgets.** Nine widgets, 77 programs of mine (50 wrong, 27 correct alternatives) run through the page grader (`grade-all.mjs --file <copy with mutants> --code`). Every `feedback.byKey.test-N` line is reached: `l3` `test-1` (tail not doubled) and `test-4` (no `abs`); `l4` `test-1` (`sd / n`, or $\sqrt{n-1}$), `test-2` (not doubled, `n` degrees of freedom, normal tail), `test-6` (no `abs`); `homework-1` `test-4` (no cap) and `test-3` (upper tail doubled). All 27 correct alternatives pass (`erfc`, `norm.sf`, `1 - cdf`, `statistics`, NumPy scalars and lists of NumPy integers, `ttest_ind`, `ttest_rel`, `binomtest`, `false_discovery_control`, `zip(strict=True)`). Two programs that differ from the model pass every test: `bh_adjusted` with no cap (finding 10, the cap is redundant) and `bh_reject` with a strict `<` (no hidden test has a $p$ exactly on its bar; harmless for continuous $p$-values, noted for the inbox). The one grader failure is the float example of finding 2.
- **Lesson pointers.** Twenty checked against the level map and other courses. One misses (finding 12). "Last lesson's strategy" (`l3`), the base-rates lesson of Conditional Probability (`l5`), *The rules every probability obeys* (`l10`), *Survivorship bias* (`l12`), the prosecutor's fallacy (`l3`) and "Level 3 shows how to correct for it" (`l7`) all resolve.
- **Hypotheses a learner would drop; conventions.** Normality for the $t$ distribution (finding 4), independence for the Sharpe standard error (finding 11), independence for BH (stated at `l10` screen 5 and in `problems-3`), independence for $1 - (1 - \alpha)^N$ (stated on every use), one- against two-sided (stated on every item except finding 9), reject when $p \le \alpha$ (said once at `l3` screen 4 and used consistently), sample sd with $n - 1$ (stated where first used), Sharpe ratio net of the risk-free rate (stated in Limit Theorems `l12`, taken as 0).

## Overlap with earlier reads

Read after commit `415daf2` (the blind ledger, findings and script): `docs/reviews/review-1.6.md` (second read of the topic, testing section and fix pass items 14 to 28), `docs/reviews/review-problems-1.6-b.md` (`problems-1` to `problems-3`), `docs/reviews/review-holes-1.6-2.1.md` (level 4 and its fluency sets only, so out of scope), and the author reports `docs/reports/fluency-testing.md` and `docs/reports/problems-testing.md`. `docs/reports/concept-audit-log.md` has no earlier audit row for testing: this is the first audit of these levels.

Conceptual findings of the earlier reads on this scope, counted from their text: five. `review-problems-1.6-b.md` finding 1 (a threshold asked "at most" but keyed rounded up) and the four parts of its finding 7 (normality left out of two $t$ problems, the $z$ sample-size formula used for a paired $t$ design, independence left out of a family-wise figure, "about 5%" for Bonferroni's "at most 5%"). All five were fixed before commit `09e7679`, and the fixed text is `correct` in my ledger. The 15 testing notes of `review-1.6.md` are arithmetic, provenance, tolerance and voice notes (a table $z$ of 1.46 for 1.45, "$6.18 \times 400 \approx 2{,}473$", "2.6% smaller", unnamed seeds, overlapping bands, missing `byKey` lines); none is a conceptual finding, and all were fixed.

| Conceptual findings | count |
|---|---|
| Found by this audit only | 13 |
| Found by an earlier read only (all fixed before this read) | 5 |
| Found by both at the same site | 0 |

Same class, different site: two of my findings repeat a class an earlier read had raised elsewhere. Finding 4 (normality for the $t$ distribution, in `l4`) is the class of `review-problems-1.6-b.md` finding 7, which fixed `problems-1` and `problems-2` but did not look at the lesson that teaches the rule. Finding 3 (printed arithmetic) is the class of `review-1.6.md`'s "$6.18 \times 400$" note; with this audit that class has three sightings in `docs/reviews` for this course, and the validator's `[shown-arithmetic]` rule already exists for it.

All three `wrong` findings (1, 2 and 3; 11 ledger rows) are new to every earlier read. The validator already warns on finding 2 and on seven of the eight sites of finding 3, so only finding 1 and the `review-3` site of finding 3 were unknown to every check as well.

## Gates

- `node tools/validate.mjs`: 0 errors, 6,443 warnings (whole repository; on these 23 files: 7 `[shown-arithmetic]`, 3 `[float-example]`, 1 `[wrong-band]`, the rest `[key-length]` and voice notes).
- `node tools/run-number-scripts.mjs --only testing` with the venv Python: 4 of 507 scripts ran, 4 passed, 0 new failures.
- `node tools/grade-all.mjs --file <each of the 23 files> --local-cdn <pkgs>`: 317 widgets and 4 fluency templates, 0 failures.
- `node tools/grade-all.mjs --file <path> --code --local-cdn <pkgs>` on the nine files with a code widget: eight report 0 failures; `l3-p-value.json` reports `examples-fail` 1 (finding 2).
- `docs/reports/testing-L1-3-concepts.py` with the venv Python: 391 checks, 9 failed, exit 1. The nine are findings 1 (one check), 2 (one) and 3 (seven strings); they pass once the fixes above are applied.
- No playthrough: content is unchanged.

## Fix pass

Fixer: Opus, branch `fix14-testing-1-3` from `8178444`. Keys unchanged. One slip value changed (finding 1, shown wrong). One rubric line broadened (finding 5). No tests changed or added; one `mutants` entry added (`l3` code widget, no `abs`, test 4).

1. fixed | $1 - 0.95^{10} = 0.401263$ and $0.95^{10} = 0.598737$ (computed); `pow` now stores 0.401263, new `pow-only` 0.598737 with its own line. Slip value changed because the finding shows it wrong.
2. fixed | `"compare": "isclose"` on the three float examples (`l3` s8, `l4` s8, `homework-1` i5); solution untouched; `grade-all --code` 0 failures, `[float-example]` cleared.
3. fixed | each sum recomputed: 2(0.05766) = 0.1153, 2(0.02643) = 0.0529, $1.5\sqrt 2 = 2.121$, $(2.94/1.2)^2 = 6.0025$, $2.487^2 = 6.1852$ and $(1.6449 + 0.8416)^2 = 6.1826$, $3.29^2 = 10.824$, $400 \times 0.0093 = 3.72$; `[shown-arithmetic]` cleared.
4. fixed differently | $t_{n-1}$ is exact for IID normal data (Casella and Berger 5.3.1); my simulation: 8 lognormal months reject 16.9%, exponential 10.5%, normal 5.1%. Condition stated where $t$ first appears and where lines rely on it: `l4` s0 prose (normal returns) and option `mean` why, s1, s2 and s7 prose, `summary.ideas[0]`, `summary.formula.note` ("can be well off", not "a rough guide", given 17% against 5%).
5. fixed differently | Composite nulls are legitimate (Casella and Berger 8.1, size of $\theta \le \theta_0$ attained at $\theta_0$ for monotone likelihood ratio). Added the range-null sentence to `l1` s7 prose; rewrote s6 key text and step hint as "the dull story, $p = 0.5$"; s7 option `range` why now says it is her claim; s7 generic as proposed; `homework-1` i7 model notes the edge; rubric lines 1 and 2 accept $\mu \le 0$ (so a learner writing it is not marked down); `problems-1` explain says "Here".
6. fixed differently | BH Theorem 1 bounds $E[V/R]$, not $V$ given $R$. `l10` s8 last sentence rewritten (shortened to under 20 words); `homework-3` i6 question, label, correct line and explanation reworded as a 10% share of 40; key 4 kept.
7. fixed differently | Option text "statistically significant but too small to matter"; the explanation's "probably not zero" is the same posterior reading, so it now says a gain this large would be very rare if the true gain were zero.
8. fixed | HLZ (2016) catalogue includes working papers; "researchers had reported over 300".
9. fixed | $1 - \Phi(3.162) = 0.00078$, two-sided 0.00157; "one-sided" added in feedback and explanation.
10. fixed | the minimum over $j \ge k$ includes $j = n$, giving $p_{(n)} \le 1$; explanation and `how` reworded as proposed (slightly: "never exceeds 1").
11. fixed | Lo (2002): $\sqrt{(1 + \mathrm{SR}^2/2)/T}$ for IID returns; independence added to s2 prose and the summary note.
12. fixed | `limits-thm/course.json` names the course "Distributions and Limit Theorems" and the lesson "How many trades until skill shows?"; pointer uses both.
13. fixed | $2(1 - \Phi(1.936)) = 1.947$ at $z = -1.936$, so the value exceeds 1 rather than changing sign; generic line as proposed; mutant added for it.

Concepts script: check `F3.h2.i2` searched for the substring `2.487^2 = 6.18`, which the corrected text `2.487^2 = 6.185` still contains; it now searches for `2.487^2 = 6.18$` (the closing dollar of the old span). Script exits 0 (391 checks, 0 failed).

Gates: validator 0 errors (no `[shown-arithmetic]` or `[float-example]` left on these files); `run-number-scripts --only testing` 4 of 4 passed; voice scan 35 on the 13 files 0 and 0; `grade-all --file --code` 0 failures on all 13 changed files; playthrough desktop and `--mobile` all passed on the 13 changed files (`problems-1` via `--problems`).

## Fix-pass read (round 1 fix)

Reader: the round 2 auditor, after the blind round 2 findings were committed (`96abd11`). Read: `git diff 8178444..4ddfec4 -- app/content/courses/testing/` (13 files, 63 insertions, 45 deletions). Each new or changed content string is one row, with the verdicts and basis of the auditor brief. Figures were recomputed in `docs/reports/testing-L1-3-concepts-r2.py`; the code rows were run under the page grader.

| file | JSON path | new text (short) | verdict | basis |
|---|---|---|---|---|
| `homework-1` | `items[5].widget.examples[0].compare` | `isclose` on the float example | correct | Example and solution agree to 1e-9; `grade-all --code` 0 failures |
| `homework-1` | `items[7].model` (part 1) | "The null fixes one value ...; a null written as $\mu \le 0$ is tested at its edge, $\mu = 0$. A test can only reject its null" | correct | Casella and Berger 8.3.2: the size of a one-sided test of a composite null is attained at the boundary |
| `homework-1` | `items[7].rubric[0]`, `rubric[1]` | "(or $\mu \le 0$)", "(or is tested at its edge)" | correct | Same |
| `homework-2` | `items[2].explain.text` | "$2.487^2 = 6.185$, or 6.18 with unrounded $z$ values" | correct | $2.487^2 = 6.1852$; $(1.64485 + 0.84162)^2 = 6.1826$ |
| `homework-3` | `items[3].widget.accept` | "$(3.29 / 1.0)^2 = 10.82$" | correct | $3.29^2 = 10.824$ |
| `homework-3` | `items[5].widget.how` | "shuffled input, ties and large $p$-values" | correct | Tests 2, 5 and 7 are those cases |
| `homework-3` | `items[5].explain.text` | "The cap at 1 is only a safeguard: the largest rank gives $p_{(n)}$ itself, so the running minimum never exceeds 1" | correct | Derivation; a program with no cap passes all 10 hidden tests under the page grader |
| `homework-3` | `items[6].question`, `label`, `feedback.correct` | "The 10% bound is on the average false share of the rejections. What count of the 40 does a 10% share come to?" | correct | Benjamini and Hochberg (1995), Theorem 1; $0.10 \times 40 = 4$ |
| `homework-3` | `items[6].explain.text` | "bounds the average share ... at 10%, taken over many such screens. ... It is no promise about this one screen" | correct | Same theorem. The independence condition is stated once, in `l10` screen 6 and in `problems-3`; the bound also holds under positive dependence (Benjamini and Yekutieli 2001), so it is not repeated here |
| `l1` | `screens[4].widget.accept`, `screens[4].explain.text` | "$0.05766 + 0.05766 = 0.1153$" | correct | $2 \times 0.057659 = 0.115318$ |
| `l1` | `screens[6].widget.options[0].text`, `screens[6].hints[2].text` | "$H_0$ should be the dull story, $p = 0.5$, which gives one chart to measure surprise against" | correct | Casella and Berger 8.1; no claim that a null must be a point |
| `l1` | `screens[7].prose` | "Some books write a one-sided null as a range, $p \le p_0$; it is still tested at its edge, $p = p_0$" | correct | Casella and Berger 8.3.2 (the binomial family has a monotone likelihood ratio) |
| `l1` | `screens[7].widget.options[1].why` | "That is her claim, and the claim goes in $H_1$. The null gives the one chart we measure surprise against" | correct | True for the lesson's trader. The option no longer says a range cannot be a null |
| `l1` | `screens[7].feedback.generic` | "Here a null names one value of the true parameter" | correct | "Here" marks the course convention |
| `l10` | `screens[8].explain.text` | "Held at 10%, FDR means the false share of rejections averages at most 10% over many such screens" | correct | Benjamini and Hochberg (1995); Monte Carlo `MC l10.s5` (FDR 0.035 against the bound 0.035 with 28 of 40 nulls true) |
| `l10` | `quiz[3].widget.wrong[pow]` | value 0.401263 for "You raised 0.95 to the power 10" | correct | $1 - 0.95^{10} = 0.401263$ |
| `l10` | `quiz[3].widget.wrong[pow-only]`, `feedback.byKey.pow-only` | value 0.598737, "That is $0.95^{10}$. Use the power $1/10$, then subtract from 1" | correct | $0.95^{10} = 0.598737$; the two bands do not meet |
| `l11` | `screens[0].explain.text` | "So 1.5 sits $1.5\sqrt 2 = 2.12$ spreads above 0" | correct | 2.1213 |
| `l11` | `screens[2].prose` | "The $1/\sqrt T$ assumes returns that are independent from one period to the next" | correct | Lo (2002); Monte Carlo `MC l11` (sd 0.707 over 2 years of daily returns) |
| `l11` | `screens[10].widget.accept` | "$(2.94 / 1.2)^2 = 6.00$" | correct | 6.0025 |
| `l11` | `summary.formula.note` | "holds for independent returns and modest Sharpe ratios" | correct | Lo (2002): $\sqrt{(1 + \mathrm{SR}^2/2)/T}$ |
| `l12` | `screens[3].prose` | "By 2012, researchers had reported over 300 return factors" | correct | Harvey, Liu and Zhu (2016): 316 factors, working papers included |
| `l3` | `screens[4].explain.text` | "$0.02643 + 0.02643 = 0.0529$" | correct | $2(1 - \Phi(1.936)) = 0.05287$ |
| `l3` | `screens[8].widget.examples[0].compare` | `isclose` | correct | As for `homework-1` |
| `l3` | `screens[8].widget.mutants[0]` | no-`abs` program, test 4, "1.947 at $z = -1.936$" | correct | Page grader: first failing key `test-4`; $2(1 - \Phi(-1.936)) = 1.947$ |
| `l3` | `screens[8].feedback.generic` | "a two-sided p-value must be the same for $z$ and $-z$" | correct | Symmetry of $2(1 - \Phi(\lvert z\rvert))$ |
| `l4` | `screens[0].prose` | "three funds with no skill and normal returns" | correct | Casella and Berger, Theorem 5.3.1; Monte Carlo 9.1% |
| `l4` | `screens[0].widget.options[3].why` | "With normal returns the answer then depends only on $n$" | correct | The $t_{n-1}$ law is free of $\mu$ and $\sigma$ |
| `l4` | `screens[1].prose`, `screens[2].prose` | "for independent normal returns" | correct | Same theorem |
| `l4` | `screens[7].prose` | "With $\sigma$ estimated by $s$ and normal data, ... $\sim t_{n-1}$" | correct | Same theorem. The unchanged sentence before it, "With $\sigma$ known, $z$ ... is $N(0, 1)$", now reads as needing no condition: round 2 finding 6 (imprecise, minor), counted there |
| `l4` | `screens[8].widget.examples[0].compare` | `isclose` | correct | As above |
| `l4` | `screens[9].prose` | "You met this in Distributions and Limit Theorems, in *How many trades until skill shows?*" | correct | `limits-thm/course.json` and `l12-skill-or-luck.json` carry those names; the lesson derives $t = \mathrm{SR}\sqrt T$ |
| `l4` | `summary.ideas[0]` | "Under $H_0$, with independent normal data, it follows the $t$ distribution" | correct | Same theorem |
| `l4` | `summary.formula.note` | "exact for independent normal data; with skewed returns and a small $n$ it can be well off" | correct | Monte Carlo `MC l4`: 6 skewed observations reject 11.3% at a nominal 5%, normal 5.0% |
| `l7` | `screens[5].feedback.correct`, `screens[5].explain.text` | "the one-sided $p \approx 0.0008$" | correct | $1 - \Phi(3.162) = 0.00078$ |
| `problems-1` | `items[0].parts[0].explain.text` | "Here the null fixes one value, the label's 750 g" | correct | Course convention, marked by "Here" |
| `review-2` | `items[3].widget.options[0].text` | "The gain is statistically significant but too small to matter" | correct | Wasserstein and Lazar (2016), principle 5 |
| `review-2` | `items[3].explain.text` | "Significance says a gain this large would be very rare if the true gain were zero" | correct | Definition of the p-value (Casella and Berger 8.3.4) |
| `review-3` | `items[7].widget.options[2].why` | "$400 \times 0.0093 = 3.7$, capped at 1" | correct | $2(1 - \Phi(2.6)) = 0.00932$; 3.73 |

Rows: 39. Verdicts: correct 39, wrong 0, imprecise 0, misleading 0, unverified 0. No `wrong` to add to round 2's count. One note for the round 2 fixer: the edit to `l4` `screens[7]` is right in itself, and round 2 finding 6 gives the matching sentence for $z$.

