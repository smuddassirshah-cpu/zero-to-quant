# Concept audit: multivar levels 4 and 5, round 2 (blind)

- Commit read: `72ef5cc` (round 1 and its fix pass are in the base). Branch `audit14-multivar-4-5-r2`.
- Scope: `l13-volume`, `l14-other-regions`, `l15-polar`, `l16-bell-curve-area`, `review-4`, `homework-4`, `problems-4`; `l17-stretching-the-grid`, `l18-three-inputs`, `l19-many-constraints`, `l20-edges-count`, `review-5`, `homework-5`, `problems-5`. No fluency set is attached to l13 to l20 (the course has fluency sets on l1 to l3 only). Stage 1, full ledger.
- Blind: written before opening any earlier review, audit, ledger, concepts script or author report for these levels. The overlap section was filled after the blind commit.
- Sources: Stewart, *Calculus* 8e, 14.7, 14.8 and 15.1 to 15.9; Casella and Berger, *Statistical Inference*, 3.3 and 4.3; Ross, *A First Course in Probability*, 6.1, 6.2, 7.2; Luenberger, *Investment Science*, 6.6 and 6.7; Nocedal and Wright, *Numerical Optimization*, 12.2; own derivations and simulations in `docs/reports/multivar-L4-5-concepts-r2.py`.
- Ledger: `docs/reports/audit-multivar-4-5-r2-ledger.md`, 2480 rows: correct 2466, imprecise 14, wrong 0, misleading 0, unverified 0.

## Verdict

No `wrong` and no `misleading` finding. Every graded key, every `wrong[]` value (numeric and symbolic), every table cell and every option value was recomputed from the method or the mistake named, and all agree with the content. The code task on l18 behaves as its text says. What is left is one dropped hypothesis and eight small precision points.

| severity | serious | minor | total |
|---|---|---|---|
| wrong | 0 | 0 | 0 |
| imprecise | 0 | 9 | 9 |
| misleading | 0 | 0 | 0 |
| total | 0 | 9 | 9 |

New `wrong` findings against every earlier read: 0.

## Findings

Pattern: `N. file | JSON path | severity, tag | problem | evidence and basis | exact fix`.

1. `l19-many-constraints.json` | `screens[8].prose` (also `summary.ideas[0]`) | imprecise, minor | The general rule "with $n$ variables and $m$ constraints we solve $\nabla f = \lambda_1\nabla g_1 + \dots + \lambda_m\nabla g_m$" is stated with no condition on the constraint gradients. Lesson 11 states the one-constraint condition twice ("assuming $\nabla g \neq \mathbf{0}$ on the curve"). Screen 4 then shows dependent gradients giving multipliers that are merely not unique, so a learner concludes dependence is harmless. | With dependent gradients the system can have no solution at the true optimum: minimise $x + z^2$ on $y = 0$ and $y = x^2$. The only feasible $x$ is 0, the minimum is at the origin, and $\nabla f = (1, 0, 0)$ is not a combination of $(0, 1, 0)$ and $(0, 1, 0)$ (script, `l19 s8 counter-example`; Nocedal and Wright 12.2, LICQ). Minor because every constraint the lesson uses is linear, where the conditions hold without the hypothesis. | In `screens[8].prose`, after "That is $n$ equations plus $m$ equations in $n + m$ unknowns." insert: `It assumes that at the optimum no $\nabla g_k$ is zero or a combination of the others, as lesson 11 assumed $\nabla g \neq \mathbf{0}$.` The summary line can stay.

