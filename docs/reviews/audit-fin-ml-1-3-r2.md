# Concept audit: fin-ml (Financial Machine Learning), levels 1 to 3, round 2 (blind)

Blind commit: 9e29f82 (branch `audit-s15-fin-ml-r2`). Stage 2 course, so the full ledger applies. Nothing in `docs/reviews/review-fin-ml*`, `docs/reviews/audit-fin-ml*`, `docs/reports/audit-fin-ml*`, `docs/reports/fin-ml-*.md` or the inbox was opened before the ledger and findings below were written. Content was not edited.

## Files read

All 21 content files of levels 1 to 3 in `app/content/courses/fin-ml/`: lessons `l1-fixed-horizon` to `l12-end-to-end` (12), `review-1` to `review-3`, `homework-1` to `homework-3`, `problems-1` to `problems-3`. The course has no fluency files. `course.json` and `app/content/curriculum.json` (topic 2.1 exit line) were read for the level map and the pointers. Pointers to other courses were checked against those courses' files: validation l5, l7, l10, l12; stat-learning l12, l13, l14; limits-thm l12; ensembles l4, l7; conditional l26; micro l6; testing l11; arma l3; momentum-rep, backtest, alpha.

## Sources

- López de Prado, *Advances in Financial Machine Learning* (2018): ch. 3 (3.2 fixed-time horizon, 3.3 dynamic thresholds, 3.4 triple barrier, 3.6 meta-labelling), ch. 4 (4.3 concurrency, 4.4 average uniqueness, 4.5 sequential bootstrap, 4.6 return attribution), ch. 5 (5.4 weights, 5.5 fixed-width window), ch. 7 (7.3 leakage, 7.4 purging and embargo), ch. 10 (10.3 bet size from probabilities, 10.4 averaging active bets, 10.5 discretisation), ch. 11 and 12 (backtest overfitting, walk-forward), ch. 14 (14.7 PSR and DSR).
- Bailey and López de Prado, "The Sharpe ratio efficient frontier" (2012) and "The deflated Sharpe ratio" (2014); Mertens (2002) for the standard error with skew and kurtosis.
- Kelly (1956); Thorp, "The Kelly criterion in blackjack, sports betting and the stock market" (2006), fractional Kelly.
- Hosking, "Fractional differencing" (1981); Lo and MacKinlay (1988), variance ratio; MacKinnon (2010), ADF critical values (constant, 5%: -2.86).
- Hamilton, *Time Series Analysis*, ch. 3 and 15; Tsay, *Analysis of Financial Time Series*, ch. 1 and 2.
- Hastie, Tibshirani and Friedman, *The Elements of Statistical Learning*, 7.2, 7.10.2, 9.2; James et al., *An Introduction to Statistical Learning*, 4.4.2.
- Grinold and Kahn, *Active Portfolio Management*, ch. 14 and 16; Almgren et al. (2005) and Toth et al. (2011), square-root impact; Jegadeesh and Titman (1993).
- The pandas, NumPy, scikit-learn 1.6.1, statsmodels and Python references for every code-behaviour claim, each also run.

## Ledger and script summary

- Ledger: `docs/reports/audit-fin-ml-1-3-r2-ledger.md`, 3,458 rows: correct 3,436, wrong 3, imprecise 12, misleading 2, unverified 5. The 22 rows that are not `correct` belong to the 14 findings below.
- Concepts script: `docs/reports/fin-ml-L1-3-concepts-r2.py`, 305 checks, 11 failing, exit 1. Each failing check is one of findings 1 to 8, 10, 11 and 14. Findings 9, 12 and 13 are a pointer and two unsourced claims, which a script cannot test. Every check reads the JSON: the string, value, canvas data or widget code at its path.
- Monte Carlo, fixed seeds: the uniqueness effective n against the true spread of a hit rate (4 barrier settings, 1,200 paths each); fixed-horizon sign labels (3,000 paths); the l2 drift claim (300 fresh seeds); variance ratio of a walk and of noise (300 each); the l8 honest and leaky hit rates (300 and 150 seeds); the best of 10 searches (300,000); the expected maximum formula against the true mean for N = 2, 10, 100 (200,000 each); the Sharpe standard error for normal and for skewed returns (20,000 each); overlapping 10-day Sharpes (3,000).
- Code: all 46 Python widgets. Solution passes and starter fails for each; the 16 authored mutants each first fail their named test; all 12 `byKey.test-N` lines (homework-2 `h-return-rank`) are reached. 123 further wrong programs of this audit, on the other 45 widgets (named mistakes: look-ahead windows, test-set fitting, missing purge, wrong sd, wrong order, wrong accounting), were run through the hidden tests with the page judge ported from `js/engine/widgets/code.js`: 117 fail a test, 3 are equivalent programs that give the same output, 3 are wrong programs that pass (findings 3, 4, 5).

