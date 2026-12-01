NEXT_PROMPT-AI: AI strand sessions (after session AK, 1 Dec)

AI-strand sessions only; audit sessions use `NEXT_PROMPT.md` (DECISIONS "Session AK"). CI run 69 on 3e281956 was green.

Read CLAUDE.md, PLAN 8 (A9), DECISIONS and KNOWN_ISSUES "Session AK" entries, `docs/briefs/ai-wave-rules.md`, `docs/briefs/ai-strand-interfaces.md`, `docs/briefs/ai-strand-curriculum.md`.

Scope: the user authorised maximum concurrency. Run up to six worktree agents at once, each on distinct files, with pipelined second reads and fix passes. Keep going wave after wave while more than half the usage window remains.

Wave 1, in parallel:
1. Content: `pattern: "ml-from-scratch"` on the six `mi-` drills.
2. Content: the seven fluency families planned in the curriculum and never built. Main session adds map entries first.
3. Content, two agents by stage: warn-only backlogs on merged AI levels. First number coverage before wave 4, then feedback lines (1269).
4. Engine: AST code similarity (after 1314); an AI-strand exam kind; check stage-exam `draw` sources for ai origin (A1 note). Number new items after 1314.

Wave 2: a concept audit of all 17 AI courses under `docs/briefs/concept-audit.md`. One auditor per course; log to `docs/reports/ai-audit-log.md`.

Wave 3: brief and build AI capstones (`capstones.json` has none), more AI drills, AI warm-up rows.

Network-gated: confirm the KNOWN_ISSUES paper claims only if `curl -sI https://arxiv.org` succeeds. Phone timing (A2) needs the user's phone; ask, never estimate.

Context: exam freshness is judged by setup plus method, capped at about 4 shared setups listed truthfully. Full number runs: `--jobs 3 --timeout 600`. Agents finish playthroughs in the foreground before handing back.

Acceptance: validator 0 errors; touched number scripts pass; same-course reuse 0 errors; `curriculum-hours.mjs --write` then `--check`; green `acceptance.yml` on the pushed HEAD.

Expected census: quant lessons 1,236, levels 283, hours gap 0; AI lessons 252, levels 63, mocks 3; validator 0 errors (6,441 warnings); number scripts 507.
