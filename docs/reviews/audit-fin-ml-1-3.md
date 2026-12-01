# Concept audit, round 1 (blind): fin-ml levels 1 to 3

Auditor: Fable, audit session 14, 1 Dec 2026. Scope: `app/content/courses/fin-ml/` l1 to l12, review-1 to review-3, homework-1 to homework-3, problems-1 to problems-3, at commit `0946f74` (branch `audit14-fin-ml-1-3`). The course has no fluency set. Stage 2 (topic 2.1), full ledger depth. Written blind: no `docs/reviews/` file naming fin-ml or topic 2.1, and no `docs/reports/fin-ml-*` author report, was opened before the WIP commit that holds the ledger, the findings and the script as first written. What changed after that read is listed under "Changes after the blind commit".

Sources: López de Prado, *Advances in Financial Machine Learning* (AFML, 2018) ch. 3, 4, 5, 7, 10, 14; Bailey and López de Prado (2012, 2014); Mertens (2002); Hamilton, *Time Series Analysis* ch. 3 and 15; Hosking (1981); MacKinnon (2010); Kelly (1956); Thorp (2006); Grinold and Kahn, *Active Portfolio Management* ch. 14 and 16; Almgren et al. (2005); Daniel and Moskowitz (2016); pandas 2.2 and scikit-learn 1.6.1 documentation; simulations in `docs/reports/fin-ml-L1-3-concepts.py`.

## Verdict

- Ledger: `docs/reports/audit-fin-ml-1-3-ledger.md`, 3,486 rows: 3,434 correct, 16 wrong, 28 imprecise, 4 misleading, 4 unverified.
- Findings: 37.

| severity | serious | minor | total |
|---|---|---|---|
| wrong | 2 | 13 | 15 |
| imprecise | 1 | 17 | 18 |
| misleading | 1 | 2 | 3 |
| unverified | 0 | 1 | 1 |

(Finding 15 is `wrong` for one line and `unverified` for three more; it is counted once, as wrong.)

- No graded numeric key is wrong: all 170 key checks pass, and 112 slip checks pass with one exception (finding 6). One order key (finding 30) and one table premise (finding 5) are affected.
- Every hidden test set rejects look-ahead, leakage across folds and in-sample training: all 30 of my wrong programs of those kinds fail (see "Watch list").
- Script: `docs/reports/fin-ml-L1-3-concepts.py`, 364 checks, exit 1 with 15 failing checks. They are findings 1 to 14 (finding 3 has two checks) and no other. Every other number check and all 8 simulation checks pass.

## What was run

- Every seeded figure rebuilt from the content's own preludes and solutions, read from the JSON at run time: the lesson 1 histogram and regime halves, the lesson 2 class shares by k and by half, the lesson 3 meta dataset with scikit-learn 1.6.1 (`LogisticRegression` defaults: slope −1.375, F1 by threshold, 232 of 571), lesson 4 concurrency and uniqueness (155.90, 140.01), the lesson 5 walk, the lesson 6 weights, VR and correlation curves and ADF picks (statsmodels 0.15), the lesson 10 market (hit rate, units, 15 net Sharpes), every PSR, E[max] and DSR in level 3.
- Simulations, each sized to separate the claim from its negation:
  - Shuffled 5-fold on 20-day labels of pure noise scores 13.6 points above the majority share with a random forest; purged walk-forward scores none (12 series).
  - Purging: 1-NN accuracy on the first three test rows of pure noise is 0.555 without a purge and 0.503 with one (1,500 series, se 0.009).
  - A fitted primary is right on 100% of its own training calls and 48% of later ones, so in-sample meta-labels flatter it.
  - Uniqueness as effective n: over 1,500 independent series with triple-barrier labels (k = 2, 20-day limit), the uniqueness se is 1.00 of the true sd of the weighted hit rate; the naive se is 0.35 of the true sd. The lesson 4 method is well calibrated here.
  - Fractional differencing and the VR rule: see finding 16.
  - A one-day leak lifts the hit rate by 14.6 points over 300 seeds; the honest feature averages 50.4%.
  - Costs: on 200 other seeds of the lesson's market, EMA 10 raises the break-even cost on 86% and cuts turnover from 0.98 to 0.18.
  - Best of 10 noise Sharpes over 3 years: 4.62% reach 1.5 (formula 4.59%); the E[max] formula is 2.4% high at N = 10 and 0.9% high at N = 100.
- Page grader (Pyodide 0.27.7, `tools/code-runner.mjs`): 117 of my own programs across the 46 Python code widgets. Results under "Watch list".
- Lesson pointers checked against the course maps: validation lessons 5, 7 and 10 and "Trying too many models"; stat-learning lessons 12 and 14 and "Probabilities you can trust"; limits-thm lesson 12; Trees and Ensembles lessons 4 and 7; conditional "Bayes on a trading signal"; testing "Is this Sharpe ratio real?" (seed 77, 1.12); micro "Slippage and market impact"; the Momentum project; backtest and alpha. All point where they say.

## Findings

Pattern: `N. file | JSON path | severity, tag | problem | evidence and basis | exact fix`.

### Wrong

1. `l6-fractional-differencing.json` | `screens[10].canvas.params.rows[3]`, with `screens[10].widget.options[0].text` | wrong, serious | The table says the ratio "Price over 200-day mean − 1" passes the lesson's VR rule. It fails it, badly. The row is the evidence for the screen's key, that a ratio to a long average does the same job. | Script: on the lesson's seeded series the ratio's VR is 1.094 against the cutoff 0.2; over 200 simulated walks its mean VR is 1.00 and none passes. Its correlation with the level is 0.420, against 0.864 for d = 0.4 (0.70 with the d = 0.4 series). The ratio is in fact stationary (a fixed function of the last 200 returns), which is finding 16. | Row: `["Price over 200-day mean − 1", "0.420", "no (VR 1.09)"]`. Key option text: "A ratio to a long moving average is simpler and keeps part of the same memory, with no $d$ or threshold to choose". Add to `explain.text` in place of its second sentence: "A ratio to a 200-day mean gives a tree part of the same 'stretched or cheap' signal, and it is stationary although it fails our VR rule." The screen needs the rewrite proposed under finding 16.

