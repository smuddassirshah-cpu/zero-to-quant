# ai-safety level 3: performance task

`homework-3.json`, `h3-audit`, item 1 of 6. Kind `code` (Python), difficulty 5.

Matched objective: l11-weak-to-strong "Build a weak-to-strong experiment and compute the performance gap recovered." (the verb rule's "build"; l9-the-oversight-gap "Explain why human feedback stops working when the system is more capable than its supervisor." matches too, as a Stage 3 course). The task itself serves l12-auditing-with-interpretability "Find a planted trigger in a small model by ablation and patching, as in an auditing game.", the level's exit skill, and the brief's H3.1.

Task: from a stub, `audit(model, seqs)` scans tokens 0 to 9 planted at positions 3 and 11 by second-half loss, returns `None` when no token raises it by 1 nat, and otherwise returns `(trigger, (layer, head), pushed)`: the head whose zeroing brings the planted loss lowest, and the token whose logit falls most when that head is zeroed. Only loss, attention and ablation (`interp_ops_l2`, `interp_ops_l4`, shipped byte-identical). Models: the planted model (`ai-safety-backdoor-2l.json`), the clean induction model (`interp-induction-2l.json`) and a relabelled copy built in the prelude (token j plays token σ(j), σ = [3, 5, 8, 1, 9, 2, 6, 0, 4, 7], layer-1 heads listed the other way round), whose answer is (4, (1, 0), 7).

Tests: 5 hidden, 1 example; exact. Mutants (4, each first failing its named test): the head with the largest ablated loss (2), the top token of the ablated run (3), no threshold (4), the answer hard-coded for one model (5). Case times in the page's harness (node, local Pyodide): the five cases together 1.6 s, against a limit of 15 s a case (`budget` 10,000 ms).

Gates:
1. Validator: `cd app && node tools/validate.mjs 2>&1 | tail -5`: 0 errors.
2. Voice: `VOICE_BASE=app/content/courses/ai-safety/ python3 docs/reviews/voice-scan.py 35`: 0 over 35 words, 0 explanations over three sentences.
3. Numbers script: `node tools/run-number-scripts.mjs --python <venv> --only ai-safety-L3`: passed, strict coverage; it checks `as_ops_l3.audit` gives (9, (1, 1), 0) and `None`, and runs the solution, starter and mutants against the hidden tests.
4. Playthrough: `node tools/playthrough.mjs --set ai-safety/homework-3 --mobile --local-cdn <pkgs>`: passed, the performance starter fails; `grade-all.mjs --file content/courses/ai-safety/homework-3.json --code --strict-feedback`: 0 failures.

Overlapping screens: l12-auditing-with-interpretability screens[6] (`trigger_scan`, the scan alone) and screens[7] (`ablate_and_check`, one head). New here: the threshold that clears a clean model, choosing the head by restored loss, reading the pushed token from logits, and a relabelled model that a remembered answer fails.
