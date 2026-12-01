# AI backlog group 0.8 (ai-basics L1 to L4, ai-use L1 to L3): second-reader findings

Scope: `git diff 45c9879..HEAD` on branch `ao-backlog-08`: 16 content files (15 in `ai-basics`, `ai-use/l6-checking-the-sums.json`) and the seven number scripts `docs/reports/ai-basics-L1..L4-numbers.py`, `ai-use-L1..L3-numbers.py`. Read blind to `docs/reports/ai-backlog-0.8.md`.
Method: every changed code widget dumped with starter, solution, hidden tests, mutants and old and new `byKey`; each new or reworded line checked against the mutant that first fails its test and every figure in it recomputed (Python, venv); each removed line checked for a mistake that would still reach it first; `node tools/grade-all.mjs --file <16 files> --code --strict-feedback --local-cdn <pkgs>` (148 widgets, 26 Python code widgets, 0 failures, exit 0); h-pairs order and tie variants run against the hidden tests and 16,000 random small tables (`scratchpad/ao08pairs.py`, `ao08pairs2.py`); all seven scripts through `ZQ_NUMBERS_STRICT=1 node tools/run-number-scripts.mjs --python <venv> --only <name>`, each exit 0, every `Level(...)` now `coverage="strict"`; no `claim(True, ...)` in any of the seven; validator 0 errors; voice scan 35 on both courses 0 and 0.
Format: `path | screen/item | severity | what is wrong | fix`. Severity: error = wrong number, false claim or wrong grading; warning = weak explanation or teaching issue; note = style or hygiene.

## Verdict

No errors, no warnings, seven notes. Every new line is true, names the mistake of the mutant that first fails its test (or the fix for two such mutants), and is in voice. Every new mutant first fails its named test. Every removed line was unreachable: the mistake it named is caught first by an earlier test, and in four of six cases its content moved into that earlier test's line.

## Recomputed figures (all agree)

- homework-1 h-accuracy test-1: 2 of 4 agree, 0.5. h-fit-score test-1: thresholds 4 and 5 score 5 of 5; test-6: only t = 10 gets both examples right.
- homework-2 h-fit-fresh test-7: rounds go (−1, 1), (−2, 2), (−2, 3), still, so $w$ settles after round 2 and $b$ moves in round 3; test-8: $b$ goes 1, 2, still.
- homework-4 h-bigram-writer test-3: row of “.” is sell 2, buy 2, running totals 0.5 and 1.
- l3 test-1: 5 spam emails right at t = 0, 6 with `>`. l7 test-7 and l8 test-6: MSE 1.5 at (0, 0) and (0, 1), 6 and 4 for the $w$ nudges, 3.5 for $b$ = −1. l7 test-8: at (1.4, 1.4) $w$ = 1.5 gives 0.07; at $w$ = 1.5, $b$ = 1.3 gives 0.06 against 0.1.
- l10 tests 1 and 2: −2.5 + 3 = 0.5 and 2 − 2.5 = −0.5. l11 test-5: sums 0, −1, 1, 0. l16 test-2: 0.7071 / 1.9319 = 0.366. ai-use l6 test-1: 2400 × 1.03^5 = 2782.2578.

## homework-2 h-pairs: the paired move done first

A `pairs_once` that tries the paired move before `nudge_once` passes all five hidden tests, as does one that breaks a pair tie towards $(w - s, b + s)$. Ruling: genuinely acceptable, no test added.

- Pair-first is not a wrong method. It has the same moves and the same stopping promise, and the item's own explain says "Each rule only promises that none of its own moves helps."
- It differs from the stated order in 5,200 of 16,000 random small tables, sometimes with a lower error. Example: xs [−1, 0], ys [−1, −1], step 1: stated order stops at (1, 0), MSE 0.5, 2 rounds; pair-first reaches (0, −1), MSE 0. A test that fails pair-first would mark a sound program wrong for finding the exact line.
- The tie rule never mattered in those 16,000 tables, so leaving it untested loses nothing.
- If the main session prefers to enforce the stated order, this test qualifies under DECISIONS session AJ: `list(fit_with_pairs([-1, 0], [-1, -1], 1))` expects `[1.0, 0.0, 0.5, 2]`; the solution passes, the starter fails (returns zeros), pair-first fails (`[0.0, -1.0, 0.0, 2]`). Appended last, it leaves both existing mutants first failing test 1.
- Removing the old test-2 line is right: nothing reaches test 2 first (stale-best and pair-only-when-stuck both fail test 1), and its point "worse than plain nudging" is already in the explain.

