# Warn-only backlog, group 1.12 (info, backprop, makemore): session AO

Method: `docs/briefs/ai-wave-ao.md`, "Warn-only backlogs on merged AI levels". Per level, stage A (strict coverage) then stage B (feedback lines), one commit each. All ten levels done; nothing is left.

## Summary

| Level | Uncovered before | Claims added | Literals | Findings | byKey added / removed | Mutants added |
|---|---|---|---|---|---|---|
| info L1 | 105 | 46 | 1 | 0 | 12 / 0 (1 reworded) | 5 |
| info L2 | 101 | 35 | 1 | 1 | 9 / 3 | 4 |
| info L3 | 152 | 40 | 0 | 0 | 6 / 1 | 8 |
| backprop L1 | 52 | 20 | 0 | 0 | 3 / 0 | 1 |
| backprop L2 | 14 | 9 | 0 | 0 | 10 / 4 | 4 |
| backprop L3 | 171 | 43 | 1 | 0 | 11 / 0 | 4 |
| backprop L4 | 108 | 35 | 2 | 0 | 35 / 0 | 0 |
| makemore L1 | 169 | 45 | 0 | 0 | 11 / 1 | 0 |
| makemore L2 | 218 | 39 | 1 | 1 | 12 / 0 (1 reworded) | 1 |
| makemore L3 | 206 | 39 | 12 | 0 | 13 / 0 | 0 |
| **Total** | **1,296** | **351** | **18** | **2** | **122 / 9** | **27** |

Every script now creates `Level(..., coverage="strict")` and exits 0 through `node tools/run-number-scripts.mjs --python <venv> --only <course>-L<n>`. No `claim(True, ...)`. Covers come from recomputation: the model or data (counts from `names.txt`, the seeded runs, autograd), the widget's own tests (tolerances, seeds, test inputs), or the arithmetic of the figures on screen.

Shared changes in the scripts:
- `cover_how_tolerances()` (all ten): each tolerance a code widget's `how` states is read from its hidden tests (`tol`, the engine's isclose default rel 1e-9 from `code.js`, or a bound in the check code); "exact to 6 places" is skipped as a rounding.
- `two()` now covers both routes it compares (backprop L3, L4; makemore L1 to L3).
- backprop L4 `code_checks()`: each postlude central difference uses h and divides by 2h; its pass threshold is the level's stated 10^-6.

## Content findings

1. `info/homework-2.json` `items[4].widget.model`: was "in nats, $0.126 \times 0.6931 \approx 0.088$"; the shown rounded working gives 0.0873, so 0.087. Now "in nats, $D \ln 2 \approx 0.088$". Basis: exact D = 0.12646 bits, times ln 2 = 0.08766.
2. `makemore/review-2.json` `items[9].widget.options[1].why`: was "after 1,000 steps it is 44 nats"; now "after 1,000 steps it is above 30 nats". Basis: the step-5 run diverges and its value depends on BLAS summation order (31.89 single-thread, as CI runs it; 44.33 multi-thread, per the script's own note); the AI rules say to state a threshold for a diverging run.

Not findings (stated as the sum of shown terms, checked that way): backprop L3 problems "$-0.034281 + 0.846033 = 0.811752$" (exact 0.8117528), backprop L4 l15 "$7.389 + 2.718 + 1.105 = 11.212$" (exact 11.2125), makemore L1 l3 "6.6205" (exact 6.6206), backprop L3 l11 "-0.826303" from rounded figures beside "-0.826304" exactly.

## Literals and reasons

- info L1 "A third", info L2 "a third", backprop L3 "A fifth", makemore L3 "A half": ordinals or an adjective ("a third station", "a fifth cause", "a half-trained model"), not fractions.
- backprop L4 20 and 50: NumPy seeds (`default_rng(20 + k)`, `default_rng(50 + k)`) in hidden check code.
- makemore L2 ".4249"; makemore L3 ".5534", ".1", ".44": parse artefacts (see the inbox bullet); the full figures are checked.
- makemore L3: story sizes and figures with no computation behind them: 10,000 synthetic paths, 40 (configurations; parameters), 50 (stocks; first 50 dev names), 25 configurations, 200 (a candidate hidden size), 2.13 and 2.10 (reported scores); 0.016 is computed and checked in makemore L2's script.

## Feedback lines (stage B)

`grade-all.mjs --file <path> --code --strict-feedback --local-cdn <pkgs>` passes for every file of all ten levels. Hidden tests unchanged; none added. Where several mutants first fail one test, its line names each mistake. Removed lines whose mistake is always caught at an earlier test (the line is folded into that test's line): info l5 s8 test-4, homework-2 i0 test-3, i1 test-6, homework-3 i3 test-7; backprop l8 s3 test-4, test-6, homework-2 i0 test-2, test-5; makemore l1 s9 test-5. Mutants added (each first fails its named test): info l3 one-way prefix compare, sorted Huffman input (twice), `line[:-1]`, `log2(0)`, no p = 0 skip, always-bits, share of heads, skip a zero chance, two-row and two-column margins, gain ratio, no k_X - 1, k_X = max + 1 (twice), fixed 250 days, module-level generator; backprop number leaf crash, all dict nodes, products that add, no `__rmul__`, no `__radd__`, no tanh label, fresh model inside `train`, difference against itself, restore by +h -2h +h; makemore fixed embedding size 2.

## Checks (final state)

Validator 0 errors; voice scan 0 and 0 for all three courses; all ten number scripts pass through the runner (exit 0); `same-course-reuse --all` lists nothing for these courses; every changed file played green with and without `--mobile` (local CDN) before its commit. No `fluency-*.json`, `course.json`, engine file or `autograd.py` touched.
