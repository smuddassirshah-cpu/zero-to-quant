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

## Fix-pass read

Fable reader, branch `fpread14-numpy-pandas-1-3-r2` at `45f17b2`, diff `3a191f9..45f17b2` of the course folder only. Bases are my own runs: pandas 2.2.3 and NumPy 2.0.2 in the venv, pandas 2.2.3 under Pyodide 0.27.7 (`grade-all --code` and a scratch node harness that runs every hidden test on 14 codings per task), and pandas 2.3.3 and 3.1.2 installed in scratch for the version question.

| # | File, path | Claim | Verdict | Basis |
|---|---|---|---|---|
| 1 | `homework-2` `h-worst-returns` test 7 | Model passes; no-`ffill` program fails on a `fill_method` warning | imprecise | Pyodide: model passes 7 of 7, starter fails all, the mutant first fails test 7. One correct coding fails it: `df["close"] = df["close"].ffill()` then `df.pct_change()["close"]` warns because of the unfilled `volume` column (`DataFrame.pct_change`), with the right dates. See the note below. |
| 2 | `homework-2` `h-risk-summary` test 10 | Same check, with `worst` −0.0176 | imprecise | Pyodide: model passes 10 of 10, starter fails all, the mutant first fails test 10. Same false failure from the `volume` column. −0.0176 = 95.10 / 96.80 − 1 recomputed. |
| 3 | `homework-2` both new mutants, `test` 7 and 10 | A no-`ffill` program first fails the named test | correct | `grade-all --code` 0 failures and my harness, under pandas 2.2.3 only (see note). |
| 4 | `homework-2` mutant `symptom` "pct_change pads the gap by its deprecated default" | | correct | Warning text of 2.2.3: "The default fill_method='pad' in Series.pct_change is deprecated". Field is not shown on the page (AUTHORING, engine pass 7). |
| 5 | `homework-2` `how`: 7 hidden tests, 10 hidden tests | | correct | Counted: 7 and 10. |
| 6 | `homework-2` `byKey` `test-7` and `test-10` | "Without `ffill` first, it fills the gap by itself, a default pandas has deprecated and will remove." | imprecise | True of the named program on 2.2.3. The same line is shown to two codings it does not describe: `pct_change(fill_method="ffill")`, with or without an earlier `ffill` (a different warning, not a default), and the row 1 coding, which did call `ffill`. |
| 7 | `homework-2` fills task `explain` | "a slice in `.iloc` or plain brackets counts positions, but one whole number in plain brackets, as in `s[3]`, is a label" | imprecise | On index `[3, 2, 1, 0]`: `s[3]` is the label 3, `s[1:3]` takes positions 1 and 2. The old text carried "on whole-number labels"; without it the claim is false on 2.2.3 for a date index, where `s[3]` is position 3 with a `FutureWarning`. |
| 8 | `l1-not-lists` `summary.ideas[1]` | Different lengths raise `ValueError`, unless one array holds a single element, which is reused | correct | `np.array([1.,2.,3.]) + np.array([10.])` gives `[11. 12. 13.]`; lengths 3 and 2 raise `ValueError`. NumPy "Broadcasting", general rules. |
| 9 | `l10-rolling` ladder prose | "scaled to a year by $\sqrt{252}$: a year has about 252 trading days" | correct | Hull, section 15.4, uses 252. The old text called $\sqrt{252}$ the day count. |
| 10 | `l11` `month_end_closes` mutants `mean` and `first`, both `test` 1 | | correct | Mine: `mean` gives `[12.14, 12.28, 12.59]`, `first` gives `[12.22, 12.18, 12.4]`; both first fail test 1; model passes 6 of 6. |
| 11 | `l11` `byKey` `test-1` | "12.14 or 12.28 means `mean`; 12.22 means `first`" | correct | Same run. The floats are 12.135000000000002 and 12.285 (stored just below), so 12.14 and 12.28. |
| 12 | `l7` `clean_prices` mutants `bfill`, `interpolate`, `dropna()`, all `test` 1 | | correct | Mine: `[12.55, 12.31, 12.62, 12.62, 12.44]`, `[12.55, 12.31, 12.465, 12.62, 12.44, 12.44]`, `[12.55, 12.31, 12.62, 12.44]`; each first fails test 1; model passes 8 of 8. |
| 13 | `l7` mutant symptoms "each gap takes a later close", "each gap uses a later close" | | imprecise | The last gap, 11 March, has no later close: `bfill` leaves it NaN and the row is dropped, `interpolate` pads it with 12.44. Only the 6 March gap uses a later close. Not shown on the page. |
| 14 | `l7` `byKey` `test-1` | "12.62 on 6 March means `bfill` and 12.465 means `interpolate`, which both use a later price. Missing rows mean `dropna()` without `subset`." | imprecise | Values right; 12.465 = (12.31 + 12.62) / 2. But `bfill` also returns a missing row (five rows, 11 March dropped), so "missing rows" does not single out `dropna()`. Four rows does. |

