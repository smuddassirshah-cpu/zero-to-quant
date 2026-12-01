NEXT_PROMPT-AI: AI strand sessions (after session AP, 1 Dec)

AI-strand sessions only; audit sessions use `NEXT_PROMPT.md`. Read CLAUDE.md, PLAN 8 (A9, A11, A12), DECISIONS and KNOWN_ISSUES "Session AO" and "session AP" entries, `docs/briefs/ai-wave-ao.md` (setup, worktree and scratch rules), `docs/briefs/ai-audit-ao.md`, `docs/reports/ai-audit-log.md`.

Setup: create worktrees yourself (`git worktree add -b <name> /home/user/wt/<name> HEAD`; the Agent tool's isolation branches from the default branch). Rebuild the venv (`.github/actions/zq-setup/requirements.txt`, Python 3.12) and local CDN (`app/tools/fetch-local-cdn.sh <dir>`) in your scratchpad and update the paths in `ai-wave-ao.md`. AI-strand engine items continue from 1438 (check `grep -n "^14[0-9][0-9]\. " docs/ENGINE-BACKLOG.md | tail -3` first: 1414 to 1436 were taken by AO part 3). Before any fast-forward of `claude/amazing-wright-d4mx7i`, merge it into the harness branch.

1. If the Fable limit has reset (after 7 Dec 08:00 UTC), resume A11 in log order: fix-pass reads for ml-int (1c6d6af), ai-safety (efcda06), cnn (57d0444, then cnn round 2); backprop round 2; info and makemore (restart); then ai-basics, ai-use, ai-papers, gpt, representations, rl, sequence. Never move audits to another model without the user.
2. Meanwhile (Opus or Sonnet): A12 warm-up rows. Write `docs/briefs/ai-warmup.md` first: `content/warmup.json` and the Today warm-up are arithmetic only, so decide what a strand warm-up row is (for example log2, exp and softmax mental figures), shown only with `settings.aiToday`; then the engine item and content.
3. Engine 1420 (fluency sets in `same-course-reuse --all`): AI sets are clean; 21 quant sets still fail (KNOWN_ISSUES session AP), so ship it with a waiver baseline or wait for the audit session.
4. Network-gated: paper claims only if `curl -sI https://arxiv.org` succeeds (403 on 1 Dec). Phone timing (A2): ask the user.

Acceptance: validator 0 errors; touched number scripts pass strict (`--timeout 300`); `same-course-reuse --file` 0 on every touched fluency set and `--all` 0; `curriculum-hours.mjs --check`; green `acceptance.yml` on the pushed HEAD.

Expected census: quant lessons 1,236, levels 283, hours gap 0; AI lessons 252, levels 63, mocks 3; fluency sets 107 (families 358); drills 284 (mi 14); validator 0 errors (about 6,486 warnings).
