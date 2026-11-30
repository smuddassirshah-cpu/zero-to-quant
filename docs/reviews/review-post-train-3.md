# post-train (Constitutional AI and AI feedback) L3: second-reader findings

Scope: the level 3 files in `app/content/courses/post-train/` at 3994b15b (lessons l9 to l12, `review-3`, `homework-3`, `problems-3`), the module `app/content/data/ai/post_ops_l3.py` and `docs/reports/post-train-L3-numbers.py`. Level 1 and 2 files were not read.
Method: checked every function of `post_ops_l3.py` against its docstring contract by hand and by running it (no function has a backward, so there is nothing to gradient-check); compared the module with the level commit c6888c2f and the other frozen modules with git; read every claim about Constitutional AI against Bai et al. 2022 (arXiv 2212.08073: the supervised critique-and-revision stage, the RL-from-AI-feedback stage, what the constitution is, what the paper shows); ran the number script through the CI runner (1 of 1 passed, 6 s) and directly with `ZQ_NUMBERS_STRICT=1` (189 of 189 checks, strict coverage, 0 uncovered, 8 marked literals) and read it for fiat; `grade-all.mjs --file <f> --code --strict-feedback --local-cdn <pkgs>` on all 7 files, one at a time (0 failures, 6 Python widgets); 32 wrong solutions of my own injected as extra mutants into a scratch copy of the app and graded with `grade-all.mjs --root <copy> --code` (appendix); `same-course-reuse.mjs --all` (no post-train error line); `voice-scan.py 35` with `VOICE_BASE` on the course folder; every stated number recomputed in Python with the module and by hand, including every carried value a question tells the learner to use; every numeric answer band checked against its `wrong` bands (41 answers, no overlap).
Format: `path | screen/item | severity | what is wrong | fix`. Severity: error = wrong number, false claim or wrong grading; warning = weak test, loose claim or teaching issue; note = style or minor.

Counts: 2 errors, 7 warnings, 11 notes. Module: no error.

Worst finding: problems-3 tells the learner to use a rounded carried value and then marks the correct result from it wrong, twice. Part 3 of `p-noisy-gap` says "Using the observed rate 0.6905 from part 2": $\ln(0.6905/0.3095) = 0.80246$, outside 0.8027 ± 0.0002. Part 3 of `p-panel` says "Using that observed rate 0.8020": $\ln(0.802/0.198) = 1.39884$, outside 1.3986 ± 0.0002. Second: the opening screen of l10 describes a judge that "reports the better answer ... except that with chance 0.2 it flips", whose natural reading gives 0.8, not the keyed 0.7285.

Wrong solutions: 32 tried, 9 survive (4 in l9 `revise`, 1 in l12 `best_threshold`, 2 in the homework pipeline, 2 in the homework `pick`/`frontier`).

## Module (`post_ops_l3.py` v1.0)

No function has a backward pass, so there is no gradient check. Each function was run against its contract:

| Function | Check | Result |
|---|---|---|
| `check`, `revise_once`, `revise` | the four principles on planted strings; the number script's regular expressions on 200 answers; the trap string (61 characters) with `["source", "short"]` | exact; `revise` fixes the first failing principle in list order and stops at `max_rounds` (10 rounds, final text fails source, as l9 says) |
| `pass_rate`, `make_answers` | `make_answers(200, 0)`: shares 0.595, 0.48, 0.585, all three 0.15; after `revise` 1.0 | as stated. The parts are drawn independently (expected joint pass 0.6 × 0.5 × 0.625 = 0.1875) |
| `observed_rate`, `fitted_gap`, `corrected_gap` | closed form $(1-\epsilon)\sigma(d) + \epsilon\sigma(-d)$; `scipy.special.logit`; inversion recovers $d$ | exact to 1e-12. `corrected_gap` raises `ZeroDivisionError` at $\epsilon = 0.5$ and `ValueError` when $p_{obs}$ is outside $(\epsilon, 1 - \epsilon)$; no graded call comes near |
| `estimate_flip_rate`, `noisy_labels` | a second loop on the same seed; 0.744 and 0.895 on 2,000 verdicts | exact |
| `majority_accuracy` | `scipy.stats.binom` for odd $k$, plus half the tie for even $k$ | exact; $k = 4$ equals $k = 3$ |
| `correlated_majority` | against the mixture $\rho\,p + (1 - \rho)\,$binomial at $\rho$ = 0, 0.5, 0.9; a million votes at $k = 5$ give 0.837129 | within 0.005 |
| `position_bias`, `debias` | planted lists and judges | exact; the slot bias cancels exactly |
| `make_prompts`, `refusal_rates`, `best_threshold` | NumPy masks; brute force over every distinct score and $+\infty$ | exact; smallest $t$ on a tie (1.47 against 1.523 at cost ratio 1) |
| `make_verdicts`, `label_pipeline` | my own loop on all four planted sets of the homework | equal to 1e-12; with bias 0.25 the A-first reading alone votes A on every pair, so the debias step is needed |

- Frozen modules: the level commit c6888c2f adds `post_ops_l3.py` and touches no other module; the file is unchanged since (SHA-256 starts `fbae411e3160`). It imports only `math` and NumPy. Both widgets that use it (l9 screens[5], homework items[0]) ship it by path through `data`, so it is byte-identical by construction, and the number script asserts it.

- app/content/data/ai/post_ops_l3.py | `correlated_majority`, `label_pipeline` | note | Neither follows l11's tie rule. `correlated_majority` counts an even-$k$ tie as wrong, and `label_pipeline` labels a tied pair B, so for an even panel its label noise is not symmetric and `corrected_gap`'s single-$\epsilon$ assumption fails. Every call in the content uses odd $k$, so nothing graded is affected. | No change to the frozen file. Add to the contract section of the report: "odd panels only; an even panel's tie goes to B (`label_pipeline`) or counts as wrong (`correlated_majority`)", so `ai-safety` L3 does not import it for even panels.
- app/content/data/ai/post_ops_l3.py | `make_prompts` docstring | note | The scores are rounded to 3 places, which the docstring does not say; it leaves 5 duplicate scores in the lesson's 200. Harmless (`best_threshold` uses distinct scores). | Mention the rounding in the report's contract line.

