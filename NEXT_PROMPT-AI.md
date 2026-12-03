NEXT_PROMPT-AI: AI strand sessions (after session AR, 3 Dec)

Audit sessions use NEXT_PROMPT.md. Read CLAUDE.md, PLAN 8 (A9, A11), DECISIONS and KNOWN_ISSUES "session AO" to "session AR" entries, docs/briefs/ai-wave-ao.md (setup, worktree and scratch rules), docs/briefs/ai-audit-ao.md, docs/reports/ai-audit-log.md.

Setup: create worktrees yourself (git worktree add -b <name> /home/user/wt/<name> HEAD). Rebuild the venv (.github/actions/zq-setup/requirements.txt, Python 3.12) and local CDN (app/tools/fetch-local-cdn.sh <dir>) in your scratchpad and update the paths in ai-wave-ao.md. AI-strand engine items continue from 1442 (grep the backlog first). Before any fast-forward of claude/amazing-wright-d4mx7i, merge it into the harness branch; it is 5 commits behind (session AR could not push it), so ask the user before fast-forwarding. CI runs on push to amazing-wright only; on the harness branch start it with a workflow_dispatch (mode changed), once.

1. If the Fable limit has reset (after 7 Dec 08:00 UTC), resume A11 in log order: fix-pass reads for ml-int (1c6d6af), ai-safety (efcda06), cnn (57d0444, then cnn round 2); backprop round 2; info and makemore (restart); then ai-basics, ai-use, ai-papers, gpt, representations, rl, sequence. Never move audits to another model without the user. Before the reset there is no AI-strand task queued: ask the user rather than invent one.
2. Network-gated: paper claims only if curl -sI https://arxiv.org succeeds (403 on 1 and 3 Dec). Phone timing (A2) and a phone look at the AI figures round (now with gamma 0.95 prompts): ask the user.

Done in session AR: engine 1439 to 1441 (report docs/reports/engine-pass-aq2.md); warmup-ai.json backup gamma 0.95, v to 100. test-screen-states.mjs needs --local-cdn.

Acceptance: validator 0 errors; touched number scripts pass strict (--timeout 300); same-course-reuse --all 0 errors; test-figures.mjs (84); curriculum-hours.mjs --check; green acceptance.yml on the pushed HEAD.

Expected census: quant lessons 1,236, levels 283, hours gap 0; AI lessons 252, levels 63, mocks 3; fluency sets 107 (families 358); drills 284 (mi 14); validator 0 errors (about 6,506 warnings).