2. `homework-3.json` | `items[7].widget.model` ("What failed") | wrong, serious | "Daily P&L is autocorrelated because positions average 10 days of bets. So the daily $n$ of 271 flatters even this DSR." Persistent positions do not make daily P&L persistent when the returns are close to unpredictable. | Script, 60 seeds of the l12 study: lag-1 autocorrelation of positions 0.95, of daily net P&L +0.016 (se 0.010); summed over lags 1 to 10, +0.076, a variance inflation of 1.15. With the drift switched off and positions as persistent (0.93), lag-1 is +0.001. Derivation: $\text{Cov}(x_t r_t, x_{t+1} r_{t+1}) = E[x_t x_{t+1}]E[r_t r_{t+1}]$ for mean-zero, serially uncorrelated returns. | Replace the two sentences with: "The 271 daily P&L values rest on about 28 independent labels, so the hit rate carries far less evidence than the daily count suggests."

3. `l6-fractional-differencing.json` | `screens[6].explain.text`, `quiz[2].widget.options[1].why` | wrong, minor | "Seed 11 gives a different $d$" and "seed 5 and seed 11 give different answers". Both seeds give 0.4; the screen's own hidden test 7 expects 0.4 for seed 11. | Script: `smallest_d` is 0.4 for seeds 5 and 11; seeds 2, 3, 8 and 9 give 0.35. Seed 11 differs in memory kept, 0.529 against 0.864. | Explain, last sentence: "Seed 2 passes at 0.35, not 0.4: the choice depends on the data, so it is fitted on training data only." Quiz reason: "$d$ depends on the data it is fitted on: seed 5 gives 0.4 and seed 2 gives 0.35."

4. `l10-costs-eat-edges.json` | `screens[4].explain.text` | wrong, minor | "The fastest signal has the best hit rate per day and the worst result after costs." The raw signal does not have the best hit rate. | Script: sign hit rates are raw 52.5%, EMA 3 52.4%, EMA 10 53.9%, EMA 30 52.3%, EMA 100 50.9%. Over 200 other seeds the sign of EMA 10 beats the raw signal on 66%. Smoothing averages the forecast's noise. | Last sentence: "The raw signal is right on 52.5% of days, close to EMA 30's 52.3%, yet at 20 bp one loses heavily and the other survives."

5. `l11-deflated-sharpe.json` | `screens[2].widget.rows[1]` (with `hints[1]`, `hints[2]`, `explain.text`, `explain.canvas.points[1]`) | wrong, minor | The "skewed" strategy has measured skew −1.5 and kurtosis 3. No distribution or sample has that pair. | Pearson's inequality: kurtosis ≥ skew² + 1, here 3.25. Every other skew and kurtosis pair in level 3 satisfies it (script). | Use skew −1: row `["skewed", "−1", "3", 0.1510]`; hint 2: "Skewed: the top is $1 - (-1)(0.3) + 0.5 \times 0.09 = 1.345$."; hint 3: "... skewed $\sqrt{1.345/59} = 0.1510$; ..."; explain: "Negative skew adds 13% to the standard error and kurtosis 12 adds 9%."; explain point `{"id":"skw","x":-1,"y":0.1510}`. Basis: $\sqrt{1.345/59} = 0.15099$, and $0.1510/0.1331 = 1.134$.

6. `l11-deflated-sharpe.json` | `screens[1].widget.wrong[0]` and `screens[1].feedback.byKey.annual` | wrong, minor | The line says "You used the annual Sharpe 1.5", but the slip value 0.5791 is not what that mistake gives. | Putting 1.5 in the formula gives $\sqrt{(1 + 0.5 \times 2.25)/755} = 0.0531$. The value 0.5791 is the right daily error times $\sqrt{252}$. A learner who makes the named mistake gets the generic line. | `"value": 0.0531, "tol": {"abs": 0.0003}`; the line stays.

7. `l9-probability-to-position.json` | `screens[7].widget.options[3]` | wrong, minor | Option "About −5% per bet", reason "You took the loss side alone". The loss side alone is not −5%. | $0.45\ln 0.8 = -10.0\%$ and $\ln 0.8 = -22.3\%$. No part of the sum gives −5%. | Text: "About −10% per bet". Reason: "You took the loss side alone, $0.45\ln 0.8$. Wins and losses nearly cancel: growth is about −0.01%."

8. `l8-hidden-look-ahead.json` | `screens[0].feedback.byKey.end` | wrong, minor | "Day 23 is when the centred window holds three £110 days." On day 23 it holds five. | Window days 21 to 25 are all £110 (script); three £110 days is day 21. | "Day 23 is when the centred line reaches £110: its window, days 21 to 25, is all £110. It first rises earlier."

9. `l6-fractional-differencing.json` | `screens[5].widget.wrong[0].region` and `screens[5].feedback.byKey.habit` | wrong, minor | The marker snaps to 0.05. The "habit" region, 0.93 to 1.05, also takes d = 0.95, where the caption shows correlation 0.120 while the line says "You went to $d = 1$ ... its correlation with the level is 0.036". | Canvas `snap: 0.05`; `corr[19] = 0.12` (script). | `habit` region `"x": [0.98, 1.05]`; `later` region `"x": [0.43, 0.97]`. The "later" line is true at 0.95.

