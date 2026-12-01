# Claim ledger: alpha L1 to L3, audit round 2 (blind)

One row per graded key, slip, accept line, option, why, hint, feedback line, explain, summary line, code claim and model answer of the 18 files.
Verdicts: correct, wrong, imprecise, misleading, unverified. Rows marked [round 1 fix text] were written or changed by the round 1 fix (`45832e0..246dcee`).
Bases name a source with its chapter, a derivation, or a check of `docs/reports/alpha-L1-3-concepts-r2.py` (part A recomputation, part B Monte Carlo on fresh seeds, part C replay under Pyodide).

Basis tags:

- [CLM] Campbell, Lo and MacKinlay ch. 1.4 (simple returns compound over time and average across assets; log returns add over time)
- [DECAY] IC_h of a persistent or AR(1) edge against an h-day return (derivation: covariance grows like h or (1 - phi^h), noise like sqrt h); Grinold and Kahn ch. 13 on information horizon
- [GRADER] replayed under Pyodide through the page grader (grade-all --code): the solution passes, the starter fails, each recorded mutant first fails its named test
- [IC] Spearman rank correlation (Kendall and Gibbons, Rank Correlation Methods, ch. 1); Grinold and Kahn ch. 6 and 10 (IC, fundamental law)
- [MC] Monte Carlo on fresh seeds of make_panel() with the lessons' own solutions (concepts script part B)
- [MIX] correlation of a weighted sum of standardised scores (derivation, l12 s5); Grinold and Kahn ch. 10 on combining signals
- [MOM] Jegadeesh and Titman (1993), J. Finance 48, with the one-month skip of Jegadeesh (1990); telescoping sum of logs (derivation)
- [NORM] cross-sectional rank and z-score algebra (derivation); Grinold and Kahn, Active Portfolio Management, 2nd ed., ch. 10-11 on standardising signals
- [NUM] seeded figure of the lesson's panel, reproduced by the course number scripts (run-number-scripts --only alpha) and, where a signal claim, by the concepts script on seed 2310
- [OLS] least-squares normal equations X'e = 0 (Greene, Econometric Analysis, ch. 3); Grinold and Kahn ch. 3 on factor exposures
- [PANDAS] pandas 2.2 documented behaviour (shift, rolling, rank, stack, corrwith), replayed under Pyodide by grade-all --code
- [PIT] point-in-time rule U_t of l1 s9 applied to the item's rows (derivation); Bali, Engle and Murray, Empirical Asset Pricing, ch. 5 on sample construction
- [RET] holder's wealth identity 1 + R = s (P + D) / P_prev (derivation, l2 s8); Campbell, Lo and MacKinlay, The Econometrics of Financial Markets, ch. 1.4; CRSP data guide on adjusted prices
- [REV] Jegadeesh (1990), J. Finance 45; Lehmann (1990), QJE 105; AR(1) decay phi^k, half-life ln 0.5 / ln phi (derivation)
- [SEL] in-sample selection of a tuning weight: Hastie, Tibshirani and Friedman, The Elements of Statistical Learning, ch. 7.10; Bailey and Lopez de Prado (2014)
- [SORT] portfolio sorts: Fama and French (1992, 1993); Bali, Engle and Murray ch. 5 (breakpoints from each period's cross-section); Sharpe annualised by sqrt(periods), Lo (2002)
- [SURV] survivorship bias: Shumway (1997), The Delisting Bias in CRSP Data, J. Finance 52; Elton, Gruber and Blake (1996); derivation bias = (k/N)|r_D|
- [TSTAT] t of a sample mean under independence (Casella and Berger, Statistical Inference, ch. 5.3); overlap: Hansen and Hodrick (1980), Newey and West (1987)

Rows: 3067. correct 3050, wrong 4, imprecise 13, misleading 0, unverified 0.

| file | JSON path | claim | verdict | basis |
|---|---|---|---|---|
| l1-choosing-a-universe.json | `objectives[0]` | objective Define a stock universe as it was known on each date. | correct | [PIT] |
| l1-choosing-a-universe.json | `objectives[1]` | objective Build the universe from listing and trailing £ volume, with no look-ahead. | correct | [PIT] |
| l1-choosing-a-universe.json | `screens[0].prose` | This course builds a research pipeline, one function per step, run end to end in level 4. On GitHub it becomes a repository with a README, tests an... | correct | [PIT]; look-ahead in the choice of names |
| l1-choosing-a-universe.json | `screens[0].question` | Which universe could a researcher working in January 2019 actually have used? | correct | [PIT]; look-ahead in the choice of names |
| l1-choosing-a-universe.json | `screens[0].widget.options[0].text` | wrong option The 200 largest shares today | correct | [PIT]; look-ahead in the choice of names |
| l1-choosing-a-universe.json | `screens[0].widget.options[0].why` | why You picked today's list. In 2019 nobody knew which shares would be largest in 2024: that list holds the winners of the study period. | correct | [PIT]; look-ahead in the choice of names |
| l1-choosing-a-universe.json | `screens[0].widget.options[1].text` | key option The 200 largest on each date, judged from data known that day | correct | [PIT]; look-ahead in the choice of names |
| l1-choosing-a-universe.json | `screens[0].widget.options[2].text` | wrong option Either: the study only uses past prices | correct | [PIT]; look-ahead in the choice of names |
| l1-choosing-a-universe.json | `screens[0].widget.options[2].why` | why The prices are past, but choosing the names from today's sizes uses the future. The list itself is the leak. | correct | [PIT]; look-ahead in the choice of names |
| l1-choosing-a-universe.json | `screens[0].widget.options[3].text` | wrong option Today's list, after dropping shares that listed after 2019 | correct | [PIT]; look-ahead in the choice of names |
| l1-choosing-a-universe.json | `screens[0].widget.options[3].why` | why You removed the late listings, but the shares that shrank or died before today are still missing. | correct | [PIT]; look-ahead in the choice of names |
| l1-choosing-a-universe.json | `screens[0].hints[0].text` | hint Ask what the researcher could see on her own date. | correct | [PIT]; look-ahead in the choice of names |
| l1-choosing-a-universe.json | `screens[0].hints[1].text` | hint Today's list is a 2024 fact. | correct | [PIT]; look-ahead in the choice of names |
| l1-choosing-a-universe.json | `screens[0].hints[2].text` | hint Only a list rebuilt on each date from that date's data was available to her. | correct | [PIT]; look-ahead in the choice of names |
| l1-choosing-a-universe.json | `screens[0].feedback.correct` | feedback Only a list rebuilt on each date was available then. | correct | [PIT]; look-ahead in the choice of names |
| l1-choosing-a-universe.json | `screens[0].feedback.generic` | feedback Not quite right. Ask which list existed in January 2019. | correct | [PIT]; look-ahead in the choice of names |
| l1-choosing-a-universe.json | `screens[0].feedback.byKey.today` | feedback You picked today's list. It holds shares that became large after 2019, which nobody knew then. | correct | [PIT]; look-ahead in the choice of names |
| l1-choosing-a-universe.json | `screens[0].feedback.byKey.either` | feedback The prices are past, but the choice of names uses today. A share is in today's top 200 partly because it rose. | correct | [PIT]; look-ahead in the choice of names |
| l1-choosing-a-universe.json | `screens[0].feedback.byKey.drop` | feedback You fixed the late listings. The shares that shrank or died before today are still missing. | correct | [PIT]; look-ahead in the choice of names |
| l1-choosing-a-universe.json | `screens[0].explain.text` | explain Today's 200 largest are partly large because they rose from 2019 to 2023. A study on them buys winners chosen with hindsight. The honest study rebu... | correct | [PIT]; look-ahead in the choice of names |
| l1-choosing-a-universe.json | `screens[0].explain.canvas.caption` | explain Step 1 of the pipeline: who is in the study on each date. | correct | [PIT]; look-ahead in the choice of names |
| l1-choosing-a-universe.json | `screens[1].prose` | Our data are `make_panel()`: 200 seeded shares over 1,260 trading days. Some list late and some die. The lines count the shares listed each week, a... | correct | [NUM]; counts 180/160/20 follow from make_panel's 10% late and 10% dead |
| l1-choosing-a-universe.json | `screens[1].question` | On the first day, 2 January 2019, how many of today's 180 shares were not yet listed? | correct | [NUM]; counts 180/160/20 follow from make_panel's 10% late and 10% dead |
| l1-choosing-a-universe.json | `screens[1].canvas.caption` | {{dts[w]}}: {{ls[w]}} listed, {{ms[w]}} of them not in today's list; {{ny[w]}} of today's 180 not yet listed. | correct | [NUM]; counts 180/160/20 follow from make_panel's 10% late and 10% dead |
| l1-choosing-a-universe.json | `screens[1].widget.answer` | key 20 | correct | [NUM]; counts 180/160/20 follow from make_panel's 10% late and 10% dead |
| l1-choosing-a-universe.json | `screens[1].widget.accept` | accept 20: today's list holds 160 of the 180 shares listed on 2 January 2019, plus 20 that listed later. | correct | [NUM]; counts 180/160/20 follow from make_panel's 10% late and 10% dead |
| l1-choosing-a-universe.json | `screens[1].widget.wrong[0]` | slip listed = 180 | correct | [NUM]; counts 180/160/20 follow from make_panel's 10% late and 10% dead |
| l1-choosing-a-universe.json | `screens[1].widget.wrong[1]` | slip held = 160 | correct | [NUM]; counts 180/160/20 follow from make_panel's 10% late and 10% dead |
| l1-choosing-a-universe.json | `screens[1].hints[0].text` | hint Slide to the first week and read the caption. | correct | [NUM]; counts 180/160/20 follow from make_panel's 10% late and 10% dead |
| l1-choosing-a-universe.json | `screens[1].hints[1].text` | hint The second line starts at 160. | correct | [NUM]; counts 180/160/20 follow from make_panel's 10% late and 10% dead |
| l1-choosing-a-universe.json | `screens[1].hints[2].text` | hint 180 − 160 = 20 of today's shares did not exist yet. | correct | [NUM]; counts 180/160/20 follow from make_panel's 10% late and 10% dead |
| l1-choosing-a-universe.json | `screens[1].feedback.correct` | feedback Twenty of today's names could not be bought in January 2019. | correct | [NUM]; counts 180/160/20 follow from make_panel's 10% late and 10% dead |
| l1-choosing-a-universe.json | `screens[1].feedback.generic` | feedback Not quite right. At week 0, compare today's 180 with the 160 of them that were listed. | correct | [NUM]; counts 180/160/20 follow from make_panel's 10% late and 10% dead |
| l1-choosing-a-universe.json | `screens[1].feedback.byKey.listed` | feedback 180 is how many shares were listed that day. The question asks how many of today's names were missing. | correct | [NUM]; counts 180/160/20 follow from make_panel's 10% late and 10% dead |
| l1-choosing-a-universe.json | `screens[1].feedback.byKey.held` | feedback 160 of today's names were listed then. The rest, 20, came later. | correct | [NUM]; counts 180/160/20 follow from make_panel's 10% late and 10% dead |
| l1-choosing-a-universe.json | `screens[1].explain.text` | explain On 2 January 2019 today's list holds only 160 of the 180 listed shares. Twenty shares listed then are missing from it: they die later. Twenty in it... | correct | [NUM]; counts 180/160/20 follow from make_panel's 10% late and 10% dead |
| l1-choosing-a-universe.json | `screens[2].prose` | A **point-in-time** universe uses only data known on its date. The course's rule: on date $t$ a share is in if it is listed on $t$ and its average ... | correct | [PIT]; toy_panel rows recomputed (concepts A) |
| l1-choosing-a-universe.json | `screens[2].question` | Tap every share in the universe on 3 May 2019. | correct | [PIT]; toy_panel rows recomputed (concepts A) |
| l1-choosing-a-universe.json | `screens[2].widget.answer` | key ["r0", "r3", "r4"] | correct | [PIT]; toy_panel rows recomputed (concepts A) |
| l1-choosing-a-universe.json | `screens[2].hints[0].text` | hint Two tests: listed, and 60 days averaging at least £5m. | correct | [PIT]; toy_panel rows recomputed (concepts A) |
| l1-choosing-a-universe.json | `screens[2].hints[1].text` | hint C has traded only 58 days, so it has no 60-day average yet. | correct | [PIT]; toy_panel rows recomputed (concepts A) |
| l1-choosing-a-universe.json | `screens[2].hints[2].text` | hint A (£8m), D (£20m) and E (£5.15m) pass; B is too thin and C too new. | correct | [PIT]; toy_panel rows recomputed (concepts A) |
| l1-choosing-a-universe.json | `screens[2].feedback.correct` | feedback A, D and E: listed, with 60 days averaging at least £5m. | correct | [PIT]; toy_panel rows recomputed (concepts A) |
| l1-choosing-a-universe.json | `screens[2].feedback.generic` | feedback Not quite right. A share needs 60 days of trading and an average of at least £5m. | correct | [PIT]; toy_panel rows recomputed (concepts A) |
| l1-choosing-a-universe.json | `screens[2].feedback.byKey.r1` | feedback You kept B. It trades £3m a day, below the £5m filter. | correct | [PIT]; toy_panel rows recomputed (concepts A) |
| l1-choosing-a-universe.json | `screens[2].feedback.byKey.r2` | feedback You kept C. It has traded only 58 days, so it has no 60-day average yet. | correct | [PIT]; toy_panel rows recomputed (concepts A) |
| l1-choosing-a-universe.json | `screens[2].explain.text` | explain A, D and E pass both tests on 3 May. E only just passes, at £5.15m, after trading more from 10 April. C joins on 7 May, its 60th day. | correct | [PIT]; toy_panel rows recomputed (concepts A) |
| l1-choosing-a-universe.json | `screens[3].prose` | S046 lists on 7 April 2021 and trades about £11.7m a day. The line is its price from listing. Its 60th trading day is 29 June 2021. | correct | [PIT]; [NUM] |
| l1-choosing-a-universe.json | `screens[3].question` | On which date does S046 first enter the universe? | correct | [PIT]; [NUM] |
| l1-choosing-a-universe.json | `screens[3].widget.options[0].text` | wrong option 7 April 2021, the day it lists | correct | [PIT]; [NUM] |
| l1-choosing-a-universe.json | `screens[3].widget.options[0].why` | why You admitted it on its first day. It has one day of volume, not 60, so the rule cannot judge it yet. | correct | [PIT]; [NUM] |
| l1-choosing-a-universe.json | `screens[3].widget.options[1].text` | key option 29 June 2021, its 60th trading day | correct | [PIT]; [NUM] |
| l1-choosing-a-universe.json | `screens[3].widget.options[2].text` | wrong option 30 June 2021, the day after its 60th day | correct | [PIT]; [NUM] |
| l1-choosing-a-universe.json | `screens[3].widget.options[2].why` | why You waited a day too long. The 60th day's volume is known at that close, so S046 joins on 29 June. | correct | [PIT]; [NUM] |
| l1-choosing-a-universe.json | `screens[3].widget.options[3].text` | wrong option 2 January 2019, as it is in today's list | correct | [PIT]; [NUM] |
| l1-choosing-a-universe.json | `screens[3].widget.options[3].why` | why You used today's list. S046 did not exist until April 2021. | correct | [PIT]; [NUM] |
| l1-choosing-a-universe.json | `screens[3].hints[0].text` | hint The rule needs 60 days of volume. | correct | [PIT]; [NUM] |
| l1-choosing-a-universe.json | `screens[3].hints[1].text` | hint The marker on the right sits on its 60th day. | correct | [PIT]; [NUM] |
| l1-choosing-a-universe.json | `screens[3].hints[2].text` | hint On 29 June 2021 S046 has 60 days averaging £11.7m, so it joins that day. | correct | [PIT]; [NUM] |
| l1-choosing-a-universe.json | `screens[3].feedback.correct` | feedback It joins on its 60th trading day. | correct | [PIT]; [NUM] |
| l1-choosing-a-universe.json | `screens[3].feedback.generic` | feedback Not quite right. Find the first date with 60 days of volume. | correct | [PIT]; [NUM] |
| l1-choosing-a-universe.json | `screens[3].feedback.byKey.list` | feedback On 7 April it has one day of volume. The rule needs 60. | correct | [PIT]; [NUM] |
| l1-choosing-a-universe.json | `screens[3].feedback.byKey.d61` | feedback The 60th day's volume is known at that day's close, so it joins on 29 June. | correct | [PIT]; [NUM] |
| l1-choosing-a-universe.json | `screens[3].feedback.byKey.start` | feedback S046 did not exist before 7 April 2021. | correct | [PIT]; [NUM] |
| l1-choosing-a-universe.json | `screens[3].explain.text` | explain From 7 April S046 is listed but not yet judged. On 29 June it has 60 days at £11.7m and joins. Before 2021 it is in no universe, though it is in to... | correct | [PIT]; [NUM] |
| l1-choosing-a-universe.json | `screens[4].prose` | S012 trades about £35.6m a day from 2019. On 18 January 2022 it falls 82.89% and delists; the line stops there. It is not in today's list. | correct | [PIT]; [NUM] |
| l1-choosing-a-universe.json | `screens[4].question` | Which dates is S012 in the universe? | correct | [PIT]; [NUM] |
| l1-choosing-a-universe.json | `screens[4].widget.options[0].text` | key option Every date from 26 March 2019 to 18 January 2022, its last day included | correct | [PIT]; [NUM] |
| l1-choosing-a-universe.json | `screens[4].widget.options[1].text` | wrong option None: it died, so it should be left out | correct | [PIT]; [NUM] |
| l1-choosing-a-universe.json | `screens[4].widget.options[1].why` | why You removed it because it died. In 2019 nobody knew that, and an investor could have held it. | correct | [PIT]; [NUM] |
| l1-choosing-a-universe.json | `screens[4].widget.options[2].text` | wrong option Up to 17 January 2022, the day before it fell | correct | [PIT]; [NUM] |
| l1-choosing-a-universe.json | `screens[4].widget.options[2].why` | why You dropped it on its last day. It was listed and traded that day, so a holder took the 82.89% loss. | correct | [PIT]; [NUM] |
| l1-choosing-a-universe.json | `screens[4].widget.options[3].text` | wrong option Every date to the end, with no return after it died | correct | [PIT]; [NUM] |
| l1-choosing-a-universe.json | `screens[4].widget.options[3].why` | why A dead share cannot be bought after 18 January 2022. Keeping it as a flat line is the error lesson 3 looks at. | correct | [PIT]; [NUM] |
| l1-choosing-a-universe.json | `screens[4].hints[0].text` | hint Apply the two tests on each date, with no knowledge of the future. | correct | [PIT]; [NUM] |
| l1-choosing-a-universe.json | `screens[4].hints[1].text` | hint S012 has 60 days of volume from 26 March 2019. | correct | [PIT]; [NUM] |
| l1-choosing-a-universe.json | `screens[4].hints[2].text` | hint It passes on every date until it stops being listed, after 18 January 2022. | correct | [PIT]; [NUM] |
| l1-choosing-a-universe.json | `screens[4].feedback.correct` | feedback In until its last day, out the day after. | correct | [PIT]; [NUM] |
| l1-choosing-a-universe.json | `screens[4].feedback.generic` | feedback Not quite right. Apply the rule on each date, using only what was known then. | correct | [PIT]; [NUM] |
| l1-choosing-a-universe.json | `screens[4].feedback.byKey.never` | feedback Leaving it out uses the future: its death was not known in 2019. | correct | [PIT]; [NUM] |
| l1-choosing-a-universe.json | `screens[4].feedback.byKey.before` | feedback On 18 January it was still listed. Its last-day loss belongs in the study. | correct | [PIT]; [NUM] |
| l1-choosing-a-universe.json | `screens[4].feedback.byKey.always` | feedback After its last day there is nothing to hold. It leaves the universe the next day. | correct | [PIT]; [NUM] |
| l1-choosing-a-universe.json | `screens[4].explain.text` | explain S012 passes both tests from 26 March 2019 to 18 January 2022. Anyone holding it on 17 January lost 82.89% the next day. Today's list leaves out exa... | correct | [PIT]; [NUM] |
| l1-choosing-a-universe.json | `screens[5].prose` | Share E traded £2m a day for 70 days, then £12.5m a day for 50 days. A shortcut filter uses each share's average over all 120 days, `vol.mean()`, i... | correct | weighted mean (70*2 + 50*12.5)/120 (concepts A); trailing against whole-sample window |
| l1-choosing-a-universe.json | `screens[5].question` | What is E's average daily volume over all 120 days, in £m? | correct | weighted mean (70*2 + 50*12.5)/120 (concepts A); trailing against whole-sample window |
| l1-choosing-a-universe.json | `screens[5].widget.answer` | key 6.375 | correct | weighted mean (70*2 + 50*12.5)/120 (concepts A); trailing against whole-sample window |
| l1-choosing-a-universe.json | `screens[5].widget.accept` | accept 6.375: $(70 \times 2 + 50 \times 12.5) / 120 = 765 / 120$. | correct | weighted mean (70*2 + 50*12.5)/120 (concepts A); trailing against whole-sample window |
| l1-choosing-a-universe.json | `screens[5].widget.wrong[0]` | slip levels = 7.25 | correct | weighted mean (70*2 + 50*12.5)/120 (concepts A); trailing against whole-sample window |
| l1-choosing-a-universe.json | `screens[5].widget.wrong[1]` | slip first = 2 | correct | weighted mean (70*2 + 50*12.5)/120 (concepts A); trailing against whole-sample window |
| l1-choosing-a-universe.json | `screens[5].hints[0].text` | hint Weight each level by its number of days. | correct | weighted mean (70*2 + 50*12.5)/120 (concepts A); trailing against whole-sample window |
| l1-choosing-a-universe.json | `screens[5].hints[1].text` | hint 70 days at 2 and 50 days at 12.5. | correct | weighted mean (70*2 + 50*12.5)/120 (concepts A); trailing against whole-sample window |
| l1-choosing-a-universe.json | `screens[5].hints[2].text` | hint $(140 + 625) / 120 = 6.375$. | correct | weighted mean (70*2 + 50*12.5)/120 (concepts A); trailing against whole-sample window |
| l1-choosing-a-universe.json | `screens[5].feedback.correct` | feedback £6.375m: above the filter. | correct | weighted mean (70*2 + 50*12.5)/120 (concepts A); trailing against whole-sample window |
| l1-choosing-a-universe.json | `screens[5].feedback.generic` | feedback Not quite right. Add up the 120 days' volume and divide by 120. | correct | weighted mean (70*2 + 50*12.5)/120 (concepts A); trailing against whole-sample window |
| l1-choosing-a-universe.json | `screens[5].feedback.byKey.levels` | feedback You averaged the two levels. E spent 70 days at £2m and only 50 at £12.5m. | correct | weighted mean (70*2 + 50*12.5)/120 (concepts A); trailing against whole-sample window |
| l1-choosing-a-universe.json | `screens[5].feedback.byKey.first` | feedback That is the first 70 days alone. The shortcut averages all 120. | correct | weighted mean (70*2 + 50*12.5)/120 (concepts A); trailing against whole-sample window |
| l1-choosing-a-universe.json | `screens[5].explain.text` | explain £6.375m passes £5m, so the shortcut admits E from the very first day. In January E traded £2m a day, and its later rise was unknown. The trailing r... | correct | weighted mean (70*2 + 50*12.5)/120 (concepts A); trailing against whole-sample window |
| l1-choosing-a-universe.json | `screens[6].prose` | A panel `p` is a dict of frames, dates by shares. `daily_volume_gbp(p)` is already defined: each day's £ volume, NaN when not listed. `make_panel()... | correct | [PIT]; [GRADER] |
| l1-choosing-a-universe.json | `screens[6].question` | Complete `universe_on(p, date, min_adv_gbp=5e6)`. | correct | [PIT]; [GRADER] |
| l1-choosing-a-universe.json | `screens[6].widget.solution` | code model solution: import pandas as pd ... | correct | [PIT]; [GRADER] |
| l1-choosing-a-universe.json | `screens[6].widget.how` | how Check runs 10 hidden tests: six dates of `toy`, two spies that rewrite every volume after 17 April 2019 (your answer that day must not move), and t... | correct | [PIT]; [GRADER] |
| l1-choosing-a-universe.json | `screens[6].widget.tests` | code 10 hidden tests; the solution passes and the starter fails | correct | [PIT]; [GRADER] |
| l1-choosing-a-universe.json | `screens[6].widget.mutants[0]` | mutant no check for 60 days of volume: first fails test 1 | correct | [PIT]; [GRADER] [round 1 fix text] |
| l1-choosing-a-universe.json | `screens[6].widget.mutants[1]` | mutant the last 60 rows of the whole sample, not those up to date: first fails test 1 | correct | [PIT]; [GRADER] [round 1 fix text] |
| l1-choosing-a-universe.json | `screens[6].widget.mutants[2]` | mutant a window that ends one day after date: first fails test 1 | correct | [PIT]; [GRADER] [round 1 fix text] |
| l1-choosing-a-universe.json | `screens[6].widget.mutants[3]` | mutant the whole sample's mean volume: first fails test 2 | correct | [PIT]; [GRADER] [round 1 fix text] |
| l1-choosing-a-universe.json | `screens[6].hints[0].text` | hint Three tests per share: listed on date, a full window of volume, and a high enough mean. | correct | [PIT]; [GRADER] |
| l1-choosing-a-universe.json | `screens[6].hints[1].text` | hint `vol.count() == window` is True only for shares with 60 known days. | correct | [PIT]; [GRADER] |
| l1-choosing-a-universe.json | `screens[6].hints[2].text` | hint `ok = p["listed"].loc[date] & (vol.count() == window) & (vol.mean() >= min_adv_gbp)`, then `return sorted(ok.index[ok])`. | correct | [PIT]; [GRADER] |
| l1-choosing-a-universe.json | `screens[6].feedback.correct` | feedback The universe on any date, from data known on that date. | correct | [PIT]; [GRADER] |
| l1-choosing-a-universe.json | `screens[6].feedback.generic` | feedback Some tests failed. Use only rows up to `date`, require all 60 of them, and sort the names. | correct | [PIT]; [GRADER] |
| l1-choosing-a-universe.json | `screens[6].feedback.byKey.test-1` | feedback On 25 March 2019 the answer is empty: no share has 60 days of volume yet. Read only rows up to `date`, and require `vol.count() == window`. | correct | [PIT]; [GRADER] [round 1 fix text] |
| l1-choosing-a-universe.json | `screens[6].feedback.byKey.test-2` | feedback On 26 March only A and D pass. Average the 60 rows that end on `date`, not the whole sample. | correct | [PIT]; [GRADER] [round 1 fix text] |
| l1-choosing-a-universe.json | `screens[6].explain.text` | explain `loc[:date].tail(window)` keeps the 60 rows known on the date, so later data cannot reach the answer. The spies prove it: rewriting every later vol... | correct | [PIT]; [GRADER] |
| l1-choosing-a-universe.json | `screens[7].prose` | `universe_on` answers one date. The pipeline needs a boolean frame, dates by shares, True where a share is in. `rolling(window, min_periods=window)... | correct | [PIT]; [GRADER] |
| l1-choosing-a-universe.json | `screens[7].question` | Complete `universe_mask(p, min_adv_gbp=5e6)`. | correct | [PIT]; [GRADER] |
| l1-choosing-a-universe.json | `screens[7].widget.solution` | code model solution: def universe_mask(p, min_adv_gbp=5e6, window=60): ... | correct | [PIT]; [GRADER] |
| l1-choosing-a-universe.json | `screens[7].widget.how` | how Check runs 8 hidden tests: counts on `toy`, a boolean result, a lower filter, two look-ahead spies, counts on `make_panel(30, 300, 5)`, agreement w... | correct | [PIT]; [GRADER] |
| l1-choosing-a-universe.json | `screens[7].widget.tests` | code 8 hidden tests; the solution passes and the starter fails | correct | [PIT]; [GRADER] |
| l1-choosing-a-universe.json | `screens[7].widget.mutants[0]` | mutant the whole sample's mean: first fails test 1 | correct | [PIT]; [GRADER] [round 1 fix text] |
| l1-choosing-a-universe.json | `screens[7].widget.mutants[1]` | mutant a centred window: first fails test 1 | correct | [PIT]; [GRADER] [round 1 fix text] |
| l1-choosing-a-universe.json | `screens[7].widget.mutants[2]` | mutant min_periods=1: first fails test 1 | correct | [PIT]; [GRADER] [round 1 fix text] |
| l1-choosing-a-universe.json | `screens[7].widget.mutants[3]` | mutant a 0 and 1 mask: first fails test 2 | correct | [PIT]; [GRADER] [round 1 fix text] |
| l1-choosing-a-universe.json | `screens[7].hints[0].text` | hint A rolling mean over rows is a trailing window: row $t$ sees rows $t - 59$ to $t$. | correct | [PIT]; [GRADER] |
| l1-choosing-a-universe.json | `screens[7].hints[1].text` | hint `adv = vol.rolling(window, min_periods=window).mean()`. | correct | [PIT]; [GRADER] |
| l1-choosing-a-universe.json | `screens[7].hints[2].text` | hint `return p["listed"] & (adv >= min_adv_gbp)`. | correct | [PIT]; [GRADER] |
| l1-choosing-a-universe.json | `screens[7].feedback.correct` | feedback One frame for the whole study, and it never reads ahead. | correct | [PIT]; [GRADER] |
| l1-choosing-a-universe.json | `screens[7].feedback.generic` | feedback Some tests failed. Use a trailing rolling mean with a full window, then combine it with `listed`. | correct | [PIT]; [GRADER] |
| l1-choosing-a-universe.json | `screens[7].feedback.byKey.test-1` | feedback Row 58 should be empty and row 59 should hold A and D. Use `rolling(window, min_periods=window)`: a whole-sample mean or a centred window reads ahead. | correct | [PIT]; [GRADER] [round 1 fix text] |
| l1-choosing-a-universe.json | `screens[7].feedback.byKey.test-2` | feedback Return booleans: `p["listed"] & (adv >= min_adv_gbp)`. | correct | [PIT]; [GRADER] |
| l1-choosing-a-universe.json | `screens[7].explain.text` | explain The universe is empty for the first 59 days and holds 165 shares on day 59. The study's first date is 26 March 2019, not 2 January. From then on it... | correct | [PIT]; [GRADER] |
| l1-choosing-a-universe.json | `screens[8].prose` | A colleague builds the study from a vendor's list of today's 180 shares. To be careful, each share is held only from its listing date, so nothing i... | correct | [SURV]; a dated list of survivors is still a list of survivors |
| l1-choosing-a-universe.json | `screens[8].question` | Is the colleague's universe now point in time? | correct | [SURV]; a dated list of survivors is still a list of survivors |
| l1-choosing-a-universe.json | `screens[8].widget.options[0].text` | wrong option Yes: no share is held before it existed | correct | [SURV]; a dated list of survivors is still a list of survivors |
| l1-choosing-a-universe.json | `screens[8].widget.options[0].why` | why You checked the start dates. The list was still chosen by surviving to today, so S012 and S007 are missing. | correct | [SURV]; a dated list of survivors is still a list of survivors |
| l1-choosing-a-universe.json | `screens[8].widget.options[1].text` | key option No: the 20 shares that died are still missing, with their last-day losses | correct | [SURV]; a dated list of survivors is still a list of survivors |
| l1-choosing-a-universe.json | `screens[8].widget.options[2].text` | wrong option No: shares that listed after 2019, such as S039, must be dropped too | correct | [SURV]; a dated list of survivors is still a list of survivors |
| l1-choosing-a-universe.json | `screens[8].widget.options[2].why` | why You dropped S039, but it was investable from its listing. The error is the shares that are missing, not the late ones. | correct | [SURV]; a dated list of survivors is still a list of survivors |
| l1-choosing-a-universe.json | `screens[8].widget.options[3].text` | wrong option Yes, once the £5m volume filter is added | correct | [SURV]; a dated list of survivors is still a list of survivors |
| l1-choosing-a-universe.json | `screens[8].widget.options[3].why` | why The filter only removes names. It cannot bring back S012 and S007, which are not in the list at all. | correct | [SURV]; a dated list of survivors is still a list of survivors |
| l1-choosing-a-universe.json | `screens[8].hints[0].text` | hint Which shares can never appear, whatever dates are used? | correct | [SURV]; a dated list of survivors is still a list of survivors |
| l1-choosing-a-universe.json | `screens[8].hints[1].text` | hint Look at the last column. | correct | [SURV]; a dated list of survivors is still a list of survivors |
| l1-choosing-a-universe.json | `screens[8].hints[2].text` | hint S012 and S007 were investable in 2019 and are not in today's list. Twenty such shares are lost. | correct | [SURV]; a dated list of survivors is still a list of survivors |
| l1-choosing-a-universe.json | `screens[8].feedback.correct` | feedback Dating today's list fixes the late listings and nothing else. | correct | [SURV]; a dated list of survivors is still a list of survivors |
| l1-choosing-a-universe.json | `screens[8].feedback.generic` | feedback Not quite right. Look for shares that were investable but are not in today's list. | correct | [SURV]; a dated list of survivors is still a list of survivors |
| l1-choosing-a-universe.json | `screens[8].feedback.byKey.yes` | feedback Dating each share fixes the start of its history. A list chosen by surviving to today still has no dead shares. | correct | [SURV]; a dated list of survivors is still a list of survivors |
| l1-choosing-a-universe.json | `screens[8].feedback.byKey.late` | feedback S039 could be bought from May 2020. The fault is the shares the list never had. | correct | [SURV]; a dated list of survivors is still a list of survivors |
| l1-choosing-a-universe.json | `screens[8].feedback.byKey.liq` | feedback A filter removes names. It cannot add back the 20 that died. | correct | [SURV]; a dated list of survivors is still a list of survivors |
| l1-choosing-a-universe.json | `screens[8].explain.text` | explain Today's list is a list of survivors, however carefully it is dated. The 20 shares that died, and their losses, never enter the study. Lesson 3 meas... | correct | [SURV]; a dated list of survivors is still a list of survivors |
| l1-choosing-a-universe.json | `screens[9].prose` | What you did on each date, as one rule. With $L_{i,t}$ true when share $i$ is listed on $t$ and $V_{i,s}$ its £ volume on day $s$: $$U_t = \Big\{\,... | correct | [PIT]; pandas rolling(center=True) reads rows after t |
| l1-choosing-a-universe.json | `screens[9].question` | Which change to `universe_mask` breaks the rule's point-in-time property? | correct | [PIT]; pandas rolling(center=True) reads rows after t |
| l1-choosing-a-universe.json | `screens[9].widget.options[0].text` | key option `vol.rolling(60, center=True).mean()` | correct | [PIT]; pandas rolling(center=True) reads rows after t |
| l1-choosing-a-universe.json | `screens[9].widget.options[1].text` | wrong option `vol.rolling(20, min_periods=20).mean()` | correct | [PIT]; pandas rolling(center=True) reads rows after t |
| l1-choosing-a-universe.json | `screens[9].widget.options[1].why` | why A 20-day window is shorter, but it still ends on $t$. It is a different rule, not a leak. | correct | [PIT]; pandas rolling(center=True) reads rows after t |
| l1-choosing-a-universe.json | `screens[9].widget.options[2].text` | wrong option Raising the filter to £10m | correct | [PIT]; pandas rolling(center=True) reads rows after t |
| l1-choosing-a-universe.json | `screens[9].widget.options[2].why` | why A higher bar changes who is in. It still uses only past volume. | correct | [PIT]; pandas rolling(center=True) reads rows after t |
| l1-choosing-a-universe.json | `screens[9].widget.options[3].text` | wrong option Requiring 120 days of history | correct | [PIT]; pandas rolling(center=True) reads rows after t |
| l1-choosing-a-universe.json | `screens[9].widget.options[3].why` | why A longer history delays new listings. It never reads after $t$. | correct | [PIT]; pandas rolling(center=True) reads rows after t |
| l1-choosing-a-universe.json | `screens[9].hints[0].text` | hint Which window contains days after $t$? | correct | [PIT]; pandas rolling(center=True) reads rows after t |
| l1-choosing-a-universe.json | `screens[9].hints[1].text` | hint A centred window of 60 rows reaches about 30 rows ahead. | correct | [PIT]; pandas rolling(center=True) reads rows after t |
| l1-choosing-a-universe.json | `screens[9].hints[2].text` | hint `center=True` puts $t$ in the middle of the window, so it reads the future. | correct | [PIT]; pandas rolling(center=True) reads rows after t |
| l1-choosing-a-universe.json | `screens[9].feedback.correct` | feedback A centred window reads about 30 days ahead. | correct | [PIT]; pandas rolling(center=True) reads rows after t |
| l1-choosing-a-universe.json | `screens[9].feedback.generic` | feedback Not quite right. Find the window that includes days after $t$. | correct | [PIT]; pandas rolling(center=True) reads rows after t |
| l1-choosing-a-universe.json | `screens[9].feedback.byKey.short` | feedback Shorter is fine: the window still ends on $t$. | correct | [PIT]; pandas rolling(center=True) reads rows after t |
| l1-choosing-a-universe.json | `screens[9].feedback.byKey.high` | feedback The threshold is a choice, not a leak. | correct | [PIT]; pandas rolling(center=True) reads rows after t |
| l1-choosing-a-universe.json | `screens[9].feedback.byKey.long` | feedback A longer window only looks further back. | correct | [PIT]; pandas rolling(center=True) reads rows after t |
| l1-choosing-a-universe.json | `screens[9].explain.text` | explain Window length and threshold are choices you state in the note. Where the window ends is not a choice: it must end on $t$. `center=True` ends it abo... | correct | [PIT]; pandas rolling(center=True) reads rows after t |
| l1-choosing-a-universe.json | `screens[10].prose` | A data vendor sells a file of an index's current members and their price histories since 2010. A team runs a momentum study on it and reports a str... | correct | [PIT]; [SURV] |
| l1-choosing-a-universe.json | `screens[10].question` | Which questions should you ask about the universe? Select all that apply. | correct | [PIT]; [SURV] |
| l1-choosing-a-universe.json | `screens[10].widget.options[0].text` | key option Was membership on each date decided from data known on that date? | correct | [PIT]; [SURV] |
| l1-choosing-a-universe.json | `screens[10].widget.options[1].text` | key option Are shares that delisted during the study in the data, with their last returns? | correct | [PIT]; [SURV] |
| l1-choosing-a-universe.json | `screens[10].widget.options[2].text` | key option Is there a liquidity filter, computed from trailing volume? | correct | [PIT]; [SURV] |
| l1-choosing-a-universe.json | `screens[10].widget.options[3].text` | wrong option Which share had the best return over the study? | correct | [PIT]; [SURV] |
| l1-choosing-a-universe.json | `screens[10].widget.options[3].why` | why That describes the result. It says nothing about whether the universe was fair. | correct | [PIT]; [SURV] |
| l1-choosing-a-universe.json | `screens[10].widget.options[4].text` | wrong option Is today's list fine if the study covers only the last two years? | correct | [PIT]; [SURV] |
| l1-choosing-a-universe.json | `screens[10].widget.options[4].why` | why Two years is shorter, but today's members are still the survivors of those two years. | correct | [PIT]; [SURV] |
| l1-choosing-a-universe.json | `screens[10].hints[0].text` | hint A universe can fail in three ways: dates, deaths and trading costs. | correct | [PIT]; [SURV] |
| l1-choosing-a-universe.json | `screens[10].hints[1].text` | hint This file holds only today's members. | correct | [PIT]; [SURV] |
| l1-choosing-a-universe.json | `screens[10].hints[2].text` | hint Ask about point-in-time membership, delisted shares and a trailing liquidity filter. | correct | [PIT]; [SURV] |
| l1-choosing-a-universe.json | `screens[10].feedback.correct` | feedback Point in time, the dead, and liquidity. | correct | [PIT]; [SURV] |
| l1-choosing-a-universe.json | `screens[10].feedback.generic` | feedback Not quite right. Pick the questions about how the list of names was built. | correct | [PIT]; [SURV] |
| l1-choosing-a-universe.json | `screens[10].feedback.byKey.best` | feedback The best share is a result. Ask how the list was built. | correct | [PIT]; [SURV] |
| l1-choosing-a-universe.json | `screens[10].feedback.byKey.recent` | feedback A shorter study still uses today's survivors. | correct | [PIT]; [SURV] |
| l1-choosing-a-universe.json | `screens[10].explain.text` | explain Today's members include shares that joined because they rose, so momentum's long side looks better than it was. Delisted shares are absent, so loss... | correct | [PIT]; [SURV] |
| l1-choosing-a-universe.json | `quiz[0].prose` | Edge case. A new panel starts on 1 March 2021, and the universe rule needs 60 trading days of volume, today included. | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[0].question` | On how many trading days at the start is the universe empty? | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[0].widget.answer` | key 59 | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[0].widget.accept` | accept 59: the 60th day is the first with a full window. | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[0].widget.wrong[0]` | slip sixty = 60 | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[0].widget.wrong[1]` | slip zero = 0 | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[0].feedback.correct` | feedback Days 1 to 59 are empty; the study starts on day 60. | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[0].feedback.generic` | feedback Not quite right. Find the first day with 60 days of volume, that day included. | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[0].feedback.byKey.sixty` | feedback The 60th day already has 60 days of volume, so only 59 are empty. | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[0].feedback.byKey.zero` | feedback On day 1 no share has 60 days of volume, so the universe is empty. | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[0].explain.text` | explain A window that includes today is full on the 60th day. Days 1 to 59 have no universe, so the study's first date is day 60. | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[1].prose` | One date, four shares, with the course's rule. | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[1].question` | How many of the four are in the universe on this date? | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[1].widget.answer` | key 1 | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[1].widget.accept` | accept 1: only Z, at exactly £5.00m, passes. | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[1].widget.wrong[0]` | slip x = 2 | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[1].widget.wrong[1]` | slip y = 3 | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[1].feedback.correct` | feedback Only Z: the filter is at least £5m. | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[1].feedback.generic` | feedback Not quite right. Check listing, 60 days of history and the £5m filter for each. | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[1].feedback.byKey.x` | feedback X trades £30m but has only 45 days, so it has no 60-day average. | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[1].feedback.byKey.y` | feedback Y has the volume but is not listed on this date. | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[1].explain.text` | explain W is just below £5m, X is too new and Y is not listed. Z passes at exactly £5.00m, since the rule says at least £5m. | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[2].prose` | A filter keeps shares whose average daily volume over 2019 to 2023 is at least £5m, and applies it on every date. | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[2].question` | What is wrong with it? | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[2].widget.options[0].text` | key option On 2019 dates it uses volume from 2020 to 2023, which was not known then | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[2].widget.options[1].text` | wrong option Nothing: an average over five years is more stable than 60 days | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[2].widget.options[1].why` | why Stable, but built from future data. On a 2019 date, 2023's volume is not yet known. | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[2].widget.options[2].text` | wrong option £5m is too low a threshold for a five-year average | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[2].widget.options[2].why` | why The threshold is a choice. The fault is which days the average uses. | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[2].widget.options[3].text` | wrong option It drops dead shares | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[2].widget.options[3].why` | why It may keep or drop them. The fault is that every date sees the whole period's volume. | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[2].feedback.correct` | feedback A whole-sample average leaks the future into every early date. | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[2].feedback.generic` | feedback Not quite right. Ask which days' volume a 2019 date may use. | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[2].explain.text` | explain A share that became liquid in 2022 passes the filter in 2019 as well. The study then trades it when it was thin and costly. A trailing window uses ... | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[3].prose` | A share lists on Monday 4 March and trades £40m a day from its first day. | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[3].question` | When does it enter the universe? | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[3].widget.options[0].text` | key option On its 60th trading day | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[3].widget.options[1].text` | wrong option On 4 March: its volume is far above £5m | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[3].widget.options[1].why` | why One day of £40m is not a 60-day average. The rule waits for 60 days. | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[3].widget.options[2].text` | wrong option Never: shares that list during a study are left out | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[3].widget.options[2].why` | why A new listing is investable once it passes the rule. Leaving it out is a choice made with hindsight. | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[3].widget.options[3].text` | wrong option After one year of trading | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[3].widget.options[3].why` | why The course's rule needs 60 trading days, about three months. | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[3].feedback.correct` | feedback Its 60th trading day. | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[3].feedback.generic` | feedback Not quite right. The rule needs a 60-day average. | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `quiz[3].explain.text` | explain Its 60-day average exists from its 60th day, and at £40m it passes then. Before that, it is listed but not yet judged. | correct | [PIT] (concepts A) |
| l1-choosing-a-universe.json | `summary.ideas[0]` | summary A universe is rebuilt on every date from data known on that date: listed then, liquid then. | correct | [PIT] |
| l1-choosing-a-universe.json | `summary.ideas[1]` | summary The course's rule: listed on $t$ and a trailing 60-day average £ volume of at least £5m. The first 59 days have no universe. | correct | [PIT] |
| l1-choosing-a-universe.json | `summary.ideas[2]` | summary Today's list, however carefully dated, is a list of survivors and winners chosen with hindsight. | correct | [PIT] |
| l1-choosing-a-universe.json | `summary.formula.tex` | summary U_t = \Big\{\, i : L_{i,t} \text{ and } \tfrac{1}{60}\textstyle\sum_{s=t-59}^{t} V_{i,s} \ge \text{£}5\text{m} \,\Big\} | correct | [PIT] |
| l1-choosing-a-universe.json | `summary.formula.note` | summary Every input is dated $t$ or earlier. | correct | [PIT] |
| l1-choosing-a-universe.json | `summary.trap` | summary Building the study from today's constituents. Dating each share from its listing does not bring back the shares that died. | correct | [PIT] |
| l2-splits-and-dividends.json | `objectives[0]` | objective Adjust prices for splits and dividends. | correct | [RET] |
| l2-splits-and-dividends.json | `objectives[1]` | objective Compute total returns from raw closes, split ratios and cash dividends. | correct | [RET] |
| l2-splits-and-dividends.json | `screens[0].prose` | Step 2 of the pipeline is prices. The line is S089's closing price as the exchange printed it. On 27 August 2021 it closes at £260.09, down from £5... | correct | [RET] |
| l2-splits-and-dividends.json | `screens[0].question` | Did someone holding S089 lose about half their money that day? | correct | [RET] |
| l2-splits-and-dividends.json | `screens[0].widget.options[0].text` | key option Probably not: a two-for-one split doubles the shares and halves the price | correct | [RET] |
| l2-splits-and-dividends.json | `screens[0].widget.options[1].text` | wrong option Yes: the price halved, so the holding halved | correct | [RET] |
| l2-splits-and-dividends.json | `screens[0].widget.options[1].why` | why You read the price as the value of the holding. The value is price times shares, and a split changes the share count. | correct | [RET] |
| l2-splits-and-dividends.json | `screens[0].widget.options[2].text` | wrong option Partly: it paid a large dividend | correct | [RET] |
| l2-splits-and-dividends.json | `screens[0].widget.options[2].why` | why A dividend drops the price by about the cash paid, typically under 1%. A 51% fall would be a dividend larger than half the share. | correct | [RET] |
| l2-splits-and-dividends.json | `screens[0].widget.options[3].text` | wrong option The vendor made an error, so delete the day | correct | [RET] |
| l2-splits-and-dividends.json | `screens[0].widget.options[3].why` | why Deleting the day loses that day's real return, about −1.6% here. | correct | [RET] |
| l2-splits-and-dividends.json | `screens[0].hints[0].text` | hint A holder's wealth is price times number of shares. | correct | [RET] |
| l2-splits-and-dividends.json | `screens[0].hints[1].text` | hint Look at how the price moves before and after the drop. | correct | [RET] |
| l2-splits-and-dividends.json | `screens[0].hints[2].text` | hint The price keeps trading near £260 as if nothing happened: a two-for-one split. | correct | [RET] |
| l2-splits-and-dividends.json | `screens[0].feedback.correct` | feedback A two-for-one split: twice the shares at half the price. | correct | [RET] |
| l2-splits-and-dividends.json | `screens[0].feedback.generic` | feedback Not quite right. Think about the number of shares held, not just the price. | correct | [RET] |
| l2-splits-and-dividends.json | `screens[0].feedback.byKey.yes` | feedback You treated the price as the holding. After a split the holder has twice as many shares. | correct | [RET] |
| l2-splits-and-dividends.json | `screens[0].feedback.byKey.div` | feedback Dividends are small next to this. A 51% drop with no news is the mark of a split. | correct | [RET] |
| l2-splits-and-dividends.json | `screens[0].feedback.byKey.err` | feedback The day is real; only the share count changed. | correct | [RET] |
| l2-splits-and-dividends.json | `screens[0].explain.text` | explain On 27 August S089 split two for one: each old share became two new ones. The holder's wealth barely moved. The printed close is right, but it canno... | correct | [RET] |
| l2-splits-and-dividends.json | `screens[1].prose` | Suppose we bought 100 shares of S089 thirty days before the split. Slide through the days: the caption shows the close, the shares held and their v... | correct | [RET]; [NUM] |
| l2-splits-and-dividends.json | `screens[1].question` | What are the shares worth at the close on 27 August 2021, in £? | correct | [RET]; [NUM] |
| l2-splits-and-dividends.json | `screens[1].canvas.caption` | {{dd[d]}}: £{{fixed(px[d], 2)}} × {{n[d]}} shares = {{money(v[d], '£', 2)}} | correct | [RET]; [NUM] |
| l2-splits-and-dividends.json | `screens[1].widget.answer` | key 52018 | correct | [RET]; [NUM] |
| l2-splits-and-dividends.json | `screens[1].widget.accept` | accept £52,018: 200 shares × £260.09. The day before they were worth £52,861. | correct | [RET]; [NUM] |
| l2-splits-and-dividends.json | `screens[1].widget.wrong[0]` | slip count = 26009 | correct | [RET]; [NUM] |
| l2-splits-and-dividends.json | `screens[1].widget.wrong[1]` | slip before = 52861 | correct | [RET]; [NUM] |
| l2-splits-and-dividends.json | `screens[1].hints[0].text` | hint Slide to 27 August. | correct | [RET]; [NUM] |
| l2-splits-and-dividends.json | `screens[1].hints[1].text` | hint The share count doubles on the split day. | correct | [RET]; [NUM] |
| l2-splits-and-dividends.json | `screens[1].hints[2].text` | hint 200 × £260.09 = £52,018. | correct | [RET]; [NUM] |
| l2-splits-and-dividends.json | `screens[1].feedback.correct` | feedback £52,018, against £52,861 the day before: a 1.6% fall. | correct | [RET]; [NUM] |
| l2-splits-and-dividends.json | `screens[1].feedback.generic` | feedback Not quite right. Multiply the close by the shares held that day. | correct | [RET]; [NUM] |
| l2-splits-and-dividends.json | `screens[1].feedback.byKey.count` | feedback You kept 100 shares. After the split there are 200. | correct | [RET]; [NUM] |
| l2-splits-and-dividends.json | `screens[1].feedback.byKey.before` | feedback That is the value on 26 August. Slide one day on. | correct | [RET]; [NUM] |
| l2-splits-and-dividends.json | `screens[1].explain.text` | explain The holding goes from £52,861 to £52,018, a fall of 1.59%. That is the real return of the day. The printed price fell 50.8%, but wealth did not. | correct | [RET]; [NUM] |
| l2-splits-and-dividends.json | `screens[2].prose` | To compare prices across the split, we **split-adjust**: divide every close before the split by its ratio, 2. Then the series moves as wealth does.... | correct | [RET] (split adjustment divides earlier closes by later ratios) |
| l2-splits-and-dividends.json | `screens[2].question` | Fill in the adjusted closes. | correct | [RET] (split adjustment divides earlier closes by later ratios) |
| l2-splits-and-dividends.json | `screens[2].canvas.caption` | Raw close only: the adjusted line appears after you check. | correct | [RET] (split adjustment divides earlier closes by later ratios) |
| l2-splits-and-dividends.json | `screens[2].widget.rows[0][3].answer` | key cell 25 Aug: 260.875 | correct | [RET] (split adjustment divides earlier closes by later ratios) |
| l2-splits-and-dividends.json | `screens[2].widget.rows[1][3].answer` | key cell 26 Aug: 264.305 | correct | [RET] (split adjustment divides earlier closes by later ratios) |
| l2-splits-and-dividends.json | `screens[2].widget.rows[2][3].answer` | key cell 27 Aug: 260.09 | correct | [RET] (split adjustment divides earlier closes by later ratios) |
| l2-splits-and-dividends.json | `screens[2].hints[0].text` | hint Only closes before the split change. | correct | [RET] (split adjustment divides earlier closes by later ratios) |
| l2-splits-and-dividends.json | `screens[2].hints[1].text` | hint Divide 25 and 26 August by 2. | correct | [RET] (split adjustment divides earlier closes by later ratios) |
| l2-splits-and-dividends.json | `screens[2].hints[2].text` | hint 260.88, 264.31 and, unchanged, 260.09. | correct | [RET] (split adjustment divides earlier closes by later ratios) |
| l2-splits-and-dividends.json | `screens[2].feedback.correct` | feedback The adjusted line has no cliff. | correct | [RET] (split adjustment divides earlier closes by later ratios) |
| l2-splits-and-dividends.json | `screens[2].feedback.generic` | feedback Not quite right. Divide each close before 27 August by 2; leave 27 August as printed. | correct | [RET] (split adjustment divides earlier closes by later ratios) |
| l2-splits-and-dividends.json | `screens[2].explain.text` | explain Dividing the earlier closes by 2 puts them in today's shares. Now 26 to 27 August reads £264.31 to £260.09, the real −1.6%. The adjusted line match... | correct | [RET] (split adjustment divides earlier closes by later ratios) |
| l2-splits-and-dividends.json | `screens[2].explain.canvas.caption` | explain Raw (thin) and split-adjusted (thick). | correct | [RET] (split adjustment divides earlier closes by later ratios) |
| l2-splits-and-dividends.json | `screens[3].prose` | S000 pays a dividend of £0.52 a share on 1 April 2019, its ex-date. Its close goes from £104.39 to £103.66. The holder keeps the share and receives... | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `screens[3].question` | What is S000's total return on 1 April 2019, in %? | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `screens[3].widget.answer` | key -0.00201 | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `screens[3].widget.accept` | accept −0.20%: $(103.66 + 0.52)/104.39 - 1 = -0.0020$. | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `screens[3].widget.wrong[0]` | slip price = -0.00699 | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `screens[3].widget.wrong[1]` | slip twice = 0.00297 | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `screens[3].widget.wrong[2]` | slip sign = 0.00201 | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `screens[3].hints[0].text` | hint Add the cash to the price on the ex-date. | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `screens[3].hints[1].text` | hint $103.66 + 0.52 = 104.18$. | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `screens[3].hints[2].text` | hint $104.18 / 104.39 - 1 = -0.0020$, or −0.20%. | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `screens[3].feedback.correct` | feedback −0.20%: a small fall, not the −0.70% the price shows. | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `screens[3].feedback.generic` | feedback Not quite right. Add the dividend to the ex-date close, then divide by the previous close. | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `screens[3].feedback.byKey.price` | feedback That is the price return. The holder also got £0.52 in cash. | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `screens[3].feedback.byKey.twice` | feedback You added the dividend twice. It is £0.52 once. | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `screens[3].feedback.byKey.sign` | feedback The price fell from £104.39 to £103.66 and only £0.52 came back, so the total return is still slightly below zero. A positive 0.20% books a small l... | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `screens[3].explain.text` | explain The price fell 0.70%, but £0.52 of that came back as cash. The total return is −0.20%. Over a year, half the shares in `make_panel()` pay four such... | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `screens[4].prose` | A hand panel with a two-for-one split on day 3 and a dividend on day 5. With split ratio $s_t$ on the ex-date, the total return is $$1 + R_t = s_t ... | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `screens[4].question` | Fill in the total returns. Write NaN where there is none. | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `screens[4].widget.rows[0][4].answer` | key cell 1: NaN | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `screens[4].widget.rows[1][4].answer` | key cell 2: 0.02 | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `screens[4].widget.rows[2][4].answer` | key cell 3: 0.011765 | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `screens[4].widget.rows[3][4].answer` | key cell 4: 0.011628 | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `screens[4].widget.rows[4][4].answer` | key cell 5: 0.00728 | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `screens[4].hints[0].text` | hint Day 1 has no previous close. | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `screens[4].hints[1].text` | hint Day 3: $2 \times 25.80 / 51.00 - 1$. | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `screens[4].hints[2].text` | hint NaN, 0.0200, 0.0118, 0.0116 and $(25.90 + 0.39)/26.10 - 1 = 0.0073$. | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `screens[4].feedback.correct` | feedback Every day is now a real return, and day 1 has none. | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `screens[4].feedback.generic` | feedback Not quite right. Multiply by $s_t$ on the split day, add $D_t$ on the dividend day, and leave day 1 empty. | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `screens[4].explain.text` | explain Day 3 is +1.18%, not −49.4%, because the holder now has twice the shares. Day 5 adds the £0.39 back. Day 1 has no previous close, so its return is ... | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `screens[5].prose` | `raw_close` and `split` are date-by-share frames; `split` is 1.0 except on an ex-date, where it is the ratio (2.0 for two for one). Each close is d... | correct | [RET]; [GRADER]; two extra wrong programs replayed (concepts C) |
| l2-splits-and-dividends.json | `screens[5].question` | Complete `split_adjust(raw_close, split)`. | correct | [RET]; [GRADER]; two extra wrong programs replayed (concepts C) |
| l2-splits-and-dividends.json | `screens[5].widget.solution` | code model solution: def split_adjust(raw_close, split): ... | correct | [RET]; [GRADER]; two extra wrong programs replayed (concepts C) |
| l2-splits-and-dividends.json | `screens[5].widget.how` | how Check runs 6 hidden tests: a hand frame with one split in each share, a share with two splits, a late listing (NaN before it lists, compared as −1)... | correct | [RET]; [GRADER]; two extra wrong programs replayed (concepts C) |
| l2-splits-and-dividends.json | `screens[5].widget.tests` | code 6 hidden tests; the solution passes and the starter fails | correct | [RET]; [GRADER]; two extra wrong programs replayed (concepts C) |
| l2-splits-and-dividends.json | `screens[5].hints[0].text` | hint `split[::-1].cumprod()[::-1]` is the product of ratios on or after each date. | correct | [RET]; [GRADER]; two extra wrong programs replayed (concepts C) |
| l2-splits-and-dividends.json | `screens[5].hints[1].text` | hint You need strictly after: move it up one row with `shift(-1)`. | correct | [RET]; [GRADER]; two extra wrong programs replayed (concepts C) |
| l2-splits-and-dividends.json | `screens[5].hints[2].text` | hint `later = split[::-1].cumprod()[::-1].shift(-1, fill_value=1.0)`. | correct | [RET]; [GRADER]; two extra wrong programs replayed (concepts C) |
| l2-splits-and-dividends.json | `screens[5].feedback.correct` | feedback Your adjusted closes match `adj_close` on the whole panel. | correct | [RET]; [GRADER]; two extra wrong programs replayed (concepts C) |
| l2-splits-and-dividends.json | `screens[5].feedback.generic` | feedback Some tests failed. Divide by the product of the ratios after each date, not on or after it. | correct | [RET]; [GRADER]; two extra wrong programs replayed (concepts C) |
| l2-splits-and-dividends.json | `screens[5].feedback.byKey.test-1` | feedback Check the split day itself: its close is already in new shares, so it is not divided by its own ratio. | correct | [RET]; [GRADER]; two extra wrong programs replayed (concepts C) |
| l2-splits-and-dividends.json | `screens[5].feedback.byKey.test-2` | feedback With two splits, a close before both is divided by $2 \times 3 = 6$. | correct | [RET]; [GRADER]; two extra wrong programs replayed (concepts C) |
| l2-splits-and-dividends.json | `screens[5].explain.text` | explain The product runs over later dates only, because the split-day close is already in new shares. The last close never changes, so adjusted and raw agr... | correct | [RET]; [GRADER]; two extra wrong programs replayed (concepts C) |
| l2-splits-and-dividends.json | `screens[6].prose` | `dividend` holds the cash per share on each ex-date, 0.0 elsewhere. `make_panel()` builds `ret` from exactly this identity, so your frame should ma... | correct | [RET]; [GRADER] |
| l2-splits-and-dividends.json | `screens[6].question` | Complete `total_return(raw_close, split, dividend)`. | correct | [RET]; [GRADER] |
| l2-splits-and-dividends.json | `screens[6].widget.solution` | code model solution: def total_return(raw_close, split, dividend): ... | correct | [RET]; [GRADER] |
| l2-splits-and-dividends.json | `screens[6].widget.how` | how Check runs 6 hidden tests: the five-day table from this lesson, its first row, and a split and a dividend on the same day. On `small` they then che... | correct | [RET]; [GRADER] |
| l2-splits-and-dividends.json | `screens[6].widget.tests` | code 6 hidden tests; the solution passes and the starter fails | correct | [RET]; [GRADER] |
| l2-splits-and-dividends.json | `screens[6].widget.mutants[0]` | mutant 0 on the first day: first fails test 1 | correct | [RET]; [GRADER] [round 1 fix text] |
| l2-splits-and-dividends.json | `screens[6].widget.mutants[1]` | mutant no split factor: first fails test 1 | correct | [RET]; [GRADER] [round 1 fix text] |
| l2-splits-and-dividends.json | `screens[6].widget.mutants[2]` | mutant the dividend added per old share: first fails test 3 | correct | [RET]; [GRADER] [round 1 fix text] |
| l2-splits-and-dividends.json | `screens[6].widget.mutants[3]` | mutant prices filled backwards: first fails test 4 | correct | [RET]; [GRADER] [round 1 fix text] |
| l2-splits-and-dividends.json | `screens[6].hints[0].text` | hint Frames align by date and share, so the formula is one line. | correct | [RET]; [GRADER] |
| l2-splits-and-dividends.json | `screens[6].hints[1].text` | hint `raw_close.shift(1)` is the previous close. | correct | [RET]; [GRADER] |
| l2-splits-and-dividends.json | `screens[6].hints[2].text` | hint `return split * (raw_close + dividend) / raw_close.shift(1) - 1`. | correct | [RET]; [GRADER] |
| l2-splits-and-dividends.json | `screens[6].feedback.correct` | feedback Your total returns rebuild the panel's `ret`. | correct | [RET]; [GRADER] |
| l2-splits-and-dividends.json | `screens[6].feedback.generic` | feedback Some tests failed. Multiply by `split`, add `dividend` to today's close, divide by yesterday's. | correct | [RET]; [GRADER] |
| l2-splits-and-dividends.json | `screens[6].feedback.byKey.test-1` | feedback Check the table. Day 1 has no previous close, so its return is NaN, not 0. On the split day, $1 + R = \text{split} \times (P_t + D_t)/P_{t-1}$. | correct | [RET]; [GRADER] [round 1 fix text] |
| l2-splits-and-dividends.json | `screens[6].feedback.byKey.test-3` | feedback Same day: the dividend is paid per new share, so $1 + R = 2 \times (39.5 + 0.5)/80 = 1$. | correct | [RET]; [GRADER] |
| l2-splits-and-dividends.json | `screens[6].feedback.byKey.test-4` | feedback On `small`, a share's first listed day has no previous close. Leave it NaN, and do not fill prices backwards. | correct | [RET]; [GRADER] [round 1 fix text] |
| l2-splits-and-dividends.json | `screens[6].explain.text` | explain On `make_panel()` the largest error against `ret` is $5 \times 10^{-16}$, rounding only. The same-day case gives 0: twice the shares at £39.50 plus... | correct | [RET]; [GRADER] |
| l2-splits-and-dividends.json | `screens[7].prose` | A researcher computes returns with `raw_close.pct_change()`. On `make_panel()` that gives 34 days below −40%. Six of them are shown, with the split... | correct | [RET]; [NUM] |
| l2-splits-and-dividends.json | `screens[7].question` | Tap every row where the holder really lost that much. | correct | [RET]; [NUM] |
| l2-splits-and-dividends.json | `screens[7].widget.answer` | key ["r0", "r2", "r4"] | correct | [RET]; [NUM] |
| l2-splits-and-dividends.json | `screens[7].widget.wrong[0]` | slip all = ["r0", "r1", "r2", "r3", "r4", "r5"] | correct | [RET]; [NUM] |
| l2-splits-and-dividends.json | `screens[7].hints[0].text` | hint A split day is not a loss. | correct | [RET]; [NUM] |
| l2-splits-and-dividends.json | `screens[7].hints[1].text` | hint Rows with a split ratio of 2 are splits. | correct | [RET]; [NUM] |
| l2-splits-and-dividends.json | `screens[7].hints[2].text` | hint S007, S120 and S024 have ratio 1: those are real losses, on the days the shares died. | correct | [RET]; [NUM] |
| l2-splits-and-dividends.json | `screens[7].feedback.correct` | feedback Three real losses and three splits. | correct | [RET]; [NUM] |
| l2-splits-and-dividends.json | `screens[7].feedback.generic` | feedback Not quite right. Keep the rows with a split ratio of 1. | correct | [RET]; [NUM] |
| l2-splits-and-dividends.json | `screens[7].feedback.byKey.all` | feedback You tapped every row. Three of them are two-for-one splits, where wealth barely moved. | correct | [RET]; [NUM] |
| l2-splits-and-dividends.json | `screens[7].feedback.byKey.r1` | feedback S089 split that day. The holder's return was −1.59%. | correct | [RET]; [NUM] |
| l2-splits-and-dividends.json | `screens[7].feedback.byKey.r3` | feedback S002 split that day. The real return was −0.80%. | correct | [RET]; [NUM] |
| l2-splits-and-dividends.json | `screens[7].feedback.byKey.r5` | feedback S016 split that day. The real return was −0.79%. | correct | [RET]; [NUM] |
| l2-splits-and-dividends.json | `screens[7].explain.text` | explain Of the 34 drops below −40%, 20 are deaths and 14 are splits. A reversal signal reads each split as a crash and buys the share. A momentum signal re... | correct | [RET]; [NUM] |
| l2-splits-and-dividends.json | `screens[8].prose` | The total return is the holder's wealth at $t$ over their wealth at $t - 1$. Order the steps, one justification per line. | correct | [RET] (derivation ordered line by line) |
| l2-splits-and-dividends.json | `screens[8].question` | Put the derivation in order. | correct | [RET] (derivation ordered line by line) |
| l2-splits-and-dividends.json | `screens[8].widget.answer` | key ["a", "b", "c", "d", "e"] | correct | [RET] (derivation ordered line by line) |
| l2-splits-and-dividends.json | `screens[8].widget.lines[0].text` | step Hold $n$ shares at the close of $t - 1$: wealth $n P_{t-1}$ | correct | [RET] (derivation ordered line by line) |
| l2-splits-and-dividends.json | `screens[8].widget.lines[1].text` | step A split of $s_t$ for one on $t$ turns them into $n s_t$ shares | correct | [RET] (derivation ordered line by line) |
| l2-splits-and-dividends.json | `screens[8].widget.lines[2].text` | step At the close of $t$ those shares are worth $n s_t P_t$ | correct | [RET] (derivation ordered line by line) |
| l2-splits-and-dividends.json | `screens[8].widget.lines[3].text` | step Each new share pays $D_t$ in cash: $n s_t D_t$ more | correct | [RET] (derivation ordered line by line) |
| l2-splits-and-dividends.json | `screens[8].widget.lines[4].text` | step $1 + R_t = \dfrac{n s_t (P_t + D_t)}{n P_{t-1}} = s_t \dfrac{P_t + D_t}{P_{t-1}}$, and $n$ cancels | correct | [RET] (derivation ordered line by line) |
| l2-splits-and-dividends.json | `screens[8].hints[0].text` | hint Start with what is held before the day. | correct | [RET] (derivation ordered line by line) |
| l2-splits-and-dividends.json | `screens[8].hints[1].text` | hint The split changes the count before anything is valued at $t$. | correct | [RET] (derivation ordered line by line) |
| l2-splits-and-dividends.json | `screens[8].hints[2].text` | hint Shares before, shares after the split, their value and the cash, then the ratio. | correct | [RET] (derivation ordered line by line) |
| l2-splits-and-dividends.json | `screens[8].feedback.correct` | feedback Wealth after over wealth before, with $n$ cancelling. | correct | [RET] (derivation ordered line by line) |
| l2-splits-and-dividends.json | `screens[8].feedback.generic` | feedback Not quite right. Count the shares first, then value them, then divide. | correct | [RET] (derivation ordered line by line) |
| l2-splits-and-dividends.json | `screens[8].feedback.byKey.e` | feedback The ratio needs both the value and the cash, so it comes last. | correct | [RET] (derivation ordered line by line) |
| l2-splits-and-dividends.json | `screens[8].explain.text` | explain The share count $n$ cancels, so the return does not depend on the position size. The split enters as a count, the dividend as cash. Lines 3 and 4 c... | correct | [RET] (derivation ordered line by line) |
| l2-splits-and-dividends.json | `screens[9].prose` | yfinance's "Adj Close" is adjusted for splits **and** dividends: past closes are scaled down by each later dividend too. A colleague downloads it a... | correct | yfinance documentation: Adj Close is adjusted for splits and dividends; 1.005^4 - 1 (concepts A) |
| l2-splits-and-dividends.json | `screens[9].question` | By about how much does this overstate the share's yearly return, in %? | correct | yfinance documentation: Adj Close is adjusted for splits and dividends; 1.005^4 - 1 (concepts A) |
| l2-splits-and-dividends.json | `screens[9].widget.answer` | key 0.0201 | correct | yfinance documentation: Adj Close is adjusted for splits and dividends; 1.005^4 - 1 (concepts A) |
| l2-splits-and-dividends.json | `screens[9].widget.accept` | accept About 2%: four dividends of 0.5% counted twice, $1.005^4 - 1 = 2.0\%$. | correct | yfinance documentation: Adj Close is adjusted for splits and dividends; 1.005^4 - 1 (concepts A) |
| l2-splits-and-dividends.json | `screens[9].widget.wrong[0]` | slip one = 0.005 | correct | yfinance documentation: Adj Close is adjusted for splits and dividends; 1.005^4 - 1 (concepts A) |
| l2-splits-and-dividends.json | `screens[9].widget.wrong[1]` | slip zero = 0 | correct | yfinance documentation: Adj Close is adjusted for splits and dividends; 1.005^4 - 1 (concepts A) |
| l2-splits-and-dividends.json | `screens[9].hints[0].text` | hint Each dividend is already inside Adj Close. | correct | yfinance documentation: Adj Close is adjusted for splits and dividends; 1.005^4 - 1 (concepts A) |
| l2-splits-and-dividends.json | `screens[9].hints[1].text` | hint Adding it again counts 0.5% once more each quarter. | correct | yfinance documentation: Adj Close is adjusted for splits and dividends; 1.005^4 - 1 (concepts A) |
| l2-splits-and-dividends.json | `screens[9].hints[2].text` | hint Four quarters: about $4 \times 0.5\% = 2\%$ a year. | correct | yfinance documentation: Adj Close is adjusted for splits and dividends; 1.005^4 - 1 (concepts A) |
| l2-splits-and-dividends.json | `screens[9].feedback.correct` | feedback About 2% a year, on every payer. | correct | yfinance documentation: Adj Close is adjusted for splits and dividends; 1.005^4 - 1 (concepts A) |
| l2-splits-and-dividends.json | `screens[9].feedback.generic` | feedback Not quite right. Count how many times each dividend enters the return. | correct | yfinance documentation: Adj Close is adjusted for splits and dividends; 1.005^4 - 1 (concepts A) |
| l2-splits-and-dividends.json | `screens[9].feedback.byKey.one` | feedback That is one quarter. The share pays four times a year. | correct | yfinance documentation: Adj Close is adjusted for splits and dividends; 1.005^4 - 1 (concepts A) |
| l2-splits-and-dividends.json | `screens[9].feedback.byKey.zero` | feedback Adj Close already includes the dividends, so adding them again is a second count. | correct | yfinance documentation: Adj Close is adjusted for splits and dividends; 1.005^4 - 1 (concepts A) |
| l2-splits-and-dividends.json | `screens[9].explain.text` | explain Each dividend is counted twice, so payers gain about 2% a year that nobody earned. The course's note keeps raw and adjusted prices both. Raw prices... | correct | yfinance documentation: Adj Close is adjusted for splits and dividends; 1.005^4 - 1 (concepts A) |
| l2-splits-and-dividends.json | `screens[10].prose` | A fund's vendor once sent a two-for-one split a day late. Overnight a share's raw close halved with no split record. The reversal signal saw a −50%... | correct | data-quality control on unexplained moves; [NUM] |
| l2-splits-and-dividends.json | `screens[10].question` | Which check would have stopped the trade? | correct | data-quality control on unexplained moves; [NUM] |
| l2-splits-and-dividends.json | `screens[10].widget.options[0].text` | key option Hold any unexplained drop below −40% for a check | correct | data-quality control on unexplained moves; [NUM] |
| l2-splits-and-dividends.json | `screens[10].widget.options[1].text` | wrong option Winsorise daily returns at ±40% | correct | data-quality control on unexplained moves; [NUM] |
| l2-splits-and-dividends.json | `screens[10].widget.options[1].why` | why Clipping keeps a −40% day that never happened. The signal still buys. | correct | data-quality control on unexplained moves; [NUM] |
| l2-splits-and-dividends.json | `screens[10].widget.options[2].text` | wrong option Take adjusted prices from a second vendor instead | correct | data-quality control on unexplained moves; [NUM] |
| l2-splits-and-dividends.json | `screens[10].widget.options[2].why` | why A second vendor can be late too. Without a check, nobody notices which one is wrong. | correct | data-quality control on unexplained moves; [NUM] |
| l2-splits-and-dividends.json | `screens[10].widget.options[3].text` | wrong option Drop any share with a gap in its history | correct | data-quality control on unexplained moves; [NUM] |
| l2-splits-and-dividends.json | `screens[10].widget.options[3].why` | why This share had no gap. Dropping shares also drops their real returns. | correct | data-quality control on unexplained moves; [NUM] |
| l2-splits-and-dividends.json | `screens[10].hints[0].text` | hint Which number in the file was impossible without a split? | correct | data-quality control on unexplained moves; [NUM] |
| l2-splits-and-dividends.json | `screens[10].hints[1].text` | hint A −50% close with no news, no split and no delisting. | correct | data-quality control on unexplained moves; [NUM] |
| l2-splits-and-dividends.json | `screens[10].hints[2].text` | hint Flag large moves that no corporate action explains, and stop the signal until they are checked. | correct | data-quality control on unexplained moves; [NUM] |
| l2-splits-and-dividends.json | `screens[10].feedback.correct` | feedback Large moves with no corporate action are held for a check. | correct | data-quality control on unexplained moves; [NUM] |
| l2-splits-and-dividends.json | `screens[10].feedback.generic` | feedback Not quite right. Look for the check that would notice a halving with no split record. | correct | data-quality control on unexplained moves; [NUM] |
| l2-splits-and-dividends.json | `screens[10].feedback.byKey.wins` | feedback Clipping hides the error; it does not remove it. | correct | data-quality control on unexplained moves; [NUM] |
| l2-splits-and-dividends.json | `screens[10].feedback.byKey.second` | feedback Two sources help only if something compares them and stops on a mismatch. | correct | data-quality control on unexplained moves; [NUM] |
| l2-splits-and-dividends.json | `screens[10].feedback.byKey.drop` | feedback The share's history had no gap, so this check passes it. | correct | data-quality control on unexplained moves; [NUM] |
| l2-splits-and-dividends.json | `screens[10].explain.text` | explain Real crashes of 40% are rare and usually have news or a delisting behind them. A rule that holds such days for a person costs a day's delay. Our pa... | correct | data-quality control on unexplained moves; [NUM] |
| l2-splits-and-dividends.json | `quiz[0].prose` | A share closes at £90 on Monday. On Tuesday it splits three for one and closes at £30.60. | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `quiz[0].question` | What is Tuesday's total return, in %? | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `quiz[0].widget.answer` | key 0.02 | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `quiz[0].widget.accept` | accept 2%: $3 \times 30.60 / 90 - 1 = 0.02$. | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `quiz[0].widget.wrong[0]` | slip raw = -0.66 | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `quiz[0].feedback.correct` | feedback 2%: three shares at £30.60 are worth £91.80. | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `quiz[0].feedback.generic` | feedback Not quite right. Multiply by the split ratio, 3. | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `quiz[0].feedback.byKey.raw` | feedback That is the raw-close change. The holder has three times the shares. | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `quiz[0].explain.text` | explain One old share became three, worth $3 \times £30.60 = £91.80$ against £90. The return is $91.80/90 - 1 = 2\%$. | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `quiz[1].prose` | Edge case. A share lists on 3 June. Its first close is £12.00. | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `quiz[1].question` | What should its total return on 3 June be? | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `quiz[1].widget.options[0].text` | key option NaN: there is no previous close | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `quiz[1].widget.options[1].text` | wrong option 0: nothing happened yet | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `quiz[1].widget.options[1].why` | why A 0 says the share was held and did not move. Nobody held it before 3 June. | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `quiz[1].widget.options[2].text` | wrong option Its return from the offer price | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `quiz[1].widget.options[2].why` | why The offer price is not a close in the panel. Our rule needs the previous close. | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `quiz[1].widget.options[3].text` | wrong option Drop the row | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `quiz[1].widget.options[3].why` | why The row holds the first close, which the next day's return needs. | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `quiz[1].feedback.correct` | feedback NaN: no previous close, no return. | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `quiz[1].feedback.generic` | feedback Not quite right. The return needs $P_{t-1}$. | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `quiz[1].explain.text` | explain The formula divides by the previous close, and there is none. NaN keeps the first day out of every average. A 0 would add a fake flat day. | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `quiz[2].prose` | A share closes at £40.00, then goes ex-dividend at £0.80 a share and closes at £39.40. | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `quiz[2].question` | What is its total return on the ex-date, in %? | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `quiz[2].widget.answer` | key 0.005 | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `quiz[2].widget.accept` | accept 0.5%: $(39.40 + 0.80)/40.00 - 1 = 0.005$. | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `quiz[2].widget.wrong[0]` | slip price = -0.015 | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `quiz[2].feedback.correct` | feedback +0.5%, though the price fell 1.5%. | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `quiz[2].feedback.generic` | feedback Not quite right. Add the dividend to the ex-date close. | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `quiz[2].feedback.byKey.price` | feedback That is the price return. Add the £0.80 the holder received. | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `quiz[2].explain.text` | explain The price fell £0.60, but the holder received £0.80 in cash. Wealth rose from £40.00 to £40.20, so the total return is +0.5%. | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `quiz[3].prose` | A share split two for one in 2022. Its raw closes were £300 in 2021 and £160 today. | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `quiz[3].question` | What is the split-adjusted 2021 close, in £? | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `quiz[3].widget.answer` | key 150 | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `quiz[3].widget.accept` | accept £150: $300 / 2$. | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `quiz[3].widget.wrong[0]` | slip times = 600 | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `quiz[3].widget.wrong[1]` | slip raw = 300 | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `quiz[3].feedback.correct` | feedback £150: in today's shares, the share rose from £150 to £160. | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `quiz[3].feedback.generic` | feedback Not quite right. Divide closes before the split by its ratio. | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `quiz[3].feedback.byKey.times` | feedback You multiplied. Earlier closes are divided by the ratio. | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `quiz[3].feedback.byKey.raw` | feedback The 2021 close is in old shares. Divide it by 2. | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `quiz[3].explain.text` | explain Adjusting puts 2021 in today's shares: £150. The share rose 6.7%, not fell 47%. | correct | [RET] (concepts A) |
| l2-splits-and-dividends.json | `summary.ideas[0]` | summary A split changes the share count, not the holder's wealth: divide every earlier close by the ratio. | correct | [RET] |
| l2-splits-and-dividends.json | `summary.ideas[1]` | summary A dividend drops the price and pays cash: the total return adds the cash back on the ex-date. | correct | [RET] |
| l2-splits-and-dividends.json | `summary.ideas[2]` | summary Returns come from adjusted prices; keep the raw ones too, and flag big moves with no corporate action. | correct | [RET] |
| l2-splits-and-dividends.json | `summary.formula.tex` | summary 1 + R_t = s_t \, \dfrac{P_t + D_t}{P_{t-1}} | correct | [RET] |
| l2-splits-and-dividends.json | `summary.formula.note` | summary Raw close $P$, cash dividend $D$ per new share, split ratio $s$ on the ex-date. | correct | [RET] |
| l2-splits-and-dividends.json | `summary.trap` | summary Computing returns from raw closes: every split becomes a −50% day that signals then trade. | correct | [RET] |
| l3-including-the-dead.json | `objectives[0]` | objective Keep delisted shares in the universe to avoid survivorship bias. | correct | [SURV] |
| l3-including-the-dead.json | `objectives[1]` | objective Measure the survivorship gap and list each delisting return. | correct | [SURV] |
| l3-including-the-dead.json | `screens[0].prose` | Take the equal-weighted daily return of `make_panel()` and annualise its mean (times 252). Once over every share listed that day, and once over onl... | correct | [SURV]; [NUM] |
| l3-including-the-dead.json | `screens[0].question` | Why is the survivors' number higher? | correct | [SURV]; [NUM] |
| l3-including-the-dead.json | `screens[0].widget.options[0].text` | key option It leaves out the 20 shares that died, and the large losses on their last days | correct | [SURV]; [NUM] |
| l3-including-the-dead.json | `screens[0].widget.options[1].text` | wrong option Chance: two samples of the same market differ | correct | [SURV]; [NUM] |
| l3-including-the-dead.json | `screens[0].widget.options[1].why` | why The survivors are not a random sample. They are chosen by not dying, so their worst days are missing. | correct | [SURV]; [NUM] |
| l3-including-the-dead.json | `screens[0].widget.options[2].text` | wrong option Today's 180 include the late listings, which did better | correct | [SURV]; [NUM] |
| l3-including-the-dead.json | `screens[0].widget.options[2].why` | why Both groups include the 20 late listings. What differs is the 20 deaths. | correct | [SURV]; [NUM] |
| l3-including-the-dead.json | `screens[0].widget.options[3].text` | wrong option Fewer shares give a noisier, higher average | correct | [SURV]; [NUM] |
| l3-including-the-dead.json | `screens[0].widget.options[3].why` | why Fewer shares give a noisier average, not a higher one. The gap has a direction. | correct | [SURV]; [NUM] |
| l3-including-the-dead.json | `screens[0].hints[0].text` | hint Which shares are in the first bar but not the second? | correct | [SURV]; [NUM] |
| l3-including-the-dead.json | `screens[0].hints[1].text` | hint They are the shares that stopped trading before the end. | correct | [SURV]; [NUM] |
| l3-including-the-dead.json | `screens[0].hints[2].text` | hint The 20 dead shares, each with a −50% to −100% last day, are only in the first bar. | correct | [SURV]; [NUM] |
| l3-including-the-dead.json | `screens[0].feedback.correct` | feedback Leaving out the dead removes their worst days. | correct | [SURV]; [NUM] |
| l3-including-the-dead.json | `screens[0].feedback.generic` | feedback Not quite right. Ask which shares the second bar leaves out. | correct | [SURV]; [NUM] |
| l3-including-the-dead.json | `screens[0].feedback.byKey.luck` | feedback The survivors are picked by surviving, so the gap is a bias, not noise. | correct | [SURV]; [NUM] |
| l3-including-the-dead.json | `screens[0].feedback.byKey.late` | feedback Late listings are in both groups. Only the dead differ. | correct | [SURV]; [NUM] |
| l3-including-the-dead.json | `screens[0].feedback.byKey.fewer` | feedback Removing shares at random would not raise the mean. Removing the ones that died does. | correct | [SURV]; [NUM] |
| l3-including-the-dead.json | `screens[0].explain.text` | explain Every listed share earns 11.28% a year; the 180 survivors earn 13.01%. The 1.73-point gap is **survivorship bias**: a study of today's survivors dr... | correct | [SURV]; [NUM] |
| l3-including-the-dead.json | `screens[1].prose` | The lines are £100 invested in each equal-weighted group, rebalanced daily. Slide through the weeks and watch the two lines part as shares die. | correct | [NUM] |
| l3-including-the-dead.json | `screens[1].question` | On the last day, how much more is £100 worth in today's 180 than in every listed share, in £? | correct | [NUM] |
| l3-including-the-dead.json | `screens[1].canvas.caption` | {{dd[w]}}: {{n[w]}} listed, {{k[w]}} deaths so far. Today's 180: £{{fixed(s[w], 2)}}. Everyone: £{{fixed(a[w], 2)}}. | correct | [NUM] |
| l3-including-the-dead.json | `screens[1].widget.answer` | key 14.89 | correct | [NUM] |
| l3-including-the-dead.json | `screens[1].widget.accept` | accept £14.89: £179.06 against £164.17. | correct | [NUM] |
| l3-including-the-dead.json | `screens[1].widget.wrong[0]` | slip surv = 179.06 | correct | [NUM] |
| l3-including-the-dead.json | `screens[1].widget.wrong[1]` | slip all = 164.17 | correct | [NUM] |
| l3-including-the-dead.json | `screens[1].hints[0].text` | hint Slide to the last week. | correct | [NUM] |
| l3-including-the-dead.json | `screens[1].hints[1].text` | hint Today's 180 end at £179.06. | correct | [NUM] |
| l3-including-the-dead.json | `screens[1].hints[2].text` | hint £179.06 − £164.17 = £14.89. | correct | [NUM] |
| l3-including-the-dead.json | `screens[1].feedback.correct` | feedback A gap of £14.89 on £100 in under five years. | correct | [NUM] |
| l3-including-the-dead.json | `screens[1].feedback.generic` | feedback Not quite right. Read both values on the last day and subtract. | correct | [NUM] |
| l3-including-the-dead.json | `screens[1].feedback.byKey.surv` | feedback That is the survivors alone. Subtract the everyone line. | correct | [NUM] |
| l3-including-the-dead.json | `screens[1].feedback.byKey.all` | feedback That is the everyone line. Subtract it from the survivors' value. | correct | [NUM] |
| l3-including-the-dead.json | `screens[1].explain.text` | explain Each death knocks the everyone line down by its last-day loss divided by about 187 shares. The survivors' line never takes those hits. After 20 dea... | correct | [NUM] |
| l3-including-the-dead.json | `screens[2].prose` | S007 is delisted after 2 October 2023. On that last day its price falls from £446.84 to £28.98, a return of −93.52%. That last return is the **deli... | correct | [SURV] (the delisting return belongs to the holder) |
| l3-including-the-dead.json | `screens[2].question` | What should the panel hold for S007 on 2 October and after? | correct | [SURV] (the delisting return belongs to the holder) |
| l3-including-the-dead.json | `screens[2].widget.options[0].text` | key option −0.9352 on 2 October; NaN after, and out of the universe from 3 October | correct | [SURV] (the delisting return belongs to the holder) |
| l3-including-the-dead.json | `screens[2].widget.options[1].text` | wrong option Remove S007 from the panel: it no longer exists | correct | [SURV] (the delisting return belongs to the holder) |
| l3-including-the-dead.json | `screens[2].widget.options[1].why` | why You dropped the share. Its holders earned every return up to and including −93.52%; removing them is survivorship bias. | correct | [SURV] (the delisting return belongs to the holder) |
| l3-including-the-dead.json | `screens[2].widget.options[2].text` | wrong option NaN on 2 October too: the last price is unreliable | correct | [SURV] (the delisting return belongs to the holder) |
| l3-including-the-dead.json | `screens[2].widget.options[2].why` | why You dropped only the last day. That one return carries most of the loss a holder took. | correct | [SURV] (the delisting return belongs to the holder) |
| l3-including-the-dead.json | `screens[2].widget.options[3].text` | wrong option −0.9352 on 2 October, then 0 every day to the end | correct | [SURV] (the delisting return belongs to the holder) |
| l3-including-the-dead.json | `screens[2].widget.options[3].why` | why Zeros after death keep a share nobody can trade in every average. NaN says it is gone. | correct | [SURV] (the delisting return belongs to the holder) |
| l3-including-the-dead.json | `screens[2].hints[0].text` | hint A holder on 1 October lost 93.52% the next day. | correct | [SURV] (the delisting return belongs to the holder) |
| l3-including-the-dead.json | `screens[2].hints[1].text` | hint The last day stays; the days after have no price. | correct | [SURV] (the delisting return belongs to the holder) |
| l3-including-the-dead.json | `screens[2].hints[2].text` | hint Keep −0.9352 on 2 October and NaN after; the universe drops S007 from 3 October. | correct | [SURV] (the delisting return belongs to the holder) |
| l3-including-the-dead.json | `screens[2].feedback.correct` | feedback The loss stays, and the share leaves the day after. | correct | [SURV] (the delisting return belongs to the holder) |
| l3-including-the-dead.json | `screens[2].feedback.generic` | feedback Not quite right. Keep the loss a holder took, and nothing after it. | correct | [SURV] (the delisting return belongs to the holder) |
| l3-including-the-dead.json | `screens[2].feedback.byKey.drop` | feedback Removing the share erases a 93.52% loss that a holder really took. | correct | [SURV] (the delisting return belongs to the holder) |
| l3-including-the-dead.json | `screens[2].feedback.byKey.nanlast` | feedback The last day is where the loss is. NaN there hides it. | correct | [SURV] (the delisting return belongs to the holder) |
| l3-including-the-dead.json | `screens[2].feedback.byKey.zero` | feedback After 2 October nobody can hold S007, so it must not sit in averages as a flat line. | correct | [SURV] (the delisting return belongs to the holder) |
| l3-including-the-dead.json | `screens[2].explain.text` | explain S007's −93.52% stays on 2 October, so any portfolio holding it that day takes the loss. From 3 October it is NaN and out of the universe, as lesson... | correct | [SURV] (the delisting return belongs to the holder) |
| l3-including-the-dead.json | `screens[3].prose` | We ran a 12-minus-1 momentum study on 47 monthly dates: rank shares by their return from 12 months to 1 month ago, then measure the next 21 days. O... | correct | [NUM]; [SURV] |
| l3-including-the-dead.json | `screens[3].question` | By how many percentage points does the survivors' study overstate the top fifth's yearly return? | correct | [NUM]; [SURV] |
| l3-including-the-dead.json | `screens[3].widget.answer` | key 2.02 | correct | [NUM]; [SURV] |
| l3-including-the-dead.json | `screens[3].widget.accept` | accept 2.02 points: 20.68% − 18.66%. | correct | [NUM]; [SURV] |
| l3-including-the-dead.json | `screens[3].widget.wrong[0]` | slip bottom = 2.88 | correct | [NUM]; [SURV] |
| l3-including-the-dead.json | `screens[3].widget.wrong[1]` | slip spread = -0.86 | correct | [NUM]; [SURV] |
| l3-including-the-dead.json | `screens[3].hints[0].text` | hint Compare the two 'Top fifth' cells. | correct | [NUM]; [SURV] |
| l3-including-the-dead.json | `screens[3].hints[1].text` | hint 20.68% against 18.66%. | correct | [NUM]; [SURV] |
| l3-including-the-dead.json | `screens[3].hints[2].text` | hint 20.68 − 18.66 = 2.02 points. | correct | [NUM]; [SURV] |
| l3-including-the-dead.json | `screens[3].feedback.correct` | feedback A long-only momentum book would look 2 points a year better than it was. | correct | [NUM]; [SURV] |
| l3-including-the-dead.json | `screens[3].feedback.generic` | feedback Not quite right. Subtract the top fifth on everyone from the top fifth on today's 180. | correct | [NUM]; [SURV] |
| l3-including-the-dead.json | `screens[3].feedback.byKey.bottom` | feedback That is the bottom fifth's gap. The question asks about the top fifth. | correct | [NUM]; [SURV] |
| l3-including-the-dead.json | `screens[3].feedback.byKey.spread` | feedback That is the change in top minus bottom. The question is the top fifth alone. | correct | [NUM]; [SURV] |
| l3-including-the-dead.json | `screens[3].explain.text` | explain Both fifths look 2 to 3 points better on survivors, so the long-short spread barely moves here. That is because `make_panel()` kills shares at rand... | correct | [NUM]; [SURV] |
| l3-including-the-dead.json | `screens[4].prose` | Free vendors often keep a dead share's history but drop its delisting return. Research databases such as CRSP carry it. Here is our panel's mean ye... | correct | [SURV]; [NUM] (concepts A for the ratio) |
| l3-including-the-dead.json | `screens[4].question` | What share of the 1.73-point survivorship gap comes back from dropping just those 20 returns, in %? | correct | [SURV]; [NUM] (concepts A for the ratio) |
| l3-including-the-dead.json | `screens[4].widget.answer` | key 0.873 | correct | [SURV]; [NUM] (concepts A for the ratio) |
| l3-including-the-dead.json | `screens[4].widget.accept` | accept 87%: $(12.79 - 11.28) / (13.01 - 11.28) = 1.51 / 1.73$. | correct | [SURV]; [NUM] (concepts A for the ratio) |
| l3-including-the-dead.json | `screens[4].widget.wrong[0]` | slip points = 0.0151 | correct | [SURV]; [NUM] (concepts A for the ratio) |
| l3-including-the-dead.json | `screens[4].widget.wrong[1]` | slip inverse = 0.127 | correct | [SURV]; [NUM] (concepts A for the ratio) |
| l3-including-the-dead.json | `screens[4].hints[0].text` | hint Compare the middle row's distance from the first with the full gap. | correct | [SURV]; [NUM] (concepts A for the ratio) |
| l3-including-the-dead.json | `screens[4].hints[1].text` | hint Dropping the 20 returns adds 1.51 points; the full gap is 1.73. | correct | [SURV]; [NUM] (concepts A for the ratio) |
| l3-including-the-dead.json | `screens[4].hints[2].text` | hint $1.51 / 1.73 = 0.873$, about 87%. | correct | [SURV]; [NUM] (concepts A for the ratio) |
| l3-including-the-dead.json | `screens[4].feedback.correct` | feedback Nearly all of the bias sits in 20 numbers. | correct | [SURV]; [NUM] (concepts A for the ratio) |
| l3-including-the-dead.json | `screens[4].feedback.generic` | feedback Not quite right. Divide the middle row's rise by the whole gap. | correct | [SURV]; [NUM] (concepts A for the ratio) |
| l3-including-the-dead.json | `screens[4].feedback.byKey.points` | feedback 1.51 is the rise in points. The question asks what share of the 1.73-point gap that is. | correct | [SURV]; [NUM] (concepts A for the ratio) |
| l3-including-the-dead.json | `screens[4].feedback.byKey.inverse` | feedback That is the part that does not come back. Divide 1.51 by 1.73. | correct | [SURV]; [NUM] (concepts A for the ratio) |
| l3-including-the-dead.json | `screens[4].explain.text` | explain Twenty last-day returns carry 87% of the bias. When a vendor has none, fill it with a stated, conservative guess: Shumway (1997) found about −30% f... | correct | [SURV]; [NUM] (concepts A for the ratio) |
| l3-including-the-dead.json | `screens[5].prose` | A cleaning script moved four shares out of the study for having NaN in their histories. † died during the study, ‡ listed in 2020, ◆ first trades i... | correct | [SURV] (NaN before listing against NaN after death) |
| l3-including-the-dead.json | `screens[5].question` | Which shares belong in the study? | correct | [SURV] (NaN before listing against NaN after death) |
| l3-including-the-dead.json | `screens[5].widget.answer` | key {"study": ["s000", "s001", "s002", "s003", "s004", "s005", "s006", "s008", "s007", "s012", "s039"], "dropped": ["new1"]} | correct | [SURV] (NaN before listing against NaN after death) |
| l3-including-the-dead.json | `screens[5].hints[0].text` | hint NaN can mean dead, not yet listed, or never in the period. | correct | [SURV] (NaN before listing against NaN after death) |
| l3-including-the-dead.json | `screens[5].hints[1].text` | hint S007 and S012 traded until they died; S039 traded from 2020. | correct | [SURV] (NaN before listing against NaN after death) |
| l3-including-the-dead.json | `screens[5].hints[2].text` | hint Move S007, S012 and S039 back; NEW1 never traded in the study, so it stays out. | correct | [SURV] (NaN before listing against NaN after death) |
| l3-including-the-dead.json | `screens[5].feedback.correct` | feedback Dead and late shares back in; only the one with no data in the period stays out. | correct | [SURV] (NaN before listing against NaN after death) |
| l3-including-the-dead.json | `screens[5].feedback.generic` | feedback Not quite right. Bring back every share that traded at some point in the study. | correct | [SURV] (NaN before listing against NaN after death) |
| l3-including-the-dead.json | `screens[5].feedback.byKey.s007` | feedback S007 traded from 2019 until it died in October 2023. Its holders' losses belong in the study. | correct | [SURV] (NaN before listing against NaN after death) |
| l3-including-the-dead.json | `screens[5].feedback.byKey.s012` | feedback S012 traded until January 2022. Leaving it out drops an 82.89% loss. | correct | [SURV] (NaN before listing against NaN after death) |
| l3-including-the-dead.json | `screens[5].feedback.byKey.s039` | feedback S039's NaN before May 2020 means not yet listed, not dead. It belongs in from its listing. | correct | [SURV] (NaN before listing against NaN after death) |
| l3-including-the-dead.json | `screens[5].feedback.byKey.new1` | feedback NEW1 first trades after the study ends, so it has no returns to study. | correct | [SURV] (NaN before listing against NaN after death) |
| l3-including-the-dead.json | `screens[5].explain.text` | explain NaN before a listing means not yet; NaN after a last day means dead. Both kinds of share were investable for part of the study, so both stay in. On... | correct | [SURV] (NaN before listing against NaN after death) |
| l3-including-the-dead.json | `screens[6].prose` | `ret` is the date-by-share return frame, NaN where a share is not listed; `listed` is the matching boolean frame. `mean(axis=1)` averages across th... | correct | [GRADER]; two extra wrong programs replayed (concepts C) |
| l3-including-the-dead.json | `screens[6].question` | Complete `survivorship_gap(ret, listed)`. | correct | [GRADER]; two extra wrong programs replayed (concepts C) |
| l3-including-the-dead.json | `screens[6].widget.solution` | code model solution: def survivorship_gap(ret, listed): ... | correct | [GRADER]; two extra wrong programs replayed (concepts C) |
| l3-including-the-dead.json | `screens[6].widget.how` | how Check runs 5 hidden tests: two hand frames (one with a death, one with a late listing), `small`, the full `make_panel()`, and that the values are p... | correct | [GRADER]; two extra wrong programs replayed (concepts C) |
| l3-including-the-dead.json | `screens[6].widget.tests` | code 5 hidden tests; the solution passes and the starter fails | correct | [GRADER]; two extra wrong programs replayed (concepts C) |
| l3-including-the-dead.json | `screens[6].hints[0].text` | hint Average across shares each day, then over days. | correct | [GRADER]; two extra wrong programs replayed (concepts C) |
| l3-including-the-dead.json | `screens[6].hints[1].text` | hint For the survivors, select the columns where `alive` is True. | correct | [GRADER]; two extra wrong programs replayed (concepts C) |
| l3-including-the-dead.json | `screens[6].hints[2].text` | hint `everyone = ret.mean(axis=1).mean() * 252` and `survivors = ret.loc[:, alive].mean(axis=1).mean() * 252`; round each with `float`. | correct | [GRADER]; two extra wrong programs replayed (concepts C) |
| l3-including-the-dead.json | `screens[6].feedback.correct` | feedback (0.1128, 0.1301) on the full panel. | correct | [GRADER]; two extra wrong programs replayed (concepts C) |
| l3-including-the-dead.json | `screens[6].feedback.generic` | feedback Some tests failed. Average across shares each day (`axis=1`), then over days, times 252. | correct | [GRADER]; two extra wrong programs replayed (concepts C) |
| l3-including-the-dead.json | `screens[6].feedback.byKey.test-1` | feedback Day 1 averages 0.01 and −0.5. Day 2 and 3 have only A. | correct | [GRADER]; two extra wrong programs replayed (concepts C) |
| l3-including-the-dead.json | `screens[6].feedback.byKey.test-5` | feedback Return plain floats: `round(float(x), 4)`. | correct | [GRADER]; two extra wrong programs replayed (concepts C) |
| l3-including-the-dead.json | `screens[6].explain.text` | explain On `small` the gap is larger, 8.26% against 16.54%: its 3 deaths in 30 shares come in 300 days, not 1,260. The size of the bias depends on how ofte... | correct | [GRADER]; two extra wrong programs replayed (concepts C) |
| l3-including-the-dead.json | `screens[7].prose` | The research note must say how dead shares were handled, so the pipeline lists them. A share dies if it was listed at some point and is not listed ... | correct | [GRADER] |
| l3-including-the-dead.json | `screens[7].question` | Complete `delisting_return_kept(ret, listed)`. | correct | [GRADER] |
| l3-including-the-dead.json | `screens[7].canvas.caption` | B and D die; C lists late. | correct | [GRADER] |
| l3-including-the-dead.json | `screens[7].widget.solution` | code model solution: def delisting_return_kept(ret, listed): ... | correct | [GRADER] |
| l3-including-the-dead.json | `screens[7].widget.how` | how Check runs 5 hidden tests: the table shown, a frame with no deaths, `small`, and the count and first three deaths of `make_panel()`. Lists of tuple... | correct | [GRADER] |
| l3-including-the-dead.json | `screens[7].widget.tests` | code 5 hidden tests; the solution passes and the starter fails | correct | [GRADER] |
| l3-including-the-dead.json | `screens[7].widget.mutants[0]` | mutant a late listing counted as a death: first fails test 1 | correct | [GRADER] [round 1 fix text] |
| l3-including-the-dead.json | `screens[7].widget.mutants[1]` | mutant the return before the last day: first fails test 1 | correct | [GRADER] [round 1 fix text] |
| l3-including-the-dead.json | `screens[7].hints[0].text` | hint A share dies when `listed[name].iloc[-1]` is False but it was listed at some point. | correct | [GRADER] |
| l3-including-the-dead.json | `screens[7].hints[1].text` | hint `days[-1]` is its last listed date. | correct | [GRADER] |
| l3-including-the-dead.json | `screens[7].hints[2].text` | hint `if len(days) and not listed[name].iloc[-1]:` append `(name, days[-1].strftime("%Y-%m-%d"), round(float(ret.loc[days[-1], name]), 4))`. | correct | [GRADER] |
| l3-including-the-dead.json | `screens[7].feedback.correct` | feedback Every death, with its last day and its last return. | correct | [GRADER] |
| l3-including-the-dead.json | `screens[7].feedback.generic` | feedback Some tests failed. Skip shares listed on the last day, and read the return on the last listed date. | correct | [GRADER] |
| l3-including-the-dead.json | `screens[7].feedback.byKey.test-1` | feedback On the table: B dies on 3 January at −0.75 and D on 4 January at −1.0. C is a late listing, not a death. | correct | [GRADER] |
| l3-including-the-dead.json | `screens[7].explain.text` | explain On `make_panel()` the list has 20 deaths, with last returns from −54.87% to −93.52%. A share that lists and dies inside the study, like D, counts. ... | correct | [GRADER] |
| l3-including-the-dead.json | `screens[8].prose` | A colleague wants a panel with no gaps, so after each death the price is carried forward and the return filled with 0. The line shows S007 treated ... | correct | [SURV]; a zero-filled dead share dilutes every average; [NUM] |
| l3-including-the-dead.json | `screens[8].question` | What is wrong with the filled panel? | correct | [SURV]; a zero-filled dead share dilutes every average; [NUM] |
| l3-including-the-dead.json | `screens[8].widget.options[0].text` | key option Dead shares stay in every average and universe as flat lines nobody could trade | correct | [SURV]; a zero-filled dead share dilutes every average; [NUM] |
| l3-including-the-dead.json | `screens[8].widget.options[1].text` | wrong option Nothing: a lower number is the conservative choice | correct | [SURV]; a zero-filled dead share dilutes every average; [NUM] |
| l3-including-the-dead.json | `screens[8].widget.options[1].why` | why You read lower as safer. The number is wrong, not cautious: it averages in returns of a share that does not exist. | correct | [SURV]; a zero-filled dead share dilutes every average; [NUM] |
| l3-including-the-dead.json | `screens[8].widget.options[2].text` | wrong option It brings back survivorship bias | correct | [SURV]; a zero-filled dead share dilutes every average; [NUM] |
| l3-including-the-dead.json | `screens[8].widget.options[2].why` | why The delisting returns are still there. The new error is the days after them. | correct | [SURV]; a zero-filled dead share dilutes every average; [NUM] |
| l3-including-the-dead.json | `screens[8].widget.options[3].text` | wrong option Nothing: a share with no trades has a return of 0 | correct | [SURV]; a zero-filled dead share dilutes every average; [NUM] |
| l3-including-the-dead.json | `screens[8].widget.options[3].why` | why A share with no trades has no return. 0 claims someone held it and it did not move. | correct | [SURV]; a zero-filled dead share dilutes every average; [NUM] |
| l3-including-the-dead.json | `screens[8].hints[0].text` | hint After 2 October, could anyone buy or sell S007? | correct | [SURV]; a zero-filled dead share dilutes every average; [NUM] |
| l3-including-the-dead.json | `screens[8].hints[1].text` | hint The filled share has a price and a return every day. | correct | [SURV]; a zero-filled dead share dilutes every average; [NUM] |
| l3-including-the-dead.json | `screens[8].hints[2].text` | hint It stays in the universe and in each day's average, though it cannot be traded. | correct | [SURV]; a zero-filled dead share dilutes every average; [NUM] |
| l3-including-the-dead.json | `screens[8].feedback.correct` | feedback After death the share must be absent, not flat. | correct | [SURV]; a zero-filled dead share dilutes every average; [NUM] |
| l3-including-the-dead.json | `screens[8].feedback.generic` | feedback Not quite right. Ask whether anyone could hold S007 after 2 October. | correct | [SURV]; a zero-filled dead share dilutes every average; [NUM] |
| l3-including-the-dead.json | `screens[8].feedback.byKey.fine` | feedback Lower is not safer here. It is a different, wrong average that includes a share that no longer exists. | correct | [SURV]; a zero-filled dead share dilutes every average; [NUM] |
| l3-including-the-dead.json | `screens[8].feedback.byKey.bias` | feedback The last-day losses are kept. The error is everything after them. | correct | [SURV]; a zero-filled dead share dilutes every average; [NUM] |
| l3-including-the-dead.json | `screens[8].feedback.byKey.ok0` | feedback No trade means no return: NaN, not 0. | correct | [SURV]; a zero-filled dead share dilutes every average; [NUM] |
| l3-including-the-dead.json | `screens[8].explain.text` | explain The filled panel keeps each dead share in every row after its death, so dead ones dilute each day's average and sit in the universe. A portfolio co... | correct | [SURV]; a zero-filled dead share dilutes every average; [NUM] |
| l3-including-the-dead.json | `screens[9].prose` | Each death removes one last-day return from an equal-weighted average over about $N$ shares. With $k$ deaths a year and a mean delisting return $\b... | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `screens[9].question` | What bias does the formula give, in %? | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `screens[9].widget.answer` | key 0.0152 | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `screens[9].widget.accept` | accept 1.52%: $(4/187) \times 0.709 = 0.0152$. | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `screens[9].widget.wrong[0]` | slip total = 0.0758 | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `screens[9].widget.wrong[1]` | slip nodiv = 0.0214 | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `screens[9].hints[0].text` | hint $k$ is deaths per year: 20 over 5 years. | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `screens[9].hints[1].text` | hint $k/N = 4/187 = 0.0214$. | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `screens[9].hints[2].text` | hint $0.0214 \times 0.709 = 0.0152$, so 1.52% a year. | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `screens[9].feedback.correct` | feedback 1.52% a year, against 1.51 points measured from dropping the 20 returns. | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `screens[9].feedback.generic` | feedback Not quite right. Use 4 deaths a year, divided by 187 shares, times 0.709. | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `screens[9].feedback.byKey.total` | feedback You used all 20 deaths. The bias is per year, so use 4. | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `screens[9].feedback.byKey.nodiv` | feedback That is $k/N$ alone. Multiply by the 70.9% average loss. | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `screens[9].explain.text` | explain The rule of thumb gives 1.52%, and the panel measured 1.51 points. A market where 2% of shares die each year at −70% gives a bias of about 1.4% a y... | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `screens[10].prose` | A free data set offers "full price histories of the current S&P 500 members". You use a survivorship-free panel instead. A reviewer will read your ... | correct | [SURV] |
| l3-including-the-dead.json | `screens[10].question` | Which sentence belongs in the note? | correct | [SURV] |
| l3-including-the-dead.json | `screens[10].widget.options[0].text` | key option Delisted shares stay in until their last day, with their delisting returns; 20 died; a missing one would be set to −30% (Shumway, 1997) | correct | [SURV] |
| l3-including-the-dead.json | `screens[10].widget.options[1].text` | wrong option Data were cleaned of missing values | correct | [SURV] |
| l3-including-the-dead.json | `screens[10].widget.options[1].why` | why You described a step without saying what happened to dead shares. A reviewer cannot check it. | correct | [SURV] |
| l3-including-the-dead.json | `screens[10].widget.options[2].text` | wrong option The universe is the current S&P 500, with full histories | correct | [SURV] |
| l3-including-the-dead.json | `screens[10].widget.options[2].why` | why That is the free set: today's survivors. Saying so honestly still leaves the study biased. | correct | [SURV] |
| l3-including-the-dead.json | `screens[10].widget.options[3].text` | wrong option Shares with incomplete histories were removed for consistency | correct | [SURV] |
| l3-including-the-dead.json | `screens[10].widget.options[3].why` | why That sentence describes survivorship bias. It removes every dead share and every late listing. | correct | [SURV] |
| l3-including-the-dead.json | `screens[10].hints[0].text` | hint A reviewer wants to check what happened to dead shares. | correct | [SURV] |
| l3-including-the-dead.json | `screens[10].hints[1].text` | hint Name the count, the delisting returns and any filled value. | correct | [SURV] |
| l3-including-the-dead.json | `screens[10].hints[2].text` | hint The sentence on delisted shares gives all three, with a source for the filled value. | correct | [SURV] |
| l3-including-the-dead.json | `screens[10].feedback.correct` | feedback A sentence a reviewer can check. | correct | [SURV] |
| l3-including-the-dead.json | `screens[10].feedback.generic` | feedback Not quite right. Pick the sentence that says what happened to the dead shares, with numbers. | correct | [SURV] |
| l3-including-the-dead.json | `screens[10].feedback.byKey.vague` | feedback Cleaned how? It hides the one decision that matters. | correct | [SURV] |
| l3-including-the-dead.json | `screens[10].feedback.byKey.today` | feedback Today's members are the survivors, whatever their histories. | correct | [SURV] |
| l3-including-the-dead.json | `screens[10].feedback.byKey.dropna` | feedback Removing incomplete histories is the survivorship trap in one line. | correct | [SURV] |
| l3-including-the-dead.json | `screens[10].explain.text` | explain The note states the count of deaths, that their last returns were kept, and any value used to fill one. That is the sentence `delisting_return_kept... | correct | [SURV] |
| l3-including-the-dead.json | `quiz[0].prose` | Edge case. A share's returns are NaN from January 2019 to June 2020, then numbers to the end of the study. | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[0].question` | What is it? | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[0].widget.options[0].text` | key option A late listing: it joins in July 2020 | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[0].widget.options[1].text` | wrong option A dead share | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[0].widget.options[1].why` | why It is listed on the last day, so it did not die. NaN at the start means not yet listed. | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[0].widget.options[2].text` | wrong option Bad data: drop it | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[0].widget.options[2].why` | why Its NaN has a meaning. Dropping it removes a share that was investable from 2020. | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[0].widget.options[3].text` | wrong option A share that did not trade, so its returns were 0 | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[0].widget.options[3].why` | why No trade means no return: NaN, not 0. | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[0].feedback.correct` | feedback NaN at the start is a listing, not a death. | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[0].feedback.generic` | feedback Not quite right. Ask when the NaN falls. | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[0].explain.text` | explain A death leaves NaN at the end. NaN at the start means the share had not listed. It belongs in the study from its listing. | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[1].prose` | A market of 500 shares loses 10 a year to delisting, each with a last return of −60% on average. | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[1].question` | About how much does dropping the dead add to an equal-weighted mean return, in % a year? | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[1].widget.answer` | key 0.012 | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[1].widget.accept` | accept 1.2%: $(10/500) \times 0.6$. | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[1].widget.wrong[0]` | slip nok = 0.02 | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[1].widget.wrong[1]` | slip big = 0.06 | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[1].feedback.correct` | feedback About 1.2% a year. | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[1].feedback.generic` | feedback Not quite right. Multiply deaths per share per year by the average loss. | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[1].feedback.byKey.nok` | feedback That is $k/N$ alone. Multiply by the 60% loss. | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[1].feedback.byKey.big` | feedback You multiplied the 10 deaths by the 60% loss. Divide by the 500 shares first: $(10/500) \times 0.6 = 1.2\%$. | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[1].explain.text` | explain Two per cent of shares die each year and each takes a 60% loss with it. Dropping them lifts the mean by about $0.02 \times 0.6 = 1.2\%$ a year. | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[2].prose` | A share's last trading day is 14 March, when it falls 70%. A portfolio held it from 1 March. | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[2].question` | Which return does the portfolio take on 14 March for this share? | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[2].widget.options[0].text` | key option −70% | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[2].widget.options[1].text` | wrong option None: dead shares are removed | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[2].widget.options[1].why` | why Removing it erases a loss the portfolio really took. | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[2].widget.options[2].text` | wrong option 0%: the share stopped trading | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[2].widget.options[2].why` | why It traded on 14 March, at a 70% loss. It stops after that day. | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[2].widget.options[3].text` | wrong option The market's return that day | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[2].widget.options[3].why` | why That is a guess for a missing return. Here the return is known: −70%. | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[2].feedback.correct` | feedback The portfolio takes the −70%. | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[2].feedback.generic` | feedback Not quite right. The share traded on 14 March. | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[2].explain.text` | explain The delisting return belongs to whoever held the share into its last day. From 15 March it is NaN and out of the universe. | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[3].prose` | A vendor's file keeps a dead share's prices up to the day before its delisting, but not the delisting return itself. | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[3].question` | What should the pipeline do? | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[3].widget.options[0].text` | key option Fill the missing last return with a stated, conservative value and say so in the note | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[3].widget.options[1].text` | wrong option Drop the share | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[3].widget.options[1].why` | why That removes all its returns, the worst of the options. | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[3].widget.options[2].text` | wrong option Set the missing return to 0 | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[3].widget.options[2].why` | why Zero assumes the holder got the last price back in full, which is rarely true for a delisting. | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[3].widget.options[3].text` | wrong option Leave it: one return cannot matter | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[3].widget.options[3].why` | why Twenty such returns carry 87% of the bias in our panel. | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[3].feedback.correct` | feedback Fill, state and cite. | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[3].feedback.generic` | feedback Not quite right. A missing delisting return still happened. | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `quiz[3].explain.text` | explain The holder lost something on the last day. A stated guess, such as −30% for a delisting for poor performance, is better than silence. The note name... | correct | [SURV] (concepts A) |
| l3-including-the-dead.json | `summary.ideas[0]` | summary Dropping shares that died removes their worst days: our panel shows 13.01% a year for survivors against 11.28% for everyone. | correct | [SURV] |
| l3-including-the-dead.json | `summary.ideas[1]` | summary The delisting return stays on the last day; the share is NaN and out of the universe from the next day. | correct | [SURV] |
| l3-including-the-dead.json | `summary.ideas[2]` | summary NaN before a listing is not a death, and a dead share is absent, never a flat line of zeros. | correct | [SURV] |
| l3-including-the-dead.json | `summary.formula.tex` | summary \text{bias} \approx \dfrac{k}{N}\,\|\bar r_D\| | correct | [SURV] |
| l3-including-the-dead.json | `summary.formula.note` | summary $k$ deaths a year among $N$ shares, mean delisting return $\bar r_D$. | correct | [SURV] |
| l3-including-the-dead.json | `summary.trap` | summary Filling a dead share's returns with 0, or carrying its price forward: it stays in every average as a share nobody could trade. | correct | [SURV] |
| l4-returns-panel.json | `objectives[0]` | objective Build a date-by-stock panel of returns. | correct | [CLM] |
| l4-returns-panel.json | `objectives[1]` | objective Align forward returns so row $t$ covers days $t + 1$ to $t + h$, and move between wide and long form. | correct | [CLM] |
| l4-returns-panel.json | `screens[0].prose` | Step 3 of the pipeline is returns, stored as a panel. The same returns can be laid out wide (one row per date, one column per share) or long (one r... | correct | [PANDAS] |
| l4-returns-panel.json | `screens[0].question` | In which layout is "rank the shares on each date" one method call, with no grouping? | correct | [PANDAS] |
| l4-returns-panel.json | `screens[0].widget.options[0].text` | key option Wide: `ret.rank(axis=1)` ranks along each row | correct | [PANDAS] |
| l4-returns-panel.json | `screens[0].widget.options[1].text` | wrong option Long: `long["value"].rank()` | correct | [PANDAS] |
| l4-returns-panel.json | `screens[0].widget.options[1].why` | why You ranked the whole column. That mixes every date together; long form needs `groupby("date")` first. | correct | [PANDAS] |
| l4-returns-panel.json | `screens[0].widget.options[2].text` | wrong option Both, with the same call | correct | [PANDAS] |
| l4-returns-panel.json | `screens[0].widget.options[2].why` | why The long table has no row per date, so the same call cannot rank within a date. | correct | [PANDAS] |
| l4-returns-panel.json | `screens[0].widget.options[3].text` | wrong option Neither: ranking needs a loop over dates | correct | [PANDAS] |
| l4-returns-panel.json | `screens[0].widget.options[3].why` | why Wide form already holds each date in a row, so `rank(axis=1)` does every date at once. | correct | [PANDAS] |
| l4-returns-panel.json | `screens[0].hints[0].text` | hint Where do one date's shares sit in each table? | correct | [PANDAS] |
| l4-returns-panel.json | `screens[0].hints[1].text` | hint In the wide table, one date is one row. | correct | [PANDAS] |
| l4-returns-panel.json | `screens[0].hints[2].text` | hint `rank(axis=1)` ranks across each row, so every date at once. | correct | [PANDAS] |
| l4-returns-panel.json | `screens[0].feedback.correct` | feedback Wide form makes cross-sectional work one call. | correct | [PANDAS] |
| l4-returns-panel.json | `screens[0].feedback.generic` | feedback Not quite right. Find the table where one date's shares sit together in one row. | correct | [PANDAS] |
| l4-returns-panel.json | `screens[0].feedback.byKey.long` | feedback Ranking the whole value column compares 3 January with 2 January. Group by date first. | correct | [PANDAS] |
| l4-returns-panel.json | `screens[0].feedback.byKey.both` | feedback Only the wide table has one row per date. | correct | [PANDAS] |
| l4-returns-panel.json | `screens[0].feedback.byKey.neither` | feedback No loop is needed in wide form. | correct | [PANDAS] |
| l4-returns-panel.json | `screens[0].explain.text` | explain In wide form each row is one date's cross-section, so ranks, z-scores and means across shares are one call with `axis=1`. Long form suits joins and... | correct | [PANDAS] |
| l4-returns-panel.json | `screens[1].prose` | A signal on day $t$ is built from data up to its close. What it predicts is the return after: from the close of $t$ to the close of $t + h$. Move $... | correct | forward return from the close of t to the close of t+h (derivation; concepts A) |
| l4-returns-panel.json | `screens[1].question` | With $t = 3$ and $h = 5$, what is the forward return, in %? | correct | forward return from the close of t to the close of t+h (derivation; concepts A) |
| l4-returns-panel.json | `screens[1].canvas.caption` | Row {{t}}: days {{t + 1}} to {{t + h}}, return £{{fixed(P[t], 2)}} → £{{fixed(P[t + h], 2)}} = {{fixed(100 * (P[t + h] / P[t] - 1), 2)}}% | correct | forward return from the close of t to the close of t+h (derivation; concepts A) |
| l4-returns-panel.json | `screens[1].widget.answer` | key 0.029412 | correct | forward return from the close of t to the close of t+h (derivation; concepts A) |
| l4-returns-panel.json | `screens[1].widget.accept` | accept 2.94%: $105 / 102 - 1$. | correct | forward return from the close of t to the close of t+h (derivation; concepts A) |
| l4-returns-panel.json | `screens[1].widget.wrong[0]` | slip from4 = 0.014706 | correct | forward return from the close of t to the close of t+h (derivation; concepts A) |
| l4-returns-panel.json | `screens[1].hints[0].text` | hint Set $t = 3$ and $h = 5$ and read the caption. | correct | forward return from the close of t to the close of t+h (derivation; concepts A) |
| l4-returns-panel.json | `screens[1].hints[1].text` | hint The window runs from the close of day 3 to the close of day 8. | correct | forward return from the close of t to the close of t+h (derivation; concepts A) |
| l4-returns-panel.json | `screens[1].hints[2].text` | hint $105 / 102 - 1 = 0.0294$. | correct | forward return from the close of t to the close of t+h (derivation; concepts A) |
| l4-returns-panel.json | `screens[1].feedback.correct` | feedback 2.94%, earned on days 4 to 8. | correct | forward return from the close of t to the close of t+h (derivation; concepts A) |
| l4-returns-panel.json | `screens[1].feedback.generic` | feedback Not quite right. Divide the close of day $t + h$ by the close of day $t$. | correct | forward return from the close of t to the close of t+h (derivation; concepts A) |
| l4-returns-panel.json | `screens[1].feedback.byKey.from4` | feedback That is $h = 1$. Slide $h$ to 5. | correct | forward return from the close of t to the close of t+h (derivation; concepts A) |
| l4-returns-panel.json | `screens[1].explain.text` | explain The forward return starts at the close of $t$, where the signal is known, so day $t$'s own return is not in it. Stored on row $t$, it sits beside t... | correct | forward return from the close of t to the close of t+h (derivation; concepts A) |
| l4-returns-panel.json | `screens[2].prose` | The **panel** conventions: wide frames with dates as the index, NaN where a share is not in the universe, and a forward return on row $t$ that cove... | correct | [PANDAS]; concepts A |
| l4-returns-panel.json | `screens[2].question` | Fill in `forward_returns(ret, 1)` for share A. Write NaN where there is none. | correct | [PANDAS]; concepts A |
| l4-returns-panel.json | `screens[2].widget.rows[0][2].answer` | key cell 1: -0.02 | correct | [PANDAS]; concepts A |
| l4-returns-panel.json | `screens[2].widget.rows[1][2].answer` | key cell 2: 0.03 | correct | [PANDAS]; concepts A |
| l4-returns-panel.json | `screens[2].widget.rows[2][2].answer` | key cell 3: 0.0 | correct | [PANDAS]; concepts A |
| l4-returns-panel.json | `screens[2].widget.rows[3][2].answer` | key cell 4: 0.015 | correct | [PANDAS]; concepts A |
| l4-returns-panel.json | `screens[2].widget.rows[4][2].answer` | key cell 5: NaN | correct | [PANDAS]; concepts A |
| l4-returns-panel.json | `screens[2].hints[0].text` | hint Row $t$ holds the return of day $t + 1$. | correct | [PANDAS]; concepts A |
| l4-returns-panel.json | `screens[2].hints[1].text` | hint Day 1's forward return is day 2's return, −0.020. | correct | [PANDAS]; concepts A |
| l4-returns-panel.json | `screens[2].hints[2].text` | hint −0.020, 0.030, 0.000, 0.015, and NaN for day 5: there is no day 6. | correct | [PANDAS]; concepts A |
| l4-returns-panel.json | `screens[2].feedback.correct` | feedback The column moves up one row, and the last row is NaN. | correct | [PANDAS]; concepts A |
| l4-returns-panel.json | `screens[2].feedback.generic` | feedback Not quite right. Each row takes the next day's return; the last row has none. | correct | [PANDAS]; concepts A |
| l4-returns-panel.json | `screens[2].explain.text` | explain For $h = 1$ the forward return is `ret.shift(-1)`: each value moves up a row. Day 5 is NaN because day 6 is not in the data yet. | correct | [PANDAS]; concepts A |
| l4-returns-panel.json | `screens[3].prose` | With $h = 5$, simple returns compound: $$1 + R^{\text{fwd}}_t = \prod_{s=t+1}^{t+5} (1 + r_s).$$ A window that runs past the last day is NaN. Give ... | correct | [CLM] (concepts A) |
| l4-returns-panel.json | `screens[3].question` | Fill in `forward_returns(ret, 5)` for share B. | correct | [CLM] (concepts A) |
| l4-returns-panel.json | `screens[3].canvas.caption` | Day 1's window: days 2 to 6. | correct | [CLM] (concepts A) |
| l4-returns-panel.json | `screens[3].widget.rows[0][2].answer` | key cell 1: 0.050495 | correct | [CLM] (concepts A) |
| l4-returns-panel.json | `screens[3].widget.rows[1][2].answer` | key cell 2: 0.009299 | correct | [CLM] (concepts A) |
| l4-returns-panel.json | `screens[3].widget.rows[2][2].answer` | key cell 3: NaN | correct | [CLM] (concepts A) |
| l4-returns-panel.json | `screens[3].widget.rows[3][2].answer` | key cell 4: NaN | correct | [CLM] (concepts A) |
| l4-returns-panel.json | `screens[3].widget.rows[4][2].answer` | key cell 5: NaN | correct | [CLM] (concepts A) |
| l4-returns-panel.json | `screens[3].widget.rows[5][2].answer` | key cell 6: NaN | correct | [CLM] (concepts A) |
| l4-returns-panel.json | `screens[3].widget.rows[6][2].answer` | key cell 7: NaN | correct | [CLM] (concepts A) |
| l4-returns-panel.json | `screens[3].hints[0].text` | hint Day 1 uses days 2 to 6. | correct | [CLM] (concepts A) |
| l4-returns-panel.json | `screens[3].hints[1].text` | hint $1.02 \times 0.99 \times 1.03 \times 1.00 \times 1.01 - 1$. | correct | [CLM] (concepts A) |
| l4-returns-panel.json | `screens[3].hints[2].text` | hint 0.0505 and 0.0093; days 3 to 7 need days past 7, so NaN. | correct | [CLM] (concepts A) |
| l4-returns-panel.json | `screens[3].feedback.correct` | feedback Two forward returns and five NaN. | correct | [CLM] (concepts A) |
| l4-returns-panel.json | `screens[3].feedback.generic` | feedback Not quite right. Multiply the five growth factors after each day; rows whose window passes day 7 are NaN. | correct | [CLM] (concepts A) |
| l4-returns-panel.json | `screens[3].explain.text` | explain Day 1 compounds to 5.05%; adding the returns gives 5.00%, slightly off. The last five rows are NaN: those returns have not happened. A panel's last... | correct | [CLM] (concepts A) |
| l4-returns-panel.json | `screens[3].explain.canvas.caption` | explain Day 2's window: days 3 to 7. | correct | [CLM] (concepts A) |
| l4-returns-panel.json | `screens[4].prose` | Edge case. Share D's returns after day $t$ are +2%, then −60% on its last day, then NaN. The course's convention: compound the days that exist; NaN... | correct | [CLM]; [SURV] (a death inside the window compounds) |
| l4-returns-panel.json | `screens[4].question` | What is D's five-day forward return on row $t$, in %? | correct | [CLM]; [SURV] (a death inside the window compounds) |
| l4-returns-panel.json | `screens[4].widget.answer` | key -0.592 | correct | [CLM]; [SURV] (a death inside the window compounds) |
| l4-returns-panel.json | `screens[4].widget.accept` | accept −59.2%: $1.02 \times 0.40 - 1$. | correct | [CLM]; [SURV] (a death inside the window compounds) |
| l4-returns-panel.json | `screens[4].widget.wrong[0]` | slip nan = 0 | correct | [CLM]; [SURV] (a death inside the window compounds) |
| l4-returns-panel.json | `screens[4].widget.wrong[1]` | slip last = -0.6 | correct | [CLM]; [SURV] (a death inside the window compounds) |
| l4-returns-panel.json | `screens[4].widget.wrong[2]` | slip sum = -0.58 | correct | [CLM]; [SURV] (a death inside the window compounds) |
| l4-returns-panel.json | `screens[4].widget.wrong[3]` | slip sign = 0.592 | correct | [CLM]; [SURV] (a death inside the window compounds) |
| l4-returns-panel.json | `screens[4].hints[0].text` | hint Only two days exist in the window. | correct | [CLM]; [SURV] (a death inside the window compounds) |
| l4-returns-panel.json | `screens[4].hints[1].text` | hint $1.02 \times (1 - 0.60)$. | correct | [CLM]; [SURV] (a death inside the window compounds) |
| l4-returns-panel.json | `screens[4].hints[2].text` | hint $1.02 \times 0.40 - 1 = -0.592$. | correct | [CLM]; [SURV] (a death inside the window compounds) |
| l4-returns-panel.json | `screens[4].feedback.correct` | feedback −59.2%: the holder took the loss. | correct | [CLM]; [SURV] (a death inside the window compounds) |
| l4-returns-panel.json | `screens[4].feedback.generic` | feedback Not quite right. Compound the two days that exist. | correct | [CLM]; [SURV] (a death inside the window compounds) |
| l4-returns-panel.json | `screens[4].feedback.byKey.nan` | feedback A NaN or 0 here would hide the loss from every study that holds D on row $t$. | correct | [CLM]; [SURV] (a death inside the window compounds) |
| l4-returns-panel.json | `screens[4].feedback.byKey.last` | feedback You took only the last day. Day $t + 1$ gained 2% first. | correct | [CLM]; [SURV] (a death inside the window compounds) |
| l4-returns-panel.json | `screens[4].feedback.byKey.sum` | feedback You added the returns. Simple returns compound: $1.02 \times 0.40$. | correct | [CLM]; [SURV] (a death inside the window compounds) |
| l4-returns-panel.json | `screens[4].feedback.byKey.sign` | feedback 1.02 × 0.40 − 1 compounds to −0.592, because the −60% day outweighs the +2%. A positive 0.592 books the loss as a gain. | correct | [CLM]; [SURV] (a death inside the window compounds) |
| l4-returns-panel.json | `screens[4].explain.text` | explain A portfolio that buys D on row $t$ owns it into its death, so the forward return must carry the −60%. Treating it as NaN would bring back the survi... | correct | [CLM]; [SURV] (a death inside the window compounds) |
| l4-returns-panel.json | `screens[5].prose` | `ret.stack()` turns the wide frame into a long one (one row per date and share) and, in the pandas here (2.2), drops NaN cells. `unstack()` turns i... | correct | [PANDAS] (pandas 3 keeps NaN in stack) |
| l4-returns-panel.json | `screens[5].question` | What does the last line print? | correct | [PANDAS] (pandas 3 keeps NaN in stack) |
| l4-returns-panel.json | `screens[5].widget.options[0].text` | key option nan: the cell is empty again, as it was before stacking | correct | [PANDAS] (pandas 3 keeps NaN in stack) |
| l4-returns-panel.json | `screens[5].widget.options[1].text` | wrong option 0.0: unstack fills gaps with zeros | correct | [PANDAS] (pandas 3 keeps NaN in stack) |
| l4-returns-panel.json | `screens[5].widget.options[1].why` | why `unstack` fills missing cells with NaN unless you pass `fill_value`. | correct | [PANDAS] (pandas 3 keeps NaN in stack) |
| l4-returns-panel.json | `screens[5].widget.options[2].text` | wrong option −0.9352, S007's last return | correct | [PANDAS] (pandas 3 keeps NaN in stack) |
| l4-returns-panel.json | `screens[5].widget.options[2].why` | why That is on 2 October. On 3 October S007 has no row in the long frame. | correct | [PANDAS] (pandas 3 keeps NaN in stack) |
| l4-returns-panel.json | `screens[5].widget.options[3].text` | wrong option A KeyError, because S007 has no row on that date | correct | [PANDAS] (pandas 3 keeps NaN in stack) |
| l4-returns-panel.json | `screens[5].widget.options[3].why` | why The wide frame has every date and share, so the cell exists; it is NaN. | correct | [PANDAS] (pandas 3 keeps NaN in stack) |
| l4-returns-panel.json | `screens[5].hints[0].text` | hint What did `stack()` do with S007 after 2 October? | correct | [PANDAS] (pandas 3 keeps NaN in stack) |
| l4-returns-panel.json | `screens[5].hints[1].text` | hint There is no long row for S007 on 3 October. | correct | [PANDAS] (pandas 3 keeps NaN in stack) |
| l4-returns-panel.json | `screens[5].hints[2].text` | hint `unstack()` leaves that cell missing, which is NaN. | correct | [PANDAS] (pandas 3 keeps NaN in stack) |
| l4-returns-panel.json | `screens[5].feedback.correct` | feedback The round trip gives back the same frame, NaN included. | correct | [PANDAS] (pandas 3 keeps NaN in stack) |
| l4-returns-panel.json | `screens[5].feedback.generic` | feedback Not quite right. Think about what `unstack` puts where the long frame has no row. | correct | [PANDAS] (pandas 3 keeps NaN in stack) |
| l4-returns-panel.json | `screens[5].explain.text` | explain Long form simply has no row where wide form has NaN, so 235,497 rows equal the listed cells. Unstacking restores the NaN. pandas 3 keeps NaN cells ... | correct | [PANDAS] (pandas 3 keeps NaN in stack) |
| l4-returns-panel.json | `screens[6].prose` | `ret.shift(-k)` puts the return $k$ days after each row onto that row. Multiply the growth factors with NaN treated as 1, track whether any day exi... | correct | [GRADER] |
| l4-returns-panel.json | `screens[6].question` | Complete `forward_returns(ret, h)`. | correct | [GRADER] |
| l4-returns-panel.json | `screens[6].widget.solution` | code model solution: import numpy as np ... | correct | [GRADER] |
| l4-returns-panel.json | `screens[6].widget.how` | how Check runs 8 hidden tests: share B with $h = 1$ and 5, the death inside the window, `ValueError` for $h = 0$, and agreement with a slow loop on `sm... | correct | [GRADER] |
| l4-returns-panel.json | `screens[6].widget.tests` | code 8 hidden tests; the solution passes and the starter fails | correct | [GRADER] |
| l4-returns-panel.json | `screens[6].widget.mutants[0]` | mutant a window that starts on day t: first fails test 1 | correct | [GRADER] [round 1 fix text] |
| l4-returns-panel.json | `screens[6].widget.mutants[1]` | mutant no blank tail: first fails test 2 | correct | [GRADER] [round 1 fix text] |
| l4-returns-panel.json | `screens[6].widget.mutants[2]` | mutant returns added, not compounded: first fails test 2 | correct | [GRADER] [round 1 fix text] |
| l4-returns-panel.json | `screens[6].widget.mutants[3]` | mutant a NaN after a death spoils the window: first fails test 3 | correct | [GRADER] [round 1 fix text] |
| l4-returns-panel.json | `screens[6].widget.mutants[4]` | mutant no ValueError for h = 0: first fails test 4 | correct | [GRADER] [round 1 fix text] |
| l4-returns-panel.json | `screens[6].hints[0].text` | hint Inside the loop: `r = ret.shift(-k)`. | correct | [GRADER] |
| l4-returns-panel.json | `screens[6].hints[1].text` | hint `growth = growth * (1 + r.fillna(0.0))` and `seen = seen \| r.notna()`. | correct | [GRADER] |
| l4-returns-panel.json | `screens[6].hints[2].text` | hint After the loop: `fwd = (growth - 1).where(seen)`, then `fwd.iloc[max(len(ret) - h, 0):] = np.nan` and `return fwd`. | correct | [GRADER] |
| l4-returns-panel.json | `screens[6].feedback.correct` | feedback Forward returns that start the day after, and carry deaths. | correct | [GRADER] |
| l4-returns-panel.json | `screens[6].feedback.generic` | feedback Some tests failed. Use `shift(-k)` for $k = 1$ to $h$, compound with NaN as 1, and blank the last $h$ rows. | correct | [GRADER] |
| l4-returns-panel.json | `screens[6].feedback.byKey.test-1` | feedback With $h = 1$, row $t$ holds day $t + 1$'s return, not day $t$'s. Start the loop at `k = 1`. | correct | [GRADER] [round 1 fix text] |
| l4-returns-panel.json | `screens[6].feedback.byKey.test-2` | feedback With $h = 5$, compound the five later returns, and blank the last $h$ rows: only rows 0 and 1 have five later days. | correct | [GRADER] [round 1 fix text] |
| l4-returns-panel.json | `screens[6].feedback.byKey.test-3` | feedback D dies inside the window: compound $1.02 \times 0.40 - 1$, do not return NaN. | correct | [GRADER] |
| l4-returns-panel.json | `screens[6].explain.text` | explain The spy proves the key property: rewriting every return up to row 100 leaves row 100's forward return alone, because it starts on row 101. The slow... | correct | [GRADER] |
| l4-returns-panel.json | `screens[7].prose` | Joins with sector data and regressions in later levels want long form. `melt` turns columns into rows; it keeps NaN cells, so drop them. Sort by da... | correct | [GRADER]; three extra wrong programs replayed (concepts C) |
| l4-returns-panel.json | `screens[7].question` | Complete `to_long(panel)`. | correct | [GRADER]; three extra wrong programs replayed (concepts C) |
| l4-returns-panel.json | `screens[7].widget.solution` | code model solution: def to_long(panel): ... | correct | [GRADER]; three extra wrong programs replayed (concepts C) |
| l4-returns-panel.json | `screens[7].widget.how` | how Check runs 7 hidden tests: the frame shown (rows, columns and index), the shape of `small` in long form and no NaN values. The rest check its first... | correct | [GRADER]; three extra wrong programs replayed (concepts C) |
| l4-returns-panel.json | `screens[7].widget.tests` | code 7 hidden tests; the solution passes and the starter fails | correct | [GRADER]; three extra wrong programs replayed (concepts C) |
| l4-returns-panel.json | `screens[7].hints[0].text` | hint Drop the rows whose value is NaN. | correct | [GRADER]; three extra wrong programs replayed (concepts C) |
| l4-returns-panel.json | `screens[7].hints[1].text` | hint `long = long.dropna(subset=["value"])`. | correct | [GRADER]; three extra wrong programs replayed (concepts C) |
| l4-returns-panel.json | `screens[7].hints[2].text` | hint `return long.sort_values(["date", "name"]).reset_index(drop=True)`. | correct | [GRADER]; three extra wrong programs replayed (concepts C) |
| l4-returns-panel.json | `screens[7].feedback.correct` | feedback One row per listed cell, and back again. | correct | [GRADER]; three extra wrong programs replayed (concepts C) |
| l4-returns-panel.json | `screens[7].feedback.generic` | feedback Some tests failed. Drop NaN values, sort by date then name, and reset the index. | correct | [GRADER]; three extra wrong programs replayed (concepts C) |
| l4-returns-panel.json | `screens[7].feedback.byKey.test-1` | feedback Sort by date, then name: S000 comes before S001 on 2 January. | imprecise | finding 6: replay under Pyodide (concepts C): a program that leaves the rows unsorted first fails test 1, but one sorted by name then date passes tests 1 to 5 and first fails test 6, which has no line |
| l4-returns-panel.json | `screens[7].feedback.byKey.test-3` | feedback Number the rows from 0 with `reset_index(drop=True)`. | correct | [GRADER]; three extra wrong programs replayed (concepts C) |
| l4-returns-panel.json | `screens[7].explain.text` | explain `small` has 8,239 listed cells and so 8,239 long rows. `pivot` rebuilds the wide frame exactly. Each layout holds the same numbers; pick the one th... | correct | [GRADER]; three extra wrong programs replayed (concepts C) |
| l4-returns-panel.json | `screens[8].prose` | Two versions of a five-day forward return, tested with a signal made from each share's past five-day return. On 250 weekly dates the rank IC (lesso... | correct | look-ahead by one shared day; [NUM]; [MC] |
| l4-returns-panel.json | `screens[8].question` | Why is version b's IC so high? | correct | look-ahead by one shared day; [NUM]; [MC] |
| l4-returns-panel.json | `screens[8].widget.options[0].text` | key option `shift(-4)` makes row $t$ cover days $t$ to $t + 4$, so it contains day $t$'s return, which the signal already uses | correct | look-ahead by one shared day; [NUM]; [MC] |
| l4-returns-panel.json | `screens[8].widget.options[1].text` | wrong option Version b is right and the signal is strong | correct | look-ahead by one shared day; [NUM]; [MC] |
| l4-returns-panel.json | `screens[8].widget.options[1].why` | why A t statistic of 32 from a five-day return is not a discovery. Row $t$ of b contains day $t$, which the signal also contains. | correct | look-ahead by one shared day; [NUM]; [MC] |
| l4-returns-panel.json | `screens[8].widget.options[2].text` | wrong option Using `np.prod` instead of a log sum | correct | look-ahead by one shared day; [NUM]; [MC] |
| l4-returns-panel.json | `screens[8].widget.options[2].why` | why Both compound the same returns. The difference is which five days they cover. | correct | look-ahead by one shared day; [NUM]; [MC] |
| l4-returns-panel.json | `screens[8].widget.options[3].text` | wrong option `rolling` reads the future | correct | look-ahead by one shared day; [NUM]; [MC] |
| l4-returns-panel.json | `screens[8].widget.options[3].why` | why A rolling window ends on its row. The `shift(-4)` moves it four rows, one short of five. | correct | look-ahead by one shared day; [NUM]; [MC] |
| l4-returns-panel.json | `screens[8].hints[0].text` | hint Which days does row $t$ of b cover? | correct | look-ahead by one shared day; [NUM]; [MC] |
| l4-returns-panel.json | `screens[8].hints[1].text` | hint `rolling(5)` on row $t + 4$ covers $t$ to $t + 4$; `shift(-4)` moves it to row $t$. | correct | look-ahead by one shared day; [NUM]; [MC] |
| l4-returns-panel.json | `screens[8].hints[2].text` | hint Row $t$ includes day $t$, which is also the last day of the signal's window. | correct | look-ahead by one shared day; [NUM]; [MC] |
| l4-returns-panel.json | `screens[8].feedback.correct` | feedback One shared day is enough to fake a strong signal. | correct | look-ahead by one shared day; [NUM]; [MC] |
| l4-returns-panel.json | `screens[8].feedback.generic` | feedback Not quite right. List the days row $t$ covers in each version. | correct | look-ahead by one shared day; [NUM]; [MC] |
| l4-returns-panel.json | `screens[8].feedback.byKey.good` | feedback The true IC is −0.0242: past winners slightly reverse. The +0.17 comes from sharing day $t$. | correct | look-ahead by one shared day; [NUM]; [MC] |
| l4-returns-panel.json | `screens[8].feedback.byKey.prod` | feedback The product is fine. The window is off by one day. | correct | look-ahead by one shared day; [NUM]; [MC] |
| l4-returns-panel.json | `screens[8].feedback.byKey.rolling` | feedback The rolling window is trailing; the shift is one day short. | correct | look-ahead by one shared day; [NUM]; [MC] |
| l4-returns-panel.json | `screens[8].explain.text` | explain Version b overlaps the signal on day $t$, so the IC jumps from −0.02 to +0.17. The lesson's spy catches it: rewrite returns up to row $t$ and row $... | wrong | finding 4: momentum's window ends at t-21, so it shares no day with either forward window; on 120 fresh seeds the early window changes its IC by -0.0001 (se 0.0002) (concepts B) |
| l4-returns-panel.json | `screens[9].prose` | Over time, growth factors multiply, so log returns add: $$\ln(1 + R_{t+1:t+h}) = \sum_{s=t+1}^{t+h} \ln(1 + r_s).$$ Across shares on one day, a por... | correct | [CLM] (concepts A) |
| l4-returns-panel.json | `screens[9].question` | Half a book is in a share that returns +10%, half in one that returns −10%. What is the book's return that day, in %? | correct | [CLM] (concepts A) |
| l4-returns-panel.json | `screens[9].widget.answer` | key 0 | correct | [CLM] (concepts A) |
| l4-returns-panel.json | `screens[9].widget.accept` | accept 0%: $0.5 \times 0.10 + 0.5 \times (-0.10) = 0$. | correct | [CLM] (concepts A) |
| l4-returns-panel.json | `screens[9].widget.wrong[0]` | slip log = -0.005 | correct | [CLM] (concepts A) |
| l4-returns-panel.json | `screens[9].hints[0].text` | hint Simple returns average across shares. | correct | [CLM] (concepts A) |
| l4-returns-panel.json | `screens[9].hints[1].text` | hint $0.5 \times 10\% + 0.5 \times (-10\%)$. | correct | [CLM] (concepts A) |
| l4-returns-panel.json | `screens[9].hints[2].text` | hint The book returns 0%. | correct | [CLM] (concepts A) |
| l4-returns-panel.json | `screens[9].feedback.correct` | feedback 0%: £50 becomes £55 and £50 becomes £45. | correct | [CLM] (concepts A) |
| l4-returns-panel.json | `screens[9].feedback.generic` | feedback Not quite right. Weight each share's simple return by half. | correct | [CLM] (concepts A) |
| l4-returns-panel.json | `screens[9].feedback.byKey.log` | feedback You averaged log returns: $(\ln 1.1 + \ln 0.9)/2 = -0.50\%$. Across shares, average simple returns. | correct | [CLM] (concepts A) |
| l4-returns-panel.json | `screens[9].explain.text` | explain £100 split in half ends as £55 and £45, so the book is flat. Averaging log returns gives −0.50%, which no one lost. Keep simple returns in the pane... | correct | [CLM] (concepts A) |
| l4-returns-panel.json | `screens[10].prose` | A research team keeps one shared returns panel that every signal study reads. A new hire changed the forward-return code last week. Before any resu... | correct | property test of the forward-return alignment (derivation) |
| l4-returns-panel.json | `screens[10].question` | What should that test check? | correct | property test of the forward-return alignment (derivation) |
| l4-returns-panel.json | `screens[10].widget.options[0].text` | key option Rewrite every return on or before a date $t$; forward returns on $t$ and after must not change | correct | property test of the forward-return alignment (derivation) |
| l4-returns-panel.json | `screens[10].widget.options[1].text` | wrong option The IC of a known signal stays below 0.1 | correct | property test of the forward-return alignment (derivation) |
| l4-returns-panel.json | `screens[10].widget.options[1].why` | why A leak can produce an ordinary-looking IC, and a real signal could exceed 0.1. Test the property, not a number. | correct | property test of the forward-return alignment (derivation) |
| l4-returns-panel.json | `screens[10].widget.options[2].text` | wrong option The panel has no NaN values | correct | property test of the forward-return alignment (derivation) |
| l4-returns-panel.json | `screens[10].widget.options[2].why` | why NaN is correct where a share is not listed and in the last $h$ rows. | correct | property test of the forward-return alignment (derivation) |
| l4-returns-panel.json | `screens[10].widget.options[3].text` | wrong option The forward-return frame has the same shape as `ret` | correct | property test of the forward-return alignment (derivation) |
| l4-returns-panel.json | `screens[10].widget.options[3].why` | why The shape is the same for the leaky version too. | correct | property test of the forward-return alignment (derivation) |
| l4-returns-panel.json | `screens[10].hints[0].text` | hint What must row $t$'s forward return never depend on? | correct | property test of the forward-return alignment (derivation) |
| l4-returns-panel.json | `screens[10].hints[1].text` | hint Returns on day $t$ or before. | correct | property test of the forward-return alignment (derivation) |
| l4-returns-panel.json | `screens[10].hints[2].text` | hint Change them and check row $t$ onwards does not move: the spy from the code screen. | correct | property test of the forward-return alignment (derivation) |
| l4-returns-panel.json | `screens[10].feedback.correct` | feedback The spy test, in the suite, on every change. | correct | property test of the forward-return alignment (derivation) |
| l4-returns-panel.json | `screens[10].feedback.generic` | feedback Not quite right. Pick the test that fails for the off-by-one version and passes for the right one. | correct | property test of the forward-return alignment (derivation) |
| l4-returns-panel.json | `screens[10].feedback.byKey.ic` | feedback A threshold on IC misses small leaks and flags strong real signals. | correct | property test of the forward-return alignment (derivation) |
| l4-returns-panel.json | `screens[10].feedback.byKey.nan` | feedback Some NaN are required by the conventions. | correct | property test of the forward-return alignment (derivation) |
| l4-returns-panel.json | `screens[10].feedback.byKey.shape` | feedback Both versions pass a shape test. | correct | property test of the forward-return alignment (derivation) |
| l4-returns-panel.json | `screens[10].explain.text` | explain The spy test fails for `shift(-4)` and passes for the correct code, whatever the data. It runs in seconds, so it belongs in the suite that guards t... | correct | property test of the forward-return alignment (derivation) |
| l4-returns-panel.json | `quiz[0].prose` | A panel has 1,260 rows. You compute `forward_returns(ret, 21)`. | correct | [CLM]; [PANDAS] (concepts A) |
| l4-returns-panel.json | `quiz[0].question` | How many rows at the end are NaN for every share? | correct | [CLM]; [PANDAS] (concepts A) |
| l4-returns-panel.json | `quiz[0].widget.answer` | key 21 | correct | [CLM]; [PANDAS] (concepts A) |
| l4-returns-panel.json | `quiz[0].widget.accept` | accept 21: their windows run past the last day. | correct | [CLM]; [PANDAS] (concepts A) |
| l4-returns-panel.json | `quiz[0].widget.wrong[0]` | slip twenty = 20 | correct | [CLM]; [PANDAS] (concepts A) |
| l4-returns-panel.json | `quiz[0].widget.wrong[1]` | slip one = 1 | correct | [CLM]; [PANDAS] (concepts A) |
| l4-returns-panel.json | `quiz[0].feedback.correct` | feedback The last 21 rows. | correct | [CLM]; [PANDAS] (concepts A) |
| l4-returns-panel.json | `quiz[0].feedback.generic` | feedback Not quite right. Row $t$ needs days $t + 1$ to $t + 21$. | correct | [CLM]; [PANDAS] (concepts A) |
| l4-returns-panel.json | `quiz[0].feedback.byKey.twenty` | feedback Row 1,239 (the 21st from the end) needs day 1,260, which does not exist: 21 rows. | correct | [CLM]; [PANDAS] (concepts A) |
| l4-returns-panel.json | `quiz[0].feedback.byKey.one` | feedback Every row whose window passes the last day is NaN, not just the last row. | correct | [CLM]; [PANDAS] (concepts A) |
| l4-returns-panel.json | `quiz[0].explain.text` | explain Row $t$ needs 21 later days. The last 21 rows do not have them, so they are NaN for every share. | correct | [CLM]; [PANDAS] (concepts A) |
| l4-returns-panel.json | `quiz[1].prose` | A share returns +5% and then +5% on the two days after $t$. | correct | [CLM]; [PANDAS] (concepts A) |
| l4-returns-panel.json | `quiz[1].question` | What is its two-day forward return on row $t$, in %? | correct | [CLM]; [PANDAS] (concepts A) |
| l4-returns-panel.json | `quiz[1].widget.answer` | key 0.1025 | correct | [CLM]; [PANDAS] (concepts A) |
| l4-returns-panel.json | `quiz[1].widget.accept` | accept 10.25%: $1.05^2 - 1$. | correct | [CLM]; [PANDAS] (concepts A) |
| l4-returns-panel.json | `quiz[1].widget.wrong[0]` | slip sum = 0.1 | correct | [CLM]; [PANDAS] (concepts A) |
| l4-returns-panel.json | `quiz[1].feedback.correct` | feedback 10.25%: the second 5% is earned on a larger sum. | correct | [CLM]; [PANDAS] (concepts A) |
| l4-returns-panel.json | `quiz[1].feedback.generic` | feedback Not quite right. Compound: $1.05 \times 1.05 - 1$. | correct | [CLM]; [PANDAS] (concepts A) |
| l4-returns-panel.json | `quiz[1].feedback.byKey.sum` | feedback You added the returns. Simple returns compound over time. | correct | [CLM]; [PANDAS] (concepts A) |
| l4-returns-panel.json | `quiz[1].explain.text` | explain £100 becomes £105, then £110.25. Adding gives 10%, compounding gives 10.25%. | correct | [CLM]; [PANDAS] (concepts A) |
| l4-returns-panel.json | `quiz[2].prose` | A signal on row $t$ uses closes up to day $t$. A colleague stores the next-day return as `ret.shift(1)`. | correct | [CLM]; [PANDAS] (concepts A) |
| l4-returns-panel.json | `quiz[2].question` | What does row $t$ of that column hold? | correct | [CLM]; [PANDAS] (concepts A) |
| l4-returns-panel.json | `quiz[2].widget.options[0].text` | key option Day $t - 1$'s return: a past return, not a forward one | correct | [CLM]; [PANDAS] (concepts A) |
| l4-returns-panel.json | `quiz[2].widget.options[1].text` | wrong option Day $t + 1$'s return | correct | [CLM]; [PANDAS] (concepts A) |
| l4-returns-panel.json | `quiz[2].widget.options[1].why` | why `shift(1)` moves values down a row, so row $t$ gets day $t - 1$. The forward one is `shift(-1)`. | correct | [CLM]; [PANDAS] (concepts A) |
| l4-returns-panel.json | `quiz[2].widget.options[2].text` | wrong option Day $t$'s return | correct | [CLM]; [PANDAS] (concepts A) |
| l4-returns-panel.json | `quiz[2].widget.options[2].why` | why That would be `ret` itself. | correct | [CLM]; [PANDAS] (concepts A) |
| l4-returns-panel.json | `quiz[2].widget.options[3].text` | wrong option NaN everywhere | correct | [CLM]; [PANDAS] (concepts A) |
| l4-returns-panel.json | `quiz[2].widget.options[3].why` | why Only the first row becomes NaN. | correct | [CLM]; [PANDAS] (concepts A) |
| l4-returns-panel.json | `quiz[2].feedback.correct` | feedback `shift(1)` looks back; `shift(-1)` looks ahead. | correct | [CLM]; [PANDAS] (concepts A) |
| l4-returns-panel.json | `quiz[2].feedback.generic` | feedback Not quite right. Think about which way `shift(1)` moves values. | correct | [CLM]; [PANDAS] (concepts A) |
| l4-returns-panel.json | `quiz[2].explain.text` | explain `shift(1)` moves each value down one row, so row $t$ holds yesterday's return. Testing a signal against it measures nothing about the future. | correct | [CLM]; [PANDAS] (concepts A) |
| l4-returns-panel.json | `quiz[3].prose` | A wide panel has 1,260 dates and 200 shares, with 16,503 NaN cells. | correct | [CLM]; [PANDAS] (concepts A) |
| l4-returns-panel.json | `quiz[3].question` | How many rows does `to_long` return? | correct | [CLM]; [PANDAS] (concepts A) |
| l4-returns-panel.json | `quiz[3].widget.answer` | key 235497 | correct | [CLM]; [PANDAS] (concepts A) |
| l4-returns-panel.json | `quiz[3].widget.accept` | accept 235,497: $1260 \times 200 - 16503$. | correct | [CLM]; [PANDAS] (concepts A) |
| l4-returns-panel.json | `quiz[3].widget.wrong[0]` | slip all = 252000 | correct | [CLM]; [PANDAS] (concepts A) |
| l4-returns-panel.json | `quiz[3].feedback.correct` | feedback One row per listed cell. | correct | [CLM]; [PANDAS] (concepts A) |
| l4-returns-panel.json | `quiz[3].feedback.generic` | feedback Not quite right. Count the cells, minus the NaN ones. | correct | [CLM]; [PANDAS] (concepts A) |
| l4-returns-panel.json | `quiz[3].feedback.byKey.all` | feedback You kept the NaN cells. `to_long` drops them. | correct | [CLM]; [PANDAS] (concepts A) |
| l4-returns-panel.json | `quiz[3].explain.text` | explain $1{,}260 \times 200 = 252{,}000$ cells, of which 16,503 are NaN. The long frame has the other 235,497. | correct | [CLM]; [PANDAS] (concepts A) |
| l4-returns-panel.json | `summary.ideas[0]` | summary The panel is wide: dates as the index, shares as columns, NaN where a share is not in the universe. | correct | [CLM] |
| l4-returns-panel.json | `summary.ideas[1]` | summary Row $t$ of a forward return covers days $t + 1$ to $t + h$; the last $h$ rows are NaN, and a death compounds into the window. | correct | [CLM] |
| l4-returns-panel.json | `summary.ideas[2]` | summary Log returns add over time; simple returns average across shares. | correct | [CLM] |
| l4-returns-panel.json | `summary.formula.tex` | summary 1 + R^{\text{fwd}}_t = \prod_{s=t+1}^{t+h} (1 + r_s) | correct | [CLM] |
| l4-returns-panel.json | `summary.formula.note` | summary Starts the day after the signal. Test it with a spy. | correct | [CLM] |
| l4-returns-panel.json | `summary.trap` | summary A forward return that includes day $t$: one shared day turned an IC of −0.02 into +0.17. | correct | [CLM] |
| l5-momentum-signal.json | `objectives[0]` | objective Build a cross-sectional momentum signal. | correct | [MOM] |
| l5-momentum-signal.json | `objectives[1]` | objective Skip the last month and use only data known on the date. | correct | [MOM] |
| l5-momentum-signal.json | `screens[0].prose` | Two shares each rose 30% over the last year. Share A climbed steadily. Share B went nowhere for eleven months, then jumped in the last month. | correct | [MOM] |
| l5-momentum-signal.json | `screens[0].question` | A momentum study scores each share by its move inside the measured window only. Which share scores higher? | correct | [MOM] |
| l5-momentum-signal.json | `screens[0].widget.options[0].text` | key option Share A | correct | [MOM] |
| l5-momentum-signal.json | `screens[0].widget.options[1].text` | wrong option Share B | correct | [MOM] |
| l5-momentum-signal.json | `screens[0].widget.options[1].why` | why You looked at the last month, where B jumped. That month sits in the skipped band, outside the window. | correct | [MOM] |
| l5-momentum-signal.json | `screens[0].widget.options[2].text` | wrong option They tie, since both rose 30% | correct | [MOM] |
| l5-momentum-signal.json | `screens[0].widget.options[2].why` | why You read the whole year. Inside the measured window B barely moved, while A rose about 27%. | correct | [MOM] |
| l5-momentum-signal.json | `screens[0].hints[0].text` | hint Read each line at the left and right edges of the green band only. | correct | [MOM] |
| l5-momentum-signal.json | `screens[0].hints[1].text` | hint The measured band ends 21 days before today. | correct | [MOM] |
| l5-momentum-signal.json | `screens[0].hints[2].text` | hint Inside the band A goes from £100 to about £127; B stays near £100. | correct | [MOM] |
| l5-momentum-signal.json | `screens[0].feedback.correct` | feedback Correct. Inside the window A rose about 27% and B about 0%. | correct | [MOM] |
| l5-momentum-signal.json | `screens[0].feedback.generic` | feedback Not quite. Compare the two lines inside the measured band only. | correct | [MOM] |
| l5-momentum-signal.json | `screens[0].feedback.byKey.b` | feedback You picked the share that jumped last month. The study ignores that month on purpose. | correct | [MOM] |
| l5-momentum-signal.json | `screens[0].feedback.byKey.tie` | feedback You compared the full year. The study stops measuring a month before today. | correct | [MOM] |
| l5-momentum-signal.json | `screens[0].explain.text` | explain Inside the window A rose from £100 to £126.79, about 27%. B ended the window at £99.65, a fall of 0.35%. The study skips the latest month on purpos... | correct | [MOM] |
| l5-momentum-signal.json | `screens[1].prose` | A real share from our panel, `S019`, as a total-return index over the last 253 closes. Move the two ends of the window and read its return in the c... | correct | [NUM] |
| l5-momentum-signal.json | `screens[1].question` | Set the window to run from 252 days ago to 21 days ago. What return does the caption show? | correct | [NUM] |
| l5-momentum-signal.json | `screens[1].canvas.caption` | Window: {{252 - window.from}} to {{252 - window.to}} days ago. Return: {{fixed((px[window.to] / px[window.from] - 1) * 100, 1)}}% | correct | [NUM] |
| l5-momentum-signal.json | `screens[1].widget.answer` | key 0.342 | correct | [NUM] |
| l5-momentum-signal.json | `screens[1].widget.accept` | accept 34.2%, within 0.2 of a point | correct | [NUM] |
| l5-momentum-signal.json | `screens[1].widget.wrong[0]` | slip year = 0.1556 | correct | [NUM] |
| l5-momentum-signal.json | `screens[1].widget.wrong[1]` | slip month = -0.1389 | correct | [NUM] |
| l5-momentum-signal.json | `screens[1].hints[0].text` | hint The start should read 252 days ago and the end 21 days ago. | correct | [NUM] |
| l5-momentum-signal.json | `screens[1].hints[1].text` | hint Index 0 is 252 days ago, so 21 days ago is index 231. | correct | [NUM] |
| l5-momentum-signal.json | `screens[1].hints[2].text` | hint Set the end slider to 231 and leave the start at 0. Read the caption. | correct | [NUM] |
| l5-momentum-signal.json | `screens[1].feedback.correct` | feedback Correct. S019 rose 34.2% from 252 to 21 days ago. | correct | [NUM] |
| l5-momentum-signal.json | `screens[1].feedback.generic` | feedback Not quite. Put the end of the window at 21 days ago, index 231. | correct | [NUM] |
| l5-momentum-signal.json | `screens[1].feedback.byKey.year` | feedback That is the whole year, 15.6%. The window should stop 21 days before today. | correct | [NUM] |
| l5-momentum-signal.json | `screens[1].feedback.byKey.month` | feedback That is the last month alone, −13.9%. That is the part the study skips. | correct | [NUM] |
| l5-momentum-signal.json | `screens[1].explain.text` | explain From 252 to 21 days ago S019 rose 34.2%. The last month it fell 13.9%, so the whole year shows only 15.6%. The study scores the 34.2% and ignores t... | correct | [NUM] |
| l5-momentum-signal.json | `screens[2].prose` | The score you just read is **12-minus-1 momentum**: the return from 252 trading days ago to 21 days ago. We store it as a sum of daily log returns,... | correct | [MOM] (count of terms, concepts A) |
| l5-momentum-signal.json | `screens[2].question` | How many daily returns go into the sum? | correct | [MOM] (count of terms, concepts A) |
| l5-momentum-signal.json | `screens[2].widget.answer` | key 231 | correct | [MOM] (count of terms, concepts A) |
| l5-momentum-signal.json | `screens[2].widget.accept` | accept 231 exactly: days $t-251$ to $t-21$ inclusive | correct | [MOM] (count of terms, concepts A) |
| l5-momentum-signal.json | `screens[2].widget.wrong[0]` | slip year = 252 | correct | [MOM] (count of terms, concepts A) |
| l5-momentum-signal.json | `screens[2].widget.wrong[1]` | slip fence = 230 | correct | [MOM] (count of terms, concepts A) |
| l5-momentum-signal.json | `screens[2].widget.wrong[2]` | slip fence2 = 232 | correct | [MOM] (count of terms, concepts A) |
| l5-momentum-signal.json | `screens[2].hints[0].text` | hint Count the whole numbers from $t-251$ up to $t-21$. | correct | [MOM] (count of terms, concepts A) |
| l5-momentum-signal.json | `screens[2].hints[1].text` | hint From $a$ to $b$ inclusive there are $b - a + 1$ numbers. | correct | [MOM] (count of terms, concepts A) |
| l5-momentum-signal.json | `screens[2].hints[2].text` | hint $(t-21) - (t-251) + 1 = 231$. | correct | [MOM] (count of terms, concepts A) |
| l5-momentum-signal.json | `screens[2].feedback.correct` | feedback Correct. 231 returns: 252 days less the 21 skipped. | correct | [MOM] (count of terms, concepts A) |
| l5-momentum-signal.json | `screens[2].feedback.generic` | feedback Not quite. Count from $t-251$ to $t-21$, both ends included. | correct | [MOM] (count of terms, concepts A) |
| l5-momentum-signal.json | `screens[2].feedback.byKey.year` | feedback You counted the whole year. The last 21 days are skipped. | correct | [MOM] (count of terms, concepts A) |
| l5-momentum-signal.json | `screens[2].feedback.byKey.fence` | feedback You subtracted the ends, $251 - 21$, and lost one. Both ends count. | correct | [MOM] (count of terms, concepts A) |
| l5-momentum-signal.json | `screens[2].feedback.byKey.fence2` | feedback One too many. From $t-251$ to $t-21$ is $230 + 1$ days. | correct | [MOM] (count of terms, concepts A) |
| l5-momentum-signal.json | `screens[2].explain.text` | explain The returns run from day $t-251$ to day $t-21$: $251 - 21 + 1 = 231$ of them. The first return, on day $t-251$, measures the move from the close of... | correct | [MOM] (count of terms, concepts A) |
| l5-momentum-signal.json | `screens[3].prose` | After a strong year every share's 12-minus-1 return is positive. Our study ranks the shares against each other on the date. It buys the top third a... | correct | cross-sectional against time-series momentum: Moskowitz, Ooi and Pedersen (2012); [MOM] |
| l5-momentum-signal.json | `screens[3].question` | Tap the shares the study buys. | correct | cross-sectional against time-series momentum: Moskowitz, Ooi and Pedersen (2012); [MOM] |
| l5-momentum-signal.json | `screens[3].widget.answer` | key ["r1", "r3"] | correct | cross-sectional against time-series momentum: Moskowitz, Ooi and Pedersen (2012); [MOM] |
| l5-momentum-signal.json | `screens[3].widget.wrong[0]` | slip all = ["r0", "r1", "r2", "r3", "r4", "r5"] | correct | cross-sectional against time-series momentum: Moskowitz, Ooi and Pedersen (2012); [MOM] |
| l5-momentum-signal.json | `screens[3].hints[0].text` | hint A third of six shares is two. | correct | cross-sectional against time-series momentum: Moskowitz, Ooi and Pedersen (2012); [MOM] |
| l5-momentum-signal.json | `screens[3].hints[1].text` | hint Sort the six returns from highest. | correct | cross-sectional against time-series momentum: Moskowitz, Ooi and Pedersen (2012); [MOM] |
| l5-momentum-signal.json | `screens[3].hints[2].text` | hint Brent at +42% and Dee at +35% are the top two. | correct | cross-sectional against time-series momentum: Moskowitz, Ooi and Pedersen (2012); [MOM] |
| l5-momentum-signal.json | `screens[3].feedback.correct` | feedback Correct. Brent and Dee are the top third on this date. | correct | cross-sectional against time-series momentum: Moskowitz, Ooi and Pedersen (2012); [MOM] |
| l5-momentum-signal.json | `screens[3].feedback.generic` | feedback Not quite. Buy only the two highest returns on the date. | correct | cross-sectional against time-series momentum: Moskowitz, Ooi and Pedersen (2012); [MOM] |
| l5-momentum-signal.json | `screens[3].feedback.byKey.all` | feedback You bought every share with a positive return. That is time-series momentum, a different signal. Cross-sectional momentum compares the shares with ... | correct | cross-sectional against time-series momentum: Moskowitz, Ooi and Pedersen (2012); [MOM] |
| l5-momentum-signal.json | `screens[3].feedback.byKey.r5` | feedback Forth at +28% is third of six. The top third is two shares. | correct | cross-sectional against time-series momentum: Moskowitz, Ooi and Pedersen (2012); [MOM] |
| l5-momentum-signal.json | `screens[3].feedback.byKey.r0` | feedback Avon at +20% is in the middle third. | correct | cross-sectional against time-series momentum: Moskowitz, Ooi and Pedersen (2012); [MOM] |
| l5-momentum-signal.json | `screens[3].explain.text` | explain Cross-sectional momentum compares shares with each other on the same date, so it buys Brent and Dee and sells Clyde and Esk. Time-series momentum a... | correct | cross-sectional against time-series momentum: Moskowitz, Ooi and Pedersen (2012); [MOM] |
| l5-momentum-signal.json | `screens[4].prose` | Every signal in our pipeline is a date-by-share frame that uses data up to its date only. A rolling sum ends on its own row, so we shift it down by... | correct | [GRADER] |
| l5-momentum-signal.json | `screens[4].question` | Complete `momentum_12_1(ret, lookback=252, skip=21, min_periods=200)`. | correct | [GRADER] |
| l5-momentum-signal.json | `screens[4].widget.solution` | code model solution: import numpy as np ... | correct | [GRADER] |
| l5-momentum-signal.json | `screens[4].widget.how` | how Check runs 9 hidden tests: two hand-made shares, the NaN rows before 200 returns exist, and short windows passed as arguments. A spy changes the la... | correct | [GRADER] [round 1 fix text] |
| l5-momentum-signal.json | `screens[4].widget.tests` | code 9 hidden tests; the solution passes and the starter fails | correct | [GRADER] [round 1 fix text] |
| l5-momentum-signal.json | `screens[4].widget.mutants[0]` | mutant a signal for a share with no return today: first fails test 9 | correct | [GRADER] [round 1 fix text] |
| l5-momentum-signal.json | `screens[4].hints[0].text` | hint `total` at row $t$ ends on day $t$. We want it to end on day $t - 21$. | correct | [GRADER] |
| l5-momentum-signal.json | `screens[4].hints[1].text` | hint Shifting down by $k$ rows moves each value $k$ days later. | correct | [GRADER] |
| l5-momentum-signal.json | `screens[4].hints[2].text` | hint `mom = total.shift(skip)`. | correct | [GRADER] |
| l5-momentum-signal.json | `screens[4].feedback.correct` | feedback Correct. The spy changed the last 70 days and the signal before them stayed put. | correct | [GRADER] |
| l5-momentum-signal.json | `screens[4].feedback.generic` | feedback Some tests failed. Shift the rolling total down by `skip` rows, a positive shift. | correct | [GRADER] |
| l5-momentum-signal.json | `screens[4].explain.text` | explain `shift(skip)` moves the sum that ended on day $t - 21$ onto row $t$, so row $t$ uses nothing after $t - 21$. A negative shift would pull future ret... | correct | [GRADER] |
| l5-momentum-signal.json | `screens[5].prose` | A share listed 168 trading days ago, about eight months. Our rule needs at least 200 of the 231 returns in the window. | correct | [MOM] (min_periods rule; concepts A) |
| l5-momentum-signal.json | `screens[5].question` | What is its momentum today? | correct | [MOM] (min_periods rule; concepts A) |
| l5-momentum-signal.json | `screens[5].widget.options[0].text` | key option NaN: it has 147 returns in the window, fewer than 200 | correct | [MOM] (min_periods rule; concepts A) |
| l5-momentum-signal.json | `screens[5].widget.options[1].text` | wrong option Its return since listing | correct | [MOM] (min_periods rule; concepts A) |
| l5-momentum-signal.json | `screens[5].widget.options[1].why` | why You filled the missing months with the months it has. That scores it on a shorter window than every other share. | correct | [MOM] (min_periods rule; concepts A) |
| l5-momentum-signal.json | `screens[5].widget.options[2].text` | wrong option 0, a neutral score | correct | [MOM] (min_periods rule; concepts A) |
| l5-momentum-signal.json | `screens[5].widget.options[2].why` | why A zero would put it in the middle of the ranking as if we knew it was average. NaN keeps it out. | correct | [MOM] (min_periods rule; concepts A) |
| l5-momentum-signal.json | `screens[5].widget.options[3].text` | wrong option Its return since listing, scaled up to 231 days | correct | [MOM] (min_periods rule; concepts A) |
| l5-momentum-signal.json | `screens[5].widget.options[3].why` | why Scaling assumes the next months would repeat the first ones. The rule refuses to guess. | correct | [MOM] (min_periods rule; concepts A) |
| l5-momentum-signal.json | `screens[5].hints[0].text` | hint Count its returns that fall inside the window. | correct | [MOM] (min_periods rule; concepts A) |
| l5-momentum-signal.json | `screens[5].hints[1].text` | hint It has returns from day $t-167$ on; the window ends at $t-21$. | correct | [MOM] (min_periods rule; concepts A) |
| l5-momentum-signal.json | `screens[5].hints[2].text` | hint $167 - 21 + 1 = 147$ returns, below the 200 needed. | correct | [MOM] (min_periods rule; concepts A) |
| l5-momentum-signal.json | `screens[5].feedback.correct` | feedback Correct. 147 returns are too few, so it has no score yet. | correct | [MOM] (min_periods rule; concepts A) |
| l5-momentum-signal.json | `screens[5].feedback.generic` | feedback Not quite. Count the returns it has inside the window. | correct | [MOM] (min_periods rule; concepts A) |
| l5-momentum-signal.json | `screens[5].feedback.byKey.since` | feedback You scored it on its own shorter history. Momentum compares like with like, so it waits for 200 returns. | correct | [MOM] (min_periods rule; concepts A) |
| l5-momentum-signal.json | `screens[5].feedback.byKey.zero` | feedback You gave it a neutral score. NaN means not ranked, which is different from average. | correct | [MOM] (min_periods rule; concepts A) |
| l5-momentum-signal.json | `screens[5].explain.text` | explain Its returns inside the window run from day $t-167$ to $t-21$: 147 of them. It first gets a score 220 trading days after its first return, when 200 ... | correct | [MOM] (min_periods rule; concepts A) |
| l5-momentum-signal.json | `screens[6].prose` | A colleague drops the skip: `logret.rolling(252, min_periods=200).sum()`, today included. "Why throw away the most recent month?" On our panel we m... | correct | [MOM]; [NUM]; [MC] |
| l5-momentum-signal.json | `screens[6].question` | Why does our signal skip the last month? | correct | [MOM]; [NUM]; [MC] |
| l5-momentum-signal.json | `screens[6].canvas.caption` | 12-minus-0: run the colleague's version to see | correct | [MOM]; [NUM]; [MC] |
| l5-momentum-signal.json | `screens[6].widget.options[0].text` | key option Returns over the last few weeks tend to reverse, so they point the wrong way for next month | correct | [MOM]; [NUM]; [MC] |
| l5-momentum-signal.json | `screens[6].widget.options[1].text` | wrong option It should not: fresher data always predicts better | correct | [MOM]; [NUM]; [MC] |
| l5-momentum-signal.json | `screens[6].widget.options[1].why` | why You assumed more recent means more useful. Recent returns carry a reversal that works against momentum. | correct | [MOM]; [NUM]; [MC] |
| l5-momentum-signal.json | `screens[6].widget.options[2].text` | wrong option The last month is not known yet on the date | correct | [MOM]; [NUM]; [MC] |
| l5-momentum-signal.json | `screens[6].widget.options[2].why` | why Those returns are in the past, so they are known. The skip is a choice, not a data gap. | correct | [MOM]; [NUM]; [MC] |
| l5-momentum-signal.json | `screens[6].widget.options[3].text` | wrong option A shorter sum is faster to compute | correct | [MOM]; [NUM]; [MC] |
| l5-momentum-signal.json | `screens[6].widget.options[3].why` | why 231 or 252 terms cost the same. The skip is about what the returns predict. | correct | [MOM]; [NUM]; [MC] |
| l5-momentum-signal.json | `screens[6].hints[0].text` | hint Think about what a share does in the week after a sharp move. | correct | [MOM]; [NUM]; [MC] |
| l5-momentum-signal.json | `screens[6].hints[1].text` | hint Lesson 6's subject: short-term reversal. | correct | [MOM]; [NUM]; [MC] |
| l5-momentum-signal.json | `screens[6].hints[2].text` | hint Recent moves partly reverse, which cancels some of the slow drift momentum is after. | correct | [MOM]; [NUM]; [MC] |
| l5-momentum-signal.json | `screens[6].feedback.correct` | feedback Correct. Including the month lowers the IC from 0.0325 to 0.0296 on our panel. | correct | [MOM]; [NUM]; [MC] |
| l5-momentum-signal.json | `screens[6].feedback.generic` | feedback Not quite. Ask what the latest weeks' returns do next. | correct | [MOM]; [NUM]; [MC] |
| l5-momentum-signal.json | `screens[6].feedback.byKey.fresh` | feedback You took fresher data to be better data. On our panel the IC falls from 0.0325 to 0.0296 when the month is included. | correct | [MOM]; [NUM]; [MC] |
| l5-momentum-signal.json | `screens[6].feedback.byKey.unknown` | feedback You treated the skip as missing data. The returns are known; we leave them out because they reverse. | correct | [MOM]; [NUM]; [MC] |
| l5-momentum-signal.json | `screens[6].explain.text` | explain Recent returns contain a transient part that reverses (Jegadeesh, 1990), so they work against the slow drift. On our panel the mean IC falls from 0... | correct | [MOM]; [NUM]; [MC] |
| l5-momentum-signal.json | `screens[6].explain.canvas.caption` | explain 12-minus-1: 0.0325; 12-minus-0: 0.0296 | correct | [MOM]; [NUM]; [MC] |
| l5-momentum-signal.json | `screens[7].prose` | We store momentum as a sum of daily log returns. Show that it is the log of one price ratio, with $P$ the total-return price. | correct | [MOM] |
| l5-momentum-signal.json | `screens[7].question` | Put the lines in order. | correct | [MOM] |
| l5-momentum-signal.json | `screens[7].widget.answer` | key ["d1", "d2", "d3", "d4", "d5"] | correct | [MOM] |
| l5-momentum-signal.json | `screens[7].widget.lines[0].text` | step $m_{i,t} = \sum_{s=t-251}^{t-21} \ln(1 + r_{i,s})$, the definition | correct | [MOM] |
| l5-momentum-signal.json | `screens[7].widget.lines[1].text` | step $= \sum_{s=t-251}^{t-21} \ln \dfrac{P_{i,s}}{P_{i,s-1}}$, since $1 + r_{i,s} = P_{i,s}/P_{i,s-1}$ | correct | [MOM] |
| l5-momentum-signal.json | `screens[7].widget.lines[2].text` | step $= \sum_{s=t-251}^{t-21} \left(\ln P_{i,s} - \ln P_{i,s-1}\right)$, the log of a ratio is a difference | correct | [MOM] |
| l5-momentum-signal.json | `screens[7].widget.lines[3].text` | step $= \ln P_{i,t-21} - \ln P_{i,t-252}$, every inner term cancels | correct | [MOM] |
| l5-momentum-signal.json | `screens[7].widget.lines[4].text` | step so $e^{m_{i,t}} - 1$ is the simple return from $t-252$ to $t-21$ | correct | [MOM] |
| l5-momentum-signal.json | `screens[7].hints[0].text` | hint Start from the definition. | correct | [MOM] |
| l5-momentum-signal.json | `screens[7].hints[1].text` | hint Turn each return into a price ratio before taking logs apart. | correct | [MOM] |
| l5-momentum-signal.json | `screens[7].hints[2].text` | hint Definition, price ratio, difference of logs, cancel, undo the log. | correct | [MOM] |
| l5-momentum-signal.json | `screens[7].feedback.correct` | feedback Correct. The sum telescopes to one log price ratio. | correct | [MOM] |
| l5-momentum-signal.json | `screens[7].feedback.generic` | feedback Not quite. Each line should follow from the one above it. | correct | [MOM] |
| l5-momentum-signal.json | `screens[7].feedback.byKey.d4` | feedback The cancellation needs the sum written as differences first. | correct | [MOM] |
| l5-momentum-signal.json | `screens[7].feedback.byKey.d5` | feedback Undoing the log comes last, once the sum is one log ratio. | correct | [MOM] |
| l5-momentum-signal.json | `screens[7].explain.text` | explain Writing each term as $\ln P_{i,s} - \ln P_{i,s-1}$ makes neighbours cancel, leaving the two ends. So the sum is $\ln(P_{i,t-21}/P_{i,t-252})$, and ... | correct | [MOM] |
| l5-momentum-signal.json | `screens[8].prose` | On each date $t$ and for each listed share $i$: $$m_{i,t} = \sum_{s=t-251}^{t-21} \ln(1 + r_{i,s}), \quad \text{NaN unless at least 200 returns exi... | correct | [MOM] |
| l5-momentum-signal.json | `screens[8].question` | A share died 40 trading days ago. What is its momentum today? | correct | [MOM] |
| l5-momentum-signal.json | `screens[8].widget.options[0].text` | key option NaN: it is not listed today, so it has no signal | correct | [MOM] |
| l5-momentum-signal.json | `screens[8].widget.options[1].text` | wrong option Its last value before it died | correct | [MOM] |
| l5-momentum-signal.json | `screens[8].widget.options[1].why` | why You carried the signal forward. A dead share cannot be bought or sold today. | correct | [MOM] |
| l5-momentum-signal.json | `screens[8].widget.options[2].text` | wrong option The sum of the returns it has in the window | correct | [MOM] |
| l5-momentum-signal.json | `screens[8].widget.options[2].why` | why Its window still holds old returns, but it is not in today's universe. The `where(ret.notna())` line removes it. | correct | [MOM] |
| l5-momentum-signal.json | `screens[8].feedback.correct` | feedback Correct. On dates before it died it had a score; after, NaN. | correct | [MOM] |
| l5-momentum-signal.json | `screens[8].feedback.generic` | feedback Not quite. Ask whether the share can be traded today. | correct | [MOM] |
| l5-momentum-signal.json | `screens[8].explain.text` | explain The last line of `momentum_12_1` blanks every share whose return today is NaN. Before its death the share had a signal and was ranked as usual. Its... | correct | [MOM] |
| l5-momentum-signal.json | `screens[9].prose` | Momentum is one of the best-documented patterns in shares (Jegadeesh and Titman, 1993). In spring 2009, after the 2008 fall, the losers rebounded f... | correct | momentum crashes: Daniel and Moskowitz (2016), J. Financial Economics 122 |
| l5-momentum-signal.json | `screens[9].question` | What should the drawdown section of a momentum research note say? | correct | momentum crashes: Daniel and Moskowitz (2016), J. Financial Economics 122 |
| l5-momentum-signal.json | `screens[9].widget.options[0].text` | key option The worst drawdown and when it happened, plus the warning that momentum can crash when beaten-down shares rebound | correct | momentum crashes: Daniel and Moskowitz (2016), J. Financial Economics 122 |
| l5-momentum-signal.json | `screens[9].widget.options[1].text` | wrong option Nothing, since our seeded panel has no crash | correct | momentum crashes: Daniel and Moskowitz (2016), J. Financial Economics 122 |
| l5-momentum-signal.json | `screens[9].widget.options[1].why` | why You trusted the sample to show every risk. A note says what the data could not test, and 2009 is the known case. | correct | momentum crashes: Daniel and Moskowitz (2016), J. Financial Economics 122 |
| l5-momentum-signal.json | `screens[9].widget.options[2].text` | wrong option Only the average return, since crashes are rare | correct | momentum crashes: Daniel and Moskowitz (2016), J. Financial Economics 122 |
| l5-momentum-signal.json | `screens[9].widget.options[2].why` | why Rare and large is exactly what a drawdown section exists for. | correct | momentum crashes: Daniel and Moskowitz (2016), J. Financial Economics 122 |
| l5-momentum-signal.json | `screens[9].widget.options[3].text` | wrong option That the book is safe because it is long and short in equal amounts | correct | momentum crashes: Daniel and Moskowitz (2016), J. Financial Economics 122 |
| l5-momentum-signal.json | `screens[9].widget.options[3].why` | why Equal money long and short is not crash-proof. In 2009 the short side held high-beta losers that rallied hardest. | correct | momentum crashes: Daniel and Moskowitz (2016), J. Financial Economics 122 |
| l5-momentum-signal.json | `screens[9].hints[0].text` | hint What did the 2009 episode do to a long-short book? | correct | momentum crashes: Daniel and Moskowitz (2016), J. Financial Economics 122 |
| l5-momentum-signal.json | `screens[9].hints[1].text` | hint A seeded panel only contains the risks we planted. | correct | momentum crashes: Daniel and Moskowitz (2016), J. Financial Economics 122 |
| l5-momentum-signal.json | `screens[9].hints[2].text` | hint The note reports the worst drawdown and names the crash risk the sample may not show. | correct | momentum crashes: Daniel and Moskowitz (2016), J. Financial Economics 122 |
| l5-momentum-signal.json | `screens[9].feedback.correct` | feedback Correct. The note reports what the sample shows and names what it cannot. | correct | momentum crashes: Daniel and Moskowitz (2016), J. Financial Economics 122 |
| l5-momentum-signal.json | `screens[9].feedback.generic` | feedback Not quite. Think of what a reader needs to know about the worst case. | correct | momentum crashes: Daniel and Moskowitz (2016), J. Financial Economics 122 |
| l5-momentum-signal.json | `screens[9].feedback.byKey.safe` | feedback You took dollar neutral to mean risk neutral. Level 4 measures the market exposure that remains. | correct | momentum crashes: Daniel and Moskowitz (2016), J. Financial Economics 122 |
| l5-momentum-signal.json | `screens[9].explain.text` | explain A momentum book is short the recent losers, and after a crash those are high-beta shares that can rebound fast. Our panel has no such episode, so t... | correct | momentum crashes: Daniel and Moskowitz (2016), J. Financial Economics 122 |
| l5-momentum-signal.json | `quiz[0].prose` | A colleague computes `logret.rolling(231, min_periods=200).sum().shift(-21)`. Its monthly rank IC on our panel is 0.30, with a t statistic of 24.5. | correct | [MOM] (concepts A) |
| l5-momentum-signal.json | `quiz[0].question` | What went wrong? | correct | [MOM] (concepts A) |
| l5-momentum-signal.json | `quiz[0].widget.options[0].text` | key option `shift(-21)` moves future returns onto row $t$: the signal sees the month it predicts | correct | [MOM] (concepts A) |
| l5-momentum-signal.json | `quiz[0].widget.options[1].text` | wrong option Nothing: the signal is very strong | correct | [MOM] (concepts A) |
| l5-momentum-signal.json | `quiz[0].widget.options[1].why` | why You took a huge IC at face value. A simple signal this good is a bug until proved otherwise. | correct | [MOM] (concepts A) |
| l5-momentum-signal.json | `quiz[0].widget.options[2].text` | wrong option It forgot the skip but is otherwise fine | correct | [MOM] (concepts A) |
| l5-momentum-signal.json | `quiz[0].widget.options[2].why` | why The skip is there in the window length. The problem is the direction of the shift. | correct | [MOM] (concepts A) |
| l5-momentum-signal.json | `quiz[0].feedback.correct` | feedback Correct. A negative shift pulls the next 21 days onto today. | correct | [MOM] (concepts A) |
| l5-momentum-signal.json | `quiz[0].feedback.generic` | feedback Not quite. Ask which days row $t$ now covers. | correct | [MOM] (concepts A) |
| l5-momentum-signal.json | `quiz[0].explain.text` | explain With `shift(-21)` row $t$ covers days $t-209$ to $t+21$, which includes the forward month. The IC jumps from 0.0325 to 0.2985. Our spy test catches... | correct | [MOM] (concepts A) |
| l5-momentum-signal.json | `quiz[1].prose` | Over a share's window the daily log returns sum to 0.18. | correct | [MOM] (concepts A) |
| l5-momentum-signal.json | `quiz[1].question` | What is its simple return from 252 to 21 days ago? | correct | [MOM] (concepts A) |
| l5-momentum-signal.json | `quiz[1].widget.answer` | key 0.1972 | correct | [MOM] (concepts A) |
| l5-momentum-signal.json | `quiz[1].widget.accept` | accept 19.7%, from $e^{0.18} - 1$ | correct | [MOM] (concepts A) |
| l5-momentum-signal.json | `quiz[1].widget.wrong[0]` | slip same = 0.18 | correct | [MOM] (concepts A) |
| l5-momentum-signal.json | `quiz[1].feedback.correct` | feedback Correct. $e^{0.18} - 1 = 0.1972$. | correct | [MOM] (concepts A) |
| l5-momentum-signal.json | `quiz[1].feedback.generic` | feedback Not quite. Undo the log with the exponential. | correct | [MOM] (concepts A) |
| l5-momentum-signal.json | `quiz[1].feedback.byKey.same` | feedback You read the log return as a simple return. Undo the log: $e^{0.18} - 1$. | correct | [MOM] (concepts A) |
| l5-momentum-signal.json | `quiz[1].explain.text` | explain The sum is $\ln(P_{t-21}/P_{t-252})$, so the ratio is $e^{0.18} = 1.1972$. The simple return is 19.7%. | correct | [MOM] (concepts A) |
| l5-momentum-signal.json | `quiz[2].prose` | A share dies on 1 June. Our panel keeps its last return, a fall of 70%. | correct | [MOM] (concepts A) |
| l5-momentum-signal.json | `quiz[2].question` | Which dates give it a momentum value? | correct | [MOM] (concepts A) |
| l5-momentum-signal.json | `quiz[2].widget.options[0].text` | key option Dates up to 1 June with at least 200 returns in the window; none after | correct | [MOM] (concepts A) |
| l5-momentum-signal.json | `quiz[2].widget.options[1].text` | wrong option Every date, since its window keeps old returns | correct | [MOM] (concepts A) |
| l5-momentum-signal.json | `quiz[2].widget.options[1].why` | why You forgot the last line: a share not listed on the date gets NaN. | correct | [MOM] (concepts A) |
| l5-momentum-signal.json | `quiz[2].widget.options[2].text` | wrong option None, since dead shares are dropped from the study | correct | [MOM] (concepts A) |
| l5-momentum-signal.json | `quiz[2].widget.options[2].why` | why Dropping dead shares is survivorship bias, which level 1 removed. It is ranked while alive. | correct | [MOM] (concepts A) |
| l5-momentum-signal.json | `quiz[2].feedback.correct` | feedback Correct. Alive, it is ranked; after its death, NaN. | correct | [MOM] (concepts A) |
| l5-momentum-signal.json | `quiz[2].feedback.generic` | feedback Not quite. Ask whether the share is listed on each date. | correct | [MOM] (concepts A) |
| l5-momentum-signal.json | `quiz[2].explain.text` | explain While listed the share is scored and ranked like any other. From the day after its death `where(ret.notna())` blanks it. Its −70% return still coun... | correct | [MOM] (concepts A) |
| l5-momentum-signal.json | `quiz[3].prose` | In a falling year every share has a negative 12-minus-1 return. | correct | [MOM] (concepts A) |
| l5-momentum-signal.json | `quiz[3].question` | What does cross-sectional momentum do on that date? | correct | [MOM] (concepts A) |
| l5-momentum-signal.json | `quiz[3].widget.options[0].text` | key option It still buys the shares that fell least and sells those that fell most | correct | [MOM] (concepts A) |
| l5-momentum-signal.json | `quiz[3].widget.options[1].text` | wrong option It holds nothing, since no share has positive momentum | correct | [MOM] (concepts A) |
| l5-momentum-signal.json | `quiz[3].widget.options[1].why` | why That is time-series momentum's rule. Ours compares shares with each other. | correct | [MOM] (concepts A) |
| l5-momentum-signal.json | `quiz[3].widget.options[2].text` | wrong option It sells every share | correct | [MOM] (concepts A) |
| l5-momentum-signal.json | `quiz[3].widget.options[2].why` | why Selling everything is a market bet. A cross-sectional book is long some shares and short others. | correct | [MOM] (concepts A) |
| l5-momentum-signal.json | `quiz[3].feedback.correct` | feedback Correct. Only the order across shares matters. | correct | [MOM] (concepts A) |
| l5-momentum-signal.json | `quiz[3].feedback.generic` | feedback Not quite. Compare the shares with each other. | correct | [MOM] (concepts A) |
| l5-momentum-signal.json | `quiz[3].explain.text` | explain Cross-sectional momentum ranks the shares on the date, so a market-wide fall changes nothing about the order. The fallers-least are the winners. Ti... | correct | [MOM] (concepts A) |
| l5-momentum-signal.json | `summary.ideas[0]` | summary 12-minus-1 momentum sums a share's daily log returns from 252 to 21 trading days ago: the log of one price ratio. | correct | [MOM] |
| l5-momentum-signal.json | `summary.ideas[1]` | summary It skips the latest month because recent moves partly reverse; on our panel including it lowers the IC from 0.0325 to 0.0296. | correct | [MOM] |
| l5-momentum-signal.json | `summary.ideas[2]` | summary It is cross-sectional: we rank shares against each other on each date, with NaN for shares with under 200 returns or not listed. | correct | [MOM] |
| l5-momentum-signal.json | `summary.formula.tex` | summary m_{i,t} = \sum_{s=t-251}^{t-21} \ln(1 + r_{i,s}) | correct | [MOM] |
| l5-momentum-signal.json | `summary.formula.note` | summary In pandas: `np.log1p(ret).rolling(231, min_periods=200).sum().shift(21)`. | correct | [MOM] |
| l5-momentum-signal.json | `summary.trap` | summary A negative shift, or no skip at all, lets the signal see the returns it is meant to predict, or the ones that reverse. | correct | [MOM] |
| l6-reversal-signal.json | `objectives[0]` | objective Build a one-week reversal signal. | correct | [REV] |
| l6-reversal-signal.json | `objectives[1]` | objective Measure how fast a signal's ranking changes from day to day. | correct | [REV] |
| l6-reversal-signal.json | `screens[0].prose` | A large share fell 8% over five days. There was no news: no results, no profit warning, no takeover. Someone was selling in a hurry. | correct | [REV] |
| l6-reversal-signal.json | `screens[0].question` | What tends to happen over the next week? | correct | [REV] |
| l6-reversal-signal.json | `screens[0].widget.options[0].text` | key option It tends to win back part of the fall | correct | [REV] |
| l6-reversal-signal.json | `screens[0].widget.options[1].text` | wrong option It tends to keep falling, as momentum says | correct | [REV] |
| l6-reversal-signal.json | `screens[0].widget.options[1].why` | why Momentum works over months. Over days, a fall with no news tends to partly reverse. | correct | [REV] |
| l6-reversal-signal.json | `screens[0].widget.options[2].text` | wrong option Nothing predictable: each day is a coin toss | correct | [REV] |
| l6-reversal-signal.json | `screens[0].widget.options[2].why` | why Close, for most days. But after a hurried sale with no news the price has overshot, and part of the overshoot comes back. | correct | [REV] |
| l6-reversal-signal.json | `screens[0].hints[0].text` | hint Ask why the price fell with nothing new to learn. | correct | [REV] |
| l6-reversal-signal.json | `screens[0].hints[1].text` | hint A seller in a hurry pays a concession to whoever takes the shares. | correct | [REV] |
| l6-reversal-signal.json | `screens[0].hints[2].text` | hint When the selling stops, the concession fades and the price drifts back up. | correct | [REV] |
| l6-reversal-signal.json | `screens[0].feedback.correct` | feedback Correct. Part of the fall comes back as the pressure fades. | correct | [REV] |
| l6-reversal-signal.json | `screens[0].feedback.generic` | feedback Not quite. Think about a price pushed down by selling rather than by news. | correct | [REV] |
| l6-reversal-signal.json | `screens[0].feedback.byKey.more` | feedback You applied momentum to a five-day move. Over a week the sign flips. | correct | [REV] |
| l6-reversal-signal.json | `screens[0].feedback.byKey.nothing` | feedback You assumed no pattern. With no news, the fall is mostly overshoot, and overshoot fades. | correct | [REV] |
| l6-reversal-signal.json | `screens[0].explain.text` | explain A hurried seller pushes the price below its value, and buyers who step in are paid for it. As the pressure fades the price recovers part of the fal... | correct | [REV] |
| l6-reversal-signal.json | `screens[1].prose` | Our panel plants a transient part in every price. Each day 80% of yesterday's overshoot is left: $u_t = 0.8\,u_{t-1} + \text{noise}$. Drag the poin... | correct | [REV] (concepts A) |
| l6-reversal-signal.json | `screens[1].question` | After about how many days is half of an overshoot gone? | correct | [REV] (concepts A) |
| l6-reversal-signal.json | `screens[1].canvas.caption` | After {{fixed(P.x, 1)}} days, {{fixed(pow(0.8, P.x) * 100, 0)}}% of the overshoot is left. | correct | [REV] (concepts A) |
| l6-reversal-signal.json | `screens[1].widget.answer` | key 3.1 | correct | [REV] (concepts A) |
| l6-reversal-signal.json | `screens[1].widget.accept` | accept 3.1 days, from $\ln 0.5 / \ln 0.8 = 3.106$ | correct | [REV] (concepts A) |
| l6-reversal-signal.json | `screens[1].widget.wrong[0]` | slip linear = 2.5 | correct | [REV] (concepts A) |
| l6-reversal-signal.json | `screens[1].widget.wrong[1]` | slip five = 5 | correct | [REV] (concepts A) |
| l6-reversal-signal.json | `screens[1].hints[0].text` | hint Drag until the caption reads 50%. | correct | [REV] (concepts A) |
| l6-reversal-signal.json | `screens[1].hints[1].text` | hint Solve $0.8^h = 0.5$. | correct | [REV] (concepts A) |
| l6-reversal-signal.json | `screens[1].hints[2].text` | hint $h = \ln 0.5 / \ln 0.8 \approx 3.1$. | correct | [REV] (concepts A) |
| l6-reversal-signal.json | `screens[1].feedback.correct` | feedback Correct. The half-life is about 3.1 days. | correct | [REV] (concepts A) |
| l6-reversal-signal.json | `screens[1].feedback.generic` | feedback Not quite. Find where the curve crosses the half line. | correct | [REV] (concepts A) |
| l6-reversal-signal.json | `screens[1].feedback.byKey.linear` | feedback You took off 20% of the original each day. The fade is 20% of what is left, so it slows. | correct | [REV] (concepts A) |
| l6-reversal-signal.json | `screens[1].feedback.byKey.five` | feedback Five days leaves $0.8^5 = 33\%$, already past half. | correct | [REV] (concepts A) |
| l6-reversal-signal.json | `screens[1].explain.text` | explain Solving $0.8^h = 0.5$ gives $h = \ln 0.5 / \ln 0.8 \approx 3.1$ days. After a week, $0.8^5 = 33\%$ is left. So a signal built from the past week ca... | correct | [REV] (concepts A) |
| l6-reversal-signal.json | `screens[2].prose` | Our **reversal signal** is minus the past five-day log return: $$v_{i,t} = -\sum_{s=t-4}^{t} \ln(1 + r_{i,s}).$$ A share that fell scores high, and... | correct | [REV] (concepts A) |
| l6-reversal-signal.json | `screens[2].question` | What is $v_{i,t}$? Give a decimal to four places. | correct | [REV] (concepts A) |
| l6-reversal-signal.json | `screens[2].widget.answer` | key 0.081 | correct | [REV] (concepts A) |
| l6-reversal-signal.json | `screens[2].widget.accept` | accept 0.0810 ± 0.0003 | correct | [REV] (concepts A) |
| l6-reversal-signal.json | `screens[2].widget.wrong[0]` | slip sign = -0.081 | correct | [REV] (concepts A) |
| l6-reversal-signal.json | `screens[2].widget.wrong[1]` | slip simple = 0.08 | correct | [REV] (concepts A) |
| l6-reversal-signal.json | `screens[2].hints[0].text` | hint Take $\ln(1 + r)$ of each return, add them, then flip the sign. | correct | [REV] (concepts A) |
| l6-reversal-signal.json | `screens[2].hints[1].text` | hint $\ln(0.98) = -0.0202$, $\ln(1.005) = 0.0050$. | correct | [REV] (concepts A) |
| l6-reversal-signal.json | `screens[2].hints[2].text` | hint The logs sum to $-0.0810$, so $v = 0.0810$. | correct | [REV] (concepts A) |
| l6-reversal-signal.json | `screens[2].feedback.correct` | feedback Correct. $v = 0.0810$: a loser this week, a buy for reversal. | correct | [REV] (concepts A) |
| l6-reversal-signal.json | `screens[2].feedback.generic` | feedback Not quite. Sum the five log returns and change the sign. | correct | [REV] (concepts A) |
| l6-reversal-signal.json | `screens[2].feedback.byKey.sign` | feedback You kept the sign of the past return. Reversal buys losers, so it flips it. | correct | [REV] (concepts A) |
| l6-reversal-signal.json | `screens[2].feedback.byKey.simple` | feedback You added the simple returns. Our signals add log returns, which here gives 0.0810. | correct | [REV] (concepts A) |
| l6-reversal-signal.json | `screens[2].explain.text` | explain The five logs are $-0.0202, -0.0151, -0.0305, 0.0050, -0.0202$, summing to $-0.0810$. Flipping the sign gives $v = 0.0810$. A share that rose would... | correct | [REV] (concepts A) |
| l6-reversal-signal.json | `screens[3].prose` | We built three reversal signals on our panel: minus the past 1-day, 5-day and 21-day log return. Each is scored against the next week's return on a... | correct | [REV]; [NUM]; [MC] |
| l6-reversal-signal.json | `screens[3].question` | Which look-back predicts next week best? | correct | [REV]; [NUM]; [MC] |
| l6-reversal-signal.json | `screens[3].canvas.caption` | Predict first: the bars fill in the explanation. | correct | [REV]; [NUM]; [MC] |
| l6-reversal-signal.json | `screens[3].widget.options[0].text` | key option 5 days | correct | [REV]; [NUM]; [MC] |
| l6-reversal-signal.json | `screens[3].widget.options[1].text` | wrong option 1 day | correct | [REV]; [NUM]; [MC] |
| l6-reversal-signal.json | `screens[3].widget.options[1].why` | why One day holds only the newest overshoot. Moves from two to four days ago are still unwinding and it misses them. | correct | [REV]; [NUM]; [MC] |
| l6-reversal-signal.json | `screens[3].widget.options[2].text` | wrong option 21 days | correct | [REV]; [NUM]; [MC] |
| l6-reversal-signal.json | `screens[3].widget.options[2].why` | why A month mixes in overshoot that has already faded, plus the slow drift, which points the other way. | correct | [REV]; [NUM]; [MC] |
| l6-reversal-signal.json | `screens[3].hints[0].text` | hint The overshoot halves in about 3 days. | correct | [REV]; [NUM]; [MC] |
| l6-reversal-signal.json | `screens[3].hints[1].text` | hint Which window holds the overshoot that is still to come back? | correct | [REV]; [NUM]; [MC] |
| l6-reversal-signal.json | `screens[3].hints[2].text` | hint A week covers the recent overshoot without much that has already faded. | correct | [REV]; [NUM]; [MC] |
| l6-reversal-signal.json | `screens[3].feedback.correct` | feedback Correct. Five days gives 0.0243, above 0.0142 and 0.0174. | correct | [REV]; [NUM]; [MC] |
| l6-reversal-signal.json | `screens[3].feedback.generic` | feedback Not quite. Match the window to the 3-day half-life. | correct | [REV]; [NUM]; [MC] |
| l6-reversal-signal.json | `screens[3].feedback.byKey.d1` | feedback You picked the freshest window. It is noisier and misses the days just before. | correct | [REV]; [NUM]; [MC] |
| l6-reversal-signal.json | `screens[3].feedback.byKey.d21` | feedback You picked the longest window. Most of a month's overshoot has already reversed. | correct | [REV]; [NUM]; [MC] |
| l6-reversal-signal.json | `screens[3].explain.text` | explain On 247 to 250 weekly dates the mean rank IC is 0.0142 for one day, 0.0243 for five and 0.0174 for 21. Five days matches the planted half-life of ab... | correct | [REV]; [NUM]; [MC] |
| l6-reversal-signal.json | `screens[3].explain.canvas.caption` | explain Mean IC against the next week, weekly dates | correct | [REV]; [NUM]; [MC] |
| l6-reversal-signal.json | `screens[4].prose` | Row $t$ sums days $t-4$ to $t$, today's close included, which is known on date $t$. A window with any missing day is NaN: a share listed three days... | correct | [GRADER] |
| l6-reversal-signal.json | `screens[4].question` | Complete `reversal_5d(ret)`. | correct | [GRADER] |
| l6-reversal-signal.json | `screens[4].widget.solution` | code model solution: import numpy as np ... | correct | [GRADER] |
| l6-reversal-signal.json | `screens[4].widget.how` | how Check runs 6 hidden tests: hand-made returns, the NaN rule around a missing day, a spy that changes every return after a date, and `make_panel(30, ... | correct | [GRADER] |
| l6-reversal-signal.json | `screens[4].widget.tests` | code 6 hidden tests; the solution passes and the starter fails | correct | [GRADER] |
| l6-reversal-signal.json | `screens[4].hints[0].text` | hint A rolling window of 5 ends on its own row. | correct | [GRADER] |
| l6-reversal-signal.json | `screens[4].hints[1].text` | hint `rolling(5, min_periods=5)` refuses a window with a gap. | correct | [GRADER] |
| l6-reversal-signal.json | `screens[4].hints[2].text` | hint `past5 = logret.rolling(5, min_periods=5).sum()`. | correct | [GRADER] |
| l6-reversal-signal.json | `screens[4].feedback.correct` | feedback Correct. One missing day blanks the five windows that contain it. | correct | [GRADER] |
| l6-reversal-signal.json | `screens[4].feedback.generic` | feedback Some tests failed. Use a rolling 5-day sum that needs all five days. | correct | [GRADER] |
| l6-reversal-signal.json | `screens[4].explain.text` | explain `rolling(5)` already ends on row $t$, so there is no shift: the signal uses today's close and is traded from tomorrow. `min_periods=5` gives NaN fo... | correct | [GRADER] |
| l6-reversal-signal.json | `screens[5].prose` | In real data a closing price can be a trade at the bid or at the ask. Here a share's quote never moves: bid £99.95, ask £100.05. Its closes alterna... | correct | bid-ask bounce: Roll (1984), J. Finance 39; Campbell, Lo and MacKinlay ch. 3.2 |
| l6-reversal-signal.json | `screens[5].question` | What does a one-day reversal signal see in this share? | correct | bid-ask bounce: Roll (1984), J. Finance 39; Campbell, Lo and MacKinlay ch. 3.2 |
| l6-reversal-signal.json | `screens[5].widget.options[0].text` | key option A reversal every day that no one can trade, since buying costs the ask and selling earns the bid | correct | bid-ask bounce: Roll (1984), J. Finance 39; Campbell, Lo and MacKinlay ch. 3.2 |
| l6-reversal-signal.json | `screens[5].widget.options[1].text` | wrong option A real, tradeable edge of 0.10% a day | correct | bid-ask bounce: Roll (1984), J. Finance 39; Campbell, Lo and MacKinlay ch. 3.2 |
| l6-reversal-signal.json | `screens[5].widget.options[1].why` | why You took the closes as prices you could trade at. Buying at £99.95 needs a seller at the bid; you pay the ask. | correct | bid-ask bounce: Roll (1984), J. Finance 39; Campbell, Lo and MacKinlay ch. 3.2 |
| l6-reversal-signal.json | `screens[5].widget.options[2].text` | wrong option Nothing, since the returns average zero | correct | bid-ask bounce: Roll (1984), J. Finance 39; Campbell, Lo and MacKinlay ch. 3.2 |
| l6-reversal-signal.json | `screens[5].widget.options[2].why` | why The average is zero, but each day's return predicts the next one's sign perfectly. That is what the signal reads. | correct | bid-ask bounce: Roll (1984), J. Finance 39; Campbell, Lo and MacKinlay ch. 3.2 |
| l6-reversal-signal.json | `screens[5].hints[0].text` | hint What price do you pay when you buy? | correct | bid-ask bounce: Roll (1984), J. Finance 39; Campbell, Lo and MacKinlay ch. 3.2 |
| l6-reversal-signal.json | `screens[5].hints[1].text` | hint A buyer pays the ask, £100.05; a seller gets the bid. | correct | bid-ask bounce: Roll (1984), J. Finance 39; Campbell, Lo and MacKinlay ch. 3.2 |
| l6-reversal-signal.json | `screens[5].hints[2].text` | hint The pattern is the bid-ask bounce: it looks like reversal and earns nothing after the spread. | correct | bid-ask bounce: Roll (1984), J. Finance 39; Campbell, Lo and MacKinlay ch. 3.2 |
| l6-reversal-signal.json | `screens[5].feedback.correct` | feedback Correct. This is the bid-ask bounce. | correct | bid-ask bounce: Roll (1984), J. Finance 39; Campbell, Lo and MacKinlay ch. 3.2 |
| l6-reversal-signal.json | `screens[5].feedback.generic` | feedback Not quite. Ask what prices you could actually trade at. | correct | bid-ask bounce: Roll (1984), J. Finance 39; Campbell, Lo and MacKinlay ch. 3.2 |
| l6-reversal-signal.json | `screens[5].explain.text` | explain The closes bounce between bid and ask, so every rise is followed by a fall. A reversal signal scores this as edge, yet each trade gives the spread ... | correct | bid-ask bounce: Roll (1984), J. Finance 39; Campbell, Lo and MacKinlay ch. 3.2 |
| l6-reversal-signal.json | `screens[6].prose` | A signal that changes fast forces the book to trade fast. We measure it as the rank correlation across shares between the signal today and `lag` da... | correct | [GRADER]; rank autocorrelation of overlapping windows (derivation: 4 of 5 days shared at lag 1) |
| l6-reversal-signal.json | `screens[6].question` | Complete `signal_autocorr(signal, lag)`. | correct | [GRADER]; rank autocorrelation of overlapping windows (derivation: 4 of 5 days shared at lag 1) |
| l6-reversal-signal.json | `screens[6].widget.solution` | code model solution: import numpy as np ... | correct | [GRADER]; rank autocorrelation of overlapping windows (derivation: 4 of 5 days shared at lag 1) |
| l6-reversal-signal.json | `screens[6].widget.how` | how Check runs 6 hidden tests: two hand-made frames, one with gaps and a date with only two shares in common, and both signals on `make_panel(30, 300, ... | correct | [GRADER]; rank autocorrelation of overlapping windows (derivation: 4 of 5 days shared at lag 1) |
| l6-reversal-signal.json | `screens[6].widget.tests` | code 6 hidden tests; the solution passes and the starter fails | correct | [GRADER]; rank autocorrelation of overlapping windows (derivation: 4 of 5 days shared at lag 1) |
| l6-reversal-signal.json | `screens[6].hints[0].text` | hint pandas can correlate two frames row by row. | correct | [GRADER]; rank autocorrelation of overlapping windows (derivation: 4 of 5 days shared at lag 1) |
| l6-reversal-signal.json | `screens[6].hints[1].text` | hint `DataFrame.corrwith(other, axis=1)` pairs up rows. | correct | [GRADER]; rank autocorrelation of overlapping windows (derivation: 4 of 5 days shared at lag 1) |
| l6-reversal-signal.json | `screens[6].hints[2].text` | hint `corr = a.corrwith(b, axis=1)`. | correct | [GRADER]; rank autocorrelation of overlapping windows (derivation: 4 of 5 days shared at lag 1) |
| l6-reversal-signal.json | `screens[6].feedback.correct` | feedback Correct. Reversal's lag-1 value is far below momentum's, and at lag 5 it is near zero. | correct | [GRADER]; rank autocorrelation of overlapping windows (derivation: 4 of 5 days shared at lag 1) |
| l6-reversal-signal.json | `screens[6].feedback.generic` | feedback Some tests failed. Correlate the two rank frames row by row with `corrwith(..., axis=1)`. | correct | [GRADER]; rank autocorrelation of overlapping windows (derivation: 4 of 5 days shared at lag 1) |
| l6-reversal-signal.json | `screens[6].explain.text` | explain Correlating ranks of the same shares on both days gives a rank correlation for each date. Momentum's 231-day window barely moves in a day, so its v... | correct | [GRADER]; rank autocorrelation of overlapping windows (derivation: 4 of 5 days shared at lag 1) |
| l6-reversal-signal.json | `screens[7].prose` | A share splits two-for-one. A colleague builds reversal from raw closes, not from total returns. The raw close falls from £120.00 to £60.40 on the ... | correct | [RET] (ln(60.40/120) = -0.69) |
| l6-reversal-signal.json | `screens[7].question` | What does the colleague's signal do for the five days from the split? | correct | [RET] (ln(60.40/120) = -0.69) |
| l6-reversal-signal.json | `screens[7].widget.options[0].text` | key option It scores the share as a huge loser, about 0.69, so the book buys it for a rebound that never comes | correct | [RET] (ln(60.40/120) = -0.69) |
| l6-reversal-signal.json | `screens[7].widget.options[1].text` | wrong option Nothing wrong: the share really fell 50% | correct | [RET] (ln(60.40/120) = -0.69) |
| l6-reversal-signal.json | `screens[7].widget.options[1].why` | why You read the raw fall as a loss. A holder now has twice the shares at half the price: no loss at all. | correct | [RET] (ln(60.40/120) = -0.69) |
| l6-reversal-signal.json | `screens[7].widget.options[2].text` | wrong option Ranking caps the damage, so it does not matter | correct | [RET] (ln(60.40/120) = -0.69) |
| l6-reversal-signal.json | `screens[7].widget.options[2].why` | why A rank caps the size, but the share still ranks first. The book still buys it on a fake signal. | correct | [RET] (ln(60.40/120) = -0.69) |
| l6-reversal-signal.json | `screens[7].widget.options[3].text` | wrong option It affects the split day only | correct | [RET] (ln(60.40/120) = -0.69) |
| l6-reversal-signal.json | `screens[7].widget.options[3].why` | why The five-day window holds the fake −50% for five days, so the error lasts a week. | correct | [RET] (ln(60.40/120) = -0.69) |
| l6-reversal-signal.json | `screens[7].hints[0].text` | hint Did the holder lose money on the split? | correct | [RET] (ln(60.40/120) = -0.69) |
| l6-reversal-signal.json | `screens[7].hints[1].text` | hint Compute $-\ln(60.40/120.00)$. | correct | [RET] (ln(60.40/120) = -0.69) |
| l6-reversal-signal.json | `screens[7].hints[2].text` | hint The window carries $0.69$ for five days, against a typical score of a few hundredths. | correct | [RET] (ln(60.40/120) = -0.69) |
| l6-reversal-signal.json | `screens[7].feedback.correct` | feedback Correct. For five days the share tops the reversal ranking on a fake move. | correct | [RET] (ln(60.40/120) = -0.69) |
| l6-reversal-signal.json | `screens[7].feedback.generic` | feedback Not quite. Ask whether the raw fall was a real loss. | correct | [RET] (ln(60.40/120) = -0.69) |
| l6-reversal-signal.json | `screens[7].feedback.byKey.real` | feedback You took the raw close as the value of a holding. Level 1's `total_return` multiplies by the split ratio, so the return is +0.67%. | correct | [RET] (ln(60.40/120) = -0.69) |
| l6-reversal-signal.json | `screens[7].feedback.byKey.rank` | feedback You trusted ranking to fix bad data. It limits the size, not the sign: the share still ranks top. | correct | [RET] (ln(60.40/120) = -0.69) |
| l6-reversal-signal.json | `screens[7].explain.text` | explain From raw closes the split day's log return is $\ln(60.40/120.00) = -0.69$, so the signal reads about $0.69$ for five days. Using total returns, the... | correct | [RET] (ln(60.40/120) = -0.69) |
| l6-reversal-signal.json | `screens[8].prose` | On each date, for each listed share: $$v_{i,t} = -\sum_{s=t-4}^{t} \ln(1 + r_{i,s}), \quad \text{NaN unless all five returns exist}.$$ A transient ... | correct | [REV] (concepts A) |
| l6-reversal-signal.json | `screens[8].question` | Another market's overshoot decays by a factor of 0.9 a day. What is its half-life in days? | correct | [REV] (concepts A) |
| l6-reversal-signal.json | `screens[8].widget.answer` | key 6.58 | correct | [REV] (concepts A) |
| l6-reversal-signal.json | `screens[8].widget.accept` | accept 6.58 days, from $\ln 0.5 / \ln 0.9$ | correct | [REV] (concepts A) |
| l6-reversal-signal.json | `screens[8].widget.wrong[0]` | slip inv = 0.152 | correct | [REV] (concepts A) |
| l6-reversal-signal.json | `screens[8].widget.wrong[1]` | slip lin = 5 | correct | [REV] (concepts A) |
| l6-reversal-signal.json | `screens[8].feedback.correct` | feedback Correct. $\ln 0.5 / \ln 0.9 = 6.58$ days. | correct | [REV] (concepts A) |
| l6-reversal-signal.json | `screens[8].feedback.generic` | feedback Not quite. Solve $0.9^h = 0.5$ for $h$. | correct | [REV] (concepts A) |
| l6-reversal-signal.json | `screens[8].feedback.byKey.inv` | feedback You divided the other way round. $h = \ln 0.5 / \ln 0.9$. | correct | [REV] (concepts A) |
| l6-reversal-signal.json | `screens[8].feedback.byKey.lin` | feedback You took off 10% of the start each day. The decay is 10% of what is left. | correct | [REV] (concepts A) |
| l6-reversal-signal.json | `screens[8].explain.text` | explain $0.9^h = 0.5$ gives $h = \ln 0.5 / \ln 0.9 = 6.58$ days. A slower fade suits a longer reversal window, about two weeks here. | correct | [REV] (concepts A) |
| l6-reversal-signal.json | `screens[9].prose` | Reversal's ranking is almost new each week: its lag-5 autocorrelation is −0.03 on our panel. A weekly long-short reversal book replaces most of its... | correct | turnover follows the rank autocorrelation; Grinold and Kahn ch. 16 on transactions costs |
| l6-reversal-signal.json | `screens[9].question` | What does a long-only fund manager do with the reversal signal? | correct | turnover follows the rank autocorrelation; Grinold and Kahn ch. 16 on transactions costs |
| l6-reversal-signal.json | `screens[9].widget.options[0].text` | key option Uses it to time trades it already plans: buy a chosen share after a weak week, sell after a strong one | correct | turnover follows the rank autocorrelation; Grinold and Kahn ch. 16 on transactions costs |
| l6-reversal-signal.json | `screens[9].widget.options[1].text` | wrong option Runs it as a stand-alone weekly long-short book | correct | turnover follows the rank autocorrelation; Grinold and Kahn ch. 16 on transactions costs |
| l6-reversal-signal.json | `screens[9].widget.options[1].why` | why You ignored costs. A book that turns over every week pays the spread on most of its positions, every week. | correct | turnover follows the rank autocorrelation; Grinold and Kahn ch. 16 on transactions costs |
| l6-reversal-signal.json | `screens[9].widget.options[2].text` | wrong option Sells this week's winners short | correct | turnover follows the rank autocorrelation; Grinold and Kahn ch. 16 on transactions costs |
| l6-reversal-signal.json | `screens[9].widget.options[2].why` | why A long-only fund cannot short. It can only choose when to buy and sell. | correct | turnover follows the rank autocorrelation; Grinold and Kahn ch. 16 on transactions costs |
| l6-reversal-signal.json | `screens[9].widget.options[3].text` | wrong option Ignores it, since an IC of 0.02 is too small to matter | correct | turnover follows the rank autocorrelation; Grinold and Kahn ch. 16 on transactions costs |
| l6-reversal-signal.json | `screens[9].widget.options[3].why` | why The edge is small per trade but free when the trade was going to happen anyway. | correct | turnover follows the rank autocorrelation; Grinold and Kahn ch. 16 on transactions costs |
| l6-reversal-signal.json | `screens[9].hints[0].text` | hint Which costs does a trade the manager makes anyway already carry? | correct | turnover follows the rank autocorrelation; Grinold and Kahn ch. 16 on transactions costs |
| l6-reversal-signal.json | `screens[9].hints[1].text` | hint The timing of a planned trade costs nothing extra. | correct | turnover follows the rank autocorrelation; Grinold and Kahn ch. 16 on transactions costs |
| l6-reversal-signal.json | `screens[9].hints[2].text` | hint Use reversal to choose when to trade, not what to hold. | correct | turnover follows the rank autocorrelation; Grinold and Kahn ch. 16 on transactions costs |
| l6-reversal-signal.json | `screens[9].feedback.correct` | feedback Correct. Timing a planned trade collects the edge without extra turnover. | correct | turnover follows the rank autocorrelation; Grinold and Kahn ch. 16 on transactions costs |
| l6-reversal-signal.json | `screens[9].feedback.generic` | feedback Not quite. Think about turnover and costs. | correct | turnover follows the rank autocorrelation; Grinold and Kahn ch. 16 on transactions costs |
| l6-reversal-signal.json | `screens[9].explain.text` | explain Reversal earns a small edge per trade and needs a trade every few days, so desks with low costs and fast execution run it on its own. Everyone else... | correct | turnover follows the rank autocorrelation; Grinold and Kahn ch. 16 on transactions costs |
| l6-reversal-signal.json | `quiz[0].prose` | A colleague writes `-np.log1p(ret).rolling(5).sum().shift(-1)` for the reversal signal. | correct | [REV]; [PANDAS] (concepts A) |
| l6-reversal-signal.json | `quiz[0].question` | Which days does row $t$ cover? | correct | [REV]; [PANDAS] (concepts A) |
| l6-reversal-signal.json | `quiz[0].widget.options[0].text` | key option $t-3$ to $t+1$: it includes tomorrow's return, the one it predicts | correct | [REV]; [PANDAS] (concepts A) |
| l6-reversal-signal.json | `quiz[0].widget.options[1].text` | wrong option $t-5$ to $t-1$: a day of delay | correct | [REV]; [PANDAS] (concepts A) |
| l6-reversal-signal.json | `quiz[0].widget.options[1].why` | why That is `shift(1)`. A negative shift pulls later rows up. | correct | [REV]; [PANDAS] (concepts A) |
| l6-reversal-signal.json | `quiz[0].widget.options[2].text` | wrong option $t-4$ to $t$, as intended | correct | [REV]; [PANDAS] (concepts A) |
| l6-reversal-signal.json | `quiz[0].widget.options[2].why` | why The `shift(-1)` moves every value one row earlier, so row $t$ ends at $t+1$. | correct | [REV]; [PANDAS] (concepts A) |
| l6-reversal-signal.json | `quiz[0].feedback.correct` | feedback Correct. The window now ends tomorrow. | correct | [REV]; [PANDAS] (concepts A) |
| l6-reversal-signal.json | `quiz[0].feedback.generic` | feedback Not quite. A negative shift moves values from later rows onto row $t$. | correct | [REV]; [PANDAS] (concepts A) |
| l6-reversal-signal.json | `quiz[0].explain.text` | explain `shift(-1)` puts row $t+1$'s value on row $t$, so the window is $t-3$ to $t+1$. Tomorrow's return is also the first day of the forward return. Our ... | correct | [REV]; [PANDAS] (concepts A) |
| l6-reversal-signal.json | `quiz[1].prose` | A share listed three trading days ago, so it has three daily returns. | correct | [REV]; [PANDAS] (concepts A) |
| l6-reversal-signal.json | `quiz[1].question` | What is its `reversal_5d` value today? | correct | [REV]; [PANDAS] (concepts A) |
| l6-reversal-signal.json | `quiz[1].widget.options[0].text` | key option NaN, since the rule needs all five returns | correct | [REV]; [PANDAS] (concepts A) |
| l6-reversal-signal.json | `quiz[1].widget.options[1].text` | wrong option Minus the sum of its three returns | correct | [REV]; [PANDAS] (concepts A) |
| l6-reversal-signal.json | `quiz[1].widget.options[1].why` | why You used a shorter window. Every share is scored on five days, or not at all. | correct | [REV]; [PANDAS] (concepts A) |
| l6-reversal-signal.json | `quiz[1].widget.options[2].text` | wrong option 0 | correct | [REV]; [PANDAS] (concepts A) |
| l6-reversal-signal.json | `quiz[1].widget.options[2].why` | why Zero would rank it in the middle. NaN keeps it out until it has five returns. | correct | [REV]; [PANDAS] (concepts A) |
| l6-reversal-signal.json | `quiz[1].feedback.correct` | feedback Correct. It gets a value on its fifth trading day with returns. | correct | [REV]; [PANDAS] (concepts A) |
| l6-reversal-signal.json | `quiz[1].feedback.generic` | feedback Not quite. Check the NaN rule. | correct | [REV]; [PANDAS] (concepts A) |
| l6-reversal-signal.json | `quiz[1].explain.text` | explain `rolling(5, min_periods=5)` gives NaN until five returns exist. Its first value comes two days from now. | correct | [REV]; [PANDAS] (concepts A) |
| l6-reversal-signal.json | `quiz[2].prose` | A signal's rank autocorrelation at lag 1 is 0.99 and another's is 0.77. | correct | [REV]; [PANDAS] (concepts A) |
| l6-reversal-signal.json | `quiz[2].question` | Which statement is right? | correct | [REV]; [PANDAS] (concepts A) |
| l6-reversal-signal.json | `quiz[2].widget.options[0].text` | key option The second needs more trading to follow, so it costs more to run | correct | [REV]; [PANDAS] (concepts A) |
| l6-reversal-signal.json | `quiz[2].widget.options[1].text` | wrong option The second is the better signal | correct | [REV]; [PANDAS] (concepts A) |
| l6-reversal-signal.json | `quiz[2].widget.options[1].why` | why Autocorrelation says how fast the ranking changes, not how well it predicts. | correct | [REV]; [PANDAS] (concepts A) |
| l6-reversal-signal.json | `quiz[2].widget.options[2].text` | wrong option They cost the same, since both rebalance daily | correct | [REV]; [PANDAS] (concepts A) |
| l6-reversal-signal.json | `quiz[2].widget.options[2].why` | why Rebalancing daily costs little when the ranking barely moves. | correct | [REV]; [PANDAS] (concepts A) |
| l6-reversal-signal.json | `quiz[2].feedback.correct` | feedback Correct. A faster-changing ranking means more trades. | correct | [REV]; [PANDAS] (concepts A) |
| l6-reversal-signal.json | `quiz[2].feedback.generic` | feedback Not quite. Ask what a changing ranking forces the book to do. | correct | [REV]; [PANDAS] (concepts A) |
| l6-reversal-signal.json | `quiz[2].explain.text` | explain When the ranking reshuffles, positions must follow it. Momentum at 0.99 changes slowly; reversal at 0.77 a day reshuffles within a week. Level 4 me... | correct | [REV]; [PANDAS] (concepts A) |
| l6-reversal-signal.json | `quiz[3].prose` | In our panel the transient part keeps 80% of yesterday's overshoot each day. | correct | [REV]; [PANDAS] (concepts A) |
| l6-reversal-signal.json | `quiz[3].question` | What share of an overshoot is left after five trading days? | correct | [REV]; [PANDAS] (concepts A) |
| l6-reversal-signal.json | `quiz[3].widget.answer` | key 0.3277 | correct | [REV]; [PANDAS] (concepts A) |
| l6-reversal-signal.json | `quiz[3].widget.accept` | accept 32.8%, from $0.8^5$ | correct | [REV]; [PANDAS] (concepts A) |
| l6-reversal-signal.json | `quiz[3].widget.wrong[0]` | slip lin = 0.0 | correct | [REV]; [PANDAS] (concepts A) |
| l6-reversal-signal.json | `quiz[3].widget.wrong[1]` | slip one = 0.8 | correct | [REV]; [PANDAS] (concepts A) |
| l6-reversal-signal.json | `quiz[3].feedback.correct` | feedback Correct. $0.8^5 = 0.328$. | correct | [REV]; [PANDAS] (concepts A) |
| l6-reversal-signal.json | `quiz[3].feedback.generic` | feedback Not quite. Multiply by 0.8 once per day. | correct | [REV]; [PANDAS] (concepts A) |
| l6-reversal-signal.json | `quiz[3].feedback.byKey.lin` | feedback You took off 20 points a day. Each day removes 20% of what is left. | correct | [REV]; [PANDAS] (concepts A) |
| l6-reversal-signal.json | `quiz[3].feedback.byKey.one` | feedback That is after one day. Apply the factor five times. | correct | [REV]; [PANDAS] (concepts A) |
| l6-reversal-signal.json | `quiz[3].explain.text` | explain $0.8^5 = 0.328$, so about a third of the overshoot remains after a week. About half went in the first three days: $0.8^3 = 0.51$ is left. | correct | [REV]; [PANDAS] (concepts A) |
| l6-reversal-signal.json | `summary.ideas[0]` | summary Short-term reversal buys last week's losers: a hurried sale overshoots, and part of the overshoot comes back. | correct | [REV] |
| l6-reversal-signal.json | `summary.ideas[1]` | summary Our panel's overshoot halves in about 3.1 days; the 5-day signal's weekly IC is 0.0243 with t 4.52 over 250 weeks. | correct | [REV] |
| l6-reversal-signal.json | `summary.ideas[2]` | summary Its ranking changes fast (lag-1 autocorrelation 0.77, lag-5 about 0), so it trades a lot: a cost problem for level 4. | correct | [REV] |
| l6-reversal-signal.json | `summary.formula.tex` | summary v_{i,t} = -\sum_{s=t-4}^{t} \ln(1 + r_{i,s}) | correct | [REV] |
| l6-reversal-signal.json | `summary.formula.note` | summary NaN unless all five returns exist; half-life $\ln 0.5 / \ln \phi$. | correct | [REV] |
| l6-reversal-signal.json | `summary.trap` | summary Raw closes turn a two-for-one split into a fake −50% day, which reversal then buys for a week. | correct | [REV] |
| l7-ranks-and-z.json | `objectives[0]` | objective Normalise a signal across stocks on each date. | correct | [NORM] |
| l7-ranks-and-z.json | `objectives[1]` | objective Choose between rank scores and clipped z-scores. | correct | [NORM] |
| l7-ranks-and-z.json | `screens[0].prose` | Eight shares' momentum on one date. Hale received a takeover bid and is up 180%. A book weights each share by its momentum minus the average of the... | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `screens[0].question` | Tap every share the book holds long. | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `screens[0].widget.answer` | key ["r3"] | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `screens[0].widget.wrong[0]` | slip positive = ["r0", "r1", "r2", "r3", "r4"] | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `screens[0].widget.wrong[1]` | slip top = ["r0", "r1", "r2", "r3"] | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `screens[0].hints[0].text` | hint Work out the average of the eight first. | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `screens[0].hints[1].text` | hint The eight add to 188%, so the average is 23.5%. | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `screens[0].hints[2].text` | hint Only one share is above 23.5%. | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `screens[0].feedback.correct` | feedback Correct. Hale alone is long; the other seven are short. | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `screens[0].feedback.generic` | feedback Not quite. Long means above the average of 23.5%. | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `screens[0].feedback.byKey.positive` | feedback You picked every positive momentum. The book is long only what beats the average, 23.5%. | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `screens[0].feedback.byKey.top` | feedback You took the top half. With raw weights the dividing line is the average, 23.5%, not the median. | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `screens[0].feedback.byKey.r0` | feedback Avon's 12% is below the average of 23.5%, so it is short. | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `screens[0].explain.text` | explain The average is $188/8 = 23.5\%$, and only Hale beats it. So all the long money sits in one takeover target, and Avon, a genuine winner, is short. O... | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `screens[1].prose` | The dots are the eight shares' momentum in %. Drag Hale. The caption shows two scores computed across the eight shares on this date: a **rank score... | correct | [NORM] (z = 2.46 and 1.67 recomputed) |
| l7-ranks-and-z.json | `screens[1].question` | Drag Hale from 180% down to 20%. What happens to its two scores? | correct | [NORM] (z = 2.46 and 1.67 recomputed) |
| l7-ranks-and-z.json | `screens[1].canvas.caption` | Hale at {{fixed(H.x, 0)}}%: rank score {{fixed(((H.x > 12) + (H.x > 8) + (H.x > 5) + (H.x > 2) + (H.x > -3) + (H.x > -6) + (H.x > -10)) / 7 - 0.5, ... | correct | [NORM] (z = 2.46 and 1.67 recomputed) |
| l7-ranks-and-z.json | `screens[1].widget.options[0].text` | key option The rank score stays at 0.5; the z-score falls from 2.46 to 1.67 | correct | [NORM] (z = 2.46 and 1.67 recomputed) |
| l7-ranks-and-z.json | `screens[1].widget.options[1].text` | wrong option Both fall in step | correct | [NORM] (z = 2.46 and 1.67 recomputed) |
| l7-ranks-and-z.json | `screens[1].widget.options[1].why` | why Drag again and watch the rank score: it moves only when Hale passes another share. | correct | [NORM] (z = 2.46 and 1.67 recomputed) |
| l7-ranks-and-z.json | `screens[1].widget.options[2].text` | wrong option The z-score stays put; the rank score falls | correct | [NORM] (z = 2.46 and 1.67 recomputed) |
| l7-ranks-and-z.json | `screens[1].widget.options[2].why` | why It is the other way round. The rank only knows the order, which does not change above 12%. | correct | [NORM] (z = 2.46 and 1.67 recomputed) |
| l7-ranks-and-z.json | `screens[1].hints[0].text` | hint Read the caption at 180% and at 20%. | correct | [NORM] (z = 2.46 and 1.67 recomputed) |
| l7-ranks-and-z.json | `screens[1].hints[1].text` | hint Is Hale still the top share at 20%? | correct | [NORM] (z = 2.46 and 1.67 recomputed) |
| l7-ranks-and-z.json | `screens[1].hints[2].text` | hint Above 12% Hale stays first, so its rank score stays 0.5; the z-score depends on the distance. | correct | [NORM] (z = 2.46 and 1.67 recomputed) |
| l7-ranks-and-z.json | `screens[1].feedback.correct` | feedback Correct. The rank knows only the order; the z-score knows the distance. | correct | [NORM] (z = 2.46 and 1.67 recomputed) |
| l7-ranks-and-z.json | `screens[1].feedback.generic` | feedback Not quite. Drag Hale and read both numbers in the caption. | correct | [NORM] (z = 2.46 and 1.67 recomputed) |
| l7-ranks-and-z.json | `screens[1].explain.text` | explain Hale stays first anywhere above Avon's 12%, so its rank score never moves. The z-score measures distance from the average in standard deviations, s... | correct | [NORM] (z = 2.46 and 1.67 recomputed) |
| l7-ranks-and-z.json | `screens[2].prose` | Our **rank score** on each date: rank the $n$ shares present from 1 (lowest) to $n$, then $$\text{score} = \frac{\text{rank} - 1}{n - 1} - 0.5.$$ I... | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `screens[2].question` | Fill in four of the rank scores, to three places. | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `screens[2].widget.rows[0][1].answer` | key cell Glen: -0.5 | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `screens[2].widget.rows[1][1].answer` | key cell Dee: -0.071 | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `screens[2].widget.rows[2][1].answer` | key cell Avon: 0.357 | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `screens[2].widget.rows[3][1].answer` | key cell Hale: 0.5 | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `screens[2].hints[0].text` | hint Order the eight from lowest: Glen is rank 1. | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `screens[2].hints[1].text` | hint Dee is rank 4 and Avon rank 7, so the step is $1/7$. | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `screens[2].hints[2].text` | hint Dee: $3/7 - 0.5 = -0.071$. Avon: $6/7 - 0.5 = 0.357$. | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `screens[2].feedback.correct` | feedback Correct. The eight scores step by $1/7$ from −0.5 to 0.5. | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `screens[2].feedback.generic` | feedback Not quite. Rank from lowest, subtract 1, divide by 7, subtract 0.5. | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `screens[2].explain.text` | explain Sorted: Glen, Forth, Esk, Dee, Clyde, Brent, Avon, Hale, ranks 1 to 8. The scores are $(r - 1)/7 - 0.5$: −0.5, −0.357, −0.214, −0.071, 0.071, 0.214... | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `screens[3].prose` | Another date. Kerr is not listed yet, so its momentum is NaN. Jura and Lune tie: tied shares share the average of the ranks they cover. $n$ counts ... | correct | [NORM] (average ranks for ties) |
| l7-ranks-and-z.json | `screens[3].question` | Fill in every rank score. Type NaN where there is none. | correct | [NORM] (average ranks for ties) |
| l7-ranks-and-z.json | `screens[3].widget.rows[0][1].answer` | key cell Ives: 0.5 | correct | [NORM] (average ranks for ties) |
| l7-ranks-and-z.json | `screens[3].widget.rows[1][1].answer` | key cell Jura: -0.125 | correct | [NORM] (average ranks for ties) |
| l7-ranks-and-z.json | `screens[3].widget.rows[2][1].answer` | key cell Kerr: NaN | correct | [NORM] (average ranks for ties) |
| l7-ranks-and-z.json | `screens[3].widget.rows[3][1].answer` | key cell Lune: -0.125 | correct | [NORM] (average ranks for ties) |
| l7-ranks-and-z.json | `screens[3].widget.rows[4][1].answer` | key cell Mull: -0.5 | correct | [NORM] (average ranks for ties) |
| l7-ranks-and-z.json | `screens[3].widget.rows[5][1].answer` | key cell Nith: 0.25 | correct | [NORM] (average ranks for ties) |
| l7-ranks-and-z.json | `screens[3].hints[0].text` | hint Five shares are present, so $n = 5$ and the step is $1/4$. | correct | [NORM] (average ranks for ties) |
| l7-ranks-and-z.json | `screens[3].hints[1].text` | hint Jura and Lune cover ranks 2 and 3, so each gets 2.5. | correct | [NORM] (average ranks for ties) |
| l7-ranks-and-z.json | `screens[3].hints[2].text` | hint Jura and Lune: $1.5/4 - 0.5 = -0.125$. Nith is rank 4: $0.25$. | correct | [NORM] (average ranks for ties) |
| l7-ranks-and-z.json | `screens[3].feedback.correct` | feedback Correct. The tie shares rank 2.5, and Kerr stays NaN. | correct | [NORM] (average ranks for ties) |
| l7-ranks-and-z.json | `screens[3].feedback.generic` | feedback Not quite. Use $n = 5$, average the tied ranks, and leave Kerr out. | correct | [NORM] (average ranks for ties) |
| l7-ranks-and-z.json | `screens[3].explain.text` | explain Without Kerr, $n = 5$: Mull 1, Jura and Lune 2.5 each, Nith 4, Ives 5. The scores are $(r - 1)/4 - 0.5$. Averaging ties keeps the date's scores sum... | correct | [NORM] (average ranks for ties) |
| l7-ranks-and-z.json | `screens[4].prose` | The same rule on a date-by-share frame, one row per date. `rank(axis=1)` ranks across the columns of each row and averages ties. A date with one sh... | correct | [GRADER] |
| l7-ranks-and-z.json | `screens[4].question` | Complete `cs_rank(signal)`. | correct | [GRADER] |
| l7-ranks-and-z.json | `screens[4].widget.solution` | code model solution: import pandas as pd ... | correct | [GRADER] |
| l7-ranks-and-z.json | `screens[4].widget.how` | how Check runs 6 hidden tests: the lesson's dates, a one-share date, a date of equal values, an empty date, and checks on momentum from `make_panel(30,... | correct | [GRADER] |
| l7-ranks-and-z.json | `screens[4].widget.tests` | code 6 hidden tests; the solution passes and the starter fails | correct | [GRADER] |
| l7-ranks-and-z.json | `screens[4].hints[0].text` | hint `r` and `n` are already per row; divide each row by its own $n - 1$. | correct | [GRADER] |
| l7-ranks-and-z.json | `screens[4].hints[1].text` | hint `r.sub(1).div(n - 1, axis=0)` divides row by row. | correct | [GRADER] |
| l7-ranks-and-z.json | `screens[4].hints[2].text` | hint `score = r.sub(1).div(n - 1, axis=0) - 0.5`. | correct | [GRADER] |
| l7-ranks-and-z.json | `screens[4].feedback.correct` | feedback Correct. Every date runs from −0.5 to 0.5 and sums to 0. | correct | [GRADER] |
| l7-ranks-and-z.json | `screens[4].feedback.generic` | feedback Some tests failed. Divide each row by its own $n - 1$, with `axis=0`. | correct | [GRADER] |
| l7-ranks-and-z.json | `screens[4].explain.text` | explain `div(n - 1, axis=0)` lines the Series `n` up with the rows, so each date uses its own count. A date of equal values ties every share at the middle ... | correct | [GRADER] |
| l7-ranks-and-z.json | `screens[5].prose` | The z-score subtracts the date's mean across shares and divides by its sample sd (`ddof=1`). A date with one share, or with every value equal, has ... | correct | [GRADER]; largest z with n values is (n-1)/sqrt(n) (derivation) |
| l7-ranks-and-z.json | `screens[5].question` | Complete `cs_zscore(signal, clip=3.0)`. | correct | [GRADER]; largest z with n values is (n-1)/sqrt(n) (derivation) |
| l7-ranks-and-z.json | `screens[5].widget.solution` | code model solution: import pandas as pd ... | correct | [GRADER]; largest z with n values is (n-1)/sqrt(n) (derivation) |
| l7-ranks-and-z.json | `screens[5].widget.how` | how Check runs 6 hidden tests: hand rows, a row that needs clipping, a wider clip, rows with one share or equal values, the takeover date, and mean 0 a... | correct | [GRADER]; largest z with n values is (n-1)/sqrt(n) (derivation) |
| l7-ranks-and-z.json | `screens[5].widget.tests` | code 6 hidden tests; the solution passes and the starter fails | correct | [GRADER]; largest z with n values is (n-1)/sqrt(n) (derivation) |
| l7-ranks-and-z.json | `screens[5].hints[0].text` | hint Subtract the row mean, then divide by the row sd. | correct | [GRADER]; largest z with n values is (n-1)/sqrt(n) (derivation) |
| l7-ranks-and-z.json | `screens[5].hints[1].text` | hint Both `mean` and `sd` are Series indexed by date: use `axis=0`. | correct | [GRADER]; largest z with n values is (n-1)/sqrt(n) (derivation) |
| l7-ranks-and-z.json | `screens[5].hints[2].text` | hint `z = signal.sub(mean, axis=0).div(sd, axis=0)`. | correct | [GRADER]; largest z with n values is (n-1)/sqrt(n) (derivation) |
| l7-ranks-and-z.json | `screens[5].feedback.correct` | feedback Correct. Before clipping every date has mean 0 and sd 1. | correct | [GRADER]; largest z with n values is (n-1)/sqrt(n) (derivation) |
| l7-ranks-and-z.json | `screens[5].feedback.generic` | feedback Some tests failed. Subtract and divide row by row with `axis=0`. | correct | [GRADER]; largest z with n values is (n-1)/sqrt(n) (derivation) |
| l7-ranks-and-z.json | `screens[5].explain.text` | explain With eleven 0s and one 1, the 1 sits 3.175 sds above the mean and is clipped to 3. With eight shares no z can pass $7/\sqrt 8 = 2.47$, so Hale's 2.... | correct | [GRADER]; largest z with n values is (n-1)/sqrt(n) (derivation) |
| l7-ranks-and-z.json | `screens[6].prose` | A colleague normalises the momentum frame in one line and reports a lovely flat chart of scores between −3 and 3. | correct | [PANDAS] (DataFrame.mean runs down columns); look-ahead and the wrong comparison |
| l7-ranks-and-z.json | `screens[6].question` | What is wrong with `(mom - mom.mean()) / mom.std()`? | correct | [PANDAS] (DataFrame.mean runs down columns); look-ahead and the wrong comparison |
| l7-ranks-and-z.json | `screens[6].widget.options[0].text` | key option `mean()` runs down each column, so each share is compared with its own whole history, future dates included | correct | [PANDAS] (DataFrame.mean runs down columns); look-ahead and the wrong comparison |
| l7-ranks-and-z.json | `screens[6].widget.options[1].text` | wrong option Nothing: pandas works across the shares by default | correct | [PANDAS] (DataFrame.mean runs down columns); look-ahead and the wrong comparison |
| l7-ranks-and-z.json | `screens[6].widget.options[1].why` | why On a DataFrame `mean()` averages each column, one share over all dates. Across shares needs `axis=1`. | correct | [PANDAS] (DataFrame.mean runs down columns); look-ahead and the wrong comparison |
| l7-ranks-and-z.json | `screens[6].widget.options[2].text` | wrong option Only the look-ahead; a trailing mean would make it right | correct | [PANDAS] (DataFrame.mean runs down columns); look-ahead and the wrong comparison |
| l7-ranks-and-z.json | `screens[6].widget.options[2].why` | why A trailing mean fixes the look-ahead, but it still asks whether the share is high for itself, not against other shares today. | correct | [PANDAS] (DataFrame.mean runs down columns); look-ahead and the wrong comparison |
| l7-ranks-and-z.json | `screens[6].widget.options[3].text` | wrong option It should z-score the whole panel at once, every date and share together | correct | [PANDAS] (DataFrame.mean runs down columns); look-ahead and the wrong comparison |
| l7-ranks-and-z.json | `screens[6].widget.options[3].why` | why Pooling mixes dates: after a rally year nearly every share in that year scores high. | correct | [PANDAS] (DataFrame.mean runs down columns); look-ahead and the wrong comparison |
| l7-ranks-and-z.json | `screens[6].hints[0].text` | hint Which axis does `DataFrame.mean()` use by default? | correct | [PANDAS] (DataFrame.mean runs down columns); look-ahead and the wrong comparison |
| l7-ranks-and-z.json | `screens[6].hints[1].text` | hint The default is `axis=0`: down the rows, so one value per column, per share. | correct | [PANDAS] (DataFrame.mean runs down columns); look-ahead and the wrong comparison |
| l7-ranks-and-z.json | `screens[6].hints[2].text` | hint Each share's mean uses all its dates, 2023 included, and ignores what other shares did that day. | correct | [PANDAS] (DataFrame.mean runs down columns); look-ahead and the wrong comparison |
| l7-ranks-and-z.json | `screens[6].feedback.correct` | feedback Correct. Two errors: a look-ahead and the wrong comparison. | correct | [PANDAS] (DataFrame.mean runs down columns); look-ahead and the wrong comparison |
| l7-ranks-and-z.json | `screens[6].feedback.generic` | feedback Not quite. Check which axis the mean and sd run along. | correct | [PANDAS] (DataFrame.mean runs down columns); look-ahead and the wrong comparison |
| l7-ranks-and-z.json | `screens[6].feedback.byKey.fine` | feedback You assumed pandas works across columns. The default is down each column: a time-series normalisation. | correct | [PANDAS] (DataFrame.mean runs down columns); look-ahead and the wrong comparison |
| l7-ranks-and-z.json | `screens[6].feedback.byKey.trail` | feedback You fixed only the look-ahead. The comparison is still a share against itself, not against the other shares on the date. | correct | [PANDAS] (DataFrame.mean runs down columns); look-ahead and the wrong comparison |
| l7-ranks-and-z.json | `screens[6].explain.text` | explain `mom.mean()` gives one number per share, averaged over every date, future ones too. So the 2020 score knows the 2023 values, and it compares a shar... | correct | [PANDAS] (DataFrame.mean runs down columns); look-ahead and the wrong comparison |
| l7-ranks-and-z.json | `screens[7].prose` | Level 3 measures a signal by its rank IC: on each date, the correlation between the ranks of the signal and the ranks of the next month's returns. ... | correct | rank correlation is invariant to monotone transforms (derivation); [NUM] |
| l7-ranks-and-z.json | `screens[7].question` | What is the rank IC of `cs_rank(momentum)`? | correct | rank correlation is invariant to monotone transforms (derivation); [NUM] |
| l7-ranks-and-z.json | `screens[7].canvas.caption` | Predict, then see the explanation | correct | rank correlation is invariant to monotone transforms (derivation); [NUM] |
| l7-ranks-and-z.json | `screens[7].widget.options[0].text` | key option Exactly 0.0325: ranking keeps the order, and the rank IC only reads the order | correct | rank correlation is invariant to monotone transforms (derivation); [NUM] |
| l7-ranks-and-z.json | `screens[7].widget.options[1].text` | wrong option Higher, since the outliers are tamed | correct | rank correlation is invariant to monotone transforms (derivation); [NUM] |
| l7-ranks-and-z.json | `screens[7].widget.options[1].why` | why Ranks of ranks are the same ranks. The rank IC never saw the outliers' size. | correct | rank correlation is invariant to monotone transforms (derivation); [NUM] |
| l7-ranks-and-z.json | `screens[7].widget.options[2].text` | wrong option Lower, since ranking throws away the size of the gaps | correct | rank correlation is invariant to monotone transforms (derivation); [NUM] |
| l7-ranks-and-z.json | `screens[7].widget.options[2].why` | why The rank IC already ignored the gaps, so nothing it uses is lost. | correct | rank correlation is invariant to monotone transforms (derivation); [NUM] |
| l7-ranks-and-z.json | `screens[7].hints[0].text` | hint What does ranking the signal do to its order? | correct | rank correlation is invariant to monotone transforms (derivation); [NUM] |
| l7-ranks-and-z.json | `screens[7].hints[1].text` | hint Rank a list, then rank the ranks. | correct | rank correlation is invariant to monotone transforms (derivation); [NUM] |
| l7-ranks-and-z.json | `screens[7].hints[2].text` | hint The order is unchanged, so the rank IC is unchanged. | correct | rank correlation is invariant to monotone transforms (derivation); [NUM] |
| l7-ranks-and-z.json | `screens[7].feedback.correct` | feedback Correct. Any transform that keeps the order keeps the rank IC. | correct | rank correlation is invariant to monotone transforms (derivation); [NUM] |
| l7-ranks-and-z.json | `screens[7].feedback.generic` | feedback Not quite. The rank IC uses only the order of the signal. | correct | rank correlation is invariant to monotone transforms (derivation); [NUM] |
| l7-ranks-and-z.json | `screens[7].explain.text` | explain Ranking and z-scoring keep each date's order, so the rank IC stays 0.0325 for both. Clipping can tie shares at $\pm 3$, but here it touched 690 of ... | correct | rank correlation is invariant to monotone transforms (derivation); [NUM] |
| l7-ranks-and-z.json | `screens[7].explain.canvas.caption` | explain All three: 0.0325 | correct | rank correlation is invariant to monotone transforms (derivation); [NUM] |
| l7-ranks-and-z.json | `screens[8].prose` | On each date, across the $n$ shares present: $$\text{rank score} = \frac{\text{rank} - 1}{n - 1} - 0.5, \qquad z = \operatorname{clip}\left(\frac{x... | correct | [NORM] |
| l7-ranks-and-z.json | `screens[8].question` | A signal's large values are real information, such as a genuine earnings surprise. Which do we use? | correct | [NORM] |
| l7-ranks-and-z.json | `screens[8].widget.options[0].text` | key option A clipped z-score: it keeps the gap sizes and caps the extremes | correct | [NORM] |
| l7-ranks-and-z.json | `screens[8].widget.options[1].text` | wrong option A rank score, always | correct | [NORM] |
| l7-ranks-and-z.json | `screens[8].widget.options[1].why` | why Ranks throw away how far apart shares are. When the size carries information, that is a loss. | correct | [NORM] |
| l7-ranks-and-z.json | `screens[8].widget.options[2].text` | wrong option The raw signal | correct | [NORM] |
| l7-ranks-and-z.json | `screens[8].widget.options[2].why` | why Raw values change scale from date to date, and one extreme value can take the whole book. | correct | [NORM] |
| l7-ranks-and-z.json | `screens[8].feedback.correct` | feedback Correct. Keep the sizes, cap the tail. | correct | [NORM] |
| l7-ranks-and-z.json | `screens[8].feedback.generic` | feedback Not quite. Which one keeps information about gap sizes? | correct | [NORM] |
| l7-ranks-and-z.json | `screens[8].explain.text` | explain A rank treats a 5% surprise and a 50% surprise alike if they are neighbours. A clipped z-score keeps that difference but stops one share passing 3.... | correct | [NORM] |
| l7-ranks-and-z.json | `screens[9].prose` | Our momentum book ranks 200 shares and weights the long side in proportion to the positive rank scores. A takeover target tops the ranking at +180%. | correct | [NORM] (0.5 / (5000/199), concepts A) |
| l7-ranks-and-z.json | `screens[9].question` | What fraction of the long side does the takeover target hold in the 200-share book? | correct | [NORM] (0.5 / (5000/199), concepts A) |
| l7-ranks-and-z.json | `screens[9].widget.answer` | key 0.0199 | correct | [NORM] (0.5 / (5000/199), concepts A) |
| l7-ranks-and-z.json | `screens[9].widget.accept` | accept 1.99%, from $0.5 / (5000/199)$ | correct | [NORM] (0.5 / (5000/199), concepts A) |
| l7-ranks-and-z.json | `screens[9].widget.wrong[0]` | slip equal = 0.01 | correct | [NORM] (0.5 / (5000/199), concepts A) |
| l7-ranks-and-z.json | `screens[9].widget.wrong[1]` | slip half = 0.005 | correct | [NORM] (0.5 / (5000/199), concepts A) |
| l7-ranks-and-z.json | `screens[9].hints[0].text` | hint The top share scores 0.5. Add up all positive scores. | correct | [NORM] (0.5 / (5000/199), concepts A) |
| l7-ranks-and-z.json | `screens[9].hints[1].text` | hint Positive scores are $(j + 0.5)/199$ for $j = 0, \dots, 99$. | correct | [NORM] (0.5 / (5000/199), concepts A) |
| l7-ranks-and-z.json | `screens[9].hints[2].text` | hint They sum to $5000/199 = 25.13$, so the share is $0.5/25.13$. | correct | [NORM] (0.5 / (5000/199), concepts A) |
| l7-ranks-and-z.json | `screens[9].feedback.correct` | feedback Correct. About 1.99%, the same as any top-ranked share. | correct | [NORM] (0.5 / (5000/199), concepts A) |
| l7-ranks-and-z.json | `screens[9].feedback.generic` | feedback Not quite. Divide 0.5 by the sum of the positive scores. | correct | [NORM] (0.5 / (5000/199), concepts A) |
| l7-ranks-and-z.json | `screens[9].feedback.byKey.equal` | feedback You gave every long share the same weight. Rank weights give the top share about twice the average. | correct | [NORM] (0.5 / (5000/199), concepts A) |
| l7-ranks-and-z.json | `screens[9].feedback.byKey.half` | feedback You divided 0.5 by the 100 long shares. Divide by the sum of their scores, 25.13. | correct | [NORM] (0.5 / (5000/199), concepts A) |
| l7-ranks-and-z.json | `screens[9].explain.text` | explain The positive scores run from $0.5/199$ to $99.5/199$ and sum to $5000/199 = 25.13$. The top share holds $0.5/25.13 = 1.99\%$ of the long side, what... | correct | [NORM] (0.5 / (5000/199), concepts A) |
| l7-ranks-and-z.json | `quiz[0].prose` | On one date only one share has a momentum value. | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[0].question` | What do `cs_rank` and `cs_zscore` give it? | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[0].widget.options[0].text` | key option Rank score 0; z-score NaN | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[0].widget.options[1].text` | wrong option 0 for both | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[0].widget.options[1].why` | why The z-score divides by a sample sd, which needs two shares. Our rule makes it NaN. | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[0].widget.options[2].text` | wrong option NaN for both | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[0].widget.options[2].why` | why The rank score of a lone share is $0/0$, and our rule sets it to 0, the middle. | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[0].widget.options[3].text` | wrong option Rank score 0.5; z-score 0 | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[0].widget.options[3].why` | why 0.5 is fin-ml's centre on its 0-to-1 scale. Ours is centred on 0. | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[0].feedback.correct` | feedback Correct. A lone share sits in the middle of the ranking, and its z-score is undefined. | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[0].feedback.generic` | feedback Not quite. Try both formulas with $n = 1$. | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[0].explain.text` | explain With $n = 1$ the rank score is $0/0$, which we set to 0. The sample sd of one value is undefined, so the z-score is NaN. | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[1].prose` | Five shares present. Their momentum: 0.3, 0.1, 0.5, 0.1, 0.2. | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[1].question` | What is the rank score of a share with 0.1? | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[1].widget.answer` | key -0.375 | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[1].widget.accept` | accept −0.375 | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[1].widget.wrong[0]` | slip notie = -0.5 | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[1].widget.wrong[1]` | slip notie2 = -0.25 | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[1].widget.wrong[2]` | slip sign = 0.375 | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[1].feedback.correct` | feedback Correct. The tie shares ranks 1 and 2: rank 1.5, score $0.5/4 - 0.5$. | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[1].feedback.generic` | feedback Not quite. Average the tied ranks first. | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[1].feedback.byKey.notie` | feedback You gave both tied shares rank 1. They share ranks 1 and 2, so each gets 1.5. | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[1].feedback.byKey.notie2` | feedback You gave one of them rank 2. Ties take the average, 1.5. | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[1].feedback.byKey.sign` | feedback 0.1 is near the bottom of the ranking, so its score is below zero: 0.125 − 0.5. A positive 0.375 takes 0.5 − 0.125, the wrong way round. | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[1].explain.text` | explain The two 0.1s cover ranks 1 and 2, so each takes 1.5. The score is $(1.5 - 1)/4 - 0.5 = -0.375$. | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[2].prose` | A colleague ranks momentum with `mom.stack().rank(pct=True)`: every date and share in one ranking. | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[2].question` | What goes wrong? | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[2].widget.options[0].text` | key option Dates mix, so the book's balance swings with the market | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[2].widget.options[1].text` | wrong option Nothing, it is a bigger sample | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[2].widget.options[1].why` | why A bigger pool is the problem. Shares should compete only with others on the same date. | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[2].widget.options[2].text` | wrong option It is only slower | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[2].widget.options[2].why` | why The speed is fine. The comparison is wrong. | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[2].feedback.correct` | feedback Correct. A cross-sectional rank stays within each date. | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[2].feedback.generic` | feedback Not quite. Ask which shares each value competes with. | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[2].explain.text` | explain Pooling compares a share in 2021 with shares in 2023. In a strong year most scores are high, so the long side swells. `rank(axis=1)` keeps the comp... | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[3].prose` | Eight shares on a date. Seven have momentum 0 and one has 1. | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[3].question` | What is the outlier's z-score before clipping? | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[3].widget.answer` | key 2.4749 | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[3].widget.accept` | accept 2.475, from $7/\sqrt 8$ | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[3].widget.wrong[0]` | slip pop = 2.6458 | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[3].feedback.correct` | feedback Correct. $7/\sqrt 8 = 2.47$: below the clip. | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[3].feedback.generic` | feedback Not quite. The mean is $1/8$ and the sample sd uses $n - 1 = 7$. | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[3].feedback.byKey.pop` | feedback You used the population sd, dividing by 8. Our z-score uses `ddof=1`. | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `quiz[3].explain.text` | explain The mean is $0.125$. The sample sd is $\sqrt{(7 \times 0.125^2 + 0.875^2)/7} = 0.3536$. So $z = 0.875/0.3536 = 2.47$; with eight shares no clip at ... | correct | [NORM] (concepts A) |
| l7-ranks-and-z.json | `summary.ideas[0]` | summary Raw signals change scale by date and let one outlier, such as a takeover, take the whole book. | correct | [NORM] |
| l7-ranks-and-z.json | `summary.ideas[1]` | summary The rank score $(r - 1)/(n - 1) - 0.5$ runs from −0.5 to 0.5 on every date; the z-score keeps gap sizes and is clipped at ±3. | correct | [NORM] |
| l7-ranks-and-z.json | `summary.ideas[2]` | summary Both keep each date's order, so the rank IC is unchanged; they change the weights, not the measurement. | correct | [NORM] |
| l7-ranks-and-z.json | `summary.formula.tex` | summary \text{score}_{i,t} = \dfrac{\operatorname{rank}_t(x_{i,t}) - 1}{n_t - 1} - 0.5 | correct | [NORM] |
| l7-ranks-and-z.json | `summary.formula.note` | summary Ties averaged, NaN excluded, a lone share scores 0; z-scores use `ddof=1` and NaN when undefined. | correct | [NORM] |
| l7-ranks-and-z.json | `summary.trap` | summary `(mom - mom.mean()) / mom.std()` normalises each share over its own whole history: a look-ahead and the wrong comparison. | correct | [NORM] |
| l8-neutralising.json | `objectives[0]` | objective Neutralise a signal to the market and to sectors. | correct | [OLS]; [MC] |
| l8-neutralising.json | `objectives[1]` | objective Read a cross-sectional regression residual as what is left of the signal. | correct | [OLS]; [MC] |
| l8-neutralising.json | `screens[0].prose` | Momentum for eight shares on a date after a year in which technology shares rallied. The book buys the top four and sells the bottom four. | correct | [OLS]; sector tilt read from the table |
| l8-neutralising.json | `screens[0].question` | What is this book really betting on? | correct | [OLS]; sector tilt read from the table |
| l8-neutralising.json | `screens[0].widget.options[0].text` | key option That technology keeps beating the other sectors | correct | [OLS]; sector tilt read from the table |
| l8-neutralising.json | `screens[0].widget.options[1].text` | wrong option That these four shares beat their own peers | correct | [OLS]; sector tilt read from the table |
| l8-neutralising.json | `screens[0].widget.options[1].why` | why Look at the sector column: the four longs are the whole tech sector. Nothing is compared within a sector. | correct | [OLS]; sector tilt read from the table |
| l8-neutralising.json | `screens[0].widget.options[2].text` | wrong option That the market as a whole keeps rising | correct | [OLS]; sector tilt read from the table |
| l8-neutralising.json | `screens[0].widget.options[2].why` | why The book is long four and short four, so a market move mostly cancels. The tilt is between sectors. | correct | [OLS]; sector tilt read from the table |
| l8-neutralising.json | `screens[0].hints[0].text` | hint Read the sector column for the top four. | correct | [OLS]; sector tilt read from the table |
| l8-neutralising.json | `screens[0].hints[1].text` | hint All four longs are Tech; all four shorts are not. | correct | [OLS]; sector tilt read from the table |
| l8-neutralising.json | `screens[0].hints[2].text` | hint The book's return is mostly Tech against the rest. | correct | [OLS]; sector tilt read from the table |
| l8-neutralising.json | `screens[0].feedback.correct` | feedback Correct. The longs are exactly the tech sector. | correct | [OLS]; sector tilt read from the table |
| l8-neutralising.json | `screens[0].feedback.generic` | feedback Not quite. Check which sectors the longs and shorts come from. | correct | [OLS]; sector tilt read from the table |
| l8-neutralising.json | `screens[0].feedback.byKey.stock` | feedback You read it as share selection. Every long is Tech and every short is not, so it is one sector bet. | correct | [OLS]; sector tilt read from the table |
| l8-neutralising.json | `screens[0].explain.text` | explain The four highest scores are the four tech shares, so the book is long Tech and short everything else. If tech's rally stops, every long goes with i... | correct | [OLS]; sector tilt read from the table |
| l8-neutralising.json | `screens[1].prose` | The same eight shares, coloured by sector: Tech blue, Bank orange, Utility green. The slider subtracts part of each sector's mean momentum on the d... | correct | sector demeaning (concepts A) |
| l8-neutralising.json | `screens[1].question` | Slide to remove the whole sector mean. Which share now has the highest score? | correct | sector demeaning (concepts A) |
| l8-neutralising.json | `screens[1].canvas.caption` | Sector mean removed: {{fixed(k * 100, 0)}}% | correct | sector demeaning (concepts A) |
| l8-neutralising.json | `screens[1].widget.options[0].text` | key option Gar, a utility | correct | sector demeaning (concepts A) |
| l8-neutralising.json | `screens[1].widget.options[1].text` | wrong option Arc, still | correct | sector demeaning (concepts A) |
| l8-neutralising.json | `screens[1].widget.options[1].why` | why Arc beats the tech average by only 0.04. Gar beats its sector's by 0.05. | correct | sector demeaning (concepts A) |
| l8-neutralising.json | `screens[1].widget.options[2].text` | wrong option Ely, a bank | correct | sector demeaning (concepts A) |
| l8-neutralising.json | `screens[1].widget.options[2].why` | why Ely beats its bank peer's average by 0.03, less than Gar's 0.05. | correct | sector demeaning (concepts A) |
| l8-neutralising.json | `screens[1].hints[0].text` | hint Slide to 100% and read the tallest bar. | correct | sector demeaning (concepts A) |
| l8-neutralising.json | `screens[1].hints[1].text` | hint Each bar is now the share minus its own sector's mean. | correct | sector demeaning (concepts A) |
| l8-neutralising.json | `screens[1].hints[2].text` | hint Gar: $0.06 - 0.01 = 0.05$; Arc: $0.30 - 0.26 = 0.04$. | correct | sector demeaning (concepts A) |
| l8-neutralising.json | `screens[1].feedback.correct` | feedback Correct. Gar beats its sector by the most. | correct | sector demeaning (concepts A) |
| l8-neutralising.json | `screens[1].feedback.generic` | feedback Not quite. Slide to 100% and compare the bars again. | correct | sector demeaning (concepts A) |
| l8-neutralising.json | `screens[1].explain.text` | explain After removing each sector's mean, a bar says how far a share beats its own sector. Gar leads at 0.05, then Arc at 0.04 and Ely at 0.03. The long s... | correct | sector demeaning (concepts A) |
| l8-neutralising.json | `screens[2].prose` | What the slider did at 100% is **demeaning by sector**: on each date, subtract from each share the mean signal of its own sector. Fill in four of t... | correct | sector demeaning (concepts A) |
| l8-neutralising.json | `screens[2].question` | Fill in the demeaned momentum for these shares. | correct | sector demeaning (concepts A) |
| l8-neutralising.json | `screens[2].widget.rows[0][1].answer` | key cell Bit: 0.01 | correct | sector demeaning (concepts A) |
| l8-neutralising.json | `screens[2].widget.rows[1][1].answer` | key cell Fen: -0.03 | correct | sector demeaning (concepts A) |
| l8-neutralising.json | `screens[2].widget.rows[2][1].answer` | key cell Hol: -0.05 | correct | sector demeaning (concepts A) |
| l8-neutralising.json | `screens[2].widget.rows[3][1].answer` | key cell Dyn: -0.03 | correct | sector demeaning (concepts A) |
| l8-neutralising.json | `screens[2].hints[0].text` | hint Find each sector's mean first. | correct | sector demeaning (concepts A) |
| l8-neutralising.json | `screens[2].hints[1].text` | hint Tech: $(0.30 + 0.27 + 0.24 + 0.23)/4 = 0.26$. Bank: 0.07. Utility: 0.01. | correct | sector demeaning (concepts A) |
| l8-neutralising.json | `screens[2].hints[2].text` | hint Bit $0.27 - 0.26$, Fen $0.04 - 0.07$, Hol $-0.04 - 0.01$, Dyn $0.23 - 0.26$. | correct | sector demeaning (concepts A) |
| l8-neutralising.json | `screens[2].feedback.correct` | feedback Correct. Each sector's demeaned values now sum to 0. | correct | sector demeaning (concepts A) |
| l8-neutralising.json | `screens[2].feedback.generic` | feedback Not quite. Subtract each share's own sector mean, not the overall mean. | correct | sector demeaning (concepts A) |
| l8-neutralising.json | `screens[2].explain.text` | explain Within each sector the demeaned values sum to 0: Tech $0.04 + 0.01 - 0.02 - 0.03 = 0$. So the book can no longer be long a sector as a whole. Dyn, ... | correct | sector demeaning (concepts A) |
| l8-neutralising.json | `screens[3].prose` | `sector` is a Series: share name to sector. Turning the frame on its side with `.T` makes shares the rows, so `groupby` can group them by sector. A... | correct | [GRADER] |
| l8-neutralising.json | `screens[3].question` | Complete `demean_by_group(signal, sector)`. | correct | [GRADER] |
| l8-neutralising.json | `screens[3].widget.solution` | code model solution: import pandas as pd ... | correct | [GRADER] |
| l8-neutralising.json | `screens[3].widget.how` | how Check runs 6 hidden tests: the table's frame and a sector Series in a different order from the columns. The rest use momentum from `make_panel(30, ... | correct | [GRADER] |
| l8-neutralising.json | `screens[3].widget.tests` | code 6 hidden tests; the solution passes and the starter fails | correct | [GRADER] |
| l8-neutralising.json | `screens[3].hints[0].text` | hint After `.T`, each row is a share and each column a date. | correct | [GRADER] |
| l8-neutralising.json | `screens[3].hints[1].text` | hint `groupby(groups).transform('mean')` gives every row its group's mean. | correct | [GRADER] |
| l8-neutralising.json | `screens[3].hints[2].text` | hint `means = signal.T.groupby(groups).transform('mean').T`. | correct | [GRADER] |
| l8-neutralising.json | `screens[3].feedback.correct` | feedback Correct. Every sector sums to 0 on every date. | correct | [GRADER] |
| l8-neutralising.json | `screens[3].feedback.generic` | feedback Some tests failed. Group the transposed frame by sector and use `transform('mean')`. | correct | [GRADER] |
| l8-neutralising.json | `screens[3].explain.text` | explain `transform('mean')` returns the group mean in every member's place, so the shape matches `signal`. `reindex(signal.columns)` lines the sectors up w... | correct | [GRADER] |
| l8-neutralising.json | `screens[4].prose` | Each dot is one of 182 shares on 2023-07-06: its beta against the market, and its momentum. Over the momentum window the equal-weighted market rose... | correct | beta times the market's return sits in each share's past return (derivation); [NUM] |
| l8-neutralising.json | `screens[4].question` | Across shares, momentum and beta correlate at 0.196 on this date. Why? | correct | beta times the market's return sits in each share's past return (derivation); [NUM] |
| l8-neutralising.json | `screens[4].widget.options[0].text` | key option High-beta shares rose more with the market, so their past returns are higher | correct | beta times the market's return sits in each share's past return (derivation); [NUM] |
| l8-neutralising.json | `screens[4].widget.options[1].text` | wrong option High-beta firms are better businesses | correct | beta times the market's return sits in each share's past return (derivation); [NUM] |
| l8-neutralising.json | `screens[4].widget.options[1].why` | why Nothing in beta measures quality. A beta of 1.4 means 1.4 times the market's move, up or down. | correct | beta times the market's return sits in each share's past return (derivation); [NUM] |
| l8-neutralising.json | `screens[4].widget.options[2].text` | wrong option It is chance and will stay near 0.2 | correct | beta times the market's return sits in each share's past return (derivation); [NUM] |
| l8-neutralising.json | `screens[4].widget.options[2].why` | why After a falling market the sign flips: on our panel it runs from −0.22 to 0.20 across dates. | correct | beta times the market's return sits in each share's past return (derivation); [NUM] |
| l8-neutralising.json | `screens[4].hints[0].text` | hint A share's return includes beta times the market's return. | correct | beta times the market's return sits in each share's past return (derivation); [NUM] |
| l8-neutralising.json | `screens[4].hints[1].text` | hint The market rose 31% over the window. | correct | beta times the market's return sits in each share's past return (derivation); [NUM] |
| l8-neutralising.json | `screens[4].hints[2].text` | hint Beta 1.4 collects about 1.4 times that rise; beta 0.6 about 0.6 times. | correct | beta times the market's return sits in each share's past return (derivation); [NUM] |
| l8-neutralising.json | `screens[4].feedback.correct` | feedback Correct. Momentum picked up beta times the market's rise. | correct | beta times the market's return sits in each share's past return (derivation); [NUM] |
| l8-neutralising.json | `screens[4].feedback.generic` | feedback Not quite. Think about what a high-beta share did in a rising market. | correct | beta times the market's return sits in each share's past return (derivation); [NUM] |
| l8-neutralising.json | `screens[4].feedback.byKey.chance` | feedback You assumed the tilt is stable. It follows the market: −0.22 after a fall, 0.20 after this rise. | correct | beta times the market's return sits in each share's past return (derivation); [NUM] |
| l8-neutralising.json | `screens[4].explain.text` | explain Each return contains $\beta_i$ times the market's return, so after a rise high-beta shares have high momentum. The book then quietly bets on the ma... | correct | beta times the market's return sits in each share's past return (derivation); [NUM] |
| l8-neutralising.json | `screens[5].prose` | To remove beta and sectors together, regress the signal across shares on each date on a constant, beta and sector dummies. Keep the residual: the p... | correct | [OLS]; [GRADER] |
| l8-neutralising.json | `screens[5].question` | Complete `neutralise(signal, beta, sector)` with `np.linalg.lstsq`. | correct | [OLS]; [GRADER] |
| l8-neutralising.json | `screens[5].widget.solution` | code model solution: import numpy as np ... | correct | [OLS]; [GRADER] |
| l8-neutralising.json | `screens[5].widget.how` | how Check runs 8 hidden tests: an eight-share date, a date with too few shares, and residuals that sum to 0 against beta and within every sector to 9 p... | correct | [OLS]; [GRADER] |
| l8-neutralising.json | `screens[5].widget.tests` | code 8 hidden tests; the solution passes and the starter fails | correct | [OLS]; [GRADER] |
| l8-neutralising.json | `screens[5].hints[0].text` | hint `np.linalg.lstsq(X, y)` returns a tuple; the coefficients come first. | correct | [OLS]; [GRADER] |
| l8-neutralising.json | `screens[5].hints[1].text` | hint The fitted values are `X @ coef`. | correct | [OLS]; [GRADER] |
| l8-neutralising.json | `screens[5].hints[2].text` | hint `coef = np.linalg.lstsq(X, y[ok], rcond=None)[0]` and `res[ok] = y[ok] - X @ coef`. | correct | [OLS]; [GRADER] |
| l8-neutralising.json | `screens[5].feedback.correct` | feedback Correct. The residuals have no beta and no sector left in them. | correct | [OLS]; [GRADER] |
| l8-neutralising.json | `screens[5].feedback.generic` | feedback Some tests failed. Fit with `lstsq`, then subtract the fitted values from `y[ok]`. | correct | [OLS]; [GRADER] |
| l8-neutralising.json | `screens[5].explain.text` | explain The constant and the five sector dummies overlap, and `lstsq` still finds a least squares fit; the residual is the same either way. Before, the slo... | correct | [OLS]; [GRADER] |
| l8-neutralising.json | `screens[6].prose` | Our panel hands us each share's true beta. Real data does not. A colleague estimates every share's beta by one regression over 2019 to 2023, then n... | correct | look-ahead in an estimated input (derivation) |
| l8-neutralising.json | `screens[6].question` | What is wrong? | correct | look-ahead in an estimated input (derivation) |
| l8-neutralising.json | `screens[6].widget.options[0].text` | key option The 2019 beta is fitted on returns up to 2023, which no one knew in 2019: a look-ahead | correct | look-ahead in an estimated input (derivation) |
| l8-neutralising.json | `screens[6].widget.options[1].text` | wrong option Nothing, since beta is a fixed property of a share | correct | look-ahead in an estimated input (derivation) |
| l8-neutralising.json | `screens[6].widget.options[1].why` | why In our panel it is fixed. Real betas drift as firms change, and a 2023 estimate knows what happened later. | correct | look-ahead in an estimated input (derivation) |
| l8-neutralising.json | `screens[6].widget.options[2].text` | wrong option Nothing, since the neutralising regression runs date by date | correct | look-ahead in an estimated input (derivation) |
| l8-neutralising.json | `screens[6].widget.options[2].why` | why The regression is per date, but one of its inputs was built from future returns. | correct | look-ahead in an estimated input (derivation) |
| l8-neutralising.json | `screens[6].widget.options[3].text` | wrong option It should neutralise the forward returns instead | correct | look-ahead in an estimated input (derivation) |
| l8-neutralising.json | `screens[6].widget.options[3].why` | why Changing the returns we predict hides the problem in the measurement. We neutralise the signal. | correct | look-ahead in an estimated input (derivation) |
| l8-neutralising.json | `screens[6].hints[0].text` | hint Which returns were used to estimate the beta? | correct | look-ahead in an estimated input (derivation) |
| l8-neutralising.json | `screens[6].hints[1].text` | hint The estimation window ends in 2023, after the signal date. | correct | look-ahead in an estimated input (derivation) |
| l8-neutralising.json | `screens[6].hints[2].text` | hint Use a beta estimated from returns before each date: a trailing window. | correct | look-ahead in an estimated input (derivation) |
| l8-neutralising.json | `screens[6].feedback.correct` | feedback Correct. The beta must come from returns known on the date. | correct | look-ahead in an estimated input (derivation) |
| l8-neutralising.json | `screens[6].feedback.generic` | feedback Not quite. Compare the beta's estimation window with the signal date. | correct | look-ahead in an estimated input (derivation) |
| l8-neutralising.json | `screens[6].feedback.byKey.fine` | feedback You took beta as fixed and known. Only our seeded panel gives it; real data needs an estimate from trailing returns. | correct | look-ahead in an estimated input (derivation) |
| l8-neutralising.json | `screens[6].feedback.byKey.fwd` | feedback You moved the fix to the returns. That changes what we measure and still leaves the signal unneutral. | correct | look-ahead in an estimated input (derivation) |
| l8-neutralising.json | `screens[6].explain.text` | explain A whole-sample beta carries information from after the signal date into the signal. The fix is a beta from a trailing window, such as the last 252 ... | correct | look-ahead in an estimated input (derivation) |
| l8-neutralising.json | `screens[7].prose` | Our panel's momentum drift is planted share by share. Its sector returns do not persist. We neutralise momentum on each of the 47 month-ends and me... | correct | [MC]; [NUM] |
| l8-neutralising.json | `screens[7].question` | What happens to the IC after neutralising for beta and sector, and why? | correct | [MC]; [NUM] [round 1 fix text] |
| l8-neutralising.json | `screens[7].canvas.caption` | Predict, then see the explanation | correct | [MC]; [NUM] |
| l8-neutralising.json | `screens[7].widget.options[0].text` | key option It moves a little, up or down by luck, and the signal keeps most of its order | correct | [MC]; [NUM] [round 1 fix text] |
| l8-neutralising.json | `screens[7].widget.options[1].text` | wrong option It falls to about zero | correct | [MC]; [NUM] |
| l8-neutralising.json | `screens[7].widget.options[1].why` | why The drift is share-specific, so most of it survives. Only the sector and beta parts go. | correct | [MC]; [NUM] |
| l8-neutralising.json | `screens[7].widget.options[2].text` | wrong option It rises on any panel, since noise was removed | correct | [MC]; [NUM] [round 1 fix text] |
| l8-neutralising.json | `screens[7].widget.options[2].why` | why On fresh seeds it rises only about as often as it falls. The removed tilts carry no edge, so the change is luck. | correct | [MC]; [NUM] [round 1 fix text] |
| l8-neutralising.json | `screens[7].widget.options[3].text` | wrong option It falls by about a fifth on any panel, since the tilts carry part of the edge | correct | [MC]; [NUM] [round 1 fix text] |
| l8-neutralising.json | `screens[7].widget.options[3].why` | why The panel's sector and market returns do not persist, so the tilts carry no edge. Here it fell by a fifth, by luck. | correct | [MC]; [NUM] [round 1 fix text] |
| l8-neutralising.json | `screens[7].widget.options[4].text` | wrong option It stays exactly 0.0325 | correct | [MC]; [NUM] [round 1 fix text] |
| l8-neutralising.json | `screens[7].widget.options[4].why` | why Unlike ranking, neutralising changes the order of the shares, so the rank IC moves. | correct | [MC]; [NUM] [round 1 fix text] |
| l8-neutralising.json | `screens[7].hints[0].text` | hint The planted drift belongs to each share, not to its sector. | correct | [MC]; [NUM] |
| l8-neutralising.json | `screens[7].hints[1].text` | hint Neutralising removes only the parts beta and sectors explain. | correct | [MC]; [NUM] |
| l8-neutralising.json | `screens[7].hints[2].text` | hint Those parts carry no planted edge, so most of the IC stays and the rest moves by luck. | correct | [MC]; [NUM] [round 1 fix text] |
| l8-neutralising.json | `screens[7].feedback.correct` | feedback Correct. Here it fell to 0.0255, but on fresh seeds it rises about as often as it falls. | correct | [MC]; [NUM] [round 1 fix text] |
| l8-neutralising.json | `screens[7].feedback.generic` | feedback Not quite. Ask which parts of the signal neutralising removes. | correct | [MC]; [NUM] |
| l8-neutralising.json | `screens[7].explain.text` | explain Sector demeaning gives 0.0252 and the full neutralisation 0.0255, against 0.0325 raw, with t 2.52. The neutral signal still correlates 0.93 with th... | correct | [MC]; [NUM] [round 1 fix text] |
| l8-neutralising.json | `screens[7].explain.canvas.caption` | explain Raw 0.0325; sector 0.0252; beta and sector 0.0255 | correct | [MC]; [NUM] |
| l8-neutralising.json | `screens[8].prose` | On one date, $s_i = a + b\,\beta_i + \sum_k c_k D_{ik} + e_i$, where $D_{ik}$ is 1 if share $i$ is in sector $k$. Show why the residuals $e_i$ sum ... | correct | [OLS] (derivation ordered line by line) |
| l8-neutralising.json | `screens[8].question` | Put the lines in order. | correct | [OLS] (derivation ordered line by line) |
| l8-neutralising.json | `screens[8].widget.answer` | key ["d1", "d2", "d3", "d4", "d5"] | correct | [OLS] (derivation ordered line by line) |
| l8-neutralising.json | `screens[8].widget.lines[0].text` | step Least squares picks $a, b, c_k$ to minimise $\sum_i e_i^2$ | correct | [OLS] (derivation ordered line by line) |
| l8-neutralising.json | `screens[8].widget.lines[1].text` | step At the minimum, the derivative in each coefficient is 0: $\sum_i x_{ij} e_i = 0$ for every column $j$ | correct | [OLS] (derivation ordered line by line) |
| l8-neutralising.json | `screens[8].widget.lines[2].text` | step The column for sector $k$ is $D_{ik}$: 1 for its shares and 0 for the rest | correct | [OLS] (derivation ordered line by line) |
| l8-neutralising.json | `screens[8].widget.lines[3].text` | step So $\sum_{i \in k} e_i = 0$: the residuals sum to 0 in every sector | correct | [OLS] (derivation ordered line by line) |
| l8-neutralising.json | `screens[8].widget.lines[4].text` | step The beta column gives $\sum_i \beta_i e_i = 0$, so with mean 0 the residuals have zero covariance with beta | correct | [OLS] (derivation ordered line by line) |
| l8-neutralising.json | `screens[8].hints[0].text` | hint Start from what least squares minimises. | correct | [OLS] (derivation ordered line by line) |
| l8-neutralising.json | `screens[8].hints[1].text` | hint Setting each derivative to 0 says the residuals are orthogonal to every column. | correct | [OLS] (derivation ordered line by line) |
| l8-neutralising.json | `screens[8].hints[2].text` | hint Apply that to a sector column, then to the beta column. | correct | [OLS] (derivation ordered line by line) |
| l8-neutralising.json | `screens[8].feedback.correct` | feedback Correct. The residuals are orthogonal to every regressor. | correct | [OLS] (derivation ordered line by line) |
| l8-neutralising.json | `screens[8].feedback.generic` | feedback Not quite. Go from the minimisation to the first-order condition, then to each column. | correct | [OLS] (derivation ordered line by line) |
| l8-neutralising.json | `screens[8].explain.text` | explain The derivative of $\sum e_i^2$ in coefficient $j$ is $-2\sum_i x_{ij} e_i$, which is 0 at the minimum. A sector column picks out that sector's shar... | correct | [OLS] (derivation ordered line by line) |
| l8-neutralising.json | `screens[9].prose` | A portfolio manager runs the momentum book through the firm's risk model, which reports exposures to market, sector and size factors. It shows beta... | correct | [OLS]; [MC] |
| l8-neutralising.json | `screens[9].question` | What does neutralising the signal to beta and sectors deliver? | correct | [OLS]; [MC] |
| l8-neutralising.json | `screens[9].widget.options[0].text` | key option Beta and sector exposures near zero; the IC may go either way | correct | [OLS]; [MC] [round 1 fix text] |
| l8-neutralising.json | `screens[9].widget.options[1].text` | wrong option Zero exposures and the same IC | correct | [OLS]; [MC] |
| l8-neutralising.json | `screens[9].widget.options[1].why` | why Neutralising reorders the shares, so the IC moves: here it fell from 0.0325 to 0.0255, by luck. | correct | [OLS]; [MC] [round 1 fix text] |
| l8-neutralising.json | `screens[9].widget.options[2].text` | wrong option Zero exposure to every factor in the risk model | correct | [OLS]; [MC] |
| l8-neutralising.json | `screens[9].widget.options[2].why` | why We removed beta and sector only. Size and other factors need their own columns in the regression. | correct | [OLS]; [MC] |
| l8-neutralising.json | `screens[9].widget.options[3].text` | wrong option Nothing until the weights are neutralised too | correct | [OLS]; [MC] |
| l8-neutralising.json | `screens[9].widget.options[3].why` | why Neutral scores give near-neutral weights. Level 4 checks the book's exposures after weighting. | correct | [OLS]; [MC] |
| l8-neutralising.json | `screens[9].hints[0].text` | hint Which factors did our regression include? | correct | [OLS]; [MC] |
| l8-neutralising.json | `screens[9].hints[1].text` | hint Beta and sector dummies, nothing else. | correct | [OLS]; [MC] |
| l8-neutralising.json | `screens[9].hints[2].text` | hint Those exposures go to about zero. The IC moved here by luck, not by rule. | correct | [OLS]; [MC] [round 1 fix text] |
| l8-neutralising.json | `screens[9].feedback.correct` | feedback Correct. Neutral to what we regressed on; the IC moved by luck, not by rule. | correct | [OLS]; [MC] [round 1 fix text] |
| l8-neutralising.json | `screens[9].feedback.generic` | feedback Not quite. Check which columns our regression had. | correct | [OLS]; [MC] |
| l8-neutralising.json | `screens[9].explain.text` | explain Residual scores carry no beta or sector tilt, so a book built from them has small exposures to both. Size or value would need their own columns. We... | correct | [OLS]; [MC] [round 1 fix text] |
| l8-neutralising.json | `quiz[0].prose` | On a date, a sector has only one listed share. | correct | [OLS] (concepts A) |
| l8-neutralising.json | `quiz[0].question` | What is that share's sector-demeaned signal? | correct | [OLS] (concepts A) |
| l8-neutralising.json | `quiz[0].widget.options[0].text` | key option 0, since it is its own sector mean | correct | [OLS] (concepts A) |
| l8-neutralising.json | `quiz[0].widget.options[1].text` | wrong option Its raw signal | correct | [OLS] (concepts A) |
| l8-neutralising.json | `quiz[0].widget.options[1].why` | why Its sector mean is its own value, so subtracting leaves 0. | correct | [OLS] (concepts A) |
| l8-neutralising.json | `quiz[0].widget.options[2].text` | wrong option NaN | correct | [OLS] (concepts A) |
| l8-neutralising.json | `quiz[0].widget.options[2].why` | why The mean of one value exists. NaN would arise only if the share itself were NaN. | correct | [OLS] (concepts A) |
| l8-neutralising.json | `quiz[0].feedback.correct` | feedback Correct. A lone share always demeans to 0. | correct | [OLS] (concepts A) |
| l8-neutralising.json | `quiz[0].feedback.generic` | feedback Not quite. Compute the mean of a one-share sector. | correct | [OLS] (concepts A) |
| l8-neutralising.json | `quiz[0].explain.text` | explain The sector mean of one share is that share's value, so demeaning gives 0. The share then sits in the middle of the ranking whatever its momentum. W... | correct | [OLS] (concepts A) |
| l8-neutralising.json | `quiz[1].prose` | Three shares in one sector have momentum 0.12, 0.05 and −0.02. | correct | [OLS] (concepts A) |
| l8-neutralising.json | `quiz[1].question` | What is the demeaned value of the share with 0.12? | correct | [OLS] (concepts A) |
| l8-neutralising.json | `quiz[1].widget.answer` | key 0.07 | correct | [OLS] (concepts A) |
| l8-neutralising.json | `quiz[1].widget.accept` | accept 0.07 | correct | [OLS] (concepts A) |
| l8-neutralising.json | `quiz[1].widget.wrong[0]` | slip none = 0.12 | correct | [OLS] (concepts A) |
| l8-neutralising.json | `quiz[1].widget.wrong[1]` | slip sign = -0.07 | correct | [OLS] (concepts A) |
| l8-neutralising.json | `quiz[1].feedback.correct` | feedback Correct. The mean is 0.05, so $0.12 - 0.05 = 0.07$. | correct | [OLS] (concepts A) |
| l8-neutralising.json | `quiz[1].feedback.generic` | feedback Not quite. Subtract the sector mean. | correct | [OLS] (concepts A) |
| l8-neutralising.json | `quiz[1].feedback.byKey.sign` | feedback You subtracted the share from the mean. It is share minus mean. | correct | [OLS] (concepts A) |
| l8-neutralising.json | `quiz[1].explain.text` | explain The sector mean is $(0.12 + 0.05 - 0.02)/3 = 0.05$, so the share scores $0.07$. | correct | [OLS] (concepts A) |
| l8-neutralising.json | `quiz[2].prose` | A colleague leaves the signal alone and instead neutralises next month's returns to beta and sector, then measures the IC. | correct | [OLS] (concepts A) |
| l8-neutralising.json | `quiz[2].question` | What does the IC now measure? | correct | [OLS] (concepts A) |
| l8-neutralising.json | `quiz[2].widget.options[0].text` | key option How well the raw signal predicts the stock-specific part of returns; the book built from it still carries the beta and sector bets | correct | [OLS] (concepts A) |
| l8-neutralising.json | `quiz[2].widget.options[1].text` | wrong option The same as neutralising the signal | correct | [OLS] (concepts A) |
| l8-neutralising.json | `quiz[2].widget.options[1].why` | why The signal's tilts are still there, so the book still holds them. Only the scoreboard changed. | correct | [OLS] (concepts A) |
| l8-neutralising.json | `quiz[2].widget.options[2].text` | wrong option Nothing: it is a look-ahead | correct | [OLS] (concepts A) |
| l8-neutralising.json | `quiz[2].widget.options[2].why` | why Neutralising forward returns uses future data in the measurement, not in the signal, so it is not a look-ahead. It answers a different question. | correct | [OLS] (concepts A) |
| l8-neutralising.json | `quiz[2].feedback.correct` | feedback Correct. The book we trade is still built from the unneutral signal. | correct | [OLS] (concepts A) |
| l8-neutralising.json | `quiz[2].feedback.generic` | feedback Not quite. Ask which object the book is built from. | correct | [OLS] (concepts A) |
| l8-neutralising.json | `quiz[2].explain.text` | explain The positions come from the signal, so its beta and sector tilts stay in the book. Neutralising the returns only hides them from the measurement. W... | correct | [OLS] (concepts A) |
| l8-neutralising.json | `quiz[3].prose` | On a date only four shares are listed, in three sectors. The regression has a constant, beta and the sector dummies. | correct | [OLS] (concepts A) |
| l8-neutralising.json | `quiz[3].question` | What does `neutralise` return for that date? | correct | [OLS] (concepts A) |
| l8-neutralising.json | `quiz[3].widget.options[0].text` | key option NaN for every share | correct | [OLS] (concepts A) |
| l8-neutralising.json | `quiz[3].widget.options[1].text` | wrong option Residuals of 0 | correct | [OLS] (concepts A) |
| l8-neutralising.json | `quiz[3].widget.options[1].why` | why A perfect fit gives zeros, but they mean nothing. Our rule leaves the date NaN. | correct | [OLS] (concepts A) |
| l8-neutralising.json | `quiz[3].widget.options[2].text` | wrong option The raw signal | correct | [OLS] (concepts A) |
| l8-neutralising.json | `quiz[3].widget.options[2].why` | why We never fall back to the raw signal: the book would then carry the tilts we meant to remove. | correct | [OLS] (concepts A) |
| l8-neutralising.json | `quiz[3].feedback.correct` | feedback Correct. With as many columns as shares, nothing is left to measure. | correct | [OLS] (concepts A) |
| l8-neutralising.json | `quiz[3].feedback.generic` | feedback Not quite. Count the independent columns: beta plus three sectors. | correct | [OLS] (concepts A) |
| l8-neutralising.json | `quiz[3].explain.text` | explain Beta plus three sector dummies (which absorb the constant) make four independent columns. Four shares fit them exactly, so every residual is 0. Our... | correct | [OLS] (concepts A) |
| l8-neutralising.json | `summary.ideas[0]` | summary A raw signal can be a hidden sector or market bet: after a rally, momentum tilts to high-beta shares. | correct | [OLS]; [MC] |
| l8-neutralising.json | `summary.ideas[1]` | summary Demean within each sector, or regress across shares on a constant, beta and sector dummies and keep the residual. | correct | [OLS]; [MC] |
| l8-neutralising.json | `summary.ideas[2]` | summary On our panel neutralising kept 0.0255 of 0.0325 IC: the stock-specific part survives, the tilts go. | correct | [OLS]; [MC] |
| l8-neutralising.json | `summary.formula.tex` | summary s_{i,t} = a_t + b_t \beta_i + \sum_k c_{k,t} D_{ik} + e_{i,t} | correct | [OLS]; [MC] |
| l8-neutralising.json | `summary.formula.note` | summary Keep $e_{i,t}$: it sums to 0 in each sector and is uncorrelated with $\beta$. | correct | [OLS]; [MC] |
| l8-neutralising.json | `summary.trap` | summary Betas estimated on the whole sample put future returns into the signal; use a trailing estimate. | correct | [OLS]; [MC] |
| l9-information-coefficient.json | `objectives[0]` | objective Compute the rank IC on each date and summarise it | correct | [IC]; [TSTAT] |
| l9-information-coefficient.json | `objectives[1]` | objective Explain why overlapping dates inflate the t statistic | correct | [IC]; [TSTAT] |
| l9-information-coefficient.json | `screens[0].prose` | On 4 February 2021 we rank 182 shares by 12-minus-1 momentum, and again by their return over the next 21 trading days. Each dot is one share: its s... | correct | [IC]; [NUM] |
| l9-information-coefficient.json | `screens[0].question` | Roughly what is the correlation between the two ranks on this date? | correct | [IC]; [NUM] |
| l9-information-coefficient.json | `screens[0].widget.options[0].text` | wrong option About 0.3 | correct | [IC]; [NUM] |
| l9-information-coefficient.json | `screens[0].widget.options[0].why` | why You saw a slope that is not there. A correlation of 0.3 tilts a cloud visibly; this one is almost level. | correct | [IC]; [NUM] |
| l9-information-coefficient.json | `screens[0].widget.options[1].text` | key option About 0.03 | correct | [IC]; [NUM] |
| l9-information-coefficient.json | `screens[0].widget.options[2].text` | wrong option Exactly 0 | correct | [IC]; [NUM] |
| l9-information-coefficient.json | `screens[0].widget.options[2].why` | why You read a shapeless cloud as no relationship at all. The fitted line still rises, a little. | correct | [IC]; [NUM] |
| l9-information-coefficient.json | `screens[0].widget.options[3].text` | wrong option About −0.3 | correct | [IC]; [NUM] |
| l9-information-coefficient.json | `screens[0].widget.options[3].why` | why You read the cloud as falling. The fitted line rises slightly from left to right. | correct | [IC]; [NUM] |
| l9-information-coefficient.json | `screens[0].hints[0].text` | hint A correlation of 0.3 tilts a cloud so you can see it. Can you? | correct | [IC]; [NUM] |
| l9-information-coefficient.json | `screens[0].hints[1].text` | hint Imagine the best straight line through the dots. How much does it rise from left to right? | correct | [IC]; [NUM] |
| l9-information-coefficient.json | `screens[0].hints[2].text` | hint The line rises by about 3% of the range across the whole cloud: a correlation near 0.03. | correct | [IC]; [NUM] |
| l9-information-coefficient.json | `screens[0].feedback.correct` | feedback The two ranks correlate at 0.028 on this date. | correct | [IC]; [NUM] |
| l9-information-coefficient.json | `screens[0].feedback.generic` | feedback Not quite. Picture the best straight line through the dots, and judge its tilt. | correct | [IC]; [NUM] |
| l9-information-coefficient.json | `screens[0].feedback.byKey.a` | feedback You saw a slope that is not there. A correlation of 0.3 tilts a cloud visibly; this one is almost level. | correct | [IC]; [NUM] |
| l9-information-coefficient.json | `screens[0].feedback.byKey.c` | feedback You read a shapeless cloud as no relationship at all. The fitted line still rises, a little. | correct | [IC]; [NUM] |
| l9-information-coefficient.json | `screens[0].explain.text` | explain The fitted line rises by under 3% of the range across the cloud. On this date the correlation of the two ranks is 0.028. A useful signal across sha... | correct | [IC]; [NUM] |
| l9-information-coefficient.json | `screens[0].explain.canvas.caption` | explain Correlation of the ranks: 0.028 | correct | [IC]; [NUM] |
| l9-information-coefficient.json | `screens[1].prose` | We repeat that on 47 dates from 20 December 2019, 21 trading days apart. Each point is one date's correlation of the two ranks. Drag the slider to ... | correct | [NUM] |
| l9-information-coefficient.json | `screens[1].question` | How many of the 47 months have a correlation below zero? | correct | [NUM] |
| l9-information-coefficient.json | `screens[1].widget.answer` | key 17 | correct | [NUM] |
| l9-information-coefficient.json | `screens[1].widget.accept` | accept 17: 30 months are above zero and 17 below. | correct | [NUM] |
| l9-information-coefficient.json | `screens[1].widget.wrong[0]` | slip above = 30 | correct | [NUM] |
| l9-information-coefficient.json | `screens[1].widget.wrong[1]` | slip none = 0 | correct | [NUM] |
| l9-information-coefficient.json | `screens[1].hints[0].text` | hint Slide to the end so all 47 months show. | correct | [NUM] |
| l9-information-coefficient.json | `screens[1].hints[1].text` | hint Count the points under the line at 0. | correct | [NUM] |
| l9-information-coefficient.json | `screens[1].hints[2].text` | hint There are 30 points above 0. Subtract from 47. | correct | [NUM] |
| l9-information-coefficient.json | `screens[1].feedback.correct` | feedback 17 of the 47 months are below zero. | correct | [NUM] |
| l9-information-coefficient.json | `screens[1].feedback.generic` | feedback Not quite. Show all 47 months and count the points under the zero line. | correct | [NUM] |
| l9-information-coefficient.json | `screens[1].feedback.byKey.above` | feedback You counted the months above zero. The question asks for those below. | correct | [NUM] |
| l9-information-coefficient.json | `screens[1].feedback.byKey.none` | feedback Several months dip below the line at 0. Slide to the end and look again. | correct | [NUM] |
| l9-information-coefficient.json | `screens[1].explain.text` | explain A signal that works still loses in 17 of the 47 months, more than a third. Its correlations average 0.0334 and are positive 64% of the time. One da... | correct | [NUM] |
| l9-information-coefficient.json | `screens[2].prose` | The number you estimated is the **rank information coefficient**, or rank IC. On one date, rank the shares by the signal and by the next period's r... | correct | [IC] (1 - 6 sum d^2 / (n(n^2-1)) = 0.486) |
| l9-information-coefficient.json | `screens[2].question` | Fill in each share's return rank. | correct | [IC] (1 - 6 sum d^2 / (n(n^2-1)) = 0.486) |
| l9-information-coefficient.json | `screens[2].widget.rows[0][4].answer` | key cell S003: 4 | correct | [IC] (1 - 6 sum d^2 / (n(n^2-1)) = 0.486) |
| l9-information-coefficient.json | `screens[2].widget.rows[1][4].answer` | key cell S017: 2 | correct | [IC] (1 - 6 sum d^2 / (n(n^2-1)) = 0.486) |
| l9-information-coefficient.json | `screens[2].widget.rows[2][4].answer` | key cell S042: 5 | correct | [IC] (1 - 6 sum d^2 / (n(n^2-1)) = 0.486) |
| l9-information-coefficient.json | `screens[2].widget.rows[3][4].answer` | key cell S088: 6 | correct | [IC] (1 - 6 sum d^2 / (n(n^2-1)) = 0.486) |
| l9-information-coefficient.json | `screens[2].widget.rows[4][4].answer` | key cell S121: 3 | correct | [IC] (1 - 6 sum d^2 / (n(n^2-1)) = 0.486) |
| l9-information-coefficient.json | `screens[2].widget.rows[5][4].answer` | key cell S160: 1 | correct | [IC] (1 - 6 sum d^2 / (n(n^2-1)) = 0.486) |
| l9-information-coefficient.json | `screens[2].hints[0].text` | hint The lowest return gets rank 1, the highest rank 6. | correct | [IC] (1 - 6 sum d^2 / (n(n^2-1)) = 0.486) |
| l9-information-coefficient.json | `screens[2].hints[1].text` | hint S160's −1.5% is the lowest return, and S088's +4.2% the highest. | correct | [IC] (1 - 6 sum d^2 / (n(n^2-1)) = 0.486) |
| l9-information-coefficient.json | `screens[2].hints[2].text` | hint From the bottom: S160 −1.5%, S017 −0.8%, S121 +0.4%, S003 +2.1%, S042 +3.0%, S088 +4.2%. | correct | [IC] (1 - 6 sum d^2 / (n(n^2-1)) = 0.486) |
| l9-information-coefficient.json | `screens[2].feedback.correct` | feedback The return ranks are 4, 2, 5, 6, 3 and 1. | correct | [IC] (1 - 6 sum d^2 / (n(n^2-1)) = 0.486) |
| l9-information-coefficient.json | `screens[2].feedback.generic` | feedback Not quite. Order the six returns from lowest to highest and number them 1 to 6. | correct | [IC] (1 - 6 sum d^2 / (n(n^2-1)) = 0.486) |
| l9-information-coefficient.json | `screens[2].explain.text` | explain Your return ranks differ from the signal ranks by $d = -1, 0, 2, 0, 2, -3$. With no ties the correlation of two rankings is $1 - 6\sum d^2/(n(n^2 -... | correct | [IC] (1 - 6 sum d^2 / (n(n^2-1)) = 0.486) |
| l9-information-coefficient.json | `screens[3].prose` | A signal and its forward returns are date-by-share frames with the same rows. On each date, keep the shares that have both, rank each side across s... | correct | [GRADER] |
| l9-information-coefficient.json | `screens[3].question` | Complete `rank_ic(signal, fwd, min_shares=10)`. | correct | [GRADER] |
| l9-information-coefficient.json | `screens[3].widget.solution` | code model solution: import numpy as np ... | correct | [GRADER] |
| l9-information-coefficient.json | `screens[3].widget.how` | how Check runs 9 hidden tests: the two hand dates (rounded to 6 places), a share missing on each date, the 10-share minimum and a constant signal on on... | correct | [GRADER] [round 1 fix text] |
| l9-information-coefficient.json | `screens[3].widget.tests` | code 9 hidden tests; the solution passes and the starter fails | correct | [GRADER] [round 1 fix text] |
| l9-information-coefficient.json | `screens[3].widget.mutants[0]` | mutant a date with exactly min_shares shares skipped: first fails test 9 | correct | [GRADER] [round 1 fix text] |
| l9-information-coefficient.json | `screens[3].hints[0].text` | hint `b` is built exactly as `a` is, from `fwd`. | correct | [GRADER] |
| l9-information-coefficient.json | `screens[3].hints[1].text` | hint The count of usable shares on each date is `both.sum(axis=1)`. | correct | [GRADER] |
| l9-information-coefficient.json | `screens[3].hints[2].text` | hint `b = fwd.where(both).rank(axis=1)` and `ic[both.sum(axis=1) < min_shares] = np.nan`. | correct | [GRADER] |
| l9-information-coefficient.json | `screens[3].feedback.correct` | feedback Your function ranks within each date and skips dates that are too thin. | correct | [GRADER] |
| l9-information-coefficient.json | `screens[3].feedback.generic` | feedback Some tests failed. Rank `fwd` on the same shares as `signal`, then blank the dates with fewer than `min_shares` shares. | correct | [GRADER] |
| l9-information-coefficient.json | `screens[3].explain.text` | explain `where(both)` makes the two sides use the same shares, so a share missing a return cannot keep its signal rank. A constant signal has no spread, so... | correct | [GRADER] |
| l9-information-coefficient.json | `screens[4].prose` | Ten shares on one date. The one with the weakest momentum receives a takeover bid and rises 60% the next month. The other nine behave roughly as mo... | correct | [IC] (-0.44, 0.41, 0.92, 0.93 recomputed, concepts A) |
| l9-information-coefficient.json | `screens[4].question` | Which measure describes this date better? | correct | [IC] (-0.44, 0.41, 0.92, 0.93 recomputed, concepts A) |
| l9-information-coefficient.json | `screens[4].widget.options[0].text` | key option The rank IC, 0.41: the takeover counts as one share of ten | correct | [IC] (-0.44, 0.41, 0.92, 0.93 recomputed, concepts A) |
| l9-information-coefficient.json | `screens[4].widget.options[1].text` | wrong option The plain correlation, −0.44: it uses the actual returns | correct | [IC] (-0.44, 0.41, 0.92, 0.93 recomputed, concepts A) |
| l9-information-coefficient.json | `screens[4].widget.options[1].why` | why You trusted the bigger numbers. One 60% return outweighs the other nine shares together, so it flips the sign. | correct | [IC] (-0.44, 0.41, 0.92, 0.93 recomputed, concepts A) |
| l9-information-coefficient.json | `screens[4].widget.options[2].text` | wrong option Either: the two agree | correct | [IC] (-0.44, 0.41, 0.92, 0.93 recomputed, concepts A) |
| l9-information-coefficient.json | `screens[4].widget.options[2].why` | why They disagree in sign: −0.44 against 0.41. One extreme return moves the plain correlation far more than the ranks. | correct | [IC] (-0.44, 0.41, 0.92, 0.93 recomputed, concepts A) |
| l9-information-coefficient.json | `screens[4].widget.options[3].text` | wrong option Neither: delete the takeover share first | correct | [IC] (-0.44, 0.41, 0.92, 0.93 recomputed, concepts A) |
| l9-information-coefficient.json | `screens[4].widget.options[3].why` | why Nobody knew of the bid when the signal was formed. Deleting it uses later news; ranks keep it and cap its weight. | correct | [IC] (-0.44, 0.41, 0.92, 0.93 recomputed, concepts A) |
| l9-information-coefficient.json | `screens[4].hints[0].text` | hint Which dot pulls the fitted line down? | correct | [IC] (-0.44, 0.41, 0.92, 0.93 recomputed, concepts A) |
| l9-information-coefficient.json | `screens[4].hints[1].text` | hint On the ranks, the takeover share is simply the best return of ten. | correct | [IC] (-0.44, 0.41, 0.92, 0.93 recomputed, concepts A) |
| l9-information-coefficient.json | `screens[4].hints[2].text` | hint The plain correlation is −0.44 and the rank IC 0.41; without the takeover share they are 0.92 and 0.93. | correct | [IC] (-0.44, 0.41, 0.92, 0.93 recomputed, concepts A) |
| l9-information-coefficient.json | `screens[4].feedback.correct` | feedback The rank IC treats the takeover as one share among ten. | correct | [IC] (-0.44, 0.41, 0.92, 0.93 recomputed, concepts A) |
| l9-information-coefficient.json | `screens[4].feedback.generic` | feedback Not quite. Ask how much one extreme return moves each measure. | correct | [IC] (-0.44, 0.41, 0.92, 0.93 recomputed, concepts A) |
| l9-information-coefficient.json | `screens[4].feedback.byKey.pearson` | feedback You trusted the bigger numbers. One 60% return outweighs the other nine shares together, so it flips the sign. | correct | [IC] (-0.44, 0.41, 0.92, 0.93 recomputed, concepts A) |
| l9-information-coefficient.json | `screens[4].explain.text` | explain Without the takeover share the two measures agree, 0.92 and 0.93. With it, the plain correlation falls to −0.44 while the rank IC is 0.41. Ranks ca... | correct | [IC] (-0.44, 0.41, 0.92, 0.93 recomputed, concepts A) |
| l9-information-coefficient.json | `screens[4].explain.canvas.caption` | explain Plain correlation −0.44; rank IC 0.41 | correct | [IC] (-0.44, 0.41, 0.92, 0.93 recomputed, concepts A) |
| l9-information-coefficient.json | `screens[5].prose` | One IC per date makes a series. We report its mean and sample sd, and the **IC information ratio**: mean over sd, times $\sqrt{\text{periods per ye... | correct | [TSTAT]; [GRADER] |
| l9-information-coefficient.json | `screens[5].question` | Complete `ic_summary(ic, periods_per_year)`. | correct | [TSTAT]; [GRADER] |
| l9-information-coefficient.json | `screens[5].canvas.caption` | The running sum of momentum's monthly ICs: a weak signal shows as a climb with dips. | correct | [TSTAT]; [GRADER] |
| l9-information-coefficient.json | `screens[5].widget.solution` | code model solution: import numpy as np ... | correct | [TSTAT]; [GRADER] |
| l9-information-coefficient.json | `screens[5].widget.how` | how Check runs 7 hidden tests: a five-date series, and the same with a missing date and weekly periods. The last use momentum's 47 monthly ICs on the f... | correct | [TSTAT]; [GRADER] [round 1 fix text] |
| l9-information-coefficient.json | `screens[5].widget.tests` | code 7 hidden tests; the solution passes and the starter fails | correct | [TSTAT]; [GRADER] [round 1 fix text] |
| l9-information-coefficient.json | `screens[5].widget.mutants[0]` | mutant an IC of 0 counted as a hit: first fails test 7 | correct | [TSTAT]; [GRADER] [round 1 fix text] |
| l9-information-coefficient.json | `screens[5].hints[0].text` | hint Every entry uses `mean` and `sd`, which are already there. | correct | [TSTAT]; [GRADER] |
| l9-information-coefficient.json | `screens[5].hints[1].text` | hint The IR uses `np.sqrt(periods_per_year)`; the t statistic uses `np.sqrt(n)`. | correct | [TSTAT]; [GRADER] |
| l9-information-coefficient.json | `screens[5].hints[2].text` | hint `mean / sd * np.sqrt(periods_per_year)`, `mean / sd * np.sqrt(n)` and `(ic > 0).mean()`. | correct | [TSTAT]; [GRADER] |
| l9-information-coefficient.json | `screens[5].feedback.correct` | feedback Your summary matches momentum's: mean 0.0334, IR 1.40, t 2.76, hit rate 64%. | correct | [TSTAT]; [GRADER] |
| l9-information-coefficient.json | `screens[5].feedback.generic` | feedback Some tests failed. Both ratios are mean over sd; they differ only in what multiplies them. | correct | [TSTAT]; [GRADER] |
| l9-information-coefficient.json | `screens[5].explain.text` | explain Momentum's 47 monthly ICs give mean 0.0334, sd 0.0829, IR 1.40, t 2.76 and a hit rate of 64%. Summing log returns and dropping windows that contain... | correct | [TSTAT]; [GRADER] |
| l9-information-coefficient.json | `screens[6].prose` | Grinold and Kahn's fundamental law of active management says a strategy's information ratio is about $IC\sqrt{\text{breadth}}$. Breadth counts inde... | correct | fundamental law IR = IC sqrt(breadth): Grinold and Kahn ch. 6 (concepts A) |
| l9-information-coefficient.json | `screens[6].question` | What information ratio does the law suggest? Give 2 decimal places. | correct | fundamental law IR = IC sqrt(breadth): Grinold and Kahn ch. 6 (concepts A) |
| l9-information-coefficient.json | `screens[6].widget.answer` | key 1.57 | correct | fundamental law IR = IC sqrt(breadth): Grinold and Kahn ch. 6 (concepts A) |
| l9-information-coefficient.json | `screens[6].widget.accept` | accept 1.57: breadth is $185 \times 12 = 2220$ and $0.0334\sqrt{2220} = 1.574$. | correct | fundamental law IR = IC sqrt(breadth): Grinold and Kahn ch. 6 (concepts A) |
| l9-information-coefficient.json | `screens[6].widget.wrong[0]` | slip no-months = 0.45 | correct | fundamental law IR = IC sqrt(breadth): Grinold and Kahn ch. 6 (concepts A) |
| l9-information-coefficient.json | `screens[6].widget.wrong[1]` | slip only-months = 0.12 | correct | fundamental law IR = IC sqrt(breadth): Grinold and Kahn ch. 6 (concepts A) |
| l9-information-coefficient.json | `screens[6].widget.wrong[2]` | slip no-root = 74.1 | correct | fundamental law IR = IC sqrt(breadth): Grinold and Kahn ch. 6 (concepts A) |
| l9-information-coefficient.json | `screens[6].hints[0].text` | hint Breadth counts every share at every rebalance in a year. | correct | fundamental law IR = IC sqrt(breadth): Grinold and Kahn ch. 6 (concepts A) |
| l9-information-coefficient.json | `screens[6].hints[1].text` | hint Breadth is $185 \times 12$. | correct | fundamental law IR = IC sqrt(breadth): Grinold and Kahn ch. 6 (concepts A) |
| l9-information-coefficient.json | `screens[6].hints[2].text` | hint $0.0334 \times \sqrt{2220}$. | correct | fundamental law IR = IC sqrt(breadth): Grinold and Kahn ch. 6 (concepts A) |
| l9-information-coefficient.json | `screens[6].feedback.correct` | feedback Breadth is 2,220 bets a year, and $0.0334\sqrt{2220} = 1.57$. | correct | fundamental law IR = IC sqrt(breadth): Grinold and Kahn ch. 6 (concepts A) |
| l9-information-coefficient.json | `screens[6].feedback.generic` | feedback Not quite. Multiply the shares by the rebalances, take the square root, then multiply by the IC. | correct | fundamental law IR = IC sqrt(breadth): Grinold and Kahn ch. 6 (concepts A) |
| l9-information-coefficient.json | `screens[6].feedback.byKey.no-months` | feedback You used the shares on one date as the breadth. There are 12 such dates a year. | correct | fundamental law IR = IC sqrt(breadth): Grinold and Kahn ch. 6 (concepts A) |
| l9-information-coefficient.json | `screens[6].feedback.byKey.only-months` | feedback You counted the dates but not the shares. Each date is 185 bets. | correct | fundamental law IR = IC sqrt(breadth): Grinold and Kahn ch. 6 (concepts A) |
| l9-information-coefficient.json | `screens[6].feedback.byKey.no-root` | feedback You multiplied by the breadth itself. The law uses its square root. | correct | fundamental law IR = IC sqrt(breadth): Grinold and Kahn ch. 6 (concepts A) |
| l9-information-coefficient.json | `screens[6].explain.text` | explain A tiny IC times the square root of thousands of bets is a respectable ratio: 1.57 here. The law is an upper bound: shares move together, so the bet... | correct | fundamental law IR = IC sqrt(breadth): Grinold and Kahn ch. 6 (concepts A) |
| l9-information-coefficient.json | `screens[7].prose` | A colleague measures momentum's IC on every trading day against the next 21-day return: 1,019 dates instead of 47. The mean barely moves, 0.0344 ag... | correct | [TSTAT]; [NUM]; [MC] |
| l9-information-coefficient.json | `screens[7].question` | Which t statistic belongs in the research note? | correct | [TSTAT]; [NUM]; [MC] |
| l9-information-coefficient.json | `screens[7].widget.options[0].text` | key option 2.76, from the 47 months that do not overlap | correct | [TSTAT]; [NUM]; [MC] |
| l9-information-coefficient.json | `screens[7].widget.options[1].text` | wrong option 12.62: more dates give more evidence | correct | [TSTAT]; [NUM]; [MC] |
| l9-information-coefficient.json | `screens[7].widget.options[1].why` | why You counted every day as a new observation. Neighbouring days share 20 of their 21 return days, so their ICs are near copies. | correct | [TSTAT]; [NUM]; [MC] |
| l9-information-coefficient.json | `screens[7].widget.options[2].text` | wrong option The average of the two | correct | [TSTAT]; [NUM]; [MC] |
| l9-information-coefficient.json | `screens[7].widget.options[2].why` | why Averaging a valid number with an inflated one gives an inflated one. Only the monthly t treats the dates as independent, as its formula assumes. | correct | [TSTAT]; [NUM]; [MC] |
| l9-information-coefficient.json | `screens[7].widget.options[3].text` | wrong option 12.62 divided by 21 | correct | [TSTAT]; [NUM]; [MC] |
| l9-information-coefficient.json | `screens[7].widget.options[3].why` | why The inflation goes with the square root of the overlap: $12.62/\sqrt{21} = 2.75$, not $12.62/21$. | correct | [TSTAT]; [NUM]; [MC] |
| l9-information-coefficient.json | `screens[7].hints[0].text` | hint How many of their 21 return days do two neighbouring daily dates share? | correct | [TSTAT]; [NUM]; [MC] |
| l9-information-coefficient.json | `screens[7].hints[1].text` | hint The t statistic assumes the dates are independent. | correct | [TSTAT]; [NUM]; [MC] |
| l9-information-coefficient.json | `screens[7].hints[2].text` | hint Twenty-one daily ICs in a row measure nearly the same month. The independent dates are the 47 a month apart. | correct | [TSTAT]; [NUM]; [MC] |
| l9-information-coefficient.json | `screens[7].feedback.correct` | feedback The 47 monthly dates are the independent ones. | correct | [TSTAT]; [NUM]; [MC] |
| l9-information-coefficient.json | `screens[7].feedback.generic` | feedback Not quite. Ask whether the 1,019 daily ICs are independent of each other. | correct | [TSTAT]; [NUM]; [MC] |
| l9-information-coefficient.json | `screens[7].feedback.byKey.daily` | feedback You counted every day as a new observation. Neighbouring days share 20 of their 21 return days, so their ICs are near copies. | correct | [TSTAT]; [NUM]; [MC] |
| l9-information-coefficient.json | `screens[7].explain.text` | explain Each daily IC shares 20 of its 21 return days with the next one, so 1,019 dates carry about 49 dates' worth of evidence. The t statistic is inflate... | correct | [TSTAT]; [NUM]; [MC] |
| l9-information-coefficient.json | `screens[7].explain.canvas.caption` | explain $12.62/\sqrt{21} = 2.75$, back beside 2.76 | correct | [TSTAT]; [NUM]; [MC] |
| l9-information-coefficient.json | `screens[8].prose` | The t statistic treats the ICs on dates a horizon apart as $n$ independent draws, and asks how far their mean sits from 0. Put the steps in order. | correct | [TSTAT] (derivation ordered line by line) |
| l9-information-coefficient.json | `screens[8].question` | Put the lines of the derivation in order. | correct | [TSTAT] (derivation ordered line by line) |
| l9-information-coefficient.json | `screens[8].widget.answer` | key ["s1", "s2", "s3", "s4", "s5"] | correct | [TSTAT] (derivation ordered line by line) |
| l9-information-coefficient.json | `screens[8].widget.lines[0].text` | step $IC_1, \dots, IC_n$: one rank IC per date, dates a horizon apart | correct | [TSTAT] (derivation ordered line by line) |
| l9-information-coefficient.json | `screens[8].widget.lines[1].text` | step $\overline{IC} = \tfrac{1}{n}\sum_t IC_t$: the mean, our estimate of the edge | correct | [TSTAT] (derivation ordered line by line) |
| l9-information-coefficient.json | `screens[8].widget.lines[2].text` | step $s = \sqrt{\tfrac{1}{n-1}\sum_t (IC_t - \overline{IC})^2}$: the sample sd of the ICs | correct | [TSTAT] (derivation ordered line by line) |
| l9-information-coefficient.json | `screens[8].widget.lines[3].text` | step $\text{se} = s/\sqrt n$: for independent dates the mean's spread shrinks with $\sqrt n$ | correct | [TSTAT] (derivation ordered line by line) |
| l9-information-coefficient.json | `screens[8].widget.lines[4].text` | step $t = \overline{IC}/\text{se} = (\overline{IC}/s)\sqrt n$: the mean in standard errors from 0 | correct | [TSTAT] (derivation ordered line by line) |
| l9-information-coefficient.json | `screens[8].hints[0].text` | hint Start from the data: one IC per date. | correct | [TSTAT] (derivation ordered line by line) |
| l9-information-coefficient.json | `screens[8].hints[1].text` | hint The sd needs the mean, and the standard error needs the sd. | correct | [TSTAT] (derivation ordered line by line) |
| l9-information-coefficient.json | `screens[8].hints[2].text` | hint Data, mean, sd, standard error, then the ratio. | correct | [TSTAT] (derivation ordered line by line) |
| l9-information-coefficient.json | `screens[8].feedback.correct` | feedback Each line uses only what the lines above it built. | correct | [TSTAT] (derivation ordered line by line) |
| l9-information-coefficient.json | `screens[8].feedback.generic` | feedback Not quite. Each line should use only quantities defined above it. | correct | [TSTAT] (derivation ordered line by line) |
| l9-information-coefficient.json | `screens[8].explain.text` | explain With momentum's numbers, $t = 0.0334/0.0829 \times \sqrt{47} = 0.403 \times 6.86 = 2.76$. The fourth line is the one that needs independent dates, ... | correct | [TSTAT] (derivation ordered line by line) |
| l9-information-coefficient.json | `screens[9].prose` | On each date $t$ with at least 10 shares, $$IC_t = \operatorname{corr}\big(\operatorname{rank}(s_t),\ \operatorname{rank}(r_{t+1})\big).$$ Over $n$... | correct | [TSTAT] |
| l9-information-coefficient.json | `screens[9].question` | A signal's 104 weekly ICs have mean 0.02 and sd 0.08. What is its IC information ratio? | correct | [TSTAT] |
| l9-information-coefficient.json | `screens[9].widget.options[0].text` | key option $0.25\sqrt{52} = 1.80$ | correct | [TSTAT] |
| l9-information-coefficient.json | `screens[9].widget.options[1].text` | wrong option $0.25\sqrt{104} = 2.55$ | correct | [TSTAT] |
| l9-information-coefficient.json | `screens[9].widget.options[1].why` | why That is the t statistic, which grows with the number of dates. The IR uses the periods in a year. | correct | [TSTAT] |
| l9-information-coefficient.json | `screens[9].widget.options[2].text` | wrong option $0.25$ | correct | [TSTAT] |
| l9-information-coefficient.json | `screens[9].widget.options[2].why` | why That is the ratio per week. The IR annualises it with $\sqrt{52}$. | correct | [TSTAT] |
| l9-information-coefficient.json | `screens[9].widget.options[3].text` | wrong option $0.25 \times 52 = 13$ | correct | [TSTAT] |
| l9-information-coefficient.json | `screens[9].widget.options[3].why` | why Ratios of mean to sd scale with the square root of time, not with time. | correct | [TSTAT] |
| l9-information-coefficient.json | `screens[9].feedback.correct` | feedback The weekly ratio 0.25, times $\sqrt{52}$. | correct | [TSTAT] |
| l9-information-coefficient.json | `screens[9].feedback.generic` | feedback Not quite. The IR is mean over sd, annualised by the square root of the periods per year. | correct | [TSTAT] |
| l9-information-coefficient.json | `screens[9].explain.text` | explain Mean over sd is $0.02/0.08 = 0.25$ a week. The IR multiplies by $\sqrt{52} = 7.21$, giving 1.80; the t statistic multiplies by $\sqrt{104}$ instead... | correct | [TSTAT] |
| l9-information-coefficient.json | `screens[10].prose` | At a systematic fund, a new signal's review opens with one line: mean IC, IR, t and hit rate. Yours reads 0.0334, 1.40, 2.76 on 47 months, and 64%.... | correct | meaning of a t statistic (Casella and Berger ch. 8.3); multiple testing: Harvey, Liu and Zhu (2016) |
| l9-information-coefficient.json | `screens[10].question` | Which verdict should the review write? | correct | meaning of a t statistic (Casella and Berger ch. 8.3); multiple testing: Harvey, Liu and Zhu (2016) |
| l9-information-coefficient.json | `screens[10].widget.options[0].text` | key option Promising, not proven: 47 months is short, and we have not yet counted the variants tried or charged costs | correct | meaning of a t statistic (Casella and Berger ch. 8.3); multiple testing: Harvey, Liu and Zhu (2016) |
| l9-information-coefficient.json | `screens[10].widget.options[1].text` | wrong option Proven: a t above 1.96 means a 95% chance the signal is real | correct | meaning of a t statistic (Casella and Berger ch. 8.3); multiple testing: Harvey, Liu and Zhu (2016) |
| l9-information-coefficient.json | `screens[10].widget.options[1].why` | why You read the t as the chance the signal works. It says how unusual these ICs would be if the true IC were 0. | correct | meaning of a t statistic (Casella and Berger ch. 8.3); multiple testing: Harvey, Liu and Zhu (2016) |
| l9-information-coefficient.json | `screens[10].widget.options[2].text` | wrong option Too weak to matter: an IC of 0.03 is close to zero | correct | meaning of a t statistic (Casella and Berger ch. 8.3); multiple testing: Harvey, Liu and Zhu (2016) |
| l9-information-coefficient.json | `screens[10].widget.options[2].why` | why You judged the IC on its own. Across about 185 shares a month, 0.03 is a normal and useful IC. | correct | meaning of a t statistic (Casella and Berger ch. 8.3); multiple testing: Harvey, Liu and Zhu (2016) |
| l9-information-coefficient.json | `screens[10].widget.options[3].text` | wrong option Strong: an IR of 1.40 is a Sharpe ratio of 1.40 | correct | meaning of a t statistic (Casella and Berger ch. 8.3); multiple testing: Harvey, Liu and Zhu (2016) |
| l9-information-coefficient.json | `screens[10].widget.options[3].why` | why The IC IR measures how steady the IC is, not money earned. Portfolios, turnover and costs come in level 4. | correct | meaning of a t statistic (Casella and Berger ch. 8.3); multiple testing: Harvey, Liu and Zhu (2016) |
| l9-information-coefficient.json | `screens[10].hints[0].text` | hint What does a t statistic measure, exactly? | correct | meaning of a t statistic (Casella and Berger ch. 8.3); multiple testing: Harvey, Liu and Zhu (2016) |
| l9-information-coefficient.json | `screens[10].hints[1].text` | hint Every extra variant we try makes a lucky t easier to find. | correct | meaning of a t statistic (Casella and Berger ch. 8.3); multiple testing: Harvey, Liu and Zhu (2016) |
| l9-information-coefficient.json | `screens[10].hints[2].text` | hint The t says the mean IC is unlikely to be 0 by luck, if this was the only signal tried. | correct | meaning of a t statistic (Casella and Berger ch. 8.3); multiple testing: Harvey, Liu and Zhu (2016) |
| l9-information-coefficient.json | `screens[10].feedback.correct` | feedback A t of 2.76 on four years earns a closer look, not a verdict. | correct | meaning of a t statistic (Casella and Berger ch. 8.3); multiple testing: Harvey, Liu and Zhu (2016) |
| l9-information-coefficient.json | `screens[10].feedback.generic` | feedback Not quite. Weigh what the t statistic does and does not say. | correct | meaning of a t statistic (Casella and Berger ch. 8.3); multiple testing: Harvey, Liu and Zhu (2016) |
| l9-information-coefficient.json | `screens[10].feedback.byKey.proven` | feedback You read the t as the chance the signal works. It says how unusual these ICs would be if the true IC were 0. | correct | meaning of a t statistic (Casella and Berger ch. 8.3); multiple testing: Harvey, Liu and Zhu (2016) |
| l9-information-coefficient.json | `screens[10].explain.text` | explain A t of 2.76 says a mean IC this large is rare by luck alone, if this was the only signal tried. Four years is short, and each variant we try makes ... | correct | meaning of a t statistic (Casella and Berger ch. 8.3); multiple testing: Harvey, Liu and Zhu (2016) |
| l9-information-coefficient.json | `quiz[0].prose` | Five shares on one date. Their signal ranks are 1, 2, 3, 4, 5 and their next-period return ranks are 2, 1, 3, 5, 4. | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[0].question` | What is the rank IC on this date? | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[0].widget.answer` | key 0.8 | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[0].widget.accept` | accept 0.8: $\sum d^2 = 4$, and $1 - 6 \times 4/(5 \times 24) = 0.8$. | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[0].widget.wrong[0]` | slip sumd = 4 | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[0].widget.wrong[1]` | slip half = 0.9 | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[0].feedback.correct` | feedback $\sum d^2 = 4$, so $1 - 24/120 = 0.8$. | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[0].feedback.generic` | feedback Not quite. Square each rank difference, add them, and use $1 - 6\sum d^2/(n(n^2 - 1))$. | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[0].feedback.byKey.sumd` | feedback That is $\sum d^2$. Put it into $1 - 6\sum d^2/(n(n^2 - 1))$. | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[0].feedback.byKey.half` | feedback You used 3 in place of 6: $1 - 3 \times 4/120 = 0.9$. The formula is $1 - 6\sum d^2/(n(n^2 - 1))$. | correct | [IC]; [TSTAT] (concepts A) [round 1 fix text] |
| l9-information-coefficient.json | `quiz[0].explain.text` | explain The differences are $-1, 1, 0, -1, 1$, so $\sum d^2 = 4$. With $n = 5$, $1 - 6 \times 4/120 = 0.8$. Two swapped pairs still leave a strong agreement. | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[1].prose` | On one date only 8 shares have both a signal and a forward return. | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[1].question` | What does the course's `rank_ic` do with that date? | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[1].widget.options[0].text` | key option Skips it: fewer than 10 shares | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[1].widget.options[1].text` | wrong option Records an IC of 0 | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[1].widget.options[1].why` | why A zero would pull the mean towards 0 as if we had seen no edge. A skipped date adds nothing either way. | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[1].widget.options[2].text` | wrong option Computes it like any other date | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[1].widget.options[2].why` | why Eight ranks give a very noisy correlation. The course's minimum is 10 shares. | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[1].widget.options[3].text` | wrong option Raises an error | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[1].widget.options[3].why` | why One thin date should not stop a study of hundreds. The function blanks it and moves on. | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[1].feedback.correct` | feedback Dates with fewer than 10 usable shares are left out. | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[1].feedback.generic` | feedback Not quite. Recall the course's minimum. | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[1].explain.text` | explain The function counts the shares with both values on each date and blanks dates below `min_shares`, which is 10. `dropna` then removes them from the ... | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[2].prose` | A signal's 60 monthly ICs have mean 0.02 and sample sd 0.09. | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[2].question` | What is the t statistic of the mean IC? Give 2 decimal places. | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[2].widget.answer` | key 1.72 | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[2].widget.accept` | accept 1.72: $0.02/0.09 \times \sqrt{60} = 0.222 \times 7.746$. | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[2].widget.wrong[0]` | slip ir = 0.77 | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[2].widget.wrong[1]` | slip noroot = 13.33 | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[2].feedback.correct` | feedback $0.222 \times \sqrt{60} = 1.72$. | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[2].feedback.generic` | feedback Not quite. Divide the mean by the sd, then multiply by the square root of the number of dates. | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[2].feedback.byKey.ir` | feedback That is the IR, with $\sqrt{12}$. The t statistic uses $\sqrt{60}$. | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[2].feedback.byKey.noroot` | feedback You multiplied by 60 itself. The t statistic uses its square root. | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[2].explain.text` | explain $0.02/0.09 = 0.222$, and $\sqrt{60} = 7.746$, so $t = 1.72$. That is below 2: five years of this signal would not convince a reviewer on their own. | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[3].prose` | A data error gives every share the same signal value on one date. | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[3].question` | What is the rank IC on that date? | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[3].widget.options[0].text` | key option Undefined: the signal has no spread, so the date is skipped | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[3].widget.options[1].text` | wrong option 0: with every rank equal, nothing lines up with the returns | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[3].widget.options[1].why` | why A correlation divides by the spread of each side. A constant signal has none, so the answer is undefined, not 0. | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[3].widget.options[2].text` | wrong option 1: every share has the same rank, so the ranks agree | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[3].widget.options[2].why` | why Every share has the same rank, so nothing lines up with the returns at all. | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[3].widget.options[3].text` | wrong option −1: equal ranks point against the returns | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[3].widget.options[3].why` | why Equal ranks cannot point the opposite way either. The correlation is undefined. | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[3].feedback.correct` | feedback No spread, no correlation: the date is skipped. | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[3].feedback.generic` | feedback Not quite. Think about what a correlation divides by. | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `quiz[3].explain.text` | explain All shares tie, so all ranks are equal and their sd is 0. The correlation is 0/0, which pandas returns as NaN, and the function drops it. That is t... | correct | [IC]; [TSTAT] (concepts A) |
| l9-information-coefficient.json | `summary.ideas[0]` | summary The rank IC is the correlation, across shares on one date, between the signal's ranks and the ranks of the next period's return. | correct | [IC]; [TSTAT] |
| l9-information-coefficient.json | `summary.ideas[1]` | summary One IC per date makes a series: report its mean, sd, IR, t statistic and hit rate, on dates a horizon apart. | correct | [IC]; [TSTAT] |
| l9-information-coefficient.json | `summary.ideas[2]` | summary Small ICs are normal. An IC of 0.03 across 185 shares a month is worth having, because breadth multiplies it. | correct | [IC]; [TSTAT] |
| l9-information-coefficient.json | `summary.formula.tex` | summary t = \dfrac{\overline{IC}}{s_{IC}}\sqrt{n} | correct | [IC]; [TSTAT] |
| l9-information-coefficient.json | `summary.formula.note` | summary For $n$ dates that do not overlap; daily dates with a 21-day horizon inflate it about $\sqrt{21}$ times. | correct | [IC]; [TSTAT] |
| l9-information-coefficient.json | `summary.trap` | summary Daily dates against a 21-day return count each month about 21 times: the t statistic jumps from 2.76 to 12.62. | correct | [IC]; [TSTAT] |
| l10-decay.json | `objectives[0]` | objective Measure the IC at several horizons on dates that do not overlap | correct | [DECAY] |
| l10-decay.json | `objectives[1]` | objective Read a signal's decay from its lagged IC and half-life | correct | [DECAY] |
| l10-decay.json | `screens[0].prose` | Two signals on the seeded panel. Against the next 5 days' return, reversal's IC is 0.024 and momentum's is 0.020. Predict what happens when the hor... | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[0].question` | What happens to each signal's IC at 63 days? | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[0].canvas.caption` | 21 and 63 days are hidden: predict first. | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[0].widget.options[0].text` | key option Reversal's falls to about zero; momentum's rises | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[0].widget.options[1].text` | wrong option Both fall: every signal fades with time | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[0].widget.options[1].why` | why You gave both signals one decay. Momentum's planted drift lasts months, so a longer window collects more of it. | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[0].widget.options[2].text` | wrong option Both rise: a longer horizon has more return to predict | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[0].widget.options[2].why` | why That holds only for an edge that persists. Reversal's edge is spent within a week. | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[0].widget.options[3].text` | wrong option Neither changes much | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[0].widget.options[3].why` | why The horizon changes what each IC measures. These two signals live on very different clocks. | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[0].hints[0].text` | hint Reversal bets that last week's overshoot unwinds. How long does an unwinding take? | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[0].hints[1].text` | hint Momentum bets on a drift that persists for months. | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[0].hints[2].text` | hint A fast edge is used up within days; a slow drift keeps adding to longer returns. | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[0].feedback.correct` | feedback Reversal's edge is spent within a week; momentum's keeps accumulating. | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[0].feedback.generic` | feedback Not quite. Think about how long each signal's edge lasts. | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[0].feedback.byKey.both-fall` | feedback You gave both signals one decay. Momentum's planted drift lasts months, so a longer window collects more of it. | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[0].explain.text` | explain Reversal's IC goes 0.020, 0.024, 0.007, −0.014 across the four horizons. Momentum's goes 0.008, 0.020, 0.034, 0.067. Each horizon asks a different ... | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[0].explain.canvas.caption` | explain Mean IC by horizon, dates a horizon apart | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[1].prose` | Now fix the horizon at 5 days and age the signal instead. Use reversal formed $k$ days ago against the next 5 days' return. Drag the slider to add ... | correct | [NUM]; [MC] |
| l10-decay.json | `screens[1].question` | Between which two lags does reversal's IC fall below half its lag-0 value? | correct | [NUM]; [MC] |
| l10-decay.json | `screens[1].widget.options[0].text` | key option Between lag 1 and lag 2 | correct | [NUM]; [MC] |
| l10-decay.json | `screens[1].widget.options[1].text` | wrong option Between lag 0 and lag 1 | correct | [NUM]; [MC] |
| l10-decay.json | `screens[1].widget.options[1].why` | why At lag 1 the IC is 0.018, still above half of 0.0264, which is 0.0132. | correct | [NUM]; [MC] |
| l10-decay.json | `screens[1].widget.options[2].text` | wrong option Between lag 4 and lag 5 | correct | [NUM]; [MC] |
| l10-decay.json | `screens[1].widget.options[2].why` | why By lag 4 the IC is 0.0055, far below half. It crossed the half line much earlier. | correct | [NUM]; [MC] |
| l10-decay.json | `screens[1].widget.options[3].text` | wrong option It never halves | correct | [NUM]; [MC] |
| l10-decay.json | `screens[1].widget.options[3].why` | why Slide out to lag 10: the IC settles near 0.005, a fifth of where it started. | correct | [NUM]; [MC] |
| l10-decay.json | `screens[1].hints[0].text` | hint Half of 0.0264 is 0.0132; the dashed line marks it. | correct | [NUM]; [MC] |
| l10-decay.json | `screens[1].hints[1].text` | hint Compare lag 1 and lag 2 with the dashed line. | correct | [NUM]; [MC] |
| l10-decay.json | `screens[1].hints[2].text` | hint Lag 1 is 0.0180, above the line; lag 2 is 0.0111, below it. | correct | [NUM]; [MC] |
| l10-decay.json | `screens[1].feedback.correct` | feedback Lag 1 is still above half, lag 2 is below. | correct | [NUM]; [MC] |
| l10-decay.json | `screens[1].feedback.generic` | feedback Not quite. Find the first lag whose IC sits under the dashed half line. | correct | [NUM]; [MC] |
| l10-decay.json | `screens[1].explain.text` | explain The IC falls from 0.0264 at lag 0 to 0.0180 at lag 1 and 0.0111 at lag 2. On this panel a reversal signal two days old has lost over half its infor... | correct | [NUM]; [MC] [round 1 fix text] |
| l10-decay.json | `screens[2].prose` | That fall is the signal's **decay**. The panel plants reversal as a price component that keeps 0.8 of itself each day. Its **half-life** is the num... | correct | [REV]; [MC] |
| l10-decay.json | `screens[2].question` | Drag P to the half-life of the planted component. | correct | [REV]; [MC] |
| l10-decay.json | `screens[2].canvas.caption` | k = {{fixed(P.x, 2)}} days: {{fixed(pow(0.8, P.x), 3)}} of the component left | correct | [REV]; [MC] |
| l10-decay.json | `screens[2].widget.wrong[0]` | slip too-soon = "" | correct | [REV]; [MC] |
| l10-decay.json | `screens[2].widget.wrong[1]` | slip too-late = "" | correct | [REV]; [MC] |
| l10-decay.json | `screens[2].hints[0].text` | hint Where does the curve cross the line at 0.5? | correct | [REV]; [MC] |
| l10-decay.json | `screens[2].hints[1].text` | hint Solve $0.8^k = 0.5$ by taking logs of both sides. | correct | [REV]; [MC] |
| l10-decay.json | `screens[2].hints[2].text` | hint $k = \ln 0.5/\ln 0.8 = 3.11$ days. | correct | [REV]; [MC] |
| l10-decay.json | `screens[2].feedback.correct` | feedback $0.8^{3.11} = 0.5$: the component halves in 3.1 days. | correct | [REV]; [MC] |
| l10-decay.json | `screens[2].feedback.generic` | feedback Not quite. Put P where the curve meets the dashed line at 0.5. | correct | [REV]; [MC] |
| l10-decay.json | `screens[2].feedback.byKey.too-soon` | feedback At that point more than half the component is left. Move P right, to where the curve crosses 0.5. | correct | [REV]; [MC] |
| l10-decay.json | `screens[2].feedback.byKey.too-late` | feedback By then less than half is left. Move P left, to the crossing at 0.5. | correct | [REV]; [MC] |
| l10-decay.json | `screens[2].explain.text` | explain $0.8^k = 0.5$ gives $k = \ln 0.5/\ln 0.8 = 3.11$ days: the planted component's half-life. On this seed the measured IC halved sooner, within two da... | correct | [REV]; [MC] [round 1 fix text] |
| l10-decay.json | `screens[3].prose` | Momentum's planted drift keeps 0.995 of itself each day. Same question, much slower decay. | correct | [REV] (concepts A); [NUM] |
| l10-decay.json | `screens[3].question` | What is the drift's half-life in trading days? Give 1 decimal place. | correct | [REV] (concepts A); [NUM] |
| l10-decay.json | `screens[3].widget.answer` | key 138.3 | correct | [REV] (concepts A); [NUM] |
| l10-decay.json | `screens[3].widget.accept` | accept 138.3: $\ln 0.5/\ln 0.995 = 138.28$. | correct | [REV] (concepts A); [NUM] |
| l10-decay.json | `screens[3].widget.wrong[0]` | slip linear = 100 | correct | [REV] (concepts A); [NUM] |
| l10-decay.json | `screens[3].widget.wrong[1]` | slip inverse = 200 | correct | [REV] (concepts A); [NUM] |
| l10-decay.json | `screens[3].hints[0].text` | hint The same equation as before, with 0.995 in place of 0.8. | correct | [REV] (concepts A); [NUM] |
| l10-decay.json | `screens[3].hints[1].text` | hint $0.995^k = 0.5$, so $k = \ln 0.5/\ln 0.995$. | correct | [REV] (concepts A); [NUM] |
| l10-decay.json | `screens[3].hints[2].text` | hint $\ln 0.5 = -0.6931$ and $\ln 0.995 = -0.005013$. | correct | [REV] (concepts A); [NUM] |
| l10-decay.json | `screens[3].feedback.correct` | feedback 138.3 trading days, about six and a half months. | correct | [REV] (concepts A); [NUM] |
| l10-decay.json | `screens[3].feedback.generic` | feedback Not quite. Take logs: $k = \ln 0.5/\ln 0.995$. | correct | [REV] (concepts A); [NUM] |
| l10-decay.json | `screens[3].feedback.byKey.linear` | feedback You took off 0.5% a day in equal steps, $0.5/0.005$. Decay compounds, so it takes longer. | correct | [REV] (concepts A); [NUM] |
| l10-decay.json | `screens[3].feedback.byKey.inverse` | feedback That is $1/0.005$, the mean lifetime of a constant hazard, not the time to halve. | correct | [REV] (concepts A); [NUM] |
| l10-decay.json | `screens[3].explain.text` | explain $\ln 0.5/\ln 0.995 = 138.3$ days, about six and a half months. A momentum signal formed a quarter ago still carries most of its information. On the... | correct | [REV] (concepts A); [NUM] |
| l10-decay.json | `screens[4].prose` | For each horizon $h$, measure the IC against the $h$-day forward return on dates $\max(\text{step}, h)$ rows apart, so no two windows overlap. Refu... | correct | [GRADER] |
| l10-decay.json | `screens[4].question` | Complete `ic_by_horizon(signal, ret, horizons, step)`. | correct | [GRADER] |
| l10-decay.json | `screens[4].canvas.caption` | Reversal on the full panel with `step = 1`: what your function should reproduce at scale. | correct | [GRADER] |
| l10-decay.json | `screens[4].widget.solution` | code model solution: import numpy as np ... | correct | [GRADER] |
| l10-decay.json | `screens[4].widget.how` | how Check runs 8 hidden tests on the 400-day panel: mean IC and t to 4 places, the date counts and the index. It also expects a `ValueError` for a hori... | correct | [GRADER] |
| l10-decay.json | `screens[4].widget.tests` | code 8 hidden tests; the solution passes and the starter fails | correct | [GRADER] |
| l10-decay.json | `screens[4].hints[0].text` | hint Which is larger decides the spacing: the step you asked for, or the horizon. | correct | [GRADER] |
| l10-decay.json | `screens[4].hints[1].text` | hint A 21-day window on dates 5 rows apart overlaps the next four windows. | correct | [GRADER] |
| l10-decay.json | `screens[4].hints[2].text` | hint `raise ValueError("horizon must be at least 1 day")` and `every = max(step, h)`. | correct | [GRADER] |
| l10-decay.json | `screens[4].feedback.correct` | feedback Each horizon now gets its own non-overlapping dates. | correct | [GRADER] |
| l10-decay.json | `screens[4].feedback.generic` | feedback Some tests failed. Space the dates by the larger of `step` and `h`, and raise for a horizon below 1. | correct | [GRADER] |
| l10-decay.json | `screens[4].explain.text` | explain With `every = max(step, h)`, a 21-day horizon on a 5-day step uses dates 21 rows apart, so its t statistic is honest. A horizon longer than the dat... | correct | [GRADER] |
| l10-decay.json | `screens[5].prose` | Your function spaces 63-day dates 63 rows apart. The full panel has 1,260 trading days. | correct | len(range(0, 1260, 63)) = 20 (concepts A); [NUM] |
| l10-decay.json | `screens[5].question` | How many dates 63 rows apart does a 1,260-row panel hold? | correct | len(range(0, 1260, 63)) = 20 (concepts A); [NUM] [round 1 fix text] |
| l10-decay.json | `screens[5].widget.answer` | key 20 | correct | len(range(0, 1260, 63)) = 20 (concepts A); [NUM] |
| l10-decay.json | `screens[5].widget.accept` | accept 20: $1260/63 = 20$ rows of `iloc[::63]`; the last has no 63-day return. | correct | len(range(0, 1260, 63)) = 20 (concepts A); [NUM] [round 1 fix text] |
| l10-decay.json | `screens[5].widget.wrong[0]` | slip all-days = 1197 | correct | len(range(0, 1260, 63)) = 20 (concepts A); [NUM] |
| l10-decay.json | `screens[5].widget.wrong[1]` | slip monthly = 60 | correct | len(range(0, 1260, 63)) = 20 (concepts A); [NUM] |
| l10-decay.json | `screens[5].hints[0].text` | hint Each date uses up 63 days of returns. | correct | len(range(0, 1260, 63)) = 20 (concepts A); [NUM] |
| l10-decay.json | `screens[5].hints[1].text` | hint Divide the days by the horizon. | correct | len(range(0, 1260, 63)) = 20 (concepts A); [NUM] |
| l10-decay.json | `screens[5].hints[2].text` | hint $1260/63 = 20$. | correct | len(range(0, 1260, 63)) = 20 (concepts A); [NUM] |
| l10-decay.json | `screens[5].feedback.correct` | feedback 20 dates, 19 with a full 63-day return; momentum gets 15 of them. | correct | len(range(0, 1260, 63)) = 20 (concepts A); [NUM] [round 1 fix text] |
| l10-decay.json | `screens[5].feedback.generic` | feedback Not quite. Each date needs its own 63 days, with no sharing. | correct | len(range(0, 1260, 63)) = 20 (concepts A); [NUM] |
| l10-decay.json | `screens[5].feedback.byKey.all-days` | feedback You counted every day that has a 63-day return. Those windows overlap; non-overlapping ones are 63 days apart. | correct | len(range(0, 1260, 63)) = 20 (concepts A); [NUM] |
| l10-decay.json | `screens[5].feedback.byKey.monthly` | feedback That is the number of 21-day windows. A 63-day window takes three of them. | correct | len(range(0, 1260, 63)) = 20 (concepts A); [NUM] |
| l10-decay.json | `screens[5].explain.text` | explain $1260/63 = 20$ dates, and the last has no full 63-day return, so at most 19 carry an IC. Momentum gets 15, because its signal needs 220 days of his... | correct | len(range(0, 1260, 63)) = 20 (concepts A); [NUM] [round 1 fix text] |
| l10-decay.json | `screens[6].prose` | Now the lagged IC. Shift the signal down $k$ rows, so the row for date $t$ holds the signal formed $k$ days earlier. Measure it against the same `f... | correct | [GRADER] |
| l10-decay.json | `screens[6].question` | Complete `lagged_ic(signal, fwd, lags)`. | correct | [GRADER] |
| l10-decay.json | `screens[6].widget.solution` | code model solution: import pandas as pd ... | correct | [GRADER] |
| l10-decay.json | `screens[6].widget.how` | how Check runs 5 hidden tests. On the hand frames the signal is tomorrow's return order, so lag 1 must give exactly 1.0. Reversal on the 400-day panel ... | correct | [GRADER] |
| l10-decay.json | `screens[6].widget.tests` | code 5 hidden tests; the solution passes and the starter fails | correct | [GRADER] |
| l10-decay.json | `screens[6].hints[0].text` | hint `shift(k)` moves every row down by `k`. | correct | [GRADER] |
| l10-decay.json | `screens[6].hints[1].text` | hint After `shift(1)`, row $t$ holds what row $t - 1$ held: the older signal. | correct | [GRADER] |
| l10-decay.json | `screens[6].hints[2].text` | hint `old = signal.shift(k)`. `shift(-k)` would move the future up instead. | correct | [GRADER] |
| l10-decay.json | `screens[6].feedback.correct` | feedback Lag 1 lines yesterday's signal up with today's forward return. | correct | [GRADER] |
| l10-decay.json | `screens[6].feedback.generic` | feedback Some tests failed. Move the signal down by `k` rows with `shift(k)`; a negative shift looks ahead. | correct | [GRADER] |
| l10-decay.json | `screens[6].explain.text` | explain `shift(k)` puts on row $t$ the signal from $k$ rows earlier, which is what an old signal is. `shift(-k)` would use a signal from the future, and on... | correct | [GRADER] |
| l10-decay.json | `screens[7].prose` | Momentum's IC grows with the horizon: 0.0081 at 1 day, 0.0200 at 5, 0.0341 at 21 and 0.0672 at 63. A colleague concludes the signal is strongest at... | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[7].question` | What does the rising IC really show? | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[7].widget.options[0].text` | key option The same small daily edge, added up: IC divided by $\sqrt h$ is about 0.008 at every horizon | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[7].widget.options[1].text` | wrong option The signal gets stronger with time, so rebalance quarterly | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[7].widget.options[1].why` | why You compared ICs across horizons as if they measured one thing. A steady drift adds up over $h$ days while noise grows like $\sqrt h$. | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[7].widget.options[2].text` | wrong option Longer horizons are better for every signal | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[7].widget.options[2].why` | why Reversal's IC falls from 0.024 at 5 days to −0.014 at 63. A rising IC belongs to a persistent edge. | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[7].widget.options[3].text` | wrong option The 63-day IC has the strongest evidence | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[7].widget.options[3].why` | why Its t is 2.69 on 15 dates, below the 1-day t of 3.07 on 1,039 dates. | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[7].hints[0].text` | hint A drift of $\mu$ a day adds up to $h\mu$ over $h$ days. How does the noise grow? | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[7].hints[1].text` | hint Noise grows like $\sqrt h$, so the ratio of drift to noise grows like $\sqrt h$. | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[7].hints[2].text` | hint Divide each IC by $\sqrt h$: 0.0081, 0.0089, 0.0074, 0.0085. | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[7].feedback.correct` | feedback The edge per unit of time is flat; only its total grows. | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[7].feedback.generic` | feedback Not quite. Divide each IC by the square root of its horizon and compare. | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[7].feedback.byKey.stronger` | feedback You compared ICs across horizons as if they measured one thing. A steady drift adds up over $h$ days while noise grows like $\sqrt h$. | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[7].explain.text` | explain Divide each IC by $\sqrt h$: 0.0081, 0.0089, 0.0074, 0.0085. The edge per unit of time is flat, so no horizon is stronger. What changes with the ho... | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[7].explain.canvas.caption` | explain IC divided by $\sqrt h$: flat near 0.008 | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[8].prose` | Measure $IC_h$ on dates $h$ apart. If the edge persists, $IC_h \approx IC_1\sqrt h$, so a book rebalanced every $h$ days gathers $$IC_h\sqrt{\tfrac... | correct | [DECAY] |
| l10-decay.json | `screens[8].question` | Reversal's IC at 1 day is 0.0202. If its edge persisted, what would the rule predict at 5 days? | correct | [DECAY] |
| l10-decay.json | `screens[8].widget.options[0].text` | key option $0.0202\sqrt5 = 0.045$ | correct | [DECAY] |
| l10-decay.json | `screens[8].widget.options[1].text` | wrong option $0.0202 \times 5 = 0.101$ | correct | [DECAY] |
| l10-decay.json | `screens[8].widget.options[1].why` | why The drift adds up five times, but the noise grows too, by $\sqrt5$. The IC grows by $\sqrt5$, not 5. | correct | [DECAY] |
| l10-decay.json | `screens[8].widget.options[2].text` | wrong option $0.0202$, unchanged | correct | [DECAY] |
| l10-decay.json | `screens[8].widget.options[2].why` | why Unchanged would mean the extra four days add nothing, which is decay, not persistence. | correct | [DECAY] |
| l10-decay.json | `screens[8].widget.options[3].text` | wrong option $0.0202/\sqrt5 = 0.009$ | correct | [DECAY] |
| l10-decay.json | `screens[8].widget.options[3].why` | why Dividing by $\sqrt h$ takes us from the IC at $h$ days back to one day, the other way round. | correct | [DECAY] |
| l10-decay.json | `screens[8].feedback.correct` | feedback A persistent edge would give 0.045 at 5 days. | correct | [DECAY] |
| l10-decay.json | `screens[8].feedback.generic` | feedback Not quite. A persistent edge multiplies the 1-day IC by $\sqrt h$. | correct | [DECAY] |
| l10-decay.json | `screens[8].explain.text` | explain $0.0202 \times \sqrt5 = 0.045$ if the edge persisted. The measured 5-day IC is 0.0242, about half that. That shortfall is decay, seen at a single h... | correct | [DECAY] |
| l10-decay.json | `screens[9].prose` | A desk trades reversal across 200 shares. Its IC is 0.0202 at 1 day, 0.0242 at 5 and 0.0069 at 21, and on this panel it halves within two days. Eve... | correct | [DECAY]; [NUM]; [MC] [round 1 fix text] |
| l10-decay.json | `screens[9].question` | Which rebalancing should the desk test first? | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[9].widget.options[0].text` | key option Daily and weekly, compared after costs: daily gathers more information, weekly trades a fifth as often | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[9].widget.options[1].text` | wrong option Monthly, because it trades least | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[9].widget.options[1].why` | why Monthly holds reversal three weeks after its edge has gone: its 21-day IC is 0.007. | imprecise | finding 3: figure of seed 2310 given as the rule; on fresh seeds the 21-day IC is 0.0192 and the information a year 0.07 monthly against 0.20 weekly and 0.30 daily (concepts B); the key holds |
| l10-decay.json | `screens[9].widget.options[2].text` | wrong option Quarterly, since longer horizons have larger ICs | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[9].widget.options[2].why` | why That is momentum's pattern. Reversal's 63-day IC is below zero. | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[9].widget.options[3].text` | wrong option Daily only: the information a year is all that matters | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[9].widget.options[3].why` | why Information before costs is not money. Daily trading of a fast signal can spend its whole edge. | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[9].hints[0].text` | hint The last column is the information gathered in a year, before costs. | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[9].hints[1].text` | hint Daily gathers about twice the weekly figure, with five times the trading. | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[9].hints[2].text` | hint Costs decide between daily and weekly; monthly has almost nothing left. | imprecise | finding 3: figure of seed 2310 given as the rule; on fresh seeds the 21-day IC is 0.0192 and the information a year 0.07 monthly against 0.20 weekly and 0.30 daily (concepts B); the key holds |
| l10-decay.json | `screens[9].feedback.correct` | feedback The decision between daily and weekly turns on costs. | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[9].feedback.generic` | feedback Not quite. Compare the information a year with how often each choice trades. | correct | [DECAY]; [NUM]; [MC] |
| l10-decay.json | `screens[9].feedback.byKey.monthly` | feedback Monthly holds reversal three weeks after its edge has gone: its 21-day IC is 0.007. | imprecise | finding 3: figure of seed 2310 given as the rule; on fresh seeds the 21-day IC is 0.0192 and the information a year 0.07 monthly against 0.20 weekly and 0.30 daily (concepts B); the key holds |
| l10-decay.json | `screens[9].explain.text` | explain Information a year is about $IC_h\sqrt{252/h}$: 0.32 daily, 0.17 weekly and 0.02 monthly. Daily trades five times as often as weekly, so costs deci... | imprecise | finding 3: figure of seed 2310 given as the rule; on fresh seeds the 21-day IC is 0.0192 and the information a year 0.07 monthly against 0.20 weekly and 0.30 daily (concepts B); the key holds |
| l10-decay.json | `quiz[0].prose` | A signal's information keeps 0.9 of itself each day. | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[0].question` | What is its half-life in days? Give 2 decimal places. | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[0].widget.answer` | key 6.58 | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[0].widget.accept` | accept 6.58: $\ln 0.5/\ln 0.9 = 6.579$. | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[0].widget.wrong[0]` | slip linear = 5 | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[0].widget.wrong[1]` | slip inverse = 10 | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[0].feedback.correct` | feedback $\ln 0.5/\ln 0.9 = 6.58$ days. | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[0].feedback.generic` | feedback Not quite. Solve $0.9^k = 0.5$ with logs. | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[0].feedback.byKey.linear` | feedback You took 10% off in equal steps, $0.5/0.1$. Decay compounds, so it takes longer. | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[0].feedback.byKey.inverse` | feedback That is $1/0.1$, not the time to halve. | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[0].explain.text` | explain $0.9^k = 0.5$ gives $k = \ln 0.5/\ln 0.9 = -0.693/-0.105 = 6.58$. A week and a bit: this signal would suit weekly rebalancing better than monthly. | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[1].prose` | A colleague calls `ic_by_horizon(sig, ret, [0, 5, 21], 5)`. | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[1].question` | What should happen? | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[1].widget.options[0].text` | key option A `ValueError`: horizon 0 is today's return, which the signal may already contain | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[1].widget.options[1].text` | wrong option A NaN row for horizon 0, then the other horizons | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[1].widget.options[1].why` | why A NaN would hide the mistake in a table. Asking for horizon 0 is a bug in the study, so the function stops. | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[1].widget.options[2].text` | wrong option Horizon 0 is treated as 1 | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[1].widget.options[2].why` | why Quietly changing the question hides the error. The caller should fix the call. | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[1].widget.options[3].text` | wrong option A normal row: today's return is a fair target | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[1].widget.options[3].why` | why A signal formed at today's close includes today's return. Predicting it is look-ahead. | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[1].feedback.correct` | feedback Horizon 0 is refused. | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[1].feedback.generic` | feedback Not quite. Ask what the return at horizon 0 is. | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[1].explain.text` | explain A forward return starts the day after the signal. Horizon 0 would correlate the signal with a return it already contains, so the IC would be inflat... | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[2].prose` | A signal's 1-day IC is 0.01, and its edge persists for months. | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[2].question` | What IC do you expect at a 16-day horizon? | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[2].widget.answer` | key 0.04 | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[2].widget.accept` | accept 0.04: $0.01\sqrt{16}$. | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[2].widget.wrong[0]` | slip times = 0.16 | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[2].widget.wrong[1]` | slip same = 0.01 | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[2].feedback.correct` | feedback $0.01 \times \sqrt{16} = 0.04$. | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[2].feedback.generic` | feedback Not quite. A persistent edge grows the IC like the square root of the horizon. | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[2].feedback.byKey.times` | feedback You multiplied by 16. The noise grows too, so the IC grows by $\sqrt{16} = 4$. | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[2].feedback.byKey.same` | feedback A persistent edge keeps adding to longer returns, so the IC grows. | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[2].explain.text` | explain Over 16 days the drift adds up 16 times and the noise grows 4 times. Their ratio grows 4 times, so the IC is $4 \times 0.01 = 0.04$. The informatio... | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[3].prose` | On a panel of 400 days, a colleague asks for the IC at a 500-day horizon. | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[3].question` | What does `ic_by_horizon` report for that horizon? | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[3].widget.options[0].text` | key option No dates: n is 0 and the mean IC is NaN | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[3].widget.options[1].text` | wrong option A mean IC of 0 | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[3].widget.options[1].why` | why Zero would read as a measured, useless signal. Nothing was measured at all. | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[3].widget.options[2].text` | wrong option The IC on the last available date | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[3].widget.options[2].why` | why No date has a full 500-day return, so there is no IC to report. | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[3].widget.options[3].text` | wrong option It crashes | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[3].widget.options[3].why` | why The function handles it: the horizon simply has no dates. | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[3].feedback.correct` | feedback No date has a full 500-day return. | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[3].feedback.generic` | feedback Not quite. Ask how many dates have a complete forward window. | correct | [DECAY] (concepts A) |
| l10-decay.json | `quiz[3].explain.text` | explain Every forward return of 500 days runs off the end of a 400-day panel, so all are NaN. The IC series is empty, n is 0, and the summary's mean is NaN... | correct | [DECAY] (concepts A) |
| l10-decay.json | `summary.ideas[0]` | summary The IC at horizon $h$ asks how well today's signal predicts the next $h$ days; the lagged IC asks how well an old signal predicts the next period. | correct | [DECAY] |
| l10-decay.json | `summary.ideas[1]` | summary A persistent edge makes $IC_h$ grow like $\sqrt h$, and a decaying one makes it peak and fall. Compare $IC_h/\sqrt h$, not $IC_h$. | correct | [DECAY] |
| l10-decay.json | `summary.ideas[2]` | summary A component that keeps $\phi$ of itself each day has half-life $\ln 0.5/\ln\phi$: 3.1 days for reversal's, 138 for momentum's drift. | correct | [DECAY] |
| l10-decay.json | `summary.formula.tex` | summary k_{1/2} = \dfrac{\ln 0.5}{\ln \phi} | correct | [DECAY] |
| l10-decay.json | `summary.formula.note` | summary $\phi = 0.995$ gives 138 days; $\phi = 0.8$ gives 3.1. | correct | [DECAY] |
| l10-decay.json | `summary.trap` | summary A rising IC with horizon is a persistent edge adding up, not a stronger signal: momentum's $IC_h/\sqrt h$ stays near 0.008. | correct | [DECAY] |
| l11-quintiles.json | `objectives[0]` | objective Sort stocks into quintiles on each date and compare their returns | correct | [SORT] |
| l11-quintiles.json | `objectives[1]` | objective Report the top-minus-bottom spread with its Sharpe and a monotonicity check | correct | [SORT] |
| l11-quintiles.json | `screens[0].prose` | Every fifth trading day we sort the shares into five equal groups by reversal, and hold each group, equally weighted, for the next five days. That ... | correct | [SORT]; [NUM]; [MC] |
| l11-quintiles.json | `screens[0].question` | Which shape do you expect for the five average returns? | correct | [SORT]; [NUM]; [MC] |
| l11-quintiles.json | `screens[0].canvas.caption` | Q1 holds the lowest fifth of the signal, Q5 the highest. Predict before the bars fill. | correct | [SORT]; [NUM]; [MC] |
| l11-quintiles.json | `screens[0].widget.options[0].text` | key option A staircase rising from Q1 to Q5 | correct | [SORT]; [NUM]; [MC] |
| l11-quintiles.json | `screens[0].widget.options[1].text` | wrong option Flat: an IC of 0.024 is too weak to show in groups | correct | [SORT]; [NUM]; [MC] |
| l11-quintiles.json | `screens[0].widget.options[1].why` | why You expected a small IC to vanish. Averaging about 40 shares per group cancels much of the noise, so a small edge shows. | correct | [SORT]; [NUM]; [MC] |
| l11-quintiles.json | `screens[0].widget.options[2].text` | wrong option Highest in the middle group | correct | [SORT]; [NUM]; [MC] |
| l11-quintiles.json | `screens[0].widget.options[2].why` | why Nothing in a ranking favours the middle. A signal that works pushes returns up with the rank. | correct | [SORT]; [NUM]; [MC] |
| l11-quintiles.json | `screens[0].widget.options[3].text` | wrong option Falling from Q1 to Q5 | correct | [SORT]; [NUM]; [MC] |
| l11-quintiles.json | `screens[0].widget.options[3].why` | why That would be a negative IC. Reversal's weekly IC is 0.024, so higher signals should earn more. | correct | [SORT]; [NUM]; [MC] |
| l11-quintiles.json | `screens[0].hints[0].text` | hint Reversal's IC at five days is positive. What does that say about high-signal shares? | correct | [SORT]; [NUM]; [MC] |
| l11-quintiles.json | `screens[0].hints[1].text` | hint A positive IC means higher signal ranks tend to come with higher returns. | correct | [SORT]; [NUM]; [MC] |
| l11-quintiles.json | `screens[0].hints[2].text` | hint Each step up the signal should buy a little more return. | correct | [SORT]; [NUM]; [MC] |
| l11-quintiles.json | `screens[0].feedback.correct` | feedback A staircase: each fifth up the signal earns a little more. | correct | [SORT]; [NUM]; [MC] |
| l11-quintiles.json | `screens[0].feedback.generic` | feedback Not quite. A positive IC says higher signals tend to come with higher returns. | correct | [SORT]; [NUM]; [MC] |
| l11-quintiles.json | `screens[0].feedback.byKey.flat` | feedback You expected a small IC to vanish. Averaging about 40 shares per group cancels much of the noise, so a small edge shows. | correct | [SORT]; [NUM]; [MC] |
| l11-quintiles.json | `screens[0].explain.text` | explain Q1 to Q5 earn 0.11%, 0.16%, 0.21%, 0.31% and 0.33% over five days: a staircase. Each fifth up the signal buys a little more return. The top minus t... | correct | [SORT]; [NUM]; [MC] |
| l11-quintiles.json | `screens[0].explain.canvas.caption` | explain Reversal, 250 weeks: mean 5-day return by group | correct | [SORT]; [NUM]; [MC] |
| l11-quintiles.json | `screens[1].prose` | Those five groups are **quintiles**. Each card is one share's signal on one date. Sort the ten into quintiles of two: Q1 takes the two lowest signa... | correct | [SORT] (ranks of the ten cards) |
| l11-quintiles.json | `screens[1].question` | Drag each share into its quintile. | correct | [SORT] (ranks of the ten cards) |
| l11-quintiles.json | `screens[1].widget.answer` | key {"Q1": ["S04", "S07"], "Q2": ["S02", "S10"], "Q3": ["S08", "S05"], "Q4": ["S03", "S06"], "Q5": ["S09", "S01"]} | correct | [SORT] (ranks of the ten cards) |
| l11-quintiles.json | `screens[1].hints[0].text` | hint Order the ten signals from lowest to highest first. | correct | [SORT] (ranks of the ten cards) |
| l11-quintiles.json | `screens[1].hints[1].text` | hint The two lowest are −0.33 and −0.21. | correct | [SORT] (ranks of the ten cards) |
| l11-quintiles.json | `screens[1].hints[2].text` | hint Lowest to highest: −0.33, −0.21, −0.10, −0.05, +0.01, +0.08, +0.15, +0.27, +0.36, +0.42. Two per quintile. | correct | [SORT] (ranks of the ten cards) |
| l11-quintiles.json | `screens[1].feedback.correct` | feedback Two shares per quintile, in signal order. | correct | [SORT] (ranks of the ten cards) |
| l11-quintiles.json | `screens[1].feedback.generic` | feedback Not quite. Order all ten signals, then take them two at a time from the bottom. | correct | [SORT] (ranks of the ten cards) |
| l11-quintiles.json | `screens[1].feedback.byKey.S08` | feedback +0.01 is the fifth lowest signal, so it shares Q3 with +0.08. | correct | [SORT] (ranks of the ten cards) |
| l11-quintiles.json | `screens[1].feedback.byKey.S10` | feedback −0.05 is the fourth lowest: Q2, with −0.10. | correct | [SORT] (ranks of the ten cards) |
| l11-quintiles.json | `screens[1].feedback.byKey.S05` | feedback +0.08 is the sixth lowest: Q3, with +0.01. | correct | [SORT] (ranks of the ten cards) |
| l11-quintiles.json | `screens[1].feedback.byKey.S03` | feedback +0.15 is the seventh lowest: Q4, with +0.27. | correct | [SORT] (ranks of the ten cards) |
| l11-quintiles.json | `screens[1].explain.text` | explain From the bottom: −0.33 and −0.21 in Q1, −0.10 and −0.05 in Q2, +0.01 and +0.08 in Q3, +0.15 and +0.27 in Q4, +0.36 and +0.42 in Q5. Their next-week... | correct | [SORT] (ranks of the ten cards) |
| l11-quintiles.json | `screens[2].prose` | Now momentum, sorted on the 47 monthly dates and held for 21 days. The line adds up the top quintile's return minus the bottom's, one month at a ti... | correct | [NUM]; Sharpe = mean/sd*sqrt(12) (concepts A) |
| l11-quintiles.json | `screens[2].question` | In how many of the 47 months did the top quintile beat the bottom? | correct | [NUM]; Sharpe = mean/sd*sqrt(12) (concepts A) |
| l11-quintiles.json | `screens[2].widget.answer` | key 34 | correct | [NUM]; Sharpe = mean/sd*sqrt(12) (concepts A) |
| l11-quintiles.json | `screens[2].widget.accept` | accept 34: the line rises in 34 months and falls in 13. | correct | [NUM]; Sharpe = mean/sd*sqrt(12) (concepts A) |
| l11-quintiles.json | `screens[2].widget.wrong[0]` | slip losing = 13 | correct | [NUM]; Sharpe = mean/sd*sqrt(12) (concepts A) |
| l11-quintiles.json | `screens[2].widget.wrong[1]` | slip all = 47 | correct | [NUM]; Sharpe = mean/sd*sqrt(12) (concepts A) |
| l11-quintiles.json | `screens[2].hints[0].text` | hint A month where Q5 beat Q1 makes the line rise. | correct | [NUM]; Sharpe = mean/sd*sqrt(12) (concepts A) |
| l11-quintiles.json | `screens[2].hints[1].text` | hint Count the falls instead: they are fewer. | correct | [NUM]; Sharpe = mean/sd*sqrt(12) (concepts A) |
| l11-quintiles.json | `screens[2].hints[2].text` | hint The line falls in 13 of the 47 months. | correct | [NUM]; Sharpe = mean/sd*sqrt(12) (concepts A) |
| l11-quintiles.json | `screens[2].feedback.correct` | feedback Q5 beat Q1 in 34 of the 47 months. | correct | [NUM]; Sharpe = mean/sd*sqrt(12) (concepts A) |
| l11-quintiles.json | `screens[2].feedback.generic` | feedback Not quite. Count the months where the line rises. | correct | [NUM]; Sharpe = mean/sd*sqrt(12) (concepts A) |
| l11-quintiles.json | `screens[2].feedback.byKey.losing` | feedback You counted the months where the line falls. The question asks for the rises. | correct | [NUM]; Sharpe = mean/sd*sqrt(12) (concepts A) |
| l11-quintiles.json | `screens[2].feedback.byKey.all` | feedback The line falls in some months. Show all 47 and look for the dips. | correct | [NUM]; Sharpe = mean/sd*sqrt(12) (concepts A) |
| l11-quintiles.json | `screens[2].explain.text` | explain Q5 beat Q1 in 34 of 47 months, and the monthly spreads sum to 48% over four years. The spread averaged 1.02% a month with an sd of 2.09%. That give... | correct | [NUM]; Sharpe = mean/sd*sqrt(12) (concepts A) |
| l11-quintiles.json | `screens[3].prose` | On each date, rank the shares that have both values, $r = 1$ to $n$ with ties averaged. Share $i$ goes in bucket $\lceil q\,r_i/n \rceil$. Average ... | correct | [GRADER] |
| l11-quintiles.json | `screens[3].question` | Complete `quantile_returns(signal, fwd, q=5)`. | correct | [GRADER] |
| l11-quintiles.json | `screens[3].widget.solution` | code model solution: import numpy as np ... | correct | [GRADER] |
| l11-quintiles.json | `screens[3].widget.how` | how Check runs 8 hidden tests: the ten-share date, a second date with only four shares (skipped) and a tie at a cut point. Reversal on a small seeded p... | correct | [GRADER] [round 1 fix text] |
| l11-quintiles.json | `screens[3].widget.tests` | code 8 hidden tests; the solution passes and the starter fails | correct | [GRADER] [round 1 fix text] |
| l11-quintiles.json | `screens[3].widget.mutants[0]` | mutant a date with exactly q shares skipped: first fails test 8 | correct | [GRADER] [round 1 fix text] |
| l11-quintiles.json | `screens[3].hints[0].text` | hint `r.mul(q)` multiplies every rank by `q`; dividing by `n` must happen row by row. | correct | [GRADER] |
| l11-quintiles.json | `screens[3].hints[1].text` | hint `.div(n, axis=0)` divides each row by its own count; `np.ceil` rounds up. | correct | [GRADER] |
| l11-quintiles.json | `screens[3].hints[2].text` | hint `bucket = np.ceil(r.mul(q).div(n, axis=0))` and `return qr[n >= q]`. | correct | [GRADER] |
| l11-quintiles.json | `screens[3].feedback.correct` | feedback Each date is cut by its own ranks. | correct | [GRADER] |
| l11-quintiles.json | `screens[3].feedback.generic` | feedback Some tests failed. Divide each row's ranks by that row's count, round up, and keep dates with at least `q` shares. | correct | [GRADER] |
| l11-quintiles.json | `screens[3].explain.text` | explain `div(n, axis=0)` scales each date by its own share count, so a 23-share date and a 190-share date both fill five buckets. `fwd.where(bucket == k)` ... | correct | [GRADER] |
| l11-quintiles.json | `screens[4].prose` | On another date S08 and S10 both have a signal of −0.05. Tied shares share the average of their ranks, here 4 and 5, so each gets 4.5. | correct | [SORT] (ceil(q r / n) with average ranks, concepts A) |
| l11-quintiles.json | `screens[4].question` | How many shares land in Q3 by $\lceil 5r/10 \rceil$? | correct | [SORT] (ceil(q r / n) with average ranks, concepts A) |
| l11-quintiles.json | `screens[4].widget.answer` | key 3 | correct | [SORT] (ceil(q r / n) with average ranks, concepts A) |
| l11-quintiles.json | `screens[4].widget.accept` | accept 3: S08 and S10 at $\lceil 2.25 \rceil = 3$, and S05 at $\lceil 3 \rceil = 3$. | correct | [SORT] (ceil(q r / n) with average ranks, concepts A) |
| l11-quintiles.json | `screens[4].widget.wrong[0]` | slip split = 2 | correct | [SORT] (ceil(q r / n) with average ranks, concepts A) |
| l11-quintiles.json | `screens[4].widget.wrong[1]` | slip one = 1 | correct | [SORT] (ceil(q r / n) with average ranks, concepts A) |
| l11-quintiles.json | `screens[4].hints[0].text` | hint Work out $\lceil 5r/10 \rceil$ for ranks 4.5 and 6. | correct | [SORT] (ceil(q r / n) with average ranks, concepts A) |
| l11-quintiles.json | `screens[4].hints[1].text` | hint $5 \times 4.5/10 = 2.25$, which rounds up to 3. | correct | [SORT] (ceil(q r / n) with average ranks, concepts A) |
| l11-quintiles.json | `screens[4].hints[2].text` | hint S08, S10 and S05 all land in Q3; only S02 is left in Q2. | correct | [SORT] (ceil(q r / n) with average ranks, concepts A) |
| l11-quintiles.json | `screens[4].feedback.correct` | feedback Three shares in Q3, and one in Q2. | correct | [SORT] (ceil(q r / n) with average ranks, concepts A) |
| l11-quintiles.json | `screens[4].feedback.generic` | feedback Not quite. Compute the bucket for each rank, including the two tied at 4.5. | correct | [SORT] (ceil(q r / n) with average ranks, concepts A) |
| l11-quintiles.json | `screens[4].feedback.byKey.split` | feedback You split the tie, one share each side of the cut. Tied shares share a rank, so they share a bucket. | correct | [SORT] (ceil(q r / n) with average ranks, concepts A) |
| l11-quintiles.json | `screens[4].feedback.byKey.one` | feedback S08 and S10, tied at rank 4.5, are in Q3 too: $\lceil 2.25 \rceil = 3$, and S05 makes three. | correct | [SORT] (ceil(q r / n) with average ranks, concepts A) |
| l11-quintiles.json | `screens[4].explain.text` | explain S08 and S10 get rank 4.5, and $\lceil 5 \times 4.5/10 \rceil = \lceil 2.25 \rceil = 3$. With S05 at rank 6 that makes three shares in Q3 and one in... | correct | [SORT] (ceil(q r / n) with average ranks, concepts A) |
| l11-quintiles.json | `screens[5].prose` | Momentum's quintiles over the 47 months, each held for 21 days. | correct | [NUM]; [MC] |
| l11-quintiles.json | `screens[5].question` | What does this chart say about momentum on this panel? | correct | [NUM]; [MC] |
| l11-quintiles.json | `screens[5].widget.options[0].text` | key option The ends separate clearly, Q5 well above Q1, while the middle three are noise | correct | [NUM]; [MC] |
| l11-quintiles.json | `screens[5].widget.options[1].text` | wrong option Momentum fails, because the bars are not a staircase | correct | [NUM]; [MC] |
| l11-quintiles.json | `screens[5].widget.options[1].why` | why You asked every step to rise. Q5 beats Q1 by 1.02% a month, in 34 of 47 months: the ends work. | correct | [NUM]; [MC] |
| l11-quintiles.json | `screens[5].widget.options[2].text` | wrong option Q2 is the best long portfolio after Q5 | correct | [NUM]; [MC] |
| l11-quintiles.json | `screens[5].widget.options[2].why` | why Q2 is one of five noisy averages over 47 months. Its lead over Q3 is smaller than the noise. | correct | [NUM]; [MC] |
| l11-quintiles.json | `screens[5].widget.options[3].text` | wrong option The signal reverses in the middle | correct | [NUM]; [MC] |
| l11-quintiles.json | `screens[5].widget.options[3].why` | why A reversal would show up at the ends too. The middle bars wobble around a rising trend. | correct | [NUM]; [MC] |
| l11-quintiles.json | `screens[5].hints[0].text` | hint Compare the two end bars first. | correct | [NUM]; [MC] |
| l11-quintiles.json | `screens[5].hints[1].text` | hint Q1 earns 0.53% and Q5 1.55%; the middle three sit between 0.87% and 1.19%. | correct | [NUM]; [MC] |
| l11-quintiles.json | `screens[5].hints[2].text` | hint The gaps between neighbouring middle bars are smaller than their noise over 47 months. | correct | [NUM]; [MC] |
| l11-quintiles.json | `screens[5].feedback.correct` | feedback The spread is real; the middle order is noise. | correct | [NUM]; [MC] |
| l11-quintiles.json | `screens[5].feedback.generic` | feedback Not quite. Look at the two ends, then ask how noisy each middle bar is. | correct | [NUM]; [MC] |
| l11-quintiles.json | `screens[5].feedback.byKey.fails` | feedback You asked every step to rise. Q5 beats Q1 by 1.02% a month, in 34 of 47 months: the ends work. | correct | [NUM]; [MC] |
| l11-quintiles.json | `screens[5].explain.text` | explain Each bar averages 47 months of about 37 shares, so neighbouring middle bars differ by less than their noise. The spread between the ends is steady:... | correct | [NUM]; [MC] |
| l11-quintiles.json | `screens[6].prose` | The research note reports the spread: the top bucket's return minus the bottom's, date by date. Return its mean, sample sd, annualised Sharpe, and ... | correct | [GRADER]; [NUM]; [MC] |
| l11-quintiles.json | `screens[6].question` | Complete `spread_stats(qr, periods_per_year=12)`. | correct | [GRADER]; [NUM]; [MC] |
| l11-quintiles.json | `screens[6].widget.solution` | code model solution: import numpy as np ... | correct | [GRADER]; [NUM]; [MC] |
| l11-quintiles.json | `screens[6].widget.how` | how Check runs 6 hidden tests: a bumpy table whose spread is large but whose Q2 sits below Q1, and a steady staircase with weekly periods. It also chec... | correct | [GRADER]; [NUM]; [MC] [round 1 fix text] |
| l11-quintiles.json | `screens[6].widget.tests` | code 6 hidden tests; the solution passes and the starter fails | correct | [GRADER]; [NUM]; [MC] [round 1 fix text] |
| l11-quintiles.json | `screens[6].widget.mutants[0]` | mutant a flat step counted as a rise: first fails test 6 | correct | [GRADER]; [NUM]; [MC] [round 1 fix text] |
| l11-quintiles.json | `screens[6].hints[0].text` | hint The Sharpe uses `s`, the spread series; the flag uses `m`, the bucket means. | correct | [GRADER]; [NUM]; [MC] |
| l11-quintiles.json | `screens[6].hints[1].text` | hint `m.diff()` gives each step between neighbouring buckets; the first step is NaN. | correct | [GRADER]; [NUM]; [MC] |
| l11-quintiles.json | `screens[6].hints[2].text` | hint `round(float(s.mean() / s.std(ddof=1) * np.sqrt(periods_per_year)), 4)` and `bool((m.diff().dropna() > 0).all())`. | correct | [GRADER]; [NUM]; [MC] |
| l11-quintiles.json | `screens[6].feedback.correct` | feedback Momentum's spread: Sharpe 1.69, monotone False. | correct | [GRADER]; [NUM]; [MC] |
| l11-quintiles.json | `screens[6].feedback.generic` | feedback Some tests failed. Annualise mean over sd with `np.sqrt(periods_per_year)`, and test every step of the bucket means. | correct | [GRADER]; [NUM]; [MC] |
| l11-quintiles.json | `screens[6].explain.text` | explain Momentum's quintile spread has mean 1.02% a month, sd 2.09%, Sharpe 1.69 and monotone False. Deciles widen the spread to 1.13% but raise its sd to ... | correct | [GRADER]; [NUM]; [MC] |
| l11-quintiles.json | `screens[7].prose` | A colleague finds the quintile cut points once, from every momentum value in all 47 months, and applies them on each date. The spread's Sharpe come... | correct | [SORT] (breakpoints must come from each date); [NUM]; [MC] |
| l11-quintiles.json | `screens[7].question` | What went wrong? | correct | [SORT] (breakpoints must come from each date); [NUM]; [MC] |
| l11-quintiles.json | `screens[7].widget.options[0].text` | key option The cut points use values from later dates, and the top bucket swings from 14 to 83 shares | correct | [SORT] (breakpoints must come from each date); [NUM]; [MC] |
| l11-quintiles.json | `screens[7].widget.options[1].text` | wrong option Nothing: fixed cut points are more stable than cut points per date | correct | [SORT] (breakpoints must come from each date); [NUM]; [MC] |
| l11-quintiles.json | `screens[7].widget.options[1].why` | why You read stable cut points as stable buckets. When the whole market rallies, most shares clear a fixed cut and the top bucket fills. | correct | [SORT] (breakpoints must come from each date); [NUM]; [MC] |
| l11-quintiles.json | `screens[7].widget.options[2].text` | wrong option The colleague should keep the first month's quintiles for all 47 months | correct | [SORT] (breakpoints must come from each date); [NUM]; [MC] |
| l11-quintiles.json | `screens[7].widget.options[2].why` | why That never rebalances. After a few months the buckets no longer reflect the signal at all. | correct | [SORT] (breakpoints must come from each date); [NUM]; [MC] |
| l11-quintiles.json | `screens[7].widget.options[3].text` | wrong option The per-date version must be overfitted, since its Sharpe is higher | correct | [SORT] (breakpoints must come from each date); [NUM]; [MC] |
| l11-quintiles.json | `screens[7].widget.options[3].why` | why The per-date cut points use only that date's signals. Nothing was fitted. | correct | [SORT] (breakpoints must come from each date); [NUM]; [MC] |
| l11-quintiles.json | `screens[7].hints[0].text` | hint Which values decided the colleague's cut points? | correct | [SORT] (breakpoints must come from each date); [NUM]; [MC] |
| l11-quintiles.json | `screens[7].hints[1].text` | hint Look at how many shares sit in the top bucket in 2023. | correct | [SORT] (breakpoints must come from each date); [NUM]; [MC] |
| l11-quintiles.json | `screens[7].hints[2].text` | hint Cut points from all 47 months include later values, and the bucket sizes follow the market's level. | correct | [SORT] (breakpoints must come from each date); [NUM]; [MC] |
| l11-quintiles.json | `screens[7].feedback.correct` | feedback Whole-sample cut points look ahead and let the buckets drift. | correct | [SORT] (breakpoints must come from each date); [NUM]; [MC] |
| l11-quintiles.json | `screens[7].feedback.generic` | feedback Not quite. Ask which data set the cut points, and what happens to the bucket sizes. | correct | [SORT] (breakpoints must come from each date); [NUM]; [MC] |
| l11-quintiles.json | `screens[7].feedback.byKey.stable` | feedback You read stable cut points as stable buckets. When the whole market rallies, most shares clear a fixed cut and the top bucket fills. | correct | [SORT] (breakpoints must come from each date); [NUM]; [MC] |
| l11-quintiles.json | `screens[7].explain.text` | explain Cut points from all 47 months contain values nobody knew in December 2019: look-ahead in the breakpoints. They also let the bucket sizes follow the... | correct | [SORT] (breakpoints must come from each date); [NUM]; [MC] [round 1 fix text] |
| l11-quintiles.json | `screens[8].prose` | On each date $t$, rank the $n_t$ shares and put share $i$ in $$b_{i,t} = \left\lceil \frac{q\, r_{i,t}}{n_t} \right\rceil.$$ Average each bucket's ... | correct | [SORT] (concepts A) |
| l11-quintiles.json | `screens[8].question` | On a date with 23 shares and $q = 5$, which bucket does the share ranked 10 go in? | correct | [SORT] (concepts A) |
| l11-quintiles.json | `screens[8].widget.answer` | key 3 | correct | [SORT] (concepts A) |
| l11-quintiles.json | `screens[8].widget.accept` | accept 3: $\lceil 50/23 \rceil = \lceil 2.17 \rceil = 3$. | correct | [SORT] (concepts A) |
| l11-quintiles.json | `screens[8].widget.wrong[0]` | slip floor = 2 | correct | [SORT] (concepts A) |
| l11-quintiles.json | `screens[8].feedback.correct` | feedback $\lceil 50/23 \rceil = 3$. | correct | [SORT] (concepts A) |
| l11-quintiles.json | `screens[8].feedback.generic` | feedback Not quite. Compute $5 \times 10/23$ and round up. | correct | [SORT] (concepts A) |
| l11-quintiles.json | `screens[8].feedback.byKey.floor` | feedback You rounded down. The rule rounds up, so 2.17 becomes 3. | correct | [SORT] (concepts A) |
| l11-quintiles.json | `screens[8].explain.text` | explain $5 \times 10/23 = 2.17$, and rounding up gives bucket 3. With 23 shares the buckets hold 4, 5, 4, 5 and 5 shares. Rounding up keeps rank 1 in bucke... | correct | [SORT] (concepts A) |
| l11-quintiles.json | `screens[9].prose` | Academic factor papers report returns by quintile or decile, in the tradition of Fama and French's sorts. A fund's research note puts the same char... | correct | [SORT] |
| l11-quintiles.json | `screens[9].question` | Why does the note report both the IC and the quintile spread? | correct | [SORT] |
| l11-quintiles.json | `screens[9].widget.options[0].text` | key option The IC sums up the whole ranking; the spread shows the return at the ends, where a long-short book trades | correct | [SORT] |
| l11-quintiles.json | `screens[9].widget.options[1].text` | wrong option They measure the same thing, so one confirms the other | correct | [SORT] |
| l11-quintiles.json | `screens[9].widget.options[1].why` | why They can disagree. Momentum's IC is solid while its middle quintiles are out of order. | correct | [SORT] |
| l11-quintiles.json | `screens[9].widget.options[2].text` | wrong option The spread is what the strategy earns after costs | correct | [SORT] |
| l11-quintiles.json | `screens[9].widget.options[2].why` | why The spread is before costs, and two long portfolios are not yet a book. Level 4 builds that. | correct | [SORT] |
| l11-quintiles.json | `screens[9].widget.options[3].text` | wrong option The IC is for academics and the spread for traders | correct | [SORT] |
| l11-quintiles.json | `screens[9].widget.options[3].why` | why Both go to the same reader. Each answers a different question about the same signal. | correct | [SORT] |
| l11-quintiles.json | `screens[9].hints[0].text` | hint What does each number use: every share, or only the ends? | correct | [SORT] |
| l11-quintiles.json | `screens[9].hints[1].text` | hint A long-short book buys Q5 and sells Q1. | correct | [SORT] |
| l11-quintiles.json | `screens[9].hints[2].text` | hint The IC is one number per date; the spread is a return series the book could earn before costs. | correct | [SORT] |
| l11-quintiles.json | `screens[9].feedback.correct` | feedback One number for the ranking, one return series for the book. | correct | [SORT] |
| l11-quintiles.json | `screens[9].feedback.generic` | feedback Not quite. Ask what each number uses and what a reader learns from it. | correct | [SORT] |
| l11-quintiles.json | `screens[9].feedback.byKey.same` | feedback They can disagree. Momentum's IC is solid while its middle quintiles are out of order. | correct | [SORT] |
| l11-quintiles.json | `screens[9].explain.text` | explain The IC summarises the whole ranking, one number per date. The quintile chart shows whether the edge sits in the tails, which is where a long-short ... | correct | [SORT] |
| l11-quintiles.json | `quiz[0].prose` | A signal's quintiles earn 0.4%, 0.6%, 0.5%, 0.9% and 1.2% a month on average. | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[0].question` | What is the mean Q5 − Q1 spread a month? | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[0].widget.answer` | key 0.008 | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[0].widget.accept` | accept 0.8%: $1.2\% - 0.4\%$. | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[0].widget.wrong[0]` | slip q4 = 0.003 | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[0].widget.wrong[1]` | slip avg = 0.0072 | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[0].feedback.correct` | feedback $1.2\% - 0.4\% = 0.8\%$ a month. | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[0].feedback.generic` | feedback Not quite. Subtract the bottom quintile's return from the top's. | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[0].feedback.byKey.q4` | feedback That is Q5 − Q4. The spread runs from the bottom quintile to the top. | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[0].feedback.byKey.avg` | feedback That is the average of the five. The spread is top minus bottom. | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[0].explain.text` | explain The spread is $1.2\% - 0.4\% = 0.8\%$ a month before costs. The staircase is not monotone, since Q3 sits below Q2. The report should say both. | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[1].prose` | A share in Q1 is delisted halfway through the holding month. Its last return is −90%. | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[1].question` | How does the quantile study treat it? | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[1].widget.options[0].text` | key option Its forward return compounds to the delisting, about −90%, and counts in Q1's average | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[1].widget.options[1].text` | wrong option It is dropped from Q1, since it has no full month | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[1].widget.options[1].why` | why Dropping it removes a loss the holder really took. That is survivorship bias inside the study. | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[1].widget.options[2].text` | wrong option Its return after delisting counts as 0, so it averages in at 0 | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[1].widget.options[2].why` | why The holder lost 90%, not nothing. The delisting return is part of the forward return. | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[1].widget.options[3].text` | wrong option Its NaN makes Q1's whole average NaN | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[1].widget.options[3].why` | why The mean skips NaN values, and the forward return is not NaN: it compounds the days that exist. | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[1].feedback.correct` | feedback The delisting return counts. | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[1].feedback.generic` | feedback Not quite. Recall how the forward return treats a share that dies inside the window. | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[1].explain.text` | explain `forward_returns` compounds the days that exist, so a share that dies keeps its last return. In Q1 that pulls the average down, as it would have pu... | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[2].prose` | A date has 12 shares, and we use $q = 5$. | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[2].question` | Which bucket does the share ranked 7 go in? | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[2].widget.answer` | key 3 | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[2].widget.accept` | accept 3: $\lceil 35/12 \rceil = \lceil 2.92 \rceil = 3$. | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[2].widget.wrong[0]` | slip floor = 2 | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[2].widget.wrong[1]` | slip four = 4 | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[2].feedback.correct` | feedback $\lceil 35/12 \rceil = 3$. | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[2].feedback.generic` | feedback Not quite. Compute $5 \times 7/12$ and round up. | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[2].feedback.byKey.floor` | feedback You rounded down. The rule rounds up. | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[2].feedback.byKey.four` | feedback $5 \times 7/12 = 2.92$, which rounds up to 3, not 4. | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[2].explain.text` | explain $5 \times 7/12 = 2.92$, which rounds up to 3. With 12 shares the buckets hold 2, 2, 3, 2 and 3. Uneven sizes are normal when $n$ is not a multiple ... | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[3].prose` | Early in a study, one date has only 4 shares with a signal and a return. | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[3].question` | What does `quantile_returns(..., q=5)` do with that date? | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[3].widget.options[0].text` | key option Skips it: five buckets need at least five shares | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[3].widget.options[1].text` | wrong option Uses four buckets for that date | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[3].widget.options[1].why` | why The table has five columns on every date. Changing $q$ for one date would mix different studies. | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[3].widget.options[2].text` | wrong option Fills four buckets and leaves one empty | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[3].widget.options[2].why` | why That date would add a fake gap to one bucket's average. It is left out instead. | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[3].widget.options[3].text` | wrong option Raises an error | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[3].widget.options[3].why` | why One thin date should not stop the study. It is simply not used. | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[3].feedback.correct` | feedback Fewer than $q$ shares: the date is skipped. | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[3].feedback.generic` | feedback Not quite. Recall the rule for thin dates. | correct | [SORT] (concepts A) |
| l11-quintiles.json | `quiz[3].explain.text` | explain With 4 shares and 5 buckets at least one bucket is empty, so its average is undefined. The function keeps only dates with at least $q$ shares. The ... | correct | [SORT] (concepts A) |
| l11-quintiles.json | `summary.ideas[0]` | summary A quantile study ranks the shares on each date, splits them into $q$ equal groups and averages each group's next-period return. | correct | [SORT] |
| l11-quintiles.json | `summary.ideas[1]` | summary A good signal gives a staircase; the spread top minus bottom is the long-short return before costs, reported with its sd and Sharpe. | correct | [SORT] |
| l11-quintiles.json | `summary.ideas[2]` | summary Cut points come from each date's own shares. Whole-sample cut points look ahead and let the bucket sizes follow the market. | correct | [SORT] |
| l11-quintiles.json | `summary.formula.tex` | summary b_{i,t} = \left\lceil \dfrac{q\,r_{i,t}}{n_t} \right\rceil | correct | [SORT] |
| l11-quintiles.json | `summary.formula.note` | summary Ranks run 1 to $n_t$ with ties averaged, so tied shares share a bucket. | correct | [SORT] |
| l11-quintiles.json | `summary.trap` | summary Cut points from the whole sample use later data and let the top bucket swing from 14 to 83 shares. | correct | [SORT] |
| l12-combining.json | `objectives[0]` | objective Combine momentum and reversal and check how they correlate | correct | [MIX]; [SEL] |
| l12-combining.json | `objectives[1]` | objective Choose combination weights on a research period and judge them after it | correct | [MIX]; [SEL] |
| l12-combining.json | `screens[0].prose` | On 207 weekly dates, momentum's IC against the next five days is 0.020 and reversal's is 0.024. Before combining them we ask whether they are the s... | correct | [MIX]; [NUM]; [MC] |
| l12-combining.json | `screens[0].question` | What do you expect the average correlation of the two signals to be? | correct | [MIX]; [NUM]; [MC] |
| l12-combining.json | `screens[0].widget.options[0].text` | key option Close to 0 | correct | [MIX]; [NUM]; [MC] |
| l12-combining.json | `screens[0].widget.options[1].text` | wrong option Close to +1: both are built from past returns | correct | [MIX]; [NUM]; [MC] |
| l12-combining.json | `screens[0].widget.options[1].why` | why Built from returns is not the same as built from the same returns. Momentum skips the last month; reversal uses only the last week. | correct | [MIX]; [NUM]; [MC] |
| l12-combining.json | `screens[0].widget.options[2].text` | wrong option Close to −1: one buys winners, the other buys losers | correct | [MIX]; [NUM]; [MC] |
| l12-combining.json | `screens[0].widget.options[2].why` | why Momentum buys last year's winners and reversal last week's losers. A share can easily be both. | correct | [MIX]; [NUM]; [MC] |
| l12-combining.json | `screens[0].widget.options[3].text` | wrong option About +0.5 | correct | [MIX]; [NUM]; [MC] |
| l12-combining.json | `screens[0].widget.options[3].why` | why That would need the two windows to share most of their days. They share none. | correct | [MIX]; [NUM]; [MC] |
| l12-combining.json | `screens[0].hints[0].text` | hint Which days of returns does each signal use? | correct | [MIX]; [NUM]; [MC] |
| l12-combining.json | `screens[0].hints[1].text` | hint Momentum uses days $t-251$ to $t-21$; reversal uses $t-4$ to $t$. | correct | [MIX]; [NUM]; [MC] |
| l12-combining.json | `screens[0].hints[2].text` | hint No day is in both windows, and daily returns are close to independent. | correct | [MIX]; [NUM]; [MC] |
| l12-combining.json | `screens[0].feedback.correct` | feedback The average correlation is −0.019, essentially 0. | correct | [MIX]; [NUM]; [MC] |
| l12-combining.json | `screens[0].feedback.generic` | feedback Not quite. Compare the windows of days the two signals use. | correct | [MIX]; [NUM]; [MC] |
| l12-combining.json | `screens[0].feedback.byKey.plus` | feedback Built from returns is not the same as built from the same returns. Momentum skips the last month; reversal uses only the last week. | correct | [MIX]; [NUM]; [MC] |
| l12-combining.json | `screens[0].explain.text` | explain The average rank correlation across shares is −0.019, essentially zero. The two windows share no days, so the signals carry different information. ... | correct | [MIX]; [NUM]; [MC] |
| l12-combining.json | `screens[1].prose` | We z-score each signal across shares on each date and mix them: weight $w$ on momentum, $1 - w$ on reversal. The curve shows the mix's IC on the re... | correct | [MIX]; [NUM] |
| l12-combining.json | `screens[1].question` | Roughly which weight on momentum gives the highest research-period IC? | correct | [MIX]; [NUM] |
| l12-combining.json | `screens[1].canvas.caption` | w = {{fixed(P.x, 2)}}: approximate IC {{fixed(P.y, 4)}} | correct | [MIX]; [NUM] |
| l12-combining.json | `screens[1].widget.options[0].text` | key option About 0.4 | correct | [MIX]; [NUM] |
| l12-combining.json | `screens[1].widget.options[1].text` | wrong option 1: momentum alone | correct | [MIX]; [NUM] |
| l12-combining.json | `screens[1].widget.options[1].why` | why Momentum alone scores 0.018 here, below every mix from 0 to 0.8. | correct | [MIX]; [NUM] |
| l12-combining.json | `screens[1].widget.options[2].text` | wrong option 0: reversal alone | correct | [MIX]; [NUM] |
| l12-combining.json | `screens[1].widget.options[2].why` | why Reversal alone scores 0.025. Adding 40% momentum lifts the mix to about 0.032. | correct | [MIX]; [NUM] |
| l12-combining.json | `screens[1].widget.options[3].text` | wrong option 1.5, the far right | correct | [MIX]; [NUM] |
| l12-combining.json | `screens[1].widget.options[3].why` | why Beyond 1 the mix sells reversal. Here that only loses: the dots fall to 0.010. | correct | [MIX]; [NUM] |
| l12-combining.json | `screens[1].hints[0].text` | hint Drag P until it sits at the top of the curve. | correct | [MIX]; [NUM] |
| l12-combining.json | `screens[1].hints[1].text` | hint The measured dots peak a little left of the middle. | correct | [MIX]; [NUM] |
| l12-combining.json | `screens[1].hints[2].text` | hint The highest dot is at $w = 0.4$, with IC 0.0316. | correct | [MIX]; [NUM] |
| l12-combining.json | `screens[1].feedback.correct` | feedback The mix peaks near $w = 0.4$. | correct | [MIX]; [NUM] |
| l12-combining.json | `screens[1].feedback.generic` | feedback Not quite. Find the top of the curve and of the dots. | correct | [MIX]; [NUM] |
| l12-combining.json | `screens[1].explain.text` | explain The measured mixes peak at $w = 0.4$ with an IC of 0.0316, above the dots for reversal alone (0.0249) and momentum alone (0.0182). The curve is an ... | correct | [MIX]; [NUM] |
| l12-combining.json | `screens[2].prose` | That is **combining** signals: a weighted sum of their z-scores, $c = w\,z_{\text{mom}} + (1 - w)\,z_{\text{rev}}$. On all 207 weeks, equal weights... | correct | [MIX]; [NUM]; [MC] |
| l12-combining.json | `screens[2].question` | Why can the mix beat both signals? | correct | [MIX]; [NUM]; [MC] |
| l12-combining.json | `screens[2].widget.options[0].text` | key option Each signal's noise is nearly unrelated to the other's, so mixing cancels part of it while both edges add | correct | [MIX]; [NUM]; [MC] |
| l12-combining.json | `screens[2].widget.options[1].text` | wrong option An average of two numbers is always larger than either | correct | [MIX]; [NUM]; [MC] |
| l12-combining.json | `screens[2].widget.options[1].why` | why An average lies between the two. The IC is a correlation, and mixing unrelated scores shrinks the noise in its denominator. | correct | [MIX]; [NUM]; [MC] |
| l12-combining.json | `screens[2].widget.options[2].text` | wrong option The mix uses more data than either signal | correct | [MIX]; [NUM]; [MC] |
| l12-combining.json | `screens[2].widget.options[2].why` | why Both signals use the same panel of returns on the same dates. | correct | [MIX]; [NUM]; [MC] |
| l12-combining.json | `screens[2].widget.options[3].text` | wrong option Reversal does the work; momentum adds nothing | correct | [MIX]; [NUM]; [MC] |
| l12-combining.json | `screens[2].widget.options[3].why` | why Reversal alone scores 0.0242. Half of it plus half of momentum scores 0.0309. | correct | [MIX]; [NUM]; [MC] |
| l12-combining.json | `screens[2].hints[0].text` | hint An IC is a covariance divided by the spreads of the two sides. | correct | [MIX]; [NUM]; [MC] |
| l12-combining.json | `screens[2].hints[1].text` | hint Mixing two unrelated scores of sd 1 at half each gives a score of sd $\sqrt{0.5}$. | correct | [MIX]; [NUM]; [MC] |
| l12-combining.json | `screens[2].hints[2].text` | hint Both covariances survive the mix, while the score's spread shrinks to 0.71 of each. | correct | [MIX]; [NUM]; [MC] |
| l12-combining.json | `screens[2].feedback.correct` | feedback Unrelated noise partly cancels; the edges add. | correct | [MIX]; [NUM]; [MC] |
| l12-combining.json | `screens[2].feedback.generic` | feedback Not quite. Think of the IC as a covariance divided by spreads. | correct | [MIX]; [NUM]; [MC] |
| l12-combining.json | `screens[2].feedback.byKey.average` | feedback An average lies between the two. The IC is a correlation, and mixing unrelated scores shrinks the noise in its denominator. | correct | [MIX]; [NUM]; [MC] |
| l12-combining.json | `screens[2].explain.text` | explain A correlation divides the covariance by the spread of the score. Mixing two unrelated scores keeps both covariances but shrinks the spread to $\sqr... | imprecise | finding 8: (IC1 + IC2)/sqrt 2 exceeds the larger IC only if the smaller is above (sqrt 2 - 1) = 0.41 of it (derivation); on fresh seeds momentum's 5-day IC is 0.0100 against reversal's 0.0282 and the equal mix beats both on 36% of 120 seeds (concepts B) |
| l12-combining.json | `screens[3].prose` | Before combining, measure how alike two signals are: on each date, the rank correlation of one with the other across shares, averaged over dates. I... | correct | [GRADER] |
| l12-combining.json | `screens[3].question` | Complete `signal_corr(a, b)`. | correct | [GRADER] |
| l12-combining.json | `screens[3].widget.solution` | code model solution: def signal_corr(a, b): ... | correct | [GRADER] |
| l12-combining.json | `screens[3].widget.how` | how Check runs 5 hidden tests: two hand dates (0.8 and −1.0, mean −0.1), both orders, and a signal with itself and with its negative. The last is short... | correct | [GRADER] |
| l12-combining.json | `screens[3].widget.tests` | code 5 hidden tests; the solution passes and the starter fails | correct | [GRADER] |
| l12-combining.json | `screens[3].hints[0].text` | hint `rank_ic` takes any two frames with the same rows and columns. | correct | [GRADER] |
| l12-combining.json | `screens[3].hints[1].text` | hint Pass the second signal where the forward return went, with `min_shares=3`. | correct | [GRADER] |
| l12-combining.json | `screens[3].hints[2].text` | hint `per_date = rank_ic(a, b, min_shares=3)`. | correct | [GRADER] |
| l12-combining.json | `screens[3].feedback.correct` | feedback The same machinery measures a signal against a return or against another signal. | correct | [GRADER] |
| l12-combining.json | `screens[3].feedback.generic` | feedback Some tests failed. Use `rank_ic(a, b, min_shares=3)`. | correct | [GRADER] |
| l12-combining.json | `screens[3].explain.text` | explain On the full panel at weekly dates, momentum and reversal correlate at −0.019. Their IC series correlate at 0.064. Both are small, which is what mak... | correct | [GRADER] |
| l12-combining.json | `screens[4].prose` | Now the mix itself. z-score each signal across shares on each date with `cs_zscore`, already defined, multiply by its weight, and add. A share miss... | correct | [GRADER]; [NUM] |
| l12-combining.json | `screens[4].question` | Complete `combine(signals, weights)`. | correct | [GRADER]; [NUM] |
| l12-combining.json | `screens[4].widget.solution` | code model solution: def combine(signals, weights): ... | correct | [GRADER]; [NUM] |
| l12-combining.json | `screens[4].widget.how` | how Check runs 6 hidden tests: the hand frames at two weightings and with one share missing (shown as 99), and a check that multiplying a signal by 10 ... | correct | [GRADER]; [NUM] |
| l12-combining.json | `screens[4].widget.tests` | code 6 hidden tests; the solution passes and the starter fails | correct | [GRADER]; [NUM] |
| l12-combining.json | `screens[4].hints[0].text` | hint `cs_zscore(s)` returns the z-scored frame for one signal. | correct | [GRADER]; [NUM] |
| l12-combining.json | `screens[4].hints[1].text` | hint Multiply it by `w` before adding it to the total. | correct | [GRADER]; [NUM] |
| l12-combining.json | `screens[4].hints[2].text` | hint `total = total + w * cs_zscore(s)`. | correct | [GRADER]; [NUM] |
| l12-combining.json | `screens[4].feedback.correct` | feedback z-scores put both signals on one scale before they are weighted. | correct | [GRADER]; [NUM] |
| l12-combining.json | `screens[4].feedback.generic` | feedback Some tests failed. Add `w * cs_zscore(s)` for each signal. | correct | [GRADER]; [NUM] |
| l12-combining.json | `screens[4].explain.text` | explain Adding raw signals instead is the classic slip: momentum's spread across shares is about 0.26 and reversal's 0.038, so the raw sum is nearly all mo... | correct | [GRADER]; [NUM] |
| l12-combining.json | `screens[5].prose` | Take two signals standardised to sd 1, each with correlation $IC_k$ with the return $r$, and correlation $\rho$ with each other. Put the steps for ... | correct | [MIX] (derivation ordered line by line) |
| l12-combining.json | `screens[5].question` | Put the lines of the derivation in order. | correct | [MIX] (derivation ordered line by line) |
| l12-combining.json | `screens[5].widget.answer` | key ["d1", "d2", "d3", "d4"] | correct | [MIX] (derivation ordered line by line) |
| l12-combining.json | `screens[5].widget.lines[0].text` | step $c = w_1 z_1 + w_2 z_2$: the mix of the two z-scores | correct | [MIX] (derivation ordered line by line) |
| l12-combining.json | `screens[5].widget.lines[1].text` | step $\operatorname{Cov}(c, r) = (w_1 IC_1 + w_2 IC_2)\,\sigma_r$: covariance is linear, and $\operatorname{Cov}(z_k, r) = IC_k\,\sigma_r$ for sd-1 scores | correct | [MIX] (derivation ordered line by line) |
| l12-combining.json | `screens[5].widget.lines[2].text` | step $\operatorname{Var}(c) = w_1^2 + w_2^2 + 2 w_1 w_2 \rho$: the variance of a weighted sum of two sd-1 scores | correct | [MIX] (derivation ordered line by line) |
| l12-combining.json | `screens[5].widget.lines[3].text` | step $IC_c = \dfrac{\operatorname{Cov}(c, r)}{\sigma_c\,\sigma_r} = \dfrac{w_1 IC_1 + w_2 IC_2}{\sqrt{w_1^2 + w_2^2 + 2 w_1 w_2 \rho}}$: divide by both ... | correct | [MIX] (derivation ordered line by line) |
| l12-combining.json | `screens[5].hints[0].text` | hint Start by writing down the mix. | correct | [MIX] (derivation ordered line by line) |
| l12-combining.json | `screens[5].hints[1].text` | hint The covariance and the variance can come in either order; both are needed for the last line. | correct | [MIX] (derivation ordered line by line) |
| l12-combining.json | `screens[5].hints[2].text` | hint Mix, then covariance and variance, then their ratio. | correct | [MIX] (derivation ordered line by line) |
| l12-combining.json | `screens[5].feedback.correct` | feedback A correlation is a covariance over two spreads. | correct | [MIX] (derivation ordered line by line) |
| l12-combining.json | `screens[5].feedback.generic` | feedback Not quite. The last line needs both the covariance and the variance. | correct | [MIX] (derivation ordered line by line) |
| l12-combining.json | `screens[5].explain.text` | explain With $\rho = 0$ and equal weights the denominator is $\sqrt2\,w$, so $IC_c = (IC_1 + IC_2)/\sqrt2$. With $\rho = 1$ it is $2w$, and $IC_c$ is the p... | correct | [MIX] (derivation ordered line by line) |
| l12-combining.json | `screens[6].prose` | On the 207 weeks, $IC_{\text{mom}} = 0.0200$, $IC_{\text{rev}} = 0.0242$ and $\rho = -0.019$. Take equal weights, $w_1 = w_2 = 0.5$. | correct | [MIX] (concepts A) |
| l12-combining.json | `screens[6].question` | What IC does the formula predict? Give 4 decimal places. | correct | [MIX] (concepts A) |
| l12-combining.json | `screens[6].widget.answer` | key 0.0316 | correct | [MIX] (concepts A) |
| l12-combining.json | `screens[6].widget.accept` | accept 0.0316: $0.0221/\sqrt{0.25 + 0.25 - 0.0095} = 0.0221/0.7004$. | correct | [MIX] (concepts A) |
| l12-combining.json | `screens[6].widget.wrong[0]` | slip average = 0.0221 | correct | [MIX] (concepts A) |
| l12-combining.json | `screens[6].widget.wrong[1]` | slip sum = 0.0442 | correct | [MIX] (concepts A) |
| l12-combining.json | `screens[6].hints[0].text` | hint The numerator is $0.5 \times 0.0200 + 0.5 \times 0.0242$. | correct | [MIX] (concepts A) |
| l12-combining.json | `screens[6].hints[1].text` | hint The denominator is $\sqrt{0.25 + 0.25 + 2 \times 0.25 \times (-0.019)}$. | correct | [MIX] (concepts A) |
| l12-combining.json | `screens[6].hints[2].text` | hint The numerator is 0.0221 and the denominator 0.7004. | correct | [MIX] (concepts A) |
| l12-combining.json | `screens[6].feedback.correct` | feedback The formula gives 0.0316. | correct | [MIX] (concepts A) |
| l12-combining.json | `screens[6].feedback.generic` | feedback Not quite. Divide $0.5 \times 0.0200 + 0.5 \times 0.0242$ by the square root of the mix's variance. | correct | [MIX] (concepts A) |
| l12-combining.json | `screens[6].feedback.byKey.average` | feedback That is the numerator alone, the plain average. Divide by the mix's sd, about 0.70. | correct | [MIX] (concepts A) |
| l12-combining.json | `screens[6].feedback.byKey.sum` | feedback You added the two ICs without their weights. | correct | [MIX] (concepts A) |
| l12-combining.json | `screens[6].explain.text` | explain The formula gives 0.0316; the measured rank IC of the equal mix is 0.0309. The gap comes from ranks, clipped z-scores and a changing universe. Clos... | correct | [MIX] (concepts A) |
| l12-combining.json | `screens[7].prose` | Momentum is a monthly signal and reversal a weekly one. Combine them only on the 47 monthly dates against the next 21 days, and reversal's IC falls... | imprecise | finding 1: Monte Carlo on 120 fresh seeds (concepts B): reversal's 21-day IC on the 47 monthly dates averages 0.0189 (se 0.0009) against 0.0282 at 5 days, and the best fixed monthly weight (0.5) lifts the mean IC from 0.0209 to 0.0283; derivation cov(v_t, R_{t+1:t+h}) = sigma_u^2 (1 - phi^5)(1 - phi^h) |
| l12-combining.json | `screens[7].question` | What does the common monthly date do to reversal? | correct | [DECAY]; [NUM]; [MC] |
| l12-combining.json | `screens[7].widget.options[0].text` | key option It holds reversal for three weeks after its edge is spent, so it adds almost nothing | wrong | finding 1: Monte Carlo on 120 fresh seeds (concepts B): reversal's 21-day IC on the 47 monthly dates averages 0.0189 (se 0.0009) against 0.0282 at 5 days, and the best fixed monthly weight (0.5) lifts the mean IC from 0.0209 to 0.0283; derivation cov(v_t, R_{t+1:t+h}) = sigma_u^2 (1 - phi^5)(1 - phi^h) |
| l12-combining.json | `screens[7].widget.options[1].text` | wrong option Nothing: a signal's IC does not depend on the rebalance date | correct | [DECAY]; [NUM]; [MC] |
| l12-combining.json | `screens[7].widget.options[1].why` | why Reversal's edge lasts days. Against a 21-day return, most of the window comes after the edge has gone. | correct | [DECAY]; [NUM]; [MC] |
| l12-combining.json | `screens[7].widget.options[2].text` | wrong option It makes reversal stronger, because 21-day returns are larger | correct | [DECAY]; [NUM]; [MC] |
| l12-combining.json | `screens[7].widget.options[2].why` | why That is momentum's square-root pattern. Reversal's IC falls from 0.024 to 0.006. | imprecise | finding 1: Monte Carlo on 120 fresh seeds (concepts B): reversal's 21-day IC on the 47 monthly dates averages 0.0189 (se 0.0009) against 0.0282 at 5 days, and the best fixed monthly weight (0.5) lifts the mean IC from 0.0209 to 0.0283; derivation cov(v_t, R_{t+1:t+h}) = sigma_u^2 (1 - phi^5)(1 - phi^h) |
| l12-combining.json | `screens[7].widget.options[3].text` | wrong option It leaves reversal as the stronger of the two signals | correct | [DECAY]; [NUM]; [MC] |
| l12-combining.json | `screens[7].widget.options[3].why` | why Reversal alone at 21 days has an IC of 0.006, the weakest on the chart. | correct | [DECAY]; [NUM]; [MC] |
| l12-combining.json | `screens[7].hints[0].text` | hint Recall reversal's IC at 21 days from the decay lesson. | correct | [DECAY]; [NUM]; [MC] |
| l12-combining.json | `screens[7].hints[1].text` | hint Reversal's edge halves in about three days; a monthly date holds it for 21. | correct | [DECAY]; [NUM]; [MC] [round 1 fix text] |
| l12-combining.json | `screens[7].hints[2].text` | hint At monthly dates reversal brings 0.006, so the mix gains only 0.001 over momentum. | imprecise | finding 1: Monte Carlo on 120 fresh seeds (concepts B): reversal's 21-day IC on the 47 monthly dates averages 0.0189 (se 0.0009) against 0.0282 at 5 days, and the best fixed monthly weight (0.5) lifts the mean IC from 0.0209 to 0.0283; derivation cov(v_t, R_{t+1:t+h}) = sigma_u^2 (1 - phi^5)(1 - phi^h) |
| l12-combining.json | `screens[7].feedback.correct` | feedback The slower signal sets the clock, and reversal's edge does not last it. | imprecise | finding 1: Monte Carlo on 120 fresh seeds (concepts B): reversal's 21-day IC on the 47 monthly dates averages 0.0189 (se 0.0009) against 0.0282 at 5 days, and the best fixed monthly weight (0.5) lifts the mean IC from 0.0209 to 0.0283; derivation cov(v_t, R_{t+1:t+h}) = sigma_u^2 (1 - phi^5)(1 - phi^h) |
| l12-combining.json | `screens[7].feedback.generic` | feedback Not quite. Ask how long reversal's edge lasts against a 21-day holding. | correct | [DECAY]; [NUM]; [MC] |
| l12-combining.json | `screens[7].feedback.byKey.nothing` | feedback Reversal's edge lasts days. Against a 21-day return, most of the window comes after the edge has gone. | correct | [DECAY]; [NUM]; [MC] |
| l12-combining.json | `screens[7].explain.text` | explain Weekly, the best mix gains 0.007 over reversal alone; monthly, it gains 0.001 over momentum. A combination is measured at one rebalance frequency, ... | imprecise | finding 1: Monte Carlo on 120 fresh seeds (concepts B): reversal's 21-day IC on the 47 monthly dates averages 0.0189 (se 0.0009) against 0.0282 at 5 days, and the best fixed monthly weight (0.5) lifts the mean IC from 0.0209 to 0.0283; derivation cov(v_t, R_{t+1:t+h}) = sigma_u^2 (1 - phi^5)(1 - phi^h) |
| l12-combining.json | `screens[8].prose` | Choose the weight on a research period and judge it on the dates after. Try each weight in `grid` on the dates before `split_date`, keep the best, ... | correct | [GRADER]; [SEL]; [NUM] |
| l12-combining.json | `screens[8].question` | Complete `best_weight(sig_a, sig_b, fwd, grid, split_date)`. | correct | [GRADER]; [SEL]; [NUM] |
| l12-combining.json | `screens[8].widget.solution` | code model solution: import numpy as np ... | correct | [GRADER]; [SEL]; [NUM] |
| l12-combining.json | `screens[8].widget.how` | how Check runs 5 hidden tests on the small seeded panel every fifth day, with two split dates. In one the first signal is the return itself, so the wei... | correct | [GRADER]; [SEL]; [NUM] |
| l12-combining.json | `screens[8].widget.tests` | code 5 hidden tests; the solution passes and the starter fails | correct | [GRADER]; [SEL]; [NUM] |
| l12-combining.json | `screens[8].hints[0].text` | hint Score every weight in `grid` with `ic(w, before)`. | correct | [GRADER]; [SEL]; [NUM] |
| l12-combining.json | `screens[8].hints[1].text` | hint A list comprehension over `grid` gives one score per weight. | correct | [GRADER]; [SEL]; [NUM] |
| l12-combining.json | `screens[8].hints[2].text` | hint `scores = [ic(w, before) for w in grid]`. | correct | [GRADER]; [SEL]; [NUM] |
| l12-combining.json | `screens[8].feedback.correct` | feedback The weight now comes only from the research period. | correct | [GRADER]; [SEL]; [NUM] |
| l12-combining.json | `screens[8].feedback.generic` | feedback Some tests failed. Score each weight on the research period, `ic(w, before)`. | correct | [GRADER]; [SEL]; [NUM] |
| l12-combining.json | `screens[8].explain.text` | explain On the full panel, weekly, with the split at 3 January 2022, the best weight is 0.4: IC 0.0316 before and 0.0303 after. The weekly mix held up, bec... | correct | [GRADER]; [SEL]; [NUM] |
| l12-combining.json | `screens[9].prose` | A colleague mixes the signals on the monthly dates, picks the weight on 2019 to 2021, $w = 0.4$, and reports its IC there, 0.0404, as the combined ... | wrong | finding 2: on fresh seeds 0.022 is about the mean (0.0189, sd 0.0102 across panels; 0.022 or more on 37% of seeds), so the research period was typical and the later -0.014 was the unlucky one (concepts B) |
| l12-combining.json | `screens[9].question` | What is wrong with reporting 0.0404? | correct | [SEL]; [NUM]; [MC] |
| l12-combining.json | `screens[9].canvas.caption` | Blue dots: the 26 research months. Orange dots: the 21 months after. | correct | [SEL]; [NUM]; [MC] |
| l12-combining.json | `screens[9].widget.options[0].text` | key option The weight was chosen on the same months it is scored on, so 0.0404 includes the luck of the choice | correct | [SEL]; [NUM]; [MC] |
| l12-combining.json | `screens[9].widget.options[1].text` | wrong option Nothing: 26 months is enough data to choose one weight | correct | [SEL]; [NUM]; [MC] |
| l12-combining.json | `screens[9].widget.options[1].why` | why You judged the sample by its size. Picking the best of 11 weights on it, then scoring it there, keeps the luck in the number. | correct | [SEL]; [NUM]; [MC] |
| l12-combining.json | `screens[9].widget.options[2].text` | wrong option The weight should have been 0.5 | correct | [SEL]; [NUM]; [MC] |
| l12-combining.json | `screens[9].widget.options[2].why` | why A fixed 0.5 avoids the selection, but that is not why 0.0404 is wrong. The fault is scoring the choice on its own data. | correct | [SEL]; [NUM]; [MC] |
| l12-combining.json | `screens[9].widget.options[3].text` | wrong option The market changed, so no number can be reported | correct | [SEL]; [NUM]; [MC] |
| l12-combining.json | `screens[9].widget.options[3].why` | why Markets change, which is exactly why a held-out period is the evidence. Report the after figure. | correct | [SEL]; [NUM]; [MC] |
| l12-combining.json | `screens[9].hints[0].text` | hint Where was the weight chosen, and where was it scored? | correct | [SEL]; [NUM]; [MC] |
| l12-combining.json | `screens[9].hints[1].text` | hint Look at the lower dots at $w = 0.4$. | correct | [SEL]; [NUM]; [MC] |
| l12-combining.json | `screens[9].hints[2].text` | hint Chosen and scored on 2019 to 2021: 0.0404. Scored on the months after: 0.0063. | correct | [SEL]; [NUM]; [MC] |
| l12-combining.json | `screens[9].feedback.correct` | feedback A weight scored on the data that chose it is an optimistic number. | correct | [SEL]; [NUM]; [MC] |
| l12-combining.json | `screens[9].feedback.generic` | feedback Not quite. Compare where the weight was chosen with where it was scored. | correct | [SEL]; [NUM]; [MC] |
| l12-combining.json | `screens[9].feedback.byKey.enough` | feedback You judged the sample by its size. Picking the best of 11 weights on it, then scoring it there, keeps the luck in the number. | correct | [SEL]; [NUM]; [MC] |
| l12-combining.json | `screens[9].explain.text` | explain After the split the chosen mix scored 0.0063, while momentum alone scored 0.0352. The research period had rewarded reversal by luck, and the weight... | wrong | finding 2: on fresh seeds 0.022 is about the mean (0.0189, sd 0.0102 across panels; 0.022 or more on 37% of seeds), so the research period was typical and the later -0.014 was the unlucky one (concepts B) |
| l12-combining.json | `screens[10].prose` | A fund's book already combines many signals into one score with IC 0.05. Two candidates: A has IC 0.03 and correlates 0.8 with the book; B has IC 0... | correct | [MIX] (concepts A) |
| l12-combining.json | `screens[10].question` | Which candidate improves the book? | correct | [MIX] (concepts A) |
| l12-combining.json | `screens[10].widget.options[0].text` | key option B: low correlation means it adds information the book lacks | correct | [MIX] (concepts A) |
| l12-combining.json | `screens[10].widget.options[1].text` | wrong option A, because its own IC is higher | correct | [MIX] (concepts A) |
| l12-combining.json | `screens[10].widget.options[1].why` | why You ranked the candidates by their own IC. A correlates 0.8 with the book, so it repeats what the book knows and dilutes it. | correct | [MIX] (concepts A) |
| l12-combining.json | `screens[10].widget.options[2].text` | wrong option Both, since any positive IC helps | correct | [MIX] (concepts A) |
| l12-combining.json | `screens[10].widget.options[2].why` | why A lowers the book's IC from 0.050 to 0.048. A positive IC is not enough. | correct | [MIX] (concepts A) |
| l12-combining.json | `screens[10].widget.options[3].text` | wrong option Neither: both ICs are below the book's | correct | [MIX] (concepts A) |
| l12-combining.json | `screens[10].widget.options[3].why` | why B's IC is lower than the book's, yet it lifts the book to 0.053 because it is nearly independent. | correct | [MIX] (concepts A) |
| l12-combining.json | `screens[10].hints[0].text` | hint Use the mix formula with $w_1 = 0.8$ on the book and $w_2 = 0.2$ on the candidate. | correct | [MIX] (concepts A) |
| l12-combining.json | `screens[10].hints[1].text` | hint For A: $(0.04 + 0.006)/\sqrt{0.64 + 0.04 + 0.256}$. | correct | [MIX] (concepts A) |
| l12-combining.json | `screens[10].hints[2].text` | hint A gives 0.048 and B gives 0.053. | correct | [MIX] (concepts A) |
| l12-combining.json | `screens[10].feedback.correct` | feedback B lifts the book; A dilutes it. | correct | [MIX] (concepts A) |
| l12-combining.json | `screens[10].feedback.generic` | feedback Not quite. Apply the mix formula to each candidate. | correct | [MIX] (concepts A) |
| l12-combining.json | `screens[10].feedback.byKey.A` | feedback You ranked the candidates by their own IC. A correlates 0.8 with the book, so it repeats what the book knows and dilutes it. | correct | [MIX] (concepts A) |
| l12-combining.json | `screens[10].explain.text` | explain With 20% weight, A takes the book's IC from 0.050 down to 0.048, and B lifts it to 0.053. A signal's value to a book depends on what it adds that t... | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[0].prose` | Two standardised signals each have IC 0.02, and their correlation is 0. | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[0].question` | What IC does the formula give for an equal-weight mix? Give 4 decimal places. | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[0].widget.answer` | key 0.0283 | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[0].widget.accept` | accept 0.0283: $0.02/\sqrt{0.5}$. | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[0].widget.wrong[0]` | slip average = 0.02 | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[0].widget.wrong[1]` | slip sum = 0.04 | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[0].feedback.correct` | feedback $0.02/\sqrt{0.5} = 0.0283$. | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[0].feedback.generic` | feedback Not quite. The numerator is 0.02; the denominator is $\sqrt{0.25 + 0.25}$. | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[0].feedback.byKey.average` | feedback That is the plain average. Unrelated signals also shrink the mix's spread, to $\sqrt{0.5}$. | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[0].feedback.byKey.sum` | feedback The weights are a half each, and the spread is $\sqrt{0.5}$, not 0.5. | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[0].explain.text` | explain Numerator $0.5 \times 0.02 + 0.5 \times 0.02 = 0.02$, denominator $\sqrt{0.5} = 0.707$. So $IC_c = 0.0283$, about $\sqrt2$ times either signal. | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[1].prose` | Two signals have IC 0.03 each and correlate perfectly, $\rho = 1$. | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[1].question` | What does an equal-weight mix achieve? | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[1].widget.options[0].text` | key option IC 0.03: the same as either, no gain | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[1].widget.options[1].text` | wrong option IC 0.042, $\sqrt 2$ times more | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[1].widget.options[1].why` | why That needs $\rho = 0$. With $\rho = 1$ the two noises are the same noise, and nothing cancels. | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[1].widget.options[2].text` | wrong option IC 0.06 | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[1].widget.options[2].why` | why ICs do not add. A correlation is capped by the spread of the mix. | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[1].widget.options[3].text` | wrong option IC 0 | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[1].widget.options[3].why` | why The edge is still there, once. The mix is just one of the signals again. | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[1].feedback.correct` | feedback Perfectly correlated signals are one signal. | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[1].feedback.generic` | feedback Not quite. Put $\rho = 1$ into the denominator. | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[1].explain.text` | explain With $\rho = 1$ the denominator is $\sqrt{0.25 + 0.25 + 0.5} = 1$, and the numerator is 0.03. The mix is the same signal twice. This is the edge ca... | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[2].prose` | A colleague adds raw momentum, with a spread across shares of about 0.26, to raw reversal, with a spread of about 0.038. | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[2].question` | What does the sum mostly measure? | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[2].widget.options[0].text` | key option Momentum: its spread is about seven times reversal's | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[2].widget.options[1].text` | wrong option Both equally, since each has weight 1 | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[2].widget.options[1].why` | why Equal weights on unequal scales are unequal bets. Momentum's numbers are about seven times larger. | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[2].widget.options[2].text` | wrong option Reversal, because it is the stronger signal weekly | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[2].widget.options[2].why` | why The sum follows whichever signal has the larger spread, not the stronger IC. | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[2].widget.options[3].text` | wrong option Neither: adding signals cancels them | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[2].widget.options[3].why` | why Nothing cancels; one swamps the other. | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[2].feedback.correct` | feedback The raw sum is about 99% momentum. | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[2].feedback.generic` | feedback Not quite. Compare the two spreads. | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[2].explain.text` | explain A raw sum weights each signal by its own spread, so momentum dominates: the sum correlates 0.99 with it. z-scoring first gives each signal sd 1, so... | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[3].prose` | A weight grid runs from −0.5 to 1.5. At $w = 1.5$ the mix is $1.5\,z_{\text{mom}} - 0.5\,z_{\text{rev}}$. | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[3].question` | What does that mix do with reversal? | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[3].widget.options[0].text` | key option Bets against it: a high reversal score now lowers the mix | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[3].widget.options[1].text` | wrong option Ignores it, since weights below 0 are treated as 0 | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[3].widget.options[1].why` | why Nothing clips the weight. A negative weight subtracts the signal. | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[3].widget.options[2].text` | wrong option Uses more of it | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[3].widget.options[2].why` | why The weight on reversal is $1 - 1.5 = -0.5$, which subtracts it. | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[3].widget.options[3].text` | wrong option Raises an error | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[3].widget.options[3].why` | why Negative weights are legal. Whether they help is an empirical question; here they did not. | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[3].feedback.correct` | feedback A negative weight trades the signal the other way. | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[3].feedback.generic` | feedback Not quite. Work out $1 - w$ at $w = 1.5$. | correct | [MIX] (concepts A) |
| l12-combining.json | `quiz[3].explain.text` | explain At $w = 1.5$ reversal's weight is $-0.5$, so shares with a high reversal score are marked down. That helps only if reversal's IC is below $\rho$ ti... | correct | [MIX] (concepts A) |
| l12-combining.json | `summary.ideas[0]` | summary Two signals are worth combining when their cross-sectional correlation is low: on the panel, momentum and reversal correlate at −0.019. | correct | [MIX]; [SEL] |
| l12-combining.json | `summary.ideas[1]` | summary Combine z-scores, not raw signals. The mix's IC is roughly $(w_1 IC_1 + w_2 IC_2)/\sqrt{w_1^2 + w_2^2 + 2w_1w_2\rho}$. | correct | [MIX]; [SEL] |
| l12-combining.json | `summary.ideas[2]` | summary Choose the weights on a research period and report the IC after it: the monthly mix fell from 0.0404 to 0.0063. | correct | [MIX]; [SEL] |
| l12-combining.json | `summary.formula.tex` | summary IC_c \approx \dfrac{w_1 IC_1 + w_2 IC_2}{\sqrt{w_1^2 + w_2^2 + 2 w_1 w_2 \rho}} | correct | [MIX]; [SEL] |
| l12-combining.json | `summary.formula.note` | summary For standardised signals; with $\rho = 1$ there is no gain. | correct | [MIX]; [SEL] |
| l12-combining.json | `summary.trap` | summary A weight scored on the data that chose it reports the luck of the choice: 0.0404 in the research months, 0.0063 after. | correct | [MIX]; [SEL] |
| review-1.json | `items[0].prose` | The course's rule on one date: listed, at least 60 days of trading, and a 60-day average £ volume of at least £5m. | correct | [PIT] (concepts A) |
| review-1.json | `items[0].question` | How many of these five shares are in the universe? | correct | [PIT] (concepts A) |
| review-1.json | `items[0].widget.answer` | key 2 | correct | [PIT] (concepts A) |
| review-1.json | `items[0].widget.accept` | accept 2: P and S. | correct | [PIT] (concepts A) |
| review-1.json | `items[0].widget.wrong[0]` | slip q = 3 | correct | [PIT] (concepts A) |
| review-1.json | `items[0].widget.wrong[1]` | slip all = 5 | correct | [PIT] (concepts A) |
| review-1.json | `items[0].feedback.correct` | feedback P and S. | correct | [PIT] (concepts A) |
| review-1.json | `items[0].feedback.generic` | feedback Not quite right. Apply all three tests to each share. | correct | [PIT] (concepts A) |
| review-1.json | `items[0].feedback.byKey.q` | feedback Q has £50m a day but only 40 days of trading. | correct | [PIT] (concepts A) |
| review-1.json | `items[0].feedback.byKey.all` | feedback Q is too new, R is not listed and T is below £5m. | correct | [PIT] (concepts A) |
| review-1.json | `items[0].explain.text` | explain P passes and so does S, at £5.20m. Q is too new, R has delisted and T trades £4.10m a day. | correct | [PIT] (concepts A) |
| review-1.json | `items[1].prose` | A share closed at £240 before a four-for-one split. Today it closes at £63. | correct | [RET] |
| review-1.json | `items[1].question` | What is the split-adjusted pre-split close, in £? | correct | [RET] |
| review-1.json | `items[1].widget.answer` | key 60 | correct | [RET] |
| review-1.json | `items[1].widget.accept` | accept £60: $240 / 4$. | correct | [RET] |
| review-1.json | `items[1].widget.wrong[0]` | slip times = 960 | correct | [RET] |
| review-1.json | `items[1].widget.wrong[1]` | slip half = 120 | correct | [RET] |
| review-1.json | `items[1].feedback.correct` | feedback £60: the share is up 5% since then, in today's shares. | correct | [RET] |
| review-1.json | `items[1].feedback.generic` | feedback Not quite right. Divide the earlier close by the split ratio. | correct | [RET] |
| review-1.json | `items[1].feedback.byKey.times` | feedback You multiplied. Earlier closes are divided by the ratio. | correct | [RET] |
| review-1.json | `items[1].feedback.byKey.half` | feedback You divided by 2. A four-for-one split divides by 4. | correct | [RET] |
| review-1.json | `items[1].explain.text` | explain Each old share became four new ones, so £240 then is £60 in today's shares. Against £63 now, the share rose 5%. | correct | [RET] |
| review-1.json | `items[2].prose` | A universe of 250 shares lost 40 shares to delisting over 5 years, with an average last-day return of −75%. | correct | [SURV] (concepts A) |
| review-1.json | `items[2].question` | About how much does a study on survivors only overstate the equal-weighted mean return, in % a year? | correct | [SURV] (concepts A) |
| review-1.json | `items[2].widget.answer` | key 0.024 | correct | [SURV] (concepts A) |
| review-1.json | `items[2].widget.accept` | accept 2.4%: $(8/250) \times 0.75$. | correct | [SURV] (concepts A) |
| review-1.json | `items[2].widget.wrong[0]` | slip ratio = 0.032 | correct | [SURV] (concepts A) |
| review-1.json | `items[2].widget.wrong[1]` | slip total = 0.12 | correct | [SURV] (concepts A) |
| review-1.json | `items[2].feedback.correct` | feedback About 2.4% a year. | correct | [SURV] (concepts A) |
| review-1.json | `items[2].feedback.generic` | feedback Not quite right. Find the deaths a year, divide by the shares, then multiply by the average loss. | correct | [SURV] (concepts A) |
| review-1.json | `items[2].feedback.byKey.ratio` | feedback That is $k/N$ alone. Multiply by the 75% loss. | correct | [SURV] (concepts A) |
| review-1.json | `items[2].feedback.byKey.total` | feedback You used all 40 deaths. The bias is per year: 8 deaths a year. | correct | [SURV] (concepts A) |
| review-1.json | `items[2].explain.text` | explain Forty deaths in 5 years is 8 a year, 3.2% of the universe, each with a 75% loss. Dropping them adds about $0.032 \times 0.75 = 2.4\%$ a year. | correct | [SURV] (concepts A) |
| review-1.json | `items[3].prose` | After day $t$ a share returns +1%, −2% and +3%. | correct | [CLM] (concepts A) |
| review-1.json | `items[3].question` | What is its three-day forward return on row $t$, in %? | correct | [CLM] (concepts A) |
| review-1.json | `items[3].widget.answer` | key 0.019494 | correct | [CLM] (concepts A) |
| review-1.json | `items[3].widget.accept` | accept 1.95%: $1.01 \times 0.98 \times 1.03 - 1$. | correct | [CLM] (concepts A) |
| review-1.json | `items[3].widget.wrong[0]` | slip sum = 0.02 | correct | [CLM] (concepts A) |
| review-1.json | `items[3].feedback.correct` | feedback 1.95%. | correct | [CLM] (concepts A) |
| review-1.json | `items[3].feedback.generic` | feedback Not quite right. Compound the three growth factors. | correct | [CLM] (concepts A) |
| review-1.json | `items[3].feedback.byKey.sum` | feedback You added the returns. Over time they compound. | correct | [CLM] (concepts A) |
| review-1.json | `items[3].explain.text` | explain $1.01 \times 0.98 \times 1.03 = 1.019494$, so 1.95%. Adding gives 2.00%, close but wrong. | correct | [CLM] (concepts A) |
| review-1.json | `items[4].prose` | A share listed on 3 March 2021 and died on 9 September 2022. Another listed in 2019 and is listed today. A third died in 2020. | correct | [PIT] |
| review-1.json | `items[4].question` | Which belong in a point-in-time universe on 1 June 2021, if each passes the £5m filter? Select all that apply. | correct | [PIT] |
| review-1.json | `items[4].widget.options[0].text` | key option The share listed on 3 March 2021 | correct | [PIT] |
| review-1.json | `items[4].widget.options[1].text` | key option The share listed since 2019 | correct | [PIT] |
| review-1.json | `items[4].widget.options[2].text` | wrong option The share that died in 2020 | correct | [PIT] |
| review-1.json | `items[4].widget.options[2].why` | why It stopped trading in 2020, so nobody could hold it in June 2021. | correct | [PIT] |
| review-1.json | `items[4].feedback.correct` | feedback Both shares that traded on that date. | correct | [PIT] |
| review-1.json | `items[4].feedback.generic` | feedback Not quite right. Ask which shares were listed on 1 June 2021, with 60 days of trading. | correct | [PIT] |
| review-1.json | `items[4].explain.text` | explain On 1 June 2021 the March listing has about 63 trading days, so it passes. Its 2022 death does not matter in 2021. The 2020 death is long gone. | correct | [PIT] |
| review-1.json | `items[5].prose` | A share closes at £150. The next day it splits two for one, pays a dividend of £0.75 per new share, and closes at £74.25. | correct | [RET] (concepts A) |
| review-1.json | `items[5].question` | What is that day's total return, in %? | correct | [RET] (concepts A) |
| review-1.json | `items[5].widget.answer` | key 0.0 | correct | [RET] (concepts A) |
| review-1.json | `items[5].widget.accept` | accept 0%: $2 \times (74.25 + 0.75)/150 - 1 = 0$. | correct | [RET] (concepts A) |
| review-1.json | `items[5].widget.wrong[0]` | slip nodiv = -0.01 | correct | [RET] (concepts A) |
| review-1.json | `items[5].widget.wrong[1]` | slip raw = -0.505 | correct | [RET] (concepts A) |
| review-1.json | `items[5].feedback.correct` | feedback 0%: wealth is unchanged. | correct | [RET] (concepts A) |
| review-1.json | `items[5].feedback.generic` | feedback Not quite right. Multiply by the split ratio and add the dividend per new share. | correct | [RET] (concepts A) |
| review-1.json | `items[5].feedback.byKey.nodiv` | feedback You forgot the dividend: two shares also pay £1.50 in cash. | correct | [RET] (concepts A) |
| review-1.json | `items[5].feedback.byKey.raw` | feedback That is the raw-close change. The holder has two shares. | correct | [RET] (concepts A) |
| review-1.json | `items[5].explain.text` | explain Two new shares at £74.25 plus £0.75 cash each make £150, the value held before. The return is 0, whatever the raw close says. | correct | [RET] (concepts A) |
| review-1.json | `items[6].prose` | `L` is a frame of daily log returns. | correct | [PANDAS] |
| review-1.json | `items[6].question` | Which line gives the five-day forward log return on row $t$, days $t + 1$ to $t + 5$? | correct | [PANDAS] |
| review-1.json | `items[6].widget.options[0].text` | key option `L.rolling(5).sum().shift(-5)` | correct | [PANDAS] |
| review-1.json | `items[6].widget.options[1].text` | wrong option `L.rolling(5).sum().shift(-4)` | correct | [PANDAS] |
| review-1.json | `items[6].widget.options[1].why` | why Row $t$ then covers days $t$ to $t + 4$, including day $t$, which the signal also uses. | correct | [PANDAS] |
| review-1.json | `items[6].widget.options[2].text` | wrong option `L.rolling(5).sum()` | correct | [PANDAS] |
| review-1.json | `items[6].widget.options[2].why` | why That is the past five days, ending on $t$: a signal, not a forward return. | correct | [PANDAS] |
| review-1.json | `items[6].widget.options[3].text` | wrong option `L.shift(-1).rolling(5).sum()` | correct | [PANDAS] |
| review-1.json | `items[6].widget.options[3].why` | why That window ends on day $t + 1$ and starts on $t - 3$: mostly the past. | correct | [PANDAS] |
| review-1.json | `items[6].feedback.correct` | feedback The window ending on $t + 5$, moved back to row $t$. | correct | [PANDAS] |
| review-1.json | `items[6].feedback.generic` | feedback Not quite right. List the days row $t$ covers in each line. | correct | [PANDAS] |
| review-1.json | `items[6].explain.text` | explain `rolling(5)` on row $t + 5$ covers $t + 1$ to $t + 5$; `shift(-5)` moves it to row $t$. One row less and day $t$ is inside the window. | correct | [PANDAS] |
| review-1.json | `items[7].prose` | Edge case. On row $t$ a study holds three shares equally for five days. X returns +4% and Y −2% over the window. Z returns +3% and then −50% on its... | correct | [CLM]; [SURV] (concepts A) |
| review-1.json | `items[7].question` | What is the portfolio's five-day forward return, in %? | correct | [CLM]; [SURV] (concepts A) |
| review-1.json | `items[7].widget.answer` | key -0.155 | correct | [CLM]; [SURV] (concepts A) |
| review-1.json | `items[7].widget.accept` | accept −15.5%: $(0.04 - 0.02 - 0.485)/3$. | correct | [CLM]; [SURV] (concepts A) |
| review-1.json | `items[7].widget.wrong[0]` | slip drop = 0.01 | correct | [CLM]; [SURV] (concepts A) |
| review-1.json | `items[7].widget.wrong[1]` | slip last = -0.16 | correct | [CLM]; [SURV] (concepts A) |
| review-1.json | `items[7].widget.wrong[2]` | slip sign = 0.155 | correct | [CLM]; [SURV] (concepts A) |
| review-1.json | `items[7].feedback.correct` | feedback −15.5%: Z's death is inside the window. | correct | [CLM]; [SURV] (concepts A) |
| review-1.json | `items[7].feedback.generic` | feedback Not quite right. Compound Z's two days, then average the three forward returns. | correct | [CLM]; [SURV] (concepts A) |
| review-1.json | `items[7].feedback.byKey.drop` | feedback You dropped Z because its window has NaN. Its holder still lost 48.5%. | correct | [CLM]; [SURV] (concepts A) |
| review-1.json | `items[7].feedback.byKey.last` | feedback You used −50% for Z. It gained 3% first: $1.03 \times 0.50 - 1 = -0.485$. | correct | [CLM]; [SURV] (concepts A) |
| review-1.json | `items[7].feedback.byKey.sign` | feedback Z's −48.5% pulls the average of +4%, −2% and −48.5% below zero. A positive 15.5% books the portfolio's loss as a gain. | correct | [CLM]; [SURV] (concepts A) |
| review-1.json | `items[7].explain.text` | explain Z's forward return compounds to its death: $1.03 \times 0.50 - 1 = -0.485$. Averaged with +4% and −2% it gives −15.5%. Dropping Z would report +1%. | correct | [CLM]; [SURV] (concepts A) |
| review-1.json | `items[8].prose` | A share traded £1m a day for a long time, then £10m a day from day 1 of a new contract. The rule uses the trailing 60-day mean, today included, and... | correct | trailing mean (60 + 9k)/60 >= 5 (concepts A) |
| review-1.json | `items[8].question` | On which day at £10m does the share first pass the filter? | correct | trailing mean (60 + 9k)/60 >= 5 (concepts A) |
| review-1.json | `items[8].widget.answer` | key 27 | correct | trailing mean (60 + 9k)/60 >= 5 (concepts A) |
| review-1.json | `items[8].widget.accept` | accept Day 27: $(33 \times 1 + 27 \times 10)/60 = 5.05$; day 26 gives 4.90. | correct | trailing mean (60 + 9k)/60 >= 5 (concepts A) |
| review-1.json | `items[8].widget.wrong[0]` | slip thirty = 30 | correct | trailing mean (60 + 9k)/60 >= 5 (concepts A) |
| review-1.json | `items[8].widget.wrong[1]` | slip one = 1 | correct | trailing mean (60 + 9k)/60 >= 5 (concepts A) |
| review-1.json | `items[8].feedback.correct` | feedback Day 27. | correct | trailing mean (60 + 9k)/60 >= 5 (concepts A) |
| review-1.json | `items[8].feedback.generic` | feedback Not quite right. After $k$ days at £10m the mean is $(60 - k + 10k)/60$. | correct | trailing mean (60 + 9k)/60 >= 5 (concepts A) |
| review-1.json | `items[8].feedback.byKey.thirty` | feedback Half the window at £10m gives £5.5m, already above £5m. It passes earlier. | correct | trailing mean (60 + 9k)/60 >= 5 (concepts A) |
| review-1.json | `items[8].feedback.byKey.one` | feedback On day 1 the mean is $(59 + 10)/60 = £1.15$m. | correct | trailing mean (60 + 9k)/60 >= 5 (concepts A) |
| review-1.json | `items[8].explain.text` | explain After $k$ days the mean is $(60 + 9k)/60$, which reaches 5 at $k = 26.7$. Day 27 is the first whole day above £5m. A whole-sample mean would instea... | correct | trailing mean (60 + 9k)/60 >= 5 (concepts A) |
| review-2.json | `items[0].prose` | A share's total-return price was £40.00 252 trading days ago, £52.00 21 days ago and £49.00 today. | correct | [MOM] (concepts A) |
| review-2.json | `items[0].question` | What is its 12-minus-1 momentum, as a log return? | correct | [MOM] (concepts A) |
| review-2.json | `items[0].widget.answer` | key 0.2624 | correct | [MOM] (concepts A) |
| review-2.json | `items[0].widget.accept` | accept 0.2624, from $\ln(52/40)$ | correct | [MOM] (concepts A) |
| review-2.json | `items[0].widget.wrong[0]` | slip today = 0.2029 | correct | [MOM] (concepts A) |
| review-2.json | `items[0].widget.wrong[1]` | slip simple = 0.3 | correct | [MOM] (concepts A) |
| review-2.json | `items[0].feedback.correct` | feedback Correct. $\ln(52/40) = 0.2624$. | correct | [MOM] (concepts A) |
| review-2.json | `items[0].feedback.generic` | feedback Not quite. Use the prices at 252 and 21 days ago. | correct | [MOM] (concepts A) |
| review-2.json | `items[0].feedback.byKey.today` | feedback You used today's price. The window ends 21 days ago. | correct | [MOM] (concepts A) |
| review-2.json | `items[0].feedback.byKey.simple` | feedback That is the simple return. Our signal is the log return. | correct | [MOM] (concepts A) |
| review-2.json | `items[0].explain.text` | explain The window runs from the close 252 days ago to the close 21 days ago, so $m = \ln(52/40) = 0.2624$. Today's £49.00 is in the skipped month. | correct | [MOM] (concepts A) |
| review-2.json | `items[1].prose` | Last week three shares returned +6%, −1% and −7%, with no news on any of them. | correct | [REV] |
| review-2.json | `items[1].question` | Which share does the reversal signal score highest? | correct | [REV] |
| review-2.json | `items[1].widget.options[0].text` | key option The one that fell 7% | correct | [REV] |
| review-2.json | `items[1].widget.options[1].text` | wrong option The one that rose 6% | correct | [REV] |
| review-2.json | `items[1].widget.options[1].why` | why That is what momentum would favour. Reversal is minus the past week's return. | correct | [REV] |
| review-2.json | `items[1].widget.options[2].text` | wrong option The one that fell 1% | correct | [REV] |
| review-2.json | `items[1].widget.options[2].why` | why Minus −1% is 0.01; minus −7% is larger. | correct | [REV] |
| review-2.json | `items[1].feedback.correct` | feedback Correct. Reversal buys the biggest recent loser. | correct | [REV] |
| review-2.json | `items[1].feedback.generic` | feedback Not quite. The signal is minus the past five-day return. | correct | [REV] |
| review-2.json | `items[1].explain.text` | explain $v = -\sum \ln(1 + r)$, so the share that fell 7% scores about 0.073, the highest. The one that rose 6% scores about −0.058 and is sold. | correct | [REV] |
| review-2.json | `items[2].prose` | One date's momentum for seven shares: 0.2, NaN, 0.5, 0.2, 0.9, 0.1, 0.2. | correct | [NORM] (concepts A) |
| review-2.json | `items[2].question` | What is the rank score of each share with 0.2? | correct | [NORM] (concepts A) |
| review-2.json | `items[2].widget.answer` | key -0.1 | correct | [NORM] (concepts A) |
| review-2.json | `items[2].widget.accept` | accept −0.1 | correct | [NORM] (concepts A) |
| review-2.json | `items[2].widget.wrong[0]` | slip n7 = -0.1667 | correct | [NORM] (concepts A) |
| review-2.json | `items[2].widget.wrong[1]` | slip notie = -0.3 | correct | [NORM] (concepts A) |
| review-2.json | `items[2].widget.wrong[2]` | slip sign = 0.1 | correct | [NORM] (concepts A) |
| review-2.json | `items[2].feedback.correct` | feedback Correct. The three tied shares take rank 3, so $(3 - 1)/5 - 0.5 = -0.1$. | correct | [NORM] (concepts A) |
| review-2.json | `items[2].feedback.generic` | feedback Not quite. Drop the NaN, then average the tied ranks. | correct | [NORM] (concepts A) |
| review-2.json | `items[2].feedback.byKey.n7` | feedback You counted the NaN share, so $n = 7$. Only six shares are present. | correct | [NORM] (concepts A) |
| review-2.json | `items[2].feedback.byKey.notie` | feedback You gave the tied shares rank 2. They cover ranks 2, 3 and 4, so each takes 3. | correct | [NORM] (concepts A) |
| review-2.json | `items[2].feedback.byKey.sign` | feedback (3 − 1)/5 − 0.5 is 0.4 − 0.5, because 0.2 sits just below the middle rank. A positive 0.1 takes 0.5 − 0.4, the wrong way round. | correct | [NORM] (concepts A) |
| review-2.json | `items[2].explain.text` | explain Six shares are present: 0.1 is rank 1, the three 0.2s cover ranks 2 to 4 and take 3, then 0.5 and 0.9. With $n = 6$ the score is $(3 - 1)/5 - 0.5 =... | correct | [NORM] (concepts A) |
| review-2.json | `items[3].prose` | On a date a sector's three shares have momentum 0.08, 0.02 and NaN (not listed). | correct | sector demeaning; pandas skips NaN in a mean |
| review-2.json | `items[3].question` | What is the demeaned value of the share with 0.08? | correct | sector demeaning; pandas skips NaN in a mean |
| review-2.json | `items[3].widget.answer` | key 0.03 | correct | sector demeaning; pandas skips NaN in a mean |
| review-2.json | `items[3].widget.accept` | accept 0.03 | correct | sector demeaning; pandas skips NaN in a mean |
| review-2.json | `items[3].widget.wrong[0]` | slip zero = 0.0467 | correct | sector demeaning; pandas skips NaN in a mean |
| review-2.json | `items[3].feedback.correct` | feedback Correct. The mean of the two present shares is 0.05. | correct | sector demeaning; pandas skips NaN in a mean |
| review-2.json | `items[3].feedback.generic` | feedback Not quite. Average only the shares present. | correct | sector demeaning; pandas skips NaN in a mean |
| review-2.json | `items[3].feedback.byKey.zero` | feedback You counted the NaN as 0, so the mean became 0.033. A missing share is skipped. | correct | sector demeaning; pandas skips NaN in a mean |
| review-2.json | `items[3].explain.text` | explain pandas skips NaN in the mean, so the sector mean is $(0.08 + 0.02)/2 = 0.05$. The share scores $0.03$, and the unlisted share stays NaN. | correct | sector demeaning; pandas skips NaN in a mean |
| review-2.json | `items[4].prose` | On our panel the rank autocorrelation at lag 5 is 0.98 for momentum and −0.03 for reversal. Both are rebalanced weekly. | correct | turnover follows the rank autocorrelation |
| review-2.json | `items[4].question` | What does this predict? | correct | turnover follows the rank autocorrelation |
| review-2.json | `items[4].widget.options[0].text` | key option The reversal book replaces most of its positions each week; the momentum book changes a few | correct | turnover follows the rank autocorrelation |
| review-2.json | `items[4].widget.options[1].text` | wrong option Reversal predicts better, since its ranking is fresher | correct | turnover follows the rank autocorrelation |
| review-2.json | `items[4].widget.options[1].why` | why Autocorrelation measures how fast the ranking changes, not how well it predicts. | correct | turnover follows the rank autocorrelation |
| review-2.json | `items[4].widget.options[2].text` | wrong option Both trade about the same, since both rebalance weekly | correct | turnover follows the rank autocorrelation |
| review-2.json | `items[4].widget.options[2].why` | why The rebalance date is the same, but momentum's ranking has barely moved by then. | correct | turnover follows the rank autocorrelation |
| review-2.json | `items[4].feedback.correct` | feedback Correct. A ranking that reshuffles each week forces trades each week. | correct | turnover follows the rank autocorrelation |
| review-2.json | `items[4].feedback.generic` | feedback Not quite. Ask how much the ranking changes between rebalances. | correct | turnover follows the rank autocorrelation |
| review-2.json | `items[4].explain.text` | explain A lag-5 value near 0 means next week's reversal ranking is close to unrelated to this week's. So most positions change at each rebalance, and costs... | correct | turnover follows the rank autocorrelation |
| review-2.json | `items[5].prose` | A spy test changes every return after 1 June and checks that the momentum signal on 1 June does not move. | correct | [PANDAS] (window ends recomputed: centred 231 reaches 115 ahead) |
| review-2.json | `items[5].question` | Which version passes? | correct | [PANDAS] (window ends recomputed: centred 231 reaches 115 ahead) |
| review-2.json | `items[5].widget.options[0].text` | key option `np.log1p(ret).rolling(231, min_periods=200).sum().shift(21)` | correct | [PANDAS] (window ends recomputed: centred 231 reaches 115 ahead) |
| review-2.json | `items[5].widget.options[1].text` | wrong option `np.log1p(ret).rolling(231, min_periods=200).sum().shift(-21)` | correct | [PANDAS] (window ends recomputed: centred 231 reaches 115 ahead) |
| review-2.json | `items[5].widget.options[1].why` | why A negative shift moves later sums onto 1 June, so the changed returns reach it. | correct | [PANDAS] (window ends recomputed: centred 231 reaches 115 ahead) |
| review-2.json | `items[5].widget.options[2].text` | wrong option `np.log1p(ret).rolling(231, center=True).sum().shift(21)` | correct | [PANDAS] (window ends recomputed: centred 231 reaches 115 ahead) |
| review-2.json | `items[5].widget.options[2].why` | why A centred window reaches 115 days past its row, which after the shift still passes 1 June. | correct | [PANDAS] (window ends recomputed: centred 231 reaches 115 ahead) |
| review-2.json | `items[5].widget.options[3].text` | wrong option `np.log1p(ret).sum()`, the whole history | correct | [PANDAS] (window ends recomputed: centred 231 reaches 115 ahead) |
| review-2.json | `items[5].widget.options[3].why` | why A whole-history sum uses every date, so any change moves it. | correct | [PANDAS] (window ends recomputed: centred 231 reaches 115 ahead) |
| review-2.json | `items[5].feedback.correct` | feedback Correct. It uses nothing after 21 days before the date. | correct | [PANDAS] (window ends recomputed: centred 231 reaches 115 ahead) |
| review-2.json | `items[5].feedback.generic` | feedback Not quite. Find the version whose window ends before the date. | correct | [PANDAS] (window ends recomputed: centred 231 reaches 115 ahead) |
| review-2.json | `items[5].explain.text` | explain A trailing window shifted down by 21 ends on day $t - 21$, so changes after $t$ cannot reach it. A centred window looks 115 days ahead of its row; ... | correct | [PANDAS] (window ends recomputed: centred 231 reaches 115 ahead) |
| review-2.json | `items[6].prose` | A colleague's "neutralised" momentum sums to exactly 0 within every sector on every date, but still correlates 0.15 with beta across shares. | correct | [OLS] |
| review-2.json | `items[6].question` | What did the colleague most likely do? | correct | [OLS] |
| review-2.json | `items[6].widget.options[0].text` | key option Demeaned by sector only, with no beta column | correct | [OLS] |
| review-2.json | `items[6].widget.options[1].text` | wrong option Regressed on beta only | correct | [OLS] |
| review-2.json | `items[6].widget.options[1].why` | why A beta-only residual would have zero correlation with beta and need not sum to 0 by sector. | correct | [OLS] |
| review-2.json | `items[6].widget.options[2].text` | wrong option Used too few shares on each date | correct | [OLS] |
| review-2.json | `items[6].widget.options[2].why` | why Too few shares gives NaN, not a residual with leftover beta. | correct | [OLS] |
| review-2.json | `items[6].widget.options[3].text` | wrong option Nothing: rounding error | correct | [OLS] |
| review-2.json | `items[6].widget.options[3].why` | why A correlation of 0.15 is far beyond rounding. Least squares residuals are exactly uncorrelated with each regressor. | correct | [OLS] |
| review-2.json | `items[6].feedback.correct` | feedback Correct. Each regressor leaves its own trace: sectors sum to 0, beta correlation is 0. | correct | [OLS] |
| review-2.json | `items[6].feedback.generic` | feedback Not quite. Each column in the regression makes the residual orthogonal to that column. | correct | [OLS] |
| review-2.json | `items[6].explain.text` | explain Residuals are orthogonal to every column in the regression. Sector sums of 0 show the dummies were there; a 0.15 correlation with beta shows the be... | correct | [OLS] |
| review-2.json | `items[7].prose` | With $n$ shares on a date, one outlier and $n - 1$ equal values give the outlier the largest possible z-score, $(n - 1)/\sqrt n$, using the sample sd. | correct | [NORM] ((n-1)/sqrt(n), concepts A) |
| review-2.json | `items[7].question` | What is the smallest $n$ for which the clip at 3 can bite? | correct | [NORM] ((n-1)/sqrt(n), concepts A) |
| review-2.json | `items[7].widget.answer` | key 11 | correct | [NORM] ((n-1)/sqrt(n), concepts A) |
| review-2.json | `items[7].widget.accept` | accept 11: $10/\sqrt{11} = 3.015$, while $9/\sqrt{10} = 2.846$ | correct | [NORM] ((n-1)/sqrt(n), concepts A) |
| review-2.json | `items[7].widget.wrong[0]` | slip ten = 10 | correct | [NORM] ((n-1)/sqrt(n), concepts A) |
| review-2.json | `items[7].widget.wrong[1]` | slip nine = 9 | correct | [NORM] ((n-1)/sqrt(n), concepts A) |
| review-2.json | `items[7].feedback.correct` | feedback Correct. At 11 shares the bound passes 3 for the first time. | correct | [NORM] ((n-1)/sqrt(n), concepts A) |
| review-2.json | `items[7].feedback.generic` | feedback Not quite. Try $n = 10$ and $n = 11$ in $(n - 1)/\sqrt n$. | correct | [NORM] ((n-1)/sqrt(n), concepts A) |
| review-2.json | `items[7].feedback.byKey.ten` | feedback At 10 the bound is $9/\sqrt{10} = 2.846$, still under 3. | correct | [NORM] ((n-1)/sqrt(n), concepts A) |
| review-2.json | `items[7].feedback.byKey.nine` | feedback At 9 the bound is $8/3 = 2.67$. | correct | [NORM] ((n-1)/sqrt(n), concepts A) |
| review-2.json | `items[7].explain.text` | explain $(n - 1)/\sqrt n$ is 2.846 at $n = 10$ and 3.015 at $n = 11$. So on small dates the clip never acts, and on a 200-share date it can. Our lesson's e... | correct | [NORM] ((n-1)/sqrt(n), concepts A) |
| review-2.json | `items[8].prose` | In another market an overshoot loses half of itself every 2 days. | correct | [REV] (concepts A) |
| review-2.json | `items[8].question` | What share of an overshoot is left after one day? | correct | [REV] (concepts A) |
| review-2.json | `items[8].widget.answer` | key 0.7071 | correct | [REV] (concepts A) |
| review-2.json | `items[8].widget.accept` | accept 70.7%: $\phi^2 = 0.5$ gives $\phi = \sqrt{0.5} = 0.7071$ | correct | [REV] (concepts A) |
| review-2.json | `items[8].widget.wrong[0]` | slip lin = 0.75 | correct | [REV] (concepts A) |
| review-2.json | `items[8].feedback.correct` | feedback Correct. $\sqrt{0.5} = 0.7071$, so 70.7% is left after a day. | correct | [REV] (concepts A) |
| review-2.json | `items[8].feedback.generic` | feedback Not quite. Solve $\phi^2 = 0.5$. | correct | [REV] (concepts A) |
| review-2.json | `items[8].feedback.byKey.lin` | feedback You took 25 points off a day. The decay is a fixed share of what is left: $\phi^2 = 0.5$. | correct | [REV] (concepts A) |
| review-2.json | `items[8].explain.text` | explain $\phi^2 = 0.5$ gives $\phi = \sqrt{0.5} = 0.7071$, and $\ln 0.5 / \ln 0.7071 = 2$ days. A fade this fast suits a shorter reversal window than five ... | correct | [REV] (concepts A) |
| review-3.json | `items[0].prose` | Six shares on one date. Their signal ranks are 1 to 6 in order, and their next-month return ranks are 3, 1, 2, 6, 4, 5. | correct | [IC] (concepts A) |
| review-3.json | `items[0].question` | What is the rank IC on this date? Give 3 decimal places. | correct | [IC] (concepts A) |
| review-3.json | `items[0].widget.answer` | key 0.657 | correct | [IC] (concepts A) |
| review-3.json | `items[0].widget.accept` | accept 0.657: $\sum d^2 = 12$ and $1 - 72/210 = 0.657$. | correct | [IC] (concepts A) |
| review-3.json | `items[0].widget.wrong[0]` | slip sumd = 12 | correct | [IC] (concepts A) |
| review-3.json | `items[0].feedback.correct` | feedback $\sum d^2 = 12$, so $1 - 6 \times 12/210 = 0.657$. | correct | [IC] (concepts A) |
| review-3.json | `items[0].feedback.generic` | feedback Not quite. Square the six rank differences, add them, and use $1 - 6\sum d^2/(n(n^2 - 1))$. | correct | [IC] (concepts A) |
| review-3.json | `items[0].feedback.byKey.sumd` | feedback That is $\sum d^2$. Put it into the formula. | correct | [IC] (concepts A) |
| review-3.json | `items[0].explain.text` | explain The differences are $2, -1, -1, 2, -1, -1$, so $\sum d^2 = 12$. Then $1 - 72/210 = 0.657$. One date of six shares is a very noisy estimate of a sig... | correct | [IC] (concepts A) |
| review-3.json | `items[1].prose` | A signal's quintiles earn 0.3%, 0.5%, 0.6%, 0.9% and 1.3% a month on average. | correct | [SORT] |
| review-3.json | `items[1].question` | What should the note report? | correct | [SORT] |
| review-3.json | `items[1].widget.options[0].text` | key option A spread of 1.0% a month before costs, and a monotone staircase | correct | [SORT] |
| review-3.json | `items[1].widget.options[1].text` | wrong option A return of 1.3% a month, from Q5 | correct | [SORT] |
| review-3.json | `items[1].widget.options[1].why` | why Q5 alone is a long-only bet that includes the market's return. The signal's spread is Q5 − Q1. | correct | [SORT] |
| review-3.json | `items[1].widget.options[2].text` | wrong option A spread of 1.0% a month after costs | correct | [SORT] |
| review-3.json | `items[1].widget.options[2].why` | why Nothing has been charged yet. A quintile spread is before costs. | correct | [SORT] |
| review-3.json | `items[1].widget.options[3].text` | wrong option A spread of 1.0% a month, not monotone | correct | [SORT] |
| review-3.json | `items[1].widget.options[3].why` | why Every step rises: 0.2, 0.1, 0.3 and 0.4 points. The staircase is monotone. | correct | [SORT] |
| review-3.json | `items[1].feedback.correct` | feedback 1.0% a month before costs, rising at every step. | correct | [SORT] |
| review-3.json | `items[1].feedback.generic` | feedback Not quite. Subtract Q1 from Q5, check every step, and say what the number excludes. | correct | [SORT] |
| review-3.json | `items[1].explain.text` | explain The spread is $1.3\% - 0.3\% = 1.0\%$ a month, and each step rises, so the staircase is monotone. It is a return before costs, from two equal-weigh... | correct | [SORT] |
| review-3.json | `items[2].prose` | A planted signal component keeps 0.97 of itself each day. | correct | [REV]; [DECAY] (concepts A) |
| review-3.json | `items[2].question` | What is its half-life in trading days? Give 1 decimal place. | correct | [REV]; [DECAY] (concepts A) |
| review-3.json | `items[2].widget.answer` | key 22.8 | correct | [REV]; [DECAY] (concepts A) |
| review-3.json | `items[2].widget.accept` | accept 22.8: $\ln 0.5/\ln 0.97 = 22.76$. | correct | [REV]; [DECAY] (concepts A) |
| review-3.json | `items[2].widget.wrong[0]` | slip linear = 16.7 | correct | [REV]; [DECAY] (concepts A) |
| review-3.json | `items[2].widget.wrong[1]` | slip inverse = 33.3 | correct | [REV]; [DECAY] (concepts A) |
| review-3.json | `items[2].feedback.correct` | feedback $\ln 0.5/\ln 0.97 = 22.8$ days, about a month. | correct | [REV]; [DECAY] (concepts A) |
| review-3.json | `items[2].feedback.generic` | feedback Not quite. Solve $0.97^k = 0.5$ with logs. | correct | [REV]; [DECAY] (concepts A) |
| review-3.json | `items[2].feedback.byKey.linear` | feedback You took off 3% in equal steps, $0.5/0.03$. Decay compounds, so it takes longer. | correct | [REV]; [DECAY] (concepts A) |
| review-3.json | `items[2].feedback.byKey.inverse` | feedback That is $1/0.03$, not the time to halve. | correct | [REV]; [DECAY] (concepts A) |
| review-3.json | `items[2].explain.text` | explain $k = \ln 0.5/\ln 0.97 = -0.693/-0.0305 = 22.8$ trading days. A signal like that suits monthly rebalancing. Its IC should rise with the horizon up t... | imprecise | finding 5: for phi = 0.97 the IC by horizon, (1 - phi^h)/((1 - phi) sqrt h), peaks at h = 41 days and then falls like 1/sqrt h (57% of the peak at 252 days), as l10 s8 says (concepts A) |
| review-3.json | `items[3].prose` | Two standardised signals have ICs 0.03 and 0.01 and correlate at 0.2. We weight them 0.75 and 0.25. | correct | [MIX] (concepts A) |
| review-3.json | `items[3].question` | What IC does the mix formula predict? Give 4 decimal places. | correct | [MIX] (concepts A) |
| review-3.json | `items[3].widget.answer` | key 0.0299 | correct | [MIX] (concepts A) |
| review-3.json | `items[3].widget.accept` | accept 0.0299: $0.025/\sqrt{0.7}$. | correct | [MIX] (concepts A) |
| review-3.json | `items[3].widget.wrong[0]` | slip average = 0.025 | correct | [MIX] (concepts A) |
| review-3.json | `items[3].widget.wrong[1]` | slip norho = 0.0316 | correct | [MIX] (concepts A) |
| review-3.json | `items[3].feedback.correct` | feedback $0.025/\sqrt{0.5625 + 0.0625 + 0.075} = 0.025/0.837 = 0.0299$. | correct | [MIX] (concepts A) |
| review-3.json | `items[3].feedback.generic` | feedback Not quite. Numerator $0.75 \times 0.03 + 0.25 \times 0.01$; denominator $\sqrt{w_1^2 + w_2^2 + 2w_1w_2\rho}$. | correct | [MIX] (concepts A) |
| review-3.json | `items[3].feedback.byKey.average` | feedback That is the numerator alone. Divide by the mix's sd. | correct | [MIX] (concepts A) |
| review-3.json | `items[3].feedback.byKey.norho` | feedback You left out the $2w_1w_2\rho$ term. The signals correlate at 0.2. | correct | [MIX] (concepts A) |
| review-3.json | `items[3].explain.text` | explain The numerator is $0.0225 + 0.0025 = 0.025$ and the variance is $0.5625 + 0.0625 + 2 \times 0.1875 \times 0.2 = 0.7$. So $IC_c = 0.025/0.837 = 0.029... | correct | [MIX] (concepts A) |
| review-3.json | `items[4].prose` | A signal's IC is measured every day against the next 5-day return, over 1,000 days. The t statistic is 6.1. | correct | [TSTAT] (concepts A) |
| review-3.json | `items[4].question` | Roughly what t statistic would dates 5 days apart give? Give 2 decimal places. | correct | [TSTAT] (concepts A) |
| review-3.json | `items[4].widget.answer` | key 2.73 | correct | [TSTAT] (concepts A) |
| review-3.json | `items[4].widget.accept` | accept About 2.73: $6.1/\sqrt5$. | correct | [TSTAT] (concepts A) |
| review-3.json | `items[4].widget.wrong[0]` | slip divide = 1.22 | correct | [TSTAT] (concepts A) |
| review-3.json | `items[4].widget.wrong[1]` | slip same = 6.1 | correct | [TSTAT] (concepts A) |
| review-3.json | `items[4].feedback.correct` | feedback $6.1/\sqrt 5 = 2.73$. | correct | [TSTAT] (concepts A) |
| review-3.json | `items[4].feedback.generic` | feedback Not quite. Overlap inflates the t statistic by about the square root of the horizon. | correct | [TSTAT] (concepts A) |
| review-3.json | `items[4].feedback.byKey.divide` | feedback You divided by 5. The inflation is $\sqrt5$, since the t statistic grows with $\sqrt n$. | correct | [TSTAT] (concepts A) |
| review-3.json | `items[4].feedback.byKey.same` | feedback Daily dates share 4 of their 5 return days, so they are not independent. | correct | [TSTAT] (concepts A) |
| review-3.json | `items[4].explain.text` | explain Neighbouring daily ICs share 4 of their 5 return days, so 1,000 dates carry about 200 dates' evidence. The t statistic grows with $\sqrt n$, so it ... | correct | [TSTAT] (concepts A) |
| review-3.json | `items[5].prose` | A colleague's decile study fixes its cut points from all ten years of signal values. In 2009 the top decile holds 4% of the shares; in 2021 it hold... | correct | [SORT] |
| review-3.json | `items[5].question` | What is the fix? | correct | [SORT] |
| review-3.json | `items[5].widget.options[0].text` | key option Compute the cut points on each date from that date's shares only | correct | [SORT] |
| review-3.json | `items[5].widget.options[1].text` | wrong option Use the whole sample's median instead of its deciles | correct | [SORT] [round 1 fix text] |
| review-3.json | `items[5].widget.options[1].why` | why Any cut point from the whole sample uses later values, and the bucket sizes still follow the market. | correct | [SORT] |
| review-3.json | `items[5].widget.options[2].text` | wrong option Drop the dates where a bucket is too large | correct | [SORT] |
| review-3.json | `items[5].widget.options[2].why` | why Dropping dates hides the symptom and keeps the look-ahead in the rest. | correct | [SORT] |
| review-3.json | `items[5].widget.options[3].text` | wrong option Use quintiles, which are coarser | correct | [SORT] |
| review-3.json | `items[5].widget.options[3].why` | why Coarser whole-sample cut points have the same two faults. | correct | [SORT] |
| review-3.json | `items[5].feedback.correct` | feedback Each date's ranks set that date's buckets. | correct | [SORT] |
| review-3.json | `items[5].feedback.generic` | feedback Not quite. Ask which data the cut points should come from. | correct | [SORT] |
| review-3.json | `items[5].explain.text` | explain Cut points from each date's own shares use only what was known then. Every bucket then holds a tenth of that date's shares, whatever the market did... | correct | [SORT] [round 1 fix text] |
| review-3.json | `items[6].prose` | A signal's mean IC is 0.010 at 1 day, 0.022 at 5 days and 0.045 at 21 days, each on dates a horizon apart. | correct | [DECAY] |
| review-3.json | `items[6].question` | What do these numbers say? | correct | [DECAY] |
| review-3.json | `items[6].widget.options[0].text` | key option The edge persists: $IC_h/\sqrt h$ stays near 0.010 at every horizon | correct | [DECAY] |
| review-3.json | `items[6].widget.options[1].text` | wrong option The signal is strongest at 21 days | correct | [DECAY] |
| review-3.json | `items[6].widget.options[1].why` | why You compared ICs across horizons directly. A persistent edge grows like $\sqrt h$: $0.045/\sqrt{21} = 0.0098$. | correct | [DECAY] |
| review-3.json | `items[6].widget.options[2].text` | wrong option The edge decays, since the IC per day falls | correct | [DECAY] |
| review-3.json | `items[6].widget.options[2].why` | why The IC divided by $\sqrt h$ is 0.0100, 0.0098 and 0.0098: flat, not falling. | correct | [DECAY] |
| review-3.json | `items[6].widget.options[3].text` | wrong option The 21-day figure is inflated by overlap | correct | [DECAY] |
| review-3.json | `items[6].widget.options[3].why` | why Each horizon uses dates a horizon apart, so none of the windows overlap. | correct | [DECAY] |
| review-3.json | `items[6].feedback.correct` | feedback Flat $IC_h/\sqrt h$ means a persistent edge. | correct | [DECAY] |
| review-3.json | `items[6].feedback.generic` | feedback Not quite. Divide each IC by the square root of its horizon. | correct | [DECAY] |
| review-3.json | `items[6].explain.text` | explain $0.010/1$, $0.022/\sqrt5 = 0.0098$, $0.045/\sqrt{21} = 0.0098$: flat. The edge per unit of time is the same at every horizon. The choice of horizon... | correct | [DECAY] |
| review-3.json | `items[7].prose` | A researcher tries 11 combination weights on five years of weekly data, keeps the best, and reports its IC on the same five years. | correct | [SEL] |
| review-3.json | `items[7].question` | What should the report do instead? | correct | [SEL] |
| review-3.json | `items[7].widget.options[0].text` | key option Choose the weight on a research period and report the IC on the dates after it | correct | [SEL] |
| review-3.json | `items[7].widget.options[1].text` | wrong option Try more weights, so the best one is more precise | correct | [SEL] |
| review-3.json | `items[7].widget.options[1].why` | why More tries make the best in-sample number more optimistic, not more honest. | correct | [SEL] |
| review-3.json | `items[7].widget.options[2].text` | wrong option Report the average IC of all 11 weights | correct | [SEL] |
| review-3.json | `items[7].widget.options[2].why` | why That avoids picking the best, but it is not the IC of any strategy anyone would run. | correct | [SEL] |
| review-3.json | `items[7].widget.options[3].text` | wrong option Use ten years of data, then report as before | correct | [SEL] |
| review-3.json | `items[7].widget.options[3].why` | why More data shrinks the luck but does not remove it. The choice is still scored on its own data. | correct | [SEL] |
| review-3.json | `items[7].feedback.correct` | feedback Chosen on one period, judged on another. | correct | [SEL] |
| review-3.json | `items[7].feedback.generic` | feedback Not quite. Ask what the reported IC was scored on. | correct | [SEL] |
| review-3.json | `items[7].explain.text` | explain The best of 11 weights on one sample includes the luck of that sample. Scoring it on dates the choice never saw removes that luck. On the course's ... | correct | [SEL] |
| review-3.json | `items[8].prose` | A signal has a mean IC of 0.02 across 400 shares, rebalanced weekly. | correct | Grinold and Kahn ch. 6 (concepts A) |
| review-3.json | `items[8].question` | What information ratio does the fundamental law suggest, as an upper bound? Give 2 decimal places. | correct | Grinold and Kahn ch. 6 (concepts A) |
| review-3.json | `items[8].widget.answer` | key 2.88 | correct | Grinold and Kahn ch. 6 (concepts A) |
| review-3.json | `items[8].widget.accept` | accept 2.88: $0.02\sqrt{400 \times 52} = 0.02 \times 144.2$. | correct | Grinold and Kahn ch. 6 (concepts A) |
| review-3.json | `items[8].widget.wrong[0]` | slip noweeks = 0.4 | correct | Grinold and Kahn ch. 6 (concepts A) |
| review-3.json | `items[8].widget.wrong[1]` | slip noshares = 0.14 | correct | Grinold and Kahn ch. 6 (concepts A) |
| review-3.json | `items[8].feedback.correct` | feedback Breadth is $400 \times 52 = 20800$, and $0.02 \times 144.2 = 2.88$. | correct | Grinold and Kahn ch. 6 (concepts A) |
| review-3.json | `items[8].feedback.generic` | feedback Not quite. Breadth is shares times rebalances a year; take its square root. | correct | Grinold and Kahn ch. 6 (concepts A) |
| review-3.json | `items[8].feedback.byKey.noweeks` | feedback You used one date's shares. There are 52 dates a year. | correct | Grinold and Kahn ch. 6 (concepts A) |
| review-3.json | `items[8].feedback.byKey.noshares` | feedback You used the dates only. Each date is 400 bets. | correct | Grinold and Kahn ch. 6 (concepts A) |
| review-3.json | `items[8].explain.text` | explain $0.02 \times \sqrt{20800} = 2.88$. Real books fall well short: shares move together, weekly trading costs money, and the IC itself is uncertain. Tr... | correct | Grinold and Kahn ch. 6 (concepts A) |
| homework-1.json | `items[0].prose` | Put level 1 together. `clean_panel` turns a vendor's raw files into the returns a study may use. Keep a total return on day $t$ only if the share w... | correct | [GRADER]; [PIT] |
| homework-1.json | `items[0].question` | Complete `clean_panel(raw_close, split, dividend, listed, min_adv_gbp, adv_gbp)`. | correct | [GRADER]; [PIT] |
| homework-1.json | `items[0].widget.solution` | code model solution: def clean_panel(raw_close, split, dividend, listed, min_adv_gbp, adv_gbp, window=60): ... | correct | [GRADER]; [PIT] |
| homework-1.json | `items[0].widget.how` | how Check runs 8 hidden tests on a six-day hand panel with `window=2`: a split (A), a late listing (B), a death at −80% (C) and an illiquid share (D). ... | correct | [GRADER]; [PIT] |
| homework-1.json | `items[0].widget.tests` | code 8 hidden tests; the solution passes and the starter fails | correct | [GRADER]; [PIT] |
| homework-1.json | `items[0].widget.mutants[0]` | mutant the mask not shifted: first fails test 1 | correct | [GRADER]; [PIT] [round 1 fix text] |
| homework-1.json | `items[0].widget.mutants[1]` | mutant shift(-1): first fails test 1 | correct | [GRADER]; [PIT] [round 1 fix text] |
| homework-1.json | `items[0].widget.mutants[2]` | mutant the last listed day dropped: first fails test 1 | correct | [GRADER]; [PIT] [round 1 fix text] |
| homework-1.json | `items[0].widget.mutants[3]` | mutant a daily volume frame averaged into one figure: first fails test 4 | correct | [GRADER]; [PIT] [round 1 fix text] |
| homework-1.json | `items[0].feedback.correct` | feedback Raw files in, an honest returns panel out. | correct | [GRADER]; [PIT] |
| homework-1.json | `items[0].feedback.generic` | feedback Some tests failed. Build the mask from listing and volume, shift it one day, and keep total returns only where it is True. | correct | [GRADER]; [PIT] |
| homework-1.json | `items[0].feedback.byKey.test-1` | feedback Check the hand table. Keep day $t$'s return only if the share was in the universe at $t - 1$: `shift(1)` the mask. C's −80% on its last day stays. | correct | [GRADER]; [PIT] [round 1 fix text] |
| homework-1.json | `items[0].feedback.byKey.test-4` | feedback With a daily volume frame, pass it as `volume_gbp` in the panel dict. | correct | [GRADER]; [PIT] |
| homework-1.json | `items[0].explain.text` | explain The one-day shift is the whole point: a return on day $t$ belongs to whoever held the share from the close of $t - 1$. That keeps every delisting r... | correct | [GRADER]; [PIT] |
| homework-1.json | `items[1].prose` | How fast does the universe itself change? Take the mask on each month's last trading day. For each pair of consecutive month ends, count the names ... | correct | [GRADER]; three extra wrong programs replayed (concepts C) |
| homework-1.json | `items[1].question` | Complete `universe_turnover(mask)`. | correct | [GRADER]; three extra wrong programs replayed (concepts C) |
| homework-1.json | `items[1].widget.solution` | code model solution: import numpy as np ... | correct | [GRADER]; three extra wrong programs replayed (concepts C) |
| homework-1.json | `items[1].widget.how` | how Check runs 6 hidden tests: a three-month hand mask (C enters, B leaves), a single month, an always-empty universe, a mask with no changes, and the ... | correct | [GRADER]; three extra wrong programs replayed (concepts C) |
| homework-1.json | `items[1].widget.tests` | code 6 hidden tests; the solution passes and the starter fails | correct | [GRADER]; three extra wrong programs replayed (concepts C) |
| homework-1.json | `items[1].feedback.correct` | feedback One number for how much the list itself moves. | correct | [GRADER]; three extra wrong programs replayed (concepts C) |
| homework-1.json | `items[1].feedback.generic` | feedback Some tests failed. Compare each month end with the one before: entering is new and not old, leaving is old and not new. | correct | [GRADER]; three extra wrong programs replayed (concepts C) |
| homework-1.json | `items[1].feedback.byKey.test-1` | feedback January to February: C enters, so 1 of 3. February to March: B leaves, so 1 of 4. The mean is 0.2917. | imprecise | finding 7: replay under Pyodide (concepts C): counting only entries first fails test 1, but dividing by the later month's size gives (1/4 + 1/3)/2 = 0.2917 too and first fails test 4, which has no line |
| homework-1.json | `items[1].feedback.byKey.test-3` | feedback An empty universe has no month to divide by: return 0.0. | correct | [GRADER]; three extra wrong programs replayed (concepts C) |
| homework-1.json | `items[1].explain.text` | explain On `make_panel()` the universe changes by 0.36% a month, only through listings and deaths, because each share's volume is constant. Real universes ... | correct | [GRADER]; three extra wrong programs replayed (concepts C) |
| homework-1.json | `items[2].prose` | A vendor sends raw closes, split ratios, cash dividends, listing dates and daily £ volumes. | correct | dependency order of the pipeline steps |
| homework-1.json | `items[2].question` | Put the steps to a clean returns panel in order. | correct | dependency order of the pipeline steps |
| homework-1.json | `items[2].widget.answer` | key ["load", "tr", "mask", "keep", "fwd", "test"] | correct | dependency order of the pipeline steps |
| homework-1.json | `items[2].widget.lines[0].text` | step Load each file as a date-by-share frame on one calendar of trading days | correct | dependency order of the pipeline steps |
| homework-1.json | `items[2].widget.lines[1].text` | step Compute total returns: $1 + R_t = s_t (P_t + D_t)/P_{t-1}$ | correct | dependency order of the pipeline steps |
| homework-1.json | `items[2].widget.lines[2].text` | step Build the universe mask from listing and trailing 60-day £ volume | correct | dependency order of the pipeline steps |
| homework-1.json | `items[2].widget.lines[3].text` | step Keep a return on $t$ only where the share was in the universe at $t - 1$, delisting returns included | correct | dependency order of the pipeline steps |
| homework-1.json | `items[2].widget.lines[4].text` | step Compute forward returns from the cleaned panel, starting the day after each row | correct | dependency order of the pipeline steps |
| homework-1.json | `items[2].widget.lines[5].text` | step Run the spy and identity tests, and list the deaths for the note | correct | dependency order of the pipeline steps |
| homework-1.json | `items[2].feedback.correct` | feedback Load, returns and universe, keep, forward, test. | correct | dependency order of the pipeline steps |
| homework-1.json | `items[2].feedback.generic` | feedback Not quite right. Each step needs the outputs of the ones before it. | correct | dependency order of the pipeline steps |
| homework-1.json | `items[2].feedback.byKey.keep` | feedback Keeping needs both the returns and the mask, so it comes after both. | correct | dependency order of the pipeline steps |
| homework-1.json | `items[2].explain.text` | explain Returns and the universe mask come from different files, so either can come first. Keeping needs both, forward returns need the kept panel, and the... | correct | dependency order of the pipeline steps |
| homework-1.json | `items[3].prose` | A share closes at £96. The next day it splits three for one and closes at £31.60. | correct | [RET] (concepts A) |
| homework-1.json | `items[3].question` | What cash dividend per new share that day would make the holder's total return exactly 0, in £? | correct | [RET] (concepts A) |
| homework-1.json | `items[3].widget.answer` | key 0.4 | correct | [RET] (concepts A) |
| homework-1.json | `items[3].widget.accept` | accept £0.40: $3 \times (31.60 + D)/96 = 1$ gives $D = 32 - 31.60$. | correct | [RET] (concepts A) |
| homework-1.json | `items[3].widget.wrong[0]` | slip old = 1.2 | correct | [RET] (concepts A) |
| homework-1.json | `items[3].widget.wrong[1]` | slip raw = 64.4 | correct | [RET] (concepts A) |
| homework-1.json | `items[3].feedback.correct` | feedback £0.40: three shares at £31.60 plus £1.20 cash is £96. | correct | [RET] (concepts A) |
| homework-1.json | `items[3].feedback.generic` | feedback Not quite right. One old share at £96 is three new shares at £32 each. | correct | [RET] (concepts A) |
| homework-1.json | `items[3].feedback.byKey.old` | feedback £1.20 is the cash on the three new shares together. Per new share it is £0.40. | correct | [RET] (concepts A) |
| homework-1.json | `items[3].feedback.byKey.raw` | feedback You ignored the split. The holder has three shares, so the gap is $96/3 - 31.60$. | correct | [RET] (concepts A) |
| homework-1.json | `items[3].explain.text` | explain Before the split one share is worth £96, or £32 for each of the three new shares. At £31.60 each, a dividend of £0.40 per new share fills the gap. ... | correct | [RET] (concepts A) |
| homework-1.json | `items[4].prose` | A study of 400 shares finds a survivorship gap of 2.4% a year. Delisted shares lost 60% on their last day on average. | correct | [SURV] (concepts A) |
| homework-1.json | `items[4].question` | About how many shares a year must be delisting? | correct | [SURV] (concepts A) |
| homework-1.json | `items[4].widget.answer` | key 16 | correct | [SURV] (concepts A) |
| homework-1.json | `items[4].widget.accept` | accept 16: $k = 0.024 \times 400 / 0.6$. | correct | [SURV] (concepts A) |
| homework-1.json | `items[4].widget.wrong[0]` | slip pct = 0.04 | correct | [SURV] (concepts A) |
| homework-1.json | `items[4].widget.wrong[1]` | slip forty = 9.6 | correct | [SURV] (concepts A) |
| homework-1.json | `items[4].feedback.correct` | feedback About 16 a year, 4% of the universe. | correct | [SURV] (concepts A) |
| homework-1.json | `items[4].feedback.generic` | feedback Not quite right. Solve $0.024 = (k/400) \times 0.6$ for $k$. | correct | [SURV] (concepts A) |
| homework-1.json | `items[4].feedback.byKey.pct` | feedback That is the fraction $k/N$. Multiply by 400 shares. | correct | [SURV] (concepts A) |
| homework-1.json | `items[4].feedback.byKey.forty` | feedback You left out the 60% loss: $0.024 \times 400 = 9.6$ is the count at a 100% loss. Divide by 0.6 as well. | correct | [SURV] (concepts A) |
| homework-1.json | `items[4].explain.text` | explain From bias $\approx (k/N)\|\bar r_D\|$: $k = 0.024 \times 400 / 0.6 = 16$ deaths a year. That is a high rate, typical of small-cap universes. | correct | [SURV] (concepts A) |
| homework-1.json | `items[5].prose` | `L = np.log1p(ret)` is a frame of daily log returns. | correct | [PANDAS] (window ends recomputed) |
| homework-1.json | `items[5].question` | Which lines give the 21-day forward log return on row $t$, days $t + 1$ to $t + 21$? Select all that apply. | correct | [PANDAS] (window ends recomputed) |
| homework-1.json | `items[5].widget.options[0].text` | key option `L.rolling(21).sum().shift(-21)` | correct | [PANDAS] (window ends recomputed) |
| homework-1.json | `items[5].widget.options[1].text` | key option `L[::-1].rolling(21).sum()[::-1].shift(-1)` | correct | [PANDAS] (window ends recomputed) |
| homework-1.json | `items[5].widget.options[2].text` | wrong option `L[::-1].rolling(21).sum()[::-1]` | correct | [PANDAS] (window ends recomputed) |
| homework-1.json | `items[5].widget.options[2].why` | why Reversed, the window on row $t$ covers $t$ to $t + 20$: it includes day $t$. | correct | [PANDAS] (window ends recomputed) |
| homework-1.json | `items[5].widget.options[3].text` | wrong option `L.rolling(21).sum().shift(-20)` | correct | [PANDAS] (window ends recomputed) |
| homework-1.json | `items[5].widget.options[3].why` | why One row short: row $t$ covers $t$ to $t + 20$. | correct | [PANDAS] (window ends recomputed) |
| homework-1.json | `items[5].widget.options[4].text` | wrong option `L.shift(1).rolling(21).sum()` | correct | [PANDAS] (window ends recomputed) |
| homework-1.json | `items[5].widget.options[4].why` | why That is a past return, days $t - 21$ to $t - 1$. | correct | [PANDAS] (window ends recomputed) |
| homework-1.json | `items[5].feedback.correct` | feedback Two ways to the same window. | correct | [PANDAS] (window ends recomputed) |
| homework-1.json | `items[5].feedback.generic` | feedback Not quite right. For each line, find the first and last day row $t$ covers. | correct | [PANDAS] (window ends recomputed) |
| homework-1.json | `items[5].explain.text` | explain A forward window must start on $t + 1$. The two right lines cover $t + 1$ to $t + 21$; the two others that look ahead include day $t$. Both right l... | correct | [PANDAS] (window ends recomputed) |
| homework-1.json | `items[6].question` | Review a colleague's study. | correct | [SURV]; [RET]; [NUM] |
| homework-1.json | `items[6].widget.prompt` | prompt A colleague's momentum study uses the 200 largest shares today, monthly returns from raw closes, and only shares with a full price history from 201... | correct | [SURV]; [RET]; [NUM] |
| homework-1.json | `items[6].widget.model` | model **Bias 1: today's 200 largest.** The list is chosen with data from the end of the study. Shares are large today partly because they rose, so the sa... | correct | [SURV]; [RET]; [NUM] |
| homework-1.json | `items[6].widget.rubric[0].text` | rubric Today's list: names it as look-ahead in the choice of names (selection on later size) and says it pushes returns up, with the spread's direction un... | correct | [SURV]; [RET]; [NUM] |
| homework-1.json | `items[6].widget.rubric[1].text` | rubric Raw closes: splits as fake −50% returns that mis-rank shares and fake crashes, and missing dividends that lower returns by the yield | correct | [SURV]; [RET]; [NUM] |
| homework-1.json | `items[6].widget.rubric[2].text` | rubric Full histories only: survivorship bias from dropping the dead and the late listings. Every fifth's return is pushed up (the top by about 2.7 points... | correct | [SURV]; [RET]; [NUM] |
| homework-1.json | `items[6].widget.rubric[3].text` | rubric Concludes that the 14% cannot be trusted and must be rerun, rather than adjusting it by a guessed amount | correct | [SURV]; [RET]; [NUM] |
| homework-1.json | `items[6].widget.rubric[4].text` | rubric Data paragraph: the point-in-time rule with its numbers, total returns with splits and dividends, dead shares kept with their count and delisting r... | correct | [SURV]; [RET]; [NUM] |
| homework-1.json | `items[6].feedback.correct` | feedback Compare your answer with the model and mark it against the rubric. | correct | [SURV]; [RET]; [NUM] |
| homework-1.json | `items[6].feedback.generic` | feedback Compare your answer with the model and mark it against the rubric. | correct | [SURV]; [RET]; [NUM] |
| homework-1.json | `items[6].explain.text` | explain Each bias has a mechanism and pushes the mean return one way, but none has a safe direction for the spread. That is why the honest response is a re... | correct | [SURV]; [RET]; [NUM] |
| homework-1.json | `items[7].prose` | A desk reviews its universe once a month. `close` holds each share's closing price in £ and `shares` the number of shares traded, dates by shares. ... | correct | [GRADER]; [PIT] |
| homework-1.json | `items[7].question` | Build `review_universe(close, shares, listed, n, window)` from the stub. It returns a True and False frame shaped like `close`, with no look-ahead. | correct | [GRADER]; [PIT] |
| homework-1.json | `items[7].widget.solution` | code model solution: import pandas as pd ... | correct | [GRADER]; [PIT] |
| homework-1.json | `items[7].widget.how` | how Check runs 12 hidden tests on `hand()` and on seeded panels, compared with ==. The first run loads pandas, which takes 10 to 20 seconds; later runs... | correct | [GRADER]; [PIT] |
| homework-1.json | `items[7].widget.tests` | code 12 hidden tests; the solution passes and the starter fails | correct | [GRADER]; [PIT] |
| homework-1.json | `items[7].widget.mutants[0]` | mutant ranked on shares traded: first fails test 1 | correct | [GRADER]; [PIT] [round 1 fix text] |
| homework-1.json | `items[7].widget.mutants[1]` | mutant a partial window: first fails test 1 | correct | [GRADER]; [PIT] [round 1 fix text] |
| homework-1.json | `items[7].widget.mutants[2]` | mutant a centred window: first fails test 1 | correct | [GRADER]; [PIT] [round 1 fix text] |
| homework-1.json | `items[7].widget.mutants[3]` | mutant a list applied from its review day: first fails test 2 | correct | [GRADER]; [PIT] [round 1 fix text] |
| homework-1.json | `items[7].widget.mutants[4]` | mutant a dead share kept to the next review: first fails test 2 | correct | [GRADER]; [PIT] [round 1 fix text] |
| homework-1.json | `items[7].widget.mutants[5]` | mutant ranked on the close: first fails test 6 | correct | [GRADER]; [PIT] [round 1 fix text] |
| homework-1.json | `items[7].widget.mutants[6]` | mutant every tied share kept: first fails test 8 | correct | [GRADER]; [PIT] [round 1 fix text] |
| homework-1.json | `items[7].widget.mutants[7]` | mutant mean close times mean shares: first fails test 12 | correct | [GRADER]; [PIT] [round 1 fix text] |
| homework-1.json | `items[7].feedback.correct` | feedback Each list is fixed at a month's close and traded from the next day. | correct | [GRADER]; [PIT] |
| homework-1.json | `items[7].feedback.generic` | feedback Some tests failed. Read the first failing test against the rules above. | correct | [GRADER]; [PIT] |
| homework-1.json | `items[7].feedback.byKey.test-1` | feedback Test 1 reads the first day of each list. Rank on mean £ volume, close times shares, and take the top `n`. Use a full window ending on the review da... | correct | [GRADER]; [PIT] [round 1 fix text] |
| homework-1.json | `items[7].feedback.byKey.test-2` | feedback Test 2 reads every day. A list applies from the day after its review. A share that is no longer listed leaves at once. | correct | [GRADER]; [PIT] [round 1 fix text] |
| homework-1.json | `items[7].feedback.byKey.test-6` | feedback Test 6 keeps one name. Rank on £ volume, close times shares, not on the close: A has the highest price, but D and then E trade the most £. | correct | [GRADER]; [PIT] [round 1 fix text] |
| homework-1.json | `items[7].feedback.byKey.test-8` | feedback Test 8 gives A and B the same £ volume. Take exactly `n` names, the tie going to the ticker that sorts first. | correct | [GRADER]; [PIT] |
| homework-1.json | `items[7].feedback.byKey.test-12` | feedback Test 12 moves B's close and shares opposite ways. Average each day's close times shares, not the two means multiplied. | correct | [GRADER]; [PIT] |
| homework-1.json | `items[7].explain.text` | explain Each list uses only data up to its review close. It is traded from the next day, so a portfolio could have held it. A share that dies leaves at onc... | correct | [GRADER]; [PIT] |
| homework-2.json | `items[0].prose` | Real data has no true beta. Estimate it from each share's last 252 returns $r$ against the market $m$, the equal-weighted mean return of the listed... | correct | [GRADER]; beta = cov/var (Greene ch. 3) |
| homework-2.json | `items[0].question` | Complete `rolling_beta` and `neutral_momentum`. | correct | [GRADER]; beta = cov/var (Greene ch. 3) |
| homework-2.json | `items[0].widget.solution` | code model solution: import numpy as np ... | correct | [GRADER]; beta = cov/var (Greene ch. 3) |
| homework-2.json | `items[0].widget.how` | how Check runs 9 hidden tests. Some use hand-made shares with betas 2, 0.5 and a late listing at 1.5, and some compare estimated with true betas on `ma... | correct | [GRADER]; beta = cov/var (Greene ch. 3) |
| homework-2.json | `items[0].widget.tests` | code 9 hidden tests; the solution passes and the starter fails | correct | [GRADER]; beta = cov/var (Greene ch. 3) |
| homework-2.json | `items[0].feedback.correct` | feedback Correct. The estimates track the true betas (correlation 0.83 on the last date) and use only past returns. | correct | [GRADER]; beta = cov/var (Greene ch. 3) |
| homework-2.json | `items[0].feedback.generic` | feedback Some tests failed. Use rolling means of the products for the covariance and the variance, then pass each date's row of betas to `neutralise`. | correct | [GRADER]; beta = cov/var (Greene ch. 3) |
| homework-2.json | `items[0].explain.text` | explain Covariance is the mean of the product minus the product of the means; the population factors cancel in the ratio. Masking the market to each share'... | correct | [GRADER]; beta = cov/var (Greene ch. 3) |
| homework-2.json | `items[1].prose` | Winsorising caps a signal at its own quantiles on each date, instead of at a fixed number of sds. `make_panel` and `momentum_12_1` are already defi... | correct | [GRADER]; pandas quantile interpolates linearly |
| homework-2.json | `items[1].question` | Complete `winsorise(signal, lower=0.01, upper=0.99)`. | correct | [GRADER]; pandas quantile interpolates linearly |
| homework-2.json | `items[1].widget.solution` | code model solution: import pandas as pd ... | correct | [GRADER]; pandas quantile interpolates linearly |
| homework-2.json | `items[1].widget.how` | how Check runs 6 hidden tests: a row of 1 to 100, rows with NaN, a one-share row, and per-date bounds on `make_panel(30, 300, 5)` momentum. pandas' qua... | correct | [GRADER]; pandas quantile interpolates linearly |
| homework-2.json | `items[1].widget.tests` | code 6 hidden tests; the solution passes and the starter fails | correct | [GRADER]; pandas quantile interpolates linearly |
| homework-2.json | `items[1].feedback.correct` | feedback Correct. Each date is capped at its own quantiles. | correct | [GRADER]; pandas quantile interpolates linearly |
| homework-2.json | `items[1].feedback.generic` | feedback Some tests failed. Take the upper quantile across each row, then `clip(lo, hi, axis=0)`. | correct | [GRADER]; pandas quantile interpolates linearly |
| homework-2.json | `items[1].explain.text` | explain `quantile(q, axis=1)` gives one cut point per date, and `clip(..., axis=0)` lines them up with the rows. Quantiles from the whole panel would mix d... | correct | [GRADER]; pandas quantile interpolates linearly |
| homework-2.json | `items[2].prose` | From a vendor's raw prices to a neutralised, z-scored momentum signal. | correct | dependency order of the pipeline steps |
| homework-2.json | `items[2].question` | Put the steps in order. | correct | dependency order of the pipeline steps |
| homework-2.json | `items[2].widget.answer` | key ["o1", "o2", "o3", "o4", "o5", "o6"] | correct | dependency order of the pipeline steps |
| homework-2.json | `items[2].widget.lines[0].text` | step Build total returns from raw closes, splits and dividends | correct | dependency order of the pipeline steps |
| homework-2.json | `items[2].widget.lines[1].text` | step Keep the point-in-time universe, with delisting returns kept | correct | dependency order of the pipeline steps |
| homework-2.json | `items[2].widget.lines[2].text` | step Sum log returns from $t - 251$ to $t - 21$; NaN under 200 returns | correct | dependency order of the pipeline steps |
| homework-2.json | `items[2].widget.lines[3].text` | step Estimate each share's beta from its trailing 252 days | correct | dependency order of the pipeline steps |
| homework-2.json | `items[2].widget.lines[4].text` | step On each date, regress across shares on beta and sector dummies and keep the residual | correct | dependency order of the pipeline steps |
| homework-2.json | `items[2].widget.lines[5].text` | step On each date, z-score the residual across shares and clip at ±3 | correct | dependency order of the pipeline steps |
| homework-2.json | `items[2].feedback.correct` | feedback Correct. Data first, then the signal and betas, then neutralise, then normalise. | correct | dependency order of the pipeline steps |
| homework-2.json | `items[2].feedback.generic` | feedback Not quite. Each step needs the output of the one before. | correct | dependency order of the pipeline steps |
| homework-2.json | `items[2].feedback.byKey.o5` | feedback The regression needs both the signal and the betas first. | correct | dependency order of the pipeline steps |
| homework-2.json | `items[2].feedback.byKey.o6` | feedback Z-scoring before neutralising would leave the residual unscaled; normalise last. | correct | dependency order of the pipeline steps |
| homework-2.json | `items[2].explain.text` | explain Clean returns come first, since every later step uses them. The signal and the betas can be built in either order. Neutralise, then z-score, so the... | correct | dependency order of the pipeline steps |
| homework-2.json | `items[3].prompt` | prompt A colleague builds a weekly reversal signal on a few hundred shares. She computes daily returns from **raw closing prices**, takes minus the past f... | correct | [RET]; [NORM]; [REV] |
| homework-2.json | `items[3].model` | model **Error 1: raw closes.** The returns come from raw closes, so every two-for-one split shows as a −50% day. The reversal signal reads about $0.69$ o... | correct | [RET]; [NORM]; [REV] |
| homework-2.json | `items[3].rubric[0].text` | rubric Raw closes: splits become fake −50% days that the signal buys; fix with split- and dividend-adjusted total returns | correct | [RET]; [NORM]; [REV] |
| homework-2.json | `items[3].rubric[1].text` | rubric The z-score runs down each column: whole-history mean and sd per share, a look-ahead | correct | [RET]; [NORM]; [REV] |
| homework-2.json | `items[3].rubric[2].text` | rubric Also names it the wrong comparison: a share against its own history, not across shares on the date | correct | [RET]; [NORM]; [REV] |
| homework-2.json | `items[3].rubric[3].text` | rubric Says the look-ahead pushes the IC up and the split errors add noise or wrong large bets | correct | [RET]; [NORM]; [REV] |
| homework-2.json | `items[3].rubric[4].text` | rubric Treats 0.15 as a red flag against an honest value of a few hundredths | correct | [RET]; [NORM]; [REV] |
| homework-2.json | `items[3].rubric[5].text` | rubric Corrected pipeline in order: total returns, `reversal_5d`, cross-sectional `cs_zscore` or `cs_rank` per date, IC on non-overlapping weekly dates | correct | [RET]; [NORM]; [REV] |
| homework-2.json | `items[3].rubric[6].text` | rubric Adds a check: the spy test, or the forward return starting the day after the signal | correct | [RET]; [NORM]; [REV] |
| homework-2.json | `items[4].prose` | Four shares on one date. Signal: 0.10, 0.04, 0.07, −0.01. Beta: 1.2, 0.8, 1.0, 1.0. We regress the signal on a constant and beta only. | correct | [OLS] (concepts A) |
| homework-2.json | `items[4].question` | What is the first share's residual? | correct | [OLS] (concepts A) |
| homework-2.json | `items[4].widget.answer` | key 0.02 | correct | [OLS] (concepts A) |
| homework-2.json | `items[4].widget.accept` | accept 0.02: slope 0.15, intercept −0.10, fitted 0.08 | correct | [OLS] (concepts A) |
| homework-2.json | `items[4].widget.wrong[0]` | slip demean = 0.05 | correct | [OLS] (concepts A) |
| homework-2.json | `items[4].widget.wrong[1]` | slip noint = 0.0376 | correct | [OLS] (concepts A) |
| homework-2.json | `items[4].feedback.correct` | feedback Correct. Fitted $-0.10 + 0.15 \times 1.2 = 0.08$, so the residual is 0.02. | correct | [OLS] (concepts A) |
| homework-2.json | `items[4].feedback.generic` | feedback Not quite. Fit the slope from deviations from the means first. | correct | [OLS] (concepts A) |
| homework-2.json | `items[4].feedback.byKey.demean` | feedback You only subtracted the mean signal, 0.05. The beta part, $0.15 \times 0.2$, comes off too. | correct | [OLS] (concepts A) |
| homework-2.json | `items[4].feedback.byKey.noint` | feedback You fitted a line through the origin. Our regression has a constant. | correct | [OLS] (concepts A) |
| homework-2.json | `items[4].explain.text` | explain Deviations of beta are 0.2, −0.2, 0, 0 and of the signal 0.05, −0.01, 0.02, −0.06. The slope is $0.012/0.08 = 0.15$ and the intercept $0.05 - 0.15 ... | correct | [OLS] (concepts A) |
| homework-2.json | `items[5].prose` | On our panel raw momentum's mean IC is 0.0325 and the beta-and-sector neutral version's is 0.0255. A colleague says neutralising "threw away 22% of... | correct | [MC]; [OLS] |
| homework-2.json | `items[5].question` | What is the best reply? | correct | [MC]; [OLS] |
| homework-2.json | `items[5].widget.options[0].text` | key option The lost part came from sector and beta tilts the panel does not reward reliably; keep the neutral signal and report both ICs | correct | [MC]; [OLS] |
| homework-2.json | `items[5].widget.options[1].text` | wrong option Agree: a higher IC is always better | correct | [MC]; [OLS] |
| homework-2.json | `items[5].widget.options[1].why` | why The raw IC includes sector bets that paid by chance in this sample. A book that holds them carries risks the signal is not about. | correct | [MC]; [OLS] |
| homework-2.json | `items[5].widget.options[2].text` | wrong option Neutralise only half the time | correct | [MC]; [OLS] |
| homework-2.json | `items[5].widget.options[2].why` | why Switching by results is choosing after the fact: another variant tried, which level 4 counts. | correct | [MC]; [OLS] |
| homework-2.json | `items[5].widget.options[3].text` | wrong option The difference is noise, so it does not matter | correct | [MC]; [OLS] |
| homework-2.json | `items[5].widget.options[3].why` | why It may be partly noise, but the tilts are real exposures in the book. That matters for risk whatever the IC. | correct | [MC]; [OLS] |
| homework-2.json | `items[5].feedback.correct` | feedback Correct. Report both, trade the neutral one. | correct | [MC]; [OLS] |
| homework-2.json | `items[5].feedback.generic` | feedback Not quite. Ask what the extra IC was paid for. | correct | [MC]; [OLS] |
| homework-2.json | `items[5].explain.text` | explain Our panel's sector returns do not persist, so IC from sector tilts is luck in this sample. Neutral scores give a book whose return comes from the s... | correct | [MC]; [OLS] |
| homework-2.json | `items[6].prose` | A share lists and has its first daily return on day $L$. A colleague's rule needs 150 returns in the window $t - 251$ to $t - 21$. | correct | [MOM] (concepts A) |
| homework-2.json | `items[6].question` | How many trading days after day $L$ does it first get a 12-minus-1 score? | correct | [MOM] (concepts A) |
| homework-2.json | `items[6].widget.answer` | key 170 | correct | [MOM] (concepts A) |
| homework-2.json | `items[6].widget.accept` | accept 170: we need $t - 21 - L + 1 \ge 150$ | correct | [MOM] (concepts A) |
| homework-2.json | `items[6].widget.wrong[0]` | slip two = 150 | correct | [MOM] (concepts A) |
| homework-2.json | `items[6].widget.wrong[1]` | slip off = 171 | correct | [MOM] (concepts A) |
| homework-2.json | `items[6].widget.wrong[2]` | slip full = 252 | correct | [MOM] (concepts A) |
| homework-2.json | `items[6].feedback.correct` | feedback Correct. At $t = L + 170$ the window holds days $L$ to $L + 149$. | correct | [MOM] (concepts A) |
| homework-2.json | `items[6].feedback.generic` | feedback Not quite. Count its returns from $L$ to $t - 21$. | correct | [MOM] (concepts A) |
| homework-2.json | `items[6].feedback.byKey.two` | feedback You forgot the skip. The window ends 21 days before $t$. | correct | [MOM] (concepts A) |
| homework-2.json | `items[6].feedback.byKey.off` | feedback One too many: both ends of $L$ to $t - 21$ count. | correct | [MOM] (concepts A) |
| homework-2.json | `items[6].feedback.byKey.full` | feedback That would need the full 231 returns plus the skip. The rule asks for 150. | correct | [MOM] (concepts A) |
| homework-2.json | `items[6].explain.text` | explain Returns from $L$ to $t - 21$ number $t - 21 - L + 1$. Setting that to 150 gives $t = L + 170$, 50 days sooner than our rule of 200. Until then the ... | correct | [MOM] (concepts A) |
| homework-2.json | `items[7].prose` | A fund refreshes its momentum signal at each month end. `px` holds each share's total-return price at month ends, months by shares, NaN while the s... | correct | [GRADER]; two extra wrong programs replayed (concepts C) |
| homework-2.json | `items[7].question` | Build `momentum_pct(px, lookback=12, skip=1)` from the stub. It returns a frame shaped like `px`, NaN where a share has no score. | correct | [GRADER]; two extra wrong programs replayed (concepts C) |
| homework-2.json | `items[7].widget.solution` | code model solution: import pandas as pd ... | correct | [GRADER]; two extra wrong programs replayed (concepts C) |
| homework-2.json | `items[7].widget.how` | how Check runs 12 hidden tests on `months()` and on a seeded 30-share panel, compared with ==. The first run loads pandas, which takes 10 to 20 seconds... | correct | [GRADER]; two extra wrong programs replayed (concepts C) |
| homework-2.json | `items[7].widget.tests` | code 12 hidden tests; the solution passes and the starter fails | correct | [GRADER]; two extra wrong programs replayed (concepts C) |
| homework-2.json | `items[7].widget.mutants[0]` | mutant ranks, not percentiles: first fails test 1 | correct | [GRADER]; two extra wrong programs replayed (concepts C) [round 1 fix text] |
| homework-2.json | `items[7].widget.mutants[1]` | mutant no skip: first fails test 2 | correct | [GRADER]; two extra wrong programs replayed (concepts C) [round 1 fix text] |
| homework-2.json | `items[7].widget.mutants[2]` | mutant a score with no price at t: first fails test 2 | correct | [GRADER]; two extra wrong programs replayed (concepts C) [round 1 fix text] |
| homework-2.json | `items[7].widget.mutants[3]` | mutant a window one month early: first fails test 2 | correct | [GRADER]; two extra wrong programs replayed (concepts C) [round 1 fix text] |
| homework-2.json | `items[7].widget.mutants[4]` | mutant a later price: first fails test 2 | correct | [GRADER]; two extra wrong programs replayed (concepts C) [round 1 fix text] |
| homework-2.json | `items[7].widget.mutants[5]` | mutant ties given the lowest rank: first fails test 8 | correct | [GRADER]; two extra wrong programs replayed (concepts C) [round 1 fix text] |
| homework-2.json | `items[7].feedback.correct` | feedback Each month's score uses prices up to a month before, ranked across the shares listed that month. | correct | [GRADER]; two extra wrong programs replayed (concepts C) |
| homework-2.json | `items[7].feedback.generic` | feedback Some tests failed. Read the first failing test against the rules above. | correct | [GRADER]; two extra wrong programs replayed (concepts C) |
| homework-2.json | `items[7].feedback.byKey.test-1` | feedback Test 1 reads one month. Rank across the shares on each date, `axis=1`, as percentiles with `pct=True`, the strongest highest. | correct | [GRADER]; two extra wrong programs replayed (concepts C) [round 1 fix text] |
| homework-2.json | `items[7].feedback.byKey.test-2` | feedback Test 2 reads every month. The window runs from `lookback` to `skip` months back. A share with no price at $t$ has no score, and nothing after $t$ i... | correct | [GRADER]; two extra wrong programs replayed (concepts C) [round 1 fix text] |
| homework-2.json | `items[7].feedback.byKey.test-8` | feedback Test 8 gives A and E the same momentum. Tied shares share the average of their ranks. | correct | [GRADER]; two extra wrong programs replayed (concepts C) |
| homework-2.json | `items[7].explain.text` | explain The window ends `skip` months back, so last month's jump in B moves nothing. Each row is ranked on its own, so a score says where a share stands am... | correct | [GRADER]; two extra wrong programs replayed (concepts C) |
| homework-3.json | `items[0].prose` | A signal's 36 monthly ICs, a month apart, have mean 0.025 and sample sd 0.07. | correct | [TSTAT] (concepts A) |
| homework-3.json | `items[0].question` | What is the t statistic of the mean IC? Give 2 decimal places. | correct | [TSTAT] (concepts A) |
| homework-3.json | `items[0].widget.answer` | key 2.14 | correct | [TSTAT] (concepts A) |
| homework-3.json | `items[0].widget.accept` | accept 2.14: $0.025/0.07 \times \sqrt{36} = 0.357 \times 6$. | correct | [TSTAT] (concepts A) |
| homework-3.json | `items[0].widget.wrong[0]` | slip ir = 1.24 | correct | [TSTAT] (concepts A) |
| homework-3.json | `items[0].widget.wrong[1]` | slip noroot = 12.86 | correct | [TSTAT] (concepts A) |
| homework-3.json | `items[0].feedback.correct` | feedback $0.357 \times 6 = 2.14$. | correct | [TSTAT] (concepts A) |
| homework-3.json | `items[0].feedback.generic` | feedback Not quite. Mean over sd, times the square root of the number of dates. | correct | [TSTAT] (concepts A) |
| homework-3.json | `items[0].feedback.byKey.ir` | feedback That uses $\sqrt{12}$: it is the IR. The t statistic uses $\sqrt{36}$. | correct | [TSTAT] (concepts A) |
| homework-3.json | `items[0].feedback.byKey.noroot` | feedback You multiplied by 36 itself. Use its square root. | correct | [TSTAT] (concepts A) |
| homework-3.json | `items[0].explain.text` | explain $0.025/0.07 = 0.357$ and $\sqrt{36} = 6$, so $t = 2.14$. Three years of a decent IC only just clears 2. More variants tried would make even that un... | correct | [TSTAT] (concepts A) |
| homework-3.json | `items[1].prose` | A note reports a t statistic of 7 for a mean IC measured on 1,000 consecutive days against the next 10-day return. | correct | [TSTAT] (concepts A) |
| homework-3.json | `items[1].question` | Roughly what t statistic would dates 10 days apart give? Give 2 decimal places. | correct | [TSTAT] (concepts A) |
| homework-3.json | `items[1].widget.answer` | key 2.21 | correct | [TSTAT] (concepts A) |
| homework-3.json | `items[1].widget.accept` | accept About 2.21: $7/\sqrt{10}$. | correct | [TSTAT] (concepts A) |
| homework-3.json | `items[1].widget.wrong[0]` | slip divide = 0.7 | correct | [TSTAT] (concepts A) |
| homework-3.json | `items[1].widget.wrong[1]` | slip same = 7 | correct | [TSTAT] (concepts A) |
| homework-3.json | `items[1].feedback.correct` | feedback $7/\sqrt{10} = 2.21$. | correct | [TSTAT] (concepts A) |
| homework-3.json | `items[1].feedback.generic` | feedback Not quite. Overlap inflates the t statistic by about the square root of the horizon. | correct | [TSTAT] (concepts A) |
| homework-3.json | `items[1].feedback.byKey.divide` | feedback You divided by 10. The t statistic grows with $\sqrt n$, so the inflation is $\sqrt{10}$. | correct | [TSTAT] (concepts A) |
| homework-3.json | `items[1].feedback.byKey.same` | feedback Daily dates against a 10-day return overlap heavily; they are not 1,000 independent draws. | correct | [TSTAT] (concepts A) |
| homework-3.json | `items[1].explain.text` | explain About 100 independent dates sit inside 1,000 overlapping ones, so the t statistic is inflated by $\sqrt{10} = 3.16$. $7/3.16 = 2.21$: worth a look,... | correct | [TSTAT] (concepts A) [round 1 fix text] |
| homework-3.json | `items[2].prose` | Two standardised signals have ICs 0.03 and 0.02, and correlate at 0.5. Mix them with equal weights. | correct | [MIX] (concepts A) |
| homework-3.json | `items[2].question` | What IC does the formula predict? Give 4 decimal places. | correct | [MIX] (concepts A) |
| homework-3.json | `items[2].widget.answer` | key 0.0289 | correct | [MIX] (concepts A) |
| homework-3.json | `items[2].widget.accept` | accept 0.0289: $0.025/\sqrt{0.75}$. | correct | [MIX] (concepts A) |
| homework-3.json | `items[2].widget.wrong[0]` | slip norho = 0.0354 | correct | [MIX] (concepts A) |
| homework-3.json | `items[2].widget.wrong[1]` | slip average = 0.025 | correct | [MIX] (concepts A) |
| homework-3.json | `items[2].feedback.correct` | feedback $0.025/\sqrt{0.25 + 0.25 + 0.25} = 0.0289$. | correct | [MIX] (concepts A) |
| homework-3.json | `items[2].feedback.generic` | feedback Not quite. Include the $2w_1w_2\rho$ term in the variance. | correct | [MIX] (concepts A) |
| homework-3.json | `items[2].feedback.byKey.norho` | feedback You left out the correlation. With $\rho = 0.5$ the variance is 0.75, not 0.5. | correct | [MIX] (concepts A) |
| homework-3.json | `items[2].feedback.byKey.average` | feedback That is the numerator alone. Divide by the mix's sd. | correct | [MIX] (concepts A) |
| homework-3.json | `items[2].explain.text` | explain The variance is $0.25 + 0.25 + 2 \times 0.25 \times 0.5 = 0.75$, so the sd is 0.866. $IC_c = 0.025/0.866 = 0.0289$, below the stronger signal's 0.0... | correct | [MIX] (concepts A) |
| homework-3.json | `items[3].prose` | A signal's lagged IC is 0.030 at lag 0 and 0.015 at lag 3. Assume it decays by the same factor $\phi$ each day. | correct | [REV] (concepts A) |
| homework-3.json | `items[3].question` | What is $\phi$? Give 2 decimal places. | correct | [REV] (concepts A) |
| homework-3.json | `items[3].widget.answer` | key 0.79 | correct | [REV] (concepts A) |
| homework-3.json | `items[3].widget.accept` | accept 0.79: $\phi^3 = 0.5$, so $\phi = 0.5^{1/3} = 0.794$. | correct | [REV] (concepts A) |
| homework-3.json | `items[3].widget.wrong[0]` | slip linear = 0.83 | correct | [REV] (concepts A) |
| homework-3.json | `items[3].widget.wrong[1]` | slip half = 0.5 | correct | [REV] (concepts A) |
| homework-3.json | `items[3].feedback.correct` | feedback $\phi = 0.5^{1/3} = 0.79$. | correct | [REV] (concepts A) |
| homework-3.json | `items[3].feedback.generic` | feedback Not quite. Three days of the same factor halve the IC: $\phi^3 = 0.5$. | correct | [REV] (concepts A) |
| homework-3.json | `items[3].feedback.byKey.linear` | feedback You took a sixth off each day. Decay compounds: solve $\phi^3 = 0.5$. | correct | [REV] (concepts A) |
| homework-3.json | `items[3].feedback.byKey.half` | feedback That is the fall over three days. Each day takes the cube root. | correct | [REV] (concepts A) |
| homework-3.json | `items[3].explain.text` | explain The IC halves in 3 days, so $\phi^3 = 0.5$ and $\phi = 0.794$. That is close to the course's planted reversal component, which keeps 0.8 a day. A s... | correct | [REV] (concepts A) |
| homework-3.json | `items[4].prose` | The steps of a quintile study, from a signal and a forward-return frame to the line in the research note. | correct | [SORT] |
| homework-3.json | `items[4].question` | Put the steps in order. | correct | [SORT] |
| homework-3.json | `items[4].widget.answer` | key ["q1", "q2", "q3", "q4", "q5", "q6", "q7"] | correct | [SORT] |
| homework-3.json | `items[4].widget.lines[0].text` | step On each date, keep the shares that have both a signal and a forward return | correct | [SORT] |
| homework-3.json | `items[4].widget.lines[1].text` | step Skip any date with fewer than $q$ such shares | correct | [SORT] |
| homework-3.json | `items[4].widget.lines[2].text` | step Rank those shares by the signal, $r = 1$ to $n$, ties averaged | correct | [SORT] |
| homework-3.json | `items[4].widget.lines[3].text` | step Put each share in bucket $\lceil q\,r/n \rceil$ | correct | [SORT] |
| homework-3.json | `items[4].widget.lines[4].text` | step Average the forward returns in each bucket on that date | correct | [SORT] |
| homework-3.json | `items[4].widget.lines[5].text` | step Form the spread, top bucket minus bottom, on every date | correct | [SORT] |
| homework-3.json | `items[4].widget.lines[6].text` | step Report the spread's mean, sd and Sharpe before costs, and whether the bucket means rise at every step | correct | [SORT] |
| homework-3.json | `items[4].feedback.correct` | feedback Each step uses only what the steps before it built. | correct | [SORT] |
| homework-3.json | `items[4].feedback.generic` | feedback Not quite. The buckets need the ranks, and the spread needs the bucket means. | correct | [SORT] |
| homework-3.json | `items[4].explain.text` | explain Filtering and the thin-date rule come first, in either order. Ranks give buckets, buckets give means, and means give the spread on each date. Only ... | correct | [SORT] |
| homework-3.json | `items[5].prose` | Overlapping daily ICs are not independent, so $s/\sqrt n$ understates the standard error. Newey and West add the autocovariances $\gamma_k$ up to a... | correct | Newey and West (1987), Econometrica 55; Bartlett weights against the true overlap variance (concepts A); [GRADER] |
| homework-3.json | `items[5].question` | Complete `newey_west_t(ic, lags)`. | correct | Newey and West (1987), Econometrica 55; Bartlett weights against the true overlap variance (concepts A); [GRADER] |
| homework-3.json | `items[5].widget.solution` | code model solution: import numpy as np ... | correct | Newey and West (1987), Econometrica 55; Bartlett weights against the true overlap variance (concepts A); [GRADER] |
| homework-3.json | `items[5].widget.how` | how Check runs 5 hidden tests: a five-date series with 0 and 1 lags, and reversal's daily ICs against 5-day returns on a small seeded panel with 0 and ... | correct | Newey and West (1987), Econometrica 55; Bartlett weights against the true overlap variance (concepts A); [GRADER] |
| homework-3.json | `items[5].widget.tests` | code 5 hidden tests; the solution passes and the starter fails | correct | Newey and West (1987), Econometrica 55; Bartlett weights against the true overlap variance (concepts A); [GRADER] |
| homework-3.json | `items[5].feedback.correct` | feedback Momentum's daily ICs give a Newey-West t of 3.38, against 12.62 naively and 2.76 on monthly dates. | correct | Newey and West (1987), Econometrica 55; Bartlett weights against the true overlap variance (concepts A); [GRADER] |
| homework-3.json | `items[5].feedback.generic` | feedback Some tests failed. Add twice the weighted autocovariance for each lag, dividing each sum by `n`. | correct | Newey and West (1987), Econometrica 55; Bartlett weights against the true overlap variance (concepts A); [GRADER] |
| homework-3.json | `items[5].explain.text` | explain With 20 lags, momentum's 1,019 daily ICs give $t = 3.38$, far from the naive 12.62 but still above the 2.76 from 47 monthly dates. The weights $1 -... | correct | Newey and West (1987), Econometrica 55; Bartlett weights against the true overlap variance (concepts A); [GRADER] [round 1 fix text] |
| homework-3.json | `items[6].prose` | Put level 3 into one function: the IC at each horizon, the quintile staircase and its spread, in one dict for the research note. `ic_by_horizon`, `... | correct | [GRADER] |
| homework-3.json | `items[6].question` | Complete `signal_report(signal, ret, horizons, q=5, step=21)`. | correct | [GRADER] |
| homework-3.json | `items[6].widget.solution` | code model solution: import numpy as np ... | correct | [GRADER] |
| homework-3.json | `items[6].widget.how` | how Check runs 5 hidden tests on two small seeded panels: 30 shares and 300 days with seed 5, and 40 shares and 400 days with seed 7. They check the wh... | correct | [GRADER] |
| homework-3.json | `items[6].widget.tests` | code 5 hidden tests; the solution passes and the starter fails | correct | [GRADER] |
| homework-3.json | `items[6].feedback.correct` | feedback One call now gives the measurement section of a research note. | correct | [GRADER] |
| homework-3.json | `items[6].feedback.generic` | feedback Some tests failed. Follow the docstring: horizons from `ic_by_horizon`, buckets on dates `step` apart, and `spread_stats` with `252 / step`. | correct | [GRADER] |
| homework-3.json | `items[6].explain.text` | explain Level 4 calls this report for each signal and puts it beside turnover and costs. Casting to `float` and `int` keeps NumPy types out of the dict, so... | correct | [GRADER] |
| homework-3.json | `items[7].question` | Review a colleague's signal report. | correct | [TSTAT]; [SORT]; [SEL]; Grinold and Kahn ch. 6 |
| homework-3.json | `items[7].widget.prompt` | prompt A colleague's report on a new signal says three things. The mean daily IC is 0.01 against 21-day forward returns, with a t statistic of 9 on 1,000 ... | correct | [TSTAT]; [SORT]; [SEL]; Grinold and Kahn ch. 6 |
| homework-3.json | `items[7].widget.model` | model **What each number really says.** - *Mean daily IC 0.01 against 21-day returns.* A small IC, measured on every day. On its own it is not alarming: ... | correct | [TSTAT]; [SORT]; [SEL]; Grinold and Kahn ch. 6 [round 1 fix text] |
| homework-3.json | `items[7].widget.rubric[0].text` | rubric Explains the overlap: neighbouring daily dates share 20 of 21 return days, about 48 independent dates, t inflated about $\sqrt{21}$, honest t near 2 | correct | [TSTAT]; [SORT]; [SEL]; Grinold and Kahn ch. 6 |
| homework-3.json | `items[7].widget.rubric[1].text` | rubric Reads the 0.01 IC correctly: small but normal, with the fundamental-law bound and no claim that it is worthless | correct | [TSTAT]; [SORT]; [SEL]; Grinold and Kahn ch. 6 |
| homework-3.json | `items[7].widget.rubric[2].text` | rubric Treats the non-monotone chart properly: checks whether the ends separate, reports spread, sd, Sharpe before costs, hit rate and the monotone flag | correct | [TSTAT]; [SORT]; [SEL]; Grinold and Kahn ch. 6 |
| homework-3.json | `items[7].widget.rubric[3].text` | rubric Names the in-sample weights as selection on the scoring data and asks for a research period and a held-out IC | correct | [TSTAT]; [SORT]; [SEL]; Grinold and Kahn ch. 6 |
| homework-3.json | `items[7].widget.rubric[4].text` | rubric Lists the corrected numbers: non-overlapping or Newey-West t, IC by horizon with $IC_h/\sqrt h$, per-date quintile cut points, signal correlation, ... | correct | [TSTAT]; [SORT]; [SEL]; Grinold and Kahn ch. 6 |
| homework-3.json | `items[7].widget.rubric[5].text` | rubric Ends with a one-line honest verdict that follows from the corrected numbers | correct | [TSTAT]; [SORT]; [SEL]; Grinold and Kahn ch. 6 |
| homework-3.json | `items[7].feedback.correct` | feedback Compare your review with the model answer and mark it against the rubric. | correct | [TSTAT]; [SORT]; [SEL]; Grinold and Kahn ch. 6 |
| homework-3.json | `items[7].feedback.generic` | feedback Compare your review with the model answer and mark it against the rubric. | correct | [TSTAT]; [SORT]; [SEL]; Grinold and Kahn ch. 6 |
| homework-3.json | `items[7].explain.text` | explain Each number in the report was computed honestly; each was read too generously. The corrections are all from this level: non-overlapping dates, quin... | correct | [TSTAT]; [SORT]; [SEL]; Grinold and Kahn ch. 6 |
| homework-3.json | `items[8].question` | Start the clock and answer aloud. Then mark your answer against the model. | correct | [TSTAT] (variance of a mean of overlapping windows, derivation in the model) |
| homework-3.json | `items[8].widget.prompt` | prompt A colleague measures a value signal's rank IC on every trading day for three years: 756 dates, each against the shares' next 63-day return. The mea... | correct | [TSTAT] (variance of a mean of overlapping windows, derivation in the model) |
| homework-3.json | `items[8].widget.model` | model **Why neighbouring ICs repeat each other.** The IC on day $t$ scores the signal against returns over days $t + 1$ to $t + 63$. The IC on day $t + 1... | correct | [TSTAT] (variance of a mean of overlapping windows, derivation in the model) |
| homework-3.json | `items[8].widget.rubric[0].text` | rubric Overlap: neighbouring ICs share 62 of their 63 return days. They are near copies, and stay correlated until 63 days apart | correct | [TSTAT] (variance of a mean of overlapping windows, derivation in the model) |
| homework-3.json | `items[8].widget.rubric[1].text` | rubric Why $t$ inflates: the formula's $s^2/n$ needs independent dates. Overlap adds the neighbours' covariances, about 63 times that variance. So the sta... | correct | [TSTAT] (variance of a mean of overlapping windows, derivation in the model) |
| homework-3.json | `items[8].widget.rubric[2].text` | rubric The numbers: $\sqrt{63} \approx 7.9$, so the honest $t$ is about 1.2, below 2 | correct | [TSTAT] (variance of a mean of overlapping windows, derivation in the model) |
| homework-3.json | `items[8].widget.rubric[3].text` | rubric What stays valid: overlap does not bias the mean IC, and the sd of the daily ICs is about right. Only the count of independent dates is wrong | correct | [TSTAT] (variance of a mean of overlapping windows, derivation in the model) |
| homework-3.json | `items[8].widget.rubric[4].text` | rubric The fix: ICs on dates 63 days apart, or a Newey-West standard error with at least 62 lags | correct | [TSTAT] (variance of a mean of overlapping windows, derivation in the model) |
| homework-3.json | `items[8].widget.followUps[0]` | follow-up Would it help to compute the sd from the 756 daily ICs instead of from quarterly ones? | correct | [TSTAT] (variance of a mean of overlapping windows, derivation in the model) |
| homework-3.json | `items[8].widget.followUps[1]` | follow-up You use Newey-West on the 756 daily ICs. How many lags, and why that number? | correct | [TSTAT] (variance of a mean of overlapping windows, derivation in the model) |
| homework-3.json | `items[8].widget.followUps[2]` | follow-up Dates 63 days apart leave only 12 ICs. Is that weaker evidence than the 756? | correct | [TSTAT] (variance of a mean of overlapping windows, derivation in the model) |
| homework-3.json | `items[8].feedback.correct` | feedback Compare what you said with the model and tick the rubric. | correct | [TSTAT] (variance of a mean of overlapping windows, derivation in the model) |
| homework-3.json | `items[8].feedback.generic` | feedback Compare what you said with the model and tick the rubric. | correct | [TSTAT] (variance of a mean of overlapping windows, derivation in the model) |
| homework-3.json | `items[8].explain.text` | explain Each day's IC shares 62 of its 63 return days with the next, so 756 dates carry about 12 independent quarters. The t formula counts 756 independent... | correct | [TSTAT] (variance of a mean of overlapping windows, derivation in the model) |
