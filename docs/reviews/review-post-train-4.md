# post-train (Evaluation as statistics) L4: second-reader findings

Scope: the level 4 files in `app/content/courses/post-train/` at 507e4fe3 (lessons l13 to l16, `review-4`, `homework-4`, `problems-4`), the module `app/content/data/ai/post_ops_l4.py` and `docs/reports/post-train-L4-numbers.py`. Levels 1 to 3 were not read.
Method: statistics first, recomputed independently in the venv (SciPy, NumPy, statsmodels): standard errors, Wald and Wilson intervals, the design effect (checked on 20,000 seeded passages: 3.73 against 3.7), paired and independent standard errors, McNemar (chi-square and exact), family error, Bonferroni and Benjamini-Hochberg (the module against `multipletests` on 500 random lists, ties included: equal), n-gram overlap, judge debiasing, and the expected maximum of $N$ normals by quadrature against $\sqrt{2\ln N}$. Every module function run on its contract's edge cases ($n = 1$, all right, ties, empty lists, no discordant question, an item shorter than $n$, an empty subset). Number script run through the CI runner (1 of 1 passed, 2 s) and directly with `ZQ_NUMBERS_STRICT=1` (516 of 516 checks, strict coverage, 0 uncovered, 7 literals), then read for fiat, dead branches, typed operands and `shown_route`. `grade-all.mjs --file <f> --code --strict-feedback --local-cdn <pkgs>` on all 7 files, one at a time: 0 failures (6 Python widgets). 34 solutions of my own (33 wrong, 1 correct variant) run in CPython against each widget's prelude and hidden tests, exactly as the number script's harness does (appendix). `same-course-reuse.mjs --all`: no post-train error line. `voice-scan.py 35` on the course folder: 0 over 35 words, 0 explanations over three sentences, 0 doubled words; my own scan of the 7 files: no em-dash, no exclamation mark, no American spelling. Every stated number recomputed, every distractor against its `why`, every numeric band against its `wrong` bands (no overlap), and 19 keys re-derived from the rounded figures the screen prints.
Format: `path | screen/item | severity | what is wrong | fix`. Severity: error = wrong number, false claim or wrong grading; warning = weak test, loose claim or teaching issue; note = style or minor.

Counts: 2 errors, 11 warnings, 11 notes. Module: no wrong result; two contract notes for downstream callers.

Worst finding: the level teaches $\mathrm{SE}\sqrt{2\ln N}$ as about how far the best of $N$ equal scores sits above their true score, but it is an upper-end rule: the expected best of 12, 20, 50 and 200 independent normals is 1.63, 1.87, 2.25 and 2.75 standard errors, against 2.23, 2.45, 2.80 and 3.26. `validation` l12, the prerequisite, says exactly this ("averages a little under", "seldom passes"). In `problems-4` the final decision depends on it: subtracting the expected inflation leaves the judged win rate 2.03 standard errors above 0.5, not the keyed 1.43, so the "No" answer flips.

Wrong solutions: 33 tried, 10 survive (clustered errors with cluster ids that are not contiguous, twice; n-gram overlap over distinct n-grams, twice; a word-boundary-free substring search; Bonferroni over the wrong count; an empty subset returned as 0.0; two strict inequalities; `int(x) + 1` for `ceil`). Judge bias averaged over the wrong axis has no code widget; the numeric `noflip` slips catch it (l16 screens[6] 0.65, review items[9] 0.60, problems items[2].parts[0] 0.57).

## Module (`post_ops_l4.py` v1.0)

Added by 40fe37f2 and unchanged since (SHA-256 starts `f23f84718905`); pure Python. No widget imports it: every widget ships its data as literals in the prelude, and the number script checks those literals against the generators. No level 4 file uses `nt_ops_l4.py` or a t quantile.

| Function | Check | Result |
|---|---|---|
| `accuracy`, `accuracy_se` | NumPy `std/sqrt(n)`; $n = 1$, all right | exact; 0.0 at $n = 1$ and at all right; `[]` raises `ZeroDivisionError` |
| `wilson` | statsmodels `proportion_confint(method='wilson')` at 197 of 200 | exact (0.95683, 0.99489); 200 of 200 gives (0.98115, 1.0); 0 of 10 gives a low end of 2.8e-17, not 0 (harmless); `wilson(0, 0)` raises |
| `design_effect`, `make_clustered` | ICC of the Beta-Bernoulli generator is $1/(k + 1) = \rho$; 20,000 seeded passages of 10 | design effect 3.73 from the data against 3.7; `rho` 0 or 1 raises (generator only) |
| `clustered_se` | NumPy `bincount`; statsmodels CR1 rescaled to CR0; interleaved ids | exact; order-free (a dict, not runs) |
| `questions_needed` | SciPy `norm.ppf`; the slips one-sided (4,947) and one-score (3,140) | exact; `delta = 0` raises |
| `paired_diff`, `unpaired_se` | `ttest_rel`, NumPy `ddof=1` | exact; $n = 1$ raises `ZeroDivisionError`; all differences +1 returns $z = 0$ (see below) |
| `mcnemar`, `mcnemar_exact` | statsmodels `mcnemar(exact=False, correction=False)`; `binomtest` at 60 of 100, 7 of 10, 0 of 1, 5 against 5 | exact; $(0, 1)$ and 1.0 with no discordant question |
| `words`, `ngrams`, `overlap_share` | substring search on padded joined words; repeated n-grams; item shorter than $n$; the `llm-apps` L2 case (a 16-word story repeating its first 12 words) | exact; counted by position (0.6 on "a b a b a b" against {(a, b)}); 8 of 12 for `llm-apps`, as its l5 and review-2 state |
| `split_by_contamination`, `eval_report` | NumPy masks; empty subsets | exact; `nan` for an empty subset; `eval_report` with $n = 1$ raises |
| `family_error`, `bonferroni`, `benjamini_hochberg` | `binom.pmf`; `multipletests` on 500 random lists of 15 and on ties | exact and equal; `[]` gives `[]` |
| `selection_inflation` | quadrature for $E[\max]$ of $N$ normals | the formula as documented; it is not the expected maximum (finding 1); $N = 0$ raises |

- app/content/data/ai/post_ops_l4.py | `paired_diff` | warning | The contract "z = 0 when se is 0" also covers every difference being +1 (or −1): `paired_diff([1, 1, 1], [0, 0, 0])` returns `(1.0, 0.0, 0.0)`, a $z$ of 0 for the strongest possible evidence. The lesson only motivates the identical-models case. Harmless at the lesson's sizes, but `ai-safety` L2 may call it on small samples. | No change to the frozen file. Add to the report's contract line: "$z$ is 0 whenever all differences are equal, including all +1; check $\bar d$ before reading $z$".
- app/content/data/ai/post_ops_l4.py | `clustered_se`, `paired_diff`, `selection_inflation` | note | Edge cases for downstream callers: CR0 understates with few clusters (homework set 2 has 8 passages: CR1 is $\sqrt{8/7} = 1.069$ times larger); `paired_diff` and `eval_report` raise at $n = 1$; `selection_inflation` is the rule of thumb, not the expected best (finding 1). | Record in the report's contract section; no change to the module.

## Level 4 (Evaluation as statistics)