## Verdict

| severity | serious | minor | total |
|---|---|---|---|
| wrong | 0 | 2 | 2 |
| misleading | 1 | 0 | 1 |
| imprecise | 0 | 11 | 11 |
| total | 1 | 13 | 14 |

No definition, formula, convention or graded key of the three levels is wrong. The two `wrong` findings are a mislabelled pair of tests and one figure false in its fourth decimal place. The one serious finding is a hidden-test gap: in the homework exercise named "A leak-free feature builder", a builder that leaks across stocks is marked correct. The fix-pass read of the round 1 fix found no `wrong`.

## What was checked

1. Definitions and methods against the sources: the fixed-horizon label and its dead zone, the triple barrier and the course's stated conventions (time-out 0, closes only, stop first on a double touch), the meta-label, concurrency and average uniqueness, the fractional weights and the fixed-width window, percentile ranks, the look-ahead rules, the AFML bet size, Kelly and its derivation, turnover and break-even cost, the square-root impact rule, the Sharpe standard error, PSR, the expected maximum and DSR, purged walk-forward.
2. Every graded number, slip value, accept line and table cell, recomputed from the item's own inputs; every figure quoted from a seeded series, recomputed from the widget's own generator; every canvas series compared with the text that describes it.
3. Conventions: simple against log returns (stated in each widget), sample against population sd (stated: `np.std` in `drift_check`, ddof 1 elsewhere), 252 days, one-sided PSR, full against excess kurtosis (stated), window ends inclusive (stated), entry cost and turnover (stated).
4. Hypotheses a learner would drop: the sqrt-of-time bar assumes independent returns (said as "about"); the effective n is a rule of thumb (finding 8); the expected maximum formula is asymptotic (finding 10); feasibility of each skew and kurtosis pair taught (all satisfy kurtosis >= skew^2 + 1; the known l11 hidden test with skew -1.5 and kurtosis 3 is the open item and is not raised).
5. Code that passes its tests but is wrong: mutants for every code widget, with look-ahead and test-set fitting first. The tests are strong: every look-ahead volatility window, centred window, forward join, full-sample scaler, missing purge and test-block fit is caught. Three gaps remain (findings 3, 4, 5).
6. Pointers: every lesson and course named exists and teaches what is said, except the loose paraphrase in finding 9.

## Fix-pass read (round 1 fix)

Diff `fc5c394..942d5d8 -- app/content/courses/fin-ml/`, content strings only. Every new or changed sentence is also a ledger row. No `wrong`, `imprecise` or `misleading` in the changed text.

