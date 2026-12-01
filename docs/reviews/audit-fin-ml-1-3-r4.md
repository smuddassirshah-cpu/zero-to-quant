# Concept audit, round 4 (blind): fin-ml levels 1 to 3

Blind commit: `7f8411e` (branch `audit-s15-fin-ml-r4`). Auditor: Fable, with no sight of the earlier reviews, audits, ledgers, author reports or the inbox until the ledger, the scripts and the findings below were committed.

## Files read

All 21 content files of the three levels, every string and every key: `l1-fixed-horizon` to `l12-end-to-end` (12 lessons, 136 screens, 45 quiz items), `review-1` to `review-3` (25 items), `homework-1` to `homework-3` (24 items, 2 long-form and 1 performance task), `problems-1` to `problems-3` (12 items, 55 parts). The course has no fluency files. Stage 2 (`app/content/curriculum.json`, topic 2.1), so the ledger is the full one.

## Sources

- López de Prado, *Advances in Financial Machine Learning* (AFML): ch.3 §3.2 to 3.7 (fixed horizon, triple barrier, meta-labelling), ch.4 §4.2 to 4.5 (concurrency, uniqueness, sequential bootstrap), ch.5 (fractional differencing), ch.7 (leakage, purging), ch.10 §10.3 to 10.5 (bet sizing, averaging active bets, discretisation), ch.14 §14.7 (PSR, DSR).
- Bailey and López de Prado (2012), "The Sharpe ratio efficient frontier"; Bailey and López de Prado (2014), "The deflated Sharpe ratio"; Mertens (2002) and Lo (2002) for the standard error of a Sharpe ratio.
- Kelly (1956); Thorp (2006), "The Kelly criterion in blackjack, sports betting and the stock market", §2.
- Hamilton, *Time Series Analysis*, ch.3 §3.1; Tsay, *Analysis of Financial Time Series*, ch.2 §2.1; Hosking (1981); Lo and MacKinlay (1988); MacKinnon (2010) critical values.
- Grinold and Kahn, *Active Portfolio Management*, ch.14 and ch.16; Almgren, Thum, Hauptmann and Li (2005) for square-root impact.
- pandas 2.2.3 documentation and behaviour (`rolling(center=True)`, `rank`, `merge_asof`, `pct_change`), checked by running it.

## Ledger and scripts