2. `l15-polar.json` | `screens[8].feedback.byKey.no-half` with `widget.wrong[2]` (0.2108) | imprecise, minor | "You dropped the $\tfrac{1}{2}$ from $r\,dr = \tfrac{1}{2}\,du$, which doubles the answer." The hints and the generic line teach the inside chance first, then the complement. On that route the slip gives $1 - 2(1 - e^{-2.25}) = -0.789$, not 0.2108. The stored value arises only when the tail beyond 1.5 is integrated directly. | Script, `l15 s8 no-half by the taught route is negative`. Direct tail: $\tfrac{1}{\pi}\cdot 2\pi\int_{1.5}^{\infty} e^{-r^2} r\,dr$ without the half is $2e^{-2.25} = 0.2108$. | `You integrated the tail beyond 1.5 directly and dropped the $\tfrac{1}{2}$ from $r\,dr = \tfrac{1}{2}\,du$. That doubles the answer.`

3. `homework-4.json` | `items[7].prompt` (e), `items[7].model` (e), `items[7].rubric[6].text` | imprecise, minor | "Given $I_1 \approx 1.4936$ ... $I_1^2 \approx 1.4936^2 \approx 2.2310$." A learner who squares the given figure gets 2.2308. The printed 2.2310 is the square of the unrounded $I_1 = 1.493648$. | $1.4936^2 = 2.23084$; $(\sqrt{\pi}\,\operatorname{erf} 1)^2 = 2.230985$ (script). l16 screen 5 prints 2.2310, so keep that figure and give one more digit of $I_1$. | Prompt (e): `Given $I_1 \approx 1.49365$, check the inequality in (c) numerically at $R = 1$.` Model (e): `At $R = 1$: $I_1^2 \approx 1.49365^2 \approx 2.2310$.` ($1.49365^2 = 2.230990$.) Rubric unchanged apart from finding 4.

4. `l16-bell-curve-area.json` | `screens[4].explain.text`; `homework-4.json` | `items[7].model` (e), `items[7].rubric[6].text` | imprecise, minor | The upper bound $\pi(1 - e^{-2})$ is printed as 2.7165 in three places. It is 2.716424, which is 2.7164 to four places. | $e^{-2} = 0.135335$, $\pi \times 0.864665 = 2.716424$ (script, `FINDING 4`). | Replace `2.7165` with `2.7164` in all three strings: `At $R = 1$: $1.9859 \le 2.2310 \le 2.7164$.`; `the upper is $\pi(1 - e^{-2}) \approx 2.7164$. Indeed $1.9859 \le 2.2310 \le 2.7164$.`; `(e) Computes $1.9859 \le 2.2310 \le 2.7164$.`

5. `l18-three-inputs.json` | `screens[11].hints[1].text` | imprecise, minor | "$\tfrac{2a}{\sqrt\pi} = \tfrac{3}{1.7725} = 1.6926$". The division shown gives 1.6925; 1.6926 is $3/\sqrt{\pi}$ unrounded. The next figure, 0.1784, is right either way. | $3/1.7725 = 1.692525$; $3/\sqrt{\pi} = 1.692569$ (script). | `$\tfrac{2a}{\sqrt\pi} = \tfrac{3}{\sqrt\pi} = 1.6926$, and times $e^{-2.25}$ that is $0.1784$.`

6. `l16-bell-curve-area.json` | `screens[4].prose` | imprecise, minor | "the square sits outside the disc of radius $R$ and inside the disc of radius $R\sqrt{2}$". "Sits outside" can be read as lying apart from the disc. The squeeze needs containment: $D_R \subset S_R \subset D_{R\sqrt{2}}$, as homework-4 item 8 writes it. | Every point of $D_R$ has $|x|, |y| \le R$, so the disc is inside the square. | `Here $R = 1$: the square contains the disc of radius $R$ and lies inside the disc of radius $R\sqrt{2}$.`

7. `l17-stretching-the-grid.json` | `screens[0].feedback.byKey.same` | imprecise, minor | "You kept the area at 1." The slip value 1 is a ratio: the learner took the image to be the same size as the cell. No area on the screen is 1 (the cell is 0.25, the image 0.125). | Slip 1 = 0.25/0.25. | `You took the image to be the same size as the cell. It is tilted and also smaller; read its area in the caption.`

