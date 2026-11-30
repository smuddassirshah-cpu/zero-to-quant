# ai-papers level 1 (How to read an ML paper): second-reader findings

Scope: `app/content/courses/ai-papers/` `l1-the-claim`, `l2-baselines`, `l3-ablations`, `l4-plots-on-log-axes`, `review-1`, `homework-1`, and `app/content/data/ai/ai_papers_ops_l1.py` (v1.0), at `3994b15b`. Context read: `docs/briefs/ai-papers.md` Level 1, `docs/reports/ai-papers-L1.md`, `docs/briefs/ai-wave-rules.md`, `KNOWN_ISSUES.md` (the unverified Chinchilla comparison), `docs/AUTHORING.md` sections 6 and 9.

Method, with no browser. Module: every function run on edge cases in CPython (one point, unequal lengths, equal x, zero and negative inputs, NaN, an offset equal to the smallest y, generators, NumPy arrays, unsorted points, the 1.25 boundary), `loglog_slope` against `np.polyfit`, and the identities `main_a + main_b = joint gain` and `loo_a + loo_b = gain + I` on four tables. Number script: `node tools/run-number-scripts.mjs --python <venv> --only ai-papers-L1` (passed, 1 s) and directly with `ZQ_NUMBERS_STRICT=1` and one BLAS thread (exit 0, 233 of 233 checks, 0 uncovered, 63 literals); every `claim` read for fiat, dead branches and constant comparisons. Grader: `grade-all.mjs --file <each> --code --strict-feedback --local-cdn <pkgs>` on each of the six files alone: 0 failures, 6 Python widgets, every recorded mutant first fails its named test. 37 wrong solutions of my own graded with `makeRunner(...).grade(spec, source, 'tests')` from `tools/code-runner.mjs` (local Pyodide 0.27.7) on the unedited files (appendix). `same-course-reuse.mjs --all` with the error filter: nothing for ai-papers. Validator: 0 errors. Voice: `voice-scan.py 35` on the course folder: 0 over 35 words, 0 explanations over three sentences, 0 lesson ids in code spans; no em-dash, no exclamation mark, no American spelling found. Every stated number recomputed by hand or in Python; every `wrong` value re-derived from its `why`; a tolerance-overlap scan of every numeric answer and slip (none overlap). Papers could not be fetched: claims about real papers are judged against the brief and the course, and what a learner should check is named.

Format: `path | screen/item | severity | what is wrong | fix`. Severity: error = wrong number, false claim or wrong grading; warning = weak explanation, teaching issue or a test that misses what it claims; note = style or small gap.

Counts: content 2 errors, 5 warnings (two of them missing homework tests), 7 notes; module 1 note; number script 1 note (and the check behind error 1). Totals: 2 errors, 5 warnings, 9 notes. Wrong solutions: 37 tried; 6 are correct alternatives or no-ops (marked); of the 31 wrong ones 29 are caught and 2 survive (homework `extract_claims` W4, homework `interaction_from_table` W1).

## Errors

1. `app/content/courses/ai-papers/l4-plots-on-log-axes.json` | screens[7] option `[3]` and its `why` | error | The why says "$10^{12}$ is 500 times the largest run". The largest run in the question is $10^9$, so $10^{12}$ is 1,000 times it; 500 is $10^{12}/(2 \times 10^9)$, the option's own made-up limit. The option text is also self-contradictory ("safe up to twice the largest run ... and $10^{12}$ is fine beyond that"). The number script hides the slip: `lv.claim(1e12 / 2e9 == 500 and ..., 'l4 generalise: 1e12 is 500 times and three decades past 1e9', covers=[500, 2e9])` checks the quotient the text happens to use, not the quantity it names. | Option: "Extrapolation is safe to about 1,000 times the largest run, so $10^{12}$ is fine". Why: "No rule makes an extrapolation safe; $10^{12}$ is 1,000 times the largest run." Script: `lv.claim(1e12 / 1e9 == 1000, ..., covers=[1000])`, and drop the 500 and $2 \times 10^9$ covers.

