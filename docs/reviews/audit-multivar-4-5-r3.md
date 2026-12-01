# Concept audit: multivar levels 4 and 5, round 3

Commit read: `341cbde` (branch `audit14-multivar-4-5-r3`). Rounds 1 and 2 and their fix passes are in this base.
Scope: `l13-volume`, `l14-other-regions`, `l15-polar`, `l16-bell-curve-area`, `review-4`, `homework-4`, `problems-4`, `l17-stretching-the-grid`, `l18-three-inputs`, `l19-many-constraints`, `l20-edges-count`, `review-5`, `homework-5`, `problems-5` in `app/content/courses/multivar/`. No fluency set is attached to l13 to l20. Stage 1, full ledger.
Blind: no `docs/reviews/review-*multivar*`, `review-1.3*`, `review-problems-1.3*`, earlier `audit-multivar-4-5*` file, ledger, concepts script or author report was opened before the first commit of this file. One slip to declare: when checking the format of `docs/BACKLOG-INBOX.md` I saw its last four lines, which are earlier multivar audit bullets (engine asks on choice distractors, `[shown-arithmetic]` and `place` keys). The ledger and all seven findings below were already written; none of them touches those bullets.
Sources: Stewart, *Calculus* 8e, 14.7, 14.8, 15.1 to 15.3, 15.6 to 15.9; Casella and Berger, *Statistical Inference* 2e, 3.3, 4.2, 4.3; Nocedal and Wright, *Numerical Optimization* 2e, 12.2 and 12.8; Luenberger, *Investment Science*, 6.6; Rudin, *Principles of Mathematical Analysis*, Theorem 6.12. Engine sources read for canvas and grading claims: `app/js/engine/widgets/order.js`, `docs/AUTHORING.md` (numeric `unit: "%"`, `order` `same`).
Ledger: `docs/reports/audit-multivar-4-5-r3-ledger.md` (2,479 rows). Script: `docs/reports/multivar-L4-5-concepts-r3.py` (924 checks, 2 failing, both findings below).

## Verdict

The mathematics of both levels is sound. Every graded key, every numeric slip and every printed figure was recomputed and agrees at its printed precision (922 passing checks, including 13 Monte Carlo checks at 2,000,000 draws). No key, slip, accept line or printed figure is wrong. The two `wrong` rows are a cross-course pointer and one hint sentence. The five other findings are wording and grading-order points.

| severity | serious | minor | total |
|---|---|---|---|
| wrong | 0 | 2 | 2 |
| imprecise | 0 | 4 | 4 |
| misleading | 0 | 1 | 1 |
| total | 0 | 7 | 7 |

Ledger verdicts: correct 2,466, wrong 2, imprecise 10, misleading 1, unverified 0 (the seven findings cover thirteen rows).

## Findings

1. `l16-bell-curve-area.json` | `screens[9].explain.text` | wrong, minor | The last sentence says "You will use this density throughout the `random-vars` course, and `limits-thm` shows why it appears everywhere." The `random-vars` course never uses the normal density. | Evidence: no file in `app/content/courses/random-vars/` holds "normal density" or `\sqrt{2\pi}`; the only mention of a normal is one aside in `random-vars/homework-5`. The density is defined and used in `limits-thm` (`l7-bell-curve`, `l8-lognormal`, `l15-new-variables`, `homework-4`), and `limits-thm/l11-sums-look-normal` is the "why it appears everywhere" lesson. Script check "l16 s9 pointer" fails. | Fix, replace the last sentence with: "You will use this density throughout the `limits-thm` course, which also shows why it appears everywhere."

2. `l17-stretching-the-grid.json` | `screens[1].hints[0].text` | wrong, minor | "The box and the six pieces fill 12 square units together." The box alone is 12 square units; the box and the pieces together would be 19. The hint means the parallelogram. | Evidence: box $4 \times 3 = 12$, pieces $1.5 + 1 + 1 + 1 + 1 + 1.5 = 7$, parallelogram 5 by the shoelace formula, and $5 + 7 = 12$. The next hint and the explanation use the right decomposition. Script check "l17 s1 hint" fails. | Fix: "The parallelogram and the six pieces fill the box: 12 square units together."

