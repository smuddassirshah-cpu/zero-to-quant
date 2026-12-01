# Concept audit: functions level 4, round 1 (audit session 14)

- Commit read: `704bd68`, branch `audit14-functions-4`.
- Scope: `l14-sliding`, `l15-stretching`, `l16-machine-after-machine`, `l17-running-backwards`, `l18-payoff-is-a-function`, `review-4`, `homework-4`, `problems-4` in `app/content/courses/functions/`. No Fluency set is attached to these lessons (the course has one, on l8).
- Depth: Stage 0 (topic 0.2). The ledger covers definitions, rules, "always / never / every / only" claims, conventions and every graded key, wrong option and slip.
- Blind: written before opening `docs/reviews/review-functions-3-4.md`, the author reports or any earlier audit of this course.
- Sources: Stewart, *Calculus*, 1.1 (piecewise functions), 1.3 (transformations and composition), 1.5 (inverse functions); Edexcel A level Pure Mathematics Year 1, 4.5 to 4.6 (translations and stretches); Hull, *Options, Futures and Other Derivatives*, ch. 10 (payoffs and profit diagrams) and ch. 12 (bull spreads); Tsay, *Analysis of Financial Time Series*, 1.1 (log returns add); canvas and widget source in `app/js/engine/` for snap, sketch and payoff behaviour.
- Ledger: `docs/reports/audit-functions-4-ledger.md` (430 rows). Script: `docs/reports/functions-L4-concepts.py` (572 checks).

## Verdict

The level is sound. Every key, accept figure, numeric slip and printed figure recomputes, and every transformation, composition, inverse and payoff rule holds as stated. There is no `wrong`. Four statements are true only under a condition the text drops; all four are minor and each has a one-sentence fix.

| severity | serious | minor | total |
|---|---|---|---|
| wrong | 0 | 0 | 0 |
| imprecise | 0 | 4 | 4 |
| misleading | 0 | 0 | 0 |
| total | 0 | 4 | 4 |

Ledger verdicts: correct 426, imprecise 4, wrong 0, misleading 0, unverified 0.

## Findings

1. `l14-sliding.json` | `summary.ideas[2]` | imprecise, minor | "A premium paid shifts a payoff down, so the break-even sits to the right of the strike." The conclusion holds for a bought call only. | For a bought put the same downward shift puts the break-even to the left: `l18` `screens[8]` finds £97.00 for a strike of £100.00 (Hull ch. 10). The lesson itself only treats a call, so the summary generalises past what was shown; the script check `l14 summary.ideas[2]` fails until the line names the call. | Replace with: `A premium paid shifts a call's payoff down, so its break-even sits to the right of the strike.` Basis: max(S − K, 0) − p = 0 at S = K + p.

2. `l14-sliding.json` | `screens[1].explain.text`, `screens[1].widget.options[same].text`, `screens[1].widget.options[steep].why` | imprecise, minor | "The two segments always have length $a$" and "The vertical gap is $a$ at every $x$". The slider runs from −4 to 4, and a length is never negative. | At $a = -3$ both segments have length 3 and the solid curve is below the dashed one. The signed gap is $a$; the length is the size of $a$. The learner is told to slide across the negative half and then offered "for every value of $a$". | Option `same` text: `The vertical gap is the same size at every $x$`. Option `steep` why, last sentence: `Measured straight up, both segments have the same length.` Explain: `The two segments always have the same length, the size of $a$. Adding $a$ to every output moves each point by $a$, up or down, so the curve moves as one piece. The sides only look closer because the eye measures sideways.` Basis: (x^2 + a) − x^2 = a for every x, with length equal to the size of a.

3. `l14-sliding.json` | `screens[7].prose` | imprecise, minor | The translations are given as column vectors with no reading of the notation. | The vectors are right (Edexcel Pure 1, 4.5). Column vectors are not used anywhere earlier in topics 0.1 or 0.2 (`grep pmatrix` over `equations`, `ratio` and `functions` finds this screen only), so the convention is used where it first matters without being stated. | Append to the prose: ` The top number is the move across and the bottom number the move up.` Basis: standard column vector convention for a translation.

4. `homework-4.json` | `items[h4-long-calls].model`, part (e), last sentence | imprecise, minor | "The inverse exists only if we restrict to $S > 100$." The "only if" is too strong. | On $S \ge 100$ the P&L is also one to one: −200 is taken once, at $S = 100$, and every larger $S$ gives more (script check `P is one to one on S >= 100 as well`). The rubric line is unaffected. | Replace the sentence with: `The inverse exists once we keep only the rising piece, for example $S \ge 100$.` Basis: 50(S − 104) is strictly increasing and equals −200 only at S = 100.

