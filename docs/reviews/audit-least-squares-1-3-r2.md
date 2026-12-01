# Concept audit, round 2 (blind): least-squares levels 1 to 3

- Commit read: `12e5036` (round 1 and its fix pass are in the base). Branch `audit14-least-squares-1-3-r2`.
- Scope: topic 1.4, Stage 1, full ledger. Lessons `l1` to `l12`, `review-1` to `-3`, `homework-1` to `-3`, `problems-1` to `-3`, `fluency-l11-fitting-a-line` (the only fluency set of the course). 23 files.
- Blind: no `docs/reviews/` file naming `least-squares` or `1.4`, no earlier ledger or concepts script and no author report was opened before the commit that holds the ledger and the findings below. The overlap table and the fix-pass read were added afterwards. One slip, stated plainly: after this file and the ledger were written, and before the commit, a `tail -5` of `docs/BACKLOG-INBOX.md` (to find where to append) showed five round 1 inbox bullets. No finding, verdict or fix was changed after that.
- Sources: Strang, *Introduction to Linear Algebra* 5e, chapter 4 (4.1 orthogonality of the four subspaces, 4.2 projections, 4.3 least squares, 4.4 Gram-Schmidt and QR); Trefethen and Bau, *Numerical Linear Algebra*, lectures 11, 12, 18, 19 (conditioning of least squares); Golub and Van Loan, *Matrix Computations*, 5.3 (operation counts); Casella and Berger, 11.3 (simple linear regression); Hull, *Options, Futures and Other Derivatives*, 3.4 (minimum-variance hedge ratio); Nelson and Kang (1984) on trend regressions of random walks; NumPy 2.0 documentation for `linalg.qr`, `linalg.solve`, `linalg.lstsq`, `cov`, `var`.
- Ledger: `docs/reports/audit-least-squares-1-3-r2-ledger.md`, 1217 rows. Script: `docs/reports/least-squares-L1-3-concepts-r2.py`, 185 checks. Own programs for the code widgets: `docs/reports/least-squares-L1-3-concepts-r2-progs.mjs`.

## Verdict

No false definition, theorem, method, convention or graded key was found. Every key, accept figure, printed figure and numeric slip recomputes. The one empirical claim (the trend R^2 of a random walk) holds under simulation. The two `wrong` findings are both feedback lines of code widgets that name a mistake which the page grader routes to another key, the class the watch list asks for. All eight findings are minor.

Ledger: 1217 rows. `correct` 1203, `wrong` 8 (two findings: one class of seven `byKey.error` lines, one `byKey.test-7` line), `imprecise` 6, `misleading` 0, `unverified` 0.

| severity | serious | minor | findings |
|---|---|---|---|
| wrong | 0 | 2 | 6, 8 |
| imprecise | 0 | 6 | 1, 2, 3, 4, 5, 7 |
| misleading | 0 | 0 | |

## Findings

1. `l3-orthonormal.json` | `screens[7].widget.options[2].why` (id `qb`) | imprecise, minor | The line says "Multiplying by Q again rotates further". The screen is about any 3 by 3 orthogonal matrix. A reflection, or any symmetric orthogonal matrix, has QQ = I, so for those `x = Qb` is right. Screen 4 of the same lesson lists reflections and permutations as orthogonal. | Basis: Q = I - 2uu^T with |u| = 1 is orthogonal and symmetric, so Q^2 = I (script `F1 reflection`). The option is still the wrong general answer; only its reason overreaches. | Fix, paste-ready:
   `"why": "Multiplying by $\\mathbf{Q}$ again applies $\\mathbf{Q}$ twice. That undoes it only when $\\mathbf{Q}$ is its own transpose, as a reflection is. In general you need $\\mathbf{Q}^T$."`

