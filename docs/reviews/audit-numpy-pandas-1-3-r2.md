# Concept audit, round 2 (blind): numpy-pandas levels 1 to 3

- Commit read: `d3d6626` (round 1 and its fix pass are in this base). Branch `audit14-numpy-pandas-1-3-r2`.
- Scope: topic 1.1, Stage 1, full ledger. 13 lessons (`l1-not-lists` to `l13-joining-on-dates`), `review-1` to `review-3`, `homework-1` to `homework-3`. The course has no problem sets and no fluency sets on these levels.
- Blind: no earlier review, audit, ledger, concepts script or author report for this course was opened before the first commit of this file. The overlap section was filled afterwards.
- Ledger: `docs/reports/audit-numpy-pandas-1-3-r2-ledger.md`, 2,931 rows.
- Script: `docs/reports/numpy-pandas-L1-3-concepts-r2.py`, 1,038 checks, run with the venv Python (NumPy 2.0.2, pandas 2.2.3, the versions in Pyodide 0.27.7).
- Sources: NumPy User Guide (Broadcasting; Indexing on ndarrays; Random Generator) and the `numpy.std` reference; pandas User Guide (Indexing and selecting data; Copy-on-Write; Working with missing data; Windowing operations; Time series, resampling; Group by; Merge, join, concatenate and compare; Reshaping and pivot tables); McKinney, *Python for Data Analysis* 3e, ch. 5 and 6; Tsay, *Analysis of Financial Time Series* 3e, s. 1.1; Hull, *Options, Futures and Other Derivatives*, ch. 15.4; Casella and Berger 2e, s. 4.5 and 5.2; Chan, *Quantitative Trading*, ch. 3 (look-ahead); Granger and Newbold (1974); Working (1960); IEEE 754-2019 s. 5.11.

## Verdict

The three levels teach correct methods. Every graded key, slip value, printed output and canvas figure recomputes. Every code solution passes its hidden tests under the page grader, every starter fails, and every `mutants` entry first fails the test it names and has a `byKey` line for it. The hidden tests reject each method the lessons warn against: chained assignment (both forms, the second under copy-on-write), `bfill` and `interpolate`, `shift(-1)`, a same-day signal, a centred window, an unsorted newest-first frame and a return that crosses tickers.

Five findings, none of which changes a graded answer. One is `wrong` by the watch-list rule (a feedback line quotes two figures the learner never sees). One `imprecise` finding is serious: a rule about plain square brackets that is true of a slice and false of a single label.

| severity | serious | minor | total |
|---|---|---|---|
| wrong | 0 | 1 | 1 |
| imprecise | 1 | 2 | 3 |
| misleading | 0 | 1 | 1 |
| total | 1 | 4 | 5 |

Ledger verdicts: correct 2,926, wrong 1, imprecise 3, misleading 1, unverified 0.

## Findings

1. `l11-daily-to-monthly.json` | `screens[7].feedback.byKey["test-1"]` | **wrong, minor** | The line says "12.135 or 12.285 means `mean`". The starter ends `return me.round(2)`, so a learner who used `mean` is shown 12.14 and 12.28 in the failing row, and neither quoted figure appears. 12.285 also rounds down, because the float is just below it. | Evidence: `df["close"].resample("ME").mean().round(2).tolist()` is `[12.14, 12.28, 12.59]` under pandas 2.2.3; check `l11.s7 fb.test-1 '12.135 or 12.285 means mean'` fails in the script. Basis: watch-list rule, a line naming a mistake that gives another value. | Fix, paste-ready: `"test-1": "Test 1 expects `[12.05, 12.25, 12.66]`. 12.14 or 12.28 means `mean`; 12.22 means `first`."`

2. `homework-2.json` | `items[8]` (`h-fills-report`) `.explain.text`, second sentence | **imprecise, serious** | "`.loc[a:b]` slices by label and keeps both ends, while `.iloc` and plain square brackets on whole-number labels count positions." That is true of a slice only. One whole number in plain brackets is a label lookup: on the task's own frame `fills["value"][3]` is the fill with id 3, not the fourth row. The task is about ids that are whole numbers, so a learner carries the rule straight into the case where it fails silently. | Evidence: with index `[4, 3, 6, 2]`, `s[2]` is the value labelled 2 and `s[1]` raises `KeyError`, while `s[1:3]` takes positions 1 and 2; check `h2.fills.explain` fails. Basis: pandas User Guide, "Indexing and selecting data", the `[]` table (a scalar is a label, a slice of integers is positional). | Fix, replacing that sentence: "`.loc[a:b]` slices by label and keeps both ends. `.iloc[a:b]` counts positions, and so does a plain `[a:b]` slice, even on whole-number labels. One whole number in plain brackets, such as `s[3]`, is read as a label."