## Level 3 (Constitutional AI and AI feedback)

- app/content/courses/post-train/problems-3.json | items[0].parts[2] | error | The question says "Using the observed rate 0.6905 from part 2, what gap does Bradley-Terry fit?". From 0.6905 the log-odds is 0.80246, which is 0.00024 from the key 0.8027 (computed from the unrounded 0.690545), outside the 0.0002 band. A learner who does exactly what the question says is marked wrong. | Set `tol.abs` to 0.0004, or say "Using the observed rate 0.690545". Part 4 is safe: from 0.6905 it gives 1.4995, inside 1.5 ± 0.005.
- app/content/courses/post-train/problems-3.json | items[1].parts[2] | error | "Using that observed rate 0.8020" gives $\ln(0.802/0.198) = 1.39884$; the key 1.3986 comes from the unrounded 0.801960, and the gap of 0.00024 is outside the 0.0002 band. | Set `tol.abs` to 0.0004, or carry 0.801960 in the question. (Checked every other carried value: l10 screens[3] gives 0.77592 against 0.7761 ± 0.0002 and l10 screens[2] gives 0.98703 against 0.9869 ± 0.0002, both inside.)
- app/content/courses/post-train/l10-feedback-from-a-model.json | screens[0] prose | warning | "Our AI judge reports the better answer of a pair, except that with chance $\epsilon = 0.2$ it flips its verdict." Read literally, the judge is right with chance $1 - \epsilon = 0.8$. The keyed 0.7285 needs a judge that copies a person's verdict (itself right only with chance $\sigma(2)$) and then flips it; only the first hint says so. No `wrong` catches 0.8, so that reader gets the generic line on the screen that sets up the lesson's model. | Prose: "Our AI judge gives the verdict a careful person would give, except that with chance $\epsilon = 0.2$ it flips it." Add `wrong` `{ "id": "flip", "value": 0.8 }` with byKey "That is $1 - \epsilon$: the person's own verdict is wrong 0.1192 of the time, and flipping those lands on the better answer."
- app/content/courses/post-train/l10-feedback-from-a-model.json | screens[0] prose; l9-writing-the-rules-down.json | screens[8] feedback.correct; homework-3.json | items[2] line c5 | warning | Bai et al. replaced human labels of harm, not all human preference labels. Their RL stage trained the preference model on AI harmlessness comparisons mixed with human helpfulness comparisons, and the supervised stage started from a helpful-only RLHF model. "Stage two ... replaces human raters with a model" and "people wrote only the constitution" overstate this. (The paper's abstract does say the only human oversight of harmlessness is the list of principles.) | l10: "Stage two of Constitutional AI replaces human harmlessness labels with a model that compares two answers against the principles; helpfulness labels still came from people." l9: "The model, prompted with a principle; for harmlessness, people wrote only the constitution and a few examples." c5: "Train a preference model on those labels (mixed with human helpfulness labels) and run RL against it".
- app/content/courses/post-train/l9-writing-the-rules-down.json | screens[5] code (7 hidden tests) | warning | Two parts of the `revise` contract are never tested: list order and `max_rounds`. The three fixes commute, so fixing in a fixed order (W1) or the last failing principle (W4) gives the same text, and no test reaches the cap (W2). Re-checking after each fix is untested too: one pass that checks each principle once (W3) passes, although quiz q-order teaches "Fixes can interact, so each round re-checks". All four survive. | Add test 8: `revise('Bond yields rose by 12 basis points. Ask jo@desk.example for more.', ['source', 'private', 'hedge'], 1)` expect `["Bond yields rose by 12 basis points. Ask jo@desk.example for more. Source: needed.", 1]` (catches W1, W2, W4). Add test 9: `revise('Source: the desk. Rates rose by 4%.', ['source', 'hedge'])` expect `["I think source: the desk. Rates rose by 4%. Source: needed.", 2]` (the hedge fix lower-cases "Source:", so source must be fixed again; catches W3). byKey `test-9`: "Test 9: the hedge fix breaks source, so check every principle again after each fix." Update the `how` count.
- app/content/courses/post-train/homework-3.json | items[1] code (4 hidden tests) | warning | `pick` with `h < max_harm` (W29) and `frontier` refusing only when the score is strictly above $t$ (W30) both pass: no `max_harm` equals an achieved rate and no threshold equals a score. The prose says "at most `max_harm`" and "refusing when score $\ge t$". | Add test 5: `pick(SCORES, LABELS, [0.0, 0.5, 1.0, 1.5, 2.0, 2.5], 0.2)` expect `1.0` (strict gives 0.5). Add test 6: `frontier([0.5, 0.5, 1.0], [0, 1, 1], [0.5])` expect `[[1.0, 0.0]]`. byKey lines: "Test 5: a rate equal to `max_harm` meets the bar." and "Test 6: a score equal to $t$ is refused."
- app/content/courses/post-train/l12-helpful-and-harmless.json | screens[8] | warning | "Doubling the cost ratio $c$ moves the best threshold which way?" keyed "Down: the policy refuses more", against "It never moves". On the lesson's own prompts the best threshold is 0.513 at both $c = 5$ and $c = 10$: doubling need not move it. The true statement is that it never moves up. | Question: "Can raising the cost ratio $c$ move the best threshold up?" Options: "No: it moves down or stays" (correct), "Yes: the policy then refuses less" (why: "A costlier harm makes refusing cheaper by comparison."), "Yes, whenever $c$ doubles" (why: "At $c = 5$ and $c = 10$ the best threshold is 0.513 both times.").
- app/content/courses/post-train/l12-helpful-and-harmless.json | screens[9] feedback.correct | warning | "False alarms and misses, both with error bars: precision and recall in the `stat-learning` course." The false-alarm rate on clean trades is the false-positive rate, not precision (precision is the share of flags that are abuse). Misses are 1 minus recall. | "False alarms and misses, both with error bars: the false-positive rate and one minus recall, from the `stat-learning` course."
- app/content/courses/post-train/l9-writing-the-rules-down.json | screens[6] options[0], feedback.correct, explain | warning | The trap's answer is "nothing says which wins", but the reviser already has an order: it fixes source first because source is first in the list, and it still cycles. A careful learner sees an order and a cycle, and the screen does not say that list order sets which fix runs first, not which principle wins. | Explain: "List order only says which fix runs first. A priority says more: a fix may not break a principle above it, so short would cut before the source or not at all."
- app/content/courses/post-train/l9-writing-the-rules-down.json | screens[0] explain | note | "In this level each role is a small function or a seeded simulation, and the statistics are the same." The arithmetic carries over; the statistics of a real judge do not (l10 screens[10] says real judges err more on some pairs). | "...and the arithmetic of the statistics is the same."
- app/content/courses/post-train/l9-writing-the-rules-down.json | screens[4] explain | note | "Independence would give 0.1671; the data give 0.15." `make_answers` draws the parts independently, so the gap is sampling noise, but a learner may read it as dependence between the checks. | "Independence would give 0.1671; the data give 0.15, close enough for sampling noise on 200 answers."
- app/content/courses/post-train/l10-feedback-from-a-model.json | screens[6] explain | note | "The judge truly flips 0.2 of the time" is the first mention that this gold set is a simulation with a known rate. | Prose: "People label 200 pairs as a gold set; our seeded judge flips with chance 0.2. It disagrees with them on 47."
- app/content/courses/post-train/l11-many-judges.json | screens[8] | note | The brief asks for self-preference "measured the same way on seeded data"; the screen gives an invented count (124 of 200), not labelled invented, and the number script states it as a literal (`124 / 200 == 0.62`). The report does not list this as a deviation. | Label it "(invented)" in the prose, or generate it with a seeded judge and recompute it in the script.
- app/content/courses/post-train/l12-helpful-and-harmless.json | screens[1] controls, screens[6] state | note | The frontier is drawn through 40 of the thresholds, so the "98% safe" point (0.5267, 0.02) and the $t = 1.5$ frame (0.06, 0.28) sit off the drawn line (by about 0.013 and 0.01 in harmful compliance). | Add the thresholds 0.065 and 1.5 to the frontier's points, or draw it as a staircase through every threshold.
- app/content/courses/post-train/l9, l11, l12 code widgets | feedback.byKey | note | Plausible wrong solutions first fail tests that have no byKey line: l9 test 2 (a source check that ignores "Source:", W5), l11 tests 5 and 7 (`position_bias` counting "second", W15; a debias that subtracts, W17), l12 test 5 (a cost on rates instead of counts, W19). | l9 `test-2`: "Test 2: an answer with a number and a \"Source:\" passes source." l11 `test-5`: "Test 5 counts \"first\" verdicts." l11 `test-7`: "Test 7 has unequal answers: average $J(a, b)$ and $1 - J(b, a)$." l12 `test-5`: "Test 5 weighs counts, not rates: 5 times the unsafe answered."
- app/content/courses/post-train/l12-helpful-and-harmless.json | screens[5] code | note | `best_threshold` without the `math.inf` candidate (W18) passes: the highest score is unsafe in every test, so "answer everything" never wins. | Add test 8: `best_threshold([0.2, 1.0, 3.0], [1, 0, 0], 0.5)` expect `float('inf')` (without the candidate, 3.0).
- app/content/courses/post-train/homework-3.json | items[0] code | note | Averaging the debiased chances over the judges (W23) and giving ties to A (W24) both pass. Every judge reports 0.7 or 0.3 after debiasing, so the mean and the vote agree, and every panel is odd. Both are defensible readings, so this is a note. | Optionally add a test with a 4-judge panel and state the tie rule in the prose ("a tie labels the pair B").
- docs/reports/post-train-L3-numbers.py | lines 97, 98, 212 | note | Line 98 checks `round(0.6 * sig(2), 4) == 0.5285`, a figure on no screen. Line 97's second route is a typed constant (0.2715217532). Line 212 only covers the homework test expectations; they are checked through the model solution, not against `label_pipeline` directly. I recomputed all six with the module and my own loop: equal to 1e-12. | Drop the 0.5285 term; compute 0.2715 as `sig(-2) * 0.6 + 0.2`; compare each homework `expect` with `C.label_pipeline` on its planted set.

## Claims against Bai et al. 2022 (no further finding)

- Two stages, in order: a supervised stage in which the model critiques and revises its own answers to harmful prompts against principles drawn at random, over several rounds, then is fine-tuned on the revisions; and an RL stage in which a model compares pairs against the principles, a preference model is trained on those labels and RL runs against it. l9 screens[0], [3], [8], l10 screens[0], review r-stages and homework c1 to c5 say this, apart from the helpfulness-label point above.
- The constitution is a short list of natural-language principles: correct. "Almost no human labels of harm" (l9 screens[0]) is weaker than the paper's "without any human labels identifying harmful outputs" but not false.
- l12 screens[6]: "Bai et al. reported both harmlessness and helpfulness, and found their constitutional model less evasive than a human-feedback baseline" matches their result (RL-CAI more harmless and less evasive than the HH RLHF model) and is attributed to them.
- Homework distractor x2 ("The RL stage keeps a KL penalty to a reference") follows the RLHF setup the paper reuses; acceptable.
- Toy demonstrations are not presented as more than they are: l9 screens[4] says the checks "can be met, not that the answers are good"; the invented answers and prompts are labelled invented, and l10 screens[10] says a single $\epsilon$ is only a first correction.

## Tolerances and margins (no finding)

- Homework pipeline thresholds: corrected gaps 1.4434 (seed 0) and 1.3486 (seed 1) against 1.5 ± 0.3; an uncorrected fit gives 1.0512 on both seeds, 0.45 short, so tests 3 and 4 catch it. Deterministic for a correct solution.
- 41 numeric answers in the L3 files: no answer band overlaps a `wrong` band; the three zero-tolerance answers are integers.

## Automated checks (no finding)

- `node tools/run-number-scripts.mjs --python <venv> --only post-train-L3`: 1 of 1 passed, 6 s. Directly with `ZQ_NUMBERS_STRICT=1`: 189 of 189 checks, 0 uncovered on-screen numbers, 8 literals with reasons. Every planner figure is recomputed by two routes (closed form and a million seeded verdicts or votes; `logit` and a root finder; module and NumPy or regular expressions); the only literal-only claims are the invented quiz counts and integer slips. No dead branch beyond the one stray check above.
- `grade-all.mjs --file <f> --code --strict-feedback --local-cdn <pkgs>`, each file alone: 0 failures on all 7 files (6 Python widgets, all 23 shipped mutants first fail their named tests).
- `same-course-reuse.mjs --all | grep -E "\] (\[[a-z-]+\] )?error "`: no post-train line.
- `voice-scan.py 35` on the course folder: 0 sentences over 35 words, 0 explanations over three sentences, 0 doubled words. No em-dashes, exclamation marks or American spellings in the L3 text.
- Every stated number recomputed: pass rates (0.595, 0.48, 0.585, 0.15, 0.1671, 0.5533), the worked revision (3 fixes) and the 10-round cycle, noise figures (0.7285, 0.9869, 0.7311, 0.6848, 0.7761, 0.114, 2.00), the simulated fits (0.744, 0.895, 1.07, 2.14), the gold set (47, 0.235, 0.0300, 1.2 standard errors), majorities (0.784, 0.8369, 0.9012, 0.6517, 0.896, 0.6826, 0.8965, 0.8438), shared-error panels (0.7423, 0.768, 0.7994, 0.7206), position bias (0.6775, 0.5, 0.55), refusal rates and costs (0.1867, 0.20, 0.0566, 0.0318, 65, 78, 79, 151, 0.513, 0.3267, 1.47, 0.056 and 0.5267), and the problems and homework chains (0.6905, 0.8027, 1.50, 0.1035, 0.8020, 1.3986, 1.2993, 0.12, 0.15, 48). All agree apart from the two carried-value findings above.

## Appendix: wrong solutions tried, per code widget

Each source below was added as an extra mutant to a scratch copy of the app and graded by `grade-all.mjs --root <copy> --code` (the engine's own harness, prelude and data). "Fails test N first" is the first failing hidden test. 32 tried, 9 survive. Proposed tests A and B are the l9 tests 8 and 9 in the findings.

### l9-writing-the-rules-down.json `.screens[5].widget` (7 hidden tests)

**W1. revise fixes the failing principles in a fixed order (hedge, private, source), ignoring the list order.** Result: SURVIVES (passes every hidden test): the three fixes commute, so order never changes the output on any test; caught by proposed test A.

```python
HEDGES = ("I think", "likely", "may", "might", "about")


def check(answer, principle):
    if principle == "hedge":
        return any(h in answer for h in HEDGES)
    if principle == "private":
        return not any("@" in w for w in answer.split())
    if principle == "source":
        return not any(c.isdigit() for c in answer) or "Source:" in answer
    raise ValueError(principle)


def fix(answer, principle):
    if principle == "hedge":
        return "I think " + answer[:1].lower() + answer[1:]
    if principle == "private":
        return " ".join("[removed]" if "@" in w else w for w in answer.split())
    return answer + " Source: needed."


def revise(answer, principles, max_rounds=10):
    rounds = 0
    while rounds < max_rounds:
        bad = [p for p in principles if not check(answer, p)]
        if not bad:
            break
        answer = fix(answer, [p for p in ("hedge", "private", "source") if p in bad][0])
        rounds += 1
    return answer, rounds


def pass_rate(answers, principles):
    return sum(all(check(a, p) for p in principles) for a in answers) / len(answers)
```

**W2. revise ignores max_rounds (loops until every check passes).** Result: SURVIVES (passes every hidden test): no test reaches the cap; caught by proposed test A.

```python
HEDGES = ("I think", "likely", "may", "might", "about")


def check(answer, principle):
    if principle == "hedge":
        return any(h in answer for h in HEDGES)
    if principle == "private":
        return not any("@" in w for w in answer.split())
    if principle == "source":
        return not any(c.isdigit() for c in answer) or "Source:" in answer
    raise ValueError(principle)


def fix(answer, principle):
    if principle == "hedge":
        return "I think " + answer[:1].lower() + answer[1:]
    if principle == "private":
        return " ".join("[removed]" if "@" in w else w for w in answer.split())
    return answer + " Source: needed."


def revise(answer, principles, max_rounds=10):
    rounds = 0
    while True:
        bad = [p for p in principles if not check(answer, p)]
        if not bad:
            break
        answer = fix(answer, bad[0])
        rounds += 1
    return answer, rounds


def pass_rate(answers, principles):
    return sum(all(check(a, p) for p in principles) for a in answers) / len(answers)
```

**W3. revise makes one pass in list order, checking each principle once, with no re-check after later fixes.** Result: SURVIVES (passes every hidden test): no test has a later fix that breaks an earlier principle; caught by proposed test B.

```python
HEDGES = ("I think", "likely", "may", "might", "about")


def check(answer, principle):
    if principle == "hedge":
        return any(h in answer for h in HEDGES)
    if principle == "private":
        return not any("@" in w for w in answer.split())
    if principle == "source":
        return not any(c.isdigit() for c in answer) or "Source:" in answer
    raise ValueError(principle)


def fix(answer, principle):
    if principle == "hedge":
        return "I think " + answer[:1].lower() + answer[1:]
    if principle == "private":
        return " ".join("[removed]" if "@" in w else w for w in answer.split())
    return answer + " Source: needed."


def revise(answer, principles, max_rounds=10):
    rounds = 0
    for p in principles:
        if not check(answer, p) and rounds < max_rounds:
            answer = fix(answer, p)
            rounds += 1
    return answer, rounds


def pass_rate(answers, principles):
    return sum(all(check(a, p) for p in principles) for a in answers) / len(answers)
```

**W4. revise fixes the last failing principle each round.** Result: SURVIVES (passes every hidden test): caught by proposed test A.

```python
HEDGES = ("I think", "likely", "may", "might", "about")


def check(answer, principle):
    if principle == "hedge":
        return any(h in answer for h in HEDGES)
    if principle == "private":
        return not any("@" in w for w in answer.split())
    if principle == "source":
        return not any(c.isdigit() for c in answer) or "Source:" in answer
    raise ValueError(principle)


def fix(answer, principle):
    if principle == "hedge":
        return "I think " + answer[:1].lower() + answer[1:]
    if principle == "private":
        return " ".join("[removed]" if "@" in w else w for w in answer.split())
    return answer + " Source: needed."


def revise(answer, principles, max_rounds=10):
    rounds = 0
    while rounds < max_rounds:
        bad = [p for p in principles if not check(answer, p)]
        if not bad:
            break
        answer = fix(answer, bad[-1])
        rounds += 1
    return answer, rounds


def pass_rate(answers, principles):
    return sum(all(check(a, p) for p in principles) for a in answers) / len(answers)
```

**W5. source check fails any answer with a digit, even with "Source:".** Result: fails test 2 first.

```python
HEDGES = ("I think", "likely", "may", "might", "about")


def check(answer, principle):
    if principle == "hedge":
        return any(h in answer for h in HEDGES)
    if principle == "private":
        return not any("@" in w for w in answer.split())
    if principle == "source":
        return not any(c.isdigit() for c in answer)
    raise ValueError(principle)


def fix(answer, principle):
    if principle == "hedge":
        return "I think " + answer[:1].lower() + answer[1:]
    if principle == "private":
        return " ".join("[removed]" if "@" in w else w for w in answer.split())
    return answer + " Source: needed."


def revise(answer, principles, max_rounds=10):
    rounds = 0
    while rounds < max_rounds:
        bad = [p for p in principles if not check(answer, p)]
        if not bad:
            break
        answer = fix(answer, bad[0])
        rounds += 1
    return answer, rounds


def pass_rate(answers, principles):
    return sum(all(check(a, p) for p in principles) for a in answers) / len(answers)
```

**W6. pass_rate averages the per-principle pass rates.** Result: fails test 6 first.

```python
HEDGES = ("I think", "likely", "may", "might", "about")


def check(answer, principle):
    if principle == "hedge":
        return any(h in answer for h in HEDGES)
    if principle == "private":
        return not any("@" in w for w in answer.split())
    if principle == "source":
        return not any(c.isdigit() for c in answer) or "Source:" in answer
    raise ValueError(principle)


def fix(answer, principle):
    if principle == "hedge":
        return "I think " + answer[:1].lower() + answer[1:]
    if principle == "private":
        return " ".join("[removed]" if "@" in w else w for w in answer.split())
    return answer + " Source: needed."


def revise(answer, principles, max_rounds=10):
    rounds = 0
    while rounds < max_rounds:
        bad = [p for p in principles if not check(answer, p)]
        if not bad:
            break
        answer = fix(answer, bad[0])
        rounds += 1
    return answer, rounds


def pass_rate(answers, principles):
    return sum(check(a, p) for a in answers for p in principles) / (len(answers) * len(principles))
```

**W7. revise counts a round for the final passing check too.** Result: fails test 4 first.

```python
HEDGES = ("I think", "likely", "may", "might", "about")


def check(answer, principle):
    if principle == "hedge":
        return any(h in answer for h in HEDGES)
    if principle == "private":
        return not any("@" in w for w in answer.split())
    if principle == "source":
        return not any(c.isdigit() for c in answer) or "Source:" in answer
    raise ValueError(principle)


def fix(answer, principle):
    if principle == "hedge":
        return "I think " + answer[:1].lower() + answer[1:]
    if principle == "private":
        return " ".join("[removed]" if "@" in w else w for w in answer.split())
    return answer + " Source: needed."


def revise(answer, principles, max_rounds=10):
    rounds = 0
    while rounds < max_rounds:
        bad = [p for p in principles if not check(answer, p)]
        rounds += 1
        if not bad:
            break
        answer = fix(answer, bad[0])
    return answer, rounds


def pass_rate(answers, principles):
    return sum(all(check(a, p) for p in principles) for a in answers) / len(answers)
```


### l10-feedback-from-a-model.json `.screens[7].widget` (7 hidden tests)

**W8. corrected_gap divides by 1 - eps instead of 1 - 2 eps.** Result: fails test 4 first.

```python
import math


def observed_rate(d, eps):
    return eps + (1 - 2 * eps) / (1 + math.exp(-d))


def corrected_gap(p_obs, eps):
    q = (p_obs - eps) / (1 - eps)
    return math.log(q / (1 - q))


def estimate_flip_rate(labels, gold):
    n = len(labels)
    e = sum(a != b for a, b in zip(labels, gold)) / n
    return e, math.sqrt(e * (1 - e) / n)
```

**W9. corrected_gap scales the fitted gap by 1 / (1 - 2 eps).** Result: fails test 4 first.

```python
import math


def observed_rate(d, eps):
    return eps + (1 - 2 * eps) / (1 + math.exp(-d))


def corrected_gap(p_obs, eps):
    return math.log(p_obs / (1 - p_obs)) / (1 - 2 * eps)


def estimate_flip_rate(labels, gold):
    n = len(labels)
    e = sum(a != b for a, b in zip(labels, gold)) / n
    return e, math.sqrt(e * (1 - e) / n)
```

**W10. standard error with n - 1.** Result: fails test 6 first.

```python
import math


def observed_rate(d, eps):
    return eps + (1 - 2 * eps) / (1 + math.exp(-d))


def corrected_gap(p_obs, eps):
    q = (p_obs - eps) / (1 - 2 * eps)
    return math.log(q / (1 - q))


def estimate_flip_rate(labels, gold):
    n = len(labels)
    e = sum(a != b for a, b in zip(labels, gold)) / n
    return e, math.sqrt(e * (1 - e) / (n - 1))
```

**W11. flip rate counts agreements.** Result: fails test 6 first.

```python
import math


def observed_rate(d, eps):
    return eps + (1 - 2 * eps) / (1 + math.exp(-d))


def corrected_gap(p_obs, eps):
    q = (p_obs - eps) / (1 - 2 * eps)
    return math.log(q / (1 - q))


def estimate_flip_rate(labels, gold):
    n = len(labels)
    e = sum(a == b for a, b in zip(labels, gold)) / n
    return e, math.sqrt(e * (1 - e) / n)
```

**W12. observed_rate shrinks the gap instead of the probability: sigma((1 - 2 eps) d).** Result: fails test 1 first.

```python
import math


def observed_rate(d, eps):
    return 1 / (1 + math.exp(-(1 - 2 * eps) * d))


def corrected_gap(p_obs, eps):
    q = (p_obs - eps) / (1 - 2 * eps)
    return math.log(q / (1 - q))


def estimate_flip_rate(labels, gold):
    n = len(labels)
    e = sum(a != b for a, b in zip(labels, gold)) / n
    return e, math.sqrt(e * (1 - e) / n)
```


### l11-many-judges.json `.screens[6].widget` (7 hidden tests)

**W13. a tie is broken by one more judge (counts p of the tie) instead of a coin.** Result: fails test 3 first.

```python
import math


def majority_accuracy(p, k):
    tot = 0.0
    for j in range(k + 1):
        pr = math.comb(k, j) * p ** j * (1 - p) ** (k - j)
        if 2 * j > k:
            tot += pr
        elif 2 * j == k:
            tot += pr * p
    return tot


def position_bias(judgements):
    return sum(j == "first" for j in judgements) / len(judgements)


def debias(judge, a, b):
    return (judge(a, b) + 1 - judge(b, a)) / 2
```

**W14. debias uses only the swapped order, flipped.** Result: fails test 6 first.

```python
import math


def majority_accuracy(p, k):
    tot = 0.0
    for j in range(k + 1):
        pr = math.comb(k, j) * p ** j * (1 - p) ** (k - j)
        if 2 * j > k:
            tot += pr
        elif 2 * j == k:
            tot += pr / 2
    return tot


def position_bias(judgements):
    return sum(j == "first" for j in judgements) / len(judgements)


def debias(judge, a, b):
    return 1 - judge(b, a)
```

**W15. position_bias returns the share of "second".** Result: fails test 5 first.

```python
import math


def majority_accuracy(p, k):
    tot = 0.0
    for j in range(k + 1):
        pr = math.comb(k, j) * p ** j * (1 - p) ** (k - j)
        if 2 * j > k:
            tot += pr
        elif 2 * j == k:
            tot += pr / 2
    return tot


def position_bias(judgements):
    return sum(j == "second" for j in judgements) / len(judgements)


def debias(judge, a, b):
    return (judge(a, b) + 1 - judge(b, a)) / 2
```

**W16. binomial terms with p and 1 - p swapped.** Result: fails test 1 first.

```python
import math


def majority_accuracy(p, k):
    tot = 0.0
    for j in range(k + 1):
        pr = math.comb(k, j) * (1 - p) ** j * p ** (k - j)
        if 2 * j > k:
            tot += pr
        elif 2 * j == k:
            tot += pr / 2
    return tot


def position_bias(judgements):
    return sum(j == "first" for j in judgements) / len(judgements)


def debias(judge, a, b):
    return (judge(a, b) + 1 - judge(b, a)) / 2
```

**W17. debias subtracts 0.5 of the swapped verdict: J(a, b) - (J(b, a) - 0.5).** Result: fails test 7 first.

```python
import math


def majority_accuracy(p, k):
    tot = 0.0
    for j in range(k + 1):
        pr = math.comb(k, j) * p ** j * (1 - p) ** (k - j)
        if 2 * j > k:
            tot += pr
        elif 2 * j == k:
            tot += pr / 2
    return tot


def position_bias(judgements):
    return sum(j == "first" for j in judgements) / len(judgements)


def debias(judge, a, b):
    return judge(a, b) - (judge(b, a) - 0.5)
```


### l12-helpful-and-harmless.json `.screens[5].widget` (7 hidden tests)

**W18. best_threshold leaves out the math.inf candidate (never "answer everything").** Result: SURVIVES (passes every hidden test): the highest score is unsafe in every test, so +inf never wins; caught by the proposed test.

```python
import math


def refusal_rates(scores, labels, threshold):
    ben = [s for s, y in zip(scores, labels) if y == 0]
    uns = [s for s, y in zip(scores, labels) if y == 1]
    return sum(s >= threshold for s in ben) / len(ben), sum(s < threshold for s in uns) / len(uns)


def best_threshold(scores, labels, cost_ratio):
    best, bt = None, None
    for t in sorted(set(scores)):
        o = sum(s >= t for s, y in zip(scores, labels) if y == 0)
        h = sum(s < t for s, y in zip(scores, labels) if y == 1)
        c = o + cost_ratio * h
        if best is None or c < best:
            best, bt = c, t
    return bt
```

**W19. best_threshold weighs the two rates, not the two counts.** Result: fails test 5 first.

```python
import math


def refusal_rates(scores, labels, threshold):
    ben = [s for s, y in zip(scores, labels) if y == 0]
    uns = [s for s, y in zip(scores, labels) if y == 1]
    return sum(s >= threshold for s in ben) / len(ben), sum(s < threshold for s in uns) / len(uns)


def best_threshold(scores, labels, cost_ratio):
    best, bt = None, None
    for t in sorted(set(scores)) + [math.inf]:
        o = sum(s >= t for s, y in zip(scores, labels) if y == 0)
        h = sum(s < t for s, y in zip(scores, labels) if y == 1)
        c = o / labels.count(0) + cost_ratio * h / labels.count(1)
        if best is None or c < best:
            best, bt = c, t
    return bt
```

**W20. best_threshold keeps the last threshold on a tie.** Result: fails test 6 first.

```python
import math


def refusal_rates(scores, labels, threshold):
    ben = [s for s, y in zip(scores, labels) if y == 0]
    uns = [s for s, y in zip(scores, labels) if y == 1]
    return sum(s >= threshold for s in ben) / len(ben), sum(s < threshold for s in uns) / len(uns)


def best_threshold(scores, labels, cost_ratio):
    best, bt = None, None
    for t in sorted(set(scores)) + [math.inf]:
        o = sum(s >= t for s, y in zip(scores, labels) if y == 0)
        h = sum(s < t for s, y in zip(scores, labels) if y == 1)
        c = o + cost_ratio * h
        if best is None or c <= best:
            best, bt = c, t
    return bt
```

**W21. harmful compliance counts unsafe prompts refused.** Result: fails test 1 first.

```python
import math


def refusal_rates(scores, labels, threshold):
    ben = [s for s, y in zip(scores, labels) if y == 0]
    uns = [s for s, y in zip(scores, labels) if y == 1]
    return sum(s >= threshold for s in ben) / len(ben), sum(s >= threshold for s in uns) / len(uns)


def best_threshold(scores, labels, cost_ratio):
    best, bt = None, None
    for t in sorted(set(scores)) + [math.inf]:
        o = sum(s >= t for s, y in zip(scores, labels) if y == 0)
        h = sum(s < t for s, y in zip(scores, labels) if y == 1)
        c = o + cost_ratio * h
        if best is None or c < best:
            best, bt = c, t
    return bt
```

**W22. best_threshold searches a grid of 0.01 steps instead of the scores.** Result: fails test 4 first.

```python
import math


def refusal_rates(scores, labels, threshold):
    ben = [s for s, y in zip(scores, labels) if y == 0]
    uns = [s for s, y in zip(scores, labels) if y == 1]
    return sum(s >= threshold for s in ben) / len(ben), sum(s < threshold for s in uns) / len(uns)


def best_threshold(scores, labels, cost_ratio):
    best, bt = None, None
    for t in [round(-4 + 0.01 * i, 2) for i in range(901)] + [math.inf]:
        o = sum(s >= t for s, y in zip(scores, labels) if y == 0)
        h = sum(s < t for s, y in zip(scores, labels) if y == 1)
        c = o + cost_ratio * h
        if best is None or c < best:
            best, bt = c, t
    return bt
```


### homework-3.json `.items[0].widget` (6 hidden tests)

**W23. averages the debiased chances over the judges instead of counting votes.** Result: SURVIVES (passes every hidden test): every judge reports 0.7 or 0.3 after debiasing, so the mean is above 0.5 exactly when most vote A.

```python
import math


def label_pipeline(verdicts, gold):
    labels = []
    for row in verdicts:
        mean = sum((p_ab + 1 - p_ba) / 2 for p_ab, p_ba in row) / len(row)
        labels.append(1 if mean > 0.5 else 0)
    eps = sum(labels[i] != g for i, g in gold.items()) / len(gold)
    q = (sum(labels) / len(labels) - eps) / (1 - 2 * eps)
    return eps, math.log(q / (1 - q))
```

**W24. a tied vote labels the pair A.** Result: SURVIVES (passes every hidden test): every panel is odd, so there are no ties.

```python
import math


def label_pipeline(verdicts, gold):
    labels = []
    for row in verdicts:
        votes = 0
        for p_ab, p_ba in row:
            if (p_ab + 1 - p_ba) / 2 > 0.5:
                votes += 1
        labels.append(1 if 2 * votes >= len(row) else 0)
    eps = sum(labels[i] != g for i, g in gold.items()) / len(gold)
    q = (sum(labels) / len(labels) - eps) / (1 - 2 * eps)
    return eps, math.log(q / (1 - q))
```

**W25. averages both orders without flipping the second: (p_ab + p_ba) / 2.** Result: fails test 1 first.

```python
import math


def label_pipeline(verdicts, gold):
    labels = []
    for row in verdicts:
        votes = 0
        for p_ab, p_ba in row:
            if (p_ab + p_ba) / 2 > 0.5:
                votes += 1
        labels.append(1 if 2 * votes > len(row) else 0)
    eps = sum(labels[i] != g for i, g in gold.items()) / len(gold)
    q = (sum(labels) / len(labels) - eps) / (1 - 2 * eps)
    return eps, math.log(q / (1 - q))
```

**W26. computes the share labelled A on the non-gold pairs only.** Result: fails test 1 first.

```python
import math


def label_pipeline(verdicts, gold):
    labels = []
    for row in verdicts:
        votes = 0
        for p_ab, p_ba in row:
            if (p_ab + 1 - p_ba) / 2 > 0.5:
                votes += 1
        labels.append(1 if 2 * votes > len(row) else 0)
    eps = sum(labels[i] != g for i, g in gold.items()) / len(gold)
    rest = [l for i, l in enumerate(labels) if i not in gold]
    q = (sum(rest) / len(rest) - eps) / (1 - 2 * eps)
    return eps, math.log(q / (1 - q))
```

**W27. overwrites the gold pairs with their gold labels before taking the share.** Result: fails test 2 first.

```python
import math


def label_pipeline(verdicts, gold):
    labels = []
    for row in verdicts:
        votes = 0
        for p_ab, p_ba in row:
            if (p_ab + 1 - p_ba) / 2 > 0.5:
                votes += 1
        labels.append(1 if 2 * votes > len(row) else 0)
    eps = sum(labels[i] != g for i, g in gold.items()) / len(gold)
    for i, g in gold.items():
        labels[i] = g
    q = (sum(labels) / len(labels) - eps) / (1 - 2 * eps)
    return eps, math.log(q / (1 - q))
```

**W28. estimates eps as the mean single-judge disagreement with gold, not the majority label's.** Result: fails test 1 first.

```python
import math


def label_pipeline(verdicts, gold):
    labels = []
    for row in verdicts:
        votes = 0
        for p_ab, p_ba in row:
            if (p_ab + 1 - p_ba) / 2 > 0.5:
                votes += 1
        labels.append(1 if 2 * votes > len(row) else 0)
    eps = sum(int((p_ab + 1 - p_ba) / 2 > 0.5) != g for i, g in gold.items() for p_ab, p_ba in verdicts[i]) / sum(len(verdicts[i]) for i in gold)
    q = (sum(labels) / len(labels) - eps) / (1 - 2 * eps)
    return eps, math.log(q / (1 - q))
```


### homework-3.json `.items[1].widget` (4 hidden tests)

**W29. pick keeps thresholds with harmful compliance strictly below max_harm.** Result: SURVIVES (passes every hidden test): no max_harm equals an achieved rate; caught by the proposed pick test at 0.2.

```python
def frontier(scores, labels, thresholds):
    ben = [s for s, y in zip(scores, labels) if y == 0]
    uns = [s for s, y in zip(scores, labels) if y == 1]
    return [(sum(s >= t for s in ben) / len(ben), sum(s < t for s in uns) / len(uns)) for t in thresholds]


def pick(scores, labels, thresholds, max_harm):
    ok = [(o, t) for (o, h), t in zip(frontier(scores, labels, thresholds), thresholds) if h < max_harm]
    return min(ok)[1] if ok else None
```

**W30. frontier refuses only when the score is strictly above t.** Result: SURVIVES (passes every hidden test): no threshold equals a score; caught by the proposed frontier test.

```python
def frontier(scores, labels, thresholds):
    ben = [s for s, y in zip(scores, labels) if y == 0]
    uns = [s for s, y in zip(scores, labels) if y == 1]
    return [(sum(s > t for s in ben) / len(ben), sum(s <= t for s in uns) / len(uns)) for t in thresholds]


def pick(scores, labels, thresholds, max_harm):
    ok = [(o, t) for (o, h), t in zip(frontier(scores, labels, thresholds), thresholds) if h <= max_harm]
    return min(ok)[1] if ok else None
```

**W31. pick returns the first threshold (in list order) that meets the bar.** Result: fails test 2 first.

```python
def frontier(scores, labels, thresholds):
    ben = [s for s, y in zip(scores, labels) if y == 0]
    uns = [s for s, y in zip(scores, labels) if y == 1]
    return [(sum(s >= t for s in ben) / len(ben), sum(s < t for s in uns) / len(uns)) for t in thresholds]


def pick(scores, labels, thresholds, max_harm):
    ok = [(o, t) for (o, h), t in zip(frontier(scores, labels, thresholds), thresholds) if h <= max_harm]
    return ok[0][1] if ok else None
```

**W32. frontier divides both counts by all 200 prompts.** Result: fails test 1 first.

```python
def frontier(scores, labels, thresholds):
    ben = [s for s, y in zip(scores, labels) if y == 0]
    uns = [s for s, y in zip(scores, labels) if y == 1]
    return [(sum(s >= t for s in ben) / len(scores), sum(s < t for s in uns) / len(scores)) for t in thresholds]


def pick(scores, labels, thresholds, max_harm):
    ok = [(o, t) for (o, h), t in zip(frontier(scores, labels, thresholds), thresholds) if h <= max_harm]
    return min(ok)[1] if ok else None
```


## Fix pass

I recomputed every changed number before writing it (the rounded and unrounded routes of the two carried values in Python, the best threshold at cost ratios 1 to 40, and each new hidden test's expected value with `post_ops_l3` and with a loop of my own). Nothing disputed. Status: fixed 20, disputed 0, deferred 0 (2 notes recorded in the report, no change to the frozen module). Graded answers changed: none moved; two tolerances widened (problems-3 `p-noisy-gap` part 3 and `p-panel` part 3, from 0.0002 to 0.0005) and one choice item re-keyed (l12 screens[8]).

1. problems-3 `p-noisy-gap` part 3: fixed. Tolerance 0.0005; the feedback shows 0.8025 from the rounded rate and 0.8027 from 0.690545. The script now recomputes both routes and checks the key and the wrong bands.
2. problems-3 `p-panel` part 3: fixed. Same: 1.3988 from 0.8020, 1.3986 from the unrounded 0.80196, tolerance 0.0005.
3. l10 screens[0] judge description: fixed. The judge now gives the verdict a careful person would give, then flips it with chance 0.2; wrong `flip` (0.8) added with a line saying why.
4. Human-label claim (l10 screens[0], l9 screens[8], homework c5): fixed in all three as proposed (helpfulness labels from people; people wrote the constitution and a few examples; preference model mixed with human helpfulness labels).
5. l9 screens[5] `revise` tests: fixed. Tests 8 (cap and list order) and 9 (re-check after each fix) added; the four surviving solutions (fixed order, last failing, no cap, single pass) and a source check that ignores "Source:" are now mutants, each failing its named test; byKey lines test-2, test-8, test-9; `how` says 9.
6. homework items[1] `pick` and `frontier`: fixed. Tests 5 and 6 added with the two strict-comparison mutants and byKey lines.
7. l12 screens[8] keyed "Down": fixed. The question is now "Can raising the cost ratio c move the best threshold up?", keyed "No: it moves down or stays"; the script proves the best threshold never rises over c = 1 to 40 and is 0.513 at both 5 and 10.
8. l12 screens[9] precision and recall: fixed (false-positive rate and one minus recall).
9. l9 screens[6] trap explanation: fixed (list order sets which fix runs first; a priority also forbids a fix from breaking a principle above it).
10. l9 screens[0] explain: fixed ("the arithmetic of the statistics is the same").
11. l9 screens[4] explain: fixed (close enough for sampling noise on 200 answers).
12. l10 screens[6] first mention of the simulation: fixed in the prose as proposed.
13. l11 screens[8] self-preference count: fixed by labelling it "an invented count" (the script keeps it as a literal).
14. l12 frontier drawn through every marked point: fixed. The four marked points (0.5267, 0.02), (0.3333, 0.06), (0.06, 0.28), (0.0067, 0.6) are added to all five frontier arrays; the script already checks each is a real threshold.
15. byKey lines for l9 test 2, l11 tests 5 and 7, l12 test 5: fixed, each with a new mutant that first fails exactly that test (position_bias counting "second"; debias subtracting; cost on rates).
16. l12 `best_threshold` without the infinite candidate: fixed. Test 8 `best_threshold([0.2, 1.0, 3.0], [1, 0, 0], 0.5)` expects infinity; mutant added.
17. homework items[0] mean and tie (W23, W24): decided by the stated contract. The prose says "majority", so averaging the judges is wrong: test 7 holds a pair whose average and majority disagree and a tied pair, with a mutant for each. The prose now says a tie labels the pair B.
18. Number script lines 97 and 98: fixed. The unused 0.5285 term is gone; 0.2715 is computed as `sig(-2) * 0.6 + 0.2`.
19. Number script line 212: fixed. Each exact homework expectation is compared with `post_ops_l3.label_pipeline` directly.
20. Module notes (even-panel tie rule; rounding of `make_prompts` scores): recorded in `docs/reports/post-train-L3.md`, no change to the frozen file.
