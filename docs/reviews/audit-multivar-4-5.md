# Concept audit: multivar levels 4 and 5 (audit session 14, round 1)

- Commit read: `704bd68`. Branch `audit14-multivar-4-5`. Stage 1 (topic 1.3), full ledger.
- Scope: `l13-volume`, `l14-other-regions`, `l15-polar`, `l16-bell-curve-area`, `l17-stretching-the-grid`, `l18-three-inputs`, `l19-many-constraints`, `l20-edges-count`, `review-4`, `review-5`, `homework-4`, `homework-5`, `problems-4`, `problems-5`. No fluency set is attached to lessons 13 to 20.
- Read blind: no earlier review, audit, ledger, concepts script or author report for these levels was opened before the first commit of this file.
- Sources: Stewart, *Calculus* (8th ed.) 14.7, 14.8, 15.1 to 15.3, 15.6 to 15.9; Casella and Berger, *Statistical Inference* 3.3, 4.2, 4.3, 4.5; Rudin, *Principles of Mathematical Analysis* Theorem 4.16; Merton (1972) and Bodie, Kane and Marcus ch. 7 for the frontier; Luenberger, *Investment Science* ch. 6. Derivations and simulations are in `docs/reports/multivar-L4-5-concepts.py` (289 checks).
- Ledger: `docs/reports/audit-multivar-4-5-ledger.md`, 2,008 rows: correct 1,979, wrong 11, imprecise 16, misleading 2, unverified 0. Several rows can belong to one finding.

## Verdict

The mathematics taught is sound: iterated integration, the polar and general Jacobian, the Gaussian integral with its squeeze argument, spherical coordinates, Lagrange with two constraints, the three-asset frontier figures and the closed-region method all recompute. Two graded choice items have a distractor that equals the key, two slip values in `review-5` do not come from the mistake their line names, and two finance statements carry a wrong convention (uncorrelated used for independent; the whole minimum-variance curve called the efficient frontier).

| Severity | Serious | Minor | Total |
|---|---|---|---|
| wrong | 2 | 6 | 8 |
| imprecise | 2 | 10 | 12 |
| misleading | 0 | 2 | 2 |
| Total | 4 | 18 | 22 |

## Findings

Pattern: `N. file | JSON path | severity, tag | problem | evidence and basis | exact fix`.

1. `l13-volume.json` | `screens[8].widget.options[1]` (id `mismatch`), with `screens[8].question` and `options[2]` | wrong, serious | The question asks which repeated integral "also gives" $\iint_R xy\,dA$. The distractor $\int_0^2\!\int_0^3 xy\,dx\,dy$ also gives it. | $\int_0^3 x\,dx \cdot \int_0^2 y\,dy = \tfrac92 \cdot 2 = 9$, the key value, because $xy$ is symmetric (script F1). A learner who evaluates the options finds two that give 9 and is marked wrong for one. | Use an integrand that is not symmetric. `question`: "Which repeated integral gives $\\iint_R xy^2\\,dA$ over $R = [0, 2] \\times [0, 3]$?" Option `right` text: "$\\displaystyle\\int_0^2\\!\\int_0^3 xy^2\\,dy\\,dx$". Option `mismatch` text: "$\\displaystyle\\int_0^2\\!\\int_0^3 xy^2\\,dx\\,dy$", why: "Here the inner $dx$ runs from 0 to 3, but $x$ only goes to 2. That gives 12, not 18. Each pair of limits must belong to its own variable." Option `sum` text: "$\\displaystyle\\int_0^2 x\\,dx + \\int_0^3 y^2\\,dy$", why: "You added the two single integrals. A product $xy^2$ splits into a product: $2 \\times 9 = 18$." Basis: $\int_0^2 x\,dx = 2$, $\int_0^3 y^2\,dy = 9$; mismatch $\tfrac92 \cdot \tfrac83 = 12$.