Verdict: 0 wrong, 6 imprecise (rows 1, 2, 6, 7, 13, 14), 0 misleading.

### The no-`ffill` tests (rows 1 to 3)

- Is the no-`ffill` program wrong by what is taught? Yes, by the task: both prose texts say to forward-fill, and `l7` teaches `ffill` as the step before returns. No lesson names `fill_method` or the warning, so the `test-N` line is the only place the learner meets it. On 2.2.3 the program's output is identical on every other test, so a warning check is the only test that can tell it apart; no value test can.
- Correct codings, pandas 2.2.3 under Pyodide, both tasks: `ffill` then `pct_change()`, `ffill` then `pct_change(fill_method=None)`, `ffill` then `close / close.shift(1) - 1`, `ffill` then `diff() / shift(1)`, whole-frame `df.ffill()`, `fillna(method="ffill")`, and `ffill().dropna()` first all pass. Three fail on the warning: `ffill` on `close` then frame-wide `df.pct_change()["close"]` (a false failure; `l13` teaches frame-wide `pct_change`), and `pct_change(fill_method="ffill")` with or without an earlier `ffill` (defensible: deprecated, and a `ValueError` on pandas 3).
- A program that calls `warnings.simplefilter("ignore")` inside the function and skips `ffill` passes. Not worth a test.
- Versions. pandas 2.3.3: same as 2.2.3 on all rows. pandas 3.1.2: the pad default is gone, `pct_change` warns nothing and leaves NaN, so the no-`ffill` program fails on values instead: `worst_returns` first fails test 1 (also 4, 6, 7), `risk_summary` first fails test 5 (also 7) and passes test 10. The model passes all tests on all three versions. So the tests never pass a no-`ffill` program and never fail the model on any version, but on pandas 3 both `mutants` entries would report `mutant-wrong-test` (first fail 1 and 5, not 7 and 10), the `test-10` line would be unreachable, and "will remove" would be stale. Add that to the Pyodide upgrade notes; nothing to change now.

### Paste-ready fixes

1. Rows 1 and 2, `homework-2`, tests 7 and 10: drop the `volume` column from the setup text only. Replace the `text = ...` line of both setups with
   `text = "date,close\n2024-04-12,96.40\n2024-04-11,\n2024-04-10,95.10\n2024-04-09,96.80\n2024-04-08,95.10\n2024-04-05,94.00\n"` (JSON-escaped as the other tests are). Checked on 2.2.3: model and the `ffill`-then-frame coding pass, no-`ffill` Series and frame codings still fail on the warning, expected values unchanged.
2. Row 6, `test-7` (and `test-10` with its number): "Test 7 expects no `fill_method` warning from `pct_change`. Call `ffill` on the closes first and give `pct_change` no fill option. Its own gap filling is deprecated and pandas will remove it."
3. Row 7: "`.loc[a:b]` slices by label and keeps both ends; a slice in `.iloc` or plain brackets counts positions, but on these whole-number labels `s[3]` is a label."
4. Row 13: symptoms "bfill: the 6 March gap takes a later close" and "interpolate: the 6 March gap uses a later close".
5. Row 14, last sentence: "Four rows mean `dropna()` without `subset`."

Outside the diff: `h-risk-summary` has no test with a missing latest close, so `last` never separates a filled from an unfilled `close`; the prose does not say which is wanted, so this is a prose gap, not a test gap.

## Follow-up fix