2. `app/content/courses/ai-papers/l3-ablations.json` | screens[3] `explain.text` | error | "They add to the 5.0 total here only because each average carries half the 2.0 interaction." In every 2 by 2 table the two averaged main effects add to the joint gain exactly: $\text{main}_A + \text{main}_B = \tfrac12[(y_A - y_0) + (y_{AB} - y_B) + (y_B - y_0) + (y_{AB} - y_A)] = y_{AB} - y_0$. Checked on the lesson's table, on (0, 1, 1, 10), on the review's negative-interaction table and on the transfer table. "Here only" teaches that it is a coincidence of this table. | "They always add to the joint gain, 5.0, because each average carries half the 2.0 interaction. That makes them a fair way to share out a gain; leave-one-out costs are not."

## Warnings

3. `app/content/courses/ai-papers/l3-ablations.json` | screens[0] option `[2]` ("A carries 3.0 points and B 2.0, which add up to the 5.0 total") | warning | By the identity in finding 2 the option is arithmetically true for any table, and it is a standard way to split a gain (the two-player Shapley split). Its why ("The solo gains, 2.0 and 1.0, add to 3.0, not 5.0") rebuts a claim the option does not make. A reader who already knows the split is marked wrong with no reason. | Keep it as a distractor but give the real fault in the why: "Averaged gains always add to the total, so they hide the 2.0 that appears only when both parts are present."

4. `app/content/courses/ai-papers/l3-ablations.json` | screens[6] option `[0]` text, option `[2]` why and `explain`; quiz[2] | warning | Each effect is set beside the single-run standard deviation (1.22). A solo gain is the difference of two runs, with standard deviation $\sqrt{2} \times 1.22 = 1.72$; the interaction combines four runs, $2 \times 1.22 = 2.44$. So option `[2]`'s why, "2.0 is not far above the spread", is wrong in direction: the 2.0 interaction is below its own standard deviation. The verdicts stand (more seeds are needed), but the comparison taught is the wrong one, and `nn-train` L4 has already taught paired differences across seeds. | Option `[2]` why: "The interaction combines four single runs, so its own spread is about twice 1.2, 2.4; 2.0 is inside it." Explain: add "A gain between two single runs varies by about 1.4 times the spread of one run." Quiz[2]: "0.4 is a difference of two runs, whose spread is larger still."

5. `app/content/courses/ai-papers/homework-1.json` | items[0] `extract_claims` tests | warning | "Tuning trials within a factor of 1.25" (W4 in the appendix) passes all 7 tests: every test has trials equal or far apart (20 against 1, 10 against 1). The rule "trials are equal" is never tested near the boundary, and reusing the 1.25 rule for trials is a natural slip after reading the compute rule. | Add a test at equal compute with trials 5 and 4 (ratio exactly 1.25), expecting `[]`, with a byKey line "Test 8 has 5 trials against 4: the tuning budgets must be equal, not within 1.25", and record W4 as a mutant.

6. `app/content/courses/ai-papers/homework-1.json` | items[1] `interaction_from_table` tests | warning | A solution that ignores `A` and `B`, sorts the four scores and returns `v[3] - v[2] - v[1] + v[0]` (W1) passes all 5 tests: in every test frame the base is the lowest score and the both-cell the highest, and the formula is symmetric in the two solo cells. The item's point (find cells by their `A` and `B` values) is not enforced. | Add a frame where a part hurts alone, e.g. `A = [0, 1, 0, 1]`, `B = [0, 0, 1, 1]`, `score = [70.0, 68.5, 71.0, 72.0]`, interaction 2.5 (the sorted-score slip gives −0.5), with a byKey line, and record W1 as a mutant.

7. `app/content/courses/ai-papers/l1-the-claim.json` | screens[7] prose | warning | Two gaps. (a) The brief asks for a one-sentence recap, with a link, of `momentum-rep` l1's reading order, since that level is `gate: false`; the screen only says "The first pass follows the order from `momentum-rep` level 1", so a learner who skipped it never learns the order (abstract, data section, main table). (b) The sentence also ties Keshav's first pass to that order. From the reviewer's memory, Keshav's first pass reads the title, abstract, introduction, section headings and conclusions, not a data section and main table; the course cannot support the link from its own material. | "In `momentum-rep` level 1 you read a paper's abstract, then its data section, then its main table. Keshav's *How to Read a Paper* makes this the first of three passes..." with the link the engine uses for cross-course references. A learner should check the first-pass list in Keshav before quoting it.

