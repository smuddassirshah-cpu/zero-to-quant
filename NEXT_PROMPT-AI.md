NEXT_PROMPT-AI: AI strand sessions (after session AK, 1 Dec)

This file drives AI-strand sessions only. Audit sessions use `NEXT_PROMPT.md`; never mix the two in one session (DECISIONS "Session AK").

State: the strand is built. 17 courses, 63 levels, 252 lessons, every level and problem set second-read and fixed; six topic exams; the strand final `exams/mock-ai-final.json`; the ML researcher mock (`mock-ml-research`, `-2`, bank `ml-1` to `ml-4`); prep path `interview-ml`. PLAN 8 A1 to A8 are ticked.

Read CLAUDE.md, PLAN 8 (A9), DECISIONS "Session AK" entries, KNOWN_ISSUES session AK lines, `docs/briefs/ai-wave-rules.md` and `docs/briefs/ai-strand-interfaces.md` before any agent touches AI content.

Next task: first confirm the last `acceptance.yml` run on `claude/amazing-wright-d4mx7i` is green (it covers engine AL, AN, AM and the exam fix passes; if red, fix that first). Then PLAN 8 A9, in this order:
1. `pattern: "ml-from-scratch"` on the six `mi-` drills (content agent; engine 1275 built the slug).
2. Warn-only backlogs on merged AI levels: number coverage on pre-wave-4 levels, then the feedback lines from 1269. One fix agent per course, Sonnet, under the wave rules.
3. Engine: an AST version of the code-similarity advisory (1314), then the AI-strand exam kind (numbered after 1305 to 1307).
4. Unverified claims in KNOWN_ISSUES: only from a session whose network reaches arxiv.org and transformer-circuits.pub.
5. Phone timing figures (A2), by hand.

Context not in state files:
- Exam freshness is judged by setup plus method; `fresh-check` (now with option sets, stems, cross-numbers) still misses re-skinned setups. Every exam or bank brief caps shared setups at about 4, listed truthfully in the report.
- Number scripts run only through `node tools/run-number-scripts.mjs --python <venv> --only <substring>`; use `--jobs 3 --timeout 600` for a full run (timeouts under load are not failures).
- Agents must finish playthroughs in the foreground before handing back.

Acceptance: validator 0 errors; touched number scripts pass through the runner; same-course reuse 0 errors (`grep -E "\] (\[[a-z-]+\] )?error "`); `curriculum-hours.mjs --write` then `--check`; a green `acceptance.yml` run on the pushed HEAD.

Expected census: quant figures unchanged (lessons 1,236; levels 283; hours gap 0); AI lessons 252 of 252, levels 63 of 63; non-sample mocks 16 (the three AI mocks are counted on the AI line).
