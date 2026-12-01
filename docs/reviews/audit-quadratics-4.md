# Concept audit: quadratics level 4 (round 1)

- Commit read: `704bd68` (branch `audit14-quadratics-4`).
- Scope: `l14-roots-that-stay`, `l15-fractions-with-letters`, `l16-adding-and-solving`, `l17-dividing-polynomials`, `l18-circles-on-a-grid`, `l19-line-meets-curve`, `review-4`, `homework-4`, `problems-4`, and the fluency sets on l14, l15, l16 and l17 (l18 and l19 have none). Stage 0 depth (topic 0.2).
- Read blind: no `review-*quadratics*`, earlier quadratics audit, ledger, concepts script or author report was opened before the first commit of this file.
- Sources: Bostock and Chandler, *Core Maths for Advanced Level* (ch. 1 surds, ch. 2 algebraic fractions and the remainder theorem, ch. 5 coordinate geometry of the circle); Hull, *Options, Futures and Other Derivatives* (ch. 15, 252 trading days and the square-root-of-time rule); Tsay, *Analysis of Financial Time Series* (s. 1.1, simple return); derivations and simulations in `docs/reports/quadratics-L4-concepts.py`.
- Ledger: `docs/reports/audit-quadratics-4-ledger.md`, 612 rows (correct 603, imprecise 8, wrong 1).

## Verdict

The level is sound. Every graded key, every `wrong[]` value and every fluency family recomputes; no key depends on an unstated convention and no wrong option is right under another valid method. One sentence is false as stated (a lesson pointer). One feedback line teaches a rule that contradicts the keyed answer of its own item. The rest are hypotheses said too late or not at all.

| Severity | serious | minor | total |
|---|---|---|---|
| wrong | 0 | 1 | 1 |
| imprecise | 1 | 6 | 7 |
| misleading | 0 | 0 | 0 |
| total | 1 | 7 | 8 |

## Findings

1. `l15-fractions-with-letters.json` | `screens[5].prose` | **wrong, minor** | The prose says dividing by a fraction was taught "in number-sense level 2". It was taught in level 1. | Number-sense level 1 (Fractions as amounts) holds `l5-how-many-halves`, the only number-sense lesson with "turned upside down". Level 2 is Decimals and negatives. The concepts script check `l15 s5 pointer` fails on this sentence. | Replace `as in number-sense level 2` with `as in number-sense l5`, so the sentence reads: `Dividing by a fraction is multiplying by it upside down, as in number-sense l5.` Basis: number-sense `course.json` level map.

2. `l15-fractions-with-letters.json` | `quiz[q15-not-allowed].widget.options[top].why` | **imprecise, serious** | The why for "$x = 0$ and $x = 1$" reads "Those make the top zero. A zero top gives the value 0, which is allowed." At $x = 1$ the bottom is 0 as well, so the value is undefined and $x = 1$ is one of the two keyed answers. A learner who picks this option is told that $x = 1$ is allowed. | Top $x^2 - x$ is 0 at 0 and 1; bottom $x^2 - 1$ is 0 at 1 and $-1$. So $x = 1$ gives $\tfrac{0}{0}$. "A zero top gives 0" needs a non-zero bottom, which is the point of screen 8 of the same lesson. | Paste: `Only $x = 0$ gives the value 0, which is allowed: its bottom is $-1$. At $x = 1$ the bottom is 0 too, and $x = -1$ is missing.` Basis: substitution, script check `l15 quiz 1`.

3. `l14-roots-that-stay.json` | `screens[9].prose` | **imprecise, minor** | "Risk grows with the square root of time" is stated with no condition. It holds when the days are independent with the same volatility. The condition appears only in `byKey.linear`, which most learners never see. Level 4 itself states the matching condition in the prose of l18 screen 10. | Variances of independent moves add, so the standard deviation over $t$ days is $\sqrt{t}$ times the daily one (Hull, ch. 15). Simulation in the script: independent 1% days give 15.87% a year; fully dependent days give 252%. | Replace the first two sentences with: `When each day's move is independent of the others, risk grows with the square root of time. A share with a daily volatility of 1% then has volatility $\sqrt{t}\%$ over $t$ trading days.`

