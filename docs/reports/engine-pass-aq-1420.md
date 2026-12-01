# Engine pass AQ, item 1420: fluency sets in `same-course-reuse.mjs --all`

Summary: `--all` now reads the 107 generated `fluency-*` sets after the 230 problem sets, each family drawn at 8 seeds (the `--file` default; `--no-fluency` opts out). The 21 quant sets that already reported errors (78 entries) are in `app/tools/same-course-reuse-fluency-baseline.json`, written by `--all --write-baseline`.

- Key: set file, family id, kind, source (lesson file and path). Not the drawn text, so it is stable across seeds. The file holds no prompt text.
- Behaviour in `--all`: a baselined error is a warning `[fluency-baseline]`; any other error in a fluency set fails (exit 1). A listed entry that no longer occurs prints `[stale-baseline]` and counts in the summary line. I chose a warning, not an error, so a content fix elsewhere cannot turn CI red; the audit session reruns `--write-baseline` to shrink the file. `--file` always shows raw findings.
- Runtime of `--all` (from `app/`, this sandbox): about 61 s before, about 72 to 76 s after (corpus load dominates, about 30 s).
- Result: `--all` exits 0 with 0 errors, 232 warnings (127 of them `[fluency-baseline]`), 0 stale.
- Test: `app/tools/test-same-course-fluency.mjs` on a copy of the mini-app fixture (baselined warns, new errors, stale reported, `--file` raw, no drawn text in the file), 7 checks pass in about 4 s; added to the CI `static` job in `.github/workflows/acceptance.yml`.
- Docs: AUTHORING section 16, LEVEL-BRIEF (fluency gate line), CI.md, ENGINE-BACKLOG "Status (engine pass AQ, 1420)" after the AO part 3 block (the session AP block sits further down, so this block is placed before the AP heading to stay clear of item 1438's new heading).