Opus fixer, branch `fix14b-numpy-pandas-1-3` from `c8adec1`. Input: the six `imprecise` rows of the fix-pass read. Bases are my own runs of every hidden test on 15 codings per task, pandas 2.2.3 natively and under Pyodide 0.27.7, plus `grade-all --code`.

- Row 1. fixed | `h-worst-returns` test 7 setup now reads a `date,close` file with the same closes, so `ffill` on `close` then frame-wide `df.pct_change()["close"]` passes all 7 tests. No-`ffill` codings, Series and frame-wide, still first fail test 7 on the pad-default warning; expected value unchanged. This test was added in this session's round 2 fix and is not merged.
- Row 2. fixed | Same change to `h-risk-summary` test 10: the frame-wide coding passes 10 of 10, both no-`ffill` codings first fail test 10; −0.0176 = 95.10 / 96.80 − 1 unchanged. Model passes and starter fails on both tasks.
- Row 6. fixed differently | `test-7` and `test-10` now read "expects no `fill_method` warning from `pct_change`. Call `ffill` on the closes first, and leave `fill_method` out or set it to `None`. The gap filling inside `pct_change` is deprecated, and pandas will remove it." It covers the pad default and `fill_method="ffill"`, which raise the two 2.2.3 `FutureWarning` texts ("The default fill_method='pad' ..." and "The 'fill_method' keyword being not None ..."). It no longer tells a coding that did call `ffill` that it did not.
- Row 7. fixed differently | Explain now scopes both clauses: "on these whole-number labels a slice in `.iloc` or plain brackets counts positions, but one whole number in plain brackets, as in `s[3]`, is a label." On index `[4, 3, 6, 2]`, `s[3]` is 20.0 (label 3), `s[1:3]` and `s.iloc[1:3]` give `[20.0, 30.0]`, `s[1]` raises `KeyError`, with no warning (pandas "Indexing and selecting data", the `[]` rules).
- Row 13. fixed | Symptoms now name the 6 March gap. `bfill` gives `[12.55, 12.31, 12.62, 12.62, 12.44]` (11 March has no later close, stays NaN and is dropped); `interpolate` gives 12.465 on 6 March and pads 11 March with 12.44.
- Row 14. fixed | "Four rows mean `dropna()` without `subset`." `dropna()` returns `[12.55, 12.31, 12.62, 12.44]`, four rows; `bfill` returns five, so "missing rows" did not single it out.

No key, slip, tolerance or pre-existing test changed; only the setups of the two tests added in round 2. Concepts script unchanged (its `h2.fills.explain` pin still holds).

Gates: validator 0 errors (6,443 warnings, unchanged; no `shown-arithmetic` or `float-example` on the two files); voice scan 35: 0 and 0; `numpy-pandas-L1-3-concepts-r2.py` 1,052 checks, 0 failing; `run-number-scripts --only numpy-pandas` 5 of 5 passed; `grade-all --code --file` on `homework-2` and `l7-gaps`: 0 failures; playthrough of both files desktop and `--mobile`: all passed.

## Fix-pass read (follow-up fix)

Fable reader, branch `fpread14b-numpy-pandas-1-3` at `3dd439d`, diff `c8adec1..3dd439d` of the course folder only. Bases are my own runs: pandas 2.2.3 in the venv, pandas 2.2.3 under Pyodide 0.27.7 through `tools/code-runner.mjs` (scratch `numpy-pandas-1-3-fpread/b_try.mjs`, `b_num.py`). `grade-all --code --file` on `homework-2` and `l7-gaps`: 0 failures each.

