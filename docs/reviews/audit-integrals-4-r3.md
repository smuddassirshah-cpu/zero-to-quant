# Concept audit: integrals level 4, round 3 (blind)

- Commit read: `e76e25c` (branch `audit14-integrals-4-r3`). Rounds 1 and 2 and their fix passes are in this base. Nothing of theirs was opened before the blind commit.
- Scope: `l14-splitting-fractions`, `l15-circles-and-powers`, `l16-infinite-height`, `l17-solids-of-revolution`, `review-4`, `homework-4`, `problems-4`, `fluency-l14-splitting-fractions`. Stage 1, full ledger.
- Taught-by-then check: every graded key, option and rubric line was read against integrals l1 to l13, the `requires` chain (integrals/L3, trig/L3, and through them limits/L3, exp-log/L3, series/L2), and limits L4 and L5 (l16, l19), which the lessons point to.
- Sources: Stewart, *Calculus* 8e (5.5, 6.2, 6.3, 7.2 to 7.5, 7.7, 7.8, 8.1, 8.3, 9.4, 15.3); Casella and Berger, *Statistical Inference* 2e (2.2, 5.3, 5.5); Feller, *An Introduction to Probability Theory and Its Applications* vol. 1 III.4 and vol. 2 II.4; derivations; `docs/reports/integrals-L4-concepts-r3.py` (1,510 checks, three Monte Carlo runs).
- Ledger: `docs/reports/audit-integrals-4-r3-ledger.md`, 1,318 rows.

## Verdict

No `wrong` claim, key, slip or figure was found. Every key, every numeric slip and every printed table figure recomputes. The five findings are all `imprecise`: one notation gap that blocks the tangent substitution for a learner who follows the prerequisites as declared, and four small ones.

| severity | serious | minor | total |
|---|---|---|---|
| wrong | 0 | 0 | 0 |
| imprecise | 1 | 4 | 5 |
| misleading | 0 | 0 | 0 |

Ledger verdicts: correct 1,306, imprecise 12 (the rows behind the five findings), wrong 0, misleading 0, unverified 0.

## Findings

1. `l15-circles-and-powers.json` | `screens[5].prose` (also `screens[8].canvas.params.rows[1..2]`, `screens[9].widget.lines[0].text`, `quiz[1]`) | imprecise, serious | $\sec\theta$ and "$dx = \sec^2\theta\,d\theta$" appear with no definition. Three graded screens and one quiz item then turn on it.
   Evidence and basis: `\sec` occurs in no file of trig, exp-log, functions, limits L1 to L4 or integrals l1 to l14. Its only earlier use is limits l19 (L5), which is not on a `requires` edge and does not define it either. The derivative of $\tan x$ is taught once, as $\frac{1}{\cos^2 x}$, in limits `homework-3` item 3. Trig l10 gives $\tan\theta = \frac{\sin\theta}{\cos\theta}$ only. Convention: Stewart Appendix D defines $\sec\theta = 1/\cos\theta$ before 7.3 uses it. A convention must be stated once where it first matters.
   Exact fix, `screens[5].prose`: "For $1 + x^2$ the circle becomes a triangle: take $x = \tan\theta$. Write $\sec\theta$ for $\frac{1}{\cos\theta}$. The quotient rule gives $\tan\theta$ the derivative $\frac{1}{\cos^2\theta} = \sec^2\theta$, so $dx = \sec^2\theta\,d\theta$. Also $1 + x^2 = 1 + \tan^2\theta = \sec^2\theta$. The area below runs from $x = 0$ to $x = \sqrt{3}$, which is $\theta = \frac{\pi}{3}$." Basis: $1 + \tan^2\theta = \frac{\cos^2\theta + \sin^2\theta}{\cos^2\theta}$; script checks `sec^2 = 1 + tan^2 with sec = 1/cos` and `tan' = 1/cos^2`.