2. `l5-dropping-a-perpendicular.json` | `summary.ideas[2]` | imprecise, minor | "A stock's beta is the projection multiple of its returns onto the market's." Screen 8 and quiz 3 both say "ignoring average returns"; the summary, the line a learner keeps, drops the condition. The usual beta is Cov/Var, the slope with an intercept (lesson 12). The two agree only when the means are removed or zero, as they happen to be in screen 8's data. | Basis: Hull 3.4; lesson 12 screen 4 shows the two slopes differ on raw returns (1.345 against 1.275). | Fix:
   `"Ignoring average returns, a stock's beta is the projection multiple of its returns onto the market's. The error is its idiosyncratic part."`

3. `l6-projection-matrix.json` | `summary.ideas[1]` and `summary.formula.note` | imprecise, minor | The summary and the formula card state P = A(A^T A)^-1 A^T for "the column space of A" with no condition. The inverse exists only when the columns of A are independent. The condition appears once, on screen 9, inside the derivation. | Basis: Strang 4.2; with columns (1,1,1) and (2,2,2) the matrix A^T A is singular (script `F3 dependent`; lesson 10 screen 6 makes the same point later). | Fix:
   `summary.ideas[1]`: `"Onto the column space of $\\mathbf{A}$, when its columns are independent, $\\mathbf{P} = \\mathbf{A}(\\mathbf{A}^T\\mathbf{A})^{-1}\\mathbf{A}^T$, with the inverse in the middle."`
   `summary.formula.note`: `"Needs independent columns. With orthonormal columns $\\mathbf{Q}^T\\mathbf{Q} = \\mathbf{I}$, so $\\mathbf{P} = \\mathbf{Q}\\mathbf{Q}^T$."`

4. `l7-error-perpendicular.json` | `screens[0].widget.options[3].why` (id `ten`) | imprecise, minor | "10 is |b - P|^2 at P = (0, 0) alone." Read as written, 10 occurs only at the origin. The neighbouring option's line says P = (4, 2) also reads 10, and the canvas confirms it. The intended sense is "10 is the first number alone". | Basis: |b - P|^2 = 10 at both snapped points x = 0 and x = 4 (script `F4 ten at two places`). | Fix:
   `"why": "10 is only the first number, $|\\mathbf{b} - P|^2$, at P = (0, 0). Subtract $|P - \\mathbf{p}|^2 = 5$ there."`

5. `l8-qr.json` | `screens[3].feedback.byKey.upper` | imprecise, minor | "There q_i comes before a_j, which contains it, so they are not 0." Entries above the diagonal of R are not forced to be 0, but they can be 0: orthogonal columns give a diagonal R. The lesson's own code screen has that case (A = [1 m] with m = (-1, 0, 1)), and quiz 1 words it correctly ("need not be 0"). | Basis: r_ij = q_i . a_j for i < j is zero whenever a_j is orthogonal to q_i (script `F5 zero above diagonal`). | Fix:
   `"upper": "You tapped the entries above the diagonal. There $\\mathbf{q}_i$ comes before $\\mathbf{a}_j$, which may contain it, so nothing forces them to be 0."`

6. Seven `feedback.byKey.error` lines | wrong, minor | Each line names a mistake that does not produce the key `error`. The page grader sets `error` only when the code fails to load (`app/js/engine/widgets/code.js`, the `key:` line of `grade`). An unfilled `...`, a missing float conversion, a wrong `A` or a return of the wrong shape all load, then fail a numbered test. So the named mistake is shown the `test-1` line, and this line is shown only for a load failure such as a syntax slip, where its advice does not apply. | Evidence: for every widget the untouched starter is routed to `test-1`, and a syntax error to `error` (own runs, table below). `l12-beta-by-hand.json screens[2]` already carries the right wording. | Fix, paste-ready, same pattern as `l12 screens[2]`:
   - `l8-qr.json screens[9].feedback.byKey.error`: `"Your code did not load, so no test ran. Look for a syntax slip, such as an unclosed bracket, in the two lines you filled in."`
   - `l12-beta-by-hand.json screens[1].feedback.byKey.error`: `"Your code did not load, so no test ran. Look for a syntax slip, such as an unclosed bracket, in the line you filled in."`
   - `l12-beta-by-hand.json screens[3].feedback.byKey.error` and `screens[5].feedback.byKey.error`: `"Your code did not load, so no test ran. Look for a syntax slip, such as an unclosed bracket, in the two lines you filled in."`
   - `l12-beta-by-hand.json screens[9].feedback.byKey.error`: `"Your code did not load, so no test ran. Look for a syntax slip, such as an unclosed bracket, in the code you added."`
   - `homework-2.json items[9].feedback.byKey.error` and `homework-3.json items[3].feedback.byKey.error`: `"Your code did not load, so no test ran. Look for a syntax slip, such as an unclosed bracket or a missing colon."`

