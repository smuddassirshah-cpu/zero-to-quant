# Concept audit: next (1 Dec 2026, audit session 15, end)

State: `concept-audit-log.md`, `concept-audit-notes.md` (session 15). Work is on the harness branch, merged to `claude/amazing-wright-d4mx7i`.

Closed in session 15: regression L1 to L3 (round 5), validation L1 to L3 (round 3), fin-ml L1 to L3 (round 4), ensembles L1 to L3 (round 4), eigen L4 (round 3) and L1 to L3 (round 4), stat-learning L4 (round 2) and L1 to L3 (round 2), testing L4. Fully closed courses now add eigen, stat-learning and testing.

Open, fixes merged, next round owed (blind, with the previous fix's fix-pass read folded in):
- alpha L1 to L3: round 3 (reads `7863d55..98980b5`). Round 2's serious finding was a one-seed key in l12 `screens[7]`; check every signal claim on fresh seeds.
- backtest L1 to L3: round 4 (reads `ba1540a..e56f6c4`). Round 3 found only shown equations false at printed precision.
- arma L1 to L3: round 3 (reads the round 2 fix, `fix-s15-arma-r2`; its range is in `docs/reviews/audit-arma-1-3-r2.md` `## Fix pass`). Printed figures recur in every round.

Not yet audited: the other Stage 2 and 3 courses (opt-dash, coint, garch, convex, stat-models, momentum-rep, algebra, topology), then Stage 1 (analysis, linear-maps, complex, vector-calc, cpp-pricing, options, trees, taylor, plotting, git, pytest, sql) and Stage 0 (proof); backtest, alpha and arma L4; exams after their courses close; bank `fresh-check` hits.

## Verdict

First reads of three Stage 2 trading courses found 9 to 22 new `wrong` each, mostly misrouted code feedback lines, printed figures from rounded inputs and claims from one seed. Courses that had already had two or more rounds converged in one more. Expect three or four rounds for any Stage 2 code course.