| site | claim | verdict | basis |
|---|---|---|---|
| homework-1 `items[5]` option why, explain | 1 - p lumps stops with time-outs; a time-out never reaches a short's profit barrier; the model cannot back a short | correct | AFML 3.6: 1 - p = P(stop) + P(time-out); only the stop is the short's profit barrier |
| homework-2 `items[7]` how, 12 mutants, byKey test-7, test-9 | 14 hidden tests; each mutant's symptom; tie and empty-date rules | correct | each mutant run: first fails its named test; every byKey test line reached (script) |
| homework-3 `items[7]` model, rubric | study report: 0.568/0.528, 0.82, 0.76/0.71/0.59, E[max] 0.0316, se 0.0612, DSR 0.61, PSR 0.78, edge se about 9 points | correct | `full_study(11, c)` rerun at 5, 10, 20 bp; skew -0.166, kurtosis 8.556; arithmetic recomputed (script) |
| l1 `screens[7]` new test, how, mutant | a move exactly on the bar is not above it | correct | sd of (-0.02, 0, 0.02) is 0.02; mutant first fails test 7 |
| l10 `screens[4].explain` | raw right on 52.5% of days, EMA 30 on 52.3%; only EMA 30 and 100 survive 20 bp | correct | recomputed from `make_market(160)` (script l10.s4) |
| l10 `screens[5]` feedback, explain | zero profit at 800k, peak about 356k, capacity | correct | 0.02 sqrt(Q/V) = 0.0008; peak at (2a/3b)^2 V = 355.6k |
| l11 `screens[1]` slip 0.0531, hint, explain | se with the annual Sharpe; PSR is one minus a one-sided p-value | correct | sqrt(2.125/755) = 0.05305; Bailey and López de Prado (2012) |
| l11 `screens[2]` row skew -1, hints, explain, canvas point | se 0.1510; skew adds 13%, kurtosis 12 adds 9% | correct | sqrt(1.345/59) = 0.15099; pair (-1, 3) is feasible: 3 >= 2 |
| l11 `screens[4].prose` | DSR is the PSR with the benchmark raised to E[max] | correct | Bailey and López de Prado (2014) |
| l11 `screens[5].accept` | 97% | correct | 1.46/1.5 = 0.973 |
| l11 `screens[6].explain`, summary idea 3 | best of 60 is 1.35, DSR 0.60; the raw count is the cautious choice since near-copies add less | correct | recomputed 1.354, 0.599; AFML 14.7.3 (effective number of trials is at most the count) |
| l11 `quiz[2].explain` | se 0.32, z 1.56, PSR 0.94 | correct | sqrt(1.125/11) = 0.3198; Phi(1.5635) = 0.941 |
| l12 `screens[0]` lines cost, wf | cost levels fixed before any P&L; walk-forward at those costs, deflated | correct | order of dependencies; AFML 11 |
| l12 `screens[3]` new test, how, mutant | seed 10 nets 1.7542; no entry cost gives 1.755 | correct | mutant first fails test 9 |
| l12 `screens[4].explain` | 2.2 points; costs take 0.04; DSR 0.41 means below the expected better of two | correct | E[max], N = 2, 270: 0.50 a year by the formula, 0.545 exact; both above 0.2757 |
| l2 `screens[4].explain` | two daily sd; 96p and £3.20 | correct | 80 x 0.012, 80 x 0.04 |
| l2 `screens[6].explain` | intraday touch would fill at £103.00; double touch counts the stop | correct | stated course convention; resting-order mechanics |
| l2 `screens[8].explain` | 94% are 0 at k = 3, h = 2 | correct | 0.9448 by the hidden test |
| l2 `quiz[2].explain` | days 51 to 54; lesson 4 counts the window from day 50 | correct | matches l4 screen 0 and `label_windows` |
| l3 `screens[3]` new test, how, mutant | a tie of the averages is short | correct | mutant first fails test 7 |
| l3 `screens[6]` prose, explain | F1 on the test trades shown to read the trade-off; 192 at 68%, 306 at 55%; threshold chosen on validation trades | correct | recomputed (script l3.s6); ESL 7.2 |
| l3 `screens[9]` prose, explain | 306 taken, 54.9% pay; 0.5 fixed before the test; 72% of winners kept | correct | recomputed (0.549, 0.724) |
| l3 `quiz[2].prose` | a coin primary pays about 36% | correct | 0.5 x 0.717 = 0.359 (script) |
| l4 `screens[7]` key option | near-copies make trees more alike and out-of-bag scores flattering | correct | AFML 4.5 and 6.3.3 |
| l4 `screens[8].prose` | c_t = 2 on days 0, 5, 9 | correct | four windows counted |
| l5 `screens[4].explain` | `rolling(w)` is trailing and NaN until it has w values | correct | pandas docs; hidden tests |
| l6 objectives, `screens[0]`, `[5]`, `[6]`, `[10]`, summary, `quiz[2]` | VR 1 for a walk, 1/20 for noise; 0.864 and 0.036; 7% of the level left; seed 2 passes at 0.35; ratio to the 200-day mean: 0.420, VR 1.09, stationary; VR is a persistence rule, not a stationarity test | correct | all recomputed (script l6); Monte Carlo of VR; kept weights sum to 0.0704 |
| l6 `screens[6]` new test, how, mutant | a score equal to the cutoff fails | correct | mutant first fails test 9 |
| l7 `screens[2].explain`, `screens[10].explain` | Birch third today; pound exposure near zero, beta can drift | correct | ranks recomputed; equal-weight long-short has zero net value, not zero beta |
| l8 `screens[0]` slip end | centred line reaches £110 on day 23 | correct | window days 21 to 25 |
| l8 `screens[4].prose`, `screens[10].prose` | merge_asof backward default, forward at or after | correct | pandas docs |
| l8 `screens[8].explain` | honest edge mostly luck: 50.4% over 300 other seeds; 65.9% with phi = 0 | correct | Monte Carlo 0.5043 (script l8.s8); theory 0.648 |
| l9 `screens[3].explain` | Kelly above the AFML curve for p between about 0.12 and 0.88 | correct | crossing at 0.8825 |
| l9 `screens[7]` option ruin and why | loss side alone 0.45 ln 0.8 is about -10%; growth about -0.01% | correct | -0.1004; -0.0137% |
| problems-1 `items[3].parts[4].explain` | 0.46 errors; 4.3 with the naive n against a coin; a rough gauge | correct | 0.035/0.0764; 0.105/0.0244; Monte Carlo: true sd 0.067 |
| problems-2 `items[0].parts[3]` slip line, explain | four weights sum to 0.474; the 1e-4 threshold leaves 0.095; full series sums to 0 | correct | 0.4737; 0.0947 (script) |
| review-2 `items[3]` prose, explain | one step uses later data; the rank removes shift and scale, so this backtest would not change | correct | ranks are invariant to positive affine maps |

