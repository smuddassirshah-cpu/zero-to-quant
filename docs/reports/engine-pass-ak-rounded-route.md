# Engine pass AK: rounded route (item 1270)

- `Level.shown_route(ref, path, fn, shown_inputs, label=None, exact_inputs=None)` in `app/tools/numbers_lib.py`: evaluates the working on the printed inputs, fails outside the key's band naming both, and with `exact_inputs` reports the drift of the rounded route.
- `Level.check_shown_arithmetic()`, run by `report()`: reads plain `a op b = r` and `e^x = r` working in on-screen text where r is the key (within 1%), prints "check by hand" when the working falls outside the band. Never a failure; anything it cannot parse is skipped.
- Tests in `app/tools/test-numbers-lib.py` (system python and venv): unreachable key fails, wider band or more places passes, aid flags a constructed case and stays silent on an unparseable one.
- Docs: `docs/LEVEL-BRIEF.md`, `docs/AUTHORING.md` section 9, `docs/ENGINE-BACKLOG.md` 1270.
- Warnings on current AI scripts: 1 (info-), 0 in every other AI course. The review cases are not flagged: their screens do not print the working in `a/b = r` form, so only `shown_route` catches them.
- All AI scripts pass via `run-number-scripts.mjs`; `ci-coverage` 0 problems.