## Watch list

- Numeric slips: every numeric `wrong[]` value recomputed from the mistake their `feedback.byKey` line names (script function `slips`). None gives another value, and none lies inside the key's tolerance.
- Keys, accept figures, printed figures: all recomputed; every `accept` figure lies inside its own tolerance. The ln table in `l16` `screens[9]` and the logs in `homework-4` `h4-log-return` agree with `math.log` to four places, and the step route (4.8911 + 0.0953) gives the key exactly.
- Canvas hints that quote a label or position: `l14` `screens[9]` (premium slider reaches 3.50 at step 0.5), `l15` `screens[5]` (slider values include 0.5, 1 and 2), `l17` `screens[1]` (P snaps to x multiples of 0.5 on the line, so (−3, −3) is reachable), `l18` `screens[1]` (K slider reaches 105; P snaps to whole pounds, so the label reads (112, 7)), `l18` `screens[3]` (five control points sit at 80, 90, 100, 110, 120, the prices the step hint names), `l18` `screens[5]` (the graph does stop at £90.00). All drag targets and slip regions lie on the 0.5 snap grid and inside the plotted window.
- Sketch (`l18` `screens[3]`): the engine draws a Catmull-Rom spline. With the five points placed exactly, the worst error against the put payoff is inside the 1.5 band, and a call sketch routes to the `call` slip. The exact sketch dips to about −0.74 between £100 and £110. That is an engine matter, raised in the inbox, not a content finding.
- Code widgets: none in these eight files.
- Lesson pointers: `l17` `screens[0]` "Earlier you undid a machine" matches `l2-table-to-rule`. `l16` `screens[9]` and `h4-log-return` "A later course explains" ln matches topic 0.3. `l16` `screens[6]` "We saw these differ by 3" matches `screens[1]`. "Strike" is used in `l14` after `l3`, `l11` and `l13` introduced it.
- Dropped hypotheses and conventions: findings 1 to 4. Checked and found stated: payoff against P&L (`l18` `screens[4]`), "above" against "at least" at a jump (`l18` `screens[6]`), the domain "on all numbers" for the no-inverse question (`l17` quiz), simple against log return (`h4-log-return`), equal axis scales on the three mirror canvases of `l17`.

## Overlap with earlier reads

Read after commit `9a5e4a4`: `docs/reviews/review-functions-3-4.md` (second reader, levels 3 and 4, with its fix pass) and the author report `docs/reports/problems-functions-4.md`. No earlier concept audit covers level 4, and `problems-4` has had no second read.

Level 4 conceptual findings of the earlier review (its numbers): 1 (wrong `forward` slip in l17, fixed), 2 (typed left side graded wrong, since fixed in the grader: `grade.js` drops a typed label), 12 ($S$ undefined, fixed), 33 (missing `in-y` slip, fixed), and the notation and continuity items 9, 11, 14, 15 (ln, sold call, GCSE $gf(x)$, GCSE transformation names, all fixed). All eight were fixed before the commit read here, so a blind read of this commit could not find them again; I confirm each fix holds (the slip is 72,887.5, $S$ is defined, the `in-y` slip routes, $gf(x)$ is bridged).

| | count |
|---|---|
| found by this audit only | 4 |
| found by the earlier review only | 8 (all fixed before this read) |
| found by both | 0 |

Finding 3 is on a sentence the earlier fix pass wrote (the column vectors added for its finding 15). Findings 1, 2 and 4 are on author text the second reader passed. `wrong` new to every earlier read: 0.

## Gates

- `node tools/validate.mjs`: 0 errors.
- `node tools/run-number-scripts.mjs --only functions`: 6 of 6 passed.
- `node tools/grade-all.mjs --file <each of the eight files> --local-cdn <pkgs>`: 94 widgets checked, 0 failures.
- `docs/reports/functions-L4-concepts.py`: 572 checks, 4 failing, exit 1. The four failures are findings 1 to 4 and pass once the wording is fixed.
- No playthrough (content unchanged).

## Fix pass

