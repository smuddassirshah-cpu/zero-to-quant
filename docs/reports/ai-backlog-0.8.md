# Warn-only backlog, group 0.8 (ai-basics L1 to L4, ai-use L1 to L3)

Session AO backlog agent, worktree branch `ao-backlog-08`, method from `docs/briefs/ai-wave-ao.md` ("Warn-only backlogs on merged AI levels"). Every level is done in both stages, each committed on its own.

## Summary

| Level | Uncovered before | Literals | Findings | Feedback warnings before | Lines added / reworded / removed | Mutants added |
|---|---|---|---|---|---|---|
| ai-basics L1 | 33 | 12 | 0 | 7 | 6 / 1 / 2 | 2 |
| ai-basics L2 | 118 | 4 | 0 | 11 | 8 / 4 / 1 | 3 |
| ai-basics L3 | 16 | 2 | 0 | 7 | 5 / 1 / 1 | 1 |
| ai-basics L4 | 54 | 0 | 0 | 7 | 3 / 3 / 2 | 3 |
| ai-use L1 | 17 | 6 | 0 | 0 | none | 0 |
| ai-use L2 | 108 | 14 | 0 | 2 | 2 / 0 / 0 | 0 |
| ai-use L3 | 43 | 18 | 0 | 0 | none | 0 |
| Total | 389 | 56 | 0 | 34 | 24 / 9 / 6 | 9 |

All seven scripts now create `Level(..., coverage="strict")`, so CI enforces coverage. No on-screen number turned out wrong: every new check passed against the content as it stood, so there are no content findings. Hidden tests are unchanged in every file; no test was added.

## Method

- Stage A prefers real checks. Most uncovered numbers were working figures that an existing claim already computed without `covers=`: those claims now cover their computed values (not typed constants). Scenario inputs (principal, rate, years, "k of n", cut-offs, prose chances) are read from the screen's own text with a small `grab(ref, path, regex)` helper in each script, and the key or working is recomputed from them, so a typo on screen fails the run. Typed-operand claims were replaced where touched (the l14 share totals now read the canvas table).
- `literal(...)` is used only for figures no computation states: scenario sizes and invented amounts, clock times, page numbers, length guides, data ages, illustrative quoted prices, and ordinals or scenario multiples the coverage reader takes for values ("a fifth point", "A third neuron", "ten times as much text"). Each carries its reason in the script.
- Stage B: for each code widget, `grade-all --code --strict-feedback` warnings were cleared by adding a `byKey` line naming the mistake of each mutant that first fails a test, rewording a line that named a different mistake from the mutant that reaches it, adding a mutant for a line's own mistake where a plausible wrong program exists, or removing a line whose mistake cannot reach that test first. Mutants were first checked with a CPython harness, then with `grade-all`.

## Per level