3. `l17-stretching-the-grid.json` `screens[9].widget`, `l19-many-constraints.json` `screens[9].widget` and `screens[9].feedback.byKey.var`, `homework-5.json` `items[7].widget` | imprecise, minor | Three `order` widgets grade one order of two logically independent lines, so a valid derivation is marked wrong. (a) l17: lines `tri` and `rect` both subtract pieces from the box, and the screen's own second hint says "the algebra can follow either order". (b) l19: `final` and `var` each need only the `wi` and `budget` lines; `byKey.var` says "so it comes last", which does not follow. (c) homework-5: `jac` and `exp` are both needed by `dens` and neither needs the other. | Basis: `order.js` compares the sequence to `answer` position by position unless `same` or `after` is set (`sameOrder`, lines 36 to 44); none of the three widgets sets either. | Fix: add `"same": [["tri", "rect"]]` to the l17 widget, `"same": [["final", "var"]]` to the l19 widget and `"same": [["jac", "exp"]]` to the homework-5 widget (AUTHORING, `order`, item 201). Replace l19 `byKey.var` with: "The variance uses $\tfrac\lambda2$ from the budget line, so it comes after that line."

4. `l17-stretching-the-grid.json` | `screens[2].explain.text` | imprecise, minor | "This size, $|x_u y_v - x_v y_u|$, is the **Jacobian** $|J|$" defines the Jacobian as the absolute value. The standard definition is the signed determinant $\partial(x, y)/\partial(u, v) = x_u y_v - x_v y_u$, with $|J|$ as the area factor (Stewart 15.9, Definition 7 and Theorem 9). The lesson's own `summary.trap` uses the standard sense: "A negative Jacobian is not a negative area". | Evidence: by the bolded definition a Jacobian cannot be negative, so the trap line contradicts it. Every formula in the lesson writes $|J|$, so no key changes. | Fix, replace the last sentence with: "The number $J = x_u y_v - x_v y_u$ is the **Jacobian**; its size $|J|$ is the factor by which the map scales area."

5. `l20-edges-count.json` | `summary.ideas[2]`, `screens[5].hints[0].text` (and the second objective) | imprecise, minor | "With position limits the optimum sits on the boundary when the free optimum breaks a limit" and "The peak is outside, so the best point is on the boundary" drop a hypothesis: the objective has no other stationary point inside the region. | Evidence: for $e^{-40(x - 0.5)^2} + 2e^{-40(x - 3)^2}$ on $[0, 1]$ the free peak is at 3, outside, and the best allowed point is at 0.5, inside (script check "counterexample"). The lesson's examples are a concave score and a convex variance, each with one stationary point, so every answer stands; `problems-5` part 3 of the first item states it correctly ("The plane's only stationary point lies outside"). Basis: Stewart 14.7, method 9. | Fix for the hint: "The only stationary point is outside, so the best point is on the boundary." Fix for `summary.ideas[2]`: "Extremes can be inside, on an edge, or at a corner. If the only stationary point breaks a position limit, the optimum sits on the boundary. Long-only at a 10% target has volatility 28.48%, against 27.79% unconstrained." The objective can stay once the summary carries the condition.

6. `l17-stretching-the-grid.json` | `screens[0].hints[0].text` | misleading, minor | "Read the second number in the caption as you drag. Does it change?" The caption is "Cell at (u, v): area 0.25. Image: area 0.125". Its second number is the cell's $v$ coordinate, which does change as the cell is dragged; the hint means the image's area, which does not. | Evidence: `screens[0].canvas.derive.caption` prints `P.x`, `P.y`, 0.25 and the image area, in that order. | Fix: "Read the image's area at the end of the caption as you drag. Does it change?"

7. `l18-three-inputs.json` | `screens[10].widget.options[2].why` | imprecise, minor | "You treated the limit as fixed." The limit is fixed, at 1.5, so the line names something that is not a mistake. The slip behind "The same" is treating the distance as unchanged by the third desk. | Evidence: the screen's prose keeps the limit at 1.5 for two and three desks; $X^2 + Y^2 + Z^2 \ge X^2 + Y^2$ on every draw (Monte Carlo check "l18 s10"). | Fix: "You took the distance as unchanged. It now has three squares to add up, so it is never smaller and is bigger on average."

## Watch list

