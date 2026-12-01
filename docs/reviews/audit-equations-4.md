# Concept audit: equations Level 4 (simultaneous equations), round 1

- Commit read: `704bd68` on branch `audit14-equations-4`. Blind read: no earlier review, audit, ledger, concepts script or author report for these files was opened before the ledger and findings were committed.
- Scope: `l14-two-clues`, `l15-swapping-in`, `l16-where-lines-cross`, `l17-two-baskets`, `review-4`, `homework-4`, `problems-4`, `fluency-l15-swapping-in` (the only fluency set attached to a Level 4 lesson). Stage 0 depth (topic 0.2).
- Sources: Hull, *Options, Futures and Other Derivatives*, ch. 19 (delta); Strang, *Introduction to Linear Algebra*, 5.3 (Cramer's rule); Axler, *Linear Algebra Done Right*, 3.B (consistent and inconsistent systems); Euclid, Common Notions 2 and 3 (equals added to or taken from equals); Clement, Lochhead and Monk (1981) on the reversal error; short derivations; engine source `app/js/engine/widgets/drag-point.js`, `multi.js`, `order.js`, `app/js/engine/grade.js` (relEqual, matchWrong), `app/js/engine/canvas/plane.js` (snap).
- Ledger: `docs/reports/audit-equations-4-ledger.md` (353 rows). Script: `docs/reports/equations-L4-concepts.py` (331 checks).

## Verdict

The level is sound. Every graded key, every numeric slip and every printed figure recomputes. No statement is false. Seven findings, all minor: five are wording that drops a condition or uses an undefined term, one is a tolerance wider than the snap grid, one is a slip collision in the fluency family.

| severity | serious | minor | total |
|---|---|---|---|
| wrong | 0 | 0 | 0 |
| imprecise | 0 | 6 | 6 |
| misleading | 0 | 1 | 1 |
| total | 0 | 7 | 7 |

Ledger verdicts: correct 346, imprecise 6, misleading 1, wrong 0, unverified 0.

## Findings

1. `l14-two-clues.json` | `screens[3].prose` | imprecise, minor | The definition reads "Two equations that share their unknowns are called **simultaneous equations**." Sharing letters is not what makes a pair simultaneous. The defining property is that both must be true at once, for the same values. | Evidence: $x + y = 3$ in one problem and $x + y = 5$ in another share their unknowns and are not a simultaneous pair. l16 `screens[2].prose` already uses the right idea ("makes both equations true at once"). Basis: standard definition (any GCSE text; Axler 3.B speaks of a system that the same values must satisfy). | Fix: replace the sentence with "Two equations that must both be true at once, for the same $t$ and $d$, are called **simultaneous equations**."

2. `l15-swapping-in.json` | `summary.ideas[2]` | imprecise, minor | "Gather on one side and factorise; never divide by the unknown." The rule holds only when the unknown could be 0. `screens[5].explain.text` states the condition ("it could be 0"); the summary drops it. | Evidence: l13 divides by letters throughout ("Divide both sides by $s$", "Divide both sides by $Pr$"), and l16 `screens[8]` divides by $c - b$ after noting it is positive. A learner who keeps "never divide by the unknown" as a rule meets a contradiction one lesson later. Basis: division by $x$ is valid exactly when $x \neq 0$. | Fix: "A line and a curve can meet twice. Gather on one side and factorise. Dividing by $x$ would lose the answer $x = 0$."

3. `l16-where-lines-cross.json` | `summary.ideas[1]`, `quiz[1].widget.options[2].why`, `quiz[1].feedback.correct`, `quiz[1].feedback.generic`; `review-4.json` `items[2].widget.options[2].why`, `items[2].explain.text` | imprecise, minor | "Intercept" is used six times and never defined. The lesson body says only that the lines "start 3 apart". The word is first defined in `functions/l7-slope-and-start`, a later course of the same topic. | Evidence: `grep -i intercept` over `equations/l*.json` finds the word only in the l16 summary and quiz; the concepts script checks this. Basis: brief item 5, a convention stated once where it first matters. | Fix: in `l16` `screens[4].explain.text`, replace "and they start 3 apart" with "and they cross the $y$-axis 3 apart, at 1 and at 4. The height where a line crosses the $y$-axis is its **intercept**". The explanation then has four sentences, so drop the last one into the caption, or split as follows, which keeps three: "At $m = 2$ both lines climb 2 for every 1 across. Their **intercepts**, the heights where they cross the $y$-axis, are 1 and 4, so they stay 3 apart and never meet: the lines are **parallel**. Algebra agrees: $2x + 1 = 2x + 4$ gives $1 = 4$, which is false."

4. `l16-where-lines-cross.json` | `screens[9].widget.points[0].tol` | imprecise, minor | The break-even drag accepts four positions that are not the crossing. P snaps to 0.5 and the tolerance is 0.6, measured as a straight-line distance, so $(9.5, 25)$, $(10.5, 25)$, $(10, 24.5)$ and $(10, 25.5)$ all grade as correct while the label shows, for example, "P (10.5, 25)". | Evidence: `drag-point.js` `near()` uses `Math.hypot(dx, dy) <= tol`; `plane.js` snaps both coordinates to `snap`. The script lists five passing snapped positions. The three other drags of the level (l16 `screens[0]`, `screens[1]`, l17 `screens[2]`) use 0.2 or 0.3 and pass only the exact point. | Fix: set `"tol": 0.3`.

5. `l17-two-baskets.json` | `screens[7].prose` | imprecise, minor | "$\text{2 unknowns} \Rightarrow \text{2 facts, neither a multiple of the other}$". As a need this is true. Read as the recipe the screen presents, it says two such facts are enough, and that is false. | Evidence: $2x + y = 5$ and $4x + 2y = 11$ are not multiples of each other and have no solution (script check). This is the parallel case of l16 and of `hw4-clash`, where the facts are not multiples and no prices fit. What must not be multiples is the two left sides (the baskets), as `screens[5].explain.text` says correctly. Basis: unique solution if and only if $ad - bc \neq 0$ (Strang 5.3). | Fix: replace the display with "$$\text{2 unknowns} \quad\Rightarrow\quad \text{2 facts whose baskets are not multiples of each other}$$".

6. `l17-two-baskets.json` | `screens[3].widget.options[0].why` (id `flip`) | misleading, minor | "You put the 3 on the wrong side. X is the dearer share, so $x$ is the one with 3 added." In the right answer $x = y + 3$ the 3 is added to $y$. "$x$ with 3 added" is $x + 3$, which is the wrong option the learner just chose ($y = x + 3$). | Evidence: the screen's own generic line says it the right way round: "Decide which price is bigger, then add the £3.00 to the other." | Fix: "You put the 3 on the wrong side. X is the dearer share, so add the 3 to $y$: $x = y + 3$."

7. `fluency-l15-swapping-in.json` | `families[0].wrong[0]` (id `bracket-dropped`) and `where` | imprecise, minor | In 86 of the 17,482 draws the bracket-dropped pair equals the swapped-order pair $(y_0, x_0)$. `bracket-dropped` is listed first and `matchWrong` takes the first match, so a learner who solved correctly and typed the pair in the wrong order is told to "put the expression in brackets". | Evidence: full enumeration in the script. Example: $y = -x - 7$ and $5x - 2y = -21$ have the solution $(-5, -2)$; dropping the bracket gives $7x - 7 = -21$, $x = -2$, $y = -5$, which is the swapped pair. | Fix: add to `where` the condition `"(a*x0 + b*(m*x0 + c) - c) != (a + b*m)*(m*x0 + c)"` (the bracket-dropped $x$ is not $y_0$). It removes 86 draws or fewer than 1 per cent.

## Watch list

- Numeric `wrong[]` slips: all 98 recomputed from the mistake the `byKey` line names (script `slip()`), each also checked clear of the key band. None is wrong. Region slips of the two drags (l16 `screens[0]` `once`, `screens[9]` `fee` and `four`) hold the snapped position their line names.
- Keys, accept figures and printed figures: every linear pair solved by Cramer's rule in exact fractions and substituted back; curve crossings by enumeration. The l16 `screens[3]` accept line "5/3, or 1.67" sits inside its tolerance of 0.005 ($|1.67 - 5/3| = 0.0033$). Finding 4 is the one tolerance fault.
- Canvas hints and feedback that quote a label or position: l16 `screens[0]` (lockX, snap 0.5, target $(2.5, 6)$), `screens[1]` $(4, 3)$, `screens[9]` $(10, 25)$ and l17 `screens[2]` $(12.5, 7)$ are all snapped positions. l16 `screens[4]` slider runs $-2$ to 4 in steps of 0.5, so $m = 0$, 2 and 4 named in the feedback can all be set.
- Code widgets: none in the level.
- Lesson pointers: l14 `screens[1]` "the last screen" (screen 1, £4.00) holds; l15 `screens[2]` "what the balance did" (screen 2) holds; l16 `screens[0]` "Back to the cinema" and `screens[1]` "the prices you found by subtracting the orders" point to l14, correct; `hw4-derive-general` "a pair solved earlier" is l14 `screens[4]`, correct. Problem parts that name "part 2" or "part 3" match their one-based positions.
- Dropped hypotheses and conventions: findings 1, 2, 3 and 5. "Same sign subtract, opposite signs add" is stated with "equal in size" (l14 `screens[7]`). Delta is defined where it is used (l17 `screens[9]`, `hw4-hedge`). Dividing by $c - b$ is justified by $c > b$ (l16 `screens[8]`). The negative root in `p-remote-cars` is rejected on the stated domain.
- Multi-select `byKey` lines (l15 `screens[5]` `x0`, quiz `neg`, `r4-curve` `o`, `hw4-curve` `o`): `multi.js` returns the first wrong pick, else the first missing option, so each line fires only when that option alone is missing. Correct as written.
- `p-salt-solutions` part 1 lists the true equation $0.15x + 0.4y = 0.25(x + y)$ under `wrong`. The question asks for the right side "as one number" and the line begins "True, but", so this is a form request, not a false verdict. No finding.

## Overlap with earlier reads

Read after the blind commit `ddcd158`: `docs/reviews/review-equations-3-4.md` (second reader, with its fix pass), and the author reports `docs/reports/problems-equations.md` and `docs/reports/fluency-equations.md`. No earlier concept audit covers Level 4, `problems-4` or the fluency set (the round 1 audit of this course read Levels 1 to 3).

The earlier review has four conceptual findings on Level 4 files (severity `wrong` or `misleading`): 15 (l16 `screens[4]` `steep` line backwards), 18 (l16 `screens[8]` a typed "n =" marked wrong), 19 (l17 `screens[0]` `n3` line misattributed) and 26 (review-4 `items[2]` "Substituting gives 3 = 5"). All four were fixed before the commit read here, and each fixed sentence has a `correct` row in this ledger. Its other Level 4 findings are layout, voice, continuity or freshness.

| conceptual findings | count |
|---|---|
| this audit only | 7 |
| earlier review only (all fixed before this read) | 4 |
| both | 0 |

`wrong` findings new to every earlier read: 0 (this audit has no `wrong`).

One link: finding 3 here comes from the fix of earlier finding 16. That fix replaced "slope" by "gradient" or "intercept" across the level and defined gradient at first use (l16 `screens[4]`), but left "intercept" undefined. Earlier finding 14 (the zero-product rule given without a reason) was fixed and the reason now reads correctly (l15 `screens[5].explain.text`, ledger row `correct`).

## Gates

- `node tools/validate.mjs`: 0 errors (6441 warnings, none new: no content changed).
- `node tools/run-number-scripts.mjs --only docs/reports/equations-L4-numbers.py`: 1 passed. The same for `problems-equations-numbers.py` and `fluency-equations-numbers.py`: 1 passed each.
- `node tools/grade-all.mjs --file <path> --local-cdn <pkgs>` on all eight files (none has a code widget; run for the expression and numeric keys): 0 failures each.
- `docs/reports/equations-L4-concepts.py`: 331 checks, 7 failing, exit 1. Each failing check is tagged FINDING and maps to findings 1 to 7. All 324 other checks pass.
- No playthrough (content unchanged).

## Fix pass

Fixer (Opus), branch `fix14-equations-4` from `f1f037e`.

1. fixed | A system is simultaneous because one pair of values must satisfy every equation at once (the definition of a system's solution set); the new sentence says so for $t$ and $d$.
2. fixed differently | Dividing both sides by $u$ is valid exactly when $u \neq 0$, so the rule is conditional; the summary now reads "Never divide by an unknown that could be 0, or you may lose an answer." The auditor's "Dividing by $x$ would lose the answer $x = 0$" is true only of the screen 5 example, not as a general summary line.
3. fixed differently | $y = 2x + 1$ and $y = 2x + 4$ cross the $y$-axis at 1 and 4 (set $x = 0$); `screens[4].explain.text` now defines **intercept** there in three sentences, reordered from the auditor's text so no sentence reaches 20 words (validator O2 warning count unchanged at 6441).
4. fixed | `drag-point.js` accepts `hypot(dx, dy) <= tol` and P snaps to 0.5, so 0.6 admits the four neighbours at distance 0.5; `tol` 0.6 to 0.3 (tolerance change), which admits only $(10, 25)$, as the concepts script confirms.
5. fixed | A pair has exactly one solution iff its coefficient determinant is non-zero, that is iff the left sides (baskets) are not proportional; $2x + y = 5$, $4x + 2y = 11$ shows non-proportional facts can still clash. Display now reads "2 facts whose baskets are not multiples of each other".
6. fixed | The right option is $x = y + 3$, where 3 is added to $y$; the `flip` line now says "add the 3 to $y$: $x = y + 3$".
7. fixed differently | Own enumeration: of 17,482 draws the bracket-dropped $x$ equals $y_0$ in 200, but the full pair equals $(y_0, x_0)$ in only 86, so the auditor's condition would remove 200 draws, not 86. Added `"xs != y0 or ys != x0"` to `where` (gen.js supports `or`; both are existing lets), which removes exactly the 86 collisions. Concepts script: the fluency enumeration hard-coded the old `where`, so it now applies the new condition when the file carries it (the check itself is unchanged and still fails without the condition).

Gates: validator 0 errors (6441 warnings, as before); concepts script 331 checks, exit 0; `run-number-scripts --only equations` 6 of 6 passed; voice scan 35: 0 and 0; playthrough l14, l15, l16, l17 and `--fluency equations/fluency-l15-swapping-in`, desktop and `--mobile`, all passed; grade-all on the five changed files, 0 failures. No keys, slips or hidden tests changed; one tolerance changed (finding 4).

## Fix-pass read

Reader blind to the findings above. Range `f1f037e..faafa0a`, course folder only: seven changed strings or values in five files.

| # | File, path | Claim | Verdict | Basis |
|---|---|---|---|---|
| 1 | `fluency-l15-swapping-in.json`, `families[0].where[4]` | `xs != y0 or ys != x0` keeps the two wrong answers apart | correct | Enumerated the whole draw range with exact fractions (venv Python): 37,800 draws, 17,482 pass the four old conditions, 86 of those have (xs, ys) = (y0, x0), for example x0 = -5, m = -1, c = -7, a = 5, b = -2. The new condition removes exactly those 86 and leaves 17,396. The float form the engine evaluates agrees with the exact test on every draw. `gen.js` parses `or` (line 106). The bracket-dropped answer never equals the key, since that needs c = bc, and c = 0 and b = 1 are excluded. |
| 2 | `l14-two-clues.json`, line 433 prose | Two equations that must both be true at once, for the same $t$ and $d$, are simultaneous equations | correct | Standard definition. $2t + d = 11$, $3t + d = 15$ recomputed: t = 4, d = 3. |
| 3 | `l15-swapping-in.json`, `summary.ideas[2]` | Never divide by an unknown that could be 0, or you may lose an answer | correct | The lesson's own case $x^2 = 2x$: dividing by $x$ leaves $x = 2$ and loses $x = 0$. Three sentences, longest 15 words. |
| 4 | `l16-where-lines-cross.json`, line 585 explain | The intercepts, where the lines cross the $y$-axis, are 1 and 4 | correct | $y = 2x + 1$ and $y = 2x + 4$ at $x = 0$. The definition of intercept is the standard one and comes before its later uses at lines 1048 and 1120. |
| 5 | same string | "so they stay 3 apart" | imprecise | The vertical gap is 3 at every $x$. The distance between the lines is $3/\sqrt{5} \approx 1.34$ (computed). The gap needs its direction. |
| 6 | same string | They never meet, so they are parallel: $2x + 1 = 2x + 4$ gives $1 = 4$, false | correct | Subtract $2x$ from both sides. Distinct lines in a plane that never meet are parallel. |
| 7 | `l16-where-lines-cross.json`, drag-point P `tol` 0.6 to 0.3 | Only the break-even point grades as right | correct | Target (10, 25): $10 + 1.5 \times 10 = 25 = 2.5 \times 10$. P snaps to 0.5 on both axes (`plane.js` line 1463) and the widget uses Euclidean distance (`drag-point.js` line 62). The nearest other snap points are 0.5 away, outside 0.3; the old 0.6 accepted four neighbours such as (10.5, 25), where the brokers differ by £0.50. The target is itself a snap point, so it stays reachable. Playthrough of the lesson green, desktop and `--mobile`. |
| 8 | `l17-two-baskets.json`, line 385 `why` (option `flip`) | X is dearer, so add the 3 to $y$: $x = y + 3$ | correct | "X costs £3.00 more than Y" is $x = y + 3$. With $2x + 3y = 41$: y = 7, x = 10, and 20 + 21 = 41. |
| 9 | `l17-two-baskets.json`, line 763 formula | 2 unknowns need 2 facts whose baskets are not multiples of each other | correct | For $a_1x + b_1y = c_1$, $a_2x + b_2y = c_2$ there is one solution exactly when $(a_1, b_1)$ and $(a_2, b_2)$ are not multiples, so the condition on the baskets is the right one. It also covers $2a + b = 20$ with $4a + 2b = 45$, which the old wording let through. Matches line 625. |

Verdict: 0 wrong, 1 imprecise, 0 misleading (9 rows). Validator 0 errors at `faafa0a`.

Fix for row 5, `l16-where-lines-cross.json` line 585, `explain.text`:

```
"text": "At $m = 2$ both lines climb 2 for every 1 across. Their **intercepts**, the heights where they cross the $y$-axis, are 1 and 4, so one line stays 3 above the other. They never meet, so they are **parallel**: $2x + 1 = 2x + 4$ gives $1 = 4$, which is false.",
```

Outside the diff:
- `l17-two-baskets.json` line 969, `summary.ideas`: "Two unknowns need two facts that are not multiples of each other" keeps the wording that line 763 dropped. It is true as a necessary condition, but it no longer matches the formula. Suggested: "Two unknowns need two facts whose baskets are not multiples of each other."
- `l17-two-baskets.json` line 763: a gap fact such as $x = y + 3$ has no basket in the lesson's sense. The rule still holds once it is written $x - y = 3$; no change proposed.