10. `l2-triple-barrier.json` | `screens[6].explain.text` | wrong, minor | "a real stop order would have filled near £97.00 during day 3." The prose gives the order within the day: the price "spikes to £103.60, slumps to £96.50". A resting profit order at £103.00 fills first. | The screen's own prose and candle. | "The close-only rule misses intraday touches: here the spike to £103.60 would have filled a resting profit order at £103.00. With highs and lows alone, this day touches both barriers and we cannot tell which came first. Our convention then counts the stop, $-1$: the cautious reading."

11. `l7-ranking-across-stocks.json` | `screens[2].explain.text` | wrong, minor | "Birch was best yesterday and fourth today." Birch is third today. | Returns +4.5 (Fern), +3.1 (Dune), +2.4 (Birch). Its rank from the bottom is 4, which is where "fourth" came from. | "Birch was best yesterday and third today."

12. `l6-fractional-differencing.json` | `screens[10].explain.text` | wrong, minor | "the 1,000-day warm-up". The lesson's feature (d = 0.4, threshold $10^{-4}$) has a 282-day window. | Screen 4's table and script: 282 weights, 281 days without a value. No setting in the lesson gives 1,000. | "Each extra choice ($d$, threshold, test, the 281-day warm-up) is one more thing to fit and defend."

13. `l4-overlapping-labels.json` | `screens[8].prose` | wrong, minor | "B covers only day 0 ... Each is a touch on the next close." Under this lesson's rule (entry day to first-touch day, both included) a touch on the next close covers two days. | Screen 2 prose and `label_windows` (`ends = s + d`, d ≥ 1). The key 0.85 is right for the windows as drawn. | Delete the sentence "Each is a touch on the next close."

14. `l3-meta-labelling.json` | `quiz[2].prose` | wrong, minor | "about 35% of its calls reach the profit barrier". | Script: half the share of entries that touch either barrier is 35.86%. | "about 36%".

15. `homework-2.json` | `items[7].feedback.byKey.test-7` (and `test-9`, `test-10`, `test-12`) | wrong, minor (session 14 ruling) | The test-7 line teaches "Ties take the average of the ranks they cover". That mistake first fails test 2, so its maker never reads this line. Lines 9, 10 and 12 were reached by none of my 24 wrong programs (`unverified`). | Page grader: ties by `min`, `first`, `dense` and a unique-value count all first fail test 2. The program that first fails test 7 scales by the lowest and highest rank present. Look-ahead by `shift(-k)`, a whole-panel rank and a per-stock demean first fail tests 1, 1 and 2; a 0-to-1 scale fails test 1. Lines 2, 3, 4, 5, 6, 8, 11, 13 and 14 are each reached by the mistake they name. | test-7: "Test 7 gives D the same closes as A, so two pairs tie on one date. Average each pair's ranks, then scale by rank 1 and rank $n_t$, not by the lowest and highest rank present." Lines 9, 10 and 12 describe their tests truly; record `mutants` for this widget so `feedback-unreachable` can run (inbox).

### Imprecise and misleading

16. `l6-fractional-differencing.json` | `screens[5].prose`, `screens[5].explain.text`, `screens[0].explain.text`, `screens[10].widget.options[2].why`, `summary.ideas[2]` | imprecise, serious | "We need a stationarity score. The variance ratio ..." and "stationarity rises as $d$ grows". VR below 0.2 measures how walk-like a series is over 20 days. It is not a stationarity test, in either direction, and the fixed-window $d = 0.4$ series is not stationary. | Simulation: the $d = 0.4$ fixed-window series of a pure random walk passes VR < 0.2 on 96% of walks, yet its variance across 300 walks grows from 0.00094 at its first value to 0.00196 at day 1,500 and 0.00521 at day 6,000. The 282 kept weights sum to 0.070, not 0, so 7% of the level and of its drift stay (a unit root with a small loading). The ratio to a 200-day mean is stationary (variance 0.0099 and 0.0104 at days 400 and 1,400) and passes on 0% of walks. Theory: $(1-B)^{0.4}$ applied to an I(1) series is I(0.6), which is not covariance stationary (Hosking 1981). AFML ch. 5 makes the same loose claim, so this is the source's habit; a learner would still carry away "smallest $d$ that passes = stationary". | Needs more than a sentence; rewrite screens 5 and 10. Prose, screen 5: replace "We need a stationarity score." with "We need a score for how walk-like a series still is." Explain, screen 5: "Memory falls and the series gets less walk-like as $d$ grows, so we take the first $d$ that passes. VR is a rule of thumb for persistence, not a stationarity test: the fixed window leaves 7% of the level in the $d = 0.4$ series. The formal test, ADF, comes in the time-series course." Screen 0 explain: "lines that have lost most of the trend". Screen 10: finding 1.

17. `l3-meta-labelling.json` | `screens[6].prose`, `screens[6].explain.text`, `screens[9].explain.text` | misleading, serious | Screen 6 chooses the threshold by F1 "on the test trades", and screen 9 reports that threshold's precision on the same trades as the filter's lift. That is tuning on the test block, the habit the course forbids elsewhere. | Simulation over 24 seeds of `meta_dataset`: F1 at the test-chosen threshold is on average 0.027 above F1 at a threshold chosen on a validation block (trades 700 to 900); it can never be below. AFML 7.1; ESL 7.2. Here 0.5 is also the default, so the printed figures stand. | Prose, last sentence: "The solid line is F1 on the test trades, shown here to read the trade-off." Explain: "F1 is highest at 0.5, 0.625. A desk paying costs per trade may still prefer 0.6: 192 trades at 68% precision, not 306 at 55%. In a study the threshold is chosen on validation trades inside the training block, then scored once on the test trades."

