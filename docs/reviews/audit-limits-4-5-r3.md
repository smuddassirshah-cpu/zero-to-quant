# Concept audit, round 3: limits levels 4 and 5

Auditor brief: `docs/briefs/concept-audit.md`, "Auditor brief (binding)". Blind: the ledger and the findings below were written and committed before any earlier review, audit, ledger, concepts script or author report on these levels was opened. Content at `704bd68`, unchanged by this audit.

Scope: `l13-peaks-and-troughs` to `l20-which-way-it-bends`, `review-4`, `review-5`, `homework-4`, `homework-5`, `problems-4`, `problems-5`, `fluency-l13-peaks-and-troughs` (the only fluency set on these lessons). The course is Stage 1 (topic 1.3), so the ledger is full.

- Ledger: `docs/reports/audit-limits-4-5-r3-ledger.md`, 2,399 rows: correct 2,386, imprecise 12, misleading 1, wrong 0, unverified 0.
- Script: `docs/reports/limits-L4-5-concepts-r3.py`, 725 checks, exit 0. The findings are all imprecise or misleading, so none is a failing check; the script prints one `FINDING` line with the measured evidence for each.

Sources: Stewart, *Calculus* (8e) 3.5, 3.9, 3.10, 4.1 to 4.5, 4.7, 6.1; Spivak, *Calculus* ch. 11 and 12; Rudin, *Principles of Mathematical Analysis* 5.8 to 5.13; Hull, *Options, Futures and Other Derivatives* ch. 4 (duration, convexity) and ch. 19 (Greeks); Tuckman and Serrat, *Fixed Income Securities* (DV01, duration, convexity, barbell against bullet); Luenberger, *Investment Science* (mean-variance, utility and optimal growth chapters); Kelly (1956); Ingersoll, Skelton and Weil (1978) on parallel shifts.

## Verdict

No `wrong` in either level. Ten findings, all minor: nine `imprecise`, one `misleading`. Every graded key, every numeric slip, every accept line and every printed figure recomputes. The findings are a dropped hypothesis in three feedback or model lines, two drag bands wider than one snap step, three unstated precisions, and two loose sentences.

| Severity | serious | minor |
|---|---|---|
| wrong | 0 | 0 |
| imprecise | 0 | 9 |
| misleading | 0 | 1 |

## Method

1. Every string of the 15 files read. Every key, numeric `wrong[]` value, accept line, table cell, canvas point and caption figure recomputed in the script from the mistake or formula the content names (725 checks). Expression keys, accept forms and wrong forms are compared numerically at test points; limits and derivatives are checked by finite differences; inverse-function slopes by a numeric inverse.
2. Empirical claims by Monte Carlo: the minimum-variance weight 9/13 for two uncorrelated stocks (400,000 draws, and again with correlation 0.5 for finding 3); Kelly growth per bet at f = 0.1, 0.2, 0.3, 0.4, 0.6 for the 0.6 even-money bet (4 million bets); G(0.1) = 0.0050 and G(0.2) = −0.00014 for the 0.55 bet (2 × 10¹⁰ bets by one binomial draw, enough to separate −0.00014 from 0); the spread of the bankroll after 1,000 bets (400,000 runs, finding 2).
3. The fluency set: all four families enumerated over every draw of their variables (1,064 + 1,064 + 280 + 1,680 instances that pass the `where` rules). In each the key is the true answer, the slips are distinct from the key and from one another, and the solution lines hold.
4. Canvas quotes: for every hint, feedback or `why` line that quotes a caption, label or position, the snap step and domain were read from the screen and the rendered text from `app/js/engine/canvas/plane.js` (`fmt` trims trailing zeros in tangent labels; caption `fixed()` keeps them) and `app/js/engine/widgets/drag-point.js` (an `{on, x}` target is graded on x alone; an `expr` target on the size of the expression).
5. Lesson pointers checked against the level maps of `limits`, `integrals` and `random-vars`.

No code widget is in scope, so there is no `test-N` sweep.

## Findings

Pattern: `N. file | JSON path | severity, tag | problem | evidence and basis | exact fix`.

