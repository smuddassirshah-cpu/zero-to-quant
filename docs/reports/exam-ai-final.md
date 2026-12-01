# AI strand final

`app/content/exams/mock-ai-final.json`: 4 papers (50, 50, 60, 70 min, pass 0.7), 31 items, 3 checks. Ramp 1, 12, 13, 5 at difficulties 2 to 5. All 17 AI courses reached; 26 items join two courses or more. The correct option is the longest in 1 of the 14 choice widgets and the shortest in 4. Three short code items, none trains. Built by `docs/briefs/exam-ai-final-scripts/make_exam.py` (with `code_items.py`); `check_numbers.py` is route B.

Kind: a mock. The validator accepts only `topic-`, `stage-` or `mock-` exam files and no strand kind exists yet (another agent is adding one), so the final stays a mock. The census counts it in "mock 19 (mock versions included)"; it still shows on Review when the AI strand is hidden (BACKLOG-INBOX).

## Fix pass (review-exam-ai-final)

Sixteen items were re-authored or rebuilt: `f-pair-gain`, `f-mixed-model`, `f-chatbot-units`, `f-entropy-bonus` (code), `f-bf16-moment`, `f-tiny-budget` (parts 1 and 2), `f-answered-only`, `f-gate-bias`, `f-max-bias`, `f-league-table` (code), `f-two-paths` (code), `f-restore-loop`, `f-five-tries`, `f-gap-noise`, `f-critique-note` and part 3 of `f-blend-signals`. The detail per finding is in the review's `## Fix pass`.

## Items that share a setup and method with a course item or topic exam (4)

- `f-never-stops`: the end-marker loss mask of `post-train` l3 and review-1 item 1, asked from the symptom.
- `f-conv-days`: the strided conv shape walk and parameter count of `cnn` l7 and `topic-2.7` e-conv-layer-costs; the pool and second conv chain are new.
- `f-late-noise`: the $\hat x_0$ formula of `topic-2.7` e-x0-from-noise; its sensitivity along a schedule is new.
- `f-five-tries`: the release line with retries of `topic-3.6` e-rate-for-deployment and e-eval-report; the per-task rates are new.

Borderline, declared as such (the delta review's reading): `f-pair-gain` (the weighted row entropies and the mutual information of `info` l9 on new counts, in the clothes of a bigram against a unigram; the in-sample reading is new) and `f-gap-noise` (part 1 is the gap recovered of `ai-safety` l11 and review-3; the error bar and the test-size plan carry the item). Counted fresh because the question or direction is new: `f-gate-bias` (the gated unit of `sequence` l4, solved for the bias), `f-league-table` (helpers supplied; joins `post-train` l13 clustered errors with l16's Bonferroni line), `f-two-paths` (path patching by freezing a head, beyond `interp` l14; a final norm makes the three shares non-additive, so each needs its own rerun).

Shared setups: 4 (the list above), plus the two borderline items, 6 at most. `f-tiny-budget` and `f-restore-loop` were re-authored in the delta fix pass with setups no lesson, review or bank item holds: a sliding-window head (scores, cache bytes, loss fit, the weights that halve the reducible loss) and an agent that sets a flag without the work (return gap, the audit rate that equals the work's rate, the return at a lab's rate, the agent's choice).

## Fix pass (delta read)

`f-answered-only` counts scaled by 10 so each within-group gap is about 3 standard errors and the key holds; the `noise` option is now wrong for that reason. `f-two-paths` and `f-league-table` each gained a hidden test and a mutant that fail the two surviving wrong solutions. `f-max-bias` part 3 is now numeric, with double Q-learning named in the stem. Wording fixed in `f-five-tries`, `f-blend-signals`, `f-critique-note`, `f-mixed-model`. Detail in `docs/reviews/review-exam-ai-final-delta.md`, `## Fix pass`.

## Checks

Validator 0 errors (37 `[O2-long-sentence]` advisories on the exam, 20 to 24 words); voice scan 0 and 0 (no sentence over 35 words, no explanation over three sentences); `check_numbers.py` exits 0 through the runner and with `ZQ_NUMBERS_STRICT=1` (1,360 checks, 0 uncovered); fresh-check 0 hits, 1 advisory (a stock phrase shared with `gpt/problems-4`); `--cross-numbers 3` read, all coincidences of common constants (128, 256, 1,500); same-course reuse 0 errors; grade-all `--code --strict-feedback --timing` 0 failures (3 code widgets, 23 cases, none over a third of its limit); playthrough green with and without `--mobile`. Backlog bullets: none new.