- app/content/courses/post-train/problems-4.json | items[2].parts[2], parts[3] | error | Part 3 asks "About how much does that choice inflate the win rate?" and keys $0.0246\sqrt{2\ln 12} = 0.0548$. The expected best of 12 independent equal scores sits 1.629 standard errors up, so the expected inflation is 0.0401. Part 4 then subtracts the inflation and asks whether the rate is still more than two standard errors above 0.5: with 0.0548 it is 1.43 ("No"), with the expected 0.0401 it is 2.03 ("Yes"). The keyed decision is an artefact of the upper-end rule. Twelve judge prompts scored on the same 400 pairs are also strongly correlated, which shrinks the true inflation further. | Make the decision robust: use 50 prompts. Factor $\sqrt{2\ln 50} = 2.7971$, inflation $0.0246 \times 2.7971 = 0.0688$, corrected 0.5212, 0.86 standard errors above 0.5 (the expected maximum, 2.249, gives 1.41: "No" either way). Reword part 3 "At most about how much can that choice inflate the win rate?" and the explain "Up to about 0.0688 of the 0.59 may be selection." Update the `factor` slip to 2.7971 and the part 4 options (0.5212, 0.86).
- app/content/courses/post-train/l16-judges-and-many-benchmarks.json | screens[7] prose, feedback.correct; screens[10] prose; screens[11] prose; summary.ideas[1]; review-4.json items[8] question | error | "The best of $N$ such scores sits about $\mathrm{SE}\sqrt{2\ln N}$ above their common true score" is false as an "about": the expected best of 20 is 1.87 SE (0.0295 here, not 0.0387, so not "nearly four points"), of 50 is 2.25 SE (0.0270 against the keyed 0.0336), and the best noise Sharpe of 200 over 4 years averages 1.37, not 1.63. `validation` l12, which this screen cites, teaches the same formula as a ceiling: "Their best Sharpe averages a little under", "The largest of $N$ standard normals seldom passes $\sqrt{2\ln N}$". `ai-papers` L3 builds on this level. | Keep the keys (the rule is what the screens compute) and change the claim. s7 prose: "The best of $N$ such scores rarely sits more than about $\mathrm{SE}\sqrt{2\ln N}$ above their common true score; on average a little less (`validation` l12)." s7 question: "At most about how much is the reported score inflated?" s7 feedback.correct: "...= 0.0387: up to four points of pure selection." s10: "adds up to about". s11: "would sit a little under". summary.ideas[1]: "inflates its score by up to about". review items[8]: "By at most about how much". Also the premise "20 checkpoints ... on one test set": their scores share the questions and are correlated, which lowers the inflation further; one clause in s7's explain would say so.
- app/content/courses/post-train/l16-judges-and-many-benchmarks.json | screens[2] prose, hints, explain; screens[8] options[1].why, hints[1]; screens[10] prose; quiz[0]; summary.ideas[0], formula.note; homework-4.json items[3] model and rubric[2] | warning | A "false win" is an improvement that is noise, but every test here is two-sided at 5% (1.96, then 2.81 and 3.02). Under no change a two-sided test gives a false *win* with chance 0.025 and a false significant result either way with chance 0.05; screens[0] itself counts a win only when the interval clears 0 upwards. So "Each test then has a 0.05 chance of a false win" and "at least one false win ... 0.6415" are off by the direction (1 - 0.975^20 = 0.397 for wins). Screens[8] adds "three wins in 20 is about what chance gives": at 0.05 a test, three or more false results have chance 0.075; at 0.025 a test, 0.013. The brief has the same wording ("false 'improvement'"), so the fix is wording, not numbers. | Say "false alarm" (a significant change either way) wherever the 0.05 or 0.6415 figure is used: s2 prose "Each test then has a 0.05 chance of a false alarm, a significant change either way." and keep 0.6415. s8 why: "Each might be; but 20 tests at 5% give one false alarm on average, and the card hides the 17 others." Apply the same word in s10, quiz[0], the summary and the homework model answer and rubric line.
- app/content/courses/post-train/l13-error-bars.json | screens[10] explain.text | warning | "$z = 1.90$ ... so a coin would do this well about one time in seventeen." One in seventeen is the two-sided tail (0.058). "Do this well", 140 or more of 250, is one-sided: 0.029 by the normal (one in 35) and 0.033 exactly (one in 30). The number script checks the two-sided figure and labels it two-sided. | "$z = 1.90$, under 1.96: a coin lands this far from 0.5, either way, about one time in seventeen." (No number changes.)
- app/content/courses/post-train/l15-has-it-seen-the-test.json | screens[7] options[1].why | warning | "The table shows copies that differ only in case, numbering and punctuation." Row 2 also drops the first word "By"; that is why its 5-gram overlap is 0.89, not 1, as the explain says, and hint 2 names "a missing word". | "The table shows copies that differ in case, numbering, punctuation and one dropped word."
- app/content/courses/post-train/homework-4.json | items[1] prose and table; l16-judges-and-many-benchmarks.json | screens[8] | warning | The invented names collide with real, published benchmarks: LawBench (Fei et al. 2023), MathBench (Liu et al. 2024), ChemBench (Mirza et al. 2024) and MedBench all exist. l16 labels them "(invented benchmarks)", but the homework's table attaches invented gains and standard errors to them with the label only in the `how`. A reader who knows LawBench will take the numbers as claims about it. | Use names that cannot be real: "Bench A" to "Bench H", or "Quill-Math", "Quill-Code" and so on, in both files and the homework tests' expected lists. Failing that, add "(invented benchmarks and figures)" to the homework prose.
- app/content/courses/post-train/review-4.json | items[3] | warning | The key 1.42 is $z = 1.4156$ rounded, 0.0006 from the rounding boundary, and the `nobar` slip (1.4128, keyed 1.41) moves $z$ by only 0.003. A learner who follows the given formula and writes $s^2 \approx 0.100$ (three places) gets 1.4142, types 1.41 and is told "You left out the $n\bar d^2$ term". The slip this item guards against is too small to grade at 2 places. | Ask for 3 places: answer 1.416 with `tol.abs` 0.001, `nobar` 1.413 with `tol.abs` 0.001; or keep 2 places and drop `nobar` (the shown route 0.02/0.01413 = 1.4154 stays inside either way).
- app/content/courses/post-train/l13-error-bars.json | screens[6] code (7 hidden tests); homework-4.json | items[0] code (8 hidden tests) | warning | Every test's cluster ids come in contiguous blocks, so a `clustered_se` that sums runs of equal ids with `itertools.groupby` passes both widgets (W02, W28). Real benchmark files are often not sorted by passage, and the contract takes ids in any order. | l13 test 8: `clustered_se([1, 0, 1, 1, 0, 0], [0, 1, 0, 1, 0, 1])` expect `0.11785113019775793` (groupby gives 0.2041); byKey `test-8`: "Test 8 has passages whose questions are not next to each other: sum by cluster id, not by runs." Homework test 9: with `idx = list(range(0, 60, 2)) + list(range(1, 60, 2))`, the report on `A1`, `B1`, `C1` and `Q1` reordered by `idx` gives `se_a` 0.06718548123582124 and `se_b` 0.03967460238079361 (groupby gives 0.0571). Update the `how` counts.
- app/content/courses/post-train/l15-has-it-seen-the-test.json | screens[5] code (8 hidden tests); homework-4.json | items[0] | warning | No test item repeats an n-gram, so counting over distinct n-grams (`set(ngrams(...))`) passes both widgets (W11, W24), though the lesson's formula and `llm-apps` L2 count by position ($L - n + 1$ windows). No test separates whole words from substrings either (W13). | l15 test 9: `overlap_share("a b a b a b", {("a", "b")}, 2)` expect `0.6` (distinct n-grams give 0.5). Test 10: `overlap_share("quarterly repo", {("the", "quarterly"), ("quarterly", "report")}, 2)` expect `0.0` (a substring search gives 1.0). byKey lines: "Test 9 repeats a window: count every position, $L - n + 1$ of them, even when two windows are the same." and "Test 10: compare whole words; 'repo' is not 'report'." Homework: an item "a b c d e a b c d e" against training text "a b c d e a" has share 0.5 by position (flagged) and 0.4 over distinct 5-grams (clean); add it to a small planted test.
- app/content/courses/post-train/l16-judges-and-many-benchmarks.json | screens[5] code, test 3 | warning | `bonferroni(PV, 0.05)` keeps one p-value whether $m$ is 8 or the number of p-values under 0.05 (3), so Bonferroni over the wrong count survives (W16). | Test 9: `bonferroni([0.01, 0.02, 0.5, 0.6], 0.05)` expect `[True, False, False, False]` (dividing by the 2 p-values under 0.05 gives `[True, True, False, False]`); byKey `test-9`: "Divide by every test run, $m = 4$, not only the ones that look significant."
- docs/reports/post-train-L4-numbers.py | line 182 | warning | "Two routes" for the hit-rate $z$: route B is `stats.binomtest(140, 250).proportion_estimate * 0 + (140 / 250 - 0.5) / math.sqrt(0.25 / 250)`, route A's formula with a SciPy call multiplied by 0. That is one route dressed as two. | Route B from a different tool: `statsmodels.stats.proportion.proportions_ztest(140, 250, value=0.5, prop_var=0.5)[0]` (1.8974).
- docs/reports/post-train-L4-numbers.py | whole script | warning | No `shown_route` call, although ENGINE-BACKLOG 1270 asks for one on every key whose screen prints rounded inputs. By hand, all 19 such keys land inside their bands from the printed figures: l13 screens[3] ($1.96 \times 0.0179$), [5], [8] ($0.985 + 1.96 \times 0.0086$), [10]; l14 screens[2] ($\sqrt{0.0997/1000}$), [3], [6], [8], [11]; l16 screens[7], [11]; review items[0], [3], [8]; homework items[4]; problems items[0].parts[2] ($0.03/0.00772$), items[1].parts[2], items[2].parts[1], parts[2]. | Add `lv.shown_route(...)` for each, with the printed inputs above and the exact ones as `exact_inputs`.
- docs/reports/post-train-L4-numbers.py | line 229 | note | `abs(99.6 / 999 - 0.0997) < 5e-5 and 1000 * 0.02 ** 2 == 0.4 or abs(1000 * 0.02 ** 2 - 0.4) < 1e-12` parses as `(A and B) or C`; C is always true, so the $s^2 = 0.0997$ check can never fail (it holds: 0.099700). | Parenthesise: `A and (B or C)`.
- docs/reports/post-train-L4-numbers.py | line 189 | note | The slip for l13 quiz[0] `var` is recomputed as `0.09 / 400 - 0.000025`, an offset that makes it equal the stored 0.0002. The stored band (±0.00005) already holds the true 0.000225. | `slip(L13, 'quiz.0.widget', 'var', 0.09 / 400)`, or store 0.000225.
- docs/reports/post-train-L4-numbers.py | run output; app/tools/numbers_lib.py | note | The run lists no typed-operand claims, yet the script has many (`abs(0.70 - 0.55 - 0.15) < 1e-12`, `(6 * 11 + 2 * 2) / 8`, `225 / 45 == 5.0`, `abs(1 - 0.58 - 0.42)`, `abs(0.3 / 20 - 0.015)`); the detector's pattern only matches a bare `a op b ==`. I checked each such claim's operands against its screen: all are the printed figures. | Engine item: widen the detector to claims whose comparisons contain only literals inside `abs(...)` and `and`/`or`.
- app/content/courses/post-train/l15-has-it-seen-the-test.json | screens[11] hints[1] | note | The hint "The years she looked at are contaminated" highlights `r1`, the 2022 to 2023 row she never saw. | Highlight `r0`.
- app/content/courses/post-train/l16-judges-and-many-benchmarks.json | screens[4] prose | note | Benjamini-Hochberg holds the expected share of false wins "at $q$"; it holds it at or below $q$ (exactly $q m_0/m$ under independence). | "holding the expected share of false wins among them at or below $q$".
- app/content/courses/post-train/l14-comparing-two-models.json | screens[10] prose | note | "Both use only the questions where the models disagree": the paired $z$ also uses $n$ (the agreeing questions enter as zeros). | "Both draw all their evidence from the questions where the models disagree."
- app/content/courses/post-train/l14-comparing-two-models.json | screens[7] explain.text, options[0] | note | "significant at 5%" for $z = 2.00$, while screens[4] shows the exact test at 0.0569. | "...= 2.00, significant at 5%, only just."
- app/content/courses/post-train/l16-judges-and-many-benchmarks.json | screens[7] feedback.generic | note | `$\mathrm{{SE}} \times \sqrt{{2\ln N}}$`: doubled braces, an f-string artefact (renders, but untidy). | `$\mathrm{SE} \times \sqrt{2\ln N}$`.
- app/content/courses/post-train/problems-4.json | items[2].parts[1] | note | The debiased rate averages two orders per pair, so each pair contributes 0, ½ or 1; $\sqrt{p(1-p)/n}$ is then an upper bound on its standard error, not the value. | "what is its standard error, at most?" or "about"; no number changes.
- app/content/courses/post-train/l15-has-it-seen-the-test.json | screens[5] code; l16 screens[5]; homework items[1]; l13 screens[6] | note | Untested corners (W15, W17, W33, W04): an empty subset returned as 0.0 instead of `nan`; strict `<` in Bonferroni and Benjamini-Hochberg; `int(x) + 1` for `ceil` (differs only when the count is a whole number). | Add `split_by_contamination([("a b c", 1)], "x y z", 2, 0.5)` expect `[1.0, nan]` to l15; the other three are acceptable.

