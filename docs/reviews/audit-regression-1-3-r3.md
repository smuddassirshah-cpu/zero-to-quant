# Concept audit, round 3: regression levels 1 to 3 (`regression-1-3-r3`)

Blind read at commit `e7ebe63` (rounds 1 and 2 and their fix passes are in the base). Stage 1 (topic 1.6), full ledger.
Files read: `l1` to `l12`, `review-1` to `review-3`, `homework-1` to `homework-3`, `problems-1` to `problems-3`, `fluency-l2-slope-formula`.
Sources: Wooldridge, *Introductory Econometrics* (ch. 2 to 4, 6, 8, 9, 12, app. E); Casella and Berger, *Statistical Inference* (ch. 5, 8, 9); Greene, *Econometric Analysis* (ch. 3, 5); Hayashi, *Econometrics* (ch. 2); White (1980); Newey and West (1987); Hansen and Hodrick (1980); Durbin and Watson (1950); Kutner et al., *Applied Linear Statistical Models* (ch. 10); Hull, *Options, Futures and Other Derivatives* (ch. 3); Bodie, Kane and Marcus, *Investments* (ch. 8); statsmodels 0.15 as the reference for every printed summary.

- Ledger: `docs/reports/audit-regression-1-3-r3-ledger.md`, 3,843 rows: correct 3,825, wrong 13, imprecise 5, misleading 0, unverified 0. The 18 rows that are not `correct` belong to the six findings below.
- Concepts script: `docs/reports/regression-L1-3-concepts-r3.py`, 789 checks, 4 failing (findings 1, 2 and 3; finding 1 has two checks), exit 1 until those are fixed. 778 checks were in the blind commit `e083980`; 11 were added for the fix-pass read of round 2's fix and all pass. Full run about 40 seconds with the venv Python (NumPy 2.0.2, SciPy, statsmodels 0.15).
- Findings: 6. wrong 3 (all minor), imprecise 3 (all minor), misleading 0.

## Verdict

No definition, theorem, method, convention or graded key in the three levels is wrong. Every key, every slip value, every accept line and every printed table was recomputed and holds, and every statistical claim survived a Monte Carlo check. What is left is three printed figures in lesson 8 that are false at their printed precision, and three loose sentences.

| Severity | serious | minor |
|---|---|---|
| wrong | 0 | 3 |
| imprecise | 0 | 3 |
| misleading | 0 | 0 |

## What was checked

| Topic | Result |
|---|---|
| Keys, slips, accept lines | 150 numeric widgets and 423 slip values (generic pass): key and slip windows never overlap, every slip has its line, every accept line states the key inside the tolerance. Each slip was then recomputed from the mistake its line names (keyed checks in the script). One line names its mistake loosely (finding 4). |
| Printed summaries | The lesson 7 table (27 figures), its no-constant twin (14), the lesson 12 table (16), the market-only table and $(\mathbf{X}^T\mathbf{X})^{-1}$ are what statsmodels gives on the lesson's own data. The two tables with no data behind them (lesson 7 factor fit, lesson 10 momentum fit, lesson 11 implied volatility) are internally consistent: each $t$, $p$, interval, $F$, AIC, BIC and adjusted $R^2$ follows from the others. |
| Sampling claims (level 2) | Slope sd $1/\sqrt{82.5} = 0.110$ (simulated 0.110); 93% of refits within 0.2; $\mathrm{SSE}/(n-2)$ unbiased, $\mathrm{SSE}/n$ gives 0.80; the $t$ statistic rejects 5% at its own cut-off at $n = 12$ and $n = 3$, 8% and 30% at 1.96; interval coverage 95% and exact agreement with the test; power for the 24-month trap 0.247 (noncentral $t$) and 0.24 (simulated). |
| Adjusted $R^2$ | Rises exactly when the added predictor has $\lvert t\rvert > 1$, and $R^2$ never falls: 400 random fits. |
| Omitted variable | $b_1 + b_2\delta$ is exact in every sample (200 samples) and on the lesson's six days; the homework's "on average" claim simulates to 1.40. |
| Collinearity | At $r = 0.95$ the slope sd is 3.21 times its $r = 0$ value, the slopes stay unbiased, their sum has sd 0.10, their correlation is $-0.95$, and the plotted ellipse holds 95.2% of the fitted pairs. statsmodels' `Cond. No.` is the square root of the eigenvalue ratio of $\mathbf{X}^T\mathbf{X}$, as lesson 10 says. |
| Robust errors | Funnel simulation: mean slope 1.200, sd 0.109, usual SE 0.071, HC1 0.105, coverage 80% and 93% (content 94%). Durbin-Watson: $2(1-\rho)$ holds, and correlation at lag 2 alone leaves $d = 2.01$. Persistent errors with a persistent predictor: slope unbiased, usual SE a third of the true spread. Independent months: HAC is the noisier estimate. Fat tails at $n = 2{,}000$: size 4.8%. |
| Overlapping returns | $h = 20$: naive $t$ sd 3.64 (formula 3.65, content 3.63), exceeds 1.96 in 59%, HAC with 40 lags 12%, every 20th day back to 4.9%. $h = 10$: 2.65 against 2.588. $h = 5$, 503 days: 1.845 against 1.844, HAC rejects 9% to 10%. Slow signal with 21-day returns: 4.6, as the homework model says. |
| Lesson pointers | All in-course pointers match the level map. Cross-course pointers checked against the named lessons: least-squares `l7`, `l10`, `l11`, `l12` (same data), random-vars `l11`, elimination `l11`, testing `l6`. |
| Fluency | All three families swept: the tolerance-0 key is always an exact decimal, and key, inverted and no-$r$ values never fall in each other's windows (550 and 78,400 cases). |