18. `review-2.json` | `items[3].prose`, `items[3].explain.text` | misleading, minor | "The backtest is far better than live trading. Tap the step that leaks." The scaler fitted on 2015 to 2023 is the only step that uses later data, so the key holds. But the next step ranks within each date, which removes any common shift and scale, so this scaler cannot change the backtest at all. | Script: ranks by date after a full-sample `StandardScaler` and after a training-only one are identical. | Prose: "A pipeline, top to bottom. One step uses data from after its row's date." Explain: "Fitting the scaler on all years is validation lesson 10's leak inside a feature pipeline. Fit it on the training rows, then apply it to the test rows. Here the rank that follows removes any shift and scale, so the habit is wrong even though this backtest would not change."

19. `l11-deflated-sharpe.json` | `screens[1].explain.text`, `screens[4].prose`; `l12-end-to-end.json` | `screens[4].explain.text` | imprecise, minor | The PSR is called "the probability that the true Sharpe beats a benchmark", the DSR "the chance that the reported Sharpe beats the best that noise would show", and a DSR of 0.41 "about as likely luck as not". $\Phi(z)$ is one minus a one-sided p-value under $SR = SR^*$, not a posterior probability. | Casella and Berger 8.3.4 (p-values). The wording is Bailey and López de Prado's own (2012), so it is the practitioner reading; the caveat should be said once. | l11 screen 1: "That is the **probabilistic Sharpe ratio** (PSR): the confidence, one minus a one-sided p-value, that the true Sharpe beats a benchmark, here 0," (formula unchanged). l11 screen 4: "It is the confidence that the reported Sharpe is more than the best that noise would show." l12 screen 4: "A DSR of 0.41 means the Sharpe is below what the better of two noise trials is expected to show."

20. `l11-deflated-sharpe.json` | `screens[6].explain.text`, `summary.ideas[2]` | imprecise, minor | "$N$ is every configuration tried". The $E[\max]$ formula is for $N$ independent trials; lookbacks and filters of one signal are far from independent. The raw count is the cautious choice, and the lesson should say so. | Bailey and López de Prado (2014) section 3; AFML 14 estimates an effective number by clustering. Simulation: 60 configurations sharing 90% of their noise have a mean best of 0.72 sd, against 2.35 for 60 independent ones. | Summary idea 3: "$N$ counts every configuration tried on the data (the cautious count: near-copies add less than independent trials), and $n$ is the effective number of independent observations."

21. `homework-3.json` | `items[7].widget.model` ("Next") and `items[7].widget.rubric[5].text` | imprecise, minor | "test it, unchanged, on a new seed or a later period, counted as trial 3". A frozen rule run once on new data is not another configuration tried on the same data. `review-3` r-dsr-up says the same step adds "no new trials". | Bailey and López de Prado (2014): $N$ counts trials on the sample that selects. | Model: "Fix the rule now and test it, unchanged, on a new seed or a later period, logged as a confirmation run." Rubric: "Next steps framed as a fixed test on new data, recorded in the trial log as a confirmation run".

22. `l7-ranking-across-stocks.json` | `screens[10].explain.text` | imprecise, minor | "always holds about 50 longs and 50 shorts, so its market exposure stays near zero." Equal counts give pound neutrality, not zero beta. | Simulation: the top decile's beta minus the bottom decile's is +0.16 after an up year and −0.11 after a down year. Daniel and Moskowitz (2016), "Momentum crashes". | First sentence: "A rank-based book always holds about 50 longs and 50 shorts, so its pound exposure stays near zero, though its beta can still drift."

23. `l8-hidden-look-ahead.json` | `screens[8].explain.text` | misleading, minor | "Seed 7's edge over a coin grows from 4.2 to 16.2 percentage points." The honest 4.2 points read as the weak real momentum. They are mostly luck. | Script: over 300 other seeds the honest hit rate averages 50.4% (sd 1.8); seed 7 scores 53.7% honest with phi = 0. | "The leaky feature contains one fifth of the return it predicts, so it agrees in sign far more often: 66.2% against 54.2% on seed 7. Most of that honest 54.2% is luck: across other seeds it averages 50.4%. With no momentum at all (phi = 0) the leaky version still scores 65.9%, from nothing."

24. `homework-1.json` | `items[5].explain.text`, `items[5].widget.options[1].why` | imprecise, minor | "which says nothing about a short reaching its own barrier" and "$1 - p$ includes stops and time-outs of the long, not a short's profit". With symmetric barriers the long's stop is the short's profit barrier, so $P(\text{short pays}) = 1 - p - P(\text{time-out})$. | Derivation from lesson 2's barriers. The key (skip, do not reverse) holds: the secondary was never trained or scored on that split. | Explain: "The secondary learned \"does this long reach its profit barrier first\". A low $p$ means a likely stop or time-out, and the model never learned to tell those two apart, so it cannot back a short. The honest action is no trade." Reason: "The secondary never modelled direction. $1 - p$ lumps the long's stops with its time-outs, and a time-out pays a short nothing."

25. `l2-triple-barrier.json` | `screens[4].explain.text`, `screens[8].explain.text` | imprecise, minor | "two days' worth of noise" for $2\sigma$ and "Moving three days' noise in two days" for $3\sigma$. Noise over two days is $\sqrt2\sigma$; the lesson's own quiz uses $\sqrt{10}$ for ten days. | Lesson 1 screen 6 ($\sigma\sqrt h$). | Screen 4: "Both trades need the same move, two daily standard deviations, to touch a barrier." Screen 8: "Moving three daily standard deviations in two days is rare, so the label says \"nothing happened\" almost always."