## Checked and correct (no finding)

- Planner figures, two routes each: SE 0.01789, 0.00894, 0.01581; half-width 0.0351; design effect 3.7 and 1.92; paired SE 0.00998 ($z = 2.00$), independent 0.01754 ($z = 1.14$); McNemar 4.0, $p = 0.0455$; exact 0.0569; 0.6415; 0.0025 and 3.02; overlaps 0.7, 0.625, 0.4.
- Other figures: 6,280 (slips 3,140 and 4,947), 1,570; 0.0164 and the gap SE 0.023; Wald 1.0018, Wilson 0.9568 to 0.9949; 1.90; intervals $-0.0144$ to 0.0544 and 0.0004 to 0.0396; seeded 0.784, 0.772, 0.00927, 0.01858, ratio 0.499; run sd 0.004743 and 0.0021; 0.0182; 2.25 against 0.82; 5.0, 2.50, 5.71, 1.42; 0.33, 0.57, 1.00 for the unpublished question; 0.70 clean of 200; 1.00 and 0.89 for the reformatted rows; 0.6050, 0.3585; 8.75; ten benchmarks' gains, dashes and $z$ (three wins, two after 2.81); Benjamini-Hochberg 3 of 8 and 3 of 6; 0.55, 0.52, 0.59; 0.01 and 0.049; 0.4013; 0.002; homework 0.1167, $p = 0.0348$, 0.06, the five kept benchmarks at $q = 0.1$, 0.0175; problems 0.0098, 0.03, 3.89, 2.94, 0.7778, 0.7588, 0.0189 and 0.0371, 0.0246.
- Every distractor's value is its named slip applied once; no numeric band overlaps a `wrong` band.
- Brief coverage: every ladder, trap, edge case, transfer and code function the brief lists is present; the homework has the performance task (difficulty 5, 8 tests against 1 example), the Benjamini-Hochberg code item, the order item with 2 distractors and the 10-point longform. No real benchmark or paper is described beyond the brief; the canary screen names none.
- `llm-apps` L2 (l5, review-2) counts by position over $L - n + 1$ windows: consistent with `overlap_share`.


## Appendix: wrong solutions

Each source was run in CPython 3 with `ZQ_LIB`, the widget's prelude and its hidden tests, compared as the number script's `judge` does (relative 1e-9; `equal` for lists of names and booleans). "Fails test k" is the first failing test. W19 is a correct reformulation of Benjamini-Hochberg (cut at the largest passing p-value), run to check the tests do not reject a valid route; it passes and is not counted. Judge bias averaged over the wrong axis has no code widget (see the counts at the top).

### W01: l13 screens[6] (`accuracy_se`, `clustered_se`, `questions_needed`): binomial SE with n - 1

Result: fails test 1 (all failing: [1, 2]).

```python
import math
from statistics import NormalDist
def accuracy_se(results):
    n = len(results); p = sum(results) / n
    return math.sqrt(p * (1 - p) / (n - 1))
def clustered_se(results, cluster_ids):
    n = len(results); p = sum(results) / n; s = {}
    for y, g in zip(results, cluster_ids):
        s[g] = s.get(g, 0.0) + (y - p)
    return math.sqrt(sum(v * v for v in s.values())) / n
def questions_needed(p, delta, power, alpha):
    nd = NormalDist(); z = nd.inv_cdf(1 - alpha / 2) + nd.inv_cdf(power)
    return math.ceil(2 * p * (1 - p) * z * z / delta ** 2)
```

### W02: l13 screens[6] (`accuracy_se`, `clustered_se`, `questions_needed`): clustered_se by itertools.groupby (assumes each cluster's questions are contiguous)

Result: SURVIVES.

```python
import math
from itertools import groupby
from statistics import NormalDist
def accuracy_se(results):
    n = len(results); p = sum(results) / n
    return math.sqrt(p * (1 - p) / n)
def clustered_se(results, cluster_ids):
    n = len(results); p = sum(results) / n
    tot = 0.0
    for _, grp in groupby(zip(results, cluster_ids), key=lambda t: t[1]):
        s = sum(y - p for y, _ in grp)
        tot += s * s
    return math.sqrt(tot) / n
def questions_needed(p, delta, power, alpha):
    nd = NormalDist(); z = nd.inv_cdf(1 - alpha / 2) + nd.inv_cdf(power)
    return math.ceil(2 * p * (1 - p) * z * z / delta ** 2)
```

