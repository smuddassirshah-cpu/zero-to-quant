# Topic exam 3.6 (Research and safety)

`app/content/exams/topic-3.6.json`, named `Frontier AI` as in the curriculum: 30 items over `interp`, `ai-papers`, `ai-safety` and `ml-int`. Ramp 6, 15, 6, 3; all 13 skills tested twice or more. Paces add to 88.8 minutes; `minutes` 95, `pass` 0.7. Written by `docs/briefs/exam-3.6-scripts/assemble.py`, checked by `check_numbers.py` (937 checks, strict, 0 uncovered numbers); the exam file is never edited by hand.

Freshness, item by item (after the fix pass, `docs/reviews/review-exam-3.6.md`). No item repeats a lesson, review, homework or problem-set question, option set or setup.

Setup plus method shared with a course item: only the three exit items, which follow the demos the exit names. They are `e-reward-fix` (ai-safety l2, l3 and homework-1), `e-toy-figure` (interp l10, l11) and `e-eval-report` (ai-safety l7, l8).

Items that run a taught calculation the other way, on numbers and a setup the courses do not use (declared, so the count is honest; the method is the inverse of the course's, not the course's own):
- `e-induction-offset` (interp l5, l7: the offset from k): k from the offset, a 9-back head.
- `e-patched-value` (interp l14, review-4): the patched value from a share, on 3.0, $-4.0$ and 0.35.
- `e-potential-back` (ai-safety l3): the potential from a bonus, at $\gamma = 0.8$.
- `e-classes-from-loss` (ml-int l4): the class count from a first loss of 6.6846 nats.
- `e-student-from-pgr` (ai-safety l11): the student from a PGR, on 54%, 84% and 40%.

Items re-authored with a new setup: `e-loop-discount` is now a three-cell ring whose pad pays on every third move (a sum the learner derives, with a payout to solve for); `e-pooled-rows` a panel of 80 firms over 250 days; `e-costs-t` part 3 asks for the days needed for $t \ge 2$; `e-passk-reaches-one` asks the smallest $k$ for pass@$k \ge 0.9$ on 12 samples with 3 successes; `e-exponent-from-percent` is a cut per doubling (base 2); `e-rate-for-deployment` is 2,500 attempts at 10%; `e-l2-inside-adam` part 1 has a data gradient of $-0.1$ and a first step whose sign the penalty flips; `e-mean-ablation-stream` part 3 asks for the mean-ablated reading where the head wrote nothing. Every other item takes a new object or question.

Code items: `e-reward-fix` has 14 hidden tests (the last separates a discounted from an undiscounted follow) and `e-toy-figure` 11 (a second planted model with columns off the axes catches a largest-entry or summed-entry length and a median in place of the mean). Each surviving wrong solution found by the second reader has a mutant and a `byKey` line.

Checks: validator 0 errors; voice scan 0 and 0; `check_numbers.py` strict through the runner; fresh-check 0 hits; same-course reuse no errors; grade-all `--code --strict-feedback --timing` 0 failures, no slow case; playthrough green, desktop and mobile.

The validator adds the exam to `content/manifest.json`; nothing else needs registering.
