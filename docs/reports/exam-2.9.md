# Topic exam 2.9 (Language models)

`app/content/exams/topic-2.9.json`: 30 items over `gpt` L1 to L5, `post-train` L1 to L4 and `llm-apps` L1 to L3, `minutes` 95 (paces 88.7 min), `pass` 0.7. Ramp 6, 15, 6, 3 (exactly 20%, 50%, 20%, 10%). All 13 skills covered by two items or more.

Stage 2 exit: `e-gpt-exit` (difficulty 5) writes the two-block GPT's forward pass, the held-out loss in bits and the add-one bigram; 2.5121 against 3.5424 bits on the last 25,000 characters. `e-agent-harness` (5) is a harness with error results, three stops and a scorecard. They carry 14 and 17 mutants after the fix pass; every first-failed test has a `byKey` line.

Scripts: `docs/briefs/exam-2.9-scripts/` (`build.py`, `code_items.py`, `check_numbers.py` on `numbers_lib`, strict; route B through the shipped `gpt_ops`, `post_ops` modules, scikit-learn and Fractions; `shown_route` on 8 keys with rounded inputs).

Checks: validator 0 errors (O2-long-sentence advisories only); voice scan 0 and 0; `check_numbers.py` 941 of 941, exit 0 strict and through the runner; `fresh-check` 0 hits; `same-course-reuse` no error for the exam; `grade-all --code --strict-feedback` 0 failures; playthrough green with and without `--mobile`. Slowest graded case 0.46 s (budget 3 s).

Course twins (fresh data, same skeleton; each still tests rather than recalls, by the 2.7, 2.8 and 1.12 precedent): `e-fold-idf` (review-2 `r2-fold-idf`), `e-dpo-pair` (problems-2 `p-dpo-step` parts 1 and 2), `e-four-judges` (`llm-apps` l11 screens[3], 4 judges with coin ties at $p = 0.8$), `e-new-ids` (`post-train` l2 quiz[1], width 40 with 3 ids), `e-half-life` (review-2 `r2-decay`), `e-clean-share` (review-2 `r2-share` with a 63-day buffer added), `e-bpe-ticket` (`gpt` l2 screens[1], merges on new words) and the exit `e-gpt-exit` (`gpt` l7 screens[4] widened to $n$ blocks, l12 screens[3] and [5] in bits). No backlog bullets.
