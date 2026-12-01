# Engine pass AP: AI capstone record (ENGINE-BACKLOG 1437)

Numbered 1437, not 1414: 1414 to 1436 were already taken by pass AO part 3.

- Rules: `tools/capstone-rules.mjs` gains `ml-research`, `ROLE_PROJECT` (researcher: momentum-rep; ml-research: ai-papers) and `AI_CAPSTONE_ROLES`. `equivalentOf` must name the role's own project; roles without a set project keep the old `momentum-rep` rule and messages.
- `tracks`: `validate.mjs` `roleIds` skips AI roles, so `tracks: ["ml-research"]` still errors.
- Content: one blank `ml-research` record (`external: false`) in `content/capstones.json` and the mini-app fixture. `tools/write-capstones.mjs` accepts the role.
- Engine: `ZQ.content.readiness.aiCapstone()` (`js/content.js`); the You Capstone card lists it after the quant roles as "AI strand, optional", Done or Not done, only while `aiShown()`. `roleState` and `readiness.json` untouched.
- Tests: `tools/test-validate-ml-research.mjs` (new, in CI validate-tests), `tools/test-validate-capstone.mjs` (7 added cases), playthrough capstone route (strand on: six records, AI one last and labelled; strand off: five).
- Results: validator 0 errors; test-validate-ml-research, test-validate-capstone, test-capstone, test-validate-harness pass; `playthrough --routes-only` all passed. The `--all --changed --shard 1/16` smoke exceeded 10 minutes in this sandbox and was not completed.
