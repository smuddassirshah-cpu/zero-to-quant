# AI strand capstone (`ml-research`): brief (session AP, 1 Dec; PLAN 8 A12; engine 1414)

The AI strand's one capstone. It is optional, outside role readiness, and never counted: no quant role, readiness row or Today figure reads it. The app shows the record on the You screen's Capstone card only while the AI strand is shown.

## The project

Replicate one result from a published machine learning paper, from a clean checkout, on a laptop, and write the replication note taught in `ai-papers` l12. The default project is `ai-papers`: the learner's own replication, carried out by that course's method. Another project counts only with `"equivalentOf": "ai-papers"` in the record, and only if it meets every point below.

1. **Target and tolerance.** One figure or table cell from the paper, named with its page, and a tolerance fixed before the first run (`ai-papers` l5).
2. **Scale.** Runs end to end on a laptop CPU in under two hours from a clean clone, with pinned requirements and one command. Data either ships with the repo under its licence or downloads by a script that checks a hash.
3. **Seeds and spread.** At least five seeds for any claimed difference, reported as a paired interval (`ai-papers` l9 and l10). The best seed alone is never reported.
4. **One ablation or extension** the paper does not run, stated before it is run, with its result whatever it shows.
5. **The note.** Target and tolerance, setup, results against the tolerance with intervals, what did not match and the causes checked, threats to validity (`ai-papers` l11), and what a reader can and cannot conclude.
6. **Tests.** The training step and the metric each have a test that a planted bug fails.

## The record (`app/content/capstones.json`, AUTHORING section 15)

`role: "ml-research"`, `project: "ai-papers"` (or another name with `equivalentOf`), `repo` (https), `reviewer` (the user), `date`, `rerun` (`pass` or `fail`: the reviewer's rerun from a clean clone matched the note's figures within the stated tolerance), `defence` (notes from a spoken defence of at least 20 minutes: why this target, what failed first, what the error bars cover, the one question the learner could not answer), `external: true` once reviewed. The blank record with `external: false` means not done. No placeholder record is written for this role: the quant placeholders were a user request (KNOWN_ISSUES) and do not extend to it.

## Reviewer checklist

Clone fresh; run the one command; compare each reported figure with the note within its tolerance; check that the tolerance predates the runs (commit history); check every interval says what it covers; hold the spoken defence; fill the record.

## Not in scope

No in-app grading of the project, no "ready" verdict, no mock `tracks` id. More AI drills and AI warm-up rows (A12's other parts) have their own briefs when scheduled.