1. `homework-4.json` | `items[8].model`, part (d), last sentence | imprecise, minor | "Over-betting is far more costly than under-betting" follows a sentence that says the growth curve is close to a symmetric cap. For equal errors the two costs are the same; the sentence is true only for equal ratios, or past twice Kelly, and says neither. | For p = 0.55, b = 1: G(0.05) = 0.003752 and G(0.15) = 0.003736, against G(0.1) = 0.005008. Staking nothing and staking twice Kelly both give about no growth. Half Kelly keeps 0.749 of the growth. Basis: second-order expansion of G about f*; Thorp (2006), "The Kelly criterion in blackjack, sports betting and the stock market"; script, "claims behind the findings". | Replace the sentence with: `Over-betting is the costlier mistake: half the Kelly stake keeps about three quarters of the growth, while twice the stake keeps none.`

2. `homework-4.json` | `items[8].model`, part (c), last sentence | imprecise, minor | "over 1,000 bets the bankroll grows by a factor of about $e^{5.0} \approx 150$" is the median run. The expected bankroll and a single run are far from it, and a learner will meet both. | Monte Carlo, 400,000 runs of 1,000 bets at f = 0.1: median factor 150, mean about 17,800 (theory 1.01^1000 = 20,959), middle 68% of runs from 6 to 3,700. Basis: log wealth is a sum with mean 5.008 and standard deviation 3.16, so exp of the mean is the median, not the mean (Luenberger, chapter on optimal portfolio growth; Kelly 1956). | Replace the sentence with: `About 0.5% log growth per bet: over 1,000 bets the typical (median) bankroll grows by a factor of about $e^{5.0} \approx 150$, though single runs vary widely.`

3. `l13-peaks-and-troughs.json` | `screens[9].feedback.byKey.inverse-vol` | imprecise, minor | "Minimum variance weights by inverse variance" is stated as a rule. It holds only for uncorrelated assets; the prose says these two are, but the feedback line drops it. | Minimum-variance weights are proportional to Σ⁻¹1 (Luenberger ch. 6). With the same two volatilities and correlation 0.5 the weight in A is (0.09 − 0.03)/(0.13 − 0.06) = 0.857, not 0.692; the Monte Carlo minimum is at 0.86. | Replace the line with: `You weighted by inverse volatility, 5 to 3.33. For uncorrelated stocks, minimum variance weights by inverse variance, so A gets more: $\tfrac{0.09}{0.13}$.`

4. `problems-4.json` | `items[2].parts[3].explain.text`, last sentence | misleading, minor | "because $V$ bends up the hedged book gains whichever way yields move" presents a zero-cost book that can only gain. That is true only when all three yields move by the same amount, which the sentence leaves out. | V(0) = 0 and V(u) > 0 for every u ≠ 0 (script, 20,000 values of u): an arbitrage inside the parallel-shift model, the textbook reason that model is not used for pricing (Ingersoll, Skelton and Weil 1978; Tuckman and Serrat on barbell against bullet). A twist loses: 2-year yield down 0.01, 8-year up 0.01 gives 51.01 + 46.16 − 100 = −2.83 thousand. | Replace the last sentence with: `The tangent predicts nothing, but $V$ bends up, so the book gains from any equal shift in all three yields; a twist in the curve, which this model leaves out, can still lose.` (33 words; the explanation stays at three sentences.)

5. `problems-4.json` | `items[0].parts[1].explain.text`, last sentence | imprecise, minor | "Wider quotes earn more a trade but scare off more trades than they gain" is true only past 2 pence. Below 2 a wider quote raises revenue, which is what part 4 then uses. | R′(s) = 900(2 − s)/(2 + s)³ > 0 for s < 2; R(1) = 100 < R(1.5) = 110.2. | Replace the sentence with: `Past 2 pence, a wider quote earns more a trade but scares off more trades than it gains.`

6. `problems-4.json` | `items[0].parts[0].feedback.byKey.product-of-derivatives` | imprecise, minor | "You multiplied the two derivatives" does not say which two. With the u and v the item itself names (900s and (2+s)²) that mistake gives 1800(2+s), not the stored form $-\tfrac{1800}{(2+s)^3}$. | The stored form is 900 × d/ds (2+s)⁻²: the slip of a learner who rewrote R as a product (script). A learner who multiplies or divides u′ and v′ gets the generic line. | Replace the line with: `You wrote $R$ as $900s \times (2+s)^{-2}$ and multiplied the two derivatives. A quotient needs $\dfrac{u'v - uv'}{v^2}$.`

