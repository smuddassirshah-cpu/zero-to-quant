# Concept audit: regression L1 to L3, round 4 (blind)

Blind commit: 9e29f82 (branch `audit-s15-regression-r4`). No earlier review, audit, ledger, author report or inbox entry for this course was opened before the ledger, the script and the findings below were written and committed.

## Files read

All 22 content files of levels 1 to 3, every string and key: `l1-best-line`, `l2-slope-formula`, `fluency-l2-slope-formula`, `l3-how-much-explained`, `l4-reading-residuals`, `review-1`, `homework-1`, `problems-1`, `l5-how-sure`, `l6-is-slope-zero`, `l7-summary-table`, `l8-alpha-and-beta`, `review-2`, `homework-2`, `problems-2`, `l9-several-predictors`, `l10-collinearity`, `l11-assumptions-fail`, `l12-matching-statsmodels`, `review-3`, `homework-3`, `problems-3`. Stage 1 (topic 1.6), so the full ledger applies.

## Sources

- Wooldridge, *Introductory Econometrics*: 2.2 to 2.6 (simple regression, residual algebra, variance of the slope, through the origin), 3.2 to 3.4 (partialling out, omitted variable bias, VIF), 4.2 to 4.5 ($t$, intervals, $F$), 6.3 (adjusted $R^2$), 7.2 (dummy trap), ch. 8 (White errors), ch. 12 (Durbin-Watson, Newey-West), Appendix E.
- Casella and Berger, *Statistical Inference*, 11.3 (simple linear regression, $t_{n-2}$).
- Freedman, Pisani and Purves, *Statistics*, ch. 10 and 12 (the two regression lines).
- Weisberg, *Applied Linear Regression*, ch. 9 (residual plots, leverage).
- Belsley, Kuh and Welsch, *Regression Diagnostics*, ch. 3 (condition number); Greene, *Econometric Analysis*, 4.7.
- Bodie, Kane and Marcus, *Investments*, ch. 8; Campbell, Lo and MacKinlay, *The Econometrics of Financial Markets*, 5.3 (market model, alpha).
- Hull, *Options, Futures and Other Derivatives*, 3.4 (minimum variance hedge ratio).
- White (1980), Newey and West (1987), Hansen and Hodrick (1980) for robust errors and overlapping returns.
- Koenker, *Quantile Regression*, ch. 1 (least absolute deviations).
- statsmodels 0.15 `RegressionResults` and `summary()`, SciPy 1.18 `stats.t`, `stats.f`, refitted on the lessons' own data.

## Ledger and script

- Ledger: `docs/reports/audit-regression-1-3-r4-ledger.md`, 3,891 rows: correct 3,885, wrong 3, imprecise 3, misleading 0, unverified 0. (Finding 3 holds two rows, the accept line and its step hint.)
- Script: `docs/reports/regression-L1-3-concepts-r4.py`, 807 checks, 6 failing, exit 1. Every check reads the JSON at its path.
  - Part A: 460 printed equations inside `$...$` and 12 interval ends, each right-hand side tested at its printed precision against the left-hand side.
  - Part B: figures refitted from the item's own data (canvas points, test data, printed tables), including both statsmodels summaries of l7 and the l12 summary, line by line.
  - Part C: Monte Carlo on fixed seeds, the lesson's seed and fresh ones: the funnel of l11 (4,000 fits a seed, three seeds), overlapping returns with naive and HAC tests (l11, problems-3), unbiased $s^2$, the $t$ test under $t_3$ errors at $n = 2{,}000$, collinear estimates.
  - Part D: 13 code widgets. Model solution, starter, the 21 embedded mutants and 24 audit mutants through each widget's own tests.
  - The 6 failures are findings 1 (two interval ends), 2, 3, 4 and 5.

## Verdict

| severity | serious | minor | total |
|---|---|---|---|
| wrong | 0 | 3 | 3 |
| imprecise | 0 | 2 | 2 |
| misleading | 0 | 0 | 0 |