8. `l18-three-inputs.json` | `screens[11].feedback.correct` | imprecise, minor | "About 21.2%: nearly double the two-desk figure." The ratio is 2.014, a little over double. The explanation and summary say "about double" and "twice", which are fine. | $0.21229 / 0.10540 = 2.014$ (script). | `About 21.2%: just over double the two-desk figure.`

9. `l18-three-inputs.json` | `screens[3].feedback.byKey.d1`, `screens[3].feedback.byKey.d2` | imprecise, minor | The two distractor lines assume one placement. `d1`: "$1 - y$ in the $y$ limit uses $y$ itself", but the token can also be dropped in the $z$ or $x$ slot. `d2`: "$1 - z$ puts the innermost variable into an outer limit", but in the $z$ slot it is the variable's own limit. The rule each line ends on is right. | Three slots, five tokens, `byKey` keyed by token (AUTHORING, `place`). | `d1`: `No slot takes $1 - y$. The $y$ limit cannot use $y$ itself, the $x$ limit is a plain number, and the $z$ limit needs $x$ as well.` `d2`: `No slot takes $1 - z$. Here $z$ is integrated away first, so no limit can use it, its own included.`

## Watch list

- Slip values: all 298 numeric and symbolic `wrong[]` entries recomputed (the script ends with a coverage check; the other four are the tap sets of l13 screen 2 and the drag regions of l14 screen 1, read by hand) from the mistake named in their `byKey` line; each matches within its own `tol` and lies outside the answer band. One line names a route under which the value is not reached (finding 2).
- Keys, accept figures, printed figures: all keys agree. Three printed figures miss in the last place (findings 3, 4, 5).
- Canvas hints that quote a label or position: l13 screen 3 (slider step 0.25 reaches 1, 2, 3; caption reads 2.00 and 6.00), l14 screens 1 and 2 (snap 0.05 reaches 0.5 and 0.8; caption reads 0.250 and 0.640), l15 screen 1 (caption 0.0393 and 0.1571), l16 screen 1 (label at 4 places reads 0.7468 and 0.8862), l17 screen 1 (0.125 at every snapped position), l18 screen 1 (step 0.05 reaches 0.8; caption 0.0200), l19 screen 1 (snap 0.5 reaches (1, 2); caption 14.00, start 22.44), l20 screen 1 (G at (-1.414, 1.414) gives 6.83). All render as quoted.
- Code widget (l18 screen 5, `mc_volume`): the reference passes all six tests in CPython, whose `random.Random` stream is the one Pyodide uses. Wrong programs of mine: two draws per point, returning the count, and drawing all $x$ before all $y$ each fail a fixed-seed test (the first two fail test 1). Correct alternatives pass: the module-level generator after `random.seed(seed)`, `rng.uniform(0, 1)`, and any order of three consecutive draws (the sum is symmetric). The screen has no `byKey.test-N` lines. "Four fixed seeds" is right (1, 1, 2, 7, 42); 0.003 is 3.6 standard errors.
- Lesson pointers: "last lesson" (l16 to l15), "first lesson of this level" (l16 to l13), "level 4" (l17, l18), "lesson 11" (l20, Lagrange on a curve), "lesson 20" (l19), "Vectors and Matrices, lesson 10" (`vectors/l10-undoing` defines the determinant), "Topic 1.5" (`limits-thm/l15-new-variables`), `random-vars`, `limits-thm`: all correct.
- Hypotheses and conventions: Fubini is stated for a continuous $f$ on a rectangle; the square-against-disc gap in the Gaussian argument is closed (l16 screen 5); the fold case and the absolute value are taught for the Jacobian; spherical angles are defined where first used; the extreme value theorem carries "closed, bounded"; the multiplier sign follows $\nabla f = \lambda\nabla g$ throughout, and $\mu = 9/7$ is the derivative of minimum variance in the target under that convention (script, finite difference). One hypothesis is dropped (finding 1).
- Boundary reasoning (l20, review-5, homework-5, problems-5): "the optimum moves onto the limit the free optimum breaks" was checked directly. For a strictly convex objective and one broken linear limit it holds, and the script searches the feasible line in each case.