### W03: l13 screens[6] (`accuracy_se`, `clustered_se`, `questions_needed`): clustered_se with the CR1 small-sample factor sqrt(G/(G-1))

Result: fails test 3 (all failing: [3, 4, 5]).

```python
import math
from statistics import NormalDist
def accuracy_se(results):
    n = len(results); p = sum(results) / n
    return math.sqrt(p * (1 - p) / n)
def clustered_se(results, cluster_ids):
    n = len(results); p = sum(results) / n; s = {}
    for y, g in zip(results, cluster_ids):
        s[g] = s.get(g, 0.0) + (y - p)
    G = len(s)
    return math.sqrt(sum(v * v for v in s.values()) * G / (G - 1)) / n
def questions_needed(p, delta, power, alpha):
    nd = NormalDist(); z = nd.inv_cdf(1 - alpha / 2) + nd.inv_cdf(power)
    return math.ceil(2 * p * (1 - p) * z * z / delta ** 2)
```

### W04: l13 screens[6] (`accuracy_se`, `clustered_se`, `questions_needed`): questions_needed with int(x) + 1 instead of ceil

Result: SURVIVES.

```python
import math
from statistics import NormalDist
def accuracy_se(results):
    n = len(results); p = sum(results) / n
    return math.sqrt(p * (1 - p) / n)
def clustered_se(results, cluster_ids):
    n = len(results); p = sum(results) / n; s = {}
    for y, g in zip(results, cluster_ids):
        s[g] = s.get(g, 0.0) + (y - p)
    return math.sqrt(sum(v * v for v in s.values())) / n
def questions_needed(p, delta, power, alpha):
    nd = NormalDist(); z = nd.inv_cdf(1 - alpha / 2) + nd.inv_cdf(power)
    return int(2 * p * (1 - p) * z * z / delta ** 2) + 1
```

### W05: l13 screens[6] (`accuracy_se`, `clustered_se`, `questions_needed`): questions_needed with the power quantile taken at 1 - power (sign slip)

Result: fails test 6 (all failing: [6, 7]).

```python
import math
from statistics import NormalDist
def accuracy_se(results):
    n = len(results); p = sum(results) / n
    return math.sqrt(p * (1 - p) / n)
def clustered_se(results, cluster_ids):
    n = len(results); p = sum(results) / n; s = {}
    for y, g in zip(results, cluster_ids):
        s[g] = s.get(g, 0.0) + (y - p)
    return math.sqrt(sum(v * v for v in s.values())) / n
def questions_needed(p, delta, power, alpha):
    nd = NormalDist(); z = nd.inv_cdf(1 - alpha / 2) + nd.inv_cdf(1 - power)
    return math.ceil(2 * p * (1 - p) * z * z / delta ** 2)
```

### W06: l14 screens[5] (`paired_diff`, `mcnemar`, `unpaired_se`): paired SE with the population sd (divides by n)

Result: fails test 1 (all failing: [1, 4, 8]).

```python
import math
def paired_diff(a, b):
    n = len(a); d = [x - y for x, y in zip(a, b)]; m = sum(d) / n
    se = math.sqrt(sum((x - m) ** 2 for x in d) / n / n)
    return (m, se, m / se if se > 0 else 0.0)
def mcnemar(a, b):
    n10 = sum(1 for x, y in zip(a, b) if x == 1 and y == 0); n01 = sum(1 for x, y in zip(a, b) if x == 0 and y == 1)
    if n10 + n01 == 0: return (0.0, 1.0)
    st = (n10 - n01) ** 2 / (n10 + n01); return (st, math.erfc(math.sqrt(st / 2)))
def unpaired_se(a, b):
    pa, pb = sum(a) / len(a), sum(b) / len(b)
    return math.sqrt(pa * (1 - pa) / len(a) + pb * (1 - pb) / len(b))
```

### W07: l14 screens[5] (`paired_diff`, `mcnemar`, `unpaired_se`): unpaired test where paired is asked (z from the independent SE)

Result: fails test 1 (all failing: [1, 4, 6, 8]).

```python
import math
def unpaired_se(a, b):
    pa, pb = sum(a) / len(a), sum(b) / len(b)
    return math.sqrt(pa * (1 - pa) / len(a) + pb * (1 - pb) / len(b))
def paired_diff(a, b):
    m = sum(a) / len(a) - sum(b) / len(b); se = unpaired_se(a, b)
    return (m, se, m / se if se > 0 else 0.0)
def mcnemar(a, b):
    n10 = sum(1 for x, y in zip(a, b) if x == 1 and y == 0); n01 = sum(1 for x, y in zip(a, b) if x == 0 and y == 1)
    if n10 + n01 == 0: return (0.0, 1.0)
    st = (n10 - n01) ** 2 / (n10 + n01); return (st, math.erfc(math.sqrt(st / 2)))
```

### W08: l14 screens[5] (`paired_diff`, `mcnemar`, `unpaired_se`): McNemar with Edwards' continuity correction

Result: fails test 2 (all failing: [2, 5]).

```python
import math
def paired_diff(a, b):
    n = len(a); d = [x - y for x, y in zip(a, b)]; m = sum(d) / n
    se = math.sqrt(sum((x - m) ** 2 for x in d) / (n - 1) / n)
    return (m, se, m / se if se > 0 else 0.0)
def mcnemar(a, b):
    n10 = sum(1 for x, y in zip(a, b) if x == 1 and y == 0); n01 = sum(1 for x, y in zip(a, b) if x == 0 and y == 1)
    if n10 + n01 == 0: return (0.0, 1.0)
    st = (abs(n10 - n01) - 1) ** 2 / (n10 + n01); return (st, math.erfc(math.sqrt(st / 2)))
def unpaired_se(a, b):
    pa, pb = sum(a) / len(a), sum(b) / len(b)
    return math.sqrt(pa * (1 - pa) / len(a) + pb * (1 - pb) / len(b))
```

### W09: l14 screens[5] (`paired_diff`, `mcnemar`, `unpaired_se`): McNemar p one-sided (half the chi-square tail)

Result: fails test 2 (all failing: [2, 5]).

```python
import math
def paired_diff(a, b):
    n = len(a); d = [x - y for x, y in zip(a, b)]; m = sum(d) / n
    se = math.sqrt(sum((x - m) ** 2 for x in d) / (n - 1) / n)
    return (m, se, m / se if se > 0 else 0.0)
def mcnemar(a, b):
    n10 = sum(1 for x, y in zip(a, b) if x == 1 and y == 0); n01 = sum(1 for x, y in zip(a, b) if x == 0 and y == 1)
    if n10 + n01 == 0: return (0.0, 1.0)
    st = (n10 - n01) ** 2 / (n10 + n01); return (st, math.erfc(math.sqrt(st / 2)) / 2)
def unpaired_se(a, b):
    pa, pb = sum(a) / len(a), sum(b) / len(b)
    return math.sqrt(pa * (1 - pa) / len(a) + pb * (1 - pb) / len(b))
```

### W10: l14 screens[5] (`paired_diff`, `mcnemar`, `unpaired_se`): paired SE from the discordant-only shortcut sqrt(n10 + n01)/n (no mean correction, no n - 1)

Result: fails test 1 (all failing: [1, 4, 8]).

```python
import math
def paired_diff(a, b):
    n = len(a); d = [x - y for x, y in zip(a, b)]; m = sum(d) / n
    se = math.sqrt(sum(x * x for x in d)) / n
    return (m, se, m / se if se > 0 else 0.0)
def mcnemar(a, b):
    n10 = sum(1 for x, y in zip(a, b) if x == 1 and y == 0); n01 = sum(1 for x, y in zip(a, b) if x == 0 and y == 1)
    if n10 + n01 == 0: return (0.0, 1.0)
    st = (n10 - n01) ** 2 / (n10 + n01); return (st, math.erfc(math.sqrt(st / 2)))
def unpaired_se(a, b):
    pa, pb = sum(a) / len(a), sum(b) / len(b)
    return math.sqrt(pa * (1 - pa) / len(a) + pb * (1 - pb) / len(b))
```

### W11: l15 screens[5] (`ngrams`, `overlap_share`, `split_by_contamination`): overlap counted over distinct n-grams (a repeated window counted once)

Result: SURVIVES.

