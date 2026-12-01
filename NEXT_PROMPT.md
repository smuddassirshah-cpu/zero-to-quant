NEXT_PROMPT: concept audit session 16 (after audit session 15)

(AI-strand sessions use `NEXT_PROMPT-AI.md`; they number engine items from 1401.)

Read CLAUDE.md, `docs/reports/concept-audit-next.md`, audit notes session 15 and DECISIONS "Audit session 15" (fin-ml l11 test ruling, half-unit ties, script comments not counted). If the census disagrees with the figures below, fix the state files first.

Push to the harness branch; fast-forward `claude/amazing-wright-d4mx7i` only when no CI run is in progress there (AI sessions also push there: fetch and merge first, keeping both sides of DECISIONS, ENGINE-BACKLOG and the inbox).

Auditors and readers on Fable, fixers on Opus. Rebuild the shared prompts (common, auditor, fixer, reader) from `docs/briefs/concept-audit.md` and the session 14 and 15 notes: checks read the JSON; a scratch folder per round; the inbox appended blind; `--local-cdn` in worktrees; worktrees start at the root commit, so name the base commit; fixers search the whole course for sentences quoting what they change.

1. Open rounds: alpha round 3 (reads `7863d55..98980b5`), backtest round 4 (reads `ba1540a..e56f6c4`), arma round 3 (reads `6a52843..2b30feb`).
2. Stage 2 and 3 courses not yet audited: opt-dash, coint, garch, convex, stat-models, momentum-rep, algebra, topology; then alpha, backtest L4.
3. Stage 1 courses not yet audited (list in `concept-audit-next.md`); exams after their courses close; bank `fresh-check` hits.
4. Small open items (KNOWN_ISSUES session 15): stat-learning l17 repeatability test 8 (Opus); testing L2 l6 and l8 dead `error` lines (delta read).

Acceptance: validator 0 errors; edited files played desktop and mobile; a green `acceptance.yml` run on the pushed HEAD.

Expected census: lessons 1,236; levels 283; reviews 283 (items 2,558); exams 35 topic, 4 stage, 16 mock; drills 284; Fluency 107 (families 358); problem sets 230 (items 817); bank 40 files, 436 items; hours 3,695, gap 0; edges 267; validator 0 errors (about 6,500 warnings); number scripts 516.