3. `l1-not-lists.json` | `summary.ideas[1]` | **imprecise, minor** | "Different lengths raise a `ValueError`." An array of length 1 combines with any length. Lesson 4 teaches the rule, but the summary line stays in the learner's notes as an "always". | Evidence: `np.array([1.0, 2.0, 3.0]) + np.array([10.0])` gives `[11. 12. 13.]`; check `l1.summary.ideas[1]` fails. Basis: NumPy User Guide, "Broadcasting", general rules. | Fix: "Two arrays of the same length combine position by position. Different lengths raise a `ValueError`, unless one array holds a single element, which is reused."

4. `l10-rolling.json` | `screens[4].prose`, first sentence | **imprecise, minor** | "A daily standard deviation is scaled to a year by $\sqrt{252}$, the number of trading days." The apposition calls $\sqrt{252}$ the number of trading days. 252 is; $\sqrt{252}$ is 15.87. | Basis: Hull ch. 15.4 (252 trading days a year, volatility per year is the daily figure times $\sqrt{252}$). | Fix: "A daily standard deviation is scaled to a year by $\sqrt{252}$: a year has about 252 trading days."

5. `l7-gaps.json` | `screens[11].feedback` (`generic`, and no `test-1` line) | **misleading, minor** | A learner who fills with `bfill` or `interpolate`, the look-ahead this lesson warns against, first fails test 1. There is no `test-1` line, so the reply is "Check the volumes and the rows before the first price", which names two causes that are not the mistake. The tests do reject the look-ahead; only the line misdirects. | Evidence: `bfill`, `interpolate` and `dropna()` each first fail test 1 natively and under Pyodide; check `l7.s11 a bfill ...` fails. | Fix, add to `byKey`: `"test-1": "Test 1 expects `[12.55, 12.31, 12.31, 12.62, 12.44, 12.44]`: each gap takes the close before it. 12.62 on 6 March means `bfill` and 12.465 means `interpolate`. Both use a later price."` Basis for the figures: `bfill` copies 7 March's 12.62; the straight line gives (12.31 + 12.62) / 2 = 12.465.

## Watch list