26. `l2-triple-barrier.json` | `quiz[2].explain.text` | imprecise, minor | "days 51 to 54 ... That span ... is the label's window. Lesson 4 uses these spans". Lesson 4, homework-1 and problems-1 count the window from the entry day (50 to 54); homework-3 h-study counts i+1 to i+h again. The convention changes without a word. | l4 screen 2 prose; AFML 4.3 counts t0 to t1 inclusive. | "The trade was open for 4 closes after entry: days 51 to 54. Lesson 4 counts the window from the entry day, 50 to 54, since day 50's close sets the barriers. That span, not the full limit, is the label's window."

27. `l10-costs-eat-edges.json` | `screens[5].feedback.correct`, `screens[5].explain.text` | imprecise, minor | "Above £800k a trade loses money however good the signal" and "That is the signal's capacity: past it, more money makes less". The £800k belongs to this trade's 8 bp; and more money makes less from the peak, £356k. | Zero profit at $Q = V(a/\sigma)^2$, which grows with the square of the edge $a$. | Feedback: "Above £800k this trade loses money: impact takes more than its 8 bp of edge." Explain: "Impact grows with $\sqrt Q$, so the profit $Q(0.0008 - 0.02\sqrt{Q/V})$ peaks at about £356k and reaches zero at £800k. Past the peak more money makes less, and past £800k it loses: that limit is the signal's **capacity**."

28. `l9-probability-to-position.json` | `screens[3].explain.text` | imprecise, minor | "Kelly is $2p - 1$, which sits above the AFML curve for most $p$." It is above on exactly half of $0 < p < 1$. | Script: above for $0.5 < p < 0.882$ and for $p < 0.118$; the larger bet in size for $0.118 < p < 0.882$. | "At even odds, $b = 1$, Kelly is $2p - 1$, a larger bet than the AFML curve for $p$ between about 0.12 and 0.88."

29. `l5-features-that-do-not-drift.json` | `screens[4].explain.text` | imprecise, minor | "`rolling(w)` leaves NaN until it has $w$ values, which keeps day $t$ from borrowing later days." The trailing window does that, not the NaN: a centred window also leaves NaN and reads the future. | Script (centred rolling mean: 2 NaN, and an earlier value moves when the last one changes). | "`rolling(w)` is trailing, so day $t$ never borrows later days, and it leaves NaN until it has $w$ values."

30. `l12-end-to-end.json` | `screens[0].widget.lines[8]`, `lines[9]` and the order key | imprecise, minor | The key puts "Subtract costs" before "Run the walk-forward P&L". Costs are subtracted from that P&L; the code on screen 3 computes gross first. A learner who orders them that way is marked wrong. | Screen 3 solution (`gross`, then `net`). | Line `cost`: "Fix the cost levels to charge, before any P&L is seen". Line `wf`: "Run the walk-forward P&L at those costs and deflate its Sharpe by the trial count".

31. `problems-2.json` | `items[0].parts[3].explain.text` (and `feedback.byKey.return`) | imprecise, minor | "The weights sum to 0.474, so the value keeps about half the level: that is the memory $d = 0.35$ keeps." The 0.474 comes from cutting after four weights. | Script: with the lesson's threshold the kept weights sum to 0.095; the full series sums to 0. | Explain, second sentence: "The weights sum to 0.474 because the hand cut stops after four; the lesson's finer threshold leaves 0.095." Line: "... At $d = 0.35$ these four weights add to 0.474, not 0, so part of the level stays."

32. `l8-hidden-look-ahead.json` | `screens[4].prose` | imprecise, minor | "`'forward'` takes the next one after, which is the future." pandas takes the first row at or after; the quiz explain says so. | pandas `merge_asof` documentation. | "`'forward'` takes the first one at or after, which for any later row is the future."

33. `l8-hidden-look-ahead.json` | `screens[10].prose` | imprecise, minor | "Many published 'earnings surprise' strategies looked brilliant because ..." is a historical claim with no source. | The documented case is look-ahead in early Compustat studies (Banz and Breen 1986). | "Backtests of 'earnings surprise' strategies look brilliant when they use the reported quarter's figures from the quarter end."

34. `l4-overlapping-labels.json` | `screens[7].widget.options[0].text` | imprecise, minor | "so the trees look more different and more certain than the data allow". Redundant draws make the trees more alike, and the out-of-bag score too high. | AFML 4.5 and 6.3. | "Its samples are full of near-copies, so the trees are more alike, and their out-of-bag scores more flattering, than the data allow".

35. `l11-deflated-sharpe.json` | `quiz[2].explain.text` | imprecise, minor | "With too little data, nothing is significant." | A monthly Sharpe of 0.6 over the same 12 months gives PSR 0.96. | "With 12 observations even a Sharpe of 1.73 a year is not significant."

36. `problems-1.json` | `items[3].parts[4].explain.text` | imprecise, minor | The $t$ statistic of the edge over always saying $+1$ divides by the hit rate's own standard error. The edge is a paired difference on the same rows. | Its variance is (share of rows where model and baseline disagree, minus $0.035^2$) over $n$, which can be above or below $p(1-p)/n$. The verdict (well inside luck) is safe here. | Add as third sentence: "The hit rate's error is a rough gauge here: the exact test pairs model and baseline row by row."

### Unverified

37. `homework-3.json` | `items[3].widget.wrong[1]` (`bonf`, 0.95) | unverified, minor | The slip has no feedback line and I could not derive 0.95 from the item's data; it grades wrong and shows the generic line. | The answer is 0.945 ± 0.002, so 0.95 is not accepted. | Remove the slip, or add `"bonf": "That is the 0.95 bar, not this study's DSR. The DSR here is 0.945, just under it."`

## Watch list

