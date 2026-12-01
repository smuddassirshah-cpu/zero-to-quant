NEXT_PROMPT: concept audit session 15 (after session 14 and AI session AO)

(AI-strand sessions use `NEXT_PROMPT-AI.md`; they number engine items from 1401.)

Read CLAUDE.md, `docs/reports/concept-audit-next.md`, audit notes session 14 and DECISIONS "Audit session 14" (verdict calibration). If the census disagrees with the figures below, fix the state files first.

Push to the harness branch; fast-forward `claude/amazing-wright-d4mx7i` only when no CI run is in progress there (session AO also pushes there: fetch and merge first, keeping both sides of DECISIONS and ENGINE-BACKLOG).

Auditors and readers on Fable, fixers on Opus. Rebuild the shared prompts from `docs/briefs/concept-audit.md` and the session 14 notes (checks read the JSON; a scratch folder per round; append to the inbox unread; `--local-cdn` in worktrees; `--problems` for problem sets).

1. Open rounds: stat-learning round 2 (first: l3 s0 canvas claim), validation round 2 (l11 key premise, l6 s7 test 6), fin-ml round 2, ensembles round 2, regression round 4, eigen round 4. Each reads its previous fix as a fix-pass read.
2. testing L4, eigen L4, stat-learning L4.
3. Remaining Stage 1, 2 and 3 courses; exams after their courses close; bank `fresh-check` hits.
4. For the user: fin-ml l11 has an existing hidden test with an impossible skew and kurtosis pair; changing it needs their ruling.

Acceptance: validator 0 errors; edited files played desktop and mobile; a green `acceptance.yml` run on the pushed HEAD.

Expected census: lessons 1,236; levels 283; reviews 283 (items 2,558); exams 35 topic, 4 stage, 16 mock; drills 276; Fluency 107 (families 358); problem sets 230 (items 817); bank 40 files, 436 items; hours 3,695, gap 0; edges 267; validator 0 errors (about 6,490 warnings); number scripts 514.
