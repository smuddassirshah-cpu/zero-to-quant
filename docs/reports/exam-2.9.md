# Topic exam 2.9 (Language models)

`app/content/exams/topic-2.9.json`: 30 items over `gpt` L1 to L5, `post-train` L1 to L4 and `llm-apps` L1 to L3, `minutes` 95 (paces 88.7 min), `pass` 0.7. Ramp 6, 15, 6, 3 (exactly 20%, 50%, 20%, 10%). All 13 skills covered by two items or more.

Stage 2 exit: `e-gpt-exit` (difficulty 5) writes the two-block GPT's forward pass, the held-out loss in bits and the add-one bigram; 2.5121 against 3.5424 bits on the last 25,000 characters. `e-agent-harness` (5) is a harness with error results, three stops and a scorecard. Both carry 13 and 11 mutants; every first-failed test has a `byKey` line.

Scripts: `docs/briefs/exam-2.9-scripts/` (`build.py`, `code_items.py`, `check_numbers.py` on `numbers_lib`, strict; route B through the shipped `gpt_ops`, `post_ops` modules, scikit-learn and Fractions; `shown_route` on 8 keys with rounded inputs).

Checks: validator 0 errors (O2-long-sentence advisories only); voice scan 0 and 0; `check_numbers.py` 941 of 941, exit 0 strict and through the runner; `fresh-check` 0 hits; `same-course-reuse` no error for the exam; `grade-all --code --strict-feedback` 0 failures; playthrough green with and without `--mobile`. Slowest graded case 0.46 s (budget 3 s).

Close twins (fresh data, same skeleton): `e-fold-idf` (review-2 `r2-fold-idf`), `e-dpo-pair` (problems-2 `p-dpo-step`). No backlog bullets.