## Overlap with earlier reads

Read after the blind commit (`58f2ca8`): `docs/reviews/audit-multivar-4-5.md` (round 1, 22 findings, with its fix pass). Its ledger and concepts script were not needed and were not opened. The second reads (`review-1.3.md`, `review-problems-1.3-c.md`) and the author report `docs/reports/multivar-5.md` were taken from round 1's summary of them, not reopened. Round 1 records that the earlier second reads hold no conceptual finding on these levels.

| Conceptual findings | Count |
|---|---|
| Found by this round only | 9 |
| Found by an earlier read only | 22 |
| Found by both | 0 |

- All 22 round 1 findings were fixed in the base I read (`72ef5cc`), so none was there to be found again. I confirm each fix holds: the 34 changed strings are rows of this ledger and of the fix-pass read appended to `audit-multivar-4-5.md`, all `correct`.
- None of my nine is in round 1. Round 1's watch list says every printed figure was recomputed with one miss; findings 3, 4 and 5 here are three more last-place misses it did not catch. Round 1 finding 14 rewrote the explanation of l19 screen 9 but did not raise the missing hypothesis in its prose (finding 1 here).
- Findings 3 and 5 are already reported by the validator as `[shown-arithmetic]` warnings on these files; they were never acted on (inbox bullet).
- New `wrong` in this round: 0, and 0 from the fix-pass read. Under the convergence rule (at most one new `wrong` per three levels) levels 4 and 5 can close once these minor fixes are applied and read.

## Gates

- `node tools/validate.mjs`: 0 errors, 6439 warnings (content unchanged).
- `node tools/run-number-scripts.mjs --only multivar`: 2 of 507 scripts, 2 passed, 0 new failures.
- `node tools/grade-all.mjs --file content/courses/multivar/l18-three-inputs.json --code --local-cdn <pkgs>`: 13 widgets checked, 1 Python code widget run, 0 failures. The wrong programs and correct alternatives were run in the concepts script under the same `isclose` rule.
- `docs/reports/multivar-L4-5-concepts-r2.py`: 1030 checks, 6 failing, exit 1. The six are findings 1 to 5 (finding 4 has two checks) and pass once the fixes above are applied. The other 1024 pass.
- No content, engine or state file was edited. No playthrough was run (content unchanged).

## Fix pass

Opus fixer, branch `fix14-multivar-4-5-r2` from `9d0a4b5`. No key, slip value, tolerance or test changed. Values below computed in CPython (`math.erf`, `math.exp`).