No definition, theorem, method, convention or graded key is wrong. All three `wrong` findings are printed arithmetic that is false at its printed precision by the item's own printed inputs. Each printed result is the right figure for the data; the inputs beside it were rounded. All graded keys, slip values and tolerances are right.

## What was checked

- Every graded key, slip value and accept line was recomputed from the printed inputs, and each slip from the mistake its feedback line names.
- Derivations line by line: the flat line, the normal equations, $\mathrm{SST} = \mathrm{SSR} + \mathrm{SSE}$, residual facts, $\operatorname{Var}(\hat\beta)$ and $\operatorname{Var}(\hat\alpha)$, $t_{n-2}$, $F = t^2$ (twice), the raw-return intercept, omitted-variable bias, the VIF, the sandwich, the completing-the-square proof in homework 1.
- Conventions: residual as actual minus fitted; $n - 1$ for covariance with the divisor cancelling in the slope; $n - 2$ and $n - k - 1$ for $s^2$; two-sided tests; SSR and SSE naming against statsmodels' `ess` and `ssr`; monthly alpha times 12, volatility times $\sqrt{12}$; excess returns for alpha; HC1 scaling $n/(n - k - 1)$; statsmodels' `Cond. No.` scale.
- Hypotheses a learner might drop: intercept needed for $\sum e_i = 0$; spread in $x$ for a slope; independent columns for an exact fit; exogeneity for unbiasedness under a funnel or autocorrelation; a persistent predictor for the too-small SE under autocorrelation; the overlap factor needing both series to overlap.
- Empirical claims by simulation: coverage 80% and 94% under the funnel, naive $t$ spread 3.63 and rejection 60% and 12% for overlapping returns, HAC rejecting a true zero about one time in ten, power of about a quarter in l6 (exact, noncentral $t$: 0.247).
- Course pointers: least-squares l7, l10, l11 and l12, random-vars l11, elimination l11 and testing l6 exist under the names and courses cited, and l12's data and figures match.
- Code: which hidden test each named mistake first fails, and that each `byKey.test-N` line is reached by the mistake it names. All hold. A one-sided `reject` in homework 2 item 9 first fails test 2, whose line says the test must reject: adequate.

## Fix-pass read (round 3 fix)

Range `a957be9..506ffae`, course folder, content strings: 18 changed lines in 4 files.

| site | claim | verdict | basis |
|---|---|---|---|
| l10 `quiz[1].explain.text` | Each size measure is a function of the other; they correlate at about 0.94: VIFs near 9 | correct | $\mathrm{VIF} = 9$ gives $r = \sqrt{1 - 1/9} = 0.943$; log is a monotone function of cap |
| l5 `screens[7].feedback.byKey.sd` | $\sqrt{\mathrm{SSE}/n} = 0.5$, neither $s$ nor the slope's error | correct | $\sqrt{1/4} = 0.5$; $s = 0.707$, SE $= 0.316$ |
| l8 `screens[1]` options `double`, `none` why; `hints[2]` | the sum moves from 850 to about 876; a rise of about 3% | correct | $850 + 36 \times 0.85^2 = 876.01$; $26/850 = 3.1$% |
| l8 `screens[1]` option `ten` why; `explain.text` | the corner moves by only about 26; a shift of 0.85 adds only 26 | correct | $36 \times 0.7225 = 26.01$ |
| l8 `screens[4].prose`, `hints[0]` | $S_{xx} = 708.81$ | correct | the 36 plotted points give 708.8106 |
| l8 `screens[4]` accept, `hints[1]`, `hints[2]`, `byKey.flip`, `explain.text` | $1.44 \times 708.81 = 1020.7$; $1020.7/1870.7 = 55$%; $850/1870.7$ | correct | 1020.686; 0.5456; 0.4544 |
| l8 `screens[6].widget.options[0].text` | the 95% interval runs from about $-1.45$ to $1.95$% a month | correct | the 36 points give $-1.454$ to $1.954$; hedged "about". Its unhedged twin in `explain.text`, not fix-pass text, is finding 1 |
| l9 `quiz[3]` option `nothing`, option `complete` why, `explain.text` | with independent columns in $\mathbf{X}$, 5 coefficients fit any 5 returns exactly | correct | a square $\mathbf{X}$ with independent columns is invertible, so $\mathbf{X}\boldsymbol\beta = \mathbf{y}$ has a solution for every $\mathbf{y}$ |