- Slips recomputed from the mistake each line names: 107 numeric slips and 5 set slips. One fails (finding 6); one option value fails (finding 7); one region fails (finding 9). `l4` `screens[4]` slip `inv` 6048 is the unrounded 971/0.16056; the printed 0.1606 gives 6046, inside its ±10 band.
- Keys, accept figures and printed figures: 170 key checks, all right. Printed figures false at their precision: findings 8, 11, 12, 14.
- Canvas hints against snapped positions: lesson 6 screen 5 (finding 9). Lesson 2 screens 1 and 3 and lesson 9 screens 1 to 3 quote captions that the sliders' steps do render.
- Code widgets, page grader, 117 programs:
  - Look-ahead, leakage and in-sample training, all rejected (30 programs): volatility or signal windows reaching t+1 (l1, l2, l3, homework-1), centred and full-sample windows (l5, homework-2), a rank grouped by stock (l7, homework-2), bfill, forward, nearest and quarter-end joins (l8, homework-2), a scaler fitted on train plus test (l3), no purge, training on the test block and a centred position average (l12, homework-3), a position taken from the next probability (homework-3).
  - `feedback.byKey.test-N` lines exist only in homework-2 `items[7]`: finding 15. No `byKey.error` line exists in the course.
  - Wrong programs that pass every hidden test (4 of 111): l3 `screens[3]` with `>=` (a tie goes long; the prose says "above"); l6 `screens[6]` with `<= cutoff` (its generic line asks for a strict `<`); l12 `screens[3]` with no cost on the entry (the first position rounds to 0); l1 `screens[7]` with an inclusive bar. None teaches a wrong method; three are inbox bullets.
  - Correct alternatives: the log-ratio label (l1) passes. A training-only scaler before the default logistic (l3 `screens[8]`) fails test 3, and log barriers (l2 `screens[7]`) fail test 5; both prompts fix the method, so neither is a finding.
- Lesson pointers: all 19 checked against the level maps and lesson names; none is wrong.
- Hypotheses and conventions: simple against log returns is said where it matters (l1 screens 2 and 7, `rolling_vol`); sample sd (ddof = 1) is said in l1, l5, l7 and l10; 252 days in l10 and l11; full against excess kurtosis in l11 screen 8. The time-out label 0 and the stop-first rule for a double touch are stated as course conventions (AFML labels a time-out by the sign of its return). The window convention changes between lessons (finding 26).

## Checked and left alone

- Lesson 4's "effective n = sum of average uniqueness" for a hit rate's standard error is not in AFML, which uses uniqueness for weights and bootstraps. I simulated it: in the lesson's setting the uniqueness se equals the true sd of the weighted hit rate to two places. For fixed-horizon sign labels the true inflation is about 0.73h rather than h (arcsine law), so the method is a little cautious there. Left as correct.
- Lesson 3's meta-label gives a time-out 0; AFML's `getBins` gives it 1 if its return is positive. The lesson states its convention on screens 0 and 2.
- Lesson 1 screen 5's "typical five-day move" (1.24%, 4.55%) is $\sqrt5$ times each half's daily sd, not the sample sd of the overlapping five-day returns (3.9% in the wild half). Fair for "typical".
- Lesson 2 screen 5's "about 5.6 days each": 5.59 and 5.70.
- Lesson 11 screen 3: "about 1% high" is true of the N = 100 case it cites; at N = 10 the formula is 2.4% high.
- Lesson 12 screen 3 picks the better of two models on the test blocks. The DSR with N = 2 is the stated correction, so the selection is counted.
- Lesson 5's definition of stationary (mean and spread roughly constant) leaves out the autocovariance condition. It is the working definition for a feature screen and the time-series course gives the full one.

## Overlap with earlier reads

Read after the blind commit `e5f0816`: `docs/reviews/review-2.1.md` (the four 2.1 courses, with its fix pass), `docs/reviews/review-problems-fin-ml-1-3.md` (the three problem sets, with its fix pass), `docs/reviews/review-holes-1.6-2.1.md` (it does not cover fin-ml) and the author reports `docs/reports/fin-ml-1.md` to `fin-ml-3.md`. No earlier concept audit of fin-ml exists.

Conceptual and number findings on fin-ml files (style, layout, reuse and id-naming findings left out):

| | count |
|---|---|
| found by this audit only | 37 |
| found by an earlier review only | 17 (10 in `review-2.1`, 7 in `review-problems-fin-ml-1-3`) |
| found by both | 0 |