```python
import re
def words(text):
    return re.findall(r"[a-z0-9]+", text.lower())
def ngrams(tokens, n):
    return [tuple(tokens[i:i + n]) for i in range(len(tokens) - n + 1)]
def overlap_share(test_item, train_ngrams, n):
    grams = set(ngrams(words(test_item), n))
    if not grams: return 0.0
    return sum(1 for g in grams if g in train_ngrams) / len(grams)
def split_by_contamination(items, train_text, n, threshold):
    train = set(ngrams(words(train_text), n)); clean, dirty = [], []
    for text, r in items:
        (dirty if overlap_share(text, train, n) >= threshold else clean).append(r)
    mean = lambda xs: sum(xs) / len(xs) if xs else float("nan")
    return (mean(clean), mean(dirty))
```

### W12: l15 screens[5] (`ngrams`, `overlap_share`, `split_by_contamination`): split_by_contamination builds training n-grams of a fixed size 5 (wrong n)

Result: fails test 8 (all failing: [8]).

```python
import re
def words(text):
    return re.findall(r"[a-z0-9]+", text.lower())
def ngrams(tokens, n):
    return [tuple(tokens[i:i + n]) for i in range(len(tokens) - n + 1)]
def overlap_share(test_item, train_ngrams, n):
    grams = ngrams(words(test_item), n)
    if not grams: return 0.0
    return sum(1 for g in grams if g in train_ngrams) / len(grams)
def split_by_contamination(items, train_text, n, threshold):
    train = set(ngrams(words(train_text), 5)); clean, dirty = [], []
    for text, r in items:
        (dirty if overlap_share(text, train, 5) >= threshold else clean).append(r)
    mean = lambda xs: sum(xs) / len(xs) if xs else float("nan")
    return (mean(clean), mean(dirty))
```

### W13: l15 screens[5] (`ngrams`, `overlap_share`, `split_by_contamination`): overlap by substring search of the joined window in the raw lower-cased text (no word boundaries)

Result: SURVIVES.

```python
import re
def words(text):
    return re.findall(r"[a-z0-9]+", text.lower())
def ngrams(tokens, n):
    return [tuple(tokens[i:i + n]) for i in range(len(tokens) - n + 1)]
def overlap_share(test_item, train_ngrams, n):
    grams = ngrams(words(test_item), n)
    if not grams: return 0.0
    blob = ' | '.join(' '.join(g) for g in train_ngrams)
    return sum(1 for g in grams if ' '.join(g) in blob) / len(grams)
def split_by_contamination(items, train_text, n, threshold):
    train = set(ngrams(words(train_text), n)); clean, dirty = [], []
    for text, r in items:
        (dirty if overlap_share(text, train, n) >= threshold else clean).append(r)
    mean = lambda xs: sum(xs) / len(xs) if xs else float("nan")
    return (mean(clean), mean(dirty))
```

### W14: l15 screens[5] (`ngrams`, `overlap_share`, `split_by_contamination`): n-grams on the wrong n (n - 1 windows)

Result: fails test 2 (all failing: [2, 3, 4, 5]).

```python
import re
def words(text):
    return re.findall(r"[a-z0-9]+", text.lower())
def ngrams(tokens, n):
    return [tuple(tokens[i:i + n]) for i in range(len(tokens) - n + 1)]
def overlap_share(test_item, train_ngrams, n):
    grams = ngrams(words(test_item), n - 1)
    if not grams: return 0.0
    tr = {g[:n - 1] for g in train_ngrams} | {g[1:] for g in train_ngrams}
    return sum(1 for g in grams if g in tr) / len(grams)
def split_by_contamination(items, train_text, n, threshold):
    train = set(ngrams(words(train_text), n)); clean, dirty = [], []
    for text, r in items:
        (dirty if overlap_share(text, train, n) >= threshold else clean).append(r)
    mean = lambda xs: sum(xs) / len(xs) if xs else float("nan")
    return (mean(clean), mean(dirty))
```

### W15: l15 screens[5] (`ngrams`, `overlap_share`, `split_by_contamination`): split returns 0.0 (not nan) for an empty subset

Result: SURVIVES.

```python
import re
def words(text):
    return re.findall(r"[a-z0-9]+", text.lower())
def ngrams(tokens, n):
    return [tuple(tokens[i:i + n]) for i in range(len(tokens) - n + 1)]
def overlap_share(test_item, train_ngrams, n):
    grams = ngrams(words(test_item), n)
    if not grams: return 0.0
    return sum(1 for g in grams if g in train_ngrams) / len(grams)
def split_by_contamination(items, train_text, n, threshold):
    train = set(ngrams(words(train_text), n)); clean, dirty = [], []
    for text, r in items:
        (dirty if overlap_share(text, train, n) >= threshold else clean).append(r)
    mean = lambda xs: sum(xs) / len(xs) if xs else 0.0
    return (mean(clean), mean(dirty))
```

### W16: l16 screens[5] (`family_error`, `bonferroni`, `benjamini_hochberg`, `selection_inflation`): Bonferroni over the wrong count (m = number of p-values under alpha)

Result: SURVIVES.

```python
import math
def family_error(alpha, m):
    return 1 - (1 - alpha) ** m
def bonferroni(pvalues, alpha):
    m = max(1, sum(1 for p in pvalues if p < alpha))
    return [p <= alpha / m for p in pvalues]
def benjamini_hochberg(pvalues, q):
    m = len(pvalues); order = sorted(range(m), key=lambda i: pvalues[i]); k = 0
    for rank, i in enumerate(order, start=1):
        if pvalues[i] <= rank * q / m: k = rank
    keep = set(order[:k]); return [i in keep for i in range(m)]
def selection_inflation(n_checkpoints, se):
    return se * math.sqrt(2 * math.log(n_checkpoints))
```

### W17: l16 screens[5] (`family_error`, `bonferroni`, `benjamini_hochberg`, `selection_inflation`): Bonferroni with a strict inequality p < alpha/m

Result: SURVIVES.

```python
import math
def family_error(alpha, m):
    return 1 - (1 - alpha) ** m
def bonferroni(pvalues, alpha):
    m = len(pvalues)
    return [p < alpha / m for p in pvalues]
def benjamini_hochberg(pvalues, q):
    m = len(pvalues); order = sorted(range(m), key=lambda i: pvalues[i]); k = 0
    for rank, i in enumerate(order, start=1):
        if pvalues[i] <= rank * q / m: k = rank
    keep = set(order[:k]); return [i in keep for i in range(m)]
def selection_inflation(n_checkpoints, se):
    return se * math.sqrt(2 * math.log(n_checkpoints))
```

### W18: l16 screens[5] (`family_error`, `bonferroni`, `benjamini_hochberg`, `selection_inflation`): Bonferroni over a fixed family of 20 (the lesson's count, not len(pvalues))

Result: fails test 3 (all failing: [3]).

```python
import math
def family_error(alpha, m):
    return 1 - (1 - alpha) ** m
def bonferroni(pvalues, alpha):
    return [p <= alpha / 20 for p in pvalues]
def benjamini_hochberg(pvalues, q):
    m = len(pvalues); order = sorted(range(m), key=lambda i: pvalues[i]); k = 0
    for rank, i in enumerate(order, start=1):
        if pvalues[i] <= rank * q / m: k = rank
    keep = set(order[:k]); return [i in keep for i in range(m)]
def selection_inflation(n_checkpoints, se):
    return se * math.sqrt(2 * math.log(n_checkpoints))
```

### W19: l16 screens[5] (`family_error`, `bonferroni`, `benjamini_hochberg`, `selection_inflation`): Benjamini-Hochberg as a cut at the largest passing p-value, scanning down from the top (a correct reformulation)

Result: passes all tests (correct; not counted).

```python
import math
def family_error(alpha, m):
    return 1 - (1 - alpha) ** m
def bonferroni(pvalues, alpha):
    m = len(pvalues); return [p <= alpha / m for p in pvalues]
def benjamini_hochberg(pvalues, q):
    m = len(pvalues)
    srt = sorted(pvalues)
    k = 0
    for rank in range(m, 0, -1):
        if srt[rank - 1] <= rank * q / m:
            k = rank; break
    if k == 0: return [False] * m
    cut = srt[k - 1]
    return [p <= cut for p in pvalues]
def selection_inflation(n_checkpoints, se):
    return se * math.sqrt(2 * math.log(n_checkpoints))
```