- Ledger `docs/reports/audit-fin-ml-1-3-r4-ledger.md`: 3,557 rows. Correct 3,545, wrong 1, imprecise 11, misleading 0, unverified 0. The 11 imprecise rows carry 10 findings (finding 11 has three sites; findings 3 and 4 share one row).
- Concepts script `docs/reports/fin-ml-L1-3-concepts-r4.py`: 150 checks, each reading the JSON at its path. 145 pass and 5 fail; the 5 failures are findings 1, 2, 3, 5 and 6. Exit 1.
- Order replay `docs/reports/fin-ml-L1-3-order-r4.mjs`: all 39,916,800 orders of the l12 plan through the grading logic of `app/js/engine/widgets/order.js`. Exit 0.
- Monte Carlo and quadrature in the concepts script (fixed seeds): the naive against the uniqueness standard error on 300 simulated label sets (true sd of the hit share 0.0433, naive se 0.0161, uniqueness se 0.0423: the naive figure is 2.7 times too small and the rule of thumb is within 3%); the Sharpe standard error for normal and for skewed returns (40,000 samples each: simulated 0.1338 and 0.1570 against the formula's 0.1331 and 0.1529); the one-day leak on 300 fresh seeds (honest mean 50.4%); the fixed ±1.5% barriers of l2 quiz 3 (40,000 paths: 24% of calm paths touch within 5 days, 86% of wild ones within 2); the variance ratio on a walk and on noise; the range of the $d = 0.4$ feature on 40 fresh seeds (median 1% of test values outside the training range); exact $E[\max]$ of 2, 10 and 100 normals by quadrature.
- Code widgets: `grade-all --code --file` on the 15 files with code, under Pyodide from the local CDN: 46 Python widgets, 0 failures. Every mutant first fails the test it declares.

## Verdict

| severity | serious | minor | total |
|---|---|---|---|
| wrong | 0 | 1 | 1 |
| imprecise | 0 | 10 | 10 |
| misleading | 0 | 0 | 0 |
| total | 0 | 11 | 11 |

No definition, theorem, method or graded number is wrong. Every printed figure recomputes at its printed precision except the one in finding 2, which is hedged with "about". The one `wrong` is a closing sentence that contradicts its own screen's window formula. The fix-pass read of the round 3 fix found no `wrong`.

## What was checked

- Every key, slip value, accept line, wrong option, hint, why, explain and feedback line: one ledger row each. Every graded number and every slip was recomputed from the mistake its line names.
- Every printed figure of the seeded series (label counts, shares, hit rates, slopes, Sharpe ratios, turnovers, variance ratios, correlations, window lengths, ADF choices) was rebuilt from the generators in the files' own preludes. The course was searched for every other sentence that quotes the same figure: 229 and 31% (l1), 62.9% (l1 screens 8 and 9), 971 and 155.9 (l2, l4, homework-1), 0.549, 0.724, 0.406 and 192 trades (l3 screens 5, 6, 9 and quiz 3), 0.864 and 0.036 (l6 screens 0, 5, 6, 10, summary, quiz 0), 54.2% and 66.2% (l8 screen 8 and summary), 1.178, 0.431, −0.313 and −1.765 (l10 screens 4 and 10, l12 screen 5, homework-3), 0.2757, 0.4082 and 271 (l12, review-3, homework-3), 0.0945, 0.0365 and 0.9952 (l11 screens 1, 4, 8, 9 and quiz 3). All agree.
- The l12 order item: 3 orders accepted, the same 3 that respect the stages' real dependencies (features may come before the labels, between labels and split, or after the split). The two `byKey` lines are true of every order that reaches them: `model` is the key of 4,044,240 refused orders and in each the model sits before the features or the split; `split` is the key of 4,037,040 and in each the split sits before the labels. The other 31,835,517 refused orders show the generic line, which is true of any refused order.
- The `byKey.test-N` lines (only homework-2 `items[7]` has them): tests 1 to 9, 11, 13 and 14. Each line was replayed with the wrong program that makes the mistake it names, under Pyodide by `grade-all --code` and again natively in the concepts script. Each wrong program first fails the test whose line names its mistake. No `byKey.error` line exists in the course.
- Conventions: simple against log returns (stated in each prelude), sample sd with `ddof=1` (stated where used), 252 days, kurtosis as full kurtosis (stated, with the SciPy trap), cost a side per unit traded, time-out labelled 0 (see finding 4 for the one silent exception), window ends (see findings 1 and 9).
- Cross-course pointers: validation lessons 5, 7, 10 and 12, stat-learning lessons 12, 13 and 14, limits-thm lesson 12, ensembles lessons 4 and 7, conditional lesson 26, testing lesson 11 (1.12, seed 77, $\sqrt{2\ln N}/\sqrt T$), microstructure lesson 6, the momentum replication course, ARMA lesson 3, and the topic 2.1 exit line in `curriculum.json`. All point where they say.
- Empirical claims with seeds: l6's "0.864" is scoped to "our seeded walk" each time it is printed, and the lesson itself shows seed 11 keeping 0.529. l8's honest edge is given with its 300-seed mean. l3's 36% and l4's weights are stated for the lesson's series.

## Fix-pass read (round 3 fix)

`git diff 6365945..475af15 -- app/content/courses/fin-ml/`, content strings only. 18 changed claims: 18 correct, 0 wrong.

| site | claim | verdict | basis |
|---|---|---|---|
| l12 `screens[0].widget.after` | precedence rules replace the single exact order | correct | 11! orders replayed: 3 accepted, 3 valid, 0 disagreements |
| l12 `screens[0].widget.lines[8].text` | "Charge costs on the sized positions, at levels fixed before any P&L is seen" | correct | costs act on changes in position (l10 screen 8), so the stage needs sizes |
| l12 `screens[0].hints[2].text` | "One valid order: question, data, labels, features, …" | correct | it is one of the 3 accepted orders |
| l12 `screens[0].feedback.generic` | "Each stage needs the output of an earlier one." | correct | true of every refused order: a refused order has a stage before one it needs |
| l12 `screens[0].feedback.byKey.split` | "The split needs the labels first: the purge depends on how far each label reaches." | correct | AFML ch.7 §7.4.1; reached only when the split sits before the labels (replay) |
| l12 `screens[0].explain.text` | "labels and features need data, the split needs labels (for purging), sizing needs calibrated probabilities" | correct | matches the `after` rules line by line |
| l12 `screens[3].prose` | "±3%, fixed because this series has one volatility" | correct | `make_prices` has one `s_eps = 0.01`; l2 screen 5 gives the reason fixed barriers fail otherwise |
| l12 `screens[3].prose` | "Purged 90-day walk-forward test blocks start after day 300." | correct | blocks start at row 300 of the usable days, which is day 320; 271 test days |
| l2 `screens[5].widget.options[2].why` | "0.5% of wild ones, 1 in 220" | correct | 1/220 = 0.4545%; check `l2.S5.why.noise` (the phrase "days' noise" on this line is older: finding 11) |
| l2 `screens[5].hints[2].text` | "Wild: 0.005, 1 label in 220." | correct | 0.004545 to 3 places |
| l2 `screens[5].feedback.byKey.same` | "66% of calm labels time out and 0.5% of wild ones" | correct | 0.6591 and 0.0045 |
| l2 `quiz[3].prose` | "with a 5-day limit" | correct | with the limit stated the key holds: 24% of calm paths touch in 5 days, 86% of wild ones in 2 (`l2.quiz3.mc`) |
| l5 `screens[8].widget.options[0].why` | "under 1% for twelve years and 2.8% over the two years after" | correct | chart data: mean 0.45% over 2010 to 2021, 2.81% over 2022 to 2023 |
| l5 `screens[8].explain.text` | "it rose from under 1% to 5.25% within two years" | correct | 0.25% in January 2022, 5.25% in October 2023 |
| l9 `screens[1].explain.text` | "slope about 1.6 against 2 for $2p - 1$" | correct | $dm/dp = 2\varphi(0)/0.5 = 1.596$ at $p = 0.5$ |
| review-3 `items[7].widget.options[1].why` | "nearly double, where growth is under a fifth of Kelly's" | correct | $g(0.30)/g(0.16) = 0.184$ at $p = 0.58$ |
| review-3 `items[7].explain.text` | "Near twice Kelly, growth falls to under a fifth of its best." | correct | same ratio, 0.184 |
| homework-3 `items[6].feedback.correct` and `items[7].widget.model` | "all five runs"; "The ±3% barriers are fixed, which is safe only because the noise never changes." | correct | the tests use five (seed, cost) runs; one `s_eps` in the generator |

## Findings

Pattern: `N. file | JSON path | severity, serious or minor | problem | evidence and basis | exact fix`.

1. `l4-overlapping-labels.json` | `screens[9].explain.text` | wrong, minor | The last sentence says "Trading once every $h$ days gives that" (no overlap). Under this screen's own formula it does not. | The screen defines the window as $[s_i, e_i]$ with $c_t = \#\{j : s_j \le t \le e_j\}$, both ends included, as `concurrency` codes it. A time-out entered on day 0 covers days 0 to $h$; the next entry, on day $h$, covers day $h$ too, so $c_h = 2$ and both weights fall below 1. The lesson's own `concurrency([0, 10, 20], [10, 20, 30], 31)` returns 2 on days 10 and 20 (check `l4.S9.explain.every-h`). Entries $h + 1$ days apart give $c_t = 1$ throughout. | Replace the last sentence with: "Entering only on the day after the last trade closed gives that, at the price of far fewer labels."

2. `l2-triple-barrier.json` | `screens[5].explain.text` | imprecise, minor | "about 5.6 days each" gives one figure for two. | With barriers at $\pm 2\sigma$ the 220 calm entries hold 5.59 days and the 220 wild ones 5.70 (check `l2.S5.explain.sigma-days`). At the line's precision the wild half is 5.7. The other figures on the line (8.6, 2.9, 0.23, 0.20) are exact. | Replace "time-outs 0.23 and 0.20, about 5.6 days each." with "time-outs 0.23 and 0.20, holding 5.6 and 5.7 days."

3. `l12-end-to-end.json` | `screens[3].prose` | imprecise, minor | "AFML sizes are averaged over open bets" is not what the code does at the start of the test. | `np.convolve(size, np.ones(H) / H)[:len(size)]` divides the last 10 sizes by 10 from the first test day. On test days 1 to 9 only 1 to 9 bets are open, so the position is a tenth to nine tenths of the average of the open bets that l9 screen 6 and `average_active_bets` define (check `l12.S3.prose.open-bets`: 0.04, 0.08, 0.12 against 0.4, 0.4, 0.4). Homework-3's starter says it correctly: "averaged over the last h bets". | In the prose replace "AFML sizes are averaged over open bets, rounded to 0.1." with "AFML sizes are averaged over the last 10 days, rounded to 0.1."

4. `l12-end-to-end.json` | `screens[3].prose` | imprecise, minor | The study's labels break a convention the course states twice, without saying so. | l2 screen 2: "This course labels a time-limit exit $0$". review-1 `items[1]`: "This course gives a time-out 0 rather than the sign of its return." But `tb_label` in this screen's prelude returns `int(prices[t + h] > p0)` at the limit, the sign. Only the prelude's docstring and the homework-3 model answer say so. The binary label is a sound choice for a classifier (AFML §3.4 allows either); the gap is the unstated switch. | Insert after the first sentence of the prose: "A time-out takes the sign of its 10-day return here, so the label is binary."

5. `homework-3.json` | `items[4].widget.same` | imprecise, minor | The order item refuses valid orders. | The key lets only `sk`/`nv` and `em`/`se` swap: 4 orders. The lines themselves state these needs: the Sharpe and the moments need the P&L, the error needs the Sharpe and the moments, $E[\max]$ needs only $N$ and $V$, the DSR needs both. 30 orders respect them (check `hw3.I4.order`). A learner who works out the benchmark first, `pnl, nv, em, sr, sk, se, dsr`, is refused and told "Each step needs the outputs of the steps before it", which is true of that order. This is the defect class that l12 `screens[0]` was moved to `after` rules for. | Replace `"same": [["sk", "nv"], ["em", "se"]]` with `"after": {"sr": ["pnl"], "sk": ["pnl"], "em": ["nv"], "se": ["sr", "sk"], "dsr": ["em", "se"]}`. Replace the explain's second sentence with: "Any order that respects those needs is right: the benchmark can even come before the Sharpe." The `byKey.dsr` line stays true under the rules.

6. `homework-2.json` | `items[2].widget.same` | imprecise, minor | The order item refuses a leak-free order. | Only `p2`/`p3` may swap. Shifting each feature one day within each stock (`p5`) and then ranking across stocks by date (`p4`) uses the same past values and gives the same ranks on an unchanged universe; neither step lets later data in. The refused learner sees "Nothing that uses `shift` or `rolling` can come before the sort; nothing fitted can come before the split", which their order obeys (check `hw2.I2.order`). | Change `"same": [["p2", "p3"]]` to `"same": [["p2", "p3"], ["p4", "p5"]]`.

7. `homework-2.json` | `items[6].explain.text` | imprecise, minor | "Different stationarity tests weigh long memory differently" calls the VR rule a stationarity test. | Two of the three rules are ADF tests; the third is the variance ratio, which l6 `screens[5].explain` and the l6 summary call "a persistence rule, not a stationarity test" (Lo and MacKinlay 1988: it tests the random-walk hypothesis). | Replace the first sentence with: "Different rules weigh long memory differently, so they disagree."

8. `l3-meta-labelling.json` | `quiz[3].widget.options[2].why` | imprecise, minor | "Recall can only fall as we drop trades" overstates. | Recall is kept winners over all winners. A higher threshold keeps a subset, so recall cannot rise, but it is unchanged when every dropped trade was a loser. The item's own explain says it exactly: "recall cannot rise". | Replace the why with: "Recall cannot rise as we drop trades: no winner is added, and some may be lost."

9. `homework-3.json` | `items[6].prose` | imprecise, minor | The effective $n$ uses a window that differs from the lesson it cites, unsaid. | The prose cites "level 1, Overlapping labels". l4 screen 2 runs a label's window "from its entry day to its first-touch day, both included", and l2 quiz 2 gives the reason. The starter here says "label i spans test days i+1 .. i+h": 10 days, not 11. The key 28.0 is $280/10$; l4's convention gives $281/11 = 25.5$. Both are defensible (the fixed-horizon items of l1 and problems-1 use $t + 1$ to $t + h$), and the starter states its choice; the cross-reference is what misleads. | Insert after the second sentence of the prose: "Here a label's window is the $h$ days after its entry; lesson 4 also counted the entry day."

10. `l1-fixed-horizon.json` | `screens[5].prose` | imprecise, minor | "A typical five-day move, one standard deviation, is 1.24% … and 4.55%" reads as the measured sd of the five-day returns. It is the daily sd times $\sqrt 5$. | Daily sd of simple returns: 0.5545% calm, 2.0338% wild; times $\sqrt 5$: 1.24% and 4.55% (check `l1.S5.prose.typical`). The sd of the five-day returns on the 225 labelled rows of each half is 1.29% and 3.85%. The scaling rule is first stated on the next screen. | Replace the sentence with: "A typical five-day move, the daily sd times $\sqrt{5}$, is 1.24% in the calm half and 4.55% in the wild half."

11. `l2-triple-barrier.json` | `screens[5].widget.options[2].why`, `quiz[0].explain.text`, `quiz[3].widget.options[1].why` | imprecise, minor | "3.6 calm days' noise", "ten days' noise away" and "three calm days' noise" name multiples of the daily sd as days of noise. | Noise over $n$ days is $\sqrt n$ daily sds, as l1 screen 6 teaches and as quiz 0's own next sentence computes ($\sqrt{10} \times 1\% \approx 3.2\%$). So "ten days' noise" is 3.2%, not the 10% meant. The figures are right as multiples of the daily sd (2%/0.5545% = 3.6). | (a) `screens[5].widget.options[2].why`: "You treated 2% as the same target. It is 3.6 daily standard deviations when calm and 1 when wild. So 66% of calm labels time out against 0.5% of wild ones, 1 in 220." (b) `quiz[0].explain.text`, first sentence: "The barriers sit ten daily standard deviations away, and the trade has ten days." (c) `quiz[3].widget.options[1].why`: "The barriers are fixed in pounds per pound, not in noise. 1.5% is three daily standard deviations when calm and half of one when wild."

## Overlap with earlier reads

Read after the blind commit `270e6bf`: `audit-fin-ml-1-3.md` (round 1, 37 findings), `audit-fin-ml-1-3-r2.md` (14), `audit-fin-ml-1-3-r3.md` (8), and, searched for every site below, `review-2.1.md`, `review-holes-1.6-2.1.md` and `review-problems-fin-ml-1-3.md`.

| | count | which |
|---|---|---|
| found by this round only | 10 | findings 1 to 8, 10 and 11 |
| found by earlier reads only | 58 | the other 58 of the 59 audit findings of rounds 1 to 3; all fixed or settled before this round, and none reappeared |
| found by both | 1 | finding 9: round 1 finding 26 named "homework-3 h-study counts i+1 to i+h again" in its evidence; its fix changed only l2 quiz 2, so the homework site stayed |

Notes on the ten that are mine only:

- Finding 1, the one `wrong`: no earlier read names the sentence or the defect. It is new under the strict count.
- Findings 2 and 10: round 1 saw both sites and left them alone ("Checked and left alone": "about 5.6 days each: 5.59 and 5.70", and the "typical five-day move" as $\sqrt 5$ times the daily sd). I grade them `imprecise` because round 3's ruling on 0.4% against 0.4545% at the same screen sets the bar at the printed precision; neither is `wrong`, so the strict-count rule for a `wrong` passed under another reading does not apply.
- Finding 11: the same defect class as round 1 finding 25 ("two days' worth of noise" at `screens[4]` and `screens[8]`), at three sites that round did not name. Round 3's paste-ready fix for `screens[5]` carried the phrase forward. Two occurrences of the class in the reviews; an inbox bullet asks for a phrase lint.
- Findings 5 and 6: the same class as round 3 finding 7 (l12 order item), at two other order items no earlier read examined. Three occurrences of the class; an inbox bullet asks for a tool check.
- Findings 3, 4, 7 and 8: no earlier read names the site with this defect. Round 3 finding 8 is at the same path as findings 3 and 4 (l12 `screens[3].prose`) but concerns the fixed barriers.

New `wrong` that no earlier read found: 1 (finding 1), plus 0 from the fix-pass read. That is within the convergence rule's limit of one per three levels.

## Gates

At `270e6bf` (content unchanged from the blind commit `7f8411e`; this audit edits no content).

| gate | command | result |
|---|---|---|
| validator | `node tools/validate.mjs` | 0 errors (manifest restored, not committed) |
| number scripts | `node tools/run-number-scripts.mjs --python <venv> --only fin-ml` | 3 of 514 scripts, 3 passed, 0 new failures |
| concepts script, this round | `python docs/reports/fin-ml-L1-3-concepts-r4.py` | exit 1: 150 checks, 5 failing, each a finding (2, 1, 3, 5, 6) |
| order replay | `node docs/reports/fin-ml-L1-3-order-r4.mjs` | exit 0: 39,916,800 orders, 3 accepted, 3 valid, 0 disagreements |
| concepts script, round 1 | `python docs/reports/fin-ml-L1-3-concepts.py` | exit 0, 364 checks |
| concepts script, round 2 | `python docs/reports/fin-ml-L1-3-concepts-r2.py` | exit 0, 310 checks |
| concepts script, round 3 | `python docs/reports/fin-ml-L1-3-concepts-r3.py` | exit 0, 455 checks |
| code widgets | `node tools/grade-all.mjs --local-cdn <pkgs> --code --file <path>` on each of the 15 files with code (l1 to l12, homework-1 to homework-3) | exit 0 each, 46 Python widgets run, 0 failures |

Inbox: 2 bullets appended under "Raised later (audit fin-ml r4)" (order-widget accepted-set check; "days' noise" phrase lint).

Commit attribution: the messages end with the lines the session provides (CLAUDE.md), which name Claude Fable 5.2; the audit prompt's common rules name a different model on that line.