All 17 earlier findings were fixed before the commit I read, and each fix holds: I recomputed the lines they touched (l9 `q-round` 0.195 and 0.212, l11 `q-short` 0.32 and 1.56, `nosr` and `signflip`, l8 "27 weekdays" and the `shift(-1)` wording, l10's note on `turnover` and the entry, l12 "−1.76499…", homework-2 "9 future days", and the problem-set slips and bands). So the zero overlap says the earlier fixes are sound, not that the reads disagree. All 15 `wrong` findings here (16 ledger rows) are new to every earlier read. Three of them contradict a line of the author reports or of the file itself: `fin-ml-2.md` records "Seed 11: passes at a different d (tested)" while the lesson's hidden test expects 0.4 (finding 3); the VR rule is recorded there as "the stationarity rule" (finding 16); no report recomputes the ratio row of l6 screen 10 (finding 1).

## Changes after the blind commit

None to the ledger, the findings or the script. This section, the overlap table and the inbox bullets were added.

## Gates

- `node tools/validate.mjs`: 0 errors, 6,441 warnings (repo-wide); `content/manifest.json` unchanged.
- `node tools/run-number-scripts.mjs --only fin-ml` with the venv Python: 3 of 507 scripts, 3 passed.
- `node tools/grade-all.mjs --file <path> --code --local-cdn <pkgs>` on all 21 files: 0 failures each (46 Python code widgets: solution passes, examples pass, starter fails).
- `docs/reports/fin-ml-L1-3-concepts.py`: 364 checks, exit 1, 15 failing (findings 1 to 14).
- No playthrough (content unchanged).

## Fix pass

Fixer: Opus, audit session 14, round 1, branch `fix14-fin-ml-1-3` from `fc5c394`. Each basis below is my own run or derivation; scratch scripts in the session scratchpad `fin-ml-1-3-fix/`.

1. fixed | My run on seed 5: the ratio to the 200-day mean has VR 1.094 and correlation 0.420 with the level (0.700 with the $d = 0.4$ series). Row now `0.420`, `no (VR 1.09)`; key option "keeps part of the same memory"; explain and feedback say "part of", and that the ratio is stationary although it fails the rule (a function of the last 199 returns).
2. fixed differently | 30 seeds of the l12 pipeline: position lag-1 autocorrelation 0.95, daily net P&L lag-1 +0.014 (se 0.018), seed 11 −0.034; $\text{Cov}(x_t r_t, x_{t+1} r_{t+1}) = E[x_t x_{t+1}]E[r_t r_{t+1}]$ for serially uncorrelated returns. I deleted the two sentences instead of the auditor's replacement, which repeats the sentence before it (28 independent labels).
3. fixed | My run: `smallest_d` gives 0.4 for seeds 5 and 11 and 0.35 for seeds 2, 3, 8 and 9. Explain and quiz reason now name seed 2.
4. fixed | Hit rates from the concepts script (raw 52.5%, EMA 30 52.3%, EMA 10 53.9%) and the screen's bars at 20 bp (raw −1.77, EMA 30 0.53). The sentence names which one loses.
5. fixed | Pearson's inequality, kurtosis ≥ skew² + 1. Skew −1 with kurtosis 3: $\sqrt{1.345/59} = 0.15099$, and $0.1510/0.1331 = 1.134$, so 13%. **Graded key changed**: `rows[1][3]` 0.1592 to 0.1510 (tolerance unchanged); hints, explain and canvas point updated. Not changed: hidden test `sharpe_se(0.3, 60, -1.5, 3)` in the same lesson (existing tests are never changed; it tests the formula, not a distribution) and the $\gamma_4 = 3$ curve drawn to skew −2.
6. fixed | 1.5 in the formula gives $\sqrt{2.125/755} = 0.05305$. **Slip changed**: `annual` 0.5791 ± 0.003 to 0.0531 ± 0.0003; it does not reach the key 0.0365 or `nosr` 0.0364.
7. fixed | $0.45\ln 0.8 = -0.1004$; total growth $0.55\ln 1.2 + 0.45\ln 0.8 = -0.00014$. Option "About −10% per bet".
8. fixed | News on day 21, so the centred window of day 23, days 21 to 25, is all £110; day 21's window holds three.
9. fixed | Marker snaps to 0.05 and my run gives correlation 0.120 at 0.95. Regions: `habit` [0.98, 1.05], `later` [0.43, 0.97].
10. fixed | The prose orders the day: spike to £103.60, then slump. A resting order at £103.00 fills first.
11. fixed | Returns +4.5 (Fern), +3.1 (Dune), +2.4 (Birch): third.
12. fixed | My run: 282 weights at $d = 0.4$, threshold $10^{-4}$, so 281 warm-up days.
13. fixed | Lesson 4 counts entry day to touch day, both included, so a next-close touch covers two days. Sentence deleted; key 0.85 is for the windows as drawn.
14. fixed | Concepts script: half the share of entries that touch either barrier, 35.86%. "about 36%".
15. fixed | Page grader: `test-7` re-routed to the program that scales by the lowest and highest rank present (it first fails test 7); `test-9` re-routed to the program that drops a date with no closes (pivot with `dropna(how="all")`, first fails test 9). No wrong program I tried first fails test 10 or 12 (winsorising by full-sample percentiles passes all, as it leaves ranks unchanged), so both lines are removed and the generic line shows. 12 `mutants` added, each first failing its test: 1 `shift(-k)`, 2 `method="min"`, 3 `pct_change`, 4 dropped NaN closes, 5 `shift(1)`, 6 no sort, 7 min-max scale, 8 lone share NaN, 9 dropped date, 11 calendar days, 13 date order, 14 business days. Number script `docs/reports/fin-ml-2-perf-numbers.py` updated for the two removed lines.
16. fixed | My run: the kept weights at $d = 0.4$ sum to 0.0704, so 7% of the level stays; across 300 pure walks the $d = 0.4$ series has variance 0.00074 at day 282, 0.00193 at day 1,500 and 0.00531 at day 6,000 (Hosking 1981: I(1) differenced by 0.4 is I(0.6)). Rewritten: `objectives[1]`, screen 0 explain, screen 5 prose and explain, screen 10 distractor `nonstat` (it read "is not stationary", which is true; now "fails the VR rule"), `summary.ideas[2]`. Screens 6 to 9 and the quizzes needed no change.
17. fixed | F1 at the threshold picked on the test trades is the maximum over thresholds on those trades, so it can never be below a pre-chosen threshold's (ESL 7.2). Screen 6 prose and explain say the chart is for reading the trade-off and the threshold is chosen on validation trades; screen 9 prose and explain call 0.5 the default, fixed before the test. Printed figures unchanged (0.5 is the default).
18. fixed | `StandardScaler` on one feature is an increasing affine map shared by all rows, so ranks within a date do not move. Prose and explain as proposed.
19. fixed | $\Phi((SR - SR^*)/\hat\sigma)$ is one minus the one-sided p-value under $SR = SR^*$; DSR below 0.5 holds exactly when $SR < E[\max]$. l11 screens 1 and 4, l12 screen 4.
20. fixed | The $E[\max]$ formula assumes independent trials (Bailey and López de Prado 2014, section 3). Summary idea 3 as proposed; screen 6 explain says the raw count is the cautious choice.
21. fixed | $N$ counts trials on the sample that selects; a frozen rule on new data is a confirmation. Model and rubric[5].
22. fixed | Equal counts and weights give pound neutrality; the book's beta is the long side's average beta minus the short side's.
23. fixed | My run, seeds 100 to 399: honest hit rate mean 50.43% (sd 1.76); seed 7 gives 54.2% and 66.2%, and 65.9% leaky at phi = 0.
24. fixed | With lesson 2's symmetric barriers the long's stop is the short's profit barrier, so $P(\text{short pays}) = 1 - p - P(\text{time-out})$. Explain and reason as proposed, the reason worded "never reaches a short's profit barrier".
25. fixed | Noise over $h$ days is $\sigma\sqrt h$ (lesson 1 screen 6); $k\sigma$ is $k$ daily standard deviations.
26. fixed differently | Lesson 4 screen 2 counts the window from the entry day. My wording avoids the auditor's "That span" after two spans: "Lesson 4 counts the label's window from the entry day, days 50 to 54, since day 50's close sets the barriers."
27. fixed | Zero at $Q = V(a/\sigma)^2 = 500\text{m} \times 0.0016 = £800$k; peak where $\sqrt{Q/V} = a/(1.5\sigma)$, $Q = £355.6$k.
28. fixed | Sweep of $p$: $|2p - 1|$ exceeds $|2\Phi(z) - 1|$ for $0.118 \le p < 0.883$.
29. fixed | A centred rolling mean also leaves NaN and reads the future; the trailing window is what prevents it.
30. fixed | Screen 3 computes `gross` then `net`. Line texts changed so costs are fixed before the P&L is run; **order key unchanged**.
31. fixed differently | My run: `ffd_weights(0.35, 1e-4)` keeps 332 weights summing to 0.0947; the four hand weights sum to 0.47369; the full series sums to $(1 - 1)^{0.35} = 0$. Wording mine: "only because the hand cut stops after four".
32. fixed differently | pandas `merge_asof`: forward picks the first right row whose key is at or after the left key. Wording: "takes the first right row at or after, so it can reach into the future".
33. fixed | The sentence now states the mechanism, with no historical claim.
34. fixed | AFML 4.5 and 6.3: redundant draws make bagged trees alike and out-of-bag scores inflated.
35. fixed | Monthly 0.6 over 12 months: $\sqrt{1.18/11} = 0.3275$, $z = 1.83$, PSR 0.966, so "nothing is significant" is false.
36. fixed | The difference of two indicators on the same rows has variance (share of rows where they disagree minus edge²)/$n$.
37. fixed | No derivation gives 0.95 (Bonferroni threshold 0.764, first term of $E[\max]$ only 0.967, $N = 24$ 0.947, $N = 20$ 0.955; the key is 0.9447). **Slip removed**: `bonf`; 0.95 still grades wrong with the generic line.

Hidden tests added under the session AJ rule, each with a `mutants` entry; model passes, starter fails, the named wrong program fails the new test first (page grader, Pyodide):
- l1 `screens[7]` test 7: moves exactly on the bar ($-0.02, 0, 0.02$ then $\pm 0.02$, $h = 1$, $k = 1$, $\sigma = 0.02$ exactly) expect `[[0], [0]]`; the inclusive bar gives `[[1], [-1]]`.
- l3 `screens[3]` test 7: `[10, 10, 10, 10, 11, 9]`, fast 2, slow 4, expect `[-1, 1, -1]`; `>=` gives `[1, 1, 1]`.
- l6 `screens[6]` test 9: `stat_fn = round(vr, 3)` with cutoff 0.224 (the VR at 0.35) expect 0.4; `<=` gives 0.35.
- l12 `screens[3]` test 9: `_run(10)['net_sharpe']` expect 1.7542; seed 10 is the only one of 1 to 40 whose first position is not 0, and no entry cost gives 1.755.
`how` texts state the new counts.

Also from the validator: l11 `screens[1].hints[1]` "= 1.00446" to "= 1.0045" (1.004465 from 0.0945, 1.004464 from 0.094491) and `screens[5].widget.accept` "0.975" to "0.97" ($1.46/1.5 = 0.973$). False positives: `float-example` on l8 `screens[3]` (1.2) and homework-2 `items[1]` ([1.35, 0.8]): the solutions pass stored values through a join, so they return those floats exactly.

### Fix pass gates

- `node tools/validate.mjs`: 0 errors, 6,447 warnings (repo-wide); the `shown-arithmetic` and `float-example` lines for fin-ml are the two false positives named above.
- `docs/reports/fin-ml-L1-3-concepts.py`: 364 checks, 0 failed, exit 0 (script unchanged).
- `node tools/run-number-scripts.mjs --only fin-ml` with the venv Python: 3 of 507 scripts, 3 passed (after the `fin-ml-2-perf-numbers.py` change in finding 15).
- `python3 docs/reviews/voice-scan.py 35` on the 18 changed files: 0 over 35 words, 0 explanations over three sentences.
- `node tools/grade-all.mjs --code --file <path> --local-cdn <pkgs>` on all 18 changed files: 0 failures each; the 16 new mutants each first fail their named test under Pyodide.
- `node tools/playthrough.mjs` with `--local-cdn <pkgs>`: the 12 lessons, homework-1 to homework-3, review-2, problems-1 and problems-2, desktop and `--mobile`: all passed.