## Findings

1. `l4-overlapping-labels.json` | `screens[6].explain.text` | wrong, minor | The explain names the wrong tests: "The third and fourth tests differ only in the weights". | Of the 7 hidden tests, test 3 is the four-label example and tests 4 and 5 are `[1, 0] * 50` with weights 1.0 and 0.1 (script check `l4.s6`). In those two the hit rate is 0.5 both times, so "barely moves" is also loose. | Replace the text with: "The fourth and fifth tests differ only in the weights: 0.1 each makes $n_{\text{eff}} = 10$, and the se grows $\sqrt{10}$ times. The hit rate stays at 0.5; its uncertainty is what changes. That is overlap's main cost." Basis: the order of `widget.tests`.

2. `homework-3.json` | `items[3].widget.accept` and `items[3].explain.text` | wrong, minor | $E[\max]$ is printed as 0.0630 a day. It is 0.0629. | Exact: $1.9971/\sqrt{1007} = 0.06294$. From the item's own printed inputs: $(0.4228 \times 1.751 + 0.5772 \times 2.178)/\sqrt{1007} = 0.06295$. Both are 0.0629 at four places (script check `homework-3 pitch`). The key 0.945, $z = 1.60$ and "1.00 a year" are right. | accept: "0.945: $E[\max] = 0.0629$ a day, the daily Sharpe is 0.1134 and the standard error 0.0316." In the explain replace "$= 0.0630$ (1.00 a year)" with "$= 0.0629$ (1.00 a year)". Basis: $(0.1134 - 0.0629)/0.0316 = 1.60$, unchanged.

3. `homework-2.json` | `items[0].widget` (tests, `how`) and `items[0].feedback.correct` | misleading, serious | The hidden tests of "A leak-free feature builder" pass a builder whose `fd` leaks across stocks. | Mutant: `df['fd'] = pd.Series(frac_diff(logc.to_numpy(), d), index=df.index)`, the natural slip of leaving out the group. The frame is sorted by stock then date, so the first 10 rows of 19 stocks (190 rows) are built from the previous stock's last closes in June, dated January: a leak and a mix of two shares. It passes all 9 tests, because test 3 counts NaNs for `S00` only, although `how` says "NaN counts per stock". The page then says "Correct." The same slip on `vol_20` is harmless here (each stock's first return is NaN, so the windows never mix), which hides the habit further. | Add a hidden test (solution passes with 200, starter fails, the mutant gives 10; all three run in the script): `{ "setup": "p, fu = make_universe()", "call": "int(build_features(p, fu)['fd'].isna().sum())", "expect": "200" }`. In `how` replace "NaN counts per stock" with "NaN counts for one stock and, for `fd`, over all 20" and "9 hidden tests" with "10 hidden tests". Basis: 20 stocks times 10 warm-up rows.

