# ML research mock: bank family, two versions, prep path, readiness rows

Files: `bank/ml-1` to `ml-4` (36 items: 32 theory, 4 Python code with 3 to 6 mutants each), `exams/mock-ml-research.json` and `-2` (`versionOf`), path `interview-ml` in `prep.json` (steps added: 27 lines at first, 6 more in the fix pass; nothing else changed), 102 optional AI-strand rows in `docs/readiness.md` (no `readiness.json` change needed). Scripts in `docs/briefs/mock-ml-scripts/` (`gen_items.py` and `gen_mocks.py` write the six JSON files; `check_numbers.py` recomputes them).

Each version: Quickfire (25 min, 6 drawn from `bank/ml` plus 2 fixed), Worked problems (40 min, 4 items of 3 parts), Coding (25 min, one fixed task: a draw on a later paper trips a playthrough check, inbox), Research discussion (20 min, `longform`, pace 900 s), two checks; every paper `pass: 0.7`. `models` cites one guide (Chang, O'Reilly 2023), marked reported, no firms. The description says the guide covers machine learning engineering and data science rounds and that the research slant is this app's own; no chapter is cited, because the book could not be opened in the sandbox.

Rules of sitting (fix pass): a calculator is allowed (the page marks exact figures, and several keys need a logarithm or a power); no search engine and no notes. The check box reads accordingly.

Draw (fix pass): each Quickfire draws 6 from `bank/ml` with `difficulty: [3, 4]` and two marker tags (`ml-quick` plus `quick-v1` or `quick-v2`, written by `gen_lib.write` on the bank theory items). The marker leaves out the families of that version's fixed Quickfire items (version 1: `scaling-law`, `ip-features`; version 2: `ip-stream`, `gpt-hardware`, `flop-memory`), so a sitting never deals a drawn question beside a fixed one of its family. The linear-probe bank item (no lesson teaches probes) is in neither pool and is a bank-deck item only. Pool sizes: 25 and 23 items. Drawn paces are at most 200 s each (most 160 s), so the Quickfire needs at most 1,330 of its 1,500 s with the fixed 330 s.

Freshness: a first draft passed fresh-check yet repeated course setups, so it was rewritten after a stem survey, and the second read found five more breaches. Fix pass: `ml4-returns-to-go` is now `ml4-gae` (generalised advantage estimate over a rollout with episode ends and a bootstrap value; no lesson codes it), `ml3-calibration-error` is `ml3-adaptive-ece` (equal-count runs cut by whole-number positions; the lesson's bins are equal-width), `ml2-count-params` is `ml2-llama-params` (grouped-query attention, gated MLP, RMS norms, tied head; the lesson counts a plain GPT and a CNN), `v2-rank-auc` is `v2-average-precision` (no lesson ranks and averages precision), and `v2-clustered-benchmark` is `v2-prompts-samples` (prompts by samples, variance components, which spend halves the standard error; the lesson's setup is passages with a design effect). `v2-direct-indirect` has a new setup (two later heads share the indirect effect) and `ml2-head-index` a fused query-key-value layout. Methods still shared with a taught idea, no setup shared: `ml1-knn-error` (bias-variance sum), `ml3-penalised-loss`, `ml2-window-overlap`, `ml3-loss-floor`, `v1-one-seed-claim` (spread across seeds, paired seeds; `nn-train` l13 and l16), `v2-loss-down-score-flat` (clean and flagged scores; `post-train` l15), `v2-prompts-samples` (standard errors, `post-train` l13).

| Slot | Version 1 | Version 2 |
| --- | --- | --- |
| Quick a | exact match from per-token accuracy | indirect effect split over two later heads |
| Quick b | probe z against base rate | ring all-reduce bytes |
| Worked 1 | mixture-of-experts counts | speculative decoding speed-up |
| Worked 2 | gradient noise scale, steps and examples | weight moving average lag |
| Worked 3 | Cohen's kappa for two graders | prompts by samples, variance components |
| Worked 4 | off-policy importance sampling | lambda-return weights |
| Code | nucleus (top-p) filter | average precision of a ranking |
| Talk | one-seed optimiser claim | contamination and flat score |

No template is shared between the two versions. Both coding papers are new tasks with no lesson twin (sorting plus a running total in each), both at difficulty 4 and pace 900 s; both versions have fixed Quickfire items at 4 and 4.

Checks: validator 0 errors; voice scan 0 and 0 at 35 words; `check_numbers.py` strict, exit 0 through the runner (and directly with `ZQ_NUMBERS_STRICT=1`); `grade-all --code --strict-feedback --timing` 0 failures on all six files; playthrough of both mocks green at desktop and `--mobile`; fresh-check 0 hits; same-course-reuse nothing. Hidden tests never decide a bin or a tie by dividing floats: the bin rule of `ml3-adaptive-ece` is whole-number positions, written out in the prose.