4. `l15-fractions-with-letters.json` | `screens[5].explain.text` | **imprecise, minor** | "The original needs $x \ne 2$, $x \ne -2$ and $x \ne -1$, because each of those makes a bottom zero." The three values are right, but $x = -1$ makes no bottom of the original zero. It makes the fraction being divided by equal 0. | The bottoms are $x - 2$ and $x^2 - 4$, zero at 2 and $\pm 2$. At $x = -1$ the divisor $\tfrac{x + 1}{x^2 - 4}$ is 0, and dividing by 0 is what fails. | Replace the last sentence with: `The original needs $x \ne 2$ and $x \ne -2$, which make a bottom zero, and $x \ne -1$, which makes the fraction you divide by zero.`

5. `l15-fractions-with-letters.json` | `screens[8].prose` | **imprecise, minor** | "At $x = -2$ the bottom is $4 - 6 + 2 = 0$, so there is a hole." A zero bottom alone does not make a hole: at $x = -1$ the bottom is also 0 and the curve has an asymptote, drawn on the same canvas. The hole comes from top and bottom both being 0. | At $x = -2$ the top is $4 - 10 + 6 = 0$; at $x = -1$ the top is 2. Script check `l15 s8 top is also zero at -2`. | Replace the second sentence with: `At $x = -2$ the bottom is $4 - 6 + 2 = 0$ and the top is $4 - 10 + 6 = 0$ too, so there is a hole, while $\dfrac{x + 3}{x + 1}$ gives $-1$ there.`

6. `l19-line-meets-curve.json` | `screens[2].prose`, `screens[7].prose`, `summary.ideas[0]` | **imprecise, minor** | "Substituting a line into a parabola or a circle gives a quadratic, and its discriminant counts the meeting points ... one, and the line is a tangent." This needs a line of the form $y = mx + c$. A vertical line meets a parabola exactly once, crosses it and gives no quadratic. Screen 7 covers vertical lines for the circle only, and the summary tells the learner to "take each $y$ from the line" straight after naming the vertical line, where $y$ must come from the curve. | $x = 3$ meets $y = x^2$ at $(3, 9)$ only, where the curve has gradient 6: a crossing (script check). Homework item `hw4-tangency-proof` does state the form $y = mx + c$. | (a) `screens[2].prose`: change `Substituting a line into a parabola or a circle` to `Substituting a line $y = mx + c$ into a parabola or a circle`. (b) `screens[7].prose`: `A vertical line such as $x = 3$ has no gradient form $y = mx + c$, so the discriminant count does not cover it. Substitute the $x$ instead: put $x = 3$ into $x^2 + y^2 = 25$. On a parabola such as $y = x^2$ a vertical line crosses once, and that one point is not a tangent.` (c) `summary.ideas[0]`: `Substitute the line $y = mx + c$ into the parabola or circle, solve the quadratic, then take each $y$ from the line. For a vertical line, put its $x$ into the curve.`

7. `l17-dividing-polynomials.json` | `screens[0].feedback.byKey.sign-2` | **imprecise, minor** | The slip value is 4. The line says "the $-5x$ term gives $-10$", which points at taking that term as $+10$. That mistake gives $8 - 8 + 10 + 6 = 16$, not 4. The value 4 is the right size with the sign lost. | Recomputed in the script (`l17 s0 sign-2`). | Paste: `The size is right but the sign is not: $f(2) = 8 - 8 - 10 + 6 = -4$, below zero.`