- **Numeric slips recomputed from the named mistake.** All 159 `wrong[]` values on the 68 numeric widgets recompute from the mistake their `byKey` line names, and each lies outside the key's band (`slip ...` checks). None is correct under a valid alternative method: where a convention decides the answer (252 days, simple returns, `ddof`), the item or its code states it.
- **Keys, accept figures and printed figures.** Every key recomputes; every "What does it print?" option was produced by running the code and comparing the text (`[1.1  0.99]`, `[101.   102.01  99.99]`, `0.5`, `12.445`, `0.026`, `0.005`, `6 1`). The model answers of the three long-form items recompute to every printed digit. No validator `[shown-arithmetic]` warning is raised on these files.
- **Canvas labels and positions.** Tap-region ids quoted in feedback (`r2c1`, `P-0-1`, `M-1-1` and so on) name the cells their lines describe. Slider captions (`l2` screen 0, `l9` screen 1, `l10` screen 0, `l11` screen 1, `l13` screen 1) match the values at every stop. The two seeded paths on `l4` screen 6 match `default_rng(7)` and `default_rng(8)` to the penny, and the rebased chart on `l13` screen 10 matches the test data. No canvas here has a dragged point.
- **Code widgets.** 47 widgets. `grade-all --code` under Pyodide 0.27.7: 0 failures. Own programs: 171 (wrong programs for each `test-N` line, correct alternatives, and probes), run in the script's copy of the page judge and again under Pyodide through `tools/code-runner.mjs`; the two agree on all 171. Each wrong program first fails the test whose line describes it, except where noted in finding 5. No wrong program passes every hidden test. No correct alternative fails one: `np.diff` returns, `unstack` and `pivot_table` for `pivot`, `np.where` and `mask` for the `.loc` write, compounding daily returns by month, a drawdown measured to the later trough, and text dates where the index is ISO text all pass.
- **Methods the lessons warn against.** Chained assignment: the starter of `loss_flags` fails test 1, and `df["flag"][mask] = -1` fails test 7, which runs under copy-on-write; the line "it warns today and writes nothing in pandas 3" is true under pandas 2.2.3 (`ChainedAssignmentError` warning, then no write with `mode.copy_on_write`). Look-ahead: `bfill`, `interpolate`, `shift(-1)`, an unshifted signal, `center=True` and unshifted holdings are each rejected in `clean_prices`, `worst_returns`, `risk_summary` (test 7), `log_returns` (test 3), `daily_pnl`, `moving_average` (test 3), `rolling_vol`, `ma_strategy`, `book_pnl` and `trend_returns` (tests 1 and 5). Dtype: the integer array on `l1` screen 4 stores 99 with no warning, and `prices *= 1.01` on `homework-1` raises `UFuncTypeError`; both as stated.
- **`byKey.error`.** Every `error` line says the code did not load. Errors raised at call time (a shapes error, `NameError` for an unquoted rule, `TypeError` from `pivot` or `normal`, `KeyError`, a missing file) are named in `test-1` lines, where they fire, and each is the exception the mistake raises.
- **Lesson pointers.** None in these files ("last lesson", "lesson N", "level N" do not occur).
- **Hypotheses and conventions.** Sample against population standard deviation is stated at first use (`l2` screen 5) and again where pandas differs. 252 trading days and the independence behind the square root rule are stated at first use (`l2` screen 9) and in `l10`. Simple returns are defined in `l1`, log returns in `l9`, and `l10` says which the volatility uses. Hit rate, drawdown, gross and net exposure and weights each carry their definition in the item. Three Monte Carlo checks back the empirical claims: the square root of time (20,000 years of 252 days), a same-day moving average signal earning a spurious gain on a random walk while the shifted one earns none (300 walks), and levels of independent random walks correlating while their returns do not (400 pairs).

Two observations that are not findings. `with_returns` on `l8` screen 10 also answers a look-ahead (`shift(-1)`) with its generic line only; the mistake is less central there. Several `test-N` lines describe their test without naming a mistake (`moving_average` test 5, `fills_report` tests 11 to 13); they are true as descriptions.

## Overlap with earlier reads

Read after the blind commit `c9f7df4`: `docs/reviews/audit-numpy-pandas-1-3.md` (round 1 audit and its fix pass), its ledger rows for the five paths below, `docs/reviews/review-numpy-pandas-1-3.md` (second reader and its fix pass), and the numpy-pandas performance-task reports.

Earlier reads raised 36 conceptual findings on these levels: 15 by the second reader and 21 by the round 1 audit (3 `wrong`). All 36 were fixed before the commit read here, so none could be found again; this round's script confirms the fixed text of each one that carries a figure or an error name.

| | count |
|---|---|
| Conceptual findings, this audit only | 5 |
| Conceptual findings, earlier reads only | 36 |
| Found by both | 0 |

`wrong` findings here that are new to every earlier read: 1 (finding 1). With the fix-pass read of round 1's fix (appended to `docs/reviews/audit-numpy-pandas-1-3.md`: 38 rows, 0 `wrong`), this round counts 1 `wrong` over three levels.

Notes on the gap.

- Finding 1 sits on a line two earlier reads handled. The text first read "12.13 or 12.29 means `mean`". The second reader (its finding 12) replaced it with "12.135 or 12.285", on the ground that "the function does not round". The starter at this commit ends `return me.round(2)`, and the round 1 audit confirmed the two figures as the monthly means without running the starter's last line. So the present error is an earlier fix, and neither figure a learner sees (12.14, 12.28) has ever been in the line. This is the reason the brief asks for a fix-pass read.
- Findings 2, 3, 4 and 5 are rows the round 1 ledger marks `correct`. Finding 2 is in the explanation of a performance task; round 1's finding 11 rewrote the `test-N` lines of the same task and its programs did not test a single-label lookup. Finding 5 is the other side of round 1's watch-list line "look-ahead programs each fail test 1 of their widget": it checked that `bfill` fails, not which line the learner then reads.
- Round 1's noted-not-counted program still passes at this commit and I did not find it blind: in `homework-2`, `worst_returns` without the `ffill` passes every hidden test, because `pct_change` pads gaps by itself in pandas 2.2.3. Checked after the read: the same holds for `risk_summary`. Outputs are identical on this version, so no test can separate them; it stays an inbox item, not a finding.
- This round wrote 171 programs against round 1's 189 and reached the same verdict on the tests: no look-ahead, chained write or wrong estimator passes, and no correct alternative fails.