## Findings

1. `l8-alpha-and-beta.json` | `screens[1].explain.text`, `screens[1].hints[2].text`, `screens[1].widget.options[1].why`, `options[2].why`, `options[3].why` | **wrong, minor** | The text says a shift of 0.85 "adds only 25" and moves the corner "from 850 to about 875". The screen's own formula gives $36 \times 0.85^2 = 26.01$, the caption beside the slider prints "rises 26.0", and the corner reads 876. | Evidence: with the slope fixed and $\sum e_i = 0$, $\mathrm{SSE}(\alpha) = \mathrm{SSE}_{\min} + n(\alpha - \hat\alpha)^2$; at $\alpha = 1.1$ and at $-0.6$ the plotted data give 876.1 (script, two failing checks). The 3% in the key is unaffected ($26/850 = 3.1\%$). | Fix, paste-ready:
   - `explain.text`: `With the slope fixed, the sum of squares is $850 + 36(\alpha - 0.25)^2$. A shift of 0.85, a 10% a year swing, adds only 26. Thirty-six noisy months cannot pin alpha down.`
   - `hints[2].text`: `About 876 against 850 is a rise of about 3%.`
   - `options[1].why` (id `double`): `Look at the corner again at $\alpha = 1.1$. The sum moves from 850 to about 876.`
   - `options[2].why` (id `none`): `The sum does rise, from 850 to about 876. It is smallest at 0.25.`
   - `options[3].why` (id `tenfold`): `You may have watched the line, not the number. The corner moves by only about 26.`

2. `l8-alpha-and-beta.json` | `screens[4].prose`, `hints[0..2].text`, `widget.accept`, `feedback.byKey.flip`, `explain.text` | **wrong, minor** | "The market's $S_{xx} = 708.75$" is not the $S_{xx}$ of the lesson's 36 months, which is 708.81. 708.75 is $35 \times 4.5^2$, the design value the data were drawn from. The same screen prints $\hat\beta$ and SSE from the data, so the three numbers do not belong to one fit. | Evidence: script check on the plotted points (also the code widget's test 2 data): $S_{xx} = 708.8106$, $\mathrm{SSE} = 850.12$. The key 0.5456 and every slip are unchanged to four places. | Fix, paste-ready (708.75 becomes 708.81, 1020.6 becomes 1020.7, 1870.6 becomes 1870.7):
   - `prose`: `The fit splits the stock's variation in two: the market part, $\hat\beta^2 S_{xx}$, and the rest, SSE. Here $\hat\beta = 1.20$, the market's $S_{xx} = 708.81$ and $\mathrm{SSE} = 850$.`
   - `widget.accept`: `0.546, within 0.003: $1020.7 / (1020.7 + 850)$.`
   - `hints[0].text`: `First find the market part, $1.20^2 \times 708.81$.`
   - `hints[1].text`: `$1.44 \times 708.81 = 1020.7$.`
   - `hints[2].text`: `$R^2 = 1020.7 / (1020.7 + 850)$.`
   - `feedback.byKey.flip`: `That is the idiosyncratic share, $850 / 1870.7$. $R^2$ is the market share.`
   - `explain.text`: `The market explains $1020.7 / 1870.7 = 55$% of the stock's variance. The other 45% is idiosyncratic: $s = 5$% a month, about 17% a year. Diversification removes that part; beta cannot be diversified away.`