## Notes

8. `app/content/courses/ai-papers/l4-plots-on-log-axes.json` | screens[2] question | note | "A reader takes the slope through the two marked points, as on the last screen": the last screen (screens[1]) slid $E$ and took no slope; the two-point slope was screens[0]. | "as on the first screen".

9. `app/content/courses/ai-papers/l1-the-claim.json` | screens[5] option `hard` why | note | "the 12 were picked from 40 after the results were in" states as fact what the table does not show; the explain itself says to ask "whether the list was fixed before the runs". | "Hardness does not change the question: how were 12 of the 40 chosen?"

10. `app/content/courses/ai-papers/l2-baselines.json` | screens[4] explain | note | "Published re-evaluations have found tuned older models matching newer ones, for example Melis et al. (2018) on LSTM language models" is a claim about a real paper that the course cannot support from its own material (the brief asked for words only, no paper). From memory it is right in substance: well-tuned LSTM baselines matched or beat newer architectures. | Keep, and have the report name it under "claims to check in the original"; a learner should check that paper's main comparison table.

11. `app/content/courses/ai-papers/l4-plots-on-log-axes.json` | screens[2] prose (Chinchilla constants) | note | The level uses $E = 1.69$, $A = 406.4$, $\alpha = 0.34$ from `gpt` L4 with an on-screen "check them in the paper before you cite them". From the reviewer's memory these are the rounded third-approach constants of Hoffmann et al. 2022 ($B = 410.7$, $\beta = 0.28$ alongside); the brief's 0.3392 could not be traced either way. No figure in the level depends on the paper beyond the stated formula (every slope is recomputed from it), so nothing is wrong on screen; the item stays with the `KNOWN_ISSUES` entry. A learner should check the third approach's fitted values in the paper and Besiroglu et al. 2024's replication of them.

12. `app/content/courses/ai-papers/homework-1.json` | items[2] `fit_exponent` test 7 | note | "Raise `ValueError` at or below the floor" cannot be told from no check at all (W6): `math.log10` raises `ValueError` on zero and negative arguments by itself. A learner on NumPy (`np.log10` gives NaN with a warning) fails test 7 and gets only the generic line, since no mutant reaches test 7 and it has no byKey line. | Add a NumPy mutant without the check and a byKey "Test 7 has a reading below the floor: raise `ValueError` before taking logs".

13. `app/content/courses/ai-papers/l3-ablations.json` | screens[8] prose | note | "A full 2 by 2 table is the cure" follows the Lipton and Steinhardt citation and reads as their remedy; it is the lesson's. | "Our cure: a full 2 by 2 table."

14. `app/content/courses/ai-papers/homework-1.json` | items[4] model answer, last paragraph | note | "a claim such as '2 points over a tuned AdamW ...'" introduces a figure nothing in the item supports; a learner may read it as derived. | "a claim such as 'X points over a tuned AdamW at 1.3 billion parameters, equal compute'".

15. `app/content/data/ai/ai_papers_ops_l1.py` | `compute_ratio`, `loglog_slope`, `slope_after_offset` | note | Contracts hold on every case the lessons use (6ND exact on integers, ratio symmetric and exactly 1.25 at the homework boundary, `loglog_slope` equal to `np.polyfit` to 1e-16 on sorted and unsorted points, both identities above). Unguarded edges: `compute_ratio(0, x)` raises `ZeroDivisionError` and `compute_ratio(-1, 2)` returns −2.0; `loglog_slope` with every x equal raises `ZeroDivisionError`, not `ValueError`; a NaN reading passes `slope_after_offset`'s check (`nan <= E` is False) and returns NaN; a generator raises `TypeError`. The docstring says "all positive" without enforcing it. The module is frozen once merged, so this is for a v1.1 if L2 or L3 imports it. | In a later version: `ValueError` for non-positive budgets, equal x and non-finite readings.

