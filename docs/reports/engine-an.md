# Engine pass AN: strand on exams

Items 1305 to 1307 (numbered after the highest seen, 1304; pass AM may have numbered the same range, so the merge renumbers).

- 1305: optional `strand` on an exam file. `validate.mjs` accepts only `ai` (`EXAM_STRANDS`), only on a mock, and writes `manifest.examStrand`. A mock with a `strand` may omit `style` and `models`; `style: "ai"` reads "AI strand" (track `ml`). Without a `strand`, `style` is still required, so defaults are unchanged. `models` is optional for every mock (it was required); the start card and Review already print the line only when present.
- 1306: `C.mocks()` drops an AI mock while `aiShown()` is false (AI switch off or "Quant path only"); new `C.examStrand(id)` and `C.examHidden(id)`. Review reads `mocks()`. You exam history filters hidden AI attempts; Prepare skips a hidden mock row and the "Mocks for this path" block when all are hidden (it would otherwise read "Not yet written"). Direct `#exam/<id>` links still open.
- 1307: `census.mjs` leaves a strand exam out of "Exams (non-sample)" and names it on the AI line.

Tests: `tools/test-exam-strand.mjs` (19 checks, wired into the CI static "Tests that need no browser" job). Also green: `test-strand-ai`, `test-exam-minutes`, `test-validate-harness`, `test-validate-versions`, `test-validate-session-v-b`. Validator: 0 errors; `manifest.json` unchanged (no content carries a strand yet).

Content edits for the main session (AUTHORING section 5 has them):
- `mock-ai-final.json`: add `"strand": "ai"`, set `"style": "ai"`, delete `models`.
- `mock-ml-research.json`, `mock-ml-research-2.json`: add `"strand": "ai"`; keep style and models.