| # | File, path | Claim | Verdict | Basis |
|---|---|---|---|---|
| 1 | `homework-2` `h-worst-returns` test 7 setup (file now `date,close` only) | Expect `([], ['2024-04-10', '2024-04-11', '2024-04-08'])` | correct | Venv: returns 0.011702, 0.017876, −0.017562, 0.0, 0.013670; three smallest are 10, 11 and 8 April. Pyodide: model passes 7 of 7, starter fails, the no-`ffill` mutant first fails test 7 with `The default fill_method='pad' in Series.pct_change`. |
| 2 | Same test, correct codings | Any correct program passes | correct | Pyodide, six codings pass: `ffill` then `pct_change(fill_method=None)`; whole-frame `df.ffill()`; `df["close"] = ...ffill()` then `df.pct_change()["close"]` (no volume column left to warn); `close / close.shift(1) - 1`; `diff() / shift()`; `fillna(method="ffill")` (its warning has no `fill_method` in it). |
| 3 | Same test, wrong codings | Each wrong program fails, at the test whose line fits | correct | Pyodide: no `ffill` (Series or frame `pct_change`), `fill_method="ffill"` alone, and `ffill` plus `fill_method="ffill"` all first fail test 7. `fill_method=None` with no `ffill`, `fillna(0)`, `dropna` and `bfill` first fail test 1. |
| 4 | `h-worst-returns` `byKey.test-7` | No `fill_method` warning expected; call `ffill` first; leave `fill_method` out or set it to `None`; the fill inside `pct_change` is deprecated and will be removed | correct | Row 3: every program that reaches this line is cured by the stated advice; `ffill` plus `fill_method="ffill"` still warns (`The 'fill_method' keyword being not None ...`), so "out or `None`" is needed and true. pandas 2.1 whatsnew, Deprecations: default `fill_method` and non-`None` values deprecated; enforced in 3.0. |
| 5 | `h-risk-summary` test 10 setup (file now `date,close` only) | Expect `([], -0.0176)` | correct | 95.10 / 96.80 − 1 = −0.017562, rounds to −0.0176 (venv and by hand). Pyodide: model passes 10 of 10, starter fails, the no-`ffill` mutant first fails test 10. Three correct codings pass, the frame `pct_change` one included. |
| 6 | `h-risk-summary` `byKey.test-10` | Same three sentences as row 4 | correct | Pyodide: no `ffill`, `fill_method="ffill"` alone and `ffill` plus `fill_method="pad"` all first fail test 10 with a `fill_method` warning and −0.0176; the advice cures each. |
| 7 | `h-fills-report` `explain.text` | On these whole-number labels a slice in `.iloc` or plain brackets counts positions, but `s[3]` is a label | correct | Venv, index `[4, 1, 6, 2, 3]`: `s[1:3]`, `s.iloc[1:3]` and `df[1:3]` give ids 1, 6 (positions); `s.loc[1:2]` gives 1, 6, 2; `s[3]` gives the row labelled 3. The qualifier is needed: on a float index `s[1:3]` slices by label, on a text index `s[1]` is a position (deprecated). |
| 8 | `l7-gaps` screen 11 mutant symptom | `bfill`: the 6 March gap takes a later close | correct | Venv: `[12.55, 12.31, 12.62, 12.62, 12.44]`; only 6 March has a later close, the 11 March gap stays empty and is dropped. First fails test 1 (`grade-all`). |
| 9 | `l7-gaps` screen 11 mutant symptom | `interpolate`: the 6 March gap uses a later close | correct | Venv: 6 March becomes (12.31 + 12.62) / 2 = 12.465; 11 March takes 12.44, the close before it. First fails test 1. |
| 10 | `l7-gaps` screen 11 `byKey.test-1` | Four rows mean `dropna()` without `subset` | correct | Venv: `ffill` then `dropna()` leaves 4 rows (4, 5, 7 and 11 March); the model keeps 6, `bfill` 5, `interpolate` 6, so four rows names that slip alone. 12.62 and 12.465 on 6 March recomputed in rows 8 and 9. |

Verdict: 0 `wrong`, 0 `imprecise`, 0 `misleading` in 10 rows. No fix needed inside the diff.

Outside the diff, one hole seen next to it:

- `homework-2` `h-risk-summary` `byKey.test-5`. A program with no fill that avoids the warning (`pct_change(fill_method=None)` with no `ffill`, vol 0.3005; or `dropna` on the closes, vol 0.2571) passes tests 1 to 4 and test 10 and first fails test 5, whose line speaks only of `ddof` and √252. Paste-ready line: `"test-5": "Test 5 expects 0.2273. A larger number, 0.3005 or 0.2571, means the gap was not forward-filled. Otherwise check `ddof`: pandas `std` divides by n − 1, and the annual factor is the square root of 252."` Two mutants would back it: the model with `close = df["close"]` and `pct_change(fill_method=None)`, and the model with `df["close"].dropna()`, both `"test": 5`.
