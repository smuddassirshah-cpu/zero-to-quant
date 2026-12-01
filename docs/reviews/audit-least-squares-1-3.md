# Concept audit, round 1: least-squares (topic 1.4), levels 1 to 3

Auditor: Fable, blind read, 1 Dec 2026. Commit read: `71081a6`, on branch `audit14-least-squares-1-3`.

Scope: `l1` to `l12`, `review-1` to `review-3`, `homework-1` to `homework-3` (with the longform items, the performance tasks `h-factor-neutral` and `h-derive-hedge`), `problems-1` to `problems-3`, `fluency-l11-fitting-a-line`. 23 files, Stage 1, full ledger.

Ledger: `docs/reports/audit-least-squares-1-3-ledger.md` (214 hand-judged rows: 198 correct, 3 wrong, 12 imprecise, 1 misleading, 0 unverified).

Script: `docs/reports/least-squares-L1-3-concepts.py` (own helper code: every key, slip, accept band and printed figure recomputed with NumPy and fractions; all seven Python code widgets run under CPython with a copy of the page's test loop; a seeded Monte Carlo for the one empirical claim). It exits 1 while the findings are open: 881 checks pass, 16 fail, each failing label carrying its finding number. With the fixes below applied to a scratch copy it exits 0 (896 pass, 0 fail).

Sources: Strang, *Introduction to Linear Algebra* 3.5 and 4.1 to 4.4; Axler, *Linear Algebra Done Right* 6.A to 6.C; Trefethen and Bau, *Numerical Linear Algebra* Lectures 7, 11, 12, 18, 19; Wooldridge, *Introductory Econometrics* 2.2, 2.3, 2.6; Bodie, Kane and Marcus, *Investments* ch. 8; Nelson and Kang (1981); the NumPy reference. Engine files read for the watch list: `app/js/engine/canvas/vectors.js` (snap and clamp), `app/js/engine/widgets/code.js` (key selection), `app/tools/code-runner.mjs` (the page grader in node).

## Verdict

The mathematics of the three levels is sound. Every definition, theorem, derivation, graded key and proof order I read agrees with the standard sources, and all but one numeric slip follows from the mistake its line names. I found no wrong definition, method, convention or graded answer, so nothing is tagged serious. There are 13 findings, all minor: three `wrong` (a false example in a feedback line, a slip value that does not match its named mistake, an overstated empirical claim), nine `imprecise` and one `misleading`.

| severity | serious | minor | total |
|---|---|---|---|
| wrong | 0 | 3 | 3 |
| imprecise | 0 | 9 | 9 |
| misleading | 0 | 1 | 1 |
| total | 0 | 13 | 13 |

Findings 10 and 11 each cover several ledger rows (three and two), which is why the ledger shows 12 imprecise rows against 9 imprecise findings.

## Findings

Pattern: `N. file | JSON path | severity, tag | problem | evidence and basis | exact fix`.

1. `l2-four-subspaces.json` | `screens[1].feedback.byKey.T` | **wrong, minor** | The line tells a learner who tapped T = (1, −2) that "(−1, 2) or (2, −1) would work". (−1, 2) is not in the nullspace. | With A = (1 2), −1 + 2(2) = 3, not 0. The pair that works is (−2, 1) and (2, −1), as the screen's own points P and Q show. The slip looks carried from l1, where (−1, 2) is orthogonal to u = (2, 1). Script F1. | Replace the line with: `T = (1, −2) gives $1 - 4 = -3$. Swap the entries as well as the sign: $(-2, 1)$ or $(2, -1)$ would work.`

2. `l11-fitting-a-line.json` | `screens[5].widget.wrong[1]` and `screens[5].feedback.byKey.no-multiply` | **wrong, minor** | The slip `no-multiply` is keyed on 0.5 with the line "You added the y deviations and stopped". The y deviations add to 0, not 0.5. | −2.5 − 3 − 1.5 + 0.5 + 2 + 2.5 + 2 = 0, and that value already belongs to the `zero` slip. No reading of the named mistake gives 0.5 (it is only trade 4's own deviation). A learner who types 0.5 is told something they did not do. Script F2. | Replace the slip with one that happens: in `widget.wrong`, `{"id": "slope", "value": 1, "tol": {"abs": 0.001}}`; in `feedback.byKey`, delete `no-multiply` and add `"slope": "That is $\\hat\\beta = 28/28$, the slope. The question asks for the top of that fraction, the sum of the cross-products."`

3. `l11-fitting-a-line.json` | `quiz[3].explain.text` | **wrong, minor** | "The $R^2$ of a trend fitted to prices is high almost by default." False as stated. | Monte Carlo in the script, 20,000 random-walk years of 252 daily closes at 25% volatility: R² has mean 0.43 and median 0.44, passes 0.8 on about one path in seven and 0.9 on about one in twenty-eight. An 8% drift moves the mean to 0.45. Nelson and Kang (1981) give 0.44 for a driftless walk at any sample length. The true point is that R² is far from 0 with no trend at all, not that it is high. The quiz key and its other lines are right. Script F3. | Replace the explanation with: `Least squares finds the best line for the days it saw. Prices wander, so a strong past trend can stop at any time. A random walk with no trend at all still gives a trend $R^2$ of about 0.45 on average, and above 0.8 about one time in seven.`

4. `l3-orthonormal.json` | `screens[4].explain.text` | **imprecise, minor** | "Rotations and permutations are the standard orthogonal matrices" leaves out reflections. | A reflection I − 2qqᵀ is orthogonal with determinant −1 and is neither a rotation nor a permutation; Strang 4.4 lists rotation, permutation and reflection as the three examples. A learner asked "is every 2 by 2 orthogonal matrix a rotation?" would answer wrongly. Script F4. | In that sentence replace `Rotations and permutations are` with `Rotations, reflections and permutations are`.

5. `l8-qr.json` | `screens[8].explain.text` | **imprecise, minor** | "Forming AᵀA squares the small difference 0.01 into 0.0002." | 0.01² = 0.0001. The 0.0002 in the corner of AᵀA is the sum of two squared differences, 0.01² + 0.01². The condition numbers on the same screen are right (245 and 60,000). Script F5. | Replace the first sentence with: `Forming $\mathbf{A}^T\mathbf{A}$ squares the small differences: $0.01^2 + 0.01^2 = 0.0002$.`

6. `problems-2.json` | `items[2].parts[3].question` | **misleading, minor** | The question asks "where its plumb line should meet the panel" and keys the foot of the normal, (2, 3). A plumb line hangs vertically. | The vertical foot is (−2, 1), which is the item's own wrong option `straight-down`, whose line says "The nearest point lies along the normal, not the vertical". So the question's word names the wrong option. The first sentence of the question fixes the key, so the graded answer stands. Script F6. | Replace the last sentence of the question with: `Type the panel coordinates $(x_1, x_2)$ where the perpendicular from the prism meets the panel.`

7. `l2-four-subspaces.json` | `screens[5].widget.wrong[0]` (`on-columns`) with `screens[5].canvas.params.y` | **imprecise, minor** | The wrong region at (−2, −4) and its feedback line can never fire. | The canvas y range is −2 to 7, and the vectors canvas clamps the dragged head to the range (`vectors.js` line 209). The point of the column line with first coordinate −2 is (−2, −4), off the chart. Script F7. | Set `screens[5].canvas.params.y` to `[-5, 7]`. The other vectors and the target stay in view.

8. `l1-perpendicular.json` | `screens[1].feedback.correct` | **imprecise, minor** | "Every place where u·v = 0 puts v at a right angle to u." The canvas lets v sit on the origin. | With snap 0.5 the head can rest on (0, 0). There the caption reads a dot product of 0 and an angle of "undefined", so the lesson's own caption contradicts "every place". The summary and quiz 2 treat the zero vector correctly. Script F8. | Replace with: `Every non-zero $\mathbf{v}$ with $\mathbf{u} \cdot \mathbf{v} = 0$ sits at a right angle to $\mathbf{u}$.`

9. `l12-beta-by-hand.json` | `screens[2].feedback.byKey.error` | **imprecise, minor** | "A shape error often means `*` where `@` was needed, or `A @ A.T` instead of `A.T @ A`." This text is under the `error` key, which those mistakes never reach. | Both programs load, then raise inside test 1, so the page gives key `test-1` (my programs under the page grader: `key=test-1` for each). `error` fires only when the code does not load. The `test-1` line already carries the same advice. Script F9. | Replace with: `Your code stopped before the tests ran, usually a syntax slip such as an unclosed bracket. Check the line you filled in.`

10. `homework-2.json` | `items[9].feedback.byKey.test-2`, `.test-3`, `.test-7` (`h-factor-neutral`) | **imprecise, minor** | Three lines name mistakes that fail an earlier test first, so the learner who makes them reads a different line. | Under the page grader: adding the projections onto each column separately fails test 1 (rows `0010001011110`), because `neutral = s - fitted` is then wrong too; a P with no inverse in the middle fails test 1; `Q.T @ Q` for P fails test 3 (it is k by k) or test 1. The test-1 line they see says "not `fitted` minus `s`", which they did not do. The lines for tests 1, 9, 10 and 11 are reached by their mistakes. Script F10a to F10c. | Replace four lines. `test-1`: ``The neutral signal is off: here it is each score minus its own sector's mean, $(1, -1, 2, -2)$. Check it is `s` minus `fitted`, not the reverse. If `fitted` adds the projections onto each column separately, or $\mathbf{P}$ lacks the inverse of $\mathbf{F}^T\mathbf{F}$ in the middle, both are off too.`` `test-2`: `` `fitted` is off although the neutral signal is right. Here it is each stock's sector mean, $(2, 2, 3, 3)$: return $\mathbf{P}\mathbf{s}$ itself.`` `test-3`: `` `P` is off although `fitted` and `neutral` are right. It should be $\tfrac12$ in each 2 by 2 sector block and 0 elsewhere, an $n \times n$ matrix. With $\mathbf{Q}$ from QR that is `Q @ Q.T`, not `Q.T @ Q`.`` `test-7`: `` `P` should be 6 by 6, with $\mathbf{P}^2 = \mathbf{P}$ and $\mathbf{P}^T = \mathbf{P}$. Check it on the three-factor set, not only the two-factor one.``

11. `homework-2.json` | `items[9].feedback.byKey.test-13` and `items[9].widget.tests` | **imprecise, minor** | (a) The line calls the ones column and (1, 1.01, 0.99, 1) "highly correlated". (b) The prose rule "Factors that are only highly correlated are still independent, so do not refuse them" is not enforced. | (a) The correlation of a constant column with anything is undefined (0/0, `np.corrcoef` returns nan). The two columns are nearly parallel, cosine 0.99997. (b) No hidden test has two non-constant columns with a high correlation, so a program that refuses any pair with correlation above 0.99 passes all 13 tests under the page grader. That program breaks the stated rule. Script F11a, F11b. | (a) Replace `test-13` with: `These two columns are nearly parallel but independent, so they must not be refused. The neutral signal is $(1, -1, -1, 1)$.` (b) This part needs more than a sentence: add a fourteenth test, `{"setup": "F = [[1, 1, 1.0], [1, 2, 2.01], [1, 3, 2.99], [1, 4, 4.0]]; s = [3, 3, 5, 9]", "call": "project_out(F, s)[2]", "expect": "[1.0, -1.0, -1.0, 1.0]", "compare": "isclose", "tol": {"rel": 1e-09, "abs": 1e-09}}`; add `test-14`: `Two factors with a correlation of 0.9999 are still independent, so they must not be refused. The neutral signal is $(1, -1, -1, 1)$.`; and in `widget.how` change `13 hidden tests on eight` to `14 hidden tests on nine`. Basis: columns 2 and 3 have correlation 0.99998, rank 3, and s = 2·(1, 2, 3, 4) + (1, −1, −1, 1) with (1, −1, −1, 1) orthogonal to all three columns. The model solution passes it under Pyodide (`grade-all --code` on a scratch copy, 0 failures).

12. `l6-projection-matrix.json` | `screens[10].explain.text` (first use), then `l7` screens[7], `l8` screens[9], `l12` throughout | **imprecise, minor** | The intercept of a regression of returns is called alpha, and no screen says whether the returns are raw or in excess of the risk-free rate. | Alpha in the index model and in interview usage is the intercept for excess returns (Bodie, Kane and Marcus ch. 8). For raw returns the intercept is alpha plus r_f(1 − β). Over a day the gap is about 0.005% here, so no number changes, but the convention is never said. Beta is unaffected to the precision shown. Script F12. | Say it once in the lesson on alpha and beta. In `l12-beta-by-hand.json` `screens[2].explain.text`, after `Solving gives $\hat\alpha = 0.1288$ (% a day) and $\hat\beta = 1.2755$.` add: `Strictly, alpha is this intercept for returns in excess of the risk-free rate; with raw daily returns the difference is tiny.`

13. `l3-orthonormal.json` | `screens[0].widget.options[2].why` (`short`) | **imprecise, minor** | "Dot products with unit vectors do not shrink anything." | q·v = |v| cos θ, which is shorter than |v| whenever v is off the axis: at v = (2, 1), q₁·v = 2.0 against |v| = 2.24. The corner reaches the head because the two parts are perpendicular and add back to v, not because nothing shrinks. The key is right; the reason is wrong. Script F13. | Replace the `why` with: `The two parts $c_1\mathbf{q}_1$ and $c_2\mathbf{q}_2$ are the legs of a right triangle with $\mathbf{v}$ as its hypotenuse. Together they reach the head exactly.`

## Watch list

- **Numeric slips.** Every `wrong[]` value in the 23 files was recomputed from the mistake its `byKey` line names (script, about 170 slips across numeric and expression widgets). One mismatch: finding 2. Every slip lies outside its key's accept band.
- **Keys, accept figures, printed figures.** All recomputed; none wrong. Accept lines agree with their tolerances. The two keys printed to rounding (`homework-2` h-cond 49.5 for √2449, `problems-2` dye mix 1.08) sit inside their own slip tolerances.
- **Canvas hints and feedback.** Each quoted position or caption value was checked against the control's snap, step and range (`vectors.js`, `plane.js`, sliders). All can be reached and read as quoted, apart from finding 7 (a region off the chart) and finding 8 (the origin).
- **Code widgets.** Seven Python widgets, 72 programs of my own run under the page grader (Pyodide 0.27.7, `tools/code-runner.mjs`) and again under CPython in the script. Every solution passes and every starter fails. Each `test-N` line in l8, l12 and homework-3 is reached by the mistake it names. In `h-factor-neutral` three lines are not (finding 10). Wrong programs that pass every hidden test: one, the correlation refuser of finding 11. Correct alternatives that fail a test: none found (lstsq, complete QR, corr², a loop of solves, lists for arrays all pass). `byKey.error` fires only when code fails to load; one line assumes otherwise (finding 9).
- **A note, not a finding.** `l8` screens[9] asks for the QR route, and the normal equations pass all nine tests. No test can tell the routes apart at this size, and the starter already holds the QR call, so I leave it.
- **Lesson pointers.** "Last lesson", "the next lesson", "Level 2", "our first screen" and every "part N" in the problem sets were checked against `course.json` and the part order. All right.
- **Hypotheses and conventions.** Independent columns are assumed where P = A(AᵀA)⁻¹Aᵀ is derived (l6 screens[9]), restated in l7 screens[6], l8 screens[7], l10 screens[6] and [7], and proved in `h-derive-hedge`. "Ignore average returns" is said at each no-intercept beta (l5, its quiz, review-2, homework-2). Residuals summing to 0 and R² as a share are tied to the intercept (l11 screens[6], quiz 1). Sample covariance and variance divisors are matched (l12 screens[3], review-3). The one convention not said is finding 12.

## Overlap with earlier reads

Read after the ledger, the findings and the script were committed (`6c5eaa2`): `review-1.4.md` (second reader, least-squares section and its fix pass), `review-problems-1.4-b.md` (problem sets, with its fix pass), `review-delta-problems-ac-1.md` (the re-authored `p-gas-hubs`), `review-perf-retrofit-13.md` (the two performance tasks). There is no earlier concept audit of this course.

Conceptual findings of the earlier reads in this scope, six in all, each fixed before commit `71081a6`:
- `review-1.4`: l6 screens[7] a false combination, 3(1, 1, 1) − (0, 1, 2), for p; l6 screens[4] a distractor with no traceable slip; l8 quiz 0 "positive diagonal" against NumPy's signs; l12 screens[8] a unit given to beta.
- `review-problems-1.4-b`: `p-station-codes` part 1 a false line about which codes c₂ is orthogonal to; `p-gas-hubs` "prints" for arrays NumPy prints as floats.

The other earlier findings in scope are voice, format, freshness, accept forms, restatement and rubric wording, and are not counted.

| | count |
|---|---|
| conceptual findings found by this audit only | 13 |
| found by the earlier reads only | 6 |
| found by both | 0 |

All three `wrong` findings (1, 2 and 3) are new to every earlier read. Two notes on the miss pattern. Finding 6 is fix-pass text: the words "where its plumb line should meet the panel" were proposed by `review-problems-1.4-b` finding 16 (a change of story noun) and applied unread, which is the case the fix-pass read exists for. And `review-perf-retrofit-13` ran the same kinds of plant against `h-factor-neutral` (column-by-column projections, no inverse, `Q.T @ Q`) and confirmed each fails some test; it did not ask which line the learner then reads, which is findings 10 and 11.

## Gates

- `node tools/validate.mjs`: 0 errors, 6442 warnings (content unchanged by this audit).
- `node tools/run-number-scripts.mjs --only least-squares`: 4 of 507 scripts, 4 passed, 0 new failures.
- `node tools/grade-all.mjs --file <path> --local-cdn <pkgs> --code` on `l8-qr.json`, `l12-beta-by-hand.json`, `homework-2.json`, `homework-3.json`: 0 failures each (1, 5, 1 and 1 Python widgets run). The same tool over all 22 item files: 274 widgets checked, 0 failures.
- `docs/reports/least-squares-L1-3-concepts.py`: exit 1 (881 pass, 16 fail, one or more per finding). Exit 0 with the fixes above applied to a scratch copy, where the validator still gives 0 errors (two more O2 warnings, for the fixer's voice pass).
- No playthrough: content is unchanged.

## Fix pass

Fixer: Opus, branch `fix14-least-squares-1-3` from `29a4b26`. Each basis below is my own check, not the auditor's text.

1. fixed | With $\mathbf{A} = (1\ 2)$, $(-1) + 2(2) = 3$ but $(-2) + 2(1) = 0$ and $2 + 2(-1) = 0$. The line now names $(-2, 1)$ and $(2, -1)$, matching points Q and P.
2. fixed differently | The $y$ deviations $(-2.5, -3, -1.5, 0.5, 2, 2.5, 2)$ sum to 0, so no reading gives 0.5. Replaced `no-multiply` with `uncentred` at 196 $= \sum x_i y_i$ on raw values ($196 - 7 \cdot 4 \cdot 6 = 28$), the forgot-to-centre mistake, with its own line. Slip changed: `no-multiply` 0.5 removed, `uncentred` 196 added; key and tolerance unchanged.
3. fixed differently | My own simulation (seed 2026, 20,000 additive walks at n = 50, 252, 1000): mean $R^2$ 0.43 to 0.44, median 0.44, share above 0.8 from 0.145 to 0.149, in line with Nelson and Kang (1981). Wrote "near 0.44 on average, above 0.8 about one time in seven" (0.44, not the proposed 0.45, which is the drift case), in a sentence under 20 words.
4. fixed | $\mathbf{I} - 2\mathbf{q}\mathbf{q}^T$ has $\mathbf{H}^T\mathbf{H} = \mathbf{I}$ and determinant $-1$, so it is neither a rotation nor a permutation (Strang 4.4 lists all three).
5. fixed | $0.01^2 = 0.0001$; the corner of $\mathbf{A}^T\mathbf{A}$ is $1 + 1.0201 + 0.9801 = 3.0002$, so the excess $0.0002 = 0.01^2 + (-0.01)^2$.
6. fixed | $\mathbf{b} - \mathbf{p} = (-4, -2, 2) = 2(\mathbf{a}_1 \times \mathbf{a}_2)$, so (2, 3) is the foot of the perpendicular; the vertical foot is $(-2, 1)$, the `straight-down` slip. The question now says "the perpendicular from the prism"; key unchanged.
7. fixed | `vectors.js` `setHead` clamps the head to `params.y`; at $y_1 = -2$ the column line has $y_2 = -4$, below $-2$. The y range is now $[-5, 7]$; c1, c2, y and the target stay in view.
8. fixed | Snap 0.5 on a range holding 0 lets $\mathbf{v} = \mathbf{0}$, where the dot product is 0 and no angle exists. The line now says "every non-zero $\mathbf{v}$".
9. fixed differently | `code.js` sets key `error` only from a load error, timeout or crash; a shape error inside test 1 gives `test-1`. New line: the code did not load, so look for a syntax slip. Added `mutants` for `*` and `A @ A.T` (both first fail test 1 under Pyodide).
10. fixed differently | Rechecked with my own programs: column-by-column sums give neutral $(-1.5, -3.5, 2.5, -1.5)$ and $\mathbf{F}\mathbf{F}^T$ gives fitted $(14, 14, 10, 10)$, both failing test 1; `Q.T @ Q` with an lstsq `fitted` first fails test 3. test-1 now names all three; test-2 names the mistake that does reach it (factor weights returned as `fitted`); test-3 carries `Q @ Q.T`; test-7 no longer names a mistake that stops earlier. `mutants` added for test 1 (three), test 2 and test 3.
11. fixed | (a) A ones column has variance 0, so its correlation is undefined; test-13 now says "nearly parallel but independent". (b) Test 14 added: columns 2 and 3 correlate at 0.99998, rank 3 (singular values 7.96, 0.794, 0.0095), and $\mathbf{s} = 2(1, 2, 3, 4) + (1, -1, -1, 1)$ with $(1, -1, -1, 1)$ orthogonal to all three columns. Under `grade-all --code` (Pyodide) the model passes, the starter fails and the correlation refuser first fails test 14 (recorded as a mutant); `how` now says 14 tests on nine sets. No existing test changed.
12. fixed | From $r_s - r_f = \alpha + \beta(r_m - r_f)$ the raw intercept is $\alpha + r_f(1 - \beta)$; at $r_f \approx 0.02\%$ a day and $\beta = 1.2755$ the gap is about $-0.005\%$ a day against 0.1288. One sentence added to l12 screens[2] explain.
13. fixed differently | $\mathbf{q}_1 \cdot (2, 1) = 2.0 < \sqrt5$, so dot products do shrink. New reason: $c_1\mathbf{q}_1$ and $c_2\mathbf{q}_2$ are the perpendicular sides of the dashed box, whose diagonal is $\mathbf{v}$.

Course number script `docs/reports/least-squares-2-perf-numbers.py`: test, factor-set and `how` counts moved from 13 and eight to 14 and nine, plus three checks on test 14 (exact neutral, rank and correlation, byKey text). The concepts script is unchanged.

Gates (from `app/`): validator 0 errors, 6442 warnings (as before); voice scan 35 on the eight changed files 0 and 0; concepts script exit 0 (896 pass, 0 fail); `run-number-scripts --only least-squares` 4 of 4 pass; `grade-all --code --file` on `homework-2.json` and `l12-beta-by-hand.json` 0 failures, mutants included; playthrough desktop and `--mobile` green for l1, l2, l3, l8, l11, l12, `--set homework-2` and `--problems problems-2`.

## Fix-pass read (round 1 fix)

Reader: Fable, the round 2 auditor, 1 Dec 2026. Diff read: `git diff 29a4b26..12e5036 -- app/content/courses/least-squares/` (8 files, 75 insertions, 20 deletions). Every new or changed string was read blind first, as part of the round 2 audit of commit `12e5036` (`docs/reviews/audit-least-squares-1-3-r2.md`, ledger `docs/reports/audit-least-squares-1-3-r2-ledger.md`), then again against this diff. Verdicts and bases follow the auditor brief.

| file | JSON path | new or changed text (short) | verdict | basis |
|---|---|---|---|---|
| l1 | `screens[1].feedback.correct` | every non-zero v with u.v = 0 sits at a right angle to u | correct | the origin is a snapped position; "non-zero" covers it |
| l2 | `screens[1].feedback.byKey.T` | (-2, 1) or (2, -1) would work | correct | -2 + 2 = 0; 2 - 2 = 0 |
| l2 | `screens[5].canvas.params.y` | y range [-5, 7] | correct | the `on-columns` region about (-2, -4) is now inside the chart; target (-2, 1) and c2 = (3, 6) stay in view |
| l3 | `screens[0].widget.options[2].why` | the parts are perpendicular sides of the dashed box and v is its diagonal | correct | orthogonal decomposition v = c1 q1 + c2 q2 |
| l3 | `screens[4].explain.text` | rotations, reflections and permutations are the standard orthogonal matrices | correct | Strang 4.4 |
| l8 | `screens[8].explain.text` | 0.01^2 + 0.01^2 = 0.0002 | correct | 1 + 1.0201 + 0.9801 = 3.0002 |
| l11 | `screens[5].widget.wrong[1]` | slip `uncentred`, value 196 | correct | sum of x y on raw values, 3.5 + 6 + 13.5 + 26 + 40 + 51 + 56 |
| l11 | `screens[5].feedback.byKey.uncentred` | that is the raw sum; use the distances from the means | correct | 196 - 7(4)(6) = 28, the key |
| l11 | `quiz[3].explain.text` | a trendless random walk gives a trend R^2 near 0.44 on average, above 0.8 about one time in seven | correct | Monte Carlo, 200,000 walks of 252 steps: mean 0.435 (se 0.0007), P(R^2 > 0.8) = 0.146 (se 0.0008); round 2 script C11.4 |
| l12 | `screens[2].widget.mutants[0..1]` | `*` for `@`, and `A @ A.T`, each first failing test 1 | correct | `grade-all --code`, 0 failures; own runs agree |
| l12 | `screens[2].feedback.byKey.error` | the code did not load, so no test ran; look for a syntax slip | correct | the grader gives key `error` only for a load failure (own runs: starter `test-1`, syntax error `error`) |
| l12 | `screens[2].explain.text` | strictly, alpha is the intercept for excess returns; on raw daily returns the gap is tiny | correct | raw intercept = alpha + rf(1 - beta); Jensen's alpha |
| problems-2 | `items[2].parts[3].question` | where the perpendicular from the prism meets the panel | correct | p = (2, 3, 7) is the foot of the normal; key (2, 3) |
| homework-2 | `items[9].widget.tests[13]` | test 14, expected neutral (1, -1, -1, 1) | correct | (1, -1, -1, 1) is orthogonal to all three columns and s.n/4 = 1; columns 2 and 3 correlate at 0.99998; normal-equation and QR solutions both pass at 1e-9 |
| homework-2 | `items[9].widget.how` | 14 hidden tests on nine small factor sets | correct | 14 tests; nine distinct F |
| homework-2 | `items[9].widget.mutants[0..5]` | first failing tests 1, 1, 1, 2, 3, 14 | correct | `grade-all --code`, 0 failures |
| homework-2 | `items[9].feedback.byKey.test-1` | check it is s minus fitted; project onto all columns together, with the inverse in the middle | correct | the three named mistakes first fail test 1 (authored mutants, own run) |
| homework-2 | `items[9].feedback.byKey.test-2` | return Ps, not the factor weights | correct | own program first fails test 2 |
| homework-2 | `items[9].feedback.byKey.test-3` | `Q @ Q.T`, not `Q.T @ Q` | correct | own program first fails test 3 |
| homework-2 | `items[9].feedback.byKey.test-7` | "Build it from all three columns of `F`, not only the first two." | wrong | test 7 asks only for a 6 by 6, idempotent, symmetric `P`; a `P` built from the first two columns has all three properties and first fails test 8 (own run). Round 2 finding 8, with a paste-ready fix |
| homework-2 | `items[9].feedback.byKey.test-13` | nearly parallel but independent | correct | cosine 0.99997, rank 2 |
| homework-2 | `items[9].feedback.byKey.test-14` | a correlation above 0.9999, still independent | correct | 0.99998, rank 3 |

Rows: 22. `correct` 21, `wrong` 1, `imprecise` 0, `misleading` 0.

The one `wrong` is the `test-7` line, minor. It is the same item as round 2 finding 8 and is counted once, with round 2. Round 1 graded this class of defect `imprecise` (its finding 10); the round 2 file gives the calibration note. No changed sentence states false mathematics, and no key, slip value or printed figure in the diff is wrong. The fix for round 1 finding 9 was applied to `l12 screens[2]` only; seven other `byKey.error` lines of the same class were outside this diff and are round 2 finding 6.