2. `l14-other-regions.json` | `screens[5].widget.options[3]` (id `square`) | wrong, serious | The question asks which set-up "gives the area of $R$". The distractor $\int_0^1\!\int_{y^2}^{y} 1\,dx\,dy$ gives it too. | $\int_0^1 (y - y^2)\,dy = \tfrac12 - \tfrac13 = \tfrac16$, the area of $R$: it is the mirror image of $R$ in the line $y = x$ (script F2). | Replace the option with one of a different value: `{ "id": "to-edge", "text": "$\\displaystyle\\int_0^1\\!\\int_{y}^{1} 1\\,dx\\,dy$", "why": "You ran the strip on to $x = 1$. It stops on the parabola, at $x = \\sqrt{y}$. This set-up gives $\\tfrac{1}{2}$, the whole triangle under the line." }`. Basis: $\int_0^1 (1 - y)\,dy = \tfrac12 \ne \tfrac16$. The same slip stays covered by `l14 quiz[1]` option `square`, where the values differ.

3. `review-5.json` | `items[2].widget.wrong[1]` (id `equal`) and `items[2].feedback.byKey.equal` (`r-two-constraints-var`) | wrong, minor | "0.0189 is the variance of equal weights." It is not. | Equal weights give $\tfrac19(0.01 + 0.04 + 0.04) = 0.0100$ (script F3). That is also the value of the `single` slip, so one entry must carry both. | Delete the `equal` entry from `wrong` and its `byKey` line. Change `byKey.single` to: "0.01 is the variance of the calmest asset alone, and of equal weights too. Inverse-variance weights do better."

4. `review-5.json` | `items[4].widget.wrong[1]` (id `inverse`) (`r-diamond-product`) | wrong, minor | The line says "You multiplied by 2, the factor for the reverse map", but the value is 1.7778. | With 2 in place of $\tfrac12$: $2 \cdot \tfrac23 \cdot \tfrac23 = \tfrac89 = 0.8889$ (script F4). 1.7778 is $\tfrac{16}{9}$, four times the unweighted integral. | Set `"value": 0.8889`. The `byKey` line stays.

5. `l18-three-inputs.json` | `screens[10].prose`, `screens[11].prose` | imprecise, serious | "With two uncorrelated desks, the chance ... was $e^{-2.25}$" and "Three uncorrelated desks have joint density ...". The product density needs independence. Zero correlation with normal marginals does not give it. | Casella and Berger 4.5: uncorrelated does not imply independent; it does only for a jointly normal pair. Counterexample in the script: $X \sim N(0, \tfrac12)$, $Y = X$ for $|X| < 1.088$ and $-X$ otherwise. Then $Y \sim N(0, \tfrac12)$, the correlation is 0, and $P(\sqrt{X^2 + Y^2} > 1.5) \approx 0.134$, not 0.105. This is a standard interview trap. | `screens[10].prose`: "Each desk's P&L has density $\\tfrac{1}{\\sqrt\\pi}e^{-x^2}$, in £m, and the desks are independent. With two desks, the chance that the combined move $\\sqrt{X^2 + Y^2}$ exceeds 1.5 was $e^{-2.25} \\approx 10.5\\%$. Add a third independent desk with the same bell." `screens[11].prose`: replace "Three uncorrelated desks" with "Three independent desks". `summary` and `l15` need no change.

6. `l19-many-constraints.json` | `objectives[1]`, `screens[10].title`, `screens[10].prose` | imprecise, serious | The curve from 5.2% to 9.6% is called the efficient frontier. It is the minimum-variance frontier. Only the branch above the minimum-variance return, 6.67%, is efficient. | The plotted points show it: 6% has volatility 16.06% and 7% has 15.53%, so the 6% portfolio is dominated (script F6). Merton (1972); Bodie, Kane and Marcus ch. 7: the efficient frontier is the part of the minimum-variance frontier above the global minimum-variance portfolio. | `objectives[1]`: "Read the multiplier on the return constraint as the slope of the minimum-variance frontier." `screens[10].title`: "The frontier". `screens[10].prose`: "The curve is the minimum-variance frontier: the best volatility for each target, with the uncorrelated 20%, 30% and 40% assets. Its lowest point, at 6.67%, is the budget-only portfolio. Only targets above 6.67% are efficient: the 6% point has more risk and less return than the 7% point. At an 8% target the multiplier on the return constraint is $\\mu = \\tfrac97 \\approx 1.2857$."