4. `l8-hidden-look-ahead.json` | `screens[1].widget` (tests, `how`) | imprecise, minor | A centred mean built as `trailing.shift(-(w // 2))` passes all 8 hidden tests. For even $w$ it is not pandas' centred window. | pandas puts the label $(w - 1)//2$ rows back, as the screen's table says ($w = 4$: $t - 2$ to $t + 1$). The mutant gives $t - 1$ to $t + 2$ for $w = 4$. The tests check centred values for $w = 5$ only, and only the count for $w = 4$. | Add a hidden test (solution passes, starter fails, mutant fails; run in the script): `{ "call": "np.round(trailing_vs_centred(x10, 4)[1][2:9], 6).tolist()", "expect": "[3.5, 6.0, 9.5, 14.0, 19.5, 26.0, 33.5]", "compare": "isclose" }`. In `how` replace "8 hidden tests" with "9 hidden tests" and "both averages, rounded to 6 places" with "both averages for $w = 5$ and the centred one for $w = 4$, rounded to 6 places".

5. `homework-3.json` | `items[6].widget` (tests, `how`) | imprecise, minor | A study that keeps the configuration with the best gross Sharpe passes all 12 hidden tests. The starter says "keep the configuration with the best net Sharpe". | In all four tested runs the same configuration wins on both. At seed 4 and 20 bp they differ: net Sharpe boosting -0.911 and logistic -0.958; gross logistic -0.490 and boosting -0.529. | Add a hidden test (solution passes, starter fails, the gross mutant fails; run in the script): `{ "call": "_run(4, 20)['model']", "expect": "'boosting'", "compare": "equal" }`. In `how` replace "12 hidden tests on four runs" with "13 hidden tests on five runs" and add after the seed list: "The fifth is seed 4 at 20 bp, where the best net and the best gross configuration differ." The fixer should confirm the value in Pyodide; the margins are 0.047 and 0.039.

6. `l2-triple-barrier.json` | `screens[1].question`, `screens[1].widget.accept` | imprecise, minor | "The smallest $k$ at which the trade runs to the time limit" is 2.5 only on the slider's grid. | The slider moves in steps of 0.5 and the key has tolerance 0. Any $k$ from 2.27 to 2.49 also times out: the upper barrier clears £103.40 once $k > 2.267$ and the lower clears £96.70 once $k > 2.2$. A learner who types 2.3 is marked wrong. | question: "What is the smallest $k$ on the slider at which the trade runs to the time limit?" accept: "2.5 exactly: the slider moves in steps of 0.5, and barriers at £103.75 and £96.25 are never touched by day 10."

7. `l3-meta-labelling.json` | `screens[10].widget.options[2].why` | imprecise, minor | "With one class, the fitted probability is 1 for every trade" does not hold for the lesson's own model. | scikit-learn's `LogisticRegression().fit` raises `ValueError` on a single-class target (script check `l3.s10`); nothing is fitted. The key is right. | "With one class there is nothing to fit: scikit-learn refuses a single-class target, and a constant 1 says nothing about volatility."

8. `l4-overlapping-labels.json` | `screens[4].explain.text`; `problems-1.json` | `items[2].parts[2].explain.text` | imprecise, minor | The sum of average uniqueness is taught as "the $n$ any standard error should use". It is a rule of thumb. | AFML 4.4 defines uniqueness for sample weights and bootstraps, not as an effective sample size. Monte Carlo (1,200 paths per setting): true sd of the hit rate against $\sqrt{p(1-p)/\sum \bar u}$ is 0.0446 v 0.0423 ($k = 2$, $h = 20$), 0.0368 v 0.0400 ($k = 2$, $h = 10$), 0.0303 v 0.0303 ($k = 1$, $h = 20$), 0.0361 v 0.0433 ($k = 3$, $h = 10$). So it is within -5% to +20%, and far better than the naive se (0.016). For fixed-horizon sign labels it is 16% too wide, which problems-1 item 4 already calls "a rough gauge". | l4: "971 labels carry about 156 labels' worth of independent evidence, a sixth. Use that as the $n$ in a standard error: in simulation it lands within about a fifth of the true spread. Lesson 12 of limits-thm asked how many trades skill needs; overlap moves that target out of reach faster." problems-1: "Five overlapping labels carry $\tfrac{307}{120} = 2.5583$ labels' worth of evidence. That sum is a working $n$ for a standard error: a rule of thumb, close in simulation, not an exact count."