1. fixed differently | Own counter-example check: minimise $x + z^2$ on $y = 0$, $y = x^2$; optimum at the origin, $\nabla f = (1,0,0)$, both $\nabla g = (0,1,0)$, so no multipliers (Nocedal and Wright Thm 12.1 needs LICQ, Def 12.4). Inserted after the count sentence: "The rule is guaranteed at the optimum when no $\nabla g_k$ there is zero or a combination of the others, as lesson 11 assumed $\nabla g \neq \mathbf{0}$. Linear constraints, as in every portfolio here, need no such check." Worded as a sufficient condition so screen 4 (dependent linear gradients, multipliers exist but not unique) is not contradicted; linear equality constraints satisfy a constraint qualification without LICQ (N&W 12.6, linear active constraints).
2. fixed differently | true as stated. Slip value $2e^{-2.25} = 0.21079845$ is exactly double the answer $e^{-2.25} = 0.10539922$, and dropping the half in the direct tail integral $\tfrac{1}{\pi}\cdot 2\pi\int_{1.5}^{\infty} e^{-r^2} r\,dr$ gives it; the line only fires on that value. On the taught route the same slip gives $-0.78920155$, so the route was unnamed. New line: "Your answer is double the true one. Integrating the tail beyond 1.5 directly and dropping the $\tfrac{1}{2}$ from $r\,dr = \tfrac{1}{2}\,du$ gives $2e^{-2.25}$."
3. fixed | false as stated. $1.4936^2 = 2.2308409600$, which is 2.2308, not the printed 2.2310 ($I_1^2 = 2.2309851414$ from $I_1 = \sqrt{\pi}\,\operatorname{erf}1 = 1.4936482656$). Prompt and model now give $I_1 \approx 1.49365$; $1.49365^2 = 2.2309903225$, which rounds to 2.2310, consistent with l16 screen 5.
4. fixed | false as stated. $\pi(1 - e^{-2}) = 2.7164243220$, which is 2.7164 at four places, not the printed 2.7165. Replaced in l16 `screens[4].explain.text`, homework-4 item 8 model (twice) and rubric (e).
5. fixed | false as stated. $3/1.7725 = 1.6925246827$, which is 1.6925, not the printed 1.6926. Hint now divides by $\sqrt\pi$: $3/\sqrt{\pi} = 1.6925687506$, which is 1.6926; times $e^{-2.25}$ it is $0.17839543$, still 0.1784.
6. fixed | Every point of $D_R$ has $|x|, |y| \le R$, so $D_R \subset S_R$; $x^2 + y^2 \le 2R^2$ on $S_R$, so $S_R \subset D_{R\sqrt2}$. Prose now says the square contains the smaller disc and lies inside the larger.
7. fixed | Map $x = (u+v)/2$, $y = (u-v)/2$ has $|J| = \tfrac12$; cell $0.5 \times 0.5 = 0.25$, image 0.125. Slip 1 is the ratio for an image the same size as the cell, so "kept the area at 1" misnamed it. Line now says the learner took the image to be the same size as the cell.
8. fixed | $P_3 = 1 - (\operatorname{erf}1.5 - \tfrac{3}{\sqrt\pi}e^{-2.25}) = 0.21229029$, two-desk $0.10539922$, ratio $2.0141542$: above double, so "nearly" (falling short) is replaced by "just over double".
9. fixed | Three slots, keyed by token: $1 - y$ fails in every slot ($y$ slot uses itself, $x$ slot is a constant, $z$ slot needs $1 - x - y$); $1 - z$ fails in every slot because $z$ is the innermost variable, its own limit included. Both lines rewritten as the audit proposed, after checking each slot.

Gates: validator 0 errors (6439 warnings; the l18 and homework-4 `[shown-arithmetic]` warnings are gone); `multivar-L4-5-concepts-r2.py` 1030 checks, 0 failed, exit 0 (no check edited); `run-number-scripts --only multivar` 2 of 2 passed; voice scan 35 on the six files 0 over; playthrough of l15, l16, l17, l18, l19 and homework-4 green desktop and `--mobile`; `grade-all --code` on the six files 0 failures (74 widgets, 1 Python code widget).

## Fix-pass read (round 2 fix)

Reader: the round 3 auditor (Fable), after committing the blind round 3 findings (`1667b3c`). Diff read: `git diff 9d0a4b5..341cbde -- app/content/courses/multivar/`, 6 files, 12 new or changed content strings (found by a field-by-field comparison of the two commits, so no change inside a long string is missed). Each was checked as a ledger row with the auditor brief's verdicts; every figure is recomputed in `docs/reports/multivar-L4-5-concepts-r3.py`.

