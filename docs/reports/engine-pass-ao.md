# Engine pass AO (items 1315 to 1317)

- 1315: `tools/ast-shape.py` reduces Python solutions to node-type sequences; `scanCodeAst` in `fresh-check.mjs` compares 5-shingle Jaccard (0.6, `--ast-sim`, `--no-ast-sim`, `--python`). Advisory. With no Python it prints one note on stderr and skips. Test pair: method names changed at every call (lexical 0.44, miss; tree 1.0, hit); an unrelated algorithm is clean.
- 1316: `verifyDraws` now errors for any exam that is not a mock with `strand: "ai"` drawing an AI drill or bank item (was stage exams only). `tools/test-exam-ai-draw.mjs` joins CI's static job; `test-strand-ai.mjs` adjusted.
- 1317: Learn (`renderTopics`) and Review (topic exam list) put AI topics under an "AI strand" heading after the others; the strand switch already drops them from `stages()`. Playthrough routes step 7g checks both, on and off.
- Strand exam kind (1305 to 1307): complete (validator, manifest, `mocks()`, Prepare, You, census). No gap; PLAN A9 can drop it. Review has no per-stage grouping, so its heading is single.

Results: validate 0 errors; `test-fresh-check-am`, `-pass8`, `-pkg3`, `test-fresh-check`, `test-strand-ai`, `test-exam-ai-draw`, `ci-coverage` pass; routes playthrough (`--routes-only`, desktop and `--mobile`, local CDN): All passed.