No `wrong` in the fix-pass text.

## Findings

1. `l8-alpha-and-beta.json` | `screens[6].explain.text` | wrong, minor | The sentence prints $0.25 \pm 2.03 \times 0.84$ and says it runs from $-1.45$ to $1.95$. | $2.03 \times 0.84 = 1.7052$, so the printed inputs give $-1.4552$ to $1.9552$: $-1.46$ and $1.96$ at two places. The ends $-1.45$ and $1.95$ are right for the 36 points ($-1.4544$ to $1.9544$), but only with the unrounded error 0.8387 and cut-off 2.032 (statsmodels on the plotted points; homework 2 item 5 tests `0.838668`). | Replace the second sentence, keeping the first and third: "With the unrounded error, 0.8387, the 95% interval is $0.25 \pm 2.032 \times 0.8387$, from $-1.45$ to $1.95$% a month." Basis: $2.032 \times 0.8387 = 1.7042$, so $-1.4542$ and $1.9542$. The option text and the hint, both hedged "about", can stay.

2. `l12-matching-statsmodels.json` | `screens[3].hints[2].text` | wrong, minor | The hint prints $\sqrt{4.2889 \times 0.03435} = \sqrt{0.14733}$. | $4.2889 \times 0.03435 = 0.1473237$, which is 0.14732 at five places. 0.14733 is $4.2889 \times 0.034351$, the unrounded entry used in the explain line. The final 0.3838 is right either way. | "$\sqrt{4.2889 \times 0.03435} = \sqrt{0.14732} = 0.3838$." Basis: $\sqrt{0.14732} = 0.38382$.

