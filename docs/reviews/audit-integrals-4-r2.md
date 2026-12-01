# Concept audit: integrals level 4, round 2 (blind)

- Commit read: `704bd68` (round 1's fix pass merged). Branch `audit14-integrals-4-r2`.
- Scope: `l14-splitting-fractions`, `l15-circles-and-powers`, `l16-infinite-height`, `l17-solids-of-revolution`, `review-4`, `homework-4`, `problems-4`, `fluency-l14-splitting-fractions` (the only Fluency set on these lessons). Stage 1 (topic 1.3), full ledger.
- Blind: the round 1 audit, its ledger, its concepts script and sweep, `review-*integrals*` and the author reports were not opened until the ledger, the script and the findings below were committed once.
- Ledger: `docs/reports/audit-integrals-4-r2-ledger.md`, 1,213 rows. Script: `docs/reports/integrals-L4-concepts-r2.py`, 665 checks.
- Sources: Stewart, *Calculus* (8th ed.) 6.2, 6.3, 7.1 to 7.4, 7.7, 7.8, 8.1, 8.3, 9.4; Spivak, *Calculus* ch. 3; Casella and Berger, *Statistical Inference*, examples 2.1.9 and 2.2.4; Feller, *An Introduction to Probability Theory and Its Applications* vol. 1, ch. III.4; derivations, quadrature and Monte Carlo in the script.

## Verdict

The level is sound. No definition, theorem, method, convention or graded key is wrong. Every key, every numeric slip and every accept figure recomputes from the mistake its line names. The three `wrong` rows are two last-digit figures. The eight `imprecise` findings are wording, one dropped hypothesis and two pointers.

| severity | serious | minor | total |
|---|---|---|---|
| wrong | 0 | 2 | 2 |
| imprecise | 0 | 8 | 8 |
| misleading | 0 | 0 | 0 |
| total | 0 | 10 | 10 |

Ledger verdicts: 1,197 correct, 3 wrong (findings 1 and 2), 13 imprecise (findings 3 to 10), 0 misleading, 0 unverified.

## Findings

1. `l15-circles-and-powers.json` | `screens[7].widget.wrong[0].value` and `screens[7].explain.text` | wrong, minor | The kept-limits value is printed as 0.6797. It is 0.6798. | With $G(\theta) = \frac{\theta}{2} + \frac{\sin 2\theta}{4}$, $G(\frac{\sqrt3}{2}) - G(0) = 0.433013 + 0.246757 = 0.679769$. With the rounded limit 0.866 that the feedback quotes it is 0.679759. Both round to 0.6798. The slip still routes (band 0.0006). Script check `l15 s7 printed "Keeping the old limits gives 0.6797"` fails. | Set `screens[7].widget.wrong[0].value` to `0.6798`. In `explain.text` replace the second sentence with: `Keeping the old limits gives 0.6798, and dropping $dx$'s factor gives 0.8660.`

2. `l16-infinite-height.json` | `screens[5].hints[2].text` | wrong, minor | "Both ratios are 3.16" does not follow from the column the hint tells the learner to divide. | $0.1911 \div 0.0605 = 3.159$ and $0.0605 \div 0.0191 = 3.168$. The unrounded errors do give 3.162 twice, but hints 1 and 2 name the printed figures. Script check `l16 s5 hint "Both ratios are 3.16"` fails. | Replace with: `The ratios are 3.16 and 3.17, and $\sqrt{10} = 3.162$.`

3. `l15-circles-and-powers.json` | `screens[0].widget.options[1].why`, `screens[0].hints[2].text`, `screens[0].feedback.byKey.parts` | imprecise, minor | The lines say parts "loops" into an integral "as hard as the one you began with". The loop closes. A learner is told a working method fails. | $\frac{x^2}{\sqrt{1-x^2}} = \frac{1}{\sqrt{1-x^2}} - \sqrt{1-x^2}$, so parts gives $2I = \big[x\sqrt{1-x^2}\big]_0^1 + \int_0^1 \frac{dx}{\sqrt{1-x^2}} = \frac{\pi}{2}$ and $I = \frac{\pi}{4}$ (the method of Stewart 7.1 example 4 applied here). What is missing at this point is the arcsine integral, which screen 6 supplies. The key "neither" stands, because no earlier lesson of this course integrates $\frac{1}{\sqrt{1-x^2}}$ (checked: `arcsin` first appears in l15). | `options[1].why`: `Parts gives $x\sqrt{1 - x^2} + \int \frac{x^2}{\sqrt{1 - x^2}}\,dx$. Finishing that needs $\int \frac{dx}{\sqrt{1 - x^2}}$, which we cannot integrate yet.` `hints[2].text`: `Parts trades the square root for $\frac{x^2}{\sqrt{1 - x^2}}$. That needs $\int \frac{dx}{\sqrt{1 - x^2}}$, which we cannot integrate yet.` `feedback.byKey.parts`: `Parts hands you $\int \frac{x^2}{\sqrt{1 - x^2}}\,dx$. That needs $\int \frac{dx}{\sqrt{1 - x^2}}$, which we cannot integrate yet.`

4. `l14-splitting-fractions.json` | `screens[2].prose`, `screens[2].canvas.state.caption`, `screens[2].explain.text` | imprecise, minor | "This holds for every $x$" is stated without its reason, and cover-up then uses exactly the two values, $x = \pm 1$, at which the starting fractions are undefined. Screen 8 writes "for every $x \ne \pm 1$" and then matches coefficients "for every $x$". | The cleared equation is derived only for $x \ne \pm 1$. It holds at $\pm 1$ because two polynomials that agree at infinitely many points are the same polynomial (Spivak ch. 3, problem 7; Stewart 7.4 note after example 2). The method is right; the hypothesis a learner would ask about is missing. | Replace `screens[2].explain.text` with: `Setting $x = -1$ removes the $A$ term and leaves $1 = -2B$, so $B = -\tfrac12$. Setting $x = 1$ removed $B$ and gave $A = \tfrac12$. The fractions are undefined at $x = \pm 1$, but the cleared equation is between polynomials, which agree everywhere once they agree at every other $x$.`

5. `l14-splitting-fractions.json` | `summary.ideas[1]` | imprecise, minor | "Cover-up finds each constant by setting $x$ to a root." It does not. | In screen 4 cover-up gave $B$ and $C$ but not $A$, which the lesson found from $x = 1$. Cover-up gives only the constant over the highest power of each linear factor (Stewart 7.4 cases II and III need a further equation). | Replace `summary.ideas[1]` with: `Cover-up finds the constant over the highest power of each linear factor by setting $x$ to its root, and other values of $x$ find any constants left. A repeated factor needs a piece for every power, and a top of equal degree needs division first.`

6. `l15-circles-and-powers.json` | `screens[11].canvas.state.caption`, `screens[11].explain.text` | imprecise, minor | "Each tenfold step in $b$ adds the same amount" and "adds $\frac{\ln 10}{\pi} \approx 0.733$ each time". The printed column adds 0.7314, then 0.7329, then 0.7329. | The step is $\frac{1}{2\pi}\ln\frac{1 + 100b^2}{1 + b^2}$, which tends to $\frac{\ln 10}{\pi}$ and is 0.7314 from $b = 10$. Hint 2 already says "about". Script check `l15 s11 caption` fails. | `caption`: `Each tenfold step in $b$ adds about 0.73`. First sentence of `explain.text`: `The column adds close to $\frac{\ln 10}{\pi} \approx 0.733$ each time $b$ is multiplied by 10, forever.`

7. `l16-infinite-height.json` | `screens[0].widget.options[2].why` | imprecise, minor | "The caption passes 1 by $a = 0.25$." At $a = 0.25$ the caption reads exactly 1.0000, which is the reading that suggests the wrong option. | $2 - 2\sqrt{0.25} = 1$. The next stop, $a = 0.1$, reads 1.3675. The `byKey.one` line already puts it correctly. | Replace the second sentence with: `The curve is above 1 for $x < 1$, and the caption reads 1.0000 at $a = 0.25$ and 1.3675 at $a = 0.1$.`

8. `l17-solids-of-revolution.json` | `screens[8].prose` (and by reference `summary.formula.note`) | imprecise, minor | The shell formula $V = \int_a^b 2\pi x\,f(x)\,dx$ is stated with no condition. | It needs $0 \le a < b$ and $f \ge 0$ (Stewart 6.3 formula 2 states both). On $[-1, 1]$ with $f(x) = 1 - x^2$ it returns 0. The disc formula has no such condition, so the pair reads as equally general. Every example in the level has $a \ge 0$ and $f \ge 0$, so no key is affected. | Replace the last sentence of `screens[8].prose` with: `About the $y$-axis, strips along are shells: $V = \int_a^b 2\pi x\,f(x)\,dx$, for $0 \le a < b$ and $f \ge 0$.`

9. `l16-infinite-height.json` | `screens[2].prose` | imprecise, minor | "And $a\ln a \to 0$ (limits l16)." Limits l16 teaches the rule for $\frac00$ and $\frac{\infty}{\infty}$. The product $a\ln a$ is neither until it is rewritten, and that limit is worked only in limits `homework-4`. | Level map: limits l16 is `l16-both-to-zero`; its text has $\frac{\ln x}{x}$ at infinity but not $x\ln x$ at 0. | Replace the last sentence with: `And $a\ln a = \frac{\ln a}{1/a} \to 0$, by the rule in limits l16.`

10. `l17-solids-of-revolution.json` | `screens[11].feedback.correct` | imprecise, minor | "the same value multivar l16 found" points backwards at a lesson that comes later. | `curriculum.json` orders topic 1.3 as limits, integrals, taylor, multivar. Multivar l16 (`l16-bell-curve-area`) does reach $\pi$ by polar coordinates, so only the tense is off. | Replace with: `$\pi$, the same value multivar l16 finds with polar coordinates.`

## Watch list

- Numeric slips: all 142 numeric `wrong[]` values in the eight files were recomputed from the mistake their `byKey` line names (script `slip(...)` checks). One is off in its last digit (finding 1). None names a mistake that gives another value. The `no-two-pi` slip of l16 screen 11 is 0.3217 against $\arcsin\sqrt{0.1} = 0.32175$; its band catches both roundings and hint 3 prints 0.3218, so no finding.
- Keys, accept figures, printed figures: every key equals its recomputed value at the printed precision. Every accept line states the value its key holds. The printed tables (trapezium, midpoint, Cauchy partial means) recompute row by row. Two printed figures fail (findings 1 and 2) and one caption overstates (finding 6).
- Canvas hints and feedback that quote a reading: l14 screen 1 (0.333 at $x = 2$), l14 screen 4 (0.50 at $x = 1$), l15 screen 1 (0.697, 0.717, 0.283 at $\theta = 0.8$; the control runs 0.05 to 1.5 in steps of 0.05, so 0.80 is a stop), l16 screen 0 (stops 0.5, 0.25, 0.1, 0.01, 0.001, 0.0001 give every quoted reading), l16 screen 6 (stop 0.02 gives 49.00). All render. No drag-point widget in scope.
- Code widget (l16 screen 4, `midpoint`): solution passes the 7 tests, starter fails test 1, the three mutant symptoms (0.21875, 0.46875, 0.34375) recompute. Under the page grader (Pyodide 0.27.7 through `tools/code-runner.mjs`): 7 of 9 codings of a wrong centre fail test 1 first, and the two that do not (`h = b / n`, centre without `a`) are not strip-end mistakes, so the `test-1` line holds. Three programs that return the midpoint sum but also call $f$ at a strip end fail test 6 first with the `ZeroDivisionError`, so the `test-6` line holds. Six correct alternatives pass (generator sum, running `x += h`, edge average, `while x < b`, `math.fsum`, `h` inside the loop). Simpson, two-point Gauss, centres at $(i + 0.4999)h$ and a result rounded to 6 places are all caught. No wrong program passes every test. The console traceback (line 7 of l12's `trapezium`, the message text) is reproduced.
- Lesson pointers: l9 ($\ln|u|$, $u = x^2 + 1$), l10 (parts), l11 (limit at infinity, perpetuity, $p > 1$, $\int_1^\infty x^{-2} = 1$), l12 (trapezium, no elementary formula), l14 and l15 (from l16, homework and review), limits l19 (inverse derivatives), conditional l10 (log-odds), topic 1.5 (chi-square area in limits-thm l15, law of large numbers), Markov Chains and Random Walks: all match the level maps. Two pointers are loose (findings 9 and 10).
- Hypotheses and conventions: $\sqrt{1 - \sin^2\theta} = \cos\theta$ is tied to the range of $\theta$ in l15 screen 8 and homework item 2. Comparison is stated for positive integrands. Whole-line integrals are split, with "both must converge". The angle in l15 screen 1 is measured from the vertical and says so. Logarithms are natural throughout. Two hypotheses are dropped (findings 4 and 8).

## Empirical checks (script)

- Mean of 400 standard Cauchy draws, 20,000 replications: quartiles $-1.00$ and $1.00$ within 0.06, $P(|\bar X| \le 1) = 0.5$ within 0.015. A normal mean of 400 has the interquartile range $2 \times 0.6745 / 20$. So "Cauchy averages stay Cauchy" holds and its negation is excluded.
- $P(Z^2 \le 1) = 0.6827$ from 400,000 draws, within 0.004.
- Arcsine law: 20,000 fair walks of 2,000 steps. The share of time on the positive side is at most 0.1 on about 20.5% of paths and at least 0.9 on about as many (each within 0.012 of 0.2048), against 10% for a uniform share.
- Midpoint error: ratio $\sqrt{10}$ per tenfold $n$ for $x^{-1/2}$ and 100 for $\cos x$. The first strip carries 97% of the error.
- Logistic shares: the differential equations of l14 screen 10 and homework item 8 (`h-logistic`) solved numerically reach 50% at 4.39 months and 95% at 7.36 months.

## Overlap with earlier reads

Read after commit `bfcadbe` held the ledger, the script and the findings: `docs/reviews/audit-integrals-4.md` (round 1, 14 findings and its fix pass), its overlap section on the problem-set reads (`review-problems-1.3-c`, `review-delta-problems-aa-2`, `review-delta-ac-3`), and the row for L4 in `docs/reports/concept-audit-log.md`.

| conceptual findings | count |
|---|---|
| this audit only | 10 |
| earlier reads only | 15 (round 1's 14 and one problem-set finding; all fixed before this read, so none could be found again) |
| both | 0 |

- New `wrong` not found by any earlier read: 2 (findings 1 and 2), both minor last-digit figures. Neither is a definition, method, convention or key.
- None of the ten findings sits on a sentence the round 1 fix pass wrote. Every fix-pass sentence named in round 1's fix list (l14 `summary.ideas[0]`; l15 `screens[8]` caption, `screens[10]` prose, `normal-habit` and explanation; l16 `screens[3]`, `screens[4]` console and test lines, `screens[11]` prose, `quiz[1]` option 4; l17 `screens[1]`, `screens[4]`, `screens[8]` first sentence, `screens[11]` explanation, summary; review-4 item 6; homework-4 items 6 and 9) is a ledger row here with verdict `correct`. Finding 8 is on the unchanged formula sentence of l17 `screens[8]`.
- Round 1's finding 13 said no natural coding fails test 6 first. With the reworded line ("Check that no call reaches $x = 0$") this read found the class it fits: a correct midpoint sum that also calls $f$ at a strip end (three codings, all `test-6`). The two reads agree that the line is true of its test.
- Round 1 judged the first-strip constant 0.59 against the whole error 0.605 as within "about"; this read agrees (97%).

## Gates

- `node tools/validate.mjs`: 0 errors (6,441 warnings, none new: no content was edited).
- `node tools/run-number-scripts.mjs --only integrals` with the venv Python: 5 of 507 scripts, 5 passed, 0 new failures.
- `node tools/grade-all.mjs --code --local-cdn <pkgs> --file ...` on all eight files: 128 widgets and 1 Python code widget, 0 failures.
- `docs/reports/integrals-L4-concepts-r2.py`: 665 checks, 3 failing, exit 1. The three are findings 1, 2 and 6 and will pass once those fixes are applied. With `ZQ_LOCAL_CDN` set the script also runs the page-harness sweep (12 programs, all as expected).

## Fix pass

Fixer: Opus, branch `fix14-integrals-4-r2` from `b989882`. No key, accept line, tolerance or hidden test changed; one slip value changed (finding 1).

1. fixed | $G(\theta) = \frac{\theta}{2} + \frac{\sin 2\theta}{4}$ recomputed: $G(\frac{\sqrt3}{2}) = 0.679769$, $G(0.866) = 0.679759$, both 0.6798; the `kept-limits` slip value moves 0.6797 to 0.6798 (band 0.0006 unchanged) and the explanation prints 0.6798.
2. fixed | $0.1911 / 0.0605 = 3.1587$ and $0.0605 / 0.0191 = 3.1675$ from the printed column; hint now reads "The ratios are 3.16 and 3.17, both close to $\sqrt{10} = 3.162$".
3. fixed differently | Parts gives $2I = x\sqrt{1-x^2} + \int \frac{dx}{\sqrt{1-x^2}}$, so the loop closes once the arcsine is known. Limits l19 already teaches $\frac{d}{dx}\arcsin x = \frac{1}{\sqrt{1-x^2}}$, so "cannot integrate" overstates; the three lines now say the integral is one "this course has not integrated yet" (true: l14 defers the arctan case to l15, and no integral of $\frac{1}{\sqrt{1-x^2}}$ precedes l15). `feedback.correct` "Neither works" changed to "Neither finishes it with the integrals met so far", since it made the same claim. Key unchanged.
4. fixed differently | The cleared equation is derived for $x \ne \pm 1$; two polynomials agreeing at infinitely many points are equal (a nonzero polynomial of degree $n$ has at most $n$ roots). Third sentence of the explanation now reads "The fractions fail at $x = \pm 1$, but polynomials that agree at all other $x$ also agree there." (shorter than the auditor's text, under the 20-word target).
5. fixed | Heaviside cover-up isolates only the coefficient over the highest power of each linear factor; in screen 4 $A$ over $x$ is not reached by cover-up (check: $x = 1$ in $1 = Ax(x+1) + B(x+1) + Cx^2$ gives $1 = 2A + 3$, $A = -1$). Auditor's sentence applied.
6. fixed | Step $b \to 10b$ is $\frac{1}{2\pi}\ln\frac{1+100b^2}{1+b^2}$: 0.7314 at $b = 10$, 0.7329 at 100 and 1,000, limit $\frac{\ln 10}{\pi} = 0.7329$. Caption "adds about 0.73", explanation "adds close to". Hint 3 "a fixed step" made the same claim and now reads "nearly the same step".
7. fixed | Caption formula $2 - 2\sqrt a$: 1.0000 at $a = 0.25$, 1.3675 at $a = 0.1$ (both control stops). Auditor's sentence applied.
8. fixed | Stewart 6.3 states the shell formula for $0 \le a < b$ over a region under $f \ge 0$; on $[-1, 1]$ with $1 - x^2$ the integrand is odd and the formula gives 0. Condition added to `screens[8].prose` and to `summary.formula.note`.
9. fixed | Limits l16 (`l16-both-to-zero`) states the rule for $\frac{\infty}{\infty}$; $\frac{\ln a}{1/a}$ is that form as $a \to 0^+$ and the rule gives $\frac{1/a}{-1/a^2} = -a \to 0$. Auditor's sentence applied.
10. fixed | `curriculum.json` orders 1.3 as limits, integrals, taylor, multivar, and multivar `l16-bell-curve-area` reaches $\pi$ by polar coordinates; "found" changed to "finds".

Concepts script: the three failing checks compared hardcoded copies of the old sentences (0.6797, "same amount", "both 3.16"), so no fix could make them pass; they now read the printed figure, caption and ratios from the content and recompute them. Gates: validator 0 errors (6,441 warnings, none new); concepts script 665 checks, 0 failing, with the Pyodide sweep; number scripts 5 of 5 passed; playthrough of l14, l15, l16, l17 green desktop and `--mobile`; `grade-all --file` on the four files 0 failures (l16 with its Python widget); voice scan 35 clean.

## Fix-pass read (round 2 fix)

Read by the round 3 auditor after its blind commit (`f879f56`), from `git diff b989882..e76e25c -- app/content/courses/integrals/`. The diff changes 17 strings in four lessons. Each is a ledger row below. Result: 17 correct, 0 wrong, 0 imprecise, 0 misleading. Nothing goes back to the fixer, and nothing is added to round 3's count of `wrong`.

| file | JSON path | new text (short) | verdict | basis |
|---|---|---|---|---|
| l14-splitting-fractions.json | `screens[2].explain.text` | "The fractions fail at $x = \pm 1$, but polynomials that agree at all other $x$ also agree there." | correct | A non-zero polynomial of degree $n$ has at most $n$ roots, so two that agree at infinitely many points are equal (Spivak, *Calculus* ch. 3 problem 7). |
| l14-splitting-fractions.json | `summary.ideas[1]` | "Cover-up finds the constant over the highest power of each linear factor ... other values of $x$ find any constants left." | correct | Stewart 7.4 case II: for $\frac{1}{x^2(x+1)}$ cover-up gives $B$ and $C$; $x = 1$ gives $1 = 2A + 3$, so $A = -1$. |
| l15-circles-and-powers.json | `screens[0].widget.options[1].why` | "Finishing that needs $\int \frac{dx}{\sqrt{1 - x^2}}$, which this course has not integrated yet." | correct | $\frac{x^2}{\sqrt{1-x^2}} = \frac{1}{\sqrt{1-x^2}} - \sqrt{1-x^2}$ (r3 script `l15 s0 parts identity`); no integral of $\frac{1}{\sqrt{1-x^2}}$ in integrals l1 to l14. |
| l15-circles-and-powers.json | `screens[0].hints[2].text` | "Parts trades the square root for $\frac{x^2}{\sqrt{1 - x^2}}$. Finishing that needs ..." | correct | Same identity; parts with $u = \sqrt{1-x^2}$, $dv = dx$ gives $x\sqrt{1-x^2} + \int \frac{x^2}{\sqrt{1-x^2}}dx$. |
| l15-circles-and-powers.json | `screens[0].feedback.correct` | "Neither finishes it with the integrals met so far." | correct | Substitution $u = 1 - x^2$ leaves a stray $x$; parts needs the arcsine integral, first met on screen 7 of this lesson. |
| l15-circles-and-powers.json | `screens[0].feedback.byKey.parts` | "Parts hands you $\int \frac{x^2}{\sqrt{1 - x^2}}\,dx$. Finishing that needs ..." | correct | As the option's `why`. |
| l15-circles-and-powers.json | `screens[7].widget.wrong[0].value` | 0.6798 | correct | $G(\frac{\sqrt3}{2}) = 0.433013 + 0.246757 = 0.679769$ with $G(\theta) = \frac{\theta}{2} + \frac{\sin 2\theta}{4}$ (r3 script `l15 s7 slip kept-limits`). |
| l15-circles-and-powers.json | `screens[7].explain.text` | "Keeping the old limits gives 0.6798, and dropping $dx$'s factor gives 0.8660." | correct | Same value; $\sin\frac{\pi}{3} = 0.8660$. |
| l15-circles-and-powers.json | `screens[11].canvas.state.caption` | "Each tenfold step in $b$ adds about 0.73" | correct | Printed column steps: 0.7314, 0.7329, 0.7329 (r3 script `l15 s11 row`). |
| l15-circles-and-powers.json | `screens[11].hints[2].text` | "A column that grows by nearly the same step per factor of ten has no limit." | correct | Steps bounded below by 0.73, so partial values exceed any bound; $\frac{\ln(1+b^2)}{2\pi} \to \infty$. |
| l15-circles-and-powers.json | `screens[11].explain.text` | "The column adds close to $\frac{\ln 10}{\pi} \approx 0.733$ each time $b$ is multiplied by 10, forever." | correct | Step is $\frac{1}{2\pi}\ln\frac{1+100b^2}{1+b^2} \to \frac{\ln 10}{\pi} = 0.7329$. |
| l16-infinite-height.json | `screens[0].widget.options[2].why` | "the caption reads 1.0000 at $a = 0.25$ and 1.3675 at $a = 0.1$" | correct | $2 - 2\sqrt{0.25} = 1$, $2 - 2\sqrt{0.1} = 1.3675$; both are slider stops (r3 script `l16 s0 hint stops exist`). |
| l16-infinite-height.json | `screens[2].prose` | "And $a\ln a = \frac{\ln a}{1/a} \to 0$, by the rule in limits l16." | correct | Form $\frac{-\infty}{\infty}$; L'Hôpital gives $\frac{1/a}{-1/a^2} = -a \to 0$ (Stewart 4.4 example 6). Limits l16 screens 6 and 8 state the rule for $\frac{\infty}{\infty}$. Limits L4 is not on a `requires` edge of integrals L4: round 3 finding 2, which concerns `course.json`, not this sentence. |
| l16-infinite-height.json | `screens[5].hints[2].text` | "The ratios are 3.16 and 3.17, both close to $\sqrt{10} = 3.162$." | correct | $0.1911 \div 0.0605 = 3.159$, $0.0605 \div 0.0191 = 3.168$ (r3 script `l16 s5 ratios near sqrt 10`). |
| l17-solids-of-revolution.json | `screens[8].prose` | "... shells: $V = \int_a^b 2\pi x\,f(x)\,dx$, for $0 \le a < b$ and $f \ge 0$." | correct | Stewart 6.3 formula 2 carries both conditions. |
| l17-solids-of-revolution.json | `screens[11].feedback.correct` | "$\pi$, the same value multivar l16 finds with polar coordinates." | correct | multivar `l16-bell-curve-area` is in multivar L4, after integrals in `curriculum.json` topic 1.3; present tense fits. |
| l17-solids-of-revolution.json | `summary.formula.note` | "... shells about the $y$-axis when $0 \le a < b$ and $f \ge 0$." | correct | As `screens[8].prose`. |