3. `l8-alpha-and-beta.json` | `screens[6].widget.options[0].text` | **wrong, minor** | The correct option prints the 95% interval as "about $-1.4$ to $1.9$% a month". The interval is $-1.454$ to $1.954$; the explanation prints it as $-1.45$ to $1.95$. To one place it is $-1.5$ to $2.0$, so the option's ends are truncated, not rounded, and disagree with the explanation of the same screen. | Evidence: $0.250 \pm 2.0322 \times 0.8387$ (script). | Fix: `Nothing yet: $t = 0.30$, and the 95% interval runs from about $-1.45$ to $1.95$% a month`.

4. `l5-how-sure.json` | `screens[7].feedback.byKey.sd` | **imprecise, minor** | The slip value 0.5 is $\sqrt{\mathrm{SSE}/n}$. The line calls it "the plain standard deviation of the residuals", but the course's standard deviation divides by $n - 1$ (the line two above says so), which gives 0.577. A learner who types 0.577 gets the generic line; one who types 0.5 is told a name that does not match what they computed under the course convention. | Basis: $\sqrt{1/4} = 0.5$, $\sqrt{1/3} = 0.577$ (script). | Fix: `You took $\sqrt{\mathrm{SSE}/n} = 0.5$, the residuals' spread with divisor $n$. That is neither $s$ nor the slope's error: divide SSE by 2, then divide $s$ by $\sqrt 5$.`

5. `l9-several-predictors.json` | `quiz[3].widget.options[0].text`, `quiz[3].widget.options[1].why` | **imprecise, minor** | "5 coefficients fit 5 points exactly, whatever the data" and "With $n = k + 1$ any data give $R^2 = 1$" hold only when the 5 by 5 design matrix is invertible. Screen 5 of the lesson states that condition ("a square, invertible $\mathbf{X}$"); the quiz drops it. Two months with the same factor values and different returns cannot both be hit. | Basis: Wooldridge MLR.3; script: 100 invertible draws fit exactly, one with a repeated row does not. | Fix: option text `Nothing: 5 coefficients fit 5 points exactly, whatever the returns`; why of `great`: `You read $R^2$ at face value. With $n = k + 1$ and independent columns in $\mathbf{X}$, any returns give $R^2 = 1$.`

6. `l10-collinearity.json` | `quiz[1].explain.text` | **imprecise, minor** | "Log market cap and market cap rank stocks almost identically, so VIFs near 9 are expected." The two rank stocks identically (the log is increasing), and identical ranks do not make a VIF high: the VIF comes from the linear correlation. The right reading is reached by a reason that does not carry it. | Evidence: for lognormal caps with log-sd 1.5 the median VIF of cap against its log is 1.7 (script); the lesson's own pair gives 4.7. | Fix: `Log market cap is a function of market cap, so the two carry the same information, and here they are almost collinear: VIFs near 9. The $F$ test shows size matters; the data just cannot split the credit. Keep one measure.`

## Watch list

- **Slip values against their lines.** All 423 numeric slips recomputed from the named mistake. One loose name (finding 4). Carried slips in the problem sets each recompute from the earlier part's named slip.
- **Printed figures at printed precision.** Three failures, all in lesson 8 (findings 1 to 3). The validator prints no `[shown-arithmetic]` warning on these files.
- **Canvas hints that quote a label or position.** No drag-point widget in these levels. Slider hints checked against the slider grids: l1 s3 (0.06 and 0.11 on the 0.01 grid), l1 s4 (grid minimum 3.22 at $-0.2$, 1.3 is the graded value), l1 s7, l3 s1, l4 s4 (the fit label prints 0.483 and $-0.008$ to three places, as the hint says), l5 s1, l8 s1. Console tap ids are 1-based and every `byKey` line names the line it describes.
- **Code widgets.** 13 Python widgets. `grade-all.mjs --code`: 0 failures (solutions pass, starters fail, every mutant first fails its test). Own programs under the page grader (39 runs, `own.mjs` in the session scratchpad): every `test-N` line's named mistake first fails test N (l4 test-1; homework 1 test-7; homework 2 test-1, 2, 11, 12; l9, l10, l11, l12 s2 test-1; l12 s9 test-1, 5, 9, 14; homework 3 test-1). Correct alternatives pass (`np.polyfit`, `lstsq`, $r^2$ as $S_{xy}^2/(S_{xx}S_{yy})$, `2 * (1 - cdf)`, reject from the interval). No wrong program found that passes every hidden test. Every `byKey.error` line names load-time faults only.
- **Lesson pointers.** All match the level map; see the table above.
- **Hypotheses and conventions.** Normal errors and fixed $x$ stated at l5 s8 and l6 s7; two-sided tests stated at l6 s1; $n - 2$ and $n - k - 1$ consistent; $n - 1$ for sample covariance with the note that the divisor cancels (l2 s5); per cent units and the "type 0.5 not 0.005" slips consistent; annualising by 12 for means and $\sqrt{12}$ for volatility stated at l8 s2; SSR and SSE naming warned at l3 s1 and tied to statsmodels' `ess` and `ssr` at l12 s5. One dropped hypothesis (finding 5).