7. `l20-edges-count.json` | `screens[5].explain.text` | wrong, minor | "The other edges peak at corners." The edge $w_1 = 0$ does not. | On $w_1 = 0$, $S = w_2 - w_2^2$, with derivative zero at $w_2 = 0.5$, inside $[0, 0.6]$: $S = 0.25$, above the corner values 0 and 0.24 (script F7). The answer 0.88 is unchanged, but the sentence skips a candidate the lesson's own method requires. | Replace the last two sentences: "It beats every corner: $0.84$, $0.72$, $0.24$ and $0$. The edge $w_1 = 0$ peaks at $(0, 0.5)$ with only $0.25$, and the other two edges peak at corners. So $0.88$ is the absolute maximum."

8. `l19-many-constraints.json` | `screens[8].prose` | misleading, minor | "a long-only mandate clips it, as in the two-asset case". With three assets and a target, clipping a negative weight breaks the budget or the target. | `review-5` `r-long-only` and `l20` screen 10 teach the opposite: set the weight to 0 and solve the constraints again; clip and rescale earns 9.6%, not 10%. Clipping is right only in the two-asset, budget-only case of lesson 12. | Replace the last sentence: "A negative weight is a short position, not an error. A long-only mandate forbids it, and the problem is then solved again on the boundary, as lesson 20 shows."

9. `l16-bell-curve-area.json` | `screens[3].explain.text` | wrong, minor | "$1.7725^2 \approx 3.1416$" contradicts the graded key of screen 1, 3.1418. | $1.7725^2 = 3.14175625$ (script F9). | "As $R \\to \\infty$, $e^{-R^2} \\to 0$, so $I^2 = \\pi$. That matches the clue: $1.7725^2 \\approx 3.1418$ is $\\pi$ up to the rounding in 1.7725. The whole improper double integral is a limit of disc integrals."

10. `l18-three-inputs.json` | `quiz[3].feedback.byKey.half`, `quiz[3].feedback.byKey.third` | wrong, minor | Each line names a mistake that does not give its value. | Stopping after the inner integral leaves $y$, not 0.5. 0.5 comes from skipping the middle integral: $\int_0^1 y\,dy = \tfrac12$. The `third` line says "stopped after the middle integral" and then integrates; $\tfrac13$ is $\int_0^1 x^2\,dx$, the $\tfrac12$ dropped. | `half`: "You skipped the middle integral: $\\int_0^1 y\\,dy = \\tfrac12$. First $\\int_0^x y\\,dy = \\tfrac{x^2}{2}$, then integrate that in $x$." `third`: "You dropped the $\\tfrac12$ of the middle integral: $\\int_0^x y\\,dy = \\tfrac{x^2}{2}$, not $x^2$."

11. `l20-edges-count.json` | `screens[1].feedback.byKey.two` | wrong, minor | "You dropped the $-2x$ term's sign or the square." Neither gives 2. | Sign dropped: $1 + 0 + 2 = 3$. Square dropped: $1 + 0 - 2 = -1$. The value 2 is the size of the $2x$ term alone. | "2 is the size of the $2x$ term alone. Add the squares and subtract it: $1 + 0 - 2 = -1$."

12. `l13-volume.json` | `screens[8].prose` (also `screens[5].explain.text`, `summary.ideas[2]`) | imprecise, minor | Fubini's theorem is stated with no hypothesis on $f$. | Stewart 15.1 Theorem 10: $f$ continuous on the rectangle (more generally, absolutely integrable). The orders can differ otherwise, for example $\tfrac{x^2 - y^2}{(x^2 + y^2)^2}$ on the unit square gives $\tfrac{\pi}{4}$ and $-\tfrac{\pi}{4}$. | In `screens[8].prose` replace "For $R = [a, b] \\times [c, d]$," with "For a continuous $f$ on $R = [a, b] \\times [c, d]$,". The other two rows can stand once the hypothesis is stated here.

13. `l18-three-inputs.json` | `screens[0].prose` | imprecise, minor | "Three waits $X$, $Y$ and $Z$ are each uniform on $[0, 1]$" then treats the probability as a volume. That needs independence, which lessons 13 and 14 state and this screen drops. | With $X = Y = Z$ the marginals are the same and $P(X + Y + Z \le 1) = \tfrac13$, not $\tfrac16$. | "Three independent waits $X$, $Y$ and $Z$ are each uniform on $[0, 1]$."