8. `l18-circles-on-a-grid.json` | `quiz[q18-two-graphs].prose` | **imprecise, minor** | "Most vertical lines meet it twice." Most vertical lines miss the circle; only those with $-5 < x < 5$ meet it twice. | $y^2 = 25 - x^2$ has two solutions exactly when $x^2 < 25$. | Paste: `The circle $x^2 + y^2 = 25$ fails the vertical line test (functions l4): every vertical line with $-5 < x < 5$ meets it twice.`

## Watch list

- **Numeric slips recomputed from the mistake named.** All 120 numeric and set-valued `wrong[]` entries and all 40 expression entries in lessons, sets and problems were recomputed in the script from the mistake their `byKey` line names. One line names a mistake that gives another value (finding 7). No slip lies inside its key's band. In the fluency families each slip formula was rederived and checked against the key over the whole variable space or 300 to 400 draws; none equals the key on a draw where it is offered.
- **Keys, accept lines and printed figures.** Every key recomputes. Accept lines sit inside their bands: `2.33` against $\tfrac{7}{3}$ with tolerance 0.005, `15.87` against $\sqrt{252}$ with 0.006, `5.66` against $\sqrt{32}$ with 0.005, `19.14` against $5 + 10\sqrt{2}$ with 0.005, `1.14` against $\tfrac{8}{7}$ with 0.005. Printed canvas figures (0.1716, 5.8284, 15.8745, 2.3333, 0.6667) are right.
- **Canvas hints that quote a position.** l16 screen 1: the slider stops include $-0.6$, and the caption prints 5.00 there. l18 screen 1: `snap: 1` on a $[-6, 6]$ grid reaches all 12 lattice points. l18 screen 4: the target $(3, -2)$ and both slip regions are whole-number points inside the canvas. l19 screens 0, 2, 3, 5 and 10: the values quoted (7, 7.5, 8, $-1$, 4000) are slider steps. l17 screen 6: $k = -1$ is a step.
- **Code widgets.** None in this level.
- **Lesson pointers.** Every pointer (about 20) was checked against the level maps of quadratics, number-sense, equations and functions. One is wrong (finding 1). "The ladder" in l19 screen 8 is screen 3, a ladder.
- **Hypotheses and conventions.** Dropped or late hypotheses: findings 2, 3, 5 and 6. Stated where needed: $a, b \ge 0$ for the root product rule, $B, C \ne 0$ for cancelling, excluded values on every simplification, $r > 0$ for the circle, independence and equal volatility in l18 screen 10, equal sums of money for the harmonic-mean price. Conventions: 252 trading days and simple return, both standard and both stated.

## Overlap with earlier reads

Read after the blind commit `036773a`: `docs/reviews/review-quadratics-4.md` (second read of the lessons, review and homework, 25 findings, with its fix pass), `docs/reviews/review-holes-0.1-0.2.md` sections C and D (problems-4 and the four fluency sets) and the deltas that touch `problems-4` (`review-delta-holes.md`, `review-delta-ae-1.md`, `review-delta-ac-2.md`). No earlier concept audit of level 4 exists.

Conceptual findings of the earlier reads (definitions, rules, conditions, pointers and reasoning; grading bands, forms, freshness and layout left out): 12, all in `review-quadratics-4.md` (its findings 1, 3, 5, 7, 9, 10, 11, 12, 13, 14, 15 and 16). The reads of problems-4 and the fluency sets raised none. All 12 were fixed before this audit, and each fix was read here as a ledger row and holds.

| Found by | count |
|---|---|
| this audit only | 8 |
| earlier reads only | 12 (all fixed before this audit, so not findable here) |
| both | 0 |

Notes on near overlaps. Finding 6 sits on the sentence of the earlier finding 3, which narrowed "a curve" to "a parabola or a circle"; the vertical line is a different missing hypothesis that the fix left open. Finding 1 is the same class as the earlier finding 15 (a pointer that credits another lesson with something it does not teach), at another place. Finding 5 is on a screen the earlier read passed.

New `wrong` findings that no earlier read found: 1 (finding 1, minor). Against the convergence rule (at most one new `wrong` per three levels) this round is within the limit for one level.

