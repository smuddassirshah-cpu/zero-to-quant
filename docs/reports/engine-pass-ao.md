# Engine pass AO (items 1401 to 1403)

- 1401: `tools/ast-shape.py` reduces Python solutions to node-type sequences; `scanCodeAst` in `fresh-check.mjs` compares 5-shingle Jaccard (0.6, `--ast-sim`, `--no-ast-sim`, `--python`). Advisory. With no Python it prints one note on stderr and skips. Test pair: method names changed at every call (lexical 0.44, miss; tree 1.0, hit); an unrelated algorithm is clean.
- 1402: `verifyDraws` now errors for any exam that is not a mock with `strand: "ai"` drawing an AI drill or bank item (was stage exams only). `tools/test-exam-ai-draw.mjs` joins CI's static job; `test-strand-ai.mjs` adjusted.
- 1403: Learn (`renderTopics`) and Review (topic exam list) put AI topics under an "AI strand" heading after the others; the strand switch already drops them from `stages()`. Playthrough routes step 7g checks both, on and off.
- Strand exam kind (1305 to 1307): complete (validator, manifest, `mocks()`, Prepare, You, census). No gap; PLAN A9 can drop it. Review has no per-stage grouping, so its heading is single.

Results: validate 0 errors; `test-fresh-check-am`, `-pass8`, `-pkg3`, `test-fresh-check`, `test-strand-ai`, `test-exam-ai-draw`, `ci-coverage` pass; routes playthrough (`--routes-only`, desktop and `--mobile`, local CDN): All passed.

## Part 2 (items 1404 to 1410)

Numbered from the BACKLOG-INBOX bullets of session AO (fluency AI sets, ai-backlog 0.8 and fluency gpt and rl). The inbox mentions no scikit-learn `n_iter_` bullet; none was found. The three `numbers_lib` bullets (ordinals read as values, coincidental coverage, `lv.grab`) are not Fluency or grader items and stay in the inbox.

- 1404 `parseNum` reads `e+N`, `E+N` and `EN` (regex `e[+-]?\d+`). `tools/grade-regression.mjs` before and after: 53,134 authored texts, 0 outcomes changed. Test in `tools/test-answer-forms.mjs`. AUTHORING section 3.
- 1405 `scale` on Fluency numeric widgets: `WIDGET_FIELDS.numeric` and `NUMERIC_KEYS` in `js/engine/gen.js` (the grader already reads `scale`, ENGINE-BACKLOG 907, so `"scale": "{10^ce}"` accepts the full value and routes a full-value slip). The node mirror `numericGrade` in `tools/fluency-rules.mjs` now reads `scale` too, so the validator's key and slip checks agree with the widget. Tests in `tools/test-fluency.mjs` (draw, key, full value, `E` form, slip routing, expression widget refuses it, non-number is a draw error).
- 1406 Thousands comma (same item as 941): `{x:,}`, `{x:+,}`, `{x:,dpN}`, `{x:,sfN}`, `{x:,frac}`. Between dollars it writes `{,}`, outside dollars `,`; `render` gained a mode `'math'` (an expression widget answer and `wrong` `tex`), `'num'` writes plain commas. Refused with `c`, `cfrac`, `()`, `(frac)` and on a text var. Existing hand-grouped templates in content still work (not touched). Tests in `tools/test-fluency.mjs`.
- 1407 `same-course-reuse.mjs --file <fluency set>` draws each family at `--fluency-seeds` (default 8) and scans the distinct prompts as items (about 40 s a file, the corpus load). Checked with a scratch set that copies a lesson sentence: 3 text errors reported at the right lesson screen; the real `backprop` l14 set is clean. `--all` still skips fluency files. `fresh-check.mjs` has no fluency mode (its sources are exams, bank and drills): documented.
- 1408 (`placeholder` on `expression`), 1409 (`fluency_check.py` expression path and `shown_route`), 1410 (`{x:(dp4)}`): numbered, open.

Documentation: AUTHORING section 3 (exponent), section 16 (format table row, comma placement note, `scale`, reuse check).
