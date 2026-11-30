# Engine pass AL (AI-strand inbox bullets)

Items 1271 to 1304 in `docs/ENGINE-BACKLOG.md`. 1271 to 1277 are implemented, 1278 to 1304 numbered only. Data README bullets skipped (handled).

## Done

- **1271 trainer in the playthrough.** `playthrough.mjs` presses Run on every `.wd-trainer` of a lesson screen (before the graded-state branch, because a trainer screen is never "idle"), waits up to `ZQ_TRAINER_SECONDS` (default 8), presses Stop if it is still reporting, then reads `.wd-res-err` and the live line. A traceback, a data file that will not load, a package that will not download or a Python crash fails the lesson. A loop that reaches its step or time cap, or is stopped at the budget, passes. All 8 trainer lessons pass (`ai-safety/l2`, `gpt/l9`, `interp/l10`, `rl/l16`, `cnn/l8`, `cnn/l10`, `makemore/l8`, `backprop/l11`): no content fails. Test: `tools/test-playthrough-trainer.mjs` (raising loop, missing helper import, endless loop stopped at 2 s, supplied loop), wired into the `tests-browser` python leg after `test-trainer.mjs`.
- **1272 typed operands.** `numbers_lib` reads the claim's condition by syntax tree: literals only, inside arithmetic, comparisons, `and`/`or`, `abs`, `round`, `min`, `max`, `sum`, `isclose` and a few maths functions, including multi-line calls and `claim_text`/`stated`. Warn-only as before. Test cases in `tools/test-numbers-lib.py` (five). Not run against `post-train-L4-numbers.py` (no SciPy in this container).
- **1273 timing.** `grade-all.mjs --code --timing` prints `case N: <ms> ms of <limit> ms` for the model solution of every widget, marks SLOW over a third, and a summary. Run it with `--jobs 1`. Two cases in `test-grade-code.mjs`.
- **1274 overflow.** `_stated` skips an exponent past 300 and any non-finite figure ($10^{434}$, 1e500); `$10^3$` still counts.
- **1275 slug.** `ml-from-scratch` added to `PATTERNS`; validator test accepts it and refuses an unknown slug. The six `mi-` drills still carry no `pattern` (content).
- **1276 table text cell.** `"text": true` on a cell with a string answer grades it as text (so "01" is not "1"), gives a text keyboard and needs no `tol`. Validator: `text` is true only, on a non-empty string answer. Default unchanged without the key.
- **1277 label overlaps.** Graph edge `labelAt` (0 to 1, default as before); `distribution` `hlines` (params and state); `matrix` columns widen to their `colLabels`; `number-line` point labels lift above raised interval rows. Validator checks for `labelAt` and distribution `hlines`. DOM test `tools/test-canvas-labels.mjs` (1280 and 440 px, each fix on and off), wired into the ui leg.

## Notes

- Matrix change is not strictly opt-in: a column label wider than its cells now widens the column. Only screens whose labels already overran are affected; the playthrough smoke shows no new failure.
- Number-line change alters only an above-point label whose x lies under an interval on row 1 or higher.
- Not reproduced: the `plane` log-axis derive caption over the x-axis label (1278). The caption is an HTML line under the SVG, so the overlap needs the author's screen.
- Not implemented: the remaining canvas asks (edge-drawing mode, force layout, scatter patches, per-case matrix notes and the rest, 1279 to 1304).

## Checks

Validator 0 errors (manifest rewritten and committed). Tests run: `test-numbers-lib.py`, `test-grade-code.mjs` (23 pass), `test-grade-all.mjs` (15), `test-validate-table-wrong.mjs`, `test-validate-drill-index.mjs` (10), `test-validate-canvas-ai.mjs`, `test-playthrough-trainer.mjs`, `test-canvas-labels.mjs`. Playthrough smoke: `--all --changed --shard 1/16` (see the hand-back line).