## Gates

- `node tools/validate.mjs`: 0 errors, 6,442 warnings (course-wide; on these files only style and layout warnings and seven `[float-example]` notes on example rows).
- `node tools/run-number-scripts.mjs --only numpy-pandas`: 5 of 507 scripts, 5 passed, 0 new failures.
- `node tools/grade-all.mjs --file <each of the 19 files> --code --local-cdn <pkgs>`: 175 widgets checked, 47 Python code widgets run, 0 failures.
- `docs/reports/numpy-pandas-L1-3-concepts-r2.py`: 1,038 checks, 4 failing, exit 1. The four are findings 1, 2, 3 and 5 and stay failing until the content changes. Finding 4 is wording and has no check.
- Own programs under the page grader (scratch harness on `tools/code-runner.mjs`, Pyodide 0.27.7): 171 programs, 0 differ from the script's judge.
- No playthrough: content is unchanged.

## Fix pass

Opus fixer, branch `fix14-numpy-pandas-1-3-r2` from `3a191f9`. Bases are my own runs (NumPy 2.0.2, pandas 2.2.3 natively; Pyodide 0.27.7 through `grade-all --code`).

1. fixed | `month_end_closes` with `mean` returns `[12.14, 12.28, 12.59]` after the starter's `round(2)`. The audit's reason for 12.28 is off: the float 12.285 is just above the half, and NumPy shows 12.28 because 1228.5 rounds half to even. Line now quotes 12.14 and 12.28; `mutants` added for `mean` and `first` (both first fail test 1).
2. fixed differently | `s[3]` on index `[4, 3, 6, 2]` is the label 3, `s[1]` raises `KeyError`, `s[1:3]` and `df[1:3]` take positions 1 and 2 (pandas "Indexing and selecting data", the `[]` rules). Reworded inside one sentence so the explanation stays at three sentences.
3. fixed | `np.array([1., 2., 3.]) + np.array([10.])` gives `[11. 12. 13.]`; lengths 3 and 2 raise `ValueError` (NumPy "Broadcasting", general rules). Auditor's wording applied.
4. fixed | $\sqrt{252} = 15.87$, while 252 is the day count (Hull 15.4). Applied as "$\sqrt{252}$: a year has about 252 trading days."
5. fixed | `bfill` gives `[12.55, 12.31, 12.62, 12.62, 12.44]`, `interpolate` gives 12.465 = (12.31 + 12.62) / 2 on 6 March, and `dropna()` gives four rows; each first fails test 1. Added a `test-1` line naming all three and three `mutants` for them.

Open point, `homework-2` `ffill`: fixed by two added hidden tests, not by rewording. Both prose texts tell the learner to forward-fill and the explanations credit `ffill`, and the no-`ffill` program works only through `pct_change`'s deprecated `fill_method='pad'` default. pandas 2.2.3 warns about that default only when a gap follows the first price, so the new test (`h-worst-returns` test 7, `h-risk-summary` test 10) runs the function on the 11 April file inside `warnings.catch_warnings` and expects no `fill_method` warning, together with the usual result. Model passes, starter fails, the no-`ffill` program fails only the new test (native and Pyodide, recorded as `mutants`); `close / close.shift(1) - 1` and `pct_change(fill_method=None)` after `ffill` still pass. `pct_change(fill_method="ffill")` without a separate `ffill` also fails, as it is deprecated too. New `test-7` and `test-10` lines explain; "how" counts updated. No existing key, slip, tolerance or test changed.

Scripts: `numpy-pandas-L1-3-concepts-r2.py` checks `l1.summary.ideas[1]` and `h2.fills.explain` corrected, as each tested only the library fact and could never pass; now 1,052 checks, 0 failing. `numpy-pandas-L3-numbers.py` pinned the old "12.135 or 12.285" text; it now pins the new text and checks the rounded figures.

Gates: validator 0 errors (6,443 warnings, one new `O2-long-sentence` on finding 2's sentence); voice scan 35: 0 and 0; `run-number-scripts --only numpy-pandas` 5 of 5 passed; `grade-all --code --file` on the five files: 0 failures; playthrough of the five files desktop and `--mobile`: all passed.