7. `l17-somewhere-in-between.json` | `screens[0].widget.points[0].tol` and `screens[0].feedback.generic` | imprecise, minor | (a) The band 0.12 on cos(2πx/3) marks P correct at x = 0.7, 0.8, 2.2 and 2.3, where the tangent label reads 2.18 or 1.82; the correct line then says "The tangent runs parallel to the dashed line: the speed was £2 an hour". (b) The generic line tells the learner to make the label read 2.00; the label trims zeros and reads "slope 2". | cos(2π × 0.7/3) = 0.1045 ≤ 0.12; P snaps to 0.05, so 0.75 and 2.25 are exact positions and one snap step either side is a different slope. `plane.js` `fmt` gives `+(2).toFixed(2)` = 2. | Set `"tol": 0.06` (accepts 0.75 and 2.25 only). Replace the generic line with: `Not quite right. Move P until the tangent's label reads 2.`

8. `l17-somewhere-in-between.json` | `screens[2].widget.points[0].tol` | imprecise, minor | The target is graded on x alone, so the band 0.06 marks P correct at x = 1.1 and 1.2 as well as 1.15. Their labels read 0.63 and 1.32 against a line of slope 1, and the generic line says to get "as close to 1 as it gets". | |1.1 − 1.1547| = 0.0547 and |1.2 − 1.1547| = 0.0453, both inside 0.06; f′(1.1) = 0.63, f′(1.15) = 0.97, f′(1.2) = 1.32. | Set `"tol": 0.03` (accepts 1.15 only; the reveal position 1.1547 is unchanged). Round 2 set this band to 0.06 on purpose; see the overlap notes.

9. Three numeric questions with an irrational or recurring key and no stated precision, where the two-decimal answer falls outside the band | imprecise, minor | A learner who solves correctly and rounds to 2 decimal places is told "Not quite right" with the method hint. The field takes fractions, so an exact form passes. | `l17-somewhere-in-between.json` `screens[3]`: key 1.1547 ± 0.002 rejects 1.15, the value the screen before quotes. `l18-rates-in-step.json` `screens[6]`: key −0.4167 ± 0.003 rejects −0.42. `review-5.json` `items[4]`: key 0.1667 ± 0.002 rejects 0.17. Every other numeric item in scope either states its precision or accepts the two-decimal answer (script). | Questions become: `Solve $3c^2 - 3 = 1$ for $c$ between 0 and 2. Give 3 decimal places.` / `How fast is the top falling? Give $y'$ in metres per second, as a fraction or to 3 decimal places.` / `What is $(f^{-1})'(2)$? Give a fraction or 3 decimal places.`

10. `homework-5.json` | `items[8].explain.text`, last sentence | imprecise, minor | "The left half is the mirror image, rotated: troughs at $(-1, -0.5)$." An odd curve is not a mirror image of itself, and there is one trough. The item's own `even` slip is the mirror image. | h(−x) = −h(x): a half-turn about the origin. h′ = 0 only at ±1. | Replace the sentence with: `The left half is the right half turned half a turn about the origin, with a trough at $(-1, -0.5)$.`

## Watch list