7. `l12-beta-by-hand.json` | `screens[4].widget.options[1].why` (id `accuracy`) | imprecise, minor | "these differ in the second decimal". The two betas are 1.3449 and 1.2755. Their first decimal digits already differ (3 against 2). The sentence is true only in the sense that the gap, 0.07, sits in the second decimal place. The `byKey.accuracy` line beside it states the gap plainly. | Basis: script `C12.1` and `F7 rounding`. | Fix:
   `"why": "You blamed rounding. `solve` is accurate to about 15 digits; these differ by 0.07, so the model changed."`

8. `homework-2.json` | `items[9].feedback.byKey.test-7` | wrong, minor | "Build it from all three columns of `F`, not only the first two." Test 7 asks only that `P` is 6 by 6, idempotent and symmetric. A projection built from the first two columns has all three properties, so that mistake passes test 7. It first fails test 8, whose line then says "A transpose may be missing". The learner who makes the named mistake never sees this line, and is sent after a transpose instead. | Evidence: own program "P from the first two columns only, fitted and neutral from all" first fails test 8; script check `F8` (the one failing check) shows that such a P meets `[[6, 6], True, True]`. Mistakes that do first fail test 7 are a `P` that is not idempotent or not symmetric with tests 1 to 6 passing. | Fix, two lines:
   - `byKey.test-7`: `"`P` should be 6 by 6, with $\\mathbf{P}^2 = \\mathbf{P}$ and $\\mathbf{P}^T = \\mathbf{P}$. Check its shape, then compare `P @ P` and `P.T` with `P`."`
   - `byKey.test-8`: `"Three independent factors on three stocks span every direction, so `P` is $\\mathbf{I}$ and the neutral signal is $\\mathbf{0}$. Check that `P` uses every column of `F` and that no transpose is missing."`
   A content option for the author, not a finding: a hidden test that compares `P` entry by entry on the six-stock, three-factor set would catch the two-column `P` at its own line.

## Watch list

- Numeric slips: every `wrong[]` value in the 23 files was recomputed from the mistake its `byKey` line names (101 numeric widgets and the numeric cells of 49 tables in `grade-all`; values in the ledger rows and the script). None gives another value. Expression slips (39 widgets) were recomputed the same way.
- Keys, accept figures and printed figures: all recompute at their printed precision. Accept lines sit inside their own tolerance (for example `l3 screens[5]` 5/9 against 0.5556 with 0.001; `problems-2 items[1].parts[3]` 0.7082 with 0.005 for an answer asked to 2 decimal places; `problems-3 items[2].parts[4]` 0.3333 with 0.0005 for 3 decimal places). The validator gives no `[shown-arithmetic]` warning on these files.
- Canvas labels and positions: the `vectors` canvas snaps a dragged head to `params.snap` (line 216 of `vectors.js`) and the `plane` canvas snaps a point on a curve to `snapX` (line 1464 of `plane.js`). Every position a hint, option or feedback line quotes is a snapped position inside the domain: `l1 screens[1]` (-2,-1), (2,1), (-1,2); `l1 screens[2]` (-2,4) and the two wrong regions; `l2 screens[0]` (2,-1), (-2,1); `l2 screens[5]` (-2,1), and the `row-null` region holds the snapped point (-2, 0.5), which the target tolerance does not; `l3 screens[0]` (3,-2); `l4 screens[2]` (-1.6,1.2) on the 0.2 grid; `l5 screens[0]` x = 6.6 on the 0.1 grid with the three wrong regions clear of the target; `l6 screens[0]` (2,1), (4,2); `l7 screens[0]` (5,2.5), (0,0), (4,2), (6,3) on the 0.5 grid. Slider answers (`l4 screens[0]` 1.2, `l9 screens[1]` 1.5) are slider steps.
- Code widgets: eight widgets, 74 own wrong or alternative programs, plus the starter and a syntax error on each, run under the page grader (Pyodide 0.27.7 through `tools/code-runner.mjs`). Results:

