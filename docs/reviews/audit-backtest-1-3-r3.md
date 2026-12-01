# Concept audit: backtest L1 to L3, round 3 (blind)

Blind commit: `10bec57` (`claude/concept-audit-session-15-bo9h7d`), branch `audit-s15-backtest-r3`. Auditor: Fable, with no sight of the earlier reviews, audits, ledgers, author reports or inbox until the ledger, script and findings below were committed.

## Files read

All 18 level files of `app/content/courses/backtest/`, every string: `l1-one-bar-at-a-time`, `l2-data-layer`, `l3-signal-to-position`, `l4-accounting`, `review-1`, `homework-1` (level 1); `l5-next-open`, `l6-commissions-and-spread`, `l7-slippage`, `l8-catching-look-ahead`, `review-2`, `homework-2` (level 2); `l9-sharpe`, `l10-drawdown-calmar`, `l11-turnover`, `l12-benchmark`, `review-3`, `homework-3` (level 3). The course has no fluency files. Stage 2 (`curriculum.json`, topic 2.3), so the full ledger applies.

## Sources

- Chan, *Quantitative Trading* (2009), ch. 3 (backtesting: look-ahead bias, transaction costs).
- López de Prado, *Advances in Financial Machine Learning* (2018), ch. 11 (dangers of backtesting), ch. 14 (backtest statistics: drawdown, time under water, Sharpe).
- Lo (2002), "The Statistics of Sharpe Ratios", *Financial Analysts Journal* 58(4): IID case (asymptotic variance $(1 + SR^2/2)/T$) and time aggregation.
- Sharpe (1994), "The Sharpe Ratio"; Casella and Berger, *Statistical Inference*, 5.3 (sample variance).
- Harris, *Trading and Exchanges* (2003), ch. 4 and 6 (orders, auctions), ch. 14 (spreads), ch. 21 (transaction cost measurement).
- Grinold and Kahn, *Active Portfolio Management* (2000), ch. 5 (information ratio), ch. 16 (turnover, square-root impact); Almgren, Thum, Hauptmann and Li (2005), "Direct estimation of equity market impact".
- Young (1991) for the Calmar ratio; Magdon-Ismail, Atiya, Pratap and Abu-Mostafa (2004), "On the maximum drawdown of a Brownian motion".
- Bodie, Kane and Marcus, *Investments*, ch. 8 (index model: beta, alpha); Hull, *Options, Futures and Other Derivatives*, ch. 5.2 (short selling).
- pandas, NumPy, pytest and yfinance documentation for every code-behaviour claim; each was also run.

## Ledger and script

- Ledger `docs/reports/audit-backtest-1-3-r3-ledger.md`: 2,878 rows. Verdicts: correct 2,869, wrong 2, imprecise 6, misleading 1, unverified 0. The nine rows that are not `correct` belong to the eight findings below (finding 3 has two rows).
- Script `docs/reports/backtest-L1-3-concepts-r3.py` with its helper `backtest-L1-3-concepts-r3-mutants.mjs`: 1,127 checks, 8 failing, exit 1. Each failing check is one finding and stays failing until the content changes. Every check reads the JSON. Run: `python docs/reports/backtest-L1-3-concepts-r3.py --pkgs <local cdn>`; about 4 minutes.

## Verdict

| severity | serious | minor |
|---|---|---|
| wrong | 0 | 2 |
| imprecise | 0 | 5 |
| misleading | 0 | 1 |

No definition, method, convention, graded key or slip is wrong. All 82 numeric keys, their 162 slips, the 7 tables and 38 numeric choice options recompute. No slip window touches a key window. Every `byKey.test-N` line is reached by the mistake it names. The two `wrong` rows are displayed equations whose printed inputs do not give the printed result; the unrounded values agree with the printed results, so a reader who rules by the unrounded value would call them `imprecise`. I count them `wrong` under the session ruling that a printed figure is judged against the item's own printed inputs.

## What was checked

