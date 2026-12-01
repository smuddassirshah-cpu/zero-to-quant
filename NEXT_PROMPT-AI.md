NEXT_PROMPT-AI: AI strand sessions (after session AO, 1 Dec)

AI-strand sessions only; audit sessions use `NEXT_PROMPT.md`. Read CLAUDE.md, PLAN 8 (A9 to A12), DECISIONS and KNOWN_ISSUES "Session AO" entries, `docs/briefs/ai-wave-ao.md` (setup, worktree and scratch rules), `docs/briefs/ai-audit-ao.md`, `docs/reports/ai-audit-log.md`.

Setup: the Agent tool's worktree isolation branches from the default branch, not the harness branch: create worktrees yourself (`git worktree add -b <name> /home/user/wt/<name> HEAD`) and give agents the path. Rebuild the venv (`.github/actions/zq-setup/requirements.txt`, Python 3.12) and local CDN (`app/tools/fetch-local-cdn.sh`) in your scratchpad and update the paths in `ai-wave-ao.md`. AI-strand engine items number from 1414 (1401 to 1413 used; audit sessions stay below 1400). Before any fast-forward of `claude/amazing-wright-d4mx7i`, merge it into the harness branch (the audit session pushes there).

Scope: maximum concurrency, six worktree agents, readers and fixers pipelined.

1. If the Fable limit has reset (after 7 Dec 08:00 UTC), resume A11 in log order: fix-pass reads for ml-int (commit 1c6d6af), ai-safety (efcda06), cnn (57d0444, then cnn round 2); backprop round 2; info (partial ledger uncommitted in worktree `ao-audit-info`), makemore; then ai-basics, ai-use, ai-papers, gpt, representations, rl, sequence. Do not move audits to another model without the user.
2. Opus or Sonnet meanwhile: fix the six `[hidden-count]` files (KNOWN_ISSUES; leave backtest to the audit session), then make 1413 an error; A12 engine item for an AI capstone role, then briefs and content; gpt l13 `rule-billions` `scale`.
3. Network-gated: paper claims only if `curl -sI https://arxiv.org` succeeds. Phone timing (A2): ask the user.

Acceptance: validator 0 errors; touched number scripts pass strict (`--timeout 300`); same-course reuse 0 errors; `curriculum-hours.mjs --check`; green `acceptance.yml` on the pushed HEAD (run 73 failed on a runner checkout, not content).

Expected census: quant lessons 1,236, levels 283, hours gap 0; AI lessons 252, levels 63, mocks 3; fluency sets 107 (families 358); drills 276; validator 0 errors (about 6,477 warnings).