| widget | tests | `test-N` lines checked with own wrong programs | wrong program passing all tests | correct alternative failing a test |
|---|---|---|---|---|
| `l8 screens[9]` `ls_qr` | 9 | `test-1`: `Q @ b` and `R @ rhs` first fail test 1 | none found (4 tried; 2 first fail test 2) | none (normal equations, `lstsq`, hand back-substitution, `inv`, list return all pass) |
| `l12 screens[1]` `design` | 5 | `test-1`: swapped columns, `vstack`, no ones column first fail test 1 | none found (4 tried) | none (3 pass) |
| `l12 screens[2]` `fit` | 6 | `test-1`: no ones column, `[beta, alpha]`, `solve(A.T @ A, y)`, x on y first fail test 1; authored mutants agree | none found | none (`inv`, `lstsq`, `polyfit`, centred formula pass) |
| `l12 screens[3]` `beta_cov` | 5 | `test-1`: uncentred, divided by `dy @ dy`, `cov`/`var` mix, half-centred first fail test 1 | none found | none (matching `ddof`, `dx @ y`, `np.sum` form pass) |
| `l12 screens[5]` `r_squared` | 5 | `test-1`: ratio not subtracted, `resid = A @ xhat`, uncentred total, alpha left out first fail test 1 | none found | none (squared correlation, explained over total pass) |
| `l12 screens[9]` `two_betas` | 5 | `test-1`: intercepts returned, wrong axis, stock 2 first, no ones column first fail test 1 | none found | none (two fits, centred formula as a tuple pass) |
| `homework-3 items[3]` `ols` | 7 | `test-1`: no ones column, ones last, rows for columns; `test-3`: first factor only, one fit per factor | none found | none (`lstsq`, QR pass) |
| `homework-2 items[9]` `project_out` | 14 | `test-1` to `test-5`, `test-8` to `test-14`: the named mistake first fails its own test. `test-6`: reached only by a neutral signal right to 5e-10 but not exact. `test-7`: the named mistake first fails test 8 (finding 8) | none found (18 tried) | none (taught formula with `inv` and with `solve`, `pinv`, `lstsq`, hand Gram-Schmidt, rank from diag(R), list return all pass, including the two nearly collinear sets at 1e-9) |

  `byKey.error`: on all eight widgets the starter is keyed `test-1` and a syntax error is keyed `error`. Seven of the eight `error` lines describe a runtime mistake (finding 6); `l12 screens[2]` is right.
- Lesson pointers against the level map: `l3 screens[5]` and `l4 screens[1]` "Level 2" (projections, correct); `l4 screens[3]` "the last lesson" (l3 basis, correct); `l6 screens[2]` and `l7 screens[2]` "last lesson" (l5 and l6 data, correct); `l9 screens[8]` "the next lesson" (l10, correct); `l12 screens[3]` "the last lesson" (l11 slope formula, correct); `l12 quiz[3]` and `homework-3 items[3]` "the lesson" figures 1.275, 1.345 and `fit` (correct).
- Hypotheses and conventions: independent columns are stated where the inverse is first derived (`l6 screens[9]`), in `l7 screens[6]`, `l8 screens[7]`, `l10 screens[7]` and `homework-3`; the summary of l6 drops it (finding 3). "Ignoring average returns" is stated for every no-intercept beta except the l5 summary (finding 2). Residual = observed minus fitted is stated at first use (`l9 screens[0]`). Returns are in per cent throughout, and `l12 screens[8]` guards the decimal form with its own slip. `np.cov` over n - 1 against `np.var` over n is stated in `l12 screens[3]` and tested in `review-3 items[7]`. Alpha as an excess-return intercept is noted once (`l12 screens[2]`). R^2 is only used with an intercept. The condition-number rule of thumb is flagged "roughly".