3. `l12-matching-statsmodels.json` | `screens[6].widget.accept` and `screens[6].hints[2].text` | wrong, minor | The accept line prints "23.38: $t^2 = 4.836^2$" and the step hint "$F = 4.836^2$". | $4.836^2 = 23.3869$, which is 23.39 at two places. The summary does print 23.38, because the unrounded $t$ is 4.8357 and $F = 23.3844$ (statsmodels on the lesson's 15 months, market only). The key 23.38 with tolerance 0.03 accepts both, so no learner is marked wrong. | Accept: "23.38: $t^2 = 4.8357^2$, with $t$ unrounded. Squaring 4.836 gives 23.39, also accepted." Hint: "$F = 4.8357^2$, using the unrounded $t$." Basis: $4.8357^2 = 23.3840$. The feedback and explain lines ($F = t^2 = 23.38$) are then true as they stand.

4. `l9-several-predictors.json` | `screens[3].explain.text` | imprecise, minor | "The off-diagonal 34 measures how the two predictors move together. When it is large against the diagonal, the next lesson's trouble starts." The raw sum of products is not a measure of co-movement unless the means are 0. | Here $\sum x_1x_2 = 34$ is positive, yet trades and volatility move oppositely: centred, the cross term is $34 - 6 \times 3.5 \times 2 = -8$ and $r = -8/\sqrt{17.5 \times 4} = -0.956$. Lesson 2 of this course teaches the same point (its quiz slip `raw` is $\sum xy/\sum x^2$ "without centring"), and collinearity is defined through centred $R_j^2$ (Wooldridge 3.4). | "You found $\sum x_1 = 21$, $\sum x_2 = 12$, $\sum x_1^2 = 91$, $\sum x_1x_2 = 34$ and $\sum x_2^2 = 28$. Measured from the means, the cross term is $34 - 6 \times 3.5 \times 2 = -8$: busy days were calm days. When that centred term is large against the centred squares, the next lesson's trouble starts." Basis: $n\bar x_1\bar x_2 = 42$; centred squares 17.5 and 4.

5. `review-1.json` | `items[6].widget.options[0].text` | imprecise, minor | The keyed option says "costs rise faster than a straight line allows at both ends". | The residuals are $+1.23$ at the smallest size and $+1.07$ at the largest, so costs sit above the line at both ends. A curve that leaves this U is convex: it rises more slowly than the line at the small end and faster only at the large end. The explain line ("Both ends are above 0 and the middle below: a U") is right. | "The model is missing a curve: costs sit above the straight line at both ends and below it in the middle". Basis: signs of the nine plotted residuals.

## Overlap with earlier reads

Read after the blind commit 696ef82: `audit-regression-1-3.md` (round 1, 16 findings), `audit-regression-1-3-r2.md` (13), `audit-regression-1-3-r3.md` (6), and the reviews that touch this course (`review-1.6.md`, `review-problems-1.6-a.md`, `review-problems-1.6-b.md`, `review-holes-1.6-2.1.md`; 13 conceptual findings by the audit log's count).

| found by | count | which |
|---|---|---|
| this round only | 4 | findings 2, 3, 4, 5 |
| both | 1 | finding 1 |
| earlier reads only | 48 | 16 + 13 + 6 from the three audits and 13 from the reviews; all recorded as fixed, and none resurfaced in this read |

- Finding 1 is the one string an earlier read had seen. Round 2 lists it under "What was checked": the l8 s6 line "works out to $-1.4552$ and 1.9552 as printed, and $-1.4544$, 1.9544 from the data: on the rounding edge, not raised". Round 3's finding 3 was the option text of the same screen ("about $-1.4$ to $1.9$"), and its fix moved the option to the explanation's $-1.45$ and $1.95$ without touching the explanation's arithmetic. Under the session 14 rulings a figure false at its printed precision by its own printed inputs is `wrong`, and a `wrong` an earlier round passed under a different reading counts as new.
- Findings 2 and 3 (l12 screens 3 and 6) and findings 4 and 5 are named by no earlier read at these sites.
- New `wrong` this round, strict count: 3 (findings 1, 2, 3), all minor, all printed precision. The fix-pass read adds none. By the convergence rule (at most one new `wrong` per three levels) the course does not close on this round.

## Inbox

One bullet appended blind to `docs/BACKLOG-INBOX.md` under "Raised later (audit regression r4)": the three printed forms the validator's `[shown-arithmetic]` rule misses, which carried all three `wrong` findings.

## Gates

At 9e29f82 plus this audit's three files; no content edited.

| gate | result |
|---|---|
| `node tools/validate.mjs` | 0 errors, 6,491 warnings |
| `run-number-scripts.mjs --only regression` | 4 of 514 scripts, 4 passed, 0 new failures |
| `regression-L1-3-concepts-r4.py` | exit 1: 807 checks, 6 failing (findings 1 twice, 2, 3, 4, 5) |
| `regression-L1-3-concepts.py` (round 1) | exit 0: 943 checks |
| `regression-L1-3-concepts-r2.py` | exit 0: 499 checks |
| `regression-L1-3-concepts-r3.py` | exit 0: 789 checks |
| `grade-all.mjs --code --file` on l4, l6, l7, l8, l9, l10, l11, l12, homework-1, homework-2, homework-3 | exit 0 and 0 failures for each of the 11 files |

Playthrough not run: no content file changed. Commit attribution uses the session's own lines (Claude Fable 5.2), as CLAUDE.md asks.

## Fix pass

Opus fixer, branch `fix-s15-regression-r4` from d3b5b15. Each basis below was recomputed independently from the item's printed inputs and its own data (statsmodels 0.15, SciPy 1.18).

1. fixed | l8 `screens[6].explain.text` | true as stated: $2.03 \times 0.84 = 1.7052$ gives $-1.4552$ and $1.9552$, which are $-1.46$ and $1.96$. The 36 points give $\hat\alpha = 0.25002$, SE 0.83867, cut-off 2.03224, ends $-1.4544$ and $1.9544$. New sentence: "With the error to four places, 0.8387, the 95% interval is $0.25 \pm 2.032 \times 0.8387$, from $-1.45$ to $1.95$% a month." Basis: $2.032 \times 0.8387 = 1.70424$, ends $-1.4542$, $1.9542$. "To four places" in place of "unrounded", since 0.8387 is itself rounded. Same screen rechecked: $t = 0.2976$ (0.30), $p = 0.768$ (0.77), $\pm 12$ months gives $-17.4$% and $23.4$% ("$-17$% to $+23$%"); the hedged option and step hint stand.
2. fixed | l12 `screens[3].hints[2].text` | true as stated: $4.2889 \times 0.03435 = 0.1473237$, so 0.14732; $\sqrt{0.14732} = 0.38382$. Same screen rechecked: accept 0.38383, explain $\sqrt{4.2889 \times 0.034351} = 0.38383$, other diagonals $\sqrt{4.2889 \times 0.08561} = 0.60595$ and $\sqrt{4.2889 \times 0.00781} = 0.18302$, slips 0.1473, 0.3433 ($s^2 = 51.467/15 = 3.4311$), 0.1853.
3. fixed | l12 `screens[6].widget.accept`, `hints[2].text` | true as stated: $4.836^2 = 23.3869$ (23.39). Refit of the 15 months, market only: $t = 4.83574$, $F = 23.38439 = t^2$, $p = 0.000325$. Accept: "23.38: $t^2 = 4.8357^2$, with $t$ to four places. Squaring 4.836 gives 23.39, also accepted." Hint: "$F = 4.8357^2$, using $t$ to four places." Basis: $4.8357^2 = 23.3840$; 23.387 lies inside the key's tolerance $23.38 \pm 0.03$. Feedback and explain ($F = t^2 = 23.38$, $p = 0.000325$) unchanged and true.
4. fixed | l9 `screens[3].explain.text` | true as stated: $\sum x_1x_2 = 34$, but centred it is $34 - 42 = -8$; centred squares 17.5 and 4; $r = -8/\sqrt{70} = -0.956$ (Wooldridge 3.4: collinearity is measured on centred $R_j^2$). Auditor's text, plus the centred squares named so the comparison can be made: "Measured from the means, the cross term is $34 - 6 \times 3.5 \times 2 = -8$: busy days were calm days. When that centred term is large against the centred squares, 17.5 and 4, the next lesson's trouble starts." Trades rise 1 to 6 while volatility falls 3 to 1, so "busy days were calm days" holds.
5. fixed differently | review-1 `items[6].widget.options[0].text` | true as stated: residuals $+1.23$ at size 1 and $+1.07$ at size 9, negative at sizes 3 to 7, so costs are above the line at both ends; a convex curve rises more slowly than the line at the small end. Auditor's wording (103 characters) raised the validator's `[key-length]` giveaway warning, so shortened to "The model is missing a curve: costs sit above the line at both ends, below it in between" (88 characters, under 1.5 times the longest distractor, 62).

Keys or slips changed: none. Tests added: none (no code finding).

Gates at the fix commit:

| gate | result |
|---|---|
| `regression-L1-3-concepts.py`, `-r2.py`, `-r3.py`, `-r4.py` | exit 0, 0, 0, 0 (r4: 808 checks, 0 failed) |
| `run-number-scripts.mjs --only regression` | 4 of 514, 4 passed, 0 new failures |
| `run-number-scripts.mjs --changed d3b5b15` | 26 of 514, 26 passed, 0 new failures |
| `node tools/validate.mjs` | 0 errors, 6,491 warnings (as at base) |
| voice scan 35 | 0 over 35 words, 0 explanations over three sentences |
| `grade-all.mjs --code --file` l8, l9, l12 | 0 failures each |
| playthrough l8, l9, l12 (`--lesson`), review-1 (`--set`), desktop and `--mobile` | all passed |