- **A. Keys and slips.** Each numeric key and each `wrong[]` value recomputed from the mistake its line names, 82 widgets and 162 slips; 7 tables cell by cell; 38 numeric choice options; one keyed option per choice; a why on every wrong option.
- **B. Slip windows.** Every pair of windows (key and slips) in every numeric widget: none overlaps.
- **C. Quoted figures.** Every strategy figure in prose, hints, why, explain and feedback lines recomputed with the course's own engine, taken from the widgets' preludes and solutions: l5 (20.38, 0.82, 0.57, £17.95m, £221, the slider's eleven values), l6 (£495,327, £1.37bn, £61,150, 3.17 bp, the ten bars, £62,274.03), l7 (the capacity table), l8 (0.60, 9.78, both tables, 1.218% and 1.228%), l9 to l12 (rule A, rule B, buy and hold, the tear sheet, the l11 lines and table). A scan of every printed `a / b = c` and `a × b = c` (56 equations). Calendar claims (five dates). pandas behaviour: centred windows, `pct_change(-5)`, the 5e-20 sd of a constant series.
- **D. Monte Carlo and fresh seeds, fixed seeds.** Lo's standard error and the 16%, 4.2% and 2.3% tails (20,000 paths each); the formula on 18 monthly returns (200,000 paths); $\sqrt{12}$ under independence and under autocorrelation; order of returns against drawdown (2,000 shuffles); the −12% and −15% drawdown claim (20,000 paths at three Sharpes); beta of random half exposure; flat days and $\sqrt 2$. Fresh seeds: l5 on 200 seeds (same-bar Sharpe above 15 on all; honest mean 0.72, range −0.89 to 2.12; next open keeps less on average, 0.50 against 0.72, and about nothing with the whole move overnight); l6, l7, l8 on 6 to 12 seeds; l11 on seeds 1 to 40 (39 of 40 and −0.90 to 1.23 reproduced exactly) and on 40 more.
- **E. Wrong programs.** `grade-all --code --strict-feedback` passes on the 33 code widgets outside l8 (solutions, starters, 54 authored mutants). It cannot run l8: the pytest widget stops Pyodide in node. So the script replays l8 `screens[4]` (solution and six authored mutants) under Pyodide itself, and l8 `screens[7]` natively (solution, six mutants, one load error). Six widgets carry `byKey.test-N` lines with no authored mutant (l2 `screens[2]`, l7 `screens[7]`, l8 `screens[7]`, homework-1 `items[1]`, homework-2 `items[1]` and `items[9]`): 21 lines. I wrote 23 mutants for them (17 under Pyodide, 6 native), and each first fails the test its line names. Two more probes give findings 4 and 5. In all the script runs 26 programs under Pyodide and 8 natively.
- **Pointers.** Fifteen pointers to other courses and lessons opened and confirmed: validation `centred_vs_trailing` and l10, git l10 and l12, micro l2, l6 and l12, fin-ml l10 (turnover over $n - 1$ changes, 7.31/0.927, twice the expected cost, `sharpe` returning 0.0), pytest l11 and l12, plotting l7, backtest l13, l14 and l16.

## Fix-pass read (round 2 fix)

`git diff 1e223a9..ceb2be4 -- app/content/courses/backtest/`, content strings only. Ten changed claims; none is wrong.

| site | claim | verdict | basis |
|---|---|---|---|
| l10 `screens[4].explain.text` | "climbing back needs a 30% gain, nearly nine years of its growth" | correct | $1/(1 - 0.2311) - 1 = 30.1\%$; $\ln 1.3006 / \ln 1.0302 = 8.83$ years (script C) |
| l11 `screens[4].prose` | "Take a long run, where the entry from 0 no longer matters." | correct | turnover of daily flips tends to 2 as $n$ grows: $(2n - 1)/n$ |
| l11 `screens[4].widget.wrong.entry` | 0.1181, tol 0.0006 | correct | $15/8 \times 252 \times 0.00025 = 0.118125$; window clear of the key's 0.125 to 0.127 |
| l11 `screens[4].feedback.byKey.entry` | "15 units in 8 days. Over a long run every day is a flip of 2." | correct | $1 + 7 \times 2 = 15$ (script C) |
| l12 `screens[5].explain.text` | gross strategy against net benchmark; total-return strategy against price-only index | correct | both flatter the strategy; like-for-like comparison (Grinold and Kahn ch. 5) |
| l3 `screens[5].widget.mutants` | three mutants: no cap (test 1), `astype(int)` (test 2), `np.floor` (test 4) | correct | `grade-all --code`: each first fails its named test |
| l3 `screens[5].feedback.byKey.test-2` | 333.33 to 333, −666.67 to −667; `astype(int)` cuts towards zero | correct | NumPy: integer cast truncates; the truncating mutant first fails test 2 |
| l3 `screens[5].feedback.byKey.test-4` | "3.5 rounds to 4 here ... do not round down" | correct | `np.round(3.5) = 4.0` (half to even, 4 is even); the floor mutant first fails test 4 |
| l8 `screens[7].feedback.byKey.test-5`, `test-7` | second test for `engine_with_costs`, named `test_...`; one collected test | correct | native pytest: a missing or misnamed second test first fails test 5; one function for both first fails test 7 |
| review-1 `items[1].widget.options.neg.why` | "`pct_change(-5)` is today's close over the close five bars ahead, minus 1 ... its sign is opposite to the coming return" | correct | pandas: `pct_change(-5)[t] = c_t / c_{t+5} - 1`, run in the script; opposite sign to $c_{t+5}/c_t - 1$ |

## Findings

1. `l11-turnover.json` | `screens[1].explain.text` | wrong, minor | The displayed quotient does not follow from its printed inputs. | "$3.33/0.97 = 3.44$": $3.33/0.97 = 3.433$, which prints as 3.43. The unrounded figures are 3.3347 bp and 0.9698, quotient 3.4385, so the key (3.439) and the result are right; only the inputs shown are too coarse. Script check "C printed arithmetic l11-turnover screens[1].explain.text". | Replace the text with: "Lookback 1 earns 3.335 bp a day gross and trades 0.970 of the book a day, so it breaks even at $3.335/0.970 = 3.44$ bp. The steeper the line, the more the rule trades. Lookbacks 5 and 20 lose money even before costs here." Basis: $3.335/0.970 = 3.438$.

2. `l7-slippage.json` | `quiz[0].explain.text` | wrong, minor | The displayed product does not follow from its printed inputs. | "$\sqrt{0.05} = 0.224$, and $0.02 \times 0.224 = 0.00447$": $0.02 \times 0.224 = 0.00448$. The unrounded value is $0.02 \times 0.223607 = 0.004472$, so the key (44.72 bp) is right. Script check "C printed arithmetic l7-slippage quiz[0].explain.text". | Replace the text with: "$\sqrt{0.05} = 0.2236$, and $0.02 \times 0.2236 = 0.00447$, which is 44.7 bp." Basis: $0.02 \times 0.2236 = 0.004472$.

3. `l9-sharpe.json` | `screens[8].prose` and `screens[11].explain.text` | imprecise, minor | Lo's standard error is a large-sample result; the lesson states it without that condition and then applies it to 18 monthly returns. | Lo (2002) derives $(1 + SR^2/2)/T$ as an asymptotic variance. Script D2: 200,000 simulated samples of 18 normal monthly returns with true annual Sharpe 1.4 give a spread of 0.910 for the measured Sharpe, 7% above the formula's 0.849. With daily data (D1, 252 to 1,008 returns) the formula holds to within 3%. The graded key (0.8492, "by Lo's formula") stands; the lesson's conclusion only gets stronger. | `screens[8].prose`, first two sentences: "A measured Sharpe ratio is an estimate. For independent, normally distributed returns and a long sample, Lo (2002) gives its standard error: $\sqrt{(1 + SR_d^2/2)/T}$ for $T$ daily returns, times $\sqrt{252}$ to annualise." `screens[11].explain.text`: "The error is 0.85, so 1.4 is only $1.4/0.85 = 1.65$ errors from zero. That falls short of the usual 2, and with only 18 returns the true spread is wider still, about 0.91. Eighteen months cannot separate a good fund from a lucky one." Basis: script D2.

4. `l3-signal-to-position.json` | `screens[6].feedback.byKey.test-1` | misleading, minor | The most natural first attempt, `return t.diff()` with day 0 left NaN, first fails test 1 and is shown a line about the flip, which that program already gets right. | Hint 1 on the same screen points the learner at `Series.diff()` "with NaN on day 0". Under Pyodide the plain `t.diff()` first fails test 1 (`[nan, 4000, 0, 6000, -20000]` against `[0, ...]`). The `test-2` line, written for day 0, is reached only by the `fillna(0)` variant. Script check "E l3 screens[6] test-1 line also speaks to the plain t.diff()". | Replace the line with: "Your orders differ on the screen's example. Each is today's target minus yesterday's, so the flip from +10,000 to −10,000 is −20,000. Day 0 has no yesterday: its order is the first target, 0 here, not NaN." Basis: the mutant run.

5. `homework-1.json` | `items[8].feedback.byKey.test-14` | imprecise, minor | The line blames the relative part of `np.allclose`'s default tolerance; the absolute part is what accepts the lists where the returns are 0. | NumPy: `allclose` accepts $|a - b| \le \text{atol} + \text{rtol}\,|b|$, with defaults 1e-8 and 1e-5. The first 15 returns of `_ref` are 0, so there only atol = 1e-8 admits a gap of 5e-9. A learner who follows the line and sets `rtol=0` alone still fails test 14: the script's mutant `np.allclose(a, b, rtol=0)` first fails test 14. | Replace the line with: "Test 14 gave `agree` lists that differ by $5 \times 10^{-9}$. The default `np.allclose` tolerance (absolute 1e-8 plus relative 1e-5) accepts them. Compare within 1e-9: `rtol=0, atol=1e-9`." Basis: NumPy documentation and the mutant run.

6. `l12-benchmark.json` | `screens[4].canvas.params.rows` | imprecise, minor | The table contradicts the lesson's own rule on two days. On days 2 and 8 the position is +1, unchanged from the day before, yet the strategy returns −0.4% and −0.1% against the share's +0.2% and −0.2%. | `screens[2]` says a rule that holds the share earns buy and hold's returns, and hint 2 of `screens[1]` says long days sit on the diagonal except when the rule enters or exits. A held long cannot lose 0.4% on a day the share gains 0.2%. The key (3 hits on 6 active days) and both slips are unaffected. Script check "C l12 screens[4] table: held days earn position x the share's return". | Replace the eight rows with: `["1", "+1", "+0.8%", "+0.8%"]`, `["2", "+1", "−0.4%", "−0.4%"]`, `["3", "0", "0", "+0.6%"]`, `["4", "−1", "+0.7%", "−0.7%"]`, `["5", "−1", "−0.3%", "+0.3%"]`, `["6", "0", "0", "+0.4%"]`, `["7", "+1", "+0.2%", "+0.2%"]`, `["8", "+1", "−0.1%", "−0.1%"]`. Basis: hits stay 3 of 6 (0.5), `all` stays 3/8 = 0.375, and buy and hold is up on days 1, 3, 5, 6 and 7, so `bench` stays 5/8 = 0.625. No other string on the screen changes.

7. `l2-data-layer.json` | `screens[9].explain.text` | imprecise, minor | "The same call can return raw or adjusted prices": with `auto_adjust=False` yfinance's `Close` is not raw. It is already adjusted for splits; only dividends are left out. | yfinance documentation and Yahoo's historical-data note: Close is adjusted for splits, Adj Close for splits and dividends. The screen's own clue, closes that "differ by a few per cent", is the dividend adjustment alone; a split would move them by a factor. A learner who takes that Close as raw would size share counts wrongly before any split. | Replace the first sentence with: "`auto_adjust`'s default has changed between yfinance versions, so the same call can return closes adjusted for splits only, or for dividends as well." The other two sentences stand. Basis: yfinance documentation (`auto_adjust`, the `Close` and `Adj Close` columns).

8. `l3-signal-to-position.json` | `screens[2].explain.text` | imprecise, minor | "Each layer reads only the one before it" is false for the order layer, which reads the target and the current holding. | The same screen's order line is "Order: target minus current holding" and its hint 2 says "An order needs both a target and the current holding". l7 `screens[4]` later relies on the holding: "the order must be target minus the shares actually held". | Replace the first sentence with: "Each layer takes the output of the one before it, and the order also reads the current holding." The other two sentences stand. Basis: the screen's own order line.

None of the eight needs more than the sentences given; no screen needs a rewrite.

### Notes that are not findings

- l12 `screens[11]`: buy and hold's −1.0% a year is measured by `metrics` from its first close (£995,199), not from the £1m of `screens[0]`; from £1m it is −1.1%. Both are right under their stated definitions.
- l7 `screens[7]` `test-8` line: the variant `min(int(qty), cap)` also first fails test 8, where the sale is not capped rather than unsigned. The advice in the line still fixes it.
- l6 `screens[1]`: the 0.60 against l5's 0.57 comes mostly from pounds on a fixed share count (0.565 to 0.591), partly from marking at the close (to 0.603). The lesson's one-clause reason is the larger part.

## Overlap with earlier reads

Read after the blind commit `8529a96`: `docs/reviews/audit-backtest-1-3.md` (round 1 and its fix pass), `docs/reviews/audit-backtest-1-3-r2.md` (round 2 and its fix pass), `docs/reviews/review-backtest-1-2.md` and the level 3 part of `docs/reviews/review-backtest-3-4.md`. Each of my eight sites was searched for in all four.

| | count | which |
|---|---|---|
| Found by this audit only | 8 | findings 1 to 8 |
| Found by both | 0 | |
| Found by earlier reads only (conceptual, in scope) | 77 | audit round 1 findings 1 to 35, audit round 2 findings 1 to 6, review-backtest-1-2 (24) and review-backtest-3-4 (12) as counted in rounds 1 and 2; all fixed |

Notes on the count.

- New `wrong`, no earlier read at the same site: 2 (findings 1 and 2), both minor. The fix-pass read adds 0. Both are equations shown with rounded inputs, the class the session log counts as `wrong` (multivar L4 and L5, eigen L1 to L4); neither is a half-unit tie, so the session 15 tie ruling does not apply. No earlier read scanned the printed two-number arithmetic of this course.
- Finding 3 shares its site with round 1 finding 29 (l9 `screens[8].prose`), which asked for the independence condition and was fixed. The large-sample condition is a different hypothesis, so I count it as mine only.
- Finding 4 sits on the line round 1 finding 10 wrote and the round 2 fix-pass read passed: its named mistake, a flip traded as the new target, does first fail test 1. My point is a second program that reaches the same line. It is `misleading`, not `wrong`.
- Finding 7 shares its site with review-backtest-1-2 finding 11, which was about the lambda passing `auto_adjust`, not about "raw".
- Every earlier fix in scope holds: the round 1 and round 2 concepts scripts both exit 0, and the fix-pass read above has no `wrong`.

## Gates

At this audit's final commit; content unchanged from base `10bec57`.

- Validator (`node tools/validate.mjs`): 0 errors, 6,505 warnings. `content/manifest.json` restored, not committed.
- Number scripts (`run-number-scripts.mjs --only backtest`): 7 of 7 passed, 0 new failures.
- This round's concepts script (`docs/reports/backtest-L1-3-concepts-r3.py --pkgs <local cdn>`): exit 1, 1,127 checks, 8 failing, one per finding. Each passes once its finding is fixed as written.
- Round 1 concepts script (`docs/reports/backtest-L1-3-concepts.py`): exit 0, 506 checks, 0 failed.
- Round 2 concepts script (`docs/reports/backtest-L1-3-concepts-r2.py`): exit 0, 282 checks, 0 failed.
- `grade-all.mjs --code --strict-feedback --file`:

| files | code widgets | result |
|---|---|---|
| l1 to l7, l9 to l12, homework-1, homework-2, homework-3 (14 files) | 33 | 0 failures |
| l8-catching-look-ahead, run alone | 2 | 2 failures at `screens[7]`: solution-fails, examples-fail (the pytest widget cannot start under node; known tool limit). `screens[4]` passes. |
| review-1, review-2, review-3 | 0 | 0 failures |

  Run together with the other files, the l8 pytest widget stops Pyodide and the same worker then reports 39 false failures on later widgets; run l8 on its own. The l8 `screens[4]` solution and six mutants pass under Pyodide in this round's script, and the `screens[7]` solution passes all seven tests in its native pytest replay.
- Voice and playthrough: not run. This audit edits no content.

Inbox: 3 bullets appended blind under "Raised later (audit backtest r3)".

## Fix pass

Opus fixer, branch `fix-s15-backtest-r3` from `ba1540a`. Each basis below is my own, independent of the auditor's.

1. fixed differently. Severity: false as stated, so `wrong`: $3.33/0.97 = 3.433$, which prints as 3.43, not 3.44. The auditor's inputs 3.335 and 0.970 are right for the 1,259 scored days (my run of l11 `screens[10]`'s prelude and solution: gross 3.3347 bp, turnover 0.9698, quotient 3.4385), but the course's own `turnover` over all 1,260 rows gives 0.9706, which prints as 0.971. So I kept the inputs, which are true under both counts, and printed the quotient they give at the 1 dp the question asks: "$3.33/0.97 = 3.4$ bp". Basis: $3.33/0.97 = 3.433$ and $3.3347/0.9698 = 3.4385$ both round to 3.4; the key 3.439 (tol 0.05), the canvas point at 3.44 and "About 3.4 bp" all agree.
2. fixed. Severity: false as stated, so `wrong`: $0.02 \times 0.224 = 0.00448$, not 0.00447. Now "$\sqrt{0.05} = 0.2236$, and $0.02 \times 0.2236 = 0.00447$". Basis: $0.02 \times 0.2236 = 0.004472$; $\sqrt{0.05} = 0.223607$. Key 44.72 bp unchanged.
3. fixed (one sentence shortened: "and 18 returns make the true spread wider still, about 0.91", to keep it under 20 words and the explanation at three sentences). Basis: Lo (2002) derives $(1 + SR^2/2)/T$ as the asymptotic variance of the IID estimator; my own simulation (200,000 samples of 18 normal monthly returns, true annual Sharpe 1.4, two seeds) gives a spread of 0.909 and 0.911 against the formula's 0.849. Key 0.8492 unchanged.
4. fixed. Basis: the plain `t.diff()` returns `[nan, 4000, 0, 6000, -20000]`; NaN is not equal to 0, so it first fails test 1, whose line now names day 0. I also added it to the screen's `mutants` (test 1, "day 0 left NaN"); `grade-all --strict-feedback` and the round 3 script confirm it first fails test 1.
5. fixed. Basis: NumPy `allclose` tests $|a - b| \le \text{atol} + \text{rtol}\,|b|$ with defaults 1e-8 and 1e-5; atol alone exceeds the $5 \times 10^{-9}$ gap, so `rtol=0` alone still accepts `_drift`. The line now names both parts and the fix `rtol=0, atol=1e-9`.
6. fixed. Basis: on a day with no trade the strategy return is position times the share's return. The new rows satisfy that on all eight days; hits 3 of 6 (key 0.5), all days 3/8 = 0.375 (slip `all`), buy and hold up on days 1, 3, 5, 6 and 7, 5/8 = 0.625 (slip `bench`), recomputed by hand and by script. Explain ("Days 1, 4 and 7 made money; days 2, 5 and 8 lost ... the price fell" on day 4) still holds.
7. fixed. Basis: Yahoo Finance's historical-data notes: "Close price adjusted for splits"; "Adjusted close price adjusted for splits and dividend and/or capital gain distributions". yfinance with `auto_adjust=False` returns those two columns.
8. fixed. Basis: the same screen's order line, "Order: target minus current holding", and its hint 2.

