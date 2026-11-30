## Common rules for AI-strand content agents (session AK, wave prompts)

Setup: you are in your own git worktree. First run `git checkout -B <your branch> 79b17fec`. Commit each level on that branch as you finish it, message "<course> L<n>: <level name>", ending with:

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01E26gTKcdA5m4FXZMhSZxDF

You may run git add and git commit in your worktree. Never push, never merge.

Binding, in this order: `docs/briefs/ai-strand-interfaces.md` (shared data folder, autograd, per-level ops modules, venv and local CDN paths); your course brief `docs/briefs/<course>.md`; `docs/LEVEL-BRIEF.md`; `docs/AUTHORING.md` (read in full, including section 9 on strand `ai` and the `trainer` widget and canvas extensions documented there and in `app/js/engine/canvas/README*.md`). Use lesson ids, names, objectives and skills from your `course.json` exactly; you do not edit `course.json` (propose changes in your report).

The strand is new: no other AI lessons exist yet, and other agents are writing other AI courses at the same time. Where your brief tells you to read an AI lesson that does not exist yet, read its brief section instead and keep your numbers consistent with it.

Per level, before committing (SESSION PROTOCOL 4): validator 0 errors for your files (`node tools/validate.mjs 2>&1 | tail -5` from `app/`); voice scan 0 and 0 (`docs/reviews/voice-scan.py`, `VOICE_BASE` your course folder); a committed number script `docs/reports/<course>-L<n>-numbers.py` run with the venv, exit 0; playthrough of every new file green with and without `--mobile`, using the local CDN path. Report to `docs/reports/<course>-L<n>.md`; engine limitations as bullets in `docs/BACKLOG-INBOX.md`.

Edit only: your course folder, files with your course prefix in `app/content/data/ai/` (and `autograd.py` only if you are the backprop L4 author), your reports and number scripts, BACKLOG-INBOX bullets. Hand back at most six lines per level.

Code widgets (ENGINE-BACKLOG 1263): every Python `code` widget carries at least two `mutants`, the bug the lesson teaches among them: `"mutants": [{ "source": "<whole plausibly wrong Python>", "test": <hidden test index it must first fail>, "symptom": "<one sentence>" }]`. Check with `node tools/grade-all.mjs --file <path> --code --local-cdn <pkgs>` (without `--code` no Python runs): solution passes, starter fails, each mutant fails its named test. When a mutant passes, add a test.

Playthrough flags: `--lesson <course>/<id>`, `--set <course>/review-N` or `homework-N`, `--problems <course>/problems-N` (problem sets are not playable with `--set`), `--exam <id>`. Shared modules (`autograd.py`, `rl_ops_l3.py`, `rl_ops_l4.py`, `cnn_ops_l2.py` and the like) are frozen once merged: ship them byte-identical, never edit them.

Number scripts run strict (ENGINE-BACKLOG 1267, `docs/LEVEL-BRIEF.md`): every number on screen (decimals, fractions, %, money, units, arithmetic, numbers over 100, words like "a third") is compared by a check, or marked `L.literal("<text>", why="...")`. Run with `ZQ_NUMBERS_STRICT=1`; it must exit 0.

Learning loops (AUTHORING section 9): a code widget that trains, updates or searches carries one hidden test of a short seeded run compared exactly (a loss or value after 3 to 10 steps, computed in the number script), not only a threshold.

Same-course reuse (CI static job): before committing, `node tools/same-course-reuse.mjs --all 2>&1 | grep -E "\] (\[[a-z-]+\] )?error "` from `app/` must list nothing for your files (the tool prints `] error  `; a pattern with two leading spaces matches nothing) (problem sets and exams must not retell a lesson, review, homework or exam sentence of the same course).

Source bans (ENGINE-BACKLOG 1268): never search the learner's source text in a test; use `zq_no(*names, loops=False, attrs=(), ops=())` or `zq_uses(...)` (syntax tree; comments and strings never count). The validator warns `[source-ban]`; your files must have none.

Number scripts run in CI with one BLAS thread (`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_CORETYPE=Haswell`): run yours that way too, or through `node tools/run-number-scripts.mjs --python <venv> --only <your script>`, which sets them. Never state an exact figure for a run that diverges or overflows; state a threshold that holds under any summation order.

Run number scripts through the CI runner, never directly: from `app/`, `node tools/run-number-scripts.mjs --python <venv> --only <course>-L<n>` (it sets CI's environment). Any edit to a content file reruns that level's number script this way, whoever makes it. A number script that executes hidden tests must `exec(ZQ_LIB, ns)` (from `numbers_lib`) into the test namespace and run each test's `setup`.

`claim(True, ..., covers=...)` fails (coverage by fiat): recompute every number you mark covered, or use `literal(value, why=...)` with a real reason.

Feedback reachability (ENGINE-BACKLOG 1269): `node tools/grade-all.mjs --file <path> --code --strict-feedback --local-cdn <pkgs>` passes for your files: every hidden test that a recorded mutant fails first has a `byKey` line naming that mistake, and every `byKey` test line is reached by at least one mutant. Every slip line's wrong value comes from its named slip applied once to the printed numbers (check it in the number script).

Typed-operand claims (session AK): a claim such as `claim(2 + 6 + 5 - 1 == 12, covers=[12])` checks arithmetic, not that its operands are the screen's figures. `numbers_lib` lists them at the end of a run ("check by hand: ... typed operands"). Prefer computing the operands from the model or data; second readers check every listed claim's operands against the screen.

Rounded inputs (ENGINE-BACKLOG 1270): every numeric key whose screen shows rounded inputs is checked with `lv.shown_route(ref, path, fn, shown_inputs)`, so a learner who follows the screen's figures lands inside the tolerance.
