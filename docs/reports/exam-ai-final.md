# AI strand final

`app/content/exams/mock-ai-final.json`: 4 papers (50, 50, 60, 70 min, pass 0.7), 31 items, 3 checks. Ramp 1, 12, 13, 5 at difficulties 2 to 5. All 17 AI courses reached; 26 items join two courses or more. The correct option is the longest in 3 of the 15 choice widgets. Three short code items, none trains. Built by `docs/briefs/exam-ai-final-scripts/make_exam.py` (with `code_items.py`); `check_numbers.py` is route B.

Kind: a mock. The validator accepts only `topic-`, `stage-` or `mock-` exam files and no strand kind exists yet (another agent is adding one), so the final stays a mock. The census counts it in "mock 19 (mock versions included)"; it still shows on Review when the AI strand is hidden (BACKLOG-INBOX).

## Fix pass (review-exam-ai-final)

Sixteen items were re-authored or rebuilt: `f-pair-gain`, `f-mixed-model`, `f-chatbot-units`, `f-entropy-bonus` (code), `f-bf16-moment`, `f-tiny-budget` (parts 1 and 2), `f-answered-only`, `f-gate-bias`, `f-max-bias`, `f-league-table` (code), `f-two-paths` (code), `f-restore-loop`, `f-five-tries`, `f-gap-noise`, `f-critique-note` and part 3 of `f-blend-signals`. The detail per finding is in the review's `## Fix pass`.

## Items that share a setup and method with a course item or topic exam (4)

- `f-never-stops`: the end-marker loss mask of `post-train` l3 and review-1 item 1, asked from the symptom.
- `f-conv-days`: the strided conv shape walk and parameter count of `cnn` l7 and `topic-2.7` e-conv-layer-costs; the pool and second conv chain are new.
- `f-late-noise`: the $\hat x_0$ formula of `topic-2.7` e-x0-from-noise; its sensitivity along a schedule is new.
- `f-five-tries`: the release line with retries of `topic-3.6` e-rate-for-deployment and e-eval-report; the per-task rates are new.

Borderline, counted fresh because the question or direction is new: `f-tiny-budget` (the course's count, with shared keys and values, an untied head and the cache they shrink), `f-gap-noise` (the weak-to-strong share of `ai-safety` review-3, with its error bar and a test-size plan), `f-restore-loop` (act against state-change reward as in `ai-safety` l2, solved for the charge), `f-gate-bias` (the gated unit of `sequence` l4, solved for the bias), `f-league-table` (helpers supplied; joins `post-train` l13 clustered errors with l16's Bonferroni line), `f-two-paths` (path patching by freezing a head, beyond `interp` l14).

## Checks

Validator 0 errors (37 `[O2-long-sentence]` advisories on the exam, 20 to 24 words); voice scan 0 and 0 (no sentence over 35 words, no explanation over three sentences); `check_numbers.py` exits 0 through the runner and with `ZQ_NUMBERS_STRICT=1` (1,315 checks, 0 uncovered); fresh-check 0 hits, 1 advisory (a stock phrase shared with `gpt/problems-4`); `--cross-numbers 3` read, all coincidences of common constants (128, 256, 1,500); same-course reuse 0 errors; grade-all `--code --strict-feedback --timing` 0 failures (70 widgets, 3 code widgets, 22 cases, none over a third of its limit); playthrough green with and without `--mobile`. Backlog bullets: none new.