16. `docs/reports/ai-papers-L1-numbers.py` | five claims | note | Besides the 500 in finding 1: `ffl('1.3e9', '26e9') == ffl('1.3e9', '26e9')` is always true (a dead check inside the "equal 6ND" claim); `80.0 + 2.0 + 1.0 - 80.0 == 3.0` covers 83.0 without computing it; the l4 edge claim covers 120 and 20 with a line whose slope is −0.05 by construction; the longform claim covers 30, 20 and 125, inputs that belong in `literal`; `covers=[1.0, 1.75]` on the explore claim checks neither "still curved" at $E = 1.00$ nor "too far" at 1.75. I checked those two whys by hand: at $E = 1.00$ the successive log-drops shrink (−0.212, −0.147, −0.088, −0.047) and at 1.75 they grow (−0.359, −0.386, −0.461, −0.862), so both are right. | Replace the tautology with `ffl('1.3e9', '26e9') == 6 * Fr('1.3e9') * Fr('26e9')`, compute 83.0, move inputs to `literal`, and add the two curvature checks.

## Recomputed and right (no finding)

- l1: 64.8 − 63.1 = 1.7 (untuned 2.9); Table 3 mean 1.233; 40 − 12 = 28; quiz 1.6 and the relative slip 2.61%; 30 − 5 = 25.
- l2: $6ND$ 1.875e18 and 7.5e17, ratio 2.5, inverse 0.4 ("two fifths"; the author's rewrite of the brief's "one third" is right); bars 18.75 and 7.5; slips 0.625 ($2ND$) and 0.3125 ($ND$); retuned 58.9 against 58.4; copied gap 1.8; trials 60/5 = 12; quiz 1.47e19 (slip 0.49), 6.84e19 against 3.9e19 = 1.7538, slips 0.5702 and 0.5846; code test 5's 19.6.
- l3: interaction 2.0 two ways; main effects 3.0 and 2.0; leave-one-out 4.0 and 3.0, sum 7.0 = 5.0 + 2.0; seed mean 70.0, sd 1.2186; transfer −0.05 (solo 0.25, joint 0.20); quiz 1.5 and 3.0.
- l4: −0.1; readings 2.464379 and 1.851791 (2.4644, 1.8518), naive −0.062058, rise −0.1241; reduced 0.7744, 0.1618, slope −0.34000; 0.34/0.0621 = 5.48 ("under a fifth"); $1 - 10^{-0.0621} = 13.3\%$ (the curve's own per-decade drops are 17.1% then 9.4%, so "a statement about these two points" is fair); $C = 120N^2$ doubles the slope; vendor factor 0.7, $\log_{10} 0.7 = -0.1549$, 6.86%, slip 5.6%; quiz −0.100343, −0.301, −0.25, naive −0.021548; code test 4's −0.100078. With the brief's 0.3392 the figures would be 2.4759, 1.8548 and −0.0627, as the report says.
- Review: 1.633; 2.0172e19 / 2.016e19 = 1.0006 (slips 2.5625 and 0.3905); −1.0; 0.5 + 1.0 = 1.5; −0.099485 (rise −0.39794); −0.261439, naive −0.035848; −0.12.
- Homework: planted table brute-forced (3 of 10 pairs: A-B 0.7, A-E 0.3, B-E −0.4); boundary 7.5e17/6e17 = 1.25 exactly in floating point; rounded readings give alpha 0.344795 and a 441.25; longform 2.34e20 against 1.56e20 (1.5 times), implied interaction 4.5 − 3.0 = 1.5 when the both-removed cell is 68.4; $N = \sqrt{10^{19}} = 3.162 \times 10^9$, slips 14.14 and 63.25.
- Teaching: the four questions (claim, baseline, ablation, plot) are a sound first read for a quant researcher, each with a research-desk transfer (a forecasting paper's Sharpe claim, a signal backtest against a published one, momentum and value features, a vendor's scaling plot). Every invented paper, table and plot is labelled invented on screen. Real papers (Keshav, Elhage et al., Dodge et al., Melis et al., Lipton and Steinhardt, Hoffmann et al.) are paraphrased, with no quoted text and no figure from them except the Chinchilla formula, which carries a check-the-paper caveat.

## Appendix: wrong solutions run through the grader

How: each wrong solution was graded by `makeRunner(...).grade(spec, source, 'tests')` from `tools/code-runner.mjs`, the harness `grade-all.mjs --code` uses (the page's worker grader and per-case limits, local Pyodide 0.27.7), on the unedited content files; the grader reports the first failing hidden test or that the source passes every test. All six model solutions pass on the same run. Results: 37 tried; 6 are correct alternatives or no-ops (marked); of the 31 wrong ones, 29 are caught and 2 survive. The classes asked for: a fit in linear space where log-log is asked (l4 W1; the authors' mutant 1 also covers raw values on both axes), natural against base-10 logs mixed (l4 W2, homework fit_exponent W4), the exponent sign flipped (l4 W4; the authors' fit_exponent mutant 1), all caught. A compute-optimal split solved with the wrong exponent ratio could not be tried: no widget in level 1 asks for an allocation (the brief puts it in L2, l7 and l8).

### l2-baselines screens[6] `training_flops`, `parity_table` (8 hidden tests)

Common source (W1, W2, W4, W5 change only the marked expressions):

```python
def training_flops(params, tokens):
    return 6 * params * tokens


def parity_table(rows):
    base = training_flops(rows[0][1], rows[0][2])
    out = []
    for name, params, tokens in rows:
        c = training_flops(params, tokens)
        out.append([name, c, c / base])
    return sorted(out, key=lambda r: -r[1])
```

- W1 ratio as larger over smaller, `out.append([name, c, max(c, base) / min(c, base)])`: **fails T3**.
- W2 ratio of tokens only, `out.append([name, c, tokens / rows[0][2]])`: **fails T5**.
- W3 sorted by parameters, not compute: **fails T6**.

```python
def training_flops(params, tokens):
    return 6 * params * tokens


def parity_table(rows):
    base = training_flops(rows[0][1], rows[0][2])
    out = []
    for name, params, tokens in rows:
        c = training_flops(params, tokens)
        out.append([name, c, c / base, params])
    out.sort(key=lambda r: -r[3])
    return [r[:3] for r in out]
```

- W4 `training_flops` returns `6 * (params + tokens)`: **fails T1**.
- W5 (correct alternative) `return sorted(out, key=lambda r: r[1], reverse=True)`, stable for ties: passes.

### l3-ablations screens[7] `ablation_effects` (7 hidden tests)

Common source (each W changes one or two entries, given below in full):

```python
def ablation_effects(base, a_only, b_only, both):
    return {
        'gain_a': a_only - base,
        'gain_b': b_only - base,
        'interaction': both - a_only - b_only + base,
        'main_a': ((a_only - base) + (both - b_only)) / 2,
        'main_b': ((b_only - base) + (both - a_only)) / 2,
        'loo_a': both - b_only,
        'loo_b': both - a_only,
    }
```

- W1 floor division: `'main_a': ((a_only - base) + (both - b_only)) // 2`, `'main_b': ((b_only - base) + (both - a_only)) // 2`: **fails T6**.
- W2 solo gain averaged with the other part's leave-one-out cost: `'main_a': ((a_only - base) + (both - a_only)) / 2`, `'main_b': ((b_only - base) + (both - b_only)) / 2`: **fails T3**.
- W3 interaction sign flipped: `'interaction': a_only + b_only - both - base`: **fails T2**.
- W4 whole interaction added to the solo gain: `'main_a': (a_only - base) + (both - a_only - b_only + base)`, `'main_b': (b_only - base) + (both - a_only - b_only + base)`: **fails T3**.
- W5 leave-one-out as shares of the joint gain: `'loo_a': (both - base) * (a_only - base) / ((a_only - base) + (b_only - base))`, `'loo_b': (both - base) * (b_only - base) / ((a_only - base) + (b_only - base))`: **fails T4**.

### l4-plots-on-log-axes screens[6] `loglog_slope`, `slope_after_offset` (6 hidden tests)

Common source:

```python
import math


def loglog_slope(x, y):
    lx = [math.log10(v) for v in x]
    ly = [math.log10(v) for v in y]
    mx = sum(lx) / len(lx)
    my = sum(ly) / len(ly)
    sxy = sum((a - mx) * (b - my) for a, b in zip(lx, ly))
    sxx = sum((a - mx) ** 2 for a in lx)
    return sxy / sxx


def slope_after_offset(x, y, E):
    return loglog_slope(x, [v - E for v in y])
```

- W1 semi-log fit, raw x against $\log_{10} y$: `lx = [v for v in x]`: **fails T1**.
- W2 bases mixed, natural log of x and base 10 of y: `lx = [math.log(v) for v in x]`: **fails T1**.
- W3 (correct alternative) natural logs on both axes: `lx = [math.log(v) for v in x]`, `ly = [math.log(v) for v in y]`: passes.
- W4 exponent sign flipped: `return -sxy / sxx`: **fails T1**.
- W5 least squares through the origin: `return sum(a * b for a, b in zip(lx, ly)) / sum(a * a for a in lx)`: **fails T1**.
- W6 offset taken off in log space: `return loglog_slope(x, [10 ** (math.log10(v) - math.log10(E)) for v in y])`: **fails T3**.
- W7 offset added: `return loglog_slope(x, [v + E for v in y])`: **fails T3**.
- W8 inverse regression, one over the slope of log x on log y: `return sum((b - my) ** 2 for b in ly) / sxy`: **fails T4**.
- W9 mean of neighbouring slopes: **fails T4**.

```python
import math


def loglog_slope(x, y):
    lx = [math.log10(v) for v in x]
    ly = [math.log10(v) for v in y]
    s = [(ly[i + 1] - ly[i]) / (lx[i + 1] - lx[i]) for i in range(len(lx) - 1)]
    return sum(s) / len(s)


def slope_after_offset(x, y, E):
    return loglog_slope(x, [v - E for v in y])
```

### homework-1 items[0] `extract_claims` (7 hidden tests)

Common source (W1 to W5 change the inner range, the condition or the gap):

```python
from ai_papers_ops_l1 import training_flops


def extract_claims(rows):
    out = []
    for i in range(len(rows)):
        for j in range(i + 1, len(rows)):
            a, b = rows[i], rows[j]
            ca = training_flops(a[1], a[2])
            cb = training_flops(b[1], b[2])
            if max(ca, cb) / min(ca, cb) <= 1.25 and a[3] == b[3]:
                out.append([a[0], b[0], a[4] - b[4]])
    return out
```

- W1 neighbouring rows only: `for j in range(i + 1, min(i + 2, len(rows))):`: **fails T3**.
- W2 absolute gap: `out.append([a[0], b[0], abs(a[4] - b[4])])`: **fails T1**.
- W3 token ratio only: `if max(a[2], b[2]) / min(a[2], b[2]) <= 1.25 and a[3] == b[3]:`: **fails T6**.
- W4 trials within a factor of 1.25, not equal: `if max(ca, cb) / min(ca, cb) <= 1.25 and max(a[3], b[3]) / min(a[3], b[3]) <= 1.25:`: **SURVIVES** (finding 5).
- W5 parameters and tokens each within 1.25: `if max(a[1], b[1]) / min(a[1], b[1]) <= 1.25 and max(a[2], b[2]) / min(a[2], b[2]) <= 1.25 and a[3] == b[3]:`: **fails T6**.
- W6 rows sorted by compute before pairing: **fails T6**.

```python
from ai_papers_ops_l1 import training_flops


def extract_claims(rows):
    rows = sorted(rows, key=lambda r: training_flops(r[1], r[2]))
    out = []
    for i in range(len(rows)):
        for j in range(i + 1, len(rows)):
            a, b = rows[i], rows[j]
            ca = training_flops(a[1], a[2])
            cb = training_flops(b[1], b[2])
            if max(ca, cb) / min(ca, cb) <= 1.25 and a[3] == b[3]:
                out.append([a[0], b[0], a[4] - b[4]])
    return out
```

### homework-1 items[1] `interaction_from_table` (5 hidden tests)

- W1 ignores `A` and `B`, sorts the scores: **SURVIVES** (finding 6).

```python
def interaction_from_table(df):
    v = sorted(df['score'])
    return v[3] - v[2] - v[1] + v[0]
```

- W2 unpacks rows by column position: **fails T4**.

```python
def interaction_from_table(df):
    s = {(int(r[0]), int(r[1])): r[2] for r in df.values}
    return s[(1, 1)] - s[(1, 0)] - s[(0, 1)] + s[(0, 0)]
```

- W3 keys cells by `A + B`, so the solo cells collide: **fails T1**.

```python
def interaction_from_table(df):
    s = {int(a) + int(b): v for a, b, v in zip(df['A'], df['B'], df['score'])}
    return s[2] - s[1] - s[1] + s[0]
```

- W4 (correct alternative) sorts by `A` then `B` and reads by position: passes.

```python
def interaction_from_table(df):
    v = df.sort_values(['A', 'B'])['score'].tolist()
    return v[3] - v[2] - v[1] + v[0]
```

### homework-1 items[2] `fit_exponent` (7 hidden tests)

Common source (W1 to W6 change the check, the logs or the coefficient):

```python
import math


def fit_exponent(points, floor=0.0):
    if any(L <= floor for _, L in points):
        raise ValueError('below the floor')
    u = [math.log10(n) for n, _ in points]
    v = [math.log10(L - floor) for _, L in points]
    mu = sum(u) / len(u)
    mv = sum(v) / len(v)
    slope = sum((a - mu) * (b - mv) for a, b in zip(u, v)) / sum((a - mu) ** 2 for a in u)
    return {'alpha': -slope, 'a': 10 ** (mv - slope * mu),
            'n_min': min(n for n, _ in points), 'n_max': max(n for n, _ in points)}
```

- W1 floor taken off after the logs: `v = [math.log10(L) - floor for _, L in points]`: **fails T3**.
- W2 coefficient read at the mean: `'a': 10 ** mv`: **fails T2**.
- W3 intercept sign slip: `'a': 10 ** (mv + slope * mu)`: **fails T2**.
- W4 natural logs on both axes, intercept turned back with base 10: `u = [math.log(n) for n, _ in points]`, `v = [math.log(L - floor) for _, L in points]`: **fails T2**.
- W5 (correct alternative) natural logs with `'a': math.exp(mv - slope * mu)`: passes.
- W6 (no-op) no floor check at all, the `if` replaced by `pass`: passes, since `math.log10` raises `ValueError` by itself (finding 12).
- W7 line through the end points of the sorted readings: **fails T6**.

```python
import math


def fit_exponent(points, floor=0.0):
    if any(L <= floor for _, L in points):
        raise ValueError('below the floor')
    p = sorted(points)
    u0, u1 = math.log10(p[0][0]), math.log10(p[-1][0])
    v0, v1 = math.log10(p[0][1] - floor), math.log10(p[-1][1] - floor)
    slope = (v1 - v0) / (u1 - u0)
    return {'alpha': -slope, 'a': 10 ** (v0 - slope * u0), 'n_min': p[0][0], 'n_max': p[-1][0]}
```

- W8 (correct alternative) `numpy.polyfit` on base-10 logs: passes (agrees to the tests' relative 1e-9).

```python
import numpy as np


def fit_exponent(points, floor=0.0):
    if any(L <= floor for _, L in points):
        raise ValueError('below the floor')
    n = np.array([p[0] for p in points], float)
    L = np.array([p[1] for p in points], float)
    s, c = np.polyfit(np.log10(n), np.log10(L - floor), 1)
    return {'alpha': float(-s), 'a': float(10 ** c), 'n_min': float(n.min()), 'n_max': float(n.max())}
```

## Fix pass

Branch `fix-ai-papers-1`. Checks: validator 0 errors, no `[ai-mutants]` or `[source-ban]` warning on ai-papers; voice scan 0 and 0; number script exit 0 through the CI runner and directly with `ZQ_NUMBERS_STRICT=1` (240 of 240 checks, 0 uncovered, 68 literals, no typed-operand claim listed); `grade-all.mjs --code --strict-feedback` 0 failures on each edited file alone; playthrough of l1, l3, l4 and homework-1, desktop and `--mobile`, all passed. Graded answers changed: none (no `answer`, `tol` or `wrong` value edited; two hidden tests and one test line added to homework-1 items 0 and 1, and a NumPy mutant to item 2).

1. Fixed. l4 screens[7] option `twice` now reads "Extrapolation is safe to about 1,000 times the largest run, so $10^{12}$ is fine", why "$10^{12}$ is 1,000 times the largest run". Script: the exponents 7, 9 and 12 are read from the question, the ratio 1,000 and the three decades are computed from them, and both wordings are tied with `stated`.
2. Fixed. l3 screens[3] explain now says the averages always add to the joint gain, 5.0, and that this makes them a fair split where leave-one-out costs are not.
3. Fixed. l3 screens[0] option `avg` why now says averaged gains always add to the total and hide the 2.0 that appears only with both parts.
4. Fixed. l3 screens[6]: option `spread` text, step hint and explain use the spread of a difference of two runs (1.41 x 1.22 = 1.72, "about 1.7"); option `interact` why says the interaction combines four runs, about 2.4, and 2.0 is inside it. Quiz q-seed explain says 0.4 is a difference of two runs, whose spread is larger still. Script: 1.7, 2.4 and 1.4 by formula and by simulation of four runs. Explain kept to three sentences.
5. Fixed. homework-1 items[0]: test 8 (equal compute, trials 5 against 4, expects `[]`), byKey `test-8`, mutant for W4 (trials within 1.25), `how` updated to 8 tests. The mutant first fails test 8.
6. Fixed. homework-1 items[1]: test 6 (`score = [70.0, 68.5, 71.0, 72.0]`, interaction 2.5; the sorted-score slip gives -0.5), byKey `test-6`, mutant for W1 (sorts the scores). `how` shortened to stay under 35 words a sentence.
7. Fixed in part. l1 screens[7] now gives the `momentum-rep` level 1 order in words (abstract, data section, main table) for a learner who skipped it, and no longer ties it to Keshav's first pass: it tells the learner to check Keshav's list for the first pass before quoting it. Declined: the in-prose link, since the content format has no link syntax; the engine's diagnostic edge in `course.json` already shows the check-first card.
8. Fixed. l4 screens[2] question: "as on the first screen".
9. Fixed. l1 screens[5] option `hard` why: "Hardness does not change the question: how were 12 of the 40 chosen?"
10. Kept as the review says. The Melis et al. (2018) sentence stays; a learner should check that paper's main comparison table before citing it (noted here, not in the report).
11. Kept as the review says: no change on screen; the Chinchilla constants stay with the `KNOWN_ISSUES` entry and the on-screen check-the-paper line.
12. Fixed. homework-1 items[2]: NumPy mutant with no floor check (logs with `np.log10`, NaN and no error), first fails test 7, byKey `test-7`.
13. Fixed. l3 screens[8]: "Our cure is a full 2 by 2 table".
14. Fixed. homework-1 items[4] model answer: "X points over a tuned AdamW at 1.3 billion parameters, equal compute".
15. Deferred. `ai_papers_ops_l1.py` is frozen at v1.0 and the review marks no error in it; the guards are for a v1.1 if L2 or L3 imports it. File unchanged.
16. Fixed. `docs/reports/ai-papers-L1-numbers.py`: the tautology is now the module's `training_flops` against the Fraction route on the N and D read from the question (2.028e20); 83.0 is computed from the base, A and B read from the question; 120, 20, 30 and 125 are `literal` inputs; the explore claim checks the log drops per decade at E = 1.00 (shrinking), 1.69 (constant -0.34) and 1.75 (growing); the four typed-operand claims the library listed (l1 trap, l1 quiz, l3 generalise, l3 quiz) now read their operands from the screens' data, so the end-of-run list is empty.
