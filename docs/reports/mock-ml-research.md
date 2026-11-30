# ML research mock: bank family, two versions, prep path, readiness rows

Files: `bank/ml-1` to `ml-4` (36 items: 32 theory, 4 Python code with 3 to 4 mutants each), `exams/mock-ml-research.json` and `-2` (`versionOf`), path `interview-ml` in `prep.json` (27 lines added, nothing else changed), 102 optional AI-strand rows in `docs/readiness.md` (no `readiness.json` change needed). Scripts: `docs/briefs/mock-ml-scripts/` (`gen_items.py`, `gen_mocks.py`, `check_numbers.py`).

Each version: Quickfire (25 min, 6 drawn from `bank/ml` plus 2 fixed), Worked problems (40 min, 4 items of 3 parts), Coding (25 min, one fixed task: a draw on a later paper trips a playthrough check, inbox), Research discussion (20 min, `longform`), two checks; every paper `pass: 0.7`. `models` cites one guide (Chang, O'Reilly 2023), marked reported, no firms.

Checks: validator 0 errors; voice scan 0 and 0; `check_numbers.py` strict, exit 0 through the runner; `grade-all --code --strict-feedback` 0 failures on all six files; playthrough of both mocks and `--bank ml-1` to `ml-4` green at desktop and `--mobile`; census 1,236 lessons, 283 levels; `curriculum-hours --check` OK; fresh-check 0 hits; same-course-reuse nothing.

Freshness: a first draft passed fresh-check but repeated course setups; it was rewritten after a stem survey. Five items still share a method with a taught idea: `ml1-knn-error` (bias-variance sum), `ml3-penalised-loss`, `ml2-window-overlap`, `ml3-loss-floor`, `ml2-count-params`.

| Slot | Version 1 | Version 2 |
| --- | --- | --- |
| Quick a | exact match from per-token accuracy | direct, indirect and total effect |
| Quick b | probe z against base rate | ring all-reduce bytes |
| Worked 1 | mixture-of-experts counts | speculative decoding speed-up |
| Worked 2 | gradient noise scale, steps and examples | weight moving average lag |
| Worked 3 | Cohen's kappa for two graders | clustered design effect |
| Worked 4 | off-policy importance sampling | lambda-return weights |
| Code | nucleus (top-p) filter | AUC by pair ranking |
| Talk | one-seed optimiser claim | contamination and flat score |