## Empirical claims

- `l11 quiz[3].explain`: "A trendless random walk gives a trend R^2 near 0.44 on average, above 0.8 about one time in seven." Monte Carlo, 200,000 Gaussian random walks of 252 steps regressed on time with an intercept: mean R^2 0.435 (standard error 0.0007), P(R^2 > 0.8) = 0.146 (standard error 0.0008), against 1/7 = 0.143. Both parts hold. Verdict `correct`.
- `l8 screens[8]` and `homework-2 items[6]`: condition numbers 245 and 60,000, and 2,449 and 6.0e6, computed from the singular values. `correct`.

## Overlap with earlier reads

Read after the blind commit `743805b`: `docs/reviews/audit-least-squares-1-3.md` (round 1, its 13 findings and its fix pass) in full; `review-1.4.md`, `review-problems-1.4-a.md`, `-b.md`, `-c.md`, `review-perf-retrofit-13.md` and `review-delta-problems-ac-1.md` searched for each of the eight findings above (no hit).

Every earlier conceptual finding in scope (round 1's 13, and the 6 that round 1 lists from `review-1.4` and `review-problems-1.4-b`) was fixed before the commit read here, so none could be found again. Each fixed text was read blind as part of this round and is `correct` in the ledger, except the `test-7` line (finding 8).

| | count | which |
|---|---|---|
| found by this audit only | 7 | 1, 2, 3, 4, 5, 7, 8 |
| found by both, as a class | 1 | 6: round 1 finding 9 raised the `byKey.error` class on `l12 screens[2]` alone and passed the other seven lines |
| found by the earlier reads only | 18 | round 1 findings 1 to 8 and 10 to 13 (12), `review-1.4` (4), `review-problems-1.4-b` (2); all fixed in the base |

`wrong` findings new to every earlier read: 2 by this round's verdicts. Finding 8 is on text the round 1 fix pass wrote (its finding 10 changed the `test-7` line; the new line names a mistake that first fails test 8). Finding 6 is seven lines round 1 read and passed.

Calibration note, for the convergence count. Round 1 graded this same class, a code feedback line that names a mistake routed to another key, `imprecise` (its findings 9 and 10). This round grades it `wrong`, by the watch-list rule for slips ("a line naming a mistake that gives another value is `wrong`"). Under round 1's calibration this round has 0 `wrong` and 8 `imprecise`. Under the slip rule it has 2. No false mathematics, key, slip value or printed figure was found under either reading.

## Gates

- `node tools/validate.mjs`: 0 errors, 6442 warnings (14 on this course: 8 `key-length`, 5 `O2-explain-answer`, 1 `float-example`; none is `shown-arithmetic`). `content/manifest.json` unchanged.
- `node tools/run-number-scripts.mjs --only least-squares`: 4 of 507 scripts, 4 passed, 0 new failures.
- `node tools/grade-all.mjs --file <each of the 22 content files> --local-cdn <pkgs>`: 274 widgets, 0 failures.
- `node tools/grade-all.mjs --file <path> --code --local-cdn <pkgs>` for `l8-qr.json`, `l12-beta-by-hand.json`, `homework-2.json`, `homework-3.json`: 8 Python code widgets run, 0 failures.
- `docs/reports/least-squares-L1-3-concepts-r2.py`: 185 checks, 1 failing (`F8`, finding 8), exit 1. It exits 0 once finding 8 is fixed and the `F8` check is retired or inverted.
- `node docs/reports/least-squares-L1-3-concepts-r2-progs.mjs app <pkgs>`: prints the key each own program receives; results are in the table above.
- No playthrough: content is unchanged.

## Fix pass

Fixer: Opus, branch `fix14-least-squares-1-3-r2` from `30435f2`. Also covers the one `wrong` row of `## Fix-pass read (round 1 fix)` in `audit-least-squares-1-3.md`, which is finding 8. No key, slip value, tolerance or hidden test changed; mutants added only.

1. fixed | Q orthogonal gives QQ = I exactly when Q = Q^{-1} = Q^T, so `x = Qb` solves the system for a symmetric Q such as a reflection I - 2uu^T; the line now says so and keeps Q^T as the general answer.
2. fixed | With an intercept the slope is Σ(x - x̄)(y - ȳ)/Σ(x - x̄)^2; without one it is Σxy/Σx^2, and the two agree when x̄ = 0 (Hull 3.4); the summary now carries "ignoring average returns".
3. fixed | (A^T A)^{-1} exists iff A has independent columns (Strang 4.2; columns (1,1,1), (2,2,2) give a singular A^T A); added to `summary.ideas[1]` and the formula note.
4. fixed | |b - P|^2 at (0, 0) is 1 + 9 = 10 and at (4, 2) is 9 + 1 = 10, so "alone" was false; |P - p|^2 at (0, 0) is 4 + 1 = 5.
5. fixed differently | Same correction in my own words: r_ij = q_i . a_j for i < j is 0 when a_j is orthogonal to q_i (orthogonal columns give a diagonal R), so the line says a_j "can have a part along q_i" and nothing forces 0.
6. fixed differently | `code.js` line 695 gives key `error` only when `r.error` is set, which is a load failure or a whole-run stall; an exception inside test N gives `test-N` (AUTHORING, engine pass 7 package 1). All seven `error` lines are now load-failure lines. Real advice moved: homework-2 "float arrays, a tuple of three" to `test-1` (mutants: `F` left a list so `F.T` fails, and a two-item return, both first fail test 1); homework-3 "a list of columns" to `test-1` (mutant: `np.column_stack([ones, factors])`, ValueError in test 1). The five lesson lines only said to fill in the starter's `...`; the unfilled starter already reaches `test-1`, whose line states the expected answer, so nothing else moved.
7. fixed | 1.34491 - 1.27548 = 0.0694, about 0.07; the first decimals already differ, so the line now states the gap.
8. fixed differently | Test 7 checks shape, P^2 = P and P^T = P; a two-column P (fitted and neutral from all columns) passes it and first fails test 8, where P must be I (own run). That cause moved to `test-8`. No transpose mistake reached test 8 in my runs (F^T pinv(F F^T) F first fails test 3), so the transpose clause went; `test-8` now names refusing a square F instead (mutant `n <= k` raises in test 8). `test-7` now names a mistake that does reach it: hand Gram-Schmidt subtracting parts along earlier columns of F, not earlier q vectors (mutant, P^2 != P, first fails test 7). Concepts check `F8` asserted a false fact whatever the content said, so it never could pass; it now checks that this P passes test 7, is not I on test 8's F, and is named only by the `test-8` line.

Gates: validator 0 errors (6442 warnings, 14 on this course, as before); voice scan 35 on the eight files 0 and 0; concepts script 185 checks, 0 failing, exit 0; progs script exit 0; `run-number-scripts --only least-squares` 4 of 4 passed; `grade-all --code` on `l8`, `l12`, `homework-2`, `homework-3` 8 code widgets, 0 failures (mutants included); `grade-all --file` on `l3`, `l5`, `l6`, `l7` 0 failures; playthrough of all eight changed files desktop and `--mobile` green.

## Fix-pass read

Reader: Fable, blind to the findings and fix pass above. Diff read: `git diff 30435f2..32baa41 -- app/content/courses/least-squares/` (8 files). Code rows were run under Pyodide through `tools/code-runner.mjs` (`grade-all.mjs --file <path> --code`: 0 failures on all four code files) and through my own harness of 43 programs (scratch `least-squares-1-3-fpread/h.mjs`, 0 mismatches). Numbers recomputed with the venv Python.

| # | File and path | Claim | Verdict | Basis |
|---|---|---|---|---|
| 1 | homework-2 items[9] `byKey.test-1` | Neutral signal is $(1,-1,2,-2)$; make `F` and `s` float arrays; return `(P, fitted, neutral)` with `neutral = s - fitted`; project onto all columns with the inverse in the middle | correct | Recomputed: neutral $(1,-1,2,-2)$, fitted $(2,2,3,3)$. Own codings that first fail test 1: `F` left a list (`F.T`, and `F.shape`), return of two items, return of the neutral alone, `fitted - s`, `F @ F.T` with no inverse, columns projected one at a time, wrong tuple order. Leaving only `s` a list, or integer arrays, passes all 14 tests, so the float advice is harmless but not needed for `s` |
| 2 | homework-2 `mutants[+1]` test 1, "F left a list, so F.T fails" | First fails test 1 | correct | Runner: `AttributeError` inside test 1, key `test-1` |
| 3 | homework-2 `mutants[+2]` test 1, "returns two items" | First fails test 1 | correct | Runner: `IndexError` on `[2]`, key `test-1` |
| 4 | homework-2 `byKey.test-7` | `P` is 6 by 6, idempotent, symmetric; a hand-built $\mathbf{Q}$ needs orthonormal columns; subtract along earlier $\mathbf{q}$, not earlier columns of `F` | correct | Gram-Schmidt (Strang, Introduction to Linear Algebra, 4.4). My own wrong Gram-Schmidt on the 6 by 3 `F` gives $\mathbf{Q}^T\mathbf{Q}$ with $-0.34$ off the diagonal and $\mathbf{P}^2 \ne \mathbf{P}$; with `fitted` from `lstsq` it first fails test 7. See hole A for the natural coding |
| 5 | homework-2 `mutants[+3]` test 7 | First fails test 7 | correct | Runner: 0 failures; with two columns the wrong and right Gram-Schmidt agree, so tests 1 to 3 pass |
| 6 | homework-2 `byKey.test-8` | Three independent factors on three stocks give `P` $= \mathbf{I}$ and neutral $\mathbf{0}$; build `P` from every column; raise only when rank is below the column count | correct | $\det\mathbf{F} = -2$, rank 3. Own codings that first fail test 8: `P` from `F[:, 0:2]` with `fitted` by `solve` (it passes test 7, being a true projection), refusing $k \ge n$, refusing a square `F`. Test 11 still needs the rank refusal, which the line keeps |
| 7 | homework-2 `mutants[+4]`, `mutants[+5]` test 8 | First fail test 8 | correct | Runner: 0 failures |
| 8 | homework-2 `byKey.error`; homework-3 `byKey.error` | Code did not load, no test ran; look for a syntax slip (unclosed bracket, missing colon) | correct | `code-runner.mjs` and AUTHORING engine pass 7 (2): key `error` only on a load failure. Runner: unclosed bracket and missing colon give `error`; an exception or an endless loop inside the function gives `test-1`; the starter gives `test-1`. A top-level `NameError` also gives `error`, which "look for" does not exclude |
| 9 | homework-3 items[3] `byKey.test-1` | Matches `fit`; start with ones; give `np.column_stack` a list of columns, not `[ones, factors]` | correct | Recomputed `[0.128826, 1.275483]`. Own codings: `[ones, factors]` and `(ones, np.array(factors))` raise `ValueError` in test 1; no ones column fails test 1; `[ones, np.array(factors).T]` passes all 7, and the line does not forbid it |
| 10 | homework-3 `mutants[0]` test 1 | First fails test 1 | correct | Runner: 0 failures |
| 11 | l12 screens[1], [3], [5], [9] `byKey.error`; l8 screens[9] `byKey.error` | Code did not load; syntax slip in the filled lines | correct | Runner, each widget: an unclosed bracket in a filled line gives `error`; the untouched starter (`...` left in) loads and gives `test-1`, so the old "fill in the `...`" text was never shown here |
| 12 | l12 trap option `accuracy` `why` | The two betas differ by about 0.07 | correct | $1.34491018 - 1.27548291 = 0.0694$ |
| 13 | l3 option `qb` `why` | $\mathbf{Q}\mathbf{Q}$ undoes $\mathbf{Q}$ only when $\mathbf{Q} = \mathbf{Q}^T$, as for a reflection | correct | For orthogonal $\mathbf{Q}$: $\mathbf{Q}^2 = \mathbf{I} \iff \mathbf{Q} = \mathbf{Q}^{-1} = \mathbf{Q}^T$. Checked: a rotation by 0.7 fails, a reflection passes and is symmetric |
| 14 | l5 summary idea 3 | Ignoring average returns, beta is the projection multiple | correct | Matches the lesson's screen ("We ignore average returns for now") and l12's trap: without the ones column the slope is $\mathbf{m}\cdot\mathbf{s}/\mathbf{m}\cdot\mathbf{m}$ |
| 15 | l6 summary idea 2 and formula note | $\mathbf{P} = \mathbf{A}(\mathbf{A}^T\mathbf{A})^{-1}\mathbf{A}^T$ needs independent columns | correct | $\mathbf{A}^T\mathbf{A}$ is invertible exactly when the columns are independent (Strang 4.2) |
| 16 | l7 option `ten` `why` | 10 is only the first number at P = (0, 0); $|P - \mathbf{p}|^2 = 5$ there | correct | $\mathbf{b} = (1,3)$, $\mathbf{p} = (2,1)$: 10 and 5 at (0, 0). The old "alone" was false (10 also at (4, 2)); the new text does not claim it |
| 17 | l8 `byKey.upper` | Above the diagonal $\mathbf{a}_j$ can have a part along $\mathbf{q}_i$; nothing forces 0 | correct | $r_{ij} = \mathbf{q}_i\cdot\mathbf{a}_j$ for $i < j$ is free; it can be 0 by chance, which "can" allows |

Verdict: 17 rows; wrong 0, imprecise 0, misleading 0. Voice scan on the course at 35 words: 0 and 0.

Hole A (outside the diff, homework-2 items[9] `byKey.test-4`). The natural coding of both mistakes that tests 7 and 8 now name uses `fitted = P @ s`. Run under Pyodide, a wrong hand Gram-Schmidt with `fitted = P @ s` and a `P` from the first two columns with `fitted = P @ s` both first fail test 4, not 7 or 8. The test-4 line covers the second ("every factor counts at once") but not the first. The recorded mutants reach tests 7 and 8 only by computing `fitted` a second way. Paste-ready fix, a third sentence on `test-4` and one mutant:

- `byKey.test-4`: "The neutral signal is off for three factors. Every factor counts at once, through $(\\mathbf{F}^T\\mathbf{F})^{-1}$ or the $\\mathbf{Q}$ of a QR factorisation. If you built $\\mathbf{Q}$ by hand, subtract the parts along the earlier $\\mathbf{q}$ vectors, not along the earlier columns of `F`."
- mutant, `"test": 4`, `"symptom": "hand Gram-Schmidt along earlier columns of F, fitted from P"`: the test-7 mutant's source with `fitted = F @ np.linalg.solve(F.T @ F, F.T @ s)` replaced by `fitted = P @ s`.

Hole B (outside the diff, note only). With the `error` lines now about loading, a learner who checks an l12 or l8 starter with `...` left in gets the `test-1` line, which names a different slip (for l8, `Q.T @ b` against `Q @ b`). The engine's own starter line shows only on key `error`, so it does not fire here. No content fix proposed; an engine item could show a "fill in the `...`" line when the source still holds a bare `...`.