1. fixed | Bought call: max(S − K, 0) − p = 0 gives S = K + p > K; a bought put gives S = K − p < K, so the line now names the call.
2. fixed | (x² + a) − x² = a at every x, so the signed gap is a and the segment length is the size of a; option `same`, `steep` why and the explain now say "same length" / "the size of $a$" and "up or down".
3. fixed differently | Column vector (p, q) means p across and q up (Edexcel Pure 1, 4.5); appended "The top number is the move right and the bottom number the move up; a negative number moves the other way." "Right" rather than "across" so the sign of −a reads as a left move.
4. fixed differently | 50(S − 104) is strictly increasing and joins −200 at S = 100, so P is one to one on S ≥ 100; sentence now "Restrict to $S \ge 100$ and the inverse exists, since $-200$ then comes only from $S = 100$." Rubric unchanged.

No keys, slips, tolerances or tests changed. Concepts script not edited (its checks match these fixes). Gates: validator 0 errors; concepts script 572 checks, 0 failing, exit 0; `run-number-scripts --only functions` 6 of 6; voice scan 35: 0, 0; playthrough `l14-sliding` and `homework-4` green desktop and `--mobile` (with `--local-cdn`, since this worktree lacks `vendor/compute-engine`). No code widgets, so no grade-all.

## Fix-pass read

Round 1, fixer range `03a40ae..2a02ec3`, course folder only. Read blind to the findings and fix pass above. Two files changed, six strings.

| # | File and path | Claim | Verdict | Basis |
|---|---|---|---|---|
| 1 | `homework-4.json`, longform "A call position built from transformations", `model` part (e), last sentence | Restricted to $S \ge 100$ the inverse of $P$ exists, since $-200$ then comes only from $S = 100$ | correct | Derivation: on $[100, \infty)$, $P(100) = 50(0 - 4) = -200$ and $P(S) = 50(S - 104)$ for $S > 100$, continuous and strictly increasing, so one-to-one onto $[-200, \infty)$. Venv Python: $P(100) = -200$, $P(104) = 0$, $P(114) = 500$, strictly increasing on a 0.01 grid from 100 to 150, and a single output for integer $S$ from 0 to 100. Agrees with the prompt and the last rubric line. |
| 2 | `l14-sliding.json`, vertical-gap choice, option `same` text | The vertical gap is the same size at every $x$, for every $a$ | correct | Derivation: $(f(x) + a) - f(x) = a$ at every $x$, so the gap has size $\lvert a \rvert$. The slider runs from −4 to 4, so the old wording "is $a$" failed for negative $a$; the new one holds for all nine values, including $a = 0$. Venv Python: both segments have equal length for each slider value. |
| 3 | same item, option `steep`, `why` | Measured straight up, both segments have the same length | correct | Canvas `derive`: `s0` runs from $(0, 0)$ to $(0, a)$ and `s2` from $(2, 4)$ to $(2, 4 + a)$, both of length $\lvert a \rvert$. |
| 4 | same item, `explain.text` | The segments always have the same length, the size of $a$; adding $a$ moves each point by $a$, up or down | correct | As row 2. The explain canvas sets $a = 3$, where both segments have length 3. |
| 5 | `l14-sliding.json`, generalise beat, `prose`, new last sentence | In a translation vector the top number is the move right and the bottom the move up; a negative number moves the other way | correct | Standard column-vector convention $\begin{pmatrix}x\\y\end{pmatrix}$ (GCSE and A-level transformation of graphs, translation by a vector). Checks against the two vectors in the same prose: $\begin{pmatrix}0\\a\end{pmatrix}$ is up $a$ for $f(x) + a$, and $\begin{pmatrix}-a\\0\end{pmatrix}$ is left $a$ for $f(x + a)$. 22 words, under the 35 gate. |
| 6 | `l14-sliding.json`, summary `ideas[2]` | A premium paid shifts a call's payoff down, so its break-even sits to the right of the strike | correct | Derivation: long call P&L is $\max(S - K, 0) - p$ with $p > 0$, zero only at $S = K + p > K$. The lesson's own item gives £103.50 for strike £100.00 and premium £3.50. Naming the call is needed: a bought put breaks even at $K - p$, to the left. |

No new hidden tests, mutants, keys or tolerances are in the diff.

Outside the diff: nothing found next to the changed strings. The other options, hints and feedback of the vertical-gap item, the generalise beat's options and the homework rubric all agree with the new wording.

**Verdict:** 6 rows. 0 `wrong`, 0 `imprecise`, 0 `misleading`, 0 `unverified`. No fixes proposed.