- Numeric `wrong[]` slips: all 278, across 107 numeric widgets, recomputed from the mistake the `byKey` line names (the script fails if one is left out); none gives another value. Bands of slips and keys do not overlap where the script tests it (`distinct`).
- Keys, accept figures, printed figures: all recompute; every accept line lies inside its own tolerance (for example 0.368 in 0.3679 ± 0.0006, 1.1052 in 1.10517 ± 0.00006, 4.09 and 4.10 in 4.0953 ± 0.006).
- Canvas quotes: every hint, `why` and feedback line that quotes a caption, label or position was checked against the snap step, the domain and the rendered format. All render at a snapped position except the generic line of finding 7. Two drag bands are wider than a snap step (findings 7 and 8).
- Code widgets: none in scope.
- Lesson pointers: "from the last level" (l17), "the rules level" (l19, twice), "the lesson on sensitivity" (l18), "Integrals level 4" (l19; `integrals` l15 integrates to arctan and arcsin), "Random Variables level 5" (l20; `random-vars` l19 is Jensen's inequality), "the explore screen" and "the table" (l16), and every "from part N" in the two problem sets: all point where they say.
- Hypotheses: L'Hôpital is stated with the form and "provided the right-hand limit exists" each time; Rolle and the mean value theorem with continuity on [a, b] and differentiability inside; the inverse rule with f′ ≠ 0; the second derivative test with its silent case. The dropped hypotheses are findings 3 and 4.
- Conventions: annual compounding for the coupon bonds and modified duration D = −P′/P = T/(1 + y), said in l15; continuous compounding for the zero-coupon book and the annuity, said in each problem; 1 basis point = 0.0001, said where first used; even-money and b-to-1 odds said in each Kelly item.

## Checked and left alone

- `l14` `screens[9]`, "long-run growth rate per bet": the almost-sure growth rate. Monte Carlo agrees at five stakes, and f = 0.4 does shrink (−0.0025 a bet).
- `homework-4` `items[8]` (d), G(0.2) ≈ −0.00014: separated from 0 by a 2 × 10¹⁰-bet draw (−0.00016 < estimate < −0.00012).
- `l15` `screens[4]`, "about 9 times as big": the ratio is 8.6; "grows like the square" is the leading term. Left.
- `l16` statement of the rule: it omits "g′ ≠ 0 near a", which "provided the limit on the right exists" already forces. Left.
- `l17` `screens[4]` and summary: Rolle's theorem is stated in one sentence and its hypotheses in the next ("It needs ..."); screen 5 then says "Both hypotheses matter". Left.
- `l18` `screens[4]`, "would read 21% a day later": the exact value is 20.98%. Left.
- `l20` `screens[0]` and `quiz[2]`, a curve that bends up "gains against the tangent hedge": a statement about one curve and its tangent at one time, exact as stated. The zero-cost book of finding 4 is the case that needs the caveat.
- `l20` `screens[5]` and `screens[8]`: no inflection point at an asymptote, and one at a vertical tangent where f″ is undefined. Both follow the definition on screen 2 (a point of the graph where the bend changes; Stewart 4.3).
- `problems-4` barbell part 3, "any shift, up or down, raises the book's value": true for all u, not only near 0 (script).
- `l19` `quiz[2]`, "a −1 on a function's name marks its inverse": said only of −1. Left.

## Validator and number scripts

- `node tools/validate.mjs`: 0 errors, 6,441 warnings (repository-wide).
- `node tools/run-number-scripts.mjs --only limits`: 9 of 507 scripts ran, 9 passed, 0 new failures.
- `docs/reports/limits-L4-5-concepts-r3.py`: 725 checks, exit 0.
- `grade-all.mjs --file`: not run, as no file in scope has a code widget. No playthrough (content unchanged).

## Overlap with earlier reads

Opened after the blind commit `924350a`: `docs/reviews/audit-limits-4-5.md` (round 1, 15 findings, 4 wrong) and `audit-limits-4-5-r2.md` (round 2, 8 findings, 3 wrong), each with its fix pass; `docs/reviews/review-1.3.md` and `review-problems-1.3-c.md` (4 conceptual findings on `homework-4`, `problems-4` and `problems-5`, as round 1 lists them); the author reports `docs/reports/limits-5.md` and `problems-limits.md`. The two earlier ledgers and concepts scripts were not needed for the table.

All 27 earlier findings were fixed before this round. Each fixed line was read blind in this round's ledger and is `correct` there: the 15 of round 1 (among them the hint "within 0.006", the slip 14, the "bottom of the dip", "a definite speed at every moment", line `a` of the Rolle proof, "rises through $a$", "any positive power") and the 8 of round 2 (the label 0.97 at 1.15, "Drag P to 0.5", the whole fraction inverted, "the lesson on sensitivity", "about delta times the move", "stake nothing").

| | Count |
|---|---|
| Found by this audit only | 9 (findings 1 to 7, 9 and 10: 8 imprecise, 1 misleading) |
| Found by the earlier reads only | 26 (round 1: 15; round 2: 7; reviews before them: 4; all fixed) |
| Found by both | 1 (finding 8, with round 2's finding 1) |

Notes on the two places where this round meets an earlier judgement:

- Finding 8 and round 2's finding 1 are the same band on the same screen. Round 2 cut it from 0.1 to 0.06 and its fixer kept the two neighbours on purpose ("only 1.10, 1.15, 1.20 pass"). This round asks for 0.03, because P snaps to 1.15 exactly and the neighbours read 0.63 and 1.32. If the fixer keeps 0.06, nothing else changes.
- Finding 2: round 1 noted the same sentence and judged it correct as worded, because the clause before it says "log growth". This round keeps it as `imprecise`, minor: the clause a learner will quote is "the bankroll grows by a factor of about 150", and the mean is over a hundred times that.

New `wrong` that no earlier read found: 0. Rounds 1, 2 and 3 gave 4, 3 and 0 on these two levels. That is inside the convergence rule (at most one per three levels), so levels 4 and 5 can close once the fix pass and the fix-pass read are done.

## Inbox

Three bullets at the end of `docs/BACKLOG-INBOX.md`, tagged `(audit limits-4-5 r3)`: a drag band wider than one snap step of the dragged point; a numeric key with four or more decimals, no precision asked and its two-decimal rounding outside the band; a hint or feedback line that quotes a tangent label with trailing zeros, which `fmt` never renders.

## Fix pass

Opus fixer, branch `fix14-limits-4-5-r3` from `fc4b832`. Each basis is my own recomputation (scratch `limits-4-5-fix/check.py` and `bands.py`, venv Python), not the auditor's text.

1. Fixed differently. $G(f) = 0.55\ln(1+f) + 0.45\ln(1-f)$ gives $G(0.05) = 0.003753$, $G(0.15) = 0.003736$, $G(0.1) = 0.005008$, $G(0.2) = -0.000138$: equal errors cost about the same, equal factors do not ($G(0.05)/G(0.1) = 0.749$). Sentence now reads "Mistakes by the same factor are not equal: half the Kelly stake keeps about three quarters of the growth, while twice the stake keeps none."
2. Fixed. Wins $W \sim$ Bin(1000, 0.55) have median 550, so the median log wealth is $550\ln 1.1 + 450\ln 0.9 = 5.008$ and the median factor 149.7; the mean factor is $1.01^{1000} = 20{,}959$; log sd 3.16 gives a middle 68% of about 6 to 3,500. Sentence now says "typical (median)" and that single runs vary widely.
3. Fixed. Minimum-variance weight $w^* = (\sigma_B^2 - c)/(\sigma_A^2 + \sigma_B^2 - 2c)$ with covariance $c$: 9/13 = 0.692 at $c = 0$, 0.857 at correlation 0.5. Line now opens "For uncorrelated stocks".
4. Fixed differently (shorter). $V(u) = 50e^{-2u} + 50e^{-8u} - 100e^{-5u} > 0$ for every $u \ne 0$ on a grid of 200,000 points in $[-0.5, 0.5]$; the twist $50e^{0.02} + 50e^{-0.08} - 100 = -2.834$ thousand loses. Last sentence: "The tangent predicts nothing, but $V$ bends up, so the book gains from any equal shift in all three yields; a twist, which this model leaves out, can still lose." Three sentences kept.
5. Fixed. $R'(s) = 900(2-s)/(2+s)^3 > 0$ below 2; $R(1) = 100$, $R(1.5) = 110.2$, $R(2) = 112.5$, $R(3) = 108$. Sentence now starts "Past 2 pence".
6. Fixed. $900 \cdot \tfrac{d}{ds}(2+s)^{-2} = -1800/(2+s)^3$ matches the stored slip at $s = 0.3$ and 1.7; $u'v'$ with the item's $u, v$ is $1800(2+s)$. Line now names the rewrite $900s \times (2+s)^{-2}$.
7. Fixed. Source: `plane.js` `movePoint` snaps every pointer and arrow-key move to `snapX` 0.05 (`round(x/0.05)*0.05`, then `K.round` to 6 places); `drag-point.js` grades an `expr` target by $|\cos(2\pi x/3)| \le$ `tol`. Over all 61 snapped positions on $[0, 3]$, `tol` 0.12 accepts 0.70, 0.75, 0.80, 2.20, 2.25, 2.30 (labels 2.18, 2, 1.82, 1.82, 2, 2.18); `tol` 0.06 accepts 0.75 and 2.25 only (next value 0.1045). Tolerance changed 0.12 to 0.06 because the band was shown wrong. `fmt` gives "slope 2" (`+(2).toFixed(2)`, integer branch), so the generic line now asks for a label that "reads 2".
8. Fixed (tightened). Round 2's fix pass gives no reason for keeping the neighbours beyond its auditor's suggested band; it ruled out a finer snap for phones, which a tighter band does not touch. Over the 41 snapped positions on the domain $[0, 2]$, `tol` 0.06 accepts 1.10, 1.15, 1.20 (labels 0.63, 0.97, 1.32); `tol` 0.03 accepts 1.15 only ($|1.15 - 1.1547| = 0.0047$, neighbours 0.0453 and 0.0547), the one position the correct line ("Near $x = 1.15$ ... almost parallel") and the generic line ("as close to 1 as it gets") describe. The `flat` region 0.8 to 1.0 and the reveal at 1.1547 are unaffected. Tolerance changed 0.06 to 0.03. Side finding, engine only: arrow keys step 0.25 here and cannot reach 1.10, 1.15 or 1.20 from the start, so keyboard learners could not pass at 0.06 either; inbox bullet `(fix limits-4-5 r3)`.
9. Fixed. $2/\sqrt3 = 1.15470$, $-5/12 = -0.41667$, $1/6 = 0.16667$: each 3-decimal rounding lies inside its band (0.002, 0.003, 0.002) and each 2-decimal one outside. The numeric field takes a/b fractions (`numeric.js` help text), not surds, so l17 asks for 3 decimal places only, l18 and review-5 for a fraction or 3 decimal places. Keys, bands and slips unchanged; the slips' 3-decimal roundings (1.333, 0.577, 0.417, 0.012) stay inside their own bands.
10. Fixed. $h(x) = x/(1+x^2)$ satisfies $h(-x) = -h(x)$ (a half-turn about the origin) and $h' = 0$ only at $\pm1$, so one trough. Sentence: "The left half is the right half rotated half a turn about the origin, with a trough at $(-1, -0.5)$."

Concepts script unchanged: exit 0 (7 FINDING lines still print their evidence; the precision scan now lists none). Gates: validator 0 errors, 6,441 warnings (as before); voice scan 35 on the seven files 0 and 0; number scripts limits 9 of 9 passed; playthrough green desktop and `--mobile` for l13, l17, l18, homework-4, homework-5, review-5 and `--problems limits/problems-4`. No code widget changed, so no `grade-all`. Keys and slips unchanged; two tolerances changed (l17 `screens[0]` 0.12 to 0.06, `screens[2]` 0.06 to 0.03); no tests added.

## Fix-pass read

Reader: Fable, blind to the findings above. Range `fc4b832..ca5ff0f`, `app/content/courses/limits/` only. Numbers recomputed with the venv Python and node. `grade-all.mjs --file` gives 0 failures on all seven files. Playthrough of l17 is green with and without `--mobile`, and `--problems limits/problems-4` is green.

| # | File, path | Claim | Verdict | Basis |
|---|---|---|---|---|
| 1 | homework-4 `h-long-kelly` model (c) | Over 1,000 bets the typical (median) bankroll grows by about $e^{5.0} \approx 150$, though single runs vary widely | correct | $G(0.1) = 0.0050084$, so $e^{1000G} = 149.7$. The median of the log bankroll is $1000G$ (median wins 550). Its standard deviation is $\sqrt{1000 \times 0.55 \times 0.45} \times \ln(1.1/0.9) = 3.16$, a factor of about 24 either way. |
| 2 | homework-4 `h-long-kelly` model (d) | Half the Kelly stake keeps about three quarters of the growth, twice the stake keeps none | correct | $G(0.05)/G(0.1) = 0.7493$. $G(0.2) = -0.000138$, which is $-2.8\%$ of $G(0.1)$. |
| 3 | homework-5 sketch explain | The left half is the right half rotated half a turn about the origin, with a trough at $(-1, -0.5)$ | correct | $h(x) = x/(1+x^2)$ is odd, so $h(-x) = -h(x)$ is a half turn about the origin. $h(-1) = -0.5$. The unchanged bend claim also holds: $h'' = 2x(x^2-3)/(1+x^2)^3$ is $-0.5$ at 1 and $+0.032$ at 2. |
| 4 | l13 byKey `inverse-vol` | For uncorrelated stocks, minimum variance weights by inverse variance | correct | $V = 0.04w^2 + 0.09(1-w)^2$ has no cross term, and $w = 0.09/0.13 = 0.6923$. Inverse volatility gives 0.6. The qualifier is needed: with correlation the weights change. |
| 5 | l17 item 1 drag `tol` 0.12 to 0.06 | Only a tangent reading 2 is accepted | correct | Expression target $\cos(2\pi x/3) = 0$. `snapX` 0.05 (`plane.js` `movePoint`, `snapTo`) puts P on multiples of 0.05. At 0.75 and 2.25 the value is 0. At 0.70, 0.80, 2.20, 2.30 it is $\pm 0.1045$, slope label 2.18 or 1.83: accepted at 0.12, refused at 0.06. `drag-point.js` `near` compares $|\text{expr} - \text{value}| \le$ tol. Pointer: `move` snaps a continuous x, so both targets are reachable; one snap cell is about 8 viewBox units of 540, near 5 px on a 320 px phone. |
| 6 | l17 item 1 hint `point` | Its label should read 2 | correct | `K.fmt` drops trailing zeros (`fmtNum` uses `+v.toFixed(dp)`), so the label is "slope 2", never "2.00". |
| 7 | l17 item 2 drag `tol` 0.06 to 0.03 | Only $x = 1.15$ is accepted | correct | `on` target, so `near` checks $|x - 1.1547| \le$ tol. Snapped positions: 1.10 (0.0547, slope 0.63), 1.15 (0.0047, slope 0.9675, label 0.97), 1.20 (0.0453, slope 1.32). At 0.06 all three passed; at 0.03 only 1.15. The hint's "reads 0.97 at $x = 1.15$" matches. The `flat` region 0.8 to 1.0 does not overlap. Pointer reachable: one cell is about 9 viewBox units. |
| 8 | l17 numeric question | Give 3 decimal places | correct | Answer 1.1547, tol 0.002. 1.155 is 0.0003 away and passes; 1.15 is 0.0047 away and fails. The instruction now matches the tolerance. |
| 9 | l18 ladder question | As a fraction or to 3 decimal places | correct | $y' = -5 \times 1/12 = -0.41667$, tol 0.003. $-0.417$ passes (0.0003); $-0.42$ fails (0.0033). `numeric.js` accepts fractions, so $-5/12$ passes. |
| 10 | review-5 `r-inv-quintic` question | Give a fraction or 3 decimal places | correct | $f'(1) = 6$, answer $1/6 = 0.16667$, tol 0.002. 0.167 passes; 0.17 fails (0.0033). |
| 11 | problems-4 `p-spread-quote` byKey `product-of-derivatives` | You wrote $R$ as $900s \times (2+s)^{-2}$ and multiplied the two derivatives | correct | $900 \times (-2)(2+s)^{-3} = -1800/(2+s)^3$, the keyed wrong answer. |
| 12 | problems-4 `p-spread-quote` part 2 explain | Past 2 pence, a wider quote earns more a trade but scares off more trades than it gains | correct | $R' < 0$ for $s > 2$ since the sign is that of $2 - s$. The new "Past 2 pence" is needed: below 2 the wider quote gains. The tail compares trades with pence loosely; an optional rewording is below. |
| 13 | problems-4 bond book, last explain | The book gains from any equal shift in all three yields; a twist, which this model leaves out, can still lose | correct | $V(u) = 50e^{-2u} + 50e^{-8u} - 100e^{-5u} > 0$ for every $u \ne 0$, since the mean of $e^{-2u}$ and $e^{-8u}$ exceeds $e^{-5u}$ (convexity); the minimum over $u = \pm 0.001$ to $\pm 0.5$ is 0.00045. $V(0.01) = 42.81$, $V(-0.01) = 47.31$. A twist example: 2-year down 1 point, 8-year up 1 point, 5-year flat gives $-2.83$ thousand. |

Verdict: 0 `wrong`, 0 `imprecise`, 0 `misleading` in 13 rows.

Optional polish, row 12 (not required): `"Past 2 pence, a wider quote earns more a trade, but the trades it scares off cost more than that."`

Outside the diff:

- l17 drag items, keyboard. `plane.js` `drag.key` steps by `pt.snap` or half a tick (0.25 here) and ignores `snapX`. In item 2, P starts at 0.3 and the arrow keys reach only 0.05, 0.30, 0.55, 0.80, 1.05, 1.30 and the 0.25 lattice from either end, never 1.15. This was also so at tol 0.06. In item 1 the keys reached 0.70 directly before the change; 0.75 is now reached only after bouncing off an end (left once to 0, then right three times). Engine item: let `drag.key` step by `snapX` when it is set. Pointer play is unaffected.
- l17 item 2 numeric `accept` says "Any form equal to it" while the question now asks for 3 decimal places. Not checked whether the field parses `2/sqrt(3)`.
