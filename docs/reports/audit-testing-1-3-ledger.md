# Claim ledger: testing levels 1 to 3 (audit session 14, round 1)

Commit read: `09e7679`. One row per claim, hint, feedback line, key and slip. Paths are JSON paths in `app/content/courses/testing/<file>.json`.
Check names in the basis column (`l1.*`, `mc.*`) are in `docs/reports/testing-L1-3-concepts.py`; `S` is the named source at the head of each file section. Findings are numbered as in `docs/reviews/audit-testing-1-3.md`.

Rows are listed from the JSON by a script so that none is skipped; each verdict is from the line-by-line read (every `correct` row was read and, where it holds a figure, recomputed), and every other verdict was set by hand with its finding.

Rows: 4051. Verdicts: correct 4010, imprecise 29, misleading 1, wrong 11, unverified 0.


## l1-could-be-luck (210 rows)

S = Casella and Berger 8.1 (null and alternative); exact Binomial(20, 0.5).

| JSON path | claim | verdict | basis |
|---|---|---|---|
| `objectives[0]` | Frame a claim as a null and an alternative hypothesis. | correct | S; figures recomputed (l1.*) |
| `screens[0].prose` | A trader shows you her last 20 trades: 14 winners and 6 losers. She says she has an edge. Suppose instead tha… | correct | S; figures recomputed (l1.*) |
| `screens[0].canvas.state.values` | drawn values {"win": 14, "loss": 6} | correct | figures recomputed (l1.*); labels read against the canvas state |
| `screens[0].canvas.state.caption` | Her record: 20 trades | correct | figures recomputed (l1.*); labels read against the canvas state |
| `screens[0].question` | With no edge at all, how often would 20 trades give 14 or more winners? | correct | S; figures recomputed (l1.*) |
| `screens[0].widget.options[0].text` | option Almost never: less than 1 time in 1,000 | correct | recomputed from the mistake its feedback line names (l1.*) |
| `screens[0].widget.options[0].why` | You judged 14 of 20 as if it were 14 in a row. Luck can reach exactly 14 wins in 38,760 different orders. | correct | read against the option or slip value it answers; S |
| `screens[0].widget.options[1].text` | KEY About 1 time in 17 | correct | recomputed from the item (l1.*); S |
| `screens[0].widget.options[2].text` | option About 1 time in 4 | correct | recomputed from the mistake its feedback line names (l1.*) |
| `screens[0].widget.options[2].why` | That is nearer the chance of 12 or more wins, 0.25. Each extra win beyond 12 makes luck much rarer. | correct | read against the option or slip value it answers; S |
| `screens[0].widget.options[3].text` | option About half the time | correct | recomputed from the mistake its feedback line names (l1.*) |
| `screens[0].widget.options[3].why` | More than half of seasons reach 10, the average. But 14 sits four wins further out. | correct | read against the option or slip value it answers; S |
| `screens[0].hints[0].text` | Ten wins is the most likely count for a coin. How far out is 14? | correct | method of the screen, consistent with its key; S |
| `screens[0].hints[1].text` | Her 14 winners are four more than a coin’s average of 10. | correct | method of the screen, consistent with its key; S |
| `screens[0].hints[2].text` | The exact chance is $P(W \ge 14) = 0.0577$, where $W$ counts the wins in 20 fair trades. | correct | method of the screen, consistent with its key; S |
| `screens[0].feedback.correct` | Luck alone does it about one season in 17. | correct | read against the option or slip value it answers; S |
| `screens[0].feedback.generic` | Not quite right. Picture many traders with no edge, each making 20 trades. | correct | read against the option or slip value it answers; S |
| `screens[0].explain.text` | With a fair coin, 14 or more wins in 20 has chance 0.0577, about one season in 17. That is unusual, but far f… | correct | S; figures recomputed (l1.*) |
| `screens[1].prose` | Each run plays seasons of 20 fair trades and counts the wins. The bars show the share of seasons at each coun… | correct | S; figures recomputed (l1.*) |
| `screens[1].canvas.params.exact` | exact values 0.0, 0.0, 0.0002, 0.0011, 0.0046, 0.0148, 0.037, 0.0739, 0.1201, 0.1602, 0.1762, 0.1602, 0.1201,… | correct | figures recomputed (l1.*); labels read against the canvas state |
| `screens[1].canvas.params.sim` | simulation binomial(20, 0.5) seed 143 | correct | figures recomputed (l1.*); labels read against the canvas state |
| `screens[1].canvas.derive.caption` | {{(ran).toLocaleString('en-GB')}} seasons. Share with 14 or more wins: {{fixed(total(['x14', 'x15', 'x16', 'x… | correct | figures recomputed (l1.*); labels read against the canvas state |
| `screens[1].question` | Run at least 1,000 seasons. What share of them reached 14 or more wins? | correct | S; figures recomputed (l1.*) |
| `screens[1].widget.answer` | key 0.058 tol {"abs": 0.015} | correct | recomputed from the item (l1.*); S |
| `screens[1].widget.accept` | any value from 0.043 to 0.073. The exact share is $P(W \ge 14) = 0.0577$. | correct | S; figures recomputed (l1.*) |
| `screens[1].widget.wrong[0]` | slip one-bar: {"value": 0.037, "tol": {"abs": 0.004}} | correct | recomputed from the mistake its feedback line names (l1.*) |
| `screens[1].widget.wrong[1]` | slip rest: {"value": 0.942, "tol": {"abs": 0.02}} | correct | recomputed from the mistake its feedback line names (l1.*) |
| `screens[1].widget.wrong[2]` | slip percent: {"value": 5.77, "tol": {"abs": 1.5}} | correct | recomputed from the mistake its feedback line names (l1.*) |
| `screens[1].hints[0].text` | Press Run 1,000 and read the caption under the chart. | correct | method of the screen, consistent with its key; S |
| `screens[1].hints[1].text` | Only the coloured bars count: 14 wins and more. | correct | method of the screen, consistent with its key; S |
| `screens[1].hints[2].text` | The caption adds up the coloured bars for you. | correct | method of the screen, consistent with its key; S |
| `screens[1].feedback.correct` | Close to 0.058: a coin-flip trader gets there about one season in 17. | correct | read against the option or slip value it answers; S |
| `screens[1].feedback.generic` | Not quite right. Run 1,000 seasons and read the share in the caption. | correct | read against the option or slip value it answers; S |
| `screens[1].feedback.byKey.one-bar` | You read the 14 bar alone. Seasons with 15, 16 or more wins count too. | correct | read against the option or slip value it answers; S |
| `screens[1].feedback.byKey.rest` | That is the share with 13 or fewer wins. You want the coloured bars. | correct | read against the option or slip value it answers; S |
| `screens[1].feedback.byKey.percent` | Give the share as a decimal: 5.8% is 0.058. | correct | read against the option or slip value it answers; S |
| `screens[1].explain.text` | Your 1,000 seasons gave about 57 with 14 or more wins. As the runs grow, the share settles on the exact value… | correct | S; figures recomputed (l1.*) |
| `screens[2].prose` | You assumed there was no edge, then asked how surprising 14 wins would be. That assumption is the **null hypo… | correct | S; figures recomputed (l1.*) |
| `screens[2].canvas.state.values` | drawn values {"0": 0.0, "1": 0.0, "2": 0.0002, "3": 0.0011, "4": 0.0046, "5": 0.0148, "6": 0.037, "7": 0.0739… | correct | figures recomputed (l1.*); labels read against the canvas state |
| `screens[2].canvas.state.caption` | Wins in 20 trades if $p = 0.5$: $P(W \ge 14) = 0.0577$ | correct | figures recomputed (l1.*); labels read against the canvas state |
| `screens[2].question` | Which pair frames her claim? | correct | S; figures recomputed (l1.*) |
| `screens[2].widget.options[0].text` | KEY $H_0: p = 0.5$ and $H_1: p > 0.5$ | correct | recomputed from the item (l1.*); S |
| `screens[2].widget.options[1].text` | option $H_0: p > 0.5$ and $H_1: p = 0.5$ | correct | recomputed from the mistake its feedback line names (l1.*) |
| `screens[2].widget.options[1].why` | You put her claim in the null. The null is the dull story, no edge, which the data must embarrass. | correct | read against the option or slip value it answers; S |
| `screens[2].widget.options[2].text` | option $H_0: p = 0.7$ and $H_1: p \ne 0.7$ | correct | recomputed from the mistake its feedback line names (l1.*) |
| `screens[2].widget.options[2].why` | You used $14/20 = 0.7$, the win rate in the data. Hypotheses are fixed before the data are seen. | correct | read against the option or slip value it answers; S |
| `screens[2].widget.options[3].text` | option $H_0$: the 14 wins were luck; $H_1$: they were skill | correct | recomputed from the mistake its feedback line names (l1.*) |
| `screens[2].widget.options[3].why` | You wrote the hypotheses about the 14 wins seen. They are about $p$, the true chance behind every trade. | correct | read against the option or slip value it answers; S |
| `screens[2].hints[0].text` | Which hypothesis lets you draw a chart of wins? | correct | method of the screen, consistent with its key; S |
| `screens[2].hints[1].text` | Only one value of $p$ gives the chart on screen. | correct | method of the screen, consistent with its key; S |
| `screens[2].hints[2].text` | Put the dull story, $p = 0.5$, in $H_0$. Put her claim in $H_1$. | correct | method of the screen, consistent with its key; S |
| `screens[2].feedback.correct` | No edge is the null; her claim, $p > 0.5$, is the alternative. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.generic` | Not quite right. The null fixes $p$ at the no-edge value; the alternative is her claim. | correct | read against the option or slip value it answers; S |
| `screens[2].explain.text` | The null pins $p$ to 0.5, so we can draw this chart. Her claim, $p > 0.5$, is the alternative. The test asks … | correct | S; figures recomputed (l1.*) |
| `screens[3].prose` | A risk manager asks a different question: is her win rate different from 0.5, in either direction? Then 6 win… | correct | S; figures recomputed (l1.*) |
| `screens[3].canvas.state.values` | drawn values {"0": 0.0, "1": 0.0, "2": 0.0002, "3": 0.0011, "4": 0.0046, "5": 0.0148, "6": 0.037, "7": 0.0739… | correct | figures recomputed (l1.*); labels read against the canvas state |
| `screens[3].canvas.state.caption` | Wins in 20 trades if $p = 0.5$ | correct | figures recomputed (l1.*); labels read against the canvas state |
| `screens[3].question` | Tap every win count at least as far from 10 as 14 is. | correct | S; figures recomputed (l1.*) |
| `screens[3].widget.answer` | key ["x0", "x1", "x2", "x3", "x4", "x5", "x6", "x14", "x15", "x16", "x17", "x18", "x19", "x20"] | correct | recomputed from the item (l1.*); S |
| `screens[3].widget.wrong[0]` | slip one-tail: {"set": ["x14", "x15", "x16", "x17", "x18", "x19", "x20"]} | correct | recomputed from the mistake its feedback line names (l1.*) |
| `screens[3].hints[0].text` | How far is 14 from 10? Which counts below 10 are just as far? | correct | method of the screen, consistent with its key; S |
| `screens[3].hints[1].text` | 6 and 14 are both four wins from 10. | correct | method of the screen, consistent with its key; S |
| `screens[3].hints[2].text` | Tap 0 to 6 and 14 to 20: fourteen bars in all. | correct | method of the screen, consistent with its key; S |
| `screens[3].feedback.correct` | Both tails: 6 or fewer, and 14 or more. | correct | read against the option or slip value it answers; S |
| `screens[3].feedback.generic` | Not quite right. Tap the counts four or more wins from 10, on both sides. | correct | read against the option or slip value it answers; S |
| `screens[3].feedback.byKey.one-tail` | You tapped only the top tail. Under $p \ne 0.5$, 6 wins or fewer is just as far from 10. | correct | read against the option or slip value it answers; S |
| `screens[3].feedback.byKey.x7` | 7 wins is three from 10, closer than 14 is. Tap only counts at least four wins from 10. | correct | read against the option or slip value it answers; S |
| `screens[3].feedback.byKey.x8` | 8 wins is 2 from 10, closer than 14 is. Tap only counts at least four wins from 10. | correct | read against the option or slip value it answers; S |
| `screens[3].feedback.byKey.x9` | 9 wins is 1 from 10, closer than 14 is. Tap only counts at least four wins from 10. | correct | read against the option or slip value it answers; S |
| `screens[3].feedback.byKey.x10` | 10 wins is the centre itself. Tap only counts at least four wins from 10. | correct | read against the option or slip value it answers; S |
| `screens[3].feedback.byKey.x11` | 11 wins is 1 from 10, closer than 14 is. Tap only counts at least four wins from 10. | correct | read against the option or slip value it answers; S |
| `screens[3].feedback.byKey.x12` | 12 wins is 2 from 10, closer than 14 is. Tap only counts at least four wins from 10. | correct | read against the option or slip value it answers; S |
| `screens[3].feedback.byKey.x13` | 13 wins is three from 10, closer than 14 is. Tap only counts at least four wins from 10. | correct | read against the option or slip value it answers; S |
| `screens[3].explain.text` | You tapped both tails: 6 wins or fewer, and 14 or more. Each is at least four wins from 10. A two-sided test … | correct | S; figures recomputed (l1.*) |
| `screens[4].prose` | The chart is symmetric about 10, because a fair trade wins and loses with equal chance. So $P(W \le 6) = P(W … | correct | S; figures recomputed (l1.*) |
| `screens[4].canvas.state.values` | drawn values {"0": 0.0, "1": 0.0, "2": 0.0002, "3": 0.0011, "4": 0.0046, "5": 0.0148, "6": 0.037, "7": 0.0739… | correct | figures recomputed (l1.*); labels read against the canvas state |
| `screens[4].canvas.state.caption` | Coloured: at least four wins from 10 | correct | figures recomputed (l1.*); labels read against the canvas state |
| `screens[4].question` | Under $H_0$, what is the chance of a result at least as far from 10 as 14 wins? | correct | S; figures recomputed (l1.*) |
| `screens[4].widget.answer` | key 0.1153 tol {"abs": 0.0005} | correct | recomputed from the item (l1.*); S |
| `screens[4].widget.accept` | $0.0577 + 0.0577 = 0.1153$ (0.1153 ± 0.0005) | wrong | finding 3: printed arithmetic false at its printed precision (script F3.l1.s4) |
| `screens[4].widget.wrong[0]` | slip one-tail: {"value": 0.0577, "tol": {"abs": 0.0005}} | correct | recomputed from the mistake its feedback line names (l1.*) |
| `screens[4].widget.wrong[1]` | slip half: {"value": 0.0288, "tol": {"abs": 0.0005}} | correct | recomputed from the mistake its feedback line names (l1.*) |
| `screens[4].widget.wrong[2]` | slip inside: {"value": 0.8847, "tol": {"abs": 0.0005}} | correct | recomputed from the mistake its feedback line names (l1.*) |
| `screens[4].hints[0].text` | Which coloured tails count now? | correct | method of the screen, consistent with its key; S |
| `screens[4].hints[1].text` | Both tails count, and they are mirror images. | correct | method of the screen, consistent with its key; S |
| `screens[4].hints[2].text` | Add the two tails: $0.0577 + 0.0577$. | correct | method of the screen, consistent with its key; S |
| `screens[4].feedback.correct` | Twice 0.0577: 0.1153. | correct | read against the option or slip value it answers; S |
| `screens[4].feedback.generic` | Not quite right. Add the chances of both coloured tails. | correct | read against the option or slip value it answers; S |
| `screens[4].feedback.byKey.one-tail` | That is the top tail alone. The two-sided question counts 6 or fewer wins too. | correct | read against the option or slip value it answers; S |
| `screens[4].feedback.byKey.half` | You halved the tail. Two-sided adds the other tail, so the chance grows. | correct | read against the option or slip value it answers; S |
| `screens[4].feedback.byKey.inside` | That is the chance of landing between 7 and 13. You want the two tails. | correct | read against the option or slip value it answers; S |
| `screens[4].explain.text` | Both tails count, so the chance is $0.0577 + 0.0577 = 0.1153$. The same 14 wins look twice as ordinary under … | wrong | finding 3: printed arithmetic false at its printed precision (script F3.l1.s4) |
| `screens[5].prose` | A third trader wins exactly 10 of 20, the most likely count if $p = 0.5$. The data could hardly fit $H_0$ bet… | correct | S; figures recomputed (l1.*) |
| `screens[5].canvas.state.values` | drawn values {"0": 0.0, "1": 0.0, "2": 0.0002, "3": 0.0011, "4": 0.0046, "5": 0.0148, "6": 0.037, "7": 0.0739… | correct | figures recomputed (l1.*); labels read against the canvas state |
| `screens[5].canvas.state.caption` | Her 10 wins sit at the peak: $P(W \ge 10) = 0.588$ | correct | figures recomputed (l1.*); labels read against the canvas state |
| `screens[5].question` | What does her record show about $H_0: p = 0.5$? | correct | S; figures recomputed (l1.*) |
| `screens[5].widget.options[0].text` | KEY No evidence against $H_0$, but it does not show that $p$ is exactly 0.5 | correct | recomputed from the item (l1.*); S |
| `screens[5].widget.options[1].text` | option It proves she has no edge | correct | recomputed from the mistake its feedback line names (l1.*) |
| `screens[5].widget.options[1].why` | You read a perfect fit as proof. A trader with $p = 0.55$ also reaches 10 or more wins three times in four. | correct | read against the option or slip value it answers; S |
| `screens[5].widget.options[2].text` | option It is evidence she is worse than a coin | correct | recomputed from the mistake its feedback line names (l1.*) |
| `screens[5].widget.options[2].why` | Ten wins is the centre of the null chart, not its low tail. | correct | read against the option or slip value it answers; S |
| `screens[5].widget.options[3].text` | option The test cannot be used on a result at the centre | correct | recomputed from the mistake its feedback line names (l1.*) |
| `screens[5].widget.options[3].why` | It can: $P(W \ge 10) = 0.588$. The answer is simply that 10 wins is not surprising. | correct | read against the option or slip value it answers; S |
| `screens[5].hints[0].text` | Would a trader with a small edge, say $p = 0.55$, often win 10 of 20? | correct | method of the screen, consistent with its key; S |
| `screens[5].hints[1].text` | Her count sits at the peak of the null chart. | correct | method of the screen, consistent with its key; S |
| `screens[5].hints[2].text` | A test can find evidence against $H_0$. It cannot show $H_0$ is true. | correct | method of the screen, consistent with its key; S |
| `screens[5].feedback.correct` | Fitting the null is not proving it. | correct | read against the option or slip value it answers; S |
| `screens[5].feedback.generic` | Not quite right. Ask whether a small edge could also produce 10 wins. | correct | read against the option or slip value it answers; S |
| `screens[5].explain.text` | Under $H_0$, 10 or more wins has chance 0.588, so nothing here is surprising. But $p = 0.55$ gives 10 or more… | correct | S; figures recomputed (l1.*) |
| `screens[6].prose` | A colleague sets up the test the other way round. $H_0$: she has an edge, $p > 0.5$. $H_1$: no edge, $p = 0.5… | correct | S; figures recomputed (l1.*) |
| `screens[6].canvas.state.values` | drawn values {"0": 0.0, "1": 0.0, "2": 0.0002, "3": 0.0011, "4": 0.0046, "5": 0.0148, "6": 0.037, "7": 0.0739… | correct | figures recomputed (l1.*); labels read against the canvas state |
| `screens[6].canvas.state.caption` | This chart needs one value of $p$. “$p > 0.5$” gives no single chart. | correct | figures recomputed (l1.*); labels read against the canvas state |
| `screens[6].question` | What is wrong with his set-up? | correct | S; figures recomputed (l1.*) |
| `screens[6].widget.options[0].text` | KEY $H_0$ must fix $p$ at one value so that surprise can be measured. Her claim belongs in $H_1$. | imprecise | finding 5: a null may be a range (Casella and Berger Definition 8.1.3 and Example 8.3.3, H0: theta <= theta0); the test is sized at its boundary |
| `screens[6].widget.options[1].text` | option Nothing: either way round gives the same answer | correct | recomputed from the mistake its feedback line names (l1.*) |
| `screens[6].widget.options[1].why` | You swapped the roles. A test can only reject $H_0$, so with her claim there the best it can say is “not reje… | correct | read against the option or slip value it answers; S |
| `screens[6].widget.options[2].text` | option The null should be $p = 0.7$, her win rate in these trades | correct | recomputed from the mistake its feedback line names (l1.*) |
| `screens[6].widget.options[2].why` | You took the null from the data being tested. Data always fit a null built from themselves. | correct | read against the option or slip value it answers; S |
| `screens[6].widget.options[3].text` | option The alternative should be $p < 0.5$ | correct | recomputed from the mistake its feedback line names (l1.*) |
| `screens[6].widget.options[3].why` | That asks whether she is worse than a coin. Her claim is that she is better. | correct | read against the option or slip value it answers; S |
| `screens[6].hints[0].text` | Which value of $p$ would you use to draw the chart under his $H_0$? | correct | method of the screen, consistent with its key; S |
| `screens[6].hints[1].text` | This chart exists only because $p$ is fixed at 0.5. | correct | method of the screen, consistent with its key; S |
| `screens[6].hints[2].text` | A null must name one value. The claim we hope to show goes in $H_1$. | imprecise | finding 5: a null may be a range (Casella and Berger Definition 8.1.3 and Example 8.3.3, H0: theta <= theta0); the test is sized at its boundary |
| `screens[6].feedback.correct` | The dull story goes in $H_0$; the claim goes in $H_1$. | correct | read against the option or slip value it answers; S |
| `screens[6].feedback.generic` | Not quite right. Ask which hypothesis the test can reject, and which one fixes $p$. | correct | read against the option or slip value it answers; S |
| `screens[6].feedback.byKey.same` | You swapped the roles. A test can only reject $H_0$, so with her claim there the best it can say is “not reje… | correct | read against the option or slip value it answers; S |
| `screens[6].feedback.byKey.data` | You took the null from the data being tested. Data always fit a null built from themselves. | correct | read against the option or slip value it answers; S |
| `screens[6].explain.text` | Under “$p > 0.5$” there is no single chart, so no chance can be computed. Worse, failing to reject a null is … | correct | S; figures recomputed (l1.*) |
| `screens[7].prose` | Each time you did three things. State $H_0$, which fixes one value: $p = p_0$. State $H_1$, the claim: one-si… | imprecise | finding 5: a null may be a range (Casella and Berger Definition 8.1.3 and Example 8.3.3, H0: theta <= theta0); the test is sized at its boundary |
| `screens[7].question` | Which of these can serve as a null hypothesis for a win rate? | correct | S; figures recomputed (l1.*) |
| `screens[7].widget.options[0].text` | KEY $p = 0.5$ | correct | recomputed from the item (l1.*); S |
| `screens[7].widget.options[1].text` | option $p > 0.5$ | correct | recomputed from the mistake its feedback line names (l1.*) |
| `screens[7].widget.options[1].why` | You chose a range of values. A range gives no single chart to measure surprise against. | imprecise | finding 5: a null may be a range (Casella and Berger Definition 8.1.3 and Example 8.3.3, H0: theta <= theta0); the test is sized at its boundary |
| `screens[7].widget.options[2].text` | option $\hat p = 0.7$ | correct | recomputed from the mistake its feedback line names (l1.*) |
| `screens[7].widget.options[2].why` | You chose $\hat p$, which is computed from the data. A hypothesis is about the true $p$. | correct | read against the option or slip value it answers; S |
| `screens[7].widget.options[3].text` | option $P(H_0) = 0.5$ | correct | recomputed from the mistake its feedback line names (l1.*) |
| `screens[7].widget.options[3].why` | You wrote a chance that a hypothesis is true. A hypothesis is a statement about $p$ itself. | correct | read against the option or slip value it answers; S |
| `screens[7].feedback.correct` | One fixed value of the true $p$. | imprecise | finding 5: a null may be a range (Casella and Berger Definition 8.1.3 and Example 8.3.3, H0: theta <= theta0); the test is sized at its boundary |
| `screens[7].feedback.generic` | Not quite right. A null names one value of the true parameter. | imprecise | finding 5: a null may be a range (Casella and Berger Definition 8.1.3 and Example 8.3.3, H0: theta <= theta0); the test is sized at its boundary |
| `screens[8].prose` | Three claims reach the research meeting. Frame each one as a test: a null and an alternative. Two cards are s… | correct | S; figures recomputed (l1.*) |
| `screens[8].canvas.params.rows[0]` | This value factor earns a premium / mean monthly return $\mu$ | correct | figures recomputed (l1.*); labels read against the canvas state |
| `screens[8].canvas.params.rows[1]` | This change to the algorithm improved fill rates / fill rate $f$; it was 0.60 before | correct | figures recomputed (l1.*); labels read against the canvas state |
| `screens[8].canvas.params.rows[2]` | The two desks' daily P&L differ / mean daily P&L, $\mu_A$ and $\mu_B$ | correct | figures recomputed (l1.*); labels read against the canvas state |
| `screens[8].question` | Place a null and an alternative for each claim. | correct | S; figures recomputed (l1.*) |
| `screens[8].widget.slots` | key [["fac0", ["f0"]], ["fac1", ["f1"]], ["fill0", ["r0"]], ["fill1", ["r1"]], ["desk0", ["d0"]], ["desk1", [… | correct | recomputed from the item (l1.*); S |
| `screens[8].hints[0].text` | Each null says nothing is going on: no premium, no change, no difference. | correct | method of the screen, consistent with its key; S |
| `screens[8].hints[1].text` | Read the verbs: “earns”, “improved” and “differ”. Which name a direction? | correct | method of the screen, consistent with its key; S |
| `screens[8].hints[2].text` | Factor: $\mu = 0$ against $\mu > 0$. Fills: $f = 0.60$ against $f > 0.60$. Desks: $\mu_A = \mu_B$ against $\m… | correct | method of the screen, consistent with its key; S |
| `screens[8].feedback.correct` | Three dull nulls, and the claims as alternatives. | correct | read against the option or slip value it answers; S |
| `screens[8].feedback.generic` | Not quite right. Each null is “nothing is going on”; each alternative is the claim. | correct | read against the option or slip value it answers; S |
| `screens[8].feedback.byKey.xd` | “Differ” names no direction. Use $\mu_A \ne \mu_B$ unless you said in advance which desk should be higher. | correct | read against the option or slip value it answers; S |
| `screens[8].feedback.byKey.xr` | The claim is that fills improved, which is a direction. Use $f > 0.60$. | correct | read against the option or slip value it answers; S |
| `screens[8].feedback.byKey.f1` | A premium is the claim, so $\mu > 0$ goes in $H_1$. The null is no premium, $\mu = 0$. | correct | read against the option or slip value it answers; S |
| `screens[8].feedback.byKey.r1` | An improvement is the claim, so $f > 0.60$ goes in $H_1$. The null is no change, $f = 0.60$. | correct | read against the option or slip value it answers; S |
| `screens[8].feedback.byKey.d1` | A difference is the claim, so $\mu_A \ne \mu_B$ goes in $H_1$. The null is no difference. | correct | read against the option or slip value it answers; S |
| `screens[8].explain.text` | Each null is the dull story: no premium, no change, no difference. “Earns” and “improved” name a direction, s… | correct | S; figures recomputed (l1.*) |
| `summary.ideas[0]` | The null hypothesis $H_0$ is the dull story, such as no edge: $p = 0.5$. The claim goes in the alternative $H… | correct | S; figures recomputed (l1.*) |
| `summary.ideas[1]` | A test asks how often luck alone gives data at least as extreme as yours. Fourteen or more wins in 20 fair tr… | correct | S; figures recomputed (l1.*) |
| `summary.ideas[2]` | A one-sided $H_1$, such as $p > 0.5$, counts one tail. A two-sided $H_1$, $p \ne 0.5$, counts both. Choose be… | correct | S; figures recomputed (l1.*) |
| `summary.formula.name` | Fourteen or more wins by luck | correct | S; figures recomputed (l1.*) |
| `summary.formula.tex` | P(W \ge 14 \mid p = 0.5) = \sum_{k=14}^{20} \binom{20}{k} 0.5^{20} = 0.0577 | correct | S; figures recomputed (l1.*) |
| `summary.formula.note` | Count every result at least as extreme as the one seen. | correct | S; figures recomputed (l1.*) |
| `summary.trap` | The claim never goes in $H_0$, and a test never proves $H_0$. Data that fit the null are only no evidence aga… | correct | S; figures recomputed (l1.*) |
| `quiz[0].prose` | A signal calls the next day’s direction correctly on 58 of 100 days. You want to know whether it beats a coin. | correct | S; figures recomputed (l1.*) |
| `quiz[0].question` | Which pair of hypotheses fits? | correct | S; figures recomputed (l1.*) |
| `quiz[0].widget.options[0].text` | KEY $H_0: p = 0.5$ and $H_1: p > 0.5$ | correct | recomputed from the item (l1.*); S |
| `quiz[0].widget.options[1].text` | option $H_0: p = 0.58$ and $H_1: p \ne 0.58$ | correct | recomputed from the mistake its feedback line names (l1.*) |
| `quiz[0].widget.options[1].why` | You built the null from the 58 days seen. The null is the no-skill value, 0.5. | correct | read against the option or slip value it answers; S |
| `quiz[0].widget.options[2].text` | option $H_0: p > 0.5$ and $H_1: p = 0.5$ | correct | recomputed from the mistake its feedback line names (l1.*) |
| `quiz[0].widget.options[2].why` | You put the claim in the null. The claim goes in $H_1$. | correct | read against the option or slip value it answers; S |
| `quiz[0].widget.options[3].text` | option $H_0: p = 0.5$ and $H_1: p < 0.5$ | correct | recomputed from the mistake its feedback line names (l1.*) |
| `quiz[0].widget.options[3].why` | That alternative says the signal is worse than a coin. The claim is that it is better. | correct | read against the option or slip value it answers; S |
| `quiz[0].feedback.correct` | No skill is the null; beating a coin is the alternative. | correct | read against the option or slip value it answers; S |
| `quiz[0].feedback.generic` | Not quite right. Fix the null at the no-skill value. | correct | read against the option or slip value it answers; S |
| `quiz[0].explain.text` | A coin calls direction with chance 0.5, so $H_0: p = 0.5$. “Beats a coin” names a direction, so $H_1: p > 0.5… | correct | S; figures recomputed (l1.*) |
| `quiz[1].prose` | A risk model should be breached on 5% of days. Too many breaches means it understates risk; too few means it … | correct | S; figures recomputed (l1.*) |
| `quiz[1].question` | Which alternative fits a check of the model? | correct | S; figures recomputed (l1.*) |
| `quiz[1].widget.options[0].text` | KEY $H_1: p \ne 0.05$ | correct | recomputed from the item (l1.*); S |
| `quiz[1].widget.options[1].text` | option $H_1: p > 0.05$ | correct | recomputed from the mistake its feedback line names (l1.*) |
| `quiz[1].widget.options[1].why` | You counted only too many breaches. Too few is also a failure here. | correct | read against the option or slip value it answers; S |
| `quiz[1].widget.options[2].text` | option $H_1: p = 0.05$ | correct | recomputed from the mistake its feedback line names (l1.*) |
| `quiz[1].widget.options[2].why` | That is the null: the model is right. | correct | read against the option or slip value it answers; S |
| `quiz[1].widget.options[3].text` | option $H_1: p < 0.05$ | correct | recomputed from the mistake its feedback line names (l1.*) |
| `quiz[1].widget.options[3].why` | You counted only too few breaches. Too many is also a failure here. | correct | read against the option or slip value it answers; S |
| `quiz[1].feedback.correct` | Either direction is a failure, so the test is two-sided. | correct | read against the option or slip value it answers; S |
| `quiz[1].feedback.generic` | Not quite right. Ask which breach rates would count against the model. | correct | read against the option or slip value it answers; S |
| `quiz[1].explain.text` | The model fails if breaches are too frequent or too rare. So the alternative is two-sided, $p \ne 0.05$, agai… | correct | S; figures recomputed (l1.*) |
| `quiz[2].prose` | Under $H_0: p = 0.5$ for 20 trades, $P(W \ge 14) = 0.0577$. Another trader won only 6 of 20, and you test $H_… | correct | S; figures recomputed (l1.*) |
| `quiz[2].question` | What is $P(W \le 6)$ under $H_0$? | correct | S; figures recomputed (l1.*) |
| `quiz[2].widget.answer` | key 0.0577 tol {"abs": 0.0005} | correct | recomputed from the item (l1.*); S |
| `quiz[2].widget.accept` | 0.0577, by symmetry with 14 or more wins (± 0.0005) | correct | S; figures recomputed (l1.*) |
| `quiz[2].widget.wrong[0]` | slip complement: {"value": 0.9423, "tol": {"abs": 0.0005}} | correct | recomputed from the mistake its feedback line names (l1.*) |
| `quiz[2].widget.wrong[1]` | slip both: {"value": 0.1153, "tol": {"abs": 0.0005}} | correct | recomputed from the mistake its feedback line names (l1.*) |
| `quiz[2].feedback.correct` | By symmetry, the same 0.0577. | correct | read against the option or slip value it answers; S |
| `quiz[2].feedback.generic` | Not quite right. Under $p = 0.5$ the chart is a mirror image about 10. | correct | read against the option or slip value it answers; S |
| `quiz[2].feedback.byKey.complement` | That is the chance of 7 or more wins. You want 6 or fewer. | correct | read against the option or slip value it answers; S |
| `quiz[2].feedback.byKey.both` | That adds both tails. The alternative $p < 0.5$ counts only the low tail. | correct | read against the option or slip value it answers; S |
| `quiz[2].explain.text` | With $p = 0.5$, winning $k$ trades is as likely as losing $k$. So 6 or fewer wins mirrors 14 or more: $P(W \l… | correct | S; figures recomputed (l1.*) |
| `quiz[3].prose` | A test of $H_0$: “no edge” gives a result in the middle of the null chart. A colleague writes: “We have shown… | correct | S; figures recomputed (l1.*) |
| `quiz[3].question` | Which correction is right? | correct | S; figures recomputed (l1.*) |
| `quiz[3].widget.options[0].text` | KEY We found no evidence of an edge; a small edge could still exist | correct | recomputed from the item (l1.*); S |
| `quiz[3].widget.options[1].text` | option The statement is fine: a central result proves $H_0$ | correct | recomputed from the mistake its feedback line names (l1.*) |
| `quiz[3].widget.options[1].why` | You treated a good fit as proof. A small edge would give a central result often too. | correct | read against the option or slip value it answers; S |
| `quiz[3].widget.options[2].text` | option We should now make “edge” the null and test again | correct | recomputed from the mistake its feedback line names (l1.*) |
| `quiz[3].widget.options[2].why` | You moved the claim into the null. A test can never support its own null. | correct | read against the option or slip value it answers; S |
| `quiz[3].widget.options[3].text` | option The result shows the strategy loses money | correct | recomputed from the mistake its feedback line names (l1.*) |
| `quiz[3].widget.options[3].why` | A central result says nothing about losses. It is simply unsurprising under no edge. | correct | read against the option or slip value it answers; S |
| `quiz[3].feedback.correct` | Not rejecting is not proving. | correct | read against the option or slip value it answers; S |
| `quiz[3].feedback.generic` | Not quite right. Ask whether a small edge could have produced the same result. | correct | read against the option or slip value it answers; S |
| `quiz[3].explain.text` | A result in the middle of the null chart is no evidence against $H_0$. A strategy with a small edge produces … | correct | S; figures recomputed (l1.*) |

## l2-measuring-surprise (197 rows)

S = Casella and Berger 8.2.1 and 5.5 (z statistic, central limit theorem).

| JSON path | claim | verdict | basis |
|---|---|---|---|
| `objectives[0]` | Compute a $z$ statistic for a sample mean. | correct | S; figures recomputed (l2.*, mc.size.z) |
| `screens[0].prose` | Two records, each judged against a no-skill mean of 0. Strategy A averaged 0.3% a day over 100 days. Fund B a… | correct | S; figures recomputed (l2.*, mc.size.z) |
| `screens[0].canvas.params.rows[0]` | A / 0.3% a day / 1% / 100 | correct | figures recomputed (l2.*, mc.size.z); labels read against the canvas state |
| `screens[0].canvas.params.rows[1]` | B / 2% a month / 5% / 12 | correct | figures recomputed (l2.*, mc.size.z); labels read against the canvas state |
| `screens[0].question` | If neither had any skill, which average would be more surprising? | correct | S; figures recomputed (l2.*, mc.size.z) |
| `screens[0].widget.options[0].text` | KEY A’s 0.3%, though it is the smaller number | correct | recomputed from the item (l2.*, mc.size.z); S |
| `screens[0].widget.options[1].text` | option B’s 2%, because it is the bigger number | correct | recomputed from the mistake its feedback line names (l2.*, mc.size.z) |
| `screens[0].widget.options[1].why` | You compared the raw averages. B’s luck is far wider: $5\%/\sqrt{12} \approx 1.44\%$, against A’s $1\%/\sqrt{… | correct | read against the option or slip value it answers; S |
| `screens[0].widget.options[2].text` | option Equally surprising, since both are above 0 | correct | recomputed from the mistake its feedback line names (l2.*, mc.size.z) |
| `screens[0].widget.options[2].why` | Being above 0 is not enough. What matters is how far above, measured in each record’s own noise. | correct | read against the option or slip value it answers; S |
| `screens[0].widget.options[3].text` | option They cannot be compared: days and months differ | correct | recomputed from the mistake its feedback line names (l2.*, mc.size.z) |
| `screens[0].widget.options[3].why` | They can, once each average is measured in units of its own standard error. | correct | read against the option or slip value it answers; S |
| `screens[0].hints[0].text` | How far could luck move each average? Use the standard error $\sigma/\sqrt n$. | correct | method of the screen, consistent with its key; S |
| `screens[0].hints[1].text` | A’s standard error is $1\%/\sqrt{100} = 0.1\%$. B’s is $5\%/\sqrt{12} \approx 1.44\%$. | correct | method of the screen, consistent with its key; S |
| `screens[0].hints[2].text` | A sits $0.3/0.1 = 3$ standard errors above 0. B sits $2/1.44 \approx 1.39$. | correct | method of the screen, consistent with its key; S |
| `screens[0].feedback.correct` | A sits 3 standard errors above 0; B only about 1.4. | correct | read against the option or slip value it answers; S |
| `screens[0].feedback.generic` | Not quite right. Measure each average against the luck it could contain. | correct | read against the option or slip value it answers; S |
| `screens[0].explain.text` | A’s average is 3 standard errors above 0, while B’s is about 1.39. Luck reaches 1.39 standard errors often an… | correct | S; figures recomputed (l2.*, mc.size.z) |
| `screens[1].prose` | A strategy with no skill has true mean $\mu_0 = 0$ and daily sd $\sigma = 1\%$. Over $n = 100$ days its avera… | correct | S; figures recomputed (l2.*, mc.size.z) |
| `screens[1].canvas.derive.caption` | $\bar x = {{fixed(xbar, 2)}}\%$ is {{fixed(xbar / 0.1, 2)}} standard errors from $\mu_0 = 0$ | correct | figures recomputed (l2.*, mc.size.z); labels read against the canvas state |
| `screens[1].question` | Slide until the shaded tail is just under 0.025. How many standard errors above $\mu_0$ is $\bar x$? | correct | S; figures recomputed (l2.*, mc.size.z) |
| `screens[1].widget.answer` | key 2 tol {"abs": 0.05} | correct | recomputed from the item (l2.*, mc.size.z); S |
| `screens[1].widget.accept` | about 2 (1.95 to 2.05). At $\bar x = 0.20\%$ the tail is 0.0228; the exact cut-off is 1.96. | correct | S; figures recomputed (l2.*, mc.size.z) |
| `screens[1].widget.wrong[0]` | slip xbar: {"value": 0.2, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (l2.*, mc.size.z) |
| `screens[1].widget.wrong[1]` | slip tail: {"value": 0.025, "tol": {"abs": 0.002}} | correct | recomputed from the mistake its feedback line names (l2.*, mc.size.z) |
| `screens[1].hints[0].text` | Watch the tail label above the curve as you slide. | correct | method of the screen, consistent with its key; S |
| `screens[1].hints[1].text` | The caption counts the standard errors for you. | correct | method of the screen, consistent with its key; S |
| `screens[1].hints[2].text` | At $\bar x = 0.20\%$ the tail is 0.0228, just under 0.025. Read the count in the caption. | correct | method of the screen, consistent with its key; S |
| `screens[1].feedback.correct` | Two standard errors: $0.20\% / 0.1\%$. | correct | read against the option or slip value it answers; S |
| `screens[1].feedback.generic` | Not quite right. Stop where the tail first drops below 0.025, then read the caption. | correct | read against the option or slip value it answers; S |
| `screens[1].feedback.byKey.xbar` | You gave $\bar x$ itself, in per cent. The question asks how many standard errors that is. | correct | read against the option or slip value it answers; S |
| `screens[1].feedback.byKey.tail` | That is the tail chance. The question asks for the count of standard errors in the caption. | correct | read against the option or slip value it answers; S |
| `screens[1].explain.text` | The tail first drops below 0.025 at $\bar x = 0.20\%$, two standard errors above 0. The exact cut-off is 1.96… | correct | S; figures recomputed (l2.*, mc.size.z) |
| `screens[2].prose` | The count you read is the **$z$ statistic**: how many standard errors the observed average sits from the null… | correct | S; figures recomputed (l2.*, mc.size.z) |
| `screens[2].canvas.state.caption` | Null curve: centre $\mu_0 = 0$, standard error $1\%/\sqrt{64}$ | correct | figures recomputed (l2.*, mc.size.z); labels read against the canvas state |
| `screens[2].question` | What is $z$? | correct | S; figures recomputed (l2.*, mc.size.z) |
| `screens[2].widget.answer` | key 2 tol {"abs": 0.01} | correct | recomputed from the item (l2.*, mc.size.z); S |
| `screens[2].widget.accept` | 2 (± 0.01): $0.25 / (1/\sqrt{64}) = 0.25/0.125$ | correct | S; figures recomputed (l2.*, mc.size.z) |
| `screens[2].widget.wrong[0]` | slip sigma: {"value": 0.25, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (l2.*, mc.size.z) |
| `screens[2].widget.wrong[1]` | slip over-n: {"value": 16, "tol": {"abs": 0.05}} | correct | recomputed from the mistake its feedback line names (l2.*, mc.size.z) |
| `screens[2].widget.wrong[2]` | slip times-root: {"value": 0.03125, "tol": {"abs": 0.002}} | correct | recomputed from the mistake its feedback line names (l2.*, mc.size.z) |
| `screens[2].hints[0].text` | Find the standard error $\sigma/\sqrt n$ first. | correct | method of the screen, consistent with its key; S |
| `screens[2].hints[1].text` | The shaded tail starts at $\bar x = 0.25$. | correct | method of the screen, consistent with its key; S |
| `screens[2].hints[2].text` | $1\%/\sqrt{64} = 0.125\%$, so $z = 0.25/0.125$. | correct | method of the screen, consistent with its key; S |
| `screens[2].feedback.correct` | $z = 0.25/0.125 = 2$. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.generic` | Not quite right. Divide $\bar x - \mu_0$ by $\sigma/\sqrt n$. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.byKey.sigma` | You divided by $\sigma = 1\%$, the noise of one day. Divide by the standard error of the 64-day average. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.byKey.over-n` | You divided by $\sigma/n$. Averaging shrinks the noise by $\sqrt n$, not by $n$. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.byKey.times-root` | You divided by $\sigma\sqrt n$. The standard error is $\sigma$ divided by $\sqrt n$. | correct | read against the option or slip value it answers; S |
| `screens[2].explain.text` | The standard error is $1\%/8 = 0.125\%$. So $\bar x = 0.25\%$ is $z = 2$ standard errors above $\mu_0 = 0$. T… | correct | S; figures recomputed (l2.*, mc.size.z) |
| `screens[3].prose` | An execution algorithm used to slip $\mu_0 = 2.0$ basis points (bp) per order, with $\sigma = 6$ bp. After a … | correct | S; figures recomputed (l2.*, mc.size.z) |
| `screens[3].canvas.derive.caption` | Observed average $\bar x = {{fixed(xbar, 2)}}$ bp | correct | figures recomputed (l2.*, mc.size.z); labels read against the canvas state |
| `screens[3].question` | Slide $\bar x$ to the value that gives $z = -1.96$. | correct | S; figures recomputed (l2.*, mc.size.z) |
| `screens[3].widget.answer` | key 1.02 tol 0.015 | correct | recomputed from the item (l2.*, mc.size.z); S |
| `screens[3].widget.wrong[0]` | slip above: {"from": 2.9, "to": 3.06} | correct | recomputed from the mistake its feedback line names (l2.*, mc.size.z) |
| `screens[3].widget.wrong[1]` | slip one-se: {"from": 1.45, "to": 1.55} | correct | recomputed from the mistake its feedback line names (l2.*, mc.size.z) |
| `screens[3].hints[0].text` | Find the standard error first: $6/\sqrt{144}$. | correct | method of the screen, consistent with its key; S |
| `screens[3].hints[1].text` | The curve is centred on $\mu_0 = 2.0$, not on 0. | correct | method of the screen, consistent with its key; S |
| `screens[3].hints[2].text` | $\bar x = 2.0 - 1.96 \times 0.5 = 1.02$ bp. | correct | method of the screen, consistent with its key; S |
| `screens[3].feedback.correct` | $1.02 = 2.0 - 1.96 \times 0.5$. | correct | read against the option or slip value it answers; S |
| `screens[3].feedback.generic` | Not quite right. Go 1.96 standard errors below the null mean of 2.0. | correct | read against the option or slip value it answers; S |
| `screens[3].feedback.byKey.above` | You went 1.96 standard errors above the null mean. A negative $z$ sits below it. | correct | read against the option or slip value it answers; S |
| `screens[3].feedback.byKey.one-se` | That is one standard error below 2.0. Go 1.96 of them. | correct | read against the option or slip value it answers; S |
| `screens[3].explain.text` | The standard error is $6/12 = 0.5$ bp. So $z = -1.96$ sits at $\bar x = 2.0 - 0.98 = 1.02$ bp. An average bel… | correct | S; figures recomputed (l2.*, mc.size.z) |
| `screens[4].prose` | Under $H_0$, $z$ is close to $N(0, 1)$ whatever the test. The middle 95% lies between $-1.96$ and $1.96$. A t… | correct | S; figures recomputed (l2.*, mc.size.z) |
| `screens[4].question` | Which results are surprising at 5%, two-sided? Select all that apply. | correct | S; figures recomputed (l2.*, mc.size.z) |
| `screens[4].widget.options[0].text` | KEY $z = 2.30$ | correct | recomputed from the item (l2.*, mc.size.z); S |
| `screens[4].widget.options[1].text` | KEY $z = -2.10$ | correct | recomputed from the item (l2.*, mc.size.z); S |
| `screens[4].widget.options[2].text` | option $z = 1.90$ | correct | recomputed from the mistake its feedback line names (l2.*, mc.size.z) |
| `screens[4].widget.options[2].why` | You counted 1.90 as surprising. It is close to 1.96, but still inside. | correct | read against the option or slip value it answers; S |
| `screens[4].widget.options[3].text` | option $z = -1.50$ | correct | recomputed from the mistake its feedback line names (l2.*, mc.size.z) |
| `screens[4].widget.options[3].why` | You counted −1.50. It sits well inside the middle 95%. | correct | read against the option or slip value it answers; S |
| `screens[4].widget.options[4].text` | KEY $z = 3.00$ | correct | recomputed from the item (l2.*, mc.size.z); S |
| `screens[4].widget.options[5].text` | option $z = 0.08$ | correct | recomputed from the mistake its feedback line names (l2.*, mc.size.z) |
| `screens[4].widget.options[5].why` | You counted 0.08. It is almost exactly at the centre. | correct | read against the option or slip value it answers; S |
| `screens[4].hints[0].text` | Compare the size of each $z$ with 1.96, ignoring its sign. | correct | method of the screen, consistent with its key; S |
| `screens[4].hints[1].text` | Surprising values lie outside the shaded middle. | correct | method of the screen, consistent with its key; S |
| `screens[4].hints[2].text` | Only $\|z\| > 1.96$ counts: 2.30, −2.10 and 3.00. | correct | method of the screen, consistent with its key; S |
| `screens[4].feedback.correct` | 2.30, −2.10 and 3.00 lie outside ±1.96. | correct | read against the option or slip value it answers; S |
| `screens[4].feedback.generic` | Not quite right. Pick exactly the values with $\|z\| > 1.96$. | correct | read against the option or slip value it answers; S |
| `screens[4].explain.text` | Your picks are the values with $\|z\| > 1.96$: 2.30, −2.10 and 3.00. The value 1.90 falls just inside. Two-si… | correct | S; figures recomputed (l2.*, mc.size.z) |
| `screens[5].prose` | A strategy averaged $\bar x = 0.15\%$ a day over $n = 400$ days, with known $\sigma = 1.2\%$ and $H_0: \mu = … | correct | S; figures recomputed (l2.*, mc.size.z) |
| `screens[5].canvas.state.caption` | The null curve for a 400-day average | correct | figures recomputed (l2.*, mc.size.z); labels read against the canvas state |
| `screens[5].question` | What is the correct $z$? | correct | S; figures recomputed (l2.*, mc.size.z) |
| `screens[5].widget.answer` | key 2.5 tol {"abs": 0.01} | correct | recomputed from the item (l2.*, mc.size.z); S |
| `screens[5].widget.accept` | 2.5 (± 0.01): $0.15/(1.2/\sqrt{400}) = 0.15/0.06$ | correct | S; figures recomputed (l2.*, mc.size.z) |
| `screens[5].widget.wrong[0]` | slip sigma: {"value": 0.125, "tol": {"abs": 0.002}} | correct | recomputed from the mistake its feedback line names (l2.*, mc.size.z) |
| `screens[5].widget.wrong[1]` | slip over-n: {"value": 50, "tol": {"abs": 0.1}} | correct | recomputed from the mistake its feedback line names (l2.*, mc.size.z) |
| `screens[5].widget.wrong[2]` | slip centre: {"value": 0, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (l2.*, mc.size.z) |
| `screens[5].hints[0].text` | Is $\sigma = 1.2\%$ the noise of one day or of the 400-day average? | correct | method of the screen, consistent with its key; S |
| `screens[5].hints[1].text` | Read the width of the null curve: far narrower than 1.2%. | correct | method of the screen, consistent with its key; S |
| `screens[5].hints[2].text` | The standard error is $1.2\%/\sqrt{400} = 0.06\%$. Divide 0.15 by it. | correct | method of the screen, consistent with its key; S |
| `screens[5].feedback.correct` | $z = 0.15/0.06 = 2.5$, well past 1.96. | correct | read against the option or slip value it answers; S |
| `screens[5].feedback.generic` | Not quite right. Divide by the standard error of the average, $\sigma/\sqrt n$. | correct | read against the option or slip value it answers; S |
| `screens[5].feedback.byKey.sigma` | You divided by $\sigma$, the noise of a single day, as your colleague did. A 400-day average is 20 times less… | correct | read against the option or slip value it answers; S |
| `screens[5].feedback.byKey.over-n` | You divided by $\sigma/n$. Averaging shrinks the noise by $\sqrt{400} = 20$, not by 400. | correct | read against the option or slip value it answers; S |
| `screens[5].feedback.byKey.centre` | You centred the curve on $\bar x$, so $\bar x$ sat 0 errors from itself. Centre on the null mean, $\mu_0 = 0$. | correct | read against the option or slip value it answers; S |
| `screens[5].explain.text` | The 400-day average has standard error $1.2\%/20 = 0.06\%$. So $z = 0.15/0.06 = 2.5$, well past 1.96. Dividin… | correct | S; figures recomputed (l2.*, mc.size.z) |
| `screens[6].prose` | Daily returns $X_1, \ldots, X_n$ are independent, each with mean $\mu$ and known sd $\sigma$. We test $H_0: \… | correct | S; figures recomputed (l2.*, mc.size.z) |
| `screens[6].question` | Put the lines of the argument in order. | correct | S; figures recomputed (l2.*, mc.size.z) |
| `screens[6].widget.answer` | key ["s1", "s2", "s3", "s4", "s5"] | correct | recomputed from the item (l2.*, mc.size.z); S |
| `screens[6].widget.lines[0].text` | Under $H_0$, $E[\bar X] = \mu_0$, by linearity of expectation | correct | S; figures recomputed (l2.*, mc.size.z) |
| `screens[6].widget.lines[1].text` | $\operatorname{Var}(\bar X) = \sigma^2/n$: independent variances add, and $\bar X$ divides the sum by $n$ | correct | S; figures recomputed (l2.*, mc.size.z) |
| `screens[6].widget.lines[2].text` | By the central limit theorem, $\bar X$ is close to $N(\mu_0, \sigma^2/n)$ | correct | S; figures recomputed (l2.*, mc.size.z) |
| `screens[6].widget.lines[3].text` | Standardise: $Z = \dfrac{\bar X - \mu_0}{\sigma/\sqrt n}$ is close to $N(0, 1)$ | correct | S; figures recomputed (l2.*, mc.size.z) |
| `screens[6].widget.lines[4].text` | $P(\|Z\| > 1.96) = 0.05$, so $\|z\| > 1.96$ is surprising at 5% | correct | S; figures recomputed (l2.*, mc.size.z) |
| `screens[6].hints[0].text` | Start with the centre and the spread of $\bar X$. | correct | method of the screen, consistent with its key; S |
| `screens[6].hints[1].text` | The central limit theorem needs the mean and the variance first. | correct | method of the screen, consistent with its key; S |
| `screens[6].hints[2].text` | Mean, variance, central limit theorem, standardise, then the 1.96 cut-off. | correct | method of the screen, consistent with its key; S |
| `screens[6].feedback.correct` | Centre, spread, shape, standardise, cut-off. | correct | read against the option or slip value it answers; S |
| `screens[6].feedback.generic` | Not quite right. Build the null distribution of $\bar X$ before you standardise it. | correct | read against the option or slip value it answers; S |
| `screens[6].feedback.byKey.s4` | Standardising gives $N(0, 1)$ only once the central limit theorem has made $\bar X$ normal. | correct | read against the option or slip value it answers; S |
| `screens[6].feedback.byKey.s5` | The cut-off comes last, once $Z$ is standard normal. | correct | read against the option or slip value it answers; S |
| `screens[6].explain.text` | Subtracting $\mu_0$ and dividing by $\sigma/\sqrt n$ turns every such $\bar X$ into the same $N(0, 1)$. So on… | correct | S; figures recomputed (l2.*, mc.size.z) |
| `screens[7].prose` | A strategy’s backtest shows a mean daily return of 0.08% over 250 days. Its daily sd is known from a long his… | correct | S; figures recomputed (l2.*, mc.size.z) |
| `screens[7].question` | What is $z$? Give 3 decimal places. | correct | S; figures recomputed (l2.*, mc.size.z) |
| `screens[7].widget.answer` | key 1.054 tol {"abs": 0.002} | correct | recomputed from the item (l2.*, mc.size.z); S |
| `screens[7].widget.accept` | 1.054 (± 0.002): $0.08/(1.2/\sqrt{250}) = 0.08/0.0759$ | correct | S; figures recomputed (l2.*, mc.size.z) |
| `screens[7].widget.wrong[0]` | slip sigma: {"value": 0.0667, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (l2.*, mc.size.z) |
| `screens[7].widget.wrong[1]` | slip over-n: {"value": 16.67, "tol": {"abs": 0.05}} | correct | recomputed from the mistake its feedback line names (l2.*, mc.size.z) |
| `screens[7].widget.wrong[2]` | slip times-root: {"value": 0.0042, "tol": {"abs": 0.0005}} | correct | recomputed from the mistake its feedback line names (l2.*, mc.size.z) |
| `screens[7].hints[0].text` | Standard error first: $1.2\%/\sqrt{250}$. | correct | method of the screen, consistent with its key; S |
| `screens[7].hints[1].text` | The shaded tail starts at the observed 0.08%. | correct | method of the screen, consistent with its key; S |
| `screens[7].hints[2].text` | $1.2/15.81 \approx 0.0759$, so $z = 0.08/0.0759$. | correct | method of the screen, consistent with its key; S |
| `screens[7].feedback.correct` | $z \approx 1.054$: inside ±1.96. | correct | read against the option or slip value it answers; S |
| `screens[7].feedback.generic` | Not quite right. Divide 0.08 by $1.2/\sqrt{250}$. | correct | read against the option or slip value it answers; S |
| `screens[7].feedback.byKey.sigma` | You divided by $\sigma = 1.2\%$, the noise of one day. Use the standard error of the 250-day average. | correct | read against the option or slip value it answers; S |
| `screens[7].feedback.byKey.over-n` | You divided by $\sigma/n$. The standard error is $\sigma/\sqrt n$. | correct | read against the option or slip value it answers; S |
| `screens[7].feedback.byKey.times-root` | You divided by $\sigma\sqrt n$. The standard error divides by $\sqrt n$. | correct | read against the option or slip value it answers; S |
| `screens[7].explain.text` | The standard error is $1.2\%/\sqrt{250} \approx 0.0759\%$. So $z = 0.08/0.0759 \approx 1.054$, well inside ±1… | correct | S; figures recomputed (l2.*, mc.size.z) |
| `screens[8].prose` | An order router filled 60% of orders. After a change, 1,000 orders fill at 63%. Under $H_0: f = 0.60$, each o… | correct | S; figures recomputed (l2.*, mc.size.z) |
| `screens[8].question` | What is $z$? Give 3 decimal places. | correct | S; figures recomputed (l2.*, mc.size.z) |
| `screens[8].widget.answer` | key 1.936 tol {"abs": 0.002} | correct | recomputed from the item (l2.*, mc.size.z); S |
| `screens[8].widget.accept` | 1.936 (± 0.002): $0.03/\sqrt{0.6 \times 0.4/1000} = 0.03/0.01549$ | correct | S; figures recomputed (l2.*, mc.size.z) |
| `screens[8].widget.wrong[0]` | slip phat: {"value": 1.965, "tol": {"abs": 0.002}} | correct | recomputed from the mistake its feedback line names (l2.*, mc.size.z) |
| `screens[8].widget.wrong[1]` | slip no-n: {"value": 0.0612, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (l2.*, mc.size.z) |
| `screens[8].hints[0].text` | The standard error of a fill rate is $\sqrt{0.6 \times 0.4/n}$. | correct | method of the screen, consistent with its key; S |
| `screens[8].hints[1].text` | The curve is centred on the null rate 0.60. | correct | method of the screen, consistent with its key; S |
| `screens[8].hints[2].text` | $\sqrt{0.24/1000} \approx 0.01549$, so $z = 0.03/0.01549$. | correct | method of the screen, consistent with its key; S |
| `screens[8].feedback.correct` | $z \approx 1.936$, just inside 1.96. | correct | read against the option or slip value it answers; S |
| `screens[8].feedback.generic` | Not quite right. Divide $0.63 - 0.60$ by $\sqrt{0.6 \times 0.4/1000}$. | correct | read against the option or slip value it answers; S |
| `screens[8].feedback.byKey.phat` | You used 0.63 in the standard error. Under $H_0$ the fill chance is 0.60, so the sd uses 0.60. | correct | read against the option or slip value it answers; S |
| `screens[8].feedback.byKey.no-n` | You divided by the sd of one order, $\sqrt{0.24}$. Divide by the standard error of 1,000 orders. | correct | read against the option or slip value it answers; S |
| `screens[8].explain.text` | Under $H_0$ the standard error is $\sqrt{0.6 \times 0.4/1000} \approx 0.0155$. So $z = 0.03/0.0155 \approx 1.… | correct | S; figures recomputed (l2.*, mc.size.z) |
| `summary.ideas[0]` | Under $H_0$, the sample mean $\bar X$ is close to $N(\mu_0, \sigma^2/n)$: centred on the null mean, with stan… | correct | S; figures recomputed (l2.*, mc.size.z) |
| `summary.ideas[1]` | The $z$ statistic counts standard errors from the null mean: $z = (\bar x - \mu_0)/(\sigma/\sqrt n)$. | correct | S; figures recomputed (l2.*, mc.size.z) |
| `summary.ideas[2]` | Under $H_0$, $z$ is close to $N(0, 1)$, so luck gives $\|z\| > 1.96$ only 5% of the time. | correct | S; figures recomputed (l2.*, mc.size.z) |
| `summary.formula.name` | The z statistic | correct | S; figures recomputed (l2.*, mc.size.z) |
| `summary.formula.tex` | z = \dfrac{\bar x - \mu_0}{\sigma / \sqrt{n}} | correct | S; figures recomputed (l2.*, mc.size.z) |
| `summary.formula.note` | For known $\sigma$. With one observation, $n = 1$ and $z = (x - \mu_0)/\sigma$. | correct | S; figures recomputed (l2.*, mc.size.z) |
| `summary.trap` | Divide by the standard error $\sigma/\sqrt n$, not by $\sigma$, and centre on the null mean $\mu_0$, not on $… | correct | S; figures recomputed (l2.*, mc.size.z) |
| `quiz[0].prose` | A market maker captures £0.50 a trade on average, with known sd £0.40. This week 64 trades averaged £0.41. Te… | correct | S; figures recomputed (l2.*, mc.size.z) |
| `quiz[0].question` | What is $z$? | correct | S; figures recomputed (l2.*, mc.size.z) |
| `quiz[0].widget.answer` | key -1.8 tol {"abs": 0.01} | correct | recomputed from the item (l2.*, mc.size.z); S |
| `quiz[0].widget.accept` | −1.8 (± 0.01): $(0.41 - 0.50)/(0.40/8)$ | correct | S; figures recomputed (l2.*, mc.size.z) |
| `quiz[0].widget.wrong[0]` | slip flipped: {"value": 1.8, "tol": {"abs": 0.01}} | correct | recomputed from the mistake its feedback line names (l2.*, mc.size.z) |
| `quiz[0].widget.wrong[1]` | slip sigma: {"value": -0.225, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (l2.*, mc.size.z) |
| `quiz[0].feedback.correct` | $z = -0.09/0.05 = -1.8$. | correct | read against the option or slip value it answers; S |
| `quiz[0].feedback.generic` | Not quite right. Subtract the null mean, then divide by $0.40/\sqrt{64}$. | correct | read against the option or slip value it answers; S |
| `quiz[0].feedback.byKey.flipped` | You subtracted the other way, $\mu_0 - \bar x$. With $\bar x - \mu_0$, a fall gives a negative $z$. | correct | read against the option or slip value it answers; S |
| `quiz[0].feedback.byKey.sigma` | You divided by the sd of one trade. Divide by the standard error, $0.40/8 = 0.05$. | correct | read against the option or slip value it answers; S |
| `quiz[0].explain.text` | The standard error is £0.40 over $\sqrt{64} = 8$, or £0.05. So $z = (0.41 - 0.50)/0.05 = -1.8$. That is insid… | correct | S; figures recomputed (l2.*, mc.size.z) |
| `quiz[1].prose` | On ordinary days a stock’s return has mean 0 and known sd 2%. Today it fell 5%. Treat today as a sample of on… | correct | S; figures recomputed (l2.*, mc.size.z) |
| `quiz[1].question` | What is $z$ for today? | correct | S; figures recomputed (l2.*, mc.size.z) |
| `quiz[1].widget.answer` | key -2.5 tol {"abs": 0.01} | correct | recomputed from the item (l2.*, mc.size.z); S |
| `quiz[1].widget.accept` | −2.5: with $n = 1$ the standard error is $\sigma$ itself, so $z = -5/2$ | correct | S; figures recomputed (l2.*, mc.size.z) |
| `quiz[1].widget.wrong[0]` | slip sign: {"value": 2.5, "tol": {"abs": 0.01}} | correct | recomputed from the mistake its feedback line names (l2.*, mc.size.z) |
| `quiz[1].widget.wrong[1]` | slip percent: {"value": -0.025, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (l2.*, mc.size.z) |
| `quiz[1].feedback.correct` | With one observation, $z = (x - \mu_0)/\sigma = -2.5$. | correct | read against the option or slip value it answers; S |
| `quiz[1].feedback.generic` | Not quite right. With $n = 1$, $\sigma/\sqrt 1 = \sigma$. | correct | read against the option or slip value it answers; S |
| `quiz[1].feedback.byKey.sign` | The stock fell, so $x - \mu_0$ is negative. | correct | read against the option or slip value it answers; S |
| `quiz[1].feedback.byKey.percent` | You mixed units. Keep both the return and $\sigma$ in per cent: $-5/2$. | correct | read against the option or slip value it answers; S |
| `quiz[1].explain.text` | With $n = 1$ the standard error is $\sigma/\sqrt 1 = \sigma$. So $z = (-5 - 0)/2 = -2.5$, a move of 2.5 sds. … | correct | S; figures recomputed (l2.*, mc.size.z) |
| `quiz[2].prose` | A test gives some $z$. You keep $\bar x$, $\mu_0$ and $\sigma$ the same, but collect four times as many days. | correct | S; figures recomputed (l2.*, mc.size.z) |
| `quiz[2].question` | What happens to $z$? | correct | S; figures recomputed (l2.*, mc.size.z) |
| `quiz[2].widget.options[0].text` | KEY It doubles | correct | recomputed from the item (l2.*, mc.size.z); S |
| `quiz[2].widget.options[1].text` | option It is four times as large | correct | recomputed from the mistake its feedback line names (l2.*, mc.size.z) |
| `quiz[2].widget.options[1].why` | You let $z$ grow with $n$. It grows with $\sqrt n$, and $\sqrt 4 = 2$. | correct | read against the option or slip value it answers; S |
| `quiz[2].widget.options[2].text` | option It halves | correct | recomputed from the mistake its feedback line names (l2.*, mc.size.z) |
| `quiz[2].widget.options[2].why` | The standard error halves, so $z$, which divides by it, doubles. | correct | read against the option or slip value it answers; S |
| `quiz[2].widget.options[3].text` | option It stays the same | correct | recomputed from the mistake its feedback line names (l2.*, mc.size.z) |
| `quiz[2].widget.options[3].why` | The same average from more days is harder to reach by luck, so $z$ must grow. | correct | read against the option or slip value it answers; S |
| `quiz[2].feedback.correct` | The standard error halves, so $z$ doubles. | correct | read against the option or slip value it answers; S |
| `quiz[2].feedback.generic` | Not quite right. Ask what four times the days does to $\sigma/\sqrt n$. | correct | read against the option or slip value it answers; S |
| `quiz[2].explain.text` | Quadrupling $n$ halves the standard error $\sigma/\sqrt n$. Since $z$ divides by it, $z$ doubles. Evidence gr… | correct | S; figures recomputed (l2.*, mc.size.z) |
| `quiz[3].prose` | A two-sided test of a mean gives $z = -2.4$. | correct | S; figures recomputed (l2.*, mc.size.z) |
| `quiz[3].question` | Is the result surprising at 5%? | correct | S; figures recomputed (l2.*, mc.size.z) |
| `quiz[3].widget.options[0].text` | KEY Yes: $\|z\| = 2.4$ is beyond 1.96 | correct | recomputed from the item (l2.*, mc.size.z); S |
| `quiz[3].widget.options[1].text` | option No: a negative $z$ is never surprising | correct | recomputed from the mistake its feedback line names (l2.*, mc.size.z) |
| `quiz[3].widget.options[1].why` | You looked at the sign. A two-sided test counts large values in either direction. | correct | read against the option or slip value it answers; S |
| `quiz[3].widget.options[2].text` | option Only if the test were one-sided | correct | recomputed from the mistake its feedback line names (l2.*, mc.size.z) |
| `quiz[3].widget.options[2].why` | You have it the wrong way round. Two-sided tests count the low tail too. | correct | read against the option or slip value it answers; S |
| `quiz[3].widget.options[3].text` | option It cannot be told without $\sigma$ | correct | recomputed from the mistake its feedback line names (l2.*, mc.size.z) |
| `quiz[3].widget.options[3].why` | $\sigma$ is already inside $z$. The cut-off 1.96 works for any $\sigma$. | correct | read against the option or slip value it answers; S |
| `quiz[3].feedback.correct` | Size, not sign: 2.4 is past 1.96. | correct | read against the option or slip value it answers; S |
| `quiz[3].feedback.generic` | Not quite right. Compare $\|z\|$ with 1.96. | correct | read against the option or slip value it answers; S |
| `quiz[3].explain.text` | A two-sided test asks whether $\|z\| > 1.96$. Here $\|z\| = 2.4$, so luck alone would rarely give it. The min… | correct | S; figures recomputed (l2.*, mc.size.z) |

## l3-p-value (233 rows)

S = Casella and Berger 8.3.4 (p-values); Wasserstein and Lazar (2016), ASA statement.

| JSON path | claim | verdict | basis |
|---|---|---|---|
| `objectives[0]` | Compute a p-value and say exactly what it is a probability of. | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[0].prose` | Last lesson’s strategy had $z = 1.054$. If it has no skill, $z$ comes from this $N(0, 1)$ curve. The shaded t… | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[0].canvas.params.functions` | curves exp(-x^2/2)/sqrt(2*pi) | correct | figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides); labels read against the canvas state |
| `screens[0].canvas.state.vlines` | labels $z = 1.054$ | correct | figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides); labels read against the canvas state |
| `screens[0].question` | Roughly what share of the area under the curve is shaded? | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[0].widget.options[0].text` | option About 1% | correct | recomputed from the mistake its feedback line names (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[0].widget.options[0].why` | You judged by the thin far end of the tail. Near $z = 1$ the curve is still tall. | correct | read against the option or slip value it answers; S |
| `screens[0].widget.options[1].text` | KEY About 15% | correct | recomputed from the item (l3.*, mc.p.uniform03, mc.switch.sides); S |
| `screens[0].widget.options[2].text` | option About 50% | correct | recomputed from the mistake its feedback line names (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[0].widget.options[2].why` | Half the area lies above 0, not above 1.054. | correct | read against the option or slip value it answers; S |
| `screens[0].widget.options[3].text` | option About 85% | correct | recomputed from the mistake its feedback line names (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[0].widget.options[3].why` | That is the unshaded part, below 1.054. | correct | read against the option or slip value it answers; S |
| `screens[0].hints[0].text` | The whole area under the curve is 1. Is the shaded part closer to a tenth or to a half? | correct | method of the screen, consistent with its key; S |
| `screens[0].hints[1].text` | Compare the tail with the half of the curve above 0. | correct | method of the screen, consistent with its key; S |
| `screens[0].hints[2].text` | About one sd above the mean, a normal curve leaves roughly 16% in the upper tail. | correct | method of the screen, consistent with its key; S |
| `screens[0].feedback.correct` | About 15%: the area is 0.146. | correct | read against the option or slip value it answers; S |
| `screens[0].feedback.generic` | Not quite right. The whole area is 1; judge how much of it lies beyond 1.054. | correct | read against the option or slip value it answers; S |
| `screens[0].explain.text` | The shaded area is 0.146, about 15%. Luck alone gives a $z$ this large about one time in seven. That area is … | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[0].explain.canvas.area` | labels {value} | correct | figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides); labels read against the canvas state |
| `screens[1].prose` | Slide the cut-off $z$. The label is the area of the tail beyond it. That is the chance, under $H_0$, of a $z$… | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[1].canvas.params.functions` | curves exp(-x^2/2)/sqrt(2*pi) | correct | figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides); labels read against the canvas state |
| `screens[1].canvas.state.area` | labels {value} | correct | figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides); labels read against the canvas state |
| `screens[1].canvas.state.vlines` | labels cut-off | correct | figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides); labels read against the canvas state |
| `screens[1].canvas.derive.caption` | Cut-off $z = {{fixed(z, 2)}}$ | correct | figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides); labels read against the canvas state |
| `screens[1].question` | Find the cut-off whose upper tail is as close to 0.05 as you can get. What is it? | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[1].widget.answer` | key 1.645 tol {"abs": 0.006} | correct | recomputed from the item (l3.*, mc.p.uniform03, mc.switch.sides); S |
| `screens[1].widget.accept` | 1.64 or 1.65: the exact value is 1.645, where the upper tail is 0.0500. | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[1].widget.wrong[0]` | slip two-sided: {"value": 1.96, "tol": {"abs": 0.01}} | correct | recomputed from the mistake its feedback line names (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[1].widget.wrong[1]` | slip tail: {"value": 0.05, "tol": {"abs": 0.002}} | correct | recomputed from the mistake its feedback line names (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[1].hints[0].text` | Slide right until the label reads close to 0.0500. | correct | method of the screen, consistent with its key; S |
| `screens[1].hints[1].text` | Watch the tail label shrink as the cut-off moves right. | correct | method of the screen, consistent with its key; S |
| `screens[1].hints[2].text` | At 1.64 the tail is 0.0505; at 1.65 it is 0.0495. | correct | method of the screen, consistent with its key; S |
| `screens[1].feedback.correct` | At about 1.645 the upper tail is 0.05. | correct | read against the option or slip value it answers; S |
| `screens[1].feedback.generic` | Not quite right. Stop where the tail label is closest to 0.0500, and give the cut-off. | correct | read against the option or slip value it answers; S |
| `screens[1].feedback.byKey.two-sided` | At 1.96 the upper tail is 0.025, not 0.05. That cut-off splits 5% between two tails. | correct | read against the option or slip value it answers; S |
| `screens[1].feedback.byKey.tail` | That is the tail area. The question asks for the cut-off $z$ itself. | correct | read against the option or slip value it answers; S |
| `screens[1].explain.text` | The upper tail is 0.05 at $z = 1.645$: the one-sided cut-off at 5%. The familiar 1.96 puts 0.025 in each of t… | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[2].prose` | The tail area is the **p-value**. It is the chance, if $H_0$ is true, of a statistic at least as extreme as t… | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[2].canvas.params.functions` | curves exp(-x^2/2)/sqrt(2*pi) | correct | figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides); labels read against the canvas state |
| `screens[2].canvas.state.vlines` | labels $z = 1.054$ | correct | figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides); labels read against the canvas state |
| `screens[2].canvas.state.caption` | $\Phi(1.054) = 0.854$: the area below the cut-off | correct | figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides); labels read against the canvas state |
| `screens[2].question` | What is the one-sided p-value for the strategy, with $z = 1.054$? | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[2].widget.answer` | key 0.146 tol {"abs": 0.0015} | correct | recomputed from the item (l3.*, mc.p.uniform03, mc.switch.sides); S |
| `screens[2].widget.accept` | 0.146 (± 0.0015): $1 - 0.854$ | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[2].widget.wrong[0]` | slip phi: {"value": 0.854, "tol": {"abs": 0.002}} | correct | recomputed from the mistake its feedback line names (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[2].widget.wrong[1]` | slip doubled: {"value": 0.292, "tol": {"abs": 0.002}} | correct | recomputed from the mistake its feedback line names (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[2].hints[0].text` | $\Phi(z)$ is the area below $z$. Which part do you want? | correct | method of the screen, consistent with its key; S |
| `screens[2].hints[1].text` | The p-value is the shaded tail. | correct | method of the screen, consistent with its key; S |
| `screens[2].hints[2].text` | $p = 1 - \Phi(1.054) = 1 - 0.854$. | correct | method of the screen, consistent with its key; S |
| `screens[2].feedback.correct` | $p = 1 - 0.854 = 0.146$. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.generic` | Not quite right. Take the area above $z$: $1 - \Phi(z)$. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.byKey.phi` | That is $\Phi(1.054)$, the area below $z$. The p-value is the tail above it. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.byKey.doubled` | You doubled the tail, which is the two-sided p-value. This $H_1$ is one-sided. | correct | read against the option or slip value it answers; S |
| `screens[2].explain.text` | The tail above 1.054 has area $1 - 0.854 = 0.146$. So if the strategy had no skill, luck would give a $z$ thi… | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[2].explain.canvas.area` | labels {value} | correct | figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides); labels read against the canvas state |
| `screens[3].prose` | Suppose the test had been two-sided, $H_1: \mu \ne 0$. Then $z = -1.054$ would be just as extreme as $1.054$,… | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[3].canvas.params.functions` | curves exp(-x^2/2)/sqrt(2*pi) | correct | figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides); labels read against the canvas state |
| `screens[3].canvas.state.vlines` | labels $z = 1.054$ | correct | figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides); labels read against the canvas state |
| `screens[3].question` | What is the two-sided p-value for the strategy? | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[3].widget.answer` | key 0.292 tol {"abs": 0.002} | correct | recomputed from the item (l3.*, mc.p.uniform03, mc.switch.sides); S |
| `screens[3].widget.accept` | 0.292 (± 0.002): $2 \times 0.146$ | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[3].widget.wrong[0]` | slip one-tail: {"value": 0.146, "tol": {"abs": 0.002}} | correct | recomputed from the mistake its feedback line names (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[3].widget.wrong[1]` | slip halved: {"value": 0.073, "tol": {"abs": 0.002}} | correct | recomputed from the mistake its feedback line names (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[3].widget.wrong[2]` | slip middle: {"value": 0.708, "tol": {"abs": 0.002}} | correct | recomputed from the mistake its feedback line names (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[3].hints[0].text` | Each tail has the same area. You found one of them on the last screen. | correct | method of the screen, consistent with its key; S |
| `screens[3].hints[1].text` | Both shaded tails count now. | correct | method of the screen, consistent with its key; S |
| `screens[3].hints[2].text` | $p = 2 \times 0.146$. | correct | method of the screen, consistent with its key; S |
| `screens[3].feedback.correct` | $p = 2 \times 0.146 = 0.292$. | correct | read against the option or slip value it answers; S |
| `screens[3].feedback.generic` | Not quite right. Add the areas of both tails. | correct | read against the option or slip value it answers; S |
| `screens[3].feedback.byKey.one-tail` | That is one tail. A two-sided test counts $z \le -1.054$ as well. | correct | read against the option or slip value it answers; S |
| `screens[3].feedback.byKey.halved` | You halved the tail. Two-sided adds the other tail, so $p$ grows. | correct | read against the option or slip value it answers; S |
| `screens[3].feedback.byKey.middle` | That is the unshaded middle. The p-value is the two tails. | correct | read against the option or slip value it answers; S |
| `screens[3].explain.text` | Both tails have area 0.146, so the two-sided p-value is 0.292. The same data give twice the p-value under the… | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[3].explain.canvas.area` | labels {value}; {value} | correct | figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides); labels read against the canvas state |
| `screens[4].prose` | The fill-rate change gave $z = 1.936$. Before looking, the desk fixed a two-sided test at **level** $\alpha =… | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[4].canvas.params.functions` | curves exp(-x^2/2)/sqrt(2*pi) | correct | figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides); labels read against the canvas state |
| `screens[4].canvas.state.area` | labels {value}; {value} | correct | figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides); labels read against the canvas state |
| `screens[4].canvas.state.vlines` | labels $z = 1.936$ | correct | figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides); labels read against the canvas state |
| `screens[4].question` | What is the decision? | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[4].widget.options[0].text` | KEY Fail to reject $H_0$, since $0.0529 > 0.05$ | correct | recomputed from the item (l3.*, mc.p.uniform03, mc.switch.sides); S |
| `screens[4].widget.options[1].text` | option Reject $H_0$, since $z$ is almost 1.96 | correct | recomputed from the mistake its feedback line names (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[4].widget.options[1].why` | Almost is not past. The rule was fixed before the data: reject only if $p \le 0.05$. | correct | read against the option or slip value it answers; S |
| `screens[4].widget.options[2].text` | option Accept $H_0$: the change did nothing | correct | recomputed from the mistake its feedback line names (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[4].widget.options[2].why` | Failing to reject is not accepting. The data are close to surprising; they just fall short. | correct | read against the option or slip value it answers; S |
| `screens[4].widget.options[3].text` | option Reject $H_0$, since the one-sided p-value is 0.026 | correct | recomputed from the mistake its feedback line names (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[4].widget.options[3].why` | You switched to one-sided after seeing the data. That halves $p$ unfairly; the test was declared two-sided. | correct | read against the option or slip value it answers; S |
| `screens[4].hints[0].text` | Compare $p$ with $\alpha$. | correct | method of the screen, consistent with its key; S |
| `screens[4].hints[1].text` | Each tail holds 0.0264; together they hold 0.0529. | correct | method of the screen, consistent with its key; S |
| `screens[4].hints[2].text` | $0.0529$ is just above $0.05$, so the rule says do not reject. | correct | method of the screen, consistent with its key; S |
| `screens[4].feedback.correct` | $p = 0.0529$ is just above 0.05: fail to reject. | correct | read against the option or slip value it answers; S |
| `screens[4].feedback.generic` | Not quite right. Apply the rule fixed in advance: reject only if $p \le 0.05$. | correct | read against the option or slip value it answers; S |
| `screens[4].explain.text` | The two tails hold $0.0264 + 0.0264 = 0.0529$, just above 0.05, so we fail to reject. That does not show the … | wrong | finding 3: printed arithmetic false at its printed precision (script F3.l3.s4) |
| `screens[5].prose` | Slide the observed $z$ and watch the two-sided p-value in the caption. | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[5].canvas.params.functions` | curves exp(-x^2/2)/sqrt(2*pi) | correct | figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides); labels read against the canvas state |
| `screens[5].canvas.state.area` | labels {value}; {value} | correct | figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides); labels read against the canvas state |
| `screens[5].canvas.derive.caption` | Two-sided $p = {{fixed(2 * integral(abs(z), 8, 'exp(-x^2/2)/sqrt(2*pi)'), 3)}}$ | correct | figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides); labels read against the canvas state |
| `screens[5].question` | Slide $z$ to make the two-sided p-value as large as it can be. | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[5].widget.answer` | key 0 tol 0.005 | correct | recomputed from the item (l3.*, mc.p.uniform03, mc.switch.sides); S |
| `screens[5].widget.wrong[0]` | slip far: {"from": 1.9, "to": 3} | correct | recomputed from the mistake its feedback line names (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[5].widget.wrong[1]` | slip far-low: {"from": -3, "to": -1.9} | correct | recomputed from the mistake its feedback line names (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[5].hints[0].text` | The p-value grows as the tails grow. Where are they largest? | correct | method of the screen, consistent with its key; S |
| `screens[5].hints[1].text` | The tails start at $-\|z\|$ and $\|z\|$. | correct | method of the screen, consistent with its key; S |
| `screens[5].hints[2].text` | Put $z$ at the centre, 0. | correct | method of the screen, consistent with its key; S |
| `screens[5].feedback.correct` | At $z = 0$ the two tails cover the whole curve: $p = 1$. | correct | read against the option or slip value it answers; S |
| `screens[5].feedback.generic` | Not quite right. Move $z$ until the two tails meet. | correct | read against the option or slip value it answers; S |
| `screens[5].feedback.byKey.far` | You moved away from the centre, so the tails, and $p$, shrank. | correct | read against the option or slip value it answers; S |
| `screens[5].feedback.byKey.far-low` | You moved away from the centre, so the tails, and $p$, shrank. | correct | read against the option or slip value it answers; S |
| `screens[5].explain.text` | At $z = 0$ each tail is half the curve, so $p = 2(1 - \Phi(0)) = 1$. Data exactly at the null mean are as uns… | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[6].prose` | For the fill-rate change, $p = 0.0529$. A colleague writes: “So there is a 5.3% chance the change did nothing… | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[6].canvas.params.functions` | curves exp(-x^2/2)/sqrt(2*pi) | correct | figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides); labels read against the canvas state |
| `screens[6].canvas.state.area` | labels {value}; {value} | correct | figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides); labels read against the canvas state |
| `screens[6].canvas.state.vlines` | labels $z = 1.936$ | correct | figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides); labels read against the canvas state |
| `screens[6].canvas.state.caption` | This curve is drawn assuming $H_0$ is true | correct | figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides); labels read against the canvas state |
| `screens[6].question` | Is that what $p = 0.0529$ means? | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[6].widget.options[0].text` | KEY No: it is the chance of data at least this extreme if the change did nothing | correct | recomputed from the item (l3.*, mc.p.uniform03, mc.switch.sides); S |
| `screens[6].widget.options[1].text` | option Yes: a p-value is the chance that $H_0$ is true | correct | recomputed from the mistake its feedback line names (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[6].widget.options[1].why` | You swapped the condition. $p$ is $P(\text{data this extreme} \mid H_0)$, not $P(H_0 \mid \text{data})$: the … | correct | read against the option or slip value it answers; S |
| `screens[6].widget.options[2].text` | option No: it means a 94.7% chance the change worked | correct | recomputed from the mistake its feedback line names (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[6].widget.options[2].why` | You read $1 - p$ as the chance of $H_1$. The curve assumes $H_0$, so it gives no chance for $H_1$ at all. | correct | read against the option or slip value it answers; S |
| `screens[6].widget.options[3].text` | option No: it is the chance the next 1,000 orders show the same rise | correct | recomputed from the mistake its feedback line names (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[6].widget.options[3].why` | A p-value describes data under $H_0$. It says nothing about what a repeat would show. | correct | read against the option or slip value it answers; S |
| `screens[6].hints[0].text` | Which hypothesis was assumed to draw the curve? | correct | method of the screen, consistent with its key; S |
| `screens[6].hints[1].text` | The shaded tails are areas under the null curve. | correct | method of the screen, consistent with its key; S |
| `screens[6].hints[2].text` | The p-value is $P(\|Z\| \ge 1.936 \mid H_0)$. Read the condition after the bar. | correct | method of the screen, consistent with its key; S |
| `screens[6].feedback.correct` | It is a chance about the data, computed as if $H_0$ were true. | correct | read against the option or slip value it answers; S |
| `screens[6].feedback.generic` | Not quite right. Ask what was assumed in order to compute 0.0529. | correct | read against the option or slip value it answers; S |
| `screens[6].feedback.byKey.swap` | You swapped the condition. $p$ is $P(\text{data this extreme} \mid H_0)$, not $P(H_0 \mid \text{data})$: the … | correct | read against the option or slip value it answers; S |
| `screens[6].feedback.byKey.one-minus` | You read $1 - p$ as the chance of $H_1$. The curve assumes $H_0$, so it gives no chance for $H_1$ at all. | correct | read against the option or slip value it answers; S |
| `screens[6].explain.text` | The p-value assumes $H_0$ and asks how often data this extreme would appear: $P(\|Z\| \ge 1.936 \mid H_0) = 0… | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[7].prose` | You computed tails under the null curve. For an observed $z$: $$p = \begin{cases} 1 - \Phi(z) & H_1: \mu > \m… | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[7].question` | A two-sided test gives $z = -2.2$. Which expression is its p-value? | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[7].widget.options[0].text` | KEY $2\left(1 - \Phi(2.2)\right)$ | correct | recomputed from the item (l3.*, mc.p.uniform03, mc.switch.sides); S |
| `screens[7].widget.options[1].text` | option $1 - \Phi(-2.2)$ | correct | recomputed from the mistake its feedback line names (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[7].widget.options[1].why` | You took the area above −2.2, about 0.986. A two-sided test uses the size $\|z\| = 2.2$. | correct | read against the option or slip value it answers; S |
| `screens[7].widget.options[2].text` | option $\Phi(-2.2)$ | correct | recomputed from the mistake its feedback line names (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[7].widget.options[2].why` | You took one tail, 0.0139. A two-sided test counts both. | correct | read against the option or slip value it answers; S |
| `screens[7].widget.options[3].text` | option $2\Phi(2.2)$ | correct | recomputed from the mistake its feedback line names (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[7].widget.options[3].why` | You doubled the area below 2.2, which is more than 1. No chance can be. | correct | read against the option or slip value it answers; S |
| `screens[7].feedback.correct` | $2(1 - \Phi(2.2)) = 0.0278$. | correct | read against the option or slip value it answers; S |
| `screens[7].feedback.generic` | Not quite right. Two-sided: double the tail beyond $\|z\|$. | correct | read against the option or slip value it answers; S |
| `screens[8].prose` | A research notebook needs a p-value for every $z$ it prints. Complete `p_value`. The helper `phi` is $\Phi(z)… | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[8].question` | Complete `p_value(z, two_sided=True)`. | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[8].widget.solution` | model solution: p_value(z, two_sided=True): | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.starter` | starter leaves the body open and fails the tests | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.tests[0]` | p_value(1.054) -> 0.2918829171338446 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.tests[1]` | p_value(1.054, two_sided=False) -> 0.1459414585669223 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.tests[2]` | p_value(1.936) -> 0.052867700967820896 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.tests[3]` | p_value(-1.936) -> 0.052867700967820896 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.tests[4]` | p_value(0) -> 1.0 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.tests[5]` | p_value(-1.054, two_sided=False) -> 0.8540585414330777 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.tests[6]` | p_value(3.0) -> 0.002699796063260207 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.tests[7]` | p_value(1.645, two_sided=False) -> 0.04998490553912138 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.examples[0]` | p_value(1.054, two_sided=False) -> 0.1459414585669223 (equal) | wrong | finding 2: exact float example; the model solution fails it under Pyodide 0.27.7 (grade-all --code examples-fail; script F2) |
| `screens[8].widget.how` | Check runs 8 hidden tests. Each answer is accepted when `math.isclose(actual, expected, rel_tol=1e-9)`. This … | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[8].hints[0].text` | One-sided: the area above $z$. Two-sided: double the area beyond $\|z\|$. | correct | method of the screen, consistent with its key; S |
| `screens[8].hints[1].text` | The upper tail is `1 - phi(z)`. For two-sided, use `abs(z)`. | correct | method of the screen, consistent with its key; S |
| `screens[8].hints[2].text` | Return `2 * (1 - phi(abs(z)))` when two-sided, else `1 - phi(z)`. | correct | method of the screen, consistent with its key; S |
| `screens[8].feedback.correct` | Both tails beyond $\|z\|$, or the one tail above $z$. | correct | read against the option or slip value it answers; S |
| `screens[8].feedback.generic` | Some tests failed. Check a negative $z$: a two-sided p-value must not change sign. | imprecise | finding 13: without abs() the value for a negative z exceeds 1 (1.947 at z = -1.936); it does not change sign |
| `screens[8].feedback.byKey.test-1` | For $z = 1.054$, two-sided, the answer is 0.2919. Double the upper tail beyond $\|z\|$. | correct | read against the option or slip value it answers; S |
| `screens[8].feedback.byKey.test-4` | For $z = -1.936$ the two-sided answer equals that for 1.936. Use `abs(z)`. | correct | read against the option or slip value it answers; S |
| `screens[8].feedback.byKey.error` | Your code stopped with an error. Replace each `...` with an expression. | correct | read against the option or slip value it answers; S |
| `screens[8].explain.text` | `1 - phi(z)` is the upper tail, and doubling the tail beyond `abs(z)` gives the two-sided value. So $p(1.054)… | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[9].prose` | Back to 14 wins in 20 trades. The exact one-sided p-value is $P(W \ge 14) = 0.0577$. The normal curve with me… | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[9].canvas.state.overlay` | labels $N(10, 5)$ | correct | figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides); labels read against the canvas state |
| `screens[9].question` | Use the normal curve from 13.5 upward, with $\Phi(1.565) = 0.9412$. What p-value does it give? | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[9].widget.answer` | key 0.0588 tol {"abs": 0.0006} | correct | recomputed from the item (l3.*, mc.p.uniform03, mc.switch.sides); S |
| `screens[9].widget.accept` | 0.0588 (± 0.0006): $z = (13.5 - 10)/\sqrt 5 = 1.565$, so $p = 1 - 0.9412$ | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[9].widget.wrong[0]` | slip no-correction: {"value": 0.0368, "tol": {"abs": 0.0006}} | correct | recomputed from the mistake its feedback line names (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[9].widget.wrong[1]` | slip exact: {"value": 0.0577, "tol": {"abs": 0.0003}} | correct | recomputed from the mistake its feedback line names (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[9].widget.wrong[2]` | slip phi: {"value": 0.9412, "tol": {"abs": 0.002}} | correct | recomputed from the mistake its feedback line names (l3.*, mc.p.uniform03, mc.switch.sides) |
| `screens[9].hints[0].text` | Standardise 13.5: subtract the mean 10, then divide by $\sqrt 5 \approx 2.236$. | correct | method of the screen, consistent with its key; S |
| `screens[9].hints[1].text` | The coloured bars start at 14, so the curve’s tail starts half a win earlier. | correct | method of the screen, consistent with its key; S |
| `screens[9].hints[2].text` | $z = 3.5/2.236 = 1.565$, so $p = 1 - 0.9412$. | correct | method of the screen, consistent with its key; S |
| `screens[9].feedback.correct` | $p \approx 0.0588$, against the exact 0.0577. | correct | read against the option or slip value it answers; S |
| `screens[9].feedback.generic` | Not quite right. Start the tail at 13.5, standardise, then take $1 - \Phi$. | correct | read against the option or slip value it answers; S |
| `screens[9].feedback.byKey.no-correction` | You started the tail at 14. That skips the left half of the 14 bar, so $p$ comes out too small. | correct | read against the option or slip value it answers; S |
| `screens[9].feedback.byKey.exact` | That is the exact binomial value. The question asks what the normal curve gives. | correct | read against the option or slip value it answers; S |
| `screens[9].feedback.byKey.phi` | That is $\Phi(1.565)$, the area below. Take the tail above. | correct | read against the option or slip value it answers; S |
| `screens[9].explain.text` | With the half-win correction, $z = (13.5 - 10)/\sqrt 5 = 1.565$ and $p = 1 - 0.9412 = 0.0588$. The exact valu… | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `summary.ideas[0]` | The p-value is the chance, assuming $H_0$, of a statistic at least as extreme as the one observed. | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `summary.ideas[1]` | One-sided: $p = 1 - \Phi(z)$. Two-sided: $p = 2(1 - \Phi(\|z\|))$. At $z = 0$ the two-sided $p$ is 1. | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `summary.ideas[2]` | Fix the level $\alpha$ in advance. Reject $H_0$ if $p \le \alpha$; otherwise fail to reject, which is not acc… | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `summary.formula.name` | Two-sided p-value | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `summary.formula.tex` | p = P(\|Z\| \ge \|z\| \mid H_0) = 2\left(1 - \Phi(\|z\|)\right) | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `summary.formula.note` | A chance about the data, computed as if $H_0$ were true. | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `summary.trap` | A p-value is not the chance that $H_0$ is true, and $1 - p$ is not the chance that $H_1$ is true. | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `quiz[0].prose` | A one-sided test with $H_1: \mu > \mu_0$ gives $z = 2.33$. You are told $\Phi(2.33) = 0.9901$. | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `quiz[0].question` | What is the p-value? | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `quiz[0].widget.answer` | key 0.0099 tol {"abs": 0.0002} | correct | recomputed from the item (l3.*, mc.p.uniform03, mc.switch.sides); S |
| `quiz[0].widget.accept` | 0.0099: $1 - 0.9901$ | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `quiz[0].widget.wrong[0]` | slip phi: {"value": 0.9901, "tol": {"abs": 0.0005}} | correct | recomputed from the mistake its feedback line names (l3.*, mc.p.uniform03, mc.switch.sides) |
| `quiz[0].widget.wrong[1]` | slip doubled: {"value": 0.0198, "tol": {"abs": 0.0003}} | correct | recomputed from the mistake its feedback line names (l3.*, mc.p.uniform03, mc.switch.sides) |
| `quiz[0].feedback.correct` | $1 - 0.9901 = 0.0099$. | correct | read against the option or slip value it answers; S |
| `quiz[0].feedback.generic` | Not quite right. One-sided upper: $1 - \Phi(z)$. | correct | read against the option or slip value it answers; S |
| `quiz[0].feedback.byKey.phi` | That is the area below $z$. The p-value is the tail above it. | correct | read against the option or slip value it answers; S |
| `quiz[0].feedback.byKey.doubled` | You doubled the tail. This test is one-sided. | correct | read against the option or slip value it answers; S |
| `quiz[0].explain.text` | The upper tail beyond 2.33 is $1 - 0.9901 = 0.0099$. Luck alone gives a $z$ this large about one time in 100. | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `quiz[1].prose` | A two-sided test gives $z = -1.5$. You are told $\Phi(1.5) = 0.9332$. | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `quiz[1].question` | What is the p-value? | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `quiz[1].widget.answer` | key 0.1336 tol {"abs": 0.0005} | correct | recomputed from the item (l3.*, mc.p.uniform03, mc.switch.sides); S |
| `quiz[1].widget.accept` | 0.1336: $2(1 - 0.9332)$ | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `quiz[1].widget.wrong[0]` | slip one-tail: {"value": 0.0668, "tol": {"abs": 0.0005}} | correct | recomputed from the mistake its feedback line names (l3.*, mc.p.uniform03, mc.switch.sides) |
| `quiz[1].widget.wrong[1]` | slip middle: {"value": 0.8664, "tol": {"abs": 0.0005}} | correct | recomputed from the mistake its feedback line names (l3.*, mc.p.uniform03, mc.switch.sides) |
| `quiz[1].feedback.correct` | $2 \times 0.0668 = 0.1336$. | correct | read against the option or slip value it answers; S |
| `quiz[1].feedback.generic` | Not quite right. Double the tail beyond $\|z\| = 1.5$. | correct | read against the option or slip value it answers; S |
| `quiz[1].feedback.byKey.one-tail` | That is one tail. A two-sided test counts both. | correct | read against the option or slip value it answers; S |
| `quiz[1].feedback.byKey.middle` | That is the area between −1.5 and 1.5. The p-value is outside it. | correct | read against the option or slip value it answers; S |
| `quiz[1].explain.text` | The tail beyond 1.5 is $1 - 0.9332 = 0.0668$, and the sign of $z$ does not matter. Both tails give $p = 0.133… | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `quiz[2].prose` | A backtest of a signal gives $p = 0.03$ for $H_0$: the signal has no edge. | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `quiz[2].question` | Which statement is exactly right? | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `quiz[2].widget.options[0].text` | KEY If the signal had no edge, results at least this extreme would occur 3% of the time | correct | recomputed from the item (l3.*, mc.p.uniform03, mc.switch.sides); S |
| `quiz[2].widget.options[1].text` | option There is a 3% chance the signal has no edge | correct | recomputed from the mistake its feedback line names (l3.*, mc.p.uniform03, mc.switch.sides) |
| `quiz[2].widget.options[1].why` | You read $p$ as $P(H_0 \mid \text{data})$. It is computed assuming $H_0$, so it cannot be the chance of $H_0$. | correct | read against the option or slip value it answers; S |
| `quiz[2].widget.options[2].text` | option There is a 97% chance the signal has an edge | correct | recomputed from the mistake its feedback line names (l3.*, mc.p.uniform03, mc.switch.sides) |
| `quiz[2].widget.options[2].why` | You took $1 - p$ as the chance of $H_1$. No such chance comes out of a test. | correct | read against the option or slip value it answers; S |
| `quiz[2].widget.options[3].text` | option The signal will lose money 3% of the time | correct | recomputed from the mistake its feedback line names (l3.*, mc.p.uniform03, mc.switch.sides) |
| `quiz[2].widget.options[3].why` | A p-value is not a forecast of losses. It describes data under $H_0$. | correct | read against the option or slip value it answers; S |
| `quiz[2].feedback.correct` | A chance about data, assuming no edge. | correct | read against the option or slip value it answers; S |
| `quiz[2].feedback.generic` | Not quite right. Read the p-value as $P(\text{data this extreme} \mid H_0)$. | correct | read against the option or slip value it answers; S |
| `quiz[2].explain.text` | The p-value is $P(\text{a result this extreme} \mid H_0)$. Under no edge, such a result turns up 3% of the ti… | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `quiz[3].prose` | A risk committee fixed $\alpha = 0.01$ before a test. The test gives $p = 0.03$. | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `quiz[3].question` | What is the decision? | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |
| `quiz[3].widget.options[0].text` | KEY Fail to reject $H_0$ | correct | recomputed from the item (l3.*, mc.p.uniform03, mc.switch.sides); S |
| `quiz[3].widget.options[1].text` | option Reject $H_0$, since $p < 0.05$ | correct | recomputed from the mistake its feedback line names (l3.*, mc.p.uniform03, mc.switch.sides) |
| `quiz[3].widget.options[1].why` | You used 0.05. The committee fixed $\alpha = 0.01$ in advance. | correct | read against the option or slip value it answers; S |
| `quiz[3].widget.options[2].text` | option Accept $H_0$ as true | correct | recomputed from the mistake its feedback line names (l3.*, mc.p.uniform03, mc.switch.sides) |
| `quiz[3].widget.options[2].why` | Failing to reject is not accepting. The data are simply not extreme enough for this level. | correct | read against the option or slip value it answers; S |
| `quiz[3].widget.options[3].text` | option Reject $H_0$ after raising $\alpha$ to 0.05 | correct | recomputed from the mistake its feedback line names (l3.*, mc.p.uniform03, mc.switch.sides) |
| `quiz[3].widget.options[3].why` | You moved the level after seeing $p$. A level chosen after the data means nothing. | correct | read against the option or slip value it answers; S |
| `quiz[3].feedback.correct` | $0.03 > 0.01$, so do not reject. | correct | read against the option or slip value it answers; S |
| `quiz[3].feedback.generic` | Not quite right. Compare $p$ with the level fixed in advance. | correct | read against the option or slip value it answers; S |
| `quiz[3].explain.text` | The rule is reject when $p \le \alpha$. Here $0.03 > 0.01$, so we fail to reject. At the stricter level, this… | correct | S; figures recomputed (l3.*, mc.p.uniform03, mc.switch.sides) |

## l4-t-test (231 rows)

S = Casella and Berger 5.3 (Student t, Theorem 5.3.1).

| JSON path | claim | verdict | basis |
|---|---|---|---|
| `objectives[0]` | Use a $t$ test for a mean and compare it with the $z$ test. | correct | S; figures recomputed (l4.*, mc.t.*) |
| `screens[0].prose` | We rarely know $\sigma$. So we plug in the sample sd $s$ and form $t = \bar x/(s/\sqrt n)$. The table shows t… | correct | S; figures recomputed (l4.*, mc.t.*) |
| `screens[0].canvas.params.rows[0]` | A / 2.60% / 2.75% / 2.67 / 1.47 | correct | figures recomputed (l4.*, mc.t.*); labels read against the canvas state |
| `screens[0].canvas.params.rows[1]` | B / 1.99% / 5.17% / 1.09 / 1.13 | correct | figures recomputed (l4.*, mc.t.*); labels read against the canvas state |
| `screens[0].canvas.params.rows[2]` | C / 2.57% / 6.27% / 1.16 / 1.45 | correct | figures recomputed (l4.*, mc.t.*); labels read against the canvas state |
| `screens[0].question` | For a fund with no skill, how often will luck give $\|t\| > 1.96$? | correct | S; figures recomputed (l4.*, mc.t.*) |
| `screens[0].widget.options[0].text` | option Exactly 5%, as for $z$ | correct | recomputed from the mistake its feedback line names (l4.*, mc.t.*) |
| `screens[0].widget.options[0].why` | That holds when $\sigma$ is known. Here $s$ is random too: fund A’s came out small, and its $t$ jumped past 1… | correct | read against the option or slip value it answers; S |
| `screens[0].widget.options[1].text` | KEY More than 5% | correct | recomputed from the item (l4.*, mc.t.*); S |
| `screens[0].widget.options[2].text` | option Less than 5% | correct | recomputed from the mistake its feedback line names (l4.*, mc.t.*) |
| `screens[0].widget.options[2].why` | An estimated $s$ adds noise. Extra noise spreads $t$ out; it does not pull it in. | correct | read against the option or slip value it answers; S |
| `screens[0].widget.options[3].text` | option It depends on the fund’s true mean | correct | recomputed from the mistake its feedback line names (l4.*, mc.t.*) |
| `screens[0].widget.options[3].why` | Under $H_0$ the true mean is fixed at 0. The answer depends only on $n$. | imprecise | finding 4: t follows t(n-1) only for independent normal data (Casella and Berger Theorem 5.3.1); n = 8 lognormal months reject 16.9% two-sided at a nominal 5% (script NOTE F4) |
| `screens[0].hints[0].text` | Compare fund A’s $t$ with its $z$. What made them differ? | correct | method of the screen, consistent with its key; S |
| `screens[0].hints[1].text` | Fund A’s $s$ is far below the true 5%. | correct | method of the screen, consistent with its key; S |
| `screens[0].hints[2].text` | When $s$ is too small by luck, $t$ is too large. So large $\|t\|$ turns up more often than large $\|z\|$. | correct | method of the screen, consistent with its key; S |
| `screens[0].feedback.correct` | More than 5%: a small $s$ by luck inflates $t$. | correct | read against the option or slip value it answers; S |
| `screens[0].feedback.generic` | Not quite right. Look at fund A: what did a small $s$ do to its $t$? | correct | read against the option or slip value it answers; S |
| `screens[0].explain.text` | Fund A’s $s$ came out at 2.75% instead of 5%, so its $t$ is 2.67 while its $z$ is 1.47. With 8 months, $\|t\|… | correct | S; figures recomputed (l4.*, mc.t.*) |
| `screens[1].prose` | Under $H_0$, $t$ follows the **$t$ distribution**, drawn in blue; the dashed curve is $N(0, 1)$. Its shape de… | imprecise | finding 4: t follows t(n-1) only for independent normal data (Casella and Berger Theorem 5.3.1); n = 8 lognormal months reject 16.9% two-sided at a nominal 5% (script NOTE F4) |
| `screens[1].canvas.state.overlay` | labels $N(0, 1)$ | correct | figures recomputed (l4.*, mc.t.*); labels read against the canvas state |
| `screens[1].question` | Set the degrees of freedom to 9, as for $n = 10$. What is the tail chance beyond 1.96? | correct | S; figures recomputed (l4.*, mc.t.*) |
| `screens[1].widget.answer` | key 0.0408 tol {"abs": 0.001} | correct | recomputed from the item (l4.*, mc.t.*); S |
| `screens[1].widget.accept` | 0.0408 (± 0.001): $P(T \ge 1.96)$ with 9 degrees of freedom | correct | S; figures recomputed (l4.*, mc.t.*) |
| `screens[1].widget.wrong[0]` | slip normal: {"value": 0.025, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (l4.*, mc.t.*) |
| `screens[1].widget.wrong[1]` | slip two: {"value": 0.0816, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (l4.*, mc.t.*) |
| `screens[1].widget.wrong[2]` | slip df10: {"value": 0.0392, "tol": {"abs": 0.0004}} | correct | recomputed from the mistake its feedback line names (l4.*, mc.t.*) |
| `screens[1].hints[0].text` | Slide the degrees of freedom to 9 and read the label above the tail. | correct | method of the screen, consistent with its key; S |
| `screens[1].hints[1].text` | The label gives $P(T \ge 1.96)$ for the current curve. | correct | method of the screen, consistent with its key; S |
| `screens[1].hints[2].text` | At 9 degrees of freedom the label reads 0.0408. | correct | method of the screen, consistent with its key; S |
| `screens[1].feedback.correct` | 0.0408, against 0.025 for the normal. | correct | read against the option or slip value it answers; S |
| `screens[1].feedback.generic` | Not quite right. Set the slider to 9 and read the tail label. | correct | read against the option or slip value it answers; S |
| `screens[1].feedback.byKey.normal` | That is the normal tail. The $t$ tail beyond 1.96 is fatter. | correct | read against the option or slip value it answers; S |
| `screens[1].feedback.byKey.two` | That is both tails. The question asks for the shaded upper tail. | correct | read against the option or slip value it answers; S |
| `screens[1].feedback.byKey.df10` | That is 10 degrees of freedom. For $n = 10$ there are $n - 1 = 9$. | correct | read against the option or slip value it answers; S |
| `screens[1].explain.text` | With 9 degrees of freedom the tail beyond 1.96 is 0.0408, against 0.025 for the normal. Both tails hold 0.082… | correct | S; figures recomputed (l4.*, mc.t.*) |
| `screens[2].prose` | The statistic you formed is the **$t$ statistic**. Under $H_0$ it follows the $t$ distribution with $n - 1$ d… | imprecise | finding 4: t follows t(n-1) only for independent normal data (Casella and Berger Theorem 5.3.1); n = 8 lognormal months reject 16.9% two-sided at a nominal 5% (script NOTE F4) |
| `screens[2].canvas.state.overlay` | labels $N(0, 1)$ | correct | figures recomputed (l4.*, mc.t.*); labels read against the canvas state |
| `screens[2].canvas.state.caption` | The null curve: $t$ with 9 degrees of freedom | correct | figures recomputed (l4.*, mc.t.*); labels read against the canvas state |
| `screens[2].question` | What is $t$ for $H_0: \mu = 0$? Give 3 decimal places. | correct | S; figures recomputed (l4.*, mc.t.*) |
| `screens[2].widget.answer` | key 2.53 tol {"abs": 0.002} | correct | recomputed from the item (l4.*, mc.t.*); S |
| `screens[2].widget.accept` | 2.530 (± 0.002): $1.2/(1.5/\sqrt{10}) = 1.2/0.4743$ | correct | S; figures recomputed (l4.*, mc.t.*) |
| `screens[2].widget.wrong[0]` | slip s: {"value": 0.8, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (l4.*, mc.t.*) |
| `screens[2].widget.wrong[1]` | slip root-df: {"value": 2.4, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (l4.*, mc.t.*) |
| `screens[2].widget.wrong[2]` | slip over-n: {"value": 8.0, "tol": {"abs": 0.01}} | correct | recomputed from the mistake its feedback line names (l4.*, mc.t.*) |
| `screens[2].hints[0].text` | The standard error is now $s/\sqrt n$. | correct | method of the screen, consistent with its key; S |
| `screens[2].hints[1].text` | The curve uses $n - 1 = 9$, but the standard error uses $\sqrt n$. | correct | method of the screen, consistent with its key; S |
| `screens[2].hints[2].text` | $1.5/\sqrt{10} \approx 0.4743$, so $t = 1.2/0.4743$. | correct | method of the screen, consistent with its key; S |
| `screens[2].feedback.correct` | $t = 1.2/0.4743 \approx 2.530$. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.generic` | Not quite right. Divide $\bar x - \mu_0$ by $s/\sqrt n$, with $n = 10$. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.byKey.s` | You divided by $s$, the noise of one month. Divide by the standard error $s/\sqrt{10}$. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.byKey.root-df` | You divided by $s/\sqrt 9$. The degrees of freedom pick the curve; the standard error still uses $\sqrt n = \… | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.byKey.over-n` | You divided by $s/n$. The standard error divides by $\sqrt n$. | correct | read against the option or slip value it answers; S |
| `screens[2].explain.text` | The standard error is $1.5/\sqrt{10} \approx 0.474\%$, so $t \approx 2.530$. We judge it against the $t$ curv… | correct | S; figures recomputed (l4.*, mc.t.*) |
| `screens[3].prose` | A two-sided test at 5% puts 0.025 in each tail. With 9 degrees of freedom, 1.96 leaves too much in the tail. … | correct | S; figures recomputed (l4.*, mc.t.*) |
| `screens[3].canvas.state.overlay` | labels $N(0, 1)$ | correct | figures recomputed (l4.*, mc.t.*); labels read against the canvas state |
| `screens[3].canvas.derive.caption` | Cut-off $c = {{fixed(c, 2)}}$ | correct | figures recomputed (l4.*, mc.t.*); labels read against the canvas state |
| `screens[3].question` | Slide the cut-off $c$ until the upper tail is 0.025. | correct | S; figures recomputed (l4.*, mc.t.*) |
| `screens[3].widget.answer` | key 2.262 tol 0.012 | correct | recomputed from the item (l4.*, mc.t.*); S |
| `screens[3].widget.wrong[0]` | slip normal: {"from": 1.94, "to": 1.98} | correct | recomputed from the mistake its feedback line names (l4.*, mc.t.*) |
| `screens[3].widget.wrong[1]` | slip far: {"from": 2.7, "to": 3.5} | correct | recomputed from the mistake its feedback line names (l4.*, mc.t.*) |
| `screens[3].hints[0].text` | Watch the label: stop when it reads close to 0.025. | correct | method of the screen, consistent with its key; S |
| `screens[3].hints[1].text` | The label is the tail beyond your cut-off. | correct | method of the screen, consistent with its key; S |
| `screens[3].hints[2].text` | The tail is 0.0251 at 2.26 and 0.0247 at 2.27. | correct | method of the screen, consistent with its key; S |
| `screens[3].feedback.correct` | About 2.262: the cut-off for 9 degrees of freedom. | correct | read against the option or slip value it answers; S |
| `screens[3].feedback.generic` | Not quite right. Stop where the tail label reads 0.025. | correct | read against the option or slip value it answers; S |
| `screens[3].feedback.byKey.normal` | 1.96 leaves 0.041 in the $t$ tail. Move the cut-off further out. | correct | read against the option or slip value it answers; S |
| `screens[3].feedback.byKey.far` | You went too far: the tail is now well under 0.025. | correct | read against the option or slip value it answers; S |
| `screens[3].explain.text` | With 9 degrees of freedom the 5% two-sided cut-off is 2.262, not 1.96. The 10-month fund’s $t = 2.530$ clears… | correct | S; figures recomputed (l4.*, mc.t.*) |
| `screens[4].prose` | With only $n = 2$ months there is $n - 1 = 1$ degree of freedom. Two numbers give one difference, so $s$ is v… | correct | S; figures recomputed (l4.*, mc.t.*) |
| `screens[4].canvas.state.overlay` | labels $N(0, 1)$ | correct | figures recomputed (l4.*, mc.t.*); labels read against the canvas state |
| `screens[4].question` | With 1 degree of freedom, how often does luck give $\|t\| > 1.96$? | correct | S; figures recomputed (l4.*, mc.t.*) |
| `screens[4].widget.answer` | key 0.3 tol {"abs": 0.003} | correct | recomputed from the item (l4.*, mc.t.*); S |
| `screens[4].widget.accept` | 0.300 (± 0.003): $2 \times 0.1502$ | correct | S; figures recomputed (l4.*, mc.t.*) |
| `screens[4].widget.wrong[0]` | slip one-tail: {"value": 0.1502, "tol": {"abs": 0.002}} | correct | recomputed from the mistake its feedback line names (l4.*, mc.t.*) |
| `screens[4].widget.wrong[1]` | slip normal: {"value": 0.05, "tol": {"abs": 0.002}} | correct | recomputed from the mistake its feedback line names (l4.*, mc.t.*) |
| `screens[4].hints[0].text` | The label gives one tail. How many tails does $\|t\| > 1.96$ count? | correct | method of the screen, consistent with its key; S |
| `screens[4].hints[1].text` | The upper tail alone holds 0.1502. | correct | method of the screen, consistent with its key; S |
| `screens[4].hints[2].text` | $2 \times 0.1502 \approx 0.300$. | correct | method of the screen, consistent with its key; S |
| `screens[4].feedback.correct` | About 0.30: the tails are very heavy. | correct | read against the option or slip value it answers; S |
| `screens[4].feedback.generic` | Not quite right. Double the upper-tail label. | correct | read against the option or slip value it answers; S |
| `screens[4].feedback.byKey.one-tail` | That is the upper tail. $\|t\| > 1.96$ counts the lower tail too. | correct | read against the option or slip value it answers; S |
| `screens[4].feedback.byKey.normal` | That is the normal answer. With 1 degree of freedom the tails are far heavier. | correct | read against the option or slip value it answers; S |
| `screens[4].explain.text` | With 1 degree of freedom, $\|t\| > 1.96$ happens 30% of the time. The 5% cut-off is 12.706. Two months of dat… | correct | S; figures recomputed (l4.*, mc.t.*) |
| `screens[5].prose` | Every $n$ has its own two-sided 5% cut-off. A strategy shows $t = 2.1$. | correct | S; figures recomputed (l4.*, mc.t.*) |
| `screens[5].canvas.params.rows[0]` | 2 / 1 / 12.706 | correct | figures recomputed (l4.*, mc.t.*); labels read against the canvas state |
| `screens[5].canvas.params.rows[1]` | 5 / 4 / 2.776 | correct | figures recomputed (l4.*, mc.t.*); labels read against the canvas state |
| `screens[5].canvas.params.rows[2]` | 10 / 9 / 2.262 | correct | figures recomputed (l4.*, mc.t.*); labels read against the canvas state |
| `screens[5].canvas.params.rows[3]` | 30 / 29 / 2.045 | correct | figures recomputed (l4.*, mc.t.*); labels read against the canvas state |
| `screens[5].canvas.params.rows[4]` | 100 / 99 / 1.984 | correct | figures recomputed (l4.*, mc.t.*); labels read against the canvas state |
| `screens[5].canvas.params.rows[5]` | $\sigma$ known / / 1.960 | correct | figures recomputed (l4.*, mc.t.*); labels read against the canvas state |
| `screens[5].question` | For which record lengths does $t = 2.1$ reject $H_0$ at 5%? | correct | S; figures recomputed (l4.*, mc.t.*) |
| `screens[5].widget.options[0].text` | KEY With $n = 30$ or $n = 100$, but not with $n = 10$ | correct | recomputed from the item (l4.*, mc.t.*); S |
| `screens[5].widget.options[1].text` | option With every $n$, since $2.1 > 1.96$ | correct | recomputed from the mistake its feedback line names (l4.*, mc.t.*) |
| `screens[5].widget.options[1].why` | You used the normal cut-off for every row. With $s$, small samples need larger cut-offs. | correct | read against the option or slip value it answers; S |
| `screens[5].widget.options[2].text` | option Only with $n = 100$ | correct | recomputed from the mistake its feedback line names (l4.*, mc.t.*) |
| `screens[5].widget.options[2].why` | 2.1 also clears 2.045, the cut-off for $n = 30$. | correct | read against the option or slip value it answers; S |
| `screens[5].widget.options[3].text` | option With none, since $2.1 < 2.262$ | correct | recomputed from the mistake its feedback line names (l4.*, mc.t.*) |
| `screens[5].widget.options[3].why` | 2.262 is the cut-off for $n = 10$ only. Larger samples have smaller cut-offs. | correct | read against the option or slip value it answers; S |
| `screens[5].hints[0].text` | Compare 2.1 with each row’s cut-off. | correct | method of the screen, consistent with its key; S |
| `screens[5].hints[1].text` | 2.1 sits between the $n = 10$ and $n = 30$ cut-offs. | correct | method of the screen, consistent with its key; S |
| `screens[5].hints[2].text` | 2.1 is above 2.045 and 1.984, but below 2.262. | correct | method of the screen, consistent with its key; S |
| `screens[5].feedback.correct` | 2.1 clears 2.045 and 1.984, but not 2.262. | correct | read against the option or slip value it answers; S |
| `screens[5].feedback.generic` | Not quite right. Check 2.1 against each cut-off in turn. | correct | read against the option or slip value it answers; S |
| `screens[5].explain.text` | 2.1 clears 2.045 and 1.984, but not 2.262. With $n = 30$ its two-sided p-value is 0.045; with $n = 10$ it is … | correct | S; figures recomputed (l4.*, mc.t.*) |
| `screens[6].prose` | An analyst has 8 months: $\bar x = 1.0\%$ and $s = 1.3\%$. She computes $t = 1.0/(1.3/\sqrt 8) = 2.176$. She … | correct | S; figures recomputed (l4.*, mc.t.*) |
| `screens[6].canvas.state.overlay` | labels $N(0, 1)$ | correct | figures recomputed (l4.*, mc.t.*); labels read against the canvas state |
| `screens[6].canvas.state.caption` | $t$ with 7 degrees of freedom, and $N(0, 1)$ dashed | correct | figures recomputed (l4.*, mc.t.*); labels read against the canvas state |
| `screens[6].question` | What should she conclude at 5%, two-sided? | correct | S; figures recomputed (l4.*, mc.t.*) |
| `screens[6].widget.options[0].text` | KEY Fail to reject: with 7 degrees of freedom the cut-off is 2.365 | correct | recomputed from the item (l4.*, mc.t.*); S |
| `screens[6].widget.options[1].text` | option Reject: 2.176 is above 1.96 | correct | recomputed from the mistake its feedback line names (l4.*, mc.t.*) |
| `screens[6].widget.options[1].why` | You used the normal cut-off. With $s$ in place of $\sigma$ and $n = 8$, the cut-off is 2.365. | correct | read against the option or slip value it answers; S |
| `screens[6].widget.options[2].text` | option Fail to reject: with 8 degrees of freedom the cut-off is 2.306 | correct | recomputed from the mistake its feedback line names (l4.*, mc.t.*) |
| `screens[6].widget.options[2].why` | Right decision, wrong degrees of freedom. They are $n - 1 = 7$. | correct | read against the option or slip value it answers; S |
| `screens[6].widget.options[3].text` | option Reject: the p-value is 0.033 | correct | recomputed from the mistake its feedback line names (l4.*, mc.t.*) |
| `screens[6].widget.options[3].why` | That is one tail. The test is two-sided, so $p = 2 \times 0.033 = 0.066$. | correct | read against the option or slip value it answers; S |
| `screens[6].hints[0].text` | Which curve does $t$ follow when $\sigma$ is estimated from 8 months? | correct | method of the screen, consistent with its key; S |
| `screens[6].hints[1].text` | The shaded tail is one side only: 0.033. | correct | method of the screen, consistent with its key; S |
| `screens[6].hints[2].text` | Degrees of freedom $= 8 - 1 = 7$; the 5% cut-off is 2.365, above 2.176. | correct | method of the screen, consistent with its key; S |
| `screens[6].feedback.correct` | 2.176 is below 2.365, so do not reject. | correct | read against the option or slip value it answers; S |
| `screens[6].feedback.generic` | Not quite right. Use the $t$ curve with $n - 1$ degrees of freedom. | correct | read against the option or slip value it answers; S |
| `screens[6].feedback.byKey.normal` | You used the normal cut-off. With $s$ in place of $\sigma$ and $n = 8$, the cut-off is 2.365. | correct | read against the option or slip value it answers; S |
| `screens[6].feedback.byKey.df8` | Right decision, wrong degrees of freedom. They are $n - 1 = 7$. | correct | read against the option or slip value it answers; S |
| `screens[6].explain.text` | With 7 degrees of freedom the two-sided p-value is $2 \times 0.033 = 0.066$, above 0.05. The normal curve wou… | correct | S; figures recomputed (l4.*, mc.t.*) |
| `screens[7].prose` | With $\sigma$ known, $z = (\bar x - \mu_0)/(\sigma/\sqrt n)$ is $N(0, 1)$. With $\sigma$ estimated by $s$, $$… | imprecise | finding 4: t follows t(n-1) only for independent normal data (Casella and Berger Theorem 5.3.1); n = 8 lognormal months reject 16.9% two-sided at a nominal 5% (script NOTE F4) |
| `screens[7].question` | A desk knows its slippage sd is 6 bp from years of data. It tests 144 new orders. Which test fits? | correct | S; figures recomputed (l4.*, mc.t.*) |
| `screens[7].widget.options[0].text` | KEY A $z$ test, since $\sigma$ is known | correct | recomputed from the item (l4.*, mc.t.*); S |
| `screens[7].widget.options[1].text` | option A $t$ test with 143 degrees of freedom, to be safe | correct | recomputed from the mistake its feedback line names (l4.*, mc.t.*) |
| `screens[7].widget.options[1].why` | You used $t$ with $\sigma$ known. The $t$ curve pays for noise in $s$; with $\sigma$ known there is none to p… | correct | read against the option or slip value it answers; S |
| `screens[7].widget.options[2].text` | option A $t$ test with 144 degrees of freedom | correct | recomputed from the mistake its feedback line names (l4.*, mc.t.*) |
| `screens[7].widget.options[2].why` | You counted $n$ degrees of freedom, not $n - 1$. And with $\sigma$ known, $z$ applies anyway. | correct | read against the option or slip value it answers; S |
| `screens[7].widget.options[3].text` | option Neither: 144 orders are too many to test | correct | recomputed from the mistake its feedback line names (l4.*, mc.t.*) |
| `screens[7].widget.options[3].why` | A large sample is no obstacle. It makes the test sharper. | correct | read against the option or slip value it answers; S |
| `screens[7].feedback.correct` | Known $\sigma$: use $z$. | correct | read against the option or slip value it answers; S |
| `screens[7].feedback.generic` | Not quite right. Ask whether $\sigma$ is known or estimated. | correct | read against the option or slip value it answers; S |
| `screens[8].prose` | A manager’s 12 monthly returns have mean 0.9% and sample sd 2.5%. Complete `t_test`, which returns $t$ and th… | correct | S; figures recomputed (l4.*, mc.t.*) |
| `screens[8].question` | Complete `t_test(mean, sd, n, mu0=0.0)`. | correct | S; figures recomputed (l4.*, mc.t.*) |
| `screens[8].widget.solution` | model solution: t_test(mean, sd, n, mu0=0.0): | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.starter` | starter leaves the body open and fails the tests | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.tests[0]` | round(float(t_test(0.9, 2.5, 12)[0]), 6) -> 1.247077 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.tests[1]` | round(float(t_test(0.9, 2.5, 12)[1]), 6) -> 0.238269 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.tests[2]` | round(float(t_test(1.2, 1.5, 10)[0]), 6) -> 2.529822 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.tests[3]` | round(float(t_test(1.2, 1.5, 10)[1]), 6) -> 0.032245 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.tests[4]` | round(float(t_test(1.0, 1.3, 8)[1]), 6) -> 0.066057 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.tests[5]` | round(float(t_test(-1.0, 1.3, 8)[1]), 6) -> 0.066057 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.tests[6]` | round(float(t_test(1.1, 6.0, 144, mu0=2.0)[0]), 6) -> -1.8 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.tests[7]` | round(float(t_test(0.5, 2.0, 2)[1]), 6) -> 0.783653 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.examples[0]` | round(float(t_test(0.9, 2.5, 12)[0]), 6) -> 1.247077 (equal) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.how` | Check runs 8 hidden tests, each converted to float, rounded to 6 decimal places and compared with `math.isclo… | correct | S; figures recomputed (l4.*, mc.t.*) |
| `screens[8].hints[0].text` | $t$ divides $\bar x - \mu_0$ by $s/\sqrt n$. | correct | method of the screen, consistent with its key; S |
| `screens[8].hints[1].text` | Two-sided: double the upper tail beyond $\|t\|$, with $n - 1$ degrees of freedom. | correct | method of the screen, consistent with its key; S |
| `screens[8].hints[2].text` | Write `t = (mean - mu0) / (sd / math.sqrt(n))` and `p = 2 * stats.t.sf(abs(t), n - 1)`. | correct | method of the screen, consistent with its key; S |
| `screens[8].feedback.correct` | The manager’s record gives $t = 1.247$ and $p = 0.238$. | correct | read against the option or slip value it answers; S |
| `screens[8].feedback.generic` | Some tests failed. Check the degrees of freedom, $n - 1$, and use `abs(t)` for the two tails. | correct | read against the option or slip value it answers; S |
| `screens[8].feedback.byKey.test-1` | For the manager the answer is $t = 1.2471$. Divide by `sd / math.sqrt(n)`. | correct | read against the option or slip value it answers; S |
| `screens[8].feedback.byKey.test-2` | For the manager $p = 0.238269$. Double `stats.t.sf(abs(t), n - 1)`. | correct | read against the option or slip value it answers; S |
| `screens[8].feedback.byKey.test-6` | A negative mean must give the same two-sided p-value. Use `abs(t)`. | correct | read against the option or slip value it answers; S |
| `screens[8].feedback.byKey.error` | Your code stopped with an error. Replace each `...` with an expression. | correct | read against the option or slip value it answers; S |
| `screens[8].explain.text` | The manager’s record gives $t = 0.9/(2.5/\sqrt{12}) = 1.247$ and $p = 0.238$ with 11 degrees of freedom. So w… | correct | S; figures recomputed (l4.*, mc.t.*) |
| `screens[9].prose` | A Sharpe ratio is mean return over sd. So $t = \bar x/(s/\sqrt T)$ is the Sharpe ratio times $\sqrt T$, for $… | imprecise | finding 12: no lesson is called "skill versus luck"; the result is in Limit Theorems, l12-skill-or-luck, "How many trades until skill shows?" |
| `screens[9].canvas.params.rows[0]` | Manager, monthly / 0.36 / 12 months / 1.247 | correct | figures recomputed (l4.*, mc.t.*); labels read against the canvas state |
| `screens[9].canvas.params.rows[1]` | Fund, annualised / 0.80 / 5 years / ? | correct | figures recomputed (l4.*, mc.t.*); labels read against the canvas state |
| `screens[9].question` | A fund reports an annualised Sharpe ratio of 0.8 over 5 years. About what is its $t$ statistic? | correct | S; figures recomputed (l4.*, mc.t.*) |
| `screens[9].widget.answer` | key 1.789 tol {"abs": 0.005} | correct | recomputed from the item (l4.*, mc.t.*); S |
| `screens[9].widget.accept` | 1.789 (± 0.005): $0.8\sqrt 5$ | correct | S; figures recomputed (l4.*, mc.t.*) |
| `screens[9].widget.wrong[0]` | slip times-t: {"value": 4.0, "tol": {"abs": 0.01}} | correct | recomputed from the mistake its feedback line names (l4.*, mc.t.*) |
| `screens[9].widget.wrong[1]` | slip over-root: {"value": 0.358, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (l4.*, mc.t.*) |
| `screens[9].widget.wrong[2]` | slip sr: {"value": 0.8, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (l4.*, mc.t.*) |
| `screens[9].hints[0].text` | With annual data, $T$ counts years. | correct | method of the screen, consistent with its key; S |
| `screens[9].hints[1].text` | The manager’s row shows the pattern: Sharpe times $\sqrt T$. | correct | method of the screen, consistent with its key; S |
| `screens[9].hints[2].text` | $0.8 \times \sqrt 5 \approx 0.8 \times 2.236$. | correct | method of the screen, consistent with its key; S |
| `screens[9].feedback.correct` | $t = 0.8\sqrt 5 \approx 1.79$. | correct | read against the option or slip value it answers; S |
| `screens[9].feedback.generic` | Not quite right. Multiply the Sharpe ratio by $\sqrt T$, with $T = 5$. | correct | read against the option or slip value it answers; S |
| `screens[9].feedback.byKey.times-t` | You multiplied by $T$. Evidence grows with $\sqrt T$, as the standard error shrinks. | correct | read against the option or slip value it answers; S |
| `screens[9].feedback.byKey.over-root` | You divided by $\sqrt T$. More years give more evidence, so multiply. | correct | read against the option or slip value it answers; S |
| `screens[9].feedback.byKey.sr` | That is the Sharpe ratio itself. Multiply it by $\sqrt 5$. | correct | read against the option or slip value it answers; S |
| `screens[9].explain.text` | $t = 0.8\sqrt 5 \approx 1.79$, below the cut-off of about 2. Five years at a Sharpe ratio of 0.8 is not yet c… | correct | S; figures recomputed (l4.*, mc.t.*) |
| `summary.ideas[0]` | With $\sigma$ unknown, use $t = (\bar x - \mu_0)/(s/\sqrt n)$. Under $H_0$ it follows the $t$ distribution wi… | imprecise | finding 4: t follows t(n-1) only for independent normal data (Casella and Berger Theorem 5.3.1); n = 8 lognormal months reject 16.9% two-sided at a nominal 5% (script NOTE F4) |
| `summary.ideas[1]` | The $t$ curve has heavier tails, so its 5% cut-offs are larger: 2.262 for $n = 10$, 2.045 for $n = 30$, 1.984… | correct | S; figures recomputed (l4.*, mc.t.*) |
| `summary.ideas[2]` | As $n$ grows, $t_{n-1}$ approaches $N(0, 1)$. A Sharpe ratio’s $t$ statistic is the Sharpe ratio times $\sqrt… | correct | S; figures recomputed (l4.*, mc.t.*) |
| `summary.formula.name` | The t statistic | correct | S; figures recomputed (l4.*, mc.t.*) |
| `summary.formula.tex` | t = \dfrac{\bar x - \mu_0}{s/\sqrt{n}} \sim t_{n-1} \text{ under } H_0 | imprecise | finding 4: t follows t(n-1) only for independent normal data (Casella and Berger Theorem 5.3.1); n = 8 lognormal months reject 16.9% two-sided at a nominal 5% (script NOTE F4) |
| `summary.formula.note` | Use it when $\sigma$ is estimated by $s$; with $\sigma$ known, use $z$. | correct | S; figures recomputed (l4.*, mc.t.*) |
| `summary.trap` | 1.96 belongs to a known $\sigma$. With $s$ and a small sample, use the $t$ cut-off for $n - 1$ degrees of fre… | correct | S; figures recomputed (l4.*, mc.t.*) |
| `quiz[0].prose` | A $t$ test uses 15 monthly returns and their sample sd. | correct | S; figures recomputed (l4.*, mc.t.*) |
| `quiz[0].question` | How many degrees of freedom does its $t$ distribution have? | correct | S; figures recomputed (l4.*, mc.t.*) |
| `quiz[0].widget.answer` | key 14 tol {"abs": 0} | correct | recomputed from the item (l4.*, mc.t.*); S |
| `quiz[0].widget.accept` | 14: $n - 1$ with $n = 15$ | correct | S; figures recomputed (l4.*, mc.t.*) |
| `quiz[0].widget.wrong[0]` | slip n: {"value": 15, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (l4.*, mc.t.*) |
| `quiz[0].widget.wrong[1]` | slip two: {"value": 13, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (l4.*, mc.t.*) |
| `quiz[0].feedback.correct` | $15 - 1 = 14$. | correct | read against the option or slip value it answers; S |
| `quiz[0].feedback.generic` | Not quite right. The degrees of freedom are $n - 1$. | correct | read against the option or slip value it answers; S |
| `quiz[0].feedback.byKey.n` | You used $n$. Estimating the mean uses up one, leaving $n - 1$. | correct | read against the option or slip value it answers; S |
| `quiz[0].feedback.byKey.two` | You took away 2. A one-sample test loses only one, for the mean. | correct | read against the option or slip value it answers; S |
| `quiz[0].explain.text` | The sample sd measures spread about $\bar x$, which was itself estimated. That uses up one degree of freedom,… | correct | S; figures recomputed (l4.*, mc.t.*) |
| `quiz[1].prose` | Returns $X_1, \ldots, X_n$ are independent and normal with mean $\mu_0$ under $H_0$. $s$ is their sample sd. | correct | S; figures recomputed (l4.*, mc.t.*) |
| `quiz[1].question` | Which statistic follows the $t$ distribution with $n - 1$ degrees of freedom? | correct | S; figures recomputed (l4.*, mc.t.*) |
| `quiz[1].widget.options[0].text` | KEY $\dfrac{\bar X - \mu_0}{s/\sqrt n}$ | correct | recomputed from the item (l4.*, mc.t.*); S |
| `quiz[1].widget.options[1].text` | option $\dfrac{\bar X - \mu_0}{\sigma/\sqrt n}$ | correct | recomputed from the mistake its feedback line names (l4.*, mc.t.*) |
| `quiz[1].widget.options[1].why` | You used the true $\sigma$. That statistic is exactly $N(0, 1)$. | correct | read against the option or slip value it answers; S |
| `quiz[1].widget.options[2].text` | option $\dfrac{\bar X - \mu_0}{s}$ | correct | recomputed from the mistake its feedback line names (l4.*, mc.t.*) |
| `quiz[1].widget.options[2].why` | You left out $\sqrt n$. That divides by the noise of one return, not of the average. | correct | read against the option or slip value it answers; S |
| `quiz[1].widget.options[3].text` | option $\dfrac{\bar X - \mu_0}{s/\sqrt{n - 1}}$ | correct | recomputed from the mistake its feedback line names (l4.*, mc.t.*) |
| `quiz[1].widget.options[3].why` | You put $n - 1$ under the root. The degrees of freedom name the curve; the standard error keeps $\sqrt n$. | correct | read against the option or slip value it answers; S |
| `quiz[1].feedback.correct` | Estimated $s$, standard error $s/\sqrt n$. | correct | read against the option or slip value it answers; S |
| `quiz[1].feedback.generic` | Not quite right. The $t$ statistic replaces $\sigma$ by $s$ in the $z$ statistic. | correct | read against the option or slip value it answers; S |
| `quiz[1].explain.text` | Replacing $\sigma$ by $s$ in $z$ gives $t = (\bar X - \mu_0)/(s/\sqrt n)$. The extra randomness in $s$ fatten… | correct | S; figures recomputed (l4.*, mc.t.*) |
| `quiz[2].prose` | A strategy’s 25 monthly returns have mean 0.4% and sample sd 1.0%. The two-sided 5% cut-off with 24 degrees o… | correct | S; figures recomputed (l4.*, mc.t.*) |
| `quiz[2].question` | What does the $t$ test of $H_0: \mu = 0$ conclude at 5%? | correct | S; figures recomputed (l4.*, mc.t.*) |
| `quiz[2].widget.options[0].text` | KEY Fail to reject: $t = 2.0$ is below 2.064 | correct | recomputed from the item (l4.*, mc.t.*); S |
| `quiz[2].widget.options[1].text` | option Reject: $t = 2.0$ is above 1.96 | correct | recomputed from the mistake its feedback line names (l4.*, mc.t.*) |
| `quiz[2].widget.options[1].why` | You used the normal cut-off. With $s$ estimated from 25 months, the cut-off is 2.064. | correct | read against the option or slip value it answers; S |
| `quiz[2].widget.options[2].text` | option Fail to reject: $t = 0.4$ is small | correct | recomputed from the mistake its feedback line names (l4.*, mc.t.*) |
| `quiz[2].widget.options[2].why` | You divided by $s$, not by $s/\sqrt{25} = 0.2$. Then $t$ is 2.0. | correct | read against the option or slip value it answers; S |
| `quiz[2].widget.options[3].text` | option Reject: $t = 10$ | correct | recomputed from the mistake its feedback line names (l4.*, mc.t.*) |
| `quiz[2].widget.options[3].why` | You divided by $s/n$. The standard error is $s/\sqrt n = 0.2$. | correct | read against the option or slip value it answers; S |
| `quiz[2].feedback.correct` | $t = 0.4/0.2 = 2.0 < 2.064$. | correct | read against the option or slip value it answers; S |
| `quiz[2].feedback.generic` | Not quite right. Compute $t = 0.4/(1.0/\sqrt{25})$, then compare it with 2.064. | correct | read against the option or slip value it answers; S |
| `quiz[2].explain.text` | The standard error is $1.0/5 = 0.2$, so $t = 2.0$. That is below the 24-df cut-off of 2.064, so we fail to re… | correct | S; figures recomputed (l4.*, mc.t.*) |
| `quiz[3].prose` | With $n = 400$, the two-sided 5% cut-off for $t$ is 1.966. | correct | S; figures recomputed (l4.*, mc.t.*) |
| `quiz[3].question` | What does that tell you? | correct | S; figures recomputed (l4.*, mc.t.*) |
| `quiz[3].widget.options[0].text` | KEY For large $n$, the $t$ and $z$ tests nearly agree | correct | recomputed from the item (l4.*, mc.t.*); S |
| `quiz[3].widget.options[1].text` | option The $t$ test should never be used for large $n$ | correct | recomputed from the mistake its feedback line names (l4.*, mc.t.*) |
| `quiz[3].widget.options[1].why` | It can be used; it simply gives almost the same answer as $z$. | correct | read against the option or slip value it answers; S |
| `quiz[3].widget.options[2].text` | option The $t$ test is now stricter than with small $n$ | correct | recomputed from the mistake its feedback line names (l4.*, mc.t.*) |
| `quiz[3].widget.options[2].why` | It is looser: 1.966 is far below small-sample cut-offs such as 2.262. | correct | read against the option or slip value it answers; S |
| `quiz[3].widget.options[3].text` | option With large $n$, $s$ equals $\sigma$ exactly | correct | recomputed from the mistake its feedback line names (l4.*, mc.t.*) |
| `quiz[3].widget.options[3].why` | $s$ settles close to $\sigma$, but it is never exactly equal. The cut-off is still a little above 1.96. | correct | read against the option or slip value it answers; S |
| `quiz[3].feedback.correct` | 1.966 is almost 1.96. | correct | read against the option or slip value it answers; S |
| `quiz[3].feedback.generic` | Not quite right. Compare 1.966 with the normal cut-off. | correct | read against the option or slip value it answers; S |
| `quiz[3].explain.text` | With 399 degrees of freedom, $s$ is a precise estimate of $\sigma$. So $t_{399}$ is almost $N(0, 1)$, and its… | correct | S; figures recomputed (l4.*, mc.t.*) |

## fluency-l2-measuring-surprise (20 rows)

S = z = (xbar - mu0)/(sigma/sqrt n), Casella and Berger 8.2.1; template algebra read against each slip.

| JSON path | claim | verdict | basis |
|---|---|---|---|
| `families[0].prompt` | A strategy averaged $\bar x = {xb}\%$ a day over $n = {n}$ days, with known $\sigma = {sig}\%$ and $H_0: \mu … | correct | S; figures recomputed (l2.*) |
| `families[0].let` | {"xb": "xh/100", "se": "sig/rt", "key": "(xh/100)/(sig/rt)", "bysig": "(xh/100)/sig", "byn": "(xh/100)/(sig/n… | correct | recomputed from the item (l2.*); S |
| `families[0].where` | ["abs(key) <= 4", "abs(key) >= 0.2"] | correct | recomputed from the item (l2.*); S |
| `families[0].widget.answer` | key {key} tol {"abs": 0.005} | correct | recomputed from the item (l2.*); S |
| `families[0].wrong[0]` | slip divided-by-sigma: {bysig} | correct | recomputed from the mistake its feedback line names (l2.*) |
| `families[0].wrong[0].line` | You divided by $\sigma$, the sd of one day. Divide by the standard error, $\sigma/\sqrt n$. | correct | read against the option or slip value it answers; S |
| `families[0].wrong[1]` | slip divided-by-n: {byn} | correct | recomputed from the mistake its feedback line names (l2.*) |
| `families[0].wrong[1].line` | You divided $\sigma$ by $n$. The standard error is $\sigma/\sqrt n$, with $\sqrt{{{n}}} = {rt}$. | correct | read against the option or slip value it answers; S |
| `families[0].solution[0]` | The standard error is $\sigma/\sqrt n = {sig}/\sqrt{{{n}}} = {sig}/{rt}$. | correct | S; figures recomputed (l2.*) |
| `families[0].solution[1]` | $z = \dfrac{{{xb} - 0}}{{{sig}/{rt}}} = {xb} \times \dfrac{{{rt}}}{{{sig}}} \approx {key:dp2}$. | correct | S; figures recomputed (l2.*) |
| `families[1].prompt` | An algorithm used to slip $\mu_0 = {m0}$ bp per order, with $\sigma = {sig}$ bp. After a change, $n = {n}$ or… | correct | S; figures recomputed (l2.*) |
| `families[1].let` | {"xb": "m0 + dh/10", "d": "dh/10", "key": "(dh/10)/(sig/rt)", "centre0": "(m0 + dh/10)/(sig/rt)", "bysig": "(… | correct | recomputed from the item (l2.*); S |
| `families[1].where` | ["abs(key) <= 4", "abs(key) >= 0.2", "m0 + dh/10 > 0"] | correct | recomputed from the item (l2.*); S |
| `families[1].widget.answer` | key {key} tol {"abs": 0.005} | correct | recomputed from the item (l2.*); S |
| `families[1].wrong[0]` | slip centred-on-zero: {centre0} | correct | recomputed from the mistake its feedback line names (l2.*) |
| `families[1].wrong[0].line` | You measured from 0. Centre on the null mean: use $\bar x - \mu_0 = {d}$. | correct | read against the option or slip value it answers; S |
| `families[1].wrong[1]` | slip divided-by-sigma: {bysig} | correct | recomputed from the mistake its feedback line names (l2.*) |
| `families[1].wrong[1].line` | You divided by $\sigma$, the sd of one order. Divide by the standard error, $\sigma/\sqrt n = {sig}/{rt}$. | correct | read against the option or slip value it answers; S |
| `families[1].solution[0]` | $\bar x - \mu_0 = {xb} - {m0} = {d}$ bp, and the standard error is ${sig}/{rt}$ bp. | correct | S; figures recomputed (l2.*) |
| `families[1].solution[1]` | $z = \dfrac{{{d}}}{{{sig}/{rt}}} = {d} \times \dfrac{{{rt}}}{{{sig}}} \approx {key:dp2}$. | correct | S; figures recomputed (l2.*) |

## fluency-l4-t-test (20 rows)

S = t = (xbar - mu0)/(s/sqrt n), Casella and Berger 5.3; t = SR sqrt T identity.

| JSON path | claim | verdict | basis |
|---|---|---|---|
| `families[0].prompt` | A {who}'s {n} {units} average $\bar x = {xb}\%$, with sample sd $s = {s}\%$. What is $t$ for $H_0: \mu = 0$, … | correct | S; figures recomputed (l4.*, mc.sharpe.t.*) |
| `families[0].let` | {"xb": "xh/10", "s": "sh/10", "rt": "sqrt(n)", "key": "(xh/10)/((sh/10)/sqrt(n))", "nort": "(xh/10)/(sh/10)",… | correct | recomputed from the item (l4.*, mc.sharpe.t.*); S |
| `families[0].where` | ["abs(key) >= 0.3", "abs(key) <= 6", "abs(key - dfroot) > 0.002"] | correct | recomputed from the item (l4.*, mc.sharpe.t.*); S |
| `families[0].widget.answer` | key {key} tol {"abs": 0.0005} | correct | recomputed from the item (l4.*, mc.sharpe.t.*); S |
| `families[0].wrong[0]` | slip no-root-n: {nort} | correct | recomputed from the mistake its feedback line names (l4.*, mc.sharpe.t.*) |
| `families[0].wrong[0].line` | You divided by $s$, the sd of one period. Divide by $s/\sqrt n$, with $n = {n}$. | correct | read against the option or slip value it answers; S |
| `families[0].wrong[1]` | slip root-of-df: {dfroot} | correct | recomputed from the mistake its feedback line names (l4.*, mc.sharpe.t.*) |
| `families[0].wrong[1].line` | You divided $s$ by $\sqrt{{{df}}}$. The degrees of freedom are $n - 1$, but the standard error uses $\sqrt n … | correct | read against the option or slip value it answers; S |
| `families[0].solution[0]` | $s/\sqrt n = {s}/\sqrt{{{n}}} \approx {s/rt:sf4}\%$. | correct | S; figures recomputed (l4.*, mc.sharpe.t.*) |
| `families[0].solution[1]` | $t = \dfrac{{{xb} - 0}}{{{s}/\sqrt{{{n}}}}} \approx {key:dp3}$, with ${df}$ degrees of freedom. | correct | S; figures recomputed (l4.*, mc.sharpe.t.*) |
| `families[1].prompt` | A fund reports {kind} Sharpe ratio of {sr} over {y} {units}. What is its $t$ statistic for a mean of 0, to 3 … | correct | S; figures recomputed (l4.*, mc.sharpe.t.*) |
| `families[1].let` | {"key": "sr*sqrt(y)", "times": "sr*y", "over": "sr/sqrt(y)"} | correct | recomputed from the item (l4.*, mc.sharpe.t.*); S |
| `families[1].where` | ["y >= lo", "y <= hi", "sr*sqrt(y) <= 8"] | correct | recomputed from the item (l4.*, mc.sharpe.t.*); S |
| `families[1].widget.answer` | key {key} tol {"abs": 0.0005} | correct | recomputed from the item (l4.*, mc.sharpe.t.*); S |
| `families[1].wrong[0]` | slip times-t: {times} | correct | recomputed from the mistake its feedback line names (l4.*, mc.sharpe.t.*) |
| `families[1].wrong[0].line` | You multiplied by {y}. The $t$ statistic is the Sharpe ratio times $\sqrt T$, with $T = {y}$. | correct | read against the option or slip value it answers; S |
| `families[1].wrong[1]` | slip over-root: {over} | correct | recomputed from the mistake its feedback line names (l4.*, mc.sharpe.t.*) |
| `families[1].wrong[1].line` | You divided by $\sqrt T$. The standard error divides $s$ by $\sqrt T$, so $t$ multiplies the Sharpe ratio by … | correct | read against the option or slip value it answers; S |
| `families[1].solution[0]` | $t = \dfrac{{\bar x}}{{s/\sqrt T}}$ is the Sharpe ratio times $\sqrt T$, with $T = {y}$ {units}. | correct | S; figures recomputed (l4.*, mc.sharpe.t.*) |
| `families[1].solution[1]` | ${sr}\sqrt{{{y}}} \approx {key:dp3}$. | correct | S; figures recomputed (l4.*, mc.sharpe.t.*) |

## review-1 (102 rows)

S = level 1 sources (Casella and Berger 8.1 to 8.3, 5.3).

| JSON path | claim | verdict | basis |
|---|---|---|---|
| `items[0].prose` | A broker claims its new venue gives lower slippage than the old one. The old venue’s long-run mean is 1.8 bp … | correct | S; figures recomputed (r1.*) |
| `items[0].question` | Which pair of hypotheses fits the claim? | correct | S; figures recomputed (r1.*) |
| `items[0].widget.options[0].text` | KEY $H_0: \mu = 1.8$ and $H_1: \mu < 1.8$ | correct | recomputed from the item (r1.*); S |
| `items[0].widget.options[1].text` | option $H_0: \mu < 1.8$ and $H_1: \mu = 1.8$ | correct | recomputed from the mistake its feedback line names (r1.*) |
| `items[0].widget.options[1].why` | You put the claim in the null. The null is “no change”, $\mu = 1.8$. | correct | read against the option or slip value it answers; S |
| `items[0].widget.options[2].text` | option $H_0: \mu = 1.8$ and $H_1: \mu > 1.8$ | correct | recomputed from the mistake its feedback line names (r1.*) |
| `items[0].widget.options[2].why` | That alternative says slippage rose. The claim is that it fell. | correct | read against the option or slip value it answers; S |
| `items[0].widget.options[3].text` | option $H_0: \bar x = 1.8$ and $H_1: \bar x < 1.8$ | correct | recomputed from the mistake its feedback line names (r1.*) |
| `items[0].widget.options[3].why` | You wrote the hypotheses about the sample mean. They are about the true mean $\mu$. | correct | read against the option or slip value it answers; S |
| `items[0].feedback.correct` | No change is the null; lower slippage is the alternative. | correct | read against the option or slip value it answers; S |
| `items[0].feedback.generic` | Not quite right. The null is no change; the alternative is the claim. | correct | read against the option or slip value it answers; S |
| `items[0].explain.text` | The dull story is that the venue changed nothing: $\mu = 1.8$. The claim names a direction, lower, so $H_1: \… | correct | S; figures recomputed (r1.*) |
| `items[1].prose` | A desk’s trade size has long averaged 500 shares, with known sd 300 shares. This month 225 trades averaged 54… | correct | S; figures recomputed (r1.*) |
| `items[1].question` | What is $z$? | correct | S; figures recomputed (r1.*) |
| `items[1].widget.answer` | key 2 tol {"abs": 0.01} | correct | recomputed from the item (r1.*); S |
| `items[1].widget.accept` | 2.0: $40/(300/\sqrt{225}) = 40/20$ | correct | S; figures recomputed (r1.*) |
| `items[1].widget.wrong[0]` | slip sigma: {"value": 0.1333, "tol": {"abs": 0.002}} | correct | recomputed from the mistake its feedback line names (r1.*) |
| `items[1].widget.wrong[1]` | slip over-n: {"value": 30, "tol": {"abs": 0.05}} | correct | recomputed from the mistake its feedback line names (r1.*) |
| `items[1].feedback.correct` | $z = 40/20 = 2.0$. | correct | read against the option or slip value it answers; S |
| `items[1].feedback.generic` | Not quite right. Divide $540 - 500$ by $300/\sqrt{225}$. | correct | read against the option or slip value it answers; S |
| `items[1].feedback.byKey.sigma` | You divided by $\sigma$, the spread of one trade. Divide by the standard error, $300/15 = 20$. | correct | read against the option or slip value it answers; S |
| `items[1].feedback.byKey.over-n` | You divided by $\sigma/n$. The standard error is $\sigma/\sqrt n$. | correct | read against the option or slip value it answers; S |
| `items[1].explain.text` | The standard error is $300/\sqrt{225} = 20$ shares. So 540 shares is $z = 40/20 = 2.0$ standard errors above … | correct | S; figures recomputed (r1.*) |
| `items[2].prose` | The trade-size test gave $z = 2.0$, two-sided. You are told $\Phi(2.0) = 0.9772$. | correct | S; figures recomputed (r1.*) |
| `items[2].question` | What is the p-value? | correct | S; figures recomputed (r1.*) |
| `items[2].widget.answer` | key 0.0456 tol {"abs": 0.0003} | correct | recomputed from the item (r1.*); S |
| `items[2].widget.accept` | 0.0456 (± 0.0003): $2(1 - 0.9772)$ | correct | S; figures recomputed (r1.*) |
| `items[2].widget.wrong[0]` | slip one-tail: {"value": 0.0228, "tol": {"abs": 0.0003}} | correct | recomputed from the mistake its feedback line names (r1.*) |
| `items[2].widget.wrong[1]` | slip phi: {"value": 0.9772, "tol": {"abs": 0.002}} | correct | recomputed from the mistake its feedback line names (r1.*) |
| `items[2].feedback.correct` | $2 \times 0.0228 = 0.0456$: reject at 5%. | correct | read against the option or slip value it answers; S |
| `items[2].feedback.generic` | Not quite right. Double the tail beyond $\|z\| = 2$. | correct | read against the option or slip value it answers; S |
| `items[2].feedback.byKey.one-tail` | That is one tail. The test is two-sided, so double it. | correct | read against the option or slip value it answers; S |
| `items[2].feedback.byKey.phi` | That is the area below 2.0. The p-value is in the tails. | correct | read against the option or slip value it answers; S |
| `items[2].explain.text` | One tail beyond 2.0 holds $1 - 0.9772 = 0.0228$, so two tails hold 0.0456. That is below 0.05, so we reject $… | correct | S; figures recomputed (r1.*) |
| `items[3].prose` | A test of $H_0$: “the signal has no edge” gives $p = 0.20$. A colleague concludes: “So the signal has no edge… | correct | S; figures recomputed (r1.*) |
| `items[3].question` | What is the right reading? | correct | S; figures recomputed (r1.*) |
| `items[3].widget.options[0].text` | KEY Data like these would be common with no edge, so there is no evidence of an edge | correct | recomputed from the item (r1.*); S |
| `items[3].widget.options[1].text` | option The colleague is right: $1 - p$ is the confidence in $H_0$ | correct | recomputed from the mistake its feedback line names (r1.*) |
| `items[3].widget.options[1].why` | You read $1 - p$ as a chance for a hypothesis. A p-value assumes $H_0$; it gives no chance of $H_0$ or $H_1$. | correct | read against the option or slip value it answers; S |
| `items[3].widget.options[2].text` | option There is a 20% chance the signal has an edge | correct | recomputed from the mistake its feedback line names (r1.*) |
| `items[3].widget.options[2].why` | You read $p$ as a chance of $H_1$. It is a chance about data, assuming $H_0$. | correct | read against the option or slip value it answers; S |
| `items[3].widget.options[3].text` | option The test has proved the signal has no edge | correct | recomputed from the mistake its feedback line names (r1.*) |
| `items[3].widget.options[3].why` | You read “fail to reject” as proof. A small edge could easily produce the same data. | correct | read against the option or slip value it answers; S |
| `items[3].feedback.correct` | No evidence of an edge, and no proof of none. | correct | read against the option or slip value it answers; S |
| `items[3].feedback.generic` | Not quite right. Read $p$ as $P(\text{data this extreme} \mid H_0)$. | correct | read against the option or slip value it answers; S |
| `items[3].explain.text` | With no edge, data at least this extreme turn up 20% of the time, so they are unremarkable. That is no eviden… | correct | S; figures recomputed (r1.*) |
| `items[4].prose` | A new fund’s 6 monthly returns have mean 2.0% and sample sd 2.5%. The two-sided 5% cut-off for 5 degrees of f… | correct | S; figures recomputed (r1.*) |
| `items[4].question` | What does the $t$ test of $H_0: \mu = 0$ conclude at 5%? | correct | S; figures recomputed (r1.*) |
| `items[4].widget.options[0].text` | KEY Fail to reject: $t = 1.96$ is below 2.571 | correct | recomputed from the item (r1.*); S |
| `items[4].widget.options[1].text` | option Reject: $t = 1.96$ reaches the 5% cut-off | correct | recomputed from the mistake its feedback line names (r1.*) |
| `items[4].widget.options[1].why` | You used the normal cut-off. With $s$ from 6 months, the cut-off is 2.571. | correct | read against the option or slip value it answers; S |
| `items[4].widget.options[2].text` | option Fail to reject: $t = 0.8$ | correct | recomputed from the mistake its feedback line names (r1.*) |
| `items[4].widget.options[2].why` | You divided by $s$. The standard error is $2.5/\sqrt 6 = 1.02$. | correct | read against the option or slip value it answers; S |
| `items[4].widget.options[3].text` | option Fail to reject: the cut-off for 6 degrees of freedom is 2.447 | correct | recomputed from the mistake its feedback line names (r1.*) |
| `items[4].widget.options[3].why` | Right decision, wrong degrees of freedom: $n - 1 = 5$. | correct | read against the option or slip value it answers; S |
| `items[4].feedback.correct` | $t = 2.0/1.02 = 1.96 < 2.571$. | correct | read against the option or slip value it answers; S |
| `items[4].feedback.generic` | Not quite right. Compute $t = 2.0/(2.5/\sqrt 6)$ and compare it with 2.571. | correct | read against the option or slip value it answers; S |
| `items[4].explain.text` | The standard error is $2.5/\sqrt 6 \approx 1.021\%$, so $t \approx 1.96$. Against the 5-df cut-off of 2.571 t… | correct | S; figures recomputed (r1.*) |
| `items[5].prose` | Under $H_0: p = 0.5$, a trader’s wins in 20 trades have $P(W \ge 15) = 0.0207$. A trader won 15. The risk man… | correct | S; figures recomputed (r1.*) |
| `items[5].question` | What is the chance, under $H_0$, of a result at least as extreme as 15 wins? | correct | S; figures recomputed (r1.*) |
| `items[5].widget.answer` | key 0.0414 tol {"abs": 0.0003} | correct | recomputed from the item (r1.*); S |
| `items[5].widget.accept` | 0.0414: $P(W \ge 15) + P(W \le 5) = 2 \times 0.0207$ | correct | S; figures recomputed (r1.*) |
| `items[5].widget.wrong[0]` | slip one-tail: {"value": 0.0207, "tol": {"abs": 0.0003}} | correct | recomputed from the mistake its feedback line names (r1.*) |
| `items[5].widget.wrong[1]` | slip inside: {"value": 0.9586, "tol": {"abs": 0.0005}} | correct | recomputed from the mistake its feedback line names (r1.*) |
| `items[5].feedback.correct` | $2 \times 0.0207 = 0.0414$. | correct | read against the option or slip value it answers; S |
| `items[5].feedback.generic` | Not quite right. Count both tails: 15 or more wins, and 5 or fewer. | correct | read against the option or slip value it answers; S |
| `items[5].feedback.byKey.one-tail` | That is the top tail. Under $p \ne 0.5$, 5 wins or fewer is just as extreme. | correct | read against the option or slip value it answers; S |
| `items[5].feedback.byKey.inside` | That is the chance of landing between 6 and 14 wins. | correct | read against the option or slip value it answers; S |
| `items[5].explain.text` | Fifteen wins is five above 10, and so is 5 wins. By symmetry each tail holds 0.0207, so the two-sided chance … | correct | S; figures recomputed (r1.*) |
| `items[6].prose` | A strategy reports an annualised Sharpe ratio of 1.5 over 3 years of independent returns. | correct | S; figures recomputed (r1.*) |
| `items[6].question` | About what is its $t$ statistic? Give 2 decimal places. | correct | S; figures recomputed (r1.*) |
| `items[6].widget.answer` | key 2.6 tol {"abs": 0.01} | correct | recomputed from the item (r1.*); S |
| `items[6].widget.accept` | 2.60: $1.5\sqrt 3 \approx 2.598$ | correct | S; figures recomputed (r1.*) |
| `items[6].widget.wrong[0]` | slip times-t: {"value": 4.5, "tol": {"abs": 0.01}} | correct | recomputed from the mistake its feedback line names (r1.*) |
| `items[6].widget.wrong[1]` | slip over-root: {"value": 0.866, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (r1.*) |
| `items[6].feedback.correct` | $t = 1.5\sqrt 3 \approx 2.60$. | correct | read against the option or slip value it answers; S |
| `items[6].feedback.generic` | Not quite right. Multiply the Sharpe ratio by $\sqrt T$, with $T$ in years. | correct | read against the option or slip value it answers; S |
| `items[6].feedback.byKey.times-t` | You multiplied by $T$. The evidence grows with $\sqrt T$. | correct | read against the option or slip value it answers; S |
| `items[6].feedback.byKey.over-root` | You divided by $\sqrt T$. More years mean more evidence, so multiply. | correct | read against the option or slip value it answers; S |
| `items[6].explain.text` | A Sharpe ratio is mean over sd, so $t = \mathrm{SR}\sqrt T = 1.5\sqrt 3 \approx 2.60$. That clears 1.96. It s… | correct | S; figures recomputed (r1.*) |
| `items[7].prose` | An order router filled 60% of orders. After a change, 2,500 orders fill at 62%. Test $H_0: f = 0.60$ against … | correct | S; figures recomputed (r1.*) |
| `items[7].question` | What is the p-value? | correct | S; figures recomputed (r1.*) |
| `items[7].widget.answer` | key 0.0206 tol {"abs": 0.0005} | correct | recomputed from the item (r1.*); S |
| `items[7].widget.accept` | 0.0206: $z = 0.02/\sqrt{0.24/2500} = 2.041$, so $p = 1 - 0.9794$ | correct | S; figures recomputed (r1.*) |
| `items[7].widget.wrong[0]` | slip two: {"value": 0.0412, "tol": {"abs": 0.0006}} | correct | recomputed from the mistake its feedback line names (r1.*) |
| `items[7].widget.wrong[1]` | slip phi: {"value": 0.9794, "tol": {"abs": 0.002}} | correct | recomputed from the mistake its feedback line names (r1.*) |
| `items[7].feedback.correct` | $z = 2.041$ and $p = 0.0206$. | correct | read against the option or slip value it answers; S |
| `items[7].feedback.generic` | Not quite right. Find $z$ with the standard error $\sqrt{0.6 \times 0.4/2500}$, then take the upper tail. | correct | read against the option or slip value it answers; S |
| `items[7].feedback.byKey.two` | You doubled the tail. This alternative is one-sided. | correct | read against the option or slip value it answers; S |
| `items[7].feedback.byKey.phi` | That is the area below $z$. The p-value is the tail above. | correct | read against the option or slip value it answers; S |
| `items[7].explain.text` | The standard error is $\sqrt{0.24/2500} \approx 0.0098$, so $z = 0.02/0.0098 \approx 2.041$. The one-sided p-… | correct | S; figures recomputed (r1.*) |
| `items[8].prose` | A strategy truly earns 0.1% a day, with known daily sd 1.5%. You plan a one-sided $z$ test at 5%, whose cut-o… | correct | S; figures recomputed (r1.*) |
| `items[8].question` | How many days until an average equal to the true edge gives $z = 1.645$? Round up to a whole day. | correct | S; figures recomputed (r1.*) |
| `items[8].widget.answer` | key 609 tol {"abs": 1} | correct | recomputed from the item (r1.*); S |
| `items[8].widget.accept` | 609: $n = (1.645 \times 1.5/0.1)^2 = 24.675^2 \approx 608.9$ | correct | S; figures recomputed (r1.*) |
| `items[8].widget.wrong[0]` | slip no-square: {"value": 25, "tol": {"abs": 1}} | correct | recomputed from the mistake its feedback line names (r1.*) |
| `items[8].widget.wrong[1]` | slip two-sided: {"value": 865, "tol": {"abs": 2}} | correct | recomputed from the mistake its feedback line names (r1.*) |
| `items[8].feedback.correct` | $n = (1.645 \times 15)^2 \approx 609$ days. | correct | read against the option or slip value it answers; S |
| `items[8].feedback.generic` | Not quite right. Solve $0.1\sqrt n/1.5 = 1.645$ for $n$. | correct | read against the option or slip value it answers; S |
| `items[8].feedback.byKey.no-square` | That is $\sqrt n$. Square it to get $n$. | correct | read against the option or slip value it answers; S |
| `items[8].feedback.byKey.two-sided` | You used 1.96, the two-sided cut-off. This test is one-sided. | correct | read against the option or slip value it answers; S |
| `items[8].explain.text` | $z = \mu\sqrt n/\sigma$, so $z = 1.645$ needs $\sqrt n = 1.645 \times 1.5/0.1 = 24.675$. Squaring gives $n \a… | correct | S; figures recomputed (r1.*) |

## homework-1 (104 rows)

S = level 1 sources (Casella and Berger 8.1 to 8.3, 5.3); exact binomial tails.

| JSON path | claim | verdict | basis |
|---|---|---|---|
| `items[0].prose` | A trader wins 16 of 20 trades. Under $H_0: p = 0.5$ each of the $2^{20} = 1{,}048{,}576$ win-loss sequences i… | correct | S; figures recomputed (h1.*, mc.switch.sides) |
| `items[0].question` | What is the exact p-value? Give 4 decimal places. | correct | S; figures recomputed (h1.*, mc.switch.sides) |
| `items[0].widget.answer` | key 0.0059 tol {"abs": 0.0001} | correct | recomputed from the item (h1.*, mc.switch.sides); S |
| `items[0].widget.accept` | 0.0059: $(4845 + 1140 + 190 + 20 + 1)/2^{20} = 6196/1048576$ | correct | S; figures recomputed (h1.*, mc.switch.sides) |
| `items[0].widget.wrong[0]` | slip one-term: {"value": 0.0046, "tol": {"abs": 0.0001}} | correct | recomputed from the mistake its feedback line names (h1.*, mc.switch.sides) |
| `items[0].widget.wrong[1]` | slip two: {"value": 0.0118, "tol": {"abs": 0.0002}} | correct | recomputed from the mistake its feedback line names (h1.*, mc.switch.sides) |
| `items[0].feedback.correct` | $6{,}196/1{,}048{,}576 \approx 0.0059$. | correct | read against the option or slip value it answers; S |
| `items[0].feedback.generic` | Not quite right. Add $\binom{20}{k}$ for $k = 16$ to 20, then divide by $2^{20}$. | correct | read against the option or slip value it answers; S |
| `items[0].feedback.byKey.one-term` | That is $P(W = 16)$ alone. “At least as extreme” adds 17, 18, 19 and 20 wins. | correct | read against the option or slip value it answers; S |
| `items[0].feedback.byKey.two` | You doubled the tail. The alternative $p > 0.5$ is one-sided. | correct | read against the option or slip value it answers; S |
| `items[0].explain.text` | The counts are $\binom{20}{16} = 4845$, then 1140, 190, 20 and 1, which sum to 6196. Dividing by $2^{20}$ giv… | correct | S; figures recomputed (h1.*, mc.switch.sides) |
| `items[1].prose` | A strategy averaged 0.06% a day over 500 days. Its daily sd is known to be 0.9%. Test $H_0: \mu = 0$ two-side… | correct | S; figures recomputed (h1.*, mc.switch.sides) |
| `items[1].question` | What is the p-value? Give 3 decimal places. | correct | S; figures recomputed (h1.*, mc.switch.sides) |
| `items[1].widget.answer` | key 0.136 tol {"abs": 0.001} | correct | recomputed from the item (h1.*, mc.switch.sides); S |
| `items[1].widget.accept` | 0.136: $z = 0.06/(0.9/\sqrt{500}) = 1.491$, so $p = 2(1 - 0.9320)$ | correct | S; figures recomputed (h1.*, mc.switch.sides) |
| `items[1].widget.wrong[0]` | slip one-tail: {"value": 0.068, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (h1.*, mc.switch.sides) |
| `items[1].widget.wrong[1]` | slip sigma: {"value": 0.947, "tol": {"abs": 0.003}} | correct | recomputed from the mistake its feedback line names (h1.*, mc.switch.sides) |
| `items[1].feedback.correct` | $z = 1.491$ and $p = 0.136$: fail to reject. | correct | read against the option or slip value it answers; S |
| `items[1].feedback.generic` | Not quite right. Find $z$ with $\sigma/\sqrt{500}$, then double the tail. | correct | read against the option or slip value it answers; S |
| `items[1].feedback.byKey.one-tail` | That is one tail. The test is two-sided. | correct | read against the option or slip value it answers; S |
| `items[1].feedback.byKey.sigma` | You divided by $\sigma$, so $z = 0.067$ and $p$ came out near 0.95. Use the standard error $0.9/\sqrt{500}$. | correct | read against the option or slip value it answers; S |
| `items[1].explain.text` | The standard error is $0.9/\sqrt{500} \approx 0.0402\%$, so $z = 1.491$. The two-sided p-value is $2(1 - 0.93… | correct | S; figures recomputed (h1.*, mc.switch.sides) |
| `items[2].prose` | A signal is tested on $n$ independent days. Under $H_0: p = 0.5$ each day is right or wrong like a fair coin,… | correct | S; figures recomputed (h1.*, mc.switch.sides) |
| `items[2].question` | Write the $z$ statistic in terms of $x$ and $n$. | correct | S; figures recomputed (h1.*, mc.switch.sides) |
| `items[2].widget.answer` | key "2\\sqrt{n}\\left(x-0.5\\right)" tol null | correct | recomputed from the item (h1.*, mc.switch.sides); S |
| `items[2].widget.wrong[0]` | slip no-root: {"tex": "2n(x-0.5)"} | correct | recomputed from the mistake its feedback line names (h1.*, mc.switch.sides) |
| `items[2].widget.wrong[1]` | slip one-day: {"tex": "2(x-0.5)"} | correct | recomputed from the mistake its feedback line names (h1.*, mc.switch.sides) |
| `items[2].widget.wrong[2]` | slip sd-x: {"tex": "\\frac{x-0.5}{\\sqrt{x(1-x)/n}}"} | correct | recomputed from the mistake its feedback line names (h1.*, mc.switch.sides) |
| `items[2].feedback.correct` | $z = (x - 0.5)/(0.5/\sqrt n) = 2\sqrt n\,(x - 0.5)$. | correct | read against the option or slip value it answers; S |
| `items[2].feedback.generic` | Not quite right. Divide $x - 0.5$ by the standard error $0.5/\sqrt n$. | correct | read against the option or slip value it answers; S |
| `items[2].feedback.byKey.no-root` | You divided by $0.5/n$. The standard error shrinks with $\sqrt n$. | correct | read against the option or slip value it answers; S |
| `items[2].feedback.byKey.one-day` | You divided by 0.5, the sd of one day. Divide by $0.5/\sqrt n$. | correct | read against the option or slip value it answers; S |
| `items[2].feedback.byKey.sd-x` | You built the standard error from the observed $x$. Under $H_0$ it uses $p = 0.5$. | correct | read against the option or slip value it answers; S |
| `items[2].explain.text` | Under $H_0$ the daily hit has sd $\sqrt{0.5 \times 0.5} = 0.5$, so the hit rate has standard error $0.5/\sqrt… | correct | S; figures recomputed (h1.*, mc.switch.sides) |
| `items[3].prose` | A strategy has true daily edge $\mu > 0$ and known sd $\sigma$. We ask how many days $n$ make an average equa… | correct | S; figures recomputed (h1.*, mc.switch.sides) |
| `items[3].question` | Put the lines of the derivation in order. | correct | S; figures recomputed (h1.*, mc.switch.sides) |
| `items[3].widget.answer` | key ["d1", "d2", "d3", "d4", "d5"] | correct | recomputed from the item (h1.*, mc.switch.sides); S |
| `items[3].widget.lines[0].text` | Set $\bar x = \mu$, the true edge, and test against $\mu_0 = 0$ | correct | S; figures recomputed (h1.*, mc.switch.sides) |
| `items[3].widget.lines[1].text` | $z = \dfrac{\mu - 0}{\sigma/\sqrt n} = \dfrac{\mu\sqrt n}{\sigma}$, multiplying top and bottom by $\sqrt n$ | correct | S; figures recomputed (h1.*, mc.switch.sides) |
| `items[3].widget.lines[2].text` | $z \ge 1.96$ means $\sqrt n \ge 1.96\,\sigma/\mu$, multiplying both sides by $\sigma/\mu > 0$ | correct | S; figures recomputed (h1.*, mc.switch.sides) |
| `items[3].widget.lines[3].text` | Both sides are positive, so squaring keeps the order: $n \ge (1.96\,\sigma/\mu)^2$ | correct | S; figures recomputed (h1.*, mc.switch.sides) |
| `items[3].widget.lines[4].text` | With $\mu = 0.05\%$ and $\sigma = 1\%$: $n \ge 39.2^2 \approx 1{,}537$ days | correct | S; figures recomputed (h1.*, mc.switch.sides) |
| `items[3].feedback.correct` | About 1,537 days, or six years of trading. | correct | read against the option or slip value it answers; S |
| `items[3].feedback.generic` | Not quite right. Write $z$ first, then solve the inequality for $\sqrt n$, then for $n$. | correct | read against the option or slip value it answers; S |
| `items[3].feedback.byKey.d3` | You solved for $\sqrt n$ before writing $z$ in terms of $n$. | correct | read against the option or slip value it answers; S |
| `items[3].feedback.byKey.d4` | Squaring comes after $\sqrt n$ is on its own. | correct | read against the option or slip value it answers; S |
| `items[3].explain.text` | Evidence grows like $\sqrt n$, so the days needed grow like the square of $\sigma/\mu$. A 0.05% edge in 1% no… | correct | S; figures recomputed (h1.*, mc.switch.sides) |
| `items[4].prose` | A new fund’s six monthly returns, in per cent: 2.1, −0.8, 3.4, 1.2, 0.5, 2.6. Test $H_0: \mu = 0$ with a $t$ … | correct | S; figures recomputed (h1.*, mc.switch.sides) |
| `items[4].canvas.state.values` | drawn values {"m1": 2.1, "m2": -0.8, "m3": 3.4, "m4": 1.2, "m5": 0.5, "m6": 2.6} | correct | figures recomputed (h1.*, mc.switch.sides); labels read against the canvas state |
| `items[4].question` | What is $t$? Give 2 decimal places. | correct | S; figures recomputed (h1.*, mc.switch.sides) |
| `items[4].widget.answer` | key 2.42 tol {"abs": 0.01} | correct | recomputed from the item (h1.*, mc.switch.sides); S |
| `items[4].widget.accept` | 2.42: $\bar x = 1.5$, $s = 1.521$, $t = 1.5/(1.521/\sqrt 6)$ | correct | S; figures recomputed (h1.*, mc.switch.sides) |
| `items[4].widget.wrong[0]` | slip pop-sd: {"value": 2.65, "tol": {"abs": 0.02}} | correct | recomputed from the mistake its feedback line names (h1.*, mc.switch.sides) |
| `items[4].widget.wrong[1]` | slip no-root: {"value": 0.99, "tol": {"abs": 0.01}} | correct | recomputed from the mistake its feedback line names (h1.*, mc.switch.sides) |
| `items[4].feedback.correct` | $t \approx 2.42$, below 2.571: fail to reject. | correct | read against the option or slip value it answers; S |
| `items[4].feedback.generic` | Not quite right. Find $\bar x$, then $s$ with $n - 1$ in the denominator, then $t$. | correct | read against the option or slip value it answers; S |
| `items[4].feedback.byKey.pop-sd` | You divided the squared deviations by $n = 6$. The sample sd divides by $n - 1 = 5$. | correct | read against the option or slip value it answers; S |
| `items[4].feedback.byKey.no-root` | You divided by $s$. The standard error is $s/\sqrt 6$. | correct | read against the option or slip value it answers; S |
| `items[4].explain.text` | The mean is $9/6 = 1.5\%$. The squared deviations sum to 11.56, so $s = \sqrt{11.56/5} \approx 1.521\%$ and $… | correct | S; figures recomputed (h1.*, mc.switch.sides) |
| `items[5].prose` | Write an exact test for a win count under $H_0: p = 0.5$. “Greater” is $P(W \ge k)$ and “less” is $P(W \le k)… | correct | S; figures recomputed (h1.*, mc.switch.sides) |
| `items[5].question` | Complete `binomial_p_value(k, n, alternative)` with `math.comb`. | correct | S; figures recomputed (h1.*, mc.switch.sides) |
| `items[5].widget.solution` | model solution: binomial_p_value(k, n, alternative): | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `items[5].widget.starter` | starter leaves the body open and fails the tests | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `items[5].widget.tests[0]` | binomial_p_value(14, 20, 'greater') -> 0.057659149169921875 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `items[5].widget.tests[1]` | binomial_p_value(14, 20, 'two-sided') -> 0.11531829833984375 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `items[5].widget.tests[2]` | binomial_p_value(6, 20, 'two-sided') -> 0.11531829833984375 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `items[5].widget.tests[3]` | binomial_p_value(10, 20, 'two-sided') -> 1.0 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `items[5].widget.tests[4]` | binomial_p_value(6, 20, 'less') -> 0.057659149169921875 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `items[5].widget.tests[5]` | binomial_p_value(58, 100, 'greater') -> 0.06660530960360667 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `items[5].widget.tests[6]` | binomial_p_value(20, 20, 'greater') -> 9.5367431640625e-07 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `items[5].widget.tests[7]` | binomial_p_value(3, 10, 'two-sided') -> 0.34375 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `items[5].widget.tests[8]` | binomial_p_value(0, 5, 'less') -> 0.03125 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `items[5].widget.examples[0]` | binomial_p_value(14, 20, 'greater') -> 0.057659149169921875 (equal) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `items[5].widget.how` | Check runs 9 hidden tests. Each answer is accepted when `math.isclose(actual, expected, rel_tol=1e-9)`. This … | correct | S; figures recomputed (h1.*, mc.switch.sides) |
| `items[5].feedback.correct` | Exact tails, doubled and capped for two-sided. | correct | read against the option or slip value it answers; S |
| `items[5].feedback.generic` | Some tests failed. Check 10 wins in 20, two-sided: the answer is exactly 1. | correct | read against the option or slip value it answers; S |
| `items[5].feedback.byKey.test-4` | For 10 wins in 20, both tails are 0.588, so doubling gives 1.176. Cap the answer at 1. | correct | read against the option or slip value it answers; S |
| `items[5].feedback.byKey.test-3` | For 6 wins, two-sided, the smaller tail is the lower one. Double $P(W \le 6)$. | correct | read against the option or slip value it answers; S |
| `items[5].feedback.byKey.error` | Your code stopped with an error. Replace `...` with a body that returns a number. | correct | read against the option or slip value it answers; S |
| `items[5].explain.text` | Each tail is a sum of $\binom{n}{j}/2^n$. Two-sided doubles the smaller tail, so 6 and 14 wins both give 0.11… | correct | S; figures recomputed (h1.*, mc.switch.sides) |
| `items[6].prose` | An analyst planned a two-sided test of a factor’s premium and got $p = 0.08$. She then notes that the premium… | correct | S; figures recomputed (h1.*, mc.switch.sides) |
| `items[6].question` | What is wrong with her report? | correct | S; figures recomputed (h1.*, mc.switch.sides) |
| `items[6].widget.options[0].text` | KEY The alternative must be fixed before seeing the data; switching after the fact halves $p$ unfairly | correct | recomputed from the item (h1.*, mc.switch.sides); S |
| `items[6].widget.options[1].text` | option Nothing: a positive premium makes the one-sided test the right one | correct | recomputed from the mistake its feedback line names (h1.*, mc.switch.sides) |
| `items[6].widget.options[1].why` | You let the data choose the side. Then a premium of either sign could be reported at half its two-sided $p$. | correct | read against the option or slip value it answers; S |
| `items[6].widget.options[2].text` | option The one-sided p-value should be 0.16, not 0.04 | correct | recomputed from the mistake its feedback line names (h1.*, mc.switch.sides) |
| `items[6].widget.options[2].why` | You doubled instead of halving. The upper tail alone is half the two-sided value. | correct | read against the option or slip value it answers; S |
| `items[6].widget.options[3].text` | option She should have raised $\alpha$ to 0.10 instead | correct | recomputed from the mistake its feedback line names (h1.*, mc.switch.sides) |
| `items[6].widget.options[3].why` | Moving the level after the data is the same mistake in another form. | correct | read against the option or slip value it answers; S |
| `items[6].feedback.correct` | Choose the side before the data, or the 5% level is a fiction. | correct | read against the option or slip value it answers; S |
| `items[6].feedback.generic` | Not quite right. Ask when the alternative was chosen. | correct | read against the option or slip value it answers; S |
| `items[6].explain.text` | If the side is picked after seeing the sign, a result of either sign gets the halved p-value. Her real chance… | correct | S; figures recomputed (h1.*, mc.switch.sides) |
| `items[7].prompt` | A manager shows 24 months of returns: mean 1.1% a month, sample sd 3.0%. She claims a positive true mean. You… | correct | S; figures recomputed (h1.*, mc.switch.sides) |
| `items[7].model` | **1. Hypotheses.** $H_0: \mu = 0$ (no skill) and $H_1: \mu > 0$ (her claim). The null must fix one value so t… | imprecise | finding 5: a null may be a range (Casella and Berger Definition 8.1.3 and Example 8.3.3, H0: theta <= theta0); the test is sized at its boundary |
| `items[7].rubric[0].text` | (1) States $H_0: \mu = 0$ and $H_1: \mu > 0$. | correct | S; figures recomputed (h1.*, mc.switch.sides) |
| `items[7].rubric[1].text` | (1) Explains that the null fixes one value and the claim goes in $H_1$ because a test can only reject $H_0$. | imprecise | finding 5: a null may be a range (Casella and Berger Definition 8.1.3 and Example 8.3.3, H0: theta <= theta0); the test is sized at its boundary |
| `items[7].rubric[2].text` | (1) Uses the standard error $s/\sqrt n$ and gets $t \approx 1.796$. | correct | S; figures recomputed (h1.*, mc.switch.sides) |
| `items[7].rubric[3].text` | (1) Gives 23 degrees of freedom and uses the $t$ distribution because $\sigma$ is estimated. | correct | S; figures recomputed (h1.*, mc.switch.sides) |
| `items[7].rubric[4].text` | (1) Gives $p = 0.0428$, one-sided. | correct | S; figures recomputed (h1.*, mc.switch.sides) |
| `items[7].rubric[5].text` | (1) Reads $p$ as a chance of data this extreme given $H_0$, not a chance of $H_0$. | correct | S; figures recomputed (h1.*, mc.switch.sides) |
| `items[7].rubric[6].text` | (1) Rejects $H_0$ at 5%, phrased as evidence against $H_0$ rather than proof of skill. | correct | S; figures recomputed (h1.*, mc.switch.sides) |
| `items[7].rubric[7].text` | (1) Gives the two-sided $p = 0.0856$, fails to reject, and says the side is fixed in advance. | correct | S; figures recomputed (h1.*, mc.switch.sides) |
| `items[7].rubric[8].text` | (1) Gives the $z$ test $p = 0.0362$ and explains the difference by the heavier tails of $t$. | correct | S; figures recomputed (h1.*, mc.switch.sides) |
| `items[7].rubric[9].text` | (1) Shows $t = \mathrm{SR}\sqrt T$ with $\mathrm{SR} \approx 1.27$ and $T = 2$. | correct | S; figures recomputed (h1.*, mc.switch.sides) |

## problems-1 (198 rows)

S = level 1 sources (Casella and Berger 8.1 to 8.3, 5.3).

| JSON path | claim | verdict | basis |
|---|---|---|---|
| `items[0].prose` | A cereal maker fills boxes labelled 750 g. Its filling machine has a known sd of 18 g a box. A trading-standa… | correct | S; figures recomputed (p1.*) |
| `items[0].parts[0].question` | Which pair of hypotheses fits the officer's test? | correct | S; figures recomputed (p1.*) |
| `items[0].parts[0].widget.options[0].text` | KEY $H_0: \mu = 750$ and $H_1: \mu < 750$ | correct | recomputed from the item (p1.*); S |
| `items[0].parts[0].widget.options[1].text` | option $H_0: \mu = 743.1$ and $H_1: \mu < 743.1$ | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[0].parts[0].widget.options[1].why` | 743.1 g is the sample's mean. The null names the value the boxes should have, the label's 750 g. | correct | read against the option or slip value it answers; S |
| `items[0].parts[0].widget.options[2].text` | option $H_0: \mu < 750$ and $H_1: \mu = 750$ | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[0].parts[0].widget.options[2].why` | This pair is the wrong way round. The test asks how odd 743.1 g would be if $\mu$ were exactly 750, so $\mu =… | correct | read against the option or slip value it answers; S |
| `items[0].parts[0].widget.options[3].text` | option $H_0: \mu = 750$ and $H_1: \mu \ne 750$ | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[0].parts[0].widget.options[3].why` | The officer suspects underfilling only. That names a direction, so the alternative is one-sided. | correct | read against the option or slip value it answers; S |
| `items[0].parts[0].feedback.correct` | The null is the label's mean, 750 g, and the suspicion of underfilling is the one-sided alternative $\mu < 75… | correct | read against the option or slip value it answers; S |
| `items[0].parts[0].feedback.generic` | Not quite. Put the label's value in $H_0$ and the officer's suspicion in $H_1$. | correct | read against the option or slip value it answers; S |
| `items[0].parts[0].feedback.byKey.sample-null` | 743.1 g is the sample's mean. The null names the value the boxes should have, the label's 750 g. | correct | read against the option or slip value it answers; S |
| `items[0].parts[0].feedback.byKey.swapped` | This pair is the wrong way round. The test asks how odd 743.1 g would be if $\mu$ were exactly 750, so $\mu =… | correct | read against the option or slip value it answers; S |
| `items[0].parts[0].feedback.byKey.two-sided` | The officer suspects underfilling only. That names a direction, so the alternative is one-sided. | correct | read against the option or slip value it answers; S |
| `items[0].parts[0].explain.text` | A null fixes one value, here the label's 750 g. Underfilling is a direction, so $H_1: \mu < 750$. | imprecise | finding 5: a null may be a range (Casella and Berger Definition 8.1.3 and Example 8.3.3, H0: theta <= theta0); the test is sized at its boundary |
| `items[0].parts[1].question` | What is the standard error of the mean of the 36 boxes, in grams? | correct | S; figures recomputed (p1.*) |
| `items[0].parts[1].widget.answer` | key 3 tol {"abs": 0} | correct | recomputed from the item (p1.*); S |
| `items[0].parts[1].widget.wrong[0]` | slip over-n: {"value": 0.5, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[0].parts[1].widget.wrong[1]` | slip variance: {"value": 9, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[0].parts[1].feedback.correct` | $\tfrac{18}{\sqrt{36}} = \tfrac{18}{6} = 3$ g. | correct | read against the option or slip value it answers; S |
| `items[0].parts[1].feedback.generic` | Not quite. The mean of $n$ boxes has standard error $\tfrac{\sigma}{\sqrt n}$. | correct | read against the option or slip value it answers; S |
| `items[0].parts[1].feedback.byKey.over-n` | You divided by 36. The standard error divides by $\sqrt{36} = 6$. | correct | read against the option or slip value it answers; S |
| `items[0].parts[1].feedback.byKey.variance` | That is $\tfrac{18^2}{36}$, the variance of the mean. The standard error is its square root. | correct | read against the option or slip value it answers; S |
| `items[0].parts[1].explain.text` | Averaging 36 boxes shrinks the spread by $\sqrt{36} = 6$, so the mean's standard error is $\tfrac{18}{6} = 3$… | correct | S; figures recomputed (p1.*) |
| `items[0].parts[2].question` | Using the standard error of 3 g from part 2, what is the $z$ statistic? Give a decimal. | correct | S; figures recomputed (p1.*) |
| `items[0].parts[2].widget.answer` | key -2.3 tol {"abs": 0.005} | correct | recomputed from the item (p1.*); S |
| `items[0].parts[2].widget.wrong[0]` | slip sign: {"value": 2.3, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[0].parts[2].widget.wrong[1]` | slip over-sd: {"value": -0.383, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[0].parts[2].widget.wrong[2]` | slip carried: {"value": -13.8, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[0].parts[2].feedback.correct` | $z = \tfrac{743.1 - 750}{3} = \tfrac{-6.9}{3} = -2.3$. | correct | read against the option or slip value it answers; S |
| `items[0].parts[2].feedback.generic` | Not quite. Subtract the null mean from the sample mean, then divide by the standard error. | correct | read against the option or slip value it answers; S |
| `items[0].parts[2].feedback.byKey.sign` | You took 750 minus 743.1. The statistic is the sample mean minus the null mean, so it is negative here. | correct | read against the option or slip value it answers; S |
| `items[0].parts[2].feedback.byKey.over-sd` | You divided by the sd of one box, 18 g. The mean of 36 boxes has standard error 3 g. | correct | read against the option or slip value it answers; S |
| `items[0].parts[2].feedback.byKey.carried` | You used a standard error of 0.5 g, from dividing by 36. With 3 g, $z = -2.3$. | correct | read against the option or slip value it answers; S |
| `items[0].parts[2].explain.text` | The mean sits 6.9 g below the label, and one standard error is 3 g. So $z = -2.3$: the mean is 2.3 standard e… | correct | S; figures recomputed (p1.*) |
| `items[0].parts[3].question` | Using $z = -2.3$ from part 3 and the alternative from part 1, what is the p-value? You are told $\Phi(2.3) = … | correct | S; figures recomputed (p1.*) |
| `items[0].parts[3].widget.answer` | key 0.0107 tol {"abs": 5e-05} | correct | recomputed from the item (p1.*); S |
| `items[0].parts[3].widget.wrong[0]` | slip upper-tail: {"value": 0.9893, "tol": {"abs": 5e-05}} | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[0].parts[3].widget.wrong[1]` | slip two-sided: {"value": 0.0214, "tol": {"abs": 5e-05}} | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[0].parts[3].feedback.correct` | $p = P(Z \le -2.3) = 1 - \Phi(2.3) = 1 - 0.9893 = 0.0107$. | correct | read against the option or slip value it answers; S |
| `items[0].parts[3].feedback.generic` | Not quite. With $H_1: \mu < 750$, the p-value is the area below the observed $z$. | correct | read against the option or slip value it answers; S |
| `items[0].parts[3].feedback.byKey.upper-tail` | That is $P(Z \le 2.3)$, which a reversed subtraction in part 3 also gives. With $H_1: \mu < 750$ the p-value … | correct | read against the option or slip value it answers; S |
| `items[0].parts[3].feedback.byKey.two-sided` | You doubled the tail. The officer's alternative is one-sided, so only the lower tail counts. | correct | read against the option or slip value it answers; S |
| `items[0].parts[3].explain.text` | The curve is symmetric, so the tail below $-2.3$ equals the tail above 2.3: $1 - 0.9893 = 0.0107$. Luck alone… | correct | S; figures recomputed (p1.*) |
| `items[0].parts[4].question` | Using $p = 0.0107$ from part 4, what should the officer conclude at her planned level $\alpha = 0.01$? | correct | S; figures recomputed (p1.*) |
| `items[0].parts[4].widget.options[0].text` | KEY Fail to reject $H_0$: 0.0107 is above 0.01, though the boxes may still be underfilled | correct | recomputed from the item (p1.*); S |
| `items[0].parts[4].widget.options[1].text` | option Reject $H_0$, because 0.0107 is below 0.05 | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[0].parts[4].widget.options[1].why` | The plan fixed $\alpha = 0.01$ before the weighing. Moving to 0.05 after seeing p breaks the plan. | correct | read against the option or slip value it answers; S |
| `items[0].parts[4].widget.options[2].text` | option Accept $H_0$: the boxes hold 750 g on average | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[0].parts[4].widget.options[2].why` | Failing to reject is not proof. A test cannot show that $H_0$ is true. | correct | read against the option or slip value it answers; S |
| `items[0].parts[4].widget.options[3].text` | option Reject $H_0$: there is only a 1.07% chance that the boxes are filled correctly | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[0].parts[4].widget.options[3].why` | A p-value assumes $H_0$ is true. It is not the chance that $H_0$ is true, and here it does not pass the level. | correct | read against the option or slip value it answers; S |
| `items[0].parts[4].feedback.correct` | $0.0107 > 0.01$, so the planned test does not reject. The mean is low, but not low enough for her strict leve… | correct | read against the option or slip value it answers; S |
| `items[0].parts[4].feedback.generic` | Not quite. Compare p with the level fixed before the data, 0.01. | correct | read against the option or slip value it answers; S |
| `items[0].parts[4].feedback.byKey.switch-level` | The plan fixed $\alpha = 0.01$ before the weighing. Moving to 0.05 after seeing p breaks the plan. | correct | read against the option or slip value it answers; S |
| `items[0].parts[4].feedback.byKey.accept` | Failing to reject is not proof. A test cannot show that $H_0$ is true. | correct | read against the option or slip value it answers; S |
| `items[0].parts[4].feedback.byKey.chance-null` | A p-value assumes $H_0$ is true. It is not the chance that $H_0$ is true, and here it does not pass the level. | correct | read against the option or slip value it answers; S |
| `items[0].parts[4].explain.text` | The rule is to reject when $p \le \alpha$. Here 0.0107 is just above 0.01, so she fails to reject. That does … | correct | S; figures recomputed (p1.*) |
| `items[1].prose` | A phone maker advertises 19.5 hours of video on one charge. A reviewer plays video on 8 phones until each run… | correct | S; figures recomputed (p1.*) |
| `items[1].parts[0].question` | What is the sample mean $\bar x$, in hours? | correct | S; figures recomputed (p1.*) |
| `items[1].parts[0].widget.answer` | key 18 tol {"abs": 0} | correct | recomputed from the item (p1.*); S |
| `items[1].parts[0].widget.wrong[0]` | slip n-minus-one: {"value": 20.571, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[1].parts[0].feedback.correct` | The total is 144 hours, and $\tfrac{144}{8} = 18$. | correct | read against the option or slip value it answers; S |
| `items[1].parts[0].feedback.generic` | Not quite. Add the 8 lives and divide by 8. | correct | read against the option or slip value it answers; S |
| `items[1].parts[0].feedback.byKey.n-minus-one` | You divided the total, 144, by 7. The mean divides by the count, 8. | correct | read against the option or slip value it answers; S |
| `items[1].parts[0].explain.text` | $15 + 19 + 20 + 17 + 18 + 16 + 21 + 18 = 144$, so $\bar x = 18$ hours. | correct | S; figures recomputed (p1.*) |
| `items[1].parts[1].question` | Using $\bar x = 18$ from part 1, what is the sample sd $s$, dividing by $n - 1$? | correct | S; figures recomputed (p1.*) |
| `items[1].parts[1].widget.answer` | key 2 tol {"abs": 0} | correct | recomputed from the item (p1.*); S |
| `items[1].parts[1].widget.wrong[0]` | slip divide-by-n: {"value": 1.871, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[1].parts[1].widget.wrong[1]` | slip variance: {"value": 4, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[1].parts[1].widget.wrong[2]` | slip carried: {"value": 3.399, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[1].parts[1].feedback.correct` | The deviations from 18 are $-3, 1, 2, -1, 0, -2, 3$ and 0. Their squares sum to 28, so $s^2 = \tfrac{28}{7} =… | correct | read against the option or slip value it answers; S |
| `items[1].parts[1].feedback.generic` | Not quite. The eight squared deviations from 18 add to 28. Divide by 7, then take the root. | correct | read against the option or slip value it answers; S |
| `items[1].parts[1].feedback.byKey.divide-by-n` | You divided 28 by 8. The sample sd divides by $n - 1 = 7$, because $\bar x$ was estimated from the same data. | correct | read against the option or slip value it answers; S |
| `items[1].parts[1].feedback.byKey.variance` | That is $s^2$. The sd is its square root. | correct | read against the option or slip value it answers; S |
| `items[1].parts[1].feedback.byKey.carried` | You measured the deviations from 20.571, the mean found by dividing by 7. From $\bar x = 18$ the squares sum … | correct | read against the option or slip value it answers; S |
| `items[1].parts[1].explain.text` | Dividing by $n - 1 = 7$ allows for measuring spread about $\bar x$, which was fitted to the same data. So $s … | correct | S; figures recomputed (p1.*) |
| `items[1].parts[2].question` | Using $\bar x = 18$ and $s = 2$, what is the $t$ statistic for $H_0: \mu = 19.5$? Give 3 decimal places. | correct | S; figures recomputed (p1.*) |
| `items[1].parts[2].widget.answer` | key -2.1213 tol {"abs": 0.001} | correct | recomputed from the item (p1.*); S |
| `items[1].parts[2].widget.wrong[0]` | slip root-seven: {"value": -1.984, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[1].parts[2].widget.wrong[1]` | slip over-s: {"value": -0.75, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[1].parts[2].widget.wrong[2]` | slip sign: {"value": 2.1213, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[1].parts[2].widget.wrong[3]` | slip carried: {"value": -2.2678, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[1].parts[2].feedback.correct` | The standard error is $\tfrac{2}{\sqrt 8} \approx 0.7071$ hours, so $t = \tfrac{18 - 19.5}{0.7071} \approx -2… | correct | read against the option or slip value it answers; S |
| `items[1].parts[2].feedback.generic` | Not quite. Divide $\bar x - 19.5$ by $\tfrac{s}{\sqrt n}$. | correct | read against the option or slip value it answers; S |
| `items[1].parts[2].feedback.byKey.root-seven` | You divided $s$ by $\sqrt 7$. The 7 only picks which $t$ curve to read. The standard error is $\tfrac{2}{\sqr… | correct | read against the option or slip value it answers; S |
| `items[1].parts[2].feedback.byKey.over-s` | You divided by $s$ itself. Averaging 8 phones shrinks the spread, so divide by $\tfrac{s}{\sqrt 8}$. | correct | read against the option or slip value it answers; S |
| `items[1].parts[2].feedback.byKey.sign` | You took 19.5 minus 18. The statistic is the sample mean minus the null value, so it is negative here. | correct | read against the option or slip value it answers; S |
| `items[1].parts[2].feedback.byKey.carried` | You used $s = 1.871$, from dividing by 8. With $s = 2$ the statistic is $-2.121$. | correct | read against the option or slip value it answers; S |
| `items[1].parts[2].explain.text` | $t = \tfrac{-1.5}{2/\sqrt 8} = -0.75\sqrt 8 \approx -2.121$. It follows the $t$ distribution with $8 - 1 = 7$… | correct | S; figures recomputed (p1.*) |
| `items[1].parts[3].question` | Using $t = -2.121$ from part 3, which conclusion is right at 5%? One-sided 5% cut-offs are 1.645 for the norm… | correct | S; figures recomputed (p1.*) |
| `items[1].parts[3].widget.options[0].text` | KEY Reject $H_0$: $-2.121$ is below $-1.895$, the one-sided cut-off of $t_7$ | correct | recomputed from the item (p1.*); S |
| `items[1].parts[3].widget.options[1].text` | option Fail to reject $H_0$: $\|t\| = 2.121$ is below 2.365 | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[1].parts[3].widget.options[1].why` | She suspects a mean below the advert, which names a direction, so the test is one-sided. 2.365 splits the 5% … | correct | read against the option or slip value it answers; S |
| `items[1].parts[3].widget.options[2].text` | option Reject $H_0$, because $-2.121$ is below $-1.645$, the normal cut-off | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[1].parts[3].widget.options[2].why` | The decision is right but the reason is not. With $\sigma$ estimated from 8 phones, $t$ follows $t_7$, whose … | correct | read against the option or slip value it answers; S |
| `items[1].parts[3].widget.options[3].text` | option Reject $H_0$: the phones' true mean is 18 hours | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[1].parts[3].widget.options[3].why` | Rejecting says that 19.5 hours is hard to square with the data. It does not pin the true mean at the sample's… | correct | read against the option or slip value it answers; S |
| `items[1].parts[3].feedback.correct` | With 7 degrees of freedom the one-sided cut-off is 1.895, and $-2.121 < -1.895$. The 8 phones reject the adve… | correct | read against the option or slip value it answers; S |
| `items[1].parts[3].feedback.generic` | Not quite. Take the side from her suspicion, and the curve from how the sd was found. | correct | read against the option or slip value it answers; S |
| `items[1].parts[3].feedback.byKey.two-sided` | She suspects a mean below the advert, which names a direction, so the test is one-sided. 2.365 splits the 5% … | correct | read against the option or slip value it answers; S |
| `items[1].parts[3].feedback.byKey.normal` | The decision is right but the reason is not. With $\sigma$ estimated from 8 phones, $t$ follows $t_7$, whose … | correct | read against the option or slip value it answers; S |
| `items[1].parts[3].feedback.byKey.pins-mean` | Rejecting says that 19.5 hours is hard to square with the data. It does not pin the true mean at the sample's… | correct | read against the option or slip value it answers; S |
| `items[1].parts[3].explain.text` | Her suspicion names a direction, so the test is one-sided, and an sd estimated from 8 phones gives $t_7$. Its… | correct | S; figures recomputed (p1.*) |
| `items[1].parts[4].question` | Other adverts could be tested with the same 8 phones. Use the standard error 0.7071 hours from part 3 and the… | correct | S; figures recomputed (p1.*) |
| `items[1].parts[4].widget.answer` | key 19.34 tol {"abs": 0.005} | correct | recomputed from the item (p1.*); S |
| `items[1].parts[4].widget.wrong[0]` | slip normal: {"value": 19.16, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[1].parts[4].widget.wrong[1]` | slip two-sided: {"value": 19.67, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[1].parts[4].widget.wrong[2]` | slip wrong-side: {"value": 16.66, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[1].parts[4].widget.wrong[3]` | slip sd-not-se: {"value": 21.79, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[1].parts[4].feedback.correct` | Rejection needs $\tfrac{18 - \mu_0}{0.7071} \le -1.895$, so $\mu_0 \ge 18 + 1.895 \times 0.7071 = 19.34$ hour… | correct | read against the option or slip value it answers; S |
| `items[1].parts[4].feedback.generic` | Not quite. Find the advertised mean that puts $t$ exactly at $-1.895$. | correct | read against the option or slip value it answers; S |
| `items[1].parts[4].feedback.byKey.normal` | You used the normal cut-off 1.645. With $s$ estimated from 8 phones, the cut-off is 1.895. | correct | read against the option or slip value it answers; S |
| `items[1].parts[4].feedback.byKey.two-sided` | You used 2.365, the two-sided cut-off. Her test is one-sided, so it uses 1.895. | correct | read against the option or slip value it answers; S |
| `items[1].parts[4].feedback.byKey.wrong-side` | You subtracted. An advert is rejected when it sits far above the sample mean of 18, so add $1.895 \times 0.70… | correct | read against the option or slip value it answers; S |
| `items[1].parts[4].feedback.byKey.sd-not-se` | You multiplied the cut-off by $s = 2$. The test measures the gap in standard errors, 0.7071 hours. | correct | read against the option or slip value it answers; S |
| `items[1].parts[4].explain.text` | Any advert of 19.34 hours or more is rejected at 5%, and any below it is not. The real advert of 19.5 hours s… | correct | S; figures recomputed (p1.*) |
| `items[2].prose` | A wine taster says she can pick the dearer of two wines blind. In each of 12 trials she tastes a pair in rand… | correct | S; figures recomputed (p1.*) |
| `items[2].parts[0].question` | Under $H_0$, what is $P(W \ge 11)$? Give 4 decimal places. | correct | S; figures recomputed (p1.*) |
| `items[2].parts[0].widget.answer` | key 0.0032 tol {"abs": 5e-05} | correct | recomputed from the item (p1.*); S |
| `items[2].parts[0].widget.wrong[0]` | slip eleven-only: {"value": 0.0029, "tol": {"abs": 5e-05}} | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[2].parts[0].widget.wrong[1]` | slip twelve-only: {"value": 0.0002, "tol": {"abs": 5e-05}} | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[2].parts[0].feedback.correct` | There are $\binom{12}{11} = 12$ sequences with 11 right and 1 with 12 right, so $P(W \ge 11) = \tfrac{13}{409… | correct | read against the option or slip value it answers; S |
| `items[2].parts[0].feedback.generic` | Not quite. Count the sequences with 11 right and with 12 right, then divide by 4096. | correct | read against the option or slip value it answers; S |
| `items[2].parts[0].feedback.byKey.eleven-only` | You counted 11 right only. 12 of 12 is at least as extreme, so add its one sequence. | correct | read against the option or slip value it answers; S |
| `items[2].parts[0].feedback.byKey.twelve-only` | That is 12 of 12 alone. Add the $\binom{12}{11} = 12$ sequences with 11 right. | correct | read against the option or slip value it answers; S |
| `items[2].parts[0].explain.text` | Choosing the single trial she misses gives 12 sequences, and one sequence has every trial right. So 13 of the… | correct | S; figures recomputed (p1.*) |
| `items[2].parts[1].question` | Using the 13 sequences from part 1, what is $P(W \ge 10)$? There are $\binom{12}{10} = 66$ sequences with exa… | correct | S; figures recomputed (p1.*) |
| `items[2].parts[1].widget.answer` | key 0.0193 tol {"abs": 5e-05} | correct | recomputed from the item (p1.*); S |
| `items[2].parts[1].widget.wrong[0]` | slip exactly-ten: {"value": 0.0161, "tol": {"abs": 5e-05}} | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[2].parts[1].widget.wrong[1]` | slip carried: {"value": 0.019, "tol": {"abs": 5e-05}} | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[2].parts[1].feedback.correct` | $\tfrac{66 + 13}{4096} = \tfrac{79}{4096} \approx 0.0193$. | correct | read against the option or slip value it answers; S |
| `items[2].parts[1].feedback.generic` | Not quite. Add the 66 sequences with exactly 10 right to the 13 from part 1. | correct | read against the option or slip value it answers; S |
| `items[2].parts[1].feedback.byKey.exactly-ten` | That is $P(W = 10)$ alone. At least 10 right also takes the 13 sequences with 11 or 12 right. | correct | read against the option or slip value it answers; S |
| `items[2].parts[1].feedback.byKey.carried` | That is $\tfrac{78}{4096}$: 66 added to 12, leaving out 12 of 12, or the right answer cut to 3 places. With a… | correct | read against the option or slip value it answers; S |
| `items[2].parts[1].explain.text` | With the 13 from part 1 there are 79 sequences with 10 or more right. So if she gets 10 right, the p-value is… | correct | S; figures recomputed (p1.*) |
| `items[2].parts[2].question` | Using $P(W \ge 10) = 0.0193$ from part 2, what is $P(W \ge 9)$? There are $\binom{12}{9} = 220$ sequences wit… | correct | S; figures recomputed (p1.*) |
| `items[2].parts[2].widget.answer` | key 0.073 tol {"abs": 5e-05} | correct | recomputed from the item (p1.*); S |
| `items[2].parts[2].widget.wrong[0]` | slip exactly-nine: {"value": 0.0537, "tol": {"abs": 5e-05}} | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[2].parts[2].widget.wrong[1]` | slip carried: {"value": 0.0698, "tol": {"abs": 5e-05}} | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[2].parts[2].feedback.correct` | $\tfrac{220}{4096} \approx 0.0537$, and $0.0193 + 0.0537 = 0.0730$. | correct | read against the option or slip value it answers; S |
| `items[2].parts[2].feedback.generic` | Not quite. Add the chance of exactly 9 right to part 2's answer. | correct | read against the option or slip value it answers; S |
| `items[2].parts[2].feedback.byKey.exactly-nine` | That is $P(W = 9)$ alone. Add $P(W \ge 10) = 0.0193$ from part 2. | correct | read against the option or slip value it answers; S |
| `items[2].parts[2].feedback.byKey.carried` | You added $P(W = 10) = 0.0161$ only. With 11 and 12 right included, $P(W \ge 10) = 0.0193$, which gives 0.073… | correct | read against the option or slip value it answers; S |
| `items[2].parts[2].explain.text` | $\tfrac{299}{4096} \approx 0.0730$. If she gets 9 right, guessing alone matches or beats that about 7 times i… | correct | S; figures recomputed (p1.*) |
| `items[2].parts[3].question` | Part 2 gave $P(W \ge 10) = 0.0193$ and part 3 gave $P(W \ge 9) = 0.0730$. What is the smallest number right t… | correct | S; figures recomputed (p1.*) |
| `items[2].parts[3].widget.answer` | key 10 tol {"abs": 0} | correct | recomputed from the item (p1.*); S |
| `items[2].parts[3].widget.wrong[0]` | slip nine: {"value": 9, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[2].parts[3].widget.wrong[1]` | slip eleven: {"value": 11, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[2].parts[3].feedback.correct` | $P(W \ge 10) = 0.0193 \le 0.05$ but $P(W \ge 9) = 0.0730 > 0.05$. So 10 right rejects and 9 does not. | correct | read against the option or slip value it answers; S |
| `items[2].parts[3].feedback.generic` | Not quite. Find the smallest count $k$ whose p-value, $P(W \ge k)$, is at most 0.05. | correct | read against the option or slip value it answers; S |
| `items[2].parts[3].feedback.byKey.nine` | 9 right has p-value $P(W \ge 9) = 0.0730$, above 0.05. The tail starts at the count observed, so use $\ge$, n… | correct | read against the option or slip value it answers; S |
| `items[2].parts[3].feedback.byKey.eleven` | 10 right already has p-value 0.0193, which is at most 0.05. So 10 rejects; 11 is needed only for a 1% test. | correct | read against the option or slip value it answers; S |
| `items[2].parts[3].explain.text` | The p-value of $k$ right is $P(W \ge k)$. It first falls to 0.05 or below at $k = 10$. So she needs at least … | correct | S; figures recomputed (p1.*) |
| `items[3].prose` | A pizza chain promises a mean delivery time of 30 minutes. A food blogger times 16 of its deliveries, and the… | correct | S; figures recomputed (p1.*) |
| `items[3].parts[0].question` | Head office says delivery times have an sd of 8 minutes. Taking that as the known $\sigma$, what is $z$? Give… | correct | S; figures recomputed (p1.*) |
| `items[3].parts[0].widget.answer` | key 1.75 tol {"abs": 0.005} | correct | recomputed from the item (p1.*); S |
| `items[3].parts[0].widget.wrong[0]` | slip over-sd: {"value": 0.4375, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[3].parts[0].widget.wrong[1]` | slip over-n: {"value": 7, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[3].parts[0].widget.wrong[2]` | slip no-null: {"value": 16.75, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[3].parts[0].feedback.correct` | $\tfrac{8}{\sqrt{16}} = 2$ minutes, so $z = \tfrac{33.5 - 30}{2} = 1.75$. | correct | read against the option or slip value it answers; S |
| `items[3].parts[0].feedback.generic` | Not quite. Divide $\bar x - 30$ by $\tfrac{\sigma}{\sqrt n}$. | correct | read against the option or slip value it answers; S |
| `items[3].parts[0].feedback.byKey.over-sd` | You divided by $\sigma = 8$. The mean of 16 deliveries has standard error $\tfrac{8}{\sqrt{16}} = 2$ minutes. | correct | read against the option or slip value it answers; S |
| `items[3].parts[0].feedback.byKey.over-n` | You divided $\sigma$ by 16. The standard error divides by $\sqrt{16} = 4$. | correct | read against the option or slip value it answers; S |
| `items[3].parts[0].feedback.byKey.no-null` | You divided the whole mean by the standard error. Subtract the promised 30 minutes first. | correct | read against the option or slip value it answers; S |
| `items[3].parts[0].explain.text` | The mean of 16 deliveries has standard error $\tfrac{8}{4} = 2$ minutes. The blogger's mean is 3.5 minutes la… | correct | S; figures recomputed (p1.*) |
| `items[3].parts[1].question` | Using $z = 1.75$ from part 1, what is the p-value? You are told $\Phi(1.75) = 0.9599$. Give 4 decimal places. | correct | S; figures recomputed (p1.*) |
| `items[3].parts[1].widget.answer` | key 0.0401 tol {"abs": 5e-05} | correct | recomputed from the item (p1.*); S |
| `items[3].parts[1].widget.wrong[0]` | slip two-sided: {"value": 0.0802, "tol": {"abs": 0.00015}} | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[3].parts[1].widget.wrong[1]` | slip lower-tail: {"value": 0.9599, "tol": {"abs": 5e-05}} | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[3].parts[1].feedback.correct` | $p = 1 - \Phi(1.75) = 1 - 0.9599 = 0.0401$. | correct | read against the option or slip value it answers; S |
| `items[3].parts[1].feedback.generic` | Not quite. With $H_1: \mu > 30$, take the area above the observed $z$. | correct | read against the option or slip value it answers; S |
| `items[3].parts[1].feedback.byKey.two-sided` | You doubled the tail. Her alternative is $\mu > 30$, so only the upper tail counts. | correct | read against the option or slip value it answers; S |
| `items[3].parts[1].feedback.byKey.lower-tail` | That is the area below 1.75. With $H_1: \mu > 30$ the p-value is the area above it. | correct | read against the option or slip value it answers; S |
| `items[3].parts[1].explain.text` | The upper tail beyond 1.75 holds $1 - 0.9599 = 0.0401$. On the $z$ test, the blogger would reject at 5%. | correct | S; figures recomputed (p1.*) |
| `items[3].parts[2].question` | She learns that the 8 minutes comes from the chain's quieter branches. Her own 16 times have sample sd $s = 9… | correct | S; figures recomputed (p1.*) |
| `items[3].parts[2].widget.answer` | key 1.458 tol {"abs": 0.0005} | correct | recomputed from the item (p1.*); S |
| `items[3].parts[2].widget.wrong[0]` | slip flipped: {"value": 2.1, "tol": {"abs": 0.0005}} | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[3].parts[2].widget.wrong[1]` | slip over-s: {"value": 0.365, "tol": {"abs": 0.0005}} | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[3].parts[2].feedback.correct` | $t = 1.75 \times \tfrac{8}{9.6} \approx 1.458$, the same as $\tfrac{3.5}{9.6/4} = \tfrac{3.5}{2.4}$. | correct | read against the option or slip value it answers; S |
| `items[3].parts[2].feedback.generic` | Not quite. Only the sd changes, so rescale $z$ by $\tfrac{\sigma}{s}$. | correct | read against the option or slip value it answers; S |
| `items[3].parts[2].feedback.byKey.flipped` | You scaled by $\tfrac{9.6}{8}$. A larger sd makes a larger standard error, so $t = 1.75 \times \tfrac{8}{9.6}… | correct | read against the option or slip value it answers; S |
| `items[3].parts[2].feedback.byKey.over-s` | You divided 3.5 by $s$ itself. The standard error is $\tfrac{9.6}{\sqrt{16}} = 2.4$ minutes. | correct | read against the option or slip value it answers; S |
| `items[3].parts[2].explain.text` | The standard error is now $\tfrac{9.6}{4} = 2.4$ minutes, so $t = \tfrac{3.5}{2.4} \approx 1.458$. It is judg… | correct | S; figures recomputed (p1.*) |
| `items[3].parts[3].question` | Using $p = 0.0401$ from part 2 and $t = 1.458$ from part 3, what should she report? The one-sided 5% cut-off … | correct | S; figures recomputed (p1.*) |
| `items[3].parts[3].widget.options[0].text` | KEY Fail to reject $H_0$: with her own $s$, $t = 1.458$ is below 1.753 | correct | recomputed from the item (p1.*); S |
| `items[3].parts[3].widget.options[1].text` | option Reject $H_0$: the $z$ test gives $p = 0.0401$, below 0.05 | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[3].parts[3].widget.options[1].why` | That p-value rests on $\sigma = 8$, which describes other branches. With the sd estimated from her data, the … | correct | read against the option or slip value it answers; S |
| `items[3].parts[3].widget.options[2].text` | option Fail to reject $H_0$, because 1.458 is below 1.96 | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[3].parts[3].widget.options[2].why` | The decision is right but the cut-off is not. Her test is one-sided with the sd estimated from 16 times, so i… | correct | read against the option or slip value it answers; S |
| `items[3].parts[3].widget.options[3].text` | option Accept $H_0$: deliveries take 30 minutes on average | correct | recomputed from the mistake its feedback line names (p1.*) |
| `items[3].parts[3].widget.options[3].why` | Failing to reject is not proof. A mean of 33.5 minutes still hints at slower deliveries. | correct | read against the option or slip value it answers; S |
| `items[3].parts[3].feedback.correct` | With the sd estimated from her 16 times, $t = 1.458$ is judged on $t_{15}$. It is below 1.753, so she fails t… | correct | read against the option or slip value it answers; S |
| `items[3].parts[3].feedback.generic` | Not quite. Decide which sd describes these deliveries, then use that test's cut-off. | correct | read against the option or slip value it answers; S |
| `items[3].parts[3].feedback.byKey.z-rejects` | That p-value rests on $\sigma = 8$, which describes other branches. With the sd estimated from her data, the … | correct | read against the option or slip value it answers; S |
| `items[3].parts[3].feedback.byKey.normal-cut` | The decision is right but the cut-off is not. Her test is one-sided with the sd estimated from 16 times, so i… | correct | read against the option or slip value it answers; S |
| `items[3].parts[3].feedback.byKey.accept` | Failing to reject is not proof. A mean of 33.5 minutes still hints at slower deliveries. | correct | read against the option or slip value it answers; S |
| `items[3].parts[3].explain.text` | The $z$ test is right only when $\sigma$ is truly known. Her times are more spread out, so $t$ is smaller tha… | correct | S; figures recomputed (p1.*) |

## l5-two-ways-wrong (223 rows)

S = Casella and Berger 8.3.1 (type I and II errors, power function).

| JSON path | claim | verdict | basis |
|---|---|---|---|
| `objectives[0]` | Tell type I from type II errors, and trade one against the other. | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `screens[0].prose` | A trading signal fires today. Either it has a real edge, or it is noise. You either trade it or ignore it. Th… | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `screens[0].canvas.params.rows[0]` | Trade it / traded noise / traded a real edge | correct | figures recomputed (l5.*, mc.beta.*, mc.err.10); labels read against the canvas state |
| `screens[0].canvas.params.rows[1]` | Ignore it / ignored noise / ignored a real edge | correct | figures recomputed (l5.*, mc.beta.*, mc.err.10); labels read against the canvas state |
| `screens[0].question` | Tap the two cells where your decision is a mistake. | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `screens[0].widget.answer` | key ["r0c1", "r1c2"] | correct | recomputed from the item (l5.*, mc.beta.*, mc.err.10); S |
| `screens[0].widget.wrong[0]` | slip diagonal: {"set": ["r0c2", "r1c1"]} | correct | recomputed from the mistake its feedback line names (l5.*, mc.beta.*, mc.err.10) |
| `screens[0].hints[0].text` | Read each cell as a pair: what the truth was, and what you did. | correct | method of the screen, consistent with its key; S |
| `screens[0].hints[1].text` | One mistake is in the Trade it row, and one is in the Ignore it row. | correct | method of the screen, consistent with its key; S |
| `screens[0].hints[2].text` | Trading with no edge is a mistake. So is ignoring a real edge. Tap those two cells. | correct | method of the screen, consistent with its key; S |
| `screens[0].feedback.correct` | Trading on noise and ignoring a real edge are the two mistakes. | correct | read against the option or slip value it answers; S |
| `screens[0].feedback.generic` | Not quite right. In each cell, ask whether the decision matches the truth. | correct | read against the option or slip value it answers; S |
| `screens[0].feedback.byKey.diagonal` | You tapped the two right decisions. Trading a real edge and ignoring noise both match the truth. | correct | read against the option or slip value it answers; S |
| `screens[0].feedback.byKey.r0c2` | You tapped trading a real edge. That decision matches the truth, so it is right. | correct | read against the option or slip value it answers; S |
| `screens[0].feedback.byKey.r1c1` | You tapped ignoring noise. There was nothing to trade, so ignoring it is right. | correct | read against the option or slip value it answers; S |
| `screens[0].feedback.byKey.r0c1` | You missed trading on noise. A trade with no edge behind it is a mistake. | correct | read against the option or slip value it answers; S |
| `screens[0].feedback.byKey.r1c2` | You missed ignoring a real edge. Walking away from a real edge is a mistake too. | correct | read against the option or slip value it answers; S |
| `screens[0].explain.text` | The mistakes sit off the diagonal. Trading on noise is one kind of error; missing a real edge is the other. E… | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `screens[1].prose` | Now the signal is a test statistic $z$. With no edge ($H_0$), $z$ follows the left curve. With a real edge ($… | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `screens[1].canvas.params.functions` | curves exp(-x^2/2)/sqrt(2*pi); exp(-(x-m)^2/2)/sqrt(2*pi) | correct | figures recomputed (l5.*, mc.beta.*, mc.err.10); labels read against the canvas state |
| `screens[1].canvas.state.vlines` | labels cut-off | correct | figures recomputed (l5.*, mc.beta.*, mc.err.10); labels read against the canvas state |
| `screens[1].canvas.derive.caption` | Cut-off {{fixed(c, 3)}}: trade on noise {{fixed(values.alpha, 3)}}, miss the edge {{fixed(values.beta, 3)}} | correct | figures recomputed (l5.*, mc.beta.*, mc.err.10); labels read against the canvas state |
| `screens[1].question` | As the cut-off moves right, what happens to the two shaded areas? | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `screens[1].widget.options[0].text` | KEY The $H_0$ area shrinks and the $H_1$ area grows | correct | recomputed from the item (l5.*, mc.beta.*, mc.err.10); S |
| `screens[1].widget.options[1].text` | option Both areas shrink | correct | recomputed from the mistake its feedback line names (l5.*, mc.beta.*, mc.err.10) |
| `screens[1].widget.options[1].why` | You watched only the right tail. The shaded part of $H_1$ is left of the cut-off, so it grows. | correct | read against the option or slip value it answers; S |
| `screens[1].widget.options[2].text` | option Both areas grow | correct | recomputed from the mistake its feedback line names (l5.*, mc.beta.*, mc.err.10) |
| `screens[1].widget.options[2].why` | The $H_0$ area is the tail past the cut-off. Moving right leaves less of that tail. | correct | read against the option or slip value it answers; S |
| `screens[1].widget.options[3].text` | option The $H_0$ area grows and the $H_1$ area shrinks | correct | recomputed from the mistake its feedback line names (l5.*, mc.beta.*, mc.err.10) |
| `screens[1].widget.options[3].why` | You have the directions swapped. Move the cut-off right and read the caption again. | correct | read against the option or slip value it answers; S |
| `screens[1].feedback.correct` | Fewer trades on noise, more missed edges. | correct | read against the option or slip value it answers; S |
| `screens[1].feedback.generic` | Not quite right. Move the cut-off to 3 and compare the caption with 1.645. | correct | read against the option or slip value it answers; S |
| `screens[1].explain.text` | Moving the cut-off right means trading less often. You trade on noise less, so the $H_0$ tail shrinks. You al… | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `screens[2].prose` | Trading on noise is a **type I error**: rejecting $H_0$ when it is true. Its chance is $\alpha = P(\text{reje… | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `screens[2].canvas.params.functions` | curves exp(-x^2/2)/sqrt(2*pi); exp(-(x-m)^2/2)/sqrt(2*pi) | correct | figures recomputed (l5.*, mc.beta.*, mc.err.10); labels read against the canvas state |
| `screens[2].canvas.state.vlines` | labels cut-off | correct | figures recomputed (l5.*, mc.beta.*, mc.err.10); labels read against the canvas state |
| `screens[2].canvas.derive.caption` | $\alpha$ = {{fixed(values.alpha, 3)}}, $\beta$ = {{fixed(values.beta, 3)}} | correct | figures recomputed (l5.*, mc.beta.*, mc.err.10); labels read against the canvas state |
| `screens[2].question` | With the cut-off at 1.645, fill in the chance of each decision under each truth. | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `screens[2].widget.rows[0]` | Reject $H_0$ / [key 0.05 tol {"abs": 0.002}] / [key 0.804 tol {"abs": 0.002}] | correct | recomputed from the item (l5.*, mc.beta.*, mc.err.10); S |
| `screens[2].widget.rows[1]` | Do not reject / [key 0.95 tol {"abs": 0.002}] / [key 0.196 tol {"abs": 0.002}] | correct | recomputed from the item (l5.*, mc.beta.*, mc.err.10); S |
| `screens[2].hints[0].text` | Read $\alpha$ and $\beta$ from the caption, then place them. | correct | method of the screen, consistent with its key; S |
| `screens[2].hints[1].text` | Under $H_0$ you either reject or you do not, so each column adds to 1. | correct | method of the screen, consistent with its key; S |
| `screens[2].hints[2].text` | Column $H_0$: 0.05 and 0.95. Column $H_1$: $\beta = 0.196$ at the bottom, so rejecting has chance $1 - 0.196 … | correct | method of the screen, consistent with its key; S |
| `screens[2].feedback.correct` | Each column adds to 1, and the errors sit off the diagonal. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.generic` | Not quite right. Each column is one truth, so each column adds to 1. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.byKey.r0c1` | Rejecting under $H_0$ is the type I error. Its chance is $\alpha$, the $H_0$ tail past the cut-off. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.byKey.r1c1` | Under $H_0$ you either reject or you do not. Take $\alpha$ from 1; the rows need not add to 1. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.byKey.r0c2` | Under $H_1$ rejecting and not rejecting add to 1. Take $\beta$ from 1. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.byKey.r1c2` | Not rejecting under $H_1$ is the type II error. Its chance is $\beta$, the $H_1$ area left of the cut-off. | correct | read against the option or slip value it answers; S |
| `screens[2].explain.text` | Each column is one world, so its two chances add to 1. The off-diagonal cells are the errors: $\alpha = 0.050… | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `screens[3].prose` | A risk manager says: never trade on noise, so make $\alpha = 0$. The cut-off moves to the far right, and the … | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `screens[3].canvas.params.functions` | curves exp(-x^2/2)/sqrt(2*pi); exp(-(x-m)^2/2)/sqrt(2*pi) | correct | figures recomputed (l5.*, mc.beta.*, mc.err.10); labels read against the canvas state |
| `screens[3].canvas.state.vlines` | labels cut-off | correct | figures recomputed (l5.*, mc.beta.*, mc.err.10); labels read against the canvas state |
| `screens[3].question` | If the edge is real, what is the chance this test misses it? | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `screens[3].widget.options[0].text` | KEY 1: it misses every real edge | correct | recomputed from the item (l5.*, mc.beta.*, mc.err.10); S |
| `screens[3].widget.options[1].text` | option 0: the test never errs now | correct | recomputed from the mistake its feedback line names (l5.*, mc.beta.*, mc.err.10) |
| `screens[3].widget.options[1].why` | You counted only trading on noise. A test that never rejects also never catches a real edge. | correct | read against the option or slip value it answers; S |
| `screens[3].widget.options[2].text` | option 0.196, as before | correct | recomputed from the mistake its feedback line names (l5.*, mc.beta.*, mc.err.10) |
| `screens[3].widget.options[2].why` | That was $\beta$ at a cut-off of 1.645. Moving the cut-off right made $\beta$ grow. | correct | read against the option or slip value it answers; S |
| `screens[3].widget.options[3].text` | option 0.5: it is a coin toss now | correct | recomputed from the mistake its feedback line names (l5.*, mc.beta.*, mc.err.10) |
| `screens[3].widget.options[3].why` | Nothing is random about a test that never rejects. Under $H_1$ it fails every time. | correct | read against the option or slip value it answers; S |
| `screens[3].hints[0].text` | If the test never rejects, what does it do when the edge is real? | correct | method of the screen, consistent with its key; S |
| `screens[3].hints[1].text` | Look at how much of the $H_1$ curve is left of the cut-off. | correct | method of the screen, consistent with its key; S |
| `screens[3].hints[2].text` | All of the $H_1$ curve is left of the cut-off. The test always keeps $H_0$, so $\beta = 1$. | correct | method of the screen, consistent with its key; S |
| `screens[3].feedback.correct` | With $\alpha = 0$ the test never rejects, so $\beta = 1$. | correct | read against the option or slip value it answers; S |
| `screens[3].feedback.generic` | Not quite right. Ask what the test does when the edge is real. | correct | read against the option or slip value it answers; S |
| `screens[3].explain.text` | A test that never rejects has $\alpha = 0$ and $\beta = 1$. Removing one error entirely buys the other in ful… | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `screens[4].prose` | The desk will accept missing a real edge 10% of the time. Find the cut-off that gives exactly that, and see w… | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `screens[4].canvas.params.functions` | curves exp(-x^2/2)/sqrt(2*pi); exp(-(x-m)^2/2)/sqrt(2*pi) | correct | figures recomputed (l5.*, mc.beta.*, mc.err.10); labels read against the canvas state |
| `screens[4].canvas.state.vlines` | labels cut-off | correct | figures recomputed (l5.*, mc.beta.*, mc.err.10); labels read against the canvas state |
| `screens[4].canvas.derive.caption` | Cut-off {{fixed(c, 3)}}: $\alpha$ = {{fixed(values.alpha, 3)}}, $\beta$ = {{fixed(values.beta, 3)}} | correct | figures recomputed (l5.*, mc.beta.*, mc.err.10); labels read against the canvas state |
| `screens[4].question` | Set the cut-off so that $\beta = 0.10$. | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `screens[4].widget.answer` | key 1.218 tol 0.03 | correct | recomputed from the item (l5.*, mc.beta.*, mc.err.10); S |
| `screens[4].widget.wrong[0]` | slip too-high: {"from": 1.25, "to": 4} | correct | recomputed from the mistake its feedback line names (l5.*, mc.beta.*, mc.err.10) |
| `screens[4].widget.wrong[1]` | slip too-low: {"from": 0, "to": 1.18} | correct | recomputed from the mistake its feedback line names (l5.*, mc.beta.*, mc.err.10) |
| `screens[4].hints[0].text` | Which way does the cut-off move to make $\beta$ smaller? | correct | method of the screen, consistent with its key; S |
| `screens[4].hints[1].text` | $\beta$ is the $H_1$ area left of the cut-off. Moving left shrinks it. | correct | method of the screen, consistent with its key; S |
| `screens[4].hints[2].text` | Slide left from 1.645 and watch the caption. $\beta$ reaches 0.10 near 1.22. | correct | method of the screen, consistent with its key; S |
| `screens[4].feedback.correct` | Near 1.22, $\beta = 0.10$ and $\alpha$ has risen to about 0.11. | correct | read against the option or slip value it answers; S |
| `screens[4].feedback.generic` | Not quite right. Watch $\beta$ in the caption and stop when it reads 0.100. | correct | read against the option or slip value it answers; S |
| `screens[4].feedback.byKey.too-high` | $\beta$ is still above 0.10 there. Move the cut-off further left. | correct | read against the option or slip value it answers; S |
| `screens[4].feedback.byKey.too-low` | You went past it: $\beta$ is below 0.10, and $\alpha$ grew more than it had to. | correct | read against the option or slip value it answers; S |
| `screens[4].explain.text` | To cut $\beta$ from 0.196 to 0.10 you moved the cut-off left, to about 1.22. That raised $\alpha$ from 0.05 t… | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `screens[5].prose` | The desk tightens the test to $\alpha = 0.01$, so the cut-off is 2.326. With a real edge, $z$ is normal with … | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `screens[5].canvas.params.functions` | curves exp(-x^2/2)/sqrt(2*pi); exp(-(x-m)^2/2)/sqrt(2*pi) | correct | figures recomputed (l5.*, mc.beta.*, mc.err.10); labels read against the canvas state |
| `screens[5].canvas.state.vlines` | labels cut-off | correct | figures recomputed (l5.*, mc.beta.*, mc.err.10); labels read against the canvas state |
| `screens[5].question` | What is $\beta$ now? | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `screens[5].widget.answer` | key 0.431 tol {"abs": 0.002} | correct | recomputed from the item (l5.*, mc.beta.*, mc.err.10); S |
| `screens[5].widget.accept` | 0.431 ± 0.002 | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `screens[5].widget.wrong[0]` | slip power: {"value": 0.569, "tol": {"abs": 0.002}} | correct | recomputed from the mistake its feedback line names (l5.*, mc.beta.*, mc.err.10) |
| `screens[5].widget.wrong[1]` | slip alpha: {"value": 0.01, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (l5.*, mc.beta.*, mc.err.10) |
| `screens[5].widget.wrong[2]` | slip old: {"value": 0.196, "tol": {"abs": 0.002}} | correct | recomputed from the mistake its feedback line names (l5.*, mc.beta.*, mc.err.10) |
| `screens[5].hints[0].text` | $\beta$ is the chance $z$ lands at or below the cut-off when $H_1$ is true. | correct | method of the screen, consistent with its key; S |
| `screens[5].hints[1].text` | Under $H_1$, $z - 2.5$ is standard normal. | correct | method of the screen, consistent with its key; S |
| `screens[5].hints[2].text` | $\beta = P(z \le 2.326) = \Phi(2.326 - 2.5) = \Phi(-0.174)$. | correct | method of the screen, consistent with its key; S |
| `screens[5].feedback.correct` | $\beta = \Phi(2.326 - 2.5) = 0.431$. | correct | read against the option or slip value it answers; S |
| `screens[5].feedback.generic` | Not quite right. Shift the cut-off by the $H_1$ mean, then use $\Phi$. | correct | read against the option or slip value it answers; S |
| `screens[5].feedback.byKey.power` | 0.569 is the part of $H_1$ past the cut-off. That is the chance of catching the edge, not missing it. | correct | read against the option or slip value it answers; S |
| `screens[5].feedback.byKey.alpha` | 0.01 is $\alpha$, the error under $H_0$. $\beta$ is measured under $H_1$. | correct | read against the option or slip value it answers; S |
| `screens[5].feedback.byKey.old` | 0.196 was $\beta$ at the old cut-off of 1.645. The cut-off has moved right. | correct | read against the option or slip value it answers; S |
| `screens[5].explain.text` | Under $H_1$, $P(z \le 2.326) = \Phi(2.326 - 2.5) = \Phi(-0.174) = 0.431$. Cutting $\alpha$ from 0.05 to 0.01 … | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `screens[5].explain.canvas.caption` | $\alpha = 0.010$, $\beta = 0.431$ | correct | figures recomputed (l5.*, mc.beta.*, mc.err.10); labels read against the canvas state |
| `screens[6].prose` | A quant runs this 5% test on 1,000 signals. From experience, 100 have a real edge and 900 are noise. The test… | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `screens[6].canvas.params.rows[0]` | Trade it / ? / ? | correct | figures recomputed (l5.*, mc.beta.*, mc.err.10); labels read against the canvas state |
| `screens[6].canvas.params.rows[1]` | Ignore it / ? / ? | correct | figures recomputed (l5.*, mc.beta.*, mc.err.10); labels read against the canvas state |
| `screens[6].question` | What share of the 1,000 decisions are mistakes? | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `screens[6].widget.answer` | key 0.065 tol {"abs": 0.0005} | correct | recomputed from the item (l5.*, mc.beta.*, mc.err.10); S |
| `screens[6].widget.accept` | 6.5% (65 of 1,000) | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `screens[6].widget.wrong[0]` | slip five: {"value": 0.05, "tol": {"abs": 0.0005}} | correct | recomputed from the mistake its feedback line names (l5.*, mc.beta.*, mc.err.10) |
| `screens[6].widget.wrong[1]` | slip only-type-one: {"value": 0.045, "tol": {"abs": 0.0005}} | correct | recomputed from the mistake its feedback line names (l5.*, mc.beta.*, mc.err.10) |
| `screens[6].widget.wrong[2]` | slip only-type-two: {"value": 0.02, "tol": {"abs": 0.0005}} | correct | recomputed from the mistake its feedback line names (l5.*, mc.beta.*, mc.err.10) |
| `screens[6].widget.wrong[3]` | slip share-of-trades: {"value": 0.36, "tol": {"abs": 0.002}} | correct | recomputed from the mistake its feedback line names (l5.*, mc.beta.*, mc.err.10) |
| `screens[6].hints[0].text` | The 5% is a chance given $H_0$. Which signals does it apply to? | correct | method of the screen, consistent with its key; S |
| `screens[6].hints[1].text` | Type I errors sit in the noise column, type II errors in the real-edge column. | correct | method of the screen, consistent with its key; S |
| `screens[6].hints[2].text` | Noise traded: $0.05 \times 900 = 45$. Real edges missed: $0.2 \times 100 = 20$. Add them and divide by 1,000. | correct | method of the screen, consistent with its key; S |
| `screens[6].feedback.correct` | 45 trades on noise plus 20 missed edges: 65 mistakes in 1,000. | correct | read against the option or slip value it answers; S |
| `screens[6].feedback.generic` | Not quite right. Count the mistakes in each column, then divide by 1,000. | correct | read against the option or slip value it answers; S |
| `screens[6].feedback.byKey.five` | You took 5% as the error rate on every signal. It is a chance given $H_0$, so it applies only to the 900 nois… | correct | read against the option or slip value it answers; S |
| `screens[6].feedback.byKey.only-type-one` | You counted the 45 trades on noise but not the 20 real edges the test missed. | correct | read against the option or slip value it answers; S |
| `screens[6].feedback.byKey.only-type-two` | You counted the 20 missed edges but not the 45 trades on noise. | correct | read against the option or slip value it answers; S |
| `screens[6].feedback.byKey.share-of-trades` | You found the share of trades that are noise, 45 of 125. The question asks about all 1,000 decisions. | correct | read against the option or slip value it answers; S |
| `screens[6].explain.text` | The 5% applies only inside the noise column: $0.05 \times 900 = 45$. In the real column the test misses $0.2 … | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `screens[7].prose` | You found both errors as areas. With cut-off $c$, and $z$ centred at $m$ under $H_1$: $$\alpha = P(z > c \mid… | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `screens[7].question` | Which expression is $1 - \beta$, the chance of catching a real edge? | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `screens[7].widget.options[0].text` | KEY $1 - \Phi(c - m)$ | correct | recomputed from the item (l5.*, mc.beta.*, mc.err.10); S |
| `screens[7].widget.options[1].text` | option $\Phi(c - m)$ | correct | recomputed from the mistake its feedback line names (l5.*, mc.beta.*, mc.err.10) |
| `screens[7].widget.options[1].why` | That is $\beta$ itself, the chance of missing the edge. | correct | read against the option or slip value it answers; S |
| `screens[7].widget.options[2].text` | option $1 - \Phi(c)$ | correct | recomputed from the mistake its feedback line names (l5.*, mc.beta.*, mc.err.10) |
| `screens[7].widget.options[2].why` | That is $\alpha$, worked out under $H_0$. Catching the edge happens under $H_1$. | correct | read against the option or slip value it answers; S |
| `screens[7].widget.options[3].text` | option $1 - \alpha$ | correct | recomputed from the mistake its feedback line names (l5.*, mc.beta.*, mc.err.10) |
| `screens[7].widget.options[3].why` | That is the chance of keeping $H_0$ when it is true. It says nothing about $H_1$. | correct | read against the option or slip value it answers; S |
| `screens[7].feedback.correct` | Under $H_1$ the test either rejects or it does not. | correct | read against the option or slip value it answers; S |
| `screens[7].feedback.generic` | Not quite right. Under $H_1$, the chances of rejecting and not rejecting add to 1. | correct | read against the option or slip value it answers; S |
| `screens[7].explain.text` | Under $H_1$ the test rejects with chance $1 - \beta = 1 - \Phi(c - m)$. With $c = 1.645$ and $m = 2.5$ that i… | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `screens[8].prose` | We derive $\beta$ for the cut-off rule. Under $H_1$ the statistic is $z = m + Z$, where $Z$ is standard norma… | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `screens[8].question` | Put the lines in order. | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `screens[8].widget.answer` | key ["s1", "s2", "s3", "s4", "s5"] | correct | recomputed from the item (l5.*, mc.beta.*, mc.err.10); S |
| `screens[8].widget.lines[0].text` | $\beta = P(\text{do not reject} \mid H_1)$: the definition | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `screens[8].widget.lines[1].text` | $\beta = P(z \le c \mid H_1)$: we keep $H_0$ exactly when $z$ is at or below the cut-off | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `screens[8].widget.lines[2].text` | $\beta = P(m + Z \le c)$: under $H_1$, $z = m + Z$ | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `screens[8].widget.lines[3].text` | $\beta = P(Z \le c - m)$: subtract $m$ from both sides | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `screens[8].widget.lines[4].text` | $\beta = \Phi(c - m)$: $\Phi$ is the standard normal cdf | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `screens[8].hints[0].text` | Start from what $\beta$ means in words. | correct | method of the screen, consistent with its key; S |
| `screens[8].hints[1].text` | The decision rule turns the words into an inequality on $z$. | correct | method of the screen, consistent with its key; S |
| `screens[8].hints[2].text` | Definition, then the rule $z \le c$, then substitute $z = m + Z$, subtract $m$, and name the cdf. | correct | method of the screen, consistent with its key; S |
| `screens[8].feedback.correct` | Definition, rule, substitute, rearrange, name. | correct | read against the option or slip value it answers; S |
| `screens[8].feedback.generic` | Not quite right. Each line rewrites the one before it. | correct | read against the option or slip value it answers; S |
| `screens[8].feedback.byKey.s1` | The definition comes first: every other line rewrites it. | correct | read against the option or slip value it answers; S |
| `screens[8].feedback.byKey.s2` | The rule $z \le c$ turns the definition into an event, so it comes second. | correct | read against the option or slip value it answers; S |
| `screens[8].feedback.byKey.s3` | Substituting $z = m + Z$ needs the event on $z$ first. | correct | read against the option or slip value it answers; S |
| `screens[8].feedback.byKey.s4` | Subtracting $m$ needs $m + Z$ on the left first. | correct | read against the option or slip value it answers; S |
| `screens[8].feedback.byKey.s5` | Naming $\Phi$ needs a standard normal on the left, so it comes last. | correct | read against the option or slip value it answers; S |
| `screens[8].explain.text` | Each line rewrites the event, so the chance stays the same. The trick is line 3: under $H_1$ the statistic is… | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `screens[9].prose` | A bank's fraud model tests $H_0$: the payment is genuine. A false alarm costs £4 of staff time; a missed frau… | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `screens[9].canvas.params.rows[0]` | A / 0.05 / 0.20 | correct | figures recomputed (l5.*, mc.beta.*, mc.err.10); labels read against the canvas state |
| `screens[9].canvas.params.rows[1]` | B / 0.01 / 0.43 | correct | figures recomputed (l5.*, mc.beta.*, mc.err.10); labels read against the canvas state |
| `screens[9].question` | Which setting has the lower expected cost per 10,000 payments? | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `screens[9].widget.options[0].text` | KEY B: about £2,549, against £2,996 for A | correct | recomputed from the item (l5.*, mc.beta.*, mc.err.10); S |
| `screens[9].widget.options[1].text` | option A: a missed fraud costs over 60 times a false alarm | correct | recomputed from the mistake its feedback line names (l5.*, mc.beta.*, mc.err.10) |
| `screens[9].widget.options[1].why` | You compared the cost of one error of each kind. There are 9,980 genuine payments to raise alarms on, and onl… | correct | read against the option or slip value it answers; S |
| `screens[9].widget.options[2].text` | option B, because its $\alpha + \beta$ is smaller | correct | recomputed from the mistake its feedback line names (l5.*, mc.beta.*, mc.err.10) |
| `screens[9].widget.options[2].why` | You added $\alpha$ and $\beta$. B's sum, 0.44, is larger than A's 0.25, and the sum ignores the costs and the… | correct | read against the option or slip value it answers; S |
| `screens[9].widget.options[3].text` | option A: about £2,549, against £2,996 for B | correct | recomputed from the mistake its feedback line names (l5.*, mc.beta.*, mc.err.10) |
| `screens[9].widget.options[3].why` | You swapped the two totals. Work out each setting's false alarms and missed frauds again. | correct | read against the option or slip value it answers; S |
| `screens[9].hints[0].text` | Expected cost adds up two parts: false alarms on genuine payments, and missed frauds. | correct | method of the screen, consistent with its key; S |
| `screens[9].hints[1].text` | There are 9,980 genuine payments and 20 frauds. | correct | method of the screen, consistent with its key; S |
| `screens[9].hints[2].text` | A: $0.05 \times 9{,}980 \times 4 + 0.20 \times 20 \times 250$. B: $0.01 \times 9{,}980 \times 4 + 0.43 \times… | correct | method of the screen, consistent with its key; S |
| `screens[9].feedback.correct` | B wins: false alarms on 9,980 genuine payments dominate. | correct | read against the option or slip value it answers; S |
| `screens[9].feedback.generic` | Not quite right. Work out the cost of each setting's false alarms and missed frauds. | correct | read against the option or slip value it answers; S |
| `screens[9].explain.text` | A costs £1,996 in false alarms plus £1,000 in missed fraud: £2,996. B costs £399.20 plus £2,150: £2,549.20. W… | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `summary.ideas[0]` | A test can be wrong in two ways: rejecting a true $H_0$ (type I) or keeping a false one (type II). | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `summary.ideas[1]` | $\alpha = P(\text{reject} \mid H_0)$ and $\beta = P(\text{do not reject} \mid H_1)$. Moving the cut-off trade… | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `summary.ideas[2]` | Which error matters more depends on what each costs and how often each truth occurs. | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `summary.formula.name` | The two error rates | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `summary.formula.tex` | \alpha = 1 - \Phi(c), \qquad \beta = \Phi(c - m) | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `summary.formula.note` | For a one-sided $z$ test with cut-off $c$, where $z$ is centred at $m$ under $H_1$. | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `summary.trap` | A 5% test is not wrong 5% of the time. The 5% is a chance given $H_0$; the overall error rate depends on how … | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `quiz[0].prose` | A risk model tests $H_0$: this book is within its limits. One book is in fact over its limit, and the model d… | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `quiz[0].question` | Which error has the model made? | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `quiz[0].widget.options[0].text` | KEY A type II error | correct | recomputed from the item (l5.*, mc.beta.*, mc.err.10); S |
| `quiz[0].widget.options[1].text` | option A type I error | correct | recomputed from the mistake its feedback line names (l5.*, mc.beta.*, mc.err.10) |
| `quiz[0].widget.options[1].why` | A type I error flags a book that is fine. Here a bad book went unflagged. | correct | read against the option or slip value it answers; S |
| `quiz[0].widget.options[2].text` | option No error: it kept $H_0$, which is the default | correct | recomputed from the mistake its feedback line names (l5.*, mc.beta.*, mc.err.10) |
| `quiz[0].widget.options[2].why` | Keeping $H_0$ is an error when $H_0$ is false, and here it was false. | correct | read against the option or slip value it answers; S |
| `quiz[0].widget.options[3].text` | option Both kinds at once | correct | recomputed from the mistake its feedback line names (l5.*, mc.beta.*, mc.err.10) |
| `quiz[0].widget.options[3].why` | One decision on one book can make only one error. Here the false $H_0$ was kept. | correct | read against the option or slip value it answers; S |
| `quiz[0].feedback.correct` | A false $H_0$ was kept: type II. | correct | read against the option or slip value it answers; S |
| `quiz[0].feedback.generic` | Not quite right. Ask which hypothesis was true and what the model decided. | correct | read against the option or slip value it answers; S |
| `quiz[0].explain.text` | The truth was $H_1$: the book is over its limit. The model kept $H_0$, so this is a type II error. A risk mod… | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `quiz[1].prose` | A trading signal is traded only when its $z$ statistic passes a cut-off. The desk raises the cut-off from 2 t… | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `quiz[1].question` | What does that do to the two errors? | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `quiz[1].widget.options[0].text` | KEY Fewer trades on noise, more missed moves | correct | recomputed from the item (l5.*, mc.beta.*, mc.err.10); S |
| `quiz[1].widget.options[1].text` | option Both kinds of error become rarer | correct | recomputed from the mistake its feedback line names (l5.*, mc.beta.*, mc.err.10) |
| `quiz[1].widget.options[1].why` | You moved only one error. A stricter cut-off also lets more real moves through untraded. | correct | read against the option or slip value it answers; S |
| `quiz[1].widget.options[2].text` | option More trades on noise, fewer missed moves | correct | recomputed from the mistake its feedback line names (l5.*, mc.beta.*, mc.err.10) |
| `quiz[1].widget.options[2].why` | A higher cut-off means trading less often, so trades on noise get rarer, not commoner. | correct | read against the option or slip value it answers; S |
| `quiz[1].widget.options[3].text` | option Nothing, the test is the same | correct | recomputed from the mistake its feedback line names (l5.*, mc.beta.*, mc.err.10) |
| `quiz[1].widget.options[3].why` | The cut-off is part of the test. Moving it changes both $\alpha$ and $\beta$. | correct | read against the option or slip value it answers; S |
| `quiz[1].feedback.correct` | $\alpha$ falls and $\beta$ rises. | correct | read against the option or slip value it answers; S |
| `quiz[1].feedback.generic` | Not quite right. A higher cut-off means trading less often. | correct | read against the option or slip value it answers; S |
| `quiz[1].explain.text` | Raising the cut-off shrinks the $H_0$ tail past it, so $\alpha$ falls. More of the $H_1$ curve now sits below… | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `quiz[2].prose` | A one-sided test rejects when $z > 1.645$. Under $H_1$, $z$ is normal with mean 3 and sd 1. Useful values: $\… | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `quiz[2].question` | What is $\beta$? | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `quiz[2].widget.answer` | key 0.088 tol {"abs": 0.002} | correct | recomputed from the item (l5.*, mc.beta.*, mc.err.10); S |
| `quiz[2].widget.accept` | 0.088 ± 0.002 | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `quiz[2].widget.wrong[0]` | slip power: {"value": 0.912, "tol": {"abs": 0.002}} | correct | recomputed from the mistake its feedback line names (l5.*, mc.beta.*, mc.err.10) |
| `quiz[2].widget.wrong[1]` | slip alpha: {"value": 0.05, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (l5.*, mc.beta.*, mc.err.10) |
| `quiz[2].feedback.correct` | $\beta = \Phi(1.645 - 3) = 0.088$. | correct | read against the option or slip value it answers; S |
| `quiz[2].feedback.generic` | Not quite right. $\beta$ is the chance under $H_1$ of landing at or below 1.645. | correct | read against the option or slip value it answers; S |
| `quiz[2].feedback.byKey.power` | 0.912 is the chance of rejecting under $H_1$, which is $1 - \beta$. | correct | read against the option or slip value it answers; S |
| `quiz[2].feedback.byKey.alpha` | 0.05 is $\alpha$, the error under $H_0$. | correct | read against the option or slip value it answers; S |
| `quiz[2].explain.text` | $\beta = P(z \le 1.645 \mid H_1) = \Phi(1.645 - 3) = \Phi(-1.355) = 0.088$. The further $H_1$ sits from the c… | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `quiz[3].prose` | A team tests 200 strategies at $\alpha = 0.05$. Only 20 have a real edge, and the test catches half of those. | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `quiz[3].question` | What share of the 200 decisions are mistakes? | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `quiz[3].widget.answer` | key 0.095 tol {"abs": 0.0005} | correct | recomputed from the item (l5.*, mc.beta.*, mc.err.10); S |
| `quiz[3].widget.accept` | 9.5% (19 of 200) | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |
| `quiz[3].widget.wrong[0]` | slip five: {"value": 0.05, "tol": {"abs": 0.0005}} | correct | recomputed from the mistake its feedback line names (l5.*, mc.beta.*, mc.err.10) |
| `quiz[3].widget.wrong[1]` | slip type1: {"value": 0.045, "tol": {"abs": 0.0005}} | correct | recomputed from the mistake its feedback line names (l5.*, mc.beta.*, mc.err.10) |
| `quiz[3].feedback.correct` | 9 trades on noise plus 10 missed edges: 19 of 200. | correct | read against the option or slip value it answers; S |
| `quiz[3].feedback.generic` | Not quite right. Count each kind of mistake in its own group, then add. | correct | read against the option or slip value it answers; S |
| `quiz[3].feedback.byKey.five` | You took 5% as the overall error rate. It applies only to the 180 strategies with no edge. | correct | read against the option or slip value it answers; S |
| `quiz[3].feedback.byKey.type1` | You counted the 9 false passes but not the 10 real edges the test missed. | correct | read against the option or slip value it answers; S |
| `quiz[3].explain.text` | Type I: $0.05 \times 180 = 9$. Type II: $0.5 \times 20 = 10$. That is 19 of 200, or 9.5%, nearly twice the 5%… | correct | S; figures recomputed (l5.*, mc.beta.*, mc.err.10) |

## l6-power (231 rows)

S = Casella and Berger 8.3.1; Rice, Mathematical Statistics 9.2 (power and sample size of a z test).

| JSON path | claim | verdict | basis |
|---|---|---|---|
| `objectives[0]` | Compute the power of a test and choose a sample size. | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `screens[0].prose` | A desk tries a new execution algorithm on 25 orders. If it works, it saves 0.2 basis points per order, with a… | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `screens[0].canvas.params.functions` | curves exp(-x^2/2)/sqrt(2*pi); exp(-(x-k*sqrt(n))^2/2)/sqrt(2*pi) | correct | figures recomputed (l6.*, mc.power.*, mc.miss25); labels read against the canvas state |
| `screens[0].canvas.state.vlines` | labels 1.645 | correct | figures recomputed (l6.*, mc.power.*, mc.miss25); labels read against the canvas state |
| `screens[0].question` | If the saving is real, about how likely is the test to reject $H_0$? | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `screens[0].widget.options[0].text` | KEY About 26% | correct | recomputed from the item (l6.*, mc.power.*, mc.miss25); S |
| `screens[0].widget.options[1].text` | option About 95% | correct | recomputed from the mistake its feedback line names (l6.*, mc.power.*, mc.miss25) |
| `screens[0].widget.options[1].why` | 95% is $1 - \alpha$, the chance of keeping $H_0$ when it is true. Under $H_1$, most of the curve sits left of… | correct | read against the option or slip value it answers; S |
| `screens[0].widget.options[2].text` | option About 5% | correct | recomputed from the mistake its feedback line names (l6.*, mc.power.*, mc.miss25) |
| `screens[0].widget.options[2].why` | 5% is $\alpha$, the chance of rejecting when there is no saving. The $H_1$ curve has more past the cut-off. | correct | read against the option or slip value it answers; S |
| `screens[0].widget.options[3].text` | option About 50% | correct | recomputed from the mistake its feedback line names (l6.*, mc.power.*, mc.miss25) |
| `screens[0].widget.options[3].why` | That needs $H_1$ centred on the cut-off. Its centre, 1, is left of 1.645. | correct | read against the option or slip value it answers; S |
| `screens[0].hints[0].text` | Rejecting means $z$ lands past 1.645. Under $H_1$, how much of the curve is there? | correct | method of the screen, consistent with its key; S |
| `screens[0].hints[1].text` | The shaded part of the $H_1$ curve is the chance of rejecting. | correct | method of the screen, consistent with its key; S |
| `screens[0].hints[2].text` | $H_1$ is centred at 1, so the cut-off is 0.645 sd above its centre. About a quarter of a normal lies that far… | correct | method of the screen, consistent with its key; S |
| `screens[0].feedback.correct` | Only about a quarter of the $H_1$ curve lies past the cut-off. | correct | read against the option or slip value it answers; S |
| `screens[0].feedback.generic` | Not quite right. Compare the shaded part of $H_1$ with the whole curve. | correct | read against the option or slip value it answers; S |
| `screens[0].explain.text` | Under $H_1$ the statistic is centred at $0.2\sqrt{25} = 1$, left of the cut-off. The test rejects only in the… | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `screens[1].prose` | Now drag $n$, the number of orders in the test. The cut-off stays at 1.645. Watch where the $H_1$ curve sits,… | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `screens[1].canvas.params.functions` | curves exp(-x^2/2)/sqrt(2*pi); exp(-(x-k*sqrt(n))^2/2)/sqrt(2*pi) | correct | figures recomputed (l6.*, mc.power.*, mc.miss25); labels read against the canvas state |
| `screens[1].canvas.state.vlines` | labels 1.645 | correct | figures recomputed (l6.*, mc.power.*, mc.miss25); labels read against the canvas state |
| `screens[1].canvas.derive.caption` | $n$ = {{n}} orders: $H_1$ centred at {{fixed(k*sqrt(n), 2)}}, chance of rejecting = {{fixed(values.power, 3)}} | correct | figures recomputed (l6.*, mc.power.*, mc.miss25); labels read against the canvas state |
| `screens[1].question` | About how many orders give the test an 80% chance of rejecting? | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `screens[1].widget.options[0].text` | option About 40 | correct | recomputed from the mistake its feedback line names (l6.*, mc.power.*, mc.miss25) |
| `screens[1].widget.options[0].why` | At 40 orders the caption shows a chance near 0.35. Keep going. | correct | read against the option or slip value it answers; S |
| `screens[1].widget.options[1].text` | option About 100 | correct | recomputed from the mistake its feedback line names (l6.*, mc.power.*, mc.miss25) |
| `screens[1].widget.options[1].why` | At 100 orders the chance is about 0.64. You need more. | correct | read against the option or slip value it answers; S |
| `screens[1].widget.options[2].text` | KEY About 155 | correct | recomputed from the item (l6.*, mc.power.*, mc.miss25); S |
| `screens[1].widget.options[3].text` | option About 400 | correct | recomputed from the mistake its feedback line names (l6.*, mc.power.*, mc.miss25) |
| `screens[1].widget.options[3].why` | At 400 the chance is 0.99. 80% arrives much sooner. | correct | read against the option or slip value it answers; S |
| `screens[1].feedback.correct` | Near 155 orders the shaded share reaches 0.80. | correct | read against the option or slip value it answers; S |
| `screens[1].feedback.generic` | Not quite right. Drag $n$ until the caption reads about 0.800. | correct | read against the option or slip value it answers; S |
| `screens[1].explain.text` | More orders push the $H_1$ centre, $0.2\sqrt n$, further right while $H_0$ stays put. The centre has to reach… | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `screens[2].prose` | The chance of rejecting $H_0$ when $H_1$ is true is the **power** of the test, $1 - \beta$. Under $H_1$, $z$ … | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `screens[2].canvas.params.functions` | curves exp(-x^2/2)/sqrt(2*pi); exp(-(x-k*sqrt(n))^2/2)/sqrt(2*pi) | correct | figures recomputed (l6.*, mc.power.*, mc.miss25); labels read against the canvas state |
| `screens[2].canvas.state.vlines` | labels 1.645 | correct | figures recomputed (l6.*, mc.power.*, mc.miss25); labels read against the canvas state |
| `screens[2].question` | What is the power with 100 orders? | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `screens[2].widget.answer` | key 0.639 tol {"abs": 0.002} | correct | recomputed from the item (l6.*, mc.power.*, mc.miss25); S |
| `screens[2].widget.accept` | 0.639 ± 0.002 | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `screens[2].widget.wrong[0]` | slip beta: {"value": 0.361, "tol": {"abs": 0.002}} | correct | recomputed from the mistake its feedback line names (l6.*, mc.power.*, mc.miss25) |
| `screens[2].widget.wrong[1]` | slip no-cutoff: {"value": 0.977, "tol": {"abs": 0.002}} | correct | recomputed from the mistake its feedback line names (l6.*, mc.power.*, mc.miss25) |
| `screens[2].widget.wrong[2]` | slip alpha: {"value": 0.05, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (l6.*, mc.power.*, mc.miss25) |
| `screens[2].hints[0].text` | Where is the $H_1$ curve centred when $n = 100$? | correct | method of the screen, consistent with its key; S |
| `screens[2].hints[1].text` | The centre is $0.2\sqrt{100} = 2$. Power is the $H_1$ area past 1.645. | correct | method of the screen, consistent with its key; S |
| `screens[2].hints[2].text` | Power $= P(z > 1.645) = \Phi(2 - 1.645) = \Phi(0.355)$. | correct | method of the screen, consistent with its key; S |
| `screens[2].feedback.correct` | Power $= \Phi(2 - 1.645) = 0.639$. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.generic` | Not quite right. Find the centre of $H_1$, then the area past 1.645. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.byKey.beta` | 0.361 is $\beta$, the part of $H_1$ left of the cut-off. Power is the part past it. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.byKey.no-cutoff` | $\Phi(2)$ measures from the centre to 0, not to the cut-off. Subtract 1.645 first. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.byKey.alpha` | 0.05 is $\alpha$, measured under $H_0$. Power is measured under $H_1$. | correct | read against the option or slip value it answers; S |
| `screens[2].explain.text` | With 100 orders, $H_1$ is centred at 2, which is 0.355 past the cut-off. So power $= \Phi(0.355) = 0.639$. Fo… | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `screens[3].prose` | Suppose the algorithm saves nothing, so $\delta = 0$. Watch the $H_1$ curve. Any sample size gives the same p… | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `screens[3].canvas.params.functions` | curves exp(-x^2/2)/sqrt(2*pi); exp(-(x-k*sqrt(n))^2/2)/sqrt(2*pi) | correct | figures recomputed (l6.*, mc.power.*, mc.miss25); labels read against the canvas state |
| `screens[3].canvas.state.vlines` | labels 1.645 | correct | figures recomputed (l6.*, mc.power.*, mc.miss25); labels read against the canvas state |
| `screens[3].question` | What is the power of the test now? | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `screens[3].widget.answer` | key 0.05 tol {"abs": 0.001} | correct | recomputed from the item (l6.*, mc.power.*, mc.miss25); S |
| `screens[3].widget.accept` | 0.05 | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `screens[3].widget.wrong[0]` | slip zero: {"value": 0, "tol": {"abs": 0.0005}} | correct | recomputed from the mistake its feedback line names (l6.*, mc.power.*, mc.miss25) |
| `screens[3].widget.wrong[1]` | slip keep: {"value": 0.95, "tol": {"abs": 0.002}} | correct | recomputed from the mistake its feedback line names (l6.*, mc.power.*, mc.miss25) |
| `screens[3].widget.wrong[2]` | slip old: {"value": 0.639, "tol": {"abs": 0.002}} | correct | recomputed from the mistake its feedback line names (l6.*, mc.power.*, mc.miss25) |
| `screens[3].hints[0].text` | Where does the $H_1$ curve sit when $\delta = 0$? | correct | method of the screen, consistent with its key; S |
| `screens[3].hints[1].text` | With $\delta = 0$ the $H_1$ curve lies on top of the $H_0$ curve. | correct | method of the screen, consistent with its key; S |
| `screens[3].hints[2].text` | The chance of passing 1.645 is now the $H_0$ tail, which is $\alpha$. | correct | method of the screen, consistent with its key; S |
| `screens[3].feedback.correct` | With no effect, power equals $\alpha = 0.05$. | correct | read against the option or slip value it answers; S |
| `screens[3].feedback.generic` | Not quite right. With $\delta = 0$, $H_1$ and $H_0$ are the same curve. | correct | read against the option or slip value it answers; S |
| `screens[3].feedback.byKey.zero` | You expected the test never to reject when there is nothing to find. It still rejects 5% of the time, by luck. | correct | read against the option or slip value it answers; S |
| `screens[3].feedback.byKey.keep` | 0.95 is the chance of keeping $H_0$. Power is the chance of rejecting. | correct | read against the option or slip value it answers; S |
| `screens[3].feedback.byKey.old` | That was the power with a 0.2 bp saving. With no saving the $H_1$ curve has moved. | correct | read against the option or slip value it answers; S |
| `screens[3].explain.text` | With $\delta = 0$ the $H_1$ curve sits on the $H_0$ curve. The test rejects only by luck, so power $= \alpha … | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `screens[4].prose` | For 80% power, the $H_1$ centre must sit $z_\beta = 0.842$ past the cut-off $z_\alpha = 1.645$. So we need $0… | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `screens[4].canvas.params.functions` | curves exp(-x^2/2)/sqrt(2*pi); exp(-(x-k*sqrt(n))^2/2)/sqrt(2*pi) | correct | figures recomputed (l6.*, mc.power.*, mc.miss25); labels read against the canvas state |
| `screens[4].canvas.state.vlines` | labels 1.645 | correct | figures recomputed (l6.*, mc.power.*, mc.miss25); labels read against the canvas state |
| `screens[4].question` | How many orders is that? Round up to a whole order. | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `screens[4].widget.answer` | key 155 tol {"abs": 0.5} | correct | recomputed from the item (l6.*, mc.power.*, mc.miss25); S |
| `screens[4].widget.accept` | 155 (154.6, rounded up) | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `screens[4].widget.wrong[0]` | slip no-square: {"value": 12.4, "tol": {"abs": 0.1}} | correct | recomputed from the mistake its feedback line names (l6.*, mc.power.*, mc.miss25) |
| `screens[4].widget.wrong[1]` | slip no-zbeta: {"value": 67.7, "tol": {"abs": 1}} | correct | recomputed from the mistake its feedback line names (l6.*, mc.power.*, mc.miss25) |
| `screens[4].widget.wrong[2]` | slip flipped: {"value": 0.247, "tol": {"abs": 0.01}} | correct | recomputed from the mistake its feedback line names (l6.*, mc.power.*, mc.miss25) |
| `screens[4].widget.wrong[3]` | slip rounded-down: {"value": 154, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (l6.*, mc.power.*, mc.miss25) |
| `screens[4].hints[0].text` | Solve $0.2\sqrt n = 2.487$ for $\sqrt n$ first. | correct | method of the screen, consistent with its key; S |
| `screens[4].hints[1].text` | $\sqrt n = 2.487 / 0.2 = 12.435$. | correct | method of the screen, consistent with its key; S |
| `screens[4].hints[2].text` | Square it: $n = 12.435^2 = 154.6$. Round up, since 154 orders fall just short. | correct | method of the screen, consistent with its key; S |
| `screens[4].feedback.correct` | $n = (2.487/0.2)^2 = 154.6$, so 155 orders. | correct | read against the option or slip value it answers; S |
| `screens[4].feedback.generic` | Not quite right. Divide 2.487 by 0.2, then square. | correct | read against the option or slip value it answers; S |
| `screens[4].feedback.byKey.no-square` | That is $\sqrt n$. Square it to get $n$. | correct | read against the option or slip value it answers; S |
| `screens[4].feedback.byKey.no-zbeta` | You set the centre on 1.645 plus nothing. That gives 50% power; 80% needs the extra 0.842. | correct | read against the option or slip value it answers; S |
| `screens[4].feedback.byKey.flipped` | You multiplied by 0.2 instead of dividing. A small effect needs many orders, not few. | correct | read against the option or slip value it answers; S |
| `screens[4].feedback.byKey.rounded-down` | 154 orders give power just under 0.80. Round a sample size up. | correct | read against the option or slip value it answers; S |
| `screens[4].explain.text` | $\sqrt n = 2.487/0.2 = 12.435$, so $n = 154.6$, and we round up to 155. That matches what you found with the … | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `screens[4].explain.canvas.caption` | $n$ = 155: power = 0.801 | correct | figures recomputed (l6.*, mc.power.*, mc.miss25); labels read against the canvas state |
| `screens[5].prose` | The desk had already run the 25-order test. The result was not significant. The head of trading wrote: “The n… | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `screens[5].canvas.params.functions` | curves exp(-x^2/2)/sqrt(2*pi); exp(-(x-k*sqrt(n))^2/2)/sqrt(2*pi) | correct | figures recomputed (l6.*, mc.power.*, mc.miss25); labels read against the canvas state |
| `screens[5].canvas.state.vlines` | labels 1.645 | correct | figures recomputed (l6.*, mc.power.*, mc.miss25); labels read against the canvas state |
| `screens[5].question` | What does the result actually show? | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `screens[5].widget.options[0].text` | KEY Little: a real 0.2 bp saving would be missed 74% of the time | correct | recomputed from the item (l6.*, mc.power.*, mc.miss25); S |
| `screens[5].widget.options[1].text` | option The algorithm saves nothing | correct | recomputed from the mistake its feedback line names (l6.*, mc.power.*, mc.miss25) |
| `screens[5].widget.options[1].why` | You read a miss as proof of no effect. With power 0.26, missing a real saving is the likely outcome. | correct | read against the option or slip value it answers; S |
| `screens[5].widget.options[2].text` | option There is a 95% chance the algorithm saves nothing | correct | recomputed from the mistake its feedback line names (l6.*, mc.power.*, mc.miss25) |
| `screens[5].widget.options[2].why` | You turned $1 - \alpha$ into a chance about the algorithm. 0.95 is the chance of keeping $H_0$ if it is true. | correct | read against the option or slip value it answers; S |
| `screens[5].widget.options[3].text` | option The saving must be below 0.2 bp | correct | recomputed from the mistake its feedback line names (l6.*, mc.power.*, mc.miss25) |
| `screens[5].widget.options[3].why` | A real 0.2 bp saving gives this result 74% of the time. The data cannot rule it out. | correct | read against the option or slip value it answers; S |
| `screens[5].hints[0].text` | If the saving were real, how often would this test fail to reject? | correct | method of the screen, consistent with its key; S |
| `screens[5].hints[1].text` | That chance is $\beta$, the shaded part of $H_1$. | correct | method of the screen, consistent with its key; S |
| `screens[5].hints[2].text` | $\beta = 1 - 0.26 = 0.74$. A miss is what we would usually see even if the saving is real. | correct | method of the screen, consistent with its key; S |
| `screens[5].feedback.correct` | Not significant, with power 0.26, says very little. | correct | read against the option or slip value it answers; S |
| `screens[5].feedback.generic` | Not quite right. Work out how often a real saving would also give a non-significant result. | correct | read against the option or slip value it answers; S |
| `screens[5].feedback.byKey.nothing` | You read a non-significant result as no effect. That reading needs high power, and this test had only 0.26. | correct | read against the option or slip value it answers; S |
| `screens[5].explain.text` | Under $H_1$ this test keeps $H_0$ with chance $\beta = 0.74$. So “not significant” was the likely outcome eve… | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `screens[6].prose` | You moved the $H_1$ centre to $\delta\sqrt n/\sigma$ and read off the area past $z_\alpha$: $$1 - \beta = \Ph… | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `screens[6].question` | What is $(1.645 + 0.842)^2$, the constant in front of $(\sigma/\delta)^2$? | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `screens[6].widget.answer` | key 6.185 tol {"abs": 0.006} | correct | recomputed from the item (l6.*, mc.power.*, mc.miss25); S |
| `screens[6].widget.accept` | 6.18 or 6.19 (6.185) | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `screens[6].widget.wrong[0]` | slip no-square: {"value": 2.487, "tol": {"abs": 0.002}} | correct | recomputed from the mistake its feedback line names (l6.*, mc.power.*, mc.miss25) |
| `screens[6].widget.wrong[1]` | slip sum-squares: {"value": 3.415, "tol": {"abs": 0.003}} | correct | recomputed from the mistake its feedback line names (l6.*, mc.power.*, mc.miss25) |
| `screens[6].feedback.correct` | $2.487^2 = 6.185$; with unrounded $z$ values it is 6.18. | correct | read against the option or slip value it answers; S |
| `screens[6].feedback.generic` | Not quite right. Add the two $z$ values, then square the sum. | correct | read against the option or slip value it answers; S |
| `screens[6].feedback.byKey.no-square` | That is the sum. Square it. | correct | read against the option or slip value it answers; S |
| `screens[6].feedback.byKey.sum-squares` | You squared each term and added. Square the sum instead. | correct | read against the option or slip value it answers; S |
| `screens[6].explain.text` | $(1.645 + 0.842)^2 = 2.487^2 = 6.185$, or 6.18 with unrounded $z$ values. So $n = 6.18\,(\sigma/\delta)^2$ fo… | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `screens[7].prose` | We derive the power formula. The test rejects when $z = \bar x/(\sigma/\sqrt n)$ exceeds $z_\alpha$. Under $H… | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `screens[7].question` | Put the lines in order. | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `screens[7].widget.answer` | key ["s1", "s2", "s3", "s4"] | correct | recomputed from the item (l6.*, mc.power.*, mc.miss25); S |
| `screens[7].widget.lines[0].text` | Power $= P(z > z_\alpha \mid H_1)$: we reject when $z$ passes the cut-off | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `screens[7].widget.lines[1].text` | Under $H_1$, $z = \dfrac{\delta\sqrt n}{\sigma} + Z$: the mean $\delta$ is divided by the standard error $\si… | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `screens[7].widget.lines[2].text` | Power $= P\left(Z > z_\alpha - \dfrac{\delta\sqrt n}{\sigma}\right)$: subtract the shift from both sides | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `screens[7].widget.lines[3].text` | Power $= \Phi\left(\dfrac{\delta\sqrt n}{\sigma} - z_\alpha\right)$: by symmetry, $P(Z > -a) = \Phi(a)$ | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `screens[7].hints[0].text` | Start from what power means. | correct | method of the screen, consistent with its key; S |
| `screens[7].hints[1].text` | Next, say what $z$ looks like when $H_1$ is true. | correct | method of the screen, consistent with its key; S |
| `screens[7].hints[2].text` | Definition, then the shifted statistic, then subtract the shift, then use symmetry of the normal. | correct | method of the screen, consistent with its key; S |
| `screens[7].feedback.correct` | Definition, shift, rearrange, symmetry. | correct | read against the option or slip value it answers; S |
| `screens[7].feedback.generic` | Not quite right. Each line rewrites the one before it. | correct | read against the option or slip value it answers; S |
| `screens[7].feedback.byKey.s1` | The definition of power comes first. | correct | read against the option or slip value it answers; S |
| `screens[7].feedback.byKey.s2` | You need the shifted form of $z$ before you can subtract the shift. | correct | read against the option or slip value it answers; S |
| `screens[7].feedback.byKey.s3` | Subtracting the shift needs the shifted form of $z$ first. | correct | read against the option or slip value it answers; S |
| `screens[7].feedback.byKey.s4` | Symmetry turns an upper tail into $\Phi$, so it comes last. | correct | read against the option or slip value it answers; S |
| `screens[7].explain.text` | Under $H_1$ the statistic is a standard normal shifted right by $\delta\sqrt n/\sigma$. Power is the chance t… | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `screens[8].prose` | `math.erf` gives the normal cdf, as `Phi` in the starter shows. Finish `power` so it returns $\Phi(\delta\sqr… | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `screens[8].question` | Complete `power(delta, sigma, n, z_alpha)`. | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `screens[8].widget.solution` | model solution: power(delta, sigma, n, z_alpha=1.645): | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.starter` | starter leaves the body open and fails the tests | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.tests[0]` | power(0.2, 1, 25) -> 0.2594635928547797 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.tests[1]` | power(0.2, 1, 100) -> 0.6387052043836872 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.tests[2]` | power(0.2, 1, 155) -> 0.8009389746783474 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.tests[3]` | power(0.05, 1, 2473) -> 0.7999557961878343 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.tests[4]` | power(0, 1, 50) -> 0.04998490553912138 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.tests[5]` | power(0.5, 2, 64) -> 0.6387052043836872 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.tests[6]` | power(0.1, 1, 100, z_alpha=2.326) -> 0.09241984869059044 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.examples[0]` | power(0.2, 1, 25) -> 0.2594635928547797 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.how` | Check runs 7 hidden tests, each compared with `math.isclose`. NumPy and SciPy are available but load slowly; … | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `screens[8].hints[0].text` | The shift is the $H_1$ centre on the $z$ scale. | correct | method of the screen, consistent with its key; S |
| `screens[8].hints[1].text` | `shift = delta * sqrt(n) / sigma`. | correct | method of the screen, consistent with its key; S |
| `screens[8].hints[2].text` | Return `Phi(shift - z_alpha)`. | correct | method of the screen, consistent with its key; S |
| `screens[8].feedback.correct` | Your function matches the formula on every test. | correct | read against the option or slip value it answers; S |
| `screens[8].feedback.generic` | Some tests failed. Compute the shift $\delta\sqrt n/\sigma$, subtract $z_\alpha$, then apply `Phi`. | correct | read against the option or slip value it answers; S |
| `screens[8].feedback.byKey.error` | Your code stopped with an error. Check that both `...` are replaced. | correct | read against the option or slip value it answers; S |
| `screens[8].explain.text` | The loop prints 0.259, 0.639, 0.801 and 0.991. Power climbs fast at first, then flattens as it nears 1. With … | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `screens[9].prose` | A strategy's true mean daily return is 0.05%, with a daily sd of 1%. We test $H_0$: mean 0, one-sided at 5%, … | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `screens[9].canvas.params.functions` | curves exp(-x^2/2)/sqrt(2*pi); exp(-(x-k*sqrt(n))^2/2)/sqrt(2*pi) | correct | figures recomputed (l6.*, mc.power.*, mc.miss25); labels read against the canvas state |
| `screens[9].canvas.state.vlines` | labels 1.645 | correct | figures recomputed (l6.*, mc.power.*, mc.miss25); labels read against the canvas state |
| `screens[9].question` | How many trading days of returns does the test need? | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `screens[9].widget.answer` | key 2473 tol {"rel": 0.002} | correct | recomputed from the item (l6.*, mc.power.*, mc.miss25); S |
| `screens[9].widget.accept` | About 2,472 days: $6.18 \times 400$ (2,473 with the unrounded 6.183) | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `screens[9].widget.wrong[0]` | slip no-square: {"value": 123.6, "tol": {"abs": 1}} | correct | recomputed from the mistake its feedback line names (l6.*, mc.power.*, mc.miss25) |
| `screens[9].widget.wrong[1]` | slip root: {"value": 49.7, "tol": {"abs": 0.5}} | correct | recomputed from the mistake its feedback line names (l6.*, mc.power.*, mc.miss25) |
| `screens[9].widget.wrong[2]` | slip flipped: {"value": 0.0155, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (l6.*, mc.power.*, mc.miss25) |
| `screens[9].hints[0].text` | Work out $\sigma/\delta$ first, in the same units. | correct | method of the screen, consistent with its key; S |
| `screens[9].hints[1].text` | $\sigma/\delta = 1/0.05 = 20$. | correct | method of the screen, consistent with its key; S |
| `screens[9].hints[2].text` | $n = 6.18 \times 20^2 = 6.18 \times 400$. | correct | method of the screen, consistent with its key; S |
| `screens[9].feedback.correct` | $n = 6.18 \times 400 = 2{,}472$ days: almost ten years. | correct | read against the option or slip value it answers; S |
| `screens[9].feedback.generic` | Not quite right. Square $\sigma/\delta$ and multiply by 6.18. | correct | read against the option or slip value it answers; S |
| `screens[9].feedback.byKey.no-square` | You multiplied by $\sigma/\delta = 20$. The formula squares it. | correct | read against the option or slip value it answers; S |
| `screens[9].feedback.byKey.root` | That is $\sqrt n$. Square it to get the number of days. | correct | read against the option or slip value it answers; S |
| `screens[9].feedback.byKey.flipped` | You used $\delta/\sigma$. A small edge needs many days, so the ratio is $\sigma/\delta = 20$. | correct | read against the option or slip value it answers; S |
| `screens[9].explain.text` | $n = 6.18 \times (1/0.05)^2 = 6.18 \times 400 = 2{,}472$ days, about 9.8 years of 252 trading days. The canva… | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `screens[9].explain.canvas.caption` | 400 days: power = 0.26 | correct | figures recomputed (l6.*, mc.power.*, mc.miss25); labels read against the canvas state |
| `summary.ideas[0]` | Power is the chance a test rejects $H_0$ when the effect is real: $1 - \beta$. | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `summary.ideas[1]` | Power grows with $\delta\sqrt n/\sigma$: a bigger effect, more data or less noise. With no effect it equals $… | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `summary.ideas[2]` | For 80% power at 5%, $n = 6.18\,(\sigma/\delta)^2$: halving the effect quadruples the data. | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `summary.formula.name` | Power of a one-sided z test | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `summary.formula.tex` | 1 - \beta = \Phi\left(\dfrac{\delta\sqrt n}{\sigma} - z_\alpha\right) | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `summary.formula.note` | Sample size for power $1 - \beta$: $n = \left((z_\alpha + z_\beta)\,\sigma/\delta\right)^2$. | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `summary.trap` | Not significant is not the same as no effect. With low power, missing a real effect is the likely outcome. | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `quiz[0].prose` | The execution test has power 0.639 with 100 orders. With 200 orders, $H_1$ is centred at $0.2\sqrt{200} = 2.8… | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `quiz[0].question` | What is the power with 200 orders? | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `quiz[0].widget.answer` | key 0.882 tol {"abs": 0.002} | correct | recomputed from the item (l6.*, mc.power.*, mc.miss25); S |
| `quiz[0].widget.accept` | 0.882 ± 0.002 | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `quiz[0].widget.wrong[0]` | slip doubled: {"value": 1.278, "tol": {"abs": 0.01}} | correct | recomputed from the mistake its feedback line names (l6.*, mc.power.*, mc.miss25) |
| `quiz[0].widget.wrong[1]` | slip old: {"value": 0.639, "tol": {"abs": 0.002}} | correct | recomputed from the mistake its feedback line names (l6.*, mc.power.*, mc.miss25) |
| `quiz[0].widget.wrong[2]` | slip beta: {"value": 0.118, "tol": {"abs": 0.002}} | correct | recomputed from the mistake its feedback line names (l6.*, mc.power.*, mc.miss25) |
| `quiz[0].feedback.correct` | Power $= \Phi(2.828 - 1.645) = 0.882$. | correct | read against the option or slip value it answers; S |
| `quiz[0].feedback.generic` | Not quite right. Subtract the cut-off from the new centre, then use $\Phi$. | correct | read against the option or slip value it answers; S |
| `quiz[0].feedback.byKey.doubled` | You doubled the power with the data. Power is a chance, at most 1, and it grows with $\sqrt n$ through $\Phi$. | correct | read against the option or slip value it answers; S |
| `quiz[0].feedback.byKey.beta` | 0.118 is $\beta$. Power is $1 - \beta$. | correct | read against the option or slip value it answers; S |
| `quiz[0].feedback.byKey.old` | 0.639 is the power at 100 orders. With 200 the centre moves out to 2.828. | correct | read against the option or slip value it answers; S |
| `quiz[0].explain.text` | Doubling $n$ moves the centre by a factor of $\sqrt 2$, from 2 to 2.828. Power rises from 0.639 to $\Phi(1.18… | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `quiz[1].prose` | A new order router may raise the fill rate from 60% to 61%. Each order fills or not, so $\sigma = \sqrt{0.6 \… | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `quiz[1].question` | About how many orders does the test need? Use $n = 6.18\,(\sigma/\delta)^2$. | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `quiz[1].widget.answer` | key 14832 tol {"rel": 0.01} | correct | recomputed from the item (l6.*, mc.power.*, mc.miss25); S |
| `quiz[1].widget.accept` | About 14,800 orders ($6.18 \times 0.24 / 0.0001$) | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `quiz[1].widget.wrong[0]` | slip no-square: {"value": 303, "tol": {"rel": 0.02}} | correct | recomputed from the mistake its feedback line names (l6.*, mc.power.*, mc.miss25) |
| `quiz[1].widget.wrong[1]` | slip delta-unsquared: {"value": 148, "tol": {"rel": 0.02}} | correct | recomputed from the mistake its feedback line names (l6.*, mc.power.*, mc.miss25) |
| `quiz[1].feedback.correct` | $n = 6.18 \times 0.24/0.01^2 \approx 14{,}800$ orders. | correct | read against the option or slip value it answers; S |
| `quiz[1].feedback.generic` | Not quite right. With $\delta = 0.01$, square $\sigma/\delta = 49$ and multiply by 6.18. | correct | read against the option or slip value it answers; S |
| `quiz[1].feedback.byKey.no-square` | You multiplied by $\sigma/\delta$ without squaring it. | correct | read against the option or slip value it answers; S |
| `quiz[1].feedback.byKey.delta-unsquared` | You divided $\sigma^2$ by $\delta$, not by $\delta^2$. | correct | read against the option or slip value it answers; S |
| `quiz[1].explain.text` | $\sigma^2 = 0.24$ and $\delta^2 = 0.0001$, so $n = 6.18 \times 2{,}400 \approx 14{,}832$ orders. A one-point … | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `quiz[2].prose` | A test needs 400 days to detect a mean return of 0.1% a day with 80% power. | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `quiz[2].question` | How many days does it need to detect 0.05% a day with the same power and sd? | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `quiz[2].widget.answer` | key 1600 tol {"abs": 0} | correct | recomputed from the item (l6.*, mc.power.*, mc.miss25); S |
| `quiz[2].widget.accept` | 1,600 | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `quiz[2].widget.wrong[0]` | slip doubled: {"value": 800, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (l6.*, mc.power.*, mc.miss25) |
| `quiz[2].widget.wrong[1]` | slip same: {"value": 400, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (l6.*, mc.power.*, mc.miss25) |
| `quiz[2].widget.wrong[2]` | slip halved: {"value": 200, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (l6.*, mc.power.*, mc.miss25) |
| `quiz[2].feedback.correct` | Half the effect needs four times the data: 1,600 days. | correct | read against the option or slip value it answers; S |
| `quiz[2].feedback.generic` | Not quite right. $n$ grows with $(\sigma/\delta)^2$. | correct | read against the option or slip value it answers; S |
| `quiz[2].feedback.byKey.doubled` | You doubled $n$ for half the effect. $n$ depends on $1/\delta^2$, so it quadruples. | correct | read against the option or slip value it answers; S |
| `quiz[2].feedback.byKey.halved` | A smaller effect is harder to see, so it needs more data, not less. | correct | read against the option or slip value it answers; S |
| `quiz[2].feedback.byKey.same` | You kept 400 days. A smaller effect is harder to see, so it needs more days, not the same. | correct | read against the option or slip value it answers; S |
| `quiz[2].explain.text` | $n \propto (\sigma/\delta)^2$, so halving $\delta$ multiplies $n$ by 4: $400 \times 4 = 1{,}600$ days. | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `quiz[3].prose` | The execution test has 100 orders and power 0.639 at $\alpha = 0.05$. The desk relaxes the test to $\alpha = … | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `quiz[3].question` | What happens to the power? | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |
| `quiz[3].widget.options[0].text` | KEY It rises, to $\Phi(2 - 1.282) = 0.764$ | correct | recomputed from the item (l6.*, mc.power.*, mc.miss25); S |
| `quiz[3].widget.options[1].text` | option It falls, because the test is weaker | correct | recomputed from the mistake its feedback line names (l6.*, mc.power.*, mc.miss25) |
| `quiz[3].widget.options[1].why` | A lower cut-off rejects more often, under $H_1$ as well as under $H_0$. | correct | read against the option or slip value it answers; S |
| `quiz[3].widget.options[2].text` | option It stays at 0.639: power depends only on $n$ | correct | recomputed from the mistake its feedback line names (l6.*, mc.power.*, mc.miss25) |
| `quiz[3].widget.options[2].why` | Power depends on the cut-off too. Moving it left adds $H_1$ area past it. | correct | read against the option or slip value it answers; S |
| `quiz[3].widget.options[3].text` | option It becomes 0.90, which is $1 - \alpha$ | correct | recomputed from the mistake its feedback line names (l6.*, mc.power.*, mc.miss25) |
| `quiz[3].widget.options[3].why` | $1 - \alpha$ is the chance of keeping a true $H_0$. Power is measured under $H_1$. | correct | read against the option or slip value it answers; S |
| `quiz[3].feedback.correct` | A lower cut-off buys power with more false alarms. | correct | read against the option or slip value it answers; S |
| `quiz[3].feedback.generic` | Not quite right. Move the cut-off to 1.282 and find the $H_1$ area past it. | correct | read against the option or slip value it answers; S |
| `quiz[3].explain.text` | Power $= \Phi(2 - 1.282) = \Phi(0.718) = 0.764$. The price is $\alpha$ doubling to 0.10. Power and $\alpha$ r… | correct | S; figures recomputed (l6.*, mc.power.*, mc.miss25) |

## l7-what-p-is-not (226 rows)

S = Wasserstein and Lazar (2016); Ioannidis (2005) for the share of significant results that are true; Bayes in odds form.

| JSON path | claim | verdict | basis |
|---|---|---|---|
| `objectives[0]` | Spot the common misreadings of a p-value. | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[0].prose` | A backtest of a new strategy gives $p = 0.03$ against $H_0$: no edge. Here are five readings of that number. | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[0].canvas.params.rows[0]` | If the strategy had no edge, a result at least this strong would turn up 3% of the time. | correct | figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect); labels read against the canvas state |
| `screens[0].canvas.params.rows[1]` | There is a 3% chance the strategy has no edge. | correct | figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect); labels read against the canvas state |
| `screens[0].canvas.params.rows[2]` | There is a 97% chance the strategy has a real edge. | correct | figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect); labels read against the canvas state |
| `screens[0].canvas.params.rows[3]` | The strategy's edge must be large. | correct | figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect); labels read against the canvas state |
| `screens[0].canvas.params.rows[4]` | Among many strategies with no edge, about 3% would look at least this good. | correct | figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect); labels read against the canvas state |
| `screens[0].question` | Tap every statement that is true. | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[0].widget.answer` | key ["r0", "r4"] | correct | recomputed from the item (l7.*, mc.ppv.*, mc.tiny.effect); S |
| `screens[0].widget.wrong[0]` | slip all-but-size: {"set": ["r0", "r1", "r2", "r4"]} | correct | recomputed from the mistake its feedback line names (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[0].hints[0].text` | A $p$-value is worked out assuming $H_0$ is true. Which statements assume that? | correct | method of the screen, consistent with its key; S |
| `screens[0].hints[1].text` | Two statements describe a world with no edge. The others claim something about the strategy itself. | correct | method of the screen, consistent with its key; S |
| `screens[0].hints[2].text` | Tap the first and the last. Each says how often a strategy with no edge would look this good. | correct | method of the screen, consistent with its key; S |
| `screens[0].feedback.correct` | Both true statements assume no edge and ask how often data look this good. | correct | read against the option or slip value it answers; S |
| `screens[0].feedback.generic` | Not quite right. Keep only statements that assume $H_0$ and talk about the data. | correct | read against the option or slip value it answers; S |
| `screens[0].feedback.byKey.all-but-size` | You tapped the two readings that turn $p$ into a chance about the strategy. $p$ assumes no edge; it does not … | correct | read against the option or slip value it answers; S |
| `screens[0].feedback.byKey.r1` | You read $p$ as the chance $H_0$ is true. $p$ assumes $H_0$ and asks how surprising the data are. | correct | read against the option or slip value it answers; S |
| `screens[0].feedback.byKey.r2` | You took $1 - p$ as the chance the edge is real. That needs to know how common real edges are. | correct | read against the option or slip value it answers; S |
| `screens[0].feedback.byKey.r3` | A small $p$ can come from a tiny edge measured on lots of data. $p$ mixes size with sample size. | correct | read against the option or slip value it answers; S |
| `screens[0].feedback.byKey.r0` | Tap the first statement too: it is the definition of $p$. | correct | read against the option or slip value it answers; S |
| `screens[0].feedback.byKey.r4` | The last statement is true as well. It is the definition, read across many strategies with no edge. | correct | read against the option or slip value it answers; S |
| `screens[0].explain.text` | $p$ is a chance computed in a world where $H_0$ holds: how often data would look at least this good. The firs… | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[1].prose` | A research team tests 1,000 ideas a year. Each test has $\alpha = 0.05$ and power 0.8. The bars count the sig… | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[1].canvas.derive.caption` | {{round(b*100)}}% of ideas real: share of significant results that are real = {{fixed(0.8*b/(0.8*b+0.05*(1-b)… | correct | figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect); labels read against the canvas state |
| `screens[1].question` | As real ideas get rarer, what happens to the share of significant results that are real? | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[1].widget.options[0].text` | KEY It falls, and quickly once real ideas are rare | correct | recomputed from the item (l7.*, mc.ppv.*, mc.tiny.effect); S |
| `screens[1].widget.options[1].text` | option It stays near 95%, because $\alpha = 0.05$ | correct | recomputed from the mistake its feedback line names (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[1].widget.options[1].why` | You read $1 - \alpha$ as the share of significant results that are real. Watch the caption as you drag left. | correct | read against the option or slip value it answers; S |
| `screens[1].widget.options[2].text` | option It stays at 80%, the power | correct | recomputed from the mistake its feedback line names (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[1].widget.options[2].why` | Power is the share of real ideas that pass. The caption asks the reverse: the share of passes that are real. | correct | read against the option or slip value it answers; S |
| `screens[1].widget.options[3].text` | option It rises, because fewer ideas means fewer mistakes | correct | recomputed from the mistake its feedback line names (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[1].widget.options[3].why` | Fewer real ideas leaves more noise to pass by luck. Drag to 1% and read the caption. | correct | read against the option or slip value it answers; S |
| `screens[1].feedback.correct` | Rare real ideas leave the noise bar to dominate. | correct | read against the option or slip value it answers; S |
| `screens[1].feedback.generic` | Not quite right. Drag from 30% down to 1% and watch the caption. | correct | read against the option or slip value it answers; S |
| `screens[1].explain.text` | At 30% real, 240 of the 275 significant results are real. At 1%, only 8 of 57.5 are. The test is the same; on… | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[2].prose` | The $p$-value is $P(\text{data this extreme} \mid H_0)$. What we usually want is the reverse, $P(H_0 \mid \te… | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[2].canvas.state.values` | drawn values {"real": 80, "noise": 45} | correct | figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect); labels read against the canvas state |
| `screens[2].question` | What is $P(H_0 \mid \text{significant})$? | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[2].widget.answer` | key 0.36 tol {"abs": 0.003} | correct | recomputed from the item (l7.*, mc.ppv.*, mc.tiny.effect); S |
| `screens[2].widget.accept` | 0.36 (45 of 125) | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[2].widget.wrong[0]` | slip alpha: {"value": 0.05, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[2].widget.wrong[1]` | slip real: {"value": 0.64, "tol": {"abs": 0.003}} | correct | recomputed from the mistake its feedback line names (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[2].widget.wrong[2]` | slip prior: {"value": 0.9, "tol": {"abs": 0.003}} | correct | recomputed from the mistake its feedback line names (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[2].hints[0].text` | Count the significant results in each bar. | correct | method of the screen, consistent with its key; S |
| `screens[2].hints[1].text` | There are $80 + 45 = 125$ significant results. Which of them have no edge? | correct | method of the screen, consistent with its key; S |
| `screens[2].hints[2].text` | $P(H_0 \mid \text{significant}) = 45/125$. | correct | method of the screen, consistent with its key; S |
| `screens[2].feedback.correct` | 45 of the 125 significant results have no edge: 0.36. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.generic` | Not quite right. Divide the no-edge bar by both bars together. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.byKey.alpha` | You took $\alpha$ as $P(H_0 \mid \text{significant})$. That turns the conditional round: $\alpha$ is $P(\text… | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.byKey.real` | 0.64 is the share that are real. The question asks for the share with no edge. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.byKey.prior` | 0.9 is the share of all ideas with no edge, before any test. Use only the significant ones. | correct | read against the option or slip value it answers; S |
| `screens[2].explain.text` | Of 125 significant results, 45 come from no edge, so $P(H_0 \mid \text{sig}) = 0.36$, not 0.05. In odds form,… | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[3].prose` | The team switches to data-mined signals, where only 1 in 100 is real. One passes the 5% test. A colleague say… | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[3].canvas.state.values` | drawn values {"real": 8, "noise": 49.5} | correct | figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect); labels read against the canvas state |
| `screens[3].question` | What is $P(\text{real} \mid \text{significant})$ now? | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[3].widget.answer` | key 0.139 tol {"abs": 0.002} | correct | recomputed from the item (l7.*, mc.ppv.*, mc.tiny.effect); S |
| `screens[3].widget.accept` | 0.139 (8 of 57.5) | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[3].widget.wrong[0]` | slip one-minus-p: {"value": 0.95, "tol": {"abs": 0.003}} | correct | recomputed from the mistake its feedback line names (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[3].widget.wrong[1]` | slip old: {"value": 0.64, "tol": {"abs": 0.003}} | correct | recomputed from the mistake its feedback line names (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[3].widget.wrong[2]` | slip power: {"value": 0.8, "tol": {"abs": 0.003}} | correct | recomputed from the mistake its feedback line names (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[3].hints[0].text` | Per 1,000 signals, how many are real, and how many of those pass? | correct | method of the screen, consistent with its key; S |
| `screens[3].hints[1].text` | 10 are real and 8 pass. Of the 990 with no edge, $0.05 \times 990 = 49.5$ pass. | correct | method of the screen, consistent with its key; S |
| `screens[3].hints[2].text` | $P(\text{real} \mid \text{sig}) = 8/(8 + 49.5)$. | correct | method of the screen, consistent with its key; S |
| `screens[3].feedback.correct` | $8/57.5 = 0.139$: most passes are noise. | correct | read against the option or slip value it answers; S |
| `screens[3].feedback.generic` | Not quite right. Divide the real passes by all the passes. | correct | read against the option or slip value it answers; S |
| `screens[3].feedback.byKey.one-minus-p` | You took $1 - p$ as the chance the signal is real. With 1 in 100 real, the noise passes swamp the real ones. | correct | read against the option or slip value it answers; S |
| `screens[3].feedback.byKey.old` | 0.64 was for a 10% base rate. Here only 1% of signals are real. | correct | read against the option or slip value it answers; S |
| `screens[3].feedback.byKey.power` | 0.8 is the chance a real signal passes. You want the chance a pass is real. | correct | read against the option or slip value it answers; S |
| `screens[3].explain.text` | Prior odds 1:99 times the ratio 16 give 16:99, so $P(\text{real} \mid \text{sig}) = 16/115 = 0.139$. The coll… | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[4].prose` | Two backtests on the same idea. One gives $p = 0.049$ and the other $p = 0.051$. Their one-sided $z$ statisti… | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[4].canvas.params.functions` | curves exp(-x^2/2)/sqrt(2*pi) | correct | figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect); labels read against the canvas state |
| `screens[4].canvas.state.vlines` | labels 0.049; 0.051 | correct | figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect); labels read against the canvas state |
| `screens[4].question` | What does the evidence say about the two backtests? | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[4].widget.options[0].text` | KEY They are almost equally strong: the $z$ values differ by 0.02 | correct | recomputed from the item (l7.*, mc.ppv.*, mc.tiny.effect); S |
| `screens[4].widget.options[1].text` | option The first shows an edge and the second does not | correct | recomputed from the mistake its feedback line names (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[4].widget.options[1].why` | You let the 0.05 line split two results that are nearly equal. Evidence does not jump at 0.05. | correct | read against the option or slip value it answers; S |
| `screens[4].widget.options[2].text` | option The second should be dropped from the report | correct | recomputed from the mistake its feedback line names (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[4].widget.options[2].why` | A $p$ of 0.051 is almost the same evidence as 0.049. Report both, with their effect sizes. | correct | read against the option or slip value it answers; S |
| `screens[4].widget.options[3].text` | option The first has a 95.1% chance of being real | correct | recomputed from the mistake its feedback line names (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[4].widget.options[3].why` | That reads $1 - p$ as the chance the edge is real, which needs a base rate. | correct | read against the option or slip value it answers; S |
| `screens[4].hints[0].text` | Look at where the two lines sit on the $z$ axis. | correct | method of the screen, consistent with its key; S |
| `screens[4].hints[1].text` | The lines are 0.02 apart on a curve whose sd is 1. | correct | method of the screen, consistent with its key; S |
| `screens[4].hints[2].text` | Two $z$ values 0.02 apart are practically the same evidence. Only the 0.05 rule treats them differently. | correct | method of the screen, consistent with its key; S |
| `screens[4].feedback.correct` | 0.049 and 0.051 are the same evidence, rounded to a rule. | correct | read against the option or slip value it answers; S |
| `screens[4].feedback.generic` | Not quite right. Compare the two $z$ values, not the side of 0.05 they fall on. | correct | read against the option or slip value it answers; S |
| `screens[4].explain.text` | The two lines nearly coincide: $z = 1.655$ against 1.635. A threshold is a decision rule, not a law of nature… | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[5].prose` | A factor earns 0.01% a day on average, with an sd of 1%. The study pools 100,000 stock-days. | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[5].canvas.params.functions` | curves exp(-x^2/2)/sqrt(2*pi) | correct | figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect); labels read against the canvas state |
| `screens[5].question` | What is $z = \bar x/(s/\sqrt n)$? | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[5].widget.answer` | key 3.162 tol {"abs": 0.01} | correct | recomputed from the item (l7.*, mc.ppv.*, mc.tiny.effect); S |
| `screens[5].widget.accept` | 3.16 ± 0.01 | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[5].widget.wrong[0]` | slip no-n: {"value": 0.01, "tol": {"abs": 0.0005}} | correct | recomputed from the mistake its feedback line names (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[5].widget.wrong[1]` | slip n-not-root: {"value": 1000, "tol": {"abs": 1}} | correct | recomputed from the mistake its feedback line names (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[5].widget.wrong[2]` | slip percent-mix: {"value": 316.2, "tol": {"abs": 1}} | correct | recomputed from the mistake its feedback line names (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[5].hints[0].text` | Write the mean and sd as decimals: 0.0001 and 0.01. | correct | method of the screen, consistent with its key; S |
| `screens[5].hints[1].text` | The standard error is $0.01/\sqrt{100{,}000} = 0.0000316$. | correct | method of the screen, consistent with its key; S |
| `screens[5].hints[2].text` | $z = 0.0001 / 0.0000316 = 3.16$. | correct | method of the screen, consistent with its key; S |
| `screens[5].feedback.correct` | $z = 3.16$, so $p \approx 0.0008$: highly significant. | imprecise | finding 9: 0.0008 is the one-sided p for z = 3.162; two-sided it is 0.0016 (script l7.s5.p1); the side is not stated |
| `screens[5].feedback.generic` | Not quite right. Divide the mean by $s/\sqrt n$. | correct | read against the option or slip value it answers; S |
| `screens[5].feedback.byKey.no-n` | You divided the mean by $s$ alone. The standard error is $s/\sqrt n$. | correct | read against the option or slip value it answers; S |
| `screens[5].feedback.byKey.n-not-root` | You divided $s$ by $n$. The standard error uses $\sqrt n$. | correct | read against the option or slip value it answers; S |
| `screens[5].feedback.byKey.percent-mix` | You mixed per cent and decimals: write 0.01% as 0.0001 and 1% as 0.01. | correct | read against the option or slip value it answers; S |
| `screens[5].explain.text` | $z = 0.0001/(0.01/\sqrt{100{,}000}) = 3.16$, so $p \approx 0.0008$. Yet the edge is 1 basis point a day, less… | imprecise | finding 9: 0.0008 is the one-sided p for z = 3.162; two-sided it is 0.0016 (script l7.s5.p1); the side is not stated |
| `screens[5].explain.canvas.vlines` | labels z = 3.16 | correct | figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect); labels read against the canvas state |
| `screens[6].prose` | A vendor's backtest of a signal reports $p = 0.05$. The sales deck says: “There is only a 5% chance this resu… | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[6].canvas.params.functions` | curves exp(-x^2/2)/sqrt(2*pi) | correct | figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect); labels read against the canvas state |
| `screens[6].canvas.state.caption` | $P(z > 1.645 \mid H_0) = 0.05$ | correct | figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect); labels read against the canvas state |
| `screens[6].question` | Which reading of $p = 0.05$ is correct? | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[6].widget.options[0].text` | KEY If the signal had no edge, a result at least this strong would appear 5% of the time | correct | recomputed from the item (l7.*, mc.ppv.*, mc.tiny.effect); S |
| `screens[6].widget.options[1].text` | option There is a 5% chance the result is due to chance | correct | recomputed from the mistake its feedback line names (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[6].widget.options[1].why` | That is $P(H_0 \mid \text{data})$, the conditional turned round. $p$ is $P(\text{data this extreme} \mid H_0)… | correct | read against the option or slip value it answers; S |
| `screens[6].widget.options[2].text` | option There is a 95% chance the signal works | correct | recomputed from the mistake its feedback line names (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[6].widget.options[2].why` | That reads $1 - p$ as a chance about the signal. It needs the base rate and the power. | correct | read against the option or slip value it answers; S |
| `screens[6].widget.options[3].text` | option A repeat backtest would be significant 95% of the time | correct | recomputed from the mistake its feedback line names (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[6].widget.options[3].why` | Repeat success depends on the power, not on $1 - p$. | correct | read against the option or slip value it answers; S |
| `screens[6].hints[0].text` | The shaded tail is computed under which hypothesis? | correct | method of the screen, consistent with its key; S |
| `screens[6].hints[1].text` | The whole curve assumes $H_0$. So $p$ is a chance about data, given $H_0$. | correct | method of the screen, consistent with its key; S |
| `screens[6].hints[2].text` | Pick the option that starts by assuming no edge and then talks about how strong results look. | correct | method of the screen, consistent with its key; S |
| `screens[6].feedback.correct` | $p$ assumes no edge and measures how surprising the data are. | correct | read against the option or slip value it answers; S |
| `screens[6].feedback.generic` | Not quite right. $p$ is computed on the $H_0$ curve, so it assumes $H_0$. | correct | read against the option or slip value it answers; S |
| `screens[6].feedback.byKey.due-to-chance` | You read $p$ as the chance that chance explains the result, which is $P(H_0 \mid \text{data})$. With 10% of i… | correct | read against the option or slip value it answers; S |
| `screens[6].explain.text` | The shaded tail is $P(\text{data this extreme} \mid H_0)$. “The chance it is due to chance” is $P(H_0 \mid \t… | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[7].prose` | You turned $p$ round with base rates. For a significant result, Bayes in odds form gives $$\frac{P(\text{real… | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[7].question` | A test has power 0.5 and $\alpha = 0.05$; prior odds on a real effect are 1:4. What is $P(\text{real} \mid \t… | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[7].widget.answer` | key 0.714 tol {"abs": 0.002} | correct | recomputed from the item (l7.*, mc.ppv.*, mc.tiny.effect); S |
| `screens[7].widget.accept` | 0.714 (odds 10:4) | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[7].widget.wrong[0]` | slip one-minus-alpha: {"value": 0.95, "tol": {"abs": 0.003}} | correct | recomputed from the mistake its feedback line names (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[7].widget.wrong[1]` | slip power: {"value": 0.5, "tol": {"abs": 0.003}} | correct | recomputed from the mistake its feedback line names (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[7].widget.wrong[2]` | slip no-prior: {"value": 0.909, "tol": {"abs": 0.003}} | correct | recomputed from the mistake its feedback line names (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[7].feedback.correct` | Ratio $0.5/0.05 = 10$, odds $10{:}4$, so $10/14 = 0.714$. | correct | read against the option or slip value it answers; S |
| `screens[7].feedback.generic` | Not quite right. Multiply the prior odds by power over $\alpha$, then turn odds into a chance. | correct | read against the option or slip value it answers; S |
| `screens[7].feedback.byKey.one-minus-alpha` | 0.95 is $1 - \alpha$. It ignores both the prior and the power. | correct | read against the option or slip value it answers; S |
| `screens[7].feedback.byKey.power` | 0.5 is the power, $P(\text{sig} \mid \text{real})$. You want the reverse. | correct | read against the option or slip value it answers; S |
| `screens[7].feedback.byKey.no-prior` | You used odds 10:1, leaving out the prior odds 1:4. | correct | read against the option or slip value it answers; S |
| `screens[7].explain.text` | The likelihood ratio is $0.5/0.05 = 10$. Prior odds 1:4 become 10:4, so $P(\text{real} \mid \text{sig}) = 10/… | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[8].prose` | An abstract reads: “We test momentum with 20 lookback windows. The best window earns 4% a year, with $p = 0.0… | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[8].canvas.params.rows[0]` | 1 month / 1.1% / 0.52 | correct | figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect); labels read against the canvas state |
| `screens[8].canvas.params.rows[1]` | 6 months / 2.0% / 0.31 | correct | figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect); labels read against the canvas state |
| `screens[8].canvas.params.rows[2]` | 9 months / 4.0% / 0.03 | correct | figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect); labels read against the canvas state |
| `screens[8].canvas.params.rows[3]` | 12 months / 0.4% / 0.84 | correct | figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect); labels read against the canvas state |
| `screens[8].canvas.params.rows[4]` | 16 others / ? / ? | correct | figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect); labels read against the canvas state |
| `screens[8].question` | What is the main problem with that $p = 0.03$? | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[8].widget.options[0].text` | KEY The window was chosen after looking, so $p$ no longer means what it says | correct | recomputed from the item (l7.*, mc.ppv.*, mc.tiny.effect); S |
| `screens[8].widget.options[1].text` | option 0.03 is too close to 0.05 to count | correct | recomputed from the mistake its feedback line names (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[8].widget.options[1].why` | That is the 0.049 against 0.051 worry. The bigger issue is that 20 windows were tried. | correct | read against the option or slip value it answers; S |
| `screens[8].widget.options[2].text` | option There is a 3% chance momentum is noise | correct | recomputed from the mistake its feedback line names (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[8].widget.options[2].why` | That turns the conditional round again. And it ignores the 19 other tries. | correct | read against the option or slip value it answers; S |
| `screens[8].widget.options[3].text` | option 4% a year is too small to matter | correct | recomputed from the mistake its feedback line names (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[8].widget.options[3].why` | 4% a year can matter. The question is whether it is real after 20 tries. | correct | read against the option or slip value it answers; S |
| `screens[8].hints[0].text` | If momentum had no edge at all, would the best of 20 windows still look good? | correct | method of the screen, consistent with its key; S |
| `screens[8].hints[1].text` | Each window has a 5% chance of $p < 0.05$ by luck. There were 20 chances. | correct | method of the screen, consistent with its key; S |
| `screens[8].hints[2].text` | Picking the best of 20 after looking makes a small $p$ likely even with no edge. | correct | method of the screen, consistent with its key; S |
| `screens[8].feedback.correct` | Choosing after looking breaks the meaning of $p$. | correct | read against the option or slip value it answers; S |
| `screens[8].feedback.generic` | Not quite right. Ask how the reported window was chosen. | correct | read against the option or slip value it answers; S |
| `screens[8].explain.text` | If the 20 windows were independent and all noise, $P(\text{at least one } p < 0.05) = 1 - 0.95^{20} = 0.64$. … | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[9].prose` | A vendor says its signal is “99% significant”, meaning $p = 0.01$. Before paying, you ask for more. | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[9].canvas.params.functions` | curves exp(-x^2/2)/sqrt(2*pi) | correct | figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect); labels read against the canvas state |
| `screens[9].canvas.state.caption` | $p = 0.01$: $z = 2.33$ on the $H_0$ curve | correct | figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect); labels read against the canvas state |
| `screens[9].question` | Which requests would actually help? Select all that apply. | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[9].widget.options[0].text` | KEY The average edge per trade, with a confidence interval | correct | recomputed from the item (l7.*, mc.ppv.*, mc.tiny.effect); S |
| `screens[9].widget.options[1].text` | KEY How many signals they tried before this one | correct | recomputed from the item (l7.*, mc.ppv.*, mc.tiny.effect); S |
| `screens[9].widget.options[2].text` | KEY Results on data the signal was not built on | correct | recomputed from the item (l7.*, mc.ppv.*, mc.tiny.effect); S |
| `screens[9].widget.options[3].text` | option A smaller $p$ from a longer backtest of the same idea | correct | recomputed from the mistake its feedback line names (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[9].widget.options[3].why` | A smaller $p$ can come from a tiny edge on more data. It says nothing about size or the number of tries. | correct | read against the option or slip value it answers; S |
| `screens[9].widget.options[4].text` | option Written confirmation of a 99% chance the signal works | correct | recomputed from the mistake its feedback line names (l7.*, mc.ppv.*, mc.tiny.effect) |
| `screens[9].widget.options[4].why` | No $p$-value gives that. It would need the base rate of working signals. | correct | read against the option or slip value it answers; S |
| `screens[9].hints[0].text` | $p$ hides two things: how big the edge is, and how many ideas were tried. | correct | method of the screen, consistent with its key; S |
| `screens[9].hints[1].text` | An interval shows the size; the number of tries shows how much luck was involved. | correct | method of the screen, consistent with its key; S |
| `screens[9].hints[2].text` | Ask for the effect with a confidence interval, the number of things tried, and out-of-sample results. | correct | method of the screen, consistent with its key; S |
| `screens[9].feedback.correct` | Size with its uncertainty, the number of tries, and fresh data. | correct | read against the option or slip value it answers; S |
| `screens[9].feedback.generic` | Not quite right. Pick the requests that reveal the edge's size or how much searching was done. | correct | read against the option or slip value it answers; S |
| `screens[9].explain.text` | A confidence interval says how big the edge might be, which $p$ cannot. The number of tries says how much luc… | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `summary.ideas[0]` | A $p$-value is $P(\text{data at least this extreme} \mid H_0)$. It is not $P(H_0 \mid \text{data})$, and $1 -… | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `summary.ideas[1]` | Turning it round needs the base rate and the power: posterior odds = (power / $\alpha$) × prior odds. | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `summary.ideas[2]` | $p$ says nothing about size and does not jump at 0.05. It loses its meaning when the test is chosen after loo… | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `summary.formula.name` | Odds after a significant result | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `summary.formula.tex` | \dfrac{P(\text{real} \mid \text{sig})}{P(H_0 \mid \text{sig})} = \dfrac{1 - \beta}{\alpha} \times \dfrac{P(\t… | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `summary.formula.note` | Ask for the effect size with a confidence interval, and the number of things tried. | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `summary.trap` | “A 5% chance the result is due to chance” turns the conditional round. $p$ assumes $H_0$; it does not measure… | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `quiz[0].prose` | A backtest with power 0.3 for the edge we care about gives $p = 0.4$. | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `quiz[0].question` | Which conclusion is justified? | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `quiz[0].widget.options[0].text` | KEY The test is inconclusive: it would miss that edge 70% of the time | correct | recomputed from the item (l7.*, mc.ppv.*, mc.tiny.effect); S |
| `quiz[0].widget.options[1].text` | option The signal has no edge | correct | recomputed from the mistake its feedback line names (l7.*, mc.ppv.*, mc.tiny.effect) |
| `quiz[0].widget.options[1].why` | You read non-significance as no effect. With power 0.3, a miss is the usual outcome even for a real edge. | correct | read against the option or slip value it answers; S |
| `quiz[0].widget.options[2].text` | option There is a 60% chance the signal has no edge | correct | recomputed from the mistake its feedback line names (l7.*, mc.ppv.*, mc.tiny.effect) |
| `quiz[0].widget.options[2].why` | You turned $1 - p$ into a chance about the signal. $p$ cannot give that. | correct | read against the option or slip value it answers; S |
| `quiz[0].widget.options[3].text` | option There is a 40% chance the signal is real | correct | recomputed from the mistake its feedback line names (l7.*, mc.ppv.*, mc.tiny.effect) |
| `quiz[0].widget.options[3].why` | $p$ is not a chance that the signal is real. | correct | read against the option or slip value it answers; S |
| `quiz[0].feedback.correct` | Low power makes a miss uninformative. | correct | read against the option or slip value it answers; S |
| `quiz[0].feedback.generic` | Not quite right. Ask how often a real edge would also give a non-significant result. | correct | read against the option or slip value it answers; S |
| `quiz[0].explain.text` | With power 0.3, a real edge gives a non-significant result 70% of the time. So $p = 0.4$ cannot tell a real e… | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `quiz[1].prose` | In one field, 20% of tested ideas are real. A test with power 0.8 and $\alpha = 0.05$ gives a significant res… | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `quiz[1].question` | What is $P(\text{real} \mid \text{significant})$? | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `quiz[1].widget.answer` | key 0.8 tol {"abs": 0.003} | correct | recomputed from the item (l7.*, mc.ppv.*, mc.tiny.effect); S |
| `quiz[1].widget.accept` | 0.8 (odds 16:4) | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `quiz[1].widget.wrong[0]` | slip one-minus-alpha: {"value": 0.95, "tol": {"abs": 0.003}} | correct | recomputed from the mistake its feedback line names (l7.*, mc.ppv.*, mc.tiny.effect) |
| `quiz[1].widget.wrong[1]` | slip prior: {"value": 0.2, "tol": {"abs": 0.003}} | correct | recomputed from the mistake its feedback line names (l7.*, mc.ppv.*, mc.tiny.effect) |
| `quiz[1].feedback.correct` | Odds $16 \times 1{:}4 = 16{:}4$, so 0.8. | correct | read against the option or slip value it answers; S |
| `quiz[1].feedback.generic` | Not quite right. Multiply prior odds 1:4 by $0.8/0.05$. | correct | read against the option or slip value it answers; S |
| `quiz[1].feedback.byKey.one-minus-alpha` | 0.95 is $1 - \alpha$, which ignores the base rate. | correct | read against the option or slip value it answers; S |
| `quiz[1].feedback.byKey.prior` | 0.2 is the share real before the test. A pass raises it. | correct | read against the option or slip value it answers; S |
| `quiz[1].explain.text` | $\dfrac{0.8 \times 0.2}{0.8 \times 0.2 + 0.05 \times 0.8} = \dfrac{0.16}{0.20} = 0.8$. It matches the power h… | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `quiz[2].prose` | Study A: an effect of 0.3 sd on 100 observations. Study B: an effect of 0.003 sd on 1,000,000 observations. B… | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `quiz[2].question` | Which study found the larger effect? | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `quiz[2].widget.options[0].text` | KEY A, by a factor of 100 | correct | recomputed from the item (l7.*, mc.ppv.*, mc.tiny.effect); S |
| `quiz[2].widget.options[1].text` | option They are the same: both have $p = 0.001$ | correct | recomputed from the mistake its feedback line names (l7.*, mc.ppv.*, mc.tiny.effect) |
| `quiz[2].widget.options[1].why` | You read $p$ as a measure of size. $p$ mixes size with sample size. | correct | read against the option or slip value it answers; S |
| `quiz[2].widget.options[2].text` | option B, because it used more data | correct | recomputed from the mistake its feedback line names (l7.*, mc.ppv.*, mc.tiny.effect) |
| `quiz[2].widget.options[2].why` | More data makes B's estimate more precise, not its effect larger. | correct | read against the option or slip value it answers; S |
| `quiz[2].widget.options[3].text` | option We cannot tell without the $p$-values | correct | recomputed from the mistake its feedback line names (l7.*, mc.ppv.*, mc.tiny.effect) |
| `quiz[2].widget.options[3].why` | The effect sizes are given: 0.3 sd and 0.003 sd. | correct | read against the option or slip value it answers; S |
| `quiz[2].feedback.correct` | Same $z$, effects 100 times apart. | correct | read against the option or slip value it answers; S |
| `quiz[2].feedback.generic` | Not quite right. Compare the effects, not the $p$-values. | correct | read against the option or slip value it answers; S |
| `quiz[2].explain.text` | $z = \text{effect} \times \sqrt n$: $0.3 \times 10 = 3$ and $0.003 \times 1{,}000 = 3$. Equal $p$-values can … | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `quiz[3].prose` | A fund's alpha test gives $p = 0.02$. | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `quiz[3].question` | Which statement is correct? | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |
| `quiz[3].widget.options[0].text` | KEY With zero true alpha, data this extreme would arise 2% of the time | correct | recomputed from the item (l7.*, mc.ppv.*, mc.tiny.effect); S |
| `quiz[3].widget.options[1].text` | option There is a 2% chance the alpha is due to chance | correct | recomputed from the mistake its feedback line names (l7.*, mc.ppv.*, mc.tiny.effect) |
| `quiz[3].widget.options[1].why` | That is $P(H_0 \mid \text{data})$, the conditional turned round. | correct | read against the option or slip value it answers; S |
| `quiz[3].widget.options[2].text` | option There is a 98% chance the alpha is real | correct | recomputed from the mistake its feedback line names (l7.*, mc.ppv.*, mc.tiny.effect) |
| `quiz[3].widget.options[2].why` | $1 - p$ is not the chance the effect is real. | correct | read against the option or slip value it answers; S |
| `quiz[3].widget.options[3].text` | option The alpha is large | correct | recomputed from the mistake its feedback line names (l7.*, mc.ppv.*, mc.tiny.effect) |
| `quiz[3].widget.options[3].why` | A small $p$ can come from a small alpha measured over a long time. | correct | read against the option or slip value it answers; S |
| `quiz[3].feedback.correct` | $p$ assumes zero alpha and measures surprise. | correct | read against the option or slip value it answers; S |
| `quiz[3].feedback.generic` | Not quite right. $p$ is a chance computed assuming $H_0$. | correct | read against the option or slip value it answers; S |
| `quiz[3].explain.text` | $p = P(\text{data at least this extreme} \mid H_0)$. Every other reading needs a base rate or an effect size … | correct | S; figures recomputed (l7.*, mc.ppv.*, mc.tiny.effect) |

## l8-two-groups (217 rows)

S = Welch (1947) and Satterthwaite degrees of freedom; Rice 11.2 to 11.3 (two-sample and paired t); Gelman and Stern (2006); Jobson and Korkie (1981), Memmel (2003).

| JSON path | claim | verdict | basis |
|---|---|---|---|
| `objectives[0]` | Test a difference between two means. | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[0].prose` | Two pairs of desks, 60 days each. In both pairs, desk A beats desk B by £6,000 a day on average. The curves s… | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[0].canvas.left.params.functions` | curves exp(-((x-9)/2)^2/2)/(2*sqrt(2*pi)); exp(-((x-3)/2)^2/2)/(2*sqrt(2*pi)) | correct | figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts); labels read against the canvas state |
| `screens[0].canvas.left.state.caption` | Pair 1 | correct | figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts); labels read against the canvas state |
| `screens[0].canvas.right.params.functions` | curves exp(-((x-9)/12)^2/2)/(12*sqrt(2*pi)); exp(-((x-3)/12)^2/2)/(12*sqrt(2*pi)) | correct | figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts); labels read against the canvas state |
| `screens[0].canvas.right.state.caption` | Pair 2 | correct | figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts); labels read against the canvas state |
| `screens[0].question` | Tap the pair where the £6,000 gap is more convincing. | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[0].widget.answer` | key ["left"] | correct | recomputed from the item (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts); S |
| `screens[0].hints[0].text` | In which pair could luck alone easily move the averages by £6,000? | correct | method of the screen, consistent with its key; S |
| `screens[0].hints[1].text` | Compare the gap with how widely each desk's P&L swings from day to day. | correct | method of the screen, consistent with its key; S |
| `screens[0].hints[2].text` | On the left, daily swings are about £2,000, so a £6,000 gap is large. Tap the left pair. | correct | method of the screen, consistent with its key; S |
| `screens[0].feedback.correct` | The same gap means more when the days are less noisy. | correct | read against the option or slip value it answers; S |
| `screens[0].feedback.generic` | Not quite right. Compare the £6,000 gap with each pair's daily swings. | correct | read against the option or slip value it answers; S |
| `screens[0].feedback.byKey.right` | You tapped the noisy pair. There a £6,000 gap is half of one day's typical swing, so luck could produce it. | correct | read against the option or slip value it answers; S |
| `screens[0].explain.text` | Both gaps are £6,000, but on the left the daily sd is £2,000 and on the right £12,000. A gap only means somet… | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[1].prose` | Back to one real pair. Desk A's daily P&L has sd £41k and desk B's £28k, and A leads by £9.3k a day. The curv… | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[1].canvas.params.functions` | curves exp(-(x/se)^2/2)/(se*sqrt(2*pi)) | correct | figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts); labels read against the canvas state |
| `screens[1].canvas.state.vlines` | labels gap 9.3 | correct | figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts); labels read against the canvas state |
| `screens[1].canvas.derive.caption` | {{n}} days: SE £{{fixed(se, 2)}}k, t = {{fixed(9.3/se, 2)}}, p ≈ {{fixed(values.tr + values.tl, 3)}} | correct | figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts); labels read against the canvas state |
| `screens[1].question` | About how many days per desk would make this £9.3k gap reach $t = 1.96$? | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[1].widget.options[0].text` | option About 60 | correct | recomputed from the mistake its feedback line names (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[1].widget.options[0].why` | At 60 days the caption shows $t = 1.45$. The gap is not yet far enough out. | correct | read against the option or slip value it answers; S |
| `screens[1].widget.options[1].text` | KEY About 110 | correct | recomputed from the item (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts); S |
| `screens[1].widget.options[2].text` | option About 250 | correct | recomputed from the mistake its feedback line names (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[1].widget.options[2].why` | At 250 days $t$ is near 2.96, well past 1.96. | correct | read against the option or slip value it answers; S |
| `screens[1].widget.options[3].text` | option About 1,000 | correct | recomputed from the mistake its feedback line names (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[1].widget.options[3].why` | You need far fewer. Watch $t$ in the caption as you drag. | correct | read against the option or slip value it answers; S |
| `screens[1].feedback.correct` | Near 110 days the gap sits 1.96 standard errors out. | correct | read against the option or slip value it answers; S |
| `screens[1].feedback.generic` | Not quite right. Drag until the caption shows $t$ close to 1.96. | correct | read against the option or slip value it answers; S |
| `screens[1].explain.text` | More days shrink the standard error, $\sqrt{(41^2 + 28^2)/n}$, so the curve narrows round 0. At 110 days, $\t… | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[2].prose` | Over a quarter, desk A made £12,400 a day on average, sd £41,000. Desk B made £3,100, sd £28,000. Each traded… | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[2].canvas.params.functions` | curves exp(-(x/se)^2/2)/(se*sqrt(2*pi)) | correct | figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts); labels read against the canvas state |
| `screens[2].canvas.state.vlines` | labels gap 9.3 | correct | figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts); labels read against the canvas state |
| `screens[2].question` | Compute $t$. | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[2].widget.answer` | key 1.451 tol {"abs": 0.005} | correct | recomputed from the item (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts); S |
| `screens[2].widget.accept` | 1.451 ± 0.005 | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[2].widget.wrong[0]` | slip no-n: {"value": 0.187, "tol": {"abs": 0.003}} | correct | recomputed from the mistake its feedback line names (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[2].widget.wrong[1]` | slip added-sds: {"value": 1.044, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[2].widget.wrong[2]` | slip a-alone: {"value": 2.343, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[2].hints[0].text` | Work out each variance of a mean, $s^2/n$, first. | correct | method of the screen, consistent with its key; S |
| `screens[2].hints[1].text` | $41{,}000^2/60 = 28.0$ million and $28{,}000^2/60 = 13.1$ million. | correct | method of the screen, consistent with its key; S |
| `screens[2].hints[2].text` | SE $= \sqrt{41.1 \text{ million}} = 6{,}410$, so $t = 9{,}300/6{,}410$. | correct | method of the screen, consistent with its key; S |
| `screens[2].feedback.correct` | $t = 9{,}300/6{,}410 = 1.45$. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.generic` | Not quite right. Add the two variances of the means, take the root, and divide the gap by it. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.byKey.no-n` | You left out the $n$s. Each variance must be divided by its 60 days. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.byKey.added-sds` | You added the two sds before dividing by $\sqrt{60}$. Variances add, not sds. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.byKey.a-alone` | That tests desk A against zero. The question is A against B. | correct | read against the option or slip value it answers; S |
| `screens[2].explain.text` | SE $= \sqrt{41{,}000^2/60 + 28{,}000^2/60} = \text{£}6{,}410$, so $t = 9{,}300/6{,}410 = 1.45$. This is **Wel… | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[2].explain.canvas.caption` | $t = 1.45$, two-sided $p = 0.15$ | correct | figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts); labels read against the canvas state |
| `screens[3].prose` | Suppose desk B's 60 days were exactly desk A's 60 days, number for number. | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[3].canvas.params.functions` | curves exp(-(x/se)^2/2)/(se*sqrt(2*pi)) | correct | figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts); labels read against the canvas state |
| `screens[3].canvas.state.vlines` | labels gap 0 | correct | figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts); labels read against the canvas state |
| `screens[3].question` | What are $t$ and the two-sided $p$? | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[3].widget.options[0].text` | KEY $t = 0$ and $p = 1$ | correct | recomputed from the item (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts); S |
| `screens[3].widget.options[1].text` | option $t = 0$ and $p = 0$ | correct | recomputed from the mistake its feedback line names (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[3].widget.options[1].why` | $p$ is the chance of a gap at least this big under $H_0$. Every gap is at least 0, so $p = 1$. | correct | read against the option or slip value it answers; S |
| `screens[3].widget.options[2].text` | option $t$ is undefined: the standard error is 0 | correct | recomputed from the mistake its feedback line names (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[3].widget.options[2].why` | The SE uses each desk's own spread, which is still large. Only the gap is 0. | correct | read against the option or slip value it answers; S |
| `screens[3].widget.options[3].text` | option $t = 1$ and $p = 0.32$ | correct | recomputed from the mistake its feedback line names (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[3].widget.options[3].why` | A $t$ of 1 needs a gap of one standard error. Here the gap is 0. | correct | read against the option or slip value it answers; S |
| `screens[3].hints[0].text` | What is the gap between the two means? | correct | method of the screen, consistent with its key; S |
| `screens[3].hints[1].text` | The gap is 0, but each desk's spread is unchanged. | correct | method of the screen, consistent with its key; S |
| `screens[3].hints[2].text` | $t = 0/\text{SE} = 0$. Both shaded tails now cover the whole curve, so $p = 1$. | correct | method of the screen, consistent with its key; S |
| `screens[3].feedback.correct` | A zero gap gives $t = 0$, and every gap is at least that extreme. | correct | read against the option or slip value it answers; S |
| `screens[3].feedback.generic` | Not quite right. Start from the gap between the means. | correct | read against the option or slip value it answers; S |
| `screens[3].explain.text` | Identical samples have a gap of 0, so $t = 0$ whatever the SE. The tails past $\pm 0$ cover the whole curve, … | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[4].prose` | A desk tests a new execution algorithm on alternating days. It runs the old one on day 1, the new on day 2, a… | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[4].canvas.state.points` | labels old; new | correct | figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts); labels read against the canvas state |
| `screens[4].question` | What is the paired statistic $t = \bar d/(s_d/\sqrt n)$? | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[4].widget.answer` | key 3.8 tol {"abs": 0.02} | correct | recomputed from the item (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts); S |
| `screens[4].widget.accept` | 3.80 ± 0.02 | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[4].widget.wrong[0]` | slip no-root-n: {"value": 1.344, "tol": {"abs": 0.01}} | correct | recomputed from the mistake its feedback line names (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[4].widget.wrong[1]` | slip n-not-root: {"value": 10.75, "tol": {"abs": 0.05}} | correct | recomputed from the mistake its feedback line names (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[4].widget.wrong[2]` | slip unpaired: {"value": 0.72, "tol": {"abs": 0.01}} | correct | recomputed from the mistake its feedback line names (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[4].hints[0].text` | Here $n$ is the number of pairs, 8. | correct | method of the screen, consistent with its key; S |
| `screens[4].hints[1].text` | $s_d/\sqrt 8 = 0.707/2.828 = 0.25$. | correct | method of the screen, consistent with its key; S |
| `screens[4].hints[2].text` | $t = 0.95/0.25$. | correct | method of the screen, consistent with its key; S |
| `screens[4].feedback.correct` | $t = 0.95/0.25 = 3.80$. | correct | read against the option or slip value it answers; S |
| `screens[4].feedback.generic` | Not quite right. Divide $s_d$ by $\sqrt 8$, then divide $\bar d$ by that. | correct | read against the option or slip value it answers; S |
| `screens[4].feedback.byKey.no-root-n` | You divided $\bar d$ by $s_d$ alone. The standard error of $\bar d$ is $s_d/\sqrt n$. | correct | read against the option or slip value it answers; S |
| `screens[4].feedback.byKey.n-not-root` | You divided $s_d$ by 8. The standard error uses $\sqrt 8$. | correct | read against the option or slip value it answers; S |
| `screens[4].feedback.byKey.unpaired` | That is Welch's $t$ on the two columns, which treats the pairs as independent. Use the differences. | correct | read against the option or slip value it answers; S |
| `screens[4].explain.text` | $t = 0.95/(0.707/\sqrt 8) = 3.80$, $p = 0.007$ with 7 df. Treated as two independent samples, the same 16 day… | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[4].explain.canvas.caption` | Paired: $t = 3.80$, $p = 0.007$. Unpaired: $t = 0.72$, $p = 0.48$. | correct | figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts); labels read against the canvas state |
| `screens[5].prose` | Back to the two desks. Tested against zero, desk A's mean P&L has $p = 0.023$ and desk B's has $p = 0.39$. A … | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[5].canvas.params.functions` | curves exp(-(x/se)^2/2)/(se*sqrt(2*pi)) | correct | figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts); labels read against the canvas state |
| `screens[5].canvas.state.vlines` | labels gap 9.3 | correct | figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts); labels read against the canvas state |
| `screens[5].question` | What does the direct comparison of A with B say? | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[5].widget.options[0].text` | KEY The gap is not significant: $t = 1.45$, $p = 0.15$ | correct | recomputed from the item (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts); S |
| `screens[5].widget.options[1].text` | option A beats B, because only A is significant | correct | recomputed from the mistake its feedback line names (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[5].widget.options[1].why` | You compared two separate verdicts. The difference between significant and not significant is not itself sign… | correct | read against the option or slip value it answers; S |
| `screens[5].widget.options[2].text` | option A beats B with $p = 0.023$ | correct | recomputed from the mistake its feedback line names (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[5].widget.options[2].why` | 0.023 tests A against zero, not against B. | correct | read against the option or slip value it answers; S |
| `screens[5].widget.options[3].text` | option B earns nothing, so A leads by the full £12,400 | correct | recomputed from the mistake its feedback line names (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[5].widget.options[3].why` | B's mean is £3,100, not 0. Not significant does not mean zero. | correct | read against the option or slip value it answers; S |
| `screens[5].hints[0].text` | Which number tests A against B, rather than each against zero? | correct | method of the screen, consistent with its key; S |
| `screens[5].hints[1].text` | The comparison uses the gap, £9,300, and its standard error, £6,410. | correct | method of the screen, consistent with its key; S |
| `screens[5].hints[2].text` | That is the $t = 1.45$ you computed, with $p = 0.15$. | correct | method of the screen, consistent with its key; S |
| `screens[5].feedback.correct` | Only the test of the gap compares the desks. | correct | read against the option or slip value it answers; S |
| `screens[5].feedback.generic` | Not quite right. Test the gap itself, not each desk against zero. | correct | read against the option or slip value it answers; S |
| `screens[5].feedback.byKey.verdicts` | You compared the desks by whether each is significant on its own. A test of A against B must use the gap betw… | correct | read against the option or slip value it answers; S |
| `screens[5].explain.text` | A's $p = 0.023$ and B's $p = 0.39$ test each desk against zero. The gap between the desks gives $t = 1.45$, $… | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[6].prose` | For two independent samples you divided the gap by its combined standard error. For pairs you worked on the d… | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[6].question` | When should you use the paired test? | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[6].widget.options[0].text` | KEY When each observation in one group has a natural partner in the other | correct | recomputed from the item (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts); S |
| `screens[6].widget.options[1].text` | option Whenever the two groups are the same size | correct | recomputed from the mistake its feedback line names (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[6].widget.options[1].why` | Equal sizes are needed but not enough. The partners must share something, such as the same day. | correct | read against the option or slip value it answers; S |
| `screens[6].widget.options[2].text` | option When the two variances differ | correct | recomputed from the mistake its feedback line names (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[6].widget.options[2].why` | Unequal variances call for Welch's test, not for pairing. | correct | read against the option or slip value it answers; S |
| `screens[6].widget.options[3].text` | option Never: pairing throws away data | correct | recomputed from the mistake its feedback line names (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[6].widget.options[3].why` | Pairing keeps every observation. It removes the noise the partners share, which raises power. | correct | read against the option or slip value it answers; S |
| `screens[6].feedback.correct` | Pairs need partners that share their noise. | correct | read against the option or slip value it answers; S |
| `screens[6].feedback.generic` | Not quite right. Ask what makes two observations a pair. | correct | read against the option or slip value it answers; S |
| `screens[6].explain.text` | Pairing works when partners share a source of noise: the same day, the same stock, the same client. Their dif… | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[7].prose` | We derive the standard error of $\bar X_1 - \bar X_2$ for two independent samples. | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[7].question` | Put the lines in order. | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[7].widget.answer` | key ["s1", "s2", "s3", "s4"] | correct | recomputed from the item (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts); S |
| `screens[7].widget.lines[0].text` | $\operatorname{Var}(\bar X_1 - \bar X_2) = \operatorname{Var}(\bar X_1) + \operatorname{Var}(\bar X_2) - 2\,\… | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[7].widget.lines[1].text` | $= \operatorname{Var}(\bar X_1) + \operatorname{Var}(\bar X_2)$: independent samples have zero covariance | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[7].widget.lines[2].text` | $= \dfrac{\sigma_1^2}{n_1} + \dfrac{\sigma_2^2}{n_2}$: the variance of a mean of $n$ draws is $\sigma^2/n$ | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[7].widget.lines[3].text` | $\mathrm{SE} = \sqrt{s_1^2/n_1 + s_2^2/n_2}$: estimate each $\sigma^2$ by $s^2$ and take the root | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[7].hints[0].text` | Start from the general rule for the variance of a difference. | correct | method of the screen, consistent with its key; S |
| `screens[7].hints[1].text` | Independence removes one term. | correct | method of the screen, consistent with its key; S |
| `screens[7].hints[2].text` | Variance of a difference, drop the covariance, use $\sigma^2/n$, then estimate and take the root. | correct | method of the screen, consistent with its key; S |
| `screens[7].feedback.correct` | General rule, independence, variance of a mean, estimate. | correct | read against the option or slip value it answers; S |
| `screens[7].feedback.generic` | Not quite right. Each line simplifies the one before it. | correct | read against the option or slip value it answers; S |
| `screens[7].feedback.byKey.s1` | The general rule for a difference comes first. | correct | read against the option or slip value it answers; S |
| `screens[7].feedback.byKey.s2` | Dropping the covariance needs the general rule first. | correct | read against the option or slip value it answers; S |
| `screens[7].feedback.byKey.s3` | Replacing each variance by $\sigma^2/n$ comes after the covariance is gone. | correct | read against the option or slip value it answers; S |
| `screens[7].feedback.byKey.s4` | Estimating with $s^2$ is the last step. | correct | read against the option or slip value it answers; S |
| `screens[7].explain.text` | Line 1 also explains pairing. On shared days the covariance is positive, so subtracting $2\,\operatorname{Cov… | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[8].prose` | `desk_a` and `desk_b` are loaded with the two desks' 60 days of P&L. Finish `welch_t` by hand. The last line … | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[8].question` | Complete `welch_t(a, b)`. | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[8].widget.solution` | model solution: welch_t(a, b): | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.starter` | starter leaves the body open and fails the tests | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.tests[0]` | welch_t(desk_a, desk_b) -> 1.4509479438457364 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.tests[1]` | welch_t(desk_b, desk_a) -> -1.4509479438457364 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.tests[2]` | welch_t([1, 2, 3, 4], [1, 2, 3, 4]) -> 0.0 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.tests[3]` | welch_t([5, 7, 9], [1, 2, 3, 4, 5]) -> 2.9541957835039856 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.tests[4]` | welch_t([0.2, 0.4, 0.1, 0.5], [0.1, 0.0, 0.3]) -> 1.3130643285972257 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.tests[5]` | welch_t([10, 12, 11, 15, 9, 13], [8, 30, -4, 22]) -> -0.3078596479934798 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.examples[0]` | welch_t([1, 2, 3, 4], [1, 2, 3, 4]) -> 0.0 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.how` | Check runs 6 hidden tests, each compared with `math.isclose`. The starter imports SciPy, which loads slowly t… | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[8].hints[0].text` | `vb` mirrors the line for `va`, using `b` and `mb`. | correct | method of the screen, consistent with its key; S |
| `screens[8].hints[1].text` | The standard error is `sqrt(va / na + vb / nb)`. | correct | method of the screen, consistent with its key; S |
| `screens[8].hints[2].text` | Return `(ma - mb) / sqrt(va / na + vb / nb)`. | correct | method of the screen, consistent with its key; S |
| `screens[8].feedback.correct` | Your function matches SciPy's Welch statistic on every test. | correct | read against the option or slip value it answers; S |
| `screens[8].feedback.generic` | Some tests failed. Use $n - 1$ in each variance and add the two $s^2/n$ terms. | correct | read against the option or slip value it answers; S |
| `screens[8].feedback.byKey.error` | Your code stopped with an error. Check that both `...` are replaced. | correct | read against the option or slip value it answers; S |
| `screens[8].explain.text` | Your function prints 1.4509. SciPy prints `statistic=1.4509`, `pvalue=0.1498` and `df=104.2`, the Welch degre… | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[9].prose` | Two strategies ran on the same 750 days. Strategy X had a Sharpe ratio of 1.2 and strategy Y had 0.8. An anal… | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[9].question` | Why is that the wrong test? | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[9].widget.options[0].text` | KEY It compares means, not mean over sd, and treats same-day returns as independent | correct | recomputed from the item (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts); S |
| `screens[9].widget.options[1].text` | option It is fine: a Sharpe ratio is just a scaled mean | correct | recomputed from the mistake its feedback line names (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[9].widget.options[1].why` | Each Sharpe divides by its own estimated sd. That adds noise a test of means ignores. | correct | read against the option or slip value it answers; S |
| `screens[9].widget.options[2].text` | option It should pool the variances instead | correct | recomputed from the mistake its feedback line names (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[9].widget.options[2].why` | A pooled test still compares means, and still treats same-day returns as independent. | correct | read against the option or slip value it answers; S |
| `screens[9].widget.options[3].text` | option Sharpe ratios cannot be compared by any test | correct | recomputed from the mistake its feedback line names (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `screens[9].widget.options[3].why` | They can. Tests built for Sharpe ratios exist, such as Jobson and Korkie's, or a bootstrap. | correct | read against the option or slip value it answers; S |
| `screens[9].hints[0].text` | What does a Sharpe ratio divide by? | correct | method of the screen, consistent with its key; S |
| `screens[9].hints[1].text` | Both strategies traded on the same days. Are their returns independent? | correct | method of the screen, consistent with its key; S |
| `screens[9].hints[2].text` | Welch tests a gap in means between independent samples. Neither part fits here. | correct | method of the screen, consistent with its key; S |
| `screens[9].feedback.correct` | A Sharpe gap needs a test built for Sharpe ratios. | correct | read against the option or slip value it answers; S |
| `screens[9].feedback.generic` | Not quite right. Compare what Welch tests with what a Sharpe ratio is. | correct | read against the option or slip value it answers; S |
| `screens[9].explain.text` | A Sharpe ratio is a mean over an estimated sd, and both estimates are noisy. Same-day returns are correlated,… | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `summary.ideas[0]` | To compare two means, divide the gap by $\sqrt{s_1^2/n_1 + s_2^2/n_2}$. Welch's test keeps each group's own v… | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `summary.ideas[1]` | When observations come in pairs, test the differences: the shared noise cancels and power rises. | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `summary.ideas[2]` | Compare groups directly. One significant and one not does not make them different. | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `summary.formula.name` | Welch's two-sample statistic | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `summary.formula.tex` | t = \dfrac{\bar x_1 - \bar x_2}{\sqrt{s_1^2/n_1 + s_2^2/n_2}} | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `summary.formula.note` | Paired data: $t = \bar d/(s_d/\sqrt n)$ on the differences. | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `summary.trap` | “A is significant, B is not” is not a test of A against B. Test the difference itself. | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `quiz[0].prose` | Group 1: 10 days, mean 4, sd 5. Group 2: 40 days, mean 1, sd 1. A pooled test gives $t = 3.62$. | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `quiz[0].question` | What is Welch's $t$? | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `quiz[0].widget.answer` | key 1.888 tol {"abs": 0.005} | correct | recomputed from the item (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts); S |
| `quiz[0].widget.accept` | 1.888 ± 0.005 | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `quiz[0].widget.wrong[0]` | slip pooled: {"value": 3.618, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `quiz[0].widget.wrong[1]` | slip no-n: {"value": 0.588, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `quiz[0].feedback.correct` | SE $= \sqrt{25/10 + 1/40} = 1.589$, so $t = 1.89$. | correct | read against the option or slip value it answers; S |
| `quiz[0].feedback.generic` | Not quite right. Divide each variance by its own $n$, add, and take the root. | correct | read against the option or slip value it answers; S |
| `quiz[0].feedback.byKey.pooled` | That is the pooled $t$. Pooling lets the 40 calm days shrink the noisy group's variance. | correct | read against the option or slip value it answers; S |
| `quiz[0].feedback.byKey.no-n` | You left out the $n$s: divide each variance by its group size. | correct | read against the option or slip value it answers; S |
| `quiz[0].explain.text` | Welch: $\sqrt{25/10 + 1/40} = 1.589$, so $t = 3/1.589 = 1.89$, $p = 0.09$. Pooling gives 3.62, $p = 0.0007$, … | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `quiz[1].prose` | Take the algorithm test from the lesson. A paired test gave $p = 0.007$. Treating the 16 days as two independ… | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `quiz[1].question` | Why do the two analyses differ so much? | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `quiz[1].widget.options[0].text` | KEY Pairing cancels the market swings both days of a pair share | correct | recomputed from the item (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts); S |
| `quiz[1].widget.options[1].text` | option The paired test uses more data | correct | recomputed from the mistake its feedback line names (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `quiz[1].widget.options[1].why` | Both use the same 16 days. Pairing uses them differently. | correct | read against the option or slip value it answers; S |
| `quiz[1].widget.options[2].text` | option The paired test is wrong: it double counts | correct | recomputed from the mistake its feedback line names (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `quiz[1].widget.options[2].why` | Each day is used once, inside its pair's difference. | correct | read against the option or slip value it answers; S |
| `quiz[1].widget.options[3].text` | option The unpaired test assumes equal variances | correct | recomputed from the mistake its feedback line names (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `quiz[1].widget.options[3].why` | Welch does not assume that. The loss comes from ignoring the pairs. | correct | read against the option or slip value it answers; S |
| `quiz[1].feedback.correct` | The shared noise cancels in each difference. | correct | read against the option or slip value it answers; S |
| `quiz[1].feedback.generic` | Not quite right. Ask what the two days in a pair have in common. | correct | read against the option or slip value it answers; S |
| `quiz[1].explain.text` | Slippage swings with market conditions, which both days of a pair share. The differences cancel that swing, s… | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `quiz[2].prose` | Over 250 days each, strategy P returned 0.08% a day with sd 1.1%. Strategy Q returned 0.03% with sd 0.9%. The… | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `quiz[2].question` | What is Welch's $t$ for P minus Q? | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `quiz[2].widget.answer` | key 0.556 tol {"abs": 0.005} | correct | recomputed from the item (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts); S |
| `quiz[2].widget.accept` | 0.556 ± 0.005 | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `quiz[2].widget.wrong[0]` | slip added-sds: {"value": 0.395, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `quiz[2].widget.wrong[1]` | slip p-alone: {"value": 1.15, "tol": {"abs": 0.01}} | correct | recomputed from the mistake its feedback line names (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `quiz[2].feedback.correct` | SE $= \sqrt{(1.21 + 0.81)/250} = 0.0899$, so $t = 0.56$. | correct | read against the option or slip value it answers; S |
| `quiz[2].feedback.generic` | Not quite right. Square each sd, divide by 250, add, then take the root. | correct | read against the option or slip value it answers; S |
| `quiz[2].feedback.byKey.added-sds` | You added the sds before dividing. Variances add, not sds. | correct | read against the option or slip value it answers; S |
| `quiz[2].feedback.byKey.p-alone` | That tests P against zero, not against Q. | correct | read against the option or slip value it answers; S |
| `quiz[2].explain.text` | SE $= \sqrt{1.1^2/250 + 0.9^2/250} = 0.0899$ (in per cent), so $t = 0.05/0.0899 = 0.56$. A year of data canno… | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `quiz[3].prose` | Two algorithms run on the same days. Each day's slippage has sd 2 bp for both, and the two are correlated wit… | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `quiz[3].question` | What is the sd of the daily difference $D$, in bp? | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `quiz[3].widget.answer` | key 0.894 tol {"abs": 0.005} | correct | recomputed from the item (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts); S |
| `quiz[3].widget.accept` | 0.894 ± 0.005 | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `quiz[3].widget.wrong[0]` | slip independent: {"value": 2.828, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `quiz[3].widget.wrong[1]` | slip variance: {"value": 0.8, "tol": {"abs": 0.003}} | correct | recomputed from the mistake its feedback line names (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |
| `quiz[3].feedback.correct` | $\sqrt{4 + 4 - 7.2} = \sqrt{0.8} = 0.894$. | correct | read against the option or slip value it answers; S |
| `quiz[3].feedback.generic` | Not quite right. Subtract $2\rho\sigma_1\sigma_2 = 7.2$ from $4 + 4$, then take the root. | correct | read against the option or slip value it answers; S |
| `quiz[3].feedback.byKey.independent` | You treated the days as independent, leaving out the covariance term. | correct | read against the option or slip value it answers; S |
| `quiz[3].feedback.byKey.variance` | 0.8 is the variance. Take its square root. | correct | read against the option or slip value it answers; S |
| `quiz[3].explain.text` | $\operatorname{Var}(D) = 4 + 4 - 2 \times 0.9 \times 2 \times 2 = 0.8$, so sd $= 0.894$ bp. Independent days … | correct | S; figures recomputed (l8.*, mc.welch.*, mc.pooled.*, mc.pair.*, mc.split.verdicts) |

## review-2 (92 rows)

S = level 2 sources (Casella and Berger 8.3.1; Welch 1947; Bayes in odds form).

| JSON path | claim | verdict | basis |
|---|---|---|---|
| `items[0].prose` | A pre-trade risk check tests $H_0$: the order is safe. It blocks an order that was in fact safe. | correct | S; figures recomputed (r2.*) |
| `items[0].question` | Which error has the check made? | correct | S; figures recomputed (r2.*) |
| `items[0].widget.options[0].text` | KEY A type I error | correct | recomputed from the item (r2.*); S |
| `items[0].widget.options[1].text` | option A type II error | correct | recomputed from the mistake its feedback line names (r2.*) |
| `items[0].widget.options[1].why` | A type II error lets a bad order through. Here a safe order was blocked. | correct | read against the option or slip value it answers; S |
| `items[0].widget.options[2].text` | option No error: blocking is the cautious choice | correct | recomputed from the mistake its feedback line names (r2.*) |
| `items[0].widget.options[2].why` | Caution has a cost. Rejecting a true $H_0$ is an error whatever the motive. | correct | read against the option or slip value it answers; S |
| `items[0].widget.options[3].text` | option A failure of power | correct | recomputed from the mistake its feedback line names (r2.*) |
| `items[0].widget.options[3].why` | Power is about catching bad orders. This order was safe. | correct | read against the option or slip value it answers; S |
| `items[0].feedback.correct` | A true $H_0$ was rejected: type I. | correct | read against the option or slip value it answers; S |
| `items[0].feedback.generic` | Not quite right. Ask which hypothesis was true and what the check decided. | correct | read against the option or slip value it answers; S |
| `items[0].explain.text` | The order was safe, so $H_0$ was true, and the check rejected it. That is a type I error, a false alarm. | correct | S; figures recomputed (r2.*) |
| `items[1].prose` | Strategy X: 200 days, mean 0.12% a day, sd 0.8%. Strategy Y: 150 days, mean 0.05%, sd 1.2%. They trade unrela… | correct | S; figures recomputed (r2.*) |
| `items[1].question` | What is Welch's $t$ for X minus Y? | correct | S; figures recomputed (r2.*) |
| `items[1].widget.answer` | key 0.619 tol {"abs": 0.005} | correct | recomputed from the item (r2.*); S |
| `items[1].widget.accept` | 0.619 ± 0.005 | correct | S; figures recomputed (r2.*) |
| `items[1].widget.wrong[0]` | slip no-n: {"value": 0.049, "tol": {"abs": 0.003}} | correct | recomputed from the mistake its feedback line names (r2.*) |
| `items[1].feedback.correct` | SE $= \sqrt{0.0032 + 0.0096} = 0.113$, so $t = 0.62$. | correct | read against the option or slip value it answers; S |
| `items[1].feedback.generic` | Not quite right. Square each sd, divide by its own $n$, add, then take the root. | correct | read against the option or slip value it answers; S |
| `items[1].feedback.byKey.no-n` | You divided the gap by $\sqrt{s_X^2 + s_Y^2}$ without the $n$s. | correct | read against the option or slip value it answers; S |
| `items[1].explain.text` | $0.8^2/200 = 0.0032$ and $1.2^2/150 = 0.0096$, so SE $= \sqrt{0.0128} = 0.113$ (in per cent). Then $t = 0.07/… | correct | S; figures recomputed (r2.*) |
| `items[2].prose` | A one-sided 5% test of mean 0. The true mean is 0.1 with sd 0.8, and $n = 144$. Useful values: $\Phi(-0.145) … | correct | S; figures recomputed (r2.*) |
| `items[2].question` | What is the power? | correct | S; figures recomputed (r2.*) |
| `items[2].widget.answer` | key 0.442 tol {"abs": 0.002} | correct | recomputed from the item (r2.*); S |
| `items[2].widget.accept` | 0.442 ± 0.002 | correct | S; figures recomputed (r2.*) |
| `items[2].widget.wrong[0]` | slip beta: {"value": 0.558, "tol": {"abs": 0.002}} | correct | recomputed from the mistake its feedback line names (r2.*) |
| `items[2].widget.wrong[1]` | slip alpha: {"value": 0.05, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (r2.*) |
| `items[2].feedback.correct` | Shift $= 0.1 \times 12/0.8 = 1.5$; power $= \Phi(1.5 - 1.645) = 0.442$. | correct | read against the option or slip value it answers; S |
| `items[2].feedback.generic` | Not quite right. Find $\delta\sqrt n/\sigma$, subtract 1.645, then use $\Phi$. | correct | read against the option or slip value it answers; S |
| `items[2].feedback.byKey.beta` | 0.558 is $\beta$, the chance of missing the effect. | correct | read against the option or slip value it answers; S |
| `items[2].feedback.byKey.alpha` | 0.05 is $\alpha$, not the power. | correct | read against the option or slip value it answers; S |
| `items[2].explain.text` | $\delta\sqrt n/\sigma = 0.1 \times 12/0.8 = 1.5$, just short of the cut-off. Power $= \Phi(1.5 - 1.645) = \Ph… | correct | S; figures recomputed (r2.*) |
| `items[3].prose` | A broker tests a routing change on 2 million trades. It improves fills by 0.001 bp on average, with $p < 0.00… | correct | S; figures recomputed (r2.*) |
| `items[3].question` | What should the desk conclude? | correct | S; figures recomputed (r2.*) |
| `items[3].widget.options[0].text` | KEY The gain is almost surely real but too small to matter | misleading | finding 7: "almost surely real" reads a small p as P(real | data), the reading l7 teaches against (Wasserstein and Lazar 2016, principle 2) |
| `items[3].widget.options[1].text` | option A $p$ this small means a big improvement | correct | recomputed from the mistake its feedback line names (r2.*) |
| `items[3].widget.options[1].why` | $p$ mixes size with sample size. Two million trades make a tiny gain significant. | correct | read against the option or slip value it answers; S |
| `items[3].widget.options[2].text` | option There is a 99.99% chance the change pays for itself | correct | recomputed from the mistake its feedback line names (r2.*) |
| `items[3].widget.options[2].why` | $1 - p$ is not a chance about the change, and 0.001 bp is less than any cost. | correct | read against the option or slip value it answers; S |
| `items[3].widget.options[3].text` | option The result must be a mistake | correct | recomputed from the mistake its feedback line names (r2.*) |
| `items[3].widget.options[3].why` | Nothing is wrong: with $n$ this large, every true difference becomes significant. | correct | read against the option or slip value it answers; S |
| `items[3].feedback.correct` | Significant and negligible at once. | correct | read against the option or slip value it answers; S |
| `items[3].feedback.generic` | Not quite right. Separate how sure we are from how big the gain is. | correct | read against the option or slip value it answers; S |
| `items[3].explain.text` | With 2 million trades the standard error is tiny, so even 0.001 bp is many standard errors from 0. Significan… | correct | S; figures recomputed (r2.*) |
| `items[4].prose` | The desk's test has $z$ centred at 2.5 under $H_1$. It loosens the cut-off from 1.645 to 1.282, so $\alpha$ r… | correct | S; figures recomputed (r2.*) |
| `items[4].question` | What is $\beta$ now? | correct | S; figures recomputed (r2.*) |
| `items[4].widget.answer` | key 0.112 tol {"abs": 0.002} | correct | recomputed from the item (r2.*); S |
| `items[4].widget.accept` | 0.112 ± 0.002 | correct | S; figures recomputed (r2.*) |
| `items[4].widget.wrong[0]` | slip power: {"value": 0.888, "tol": {"abs": 0.002}} | correct | recomputed from the mistake its feedback line names (r2.*) |
| `items[4].widget.wrong[1]` | slip old: {"value": 0.196, "tol": {"abs": 0.002}} | correct | recomputed from the mistake its feedback line names (r2.*) |
| `items[4].widget.wrong[2]` | slip alpha: {"value": 0.1, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (r2.*) |
| `items[4].feedback.correct` | $\beta = \Phi(1.282 - 2.5) = 0.112$. | correct | read against the option or slip value it answers; S |
| `items[4].feedback.generic` | Not quite right. $\beta = \Phi(c - m)$ with the new cut-off. | correct | read against the option or slip value it answers; S |
| `items[4].feedback.byKey.power` | 0.888 is the power, $1 - \beta$. | correct | read against the option or slip value it answers; S |
| `items[4].feedback.byKey.old` | 0.196 was $\beta$ at the old cut-off. | correct | read against the option or slip value it answers; S |
| `items[4].feedback.byKey.alpha` | 0.10 is the new $\alpha$. | correct | read against the option or slip value it answers; S |
| `items[4].explain.text` | $\beta = \Phi(1.282 - 2.5) = \Phi(-1.218) = 0.112$. Doubling $\alpha$ from 0.05 to 0.10 cut $\beta$ from 0.19… | correct | S; figures recomputed (r2.*) |
| `items[5].prose` | Ten pairs of days compare two hedging rules on the same days. The daily cost saved has mean $\bar d = 1.2$ bp… | correct | S; figures recomputed (r2.*) |
| `items[5].question` | What is the paired $t$ statistic? | correct | S; figures recomputed (r2.*) |
| `items[5].widget.answer` | key 2.53 tol {"abs": 0.01} | correct | recomputed from the item (r2.*); S |
| `items[5].widget.accept` | 2.53 ± 0.01 | correct | S; figures recomputed (r2.*) |
| `items[5].widget.wrong[0]` | slip no-root: {"value": 0.8, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (r2.*) |
| `items[5].widget.wrong[1]` | slip n-not-root: {"value": 8.0, "tol": {"abs": 0.05}} | correct | recomputed from the mistake its feedback line names (r2.*) |
| `items[5].feedback.correct` | $t = 1.2/(1.5/\sqrt{10}) = 2.53$. | correct | read against the option or slip value it answers; S |
| `items[5].feedback.generic` | Not quite right. The standard error of $\bar d$ is $s_d/\sqrt{10}$. | correct | read against the option or slip value it answers; S |
| `items[5].feedback.byKey.no-root` | You divided by $s_d$ alone. Divide by $s_d/\sqrt{10}$. | correct | read against the option or slip value it answers; S |
| `items[5].feedback.byKey.n-not-root` | You divided $s_d$ by 10, not by $\sqrt{10}$. | correct | read against the option or slip value it answers; S |
| `items[5].explain.text` | SE $= 1.5/\sqrt{10} = 0.474$, so $t = 1.2/0.474 = 2.53$, and the two-sided $p$ with 9 df is 0.032. | correct | S; figures recomputed (r2.*) |
| `items[6].prose` | Only 5% of the ideas a team tests are real. Its tests have power 0.6 at $\alpha = 0.05$. One idea comes back … | correct | S; figures recomputed (r2.*) |
| `items[6].question` | What is $P(\text{real} \mid \text{significant})$? | correct | S; figures recomputed (r2.*) |
| `items[6].widget.answer` | key 0.387 tol {"abs": 0.003} | correct | recomputed from the item (r2.*); S |
| `items[6].widget.accept` | 0.387 ± 0.003 | correct | S; figures recomputed (r2.*) |
| `items[6].widget.wrong[0]` | slip one-minus-alpha: {"value": 0.95, "tol": {"abs": 0.003}} | correct | recomputed from the mistake its feedback line names (r2.*) |
| `items[6].widget.wrong[1]` | slip power: {"value": 0.6, "tol": {"abs": 0.003}} | correct | recomputed from the mistake its feedback line names (r2.*) |
| `items[6].widget.wrong[2]` | slip prior: {"value": 0.05, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (r2.*) |
| `items[6].feedback.correct` | $0.03/(0.03 + 0.0475) = 0.387$. | correct | read against the option or slip value it answers; S |
| `items[6].feedback.generic` | Not quite right. Weigh the real passes against the noise passes. | correct | read against the option or slip value it answers; S |
| `items[6].feedback.byKey.one-minus-alpha` | $1 - \alpha$ ignores the base rate. Most ideas here are noise. | correct | read against the option or slip value it answers; S |
| `items[6].feedback.byKey.power` | 0.6 is $P(\text{sig} \mid \text{real})$, the reverse of what is asked. | correct | read against the option or slip value it answers; S |
| `items[6].feedback.byKey.prior` | 0.05 is the base rate before the test. A significant result should raise it. | correct | read against the option or slip value it answers; S |
| `items[6].explain.text` | Real passes: $0.05 \times 0.6 = 0.03$. Noise passes: $0.95 \times 0.05 = 0.0475$. So $P(\text{real} \mid \tex… | correct | S; figures recomputed (r2.*) |
| `items[7].prose` | A strategy has true mean daily return 0.04% and daily sd 1.2%. We want 80% power in a one-sided 5% test of me… | correct | S; figures recomputed (r2.*) |
| `items[7].question` | How many trading days are needed? | correct | S; figures recomputed (r2.*) |
| `items[7].widget.answer` | key 5564 tol {"rel": 0.002} | correct | recomputed from the item (r2.*); S |
| `items[7].widget.accept` | About 5,560 days | correct | S; figures recomputed (r2.*) |
| `items[7].widget.wrong[0]` | slip no-square: {"value": 185.4, "tol": {"abs": 1}} | correct | recomputed from the mistake its feedback line names (r2.*) |
| `items[7].widget.wrong[1]` | slip flipped: {"value": 0.0069, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (r2.*) |
| `items[7].feedback.correct` | $6.18 \times 30^2 \approx 5{,}560$ days, about 22 years. | correct | read against the option or slip value it answers; S |
| `items[7].feedback.generic` | Not quite right. $\sigma/\delta = 1.2/0.04 = 30$; square it and multiply by 6.18. | correct | read against the option or slip value it answers; S |
| `items[7].feedback.byKey.no-square` | You multiplied by $\sigma/\delta$ without squaring it. | correct | read against the option or slip value it answers; S |
| `items[7].feedback.byKey.flipped` | You used $\delta/\sigma$. A small edge needs more days, not fewer. | correct | read against the option or slip value it answers; S |
| `items[7].explain.text` | $\sigma/\delta = 30$, so $n = 6.18 \times 900 \approx 5{,}562$ days, about 22 years. No real backtest of this… | correct | S; figures recomputed (r2.*) |

## homework-2 (113 rows)

S = level 2 sources (Casella and Berger 8.3.1; Welch 1947; Bayes in odds form).

| JSON path | claim | verdict | basis |
|---|---|---|---|
| `items[0].prose` | A check screens 1,000 trades a day for fat-finger errors, and about 2 are errors. It runs at $\alpha = 0.02$ … | correct | S; figures recomputed (h2.*, mc.replicate) |
| `items[0].question` | What is the expected cost per day, in £? | correct | S; figures recomputed (h2.*, mc.replicate) |
| `items[0].widget.answer` | key 1899.4 tol {"abs": 1} | correct | recomputed from the item (h2.*, mc.replicate); S |
| `items[0].widget.accept` | £1,899.40 | correct | S; figures recomputed (h2.*, mc.replicate) |
| `items[0].widget.wrong[0]` | slip alarms-only: {"value": 299.4, "tol": {"abs": 0.25}} | correct | recomputed from the mistake its feedback line names (h2.*, mc.replicate) |
| `items[0].widget.wrong[1]` | slip misses-only: {"value": 1600, "tol": {"abs": 1}} | correct | recomputed from the mistake its feedback line names (h2.*, mc.replicate) |
| `items[0].widget.wrong[2]` | slip all-trades: {"value": 300, "tol": {"abs": 0.25}} | correct | recomputed from the mistake its feedback line names (h2.*, mc.replicate) |
| `items[0].feedback.correct` | £299.40 in false alarms plus £1,600 in misses: £1,899.40. | correct | read against the option or slip value it answers; S |
| `items[0].feedback.generic` | Not quite right. Add the false-alarm cost on 998 good trades and the miss cost on 2 errors. | correct | read against the option or slip value it answers; S |
| `items[0].feedback.byKey.alarms-only` | That is only the false alarms. Add $0.10 \times 2 \times 8{,}000$ for missed errors. | correct | read against the option or slip value it answers; S |
| `items[0].feedback.byKey.misses-only` | That is only the misses. Add $0.02 \times 998 \times 15$ for false alarms. | correct | read against the option or slip value it answers; S |
| `items[0].feedback.byKey.all-trades` | You applied $\alpha$ to all 1,000 trades and left out the misses. | correct | read against the option or slip value it answers; S |
| `items[0].explain.text` | False alarms: $0.02 \times 998 \times 15 = 299.40$. Misses: $0.10 \times 2 \times 8{,}000 = 1{,}600$. Here mi… | correct | S; figures recomputed (h2.*, mc.replicate) |
| `items[1].prose` | A test at $\alpha = 0.01$, one-sided, should have 90% power, so $z_\alpha = 2.326$ and $z_\beta = 1.282$. The… | correct | S; figures recomputed (h2.*, mc.replicate) |
| `items[1].question` | How many observations are needed? Round up. | correct | S; figures recomputed (h2.*, mc.replicate) |
| `items[1].widget.answer` | key 209 tol {"abs": 0.5} | correct | recomputed from the item (h2.*, mc.replicate); S |
| `items[1].widget.accept` | 209 (208.3 rounded up) | correct | S; figures recomputed (h2.*, mc.replicate) |
| `items[1].widget.wrong[0]` | slip no-zbeta: {"value": 87, "tol": {"abs": 1}} | correct | recomputed from the mistake its feedback line names (h2.*, mc.replicate) |
| `items[1].widget.wrong[1]` | slip default: {"value": 99, "tol": {"abs": 1}} | correct | recomputed from the mistake its feedback line names (h2.*, mc.replicate) |
| `items[1].widget.wrong[2]` | slip down: {"value": 208, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (h2.*, mc.replicate) |
| `items[1].feedback.correct` | $n = (3.608 \times 4)^2 = 208.3$, so 209. | correct | read against the option or slip value it answers; S |
| `items[1].feedback.generic` | Not quite right. $n = ((z_\alpha + z_\beta)\,\sigma/\delta)^2$ with $\sigma/\delta = 4$. | correct | read against the option or slip value it answers; S |
| `items[1].feedback.byKey.no-zbeta` | You left out $z_\beta$, which gives only 50% power. | correct | read against the option or slip value it answers; S |
| `items[1].feedback.byKey.default` | That uses 6.18, the constant for 5% and 80%. Here the constant is $3.608^2 = 13.02$. | correct | read against the option or slip value it answers; S |
| `items[1].feedback.byKey.down` | 208 observations fall just short of 90% power. Round up. | correct | read against the option or slip value it answers; S |
| `items[1].explain.text` | $(2.326 + 1.282)^2 = 13.02$, and $(\sigma/\delta)^2 = 16$, so $n = 208.3$, rounded up to 209. The stricter te… | correct | S; figures recomputed (h2.*, mc.replicate) |
| `items[2].prose` | We derive the sample size for a one-sided $z$ test with power $1 - \beta$, where $\Phi(z_\beta) = 1 - \beta$. | correct | S; figures recomputed (h2.*, mc.replicate) |
| `items[2].question` | Put the lines in order. | correct | S; figures recomputed (h2.*, mc.replicate) |
| `items[2].widget.answer` | key ["s1", "s2", "s3", "s4"] | correct | recomputed from the item (h2.*, mc.replicate); S |
| `items[2].widget.lines[0].text` | We need $\Phi\left(\dfrac{\delta\sqrt n}{\sigma} - z_\alpha\right) = 1 - \beta$: the power formula set to the… | correct | S; figures recomputed (h2.*, mc.replicate) |
| `items[2].widget.lines[1].text` | $\dfrac{\delta\sqrt n}{\sigma} - z_\alpha = z_\beta$: $\Phi$ is increasing, and $\Phi(z_\beta) = 1 - \beta$ | correct | S; figures recomputed (h2.*, mc.replicate) |
| `items[2].widget.lines[2].text` | $\sqrt n = \dfrac{(z_\alpha + z_\beta)\,\sigma}{\delta}$: add $z_\alpha$, then multiply by $\sigma/\delta$ | correct | S; figures recomputed (h2.*, mc.replicate) |
| `items[2].widget.lines[3].text` | $n = \left(\dfrac{(z_\alpha + z_\beta)\,\sigma}{\delta}\right)^2$: square both sides, both positive | correct | S; figures recomputed (h2.*, mc.replicate) |
| `items[2].feedback.correct` | Target, invert $\Phi$, isolate $\sqrt n$, square. | correct | read against the option or slip value it answers; S |
| `items[2].feedback.generic` | Not quite right. Each line undoes one operation on $n$. | correct | read against the option or slip value it answers; S |
| `items[2].feedback.byKey.s1` | The power target comes first. | correct | read against the option or slip value it answers; S |
| `items[2].feedback.byKey.s2` | Removing $\Phi$ needs the target equation first. | correct | read against the option or slip value it answers; S |
| `items[2].feedback.byKey.s3` | Isolating $\sqrt n$ needs $\Phi$ removed first. | correct | read against the option or slip value it answers; S |
| `items[2].feedback.byKey.s4` | Squaring is the last step. | correct | read against the option or slip value it answers; S |
| `items[2].explain.text` | Removing $\Phi$ is allowed because it is strictly increasing, so equal values mean equal arguments. With $z_\… | wrong | finding 3: printed arithmetic false at its printed precision (script F3.h2.i2) |
| `items[3].prose` | In data-mined signals, 2% are real. A test with power 0.9 at $\alpha = 0.05$ passes a signal. An independent … | correct | S; figures recomputed (h2.*, mc.replicate) |
| `items[3].question` | What is $P(\text{real} \mid \text{both pass})$? | correct | S; figures recomputed (h2.*, mc.replicate) |
| `items[3].widget.answer` | key 0.869 tol {"abs": 0.003} | correct | recomputed from the item (h2.*, mc.replicate); S |
| `items[3].widget.accept` | 0.869 ± 0.003 | correct | S; figures recomputed (h2.*, mc.replicate) |
| `items[3].widget.wrong[0]` | slip single: {"value": 0.269, "tol": {"abs": 0.003}} | correct | recomputed from the mistake its feedback line names (h2.*, mc.replicate) |
| `items[3].widget.wrong[1]` | slip one-minus-alpha-sq: {"value": 0.9975, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (h2.*, mc.replicate) |
| `items[3].widget.wrong[2]` | slip power-sq: {"value": 0.81, "tol": {"abs": 0.003}} | correct | recomputed from the mistake its feedback line names (h2.*, mc.replicate) |
| `items[3].feedback.correct` | Odds $1{:}49$ times $18 \times 18$ give $324{:}49$, so 0.869. | correct | read against the option or slip value it answers; S |
| `items[3].feedback.generic` | Not quite right. Each pass multiplies the odds by $0.9/0.05 = 18$. | correct | read against the option or slip value it answers; S |
| `items[3].feedback.byKey.single` | 0.269 is after one pass. The replication multiplies the odds by 18 again. | correct | read against the option or slip value it answers; S |
| `items[3].feedback.byKey.one-minus-alpha-sq` | You read $1 - 0.05^2$ as the chance it is real. That ignores the 2% base rate. | correct | read against the option or slip value it answers; S |
| `items[3].feedback.byKey.power-sq` | 0.81 is the chance a real signal passes twice, the reverse of what is asked. | correct | read against the option or slip value it answers; S |
| `items[3].explain.text` | Prior odds $2{:}98 = 1{:}49$. Each independent pass multiplies by 18: $324{:}49$, so $P = 324/373 = 0.869$. O… | correct | S; figures recomputed (h2.*, mc.replicate) |
| `items[4].prose` | Write a paired $t$ test by hand. Take the differences $d_i = x_i - y_i$, then return $\bar d/(s_d/\sqrt n)$, … | correct | S; figures recomputed (h2.*, mc.replicate) |
| `items[4].question` | Complete `paired_t(x, y)`. | correct | S; figures recomputed (h2.*, mc.replicate) |
| `items[4].widget.solution` | model solution: paired_t(x, y): | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `items[4].widget.starter` | starter leaves the body open and fails the tests | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `items[4].widget.tests[0]` | paired_t([6.1, 9.8, 4.3, 12.5, 7.2, 5.0, 10.9, 8.0], [5.2, 8.2, 4.1, 11.1, 6.1, 5.3, 9.1, 7.1]) -> 3.80000000… | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `items[4].widget.tests[1]` | paired_t([3, 5, 4, 6], [1, 2, 2, 5]) -> 4.898979485566356 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `items[4].widget.tests[2]` | paired_t([10, 20, 30], [11, 19, 32]) -> -0.7559289460184544 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `items[4].widget.tests[3]` | paired_t([0.5, -0.2, 1.1, 0.3, 0.9], [0.1, -0.4, 0.4, 0.4, 0.2]) -> 2.484137711750331 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `items[4].widget.tests[4]` | paired_t([1, 2, 3], [1, 2]) -> ValueError (raises) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `items[4].widget.examples[0]` | paired_t([6.1, 9.8, 4.3, 12.5, 7.2, 5.0, 10.9, 8.0], [5.2, 8.2, 4.1, 11.1, 6.1, 5.3, 9.1, 7.1]) -> 3.80000000… | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `items[4].widget.how` | Check runs 5 hidden tests: four compared with `math.isclose` against scipy.stats.ttest_rel, one expecting Val… | correct | S; figures recomputed (h2.*, mc.replicate) |
| `items[4].feedback.correct` | Your function matches SciPy's paired test. | correct | read against the option or slip value it answers; S |
| `items[4].feedback.generic` | Some tests failed. Work on the differences, use $n - 1$ in the sd, and check the lengths first. | correct | read against the option or slip value it answers; S |
| `items[4].feedback.byKey.error` | Your code stopped with an error. Replace the `...` with the body. | correct | read against the option or slip value it answers; S |
| `items[4].explain.text` | On the lesson's algorithm data it returns 3.80. Checking lengths first matters, because `zip` silently drops … | correct | S; figures recomputed (h2.*, mc.replicate) |
| `items[5].prose` | A quant tests 50 strategies a year on 2 years (504 days) of data each. 10% have a true Sharpe ratio of 1, so … | correct | S; figures recomputed (h2.*, mc.replicate) |
| `items[5].question` | Of the strategies that pass, what share have a real edge? | correct | S; figures recomputed (h2.*, mc.replicate) |
| `items[5].widget.answer` | key 0.476 tol {"abs": 0.005} | correct | recomputed from the item (h2.*, mc.replicate); S |
| `items[5].widget.accept` | 0.476 ± 0.005 | correct | S; figures recomputed (h2.*, mc.replicate) |
| `items[5].widget.wrong[0]` | slip power: {"value": 0.409, "tol": {"abs": 0.003}} | correct | recomputed from the mistake its feedback line names (h2.*, mc.replicate) |
| `items[5].widget.wrong[1]` | slip one-minus-alpha: {"value": 0.95, "tol": {"abs": 0.003}} | correct | recomputed from the mistake its feedback line names (h2.*, mc.replicate) |
| `items[5].widget.wrong[2]` | slip full-power: {"value": 0.64, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (h2.*, mc.replicate) |
| `items[5].feedback.correct` | Power 0.409, so $0.0409/(0.0409 + 0.045) = 0.476$. | correct | read against the option or slip value it answers; S |
| `items[5].feedback.generic` | Not quite right. Find the power first: shift $= 0.063 \times \sqrt{504} = 1.414$. | correct | read against the option or slip value it answers; S |
| `items[5].feedback.byKey.power` | 0.409 is the power, the share of real strategies that pass. You want the share of passes that are real. | correct | read against the option or slip value it answers; S |
| `items[5].feedback.byKey.full-power` | That assumes 80% power. With two years of data the power is only 0.409. | correct | read against the option or slip value it answers; S |
| `items[5].feedback.byKey.one-minus-alpha` | 0.95 is $1 - \alpha$, the chance a dud fails. Weigh the passes by the base rate. | correct | read against the option or slip value it answers; S |
| `items[5].explain.text` | Shift $= \sqrt{504/252} = 1.414$, so power $= \Phi(1.414 - 1.645) = 0.409$. Real passes: $0.1 \times 0.409 = … | correct | S; figures recomputed (h2.*, mc.replicate) |
| `items[6].prompt` | Over one quarter of 60 days, desk A made a mean £12,400 a day, with sd £41,000. Desk B made £3,100 a day, wit… | correct | S; figures recomputed (h2.*, mc.replicate) |
| `items[6].model` | **(a)** The two desks are separate samples, so we use Welch's statistic. $$\begin{aligned} \text{SE} &= \sqrt… | correct | S; figures recomputed (h2.*, mc.replicate) |
| `items[6].rubric[0].text` | (2) Computes SE $\approx \text{£}6{,}410$ and $t \approx 1.45$ with Welch's formula. | correct | S; figures recomputed (h2.*, mc.replicate) |
| `items[6].rubric[1].text` | (1) Compares with a critical value near 1.98 (or $p \approx 0.15$) and does not reject equal means. | correct | S; figures recomputed (h2.*, mc.replicate) |
| `items[6].rubric[2].text` | (2) Explains that each $p$ tests a desk against zero, and that only the test of the gap compares the desks. | correct | S; figures recomputed (h2.*, mc.replicate) |
| `items[6].rubric[3].text` | (2) Sets $9{,}300\sqrt n/49{,}649 = 1.96 + 0.842$ and finds about 224 days each. | correct | S; figures recomputed (h2.*, mc.replicate) |
| `items[6].rubric[4].text` | (2) Gives the interval of roughly $-\text{£}3{,}400$ to $\text{£}22{,}000$ and reads it correctly. | correct | S; figures recomputed (h2.*, mc.replicate) |
| `items[6].rubric[5].text` | (1) Names independence of days (autocorrelation or shared market days) as an assumption that may fail. | correct | S; figures recomputed (h2.*, mc.replicate) |
| `items[7].prose` | A factor paper's abstract says: “Our signal is significant at $p = 0.004$, so there is a 99.6% chance it is r… | correct | S; figures recomputed (h2.*, mc.replicate) |
| `items[7].question` | Which criticisms are correct? Select all that apply. | correct | S; figures recomputed (h2.*, mc.replicate) |
| `items[7].widget.options[0].text` | KEY 99.6% reads $1 - p$ as the chance the signal is real | correct | recomputed from the item (h2.*, mc.replicate); S |
| `items[7].widget.options[1].text` | KEY Reporting the best of 40 specifications makes a small $p$ likely even with no signal | correct | recomputed from the item (h2.*, mc.replicate); S |
| `items[7].widget.options[2].text` | KEY The abstract gives no effect size or confidence interval | correct | recomputed from the item (h2.*, mc.replicate); S |
| `items[7].widget.options[3].text` | option $p = 0.004$ is too small to be believable | correct | recomputed from the mistake its feedback line names (h2.*, mc.replicate) |
| `items[7].widget.options[3].why` | Small $p$-values happen with real effects and big samples. The problem is how this one was chosen. | correct | read against the option or slip value it answers; S |
| `items[7].widget.options[4].text` | option Nothing is wrong, because 0.004 is below 0.05 | correct | recomputed from the mistake its feedback line names (h2.*, mc.replicate) |
| `items[7].widget.options[4].why` | Being below 0.05 does not repair a reversed conditional or a best-of-40 choice. | correct | read against the option or slip value it answers; S |
| `items[7].feedback.correct` | Reversed conditional, choosing after looking, no effect size. | correct | read against the option or slip value it answers; S |
| `items[7].feedback.generic` | Not quite right. Check each sentence of the abstract against what a $p$-value means. | correct | read against the option or slip value it answers; S |
| `items[7].explain.text` | $p$ assumes no signal, so $1 - p$ is not the chance it is real. Choosing the best of 40 inflates the chance o… | correct | S; figures recomputed (h2.*, mc.replicate) |
| `items[8].prose` | A desk wants to know whether a new hedging rule cuts daily hedging cost. It can run both rules side by side o… | correct | S; figures recomputed (h2.*, mc.replicate) |
| `items[8].question` | Which design and test give the most power for the same 40 days of each? | correct | S; figures recomputed (h2.*, mc.replicate) |
| `items[8].widget.options[0].text` | KEY Run both on the same days and test the daily differences | correct | recomputed from the item (h2.*, mc.replicate); S |
| `items[8].widget.options[1].text` | option Run the new rule on later days and use Welch's test | correct | recomputed from the mistake its feedback line names (h2.*, mc.replicate) |
| `items[8].widget.options[1].why` | Later days bring different markets, which adds noise the comparison cannot remove. | correct | read against the option or slip value it answers; S |
| `items[8].widget.options[2].text` | option Run both on the same days but use a pooled two-sample test | correct | recomputed from the mistake its feedback line names (h2.*, mc.replicate) |
| `items[8].widget.options[2].why` | That treats paired days as independent, throwing away the shared noise and with it power. | correct | read against the option or slip value it answers; S |
| `items[8].widget.options[3].text` | option Test each rule's cost against zero and compare the verdicts | correct | recomputed from the mistake its feedback line names (h2.*, mc.replicate) |
| `items[8].widget.options[3].why` | Two separate verdicts do not test the difference between the rules. | correct | read against the option or slip value it answers; S |
| `items[8].feedback.correct` | Same days and a paired test cancel the shared market noise. | correct | read against the option or slip value it answers; S |
| `items[8].feedback.generic` | Not quite right. Ask which design lets the shared market noise cancel. | correct | read against the option or slip value it answers; S |
| `items[8].explain.text` | Hedging cost swings with the market. On the same days both rules see the same swings, so the daily difference… | correct | S; figures recomputed (h2.*, mc.replicate) |

## problems-2 (219 rows)

S = level 2 sources (Casella and Berger 8.3.1; Welch 1947; Bayes in odds form).

| JSON path | claim | verdict | basis |
|---|---|---|---|
| `items[0].prose` | A seed firm tests whether a new fertiliser raises wheat yield. A plot's yield has a known sd of 1.2 tonnes a … | correct | S; figures recomputed (p2.*) |
| `items[0].parts[0].question` | If the fertiliser works, where is $z$ centred for a trial of 36 plots? Give 2 decimal places. | correct | S; figures recomputed (p2.*) |
| `items[0].parts[0].widget.answer` | key 2.25 tol {"abs": 0.005} | correct | recomputed from the item (p2.*); S |
| `items[0].parts[0].widget.wrong[0]` | slip over-sd: {"value": 0.375, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[0].parts[0].widget.wrong[1]` | slip over-n: {"value": 13.5, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[0].parts[0].feedback.correct` | The standard error is $\tfrac{1.2}{\sqrt{36}} = 0.2$, so the centre is $\tfrac{0.45}{0.2} = 2.25$. | correct | read against the option or slip value it answers; S |
| `items[0].parts[0].feedback.generic` | Not quite. Under $H_1$, $z$ is centred at the effect over the standard error, $\tfrac{\delta\sqrt n}{\sigma}$. | correct | read against the option or slip value it answers; S |
| `items[0].parts[0].feedback.byKey.over-sd` | You divided by the sd of one plot. The mean of 36 plots has standard error $\tfrac{1.2}{6} = 0.2$. | correct | read against the option or slip value it answers; S |
| `items[0].parts[0].feedback.byKey.over-n` | You divided the sd by 36. The standard error divides by $\sqrt{36} = 6$. | correct | read against the option or slip value it answers; S |
| `items[0].parts[0].explain.text` | A true gain of 0.45 is $\tfrac{0.45}{0.2} = 2.25$ standard errors. So under $H_1$, $z$ is normal with mean 2.… | correct | S; figures recomputed (p2.*) |
| `items[0].parts[1].question` | Using the centre 2.25 from part 1, what is the power of one 36-plot trial? You are told $\Phi(0.605) = 0.7274… | correct | S; figures recomputed (p2.*) |
| `items[0].parts[1].widget.answer` | key 0.7274 tol {"abs": 5e-05} | correct | recomputed from the item (p2.*); S |
| `items[0].parts[1].widget.wrong[0]` | slip beta: {"value": 0.2726, "tol": {"abs": 5e-05}} | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[0].parts[1].widget.wrong[1]` | slip alpha: {"value": 0.05, "tol": {"abs": 5e-05}} | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[0].parts[1].widget.wrong[2]` | slip centre-only: {"value": 0.9878, "tol": {"abs": 5e-05}} | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[0].parts[1].feedback.correct` | Power $= P(z > 1.645) = \Phi(2.25 - 1.645) = \Phi(0.605) = 0.7274$. | correct | read against the option or slip value it answers; S |
| `items[0].parts[1].feedback.generic` | Not quite. Power is the area of the $H_1$ curve past the cut-off. | correct | read against the option or slip value it answers; S |
| `items[0].parts[1].feedback.byKey.beta` | That is $\beta$, the chance of missing a working fertiliser. Power is $1 - \beta$. | correct | read against the option or slip value it answers; S |
| `items[0].parts[1].feedback.byKey.alpha` | That is $\alpha$, the chance of rejecting when the fertiliser does nothing. Power is the chance of rejecting … | correct | read against the option or slip value it answers; S |
| `items[0].parts[1].feedback.byKey.centre-only` | That is $\Phi$ at the centre itself. Power is the area past the cut-off, so subtract 1.645 first: $\Phi(2.25 … | correct | read against the option or slip value it answers; S |
| `items[0].parts[1].explain.text` | Under $H_1$ the cut-off sits $2.25 - 1.645 = 0.605$ below the centre. So the trial rejects with chance $\Phi(… | correct | S; figures recomputed (p2.*) |
| `items[0].parts[2].question` | The firm could run two independent 36-plot trials, launching if either rejects. Suppose the fertiliser works.… | correct | S; figures recomputed (p2.*) |
| `items[0].parts[2].widget.answer` | key 0.9257 tol {"abs": 5e-05} | correct | recomputed from the item (p2.*); S |
| `items[0].parts[2].widget.wrong[0]` | slip both: {"value": 0.5291, "tol": {"abs": 5e-05}} | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[0].parts[2].widget.wrong[1]` | slip added: {"value": 1.4548, "tol": {"abs": 5e-05}} | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[0].parts[2].widget.wrong[2]` | slip carried: {"value": 0.4709, "tol": {"abs": 5e-05}} | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[0].parts[2].feedback.correct` | Both miss with chance $(1 - 0.7274)^2 = 0.2726^2 = 0.0743$, so at least one rejects with chance $1 - 0.0743 =… | correct | read against the option or slip value it answers; S |
| `items[0].parts[2].feedback.generic` | Not quite. Find the chance that both trials miss, then take its complement. | correct | read against the option or slip value it answers; S |
| `items[0].parts[2].feedback.byKey.both` | That is the chance both reject, $0.7274^2$. Either one is enough, so take 1 minus the chance both miss. | correct | read against the option or slip value it answers; S |
| `items[0].parts[2].feedback.byKey.added` | You added the two powers. Chances of events that can both happen do not add; use 1 minus the chance both miss. | correct | read against the option or slip value it answers; S |
| `items[0].parts[2].feedback.byKey.carried` | You used 0.2726 as the power, which is $\beta$. With power 0.7274 both miss with chance $0.2726^2$, so the an… | correct | read against the option or slip value it answers; S |
| `items[0].parts[2].explain.text` | The trials are independent, so both miss with chance $0.2726^2 = 0.0743$. The either rule finds a working fer… | correct | S; figures recomputed (p2.*) |
| `items[0].parts[3].question` | Instead, the firm could run one trial of 72 plots at the same 5% level. Using the centre 2.25 for 36 plots fr… | correct | S; figures recomputed (p2.*) |
| `items[0].parts[3].widget.answer` | key 0.9379 tol {"abs": 5e-05} | correct | recomputed from the item (p2.*); S |
| `items[0].parts[3].widget.wrong[0]` | slip beta: {"value": 0.0621, "tol": {"abs": 5e-05}} | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[0].parts[3].widget.wrong[1]` | slip unchanged: {"value": 0.7274, "tol": {"abs": 5e-05}} | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[0].parts[3].widget.wrong[2]` | slip centre-only: {"value": 0.9993, "tol": {"abs": 5e-05}} | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[0].parts[3].feedback.correct` | The centre is $2.25\sqrt 2 \approx 3.182$, which is $1.537$ past 1.645, so the power is $\Phi(1.537) = 0.9379… | correct | read against the option or slip value it answers; S |
| `items[0].parts[3].feedback.generic` | Not quite. Subtract the cut-off from the new centre and read $\Phi$ there. | correct | read against the option or slip value it answers; S |
| `items[0].parts[3].feedback.byKey.beta` | That is the chance the 72-plot trial misses. Power is $\Phi(1.537) = 0.9379$ itself. | correct | read against the option or slip value it answers; S |
| `items[0].parts[3].feedback.byKey.unchanged` | That is the power of 36 plots. Doubling the plots moves the centre to $2.25\sqrt 2 = 3.182$. | correct | read against the option or slip value it answers; S |
| `items[0].parts[3].feedback.byKey.centre-only` | That is $\Phi$ at the centre, 3.182. Subtract the cut-off first: $\Phi(3.182 - 1.645) = \Phi(1.537)$. | correct | read against the option or slip value it answers; S |
| `items[0].parts[3].explain.text` | Doubling $n$ multiplies the centre by $\sqrt 2$, to 3.182. The cut-off is 1.537 below it, so one 72-plot tria… | correct | S; figures recomputed (p2.*) |
| `items[0].parts[4].question` | Using parts 3 and 4, which plan should the firm choose? A fertiliser that does nothing passes the either rule… | correct | S; figures recomputed (p2.*) |
| `items[0].parts[4].widget.options[0].text` | KEY One 72-plot trial: more power, 0.9379 against 0.9257, and $\alpha = 0.05$ against 0.0975 | correct | recomputed from the item (p2.*); S |
| `items[0].parts[4].widget.options[1].text` | option Two trials with the either rule, since it gives two chances to find the gain | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[0].parts[4].widget.options[1].why` | Two chances also nearly double the risk of launching a useless fertiliser, to 0.0975. And its power, 0.9257, … | correct | read against the option or slip value it answers; S |
| `items[0].parts[4].widget.options[2].text` | option Two trials, launching only if both reject, as that rules out luck | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[0].parts[4].widget.options[2].why` | Requiring both cuts the power to $0.7274^2 = 0.5291$, far below one trial of 72 plots. | correct | read against the option or slip value it answers; S |
| `items[0].parts[4].widget.options[3].text` | option Either plan, since both use 72 plots in all | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[0].parts[4].widget.options[3].why` | The plots are the same but the rules differ. One test on 72 plots has the higher power and the lower $\alpha$. | correct | read against the option or slip value it answers; S |
| `items[0].parts[4].feedback.correct` | The single trial has power 0.9379 and $\alpha = 0.05$; the either rule has power 0.9257 and $\alpha = 0.0975$… | correct | read against the option or slip value it answers; S |
| `items[0].parts[4].feedback.generic` | Not quite. Compare both errors for each plan: the power, and the chance of passing a useless fertiliser. | correct | read against the option or slip value it answers; S |
| `items[0].parts[4].feedback.byKey.either` | Two chances also nearly double the risk of launching a useless fertiliser, to 0.0975. And its power, 0.9257, … | correct | read against the option or slip value it answers; S |
| `items[0].parts[4].feedback.byKey.both` | Requiring both cuts the power to $0.7274^2 = 0.5291$, far below one trial of 72 plots. | correct | read against the option or slip value it answers; S |
| `items[0].parts[4].feedback.byKey.same` | The plots are the same but the rules differ. One test on 72 plots has the higher power and the lower $\alpha$. | correct | read against the option or slip value it answers; S |
| `items[0].parts[4].explain.text` | Pooling the plots moves the centre out by $\sqrt 2$ in a single test, with one chance of a false pass. The ei… | correct | S; figures recomputed (p2.*) |
| `items[1].prose` | A fleet manager compares the tread wear of two tyre brands, in mm per 10,000 miles. Brand A on 50 cars wears … | correct | S; figures recomputed (p2.*) |
| `items[1].parts[0].question` | What is the standard error of $\bar x_A - \bar x_B$, keeping each brand's own variance? Give 4 decimal places. | correct | S; figures recomputed (p2.*) |
| `items[1].parts[0].widget.answer` | key 0.1587 tol {"abs": 0.0001} | correct | recomputed from the item (p2.*); S |
| `items[1].parts[0].widget.wrong[0]` | slip sum-se: {"value": 0.2221, "tol": {"abs": 0.0002}} | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[1].parts[0].widget.wrong[1]` | slip variance: {"value": 0.0252, "tol": {"abs": 0.0001}} | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[1].parts[0].widget.wrong[2]` | slip same-n: {"value": 0.153, "tol": {"abs": 0.0001}} | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[1].parts[0].feedback.correct` | $\sqrt{\tfrac{0.81}{50} + \tfrac{0.36}{40}} = \sqrt{0.0162 + 0.009} = \sqrt{0.0252} \approx 0.1587$. | correct | read against the option or slip value it answers; S |
| `items[1].parts[0].feedback.generic` | Not quite. Add $\tfrac{s_A^2}{n_A}$ and $\tfrac{s_B^2}{n_B}$, then take the square root. | correct | read against the option or slip value it answers; S |
| `items[1].parts[0].feedback.byKey.sum-se` | You added the two standard errors, 0.1273 and 0.0949. Independent variances add, so add $\tfrac{s^2}{n}$ and … | correct | read against the option or slip value it answers; S |
| `items[1].parts[0].feedback.byKey.variance` | That is the variance of the gap. The standard error is its square root. | correct | read against the option or slip value it answers; S |
| `items[1].parts[0].feedback.byKey.same-n` | You divided both variances by 50. Brand B ran on 40 cars, so its variance of the mean is $\tfrac{0.36}{40}$. | correct | read against the option or slip value it answers; S |
| `items[1].parts[0].explain.text` | The two samples are independent, so their variances of the mean add: $0.0162 + 0.009 = 0.0252$. Its root, 0.1… | correct | S; figures recomputed (p2.*) |
| `items[1].parts[1].question` | Using the standard error 0.1587 from part 1, what is Welch's $t$ for A minus B? Give 3 decimal places. | correct | S; figures recomputed (p2.*) |
| `items[1].parts[1].widget.answer` | key 2.5198 tol {"abs": 0.001} | correct | recomputed from the item (p2.*); S |
| `items[1].parts[1].widget.wrong[0]` | slip carried: {"value": 1.801, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[1].parts[1].widget.wrong[1]` | slip over-variance: {"value": 15.873, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[1].parts[1].feedback.correct` | $t = \tfrac{3.2 - 2.8}{0.1587} \approx 2.520$. | correct | read against the option or slip value it answers; S |
| `items[1].parts[1].feedback.generic` | Not quite. Divide the gap in means by its standard error. | correct | read against the option or slip value it answers; S |
| `items[1].parts[1].feedback.byKey.carried` | You used 0.2221, the sum of the two standard errors. With 0.1587, $t = 2.520$. | correct | read against the option or slip value it answers; S |
| `items[1].parts[1].feedback.byKey.over-variance` | You divided by 0.0252, the variance. Divide the gap by its standard error, 0.1587. | correct | read against the option or slip value it answers; S |
| `items[1].parts[1].explain.text` | The gap is 0.4 mm, which is $\tfrac{0.4}{0.1587} \approx 2.520$ standard errors. | correct | S; figures recomputed (p2.*) |
| `items[1].parts[2].question` | With 90 cars, treat $t$ as standard normal. Using $t = 2.520$ from part 2 and $\Phi(2.52) = 0.9941$, what is … | correct | S; figures recomputed (p2.*) |
| `items[1].parts[2].widget.answer` | key 0.0118 tol {"abs": 0.0001} | correct | recomputed from the item (p2.*); S |
| `items[1].parts[2].widget.wrong[0]` | slip one-sided: {"value": 0.0059, "tol": {"abs": 0.0001}} | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[1].parts[2].widget.wrong[1]` | slip inside: {"value": 0.9882, "tol": {"abs": 0.0001}} | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[1].parts[2].feedback.correct` | $p = 2\left(1 - \Phi(2.52)\right) = 2 \times 0.0059 = 0.0118$. | correct | read against the option or slip value it answers; S |
| `items[1].parts[2].feedback.generic` | Not quite. Double the tail beyond $\|t\|$. | correct | read against the option or slip value it answers; S |
| `items[1].parts[2].feedback.byKey.one-sided` | That is one tail. The question is whether the wears differ in either direction, so both tails count. | correct | read against the option or slip value it answers; S |
| `items[1].parts[2].feedback.byKey.inside` | That is the area between $-2.52$ and 2.52. The p-value is the area outside them. | correct | read against the option or slip value it answers; S |
| `items[1].parts[2].explain.text` | Each tail beyond 2.52 holds $1 - 0.9941 = 0.0059$, and a two-sided test counts both: $p = 0.0118$. | correct | S; figures recomputed (p2.*) |
| `items[1].parts[3].question` | Using $p = 0.0118$ from part 3, which statement is right? | correct | S; figures recomputed (p2.*) |
| `items[1].parts[3].widget.options[0].text` | KEY With equal mean wear, a gap at least this large would arise in about 1.2% of trials | correct | recomputed from the item (p2.*); S |
| `items[1].parts[3].widget.options[1].text` | option There is a 1.2% chance that the two brands wear alike | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[1].parts[3].widget.options[1].why` | A p-value assumes the brands wear alike. It is not the chance that they do. | correct | read against the option or slip value it answers; S |
| `items[1].parts[3].widget.options[2].text` | option Brand A wears far faster, because p is so small | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[1].parts[3].widget.options[2].why` | A small p says the gap is hard to put down to luck. Its size is the 0.4 mm itself, which p does not measure. | correct | read against the option or slip value it answers; S |
| `items[1].parts[3].widget.options[3].text` | option A repeat of the trial would be significant 98.8% of the time | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[1].parts[3].widget.options[3].why` | That would be the power of a repeat trial, which depends on the true gap. $1 - p$ is not the power. | correct | read against the option or slip value it answers; S |
| `items[1].parts[3].feedback.correct` | $p$ is $P(\text{a gap at least this extreme} \mid H_0)$: with equal mean wear, about 1.2% of such trials show… | correct | read against the option or slip value it answers; S |
| `items[1].parts[3].feedback.generic` | Not quite. Ask what a p-value assumes before it is computed. | correct | read against the option or slip value it answers; S |
| `items[1].parts[3].feedback.byKey.chance-null` | A p-value assumes the brands wear alike. It is not the chance that they do. | correct | read against the option or slip value it answers; S |
| `items[1].parts[3].feedback.byKey.size` | A small p says the gap is hard to put down to luck. Its size is the 0.4 mm itself, which p does not measure. | correct | read against the option or slip value it answers; S |
| `items[1].parts[3].feedback.byKey.repeat` | That would be the power of a repeat trial, which depends on the true gap. $1 - p$ is not the power. | correct | read against the option or slip value it answers; S |
| `items[1].parts[3].explain.text` | Every p-value is computed in a world where $H_0$ holds. It measures how surprising the data are there, not ho… | correct | S; figures recomputed (p2.*) |
| `items[2].prose` | A shoe maker tests whether its new racing shoe makes runners faster. Nine runners each run the same 5 km cour… | correct | S; figures recomputed (p2.*) |
| `items[2].parts[0].question` | What is the mean difference $\bar d$, in seconds? | correct | S; figures recomputed (p2.*) |
| `items[2].parts[0].widget.answer` | key -4 tol {"abs": 0} | correct | recomputed from the item (p2.*); S |
| `items[2].parts[0].widget.wrong[0]` | slip n-minus-one: {"value": -4.5, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[2].parts[0].widget.wrong[1]` | slip sign: {"value": 4, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[2].parts[0].feedback.correct` | The total is $-36$ seconds, and $\tfrac{-36}{9} = -4$. | correct | read against the option or slip value it answers; S |
| `items[2].parts[0].feedback.generic` | Not quite. Add the nine differences and divide by 9. | correct | read against the option or slip value it answers; S |
| `items[2].parts[0].feedback.byKey.n-minus-one` | You divided the total, $-36$, by 8. The mean divides by the number of runners, 9. | correct | read against the option or slip value it answers; S |
| `items[2].parts[0].feedback.byKey.sign` | The differences are new minus old, and most are negative. Their mean is $-4$, not 4. | correct | read against the option or slip value it answers; S |
| `items[2].parts[0].explain.text` | The nine differences sum to $-36$, so $\bar d = -4$: the new shoe is 4 seconds faster on average. | correct | S; figures recomputed (p2.*) |
| `items[2].parts[1].question` | Using $\bar d = -4$ from part 1, what is the sd $s_d$ of the differences, dividing by $n - 1$? | correct | S; figures recomputed (p2.*) |
| `items[2].parts[1].widget.answer` | key 3 tol {"abs": 0} | correct | recomputed from the item (p2.*); S |
| `items[2].parts[1].widget.wrong[0]` | slip divide-by-n: {"value": 2.828, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[2].parts[1].widget.wrong[1]` | slip variance: {"value": 9, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[2].parts[1].widget.wrong[2]` | slip carried: {"value": 3.046, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[2].parts[1].feedback.correct` | The deviations from $-4$ are $-3, 1, -5, 3, 0, -1, 5, 1, -1$. Their squares sum to 72, so $s_d^2 = \tfrac{72}… | correct | read against the option or slip value it answers; S |
| `items[2].parts[1].feedback.generic` | Not quite. Square each deviation from $-4$, add, divide by 8, then take the square root. | correct | read against the option or slip value it answers; S |
| `items[2].parts[1].feedback.byKey.divide-by-n` | You divided 72 by 9. With $\bar d$ estimated from the same data, divide by $n - 1 = 8$. | correct | read against the option or slip value it answers; S |
| `items[2].parts[1].feedback.byKey.variance` | That is $s_d^2$. The sd is its square root. | correct | read against the option or slip value it answers; S |
| `items[2].parts[1].feedback.byKey.carried` | You measured the deviations from $-4.5$. From $\bar d = -4$ the squares sum to 72, so $s_d = 3$. | correct | read against the option or slip value it answers; S |
| `items[2].parts[1].explain.text` | Dividing by 8 allows for $\bar d$ being fitted to the same nine numbers. So $s_d = \sqrt{\tfrac{72}{8}} = 3$ … | correct | S; figures recomputed (p2.*) |
| `items[2].parts[2].question` | Using $\bar d = -4$ and $s_d = 3$, what is the paired $t$ statistic? Give a decimal. | correct | S; figures recomputed (p2.*) |
| `items[2].parts[2].widget.answer` | key -4 tol {"abs": 0.005} | correct | recomputed from the item (p2.*); S |
| `items[2].parts[2].widget.wrong[0]` | slip over-sd: {"value": -1.333, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[2].parts[2].widget.wrong[1]` | slip root-eight: {"value": -3.771, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[2].parts[2].widget.wrong[2]` | slip carried: {"value": -4.243, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[2].parts[2].widget.wrong[3]` | slip sign: {"value": 4, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[2].parts[2].feedback.correct` | $t = \tfrac{\bar d}{s_d/\sqrt n} = \tfrac{-4}{3/3} = -4$. | correct | read against the option or slip value it answers; S |
| `items[2].parts[2].feedback.generic` | Not quite. Divide $\bar d$ by $\tfrac{s_d}{\sqrt 9}$. | correct | read against the option or slip value it answers; S |
| `items[2].parts[2].feedback.byKey.over-sd` | You divided by $s_d$ itself. The mean of 9 differences has standard error $\tfrac{3}{\sqrt 9} = 1$. | correct | read against the option or slip value it answers; S |
| `items[2].parts[2].feedback.byKey.root-eight` | You divided $s_d$ by $\sqrt 8$. The curve has 8 degrees of freedom, but the standard error uses $\sqrt 9$. | correct | read against the option or slip value it answers; S |
| `items[2].parts[2].feedback.byKey.carried` | You used $s_d = 2.828$, from dividing by 9. With $s_d = 3$ the statistic is $-4$. | correct | read against the option or slip value it answers; S |
| `items[2].parts[2].feedback.byKey.sign` | The mean difference is $-4$, so the statistic is negative: the new times are lower. | correct | read against the option or slip value it answers; S |
| `items[2].parts[2].explain.text` | The standard error of $\bar d$ is $\tfrac{3}{\sqrt 9} = 1$ second, so $t = -4$. It follows $t_8$, as nine dif… | correct | S; figures recomputed (p2.*) |
| `items[2].parts[3].question` | Using $t = -4$ from part 3, which analysis and conclusion are right at 5%? The one-sided 5% cut-off of $t_8$ … | correct | S; figures recomputed (p2.*) |
| `items[2].parts[3].widget.options[0].text` | KEY Paired: each runner ran both shoes, and $t = -4$ is below $-1.860$, so reject $H_0$ | correct | recomputed from the item (p2.*); S |
| `items[2].parts[3].widget.options[1].text` | option Welch's test on the old times against the new, as two groups of 9 | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[2].parts[3].widget.options[1].why` | The groups are not independent: each new time has a partner run by the same runner. Pairing cancels the sprea… | correct | read against the option or slip value it answers; S |
| `items[2].parts[3].widget.options[2].text` | option A $z$ test with cut-off 1.645, as the gain of 4 seconds is known | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[2].parts[3].widget.options[2].why` | The sd of the differences was estimated from 9 runners, so $t$ follows $t_8$ and the cut-off is 1.860. | correct | read against the option or slip value it answers; S |
| `items[2].parts[3].widget.options[3].text` | option Paired, but fail to reject, because nine runners are too few | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[2].parts[3].widget.options[3].why` | Nine runners can be enough when the differences are steady. $t = -4$ is well past $-1.860$. | correct | read against the option or slip value it answers; S |
| `items[2].parts[3].feedback.correct` | Each runner is their own control, so the test is paired. $t = -4$ is far below $-1.860$, so the new shoe is f… | correct | read against the option or slip value it answers; S |
| `items[2].parts[3].feedback.generic` | Not quite. Ask whether each new time has a natural partner, then compare $t$ with the cut-off. | correct | read against the option or slip value it answers; S |
| `items[2].parts[3].feedback.byKey.welch` | The groups are not independent: each new time has a partner run by the same runner. Pairing cancels the sprea… | correct | read against the option or slip value it answers; S |
| `items[2].parts[3].feedback.byKey.normal` | The sd of the differences was estimated from 9 runners, so $t$ follows $t_8$ and the cut-off is 1.860. | correct | read against the option or slip value it answers; S |
| `items[2].parts[3].feedback.byKey.too-few` | Nine runners can be enough when the differences are steady. $t = -4$ is well past $-1.860$. | correct | read against the option or slip value it answers; S |
| `items[2].parts[3].explain.text` | Runners differ from each other by far more than 4 seconds. Pairing takes those differences out, leaving the s… | correct | S; figures recomputed (p2.*) |
| `items[2].parts[4].question` | A larger trial should have 80% power to detect a gain of 1.5 seconds, one-sided at 5%. Using $s_d = 3$ from p… | correct | S; figures recomputed (p2.*) |
| `items[2].parts[4].widget.answer` | key 25 tol {"abs": 0} | correct | recomputed from the item (p2.*); S |
| `items[2].parts[4].widget.wrong[0]` | slip not-rounded: {"value": 24.72, "tol": {"abs": 0.05}} | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[2].parts[4].widget.wrong[1]` | slip rounded-down: {"value": 24, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[2].parts[4].widget.wrong[2]` | slip no-square: {"value": 13, "tol": {"abs": 0.65}} | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[2].parts[4].widget.wrong[3]` | slip carried: {"value": 22, "tol": {"abs": 0.05}} | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[2].parts[4].feedback.correct` | $\tfrac{\sigma}{\delta} = \tfrac{3}{1.5} = 2$, and $6.18 \times 4 = 24.72$ rounds up to $n = 25$ runners. | correct | read against the option or slip value it answers; S |
| `items[2].parts[4].feedback.generic` | Not quite. Work out $\tfrac{\sigma}{\delta}$, square it, multiply by 6.18, then round up. | correct | read against the option or slip value it answers; S |
| `items[2].parts[4].feedback.byKey.not-rounded` | That is $n$ before rounding. A trial needs whole runners, and 24 fall short, so round up to 25. | correct | read against the option or slip value it answers; S |
| `items[2].parts[4].feedback.byKey.rounded-down` | 24 runners give a little under 80% power. Round up, to 25. | correct | read against the option or slip value it answers; S |
| `items[2].parts[4].feedback.byKey.no-square` | You left $\tfrac{\sigma}{\delta} = 2$ unsquared. The sample size grows with its square: $6.18 \times 4$. | correct | read against the option or slip value it answers; S |
| `items[2].parts[4].feedback.byKey.carried` | You used $s_d = 2.828$, from dividing by 9. With $s_d = 3$, $n = 6.18 \times 4 = 24.72$, so 25 runners. | correct | read against the option or slip value it answers; S |
| `items[2].parts[4].explain.text` | The paired design uses the sd of a difference, 3 seconds, not the far larger spread between runners. So the n… | correct | S; figures recomputed (p2.*) |
| `items[3].prose` | A clinic screens patients with a blood marker. In healthy patients the marker is normal with mean 50 and sd 1… | correct | S; figures recomputed (p2.*) |
| `items[3].parts[0].question` | What is $\alpha$, the chance that a healthy patient is flagged? You are told $\Phi(1.8) = 0.9641$. Give 4 dec… | correct | S; figures recomputed (p2.*) |
| `items[3].parts[0].widget.answer` | key 0.0359 tol {"abs": 5e-05} | correct | recomputed from the item (p2.*); S |
| `items[3].parts[0].widget.wrong[0]` | slip lower: {"value": 0.9641, "tol": {"abs": 5e-05}} | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[3].parts[0].widget.wrong[1]` | slip two-tail: {"value": 0.0718, "tol": {"abs": 0.00015}} | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[3].parts[0].widget.wrong[2]` | slip disease-curve: {"value": 0.6554, "tol": {"abs": 5e-05}} | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[3].parts[0].feedback.correct` | $68$ is $\tfrac{68 - 50}{10} = 1.8$ sds above the healthy mean, so $\alpha = 1 - 0.9641 = 0.0359$. | correct | read against the option or slip value it answers; S |
| `items[3].parts[0].feedback.generic` | Not quite. Standardise 68 on the healthy curve and take the area above it. | correct | read against the option or slip value it answers; S |
| `items[3].parts[0].feedback.byKey.lower` | That is the chance a healthy patient is not flagged. $\alpha$ is the area above 68. | correct | read against the option or slip value it answers; S |
| `items[3].parts[0].feedback.byKey.two-tail` | You counted both tails. A flag needs a high marker only, so take the upper tail. | correct | read against the option or slip value it answers; S |
| `items[3].parts[0].feedback.byKey.disease-curve` | That is the chance a patient with the disease is flagged, the power. $\alpha$ uses the healthy curve, mean 50. | correct | read against the option or slip value it answers; S |
| `items[3].parts[0].explain.text` | A type I error flags a healthy patient. On the healthy curve 68 is 1.8 sds up, and the tail beyond it holds 0… | correct | S; figures recomputed (p2.*) |
| `items[3].parts[1].question` | Using the same cut-off of 68, what is $\beta$, the chance that a patient with the disease is not flagged? You… | correct | S; figures recomputed (p2.*) |
| `items[3].parts[1].widget.answer` | key 0.3446 tol {"abs": 5e-05} | correct | recomputed from the item (p2.*); S |
| `items[3].parts[1].widget.wrong[0]` | slip power: {"value": 0.6554, "tol": {"abs": 5e-05}} | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[3].parts[1].widget.wrong[1]` | slip healthy-curve: {"value": 0.9641, "tol": {"abs": 5e-05}} | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[3].parts[1].feedback.correct` | $68$ is $\tfrac{68 - 72}{10} = -0.4$ sds from the disease mean, so $\beta = \Phi(-0.4) = 1 - 0.6554 = 0.3446$. | correct | read against the option or slip value it answers; S |
| `items[3].parts[1].feedback.generic` | Not quite. Standardise 68 on the disease curve and take the area below it. | correct | read against the option or slip value it answers; S |
| `items[3].parts[1].feedback.byKey.power` | That is the chance the patient is flagged, the power. $\beta$ is the area below 68 on the disease curve. | correct | read against the option or slip value it answers; S |
| `items[3].parts[1].feedback.byKey.healthy-curve` | You used the healthy curve. $\beta$ is about patients with the disease, whose markers centre on 72. | correct | read against the option or slip value it answers; S |
| `items[3].parts[1].explain.text` | A type II error misses a patient with the disease. On that curve 68 sits 0.4 sds below the mean, so $\beta = … | correct | S; figures recomputed (p2.*) |
| `items[3].parts[2].question` | Using $\alpha = 0.0359$ from part 1 and $\beta = 0.3446$ from part 2, how many of 10,000 screened patients ar… | correct | S; figures recomputed (p2.*) |
| `items[3].parts[2].widget.answer` | key 483 tol {"abs": 0.5} | correct | recomputed from the item (p2.*); S |
| `items[3].parts[2].widget.wrong[0]` | slip true-only: {"value": 131, "tol": {"abs": 0.5}} | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[3].parts[2].widget.wrong[1]` | slip false-only: {"value": 352, "tol": {"abs": 0.5}} | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[3].parts[2].widget.wrong[2]` | slip beta-not-power: {"value": 421, "tol": {"abs": 0.5}} | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[3].parts[2].feedback.correct` | $9{,}800 \times 0.0359 = 351.8$ healthy and $200 \times 0.6554 = 131.1$ with the disease: about 483 flags. | correct | read against the option or slip value it answers; S |
| `items[3].parts[2].feedback.generic` | Not quite. Count the flags in each group: the healthy at rate $\alpha$, the others at rate $1 - \beta$. | correct | read against the option or slip value it answers; S |
| `items[3].parts[2].feedback.byKey.true-only` | That counts only the 131 flagged patients with the disease. Add the $9{,}800 \times 0.0359 \approx 352$ healt… | correct | read against the option or slip value it answers; S |
| `items[3].parts[2].feedback.byKey.false-only` | That counts only the healthy patients flagged. Add the $200 \times 0.6554 \approx 131$ with the disease who a… | correct | read against the option or slip value it answers; S |
| `items[3].parts[2].feedback.byKey.beta-not-power` | You multiplied the 200 by $\beta$. Patients with the disease are flagged with chance $1 - \beta = 0.6554$. | correct | read against the option or slip value it answers; S |
| `items[3].parts[2].explain.text` | Of 10,000 patients, 200 have the disease and 9,800 do not. Flags come from both groups: $351.8 + 131.1 \appro… | correct | S; figures recomputed (p2.*) |
| `items[3].parts[3].question` | Part 3 gave about 483 flags, of which 131.1 are patients with the disease. What share of flagged patients hav… | correct | S; figures recomputed (p2.*) |
| `items[3].parts[3].widget.answer` | key 0.27 tol {"abs": 0.005} | correct | recomputed from the item (p2.*); S |
| `items[3].parts[3].widget.wrong[0]` | slip flipped: {"value": 0.73, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[3].parts[3].widget.wrong[1]` | slip power: {"value": 0.66, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[3].parts[3].widget.wrong[2]` | slip carried: {"value": 0.16, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[3].parts[3].feedback.correct` | $\tfrac{131.1}{483} \approx 0.27$. | correct | read against the option or slip value it answers; S |
| `items[3].parts[3].feedback.generic` | Not quite. Divide the flags with the disease by all the flags. | correct | read against the option or slip value it answers; S |
| `items[3].parts[3].feedback.byKey.flipped` | That is the share of flags that are healthy. The question asks for those with the disease, $\tfrac{131.1}{483… | correct | read against the option or slip value it answers; S |
| `items[3].parts[3].feedback.byKey.power` | That is the power, the chance a patient with the disease is flagged. Here the flag is given and the disease i… | correct | read against the option or slip value it answers; S |
| `items[3].parts[3].feedback.byKey.carried` | You used 421 flags, from multiplying by $\beta$. With 483 flags and 131.1 true ones the share is 0.27. | correct | read against the option or slip value it answers; S |
| `items[3].parts[3].explain.text` | Healthy patients far outnumber the others, so even a 3.59% rate gives 352 false flags against 131 true ones. … | correct | S; figures recomputed (p2.*) |
| `items[3].parts[4].question` | A patient is flagged. Using the share 0.27 from part 4, which statement is right? | correct | S; figures recomputed (p2.*) |
| `items[3].parts[4].widget.options[0].text` | KEY About 27 in 100 flagged patients have the disease, so a flag calls for a second test | correct | recomputed from the item (p2.*); S |
| `items[3].parts[4].widget.options[1].text` | option The patient has the disease with chance 0.9641, since healthy markers pass 68 only 3.59% of the time | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[3].parts[4].widget.options[1].why` | 0.0359 is the chance of a flag given health, not of health given a flag. With 2% prevalence, most flags come … | correct | read against the option or slip value it answers; S |
| `items[3].parts[4].widget.options[2].text` | option The patient has the disease with chance 0.6554, the test's power | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[3].parts[4].widget.options[2].why` | Power is the chance of a flag given the disease. The flag is what is known here, so the base rate matters. | correct | read against the option or slip value it answers; S |
| `items[3].parts[4].widget.options[3].text` | option Raising the cut-off would catch more patients with the disease | correct | recomputed from the mistake its feedback line names (p2.*) |
| `items[3].parts[4].widget.options[3].why` | A higher cut-off flags fewer patients, so $\beta$ grows and more cases are missed. | correct | read against the option or slip value it answers; S |
| `items[3].parts[4].feedback.correct` | Of 483 flags, 131 have the disease: about 27%. A flag raises the chance from 2% to 27%, so it calls for a fol… | correct | read against the option or slip value it answers; S |
| `items[3].parts[4].feedback.generic` | Not quite. Use the share of flags that have the disease, which depends on how rare the disease is. | correct | read against the option or slip value it answers; S |
| `items[3].parts[4].feedback.byKey.one-minus-alpha` | 0.0359 is the chance of a flag given health, not of health given a flag. With 2% prevalence, most flags come … | correct | read against the option or slip value it answers; S |
| `items[3].parts[4].feedback.byKey.power` | Power is the chance of a flag given the disease. The flag is what is known here, so the base rate matters. | correct | read against the option or slip value it answers; S |
| `items[3].parts[4].feedback.byKey.raise` | A higher cut-off flags fewer patients, so $\beta$ grows and more cases are missed. | correct | read against the option or slip value it answers; S |
| `items[3].parts[4].explain.text` | $P(\text{disease} \mid \text{flag})$ turns the test's error rates round with the 2% base rate. It is neither … | correct | S; figures recomputed (p2.*) |

## l9-twenty-tests (258 rows)

S = Lehmann and Romano, Testing Statistical Hypotheses 9.1 (family-wise error rate); Gelman and Loken (2013), forking paths.

| JSON path | claim | verdict | basis |
|---|---|---|---|
| `objectives[0]` | See how running many tests produces false discoveries. | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[0].prose` | A colleague builds 20 trading signals from pure noise, on purpose. None can predict anything. She tests each … | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[0].canvas.params.exact` | exact values 1.96, 1.96, 1.96, 1.96, 1.96, 1.96, 1.96, 1.96, 1.96, 1.96, 1.96, 1.96, 1.96, 1.96, 1.96, 1.96, … | correct | figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16); labels read against the canvas state |
| `screens[0].canvas.state.values` | drawn values {"x1": 1.29, "x2": 1.45, "x3": 0.07, "x4": 0.76, "x5": 1.09, "x6": 0.03, "x7": 1.02, "x8": 1.44,… | correct | figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16); labels read against the canvas state |
| `screens[0].canvas.state.caption` | Dashed marks: the 5% cut-off, $\|z\| = 1.96$. Signal 18 has $\|z\| = 2.39$, so $p = 0.017$. | correct | figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16); labels read against the canvas state |
| `screens[0].question` | Signal 18 passed. What should you conclude? | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[0].widget.options[0].text` | option Signal 18 has a real edge, at 95% confidence | correct | recomputed from the mistake its feedback line names (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[0].widget.options[0].why` | You read one pass as a discovery. Every signal here is noise, and a 5% test passes noise one time in 20. | correct | read against the option or slip value it answers; S |
| `screens[0].widget.options[1].text` | KEY Nothing: one pass in 20 noise tests is the usual result | correct | recomputed from the item (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16); S |
| `screens[0].widget.options[2].text` | option The test is faulty, since noise should never pass | correct | recomputed from the mistake its feedback line names (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[0].widget.options[2].why` | A 5% test is built to pass noise 5% of the time. One pass in 20 is exactly that rate. | correct | read against the option or slip value it answers; S |
| `screens[0].widget.options[3].text` | option There is a 1.7% chance that signal 18 is noise | correct | recomputed from the mistake its feedback line names (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[0].widget.options[3].why` | You turned $p$ around. $p = 0.017$ is the chance noise gives a $\|z\|$ this big, not the chance the signal is… | correct | read against the option or slip value it answers; S |
| `screens[0].hints[0].text` | How often does a 5% test pass when there is nothing to find? | correct | method of the screen, consistent with its key; S |
| `screens[0].hints[1].text` | All 20 bars are noise. Only one crosses the cut-off. | correct | method of the screen, consistent with its key; S |
| `screens[0].hints[2].text` | Each noise test passes with chance 0.05, so 20 of them expect $20 \times 0.05 = 1$ pass. | correct | method of the screen, consistent with its key; S |
| `screens[0].feedback.correct` | One pass in 20 is what pure noise usually gives. | correct | read against the option or slip value it answers; S |
| `screens[0].feedback.generic` | Not quite right. Remember that all 20 signals are noise by construction. | correct | read against the option or slip value it answers; S |
| `screens[0].feedback.byKey.edge` | You read one pass as a discovery. Every signal here is noise, and a 5% test passes noise one time in 20. | correct | read against the option or slip value it answers; S |
| `screens[0].explain.text` | All 20 signals are noise, yet one crossed the line. A 5% test passes noise one time in 20, so 20 tests expect… | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[1].prose` | Each run builds a family of 20 noise tests and counts how many pass at 5%. The bars show the share of familie… | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[1].canvas.params.exact` | exact values 0.3585, 0.3774, 0.1887, 0.0596, 0.0159 | correct | figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16); labels read against the canvas state |
| `screens[1].canvas.params.sim` | simulation min(binomial(20, 0.05), 4) seed 9 | correct | figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16); labels read against the canvas state |
| `screens[1].canvas.derive.caption` | {{(ran).toLocaleString('en-GB')}} families. Share with at least one pass: {{fixed(total(['x1', 'x2', 'x3', 'x… | correct | figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16); labels read against the canvas state |
| `screens[1].question` | Run at least 1,000 families. What share had at least one false alarm? | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[1].widget.answer` | key 0.64 tol {"abs": 0.03} | correct | recomputed from the item (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16); S |
| `screens[1].widget.accept` | any value from 0.61 to 0.67. The exact share is $1 - 0.95^{20} = 0.6415$. | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[1].widget.wrong[0]` | slip one-bar: {"value": 0.3774, "tol": {"abs": 0.008}} | correct | recomputed from the mistake its feedback line names (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[1].widget.wrong[1]` | slip none: {"value": 0.3585, "tol": {"abs": 0.008}} | correct | recomputed from the mistake its feedback line names (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[1].widget.wrong[2]` | slip alpha: {"value": 0.05, "tol": {"abs": 0.01}} | correct | recomputed from the mistake its feedback line names (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[1].hints[0].text` | Press Run 1,000 and read the caption under the chart. | correct | method of the screen, consistent with its key; S |
| `screens[1].hints[1].text` | Every coloured bar counts: 1, 2, 3 and 4 or more passes. | correct | method of the screen, consistent with its key; S |
| `screens[1].hints[2].text` | The caption adds up the coloured bars for you. | correct | method of the screen, consistent with its key; S |
| `screens[1].feedback.correct` | Close to 0.64: most families of 20 noise tests raise a false alarm. | correct | read against the option or slip value it answers; S |
| `screens[1].feedback.generic` | Not quite right. Run 1,000 families and read the share in the caption. | correct | read against the option or slip value it answers; S |
| `screens[1].feedback.byKey.one-bar` | You read the 1 bar alone. Families with 2, 3 or more passes also had a false alarm. | correct | read against the option or slip value it answers; S |
| `screens[1].feedback.byKey.none` | That is the 0 bar, the families with no false alarm. You want the coloured bars. | correct | read against the option or slip value it answers; S |
| `screens[1].feedback.byKey.alpha` | That is one test's chance. A family has 20 chances to raise an alarm. | correct | read against the option or slip value it answers; S |
| `screens[1].explain.text` | Your 1,000 families gave about 64% with at least one pass. Only about 36% came through clean, the 0 bar. As r… | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[2].prose` | Now 100 tests, every one on pure noise. Each cell shows one test's $p$-value. A test passes when $p < 0.05$. … | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[2].canvas.params.cells` | grid cells [["0.54", "0.29", "0.03", "0.65", "0.21", "0.26", "0.40", "0.64", "0.99", "0.46"], ["0.99… | correct | figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16); labels read against the canvas state |
| `screens[2].canvas.state.caption` | 100 tests of true nulls (Python `random`, seed 30) | correct | figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16); labels read against the canvas state |
| `screens[2].question` | Tap every test that passes. | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[2].widget.answer` | key ["r1c3", "r3c3", "r9c7", "r10c3", "r10c5"] | correct | recomputed from the item (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16); S |
| `screens[2].hints[0].text` | Look for cells that read 0.00 to 0.04. | correct | method of the screen, consistent with its key; S |
| `screens[2].hints[1].text` | Two of the passes sit in the bottom row. | correct | method of the screen, consistent with its key; S |
| `screens[2].hints[2].text` | The passes are in rows 1, 3, 9 and 10: five cells in all. | correct | method of the screen, consistent with its key; S |
| `screens[2].feedback.correct` | Five of the 100 noise tests pass. All five are false discoveries. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.generic` | Not quite right. Tap only the cells below 0.05, and find all of them. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.byKey.r2c4` | That test has $p = 0.07$, which is not below 0.05. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.byKey.r3c2` | That test has $p = 0.07$, which is not below 0.05. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.byKey.r4c1` | That test has $p = 0.11$, which is not below 0.05. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.byKey.r4c7` | That test has $p = 0.08$, which is not below 0.05. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.byKey.r6c1` | That test has $p = 0.07$, which is not below 0.05. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.byKey.r9c5` | That test has $p = 0.12$, which is not below 0.05. | correct | read against the option or slip value it answers; S |
| `screens[2].explain.text` | You found 5 passes among 100 noise tests. Each passes noise with chance 0.05, so we expect $N\alpha = 100 \ti… | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[3].prose` | The chance of at least one false alarm across a family of tests is the **family-wise error rate**, FWER. Each… | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[3].canvas.params.functions` | curves 1 - 0.95^x | correct | figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16); labels read against the canvas state |
| `screens[3].question` | Compute the FWER for 20 independent tests at $\alpha = 0.05$. Give 4 decimal places. | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[3].widget.answer` | key 0.6415 tol {"abs": 0.0005} | correct | recomputed from the item (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16); S |
| `screens[3].widget.accept` | 0.6415, from $1 - 0.95^{20}$, give or take 0.0005. | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[3].widget.wrong[0]` | slip added: {"value": 1.0, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[3].widget.wrong[1]` | slip none: {"value": 0.3585, "tol": {"abs": 0.0005}} | correct | recomputed from the mistake its feedback line names (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[3].widget.wrong[2]` | slip alpha: {"value": 0.05, "tol": {"abs": 0.0005}} | correct | recomputed from the mistake its feedback line names (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[3].hints[0].text` | Find the chance that all 20 tests stay quiet first. | correct | method of the screen, consistent with its key; S |
| `screens[3].hints[1].text` | One noise test stays quiet with chance 0.95. | correct | method of the screen, consistent with its key; S |
| `screens[3].hints[2].text` | Independent tests multiply: $0.95^{20} = 0.3585$. The FWER is $1 - 0.3585$. | correct | method of the screen, consistent with its key; S |
| `screens[3].feedback.correct` | $1 - 0.95^{20} = 0.6415$. | correct | read against the option or slip value it answers; S |
| `screens[3].feedback.generic` | Not quite right. Find the chance that no test passes, then take the complement. | correct | read against the option or slip value it answers; S |
| `screens[3].feedback.byKey.added` | You added 20 chances of 0.05. Overlapping chances do not add: two tests can both pass. | correct | read against the option or slip value it answers; S |
| `screens[3].feedback.byKey.none` | That is the chance all 20 stay quiet. The FWER is the chance at least one does not. | correct | read against the option or slip value it answers; S |
| `screens[3].feedback.byKey.alpha` | That is one test's chance, not the family's. | correct | read against the option or slip value it answers; S |
| `screens[3].explain.text` | No false alarm needs all 20 tests quiet: $0.95^{20} = 0.3585$. The FWER is the complement, $1 - 0.3585 = 0.64… | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[3].explain.canvas.points` | labels N = 20: 0.64 | correct | figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16); labels read against the canvas state |
| `screens[4].prose` | Drag the point along the curve. The caption gives the FWER for that many tests. | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[4].canvas.params.functions` | curves 1 - 0.95^x | correct | figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16); labels read against the canvas state |
| `screens[4].canvas.state.hlines` | labels 0.5 | correct | figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16); labels read against the canvas state |
| `screens[4].canvas.derive.caption` | {{p1.x}} tests: FWER = {{fixed(1 - pow(0.95, p1.x), 3)}} | correct | figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16); labels read against the canvas state |
| `screens[4].question` | Drag the point to the smallest $N$ where a false alarm is more likely than not. | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[4].widget.answer` | key [{"id": "p1", "target": {"on": "f", "x": 14}, "tolX": 0.4}] | correct | recomputed from the item (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16); S |
| `screens[4].widget.wrong[0]` | slip thirteen: {"region": {"x": [12.6, 13.4], "y": [0, 1]}} | correct | recomputed from the mistake its feedback line names (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[4].widget.wrong[1]` | slip twenty: {"region": {"x": [19.6, 20.4], "y": [0, 1]}} | correct | recomputed from the mistake its feedback line names (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[4].widget.wrong[2]` | slip ten: {"region": {"x": [9.6, 10.4], "y": [0, 1]}} | correct | recomputed from the mistake its feedback line names (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[4].hints[0].text` | More likely than not means an FWER above 0.5. | correct | method of the screen, consistent with its key; S |
| `screens[4].hints[1].text` | The dashed line is 0.5. Find where the curve first rises above it. | correct | method of the screen, consistent with its key; S |
| `screens[4].hints[2].text` | $0.95^{13} = 0.513$ and $0.95^{14} = 0.488$. Which leaves the FWER above 0.5? | correct | method of the screen, consistent with its key; S |
| `screens[4].feedback.correct` | 14 tests: the FWER is 0.512. | correct | read against the option or slip value it answers; S |
| `screens[4].feedback.generic` | Not quite right. Move the point until the caption first shows a value above 0.5. | correct | read against the option or slip value it answers; S |
| `screens[4].feedback.byKey.thirteen` | At 13 tests the FWER is 0.487, just below a half. One more test tips it. | correct | read against the option or slip value it answers; S |
| `screens[4].feedback.byKey.twenty` | 20 tests is well past a half, at 0.64. A smaller family already gets there. | correct | read against the option or slip value it answers; S |
| `screens[4].feedback.byKey.ten` | At 10 tests the FWER is 0.401. Ten tests at 5% do not make a half. | correct | read against the option or slip value it answers; S |
| `screens[4].explain.text` | At 13 tests the FWER is 0.487; at 14 it is 0.512. Solving $0.95^N = 0.5$ gives $N = \ln 0.5 / \ln 0.95 = 13.5… | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[5].prose` | Edge case. A researcher fixes one test in advance and runs it once, at $\alpha = 0.05$. Her family has a sing… | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[5].canvas.params.functions` | curves 1 - 0.95^x | correct | figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16); labels read against the canvas state |
| `screens[5].canvas.state.points` | labels N = 1 | correct | figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16); labels read against the canvas state |
| `screens[5].question` | What is the FWER for $N = 1$? | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[5].widget.options[0].text` | option 0 | correct | recomputed from the mistake its feedback line names (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[5].widget.options[0].why` | You treated one test as safe. A single test still passes noise 5% of the time. | correct | read against the option or slip value it answers; S |
| `screens[5].widget.options[1].text` | KEY 0.05 | correct | recomputed from the item (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16); S |
| `screens[5].widget.options[2].text` | option 0.0975 | correct | recomputed from the mistake its feedback line names (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[5].widget.options[2].why` | That is the FWER for two tests, $1 - 0.95^2$. | correct | read against the option or slip value it answers; S |
| `screens[5].widget.options[3].text` | option 0.95 | correct | recomputed from the mistake its feedback line names (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[5].widget.options[3].why` | That is the chance the test stays quiet, not the chance it raises a false alarm. | correct | read against the option or slip value it answers; S |
| `screens[5].hints[0].text` | Put $N = 1$ into $1 - 0.95^N$. | correct | method of the screen, consistent with its key; S |
| `screens[5].hints[1].text` | The curve starts at $N = 1$. | correct | method of the screen, consistent with its key; S |
| `screens[5].hints[2].text` | $1 - 0.95^1 = 0.05$. | correct | method of the screen, consistent with its key; S |
| `screens[5].feedback.correct` | One test: the family's rate is the test's own 5%. | correct | read against the option or slip value it answers; S |
| `screens[5].feedback.generic` | Not quite right. Substitute $N = 1$ in $1 - 0.95^N$. | correct | read against the option or slip value it answers; S |
| `screens[5].feedback.byKey.zero` | You treated one test as safe. A single test still passes noise 5% of the time. | correct | read against the option or slip value it answers; S |
| `screens[5].explain.text` | With one test, $1 - 0.95^1 = 0.05$: the family's rate is the test's own rate. There is no multiplicity proble… | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[6].prose` | A researcher scans 20 indicators on data where none works. Indicator 7 has the smallest $p$-value, 0.02. Her … | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[6].canvas.params.functions` | curves 1 - 0.98^x | correct | figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16); labels read against the canvas state |
| `screens[6].canvas.state.points` | labels N = 20 | correct | figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16); labels read against the canvas state |
| `screens[6].question` | If all 20 indicators are noise, what is the chance the smallest $p$-value is 0.02 or less? Give 3 decimal pla… | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[6].widget.answer` | key 0.332 tol {"abs": 0.001} | correct | recomputed from the item (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16); S |
| `screens[6].widget.accept` | 0.332, from $1 - 0.98^{20}$, give or take 0.001. | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[6].widget.wrong[0]` | slip single: {"value": 0.02, "tol": {"abs": 0.0005}} | correct | recomputed from the mistake its feedback line names (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[6].widget.wrong[1]` | slip added: {"value": 0.4, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[6].widget.wrong[2]` | slip none: {"value": 0.668, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[6].hints[0].text` | The smallest of 20 $p$-values is at most 0.02 exactly when at least one of them is. | correct | method of the screen, consistent with its key; S |
| `screens[6].hints[1].text` | One noise $p$-value is above 0.02 with chance 0.98. | correct | method of the screen, consistent with its key; S |
| `screens[6].hints[2].text` | All 20 above 0.02: $0.98^{20} = 0.668$. Take the complement. | correct | method of the screen, consistent with its key; S |
| `screens[6].feedback.correct` | $1 - 0.98^{20} = 0.332$, about one scan in three. | correct | read against the option or slip value it answers; S |
| `screens[6].feedback.generic` | Not quite right. Find the chance that all 20 $p$-values are above 0.02, then take the complement. | correct | read against the option or slip value it answers; S |
| `screens[6].feedback.byKey.single` | You used one test's chance, as her note did. She looked at 20 and kept the smallest, so the family's chance i… | correct | read against the option or slip value it answers; S |
| `screens[6].feedback.byKey.added` | You added 20 chances of 0.02. Find the chance none is that small and subtract it from 1. | correct | read against the option or slip value it answers; S |
| `screens[6].feedback.byKey.none` | That is the chance no indicator gets down to 0.02. You want at least one. | correct | read against the option or slip value it answers; S |
| `screens[6].explain.text` | The smallest of 20 noise $p$-values is 0.02 or less with chance $1 - 0.98^{20} = 0.332$. That is one scan in … | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[7].prose` | Each time you did the same steps. For $N$ independent tests of true nulls, each at level $\alpha$: $$\text{FW… | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[7].question` | Put the lines of the derivation in order. | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[7].widget.answer` | key ["one", "all", "comp", "num"] | correct | recomputed from the item (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16); S |
| `screens[7].widget.lines[0].text` | One true null stays quiet with chance $1 - \alpha$, since it passes with chance $\alpha$ | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[7].widget.lines[1].text` | All $N$ stay quiet with chance $(1 - \alpha)^N$, since independent chances multiply | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[7].widget.lines[2].text` | $\text{FWER} = 1 - (1 - \alpha)^N$, the complement of all quiet | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[7].widget.lines[3].text` | For $N = 20$ and $\alpha = 0.05$: $1 - 0.95^{20} = 0.6415$ | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[7].hints[0].text` | Start with a single test. | correct | method of the screen, consistent with its key; S |
| `screens[7].hints[1].text` | Independence is what lets you multiply the quiet chances. | correct | method of the screen, consistent with its key; S |
| `screens[7].feedback.correct` | One quiet test, all quiet, the complement, then the numbers. | correct | read against the option or slip value it answers; S |
| `screens[7].feedback.generic` | Not quite right. Build from one test up to the family, then substitute. | correct | read against the option or slip value it answers; S |
| `screens[7].feedback.byKey.comp` | The complement needs the chance that all are quiet first. | correct | read against the option or slip value it answers; S |
| `screens[7].feedback.byKey.all` | Multiplying needs one test's quiet chance first. | correct | read against the option or slip value it answers; S |
| `screens[7].explain.text` | You built the FWER from one quiet test, then all $N$ quiet, then the complement. The expected count needs no … | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[8].prose` | Now build the experiment. Noise returns have sd 1, so a two-sided $z$-test of mean 0 uses $z = \bar x \sqrt n… | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[8].canvas.params.lines` | $ python3 main.py / 1 | correct | figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16); labels read against the canvas state |
| `screens[8].canvas.state.caption` | Seed 15: one of the 20 noise tests has $p < 0.05$ (it is 0.011). The next smallest is 0.076. | correct | figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16); labels read against the canvas state |
| `screens[8].question` | Complete `p_value` and `count_significant`. With seed 15 the script prints 1. | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[8].widget.solution` | model solution: count_significant(samples, alpha=0.05): | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.starter` | starter leaves the body open and fails the tests | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.tests[0]` | round(p_value([0.5, 0.5, 0.5, 0.5]), 6) -> 0.317311 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.tests[1]` | round(p_value([0.98, 0.98, 0.98, 0.98]), 6) -> 0.049996 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.tests[2]` | round(p_value([-1.0] * 9), 6) -> 0.0027 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.tests[3]` | round(p_value([0.3, -0.1, 0.4, 0.2]), 6) -> 0.689157 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.tests[4]` | count_significant(_noise(15)) -> 1 (equal) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.tests[5]` | count_significant(_noise(4)) -> 3 (equal) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.tests[6]` | count_significant(_noise(5)) -> 0 (equal) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.tests[7]` | count_significant(_noise(15), alpha=0.1) -> 2 (equal) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.tests[8]` | count_significant([[3.0] * 4, [0.1] * 4]) -> 1 (equal) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.examples[0]` | round(p_value([0.5, 0.5, 0.5, 0.5]), 6) -> 0.317311 (isclose) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[8].widget.how` | Check runs 9 hidden tests: four $p$-values rounded to 6 decimal places, then counts on seeded noise families.… | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[8].hints[0].text` | $\bar x$ is `sum(xs) / n`. | correct | method of the screen, consistent with its key; S |
| `screens[8].hints[1].text` | `math.erf(abs(z) / math.sqrt(2))` is the chance of landing within $\|z\|$ of 0. The seed-15 run should print … | correct | method of the screen, consistent with its key; S |
| `screens[8].hints[2].text` | `return sum(1 for xs in samples if p_value(xs) < alpha)` counts the passes. | correct | method of the screen, consistent with its key; S |
| `screens[8].feedback.correct` | Seed 15 gives one false alarm in 20 noise tests, the most common count. | correct | read against the option or slip value it answers; S |
| `screens[8].feedback.generic` | Not quite right. Check the $p$-value against the examples first, then the count. | correct | read against the option or slip value it answers; S |
| `screens[8].explain.text` | `p_value` turns the mean into $z$ and the two tails into $p$. Seed 15 gives one pass, seed 4 gives three and … | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[9].prose` | No formal family is needed. A researcher makes four yes-or-no choices after looking at the data. She picks da… | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[9].canvas.params.cells` | grid cells [["2010 raw", "2010 log", "2015 raw", "2015 log"], ["2010 raw", "2010 log", "2015 raw", "… | correct | figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16); labels read against the canvas state |
| `screens[9].canvas.state.caption` | Each cell is one analysis she could have run. | correct | figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16); labels read against the canvas state |
| `screens[9].question` | How many different analyses could she have reported? | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[9].widget.answer` | key 16 tol {"abs": 0} | correct | recomputed from the item (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16); S |
| `screens[9].widget.accept` | 16 exactly: four two-way choices give $2^4 = 16$ paths. | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[9].widget.wrong[0]` | slip choices: {"value": 4, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[9].widget.wrong[1]` | slip eight: {"value": 8, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[9].hints[0].text` | Each choice splits every path into two. | correct | method of the screen, consistent with its key; S |
| `screens[9].hints[1].text` | The grid has one cell per path. The first row alone holds four. | correct | method of the screen, consistent with its key; S |
| `screens[9].hints[2].text` | $2 \times 2 \times 2 \times 2$. | correct | method of the screen, consistent with its key; S |
| `screens[9].feedback.correct` | $2^4 = 16$ paths, and she reported one. | correct | read against the option or slip value it answers; S |
| `screens[9].feedback.generic` | Not quite right. Each two-way choice doubles the number of paths. | correct | read against the option or slip value it answers; S |
| `screens[9].feedback.byKey.choices` | You counted the choices, not the paths. Each choice doubles the paths. | correct | read against the option or slip value it answers; S |
| `screens[9].feedback.byKey.eight` | You doubled three times. There are four two-way choices, so double four times. | correct | read against the option or slip value it answers; S |
| `screens[9].explain.text` | Four two-way choices give $2^4 = 16$ analyses, one per cell. Picking the one that works is like running 16 te… | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[10].prose` | A signal vendor backtests 50 random signals, none with any edge. Each backtest is a test at 5%. The brochure … | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[10].canvas.params.functions` | curves 1 - 0.95^x | correct | figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16); labels read against the canvas state |
| `screens[10].canvas.state.vlines` | labels 50 backtests | correct | figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16); labels read against the canvas state |
| `screens[10].question` | What is the chance that at least one of the 50 noise backtests passes at 5%? Give 3 decimal places. | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[10].widget.answer` | key 0.923 tol {"abs": 0.001} | correct | recomputed from the item (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16); S |
| `screens[10].widget.accept` | 0.923, from $1 - 0.95^{50}$, give or take 0.001. | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[10].widget.wrong[0]` | slip single: {"value": 0.05, "tol": {"abs": 0.0005}} | correct | recomputed from the mistake its feedback line names (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[10].widget.wrong[1]` | slip count: {"value": 2.5, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[10].widget.wrong[2]` | slip none: {"value": 0.077, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[10].widget.wrong[3]` | slip brochure: {"value": 0.03, "tol": {"abs": 0.0005}} | correct | recomputed from the mistake its feedback line names (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[10].hints[0].text` | This is the FWER with $N = 50$. | correct | method of the screen, consistent with its key; S |
| `screens[10].hints[1].text` | The vertical line marks 50 backtests on the curve. | correct | method of the screen, consistent with its key; S |
| `screens[10].hints[2].text` | $1 - 0.95^{50}$. | correct | method of the screen, consistent with its key; S |
| `screens[10].feedback.correct` | $1 - 0.95^{50} = 0.923$. | correct | read against the option or slip value it answers; S |
| `screens[10].feedback.generic` | Not quite right. Use $1 - 0.95^N$ with $N = 50$. | correct | read against the option or slip value it answers; S |
| `screens[10].feedback.byKey.single` | That is one backtest's chance. The vendor had 50 tries. | correct | read against the option or slip value it answers; S |
| `screens[10].feedback.byKey.count` | That is the expected number of passes, $50 \times 0.05$. The question asks for a chance. | correct | read against the option or slip value it answers; S |
| `screens[10].feedback.byKey.none` | That is the chance that no backtest passes. | correct | read against the option or slip value it answers; S |
| `screens[10].feedback.byKey.brochure` | That is the brochure's $p$-value for the one it kept, not the chance of finding one. | correct | read against the option or slip value it answers; S |
| `screens[10].explain.text` | The vendor finds a pass in 92% of such searches, and expects $50 \times 0.05 = 2.5$ of them. So a brochure sh… | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `screens[10].explain.canvas.points` | labels 0.923 | correct | figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16); labels read against the canvas state |
| `summary.ideas[0]` | Each test of a true null passes with chance $\alpha$. Run $N$ and expect $N\alpha$ false discoveries. | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `summary.ideas[1]` | The chance of at least one, the family-wise error rate, is $1 - (1 - \alpha)^N$: 0.64 for 20 tests at 5%. | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `summary.ideas[2]` | Choices made after seeing the data are hidden tests. One test fixed in advance has no multiplicity problem. | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `summary.formula.name` | Family-wise error rate | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `summary.formula.tex` | \text{FWER} = 1 - (1 - \alpha)^N | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `summary.formula.note` | For $N$ independent tests of true nulls, each at level $\alpha$. | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `summary.trap` | One pass among many tests is not a discovery. Each test's 5% is not the family's: 20 tests give 64%. | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `quiz[0].prose` | A researcher tries 100 factor definitions on data where none has any effect. Each is tested at 5%. | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `quiz[0].question` | How many factors does she expect to pass? | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `quiz[0].widget.answer` | key 5 tol {"abs": 0.0001} | correct | recomputed from the item (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16); S |
| `quiz[0].widget.accept` | 5, from $N\alpha = 100 \times 0.05$. | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `quiz[0].widget.wrong[0]` | slip one: {"value": 1, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `quiz[0].widget.wrong[1]` | slip fwer: {"value": 0.994, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `quiz[0].feedback.correct` | $100 \times 0.05 = 5$ false discoveries. | correct | read against the option or slip value it answers; S |
| `quiz[0].feedback.generic` | Not quite right. Each test adds $\alpha$ to the expected count. | correct | read against the option or slip value it answers; S |
| `quiz[0].feedback.byKey.one` | You expected a single false pass. Each of the 100 tests contributes 0.05. | correct | read against the option or slip value it answers; S |
| `quiz[0].feedback.byKey.fwer` | That is the chance of at least one pass, $1 - 0.95^{100}$. The question asks for the expected count. | correct | read against the option or slip value it answers; S |
| `quiz[0].explain.text` | Each noise test passes with chance 0.05, and expectations add. So 100 tests expect $100 \times 0.05 = 5$ pass… | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `quiz[1].prose` | A desk scans 10 technical indicators on noise, each at $\alpha = 0.05$, independently. | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `quiz[1].question` | What is the chance at least one looks significant? Give 3 decimal places. | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `quiz[1].widget.answer` | key 0.401 tol {"abs": 0.001} | correct | recomputed from the item (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16); S |
| `quiz[1].widget.accept` | 0.401, from $1 - 0.95^{10}$, give or take 0.001. | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `quiz[1].widget.wrong[0]` | slip added: {"value": 0.5, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `quiz[1].widget.wrong[1]` | slip none: {"value": 0.599, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `quiz[1].widget.wrong[2]` | slip alpha: {"value": 0.05, "tol": {"abs": 0.0005}} | correct | recomputed from the mistake its feedback line names (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `quiz[1].feedback.correct` | $1 - 0.95^{10} = 0.401$. | correct | read against the option or slip value it answers; S |
| `quiz[1].feedback.generic` | Not quite right. Take 1 minus the chance that all 10 stay quiet. | correct | read against the option or slip value it answers; S |
| `quiz[1].feedback.byKey.added` | You added ten chances of 0.05. Overlapping chances do not add. | correct | read against the option or slip value it answers; S |
| `quiz[1].feedback.byKey.none` | That is the chance all 10 stay quiet. | correct | read against the option or slip value it answers; S |
| `quiz[1].feedback.byKey.alpha` | That is one indicator's chance, not the scan's. | correct | read against the option or slip value it answers; S |
| `quiz[1].explain.text` | All 10 quiet has chance $0.95^{10} = 0.599$. So at least one false alarm has chance $1 - 0.599 = 0.401$. Four… | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `quiz[2].prose` | Four researchers each report one significant result at 5%. | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `quiz[2].question` | Whose result has no multiplicity problem? | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `quiz[2].widget.options[0].text` | KEY One rule, written down before the data, tested once | correct | recomputed from the item (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16); S |
| `quiz[2].widget.options[1].text` | option The best of 20 lookbacks on one price series | correct | recomputed from the mistake its feedback line names (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `quiz[2].widget.options[1].why` | Picking the best of 20 is 20 tests. Its 5% is not the family's. | correct | read against the option or slip value it answers; S |
| `quiz[2].widget.options[2].text` | option One test, run after trying several data cleanings | correct | recomputed from the mistake its feedback line names (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `quiz[2].widget.options[2].why` | The cleanings were hidden tests. Choosing among them after looking is the garden of forking paths. | correct | read against the option or slip value it answers; S |
| `quiz[2].widget.options[3].text` | option One test from a batch of 30, the only one shown | correct | recomputed from the mistake its feedback line names (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `quiz[2].widget.options[3].why` | Showing one of 30 hides the other 29 tests. The family had 30 members. | correct | read against the option or slip value it answers; S |
| `quiz[2].feedback.correct` | A single test fixed in advance is a family of one. | correct | read against the option or slip value it answers; S |
| `quiz[2].feedback.generic` | Not quite right. Count how many tests each person really ran. | correct | read against the option or slip value it answers; S |
| `quiz[2].explain.text` | Only the first researcher ran one test, fixed before seeing the data, so the FWER is the plain 5%. The others… | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `quiz[3].prose` | A team tests 20 noise signals at the stricter level $\alpha = 0.01$, independently. | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `quiz[3].question` | What is the chance at least one passes? Give 3 decimal places. | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `quiz[3].widget.answer` | key 0.182 tol {"abs": 0.001} | correct | recomputed from the item (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16); S |
| `quiz[3].widget.accept` | 0.182, from $1 - 0.99^{20}$, give or take 0.001. | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `quiz[3].widget.wrong[0]` | slip added: {"value": 0.2, "tol": {"abs": 0.0005}} | correct | recomputed from the mistake its feedback line names (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `quiz[3].widget.wrong[1]` | slip alpha: {"value": 0.01, "tol": {"abs": 0.0005}} | correct | recomputed from the mistake its feedback line names (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `quiz[3].widget.wrong[2]` | slip five: {"value": 0.642, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |
| `quiz[3].feedback.correct` | $1 - 0.99^{20} = 0.182$. | correct | read against the option or slip value it answers; S |
| `quiz[3].feedback.generic` | Not quite right. Use $1 - (1 - \alpha)^N$ with $\alpha = 0.01$. | correct | read against the option or slip value it answers; S |
| `quiz[3].feedback.byKey.added` | You added 20 chances of 0.01. That overstates it a little, because two tests can both pass. | correct | read against the option or slip value it answers; S |
| `quiz[3].feedback.byKey.alpha` | That is one test's chance. | correct | read against the option or slip value it answers; S |
| `quiz[3].feedback.byKey.five` | That is the rate at $\alpha = 0.05$. Here each test uses 0.01. | correct | read against the option or slip value it answers; S |
| `quiz[3].explain.text` | $0.99^{20} = 0.818$, so the FWER is $1 - 0.818 = 0.182$. A stricter level per test shrinks the family's rate,… | correct | S; figures recomputed (l9.*, mc.fwer*, mc.count20, mc.min02, mc.forks16) |

## l10-correcting (249 rows)

S = Lehmann and Romano 9.1 (Bonferroni, Sidak); Benjamini and Hochberg (1995).

| JSON path | claim | verdict | basis |
|---|---|---|---|
| `objectives[0]` | Apply the Bonferroni correction and control the false discovery rate. | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[0].prose` | You will run 20 tests on signals that may all be noise. You want at most a 5% chance of any false alarm in th… | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[0].canvas.params.functions` | curves 1 - (1 - x)^20 | correct | figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); labels read against the canvas state |
| `screens[0].canvas.state.hlines` | labels 0.05 | correct | figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); labels read against the canvas state |
| `screens[0].canvas.derive.caption` | Each test at {{fixed(t, 4)}}: P(any false alarm) = {{fixed(1 - pow(1 - t, 20), 3)}} | correct | figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); labels read against the canvas state |
| `screens[0].question` | Slide to the largest per-test threshold that keeps the family's chance at or below 0.05. | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[0].widget.answer` | key 0.0025 tol 0.0001 | correct | recomputed from the item (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); S |
| `screens[0].widget.wrong[0]` | slip uncorrected: {"from": 0.04, "to": 0.05} | correct | recomputed from the mistake its feedback line names (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[0].widget.wrong[1]` | slip over: {"from": 0.003, "to": 0.0395} | correct | recomputed from the mistake its feedback line names (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[0].widget.wrong[2]` | slip strict: {"from": 0, "to": 0.002} | correct | recomputed from the mistake its feedback line names (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[0].hints[0].text` | Start at 0.05 and slide left. Watch the caption. | correct | method of the screen, consistent with its key; S |
| `screens[0].hints[1].text` | The dashed line is 0.05. The point must sit on or below it. | correct | method of the screen, consistent with its key; S |
| `screens[0].hints[2].text` | Try the 5% split evenly over 20 tests: $0.05 / 20$. | correct | method of the screen, consistent with its key; S |
| `screens[0].feedback.correct` | 0.0025 per test keeps the family at 0.049. | correct | read against the option or slip value it answers; S |
| `screens[0].feedback.generic` | Not quite right. Find the last step before the caption goes above 0.05. | correct | read against the option or slip value it answers; S |
| `screens[0].feedback.byKey.uncorrected` | You left the threshold near 0.05. With 20 tests that gives the family about 64%. | correct | read against the option or slip value it answers; S |
| `screens[0].feedback.byKey.over` | The family's chance is still above 0.05 there. Slide further left. | correct | read against the option or slip value it answers; S |
| `screens[0].feedback.byKey.strict` | That keeps the family safe, but it is stricter than needed. Slide right until the next step would cross 0.05. | correct | read against the option or slip value it answers; S |
| `screens[0].explain.text` | At 0.0025 each, the family's chance is $1 - 0.9975^{20} = 0.049$. The next step, 0.003, gives 0.058. You spli… | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[1].prose` | You divided $\alpha$ by the number of tests. That is the **Bonferroni correction**: test each of $N$ at $\alp… | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[1].canvas.params.functions` | curves 1 - (1 - x)^50 | correct | figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); labels read against the canvas state |
| `screens[1].canvas.state.hlines` | labels 0.05 | correct | figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); labels read against the canvas state |
| `screens[1].question` | A screen runs 50 tests with a family-wise target of 0.05. What Bonferroni threshold does each test use? | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[1].widget.answer` | key 0.001 tol {"abs": 1e-06} | correct | recomputed from the item (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); S |
| `screens[1].widget.accept` | 0.001 exactly: $0.05 / 50$. | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[1].widget.wrong[0]` | slip none: {"value": 0.05, "tol": {"abs": 1e-06}} | correct | recomputed from the mistake its feedback line names (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[1].widget.wrong[1]` | slip times: {"value": 2.5, "tol": {"abs": 1e-06}} | correct | recomputed from the mistake its feedback line names (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[1].widget.wrong[2]` | slip twenty: {"value": 0.0025, "tol": {"abs": 1e-06}} | correct | recomputed from the mistake its feedback line names (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[1].hints[0].text` | Divide the family's budget by the number of tests. | correct | method of the screen, consistent with its key; S |
| `screens[1].hints[1].text` | The family has 50 members and a budget of 0.05. | correct | method of the screen, consistent with its key; S |
| `screens[1].hints[2].text` | $0.05 / 50$. | correct | method of the screen, consistent with its key; S |
| `screens[1].feedback.correct` | $0.05 / 50 = 0.001$ per test. | correct | read against the option or slip value it answers; S |
| `screens[1].feedback.generic` | Not quite right. Bonferroni uses $\alpha / N$. | correct | read against the option or slip value it answers; S |
| `screens[1].feedback.byKey.none` | That leaves every test at 0.05, with no correction at all. | correct | read against the option or slip value it answers; S |
| `screens[1].feedback.byKey.times` | You multiplied by 50. The threshold must shrink as tests are added. | correct | read against the option or slip value it answers; S |
| `screens[1].feedback.byKey.twenty` | That is the threshold for 20 tests. This screen has 50. | correct | read against the option or slip value it answers; S |
| `screens[1].explain.text` | $0.05 / 50 = 0.001$ per test, and the family's chance is then $1 - 0.999^{50} = 0.0488$. Šidák would allow 0.… | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[1].explain.canvas.points` | labels 0.001 | correct | figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); labels read against the canvas state |
| `screens[2].prose` | A researcher tests 8 signals and sorts their $p$-values from smallest to largest. With $\alpha = 0.05$ and $N… | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[2].canvas.params.rows[0]` | 1 / Earnings drift / 0.004 | correct | figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); labels read against the canvas state |
| `screens[2].canvas.params.rows[1]` | 2 / Short interest / 0.012 | correct | figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); labels read against the canvas state |
| `screens[2].canvas.params.rows[2]` | 3 / Carry / 0.016 | correct | figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); labels read against the canvas state |
| `screens[2].canvas.params.rows[3]` | 4 / Momentum / 0.041 | correct | figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); labels read against the canvas state |
| `screens[2].canvas.params.rows[4]` | 5 / Value / 0.10 | correct | figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); labels read against the canvas state |
| `screens[2].canvas.params.rows[5]` | 6 / Low volatility / 0.22 | correct | figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); labels read against the canvas state |
| `screens[2].canvas.params.rows[6]` | 7 / Size / 0.48 | correct | figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); labels read against the canvas state |
| `screens[2].canvas.params.rows[7]` | 8 / Seasonality / 0.73 | correct | figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); labels read against the canvas state |
| `screens[2].canvas.state.caption` | Sorted $p$-values: $p_{(1)}$ is the smallest | correct | figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); labels read against the canvas state |
| `screens[2].question` | Tap every signal that Bonferroni rejects. | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[2].widget.answer` | key ["r0"] | correct | recomputed from the item (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); S |
| `screens[2].hints[0].text` | Compare each $p$-value with 0.00625. | correct | method of the screen, consistent with its key; S |
| `screens[2].hints[1].text` | Only the top of the table can be that small. | correct | method of the screen, consistent with its key; S |
| `screens[2].hints[2].text` | 0.004 is below 0.00625. The next, 0.012, is not. | correct | method of the screen, consistent with its key; S |
| `screens[2].feedback.correct` | Only earnings drift, $p = 0.004$, clears 0.00625. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.generic` | Not quite right. Keep only the rows with $p \le 0.00625$. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.byKey.r1` | Short interest has $p = 0.012$, above 0.00625. It passes 0.05 alone, but not Bonferroni. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.byKey.r2` | Carry has $p = 0.016$, above 0.00625. It would pass a lone test, not the corrected one. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.byKey.r3` | Momentum has $p = 0.041$, far above 0.00625. | correct | read against the option or slip value it answers; S |
| `screens[2].explain.text` | Only earnings drift, $p = 0.004$, sits below 0.00625. Short interest (0.012) and carry (0.016) would pass at … | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[3].prose` | **Benjamini-Hochberg** (BH) gives each rank its own bar. Rank $k$ is compared with $k\alpha / N$: the sloped … | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[3].canvas.params.functions` | curves 0.05 * x / 8 | correct | figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); labels read against the canvas state |
| `screens[3].canvas.state.points` | labels 1; 2; 3; 4; 5; 6; 7; 8 | correct | figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); labels read against the canvas state |
| `screens[3].canvas.state.hlines` | labels Bonferroni 0.00625 | correct | figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); labels read against the canvas state |
| `screens[3].question` | Fill in the bar $k\alpha/N$ for each rank, with $\alpha = 0.05$ and $N = 8$. | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[3].widget.rows[0]` | 1 / 0.004 / [key 0.00625 tol {"abs": 1e-05}] | correct | recomputed from the item (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); S |
| `screens[3].widget.rows[1]` | 2 / 0.012 / [key 0.0125 tol {"abs": 1e-05}] | correct | recomputed from the item (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); S |
| `screens[3].widget.rows[2]` | 3 / 0.016 / [key 0.01875 tol {"abs": 1e-05}] | correct | recomputed from the item (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); S |
| `screens[3].widget.rows[3]` | 4 / 0.041 / [key 0.025 tol {"abs": 1e-05}] | correct | recomputed from the item (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); S |
| `screens[3].widget.rows[4]` | 5 / 0.10 / [key 0.03125 tol {"abs": 1e-05}] | correct | recomputed from the item (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); S |
| `screens[3].widget.rows[5]` | 6 / 0.22 / [key 0.0375 tol {"abs": 1e-05}] | correct | recomputed from the item (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); S |
| `screens[3].widget.rows[6]` | 7 / 0.48 / [key 0.04375 tol {"abs": 1e-05}] | correct | recomputed from the item (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); S |
| `screens[3].widget.rows[7]` | 8 / 0.73 / [key 0.05 tol {"abs": 1e-05}] | correct | recomputed from the item (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); S |
| `screens[3].hints[0].text` | Rank 1's bar is the Bonferroni bar, $0.05 / 8$. | correct | method of the screen, consistent with its key; S |
| `screens[3].hints[1].text` | Each rank adds another 0.00625. | correct | method of the screen, consistent with its key; S |
| `screens[3].hints[2].text` | The bars run 0.00625, 0.0125, 0.01875, and so on up to 0.05. | correct | method of the screen, consistent with its key; S |
| `screens[3].feedback.correct` | The bars climb from 0.00625 to 0.05 in equal steps. | correct | read against the option or slip value it answers; S |
| `screens[3].feedback.generic` | Not quite right. Multiply the rank $k$ by $0.05 / 8 = 0.00625$. | correct | read against the option or slip value it answers; S |
| `screens[3].feedback.byKey.r0c2` | Rank 1's bar is $1 \times 0.05 / 8 = 0.00625$, the Bonferroni bar. | correct | read against the option or slip value it answers; S |
| `screens[3].feedback.byKey.r7c2` | The last rank's bar is $8 \times 0.05 / 8 = 0.05$: plain $\alpha$. | correct | read against the option or slip value it answers; S |
| `screens[3].explain.text` | The bars climb in steps of $0.05/8 = 0.00625$, from 0.00625 at rank 1 to 0.05 at rank 8. Rank 1 faces the Bon… | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[4].prose` | BH finds the **largest** rank $k$ with $p_{(k)} \le k\alpha / N$, then rejects ranks 1 to $k$. The dots are t… | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[4].canvas.params.functions` | curves 0.05 * x / 8 | correct | figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); labels read against the canvas state |
| `screens[4].canvas.state.points` | labels 1; 2; 3; 4; 5; 6; 7; 8 | correct | figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); labels read against the canvas state |
| `screens[4].canvas.state.hlines` | labels Bonferroni 0.00625 | correct | figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); labels read against the canvas state |
| `screens[4].question` | Tap the signals that BH rejects. | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[4].widget.answer` | key ["p1", "p2", "p3"] | correct | recomputed from the item (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); S |
| `screens[4].hints[0].text` | Which dots sit on or under the sloped line? | correct | method of the screen, consistent with its key; S |
| `screens[4].hints[1].text` | Rank 4 is the first dot clearly above the line. Check the dots before it. | correct | method of the screen, consistent with its key; S |
| `screens[4].hints[2].text` | 0.004, 0.012 and 0.016 are under 0.00625, 0.0125 and 0.01875. Rank 4, at 0.041, is above 0.025. | correct | method of the screen, consistent with its key; S |
| `screens[4].feedback.correct` | BH rejects ranks 1, 2 and 3: three signals. | correct | read against the option or slip value it answers; S |
| `screens[4].feedback.generic` | Not quite right. Find the last dot under the line, and reject it and every dot before it. | correct | read against the option or slip value it answers; S |
| `screens[4].feedback.byKey.p4` | Rank 4 has $p = 0.041$, above its bar of 0.025. So do all later ranks. | correct | read against the option or slip value it answers; S |
| `screens[4].feedback.byKey.p1` | Earnings drift is rejected, but so are ranks 2 and 3, which sit under their bars too. | correct | read against the option or slip value it answers; S |
| `screens[4].explain.text` | Ranks 1, 2 and 3 sit under the line: 0.004, 0.012 and 0.016 against 0.00625, 0.0125 and 0.01875. Rank 4 is ab… | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[5].prose` | BH controls the **false discovery rate** (FDR): the share of rejections that are false, on average. Bonferron… | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[5].canvas.params.functions` | curves 0.05 * x / 8 | correct | figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); labels read against the canvas state |
| `screens[5].canvas.state.points` | labels 1; 2; 3; 4; 5; 6; 7; 8 | correct | figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); labels read against the canvas state |
| `screens[5].canvas.state.hlines` | labels Bonferroni 0.00625 | correct | figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); labels read against the canvas state |
| `screens[5].question` | Which statement about the 3 rejected signals is right? | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[5].widget.options[0].text` | option There is at most a 5% chance that any of the 3 is false | correct | recomputed from the mistake its feedback line names (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[5].widget.options[0].why` | You read BH's 5% as a family-wise rate. That is Bonferroni's promise. BH bounds the average share of false re… | correct | read against the option or slip value it answers; S |
| `screens[5].widget.options[1].text` | KEY On average, at most 5% of BH's rejections are false | correct | recomputed from the item (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); S |
| `screens[5].widget.options[2].text` | option Each of the 3 has a 95% chance of being real | correct | recomputed from the mistake its feedback line names (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[5].widget.options[2].why` | You turned 5% into a chance for each signal. BH bounds an average share over many studies, not any one signal. | correct | read against the option or slip value it answers; S |
| `screens[5].widget.options[3].text` | option Exactly 0.15 of the 3 signals are false | correct | recomputed from the mistake its feedback line names (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[5].widget.options[3].why` | You took 5% of 3 as an exact count. The 5% is a bound on an average, not a count for this study. | correct | read against the option or slip value it answers; S |
| `screens[5].hints[0].text` | FWER is about the chance of even one false rejection. FDR is about a share. | correct | method of the screen, consistent with its key; S |
| `screens[5].hints[1].text` | Read the definition at the top: a share, on average. These are the 3 rejections it is a share of. | correct | method of the screen, consistent with its key; S |
| `screens[5].hints[2].text` | BH's 5% bounds the expected share of rejections that are false. | correct | method of the screen, consistent with its key; S |
| `screens[5].feedback.correct` | FDR is an average share of false rejections, not the chance of any. | correct | read against the option or slip value it answers; S |
| `screens[5].feedback.generic` | Not quite right. Ask whether 5% is a chance of any error or an average share. | correct | read against the option or slip value it answers; S |
| `screens[5].feedback.byKey.fwer` | You read BH's 5% as a family-wise rate. That is Bonferroni's promise, and it bought only 1 rejection here. | correct | read against the option or slip value it answers; S |
| `screens[5].explain.text` | BH promises that false rejections make up at most 5% of its rejections, on average over studies (for independ… | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[6].prose` | Edge case. A researcher runs a single test, fixed in advance, at $\alpha = 0.05$. So $N = 1$. | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[6].canvas.params.rows[0]` | Bonferroni / $\alpha / N$ / FWER | correct | figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); labels read against the canvas state |
| `screens[6].canvas.params.rows[1]` | Šidák / $1 - (1 - \alpha)^{1/N}$ / FWER, independent tests | correct | figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); labels read against the canvas state |
| `screens[6].canvas.params.rows[2]` | BH / rank $k$: $k\alpha / N$ / FDR | correct | figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); labels read against the canvas state |
| `screens[6].canvas.state.caption` | The three rules, for $N$ tests | correct | figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); labels read against the canvas state |
| `screens[6].question` | Which method changes the threshold for a single test? | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[6].widget.options[0].text` | option Bonferroni | correct | recomputed from the mistake its feedback line names (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[6].widget.options[0].why` | $\alpha / N$ with $N = 1$ is $\alpha$ itself. Nothing changes. | correct | read against the option or slip value it answers; S |
| `screens[6].widget.options[1].text` | option Šidák | correct | recomputed from the mistake its feedback line names (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[6].widget.options[1].why` | $1 - (1 - \alpha)^{1/1} = \alpha$. Nothing changes. | correct | read against the option or slip value it answers; S |
| `screens[6].widget.options[2].text` | option BH | correct | recomputed from the mistake its feedback line names (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[6].widget.options[2].why` | Rank 1 of 1 has bar $1 \times \alpha / 1 = \alpha$. Nothing changes. | correct | read against the option or slip value it answers; S |
| `screens[6].widget.options[3].text` | KEY None of them | correct | recomputed from the item (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); S |
| `screens[6].hints[0].text` | Put $N = 1$ into each rule. | correct | method of the screen, consistent with its key; S |
| `screens[6].hints[1].text` | With one test the only rank is $k = 1$. | correct | method of the screen, consistent with its key; S |
| `screens[6].hints[2].text` | $\alpha/1$, $1 - (1-\alpha)^1$ and $1 \cdot \alpha/1$ are all $\alpha$. | correct | method of the screen, consistent with its key; S |
| `screens[6].feedback.correct` | With $N = 1$ every rule gives plain $\alpha$. | correct | read against the option or slip value it answers; S |
| `screens[6].feedback.generic` | Not quite right. Substitute $N = 1$ into each rule in the table. | correct | read against the option or slip value it answers; S |
| `screens[6].explain.text` | Put $N = 1$ into each rule: $\alpha/1$, $1 - (1-\alpha)^1$ and $1 \cdot \alpha / 1$ all equal $\alpha$. The c… | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[7].prose` | Why does $\alpha/N$ hold the FWER at $\alpha$, even when tests are dependent? Let $A_i$ be the event that tru… | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[7].question` | Put the lines of the proof in order. | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[7].widget.answer` | key ["def", "union", "each", "cancel"] | correct | recomputed from the item (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); S |
| `screens[7].widget.lines[0].text` | $\text{FWER} = P(A_1 \cup A_2 \cup \dots \cup A_N)$, at least one false rejection | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[7].widget.lines[1].text` | $\le P(A_1) + P(A_2) + \dots + P(A_N)$, by the union bound | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[7].widget.lines[2].text` | $= N \cdot \dfrac{\alpha}{N}$, since each true null is rejected with chance $\alpha / N$ | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[7].widget.lines[3].text` | $= \alpha$, as the $N$ cancels | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[7].hints[0].text` | Start from what FWER means as an event. | correct | method of the screen, consistent with its key; S |
| `screens[7].hints[1].text` | The inequality comes from the union bound, before any numbers go in. | correct | method of the screen, consistent with its key; S |
| `screens[7].hints[2].text` | Event, union bound, each term $\alpha/N$, then cancel. | correct | method of the screen, consistent with its key; S |
| `screens[7].feedback.correct` | Event, bound, substitute, cancel. | correct | read against the option or slip value it answers; S |
| `screens[7].feedback.generic` | Not quite right. Write the FWER as a union first, then bound it. | correct | read against the option or slip value it answers; S |
| `screens[7].feedback.byKey.each` | Substituting $\alpha / N$ needs the sum of the $P(A_i)$ first, from the union bound. | correct | read against the option or slip value it answers; S |
| `screens[7].explain.text` | The union bound needs no independence, so Bonferroni holds whatever the dependence between tests. The price i… | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[8].prose` | You test 500 stocks for a momentum effect, one test each, and run BH with $q = 0.10$. The six smallest $p$-va… | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[8].canvas.params.rows[0]` | 1 / Stock 117 / 0.00002 | correct | figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); labels read against the canvas state |
| `screens[8].canvas.params.rows[1]` | 2 / Stock 342 / 0.00011 | correct | figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); labels read against the canvas state |
| `screens[8].canvas.params.rows[2]` | 3 / Stock 8 / 0.00035 | correct | figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); labels read against the canvas state |
| `screens[8].canvas.params.rows[3]` | 4 / Stock 455 / 0.00070 | correct | figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); labels read against the canvas state |
| `screens[8].canvas.params.rows[4]` | 5 / Stock 61 / 0.00110 | correct | figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); labels read against the canvas state |
| `screens[8].canvas.params.rows[5]` | 6 / Stock 230 / 0.00190 | correct | figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); labels read against the canvas state |
| `screens[8].canvas.state.caption` | BH bar for rank $k$: $k \times 0.10 / 500 = 0.0002k$ | correct | figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); labels read against the canvas state |
| `screens[8].question` | How many stocks survive BH at 10%? | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[8].widget.answer` | key 4 tol {"abs": 0} | correct | recomputed from the item (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); S |
| `screens[8].widget.accept` | 4 exactly: ranks 1 to 4 are under their bars, rank 5 is not. | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[8].widget.wrong[0]` | slip bonf: {"value": 2, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[8].widget.wrong[1]` | slip all: {"value": 6, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[8].widget.wrong[2]` | slip first: {"value": 1, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[8].widget.wrong[3]` | slip five: {"value": 5, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[8].hints[0].text` | Work out each rank's bar, $0.0002k$. | correct | method of the screen, consistent with its key; S |
| `screens[8].hints[1].text` | Rank 5 has $p = 0.0011$ against a bar of 0.0010. | correct | method of the screen, consistent with its key; S |
| `screens[8].hints[2].text` | Ranks 1 to 4: 0.00002, 0.00011, 0.00035 and 0.0007 are under 0.0002, 0.0004, 0.0006 and 0.0008. | correct | method of the screen, consistent with its key; S |
| `screens[8].feedback.correct` | Four stocks survive: ranks 1 to 4. | correct | read against the option or slip value it answers; S |
| `screens[8].feedback.generic` | Not quite right. Compare each $p_{(k)}$ with $0.0002k$, and keep up to the largest rank that passes. | correct | read against the option or slip value it answers; S |
| `screens[8].feedback.byKey.bonf` | That is Bonferroni at 10%: $p \le 0.0002$ for every test. BH lets later ranks face higher bars. | correct | read against the option or slip value it answers; S |
| `screens[8].feedback.byKey.all` | Rank 5 (0.0011) and rank 6 (0.0019) are above their bars, 0.0010 and 0.0012. | correct | read against the option or slip value it answers; S |
| `screens[8].feedback.byKey.first` | Rank 1 passes, but ranks 2 to 4 pass their own, higher bars too. | correct | read against the option or slip value it answers; S |
| `screens[8].feedback.byKey.five` | Rank 5 has $p = 0.0011$, just above its bar of 0.0010. | correct | read against the option or slip value it answers; S |
| `screens[8].explain.text` | The bars are 0.0002, 0.0004, 0.0006, 0.0008, 0.0010 and 0.0012. Ranks 1 to 4 sit under theirs; ranks 5 and 6 … | imprecise | finding 6: BH bounds E[V/R] over repeated screens, not the false count of one screen with R rejections (Benjamini and Hochberg 1995, Theorem 1; script NOTE F6); the lesson itself says so at l10 screens[5] |
| `screens[9].prose` | A screen of hundreds of signals needs BH done by code. Sort the indices by $p$-value, find the largest rank $… | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[9].canvas.params.lines` | $ python3 main.py / [0, 1, 2] | correct | figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); labels read against the canvas state |
| `screens[9].canvas.state.caption` | The 8 signals from the table: BH rejects the first three. | correct | figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); labels read against the canvas state |
| `screens[9].question` | Complete `bh_reject`. | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[9].widget.solution` | model solution: bh_reject(pvals, q=0.05): | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[9].widget.starter` | starter leaves the body open and fails the tests | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[9].widget.tests[0]` | bh_reject([0.004, 0.012, 0.016, 0.041, 0.10, 0.22, 0.48, 0.73]) -> [0, 1, 2] (equal) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[9].widget.tests[1]` | bh_reject([0.48, 0.016, 0.73, 0.004, 0.22, 0.041, 0.012, 0.10]) -> [1, 3, 6] (equal) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[9].widget.tests[2]` | bh_reject([0.003, 0.014, 0.017, 0.30, 0.5, 0.6, 0.7, 0.9]) -> [0, 1, 2] (equal) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[9].widget.tests[3]` | bh_reject([0.2, 0.5, 0.9]) -> [] (equal) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[9].widget.tests[4]` | bh_reject([0.01, 0.02, 0.03]) -> [0, 1, 2] (equal) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[9].widget.tests[5]` | bh_reject([0.04]) -> [0] (equal) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[9].widget.tests[6]` | bh_reject([0.06]) -> [] (equal) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[9].widget.tests[7]` | bh_reject(p, q=0.10) -> [0, 1, 2, 3] (equal) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[9].widget.tests[8]` | bh_reject([0.01, 0.01, 0.5]) -> [0, 1] (equal) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[9].widget.tests[9]` | bh_reject([0.004, 0.012, 0.016, 0.041], q=0.01) -> [] (equal) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[9].widget.examples[0]` | bh_reject([0.004, 0.012, 0.016, 0.041, 0.10, 0.22, 0.48, 0.73]) -> [0, 1, 2] (equal) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `screens[9].widget.how` | Check runs 10 hidden tests, each compared for equality with the list of rejected indices. They include shuffl… | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `screens[9].hints[0].text` | Loop over `enumerate(order, start=1)` to get each rank `r` and index `i`. | correct | method of the screen, consistent with its key; S |
| `screens[9].hints[1].text` | Do not stop at the first failure: a later rank can still pass. | correct | method of the screen, consistent with its key; S |
| `screens[9].hints[2].text` | Inside the loop: `if pvals[i] <= r * q / n: k = r`. | correct | method of the screen, consistent with its key; S |
| `screens[9].feedback.correct` | BH keeps the largest passing rank, then rejects everything up to it. | correct | read against the option or slip value it answers; S |
| `screens[9].feedback.generic` | Not quite right. Keep the largest rank that passes, even after a failure. | correct | read against the option or slip value it answers; S |
| `screens[9].explain.text` | The loop records the last rank under its bar, so a failure part-way does not stop it. `order[:k]` are the ind… | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `summary.ideas[0]` | Bonferroni tests each of $N$ at $\alpha/N$. The union bound keeps the family-wise error rate at or below $\al… | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `summary.ideas[1]` | Benjamini-Hochberg compares the $k$-th smallest $p$-value with $k\alpha/N$ and rejects up to the largest $k$ … | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `summary.ideas[2]` | FWER bounds the chance of any false rejection; FDR bounds their average share. With $N = 1$ every method is p… | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `summary.formula.name` | Benjamini-Hochberg | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `summary.formula.tex` | \text{reject } p_{(1)}, \dots, p_{(k)} \text{ for the largest } k \text{ with } p_{(k)} \le \dfrac{k\alpha}{N} | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `summary.formula.note` | Bonferroni is the flat bar $\alpha/N$ at every rank. | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `summary.trap` | BH at 5% is not a 5% chance of any false discovery. That is the FWER, Bonferroni's promise. | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `quiz[0].prose` | Eight tests at $\alpha = 0.05$. The four smallest $p$-values are 0.003, 0.014, 0.017 and 0.30. The BH bars fo… | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `quiz[0].question` | How many hypotheses does BH reject? | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `quiz[0].widget.answer` | key 3 tol {"abs": 0} | correct | recomputed from the item (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); S |
| `quiz[0].widget.accept` | 3 exactly: rank 3 passes, so ranks 1 to 3 are rejected. | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `quiz[0].widget.wrong[0]` | slip stop: {"value": 1, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `quiz[0].widget.wrong[1]` | slip two: {"value": 2, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `quiz[0].widget.wrong[2]` | slip four: {"value": 4, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `quiz[0].feedback.correct` | Three: rank 3 is the largest rank under its bar. | correct | read against the option or slip value it answers; S |
| `quiz[0].feedback.generic` | Not quite right. Find the largest rank under its bar, then reject everything up to it. | correct | read against the option or slip value it answers; S |
| `quiz[0].feedback.byKey.stop` | You stopped at rank 2, the first $p$ above its bar. BH looks for the largest passing rank, so rank 3 rescues … | correct | read against the option or slip value it answers; S |
| `quiz[0].feedback.byKey.two` | Rank 2 (0.014) is above its bar of 0.0125. But rank 3 passes, and BH rejects every rank up to it. | correct | read against the option or slip value it answers; S |
| `quiz[0].feedback.byKey.four` | Rank 4 has $p = 0.30$, far above 0.025. | correct | read against the option or slip value it answers; S |
| `quiz[0].explain.text` | Rank 3 has $0.017 \le 0.01875$, and no later rank passes. So BH rejects ranks 1 to 3, including rank 2, which… | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `quiz[1].prose` | A desk tests 40 signals and wants a family-wise error rate of at most 0.05. | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `quiz[1].question` | What Bonferroni threshold should each test use? | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `quiz[1].widget.answer` | key 0.00125 tol {"abs": 1e-06} | correct | recomputed from the item (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); S |
| `quiz[1].widget.accept` | 0.00125: $0.05 / 40$. | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `quiz[1].widget.wrong[0]` | slip none: {"value": 0.05, "tol": {"abs": 1e-06}} | correct | recomputed from the mistake its feedback line names (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `quiz[1].widget.wrong[1]` | slip times: {"value": 2, "tol": {"abs": 1e-06}} | correct | recomputed from the mistake its feedback line names (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `quiz[1].feedback.correct` | $0.05 / 40 = 0.00125$. | correct | read against the option or slip value it answers; S |
| `quiz[1].feedback.generic` | Not quite right. Divide $\alpha$ by the number of tests. | correct | read against the option or slip value it answers; S |
| `quiz[1].feedback.byKey.none` | That is no correction at all. | correct | read against the option or slip value it answers; S |
| `quiz[1].feedback.byKey.times` | You multiplied by 40. The threshold must shrink. | correct | read against the option or slip value it answers; S |
| `quiz[1].explain.text` | Bonferroni splits the 0.05 budget over 40 tests: $0.05 / 40 = 0.00125$ each. The union bound then keeps the F… | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `quiz[2].prose` | A team wants to bound the average share of its discoveries that are false, and accepts a few false ones. | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `quiz[2].question` | Which method fits? | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `quiz[2].widget.options[0].text` | option Bonferroni | correct | recomputed from the mistake its feedback line names (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `quiz[2].widget.options[0].why` | Bonferroni bounds the chance of any false discovery, the FWER. It is stricter than this team needs. | correct | read against the option or slip value it answers; S |
| `quiz[2].widget.options[1].text` | option Šidák | correct | recomputed from the mistake its feedback line names (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `quiz[2].widget.options[1].why` | Šidák also bounds the FWER, for independent tests. | correct | read against the option or slip value it answers; S |
| `quiz[2].widget.options[2].text` | KEY Benjamini-Hochberg | correct | recomputed from the item (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); S |
| `quiz[2].widget.options[3].text` | option No correction | correct | recomputed from the mistake its feedback line names (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `quiz[2].widget.options[3].why` | With no correction, the share of false discoveries is not bounded at all. | correct | read against the option or slip value it answers; S |
| `quiz[2].feedback.correct` | BH controls the false discovery rate. | correct | read against the option or slip value it answers; S |
| `quiz[2].feedback.generic` | Not quite right. Match an average share of false discoveries to its method. | correct | read against the option or slip value it answers; S |
| `quiz[2].explain.text` | An average share of false discoveries is the false discovery rate, which BH controls. Bonferroni and Šidák co… | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `quiz[3].prose` | For 10 independent tests and a family-wise target of 0.05, the Šidák threshold is $1 - (1 - 0.05)^{1/10}$. | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `quiz[3].question` | Compute it to 6 decimal places. | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `quiz[3].widget.answer` | key 0.005116 tol {"abs": 1e-06} | correct | recomputed from the item (l10.*, mc.bonf*, mc.sidak20, mc.bh.*); S |
| `quiz[3].widget.accept` | 0.005116, give or take 0.000001. | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `quiz[3].widget.wrong[0]` | slip bonf: {"value": 0.005, "tol": {"abs": 5e-07}} | correct | recomputed from the mistake its feedback line names (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |
| `quiz[3].widget.wrong[1]` | slip pow: {"value": 0.598737, "tol": {"abs": 2e-06}} | wrong | finding 1: the named mistake gives 1 - 0.95^10 = 0.401263, not the stored 0.598737 (script F1) |
| `quiz[3].feedback.correct` | $1 - 0.95^{0.1} = 0.005116$. | correct | read against the option or slip value it answers; S |
| `quiz[3].feedback.generic` | Not quite right. Raise 0.95 to the power 0.1, then subtract from 1. | correct | read against the option or slip value it answers; S |
| `quiz[3].feedback.byKey.bonf` | That is Bonferroni, $0.05/10$. Šidák is a little larger. | correct | read against the option or slip value it answers; S |
| `quiz[3].feedback.byKey.pow` | You raised 0.95 to the power 10. The power is $1/10$. | wrong | finding 1: the named mistake gives 1 - 0.95^10 = 0.401263, not the stored 0.598737 (script F1) |
| `quiz[3].explain.text` | $0.95^{0.1} = 0.994884$, so the threshold is $1 - 0.994884 = 0.005116$. Bonferroni's 0.005 is just below it. … | correct | S; figures recomputed (l10.*, mc.bonf*, mc.sidak20, mc.bh.*) |

## l11-is-sharpe-real (237 rows)

S = Lo (2002), standard error of a Sharpe ratio; Harvey and Liu (2015); Bailey and Lopez de Prado (2014); union and Chernoff bound for a normal maximum.

| JSON path | claim | verdict | basis |
|---|---|---|---|
| `objectives[0]` | Test a strategy’s Sharpe ratio and adjust for the number of strategies tried. | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[0].prose` | A manager shows a Sharpe ratio of 1.5 over 2 years. Suppose she has no skill: her true Sharpe is 0. The curve… | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[0].question` | How often would a no-skill manager measure 1.5 or more over 2 years? | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[0].widget.options[0].text` | option Almost never, under 1 in 10,000 | correct | recomputed from the mistake its feedback line names (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[0].widget.options[0].why` | You treated the measured Sharpe as precise. Over 2 years it wanders by about 0.7 either way. | correct | read against the option or slip value it answers; S |
| `screens[0].widget.options[1].text` | KEY About 1 in 60 | correct | recomputed from the item (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous); S |
| `screens[0].widget.options[2].text` | option About 1 in 4 | correct | recomputed from the mistake its feedback line names (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[0].widget.options[2].why` | That would need a spread near 2.2. Here 1.5 sits about 2.1 spreads above 0. | correct | read against the option or slip value it answers; S |
| `screens[0].widget.options[3].text` | option About half the time | correct | recomputed from the mistake its feedback line names (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[0].widget.options[3].why` | Half of no-skill records land above 0, not above 1.5. | correct | read against the option or slip value it answers; S |
| `screens[0].hints[0].text` | How wide is the curve? Most of it sits between about $-1.4$ and $1.4$. | correct | method of the screen, consistent with its key; S |
| `screens[0].hints[1].text` | The shaded tail is the share at 1.5 or more. | correct | method of the screen, consistent with its key; S |
| `screens[0].hints[2].text` | The spread is $1/\sqrt 2 = 0.71$, so 1.5 is 2.12 spreads above 0. $P(Z \ge 2.12) = 0.017$. | correct | method of the screen, consistent with its key; S |
| `screens[0].feedback.correct` | About 1 in 60: $P(Z \ge 2.12) = 0.017$. | correct | read against the option or slip value it answers; S |
| `screens[0].feedback.generic` | Not quite right. Judge 1.5 against the width of the curve, not against 0 alone. | correct | read against the option or slip value it answers; S |
| `screens[0].explain.text` | Over 2 years a no-skill Sharpe has spread $1/\sqrt 2 = 0.71$. So 1.5 sits $1.5 / 0.71 = 2.12$ spreads above 0… | wrong | finding 3: printed arithmetic false at its printed precision (script F3.l11.s0) |
| `screens[1].prose` | Slide the length of the record $T$. The spread of a no-skill Sharpe shrinks as $T$ grows. The shaded tail is … | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[1].canvas.derive.caption` | $T = {{T}}$ years: spread {{fixed(1 / sqrt(T), 3)}}, so 1.5 sits {{fixed(1.5 * sqrt(T), 2)}} spreads above 0 | correct | figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous); labels read against the canvas state |
| `screens[1].question` | Find the shortest record for which 1.5 sits at least 3 spreads above 0. | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[1].widget.answer` | key 4 tol {"abs": 0} | correct | recomputed from the item (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous); S |
| `screens[1].widget.accept` | 4 years exactly: the spread is $1/\sqrt 4 = 0.5$, and $1.5 / 0.5 = 3$. | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[1].widget.wrong[0]` | slip linear: {"value": 2, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[1].widget.wrong[1]` | slip nine: {"value": 9, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[1].widget.wrong[2]` | slip three: {"value": 3, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[1].hints[0].text` | Slide $T$ up and read the caption. | correct | method of the screen, consistent with its key; S |
| `screens[1].hints[1].text` | The caption gives how many spreads 1.5 sits above 0. Watch the shaded tail shrink. | correct | method of the screen, consistent with its key; S |
| `screens[1].hints[2].text` | You need a spread of $1.5 / 3 = 0.5$, so $1/\sqrt T = 0.5$. | correct | method of the screen, consistent with its key; S |
| `screens[1].feedback.correct` | $T = 4$: spread 0.5, and 1.5 is 3 spreads out. | correct | read against the option or slip value it answers; S |
| `screens[1].feedback.generic` | Not quite right. Slide until the caption first reads 3.00 or more. | correct | read against the option or slip value it answers; S |
| `screens[1].feedback.byKey.linear` | At 2 years 1.5 is only 2.12 spreads out. The spread shrinks with $\sqrt T$, not $T$. | correct | read against the option or slip value it answers; S |
| `screens[1].feedback.byKey.nine` | At 9 years 1.5 is 4.5 spreads out. A shorter record already reaches 3. | correct | read against the option or slip value it answers; S |
| `screens[1].feedback.byKey.three` | At 3 years the spread is 0.577, so 1.5 is 2.60 spreads out, short of 3. | correct | read against the option or slip value it answers; S |
| `screens[1].explain.text` | At $T = 4$ the spread is $1/\sqrt 4 = 0.5$, so 1.5 sits exactly 3 spreads above 0. Going from 2.12 to 3 sprea… | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[2].prose` | You divided the Sharpe ratio by its spread, the **standard error** $1/\sqrt T$. That gives its $t$ statistic:… | imprecise | finding 11: SE(SR) = sqrt((1 + SR^2/2)/T) for independent returns only (Lo 2002, equations 9 and 20); independence is not stated |
| `screens[2].canvas.state.caption` | No-skill Sharpe over 9 years: standard error $1/3$ | correct | figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous); labels read against the canvas state |
| `screens[2].question` | A strategy has a Sharpe ratio of 0.8 over 9 years. What is its $t$ statistic? | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[2].widget.answer` | key 2.4 tol {"abs": 0.001} | correct | recomputed from the item (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous); S |
| `screens[2].widget.accept` | 2.4 exactly: $0.8 \times \sqrt 9$. | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[2].widget.wrong[0]` | slip times: {"value": 7.2, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[2].widget.wrong[1]` | slip divide: {"value": 0.2667, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[2].widget.wrong[2]` | slip divT: {"value": 0.0889, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[2].hints[0].text` | Multiply the Sharpe ratio by $\sqrt T$. | correct | method of the screen, consistent with its key; S |
| `screens[2].hints[1].text` | Here $\sqrt 9 = 3$, and the curve's spread is $1/3$. | correct | method of the screen, consistent with its key; S |
| `screens[2].hints[2].text` | $0.8 \times 3$. | correct | method of the screen, consistent with its key; S |
| `screens[2].feedback.correct` | $t = 0.8 \times 3 = 2.4$. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.generic` | Not quite right. Use $t = \mathrm{SR}\sqrt T$. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.byKey.times` | You multiplied by $T$. The standard error falls with $\sqrt T$, so multiply by $\sqrt 9 = 3$. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.byKey.divide` | You divided by $\sqrt T$. Dividing by the standard error $1/\sqrt T$ multiplies by $\sqrt T$. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.byKey.divT` | You divided by $T$. Multiply by $\sqrt T$ instead. | correct | read against the option or slip value it answers; S |
| `screens[2].explain.text` | $t = 0.8 \times \sqrt 9 = 2.4$: the Sharpe sits 2.4 standard errors above 0. A no-skill strategy does this wi… | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[3].prose` | Now a researcher tries 100 strategies over 5 years. Every one has true Sharpe 0. She keeps the best. Each run… | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[3].canvas.params.sim` | simulation max(n(), n(), n(), n(), n(), n(), n(), n(), n(), n(), n(), … seed 77 | correct | figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous); labels read against the canvas state |
| `screens[3].canvas.derive.caption` | {{(ran).toLocaleString('en-GB')}} searches. Average best Sharpe: {{fixed(0.05 * values.b0 + 0.15 * values.b1 … | correct | figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous); labels read against the canvas state |
| `screens[3].question` | Run at least 1,000 searches. What is the average best Sharpe? | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[3].widget.answer` | key 1.12 tol {"abs": 0.05} | correct | recomputed from the item (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous); S |
| `screens[3].widget.accept` | any value from 1.07 to 1.17. The exact mean is $E[\max] / \sqrt 5 = 2.508 / 2.236 = 1.12$. | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[3].widget.wrong[0]` | slip zero: {"value": 0, "tol": {"abs": 0.03}} | correct | recomputed from the mistake its feedback line names (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[3].widget.wrong[1]` | slip se: {"value": 0.447, "tol": {"abs": 0.02}} | correct | recomputed from the mistake its feedback line names (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[3].hints[0].text` | Press Run 1,000 and read the caption. | correct | method of the screen, consistent with its key; S |
| `screens[3].hints[1].text` | The caption averages the best Sharpe over the searches you ran. The tallest bars sit near 1.1. | correct | method of the screen, consistent with its key; S |
| `screens[3].hints[2].text` | It settles near 1.1. | correct | method of the screen, consistent with its key; S |
| `screens[3].feedback.correct` | About 1.12, from strategies with no skill at all. | correct | read against the option or slip value it answers; S |
| `screens[3].feedback.generic` | Not quite right. Run 1,000 searches and read the average in the caption. | correct | read against the option or slip value it answers; S |
| `screens[3].feedback.byKey.zero` | You expected noise to average 0. Each strategy does, but the best of 100 does not. | correct | read against the option or slip value it answers; S |
| `screens[3].feedback.byKey.se` | That is one strategy's standard error, $1/\sqrt 5$. The best of 100 sits much higher. | correct | read against the option or slip value it answers; S |
| `screens[3].explain.text` | The best of 100 noise strategies averages a Sharpe of about 1.12 over 5 years. Its $t$ is $1.12 \times \sqrt … | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[4].prose` | Same searches. A Sharpe of 1.0 over 5 years would impress most investors. How often does the best of 100 nois… | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[4].canvas.params.sim` | simulation max(n(), n(), n(), n(), n(), n(), n(), n(), n(), n(), n(), … seed 77 | correct | figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous); labels read against the canvas state |
| `screens[4].canvas.derive.caption` | {{(ran).toLocaleString('en-GB')}} searches. Share with best Sharpe 1.0 or more: {{fixed(total(['b10', 'b11', … | correct | figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous); labels read against the canvas state |
| `screens[4].question` | Run at least 1,000 searches. What share found a best Sharpe of 1.0 or more? | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[4].widget.answer` | key 0.72 tol {"abs": 0.04} | correct | recomputed from the item (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous); S |
| `screens[4].widget.accept` | any value from 0.68 to 0.76. Exactly, $1 - \Phi(\sqrt 5)^{100} = 0.72$. | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[4].widget.wrong[0]` | slip one: {"value": 0.0127, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[4].widget.wrong[1]` | slip rest: {"value": 0.28, "tol": {"abs": 0.02}} | correct | recomputed from the mistake its feedback line names (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[4].hints[0].text` | Run 1,000 and read the caption. | correct | method of the screen, consistent with its key; S |
| `screens[4].hints[1].text` | The caption adds the bars from 1.0 upwards, starting with this one. | correct | method of the screen, consistent with its key; S |
| `screens[4].hints[2].text` | It settles near 0.72. | correct | method of the screen, consistent with its key; S |
| `screens[4].feedback.correct` | About 72% of searches over pure noise reach 1.0. | correct | read against the option or slip value it answers; S |
| `screens[4].feedback.generic` | Not quite right. Run 1,000 searches and read the share in the caption. | correct | read against the option or slip value it answers; S |
| `screens[4].feedback.byKey.one` | That is the chance for one strategy, $1 - \Phi(\sqrt 5) = 0.013$. The search had 100 tries. | correct | read against the option or slip value it answers; S |
| `screens[4].feedback.byKey.rest` | That is the share that stayed below 1.0. | correct | read against the option or slip value it answers; S |
| `screens[4].explain.text` | About 72% of searches over noise find a best Sharpe of 1.0 or more. Exactly, $1 - \Phi(\sqrt 5)^{100} = 0.72$… | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[5].prose` | After trying $N$ strategies, the best must clear a Bonferroni bar: $t \ge z_{1 - 0.05/N}$, one-sided. Dividin… | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[5].canvas.params.functions` | curves (sqrt(-2*ln(0.05/x)) - (2.515517 + 0.802853*sqrt(-2*ln(0.05/x)) + 0.010328*(-2*ln(0.05/x)))/(1 + 1.432… | correct | figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous); labels read against the canvas state |
| `screens[5].canvas.derive.caption` | $N = {{p1.x}}$: the best needs a Sharpe of {{fixed(p1.y, 2)}} over 5 years | correct | figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous); labels read against the canvas state |
| `screens[5].question` | Set $N = 50$. What Sharpe must the best of 50 clear? Give 2 decimal places. | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[5].widget.answer` | key 1.38 tol {"abs": 0.011} | correct | recomputed from the item (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous); S |
| `screens[5].widget.accept` | 1.38: $z_{0.999} / \sqrt 5 = 3.09 / 2.236$, give or take 0.01. | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[5].widget.wrong[0]` | slip one: {"value": 0.74, "tol": {"abs": 0.011}} | correct | recomputed from the mistake its feedback line names (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[5].widget.wrong[1]` | slip t: {"value": 3.09, "tol": {"abs": 0.011}} | correct | recomputed from the mistake its feedback line names (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[5].widget.wrong[2]` | slip rule: {"value": 1.25, "tol": {"abs": 0.011}} | correct | recomputed from the mistake its feedback line names (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[5].hints[0].text` | Slide $N$ to 50 and read the caption. | correct | method of the screen, consistent with its key; S |
| `screens[5].hints[1].text` | The bar is $z_{1 - 0.05/50} / \sqrt 5$, and $z_{0.999} = 3.09$. | correct | method of the screen, consistent with its key; S |
| `screens[5].hints[2].text` | $3.09 / 2.236$. | correct | method of the screen, consistent with its key; S |
| `screens[5].feedback.correct` | 1.38 over 5 years for the best of 50. | correct | read against the option or slip value it answers; S |
| `screens[5].feedback.generic` | Not quite right. Read the caption at $N = 50$, or compute $3.09 / \sqrt 5$. | correct | read against the option or slip value it answers; S |
| `screens[5].feedback.byKey.one` | That is the bar for one strategy, $1.645 / \sqrt 5$. Set $N = 50$. | correct | read against the option or slip value it answers; S |
| `screens[5].feedback.byKey.t` | That is the bar on $t$. Divide by $\sqrt 5$ to turn it into a Sharpe ratio. | correct | read against the option or slip value it answers; S |
| `screens[5].feedback.byKey.rule` | That is the bar for 20 strategies. Set $N = 50$. | correct | read against the option or slip value it answers; S |
| `screens[5].explain.text` | For $N = 50$ the bar is $z_{0.999} / \sqrt 5 = 3.09 / 2.236 = 1.38$. With one strategy it was $1.645 / 2.236 … | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[6].prose` | A manager reports a Sharpe of 1.5 over 2 years, so $t = 1.5\sqrt 2 = 2.12$. Later you learn it was the best o… | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[6].canvas.params.functions` | curves (sqrt(-2*ln(0.05/x)) - (2.515517 + 0.802853*sqrt(-2*ln(0.05/x)) + 0.010328*(-2*ln(0.05/x)))/(1 + 1.432… | correct | figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous); labels read against the canvas state |
| `screens[6].canvas.state.points` | labels N = 50: 2.19 | correct | figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous); labels read against the canvas state |
| `screens[6].canvas.state.hlines` | labels her 1.5 | correct | figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous); labels read against the canvas state |
| `screens[6].question` | Is her record evidence of skill? | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[6].widget.options[0].text` | option Yes: $t = 2.12$ clears 1.96 | correct | recomputed from the mistake its feedback line names (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[6].widget.options[0].why` | You used the bar for one test. She ran 50, so the best must clear $z_{0.999} = 3.09$. | correct | read against the option or slip value it answers; S |
| `screens[6].widget.options[1].text` | KEY No: the best of 50 over 2 years must clear a Sharpe of about 2.19 | correct | recomputed from the item (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous); S |
| `screens[6].widget.options[2].text` | option Yes: a Sharpe of 1.5 is high for any fund | correct | recomputed from the mistake its feedback line names (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[6].widget.options[2].why` | You judged the size, not the noise. Over 2 years the standard error is 0.71, so 1.5 is only 2.1 errors from 0. | correct | read against the option or slip value it answers; S |
| `screens[6].widget.options[3].text` | option No: a Sharpe ratio cannot be tested | correct | recomputed from the mistake its feedback line names (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[6].widget.options[3].why` | It can: $t = \mathrm{SR}\sqrt T$. This one simply fails the bar for 50 tries. | correct | read against the option or slip value it answers; S |
| `screens[6].hints[0].text` | How many strategies did she try? | correct | method of the screen, consistent with its key; S |
| `screens[6].hints[1].text` | The marked point is the bar for $N = 50$; her 1.5 is the dashed line. | correct | method of the screen, consistent with its key; S |
| `screens[6].hints[2].text` | $3.09 / \sqrt 2 = 2.19$, above 1.5. | correct | method of the screen, consistent with its key; S |
| `screens[6].feedback.correct` | 1.5 is well short of the 2.19 bar for the best of 50. | correct | read against the option or slip value it answers; S |
| `screens[6].feedback.generic` | Not quite right. Compare her 1.5 with the bar for 50 strategies over 2 years. | correct | read against the option or slip value it answers; S |
| `screens[6].feedback.byKey.one-test` | You used the bar for one test. She ran 50, so the best must clear $z_{0.999} = 3.09$, a Sharpe of 2.19. | correct | read against the option or slip value it answers; S |
| `screens[6].explain.text` | Over 2 years the bar for the best of 50 is $3.09 / \sqrt 2 = 2.19$, well above her 1.5. Even alone, 1.5 has s… | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[7].prose` | Edge case. A pension fund fixed one rule in advance and has run it, unchanged, for 25 years. Nothing else was… | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[7].canvas.state.caption` | No-skill Sharpe over 25 years: standard error 0.2 | correct | figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous); labels read against the canvas state |
| `screens[7].question` | What is its $t$ statistic? | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[7].widget.answer` | key 2.5 tol {"abs": 0.001} | correct | recomputed from the item (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous); S |
| `screens[7].widget.accept` | 2.5 exactly: $0.5 \times \sqrt{25}$. | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[7].widget.wrong[0]` | slip times: {"value": 12.5, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[7].widget.wrong[1]` | slip divide: {"value": 0.1, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[7].hints[0].text` | Use $t = \mathrm{SR}\sqrt T$. | correct | method of the screen, consistent with its key; S |
| `screens[7].hints[1].text` | $\sqrt{25} = 5$. | correct | method of the screen, consistent with its key; S |
| `screens[7].hints[2].text` | $0.5 \times 5$. | correct | method of the screen, consistent with its key; S |
| `screens[7].feedback.correct` | $t = 0.5 \times 5 = 2.5$, with no haircut needed. | correct | read against the option or slip value it answers; S |
| `screens[7].feedback.generic` | Not quite right. Multiply the Sharpe by $\sqrt{25}$. | correct | read against the option or slip value it answers; S |
| `screens[7].feedback.byKey.times` | You multiplied by $T$. Multiply by $\sqrt T = 5$. | correct | read against the option or slip value it answers; S |
| `screens[7].feedback.byKey.divide` | You divided by $\sqrt T$. Multiply by it. | correct | read against the option or slip value it answers; S |
| `screens[7].explain.text` | $t = 0.5 \times \sqrt{25} = 2.5$, and with $N = 1$ there is no bar to raise: one-sided $p = 0.006$. A modest … | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[8].prose` | Let $Z_1, \dots, Z_N$ be the $t$ statistics of $N$ noise strategies, each close to a standard normal. How lar… | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[8].question` | Put the lines of the argument in order. | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[8].widget.answer` | key ["event", "union", "tail", "solve", "sharpe"] | correct | recomputed from the item (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous); S |
| `screens[8].widget.lines[0].text` | $P(\max_i Z_i > x) = P(\text{some } Z_i > x)$, since the max passes $x$ exactly when one $Z_i$ does | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[8].widget.lines[1].text` | $\le N \, P(Z > x)$, by the union bound | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[8].widget.lines[2].text` | $\le N e^{-x^2/2}$, since a standard normal tail is at most $e^{-x^2/2}$ for $x \ge 0$ | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[8].widget.lines[3].text` | The bound falls below 1 once $x > \sqrt{2 \ln N}$, so the max seldom goes far past it | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[8].widget.lines[4].text` | Best noise Sharpe $\approx \sqrt{2 \ln N} / \sqrt T$, dividing $t$ by $\sqrt T$ | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[8].hints[0].text` | Start by turning the maximum into an event about some $Z_i$. | correct | method of the screen, consistent with its key; S |
| `screens[8].hints[1].text` | The union bound comes before the normal tail. | correct | method of the screen, consistent with its key; S |
| `screens[8].hints[2].text` | Event, union bound, tail bound, solve for $x$, then divide by $\sqrt T$. | correct | method of the screen, consistent with its key; S |
| `screens[8].feedback.correct` | A union bound and a tail bound give $\sqrt{2 \ln N}$. | correct | read against the option or slip value it answers; S |
| `screens[8].feedback.generic` | Not quite right. Bound the chance first, then solve for where the bound reaches 1. | correct | read against the option or slip value it answers; S |
| `screens[8].feedback.byKey.tail` | The tail bound applies to each term, so the union bound must come first. | correct | read against the option or slip value it answers; S |
| `screens[8].feedback.byKey.solve` | Solving needs the bound $N e^{-x^2/2}$ first. | correct | read against the option or slip value it answers; S |
| `screens[8].explain.text` | The bound says the max of $N$ noise $t$ statistics seldom passes $\sqrt{2\ln N}$: 3.03 for $N = 100$. Its act… | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[9].prose` | A fund markets a 3-year Sharpe ratio of 1.2. Its parent firm ran 30 internal strategies over those 3 years an… | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[9].canvas.params.functions` | curves sqrt(2*ln(x))/sqrt(3) | correct | figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous); labels read against the canvas state |
| `screens[9].canvas.state.hlines` | labels fund: 1.2 | correct | figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous); labels read against the canvas state |
| `screens[9].question` | By the rule of thumb, what Sharpe would the best of 30 noise strategies reach over 3 years? Give 2 decimal pl… | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[9].widget.answer` | key 1.51 tol {"abs": 0.01} | correct | recomputed from the item (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous); S |
| `screens[9].widget.accept` | 1.51: $\sqrt{2 \ln 30} / \sqrt 3 = 2.608 / 1.732$, give or take 0.01. | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[9].widget.wrong[0]` | slip nosqrt: {"value": 2.61, "tol": {"abs": 0.01}} | correct | recomputed from the mistake its feedback line names (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[9].widget.wrong[1]` | slip se: {"value": 0.58, "tol": {"abs": 0.01}} | correct | recomputed from the mistake its feedback line names (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[9].widget.wrong[2]` | slip fund: {"value": 1.2, "tol": {"abs": 0.005}} | correct | recomputed from the mistake its feedback line names (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[9].hints[0].text` | Use $\sqrt{2 \ln N} / \sqrt T$ with $N = 30$ and $T = 3$. | correct | method of the screen, consistent with its key; S |
| `screens[9].hints[1].text` | $\ln 30 = 3.401$. | correct | method of the screen, consistent with its key; S |
| `screens[9].hints[2].text` | $\sqrt{6.802} = 2.608$, then divide by $\sqrt 3 = 1.732$. | correct | method of the screen, consistent with its key; S |
| `screens[9].feedback.correct` | About 1.51: above the fund's 1.2. | correct | read against the option or slip value it answers; S |
| `screens[9].feedback.generic` | Not quite right. Compute $\sqrt{2 \ln 30}$, then divide by $\sqrt 3$. | correct | read against the option or slip value it answers; S |
| `screens[9].feedback.byKey.nosqrt` | That is $\sqrt{2 \ln 30}$, a $t$ statistic. Divide by $\sqrt 3$ for a Sharpe ratio. | correct | read against the option or slip value it answers; S |
| `screens[9].feedback.byKey.se` | That is one strategy's standard error, $1/\sqrt 3$. | correct | read against the option or slip value it answers; S |
| `screens[9].feedback.byKey.fund` | That is the fund's own figure. The question asks what noise alone would give. | correct | read against the option or slip value it answers; S |
| `screens[9].explain.text` | $\sqrt{2 \ln 30} / \sqrt 3 = 2.608 / 1.732 = 1.51$. A simulation gives a mean best of 1.18. So 1.2 is just wh… | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[9].explain.canvas.points` | labels N = 30: 1.51 | correct | figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous); labels read against the canvas state |
| `screens[10].prose` | Same fund, best of 30. To pass a Bonferroni bar, its $t$ must clear $z_{1 - 0.05/30} = 2.94$. Suppose its Sha… | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[10].canvas.params.functions` | curves 2.935/sqrt(x) | correct | figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous); labels read against the canvas state |
| `screens[10].canvas.state.hlines` | labels fund: 1.2 | correct | figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous); labels read against the canvas state |
| `screens[10].question` | How many years of record would a Sharpe of 1.2 need to clear the bar? Give 1 decimal place. | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[10].widget.answer` | key 6.0 tol {"abs": 0.15} | correct | recomputed from the item (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous); S |
| `screens[10].widget.accept` | 6.0 years: $(2.94 / 1.2)^2 = 5.98$, give or take 0.15. | wrong | finding 3: printed arithmetic false at its printed precision (script F3.l11.s10) |
| `screens[10].widget.wrong[0]` | slip nosquare: {"value": 2.45, "tol": {"abs": 0.05}} | correct | recomputed from the mistake its feedback line names (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[10].widget.wrong[1]` | slip one-test: {"value": 1.9, "tol": {"abs": 0.1}} | correct | recomputed from the mistake its feedback line names (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[10].hints[0].text` | Solve $1.2\sqrt T = 2.94$. | correct | method of the screen, consistent with its key; S |
| `screens[10].hints[1].text` | The record is long enough where the curve meets the dashed line. | correct | method of the screen, consistent with its key; S |
| `screens[10].hints[2].text` | $\sqrt T = 2.94 / 1.2 = 2.45$, so $T = 2.45^2$. | correct | method of the screen, consistent with its key; S |
| `screens[10].feedback.correct` | About 6 years. | correct | read against the option or slip value it answers; S |
| `screens[10].feedback.generic` | Not quite right. Solve $1.2 \sqrt T = 2.94$ for $T$. | correct | read against the option or slip value it answers; S |
| `screens[10].feedback.byKey.nosquare` | That is $\sqrt T$. Square it to get $T$. | correct | read against the option or slip value it answers; S |
| `screens[10].feedback.byKey.one-test` | That uses the one-test bar, 1.645. The fund was the best of 30. | correct | read against the option or slip value it answers; S |
| `screens[10].explain.text` | Solve $1.2\sqrt T = 2.94$: $T = (2.94 / 1.2)^2 = 6.0$ years. Even a fund whose true Sharpe is 1.2 clears that… | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `screens[10].explain.canvas.points` | labels 6.0 years | correct | figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous); labels read against the canvas state |
| `summary.ideas[0]` | A Sharpe ratio over $T$ years has standard error about $1/\sqrt T$, so $t = \mathrm{SR}\sqrt T$: 1.5 over 2 y… | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `summary.ideas[1]` | The best of $N$ noise strategies has a Sharpe near $\sqrt{2\ln N}/\sqrt T$, or a little below: about 1.1 for … | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `summary.ideas[2]` | Raise the bar with $N$: the best must clear $z_{1-\alpha/N}/\sqrt T$. One pre-set strategy with a long record… | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `summary.formula.name` | t statistic of a Sharpe ratio | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `summary.formula.tex` | t = \mathrm{SR}\sqrt{T} | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `summary.formula.note` | SR annualised, $T$ in years. The standard error $1/\sqrt T$ holds for modest Sharpe ratios. | imprecise | finding 11: SE(SR) = sqrt((1 + SR^2/2)/T) for independent returns only (Lo 2002, equations 9 and 20); independence is not stated |
| `summary.trap` | A high Sharpe over a short record, chosen as the best of many, is what luck usually produces. | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `quiz[0].prose` | A strategy has a 4-year track record. | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `quiz[0].question` | What is the standard error of its annualised Sharpe ratio? | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `quiz[0].widget.answer` | key 0.5 tol {"abs": 0.001} | correct | recomputed from the item (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous); S |
| `quiz[0].widget.accept` | 0.5: $1/\sqrt 4$. | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `quiz[0].widget.wrong[0]` | slip quarter: {"value": 0.25, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `quiz[0].widget.wrong[1]` | slip two: {"value": 2, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `quiz[0].feedback.correct` | $1/\sqrt 4 = 0.5$. | correct | read against the option or slip value it answers; S |
| `quiz[0].feedback.generic` | Not quite right. The standard error is $1/\sqrt T$. | correct | read against the option or slip value it answers; S |
| `quiz[0].feedback.byKey.quarter` | That is $1/T$. Use $1/\sqrt T$. | correct | read against the option or slip value it answers; S |
| `quiz[0].feedback.byKey.two` | That is $\sqrt T$. Take its reciprocal. | correct | read against the option or slip value it answers; S |
| `quiz[0].explain.text` | The standard error is $1/\sqrt T = 1/2 = 0.5$. So a measured Sharpe of 1.0 over 4 years is only 2 standard er… | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `quiz[1].prose` | A strategy shows a Sharpe of 1.0 over 4 years, so $t = 2.0$. It was the best of 20 tried. The one-sided Bonfe… | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `quiz[1].question` | What do you conclude? | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `quiz[1].widget.options[0].text` | KEY Not significant: $t = 2.0$ is below 2.81 | correct | recomputed from the item (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous); S |
| `quiz[1].widget.options[1].text` | option Significant: $t = 2.0$ is above 1.645 | correct | recomputed from the mistake its feedback line names (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `quiz[1].widget.options[1].why` | You used the one-test bar. It was the best of 20, so it must clear 2.81. | correct | read against the option or slip value it answers; S |
| `quiz[1].widget.options[2].text` | option Significant: a Sharpe of 1.0 is large | correct | recomputed from the mistake its feedback line names (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `quiz[1].widget.options[2].why` | Size alone is not evidence. Over 4 years the standard error is 0.5. | correct | read against the option or slip value it answers; S |
| `quiz[1].widget.options[3].text` | option Significant once the Sharpe is doubled for 4 years | correct | recomputed from the mistake its feedback line names (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `quiz[1].widget.options[3].why` | There is no doubling rule. Compare $t$ with the corrected bar. | correct | read against the option or slip value it answers; S |
| `quiz[1].feedback.correct` | 2.0 falls short of 2.81. | correct | read against the option or slip value it answers; S |
| `quiz[1].feedback.generic` | Not quite right. Compare $t$ with the bar for the best of 20. | correct | read against the option or slip value it answers; S |
| `quiz[1].explain.text` | The best of 20 needs $t \ge 2.81$, a Sharpe of $2.81 / 2 = 1.40$ over 4 years. At 1.0 it falls short. The sam… | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `quiz[2].prose` | Use the rule of thumb $\sqrt{2 \ln N} / \sqrt T$. | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `quiz[2].question` | Roughly what Sharpe does the best of 50 noise strategies reach over 4 years? Give 2 decimal places. | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `quiz[2].widget.answer` | key 1.4 tol {"abs": 0.01} | correct | recomputed from the item (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous); S |
| `quiz[2].widget.accept` | 1.40: $\sqrt{2 \ln 50} / 2 = 2.797 / 2$, give or take 0.01. | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `quiz[2].widget.wrong[0]` | slip nosqrt: {"value": 2.8, "tol": {"abs": 0.01}} | correct | recomputed from the mistake its feedback line names (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `quiz[2].widget.wrong[1]` | slip T: {"value": 0.7, "tol": {"abs": 0.01}} | correct | recomputed from the mistake its feedback line names (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `quiz[2].feedback.correct` | $2.797 / 2 = 1.40$. | correct | read against the option or slip value it answers; S |
| `quiz[2].feedback.generic` | Not quite right. Compute $\sqrt{2 \ln 50}$, then divide by $\sqrt 4$. | correct | read against the option or slip value it answers; S |
| `quiz[2].feedback.byKey.nosqrt` | That is the $t$ value. Divide by $\sqrt 4 = 2$. | correct | read against the option or slip value it answers; S |
| `quiz[2].feedback.byKey.T` | You divided by $T = 4$. Divide by $\sqrt T = 2$. | correct | read against the option or slip value it answers; S |
| `quiz[2].explain.text` | $2 \ln 50 = 7.824$, whose square root is 2.797. Dividing by $\sqrt 4 = 2$ gives 1.40. The true mean best is a… | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `quiz[3].prose` | Three records, each with its one-sided Bonferroni bar on $t$. | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `quiz[3].question` | Which record is evidence of skill? | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `quiz[3].widget.options[0].text` | KEY Sharpe 0.6 over 16 years, one rule fixed in advance: $t = 2.4$, bar 1.645 | correct | recomputed from the item (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous); S |
| `quiz[3].widget.options[1].text` | option Sharpe 2.0 over 1 year, best of 10: $t = 2.0$, bar 2.58 | correct | recomputed from the mistake its feedback line names (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `quiz[3].widget.options[1].why` | You were drawn by the big Sharpe. Its $t$ of 2.0 misses the bar of 2.58 for 10 tries. | correct | read against the option or slip value it answers; S |
| `quiz[3].widget.options[2].text` | option Sharpe 1.5 over 2 years, best of 5: $t = 2.12$, bar 2.33 | correct | recomputed from the mistake its feedback line names (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |
| `quiz[3].widget.options[2].why` | $t = 2.12$ misses the bar of 2.33 for 5 tries. | correct | read against the option or slip value it answers; S |
| `quiz[3].feedback.correct` | Only the 16-year, single-rule record clears its bar. | correct | read against the option or slip value it answers; S |
| `quiz[3].feedback.generic` | Not quite right. Compare each $t$ with its own bar. | correct | read against the option or slip value it answers; S |
| `quiz[3].explain.text` | Only the first record clears its bar: $0.6 \times 4 = 2.4 > 1.645$. The other two have bigger Sharpe ratios b… | correct | S; figures recomputed (l11.*, mc.best*, mc.sharpe.*, mc.rule.generous) |

## l12-data-snooping (245 rows)

S = White (2000), data snooping; Harvey, Liu and Zhu (2016).

| JSON path | claim | verdict | basis |
|---|---|---|---|
| `objectives[0]` | Recognise data snooping, and see why factor research now asks for a $t$ statistic above 3. | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[0].prose` | A researcher backtests momentum with 12 lookbacks on 8 years of monthly data. The market is simulated as inde… | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[0].canvas.params.rows[0]` | 1 / 0.53 / ? | correct | figures recomputed (l12.*, mc.winner.next, mc.best50.5y); labels read against the canvas state |
| `screens[0].canvas.params.rows[1]` | 2 / 0.60 / ? | correct | figures recomputed (l12.*, mc.winner.next, mc.best50.5y); labels read against the canvas state |
| `screens[0].canvas.params.rows[2]` | 3 / 0.86 / ? | correct | figures recomputed (l12.*, mc.winner.next, mc.best50.5y); labels read against the canvas state |
| `screens[0].canvas.params.rows[3]` | 4 / 0.63 / ? | correct | figures recomputed (l12.*, mc.winner.next, mc.best50.5y); labels read against the canvas state |
| `screens[0].canvas.params.rows[4]` | 5 / 0.33 / ? | correct | figures recomputed (l12.*, mc.winner.next, mc.best50.5y); labels read against the canvas state |
| `screens[0].canvas.params.rows[5]` | 6 / 0.19 / ? | correct | figures recomputed (l12.*, mc.winner.next, mc.best50.5y); labels read against the canvas state |
| `screens[0].canvas.params.rows[6]` | 7 / 0.11 / ? | correct | figures recomputed (l12.*, mc.winner.next, mc.best50.5y); labels read against the canvas state |
| `screens[0].canvas.params.rows[7]` | 8 / 0.30 / ? | correct | figures recomputed (l12.*, mc.winner.next, mc.best50.5y); labels read against the canvas state |
| `screens[0].canvas.params.rows[8]` | 9 / 0.39 / ? | correct | figures recomputed (l12.*, mc.winner.next, mc.best50.5y); labels read against the canvas state |
| `screens[0].canvas.params.rows[9]` | 10 / 0.38 / ? | correct | figures recomputed (l12.*, mc.winner.next, mc.best50.5y); labels read against the canvas state |
| `screens[0].canvas.params.rows[10]` | 11 / 0.25 / ? | correct | figures recomputed (l12.*, mc.winner.next, mc.best50.5y); labels read against the canvas state |
| `screens[0].canvas.params.rows[11]` | 12 / 0.15 / ? | correct | figures recomputed (l12.*, mc.winner.next, mc.best50.5y); labels read against the canvas state |
| `screens[0].canvas.state.caption` | The next 7 years are hidden for now. | correct | figures recomputed (l12.*, mc.winner.next, mc.best50.5y); labels read against the canvas state |
| `screens[0].question` | Which lookback will do best over the next 7 years? | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[0].widget.options[0].text` | option 3 months, the in-sample winner | correct | recomputed from the mistake its feedback line names (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[0].widget.options[0].why` | You assumed the in-sample rank carries forward. The market has no momentum, so 0.86 is luck. | correct | read against the option or slip value it answers; S |
| `screens[0].widget.options[1].text` | KEY None can be singled out: each has expected Sharpe 0 | correct | recomputed from the item (l12.*, mc.winner.next, mc.best50.5y); S |
| `screens[0].widget.options[2].text` | option 12 months, the longest and steadiest | correct | recomputed from the mistake its feedback line names (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[0].widget.options[2].why` | Longer lookbacks are not better when there is no momentum to find. | correct | read against the option or slip value it answers; S |
| `screens[0].widget.options[3].text` | option 7 months, the worst, as it is due a rebound | correct | recomputed from the mistake its feedback line names (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[0].widget.options[3].why` | You expected bad luck to be repaid. With no momentum, the past says nothing either way. | correct | read against the option or slip value it answers; S |
| `screens[0].hints[0].text` | What could make one lookback better than another in this market? | correct | method of the screen, consistent with its key; S |
| `screens[0].hints[1].text` | The market was built with no momentum at all. | correct | method of the screen, consistent with its key; S |
| `screens[0].hints[2].text` | With nothing to find, every lookback's future Sharpe has mean 0. | correct | method of the screen, consistent with its key; S |
| `screens[0].feedback.correct` | In a market with no momentum, every lookback expects 0. | correct | read against the option or slip value it answers; S |
| `screens[0].feedback.generic` | Not quite right. Ask what the market was built to contain. | correct | read against the option or slip value it answers; S |
| `screens[0].feedback.byKey.winner` | You assumed the in-sample rank carries forward. The market has no momentum, so 0.86 is luck. | correct | read against the option or slip value it answers; S |
| `screens[0].explain.text` | Out of sample the 3-month winner made $-0.03$, and the 1-month lookback did best, at 0.54. In-sample rank tol… | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[0].explain.canvas.caption` | The next 7 years, now shown in the last column. | correct | figures recomputed (l12.*, mc.winner.next, mc.best50.5y); labels read against the canvas state |
| `screens[1].prose` | Each run is a search over 50 noise rules for 5 years. Top: the best in-sample Sharpe. Bottom: that winner's S… | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[1].canvas.left.params.sim` | simulation max(n(), n(), n(), n(), n(), n(), n(), n(), n(), n(), n(), … seed 12 | correct | figures recomputed (l12.*, mc.winner.next, mc.best50.5y); labels read against the canvas state |
| `screens[1].canvas.right.params.sim` | simulation n() / sqrt(5) seed 13 | correct | figures recomputed (l12.*, mc.winner.next, mc.best50.5y); labels read against the canvas state |
| `screens[1].question` | Run both 1,000 times. Where does the bottom histogram centre? | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[1].widget.options[0].text` | KEY Near 0 | correct | recomputed from the item (l12.*, mc.winner.next, mc.best50.5y); S |
| `screens[1].widget.options[1].text` | option Near 0.5, half the winning Sharpe | correct | recomputed from the mistake its feedback line names (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[1].widget.options[1].why` | You expected the winner to keep half its edge. With pure noise it keeps none. | correct | read against the option or slip value it answers; S |
| `screens[1].widget.options[2].text` | option Near 1.0, the same as the top | correct | recomputed from the mistake its feedback line names (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[1].widget.options[2].why` | You assumed a winner stays a winner. Its 1.0 came from being picked as the best. | correct | read against the option or slip value it answers; S |
| `screens[1].widget.options[3].text` | option Below 0, as winners reverse | correct | recomputed from the mistake its feedback line names (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[1].widget.options[3].why` | Noise has no reason to reverse. The fresh 5 years centre on 0. | correct | read against the option or slip value it answers; S |
| `screens[1].hints[0].text` | Run both and compare where the bars pile up. | correct | method of the screen, consistent with its key; S |
| `screens[1].hints[1].text` | The top piles up near 1.0. Look at the bottom. | correct | method of the screen, consistent with its key; S |
| `screens[1].hints[2].text` | The bottom is a fresh draw of a no-skill Sharpe: mean 0. | correct | method of the screen, consistent with its key; S |
| `screens[1].feedback.correct` | The winner's future centres on 0. | correct | read against the option or slip value it answers; S |
| `screens[1].feedback.generic` | Not quite right. Look at where the bottom bars pile up. | correct | read against the option or slip value it answers; S |
| `screens[1].explain.text` | At the top the best of 50 averages about 1.0, from luck alone. At the bottom the same winners average 0: fres… | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[2].prose` | Here is the 3-month winner, £100 invested. The rule was chosen on the first 8 years: that period is **in samp… | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[2].canvas.state.caption` | 3-month rule: in-sample Sharpe 0.86, out-of-sample Sharpe −0.03 | correct | figures recomputed (l12.*, mc.winner.next, mc.best50.5y); labels read against the canvas state |
| `screens[2].question` | Which part of the curve is evidence about whether the rule has an edge? | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[2].widget.options[0].text` | KEY The out-of-sample part, after month 96 | correct | recomputed from the item (l12.*, mc.winner.next, mc.best50.5y); S |
| `screens[2].widget.options[1].text` | option The in-sample part, the shaded years | correct | recomputed from the mistake its feedback line names (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[2].widget.options[1].why` | That part chose the rule. It was picked because it looked good there, so it was bound to look good. | correct | read against the option or slip value it answers; S |
| `screens[2].widget.options[2].text` | option Both parts equally | correct | recomputed from the mistake its feedback line names (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[2].widget.options[2].why` | The in-sample part is the reason the rule was chosen. It cannot also be the test. | correct | read against the option or slip value it answers; S |
| `screens[2].widget.options[3].text` | option Neither part | correct | recomputed from the mistake its feedback line names (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[2].widget.options[3].why` | The out-of-sample years played no part in the choice, so they are a fair test, if a short one. | correct | read against the option or slip value it answers; S |
| `screens[2].hints[0].text` | Which years did the researcher look at when choosing the lookback? | correct | method of the screen, consistent with its key; S |
| `screens[2].hints[1].text` | The shaded years did the choosing. | correct | method of the screen, consistent with its key; S |
| `screens[2].hints[2].text` | Only data not used to choose can test the choice. | correct | method of the screen, consistent with its key; S |
| `screens[2].feedback.correct` | Only the out-of-sample years test the rule. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.generic` | Not quite right. Ask which years were used to pick the rule. | correct | read against the option or slip value it answers; S |
| `screens[2].feedback.byKey.ins` | That part chose the rule. It was picked because it looked good there, so it was bound to look good. | correct | read against the option or slip value it answers; S |
| `screens[2].explain.text` | Choosing the rule on the first 8 years used them up as evidence. Only the last 7 years test it, and there it … | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[3].prose` | By 2012, journals had published over 300 return factors. Suppose all 300 were noise. Each $t$ statistic is th… | imprecise | finding 8: Harvey, Liu and Zhu (2016) catalogue 316 factors from 313 papers, of which 250 were published in journals and 63 were working papers |
| `screens[3].canvas.params.functions` | curves 0.0455*x; 0.0027*x | correct | figures recomputed (l12.*, mc.winner.next, mc.best50.5y); labels read against the canvas state |
| `screens[3].canvas.state.vlines` | labels 300 factors | correct | figures recomputed (l12.*, mc.winner.next, mc.best50.5y); labels read against the canvas state |
| `screens[3].question` | How many of 300 noise factors would show $\|t\| > 2$? Give 2 decimal places. | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[3].widget.answer` | key 13.65 tol {"abs": 0.006} | correct | recomputed from the item (l12.*, mc.winner.next, mc.best50.5y); S |
| `screens[3].widget.accept` | 13.65: $300 \times 0.0455$, give or take 0.005. | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[3].widget.wrong[0]` | slip five: {"value": 15, "tol": {"abs": 0.01}} | correct | recomputed from the mistake its feedback line names (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[3].widget.wrong[1]` | slip one: {"value": 0.0455, "tol": {"abs": 0.0005}} | correct | recomputed from the mistake its feedback line names (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[3].hints[0].text` | Each noise factor passes with chance 0.0455. | correct | method of the screen, consistent with its key; S |
| `screens[3].hints[1].text` | Read the $\|t\| > 2$ line where it crosses 300 factors. | correct | method of the screen, consistent with its key; S |
| `screens[3].hints[2].text` | $300 \times 0.0455$. | correct | method of the screen, consistent with its key; S |
| `screens[3].feedback.correct` | About 14 noise factors would pass $\|t\| > 2$. | correct | read against the option or slip value it answers; S |
| `screens[3].feedback.generic` | Not quite right. Multiply the number of factors by the chance each passes. | correct | read against the option or slip value it answers; S |
| `screens[3].feedback.byKey.five` | You used 0.05. The two-sided chance of $\|t\| > 2$ is 0.0455, a little less. | correct | read against the option or slip value it answers; S |
| `screens[3].feedback.byKey.one` | That is one factor's chance. There were 300. | correct | read against the option or slip value it answers; S |
| `screens[3].explain.text` | $300 \times 0.0455 = 13.65$: about 14 published factors from noise alone at the usual bar. Far more than 300 … | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[4].prose` | Harvey, Liu and Zhu (2016) argued that a new factor should clear $t > 3$, not 2. For a noise factor, $P(\|Z\|… | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[4].canvas.params.functions` | curves 0.0455*x; 0.0027*x | correct | figures recomputed (l12.*, mc.winner.next, mc.best50.5y); labels read against the canvas state |
| `screens[4].canvas.state.vlines` | labels 300 factors | correct | figures recomputed (l12.*, mc.winner.next, mc.best50.5y); labels read against the canvas state |
| `screens[4].question` | How many of 300 noise factors would clear $\|t\| > 3$? Give 2 decimal places. | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[4].widget.answer` | key 0.81 tol {"abs": 0.006} | correct | recomputed from the item (l12.*, mc.winner.next, mc.best50.5y); S |
| `screens[4].widget.accept` | 0.81: $300 \times 0.0027$, give or take 0.005. | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[4].widget.wrong[0]` | slip two: {"value": 13.65, "tol": {"abs": 0.01}} | correct | recomputed from the mistake its feedback line names (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[4].widget.wrong[1]` | slip one: {"value": 0.0027, "tol": {"abs": 0.0002}} | correct | recomputed from the mistake its feedback line names (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[4].hints[0].text` | Same sum, new chance. | correct | method of the screen, consistent with its key; S |
| `screens[4].hints[1].text` | Read the $\|t\| > 3$ line where it crosses 300 factors. | correct | method of the screen, consistent with its key; S |
| `screens[4].hints[2].text` | $300 \times 0.0027$. | correct | method of the screen, consistent with its key; S |
| `screens[4].feedback.correct` | $300 \times 0.0027 = 0.81$. | correct | read against the option or slip value it answers; S |
| `screens[4].feedback.generic` | Not quite right. Multiply 300 by 0.0027. | correct | read against the option or slip value it answers; S |
| `screens[4].feedback.byKey.two` | That is the count at the old bar of 2. Use $P(\|Z\| > 3) = 0.0027$. | correct | read against the option or slip value it answers; S |
| `screens[4].feedback.byKey.one` | That is one factor's chance. | correct | read against the option or slip value it answers; S |
| `screens[4].explain.text` | $300 \times 0.0027 = 0.81$: under one false factor expected, down from 13.65. The bar of 3 is a multiple-test… | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[5].prose` | A researcher holds out 2020 to 2024 as a test set. Her first rule fails there. She tweaks it and re-tests on … | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[5].canvas.state.values` | drawn values {"a1": -0.35, "a2": 0.01, "a3": -0.22, "a4": -0.25, "a5": -1.17, "a6": 0.2, "a7": 0.34, "a8": 0.… | correct | figures recomputed (l12.*, mc.winner.next, mc.best50.5y); labels read against the canvas state |
| `screens[5].canvas.state.caption` | Twenty rules with no edge, seed 50 | correct | figures recomputed (l12.*, mc.winner.next, mc.best50.5y); labels read against the canvas state |
| `screens[5].question` | What is her test Sharpe of 1.11 now worth as evidence? | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[5].widget.options[0].text` | option Strong: it was measured on held-out data | correct | recomputed from the mistake its feedback line names (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[5].widget.options[0].why` | You trusted the label test set. After 20 looks it has become training data: 1.11 is the best of 20 tries on i… | correct | read against the option or slip value it answers; S |
| `screens[5].widget.options[1].text` | KEY Little: it is the best of 20 tries on the same data, so the test set is spent | correct | recomputed from the item (l12.*, mc.winner.next, mc.best50.5y); S |
| `screens[5].widget.options[2].text` | option Strong, once halved for safety | correct | recomputed from the mistake its feedback line names (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[5].widget.options[2].why` | No fixed haircut repairs this. She ran 20 tests, and the hold-out is no longer held out. | correct | read against the option or slip value it answers; S |
| `screens[5].widget.options[3].text` | option Nothing, since a test set is never valid | correct | recomputed from the mistake its feedback line names (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[5].widget.options[3].why` | A test set used once is valid. It is the 20 looks that spent it. | correct | read against the option or slip value it answers; S |
| `screens[5].hints[0].text` | How many times did the test set judge a rule? | correct | method of the screen, consistent with its key; S |
| `screens[5].hints[1].text` | Each bar is one look at the same five years. | correct | method of the screen, consistent with its key; S |
| `screens[5].hints[2].text` | The best of 20 noise tries on 5 years averages about $1.87 / \sqrt 5 = 0.84$. | correct | method of the screen, consistent with its key; S |
| `screens[5].feedback.correct` | Twenty looks turned the test set into a search. | correct | read against the option or slip value it answers; S |
| `screens[5].feedback.generic` | Not quite right. Count how many rules the test set has judged. | correct | read against the option or slip value it answers; S |
| `screens[5].feedback.byKey.held-out` | You trusted the label test set. After 20 looks it has become training data: 1.11 is the best of 20 tries on i… | correct | read against the option or slip value it answers; S |
| `screens[5].explain.text` | Each re-test was a new test on the same 5 years. The best of 20 noise tries averages a Sharpe of $1.87 / \sqr… | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[6].prose` | Other mistakes also feed a backtest information it would not have had. You met **survivorship bias** in *Surv… | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[6].question` | Match each backtest to its flaw. | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[6].widget.slots` | key [["snoop", ["t1"]], ["surv", ["t2"]], ["look", ["t3"]]] | correct | recomputed from the item (l12.*, mc.winner.next, mc.best50.5y); S |
| `screens[6].hints[0].text` | Ask what each backtest knew that a trader at the time could not. | correct | method of the screen, consistent with its key; S |
| `screens[6].hints[1].text` | Today's index members are the firms that survived. | correct | method of the screen, consistent with its key; S |
| `screens[6].hints[2].text` | The best of 50 is snooping, and today's members is survivorship. Trading on a close you could not yet see is … | correct | method of the screen, consistent with its key; S |
| `screens[6].feedback.correct` | Selection, survivors and the future: three ways to know too much. | correct | read against the option or slip value it answers; S |
| `screens[6].feedback.generic` | Not quite right. Ask what each backtest knew that a trader at the time could not. | correct | read against the option or slip value it answers; S |
| `screens[6].explain.text` | Reporting the best of 50 hides 49 tests: snooping. Today's members leave out the firms that failed: survivors… | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[7].prose` | Edge case. In 2014 an economist publishes a model that predicts a carry effect, with the exact rule and test … | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[7].question` | How many tests should the correction count? | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[7].widget.options[0].text` | KEY One: the rule and the test were fixed before the data | correct | recomputed from the item (l12.*, mc.winner.next, mc.best50.5y); S |
| `screens[7].widget.options[1].text` | option Every carry paper ever written | correct | recomputed from the mistake its feedback line names (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[7].widget.options[1].why` | Other people's tests on other data do not touch this one. This rule was fixed before any looking. | correct | read against the option or slip value it answers; S |
| `screens[7].widget.options[2].text` | option Assume 100, to be safe | correct | recomputed from the mistake its feedback line names (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[7].widget.options[2].why` | Counting tests that never happened throws away real evidence. | correct | read against the option or slip value it answers; S |
| `screens[7].widget.options[3].text` | option None, since a theory needs no test | correct | recomputed from the mistake its feedback line names (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[7].widget.options[3].why` | The theory still has to meet the data, in one test at the usual bar. | correct | read against the option or slip value it answers; S |
| `screens[7].hints[0].text` | How many rules were tried on 2015 to 2024 data? | correct | method of the screen, consistent with its key; S |
| `screens[7].hints[1].text` | The shaded tail is the chance a single no-effect test gives $t \ge 2.3$. | correct | method of the screen, consistent with its key; S |
| `screens[7].hints[2].text` | Fixed in advance and run once: $N = 1$. | correct | method of the screen, consistent with its key; S |
| `screens[7].feedback.correct` | One test, so $t = 2.3$ meets the plain bar. | correct | read against the option or slip value it answers; S |
| `screens[7].feedback.generic` | Not quite right. Count the rules that were run on the new data. | correct | read against the option or slip value it answers; S |
| `screens[7].explain.text` | The rule was fixed before the data existed, and run once: $N = 1$. So $t = 2.3$ meets the plain bar, with one… | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[8].prose` | An honest backtest makes the count of tests known and the final test clean. Each step closes one door to snoo… | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[8].question` | Put the protocol in order. | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[8].widget.answer` | key ["plan", "tune", "once", "report"] | correct | recomputed from the item (l12.*, mc.winner.next, mc.best50.5y); S |
| `screens[8].widget.lines[0].text` | Write down the hypothesis, the rule and the hold-out period, before seeing the data | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[8].widget.lines[1].text` | Tune any parameters on the training data only | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[8].widget.lines[2].text` | Run the final rule on the hold-out, once | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[8].widget.lines[3].text` | Report the result with the count of everything tried | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[8].hints[0].text` | What has to happen before anyone looks at the data? | correct | method of the screen, consistent with its key; S |
| `screens[8].hints[1].text` | The hold-out is used after all tuning is finished. | correct | method of the screen, consistent with its key; S |
| `screens[8].hints[2].text` | Plan, tune on training data, one run on the hold-out, then report. | correct | method of the screen, consistent with its key; S |
| `screens[8].feedback.correct` | Plan, tune, test once, report everything. | correct | read against the option or slip value it answers; S |
| `screens[8].feedback.generic` | Not quite right. Fix the plan first and touch the hold-out last. | correct | read against the option or slip value it answers; S |
| `screens[8].feedback.byKey.once` | The hold-out run must come after tuning, or tuning leaks into it. | correct | read against the option or slip value it answers; S |
| `screens[8].feedback.byKey.plan` | The plan comes first, before any data are seen. | correct | read against the option or slip value it answers; S |
| `screens[8].explain.text` | The plan fixes $N$ before the data can suggest anything. Tuning stays off the hold-out, and one run keeps it … | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[9].prose` | A momentum paper tries 50 lookback windows and reports the best: a Sharpe of 0.9 over 10 years, so $t = 0.9\s… | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[9].canvas.params.functions` | curves (sqrt(-2*ln(0.05/x)) - (2.515517 + 0.802853*sqrt(-2*ln(0.05/x)) + 0.010328*(-2*ln(0.05/x)))/(1 + 1.432… | correct | figures recomputed (l12.*, mc.winner.next, mc.best50.5y); labels read against the canvas state |
| `screens[9].canvas.state.points` | labels N = 50: 0.98 | correct | figures recomputed (l12.*, mc.winner.next, mc.best50.5y); labels read against the canvas state |
| `screens[9].canvas.state.hlines` | labels paper: 0.9 | correct | figures recomputed (l12.*, mc.winner.next, mc.best50.5y); labels read against the canvas state |
| `screens[9].question` | Does the reported window pass? | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[9].widget.options[0].text` | option Yes: 2.85 is far above 1.645 | correct | recomputed from the mistake its feedback line names (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[9].widget.options[0].why` | You used the bar for one test. The paper tried 50 windows. | correct | read against the option or slip value it answers; S |
| `screens[9].widget.options[1].text` | KEY No: 2.85 is below the bar of 3.09 | correct | recomputed from the item (l12.*, mc.winner.next, mc.best50.5y); S |
| `screens[9].widget.options[2].text` | option Yes: 2.85 is close enough to 3 | correct | recomputed from the mistake its feedback line names (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[9].widget.options[2].why` | Close is not past. The bar exists because the best of 50 often gets near it by luck. | correct | read against the option or slip value it answers; S |
| `screens[9].widget.options[3].text` | option No: a Sharpe of 0.9 can never be significant | correct | recomputed from the mistake its feedback line names (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[9].widget.options[3].why` | It can, with a long enough record: 0.9 over 12 years gives $t = 3.12$. | correct | read against the option or slip value it answers; S |
| `screens[9].hints[0].text` | Which bar applies to the best of 50? | correct | method of the screen, consistent with its key; S |
| `screens[9].hints[1].text` | The marked point is the bar for 50 windows over 10 years; the paper's 0.9 is the dashed line. | correct | method of the screen, consistent with its key; S |
| `screens[9].hints[2].text` | $3.09 / \sqrt{10} = 0.98$, above 0.9. | correct | method of the screen, consistent with its key; S |
| `screens[9].feedback.correct` | 2.85 is short of 3.09: the window does not pass. | correct | read against the option or slip value it answers; S |
| `screens[9].feedback.generic` | Not quite right. Compare $t = 2.85$ with the bar for the best of 50. | correct | read against the option or slip value it answers; S |
| `screens[9].feedback.byKey.one` | You used the bar for one test. The paper tried 50 windows. | correct | read against the option or slip value it answers; S |
| `screens[9].explain.text` | The best of 50 must clear $t = 3.09$, a Sharpe of $3.09/\sqrt{10} = 0.98$ over 10 years. At 0.9 the paper fal… | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[10].prose` | A preview of Stage 2. A machine-learning model is tuned over 200 hyperparameter settings, each scored on a va… | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[10].canvas.params.rows[0]` | Training, 2010 to 2017 / Fitting each model | correct | figures recomputed (l12.*, mc.winner.next, mc.best50.5y); labels read against the canvas state |
| `screens[10].canvas.params.rows[1]` | Validation, 2018 to 2020 / Choosing the best of 200 | correct | figures recomputed (l12.*, mc.winner.next, mc.best50.5y); labels read against the canvas state |
| `screens[10].canvas.params.rows[2]` | Test, 2021 to 2024 / Not yet touched | correct | figures recomputed (l12.*, mc.winner.next, mc.best50.5y); labels read against the canvas state |
| `screens[10].canvas.state.caption` | Three slices of the data | correct | figures recomputed (l12.*, mc.winner.next, mc.best50.5y); labels read against the canvas state |
| `screens[10].question` | What is the honest next step? | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[10].widget.options[0].text` | KEY Score the chosen model once on the untouched test years | correct | recomputed from the item (l12.*, mc.winner.next, mc.best50.5y); S |
| `screens[10].widget.options[1].text` | option Report 1.3 as the expected live Sharpe | correct | recomputed from the mistake its feedback line names (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[10].widget.options[1].why` | 1.3 is the best of 200 on the validation data, so it is biased upward like any best-of-many. | correct | read against the option or slip value it answers; S |
| `screens[10].widget.options[2].text` | option Refit on validation and test together, then score on both | correct | recomputed from the mistake its feedback line names (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[10].widget.options[2].why` | Scoring on data used for fitting is in-sample. Nothing would be left to test with. | correct | read against the option or slip value it answers; S |
| `screens[10].widget.options[3].text` | option Try 200 more settings to be sure | correct | recomputed from the mistake its feedback line names (l12.*, mc.winner.next, mc.best50.5y) |
| `screens[10].widget.options[3].why` | More tries only raise the maximum that luck can reach on the validation set. | correct | read against the option or slip value it answers; S |
| `screens[10].hints[0].text` | Which slice has played no part in the choice? | correct | method of the screen, consistent with its key; S |
| `screens[10].hints[1].text` | The validation slice chose the model, so it is spent. | correct | method of the screen, consistent with its key; S |
| `screens[10].hints[2].text` | Use the test years, once. | correct | method of the screen, consistent with its key; S |
| `screens[10].feedback.correct` | One clean run on the test years. | correct | read against the option or slip value it answers; S |
| `screens[10].feedback.generic` | Not quite right. Find the data that played no part in fitting or choosing. | correct | read against the option or slip value it answers; S |
| `screens[10].explain.text` | The validation set picked the best of 200, so 1.3 carries the same selection bias as a backtest search. The t… | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `summary.ideas[0]` | A rule chosen on some data looks good there by construction. Only data the choice never saw can test it. | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `summary.ideas[1]` | With hundreds of factors tried, $\|t\| > 2$ lets about 14 noise factors through per 300. That is why factor r… | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `summary.ideas[2]` | Specify first, tune on training data, test once on a hold-out, and report everything tried. A rule fixed befo… | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `summary.formula.name` | Expected false discoveries | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `summary.formula.tex` | E[\text{false}] = N \cdot P(\|Z\| > c) | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `summary.formula.note` | $P(\|Z\| > 2) = 0.0455$ and $P(\|Z\| > 3) = 0.0027$. | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `summary.trap` | Re-testing on the test set until it looks good turns the test set into training data. | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `quiz[0].prose` | You are handed a backtest with a strong Sharpe ratio. | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `quiz[0].question` | Select all that apply: which questions belong on a checklist for reading any backtest? | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `quiz[0].widget.options[0].text` | KEY How many variants were tried before this one? | correct | recomputed from the item (l12.*, mc.winner.next, mc.best50.5y); S |
| `quiz[0].widget.options[1].text` | KEY Was data held out, and looked at only once? | correct | recomputed from the item (l12.*, mc.winner.next, mc.best50.5y); S |
| `quiz[0].widget.options[2].text` | KEY Does the universe include firms that later failed? | correct | recomputed from the item (l12.*, mc.winner.next, mc.best50.5y); S |
| `quiz[0].widget.options[3].text` | KEY Was every signal built only from data available at the time? | correct | recomputed from the item (l12.*, mc.winner.next, mc.best50.5y); S |
| `quiz[0].widget.options[4].text` | option Is the in-sample Sharpe above 2? | correct | recomputed from the mistake its feedback line names (l12.*, mc.winner.next, mc.best50.5y) |
| `quiz[0].widget.options[4].why` | A high in-sample number is what snooping produces. It is not a check. | correct | read against the option or slip value it answers; S |
| `quiz[0].widget.options[5].text` | option Does the in-sample equity curve look smooth? | correct | recomputed from the mistake its feedback line names (l12.*, mc.winner.next, mc.best50.5y) |
| `quiz[0].widget.options[5].why` | A smooth curve in sample is easy to fit. It says nothing about the future. | correct | read against the option or slip value it answers; S |
| `quiz[0].feedback.correct` | Count the tries, check the hold-out, the survivors and the timing. | correct | read against the option or slip value it answers; S |
| `quiz[0].feedback.generic` | Not quite right. Keep the questions that expose snooping and its cousins. | correct | read against the option or slip value it answers; S |
| `quiz[0].explain.text` | The first four expose snooping, a spent hold-out, survivorship and look-ahead. The last two describe the resu… | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `quiz[1].prose` | A database holds 500 factor definitions, all of them noise. Use $P(\|Z\| > 3) = 0.0027$. | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `quiz[1].question` | How many are expected to clear $\|t\| > 3$? Give 2 decimal places. | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `quiz[1].widget.answer` | key 1.35 tol {"abs": 0.006} | correct | recomputed from the item (l12.*, mc.winner.next, mc.best50.5y); S |
| `quiz[1].widget.accept` | 1.35: $500 \times 0.0027$. | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `quiz[1].widget.wrong[0]` | slip two: {"value": 22.75, "tol": {"abs": 0.01}} | correct | recomputed from the mistake its feedback line names (l12.*, mc.winner.next, mc.best50.5y) |
| `quiz[1].widget.wrong[1]` | slip one: {"value": 0.0027, "tol": {"abs": 0.0002}} | correct | recomputed from the mistake its feedback line names (l12.*, mc.winner.next, mc.best50.5y) |
| `quiz[1].feedback.correct` | $500 \times 0.0027 = 1.35$. | correct | read against the option or slip value it answers; S |
| `quiz[1].feedback.generic` | Not quite right. Multiply 500 by 0.0027. | correct | read against the option or slip value it answers; S |
| `quiz[1].feedback.byKey.two` | That is the count at $\|t\| > 2$. Use 0.0027. | correct | read against the option or slip value it answers; S |
| `quiz[1].feedback.byKey.one` | That is one factor's chance. | correct | read against the option or slip value it answers; S |
| `quiz[1].explain.text` | $500 \times 0.0027 = 1.35$. Even the stricter bar lets about one noise factor through in 500. The more factor… | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `quiz[2].prose` | The 3-month lookback from the lesson had Sharpe 0.86 over 8 years, so $t = 0.86\sqrt 8 = 2.43$. It was the be… | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `quiz[2].question` | Does it pass the corrected bar? | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `quiz[2].widget.options[0].text` | KEY No: 2.43 is below 2.64 | correct | recomputed from the item (l12.*, mc.winner.next, mc.best50.5y); S |
| `quiz[2].widget.options[1].text` | option Yes: 2.43 is above 1.645 | correct | recomputed from the mistake its feedback line names (l12.*, mc.winner.next, mc.best50.5y) |
| `quiz[2].widget.options[1].why` | You used the one-test bar. It was the best of 12. | correct | read against the option or slip value it answers; S |
| `quiz[2].widget.options[2].text` | option Yes: 2.43 is above 2 | correct | recomputed from the mistake its feedback line names (l12.*, mc.winner.next, mc.best50.5y) |
| `quiz[2].widget.options[2].why` | You used the rough two-sided bar for one test. It was chosen from 12. | correct | read against the option or slip value it answers; S |
| `quiz[2].feedback.correct` | 2.43 falls short of 2.64, and the market had no momentum. | correct | read against the option or slip value it answers; S |
| `quiz[2].feedback.generic` | Not quite right. Compare 2.43 with the bar for the best of 12. | correct | read against the option or slip value it answers; S |
| `quiz[2].explain.text` | Against one test, 2.43 would look strong, with one-sided $p = 0.008$. As the best of 12, it must clear 2.64, … | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `quiz[3].prose` | Four strategies each show $t = 2.4$ on 10 years of data. | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `quiz[3].question` | Which one needs no snooping penalty? | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |
| `quiz[3].widget.options[0].text` | KEY A rule set out in a 2014 paper, run once on 2015 to 2024 | correct | recomputed from the item (l12.*, mc.winner.next, mc.best50.5y); S |
| `quiz[3].widget.options[1].text` | option A rule whose threshold was tuned on 2015 to 2024 | correct | recomputed from the mistake its feedback line names (l12.*, mc.winner.next, mc.best50.5y) |
| `quiz[3].widget.options[1].why` | Tuning on the same years makes them in-sample. The tuning was a search. | correct | read against the option or slip value it answers; S |
| `quiz[3].widget.options[2].text` | option The best of 8 rules run on 2015 to 2024 | correct | recomputed from the mistake its feedback line names (l12.*, mc.winner.next, mc.best50.5y) |
| `quiz[3].widget.options[2].why` | That is a family of 8. The best must clear a higher bar. | correct | read against the option or slip value it answers; S |
| `quiz[3].widget.options[3].text` | option A rule tested on today's index members over 2015 to 2024 | correct | recomputed from the mistake its feedback line names (l12.*, mc.winner.next, mc.best50.5y) |
| `quiz[3].widget.options[3].why` | No snooping, perhaps, but survivorship bias inflates the result. | correct | read against the option or slip value it answers; S |
| `quiz[3].feedback.correct` | Fixed in advance and run once: $N = 1$. | correct | read against the option or slip value it answers; S |
| `quiz[3].feedback.generic` | Not quite right. Find the rule that was fixed before the data were seen. | correct | read against the option or slip value it answers; S |
| `quiz[3].explain.text` | Only the 2014 rule was fixed before the data and run once, so $N = 1$. The tuned rule and the best of 8 are s… | correct | S; figures recomputed (l12.*, mc.winner.next, mc.best50.5y) |

## review-3 (97 rows)

S = level 3 sources (Lehmann and Romano 9.1; Benjamini and Hochberg 1995; Harvey, Liu and Zhu 2016).

| JSON path | claim | verdict | basis |
|---|---|---|---|
| `items[0].prose` | A quant scans 30 independent signals on noise, each tested at $\alpha = 0.05$. | correct | S; figures recomputed (r3.*) |
| `items[0].question` | What is the chance at least one looks significant? Give 3 decimal places. | correct | S; figures recomputed (r3.*) |
| `items[0].widget.answer` | key 0.785 tol {"abs": 0.001} | correct | recomputed from the item (r3.*); S |
| `items[0].widget.accept` | 0.785, from $1 - 0.95^{30}$, give or take 0.001. | correct | S; figures recomputed (r3.*) |
| `items[0].widget.wrong[0]` | slip added: {"value": 1.5, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (r3.*) |
| `items[0].widget.wrong[1]` | slip none: {"value": 0.215, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (r3.*) |
| `items[0].widget.wrong[2]` | slip alpha: {"value": 0.05, "tol": {"abs": 0.0005}} | correct | recomputed from the mistake its feedback line names (r3.*) |
| `items[0].feedback.correct` | $1 - 0.95^{30} = 0.785$. | correct | read against the option or slip value it answers; S |
| `items[0].feedback.generic` | Not quite right. Take 1 minus the chance that all 30 stay quiet. | correct | read against the option or slip value it answers; S |
| `items[0].feedback.byKey.added` | You added 30 chances of 0.05 and got more than 1. A chance cannot exceed 1: use the complement. | correct | read against the option or slip value it answers; S |
| `items[0].feedback.byKey.none` | That is the chance all 30 stay quiet. | correct | read against the option or slip value it answers; S |
| `items[0].feedback.byKey.alpha` | That is one signal's chance. | correct | read against the option or slip value it answers; S |
| `items[0].explain.text` | All 30 quiet has chance $0.95^{30} = 0.215$. So at least one false alarm has chance 0.785. Nearly four scans … | correct | S; figures recomputed (r3.*) |
| `items[1].prose` | Six signals give sorted $p$-values 0.001, 0.009, 0.020, 0.030, 0.12 and 0.40. Use BH with $\alpha = 0.05$. | correct | S; figures recomputed (r3.*) |
| `items[1].question` | How many signals does BH reject? | correct | S; figures recomputed (r3.*) |
| `items[1].widget.answer` | key 4 tol {"abs": 0} | correct | recomputed from the item (r3.*); S |
| `items[1].widget.accept` | 4 exactly: rank 4 has $0.030 \le 4 \times 0.05 / 6 = 0.0333$. | correct | S; figures recomputed (r3.*) |
| `items[1].widget.wrong[0]` | slip bonf: {"value": 1, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (r3.*) |
| `items[1].widget.wrong[1]` | slip five: {"value": 5, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (r3.*) |
| `items[1].widget.wrong[2]` | slip three: {"value": 3, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (r3.*) |
| `items[1].feedback.correct` | Four: ranks 1 to 4 sit under their bars. | correct | read against the option or slip value it answers; S |
| `items[1].feedback.generic` | Not quite right. Compare $p_{(k)}$ with $k \times 0.05 / 6$ and keep up to the largest rank that passes. | correct | read against the option or slip value it answers; S |
| `items[1].feedback.byKey.bonf` | That is Bonferroni, $p \le 0.0083$. BH gives later ranks higher bars. | correct | read against the option or slip value it answers; S |
| `items[1].feedback.byKey.five` | Rank 5 has $p = 0.12$, far above its bar of 0.0417. | correct | read against the option or slip value it answers; S |
| `items[1].feedback.byKey.three` | Rank 4 passes too: $0.030 \le 0.0333$. | correct | read against the option or slip value it answers; S |
| `items[1].explain.text` | The bars are 0.0083, 0.0167, 0.025, 0.0333, 0.0417 and 0.05. Ranks 1 to 4 sit under theirs, rank 5 does not. … | correct | S; figures recomputed (r3.*) |
| `items[2].prose` | A strategy has an annualised Sharpe ratio of 0.7 over 16 years. | correct | S; figures recomputed (r3.*) |
| `items[2].question` | What is its $t$ statistic? | correct | S; figures recomputed (r3.*) |
| `items[2].widget.answer` | key 2.8 tol {"abs": 0.001} | correct | recomputed from the item (r3.*); S |
| `items[2].widget.accept` | 2.8 exactly: $0.7 \times \sqrt{16}$. | correct | S; figures recomputed (r3.*) |
| `items[2].widget.wrong[0]` | slip times: {"value": 11.2, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (r3.*) |
| `items[2].widget.wrong[1]` | slip divide: {"value": 0.175, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (r3.*) |
| `items[2].feedback.correct` | $t = 0.7 \times 4 = 2.8$. | correct | read against the option or slip value it answers; S |
| `items[2].feedback.generic` | Not quite right. Use $t = \mathrm{SR}\sqrt T$. | correct | read against the option or slip value it answers; S |
| `items[2].feedback.byKey.times` | You multiplied by $T$. Multiply by $\sqrt{16} = 4$. | correct | read against the option or slip value it answers; S |
| `items[2].feedback.byKey.divide` | You divided by $\sqrt T$. Multiply by it. | correct | read against the option or slip value it answers; S |
| `items[2].explain.text` | The standard error is $1/\sqrt{16} = 0.25$, so $t = 0.7 / 0.25 = 2.8$. As one strategy fixed in advance, that… | correct | S; figures recomputed (r3.*) |
| `items[3].prose` | A backtest ranks stocks on annual earnings from the day each financial year ends. In reality the reports come… | correct | S; figures recomputed (r3.*) |
| `items[3].question` | Which flaw is this? | correct | S; figures recomputed (r3.*) |
| `items[3].widget.options[0].text` | KEY Look-ahead bias | correct | recomputed from the item (r3.*); S |
| `items[3].widget.options[1].text` | option Survivorship bias | correct | recomputed from the mistake its feedback line names (r3.*) |
| `items[3].widget.options[1].why` | Survivorship drops firms that failed. Here every firm is in; the problem is when the data were known. | correct | read against the option or slip value it answers; S |
| `items[3].widget.options[2].text` | option Data snooping | correct | recomputed from the mistake its feedback line names (r3.*) |
| `items[3].widget.options[2].why` | Nothing was chosen from many tries. The flaw is using numbers before they were published. | correct | read against the option or slip value it answers; S |
| `items[3].widget.options[3].text` | option No flaw: the earnings are real numbers | correct | recomputed from the mistake its feedback line names (r3.*) |
| `items[3].widget.options[3].why` | They are real, but a trader could not have seen them on that day. | correct | read against the option or slip value it answers; S |
| `items[3].feedback.correct` | Using earnings two months before they were public is look-ahead. | correct | read against the option or slip value it answers; S |
| `items[3].feedback.generic` | Not quite right. Ask when a trader could first have seen the numbers. | correct | read against the option or slip value it answers; S |
| `items[3].explain.text` | The backtest trades on numbers that were published two months later. That is look-ahead bias, a cousin of sno… | correct | S; figures recomputed (r3.*) |
| `items[4].prose` | A screen runs 200 tests at $\alpha = 0.01$. Every null is true. | correct | S; figures recomputed (r3.*) |
| `items[4].question` | How many false discoveries does it expect? | correct | S; figures recomputed (r3.*) |
| `items[4].widget.answer` | key 2 tol {"abs": 0.0001} | correct | recomputed from the item (r3.*); S |
| `items[4].widget.accept` | 2: $N\alpha = 200 \times 0.01$. | correct | S; figures recomputed (r3.*) |
| `items[4].widget.wrong[0]` | slip five: {"value": 10, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (r3.*) |
| `items[4].widget.wrong[1]` | slip one: {"value": 1, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (r3.*) |
| `items[4].feedback.correct` | $200 \times 0.01 = 2$. | correct | read against the option or slip value it answers; S |
| `items[4].feedback.generic` | Not quite right. Multiply the number of tests by $\alpha$. | correct | read against the option or slip value it answers; S |
| `items[4].feedback.byKey.five` | That uses 0.05. This screen tests at 0.01. | correct | read against the option or slip value it answers; S |
| `items[4].feedback.byKey.one` | Each test adds 0.01 to the expected count: 200 of them add 2. | correct | read against the option or slip value it answers; S |
| `items[4].explain.text` | Each true null is rejected with chance 0.01, and expectations add. So 200 tests expect $200 \times 0.01 = 2$ … | correct | S; figures recomputed (r3.*) |
| `items[5].prose` | Two desks. A fund will trade every signal it accepts, and one false signal is costly. A research team builds … | correct | S; figures recomputed (r3.*) |
| `items[5].question` | Which control suits each? | correct | S; figures recomputed (r3.*) |
| `items[5].widget.options[0].text` | KEY FWER (Bonferroni) for the fund, FDR (BH) for the shortlist | correct | recomputed from the item (r3.*); S |
| `items[5].widget.options[1].text` | option FDR (BH) for the fund, FWER (Bonferroni) for the shortlist | correct | recomputed from the mistake its feedback line names (r3.*) |
| `items[5].widget.options[1].why` | You swapped them. The fund cannot afford even one false signal, which is the FWER's guarantee. | correct | read against the option or slip value it answers; S |
| `items[5].widget.options[2].text` | option BH for both, since it finds more | correct | recomputed from the mistake its feedback line names (r3.*) |
| `items[5].widget.options[2].why` | BH finds more by allowing a share of false ones. The fund wants to avoid even one. | correct | read against the option or slip value it answers; S |
| `items[5].widget.options[3].text` | option No correction for either | correct | recomputed from the mistake its feedback line names (r3.*) |
| `items[5].widget.options[3].why` | Without a correction both desks would act on many noise signals. | correct | read against the option or slip value it answers; S |
| `items[5].feedback.correct` | One costly error calls for the FWER; a tolerable share calls for the FDR. | correct | read against the option or slip value it answers; S |
| `items[5].feedback.generic` | Not quite right. Match each desk's tolerance for false signals to a method. | correct | read against the option or slip value it answers; S |
| `items[5].explain.text` | The fund cares about the chance of any false signal: that is the FWER, held by Bonferroni. The shortlist can … | correct | S; figures recomputed (r3.*) |
| `items[6].prose` | A manager tried 20 strategies over 4 years and shows the best. The one-sided Bonferroni bar on $t$ is $z_{1 -… | correct | S; figures recomputed (r3.*) |
| `items[6].question` | What Sharpe ratio must the best clear? Give 2 decimal places. | correct | S; figures recomputed (r3.*) |
| `items[6].widget.answer` | key 1.4 tol {"abs": 0.01} | correct | recomputed from the item (r3.*); S |
| `items[6].widget.accept` | 1.40: $2.81 / \sqrt 4$, give or take 0.01. | correct | S; figures recomputed (r3.*) |
| `items[6].widget.wrong[0]` | slip t: {"value": 2.81, "tol": {"abs": 0.01}} | correct | recomputed from the mistake its feedback line names (r3.*) |
| `items[6].widget.wrong[1]` | slip one: {"value": 0.82, "tol": {"abs": 0.01}} | correct | recomputed from the mistake its feedback line names (r3.*) |
| `items[6].widget.wrong[2]` | slip T: {"value": 0.7, "tol": {"abs": 0.01}} | correct | recomputed from the mistake its feedback line names (r3.*) |
| `items[6].feedback.correct` | $2.81 / 2 = 1.40$. | correct | read against the option or slip value it answers; S |
| `items[6].feedback.generic` | Not quite right. Divide the bar on $t$ by $\sqrt T$. | correct | read against the option or slip value it answers; S |
| `items[6].feedback.byKey.t` | That is the bar on $t$. Divide by $\sqrt 4 = 2$ for a Sharpe. | correct | read against the option or slip value it answers; S |
| `items[6].feedback.byKey.one` | That is the one-test bar, $1.645 / 2$. She tried 20. | correct | read against the option or slip value it answers; S |
| `items[6].feedback.byKey.T` | You divided by $T = 4$. Divide by $\sqrt T = 2$. | correct | read against the option or slip value it answers; S |
| `items[6].explain.text` | A Sharpe of SR over 4 years has $t = 2\,\mathrm{SR}$. Clearing $t = 2.81$ needs $\mathrm{SR} \ge 1.40$. With … | correct | S; figures recomputed (r3.*) |
| `items[7].prose` | A team reports a new factor with $t = 2.6$. It was the best of 400 definitions they tried. | correct | S; figures recomputed (r3.*) |
| `items[7].question` | How should you read it? | correct | S; figures recomputed (r3.*) |
| `items[7].widget.options[0].text` | KEY Not convincing: it misses the $t > 3$ bar, and 400 tries ask for more | correct | recomputed from the item (r3.*); S |
| `items[7].widget.options[1].text` | option Convincing: $t = 2.6$ clears 2 | correct | recomputed from the mistake its feedback line names (r3.*) |
| `items[7].widget.options[1].why` | You used the one-test bar. With 400 tries, about 18 noise factors would clear 2. | correct | read against the option or slip value it answers; S |
| `items[7].widget.options[2].text` | option Convincing: $p = 0.009$ is below 0.05 | correct | recomputed from the mistake its feedback line names (r3.*) |
| `items[7].widget.options[2].why` | That $p$ is for one test. Bonferroni over 400 makes it $400 \times 0.009 = 3.7$, capped at 1. | wrong | finding 3: printed arithmetic false at its printed precision (script F3.r3.i7) |
| `items[7].widget.options[3].text` | option Worthless: factors cannot be tested | correct | recomputed from the mistake its feedback line names (r3.*) |
| `items[7].widget.options[3].why` | They can. This one needs a bar fit for 400 tries, above 3. | correct | read against the option or slip value it answers; S |
| `items[7].feedback.correct` | The best of 400 at $t = 2.6$ is what noise produces. | correct | read against the option or slip value it answers; S |
| `items[7].feedback.generic` | Not quite right. Ask how many factors could pass by luck at this bar. | correct | read against the option or slip value it answers; S |
| `items[7].explain.text` | Among 400 noise factors, about $400 \times 0.0455 = 18$ show $\|t\| > 2$, and about $400 \times 0.0093 = 3.7$… | correct | S; figures recomputed (r3.*) |

## homework-3 (117 rows)

S = level 3 sources (Lehmann and Romano 9.1; Benjamini and Hochberg 1995; Markov inequality).

| JSON path | claim | verdict | basis |
|---|---|---|---|
| `items[0].prose` | A screen runs 100 independent tests with a family-wise target of 0.05. | correct | S; figures recomputed (h3.*, mc.bh.*) |
| `items[0].question` | What is the Šidák threshold $1 - 0.95^{1/100}$? Give 6 decimal places. | correct | S; figures recomputed (h3.*, mc.bh.*) |
| `items[0].widget.answer` | key 0.000513 tol {"abs": 5e-07} | correct | recomputed from the item (h3.*, mc.bh.*); S |
| `items[0].widget.accept` | 0.000513, give or take 0.0000005. | correct | S; figures recomputed (h3.*, mc.bh.*) |
| `items[0].widget.wrong[0]` | slip bonf: {"value": 0.0005, "tol": {"abs": 2e-07}} | correct | recomputed from the mistake its feedback line names (h3.*, mc.bh.*) |
| `items[0].widget.wrong[1]` | slip pow: {"value": 0.00592, "tol": {"abs": 2e-06}} | correct | recomputed from the mistake its feedback line names (h3.*, mc.bh.*) |
| `items[0].feedback.correct` | $1 - 0.95^{0.01} = 0.000513$. | correct | read against the option or slip value it answers; S |
| `items[0].feedback.generic` | Not quite right. Raise 0.95 to the power 0.01, then subtract from 1. | correct | read against the option or slip value it answers; S |
| `items[0].feedback.byKey.bonf` | That is Bonferroni, $0.05 / 100$. Šidák is slightly larger. | correct | read against the option or slip value it answers; S |
| `items[0].feedback.byKey.pow` | That is $0.95^{100}$. Use the power $1/100$, then subtract from 1. | correct | read against the option or slip value it answers; S |
| `items[0].explain.text` | $0.95^{0.01} = e^{0.01 \ln 0.95} = 0.999487$, so the threshold is 0.000513. Šidák's bar is 2.6% larger than B… | correct | S; figures recomputed (h3.*, mc.bh.*) |
| `items[1].prose` | A second proof that Bonferroni works. Let $V$ count the false rejections among $N$ true nulls, each tested at… | correct | S; figures recomputed (h3.*, mc.bh.*) |
| `items[1].question` | Put the lines of the proof in order. | correct | S; figures recomputed (h3.*, mc.bh.*) |
| `items[1].widget.answer` | key ["ind", "each", "lin", "markov", "end"] | correct | recomputed from the item (h3.*, mc.bh.*); S |
| `items[1].widget.lines[0].text` | Write $V = I_1 + \dots + I_N$, where $I_i = 1$ if true null $i$ is rejected and 0 if not | correct | S; figures recomputed (h3.*, mc.bh.*) |
| `items[1].widget.lines[1].text` | $E[I_i] = P(I_i = 1) = \alpha / N$, since each test runs at $\alpha / N$ | correct | S; figures recomputed (h3.*, mc.bh.*) |
| `items[1].widget.lines[2].text` | $E[V] = N \cdot \alpha / N = \alpha$, by linearity of expectation | correct | S; figures recomputed (h3.*, mc.bh.*) |
| `items[1].widget.lines[3].text` | $P(V \ge 1) \le E[V]$, since $V \ge 1$ on that event and $V \ge 0$ always | correct | S; figures recomputed (h3.*, mc.bh.*) |
| `items[1].widget.lines[4].text` | So $\text{FWER} = P(V \ge 1) \le \alpha$, with no independence assumed | correct | S; figures recomputed (h3.*, mc.bh.*) |
| `items[1].feedback.correct` | Indicators, linearity, then Markov's inequality. | correct | read against the option or slip value it answers; S |
| `items[1].feedback.generic` | Not quite right. Define the count first, find its mean, then bound the chance it is at least 1. | correct | read against the option or slip value it answers; S |
| `items[1].feedback.byKey.lin` | Linearity needs each $E[I_i]$ first. | correct | read against the option or slip value it answers; S |
| `items[1].feedback.byKey.markov` | The bound uses $E[V]$, so find $E[V]$ first. | correct | read against the option or slip value it answers; S |
| `items[1].explain.text` | Counting with indicators makes $E[V] = \alpha$ by linearity, which needs no independence. Markov's inequality… | correct | S; figures recomputed (h3.*, mc.bh.*) |
| `items[2].prose` | Ten signals give sorted $p$-values 0.0008, 0.009, 0.0165, 0.019, 0.022, 0.08, 0.2, 0.35, 0.6 and 0.9. Use BH … | correct | S; figures recomputed (h3.*, mc.bh.*) |
| `items[2].question` | How many signals does BH reject? | correct | S; figures recomputed (h3.*, mc.bh.*) |
| `items[2].widget.answer` | key 5 tol {"abs": 0} | correct | recomputed from the item (h3.*, mc.bh.*); S |
| `items[2].widget.accept` | 5 exactly: rank 5 has $0.022 \le 0.025$, and no later rank passes. | correct | S; figures recomputed (h3.*, mc.bh.*) |
| `items[2].widget.wrong[0]` | slip stop: {"value": 2, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (h3.*, mc.bh.*) |
| `items[2].widget.wrong[1]` | slip bonf: {"value": 1, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (h3.*, mc.bh.*) |
| `items[2].widget.wrong[2]` | slip four: {"value": 4, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (h3.*, mc.bh.*) |
| `items[2].widget.wrong[3]` | slip six: {"value": 6, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (h3.*, mc.bh.*) |
| `items[2].feedback.correct` | Five: rank 5 is the largest rank under its bar. | correct | read against the option or slip value it answers; S |
| `items[2].feedback.generic` | Not quite right. The bar for rank $k$ is $0.005k$. Find the largest rank under its bar. | correct | read against the option or slip value it answers; S |
| `items[2].feedback.byKey.stop` | You stopped at rank 3, the first above its bar (0.0165 against 0.015). Ranks 4 and 5 pass their bars, so BH r… | correct | read against the option or slip value it answers; S |
| `items[2].feedback.byKey.bonf` | That is Bonferroni, $p \le 0.005$. | correct | read against the option or slip value it answers; S |
| `items[2].feedback.byKey.four` | Rank 5 passes too: $0.022 \le 0.025$. | correct | read against the option or slip value it answers; S |
| `items[2].feedback.byKey.six` | Rank 6 has $p = 0.08$, above 0.03. | correct | read against the option or slip value it answers; S |
| `items[2].explain.text` | The bars are $0.005k$: 0.005, 0.010, 0.015, 0.020, 0.025, 0.030, and so on. Rank 3 misses (0.0165 against 0.0… | correct | S; figures recomputed (h3.*, mc.bh.*) |
| `items[3].prose` | A strategy is the best of 100 tried. The one-sided Bonferroni bar on $t$ is $z_{1 - 0.05/100} = 3.29$. Suppos… | correct | S; figures recomputed (h3.*, mc.bh.*) |
| `items[3].question` | How many years of record does it need to clear the bar? Give 1 decimal place. | correct | S; figures recomputed (h3.*, mc.bh.*) |
| `items[3].widget.answer` | key 10.8 tol {"abs": 0.1} | correct | recomputed from the item (h3.*, mc.bh.*); S |
| `items[3].widget.accept` | 10.8: $(3.29 / 1.0)^2 = 10.83$, give or take 0.1. | wrong | finding 3: printed arithmetic false at its printed precision (script F3.h3.i3) |
| `items[3].widget.wrong[0]` | slip nosq: {"value": 3.29, "tol": {"abs": 0.02}} | correct | recomputed from the mistake its feedback line names (h3.*, mc.bh.*) |
| `items[3].widget.wrong[1]` | slip one: {"value": 2.7, "tol": {"abs": 0.05}} | correct | recomputed from the mistake its feedback line names (h3.*, mc.bh.*) |
| `items[3].feedback.correct` | About 10.8 years. | correct | read against the option or slip value it answers; S |
| `items[3].feedback.generic` | Not quite right. Solve $1.0\sqrt T = 3.29$ for $T$. | correct | read against the option or slip value it answers; S |
| `items[3].feedback.byKey.nosq` | That is $\sqrt T$. Square it. | correct | read against the option or slip value it answers; S |
| `items[3].feedback.byKey.one` | That uses the one-test bar, 1.645. It was the best of 100. | correct | read against the option or slip value it answers; S |
| `items[3].explain.text` | $t = 1.0\sqrt T$ must reach 3.29, so $T = 3.29^2 = 10.8$ years. A single pre-set strategy would need only $1.… | correct | S; figures recomputed (h3.*, mc.bh.*) |
| `items[4].prose` | An analyst makes five yes-or-no choices after looking at the data, then reports the one analysis that worked. | correct | S; figures recomputed (h3.*, mc.bh.*) |
| `items[4].question` | Treat the 32 possible analyses as independent tests at 5%. What is the chance of at least one false pass? Giv… | correct | S; figures recomputed (h3.*, mc.bh.*) |
| `items[4].widget.answer` | key 0.806 tol {"abs": 0.001} | correct | recomputed from the item (h3.*, mc.bh.*); S |
| `items[4].widget.accept` | 0.806, from $1 - 0.95^{32}$, give or take 0.001. | correct | S; figures recomputed (h3.*, mc.bh.*) |
| `items[4].widget.wrong[0]` | slip five: {"value": 0.226, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (h3.*, mc.bh.*) |
| `items[4].widget.wrong[1]` | slip alpha: {"value": 0.05, "tol": {"abs": 0.0005}} | correct | recomputed from the mistake its feedback line names (h3.*, mc.bh.*) |
| `items[4].widget.wrong[2]` | slip count: {"value": 1.6, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (h3.*, mc.bh.*) |
| `items[4].feedback.correct` | $2^5 = 32$ paths, and $1 - 0.95^{32} = 0.806$. | correct | read against the option or slip value it answers; S |
| `items[4].feedback.generic` | Not quite right. Count the paths, $2^5$, then use $1 - 0.95^N$. | correct | read against the option or slip value it answers; S |
| `items[4].feedback.byKey.five` | You used $N = 5$, the number of choices. Five two-way choices give $2^5 = 32$ paths. | correct | read against the option or slip value it answers; S |
| `items[4].feedback.byKey.alpha` | That is one test's chance. | correct | read against the option or slip value it answers; S |
| `items[4].feedback.byKey.count` | That is the expected number of passes, $32 \times 0.05$. | correct | read against the option or slip value it answers; S |
| `items[4].explain.text` | Five two-way choices give $2^5 = 32$ analyses. As independent tests they would give $1 - 0.95^{32} = 0.806$. … | correct | S; figures recomputed (h3.*, mc.bh.*) |
| `items[5].prose` | BH can be reported as **adjusted $p$-values**. Reject hypothesis $i$ at level $q$ exactly when its adjusted v… | correct | S; figures recomputed (h3.*, mc.bh.*) |
| `items[5].question` | Write `bh_adjusted(pvals)` returning the adjusted values in the original order. | correct | S; figures recomputed (h3.*, mc.bh.*) |
| `items[5].widget.solution` | model solution: bh_adjusted(pvals): | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `items[5].widget.starter` | starter leaves the body open and fails the tests | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `items[5].widget.tests[0]` | [round(v, 6) for v in bh_adjusted([0.004, 0.012, 0.016, 0.041, 0.1, 0.22, 0.48, 0.73])] -> [0.032, 0.042667, … | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `items[5].widget.tests[1]` | [round(v, 6) for v in bh_adjusted([0.48, 0.016, 0.73, 0.004, 0.22, 0.041, 0.012, 0.1])] -> [0.548571, 0.04266… | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `items[5].widget.tests[2]` | [round(v, 6) for v in bh_adjusted([0.003, 0.014, 0.017, 0.3])] -> [0.012, 0.022667, 0.022667, 0.3] (equal) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `items[5].widget.tests[3]` | [round(v, 6) for v in bh_adjusted([0.04])] -> [0.04] (equal) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `items[5].widget.tests[4]` | [round(v, 6) for v in bh_adjusted([0.5, 0.5, 0.5])] -> [0.5, 0.5, 0.5] (equal) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `items[5].widget.tests[5]` | [round(v, 6) for v in bh_adjusted([0.01, 0.02, 0.03, 0.04, 0.05])] -> [0.05, 0.05, 0.05, 0.05, 0.05] (equal) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `items[5].widget.tests[6]` | [round(v, 6) for v in bh_adjusted([0.9, 0.95, 0.99, 0.2])] -> [0.99, 0.99, 0.99, 0.8] (equal) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `items[5].widget.tests[7]` | [round(v, 6) for v in bh_adjusted([0.0001, 0.2, 0.0003, 0.6, 0.0002])] -> [0.0005, 0.25, 0.0005, 0.6, 0.0005]… | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `items[5].widget.tests[8]` | bh_adjusted([0.3, 0.1]) is not None and len(bh_adjusted([0.3, 0.1])) -> 2 (equal) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `items[5].widget.tests[9]` | sum(1 for v in bh_adjusted([0.004, 0.012, 0.016, 0.041, 0.10, 0.22, 0.48, 0.73]) if v <= 0.05) -> 3 (equal) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `items[5].widget.examples[0]` | [round(v, 6) for v in bh_adjusted([0.004, 0.012, 0.016, 0.041])] -> [0.016, 0.021333, 0.021333, 0.041] (equal) | correct | grade-all --code under Pyodide 0.27.7; my wrong programs first fail the test named |
| `items[5].widget.how` | Check runs 10 hidden tests. Eight compare your list, rounded to 6 decimal places, with the reference. They in… | imprecise | finding 10: the running minimum over j >= k includes n p_(n)/n = p_(n) <= 1, so the cap never binds (script h3.i5.cap.never.binds; a no-cap program passes all 10 tests) |
| `items[5].feedback.correct` | Adjusted values agree with BH at every level $q$. | correct | read against the option or slip value it answers; S |
| `items[5].feedback.generic` | Not quite right. Work from the largest rank down, keeping a running minimum of $n\,p_{(j)}/j$. | correct | read against the option or slip value it answers; S |
| `items[5].explain.text` | Walking from the largest rank down keeps the running minimum over $j \ge k$ in one pass. The cap at 1 keeps t… | imprecise | finding 10: the running minimum over j >= k includes n p_(n)/n = p_(n) <= 1, so the cap never binds (script h3.i5.cap.never.binds; a no-cap program passes all 10 tests) |
| `items[6].prose` | A screen of 1,000 signals uses BH with $q = 0.10$ and rejects 40 of them. | correct | S; figures recomputed (h3.*, mc.bh.*) |
| `items[6].question` | On average, at most how many of the 40 are false discoveries? | imprecise | finding 6: BH bounds E[V/R] over repeated screens, not the false count of one screen with R rejections (Benjamini and Hochberg 1995, Theorem 1; script NOTE F6); the lesson itself says so at l10 screens[5] |
| `items[6].widget.answer` | key 4 tol {"abs": 0.0001} | correct | recomputed from the item (h3.*, mc.bh.*); S |
| `items[6].widget.accept` | 4: $0.10 \times 40$. | imprecise | finding 6: BH bounds E[V/R] over repeated screens, not the false count of one screen with R rejections (Benjamini and Hochberg 1995, Theorem 1; script NOTE F6); the lesson itself says so at l10 screens[5] |
| `items[6].widget.wrong[0]` | slip total: {"value": 100, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (h3.*, mc.bh.*) |
| `items[6].widget.wrong[1]` | slip fwer: {"value": 0.1, "tol": {"abs": 0.001}} | correct | recomputed from the mistake its feedback line names (h3.*, mc.bh.*) |
| `items[6].feedback.correct` | At most $0.10 \times 40 = 4$ on average. | imprecise | finding 6: BH bounds E[V/R] over repeated screens, not the false count of one screen with R rejections (Benjamini and Hochberg 1995, Theorem 1; script NOTE F6); the lesson itself says so at l10 screens[5] |
| `items[6].feedback.generic` | Not quite right. The FDR is a share of the rejections. | correct | read against the option or slip value it answers; S |
| `items[6].feedback.byKey.total` | That is 10% of all 1,000 signals. The FDR is a share of the 40 rejected. | correct | read against the option or slip value it answers; S |
| `items[6].feedback.byKey.fwer` | That is the level itself, a share. Turn it into a count of the 40. | correct | read against the option or slip value it answers; S |
| `items[6].explain.text` | BH at $q = 0.10$ bounds the expected share of false discoveries among its rejections by 10%. With 40 rejectio… | imprecise | finding 6: BH bounds E[V/R] over repeated screens, not the false count of one screen with R rejections (Benjamini and Hochberg 1995, Theorem 1; script NOTE F6); the lesson itself says so at l10 screens[5] |
| `items[7].prose` | A quant runs 1,000 noise strategies over 10 years. Use the rule of thumb $\sqrt{2 \ln N} / \sqrt T$. | correct | S; figures recomputed (h3.*, mc.bh.*) |
| `items[7].question` | Roughly what Sharpe ratio will the best show? Give 2 decimal places. | correct | S; figures recomputed (h3.*, mc.bh.*) |
| `items[7].widget.answer` | key 1.18 tol {"abs": 0.01} | correct | recomputed from the item (h3.*, mc.bh.*); S |
| `items[7].widget.accept` | 1.18: $\sqrt{2 \ln 1000} / \sqrt{10} = 3.717 / 3.162$, give or take 0.01. | correct | S; figures recomputed (h3.*, mc.bh.*) |
| `items[7].widget.wrong[0]` | slip nosqrt: {"value": 3.72, "tol": {"abs": 0.01}} | correct | recomputed from the mistake its feedback line names (h3.*, mc.bh.*) |
| `items[7].widget.wrong[1]` | slip T: {"value": 0.37, "tol": {"abs": 0.01}} | correct | recomputed from the mistake its feedback line names (h3.*, mc.bh.*) |
| `items[7].feedback.correct` | About 1.18. | correct | read against the option or slip value it answers; S |
| `items[7].feedback.generic` | Not quite right. Compute $\sqrt{2 \ln 1000}$, then divide by $\sqrt{10}$. | correct | read against the option or slip value it answers; S |
| `items[7].feedback.byKey.nosqrt` | That is the $t$ value. Divide by $\sqrt{10}$. | correct | read against the option or slip value it answers; S |
| `items[7].feedback.byKey.T` | You divided by $T = 10$. Divide by $\sqrt{10} = 3.162$. | correct | read against the option or slip value it answers; S |
| `items[7].explain.text` | $2 \ln 1000 = 13.82$, whose square root is 3.717. Dividing by $\sqrt{10}$ gives 1.18, and the exact mean best… | correct | S; figures recomputed (h3.*, mc.bh.*) |
| `items[8].question` | Write a short assessment for your investment committee. | correct | S; figures recomputed (h3.*, mc.bh.*) |
| `items[8].widget.prompt` | A signal vendor pitches you: our flagship has a Sharpe ratio of 1.6 over 3 years, so $t = 2.77$ and $p = 0.00… | correct | S; figures recomputed (h3.*, mc.bh.*) |
| `items[8].widget.model` | **Step 1: the record on its own.** Over $T = 3$ years the standard error of the Sharpe ratio is $1/\sqrt 3 = … | correct | S; figures recomputed (h3.*, mc.bh.*) |
| `items[8].widget.rubric[0].text` | (1) Computes the standard error $1/\sqrt 3 = 0.58$ and confirms $t = 2.77$ and one-sided $p \approx 0.003$ fo… | correct | S; figures recomputed (h3.*, mc.bh.*) |
| `items[8].widget.rubric[1].text` | (1) States that the best of 200 is a family of 200 tests, so the single-test $p$ does not apply | correct | S; figures recomputed (h3.*, mc.bh.*) |
| `items[8].widget.rubric[2].text` | (2) Estimates the best of 200 noise strategies: about 1.9 by $\sqrt{2\ln N}/\sqrt T$, or about 1.6 by the exa… | correct | S; figures recomputed (h3.*, mc.bh.*) |
| `items[8].widget.rubric[3].text` | (2) Computes the Bonferroni bar $z_{0.99975} = 3.48$, a Sharpe of 2.01 (or the adjusted $p = 0.56$), and says… | correct | S; figures recomputed (h3.*, mc.bh.*) |
| `items[8].widget.rubric[4].text` | (1) Computes the record needed at a Sharpe of 1.6, about 4.7 years. Or asks for an out-of-sample record judge… | correct | S; figures recomputed (h3.*, mc.bh.*) |
| `items[8].widget.rubric[5].text` | (2) Lists sensible requests: all 200 results, parameters fixed in advance or not, the live record, look-ahead… | correct | S; figures recomputed (h3.*, mc.bh.*) |
| `items[8].widget.rubric[6].text` | (1) Gives a clear verdict: not evidence of skill, about what luck gives the best of 200 | correct | S; figures recomputed (h3.*, mc.bh.*) |
| `items[8].feedback.correct` | Compare your assessment with the model answer and tick the rubric. | correct | read against the option or slip value it answers; S |
| `items[8].feedback.generic` | Compare your assessment with the model answer and tick the rubric. | correct | read against the option or slip value it answers; S |
| `items[8].explain.text` | The vendor's $t$ and $p$ are right for one test, but the flagship is the best of 200. Noise alone gives the b… | correct | S; figures recomputed (h3.*, mc.bh.*) |

## problems-3 (212 rows)

S = level 3 sources (Lehmann and Romano 9.1; Benjamini and Hochberg 1995).

| JSON path | claim | verdict | basis |
|---|---|---|---|
| `items[0].prose` | A lab tests 60 genes for a link with a disease, one test per gene. Treat the 60 tests as independent. The eig… | correct | S; figures recomputed (p3.*, mc.bh.not.fwer) |
| `items[0].parts[0].question` | The lab wants at most a 10% chance of any false link across its 60 tests. What bar does Bonferroni give each … | correct | S; figures recomputed (p3.*, mc.bh.not.fwer) |
| `items[0].parts[0].widget.answer` | key 0.001667 tol {"abs": 5e-07} | correct | recomputed from the item (p3.*, mc.bh.not.fwer); S |
| `items[0].parts[0].widget.wrong[0]` | slip unadjusted: {"value": 0.1, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[0].parts[0].widget.wrong[1]` | slip times-m: {"value": 6, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[0].parts[0].widget.wrong[2]` | slip five-percent: {"value": 0.000833, "tol": {"abs": 5e-07}} | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[0].parts[0].feedback.correct` | $\tfrac{0.10}{60} = 0.001667$. | correct | read against the option or slip value it answers; S |
| `items[0].parts[0].feedback.generic` | Not quite. Bonferroni divides the family's target by the number of tests. | correct | read against the option or slip value it answers; S |
| `items[0].parts[0].feedback.byKey.unadjusted` | That is the family's target itself. Each of the 60 tests gets a share of it: $\tfrac{0.10}{60}$. | correct | read against the option or slip value it answers; S |
| `items[0].parts[0].feedback.byKey.times-m` | You multiplied by 60. Bonferroni divides, so that the 60 bars together add to at most 0.10. | correct | read against the option or slip value it answers; S |
| `items[0].parts[0].feedback.byKey.five-percent` | You used 5%. This lab's target is 10%, so the bar is $\tfrac{0.10}{60}$. | correct | read against the option or slip value it answers; S |
| `items[0].parts[0].explain.text` | Each of the 60 tests gets one sixtieth of the 10% budget, 0.001667. By the union bound, the 60 bars add to 0.… | correct | S; figures recomputed (p3.*, mc.bh.not.fwer) |
| `items[0].parts[1].question` | Using the bar 0.001667 from part 1, how many genes does Bonferroni reject? Give a whole number. | correct | S; figures recomputed (p3.*, mc.bh.not.fwer) |
| `items[0].parts[1].widget.answer` | key 1 tol {"abs": 0} | correct | recomputed from the item (p3.*, mc.bh.not.fwer); S |
| `items[0].parts[1].widget.wrong[0]` | slip unadjusted: {"value": 8, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[0].parts[1].widget.wrong[1]` | slip bh: {"value": 6, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[0].parts[1].feedback.correct` | Only 0.0004 is at most 0.001667. The next, 0.0021, is above it. | correct | read against the option or slip value it answers; S |
| `items[0].parts[1].feedback.generic` | Not quite. Compare each p-value with 0.001667. | correct | read against the option or slip value it answers; S |
| `items[0].parts[1].feedback.byKey.unadjusted` | That counts every p-value under 0.10. Bonferroni compares each with 0.001667. | correct | read against the option or slip value it answers; S |
| `items[0].parts[1].feedback.byKey.bh` | That is BH's count, with a rising bar. Bonferroni holds every gene to the single bar 0.001667. | correct | read against the option or slip value it answers; S |
| `items[0].parts[1].explain.text` | Bonferroni uses one bar for all 60 genes. Only the smallest p-value, 0.0004, falls under it, so it rejects 1. | correct | S; figures recomputed (p3.*, mc.bh.not.fwer) |
| `items[0].parts[2].question` | BH at $q = 0.10$ gives rank $k$ the bar $k \times 0.001667$, $k$ times the bar from part 1. It rejects every … | correct | S; figures recomputed (p3.*, mc.bh.not.fwer) |
| `items[0].parts[2].widget.answer` | key 6 tol {"abs": 0} | correct | recomputed from the item (p3.*, mc.bh.not.fwer); S |
| `items[0].parts[2].widget.wrong[0]` | slip first-fail: {"value": 2, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[0].parts[2].widget.wrong[1]` | slip bonferroni: {"value": 1, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[0].parts[2].widget.wrong[2]` | slip unadjusted: {"value": 8, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[0].parts[2].widget.wrong[3]` | slip count-passes: {"value": 4, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[0].parts[2].feedback.correct` | Ranks 1 and 2 pass. Rank 3 fails (0.0055 against 0.005) and rank 4 passes (0.0058 against 0.00667). Rank 5 fa… | correct | read against the option or slip value it answers; S |
| `items[0].parts[2].feedback.generic` | Not quite. Find the largest rank $k$ with $p_{(k)} \le k \times 0.001667$, then reject ranks 1 to $k$. | correct | read against the option or slip value it answers; S |
| `items[0].parts[2].feedback.byKey.first-fail` | You stopped at rank 3, where 0.0055 is above 0.005. BH keeps going: rank 6, 0.0096, is under 0.01. | correct | read against the option or slip value it answers; S |
| `items[0].parts[2].feedback.byKey.bonferroni` | That is Bonferroni's count. BH's bar rises with the rank: 0.001667, 0.003333, 0.005 and so on. | correct | read against the option or slip value it answers; S |
| `items[0].parts[2].feedback.byKey.unadjusted` | That counts every p-value under 0.10. BH's bars for ranks 1 to 8 run from 0.001667 to 0.01333. | correct | read against the option or slip value it answers; S |
| `items[0].parts[2].feedback.byKey.count-passes` | You counted the ranks that pass their own bars. BH rejects every rank up to the largest one that passes, so r… | correct | read against the option or slip value it answers; S |
| `items[0].parts[2].explain.text` | The bars for ranks 1 to 8 rise in steps of 0.001667, to 0.01333. The largest rank under its bar is 6, so BH r… | correct | S; figures recomputed (p3.*, mc.bh.not.fwer) |
| `items[0].parts[3].question` | BH kept 6 genes at $q = 0.10$. Rank 6 stays in when $p_{(6)} \le \tfrac{6q}{60}$. Using $p_{(6)} = 0.0096$, w… | correct | S; figures recomputed (p3.*, mc.bh.not.fwer) |
| `items[0].parts[3].widget.answer` | key 0.096 tol {"abs": 5e-05} | correct | recomputed from the item (p3.*, mc.bh.not.fwer); S |
| `items[0].parts[3].widget.wrong[0]` | slip no-divide: {"value": 0.576, "tol": {"abs": 5e-05}} | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[0].parts[3].widget.wrong[1]` | slip rank-five: {"value": 0.108, "tol": {"abs": 5e-05}} | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[0].parts[3].widget.wrong[2]` | slip bar: {"value": 0.01, "tol": {"abs": 5e-05}} | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[0].parts[3].feedback.correct` | $0.0096 \le \tfrac{6q}{60}$ gives $q \ge 0.0096 \times 10 = 0.096$. | correct | read against the option or slip value it answers; S |
| `items[0].parts[3].feedback.generic` | Not quite. Solve $0.0096 = \tfrac{6q}{60}$ for $q$. | correct | read against the option or slip value it answers; S |
| `items[0].parts[3].feedback.byKey.no-divide` | You multiplied 0.0096 by 60 and left out the division by 6. Rank 6's bar is $\tfrac{6q}{60}$, so $q = \tfrac{… | correct | read against the option or slip value it answers; S |
| `items[0].parts[3].feedback.byKey.rank-five` | That is the $q$ that rank 5 needs, $\tfrac{60 \times 0.0090}{5}$. Rank 6 is the one asked about, and it needs… | correct | read against the option or slip value it answers; S |
| `items[0].parts[3].feedback.byKey.bar` | That is rank 6's bar at $q = 0.10$. The question asks for $q$, so solve $0.0096 = \tfrac{6q}{60}$. | correct | read against the option or slip value it answers; S |
| `items[0].parts[3].explain.text` | Rank 6 stays in once $q \ge \tfrac{60 \times 0.0096}{6} = 0.096$. That is just under 0.10, so BH at 10% keeps… | correct | S; figures recomputed (p3.*, mc.bh.not.fwer) |
| `items[0].parts[4].question` | Using parts 2 to 4, which statement about the two lists is right? | correct | S; figures recomputed (p3.*, mc.bh.not.fwer) |
| `items[0].parts[4].widget.options[0].text` | KEY Bonferroni keeps the chance of any false link at most 10%; BH keeps the average share of false links at m… | correct | recomputed from the item (p3.*, mc.bh.not.fwer); S |
| `items[0].parts[4].widget.options[1].text` | option Both lists keep the chance of any false link at 10%, so the longer list is better | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[0].parts[4].widget.options[1].why` | BH controls the false discovery rate, an average share. The chance of at least one false link among BH's 6 ca… | correct | read against the option or slip value it answers; S |
| `items[0].parts[4].widget.options[2].text` | option BH's list leaves out rank 3, since 0.0055 fails its bar | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[0].parts[4].widget.options[2].why` | BH rejects every rank up to the largest one that passes. Rank 6 passes, so ranks 1 to 6 are all in, rank 3 in… | correct | read against the option or slip value it answers; S |
| `items[0].parts[4].widget.options[3].text` | option Raising $q$ to 0.20 would leave BH's list unchanged | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[0].parts[4].widget.options[3].why` | At $q = 0.20$ the bar for rank 7 is 0.02333, and 0.0190 is under it, so the list grows. | correct | read against the option or slip value it answers; S |
| `items[0].parts[4].feedback.correct` | Bonferroni controls the family-wise error rate at 10%. BH controls the false discovery rate at 10% for indepe… | correct | read against the option or slip value it answers; S |
| `items[0].parts[4].feedback.generic` | Not quite. Ask what each method promises: a chance of any false link, or an average share. | correct | read against the option or slip value it answers; S |
| `items[0].parts[4].feedback.byKey.same` | BH controls the false discovery rate, an average share. The chance of at least one false link among BH's 6 ca… | correct | read against the option or slip value it answers; S |
| `items[0].parts[4].feedback.byKey.rank-three` | BH rejects every rank up to the largest one that passes. Rank 6 passes, so ranks 1 to 6 are all in, rank 3 in… | correct | read against the option or slip value it answers; S |
| `items[0].parts[4].feedback.byKey.q-same` | At $q = 0.20$ the bar for rank 7 is 0.02333, and 0.0190 is under it, so the list grows. | correct | read against the option or slip value it answers; S |
| `items[0].parts[4].explain.text` | Bonferroni holds the chance of even one false link to at most 10%, which costs power. BH lets a few false lin… | correct | S; figures recomputed (p3.*, mc.bh.not.fwer) |
| `items[1].prose` | A pension consultant screens 8 fund managers with independent track records. She tests each annualised Sharpe… | correct | S; figures recomputed (p3.*, mc.bh.not.fwer) |
| `items[1].parts[0].question` | What is manager H's $t$ statistic? Give a decimal. | correct | S; figures recomputed (p3.*, mc.bh.not.fwer) |
| `items[1].parts[0].widget.answer` | key 2.7 tol {"abs": 0.0005} | correct | recomputed from the item (p3.*, mc.bh.not.fwer); S |
| `items[1].parts[0].widget.wrong[0]` | slip over-root: {"value": 0.108, "tol": {"abs": 0.0005}} | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[1].parts[0].widget.wrong[1]` | slip times-t: {"value": 13.5, "tol": {"abs": 0.0005}} | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[1].parts[0].feedback.correct` | $t = \mathrm{SR}\sqrt T = 0.54 \times \sqrt{25} = 2.7$. | correct | read against the option or slip value it answers; S |
| `items[1].parts[0].feedback.generic` | Not quite. Multiply the Sharpe ratio by the square root of the years. | correct | read against the option or slip value it answers; S |
| `items[1].parts[0].feedback.byKey.over-root` | You divided by $\sqrt{25}$. The standard error of a Sharpe ratio is $\tfrac{1}{\sqrt T}$, so $t$ multiplies b… | correct | read against the option or slip value it answers; S |
| `items[1].parts[0].feedback.byKey.times-t` | You multiplied by 25 years. The $t$ statistic grows with $\sqrt T = 5$. | correct | read against the option or slip value it answers; S |
| `items[1].parts[0].explain.text` | Over 25 years the Sharpe ratio has standard error $\tfrac{1}{5}$. So 0.54 sits $0.54 \times 5 = 2.7$ standard… | correct | S; figures recomputed (p3.*, mc.bh.not.fwer) |
| `items[1].parts[1].question` | Using $t = 2.7$ from part 1 and $\Phi(2.7) = 0.9965$, what is H's one-sided p-value? Give 4 decimal places. | correct | S; figures recomputed (p3.*, mc.bh.not.fwer) |
| `items[1].parts[1].widget.answer` | key 0.0035 tol {"abs": 5e-05} | correct | recomputed from the item (p3.*, mc.bh.not.fwer); S |
| `items[1].parts[1].widget.wrong[0]` | slip two-sided: {"value": 0.007, "tol": {"abs": 0.00015}} | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[1].parts[1].widget.wrong[1]` | slip lower: {"value": 0.9965, "tol": {"abs": 5e-05}} | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[1].parts[1].feedback.correct` | $p = 1 - \Phi(2.7) = 1 - 0.9965 = 0.0035$. | correct | read against the option or slip value it answers; S |
| `items[1].parts[1].feedback.generic` | Not quite. Take the upper tail beyond $t = 2.7$. | correct | read against the option or slip value it answers; S |
| `items[1].parts[1].feedback.byKey.two-sided` | You doubled the tail. Her test asks only whether the Sharpe ratio is above 0. | correct | read against the option or slip value it answers; S |
| `items[1].parts[1].feedback.byKey.lower` | That is the area below 2.7. The one-sided p-value is the area above it. | correct | read against the option or slip value it answers; S |
| `items[1].parts[1].explain.text` | The upper tail beyond 2.7 holds 0.0035. A manager with no skill would show a record this good fewer than 4 ti… | correct | S; figures recomputed (p3.*, mc.bh.not.fwer) |
| `items[1].parts[2].question` | The other seven p-values are 0.0006, 0.014, 0.052, 0.058, 0.09, 0.31 and 0.62. With H's p-value, 0.0035 from … | correct | S; figures recomputed (p3.*, mc.bh.not.fwer) |
| `items[1].parts[2].widget.answer` | key 5 tol {"abs": 0} | correct | recomputed from the item (p3.*, mc.bh.not.fwer); S |
| `items[1].parts[2].widget.wrong[0]` | slip first-fail: {"value": 3, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[1].parts[2].widget.wrong[1]` | slip bonferroni: {"value": 2, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[1].parts[2].widget.wrong[2]` | slip unadjusted: {"value": 6, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[1].parts[2].feedback.correct` | Sorted: 0.0006, 0.0035, 0.014, 0.052, 0.058. Ranks 1 to 3 pass, and rank 4 fails (0.052 against 0.05). Rank 5… | correct | read against the option or slip value it answers; S |
| `items[1].parts[2].feedback.generic` | Not quite. Sort the eight p-values, then find the largest rank $k$ with $p_{(k)} \le 0.0125k$. | correct | read against the option or slip value it answers; S |
| `items[1].parts[2].feedback.byKey.first-fail` | You stopped at rank 4, where 0.052 is above 0.05. BH keeps going: rank 5, 0.058, is under 0.0625. | correct | read against the option or slip value it answers; S |
| `items[1].parts[2].feedback.byKey.bonferroni` | Two is what Bonferroni at 0.0125 keeps, and what BH gives if H's p is taken as 0.9965. With p = 0.0035, the l… | correct | read against the option or slip value it answers; S |
| `items[1].parts[2].feedback.byKey.unadjusted` | That counts every p-value up to 0.10. BH's bar for rank $k$ is only $0.0125k$. | correct | read against the option or slip value it answers; S |
| `items[1].parts[2].explain.text` | H's 0.0035 sorts second. The largest rank under its bar is 5, so BH backs five managers, the one at rank 4 in… | correct | S; figures recomputed (p3.*, mc.bh.not.fwer) |
| `items[2].prose` | An online shop tests 18 new checkout pages against its current page, each with a two-sided test at 5% on the … | correct | S; figures recomputed (p3.*, mc.bh.not.fwer) |
| `items[2].parts[0].question` | How many launches does the shop expect from the 18 pages? Give 1 decimal place. | correct | S; figures recomputed (p3.*, mc.bh.not.fwer) |
| `items[2].parts[0].widget.answer` | key 0.9 tol {"abs": 0.05} | correct | recomputed from the item (p3.*, mc.bh.not.fwer); S |
| `items[2].parts[0].widget.wrong[0]` | slip one-sided: {"value": 0.45, "tol": {"abs": 0.05}} | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[2].parts[0].widget.wrong[1]` | slip all-pages: {"value": 18, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[2].parts[0].widget.wrong[2]` | slip complement: {"value": 17.1, "tol": {"abs": 0.05}} | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[2].parts[0].feedback.correct` | Each page passes with chance 0.05, and expectations add: $18 \times 0.05 = 0.9$. | correct | read against the option or slip value it answers; S |
| `items[2].parts[0].feedback.generic` | Not quite. Multiply the number of pages by the chance that one passes. | correct | read against the option or slip value it answers; S |
| `items[2].parts[0].feedback.byKey.one-sided` | You used one tail, 0.025. A two-sided test passes a null page with chance 0.05. | correct | read against the option or slip value it answers; S |
| `items[2].parts[0].feedback.byKey.all-pages` | That is the number of pages. Each launches only if it passes, which is 5% of the time. | correct | read against the option or slip value it answers; S |
| `items[2].parts[0].feedback.byKey.complement` | That is how many pages fail, $18 \times 0.95$. The shop launches the ones that pass, at 5%. | correct | read against the option or slip value it answers; S |
| `items[2].parts[0].explain.text` | Each of the 18 null pages passes with chance 0.05. So the shop expects $18 \times 0.05 = 0.9$ launches, nearl… | correct | S; figures recomputed (p3.*, mc.bh.not.fwer) |
| `items[2].parts[1].question` | Using 0.9 launches from part 1, what do the useless launches cost the shop on average? Give pounds, as a whol… | correct | S; figures recomputed (p3.*, mc.bh.not.fwer) |
| `items[2].parts[1].widget.answer` | key 3600 tol {"abs": 0} | correct | recomputed from the item (p3.*, mc.bh.not.fwer); S |
| `items[2].parts[1].widget.wrong[0]` | slip all-pages: {"value": 72000, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[2].parts[1].widget.wrong[1]` | slip one-launch: {"value": 4000, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[2].parts[1].widget.wrong[2]` | slip thousands: {"value": 3.6, "tol": {"abs": 0.5}} | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[2].parts[1].feedback.correct` | 0.9 launches at £4,000 each cost £3,600. | correct | read against the option or slip value it answers; S |
| `items[2].parts[1].feedback.generic` | Not quite. Multiply the expected launches by the cost of one. | correct | read against the option or slip value it answers; S |
| `items[2].parts[1].feedback.byKey.all-pages` | That launches all 18 pages. The shop launches only the ones that pass, 0.9 on average. | correct | read against the option or slip value it answers; S |
| `items[2].parts[1].feedback.byKey.one-launch` | That is one launch. The shop expects 0.9 of them, not 1. | correct | read against the option or slip value it answers; S |
| `items[2].parts[1].feedback.byKey.thousands` | You left out the thousand. One launch costs £4,000. | correct | read against the option or slip value it answers; S |
| `items[2].parts[1].explain.text` | Expected cost is the expected number of launches times the cost of one: 0.9 times £4,000 is £3,600. Every one… | correct | S; figures recomputed (p3.*, mc.bh.not.fwer) |
| `items[2].parts[2].question` | The shop now uses the Bonferroni bar, for a 5% chance of any false launch across the 18 pages. What bar does … | correct | S; figures recomputed (p3.*, mc.bh.not.fwer) |
| `items[2].parts[2].widget.answer` | key 0.002778 tol {"abs": 5e-07} | correct | recomputed from the item (p3.*, mc.bh.not.fwer); S |
| `items[2].parts[2].widget.wrong[0]` | slip unadjusted: {"value": 0.05, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[2].parts[2].widget.wrong[1]` | slip times-n: {"value": 0.9, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[2].parts[2].widget.wrong[2]` | slip sidak: {"value": 0.002846, "tol": {"abs": 5e-07}} | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[2].parts[2].feedback.correct` | $\tfrac{0.05}{18} = 0.002778$. | correct | read against the option or slip value it answers; S |
| `items[2].parts[2].feedback.generic` | Not quite. Bonferroni divides the family's target by the number of tests. | correct | read against the option or slip value it answers; S |
| `items[2].parts[2].feedback.byKey.unadjusted` | That is the family's target itself. Each of the 18 tests gets a share of it: $\tfrac{0.05}{18}$. | correct | read against the option or slip value it answers; S |
| `items[2].parts[2].feedback.byKey.times-n` | You multiplied by 18. Bonferroni divides, so that the 18 bars together add to at most 0.05. | correct | read against the option or slip value it answers; S |
| `items[2].parts[2].feedback.byKey.sidak` | That is the Šidák bar, $1 - 0.95^{1/18}$, a little larger. The question asks for Bonferroni: $\tfrac{0.05}{18… | correct | read against the option or slip value it answers; S |
| `items[2].parts[2].explain.text` | Bonferroni gives each of the 18 tests one eighteenth of the 5% budget, 0.002778. That bar is stricter than 0.… | correct | S; figures recomputed (p3.*, mc.bh.not.fwer) |
| `items[2].parts[3].question` | Using the bar 0.002778 from part 3, what is the chance of at least one useless launch? Give 4 decimal places. | correct | S; figures recomputed (p3.*, mc.bh.not.fwer) |
| `items[2].parts[3].widget.answer` | key 0.0488 tol {"abs": 5e-05} | correct | recomputed from the item (p3.*, mc.bh.not.fwer); S |
| `items[2].parts[3].widget.wrong[0]` | slip bound: {"value": 0.05, "tol": {"abs": 5e-05}} | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[2].parts[3].widget.wrong[1]` | slip no-complement: {"value": 0.9512, "tol": {"abs": 5e-05}} | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[2].parts[3].widget.wrong[2]` | slip carried: {"value": 0.6028, "tol": {"abs": 5e-05}} | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[2].parts[3].feedback.correct` | All 18 stay quiet with chance $(1 - 0.002778)^{18} = 0.9512$, so at least one launch has chance $1 - 0.9512 =… | correct | read against the option or slip value it answers; S |
| `items[2].parts[3].feedback.generic` | Not quite. Find the chance that every page stays quiet at the new bar, then take the complement. | correct | read against the option or slip value it answers; S |
| `items[2].parts[3].feedback.byKey.bound` | 0.05 is the union bound, which Bonferroni guarantees, and what the Šidák bar gives. With the bar 0.002778 the… | correct | read against the option or slip value it answers; S |
| `items[2].parts[3].feedback.byKey.no-complement` | That is $0.997222^{18}$, the chance that all 18 stay quiet. Take its complement. | correct | read against the option or slip value it answers; S |
| `items[2].parts[3].feedback.byKey.carried` | That is the chance at 5% per page, $1 - 0.95^{18}$. At 0.002778 per page the 18 quiet chances are each 0.9972… | correct | read against the option or slip value it answers; S |
| `items[2].parts[3].explain.text` | Each useless page now launches with chance 0.002778. The chance that none does is 0.9512. So the chance of at… | correct | S; figures recomputed (p3.*, mc.bh.not.fwer) |
| `items[2].parts[4].question` | Under the bar from part 3, the expected waste is $18 \times 0.002778 \times$ £4,000 = £200. Now suppose a few… | correct | S; figures recomputed (p3.*, mc.bh.not.fwer) |
| `items[2].parts[4].widget.options[0].text` | KEY Pages that do improve checkout must also clear the stricter bar, so fewer of them are found | correct | recomputed from the item (p3.*, mc.bh.not.fwer); S |
| `items[2].parts[4].widget.options[1].text` | option Nothing: a stricter bar only removes useless launches | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[2].parts[4].widget.options[1].why` | A page that truly helps must pass the same stricter test. It is more likely to be missed. | correct | read against the option or slip value it answers; S |
| `items[2].parts[4].widget.options[2].text` | option The shop can never launch a page again | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[2].parts[4].widget.options[2].why` | A page with a p-value under 0.002778 still passes. The bar is strict, not closed. | correct | read against the option or slip value it answers; S |
| `items[2].parts[4].widget.options[3].text` | option Nothing, because the expected waste is now £0, so anything that passes is safe to launch | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[2].parts[4].widget.options[3].why` | Expected waste is £200, not £0, and the chance of at least one useless launch is still 0.0488. | correct | read against the option or slip value it answers; S |
| `items[2].parts[4].feedback.correct` | Expected waste falls from £3,600 to £200, and the chance of any useless launch from 0.6028 to 0.0488. The pri… | correct | read against the option or slip value it answers; S |
| `items[2].parts[4].feedback.generic` | Not quite. Ask what the same stricter bar does to a page that really is better. | correct | read against the option or slip value it answers; S |
| `items[2].parts[4].feedback.byKey.free` | A page that truly helps must pass the same stricter test. It is more likely to be missed. | correct | read against the option or slip value it answers; S |
| `items[2].parts[4].feedback.byKey.never` | A page with a p-value under 0.002778 still passes. The bar is strict, not closed. | correct | read against the option or slip value it answers; S |
| `items[2].parts[4].feedback.byKey.safe` | Expected waste is £200, not £0, and the chance of at least one useless launch is still 0.0488. | correct | read against the option or slip value it answers; S |
| `items[2].parts[4].explain.text` | A stricter bar removes most useless launches, but it applies to good pages too. A page with a real gain is fo… | correct | S; figures recomputed (p3.*, mc.bh.not.fwer) |
| `items[3].prose` | A medical field has tested 400 candidate biomarkers, each with a two-sided $z$ test. Suppose 380 have no effe… | correct | S; figures recomputed (p3.*, mc.bh.not.fwer) |
| `items[3].parts[0].question` | The field wants to expect at most 1 false find from its 380 nulls. How large can a null's pass chance be? Giv… | correct | S; figures recomputed (p3.*, mc.bh.not.fwer) |
| `items[3].parts[0].widget.answer` | key 0.002632 tol {"abs": 5e-07} | correct | recomputed from the item (p3.*, mc.bh.not.fwer); S |
| `items[3].parts[0].widget.wrong[0]` | slip over-400: {"value": 0.0025, "tol": {"abs": 5e-07}} | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[3].parts[0].widget.wrong[1]` | slip times: {"value": 380, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[3].parts[0].widget.wrong[2]` | slip five-percent: {"value": 0.000132, "tol": {"abs": 5e-07}} | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[3].parts[0].feedback.correct` | Expected false finds are $380 \times$ the pass chance. Setting that to 1 gives $\tfrac{1}{380} = 0.002632$. | correct | read against the option or slip value it answers; S |
| `items[3].parts[0].feedback.generic` | Not quite. Expected false finds are the number of nulls times the pass chance of one null. | correct | read against the option or slip value it answers; S |
| `items[3].parts[0].feedback.byKey.over-400` | You divided by all 400. Only the 380 nulls can give a false find, so the chance is $\tfrac{1}{380}$. | correct | read against the option or slip value it answers; S |
| `items[3].parts[0].feedback.byKey.times` | You multiplied 1 by 380. Expected false finds are 380 times a null's pass chance, so that chance is $\tfrac{1… | correct | read against the option or slip value it answers; S |
| `items[3].parts[0].feedback.byKey.five-percent` | You divided 0.05 by 380, the Bonferroni bar for a 5% chance of any false find. The target here is one expecte… | correct | read against the option or slip value it answers; S |
| `items[3].parts[0].explain.text` | Each of the 380 nulls passes with the same chance, and expectations add. So $380 \times \text{chance} \le 1$ … | correct | S; figures recomputed (p3.*, mc.bh.not.fwer) |
| `items[3].parts[1].question` | Using 0.002632 from part 1, which is the lowest bar with a null pass chance at most that? | correct | S; figures recomputed (p3.*, mc.bh.not.fwer) |
| `items[3].parts[1].widget.options[0].text` | KEY $c = 3.1$ | correct | recomputed from the item (p3.*, mc.bh.not.fwer); S |
| `items[3].parts[1].widget.options[1].text` | option $c = 2.5$ | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[3].parts[1].widget.options[1].why` | At 2.5 a null passes with chance 0.0124, so 380 nulls give $380 \times 0.0124 = 4.712$ false finds, over 1. | correct | read against the option or slip value it answers; S |
| `items[3].parts[1].widget.options[2].text` | option $c = 2.8$ | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[3].parts[1].widget.options[2].why` | At 2.8 a null passes with chance 0.0051, so 380 nulls give $380 \times 0.0051 = 1.938$ false finds, over 1. | correct | read against the option or slip value it answers; S |
| `items[3].parts[1].widget.options[3].text` | option $c = 3.5$ | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[3].parts[1].widget.options[3].why` | 3.5 keeps a null at 0.00047, under 0.002632, but it is not the lowest bar that does. A bar higher than needed… | correct | read against the option or slip value it answers; S |
| `items[3].parts[1].feedback.correct` | At 3.1 a null passes with chance 0.0019, under 0.002632. At 2.8 it is 0.0051, which is over. | correct | read against the option or slip value it answers; S |
| `items[3].parts[1].feedback.generic` | Not quite. Find the first bar in the table, from the lowest, whose null pass chance is at most 0.002632. | correct | read against the option or slip value it answers; S |
| `items[3].parts[1].feedback.byKey.c25` | At 2.5 a null passes with chance 0.0124, so 380 nulls give $380 \times 0.0124 = 4.712$ false finds, over 1. | correct | read against the option or slip value it answers; S |
| `items[3].parts[1].feedback.byKey.c28` | At 2.8 a null passes with chance 0.0051, so 380 nulls give $380 \times 0.0051 = 1.938$ false finds, over 1. | correct | read against the option or slip value it answers; S |
| `items[3].parts[1].feedback.byKey.c35` | 3.5 keeps a null at 0.00047, under 0.002632, but it is not the lowest bar that does. A bar higher than needed… | correct | read against the option or slip value it answers; S |
| `items[3].parts[1].explain.text` | Of the table's bars, 3.1 is the lowest that meets it, with 0.0019. A higher bar only costs power. | correct | S; figures recomputed (p3.*, mc.bh.not.fwer) |
| `items[3].parts[2].question` | At the bar 3.1, how many of the 20 real biomarkers does the field expect to find? Give a whole number. | correct | S; figures recomputed (p3.*, mc.bh.not.fwer) |
| `items[3].parts[2].widget.answer` | key 15 tol {"abs": 0} | correct | recomputed from the item (p3.*, mc.bh.not.fwer); S |
| `items[3].parts[2].widget.wrong[0]` | slip old-bar: {"value": 18, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[3].parts[2].widget.wrong[1]` | slip all-real: {"value": 20, "tol": {"abs": 0}} | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[3].parts[2].widget.wrong[2]` | slip next-bar: {"value": 12, "tol": {"abs": 0.5}} | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[3].parts[2].widget.wrong[3]` | slip lower-bar: {"value": 17, "tol": {"abs": 0.5}} | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[3].parts[2].feedback.correct` | A real biomarker passes the bar 3.1 with chance 0.75, so $20 \times 0.75 = 15$. | correct | read against the option or slip value it answers; S |
| `items[3].parts[2].feedback.generic` | Not quite. Multiply the 20 real biomarkers by the chance that a real one passes at 3.1. | correct | read against the option or slip value it answers; S |
| `items[3].parts[2].feedback.byKey.old-bar` | That uses 0.90, the pass chance at 2.5. At 3.1 a real biomarker passes with chance 0.75. | correct | read against the option or slip value it answers; S |
| `items[3].parts[2].feedback.byKey.all-real` | That counts all 20. A real biomarker passes only 75% of the time at this bar. | correct | read against the option or slip value it answers; S |
| `items[3].parts[2].feedback.byKey.next-bar` | That uses 0.61, the pass chance at 3.5. The bar chosen in part 2 is 3.1, with chance 0.75. | correct | read against the option or slip value it answers; S |
| `items[3].parts[2].feedback.byKey.lower-bar` | That uses 0.84, the pass chance at 2.8. The bar chosen in part 2 is 3.1, with chance 0.75. | correct | read against the option or slip value it answers; S |
| `items[3].parts[2].explain.text` | Real effects are found with chance 0.75 at this bar. So the field expects $20 \times 0.75 = 15$ real finds, a… | correct | S; figures recomputed (p3.*, mc.bh.not.fwer) |
| `items[3].parts[3].question` | Using 15 real finds from part 3, what share of all finds at 3.1 are false? Give 4 decimal places. | correct | S; figures recomputed (p3.*, mc.bh.not.fwer) |
| `items[3].parts[3].widget.answer` | key 0.0459 tol {"abs": 5e-05} | correct | recomputed from the item (p3.*, mc.bh.not.fwer); S |
| `items[3].parts[3].widget.wrong[0]` | slip true-share: {"value": 0.9541, "tol": {"abs": 5e-05}} | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[3].parts[3].widget.wrong[1]` | slip over-400: {"value": 0.0018, "tol": {"abs": 5e-05}} | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[3].parts[3].widget.wrong[2]` | slip no-power: {"value": 0.0348, "tol": {"abs": 5e-05}} | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[3].parts[3].feedback.correct` | False finds: $380 \times 0.0019 = 0.722$. False share: $\tfrac{0.722}{0.722 + 15} = \tfrac{0.722}{15.722} \ap… | correct | read against the option or slip value it answers; S |
| `items[3].parts[3].feedback.generic` | Not quite. Count the false finds from the 380 nulls, then divide by all the finds, false and real. | correct | read against the option or slip value it answers; S |
| `items[3].parts[3].feedback.byKey.true-share` | That is the share of finds that are real. The question asks for the false share, $\tfrac{0.722}{15.722}$. | correct | read against the option or slip value it answers; S |
| `items[3].parts[3].feedback.byKey.over-400` | You divided the false finds by all 400 biomarkers. The share is out of the finds, $0.722 + 15$. | correct | read against the option or slip value it answers; S |
| `items[3].parts[3].feedback.byKey.no-power` | You counted all 20 real biomarkers as finds. At this bar only 15 of them pass. | correct | read against the option or slip value it answers; S |
| `items[3].parts[3].explain.text` | At the bar 3.1 the field expects 15.722 finds, of which 0.722 are false. So about 4.6% of its finds are false. | correct | S; figures recomputed (p3.*, mc.bh.not.fwer) |
| `items[3].parts[4].question` | Using part 4, what does the false share 0.0459 tell the field? | correct | S; figures recomputed (p3.*, mc.bh.not.fwer) |
| `items[3].parts[4].widget.options[0].text` | KEY About 1 in 22 finds is expected to be false, yet at least one false find is about as likely as not | correct | recomputed from the item (p3.*, mc.bh.not.fwer); S |
| `items[3].parts[4].widget.options[1].text` | option The chance of at least one false find across the field is 0.0459 | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[3].parts[4].widget.options[1].why` | That is the share of finds that are false. With 380 independent nulls at 0.0019 each, the chance of at least … | correct | read against the option or slip value it answers; S |
| `items[3].parts[4].widget.options[2].text` | option Each find is false with chance 0.0019, the null pass chance at this bar | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[3].parts[4].widget.options[2].why` | 0.0019 is the chance that a null passes, not the share of finds that are false. | correct | read against the option or slip value it answers; S |
| `items[3].parts[4].widget.options[3].text` | option The bar has removed every false find, so none is expected any more | correct | recomputed from the mistake its feedback line names (p3.*, mc.bh.not.fwer) |
| `items[3].parts[4].widget.options[3].why` | 0.722 false finds are still expected, and one or more happens in about half of all fields. | correct | read against the option or slip value it answers; S |
| `items[3].parts[4].feedback.correct` | False finds are about 4.6% of the finds. Yet 380 nulls at 0.0019 each give at least one with chance $1 - 0.99… | correct | read against the option or slip value it answers; S |
| `items[3].parts[4].feedback.generic` | Not quite. A share of finds and the chance of at least one false find are different things. | correct | read against the option or slip value it answers; S |
| `items[3].parts[4].feedback.byKey.fwer` | That is the share of finds that are false. With 380 independent nulls at 0.0019 each, the chance of at least … | correct | read against the option or slip value it answers; S |
| `items[3].parts[4].feedback.byKey.per-find` | 0.0019 is the chance that a null passes, not the share of finds that are false. | correct | read against the option or slip value it answers; S |
| `items[3].parts[4].feedback.byKey.none` | 0.722 false finds are still expected, and one or more happens in about half of all fields. | correct | read against the option or slip value it answers; S |
| `items[3].parts[4].explain.text` | A false share is an average over finds. It does not say that no false find occurs: with so many nulls, one or… | correct | S; figures recomputed (p3.*, mc.bh.not.fwer) |