### Class scan (found by the fixer, counted with round 3)

I scanned every learner-facing string of all 24 backtest files (all levels, not only 1 to 3) with a wider pattern than the auditor's: $/$, $\times$, ×, $\cdot$, $+$, $-$, $\frac{a}{b}$, results followed by % and `\approx`, 131 equations; I then evaluated every chain and every $\sqrt{}$ equation by hand (about 60 more). No further equation is false at its printed precision. Found by the fixer: 0.

### Keys, slips and tests

- No graded key or slip changed. The l12 `screens[4]` table changed; its key 0.5 and slips 0.375 and 0.625 were recomputed twice and are unchanged.
- One mutant added (l3 `screens[6]`, test 1). No hidden test added or changed.
- Checks updated to read the new text: round 3 script line for l11 `screens[1]` (now the quotient of the printed inputs to 1 dp); `docs/reports/backtest-L3-numbers.py` line for the same sentence (now 3.4, with an assertion that the unrounded inputs give the same).

### Gates

- Validator: 0 errors, 6,505 warnings. Voice scan 35: 0 and 0.
- Concepts scripts: round 1 exit 0 (506 checks), round 2 exit 0 (282), round 3 exit 0 (1,127 checks, 0 failed).
- Number scripts `--only backtest`: 7 of 7 passed; `--changed ba1540a` after the fix commit: 21 of 21 passed, 0 new failures.
- `grade-all --code --strict-feedback --file`: l3-signal-to-position and homework-1, 3 widgets each, 0 failures.
- Playthrough desktop and `--mobile`: l2, l3, l7, l9, l11, l12 and homework-1, all passed.