9. `l4-overlapping-labels.json` | `screens[5].explain.text` | imprecise, minor | "Stat-learning lesson 14 warned the same: $n$ is not what it looks like." That lesson gives the se of a hit rate and the base rate. It does not discuss overlap or a shrunken $n$. | Read of `stat-learning/l14-up-or-down.json`: its rows are independent days. The mathematics around the pointer is right. | Replace the last sentence with: "Stat-learning lesson 14 gave the se of a hit rate; overlap adds that $n$ is not what it looks like."

10. `l11-deflated-sharpe.json` | `screens[3].explain.text`, `screens[9].explain.text` | imprecise, minor | "It runs about 1% high" and "The gap of about 1% is the price of a closed form" hold only near $N = 100$. | The formula is asymptotic in $N$. Monte Carlo (200,000 draws): formula over true mean is 0.919 at $N = 2$, 1.025 at $N = 10$, 1.009 at $N = 100$. The exact mean of the larger of two normals is $1/\sqrt{\pi} = 0.564$; the formula gives 0.520. Lesson 12 and homework 3 use $N = 2$ throughout, and this screen's own question uses $N = 10$. No key changes. | `screens[3]`: "For $N = 10$ the formula gives 0.91 a year. The testing course's seeded best of 100 over 5 years averaged 1.12 (seed 77); the formula gives 1.13. It runs about 1% high at $N = 100$ and 2.5% high at $N = 10$, close enough for a benchmark." `screens[9]`: "For 100 trials with $V = 1$ the formula gives 2.531; the exact mean of the best of 100 normals is 2.508. The gap is 1% there, but the formula is 8% low at $N = 2$, where the exact mean is $1/\sqrt{\pi} = 0.564$. With $N = 1$ the DSR equals the PSR against zero."

11. `l12-end-to-end.json` | `screens[3].feedback.generic` | imprecise, minor | "A wrong purge changes the hit rate first" is true of no purge, not of every wrong purge. | No purge (`np.arange(0, start)`) first fails test 2, the hit rate. A purge one day short (`start - H + 1`) leaves the hit rate at 0.5314 and first fails test 4, the gross Sharpe. | "Not quite right. Compare each key with the expected output; leaving out the purge changes the hit rate first."

12. `l6-fractional-differencing.json` | `screens[10].prose`, `screens[10].question` | imprecise, minor (ledger: unverified) | "Most desks never do this" and "rarer in practice than the book suggests" are claims about industry practice with no source. The graded key rests on the premise. | No survey or reference supports a frequency. The reason in the key (a simpler rival with fewer choices) stands without it. | prose, replace "Most desks never do this: they use returns and ratios to moving averages." with "Many desks do not: returns and ratios to moving averages are the common choice." question: "Why might a desk prefer a ratio to a moving average over the $d = 0.4$ feature?"

13. `l12-end-to-end.json` | `screens[1].question`, `screens[1].feedback.correct`, `screens[1].explain.text` | imprecise, minor (ledger: unverified) | "The stage where look-ahead most often hides" and "Most leaks live in the features" are frequency claims with no source, and the key rests on them. | AFML 7.2 lists leak sources without ranking them; survivorship in the data and overlap at the split are as well documented. The advice to check features and the split first is sound. | question: "Tap the stage to check first for look-ahead when live results fall short." feedback.correct: "Features are the first place to look for a leak." explain: "Many leaks live in the features: a window reaching past today, a scaler fitted on all data, a restated fundamental. The split leaks through overlapping labels, which purging fixes. Check these two stages first when live results fall short." The same softening is needed in `feedback.byKey.split` ("Most leaks enter earlier" to "Check the features before the split") and `feedback.byKey.data` ("The commonest leak, though, is" to "Check first for").

