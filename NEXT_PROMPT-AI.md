NEXT_PROMPT-AI: AI strand build sessions (after session AK, 30 Nov)

This file drives AI-strand build sessions only. Audit sessions use `NEXT_PROMPT.md`; never mix the two in one session (DECISIONS "Session AK").

Read CLAUDE.md, `docs/briefs/ai-strand-curriculum.md`, `docs/briefs/ai-strand-interfaces.md` (binding: frozen modules, "Attention ops"), DECISIONS "Session AK" entries, PLAN section 8, KNOWN_ISSUES (session AK lines). Wave rules for every AI content agent: `docs/briefs/ai-wave-rules.md` (start each agent from the current HEAD, not the commit it names).

Next task: PLAN 8 A5 to A7, in this order.
1. Second reads and fix passes for post-train L1 and L2, interp L1 (merged, not yet read), and any level an AK agent finished after this file was written (check `git log` for "post-train L3", "interp L2", "interp L3", "ai-papers L1").
2. Remaining levels: post-train L4; interp L2 to L4; ai-papers L1 to L3 (L2 needs interp L3); ai-safety L1 to L3 (needs post-train L2 to L4, interp L4).
3. Exams: topic 2.9 once post-train closes; topic 3.6 once interp, ai-papers, ai-safety and ml-int close; the strand final; the ML researcher mock (two versions); prep path `interview-ml`.

Context not in state files:
- Every agent rule raised this session is enforced by tools: `mutants` (1263), shipped modules skip package load (1266), strict number coverage and no `claim(True, covers=...)` (1267), `zq_no`/`zq_uses` source bans (1268), `--strict-feedback` (1269). New levels must pass all of them.
- Number scripts run only through `node tools/run-number-scripts.mjs --python <venv> --only <name>` (CI's single-thread BLAS). Same-course reuse grep: `grep -E "\] (\[[a-z-]+\] )?error "`.
- The container restarted four times and the weekly usage limit stopped agents once: tell agents to commit each level as soon as it passes.
- Merged AI levels carry warn-only backlogs (number coverage, 472 feedback lines): KNOWN_ISSUES.

Acceptance: validator 0 errors; every AI number script passes through the runner; same-course reuse 0 errors; `curriculum-hours.mjs --write` then `--check`; a green `acceptance.yml` run on the pushed HEAD of `claude/amazing-wright-d4mx7i`.

Expected census: quant figures unchanged (lessons 1,236; levels 283; hours 3,695, gap 0); AI strand lessons 208 of 252, levels 52 of 63 at this file's writing; topic exams missing only 2.9 and 3.6.
