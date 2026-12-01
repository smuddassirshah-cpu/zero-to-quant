# AI strand, session AO (1 Dec): wave brief

Binding with `docs/briefs/ai-wave-rules.md`, which this file overrides on setup, attribution and paths.

## Setup for every agent

- You are in your own git worktree, branched from the harness branch. Commit there with git add and git commit; never push, never merge, never switch to another branch.
- Commit messages end with:

  Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
  Claude-Session: https://claude.ai/code/session_01E26gTQL2QhCu6JbTFNqvAj

- Venv (CI pins): `/tmp/claude-0/-home-user-zero-to-quant/3367157d-eb1b-5949-9dd0-3aefcb2226f5/scratchpad/venv/bin/python`. Local CDN: `/tmp/claude-0/-home-user-zero-to-quant/3367157d-eb1b-5949-9dd0-3aefcb2226f5/scratchpad/pkgs`. These replace the paths in `ai-strand-interfaces.md`.
- Run number scripts only through `node tools/run-number-scripts.mjs --python <venv> --only <name>` from `app/`.
- Finish every playthrough in the foreground before handing back. Hand back at most six lines; detail goes to your report file.

## Fluency families (the map: one set per host lesson, `content/courses/<course>/fluency-<lesson>.json`, AUTHORING section 16)

| Family (curriculum) | Host lesson |
|---|---|
| Array shapes and broadcasting | `backprop/l14-broadcasting-backwards` |
| Softmax and cross-entropy by hand | `backprop/l15-softmax-cross-entropy` |
| Entropy and KL in bits | `info/l6-the-extra-bits` |
| Attention arithmetic | `sequence/l8-scaled-dot-product` |
| Parameter counts | `gpt/l13-counting-parameters` |
| FLOP and memory counts | `gpt/l14-counting-compute` |
| Bellman backups | `rl/l7-value-iteration` |

Each set: 3 to 6 families drawn from what the host lesson and earlier lessons of its course teach, in that lesson's notation and numbers style; read the host lesson first. Slips are the mistakes the lesson names, each guarded with `where` or `when` so it never equals the key. Checks per set: validator 0 errors; voice scan 0 and 0; `node tools/test-fluency.mjs` and `node tools/grade-all.mjs --file <set> --fluency-seeds 60 --local-cdn <pkgs>` clean; a number script `docs/reports/fluency-ai-<course>-<lesson>-numbers.py` (pattern `docs/reports/fluency-conditional-numbers.py`) that recomputes every family's key and slips independently of the template over 60 seeds and runs strict; `node tools/same-course-reuse.mjs --all` lists nothing for your files; playthrough `--fluency <course>/<lesson>` green with and without `--mobile`. Report to `docs/reports/fluency-ai-<course>.md`. Commit per set: "fluency <course> <lesson>".

## Engine (numbered from 1401; see `docs/ENGINE-BACKLOG.md` status-block pattern)

- 1401 AST code similarity: `fresh-check.mjs` advisory beside 1314, comparing reference solutions by Python syntax tree shape (identifiers, constants and argument names normalised; statement order inside a block kept), so renamed functions and variables are caught. Keep 1314's lexical check.
- 1402 Stage-exam `draw` sources: validator error when a stage exam (or any non-AI exam) draws from a bank file, problem set or drill whose course or bank family is strand `ai`; fixture case in `tools/fixtures/mini-app` and a test in CI's static job.
- 1403 Learn and Review: AI-strand topics shown under their own "AI strand" heading within each stage, hidden with the strand's switch, instead of as ordinary rows (session AK A1 note).
- Check that the strand exam kind (1305 to 1307) needs nothing more; PLAN A9 still lists it as unbuilt. Say so in the report.

## Warn-only backlogs on merged AI levels

See the section added below once the main session has measured them.

### Measured (main session, 1 Dec, venv, `ZQ_NUMBERS_STRICT=1`)

Strict already: ai-papers, ai-safety, cnn L3, gpt L2 to L5, interp, llm-apps, ml-int, nn-train, post-train, representations. Warn-only (fail strict): ai-basics L1 to L4, ai-use L1 to L3, info L1 to L3, backprop L1 to L4, makemore L1 to L3, cnn L1 and L2, gpt L1, rl L1 to L4 or L5, sequence (agent measures). Split: group 0.8 (ai-basics, ai-use), group 1.12 (info, backprop, makemore), group stage 2 (cnn, gpt, rl, sequence).

Per level, stage A then stage B, one commit each ("<course> L<n>: strict coverage", "<course> L<n>: feedback lines"):

- A, number coverage: make the level's number script pass with `ZQ_NUMBERS_STRICT=1`, then set `coverage="strict"` in its `Level(...)` so CI enforces it. For each uncovered number, prefer a real check that recomputes it from the model or data (`expect`, `check_wrongs`, `shown_route`); use `literal(value, why=...)` only for a figure no computation states (a year, a quoted paper figure, a chosen hyperparameter), with a real reason. Never `claim(True, ...)`. A number that turns out wrong on screen is fixed in the content file and listed in the report as a finding (file, path, was, now, basis).
- B, feedback lines (ENGINE-BACKLOG 1269): `node tools/grade-all.mjs --file <path> --code --strict-feedback --local-cdn <pkgs>` passes for every file of the level. A test that a mutant fails first gets a `byKey` line naming that mistake in one sentence; a `byKey` line no mutant reaches gets a mutant that first fails that test (or the line is removed if the mistake cannot happen). Hidden tests are never changed; one may be added only if the solution passes, the starter fails and the named wrong program fails (DECISIONS session AJ).
- After any content edit: validator 0 errors, voice scan 0 and 0, the level's number script through the runner, `same-course-reuse` clean, playthrough of each changed file with and without `--mobile` in the foreground.

Report `docs/reports/ai-backlog-<group>.md`: per level, uncovered count before, checks added, literals added with reasons, content findings, feedback lines and mutants added.

### Feedback backlog outside the three groups (measured 1 Dec, `grade-all --code --strict-feedback`, one job)

interp, llm-apps, ai-safety, ai-papers: 0 failures (ai-papers homework-1 fails only under CPU load: rerun alone before believing a timeout). representations: 18 (feedback-unreachable 7, feedback-missing 11). nn-train: 89 feedback-missing before the audit fix pass, which added 28 on eight lessons. Stage B of the method above applies; CI's `grade-all --code --strand ai` is warn-only on feedback, so these never turned it red.

Scratch files: use your own folder `<scratchpad>/<your branch name>/`, never a shared name such as `r2` (a post-train auditor overwrote another agent's dump files there).