## Observations (not findings)

- l5 s1 and s4: the twelve green refit lines have slope deviations with sd 0.157 against the true 0.110, and one line sits 1.04 above the centre (3.3 sd). As twelve honest draws this is unlucky (about 2% for the slopes) but not a claim; the fan looks about 40% wider than the 0.11 the next screen measures.
- l7 s2 says Durbin-Watson near 2 "means no autocorrelation". Lesson 11 adds that $d$ sees neighbours only. The pointer "(level 3)" is on the line, so the shorthand is left as is.
- l4 s8: a function returning a list of the right numbers fails test 5 (`> 0` on a list). The question asks for an array, so this is as specified.
- Homework 2 `slope_check`: with every $x$ equal, `np.linalg.solve` does not raise under Pyodide 0.27.7 (CPython NumPy raises `LinAlgError`, a `ValueError` subclass the grader would accept). The explicit check the line asks for is therefore needed on the page.

## Overlap with earlier reads

Filled in after the blind commit `e083980` (ledger, script and the six findings above). Opened then: `audit-regression-1-3.md` (round 1: sixteen findings, overlap, fix pass, fix-pass read), `audit-regression-1-3-r2.md` (round 2: thirteen findings, notes, overlap, fix pass), and by search for the six topics and their quoted strings `review-1.6.md`, `review-problems-1.6-a.md`, `review-problems-1.6-b.md` and `review-holes-1.6-2.1.md`. The tail of `docs/BACKLOG-INBOX.md` was not read; the two bullets of this round were appended blind.

| Conceptual findings | Count |
|---|---|
| found by this audit only | 5 (findings 1, 2, 4, 5, 6) |
| found by the earlier reads only | 42 (round 1 audit 16, round 2 audit 13, earlier reviews 13; all fixed before this round) |
| found by both | 1 (finding 3) |

- Finding 3 is the one string an earlier read had seen. Round 2 lists it under "Notes that are not findings": the option "truncates $-1.45$ and 1.95; 'about' carries it". This round's blind verdict, `wrong, minor`, stands as committed, under the session 14 ruling that a figure false at its printed precision is `wrong`; the disagreement is about whether "about" covers an end that rounds the other way ($-1.454$ to one place is $-1.5$). It is not new to every earlier read, so it does not count as a new `wrong`.
- Findings 1 and 2 are new. Neither earlier audit names 708.75, the 25 or the 875. Both rounds recomputed the keys and slips of `l8` s1 and s4, which are right; these are figures in the prose, hints and explanation beside them. Round 2's three `[shown-arithmetic]` findings are the same class (a printed figure off in its last digit); these two print no quotient, so the validator rule does not see them.
- Findings 4, 5 and 6 are new and are wording. Finding 4 is in the class round 1 met twice (a slip line whose named mistake gives another value); here the name is ambiguous, not wrong.
- The 29 fixes of rounds 1 and 2 hold. Each changed string was read blind here as a ledger row; the round 2 fix was read again from its diff (appended to `audit-regression-1-3-r2.md` as "Fix-pass read (round 2 fix)": 23 rows, all correct).

New `wrong` findings that no earlier read found: 2 (findings 1 and 2), both minor, both printed figures in lesson 8. The fix-pass read of round 2's fix adds none. Under the convergence rule (at most one new `wrong` per three levels) the course does not close on this round. What the two are, so the count can be weighed: a 25 that the screen's own caption shows as 26.0, and an $S_{xx}$ that is the design value of the simulated market, not the value of the 36 months drawn. No definition, method, convention, graded key or slip value is among them.