14. `homework-3.json` | `items[5].explain.text` | imprecise, minor | "Sizing changes turnover; only slower signals change the edge per trade." On this very market sizing changed the edge per unit traded: it fell by 40%. | Gross per day over turnover (script): threshold 7.89 bp, AFML 4.73 bp, AFML stepped 4.77 bp, half Kelly 4.89 bp. The intended point, that sizing does not raise it, is true; an EMA of the signal does (19 bp at span 10). | "On this market every rule earns gross and loses at 10 bp: the forecast is too fast. Half Kelly trades least (0.30 a day), yet its edge per unit traded is 4.9 bp against the threshold rule's 7.9 bp. Sizing cuts turnover but does not raise the edge per trade; a slower signal does."

## Overlap with earlier reads

Read after the blind commit `dfe1f95`: `docs/reviews/audit-fin-ml-1-3.md` (round 1, 37 findings, with its fix pass), `docs/reviews/review-2.1.md` (10 fin-ml findings), `docs/reviews/review-problems-fin-ml-1-3.md` (7 findings on the problem sets), and the author reports `docs/reports/fin-ml-1.md` to `fin-ml-3.md` and `problems-fin-ml.md`. `review-holes-1.6-2.1.md` does not cover fin-ml.

Conceptual and number findings on fin-ml files:

| | count |
|---|---|
| found by this audit only | 12 (findings 1 to 7, 9, 11 to 14) |
| found by earlier reads only | 54 (37 in the round 1 audit, 10 in `review-2.1`, 7 in `review-problems-fin-ml-1-3`) |
| found by both | 2 (findings 8 and 10) |

- Findings 8 and 10 were named by the round 1 audit at the same sites, under "Checked and left alone": the uniqueness effective n ("not in AFML ... Left as correct") and the "about 1% high" line ("at N = 10 the formula is 2.4% high"). Round 1 passed both; this round rates both `imprecise`, on a wider simulation (four barrier settings; N = 2, where the formula is 8% low). They are not new.
- All 54 earlier findings were fixed before the commit read here, and each fix holds: the fix-pass read above covers the 37 of round 1, and the lines of the other 17 were recomputed in this round's ledger (l9 `q-round`, l11 `q-short` and `signflip`, l8 "27 weekdays", l10's turnover note, l12 "−1.76499…", homework-2 "9 future days", the problem-set slips and bands).
- New `wrong`: 2 (findings 1 and 2). Neither site was named by any earlier read. Round 1 recorded "Printed figures false at their precision: findings 8, 11, 12, 14" and "170 key checks, all right", and missed the 0.0630 of homework-3 item 4; no earlier read checked a test ordinal against `widget.tests`.
- Of the three wrong programs that pass here, none is among the four round 1 found (l3 `>=`, l6 `<=`, l12 entry cost, l1 inclusive bar), which now carry hidden tests and `mutants` entries that hold.

## Changes after the blind commit

None to the ledger or the findings. In the script, one count check was made exact ("46 Python code widgets found"); results are unchanged (305 checks, 11 failing). This section, the overlap table, the gates and two inbox bullets were added.

## Gates

- `node tools/validate.mjs`: 0 errors, 6,491 warnings (repo-wide); `content/manifest.json` restored.
- `node tools/run-number-scripts.mjs --only fin-ml` with the venv Python: 3 of 514 scripts, 3 passed, exit 0.
- `docs/reports/fin-ml-L1-3-concepts-r2.py` (this round): 305 checks, 11 failed, exit 1. The failures are findings 1 to 8, 10, 11 and 14.
- `docs/reports/fin-ml-L1-3-concepts.py` (round 1): 364 checks, 0 failed, exit 0.
- `node tools/grade-all.mjs --local-cdn <pkgs> --code --file <path>` on all 21 files: 214 widgets and 46 Python code widgets, 0 failures, exit 0 (solutions pass, starters fail, the 16 authored mutants first fail their named tests under Pyodide).
- No playthrough: content unchanged.
- Inbox: 2 bullets appended under "Raised later (audit fin-ml r2)".