14. `l19-many-constraints.json` | `screens[8].explain.text` | imprecise, minor | "So the system stays square ... That is why it is solvable by elimination." Square does not give solvable (screen 3 has a square system with non-unique multipliers), and elimination needs linear equations. | Homework 5 `h-max-product` has a square, non-linear system. | "Each constraint adds one multiplier and one equation. So the system stays square: $n + m$ unknowns and $n + m$ equations. In the portfolio problems every equation is linear, so elimination solves it."

15. `l20-edges-count.json` | `screens[8].prose` | imprecise, minor | The candidate list (stationary points, boundary, corners) assumes $f$ is differentiable inside; the prose says only "continuous". It also announces four steps and lists three sentences. | Stewart 14.7: critical points include points where a partial derivative does not exist, for example $f = \sqrt{x^2 + y^2}$ on a disc. | "To find the absolute extremes of a differentiable $f$ on a closed, bounded region, take four steps. Find the stationary points inside. Find the extremes along each edge, by a parameter or by Lagrange as in lesson 11. Add the corners. Then compare every value."

16. `l20-edges-count.json` | `quiz[3].widget.options[2].why` | imprecise, minor | "That is the infimum, and the corner is excluded. It is also the smallest value, not the largest." An infimum that is not attained is not a value of $f$; "infimum" is not defined in the course. | On the open triangle $f > 0$ everywhere. | "0 is never reached: the corner is excluded. It is also a lower bound, not a largest value."

17. `l18-three-inputs.json` | `quiz[3].explain.text` | imprecise, minor | "It is one of the six orderings of the corner solid." The solid $0 \le z \le y \le x \le 1$ is not the corner solid $x + y + z \le 1$. | It is one of the six order simplices that tile the unit cube, one per ordering of $x$, $y$, $z$; each has volume $\tfrac16$. | Replace the last sentence: "The cube splits into six such solids, one for each ordering of $x$, $y$ and $z$."

18. `homework-5.json` | `items[3].prose` (`h-ball-moment`) | imprecise, minor | "The moment of inertia about its centre is $\iiint (x^2 + y^2 + z^2)\,dV$." A moment of inertia is taken about an axis; for the unit ball it is $\iiint (x^2 + y^2)\,dV = \tfrac{8\pi}{15}$. | The integral shown is the polar moment about the centre point, $\tfrac{4\pi}{5} = \tfrac32 \cdot \tfrac{8\pi}{15}$. A learner who knows $\tfrac25 MR^2$ will see a clash. | "The unit ball has density 1. Its polar moment about the centre is the integral of squared distance from the centre, $\\iiint (x^2 + y^2 + z^2)\\,dV$."

19. `review-5.json` | `items[5].prose` (`r-ball-distance`) | imprecise, minor | "A point is chosen with density 1 inside the unit ball." A probability density on the ball is $\tfrac{3}{4\pi}$; the explanation then divides by the volume, which shows the density was not 1. | $\iiint 1\,dV = \tfrac{4\pi}{3} \ne 1$. | "A point is chosen uniformly inside the unit ball. Its distance from the centre is $\\rho$."

20. `homework-5.json` | `items[4].explain.text` (`h-max-product`) | imprecise, minor | "Then $3x \cdot \tfrac13 \cdot 3 = 12$ gives $x = 4$" is not the working. | The step is $x + 2y + 3z = x + x + x = 3x = 12$. | "Matching components: $yz = \\lambda$, $xz = 2\\lambda$, $xy = 3\\lambda$. Dividing gives $x = 2y$ and $x = 3z$. Then $x + 2y + 3z = 3x = 12$ gives $x = 4$, $y = 2$, $z = \\tfrac43$, and $V = \\tfrac{32}{3}$."

21. `homework-5.json` | `items[8].explain.text` (`h-long-frontier`) | misleading, minor | "A cap it breaks pushes the answer to the nearest allowed value." True here, where one weight is free once the two constraints hold. In general the constrained optimum is not the allowed point nearest the free optimum. | For a convex quadratic the constrained minimiser is the nearest point in the metric of the Hessian, not in ordinary distance; with two free weights the two differ. | "The Lagrange system gives the free optimum. A cap it breaks becomes binding: fix that weight at the cap and solve the constraints again. A cap it respects changes nothing."