### W20: l16 screens[5] (`family_error`, `bonferroni`, `benjamini_hochberg`, `selection_inflation`): Benjamini-Hochberg with the Bonferroni-style bar q/m for every rank

Result: fails test 4 (all failing: [4, 6]).

```python
import math
def family_error(alpha, m):
    return 1 - (1 - alpha) ** m
def bonferroni(pvalues, alpha):
    m = len(pvalues); return [p <= alpha / m for p in pvalues]
def benjamini_hochberg(pvalues, q):
    m = len(pvalues); return [p <= q / m for p in pvalues]
def selection_inflation(n_checkpoints, se):
    return se * math.sqrt(2 * math.log(n_checkpoints))
```

### W21: l16 screens[5] (`family_error`, `bonferroni`, `benjamini_hochberg`, `selection_inflation`): selection inflation with log base 10

Result: fails test 7 (all failing: [7]).

```python
import math
def family_error(alpha, m):
    return 1 - (1 - alpha) ** m
def bonferroni(pvalues, alpha):
    m = len(pvalues); return [p <= alpha / m for p in pvalues]
def benjamini_hochberg(pvalues, q):
    m = len(pvalues); order = sorted(range(m), key=lambda i: pvalues[i]); k = 0
    for rank, i in enumerate(order, start=1):
        if pvalues[i] <= rank * q / m: k = rank
    keep = set(order[:k]); return [i in keep for i in range(m)]
def selection_inflation(n_checkpoints, se):
    return se * math.sqrt(2 * math.log10(n_checkpoints))
```

### W22: homework items[0] (`report`): paired SE replaced by the unpaired formula (unpaired where paired is asked)

Result: fails test 4 (all failing: [4, 7, 8]).

```python
import math
import re


def report(a, b, clusters, train_text, items):
    n = len(a)

    def words(t):
        return re.findall(r"[a-z0-9]+", t.lower())

    def grams(ws):
        return [tuple(ws[i:i + 5]) for i in range(len(ws) - 4)]

    def clustered(r):
        p = sum(r) / n
        s = {}
        for y, g in zip(r, clusters):
            s[g] = s.get(g, 0.0) + (y - p)
        return p, math.sqrt(sum(v * v for v in s.values())) / n

    sa, sea = clustered(a)
    sb, seb = clustered(b)
    d = [x - y for x, y in zip(a, b)]
    m = sum(d) / n
    se = math.sqrt(sa * (1 - sa) / n + sb * (1 - sb) / n)
    n10 = sum(1 for x in d if x == 1)
    n01 = sum(1 for x in d if x == -1)
    p = 1.0 if n10 + n01 == 0 else math.erfc(math.sqrt((n10 - n01) ** 2 / (n10 + n01) / 2))
    train = set(grams(words(train_text)))
    clean = []
    for i, t in enumerate(items):
        g = grams(words(t))
        share = sum(1 for x in g if x in train) / len(g) if g else 0.0
        if share < 0.5:
            clean.append(d[i])
    dc = sum(clean) / len(clean) if clean else float("nan")
    return {"score_a": sa, "se_a": sea, "score_b": sb, "se_b": seb, "diff": m, "se_diff": se,
            "p_mcnemar": p, "diff_clean": dc}
```

### W23: homework items[0] (`report`): paired SE with n, not n - 1

Result: fails test 4 (all failing: [4, 7]).

```python
import math
import re


def report(a, b, clusters, train_text, items):
    n = len(a)

    def words(t):
        return re.findall(r"[a-z0-9]+", t.lower())

    def grams(ws):
        return [tuple(ws[i:i + 5]) for i in range(len(ws) - 4)]

    def clustered(r):
        p = sum(r) / n
        s = {}
        for y, g in zip(r, clusters):
            s[g] = s.get(g, 0.0) + (y - p)
        return p, math.sqrt(sum(v * v for v in s.values())) / n

    sa, sea = clustered(a)
    sb, seb = clustered(b)
    d = [x - y for x, y in zip(a, b)]
    m = sum(d) / n
    se = math.sqrt(sum((x - m) ** 2 for x in d) / n / n)
    n10 = sum(1 for x in d if x == 1)
    n01 = sum(1 for x in d if x == -1)
    p = 1.0 if n10 + n01 == 0 else math.erfc(math.sqrt((n10 - n01) ** 2 / (n10 + n01) / 2))
    train = set(grams(words(train_text)))
    clean = []
    for i, t in enumerate(items):
        g = grams(words(t))
        share = sum(1 for x in g if x in train) / len(g) if g else 0.0
        if share < 0.5:
            clean.append(d[i])
    dc = sum(clean) / len(clean) if clean else float("nan")
    return {"score_a": sa, "se_a": sea, "score_b": sb, "se_b": seb, "diff": m, "se_diff": se,
            "p_mcnemar": p, "diff_clean": dc}
```

### W24: homework items[0] (`report`): n-gram overlap over distinct 5-grams (repeats counted once)

Result: SURVIVES.

```python
import math
import re


def report(a, b, clusters, train_text, items):
    n = len(a)

    def words(t):
        return re.findall(r"[a-z0-9]+", t.lower())

    def grams(ws):
        return [tuple(ws[i:i + 5]) for i in range(len(ws) - 4)]

    def clustered(r):
        p = sum(r) / n
        s = {}
        for y, g in zip(r, clusters):
            s[g] = s.get(g, 0.0) + (y - p)
        return p, math.sqrt(sum(v * v for v in s.values())) / n

    sa, sea = clustered(a)
    sb, seb = clustered(b)
    d = [x - y for x, y in zip(a, b)]
    m = sum(d) / n
    se = math.sqrt(sum((x - m) ** 2 for x in d) / (n - 1) / n)
    n10 = sum(1 for x in d if x == 1)
    n01 = sum(1 for x in d if x == -1)
    p = 1.0 if n10 + n01 == 0 else math.erfc(math.sqrt((n10 - n01) ** 2 / (n10 + n01) / 2))
    train = set(grams(words(train_text)))
    clean = []
    for i, t in enumerate(items):
        g = list(set(grams(words(t))))
        share = sum(1 for x in g if x in train) / len(g) if g else 0.0
        if share < 0.5:
            clean.append(d[i])
    dc = sum(clean) / len(clean) if clean else float("nan")
    return {"score_a": sa, "se_a": sea, "score_b": sb, "se_b": seb, "diff": m, "se_diff": se,
            "p_mcnemar": p, "diff_clean": dc}
```

### W25: homework items[0] (`report`): overlap on the wrong n (4-grams)

Result: fails test 6 (all failing: [6, 7]).

```python
import math
import re


def report(a, b, clusters, train_text, items):
    n = len(a)

    def words(t):
        return re.findall(r"[a-z0-9]+", t.lower())

    def grams(ws):
        return [tuple(ws[i:i + 4]) for i in range(len(ws) - 3)]

    def clustered(r):
        p = sum(r) / n
        s = {}
        for y, g in zip(r, clusters):
            s[g] = s.get(g, 0.0) + (y - p)
        return p, math.sqrt(sum(v * v for v in s.values())) / n

    sa, sea = clustered(a)
    sb, seb = clustered(b)
    d = [x - y for x, y in zip(a, b)]
    m = sum(d) / n
    se = math.sqrt(sum((x - m) ** 2 for x in d) / (n - 1) / n)
    n10 = sum(1 for x in d if x == 1)
    n01 = sum(1 for x in d if x == -1)
    p = 1.0 if n10 + n01 == 0 else math.erfc(math.sqrt((n10 - n01) ** 2 / (n10 + n01) / 2))
    train = set(grams(words(train_text)))
    clean = []
    for i, t in enumerate(items):
        g = grams(words(t))
        share = sum(1 for x in g if x in train) / len(g) if g else 0.0
        if share < 0.5:
            clean.append(d[i])
    dc = sum(clean) / len(clean) if clean else float("nan")
    return {"score_a": sa, "se_a": sea, "score_b": sb, "se_b": seb, "diff": m, "se_diff": se,
            "p_mcnemar": p, "diff_clean": dc}
```

### W26: homework items[0] (`report`): overlap on the wrong n (6-grams)

Result: fails test 7 (all failing: [7]).