## Gates

- `node tools/validate.mjs`: 0 errors, 6,439 warnings (none new; no `[shown-arithmetic]` on regression files).
- `node tools/run-number-scripts.mjs --only regression` with the venv Python: 4 of 507 scripts, 4 passed, 0 new failures (run before this round's script was committed; this round's script exits 1 by design until findings 1 to 3 are fixed).
- `node tools/grade-all.mjs --code --local-cdn <pkgs>` on the 11 files with code widgets (l4, l6, l7, l8, l9, l10, l11, l12, homework 1 to 3): 105 widgets and 13 Python code widgets, 0 failures.
- Concepts script: 789 checks, 4 failing (findings 1 to 3), exit 1.

## Fix pass

Opus fixer, branch `fix14-regression-1-3-r3` from `a957be9`. Every l8 figure on screens 1, 4 and 6 recomputed from the screen's 36 points (own script, scratchpad `regression-1-3-r3-fix/s1.py`); the rest of l8 (screens 0, 2, 3, 5, 7 to 10, summary, quiz) swept for the same class and holds: $p = 0.767$, $-17.45$ to $23.45$% a year, $p = 0.458$ and 21.3 years (s9), SE 0.1936, $t = 1.549$, $p = 0.127$ (quiz 4), slips $0.866$, $2.598$, $4.5$, $0.6522$, £83,333. No key, slip value, tolerance or test changed.

1. fixed | Points at slope 1.20: SSE is $850.12 + 36(\alpha - 0.25)^2$, so $\alpha = 1.1$ and $-0.6$ give 876.13; $36 \times 0.85^2 = 26.01$, the caption's "26.0"; the corner prints 3 significant figures, 876. Five strings now say 26 and 876; $26/850 = 3.1$% keeps the key.
2. fixed | $S_{xx}$ of the 36 market values is 708.8106 ($\bar x = 0.5$); $1.44 \times 708.81 = 1020.69$, total $1870.69$ (data $S_{yy} = 1870.73$), $R^2 = 0.5456$ as keyed. 708.75 became 708.81 (prose, two hints), 1020.6 became 1020.7 and 1870.6 became 1870.7 (accept, hint, flip line, explanation).
3. fixed | $\hat\alpha \pm t_{34,0.975}\,\mathrm{SE} = 0.2500 \pm 2.0322 \times 0.8387 = -1.454$ to $1.954$; the option now prints $-1.45$ to $1.95$, as the explanation does.
4. fixed | The four residuals are $\pm 0.5$, so $\sqrt{\mathrm{SSE}/n} = 0.5$ while the $n - 1$ standard deviation is $\sqrt{1/3} = 0.577$; the line now names $\sqrt{\mathrm{SSE}/n}$, divisor $n$.
5. fixed differently | A square $\mathbf{X}$ gives $\mathbf{b} = \mathbf{X}^{-1}\mathbf{y}$ for every $\mathbf{y}$ only when its columns (intercept included) are independent; a factor constant over the 5 months would break it even with "independent factor columns". Option: "with independent columns in $\mathbf{X}$, 5 coefficients fit any 5 returns exactly"; `great` why as the auditor wrote; the explanation's "square and the fit is exact" also gained "with independent columns it is invertible".
6. fixed differently | For two predictors VIF $= 1/(1 - r^2)$, so 9 means $r = \sqrt{8/9} = 0.943$; identical ranks do not fix $r$ (for a lognormal $X$, $\mathrm{corr}(X, \ln X) = \sigma/\sqrt{e^{\sigma^2} - 1}$, 0.51 at $\sigma = 1.5$). First sentence: "Each size measure is a function of the other, and here they correlate at about 0.94: VIFs near 9." (the auditor's sentence ran to 25 words, over the 20-word target).

Gates: validator 0 errors, 6,439 warnings, no `shown-arithmetic` or `float-example` on regression; voice scan 35: 0 over, 0 explanations over three sentences; concepts script r3 789 checks, 0 failed, exit 0 (unchanged; r1 943 and r2 499 checks also exit 0); `run-number-scripts.mjs --only regression` 4 of 4 passed (its patterns, `-numbers*.py`, do not pick up `-concepts*.py`, so the concepts scripts were run directly); `grade-all.mjs --file` (and `--code` for l8, l9, l10) 0 failures; playthrough of l5, l8, l9, l10 desktop and `--mobile`: all passed (8 runs, `--local-cdn`).