## ai-basics

- app/content/courses/ai-basics/homework-2.json | h-pairs feedback.byKey.test-1 | note | "do the single nudges first, then the pair" suggests order is what failed, but the pair-only mutant left the single nudges out and order is not tested. | "...after 158 rounds: keep the single nudges in each round, then try the pair, with $w$ and $b$ moving in opposite directions."
- app/content/courses/ai-basics/l16-temperature-and-tokens.json | screens[7] new mutant (test 2) | note | The `c ** 1 / 2` slip is real, but the mutant only reaches test 2 by special-casing `power == 2`. Mild scaffolding; the line it unlocks is true and useful. | None needed; a later pass could prefer a mutant that needs no branch on the test's value.
- app/content/courses/ai-basics/homework-1.json | h-fit-score new mutant (test 3) | note | `dict(zip(xs, ys))` is a less common learner route than a plain loop. It does make exactly the mistake the existing test-3 line names. | None needed.
- app/content/courses/ai-basics/homework-4.json | h-bigram-writer feedback.byKey.test-3 | note | "use `u < total`": this item's starter and solution call it the running total (`running`); `total` is the name from l15's `pick`. | "...use `u < running total`, which goes on to buy."

## ai-use

- app/content/courses/ai-use/l6-checking-the-sums.json | screens[8] feedback.byKey.test-1 | note | "about 2782.26" breaks the £ style of the same sentence ("£2,400"). | "...about £2,782.26: multiply by 1.03 once a year, then round to the penny."

## Number scripts

- docs/reports/ai-use-L2-numbers.py | l.274 and l.281 | note | Two claims list covers they do not compute: 1.005, 1.02, 1.015 on "12 x 1% = 12%", and 63, 1323 on "1,200 rises 60 to 1,260". Each figure is checked elsewhere (l.135, 172, 189, 151), so nothing is unchecked; the covers are misplaced, and `12 * F(1, 100) == F(12, 100)` is true by construction. | Move each cover to the claim that computes it.
- docs/reports/ai-use-L1-numbers.py | l.182 `literal(200, ...)` | note | 200 is the input of the checked claim at l.142 (15% of 200 = 30, l2 example C), so it can be covered there instead of declared a literal. The reason names only l4. | `covers=[200, 0.15]` on l.142 and drop the literal. ai-basics-L4 l.338 covers 0.25 the same loose way (a chance from `ch`, not from the claim): same fix.
- All other literals checked in context and real: scenario sizes and amounts (£84,000 and £12,000, £2.40 tariff, 300 days, 500 invoices), ordinals ("A third", "a fifth"), page numbers, length guides, quoted example figures (£3.1m, £12m, £410m, £4.12), the illustrative "weights of 100".

## Fix pass

- homework-2 h-pairs test-1 wording | fixed: "keep the single nudges in each round, then try the pair"; no hidden test added.
- l16 screens[7] mutant branching on `power == 2` | deferred: reviewer asked for nothing.
- homework-1 h-fit-score `dict(zip(xs, ys))` mutant | deferred: it makes exactly the mistake the test-3 line names, and the reviewer asked for no change.
- homework-4 h-bigram-writer test-3 | fixed: "use `u < running total`".
- ai-use l6 screens[8] test-1 | fixed: "about £2,782.26" (2400 x 1.03^5 = 2782.2578 recomputed).
- ai-use-L2-numbers.py | fixed: 1.005, 1.02, 1.015 moved to the claims at their own powers; 63 and 1323 moved to the r9 claim; strict passes.
- ai-use-L1-numbers.py | fixed: 200 and 0.15 covered by the 15% of 200 claim, literal removed; ai-basics-L4-numbers.py: 0.25 now `ch([2, 1, 1])[1]`; both strict pass.