22. `l14-other-regions.json` | `screens[7].prose` | imprecise, minor | "If $R$ is [type I], or [type II], then" both repeated integrals are given. A region of one type only has one of them. | Stewart 15.2 equations 3 and 5. | Replace ", or $c \\le y \\le d$" with " and also $c \\le y \\le d$".

## Watch list

- Slip values: every numeric `wrong[]` value in the fourteen files was recomputed from the mistake its line names (script, 289 checks). Three do not match: findings 3, 4 and, for a named mistake giving another value, 10 and 11.
- Keys, accept figures, printed figures: all recomputed. One printed figure is off (finding 9). Accept lines sit inside their own tolerances; `problems-4` drone part 4 has key 0.6753 with tolerance 0.00005 against the exact 0.675348, inside by 0.000002.
- Canvas quotes: `l14` screen 0 (target $x = 0.5$, snap 0.05 on the hidden line), `l14` screen 5 (snap 0.04; hints quote no position), `l15` screen 0 (slider step 0.25 reaches 0.5 and 2; caption values 0.0393 and 0.1571 match), `l16` screen 0 (slider reaches 3; label 0.8862), `l17` screen 0 (any snapped cell reads 0.125), `l18` screen 0 (slider step 0.05 reaches 0.8; caption 0.0200), `l19` screen 0 (snap 0.5 reaches $(1, 2)$; start reads 22.44). No mismatch.
- Code widget (`l18` screen 4): run under the page grader in Pyodide 0.27.7 through `tools/code-runner.mjs`. The solution passes six of six and the starter fails at test 1. Correct alternatives pass: draws taken as $z, y, x$, strict `<`, `rng.uniform(0, 1)`, module-level `random.seed`. Wrong programs fail at test 1: forgets $z$, returns the count, one draw for all three, returns $\tfrac16$. A correct NumPy `default_rng` program fails the fixed-seed tests, which the `how` line states in advance. The widget has no `byKey.test-N` lines, so none can misfire. A syntax error gives key `error`.
- Lesson pointers: "the first lesson of this level" (`l16`, to `l13`), "the last lesson" (`l16`, to `l15`), "level 4" (`l17`, `l18`), "lesson 11" (`l20`, `l11-on-a-constraint`), "Vectors and Matrices, lesson 10" (`l10-undoing` defines the determinant), `random-vars` and `limits-thm` (topic 1.5 courses), "Topic 1.5" (Probability). All correct.
- Dropped hypotheses and conventions: findings 5, 12, 13, 15. Stated where they first matter and correct: $\phi$ measured from the $z$-axis (`l18` screen 6), one-to-one maps (`l17` screen 6), absolute value of the Jacobian and the direction of the map (`l17` screen 7), closed and bounded for the extreme value theorem (`l20` screens 3 and 7), the positive root (`l16` screen 5), the square-against-disc gap in the Gaussian proof (`l16` screen 4).

## Overlap with earlier reads

Read after the first commit of this file (`494a202`): `docs/reviews/review-1.3.md` (the only second read of level 4 lessons, review and homework), `docs/reviews/review-problems-1.3-c.md` and `review-delta-problems-aa-2.md` (problems-4 and problems-5), and the author report `docs/reports/multivar-5.md`. No second-reader file for level 5 lessons, `review-5` or `homework-5` exists in `docs/reviews`; the author report is the only earlier record. No earlier concept audit covers these levels.

| Conceptual findings | Count |
|---|---|
| Found by this audit only | 22 |
| Found by an earlier read only | 0 |
| Found by both | 0 |

- `review-1.3.md` lists 12 findings on level 4 files: 10 sentence-length notes and 2 on a bare £ in maths. None is conceptual, and all are marked fixed.
- `review-problems-1.3-c.md` has 2 minor findings on `problems-4` (a loose first part of `p-corner-sprinkler`; freshness of `p-drone-landing` against lesson 16), both structural and both fixed; `problems-5` was read as clean. This audit agrees: neither problem set has a finding here.
- The author report for level 5 lists the corner values 0.84, 0.72, 0.24, 0 and a grid maximum of 0.88 for `l20` screen 5, without the edge $w_1 = 0$ (finding 7), and "variance $\tfrac{1}{150}$" for `review-5` without the equal-weights slip (finding 3). Its Monte Carlo and SLSQP checks of the keys agree with the script here.
- All 8 `wrong` findings are new to every earlier read (2 serious, 6 minor). Under the convergence rule (at most one new `wrong` per three levels) these two levels do not close on this round.