- Numeric `wrong[]` slips: all 255 numeric slip values of the 109 numeric widgets recomputed from the mistake their `feedback.byKey` line names (script function `key`); each agrees inside its own tolerance and none falls inside its key's tolerance. Expression slips (`tex`) re-derived by hand, ledger rows marked.
- Keys, accept figures, printed figures: all recomputed; every accept line agrees with its own tolerance. Fraction keys entered to 4 places against a tolerance of 0.00005 (`problems-4`, `problems-5`) are 0.000033 from the exact fraction, inside it. `l19` screen 7 has key 0.0667 with `unit: "%"`, which AUTHORING defines as the fraction form, so 6.67 typed with the unit is right.
- Canvas hints and feedback quoting a label or position: `l14` screens 0, 1 and 5 (snap 0.05 and 0.04 reach 0.5, 0.8 and 0.36; caption values match), `l15` screen 0 (slider 0.5 to 2 in steps of 0.25; caption 0.0393 and 0.1571), `l16` screen 0 (label 0.8862 at $a = 3$), `l17` screen 0 (caption 0.125; finding 6 on the hint's wording), `l18` screen 0 (step 0.05 reaches 0.8; caption 0.0200), `l19` screen 0 (snap 0.5 reaches (1, 2); caption 22.44 at the start and 14.00 at the minimum), `l20` screen 0 (G at 6.83). All render the quoted value.
- Code widgets: one, `l18` screen 4. It has no `byKey.test-N` lines. All six hidden tests reproduced with CPython `random.Random` (the same generator as Pyodide 0.27.7). Wrong program run: two draws per point fails test 1 with 0.5. A constant $\tfrac16$ fails test 1 by inspection (the test expects 0.2). Correct alternatives: strict `<` and the module-level `random.seed` pass every test; drawing all $x$ first, then all $y$, then all $z$ fails the fixed-seed tests, and the `how` line states the required draw order, so that is declared. The tolerance claim (0.003 is 3.6 standard errors) is right.
- Lesson pointers: "the first lesson of this level" (l13), "the last lesson" (l15), "level 4" (l15, l16), "lesson 11" ($\nabla g \ne \mathbf{0}$ is stated there), "lesson 20" (long-only boundary, screen 10), "Vectors and Matrices, lesson 10" (`vectors/l10-undoing` names $ad - bc$ the determinant), "Topic 1.5" (`limits-thm/l14` and `l15`) all check. The `random-vars` pointer does not: finding 1.
- Hypotheses and conventions: Fubini is stated for continuous $f$ (l13 screen 8); the fold screen covers one-to-one (l17 screen 6); the multiplier rule carries its independence condition and the linear exception (l19 screen 8); the extreme value theorem carries "closed, bounded" (l20 screens 3 and 7). Dropped hypothesis: finding 5. Convention at odds with the standard: finding 4.

## Overlap with earlier reads

Read after the blind commit (`1667b3c`): `docs/reviews/audit-multivar-4-5.md` (round 1, 22 findings, fix pass and its fix-pass read) and `docs/reviews/audit-multivar-4-5-r2.md` (round 2, 9 findings and fix pass). The level 4 and 5 entries of `review-1.3.md` were scanned (sentence-length and £ notes only, all fixed); `review-problems-1.3-c.md` and the author report `multivar-5.md` were searched for the terms of my findings and hold none of them. The earlier ledgers and concepts scripts were not opened.

| Conceptual findings | Count |
|---|---|
| Found by this round only | 7 |
| Found by an earlier read only | 31 (22 in round 1, 9 in round 2) |
| Found by both | 0 |

- All 31 earlier findings were fixed in the base I read, so none was there to be found again. Each fixed string is a `correct` row of this ledger, and every figure the earlier rounds corrected (2.7164, 1.49365, 1.6926, 0.8889, 3.1418) is recomputed in this round's script.
- None of my seven is in round 1 or round 2. Three were looked at and passed by an earlier read: round 2's watch list calls the `random-vars` and `limits-thm` pointers "all correct" (finding 1 shows the first is not); both rounds list "the absolute value of the Jacobian" as a convention taught correctly without noting that the bolded definition is of the absolute value (finding 4); round 2 checked the boundary reasoning case by case for a convex objective, which is right, but not the general wording of the summary (finding 5).
- Findings 1 and 2 are sentences from the original lesson files (`git log -S` puts both in the first merge of the level), not from either fix pass.
- New `wrong` in this round, unseen by every earlier read: 2, both minor (findings 1 and 2). The fix-pass read of round 2's fix (appended to `audit-multivar-4-5-r2.md`) adds 0. Under the convergence rule (at most one new `wrong` per three levels) these two levels do not close on this round, although neither `wrong` touches a definition, method, key or figure.

## Gates

- `node tools/validate.mjs`: 0 errors, 6,439 warnings. No `[shown-arithmetic]` warning names any of the fourteen files.
- `node tools/run-number-scripts.mjs --only multivar`: 2 of 507 scripts, 2 passed, 0 new failures.
- `node tools/grade-all.mjs --file content/courses/multivar/l18-three-inputs.json --code --local-cdn <pkgs>`: 13 widgets checked, 1 Python code widget run, 0 failures. It is the only file of the fourteen with a code widget.
- `docs/reports/multivar-L4-5-concepts-r3.py`: 924 checks, 2 failing, exit 1. The two failures are findings 1 and 2 and stay failing until the content is fixed.
- No playthrough: content is unchanged. No content, engine or state file was edited.

## Fix pass

Fixer: Opus, branch `fix14-multivar-4-5-r3` from `12938af`. No key, slip, tolerance or hidden test changed.

1. fixed | `random-vars` has no file with "normal density" or $\sqrt{2\pi}$ (one aside in `homework-5`); `limits-thm` uses the density in `l7-bell-curve`, `l8-lognormal`, `l15-new-variables` and `homework-4`, and `l11-sums-look-normal` is the CLT lesson. Sentence now names `limits-thm` only.
2. fixed | Box $4 \times 3 = 12$; pieces $1.5 + 1 + 1 + 1 + 1 + 1.5 = 7$; shoelace on $(0,0), (3,1), (4,3), (1,2)$ gives $\tfrac{0 + 5 + 5 + 0}{2} = 5$; $5 + 7 = 12$. Hint now says the parallelogram and the pieces fill the box.
3. fixed differently | `same` (AUTHORING `order`, item 201) permutes a group among its own places, and each group is adjacent in `answer`. Dependencies: l17 `expand`, `tri` and `rect` each need only `box`, and `sub` needs all three, so the group is `["expand", "tri", "rect"]`, not just the two pieces; l19 `final` and `var` each need `wi` and `budget` only; homework-5 `jac` and `exp` each need `map` only, and `dens` needs both. Replaying every permutation through the grading lines of `order.js` (scratch `replay.mjs`) accepts exactly the 6, 2 and 2 valid orders and no other. l19 `byKey.var` now says "so it comes after that line"; it still fires when `var` stands before `budget`.
4. fixed | Stewart 15.9, Definition 7: the Jacobian is the signed determinant $\partial(x, y)/\partial(u, v)$, and Theorem 9 uses its absolute value. Here $J = -\tfrac12$ and $|J| = \tfrac12$; the sentence now defines $J$ and calls $|J|$ the area factor, matching the trap line.
5. fixed | Own check: $e^{-40(x-0.5)^2} + 2e^{-40(x-3)^2}$ peaks at 3, outside $[0, 1]$, yet its maximum on $[0, 1]$ is at 0.5, inside. The hint, `summary.ideas[2]` and the second objective now say "the only stationary point". The screen 5 score is a concave quadratic with one stationary point, $(1, 0)$, so 0.88 stands; 28.48% and 27.79% are unchanged.
6. fixed | The derive caption prints `P.x`, `P.y`, 0.25 and the image area in that order, so the second number is the cell's $v$; the hint now points to the image's area at the end of the caption.
7. fixed | The limit stays 1.5 in the prose, so "treated the limit as fixed" names no mistake; $X^2 + Y^2 + Z^2 \ge X^2 + Y^2$ on every draw, so the distance never falls. The line now names taking the distance as unchanged.

Not changed, for the orchestrator: with finding 4's signed definition, a few loose uses remain that call a positive area factor "the Jacobian" where $J < 0$ (`homework-5` item 7 explanation "The Jacobian $\tfrac12$", `l17` slip line "2, the Jacobian of the reverse map"). Both are outside the findings and read as the size.

Gates (from `app/`): validator 0 errors, 6,439 warnings; voice scan 35 on the six files, 0 and 0; concepts script 923 checks, 0 failing, exit 0 (the `random-vars` check is conditional on the old sentence and no longer runs; the script is unedited); `run-number-scripts.mjs --only multivar` 2 of 2 passed; playthrough of `l16`, `l17`, `l18`, `l19`, `l20` and `homework-5`, desktop and `--mobile`, all passed; `grade-all.mjs --code` on the six files, 74 widgets and 1 Python code widget, 0 failures.

## Fix-pass read

Reader: Fable, branch `fpread14-multivar-4-5-r3` from `07bccbd`, diff `12938af..07bccbd` of `app/content/courses/multivar/` only, rows written before reading the findings. Numbers and order replays: `scratchpad/multivar-4-5-fpread/num.py` (venv Python), which mirrors `sameOrder` and the first-misplaced key of `app/js/engine/widgets/order.js` and enumerates all 720 orders of each widget. No hidden test, key, slip value or tolerance is in the diff.

| # | File and path | Claim | Verdict | Basis |
|---|---|---|---|---|
| 1 | `homework-5` `items[7].widget.same` `[["jac","exp"]]` | The Jacobian line and the exponent line may swap | correct | `jac` and `exp` each need only `map`; `dens` needs both. 2 logically valid orders, 2 accepted, sets equal; 718 rejected. `byKey.dens` and `byKey.ind` are true on every order that returns them (156 and 162). $x_u y_v - x_v y_u = -\tfrac14 - \tfrac14 = -\tfrac12$ recomputed. |
| 2 | `l16` `screens[9].explain.text` | "You will use this density throughout the `limits-thm` course, which also shows why it appears everywhere." | imprecise | $\sqrt2 = 1.4142$, 41% holds. `limits-thm` has the normal from `l7-bell-curve` on and the central limit theorem in `l11-sums-look-normal`, but `l1` to `l6` (6 of 19 lessons) never mention it, so "throughout" overstates. `random-vars` has no lesson that mentions it, so the course swap is right. |
| 3 | `l17` `screens[1].hints[0]` | The image's area is at the end of the caption | correct | Caption template: "Cell at (P.x, P.y): area 0.25. Image: area …". Shoelace on the image gives 0.125 for every P. |
| 4 | `l17` `screens[2].hints[0]` | Parallelogram plus six pieces fill the box, 12 square units | correct | Box $4 \times 3 = 12$; pieces $2(1.5) + 2(1) + 2(1) = 7$; $3 \cdot 2 - 1 \cdot 1 = 5$; $5 + 7 = 12$. |
| 5 | `l17` `screens[3].explain.text` | $J = x_u y_v - x_v y_u$ is the Jacobian; $\lvert J\rvert$ is the area scale factor | correct | Stewart, Calculus, 15.9, Definition 7 (signed determinant) and Theorem 9 (absolute value). $-\tfrac14 - \tfrac14 = -\tfrac12$. |
| 6 | `l17` `screens[9].widget.same` `[["expand","tri","rect"]]` | Expansion, triangles and rectangles may come in any order | correct | Each needs only `box`; `sub` needs all three. 6 valid orders, 6 accepted, sets equal; 714 rejected. `byKey.sub` (174 orders) and `byKey.abs` (180) are true on every order that returns them; the generic line ("Start with the box") is returned only when `box` is not first (360 orders). The point hint ("the algebra can follow either order, but the box must come first") agrees. $ab + ad + bc + cd - ab - cd - 2bc = ad - bc$. |
| 7 | `l18` choice `same` option, `why` | The distance is never smaller and is bigger on average | correct | $X^2 + Y^2 + Z^2 \ge X^2 + Y^2$ pointwise. Tails with variance $\tfrac12$ each: two desks $e^{-2.25} = 0.1054$, three desks $P(\chi^2_3 > 4.5) = 0.2123$. |
| 8 | `l19` `screens[9].widget.same` `[["final","var"]]` | Final weights and variance may swap | correct | $\sigma_p^2 = \sum \sigma_i^2 w_i^2 = (\tfrac\lambda2)^2 \sum 1/\sigma_i^2$ needs `wi` and `budget`, not `final`. 2 valid orders, 2 accepted, sets equal; 718 rejected. $1/42.3611 = 0.023607$. |
| 9 | `l19` `screens[9].feedback.byKey.var` | "…so it comes after that line." | correct | On all 152 orders that return key `var`, `var` sits before `budget`. The old "comes last" would contradict the new group. |
| 10 | `l20` `objectives[1]` | If the only stationary point breaks a limit, the best point is on the boundary | correct | An interior extreme of a differentiable function is stationary (Fermat); with none inside, the extreme of a continuous function on a closed bounded region is on the boundary. |
| 11 | `l20` score screen `hints[0]` | "The only stationary point is outside…" | correct | $S_{w_1} = 2 - 2w_1 - w_2$, $S_{w_2} = 1 - 2w_2 - w_1$: unique solution $(1, 0)$, outside $[0, 0.6]^2$. Edge $w_1 = 0.6$: $0.84 + 0.4w_2 - w_2^2$, maximum 0.88 at 0.2. |
| 12 | `l20` `summary.ideas[2]` | Same rule; 28.48% long-only against 27.79% free | correct | Free solve at 10%: $w = (-0.0833, 0.5, 0.5833)$, vol 27.79%. Long-only $w = (0, \tfrac13, \tfrac23)$: variance 0.08111, vol 28.48%. In this example the stationary point is the Lagrange one on the budget and target lines, which the screen states. |

Outside the diff (signed-Jacobian sweep of l13 to l20, `review-4`, `review-5`, `homework-4`, `homework-5`, `problems-4`, `problems-5`; every "Jacobian", `|J|` and `J` use read):

| # | File and path | Text | Verdict | Basis |
|---|---|---|---|---|
| O1 | `l17` `screens[3].feedback.byKey.inverse` | "You multiplied by 2, the Jacobian of the reverse map." | imprecise | Reverse map $u = x + y$, $v = x - y$: $u_x v_y - u_y v_x = -2$. Under the new definition the Jacobian is $-2$; 2 is its size. |
| O2 | `l17` `screens[8].prose` | "…multiply by the Jacobian: $\iint \dots \lvert x_u y_v - x_v y_u\rvert\,du\,dv$" | imprecise | The formula multiplies by $\lvert J\rvert$, not $J$. |
| O3 | `l17` `summary.ideas[1]` | "multiply by the Jacobian $\lvert J\rvert$" | imprecise | Calls $\lvert J\rvert$ the Jacobian after screen 3 gave that name to $J$. |
| O4 | `homework-5` `items[7].explain.text` | "The Jacobian $\tfrac12$ and the exponent…" | imprecise | The item's own `jac` line gives $-\tfrac12$ and $\lvert J\rvert = \tfrac12$. |
| O5 | `l17` `screens[9].explain.text` | "With $(a, b) = (x_u, y_u)\,du$ and $(c, d) = (x_v, y_v)\,dv$ this is the Jacobian." | imprecise | $ad - bc = J\,du\,dv$ with those edges, not $J$. |
| O6 | `homework-5` `items[7].feedback` | Key `fact` falls to the generic line "The map and its Jacobian come before the density." | imprecise | Returned for example on map, jac, exp, fact, dens, ind, where map and Jacobian already precede the density. 160 orders return `fact`. |
| O7 | `l19` `screens[9].feedback` | Key `final` falls to the generic line "The budget comes after $w_i = \tfrac{\lambda}{2\sigma_i^2}$." | imprecise | Returned for example on setup, cond, wi, final, budget, var, where the budget is already after $w_i$. 152 orders return `final`. |

Consistent with the signed definition and left alone: `l17` "Polar is a Jacobian" ($J = r > 0$), the stretch slips ($J = 6$), `summary.trap` ("A negative Jacobian is not a negative area"), `l18` spherical $\rho^2 \sin\phi$ (order $\rho, \phi, \theta$), `homework-5` items 0 and 1 ($J = 3$ and $\tfrac{1}{2v}$, both positive), and every `|J|` in `review-5` and `problems-5`. The level 4 files never use the word.

Verdict: in the diff, 12 rows, 0 `wrong`, 1 `imprecise` (row 2), 0 `misleading`. Outside the diff, 7 `imprecise` (O1 to O5 signed-Jacobian wording, O6 and O7 order feedback), 0 `wrong`. Gate run: `grade-all.mjs --file` on `homework-5`, `l17` and `l19`, 0 failures. No playthrough: no browser in a second read, and no content was edited.

Paste-ready fixes (old, then new; JSON-escaped):

- Row 2, `l16` `screens[9].explain.text`: `You will use this density throughout the \`limits-thm\` course, which` becomes `You will meet this density again in the \`limits-thm\` course, which`
- O1, `l17` `screens[3].feedback.byKey.inverse`: `You multiplied by 2, the Jacobian of the reverse map.` becomes `You multiplied by 2, the area factor of the reverse map.`
- O2, `l17` `screens[8].prose`: `and multiply by the Jacobian:` becomes `and multiply by the size of the Jacobian:`
- O3, `l17` `summary.ideas[1]`: `multiply by the Jacobian $|J|$ of $x, y$ in terms of $u, v$.` becomes `multiply by $|J|$, the size of the Jacobian of $x, y$ in terms of $u, v$.`
- O4, `homework-5` `items[7].explain.text`: `The Jacobian $\\tfrac12$ and the exponent` becomes `The area factor $|J| = \\tfrac12$ and the exponent`
- O5, `l17` `screens[9].explain.text`: `this is the Jacobian.` becomes `this is $J\\,du\\,dv$: the Jacobian times the cell's area.`
- O6, `homework-5` `items[7].feedback.byKey`: add `"fact": "Factoring needs the density of $(U, V)$ first."` (`fact` is before `dens` on all 160 orders that return it).
- O7, `l19` `screens[9].feedback.byKey`: add `"final": "The final weights need $\\tfrac\\lambda2$ from the budget line first."` (`final` is before `budget` on all 152 orders that return it).

## Follow-up fix

Fixer: Opus, branch `fix14b-multivar-4-5` from `ba2281b`, input the eight paste-ready lines of the fix-pass read. No key, slip value, tolerance, `same` group or hidden test changed; two `byKey` lines added. Order replay: scratch `multivar-4-5-fix/replay2.mjs` mirrors `gk`, `sameOrder` and the first-misplaced key of `app/js/engine/widgets/order.js` over all 720 orders of each widget.

1. Row 2, `l16` `screens[9].explain.text`: fixed | `limits-thm` lessons `l1` to `l6` hold no "normal", "bell" or $\sqrt{2\pi}$; it appears from `l7-bell-curve` on and `l11-sums-look-normal` is the CLT lesson, so "throughout" becomes "meet this density again in".
2. O1, `l17` `byKey.inverse`: fixed | Reverse map $u = x + y$, $v = x - y$: $u_x v_y - u_y v_x = (1)(-1) - (1)(1) = -2$, so 2 is its size; now "the area factor of the reverse map". Slip $\tfrac23 \cdot 2 \cdot 2 = 2.6667$ unchanged.
3. O2, `l17` screen 8 prose: fixed | The displayed formula multiplies by $|x_u y_v - x_v y_u| = |J|$; now "multiply by the size of the Jacobian".
4. O3, `l17` `summary.ideas[1]`: fixed | Screen 2's explanation names $J$ the Jacobian and $|J|$ its size; now "multiply by $|J|$, the size of the Jacobian of $x, y$ in terms of $u, v$".
5. O4, `homework-5` `items[7].explain.text`: fixed | The item's `jac` line gives $\tfrac12 \cdot (-\tfrac12) - \tfrac12 \cdot \tfrac12 = -\tfrac12$ and $|J| = \tfrac12$; now "The area factor $|J| = \tfrac12$".
6. O5, `l17` screen 9 explain: fixed | $ad - bc = x_u\,du \cdot y_v\,dv - y_u\,du \cdot x_v\,dv = (x_u y_v - x_v y_u)\,du\,dv = J\,du\,dv$; now "this is $J\,du\,dv$: the Jacobian times the cell's area".
7. O6, `homework-5` `items[7].feedback.byKey.fact`: fixed | Replay: 2 accepted, `fact` returned on 160 orders and on every one stands before `dens`; `fact` splits the $(U, V)$ density, so "Factoring needs the density of $(U, V)$ first." is true wherever it fires. `jac` and `exp` (120 each, only when before `map`) still take the generic line.
8. O7, `l19` `screens[9].feedback.byKey.final`: fixed | Replay: 2 accepted, `final` returned on 152 orders and on every one stands before `budget`; `final` substitutes $\tfrac\lambda2$ from the budget line, so the new line is true wherever it fires. `wi` (144) and `cond` (120) still take the generic line.

Gates (from `app/`): validator 0 errors, 6,439 warnings; voice scan 35 on the four files, 0 and 0; concepts script 923 checks, 0 failing, exit 0 (unedited); `run-number-scripts.mjs --only multivar` 2 of 2 passed; playthrough of `l16`, `l17`, `l19` and `homework-5`, desktop and `--mobile`, all passed; `grade-all.mjs --file` on the four files, 0 failures (none has a code widget).
