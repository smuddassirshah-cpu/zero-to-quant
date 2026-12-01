# AI strand concept audit (session AO, wave 2)

Binding: `docs/briefs/concept-audit.md` (auditor brief, fix pass, fix-pass read, convergence rule), with `docs/briefs/ai-wave-ao.md` for setup, attribution, venv and CDN paths. Log: `docs/reports/ai-audit-log.md` (same columns as `concept-audit-log.md`), written by the main session from hand-backs.

## Auditor (model `fable`, one per course)

- Scope: every level of one AI course (lessons, review, homework, problem sets, performance task). Topic exams and mocks are audited after their courses close.
- Output: `docs/reviews/audit-<course>-1-<n>.md`, ledger `docs/reports/audit-<course>-1-<n>-ledger.md`, and `docs/reports/<course>-concepts.py` for empirical claims (run it with the venv, one BLAS thread; exit 0 means every simulated claim behaves as the content says).
- Blind: do not open `docs/reviews/review-<course>*.md` or the author reports until the ledger and findings are written. Then fill the overlap table.
- Bases for this strand: Goodfellow, Bengio and Courville, *Deep Learning*; Bishop, *Pattern Recognition and Machine Learning* and Bishop and Bishop, *Deep Learning*; Sutton and Barto, *Reinforcement Learning* (2nd ed.); Cover and Thomas, *Elements of Information Theory*; MacKay, *Information Theory, Inference and Learning Algorithms*; Murphy, *Probabilistic Machine Learning*; the papers each course brief cites; a derivation; or a NumPy simulation. The sandbox cannot reach arXiv or transformer-circuits.pub: a claim that rests only on a paper's exact figure is `unverified` with the note "paper not reachable", never a pass, and goes in the report's list for a networked session.
- Code-behaviour claims: run the code (model solutions, mutants, starter) in the venv or with `node tools/grade-all.mjs --file <path> --code --local-cdn <pkgs>`.
- Read only; edit nothing outside your three output files. No commit is needed if you are in the main checkout; in a worktree, commit them with "audit <course> L1 to L<n>".
- Hand back at most six lines, as the auditor brief says.

## Fix pass (Opus, `test-fixer` with model opus, own worktree)

As `concept-audit.md`. Plus the strand gates: number scripts run strict through the runner, `grade-all --code --strict-feedback` for every changed file with code, same-course reuse clean, playthrough of changed files with and without `--mobile`.

## Order

Courses untouched by wave 1 first (ai-papers, ai-safety, interp, llm-apps, ml-int, nn-train, post-train, representations); then the backlog courses (ai-basics, ai-use, info, backprop, makemore, cnn, gpt, rl, sequence) once their wave 1 branch has merged, so the audit reads the merged text.