```python
import math
import re


def report(a, b, clusters, train_text, items):
    n = len(a)

    def words(t):
        return re.findall(r"[a-z0-9]+", t.lower())

    def grams(ws):
        return [tuple(ws[i:i + 6]) for i in range(len(ws) - 5)]

    def clustered(r):
        p = sum(r) / n
        s = {}
        for y, g in zip(r, clusters):
            s[g] = s.get(g, 0.0) + (y - p)
        return p, math.sqrt(sum(v * v for v in s.values())) / n

    sa, sea = clustered(a)
    sb, seb = clustered(b)
    d = [x - y for x, y in zip(a, b)]
    m = sum(d) / n
    se = math.sqrt(sum((x - m) ** 2 for x in d) / (n - 1) / n)
    n10 = sum(1 for x in d if x == 1)
    n01 = sum(1 for x in d if x == -1)
    p = 1.0 if n10 + n01 == 0 else math.erfc(math.sqrt((n10 - n01) ** 2 / (n10 + n01) / 2))
    train = set(grams(words(train_text)))
    clean = []
    for i, t in enumerate(items):
        g = grams(words(t))
        share = sum(1 for x in g if x in train) / len(g) if g else 0.0
        if share < 0.5:
            clean.append(d[i])
    dc = sum(clean) / len(clean) if clean else float("nan")
    return {"score_a": sa, "se_a": sea, "score_b": sb, "se_b": seb, "diff": m, "se_diff": se,
            "p_mcnemar": p, "diff_clean": dc}
```

### W27: homework items[0] (`report`): diff_clean divided by all n, not the clean count

Result: fails test 6 (all failing: [6, 7]).

```python
import math
import re


def report(a, b, clusters, train_text, items):
    n = len(a)

    def words(t):
        return re.findall(r"[a-z0-9]+", t.lower())

    def grams(ws):
        return [tuple(ws[i:i + 5]) for i in range(len(ws) - 4)]

    def clustered(r):
        p = sum(r) / n
        s = {}
        for y, g in zip(r, clusters):
            s[g] = s.get(g, 0.0) + (y - p)
        return p, math.sqrt(sum(v * v for v in s.values())) / n

    sa, sea = clustered(a)
    sb, seb = clustered(b)
    d = [x - y for x, y in zip(a, b)]
    m = sum(d) / n
    se = math.sqrt(sum((x - m) ** 2 for x in d) / (n - 1) / n)
    n10 = sum(1 for x in d if x == 1)
    n01 = sum(1 for x in d if x == -1)
    p = 1.0 if n10 + n01 == 0 else math.erfc(math.sqrt((n10 - n01) ** 2 / (n10 + n01) / 2))
    train = set(grams(words(train_text)))
    clean = []
    for i, t in enumerate(items):
        g = grams(words(t))
        share = sum(1 for x in g if x in train) / len(g) if g else 0.0
        if share < 0.5:
            clean.append(d[i])
    dc = sum(clean) / n if clean else float("nan")
    return {"score_a": sa, "se_a": sea, "score_b": sb, "se_b": seb, "diff": m, "se_diff": se,
            "p_mcnemar": p, "diff_clean": dc}
```

### W28: homework items[0] (`report`): clustered SE from itertools.groupby on consecutive passage ids

Result: SURVIVES.

```python
import math
import re


def report(a, b, clusters, train_text, items):
    n = len(a)

    def words(t):
        return re.findall(r"[a-z0-9]+", t.lower())

    def grams(ws):
        return [tuple(ws[i:i + 5]) for i in range(len(ws) - 4)]

    def clustered(r):
        p = sum(r) / n
        import itertools
        tot = 0.0
        for _, grp in itertools.groupby(zip(r, clusters), key=lambda t: t[1]):
            v = sum(y - p for y, _ in grp)
            tot += v * v
        return p, math.sqrt(tot) / n

    sa, sea = clustered(a)
    sb, seb = clustered(b)
    d = [x - y for x, y in zip(a, b)]
    m = sum(d) / n
    se = math.sqrt(sum((x - m) ** 2 for x in d) / (n - 1) / n)
    n10 = sum(1 for x in d if x == 1)
    n01 = sum(1 for x in d if x == -1)
    p = 1.0 if n10 + n01 == 0 else math.erfc(math.sqrt((n10 - n01) ** 2 / (n10 + n01) / 2))
    train = set(grams(words(train_text)))
    clean = []
    for i, t in enumerate(items):
        g = grams(words(t))
        share = sum(1 for x in g if x in train) / len(g) if g else 0.0
        if share < 0.5:
            clean.append(d[i])
    dc = sum(clean) / len(clean) if clean else float("nan")
    return {"score_a": sa, "se_a": sea, "score_b": sb, "se_b": seb, "diff": m, "se_diff": se,
            "p_mcnemar": p, "diff_clean": dc}
```

### W29: homework items[0] (`report`): McNemar p from the exact binomial instead of the chi-square tail

Result: fails test 5 (all failing: [5, 7]).

```python
import math
import re


def report(a, b, clusters, train_text, items):
    n = len(a)

    def words(t):
        return re.findall(r"[a-z0-9]+", t.lower())

    def grams(ws):
        return [tuple(ws[i:i + 5]) for i in range(len(ws) - 4)]

    def clustered(r):
        p = sum(r) / n
        s = {}
        for y, g in zip(r, clusters):
            s[g] = s.get(g, 0.0) + (y - p)
        return p, math.sqrt(sum(v * v for v in s.values())) / n

    sa, sea = clustered(a)
    sb, seb = clustered(b)
    d = [x - y for x, y in zip(a, b)]
    m = sum(d) / n
    se = math.sqrt(sum((x - m) ** 2 for x in d) / (n - 1) / n)
    n10 = sum(1 for x in d if x == 1)
    n01 = sum(1 for x in d if x == -1)
    mm = n10 + n01
    p = 1.0 if mm == 0 else min(1.0, 2 * sum(math.comb(mm, j) for j in range(max(n10, n01), mm + 1)) / 2 ** mm)
    train = set(grams(words(train_text)))
    clean = []
    for i, t in enumerate(items):
        g = grams(words(t))
        share = sum(1 for x in g if x in train) / len(g) if g else 0.0
        if share < 0.5:
            clean.append(d[i])
    dc = sum(clean) / len(clean) if clean else float("nan")
    return {"score_a": sa, "se_a": sea, "score_b": sb, "se_b": seb, "diff": m, "se_diff": se,
            "p_mcnemar": p, "diff_clean": dc}
```

### W30: homework items[0] (`report`): contamination share over the words of the item, not its n-grams

Result: fails test 7 (all failing: [7]).

```python
import math
import re


def report(a, b, clusters, train_text, items):
    n = len(a)

    def words(t):
        return re.findall(r"[a-z0-9]+", t.lower())

    def grams(ws):
        return [tuple(ws[i:i + 5]) for i in range(len(ws) - 4)]

    def clustered(r):
        p = sum(r) / n
        s = {}
        for y, g in zip(r, clusters):
            s[g] = s.get(g, 0.0) + (y - p)
        return p, math.sqrt(sum(v * v for v in s.values())) / n

    sa, sea = clustered(a)
    sb, seb = clustered(b)
    d = [x - y for x, y in zip(a, b)]
    m = sum(d) / n
    se = math.sqrt(sum((x - m) ** 2 for x in d) / (n - 1) / n)
    n10 = sum(1 for x in d if x == 1)
    n01 = sum(1 for x in d if x == -1)
    p = 1.0 if n10 + n01 == 0 else math.erfc(math.sqrt((n10 - n01) ** 2 / (n10 + n01) / 2))
    train = set(grams(words(train_text)))
    clean = []
    for i, t in enumerate(items):
        g = grams(words(t))
        share = sum(1 for x in g if x in train) / len(words(t)) if g else 0.0
        if share < 0.5:
            clean.append(d[i])
    dc = sum(clean) / len(clean) if clean else float("nan")
    return {"score_a": sa, "se_a": sea, "score_b": sb, "se_b": seb, "diff": m, "se_diff": se,
            "p_mcnemar": p, "diff_clean": dc}
```

### W31: homework items[1] (`significant_benchmarks`): Bonferroni over the table instead of Benjamini-Hochberg

Result: fails test 1 (all failing: [1, 2, 4]).

```python
import math
def significant_benchmarks(rows, q):
    p = [math.erfc(abs(g / s) / math.sqrt(2)) for _, g, s in rows]
    m = len(p)
    return [rows[i][0] for i in range(m) if p[i] <= q / m]
```

### W32: homework items[1] (`significant_benchmarks`): p-value with the wrong scale: erfc(|z|/2) instead of erfc(|z|/sqrt 2)