## Gates

- `node tools/validate.mjs`: 0 errors, 6,441 warnings (whole repo).
- `node tools/run-number-scripts.mjs --only multivar`: 2 of 507 scripts, 2 passed, 0 new failures.
- `node tools/grade-all.mjs --file content/courses/multivar/l18-three-inputs.json --code --local-cdn <pkgs>`: 13 widgets checked, 1 Python code widget run, 0 failures.
- `docs/reports/multivar-L4-5-concepts.py`: 289 checks, 8 failing, exit 1. The failing checks are findings 1, 2, 3, 4, 7, 9, 10 and 11 and stay failing until the content is fixed.
- No content, engine or state file was edited.

## Fix pass

Fixer: Opus, branch `fix14-multivar-4-5` from `807a809`. Keys unchanged. One slip value changed (finding 4) and one slip entry removed (finding 3); no tolerance or test changed.

1. fixed | Integrand changed to $xy^2$: key $\int_0^2 9x\,dx = 18$, inner-$dx$ mismatch $\tfrac92 \cdot \tfrac83 = 12$, added singles $2 + 9 = 11$; no option now shares the key value, and each why quotes its own value.
2. fixed | `square` replaced by `to-edge`, $\int_0^1\!\int_y^1 dx\,dy = \int_0^1 (1 - y)\,dy = \tfrac12 \ne \tfrac16$, a real slip (the old outer bound $x = 1$ used as the strip's end); the $x = y^2$ slip stays tested in `quiz[1]`, where its value differs.
3. fixed | Equal weights give $(0.01 + 0.04 + 0.04)/9 = 0.01$, the `single` value; `equal` entry and line removed, `single` line now names both causes.
4. fixed | Slip value changed 1.7778 to 0.8889: factor 2 in place of $\tfrac12$ gives $2 \cdot \tfrac23 \cdot \tfrac23 = \tfrac89$.
5. fixed | A product joint density is the definition of independence (Casella and Berger 4.2); zero correlation gives it only for a jointly normal pair (4.5). "Independent" in s10 and s11.
6. fixed differently | Objective and title as proposed; prose shortened to stay under 60 words, and says the branch "from" 6.67% upwards is efficient, since the minimum-variance portfolio itself is efficient. Checked: 6% has volatility 16.06% against 15.53% at 7%.
7. fixed | Edge $w_1 = 0$: $S = w_2 - w_2^2$, peak 0.25 at $w_2 = 0.5$; edge $w_2 = 0$ rises to the corner (0.84), edge $w_2 = 0.6$ has its peak at $w_1 = 0.7$, outside, so it ends at 0.72. Explanation recast in three sentences.
8. fixed | With a budget and a target, clipping one weight breaks a constraint (`review-5` `r-long-only`: clip and rescale earns 9.6%); the boundary re-solve is what `l20` s10 does.
9. fixed | $1.7725^2 = 3.14175625 \approx 3.1418$, matching the graded key of s1.
10. fixed differently | `half`: 0.5 is what two integrals give, $\int_0^1 y\,dy$ ("two integrals, not three" rather than "skipped the middle"); `third`: $\int_0^1 x^2\,dx = \tfrac13$, the $\tfrac12$ dropped, as proposed.
11. fixed | Sign dropped gives 3 and square dropped gives $-1$; 2 is the $2x$ term at $x = 1$. Line says so; value 2 kept.
12. fixed | Stewart 15.1 Theorem 10 needs $f$ continuous on $R$; "For a continuous $f$ on" added in s8.
13. fixed | The volume reading of $P(X + Y + Z \le 1)$ needs the product density; "independent" added.
14. fixed differently | Kept "square", added that square alone does not promise one solution (screen 3, redundant constraints leave $\lambda + 2\mu = 2$ free), then the linear-equations reason for elimination.
15. fixed | Stationary points need differentiability inside (Stewart 14.7, $\sqrt{x^2 + y^2}$ on a disc); four steps now listed as four sentences.
16. fixed | On the open triangle $f > 0$, so 0 is a lower bound that is never attained; "infimum" removed.
17. fixed | The six sets $x_{\sigma(1)} \le x_{\sigma(2)} \le x_{\sigma(3)}$ tile $[0, 1]^3$, each of volume $\tfrac16$; the corner simplex $x + y + z \le 1$ is a different solid.
18. fixed differently | Named the integral the "second moment about the centre", with its meaning, rather than "polar moment"; a moment of inertia about an axis would be $\tfrac{8\pi}{15}$, and $\tfrac{4\pi}{5}$ is the point moment.
19. fixed | $\iiint 1\,dV = \tfrac{4\pi}{3}$, so density 1 is not a probability density; "uniformly" matches the explanation's division by the volume.
20. fixed | $x = 2y = 3z$ gives $x + 2y + 3z = 3x = 12$; recomputed $V = 4 \cdot 2 \cdot \tfrac43 = \tfrac{32}{3}$.
21. fixed differently | For one broken cap the convex problem binds it (otherwise the free optimum would be feasible); with several caps that need not hold, so the line is specific to this item ("breaks only the cap on $w_3$") and adds a re-check against every cap. New weights $(\tfrac{7}{60}, \tfrac{13}{30}, 0.45)$ respect all caps.
22. fixed | Stewart 15.2: both repeated integrals need $R$ to be of both types; "and also" in place of "or".

Concepts script: three checks corrected, because each hard-coded the old content and could never pass once fixed: F1 (read the integrand $xy^2$ from the question; key 18, mismatch 12, sum 11), F2 (read the option ids; `to-edge` value $\tfrac12$), F3 (the `equal` entry is removed, so the check asserts it is absent and that equal weights give the `single` value). 295 checks, 0 failing, exit 0.

Gates: `validate.mjs` 0 errors (6,439 warnings, none new on the changed files); `run-number-scripts.mjs --only multivar` 2 of 2 passed; voice scan 35: 0 over, 0 explanations over three sentences; playthrough desktop and `--mobile` green for `l13`, `l14`, `l16`, `l18`, `l19`, `l20`, `review-5`, `homework-5`; `grade-all.mjs --file l18 --code` 13 widgets, 1 Python code widget, 0 failures; `grade-all` on `l13`, `l14`, `review-5` 0 failures.

## Fix-pass read (round 1 fix)

Reader: the round 2 auditor (Fable), after committing the blind round 2 findings (`58f2ca8`). Diff read: `git diff 807a809..72ef5cc -- app/content/courses/multivar/`, 8 files, 34 new or changed content strings. Each was checked as a ledger row with the auditor brief's verdicts; the figures are recomputed in `docs/reports/multivar-L4-5-concepts-r2.py`.

| # | file, path | new text (short) | verdict | basis |
|---|---|---|---|---|
| 1 | `l13` `screens[8].prose` | "For a continuous $f$ on $R$" | correct | Stewart 15.1 Theorem 10 |
| 2 to 7 | `l13` `screens[8]` question, three option texts, two whys | integrand $xy^2$: key 18, mismatch 12, sum 11 | correct | $\int_0^2 x\,dx = 2$, $\int_0^3 y^2\,dy = 9$; $\tfrac92 \cdot \tfrac83 = 12$; no option equals the key (script) |
| 8 to 10 | `l14` `screens[5].widget.options[3]` id, text, why | `to-edge`, $\int_0^1\!\int_y^1 dx\,dy = \tfrac12$, "the whole triangle under the line" | correct | $\int_0^1 (1 - y)\,dy = \tfrac12$; the region $y \le x \le 1$ is that triangle |
| 11 | `l14` `screens[7].prose` | "and also $c \le y \le d$" | correct | Stewart 15.2, a region of both types |
| 12 | `l16` `screens[3].explain.text` | "$1.7725^2 \approx 3.1418$ is $\pi$ up to the rounding in 1.7725" | correct | $1.7725^2 = 3.14175625$ |
| 13 | `l18` `screens[0].prose` | "Three independent waits" | correct | the volume reading needs the product density |
| 14, 15 | `l18` `screens[10].prose`, `screens[11].prose` | "the desks are independent"; "Three independent desks have joint density $\pi^{-3/2}e^{-(x^2+y^2+z^2)}$" | correct | product of three $N(0, \tfrac12)$ densities; closed form checked by quadrature and simulation (script) |
| 16, 17 | `l18` `quiz[3].feedback.byKey.half`, `.third` | "two integrals, not three: $\int_0^1 y\,dy = \tfrac12$"; "dropped the $\tfrac12$" | correct | each named mistake gives its value: 0.5 and $\int_0^1 x^2\,dx = \tfrac13$ |
| 18 | `l18` `quiz[3].explain.text` | "The cube splits into six such solids, one for each ordering" | correct | the six order simplices tile the cube, each of volume $\tfrac16$ |
| 19 | `l19` `objectives[1]` | "slope of the minimum-variance frontier" | correct | $\mu = d\sigma_p^2/d(\text{target})$, finite difference in the script |
| 20 | `l19` `screens[8].prose` | "A long-only mandate forbids it, and the problem is then solved again on the boundary, as lesson 20 shows." | correct | l20 screen 11 does exactly this. The unchanged first sentences of the same string carry round 2 finding 1 (imprecise, minor: no condition on the constraint gradients) |
| 21 | `l19` `screens[8].explain.text` | "Square alone does not promise one solution ... every equation is linear, so elimination solves it." | correct | screen 4's redundant pair; the portfolio system is linear |
| 22, 23 | `l19` `screens[10].title`, `.prose` | minimum-variance frontier; lowest point at 6.67%; "Only the branch from there upwards is efficient: 6% has more risk and less return than 7%" | correct | frontier volatilities 16.06% at 6% and 15.53% at 7% (script); Luenberger 6.6 |
| 24 | `l20` `screens[1].feedback.byKey.two` | "2 is the size of the $2x$ term alone, at $x = 1$" | correct | $2 \cdot 1 = 2$; $1 + 0 - 2 = -1$ |
| 25 | `l20` `screens[5].explain.text` | edge $w_1 = 0$ peaks at $(0, 0.5)$ with 0.25; the other two edges peak at corners; corners 0.84, 0.72, 0.24, 0 | correct | all four edges and four corners recomputed; grid maximum 0.88 (script) |
| 26 | `l20` `screens[8].prose` | "differentiable $f$ on a closed, bounded region, take four steps" | correct | Stewart 14.7; four steps listed |
| 27 | `l20` `quiz[3].widget.options[2].why` | "0 is never reached ... a lower bound, not a largest value" | correct | $f > 0$ on the open triangle |
| 28 | `review-5` `items[2].feedback.byKey.single` | "the calmest asset alone, and of equal weights too" | correct | $(0.01 + 0.04 + 0.04)/9 = 0.01$ |
| 29 | `review-5` `items[4].widget.wrong[1].value` | 0.8889 | correct | $2 \cdot \tfrac23 \cdot \tfrac23 = \tfrac89$ |
| 30 | `review-5` `items[5].prose` | "A point is chosen uniformly inside the unit ball." | correct | the item asks for $\iiint \rho\,dV = \pi$; the mean $0.75$ divides by the volume |
| 31 | `homework-5` `items[3].prose` | "second moment about the centre ... the integral of squared distance from the centre" | correct | $\tfrac{4\pi}{5}$; no clash with the axis moment $\tfrac{8\pi}{15}$ |
| 32 | `homework-5` `items[4].explain.text` | "$x + 2y + 3z = 3x = 12$" | correct | $x = 2y = 3z$; $V = \tfrac{32}{3}$; random search finds nothing larger (script) |
| 33 | `homework-5` `items[8].explain.text` | "it breaks only the cap on $w_3$, so that cap binds ... Then check the new weights against every cap." | correct | strictly convex objective, one broken linear limit: moving from the capped optimum towards the free one would stay feasible and lower the variance unless that cap binds; search along the feasible line in the script |
| 34 | `review-5` `items[2].widget.wrong` | entry `equal` removed | correct | its value 0.0189 came from no named mistake |

Result: 34 rows, all `correct`; `wrong` 0, `imprecise` 0, `misleading` 0 in the fixer's text. Nothing goes back to the fixer from this read. The fix-pass read for round 1 is done; it adds no `wrong` to round 2's count.

