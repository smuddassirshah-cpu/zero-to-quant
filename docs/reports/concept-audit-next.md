# Concept audit: next (1 Dec 2026, audit session 14, end)

State: `concept-audit-log.md`, `concept-audit-notes.md` (session 14). Work is on the harness branch, merged to `claude/amazing-wright-d4mx7i`.

Closed in session 14: functions L4, equations L4, quadratics L4, limits L4 and L5 (round 3), integrals L4 (round 3), multivar L4 and L5 (round 3), elimination, least-squares (round 2), numpy-pandas (round 2), testing L1 to L3 (round 2). Fully closed courses now include functions, equations, quadratics, limits, integrals, multivar.

Open, fixes merged, next round owed (blind, with the previous fix's fix-pass read folded in):
- regression L1 to L3: round 4 (reads round 3 fix `a957be9..506ffae`).
- eigen L1 to L3: round 4 (reads round 3 fix `74a1a58..5239822`).
- stat-learning L1 to L3: round 2 (reads `5b9f3c2..818eee2`). First check: l3 s0 canvas redrawn from fits 60 to 79, chosen to include an outlier set; over all 200 sets degree 9 spreads more than degree 1 only through two sets. Judge the variance claim itself on that generator.
- validation L1 to L3: round 2 (reads `3a2742d..66d86ff`). Judge l11 q-last-day (key 0.1 kept by restating the premise) and l6 s7 test 6 (swapped splitter).
- fin-ml L1 to L3: round 2 (reads `fc5c394..942d5d8`). An existing l11 hidden test uses skew −1.5 with kurtosis 3 (impossible): needs a user ruling to change.
- ensembles L1 to L3: round 2 (reads `ca38f4d..41f0d27`). Run its concepts script with `OMP_NUM_THREADS=1`.

Not yet audited: testing L4, eigen L4, stat-learning L4; then the remaining Stage 1, 2 and 3 courses; exams after their courses close; bank `fresh-check` hits (KNOWN_ISSUES session AK).

## Verdict

26 log rows in session 14 over 16 courses. New `wrong` per round 1 ran from 0 (functions, equations, elimination) to 15 (fin-ml). The Stage 2 ML code courses carry the most: wrong graded keys, hidden tests that pass leaking or test-tuned programs, misrouted feedback. Severity calibration differed between auditors, so the orchestrator ruled once (DECISIONS, audit session 14).