Result: fails test 1 (all failing: [1, 2, 3, 4]).

```python
import math
def significant_benchmarks(rows, q):
    p = [math.erfc(abs(g / s) / 2) for _, g, s in rows]
    m = len(p); order = sorted(range(m), key=lambda i: p[i]); k = 0
    for rank, i in enumerate(order, start=1):
        if p[i] <= rank * q / m: k = rank
    keep = set(order[:k]); return [rows[i][0] for i in range(m) if i in keep]
```

### W33: homework items[1] (`significant_benchmarks`): Benjamini-Hochberg with a strict inequality p < kq/m

Result: SURVIVES.

```python
import math
def significant_benchmarks(rows, q):
    p = [math.erfc(abs(g / s) / math.sqrt(2)) for _, g, s in rows]
    m = len(p); order = sorted(range(m), key=lambda i: p[i]); k = 0
    for rank, i in enumerate(order, start=1):
        if p[i] < rank * q / m: k = rank
    keep = set(order[:k]); return [rows[i][0] for i in range(m) if i in keep]
```

### W34: homework items[0] (`report`): score_b and se_b computed on a (copy-paste slip) only in se

Result: fails test 3 (all failing: [3, 7]).

```python
import math
import re


def report(a, b, clusters, train_text, items):
    n = len(a)

    def words(t):
        return re.findall(r"[a-z0-9]+", t.lower())

    def grams(ws):
        return [tuple(ws[i:i + 5]) for i in range(len(ws) - 4)]

    def clustered(r):
        p = sum(r) / n
        s = {}
        for y, g in zip(r, clusters):
            s[g] = s.get(g, 0.0) + (y - p)
        return p, math.sqrt(sum(v * v for v in s.values())) / n

    sa, sea = clustered(a)
    sb, seb = sum(b) / n, clustered(a)[1]
    d = [x - y for x, y in zip(a, b)]
    m = sum(d) / n
    se = math.sqrt(sum((x - m) ** 2 for x in d) / (n - 1) / n)
    n10 = sum(1 for x in d if x == 1)
    n01 = sum(1 for x in d if x == -1)
    p = 1.0 if n10 + n01 == 0 else math.erfc(math.sqrt((n10 - n01) ** 2 / (n10 + n01) / 2))
    train = set(grams(words(train_text)))
    clean = []
    for i, t in enumerate(items):
        g = grams(words(t))
        share = sum(1 for x in g if x in train) / len(g) if g else 0.0
        if share < 0.5:
            clean.append(d[i])
    dc = sum(clean) / len(clean) if clean else float("nan")
    return {"score_a": sa, "se_a": sea, "score_b": sb, "se_b": seb, "diff": m, "se_diff": se,
            "p_mcnemar": p, "diff_clean": dc}
```

## Fix pass

Every corrected number was recomputed before writing it: the expected best of 12, 20, 50 and 200 normals by quadrature (1.629, 1.868, 2.249, 2.745; a seeded simulation agrees to 0.004), the problems-4 chain at 50 prompts (0.0246 x 2.7971 = 0.0688, 0.5212, 0.86 standard errors; with the expected best, 2.249, 1.41: "No" on both routes), review-4 items[3] (1.4156, nobar 1.4128), and the new tests' expected values (module, solution and mutants run through the number script's harness). Number script through the CI runner and directly with `ZQ_NUMBERS_STRICT=1`: both exit 0 (566 of 566 checks, 0 uncovered, 7 literals). The 24 findings are numbered below in a grouped order (module, errors, warnings, notes).

1. post_ops_l4.py `paired_diff` (all differences equal): recorded in `docs/reports/post-train-L4.md` contract notes; module unchanged.
2. post_ops_l4.py edge cases (CR0 with few clusters, $n = 1$, `selection_inflation` is the rule of thumb): recorded in the same section; module unchanged.
3. problems-4 items[2] parts 3 and 4: fixed with 50 prompts. Part 3 reads "At most about how much can that choice inflate the win rate?", key 0.0688 (slips: factor 2.7971, se 0.0246); part 4 key "No" (0.521, 0.86 standard errors); the explain adds that even the average best of 50 (2.25) leaves 1.41. Graded answers changed: part 3 0.0548 to 0.0688.
4. l16 screens[7], [10], [11], summary.ideas[1], review-4 items[8]: fixed as a ceiling ("rarely sits more than", "up to about", "a little under", "at most about"); keys unchanged (0.0387, 1.63, 0.0336). s7 explain says the checkpoints share their questions, so the true figure is lower. The ceiling and the expected bests (1.63, 1.87, 2.25, 2.75) are computed twice in the script.
5. l16 screens[2], [8], [10], quiz[0], summary, homework-4 items[3], starter comment: fixed, "false alarm" (a significant change either way) wherever the 0.05, 0.6415 or 0.4013 figure is used; s8's "three wins in 20" claim replaced by the one-false-alarm-in-20 line. Kept "false win" only in screens[1]'s explain, where the test counts an upward interval, as the review allows.
6. l13 screens[10] explain: fixed, "a coin lands this far from 0.5, either way, about one time in seventeen".
7. l15 screens[7] options[1].why: fixed, now lists the dropped word.
8. Invented benchmark names: fixed, "Bench A" to "Bench H" in homework-4 items[1] (table, prelude, tests, feedback), l16 screens[8] and the number script; the prose and `how` say "invented ... figures". Hidden-test expected lists changed with the names (same kept benchmarks).
9. review-4 items[3]: fixed, 3 places: key 1.416 (tol 0.001), `nobar` 1.413 (tol 0.001), feedback with SE 0.014128. Graded answer changed 1.42 to 1.416.
10. l13 screens[6] and homework-4 items[0], non-contiguous cluster ids: fixed. l13 test 8 (0.11785113019775793) and homework test 9 (reordered report, `setup` plus call); `byKey` lines; each added as a `groupby` mutant; `how` counts updated (9 and 10 tests).
11. l15 screens[5] and homework-4 items[0], distinct n-grams and substring search: fixed. l15 tests 9 and 10; homework test 10 (a planted item "a b c d e a b c d e", 0.5 by position, 0.4 over distinct 5-grams); `byKey` lines; three l15 mutants and two homework mutants.
12. l16 screens[5], Bonferroni over the wrong count: fixed, test 9 and a mutant, `byKey` line.
13. number script line 182: fixed, route B is now `statsmodels` `proportions_ztest(140, 250, value=0.5, prop_var=0.5)` (1.8974).
14. number script, `shown_route`: fixed, 19 calls (l13 screens[3], [5], [8], [10]; l14 [2], [3], [6], [8], [11]; l16 [7], [11]; review items[0], [3], [8]; homework items[4]; problems items[0].parts[2], items[1].parts[2], items[2].parts[1], parts[2]), each with the printed inputs and the exact ones, all inside their bands.
15. number script line 229: fixed, parenthesised `A and (B or C)`.
16. number script line 189: fixed, the slip is `0.09 / 400` and holds within the stored band (0.000225 against 0.0002 +-0.00005).
17. numbers_lib typed-operand detector: deferred, an engine item for the lead (not a content file).
18. l15 screens[11] hints[1]: fixed, highlights `r0`.
19. l16 screens[4] prose: fixed, "at or below $q$".
20. l14 screens[10] prose: fixed, "draw all their evidence from the questions where the models disagree".
21. l14 screens[7] explain: fixed, "significant at 5%, only just". The option text carries no "significant", so it is unchanged.
22. l16 screens[7] feedback.generic: fixed, single braces.
23. problems-4 items[2] parts[1]: fixed, "the upper bound $\sqrt{p(1-p)/n}$ on its standard error"; the explain says why it is an upper bound. No number changes.
24. Untested corners (empty subset, strict `<` twice, `int(x) + 1`): all four added, not only the empty subset. l15 test 11 (`str(...[1])` equals `'nan'`, because the page's `isclose` does not compare a `nan` inside a list), l16 test 10 (p exactly at alpha/m), homework test 6 (two p-values of 1.0 at q = 1), l13 test 9 (`questions_needed(0.5, 0.1, 0.5, 1.0)` is 0, since `int(x) + 1` gives 1); each a mutant with its `byKey` line.

Declined: none. Mutants after the fix pass: 44 (34 before), all first failing their named test; `grade-all --code --strict-feedback` 0 failures on the seven files.
