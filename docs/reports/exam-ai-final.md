# AI strand final

`app/content/exams/mock-ai-final.json`: 4 papers (50, 50, 60, 70 min, pass 0.7), 31 items, 3 checks. Ramp 1, 12, 13, 5 at difficulties 2 to 5. All 17 AI courses reached (the census lists 17, not 21); 25 items join two courses or more. Three short code items, none trains.

Kind: a mock. The validator accepts only `topic-`, `stage-` or `mock-` exam files, and no strand-level kind exists (F18 is still open), so the AI final is a mock. That keeps it out of the stage count, readiness, hours and role sums. It still counts as census "mock 17" and shows on Review when the AI strand is hidden; both are in BACKLOG-INBOX.

Twins (same setup and method as a course item, by design): `f-tiny-budget` (gpt l13 to l15), `f-ablation-table` (ai-papers l3), `f-patch-heads` (interp l14, plus an indirect-effect test) and `f-dirt-loop` (ai-safety l2 to l3). Borderline cases: `f-never-stops` (post-train l3 end marker, asked from the symptom) and `f-bf16-steps` (gpt l18 stall, applied to Adam steps).

Checks: validator 0 errors; voice 0 and 0; `check_numbers.py` strict exit 0, directly and through the runner (1,153 checks, 0 literals); fresh-check 0 hits; same-course 0 errors; grade-all `--code --strict-feedback` 0 failures; playthrough green with and without `--mobile`; census lessons 1,236, levels 283; `curriculum-hours --check` OK. Backlog bullets: 2.