| # | file, path | new text (short) | verdict | basis |
|---|---|---|---|---|
| 1 | `homework-4` `items[7].prompt` | "(e) Given $I_1 \approx 1.49365$" | correct | $I_1 = \sqrt{\pi}\,\operatorname{erf}(1) = 1.4936483$, which is 1.49365 at five places |
| 2 | `homework-4` `items[7].model` | "$I_1^2 \approx 1.49365^2 \approx 2.2310$ ... upper $\pi(1 - e^{-2}) \approx 2.7164$ ... $1.9859 \le 2.2310 \le 2.7164$" | correct | $1.49365^2 = 2.230990$; $\pi(1 - e^{-2}) = 2.716424$; $\pi(1 - e^{-1}) = 1.985865$ (script `fig` checks) |
| 3 | `homework-4` `items[7].rubric[6].text` | "$1.9859 \le 2.2310 \le 2.7164$" | correct | as row 2 |
| 4 | `l15-polar` `screens[8].feedback.byKey.no-half` | "Your answer is double the true one. Integrating the tail beyond 1.5 directly and dropping the $\tfrac12$ ... gives $2e^{-2.25}$." | correct | $\tfrac1\pi \cdot 2\pi\int_{1.5}^{\infty} e^{-r^2} r\,dr = e^{-2.25}$; with $r\,dr = du$ in place of $\tfrac12\,du$ it is $2e^{-2.25} = 0.2108$, the stored slip. The line now names the one route that reaches the value |
| 5 | `l16-bell-curve-area` `screens[4].prose` | "the square contains the disc of radius $R$ and lies inside the disc of radius $R\sqrt{2}$" | correct | $|x|, |y| \le R$ on $D_R$; $x^2 + y^2 \le 2R^2$ on $S_R$ (Stewart 15.3, the Gaussian exercise) |
| 6 | `l16-bell-curve-area` `screens[4].explain.text` | "$1.9859 \le 2.2310 \le 2.7164$" | correct | as row 2; the inequality also checked at $R = 0.5, 1, 2, 3$ |
| 7 | `l17-stretching-the-grid` `screens[0].feedback.byKey.same` | "You took the image to be the same size as the cell. It is tilted and also smaller; read its area in the caption." | correct | slip 1 is the ratio $0.25/0.25$; the image is a square of side 0.354 turned through 45 degrees, area 0.125; the caption prints "Image: area 0.125" |
| 8 | `l18-three-inputs` `screens[3].feedback.byKey.d1` | "No slot takes $1 - y$. The $y$ limit cannot use $y$ itself, the $x$ limit is a plain number, and the $z$ limit needs $x$ as well." | correct | the three slots take $1 - x - y$, $1 - x$ and 1; each clause rules out one slot (Stewart 15.6, type 1 solid) |
| 9 | `l18-three-inputs` `screens[3].feedback.byKey.d2` | "No slot takes $1 - z$. Here $z$ is integrated away first, so no limit can use it, its own included." | correct | $z$ is the innermost variable; no limit of an iterated integral may hold its own variable or an inner one |
| 10 | `l18-three-inputs` `screens[11].hints[1].text` | "$\tfrac{2a}{\sqrt\pi} = \tfrac{3}{\sqrt\pi} = 1.6926$, and times $e^{-2.25}$ that is $0.1784$" | correct | $3/\sqrt\pi = 1.692569$; times $0.105399$ is $0.178395$ |
| 11 | `l18-three-inputs` `screens[11].feedback.correct` | "About 21.2%: just over double the two-desk figure." | correct | $0.21229/0.10540 = 2.014$; Monte Carlo at 2,000,000 draws agrees with 0.2123 |
| 12 | `l19-many-constraints` `screens[8].prose` | "The rule is guaranteed at the optimum when no $\nabla g_k$ there is zero or a combination of the others, as lesson 11 assumed $\nabla g \neq \mathbf{0}$. Linear constraints, as in every portfolio here, need no such check." | correct | linear independence of the constraint gradients (LICQ; Nocedal and Wright 12.2, Definition 12.4 and Theorem 12.1); with linear constraints the multiplier rule holds with no qualification (Nocedal and Wright Lemma 12.7); `l11` states $\nabla g \neq \mathbf{0}$ twice; the budget and target are linear |

Result: 12 rows, all `correct`; `wrong` 0, `imprecise` 0, `misleading` 0 in the fixer's text. Nothing goes back to the fixer from this read. One style note, not a verdict: row 12 takes `l19` `screens[8].prose` to 75 words, which the validator reports as a warning (prose over 60 words); the voice gate of 35 words a sentence holds. The fix-pass read for round 2 is done; it adds no `wrong` to round 3's count.