## Gates

- `node tools/validate.mjs`: 0 errors (6441 warnings, none new; content unchanged).
- `node tools/run-number-scripts.mjs --only quadratics`: 7 of 507 scripts, 7 passed, 0 new failures.
- `docs/reports/quadratics-L4-concepts.py` (venv Python): 950 checks passed, 1 failed, 7 notes; exit 1. The failing check is finding 1 and passes once the pointer is corrected. The notes are findings 2 to 8 and vanish when their sentences change.
- `grade-all.mjs --file`: not run; no file in scope has a code widget.
- No playthrough (content unchanged).

## Fix pass

Fixer: Opus, branch `fix14-quadratics-4` from `f420a2b`. No key, slip value, tolerance or test changed.

1. fixed | number-sense `course.json` puts `l5-how-many-halves` (the only "upside down" lesson) in level 1; pointer now reads `number-sense l5`.
2. fixed differently | top $x(x - 1)$, bottom $(x - 1)(x + 1)$: at $x = 0$ the value is $0/(-1) = 0$, at $x = 1$ it is $0/0$; why now says both, and that $x = -1$ is missed, in three sentences.
3. fixed | sum of $t$ independent daily moves of equal variance has variance $t\sigma^2$, so sd $\sqrt{t}\sigma$; prose now opens with the independence condition (equal volatility is the stated 1% a day).
4. fixed | bottoms $x - 2$ and $x^2 - 4$ vanish at $2, \pm 2$; at $x = -1$ only the divisor's top $x + 1$ vanishes, so the divisor is 0; sentence now separates the two.
5. fixed | at $x = -2$ top $4 - 10 + 6 = 0$ and bottom $0$ (hole); at $x = -1$ top is 2 (asymptote); prose now names both zeros.
6. fixed differently | $x = 3$ meets $y = x^2$ once at $(3, 9)$ where the gradient is 6, so it crosses and is not a tangent. (a) and (c) as the audit; (b) says there is no $y$ to substitute (a vertical line into a circle still gives a quadratic in $y$, so "the count does not cover it" was avoided) and that one point does not always mean a tangent.
7. fixed (line only) | $8 - 8 - 10 + 6 = -4$; $+10$ for the $-5x$ term gives 16, so slip 4 is the sign lost; line now says the size is right and the sign is not. Slip unchanged.
8. fixed differently | $y^2 = 25 - x^2$ has two roots iff $x^2 < 25$; prose now says each vertical line $x = c$ with $-5 < c < 5$ meets it twice.

Gates: validator 0 errors (6441 warnings, as before); concepts script 950 passed, 0 failed, 0 notes, exit 0; `run-number-scripts --only quadratics` 7 of 7 passed; voice scan 35: 0 over; playthrough l14, l15, l17, l18, l19 green desktop and `--mobile`; grade-all not run (no code widgets).

## Fix-pass read

Round 1, range `f420a2b..4546d44`, read blind to the findings above. Numbers recomputed with the venv Python (sympy).