2. `course.json` | `levels[3].requires` (shows in `l15` `screens[5].explain.text`, `screens[9].explain.text`; `l16` `screens[2].prose`) | imprecise, minor | Level 4 leans on limits L4 and L5, which no `requires` edge reaches. integrals/L3 requires limits/L3 only.
   Evidence and basis: l16 screen 3 takes $a\ln a \to 0$ "by the rule in limits l16" (L'Hôpital on $\frac{\infty}{\infty}$, limits L4). l15 screen 10 checks "by implicit differentiation, as in limits l19" (L5). The names $\arctan$ and $\arcsin$ are first defined in limits l19; trig l3 writes $\tan^{-1}$ and $\sin^{-1}$, in degrees. Both pointers are accurate as to content (limits l16 screens 6 and 8 cover $\frac{\infty}{\infty}$; limits l19 screens 6 and 7 derive both slopes). No key is unreachable, because each fact is also stated on the screen. The gap is the missing edge.
   Exact fix, either (a) add to `levels[3].requires` in `course.json`: `{ "ref": "limits/L5", "why": "Uses L'Hôpital's rule for $a\\ln a$ and the inverse functions $\\arctan$ and $\\arcsin$ with their slopes." }` (limits L5 follows L4 in course order), or (b) if the edge is not wanted, change the first sentence of `l15` `screens[5].explain.text` to: "The $\sec^2\theta$ in $dx$ cancels the $\sec^2\theta$ in the bottom, so $\int \frac{dx}{1 + x^2} = \theta = \arctan x$, the inverse tangent $\tan^{-1}x$ in radians." Option (a) is the better one. Not counted as a finding: l14 screen 10 says "as in conditional l10", a topic 1.5 lesson a learner may not have met, but the log-odds are defined in the same sentence.

3. `homework-4.json` | `items[8].rubric[3].text` | imprecise, minor | Two rubric marks need "Cauchy averages stay Cauchy". The fact is true but is taught nowhere before this homework.
   Evidence and basis: Feller vol. 2 II.4 (the Cauchy law is stable with index 1, so the mean of $n$ draws has the law of one draw); Monte Carlo in the script (4,000 means of 2,000 draws keep quartiles $\pm 1$). l15 screen 12 teaches only that the mean integral diverges and that the law of large numbers needs a mean. The word "Cauchy" occurs in no earlier file on the learner's path. The model answer may keep the sentence.
   Exact fix, `items[8].rubric[3].text`: "Explains that with no expected value, the law of large numbers gives the sample mean nothing to converge to. Saying that Cauchy averages stay Cauchy is a bonus, not required."

4. `l14-splitting-fractions.json` | `screens[10].feedback.byKey.ratio` | imprecise, minor | "The logistic curve moves the odds, not the share, at a steady rate." The odds grow by a steady factor, $e^{k}$ a month. It is the log-odds that move at a steady rate, as the screen's own prose and explain say.
   Evidence and basis: $s' = ks(1-s)$ gives $\frac{s}{1-s} = \frac19 e^{kt}$ (Stewart 9.4). Script: `l14 s10 odds grow by a constant factor per month` and `odds do not rise by a constant amount`. The slip itself (3.22 from $\ln 5 \div 0.5$) is right.
   Exact fix: "You used $\ln\frac{0.5}{0.1}$, the ratio of shares. Under logistic growth the log-odds, not the log of the share, rise at the steady rate $k$."

5. `l17-solids-of-revolution.json` | `screens[8].canvas.state.caption`, `screens[9].explain.text` | imprecise, minor | "Discs and shells slice the same solid in two ways" captions a table whose two volume rows are different solids (the $x$-axis turn and the $y$-axis turn). Screen 10's explain then says "So shell and disc methods compute the same volume", which does not follow from the unrolling argument, and no screen computes one solid both ways.
   Evidence and basis: for the region of screen 9 the two rows give $8\pi$ and $\frac{128\pi}{5}$ (script: `l17 s8 rows 0 and 1 are different solids`). The claim is true for one solid sliced two ways (Stewart 6.3 example 1 against 6.2). The lesson's own cone does it: shells in $y$ give $\int_0^1 2\pi y(3 - 3y)\,dy = \pi$ (script: `l17 s9 fix: the cone by shells in y`).
   Exact fix, caption: "Discs for a turn about the $x$-axis, shells for a turn about the $y$-axis". Exact fix, `screens[9].explain.text`: "The unrolling is exact in the limit: a tube of radius $x$ and thickness $dx$ has outer and inner circumferences that differ by only $2\pi\,dx$. For one solid, shells and discs agree. The first screen's cone is $\int_0^1 2\pi y(3 - 3y)\,dy = \pi$ by shells in $y$."

## Watch list

- Numeric slips: all 142 numeric `wrong[]` values recomputed from the mistake their `byKey` line names (script function `chk`). None names a mistake that gives another value. One rounding note, no finding: `l16` `screens[11]` slip `no-two-pi` is 0.3217 where $\arcsin\sqrt{0.1} = 0.32175$ rounds to 0.3218 (the step hint prints 0.3218); both lie inside the slip's tolerance of 0.0005.
- Keys, accept figures, printed figures: every key and table recomputed by quadrature or closed form. Accept lines agree with their tolerances (`problems-4` item 3 part 3 accepts 0.140 inside 0.1408 ± 0.001; part 4's key 15 ± 0.5 holds the true ratio 14.55).
- Canvas hints that quote a label or position: no screen in the level has a dragged point. Slider and stop quotes were checked against the control: `l16` screen 1 stops include 0.25, 0.1, 0.01, 0.001 and 0.0001; `l16` screen 7 stop 0.02 gives 49; `l15` screen 2 caption at $\theta = 0.8$ reads 0.717 and 0.697; `l14` screens 2 and 5 captions match $A + \frac{B}{3}$ and $A + 1.5$.
- Code widget (`l16` screen 5): the solution passes all 7 tests, the starter and the 3 mutants first fail test 1 with the three values the `test-1` line prints. My own programs: left ends, no `h`, floor division and `n + 1` strips first fail test 1; a midpoint that ignores `a` first fails test 5; a correct midpoint that also calls `f(a)` first fails test 6, the mistake the `test-6` line names. Two correct alternatives (a running `x`, and the centre as the mean of the two ends) pass every test. I found no wrong program that passes all seven. These ran in CPython with the page's `isclose` rule; `grade-all.mjs` does not run code widgets. The console lines match CPython 3.12 (`0.0 cannot be raised to a negative power`) and line 7 of l12's solution.
- Lesson pointers: all checked against the level maps of integrals, limits, conditional, multivar and markov (ledger rows `pointers`). All name the right lesson. Finding 2 covers the two that sit off the `requires` chain.
- Hypotheses and conventions: the theta ranges for each substitution are stated (l15 screen 9 caption, homework item 2); shells carry $0 \le a < b$ and $f \ge 0$; the whole-line integral is split into two halves; $p \ne 1$ is stated where the power rule is used. Finding 1 is the one convention not stated.
- Empirical claims (Monte Carlo in the script): the arcsine law figure 0.2048 (20,000 walks of 2,000 steps); means of Cauchy draws stay Cauchy; $P(Z^2 \le 1) = 0.6827$. Midpoint error rates $n^{-1/2}$ and $n^{-2}$ and the trapezium ratio 2.8 recomputed directly.

## Overlap with earlier reads

Read after the blind commit `f879f56`: `audit-integrals-4.md` (round 1, 14 findings: 4 wrong, 9 imprecise, 1 misleading), `audit-integrals-4-r2.md` (round 2, 10 findings: 2 wrong, 8 imprecise) and the one problem-set finding round 1 cites. All 25 were fixed before this base, and none of them shows in the text I read.

| conceptual findings | count |
|---|---|
| this audit only | 5 |
| earlier reads only | 25 (round 1's 14, round 2's 10 and one problem-set finding; all fixed before this read, so none could be found again) |
| both | 0 |

New `wrong` that no earlier read found: 0. Nearest neighbours, not counted as overlap: round 2 finding 9 reworded the limits l16 pointer that my finding 2 places off the `requires` chain, and round 2's fix note 3 treats limits l19 as already taught, which is the same unstated edge. Round 1 finding 10 tied discs and shells to strips at each $x$; it did not touch the "same solid" caption or the screen 10 explain of my finding 5.

Fix-pass read of round 2's fix (`git diff b989882..e76e25c`): appended to `audit-integrals-4-r2.md` as `## Fix-pass read (round 2 fix)`. 17 changed strings, 17 correct, 0 wrong. Counted with this round: 0 wrong in all.

## Gates

- `node tools/validate.mjs`: 0 errors, 6441 warnings.
- `node tools/run-number-scripts.mjs --only integrals`: 5 of 507 scripts, 5 passed, 0 new failures.
- `node tools/grade-all.mjs --file content/courses/integrals/l16-infinite-height.json --local-cdn <pkgs>`: 14 widgets checked, 0 failures.
- `docs/reports/integrals-L4-concepts-r3.py` (venv Python): 1,510 checks, 0 failed, exit 0.
- No playthrough: content is unchanged.

## Fix pass

Opus fixer, branch `fix14-integrals-4-r3` from `642e7bc`. No key, slip value, tolerance or hidden test changed.

1. fixed differently | `l15` `screens[5].prose` now defines $\sec\theta = \frac{1}{\cos\theta}$, derives $\tan' = \frac{\cos^2\theta + \sin^2\theta}{\cos^2\theta} = \sec^2\theta$ by the quotient rule (limits l9, on the chain) and gets $1 + \tan^2\theta = \sec^2\theta$ by dividing the Pythagorean identity by $\cos^2\theta$; checked symbolically (both differences simplify to 0). Screens 8, 9 and quiz 1 then use a defined symbol.
2. deferred: course.json (orchestrator) | Proposed edge for integrals `levels[3].requires`: `{ "ref": "limits/L5", "why": "Uses L'Hôpital's rule for $a\\ln a$, and $\\arctan$ and $\\arcsin$ with their slopes from implicit differentiation." }` (limits L4 holds l13 to l16 and L5 holds l17 to l20, per `limits/course.json`). Lesson text fixed meanwhile: `l15` `screens[5].explain` reads $\arctan x$ as "the inverse tangent $\tan^{-1}x$ in radians" (trig l3 and l11 teach $\tan^{-1}$ with principal values); `l15` `screens[9].explain` now points to limits l12, where implicit differentiation is taught on the chain, not l19; `l16` `screens[2].prose` names L'Hôpital's rule and shows the slope ratio $\frac{1/a}{-1/a^2} = -a \to 0$, so the step stands on the screen (sympy: ratio $-a$, $\lim_{a\to0^+} a\ln a = 0$).
3. fixed differently | `homework-4` `items[8].rubric[3]` now asks only that the law of large numbers has nothing to converge to; the stability clause is dropped, not made a "bonus", since the rubric has no bonus mechanism (points stay 2). Basis: l15 screen 12 teaches only that the law of large numbers needs a mean; stability of the Cauchy law (Feller vol. 2 II.4) is taught nowhere earlier. The model answer keeps the sentence. Note: the word "Cauchy" does occur earlier, in l15 `screens[10]` and `screens[11]`, but not this fact.
4. fixed differently | `l14` `screens[10].feedback.byKey.ratio` now says the log-odds $\ln\frac{s}{1 - s}$, not the log of the share, rise at the steady rate $k$. Basis: the screen's separation gives $\ln\frac{s}{1-s} = kt + c$, so the odds grow by the factor $e^{0.5} \approx 1.649$ a month, not a steady amount. Slip 3.22 $= \ln 5 / 0.5 = 3.2189$ unchanged.
5. fixed differently | `l17` `screens[8]` caption now reads "Discs for a turn about the $x$-axis, shells for the $y$-axis, chords for a curve's length", covering all three rows. `screens[9].explain` keeps the unrolling sentence, says one solid gives one volume by either method, and shows screen 1's cone by shells about the $x$-axis: radius $y$, length $3 - 3y$, $\int_0^1 2\pi y(3 - 3y)\,dy = 2\pi(\frac32 - 1) = \pi$ (sympy), matching the disc answer $\pi$.

Gates: validator 0 errors (6441 warnings); concepts script 1,510 checks, 0 failed, exit 0 (unchanged); `run-number-scripts --only integrals` 5 of 5 passed; voice scan 35 on the five files: 0 over 35 words, 0 explanations over three sentences.
Playthrough desktop and `--mobile` (`--local-cdn`): `l14`, `l15`, `l16`, `l17` lessons and `homework-4` set, all passed. `grade-all --file l16-infinite-height.json`: 14 widgets, 0 failures.

## Fix-pass read

Reader: Fable, blind to the findings and fix pass above. Range `642e7bc..4b4d74e`, course folder only: five files, eight changed strings, no key, slip, tolerance, hidden test or mutant changed. Stewart sections are from Calculus: Early Transcendentals, 8th edition. Computations: SymPy in the venv, script `integrals-4-fpread/num.py` in the scratchpad.

| # | File and path | Claim | Verdict | Basis |
|---|---|---|---|---|
| 1 | `homework-4.json` `/items/8/rubric/3/text` | With no expected value, the law of large numbers gives the sample mean nothing to converge to. | correct | The law needs a finite $E[X]$; the model shows both halves of the mean integral diverge as $\frac{\ln(1 + b^2)}{2\pi}$. The dropped clause (Cauchy averages stay Cauchy) is still in model (c) as an aside, so rubric and model agree. |
| 2 | `l14-splitting-fractions.json` `/screens/10/feedback/byKey/ratio` | Under logistic growth the log-odds $\ln\frac{s}{1 - s}$, not the log of the share, rise at the steady rate $k$. | correct | Stewart 9.4. SymPy: $\frac{d}{ds}\ln\frac{s}{1 - s}\cdot k s(1 - s) = k$. Slip value $\frac{\ln 5}{0.5} = 3.219$ matches the key 3.22; answer $\frac{\ln 9}{0.5} = 4.394$. |
| 3 | `l15-circles-and-powers.json` `/screens/5/prose` | $\sec\theta$, the secant, is $\frac{1}{\cos\theta}$. | correct | Stewart Appendix D, definition of the trigonometric functions. |
| 4 | same | The quotient rule on $\frac{\sin\theta}{\cos\theta}$ gives $\frac{\cos^2\theta + \sin^2\theta}{\cos^2\theta} = \sec^2\theta$, so $dx = \sec^2\theta\,d\theta$. | correct | Stewart 3.3, derivative of $\tan$ (same lines). SymPy difference 0. Agrees with limits `homework-3.json`. |
| 5 | same | Dividing $\sin^2\theta + \cos^2\theta = 1$ by $\cos^2\theta$ gives $1 + \tan^2\theta = \sec^2\theta$. | correct | Stewart Appendix D, identity 8. SymPy difference 0. Same wording as screen 9, line `ident`. |
| 6 | `l15-circles-and-powers.json` `/screens/5/explain/text` | $\theta = \arctan x$ is the inverse tangent $\tan^{-1}x$ in radians; $\frac{\pi}{3}$ at $\sqrt3$, $\frac{\pi}{4}$ at 1. | correct | Stewart 1.5 (inverse trigonometric functions). SymPy: $\arctan\sqrt3 = \frac{\pi}{3}$, $\arctan 1 = \frac{\pi}{4}$. Radians are needed for $\frac{d}{d\theta}\tan\theta = \sec^2\theta$ (Stewart 3.3). |
| 7 | `l15-circles-and-powers.json` `/screens/9/explain/text` | Implicit differentiation is taught in limits l12; the check gives $\frac{1}{1 + x^2}$ and $\frac{1}{\sqrt{1 - x^2}}$. | correct | `limits/l12-implicit.json` is "Differentiating without solving for y" and teaches the $y'$ factor. Stewart 3.5. SymPy derivatives agree. Note: the old pointer (limits l19) was also true, since l19 does this exact arctan calculation. |
| 8 | `l16-infinite-height.json` `/screens/2/prose` | $a\ln a = \frac{\ln a}{1/a}$, top and bottom both blow up. | correct | As $a \to 0^+$, $\ln a \to -\infty$ and $\frac1a \to \infty$. limits l16 states the rule for "both tend to $\pm\infty$". |
| 9 | same | L'Hôpital's rule (limits l16) gives the ratio of slopes $\frac{1/a}{-1/a^2} = -a \to 0$. | correct | Stewart 4.4, Example 6 ($\lim_{x \to 0^+} x\ln x = 0$, same rewrite). SymPy: ratio $-a$, limit 0. `limits/l16-both-to-zero.json` covers $\frac{\infty}{\infty}$ and uses "ratio of slopes". Also $\int_a^1 \ln x\,dx = -1 - a\ln a + a$ checked. |
| 10 | `l17-solids-of-revolution.json` `/screens/8/canvas/state/caption` | Discs for a turn about the $x$-axis, shells for the $y$-axis, chords for a curve's length. | correct | Stewart 6.2, 6.3, 8.1. Matches the table rows; the prose above it carries the condition "with strips taken at each $x$". |
| 11 | `l17-solids-of-revolution.json` `/screens/9/explain/text` | For one solid the two methods agree. | correct | Stewart 6.3 (both methods give the same volume). |
| 12 | same | The first screen's cone in shells about the $x$-axis, radius $y$, length $3 - 3y$: $\int_0^1 2\pi y(3 - 3y)\,dy = \pi$. | correct | Cone edge is $y = \frac{x}{3}$ on $[0, 3]$ (screen 0 canvas), so at height $y$ the shell runs from $x = 3y$ to 3. SymPy: shells $\pi$, discs $\pi$. |

Verdict: 0 `wrong`, 0 `imprecise`, 0 `misleading` in 12 rows. No fixes required.

Optional, not a defect:
- Row 7: to keep the exact worked case in view, the pointer could read `(limits l12, and for $\arctan$ limits l19)`.
- Row 9: limits writes `L’Hôpital` with a typographic apostrophe and this string uses a straight one.

Outside the diff: nothing found next to the changed strings. `sec` is first used in integrals at l15 screen 5, where it is now defined.

Gates on `4b4d74e`: validator 0 errors; voice scan (35) 0 over, 0 explanations over three sentences; `grade-all.mjs --file` on l15 0 failures; playthrough green for l14, l15, l16 and l17 with `--local-cdn`.