## ai-basics L1
A: uncovered before 33; checks added 11 (share keys x4 from screen figures, q-why-choose midpoint, desk cut-offs, keep-back split sum, km-miles 1/1.609344, h-accuracy test-4 line from the test lists, league 20x19=380=300+80, problems-1 day labels from the table); literals 12 (100 percentage/pence base; 5,000 and 1,005 weather scenario; 4.30 clock time; 500 training rows; 84,000 and 12,000 trader P&L; 1,000 stored emails; 2.40 car park tariff; 50 small test set; 20-day window; 300 days). Findings 0.
B: warnings before 7 (homework-1 items 0 to 2, l3 Count in code). Lines added 6: homework-1 h-accuracy test-1 (returns the count) and test-2 (counts disagreements); h-split test-2 (leaks the last training row); h-fit-score test-6 (range(10)), test-1 reworded to name choosing on test data as well as the tie; l3 count_correct test-1 (">" for ">="). Lines removed 2: h-accuracy test-4 and l3 test-4 (named the count and ">" mistakes, which fail tests 1 first and cannot reach test 4). Mutants added 2: h-split rows[:-n_test] (fails test 3, the line's own mistake); h-fit-score dict(zip(xs, ys)) one label per x (fails test 3, the line's own case). Script: test-4 grab replaced by the new test-1 lines' figures.
## ai-basics L2
A: uncovered before 118; checks added: covers on 11 existing computing claims (first round, around the best, step 0.01 stop and its neighbours now computed from the run's own stop point, root 3.8, rounds 12 to 15, fresh table, h-round-fresh trials, shop round, stuck trials, script trials, r-cancel errors read from the prose); line_parts on 9 lines (every prediction, error and square a worked hint quotes); nudge rule applied to the screen's own trial errors on 4 items; r-count-rounds; l8 test-1 line rounds; price hint; h-fit-fresh test-5 line and h-pairs test-1/test-2 lines recomputed from exact runs. Literals 4 (0.05 chosen cut-off step; 0.31 scenario MSE; 0.001 proposed step; "a fifth" ordinal, not 1/5). Findings 0.
B: warnings before 11 (l6 predict, l7 nudge_once, l8 fit_by_nudging and the script, homework-2 h-fit-fresh and h-pairs). Lines added 8: l6 test-1 (no bias / swapped w and b); l7 test-7 (tie), test-8 (b judged at old w); l8 fit test-6 (tie), test-7 (stops when w settles); l8 script test-1 (step 1 / swapped print); h-fit-fresh test-7 (stops when w settles), test-8 (tie never settles). Lines reworded 4: l7 test-3, h-fit-fresh test-5 (now names judging b at the new w, the mutant that reaches it), h-pairs test-1 (names both mutants). Line removed 1: h-pairs test-2 (no plausible wrong program fails test 2 first; tried pair-first, tie order, pair-tie, stale best, both pairs; pair-first passes every test). Mutants added 3: l7 always-move (fails test 2), l7 b only when w moved (fails test 3), l8 perfect start returns 0 rounds (fails test 4).
## ai-basics L3
A: uncovered before 16; checks added 7 (l9 credit score from the prose's own rule and its feedback line; l10 bias -0.4 hints; l10 test-5 line from the hidden test; one-neuron output; fund hint products from the prose; l12 one-short 21 not 20). Literals 2 ("A third neuron" ordinal; weights of 100 illustrative). Findings 0.
B: warnings before 7 (l10 weighted_sum and fires, l11 truth_table, l12 xor_net, homework-3 exactly_two). Lines added 5: l10 sum test-1 (no bias / adds instead of multiplies); l10 fires test-2 (ignores the bias); l11 test-5 (inputs in the wrong order); l12 test-2 (AND for NAND); homework-3 test-4 (output bias too low). Line reworded 1: l12 test-4 (now names returning the OR neuron, the mutant that reaches it). Line removed 1: l10 fires test-4 (named ">=", which fails test 3 first). Mutant added 1: l10 weighted_sum returns 0 when no input is on (fails test 5, the line's own case).
## ai-basics L4
A: uncovered before 54; checks added: covers on 14 existing computing claims (running totals of the row for the, roots and their total now computed from the row, share totals now read from the canvas table instead of typed operands, contract squares, quarter squares, r-temp-half squares, names counts, h-temp-row squares, fresh-text power 2, p-dip "twice", p-days "twice", p-boe ratio "six times", BoE squares); new checks 10 (u 0.62 read from the question; cat's running totals; FTSE, r-pick-down, r-temp-two and BoE prose chances read from the screen and compared with the script rows; r-down-down sequence; BoE roots, rounded row and running totals including 0.99; l14 chances-from-a-row hint; 600 picks; pick test-8 line from the hidden test). Literals 0. Findings 0.
B: warnings before 7 (homework-4 row_chances and bigram_writer, l13 count_pairs, l14 chances, l15 generate, l16 with_temperature). Lines added 3: bigram_writer test-3 (boundary "<="), test-4 (wrong rescale total); with_temperature test-2 reworded to name the c ** 1 / 2 slip its new mutant makes. Lines reworded 3: l13 test-1 and l16 test-1 (name all three mutants that reach test 1); l15 test-3. Lines removed 2: l13 test-5 (named the non-overlapping slip, which fails test 1 first) and l14 test-3 (no plausible wrong program fails test 3 first). Mutants added 3: row_chances rows[word] KeyError (fails test 5), generate first pick before the loop (fails test 3), with_temperature c ** 1 / 2 (fails test 2).
## ai-use L1
A: uncovered before 17; checks added 4 (row for "the" total 6, 1/2, 1/6 and the 20-word count; l1 option figures read from the big-model frame; review-1 r8 and homework-1 h4 working factors from the text). Literals 6 ("A third" ordinal; "ten times" scenario multiple; £200 scenario amount; 500 chats; 150 and 250 length guide). Findings 0.
B: no code widgets with mutants in L1; grade-all --strict-feedback 0 failures, no edits.
## ai-use L2
A: uncovered before 108; checks added 26: five compound items (l6 hook, review-2 r6, homework-2 h1, problems-2 p1, and the l6 question restating the hook) recompute the key from the principal, rate and years read off the screen, covering the "five times"/"four times" hints; seven percentage-of items (17% of £4,850 with its hint parts and tenth slip, 15% of £2,400, 4% of £6,200 with the rounded estimates and "ten times", 6% of £3,500, 12% of £2,350, 15% of £3,000, 13% of £6,400 with its 3 x £64 line) read p and A from the screen; four percentage changes read from the screen; the cost table, claimed total and estimate gap; the l6 estimate band; the car depreciation; the l8 coat, monthly rates and round trip; the r9 salary steps; the double-start option. Literals 14 (length guides 20 and 120; bond example £100 and £3; page numbers 14 and 211; example report figures £3.1m, £12m, £410m; four illustrative quoted share prices; 500 invoices). Findings 0.
B: warnings before 2 (l6 compound). Lines added 2: test-1 (never rounds / simple interest), test-4 (always compounds a year). Mutants added 0.
## ai-use L3
A: uncovered before 43; checks added 14 (every "k of n" pair on the l10 lender hint and quiz, review-3 r5, homework-3 h6 and problems-3 screens read from the text and compared with the computed rates; explore-frame rates; l12 good-day count from the canvas; problems-3 of-all, counts and gap lines). Literals 18 (scenario sizes and invented amounts: 200 clients, £49.99, £300, £250,000, £40,000; data ages 62, 31, 45, 28, 101, 34; scenario multiples "ten times", "five times", "twice", "double"; "a fifth" as a wrong guess; length guide 150 and 250). Findings 0.
B: no code widgets with mutants in L3; grade-all --strict-feedback 0 failures, no edits.

## Checks (final HEAD of the branch)

- `node tools/validate.mjs`: 0 errors (6441 warnings, the same count as at the base commit).
- `docs/reviews/voice-scan.py 35` with `VOICE_BASE` each course folder: 0 lesson ids in code spans, 0 doubled words, 0 explanations over three sentences, 0 sentences over 35 words.
- Number scripts through `node tools/run-number-scripts.mjs --python <venv> --only ai-basics-L` and `--only ai-use-L`, with `ZQ_NUMBERS_STRICT=1`: 7 of 7 passed, exit 0.
- `node tools/grade-all.mjs --code --strict-feedback --local-cdn <pkgs>` over every ai-basics and ai-use file: 494 widgets, 26 Python code widgets, 0 failures, 0 feedback warnings, exit 0.
- `node tools/same-course-reuse.mjs --all`: no errors for either course.
- Playthrough, with and without `--mobile`, of every file edited: ai-basics l3, homework-1, l6, l7, l8, homework-2, l10, l11, l12, homework-3, l13, l14, l15, l16, homework-4; ai-use l6. All passed.

## Left

Nothing in group 0.8. Removed lines (h-pairs test-2, l14 chances test-3, l13 count_pairs test-5, l3 count_correct test-4, h-accuracy test-4, l10 fires test-4) are listed above with the reason; a second reader may prefer a new hidden test for h-pairs, where a pair-first rule passes every test.