| # | File, path | Claim (new or changed text) | Verdict | Basis |
|---|---|---|---|---|
| 1 | l14, transfer prose | With each day's move independent, risk grows with the square root of time; daily volatility 1% then gives $\sqrt{t}\%$ over $t$ days | correct | Variances of independent moves add, so $\sigma_t^2 = t\sigma^2$ (Hull, *Options, Futures and Other Derivatives*, ch. 15, volatility over $T$). Equal daily volatility is stated by "a daily volatility of 1%". Uncorrelated would suffice; independence is the stronger, safe hypothesis. |
| 2 | l14, transfer prose (unchanged numbers in the edited sentence) | $252 = 2^2 \times 3^2 \times 7$; yearly figure just under 16% | correct | `factorint(252)` gives $2^2 3^2 7$; $\sqrt{252} = 6\sqrt{7} = 15.87$. |
| 3 | l15, line 456 prose | Dividing by a fraction as multiplying by it upside down is from number-sense l5 | correct | `number-sense/l5-how-many-halves.json` states "dividing by a fraction is multiplying by it upside down"; l2 (`l2-same-amount`) does not mention it. |
| 4 | l15, line 525 explain | Result $x(x + 2)$; $x \ne 2$ and $x \ne -2$ make a bottom zero | correct | sympy simplifies the quotient to $x(x+2)$. $x - 2 = 0$ at 2; $x^2 - 4 = 0$ at $\pm 2$. |
| 5 | l15, line 525 explain | $x \ne -1$ makes the fraction you divide by zero | correct | Divisor $\tfrac{x + 1}{x^2 - 4}$ has top 0 at $x = -1$ with bottom $-3$; division by zero is undefined. |
| 6 | l15, line 720 prose | At $x = -2$ the bottom is $4 - 6 + 2 = 0$ and the top is $4 - 10 + 6 = 0$ too, so there is a hole; the reduced form gives $-1$ | correct | Both evaluate to 0; $(x+2)$ is a simple factor of each, so the limit exists and equals $\tfrac{1}{-1} = -1$. Sound here; a zero top and bottom alone would not prove a hole in general (compare $x / x^2$), but the sentence does not claim that. |
| 7 | l15, `q15-not-allowed` option `top` why | $x = 0, 1$ make the top zero; at 0 the bottom is $-1$, so the value is 0 and allowed; at 1 the bottom is 0 too; $x = -1$ missed | correct | $x^2 - x = 0$ at 0, 1; $x^2 - 1 = 0$ at $\pm 1$; at 0 the fraction is $0 / (-1) = 0$. Key "1 and $-1$" agrees. |
| 8 | l17, feedback `sign-2` | Size right, sign wrong: $f(2) = 8 - 8 - 10 + 6 = -4$, so the dot sits below the axis | correct | $f(x) = x^3 - 2x^2 - 5x + 6$ gives $f(2) = -4$; key is $-4$ with tolerance 0; a negative value plots below the $x$-axis. |
| 9 | l18, `q18-two-graphs` prose | Each vertical line $x = c$ with $-5 < c < 5$ meets $x^2 + y^2 = 25$ twice | correct | $y = \pm\sqrt{25 - c^2}$, two distinct values exactly when $|c| < 5$. |
| 10 | l19, line 227 prose | Substituting a line $y = mx + c$ into a parabola or circle gives a quadratic; discriminant positive two, zero one and a tangent, negative none; for $y = x + k$ it is $200 - 4k^2$ | correct | Circle: leading coefficient $1 + m^2 > 0$; parabola $y = ax^2 + bx + c$: leading coefficient $a \ne 0$. A repeated root of a non-vertical line is tangency. sympy: discriminant of $x^2 + (x + k)^2 - 25$ is $200 - 4k^2$; at $k = 8$ it is $-56$, matching $2x^2 + 16x + 39$. The lesson has no sideways parabola, so the condition is complete. |
| 11 | l19, line 782 prose | A vertical line has no form $y = mx + c$, so there is no $y$ to substitute; put its $x$ into the curve | correct | $x = 3$ has undefined gradient; in $x^2 + y^2 = 25$ it gives $y = \pm 4$. |
| 12 | l19, line 782 prose | On $y = x^2$ a vertical line meets it once and crosses there, so one meeting point does not always mean a tangent | correct | $x = c$ meets at $(c, c^2)$ only; the curve lies on both sides of the line near that point, and the tangent there has gradient $2c$, which is finite. |
| 13 | l19, line 1181 summary | Substitute $y = mx + c$, solve the quadratic, take each $y$ from the line; for a vertical line put its $x$ into the curve | correct | Restates rows 10 and 11; taking $y$ from the line avoids the spurious second circle point. |

Verdict: 13 rows; 0 wrong, 0 imprecise, 0 misleading, 0 unverified. No follow-up fixes proposed.

Outside the diff: none seen next to the changed lines.
