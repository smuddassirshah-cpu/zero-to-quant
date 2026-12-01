# Claim ledger: validation L1 to L3, audit round 2 (blind)

Blind commit 9e29f82. Basis names a source, a derivation or a check id in `docs/reports/validation-L1-3-concepts-r2.py` (ids in brackets). Every row was read in the content file; graded numbers and slips were recomputed from the mistake their line names.

Rows: 3853. Verdicts: correct 3843, imprecise 6, misleading 2, unverified 1, wrong 1.

| file | JSON path | claim | verdict | basis |
|---|---|---|---|---|
| homework-1 | items[0].prose | The complete honest procedure on a book of loans. Split off 25% as a locked test set with `train_test_split... | correct | graded; 0.0088 gap under one sd of a 100-loan test MSE |
| homework-1 | items[0].question | Complete `honest_procedure(X, y, alphas, seed)`, returning `(alpha, test_mse, nested_mse)` with both MSEs r... | correct | graded; 0.0088 gap under one sd of a 100-loan test MSE |
| homework-1 | items[0].widget.starter | code starter (14 lines) | correct | starter fails (grade-all --code); graded; 0.0088 gap under one sd of a 100-loan test MSE |
| homework-1 | items[0].widget.solution | code solution (19 lines) | correct | model solution passes every test; graded; 0.0088 gap under one sd of a 100-loan test MSE |
| homework-1 | items[0].widget.tests | 4 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; graded; 0.0088 gap under one sd of a 100-loan test MSE |
| homework-1 | items[0].widget.mutants | test 1: search never fitted: predict raises; test 1: search fitted on all rows | correct | mutants first fail at the stated test (grade-all --code); graded; 0.0088 gap under one sd of a 100-loan test MSE |
| homework-1 | items[0].widget.how | Check runs 4 hidden tests on loans from `make_loans` and `make_noise`. Each compares all three values with ... | correct | key; graded; 0.0088 gap under one sd of a 100-loan test MSE |
| homework-1 | items[0].feedback.correct | All three numbers match: tuned on train, tested once, nested on train. | correct | feedback; graded; 0.0088 gap under one sd of a 100-loan test MSE |
| homework-1 | items[0].feedback.generic | Some tests failed. For `make_loans(400, 12, 81)`, alphas 0.1 to 1000 and seed 0 the answer is (1, 0.2253, 0... | correct | feedback; graded; 0.0088 gap under one sd of a 100-loan test MSE |
| homework-1 | items[0].feedback.byKey.error | Your code did not load, so no test ran. Look for a syntax slip, such as a missing bracket, colon or indent,... | correct | feedback line read against its key; graded; 0.0088 gap under one sd of a 100-loan test MSE |
| homework-1 | items[0].feedback.byKey.test-1 | If test 1 stopped with an error, fit the search on `X_tr, y_tr` before predicting. If its numbers are off, ... | correct | feedback line read against its key; graded; 0.0088 gap under one sd of a 100-loan test MSE |
| homework-1 | items[0].explain.text | The search sees only the training rows, and the test rows give one score. Nested CV on the training rows ch... | correct | explain; graded; 0.0088 gap under one sd of a 100-loan test MSE |
| homework-1 | items[1].prose | Compare two penalties fairly: on the same folds, fold by fold. For each fold of `KFold(n_splits=k, shuffle=... | correct | graded; paired sd 0.002 and raw 0.029 reproduced (h1.h2.explain) |
| homework-1 | items[1].question | Complete `paired_fold_diff(X, y, alpha_a, alpha_b, k, seed)`. | correct | graded; paired sd 0.002 and raw 0.029 reproduced (h1.h2.explain) |
| homework-1 | items[1].widget.starter | code starter (9 lines) | correct | starter fails (grade-all --code); graded; paired sd 0.002 and raw 0.029 reproduced (h1.h2.explain) |
| homework-1 | items[1].widget.solution | code solution (13 lines) | correct | model solution passes every test; graded; paired sd 0.002 and raw 0.029 reproduced (h1.h2.explain) |
| homework-1 | items[1].widget.tests | 4 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; graded; paired sd 0.002 and raw 0.029 reproduced (h1.h2.explain) |
| homework-1 | items[1].widget.how | Check runs 4 hidden tests on loans from `make_loans`, including a model compared with itself, compared with... | correct | key; graded; paired sd 0.002 and raw 0.029 reproduced (h1.h2.explain) |
| homework-1 | items[1].feedback.correct | Your paired differences match. | correct | feedback; graded; paired sd 0.002 and raw 0.029 reproduced (h1.h2.explain) |
| homework-1 | items[1].feedback.generic | Some tests failed. For `make_loans(200, 15, 52)`, $\alpha$ 1 against 30, 5 folds, seed 0, the answer is (−0... | correct | feedback; graded; paired sd 0.002 and raw 0.029 reproduced (h1.h2.explain) |
| homework-1 | items[1].explain.text | Pairing on identical folds cancels only the fold-to-fold noise the two models share. For close settings tha... | correct | explain; graded; paired sd 0.002 and raw 0.029 reproduced (h1.h2.explain) |
| homework-1 | items[2].prose | Put the steps of nested cross-validation in order, ending with the model you deploy. | correct | nested CV steps |
| homework-1 | items[2].question | Order the steps. | correct | nested CV steps |
| homework-1 | items[2].widget.lines[0] | Cut all rows into $K$ shuffled outer folds | correct | key; nested CV steps |
| homework-1 | items[2].widget.lines[1] | Set outer fold $j$ aside | correct | key; nested CV steps |
| homework-1 | items[2].widget.lines[2] | Run a grid search with inner folds on the other outer folds | correct | key; nested CV steps |
| homework-1 | items[2].widget.lines[3] | Refit the winning setting on all of those outer training rows | correct | key; nested CV steps |
| homework-1 | items[2].widget.lines[4] | Score that refit once on outer fold $j$; repeat for every $j$ | correct | key; nested CV steps |
| homework-1 | items[2].widget.lines[5] | Report the mean of the $K$ outer scores | correct | key; nested CV steps |
| homework-1 | items[2].widget.lines[6] | Run the same grid search on all rows to get the model to deploy | correct | key; nested CV steps |
| homework-1 | items[2].widget.answer | ["n1", "n2", "n3", "n4", "n5", "n6", "n7"] | correct | key; nested CV steps |
| homework-1 | items[2].feedback.correct | Choose inside, measure outside, then refit on everything. | correct | feedback; nested CV steps |
| homework-1 | items[2].feedback.generic | Not quite right. The inner search must run before its outer fold is scored, and the final fit comes last. | correct | feedback; nested CV steps |
| homework-1 | items[2].explain.text | Each outer fold sees the whole recipe: search, refit, one score. The mean of those scores belongs to the re... | correct | explain; nested CV steps |
| homework-1 | items[3].prompt | A colleague sends this note about a loan-spread model built on 350 loans: “Tried 40 settings (8 values of α... | correct | model answer: 5 x (5 x 40 + 1) = 1005; Cawley and Talbot (2010), selection bias; Varma and Simon (2006) |
| homework-1 | items[3].model | **What is wrong.** The 0.18 is the lowest of 40 cross-validated scores. Each score is noisy, and the minimu... | correct | model answer: 5 x (5 x 40 + 1) = 1005; Cawley and Talbot (2010), selection bias; Varma and Simon (2006) |
| homework-1 | items[3].rubric[0] | Says 0.18 is the best of 40 noisy scores, so it is biased low (selection bias) | correct | model answer: 5 x (5 x 40 + 1) = 1005; Cawley and Talbot (2010), selection bias; Varma and Simon (2006) |
| homework-1 | items[3].rubric[1] | Says the CV rows chose the setting, so no untouched data remains to report on | correct | model answer: 5 x (5 x 40 + 1) = 1005; Cawley and Talbot (2010), selection bias; Varma and Simon (2006) |
| homework-1 | items[3].rubric[2] | Says the real error is likely higher than 0.18. Gives a sensible reason the gap may be sizeable (40 setting... | correct | model answer: 5 x (5 x 40 + 1) = 1005; Cawley and Talbot (2010), selection bias; Varma and Simon (2006) |
| homework-1 | items[3].rubric[3] | Proposes nested CV (tuning inside each outer fold), ideally with the one-line `cross_val_score(GridSearchCV... | correct | model answer: 5 x (5 x 40 + 1) = 1005; Cawley and Talbot (2010), selection bias; Varma and Simon (2006) |
| homework-1 | items[3].rubric[4] | Mentions a Pipeline or fitting preprocessing inside the folds, and shuffled or time-aware folds | correct | model answer: 5 x (5 x 40 + 1) = 1005; Cawley and Talbot (2010), selection bias; Varma and Simon (2006) |
| homework-1 | items[3].rubric[5] | Proposes a locked test set for new data, or explains when one could replace nested CV | correct | model answer: 5 x (5 x 40 + 1) = 1005; Cawley and Talbot (2010), selection bias; Varma and Simon (2006) |
| homework-1 | items[3].rubric[6] | Says what to deploy (the search refitted on all rows) and what to report (nested score, grid searched) | correct | model answer: 5 x (5 x 40 + 1) = 1005; Cawley and Talbot (2010), selection bias; Varma and Simon (2006) |
| homework-1 | items[4].prose | A model’s errors are roughly normal with $\sigma = 0.5$, so $\sigma^2 = 0.25$. The test MSE has sd about $\... | correct | 0.25 x 0.1 |
| homework-1 | items[4].question | What sd does a 200-loan test set give? | correct | 0.25 x 0.1 |
| homework-1 | items[4].widget.answer | 0.025 | correct | key; 0.25 x 0.1 |
| homework-1 | items[4].widget.wrong[0] | sigma: 0.05 | correct | slip value recomputed from its named mistake; 0.25 x 0.1 |
| homework-1 | items[4].feedback.correct | $0.25 \times \sqrt{2/200} = 0.025$. | correct | feedback; 0.25 x 0.1 |
| homework-1 | items[4].feedback.generic | Not quite right. $\sqrt{2/200} = 0.1$. | correct | feedback; 0.25 x 0.1 |
| homework-1 | items[4].feedback.byKey.sigma | You used $\sigma = 0.5$ in place of $\sigma^2 = 0.25$. | correct | feedback line read against its key; 0.25 x 0.1 |
| homework-1 | items[4].explain.text | The sd is a tenth of $\sigma^2$ here: 0.025, against a test MSE near 0.25. Doubling the precision would tak... | correct | explain; 0.25 x 0.1 |
| homework-1 | items[5].prose | A default model uses 500 loans with 25 defaults, in 5 plain shuffled folds of 100. | correct | C(400,25)/C(500,25) = 0.00323 |
| homework-1 | items[5].question | What is the chance that one given fold has no defaults at all? Give a decimal to 4 places. | correct | C(400,25)/C(500,25) = 0.00323 |
| homework-1 | items[5].widget.answer | 0.0032 | correct | key; C(400,25)/C(500,25) = 0.00323 |
| homework-1 | items[5].widget.accept | 0.0032 ± 0.0002, that is $\binom{400}{25}/\binom{500}{25}$ | correct | key; C(400,25)/C(500,25) = 0.00323 |
| homework-1 | items[5].widget.wrong[0] | indep: 0.0038 | correct | slip value recomputed from its named mistake; C(400,25)/C(500,25) = 0.00323 |
| homework-1 | items[5].feedback.correct | About 0.0032. | correct | feedback; C(400,25)/C(500,25) = 0.00323 |
| homework-1 | items[5].feedback.generic | Not quite right. All 25 defaults must land in the other 400 rows. | correct | feedback; C(400,25)/C(500,25) = 0.00323 |
| homework-1 | items[5].feedback.byKey.indep | You used $0.8^{25}$, treating each default as an independent draw. Drawing without replacement makes it a l... | correct | feedback line read against its key; C(400,25)/C(500,25) = 0.00323 |
| homework-1 | items[5].explain.text | The 25 defaults must all fall among the 400 rows outside the fold: $\binom{400}{25}/\binom{500}{25} = 0.003... | correct | explain; C(400,25)/C(500,25) = 0.00323 |
| homework-1 | items[6].prose | On 200 loans, ridge with $\alpha = 1$ and $\alpha = 30$ score 0.2021 and 0.2125 by 5-fold CV. On the same f... | correct | paired difference within its spread |
| homework-1 | items[6].question | What should you conclude? | correct | paired difference within its spread |
| homework-1 | items[6].widget.options[0].text | KEY: The difference is small next to its fold-to-fold spread, so the data cannot separate them; prefer the ... | correct | key; paired difference within its spread |
| homework-1 | items[6].widget.options[1].text | $\alpha = 1$ is clearly better: it wins by 0.0104 | correct | key; paired difference within its spread |
| homework-1 | items[6].widget.options[1].why | The win is about a third of the sd of the differences. On another set of folds it could vanish. | correct | wrong option; paired difference within its spread |
| homework-1 | items[6].widget.options[2].text | The comparison is invalid, since the scores differ | correct | key; paired difference within its spread |
| homework-1 | items[6].widget.options[2].why | Paired differences on identical folds are the fair way to compare. The question is how big the mean is next... | correct | wrong option; paired difference within its spread |
| homework-1 | items[6].feedback.correct | Within the noise: take the simpler model. | correct | feedback; paired difference within its spread |
| homework-1 | items[6].feedback.generic | Not quite right. Compare the mean difference with its sd. | correct | feedback; paired difference within its spread |
| homework-1 | items[6].explain.text | A mean of −0.0104 with an sd of 0.027 across five folds is weak evidence. When the data cannot separate two... | correct | explain; paired difference within its spread |
| homework-1 | items[7].prose | Edge case: two outer folds of a nested run pick $\alpha = 3$, two pick $\alpha = 10$ and one picks $\alpha ... | correct | nested CV scores the recipe |
| homework-1 | items[7].question | What does 0.200 describe? | correct | nested CV scores the recipe |
| homework-1 | items[7].widget.options[0].text | KEY: The error of the recipe “tune α by inner CV, then refit”, whichever α it picks | correct | key; nested CV scores the recipe |
| homework-1 | items[7].widget.options[1].text | The error of $\alpha = 3$, the most common pick | correct | key; nested CV scores the recipe |
| homework-1 | items[7].widget.options[1].why | No single $\alpha$ was scored in every outer fold. The score belongs to the tuning procedure. | correct | wrong option; nested CV scores the recipe |
| homework-1 | items[7].widget.options[2].text | The error of a model using the average pick, $\alpha = 5.4$ | correct | key; nested CV scores the recipe |
| homework-1 | items[7].widget.options[2].why | Nobody fitted that model. The outer folds scored whatever the recipe chose there. | correct | wrong option; nested CV scores the recipe |
| homework-1 | items[7].feedback.correct | Nested CV scores the procedure. | correct | feedback; nested CV scores the recipe |
| homework-1 | items[7].feedback.generic | Not quite right. Ask what was held fixed across the outer folds. | correct | feedback; nested CV scores the recipe |
| homework-1 | items[7].explain.text | What stays the same across outer folds is the recipe, not the setting. Run the recipe on all rows to choose... | correct | explain; nested CV scores the recipe |
| homework-1 | items[8].prose | A colleague proposes nested CV with 5 outer folds, 3 inner folds and a grid of 8 settings. There is one ref... | correct | 5 x (3 x 8 + 1) |
| homework-1 | items[8].question | How many fits will it make? | correct | 5 x (3 x 8 + 1) |
| homework-1 | items[8].widget.answer | 125 | correct | key; 5 x (3 x 8 + 1) |
| homework-1 | items[8].widget.wrong[0] | norefit: 120 | correct | slip value recomputed from its named mistake; 5 x (3 x 8 + 1) |
| homework-1 | items[8].feedback.correct | $5 \times (3 \times 8 + 1) = 125$. | correct | feedback; 5 x (3 x 8 + 1) |
| homework-1 | items[8].feedback.generic | Not quite right. Use $K(K_{\text{in}}G + 1)$. | correct | feedback; 5 x (3 x 8 + 1) |
| homework-1 | items[8].feedback.byKey.norefit | You left out the 5 refits. | correct | feedback line read against its key; 5 x (3 x 8 + 1) |
| homework-1 | items[8].explain.text | $5 \times 3 \times 8 = 120$ inner fits, plus 5 refits: 125. | correct | explain; 5 x (3 x 8 + 1) |
| homework-2 | items[0].prose | Two features for a next-day volatility model. (a) The 20-day average volatility up to today. (b) A fresh ra... | correct | neighbour leak needs features that locate neighbours |
| homework-2 | items[0].question | With which feature does shuffling inflate the score more? | correct | neighbour leak needs features that locate neighbours |
| homework-2 | items[0].widget.options[0].text | KEY: (a): neighbouring days have almost the same 20-day average, so the model finds them and copies their t... | correct | key; neighbour leak needs features that locate neighbours |
| homework-2 | items[0].widget.options[1].text | (b): random features always leak | correct | key; neighbour leak needs features that locate neighbours |
| homework-2 | items[0].widget.options[1].why | A random feature gives the model no way to find a test day's neighbours. | correct | wrong option; neighbour leak needs features that locate neighbours |
| homework-2 | items[0].widget.options[2].text | Equally: the target is what matters | correct | key; neighbour leak needs features that locate neighbours |
| homework-2 | items[0].widget.options[2].why | The target's stickiness is needed, but the model also has to find the neighbours through the features. | correct | wrong option; neighbour leak needs features that locate neighbours |
| homework-2 | items[0].feedback.correct | Leak needs both a sticky target and features that locate the neighbours. | correct | feedback; neighbour leak needs features that locate neighbours |
| homework-2 | items[0].feedback.generic | Not quite right. Ask which feature lets the model find yesterday and tomorrow. | correct | feedback; neighbour leak needs features that locate neighbours |
| homework-2 | items[0].explain.text | With (a) a test day's nearest rows in feature space are its neighbours in time. Their targets nearly equal ... | correct | explain; neighbour leak needs features that locate neighbours |
| homework-2 | items[1].prose | `TimeSeriesSplit(n_splits=4, test_size=50, gap=4)` on 400 rows numbered from 0. | correct | TimeSeriesSplit(4, test_size=50, gap=4) reproduced |
| homework-2 | items[1].question | Fill in each fold's last training row and first test row. | correct | TimeSeriesSplit(4, test_size=50, gap=4) reproduced |
| homework-2 | items[1].widget.columns | ["Fold", "Train last row", "Test first row"] | correct | key; TimeSeriesSplit(4, test_size=50, gap=4) reproduced |
| homework-2 | items[1].widget.rows[0] | ["1", {"edit": true, "answer": 195, "tol": {"abs": 0}}, {"edit": true, "answer": 200, "tol": {"abs": 0}}] | correct | key; TimeSeriesSplit(4, test_size=50, gap=4) reproduced |
| homework-2 | items[1].widget.rows[1] | ["2", {"edit": true, "answer": 245, "tol": {"abs": 0}}, {"edit": true, "answer": 250, "tol": {"abs": 0}}] | correct | key; TimeSeriesSplit(4, test_size=50, gap=4) reproduced |
| homework-2 | items[1].widget.rows[2] | ["3", {"edit": true, "answer": 295, "tol": {"abs": 0}}, {"edit": true, "answer": 300, "tol": {"abs": 0}}] | correct | key; TimeSeriesSplit(4, test_size=50, gap=4) reproduced |
| homework-2 | items[1].widget.rows[3] | ["4", {"edit": true, "answer": 345, "tol": {"abs": 0}}, {"edit": true, "answer": 350, "tol": {"abs": 0}}] | correct | key; TimeSeriesSplit(4, test_size=50, gap=4) reproduced |
| homework-2 | items[1].feedback.correct | Tests start at 200, 250, 300 and 350; training stops 5 rows earlier. | correct | feedback; TimeSeriesSplit(4, test_size=50, gap=4) reproduced |
| homework-2 | items[1].feedback.generic | Not quite right. The first test starts at $400 - 4 \times 50$; training ends `gap + 1` rows before each tes... | correct | feedback; TimeSeriesSplit(4, test_size=50, gap=4) reproduced |
| homework-2 | items[1].explain.text | The first test block starts at $400 - 4 \times 50 = 200$. With `gap=4`, rows 196 to 199 are dropped, so tra... | correct | explain; TimeSeriesSplit(4, test_size=50, gap=4) reproduced |
| homework-2 | items[2].prose | Blocked 10-fold CV on 1,000 rows with a 20-day forward label and an embargo of 10. Take a block in the middle. | correct | 1000 - 100 - 19 - 19 - 10 |
| homework-2 | items[2].question | How many rows train the model for that block? | correct | 1000 - 100 - 19 - 19 - 10 |
| homework-2 | items[2].widget.answer | 852 | correct | key; 1000 - 100 - 19 - 19 - 10 |
| homework-2 | items[2].widget.accept | 852: $1000 - 100 - 19 - 19 - 10$. | correct | key; 1000 - 100 - 19 - 19 - 10 |
| homework-2 | items[2].widget.wrong[0] | nopurge: 900 | correct | slip value recomputed from its named mistake; 1000 - 100 - 19 - 19 - 10 |
| homework-2 | items[2].widget.wrong[1] | h: 850 | correct | slip value recomputed from its named mistake; 1000 - 100 - 19 - 19 - 10 |
| homework-2 | items[2].widget.wrong[2] | noemb: 862 | correct | slip value recomputed from its named mistake; 1000 - 100 - 19 - 19 - 10 |
| homework-2 | items[2].feedback.correct | 100 test rows, 38 purged and 10 embargoed leave 852. | correct | feedback; 1000 - 100 - 19 - 19 - 10 |
| homework-2 | items[2].feedback.generic | Not quite right. Remove the block, $h - 1$ rows on each side, then the embargo. | correct | feedback; 1000 - 100 - 19 - 19 - 10 |
| homework-2 | items[2].feedback.byKey.nopurge | 900 removes only the test block. | correct | feedback line read against its key; 1000 - 100 - 19 - 19 - 10 |
| homework-2 | items[2].feedback.byKey.h | You removed 20 rows a side. A 20-day label overlaps 19. | correct | feedback line read against its key; 1000 - 100 - 19 - 19 - 10 |
| homework-2 | items[2].feedback.byKey.noemb | You left out the embargo of 10. | correct | feedback line read against its key; 1000 - 100 - 19 - 19 - 10 |
| homework-2 | items[2].explain.text | A 20-day label overlaps on 19 rows each side, and the embargo adds 10 after the block. That leaves $1000 - ... | correct | explain; 1000 - 100 - 19 - 19 - 10 |
| homework-2 | items[3].prose | A signal hit 58% in each of four walk-forward folds of 250 days. The fifth fold hits 47%. The base rate is ... | correct | z = -1.26; against 58% -3.1 with the noise of four folds |
| homework-2 | items[3].question | How many standard errors below the base rate is the fifth fold? Use $p = 0.5$; give 1 decimal place. | correct | z = -1.26; against 58% -3.1 with the noise of four folds |
| homework-2 | items[3].widget.answer | -1.3 | correct | key; z = -1.26; against 58% -3.1 with the noise of four folds |
| homework-2 | items[3].widget.accept | -1.3: $(0.47 - 0.51)/\sqrt{0.25/250}$. | correct | key; z = -1.26; against 58% -3.1 with the noise of four folds |
| homework-2 | items[3].widget.wrong[0] | from58: -3.5 | correct | slip value recomputed from its named mistake; z = -1.26; against 58% -3.1 with the noise of four folds |
| homework-2 | items[3].widget.wrong[1] | sign: 1.3 | correct | slip value recomputed from its named mistake; z = -1.26; against 58% -3.1 with the noise of four folds |
| homework-2 | items[3].feedback.correct | About 1.3 below the base rate, and about 3 below its own earlier level. | correct | feedback; z = -1.26; against 58% -3.1 with the noise of four folds |
| homework-2 | items[3].feedback.generic | Not quite right. Divide $0.47 - 0.51$ by $\sqrt{0.25/250}$. | correct | feedback; z = -1.26; against 58% -3.1 with the noise of four folds |
| homework-2 | items[3].feedback.byKey.from58 | You measured from the earlier 58%. The question asks about the base rate. | correct | feedback line read against its key; z = -1.26; against 58% -3.1 with the noise of four folds |
| homework-2 | items[3].feedback.byKey.sign | 47% is below the 51% base rate, so (0.47 − 0.51)/0.032 is negative. A positive 1.3 takes 0.51 − 0.47, the w... | correct | feedback line read against its key; z = -1.26; against 58% -3.1 with the noise of four folds |
| homework-2 | items[3].explain.text | The standard error is about 0.032, so 47% is 1.3 below the base rate: not a loss you could prove. But it is... | correct | explain; z = -1.26; against 58% -3.1 with the noise of four folds |
| homework-2 | items[4].prose | Build every fold of López de Prado's purged k-fold. The folds are blocks in time, each with its own purge a... | correct | graded (h2.h-pks.solution) |
| homework-2 | items[4].question | Complete `purged_kfold_splits(n, n_splits, h, embargo)`. | correct | graded (h2.h-pks.solution) |
| homework-2 | items[4].widget.starter | code starter (6 lines) | correct | starter fails (grade-all --code); graded (h2.h-pks.solution) |
| homework-2 | items[4].widget.solution | code solution (14 lines) | correct | model solution passes every test; graded (h2.h-pks.solution) |
| homework-2 | items[4].widget.tests | 5 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; graded (h2.h-pks.solution) |
| homework-2 | items[4].widget.how | Check runs 5 hidden tests, including uneven blocks and an embargo longer than a block. Each fold is summari... | correct | key; graded (h2.h-pks.solution) |
| homework-2 | items[4].feedback.correct | Every block gets its own purge and embargo. | correct | feedback; graded (h2.h-pks.solution) |
| homework-2 | items[4].feedback.generic | Some tests failed. For `(100, 5, 5, 0)` the first block is rows 0 to 19 and trains on 76 rows. | correct | feedback; graded (h2.h-pks.solution) |
| homework-2 | items[4].explain.text | The block sizes follow `KFold`: the first `n % n_splits` blocks get one extra row. Each block then drops $h... | correct | explain; graded (h2.h-pks.solution) |
| homework-2 | items[5].prose | The full honest walk-forward. `make_hw(seed)` gives 1,200 days of returns with a slowly drifting mean. Feat... | correct | graded (h2.h-honest.solution) |
| homework-2 | items[5].question | Complete `honest_walk_forward(X, y, h, n_splits, embargo)`. | correct | graded (h2.h-honest.solution) |
| homework-2 | items[5].widget.starter | code starter (13 lines) | correct | starter fails (grade-all --code); graded (h2.h-honest.solution) |
| homework-2 | items[5].widget.solution | code solution (24 lines) | correct | model solution passes every test; graded (h2.h-honest.solution) |
| homework-2 | items[5].widget.tests | 5 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; graded (h2.h-honest.solution) |
| homework-2 | items[5].widget.how | Check runs 5 hidden tests on `make_hw(seed, h=...)`, already defined, with horizons 1, 5 and 10. Each tripl... | correct | key; graded (h2.h-honest.solution) |
| homework-2 | items[5].feedback.correct | For seed 0 the model hits 54.9% against a base rate of 59.1%: always calling "up" beats it. | correct | feedback; graded (h2.h-honest.solution) |
| homework-2 | items[5].feedback.generic | Some tests failed. For `make_hw(0)`, $h = 5$, 10 splits and embargo 5 the answer is [0.5486, 0.5908, 5.5583]. | correct | feedback; graded (h2.h-honest.solution) |
| homework-2 | items[5].explain.text | `TimeSeriesSplit(gap=h - 1)` is the purge; walk-forward needs no embargo, because no training row comes aft... | correct | explain; graded (h2.h-honest.solution) |
| homework-2 | items[6].prose | Purged walk-forward validation for an $h$-day forward-return signal. | correct | order of a purged walk-forward |
| homework-2 | items[6].question | Put the steps in order. | correct | order of a purged walk-forward |
| homework-2 | items[6].widget.lines[0] | Build the label $y_t = p_{t+h}/p_t - 1$ and drop the last $h$ rows, which have none | correct | key; order of a purged walk-forward |
| homework-2 | items[6].widget.lines[1] | Build each day's features from data up to that day only | correct | key; order of a purged walk-forward |
| homework-2 | items[6].widget.lines[2] | Cut time-ordered folds with `TimeSeriesSplit(gap=h - 1)` | correct | key; order of a purged walk-forward |
| homework-2 | items[6].widget.lines[3] | In each fold, fit the model and any scaling on the training rows only | correct | key; order of a purged walk-forward |
| homework-2 | items[6].widget.lines[4] | Predict the fold's test block and keep the predictions | correct | key; order of a purged walk-forward |
| homework-2 | items[6].widget.lines[5] | Join all test blocks and score them once, against the base rate | correct | key; order of a purged walk-forward |
| homework-2 | items[6].widget.answer | ["label", "feat", "split", "fit", "pred", "score"] | correct | key; order of a purged walk-forward |
| homework-2 | items[6].widget.same | [["label", "feat"]] | correct | key; order of a purged walk-forward |
| homework-2 | items[6].feedback.correct | Data first, then folds, then fit inside each fold, then one score. | correct | feedback; order of a purged walk-forward |
| homework-2 | items[6].feedback.generic | Not quite right. You cannot cut folds before the rows exist, or score before every block is predicted. | correct | feedback; order of a purged walk-forward |
| homework-2 | items[6].explain.text | Label and features can be built in either order, but both come before the split. Fitting, including any sca... | correct | explain; order of a purged walk-forward |
| homework-2 | items[7].prompt | A colleague's backtest note: "Gradient-boosted trees on 2,000 days of one stock. Features: 5-, 20- and 60-d... | correct | model answer: 19 shared days of 20; Lopez de Prado, AFML ch. 7 (purging, embargo) |
| homework-2 | items[7].model | **What is wrong.** 1. **Shuffled folds on autocorrelated data.** The features are moving averages, so neigh... | correct | model answer: 19 shared days of 20; Lopez de Prado, AFML ch. 7 (purging, embargo) |
| homework-2 | items[7].rubric[0] | Identifies shuffled folds on autocorrelated, smoothed features as letting the model see neighbouring days | correct | model answer: 19 shared days of 20; Lopez de Prado, AFML ch. 7 (purging, embargo) |
| homework-2 | items[7].rubric[1] | Identifies the 20-day overlapping label with no purge, and that 19 neighbouring rows share label days | correct | model answer: 19 shared days of 20; Lopez de Prado, AFML ch. 7 (purging, embargo) |
| homework-2 | items[7].rubric[2] | Says the inflation is large and upward: an honest $R^2$ near zero, hit rate near the base rate | correct | model answer: 19 shared days of 20; Lopez de Prado, AFML ch. 7 (purging, embargo) |
| homework-2 | items[7].rubric[3] | Notes the hit rate has no base rate for comparison | correct | model answer: 19 shared days of 20; Lopez de Prado, AFML ch. 7 (purging, embargo) |
| homework-2 | items[7].rubric[4] | Prescribes walk-forward with gap = 19, refitting per fold on past data only | correct | model answer: 19 shared days of 20; Lopez de Prado, AFML ch. 7 (purging, embargo) |
| homework-2 | items[7].rubric[5] | Asks for the joined out-of-sample score, fold scores in time order, and the number of variants tried | correct | model answer: 19 shared days of 20; Lopez de Prado, AFML ch. 7 (purging, embargo) |
| homework-2 | items[8].prose | A desk keeps its closes in `px`, dates by shares, one row per trading day. NaN means no close that day: a h... | correct | graded; own mutants first fail tests 3, 7 and 10 |
| homework-2 | items[8].question | Build `label_table(px, h)`, a frame shaped like `px` with the same dates and shares, and `train_dates(px, h... | correct | graded; own mutants first fail tests 3, 7 and 10 |
| homework-2 | items[8].widget.starter | code starter (8 lines) | correct | starter fails (grade-all --code); graded; own mutants first fail tests 3, 7 and 10 |
| homework-2 | items[8].widget.solution | code solution (14 lines) | correct | model solution passes every test; graded; own mutants first fail tests 3, 7 and 10 |
| homework-2 | items[8].widget.tests | 12 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; graded; own mutants first fail tests 3, 7 and 10 |
| homework-2 | items[8].widget.how | Check runs 12 hidden tests on `desk()` and on seeded tapes; labels are compared within 0.000002 and dates e... | correct | key; graded; own mutants first fail tests 3, 7 and 10 |
| homework-2 | items[8].feedback.correct | Each label sits on its own day and names exactly two closes. | correct | feedback; graded; own mutants first fail tests 3, 7 and 10 |
| homework-2 | items[8].feedback.generic | Some tests failed. Read the first failing test against the rules above. | correct | feedback; graded; own mutants first fail tests 3, 7 and 10 |
| homework-2 | items[8].feedback.byKey.test-1 | Test 1 reads AAA with $h = 2$. The label on 4 March is $101/100 - 1 = 0.01$: the close two rows later over ... | correct | feedback line read against its key; graded; own mutants first fail tests 3, 7 and 10 |
| homework-2 | items[8].feedback.byKey.test-3 | Test 3 has halts and a late listing. BBB has no close on 6 March, so its labels on 4 and 6 March are NaN. F... | correct | feedback line read against its key; graded; own mutants first fail tests 3, 7 and 10 |
| homework-2 | items[8].feedback.byKey.test-7 | Test 7 is a fold of 7 and 8 March with $h = 2$. On either side, a date whose label returns overlap the fold... | correct | feedback line read against its key; graded; own mutants first fail tests 3, 7 and 10 |
| homework-2 | items[8].feedback.byKey.test-10 | Test 10 has no close for any share on 11 March. A date where no share has a label is not a training date, w... | correct | feedback line read against its key; graded; own mutants first fail tests 3, 7 and 10 |
| homework-2 | items[8].explain.text | A label sits on the prediction day and uses two closes: that day's and the one $h$ rows later. A training l... | correct | explain; graded; own mutants first fail tests 3, 7 and 10 |
| homework-3 | items[0].prose | A weekly model predicts at the close of day 0 the return over days 1 to 5. Its volatility feature is `rolli... | correct | window -5 to 5 |
| homework-3 | items[0].question | How many label days does the day-0 value contain? | correct | window -5 to 5 |
| homework-3 | items[0].widget.answer | 5 | correct | key; window -5 to 5 |
| homework-3 | items[0].widget.accept | 5 exactly: the window is days −5 to 5, covering the whole label. | correct | key; window -5 to 5 |
| homework-3 | items[0].widget.wrong[0] | half: 10 | correct | slip value recomputed from its named mistake; window -5 to 5 |
| homework-3 | items[0].widget.wrong[1] | four: 4 | correct | slip value recomputed from its named mistake; window -5 to 5 |
| homework-3 | items[0].feedback.correct | All five: the window runs from day −5 to day 5. | correct | feedback; window -5 to 5 |
| homework-3 | items[0].feedback.generic | Not quite right. A centred 11-day window has 5 days on each side of day 0. | correct | feedback; window -5 to 5 |
| homework-3 | items[0].feedback.byKey.half | The window reaches 5 days past day 0, and the label has only 5 days. | correct | feedback line read against its key; window -5 to 5 |
| homework-3 | items[0].explain.text | Days −5 to 5 include days 1 to 5, the whole label. A centred window of half-width at least the horizon leak... | correct | explain; window -5 to 5 |
| homework-3 | items[1].prose | Lesson 9's earnings table, as records. A backtest on any date must use, for each quarter, the latest versio... | correct | graded; own mutants first fail tests 3 and 6 |
| homework-3 | items[1].question | Write `pit_value(versions, as_of)`. | correct | graded; own mutants first fail tests 3 and 6 |
| homework-3 | items[1].widget.starter | code starter (5 lines) | correct | starter fails (grade-all --code); graded; own mutants first fail tests 3 and 6 |
| homework-3 | items[1].widget.solution | code solution (10 lines) | correct | model solution passes every test; graded; own mutants first fail tests 3 and 6 |
| homework-3 | items[1].widget.tests | 7 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; graded; own mutants first fail tests 3 and 6 |
| homework-3 | items[1].widget.how | Check runs 7 hidden tests on the table from Lesson 9, in both orders, and an empty list. Each compares your... | correct | key; graded; own mutants first fail tests 3 and 6 |
| homework-3 | items[1].feedback.correct | Each quarter takes its latest version published by `as_of`. | correct | feedback; graded; own mutants first fail tests 3 and 6 |
| homework-3 | items[1].feedback.generic | Some tests failed. Skip versions published after `as_of`; among the rest keep the latest per period. | correct | feedback; graded; own mutants first fail tests 3 and 6 |
| homework-3 | items[1].feedback.byKey.test-3 | A version published on `as_of` itself is known that day: use `<=`. | correct | feedback line read against its key; graded; own mutants first fail tests 3 and 6 |
| homework-3 | items[1].feedback.byKey.test-6 | With the records in another order you kept the wrong version. Compare publish dates, not list position. | correct | feedback line read against its key; graded; own mutants first fail tests 3 and 6 |
| homework-3 | items[1].explain.text | On 1 March 2020 the answer is 42p and 47p, as in Lesson 9. From 12 March 2021 the restated 31p and 39p take... | correct | explain; graded; own mutants first fail tests 3 and 6 |
| homework-3 | items[2].prose | When a feature and a label are bivariate normal with zero means and correlation $\rho$, the chance their si... | correct | Sheppard's formula; MC at rho 0.2 (h3.arcsin) |
| homework-3 | items[2].question | What test hit rate does that leak produce? | correct | Sheppard's formula; MC at rho 0.2 (h3.arcsin) |
| homework-3 | items[2].widget.answer | 0.5641 | correct | key; Sheppard's formula; MC at rho 0.2 (h3.arcsin) |
| homework-3 | items[2].widget.accept | 56.4%: $\rho = 1/\sqrt{25} = 0.2$, and $\tfrac12 + \arcsin(0.2)/\pi = 0.5641$. | correct | key; Sheppard's formula; MC at rho 0.2 (h3.arcsin) |
| homework-3 | items[2].widget.wrong[0] | rho: 0.2 | correct | slip value recomputed from its named mistake; Sheppard's formula; MC at rho 0.2 (h3.arcsin) |
| homework-3 | items[2].widget.wrong[1] | lin: 0.6 | correct | slip value recomputed from its named mistake; Sheppard's formula; MC at rho 0.2 (h3.arcsin) |
| homework-3 | items[2].feedback.correct | $\tfrac12 + \arcsin(0.2)/\pi = 0.564$. | correct | feedback; Sheppard's formula; MC at rho 0.2 (h3.arcsin) |
| homework-3 | items[2].feedback.generic | Not quite right. The correlation is $1/\sqrt{25}$; put it in the formula. | correct | feedback; Sheppard's formula; MC at rho 0.2 (h3.arcsin) |
| homework-3 | items[2].feedback.byKey.rho | That is the correlation. Turn it into a hit rate with the formula. | correct | feedback line read against its key; Sheppard's formula; MC at rho 0.2 (h3.arcsin) |
| homework-3 | items[2].feedback.byKey.lin | You added $\rho/2$. Use $\arcsin(\rho)/\pi$. | correct | feedback line read against its key; Sheppard's formula; MC at rho 0.2 (h3.arcsin) |
| homework-3 | items[2].explain.text | Each average holds its own label among 25, so $\rho = 1/5 = 0.2$. The hit rate is 56.4% from noise. Lesson ... | correct | explain; Sheppard's formula; MC at rho 0.2 (h3.arcsin) |
| homework-3 | items[3].prose | A backtest gives 11.0% a year on today's members. With every firm kept and real delisting returns it gives ... | correct | 7.8 - 6.5 |
| homework-3 | items[3].question | How much survivorship bias is left in the 7.8%? | correct | 7.8 - 6.5 |
| homework-3 | items[3].widget.answer | 0.013 | correct | key; 7.8 - 6.5 |
| homework-3 | items[3].widget.accept | 1.3 points: 7.8% minus 6.5%. | correct | key; 7.8 - 6.5 |
| homework-3 | items[3].widget.wrong[0] | full: 0.045 | correct | slip value recomputed from its named mistake; 7.8 - 6.5 |
| homework-3 | items[3].widget.wrong[1] | removed: 0.032 | correct | slip value recomputed from its named mistake; 7.8 - 6.5 |
| homework-3 | items[3].feedback.correct | $7.8 - 6.5 = 1.3$ points. | correct | feedback; 7.8 - 6.5 |
| homework-3 | items[3].feedback.generic | Not quite right. Compare 7.8% with the honest 6.5%. | correct | feedback; 7.8 - 6.5 |
| homework-3 | items[3].feedback.byKey.full | That is the whole bias. The 7.8% has already removed part of it. | correct | feedback line read against its key; 7.8 - 6.5 |
| homework-3 | items[3].feedback.byKey.removed | That is the part removed. The question asks what is left. | correct | feedback line read against its key; 7.8 - 6.5 |
| homework-3 | items[3].explain.text | Zero delisting returns pretend that holders of failing firms lost nothing in the last month. Here that hide... | correct | explain; 7.8 - 6.5 |
| homework-3 | items[4].prose | A strategy was the best of 30 tried over 3 years. The testing course's one-sided Bonferroni bar at 5% is $t... | correct | z(1 - 0.05/30) = 2.935 |
| homework-3 | items[4].question | What Sharpe must the best of 30 reach to pass? | correct | z(1 - 0.05/30) = 2.935 |
| homework-3 | items[4].widget.answer | 1.7 | correct | key; z(1 - 0.05/30) = 2.935 |
| homework-3 | items[4].widget.accept | 1.70: $2.94 / \sqrt 3 = 2.94 / 1.732$. | correct | key; z(1 - 0.05/30) = 2.935 |
| homework-3 | items[4].widget.wrong[0] | t: 2.94 | correct | slip value recomputed from its named mistake; z(1 - 0.05/30) = 2.935 |
| homework-3 | items[4].widget.wrong[1] | noise: 1.18 | correct | slip value recomputed from its named mistake; z(1 - 0.05/30) = 2.935 |
| homework-3 | items[4].feedback.correct | $2.94 / 1.732 = 1.70$. | correct | feedback; z(1 - 0.05/30) = 2.935 |
| homework-3 | items[4].feedback.generic | Not quite right. Divide 2.94 by $\sqrt 3$. | correct | feedback; z(1 - 0.05/30) = 2.935 |
| homework-3 | items[4].feedback.byKey.t | That is the bar for $t$. Divide by $\sqrt 3$ to get a Sharpe. | correct | feedback line read against its key; z(1 - 0.05/30) = 2.935 |
| homework-3 | items[4].feedback.byKey.noise | 1.18 is the mean best of 30 under noise. The Bonferroni bar is stricter. | correct | feedback line read against its key; z(1 - 0.05/30) = 2.935 |
| homework-3 | items[4].explain.text | $t = \mathrm{SR}\sqrt 3 \ge 2.94$ gives $\mathrm{SR} \ge 1.70$. The mean best of noise is 1.18, so the bar ... | correct | explain; z(1 - 0.05/30) = 2.935 |
| homework-3 | items[5].prose | Take the rule of thumb for the best of 40 noise strategies. How many years of data bring it down to a Sharp... | correct | (2.716/0.5)^2 |
| homework-3 | items[5].question | Solve $\sqrt{2\ln 40}/\sqrt T = 0.5$ for $T$. | correct | (2.716/0.5)^2 |
| homework-3 | items[5].widget.answer | 29.5 | correct | key; (2.716/0.5)^2 |
| homework-3 | items[5].widget.accept | 29.5: $(2.716/0.5)^2$. | correct | key; (2.716/0.5)^2 |
| homework-3 | items[5].widget.wrong[0] | noSq: 5.43 | correct | slip value recomputed from its named mistake; (2.716/0.5)^2 |
| homework-3 | items[5].widget.wrong[1] | half: 14.8 | correct | slip value recomputed from its named mistake; (2.716/0.5)^2 |
| homework-3 | items[5].feedback.correct | $(2.716/0.5)^2 = 29.5$ years. | correct | feedback; (2.716/0.5)^2 |
| homework-3 | items[5].feedback.generic | Not quite right. Rearrange to $T = (\sqrt{2\ln 40}/0.5)^2$. | correct | feedback; (2.716/0.5)^2 |
| homework-3 | items[5].feedback.byKey.noSq | That is $\sqrt T$. Square it. | correct | feedback line read against its key; (2.716/0.5)^2 |
| homework-3 | items[5].explain.text | $\sqrt{2 \ln 40} = 2.716$, so $\sqrt T = 5.43$ and $T = 29.5$ years. Longer data shrinks selection inflatio... | correct | explain; (2.716/0.5)^2 |
| homework-3 | items[6].prose | Put a leak-free research procedure in order, from the universe to the reported score. | correct | order of a leak-free procedure |
| homework-3 | items[6].question | Order the steps. | correct | order of a leak-free procedure |
| homework-3 | items[6].widget.lines[0] | Build the universe as of each date, dead firms and delisting returns kept | correct | key; order of a leak-free procedure |
| homework-3 | items[6].widget.lines[1] | Stamp every feature with the time its inputs were known, and drop any known after the prediction | correct | key; order of a leak-free procedure |
| homework-3 | items[6].widget.lines[2] | Set aside the last period as a locked test set, and fix the search space in the log | correct | key; order of a leak-free procedure |
| homework-3 | items[6].widget.lines[3] | Put every fitted step in a pipeline and tune it by walk-forward CV on the earlier years, logging every trial | correct | key; order of a leak-free procedure |
| homework-3 | items[6].widget.lines[4] | Score the chosen model once on the locked test set | correct | key; order of a leak-free procedure |
| homework-3 | items[6].widget.lines[5] | Report that score with the trial count and the haircut | correct | key; order of a leak-free procedure |
| homework-3 | items[6].widget.answer | ["u", "f", "lock", "p", "t", "r"] | correct | key; order of a leak-free procedure |
| homework-3 | items[6].feedback.correct | Universe, features, lock, search, one test, report. | correct | feedback; order of a leak-free procedure |
| homework-3 | items[6].feedback.generic | Not quite right. Data come first, then the lock, then the search, then the single test. | correct | feedback; order of a leak-free procedure |
| homework-3 | items[6].feedback.byKey.t | The locked test comes after the search, and only once. | correct | feedback line read against its key; order of a leak-free procedure |
| homework-3 | items[6].feedback.byKey.lock | Lock the test period before searching, or the search may peek. | correct | feedback line read against its key; order of a leak-free procedure |
| homework-3 | items[6].explain.text | Universe and features decide what data exist at each date. Locking the test period before the search keeps ... | correct | explain; order of a leak-free procedure |
| homework-3 | items[7].prose | Turn the level into a checklist a desk can run on every backtest. The audit reads the feature timestamps, t... | correct | graded; mutants first fail tests 1 and 2 |
| homework-3 | items[7].question | Write `leak_audit` so it returns the leaks found, by category, and the trial count. | correct | graded; mutants first fail tests 1 and 2 |
| homework-3 | items[7].widget.starter | code starter (11 lines) | correct | starter fails (grade-all --code); graded; mutants first fail tests 1 and 2 |
| homework-3 | items[7].widget.solution | code solution (22 lines) | correct | model solution passes every test; graded; mutants first fail tests 1 and 2 |
| homework-3 | items[7].widget.tests | 8 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; graded; mutants first fail tests 1 and 2 |
| homework-3 | items[7].widget.mutants | test 1: >= flags a feature known on the day; test 2: a survivorship reason missed | correct | mutants first fail at the stated test (grade-all --code); graded; mutants first fail tests 1 and 2 |
| homework-3 | items[7].widget.how | Check runs 8 hidden tests on planted cases. They include a clean backtest, one with every leak, ties on the... | correct | key; graded; mutants first fail tests 1 and 2 |
| homework-3 | items[7].feedback.correct | Each category is one rule from the level. | correct | feedback; graded; mutants first fail tests 1 and 2 |
| homework-3 | items[7].feedback.generic | Some tests failed. Target: known day after `label_start`. Transform: `fit_on == "all"`. Survivorship: one r... | correct | feedback; graded; mutants first fail tests 1 and 2 |
| homework-3 | items[7].feedback.byKey.test-1 | The clean case has a feature known on day 0. That is not a leak: use `>` for target leaks. | correct | feedback line read against its key; graded; mutants first fail tests 1 and 2 |
| homework-3 | items[7].feedback.byKey.test-2 | Check every category on the all-leaks case. It has two target leaks, two transforms fitted on all rows, thr... | correct | feedback line read against its key; graded; mutants first fail tests 1 and 2 |
| homework-3 | items[7].explain.text | Each line of the audit is a rule from one lesson. They run from the known-at check of Lesson 9 to the log c... | correct | explain; graded; mutants first fail tests 1 and 2 |
| homework-3 | items[8].question | Write the review. | correct | model answer: 2.04/sqrt(8) = 0.72, 0.92 by the rule |
| homework-3 | items[8].widget.prompt | A colleague's backtest note is below. Review it as you would for the desk's research meeting. **Backtest no... | correct | key; model answer: 2.04/sqrt(8) = 0.72, 0.92 by the rule |
| homework-3 | items[8].widget.model | **1. Target leak: `analyst_mentions`.** It counts notes in the month after rebalancing, the label's own mon... | correct | key; model answer: 2.04/sqrt(8) = 0.72, 0.92 by the rule |
| homework-3 | items[8].widget.rubric[0] | Identifies `analyst_mentions` as a target leak built from the label's month. Says it inflates, likely by a ... | correct | key; model answer: 2.04/sqrt(8) = 0.72, 0.92 by the rule |
| homework-3 | items[8].widget.rubric[1] | Identifies the sector target encoding over the full period as a leak that reads $y$. Says it can be large, ... | correct | key; model answer: 2.04/sqrt(8) = 0.72, 0.92 by the rule |
| homework-3 | items[8].widget.rubric[2] | Identifies full-panel z-scoring as a future-fitted transform and says it is usually small. Fixes it with cr... | correct | key; model answer: 2.04/sqrt(8) = 0.72, 0.92 by the rule |
| homework-3 | items[8].widget.rubric[3] | Identifies today's FTSE 350 as survivorship and look-ahead, and says it inflates by a few points a year. As... | correct | key; model answer: 2.04/sqrt(8) = 0.72, 0.92 by the rule |
| homework-3 | items[8].widget.rubric[4] | Quantifies the best-of-30 selection: about 0.7 (simulated) to 0.9 (rule of thumb) from noise over 8 years. ... | correct | key; model answer: 2.04/sqrt(8) = 0.72, 0.92 by the rule |
| homework-3 | items[8].widget.rubric[5] | Gives a rerun plan: fixes, a search on earlier years only, and one score on a locked period. The score is r... | correct | key; model answer: 2.04/sqrt(8) = 0.72, 0.92 by the rule |
| homework-3 | items[8].feedback.correct | Compare your review with the model answer and tick the rubric. | correct | feedback; model answer: 2.04/sqrt(8) = 0.72, 0.92 by the rule |
| homework-3 | items[8].feedback.generic | Compare your review with the model answer and tick the rubric. | correct | feedback; model answer: 2.04/sqrt(8) = 0.72, 0.92 by the rule |
| homework-3 | items[8].explain.text | A feature reads the label's month, two transforms see the whole panel, and the universe is today's index. T... | correct | explain; model answer: 2.04/sqrt(8) = 0.72, 0.92 by the rule |
| homework-3 | items[9].prose | A data vendor sends `rets`, monthly returns by firm, with months as `'YYYY-MM'` strings. The vendor built t... | correct | graded; own mutants first fail tests 1, 2 and 3 |
| homework-3 | items[9].question | Build `survivor_free_returns(rets, listings, delist)`, a frame indexed by the months of `rets` with columns... | correct | graded; own mutants first fail tests 1, 2 and 3 |
| homework-3 | items[9].widget.starter | code starter (5 lines) | correct | starter fails (grade-all --code); graded; own mutants first fail tests 1, 2 and 3 |
| homework-3 | items[9].widget.solution | code solution (15 lines) | correct | model solution passes every test; graded; own mutants first fail tests 1, 2 and 3 |
| homework-3 | items[9].widget.tests | 9 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; graded; own mutants first fail tests 1, 2 and 3 |
| homework-3 | items[9].widget.how | Check runs 9 hidden tests on `market()`, changed copies of it and seeded exchanges. Counts are compared exa... | correct | key; graded; own mutants first fail tests 1, 2 and 3 |
| homework-3 | items[9].feedback.correct | Each month holds what was listed then, and the dead leave with their losses. | correct | feedback; graded; own mutants first fail tests 1, 2 and 3 |
| homework-3 | items[9].feedback.generic | Some tests failed. Read the first failing test against the rules above. | correct | feedback; graded; own mutants first fail tests 1, 2 and 3 |
| homework-3 | items[9].feedback.byKey.test-1 | Test 1 reads January and February. Four firms were listed then: AAA, BBB, CCC and EEE. Take each month's fi... | correct | feedback line read against its key; graded; own mutants first fail tests 1, 2 and 3 |
| homework-3 | items[9].feedback.byKey.test-2 | Test 2 counts the firms held each month. DDD lists in April, BBB dies in May and EEE in July. A dead firm i... | correct | feedback line read against its key; graded; own mutants first fail tests 1, 2 and 3 |
| homework-3 | items[9].feedback.byKey.test-3 | Test 3 reads each month's return. In May BBB earns $(1 - 0.20)(1 - 0.40) - 1 = -0.52$. In July EEE has no r... | correct | feedback line read against its key; graded; own mutants first fail tests 1, 2 and 3 |
| homework-3 | items[9].feedback.byKey.test-5 | Test 5 adds a firm that died before the file starts and one that lists in August. The vendor's returns for ... | correct | feedback line read against its key; graded; own mutants first fail tests 1, 2 and 3 |
| homework-3 | items[9].feedback.byKey.test-9 | Test 9 adds a firm whose record ends after the file. It is held from March to August, and its delisting ret... | correct | feedback line read against its key; graded; own mutants first fail tests 1, 2 and 3 |
| homework-3 | items[9].explain.text | A backtest can hold only what was listed then, so each month's firms come from the listing records. A dead ... | correct | explain; graded; own mutants first fail tests 1, 2 and 3 |
| l1-holding-back | title | Holding data back | correct | matches the lesson's content |
| l1-holding-back | objectives | ["Evaluate a model on data it was not fitted on."] | correct | matches the lesson's content |
| l1-holding-back | screens[0].prose | Our 200 loans are a cross-section: each row is a different borrower, and the row order means nothing. Rows ... | correct | ten bars read from canvas; one split is one draw (James et al., ISLR ch. 5.1.1) |
| l1-holding-back | screens[0].canvas | canvas: One linear model, the same 200 loans. Only the seed of the split changes. | correct | ten bars read from canvas; one split is one draw (James et al., ISLR ch. 5.1.1) |
| l1-holding-back | screens[0].question | Ana reports the seed 3 split: test MSE 0.143. Ben reports seed 4: 0.286. Who measured the model correctly? | correct | ten bars read from canvas; one split is one draw (James et al., ISLR ch. 5.1.1) |
| l1-holding-back | screens[0].widget.options[0].text | KEY: Both did. Each split gives one noisy draw of the same model’s error. | correct | key; ten bars read from canvas; one split is one draw (James et al., ISLR ch. 5.1.1) |
| l1-holding-back | screens[0].widget.options[1].text | Ana: her number is lower, so her split was better. | correct | key; ten bars read from canvas; one split is one draw (James et al., ISLR ch. 5.1.1) |
| l1-holding-back | screens[0].widget.options[1].why | You trusted the lower number. A low MSE on one split means an easy set of 50 test loans, not a better measu... | correct | wrong option; ten bars read from canvas; one split is one draw (James et al., ISLR ch. 5.1.1) |
| l1-holding-back | screens[0].widget.options[2].text | Ben: the higher number is the safe one to report. | correct | key; ten bars read from canvas; one split is one draw (James et al., ISLR ch. 5.1.1) |
| l1-holding-back | screens[0].widget.options[2].why | You picked the pessimistic draw. It is no more correct than Ana’s; both are single draws from one spread. | correct | wrong option; ten bars read from canvas; one split is one draw (James et al., ISLR ch. 5.1.1) |
| l1-holding-back | screens[0].widget.options[3].text | Neither: the model must be unstable. | correct | key; ten bars read from canvas; one split is one draw (James et al., ISLR ch. 5.1.1) |
| l1-holding-back | screens[0].widget.options[3].why | You blamed the model. The method and the data are fixed. Most of the change comes from which 50 loans land ... | correct | wrong option; ten bars read from canvas; one split is one draw (James et al., ISLR ch. 5.1.1) |
| l1-holding-back | screens[0].hints[0].text | What changes between the ten bars? | correct | hint; ten bars read from canvas; one split is one draw (James et al., ISLR ch. 5.1.1) |
| l1-holding-back | screens[0].hints[1].text | Compare the lowest and the highest bar. | correct | hint; ten bars read from canvas; one split is one draw (James et al., ISLR ch. 5.1.1) |
| l1-holding-back | screens[0].hints[2].text | The model and the data are the same each time. Only the split moves, and the test MSE moves with it. | correct | hint; ten bars read from canvas; one split is one draw (James et al., ISLR ch. 5.1.1) |
| l1-holding-back | screens[0].feedback.correct | Both numbers are honest draws. Neither alone is the model’s error. | correct | feedback; ten bars read from canvas; one split is one draw (James et al., ISLR ch. 5.1.1) |
| l1-holding-back | screens[0].feedback.generic | Not quite right. Ask what differs between the two runs. | correct | feedback; ten bars read from canvas; one split is one draw (James et al., ISLR ch. 5.1.1) |
| l1-holding-back | screens[0].explain.text | The ten bars run from 0.143 to 0.286 for one model on one dataset. A single split is one draw from that spr... | correct | explain; ten bars read from canvas; one split is one draw (James et al., ISLR ch. 5.1.1) |
| l1-holding-back | screens[0].explain.canvas | canvas: figure, values read into the checks | correct | explain; ten bars read from canvas; one split is one draw (James et al., ISLR ch. 5.1.1) |
| l1-holding-back | screens[1].prose | For each test share from 10% to 50% we resplit the 200 loans with 200 seeds. The left axis is the spread (s... | correct | canvas series ends 0.058/0.022 and 0.207/0.215, checked l1.s1.numbers |
| l1-holding-back | screens[1].canvas | canvas: series figure, values read into the checks | correct | canvas series ends 0.058/0.022 and 0.207/0.215, checked l1.s1.numbers |
| l1-holding-back | screens[1].question | What happens as the test share grows from 10% to 50%? | correct | canvas series ends 0.058/0.022 and 0.207/0.215, checked l1.s1.numbers |
| l1-holding-back | screens[1].widget.options[0].text | KEY: The spread falls by more than half, but the average creeps up: each model trains on fewer loans. | correct | key; canvas series ends 0.058/0.022 and 0.207/0.215, checked l1.s1.numbers |
| l1-holding-back | screens[1].widget.options[1].text | Both improve, so the bigger the test set the better. | correct | key; canvas series ends 0.058/0.022 and 0.207/0.215, checked l1.s1.numbers |
| l1-holding-back | screens[1].widget.options[1].why | You read only the solid line. The dashed average rises, because a model fitted on 100 loans is worse than o... | correct | wrong option; canvas series ends 0.058/0.022 and 0.207/0.215, checked l1.s1.numbers |
| l1-holding-back | screens[1].widget.options[2].text | The spread grows, since more test loans add more errors. | correct | key; canvas series ends 0.058/0.022 and 0.207/0.215, checked l1.s1.numbers |
| l1-holding-back | screens[1].widget.options[2].why | You treated the MSE as a sum. It is an average, and averages of more terms vary less. | correct | wrong option; canvas series ends 0.058/0.022 and 0.207/0.215, checked l1.s1.numbers |
| l1-holding-back | screens[1].widget.options[3].text | Nothing much changes; the test share is a detail. | correct | key; canvas series ends 0.058/0.022 and 0.207/0.215, checked l1.s1.numbers |
| l1-holding-back | screens[1].widget.options[3].why | Slide again and read the left axis: the sd goes from 0.058 to 0.022. | correct | wrong option; canvas series ends 0.058/0.022 and 0.207/0.215, checked l1.s1.numbers |
| l1-holding-back | screens[1].hints[0].text | Watch the two marker labels as you slide. | correct | hint; canvas series ends 0.058/0.022 and 0.207/0.215, checked l1.s1.numbers |
| l1-holding-back | screens[1].hints[1].text | The solid line is the spread, the dashed line the average. | correct | hint; canvas series ends 0.058/0.022 and 0.207/0.215, checked l1.s1.numbers |
| l1-holding-back | screens[1].hints[2].text | At 10% the sd is 0.058 and the average 0.207. At 50% they are 0.022 and 0.215. | correct | hint; canvas series ends 0.058/0.022 and 0.207/0.215, checked l1.s1.numbers |
| l1-holding-back | screens[1].feedback.correct | A big test set measures well but leaves less to learn from. | correct | feedback; canvas series ends 0.058/0.022 and 0.207/0.215, checked l1.s1.numbers |
| l1-holding-back | screens[1].feedback.generic | Not quite right. Read both lines at 10% and at 50%. | correct | feedback; canvas series ends 0.058/0.022 and 0.207/0.215, checked l1.s1.numbers |
| l1-holding-back | screens[1].explain.text | With 20 test loans the sd is 0.058; with 100 it is 0.022. Meanwhile the average rises from 0.207 to 0.215, ... | correct | explain; canvas series ends 0.058/0.022 and 0.207/0.215, checked l1.s1.numbers |
| l1-holding-back | screens[1].explain.canvas | canvas: figure, values read into the checks | correct | explain; canvas series ends 0.058/0.022 and 0.207/0.215, checked l1.s1.numbers |
| l1-holding-back | screens[2].prose | The 50 loans we held back are a **test set**: rows the model never saw while it was fitted. When we must al... | correct | train/validation/test roles, ESL ch. 7.2 |
| l1-holding-back | screens[2].canvas | canvas: boxes figure, values read into the checks | correct | train/validation/test roles, ESL ch. 7.2 |
| l1-holding-back | screens[2].question | Drag each job into the set that does it: **Fit** the coefficients, **Pick** between models, **Report** the ... | correct | train/validation/test roles, ESL ch. 7.2 |
| l1-holding-back | screens[2].widget.mode | boxes | correct | key; train/validation/test roles, ESL ch. 7.2 |
| l1-holding-back | screens[2].widget.answer.train | ["fit"] | correct | key; train/validation/test roles, ESL ch. 7.2 |
| l1-holding-back | screens[2].widget.answer.val | ["pick"] | correct | key; train/validation/test roles, ESL ch. 7.2 |
| l1-holding-back | screens[2].widget.answer.test | ["report"] | correct | key; train/validation/test roles, ESL ch. 7.2 |
| l1-holding-back | screens[2].hints[0].text | Which set must stay untouched until the very end? | correct | hint; train/validation/test roles, ESL ch. 7.2 |
| l1-holding-back | screens[2].hints[1].text | The final score needs rows that took no part in fitting or choosing. | correct | hint; train/validation/test roles, ESL ch. 7.2 |
| l1-holding-back | screens[2].hints[2].text | Fit on training rows, compare candidates on validation rows, and score once on test rows. | correct | hint; train/validation/test roles, ESL ch. 7.2 |
| l1-holding-back | screens[2].feedback.correct | Training fits, validation chooses, test reports once. | correct | feedback; train/validation/test roles, ESL ch. 7.2 |
| l1-holding-back | screens[2].feedback.generic | Not quite right. Each set has exactly one job. | correct | feedback; train/validation/test roles, ESL ch. 7.2 |
| l1-holding-back | screens[2].feedback.byKey.fit | Fitting belongs on the training rows. Fitting on rows that later judge the model lets it mark its own homew... | correct | feedback line read against its key; train/validation/test roles, ESL ch. 7.2 |
| l1-holding-back | screens[2].feedback.byKey.pick | Choosing needs rows the fit did not see, but not the test rows: they are kept for one final score. | correct | feedback line read against its key; train/validation/test roles, ESL ch. 7.2 |
| l1-holding-back | screens[2].feedback.byKey.report | The final score must come from rows that played no part in fitting or choosing: the test set. | correct | feedback line read against its key; train/validation/test roles, ESL ch. 7.2 |
| l1-holding-back | screens[2].explain.text | You gave each set one job. Training rows fit the coefficients, validation rows compare candidates, and test... | correct | explain; train/validation/test roles, ESL ch. 7.2 |
| l1-holding-back | screens[2].explain.canvas | canvas: figure, values read into the checks | correct | explain; train/validation/test roles, ESL ch. 7.2 |
| l1-holding-back | screens[3].prose | The same 60/20/20 split, written as row counts. Fill the table for a book of 400 loans. | correct | 0.6, 0.2, 0.2 of 400; test set scored once (ESL 7.2) |
| l1-holding-back | screens[3].canvas | canvas: boxes figure, values read into the checks | correct | 0.6, 0.2, 0.2 of 400; test set scored once (ESL 7.2) |
| l1-holding-back | screens[3].question | How many loans go in each set, and how many final scores may the test set give? | correct | 0.6, 0.2, 0.2 of 400; test set scored once (ESL 7.2) |
| l1-holding-back | screens[3].widget.columns | ["Set", "Share", "Loans"] | correct | key; 0.6, 0.2, 0.2 of 400; test set scored once (ESL 7.2) |
| l1-holding-back | screens[3].widget.rows[0] | ["Training", "60%", {"edit": true, "answer": 240, "tol": {"abs": 0}}] | correct | key; 0.6, 0.2, 0.2 of 400; test set scored once (ESL 7.2) |
| l1-holding-back | screens[3].widget.rows[1] | ["Validation", "20%", {"edit": true, "answer": 80, "tol": {"abs": 0}}] | correct | key; 0.6, 0.2, 0.2 of 400; test set scored once (ESL 7.2) |
| l1-holding-back | screens[3].widget.rows[2] | ["Test", "20%", {"edit": true, "answer": 80, "tol": {"abs": 0}}] | correct | key; 0.6, 0.2, 0.2 of 400; test set scored once (ESL 7.2) |
| l1-holding-back | screens[3].widget.rows[3] | ["Final scores from the test set", "", {"edit": true, "answer": 1, "tol": {"abs": 0}}] | correct | key; 0.6, 0.2, 0.2 of 400; test set scored once (ESL 7.2) |
| l1-holding-back | screens[3].hints[0].text | Each share is a fraction of 400. | correct | hint; 0.6, 0.2, 0.2 of 400; test set scored once (ESL 7.2) |
| l1-holding-back | screens[3].hints[1].text | Twenty per cent of 400 is 80. | correct | hint; 0.6, 0.2, 0.2 of 400; test set scored once (ESL 7.2) |
| l1-holding-back | screens[3].hints[2].text | Training 240, validation 80, test 80, and the test set is scored once. | correct | hint; 0.6, 0.2, 0.2 of 400; test set scored once (ESL 7.2) |
| l1-holding-back | screens[3].feedback.correct | 240, 80 and 80 loans, and one final score. | correct | feedback; 0.6, 0.2, 0.2 of 400; test set scored once (ESL 7.2) |
| l1-holding-back | screens[3].feedback.generic | Not quite right. Multiply 400 by each share, and remember the test set is spent once. | correct | feedback; 0.6, 0.2, 0.2 of 400; test set scored once (ESL 7.2) |
| l1-holding-back | screens[3].explain.text | Sixty per cent of 400 is 240, and twenty per cent is 80. The test set gives one score, at the end. A second... | correct | explain; 0.6, 0.2, 0.2 of 400; test set scored once (ESL 7.2) |
| l1-holding-back | screens[4].prose | Shuffle the row numbers with `np.random.default_rng(seed).permutation(n)`. The first `n_test` positions are... | correct | NumPy permutation cut in three; solution and mutants graded (grade-all --code) |
| l1-holding-back | screens[4].canvas | canvas: Positions 4 and 5 are validation; 6 to 10 are training. | correct | NumPy permutation cut in three; solution and mutants graded (grade-all --code) |
| l1-holding-back | screens[4].question | Complete `split_three` so it returns the training, validation and test row numbers, each as a sorted NumPy ... | correct | NumPy permutation cut in three; solution and mutants graded (grade-all --code) |
| l1-holding-back | screens[4].widget.starter | code starter (8 lines) | correct | starter fails (grade-all --code); NumPy permutation cut in three; solution and mutants graded (grade-all --code) |
| l1-holding-back | screens[4].widget.solution | code solution (8 lines) | correct | model solution passes every test; NumPy permutation cut in three; solution and mutants graded (grade-all --code) |
| l1-holding-back | screens[4].widget.tests | 7 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; NumPy permutation cut in three; solution and mutants graded (grade-all --code) |
| l1-holding-back | screens[4].widget.mutants | test 1: a placeholder left in; test 1: Python lists from sorted: .tolist() raises | correct | mutants first fail at the stated test (grade-all --code); NumPy permutation cut in three; solution and mutants graded (grade-all --code) |
| l1-holding-back | screens[4].widget.how | Check runs 7 hidden tests that compare your row numbers exactly, on 10 to 400 loans. `make_loans(n, p, seed... | correct | key; NumPy permutation cut in three; solution and mutants graded (grade-all --code) |
| l1-holding-back | screens[4].hints[0].text | Slice `order` three times. | correct | hint; NumPy permutation cut in three; solution and mutants graded (grade-all --code) |
| l1-holding-back | screens[4].hints[1].text | Test is `order[:n_test]`. | correct | hint; NumPy permutation cut in three; solution and mutants graded (grade-all --code) |
| l1-holding-back | screens[4].hints[2].text | Validation is `order[n_test:n_test + n_val]`, training is `order[n_test + n_val:]`; wrap each in `np.sort`. | correct | hint; NumPy permutation cut in three; solution and mutants graded (grade-all --code) |
| l1-holding-back | screens[4].feedback.correct | The same seed always rebuilds the same three sets. | correct | feedback; NumPy permutation cut in three; solution and mutants graded (grade-all --code) |
| l1-holding-back | screens[4].feedback.generic | Some tests failed. For 10 rows, `n_val=2`, `n_test=3`, seed 0 the answer is train `[0, 1, 5, 8, 9]`, valida... | correct | feedback; NumPy permutation cut in three; solution and mutants graded (grade-all --code) |
| l1-holding-back | screens[4].feedback.byKey.error | Your code did not load, so no test ran. Look for a syntax slip, such as a missing bracket, colon or indent,... | correct | feedback line read against its key; NumPy permutation cut in three; solution and mutants graded (grade-all --code) |
| l1-holding-back | screens[4].feedback.byKey.test-1 | If test 1 stopped with an error, replace each `...` with a slice of `order` and wrap it in `np.sort`. The t... | correct | feedback line read against its key; NumPy permutation cut in three; solution and mutants graded (grade-all --code) |
| l1-holding-back | screens[4].explain.text | One permutation, cut into three pieces, keeps the sets disjoint and covers every row. Sorting makes the out... | correct | explain; NumPy permutation cut in three; solution and mutants graded (grade-all --code) |
| l1-holding-back | screens[5].prose | Instead of one split, use many and summarise them. For each seed, split with `train_test_split(X, y, test_s... | correct | solution reproduces (0.2224, 0.0451), check l1.s5.solution |
| l1-holding-back | screens[5].canvas | canvas: Seeds 0 to 9 summarise to a mean of 0.222 and an sd of 0.045. | correct | solution reproduces (0.2224, 0.0451), check l1.s5.solution |
| l1-holding-back | screens[5].question | Complete `test_mse_for_seeds(X, y, seeds)`. | correct | solution reproduces (0.2224, 0.0451), check l1.s5.solution |
| l1-holding-back | screens[5].widget.starter | code starter (9 lines) | correct | starter fails (grade-all --code); solution reproduces (0.2224, 0.0451), check l1.s5.solution |
| l1-holding-back | screens[5].widget.solution | code solution (11 lines) | correct | model solution passes every test; solution reproduces (0.2224, 0.0451), check l1.s5.solution |
| l1-holding-back | screens[5].widget.tests | 5 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; solution reproduces (0.2224, 0.0451), check l1.s5.solution |
| l1-holding-back | screens[5].widget.mutants | test 1: NameError inside the loop; test 1: scores the training rows | correct | mutants first fail at the stated test (grade-all --code); solution reproduces (0.2224, 0.0451), check l1.s5.solution |
| l1-holding-back | screens[5].widget.how | Check runs 5 hidden tests on loans from `make_loans`, comparing both numbers with math.isclose. The first r... | correct | key; solution reproduces (0.2224, 0.0451), check l1.s5.solution |
| l1-holding-back | screens[5].hints[0].text | Inside the loop: split, fit, predict, then append one number. | correct | hint; solution reproduces (0.2224, 0.0451), check l1.s5.solution |
| l1-holding-back | screens[5].hints[1].text | The test MSE is `np.mean((model.predict(X_te) - y_te) ** 2)`. | correct | hint; solution reproduces (0.2224, 0.0451), check l1.s5.solution |
| l1-holding-back | screens[5].hints[2].text | X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.25, random_state=seed); model = LinearRegressio... | correct | hint; solution reproduces (0.2224, 0.0451), check l1.s5.solution |
| l1-holding-back | screens[5].feedback.correct | Your summary matches: (0.2224, 0.0451) for seeds 0 to 9. | correct | feedback; solution reproduces (0.2224, 0.0451), check l1.s5.solution |
| l1-holding-back | screens[5].feedback.generic | Some tests failed. For `make_loans(200, 8, 11)` and seeds 0 to 9 the answer is (0.2224, 0.0451). | correct | feedback; solution reproduces (0.2224, 0.0451), check l1.s5.solution |
| l1-holding-back | screens[5].feedback.byKey.error | Your code did not load, so no test ran. Look for a syntax slip, such as a missing bracket, colon or indent,... | correct | feedback line read against its key; solution reproduces (0.2224, 0.0451), check l1.s5.solution |
| l1-holding-back | screens[5].feedback.byKey.test-1 | If test 1 stopped with an error, check that every name inside the loop is defined. If its numbers are off, ... | correct | feedback line read against its key; solution reproduces (0.2224, 0.0451), check l1.s5.solution |
| l1-holding-back | screens[5].explain.text | Ten splits give a mean of 0.222 and an sd of 0.045. The mean is steadier than any one split. Lesson 2 does ... | correct | explain; solution reproduces (0.2224, 0.0451), check l1.s5.solution |
| l1-holding-back | screens[6].prose | A colleague runs the same model with seeds 0 to 19. The lowest test MSE is 0.142, from seed 15. Their slide... | correct | mean 0.2104, sd 0.0476, min 0.142 at seed 15, check l1.s6.mean-sd; best-of-k is biased low (order statistics) |
| l1-holding-back | screens[6].canvas | canvas: Twenty splits of the same 200 loans. | correct | mean 0.2104, sd 0.0476, min 0.142 at seed 15, check l1.s6.mean-sd; best-of-k is biased low (order statistics) |
| l1-holding-back | screens[6].question | What should the slide report? | correct | mean 0.2104, sd 0.0476, min 0.142 at seed 15, check l1.s6.mean-sd; best-of-k is biased low (order statistics) |
| l1-holding-back | screens[6].widget.options[0].text | 0.142, the best split | correct | key; mean 0.2104, sd 0.0476, min 0.142 at seed 15, check l1.s6.mean-sd; best-of-k is biased low (order statistics) |
| l1-holding-back | screens[6].widget.options[0].why | You kept the luckiest of 20 draws. The minimum of 20 noisy numbers sits well below their centre, so it flat... | correct | wrong option; mean 0.2104, sd 0.0476, min 0.142 at seed 15, check l1.s6.mean-sd; best-of-k is biased low (order statistics) |
| l1-holding-back | screens[6].widget.options[1].text | KEY: The mean of all 20 splits, 0.210, with their spread, about 0.05 | correct | key; mean 0.2104, sd 0.0476, min 0.142 at seed 15, check l1.s6.mean-sd; best-of-k is biased low (order statistics) |
| l1-holding-back | screens[6].widget.options[2].text | 0.286, the worst split, to be safe | correct | key; mean 0.2104, sd 0.0476, min 0.142 at seed 15, check l1.s6.mean-sd; best-of-k is biased low (order statistics) |
| l1-holding-back | screens[6].widget.options[2].why | You swapped one extreme for the other. The maximum is as unrepresentative as the minimum. | correct | wrong option; mean 0.2104, sd 0.0476, min 0.142 at seed 15, check l1.s6.mean-sd; best-of-k is biased low (order statistics) |
| l1-holding-back | screens[6].widget.options[3].text | 0.142, because seed 15 is written down and anyone can reproduce it | correct | key; mean 0.2104, sd 0.0476, min 0.142 at seed 15, check l1.s6.mean-sd; best-of-k is biased low (order statistics) |
| l1-holding-back | screens[6].widget.options[3].why | A recorded seed makes the number repeatable, not representative. Picking the seed after seeing the scores i... | correct | wrong option; mean 0.2104, sd 0.0476, min 0.142 at seed 15, check l1.s6.mean-sd; best-of-k is biased low (order statistics) |
| l1-holding-back | screens[6].hints[0].text | Would seed 15 still win if we drew 50 new loans? | correct | hint; mean 0.2104, sd 0.0476, min 0.142 at seed 15, check l1.s6.mean-sd; best-of-k is biased low (order statistics) |
| l1-holding-back | screens[6].hints[1].text | The highlighted bar is the minimum of twenty draws. | correct | hint; mean 0.2104, sd 0.0476, min 0.142 at seed 15, check l1.s6.mean-sd; best-of-k is biased low (order statistics) |
| l1-holding-back | screens[6].hints[2].text | Every split is equally valid, so report what they say together: their mean and spread. | correct | hint; mean 0.2104, sd 0.0476, min 0.142 at seed 15, check l1.s6.mean-sd; best-of-k is biased low (order statistics) |
| l1-holding-back | screens[6].feedback.correct | Report all twenty together, or one split fixed before looking. | correct | feedback; mean 0.2104, sd 0.0476, min 0.142 at seed 15, check l1.s6.mean-sd; best-of-k is biased low (order statistics) |
| l1-holding-back | screens[6].feedback.generic | Not quite right. Ask which number a fresh split would most likely give. | correct | feedback; mean 0.2104, sd 0.0476, min 0.142 at seed 15, check l1.s6.mean-sd; best-of-k is biased low (order statistics) |
| l1-holding-back | screens[6].feedback.byKey.min | You reported the best of 20 splits. That number was chosen because it was low, so it is biased low. | correct | feedback line read against its key; mean 0.2104, sd 0.0476, min 0.142 at seed 15, check l1.s6.mean-sd; best-of-k is biased low (order statistics) |
| l1-holding-back | screens[6].feedback.byKey.seed | You leaned on reproducibility. Choosing the seed after seeing the scores is still choosing. | correct | feedback line read against its key; mean 0.2104, sd 0.0476, min 0.142 at seed 15, check l1.s6.mean-sd; best-of-k is biased low (order statistics) |
| l1-holding-back | screens[6].explain.text | The twenty splits average 0.210 with an sd of about 0.05. The minimum, 0.142, is what you get by choosing a... | correct | explain; mean 0.2104, sd 0.0476, min 0.142 at seed 15, check l1.s6.mean-sd; best-of-k is biased low (order statistics) |
| l1-holding-back | screens[6].explain.canvas | canvas: figure, values read into the checks | correct | explain; mean 0.2104, sd 0.0476, min 0.142 at seed 15, check l1.s6.mean-sd; best-of-k is biased low (order statistics) |
| l1-holding-back | screens[7].prose | Now each split holds back only 5 loans. The ten seeds give test MSEs from 0.054 to 0.411. Their sd of 0.11 ... | correct | sd 0.110 against mean 0.200, check l1.s7.sd-half; rotation is k-fold CV (James et al., ISLR ch. 5.1.3) |
| l1-holding-back | screens[7].canvas | canvas: bars figure, values read into the checks | correct | sd 0.110 against mean 0.200, check l1.s7.sd-half; rotation is k-fold CV (James et al., ISLR ch. 5.1.3) |
| l1-holding-back | screens[7].question | A new book has only 40 loans. What is the honest way to measure a model on it? | correct | sd 0.110 against mean 0.200, check l1.s7.sd-half; rotation is k-fold CV (James et al., ISLR ch. 5.1.3) |
| l1-holding-back | screens[7].widget.options[0].text | KEY: Let every loan take a turn in a small test set, and average all the turns | correct | key; sd 0.110 against mean 0.200, check l1.s7.sd-half; rotation is k-fold CV (James et al., ISLR ch. 5.1.3) |
| l1-holding-back | screens[7].widget.options[1].text | Hold back 5 loans once; the number is unbiased | correct | key; sd 0.110 against mean 0.200, check l1.s7.sd-half; rotation is k-fold CV (James et al., ISLR ch. 5.1.3) |
| l1-holding-back | screens[7].widget.options[1].why | Unbiased is not enough. With 5 loans the sd is about half the MSE itself, so one number tells us little. | correct | wrong option; sd 0.110 against mean 0.200, check l1.s7.sd-half; rotation is k-fold CV (James et al., ISLR ch. 5.1.3) |
| l1-holding-back | screens[7].widget.options[2].text | Score the model on the loans it was fitted on | correct | key; sd 0.110 against mean 0.200, check l1.s7.sd-half; rotation is k-fold CV (James et al., ISLR ch. 5.1.3) |
| l1-holding-back | screens[7].widget.options[2].why | You used training error. The model has seen those loans, so its error there is too low. | correct | wrong option; sd 0.110 against mean 0.200, check l1.s7.sd-half; rotation is k-fold CV (James et al., ISLR ch. 5.1.3) |
| l1-holding-back | screens[7].widget.options[3].text | Skip testing: 40 loans is too few to bother | correct | key; sd 0.110 against mean 0.200, check l1.s7.sd-half; rotation is k-fold CV (James et al., ISLR ch. 5.1.3) |
| l1-holding-back | screens[7].widget.options[3].why | Small data is where overfitting bites hardest, so measuring matters more, not less. | correct | wrong option; sd 0.110 against mean 0.200, check l1.s7.sd-half; rotation is k-fold CV (James et al., ISLR ch. 5.1.3) |
| l1-holding-back | screens[7].hints[0].text | The trouble is noise, not bias. | correct | hint; sd 0.110 against mean 0.200, check l1.s7.sd-half; rotation is k-fold CV (James et al., ISLR ch. 5.1.3) |
| l1-holding-back | screens[7].hints[1].text | Each 5-loan test set is tiny, but there are eight disjoint ones in 40 loans. | correct | hint; sd 0.110 against mean 0.200, check l1.s7.sd-half; rotation is k-fold CV (James et al., ISLR ch. 5.1.3) |
| l1-holding-back | screens[7].hints[2].text | If every loan is tested once and the results averaged, all 40 loans count towards the score. | correct | hint; sd 0.110 against mean 0.200, check l1.s7.sd-half; rotation is k-fold CV (James et al., ISLR ch. 5.1.3) |
| l1-holding-back | screens[7].feedback.correct | That is cross-validation, the subject of lesson 2. | correct | feedback; sd 0.110 against mean 0.200, check l1.s7.sd-half; rotation is k-fold CV (James et al., ISLR ch. 5.1.3) |
| l1-holding-back | screens[7].feedback.generic | Not quite right. Look for a way to use every loan for testing. | correct | feedback; sd 0.110 against mean 0.200, check l1.s7.sd-half; rotation is k-fold CV (James et al., ISLR ch. 5.1.3) |
| l1-holding-back | screens[7].explain.text | One 5-loan test set is too noisy to read. Rotating the test rows lets every loan be tested once, so the ave... | correct | explain; sd 0.110 against mean 0.200, check l1.s7.sd-half; rotation is k-fold CV (James et al., ISLR ch. 5.1.3) |
| l1-holding-back | screens[8].prose | A test MSE is the average of $n_{\text{test}}$ squared errors $e_i^2$. An average of independent terms has ... | correct | Casella and Berger ch. 5 (Var of a squared normal is 2 sigma^4); MC l1.s8.mc.sd-formula 0.0406; finite-population factor gives 0.035 |
| l1-holding-back | screens[8].question | What sd does a 200-loan test set give, with $\sigma^2 = 0.2025$? | correct | Casella and Berger ch. 5 (Var of a squared normal is 2 sigma^4); MC l1.s8.mc.sd-formula 0.0406; finite-population factor gives 0.035 |
| l1-holding-back | screens[8].widget.answer | 0.0203 | correct | key; Casella and Berger ch. 5 (Var of a squared normal is 2 sigma^4); MC l1.s8.mc.sd-formula 0.0406; finite-population factor gives 0.035 |
| l1-holding-back | screens[8].widget.accept | 0.0203 ± 0.0005, that is $0.2025\sqrt{2/200}$ | correct | key; Casella and Berger ch. 5 (Var of a squared normal is 2 sigma^4); MC l1.s8.mc.sd-formula 0.0406; finite-population factor gives 0.035 |
| l1-holding-back | screens[8].widget.wrong[0] | same: 0.0405 | correct | slip value recomputed from its named mistake; Casella and Berger ch. 5 (Var of a squared normal is 2 sigma^4); MC l1.s8.mc.sd-formula 0.0406; finite-population factor gives 0.035 |
| l1-holding-back | screens[8].widget.wrong[1] | linear: 0.0101 | correct | slip value recomputed from its named mistake; Casella and Berger ch. 5 (Var of a squared normal is 2 sigma^4); MC l1.s8.mc.sd-formula 0.0406; finite-population factor gives 0.035 |
| l1-holding-back | screens[8].feedback.correct | Four times the test loans, half the spread. | correct | feedback; Casella and Berger ch. 5 (Var of a squared normal is 2 sigma^4); MC l1.s8.mc.sd-formula 0.0406; finite-population factor gives 0.035 |
| l1-holding-back | screens[8].feedback.generic | Not quite right. Put 200 into $\sigma^2\sqrt{2/n}$. | correct | feedback; Casella and Berger ch. 5 (Var of a squared normal is 2 sigma^4); MC l1.s8.mc.sd-formula 0.0406; finite-population factor gives 0.035 |
| l1-holding-back | screens[8].feedback.byKey.same | That is the 50-loan value. Put $n = 200$ under the square root. | correct | feedback line read against its key; Casella and Berger ch. 5 (Var of a squared normal is 2 sigma^4); MC l1.s8.mc.sd-formula 0.0406; finite-population factor gives 0.035 |
| l1-holding-back | screens[8].feedback.byKey.linear | You divided by 4. The sd shrinks with the square root of $n$, so four times the loans halves it. | correct | feedback line read against its key; Casella and Berger ch. 5 (Var of a squared normal is 2 sigma^4); MC l1.s8.mc.sd-formula 0.0406; finite-population factor gives 0.035 |
| l1-holding-back | screens[8].explain.text | $0.2025 \times \sqrt{2/200} = 0.2025 \times 0.1 = 0.0203$. The resplits we saw spread a little less, 0.035 ... | correct | explain; Casella and Berger ch. 5 (Var of a squared normal is 2 sigma^4); MC l1.s8.mc.sd-formula 0.0406; finite-population factor gives 0.035 |
| l1-holding-back | screens[9].prose | A project log lists events as `(action, rows)` pairs, such as `('fit', 'train')` or `('score', 'val')`. The... | correct | pure-Python rule; own mutants first fail tests 3 and 4, check l1.s9.byKey |
| l1-holding-back | screens[9].canvas | canvas: Touched: the test rows were scored before the final score. | correct | pure-Python rule; own mutants first fail tests 3 and 4, check l1.s9.byKey |
| l1-holding-back | screens[9].question | Complete `is_touched(log)`. | correct | pure-Python rule; own mutants first fail tests 3 and 4, check l1.s9.byKey |
| l1-holding-back | screens[9].widget.starter | code starter (3 lines) | correct | starter fails (grade-all --code); pure-Python rule; own mutants first fail tests 3 and 4, check l1.s9.byKey |
| l1-holding-back | screens[9].widget.solution | code solution (5 lines) | correct | model solution passes every test; pure-Python rule; own mutants first fail tests 3 and 4, check l1.s9.byKey |
| l1-holding-back | screens[9].widget.tests | 9 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; pure-Python rule; own mutants first fail tests 3 and 4, check l1.s9.byKey |
| l1-holding-back | screens[9].widget.mutants | test 3: no test use counted as touched; test 4: two final scores allowed | correct | mutants first fail at the stated test (grade-all --code); pure-Python rule; own mutants first fail tests 3 and 4, check l1.s9.byKey |
| l1-holding-back | screens[9].widget.how | Check runs 9 hidden tests on short logs, compared exactly. They include an empty log and a log with two fin... | correct | key; pure-Python rule; own mutants first fail tests 3 and 4, check l1.s9.byKey |
| l1-holding-back | screens[9].hints[0].text | Collect every event whose rows are `'test'`. | correct | hint; pure-Python rule; own mutants first fail tests 3 and 4, check l1.s9.byKey |
| l1-holding-back | screens[9].hints[1].text | Zero uses is fine. One use is fine only if its action is `'final'`. | correct | hint; pure-Python rule; own mutants first fail tests 3 and 4, check l1.s9.byKey |
| l1-holding-back | screens[9].hints[2].text | Keep the events whose rows are test. Return True when there are two or more, or one whose action is not final. | correct | hint; pure-Python rule; own mutants first fail tests 3 and 4, check l1.s9.byKey |
| l1-holding-back | screens[9].feedback.correct | Your checker enforces the rule: one look, at the end. | correct | feedback; pure-Python rule; own mutants first fail tests 3 and 4, check l1.s9.byKey |
| l1-holding-back | screens[9].feedback.generic | Some tests failed. `[('fit', 'train'), ('score', 'test'), ('fit', 'train'), ('final', 'test')]` should give... | correct | feedback; pure-Python rule; own mutants first fail tests 3 and 4, check l1.s9.byKey |
| l1-holding-back | screens[9].feedback.byKey.test-3 | A log that never uses the test rows is not touched. That includes the empty log. | correct | feedback line read against its key; pure-Python rule; own mutants first fail tests 3 and 4, check l1.s9.byKey |
| l1-holding-back | screens[9].feedback.byKey.test-4 | Two final scores mean the first was a look before the last one. | correct | feedback line read against its key; pure-Python rule; own mutants first fail tests 3 and 4, check l1.s9.byKey |
| l1-holding-back | screens[9].explain.text | Count the uses of the test rows. None, or exactly one final score, is clean; anything else means the test s... | correct | explain; pure-Python rule; own mutants first fail tests 3 and 4, check l1.s9.byKey |
| l1-holding-back | screens[10].prose | A credit desk keeps the last two years of loans locked until a model is frozen. In March, an analyst scores... | correct | a set that guided a choice is validation data (ESL 7.2) |
| l1-holding-back | screens[10].question | What are the locked years now? | correct | a set that guided a choice is validation data (ESL 7.2) |
| l1-holding-back | screens[10].widget.options[0].text | KEY: A validation set: they helped choose the features, so the desk needs a new untouched test set | correct | key; a set that guided a choice is validation data (ESL 7.2) |
| l1-holding-back | screens[10].widget.options[1].text | Still a test set, because she looked only once before changing the model | correct | key; a set that guided a choice is validation data (ESL 7.2) |
| l1-holding-back | screens[10].widget.options[1].why | You counted looks, not uses. One look that changes the model is enough to make those years part of the choo... | correct | wrong option; a set that guided a choice is validation data (ESL 7.2) |
| l1-holding-back | screens[10].widget.options[2].text | Still a test set, as long as she reports only the second score | correct | key; a set that guided a choice is validation data (ESL 7.2) |
| l1-holding-back | screens[10].widget.options[2].why | The second model was picked after seeing the first score. Its score on the same years is no longer clean. | correct | wrong option; a set that guided a choice is validation data (ESL 7.2) |
| l1-holding-back | screens[10].widget.options[3].text | Training data, because the model has been fitted on them | correct | key; a set that guided a choice is validation data (ESL 7.2) |
| l1-holding-back | screens[10].widget.options[3].why | She did not fit on them; she chose with them. Rows that guide a choice are validation rows. | correct | wrong option; a set that guided a choice is validation data (ESL 7.2) |
| l1-holding-back | screens[10].hints[0].text | What did the first score change? | correct | hint; a set that guided a choice is validation data (ESL 7.2) |
| l1-holding-back | screens[10].hints[1].text | Ask whether the final model would be the same if she had never looked. | correct | hint; a set that guided a choice is validation data (ESL 7.2) |
| l1-holding-back | screens[10].hints[2].text | The years influenced which features survived. That is the job of a validation set. | correct | hint; a set that guided a choice is validation data (ESL 7.2) |
| l1-holding-back | screens[10].feedback.correct | The locked years became validation data the moment they changed the model. | correct | feedback; a set that guided a choice is validation data (ESL 7.2) |
| l1-holding-back | screens[10].feedback.generic | Not quite right. Ask whether the locked years influenced the final model. | correct | feedback; a set that guided a choice is validation data (ESL 7.2) |
| l1-holding-back | screens[10].explain.text | Her look led to a change, so the locked years now carry information into the model. Their score is no longe... | correct | explain; a set that guided a choice is validation data (ESL 7.2) |
| l1-holding-back | screens[11].prose | A research note says “test Sharpe 1.4 (best of 20 splits)”. Suppose the signal’s test Sharpe across splits ... | correct | David and Nagaraja, Order Statistics ch. 4, by quadrature in script: E max of 20 = 1.8675; 0.6 + 1.87 x 0.4 = 1.348 |
| l1-holding-back | screens[11].question | What best-of-20 Sharpe would a signal with a true Sharpe of 0.6 typically show? | correct | David and Nagaraja, Order Statistics ch. 4, by quadrature in script: E max of 20 = 1.8675; 0.6 + 1.87 x 0.4 = 1.348 |
| l1-holding-back | screens[11].widget.answer | 1.35 | correct | key; David and Nagaraja, Order Statistics ch. 4, by quadrature in script: E max of 20 = 1.8675; 0.6 + 1.87 x 0.4 = 1.348 |
| l1-holding-back | screens[11].widget.accept | 1.35 ± 0.01, that is $0.6 + 1.87 \times 0.4$ | correct | key; David and Nagaraja, Order Statistics ch. 4, by quadrature in script: E max of 20 = 1.8675; 0.6 + 1.87 x 0.4 = 1.348 |
| l1-holding-back | screens[11].widget.wrong[0] | mean: 0.6 | correct | slip value recomputed from its named mistake; David and Nagaraja, Order Statistics ch. 4, by quadrature in script: E max of 20 = 1.8675; 0.6 + 1.87 x 0.4 = 1.348 |
| l1-holding-back | screens[11].widget.wrong[1] | nosd: 2.47 | correct | slip value recomputed from its named mistake; David and Nagaraja, Order Statistics ch. 4, by quadrature in script: E max of 20 = 1.8675; 0.6 + 1.87 x 0.4 = 1.348 |
| l1-holding-back | screens[11].hints[0].text | Start from the mean and add some sds. | correct | hint; David and Nagaraja, Order Statistics ch. 4, by quadrature in script: E max of 20 = 1.8675; 0.6 + 1.87 x 0.4 = 1.348 |
| l1-holding-back | screens[11].hints[1].text | The best of 20 sits 1.87 sds up. | correct | hint; David and Nagaraja, Order Statistics ch. 4, by quadrature in script: E max of 20 = 1.8675; 0.6 + 1.87 x 0.4 = 1.348 |
| l1-holding-back | screens[11].hints[2].text | $0.6 + 1.87 \times 0.4$. | correct | hint; David and Nagaraja, Order Statistics ch. 4, by quadrature in script: E max of 20 = 1.8675; 0.6 + 1.87 x 0.4 = 1.348 |
| l1-holding-back | screens[11].feedback.correct | About 1.35: the note’s 1.4 is what a 0.6 signal shows as its best of 20. | correct | feedback; David and Nagaraja, Order Statistics ch. 4, by quadrature in script: E max of 20 = 1.8675; 0.6 + 1.87 x 0.4 = 1.348 |
| l1-holding-back | screens[11].feedback.generic | Not quite right. Add 1.87 sds of 0.4 to the mean of 0.6. | correct | feedback; David and Nagaraja, Order Statistics ch. 4, by quadrature in script: E max of 20 = 1.8675; 0.6 + 1.87 x 0.4 = 1.348 |
| l1-holding-back | screens[11].feedback.byKey.mean | That is the typical split. The note reports the best of 20, which sits well above it. | correct | feedback line read against its key; David and Nagaraja, Order Statistics ch. 4, by quadrature in script: E max of 20 = 1.8675; 0.6 + 1.87 x 0.4 = 1.348 |
| l1-holding-back | screens[11].feedback.byKey.nosd | You added 1.87 itself. Multiply by the sd, 0.4, first. | correct | feedback line read against its key; David and Nagaraja, Order Statistics ch. 4, by quadrature in script: E max of 20 = 1.8675; 0.6 + 1.87 x 0.4 = 1.348 |
| l1-holding-back | screens[11].explain.text | $0.6 + 1.87 \times 0.4 = 1.35$. A headline of 1.4 is what selection alone gives a 0.6 signal. Ask for all 2... | correct | explain; David and Nagaraja, Order Statistics ch. 4, by quadrature in script: E max of 20 = 1.8675; 0.6 + 1.87 x 0.4 = 1.348 |
| l1-holding-back | summary.ideas | ["One random split gives one noisy draw of a model’s error; resplit and it moves.", "Training rows fit, val... | correct | summary of the screens above |
| l1-holding-back | summary.formula.name | Spread of a test MSE | correct | summary of the screens above |
| l1-holding-back | summary.formula.tex | \text{sd}(\widehat{\text{MSE}}) \approx \sigma^2\sqrt{2/n_{\text{test}}} | correct | summary of the screens above |
| l1-holding-back | summary.formula.note | Four times the test rows halves the spread. | correct | summary of the screens above |
| l1-holding-back | summary.trap | Reporting the best of several random splits, or letting the test set choose anything. | correct | summary of the screens above |
| l1-holding-back | quiz[0].prose | You try five feature sets and pick the one with the best validation MSE, 0.19. You put “expected MSE 0.19” ... | correct | minimum of five validation scores is biased low (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l1-holding-back | quiz[0].question | What is wrong with the model card? | correct | minimum of five validation scores is biased low (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l1-holding-back | quiz[0].widget.options[0].text | KEY: 0.19 helped choose the model, so it is biased low; the expected MSE needs the untouched test set | correct | key; minimum of five validation scores is biased low (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l1-holding-back | quiz[0].widget.options[1].text | Nothing: the validation rows were not used for fitting | correct | key; minimum of five validation scores is biased low (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l1-holding-back | quiz[0].widget.options[1].why | Not fitting on them is not enough. The validation score picked the winner, so the winner’s score there flat... | correct | wrong option; minimum of five validation scores is biased low (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l1-holding-back | quiz[0].widget.options[2].text | It should report the training MSE instead | correct | key; minimum of five validation scores is biased low (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l1-holding-back | quiz[0].widget.options[2].why | Training MSE is lower still and more biased. The honest number comes from rows used for neither job. | correct | wrong option; minimum of five validation scores is biased low (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l1-holding-back | quiz[0].feedback.correct | The validation score did the choosing; the test set does the reporting. | correct | feedback; minimum of five validation scores is biased low (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l1-holding-back | quiz[0].feedback.generic | Not quite right. Ask which job the validation rows did. | correct | feedback; minimum of five validation scores is biased low (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l1-holding-back | quiz[0].explain.text | The validation MSE of the winner is the lowest of five noisy numbers. One evaluation on the test set gives ... | correct | explain; minimum of five validation scores is biased low (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l1-holding-back | quiz[1].prose | A book of 500 loans is split 70/15/15 into training, validation and test. | correct | 0.15 x 500 = 75 |
| l1-holding-back | quiz[1].question | How many loans are in the test set? | correct | 0.15 x 500 = 75 |
| l1-holding-back | quiz[1].widget.answer | 75 | correct | key; 0.15 x 500 = 75 |
| l1-holding-back | quiz[1].widget.wrong[0] | train: 350 | correct | slip value recomputed from its named mistake; 0.15 x 500 = 75 |
| l1-holding-back | quiz[1].widget.wrong[1] | both: 150 | correct | slip value recomputed from its named mistake; 0.15 x 500 = 75 |
| l1-holding-back | quiz[1].feedback.correct | 15% of 500 is 75. | correct | feedback; 0.15 x 500 = 75 |
| l1-holding-back | quiz[1].feedback.generic | Not quite right. Take 15% of 500. | correct | feedback; 0.15 x 500 = 75 |
| l1-holding-back | quiz[1].feedback.byKey.train | That is the training set, 70%. | correct | feedback line read against its key; 0.15 x 500 = 75 |
| l1-holding-back | quiz[1].feedback.byKey.both | You added validation and test together. The test set alone is 15%. | correct | feedback line read against its key; 0.15 x 500 = 75 |
| l1-holding-back | quiz[1].explain.text | Training holds 350 loans, validation 75 and test 75. | correct | explain; 0.15 x 500 = 75 |
| l1-holding-back | quiz[2].prose | A notebook calls `train_test_split(X, y, test_size=0.2)` with no `random_state`. | correct | reproducibility; an unseeded split is still a fair draw |
| l1-holding-back | quiz[2].question | Why should the seed be recorded? | correct | reproducibility; an unseeded split is still a fair draw |
| l1-holding-back | quiz[2].widget.options[0].text | KEY: So the exact split can be rebuilt, and nobody can quietly rerun until the score looks good | correct | key; reproducibility; an unseeded split is still a fair draw |
| l1-holding-back | quiz[2].widget.options[1].text | Because a fixed seed gives a lower test MSE | correct | key; reproducibility; an unseeded split is still a fair draw |
| l1-holding-back | quiz[2].widget.options[1].why | A seed makes the split repeatable; it does not make it better. Some seeds give lower scores purely by luck. | correct | wrong option; reproducibility; an unseeded split is still a fair draw |
| l1-holding-back | quiz[2].widget.options[2].text | Because an unseeded split is biased | correct | key; reproducibility; an unseeded split is still a fair draw |
| l1-holding-back | quiz[2].widget.options[2].why | Each random split is fair. The problem is that an unrecorded one cannot be checked or repeated. | correct | wrong option; reproducibility; an unseeded split is still a fair draw |
| l1-holding-back | quiz[2].feedback.correct | The recorded seed is the receipt for the split. | correct | feedback; reproducibility; an unseeded split is still a fair draw |
| l1-holding-back | quiz[2].feedback.generic | Not quite right. Think about a reviewer trying to repeat your number. | correct | feedback; reproducibility; an unseeded split is still a fair draw |
| l1-holding-back | quiz[2].explain.text | Without the seed, every rerun gives a new split and a new score. Recording it makes the result checkable an... | correct | explain; reproducibility; an unseeded split is still a fair draw |
| l1-holding-back | quiz[3].prose | With $\sigma^2 = 0.2025$, the test MSE has sd about $\sigma^2\sqrt{2/n_{\text{test}}}$. | correct | n = 2 sigma^4 / 0.01^2 = 820.1, check l1.q4 |
| l1-holding-back | quiz[3].question | How many test loans give an sd of 0.01? | correct | n = 2 sigma^4 / 0.01^2 = 820.1, check l1.q4 |
| l1-holding-back | quiz[3].widget.answer | 820 | correct | key; n = 2 sigma^4 / 0.01^2 = 820.1, check l1.q4 |
| l1-holding-back | quiz[3].widget.accept | 820 ± 5, from $n = 2\sigma^4/0.01^2$ | correct | key; n = 2 sigma^4 / 0.01^2 = 820.1, check l1.q4 |
| l1-holding-back | quiz[3].widget.wrong[0] | sq: 29 | correct | slip value recomputed from its named mistake; n = 2 sigma^4 / 0.01^2 = 820.1, check l1.q4 |
| l1-holding-back | quiz[3].feedback.correct | About 820 loans. | correct | feedback; n = 2 sigma^4 / 0.01^2 = 820.1, check l1.q4 |
| l1-holding-back | quiz[3].feedback.generic | Not quite right. Solve $0.2025\sqrt{2/n} = 0.01$ for $n$. | correct | feedback; n = 2 sigma^4 / 0.01^2 = 820.1, check l1.q4 |
| l1-holding-back | quiz[3].feedback.byKey.sq | You forgot to square. $\sqrt{2/n} = 0.01/0.2025$, so $n = 2/(0.0494)^2$. | correct | feedback line read against its key; n = 2 sigma^4 / 0.01^2 = 820.1, check l1.q4 |
| l1-holding-back | quiz[3].explain.text | $\sqrt{2/n} = 0.01/0.2025 = 0.0494$, so $2/n = 0.00244$ and $n \approx 820$. Quartering the noise from 0.04... | correct | explain; n = 2 sigma^4 / 0.01^2 = 820.1, check l1.q4 |
| l10-scaling-with-future | title | Scaling with future data | correct | matches the lesson's content |
| l10-scaling-with-future | objectives | ["Fit preprocessing inside each fold with a pipeline.", "Tell small unsupervised leaks from large ones that... | correct | matches the lesson's content |
| l10-scaling-with-future | screens[0].prose | Ten days of trading volume for one share, in £m. A colleague standardises it with `StandardScaler().fit(X)`... | correct | 285/10 = 28.5, 161/7 = 23.0 |
| l10-scaling-with-future | screens[0].canvas | canvas: The scaler's mean is $285 / 10 = 28.5$. | correct | 285/10 = 28.5, 161/7 = 23.0 |
| l10-scaling-with-future | screens[0].question | Tap every day whose value the training step had no right to see. | correct | 285/10 = 28.5, 161/7 = 23.0 |
| l10-scaling-with-future | screens[0].widget.answer | ["c8", "c9", "c10"] | correct | key; 285/10 = 28.5, 161/7 = 23.0 |
| l10-scaling-with-future | screens[0].widget.wrong[0] | every: ['c1', 'c2', 'c3', 'c4', 'c5', 'c6', 'c7', 'c8', 'c9', 'c10'] | correct | slip value recomputed from its named mistake; 285/10 = 28.5, 161/7 = 23.0 |
| l10-scaling-with-future | screens[0].hints[0].text | Which days are meant to be unseen until the test? | correct | hint; 285/10 = 28.5, 161/7 = 23.0 |
| l10-scaling-with-future | screens[0].hints[1].text | The test days are 8 to 10. | correct | hint; 285/10 = 28.5, 161/7 = 23.0 |
| l10-scaling-with-future | screens[0].hints[2].text | The mean of 28.5 adds in days 8, 9 and 10. Tap those three. | correct | hint; 285/10 = 28.5, 161/7 = 23.0 |
| l10-scaling-with-future | screens[0].feedback.correct | Days 8 to 10 reached the training rows through the mean. | correct | feedback; 285/10 = 28.5, 161/7 = 23.0 |
| l10-scaling-with-future | screens[0].feedback.generic | Not quite right. Tap the days the model is tested on: their values went into the scaler's mean. | correct | feedback; 285/10 = 28.5, 161/7 = 23.0 |
| l10-scaling-with-future | screens[0].feedback.byKey.every | You tapped every day the mean used. Days 1 to 7 are training days, so the training step may see them. | correct | feedback line read against its key; 285/10 = 28.5, 161/7 = 23.0 |
| l10-scaling-with-future | screens[0].feedback.byKey.c1 | Day 1 is a training day. Training may use it. | correct | feedback line read against its key; 285/10 = 28.5, 161/7 = 23.0 |
| l10-scaling-with-future | screens[0].feedback.byKey.c8 | You left out day 8. It is a test day, and its 41 went into the mean. | correct | feedback line read against its key; 285/10 = 28.5, 161/7 = 23.0 |
| l10-scaling-with-future | screens[0].explain.text | The training days alone have mean $161 / 7 = 23.0$. Scaling with 28.5 pulls in the three busy test days, so... | correct | explain; 285/10 = 28.5, 161/7 = 23.0 |
| l10-scaling-with-future | screens[0].explain.canvas | canvas: figure, values read into the checks | correct | explain; 285/10 = 28.5, 161/7 = 23.0 |
| l10-scaling-with-future | screens[1].prose | Each dot is one day's volume. Days 8 to 10 are the test days. Drag day 8 and watch both means: the one the ... | correct | 19/10 = 1.9 |
| l10-scaling-with-future | screens[1].canvas | canvas: number-line figure, values read into the checks | correct | 19/10 = 1.9 |
| l10-scaling-with-future | screens[1].question | Drag day 8 from 41 to 60. How far does the full-sample mean move? | correct | 19/10 = 1.9 |
| l10-scaling-with-future | screens[1].widget.answer | 1.9 | correct | key; 19/10 = 1.9 |
| l10-scaling-with-future | screens[1].widget.accept | 1.9: the mean goes from 28.5 to 30.4. | correct | key; 19/10 = 1.9 |
| l10-scaling-with-future | screens[1].widget.wrong[0] | nineteen: 19 | correct | slip value recomputed from its named mistake; 19/10 = 1.9 |
| l10-scaling-with-future | screens[1].widget.wrong[1] | zero: 0 | correct | slip value recomputed from its named mistake; 19/10 = 1.9 |
| l10-scaling-with-future | screens[1].widget.wrong[2] | level: 30.4 | correct | slip value recomputed from its named mistake; 19/10 = 1.9 |
| l10-scaling-with-future | screens[1].feedback.correct | A test value moved the scaler by 1.9. | correct | feedback; 19/10 = 1.9 |
| l10-scaling-with-future | screens[1].feedback.generic | Not quite right. Read the full-sample mean before and after the drag, and subtract. | correct | feedback; 19/10 = 1.9 |
| l10-scaling-with-future | screens[1].feedback.byKey.nineteen | That is how far day 8 moved. The mean moves a tenth of that, since day 8 is one of ten days. | correct | feedback line read against its key; 19/10 = 1.9 |
| l10-scaling-with-future | screens[1].feedback.byKey.zero | That is the training mean, which never moves. The full-sample mean does. | correct | feedback line read against its key; 19/10 = 1.9 |
| l10-scaling-with-future | screens[1].explain.text | The full-sample mean rises from 28.5 to 30.4: a change in the future moved a number used to train. The trai... | correct | explain; 19/10 = 1.9 |
| l10-scaling-with-future | screens[1].explain.canvas | canvas: figure, values read into the checks | correct | explain; 19/10 = 1.9 |
| l10-scaling-with-future | screens[2].prose | Fitting a transform on rows the model is later tested on is **preprocessing leakage**. Measure it. `make_sh... | correct | graded; pairs in the tests |
| l10-scaling-with-future | screens[2].canvas | canvas: The leaky scaler fits on all 200 days; the clean one on days 1 to 140. | correct | graded; pairs in the tests |
| l10-scaling-with-future | screens[2].question | Complete `scale_leak_gap` so it returns the test MSE with each scaler, leaky first. | correct | graded; pairs in the tests |
| l10-scaling-with-future | screens[2].widget.starter | code starter (14 lines) | correct | starter fails (grade-all --code); graded; pairs in the tests |
| l10-scaling-with-future | screens[2].widget.solution | code solution (14 lines) | correct | model solution passes every test; graded; pairs in the tests |
| l10-scaling-with-future | screens[2].widget.tests | 7 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; graded; pairs in the tests |
| l10-scaling-with-future | screens[2].widget.how | Check runs 7 hidden tests on datasets from `make_shift(seed, n, p)`, which is already defined. Each compare... | correct | key; graded; pairs in the tests |
| l10-scaling-with-future | screens[2].hints[0].text | Each `fit` decides which rows the scaler learns its mean and spread from. | correct | hint; graded; pairs in the tests |
| l10-scaling-with-future | screens[2].hints[1].text | The leaky scaler sees `X`; the clean one sees `X[:n_train]`. | correct | hint; graded; pairs in the tests |
| l10-scaling-with-future | screens[2].hints[2].text | `StandardScaler().fit(X)` for leaky and `StandardScaler().fit(X[:n_train])` for clean. | correct | hint; graded; pairs in the tests |
| l10-scaling-with-future | screens[2].feedback.correct | On seed 2: leaky 4.1647, clean 4.19. | correct | feedback; graded; pairs in the tests |
| l10-scaling-with-future | screens[2].feedback.generic | Some tests failed. Fit the leaky scaler on `X` and the clean one on `X[:n_train]`. | correct | feedback; graded; pairs in the tests |
| l10-scaling-with-future | screens[2].feedback.byKey.test-1 | Your pair differs from (4.1647, 4.19) on seed 2. Check that the clean scaler is fitted on `X[:n_train]` only. | correct | feedback line read against its key; graded; pairs in the tests |
| l10-scaling-with-future | screens[2].explain.text | The leak cuts seed 2's MSE from 4.19 to 4.1647, under 1%; seeds 1, 4 and 5 get slightly worse. A scaler lea... | correct | explain; graded; pairs in the tests |
| l10-scaling-with-future | screens[3].prose | Here is a colleague's research pipeline, step by step. Every step before the split sees all rows, test rows... | correct | a fitted step before the split sees test rows (ESL 7.10.2) |
| l10-scaling-with-future | screens[3].canvas | canvas: graph figure, values read into the checks | correct | a fitted step before the split sees test rows (ESL 7.10.2) |
| l10-scaling-with-future | screens[3].question | Tap the step that is in the wrong place. | correct | a fitted step before the split sees test rows (ESL 7.10.2) |
| l10-scaling-with-future | screens[3].widget.answer | ["fill"] | correct | key; a fitted step before the split sees test rows (ESL 7.10.2) |
| l10-scaling-with-future | screens[3].hints[0].text | Which steps before the split learn a number from the data? | correct | hint; a fitted step before the split sees test rows (ESL 7.10.2) |
| l10-scaling-with-future | screens[3].hints[1].text | A log uses only the row itself. A median is learned from rows. | correct | hint; a fitted step before the split sees test rows (ESL 7.10.2) |
| l10-scaling-with-future | screens[3].hints[2].text | The median fill learns one number per column from all rows, test rows included. It belongs after the split. | correct | hint; a fitted step before the split sees test rows (ESL 7.10.2) |
| l10-scaling-with-future | screens[3].feedback.correct | The median fill learns from all rows, so it must move inside the fold. | correct | feedback; a fitted step before the split sees test rows (ESL 7.10.2) |
| l10-scaling-with-future | screens[3].feedback.generic | Not quite right. Look for a step before the split that learns a number from many rows. | correct | feedback; a fitted step before the split sees test rows (ESL 7.10.2) |
| l10-scaling-with-future | screens[3].feedback.byKey.log | A log has no fitted parameters: each row's log uses that row alone. It is safe anywhere, even before the sp... | correct | feedback line read against its key; a fitted step before the split sees test rows (ESL 7.10.2) |
| l10-scaling-with-future | screens[3].feedback.byKey.scale | That scaler is fitted on the training fold, after the split. It is in the right place. | correct | feedback line read against its key; a fitted step before the split sees test rows (ESL 7.10.2) |
| l10-scaling-with-future | screens[3].feedback.byKey.load | Loading prices learns nothing from the rows. The problem is a step that does. | correct | feedback line read against its key; a fitted step before the split sees test rows (ESL 7.10.2) |
| l10-scaling-with-future | screens[3].feedback.byKey.split | The split is the dividing line. The problem is a step before it that learns from every row. | correct | feedback line read against its key; a fitted step before the split sees test rows (ESL 7.10.2) |
| l10-scaling-with-future | screens[3].feedback.byKey.fit | The model is fitted on the training fold. It is in the right place. | correct | feedback line read against its key; a fitted step before the split sees test rows (ESL 7.10.2) |
| l10-scaling-with-future | screens[3].explain.text | The median fill learns one number per column from all rows, so test rows decide what fills training gaps. M... | correct | explain; a fitted step before the split sees test rows (ESL 7.10.2) |
| l10-scaling-with-future | screens[3].explain.canvas | canvas: figure, values read into the checks | correct | explain; a fitted step before the split sees test rows (ESL 7.10.2) |
| l10-scaling-with-future | screens[4].prose | A `Pipeline` chains steps into one estimator. Hand it to `cross_val_score` and every step is refitted on ea... | correct | Pipeline in cross_val_score refits per fold (scikit-learn 1.6.1, run in script; graded) |
| l10-scaling-with-future | screens[4].canvas | canvas: console figure, values read into the checks | correct | Pipeline in cross_val_score refits per fold (scikit-learn 1.6.1, run in script; graded) |
| l10-scaling-with-future | screens[4].question | Complete `pipeline_cv` so it returns the walk-forward test MSE of a scaled ridge model. | correct | Pipeline in cross_val_score refits per fold (scikit-learn 1.6.1, run in script; graded) |
| l10-scaling-with-future | screens[4].widget.starter | code starter (12 lines) | correct | starter fails (grade-all --code); Pipeline in cross_val_score refits per fold (scikit-learn 1.6.1, run in script; graded) |
| l10-scaling-with-future | screens[4].widget.solution | code solution (13 lines) | correct | model solution passes every test; Pipeline in cross_val_score refits per fold (scikit-learn 1.6.1, run in script; graded) |
| l10-scaling-with-future | screens[4].widget.tests | 5 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; Pipeline in cross_val_score refits per fold (scikit-learn 1.6.1, run in script; graded) |
| l10-scaling-with-future | screens[4].widget.how | Check runs 5 hidden tests on `make_shift(seed, n)` data, which is already defined. Each mean MSE is compare... | correct | key; Pipeline in cross_val_score refits per fold (scikit-learn 1.6.1, run in script; graded) |
| l10-scaling-with-future | screens[4].hints[0].text | A Pipeline takes a list of (name, step) pairs. | correct | hint; Pipeline in cross_val_score refits per fold (scikit-learn 1.6.1, run in script; graded) |
| l10-scaling-with-future | screens[4].hints[1].text | The steps are `StandardScaler()` and then `Ridge()`. | correct | hint; Pipeline in cross_val_score refits per fold (scikit-learn 1.6.1, run in script; graded) |
| l10-scaling-with-future | screens[4].hints[2].text | `pipe = Pipeline([("scale", StandardScaler()), ("model", Ridge())])`. | correct | hint; Pipeline in cross_val_score refits per fold (scikit-learn 1.6.1, run in script; graded) |
| l10-scaling-with-future | screens[4].feedback.correct | Each fold's scaler saw only that fold's past. | correct | feedback; Pipeline in cross_val_score refits per fold (scikit-learn 1.6.1, run in script; graded) |
| l10-scaling-with-future | screens[4].feedback.generic | Some tests failed. Build the pipeline from `StandardScaler()` then `Ridge()`, and pass it to `cross_val_sco... | correct | feedback; Pipeline in cross_val_score refits per fold (scikit-learn 1.6.1, run in script; graded) |
| l10-scaling-with-future | screens[4].feedback.byKey.test-1 | Your MSE on seed 1 is not 5.8329. Check that you pass the pipeline itself, not data you scaled first. | correct | feedback line read against its key; Pipeline in cross_val_score refits per fold (scikit-learn 1.6.1, run in script; graded) |
| l10-scaling-with-future | screens[4].explain.text | On seed 1 the walk-forward MSE is 5.8329 over 4 folds. You never call `fit` yourself: `cross_val_score` cal... | correct | explain; Pipeline in cross_val_score refits per fold (scikit-learn 1.6.1, run in script; graded) |
| l10-scaling-with-future | screens[5].prose | Edge case: a log, or a ratio of two columns in one row, has nothing to fit and cannot leak. For steps that ... | correct | selection bar 0.74 reproduced from seeds 1 to 20 (l10.s5.selection-0.74); X-only steps leak about 0 and an encoder fitted on all rows leaks a lot in an own design (l10.s5.qualitative) |
| l10-scaling-with-future | screens[5].canvas | canvas: Scale: 0.00. PCA: 0.00. Target encoding: 0.45. Selection: 0.74. | unverified | the 0.45 for target encoding comes from 20 seeded datasets whose generator is not on the page; direction and rough size hold in an own design (l10.s5.qualitative), the printed value could not be rebuilt blind |
| l10-scaling-with-future | screens[5].question | What do the two large leaks have in common? | correct | selection bar 0.74 reproduced from seeds 1 to 20 (l10.s5.selection-0.74); X-only steps leak about 0 and an encoder fitted on all rows leaks a lot in an own design (l10.s5.qualitative) |
| l10-scaling-with-future | screens[5].widget.options[0].text | KEY: Both look at the target $y$ when they are fitted | correct | key; selection bar 0.74 reproduced from seeds 1 to 20 (l10.s5.selection-0.74); X-only steps leak about 0 and an encoder fitted on all rows leaks a lot in an own design (l10.s5.qualitative) |
| l10-scaling-with-future | screens[5].widget.options[1].text | Both use many columns | correct | key; selection bar 0.74 reproduced from seeds 1 to 20 (l10.s5.selection-0.74); X-only steps leak about 0 and an encoder fitted on all rows leaks a lot in an own design (l10.s5.qualitative) |
| l10-scaling-with-future | screens[5].widget.options[1].why | PCA uses all 50 columns and leaks nothing. The large leaks are the steps that read $y$. | correct | wrong option; selection bar 0.74 reproduced from seeds 1 to 20 (l10.s5.selection-0.74); X-only steps leak about 0 and an encoder fitted on all rows leaks a lot in an own design (l10.s5.qualitative) |
| l10-scaling-with-future | screens[5].widget.options[2].text | Both are models in their own right | correct | key; selection bar 0.74 reproduced from seeds 1 to 20 (l10.s5.selection-0.74); X-only steps leak about 0 and an encoder fitted on all rows leaks a lot in an own design (l10.s5.qualitative) |
| l10-scaling-with-future | screens[5].widget.options[2].why | A scaler and PCA are fitted too. What sets the two large ones apart is that they read the target. | correct | wrong option; selection bar 0.74 reproduced from seeds 1 to 20 (l10.s5.selection-0.74); X-only steps leak about 0 and an encoder fitted on all rows leaks a lot in an own design (l10.s5.qualitative) |
| l10-scaling-with-future | screens[5].widget.options[3].text | Both were run on noise | correct | key; selection bar 0.74 reproduced from seeds 1 to 20 (l10.s5.selection-0.74); X-only steps leak about 0 and an encoder fitted on all rows leaks a lot in an own design (l10.s5.qualitative) |
| l10-scaling-with-future | screens[5].widget.options[3].why | Running on noise does not cause a leak. Target encoding and selection read the labels, test labels included. | correct | wrong option; selection bar 0.74 reproduced from seeds 1 to 20 (l10.s5.selection-0.74); X-only steps leak about 0 and an encoder fitted on all rows leaks a lot in an own design (l10.s5.qualitative) |
| l10-scaling-with-future | screens[5].hints[0].text | What does a scaler or PCA learn from? What does a target encoder learn from? | correct | hint; selection bar 0.74 reproduced from seeds 1 to 20 (l10.s5.selection-0.74); X-only steps leak about 0 and an encoder fitted on all rows leaks a lot in an own design (l10.s5.qualitative) |
| l10-scaling-with-future | screens[5].hints[1].text | Scaling and PCA use $X$ only. The other two need $y$. | correct | hint; selection bar 0.74 reproduced from seeds 1 to 20 (l10.s5.selection-0.74); X-only steps leak about 0 and an encoder fitted on all rows leaks a lot in an own design (l10.s5.qualitative) |
| l10-scaling-with-future | screens[5].hints[2].text | Target encoding averages $y$ by group; selection ranks columns by their correlation with $y$. Both saw the ... | correct | hint; selection bar 0.74 reproduced from seeds 1 to 20 (l10.s5.selection-0.74); X-only steps leak about 0 and an encoder fitted on all rows leaks a lot in an own design (l10.s5.qualitative) |
| l10-scaling-with-future | screens[5].feedback.correct | A step fitted on the labels leaks the labels. | correct | feedback; selection bar 0.74 reproduced from seeds 1 to 20 (l10.s5.selection-0.74); X-only steps leak about 0 and an encoder fitted on all rows leaks a lot in an own design (l10.s5.qualitative) |
| l10-scaling-with-future | screens[5].feedback.generic | Not quite right. Ask which steps need $y$ to be fitted. | correct | feedback; selection bar 0.74 reproduced from seeds 1 to 20 (l10.s5.selection-0.74); X-only steps leak about 0 and an encoder fitted on all rows leaks a lot in an own design (l10.s5.qualitative) |
| l10-scaling-with-future | screens[5].feedback.byKey.many | PCA uses all 50 columns and still leaks nothing here. Look at which steps read $y$. | correct | feedback line read against its key; selection bar 0.74 reproduced from seeds 1 to 20 (l10.s5.selection-0.74); X-only steps leak about 0 and an encoder fitted on all rows leaks a lot in an own design (l10.s5.qualitative) |
| l10-scaling-with-future | screens[5].explain.text | Scaling and PCA learn from $X$ alone, and on these data their leaks round to 0.00. Target encoding and sele... | correct | explain; selection bar 0.74 reproduced from seeds 1 to 20 (l10.s5.selection-0.74); X-only steps leak about 0 and an encoder fitted on all rows leaks a lot in an own design (l10.s5.qualitative) |
| l10-scaling-with-future | screens[5].explain.canvas | canvas: figure, values read into the checks | correct | explain; selection bar 0.74 reproduced from seeds 1 to 20 (l10.s5.selection-0.74); X-only steps leak about 0 and an encoder fitted on all rows leaks a lot in an own design (l10.s5.qualitative) |
| l10-scaling-with-future | screens[6].prose | A colleague has 100 rows and 500 candidate signals, all of them noise. They keep the 10 most correlated wit... | correct | 0.403 and -0.005 reproduced; ESL 7.10.2 (wrong way to do CV) |
| l10-scaling-with-future | screens[6].canvas | canvas: console figure, values read into the checks | correct | 0.403 and -0.005 reproduced; ESL 7.10.2 (wrong way to do CV) |
| l10-scaling-with-future | screens[6].question | What $R^2$ should they expect on new data? | correct | 0.403 and -0.005 reproduced; ESL 7.10.2 (wrong way to do CV) |
| l10-scaling-with-future | screens[6].widget.options[0].text | KEY: About 0 or below | correct | key; 0.403 and -0.005 reproduced; ESL 7.10.2 (wrong way to do CV) |
| l10-scaling-with-future | screens[6].widget.options[1].text | About 0.40: cross-validation measured it | correct | key; 0.403 and -0.005 reproduced; ESL 7.10.2 (wrong way to do CV) |
| l10-scaling-with-future | screens[6].widget.options[1].why | You trusted `cross_val_score`. The 10 columns were chosen using every row's label, so each test fold helped... | correct | wrong option; 0.403 and -0.005 reproduced; ESL 7.10.2 (wrong way to do CV) |
| l10-scaling-with-future | screens[6].widget.options[2].text | About 0.2: a haircut for optimism | correct | key; 0.403 and -0.005 reproduced; ESL 7.10.2 (wrong way to do CV) |
| l10-scaling-with-future | screens[6].widget.options[2].why | There is nothing to haircut. The data are noise; any positive score came from the choice of columns. | correct | wrong option; 0.403 and -0.005 reproduced; ESL 7.10.2 (wrong way to do CV) |
| l10-scaling-with-future | screens[6].widget.options[3].text | Higher with more data | correct | key; 0.403 and -0.005 reproduced; ESL 7.10.2 (wrong way to do CV) |
| l10-scaling-with-future | screens[6].widget.options[3].why | More rows of noise give the same nothing. The 0.403 came from choosing columns on the labels. | correct | wrong option; 0.403 and -0.005 reproduced; ESL 7.10.2 (wrong way to do CV) |
| l10-scaling-with-future | screens[6].hints[0].text | Which rows' labels did `SelectKBest` use? | correct | hint; 0.403 and -0.005 reproduced; ESL 7.10.2 (wrong way to do CV) |
| l10-scaling-with-future | screens[6].hints[1].text | The selector was fitted before the folds were made. | correct | hint; 0.403 and -0.005 reproduced; ESL 7.10.2 (wrong way to do CV) |
| l10-scaling-with-future | screens[6].hints[2].text | All 100 labels picked the 10 columns, so every test fold had a hand in choosing them. With noise, new data ... | correct | hint; 0.403 and -0.005 reproduced; ESL 7.10.2 (wrong way to do CV) |
| l10-scaling-with-future | screens[6].feedback.correct | Selection done once, on all rows, lets every fold's labels pick the features. | correct | feedback; 0.403 and -0.005 reproduced; ESL 7.10.2 (wrong way to do CV) |
| l10-scaling-with-future | screens[6].feedback.generic | Not quite right. Ask when the 10 columns were chosen, and from which labels. | correct | feedback; 0.403 and -0.005 reproduced; ESL 7.10.2 (wrong way to do CV) |
| l10-scaling-with-future | screens[6].feedback.byKey.cv | You trusted `cross_val_score`. The selection ran on all 100 labels before the folds existed, so the test fo... | correct | feedback line read against its key; 0.403 and -0.005 reproduced; ESL 7.10.2 (wrong way to do CV) |
| l10-scaling-with-future | screens[6].explain.text | With the selection inside each fold, the same data score $-0.005$: nothing, as noise should. Choosing 10 of... | correct | explain; 0.403 and -0.005 reproduced; ESL 7.10.2 (wrong way to do CV) |
| l10-scaling-with-future | screens[6].explain.canvas | canvas: figure, values read into the checks | correct | explain; 0.403 and -0.005 reproduced; ESL 7.10.2 (wrong way to do CV) |
| l10-scaling-with-future | screens[7].prose | Now run both versions yourself. The leaky half is the colleague's code. Write the honest half: put the sele... | correct | graded; see finding on feedback.correct |
| l10-scaling-with-future | screens[7].canvas | canvas: table figure, values read into the checks | correct | graded; see finding on feedback.correct |
| l10-scaling-with-future | screens[7].question | Complete `select_then_cv_vs_cv_then_select` so it returns both mean CV scores, leaky first. | correct | graded; see finding on feedback.correct |
| l10-scaling-with-future | screens[7].widget.starter | code starter (19 lines) | correct | starter fails (grade-all --code); graded; see finding on feedback.correct |
| l10-scaling-with-future | screens[7].widget.solution | code solution (21 lines) | correct | model solution passes every test; graded; see finding on feedback.correct |
| l10-scaling-with-future | screens[7].widget.tests | 8 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; graded; see finding on feedback.correct |
| l10-scaling-with-future | screens[7].widget.how | Check runs 8 hidden tests on noise from `make_noise(seed, n, p)`, which is already defined. Each compares y... | correct | key; graded; see finding on feedback.correct |
| l10-scaling-with-future | screens[7].hints[0].text | The honest version needs the selector and the model in one estimator. | correct | hint; graded; see finding on feedback.correct |
| l10-scaling-with-future | screens[7].hints[1].text | `Pipeline([("select", SelectKBest(f_regression, k=k_features)), ("model", LinearRegression())])`. | correct | hint; graded; see finding on feedback.correct |
| l10-scaling-with-future | screens[7].hints[2].text | Then `honest = cross_val_score(pipe, X, y, cv=cv).mean()`: pass the raw `X`, not `X_k`. | correct | hint; graded; see finding on feedback.correct |
| l10-scaling-with-future | screens[7].feedback.correct | Leaky scores are positive on every seed; honest ones are at or below 0. | wrong | finding 2: hidden test 8 (one column) has a leaky score of -0.06, and the screen's own explain says so |
| l10-scaling-with-future | screens[7].feedback.generic | Some tests failed. Pass the raw `X` to `cross_val_score` with the pipeline, so the selector refits in each ... | correct | feedback; graded; see finding on feedback.correct |
| l10-scaling-with-future | screens[7].feedback.byKey.test-1 | Your honest score on seed 1 is not −0.005. Check that you pass `X`, not `X_k`, to the pipeline. | correct | feedback line read against its key; graded; see finding on feedback.correct |
| l10-scaling-with-future | screens[7].explain.text | On five noise datasets the leaky score runs from 0.14 to 0.40 and the honest one from −0.005 to −0.948. Wit... | correct | explain; graded; see finding on feedback.correct |
| l10-scaling-with-future | screens[7].explain.canvas | canvas: figure, values read into the checks | correct | explain; graded; see finding on feedback.correct |
| l10-scaling-with-future | screens[8].prose | Every leak here had one shape: a `fit` that saw test rows. For each fitted step, $\hat\theta = \hat\theta(\... | correct | only parameter-free steps may run on all rows |
| l10-scaling-with-future | screens[8].question | Which step can safely run once on all rows before the split? | correct | only parameter-free steps may run on all rows |
| l10-scaling-with-future | screens[8].widget.options[0].text | KEY: Taking the log of each price | correct | key; only parameter-free steps may run on all rows |
| l10-scaling-with-future | screens[8].widget.options[1].text | `StandardScaler` | correct | key; only parameter-free steps may run on all rows |
| l10-scaling-with-future | screens[8].widget.options[1].why | A scaler learns a mean and spread from the rows it is fitted on. It belongs in the pipeline. | correct | wrong option; only parameter-free steps may run on all rows |
| l10-scaling-with-future | screens[8].widget.options[2].text | `PCA(n_components=3)` | correct | key; only parameter-free steps may run on all rows |
| l10-scaling-with-future | screens[8].widget.options[2].why | PCA learns its components from the rows it sees. Fitted on all rows, it has seen the test rows. | correct | wrong option; only parameter-free steps may run on all rows |
| l10-scaling-with-future | screens[8].widget.options[3].text | `SelectKBest` | correct | key; only parameter-free steps may run on all rows |
| l10-scaling-with-future | screens[8].widget.options[3].why | Selection reads the labels, so on all rows it is the largest leak on this level. | correct | wrong option; only parameter-free steps may run on all rows |
| l10-scaling-with-future | screens[8].feedback.correct | A log uses each row alone, so it has nothing to learn. | correct | feedback; only parameter-free steps may run on all rows |
| l10-scaling-with-future | screens[8].feedback.generic | Not quite right. Find the step with no fitted parameters. | correct | feedback; only parameter-free steps may run on all rows |
| l10-scaling-with-future | screens[8].feedback.byKey.scale | A scaler learns a mean and spread from the rows it is fitted on. Put it in the pipeline. | correct | feedback line read against its key; only parameter-free steps may run on all rows |
| l10-scaling-with-future | screens[8].explain.text | `np.log(price)` gives the same answer whatever other rows exist, so it cannot leak. Every other step learne... | correct | explain; only parameter-free steps may run on all rows |
| l10-scaling-with-future | screens[9].prose | A desk's feature store prepares signals for a backtest from 2005 to 2024. The research template's rule: eve... | correct | cross-sectional and trailing recipes use nothing later |
| l10-scaling-with-future | screens[9].canvas | canvas: table figure, values read into the checks | correct | cross-sectional and trailing recipes use nothing later |
| l10-scaling-with-future | screens[9].question | Tap every recipe that leaks the future into a 2010 value. | correct | cross-sectional and trailing recipes use nothing later |
| l10-scaling-with-future | screens[9].widget.answer | ["r1", "r4"] | correct | key; cross-sectional and trailing recipes use nothing later |
| l10-scaling-with-future | screens[9].widget.wrong[0] | cross: ['r0', 'r1', 'r4'] | correct | slip value recomputed from its named mistake; cross-sectional and trailing recipes use nothing later |
| l10-scaling-with-future | screens[9].hints[0].text | For a value on a day in 2010, which recipes use data from after that day? | correct | hint; cross-sectional and trailing recipes use nothing later |
| l10-scaling-with-future | screens[9].hints[1].text | A cross-sectional z-score uses only that day's shares. | correct | hint; cross-sectional and trailing recipes use nothing later |
| l10-scaling-with-future | screens[9].hints[2].text | B uses a share's whole history to 2024, and E uses percentiles of the whole panel. Both use years after 2010. | correct | hint; cross-sectional and trailing recipes use nothing later |
| l10-scaling-with-future | screens[9].feedback.correct | B and E learn their numbers from the whole 2005 to 2024 history. | correct | feedback; cross-sectional and trailing recipes use nothing later |
| l10-scaling-with-future | screens[9].feedback.generic | Not quite right. For each recipe, ask whether a 2010 value would change if 2020 data changed. | correct | feedback; cross-sectional and trailing recipes use nothing later |
| l10-scaling-with-future | screens[9].feedback.byKey.cross | Recipe A uses only that day's shares, all known on that day. Across shares is safe; across time is the leak. | correct | feedback line read against its key; cross-sectional and trailing recipes use nothing later |
| l10-scaling-with-future | screens[9].feedback.byKey.r0 | Recipe A uses only that day's shares, all known on that day. Across shares is safe; across time is the leak. | correct | feedback line read against its key; cross-sectional and trailing recipes use nothing later |
| l10-scaling-with-future | screens[9].feedback.byKey.r2 | Ranks across shares on one day use only that day. | correct | feedback line read against its key; cross-sectional and trailing recipes use nothing later |
| l10-scaling-with-future | screens[9].feedback.byKey.r3 | Data up to the day before is known on the day. | correct | feedback line read against its key; cross-sectional and trailing recipes use nothing later |
| l10-scaling-with-future | screens[9].feedback.byKey.r1 | You left out B. Its mean and spread come from 2005 to 2024, so 2010 values know the future. | correct | feedback line read against its key; cross-sectional and trailing recipes use nothing later |
| l10-scaling-with-future | screens[9].feedback.byKey.r4 | You left out E. Its percentiles are learned from the whole panel, years after 2010 included. | correct | feedback line read against its key; cross-sectional and trailing recipes use nothing later |
| l10-scaling-with-future | screens[9].explain.text | A and C use only one day's cross-section, and D only the past, so none can see later data. B and E fit a me... | correct | explain; cross-sectional and trailing recipes use nothing later |
| l10-scaling-with-future | screens[9].explain.canvas | canvas: figure, values read into the checks | correct | explain; cross-sectional and trailing recipes use nothing later |
| l10-scaling-with-future | summary.ideas | ["Any step with a `fit` (scaler, imputer, PCA, encoder, selector) leaks if fitted on rows the model is test... | correct | summary of the screens above |
| l10-scaling-with-future | summary.formula.name | The pipeline rule | correct | summary of the screens above |
| l10-scaling-with-future | summary.formula.tex | \hat{\theta}_{\text{step}} = \hat{\theta}_{\text{step}}(\text{training rows of this fold}) | correct | summary of the screens above |
| l10-scaling-with-future | summary.formula.note | Only a step with nothing to fit, such as a log, may run on all rows. | correct | summary of the screens above |
| l10-scaling-with-future | summary.trap | Choosing features on all rows, then cross-validating: on pure noise it scored 0.403. | correct | summary of the screens above |
| l10-scaling-with-future | quiz[0].prose | Edge case. A colleague fits the scaler on the training rows, then writes `X_test_s = scaler.fit_transform(X... | correct | fit_transform refits on the test rows |
| l10-scaling-with-future | quiz[0].question | Is the test score honest? | correct | fit_transform refits on the test rows |
| l10-scaling-with-future | quiz[0].widget.options[0].text | KEY: No: the test rows are scaled with their own mean and spread | correct | key; fit_transform refits on the test rows |
| l10-scaling-with-future | quiz[0].widget.options[1].text | Yes: the scaler was fitted on training rows first | correct | key; fit_transform refits on the test rows |
| l10-scaling-with-future | quiz[0].widget.options[1].why | `fit_transform` refits it. The test rows were then scaled with test-period statistics. | correct | wrong option; fit_transform refits on the test rows |
| l10-scaling-with-future | quiz[0].widget.options[2].text | Yes, and it is more accurate for the test period | correct | key; fit_transform refits on the test rows |
| l10-scaling-with-future | quiz[0].widget.options[2].why | It uses numbers that were not known until the test period ended. Live, you would not have them. | correct | wrong option; fit_transform refits on the test rows |
| l10-scaling-with-future | quiz[0].widget.options[3].text | Only if the test set is large | correct | key; fit_transform refits on the test rows |
| l10-scaling-with-future | quiz[0].widget.options[3].why | Size does not help: the leak is using test statistics at all. | correct | wrong option; fit_transform refits on the test rows |
| l10-scaling-with-future | quiz[0].feedback.correct | `fit_transform` refits on the test rows. | correct | feedback; fit_transform refits on the test rows |
| l10-scaling-with-future | quiz[0].feedback.generic | Not quite right. Ask which rows the last `fit` saw. | correct | feedback; fit_transform refits on the test rows |
| l10-scaling-with-future | quiz[0].feedback.byKey.yes | `fit_transform` refits the scaler, so the test rows were scaled with their own statistics. | correct | feedback line read against its key; fit_transform refits on the test rows |
| l10-scaling-with-future | quiz[0].explain.text | Use `scaler.transform(X_test)`, which reuses the training mean and spread. Any `fit` on test rows, even aft... | correct | explain; fit_transform refits on the test rows |
| l10-scaling-with-future | quiz[1].prose | With plain `LinearRegression`, scaling on all rows and scaling on training rows give exactly the same test ... | correct | least squares is invariant to affine rescaling; exact equality checked (l10.q-ols) |
| l10-scaling-with-future | quiz[1].question | Why? | correct | least squares is invariant to affine rescaling; exact equality checked (l10.q-ols) |
| l10-scaling-with-future | quiz[1].widget.options[0].text | KEY: Shifting and stretching a column just changes its slope and the intercept to match | correct | key; least squares is invariant to affine rescaling; exact equality checked (l10.q-ols) |
| l10-scaling-with-future | quiz[1].widget.options[1].text | Full-sample scaling never leaks | correct | key; least squares is invariant to affine rescaling; exact equality checked (l10.q-ols) |
| l10-scaling-with-future | quiz[1].widget.options[1].why | It does leak information; this model simply cannot use it. Ridge, kNN and PCA can. | correct | wrong option; least squares is invariant to affine rescaling; exact equality checked (l10.q-ols) |
| l10-scaling-with-future | quiz[1].widget.options[2].text | The two scalers happen to agree | correct | key; least squares is invariant to affine rescaling; exact equality checked (l10.q-ols) |
| l10-scaling-with-future | quiz[1].widget.options[2].why | They give different means and spreads, as on the volume example: 28.5 against 23.0. | correct | wrong option; least squares is invariant to affine rescaling; exact equality checked (l10.q-ols) |
| l10-scaling-with-future | quiz[1].widget.options[3].text | Because the test is cross-validated | correct | key; least squares is invariant to affine rescaling; exact equality checked (l10.q-ols) |
| l10-scaling-with-future | quiz[1].widget.options[3].why | The equality holds on a single split too. It comes from how least squares treats a rescaled column. | correct | wrong option; least squares is invariant to affine rescaling; exact equality checked (l10.q-ols) |
| l10-scaling-with-future | quiz[1].feedback.correct | Least squares undoes any shift and stretch of a column. | correct | feedback; least squares is invariant to affine rescaling; exact equality checked (l10.q-ols) |
| l10-scaling-with-future | quiz[1].feedback.generic | Not quite right. Think about what a least squares slope does when its column is doubled. | correct | feedback; least squares is invariant to affine rescaling; exact equality checked (l10.q-ols) |
| l10-scaling-with-future | quiz[1].feedback.byKey.noleak | It does leak; this model just cannot use what leaked. | correct | feedback line read against its key; least squares is invariant to affine rescaling; exact equality checked (l10.q-ols) |
| l10-scaling-with-future | quiz[1].explain.text | Double a column and its least squares slope halves, so predictions do not change. Ridge penalises slopes, s... | correct | explain; least squares is invariant to affine rescaling; exact equality checked (l10.q-ols) |
| l10-scaling-with-future | quiz[2].prose | A colleague z-scores the label $y$ with its mean and spread over all rows. Then the model is fitted inside ... | correct | ridge and OLS forecasts unchanged, lasso changed (l10.q-target-scale) |
| l10-scaling-with-future | quiz[2].question | Is that a leak? | correct | ridge and OLS forecasts unchanged, lasso changed (l10.q-target-scale) |
| l10-scaling-with-future | quiz[2].widget.options[0].text | KEY: Yes: the test period's mean and spread shaped the training labels | correct | key; ridge and OLS forecasts unchanged, lasso changed (l10.q-target-scale) |
| l10-scaling-with-future | quiz[2].widget.options[1].text | No: only features can leak | correct | key; ridge and OLS forecasts unchanged, lasso changed (l10.q-target-scale) |
| l10-scaling-with-future | quiz[2].widget.options[1].why | Labels pass through fitted steps too. A full-sample mean of $y$ contains the test labels. | correct | wrong option; ridge and OLS forecasts unchanged, lasso changed (l10.q-target-scale) |
| l10-scaling-with-future | quiz[2].widget.options[2].text | No, as long as predictions are scaled back | correct | key; ridge and OLS forecasts unchanged, lasso changed (l10.q-target-scale) |
| l10-scaling-with-future | quiz[2].widget.options[2].why | Scaling back with full-sample numbers still uses test labels, even where the forecasts come out the same. F... | correct | wrong option; ridge and OLS forecasts unchanged, lasso changed (l10.q-target-scale) |
| l10-scaling-with-future | quiz[2].widget.options[3].text | Yes, and it is always the largest leak | correct | key; ridge and OLS forecasts unchanged, lasso changed (l10.q-target-scale) |
| l10-scaling-with-future | quiz[2].widget.options[3].why | Its size depends on the model. Least squares and ridge give the same forecasts once scaled back, but a scor... | correct | wrong option; ridge and OLS forecasts unchanged, lasso changed (l10.q-target-scale) |
| l10-scaling-with-future | quiz[2].feedback.correct | A target scaler is a fitted step like any other. | correct | feedback; ridge and OLS forecasts unchanged, lasso changed (l10.q-target-scale) |
| l10-scaling-with-future | quiz[2].feedback.generic | Not quite right. Ask which rows the label's mean and spread came from. | correct | feedback; ridge and OLS forecasts unchanged, lasso changed (l10.q-target-scale) |
| l10-scaling-with-future | quiz[2].feedback.byKey.no | Labels pass through fitted steps too. A full-sample mean of $y$ contains the test labels. | correct | feedback line read against its key; ridge and OLS forecasts unchanged, lasso changed (l10.q-target-scale) |
| l10-scaling-with-future | quiz[2].explain.text | Fit the target's scaler on training labels only. scikit-learn's `TransformedTargetRegressor` does it inside... | correct | explain; ridge and OLS forecasts unchanged, lasso changed (l10.q-target-scale) |
| l10-scaling-with-future | quiz[3].prose | On 100 rows of noise, choosing 10 of 500 columns on all rows gave a CV $R^2$ of 0.403. Choosing them inside... | correct | honest score -0.005 |
| l10-scaling-with-future | quiz[3].question | Which number estimates the model's $R^2$ on new data? | correct | honest score -0.005 |
| l10-scaling-with-future | quiz[3].widget.answer | -0.005 | correct | key; honest score -0.005 |
| l10-scaling-with-future | quiz[3].widget.accept | −0.005, the honest score. | correct | key; honest score -0.005 |
| l10-scaling-with-future | quiz[3].widget.wrong[0] | leaky: 0.403 | correct | slip value recomputed from its named mistake; honest score -0.005 |
| l10-scaling-with-future | quiz[3].widget.wrong[1] | zero: 0 | correct | slip value recomputed from its named mistake; honest score -0.005 |
| l10-scaling-with-future | quiz[3].widget.wrong[2] | sign: 0.005 | correct | slip value recomputed from its named mistake; honest score -0.005 |
| l10-scaling-with-future | quiz[3].feedback.correct | Only the score with the choice inside the folds is honest. | correct | feedback; honest score -0.005 |
| l10-scaling-with-future | quiz[3].feedback.generic | Not quite right. Trust the version where the test folds took no part in choosing columns. | correct | feedback; honest score -0.005 |
| l10-scaling-with-future | quiz[3].feedback.byKey.leaky | 0.403 came from letting every fold's labels choose the columns. | correct | feedback line read against its key; honest score -0.005 |
| l10-scaling-with-future | quiz[3].feedback.byKey.zero | Close in spirit. The question asks for the measured honest score, −0.005. | correct | feedback line read against its key; honest score -0.005 |
| l10-scaling-with-future | quiz[3].feedback.byKey.sign | On noise the model does slightly worse than predicting the mean, so the honest R² is below zero. A positive... | correct | feedback line read against its key; honest score -0.005 |
| l10-scaling-with-future | quiz[3].explain.text | −0.005 is the honest estimate: on noise there is nothing to find. The 0.403 measured how well the columns w... | correct | explain; honest score -0.005 |
| l11-dead-companies | title | Missing the companies that died | correct | matches the lesson's content |
| l11-dead-companies | objectives | ["Spot survivorship bias in a dataset of shares.", "Build a point-in-time universe and keep dead firms with... | correct | matches the lesson's content |
| l11-dead-companies | screens[0].prose | In 2025 an analyst takes the 45 shares listed on a small market today. She backtests holding them in equal ... | correct | survivorship bias (Brown, Goetzmann, Ibbotson and Ross (1992); Elton, Gruber and Blake (1996)) |
| l11-dead-companies | screens[0].canvas | canvas: series figure, values read into the checks | correct | survivorship bias (Brown, Goetzmann, Ibbotson and Ross (1992); Elton, Gruber and Blake (1996)) |
| l11-dead-companies | screens[0].question | An investor in 2015 buying all 60 shares equally would have ended with… | correct | survivorship bias (Brown, Goetzmann, Ibbotson and Ross (1992); Elton, Gruber and Blake (1996)) |
| l11-dead-companies | screens[0].widget.options[0].text | KEY: less than £367.24 | correct | key; survivorship bias (Brown, Goetzmann, Ibbotson and Ross (1992); Elton, Gruber and Blake (1996)) |
| l11-dead-companies | screens[0].widget.options[1].text | about £367.24 | correct | key; survivorship bias (Brown, Goetzmann, Ibbotson and Ross (1992); Elton, Gruber and Blake (1996)) |
| l11-dead-companies | screens[0].widget.options[1].why | You treated the 45 as a fair sample of the 60. They are the ones that lasted, so they are the better ones. | correct | wrong option; survivorship bias (Brown, Goetzmann, Ibbotson and Ross (1992); Elton, Gruber and Blake (1996)) |
| l11-dead-companies | screens[0].widget.options[2].text | more than £367.24 | correct | key; survivorship bias (Brown, Goetzmann, Ibbotson and Ross (1992); Elton, Gruber and Blake (1996)) |
| l11-dead-companies | screens[0].widget.options[2].why | More shares do not mean more return. The 15 that left are missing for a reason. | correct | wrong option; survivorship bias (Brown, Goetzmann, Ibbotson and Ross (1992); Elton, Gruber and Blake (1996)) |
| l11-dead-companies | screens[0].widget.options[3].text | impossible to say without the data | correct | key; survivorship bias (Brown, Goetzmann, Ibbotson and Ross (1992); Elton, Gruber and Blake (1996)) |
| l11-dead-companies | screens[0].widget.options[3].why | We can say the direction. Shares that collapse are delisted, so the missing 15 are mostly losers. | correct | wrong option; survivorship bias (Brown, Goetzmann, Ibbotson and Ross (1992); Elton, Gruber and Blake (1996)) |
| l11-dead-companies | screens[0].hints[0].text | Why might 15 shares no longer be listed? | correct | hint; survivorship bias (Brown, Goetzmann, Ibbotson and Ross (1992); Elton, Gruber and Blake (1996)) |
| l11-dead-companies | screens[0].hints[1].text | Many shares leave a market because they collapsed or went bust. | correct | hint; survivorship bias (Brown, Goetzmann, Ibbotson and Ross (1992); Elton, Gruber and Blake (1996)) |
| l11-dead-companies | screens[0].hints[2].text | The 45 are the ones that survived. Leaving out the ones that failed can only make the backtest look better. | correct | hint; survivorship bias (Brown, Goetzmann, Ibbotson and Ross (1992); Elton, Gruber and Blake (1996)) |
| l11-dead-companies | screens[0].feedback.correct | The 15 missing shares are mostly the ones that failed. | correct | feedback; survivorship bias (Brown, Goetzmann, Ibbotson and Ross (1992); Elton, Gruber and Blake (1996)) |
| l11-dead-companies | screens[0].feedback.generic | Not quite right. Ask why the 15 other shares are no longer listed. | correct | feedback; survivorship bias (Brown, Goetzmann, Ibbotson and Ross (1992); Elton, Gruber and Blake (1996)) |
| l11-dead-companies | screens[0].feedback.byKey.same | You treated today's 45 as a fair sample. Firms that collapse get delisted, so the 45 are the survivors. | correct | feedback line read against its key; survivorship bias (Brown, Goetzmann, Ibbotson and Ross (1992); Elton, Gruber and Blake (1996)) |
| l11-dead-companies | screens[0].explain.text | Firms leave a market by collapsing, going bust or being taken over. A list drawn up today has only those th... | correct | explain; survivorship bias (Brown, Goetzmann, Ibbotson and Ross (1992); Elton, Gruber and Blake (1996)) |
| l11-dead-companies | screens[0].explain.canvas | canvas: figure, values read into the checks | correct | explain; survivorship bias (Brown, Goetzmann, Ibbotson and Ross (1992); Elton, Gruber and Blake (1996)) |
| l11-dead-companies | screens[1].prose | Our seeded market: 60 firms, monthly returns over 10 years. A firm whose price falls below 40% of its start... | correct | 367.24 and 207.00, deaths in months 30 to 114, lead 12.7% at month 29 (l11.s1.*) |
| l11-dead-companies | screens[1].canvas | canvas: series figure, values read into the checks | correct | 367.24 and 207.00, deaths in months 30 to 114, lead 12.7% at month 29 (l11.s1.*) |
| l11-dead-companies | screens[1].question | At month 120, how much more is £100 worth in today's 45 than in all 60? | correct | 367.24 and 207.00, deaths in months 30 to 114, lead 12.7% at month 29 (l11.s1.*) |
| l11-dead-companies | screens[1].widget.answer | 160.24 | correct | key; 367.24 and 207.00, deaths in months 30 to 114, lead 12.7% at month 29 (l11.s1.*) |
| l11-dead-companies | screens[1].widget.accept | £160.24: £367.24 against £207.00. | correct | key; 367.24 and 207.00, deaths in months 30 to 114, lead 12.7% at month 29 (l11.s1.*) |
| l11-dead-companies | screens[1].widget.wrong[0] | surv: 367.24 | correct | slip value recomputed from its named mistake; 367.24 and 207.00, deaths in months 30 to 114, lead 12.7% at month 29 (l11.s1.*) |
| l11-dead-companies | screens[1].widget.wrong[1] | all: 207.0 | correct | slip value recomputed from its named mistake; 367.24 and 207.00, deaths in months 30 to 114, lead 12.7% at month 29 (l11.s1.*) |
| l11-dead-companies | screens[1].feedback.correct | £367.24 against £207.00: a gap of £160.24. | correct | feedback; 367.24 and 207.00, deaths in months 30 to 114, lead 12.7% at month 29 (l11.s1.*) |
| l11-dead-companies | screens[1].feedback.generic | Not quite right. Slide to month 120 and subtract the all-firms value from the survivors' value. | correct | feedback; 367.24 and 207.00, deaths in months 30 to 114, lead 12.7% at month 29 (l11.s1.*) |
| l11-dead-companies | screens[1].feedback.byKey.surv | That is the survivors' value alone. Subtract what all 60 firms gave. | correct | feedback line read against its key; 367.24 and 207.00, deaths in months 30 to 114, lead 12.7% at month 29 (l11.s1.*) |
| l11-dead-companies | screens[1].feedback.byKey.all | That is what all 60 gave. Subtract it from the survivors' £367.24. | correct | feedback line read against its key; 367.24 and 207.00, deaths in months 30 to 114, lead 12.7% at month 29 (l11.s1.*) |
| l11-dead-companies | screens[1].explain.text | The lines part from the first months: the firms that will die are already falling, and by month 29 today's ... | correct | explain; 367.24 and 207.00, deaths in months 30 to 114, lead 12.7% at month 29 (l11.s1.*) |
| l11-dead-companies | screens[1].explain.canvas | canvas: figure, values read into the checks | correct | explain; 367.24 and 207.00, deaths in months 30 to 114, lead 12.7% at month 29 (l11.s1.*) |
| l11-dead-companies | screens[2].prose | Judging a strategy only on firms that survived is **survivorship bias**, which you met in the probability c... | correct | 13.17%, 7.40%, dead firms -17.68% (l11.s2.numbers); pointer to conditional l25 resolves |
| l11-dead-companies | screens[2].canvas | canvas: F48 is delisted in month 30 at −50%; from month 31 it is NaN. | correct | 13.17%, 7.40%, dead firms -17.68% (l11.s2.numbers); pointer to conditional l25 resolves |
| l11-dead-companies | screens[2].question | Complete `survivor_bias` so it returns the annualised mean return of the survivors and of all firms. | correct | 13.17%, 7.40%, dead firms -17.68% (l11.s2.numbers); pointer to conditional l25 resolves |
| l11-dead-companies | screens[2].widget.starter | code starter (9 lines) | correct | starter fails (grade-all --code); 13.17%, 7.40%, dead firms -17.68% (l11.s2.numbers); pointer to conditional l25 resolves |
| l11-dead-companies | screens[2].widget.solution | code solution (9 lines) | correct | model solution passes every test; 13.17%, 7.40%, dead firms -17.68% (l11.s2.numbers); pointer to conditional l25 resolves |
| l11-dead-companies | screens[2].widget.tests | 7 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; 13.17%, 7.40%, dead firms -17.68% (l11.s2.numbers); pointer to conditional l25 resolves |
| l11-dead-companies | screens[2].widget.how | Check runs 7 hidden tests on panels from `make_panel(seed, delist, late)`, which is already defined, and on... | correct | key; 13.17%, 7.40%, dead firms -17.68% (l11.s2.numbers); pointer to conditional l25 resolves |
| l11-dead-companies | screens[2].hints[0].text | `panel.mean(axis=1)` averages across firms each month and skips NaN. | correct | hint; 13.17%, 7.40%, dead firms -17.68% (l11.s2.numbers); pointer to conditional l25 resolves |
| l11-dead-companies | screens[2].hints[1].text | For the survivors, select their columns first: `panel[alive_at_end]`. | correct | hint; 13.17%, 7.40%, dead firms -17.68% (l11.s2.numbers); pointer to conditional l25 resolves |
| l11-dead-companies | screens[2].hints[2].text | `surv = panel[alive_at_end].mean(axis=1)` and `everyone = panel.mean(axis=1)`. | correct | hint; 13.17%, 7.40%, dead firms -17.68% (l11.s2.numbers); pointer to conditional l25 resolves |
| l11-dead-companies | screens[2].feedback.correct | Survivors 13.17% a year, all firms 7.40%. | correct | feedback; 13.17%, 7.40%, dead firms -17.68% (l11.s2.numbers); pointer to conditional l25 resolves |
| l11-dead-companies | screens[2].feedback.generic | Some tests failed. Average across columns (`axis=1`) each month: survivors' columns for one, every column f... | correct | feedback; 13.17%, 7.40%, dead firms -17.68% (l11.s2.numbers); pointer to conditional l25 resolves |
| l11-dead-companies | screens[2].feedback.byKey.test-7 | Your two-firm answer is off. Month 1 averages 0.1 and −0.5 to −0.2; month 2 has only firm A, at 0.1. | correct | feedback line read against its key; 13.17%, 7.40%, dead firms -17.68% (l11.s2.numbers); pointer to conditional l25 resolves |
| l11-dead-companies | screens[2].explain.text | Today's 45 average 13.17% a year; all 60, with each delisting loss, average 7.40%. The bias is 5.77 points ... | correct | explain; 13.17%, 7.40%, dead firms -17.68% (l11.s2.numbers); pointer to conditional l25 resolves |
| l11-dead-companies | screens[3].prose | A cleaning script ends with `panel = panel.dropna(axis=1)`: keep only firms with all 120 months, "so every ... | correct | dropna(axis=1) removes 15; own mutant first fails test 2 |
| l11-dead-companies | screens[3].canvas | canvas: console figure, values read into the checks | correct | dropna(axis=1) removes 15; own mutant first fails test 2 |
| l11-dead-companies | screens[3].question | Complete `dropna_kills` so it returns how many firms the filter removes. | correct | dropna(axis=1) removes 15; own mutant first fails test 2 |
| l11-dead-companies | screens[3].widget.starter | code starter (5 lines) | correct | starter fails (grade-all --code); dropna(axis=1) removes 15; own mutant first fails test 2 |
| l11-dead-companies | screens[3].widget.solution | code solution (5 lines) | correct | model solution passes every test; dropna(axis=1) removes 15; own mutant first fails test 2 |
| l11-dead-companies | screens[3].widget.tests | 5 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; dropna(axis=1) removes 15; own mutant first fails test 2 |
| l11-dead-companies | screens[3].widget.how | Check runs 5 hidden tests: three panels from `make_panel`, which is already defined, and two small tables. ... | correct | key; dropna(axis=1) removes 15; own mutant first fails test 2 |
| l11-dead-companies | screens[3].hints[0].text | `panel.shape[1]` is the number of firms. | correct | hint; dropna(axis=1) removes 15; own mutant first fails test 2 |
| l11-dead-companies | screens[3].hints[1].text | Compare the number of columns before and after `dropna(axis=1)`. | correct | hint; dropna(axis=1) removes 15; own mutant first fails test 2 |
| l11-dead-companies | screens[3].hints[2].text | `return panel.shape[1] - full.shape[1]`. | correct | hint; dropna(axis=1) removes 15; own mutant first fails test 2 |
| l11-dead-companies | screens[3].feedback.correct | The filter removes every dead firm, and every late lister too. | correct | feedback; dropna(axis=1) removes 15; own mutant first fails test 2 |
| l11-dead-companies | screens[3].feedback.generic | Some tests failed. Count columns before minus columns after the filter. | correct | feedback; dropna(axis=1) removes 15; own mutant first fails test 2 |
| l11-dead-companies | screens[3].feedback.byKey.test-2 | You counted only firms whose history ends early. A firm that listed late is missing its first months, and t... | correct | feedback line read against its key; dropna(axis=1) removes 15; own mutant first fails test 2 |
| l11-dead-companies | screens[3].explain.text | On our panel it removes exactly the 15 dead firms: the clean-looking table is the survivors' table. With 5 ... | correct | explain; dropna(axis=1) removes 15; own mutant first fails test 2 |
| l11-dead-companies | screens[3].explain.canvas | canvas: figure, values read into the checks | correct | explain; dropna(axis=1) removes 15; own mutant first fails test 2 |
| l11-dead-companies | screens[4].prose | The fix starts with the universe. Store index membership as records, one per spell, and ask who was a membe... | correct | as-of membership; own mutants first fail tests 2 and 4 |
| l11-dead-companies | screens[4].canvas | canvas: table figure, values read into the checks | correct | as-of membership; own mutants first fail tests 2 and 4 |
| l11-dead-companies | screens[4].question | Complete `universe_as_of` so it returns the members on `date`. | correct | as-of membership; own mutants first fail tests 2 and 4 |
| l11-dead-companies | screens[4].widget.starter | code starter (5 lines) | correct | starter fails (grade-all --code); as-of membership; own mutants first fail tests 2 and 4 |
| l11-dead-companies | screens[4].widget.solution | code solution (6 lines) | correct | model solution passes every test; as-of membership; own mutants first fail tests 2 and 4 |
| l11-dead-companies | screens[4].widget.tests | 8 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; as-of membership; own mutants first fail tests 2 and 4 |
| l11-dead-companies | screens[4].widget.how | Check runs 8 hidden tests on the five records shown and an empty list. Each compares your sorted list with ... | correct | key; as-of membership; own mutants first fail tests 2 and 4 |
| l11-dead-companies | screens[4].hints[0].text | A firm is a member from its start date until the day before its end date. | correct | hint; as-of membership; own mutants first fail tests 2 and 4 |
| l11-dead-companies | screens[4].hints[1].text | Test `start <= date` and `end is None or date < end`. | correct | hint; as-of membership; own mutants first fail tests 2 and 4 |
| l11-dead-companies | screens[4].hints[2].text | `sorted(f for f, start, end in members if start <= date and (end is None or date < end))`. | correct | hint; as-of membership; own mutants first fail tests 2 and 4 |
| l11-dead-companies | screens[4].feedback.correct | On 1 January 2010 the members were AAA and BBB. | correct | feedback; as-of membership; own mutants first fail tests 2 and 4 |
| l11-dead-companies | screens[4].feedback.generic | Some tests failed. Include the start date, exclude the end date, and treat `None` as still a member. | correct | feedback; as-of membership; own mutants first fail tests 2 and 4 |
| l11-dead-companies | screens[4].feedback.byKey.test-2 | You kept BBB on 30 June 2012, the day it left. The end date is the first day it is no longer a member: use ... | correct | feedback line read against its key; as-of membership; own mutants first fail tests 2 and 4 |
| l11-dead-companies | screens[4].feedback.byKey.test-4 | You dropped firms on the day they joined. A firm is a member on its start date: use `start <= date`. | correct | feedback line read against its key; as-of membership; own mutants first fail tests 2 and 4 |
| l11-dead-companies | screens[4].explain.text | On 1 January 2010 the members were AAA and BBB: DDD had left and CCC had not joined. A backtest built from ... | correct | explain; as-of membership; own mutants first fail tests 2 and 4 |
| l11-dead-companies | screens[4].explain.canvas | canvas: figure, values read into the checks | correct | explain; as-of membership; own mutants first fail tests 2 and 4 |
| l11-dead-companies | screens[5].prose | Edge case. Market A lost no firms in 10 years. Market B lost 15 of 60 through random mergers at the market ... | correct | bias needs exits that depend on returns (identity on screen 8) |
| l11-dead-companies | screens[5].canvas | canvas: table figure, values read into the checks | correct | bias needs exits that depend on returns (identity on screen 8) |
| l11-dead-companies | screens[5].question | Which backtests overstate the return of the whole market? | correct | bias needs exits that depend on returns (identity on screen 8) |
| l11-dead-companies | screens[5].widget.options[0].text | KEY: Only the one on our panel | correct | key; bias needs exits that depend on returns (identity on screen 8) |
| l11-dead-companies | screens[5].widget.options[1].text | All three | correct | key; bias needs exits that depend on returns (identity on screen 8) |
| l11-dead-companies | screens[5].widget.options[1].why | You treated every exit as bias. In A nobody left, and in B leaving had nothing to do with returns. | correct | wrong option; bias needs exits that depend on returns (identity on screen 8) |
| l11-dead-companies | screens[5].widget.options[2].text | Our panel and market B | correct | key; bias needs exits that depend on returns (identity on screen 8) |
| l11-dead-companies | screens[5].widget.options[2].why | In B the leavers were a random draw, so the stayers are a fair sample of the whole. | correct | wrong option; bias needs exits that depend on returns (identity on screen 8) |
| l11-dead-companies | screens[5].widget.options[3].text | None of them | correct | key; bias needs exits that depend on returns (identity on screen 8) |
| l11-dead-companies | screens[5].widget.options[3].why | On our panel firms left because they fell; leaving them out lifted the return by 5.77 points a year. | correct | wrong option; bias needs exits that depend on returns (identity on screen 8) |
| l11-dead-companies | screens[5].hints[0].text | Does a survivor list differ from the whole when nobody leaves? | correct | hint; bias needs exits that depend on returns (identity on screen 8) |
| l11-dead-companies | screens[5].hints[1].text | In market B, are the leavers any worse than the stayers? | correct | hint; bias needs exits that depend on returns (identity on screen 8) |
| l11-dead-companies | screens[5].hints[2].text | Bias needs exits that depend on returns. Only our panel has them. | correct | hint; bias needs exits that depend on returns (identity on screen 8) |
| l11-dead-companies | screens[5].feedback.correct | Bias needs exits that depend on how firms did. | correct | feedback; bias needs exits that depend on returns (identity on screen 8) |
| l11-dead-companies | screens[5].feedback.generic | Not quite right. Ask, for each market, whether the firms that left did worse than those that stayed. | correct | feedback; bias needs exits that depend on returns (identity on screen 8) |
| l11-dead-companies | screens[5].feedback.byKey.ab | In market B the leavers were picked at random, so the survivors are a fair sample. Random exits cost data, ... | correct | feedback line read against its key; bias needs exits that depend on returns (identity on screen 8) |
| l11-dead-companies | screens[5].explain.text | With no deaths the survivors are the whole market, so the bias is 0. With random exits they are a fair samp... | correct | explain; bias needs exits that depend on returns (identity on screen 8) |
| l11-dead-companies | screens[5].explain.canvas | canvas: figure, values read into the checks | correct | explain; bias needs exits that depend on returns (identity on screen 8) |
| l11-dead-companies | screens[6].prose | A colleague fixes the survivorship problem by keeping all 60 firms. The delisting returns were missing from... | correct | 8.82 - 7.40 = 1.42 (l11.s6); Shumway (1997), delisting bias |
| l11-dead-companies | screens[6].canvas | canvas: table figure, values read into the checks | correct | 8.82 - 7.40 = 1.42 (l11.s6); Shumway (1997), delisting bias |
| l11-dead-companies | screens[6].question | How much of the 5.77-point bias is still in their number? | correct | 8.82 - 7.40 = 1.42 (l11.s6); Shumway (1997), delisting bias |
| l11-dead-companies | screens[6].widget.answer | 0.0142 | correct | key; 8.82 - 7.40 = 1.42 (l11.s6); Shumway (1997), delisting bias |
| l11-dead-companies | screens[6].widget.accept | 1.42 points: 8.82% against 7.40%. | correct | key; 8.82 - 7.40 = 1.42 (l11.s6); Shumway (1997), delisting bias |
| l11-dead-companies | screens[6].widget.wrong[0] | fixed: 0 | correct | slip value recomputed from its named mistake; 8.82 - 7.40 = 1.42 (l11.s6); Shumway (1997), delisting bias |
| l11-dead-companies | screens[6].widget.wrong[1] | full: 0.0577 | correct | slip value recomputed from its named mistake; 8.82 - 7.40 = 1.42 (l11.s6); Shumway (1997), delisting bias |
| l11-dead-companies | screens[6].widget.wrong[2] | removed: 0.0435 | correct | slip value recomputed from its named mistake; 8.82 - 7.40 = 1.42 (l11.s6); Shumway (1997), delisting bias |
| l11-dead-companies | screens[6].hints[0].text | Compare their number with the all-firm return that uses the actual delisting loss. | correct | hint; 8.82 - 7.40 = 1.42 (l11.s6); Shumway (1997), delisting bias |
| l11-dead-companies | screens[6].hints[1].text | 8.82% against 7.40%. | correct | hint; 8.82 - 7.40 = 1.42 (l11.s6); Shumway (1997), delisting bias |
| l11-dead-companies | screens[6].hints[2].text | $8.82 - 7.40 = 1.42$ points a year are still missing. | correct | hint; 8.82 - 7.40 = 1.42 (l11.s6); Shumway (1997), delisting bias |
| l11-dead-companies | screens[6].feedback.correct | 1.42 points of the 5.77 remain. | correct | feedback; 8.82 - 7.40 = 1.42 (l11.s6); Shumway (1997), delisting bias |
| l11-dead-companies | screens[6].feedback.generic | Not quite right. Subtract the 7.40% with real delisting losses from their 8.82%. | correct | feedback; 8.82 - 7.40 = 1.42 (l11.s6); Shumway (1997), delisting bias |
| l11-dead-companies | screens[6].feedback.byKey.fixed | You took putting the firms back as the whole fix. A return of 0 says the holders lost nothing on the last d... | correct | feedback line read against its key; 8.82 - 7.40 = 1.42 (l11.s6); Shumway (1997), delisting bias |
| l11-dead-companies | screens[6].feedback.byKey.full | That is the whole bias before the fix. Their number already includes the dead firms' earlier months. | correct | feedback line read against its key; 8.82 - 7.40 = 1.42 (l11.s6); Shumway (1997), delisting bias |
| l11-dead-companies | screens[6].feedback.byKey.removed | That is the part they removed, 13.17% minus 8.82%. The question asks what is left. | correct | feedback line read against its key; 8.82 - 7.40 = 1.42 (l11.s6); Shumway (1997), delisting bias |
| l11-dead-companies | screens[6].explain.text | Setting the delisting return to 0 says shareholders walked away whole. In our panel they lost half, in the ... | correct | explain; 8.82 - 7.40 = 1.42 (l11.s6); Shumway (1997), delisting bias |
| l11-dead-companies | screens[6].explain.canvas | canvas: figure, values read into the checks | correct | explain; 8.82 - 7.40 = 1.42 (l11.s6); Shumway (1997), delisting bias |
| l11-dead-companies | screens[7].prose | Put the fixes together. Each step closes one route by which the dead firms vanish. | correct | universe, returns, delisting, average, compound |
| l11-dead-companies | screens[7].question | Put the steps in order. | correct | universe, returns, delisting, average, compound |
| l11-dead-companies | screens[7].widget.lines[0] | For each rebalance date, list the firms that were members on that date | correct | key; universe, returns, delisting, average, compound |
| l11-dead-companies | screens[7].widget.lines[1] | Pull those firms' returns, dead firms included | correct | key; universe, returns, delisting, average, compound |
| l11-dead-companies | screens[7].widget.lines[2] | Use the actual delisting return in the month a firm leaves | correct | key; universe, returns, delisting, average, compound |
| l11-dead-companies | screens[7].widget.lines[3] | Average the returns of the firms held each month | correct | key; universe, returns, delisting, average, compound |
| l11-dead-companies | screens[7].widget.lines[4] | Compound the monthly averages into the backtest | correct | key; universe, returns, delisting, average, compound |
| l11-dead-companies | screens[7].widget.answer | ["u", "r", "d", "a", "c"] | correct | key; universe, returns, delisting, average, compound |
| l11-dead-companies | screens[7].hints[0].text | What must you know before you can pull any returns? | correct | hint; universe, returns, delisting, average, compound |
| l11-dead-companies | screens[7].hints[1].text | The universe comes first: who was a member on each date. | correct | hint; universe, returns, delisting, average, compound |
| l11-dead-companies | screens[7].hints[2].text | Universe as of each date, then returns with dead firms, then delisting returns, then the average, then comp... | correct | hint; universe, returns, delisting, average, compound |
| l11-dead-companies | screens[7].feedback.correct | Universe, returns, delisting returns, average, compound. | correct | feedback; universe, returns, delisting, average, compound |
| l11-dead-companies | screens[7].feedback.generic | Not quite right. Start from who was a member on each date and end with the compounded backtest. | correct | feedback; universe, returns, delisting, average, compound |
| l11-dead-companies | screens[7].feedback.byKey.r | Returns can only be pulled for a universe. List the members as of each date first. | correct | feedback line read against its key; universe, returns, delisting, average, compound |
| l11-dead-companies | screens[7].feedback.byKey.c | Compounding comes last, once each month's average exists. | correct | feedback line read against its key; universe, returns, delisting, average, compound |
| l11-dead-companies | screens[7].explain.text | The point-in-time universe stops look-ahead in the choice of firms. Keeping dead firms and their real delis... | correct | explain; universe, returns, delisting, average, compound |
| l11-dead-companies | screens[8].prose | From the probability course: with survival $S$ and return $R$, $$E[R \mid S] - E[R] = P(S^c)\,\big(E[R \mid... | correct | law of total expectation; 0.30 x 4 = 1.2; Brown, Goetzmann, Ibbotson and Ross (1992); Elton, Gruber and Blake (1996) |
| l11-dead-companies | screens[8].question | A fund database lists only open funds. Over ten years 30% of funds closed, after doing 4 points a year wors... | correct | law of total expectation; 0.30 x 4 = 1.2; Brown, Goetzmann, Ibbotson and Ross (1992); Elton, Gruber and Blake (1996) |
| l11-dead-companies | screens[8].widget.answer | 0.012 | correct | key; law of total expectation; 0.30 x 4 = 1.2; Brown, Goetzmann, Ibbotson and Ross (1992); Elton, Gruber and Blake (1996) |
| l11-dead-companies | screens[8].widget.accept | 1.2 points: $0.30 \times 4$. | correct | key; law of total expectation; 0.30 x 4 = 1.2; Brown, Goetzmann, Ibbotson and Ross (1992); Elton, Gruber and Blake (1996) |
| l11-dead-companies | screens[8].widget.wrong[0] | four: 0.04 | correct | slip value recomputed from its named mistake; law of total expectation; 0.30 x 4 = 1.2; Brown, Goetzmann, Ibbotson and Ross (1992); Elton, Gruber and Blake (1996) |
| l11-dead-companies | screens[8].widget.wrong[1] | thirty: 0.3 | correct | slip value recomputed from its named mistake; law of total expectation; 0.30 x 4 = 1.2; Brown, Goetzmann, Ibbotson and Ross (1992); Elton, Gruber and Blake (1996) |
| l11-dead-companies | screens[8].feedback.correct | $0.30 \times 4 = 1.2$ points a year. | correct | feedback; law of total expectation; 0.30 x 4 = 1.2; Brown, Goetzmann, Ibbotson and Ross (1992); Elton, Gruber and Blake (1996) |
| l11-dead-companies | screens[8].feedback.generic | Not quite right. Multiply the share of funds that closed by how much worse they did. | correct | feedback; law of total expectation; 0.30 x 4 = 1.2; Brown, Goetzmann, Ibbotson and Ross (1992); Elton, Gruber and Blake (1996) |
| l11-dead-companies | screens[8].feedback.byKey.four | That is how much worse the closed funds did. Only 30% of funds closed, so multiply by 0.30. | correct | feedback line read against its key; law of total expectation; 0.30 x 4 = 1.2; Brown, Goetzmann, Ibbotson and Ross (1992); Elton, Gruber and Blake (1996) |
| l11-dead-companies | screens[8].explain.text | $P(S^c) = 0.30$ and the gap in returns is 4 points, so the database overstates by $0.30 \times 4 = 1.2$ poi... | correct | explain; law of total expectation; 0.30 x 4 = 1.2; Brown, Goetzmann, Ibbotson and Ross (1992); Elton, Gruber and Blake (1996) |
| l11-dead-companies | screens[9].prose | A backtest buys the shares in today's FTSE 100, in equal weights, from 2005. It beats the index itself by a... | correct | index membership look-ahead and survivorship |
| l11-dead-companies | screens[9].canvas | canvas: table figure, values read into the checks | correct | index membership look-ahead and survivorship |
| l11-dead-companies | screens[9].question | Why is the backtest's return too high? | correct | index membership look-ahead and survivorship |
| l11-dead-companies | screens[9].widget.options[0].text | KEY: It holds future joiners from 2005 and drops every share that fell out | correct | key; index membership look-ahead and survivorship |
| l11-dead-companies | screens[9].widget.options[1].text | It ignores trading costs | correct | key; index membership look-ahead and survivorship |
| l11-dead-companies | screens[9].widget.options[1].why | Costs lower any backtest a little. They do not explain picking shares by what happened after 2005. | correct | wrong option; index membership look-ahead and survivorship |
| l11-dead-companies | screens[9].widget.options[2].text | Equal weights favour small shares | correct | key; index membership look-ahead and survivorship |
| l11-dead-companies | screens[9].widget.options[2].why | Weighting matters, but the index itself was not chosen with hindsight. The member list was. | correct | wrong option; index membership look-ahead and survivorship |
| l11-dead-companies | screens[9].widget.options[3].text | It is not too high: large shares did well | correct | key; index membership look-ahead and survivorship |
| l11-dead-companies | screens[9].widget.options[3].why | You took the result at face value. The list of shares was chosen in 2025, using what happened after 2005. | correct | wrong option; index membership look-ahead and survivorship |
| l11-dead-companies | screens[9].hints[0].text | Which shares could a 2005 investor not have known to buy? | correct | hint; index membership look-ahead and survivorship |
| l11-dead-companies | screens[9].hints[1].text | Shares join the FTSE 100 by rising and leave it by falling. | correct | hint; index membership look-ahead and survivorship |
| l11-dead-companies | screens[9].hints[2].text | The backtest buys the future joiners early and never holds the leavers: look-ahead and survivorship together. | correct | hint; index membership look-ahead and survivorship |
| l11-dead-companies | screens[9].feedback.correct | The member list itself carries the future. | correct | feedback; index membership look-ahead and survivorship |
| l11-dead-companies | screens[9].feedback.generic | Not quite right. Ask how today's list was chosen. | correct | feedback; index membership look-ahead and survivorship |
| l11-dead-companies | screens[9].feedback.byKey.fine | You took the result at face value. Today's list was chosen with knowledge of what happened after 2005. | correct | feedback line read against its key; index membership look-ahead and survivorship |
| l11-dead-companies | screens[9].explain.text | Firms join the FTSE 100 by growing and leave it by shrinking, so today's list is a list of winners. Holding... | correct | explain; index membership look-ahead and survivorship |
| l11-dead-companies | screens[9].explain.canvas | canvas: figure, values read into the checks | correct | explain; index membership look-ahead and survivorship |
| l11-dead-companies | summary.ideas | ["A universe chosen today has no firms that went bust or were delisted. Its backtest therefore looks better... | correct | summary of the screens above |
| l11-dead-companies | summary.formula.name | Survivorship gap | correct | summary of the screens above |
| l11-dead-companies | summary.formula.tex | E[R \mid S] - E[R] = P(S^c)\,\big(E[R \mid S] - E[R \mid S^c]\big) | correct | summary of the screens above |
| l11-dead-companies | summary.formula.note | Zero with no deaths, or when deaths are unrelated to returns. | correct | summary of the screens above |
| l11-dead-companies | summary.trap | Putting the dead firms back with a delisting return of 0: on our panel 1.42 points of bias remained. | correct | summary of the screens above |
| l11-dead-companies | quiz[0].prose | Our panel has months as rows and firms as columns. The first firm to die is F48: its last return is in mont... | correct | dropna leaves 31 rows (l11.q-rows) |
| l11-dead-companies | quiz[0].question | What is left? | correct | dropna leaves 31 rows (l11.q-rows) |
| l11-dead-companies | quiz[0].widget.options[0].text | KEY: Months 0 to 30 only: 31 of the 120 months | correct | key; dropna leaves 31 rows (l11.q-rows) |
| l11-dead-companies | quiz[0].widget.options[1].text | All 120 months of the 45 survivors | correct | key; dropna leaves 31 rows (l11.q-rows) |
| l11-dead-companies | quiz[0].widget.options[1].why | That is `dropna(axis=1)`, which drops columns. Plain `dropna()` drops every row with any NaN. | correct | wrong option; dropna leaves 31 rows (l11.q-rows) |
| l11-dead-companies | quiz[0].widget.options[2].text | All 120 months of all 60 firms | correct | key; dropna leaves 31 rows (l11.q-rows) |
| l11-dead-companies | quiz[0].widget.options[2].why | The panel has NaN after each death, so `dropna()` has rows to drop. | correct | wrong option; dropna leaves 31 rows (l11.q-rows) |
| l11-dead-companies | quiz[0].widget.options[3].text | The first 60 months | correct | key; dropna leaves 31 rows (l11.q-rows) |
| l11-dead-companies | quiz[0].widget.options[3].why | Rows go from the first month with a NaN: month 31, the month after F48's last return. | correct | wrong option; dropna leaves 31 rows (l11.q-rows) |
| l11-dead-companies | quiz[0].feedback.correct | Every month after the first death has a NaN, so all of them go. | correct | feedback; dropna leaves 31 rows (l11.q-rows) |
| l11-dead-companies | quiz[0].feedback.generic | Not quite right. `dropna()` drops every row that contains any NaN. | correct | feedback; dropna leaves 31 rows (l11.q-rows) |
| l11-dead-companies | quiz[0].feedback.byKey.45 | That is `dropna(axis=1)`. Plain `dropna()` drops rows. | correct | feedback line read against its key; dropna leaves 31 rows (l11.q-rows) |
| l11-dead-companies | quiz[0].explain.text | From month 31 on, F48 is NaN in every row, so `dropna()` drops months 31 to 119. Either direction of `dropn... | correct | explain; dropna leaves 31 rows (l11.q-rows) |
| l11-dead-companies | quiz[1].prose | Edge case. Suppose a 46th firm matched the average of the other 45 every month, until a fraud came to light... | correct | 46th firm built as stated: 0.110 points (12 x mean), 0.125 compound (l11.q-last-day.*) |
| l11-dead-companies | quiz[1].question | Roughly how much does that one omission lift the 10-year annualised mean return? | correct | 46th firm built as stated: 0.110 points (12 x mean), 0.125 compound (l11.q-last-day.*) |
| l11-dead-companies | quiz[1].widget.options[0].text | KEY: About 0.1 point a year | correct | key; 46th firm built as stated: 0.110 points (12 x mean), 0.125 compound (l11.q-last-day.*) |
| l11-dead-companies | quiz[1].widget.options[1].text | About 50 points a year | correct | key; 46th firm built as stated: 0.110 points (12 x mean), 0.125 compound (l11.q-last-day.*) |
| l11-dead-companies | quiz[1].widget.options[1].why | You applied the −50% to the whole portfolio. It is one firm of 46, in one month of 120. | correct | wrong option; 46th firm built as stated: 0.110 points (12 x mean), 0.125 compound (l11.q-last-day.*) |
| l11-dead-companies | quiz[1].widget.options[2].text | About 1 point a year | correct | key; 46th firm built as stated: 0.110 points (12 x mean), 0.125 compound (l11.q-last-day.*) |
| l11-dead-companies | quiz[1].widget.options[2].why | One firm of 46 lifts that month by about 1.1%. Spread over 120 months, it is about a tenth of a point a year. | correct | wrong option; 46th firm built as stated: 0.110 points (12 x mean), 0.125 compound (l11.q-last-day.*) |
| l11-dead-companies | quiz[1].widget.options[3].text | Nothing: it died on the last day | correct | key; 46th firm built as stated: 0.110 points (12 x mean), 0.125 compound (l11.q-last-day.*) |
| l11-dead-companies | quiz[1].widget.options[3].why | Its delisting loss is still part of the last month. Leaving it out does lift the result, a little. | correct | wrong option; 46th firm built as stated: 0.110 points (12 x mean), 0.125 compound (l11.q-last-day.*) |
| l11-dead-companies | quiz[1].feedback.correct | $0.5 / 46 \approx 1.1\%$ in one month, about 0.1 point a year. | correct | feedback; 46th firm built as stated: 0.110 points (12 x mean), 0.125 compound (l11.q-last-day.*) |
| l11-dead-companies | quiz[1].feedback.generic | Not quite right. One firm of 46, in one month of 120. | correct | feedback; 46th firm built as stated: 0.110 points (12 x mean), 0.125 compound (l11.q-last-day.*) |
| l11-dead-companies | quiz[1].feedback.byKey.zero | Its −50% still belongs to the last month. Leaving it out lifts the result a little. | correct | feedback line read against its key; 46th firm built as stated: 0.110 points (12 x mean), 0.125 compound (l11.q-last-day.*) |
| l11-dead-companies | quiz[1].explain.text | Leaving it out lifts the last month's average by about $0.5/46 = 1.1\%$. Annualised as 12 times the mean of... | imprecise | finding 8: 0.49 points when the firm is added to today's 45, 0.37 when it is left out of all 60; the baseline is not stated |
| l11-dead-companies | quiz[2].prose | Studies of fund databases put the survivorship premium at about 1 to 2% a year. | correct | Brown, Goetzmann, Ibbotson and Ross (1992); Elton, Gruber and Blake (1996) |
| l11-dead-companies | quiz[2].question | How should you use that figure? | correct | Brown, Goetzmann, Ibbotson and Ross (1992); Elton, Gruber and Blake (1996) |
| l11-dead-companies | quiz[2].widget.options[0].text | KEY: As an order of magnitude for how much a survivor-only database flatters funds | correct | key; Brown, Goetzmann, Ibbotson and Ross (1992); Elton, Gruber and Blake (1996) |
| l11-dead-companies | quiz[2].widget.options[1].text | Subtract exactly 1.5% from every fund's return | correct | key; Brown, Goetzmann, Ibbotson and Ross (1992); Elton, Gruber and Blake (1996) |
| l11-dead-companies | quiz[2].widget.options[1].why | The premium varies by period, asset class and database. It is a size, not a correction to apply. | correct | wrong option; Brown, Goetzmann, Ibbotson and Ross (1992); Elton, Gruber and Blake (1996) |
| l11-dead-companies | quiz[2].widget.options[2].text | It applies only to failed funds | correct | key; Brown, Goetzmann, Ibbotson and Ross (1992); Elton, Gruber and Blake (1996) |
| l11-dead-companies | quiz[2].widget.options[2].why | It is the gap in the average fund's return, caused by dropping the failed ones. | correct | wrong option; Brown, Goetzmann, Ibbotson and Ross (1992); Elton, Gruber and Blake (1996) |
| l11-dead-companies | quiz[2].widget.options[3].text | Ignore it: 1% to 2% is small | correct | key; Brown, Goetzmann, Ibbotson and Ross (1992); Elton, Gruber and Blake (1996) |
| l11-dead-companies | quiz[2].widget.options[3].why | Many fund strategies earn 1% to 2% a year above their benchmark. The bias can be all of it. | correct | wrong option; Brown, Goetzmann, Ibbotson and Ross (1992); Elton, Gruber and Blake (1996) |
| l11-dead-companies | quiz[2].feedback.correct | It tells you the size of the problem, not the exact fix. | correct | feedback; Brown, Goetzmann, Ibbotson and Ross (1992); Elton, Gruber and Blake (1996) |
| l11-dead-companies | quiz[2].feedback.generic | Not quite right. Ask whether 1 to 2% is a precise figure or a rough size. | correct | feedback; Brown, Goetzmann, Ibbotson and Ross (1992); Elton, Gruber and Blake (1996) |
| l11-dead-companies | quiz[2].feedback.byKey.subtract | The premium varies widely. Rebuild the database with dead funds instead. | correct | feedback line read against its key; Brown, Goetzmann, Ibbotson and Ross (1992); Elton, Gruber and Blake (1996) |
| l11-dead-companies | quiz[2].explain.text | The figure says the bias is comparable to the edge most funds claim. The fix is a database that keeps dead ... | correct | explain; Brown, Goetzmann, Ibbotson and Ross (1992); Elton, Gruber and Blake (1996) |
| l11-dead-companies | quiz[3].prose | A desk's research wiki keeps a page for each signal that reached production: 12 signals, average live Sharp... | correct | survivorship in a research archive |
| l11-dead-companies | quiz[3].question | What does the wiki overstate? | correct | survivorship in a research archive |
| l11-dead-companies | quiz[3].widget.options[0].text | KEY: How often the desk's research produces a working signal | correct | key; survivorship in a research archive |
| l11-dead-companies | quiz[3].widget.options[1].text | The 12 signals' live Sharpe | correct | key; survivorship in a research archive |
| l11-dead-companies | quiz[3].widget.options[1].why | The live record of each kept signal is real. What is biased is the picture of the research process. | correct | wrong option; survivorship in a research archive |
| l11-dead-companies | quiz[3].widget.options[2].text | Nothing: failed signals never traded | correct | key; survivorship in a research archive |
| l11-dead-companies | quiz[3].widget.options[2].why | They never traded, but they were tried. Deleting them hides how many ideas it takes to find one. | correct | wrong option; survivorship in a research archive |
| l11-dead-companies | quiz[3].widget.options[3].text | The costs of trading | correct | key; survivorship in a research archive |
| l11-dead-companies | quiz[3].widget.options[3].why | Costs are a separate question. The wiki is missing the failures. | correct | wrong option; survivorship in a research archive |
| l11-dead-companies | quiz[3].feedback.correct | A strategy archive can have survivorship bias too. | correct | feedback; survivorship in a research archive |
| l11-dead-companies | quiz[3].feedback.generic | Not quite right. Ask what is missing from the wiki. | correct | feedback; survivorship in a research archive |
| l11-dead-companies | quiz[3].feedback.byKey.nothing | Failed signals were still trials. Deleting them hides the real hit rate of research. | correct | feedback line read against its key; survivorship in a research archive |
| l11-dead-companies | quiz[3].explain.text | With the failures deleted, the wiki suggests most ideas work. Keeping every trial, as Lesson 12's research ... | correct | explain; survivorship in a research archive |
| l12-too-many-models | title | Trying too many models | correct | matches the lesson's content |
| l12-too-many-models | objectives | ["Estimate how much choosing the best of many models inflates its score.", "Count every trial, including im... | correct | matches the lesson's content |
| l12-too-many-models | screens[0].prose | A researcher tunes a trend rule over 40 lookbacks, from 5 to 200 days, on 3 years of daily data. The market... | correct | best of 40 noise rules (Lopez de Prado, AFML ch. 11; Bailey and Lopez de Prado (2014)) |
| l12-too-many-models | screens[0].canvas | canvas: bars figure, values read into the checks | correct | best of 40 noise rules (Lopez de Prado, AFML ch. 11; Bailey and Lopez de Prado (2014)) |
| l12-too-many-models | screens[0].question | What Sharpe ratio should you expect from the 200-day rule over the next 3 years? | correct | best of 40 noise rules (Lopez de Prado, AFML ch. 11; Bailey and Lopez de Prado (2014)) |
| l12-too-many-models | screens[0].widget.options[0].text | KEY: About 0 | correct | key; best of 40 noise rules (Lopez de Prado, AFML ch. 11; Bailey and Lopez de Prado (2014)) |
| l12-too-many-models | screens[0].widget.options[1].text | About 1.05 | correct | key; best of 40 noise rules (Lopez de Prado, AFML ch. 11; Bailey and Lopez de Prado (2014)) |
| l12-too-many-models | screens[0].widget.options[1].why | You took the winner's score as its skill. Every lookback is noise here; 1.05 is the luck of the best of 40. | correct | wrong option; best of 40 noise rules (Lopez de Prado, AFML ch. 11; Bailey and Lopez de Prado (2014)) |
| l12-too-many-models | screens[0].widget.options[2].text | About 0.5: some of it is luck | correct | key; best of 40 noise rules (Lopez de Prado, AFML ch. 11; Bailey and Lopez de Prado (2014)) |
| l12-too-many-models | screens[0].widget.options[2].why | A haircut assumes part of the 1.05 is real. With no trend in the market, none of it is. | correct | wrong option; best of 40 noise rules (Lopez de Prado, AFML ch. 11; Bailey and Lopez de Prado (2014)) |
| l12-too-many-models | screens[0].widget.options[3].text | Clearly negative, because it overfitted | correct | key; best of 40 noise rules (Lopez de Prado, AFML ch. 11; Bailey and Lopez de Prado (2014)) |
| l12-too-many-models | screens[0].widget.options[3].why | Overfitting does not make the future worse than noise here. A noise rule earns about 0 next time. | correct | wrong option; best of 40 noise rules (Lopez de Prado, AFML ch. 11; Bailey and Lopez de Prado (2014)) |
| l12-too-many-models | screens[0].hints[0].text | Is any lookback able to find a trend in a market with none? | correct | hint; best of 40 noise rules (Lopez de Prado, AFML ch. 11; Bailey and Lopez de Prado (2014)) |
| l12-too-many-models | screens[0].hints[1].text | The 40 bars are 40 draws of noise. The tallest is just the luckiest. | correct | hint; best of 40 noise rules (Lopez de Prado, AFML ch. 11; Bailey and Lopez de Prado (2014)) |
| l12-too-many-models | screens[0].hints[2].text | Fresh data owe nothing to an old maximum. A noise rule's next Sharpe is about 0. | correct | hint; best of 40 noise rules (Lopez de Prado, AFML ch. 11; Bailey and Lopez de Prado (2014)) |
| l12-too-many-models | screens[0].feedback.correct | The best of 40 noise draws is still noise. | correct | feedback; best of 40 noise rules (Lopez de Prado, AFML ch. 11; Bailey and Lopez de Prado (2014)) |
| l12-too-many-models | screens[0].feedback.generic | Not quite right. Ask what the 200-day rule could know in a market with no trend. | correct | feedback; best of 40 noise rules (Lopez de Prado, AFML ch. 11; Bailey and Lopez de Prado (2014)) |
| l12-too-many-models | screens[0].feedback.byKey.same | You took the winner's score as its skill. The 40 bars are 40 draws of noise; the tallest is the luckiest. | correct | feedback line read against its key; best of 40 noise rules (Lopez de Prado, AFML ch. 11; Bailey and Lopez de Prado (2014)) |
| l12-too-many-models | screens[0].explain.text | You met this in the testing course: a maximum chosen in sample owes nothing to the future. Here it is the s... | correct | explain; best of 40 noise rules (Lopez de Prado, AFML ch. 11; Bailey and Lopez de Prado (2014)) |
| l12-too-many-models | screens[0].explain.canvas | canvas: figure, values read into the checks | correct | explain; best of 40 noise rules (Lopez de Prado, AFML ch. 11; Bailey and Lopez de Prado (2014)) |
| l12-too-many-models | screens[1].prose | Each noise strategy's Sharpe over $T = 3$ years is roughly normal with spread $1/\sqrt 3$. The blue line is... | correct | exact E max / sqrt(3) and rule of thumb match the canvas (l12.s1.curves) |
| l12-too-many-models | screens[1].canvas | canvas: series figure, values read into the checks | correct | exact E max / sqrt(3) and rule of thumb match the canvas (l12.s1.curves) |
| l12-too-many-models | screens[1].question | What is the smallest $N$ whose mean best reaches a Sharpe of 1.0? | correct | exact E max / sqrt(3) and rule of thumb match the canvas (l12.s1.curves) |
| l12-too-many-models | screens[1].widget.answer | 15 | correct | key; exact E max / sqrt(3) and rule of thumb match the canvas (l12.s1.curves) |
| l12-too-many-models | screens[1].widget.accept | 15 exactly: 1.00. At 14 the mean best is 0.98. | correct | key; exact E max / sqrt(3) and rule of thumb match the canvas (l12.s1.curves) |
| l12-too-many-models | screens[1].widget.wrong[0] | fourteen: 14 | correct | slip value recomputed from its named mistake; exact E max / sqrt(3) and rule of thumb match the canvas (l12.s1.curves) |
| l12-too-many-models | screens[1].widget.wrong[1] | thumb: 5 | correct | slip value recomputed from its named mistake; exact E max / sqrt(3) and rule of thumb match the canvas (l12.s1.curves) |
| l12-too-many-models | screens[1].widget.wrong[2] | hundred: 100 | correct | slip value recomputed from its named mistake; exact E max / sqrt(3) and rule of thumb match the canvas (l12.s1.curves) |
| l12-too-many-models | screens[1].feedback.correct | Fifteen noise strategies are enough, on average, for a best Sharpe of 1.0. | correct | feedback; exact E max / sqrt(3) and rule of thumb match the canvas (l12.s1.curves) |
| l12-too-many-models | screens[1].feedback.generic | Not quite right. Step $N$ up and read the mean best in the caption. | correct | feedback; exact E max / sqrt(3) and rule of thumb match the canvas (l12.s1.curves) |
| l12-too-many-models | screens[1].feedback.byKey.fourteen | At 14 the mean best is 0.98, just short. One more gets there. | correct | feedback line read against its key; exact E max / sqrt(3) and rule of thumb match the canvas (l12.s1.curves) |
| l12-too-many-models | screens[1].feedback.byKey.thumb | You read the dashed rule of thumb, which runs high. Use the blue exact line. | correct | feedback line read against its key; exact E max / sqrt(3) and rule of thumb match the canvas (l12.s1.curves) |
| l12-too-many-models | screens[1].feedback.byKey.hundred | By 100 the mean best is 1.45. It crosses 1.0 much earlier. | correct | feedback line read against its key; exact E max / sqrt(3) and rule of thumb match the canvas (l12.s1.curves) |
| l12-too-many-models | screens[1].explain.text | At $N = 15$ the mean best is 1.00 and at $N = 100$ it is 1.45. It grows fast at first, then slowly, like $\... | correct | explain; exact E max / sqrt(3) and rule of thumb match the canvas (l12.s1.curves) |
| l12-too-many-models | screens[1].explain.canvas | canvas: figure, values read into the checks | correct | explain; exact E max / sqrt(3) and rule of thumb match the canvas (l12.s1.curves) |
| l12-too-many-models | screens[2].prose | The rise of the best score with the number of tries is **selection inflation**. Simulate it. Over $n$ daily... | correct | graded; 2.5076/sqrt(5) = 1.121 (l12.s2.exact); Lo (2002), sd of a Sharpe ratio is about 1/sqrt(T) |
| l12-too-many-models | screens[2].canvas | canvas: console figure, values read into the checks | correct | graded; 2.5076/sqrt(5) = 1.121 (l12.s2.exact); Lo (2002), sd of a Sharpe ratio is about 1/sqrt(T) |
| l12-too-many-models | screens[2].question | Complete `expected_max_sharpe` so it returns the mean best Sharpe, rounded to 2 places. | correct | graded; 2.5076/sqrt(5) = 1.121 (l12.s2.exact); Lo (2002), sd of a Sharpe ratio is about 1/sqrt(T) |
| l12-too-many-models | screens[2].widget.starter | code starter (10 lines) | correct | starter fails (grade-all --code); graded; 2.5076/sqrt(5) = 1.121 (l12.s2.exact); Lo (2002), sd of a Sharpe ratio is about 1/sqrt(T) |
| l12-too-many-models | screens[2].widget.solution | code solution (10 lines) | correct | model solution passes every test; graded; 2.5076/sqrt(5) = 1.121 (l12.s2.exact); Lo (2002), sd of a Sharpe ratio is about 1/sqrt(T) |
| l12-too-many-models | screens[2].widget.tests | 9 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; graded; 2.5076/sqrt(5) = 1.121 (l12.s2.exact); Lo (2002), sd of a Sharpe ratio is about 1/sqrt(T) |
| l12-too-many-models | screens[2].widget.how | Check runs 9 hidden tests. Eight compare your rounded mean with math.isclose. The last checks that one stra... | correct | key; graded; 2.5076/sqrt(5) = 1.121 (l12.s2.exact); Lo (2002), sd of a Sharpe ratio is about 1/sqrt(T) |
| l12-too-many-models | screens[2].hints[0].text | Five years of daily data is $T = 1260 / 252 = 5$ years. | correct | hint; graded; 2.5076/sqrt(5) = 1.121 (l12.s2.exact); Lo (2002), sd of a Sharpe ratio is about 1/sqrt(T) |
| l12-too-many-models | screens[2].hints[1].text | `se = np.sqrt(252 / n_obs)` is $1/\sqrt T$. | correct | hint; graded; 2.5076/sqrt(5) = 1.121 (l12.s2.exact); Lo (2002), sd of a Sharpe ratio is about 1/sqrt(T) |
| l12-too-many-models | screens[2].hints[2].text | Each row of `sharpes` is one search: `best = sharpes.max(axis=1)`. | correct | hint; graded; 2.5076/sqrt(5) = 1.121 (l12.s2.exact); Lo (2002), sd of a Sharpe ratio is about 1/sqrt(T) |
| l12-too-many-models | screens[2].feedback.correct | Your simulation gives 1.12 for the best of 100 over 5 years, the testing course's figure. | correct | feedback; graded; 2.5076/sqrt(5) = 1.121 (l12.s2.exact); Lo (2002), sd of a Sharpe ratio is about 1/sqrt(T) |
| l12-too-many-models | screens[2].feedback.generic | Some tests failed. Use `se = np.sqrt(252 / n_obs)` and take the maximum along each row. | correct | feedback; graded; 2.5076/sqrt(5) = 1.121 (l12.s2.exact); Lo (2002), sd of a Sharpe ratio is about 1/sqrt(T) |
| l12-too-many-models | screens[2].feedback.byKey.test-1 | Your best of 100 over 5 years is not 1.12. Check the spread: $1/\sqrt T$ with $T$ in years, so `np.sqrt(252... | correct | feedback line read against its key; graded; 2.5076/sqrt(5) = 1.121 (l12.s2.exact); Lo (2002), sd of a Sharpe ratio is about 1/sqrt(T) |
| l12-too-many-models | screens[2].feedback.byKey.test-9 | One strategy should give a mean best of about 0: with $N = 1$ there is nothing to choose. | correct | feedback line read against its key; graded; 2.5076/sqrt(5) = 1.121 (l12.s2.exact); Lo (2002), sd of a Sharpe ratio is about 1/sqrt(T) |
| l12-too-many-models | screens[2].explain.text | The best of 100 noise strategies over 5 years averages 1.12, as in the testing course: exactly $2.5076 / \s... | correct | explain; graded; 2.5076/sqrt(5) = 1.121 (l12.s2.exact); Lo (2002), sd of a Sharpe ratio is about 1/sqrt(T) |
| l12-too-many-models | screens[2].explain.canvas | canvas: figure, values read into the checks | correct | explain; graded; 2.5076/sqrt(5) = 1.121 (l12.s2.exact); Lo (2002), sd of a Sharpe ratio is about 1/sqrt(T) |
| l12-too-many-models | screens[3].prose | A reported best is part skill, part selection. A first haircut takes off what noise alone would give the be... | correct | haircut by subtraction; own mutant first fails test 4 |
| l12-too-many-models | screens[3].canvas | canvas: table figure, values read into the checks | correct | haircut by subtraction; own mutant first fails test 4 |
| l12-too-many-models | screens[3].question | Complete `haircut` so it returns the best Sharpe minus the noise best, rounded to 2 places. | correct | haircut by subtraction; own mutant first fails test 4 |
| l12-too-many-models | screens[3].widget.starter | code starter (5 lines) | correct | starter fails (grade-all --code); haircut by subtraction; own mutant first fails test 4 |
| l12-too-many-models | screens[3].widget.solution | code solution (5 lines) | correct | model solution passes every test; haircut by subtraction; own mutant first fails test 4 |
| l12-too-many-models | screens[3].widget.tests | 6 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; haircut by subtraction; own mutant first fails test 4 |
| l12-too-many-models | screens[3].widget.how | Check runs 6 hidden tests. Each compares your rounded haircut with math.isclose. Call `expected_max_sharpe(... | correct | key; haircut by subtraction; own mutant first fails test 4 |
| l12-too-many-models | screens[3].hints[0].text | The noise best comes from the function you wrote on the last screen. | correct | hint; haircut by subtraction; own mutant first fails test 4 |
| l12-too-many-models | screens[3].hints[1].text | `expected_max_sharpe(n_trials, n_obs, 1, 20000)`. | correct | hint; haircut by subtraction; own mutant first fails test 4 |
| l12-too-many-models | screens[3].hints[2].text | Subtract it from `best_sharpe` and round to 2 places. | correct | hint; haircut by subtraction; own mutant first fails test 4 |
| l12-too-many-models | screens[3].feedback.correct | A Sharpe of 1.3 from 40 tries on 3 years keeps 0.05. | correct | feedback; haircut by subtraction; own mutant first fails test 4 |
| l12-too-many-models | screens[3].feedback.generic | Some tests failed. Subtract `expected_max_sharpe(n_trials, n_obs, 1, 20000)` from the best. | correct | feedback; haircut by subtraction; own mutant first fails test 4 |
| l12-too-many-models | screens[3].feedback.byKey.test-4 | A haircut can be negative: 1.0 from 30 tries is below the noise best of 1.18. Do not clip it at 0. | correct | feedback line read against its key; haircut by subtraction; own mutant first fails test 4 |
| l12-too-many-models | screens[3].explain.text | 1.3 from the best of 40 on 3 years keeps 0.05: nearly all of it is selection. 1.0 from 30 tries is below wh... | correct | explain; haircut by subtraction; own mutant first fails test 4 |
| l12-too-many-models | screens[3].explain.canvas | canvas: figure, values read into the checks | correct | explain; haircut by subtraction; own mutant first fails test 4 |
| l12-too-many-models | screens[4].prose | Edge case. Lookbacks of 100 and 105 days trade almost the same positions, so their Sharpes move together. H... | correct | MC 0.394 (l12.s4.mc.correlated); sqrt(0.1) x 1.2475 |
| l12-too-many-models | screens[4].canvas | canvas: bars figure, values read into the checks | correct | MC 0.394 (l12.s4.mc.correlated); sqrt(0.1) x 1.2475 |
| l12-too-many-models | screens[4].question | Independent tries gave a mean best of 1.25. Where does the mean best of these 40 sit? | correct | MC 0.394 (l12.s4.mc.correlated); sqrt(0.1) x 1.2475 |
| l12-too-many-models | screens[4].widget.options[0].text | KEY: Near 0.39 | correct | key; MC 0.394 (l12.s4.mc.correlated); sqrt(0.1) x 1.2475 |
| l12-too-many-models | screens[4].widget.options[1].text | Near 1.25: it is still 40 tries | correct | key; MC 0.394 (l12.s4.mc.correlated); sqrt(0.1) x 1.2475 |
| l12-too-many-models | screens[4].widget.options[1].why | You counted lookbacks, not independent chances. Correlated tries rise and fall together, so the best gains ... | correct | wrong option; MC 0.394 (l12.s4.mc.correlated); sqrt(0.1) x 1.2475 |
| l12-too-many-models | screens[4].widget.options[2].text | At 0: correlated tries cannot inflate | correct | key; MC 0.394 (l12.s4.mc.correlated); sqrt(0.1) x 1.2475 |
| l12-too-many-models | screens[4].widget.options[2].why | Correlation 0.9 is not 1. The small independent part still gives a little to choose from. | correct | wrong option; MC 0.394 (l12.s4.mc.correlated); sqrt(0.1) x 1.2475 |
| l12-too-many-models | screens[4].widget.options[3].text | Above 1.25: correlation adds risk | correct | key; MC 0.394 (l12.s4.mc.correlated); sqrt(0.1) x 1.2475 |
| l12-too-many-models | screens[4].widget.options[3].why | Correlation narrows the spread between tries. Less spread means less to gain by picking the best. | correct | wrong option; MC 0.394 (l12.s4.mc.correlated); sqrt(0.1) x 1.2475 |
| l12-too-many-models | screens[4].hints[0].text | Run 1,000 searches and look where the bars pile up. | correct | hint; MC 0.394 (l12.s4.mc.correlated); sqrt(0.1) x 1.2475 |
| l12-too-many-models | screens[4].hints[1].text | If every try moved together exactly, how many choices would there really be? | correct | hint; MC 0.394 (l12.s4.mc.correlated); sqrt(0.1) x 1.2475 |
| l12-too-many-models | screens[4].hints[2].text | Only the independent part, with spread $\sqrt{0.1} = 0.316$, can be chosen on: $0.316 \times 1.2475 \approx... | correct | hint; MC 0.394 (l12.s4.mc.correlated); sqrt(0.1) x 1.2475 |
| l12-too-many-models | screens[4].feedback.correct | Correlated tries inflate far less: about 0.39. | correct | feedback; MC 0.394 (l12.s4.mc.correlated); sqrt(0.1) x 1.2475 |
| l12-too-many-models | screens[4].feedback.generic | Not quite right. Run the searches and see where the bars centre. | correct | feedback; MC 0.394 (l12.s4.mc.correlated); sqrt(0.1) x 1.2475 |
| l12-too-many-models | screens[4].feedback.byKey.same | You counted lookbacks, not independent chances. Tries that move together offer little to choose between. | correct | feedback line read against its key; MC 0.394 (l12.s4.mc.correlated); sqrt(0.1) x 1.2475 |
| l12-too-many-models | screens[4].explain.text | Each try is a shared part plus an independent part with spread $\sqrt{0.1} = 0.316$, so the mean best is $0... | correct | explain; MC 0.394 (l12.s4.mc.correlated); sqrt(0.1) x 1.2475 |
| l12-too-many-models | screens[4].explain.canvas | canvas: figure, values read into the checks | correct | explain; MC 0.394 (l12.s4.mc.correlated); sqrt(0.1) x 1.2475 |
| l12-too-many-models | screens[5].prose | A researcher plots 30 candidate signals, drops the 27 that look flat, and backtests the other 3 properly. T... | correct | E max of 3 and 30 over sqrt(3): 0.49 and 1.18; Gelman and Loken (2013) |
| l12-too-many-models | screens[5].canvas | canvas: series figure, values read into the checks | correct | E max of 3 and 30 over sqrt(3): 0.49 and 1.18; Gelman and Loken (2013) |
| l12-too-many-models | screens[5].question | How many trials should the haircut count? | correct | E max of 3 and 30 over sqrt(3): 0.49 and 1.18; Gelman and Loken (2013) |
| l12-too-many-models | screens[5].widget.options[0].text | KEY: 30 | correct | key; E max of 3 and 30 over sqrt(3): 0.49 and 1.18; Gelman and Loken (2013) |
| l12-too-many-models | screens[5].widget.options[1].text | 3 | correct | key; E max of 3 and 30 over sqrt(3): 0.49 and 1.18; Gelman and Loken (2013) |
| l12-too-many-models | screens[5].widget.options[1].why | You counted only the backtests. Choosing 3 of 30 by looking at their charts already tested all 30 against t... | correct | wrong option; E max of 3 and 30 over sqrt(3): 0.49 and 1.18; Gelman and Loken (2013) |
| l12-too-many-models | screens[5].widget.options[2].text | 1: only the best was reported | correct | key; E max of 3 and 30 over sqrt(3): 0.49 and 1.18; Gelman and Loken (2013) |
| l12-too-many-models | screens[5].widget.options[2].why | Reporting one result does not undo the others. Every idea that met the data is a trial. | correct | wrong option; E max of 3 and 30 over sqrt(3): 0.49 and 1.18; Gelman and Loken (2013) |
| l12-too-many-models | screens[5].widget.options[3].text | 33: the 30 looks plus the 3 backtests | correct | key; E max of 3 and 30 over sqrt(3): 0.49 and 1.18; Gelman and Loken (2013) |
| l12-too-many-models | screens[5].widget.options[3].why | The 3 backtested signals were among the 30. Count each idea once. | correct | wrong option; E max of 3 and 30 over sqrt(3): 0.49 and 1.18; Gelman and Loken (2013) |
| l12-too-many-models | screens[5].hints[0].text | Which signals met the data before the backtests began? | correct | hint; E max of 3 and 30 over sqrt(3): 0.49 and 1.18; Gelman and Loken (2013) |
| l12-too-many-models | screens[5].hints[1].text | Looking at a chart and dropping a signal is a decision made with the data. | correct | hint; E max of 3 and 30 over sqrt(3): 0.49 and 1.18; Gelman and Loken (2013) |
| l12-too-many-models | screens[5].hints[2].text | All 30 were judged on the data. Count 30; with $N = 30$ the noise best is 1.18. | correct | hint; E max of 3 and 30 over sqrt(3): 0.49 and 1.18; Gelman and Loken (2013) |
| l12-too-many-models | screens[5].feedback.correct | Thirty ideas met the data, so $N = 30$. | correct | feedback; E max of 3 and 30 over sqrt(3): 0.49 and 1.18; Gelman and Loken (2013) |
| l12-too-many-models | screens[5].feedback.generic | Not quite right. Count every idea that was judged on the data, by eye or by backtest. | correct | feedback; E max of 3 and 30 over sqrt(3): 0.49 and 1.18; Gelman and Loken (2013) |
| l12-too-many-models | screens[5].feedback.byKey.three | You counted only the backtests. The 27 dropped by eye were tested too, just informally. | correct | feedback line read against its key; E max of 3 and 30 over sqrt(3): 0.49 and 1.18; Gelman and Loken (2013) |
| l12-too-many-models | screens[5].explain.text | With $N = 3$ the noise best is 0.49 and 1.2 looks strong; with $N = 30$ it is 1.18 and 1.2 is ordinary. Cho... | correct | explain; E max of 3 and 30 over sqrt(3): 0.49 and 1.18; Gelman and Loken (2013) |
| l12-too-many-models | screens[5].explain.canvas | canvas: figure, values read into the checks | correct | explain; E max of 3 and 30 over sqrt(3): 0.49 and 1.18; Gelman and Loken (2013) |
| l12-too-many-models | screens[6].prose | The fix is a **research log**: every idea that meets the data gets a line. That includes ideas that failed ... | correct | own mutants first fail tests 1 and 5 |
| l12-too-many-models | screens[6].canvas | canvas: console figure, values read into the checks | correct | own mutants first fail tests 1 and 5 |
| l12-too-many-models | screens[6].question | Complete `trials_log_count` so it counts the distinct trials in a log. | correct | own mutants first fail tests 1 and 5 |
| l12-too-many-models | screens[6].widget.starter | code starter (6 lines) | correct | starter fails (grade-all --code); own mutants first fail tests 1 and 5 |
| l12-too-many-models | screens[6].widget.solution | code solution (7 lines) | correct | model solution passes every test; own mutants first fail tests 1 and 5 |
| l12-too-many-models | screens[6].widget.tests | 8 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; own mutants first fail tests 1 and 5 |
| l12-too-many-models | screens[6].widget.how | Check runs 8 hidden tests on small logs. Each compares your count with ==. Pure Python is enough. | correct | key; own mutants first fail tests 1 and 5 |
| l12-too-many-models | screens[6].hints[0].text | Which actions mean an idea met the data? | correct | hint; own mutants first fail tests 1 and 5 |
| l12-too-many-models | screens[6].hints[1].text | Only `fit` and `look` count, and a config counts once however often it appears. | correct | hint; own mutants first fail tests 1 and 5 |
| l12-too-many-models | screens[6].hints[2].text | A set comprehension: `len({c for a, c in log if a in ("fit", "look")})`. | correct | hint; own mutants first fail tests 1 and 5 |
| l12-too-many-models | screens[6].feedback.correct | Distinct configs that were fitted or looked at. | correct | feedback; own mutants first fail tests 1 and 5 |
| l12-too-many-models | screens[6].feedback.generic | Some tests failed. Keep `fit` and `look` events, then count distinct configs. | correct | feedback; own mutants first fail tests 1 and 5 |
| l12-too-many-models | screens[6].feedback.byKey.test-1 | Your count of the shown log is not 3. `mom_20` appears twice but is one trial, and `value_chart` was looked... | correct | feedback line read against its key; own mutants first fail tests 1 and 5 |
| l12-too-many-models | screens[6].feedback.byKey.test-5 | Dropping a config does not untry it. Once fitted, it stays in the count. | correct | feedback line read against its key; own mutants first fail tests 1 and 5 |
| l12-too-many-models | screens[6].explain.text | The log shown has 3 trials: `mom_20`, `mom_60` and `value_chart`. Refitting `mom_20` adds nothing, and drop... | correct | explain; own mutants first fail tests 1 and 5 |
| l12-too-many-models | screens[7].prose | Take $N$ independent noise strategies over $T$ years. Their best Sharpe averages about a fifth under $$\fra... | imprecise | finding 4: a fifth under holds near N = 40 (20%); 43% at N = 3, 28% at N = 10, 13% at N = 1000 |
| l12-too-many-models | screens[7].question | By the rule, what Sharpe does the best of 40 noise strategies over 3 years reach? | correct | sqrt(2 ln 40)/sqrt(3) = 1.568; shortfall by N in l12.s7.fifth-for-every-N |
| l12-too-many-models | screens[7].widget.answer | 1.57 | correct | key; sqrt(2 ln 40)/sqrt(3) = 1.568; shortfall by N in l12.s7.fifth-for-every-N |
| l12-too-many-models | screens[7].widget.accept | 1.57: $\sqrt{2 \ln 40} / \sqrt 3 = 2.716 / 1.732$. | correct | key; sqrt(2 ln 40)/sqrt(3) = 1.568; shortfall by N in l12.s7.fifth-for-every-N |
| l12-too-many-models | screens[7].widget.wrong[0] | exact: 1.25 | correct | slip value recomputed from its named mistake; sqrt(2 ln 40)/sqrt(3) = 1.568; shortfall by N in l12.s7.fifth-for-every-N |
| l12-too-many-models | screens[7].widget.wrong[1] | nosqrtT: 2.72 | correct | slip value recomputed from its named mistake; sqrt(2 ln 40)/sqrt(3) = 1.568; shortfall by N in l12.s7.fifth-for-every-N |
| l12-too-many-models | screens[7].feedback.correct | $2.716 / 1.732 = 1.57$. | correct | feedback; sqrt(2 ln 40)/sqrt(3) = 1.568; shortfall by N in l12.s7.fifth-for-every-N |
| l12-too-many-models | screens[7].feedback.generic | Not quite right. Compute $\sqrt{2 \ln 40}$, then divide by $\sqrt 3$. | correct | feedback; sqrt(2 ln 40)/sqrt(3) = 1.568; shortfall by N in l12.s7.fifth-for-every-N |
| l12-too-many-models | screens[7].feedback.byKey.exact | That is the exact simulated mean. The rule of thumb runs higher: compute $\sqrt{2\ln 40}/\sqrt 3$. | correct | feedback line read against its key; sqrt(2 ln 40)/sqrt(3) = 1.568; shortfall by N in l12.s7.fifth-for-every-N |
| l12-too-many-models | screens[7].feedback.byKey.nosqrtT | You stopped at $\sqrt{2\ln 40}$. Divide by $\sqrt 3$ to turn it into a 3-year Sharpe. | correct | feedback line read against its key; sqrt(2 ln 40)/sqrt(3) = 1.568; shortfall by N in l12.s7.fifth-for-every-N |
| l12-too-many-models | screens[7].explain.text | $\sqrt{2 \ln 40} = 2.716$ and $2.716/\sqrt 3 = 1.57$, above the exact 1.25. The rule is a cautious ceiling;... | correct | explain; sqrt(2 ln 40)/sqrt(3) = 1.568; shortfall by N in l12.s7.fifth-for-every-N |
| l12-too-many-models | screens[8].prose | Two facts from the testing course. A noise Sharpe over $T$ years is about $Z_i / \sqrt T$, with $Z_i$ stand... | correct | E max <= sqrt(2 ln N) (Jensen bound); P(max > bound) 11% to 15% |
| l12-too-many-models | screens[8].question | Put the lines of the argument in order. | correct | E max <= sqrt(2 ln N) (Jensen bound); P(max > bound) 11% to 15% |
| l12-too-many-models | screens[8].widget.lines[0] | $\widehat{\mathrm{SR}}_i \approx Z_i / \sqrt T$ for each of the $N$ noise strategies | correct | key; E max <= sqrt(2 ln N) (Jensen bound); P(max > bound) 11% to 15% |
| l12-too-many-models | screens[8].widget.lines[1] | $\max_i \widehat{\mathrm{SR}}_i \approx (\max_i Z_i) / \sqrt T$, since dividing by the same $\sqrt T$ keeps... | correct | key; E max <= sqrt(2 ln N) (Jensen bound); P(max > bound) 11% to 15% |
| l12-too-many-models | screens[8].widget.lines[2] | $\max_i Z_i \lesssim \sqrt{2 \ln N}$, the bound for $N$ standard normals | correct | key; E max <= sqrt(2 ln N) (Jensen bound); P(max > bound) 11% to 15% |
| l12-too-many-models | screens[8].widget.lines[3] | $\max_i \widehat{\mathrm{SR}}_i \lesssim \sqrt{2 \ln N} / \sqrt T$, combining the last two lines | correct | key; E max <= sqrt(2 ln N) (Jensen bound); P(max > bound) 11% to 15% |
| l12-too-many-models | screens[8].widget.answer | ["a", "b", "c", "d"] | correct | key; E max <= sqrt(2 ln N) (Jensen bound); P(max > bound) 11% to 15% |
| l12-too-many-models | screens[8].widget.same | [["b", "c"]] | correct | key; E max <= sqrt(2 ln N) (Jensen bound); P(max > bound) 11% to 15% |
| l12-too-many-models | screens[8].hints[0].text | Start from one strategy's Sharpe. | correct | hint; E max <= sqrt(2 ln N) (Jensen bound); P(max > bound) 11% to 15% |
| l12-too-many-models | screens[8].hints[1].text | Move the maximum through the division by $\sqrt T$, and bound the maximum of the $Z_i$. | correct | hint; E max <= sqrt(2 ln N) (Jensen bound); P(max > bound) 11% to 15% |
| l12-too-many-models | screens[8].hints[2].text | One Sharpe, then the maximum of them, then the bound on $\max Z_i$, then the two combined. | correct | hint; E max <= sqrt(2 ln N) (Jensen bound); P(max > bound) 11% to 15% |
| l12-too-many-models | screens[8].feedback.correct | One Sharpe, its maximum, the bound, the rule. | correct | feedback; E max <= sqrt(2 ln N) (Jensen bound); P(max > bound) 11% to 15% |
| l12-too-many-models | screens[8].feedback.generic | Not quite right. Begin with a single noise Sharpe and end with the rule. | correct | feedback; E max <= sqrt(2 ln N) (Jensen bound); P(max > bound) 11% to 15% |
| l12-too-many-models | screens[8].feedback.byKey.d | The rule combines the two lines before it, so it comes last. | correct | feedback line read against its key; E max <= sqrt(2 ln N) (Jensen bound); P(max > bound) 11% to 15% |
| l12-too-many-models | screens[8].feedback.byKey.a | Everything rests on what one noise Sharpe looks like, so that line comes first. | correct | feedback line read against its key; E max <= sqrt(2 ln N) (Jensen bound); P(max > bound) 11% to 15% |
| l12-too-many-models | screens[8].explain.text | Dividing every $Z_i$ by the same $\sqrt T$ keeps their order, so the maximum divides too. The bound on $\ma... | correct | explain; E max <= sqrt(2 ln N) (Jensen bound); P(max > bound) 11% to 15% |
| l12-too-many-models | screens[9].prose | A note proposes a trend signal: Sharpe 1.3, the best of 40 lookbacks, on 3 years of daily data. Nothing els... | correct | 1.30 - 1.25 = 0.05 |
| l12-too-many-models | screens[9].canvas | canvas: table figure, values read into the checks | correct | 1.30 - 1.25 = 0.05 |
| l12-too-many-models | screens[9].question | What Sharpe would the desk believe, after the haircut? | correct | 1.30 - 1.25 = 0.05 |
| l12-too-many-models | screens[9].widget.answer | 0.05 | correct | key; 1.30 - 1.25 = 0.05 |
| l12-too-many-models | screens[9].widget.accept | About 0.05: 1.30 minus 1.25. | correct | key; 1.30 - 1.25 = 0.05 |
| l12-too-many-models | screens[9].widget.wrong[0] | raw: 1.3 | correct | slip value recomputed from its named mistake; 1.30 - 1.25 = 0.05 |
| l12-too-many-models | screens[9].widget.wrong[1] | thumb: -0.27 | correct | slip value recomputed from its named mistake; 1.30 - 1.25 = 0.05 |
| l12-too-many-models | screens[9].hints[0].text | Subtract what noise gives the best of 40 over 3 years. | correct | hint; 1.30 - 1.25 = 0.05 |
| l12-too-many-models | screens[9].hints[1].text | The simulated noise best is 1.25. | correct | hint; 1.30 - 1.25 = 0.05 |
| l12-too-many-models | screens[9].hints[2].text | $1.30 - 1.25 = 0.05$. | correct | hint; 1.30 - 1.25 = 0.05 |
| l12-too-many-models | screens[9].feedback.correct | About 0.05: almost nothing. | correct | feedback; 1.30 - 1.25 = 0.05 |
| l12-too-many-models | screens[9].feedback.generic | Not quite right. Subtract the simulated noise best, 1.25, from 1.30. | correct | feedback; 1.30 - 1.25 = 0.05 |
| l12-too-many-models | screens[9].feedback.byKey.raw | That is the reported best. Take off what the best of 40 noise strategies gives. | correct | feedback line read against its key; 1.30 - 1.25 = 0.05 |
| l12-too-many-models | screens[9].feedback.byKey.thumb | You used the rule of thumb, a ceiling. The simulated 1.25 is the better estimate; either way little is left. | correct | feedback line read against its key; 1.30 - 1.25 = 0.05 |
| l12-too-many-models | screens[9].explain.text | $1.30 - 1.25 = 0.05$: the desk believes a Sharpe near 0, and wants a locked test on data the search never s... | correct | explain; 1.30 - 1.25 = 0.05 |
| l12-too-many-models | screens[9].explain.canvas | canvas: figure, values read into the checks | correct | explain; 1.30 - 1.25 = 0.05 |
| l12-too-many-models | summary.ideas | ["The best of $N$ noise strategies grows like $\\sqrt{2\\ln N}/\\sqrt T$: 1.12 for 100 over 5 years, 1.25 f... | correct | summary of the screens above |
| l12-too-many-models | summary.formula.name | Best of $N$ noise Sharpes | correct | summary of the screens above |
| l12-too-many-models | summary.formula.tex | E\big[\max_i \widehat{\mathrm{SR}}_i\big] \lesssim \dfrac{\sqrt{2 \ln N}}{\sqrt T} | correct | summary of the screens above |
| l12-too-many-models | summary.formula.note | T in years; the simulated mean is about a fifth lower: 1.25 against 1.57 for 40 tries over 3 years. | correct | summary of the screens above |
| l12-too-many-models | summary.trap | Counting only the models you kept, or saying "we only tried three" when they were picked from thirty by eye. | correct | summary of the screens above |
| l12-too-many-models | quiz[0].prose | Edge case. In 2019 a researcher wrote down one rule and its parameters, then ran it once on 2020 to 2024. S... | correct | N = 1 has nothing to select; SE 1/sqrt(5) = 0.447 |
| l12-too-many-models | quiz[0].question | How much selection inflation is in the 0.7? | correct | N = 1 has nothing to select; SE 1/sqrt(5) = 0.447 |
| l12-too-many-models | quiz[0].widget.options[0].text | KEY: None: with one try there is no best to choose | correct | key; N = 1 has nothing to select; SE 1/sqrt(5) = 0.447 |
| l12-too-many-models | quiz[0].widget.options[1].text | About half of it | correct | key; N = 1 has nothing to select; SE 1/sqrt(5) = 0.447 |
| l12-too-many-models | quiz[0].widget.options[1].why | You applied a haircut by habit. With $N = 1$ the noise best is 0, so nothing is taken off. | correct | wrong option; N = 1 has nothing to select; SE 1/sqrt(5) = 0.447 |
| l12-too-many-models | quiz[0].widget.options[2].text | All of it, as with any backtest | correct | key; N = 1 has nothing to select; SE 1/sqrt(5) = 0.447 |
| l12-too-many-models | quiz[0].widget.options[2].why | Selection inflation comes from choosing among tries. One pre-set try has none, though it still has ordinary... | correct | wrong option; N = 1 has nothing to select; SE 1/sqrt(5) = 0.447 |
| l12-too-many-models | quiz[0].widget.options[3].text | $\sqrt{2\ln 1}$, which is undefined | correct | key; N = 1 has nothing to select; SE 1/sqrt(5) = 0.447 |
| l12-too-many-models | quiz[0].widget.options[3].why | $\ln 1 = 0$, so the rule gives 0: no inflation. | correct | wrong option; N = 1 has nothing to select; SE 1/sqrt(5) = 0.447 |
| l12-too-many-models | quiz[0].feedback.correct | $N = 1$: nothing to choose, nothing to deflate. | correct | feedback; N = 1 has nothing to select; SE 1/sqrt(5) = 0.447 |
| l12-too-many-models | quiz[0].feedback.generic | Not quite right. Ask how many tries the 0.7 was chosen from. | correct | feedback; N = 1 has nothing to select; SE 1/sqrt(5) = 0.447 |
| l12-too-many-models | quiz[0].feedback.byKey.some | With one pre-set try the noise best is 0, so the haircut is 0. | correct | feedback line read against its key; N = 1 has nothing to select; SE 1/sqrt(5) = 0.447 |
| l12-too-many-models | quiz[0].explain.text | With $N = 1$ the expected best of noise is 0. The 0.7 still has the usual standard error, $1/\sqrt 5 = 0.45... | correct | explain; N = 1 has nothing to select; SE 1/sqrt(5) = 0.447 |
| l12-too-many-models | quiz[1].prose | A walk-forward test gives five fold Sharpes: 0.2, −0.4, 1.6, 0.1 and −0.3. The note reports 1.6, "on the mo... | correct | mean 0.24 |
| l12-too-many-models | quiz[1].question | What is the honest summary: the mean fold Sharpe? | correct | mean 0.24 |
| l12-too-many-models | quiz[1].widget.answer | 0.24 | correct | key; mean 0.24 |
| l12-too-many-models | quiz[1].widget.accept | 0.24: $1.2 / 5$. | correct | key; mean 0.24 |
| l12-too-many-models | quiz[1].widget.wrong[0] | best: 1.6 | correct | slip value recomputed from its named mistake; mean 0.24 |
| l12-too-many-models | quiz[1].widget.wrong[1] | median: 0.1 | correct | slip value recomputed from its named mistake; mean 0.24 |
| l12-too-many-models | quiz[1].feedback.correct | $(0.2 - 0.4 + 1.6 + 0.1 - 0.3) / 5 = 0.24$. | correct | feedback; mean 0.24 |
| l12-too-many-models | quiz[1].feedback.generic | Not quite right. Add the five fold Sharpes and divide by 5. | correct | feedback; mean 0.24 |
| l12-too-many-models | quiz[1].feedback.byKey.best | 1.6 is the best fold. Reporting it is selection among 5 folds. | correct | feedback line read against its key; mean 0.24 |
| l12-too-many-models | quiz[1].explain.text | The five folds sum to 1.2, so the mean is 0.24. Reporting the best fold is choosing the best of 5 tries. | correct | explain; mean 0.24 |
| l12-too-many-models | quiz[2].prose | A team chose the best of 200 settings by cross-validation on 2010 to 2020. | correct | locked test set used once |
| l12-too-many-models | quiz[2].question | Which gives an honest estimate of how the chosen setting will do? | correct | locked test set used once |
| l12-too-many-models | quiz[2].widget.options[0].text | KEY: Score it once on 2021 to 2024, held back from the search | correct | key; locked test set used once |
| l12-too-many-models | quiz[2].widget.options[1].text | Its CV score from the search | correct | key; locked test set used once |
| l12-too-many-models | quiz[2].widget.options[1].why | That score is the best of 200, so it carries selection inflation. | correct | wrong option; locked test set used once |
| l12-too-many-models | quiz[2].widget.options[2].text | Re-test the top 10 on 2021 to 2024 and keep the best | correct | key; locked test set used once |
| l12-too-many-models | quiz[2].widget.options[2].why | Choosing among 10 on the test years turns them into a search too. | correct | wrong option; locked test set used once |
| l12-too-many-models | quiz[2].widget.options[3].text | Rerun the search with more folds | correct | key; locked test set used once |
| l12-too-many-models | quiz[2].widget.options[3].why | More folds sharpen each score, but the best of 200 is still inflated. | correct | wrong option; locked test set used once |
| l12-too-many-models | quiz[2].feedback.correct | A locked test set used once. | correct | feedback; locked test set used once |
| l12-too-many-models | quiz[2].feedback.generic | Not quite right. Find the option where the score was not used to choose. | correct | feedback; locked test set used once |
| l12-too-many-models | quiz[2].feedback.byKey.retest | Keeping the best of 10 on the test years is a new search. | correct | feedback line read against its key; locked test set used once |
| l12-too-many-models | quiz[2].explain.text | A test set used once, after the choice, has no selection in it. Nested CV does the same job inside the data... | correct | explain; locked test set used once |
| l12-too-many-models | quiz[3].prose | Looking at a backtest chart, a researcher drops 2020 "as an outlier". She also switches from monthly to wee... | correct | forking paths (Gelman and Loken 2013) |
| l12-too-many-models | quiz[3].question | Do these choices add to $N$? | correct | forking paths (Gelman and Loken 2013) |
| l12-too-many-models | quiz[3].widget.options[0].text | KEY: Yes: each was a choice made by looking at the results | correct | key; forking paths (Gelman and Loken 2013) |
| l12-too-many-models | quiz[3].widget.options[1].text | No: no model was fitted | correct | key; forking paths (Gelman and Loken 2013) |
| l12-too-many-models | quiz[3].widget.options[1].why | You counted only fits. A choice made after seeing results is a trial even with no fit. | correct | wrong option; forking paths (Gelman and Loken 2013) |
| l12-too-many-models | quiz[3].widget.options[2].text | Only the rebalancing switch | correct | key; forking paths (Gelman and Loken 2013) |
| l12-too-many-models | quiz[3].widget.options[2].why | Dropping a year after seeing it hurt is also a choice made with the data. | correct | wrong option; forking paths (Gelman and Loken 2013) |
| l12-too-many-models | quiz[3].widget.options[3].text | No, if each choice has a good story | correct | key; forking paths (Gelman and Loken 2013) |
| l12-too-many-models | quiz[3].widget.options[3].why | A story found after the result is how forking paths look from the inside. | correct | wrong option; forking paths (Gelman and Loken 2013) |
| l12-too-many-models | quiz[3].feedback.correct | Choices made while looking at the data count as trials. | correct | feedback; forking paths (Gelman and Loken 2013) |
| l12-too-many-models | quiz[3].feedback.generic | Not quite right. Ask whether each choice was made after seeing results. | correct | feedback; forking paths (Gelman and Loken 2013) |
| l12-too-many-models | quiz[3].feedback.byKey.no | You counted only fits. Choices made after seeing results are trials too. | correct | feedback line read against its key; forking paths (Gelman and Loken 2013) |
| l12-too-many-models | quiz[3].explain.text | Each choice picked one path of several after seeing which looked better. Log them as trials, or make them b... | correct | explain; forking paths (Gelman and Loken 2013) |
| l2-rotating-folds | title | Rotating the test fold | correct | matches the lesson's content |
| l2-rotating-folds | objectives | ["Run $k$-fold cross-validation and read its spread."] | correct | matches the lesson's content |
| l2-rotating-folds | screens[0].prose | Lesson 1 ended with a small book: one small test set is too noisy to trust. Here are 20 loans. We want ever... | correct | 20 / 4 = 5 |
| l2-rotating-folds | screens[0].canvas | canvas: Twenty loans, numbered 1 to 20 | correct | 20 / 4 = 5 |
| l2-rotating-folds | screens[0].question | How many rounds do we need? | correct | 20 / 4 = 5 |
| l2-rotating-folds | screens[0].widget.answer | 5 | correct | key; 20 / 4 = 5 |
| l2-rotating-folds | screens[0].widget.wrong[0] | each: 20 | correct | slip value recomputed from its named mistake; 20 / 4 = 5 |
| l2-rotating-folds | screens[0].widget.wrong[1] | four: 4 | correct | slip value recomputed from its named mistake; 20 / 4 = 5 |
| l2-rotating-folds | screens[0].hints[0].text | Each round tests 4 new loans. | correct | hint; 20 / 4 = 5 |
| l2-rotating-folds | screens[0].hints[1].text | Twenty loans, four at a time, with no loan tested twice. | correct | hint; 20 / 4 = 5 |
| l2-rotating-folds | screens[0].hints[2].text | 20 divided by 4 is 5 rounds. | correct | hint; 20 / 4 = 5 |
| l2-rotating-folds | screens[0].feedback.correct | Five rounds of four cover all twenty loans once. | correct | feedback; 20 / 4 = 5 |
| l2-rotating-folds | screens[0].feedback.generic | Not quite right. Divide the loans among rounds of four. | correct | feedback; 20 / 4 = 5 |
| l2-rotating-folds | screens[0].feedback.byKey.each | That is one round per loan, testing one loan at a time. With 4 test loans a round you need fewer. | correct | feedback line read against its key; 20 / 4 = 5 |
| l2-rotating-folds | screens[0].feedback.byKey.four | Four is the size of each round, not the number of rounds. | correct | feedback line read against its key; 20 / 4 = 5 |
| l2-rotating-folds | screens[0].explain.text | Twenty loans in groups of four make five groups. Each round holds one group out and fits on the other sixte... | correct | explain; 20 / 4 = 5 |
| l2-rotating-folds | screens[0].explain.canvas | canvas: figure, values read into the checks | correct | explain; 20 / 4 = 5 |
| l2-rotating-folds | screens[1].prose | The loans were shuffled and cut into five groups of four, called **folds**. Slide through the rounds. The s... | correct | each row tested once, fitted on k - 1 times (James et al., ISLR ch. 5.1.3) |
| l2-rotating-folds | screens[1].canvas | canvas: grid figure, values read into the checks | correct | each row tested once, fitted on k - 1 times (James et al., ISLR ch. 5.1.3) |
| l2-rotating-folds | screens[1].question | Over the five rounds, how many times is loan 7 used for fitting? | correct | each row tested once, fitted on k - 1 times (James et al., ISLR ch. 5.1.3) |
| l2-rotating-folds | screens[1].widget.answer | 4 | correct | key; each row tested once, fitted on k - 1 times (James et al., ISLR ch. 5.1.3) |
| l2-rotating-folds | screens[1].widget.wrong[0] | once: 1 | correct | slip value recomputed from its named mistake; each row tested once, fitted on k - 1 times (James et al., ISLR ch. 5.1.3) |
| l2-rotating-folds | screens[1].widget.wrong[1] | all: 5 | correct | slip value recomputed from its named mistake; each row tested once, fitted on k - 1 times (James et al., ISLR ch. 5.1.3) |
| l2-rotating-folds | screens[1].hints[0].text | Find the round where loan 7 is shaded. | correct | hint; each row tested once, fitted on k - 1 times (James et al., ISLR ch. 5.1.3) |
| l2-rotating-folds | screens[1].hints[1].text | Loan 7 is tested in round 2. | correct | hint; each row tested once, fitted on k - 1 times (James et al., ISLR ch. 5.1.3) |
| l2-rotating-folds | screens[1].hints[2].text | It is tested once, so it is in the fitting rows in the other four rounds. | correct | hint; each row tested once, fitted on k - 1 times (James et al., ISLR ch. 5.1.3) |
| l2-rotating-folds | screens[1].feedback.correct | Tested once, fitted on four times. | correct | feedback; each row tested once, fitted on k - 1 times (James et al., ISLR ch. 5.1.3) |
| l2-rotating-folds | screens[1].feedback.generic | Not quite right. Count the rounds where loan 7 is not shaded. | correct | feedback; each row tested once, fitted on k - 1 times (James et al., ISLR ch. 5.1.3) |
| l2-rotating-folds | screens[1].feedback.byKey.once | One is how often loan 7 is tested. In every other round it helps fit the model. | correct | feedback line read against its key; each row tested once, fitted on k - 1 times (James et al., ISLR ch. 5.1.3) |
| l2-rotating-folds | screens[1].feedback.byKey.all | In round 2 loan 7 is in the test fold, so it cannot be in that round’s fitting rows. | correct | feedback line read against its key; each row tested once, fitted on k - 1 times (James et al., ISLR ch. 5.1.3) |
| l2-rotating-folds | screens[1].explain.text | Loan 7 is shaded only in round 2. In rounds 1, 3, 4 and 5 it is one of the sixteen fitting loans. Every loa... | correct | explain; each row tested once, fitted on k - 1 times (James et al., ISLR ch. 5.1.3) |
| l2-rotating-folds | screens[1].explain.canvas | canvas: figure, values read into the checks | correct | explain; each row tested once, fitted on k - 1 times (James et al., ISLR ch. 5.1.3) |
| l2-rotating-folds | screens[2].prose | This is **$k$-fold cross-validation**, here with $k = 5$. `KFold(n_splits=5, shuffle=True, random_state=0)`... | correct | KFold(5, shuffle, seed 0) order reproduced, check l2.s2.shuffled-order |
| l2-rotating-folds | screens[2].canvas | canvas: grid figure, values read into the checks | correct | KFold(5, shuffle, seed 0) order reproduced, check l2.s2.shuffled-order |
| l2-rotating-folds | screens[2].question | Tap the four loans in test fold 3. | correct | KFold(5, shuffle, seed 0) order reproduced, check l2.s2.shuffled-order |
| l2-rotating-folds | screens[2].widget.answer | ["r1c3", "r1c5", "r2c1", "r3c5"] | correct | key; KFold(5, shuffle, seed 0) order reproduced, check l2.s2.shuffled-order |
| l2-rotating-folds | screens[2].widget.wrong[0] | unshuffled: ['r2c4', 'r2c5', 'r3c1', 'r3c2'] | correct | slip value recomputed from its named mistake; KFold(5, shuffle, seed 0) order reproduced, check l2.s2.shuffled-order |
| l2-rotating-folds | screens[2].widget.wrong[1] | fold1: ['r1c2', 'r2c4', 'r4c4', 'r4c5'] | correct | slip value recomputed from its named mistake; KFold(5, shuffle, seed 0) order reproduced, check l2.s2.shuffled-order |
| l2-rotating-folds | screens[2].hints[0].text | The blocks of the shuffled order are the folds, in order. | correct | hint; KFold(5, shuffle, seed 0) order reproduced, check l2.s2.shuffled-order |
| l2-rotating-folds | screens[2].hints[1].text | Fold 3 is the third block of four. | correct | hint; KFold(5, shuffle, seed 0) order reproduced, check l2.s2.shuffled-order |
| l2-rotating-folds | screens[2].hints[2].text | The third block is 5, 3, 6, 15. | correct | hint; KFold(5, shuffle, seed 0) order reproduced, check l2.s2.shuffled-order |
| l2-rotating-folds | screens[2].feedback.correct | Loans 3, 5, 6 and 15: the third block of the shuffled order. | correct | feedback; KFold(5, shuffle, seed 0) order reproduced, check l2.s2.shuffled-order |
| l2-rotating-folds | screens[2].feedback.generic | Not quite right. Read the third block of the shuffled order. | correct | feedback; KFold(5, shuffle, seed 0) order reproduced, check l2.s2.shuffled-order |
| l2-rotating-folds | screens[2].feedback.byKey.unshuffled | You took loans 9 to 12, the third block before shuffling. KFold cuts the shuffled order. | correct | feedback line read against its key; KFold(5, shuffle, seed 0) order reproduced, check l2.s2.shuffled-order |
| l2-rotating-folds | screens[2].feedback.byKey.fold1 | Those are the first block, fold 1. | correct | feedback line read against its key; KFold(5, shuffle, seed 0) order reproduced, check l2.s2.shuffled-order |
| l2-rotating-folds | screens[2].explain.text | The third block of the shuffled order is 5, 3, 6, 15. Shuffling first scatters each fold across the book. W... | correct | explain; KFold(5, shuffle, seed 0) order reproduced, check l2.s2.shuffled-order |
| l2-rotating-folds | screens[2].explain.canvas | canvas: figure, values read into the checks | correct | explain; KFold(5, shuffle, seed 0) order reproduced, check l2.s2.shuffled-order |
| l2-rotating-folds | screens[3].prose | Rebuild `KFold` yourself. Shuffle `np.arange(n)` with `np.random.RandomState(seed).shuffle`, the shuffle sc... | correct | KFold fold sizes n//k with n%k extras (scikit-learn 1.6.1, run in script; graded) |
| l2-rotating-folds | screens[3].canvas | canvas: The five folds of 20 loans, seed 0 | correct | KFold fold sizes n//k with n%k extras (scikit-learn 1.6.1, run in script; graded) |
| l2-rotating-folds | screens[3].question | Complete `kfold_indices(n, k, seed)` so it matches `KFold(n_splits=k, shuffle=True, random_state=seed)`. | correct | KFold fold sizes n//k with n%k extras (scikit-learn 1.6.1, run in script; graded) |
| l2-rotating-folds | screens[3].widget.starter | code starter (13 lines) | correct | starter fails (grade-all --code); KFold fold sizes n//k with n%k extras (scikit-learn 1.6.1, run in script; graded) |
| l2-rotating-folds | screens[3].widget.solution | code solution (13 lines) | correct | model solution passes every test; KFold fold sizes n//k with n%k extras (scikit-learn 1.6.1, run in script; graded) |
| l2-rotating-folds | screens[3].widget.tests | 7 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; KFold fold sizes n//k with n%k extras (scikit-learn 1.6.1, run in script; graded) |
| l2-rotating-folds | screens[3].widget.mutants | test 1: a placeholder left in; test 3: remainder dropped; test 3: extra rows on the last folds | correct | mutants first fail at the stated test (grade-all --code); KFold fold sizes n//k with n%k extras (scikit-learn 1.6.1, run in script; graded) |
| l2-rotating-folds | screens[3].widget.how | Check runs 7 hidden tests that compare your folds exactly with scikit-learn 1.6.1’s `KFold` output, includi... | correct | key; KFold fold sizes n//k with n%k extras (scikit-learn 1.6.1, run in script; graded) |
| l2-rotating-folds | screens[3].hints[0].text | Write the sizes first: `[n // k + (1 if f < n % k else 0) for f in range(k)]`. | correct | hint; KFold fold sizes n//k with n%k extras (scikit-learn 1.6.1, run in script; graded) |
| l2-rotating-folds | screens[3].hints[1].text | Test is `np.sort(idx[start:start + size])`. | correct | hint; KFold fold sizes n//k with n%k extras (scikit-learn 1.6.1, run in script; graded) |
| l2-rotating-folds | screens[3].hints[2].text | Train is everything else: `np.sort(np.concatenate([idx[:start], idx[start + size:]]))`. | correct | hint; KFold fold sizes n//k with n%k extras (scikit-learn 1.6.1, run in script; graded) |
| l2-rotating-folds | screens[3].feedback.correct | Your folds match scikit-learn row for row. | correct | feedback; KFold fold sizes n//k with n%k extras (scikit-learn 1.6.1, run in script; graded) |
| l2-rotating-folds | screens[3].feedback.generic | Some tests failed. For $n = 10$, $k = 5$, seed 0 the first test fold is `[2, 8]`. | correct | feedback; KFold fold sizes n//k with n%k extras (scikit-learn 1.6.1, run in script; graded) |
| l2-rotating-folds | screens[3].feedback.byKey.error | Your code did not load, so no test ran. Look for a syntax slip, such as a missing bracket, colon or indent,... | correct | feedback line read against its key; KFold fold sizes n//k with n%k extras (scikit-learn 1.6.1, run in script; graded) |
| l2-rotating-folds | screens[3].feedback.byKey.test-1 | If test 1 stopped with an error, fill in `sizes`, `test` and `train`. Each fold is a pair of sorted arrays:... | correct | feedback line read against its key; KFold fold sizes n//k with n%k extras (scikit-learn 1.6.1, run in script; graded) |
| l2-rotating-folds | screens[3].feedback.byKey.test-3 | For 11 rows in 3 folds the sizes are 4, 4, 3: the first $n \bmod k$ folds take the extra rows. | correct | feedback line read against its key; KFold fold sizes n//k with n%k extras (scikit-learn 1.6.1, run in script; graded) |
| l2-rotating-folds | screens[3].explain.text | KFold shuffles once, then cuts consecutive blocks, so the folds are disjoint and cover every row. The first... | correct | explain; KFold fold sizes n//k with n%k extras (scikit-learn 1.6.1, run in script; graded) |
| l2-rotating-folds | screens[4].prose | Now the real book: 400 loans, 8 features, ridge with $\alpha = 1$, five shuffled folds. Each fold gives a t... | correct | sum 0.907, mean 0.1814, range 0.077, sd 0.0277, check l2.s4.table |
| l2-rotating-folds | screens[4].canvas | canvas: bars figure, values read into the checks | correct | sum 0.907, mean 0.1814, range 0.077, sd 0.0277, check l2.s4.table |
| l2-rotating-folds | screens[4].question | Fill in the mean of the five fold MSEs and the largest minus the smallest. | correct | sum 0.907, mean 0.1814, range 0.077, sd 0.0277, check l2.s4.table |
| l2-rotating-folds | screens[4].widget.columns | ["Summary", "Value"] | correct | key; sum 0.907, mean 0.1814, range 0.077, sd 0.0277, check l2.s4.table |
| l2-rotating-folds | screens[4].widget.rows[0] | ["Mean", {"edit": true, "answer": 0.181, "tol": {"abs": 0.001}}] | correct | key; sum 0.907, mean 0.1814, range 0.077, sd 0.0277, check l2.s4.table |
| l2-rotating-folds | screens[4].widget.rows[1] | ["Largest minus smallest", {"edit": true, "answer": 0.077, "tol": {"abs": 0.001}}] | correct | key; sum 0.907, mean 0.1814, range 0.077, sd 0.0277, check l2.s4.table |
| l2-rotating-folds | screens[4].hints[0].text | Add the five bars and divide by 5. | correct | hint; sum 0.907, mean 0.1814, range 0.077, sd 0.0277, check l2.s4.table |
| l2-rotating-folds | screens[4].hints[1].text | The five values sum to 0.907. | correct | hint; sum 0.907, mean 0.1814, range 0.077, sd 0.0277, check l2.s4.table |
| l2-rotating-folds | screens[4].hints[2].text | Mean 0.907 / 5 = 0.181; range 0.234 − 0.157 = 0.077. | correct | hint; sum 0.907, mean 0.1814, range 0.077, sd 0.0277, check l2.s4.table |
| l2-rotating-folds | screens[4].feedback.correct | Mean 0.181, range 0.077. | correct | feedback; sum 0.907, mean 0.1814, range 0.077, sd 0.0277, check l2.s4.table |
| l2-rotating-folds | screens[4].feedback.generic | Not quite right. The bars read 0.157, 0.159, 0.234, 0.181 and 0.176. | correct | feedback; sum 0.907, mean 0.1814, range 0.077, sd 0.0277, check l2.s4.table |
| l2-rotating-folds | screens[4].explain.text | The five folds average 0.181, and their sd is 0.028. Fold 3 is the odd one out at 0.234. One fold alone cou... | correct | explain; sum 0.907, mean 0.1814, range 0.077, sd 0.0277, check l2.s4.table |
| l2-rotating-folds | screens[4].explain.canvas | canvas: figure, values read into the checks | correct | explain; sum 0.907, mean 0.1814, range 0.077, sd 0.0277, check l2.s4.table |
| l2-rotating-folds | screens[5].prose | More folds means bigger training sets. At $k = n$ each fold is a single loan: **leave-one-out** (LOO). The ... | correct | table reproduced (l2.s5.table); MC sd(LOO)/sd(5-fold) = 0.985 over 6000 datasets (l2.s5.mc.loo-vs-5fold); ESL 7.10.1 on LOO bias and cost |
| l2-rotating-folds | screens[5].canvas | canvas: A linear model on 200 loans, 3 features, shuffle seed 0. | correct | table reproduced (l2.s5.table); MC sd(LOO)/sd(5-fold) = 0.985 over 6000 datasets (l2.s5.mc.loo-vs-5fold); ESL 7.10.1 on LOO bias and cost |
| l2-rotating-folds | screens[5].question | What does leave-one-out buy, and what does it cost? | correct | table reproduced (l2.s5.table); MC sd(LOO)/sd(5-fold) = 0.985 over 6000 datasets (l2.s5.mc.loo-vs-5fold); ESL 7.10.1 on LOO bias and cost |
| l2-rotating-folds | screens[5].widget.options[0].text | KEY: Each model trains on 199 of 200 loans, so little bias. But it takes 200 fits, and its estimate is hard... | correct | key; table reproduced (l2.s5.table); MC sd(LOO)/sd(5-fold) = 0.985 over 6000 datasets (l2.s5.mc.loo-vs-5fold); ESL 7.10.1 on LOO bias and cost |
| l2-rotating-folds | screens[5].widget.options[1].text | It is always best, because every loan is used for testing | correct | key; table reproduced (l2.s5.table); MC sd(LOO)/sd(5-fold) = 0.985 over 6000 datasets (l2.s5.mc.loo-vs-5fold); ESL 7.10.1 on LOO bias and cost |
| l2-rotating-folds | screens[5].widget.options[1].why | Every $k$ tests every loan once. LOO adds training rows, at the price of $n$ fits, and its average is hardl... | correct | wrong option; table reproduced (l2.s5.table); MC sd(LOO)/sd(5-fold) = 0.985 over 6000 datasets (l2.s5.mc.loo-vs-5fold); ESL 7.10.1 on LOO bias and cost |
| l2-rotating-folds | screens[5].widget.options[2].text | It is biased upwards, because each test fold has only one loan | correct | key; table reproduced (l2.s5.table); MC sd(LOO)/sd(5-fold) = 0.985 over 6000 datasets (l2.s5.mc.loo-vs-5fold); ESL 7.10.1 on LOO bias and cost |
| l2-rotating-folds | screens[5].widget.options[2].why | One test loan per fold makes each fold’s score noisy, not biased. Training on 199 loans makes the bias small. | correct | wrong option; table reproduced (l2.s5.table); MC sd(LOO)/sd(5-fold) = 0.985 over 6000 datasets (l2.s5.mc.loo-vs-5fold); ESL 7.10.1 on LOO bias and cost |
| l2-rotating-folds | screens[5].widget.options[3].text | Nothing: it gives the same number as 5-fold | correct | key; table reproduced (l2.s5.table); MC sd(LOO)/sd(5-fold) = 0.985 over 6000 datasets (l2.s5.mc.loo-vs-5fold); ESL 7.10.1 on LOO bias and cost |
| l2-rotating-folds | screens[5].widget.options[3].why | The numbers are close here, 0.2121 against 0.2133, but LOO costs 200 fits against 5. | correct | wrong option; table reproduced (l2.s5.table); MC sd(LOO)/sd(5-fold) = 0.985 over 6000 datasets (l2.s5.mc.loo-vs-5fold); ESL 7.10.1 on LOO bias and cost |
| l2-rotating-folds | screens[5].hints[0].text | Compare the Fits column for $k = 5$ and LOO. | correct | hint; table reproduced (l2.s5.table); MC sd(LOO)/sd(5-fold) = 0.985 over 6000 datasets (l2.s5.mc.loo-vs-5fold); ESL 7.10.1 on LOO bias and cost |
| l2-rotating-folds | screens[5].hints[1].text | Each LOO model differs from the next by one loan. | correct | hint; table reproduced (l2.s5.table); MC sd(LOO)/sd(5-fold) = 0.985 over 6000 datasets (l2.s5.mc.loo-vs-5fold); ESL 7.10.1 on LOO bias and cost |
| l2-rotating-folds | screens[5].hints[2].text | Training on $n - 1$ rows cuts the bias. The noise barely changes: on data like these LOO spreads only a per... | correct | hint; table reproduced (l2.s5.table); MC sd(LOO)/sd(5-fold) = 0.985 over 6000 datasets (l2.s5.mc.loo-vs-5fold); ESL 7.10.1 on LOO bias and cost |
| l2-rotating-folds | screens[5].feedback.correct | Low bias, high cost, and almost no gain in steadiness. | correct | feedback; table reproduced (l2.s5.table); MC sd(LOO)/sd(5-fold) = 0.985 over 6000 datasets (l2.s5.mc.loo-vs-5fold); ESL 7.10.1 on LOO bias and cost |
| l2-rotating-folds | screens[5].feedback.generic | Not quite right. Read the Fits column, then think about how many loans each model trains on. | correct | feedback; table reproduced (l2.s5.table); MC sd(LOO)/sd(5-fold) = 0.985 over 6000 datasets (l2.s5.mc.loo-vs-5fold); ESL 7.10.1 on LOO bias and cost |
| l2-rotating-folds | screens[5].explain.text | LOO trains on 199 loans each time, so it barely underestimates what a 200-loan fit can do. But it needs 200... | correct | explain; table reproduced (l2.s5.table); MC sd(LOO)/sd(5-fold) = 0.985 over 6000 datasets (l2.s5.mc.loo-vs-5fold); ESL 7.10.1 on LOO bias and cost |
| l2-rotating-folds | screens[5].explain.canvas | canvas: figure, values read into the checks | correct | explain; table reproduced (l2.s5.table); MC sd(LOO)/sd(5-fold) = 0.985 over 6000 datasets (l2.s5.mc.loo-vs-5fold); ESL 7.10.1 on LOO bias and cost |
| l2-rotating-folds | screens[6].prose | A file of 400 firms arrives sorted by size, smallest first. An analyst runs `KFold(5)` without `shuffle=Tru... | correct | canvas means 0.325 and 0.248; unshuffled folds of a sorted file extrapolate (sklearn KFold docs) |
| l2-rotating-folds | screens[6].canvas | canvas: bars figure, values read into the checks | correct | canvas means 0.325 and 0.248; unshuffled folds of a sorted file extrapolate (sklearn KFold docs) |
| l2-rotating-folds | screens[6].question | Why is fold 5’s MSE 0.49 without the shuffle? | correct | canvas means 0.325 and 0.248; unshuffled folds of a sorted file extrapolate (sklearn KFold docs) |
| l2-rotating-folds | screens[6].widget.options[0].text | KEY: The model never saw firms that big: it was fitted on the smaller 320 and asked to extrapolate | correct | key; canvas means 0.325 and 0.248; unshuffled folds of a sorted file extrapolate (sklearn KFold docs) |
| l2-rotating-folds | screens[6].widget.options[1].text | Big firms are simply harder to predict | correct | key; canvas means 0.325 and 0.248; unshuffled folds of a sorted file extrapolate (sklearn KFold docs) |
| l2-rotating-folds | screens[6].widget.options[1].why | You blamed the firms. Shuffled, the same big firms are predicted well, because every training set includes ... | correct | wrong option; canvas means 0.325 and 0.248; unshuffled folds of a sorted file extrapolate (sklearn KFold docs) |
| l2-rotating-folds | screens[6].widget.options[2].text | Fold 5 drew an unlucky set of firms | correct | key; canvas means 0.325 and 0.248; unshuffled folds of a sorted file extrapolate (sklearn KFold docs) |
| l2-rotating-folds | screens[6].widget.options[2].why | Luck does not explain both ends: fold 1, the smallest firms, is also high at 0.41. Sorting, not chance, bui... | correct | wrong option; canvas means 0.325 and 0.248; unshuffled folds of a sorted file extrapolate (sklearn KFold docs) |
| l2-rotating-folds | screens[6].widget.options[3].text | Five folds are too few; use ten | correct | key; canvas means 0.325 and 0.248; unshuffled folds of a sorted file extrapolate (sklearn KFold docs) |
| l2-rotating-folds | screens[6].widget.options[3].why | More unshuffled folds would still put the biggest firms together, with no big firms in training. | correct | wrong option; canvas means 0.325 and 0.248; unshuffled folds of a sorted file extrapolate (sklearn KFold docs) |
| l2-rotating-folds | screens[6].hints[0].text | Which firms are in the training rows when fold 5 is tested? | correct | hint; canvas means 0.325 and 0.248; unshuffled folds of a sorted file extrapolate (sklearn KFold docs) |
| l2-rotating-folds | screens[6].hints[1].text | Without the shuffle, fold 5 is a block of the sorted file. | correct | hint; canvas means 0.325 and 0.248; unshuffled folds of a sorted file extrapolate (sklearn KFold docs) |
| l2-rotating-folds | screens[6].hints[2].text | The model learns from firms 1 to 320 only, then meets the 80 biggest. Shuffled folds mix sizes, and the MSE... | correct | hint; canvas means 0.325 and 0.248; unshuffled folds of a sorted file extrapolate (sklearn KFold docs) |
| l2-rotating-folds | screens[6].feedback.correct | Sorted folds turned cross-validation into an extrapolation test. | correct | feedback; canvas means 0.325 and 0.248; unshuffled folds of a sorted file extrapolate (sklearn KFold docs) |
| l2-rotating-folds | screens[6].feedback.generic | Not quite right. Think about what the training rows contain when fold 5 is held out. | correct | feedback; canvas means 0.325 and 0.248; unshuffled folds of a sorted file extrapolate (sklearn KFold docs) |
| l2-rotating-folds | screens[6].feedback.byKey.luck | You read fold 5 as chance. Both end folds are high because both lie outside the range the model trained on. | correct | feedback line read against its key; canvas means 0.325 and 0.248; unshuffled folds of a sorted file extrapolate (sklearn KFold docs) |
| l2-rotating-folds | screens[6].feedback.byKey.risky | You blamed big firms. The shuffled bars show they are predictable when training includes them. | correct | feedback line read against its key; canvas means 0.325 and 0.248; unshuffled folds of a sorted file extrapolate (sklearn KFold docs) |
| l2-rotating-folds | screens[6].explain.text | Without the shuffle the end folds hold sizes the model never saw: the CV mean rises from 0.25 to 0.33. Shuf... | correct | explain; canvas means 0.325 and 0.248; unshuffled folds of a sorted file extrapolate (sklearn KFold docs) |
| l2-rotating-folds | screens[6].explain.canvas | canvas: figure, values read into the checks | correct | explain; canvas means 0.325 and 0.248; unshuffled folds of a sorted file extrapolate (sklearn KFold docs) |
| l2-rotating-folds | screens[7].prose | A default model uses 300 loans, of which 15 defaulted. Shuffled 5-fold CV gave these default counts per fol... | correct | hypergeometric 0.0321, some fold 0.157 by MC (l2.s7.empty-fold); StratifiedKFold deals 15/5 |
| l2-rotating-folds | screens[7].canvas | canvas: bars figure, values read into the checks | correct | hypergeometric 0.0321, some fold 0.157 by MC (l2.s7.empty-fold); StratifiedKFold deals 15/5 |
| l2-rotating-folds | screens[7].question | `StratifiedKFold(n_splits=5, shuffle=True, random_state=0)` keeps the default rate equal across folds. How ... | correct | hypergeometric 0.0321, some fold 0.157 by MC (l2.s7.empty-fold); StratifiedKFold deals 15/5 |
| l2-rotating-folds | screens[7].widget.answer | 3 | correct | key; hypergeometric 0.0321, some fold 0.157 by MC (l2.s7.empty-fold); StratifiedKFold deals 15/5 |
| l2-rotating-folds | screens[7].widget.wrong[0] | rate: 5 | correct | slip value recomputed from its named mistake; hypergeometric 0.0321, some fold 0.157 by MC (l2.s7.empty-fold); StratifiedKFold deals 15/5 |
| l2-rotating-folds | screens[7].widget.wrong[1] | all: 15 | correct | slip value recomputed from its named mistake; hypergeometric 0.0321, some fold 0.157 by MC (l2.s7.empty-fold); StratifiedKFold deals 15/5 |
| l2-rotating-folds | screens[7].hints[0].text | Stratifying splits each class across the folds separately. | correct | hint; hypergeometric 0.0321, some fold 0.157 by MC (l2.s7.empty-fold); StratifiedKFold deals 15/5 |
| l2-rotating-folds | screens[7].hints[1].text | Fifteen defaults over five folds. | correct | hint; hypergeometric 0.0321, some fold 0.157 by MC (l2.s7.empty-fold); StratifiedKFold deals 15/5 |
| l2-rotating-folds | screens[7].hints[2].text | 15 / 5 = 3 defaults, and 57 non-defaults, in every fold. | correct | hint; hypergeometric 0.0321, some fold 0.157 by MC (l2.s7.empty-fold); StratifiedKFold deals 15/5 |
| l2-rotating-folds | screens[7].feedback.correct | Three defaults in every fold, a 5% rate each time. | correct | feedback; hypergeometric 0.0321, some fold 0.157 by MC (l2.s7.empty-fold); StratifiedKFold deals 15/5 |
| l2-rotating-folds | screens[7].feedback.generic | Not quite right. Share the 15 defaults equally among 5 folds. | correct | feedback; hypergeometric 0.0321, some fold 0.157 by MC (l2.s7.empty-fold); StratifiedKFold deals 15/5 |
| l2-rotating-folds | screens[7].feedback.byKey.rate | Five is the default rate as a percentage. The count per fold is 15 shared by 5. | correct | feedback line read against its key; hypergeometric 0.0321, some fold 0.157 by MC (l2.s7.empty-fold); StratifiedKFold deals 15/5 |
| l2-rotating-folds | screens[7].feedback.byKey.all | That is the whole book. Each fold gets a fifth. | correct | feedback line read against its key; hypergeometric 0.0321, some fold 0.157 by MC (l2.s7.empty-fold); StratifiedKFold deals 15/5 |
| l2-rotating-folds | screens[7].explain.text | With plain folds, a given fold has a 3% chance of no defaults, and some fold a 16% chance. Stratifying deal... | correct | explain; hypergeometric 0.0321, some fold 0.157 by MC (l2.s7.empty-fold); StratifiedKFold deals 15/5 |
| l2-rotating-folds | screens[7].explain.canvas | canvas: figure, values read into the checks | correct | explain; hypergeometric 0.0321, some fold 0.157 by MC (l2.s7.empty-fold); StratifiedKFold deals 15/5 |
| l2-rotating-folds | screens[8].prose | `cross_val_score(model, X, y, cv=folds, scoring='neg_mean_squared_error')` runs every round for you. It ret... | correct | neg_mean_squared_error convention, ndarray.std ddof 0 (scikit-learn 1.6.1, run in script; graded) |
| l2-rotating-folds | screens[8].canvas | canvas: Seed 0 on 400 loans: mean 0.1815, sd 0.0277. | correct | neg_mean_squared_error convention, ndarray.std ddof 0 (scikit-learn 1.6.1, run in script; graded) |
| l2-rotating-folds | screens[8].question | Complete `cv_mean_sd(X, y, k, seed)` for ridge with $\alpha = 1$: the mean and sd of the fold MSEs, each ro... | correct | neg_mean_squared_error convention, ndarray.std ddof 0 (scikit-learn 1.6.1, run in script; graded) |
| l2-rotating-folds | screens[8].widget.starter | code starter (8 lines) | correct | starter fails (grade-all --code); neg_mean_squared_error convention, ndarray.std ddof 0 (scikit-learn 1.6.1, run in script; graded) |
| l2-rotating-folds | screens[8].widget.solution | code solution (9 lines) | correct | model solution passes every test; neg_mean_squared_error convention, ndarray.std ddof 0 (scikit-learn 1.6.1, run in script; graded) |
| l2-rotating-folds | screens[8].widget.tests | 5 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; neg_mean_squared_error convention, ndarray.std ddof 0 (scikit-learn 1.6.1, run in script; graded) |
| l2-rotating-folds | screens[8].widget.mutants | test 1: unknown scoring name raises; test 1: minus sign left out | correct | mutants first fail at the stated test (grade-all --code); neg_mean_squared_error convention, ndarray.std ddof 0 (scikit-learn 1.6.1, run in script; graded) |
| l2-rotating-folds | screens[8].widget.how | Check runs 5 hidden tests on loans from `make_loans(n, p, seed)`, with $k$ from 2 to 10, compared with math... | correct | key; neg_mean_squared_error convention, ndarray.std ddof 0 (scikit-learn 1.6.1, run in script; graded) |
| l2-rotating-folds | screens[8].hints[0].text | Call `cross_val_score` with `cv=folds`. | correct | hint; neg_mean_squared_error convention, ndarray.std ddof 0 (scikit-learn 1.6.1, run in script; graded) |
| l2-rotating-folds | screens[8].hints[1].text | Put a minus sign in front: the scores come back negative. | correct | hint; neg_mean_squared_error convention, ndarray.std ddof 0 (scikit-learn 1.6.1, run in script; graded) |
| l2-rotating-folds | screens[8].hints[2].text | scores = -cross_val_score(Ridge(alpha=1.0), X, y, cv=folds, scoring='neg_mean_squared_error') | correct | hint; neg_mean_squared_error convention, ndarray.std ddof 0 (scikit-learn 1.6.1, run in script; graded) |
| l2-rotating-folds | screens[8].feedback.correct | (0.1815, 0.0277) for the 400 loans, as the bars showed. | correct | feedback; neg_mean_squared_error convention, ndarray.std ddof 0 (scikit-learn 1.6.1, run in script; graded) |
| l2-rotating-folds | screens[8].feedback.generic | Some tests failed. For `make_loans(400, 8, 21)`, $k = 5$, seed 0 the answer is (0.1815, 0.0277). | correct | feedback; neg_mean_squared_error convention, ndarray.std ddof 0 (scikit-learn 1.6.1, run in script; graded) |
| l2-rotating-folds | screens[8].feedback.byKey.error | Your code did not load, so no test ran. Look for a syntax slip, such as a missing bracket, colon or indent,... | correct | feedback line read against its key; neg_mean_squared_error convention, ndarray.std ddof 0 (scikit-learn 1.6.1, run in script; graded) |
| l2-rotating-folds | screens[8].feedback.byKey.test-1 | If test 1 stopped with an error, check the `scoring` name: `neg_mean_squared_error`. If its mean is negativ... | correct | feedback line read against its key; neg_mean_squared_error convention, ndarray.std ddof 0 (scikit-learn 1.6.1, run in script; graded) |
| l2-rotating-folds | screens[8].explain.text | The minus sign undoes scikit-learn’s convention. `scores.std()` divides by $k$, as `np.std` does. Pass the ... | correct | explain; neg_mean_squared_error convention, ndarray.std ddof 0 (scikit-learn 1.6.1, run in script; graded) |
| l2-rotating-folds | screens[9].prose | Write leave-one-out for a linear model with an intercept, using only NumPy. For each row $i$: fit least squ... | correct | LOO by least squares, graded against LeaveOneOut |
| l2-rotating-folds | screens[9].canvas | canvas: Your function should give 0.2121 on these 200 loans. | correct | LOO by least squares, graded against LeaveOneOut |
| l2-rotating-folds | screens[9].question | Complete `loo_mse(X, y)`. | correct | LOO by least squares, graded against LeaveOneOut |
| l2-rotating-folds | screens[9].widget.starter | code starter (12 lines) | correct | starter fails (grade-all --code); LOO by least squares, graded against LeaveOneOut |
| l2-rotating-folds | screens[9].widget.solution | code solution (13 lines) | correct | model solution passes every test; LOO by least squares, graded against LeaveOneOut |
| l2-rotating-folds | screens[9].widget.tests | 5 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; LOO by least squares, graded against LeaveOneOut |
| l2-rotating-folds | screens[9].widget.mutants | test 1: solve on a tall matrix raises; test 1: fits on every row | correct | mutants first fail at the stated test (grade-all --code); LOO by least squares, graded against LeaveOneOut |
| l2-rotating-folds | screens[9].widget.how | Check runs 5 hidden tests, from 5 hand-made rows to 200 loans from `make_loans`, compared with math.isclose... | correct | key; LOO by least squares, graded against LeaveOneOut |
| l2-rotating-folds | screens[9].hints[0].text | Inside the loop: fit on `A[keep]`, predict `A[i]`. | correct | hint; LOO by least squares, graded against LeaveOneOut |
| l2-rotating-folds | screens[9].hints[1].text | `coef = np.linalg.lstsq(A[keep], y[keep], rcond=None)[0]`. | correct | hint; LOO by least squares, graded against LeaveOneOut |
| l2-rotating-folds | screens[9].hints[2].text | Append `(A[i] @ coef - y[i]) ** 2` to `errors`. | correct | hint; LOO by least squares, graded against LeaveOneOut |
| l2-rotating-folds | screens[9].feedback.correct | Your LOO matches scikit-learn: 0.2121 on the 200 loans. | correct | feedback; LOO by least squares, graded against LeaveOneOut |
| l2-rotating-folds | screens[9].feedback.generic | Some tests failed. For $x = 0, 1, 2, 3, 4$ and $y = 1, 3, 2, 5, 4$ the answer is 1.8115. | correct | feedback; LOO by least squares, graded against LeaveOneOut |
| l2-rotating-folds | screens[9].feedback.byKey.error | Your code did not load, so no test ran. Look for a syntax slip, such as a missing bracket, colon or indent,... | correct | feedback line read against its key; LOO by least squares, graded against LeaveOneOut |
| l2-rotating-folds | screens[9].feedback.byKey.test-1 | If test 1 stopped with an error, fit with `np.linalg.lstsq(A[keep], y[keep], rcond=None)`, since `np.linalg... | correct | feedback line read against its key; LOO by least squares, graded against LeaveOneOut |
| l2-rotating-folds | screens[9].explain.text | Each of the $n$ fits leaves one row out and predicts it. Two hundred least-squares fits are quick here; on ... | correct | explain; LOO by least squares, graded against LeaveOneOut |
| l2-rotating-folds | screens[10].prose | With fold MSEs $m_1, \dots, m_k$: $$\text{CV}_{(k)} = \frac{1}{k}\sum_{j=1}^{k} m_j.$$ Their sd is a rough ... | correct | Bengio and Grandvalet (2004), fold scores are dependent; CV estimates the procedure's expected error (ESL 7.12; Bates, Hastie and Tibshirani 2021) |
| l2-rotating-folds | screens[10].question | What does the 5-fold estimate 0.1815 describe? | correct | Bengio and Grandvalet (2004), fold scores are dependent; CV estimates the procedure's expected error (ESL 7.12; Bates, Hastie and Tibshirani 2021) |
| l2-rotating-folds | screens[10].widget.options[0].text | KEY: How well the recipe “fit ridge, $\alpha = 1$, on about 320 such loans” does on new loans | correct | key; Bengio and Grandvalet (2004), fold scores are dependent; CV estimates the procedure's expected error (ESL 7.12; Bates, Hastie and Tibshirani 2021) |
| l2-rotating-folds | screens[10].widget.options[1].text | The error of the ridge model fitted on all 400 loans | correct | key; Bengio and Grandvalet (2004), fold scores are dependent; CV estimates the procedure's expected error (ESL 7.12; Bates, Hastie and Tibshirani 2021) |
| l2-rotating-folds | screens[10].widget.options[1].why | That model was never tested; it did not exist during CV. The estimate is for the recipe that produced the f... | correct | wrong option; Bengio and Grandvalet (2004), fold scores are dependent; CV estimates the procedure's expected error (ESL 7.12; Bates, Hastie and Tibshirani 2021) |
| l2-rotating-folds | screens[10].widget.options[2].text | The error of fold 3’s model, the worst one | correct | key; Bengio and Grandvalet (2004), fold scores are dependent; CV estimates the procedure's expected error (ESL 7.12; Bates, Hastie and Tibshirani 2021) |
| l2-rotating-folds | screens[10].widget.options[2].why | Each fold’s model has its own score. The CV mean averages over five models. | correct | wrong option; Bengio and Grandvalet (2004), fold scores are dependent; CV estimates the procedure's expected error (ESL 7.12; Bates, Hastie and Tibshirani 2021) |
| l2-rotating-folds | screens[10].feedback.correct | Cross-validation scores the procedure, not one fitted model. | correct | feedback; Bengio and Grandvalet (2004), fold scores are dependent; CV estimates the procedure's expected error (ESL 7.12; Bates, Hastie and Tibshirani 2021) |
| l2-rotating-folds | screens[10].feedback.generic | Not quite right. Ask which model was tested in each round. | correct | feedback; Bengio and Grandvalet (2004), fold scores are dependent; CV estimates the procedure's expected error (ESL 7.12; Bates, Hastie and Tibshirani 2021) |
| l2-rotating-folds | screens[10].explain.text | Five different models were fitted and tested, one per fold. Their average estimates what the fitting recipe... | correct | explain; Bengio and Grandvalet (2004), fold scores are dependent; CV estimates the procedure's expected error (ESL 7.12; Bates, Hastie and Tibshirani 2021) |
| l2-rotating-folds | screens[11].prose | A credit model for loan spreads, in percentage points, is validated with 5 folds of 400 loans. The memo to ... | correct | sqrt(0.21) = 0.458; fold sd is not a confidence interval (Bengio and Grandvalet (2004), fold scores are dependent) |
| l2-rotating-folds | screens[11].question | What does the memo tell the desk? | correct | sqrt(0.21) = 0.458; fold sd is not a confidence interval (Bengio and Grandvalet (2004), fold scores are dependent) |
| l2-rotating-folds | screens[11].widget.options[0].text | KEY: A typical squared miss of 0.21, so a typical miss of about $\sqrt{0.21} = 0.46$ points. The five folds... | correct | key; sqrt(0.21) = 0.458; fold sd is not a confidence interval (Bengio and Grandvalet (2004), fold scores are dependent) |
| l2-rotating-folds | screens[11].widget.options[1].text | The true MSE lies between 0.17 and 0.25 with 95% confidence | correct | key; sqrt(0.21) = 0.458; fold sd is not a confidence interval (Bengio and Grandvalet (2004), fold scores are dependent) |
| l2-rotating-folds | screens[11].widget.options[1].why | You read the fold sd as a confidence interval. Folds share training rows, so ± 0.04 is only a rough spread. | correct | wrong option; sqrt(0.21) = 0.458; fold sd is not a confidence interval (Bengio and Grandvalet (2004), fold scores are dependent) |
| l2-rotating-folds | screens[11].widget.options[2].text | Predictions miss by 0.21 percentage points on average | correct | key; sqrt(0.21) = 0.458; fold sd is not a confidence interval (Bengio and Grandvalet (2004), fold scores are dependent) |
| l2-rotating-folds | screens[11].widget.options[2].why | You forgot the square. An MSE of 0.21 means a root mean squared miss of about 0.46 points. | correct | wrong option; sqrt(0.21) = 0.458; fold sd is not a confidence interval (Bengio and Grandvalet (2004), fold scores are dependent) |
| l2-rotating-folds | screens[11].widget.options[3].text | Next year’s loans will score 0.21 | correct | key; sqrt(0.21) = 0.458; fold sd is not a confidence interval (Bengio and Grandvalet (2004), fold scores are dependent) |
| l2-rotating-folds | screens[11].widget.options[3].why | The estimate is for new loans like these 400. A new year can differ; time is level 2’s subject. | correct | wrong option; sqrt(0.21) = 0.458; fold sd is not a confidence interval (Bengio and Grandvalet (2004), fold scores are dependent) |
| l2-rotating-folds | screens[11].hints[0].text | MSE is in squared units. | correct | hint; sqrt(0.21) = 0.458; fold sd is not a confidence interval (Bengio and Grandvalet (2004), fold scores are dependent) |
| l2-rotating-folds | screens[11].hints[1].text | $\sqrt{0.21} \approx 0.46$. | correct | hint; sqrt(0.21) = 0.458; fold sd is not a confidence interval (Bengio and Grandvalet (2004), fold scores are dependent) |
| l2-rotating-folds | screens[11].hints[2].text | The 0.04 is a spread across folds, not a standard error. | correct | hint; sqrt(0.21) = 0.458; fold sd is not a confidence interval (Bengio and Grandvalet (2004), fold scores are dependent) |
| l2-rotating-folds | screens[11].feedback.correct | About 46 basis points of typical miss, with fold-to-fold spread of 0.04. | correct | feedback; sqrt(0.21) = 0.458; fold sd is not a confidence interval (Bengio and Grandvalet (2004), fold scores are dependent) |
| l2-rotating-folds | screens[11].feedback.generic | Not quite right. Take a square root, and remember what the 0.04 is. | correct | feedback; sqrt(0.21) = 0.458; fold sd is not a confidence interval (Bengio and Grandvalet (2004), fold scores are dependent) |
| l2-rotating-folds | screens[11].explain.text | $\sqrt{0.21} = 0.458$, so a typical miss is about 46 basis points of spread. The ± 0.04 shows the folds rou... | correct | explain; sqrt(0.21) = 0.458; fold sd is not a confidence interval (Bengio and Grandvalet (2004), fold scores are dependent) |
| l2-rotating-folds | summary.ideas | ["$k$-fold CV tests every row once, with a model that never saw it, and averages the $k$ scores.", "Shuffle... | correct | summary of the screens above |
| l2-rotating-folds | summary.formula.name | Cross-validation estimate | correct | summary of the screens above |
| l2-rotating-folds | summary.formula.tex | \text{CV}_{(k)} = \frac{1}{k}\sum_{j=1}^{k} \text{MSE}_j | correct | summary of the screens above |
| l2-rotating-folds | summary.formula.note | Each MSE comes from a model fitted without fold $j$. | correct | summary of the screens above |
| l2-rotating-folds | summary.trap | Cutting folds from a sorted file without shuffling, so each fold tests a range the model never saw. | correct | summary of the screens above |
| l2-rotating-folds | quiz[0].prose | An analyst compares ridge models A and B by 5-fold CV. A was scored with `random_state=0` and B with `rando... | correct | same folds for both models (paired comparison, ESL 7.10) |
| l2-rotating-folds | quiz[0].question | What is wrong? | correct | same folds for both models (paired comparison, ESL 7.10) |
| l2-rotating-folds | quiz[0].widget.options[0].text | KEY: Different fold assignments: the same model A scores 0.1927 with seed 1, so the gap may be all folds | correct | key; same folds for both models (paired comparison, ESL 7.10) |
| l2-rotating-folds | quiz[0].widget.options[1].text | Nothing: each score is a fair CV estimate | correct | key; same folds for both models (paired comparison, ESL 7.10) |
| l2-rotating-folds | quiz[0].widget.options[1].why | Each is fair alone, but the gap mixes model differences with fold differences. Score both on the same folds. | correct | wrong option; same folds for both models (paired comparison, ESL 7.10) |
| l2-rotating-folds | quiz[0].widget.options[2].text | Five folds are too few for a comparison | correct | key; same folds for both models (paired comparison, ESL 7.10) |
| l2-rotating-folds | quiz[0].widget.options[2].why | The problem is not $k$; it is using different folds for the two models. | correct | wrong option; same folds for both models (paired comparison, ESL 7.10) |
| l2-rotating-folds | quiz[0].feedback.correct | Compare models on identical folds. | correct | feedback; same folds for both models (paired comparison, ESL 7.10) |
| l2-rotating-folds | quiz[0].feedback.generic | Not quite right. Look at the two seeds. | correct | feedback; same folds for both models (paired comparison, ESL 7.10) |
| l2-rotating-folds | quiz[0].explain.text | Ridge with $\alpha = 1$ on these 400 loans scores 0.1815 with seed 0 and 0.1927 with seed 1. Fold luck alon... | correct | explain; same folds for both models (paired comparison, ESL 7.10) |
| l2-rotating-folds | quiz[1].prose | A dataset has 403 rows and you run `KFold(n_splits=5, shuffle=True, random_state=2)`. | correct | 403 = 5 x 80 + 3 |
| l2-rotating-folds | quiz[1].question | How many rows are in the largest test fold? | correct | 403 = 5 x 80 + 3 |
| l2-rotating-folds | quiz[1].widget.answer | 81 | correct | key; 403 = 5 x 80 + 3 |
| l2-rotating-folds | quiz[1].widget.wrong[0] | floor: 80 | correct | slip value recomputed from its named mistake; 403 = 5 x 80 + 3 |
| l2-rotating-folds | quiz[1].feedback.correct | The first three folds take 81 rows, the last two 80. | correct | feedback; 403 = 5 x 80 + 3 |
| l2-rotating-folds | quiz[1].feedback.generic | Not quite right. 403 = 5 × 80 + 3. | correct | feedback; 403 = 5 x 80 + 3 |
| l2-rotating-folds | quiz[1].feedback.byKey.floor | Eighty is the smallest fold. The 3 leftover rows go one each to the first three folds. | correct | feedback line read against its key; 403 = 5 x 80 + 3 |
| l2-rotating-folds | quiz[1].explain.text | $403 = 5 \times 80 + 3$, so three folds get one extra row: 81, 81, 81, 80, 80. | correct | explain; 403 = 5 x 80 + 3 |
| l2-rotating-folds | quiz[2].prose | Edge case $k = 2$. On the same 200 loans, five shuffle seeds give 2-fold CV MSEs from 0.2045 to 0.2180. The... | correct | k = 2 trains on half; training sets of 10-fold share 8/9 of rows |
| l2-rotating-folds | quiz[2].question | Why does 2-fold move more between seeds? | correct | k = 2 trains on half; training sets of 10-fold share 8/9 of rows |
| l2-rotating-folds | quiz[2].widget.options[0].text | KEY: Each model sees 100 loans and each estimate averages two folds, so it depends heavily on one random cut | correct | key; k = 2 trains on half; training sets of 10-fold share 8/9 of rows |
| l2-rotating-folds | quiz[2].widget.options[1].text | Its test folds are too small | correct | key; k = 2 trains on half; training sets of 10-fold share 8/9 of rows |
| l2-rotating-folds | quiz[2].widget.options[1].why | 2-fold has the largest test folds, 100 loans each. The weakness is the small training sets and having only ... | correct | wrong option; k = 2 trains on half; training sets of 10-fold share 8/9 of rows |
| l2-rotating-folds | quiz[2].widget.options[2].text | It is biased low | correct | key; k = 2 trains on half; training sets of 10-fold share 8/9 of rows |
| l2-rotating-folds | quiz[2].widget.options[2].why | Training on half the data biases the estimate up, if anything. The question is about the spread across seeds. | correct | wrong option; k = 2 trains on half; training sets of 10-fold share 8/9 of rows |
| l2-rotating-folds | quiz[2].feedback.correct | Two folds, each trained on half the data: one cut decides a lot. | correct | feedback; k = 2 trains on half; training sets of 10-fold share 8/9 of rows |
| l2-rotating-folds | quiz[2].feedback.generic | Not quite right. Ask how many rows each model trains on. | correct | feedback; k = 2 trains on half; training sets of 10-fold share 8/9 of rows |
| l2-rotating-folds | quiz[2].explain.text | With $k = 2$ each model sees half the book, and the estimate is the average of only two numbers. A differen... | correct | explain; k = 2 trains on half; training sets of 10-fold share 8/9 of rows |
| l2-rotating-folds | quiz[3].prose | After tuning by 5-fold CV, a team’s best model scores 0.19. The desk still insists on a final locked test set. | correct | selected CV score is optimistic (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l2-rotating-folds | quiz[3].question | Why? | correct | selected CV score is optimistic (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l2-rotating-folds | quiz[3].widget.options[0].text | KEY: The CV score chose the model, so it flatters the winner; a locked set gives a clean final number | correct | key; selected CV score is optimistic (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l2-rotating-folds | quiz[3].widget.options[1].text | It is a waste: CV already tested every loan | correct | key; selected CV score is optimistic (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l2-rotating-folds | quiz[3].widget.options[1].why | CV tested every loan, but then the same scores picked the winner. That choice biases them. | correct | wrong option; selected CV score is optimistic (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l2-rotating-folds | quiz[3].widget.options[2].text | Because CV cannot handle 400 loans | correct | key; selected CV score is optimistic (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l2-rotating-folds | quiz[3].widget.options[2].why | CV handles any size. The issue is that its score did the choosing. | correct | wrong option; selected CV score is optimistic (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l2-rotating-folds | quiz[3].feedback.correct | Rows that chose the model cannot also report on it. | correct | feedback; selected CV score is optimistic (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l2-rotating-folds | quiz[3].feedback.generic | Not quite right. Ask what the CV score was used for. | correct | feedback; selected CV score is optimistic (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l2-rotating-folds | quiz[3].explain.text | Once CV scores pick a winner, the winner’s score is optimistic. A locked test set, scored once, is untouche... | correct | explain; selected CV score is optimistic (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l3-tuning | title | Choosing hyperparameters | correct | matches the lesson's content |
| l3-tuning | objectives | ["Tune a model by cross-validation without touching the test set."] | correct | matches the lesson's content |
| l3-tuning | screens[0].prose | A $k$-nearest-neighbour model predicts a loan’s spread from the $k$ most similar loans in 300. For each $k$... | correct | canvas: CV minimum 0.296 at k = 10, training MSE 0 at k = 1 (ESL 7.10) |
| l3-tuning | screens[0].canvas | canvas: series figure, values read into the checks | correct | canvas: CV minimum 0.296 at k = 10, training MSE 0 at k = 1 (ESL 7.10) |
| l3-tuning | screens[0].question | Which $k$ would you choose? | correct | canvas: CV minimum 0.296 at k = 10, training MSE 0 at k = 1 (ESL 7.10) |
| l3-tuning | screens[0].widget.options[0].text | KEY: $k = 10$: the lowest CV MSE, 0.296 | correct | key; canvas: CV minimum 0.296 at k = 10, training MSE 0 at k = 1 (ESL 7.10) |
| l3-tuning | screens[0].widget.options[1].text | $k = 1$: its training MSE is 0 | correct | key; canvas: CV minimum 0.296 at k = 10, training MSE 0 at k = 1 (ESL 7.10) |
| l3-tuning | screens[0].widget.options[1].why | You chose by training error. With $k = 1$ each loan is its own nearest neighbour, so training MSE is 0. The... | correct | wrong option; canvas: CV minimum 0.296 at k = 10, training MSE 0 at k = 1 (ESL 7.10) |
| l3-tuning | screens[0].widget.options[2].text | $k = 60$: the smoothest model is the safest | correct | key; canvas: CV minimum 0.296 at k = 10, training MSE 0 at k = 1 (ESL 7.10) |
| l3-tuning | screens[0].widget.options[2].why | Smooth is not safe here: averaging 60 loans blurs real differences, and the CV MSE climbs to 0.376. | correct | wrong option; canvas: CV minimum 0.296 at k = 10, training MSE 0 at k = 1 (ESL 7.10) |
| l3-tuning | screens[0].widget.options[3].text | $k = 30$: the middle of the range | correct | key; canvas: CV minimum 0.296 at k = 10, training MSE 0 at k = 1 (ESL 7.10) |
| l3-tuning | screens[0].widget.options[3].why | The middle of the range we happened to try has no special status. Let the held-out score decide. | correct | wrong option; canvas: CV minimum 0.296 at k = 10, training MSE 0 at k = 1 (ESL 7.10) |
| l3-tuning | screens[0].hints[0].text | Which curve uses loans the model did not see? | correct | hint; canvas: CV minimum 0.296 at k = 10, training MSE 0 at k = 1 (ESL 7.10) |
| l3-tuning | screens[0].hints[1].text | The solid line is cross-validated; the dashed line is scored on the fitting loans. | correct | hint; canvas: CV minimum 0.296 at k = 10, training MSE 0 at k = 1 (ESL 7.10) |
| l3-tuning | screens[0].hints[2].text | Read the lowest point of the solid line. | correct | hint; canvas: CV minimum 0.296 at k = 10, training MSE 0 at k = 1 (ESL 7.10) |
| l3-tuning | screens[0].feedback.correct | The held-out curve bottoms out at $k = 10$. | correct | feedback; canvas: CV minimum 0.296 at k = 10, training MSE 0 at k = 1 (ESL 7.10) |
| l3-tuning | screens[0].feedback.generic | Not quite right. Choose by the curve that measures unseen loans. | correct | feedback; canvas: CV minimum 0.296 at k = 10, training MSE 0 at k = 1 (ESL 7.10) |
| l3-tuning | screens[0].explain.text | Training error is 0 at $k = 1$ and tends to fall as $k$ shrinks, so it always points to $k = 1$. The CV cur... | correct | explain; canvas: CV minimum 0.296 at k = 10, training MSE 0 at k = 1 (ESL 7.10) |
| l3-tuning | screens[1].prose | Ridge on 200 loans with 15 features, at nine penalties $\alpha$ from 0.01 to 100. Each dot is the mean 5-fo... | correct | canvas points: lowest mean 0.2010 at alpha 10 |
| l3-tuning | screens[1].canvas | canvas: plane figure, values read into the checks | correct | canvas points: lowest mean 0.2010 at alpha 10 |
| l3-tuning | screens[1].question | Tap the dot with the lowest mean CV MSE. | correct | canvas points: lowest mean 0.2010 at alpha 10 |
| l3-tuning | screens[1].widget.answer | ["a6"] | correct | key; canvas points: lowest mean 0.2010 at alpha 10 |
| l3-tuning | screens[1].widget.wrong[0] | left: ['a0'] | correct | slip value recomputed from its named mistake; canvas points: lowest mean 0.2010 at alpha 10 |
| l3-tuning | screens[1].hints[0].text | The dots sit almost level on the left, then rise. | correct | hint; canvas points: lowest mean 0.2010 at alpha 10 |
| l3-tuning | screens[1].hints[1].text | Look just before the curve turns up. | correct | hint; canvas points: lowest mean 0.2010 at alpha 10 |
| l3-tuning | screens[1].hints[2].text | The lowest dot is at $\log_{10}\alpha = 1$, that is $\alpha = 10$, with mean 0.2010. | correct | hint; canvas points: lowest mean 0.2010 at alpha 10 |
| l3-tuning | screens[1].feedback.correct | $\alpha = 10$, mean 0.2010. | correct | feedback; canvas points: lowest mean 0.2010 at alpha 10 |
| l3-tuning | screens[1].feedback.generic | Not quite right. Find the dot just before the curve climbs. | correct | feedback; canvas points: lowest mean 0.2010 at alpha 10 |
| l3-tuning | screens[1].feedback.byKey.left | The dots on the left are 0.2025, a whisker above the dip at $\alpha = 10$. | correct | feedback line read against its key; canvas points: lowest mean 0.2010 at alpha 10 |
| l3-tuning | screens[1].feedback.byKey.a8 | That is $\alpha = 100$, the highest mean on the chart. | correct | feedback line read against its key; canvas points: lowest mean 0.2010 at alpha 10 |
| l3-tuning | screens[1].explain.text | The lowest mean is 0.2010, at $\alpha = 10$. But look at the bars: every dot up to $\alpha = 30$ lies insid... | correct | explain; canvas points: lowest mean 0.2010 at alpha 10 |
| l3-tuning | screens[1].explain.canvas | canvas: figure, values read into the checks | correct | explain; canvas points: lowest mean 0.2010 at alpha 10 |
| l3-tuning | screens[2].prose | Ridge’s $\alpha$, like $k$, is a **hyperparameter**: set before fitting, not learned by it. Choosing it by ... | correct | boundary optimum means widen the grid (ESL 7.10; sklearn GridSearchCV guide) |
| l3-tuning | screens[2].canvas | canvas: The colleague’s grid: $\alpha$ from 0.01 to 10 | correct | boundary optimum means widen the grid (ESL 7.10; sklearn GridSearchCV guide) |
| l3-tuning | screens[2].question | What should the colleague do? | correct | boundary optimum means widen the grid (ESL 7.10; sklearn GridSearchCV guide) |
| l3-tuning | screens[2].widget.options[0].text | KEY: Widen the grid past 10 until the curve turns up, then choose | correct | key; boundary optimum means widen the grid (ESL 7.10; sklearn GridSearchCV guide) |
| l3-tuning | screens[2].widget.options[1].text | Take $\alpha = 10$: it is the best tried | correct | key; boundary optimum means widen the grid (ESL 7.10; sklearn GridSearchCV guide) |
| l3-tuning | screens[2].widget.options[1].why | A best value on the edge only says the curve was still falling there. The minimum may lie beyond it. | correct | wrong option; boundary optimum means widen the grid (ESL 7.10; sklearn GridSearchCV guide) |
| l3-tuning | screens[2].widget.options[2].text | Add more points between 0.01 and 10 | correct | key; boundary optimum means widen the grid (ESL 7.10; sklearn GridSearchCV guide) |
| l3-tuning | screens[2].widget.options[2].why | Filling in the inside cannot find a minimum outside the range. | correct | wrong option; boundary optimum means widen the grid (ESL 7.10; sklearn GridSearchCV guide) |
| l3-tuning | screens[2].widget.options[3].text | Drop the penalty: the curve is flat anyway | correct | key; boundary optimum means widen the grid (ESL 7.10; sklearn GridSearchCV guide) |
| l3-tuning | screens[2].widget.options[3].why | The flat left side says small penalties are equivalent, not that the best penalty is small. | correct | wrong option; boundary optimum means widen the grid (ESL 7.10; sklearn GridSearchCV guide) |
| l3-tuning | screens[2].hints[0].text | Where does the best dot sit in the range tried? | correct | hint; boundary optimum means widen the grid (ESL 7.10; sklearn GridSearchCV guide) |
| l3-tuning | screens[2].hints[1].text | It is the last dot on the right. | correct | hint; boundary optimum means widen the grid (ESL 7.10; sklearn GridSearchCV guide) |
| l3-tuning | screens[2].hints[2].text | A minimum at the edge is not yet a minimum. Try 30 and 100. | correct | hint; boundary optimum means widen the grid (ESL 7.10; sklearn GridSearchCV guide) |
| l3-tuning | screens[2].feedback.correct | A best value on the edge of a grid means widen the grid. | correct | feedback; boundary optimum means widen the grid (ESL 7.10; sklearn GridSearchCV guide) |
| l3-tuning | screens[2].feedback.generic | Not quite right. Look at where the best value sits. | correct | feedback; boundary optimum means widen the grid (ESL 7.10; sklearn GridSearchCV guide) |
| l3-tuning | screens[2].explain.text | Adding $\alpha = 30$ and $100$ shows the curve turning up: 0.2125, then 0.2967. Now $\alpha = 10$ is a true... | correct | explain; boundary optimum means widen the grid (ESL 7.10; sklearn GridSearchCV guide) |
| l3-tuning | screens[2].explain.canvas | canvas: figure, values read into the checks | correct | explain; boundary optimum means widen the grid (ESL 7.10; sklearn GridSearchCV guide) |
| l3-tuning | screens[3].prose | The dip at $\alpha = 10$ is smaller than the fold spread. The **one-standard-error rule**, in the form we u... | correct | limit 0.2010 + 0.0214 = 0.2224 picks alpha 30 (ESL 7.10 one-standard-error rule; Breiman et al. 1984); MC l3.s3.mc.nearly-twice gives 1.74 |
| l3-tuning | screens[3].canvas | canvas: plane figure, values read into the checks | correct | limit 0.2010 + 0.0214 = 0.2224 picks alpha 30 (ESL 7.10 one-standard-error rule; Breiman et al. 1984); MC l3.s3.mc.nearly-twice gives 1.74 |
| l3-tuning | screens[3].question | Tap the dot the one-standard-error rule picks. | correct | limit 0.2010 + 0.0214 = 0.2224 picks alpha 30 (ESL 7.10 one-standard-error rule; Breiman et al. 1984); MC l3.s3.mc.nearly-twice gives 1.74 |
| l3-tuning | screens[3].widget.answer | ["a7"] | correct | key; limit 0.2010 + 0.0214 = 0.2224 picks alpha 30 (ESL 7.10 one-standard-error rule; Breiman et al. 1984); MC l3.s3.mc.nearly-twice gives 1.74 |
| l3-tuning | screens[3].widget.wrong[0] | best: ['a6'] | correct | slip value recomputed from its named mistake; limit 0.2010 + 0.0214 = 0.2224 picks alpha 30 (ESL 7.10 one-standard-error rule; Breiman et al. 1984); MC l3.s3.mc.nearly-twice gives 1.74 |
| l3-tuning | screens[3].widget.wrong[1] | over: ['a8'] | correct | slip value recomputed from its named mistake; limit 0.2010 + 0.0214 = 0.2224 picks alpha 30 (ESL 7.10 one-standard-error rule; Breiman et al. 1984); MC l3.s3.mc.nearly-twice gives 1.74 |
| l3-tuning | screens[3].hints[0].text | Which dots have a mean below the dashed line? | correct | hint; limit 0.2010 + 0.0214 = 0.2224 picks alpha 30 (ESL 7.10 one-standard-error rule; Breiman et al. 1984); MC l3.s3.mc.nearly-twice gives 1.74 |
| l3-tuning | screens[3].hints[1].text | Of those, take the one furthest right. | correct | hint; limit 0.2010 + 0.0214 = 0.2224 picks alpha 30 (ESL 7.10 one-standard-error rule; Breiman et al. 1984); MC l3.s3.mc.nearly-twice gives 1.74 |
| l3-tuning | screens[3].hints[2].text | $\alpha = 30$ has mean 0.2125, under 0.2224; $\alpha = 100$ has 0.2967, over it. | correct | hint; limit 0.2010 + 0.0214 = 0.2224 picks alpha 30 (ESL 7.10 one-standard-error rule; Breiman et al. 1984); MC l3.s3.mc.nearly-twice gives 1.74 |
| l3-tuning | screens[3].feedback.correct | $\alpha = 30$: within one sd of the best, and more shrunk. | correct | feedback; limit 0.2010 + 0.0214 = 0.2224 picks alpha 30 (ESL 7.10 one-standard-error rule; Breiman et al. 1984); MC l3.s3.mc.nearly-twice gives 1.74 |
| l3-tuning | screens[3].feedback.generic | Not quite right. Find the largest $\alpha$ whose dot sits below the line. | correct | feedback; limit 0.2010 + 0.0214 = 0.2224 picks alpha 30 (ESL 7.10 one-standard-error rule; Breiman et al. 1984); MC l3.s3.mc.nearly-twice gives 1.74 |
| l3-tuning | screens[3].feedback.byKey.best | That is the best mean itself. The rule moves to a simpler model when one is within the noise. | correct | feedback line read against its key; limit 0.2010 + 0.0214 = 0.2224 picks alpha 30 (ESL 7.10 one-standard-error rule; Breiman et al. 1984); MC l3.s3.mc.nearly-twice gives 1.74 |
| l3-tuning | screens[3].feedback.byKey.over | At $\alpha = 100$ the mean, 0.2967, is above the line. | correct | feedback line read against its key; limit 0.2010 + 0.0214 = 0.2224 picks alpha 30 (ESL 7.10 one-standard-error rule; Breiman et al. 1984); MC l3.s3.mc.nearly-twice gives 1.74 |
| l3-tuning | screens[3].explain.text | Every mean below the line is within fold noise of the best, so we prefer the most shrunk, $\alpha = 30$. Th... | imprecise | finding 5: MC over 5,000 datasets gives mean fold sd / sd of the CV mean = 1.74 |
| l3-tuning | screens[3].explain.canvas | canvas: figure, values read into the checks | correct | explain; limit 0.2010 + 0.0214 = 0.2224 picks alpha 30 (ESL 7.10 one-standard-error rule; Breiman et al. 1984); MC l3.s3.mc.nearly-twice gives 1.74 |
| l3-tuning | screens[4].prose | A model can have two knobs. Here a `Pipeline` adds polynomial terms of degree 1 to 3, scales them, and fits... | correct | grid minimum 0.277 at degree 2, alpha 10; C(10,3) - 1 = 119 terms for 7 features |
| l3-tuning | screens[4].canvas | canvas: grid figure, values read into the checks | correct | grid minimum 0.277 at degree 2, alpha 10; C(10,3) - 1 = 119 terms for 7 features |
| l3-tuning | screens[4].question | Tap the best cell. | correct | grid minimum 0.277 at degree 2, alpha 10; C(10,3) - 1 = 119 terms for 7 features |
| l3-tuning | screens[4].widget.answer | ["r2c3"] | correct | key; grid minimum 0.277 at degree 2, alpha 10; C(10,3) - 1 = 119 terms for 7 features |
| l3-tuning | screens[4].widget.wrong[0] | deg3: ['r3c4'] | correct | slip value recomputed from its named mistake; grid minimum 0.277 at degree 2, alpha 10; C(10,3) - 1 = 119 terms for 7 features |
| l3-tuning | screens[4].widget.wrong[1] | simple: ['r1c1'] | correct | slip value recomputed from its named mistake; grid minimum 0.277 at degree 2, alpha 10; C(10,3) - 1 = 119 terms for 7 features |
| l3-tuning | screens[4].hints[0].text | Look for the smallest number in the whole grid, not in one row. | correct | hint; grid minimum 0.277 at degree 2, alpha 10; C(10,3) - 1 = 119 terms for 7 features |
| l3-tuning | screens[4].hints[1].text | Degree 2 has the lowest row. | correct | hint; grid minimum 0.277 at degree 2, alpha 10; C(10,3) - 1 = 119 terms for 7 features |
| l3-tuning | screens[4].hints[2].text | Within degree 2 the smallest is 0.277, at $\alpha = 10$. | correct | hint; grid minimum 0.277 at degree 2, alpha 10; C(10,3) - 1 = 119 terms for 7 features |
| l3-tuning | screens[4].feedback.correct | Degree 2 with $\alpha = 10$: 0.277. | correct | feedback; grid minimum 0.277 at degree 2, alpha 10; C(10,3) - 1 = 119 terms for 7 features |
| l3-tuning | screens[4].feedback.generic | Not quite right. Compare every cell. | correct | feedback; grid minimum 0.277 at degree 2, alpha 10; C(10,3) - 1 = 119 terms for 7 features |
| l3-tuning | screens[4].feedback.byKey.deg3 | That is degree 3’s best, 0.356. Degree 2 does better at 0.277. | correct | feedback line read against its key; grid minimum 0.277 at degree 2, alpha 10; C(10,3) - 1 = 119 terms for 7 features |
| l3-tuning | screens[4].feedback.byKey.simple | The plain linear model, 0.334, misses the curve in leverage. | correct | feedback line read against its key; grid minimum 0.277 at degree 2, alpha 10; C(10,3) - 1 = 119 terms for 7 features |
| l3-tuning | screens[4].explain.text | Degree 2 captures the curve; degree 3 has 119 terms and needs heavy shrinkage to survive. The best pair is ... | correct | explain; grid minimum 0.277 at degree 2, alpha 10; C(10,3) - 1 = 119 terms for 7 features |
| l3-tuning | screens[4].explain.canvas | canvas: figure, values read into the checks | correct | explain; grid minimum 0.277 at degree 2, alpha 10; C(10,3) - 1 = 119 terms for 7 features |
| l3-tuning | screens[5].prose | Compute a validation curve: for each $\alpha$, the mean 5-fold MSE of `Ridge(alpha=a)`, using one `KFold(n_... | correct | one KFold for every alpha; graded |
| l3-tuning | screens[5].canvas | canvas: plane figure, values read into the checks | correct | one KFold for every alpha; graded |
| l3-tuning | screens[5].question | Complete `validation_curve_ridge(X, y, alphas, k, seed)`. | correct | one KFold for every alpha; graded |
| l3-tuning | screens[5].widget.starter | code starter (10 lines) | correct | starter fails (grade-all --code); one KFold for every alpha; graded |
| l3-tuning | screens[5].widget.solution | code solution (12 lines) | correct | model solution passes every test; one KFold for every alpha; graded |
| l3-tuning | screens[5].widget.tests | 5 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; one KFold for every alpha; graded |
| l3-tuning | screens[5].widget.mutants | test 1: unknown scoring name raises; test 1: training error as the curve | correct | mutants first fail at the stated test (grade-all --code); one KFold for every alpha; graded |
| l3-tuning | screens[5].widget.how | Check runs 5 hidden tests on loans from `make_loans(n, p, seed)`, compared with math.isclose. The first run... | correct | key; one KFold for every alpha; graded |
| l3-tuning | screens[5].hints[0].text | One `cross_val_score` call per $\alpha$. | correct | hint; one KFold for every alpha; graded |
| l3-tuning | screens[5].hints[1].text | Use `scoring='neg_mean_squared_error'` and flip the sign. | correct | hint; one KFold for every alpha; graded |
| l3-tuning | screens[5].hints[2].text | scores = -cross_val_score(Ridge(alpha=a), X, y, cv=folds, scoring='neg_mean_squared_error'); means.append(r... | correct | hint; one KFold for every alpha; graded |
| l3-tuning | screens[5].feedback.correct | Your curve matches the dots: 0.2021, 0.2010, 0.2967 at 1, 10, 100. | correct | feedback; one KFold for every alpha; graded |
| l3-tuning | screens[5].feedback.generic | Some tests failed. For `make_loans(200, 15, 52)` and $\alpha = 1, 10, 100$ the answer is [0.2021, 0.201, 0.... | correct | feedback; one KFold for every alpha; graded |
| l3-tuning | screens[5].feedback.byKey.error | Your code did not load, so no test ran. Look for a syntax slip, such as a missing bracket, colon or indent,... | correct | feedback line read against its key; one KFold for every alpha; graded |
| l3-tuning | screens[5].feedback.byKey.test-1 | If test 1 stopped with an error, check the `scoring` name: `neg_mean_squared_error`. If its numbers are off... | correct | feedback line read against its key; one KFold for every alpha; graded |
| l3-tuning | screens[5].explain.text | One `KFold` object, reused, scores every $\alpha$ on identical folds, so the comparison is fair. Build `fol... | correct | explain; one KFold for every alpha; graded |
| l3-tuning | screens[6].prose | Write the one-standard-error rule. Find the setting with the lowest mean. Add its sd to its mean to get the... | correct | rule as code; own mutant first fails test 7 (l3.s6.byKey7) |
| l3-tuning | screens[6].canvas | canvas: plane figure, values read into the checks | correct | rule as code; own mutant first fails test 7 (l3.s6.byKey7) |
| l3-tuning | screens[6].question | Complete `pick_one_se(means, sds, alphas)`. | correct | rule as code; own mutant first fails test 7 (l3.s6.byKey7) |
| l3-tuning | screens[6].widget.starter | code starter (4 lines) | correct | starter fails (grade-all --code); rule as code; own mutant first fails test 7 (l3.s6.byKey7) |
| l3-tuning | screens[6].widget.solution | code solution (4 lines) | correct | model solution passes every test; rule as code; own mutant first fails test 7 (l3.s6.byKey7) |
| l3-tuning | screens[6].widget.tests | 7 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; rule as code; own mutant first fails test 7 (l3.s6.byKey7) |
| l3-tuning | screens[6].widget.how | Check runs 7 hidden tests, including a grid of one, an exact tie and alphas listed largest first, compared ... | correct | key; rule as code; own mutant first fails test 7 (l3.s6.byKey7) |
| l3-tuning | screens[6].hints[0].text | Use `min(range(len(means)), key=lambda i: means[i])` for the best index. | correct | hint; rule as code; own mutant first fails test 7 (l3.s6.byKey7) |
| l3-tuning | screens[6].hints[1].text | `limit = means[best] + sds[best]`. | correct | hint; rule as code; own mutant first fails test 7 (l3.s6.byKey7) |
| l3-tuning | screens[6].hints[2].text | Return `max(a for a, m in zip(alphas, means) if m <= limit)`. | correct | hint; rule as code; own mutant first fails test 7 (l3.s6.byKey7) |
| l3-tuning | screens[6].feedback.correct | Your rule picks $\alpha = 30$ on the ridge curve. | correct | feedback; rule as code; own mutant first fails test 7 (l3.s6.byKey7) |
| l3-tuning | screens[6].feedback.generic | Some tests failed. For the ridge curve’s five values at 0.01, 1, 10, 30, 100 the answer is 30. | correct | feedback; rule as code; own mutant first fails test 7 (l3.s6.byKey7) |
| l3-tuning | screens[6].feedback.byKey.test-7 | The alphas there run from largest to smallest. Return the largest $\alpha$ by value, not the last in the list. | correct | feedback line read against its key; rule as code; own mutant first fails test 7 (l3.s6.byKey7) |
| l3-tuning | screens[6].explain.text | The rule uses the best setting’s own sd as the noise yardstick. Taking `max` over values, not positions, wo... | correct | explain; rule as code; own mutant first fails test 7 (l3.s6.byKey7) |
| l3-tuning | screens[7].prose | You tune the 15-cell grid with `GridSearchCV`. Its `best_score_` is $-0.277$, the MSE of degree 2 with $\al... | correct | best_score_ is the minimum of 15 noisy scores (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l3-tuning | screens[7].canvas | canvas: grid figure, values read into the checks | correct | best_score_ is the minimum of 15 noisy scores (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l3-tuning | screens[7].question | What is the honest answer? | correct | best_score_ is the minimum of 15 noisy scores (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l3-tuning | screens[7].widget.options[0].text | 0.277, the best cross-validated score | correct | key; best_score_ is the minimum of 15 noisy scores (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l3-tuning | screens[7].widget.options[0].why | You reported the winner’s own score. It was chosen because it was the lowest of 15 noisy numbers, so it is ... | correct | wrong option; best_score_ is the minimum of 15 noisy scores (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l3-tuning | screens[7].widget.options[1].text | KEY: Probably a little above 0.277; one score on the locked test set will say | correct | key; best_score_ is the minimum of 15 noisy scores (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l3-tuning | screens[7].widget.options[2].text | The average of all 15 cells | correct | key; best_score_ is the minimum of 15 noisy scores (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l3-tuning | screens[7].widget.options[2].why | That averages settings you will never use, including degree 3 at 4.653. It measures the grid, not the model. | correct | wrong option; best_score_ is the minimum of 15 noisy scores (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l3-tuning | screens[7].widget.options[3].text | 0.277 minus one fold sd, to allow for noise | correct | key; best_score_ is the minimum of 15 noisy scores (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l3-tuning | screens[7].widget.options[3].why | You moved it the wrong way. Selection makes the best score optimistic, so the expected error is higher, not... | correct | wrong option; best_score_ is the minimum of 15 noisy scores (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l3-tuning | screens[7].hints[0].text | Why did this cell win? | correct | hint; best_score_ is the minimum of 15 noisy scores (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l3-tuning | screens[7].hints[1].text | Among 15 noisy scores, the lowest has a lucky draw built in. | correct | hint; best_score_ is the minimum of 15 noisy scores (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l3-tuning | screens[7].hints[2].text | The winning score did the choosing, so it cannot also be the unbiased report. Use rows the search never saw. | correct | hint; best_score_ is the minimum of 15 noisy scores (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l3-tuning | screens[7].feedback.correct | The score that chose the model cannot also report on it. | correct | feedback; best_score_ is the minimum of 15 noisy scores (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l3-tuning | screens[7].feedback.generic | Not quite right. Ask what job the 0.277 has already done. | correct | feedback; best_score_ is the minimum of 15 noisy scores (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l3-tuning | screens[7].feedback.byKey.best | You reported the best CV score as the expected test score. It is the minimum of 15 estimates, so it flatter... | correct | feedback line read against its key; best_score_ is the minimum of 15 noisy scores (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l3-tuning | screens[7].explain.text | Each cell’s CV score has noise; the minimum of 15 tends to have caught some lucky noise. One evaluation on ... | correct | explain; best_score_ is the minimum of 15 noisy scores (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l3-tuning | screens[8].prose | `GridSearchCV(pipe, param_grid, cv=folds, scoring=...)` runs the whole grid. A pipeline parameter is named ... | correct | Pipeline step__parameter names, refit=True default (scikit-learn 1.6.1, run in script; graded) |
| l3-tuning | screens[8].canvas | canvas: console figure, values read into the checks | correct | Pipeline step__parameter names, refit=True default (scikit-learn 1.6.1, run in script; graded) |
| l3-tuning | screens[8].question | Complete `grid_search_best(X_train, y_train, param_grid)` so it returns the best $\alpha$. | correct | Pipeline step__parameter names, refit=True default (scikit-learn 1.6.1, run in script; graded) |
| l3-tuning | screens[8].widget.starter | code starter (11 lines) | correct | starter fails (grade-all --code); Pipeline step__parameter names, refit=True default (scikit-learn 1.6.1, run in script; graded) |
| l3-tuning | screens[8].widget.solution | code solution (12 lines) | correct | model solution passes every test; Pipeline step__parameter names, refit=True default (scikit-learn 1.6.1, run in script; graded) |
| l3-tuning | screens[8].widget.tests | 5 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; Pipeline step__parameter names, refit=True default (scikit-learn 1.6.1, run in script; graded) |
| l3-tuning | screens[8].widget.mutants | test 1: wrong key in best_params_; test 1: step renamed, so the grid key does not match | correct | mutants first fail at the stated test (grade-all --code); Pipeline step__parameter names, refit=True default (scikit-learn 1.6.1, run in script; graded) |
| l3-tuning | screens[8].widget.how | Check runs 5 hidden tests, including a grid of one value. Each compares the returned $\alpha$ exactly with ... | correct | key; Pipeline step__parameter names, refit=True default (scikit-learn 1.6.1, run in script; graded) |
| l3-tuning | screens[8].hints[0].text | Pass `scoring='neg_mean_squared_error'` and `cv=folds`. | correct | hint; Pipeline step__parameter names, refit=True default (scikit-learn 1.6.1, run in script; graded) |
| l3-tuning | screens[8].hints[1].text | Call `search.fit(X_train, y_train)` before reading results. | correct | hint; Pipeline step__parameter names, refit=True default (scikit-learn 1.6.1, run in script; graded) |
| l3-tuning | screens[8].hints[2].text | Return `search.best_params_['ridge__alpha']`. | correct | hint; Pipeline step__parameter names, refit=True default (scikit-learn 1.6.1, run in script; graded) |
| l3-tuning | screens[8].feedback.correct | Your search agrees with scikit-learn on every grid. | correct | feedback; Pipeline step__parameter names, refit=True default (scikit-learn 1.6.1, run in script; graded) |
| l3-tuning | screens[8].feedback.generic | Some tests failed. For `make_loans(200, 15, 52)` and `{'ridge__alpha': [1, 10, 100]}` the answer is 10. | correct | feedback; Pipeline step__parameter names, refit=True default (scikit-learn 1.6.1, run in script; graded) |
| l3-tuning | screens[8].feedback.byKey.error | Your code did not load, so no test ran. Look for a syntax slip, such as a missing bracket, colon or indent,... | correct | feedback line read against its key; Pipeline step__parameter names, refit=True default (scikit-learn 1.6.1, run in script; graded) |
| l3-tuning | screens[8].feedback.byKey.test-1 | If test 1 stopped with an error, check that the grid key matches the step name, `ridge__alpha`, in both the... | correct | feedback line read against its key; Pipeline step__parameter names, refit=True default (scikit-learn 1.6.1, run in script; graded) |
| l3-tuning | screens[8].explain.text | The pipeline refits the scaler inside every fold, so no fold sees another’s means. With `refit=True`, the d... | correct | explain; Pipeline step__parameter names, refit=True default (scikit-learn 1.6.1, run in script; graded) |
| l3-tuning | screens[9].prose | Put the honest tuning procedure in order. | correct | lock, build, search, refit, score once (ESL 7.2, 7.10.2) |
| l3-tuning | screens[9].question | Order the steps from first to last. | correct | lock, build, search, refit, score once (ESL 7.2, 7.10.2) |
| l3-tuning | screens[9].widget.lines[0] | Split off the test rows and lock them | correct | key; lock, build, search, refit, score once (ESL 7.2, 7.10.2) |
| l3-tuning | screens[9].widget.lines[1] | Build the pipeline: `StandardScaler`, then `Ridge` | correct | key; lock, build, search, refit, score once (ESL 7.2, 7.10.2) |
| l3-tuning | screens[9].widget.lines[2] | Run `GridSearchCV` on the training rows only | correct | key; lock, build, search, refit, score once (ESL 7.2, 7.10.2) |
| l3-tuning | screens[9].widget.lines[3] | Read `best_params_`; the search refits that setting on all training rows | correct | key; lock, build, search, refit, score once (ESL 7.2, 7.10.2) |
| l3-tuning | screens[9].widget.lines[4] | Score the refitted model once on the test rows | correct | key; lock, build, search, refit, score once (ESL 7.2, 7.10.2) |
| l3-tuning | screens[9].widget.lines[5] | Report the test score and the grid that was searched | correct | key; lock, build, search, refit, score once (ESL 7.2, 7.10.2) |
| l3-tuning | screens[9].widget.answer | ["s1", "s2", "s3", "s4", "s5", "s6"] | correct | key; lock, build, search, refit, score once (ESL 7.2, 7.10.2) |
| l3-tuning | screens[9].widget.same | [["s1", "s2"]] | correct | key; lock, build, search, refit, score once (ESL 7.2, 7.10.2) |
| l3-tuning | screens[9].hints[0].text | What must happen before any data is used to choose? | correct | hint; lock, build, search, refit, score once (ESL 7.2, 7.10.2) |
| l3-tuning | screens[9].hints[1].text | The test rows are locked first, or at least before the search. | correct | hint; lock, build, search, refit, score once (ESL 7.2, 7.10.2) |
| l3-tuning | screens[9].hints[2].text | Lock, build, search, refit, score once, report. | correct | hint; lock, build, search, refit, score once (ESL 7.2, 7.10.2) |
| l3-tuning | screens[9].feedback.correct | The test rows wait, untouched, until one final score. | correct | feedback; lock, build, search, refit, score once (ESL 7.2, 7.10.2) |
| l3-tuning | screens[9].feedback.generic | Not quite right. The test rows must be locked before the search and used once after it. | correct | feedback; lock, build, search, refit, score once (ESL 7.2, 7.10.2) |
| l3-tuning | screens[9].explain.text | Locking the test rows first means the search cannot see them. Building the pipeline uses no data, so it may... | correct | explain; lock, build, search, refit, score once (ESL 7.2, 7.10.2) |
| l3-tuning | screens[10].prose | A momentum signal can look back 5 to 60 days. A researcher picked 20 days by eyeballing backtests of the wh... | correct | choosing on held-out folds (ESL 7.10.2) |
| l3-tuning | screens[10].question | What does the colleague’s method fix? | correct | choosing on held-out folds (ESL 7.10.2) |
| l3-tuning | screens[10].widget.options[0].text | KEY: The lookback is chosen on rows it is not judged on, so its score is not inflated by the choice | correct | key; choosing on held-out folds (ESL 7.10.2) |
| l3-tuning | screens[10].widget.options[1].text | It guarantees a better lookback than 20 days | correct | key; choosing on held-out folds (ESL 7.10.2) |
| l3-tuning | screens[10].widget.options[1].why | CV may pick 20 days too. What changes is that the reported score no longer contains the choice. | correct | wrong option; choosing on held-out folds (ESL 7.10.2) |
| l3-tuning | screens[10].widget.options[2].text | Nothing: eyeballing and CV both look at data | correct | key; choosing on held-out folds (ESL 7.10.2) |
| l3-tuning | screens[10].widget.options[2].why | Both look, but the eyeballed backtest scores the choice on the very rows that made it. CV keeps choosing an... | correct | wrong option; choosing on held-out folds (ESL 7.10.2) |
| l3-tuning | screens[10].widget.options[3].text | It removes the need for a locked test period | correct | key; choosing on held-out folds (ESL 7.10.2) |
| l3-tuning | screens[10].widget.options[3].why | The CV score still did the choosing. The locked years give the clean final number. | correct | wrong option; choosing on held-out folds (ESL 7.10.2) |
| l3-tuning | screens[10].hints[0].text | Which rows judged the 20-day choice? | correct | hint; choosing on held-out folds (ESL 7.10.2) |
| l3-tuning | screens[10].hints[1].text | The eyeballed backtest used every year both to pick and to score. | correct | hint; choosing on held-out folds (ESL 7.10.2) |
| l3-tuning | screens[10].hints[2].text | CV picks on held-out folds of the training years; the locked years then score once. | correct | hint; choosing on held-out folds (ESL 7.10.2) |
| l3-tuning | screens[10].feedback.correct | Choosing and judging on different rows is the whole point. | correct | feedback; choosing on held-out folds (ESL 7.10.2) |
| l3-tuning | screens[10].feedback.generic | Not quite right. Ask which rows the chosen lookback is scored on. | correct | feedback; choosing on held-out folds (ESL 7.10.2) |
| l3-tuning | screens[10].explain.text | Eyeballing a full-sample backtest is tuning on the test set. CV on the training years separates the choice ... | correct | explain; choosing on held-out folds (ESL 7.10.2) |
| l3-tuning | screens[11].prose | A spread model's research note says: “$\alpha$ chosen by 5-fold CV on 2015 to 2021; 2022 to 2023 held out. ... | correct | held-out years untouched by tuning; random folds in time are the level 2 caveat |
| l3-tuning | screens[11].question | Select all that apply. | correct | held-out years untouched by tuning; random folds in time are the level 2 caveat |
| l3-tuning | screens[11].widget.options[0].text | KEY: The choice of $\alpha$ never saw 2022 to 2023 | correct | key; held-out years untouched by tuning; random folds in time are the level 2 caveat |
| l3-tuning | screens[11].widget.options[1].text | KEY: If 2022 to 2023 was scored once, 0.23 is a fair estimate for loans like those | correct | key; held-out years untouched by tuning; random folds in time are the level 2 caveat |
| l3-tuning | screens[11].widget.options[2].text | KEY: Random folds within 2015 to 2021 may let later years inform earlier ones; level 2 deals with that | correct | key; held-out years untouched by tuning; random folds in time are the level 2 caveat |
| l3-tuning | screens[11].widget.options[3].text | The CV score on 2015 to 2021 is the expected error for 2022 to 2023 | correct | key; held-out years untouched by tuning; random folds in time are the level 2 caveat |
| l3-tuning | screens[11].widget.options[3].why | The CV score chose $\alpha$, so it is optimistic, and later years may differ. The held-out years answer tha... | correct | wrong option; held-out years untouched by tuning; random folds in time are the level 2 caveat |
| l3-tuning | screens[11].widget.options[4].text | Refitting on 2015 to 2023 before deployment invalidates the 0.23 | correct | key; held-out years untouched by tuning; random folds in time are the level 2 caveat |
| l3-tuning | screens[11].widget.options[4].why | Refitting the frozen recipe on more rows is normal. The 0.23 describes the recipe; the refit usually does s... | correct | wrong option; held-out years untouched by tuning; random folds in time are the level 2 caveat |
| l3-tuning | screens[11].hints[0].text | Which rows did the tuning see? | correct | hint; held-out years untouched by tuning; random folds in time are the level 2 caveat |
| l3-tuning | screens[11].hints[1].text | The held-out years are clean if they were scored once. | correct | hint; held-out years untouched by tuning; random folds in time are the level 2 caveat |
| l3-tuning | screens[11].hints[2].text | Three statements hold; the CV score and the refit claims do not. | correct | hint; held-out years untouched by tuning; random folds in time are the level 2 caveat |
| l3-tuning | screens[11].feedback.correct | A clean held-out period, with one caution about time order. | correct | feedback; held-out years untouched by tuning; random folds in time are the level 2 caveat |
| l3-tuning | screens[11].feedback.generic | Not quite right. Separate what the tuning saw from what was held out. | correct | feedback; held-out years untouched by tuning; random folds in time are the level 2 caveat |
| l3-tuning | screens[11].explain.text | The line is good practice: tuning on earlier years and one score on later ones. The CV number itself is opt... | correct | explain; held-out years untouched by tuning; random folds in time are the level 2 caveat |
| l3-tuning | summary.ideas | ["Choose a hyperparameter by its cross-validated score on the training rows, never by training error or the... | correct | summary of the screens above |
| l3-tuning | summary.formula.name | One-standard-error rule | correct | summary of the screens above |
| l3-tuning | summary.formula.tex | \alpha^{*} = \max\{\alpha : \overline{\text{MSE}}(\alpha) \le \overline{\text{MSE}}_{\text{best}} + \text{s... | correct | summary of the screens above |
| l3-tuning | summary.formula.note | For ridge, a larger $\alpha$ is a simpler model. | correct | summary of the screens above |
| l3-tuning | summary.trap | Reporting the best cross-validated score as the expected score on new data. | correct | summary of the screens above |
| l3-tuning | quiz[0].prose | Edge case: a grid of one. `GridSearchCV(Ridge(), {'alpha': [30]}, cv=folds)` is run. | correct | grid of one has nothing to select |
| l3-tuning | quiz[0].question | How does its `best_score_` compare with `cross_val_score(Ridge(alpha=30), ..., cv=folds)`? | correct | grid of one has nothing to select |
| l3-tuning | quiz[0].widget.options[0].text | KEY: They are the same number: with one setting nothing is selected, so nothing is flattered | correct | key; grid of one has nothing to select |
| l3-tuning | quiz[0].widget.options[1].text | It is lower, because it is the best of the grid | correct | key; grid of one has nothing to select |
| l3-tuning | quiz[0].widget.options[1].why | A best of one is just the one. There is no competition, so no selection bias. | correct | wrong option; grid of one has nothing to select |
| l3-tuning | quiz[0].widget.options[2].text | It is higher, because GridSearchCV refits on all rows | correct | key; grid of one has nothing to select |
| l3-tuning | quiz[0].widget.options[2].why | The refit happens after scoring and does not change `best_score_`. | correct | wrong option; grid of one has nothing to select |
| l3-tuning | quiz[0].feedback.correct | No choice, no optimism. | correct | feedback; grid of one has nothing to select |
| l3-tuning | quiz[0].feedback.generic | Not quite right. Ask how many settings competed. | correct | feedback; grid of one has nothing to select |
| l3-tuning | quiz[0].explain.text | Selection bias comes from picking the minimum of several noisy scores. With one setting, `best_score_` is t... | correct | explain; grid of one has nothing to select |
| l3-tuning | quiz[1].prose | Edge case: two settings tie. $\alpha = 0.01$ and $\alpha = 0.03$ both score 0.2025, with the same sd. | correct | ties: GridSearchCV takes the first (l3.q2.tie-first); more shrinkage, fewer effective parameters (ESL 3.4.1) |
| l3-tuning | quiz[1].question | Which should you choose? | correct | ties: GridSearchCV takes the first (l3.q2.tie-first); more shrinkage, fewer effective parameters (ESL 3.4.1) |
| l3-tuning | quiz[1].widget.options[0].text | KEY: $\alpha = 0.03$, the more shrunk model, in the spirit of the one-standard-error rule | correct | key; ties: GridSearchCV takes the first (l3.q2.tie-first); more shrinkage, fewer effective parameters (ESL 3.4.1) |
| l3-tuning | quiz[1].widget.options[1].text | $\alpha = 0.01$, because a smaller penalty fits the data better | correct | key; ties: GridSearchCV takes the first (l3.q2.tie-first); more shrinkage, fewer effective parameters (ESL 3.4.1) |
| l3-tuning | quiz[1].widget.options[1].why | It fits the training rows a touch better, but the held-out scores say the two predict equally well. Prefer ... | correct | wrong option; ties: GridSearchCV takes the first (l3.q2.tie-first); more shrinkage, fewer effective parameters (ESL 3.4.1) |
| l3-tuning | quiz[1].widget.options[2].text | Average the two models’ predictions | correct | key; ties: GridSearchCV takes the first (l3.q2.tie-first); more shrinkage, fewer effective parameters (ESL 3.4.1) |
| l3-tuning | quiz[1].widget.options[2].why | Possible, but needless: the two models are nearly identical. A tie is settled by preferring the simpler one. | correct | wrong option; ties: GridSearchCV takes the first (l3.q2.tie-first); more shrinkage, fewer effective parameters (ESL 3.4.1) |
| l3-tuning | quiz[1].feedback.correct | When the data cannot separate them, take the simpler model. | correct | feedback; ties: GridSearchCV takes the first (l3.q2.tie-first); more shrinkage, fewer effective parameters (ESL 3.4.1) |
| l3-tuning | quiz[1].feedback.generic | Not quite right. With equal scores, which model is simpler? | correct | feedback; ties: GridSearchCV takes the first (l3.q2.tie-first); more shrinkage, fewer effective parameters (ESL 3.4.1) |
| l3-tuning | quiz[1].explain.text | Equal CV scores mean the data cannot tell the settings apart. More shrinkage means fewer effective paramete... | correct | explain; ties: GridSearchCV takes the first (l3.q2.tie-first); more shrinkage, fewer effective parameters (ESL 3.4.1) |
| l3-tuning | quiz[2].prose | An analyst tries ten values of $k$ for $k$-nearest neighbours and scores each on the test set. The analyst ... | correct | tuning on the test set (ESL 7.10.2) |
| l3-tuning | quiz[2].question | What has gone wrong? | correct | tuning on the test set (ESL 7.10.2) |
| l3-tuning | quiz[2].widget.options[0].text | KEY: The test set did the tuning, so the reported score is the best of ten and biased low | correct | key; tuning on the test set (ESL 7.10.2) |
| l3-tuning | quiz[2].widget.options[1].text | Nothing, as long as the test set is large | correct | key; tuning on the test set (ESL 7.10.2) |
| l3-tuning | quiz[2].widget.options[1].why | A large test set reduces noise in each score. But the best of ten still flatters the winner, and no clean s... | correct | wrong option; tuning on the test set (ESL 7.10.2) |
| l3-tuning | quiz[2].widget.options[2].text | $k$-nearest neighbours cannot be tuned | correct | key; tuning on the test set (ESL 7.10.2) |
| l3-tuning | quiz[2].widget.options[2].why | It can, by CV on the training rows. | correct | wrong option; tuning on the test set (ESL 7.10.2) |
| l3-tuning | quiz[2].feedback.correct | Tune on the training rows; test once. | correct | feedback; tuning on the test set (ESL 7.10.2) |
| l3-tuning | quiz[2].feedback.generic | Not quite right. Ask which rows chose $k$. | correct | feedback; tuning on the test set (ESL 7.10.2) |
| l3-tuning | quiz[2].explain.text | Choosing $k$ on the test rows turns them into validation rows. The fix: tune $k$ by CV on the training rows... | correct | explain; tuning on the test set (ESL 7.10.2) |
| l3-tuning | quiz[3].prose | A notebook calls `GridSearchCV(pipe, grid, cv=5)` on a file of loans sorted by size. | correct | integer cv is unshuffled KFold for a regressor (check_cv, l3.q4.cv5) |
| l3-tuning | quiz[3].question | What folds does `cv=5` give for this regression? | correct | integer cv is unshuffled KFold for a regressor (check_cv, l3.q4.cv5) |
| l3-tuning | quiz[3].widget.options[0].text | KEY: `KFold(5)` without shuffling: consecutive blocks of the sorted file | correct | key; integer cv is unshuffled KFold for a regressor (check_cv, l3.q4.cv5) |
| l3-tuning | quiz[3].widget.options[1].text | Five shuffled folds | correct | key; integer cv is unshuffled KFold for a regressor (check_cv, l3.q4.cv5) |
| l3-tuning | quiz[3].widget.options[1].why | An integer `cv` builds `KFold(n_splits=5)`, which does not shuffle. Pass `KFold(5, shuffle=True, random_sta... | correct | wrong option; integer cv is unshuffled KFold for a regressor (check_cv, l3.q4.cv5) |
| l3-tuning | quiz[3].widget.options[2].text | Stratified folds | correct | key; integer cv is unshuffled KFold for a regressor (check_cv, l3.q4.cv5) |
| l3-tuning | quiz[3].widget.options[2].why | Stratified folds are the default only for classifiers. For a regression an integer gives plain, unshuffled ... | correct | wrong option; integer cv is unshuffled KFold for a regressor (check_cv, l3.q4.cv5) |
| l3-tuning | quiz[3].feedback.correct | On a sorted file that repeats lesson 2’s trap. | correct | feedback; integer cv is unshuffled KFold for a regressor (check_cv, l3.q4.cv5) |
| l3-tuning | quiz[3].feedback.generic | Not quite right. Recall what `KFold` does without `shuffle=True`. | correct | feedback; integer cv is unshuffled KFold for a regressor (check_cv, l3.q4.cv5) |
| l3-tuning | quiz[3].explain.text | For a regressor, `cv=5` means `KFold(5)` with no shuffle. On a sorted file each fold is a block of sizes th... | correct | explain; integer cv is unshuffled KFold for a regressor (check_cv, l3.q4.cv5) |
| l4-nested | title | Validation inside validation | correct | matches the lesson's content |
| l4-nested | objectives | ["Use nested cross-validation for an honest estimate after tuning."] | correct | matches the lesson's content |
| l4-nested | screens[0].prose | We built 200 loans where 15 candidate signals are pure noise: none predicts spread. Each bar is the 5-fold ... | correct | bars reproduced, best single 0.1647 (l4.s0.best-of-15); fresh-loan gap equals the fitted slope squared (l4.s0.fresh-loans) |
| l4-nested | screens[0].canvas | canvas: The axis starts at 0.160. | correct | bars reproduced, best single 0.1647 (l4.s0.best-of-15); fresh-loan gap equals the fitted slope squared (l4.s0.fresh-loans) |
| l4-nested | screens[0].question | On 5,000 new loans, how will signal 15 compare with predicting the average? | correct | bars reproduced, best single 0.1647 (l4.s0.best-of-15); fresh-loan gap equals the fitted slope squared (l4.s0.fresh-loans) |
| l4-nested | screens[0].widget.options[0].text | KEY: No better: its edge came from being the best of 15 noisy scores | correct | key; bars reproduced, best single 0.1647 (l4.s0.best-of-15); fresh-loan gap equals the fitted slope squared (l4.s0.fresh-loans) |
| l4-nested | screens[0].widget.options[1].text | About 2% better, as its CV score says | correct | key; bars reproduced, best single 0.1647 (l4.s0.best-of-15); fresh-loan gap equals the fitted slope squared (l4.s0.fresh-loans) |
| l4-nested | screens[0].widget.options[1].why | You trusted the winner’s score. It won because its noise happened to help on these 200 loans; that luck doe... | correct | wrong option; bars reproduced, best single 0.1647 (l4.s0.best-of-15); fresh-loan gap equals the fitted slope squared (l4.s0.fresh-loans) |
| l4-nested | screens[0].widget.options[2].text | Much better: CV already protects against overfitting | correct | key; bars reproduced, best single 0.1647 (l4.s0.best-of-15); fresh-loan gap equals the fitted slope squared (l4.s0.fresh-loans) |
| l4-nested | screens[0].widget.options[2].why | CV protects one model’s score. Choosing the best of 15 scores is a new step, and CV did not see it coming. | correct | wrong option; bars reproduced, best single 0.1647 (l4.s0.best-of-15); fresh-loan gap equals the fitted slope squared (l4.s0.fresh-loans) |
| l4-nested | screens[0].widget.options[3].text | Far worse, since noise signals always hurt | correct | key; bars reproduced, best single 0.1647 (l4.s0.best-of-15); fresh-loan gap equals the fitted slope squared (l4.s0.fresh-loans) |
| l4-nested | screens[0].widget.options[3].why | A noise signal costs a little, not a lot: one useless slope adds only a small error. | correct | wrong option; bars reproduced, best single 0.1647 (l4.s0.best-of-15); fresh-loan gap equals the fitted slope squared (l4.s0.fresh-loans) |
| l4-nested | screens[0].hints[0].text | Every signal is noise. What made one of them win? | correct | hint; bars reproduced, best single 0.1647 (l4.s0.best-of-15); fresh-loan gap equals the fitted slope squared (l4.s0.fresh-loans) |
| l4-nested | screens[0].hints[1].text | Look at how close all the bars are to the dashed line. | correct | hint; bars reproduced, best single 0.1647 (l4.s0.best-of-15); fresh-loan gap equals the fitted slope squared (l4.s0.fresh-loans) |
| l4-nested | screens[0].hints[2].text | The lowest of 15 noisy scores is low partly by luck. New loans bring new luck. | correct | hint; bars reproduced, best single 0.1647 (l4.s0.best-of-15); fresh-loan gap equals the fitted slope squared (l4.s0.fresh-loans) |
| l4-nested | screens[0].feedback.correct | On 5,000 new loans signal 15 scores 0.2010 against 0.1971 for the average. | correct | feedback; bars reproduced, best single 0.1647 (l4.s0.best-of-15); fresh-loan gap equals the fitted slope squared (l4.s0.fresh-loans) |
| l4-nested | screens[0].feedback.generic | Not quite right. Ask why signal 15 won. | correct | feedback; bars reproduced, best single 0.1647 (l4.s0.best-of-15); fresh-loan gap equals the fitted slope squared (l4.s0.fresh-loans) |
| l4-nested | screens[0].explain.text | Fresh loans give 0.2010 for signal 15 and 0.1971 for the average, so the winner is slightly worse. Its CV s... | correct | explain; bars reproduced, best single 0.1647 (l4.s0.best-of-15); fresh-loan gap equals the fitted slope squared (l4.s0.fresh-loans) |
| l4-nested | screens[0].explain.canvas | canvas: figure, values read into the checks | correct | explain; bars reproduced, best single 0.1647 (l4.s0.best-of-15); fresh-loan gap equals the fitted slope squared (l4.s0.fresh-loans) |
| l4-nested | screens[1].prose | To measure a choice, make the choosing part of what is tested. Split the rows into outer folds. Inside each... | correct | 4 x 3 = 12 inner fits |
| l4-nested | screens[1].canvas | canvas: tree figure, values read into the checks | correct | 4 x 3 = 12 inner fits |
| l4-nested | screens[1].question | With 4 outer folds and 3 inner folds, how many inner fits does each setting get? | correct | 4 x 3 = 12 inner fits |
| l4-nested | screens[1].widget.answer | 12 | correct | key; 4 x 3 = 12 inner fits |
| l4-nested | screens[1].widget.wrong[0] | sum: 7 | correct | slip value recomputed from its named mistake; 4 x 3 = 12 inner fits |
| l4-nested | screens[1].widget.wrong[1] | outer: 4 | correct | slip value recomputed from its named mistake; 4 x 3 = 12 inner fits |
| l4-nested | screens[1].hints[0].text | Count the leaves of the tree. | correct | hint; 4 x 3 = 12 inner fits |
| l4-nested | screens[1].hints[1].text | Every outer fold carries its own set of inner folds. | correct | hint; 4 x 3 = 12 inner fits |
| l4-nested | screens[1].hints[2].text | 4 outer folds, each with 3 inner folds: 12 leaves. | correct | hint; 4 x 3 = 12 inner fits |
| l4-nested | screens[1].feedback.correct | Twelve: the inner loop runs again inside every outer fold. | correct | feedback; 4 x 3 = 12 inner fits |
| l4-nested | screens[1].feedback.generic | Not quite right. Count the bottom row of the tree. | correct | feedback; 4 x 3 = 12 inner fits |
| l4-nested | screens[1].feedback.byKey.sum | You added. Each of the 4 outer folds has 3 inner folds, so multiply. | correct | feedback line read against its key; 4 x 3 = 12 inner fits |
| l4-nested | screens[1].feedback.byKey.outer | That counts the outer folds only. Each holds 3 inner fits. | correct | feedback line read against its key; 4 x 3 = 12 inner fits |
| l4-nested | screens[1].explain.text | Each leaf is one inner fit: train on the inner training rows, score on the inner fold. Four outer folds wit... | correct | explain; 4 x 3 = 12 inner fits |
| l4-nested | screens[1].explain.canvas | canvas: figure, values read into the checks | correct | explain; 4 x 3 = 12 inner fits |
| l4-nested | screens[2].prose | This is **nested cross-validation**. The **inner loop** runs inside one outer training set. The **outer loo... | correct | nested CV: inner chooses, outer measures (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[2].canvas | canvas: tree figure, values read into the checks | correct | nested CV: inner chooses, outer measures (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[2].question | Which loop chooses $\alpha$, and which measures the choice? | correct | nested CV: inner chooses, outer measures (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[2].widget.options[0].text | KEY: The inner loop chooses $\alpha$ on each outer training set; the outer fold then scores that choice once | correct | key; nested CV: inner chooses, outer measures (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[2].widget.options[1].text | The outer loop chooses $\alpha$; the inner loop measures it | correct | key; nested CV: inner chooses, outer measures (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[2].widget.options[1].why | You swapped the jobs. The outer test fold must stay unseen by the choice, so the choosing happens inside. | correct | wrong option; nested CV: inner chooses, outer measures (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[2].widget.options[2].text | Both loops choose $\alpha$, and we average the two choices | correct | key; nested CV: inner chooses, outer measures (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[2].widget.options[2].why | Only the inner loop chooses. The outer loop is the honest test of the whole recipe, choice included. | correct | wrong option; nested CV: inner chooses, outer measures (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[2].widget.options[3].text | Neither: $\alpha$ is fixed in advance | correct | key; nested CV: inner chooses, outer measures (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[2].widget.options[3].why | If $\alpha$ were fixed, plain CV would do. Nested CV exists because $\alpha$ is chosen from data. | correct | wrong option; nested CV: inner chooses, outer measures (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[2].hints[0].text | Which rows must the choice never see? | correct | hint; nested CV: inner chooses, outer measures (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[2].hints[1].text | The outer test fold plays the role of a test set. | correct | hint; nested CV: inner chooses, outer measures (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[2].hints[2].text | Inner folds pick $\alpha$ using outer training rows only; the outer fold then scores the winner. | correct | hint; nested CV: inner chooses, outer measures (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[2].feedback.correct | Inner chooses, outer measures. | correct | feedback; nested CV: inner chooses, outer measures (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[2].feedback.generic | Not quite right. Ask which rows act as the test set for the choice. | correct | feedback; nested CV: inner chooses, outer measures (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[2].explain.text | In outer fold 2, the inner loop sees only the other outer folds and picks an $\alpha$. That $\alpha$ is ref... | correct | explain; nested CV: inner chooses, outer measures (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[3].prose | A real run: 5 outer folds, 5 inner folds, a grid of 10 settings. After its inner loop, each outer fold refi... | correct | 5 x 5 x 10 + 5 = 255; plain search 51 |
| l4-nested | screens[3].canvas | canvas: Drawn with 4 × 4 to fit the page | correct | 5 x 5 x 10 + 5 = 255; plain search 51 |
| l4-nested | screens[3].question | Fill in the number of fits. | correct | 5 x 5 x 10 + 5 = 255; plain search 51 |
| l4-nested | screens[3].widget.columns | ["Count", "Fits"] | correct | key; 5 x 5 x 10 + 5 = 255; plain search 51 |
| l4-nested | screens[3].widget.rows[0] | ["Inner fits: outer × inner × settings", {"edit": true, "answer": 250, "tol": {"abs": 0}}] | correct | key; 5 x 5 x 10 + 5 = 255; plain search 51 |
| l4-nested | screens[3].widget.rows[1] | ["Refits of the winner, one per outer fold", {"edit": true, "answer": 5, "tol": {"abs": 0}}] | correct | key; 5 x 5 x 10 + 5 = 255; plain search 51 |
| l4-nested | screens[3].widget.rows[2] | ["Total", {"edit": true, "answer": 255, "tol": {"abs": 0}}] | correct | key; 5 x 5 x 10 + 5 = 255; plain search 51 |
| l4-nested | screens[3].hints[0].text | Multiply the three counts for the inner fits. | correct | hint; 5 x 5 x 10 + 5 = 255; plain search 51 |
| l4-nested | screens[3].hints[1].text | $5 \times 5 \times 10 = 250$. | correct | hint; 5 x 5 x 10 + 5 = 255; plain search 51 |
| l4-nested | screens[3].hints[2].text | Add one refit per outer fold: 250 + 5 = 255. | correct | hint; 5 x 5 x 10 + 5 = 255; plain search 51 |
| l4-nested | screens[3].feedback.correct | 250 inner fits and 5 refits: 255 in all. | correct | feedback; 5 x 5 x 10 + 5 = 255; plain search 51 |
| l4-nested | screens[3].feedback.generic | Not quite right. Multiply outer, inner and settings, then add the refits. | correct | feedback; 5 x 5 x 10 + 5 = 255; plain search 51 |
| l4-nested | screens[3].explain.text | Every setting is fitted in every inner fold of every outer fold: $5 \times 5 \times 10 = 250$. Each outer f... | correct | explain; 5 x 5 x 10 + 5 = 255; plain search 51 |
| l4-nested | screens[4].prose | Back to the 200 noise loans. For three searches we compare the **inner best**, the winning setting’s own CV... | correct | all six bars reproduced (l4.s4.repro.*); 40 fresh datasets give 0.7%, 3.7%, 5.6% (l4.s4.mc.gaps-1-4-6) |
| l4-nested | screens[4].canvas | canvas: The same 200 noise loans as the first screen. The axis starts at 0.150. | correct | all six bars reproduced (l4.s4.repro.*); 40 fresh datasets give 0.7%, 3.7%, 5.6% (l4.s4.mc.gaps-1-4-6) |
| l4-nested | screens[4].question | For the search over 105 pairs, how much higher is the nested MSE than the inner best? | correct | all six bars reproduced (l4.s4.repro.*); 40 fresh datasets give 0.7%, 3.7%, 5.6% (l4.s4.mc.gaps-1-4-6) |
| l4-nested | screens[4].widget.answer | 0.0179 | correct | key; all six bars reproduced (l4.s4.repro.*); 40 fresh datasets give 0.7%, 3.7%, 5.6% (l4.s4.mc.gaps-1-4-6) |
| l4-nested | screens[4].widget.accept | 0.0179 ± 0.0005, that is 0.1809 − 0.1630 | correct | key; all six bars reproduced (l4.s4.repro.*); 40 fresh datasets give 0.7%, 3.7%, 5.6% (l4.s4.mc.gaps-1-4-6) |
| l4-nested | screens[4].widget.wrong[0] | ridge: 0.004 | correct | slip value recomputed from its named mistake; all six bars reproduced (l4.s4.repro.*); 40 fresh datasets give 0.7%, 3.7%, 5.6% (l4.s4.mc.gaps-1-4-6) |
| l4-nested | screens[4].hints[0].text | Read the two bars above “105 pairs”. | correct | hint; all six bars reproduced (l4.s4.repro.*); 40 fresh datasets give 0.7%, 3.7%, 5.6% (l4.s4.mc.gaps-1-4-6) |
| l4-nested | screens[4].hints[1].text | Inner best 0.1630, nested 0.1809. | correct | hint; all six bars reproduced (l4.s4.repro.*); 40 fresh datasets give 0.7%, 3.7%, 5.6% (l4.s4.mc.gaps-1-4-6) |
| l4-nested | screens[4].hints[2].text | 0.1809 − 0.1630 = 0.0179. | correct | hint; all six bars reproduced (l4.s4.repro.*); 40 fresh datasets give 0.7%, 3.7%, 5.6% (l4.s4.mc.gaps-1-4-6) |
| l4-nested | screens[4].feedback.correct | 0.0179: the pair search flatters itself by about 10%. | correct | feedback; all six bars reproduced (l4.s4.repro.*); 40 fresh datasets give 0.7%, 3.7%, 5.6% (l4.s4.mc.gaps-1-4-6) |
| l4-nested | screens[4].feedback.generic | Not quite right. Subtract the inner best from the nested score for 105 pairs. | correct | feedback; all six bars reproduced (l4.s4.repro.*); 40 fresh datasets give 0.7%, 3.7%, 5.6% (l4.s4.mc.gaps-1-4-6) |
| l4-nested | screens[4].feedback.byKey.ridge | That is the gap for the 6 α values. Read the 105-pair bars. | correct | feedback line read against its key; all six bars reproduced (l4.s4.repro.*); 40 fresh datasets give 0.7%, 3.7%, 5.6% (l4.s4.mc.gaps-1-4-6) |
| l4-nested | screens[4].explain.text | The gap grows with the search: 0.0040 for 6 α values, 0.0072 for 15 signals, 0.0179 for 105 pairs. Over 20 ... | correct | explain; all six bars reproduced (l4.s4.repro.*); 40 fresh datasets give 0.7%, 3.7%, 5.6% (l4.s4.mc.gaps-1-4-6) |
| l4-nested | screens[4].explain.canvas | canvas: figure, values read into the checks | correct | explain; all six bars reproduced (l4.s4.repro.*); 40 fresh datasets give 0.7%, 3.7%, 5.6% (l4.s4.mc.gaps-1-4-6) |
| l4-nested | screens[5].prose | A `GridSearchCV` is itself a model: `fit` tunes and refits. So `cross_val_score(search, X, y, cv=outer)` is... | correct | cross_val_score(GridSearchCV) is nested CV; inner KFold reshuffles a shorter list (scikit-learn 1.6.1, run in script; graded) |
| l4-nested | screens[5].canvas | canvas: tree figure, values read into the checks | correct | cross_val_score(GridSearchCV) is nested CV; inner KFold reshuffles a shorter list (scikit-learn 1.6.1, run in script; graded) |
| l4-nested | screens[5].question | Complete `nested_cv_mse(X, y, alphas, k_outer, k_inner, seed)`: the mean outer MSE for ridge, rounded to 4 ... | correct | cross_val_score(GridSearchCV) is nested CV; inner KFold reshuffles a shorter list (scikit-learn 1.6.1, run in script; graded) |
| l4-nested | screens[5].widget.starter | code starter (9 lines) | correct | starter fails (grade-all --code); cross_val_score(GridSearchCV) is nested CV; inner KFold reshuffles a shorter list (scikit-learn 1.6.1, run in script; graded) |
| l4-nested | screens[5].widget.solution | code solution (11 lines) | correct | model solution passes every test; cross_val_score(GridSearchCV) is nested CV; inner KFold reshuffles a shorter list (scikit-learn 1.6.1, run in script; graded) |
| l4-nested | screens[5].widget.tests | 5 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; cross_val_score(GridSearchCV) is nested CV; inner KFold reshuffles a shorter list (scikit-learn 1.6.1, run in script; graded) |
| l4-nested | screens[5].widget.mutants | test 1: pipeline-style grid key on a bare Ridge raises; test 1: returns the inner best | correct | mutants first fail at the stated test (grade-all --code); cross_val_score(GridSearchCV) is nested CV; inner KFold reshuffles a shorter list (scikit-learn 1.6.1, run in script; graded) |
| l4-nested | screens[5].widget.how | Check runs 5 hidden tests, up to 5 × 5 folds with 6 alphas on 300 loans, compared with math.isclose. Each t... | correct | key; cross_val_score(GridSearchCV) is nested CV; inner KFold reshuffles a shorter list (scikit-learn 1.6.1, run in script; graded) |
| l4-nested | screens[5].hints[0].text | Build the search with `cv=inner` and `scoring='neg_mean_squared_error'`. | correct | hint; cross_val_score(GridSearchCV) is nested CV; inner KFold reshuffles a shorter list (scikit-learn 1.6.1, run in script; graded) |
| l4-nested | screens[5].hints[1].text | Then pass the unfitted search to `cross_val_score` with `cv=outer`. | correct | hint; cross_val_score(GridSearchCV) is nested CV; inner KFold reshuffles a shorter list (scikit-learn 1.6.1, run in script; graded) |
| l4-nested | screens[5].hints[2].text | search = GridSearchCV(Ridge(), {'alpha': alphas}, cv=inner, scoring='neg_mean_squared_error'); scores = cro... | correct | hint; cross_val_score(GridSearchCV) is nested CV; inner KFold reshuffles a shorter list (scikit-learn 1.6.1, run in script; graded) |
| l4-nested | screens[5].feedback.correct | Your nested CV matches: 0.2207 on the 300 loans. | correct | feedback; cross_val_score(GridSearchCV) is nested CV; inner KFold reshuffles a shorter list (scikit-learn 1.6.1, run in script; graded) |
| l4-nested | screens[5].feedback.generic | Some tests failed. For `make_loans(300, 10, 5)`, alphas 0.1 to 1000, 5 × 5 folds, seed 0, the answer is 0.2... | correct | feedback; cross_val_score(GridSearchCV) is nested CV; inner KFold reshuffles a shorter list (scikit-learn 1.6.1, run in script; graded) |
| l4-nested | screens[5].feedback.byKey.error | Your code did not load, so no test ran. Look for a syntax slip, such as a missing bracket, colon or indent,... | correct | feedback line read against its key; cross_val_score(GridSearchCV) is nested CV; inner KFold reshuffles a shorter list (scikit-learn 1.6.1, run in script; graded) |
| l4-nested | screens[5].feedback.byKey.test-1 | If test 1 stopped with an error, check the grid: `{'alpha': alphas}`, since the search wraps a bare `Ridge`... | correct | feedback line read against its key; cross_val_score(GridSearchCV) is nested CV; inner KFold reshuffles a shorter list (scikit-learn 1.6.1, run in script; graded) |
| l4-nested | screens[5].explain.text | `cross_val_score` clones the search for each outer fold, so every inner loop starts fresh on that fold’s tr... | correct | explain; cross_val_score(GridSearchCV) is nested CV; inner KFold reshuffles a shorter list (scikit-learn 1.6.1, run in script; graded) |
| l4-nested | screens[6].prose | On the 200 noise loans an analyst tunes ridge over 6 values of $\alpha$, then runs nested CV. The console s... | correct | report the nested score (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)); both scored models train on 160 rows |
| l4-nested | screens[6].canvas | canvas: console figure, values read into the checks | correct | report the nested score (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)); both scored models train on 160 rows |
| l4-nested | screens[6].question | Which number should the model card report? | correct | report the nested score (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)); both scored models train on 160 rows |
| l4-nested | screens[6].widget.options[0].text | 0.1681, the tuned model’s best CV score | correct | key; report the nested score (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)); both scored models train on 160 rows |
| l4-nested | screens[6].widget.options[0].why | You reported the inner best. It is the score that chose $\alpha$, so it carries the luck of the choice. | correct | wrong option; report the nested score (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)); both scored models train on 160 rows |
| l4-nested | screens[6].widget.options[1].text | KEY: 0.1721, the nested CV score | correct | key; report the nested score (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)); both scored models train on 160 rows |
| l4-nested | screens[6].widget.options[2].text | Their average, 0.1701 | correct | key; report the nested score (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)); both scored models train on 160 rows |
| l4-nested | screens[6].widget.options[2].why | Averaging an optimistic number with an honest one just gives a less optimistic one. Report the honest one. | correct | wrong option; report the nested score (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)); both scored models train on 160 rows |
| l4-nested | screens[6].widget.options[3].text | 0.1681, because nested CV trains on fewer rows and is pessimistic | correct | key; report the nested score (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)); both scored models train on 160 rows |
| l4-nested | screens[6].widget.options[3].why | Both numbers come from models trained on 160 of the 200 loans. The gap is the choice, not the training size. | correct | wrong option; report the nested score (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)); both scored models train on 160 rows |
| l4-nested | screens[6].hints[0].text | Which number was used to pick $\alpha$? | correct | hint; report the nested score (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)); both scored models train on 160 rows |
| l4-nested | screens[6].hints[1].text | `best_score_` is the minimum over the grid. | correct | hint; report the nested score (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)); both scored models train on 160 rows |
| l4-nested | screens[6].hints[2].text | The nested score tests the choosing on folds the choice never saw. | correct | hint; report the nested score (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)); both scored models train on 160 rows |
| l4-nested | screens[6].feedback.correct | The number you tuned on is not the number you report. | correct | feedback; report the nested score (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)); both scored models train on 160 rows |
| l4-nested | screens[6].feedback.generic | Not quite right. Ask which number did the choosing. | correct | feedback; report the nested score (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)); both scored models train on 160 rows |
| l4-nested | screens[6].feedback.byKey.inner | You reported the inner best as the estimate. It was selected for being low, so it is biased low. | correct | feedback line read against its key; report the nested score (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)); both scored models train on 160 rows |
| l4-nested | screens[6].feedback.byKey.size | With 5 outer and 5 inner folds, both scored models train on 160 loans. Size does not explain the gap. | correct | feedback line read against its key; report the nested score (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)); both scored models train on 160 rows |
| l4-nested | screens[6].explain.text | `best_score_` is the lowest of six CV scores, so it is optimistic. The nested score measures the whole reci... | correct | explain; report the nested score (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)); both scored models train on 160 rows |
| l4-nested | screens[7].prose | Return both numbers from the last screen. The inner best is `-search.best_score_` after fitting the search ... | correct | graded; gap 0.0040 and -0.0008 from the tests |
| l4-nested | screens[7].canvas | canvas: The same 200 noise loans as the first screen. The axis starts at 0.150. | correct | graded; gap 0.0040 and -0.0008 from the tests |
| l4-nested | screens[7].question | Complete `selection_gap(X, y, alphas, k, seed)`, returning `(inner_best_mean, nested_mean)`. | correct | graded; gap 0.0040 and -0.0008 from the tests |
| l4-nested | screens[7].widget.starter | code starter (9 lines) | correct | starter fails (grade-all --code); graded; gap 0.0040 and -0.0008 from the tests |
| l4-nested | screens[7].widget.solution | code solution (12 lines) | correct | model solution passes every test; graded; gap 0.0040 and -0.0008 from the tests |
| l4-nested | screens[7].widget.tests | 4 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; graded; gap 0.0040 and -0.0008 from the tests |
| l4-nested | screens[7].widget.mutants | test 1: best_score_ read before fitting; test 1: tunes on all rows, then cross-validates the tuned model | correct | mutants first fail at the stated test (grade-all --code); graded; gap 0.0040 and -0.0008 from the tests |
| l4-nested | screens[7].widget.how | Check runs 4 hidden tests, on noise loans and real ones, compared with math.isclose; each takes a second or... | correct | key; graded; gap 0.0040 and -0.0008 from the tests |
| l4-nested | screens[7].hints[0].text | Two calls: `search.fit(X, y)` and `cross_val_score(search, ...)`. | correct | hint; graded; gap 0.0040 and -0.0008 from the tests |
| l4-nested | screens[7].hints[1].text | inner_best = -search.best_score_ | correct | hint; graded; gap 0.0040 and -0.0008 from the tests |
| l4-nested | screens[7].hints[2].text | nested = -cross_val_score(search, X, y, cv=folds, scoring='neg_mean_squared_error').mean() | correct | hint; graded; gap 0.0040 and -0.0008 from the tests |
| l4-nested | screens[7].feedback.correct | (0.1681, 0.1721) on the noise loans. | correct | feedback; graded; gap 0.0040 and -0.0008 from the tests |
| l4-nested | screens[7].feedback.generic | Some tests failed. For `make_noise(200, 15, 71)` with alphas 0.1 to 10000, 5 folds, seed 0, the answer is (... | correct | feedback; graded; gap 0.0040 and -0.0008 from the tests |
| l4-nested | screens[7].feedback.byKey.error | Your code did not load, so no test ran. Look for a syntax slip, such as a missing bracket, colon or indent,... | correct | feedback line read against its key; graded; gap 0.0040 and -0.0008 from the tests |
| l4-nested | screens[7].feedback.byKey.test-1 | If test 1 stopped with an error, fit the search before reading `best_score_`. If the nested number is off, ... | correct | feedback line read against its key; graded; gap 0.0040 and -0.0008 from the tests |
| l4-nested | screens[7].explain.text | On the noise loans the gap is 0.0040. On `make_loans(200, 15, 52)` it is −0.0008: with a real signal and a ... | correct | explain; graded; gap 0.0040 and -0.0008 from the tests |
| l4-nested | screens[8].prose | Nested CV on 200 real loans, tuning $\alpha$ over 1, 3, 10, 30, 100. Each outer fold’s inner loop picked it... | correct | table mean 0.2002; nested CV scores the recipe (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[8].canvas | canvas: table figure, values read into the checks | correct | table mean 0.2002; nested CV scores the recipe (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[8].question | What do you report, and which model do you deploy? | correct | table mean 0.2002; nested CV scores the recipe (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[8].widget.options[0].text | KEY: Report 0.2002 for the recipe “tune α by 5-fold CV”; deploy the recipe run on all 200 loans, α = 10 | correct | key; table mean 0.2002; nested CV scores the recipe (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[8].widget.options[1].text | Report 0.2002 and deploy α = 3, the most common choice | correct | key; table mean 0.2002; nested CV scores the recipe (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[8].widget.options[1].why | A vote over folds is not the recipe that was scored. Run the same tuning on all rows, which picks 10. | correct | wrong option; table mean 0.2002; nested CV scores the recipe (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[8].widget.options[2].text | Report nothing: nested CV failed because the folds disagree | correct | key; table mean 0.2002; nested CV scores the recipe (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[8].widget.options[2].why | Disagreement is normal when the curve is flat. The outer mean still scores the recipe, whatever it picks. | correct | wrong option; table mean 0.2002; nested CV scores the recipe (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[8].widget.options[3].text | Report fold 1’s 0.1572 with α = 3, the best fold | correct | key; table mean 0.2002; nested CV scores the recipe (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[8].widget.options[3].why | You picked the luckiest fold. Report the mean over all outer folds. | correct | wrong option; table mean 0.2002; nested CV scores the recipe (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[8].hints[0].text | What did nested CV score: one α, or a way of choosing α? | correct | hint; table mean 0.2002; nested CV scores the recipe (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[8].hints[1].text | Each outer fold applied the same recipe and got its own answer. | correct | hint; table mean 0.2002; nested CV scores the recipe (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[8].hints[2].text | The score belongs to the recipe; the final model is that recipe run on all the data. | correct | hint; table mean 0.2002; nested CV scores the recipe (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[8].feedback.correct | Nested CV scores the procedure; the final fit uses the procedure on everything. | correct | feedback; table mean 0.2002; nested CV scores the recipe (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[8].feedback.generic | Not quite right. Ask what each outer fold was testing. | correct | feedback; table mean 0.2002; nested CV scores the recipe (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[8].explain.text | Every outer fold ran the same recipe, so their mean, 0.2002, is the recipe’s score. Different picks just sa... | correct | explain; table mean 0.2002; nested CV scores the recipe (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[8].explain.canvas | canvas: figure, values read into the checks | correct | explain; table mean 0.2002; nested CV scores the recipe (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[9].prose | Let $\hat\alpha_j$ be the inner loop's setting on outer training set $j$, and $m_j(\hat\alpha_j)$ its MSE o... | correct | K(K_in G + 1) fits; bias grows with the search and shrinks with n (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[9].question | When is nested CV worth its cost? | correct | K(K_in G + 1) fits; bias grows with the search and shrinks with n (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[9].widget.options[0].text | KEY: Small data and a big search: say 300 loans and 40 settings | correct | key; K(K_in G + 1) fits; bias grows with the search and shrinks with n (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[9].widget.options[1].text | Large data and a small search: 50,000 loans and 3 settings | correct | key; K(K_in G + 1) fits; bias grows with the search and shrinks with n (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[9].widget.options[1].why | There a locked test set of 10,000 loans measures the choice cheaply and precisely. The selection gap is tin... | correct | wrong option; K(K_in G + 1) fits; bias grows with the search and shrinks with n (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[9].widget.options[2].text | Always: it replaces the locked test set | correct | key; K(K_in G + 1) fits; bias grows with the search and shrinks with n (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[9].widget.options[2].why | It costs $K$ times a normal search. With plenty of data, a locked test set does the same job for one extra ... | correct | wrong option; K(K_in G + 1) fits; bias grows with the search and shrinks with n (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[9].widget.options[3].text | Never: the gap is always about 1% | correct | key; K(K_in G + 1) fits; bias grows with the search and shrinks with n (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[9].widget.options[3].why | The gap grows with the search and shrinks with the rows. Our 105-pair search on 200 loans flattered itself ... | correct | wrong option; K(K_in G + 1) fits; bias grows with the search and shrinks with n (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[9].feedback.correct | Small data cannot spare a test set, and big searches flatter themselves most. | correct | feedback; K(K_in G + 1) fits; bias grows with the search and shrinks with n (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[9].feedback.generic | Not quite right. Weigh the size of the search against the rows available. | correct | feedback; K(K_in G + 1) fits; bias grows with the search and shrinks with n (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[9].explain.text | Selection bias grows with the number of settings and shrinks with the data. With few rows, holding out a te... | correct | explain; K(K_in G + 1) fits; bias grows with the search and shrinks with n (Cawley and Talbot (2010), selection bias; Varma and Simon (2006)) |
| l4-nested | screens[10].prose | Before launching a nested run, count the fits. Use the total from the table: inner fits for every outer fol... | correct | count_fits; own mutant first fails test 1 (l4.s10.byKey1) |
| l4-nested | screens[10].canvas | canvas: tree figure, values read into the checks | correct | count_fits; own mutant first fails test 1 (l4.s10.byKey1) |
| l4-nested | screens[10].question | Complete `count_fits(k_outer, k_inner, grid_size)`. | correct | count_fits; own mutant first fails test 1 (l4.s10.byKey1) |
| l4-nested | screens[10].widget.starter | code starter (2 lines) | correct | starter fails (grade-all --code); count_fits; own mutant first fails test 1 (l4.s10.byKey1) |
| l4-nested | screens[10].widget.solution | code solution (2 lines) | correct | model solution passes every test; count_fits; own mutant first fails test 1 (l4.s10.byKey1) |
| l4-nested | screens[10].widget.tests | 6 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; count_fits; own mutant first fails test 1 (l4.s10.byKey1) |
| l4-nested | screens[10].widget.how | Check runs 6 hidden tests, compared exactly with fit counts we recorded by counting the calls to `fit` in s... | correct | key; count_fits; own mutant first fails test 1 (l4.s10.byKey1) |
| l4-nested | screens[10].hints[0].text | Inner fits per outer fold: `k_inner * grid_size`. | correct | hint; count_fits; own mutant first fails test 1 (l4.s10.byKey1) |
| l4-nested | screens[10].hints[1].text | Each outer fold adds one refit. | correct | hint; count_fits; own mutant first fails test 1 (l4.s10.byKey1) |
| l4-nested | screens[10].hints[2].text | Return `k_outer * (k_inner * grid_size + 1)`. | correct | hint; count_fits; own mutant first fails test 1 (l4.s10.byKey1) |
| l4-nested | screens[10].feedback.correct | 255 for 5 × 5 × 10, and 2,010 for 10 × 10 × 20. | correct | feedback; count_fits; own mutant first fails test 1 (l4.s10.byKey1) |
| l4-nested | screens[10].feedback.generic | Some tests failed. `count_fits(5, 5, 10)` should give 255. | correct | feedback; count_fits; own mutant first fails test 1 (l4.s10.byKey1) |
| l4-nested | screens[10].feedback.byKey.test-1 | That is the 5 × 5 × 10 run. Include the 5 refits: 255. | correct | feedback line read against its key; count_fits; own mutant first fails test 1 (l4.s10.byKey1) |
| l4-nested | screens[10].explain.text | A 10 × 10 × 20 nested run needs 2,010 fits, nearly eight times the 5 × 5 × 10 run. Small folds and small gr... | correct | explain; count_fits; own mutant first fails test 1 (l4.s10.byKey1) |
| l4-nested | screens[11].prose | A 30-feature credit model on 300 loans is tuned over a 10-point $\alpha$ grid. The grid’s best 5-fold CV MS... | correct | 0.030 / 0.200 = 0.15 |
| l4-nested | screens[11].question | By what percentage of the nested score does the grid’s best number flatter the model? | correct | 0.030 / 0.200 = 0.15 |
| l4-nested | screens[11].widget.answer | 0.15 | correct | key; 0.030 / 0.200 = 0.15 |
| l4-nested | screens[11].widget.accept | 15%, that is (0.200 − 0.170) / 0.200 | correct | key; 0.030 / 0.200 = 0.15 |
| l4-nested | screens[11].widget.wrong[0] | other: 0.1765 | correct | slip value recomputed from its named mistake; 0.030 / 0.200 = 0.15 |
| l4-nested | screens[11].widget.wrong[1] | raw: 0.03 | correct | slip value recomputed from its named mistake; 0.030 / 0.200 = 0.15 |
| l4-nested | screens[11].hints[0].text | Take the difference, then divide by the nested score. | correct | hint; 0.030 / 0.200 = 0.15 |
| l4-nested | screens[11].hints[1].text | The difference is 0.030. | correct | hint; 0.030 / 0.200 = 0.15 |
| l4-nested | screens[11].hints[2].text | 0.030 / 0.200 = 15%. | correct | hint; 0.030 / 0.200 = 0.15 |
| l4-nested | screens[11].feedback.correct | 15% lower than the honest number. | correct | feedback; 0.030 / 0.200 = 0.15 |
| l4-nested | screens[11].feedback.generic | Not quite right. Divide 0.030 by 0.200. | correct | feedback; 0.030 / 0.200 = 0.15 |
| l4-nested | screens[11].feedback.byKey.other | You divided by 0.170. Measured against the honest score, the flattery is 0.030 / 0.200 = 15%. | correct | feedback line read against its key; 0.030 / 0.200 = 0.15 |
| l4-nested | screens[11].feedback.byKey.raw | That is the gap in MSE units, 0.030. Express it as a share of 0.200. | correct | feedback line read against its key; 0.030 / 0.200 = 0.15 |
| l4-nested | screens[11].explain.text | $(0.200 - 0.170)/0.200 = 0.15$. A gap that large says the search had a lot of freedom for 300 rows. The mod... | correct | explain; 0.030 / 0.200 = 0.15 |
| l4-nested | summary.ideas | ["The best CV score after tuning is biased low: it was chosen for being low.", "Nested CV tunes inside each... | correct | summary of the screens above |
| l4-nested | summary.formula.name | Nested cross-validation | correct | summary of the screens above |
| l4-nested | summary.formula.tex | \text{nested CV} = \frac{1}{K}\sum_{j=1}^{K} m_j(\hat\alpha_j) | correct | summary of the screens above |
| l4-nested | summary.formula.note | $\hat\alpha_j$ is chosen without outer fold $j$. | correct | summary of the screens above |
| l4-nested | summary.trap | Reporting the inner best, `best_score_`, as the estimate of the tuned model’s error. | correct | summary of the screens above |
| l4-nested | quiz[0].prose | An analyst runs `GridSearchCV` on all 400 loans, takes the best $\alpha$. The analyst then reports a 5-fold... | correct | tune on all rows then CV the tuned model leaks the choice (ESL 7.10.2) |
| l4-nested | quiz[0].question | What is wrong? | correct | tune on all rows then CV the tuned model leaks the choice (ESL 7.10.2) |
| l4-nested | quiz[0].widget.options[0].text | KEY: Every fold’s test rows helped choose $\alpha$, so the CV score still carries the choice | correct | key; tune on all rows then CV the tuned model leaks the choice (ESL 7.10.2) |
| l4-nested | quiz[0].widget.options[1].text | Nothing: the second CV uses fresh folds | correct | key; tune on all rows then CV the tuned model leaks the choice (ESL 7.10.2) |
| l4-nested | quiz[0].widget.options[1].why | New folds of the same rows are not fresh. All 400 loans chose $\alpha$ before being used to score it. | correct | wrong option; tune on all rows then CV the tuned model leaks the choice (ESL 7.10.2) |
| l4-nested | quiz[0].widget.options[2].text | It fits too many models | correct | key; tune on all rows then CV the tuned model leaks the choice (ESL 7.10.2) |
| l4-nested | quiz[0].widget.options[2].why | Cost is not the issue. The tuning saw every row, so no fold is a clean test of it. | correct | wrong option; tune on all rows then CV the tuned model leaks the choice (ESL 7.10.2) |
| l4-nested | quiz[0].feedback.correct | Tuning on all rows, then cross-validating the tuned model, is a leak. | correct | feedback; tune on all rows then CV the tuned model leaks the choice (ESL 7.10.2) |
| l4-nested | quiz[0].feedback.generic | Not quite right. Ask which rows chose $\alpha$. | correct | feedback; tune on all rows then CV the tuned model leaks the choice (ESL 7.10.2) |
| l4-nested | quiz[0].explain.text | Once all rows have chosen $\alpha$, every later fold has already influenced the model. Put the tuning insid... | correct | explain; tune on all rows then CV the tuned model leaks the choice (ESL 7.10.2) |
| l4-nested | quiz[1].prose | A reviewer sees `KFold(5, shuffle=True, random_state=0)` used for both the inner and the outer loop and wor... | correct | inner KFold splits a different list |
| l4-nested | quiz[1].question | What does the shared seed do? | correct | inner KFold splits a different list |
| l4-nested | quiz[1].widget.options[0].text | KEY: Nothing harmful: the inner KFold shuffles each smaller training set, so its folds differ from the oute... | correct | key; inner KFold splits a different list |
| l4-nested | quiz[1].widget.options[1].text | It leaks: inner folds equal the outer folds | correct | key; inner KFold splits a different list |
| l4-nested | quiz[1].widget.options[1].why | The inner KFold splits only the outer training rows, a different, shorter list. Its folds cannot equal the ... | correct | wrong option; inner KFold splits a different list |
| l4-nested | quiz[1].widget.options[2].text | It biases the estimate low | correct | key; inner KFold splits a different list |
| l4-nested | quiz[1].widget.options[2].why | A seed fixes which random folds are used; it does not tilt the score. | correct | wrong option; inner KFold splits a different list |
| l4-nested | quiz[1].feedback.correct | Harmless, if confusing to read. | correct | feedback; inner KFold splits a different list |
| l4-nested | quiz[1].feedback.generic | Not quite right. Ask what list the inner KFold shuffles. | correct | feedback; inner KFold splits a different list |
| l4-nested | quiz[1].explain.text | The outer KFold shuffles all $n$ row numbers; the inner one shuffles the $0.8n$ rows of an outer training s... | correct | explain; inner KFold splits a different list |
| l4-nested | quiz[2].prose | A team has 40,000 loans and tunes ridge over 5 values of $\alpha$. | correct | 10 x (10 x 5 + 1) = 510; a locked test set does the job with plenty of data |
| l4-nested | quiz[2].question | What is the sensible way to report an honest score? | correct | 10 x (10 x 5 + 1) = 510; a locked test set does the job with plenty of data |
| l4-nested | quiz[2].widget.options[0].text | KEY: Lock 8,000 loans as a test set, tune by CV on the rest, score once | correct | key; 10 x (10 x 5 + 1) = 510; a locked test set does the job with plenty of data |
| l4-nested | quiz[2].widget.options[1].text | Nested CV with 10 × 10 folds | correct | key; 10 x (10 x 5 + 1) = 510; a locked test set does the job with plenty of data |
| l4-nested | quiz[2].widget.options[1].why | It works, but costs 510 fits where one locked test set does the job with plenty of data. | correct | wrong option; 10 x (10 x 5 + 1) = 510; a locked test set does the job with plenty of data |
| l4-nested | quiz[2].widget.options[2].text | The best CV score: with 40,000 loans the gap is negligible | correct | key; 10 x (10 x 5 + 1) = 510; a locked test set does the job with plenty of data |
| l4-nested | quiz[2].widget.options[2].why | The gap is small here, but the best CV score is still selected. A locked set costs little and removes the d... | correct | wrong option; 10 x (10 x 5 + 1) = 510; a locked test set does the job with plenty of data |
| l4-nested | quiz[2].feedback.correct | With plenty of data, a locked test set does nested CV’s job cheaply. | correct | feedback; 10 x (10 x 5 + 1) = 510; a locked test set does the job with plenty of data |
| l4-nested | quiz[2].feedback.generic | Not quite right. Weigh cost against how much data there is. | correct | feedback; 10 x (10 x 5 + 1) = 510; a locked test set does the job with plenty of data |
| l4-nested | quiz[2].explain.text | Eight thousand test loans give a precise score, and tuning on 32,000 loses little. Nested CV earns its cost... | correct | explain; 10 x (10 x 5 + 1) = 510; a locked test set does the job with plenty of data |
| l4-nested | quiz[3].prose | A nested run uses 10 outer folds, 10 inner folds and 20 settings, with one refit per outer fold. | correct | 10 x (10 x 20 + 1) = 2010 |
| l4-nested | quiz[3].question | How many fits does it need? | correct | 10 x (10 x 20 + 1) = 2010 |
| l4-nested | quiz[3].widget.answer | 2010 | correct | key; 10 x (10 x 20 + 1) = 2010 |
| l4-nested | quiz[3].widget.wrong[0] | norefit: 2000 | correct | slip value recomputed from its named mistake; 10 x (10 x 20 + 1) = 2010 |
| l4-nested | quiz[3].feedback.correct | $10 \times (10 \times 20 + 1) = 2010$. | correct | feedback; 10 x (10 x 20 + 1) = 2010 |
| l4-nested | quiz[3].feedback.generic | Not quite right. Use $K(K_{\text{in}}G + 1)$. | correct | feedback; 10 x (10 x 20 + 1) = 2010 |
| l4-nested | quiz[3].feedback.byKey.norefit | You left out the 10 refits, one per outer fold. | correct | feedback line read against its key; 10 x (10 x 20 + 1) = 2010 |
| l4-nested | quiz[3].explain.text | $10 \times 10 \times 20 = 2000$ inner fits, plus 10 refits. On a slow model that is the difference between ... | correct | explain; 10 x (10 x 20 + 1) = 2010 |
| l5-shuffling-lies | title | Why shuffling a time series lies | correct | matches the lesson's content |
| l5-shuffling-lies | objectives | ["See how random folds let a model peek at the future", "Measure autocorrelation and say when rows are not ... | correct | matches the lesson's content |
| l5-shuffling-lies | screens[0].prose | Fifteen days of a share's volatility, split into five folds at random, as `KFold(5, shuffle=True)` does. Ea... | correct | grid: fold 3 is days 3, 11, 14; neighbours 2, 4, 10, 12, 13, 15 |
| l5-shuffling-lies | screens[0].canvas | canvas: Test fold 3: days 3, 11 and 14 | correct | grid: fold 3 is days 3, 11, 14; neighbours 2, 4, 10, 12, 13, 15 |
| l5-shuffling-lies | screens[0].question | Tap every training day that sits right next to a test day. | correct | grid: fold 3 is days 3, 11, 14; neighbours 2, 4, 10, 12, 13, 15 |
| l5-shuffling-lies | screens[0].widget.answer | ["r1c2", "r1c4", "r1c10", "r1c12", "r1c13", "r1c15"] | correct | key; grid: fold 3 is days 3, 11, 14; neighbours 2, 4, 10, 12, 13, 15 |
| l5-shuffling-lies | screens[0].widget.wrong[0] | left-only: ['r1c2', 'r1c10', 'r1c13'] | correct | slip value recomputed from its named mistake; grid: fold 3 is days 3, 11, 14; neighbours 2, 4, 10, 12, 13, 15 |
| l5-shuffling-lies | screens[0].widget.wrong[1] | right-only: ['r1c4', 'r1c12', 'r1c15'] | correct | slip value recomputed from its named mistake; grid: fold 3 is days 3, 11, 14; neighbours 2, 4, 10, 12, 13, 15 |
| l5-shuffling-lies | screens[0].hints[0].text | Look either side of each shaded day. | correct | hint; grid: fold 3 is days 3, 11, 14; neighbours 2, 4, 10, 12, 13, 15 |
| l5-shuffling-lies | screens[0].hints[1].text | Day 3 has days 2 and 4 beside it. Both are in other folds. | correct | hint; grid: fold 3 is days 3, 11, 14; neighbours 2, 4, 10, 12, 13, 15 |
| l5-shuffling-lies | screens[0].hints[2].text | Days 2 and 4 sit by day 3. Days 10 and 12 sit by day 11, and days 13 and 15 by day 14. | correct | hint; grid: fold 3 is days 3, 11, 14; neighbours 2, 4, 10, 12, 13, 15 |
| l5-shuffling-lies | screens[0].feedback.correct | Six training days touch the test fold, two for each test day. | correct | feedback; grid: fold 3 is days 3, 11, 14; neighbours 2, 4, 10, 12, 13, 15 |
| l5-shuffling-lies | screens[0].feedback.generic | Not quite right. For each shaded day, tap the day before and the day after. | correct | feedback; grid: fold 3 is days 3, 11, 14; neighbours 2, 4, 10, 12, 13, 15 |
| l5-shuffling-lies | screens[0].feedback.byKey.left-only | You tapped only the day before each test day. The day after is in training too. | correct | feedback line read against its key; grid: fold 3 is days 3, 11, 14; neighbours 2, 4, 10, 12, 13, 15 |
| l5-shuffling-lies | screens[0].feedback.byKey.right-only | You tapped only the day after each test day. The day before is in training too. | correct | feedback line read against its key; grid: fold 3 is days 3, 11, 14; neighbours 2, 4, 10, 12, 13, 15 |
| l5-shuffling-lies | screens[0].feedback.byKey.r1c3 | Day 3 is a test day itself. Tap the training days beside it. | correct | feedback line read against its key; grid: fold 3 is days 3, 11, 14; neighbours 2, 4, 10, 12, 13, 15 |
| l5-shuffling-lies | screens[0].feedback.byKey.r1c11 | Day 11 is a test day itself. Tap the training days beside it. | correct | feedback line read against its key; grid: fold 3 is days 3, 11, 14; neighbours 2, 4, 10, 12, 13, 15 |
| l5-shuffling-lies | screens[0].feedback.byKey.r1c14 | Day 14 is a test day itself. Tap the training days beside it. | correct | feedback line read against its key; grid: fold 3 is days 3, 11, 14; neighbours 2, 4, 10, 12, 13, 15 |
| l5-shuffling-lies | screens[0].explain.text | Every test day has a training day on both sides. The model is tested on day 11 after training on days 10 an... | correct | explain; grid: fold 3 is days 3, 11, 14; neighbours 2, 4, 10, 12, 13, 15 |
| l5-shuffling-lies | screens[0].explain.canvas | canvas: figure, values read into the checks | correct | explain; grid: fold 3 is days 3, 11, 14; neighbours 2, 4, 10, 12, 13, 15 |
| l5-shuffling-lies | screens[1].prose | Slide through the five folds. Each time one fold is the test fold and the other four train the model. The c... | correct | 13 of 15 by count; 0.641 and 0.960 exactly for 1,000 days (l5.s1.shares) |
| l5-shuffling-lies | screens[1].canvas | canvas: grid figure, values read into the checks | correct | 13 of 15 by count; 0.641 and 0.960 exactly for 1,000 days (l5.s1.shares) |
| l5-shuffling-lies | screens[1].question | Over all five folds, how many of the 15 test days have a training day on both sides? | correct | 13 of 15 by count; 0.641 and 0.960 exactly for 1,000 days (l5.s1.shares) |
| l5-shuffling-lies | screens[1].widget.answer | 13 | correct | key; 13 of 15 by count; 0.641 and 0.960 exactly for 1,000 days (l5.s1.shares) |
| l5-shuffling-lies | screens[1].widget.accept | 13: every day except day 1 and day 15, which sit at the ends. | correct | key; 13 of 15 by count; 0.641 and 0.960 exactly for 1,000 days (l5.s1.shares) |
| l5-shuffling-lies | screens[1].widget.wrong[0] | all: 15 | correct | slip value recomputed from its named mistake; 13 of 15 by count; 0.641 and 0.960 exactly for 1,000 days (l5.s1.shares) |
| l5-shuffling-lies | screens[1].widget.wrong[1] | one-fold: 3 | correct | slip value recomputed from its named mistake; 13 of 15 by count; 0.641 and 0.960 exactly for 1,000 days (l5.s1.shares) |
| l5-shuffling-lies | screens[1].hints[0].text | Read the caption for each of the five folds and add the counts. | correct | hint; 13 of 15 by count; 0.641 and 0.960 exactly for 1,000 days (l5.s1.shares) |
| l5-shuffling-lies | screens[1].hints[1].text | Folds 2 and 5 hold the two end days, which have only one neighbour. | correct | hint; 13 of 15 by count; 0.641 and 0.960 exactly for 1,000 days (l5.s1.shares) |
| l5-shuffling-lies | screens[1].feedback.correct | 13 of 15. Only the two end days escape. | correct | feedback; 13 of 15 by count; 0.641 and 0.960 exactly for 1,000 days (l5.s1.shares) |
| l5-shuffling-lies | screens[1].feedback.generic | Not quite right. Add the caption's count over the five folds: 3, 2, 3, 3 and 2. | correct | feedback; 13 of 15 by count; 0.641 and 0.960 exactly for 1,000 days (l5.s1.shares) |
| l5-shuffling-lies | screens[1].feedback.byKey.all | Day 1 has no day before it and day 15 none after. Those two have one neighbour each. | correct | feedback line read against its key; 13 of 15 by count; 0.641 and 0.960 exactly for 1,000 days (l5.s1.shares) |
| l5-shuffling-lies | screens[1].feedback.byKey.one-fold | That is one fold. Add the counts for all five. | correct | feedback line read against its key; 13 of 15 by count; 0.641 and 0.960 exactly for 1,000 days (l5.s1.shares) |
| l5-shuffling-lies | screens[1].explain.text | You found 13 of 15 test days sandwiched between training days. With 1,000 days in five shuffled folds the s... | correct | explain; 13 of 15 by count; 0.641 and 0.960 exactly for 1,000 days (l5.s1.shares) |
| l5-shuffling-lies | screens[1].explain.canvas | canvas: figure, values read into the checks | correct | explain; 13 of 15 by count; 0.641 and 0.960 exactly for 1,000 days (l5.s1.shares) |
| l5-shuffling-lies | screens[2].prose | Now the full data: 1,000 days of the same share (seed 7). A 5-nearest-neighbour model predicts tomorrow's v... | correct | 3.3135 and 7.2578 reproduced (l5.s2.bars); ratio 2.19 |
| l5-shuffling-lies | screens[2].canvas | canvas: Same model, same data, two scores | correct | 3.3135 and 7.2578 reproduced (l5.s2.bars); ratio 2.19 |
| l5-shuffling-lies | screens[2].question | How many times larger is the time-ordered error than the shuffled one? Give 2 decimal places. | correct | 3.3135 and 7.2578 reproduced (l5.s2.bars); ratio 2.19 |
| l5-shuffling-lies | screens[2].widget.answer | 2.19 | correct | key; 3.3135 and 7.2578 reproduced (l5.s2.bars); ratio 2.19 |
| l5-shuffling-lies | screens[2].widget.accept | 2.19: 7.2578 / 3.3135. | correct | key; 3.3135 and 7.2578 reproduced (l5.s2.bars); ratio 2.19 |
| l5-shuffling-lies | screens[2].widget.wrong[0] | inverted: 0.46 | correct | slip value recomputed from its named mistake; 3.3135 and 7.2578 reproduced (l5.s2.bars); ratio 2.19 |
| l5-shuffling-lies | screens[2].widget.wrong[1] | difference: 3.94 | correct | slip value recomputed from its named mistake; 3.3135 and 7.2578 reproduced (l5.s2.bars); ratio 2.19 |
| l5-shuffling-lies | screens[2].hints[0].text | Divide the larger bar by the smaller. | correct | hint; 3.3135 and 7.2578 reproduced (l5.s2.bars); ratio 2.19 |
| l5-shuffling-lies | screens[2].hints[1].text | The bars read 7.26 and 3.31. | correct | hint; 3.3135 and 7.2578 reproduced (l5.s2.bars); ratio 2.19 |
| l5-shuffling-lies | screens[2].hints[2].text | 7.2578 / 3.3135 is about 2.19. | correct | hint; 3.3135 and 7.2578 reproduced (l5.s2.bars); ratio 2.19 |
| l5-shuffling-lies | screens[2].feedback.correct | The honest error is more than twice the shuffled one. | correct | feedback; 3.3135 and 7.2578 reproduced (l5.s2.bars); ratio 2.19 |
| l5-shuffling-lies | screens[2].feedback.generic | Not quite right. Divide the time-ordered error by the shuffled error. | correct | feedback; 3.3135 and 7.2578 reproduced (l5.s2.bars); ratio 2.19 |
| l5-shuffling-lies | screens[2].feedback.byKey.inverted | You divided the small bar by the large one. Put the time-ordered error on top. | correct | feedback line read against its key; 3.3135 and 7.2578 reproduced (l5.s2.bars); ratio 2.19 |
| l5-shuffling-lies | screens[2].feedback.byKey.difference | That is the difference. The question asks how many times larger. | correct | feedback line read against its key; 3.3135 and 7.2578 reproduced (l5.s2.bars); ratio 2.19 |
| l5-shuffling-lies | screens[2].explain.text | You found the shuffled score 2.19 times too kind. Information about the test days reached the model through... | correct | explain; 3.3135 and 7.2578 reproduced (l5.s2.bars); ratio 2.19 |
| l5-shuffling-lies | screens[2].explain.canvas | canvas: figure, values read into the checks | correct | explain; 3.3135 and 7.2578 reproduced (l5.s2.bars); ratio 2.19 |
| l5-shuffling-lies | screens[3].prose | Two facts about the runs. In shuffled CV, a test day's closest training row is the day before or after, 69%... | correct | 69%, median 272, 22.4 and 15.2 reproduced (l5.s3.facts); seeds 0-15 give 1.22 to 3.36, 40 fresh seeds all above 1 |
| l5-shuffling-lies | screens[3].canvas | canvas: The model finds its neighbours in feature space | correct | 69%, median 272, 22.4 and 15.2 reproduced (l5.s3.facts); seeds 0-15 give 1.22 to 3.36, 40 fresh seeds all above 1 |
| l5-shuffling-lies | screens[3].question | Why does the shuffled score look so good? | correct | 69%, median 272, 22.4 and 15.2 reproduced (l5.s3.facts); seeds 0-15 give 1.22 to 3.36, 40 fresh seeds all above 1 |
| l5-shuffling-lies | screens[3].widget.options[0].text | KEY: A test day's nearest rows are usually its neighbours in time, with almost the same volatility | correct | key; 69%, median 272, 22.4 and 15.2 reproduced (l5.s3.facts); seeds 0-15 give 1.22 to 3.36, 40 fresh seeds all above 1 |
| l5-shuffling-lies | screens[3].widget.options[1].text | The model really is more accurate on randomly chosen days | correct | key; 69%, median 272, 22.4 and 15.2 reproduced (l5.s3.facts); seeds 0-15 give 1.22 to 3.36, 40 fresh seeds all above 1 |
| l5-shuffling-lies | screens[3].widget.options[1].why | You took the score at face value. The model is the same; only the way we test it changed, and the shuffled ... | correct | wrong option; 69%, median 272, 22.4 and 15.2 reproduced (l5.s3.facts); seeds 0-15 give 1.22 to 3.36, 40 fresh seeds all above 1 |
| l5-shuffling-lies | screens[3].widget.options[2].text | Shuffling gives the model more training rows | correct | key; 69%, median 272, 22.4 and 15.2 reproduced (l5.s3.facts); seeds 0-15 give 1.22 to 3.36, 40 fresh seeds all above 1 |
| l5-shuffling-lies | screens[3].widget.options[2].why | Both runs train on 800 rows. The difference is which 800 rows, not how many. | correct | wrong option; 69%, median 272, 22.4 and 15.2 reproduced (l5.s3.facts); seeds 0-15 give 1.22 to 3.36, 40 fresh seeds all above 1 |
| l5-shuffling-lies | screens[3].widget.options[3].text | The last 200 days are bad luck, so the time-ordered score is the unfair one | correct | key; 69%, median 272, 22.4 and 15.2 reproduced (l5.s3.facts); seeds 0-15 give 1.22 to 3.36, 40 fresh seeds all above 1 |
| l5-shuffling-lies | screens[3].widget.options[3].why | You blamed the test period. Real trading always faces a new period; the shuffled test never does. Across 16... | correct | wrong option; 69%, median 272, 22.4 and 15.2 reproduced (l5.s3.facts); seeds 0-15 give 1.22 to 3.36, 40 fresh seeds all above 1 |
| l5-shuffling-lies | screens[3].hints[0].text | Which rows does a nearest-neighbour model average? | correct | hint; 69%, median 272, 22.4 and 15.2 reproduced (l5.s3.facts); seeds 0-15 give 1.22 to 3.36, 40 fresh seeds all above 1 |
| l5-shuffling-lies | screens[3].hints[1].text | It averages the 5 training rows whose features are closest. | correct | hint; 69%, median 272, 22.4 and 15.2 reproduced (l5.s3.facts); seeds 0-15 give 1.22 to 3.36, 40 fresh seeds all above 1 |
| l5-shuffling-lies | screens[3].hints[2].text | Moving averages change slowly, so the closest rows are usually yesterday and tomorrow, whose volatility is ... | correct | hint; 69%, median 272, 22.4 and 15.2 reproduced (l5.s3.facts); seeds 0-15 give 1.22 to 3.36, 40 fresh seeds all above 1 |
| l5-shuffling-lies | screens[3].feedback.correct | The model copies yesterday and tomorrow. In real time it never has tomorrow. | correct | feedback; 69%, median 272, 22.4 and 15.2 reproduced (l5.s3.facts); seeds 0-15 give 1.22 to 3.36, 40 fresh seeds all above 1 |
| l5-shuffling-lies | screens[3].feedback.generic | Not quite right. Think about which training rows sit closest to a test day in feature space. | correct | feedback; 69%, median 272, 22.4 and 15.2 reproduced (l5.s3.facts); seeds 0-15 give 1.22 to 3.36, 40 fresh seeds all above 1 |
| l5-shuffling-lies | screens[3].explain.text | A nearest-neighbour model averages the closest rows, and with smooth features those are the next-door days.... | correct | explain; 69%, median 272, 22.4 and 15.2 reproduced (l5.s3.facts); seeds 0-15 give 1.22 to 3.36, 40 fresh seeds all above 1 |
| l5-shuffling-lies | screens[4].prose | Why are neighbours so alike? Today's volatility is close to yesterday's. The **autocorrelation** at lag $k$... | correct | sample ACF (Box, Jenkins and Reinsel ch. 2); 0.95 and 0.70 reproduced |
| l5-shuffling-lies | screens[4].canvas | canvas: series figure, values read into the checks | correct | sample ACF (Box, Jenkins and Reinsel ch. 2); 0.95 and 0.70 reproduced |
| l5-shuffling-lies | screens[4].question | Complete `autocorr(x, lag)`: the sum of products of deviations `lag` days apart, over the sum of squared de... | correct | sample ACF (Box, Jenkins and Reinsel ch. 2); 0.95 and 0.70 reproduced |
| l5-shuffling-lies | screens[4].widget.starter | code starter (6 lines) | correct | starter fails (grade-all --code); sample ACF (Box, Jenkins and Reinsel ch. 2); 0.95 and 0.70 reproduced |
| l5-shuffling-lies | screens[4].widget.solution | code solution (6 lines) | correct | model solution passes every test; sample ACF (Box, Jenkins and Reinsel ch. 2); 0.95 and 0.70 reproduced |
| l5-shuffling-lies | screens[4].widget.tests | 6 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; sample ACF (Box, Jenkins and Reinsel ch. 2); 0.95 and 0.70 reproduced |
| l5-shuffling-lies | screens[4].widget.mutants | test 1: slices of unequal length raise | correct | mutants first fail at the stated test (grade-all --code); sample ACF (Box, Jenkins and Reinsel ch. 2); 0.95 and 0.70 reproduced |
| l5-shuffling-lies | screens[4].widget.how | Check runs 6 hidden tests: three tiny lists and three on `make_vol(seed)`, already defined, which returns `... | correct | key; sample ACF (Box, Jenkins and Reinsel ch. 2); 0.95 and 0.70 reproduced |
| l5-shuffling-lies | screens[4].hints[0].text | Pair each deviation with the one `lag` days later. | correct | hint; sample ACF (Box, Jenkins and Reinsel ch. 2); 0.95 and 0.70 reproduced |
| l5-shuffling-lies | screens[4].hints[1].text | `d[:-lag]` and `d[lag:]` line up day $t$ with day $t + k$. | correct | hint; sample ACF (Box, Jenkins and Reinsel ch. 2); 0.95 and 0.70 reproduced |
| l5-shuffling-lies | screens[4].hints[2].text | `return float((d[:-lag] * d[lag:]).sum() / (d * d).sum())`. | correct | hint; sample ACF (Box, Jenkins and Reinsel ch. 2); 0.95 and 0.70 reproduced |
| l5-shuffling-lies | screens[4].feedback.correct | Lag 1 gives 0.95: tomorrow's volatility is nearly today's. | correct | feedback; sample ACF (Box, Jenkins and Reinsel ch. 2); 0.95 and 0.70 reproduced |
| l5-shuffling-lies | screens[4].feedback.generic | Some tests failed. For `[1, 2, 3, 4, 5]` at lag 1 the answer is 0.4. | correct | feedback; sample ACF (Box, Jenkins and Reinsel ch. 2); 0.95 and 0.70 reproduced |
| l5-shuffling-lies | screens[4].feedback.byKey.error | Your code did not load, so no test ran. Look for a syntax slip, such as a missing bracket, colon or indent,... | correct | feedback line read against its key; sample ACF (Box, Jenkins and Reinsel ch. 2); 0.95 and 0.70 reproduced |
| l5-shuffling-lies | screens[4].feedback.byKey.test-1 | If test 1 stopped with an error, check the slices have the same length: `d[:-lag]` and `d[lag:]` each hold ... | correct | feedback line read against its key; sample ACF (Box, Jenkins and Reinsel ch. 2); 0.95 and 0.70 reproduced |
| l5-shuffling-lies | screens[4].explain.text | Your function gives 0.95 at lag 1 and 0.70 at lag 20. The series stays near its level for weeks. That is wh... | correct | explain; sample ACF (Box, Jenkins and Reinsel ch. 2); 0.95 and 0.70 reproduced |
| l5-shuffling-lies | screens[5].prose | An edge case. We rebuild the series with no stickiness at all: each day's level is a fresh draw (`phi=0.0`)... | correct | 2.56 and 2.62 reproduced (l5.s5.no-memory) |
| l5-shuffling-lies | screens[5].canvas | canvas: A series with no autocorrelation | correct | 2.56 and 2.62 reproduced (l5.s5.no-memory) |
| l5-shuffling-lies | screens[5].question | What happened to the gap between the two scores? | correct | 2.56 and 2.62 reproduced (l5.s5.no-memory) |
| l5-shuffling-lies | screens[5].widget.options[0].text | KEY: It almost vanished: neighbouring days carry no extra information, so shuffling costs little here | correct | key; 2.56 and 2.62 reproduced (l5.s5.no-memory) |
| l5-shuffling-lies | screens[5].widget.options[1].text | It grew, because shuffling always inflates a score | correct | key; 2.56 and 2.62 reproduced (l5.s5.no-memory) |
| l5-shuffling-lies | screens[5].widget.options[1].why | You assumed shuffling is always wrong. The bars are 2.56 and 2.62, nearly equal. | correct | wrong option; 2.56 and 2.62 reproduced (l5.s5.no-memory) |
| l5-shuffling-lies | screens[5].widget.options[2].text | It vanished because the model got better | correct | key; 2.56 and 2.62 reproduced (l5.s5.no-memory) |
| l5-shuffling-lies | screens[5].widget.options[2].why | The errors went down because the series is easier, not because the model improved. Compare the two bars, no... | correct | wrong option; 2.56 and 2.62 reproduced (l5.s5.no-memory) |
| l5-shuffling-lies | screens[5].widget.options[3].text | It vanished because there are fewer folds | correct | key; 2.56 and 2.62 reproduced (l5.s5.no-memory) |
| l5-shuffling-lies | screens[5].widget.options[3].why | Both runs use 5 folds. Only the series changed. | correct | wrong option; 2.56 and 2.62 reproduced (l5.s5.no-memory) |
| l5-shuffling-lies | screens[5].hints[0].text | Compare the two bars with each other. | correct | hint; 2.56 and 2.62 reproduced (l5.s5.no-memory) |
| l5-shuffling-lies | screens[5].hints[1].text | 2.56 against 2.62. | correct | hint; 2.56 and 2.62 reproduced (l5.s5.no-memory) |
| l5-shuffling-lies | screens[5].hints[2].text | With no autocorrelation, yesterday says nothing about today, so copying it gains nothing. | correct | hint; 2.56 and 2.62 reproduced (l5.s5.no-memory) |
| l5-shuffling-lies | screens[5].feedback.correct | With no memory in the series, a neighbour is no better than any other day. | correct | feedback; 2.56 and 2.62 reproduced (l5.s5.no-memory) |
| l5-shuffling-lies | screens[5].feedback.generic | Not quite right. Read the two bars: are they close or far apart? | correct | feedback; 2.56 and 2.62 reproduced (l5.s5.no-memory) |
| l5-shuffling-lies | screens[5].explain.text | You saw 2.56 against 2.62, a gap of about 2%, so here shuffling costs little. Shuffling lies when neighbour... | correct | explain; 2.56 and 2.62 reproduced (l5.s5.no-memory) |
| l5-shuffling-lies | screens[6].prose | Write the experiment yourself. `cross_val_score` returns negative MSEs for `scoring="neg_mean_squared_error... | correct | graded; seed 1 gives 3.1889 |
| l5-shuffling-lies | screens[6].canvas | canvas: Your function should return these two numbers for `make_vol(7)` with shuffle seed 0 | correct | graded; seed 1 gives 3.1889 |
| l5-shuffling-lies | screens[6].question | Complete `shuffled_vs_ordered(X, y, seed)` so it returns `(shuffled_cv_mse, ordered_test_mse)`, each rounde... | correct | graded; seed 1 gives 3.1889 |
| l5-shuffling-lies | screens[6].widget.starter | code starter (10 lines) | correct | starter fails (grade-all --code); graded; seed 1 gives 3.1889 |
| l5-shuffling-lies | screens[6].widget.solution | code solution (13 lines) | correct | model solution passes every test; graded; seed 1 gives 3.1889 |
| l5-shuffling-lies | screens[6].widget.tests | 5 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; graded; seed 1 gives 3.1889 |
| l5-shuffling-lies | screens[6].widget.mutants | test 1: a placeholder left in; test 1: ordered model fitted on all rows | correct | mutants first fail at the stated test (grade-all --code); graded; seed 1 gives 3.1889 |
| l5-shuffling-lies | screens[6].widget.how | Check runs 5 hidden tests on `make_vol(seed)`, already defined, with different seeds and shuffles. Each pai... | correct | key; graded; seed 1 gives 3.1889 |
| l5-shuffling-lies | screens[6].hints[0].text | `cross_val_score(model, X, y, cv=cv, scoring="neg_mean_squared_error")` gives five negative numbers. | correct | hint; graded; seed 1 gives 3.1889 |
| l5-shuffling-lies | screens[6].hints[1].text | Shuffled: minus their mean. Ordered: `model.fit(X[:cut], y[:cut])`, then score `X[cut:]`. | correct | hint; graded; seed 1 gives 3.1889 |
| l5-shuffling-lies | screens[6].hints[2].text | `ordered = ((model.predict(X[cut:]) - y[cut:]) ** 2).mean()`. | correct | hint; graded; seed 1 gives 3.1889 |
| l5-shuffling-lies | screens[6].feedback.correct | For seed 0 you get (3.3135, 7.2578), the bars above. | correct | feedback; graded; seed 1 gives 3.1889 |
| l5-shuffling-lies | screens[6].feedback.generic | Some tests failed. For `make_vol(7)` and seed 0 the answer is (3.3135, 7.2578). | correct | feedback; graded; seed 1 gives 3.1889 |
| l5-shuffling-lies | screens[6].feedback.byKey.error | Your code did not load, so no test ran. Look for a syntax slip, such as a missing bracket, colon or indent,... | correct | feedback line read against its key; graded; seed 1 gives 3.1889 |
| l5-shuffling-lies | screens[6].feedback.byKey.test-1 | If test 1 stopped with an error, check the `...` placeholders are all replaced. If the second number is off... | correct | feedback line read against its key; graded; seed 1 gives 3.1889 |
| l5-shuffling-lies | screens[6].explain.text | Your two numbers are the two bars. Changing the shuffle seed moves the first a little (3.1889 with seed 1) ... | correct | explain; graded; seed 1 gives 3.1889 |
| l5-shuffling-lies | screens[7].prose | A colleague says: "`KFold` does not shuffle by default, so it is fine." Without shuffling the folds are blo... | correct | blocked KFold scores 7.10 (l5.s7.blocked); folds 4 and 5 are later days |
| l5-shuffling-lies | screens[7].canvas | canvas: KFold(5) without shuffling: blocks of three days | correct | blocked KFold scores 7.10 (l5.s7.blocked); folds 4 and 5 are later days |
| l5-shuffling-lies | screens[7].question | How many training days come after the test block? | correct | blocked KFold scores 7.10 (l5.s7.blocked); folds 4 and 5 are later days |
| l5-shuffling-lies | screens[7].widget.answer | 6 | correct | key; blocked KFold scores 7.10 (l5.s7.blocked); folds 4 and 5 are later days |
| l5-shuffling-lies | screens[7].widget.accept | 6: days 10 to 15 are in folds 4 and 5, both in training. | correct | key; blocked KFold scores 7.10 (l5.s7.blocked); folds 4 and 5 are later days |
| l5-shuffling-lies | screens[7].widget.wrong[0] | none: 0 | correct | slip value recomputed from its named mistake; blocked KFold scores 7.10 (l5.s7.blocked); folds 4 and 5 are later days |
| l5-shuffling-lies | screens[7].widget.wrong[1] | before: 7 | correct | slip value recomputed from its named mistake; blocked KFold scores 7.10 (l5.s7.blocked); folds 4 and 5 are later days |
| l5-shuffling-lies | screens[7].widget.wrong[2] | all: 12 | correct | slip value recomputed from its named mistake; blocked KFold scores 7.10 (l5.s7.blocked); folds 4 and 5 are later days |
| l5-shuffling-lies | screens[7].hints[0].text | Which folds train the model when fold 3 is the test? | correct | hint; blocked KFold scores 7.10 (l5.s7.blocked); folds 4 and 5 are later days |
| l5-shuffling-lies | screens[7].hints[1].text | Folds 4 and 5 are days 10 to 15. | correct | hint; blocked KFold scores 7.10 (l5.s7.blocked); folds 4 and 5 are later days |
| l5-shuffling-lies | screens[7].hints[2].text | Count days 10 to 15: six days, all later than the test block. | correct | hint; blocked KFold scores 7.10 (l5.s7.blocked); folds 4 and 5 are later days |
| l5-shuffling-lies | screens[7].feedback.correct | Six later days train the model. Blocks are better, but fold 3 still learns from the future. | correct | feedback; blocked KFold scores 7.10 (l5.s7.blocked); folds 4 and 5 are later days |
| l5-shuffling-lies | screens[7].feedback.generic | Not quite right. Count the training days to the right of the shaded block. | correct | feedback; blocked KFold scores 7.10 (l5.s7.blocked); folds 4 and 5 are later days |
| l5-shuffling-lies | screens[7].feedback.byKey.none | You trusted the missing shuffle. The blocks are in order, but folds 4 and 5 still train the model that is t... | correct | feedback line read against its key; blocked KFold scores 7.10 (l5.s7.blocked); folds 4 and 5 are later days |
| l5-shuffling-lies | screens[7].feedback.byKey.all | 12 counts every training day. Only those after day 9 are in the test block's future. | correct | feedback line read against its key; blocked KFold scores 7.10 (l5.s7.blocked); folds 4 and 5 are later days |
| l5-shuffling-lies | screens[7].feedback.byKey.before | Day 9 is in the test block. Count days 10 to 15. | correct | feedback line read against its key; blocked KFold scores 7.10 (l5.s7.blocked); folds 4 and 5 are later days |
| l5-shuffling-lies | screens[7].explain.text | Unshuffled `KFold` on the 1,000 days scores 7.10 on average, close to the honest 7.26. Blocks leak only at ... | correct | explain; blocked KFold scores 7.10 (l5.s7.blocked); folds 4 and 5 are later days |
| l5-shuffling-lies | screens[7].explain.canvas | canvas: figure, values read into the checks | correct | explain; blocked KFold scores 7.10 (l5.s7.blocked); folds 4 and 5 are later days |
| l5-shuffling-lies | screens[8].prose | A quick audit for any split. A test day "sees the future" when some training day comes after it. | correct | audit rule; graded |
| l5-shuffling-lies | screens[8].canvas | canvas: Fold 3 of the blocked split: all 3 test days have a later training day | correct | audit rule; graded |
| l5-shuffling-lies | screens[8].question | Complete `future_in_train(train_idx, test_idx)`: the number of test days that have at least one later day i... | correct | audit rule; graded |
| l5-shuffling-lies | screens[8].widget.starter | code starter (3 lines) | correct | starter fails (grade-all --code); audit rule; graded |
| l5-shuffling-lies | screens[8].widget.solution | code solution (4 lines) | correct | model solution passes every test; audit rule; graded |
| l5-shuffling-lies | screens[8].widget.tests | 6 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; audit rule; graded |
| l5-shuffling-lies | screens[8].widget.how | Check runs 6 hidden tests: blocked, shuffled and time-ordered splits. Each count is compared exactly. Pure ... | correct | key; audit rule; graded |
| l5-shuffling-lies | screens[8].hints[0].text | Only the latest training day matters. | correct | hint; audit rule; graded |
| l5-shuffling-lies | screens[8].hints[1].text | A test day $t$ sees the future if $t$ is before `max(train_idx)`. | correct | hint; audit rule; graded |
| l5-shuffling-lies | screens[8].hints[2].text | `last = max(train_idx)`, then `return sum(1 for t in test_idx if t < last)`. | correct | hint; audit rule; graded |
| l5-shuffling-lies | screens[8].feedback.correct | An honest split returns 0 for every fold. | correct | feedback; audit rule; graded |
| l5-shuffling-lies | screens[8].feedback.generic | Some tests failed. For the blocked fold 3 the answer is 3, and for the last block 0. | correct | feedback; audit rule; graded |
| l5-shuffling-lies | screens[8].explain.text | Your audit gives 3 for the blocked fold 3 and 0 for a test block at the end. A time-ordered scheme is one w... | correct | explain; audit rule; graded |
| l5-shuffling-lies | screens[9].prose | What you found: shuffled folds treat rows as **exchangeable**, as if their order carried no information. A ... | correct | exchangeability (Bergmeir and Benitez 2012 on CV for time series; AFML ch. 7.3) |
| l5-shuffling-lies | screens[9].question | Which data set can you shuffle into folds safely? | correct | exchangeability (Bergmeir and Benitez 2012 on CV for time series; AFML ch. 7.3) |
| l5-shuffling-lies | screens[9].widget.options[0].text | KEY: A cross-section of 200 loans from one month, one row per borrower, in no meaningful order | correct | key; exchangeability (Bergmeir and Benitez 2012 on CV for time series; AFML ch. 7.3) |
| l5-shuffling-lies | screens[9].widget.options[1].text | Daily returns with $\hat\rho(k)$ near 0 at every lag | correct | key; exchangeability (Bergmeir and Benitez 2012 on CV for time series; AFML ch. 7.3) |
| l5-shuffling-lies | screens[9].widget.options[1].why | Uncorrelated returns still have clustered volatility and slow regimes, and shuffled folds still train on la... | correct | wrong option; exchangeability (Bergmeir and Benitez 2012 on CV for time series; AFML ch. 7.3) |
| l5-shuffling-lies | screens[9].widget.options[2].text | Daily volatility with $\hat\rho(1) = 0.95$ | correct | key; exchangeability (Bergmeir and Benitez 2012 on CV for time series; AFML ch. 7.3) |
| l5-shuffling-lies | screens[9].widget.options[2].why | You picked the sticky series from this lesson. Its neighbours carry the answer. | correct | wrong option; exchangeability (Bergmeir and Benitez 2012 on CV for time series; AFML ch. 7.3) |
| l5-shuffling-lies | screens[9].widget.options[3].text | Daily trading volume with $\hat\rho(1) = 0.6$ | correct | key; exchangeability (Bergmeir and Benitez 2012 on CV for time series; AFML ch. 7.3) |
| l5-shuffling-lies | screens[9].widget.options[3].why | 0.6 is far from 0. Yesterday still says a lot about today, so a neighbour in training still carries informa... | correct | wrong option; exchangeability (Bergmeir and Benitez 2012 on CV for time series; AFML ch. 7.3) |
| l5-shuffling-lies | screens[9].widget.options[4].text | Any series, as long as there are more than 1,000 rows | correct | key; exchangeability (Bergmeir and Benitez 2012 on CV for time series; AFML ch. 7.3) |
| l5-shuffling-lies | screens[9].widget.options[4].why | More rows means more neighbours to copy, not fewer. Size does not fix the order problem. | correct | wrong option; exchangeability (Bergmeir and Benitez 2012 on CV for time series; AFML ch. 7.3) |
| l5-shuffling-lies | screens[9].hints[0].text | Exchangeable rows carry no information in their order. | correct | hint; exchangeability (Bergmeir and Benitez 2012 on CV for time series; AFML ch. 7.3) |
| l5-shuffling-lies | screens[9].hints[1].text | A time series has an order even when its autocorrelation is near 0. Which option has no time order at all? | correct | hint; exchangeability (Bergmeir and Benitez 2012 on CV for time series; AFML ch. 7.3) |
| l5-shuffling-lies | screens[9].hints[2].text | Only the first option has no memory: a neighbour then tells the model nothing about the test day. | correct | hint; exchangeability (Bergmeir and Benitez 2012 on CV for time series; AFML ch. 7.3) |
| l5-shuffling-lies | screens[9].feedback.correct | One month's loans have no order, so a shuffle hides nothing in time. | correct | feedback; exchangeability (Bergmeir and Benitez 2012 on CV for time series; AFML ch. 7.3) |
| l5-shuffling-lies | screens[9].feedback.generic | Not quite right. Look for rows with no time order at all. | correct | feedback; exchangeability (Bergmeir and Benitez 2012 on CV for time series; AFML ch. 7.3) |
| l5-shuffling-lies | screens[9].explain.text | Shuffling is safe only when the rows have no order at all, like one month's loan book. Any stickiness, even... | correct | explain; exchangeability (Bergmeir and Benitez 2012 on CV for time series; AFML ch. 7.3) |
| l5-shuffling-lies | screens[10].prose | A paper predicts each month's *next 12-month* stock return, so neighbouring months share 11 months of their... | correct | overlapping 12-month labels are autocorrelated (AFML ch. 7; Hansen and Hodrick 1980) |
| l5-shuffling-lies | screens[10].question | What number should the desk ask for before believing it? | correct | overlapping 12-month labels are autocorrelated (AFML ch. 7; Hansen and Hodrick 1980) |
| l5-shuffling-lies | screens[10].widget.options[0].text | KEY: A time-ordered out-of-sample $R^2$: fit up to each date, predict the next months, score them joined | correct | key; overlapping 12-month labels are autocorrelated (AFML ch. 7; Hansen and Hodrick 1980) |
| l5-shuffling-lies | screens[10].widget.options[1].text | The same shuffled CV with 20 folds instead of 10 | correct | key; overlapping 12-month labels are autocorrelated (AFML ch. 7; Hansen and Hodrick 1980) |
| l5-shuffling-lies | screens[10].widget.options[1].why | More shuffled folds put even more neighbouring months in training. The leak gets worse, not better. | correct | wrong option; overlapping 12-month labels are autocorrelated (AFML ch. 7; Hansen and Hodrick 1980) |
| l5-shuffling-lies | screens[10].widget.options[2].text | Shuffled CV repeated with five different random seeds | correct | key; overlapping 12-month labels are autocorrelated (AFML ch. 7; Hansen and Hodrick 1980) |
| l5-shuffling-lies | screens[10].widget.options[2].why | Each seed shuffles the same way in spirit. The spread across seeds says nothing about the leak through neig... | correct | wrong option; overlapping 12-month labels are autocorrelated (AFML ch. 7; Hansen and Hodrick 1980) |
| l5-shuffling-lies | screens[10].widget.options[3].text | The in-sample $R^2$ on all 30 years | correct | key; overlapping 12-month labels are autocorrelated (AFML ch. 7; Hansen and Hodrick 1980) |
| l5-shuffling-lies | screens[10].widget.options[3].why | In-sample fit is the most optimistic number of all. It answers a different question. | correct | wrong option; overlapping 12-month labels are autocorrelated (AFML ch. 7; Hansen and Hodrick 1980) |
| l5-shuffling-lies | screens[10].hints[0].text | What does trading the model actually do with the data? | correct | hint; overlapping 12-month labels are autocorrelated (AFML ch. 7; Hansen and Hodrick 1980) |
| l5-shuffling-lies | screens[10].hints[1].text | Trading always predicts months it has not seen, after the ones it trained on. | correct | hint; overlapping 12-month labels are autocorrelated (AFML ch. 7; Hansen and Hodrick 1980) |
| l5-shuffling-lies | screens[10].hints[2].text | Ask for a time-ordered score: train on the past, test on the following months, never the reverse. | correct | hint; overlapping 12-month labels are autocorrelated (AFML ch. 7; Hansen and Hodrick 1980) |
| l5-shuffling-lies | screens[10].feedback.correct | Only a time-ordered test resembles trading. An $R^2$ of 0.9 on monthly returns would be extraordinary; expe... | correct | feedback; overlapping 12-month labels are autocorrelated (AFML ch. 7; Hansen and Hodrick 1980) |
| l5-shuffling-lies | screens[10].feedback.generic | Not quite right. Pick the test that never lets the model see months after the one it predicts. | correct | feedback; overlapping 12-month labels are autocorrelated (AFML ch. 7; Hansen and Hodrick 1980) |
| l5-shuffling-lies | screens[10].explain.text | Neighbouring months share most of their label, so the target is highly autocorrelated. Smooth features reve... | imprecise | finding 6: the model in the paper is not the learner's volatility model |
| l5-shuffling-lies | summary.ideas | ["Shuffled folds put most test days next to training days, so a model can copy its neighbours.", "An autoco... | correct | summary of the screens above |
| l5-shuffling-lies | summary.formula.name | Autocorrelation at lag $k$ | correct | summary of the screens above |
| l5-shuffling-lies | summary.formula.tex | \hat\rho(k) = \dfrac{\sum_t (x_t - \bar x)(x_{t+k} - \bar x)}{\sum_t (x_t - \bar x)^2} | correct | summary of the screens above |
| l5-shuffling-lies | summary.formula.note | Far from 0: shuffled scores lie. On any time series, keep time order. | correct | summary of the screens above |
| l5-shuffling-lies | summary.trap | Unshuffled `KFold` is in blocks, but every fold but the last still trains on later days. | correct | summary of the screens above |
| l5-shuffling-lies | quiz[0].prose | You call `train_test_split(X, y, test_size=0.2)` on 1,000 days of prices, with no other arguments. | correct | train_test_split shuffles by default (scikit-learn 1.6.1, run in script) |
| l5-shuffling-lies | quiz[0].question | Which days end up in the test set? | correct | train_test_split shuffles by default (scikit-learn 1.6.1, run in script) |
| l5-shuffling-lies | quiz[0].widget.options[0].text | KEY: 200 days scattered at random through the whole period | correct | key; train_test_split shuffles by default (scikit-learn 1.6.1, run in script) |
| l5-shuffling-lies | quiz[0].widget.options[1].text | The last 200 days | correct | key; train_test_split shuffles by default (scikit-learn 1.6.1, run in script) |
| l5-shuffling-lies | quiz[0].widget.options[1].why | You assumed it keeps order. Its default is `shuffle=True`, so the test days are scattered. | correct | wrong option; train_test_split shuffles by default (scikit-learn 1.6.1, run in script) |
| l5-shuffling-lies | quiz[0].widget.options[2].text | The first 200 days | correct | key; train_test_split shuffles by default (scikit-learn 1.6.1, run in script) |
| l5-shuffling-lies | quiz[0].widget.options[2].why | It neither keeps order nor takes the start. The default shuffles. | correct | wrong option; train_test_split shuffles by default (scikit-learn 1.6.1, run in script) |
| l5-shuffling-lies | quiz[0].widget.options[3].text | Five blocks of 40 days | correct | key; train_test_split shuffles by default (scikit-learn 1.6.1, run in script) |
| l5-shuffling-lies | quiz[0].widget.options[3].why | That is not how it splits. It draws 200 rows at random. | correct | wrong option; train_test_split shuffles by default (scikit-learn 1.6.1, run in script) |
| l5-shuffling-lies | quiz[0].feedback.correct | Scattered test days, each with its neighbours in training. Pass `shuffle=False` to keep the last 200 days a... | correct | feedback; train_test_split shuffles by default (scikit-learn 1.6.1, run in script) |
| l5-shuffling-lies | quiz[0].feedback.generic | Not quite right. Check the default of `shuffle` in `train_test_split`. | correct | feedback; train_test_split shuffles by default (scikit-learn 1.6.1, run in script) |
| l5-shuffling-lies | quiz[0].explain.text | `train_test_split` shuffles unless told `shuffle=False`. On a time series that recreates this lesson's leak... | correct | explain; train_test_split shuffles by default (scikit-learn 1.6.1, run in script) |
| l5-shuffling-lies | quiz[1].prose | The same 1,000 days, now with a 5-neighbour classifier for direction: will tomorrow's volatility be above i... | correct | 58.1, 52.5, 51.0 reproduced (l5.q-hit); 1.5 points is under half a standard error |
| l5-shuffling-lies | quiz[1].question | What is the fairest summary of the classifier? | correct | 58.1, 52.5, 51.0 reproduced (l5.q-hit); 1.5 points is under half a standard error |
| l5-shuffling-lies | quiz[1].widget.options[0].text | KEY: About 1.5 points better than always guessing "above", which may well be noise | correct | key; 58.1, 52.5, 51.0 reproduced (l5.q-hit); 1.5 points is under half a standard error |
| l5-shuffling-lies | quiz[1].widget.options[1].text | About 7 points better than a coin, as the shuffled CV says | correct | key; 58.1, 52.5, 51.0 reproduced (l5.q-hit); 1.5 points is under half a standard error |
| l5-shuffling-lies | quiz[1].widget.options[1].why | You trusted the shuffled score. It let the classifier copy neighbouring days. | correct | wrong option; 58.1, 52.5, 51.0 reproduced (l5.q-hit); 1.5 points is under half a standard error |
| l5-shuffling-lies | quiz[1].widget.options[2].text | Worse than a coin, since 52.5% is below 58.1% | correct | key; 58.1, 52.5, 51.0 reproduced (l5.q-hit); 1.5 points is under half a standard error |
| l5-shuffling-lies | quiz[1].widget.options[2].why | 52.5% is still above the 51.0% base rate. Compare with the base rate, not the shuffled score. | correct | wrong option; 58.1, 52.5, 51.0 reproduced (l5.q-hit); 1.5 points is under half a standard error |
| l5-shuffling-lies | quiz[1].widget.options[3].text | About 55.3%, the average of the two estimates | correct | key; 58.1, 52.5, 51.0 reproduced (l5.q-hit); 1.5 points is under half a standard error |
| l5-shuffling-lies | quiz[1].widget.options[3].why | Averaging an honest score with a leaky one keeps half the leak. | correct | wrong option; 58.1, 52.5, 51.0 reproduced (l5.q-hit); 1.5 points is under half a standard error |
| l5-shuffling-lies | quiz[1].feedback.correct | 52.5% against 51.0%: a small edge at best. | correct | feedback; 58.1, 52.5, 51.0 reproduced (l5.q-hit); 1.5 points is under half a standard error |
| l5-shuffling-lies | quiz[1].feedback.generic | Not quite right. Compare the honest hit rate with the base rate. | correct | feedback; 58.1, 52.5, 51.0 reproduced (l5.q-hit); 1.5 points is under half a standard error |
| l5-shuffling-lies | quiz[1].explain.text | The honest number is the time-ordered 52.5%, and the yardstick is the 51.0% you would get by always guessin... | correct | explain; 58.1, 52.5, 51.0 reproduced (l5.q-hit); 1.5 points is under half a standard error |
| l5-shuffling-lies | quiz[2].prose | On the same data a three-coefficient ridge model scores 3.21 in shuffled CV and 3.50 on the last 200 days. ... | correct | 3.21 and 3.50 reproduced (l5.q-ridge) |
| l5-shuffling-lies | quiz[2].question | Why is the ridge model's shuffled score so much less misleading? | correct | 3.21 and 3.50 reproduced (l5.q-ridge) |
| l5-shuffling-lies | quiz[2].widget.options[0].text | KEY: Ridge fits one line to all rows, so it cannot copy a test day's neighbours | correct | key; 3.21 and 3.50 reproduced (l5.q-ridge) |
| l5-shuffling-lies | quiz[2].widget.options[1].text | The ridge penalty removes autocorrelation from the data | correct | key; 3.21 and 3.50 reproduced (l5.q-ridge) |
| l5-shuffling-lies | quiz[2].widget.options[1].why | The penalty shrinks coefficients; it does nothing to the series. The data are just as sticky. | correct | wrong option; 3.21 and 3.50 reproduced (l5.q-ridge) |
| l5-shuffling-lies | quiz[2].widget.options[2].text | Ridge regression is immune to leakage | correct | key; 3.21 and 3.50 reproduced (l5.q-ridge) |
| l5-shuffling-lies | quiz[2].widget.options[2].why | Ridge can leak through features that know the answer; it just cannot memorise neighbours. Level 3 shows oth... | correct | wrong option; 3.21 and 3.50 reproduced (l5.q-ridge) |
| l5-shuffling-lies | quiz[2].widget.options[3].text | The ridge run used a luckier seed | correct | key; 3.21 and 3.50 reproduced (l5.q-ridge) |
| l5-shuffling-lies | quiz[2].widget.options[3].why | Both runs use the same data and folds. The difference is in the models. | correct | wrong option; 3.21 and 3.50 reproduced (l5.q-ridge) |
| l5-shuffling-lies | quiz[2].feedback.correct | Three coefficients cannot memorise rows. The flexible model can, so it leaks most. | correct | feedback; 3.21 and 3.50 reproduced (l5.q-ridge) |
| l5-shuffling-lies | quiz[2].feedback.generic | Not quite right. Ask what each model does with the training rows nearest a test day. | correct | feedback; 3.21 and 3.50 reproduced (l5.q-ridge) |
| l5-shuffling-lies | quiz[2].explain.text | A nearest-neighbour model reads its forecast straight off nearby rows, so it exploits leaky neighbours full... | correct | explain; 3.21 and 3.50 reproduced (l5.q-ridge) |
| l5-shuffling-lies | quiz[3].prose | Edge case. The target is still the sticky volatility series. The only feature is a fresh random number each... | correct | nearest neighbours need features that locate neighbours in time |
| l5-shuffling-lies | quiz[3].question | Can a nearest-neighbour model still copy a test day's neighbours under shuffled CV? | correct | nearest neighbours need features that locate neighbours in time |
| l5-shuffling-lies | quiz[3].widget.options[0].text | KEY: No: rows close in feature space are now random days, not neighbouring days | correct | key; nearest neighbours need features that locate neighbours in time |
| l5-shuffling-lies | quiz[3].widget.options[1].text | Yes: the target is sticky, so neighbours always leak | correct | key; nearest neighbours need features that locate neighbours in time |
| l5-shuffling-lies | quiz[3].widget.options[1].why | The model only sees the features. If they carry no trace of time, it cannot find next-door days. | correct | wrong option; nearest neighbours need features that locate neighbours in time |
| l5-shuffling-lies | quiz[3].widget.options[2].text | Only on half the folds | correct | key; nearest neighbours need features that locate neighbours in time |
| l5-shuffling-lies | quiz[3].widget.options[2].why | Folds do not matter here. The feature gives the model no way to find neighbours. | correct | wrong option; nearest neighbours need features that locate neighbours in time |
| l5-shuffling-lies | quiz[3].feedback.correct | The neighbour route needs features that change slowly in time. | correct | feedback; nearest neighbours need features that locate neighbours in time |
| l5-shuffling-lies | quiz[3].feedback.generic | Not quite right. Think about which rows look close to the model. | correct | feedback; nearest neighbours need features that locate neighbours in time |
| l5-shuffling-lies | quiz[3].explain.text | To copy tomorrow, the model must recognise tomorrow as similar. With a feature that has no lag structure it... | correct | explain; nearest neighbours need features that locate neighbours in time |
| l6-walking-forward | title | Walking forward | correct | matches the lesson's content |
| l6-walking-forward | objectives | ["Validate with expanding and rolling windows", "Read the fold boundaries `TimeSeriesSplit` makes, with `te... | correct | matches the lesson's content |
| l6-walking-forward | screens[0].prose | 1,000 days cut into six blocks. Each fold trains on blocks before its test block, never after. Slide the fo... | correct | TimeSeriesSplit(5) on 1,000 rows starts tests at 170, 336, 502, 668, 834 (l6.s1.table) |
| l6-walking-forward | screens[0].canvas | canvas: grid figure, values read into the checks | correct | TimeSeriesSplit(5) on 1,000 rows starts tests at 170, 336, 502, 668, 834 (l6.s1.table) |
| l6-walking-forward | screens[0].question | With the expanding window, how many days does fold 5 train on? | correct | TimeSeriesSplit(5) on 1,000 rows starts tests at 170, 336, 502, 668, 834 (l6.s1.table) |
| l6-walking-forward | screens[0].widget.answer | 834 | correct | key; TimeSeriesSplit(5) on 1,000 rows starts tests at 170, 336, 502, 668, 834 (l6.s1.table) |
| l6-walking-forward | screens[0].widget.accept | 834: days 0 to 833, everything before the last test block. | correct | key; TimeSeriesSplit(5) on 1,000 rows starts tests at 170, 336, 502, 668, 834 (l6.s1.table) |
| l6-walking-forward | screens[0].widget.wrong[0] | test: 166 | correct | slip value recomputed from its named mistake; TimeSeriesSplit(5) on 1,000 rows starts tests at 170, 336, 502, 668, 834 (l6.s1.table) |
| l6-walking-forward | screens[0].widget.wrong[1] | all: 1000 | correct | slip value recomputed from its named mistake; TimeSeriesSplit(5) on 1,000 rows starts tests at 170, 336, 502, 668, 834 (l6.s1.table) |
| l6-walking-forward | screens[0].widget.wrong[2] | rolling: 332 | correct | slip value recomputed from its named mistake; TimeSeriesSplit(5) on 1,000 rows starts tests at 170, 336, 502, 668, 834 (l6.s1.table) |
| l6-walking-forward | screens[0].hints[0].text | Set the fold to 5 and the window to 0, then read the caption. | correct | hint; TimeSeriesSplit(5) on 1,000 rows starts tests at 170, 336, 502, 668, 834 (l6.s1.table) |
| l6-walking-forward | screens[0].hints[1].text | Fold 5 trains on the five blocks before the last one. | correct | hint; TimeSeriesSplit(5) on 1,000 rows starts tests at 170, 336, 502, 668, 834 (l6.s1.table) |
| l6-walking-forward | screens[0].feedback.correct | 834 days: every day before the last test block. | correct | feedback; TimeSeriesSplit(5) on 1,000 rows starts tests at 170, 336, 502, 668, 834 (l6.s1.table) |
| l6-walking-forward | screens[0].feedback.generic | Not quite right. Read the caption at fold 5 with the window at 0. | correct | feedback; TimeSeriesSplit(5) on 1,000 rows starts tests at 170, 336, 502, 668, 834 (l6.s1.table) |
| l6-walking-forward | screens[0].feedback.byKey.test | 166 is the size of one test block. The question asks about training. | correct | feedback line read against its key; TimeSeriesSplit(5) on 1,000 rows starts tests at 170, 336, 502, 668, 834 (l6.s1.table) |
| l6-walking-forward | screens[0].feedback.byKey.all | The last 166 days are the test block, so they cannot train the model. | correct | feedback line read against its key; TimeSeriesSplit(5) on 1,000 rows starts tests at 170, 336, 502, 668, 834 (l6.s1.table) |
| l6-walking-forward | screens[0].feedback.byKey.rolling | 332 is the rolling window. Set the window slider to 0 for expanding. | correct | feedback line read against its key; TimeSeriesSplit(5) on 1,000 rows starts tests at 170, 336, 502, 668, 834 (l6.s1.table) |
| l6-walking-forward | screens[0].explain.text | The expanding window grows from 170 days in fold 1 to 834 in fold 5. The test block always comes after it. ... | correct | explain; TimeSeriesSplit(5) on 1,000 rows starts tests at 170, 336, 502, 668, 834 (l6.s1.table) |
| l6-walking-forward | screens[0].explain.canvas | canvas: figure, values read into the checks | correct | explain; TimeSeriesSplit(5) on 1,000 rows starts tests at 170, 336, 502, 668, 834 (l6.s1.table) |
| l6-walking-forward | screens[1].prose | `TimeSeriesSplit(n_splits=5)` on $n = 1000$ rows makes test blocks of $\lfloor n / (5 + 1) \rfloor = 166$ r... | correct | same; table reproduced |
| l6-walking-forward | screens[1].canvas | canvas: Fold 1: train 0 to 169, test 170 to 335 | correct | same; table reproduced |
| l6-walking-forward | screens[1].question | Fill in the missing boundaries. Days are numbered from 0, as Python does. | correct | same; table reproduced |
| l6-walking-forward | screens[1].widget.columns | ["Fold", "Train last day", "Test first day", "Test last day"] | correct | key; same; table reproduced |
| l6-walking-forward | screens[1].widget.rows[0] | ["1", "169", "170", "335"] | correct | key; same; table reproduced |
| l6-walking-forward | screens[1].widget.rows[1] | ["2", "335", {"edit": true, "answer": 336, "tol": {"abs": 0}}, {"edit": true, "answer": 501, "tol": {"abs":... | correct | key; same; table reproduced |
| l6-walking-forward | screens[1].widget.rows[2] | ["3", {"edit": true, "answer": 501, "tol": {"abs": 0}}, {"edit": true, "answer": 502, "tol": {"abs": 0}}, "... | correct | key; same; table reproduced |
| l6-walking-forward | screens[1].widget.rows[3] | ["4", "667", "668", "833"] | correct | key; same; table reproduced |
| l6-walking-forward | screens[1].widget.rows[4] | ["5", {"edit": true, "answer": 833, "tol": {"abs": 0}}, {"edit": true, "answer": 834, "tol": {"abs": 0}}, {... | correct | key; same; table reproduced |
| l6-walking-forward | screens[1].hints[0].text | Each test block is 166 days and starts the day after the last one ends. | correct | hint; same; table reproduced |
| l6-walking-forward | screens[1].hints[1].text | Fold 2's test starts at 170 + 166 = 336. | correct | hint; same; table reproduced |
| l6-walking-forward | screens[1].hints[2].text | Test blocks start at 170, 336, 502, 668 and 834, each ending 165 days later. Training ends the day before. | correct | hint; same; table reproduced |
| l6-walking-forward | screens[1].feedback.correct | These are exactly the folds scikit-learn makes. | correct | feedback; same; table reproduced |
| l6-walking-forward | screens[1].feedback.generic | Not quite right. Add 166 to each test start, and end training the day before. | correct | feedback; same; table reproduced |
| l6-walking-forward | screens[1].explain.text | You walked the blocks forward 166 days at a time: 170, 336, 502, 668, 834. The last test block ends on day ... | correct | explain; same; table reproduced |
| l6-walking-forward | screens[2].prose | Two arguments change the folds. `test_size=100` fixes each test block at 100 rows, so five blocks take the ... | correct | test_size and gap reproduced (l6.s2.gap) |
| l6-walking-forward | screens[2].canvas | canvas: Fold 1 of `TimeSeriesSplit(5, test_size=100, gap=5)` | correct | test_size and gap reproduced (l6.s2.gap) |
| l6-walking-forward | screens[2].question | For `TimeSeriesSplit(n_splits=5, test_size=100, gap=5)` on 1,000 rows, what is the last training day of fol... | correct | test_size and gap reproduced (l6.s2.gap) |
| l6-walking-forward | screens[2].widget.answer | 494 | correct | key; test_size and gap reproduced (l6.s2.gap) |
| l6-walking-forward | screens[2].widget.accept | 494: the test starts at 1000 − 5 × 100 = 500, and the gap removes days 495 to 499. | correct | key; test_size and gap reproduced (l6.s2.gap) |
| l6-walking-forward | screens[2].widget.wrong[0] | nogap: 499 | correct | slip value recomputed from its named mistake; test_size and gap reproduced (l6.s2.gap) |
| l6-walking-forward | screens[2].widget.wrong[1] | off: 495 | correct | slip value recomputed from its named mistake; test_size and gap reproduced (l6.s2.gap) |
| l6-walking-forward | screens[2].widget.wrong[2] | default: 164 | correct | slip value recomputed from its named mistake; test_size and gap reproduced (l6.s2.gap) |
| l6-walking-forward | screens[2].hints[0].text | Find the first test day, then step back past the gap. | correct | hint; test_size and gap reproduced (l6.s2.gap) |
| l6-walking-forward | screens[2].hints[1].text | The first test block starts at $1000 - 5 \times 100 = 500$. | correct | hint; test_size and gap reproduced (l6.s2.gap) |
| l6-walking-forward | screens[2].hints[2].text | Without the gap training ends on 499. Dropping 5 rows ends it on 494. | correct | hint; test_size and gap reproduced (l6.s2.gap) |
| l6-walking-forward | screens[2].feedback.correct | Days 495 to 499 sit in the gap, between train and test. | correct | feedback; test_size and gap reproduced (l6.s2.gap) |
| l6-walking-forward | screens[2].feedback.generic | Not quite right. The test starts at day 500; remove 5 days before it. | correct | feedback; test_size and gap reproduced (l6.s2.gap) |
| l6-walking-forward | screens[2].feedback.byKey.nogap | 499 ignores the gap. Five days before the test are dropped. | correct | feedback line read against its key; test_size and gap reproduced (l6.s2.gap) |
| l6-walking-forward | screens[2].feedback.byKey.off | 495 is the first day in the gap. Training ends one day earlier. | correct | feedback line read against its key; test_size and gap reproduced (l6.s2.gap) |
| l6-walking-forward | screens[2].feedback.byKey.default | That uses the default test size. Here `test_size=100`. | correct | feedback line read against its key; test_size and gap reproduced (l6.s2.gap) |
| l6-walking-forward | screens[2].explain.text | You stepped back from day 500 past five gap days to 494. The gap matters when labels look ahead, as the nex... | correct | explain; test_size and gap reproduced (l6.s2.gap) |
| l6-walking-forward | screens[2].explain.canvas | canvas: figure, values read into the checks | correct | explain; test_size and gap reproduced (l6.s2.gap) |
| l6-walking-forward | screens[3].prose | Write the splitter without scikit-learn. With $k$ splits and test size $s$, test blocks start at $n - ks$, ... | correct | splitter graded against TimeSeriesSplit |
| l6-walking-forward | screens[3].canvas | canvas: Fold 1 of `TimeSeriesSplit(5, test_size=100, gap=5)` | correct | splitter graded against TimeSeriesSplit |
| l6-walking-forward | screens[3].question | Complete `walk_forward_indices` so it matches `TimeSeriesSplit` exactly. | correct | splitter graded against TimeSeriesSplit |
| l6-walking-forward | screens[3].widget.starter | code starter (8 lines) | correct | starter fails (grade-all --code); splitter graded against TimeSeriesSplit |
| l6-walking-forward | screens[3].widget.solution | code solution (11 lines) | correct | model solution passes every test; splitter graded against TimeSeriesSplit |
| l6-walking-forward | screens[3].widget.tests | 6 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; splitter graded against TimeSeriesSplit |
| l6-walking-forward | screens[3].widget.mutants | test 1: fold is not a pair | correct | mutants first fail at the stated test (grade-all --code); splitter graded against TimeSeriesSplit |
| l6-walking-forward | screens[3].widget.how | Check runs 6 hidden tests. Each summarises every fold as first, last and count of the train and test rows. ... | correct | key; splitter graded against TimeSeriesSplit |
| l6-walking-forward | screens[3].hints[0].text | Loop over the test starts with `range(n - n_splits * test_size, n, test_size)`. | correct | hint; splitter graded against TimeSeriesSplit |
| l6-walking-forward | screens[3].hints[1].text | For each start, test is `range(start, start + test_size)`. | correct | hint; splitter graded against TimeSeriesSplit |
| l6-walking-forward | screens[3].hints[2].text | Train is `range(0, start - gap)`; append `(train, test)` as lists. | correct | hint; splitter graded against TimeSeriesSplit |
| l6-walking-forward | screens[3].feedback.correct | Your folds match scikit-learn's for every case. | correct | feedback; splitter graded against TimeSeriesSplit |
| l6-walking-forward | screens[3].feedback.generic | Some tests failed. For `(1000, 5)` fold 1 trains on 0 to 169 and tests on 170 to 335. | correct | feedback; splitter graded against TimeSeriesSplit |
| l6-walking-forward | screens[3].feedback.byKey.error | Your code did not load, so no test ran. Look for a syntax slip, such as a missing bracket, colon or indent,... | correct | feedback line read against its key; splitter graded against TimeSeriesSplit |
| l6-walking-forward | screens[3].feedback.byKey.test-1 | If test 1 stopped with an error, make sure every fold is a pair `(train, test)` of lists. | correct | feedback line read against its key; splitter graded against TimeSeriesSplit |
| l6-walking-forward | screens[3].explain.text | Your loop is `TimeSeriesSplit` in six lines. The first test block starts at $n - ks$, so the first training... | correct | explain; splitter graded against TimeSeriesSplit |
| l6-walking-forward | screens[4].prose | The data: a desk predicts tomorrow's volume surprise in a share from 20 signals (seed 0). Here are walk-for... | correct | bars are the fold MSEs of the first 1,000 days; 20 slopes plus an intercept |
| l6-walking-forward | screens[4].canvas | canvas: Train sizes 170, 336, 502, 668 and 834 days | correct | bars are the fold MSEs of the first 1,000 days; 20 slopes plus an intercept |
| l6-walking-forward | screens[4].question | Tap the fold whose score you trust least as a guide to the model's future. | correct | bars are the fold MSEs of the first 1,000 days; 20 slopes plus an intercept |
| l6-walking-forward | screens[4].widget.answer | ["f1"] | correct | key; bars are the fold MSEs of the first 1,000 days; 20 slopes plus an intercept |
| l6-walking-forward | screens[4].hints[0].text | Which fold had the least data to learn from? | correct | hint; bars are the fold MSEs of the first 1,000 days; 20 slopes plus an intercept |
| l6-walking-forward | screens[4].hints[1].text | Fold 1 trains on 170 days for 21 coefficients. | correct | hint; bars are the fold MSEs of the first 1,000 days; 20 slopes plus an intercept |
| l6-walking-forward | screens[4].hints[2].text | Tap fold 1. Its model is fitted on the fewest rows, so its score says least about the model you will trade. | correct | hint; bars are the fold MSEs of the first 1,000 days; 20 slopes plus an intercept |
| l6-walking-forward | screens[4].feedback.correct | Fold 1 learned 21 coefficients from 170 days. | correct | feedback; bars are the fold MSEs of the first 1,000 days; 20 slopes plus an intercept |
| l6-walking-forward | screens[4].feedback.generic | Not quite right. Look at the training sizes in the caption. | correct | feedback; bars are the fold MSEs of the first 1,000 days; 20 slopes plus an intercept |
| l6-walking-forward | screens[4].feedback.byKey.f2 | Fold 2 trains on 336 days, twice fold 1. The weakest fit is fold 1. | correct | feedback line read against its key; bars are the fold MSEs of the first 1,000 days; 20 slopes plus an intercept |
| l6-walking-forward | screens[4].feedback.byKey.f5 | Fold 5 trains on the most data, 834 days. Its fit is the most like the model you will trade. | correct | feedback line read against its key; bars are the fold MSEs of the first 1,000 days; 20 slopes plus an intercept |
| l6-walking-forward | screens[4].explain.text | Fold 1 scores 1.42 against about 0.9 to 1.1 for the others. Its model saw 170 days, so its error mostly mea... | correct | explain; bars are the fold MSEs of the first 1,000 days; 20 slopes plus an intercept |
| l6-walking-forward | screens[4].explain.canvas | canvas: figure, values read into the checks | correct | explain; bars are the fold MSEs of the first 1,000 days; 20 slopes plus an intercept |
| l6-walking-forward | screens[5].prose | A colleague walks forward one calendar year at a time and reports the mean of four yearly MSEs. The last ye... | correct | (250 + 275 + 225 + 150) / 800 = 1.125 |
| l6-walking-forward | screens[5].canvas | canvas: bars figure, values read into the checks | correct | (250 + 275 + 225 + 150) / 800 = 1.125 |
| l6-walking-forward | screens[5].question | What is the MSE of all 800 out-of-sample days taken together? | correct | (250 + 275 + 225 + 150) / 800 = 1.125 |
| l6-walking-forward | screens[5].widget.answer | 1.125 | correct | key; (250 + 275 + 225 + 150) / 800 = 1.125 |
| l6-walking-forward | screens[5].widget.accept | 1.125: $(250 \times 1.0 + 250 \times 1.1 + 250 \times 0.9 + 50 \times 3.0)/800$. | correct | key; (250 + 275 + 225 + 150) / 800 = 1.125 |
| l6-walking-forward | screens[5].widget.wrong[0] | mean: 1.5 | correct | slip value recomputed from its named mistake; (250 + 275 + 225 + 150) / 800 = 1.125 |
| l6-walking-forward | screens[5].widget.wrong[1] | drop: 1.0 | correct | slip value recomputed from its named mistake; (250 + 275 + 225 + 150) / 800 = 1.125 |
| l6-walking-forward | screens[5].hints[0].text | Turn each MSE back into a total squared error. | correct | hint; (250 + 275 + 225 + 150) / 800 = 1.125 |
| l6-walking-forward | screens[5].hints[1].text | Total squared error in a year is days times MSE. | correct | hint; (250 + 275 + 225 + 150) / 800 = 1.125 |
| l6-walking-forward | screens[5].hints[2].text | $250 + 275 + 225 + 150 = 900$, over 800 days. | correct | hint; (250 + 275 + 225 + 150) / 800 = 1.125 |
| l6-walking-forward | screens[5].feedback.correct | The joined score is 1.125, not 1.5. | correct | feedback; (250 + 275 + 225 + 150) / 800 = 1.125 |
| l6-walking-forward | screens[5].feedback.generic | Not quite right. Weight each year by its number of days. | correct | feedback; (250 + 275 + 225 + 150) / 800 = 1.125 |
| l6-walking-forward | screens[5].feedback.byKey.mean | You averaged the four MSEs. That gives the 50-day year the weight of a full year. | correct | feedback line read against its key; (250 + 275 + 225 + 150) / 800 = 1.125 |
| l6-walking-forward | screens[5].feedback.byKey.drop | You left out the last year. Its 50 days count, just with their own weight. | correct | feedback line read against its key; (250 + 275 + 225 + 150) / 800 = 1.125 |
| l6-walking-forward | screens[5].explain.text | The mean of fold scores gave 50 noisy days a quarter of the vote. Joining the out-of-sample predictions and... | correct | explain; (250 + 275 + 225 + 150) / 800 = 1.125 |
| l6-walking-forward | screens[5].explain.canvas | canvas: figure, values read into the checks | correct | explain; (250 + 275 + 225 + 150) / 800 = 1.125 |
| l6-walking-forward | screens[6].prose | Now all 1,500 days, `TimeSeriesSplit(10)`. On day 1,000 an index rule changes and half the signals flip the... | correct | fold series and joined 1.3935 / 1.7351 reproduced (l6.s6.series, l6.s6.joined) |
| l6-walking-forward | screens[6].canvas | canvas: series figure, values read into the checks | correct | fold series and joined 1.3935 / 1.7351 reproduced (l6.s6.series, l6.s6.joined) |
| l6-walking-forward | screens[6].question | Which reading of the two lines is right? | correct | fold series and joined 1.3935 / 1.7351 reproduced (l6.s6.series, l6.s6.joined) |
| l6-walking-forward | screens[6].widget.options[0].text | KEY: Before the change expanding is a little better; after it, rolling recovers within two folds while expa... | correct | key; fold series and joined 1.3935 / 1.7351 reproduced (l6.s6.series, l6.s6.joined) |
| l6-walking-forward | screens[6].widget.options[1].text | Rolling is better in every fold | correct | key; fold series and joined 1.3935 / 1.7351 reproduced (l6.s6.series, l6.s6.joined) |
| l6-walking-forward | screens[6].widget.options[1].why | Before the change expanding wins narrowly in folds 2 to 7: more data, steadier coefficients. | imprecise | finding 7: fold 7 holds the rule change; folds 2 to 6 come before it |
| l6-walking-forward | screens[6].widget.options[2].text | Expanding is better, because it uses more data | correct | key; fold series and joined 1.3935 / 1.7351 reproduced (l6.s6.series, l6.s6.joined) |
| l6-walking-forward | screens[6].widget.options[2].why | More data helps only while the past still describes the future. After day 1,000 half of it points the wrong... | correct | wrong option; fold series and joined 1.3935 / 1.7351 reproduced (l6.s6.series, l6.s6.joined) |
| l6-walking-forward | screens[6].widget.options[3].text | They are the same model, so the difference is noise | correct | key; fold series and joined 1.3935 / 1.7351 reproduced (l6.s6.series, l6.s6.joined) |
| l6-walking-forward | screens[6].widget.options[3].why | The gap after the change is about 1 to 1.4 per fold, far bigger than the small differences before it. | correct | wrong option; fold series and joined 1.3935 / 1.7351 reproduced (l6.s6.series, l6.s6.joined) |
| l6-walking-forward | screens[6].hints[0].text | Compare the lines before and after the marker. | correct | hint; fold series and joined 1.3935 / 1.7351 reproduced (l6.s6.series, l6.s6.joined) |
| l6-walking-forward | screens[6].hints[1].text | Before fold 7 the lines nearly touch. After it they part. | correct | hint; fold series and joined 1.3935 / 1.7351 reproduced (l6.s6.series, l6.s6.joined) |
| l6-walking-forward | screens[6].hints[2].text | Rolling drops the old rows within 250 days; expanding carries them for ever. | correct | hint; fold series and joined 1.3935 / 1.7351 reproduced (l6.s6.series, l6.s6.joined) |
| l6-walking-forward | screens[6].feedback.correct | Rolling adapts; expanding is steadier while nothing changes. | correct | feedback; fold series and joined 1.3935 / 1.7351 reproduced (l6.s6.series, l6.s6.joined) |
| l6-walking-forward | screens[6].feedback.generic | Not quite right. Read the lines separately before and after the change. | correct | feedback; fold series and joined 1.3935 / 1.7351 reproduced (l6.s6.series, l6.s6.joined) |
| l6-walking-forward | screens[6].explain.text | Joined over all ten folds, rolling scores 1.3935 and expanding 1.7351. Expanding is steadier but stale afte... | correct | explain; fold series and joined 1.3935 / 1.7351 reproduced (l6.s6.series, l6.s6.joined) |
| l6-walking-forward | screens[6].explain.canvas | canvas: figure, values read into the checks | correct | explain; fold series and joined 1.3935 / 1.7351 reproduced (l6.s6.series, l6.s6.joined) |
| l6-walking-forward | screens[7].prose | Each fold predicts its own test block. Laid end to end, the blocks make one out-of-sample series covering d... | correct | solution passes; mean-of-folds first fails test 6; block sizes 136 x 9 and 40 (l6.s7.test6.*) |
| l6-walking-forward | screens[7].canvas | canvas: series figure, values read into the checks | correct | solution passes; mean-of-folds first fails test 6; block sizes 136 x 9 and 40 (l6.s7.test6.*) |
| l6-walking-forward | screens[7].question | Complete `walk_forward_mse(X, y, n_splits, rolling)`: refit a ridge model in every fold, join the predictio... | correct | solution passes; mean-of-folds first fails test 6; block sizes 136 x 9 and 40 (l6.s7.test6.*) |
| l6-walking-forward | screens[7].widget.starter | code starter (14 lines) | correct | starter fails (grade-all --code); solution passes; mean-of-folds first fails test 6; block sizes 136 x 9 and 40 (l6.s7.test6.*) |
| l6-walking-forward | screens[7].widget.solution | code solution (16 lines) | correct | model solution passes every test; solution passes; mean-of-folds first fails test 6; block sizes 136 x 9 and 40 (l6.s7.test6.*) |
| l6-walking-forward | screens[7].widget.tests | 6 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; solution passes; mean-of-folds first fails test 6; block sizes 136 x 9 and 40 (l6.s7.test6.*) |
| l6-walking-forward | screens[7].widget.tests[5] | X, y = make_signals(0); TimeSeriesSplit = short_last_block(TimeSeriesSplit, 40) -> walk_forward_mse(X, y, 1... | misleading | finding 1: the test rebinds the global name TimeSeriesSplit, so a correct joined score that imports it inside the function, or builds its own folds, fails test 6 (l6.s7.test6.correct-code-with-local-import) |
| l6-walking-forward | screens[7].widget.mutants | test 1: join left as a placeholder; test 1: one fit on all rows (look-ahead); test 6: mean of fold MSEs, no... | correct | mutants first fail at the stated test (grade-all --code); solution passes; mean-of-folds first fails test 6; block sizes 136 x 9 and 40 (l6.s7.test6.*) |
| l6-walking-forward | screens[7].widget.how | Check runs 6 hidden tests on `make_signals(seed)`, already defined, which returns `(X, y)`. Each MSE is com... | correct | key; solution passes; mean-of-folds first fails test 6; block sizes 136 x 9 and 40 (l6.s7.test6.*) |
| l6-walking-forward | screens[7].hints[0].text | In the loop: fit on `X[train]`, predict `X[test]`, and keep both the predictions and `y[test]`. | correct | hint; solution passes; mean-of-folds first fails test 6; block sizes 136 x 9 and 40 (l6.s7.test6.*) |
| l6-walking-forward | screens[7].hints[1].text | `max_train_size=rolling` already makes the window roll. | correct | hint; solution passes; mean-of-folds first fails test 6; block sizes 136 x 9 and 40 (l6.s7.test6.*) |
| l6-walking-forward | screens[7].hints[2].text | After the loop, `np.concatenate` each list and take the mean squared difference. | correct | hint; solution passes; mean-of-folds first fails test 6; block sizes 136 x 9 and 40 (l6.s7.test6.*) |
| l6-walking-forward | screens[7].feedback.correct | Expanding gives 1.7351 and rolling 250 gives 1.3935. | correct | feedback; solution passes; mean-of-folds first fails test 6; block sizes 136 x 9 and 40 (l6.s7.test6.*) |
| l6-walking-forward | screens[7].feedback.generic | Some tests failed. For `make_signals(0)` with 10 splits the expanding MSE is 1.7351. | correct | feedback; solution passes; mean-of-folds first fails test 6; block sizes 136 x 9 and 40 (l6.s7.test6.*) |
| l6-walking-forward | screens[7].feedback.byKey.error | Your code did not load, so no test ran. Look for a syntax slip, such as a missing bracket, colon or indent,... | correct | feedback line read against its key; solution passes; mean-of-folds first fails test 6; block sizes 136 x 9 and 40 (l6.s7.test6.*) |
| l6-walking-forward | screens[7].feedback.byKey.test-1 | If test 1 stopped with an error, check that every `...` is replaced. If its number is off, refit on `X[trai... | correct | feedback line read against its key; solution passes; mean-of-folds first fails test 6; block sizes 136 x 9 and 40 (l6.s7.test6.*) |
| l6-walking-forward | screens[7].feedback.byKey.test-6 | Test 6 cuts the last test block to 40 days, as a calendar fold can. A mean of fold MSEs then weights that s... | misleading | finding 1: shown to correct code that does not call the starter's TimeSeriesSplit name |
| l6-walking-forward | screens[7].explain.text | Your function gives 1.7351 expanding and 1.3935 rolling, with 100 rows 1.5710 and 500 rows 1.4928. Too shor... | correct | explain; solution passes; mean-of-folds first fails test 6; block sizes 136 x 9 and 40 (l6.s7.test6.*) |
| l6-walking-forward | screens[8].prose | Put the comparison in one function. Besides the two joined scores, count the folds rolling wins outright. A... | correct | graded; brk=1500 gives [1.1057, 1.0515, 0] |
| l6-walking-forward | screens[8].canvas | canvas: series figure, values read into the checks | correct | graded; brk=1500 gives [1.1057, 1.0515, 0] |
| l6-walking-forward | screens[8].question | Complete `rolling_vs_expanding(X, y, window)`. | correct | graded; brk=1500 gives [1.1057, 1.0515, 0] |
| l6-walking-forward | screens[8].widget.starter | code starter (11 lines) | correct | starter fails (grade-all --code); graded; brk=1500 gives [1.1057, 1.0515, 0] |
| l6-walking-forward | screens[8].widget.solution | code solution (21 lines) | correct | model solution passes every test; graded; brk=1500 gives [1.1057, 1.0515, 0] |
| l6-walking-forward | screens[8].widget.tests | 5 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; graded; brk=1500 gives [1.1057, 1.0515, 0] |
| l6-walking-forward | screens[8].widget.mutants | test 1: helper returns fold means, not arrays | correct | mutants first fail at the stated test (grade-all --code); graded; brk=1500 gives [1.1057, 1.0515, 0] |
| l6-walking-forward | screens[8].widget.how | Check runs 5 hidden tests on `make_signals`, already defined (one with no rule change, `brk=1500`). Each tr... | correct | key; graded; brk=1500 gives [1.1057, 1.0515, 0] |
| l6-walking-forward | screens[8].hints[0].text | Write a helper that walks forward with a given `max_train_size` and returns each fold's squared errors. | correct | hint; graded; brk=1500 gives [1.1057, 1.0515, 0] |
| l6-walking-forward | screens[8].hints[1].text | Call it with `window` and with `None`. | correct | hint; graded; brk=1500 gives [1.1057, 1.0515, 0] |
| l6-walking-forward | screens[8].hints[2].text | Count folds where `roll[k].mean() < expd[k].mean()`; pool each list with `np.concatenate` for the MSEs. | correct | hint; graded; brk=1500 gives [1.1057, 1.0515, 0] |
| l6-walking-forward | screens[8].feedback.correct | Rolling 250 wins 3 of 10 folds and still wins overall: 1.3935 against 1.7351. | correct | feedback; graded; brk=1500 gives [1.1057, 1.0515, 0] |
| l6-walking-forward | screens[8].feedback.generic | Some tests failed. For `make_signals(0)` and a window of 250 the answer is [1.3935, 1.7351, 3]. | correct | feedback; graded; brk=1500 gives [1.1057, 1.0515, 0] |
| l6-walking-forward | screens[8].feedback.byKey.error | Your code did not load, so no test ran. Look for a syntax slip, such as a missing bracket, colon or indent,... | correct | feedback line read against its key; graded; brk=1500 gives [1.1057, 1.0515, 0] |
| l6-walking-forward | screens[8].feedback.byKey.test-1 | If test 1 stopped with an error, check the helper returns a list of arrays, one array of squared errors per... | correct | feedback line read against its key; graded; brk=1500 gives [1.1057, 1.0515, 0] |
| l6-walking-forward | screens[8].explain.text | Rolling wins only 3 folds, all after the change, yet wins the joined score because those wins are large. Wi... | correct | explain; graded; brk=1500 gives [1.1057, 1.0515, 0] |
| l6-walking-forward | screens[9].prose | What you built: fold $k$ trains only on rows before its test block $T_k$ and predicts it. The blocks join i... | correct | pooled MSE is the n_k/N weighted mean of fold MSEs (identity) |
| l6-walking-forward | screens[9].question | When does the plain mean of fold MSEs equal $\text{MSE}_{\text{wf}}$? | correct | pooled MSE is the n_k/N weighted mean of fold MSEs (identity) |
| l6-walking-forward | screens[9].widget.options[0].text | KEY: When every test block has the same number of days | correct | key; pooled MSE is the n_k/N weighted mean of fold MSEs (identity) |
| l6-walking-forward | screens[9].widget.options[1].text | Never: they always differ | correct | key; pooled MSE is the n_k/N weighted mean of fold MSEs (identity) |
| l6-walking-forward | screens[9].widget.options[1].why | With equal $n_k$ every weight $n_k / N$ is $1/K$, which is the plain mean. | correct | wrong option; pooled MSE is the n_k/N weighted mean of fold MSEs (identity) |
| l6-walking-forward | screens[9].widget.options[2].text | Only with an expanding window | correct | key; pooled MSE is the n_k/N weighted mean of fold MSEs (identity) |
| l6-walking-forward | screens[9].widget.options[2].why | The window changes the predictions, not the weights. The weights depend only on the block sizes. | correct | wrong option; pooled MSE is the n_k/N weighted mean of fold MSEs (identity) |
| l6-walking-forward | screens[9].widget.options[3].text | When there are at least 10 folds | correct | key; pooled MSE is the n_k/N weighted mean of fold MSEs (identity) |
| l6-walking-forward | screens[9].widget.options[3].why | The number of folds does not matter. Unequal block sizes still give unequal weights. | correct | wrong option; pooled MSE is the n_k/N weighted mean of fold MSEs (identity) |
| l6-walking-forward | screens[9].hints[0].text | Look at the weights $n_k / N$ on the right. | correct | hint; pooled MSE is the n_k/N weighted mean of fold MSEs (identity) |
| l6-walking-forward | screens[9].hints[1].text | The plain mean gives each fold weight $1/K$. | correct | hint; pooled MSE is the n_k/N weighted mean of fold MSEs (identity) |
| l6-walking-forward | screens[9].hints[2].text | The two agree when $n_k / N = 1/K$ for every fold, that is, equal block sizes. | correct | hint; pooled MSE is the n_k/N weighted mean of fold MSEs (identity) |
| l6-walking-forward | screens[9].feedback.correct | Equal blocks, equal weights. Otherwise score the joined series. | correct | feedback; pooled MSE is the n_k/N weighted mean of fold MSEs (identity) |
| l6-walking-forward | screens[9].feedback.generic | Not quite right. Compare the weights $n_k/N$ with $1/K$. | correct | feedback; pooled MSE is the n_k/N weighted mean of fold MSEs (identity) |
| l6-walking-forward | screens[9].explain.text | The joined score weights each fold by its share of days. `TimeSeriesSplit` makes equal blocks, so the two a... | correct | explain; pooled MSE is the n_k/N weighted mean of fold MSEs (identity) |
| l6-walking-forward | screens[10].prose | A desk refits a signal model at each month-end on an expanding window and trades the next month with it. Af... | correct | joined out-of-sample series is the track record (AFML ch. 11-12) |
| l6-walking-forward | screens[10].question | What should the model's quarterly review report? | correct | joined out-of-sample series is the track record (AFML ch. 11-12) |
| l6-walking-forward | screens[10].widget.options[0].text | KEY: The hit rate and error of all 72 blocks joined, beside the same numbers for the last 12 months | correct | key; joined out-of-sample series is the track record (AFML ch. 11-12) |
| l6-walking-forward | screens[10].widget.options[1].text | The fit of the latest model on all six years | correct | key; joined out-of-sample series is the track record (AFML ch. 11-12) |
| l6-walking-forward | screens[10].widget.options[1].why | The latest model has seen all six years. Its fit on them is in-sample and says nothing about next month. | correct | wrong option; joined out-of-sample series is the track record (AFML ch. 11-12) |
| l6-walking-forward | screens[10].widget.options[2].text | The best 12 months, to show what the model can do | correct | key; joined out-of-sample series is the track record (AFML ch. 11-12) |
| l6-walking-forward | screens[10].widget.options[2].why | Choosing the best months is selection, not measurement. Report all of them. | correct | wrong option; joined out-of-sample series is the track record (AFML ch. 11-12) |
| l6-walking-forward | screens[10].widget.options[3].text | The mean of the 72 monthly hit rates, each month weighted equally | correct | key; joined out-of-sample series is the track record (AFML ch. 11-12) |
| l6-walking-forward | screens[10].widget.options[3].why | Months have 19 to 23 trading days, so equal weights are close but not exact. Score the joined days. | correct | wrong option; joined out-of-sample series is the track record (AFML ch. 11-12) |
| l6-walking-forward | screens[10].hints[0].text | Which predictions were made before the outcomes were known? | correct | hint; joined out-of-sample series is the track record (AFML ch. 11-12) |
| l6-walking-forward | screens[10].hints[1].text | Every monthly block was predicted by a model fitted only on earlier data. | correct | hint; joined out-of-sample series is the track record (AFML ch. 11-12) |
| l6-walking-forward | screens[10].hints[2].text | Join the 72 blocks, score them once, and show the recent part too, so a change shows up. | correct | hint; joined out-of-sample series is the track record (AFML ch. 11-12) |
| l6-walking-forward | screens[10].feedback.correct | The joined out-of-sample series is the honest record; the recent slice shows if it is decaying. | correct | feedback; joined out-of-sample series is the track record (AFML ch. 11-12) |
| l6-walking-forward | screens[10].feedback.generic | Not quite right. Pick the report built only from predictions made before their outcomes. | correct | feedback; joined out-of-sample series is the track record (AFML ch. 11-12) |
| l6-walking-forward | screens[10].explain.text | Each month was predicted out of sample, so joined they form one honest track record. Showing the last 12 mo... | correct | explain; joined out-of-sample series is the track record (AFML ch. 11-12) |
| l6-walking-forward | summary.ideas | ["Walk-forward trains each fold only on days before its test block. An expanding window keeps everything; a... | correct | summary of the screens above |
| l6-walking-forward | summary.formula.name | Walk-forward error | correct | summary of the screens above |
| l6-walking-forward | summary.formula.tex | \text{MSE}_{\text{wf}} = \sum_k \frac{n_k}{N}\,\text{MSE}_k | correct | summary of the screens above |
| l6-walking-forward | summary.formula.note | Weighted by block size: the plain mean is right only for equal blocks. | correct | summary of the screens above |
| l6-walking-forward | summary.trap | Averaging fold scores gives a short fold the same weight as a long one. | correct | summary of the screens above |
| l6-walking-forward | quiz[0].prose | A notebook fits the ridge model once on the first 140 days and predicts the other 1,360. It calls this a wa... | correct | single fit gives 2.2447 (l6.q-once) |
| l6-walking-forward | quiz[0].question | What is wrong with the label? | correct | single fit gives 2.2447 (l6.q-once) |
| l6-walking-forward | quiz[0].widget.options[0].text | KEY: Walk-forward refits before each block; one fit tested on everything later is a single time split | correct | key; single fit gives 2.2447 (l6.q-once) |
| l6-walking-forward | quiz[0].widget.options[1].text | Nothing: it never trains on the future, so it is walk-forward | correct | key; single fit gives 2.2447 (l6.q-once) |
| l6-walking-forward | quiz[0].widget.options[1].why | It is honest, but it measures a model nobody would trade, one never refitted for six years. | correct | wrong option; single fit gives 2.2447 (l6.q-once) |
| l6-walking-forward | quiz[0].widget.options[2].text | It leaks future data into training | correct | key; single fit gives 2.2447 (l6.q-once) |
| l6-walking-forward | quiz[0].widget.options[2].why | No later day trains this model. The problem is the missing refits, not a leak. | correct | wrong option; single fit gives 2.2447 (l6.q-once) |
| l6-walking-forward | quiz[0].widget.options[3].text | 140 days is too few for any test | correct | key; single fit gives 2.2447 (l6.q-once) |
| l6-walking-forward | quiz[0].widget.options[3].why | Few training days explain the high error, but the label is still wrong: there is only one fit. | correct | wrong option; single fit gives 2.2447 (l6.q-once) |
| l6-walking-forward | quiz[0].feedback.correct | One fit is a time split. Walk-forward refits as time moves. | correct | feedback; single fit gives 2.2447 (l6.q-once) |
| l6-walking-forward | quiz[0].feedback.generic | Not quite right. Count how many times the model is fitted. | correct | feedback; single fit gives 2.2447 (l6.q-once) |
| l6-walking-forward | quiz[0].explain.text | A walk-forward refits on the data available at each step, as the desk would. Fitting once on 140 days and p... | correct | explain; single fit gives 2.2447 (l6.q-once) |
| l6-walking-forward | quiz[1].prose | Edge case. You want a plain time split, so you try `TimeSeriesSplit(n_splits=1)`. | correct | TimeSeriesSplit(n_splits=1) raises ValueError (l6.q-one-split) |
| l6-walking-forward | quiz[1].question | What happens? | correct | TimeSeriesSplit(n_splits=1) raises ValueError (l6.q-one-split) |
| l6-walking-forward | quiz[1].widget.options[0].text | KEY: scikit-learn raises a `ValueError`: it needs at least 2 splits, so you slice `X[:cut]` and `X[cut:]` y... | correct | key; TimeSeriesSplit(n_splits=1) raises ValueError (l6.q-one-split) |
| l6-walking-forward | quiz[1].widget.options[1].text | It trains on the first half and tests on the second | correct | key; TimeSeriesSplit(n_splits=1) raises ValueError (l6.q-one-split) |
| l6-walking-forward | quiz[1].widget.options[1].why | That is what one split would mean, but scikit-learn refuses `n_splits=1`. | correct | wrong option; TimeSeriesSplit(n_splits=1) raises ValueError (l6.q-one-split) |
| l6-walking-forward | quiz[1].widget.options[2].text | It trains on everything and tests on nothing | correct | key; TimeSeriesSplit(n_splits=1) raises ValueError (l6.q-one-split) |
| l6-walking-forward | quiz[1].widget.options[2].why | It never builds a fold with an empty test. It raises an error instead. | correct | wrong option; TimeSeriesSplit(n_splits=1) raises ValueError (l6.q-one-split) |
| l6-walking-forward | quiz[1].feedback.correct | One split is just a time split; write it as two slices. | correct | feedback; TimeSeriesSplit(n_splits=1) raises ValueError (l6.q-one-split) |
| l6-walking-forward | quiz[1].feedback.generic | Not quite right. `TimeSeriesSplit` requires `n_splits` of at least 2. | correct | feedback; TimeSeriesSplit(n_splits=1) raises ValueError (l6.q-one-split) |
| l6-walking-forward | quiz[1].explain.text | A single time split is the walk-forward with one fold, but `TimeSeriesSplit` raises `ValueError` for `n_spl... | correct | explain; TimeSeriesSplit(n_splits=1) raises ValueError (l6.q-one-split) |
| l6-walking-forward | quiz[2].prose | Edge case. You try a rolling window of 15 days on the 20-signal data. Ridge still returns predictions; the ... | correct | 15-row window gives 3.2993 (l6.q-short); 21 coefficients |
| l6-walking-forward | quiz[2].question | Why is it so bad? | correct | 15-row window gives 3.2993 (l6.q-short); 21 coefficients |
| l6-walking-forward | quiz[2].widget.options[0].text | KEY: 15 rows cannot pin down 21 coefficients, so the penalty, not the data, decides them | correct | key; 15-row window gives 3.2993 (l6.q-short); 21 coefficients |
| l6-walking-forward | quiz[2].widget.options[1].text | The window is too stale to follow the rule change | correct | key; 15-row window gives 3.2993 (l6.q-short); 21 coefficients |
| l6-walking-forward | quiz[2].widget.options[1].why | 15 days is the freshest window possible. The problem is too little data, not stale data. | correct | wrong option; 15-row window gives 3.2993 (l6.q-short); 21 coefficients |
| l6-walking-forward | quiz[2].widget.options[2].text | Ridge fails silently with a bug | correct | key; 15-row window gives 3.2993 (l6.q-short); 21 coefficients |
| l6-walking-forward | quiz[2].widget.options[2].why | There is no bug. With more coefficients than rows, many fits match the data and the penalty picks one. | correct | wrong option; 15-row window gives 3.2993 (l6.q-short); 21 coefficients |
| l6-walking-forward | quiz[2].widget.options[3].text | There is no gap between train and test | correct | key; 15-row window gives 3.2993 (l6.q-short); 21 coefficients |
| l6-walking-forward | quiz[2].widget.options[3].why | A gap is about labels that look ahead. These targets are one day ahead. | correct | wrong option; 15-row window gives 3.2993 (l6.q-short); 21 coefficients |
| l6-walking-forward | quiz[2].feedback.correct | Fewer rows than coefficients: the fit is mostly penalty. | correct | feedback; 15-row window gives 3.2993 (l6.q-short); 21 coefficients |
| l6-walking-forward | quiz[2].feedback.generic | Not quite right. Compare 15 rows with 20 signals plus an intercept. | correct | feedback; 15-row window gives 3.2993 (l6.q-short); 21 coefficients |
| l6-walking-forward | quiz[2].explain.text | Plain least squares has no unique answer with 15 rows and 21 coefficients. Ridge gives one, chosen largely ... | correct | explain; 15-row window gives 3.2993 (l6.q-short); 21 coefficients |
| l6-walking-forward | quiz[3].prose | Your label is the 20-day forward return, and you walk forward with test blocks of 5 days and no gap. | correct | label overlap needs a gap (Lopez de Prado, AFML ch. 7 (purging, embargo)) |
| l6-walking-forward | quiz[3].question | What goes wrong? | correct | label overlap needs a gap (Lopez de Prado, AFML ch. 7 (purging, embargo)) |
| l6-walking-forward | quiz[3].widget.options[0].text | KEY: The last training rows' labels run 19 days into the test block and beyond, so training sees test outcomes | correct | key; label overlap needs a gap (Lopez de Prado, AFML ch. 7 (purging, embargo)) |
| l6-walking-forward | quiz[3].widget.options[1].text | Nothing: 5-day blocks just give more folds | correct | key; label overlap needs a gap (Lopez de Prado, AFML ch. 7 (purging, embargo)) |
| l6-walking-forward | quiz[3].widget.options[1].why | More folds are fine. But each training row's label covers the next 20 days, which reach the test days. | correct | wrong option; label overlap needs a gap (Lopez de Prado, AFML ch. 7 (purging, embargo)) |
| l6-walking-forward | quiz[3].widget.options[2].text | Only that each block is too short to score | correct | key; label overlap needs a gap (Lopez de Prado, AFML ch. 7 (purging, embargo)) |
| l6-walking-forward | quiz[3].widget.options[2].why | Short blocks are noisy, but the larger problem is the overlap between labels and test days. | correct | wrong option; label overlap needs a gap (Lopez de Prado, AFML ch. 7 (purging, embargo)) |
| l6-walking-forward | quiz[3].feedback.correct | Labels that look ahead 20 days reach into a 5-day test block. Purging fixes it. | correct | feedback; label overlap needs a gap (Lopez de Prado, AFML ch. 7 (purging, embargo)) |
| l6-walking-forward | quiz[3].feedback.generic | Not quite right. Ask which days the label of the last training row uses. | correct | feedback; label overlap needs a gap (Lopez de Prado, AFML ch. 7 (purging, embargo)) |
| l6-walking-forward | quiz[3].explain.text | A label of 20 days ahead on the last training day uses returns from the whole test block. The next lesson r... | correct | explain; label overlap needs a gap (Lopez de Prado, AFML ch. 7 (purging, embargo)) |
| l7-purging | title | Purging and embargo | correct | matches the lesson's content |
| l7-purging | objectives | ["Purge training labels that overlap the test period and add an embargo", "Build a forward label with the r... | correct | matches the lesson's content |
| l7-purging | screens[0].prose | Each row is a day $t$, and its label is the return over the next five days, $t + 1$ to $t + 5$. Rows 7 to 1... | correct | brute-force overlap gives rows 3 to 6 (l7.s0.key); h - 1 rows |
| l7-purging | screens[0].canvas | canvas: Dots: the day each row is made. Bars: the five days its label uses. Shaded: days 8 to 15, used by t... | correct | brute-force overlap gives rows 3 to 6 (l7.s0.key); h - 1 rows |
| l7-purging | screens[0].question | Tap every training row whose label uses a day the test labels also use. | correct | brute-force overlap gives rows 3 to 6 (l7.s0.key); h - 1 rows |
| l7-purging | screens[0].widget.answer | ["t3", "t4", "t5", "t6"] | correct | key; brute-force overlap gives rows 3 to 6 (l7.s0.key); h - 1 rows |
| l7-purging | screens[0].widget.wrong[0] | with-2: ['t2', 't3', 't4', 't5', 't6'] | correct | slip value recomputed from its named mistake; brute-force overlap gives rows 3 to 6 (l7.s0.key); h - 1 rows |
| l7-purging | screens[0].widget.wrong[1] | last-only: ['t6'] | correct | slip value recomputed from its named mistake; brute-force overlap gives rows 3 to 6 (l7.s0.key); h - 1 rows |
| l7-purging | screens[0].hints[0].text | Follow each training row's bar to the right. | correct | hint; brute-force overlap gives rows 3 to 6 (l7.s0.key); h - 1 rows |
| l7-purging | screens[0].hints[1].text | A bar that reaches the shaded days shares them with a test label. | correct | hint; brute-force overlap gives rows 3 to 6 (l7.s0.key); h - 1 rows |
| l7-purging | screens[0].hints[2].text | Row 6 uses days 7 to 11, row 3 uses days 4 to 8. Row 2 stops at day 7, just short of the shading. | correct | hint; brute-force overlap gives rows 3 to 6 (l7.s0.key); h - 1 rows |
| l7-purging | screens[0].feedback.correct | Rows 3 to 6: four rows, one fewer than the horizon of five. | correct | feedback; brute-force overlap gives rows 3 to 6 (l7.s0.key); h - 1 rows |
| l7-purging | screens[0].feedback.generic | Not quite right. Tap the training rows whose bar reaches day 8 or later. | correct | feedback; brute-force overlap gives rows 3 to 6 (l7.s0.key); h - 1 rows |
| l7-purging | screens[0].feedback.byKey.with-2 | Row 2 uses days 3 to 7. The test labels start at day 8, so row 2 is clean. | correct | feedback line read against its key; brute-force overlap gives rows 3 to 6 (l7.s0.key); h - 1 rows |
| l7-purging | screens[0].feedback.byKey.last-only | Row 6 is not alone. Rows 3, 4 and 5 also reach day 8 or later. | correct | feedback line read against its key; brute-force overlap gives rows 3 to 6 (l7.s0.key); h - 1 rows |
| l7-purging | screens[0].feedback.byKey.t1 | Row 1 uses days 2 to 6, well before the test labels. | correct | feedback line read against its key; brute-force overlap gives rows 3 to 6 (l7.s0.key); h - 1 rows |
| l7-purging | screens[0].feedback.byKey.t2 | Row 2 uses days 3 to 7. The test labels start at day 8, so row 2 is clean. | correct | feedback line read against its key; brute-force overlap gives rows 3 to 6 (l7.s0.key); h - 1 rows |
| l7-purging | screens[0].explain.text | Rows 3 to 6 were trained on returns that the test rows are asked to predict. With a label of $h$ days, $h -... | correct | explain; brute-force overlap gives rows 3 to 6 (l7.s0.key); h - 1 rows |
| l7-purging | screens[0].explain.canvas | canvas: figure, values read into the checks | correct | explain; brute-force overlap gives rows 3 to 6 (l7.s0.key); h - 1 rows |
| l7-purging | screens[1].prose | Same picture, longer label. A desk predicts the return over the next 20 trading days. | correct | h - 1 = 19 (l7.purge-rule) |
| l7-purging | screens[1].canvas | canvas: The same picture with 5-day bars; a 20-day label reaches 19 rows back. | correct | h - 1 = 19 (l7.purge-rule) |
| l7-purging | screens[1].question | How many training rows just before each test block have a label that overlaps the test labels? | correct | h - 1 = 19 (l7.purge-rule) |
| l7-purging | screens[1].widget.answer | 19 | correct | key; h - 1 = 19 (l7.purge-rule) |
| l7-purging | screens[1].widget.accept | 19, which is $h - 1$ for $h = 20$. | correct | key; h - 1 = 19 (l7.purge-rule) |
| l7-purging | screens[1].widget.wrong[0] | h: 20 | correct | slip value recomputed from its named mistake; h - 1 = 19 (l7.purge-rule) |
| l7-purging | screens[1].widget.wrong[1] | four: 4 | correct | slip value recomputed from its named mistake; h - 1 = 19 (l7.purge-rule) |
| l7-purging | screens[1].hints[0].text | With five days you found four rows. | correct | hint; h - 1 = 19 (l7.purge-rule) |
| l7-purging | screens[1].hints[1].text | The row just before the block shares $h - 1$ days with the first test label. | correct | hint; h - 1 = 19 (l7.purge-rule) |
| l7-purging | screens[1].hints[2].text | The count is always $h - 1$: here $20 - 1 = 19$. | correct | hint; h - 1 = 19 (l7.purge-rule) |
| l7-purging | screens[1].feedback.correct | 19 rows, $h - 1$. | correct | feedback; h - 1 = 19 (l7.purge-rule) |
| l7-purging | screens[1].feedback.generic | Not quite right. Count as you did for five days: one fewer than the horizon. | correct | feedback; h - 1 = 19 (l7.purge-rule) |
| l7-purging | screens[1].feedback.byKey.h | Row $s - 20$ uses days $s - 19$ to $s$; the test labels start at $s + 1$. So 19 rows overlap, not 20. | correct | feedback line read against its key; h - 1 = 19 (l7.purge-rule) |
| l7-purging | screens[1].feedback.byKey.four | Four was for a five-day label. This label is 20 days. | correct | feedback line read against its key; h - 1 = 19 (l7.purge-rule) |
| l7-purging | screens[1].explain.text | The row just before the block shares 19 days with the first test label. Each earlier row shares one day few... | correct | explain; h - 1 = 19 (l7.purge-rule) |
| l7-purging | screens[2].prose | In $k$-fold with blocks, training rows also come *after* the test block. Test rows 4 to 7 use days 5 to 12.... | correct | rows 8 to 11 overlap (l7.s2.key); embargo (Lopez de Prado, AFML ch. 7 (purging, embargo).4.2) |
| l7-purging | screens[2].canvas | canvas: Test rows 4 to 7 (gold); their labels use days 5 to 12, shaded | correct | rows 8 to 11 overlap (l7.s2.key); embargo (Lopez de Prado, AFML ch. 7 (purging, embargo).4.2) |
| l7-purging | screens[2].question | Tap every training row after the block whose label overlaps the test labels. | correct | rows 8 to 11 overlap (l7.s2.key); embargo (Lopez de Prado, AFML ch. 7 (purging, embargo).4.2) |
| l7-purging | screens[2].widget.answer | ["t8", "t9", "t10", "t11"] | correct | key; rows 8 to 11 overlap (l7.s2.key); embargo (Lopez de Prado, AFML ch. 7 (purging, embargo).4.2) |
| l7-purging | screens[2].widget.wrong[0] | all-after: ['t8', 't9', 't10', 't11', 't12'] | correct | slip value recomputed from its named mistake; rows 8 to 11 overlap (l7.s2.key); embargo (Lopez de Prado, AFML ch. 7 (purging, embargo).4.2) |
| l7-purging | screens[2].hints[0].text | Which bars start inside the shading? | correct | hint; rows 8 to 11 overlap (l7.s2.key); embargo (Lopez de Prado, AFML ch. 7 (purging, embargo).4.2) |
| l7-purging | screens[2].hints[1].text | Row 8 uses days 9 to 13, and day 12 is the last shaded day. | correct | hint; rows 8 to 11 overlap (l7.s2.key); embargo (Lopez de Prado, AFML ch. 7 (purging, embargo).4.2) |
| l7-purging | screens[2].hints[2].text | Rows 8 to 11 start on or before day 12. Row 12 starts at day 13. | correct | hint; rows 8 to 11 overlap (l7.s2.key); embargo (Lopez de Prado, AFML ch. 7 (purging, embargo).4.2) |
| l7-purging | screens[2].feedback.correct | Four more rows, $h - 1$ again, on the other side. | correct | feedback; rows 8 to 11 overlap (l7.s2.key); embargo (Lopez de Prado, AFML ch. 7 (purging, embargo).4.2) |
| l7-purging | screens[2].feedback.generic | Not quite right. Tap the rows after the block whose bar starts on day 12 or earlier. | correct | feedback; rows 8 to 11 overlap (l7.s2.key); embargo (Lopez de Prado, AFML ch. 7 (purging, embargo).4.2) |
| l7-purging | screens[2].feedback.byKey.all-after | Row 12 uses days 13 to 17, all after the shading. It overlaps nothing. | correct | feedback line read against its key; rows 8 to 11 overlap (l7.s2.key); embargo (Lopez de Prado, AFML ch. 7 (purging, embargo).4.2) |
| l7-purging | screens[2].explain.text | Rows 8 to 11 share days with test row 7's label, so they are purged too. Rows after the block have a second... | correct | explain; rows 8 to 11 overlap (l7.s2.key); embargo (Lopez de Prado, AFML ch. 7 (purging, embargo).4.2) |
| l7-purging | screens[2].explain.canvas | canvas: figure, values read into the checks | correct | explain; rows 8 to 11 overlap (l7.s2.key); embargo (Lopez de Prado, AFML ch. 7 (purging, embargo).4.2) |
| l7-purging | screens[3].prose | First build the label correctly. The return over days $t + 1$ to $t + h$ is $p_{t+h}/p_t - 1$. The last $h$... | correct | forward label p[t+h]/p[t] - 1; graded |
| l7-purging | screens[3].canvas | canvas: Dots: the day each row is made. Bars: the five days its label uses. Shaded: days 8 to 15, used by t... | correct | forward label p[t+h]/p[t] - 1; graded |
| l7-purging | screens[3].question | Complete `forward_label(prices, h)`. | correct | forward label p[t+h]/p[t] - 1; graded |
| l7-purging | screens[3].widget.starter | code starter (7 lines) | correct | starter fails (grade-all --code); forward label p[t+h]/p[t] - 1; graded |
| l7-purging | screens[3].widget.solution | code solution (9 lines) | correct | model solution passes every test; forward label p[t+h]/p[t] - 1; graded |
| l7-purging | screens[3].widget.tests | 6 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; forward label p[t+h]/p[t] - 1; graded |
| l7-purging | screens[3].widget.mutants | test 1: slices of unequal length raise | correct | mutants first fail at the stated test (grade-all --code); forward label p[t+h]/p[t] - 1; graded |
| l7-purging | screens[3].widget.how | Check runs 6 hidden tests. Values are compared with math.isclose after rounding to 6 places, and the NaN ta... | correct | key; forward label p[t+h]/p[t] - 1; graded |
| l7-purging | screens[3].hints[0].text | Start from an array of NaN as long as the prices. | correct | hint; forward label p[t+h]/p[t] - 1; graded |
| l7-purging | screens[3].hints[1].text | Fill positions `0` to `n - h - 1` with `p[h:] / p[:-h] - 1`. | correct | hint; forward label p[t+h]/p[t] - 1; graded |
| l7-purging | screens[3].hints[2].text | `out = np.full(len(p), np.nan)`, then `out[:-h] = p[h:] / p[:-h] - 1`. | correct | hint; forward label p[t+h]/p[t] - 1; graded |
| l7-purging | screens[3].feedback.correct | Row $t$ holds the return from $t$ to $t + h$; the last $h$ rows are NaN. | correct | feedback; forward label p[t+h]/p[t] - 1; graded |
| l7-purging | screens[3].feedback.generic | Some tests failed. For prices `[100, 101, 103, 102, 105, 104]` and $h = 2$ the first label is $103/100 - 1 ... | correct | feedback; forward label p[t+h]/p[t] - 1; graded |
| l7-purging | screens[3].feedback.byKey.error | Your code did not load, so no test ran. Look for a syntax slip, such as a missing bracket, colon or indent,... | correct | feedback line read against its key; forward label p[t+h]/p[t] - 1; graded |
| l7-purging | screens[3].feedback.byKey.test-1 | If test 1 stopped with an error, check the two slices have the same length: `p[h:]` and `p[:-h]` each hold ... | correct | feedback line read against its key; forward label p[t+h]/p[t] - 1; graded |
| l7-purging | screens[3].explain.text | Your label for day 0 with $h = 2$ is $103/100 - 1 = 0.03$, using days 1 and 2 only. A label built backwards... | correct | explain; forward label p[t+h]/p[t] - 1; graded |
| l7-purging | screens[4].prose | Now the purge. Take a test block of rows `test_start` to `test_end - 1`. Drop $h - 1$ rows before it, the b... | correct | purged_train_idx equals brute force on five cases (l7.purge-rule) |
| l7-purging | screens[4].canvas | canvas: Test rows 4 to 7 (gold); their labels use days 5 to 12, shaded | correct | purged_train_idx equals brute force on five cases (l7.purge-rule) |
| l7-purging | screens[4].question | Complete `purged_train_idx(n, test_start, test_end, h, embargo)`. | correct | purged_train_idx equals brute force on five cases (l7.purge-rule) |
| l7-purging | screens[4].widget.starter | code starter (6 lines) | correct | starter fails (grade-all --code); purged_train_idx equals brute force on five cases (l7.purge-rule) |
| l7-purging | screens[4].widget.solution | code solution (8 lines) | correct | model solution passes every test; purged_train_idx equals brute force on five cases (l7.purge-rule) |
| l7-purging | screens[4].widget.tests | 7 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; purged_train_idx equals brute force on five cases (l7.purge-rule) |
| l7-purging | screens[4].widget.how | Check runs 7 hidden tests. They include blocks at the start and end of the data, and an embargo longer than... | correct | key; purged_train_idx equals brute force on five cases (l7.purge-rule) |
| l7-purging | screens[4].hints[0].text | Work out the first and last row you drop. | correct | hint; purged_train_idx equals brute force on five cases (l7.purge-rule) |
| l7-purging | screens[4].hints[1].text | Drop from `test_start - (h - 1)` up to, not including, `test_end + (h - 1) + embargo`. | correct | hint; purged_train_idx equals brute force on five cases (l7.purge-rule) |
| l7-purging | screens[4].hints[2].text | Clip those two ends to `0` and `n`, then keep `range(0, lo)` and `range(hi, n)`. | correct | hint; purged_train_idx equals brute force on five cases (l7.purge-rule) |
| l7-purging | screens[4].feedback.correct | Rows 4 to 15 go for the block 8 to 11 with $h = 5$. | correct | feedback; purged_train_idx equals brute force on five cases (l7.purge-rule) |
| l7-purging | screens[4].feedback.generic | Some tests failed. For `(20, 8, 12, 5, 0)` the answer is `[0, 1, 2, 3, 16, 17, 18, 19]`. | correct | feedback; purged_train_idx equals brute force on five cases (l7.purge-rule) |
| l7-purging | screens[4].explain.text | With $h = 5$ and no embargo, the block 8 to 11 removes rows 4 to 7 and 12 to 15. With $h = 1$ nothing extra... | correct | explain; purged_train_idx equals brute force on five cases (l7.purge-rule) |
| l7-purging | screens[5].prose | How much does it matter? The volatility share from the last lesson (seed 7), now with a 5-day label: next w... | correct | 5.8928, 7.0351, 7.0581 reproduced (l7.s5.bars) |
| l7-purging | screens[5].canvas | canvas: Same model and folds; only the training rows differ | correct | 5.8928, 7.0351, 7.0581 reproduced (l7.s5.bars) |
| l7-purging | screens[5].question | By what percentage does purging raise the error? Give one decimal place. | correct | 5.8928, 7.0351, 7.0581 reproduced (l7.s5.bars) |
| l7-purging | screens[5].widget.answer | 0.194 | correct | key; 5.8928, 7.0351, 7.0581 reproduced (l7.s5.bars) |
| l7-purging | screens[5].widget.accept | 19.4%: 7.0351 / 5.8928 − 1. | correct | key; 5.8928, 7.0351, 7.0581 reproduced (l7.s5.bars) |
| l7-purging | screens[5].widget.wrong[0] | down: 0.162 | correct | slip value recomputed from its named mistake; 5.8928, 7.0351, 7.0581 reproduced (l7.s5.bars) |
| l7-purging | screens[5].hints[0].text | Divide the purged error by the unpurged one. | correct | hint; 5.8928, 7.0351, 7.0581 reproduced (l7.s5.bars) |
| l7-purging | screens[5].hints[1].text | 7.0351 / 5.8928. | correct | hint; 5.8928, 7.0351, 7.0581 reproduced (l7.s5.bars) |
| l7-purging | screens[5].hints[2].text | The ratio is about 1.194, a rise of 19.4%. | correct | hint; 5.8928, 7.0351, 7.0581 reproduced (l7.s5.bars) |
| l7-purging | screens[5].feedback.correct | Purging raised the error by about 19%. | correct | feedback; 5.8928, 7.0351, 7.0581 reproduced (l7.s5.bars) |
| l7-purging | screens[5].feedback.generic | Not quite right. Compute the purged MSE over the unpurged MSE, minus 1. | correct | feedback; 5.8928, 7.0351, 7.0581 reproduced (l7.s5.bars) |
| l7-purging | screens[5].feedback.byKey.down | You divided by the purged error. The rise is measured from the unpurged score. | correct | feedback line read against its key; 5.8928, 7.0351, 7.0581 reproduced (l7.s5.bars) |
| l7-purging | screens[5].explain.text | Purging alone gives 7.0581; the embargo of 5 moves it to 7.0351, a change of under 1%. Each month loses 8 o... | correct | explain; 5.8928, 7.0351, 7.0581 reproduced (l7.s5.bars) |
| l7-purging | screens[5].explain.canvas | canvas: figure, values read into the checks | correct | explain; 5.8928, 7.0351, 7.0581 reproduced (l7.s5.bars) |
| l7-purging | screens[6].prose | A colleague is told to purge the monthly blocks of 20 rows, with $h = 5$. She drops the last 4 rows of ever... | correct | purging removes training rows, not test rows (Lopez de Prado, AFML ch. 7 (purging, embargo).4.1) |
| l7-purging | screens[6].canvas | canvas: Dots: the day each row is made. Bars: the five days its label uses. Shaded: days 8 to 15, used by t... | correct | purging removes training rows, not test rows (Lopez de Prado, AFML ch. 7 (purging, embargo).4.1) |
| l7-purging | screens[6].question | Does her change remove the leak from the training rows before each block? | correct | purging removes training rows, not test rows (Lopez de Prado, AFML ch. 7 (purging, embargo).4.1) |
| l7-purging | screens[6].widget.options[0].text | KEY: No: the 4 training rows before each block still train the model, and their labels still use test days | correct | key; purging removes training rows, not test rows (Lopez de Prado, AFML ch. 7 (purging, embargo).4.1) |
| l7-purging | screens[6].widget.options[1].text | Yes: the overlap is gone once the long labels are out of the test block | correct | key; purging removes training rows, not test rows (Lopez de Prado, AFML ch. 7 (purging, embargo).4.1) |
| l7-purging | screens[6].widget.options[1].why | Trimming the test block removes overlap on its far side only. The 4 training rows before the block still us... | correct | wrong option; purging removes training rows, not test rows (Lopez de Prado, AFML ch. 7 (purging, embargo).4.1) |
| l7-purging | screens[6].widget.options[2].text | Half of it: she should have dropped 2 rows, not 4 | correct | key; purging removes training rows, not test rows (Lopez de Prado, AFML ch. 7 (purging, embargo).4.1) |
| l7-purging | screens[6].widget.options[2].why | The number is not the problem. Purging removes training rows, not test rows. | correct | wrong option; purging removes training rows, not test rows (Lopez de Prado, AFML ch. 7 (purging, embargo).4.1) |
| l7-purging | screens[6].widget.options[3].text | It makes no difference either way, since the model is the same | correct | key; purging removes training rows, not test rows (Lopez de Prado, AFML ch. 7 (purging, embargo).4.1) |
| l7-purging | screens[6].widget.options[3].why | The model is the same, but what it was trained on decides what it can copy. The 4 rows before each block st... | correct | wrong option; purging removes training rows, not test rows (Lopez de Prado, AFML ch. 7 (purging, embargo).4.1) |
| l7-purging | screens[6].hints[0].text | Which rows did she change: training or test? | correct | hint; purging removes training rows, not test rows (Lopez de Prado, AFML ch. 7 (purging, embargo).4.1) |
| l7-purging | screens[6].hints[1].text | The leaky rows are the training rows 3 to 6. | correct | hint; purging removes training rows, not test rows (Lopez de Prado, AFML ch. 7 (purging, embargo).4.1) |
| l7-purging | screens[6].hints[2].text | Shrinking the test block leaves those 4 rows in training, still using test days. Rows 3 to 6 show it in the... | correct | hint; purging removes training rows, not test rows (Lopez de Prado, AFML ch. 7 (purging, embargo).4.1) |
| l7-purging | screens[6].feedback.correct | Purging removes **training** rows. Trimming the test block only throws away test data. | correct | feedback; purging removes training rows, not test rows (Lopez de Prado, AFML ch. 7 (purging, embargo).4.1) |
| l7-purging | screens[6].feedback.generic | Not quite right. Find the rows whose labels overlap the test labels, then ask if she removed them. | correct | feedback; purging removes training rows, not test rows (Lopez de Prado, AFML ch. 7 (purging, embargo).4.1) |
| l7-purging | screens[6].feedback.byKey.yes | You trimmed the test block, as she did. The overlap lives in the training rows before it, which are untouched. | correct | feedback line read against its key; purging removes training rows, not test rows (Lopez de Prado, AFML ch. 7 (purging, embargo).4.1) |
| l7-purging | screens[6].explain.text | Her test blocks are shorter. The rows before each block still train on returns from inside it, as rows 3 to... | correct | explain; purging removes training rows, not test rows (Lopez de Prado, AFML ch. 7 (purging, embargo).4.1) |
| l7-purging | screens[6].explain.canvas | canvas: figure, values read into the checks | correct | explain; purging removes training rows, not test rows (Lopez de Prado, AFML ch. 7 (purging, embargo).4.1) |
| l7-purging | screens[7].prose | Two edge cases. With $h = 1$ each label is tomorrow alone. With embargo 30 and monthly blocks of 20 rows, t... | correct | h = 1 purges nothing; embargo sizing, see finding |
| l7-purging | screens[7].canvas | canvas: Next-day label, $h = 1$, no embargo | correct | h = 1 purges nothing; embargo sizing, see finding |
| l7-purging | screens[7].question | Which statement is right? | correct | h = 1 purges nothing; embargo sizing, see finding |
| l7-purging | screens[7].widget.options[0].text | KEY: With $h = 1$ the purge removes nothing; a 30-row embargo is allowed but costs 30 training rows per block | correct | key; h = 1 purges nothing; embargo sizing, see finding |
| l7-purging | screens[7].widget.options[1].text | With $h = 1$ one row must still be purged | correct | key; h = 1 purges nothing; embargo sizing, see finding |
| l7-purging | screens[7].widget.options[1].why | Row $s - 1$ uses day $s$ alone, and the first test label starts at $s + 1$. No overlap, so $h - 1 = 0$ rows... | correct | wrong option; h = 1 purges nothing; embargo sizing, see finding |
| l7-purging | screens[7].widget.options[2].text | An embargo longer than the test block is an error | correct | key; h = 1 purges nothing; embargo sizing, see finding |
| l7-purging | screens[7].widget.options[2].why | It is legal; it just throws away training data. A full embargo covers how far the features look back, whate... | correct | wrong option; h = 1 purges nothing; embargo sizing, see finding |
| l7-purging | screens[7].widget.options[3].text | Both cases need no change to ordinary k-fold | correct | key; h = 1 purges nothing; embargo sizing, see finding |
| l7-purging | screens[7].widget.options[3].why | The 30-row embargo does change training: 30 more rows go after every block. | correct | wrong option; h = 1 purges nothing; embargo sizing, see finding |
| l7-purging | screens[7].hints[0].text | Count $h - 1$ for $h = 1$. | correct | hint; h = 1 purges nothing; embargo sizing, see finding |
| l7-purging | screens[7].hints[1].text | Zero rows overlap with a one-day label. | correct | hint; h = 1 purges nothing; embargo sizing, see finding |
| l7-purging | screens[7].hints[2].text | The embargo simply removes more rows; nothing forbids it being long. | correct | hint; h = 1 purges nothing; embargo sizing, see finding |
| l7-purging | screens[7].feedback.correct | Zero purge for a one-day label; a long embargo is legal and costly. | correct | feedback; h = 1 purges nothing; embargo sizing, see finding |
| l7-purging | screens[7].feedback.generic | Not quite right. Work out $h - 1$, then ask what a long embargo removes. | correct | feedback; h = 1 purges nothing; embargo sizing, see finding |
| l7-purging | screens[7].explain.text | With $h = 1$ the two scores are identical, 4.9685. An embargo is a choice about features: a full one covers... | imprecise | finding 3: by the lesson's own purged_train_idx the embargo is added after the h - 1 purged rows; the purge alone clears the 5-day average and a full embargo is 59 - (h - 1) |
| l7-purging | screens[8].prose | Put it together. Blocked k-fold on the monthly blocks, once with every other block in training and once pur... | correct | graded; h = 20 gives 10.3097 and 14.467, +40% (l7.s8.h20) |
| l7-purging | screens[8].canvas | canvas: Your function should return these two numbers for $h = 5$, embargo 5 | correct | graded; h = 20 gives 10.3097 and 14.467, +40% (l7.s8.h20) |
| l7-purging | screens[8].question | Complete `purged_cv_mse(X, y, n_splits, h, embargo)` so it returns `(naive_mse, purged_mse)`. | correct | graded; h = 20 gives 10.3097 and 14.467, +40% (l7.s8.h20) |
| l7-purging | screens[8].widget.starter | code starter (19 lines) | correct | starter fails (grade-all --code); graded; h = 20 gives 10.3097 and 14.467, +40% (l7.s8.h20) |
| l7-purging | screens[8].widget.solution | code solution (24 lines) | correct | model solution passes every test; graded; h = 20 gives 10.3097 and 14.467, +40% (l7.s8.h20) |
| l7-purging | screens[8].widget.tests | 5 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; graded; h = 20 gives 10.3097 and 14.467, +40% (l7.s8.h20) |
| l7-purging | screens[8].widget.mutants | test 1: helper called without n raises; test 1: purged model fitted on unpurged rows | correct | mutants first fail at the stated test (grade-all --code); graded; h = 20 gives 10.3097 and 14.467, +40% (l7.s8.h20) |
| l7-purging | screens[8].widget.how | Check runs 5 hidden tests on `make_vol(seed, h=...)`, already defined, which returns features and the $h$-d... | correct | key; graded; h = 20 gives 10.3097 and 14.467, +40% (l7.s8.h20) |
| l7-purging | screens[8].hints[0].text | In each fold fit twice: on `train`, and on `purged_train_idx(n, s, e, h, embargo)`. | correct | hint; graded; h = 20 gives 10.3097 and 14.467, +40% (l7.s8.h20) |
| l7-purging | screens[8].hints[1].text | Store each model's predictions for rows `s` to `e - 1` in `naive` and `purged`. | correct | hint; graded; h = 20 gives 10.3097 and 14.467, +40% (l7.s8.h20) |
| l7-purging | screens[8].hints[2].text | After the loop, return the MSE of each array against `y`, rounded to 4 places. | correct | hint; graded; h = 20 gives 10.3097 and 14.467, +40% (l7.s8.h20) |
| l7-purging | screens[8].feedback.correct | (5.8928, 7.0351) for $h = 5$; for $h = 20$ the gap widens to (10.3097, 14.467). | correct | feedback; graded; h = 20 gives 10.3097 and 14.467, +40% (l7.s8.h20) |
| l7-purging | screens[8].feedback.generic | Some tests failed. For `make_vol(7, h=5)`, 50 blocks and embargo 5 the answer is (5.8928, 7.0351). | correct | feedback; graded; h = 20 gives 10.3097 and 14.467, +40% (l7.s8.h20) |
| l7-purging | screens[8].feedback.byKey.error | Your code did not load, so no test ran. Look for a syntax slip, such as a missing bracket, colon or indent,... | correct | feedback line read against its key; graded; h = 20 gives 10.3097 and 14.467, +40% (l7.s8.h20) |
| l7-purging | screens[8].feedback.byKey.test-1 | If test 1 stopped with an error, call `purged_train_idx(n, s, e, h, embargo)` and index rows with the list ... | correct | feedback line read against its key; graded; h = 20 gives 10.3097 and 14.467, +40% (l7.s8.h20) |
| l7-purging | screens[8].explain.text | With $h = 20$ the unpurged error is 10.31 and the purged 14.47, about 40% higher. Nineteen leaky rows a sid... | correct | explain; graded; h = 20 gives 10.3097 and 14.467, +40% (l7.s8.h20) |
| l7-purging | screens[9].prose | The rule you coded is from López de Prado's *Advances in Financial Machine Learning*. The folds are blocks ... | correct | Lopez de Prado, AFML ch. 7 (purging, embargo); TimeSeriesSplit(gap=h-1) reproduced (l7.s9.gap) |
| l7-purging | screens[9].question | Walk-forward with a 10-day label and moving-average features that look back 5 days. Which `gap` is the smal... | correct | Lopez de Prado, AFML ch. 7 (purging, embargo); TimeSeriesSplit(gap=h-1) reproduced (l7.s9.gap) |
| l7-purging | screens[9].widget.options[0].text | KEY: `gap=9` | correct | key; Lopez de Prado, AFML ch. 7 (purging, embargo); TimeSeriesSplit(gap=h-1) reproduced (l7.s9.gap) |
| l7-purging | screens[9].widget.options[1].text | `gap=10` | correct | key; Lopez de Prado, AFML ch. 7 (purging, embargo); TimeSeriesSplit(gap=h-1) reproduced (l7.s9.gap) |
| l7-purging | screens[9].widget.options[1].why | Row $s - 10$ uses days $s - 9$ to $s$, and the first test label starts at $s + 1$. It is clean, so 9 rows a... | correct | wrong option; Lopez de Prado, AFML ch. 7 (purging, embargo); TimeSeriesSplit(gap=h-1) reproduced (l7.s9.gap) |
| l7-purging | screens[9].widget.options[2].text | `gap=5` | correct | key; Lopez de Prado, AFML ch. 7 (purging, embargo); TimeSeriesSplit(gap=h-1) reproduced (l7.s9.gap) |
| l7-purging | screens[9].widget.options[2].why | Five matches the features, but the overlap comes from the 10-day labels: $h - 1 = 9$ rows. | correct | wrong option; Lopez de Prado, AFML ch. 7 (purging, embargo); TimeSeriesSplit(gap=h-1) reproduced (l7.s9.gap) |
| l7-purging | screens[9].widget.options[3].text | `gap=0`, since walk-forward never trains on the future | correct | key; Lopez de Prado, AFML ch. 7 (purging, embargo); TimeSeriesSplit(gap=h-1) reproduced (l7.s9.gap) |
| l7-purging | screens[9].widget.options[3].why | The training rows are earlier, but their labels are not. The last 9 use test days. | correct | wrong option; Lopez de Prado, AFML ch. 7 (purging, embargo); TimeSeriesSplit(gap=h-1) reproduced (l7.s9.gap) |
| l7-purging | screens[9].hints[0].text | In walk-forward, which side of the block has training rows? | correct | hint; Lopez de Prado, AFML ch. 7 (purging, embargo); TimeSeriesSplit(gap=h-1) reproduced (l7.s9.gap) |
| l7-purging | screens[9].hints[1].text | Only the rows before the block; their labels look ahead $h$ days. | correct | hint; Lopez de Prado, AFML ch. 7 (purging, embargo); TimeSeriesSplit(gap=h-1) reproduced (l7.s9.gap) |
| l7-purging | screens[9].hints[2].text | The gap must cover $h - 1 = 9$ rows. Features looking back do not matter here, as training rows after the b... | correct | hint; Lopez de Prado, AFML ch. 7 (purging, embargo); TimeSeriesSplit(gap=h-1) reproduced (l7.s9.gap) |
| l7-purging | screens[9].feedback.correct | `gap=h - 1`: nine rows. The embargo only matters when training rows come after the block. | correct | feedback; Lopez de Prado, AFML ch. 7 (purging, embargo); TimeSeriesSplit(gap=h-1) reproduced (l7.s9.gap) |
| l7-purging | screens[9].feedback.generic | Not quite right. Count $h - 1$ for a 10-day label. | correct | feedback; Lopez de Prado, AFML ch. 7 (purging, embargo); TimeSeriesSplit(gap=h-1) reproduced (l7.s9.gap) |
| l7-purging | screens[9].explain.text | In walk-forward every training row is before the block, so only the label overlap matters, and `gap=9` remo... | correct | explain; Lopez de Prado, AFML ch. 7 (purging, embargo); TimeSeriesSplit(gap=h-1) reproduced (l7.s9.gap) |
| l7-purging | screens[10].prose | A research template walks forward monthly with `TimeSeriesSplit(n_splits=60, test_size=21)` on a 20-day for... | correct | gap=19 for a 20-day label |
| l7-purging | screens[10].question | What is the one-line fix in the template? | correct | gap=19 for a 20-day label |
| l7-purging | screens[10].widget.options[0].text | KEY: `TimeSeriesSplit(n_splits=60, test_size=21, gap=19)` | correct | key; gap=19 for a 20-day label |
| l7-purging | screens[10].widget.options[1].text | `KFold(n_splits=60, shuffle=True)` | correct | key; gap=19 for a 20-day label |
| l7-purging | screens[10].widget.options[1].why | That brings back the leak from two lessons ago and many more. Keep the time order and add a gap. | correct | wrong option; gap=19 for a 20-day label |
| l7-purging | screens[10].widget.options[2].text | Drop the first 19 rows of each test month | correct | key; gap=19 for a 20-day label |
| l7-purging | screens[10].widget.options[2].why | That trims test data and leaves the 19 leaky rows in training, the trap from earlier. | correct | wrong option; gap=19 for a 20-day label |
| l7-purging | screens[10].widget.options[3].text | Use a 1-day label instead | correct | key; gap=19 for a 20-day label |
| l7-purging | screens[10].widget.options[3].why | That avoids the overlap by changing the question. The desk trades 20-day holds, so the label should stay. | correct | wrong option; gap=19 for a 20-day label |
| l7-purging | screens[10].hints[0].text | Which rows leak, and on which side of the test month? | correct | hint; gap=19 for a 20-day label |
| l7-purging | screens[10].hints[1].text | The 19 training rows just before each test month. | correct | hint; gap=19 for a 20-day label |
| l7-purging | screens[10].hints[2].text | `gap=19` drops exactly those rows: $h - 1$ for $h = 20$. | correct | hint; gap=19 for a 20-day label |
| l7-purging | screens[10].feedback.correct | `gap=19` is the purge for walk-forward. Expect the 56% to fall. | correct | feedback; gap=19 for a 20-day label |
| l7-purging | screens[10].feedback.generic | Not quite right. Remove the 19 training rows before each test month and keep everything else. | correct | feedback; gap=19 for a 20-day label |
| l7-purging | screens[10].explain.text | On our volatility data the same change for a 20-day label raised the error from 10.31 to 14.47. A hit rate ... | correct | explain; gap=19 for a 20-day label |
| l7-purging | summary.ideas | ["A label over days $t + 1$ to $t + h$ overlaps test labels for $h - 1$ training rows each side of a test b... | correct | summary of the screens above |
| l7-purging | summary.formula.name | Purged training set | correct | summary of the screens above |
| l7-purging | summary.formula.tex | \{\, i < s - (h - 1) \,\} \cup \{\, i \ge e + (h - 1) + b \,\} | correct | summary of the screens above |
| l7-purging | summary.formula.note | Test rows $s$ to $e - 1$, horizon $h$, embargo $b$. | correct | summary of the screens above |
| l7-purging | summary.trap | Purging means removing training rows, not trimming the test block. | correct | summary of the screens above |
| l7-purging | quiz[0].prose | On the same 5-day volatility data a three-coefficient ridge model scores 3.3600 without purging and 3.3755 ... | correct | ridge 3.3600 / 3.3755 reproduced (l7.q-ridge) |
| l7-purging | quiz[0].question | What should you conclude? | correct | ridge 3.3600 / 3.3755 reproduced (l7.q-ridge) |
| l7-purging | quiz[0].widget.options[0].text | KEY: Ridge cannot copy neighbours, so the leak barely moves it; purge anyway, as it costs almost nothing | correct | key; ridge 3.3600 / 3.3755 reproduced (l7.q-ridge) |
| l7-purging | quiz[0].widget.options[1].text | Purging is unnecessary in general | correct | key; ridge 3.3600 / 3.3755 reproduced (l7.q-ridge) |
| l7-purging | quiz[0].widget.options[1].why | It was unnecessary for this model. The 5-neighbour model moved 19.4%; you cannot know in advance which kind... | correct | wrong option; ridge 3.3600 / 3.3755 reproduced (l7.q-ridge) |
| l7-purging | quiz[0].widget.options[2].text | Purging makes models worse, so avoid it | correct | key; ridge 3.3600 / 3.3755 reproduced (l7.q-ridge) |
| l7-purging | quiz[0].widget.options[2].why | The purged score is higher because it is honest. A lower score from leaked rows is not better. | correct | wrong option; ridge 3.3600 / 3.3755 reproduced (l7.q-ridge) |
| l7-purging | quiz[0].widget.options[3].text | The two numbers show the purge was coded wrongly | correct | key; ridge 3.3600 / 3.3755 reproduced (l7.q-ridge) |
| l7-purging | quiz[0].widget.options[3].why | The code is right. A model that fits one line through all rows simply gains little from a few leaky ones. | correct | wrong option; ridge 3.3600 / 3.3755 reproduced (l7.q-ridge) |
| l7-purging | quiz[0].feedback.correct | Small leak for a rigid model, large for a flexible one. Purge both. | correct | feedback; ridge 3.3600 / 3.3755 reproduced (l7.q-ridge) |
| l7-purging | quiz[0].feedback.generic | Not quite right. Ask how a three-coefficient model could use eight leaky rows. | correct | feedback; ridge 3.3600 / 3.3755 reproduced (l7.q-ridge) |
| l7-purging | quiz[0].explain.text | A purge removes a few rows, so a rigid model hardly changes. A flexible model that reads answers off nearby... | correct | explain; ridge 3.3600 / 3.3755 reproduced (l7.q-ridge) |
| l7-purging | quiz[1].prose | Blocked k-fold. Each row's features include a 60-day moving average over days $t - 59$ to $t$. | correct | rows e to e+58: 59 (l7.q-embargo) |
| l7-purging | quiz[1].question | How many training rows just after a test block have a feature window that includes a test day? | correct | rows e to e+58: 59 (l7.q-embargo) |
| l7-purging | quiz[1].widget.answer | 59 | correct | key; rows e to e+58: 59 (l7.q-embargo) |
| l7-purging | quiz[1].widget.accept | 59: rows $e$ to $e + 58$ have windows reaching back to day $e - 1$ or earlier. | correct | key; rows e to e+58: 59 (l7.q-embargo) |
| l7-purging | quiz[1].widget.wrong[0] | sixty: 60 | correct | slip value recomputed from its named mistake; rows e to e+58: 59 (l7.q-embargo) |
| l7-purging | quiz[1].widget.wrong[1] | zero: 0 | correct | slip value recomputed from its named mistake; rows e to e+58: 59 (l7.q-embargo) |
| l7-purging | quiz[1].feedback.correct | 59 rows, so an embargo of 0 leaves them in. | correct | feedback; rows e to e+58: 59 (l7.q-embargo) |
| l7-purging | quiz[1].feedback.generic | Not quite right. Find the last row whose window still reaches day $e - 1$. | correct | feedback; rows e to e+58: 59 (l7.q-embargo) |
| l7-purging | quiz[1].feedback.byKey.sixty | Row $e + 59$ looks back to day $e$, which is after the block. The last affected row is $e + 58$. | correct | feedback line read against its key; rows e to e+58: 59 (l7.q-embargo) |
| l7-purging | quiz[1].feedback.byKey.zero | You assumed rows after the block are clean. Their moving averages include test days. | correct | feedback line read against its key; rows e to e+58: 59 (l7.q-embargo) |
| l7-purging | quiz[1].explain.text | Row $i$ looks back to $i - 59$, which is a test day while $i \le e + 58$. Those 59 rows have features built... | correct | explain; rows e to e+58: 59 (l7.q-embargo) |
| l7-purging | quiz[2].prose | You build `y = forward_label(prices, 5)` on 1,000 days and the features `X` on the same days. | correct | forward labels are missing at the end |
| l7-purging | quiz[2].question | Which rows can you train on? | correct | forward labels are missing at the end |
| l7-purging | quiz[2].widget.options[0].text | KEY: Rows 0 to 994; rows 995 to 999 have no label yet | correct | key; forward labels are missing at the end |
| l7-purging | quiz[2].widget.options[1].text | Rows 5 to 999; the first 5 rows have no label | correct | key; forward labels are missing at the end |
| l7-purging | quiz[2].widget.options[1].why | You lined the label up backwards. A forward label is missing at the end, where the future has not happened. | correct | wrong option; forward labels are missing at the end |
| l7-purging | quiz[2].widget.options[2].text | All 1,000 rows, filling the missing labels with 0 | correct | key; forward labels are missing at the end |
| l7-purging | quiz[2].widget.options[2].why | A filled 0 is a made-up return. Drop the rows instead. | correct | wrong option; forward labels are missing at the end |
| l7-purging | quiz[2].feedback.correct | The NaN tail goes; the first 995 rows are usable. | correct | feedback; forward labels are missing at the end |
| l7-purging | quiz[2].feedback.generic | Not quite right. Ask which days have five more days after them. | correct | feedback; forward labels are missing at the end |
| l7-purging | quiz[2].explain.text | Day 999 has no future prices, so its 5-day label does not exist. The last five rows are NaN and are dropped... | correct | explain; forward labels are missing at the end |
| l7-purging | quiz[3].prose | Your label is the next day's return, $h = 1$, and you walk forward with `gap=0`. | correct | h - 1 = 0 |
| l7-purging | quiz[3].question | Is a purge needed? | correct | h - 1 = 0 |
| l7-purging | quiz[3].widget.options[0].text | KEY: No: the last training row's label is day $s$, and the first test label is day $s + 1$ | correct | key; h - 1 = 0 |
| l7-purging | quiz[3].widget.options[1].text | Yes, one row | correct | key; h - 1 = 0 |
| l7-purging | quiz[3].widget.options[1].why | With $h = 1$, $h - 1 = 0$ rows overlap. Day $s$ is not part of any test label. | correct | wrong option; h - 1 = 0 |
| l7-purging | quiz[3].widget.options[2].text | Yes, always purge 5 rows to be safe | correct | key; h - 1 = 0 |
| l7-purging | quiz[3].widget.options[2].why | Purging more than needed only wastes data. Size the purge by the horizon. | correct | wrong option; h - 1 = 0 |
| l7-purging | quiz[3].feedback.correct | One-day labels do not overlap. | correct | feedback; h - 1 = 0 |
| l7-purging | quiz[3].feedback.generic | Not quite right. Compare the last training label's day with the first test label's day. | correct | feedback; h - 1 = 0 |
| l7-purging | quiz[3].explain.text | Row $s - 1$ is labelled with day $s$ alone, and the test labels start at day $s + 1$. Nothing is shared, so... | correct | explain; h - 1 = 0 |
| l8-regime-shift | title | When the past stops working | correct | matches the lesson's content |
| l8-regime-shift | objectives | ["Spot a regime change in fold-by-fold results", "Tell a break from the noise in one fold's score", "Decide... | correct | matches the lesson's content |
| l8-regime-shift | screens[0].prose | A daily signal and the next day's return, 1,500 days (seed 6). A logistic regression calls each day up or d... | correct | fold hit rates and base 0.506 reproduced (l8.s0.bars) |
| l8-regime-shift | screens[0].canvas | canvas: Hit rate in each 250-day test block | correct | fold hit rates and base 0.506 reproduced (l8.s0.bars) |
| l8-regime-shift | screens[0].question | Tap the fold where the model breaks: the first one below the base rate. | correct | fold hit rates and base 0.506 reproduced (l8.s0.bars) |
| l8-regime-shift | screens[0].widget.answer | ["f4"] | correct | key; fold hit rates and base 0.506 reproduced (l8.s0.bars) |
| l8-regime-shift | screens[0].hints[0].text | Compare each bar with the dashed line. | correct | hint; fold hit rates and base 0.506 reproduced (l8.s0.bars) |
| l8-regime-shift | screens[0].hints[1].text | Folds 1 to 3 are well above the line. | correct | hint; fold hit rates and base 0.506 reproduced (l8.s0.bars) |
| l8-regime-shift | screens[0].hints[2].text | Fold 4 is the first bar under the base rate. | correct | hint; fold hit rates and base 0.506 reproduced (l8.s0.bars) |
| l8-regime-shift | screens[0].feedback.correct | Fold 4, days 1,000 to 1,249, is where it breaks. | correct | feedback; fold hit rates and base 0.506 reproduced (l8.s0.bars) |
| l8-regime-shift | screens[0].feedback.generic | Not quite right. Find the first bar below the dashed line. | correct | feedback; fold hit rates and base 0.506 reproduced (l8.s0.bars) |
| l8-regime-shift | screens[0].feedback.byKey.f5 | Fold 5 is below the line too, but fold 4 came first. | correct | feedback line read against its key; fold hit rates and base 0.506 reproduced (l8.s0.bars) |
| l8-regime-shift | screens[0].feedback.byKey.f3 | Fold 3 is above the base rate at 0.564. The drop comes one fold later. | correct | feedback line read against its key; fold hit rates and base 0.506 reproduced (l8.s0.bars) |
| l8-regime-shift | screens[0].explain.text | Folds 1 to 3 hit about 56 to 62%, then fold 4 drops to 45.2% and fold 5 to 42.4%. Something changed around ... | correct | explain; fold hit rates and base 0.506 reproduced (l8.s0.bars) |
| l8-regime-shift | screens[0].explain.canvas | canvas: figure, values read into the checks | correct | explain; fold hit rates and base 0.506 reproduced (l8.s0.bars) |
| l8-regime-shift | screens[1].prose | The research note reports one number for the walk-forward: the mean of the five fold hit rates. | correct | means 0.5312, 0.5933, 0.4380 (l8.s1.means) |
| l8-regime-shift | screens[1].canvas | canvas: The same five folds | correct | means 0.5312, 0.5933, 0.4380 (l8.s1.means) |
| l8-regime-shift | screens[1].question | Fill in the means. Use 4 decimal places. | correct | means 0.5312, 0.5933, 0.4380 (l8.s1.means) |
| l8-regime-shift | screens[1].widget.columns | ["Folds", "Mean hit rate"] | correct | key; means 0.5312, 0.5933, 0.4380 (l8.s1.means) |
| l8-regime-shift | screens[1].widget.rows[0] | ["All five", {"edit": true, "answer": 0.5312, "tol": {"abs": 0.0006}}] | correct | key; means 0.5312, 0.5933, 0.4380 (l8.s1.means) |
| l8-regime-shift | screens[1].widget.rows[1] | ["1 to 3", {"edit": true, "answer": 0.5933, "tol": {"abs": 0.0006}}] | correct | key; means 0.5312, 0.5933, 0.4380 (l8.s1.means) |
| l8-regime-shift | screens[1].widget.rows[2] | ["4 and 5", {"edit": true, "answer": 0.438, "tol": {"abs": 0.0006}}] | correct | key; means 0.5312, 0.5933, 0.4380 (l8.s1.means) |
| l8-regime-shift | screens[1].hints[0].text | Add the bars and divide by how many there are. | correct | hint; means 0.5312, 0.5933, 0.4380 (l8.s1.means) |
| l8-regime-shift | screens[1].hints[1].text | All five add to 2.656. | correct | hint; means 0.5312, 0.5933, 0.4380 (l8.s1.means) |
| l8-regime-shift | screens[1].hints[2].text | 2.656 / 5 = 0.5312; folds 1 to 3 give 0.5933; folds 4 and 5 give 0.4380. | correct | hint; means 0.5312, 0.5933, 0.4380 (l8.s1.means) |
| l8-regime-shift | screens[1].feedback.correct | The headline 53.1% sits above the base rate, while the last two folds sit at 43.8%. | correct | feedback; means 0.5312, 0.5933, 0.4380 (l8.s1.means) |
| l8-regime-shift | screens[1].feedback.generic | Not quite right. Average the five bar heights, then the first three and the last two. | correct | feedback; means 0.5312, 0.5933, 0.4380 (l8.s1.means) |
| l8-regime-shift | screens[1].explain.text | The mean of 0.5312 beats the base rate of 0.506, so the note says the signal works. The last 500 days say i... | correct | explain; means 0.5312, 0.5933, 0.4380 (l8.s1.means) |
| l8-regime-shift | screens[1].explain.canvas | canvas: figure, values read into the checks | correct | explain; means 0.5312, 0.5933, 0.4380 (l8.s1.means) |
| l8-regime-shift | screens[2].prose | Could one low fold be bad luck? A hit rate over $n$ days with true rate near $\tfrac12$ has standard error ... | correct | binomial SE sqrt(0.25/250) = 0.0316; z = -1.7, -2.6 (l8.s2.se) |
| l8-regime-shift | screens[2].canvas | canvas: How far below the line is fold 4, in standard errors? | correct | binomial SE sqrt(0.25/250) = 0.0316; z = -1.7, -2.6 (l8.s2.se) |
| l8-regime-shift | screens[2].question | What is the standard error of one fold's hit rate? Use $p = 0.5$ and give 4 decimal places. | correct | binomial SE sqrt(0.25/250) = 0.0316; z = -1.7, -2.6 (l8.s2.se) |
| l8-regime-shift | screens[2].widget.answer | 0.0316 | correct | key; binomial SE sqrt(0.25/250) = 0.0316; z = -1.7, -2.6 (l8.s2.se) |
| l8-regime-shift | screens[2].widget.accept | 0.0316: $\sqrt{0.25 / 250}$. | correct | key; binomial SE sqrt(0.25/250) = 0.0316; z = -1.7, -2.6 (l8.s2.se) |
| l8-regime-shift | screens[2].widget.wrong[0] | var: 0.001 | correct | slip value recomputed from its named mistake; binomial SE sqrt(0.25/250) = 0.0316; z = -1.7, -2.6 (l8.s2.se) |
| l8-regime-shift | screens[2].widget.wrong[1] | n1500: 0.0129 | correct | slip value recomputed from its named mistake; binomial SE sqrt(0.25/250) = 0.0316; z = -1.7, -2.6 (l8.s2.se) |
| l8-regime-shift | screens[2].hints[0].text | Put $p = 0.5$ and $n = 250$ into $\sqrt{p(1-p)/n}$. | correct | hint; binomial SE sqrt(0.25/250) = 0.0316; z = -1.7, -2.6 (l8.s2.se) |
| l8-regime-shift | screens[2].hints[1].text | $p(1 - p) = 0.25$. | correct | hint; binomial SE sqrt(0.25/250) = 0.0316; z = -1.7, -2.6 (l8.s2.se) |
| l8-regime-shift | screens[2].hints[2].text | $\sqrt{0.25 / 250} = \sqrt{0.001} \approx 0.0316$. | correct | hint; binomial SE sqrt(0.25/250) = 0.0316; z = -1.7, -2.6 (l8.s2.se) |
| l8-regime-shift | screens[2].feedback.correct | About 3.2 points of hit rate per fold. | correct | feedback; binomial SE sqrt(0.25/250) = 0.0316; z = -1.7, -2.6 (l8.s2.se) |
| l8-regime-shift | screens[2].feedback.generic | Not quite right. Compute $\sqrt{0.25/250}$. | correct | feedback; binomial SE sqrt(0.25/250) = 0.0316; z = -1.7, -2.6 (l8.s2.se) |
| l8-regime-shift | screens[2].feedback.byKey.var | 0.001 is the variance. Take its square root. | correct | feedback line read against its key; binomial SE sqrt(0.25/250) = 0.0316; z = -1.7, -2.6 (l8.s2.se) |
| l8-regime-shift | screens[2].feedback.byKey.n1500 | That uses all 1,500 days. One fold has 250. | correct | feedback line read against its key; binomial SE sqrt(0.25/250) = 0.0316; z = -1.7, -2.6 (l8.s2.se) |
| l8-regime-shift | screens[2].explain.text | Fold 4 sits 1.7 standard errors below the base rate: low, but one fold that far down happens by chance. Fol... | correct | explain; binomial SE sqrt(0.25/250) = 0.0316; z = -1.7, -2.6 (l8.s2.se) |
| l8-regime-shift | screens[2].explain.canvas | canvas: figure, values read into the checks | correct | explain; binomial SE sqrt(0.25/250) = 0.0316; z = -1.7, -2.6 (l8.s2.se) |
| l8-regime-shift | screens[3].prose | Write the walk-forward that made the bars. `y` is 1 on an up day and 0 otherwise; `model.predict` returns t... | correct | graded; 10-fold list in the tests |
| l8-regime-shift | screens[3].canvas | canvas: Your function should return these five numbers | correct | graded; 10-fold list in the tests |
| l8-regime-shift | screens[3].question | Complete `fold_scores(X, y, n_splits)`. | correct | graded; 10-fold list in the tests |
| l8-regime-shift | screens[3].widget.starter | code starter (11 lines) | correct | starter fails (grade-all --code); graded; 10-fold list in the tests |
| l8-regime-shift | screens[3].widget.solution | code solution (14 lines) | correct | model solution passes every test; graded; 10-fold list in the tests |
| l8-regime-shift | screens[3].widget.tests | 5 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; graded; 10-fold list in the tests |
| l8-regime-shift | screens[3].widget.how | Check runs 5 hidden tests on `make_flip(seed, ...)`, already defined, which returns the signal `X` and retu... | correct | key; graded; 10-fold list in the tests |
| l8-regime-shift | screens[3].hints[0].text | Loop over `TimeSeriesSplit(n_splits=n_splits).split(X)`. | correct | hint; graded; 10-fold list in the tests |
| l8-regime-shift | screens[3].hints[1].text | Fit `LogisticRegression()` on the training rows, predict the test rows. | correct | hint; graded; 10-fold list in the tests |
| l8-regime-shift | screens[3].hints[2].text | The hit rate is `(model.predict(X[test]) == y[test]).mean()`. | correct | hint; graded; 10-fold list in the tests |
| l8-regime-shift | screens[3].feedback.correct | Five folds give [0.616, 0.6, 0.564, 0.452, 0.424]. | correct | feedback; graded; 10-fold list in the tests |
| l8-regime-shift | screens[3].feedback.generic | Some tests failed. With 5 splits the answer is [0.616, 0.6, 0.564, 0.452, 0.424]. | correct | feedback; graded; 10-fold list in the tests |
| l8-regime-shift | screens[3].explain.text | With 10 splits the same function gives [0.6029, 0.625, 0.5956, 0.6397, 0.5515, 0.5809, 0.4338, 0.5221, 0.44... | correct | explain; graded; 10-fold list in the tests |
| l8-regime-shift | screens[4].prose | A second check: fit a line $r = a + b x$ in each block of 150 days and plot the slope $b$. Before the break... | correct | block slopes reproduced (l8.s4.slopes) |
| l8-regime-shift | screens[4].canvas | canvas: series figure, values read into the checks | correct | block slopes reproduced (l8.s4.slopes) |
| l8-regime-shift | screens[4].question | Tap the first block whose slope is below 0. | correct | block slopes reproduced (l8.s4.slopes) |
| l8-regime-shift | screens[4].widget.answer | ["m8"] | correct | key; block slopes reproduced (l8.s4.slopes) |
| l8-regime-shift | screens[4].hints[0].text | Find where the line first crosses the 0 line. | correct | hint; block slopes reproduced (l8.s4.slopes) |
| l8-regime-shift | screens[4].hints[1].text | Block 7 is just above 0 at 0.03. | correct | hint; block slopes reproduced (l8.s4.slopes) |
| l8-regime-shift | screens[4].hints[2].text | Block 8, days 1,050 to 1,199, is the first below 0. | correct | hint; block slopes reproduced (l8.s4.slopes) |
| l8-regime-shift | screens[4].feedback.correct | Block 8. Block 7 straddles the break and nearly cancels out. | correct | feedback; block slopes reproduced (l8.s4.slopes) |
| l8-regime-shift | screens[4].feedback.generic | Not quite right. Look for the first point under the 0 line. | correct | feedback; block slopes reproduced (l8.s4.slopes) |
| l8-regime-shift | screens[4].feedback.byKey.m7 | Block 7 is still just above 0, at 0.03: it holds 100 days before the break and 50 after. | correct | feedback line read against its key; block slopes reproduced (l8.s4.slopes) |
| l8-regime-shift | screens[4].feedback.byKey.m10 | Block 10 is the lowest, but block 8 was the first below 0. | correct | feedback line read against its key; block slopes reproduced (l8.s4.slopes) |
| l8-regime-shift | screens[4].explain.text | The slope sits near +0.25 for six blocks, falls to 0.03 in the block holding day 1,000, then goes negative.... | correct | explain; block slopes reproduced (l8.s4.slopes) |
| l8-regime-shift | screens[4].explain.canvas | canvas: figure, values read into the checks | correct | explain; block slopes reproduced (l8.s4.slopes) |
| l8-regime-shift | screens[5].prose | Fit the slope block by block. `np.polyfit(x, r, 1)` returns `[slope, intercept]`. | correct | graded |
| l8-regime-shift | screens[5].canvas | canvas: series figure, values read into the checks | correct | graded |
| l8-regime-shift | screens[5].question | Complete `coef_by_fold(X, r, n_splits)`. | correct | graded |
| l8-regime-shift | screens[5].widget.starter | code starter (9 lines) | correct | starter fails (grade-all --code); graded |
| l8-regime-shift | screens[5].widget.solution | code solution (13 lines) | correct | model solution passes every test; graded |
| l8-regime-shift | screens[5].widget.tests | 5 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; graded |
| l8-regime-shift | screens[5].widget.how | Check runs 5 hidden tests: three on `make_flip`, already defined, and two tiny exact cases. Each list is co... | correct | key; graded |
| l8-regime-shift | screens[5].hints[0].text | `np.array_split(x, n_splits)` cuts the days into blocks; do the same to `r`. | correct | hint; graded |
| l8-regime-shift | screens[5].hints[1].text | Loop over the pairs with `zip`. | correct | hint; graded |
| l8-regime-shift | screens[5].hints[2].text | In each block, `np.polyfit(xb, rb, 1)[0]` is the slope; round it to 4 places. | correct | hint; graded |
| l8-regime-shift | screens[5].feedback.correct | Ten blocks give the line in the chart. | correct | feedback; graded |
| l8-regime-shift | screens[5].feedback.generic | Some tests failed. For the two tiny blocks `[0, 1, 2, 3]` the slopes are 2.0 and −2.0. | correct | feedback; graded |
| l8-regime-shift | screens[5].explain.text | Five blocks of 300 days give [0.2653, 0.264, 0.2575, -0.0637, -0.2478]. The block holding the break average... | correct | explain; graded |
| l8-regime-shift | screens[6].prose | The desk sees the break. Its fix: "refit on all 1,500 days so the model includes the new regime." Day 1,501... | correct | full-sample coefficient 0.145, fold coefficients reproduced (l8.s6.coefs) |
| l8-regime-shift | screens[6].canvas | canvas: series figure, values read into the checks | correct | full-sample coefficient 0.145, fold coefficients reproduced (l8.s6.coefs) |
| l8-regime-shift | screens[6].question | What does the refitted model call for day 1,501? | correct | full-sample coefficient 0.145, fold coefficients reproduced (l8.s6.coefs) |
| l8-regime-shift | screens[6].widget.options[0].text | KEY: Up: 1,000 old days outvote 500 new ones, so the fitted coefficient is still positive | correct | key; full-sample coefficient 0.145, fold coefficients reproduced (l8.s6.coefs) |
| l8-regime-shift | screens[6].widget.options[1].text | Down: the refit has learned the new regime | correct | key; full-sample coefficient 0.145, fold coefficients reproduced (l8.s6.coefs) |
| l8-regime-shift | screens[6].widget.options[1].why | You assumed the refit follows the latest data. Fitted on all days, the coefficient is +0.15: the old regime... | correct | wrong option; full-sample coefficient 0.145, fold coefficients reproduced (l8.s6.coefs) |
| l8-regime-shift | screens[6].widget.options[2].text | No view: the two regimes cancel exactly | correct | key; full-sample coefficient 0.145, fold coefficients reproduced (l8.s6.coefs) |
| l8-regime-shift | screens[6].widget.options[2].why | They cancel only with equal numbers of days. Here the old regime has twice as many. | correct | wrong option; full-sample coefficient 0.145, fold coefficients reproduced (l8.s6.coefs) |
| l8-regime-shift | screens[6].widget.options[3].text | Whatever fold 5 called, since it is the same model | correct | key; full-sample coefficient 0.145, fold coefficients reproduced (l8.s6.coefs) |
| l8-regime-shift | screens[6].widget.options[3].why | Fold 5's model was fitted on 1,250 days. The refit adds 250 more, but the old regime still dominates. | correct | wrong option; full-sample coefficient 0.145, fold coefficients reproduced (l8.s6.coefs) |
| l8-regime-shift | screens[6].hints[0].text | Count the days on each side of the break. | correct | hint; full-sample coefficient 0.145, fold coefficients reproduced (l8.s6.coefs) |
| l8-regime-shift | screens[6].hints[1].text | 1,000 days with slope +0.25 and 500 with −0.25. | correct | hint; full-sample coefficient 0.145, fold coefficients reproduced (l8.s6.coefs) |
| l8-regime-shift | screens[6].hints[2].text | A fit on all of them leans to the majority. The coefficient stays positive, so a high signal still says up. | correct | hint; full-sample coefficient 0.145, fold coefficients reproduced (l8.s6.coefs) |
| l8-regime-shift | screens[6].feedback.correct | The refit keeps the old sign. After a break, fit on data since the break, or stop. | correct | feedback; full-sample coefficient 0.145, fold coefficients reproduced (l8.s6.coefs) |
| l8-regime-shift | screens[6].feedback.generic | Not quite right. Ask which regime has more days in the full history. | correct | feedback; full-sample coefficient 0.145, fold coefficients reproduced (l8.s6.coefs) |
| l8-regime-shift | screens[6].feedback.byKey.down | You assumed the refit follows the latest data. Fitted on all days, the coefficient is +0.15: the old regime... | correct | feedback line read against its key; full-sample coefficient 0.145, fold coefficients reproduced (l8.s6.coefs) |
| l8-regime-shift | screens[6].explain.text | The full-history logistic coefficient is +0.15, and the expanding fold models stayed positive throughout: [... | correct | explain; full-sample coefficient 0.145, fold coefficients reproduced (l8.s6.coefs) |
| l8-regime-shift | screens[7].prose | A **structural break** is a date where the relationship changes. The Chow-style idea, in words: fit one mod... | correct | Chow (1960); Greene, Econometric Analysis ch. 6.4; slopes 0.088, 0.251, -0.210 (l8.s7.chow) |
| l8-regime-shift | screens[7].canvas | canvas: series figure, values read into the checks | correct | Chow (1960); Greene, Econometric Analysis ch. 6.4; slopes 0.088, 0.251, -0.210 (l8.s7.chow) |
| l8-regime-shift | screens[7].question | Which comparison is the Chow-style check for a break at day 1,000? | correct | Chow (1960); Greene, Econometric Analysis ch. 6.4; slopes 0.088, 0.251, -0.210 (l8.s7.chow) |
| l8-regime-shift | screens[7].widget.options[0].text | KEY: One line on all 1,500 days against two: one on days 0 to 999, one on 1,000 to 1,499 | correct | key; Chow (1960); Greene, Econometric Analysis ch. 6.4; slopes 0.088, 0.251, -0.210 (l8.s7.chow) |
| l8-regime-shift | screens[7].widget.options[1].text | The mean of fold hit rates against the base rate | correct | key; Chow (1960); Greene, Econometric Analysis ch. 6.4; slopes 0.088, 0.251, -0.210 (l8.s7.chow) |
| l8-regime-shift | screens[7].widget.options[1].why | That is the summary that hid the break. The check compares fits with and without a split. | correct | wrong option; Chow (1960); Greene, Econometric Analysis ch. 6.4; slopes 0.088, 0.251, -0.210 (l8.s7.chow) |
| l8-regime-shift | screens[7].widget.options[2].text | The slope on the last 150 days against 0 | correct | key; Chow (1960); Greene, Econometric Analysis ch. 6.4; slopes 0.088, 0.251, -0.210 (l8.s7.chow) |
| l8-regime-shift | screens[7].widget.options[2].why | That tests one block, not whether the relationship changed at a date. | correct | wrong option; Chow (1960); Greene, Econometric Analysis ch. 6.4; slopes 0.088, 0.251, -0.210 (l8.s7.chow) |
| l8-regime-shift | screens[7].widget.options[3].text | Every possible break date, keeping the one with the biggest gap | correct | key; Chow (1960); Greene, Econometric Analysis ch. 6.4; slopes 0.088, 0.251, -0.210 (l8.s7.chow) |
| l8-regime-shift | screens[7].widget.options[3].why | Searching every date and keeping the best makes a break look stronger than it is. That needs its own correc... | correct | wrong option; Chow (1960); Greene, Econometric Analysis ch. 6.4; slopes 0.088, 0.251, -0.210 (l8.s7.chow) |
| l8-regime-shift | screens[7].hints[0].text | A break means the relationship differs before and after. | correct | hint; Chow (1960); Greene, Econometric Analysis ch. 6.4; slopes 0.088, 0.251, -0.210 (l8.s7.chow) |
| l8-regime-shift | screens[7].hints[1].text | So compare a model allowed to differ with one that is not. | correct | hint; Chow (1960); Greene, Econometric Analysis ch. 6.4; slopes 0.088, 0.251, -0.210 (l8.s7.chow) |
| l8-regime-shift | screens[7].hints[2].text | One fit to all days against two fits split at day 1,000. | correct | hint; Chow (1960); Greene, Econometric Analysis ch. 6.4; slopes 0.088, 0.251, -0.210 (l8.s7.chow) |
| l8-regime-shift | screens[7].feedback.correct | Two fits against one, split at the candidate date. | correct | feedback; Chow (1960); Greene, Econometric Analysis ch. 6.4; slopes 0.088, 0.251, -0.210 (l8.s7.chow) |
| l8-regime-shift | screens[7].feedback.generic | Not quite right. Look for a comparison of one fit against two split fits. | correct | feedback; Chow (1960); Greene, Econometric Analysis ch. 6.4; slopes 0.088, 0.251, -0.210 (l8.s7.chow) |
| l8-regime-shift | screens[7].explain.text | Here one line on all days has slope +0.09, while the two halves give +0.25 and −0.21. The split fits explai... | correct | explain; Chow (1960); Greene, Econometric Analysis ch. 6.4; slopes 0.088, 0.251, -0.210 (l8.s7.chow) |
| l8-regime-shift | screens[8].prose | A desk rule: flag the model when $k$ consecutive folds score below the base rate. One fold is too easily no... | correct | run rule; mutant first fails test 7 |
| l8-regime-shift | screens[8].canvas | canvas: bars figure, values read into the checks | correct | run rule; mutant first fails test 7 |
| l8-regime-shift | screens[8].question | Complete `first_bad_fold(scores, baseline, k)`. | correct | run rule; mutant first fails test 7 |
| l8-regime-shift | screens[8].widget.starter | code starter (4 lines) | correct | starter fails (grade-all --code); run rule; mutant first fails test 7 |
| l8-regime-shift | screens[8].widget.solution | code solution (9 lines) | correct | model solution passes every test; run rule; mutant first fails test 7 |
| l8-regime-shift | screens[8].widget.tests | 7 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; run rule; mutant first fails test 7 |
| l8-regime-shift | screens[8].widget.mutants | test 7: min of an empty list raises | correct | mutants first fail at the stated test (grade-all --code); run rule; mutant first fails test 7 |
| l8-regime-shift | screens[8].widget.how | Check runs 7 hidden tests. They cover the chart's ten folds, a run of exactly `k`, scores equal to the base... | correct | key; run rule; mutant first fails test 7 |
| l8-regime-shift | screens[8].hints[0].text | Keep a running count of consecutive scores below the baseline. | correct | hint; run rule; mutant first fails test 7 |
| l8-regime-shift | screens[8].hints[1].text | Reset the count to 0 whenever a score is not below. | correct | hint; run rule; mutant first fails test 7 |
| l8-regime-shift | screens[8].hints[2].text | When the count reaches `k` at index `i`, the run started at `i - k + 1`. | correct | hint; run rule; mutant first fails test 7 |
| l8-regime-shift | screens[8].feedback.correct | With $k = 2$ the ten folds raise the alarm at index 8, fold 9. | correct | feedback; run rule; mutant first fails test 7 |
| l8-regime-shift | screens[8].feedback.generic | Some tests failed. For `[0.4, 0.6, 0.4, 0.4]`, baseline 0.5 and $k = 2$ the answer is 2. | correct | feedback; run rule; mutant first fails test 7 |
| l8-regime-shift | screens[8].feedback.byKey.error | Your code did not load, so no test ran. Look for a syntax slip, such as a missing bracket, colon or indent,... | correct | feedback line read against its key; run rule; mutant first fails test 7 |
| l8-regime-shift | screens[8].feedback.byKey.test-7 | Test 7 passes an empty list, which has no run: return None. Code such as `min(scores)` or `scores[0]` stops... | correct | feedback line read against its key; run rule; mutant first fails test 7 |
| l8-regime-shift | screens[8].explain.text | With $k = 1$ the alarm fires at fold 7, but fold 8 recovers to 0.52. With $k = 2$ the alarm waits for folds... | correct | explain; run rule; mutant first fails test 7 |
| l8-regime-shift | screens[9].prose | Two edge cases. With `TimeSeriesSplit(5)` the break at day 1,000 falls exactly at the start of fold 4. Supp... | correct | fold 5 trains on days 0 to 1,249: 150 new against 1,100 old |
| l8-regime-shift | screens[9].canvas | canvas: Break at day 1,000: the start of fold 4 | correct | fold 5 trains on days 0 to 1,249: 150 new against 1,100 old |
| l8-regime-shift | screens[9].question | With the break at day 1,100, what would fold 5 show? | correct | fold 5 trains on days 0 to 1,249: 150 new against 1,100 old |
| l8-regime-shift | screens[9].widget.options[0].text | KEY: Still a poor score: 150 new-regime days in training are outvoted by 1,100 old ones | correct | key; fold 5 trains on days 0 to 1,249: 150 new against 1,100 old |
| l8-regime-shift | screens[9].widget.options[1].text | A good score, because fold 5 has trained on the new regime | correct | key; fold 5 trains on days 0 to 1,249: 150 new against 1,100 old |
| l8-regime-shift | screens[9].widget.options[1].why | It trained on 150 days of it, against 1,100 of the old. An expanding fit still leans to the old sign. | correct | wrong option; fold 5 trains on days 0 to 1,249: 150 new against 1,100 old |
| l8-regime-shift | screens[9].widget.options[2].text | No sign of the break, since it happened in training rather than testing | correct | key; fold 5 trains on days 0 to 1,249: 150 new against 1,100 old |
| l8-regime-shift | screens[9].widget.options[2].why | Fold 5 tests days 1,250 to 1,499, all after the break. Its score shows the break clearly. | correct | wrong option; fold 5 trains on days 0 to 1,249: 150 new against 1,100 old |
| l8-regime-shift | screens[9].widget.options[3].text | Exactly half its old hit rate | correct | key; fold 5 trains on days 0 to 1,249: 150 new against 1,100 old |
| l8-regime-shift | screens[9].widget.options[3].why | Nothing forces that number. The score falls because the model calls the old direction. | correct | wrong option; fold 5 trains on days 0 to 1,249: 150 new against 1,100 old |
| l8-regime-shift | screens[9].hints[0].text | Count the new-regime days in fold 5's training window. | correct | hint; fold 5 trains on days 0 to 1,249: 150 new against 1,100 old |
| l8-regime-shift | screens[9].hints[1].text | Fold 5 trains on days 0 to 1,249. | correct | hint; fold 5 trains on days 0 to 1,249: 150 new against 1,100 old |
| l8-regime-shift | screens[9].hints[2].text | 150 new days face 1,100 old ones. The fit keeps the old sign, so the test block is still called wrongly. | correct | hint; fold 5 trains on days 0 to 1,249: 150 new against 1,100 old |
| l8-regime-shift | screens[9].feedback.correct | A break inside training is outvoted until the new days are the majority. | correct | feedback; fold 5 trains on days 0 to 1,249: 150 new against 1,100 old |
| l8-regime-shift | screens[9].feedback.generic | Not quite right. Count old and new days in fold 5's training window. | correct | feedback; fold 5 trains on days 0 to 1,249: 150 new against 1,100 old |
| l8-regime-shift | screens[9].explain.text | A break on a fold boundary reads easily: folds before it are clean and folds after it are wrong. A break in... | correct | explain; fold 5 trains on days 0 to 1,249: 150 new against 1,100 old |
| l8-regime-shift | screens[10].prose | Two different stories end in a weak last fold. A signal that **stopped working** shows strong early folds, ... | correct | z = 1.8 to 3.5 (l8.s10.z); pointer to testing l-'Twenty tests, one false alarm' resolves |
| l8-regime-shift | screens[10].question | Which evidence points to "stopped working" rather than "never worked"? | correct | z = 1.8 to 3.5 (l8.s10.z); pointer to testing l-'Twenty tests, one false alarm' resolves |
| l8-regime-shift | screens[10].widget.options[0].text | KEY: Several early folds well above the base rate, from one signal chosen before the test began | correct | key; z = 1.8 to 3.5 (l8.s10.z); pointer to testing l-'Twenty tests, one false alarm' resolves |
| l8-regime-shift | screens[10].widget.options[1].text | It was the best of 40 signals tried on the same history | correct | key; z = 1.8 to 3.5 (l8.s10.z); pointer to testing l-'Twenty tests, one false alarm' resolves |
| l8-regime-shift | screens[10].widget.options[1].why | Best of 40 is exactly how a signal that never worked looks good. That points the other way. | correct | wrong option; z = 1.8 to 3.5 (l8.s10.z); pointer to testing l-'Twenty tests, one false alarm' resolves |
| l8-regime-shift | screens[10].widget.options[2].text | The last fold is far below the base rate | correct | key; z = 1.8 to 3.5 (l8.s10.z); pointer to testing l-'Twenty tests, one false alarm' resolves |
| l8-regime-shift | screens[10].widget.options[2].why | Both stories end with weak folds. The last fold cannot tell them apart. | correct | wrong option; z = 1.8 to 3.5 (l8.s10.z); pointer to testing l-'Twenty tests, one false alarm' resolves |
| l8-regime-shift | screens[10].widget.options[3].text | The mean fold score is above the base rate | correct | key; z = 1.8 to 3.5 (l8.s10.z); pointer to testing l-'Twenty tests, one false alarm' resolves |
| l8-regime-shift | screens[10].widget.options[3].why | The mean mixes the good and bad folds. It hid the break in this lesson. | correct | wrong option; z = 1.8 to 3.5 (l8.s10.z); pointer to testing l-'Twenty tests, one false alarm' resolves |
| l8-regime-shift | screens[10].hints[0].text | What would luck look like in the early folds? | correct | hint; z = 1.8 to 3.5 (l8.s10.z); pointer to testing l-'Twenty tests, one false alarm' resolves |
| l8-regime-shift | screens[10].hints[1].text | Luck rarely gives several folds each 2 standard errors up, unless many signals were tried. | correct | hint; z = 1.8 to 3.5 (l8.s10.z); pointer to testing l-'Twenty tests, one false alarm' resolves |
| l8-regime-shift | screens[10].hints[2].text | Strong early folds from one pre-chosen signal point to a real effect that changed. | correct | hint; z = 1.8 to 3.5 (l8.s10.z); pointer to testing l-'Twenty tests, one false alarm' resolves |
| l8-regime-shift | screens[10].feedback.correct | Pre-registered and strong for several folds: it worked, then stopped. | correct | feedback; z = 1.8 to 3.5 (l8.s10.z); pointer to testing l-'Twenty tests, one false alarm' resolves |
| l8-regime-shift | screens[10].feedback.generic | Not quite right. Look for early evidence that would be hard to get by luck. | correct | feedback; z = 1.8 to 3.5 (l8.s10.z); pointer to testing l-'Twenty tests, one false alarm' resolves |
| l8-regime-shift | screens[10].explain.text | Folds 1 to 3 here sit 1.8 to 3.5 standard errors above the base rate. With the signal fixed in advance, tha... | correct | explain; z = 1.8 to 3.5 (l8.s10.z); pointer to testing l-'Twenty tests, one false alarm' resolves |
| l8-regime-shift | screens[11].prose | A momentum signal worked for eight years and has lost for two. Its risk limit cuts the position when the 60... | correct | sqrt(0.25/60) = 0.0645; 500 days 0.022 |
| l8-regime-shift | screens[11].question | What is the standard error of a 60-day hit rate, with $p = 0.5$? Give 4 decimal places. | correct | sqrt(0.25/60) = 0.0645; 500 days 0.022 |
| l8-regime-shift | screens[11].widget.answer | 0.0645 | correct | key; sqrt(0.25/60) = 0.0645; 500 days 0.022 |
| l8-regime-shift | screens[11].widget.accept | 0.0645: $\sqrt{0.25/60}$, about 6.5 points of hit rate. | correct | key; sqrt(0.25/60) = 0.0645; 500 days 0.022 |
| l8-regime-shift | screens[11].widget.wrong[0] | fold: 0.0316 | correct | slip value recomputed from its named mistake; sqrt(0.25/60) = 0.0645; 500 days 0.022 |
| l8-regime-shift | screens[11].widget.wrong[1] | var: 0.0042 | correct | slip value recomputed from its named mistake; sqrt(0.25/60) = 0.0645; 500 days 0.022 |
| l8-regime-shift | screens[11].hints[0].text | Use $\sqrt{p(1-p)/n}$ with $n = 60$. | correct | hint; sqrt(0.25/60) = 0.0645; 500 days 0.022 |
| l8-regime-shift | screens[11].hints[1].text | $0.25 / 60 \approx 0.00417$. | correct | hint; sqrt(0.25/60) = 0.0645; 500 days 0.022 |
| l8-regime-shift | screens[11].hints[2].text | $\sqrt{0.00417} \approx 0.0645$. | correct | hint; sqrt(0.25/60) = 0.0645; 500 days 0.022 |
| l8-regime-shift | screens[11].feedback.correct | About 6.5 points: a 60-day hit rate swings a lot by chance. | correct | feedback; sqrt(0.25/60) = 0.0645; 500 days 0.022 |
| l8-regime-shift | screens[11].feedback.generic | Not quite right. Compute $\sqrt{0.25/60}$. | correct | feedback; sqrt(0.25/60) = 0.0645; 500 days 0.022 |
| l8-regime-shift | screens[11].feedback.byKey.fold | That was for 250 days. A 60-day window has 60. | correct | feedback line read against its key; sqrt(0.25/60) = 0.0645; 500 days 0.022 |
| l8-regime-shift | screens[11].feedback.byKey.var | That is the variance. Take its square root. | correct | feedback line read against its key; sqrt(0.25/60) = 0.0645; 500 days 0.022 |
| l8-regime-shift | screens[11].explain.text | One 60-day dip below the base rate is common luck, so the rule waits 60 more days before cutting. Two losin... | correct | explain; sqrt(0.25/60) = 0.0645; 500 days 0.022 |
| l8-regime-shift | summary.ideas | ["Read fold scores in time order. A mean over folds can sit above the base rate while the latest folds lose... | correct | summary of the screens above |
| l8-regime-shift | summary.formula.name | Noise in one fold's hit rate | correct | summary of the screens above |
| l8-regime-shift | summary.formula.tex | \text{SE} = \sqrt{\dfrac{p(1 - p)}{n}} | correct | summary of the screens above |
| l8-regime-shift | summary.formula.note | 250 days: about 3.2 points. 60 days: about 6.5. | correct | summary of the screens above |
| l8-regime-shift | summary.trap | Averaging over folds hides when the model stopped working. | correct | summary of the screens above |
| l8-regime-shift | quiz[0].prose | Five walk-forward folds score 0.60, 0.59, 0.61, 0.46 and 0.45, against a base rate of 0.51. | correct | mean 0.542 |
| l8-regime-shift | quiz[0].question | What should the note say first? | correct | mean 0.542 |
| l8-regime-shift | quiz[0].widget.options[0].text | KEY: The last two folds are below the base rate, after three strong ones | correct | key; mean 0.542 |
| l8-regime-shift | quiz[0].widget.options[1].text | The mean of 0.542 beats the base rate | correct | key; mean 0.542 |
| l8-regime-shift | quiz[0].widget.options[1].why | That is true and misleading: it averages away the recent losses. | correct | wrong option; mean 0.542 |
| l8-regime-shift | quiz[0].widget.options[2].text | The model reaches 0.61 at its best | correct | key; mean 0.542 |
| l8-regime-shift | quiz[0].widget.options[2].why | Reporting the best fold is selection, not measurement. | correct | wrong option; mean 0.542 |
| l8-regime-shift | quiz[0].widget.options[3].text | Fold 4 and 5 are outliers and should be dropped | correct | key; mean 0.542 |
| l8-regime-shift | quiz[0].widget.options[3].why | They are the most recent evidence, the closest to what trading will face. | correct | wrong option; mean 0.542 |
| l8-regime-shift | quiz[0].feedback.correct | Lead with the time pattern, then the numbers. | correct | feedback; mean 0.542 |
| l8-regime-shift | quiz[0].feedback.generic | Not quite right. Read the folds in order before averaging them. | correct | feedback; mean 0.542 |
| l8-regime-shift | quiz[0].explain.text | The average of 0.542 looks like an edge, but the two latest folds lose. A desk trades the future, which loo... | correct | explain; mean 0.542 |
| l8-regime-shift | quiz[1].prose | Four folds of 250 days hit 0.57, 0.58, 0.56 and 0.57. The fifth hits 0.53. The standard error of one fold i... | correct | (0.57 - 0.53)/0.032 = 1.25 |
| l8-regime-shift | quiz[1].question | Is fold 5 evidence of a break? | correct | (0.57 - 0.53)/0.032 = 1.25 |
| l8-regime-shift | quiz[1].widget.options[0].text | KEY: Weak: it is about 1.2 standard errors below the earlier level, which noise does often | correct | key; (0.57 - 0.53)/0.032 = 1.25 |
| l8-regime-shift | quiz[1].widget.options[1].text | Yes: it is the worst fold so far | correct | key; (0.57 - 0.53)/0.032 = 1.25 |
| l8-regime-shift | quiz[1].widget.options[1].why | Some fold has to be the worst. At about 1.2 standard errors down, chance explains it easily. | correct | wrong option; (0.57 - 0.53)/0.032 = 1.25 |
| l8-regime-shift | quiz[1].widget.options[2].text | No, and no future fold can change that | correct | key; (0.57 - 0.53)/0.032 = 1.25 |
| l8-regime-shift | quiz[1].widget.options[2].why | One fold is weak evidence now; a run of low folds would change the picture. | correct | wrong option; (0.57 - 0.53)/0.032 = 1.25 |
| l8-regime-shift | quiz[1].widget.options[3].text | Yes, because it is below 0.55 | correct | key; (0.57 - 0.53)/0.032 = 1.25 |
| l8-regime-shift | quiz[1].widget.options[3].why | 0.55 is not the base rate. Compare with the earlier level and the noise. | correct | wrong option; (0.57 - 0.53)/0.032 = 1.25 |
| l8-regime-shift | quiz[1].feedback.correct | One dip of 1.2 standard errors is not a break. | correct | feedback; (0.57 - 0.53)/0.032 = 1.25 |
| l8-regime-shift | quiz[1].feedback.generic | Not quite right. Divide the drop by the standard error. | correct | feedback; (0.57 - 0.53)/0.032 = 1.25 |
| l8-regime-shift | quiz[1].explain.text | The earlier folds average 0.57, so the drop is 0.04, about 1.2 standard errors. Keep watching; a second low... | correct | explain; (0.57 - 0.53)/0.032 = 1.25 |
| l8-regime-shift | quiz[2].prose | A junior tried 50 signals on 2015 to 2022 and kept the best. Its hit rate was 3 standard errors above the b... | correct | E max of 50 = 2.249; P(max > 3) = 0.0653 (l8.q-never) |
| l8-regime-shift | quiz[2].question | What is the most likely story? | correct | E max of 50 = 2.249; P(max > 3) = 0.0653 (l8.q-never) |
| l8-regime-shift | quiz[2].widget.options[0].text | KEY: It probably never worked: the best of 50 random tries passes 3 standard errors about one time in 15 | correct | key; E max of 50 = 2.249; P(max > 3) = 0.0653 (l8.q-never) |
| l8-regime-shift | quiz[2].widget.options[1].text | It worked until 2023, then the market changed | correct | key; E max of 50 = 2.249; P(max > 3) = 0.0653 (l8.q-never) |
| l8-regime-shift | quiz[2].widget.options[1].why | That story needs evidence the history was real. Best of 50 explains the history without any real effect. | correct | wrong option; E max of 50 = 2.249; P(max > 3) = 0.0653 (l8.q-never) |
| l8-regime-shift | quiz[2].widget.options[2].text | It still works; 2023 onwards is noise | correct | key; E max of 50 = 2.249; P(max > 3) = 0.0653 (l8.q-never) |
| l8-regime-shift | quiz[2].widget.options[2].why | Two years at the base rate is strong evidence of no edge now. The history was probably luck. | correct | wrong option; E max of 50 = 2.249; P(max > 3) = 0.0653 (l8.q-never) |
| l8-regime-shift | quiz[2].feedback.correct | Selection makes a lucky history look like skill. | correct | feedback; E max of 50 = 2.249; P(max > 3) = 0.0653 (l8.q-never) |
| l8-regime-shift | quiz[2].feedback.generic | Not quite right. Ask how often the best of 50 random signals reaches 3 standard errors. | correct | feedback; E max of 50 = 2.249; P(max > 3) = 0.0653 (l8.q-never) |
| l8-regime-shift | quiz[2].explain.text | With 50 tries the best noise score averages 2.25 standard errors and passes 3 about 6.5% of the time. A fla... | correct | explain; E max of 50 = 2.249; P(max > 3) = 0.0653 (l8.q-never) |
| l8-regime-shift | quiz[3].prose | You are fairly sure a signal's coefficient flipped sign 400 days ago. | correct | refit after the break or stop |
| l8-regime-shift | quiz[3].question | Which response fits the evidence? | correct | refit after the break or stop |
| l8-regime-shift | quiz[3].widget.options[0].text | KEY: Refit on data since the break, or stop trading until a refit earns its keep out of sample | correct | key; refit after the break or stop |
| l8-regime-shift | quiz[3].widget.options[1].text | Refit on the full history to use every day | correct | key; refit after the break or stop |
| l8-regime-shift | quiz[3].widget.options[1].why | The full history is mostly the old regime, so the refit keeps the old sign. | correct | wrong option; refit after the break or stop |
| l8-regime-shift | quiz[3].widget.options[2].text | Trade the opposite of the old model for ever | correct | key; refit after the break or stop |
| l8-regime-shift | quiz[3].widget.options[2].why | That assumes the new regime is permanent. Treat it as a fresh signal and validate it. | correct | wrong option; refit after the break or stop |
| l8-regime-shift | quiz[3].widget.options[3].text | Keep trading; regimes always come back | correct | key; refit after the break or stop |
| l8-regime-shift | quiz[3].widget.options[3].why | Hoping is not a risk policy. Size down or stop until the evidence returns. | correct | wrong option; refit after the break or stop |
| l8-regime-shift | quiz[3].feedback.correct | Use data since the break, or stop. | correct | feedback; refit after the break or stop |
| l8-regime-shift | quiz[3].feedback.generic | Not quite right. Pick the response that does not let the old regime decide. | correct | feedback; refit after the break or stop |
| l8-regime-shift | quiz[3].explain.text | A window starting after the break, a feature that marks the regime, or switching off are the honest options... | correct | explain; refit after the break or stop |
| l9-knows-the-answer | title | Features that know the answer | correct | matches the lesson's content |
| l9-knows-the-answer | objectives | ["Find a feature that leaks the target.", "Check each feature's known time against the prediction time, and... | correct | matches the lesson's content |
| l9-knows-the-answer | screens[0].prose | A junior's model predicts whether a share beats the market next month. On five years of test months it is r... | correct | target leakage signature (Kaufman, Rosset and Perlich (2012), leakage; ESL 7.10.2) |
| l9-knows-the-answer | screens[0].canvas | canvas: bars figure, values read into the checks | correct | target leakage signature (Kaufman, Rosset and Perlich (2012), leakage; ESL 7.10.2) |
| l9-knows-the-answer | screens[0].question | What should you suspect first? | correct | target leakage signature (Kaufman, Rosset and Perlich (2012), leakage; ESL 7.10.2) |
| l9-knows-the-answer | screens[0].widget.options[0].text | KEY: One feature contains part of the answer | correct | key; target leakage signature (Kaufman, Rosset and Perlich (2012), leakage; ESL 7.10.2) |
| l9-knows-the-answer | screens[0].widget.options[1].text | The model has found a strong, real signal | correct | key; target leakage signature (Kaufman, Rosset and Perlich (2012), leakage; ESL 7.10.2) |
| l9-knows-the-answer | screens[0].widget.options[1].why | You took the score at face value. Monthly stock picks rarely beat 55%, and one feature doing 85% of the wor... | correct | wrong option; target leakage signature (Kaufman, Rosset and Perlich (2012), leakage; ESL 7.10.2) |
| l9-knows-the-answer | screens[0].widget.options[2].text | The model overfits its training rows | correct | key; target leakage signature (Kaufman, Rosset and Perlich (2012), leakage; ESL 7.10.2) |
| l9-knows-the-answer | screens[0].widget.options[2].why | Overfitting makes the test score worse, not better. A test score this high says the test rows were helped. | correct | wrong option; target leakage signature (Kaufman, Rosset and Perlich (2012), leakage; ESL 7.10.2) |
| l9-knows-the-answer | screens[0].widget.options[3].text | The test set is too small to judge | correct | key; target leakage signature (Kaufman, Rosset and Perlich (2012), leakage; ESL 7.10.2) |
| l9-knows-the-answer | screens[0].widget.options[3].why | A small test set makes a score noisy. Noise does not usually hand one feature 85% of the importance. | correct | wrong option; target leakage signature (Kaufman, Rosset and Perlich (2012), leakage; ESL 7.10.2) |
| l9-knows-the-answer | screens[0].hints[0].text | Is 67% a normal hit rate for picking shares a month ahead? | correct | hint; target leakage signature (Kaufman, Rosset and Perlich (2012), leakage; ESL 7.10.2) |
| l9-knows-the-answer | screens[0].hints[1].text | Look at the tallest bar. What could one feature know that the others do not? | correct | hint; target leakage signature (Kaufman, Rosset and Perlich (2012), leakage; ESL 7.10.2) |
| l9-knows-the-answer | screens[0].hints[2].text | Two tells together: a score far above what markets allow, and one feature doing most of the work. Suspect t... | correct | hint; target leakage signature (Kaufman, Rosset and Perlich (2012), leakage; ESL 7.10.2) |
| l9-knows-the-answer | screens[0].feedback.correct | Suspect the feature first, the model second. | correct | feedback; target leakage signature (Kaufman, Rosset and Perlich (2012), leakage; ESL 7.10.2) |
| l9-knows-the-answer | screens[0].feedback.generic | Not quite right. Ask what could make a test score this high, with one feature doing nearly all the work. | correct | feedback; target leakage signature (Kaufman, Rosset and Perlich (2012), leakage; ESL 7.10.2) |
| l9-knows-the-answer | screens[0].feedback.byKey.real | You took the score at face value. A 67% monthly hit rate with one dominant feature is the classic sign of a... | correct | feedback line read against its key; target leakage signature (Kaufman, Rosset and Perlich (2012), leakage; ESL 7.10.2) |
| l9-knows-the-answer | screens[0].explain.text | Two tells agree: a test score far above what markets allow, and one feature carrying 85% of the importance.... | correct | explain; target leakage signature (Kaufman, Rosset and Perlich (2012), leakage; ESL 7.10.2) |
| l9-knows-the-answer | screens[0].explain.canvas | canvas: figure, values read into the checks | correct | explain; target leakage signature (Kaufman, Rosset and Perlich (2012), leakage; ESL 7.10.2) |
| l9-knows-the-answer | screens[1].prose | We simulate 20,000 share-months of pure noise, so nothing can be predicted. The label is the return over da... | correct | hit rate 1/2 + arcsin(k/sqrt(420))/pi within 0.006 of the canvas (l9.s1.curve) |
| l9-knows-the-answer | screens[1].canvas | canvas: number-line figure, values read into the checks | correct | hit rate 1/2 + arcsin(k/sqrt(420))/pi within 0.006 of the canvas (l9.s1.curve) |
| l9-knows-the-answer | screens[1].question | What is the smallest overlap, in days, that lifts the hit rate above 60%? | correct | hit rate 1/2 + arcsin(k/sqrt(420))/pi within 0.006 of the canvas (l9.s1.curve) |
| l9-knows-the-answer | screens[1].widget.answer | 7 | correct | key; hit rate 1/2 + arcsin(k/sqrt(420))/pi within 0.006 of the canvas (l9.s1.curve) |
| l9-knows-the-answer | screens[1].widget.accept | 7 exactly: 61.6%. Six days give 59.7%. | correct | key; hit rate 1/2 + arcsin(k/sqrt(420))/pi within 0.006 of the canvas (l9.s1.curve) |
| l9-knows-the-answer | screens[1].widget.wrong[0] | six: 6 | correct | slip value recomputed from its named mistake; hit rate 1/2 + arcsin(k/sqrt(420))/pi within 0.006 of the canvas (l9.s1.curve) |
| l9-knows-the-answer | screens[1].widget.wrong[1] | ten: 10 | correct | slip value recomputed from its named mistake; hit rate 1/2 + arcsin(k/sqrt(420))/pi within 0.006 of the canvas (l9.s1.curve) |
| l9-knows-the-answer | screens[1].widget.wrong[2] | zero: 0 | correct | slip value recomputed from its named mistake; hit rate 1/2 + arcsin(k/sqrt(420))/pi within 0.006 of the canvas (l9.s1.curve) |
| l9-knows-the-answer | screens[1].feedback.correct | Seven days of overlap give 61.6% from pure noise. | correct | feedback; hit rate 1/2 + arcsin(k/sqrt(420))/pi within 0.006 of the canvas (l9.s1.curve) |
| l9-knows-the-answer | screens[1].feedback.generic | Not quite right. Step the slider one day at a time and read the hit rate in the caption. | correct | feedback; hit rate 1/2 + arcsin(k/sqrt(420))/pi within 0.006 of the canvas (l9.s1.curve) |
| l9-knows-the-answer | screens[1].feedback.byKey.six | Six days give 59.7%, just under 60%. One more day is needed. | correct | feedback line read against its key; hit rate 1/2 + arcsin(k/sqrt(420))/pi within 0.006 of the canvas (l9.s1.curve) |
| l9-knows-the-answer | screens[1].feedback.byKey.ten | Ten days give 66.7%, well past 60%. A smaller overlap already crosses it. | correct | feedback line read against its key; hit rate 1/2 + arcsin(k/sqrt(420))/pi within 0.006 of the canvas (l9.s1.curve) |
| l9-knows-the-answer | screens[1].feedback.byKey.zero | With no overlap the hit rate is 49.9%: a coin toss, as noise should be. | correct | feedback line read against its key; hit rate 1/2 + arcsin(k/sqrt(420))/pi within 0.006 of the canvas (l9.s1.curve) |
| l9-knows-the-answer | screens[1].explain.text | Seven days of overlap give 61.6%, from data where nothing can be predicted. Even one day lifts 49.9% to 51.... | correct | explain; hit rate 1/2 + arcsin(k/sqrt(420))/pi within 0.006 of the canvas (l9.s1.curve) |
| l9-knows-the-answer | screens[1].explain.canvas | canvas: figure, values read into the checks | correct | explain; hit rate 1/2 + arcsin(k/sqrt(420))/pi within 0.006 of the canvas (l9.s1.curve) |
| l9-knows-the-answer | screens[2].prose | You predict at the close of day 0. The label is the return over days 1 to 21. The table lists each feature,... | correct | known day against day 0 |
| l9-knows-the-answer | screens[2].canvas | canvas: table figure, values read into the checks | correct | known day against day 0 |
| l9-knows-the-answer | screens[2].question | Tap the two features that leak the label. | correct | known day against day 0 |
| l9-knows-the-answer | screens[2].widget.answer | ["r2", "r6"] | correct | key; known day against day 0 |
| l9-knows-the-answer | screens[2].widget.wrong[0] | old: ['r2', 'r5', 'r6'] | correct | slip value recomputed from its named mistake; known day against day 0 |
| l9-knows-the-answer | screens[2].hints[0].text | Compare each feature's known day with day 0. | correct | hint; known day against day 0 |
| l9-knows-the-answer | screens[2].hints[1].text | Two rows are known only after day 0. | correct | hint; known day against day 0 |
| l9-knows-the-answer | screens[2].hints[2].text | `volume_next` is known on day 21 and `ret_m10_p10` on day 10. Both use days inside the label window. | correct | hint; known day against day 0 |
| l9-knows-the-answer | screens[2].feedback.correct | Both use days inside the label window. | correct | feedback; known day against day 0 |
| l9-knows-the-answer | screens[2].feedback.generic | Not quite right. Keep a feature only if its known day is 0 or earlier. | correct | feedback; known day against day 0 |
| l9-knows-the-answer | screens[2].feedback.byKey.old | Short interest from day −3 is old news by day 0. Old data is allowed; only data after day 0 leaks. | correct | feedback line read against its key; known day against day 0 |
| l9-knows-the-answer | screens[2].feedback.byKey.r5 | Short interest from day −3 is old news by day 0. Old data is allowed; only data after day 0 leaks. | correct | feedback line read against its key; known day against day 0 |
| l9-knows-the-answer | screens[2].feedback.byKey.r1 | `vol_20d` ends on day 0, the day you predict. Data up to and including day 0 is allowed. | correct | feedback line read against its key; known day against day 0 |
| l9-knows-the-answer | screens[2].feedback.byKey.r0 | Momentum ends a month before day 0. It is known in time. | correct | feedback line read against its key; known day against day 0 |
| l9-knows-the-answer | screens[2].feedback.byKey.r3 | The price on day 0 and the last reported earnings are both known on day 0. | correct | feedback line read against its key; known day against day 0 |
| l9-knows-the-answer | screens[2].feedback.byKey.r4 | Revisions up to day 0 are known on day 0. | correct | feedback line read against its key; known day against day 0 |
| l9-knows-the-answer | screens[2].feedback.byKey.r7 | Market value on day 0 is known on day 0. | correct | feedback line read against its key; known day against day 0 |
| l9-knows-the-answer | screens[2].feedback.byKey.r2 | You left out `volume_next`. It sums volume over days 1 to 21, the label's own window. | correct | feedback line read against its key; known day against day 0 |
| l9-knows-the-answer | screens[2].feedback.byKey.r6 | You left out `ret_m10_p10`. Days 1 to 10 of its window are days of the label. | correct | feedback line read against its key; known day against day 0 |
| l9-knows-the-answer | screens[2].explain.text | `volume_next` is built from days 1 to 21 and `ret_m10_p10` from days 1 to 10 of the label. A feature comput... | correct | explain; known day against day 0 |
| l9-knows-the-answer | screens[2].explain.canvas | canvas: figure, values read into the checks | correct | explain; known day against day 0 |
| l9-knows-the-answer | screens[3].prose | Put the check in code. A feature store keeps, for each feature, the day its value is first known. A feature... | correct | graded; mutants first fail test 1 |
| l9-knows-the-answer | screens[3].canvas | canvas: console figure, values read into the checks | correct | graded; mutants first fail test 1 |
| l9-knows-the-answer | screens[3].question | Complete `known_at` so it returns the usable feature names, sorted. | correct | graded; mutants first fail test 1 |
| l9-knows-the-answer | screens[3].widget.starter | code starter (7 lines) | correct | starter fails (grade-all --code); graded; mutants first fail test 1 |
| l9-knows-the-answer | screens[3].widget.solution | code solution (8 lines) | correct | model solution passes every test; graded; mutants first fail test 1 |
| l9-knows-the-answer | screens[3].widget.tests | 7 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; graded; mutants first fail test 1 |
| l9-knows-the-answer | screens[3].widget.mutants | test 1: strict < drops features known on the day; test 1: names not sorted | correct | mutants first fail at the stated test (grade-all --code); graded; mutants first fail test 1 |
| l9-knows-the-answer | screens[3].widget.how | Check runs 7 hidden tests. Each compares your list with the expected one using ==, so the order matters. Pu... | correct | key; graded; mutants first fail test 1 |
| l9-knows-the-answer | screens[3].hints[0].text | Which features have a known day no later than `label_time`? | correct | hint; graded; mutants first fail test 1 |
| l9-knows-the-answer | screens[3].hints[1].text | A feature known on the prediction day itself is allowed: compare with `<=`. | correct | hint; graded; mutants first fail test 1 |
| l9-knows-the-answer | screens[3].hints[2].text | `sorted(n for n, t in feature_time.items() if t <= label_time)`. | correct | hint; graded; mutants first fail test 1 |
| l9-knows-the-answer | screens[3].feedback.correct | Six of the eight features pass; `volume_next` and `ret_m10_p10` do not. | correct | feedback; graded; mutants first fail test 1 |
| l9-knows-the-answer | screens[3].feedback.generic | Some tests failed. Keep names whose day is at most `label_time`, then sort them. | correct | feedback; graded; mutants first fail test 1 |
| l9-knows-the-answer | screens[3].feedback.byKey.test-1 | Six of the eight features pass. Keep those known on day 0 itself (use `<=`), and return the names sorted. | correct | feedback line read against its key; graded; mutants first fail test 1 |
| l9-knows-the-answer | screens[3].explain.text | The check is one comparison per feature: `t <= label_time`. It is only as good as the times in the store. T... | correct | explain; graded; mutants first fail test 1 |
| l9-knows-the-answer | screens[4].prose | `vol_20d` passed the check: its row is stamped day 0. But a stamp says when a row was written, not what wen... | correct | pandas rolling(center=True); graded; mutants first fail tests 2 and 5 |
| l9-knows-the-answer | screens[4].canvas | canvas: Two 21-day windows for the value stamped day 0. | correct | pandas rolling(center=True); graded; mutants first fail tests 2 and 5 |
| l9-knows-the-answer | screens[4].question | Complete `centred_vs_trailing` so both columns are rolling standard deviations of daily returns over `w` days. | correct | pandas rolling(center=True); graded; mutants first fail tests 2 and 5 |
| l9-knows-the-answer | screens[4].widget.starter | code starter (8 lines) | correct | starter fails (grade-all --code); pandas rolling(center=True); graded; mutants first fail tests 2 and 5 |
| l9-knows-the-answer | screens[4].widget.solution | code solution (8 lines) | correct | model solution passes every test; pandas rolling(center=True); graded; mutants first fail tests 2 and 5 |
| l9-knows-the-answer | screens[4].widget.tests | 8 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; pandas rolling(center=True); graded; mutants first fail tests 2 and 5 |
| l9-knows-the-answer | screens[4].widget.mutants | test 2: centred column without center=True; test 5: min_periods fills the last rows | correct | mutants first fail at the stated test (grade-all --code); pandas rolling(center=True); graded; mutants first fail tests 2 and 5 |
| l9-knows-the-answer | screens[4].widget.how | Check runs 8 hidden tests on price paths from `make_prices(seed, n)`, which is already defined, and one sho... | correct | key; pandas rolling(center=True); graded; mutants first fail tests 2 and 5 |
| l9-knows-the-answer | screens[4].hints[0].text | Both columns are `r.rolling(w).std()`; one needs one extra argument. | correct | hint; pandas rolling(center=True); graded; mutants first fail tests 2 and 5 |
| l9-knows-the-answer | screens[4].hints[1].text | Pass `center=True` to the centred one. | correct | hint; pandas rolling(center=True); graded; mutants first fail tests 2 and 5 |
| l9-knows-the-answer | screens[4].hints[2].text | `trailing = r.rolling(w).std()` and `centred = r.rolling(w, center=True).std()`. | correct | hint; pandas rolling(center=True); graded; mutants first fail tests 2 and 5 |
| l9-knows-the-answer | screens[4].feedback.correct | The centred column is the trailing one moved $w // 2$ days earlier. | correct | feedback; pandas rolling(center=True); graded; mutants first fail tests 2 and 5 |
| l9-knows-the-answer | screens[4].feedback.generic | Some tests failed. Both columns are `rolling(w).std()` of `r`; only the centred one passes `center=True`. | correct | feedback; pandas rolling(center=True); graded; mutants first fail tests 2 and 5 |
| l9-knows-the-answer | screens[4].feedback.byKey.test-2 | Your centred value on day 10 is not centred. Pass `center=True` so the window sits around day $t$. | correct | feedback line read against its key; pandas rolling(center=True); graded; mutants first fail tests 2 and 5 |
| l9-knows-the-answer | screens[4].feedback.byKey.test-5 | Your centred column has values in its last 10 rows. A centred window needs future days, so those rows stay ... | correct | feedback line read against its key; pandas rolling(center=True); graded; mutants first fail tests 2 and 5 |
| l9-knows-the-answer | screens[4].explain.text | At day 40 the centred 21-day window uses days 30 to 50, ten of them after day 40. The column's end gives it... | correct | explain; pandas rolling(center=True); graded; mutants first fail tests 2 and 5 |
| l9-knows-the-answer | screens[4].explain.canvas | canvas: figure, values read into the checks | correct | explain; pandas rolling(center=True); graded; mutants first fail tests 2 and 5 |
| l9-knows-the-answer | screens[5].prose | Firms restate earnings: after an accounting review this one cut two quarters in March 2021. The database be... | correct | point-in-time data (Kaufman, Rosset and Perlich (2012), leakage; ESL 7.10.2) |
| l9-knows-the-answer | screens[5].canvas | canvas: table figure, values read into the checks | correct | point-in-time data (Kaufman, Rosset and Perlich (2012), leakage; ESL 7.10.2) |
| l9-knows-the-answer | screens[5].question | Tap every row the model could have seen on 1 March 2020. | correct | point-in-time data (Kaufman, Rosset and Perlich (2012), leakage; ESL 7.10.2) |
| l9-knows-the-answer | screens[5].widget.answer | ["r0", "r2"] | correct | key; point-in-time data (Kaufman, Rosset and Perlich (2012), leakage; ESL 7.10.2) |
| l9-knows-the-answer | screens[5].widget.wrong[0] | restated: ['r1', 'r3'] | correct | slip value recomputed from its named mistake; point-in-time data (Kaufman, Rosset and Perlich (2012), leakage; ESL 7.10.2) |
| l9-knows-the-answer | screens[5].widget.wrong[1] | all-q: ['r0', 'r1', 'r2', 'r3'] | correct | slip value recomputed from its named mistake; point-in-time data (Kaufman, Rosset and Perlich (2012), leakage; ESL 7.10.2) |
| l9-knows-the-answer | screens[5].hints[0].text | Compare each Published date with 1 March 2020. | correct | hint; point-in-time data (Kaufman, Rosset and Perlich (2012), leakage; ESL 7.10.2) |
| l9-knows-the-answer | screens[5].hints[1].text | Two rows were published before the prediction date. | correct | hint; point-in-time data (Kaufman, Rosset and Perlich (2012), leakage; ESL 7.10.2) |
| l9-knows-the-answer | screens[5].hints[2].text | The first reports of Q3 and Q4 2019 came out in November 2019 and February 2020. The restatements came a ye... | correct | hint; point-in-time data (Kaufman, Rosset and Perlich (2012), leakage; ESL 7.10.2) |
| l9-knows-the-answer | screens[5].feedback.correct | On 1 March 2020 the model knew 42p and 47p. | correct | feedback; point-in-time data (Kaufman, Rosset and Perlich (2012), leakage; ESL 7.10.2) |
| l9-knows-the-answer | screens[5].feedback.generic | Not quite right. Keep the rows whose Published date is before 1 March 2020. | correct | feedback; point-in-time data (Kaufman, Rosset and Perlich (2012), leakage; ESL 7.10.2) |
| l9-knows-the-answer | screens[5].feedback.byKey.restated | You picked today's corrected numbers. They were published in March 2021, a year after the prediction. | correct | feedback line read against its key; point-in-time data (Kaufman, Rosset and Perlich (2012), leakage; ESL 7.10.2) |
| l9-knows-the-answer | screens[5].feedback.byKey.all-q | You kept every version of Q3 and Q4. The restated rows were published in 2021. | correct | feedback line read against its key; point-in-time data (Kaufman, Rosset and Perlich (2012), leakage; ESL 7.10.2) |
| l9-knows-the-answer | screens[5].feedback.byKey.r1 | The restatement of Q3 was published on 12 March 2021, after the prediction. | correct | feedback line read against its key; point-in-time data (Kaufman, Rosset and Perlich (2012), leakage; ESL 7.10.2) |
| l9-knows-the-answer | screens[5].feedback.byKey.r3 | The restatement of Q4 was published on 12 March 2021, after the prediction. | correct | feedback line read against its key; point-in-time data (Kaufman, Rosset and Perlich (2012), leakage; ESL 7.10.2) |
| l9-knows-the-answer | screens[5].feedback.byKey.r4 | Q1 2020 results came out on 6 May 2020, after the prediction. | correct | feedback line read against its key; point-in-time data (Kaufman, Rosset and Perlich (2012), leakage; ESL 7.10.2) |
| l9-knows-the-answer | screens[5].explain.text | On 1 March 2020 the model knew 42p and 47p. A database of today's numbers would hand it 31p and 39p a year ... | correct | explain; point-in-time data (Kaufman, Rosset and Perlich (2012), leakage; ESL 7.10.2) |
| l9-knows-the-answer | screens[5].explain.canvas | canvas: figure, values read into the checks | correct | explain; point-in-time data (Kaufman, Rosset and Perlich (2012), leakage; ESL 7.10.2) |
| l9-knows-the-answer | screens[6].prose | How much does a leak flatter a score? `make_leak(seed)` builds 600 share-months. `X_clean` holds momentum a... | correct | graded (l9.s6.solution); 0.221 / 0.023 = 9.6 |
| l9-knows-the-answer | screens[6].canvas | canvas: table figure, values read into the checks | correct | graded (l9.s6.solution); 0.221 / 0.023 = 9.6 |
| l9-knows-the-answer | screens[6].question | Complete `leak_score_gap`: fit on the first `n_train` rows of each matrix, and return both test $R^2$ values. | correct | graded (l9.s6.solution); 0.221 / 0.023 = 9.6 |
| l9-knows-the-answer | screens[6].widget.starter | code starter (9 lines) | correct | starter fails (grade-all --code); graded (l9.s6.solution); 0.221 / 0.023 = 9.6 |
| l9-knows-the-answer | screens[6].widget.solution | code solution (10 lines) | correct | model solution passes every test; graded (l9.s6.solution); 0.221 / 0.023 = 9.6 |
| l9-knows-the-answer | screens[6].widget.tests | 5 hidden tests | correct | hidden tests, run by grade-all --code and the native harness; graded (l9.s6.solution); 0.221 / 0.023 = 9.6 |
| l9-knows-the-answer | screens[6].widget.how | Check runs 5 hidden tests on datasets from `make_leak(seed, n)`, which is already defined. Each compares yo... | correct | key; graded (l9.s6.solution); 0.221 / 0.023 = 9.6 |
| l9-knows-the-answer | screens[6].hints[0].text | Fit on rows `[:n_train]` and score on rows `[n_train:]`. | correct | hint; graded (l9.s6.solution); 0.221 / 0.023 = 9.6 |
| l9-knows-the-answer | screens[6].hints[1].text | `LinearRegression().fit(X[:n_train], y[:n_train])` gives the model. | correct | hint; graded (l9.s6.solution); 0.221 / 0.023 = 9.6 |
| l9-knows-the-answer | screens[6].hints[2].text | Then `model.score(X[n_train:], y[n_train:])` is the test $R^2$. | correct | hint; graded (l9.s6.solution); 0.221 / 0.023 = 9.6 |
| l9-knows-the-answer | screens[6].feedback.correct | On seed 3 the clean model scores 0.023 and the leaky one 0.221. | correct | feedback; graded (l9.s6.solution); 0.221 / 0.023 = 9.6 |
| l9-knows-the-answer | screens[6].feedback.generic | Some tests failed. Fit each model on `X[:n_train]`, `y[:n_train]`, then score it on the rows after `n_train`. | correct | feedback; graded (l9.s6.solution); 0.221 / 0.023 = 9.6 |
| l9-knows-the-answer | screens[6].feedback.byKey.test-1 | Your scores differ from 0.023 and 0.221 on seed 3. Check that you score on `X[n_train:]`, the rows the fit ... | correct | feedback line read against its key; graded (l9.s6.solution); 0.221 / 0.023 = 9.6 |
| l9-knows-the-answer | screens[6].explain.text | On seed 3 the honest model scores a test $R^2$ of 0.023: small, like a real monthly signal. The leaky one s... | correct | explain; graded (l9.s6.solution); 0.221 / 0.023 = 9.6 |
| l9-knows-the-answer | screens[7].prose | A colleague adds one feature: each share's average next-month return. The returns are pure noise, yet the t... | correct | rho = 1/6, hit rate 0.553; MC 0.5530 (l9.s7.mc.target-encode) |
| l9-knows-the-answer | screens[7].canvas | canvas: console figure, values read into the checks | correct | rho = 1/6, hit rate 0.553; MC 0.5530 (l9.s7.mc.target-encode) |
| l9-knows-the-answer | screens[7].question | What explains the 55%? | correct | rho = 1/6, hit rate 0.553; MC 0.5530 (l9.s7.mc.target-encode) |
| l9-knows-the-answer | screens[7].widget.options[0].text | KEY: Each share's average includes the row's own label | correct | key; rho = 1/6, hit rate 0.553; MC 0.5530 (l9.s7.mc.target-encode) |
| l9-knows-the-answer | screens[7].widget.options[1].text | Nothing: the time split makes the test honest | correct | key; rho = 1/6, hit rate 0.553; MC 0.5530 (l9.s7.mc.target-encode) |
| l9-knows-the-answer | screens[7].widget.options[1].why | You trusted the time split. The groupby ran over all 36 months first, so every test row's feature held its ... | correct | wrong option; rho = 1/6, hit rate 0.553; MC 0.5530 (l9.s7.mc.target-encode) |
| l9-knows-the-answer | screens[7].widget.options[2].text | Shares that did well keep doing well | correct | key; rho = 1/6, hit rate 0.553; MC 0.5530 (l9.s7.mc.target-encode) |
| l9-knows-the-answer | screens[7].widget.options[2].why | You read it as momentum. The returns are pure noise, so there is no persistence to find. | correct | wrong option; rho = 1/6, hit rate 0.553; MC 0.5530 (l9.s7.mc.target-encode) |
| l9-knows-the-answer | screens[7].widget.options[3].text | Overfitting: one number per share is too many | correct | key; rho = 1/6, hit rate 0.553; MC 0.5530 (l9.s7.mc.target-encode) |
| l9-knows-the-answer | screens[7].widget.options[3].why | Overfitting would lower the test score. Here the test score rose, so the test rows were helped. | correct | wrong option; rho = 1/6, hit rate 0.553; MC 0.5530 (l9.s7.mc.target-encode) |
| l9-knows-the-answer | screens[7].hints[0].text | Which months went into each share's average? | correct | hint; rho = 1/6, hit rate 0.553; MC 0.5530 (l9.s7.mc.target-encode) |
| l9-knows-the-answer | screens[7].hints[1].text | The groupby saw all 36 months, the 12 test months included. | correct | hint; rho = 1/6, hit rate 0.553; MC 0.5530 (l9.s7.mc.target-encode) |
| l9-knows-the-answer | screens[7].hints[2].text | A test row's `stock_avg` is the mean of 36 labels, one of which is its own. | correct | hint; rho = 1/6, hit rate 0.553; MC 0.5530 (l9.s7.mc.target-encode) |
| l9-knows-the-answer | screens[7].feedback.correct | The feature was built before the split, from every label. | correct | feedback; rho = 1/6, hit rate 0.553; MC 0.5530 (l9.s7.mc.target-encode) |
| l9-knows-the-answer | screens[7].feedback.generic | Not quite right. Ask which labels went into `stock_avg` for a test row. | correct | feedback; rho = 1/6, hit rate 0.553; MC 0.5530 (l9.s7.mc.target-encode) |
| l9-knows-the-answer | screens[7].feedback.byKey.split | You trusted the time split. The groupby ran over all 36 months first, so every test row's feature already h... | correct | feedback line read against its key; rho = 1/6, hit rate 0.553; MC 0.5530 (l9.s7.mc.target-encode) |
| l9-knows-the-answer | screens[7].explain.text | A test row's average covers 36 labels, one its own, so it correlates with the label at about $1/\sqrt{36} =... | correct | explain; rho = 1/6, hit rate 0.553; MC 0.5530 (l9.s7.mc.target-encode) |
| l9-knows-the-answer | screens[7].explain.canvas | canvas: figure, values read into the checks | correct | explain; rho = 1/6, hit rate 0.553; MC 0.5530 (l9.s7.mc.target-encode) |
| l9-knows-the-answer | screens[8].prose | Every check you made is one rule. For a prediction made at time $t$, keep feature $x_j$ only if $$\text{kno... | correct | known(x) <= t |
| l9-knows-the-answer | screens[8].question | A feature `eps_ttm` is stamped day 0, but uses earnings restated on day 300. May a day-0 prediction use it? | correct | known(x) <= t |
| l9-knows-the-answer | screens[8].widget.options[0].text | KEY: No: its inputs are known only on day 300 | correct | key; known(x) <= t |
| l9-knows-the-answer | screens[8].widget.options[1].text | Yes: it is stamped day 0 | correct | key; known(x) <= t |
| l9-knows-the-answer | screens[8].widget.options[1].why | You trusted the stamp. The rule asks when the inputs existed, and the restated earnings existed only on day... | correct | wrong option; known(x) <= t |
| l9-knows-the-answer | screens[8].widget.options[2].text | Yes, if the restatement was small | correct | key; known(x) <= t |
| l9-knows-the-answer | screens[8].widget.options[2].why | Size does not make a leak safe. Even a 1-day overlap lifted a noise hit rate to 51.6%. | correct | wrong option; known(x) <= t |
| l9-knows-the-answer | screens[8].widget.options[3].text | Only in the test period | correct | key; known(x) <= t |
| l9-knows-the-answer | screens[8].widget.options[3].why | The test period is exactly where a leak does its damage. Use the version first published by day 0. | correct | wrong option; known(x) <= t |
| l9-knows-the-answer | screens[8].feedback.correct | Use the version that was published by day 0. | correct | feedback; known(x) <= t |
| l9-knows-the-answer | screens[8].feedback.generic | Not quite right. Ask when the inputs to the value existed. | correct | feedback; known(x) <= t |
| l9-knows-the-answer | screens[8].feedback.byKey.stamp | You trusted the stamp. The rule asks when the inputs existed: day 300. | correct | feedback line read against its key; known(x) <= t |
| l9-knows-the-answer | screens[8].explain.text | $\text{known}(\texttt{eps\_ttm}) = 300 > 0$, so it fails the rule. Point-in-time data keeps the first-publi... | correct | explain; known(x) <= t |
| l9-knows-the-answer | screens[9].prose | A note pitches a daily model for 300 UK shares. It calls tomorrow's direction right 64% of the time over 20... | correct | audit the dominant feature first |
| l9-knows-the-answer | screens[9].canvas | canvas: bars figure, values read into the checks | correct | audit the dominant feature first |
| l9-knows-the-answer | screens[9].question | What do you ask first? | correct | audit the dominant feature first |
| l9-knows-the-answer | screens[9].widget.options[0].text | KEY: When is `big_move_flag` known, and what is it built from? | correct | key; audit the dominant feature first |
| l9-knows-the-answer | screens[9].widget.options[1].text | Does the hit rate hold over a longer test? | correct | key; audit the dominant feature first |
| l9-knows-the-answer | screens[9].widget.options[1].why | A longer test runs the same leak for longer. Ask what the feature contains before testing it again. | correct | wrong option; audit the dominant feature first |
| l9-knows-the-answer | screens[9].widget.options[2].text | How large can the position be while it works? | correct | key; audit the dominant feature first |
| l9-knows-the-answer | screens[9].widget.options[2].why | You moved to sizing before checking the score. A leak trades badly at any size. | correct | wrong option; audit the dominant feature first |
| l9-knows-the-answer | screens[9].widget.options[3].text | Which model would score even higher? | correct | key; audit the dominant feature first |
| l9-knows-the-answer | screens[9].widget.options[3].why | You went looking for more score. A suspicious score needs an audit, not a bigger model. | correct | wrong option; audit the dominant feature first |
| l9-knows-the-answer | screens[9].hints[0].text | Which number in the note breaks the desk's rule? | correct | hint; audit the dominant feature first |
| l9-knows-the-answer | screens[9].hints[1].text | The rule says 64% is a bug until proved otherwise. Which feature would you audit? | correct | hint; audit the dominant feature first |
| l9-knows-the-answer | screens[9].hints[2].text | Ask for the known time and the inputs of the feature with 80% of the importance. | correct | hint; audit the dominant feature first |
| l9-knows-the-answer | screens[9].feedback.correct | Audit the dominant feature before anything else. | correct | feedback; audit the dominant feature first |
| l9-knows-the-answer | screens[9].feedback.generic | Not quite right. A 64% daily hit rate is a bug until proved otherwise; start with the dominant feature. | correct | feedback; audit the dominant feature first |
| l9-knows-the-answer | screens[9].feedback.byKey.longer | A longer test runs the same leak for longer. Ask when `big_move_flag` is known first. | correct | feedback line read against its key; audit the dominant feature first |
| l9-knows-the-answer | screens[9].explain.text | In this note the flag is set when a share moves more than 3% on the label day itself. Dropped, the model's ... | correct | explain; audit the dominant feature first |
| l9-knows-the-answer | screens[9].explain.canvas | canvas: figure, values read into the checks | correct | explain; audit the dominant feature first |
| l9-knows-the-answer | summary.ideas | ["A test score far too good, with one feature doing most of the work, is the signature of a leak.", "For ea... | correct | summary of the screens above |
| l9-knows-the-answer | summary.formula.name | Known-at rule | correct | summary of the screens above |
| l9-knows-the-answer | summary.formula.tex | \text{use } x_j \text{ at } t \iff \text{known}(x_j) \le t | correct | summary of the screens above |
| l9-knows-the-answer | summary.formula.note | known is when the inputs existed, not when the row was written. | correct | summary of the screens above |
| l9-knows-the-answer | summary.trap | Trusting a time split when a feature, like a groupby mean of the target, was built from all rows first. | correct | summary of the screens above |
| l9-knows-the-answer | quiz[0].prose | A trailing 20-day return should end on day 0, but a bug ends it on day 1. On pure noise the hit rate become... | correct | 1.6 points from one day of overlap |
| l9-knows-the-answer | quiz[0].question | Is a leak this small safe to keep? | correct | 1.6 points from one day of overlap |
| l9-knows-the-answer | quiz[0].widget.options[0].text | KEY: No: it adds 1.6 points from nothing and looks like a believable signal | correct | key; 1.6 points from one day of overlap |
| l9-knows-the-answer | quiz[0].widget.options[1].text | Yes: 1.6 points is too small to matter | correct | key; 1.6 points from one day of overlap |
| l9-knows-the-answer | quiz[0].widget.options[1].why | You judged the leak by its size. Small edges are what real signals look like, so this one would be believed... | correct | wrong option; 1.6 points from one day of overlap |
| l9-knows-the-answer | quiz[0].widget.options[2].text | Yes, unless 51.6% is statistically significant | correct | key; 1.6 points from one day of overlap |
| l9-knows-the-answer | quiz[0].widget.options[2].why | Significance does not cure a leak. With enough rows it would be significant, and still false. | correct | wrong option; 1.6 points from one day of overlap |
| l9-knows-the-answer | quiz[0].widget.options[3].text | Yes: it will keep working live | correct | key; 1.6 points from one day of overlap |
| l9-knows-the-answer | quiz[0].widget.options[3].why | Live, day 1 is not known on day 0, so the 1.6 points vanish. | correct | wrong option; 1.6 points from one day of overlap |
| l9-knows-the-answer | quiz[0].feedback.correct | A small leak is the dangerous kind: it is believable. | correct | feedback; 1.6 points from one day of overlap |
| l9-knows-the-answer | quiz[0].feedback.generic | Not quite right. Ask whether the 1.6 points would exist live. | correct | feedback; 1.6 points from one day of overlap |
| l9-knows-the-answer | quiz[0].feedback.byKey.small | You judged the leak by its size. A 51.6% hit rate is what a real signal looks like, so it would be believed. | correct | feedback line read against its key; 1.6 points from one day of overlap |
| l9-knows-the-answer | quiz[0].explain.text | Live, day 1 is not known on day 0, so the 1.6 points vanish. Big leaks get caught by the too-good test; sma... | correct | explain; 1.6 points from one day of overlap |
| l9-knows-the-answer | quiz[1].prose | Edge case. A feature holds tomorrow's rainfall in Reykjavik. It uses future data, but has nothing to do wit... | correct | future data unrelated to the label |
| l9-knows-the-answer | quiz[1].question | What does it do, and what do you do with it? | correct | future data unrelated to the label |
| l9-knows-the-answer | quiz[1].widget.options[0].text | KEY: It barely moves the score, but remove it: the pipeline reads future data | correct | key; future data unrelated to the label |
| l9-knows-the-answer | quiz[1].widget.options[1].text | Keep it: it cannot help, so it cannot leak | correct | key; future data unrelated to the label |
| l9-knows-the-answer | quiz[1].widget.options[1].why | You judged by the effect on this score. The pipeline still reads data from after the prediction, and the ne... | correct | wrong option; future data unrelated to the label |
| l9-knows-the-answer | quiz[1].widget.options[2].text | It inflates the score like any leak | correct | key; future data unrelated to the label |
| l9-knows-the-answer | quiz[1].widget.options[2].why | Future data inflates a score only if it relates to the label. Rainfall in Iceland does not. | correct | wrong option; future data unrelated to the label |
| l9-knows-the-answer | quiz[1].widget.options[3].text | Lag the label by a day to match it | correct | key; future data unrelated to the label |
| l9-knows-the-answer | quiz[1].widget.options[3].why | Moving the label changes the question being asked. Remove the feature instead. | correct | wrong option; future data unrelated to the label |
| l9-knows-the-answer | quiz[1].feedback.correct | Harmless to the score, still wrong practice. | correct | feedback; future data unrelated to the label |
| l9-knows-the-answer | quiz[1].feedback.generic | Not quite right. Separate what it does to the score from what it says about the pipeline. | correct | feedback; future data unrelated to the label |
| l9-knows-the-answer | quiz[1].feedback.byKey.keep | You judged by the effect on this score. A pipeline that reads tomorrow's data will one day read something t... | correct | feedback line read against its key; future data unrelated to the label |
| l9-knows-the-answer | quiz[1].explain.text | Future data inflates a score only when it relates to the label, so this one costs little. But it proves the... | correct | explain; future data unrelated to the label |
| l9-knows-the-answer | quiz[2].prose | A volatility feature uses `rolling(21, center=True)`. The prediction is made at the close of day 0; the lab... | correct | window -10 to 10 holds label days 1 to 10 |
| l9-knows-the-answer | quiz[2].question | How many days of the label does the day-0 value contain? | correct | window -10 to 10 holds label days 1 to 10 |
| l9-knows-the-answer | quiz[2].widget.answer | 10 | correct | key; window -10 to 10 holds label days 1 to 10 |
| l9-knows-the-answer | quiz[2].widget.accept | 10 exactly: the window is days −10 to 10. | correct | key; window -10 to 10 holds label days 1 to 10 |
| l9-knows-the-answer | quiz[2].widget.wrong[0] | all: 21 | correct | slip value recomputed from its named mistake; window -10 to 10 holds label days 1 to 10 |
| l9-knows-the-answer | quiz[2].widget.wrong[1] | eleven: 11 | correct | slip value recomputed from its named mistake; window -10 to 10 holds label days 1 to 10 |
| l9-knows-the-answer | quiz[2].widget.wrong[2] | none: 0 | correct | slip value recomputed from its named mistake; window -10 to 10 holds label days 1 to 10 |
| l9-knows-the-answer | quiz[2].feedback.correct | Ten days: the window runs from day −10 to day 10. | correct | feedback; window -10 to 10 holds label days 1 to 10 |
| l9-knows-the-answer | quiz[2].feedback.generic | Not quite right. A centred window of 21 days has 10 days on each side of day 0. | correct | feedback; window -10 to 10 holds label days 1 to 10 |
| l9-knows-the-answer | quiz[2].feedback.byKey.all | That is the whole label. A centred 21-day window reaches only 10 days past day 0. | correct | feedback line read against its key; window -10 to 10 holds label days 1 to 10 |
| l9-knows-the-answer | quiz[2].feedback.byKey.eleven | You counted day 0 as a label day. The label starts on day 1. | correct | feedback line read against its key; window -10 to 10 holds label days 1 to 10 |
| l9-knows-the-answer | quiz[2].feedback.byKey.none | The value is stamped day 0, but its window reaches 10 days ahead. | correct | feedback line read against its key; window -10 to 10 holds label days 1 to 10 |
| l9-knows-the-answer | quiz[2].explain.text | A centred 21-day window is days −10 to 10: ten days on each side of day 0. Days 1 to 10 belong to the label. | correct | explain; window -10 to 10 holds label days 1 to 10 |
| l9-knows-the-answer | quiz[3].prose | A 2015 to 2019 backtest uses `in_ftse_2024`: 1 if the share is in the FTSE 100 in 2024. | correct | look-ahead in index membership |
| l9-knows-the-answer | quiz[3].question | Does it leak? | correct | look-ahead in index membership |
| l9-knows-the-answer | quiz[3].widget.options[0].text | KEY: Yes: being in the index in 2024 rewards shares that rose after 2015 | correct | key; look-ahead in index membership |
| l9-knows-the-answer | quiz[3].widget.options[1].text | No: index membership is public information | correct | key; look-ahead in index membership |
| l9-knows-the-answer | quiz[3].widget.options[1].why | It is public in 2024. In 2015 nobody knew which shares would be in the 2024 index. | correct | wrong option; look-ahead in index membership |
| l9-knows-the-answer | quiz[3].widget.options[2].text | No: membership changes slowly | correct | key; look-ahead in index membership |
| l9-knows-the-answer | quiz[3].widget.options[2].why | Slow change still changes. Shares that fell out by 2024 are exactly the ones that did badly. | correct | wrong option; look-ahead in index membership |
| l9-knows-the-answer | quiz[3].widget.options[3].text | Only for small shares | correct | key; look-ahead in index membership |
| l9-knows-the-answer | quiz[3].widget.options[3].why | The flag leaks for every share: it records how each one did after 2015. | correct | wrong option; look-ahead in index membership |
| l9-knows-the-answer | quiz[3].feedback.correct | The flag records the future it is meant to predict. | correct | feedback; look-ahead in index membership |
| l9-knows-the-answer | quiz[3].feedback.generic | Not quite right. Ask when the 2024 membership list was known. | correct | feedback; look-ahead in index membership |
| l9-knows-the-answer | quiz[3].feedback.byKey.static | It is public now. In 2015 the 2024 index did not exist yet. | correct | feedback line read against its key; look-ahead in index membership |
| l9-knows-the-answer | quiz[3].explain.text | Shares join a large-cap index by rising and leave it by falling. A 2024 flag in a 2015 backtest knows which... | correct | explain; look-ahead in index membership |
| problems-1 | items[0].prose | An insurer predicts the log cost of household claims from 1,152 settled claims, one row per claim and in no... | correct | sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[0].question | How many test claims bring the sd of the test MSE down to 0.03? | correct | sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[0].widget.answer | 288 | correct | key; sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[0].widget.wrong[0] | unsquared: 800 | correct | slip value recomputed from its named mistake; sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[0].widget.wrong[1] | no-two: 144 | correct | slip value recomputed from its named mistake; sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[0].feedback.correct | $0.36\sqrt{2/n} = 0.03$ gives $0.1296 \times 2/n = 0.0009$, so $n = 288$. | correct | feedback; sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[0].feedback.generic | Not quite. Solve $0.36\sqrt{2/n} = 0.03$ for $n$, squaring both sides first. | correct | feedback; sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[0].feedback.byKey.unsquared | You squared the root but not the 0.36 in front. Squaring $0.36\sqrt{2/n}$ gives $0.1296 \times 2/n$. | correct | feedback line read against its key; sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[0].feedback.byKey.no-two | You dropped the 2 under the root. The variance of a squared normal error is $2\sigma^4$. | correct | feedback line read against its key; sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[0].explain.text | Squaring gives $0.1296 \times 2/n = 0.0009$, so $n = 0.2592/0.0009 = 288$. Halving the sd again would take ... | correct | explain; sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[1].question | Part 1 holds back 288 test claims. The other 864 are split 3 to 1 into training and validation. How many cl... | correct | sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[1].widget.answer | 648 | correct | key; sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[1].widget.wrong[0] | validation: 216 | correct | slip value recomputed from its named mistake; sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[1].widget.wrong[1] | all-rest: 864 | correct | slip value recomputed from its named mistake; sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[1].feedback.correct | The training rows fit the coefficients: $\tfrac34 \times 864 = 648$, leaving 216 to choose between models. | correct | feedback; sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[1].feedback.generic | Not quite. Take the 288 test claims off 1,152, then three quarters of the rest. | correct | feedback; sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[1].feedback.byKey.validation | 216 is the validation slice. Validation rows choose between models; the training rows fit them. | correct | feedback line read against its key; sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[1].feedback.byKey.all-rest | 864 is training and validation together. A quarter of it is kept back to choose between models. | correct | feedback line read against its key; sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[1].explain.text | $1152 - 288 = 864$ claims remain, and three quarters of them, 648, are training rows. The 216 validation ro... | correct | explain; sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[2].question | A colleague would rather test every claim once. She runs shuffled 4-fold cross-validation on all 1,152 clai... | correct | sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[2].widget.answer | 864 | correct | key; sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[2].widget.wrong[0] | test-fold: 288 | correct | slip value recomputed from its named mistake; sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[2].widget.wrong[1] | all: 1152 | correct | slip value recomputed from its named mistake; sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[2].feedback.correct | Each fold holds out $1152/4 = 288$ claims, as many as part 1's test set, and fits on the other 864. | correct | feedback; sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[2].feedback.generic | Not quite. Each round holds one fold of four out and fits on the rest. | correct | feedback; sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[2].feedback.byKey.test-fold | 288 is the size of each test fold. The model fits on the other three folds. | correct | feedback line read against its key; sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[2].feedback.byKey.all | A fold's model never sees its own test claims, so it fits on three folds, not all four. | correct | feedback line read against its key; sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[2].explain.text | Four folds of 288 cover the 1,152 claims. Each claim is tested once, by a model fitted on 864. Each test fo... | correct | explain; sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[3].question | Twelve of the 1,152 claims are flood claims. With plain shuffled folds of 288, what is the chance that a gi... | correct | sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[3].widget.answer | 0.031073 | correct | key; sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[3].widget.wrong[0] | independent: 0.0317 | correct | slip value recomputed from its named mistake; sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[3].feedback.correct | All 12 must land among the other 864 claims: $\binom{864}{12}/\binom{1152}{12} \approx 0.0311$. | correct | feedback; sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[3].feedback.generic | Not quite. Count the ways all 12 flood claims fall outside the fold, over all the ways they can fall. | correct | feedback; sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[3].feedback.byKey.independent | $0.75^{12} = 0.0317$ lets each flood claim miss the fold with chance 0.75 every time. Each miss leaves one ... | correct | feedback line read against its key; sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[3].explain.text | The product $\tfrac{864}{1152} \times \tfrac{863}{1151} \times \dots \times \tfrac{853}{1141}$ is about 0.0... | correct | explain; sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[4].question | Two given folds both hold none with chance about 0.00023. Using 0.0311 from part 4, what is the chance that... | correct | sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[4].widget.answer | 0.1229 | correct | key; sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[4].widget.wrong[0] | union: 0.1243 | correct | slip value recomputed from its named mistake; sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[4].widget.wrong[1] | independent-folds: 0.1187 | correct | slip value recomputed from its named mistake; sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[4].widget.wrong[2] | carried: 0.1254 | correct | slip value recomputed from its named mistake; sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[4].feedback.correct | $4 \times 0.0311 - 6 \times 0.00023 \approx 0.123$: about one run in eight has a fold with no flood claim. | correct | feedback; sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[4].feedback.generic | Not quite. Add the four single-fold chances, then take off the six pairs of folds counted twice. | correct | feedback; sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[4].feedback.byKey.union | You added the four chances and stopped. A run where two folds both miss is counted twice, so take off the 6... | correct | feedback line read against its key; sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[4].feedback.byKey.independent-folds | You treated the four folds as independent. They share the same 12 flood claims, so use inclusion and exclus... | correct | feedback line read against its key; sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[4].feedback.byKey.carried | You carried $0.75^{12} = 0.0317$ from the shortcut in part 4. With the exact 0.0311 the answer is about 0.123. | correct | feedback line read against its key; sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[0].parts[4].explain.text | Inclusion and exclusion gives $4(0.0311) - 6(0.00023) = 0.123$, and the three-fold term is negligible. The ... | correct | explain; sd formula, hypergeometric 0.031073, pair 0.00023, union 0.1229 (p1.flood) |
| problems-1 | items[1].prose | A dealer predicts the resale price of used vans, in £ thousands, from 1,430 past sales, one row per van. It... | correct | mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[0].question | At $\alpha = 3$ the five fold MSEs are 1.84, 2.11, 1.97, 2.26 and 1.92. What is the CV estimate? Give 2 dec... | correct | mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[0].widget.answer | 2.02 | correct | key; mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[0].widget.wrong[0] | median: 1.97 | correct | slip value recomputed from its named mistake; mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[0].widget.wrong[1] | by-four: 2.525 | correct | slip value recomputed from its named mistake; mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[0].feedback.correct | $(1.84 + 2.11 + 1.97 + 2.26 + 1.92)/5 = 10.10/5 = 2.02$. | correct | feedback; mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[0].feedback.generic | Not quite. The CV estimate is the plain mean of the five fold MSEs. | correct | feedback; mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[0].feedback.byKey.median | 1.97 is the middle fold. The CV estimate averages all five. | correct | feedback line read against its key; mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[0].feedback.byKey.by-four | You divided 10.10 by 4. There are five folds, so divide by 5. | correct | feedback line read against its key; mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[0].explain.text | Each fold's MSE comes from a model that never saw that fold. Their mean, 2.02, estimates the recipe's error... | correct | explain; mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[1].question | Using the mean 2.02 from part 1, what is the sd of the five fold MSEs? Divide by 5, as `np.std` does, and g... | correct | mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[1].widget.answer | 0.14873 | correct | key; mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[1].widget.wrong[0] | ddof-one: 0.1663 | correct | slip value recomputed from its named mistake; mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[1].widget.wrong[1] | variance: 0.0221 | correct | slip value recomputed from its named mistake; mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[1].feedback.correct | The squared deviations add to 0.1106, so the sd is $\sqrt{0.1106/5} = \sqrt{0.02212} \approx 0.149$. | correct | feedback; mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[1].feedback.generic | Not quite. Square each fold's distance from 2.02, average the squares over 5, then take the root. | correct | feedback; mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[1].feedback.byKey.ddof-one | You divided by 4, as a sample sd does. `np.std` divides by $k = 5$, which gives 0.149. | correct | feedback line read against its key; mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[1].feedback.byKey.variance | 0.0221 is the variance. Take its square root. | correct | feedback line read against its key; mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[1].explain.text | The deviations are $-0.18, 0.09, -0.05, 0.24$ and $-0.10$, whose squares add to 0.1106. Over 5 that is 0.02... | correct | explain; mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[2].question | The one-standard-error rule adds the best setting's sd to its mean, and $\alpha = 3$ has the lowest mean. U... | correct | mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[2].widget.answer | 2.169 | correct | key; mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[2].widget.wrong[0] | ddof-limit: 2.186 | correct | slip value recomputed from its named mistake; mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[2].widget.wrong[1] | se: 2.087 | correct | slip value recomputed from its named mistake; mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[2].feedback.correct | $2.02 + 0.149 = 2.169$. | correct | feedback; mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[2].feedback.generic | Not quite. Add the best setting's own fold sd to its mean. | correct | feedback; mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[2].feedback.byKey.ddof-limit | You added the sd that divides by 4, 0.166. With the 0.149 of part 2 the limit is 2.169. | correct | feedback line read against its key; mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[2].feedback.byKey.se | You divided the sd by $\sqrt 5$. Folds share training rows, so the plain fold sd is the yardstick. | correct | feedback line read against its key; mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[2].explain.text | Every setting whose mean is at or below 2.169 is within fold noise of the best. The rule then takes the sim... | correct | explain; mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[3].question | At $\alpha = 0.3$, 1, 10, 30 and 100 the means are 2.05, 2.03, 2.12, 2.18 and 2.31. Using the limit 2.169, ... | correct | mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[3].widget.answer | 10 | correct | key; mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[3].widget.wrong[0] | best: 3 | correct | slip value recomputed from its named mistake; mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[3].widget.wrong[1] | carried: 30 | correct | slip value recomputed from its named mistake; mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[3].feedback.correct | The means 2.05, 2.03, 2.02 and 2.12 sit under 2.169, and the largest $\alpha$ among them is 10. | correct | feedback; mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[3].feedback.generic | Not quite. Keep the settings whose mean is at or below 2.169, then take the largest $\alpha$. | correct | feedback; mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[3].feedback.byKey.best | $\alpha = 3$ has the best mean. The rule moves to the most shrunk setting still within one sd of it. | correct | feedback line read against its key; mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[3].feedback.byKey.carried | $\alpha = 30$ scores 2.18, above 2.169, so it fails. Only the sd that divides by 4 would let it in, with a ... | correct | feedback line read against its key; mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[3].explain.text | $\alpha = 10$ at 2.12 is inside the limit, and $\alpha = 30$ at 2.18 is just outside it. For ridge a larger... | correct | explain; mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[4].question | The search refits $\alpha = 10$ on the 1,140 training sales and scores it once on the 290 locked sales: MSE... | correct | mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[4].widget.answer | 1500 | correct | key; mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[4].widget.wrong[0] | mse-as-price: 2250 | correct | slip value recomputed from its named mistake; mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[4].widget.wrong[1] | cv-mean: 1460 | correct | slip value recomputed from its named mistake; mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[4].feedback.correct | $\sqrt{2.25} = 1.5$ thousand pounds: a typical miss of about £1,500 a van. | correct | feedback; mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[4].feedback.generic | Not quite. The MSE is in squared £ thousands: take its root, then turn thousands into pounds. | correct | feedback; mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[4].feedback.byKey.mse-as-price | You read the MSE itself as £ thousands. It is in squared units, so take the root: 1.5, or £1,500. | correct | feedback line read against its key; mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[4].feedback.byKey.cv-mean | That is the root of $\alpha = 10$'s CV mean, 2.12, from the folds that chose it. The locked test score, 2.2... | correct | feedback line read against its key; mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[1].parts[4].explain.text | The test sales took no part in fitting or choosing, so 2.25 is the honest number. Its root, 1.5, is £1,500 ... | correct | explain; mean 2.02, sd 0.1487, limit 2.169, alpha 10, root 1.5 (p1.van) |
| problems-1 | items[2].prose | A lender predicts the arrears of 640 small-business accounts, one row per account. A pipeline adds polynomi... | correct | 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[0].question | How many model fits does a plain 6-fold grid search of the 18 settings make, the refit included? | correct | 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[0].widget.answer | 109 | correct | key; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[0].widget.wrong[0] | no-refit: 108 | correct | slip value recomputed from its named mistake; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[0].widget.wrong[1] | one-knob: 37 | correct | slip value recomputed from its named mistake; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[0].feedback.correct | $6 \times 18 = 108$ fits in the folds, plus one refit of the winner: 109. | correct | feedback; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[0].feedback.generic | Not quite. Every setting is fitted once in every fold, then the winner is refitted. | correct | feedback; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[0].feedback.byKey.no-refit | You left out the refit of the winner on all the training rows. | correct | feedback line read against its key; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[0].feedback.byKey.one-knob | You counted the 6 penalties only. Each penalty is tried at 3 degrees: 18 settings. | correct | feedback line read against its key; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[0].explain.text | Each of the 18 settings is fitted in each of the 6 folds: 108 fits. The winner's refit makes 109, and that ... | correct | explain; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[1].question | Nested CV runs part 1's search inside each of 4 outer folds. Using 109 fits per search, how many fits does ... | correct | 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[1].widget.answer | 436 | correct | key; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[1].widget.wrong[0] | no-refits: 432 | correct | slip value recomputed from its named mistake; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[1].widget.wrong[1] | added: 113 | correct | slip value recomputed from its named mistake; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[1].feedback.correct | Each of the 4 outer training sets gets its own 109-fit search: $4 \times 109 = 436$. | correct | feedback; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[1].feedback.generic | Not quite. Use $K(K_{\text{in}}G + 1)$ with $K = 4$, $K_{\text{in}} = 6$ and $G = 18$. | correct | feedback; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[1].feedback.byKey.no-refits | 432 counts only the inner fits. Each outer fold then refits its own winner, so add 4. | correct | feedback line read against its key; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[1].feedback.byKey.added | You added the outer folds to the search. The whole search runs again inside every outer fold, so multiply. | correct | feedback line read against its key; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[1].explain.text | $K(K_{\text{in}}G + 1) = 4 \times (6 \times 18 + 1) = 436$, four times the plain search. For ridge on 640 a... | correct | explain; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[2].question | How many accounts does each inner-loop fit of the nested run train on? | correct | 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[2].widget.answer | 400 | correct | key; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[2].widget.wrong[0] | outer: 480 | correct | slip value recomputed from its named mistake; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[2].widget.wrong[1] | all-inner: 533.33 | correct | slip value recomputed from its named mistake; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[2].feedback.correct | An outer training set holds $\tfrac34 \times 640 = 480$ accounts, and an inner fit uses $\tfrac56$ of them:... | correct | feedback; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[2].feedback.generic | Not quite. Take 3 of the 4 outer folds, then 5 of 6 inner folds of what is left. | correct | feedback; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[2].feedback.byKey.outer | 480 is an outer training set. The inner loop holds back one of its six folds. | correct | feedback line read against its key; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[2].feedback.byKey.all-inner | You took $\tfrac56$ of all 640. The inner loop only ever sees an outer training set of 480. | correct | feedback line read against its key; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[2].explain.text | The inner loop cuts each outer training set of 480 into six folds of 80 and fits on 400. The outer fold of ... | correct | explain; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[3].question | On older accounts, ridge's MSE after fitting on $n$ accounts runs close to $0.33 + 40/n$. Nested CV scores ... | correct | 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[3].widget.answer | 0.02083 | correct | key; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[3].widget.wrong[0] | inner: 0.0375 | correct | slip value recomputed from its named mistake; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[3].widget.wrong[1] | inner-outer: 0.01667 | correct | slip value recomputed from its named mistake; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[3].widget.wrong[2] | carried: 0.0125 | correct | slip value recomputed from its named mistake; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[3].widget.wrong[3] | level: 0.41333 | correct | slip value recomputed from its named mistake; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[3].feedback.correct | $40/480 - 40/640 = 0.0833 - 0.0625 = 0.0208$; the 0.33 cancels. | correct | feedback; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[3].feedback.generic | Not quite. Put 480 and 640 into $40/n$ and subtract. | correct | feedback; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[3].feedback.byKey.inner | 400 is an inner fit. Each outer fold is scored by the refit on its 480 accounts. | correct | feedback line read against its key; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[3].feedback.byKey.inner-outer | You compared the inner fit with the outer refit. The deployed model sees all 640 accounts. | correct | feedback line read against its key; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[3].feedback.byKey.carried | 533 is $\tfrac56$ of 640, part 3's slip. An outer training set holds $\tfrac34 \times 640 = 480$. | correct | feedback line read against its key; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[3].explain.text | Nested CV scores models that saw 480 accounts, while the model card describes one fitted on 640. On this cu... | correct | explain; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[4].question | With $K$ outer folds each outer training set holds $\tfrac{K-1}{K} \times 640$ accounts, and part 4's overs... | correct | 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[4].widget.answer | 1090 | correct | key; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[4].widget.wrong[0] | nine-folds: 981 | correct | slip value recomputed from its named mistake; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[4].widget.wrong[1] | no-refits: 1080 | correct | slip value recomputed from its named mistake; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[4].widget.wrong[2] | added: 119 | correct | slip value recomputed from its named mistake; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[4].feedback.correct | $0.0625/8 \approx 0.0078$ misses at $K = 9$; $0.0625/9 \approx 0.0069$ meets it at $K = 10$. Then $10 \time... | correct | feedback; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[4].feedback.generic | Not quite. Find the smallest $K$ with $0.0625/(K-1) \le 0.007$, then run the 109-fit search once per outer ... | correct | feedback; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[4].feedback.byKey.nine-folds | Nine outer folds leave $0.0625/8 \approx 0.0078$, above 0.007. Ten are the fewest that meet it. | correct | feedback line read against its key; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[4].feedback.byKey.no-refits | That drops the winner's refit from each of the 10 searches: $10 \times 109$, not $10 \times 108$. | correct | feedback line read against its key; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[4].feedback.byKey.added | 119 is 10 plus 109. The whole search runs inside each of the 10 outer folds: $10 \times 109$. | correct | feedback line read against its key; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[2].parts[4].explain.text | Ten outer folds give each scored model 576 of the 640 accounts. Its score then sits nearer the deployed mod... | correct | explain; 109, 436, 400, 1/48, K = 10 (p1.arrears) |
| problems-1 | items[3].prose | A letting agency tests a model of monthly rents, in £100s, on 3,000 flats, one row per flat. A consultant r... | correct | 0.046765, E min of 16 = -1.766, 0.727, 10.2%, 3,899 (p1.rent, p1.rent.fpc) |
| problems-1 | items[3].parts[0].question | Each split tests 600 flats. Using $\text{sd} \approx \sigma^2\sqrt{2/n}$, what is the sd of one split's tes... | correct | 0.046765, E min of 16 = -1.766, 0.727, 10.2%, 3,899 (p1.rent, p1.rent.fpc) |
| problems-1 | items[3].parts[0].widget.answer | 0.046765 | correct | key; 0.046765, E min of 16 = -1.766, 0.727, 10.2%, 3,899 (p1.rent, p1.rent.fpc) |
| problems-1 | items[3].parts[0].widget.wrong[0] | all-flats: 0.0209 | correct | slip value recomputed from its named mistake; 0.046765, E min of 16 = -1.766, 0.727, 10.2%, 3,899 (p1.rent, p1.rent.fpc) |
| problems-1 | items[3].parts[0].widget.wrong[1] | sigma: 0.052 | correct | slip value recomputed from its named mistake; 0.046765, E min of 16 = -1.766, 0.727, 10.2%, 3,899 (p1.rent, p1.rent.fpc) |
| problems-1 | items[3].parts[0].widget.wrong[2] | no-two: 0.0331 | correct | slip value recomputed from its named mistake; 0.046765, E min of 16 = -1.766, 0.727, 10.2%, 3,899 (p1.rent, p1.rent.fpc) |
| problems-1 | items[3].parts[0].feedback.correct | $0.81\sqrt{2/600} = 0.81 \times 0.05774 \approx 0.0468$. | correct | feedback; 0.046765, E min of 16 = -1.766, 0.727, 10.2%, 3,899 (p1.rent, p1.rent.fpc) |
| problems-1 | items[3].parts[0].feedback.generic | Not quite. Put $\sigma^2 = 0.81$ and $n = 600$ into $\sigma^2\sqrt{2/n}$. | correct | feedback; 0.046765, E min of 16 = -1.766, 0.727, 10.2%, 3,899 (p1.rent, p1.rent.fpc) |
| problems-1 | items[3].parts[0].feedback.byKey.all-flats | You used all 3,000 flats. Only the 600 test flats are averaged in a test MSE. | correct | feedback line read against its key; 0.046765, E min of 16 = -1.766, 0.727, 10.2%, 3,899 (p1.rent, p1.rent.fpc) |
| problems-1 | items[3].parts[0].feedback.byKey.sigma | You put $\sigma = 0.9$ in front. The formula multiplies by $\sigma^2 = 0.81$. | correct | feedback line read against its key; 0.046765, E min of 16 = -1.766, 0.727, 10.2%, 3,899 (p1.rent, p1.rent.fpc) |
| problems-1 | items[3].parts[0].feedback.byKey.no-two | You left out the 2 under the root: $\text{Var}(e^2) = 2\sigma^4$. | correct | feedback line read against its key; 0.046765, E min of 16 = -1.766, 0.727, 10.2%, 3,899 (p1.rent, p1.rent.fpc) |
| problems-1 | items[3].parts[0].explain.text | $\sqrt{2/600} = 0.05774$, so one split's test MSE has sd about 0.0468 around 0.81. That spread is what the ... | correct | explain; 0.046765, E min of 16 = -1.766, 0.727, 10.2%, 3,899 (p1.rent, p1.rent.fpc) |
| problems-1 | items[3].parts[1].question | Treat the 16 test scores as independent normal draws: the smallest of 16 sits on average 1.766 sds below th... | correct | 0.046765, E min of 16 = -1.766, 0.727, 10.2%, 3,899 (p1.rent, p1.rent.fpc) |
| problems-1 | items[3].parts[1].widget.answer | 0.72735 | correct | key; 0.046765, E min of 16 = -1.766, 0.727, 10.2%, 3,899 (p1.rent, p1.rent.fpc) |
| problems-1 | items[3].parts[1].widget.wrong[0] | worst: 0.8926 | correct | slip value recomputed from its named mistake; 0.046765, E min of 16 = -1.766, 0.727, 10.2%, 3,899 (p1.rent, p1.rent.fpc) |
| problems-1 | items[3].parts[1].widget.wrong[1] | carried: 0.7731 | correct | slip value recomputed from its named mistake; 0.046765, E min of 16 = -1.766, 0.727, 10.2%, 3,899 (p1.rent, p1.rent.fpc) |
| problems-1 | items[3].parts[1].feedback.correct | $0.81 - 1.766 \times 0.0468 = 0.81 - 0.0826 \approx 0.727$. | correct | feedback; 0.046765, E min of 16 = -1.766, 0.727, 10.2%, 3,899 (p1.rent, p1.rent.fpc) |
| problems-1 | items[3].parts[1].feedback.generic | Not quite. Start at 0.81 and step 1.766 sds down. | correct | feedback; 0.046765, E min of 16 = -1.766, 0.727, 10.2%, 3,899 (p1.rent, p1.rent.fpc) |
| problems-1 | items[3].parts[1].feedback.byKey.worst | You stepped up. The lowest MSE of 16 sits below the mean, not above it. | correct | feedback line read against its key; 0.046765, E min of 16 = -1.766, 0.727, 10.2%, 3,899 (p1.rent, p1.rent.fpc) |
| problems-1 | items[3].parts[1].feedback.byKey.carried | You carried the sd for 3,000 flats, 0.0209. With 600 test flats it is 0.0468. | correct | feedback line read against its key; 0.046765, E min of 16 = -1.766, 0.727, 10.2%, 3,899 (p1.rent, p1.rent.fpc) |
| problems-1 | items[3].parts[1].explain.text | Read as 16 independent draws, the best sits near 0.727, about 0.083 below a typical split. Resplits of the ... | correct | explain; 0.046765, E min of 16 = -1.766, 0.727, 10.2%, 3,899 (p1.rent, p1.rent.fpc) |
| problems-1 | items[3].parts[2].question | Using 0.727 from part 2, by what share of the honest 0.81 does the reported score flatter the model? Give a... | correct | 0.046765, E min of 16 = -1.766, 0.727, 10.2%, 3,899 (p1.rent, p1.rent.fpc) |
| problems-1 | items[3].parts[2].widget.answer | 0.1022 | correct | key; 0.046765, E min of 16 = -1.766, 0.727, 10.2%, 3,899 (p1.rent, p1.rent.fpc) |
| problems-1 | items[3].parts[2].widget.wrong[0] | by-best: 0.1142 | correct | slip value recomputed from its named mistake; 0.046765, E min of 16 = -1.766, 0.727, 10.2%, 3,899 (p1.rent, p1.rent.fpc) |
| problems-1 | items[3].parts[2].widget.wrong[1] | gap: 0.083 | correct | slip value recomputed from its named mistake; 0.046765, E min of 16 = -1.766, 0.727, 10.2%, 3,899 (p1.rent, p1.rent.fpc) |
| problems-1 | items[3].parts[2].feedback.correct | $(0.81 - 0.727)/0.81 = 0.083/0.81 \approx 10.2\%$. | correct | feedback; 0.046765, E min of 16 = -1.766, 0.727, 10.2%, 3,899 (p1.rent, p1.rent.fpc) |
| problems-1 | items[3].parts[2].feedback.generic | Not quite. Divide the gap by the honest 0.81. | correct | feedback; 0.046765, E min of 16 = -1.766, 0.727, 10.2%, 3,899 (p1.rent, p1.rent.fpc) |
| problems-1 | items[3].parts[2].feedback.byKey.by-best | You divided by 0.727. Measure the flattery against the honest score, 0.81. | correct | feedback line read against its key; 0.046765, E min of 16 = -1.766, 0.727, 10.2%, 3,899 (p1.rent, p1.rent.fpc) |
| problems-1 | items[3].parts[2].feedback.byKey.gap | 0.083 is the gap in MSE units. As a share of 0.81 it is 10.2%. | correct | feedback line read against its key; 0.046765, E min of 16 = -1.766, 0.727, 10.2%, 3,899 (p1.rent, p1.rent.fpc) |
| problems-1 | items[3].parts[2].explain.text | Picking the luckiest of 16 seeds makes the model look 10.2% better than it is. The same arithmetic measures... | correct | explain; 0.046765, E min of 16 = -1.766, 0.727, 10.2%, 3,899 (p1.rent, p1.rent.fpc) |
| problems-1 | items[3].parts[3].question | That share is $1.766\,\sigma^2\sqrt{2/n}/\sigma^2 = 1.766\sqrt{2/n}$. How many test flats would bring it un... | correct | 0.046765, E min of 16 = -1.766, 0.727, 10.2%, 3,899 (p1.rent, p1.rent.fpc) |
| problems-1 | items[3].parts[3].widget.answer | 3899 | correct | key; 0.046765, E min of 16 = -1.766, 0.727, 10.2%, 3,899 (p1.rent, p1.rent.fpc) |
| problems-1 | items[3].parts[3].widget.wrong[0] | no-two: 1950 | correct | slip value recomputed from its named mistake; 0.046765, E min of 16 = -1.766, 0.727, 10.2%, 3,899 (p1.rent, p1.rent.fpc) |
| problems-1 | items[3].parts[3].widget.wrong[1] | unsquared: 89 | correct | slip value recomputed from its named mistake; 0.046765, E min of 16 = -1.766, 0.727, 10.2%, 3,899 (p1.rent, p1.rent.fpc) |
| problems-1 | items[3].parts[3].feedback.correct | $n > 2(1.766/0.04)^2 = 2 \times 1949.2 = 3898.4$, so 3,899 flats, more than the agency has. | correct | feedback; 0.046765, E min of 16 = -1.766, 0.727, 10.2%, 3,899 (p1.rent, p1.rent.fpc) |
| problems-1 | items[3].parts[3].feedback.generic | Not quite. Solve $1.766\sqrt{2/n} = 0.04$ for $n$ and round up. | correct | feedback; 0.046765, E min of 16 = -1.766, 0.727, 10.2%, 3,899 (p1.rent, p1.rent.fpc) |
| problems-1 | items[3].parts[3].feedback.byKey.no-two | You dropped the 2 under the root. $n = 2 \times (1.766/0.04)^2$. | correct | feedback line read against its key; 0.046765, E min of 16 = -1.766, 0.727, 10.2%, 3,899 (p1.rent, p1.rent.fpc) |
| problems-1 | items[3].parts[3].feedback.byKey.unsquared | You did not square. $\sqrt{2/n} = 0.04/1.766$, so square both sides before solving for $n$. | correct | feedback line read against its key; 0.046765, E min of 16 = -1.766, 0.727, 10.2%, 3,899 (p1.rent, p1.rent.fpc) |
| problems-1 | items[3].parts[3].explain.text | Even 3,899 test flats, more than the agency has, would leave the bias near 4%. The bias comes from choosing... | correct | explain; 0.046765, E min of 16 = -1.766, 0.727, 10.2%, 3,899 (p1.rent, p1.rent.fpc) |
| problems-2 | items[0].prose | A gas utility forecasts each day's demand above the seasonal norm, in GWh, for one region. It has 1,400 day... | correct | ACF 26/52, TimeSeriesSplit(6) on 1,400, pooled 6760/1275 (p2.gas) |
| problems-2 | items[0].parts[0].question | Six days of a cold snap read 2, 4, 8, 9, 10 and 9 GWh. What is their lag-1 autocorrelation $\hat\rho(1)$? G... | correct | ACF 26/52, TimeSeriesSplit(6) on 1,400, pooled 6760/1275 (p2.gas) |
| problems-2 | items[0].parts[0].widget.answer | 0.5 | correct | key; ACF 26/52, TimeSeriesSplit(6) on 1,400, pooled 6760/1275 (p2.gas) |
| problems-2 | items[0].parts[0].widget.wrong[0] | pearson: 0.869 | correct | slip value recomputed from its named mistake; ACF 26/52, TimeSeriesSplit(6) on 1,400, pooled 6760/1275 (p2.gas) |
| problems-2 | items[0].parts[0].widget.wrong[1] | averaged: 0.6 | correct | slip value recomputed from its named mistake; ACF 26/52, TimeSeriesSplit(6) on 1,400, pooled 6760/1275 (p2.gas) |
| problems-2 | items[0].parts[0].feedback.correct | The mean is 7, the deviations are $-5, -3, 1, 2, 3, 2$, and $\hat\rho(1) = 26/52 = 0.5$. | correct | feedback; ACF 26/52, TimeSeriesSplit(6) on 1,400, pooled 6760/1275 (p2.gas) |
| problems-2 | items[0].parts[0].feedback.generic | Not quite. Multiply each deviation from the mean by the next day's, add, and divide by the sum of squared d... | correct | feedback; ACF 26/52, TimeSeriesSplit(6) on 1,400, pooled 6760/1275 (p2.gas) |
| problems-2 | items[0].parts[0].feedback.byKey.pearson | You took the correlation of the five pairs, each with its own mean. $\hat\rho(1)$ uses one mean for all six... | correct | feedback line read against its key; ACF 26/52, TimeSeriesSplit(6) on 1,400, pooled 6760/1275 (p2.gas) |
| problems-2 | items[0].parts[0].feedback.byKey.averaged | You divided the five products by 5 and the six squares by 6. The formula divides one sum by the other: $26/... | correct | feedback line read against its key; ACF 26/52, TimeSeriesSplit(6) on 1,400, pooled 6760/1275 (p2.gas) |
| problems-2 | items[0].parts[0].explain.text | Neighbouring deviations multiply to $15 - 3 + 2 + 6 + 6 = 26$, and the squares add to 52, so $\hat\rho(1) =... | correct | explain; ACF 26/52, TimeSeriesSplit(6) on 1,400, pooled 6760/1275 (p2.gas) |
| problems-2 | items[0].parts[1].question | With $\hat\rho(1) = 0.5$, the utility keeps time order and walks forward with `TimeSeriesSplit(n_splits=6)`... | correct | ACF 26/52, TimeSeriesSplit(6) on 1,400, pooled 6760/1275 (p2.gas) |
| problems-2 | items[0].parts[1].widget.answer | 1200 | correct | key; ACF 26/52, TimeSeriesSplit(6) on 1,400, pooled 6760/1275 (p2.gas) |
| problems-2 | items[0].parts[1].widget.wrong[0] | block: 200 | correct | slip value recomputed from its named mistake; ACF 26/52, TimeSeriesSplit(6) on 1,400, pooled 6760/1275 (p2.gas) |
| problems-2 | items[0].parts[1].widget.wrong[1] | six-pieces: 1167 | correct | slip value recomputed from its named mistake; ACF 26/52, TimeSeriesSplit(6) on 1,400, pooled 6760/1275 (p2.gas) |
| problems-2 | items[0].parts[1].feedback.correct | Test blocks are $\lfloor 1400/7 \rfloor = 200$ days, so the last starts on day 1,200 and trains on days 0 t... | correct | feedback; ACF 26/52, TimeSeriesSplit(6) on 1,400, pooled 6760/1275 (p2.gas) |
| problems-2 | items[0].parts[1].feedback.generic | Not quite. `TimeSeriesSplit` cuts blocks of $\lfloor n/(k + 1) \rfloor$ days and trains each fold on everyt... | correct | feedback; ACF 26/52, TimeSeriesSplit(6) on 1,400, pooled 6760/1275 (p2.gas) |
| problems-2 | items[0].parts[1].feedback.byKey.block | 200 is the length of each test block. The last fold trains on all the days before its block. | correct | feedback line read against its key; ACF 26/52, TimeSeriesSplit(6) on 1,400, pooled 6760/1275 (p2.gas) |
| problems-2 | items[0].parts[1].feedback.byKey.six-pieces | You cut 1,400 into 6 blocks of 233. `TimeSeriesSplit` uses $k + 1 = 7$ pieces of 200. | correct | feedback line read against its key; ACF 26/52, TimeSeriesSplit(6) on 1,400, pooled 6760/1275 (p2.gas) |
| problems-2 | items[0].parts[1].explain.text | The first test block starts at $1400 - 6 \times 200 = 200$ and the last at 1,200. The expanding window grow... | correct | explain; ACF 26/52, TimeSeriesSplit(6) on 1,400, pooled 6760/1275 (p2.gas) |
| problems-2 | items[0].parts[2].question | The six 200-day blocks score MSEs of 5.2, 4.6, 4.4, 4.9, 6.1 and 5.6. Since then 75 new days have scored 8.... | correct | ACF 26/52, TimeSeriesSplit(6) on 1,400, pooled 6760/1275 (p2.gas) |
| problems-2 | items[0].parts[2].widget.answer | 5.30196 | correct | key; ACF 26/52, TimeSeriesSplit(6) on 1,400, pooled 6760/1275 (p2.gas) |
| problems-2 | items[0].parts[2].widget.wrong[0] | seven-mean: 5.5429 | correct | slip value recomputed from its named mistake; ACF 26/52, TimeSeriesSplit(6) on 1,400, pooled 6760/1275 (p2.gas) |
| problems-2 | items[0].parts[2].widget.wrong[1] | six-only: 5.1333 | correct | slip value recomputed from its named mistake; ACF 26/52, TimeSeriesSplit(6) on 1,400, pooled 6760/1275 (p2.gas) |
| problems-2 | items[0].parts[2].feedback.correct | The total squared error is $200 \times 30.8 + 75 \times 8.0 = 6760$, and $6760/1275 \approx 5.30$. | correct | feedback; ACF 26/52, TimeSeriesSplit(6) on 1,400, pooled 6760/1275 (p2.gas) |
| problems-2 | items[0].parts[2].feedback.generic | Not quite. Turn each block's MSE back into a total, add the totals, and divide by all 1,275 days. | correct | feedback; ACF 26/52, TimeSeriesSplit(6) on 1,400, pooled 6760/1275 (p2.gas) |
| problems-2 | items[0].parts[2].feedback.byKey.seven-mean | A plain mean of seven scores lets the 75-day block count as much as a 200-day one. Use totals: 6,760 over 1... | correct | feedback line read against its key; ACF 26/52, TimeSeriesSplit(6) on 1,400, pooled 6760/1275 (p2.gas) |
| problems-2 | items[0].parts[2].feedback.byKey.six-only | Your total stops at the six blocks. Add the newest days' $75 \times 8.0 = 600$ and divide by 1,275. | correct | feedback line read against its key; ACF 26/52, TimeSeriesSplit(6) on 1,400, pooled 6760/1275 (p2.gas) |
| problems-2 | items[0].parts[2].explain.text | Each block adds its days times its MSE, 6,760 in all, and over 1,275 days that is 5.30. It sits between the... | correct | explain; ACF 26/52, TimeSeriesSplit(6) on 1,400, pooled 6760/1275 (p2.gas) |
| problems-2 | items[0].parts[3].question | Shuffled 5-fold CV on the same days gave an MSE of 2.12. Using the joined 5.30, how many times larger is th... | correct | ACF 26/52, TimeSeriesSplit(6) on 1,400, pooled 6760/1275 (p2.gas) |
| problems-2 | items[0].parts[3].widget.answer | 2.5 | correct | key; ACF 26/52, TimeSeriesSplit(6) on 1,400, pooled 6760/1275 (p2.gas) |
| problems-2 | items[0].parts[3].widget.wrong[0] | inverted: 0.4 | correct | slip value recomputed from its named mistake; ACF 26/52, TimeSeriesSplit(6) on 1,400, pooled 6760/1275 (p2.gas) |
| problems-2 | items[0].parts[3].widget.wrong[1] | carried: 2.6146 | correct | slip value recomputed from its named mistake; ACF 26/52, TimeSeriesSplit(6) on 1,400, pooled 6760/1275 (p2.gas) |
| problems-2 | items[0].parts[3].widget.wrong[2] | difference: 3.18 | correct | slip value recomputed from its named mistake; ACF 26/52, TimeSeriesSplit(6) on 1,400, pooled 6760/1275 (p2.gas) |
| problems-2 | items[0].parts[3].feedback.correct | $5.30/2.12 = 2.50$: walking forward shows two and a half times the shuffled error. | correct | feedback; ACF 26/52, TimeSeriesSplit(6) on 1,400, pooled 6760/1275 (p2.gas) |
| problems-2 | items[0].parts[3].feedback.generic | Not quite. Divide the walk-forward error by the shuffled one. | correct | feedback; ACF 26/52, TimeSeriesSplit(6) on 1,400, pooled 6760/1275 (p2.gas) |
| problems-2 | items[0].parts[3].feedback.byKey.inverted | You divided the shuffled error by the honest one. Put the walk-forward 5.30 on top. | correct | feedback line read against its key; ACF 26/52, TimeSeriesSplit(6) on 1,400, pooled 6760/1275 (p2.gas) |
| problems-2 | items[0].parts[3].feedback.byKey.carried | You carried the plain mean of seven blocks, 5.54. The joined 5.30 gives 2.50. | correct | feedback line read against its key; ACF 26/52, TimeSeriesSplit(6) on 1,400, pooled 6760/1275 (p2.gas) |
| problems-2 | items[0].parts[3].feedback.byKey.difference | You subtracted the two errors. A ratio is asked for: divide 5.30 by 2.12. | correct | feedback line read against its key; ACF 26/52, TimeSeriesSplit(6) on 1,400, pooled 6760/1275 (p2.gas) |
| problems-2 | items[0].parts[3].explain.text | Shuffled folds let the moving averages find each test day's neighbours, whose demand is nearly the same. Th... | correct | explain; ACF 26/52, TimeSeriesSplit(6) on 1,400, pooled 6760/1275 (p2.gas) |
| problems-2 | items[1].prose | A desk predicts each share's 15-day forward return from features that average the last 30 days, days $t - 2... | correct | 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[0].question | Take a block in the middle of the data, starting on row $s$. How many training rows just before it have lab... | correct | 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[0].widget.answer | 14 | correct | key; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[0].widget.wrong[0] | horizon: 15 | correct | slip value recomputed from its named mistake; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[0].widget.wrong[1] | both-sides: 28 | correct | slip value recomputed from its named mistake; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[0].feedback.correct | $h - 1 = 14$: rows $s - 14$ to $s - 1$ reach into the test labels, while row $s - 15$ stops at day $s$. | correct | feedback; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[0].feedback.generic | Not quite. A label over the next $h$ days overlaps the test labels for $h - 1$ rows before the block. | correct | feedback; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[0].feedback.byKey.horizon | The 15th row back, $s - 15$, has a label that ends on day $s$. The test labels begin on day $s + 1$, so tha... | correct | feedback line read against its key; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[0].feedback.byKey.both-sides | 28 counts both sides of the block. The question asks about the rows before it. | correct | feedback line read against its key; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[0].explain.text | Row $s - 1$ has 14 of its 15 label days inside the test labels, row $s - 2$ has 13, and so on down to 1. Pu... | correct | explain; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[1].question | The block ends on row $e - 1$. For how many rows after it does the 30-day average still contain a day from ... | correct | 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[1].widget.answer | 29 | correct | key; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[1].widget.wrong[0] | window: 30 | correct | slip value recomputed from its named mistake; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[1].widget.wrong[1] | none: 0 | correct | slip value recomputed from its named mistake; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[1].feedback.correct | Row $e + 28$ looks back to day $e - 1$, the last test day, while row $e + 29$ starts at day $e$: 29 rows. | correct | feedback; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[1].feedback.generic | Not quite. Find the last row after the block whose window still reaches back into it. | correct | feedback; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[1].feedback.byKey.window | The 30th row after the block, $e + 29$, averages days $e$ to $e + 29$, none of them in the block. So 29 row... | correct | feedback line read against its key; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[1].feedback.byKey.none | Rows after the block are later, but their moving averages reach back into the test days. | correct | feedback line read against its key; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[1].explain.text | Rows $e$ to $e + 28$ average at least one test day, so their features were built from the test period. The ... | correct | explain; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[2].question | Purge 14 rows on each side, then embargo 29 more after the block. How many rows train the model for that mi... | correct | 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[2].widget.answer | 1063 | correct | key; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[2].widget.wrong[0] | no-embargo: 1092 | correct | slip value recomputed from its named mistake; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[2].widget.wrong[1] | horizon: 1061 | correct | slip value recomputed from its named mistake; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[2].widget.wrong[2] | block-only: 1120 | correct | slip value recomputed from its named mistake; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[2].feedback.correct | $1260 - 140 - 14 - 14 - 29 = 1063$. | correct | feedback; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[2].feedback.generic | Not quite. Start from 1,260 and take off the 140-row block, both purges of 14 and the embargo of 29. | correct | feedback; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[2].feedback.byKey.no-embargo | You left out the embargo of 29 rows after the block. | correct | feedback line read against its key; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[2].feedback.byKey.horizon | 1,061 purges the full horizon, 15 rows, on each side. A 15-day label overlaps on 14. | correct | feedback line read against its key; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[2].feedback.byKey.block-only | 1,120 is $1260 - 140$, the test block alone. The overlapping labels and the embargo go too. | correct | feedback line read against its key; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[2].explain.text | Purge and embargo cost 57 rows beyond the block, so 1,063 rows train each middle fold. The last 14 embargoe... | correct | explain; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[3].question | Instead the desk walks forward with `TimeSeriesSplit(n_splits=8, test_size=140, gap=14)`. Counting days fro... | correct | 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[3].widget.answer | 125 | correct | key; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[3].widget.wrong[0] | no-gap: 139 | correct | slip value recomputed from its named mistake; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[3].widget.wrong[1] | horizon-gap: 124 | correct | slip value recomputed from its named mistake; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[3].widget.wrong[2] | embargo: 96 | correct | slip value recomputed from its named mistake; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[3].feedback.correct | Fold 1 tests from day $1260 - 8 \times 140 = 140$. The gap drops days 126 to 139, so training ends on day 125. | correct | feedback; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[3].feedback.generic | Not quite. Find the first test day, then step back past the gap of 14. | correct | feedback; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[3].feedback.byKey.no-gap | 139 ignores the gap. Days 126 to 139 are dropped. | correct | feedback line read against its key; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[3].feedback.byKey.horizon-gap | You stepped back 15 days. `gap=14` is $h - 1$, the purge. | correct | feedback line read against its key; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[3].feedback.byKey.embargo | You also took off the 29-row embargo. In walk-forward no training row comes after the block, so no embargo ... | correct | feedback line read against its key; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[3].explain.text | `gap=14` is the purge, $h - 1$ rows before each block. Every training row comes before its block, so part 2... | correct | explain; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[4].question | Using the same splitter, how many days does fold 8, the last, train on? | correct | 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[4].widget.answer | 1106 | correct | key; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[4].widget.wrong[0] | no-gap: 1120 | correct | slip value recomputed from its named mistake; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[4].widget.wrong[1] | embargo: 1077 | correct | slip value recomputed from its named mistake; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[4].widget.wrong[2] | last-day: 1105 | correct | slip value recomputed from its named mistake; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[4].feedback.correct | Fold 8 tests from day $140 + 7 \times 140 = 1120$ and trains on days 0 to 1,105: 1,106 days. | correct | feedback; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[4].feedback.generic | Not quite. Find fold 8's first test day, step back past the gap, and count from day 0. | correct | feedback; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[4].feedback.byKey.no-gap | 1,120 forgets the gap. The 14 rows before the block are purged. | correct | feedback line read against its key; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[4].feedback.byKey.embargo | You took off the 29-row embargo too. Walk-forward needs only the purge. | correct | feedback line read against its key; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[4].feedback.byKey.last-day | 1,105 is the last training day. Counting from day 0 gives 1,106 days. | correct | feedback line read against its key; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[1].parts[4].explain.text | Walk-forward's last fold trains on 1,106 days, 43 more than part 3's purged middle block, with no embargo. ... | correct | explain; 14, 29, 1063, 125, 1106 (p2.forward) |
| problems-2 | items[2].prose | A power desk forecasts next-day prices and walks the model forward over 1,120 days with `TimeSeriesSplit(n_... | correct | sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[0].question | Each test block holds $\lfloor 1120/8 \rfloor = 140$ days. What is the sd of one fold's MSE, $\sigma^2\sqrt... | correct | sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[0].widget.answer | 0.11952 | correct | key; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[0].widget.wrong[0] | no-two: 0.0845 | correct | slip value recomputed from its named mistake; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[0].widget.wrong[1] | all-days: 0.0423 | correct | slip value recomputed from its named mistake; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[0].feedback.correct | $\sqrt{2/140} = \sqrt{0.014286} \approx 0.1195$. | correct | feedback; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[0].feedback.generic | Not quite. Put $\sigma^2 = 1.00$ and $n = 140$ into $\sigma^2\sqrt{2/n}$. | correct | feedback; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[0].feedback.byKey.no-two | You left out the 2. The sd of an MSE is $\sigma^2\sqrt{2/n}$, which is 0.1195 here. | correct | feedback line read against its key; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[0].feedback.byKey.all-days | You used all 1,120 days. One fold's MSE rests on its own 140. | correct | feedback line read against its key; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[0].explain.text | One 140-day fold has an MSE with sd about 0.12, so a fold above 1.00 by a few hundredths is ordinary noise.... | correct | explain; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[1].question | Using 0.1195, how many sds above 1.00 is fold 5's MSE of 1.31? Give 1 decimal place. | correct | sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[1].widget.answer | 2.6 | correct | key; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[1].widget.wrong[0] | all-days: 7.3 | correct | slip value recomputed from its named mistake; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[1].widget.wrong[1] | fold-4: 2.2 | correct | slip value recomputed from its named mistake; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[1].widget.wrong[2] | no-two: 3.7 | correct | slip value recomputed from its named mistake; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[1].feedback.correct | $(1.31 - 1.00)/0.1195 \approx 2.6$. | correct | feedback; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[1].feedback.generic | Not quite. Divide $1.31 - 1.00$ by the sd 0.1195. | correct | feedback; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[1].feedback.byKey.all-days | You used the sd for all 1,120 days, 0.0423. One fold has 140 days. | correct | feedback line read against its key; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[1].feedback.byKey.fold-4 | You measured from fold 4's 1.05. The reference is the working level of 1.00. | correct | feedback line read against its key; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[1].feedback.byKey.no-two | You used 0.0845, the sd without the 2 under the root. Use 0.1195. | correct | feedback line read against its key; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[1].explain.text | Fold 5 sits 2.6 sds above 1.00, which one fold reaches by chance less than once in 100 tries. A rule that f... | correct | explain; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[2].question | The desk flags the first fold whose MSE is more than 2 sds above 1.00, that is above 1.239. How many days h... | correct | sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[2].widget.answer | 700 | correct | key; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[2].widget.wrong[0] | previous-fold: 560 | correct | slip value recomputed from its named mistake; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[2].widget.wrong[1] | test-end: 840 | correct | slip value recomputed from its named mistake; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[2].widget.wrong[2] | fold-number: 5 | correct | slip value recomputed from its named mistake; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[2].feedback.correct | Fold 5 is the first above 1.239. Fold 1 tests from day 140, so fold 5 tests from $140 + 4 \times 140 = 700$... | correct | feedback; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[2].feedback.generic | Not quite. Find the first fold above 1.239, then count the days before its test block. | correct | feedback; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[2].feedback.byKey.previous-fold | 560 is what fold 4 trained on. The flagged fold is fold 5. | correct | feedback line read against its key; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[2].feedback.byKey.test-end | 840 is where fold 5's test block ends. The flagged fold trained on the days before its block starts. | correct | feedback line read against its key; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[2].feedback.byKey.fold-number | 5 is the fold's number. The question asks for the days it trained on. | correct | feedback line read against its key; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[2].explain.text | Fold 4 at 1.05 is under 1.239 and fold 5 at 1.31 is over it. Walk-forward trains each fold on every day bef... | correct | explain; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[3].question | From the flagged fold on, folds 5 to 7 cover 420 days and join to an MSE of 1.377. Using $\sigma^2\sqrt{2/n... | correct | sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[3].widget.answer | 5.46 | correct | key; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[3].widget.wrong[0] | per-fold: 3.2 | correct | slip value recomputed from its named mistake; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[3].widget.wrong[1] | all-days: 8.9 | correct | slip value recomputed from its named mistake; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[3].feedback.correct | $\sqrt{2/420} = 0.0690$, and $(1.377 - 1.00)/0.0690 \approx 5.5$. | correct | feedback; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[3].feedback.generic | Not quite. Find the sd of an MSE over 420 days, then divide $1.377 - 1.00$ by it. | correct | feedback; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[3].feedback.byKey.per-fold | You used one fold's sd, 0.1195. The three folds together rest on 420 days, so the sd is smaller. | correct | feedback line read against its key; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[3].feedback.byKey.all-days | You used all 1,120 days. The three folds hold 420. | correct | feedback line read against its key; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[3].explain.text | Joining three folds shrinks the sd from 0.1195 to 0.0690, so the same excess is now 5.5 sds. Luck does not ... | correct | explain; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[4].question | Using the sd 0.0690 from part 4, what joined MSE over 420 days sits exactly 2 sds above 1.00? Give 3 decima... | correct | sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[4].widget.answer | 1.138 | correct | key; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[4].widget.wrong[0] | per-fold: 1.239 | correct | slip value recomputed from its named mistake; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[4].widget.wrong[1] | one-sd: 1.069 | correct | slip value recomputed from its named mistake; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[4].widget.wrong[2] | all-days: 1.085 | correct | slip value recomputed from its named mistake; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[4].feedback.correct | $1.00 + 2 \times 0.0690 = 1.138$. | correct | feedback; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[4].feedback.generic | Not quite. Add 2 sds, $2 \times 0.0690$, to the working level of 1.00. | correct | feedback; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[4].feedback.byKey.per-fold | That is the bar for one fold of 140 days. Over 420 days the sd is 0.0690. | correct | feedback line read against its key; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[4].feedback.byKey.one-sd | You added one sd. The rule asks for 2. | correct | feedback line read against its key; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[4].feedback.byKey.all-days | You used all 1,120 days. The three folds hold 420. | correct | feedback line read against its key; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[2].parts[4].explain.text | Three folds together need only 1.138 to be flagged, and they show 1.377. The desk should stop trusting fits... | correct | explain; sqrt(2/140), z 2.6, chi-square tail 0.0081, 5.46, 1.138 (p2.break) |
| problems-2 | items[3].prose | A credit desk forecasts the spread of a credit index from 1,800 trading days of data. Row $t$ holds day $t$... | correct | 5/8, 11.2, g = 4, 25 = 200/(1 + 2 x 3.5) (p2.spread) |
| problems-2 | items[3].parts[0].question | What is the correlation between the labels of rows $t$ and $t + 3$? Give a decimal to 3 places. | correct | 5/8, 11.2, g = 4, 25 = 200/(1 + 2 x 3.5) (p2.spread) |
| problems-2 | items[3].parts[0].widget.answer | 0.625 | correct | key; 5/8, 11.2, g = 4, 25 = 200/(1 + 2 x 3.5) (p2.spread) |
| problems-2 | items[3].parts[0].widget.wrong[0] | offset: 0.375 | correct | slip value recomputed from its named mistake; 5/8, 11.2, g = 4, 25 = 200/(1 + 2 x 3.5) (p2.spread) |
| problems-2 | items[3].parts[0].widget.wrong[1] | one-more: 0.75 | correct | slip value recomputed from its named mistake; 5/8, 11.2, g = 4, 25 = 200/(1 + 2 x 3.5) (p2.spread) |
| problems-2 | items[3].parts[0].feedback.correct | Row $t$ uses days $t + 1$ to $t + 8$, and row $t + 3$ uses days $t + 4$ to $t + 11$. They share days $t + 4... | correct | feedback; 5/8, 11.2, g = 4, 25 = 200/(1 + 2 x 3.5) (p2.spread) |
| problems-2 | items[3].parts[0].feedback.generic | Not quite. List the 8 days of each label and count the days both use. | correct | feedback; 5/8, 11.2, g = 4, 25 = 200/(1 + 2 x 3.5) (p2.spread) |
| problems-2 | items[3].parts[0].feedback.byKey.offset | That is $\tfrac{3}{8}$, the share of days the two labels do not have in common. They share 5 of their 8 days. | correct | feedback line read against its key; 5/8, 11.2, g = 4, 25 = 200/(1 + 2 x 3.5) (p2.spread) |
| problems-2 | items[3].parts[0].feedback.byKey.one-more | You counted 6 shared days. Row $t + 3$'s label starts on day $t + 4$, so days $t + 4$ to $t + 8$ make 5. | correct | feedback line read against its key; 5/8, 11.2, g = 4, 25 = 200/(1 + 2 x 3.5) (p2.spread) |
| problems-2 | items[3].parts[0].explain.text | A shared day carries the same daily change into both labels, so it moves them together. Only rows 8 or more... | correct | explain; 5/8, 11.2, g = 4, 25 = 200/(1 + 2 x 3.5) (p2.spread) |
| problems-2 | items[3].parts[1].question | The desk first scores the model with shuffled 5-fold CV. Take a test row far from the ends of the data. Tre... | correct | 5/8, 11.2, g = 4, 25 = 200/(1 + 2 x 3.5) (p2.spread) |
| problems-2 | items[3].parts[1].widget.answer | 11.2 | correct | key; 5/8, 11.2, g = 4, 25 = 200/(1 + 2 x 3.5) (p2.spread) |
| problems-2 | items[3].parts[1].widget.wrong[0] | horizon: 12.8 | correct | slip value recomputed from its named mistake; 5/8, 11.2, g = 4, 25 = 200/(1 + 2 x 3.5) (p2.spread) |
| problems-2 | items[3].parts[1].widget.wrong[1] | one-side: 5.6 | correct | slip value recomputed from its named mistake; 5/8, 11.2, g = 4, 25 = 200/(1 + 2 x 3.5) (p2.spread) |
| problems-2 | items[3].parts[1].widget.wrong[2] | all-in: 14 | correct | slip value recomputed from its named mistake; 5/8, 11.2, g = 4, 25 = 200/(1 + 2 x 3.5) (p2.spread) |
| problems-2 | items[3].parts[1].feedback.correct | Rows $t - 7$ to $t + 7$, other than $t$ itself, are fewer than 8 days away: 14 rows. Each trains with chanc... | correct | feedback; 5/8, 11.2, g = 4, 25 = 200/(1 + 2 x 3.5) (p2.spread) |
| problems-2 | items[3].parts[1].feedback.generic | Not quite. Count the rows near enough to share a label day, on both sides, then take the share in training. | correct | feedback; 5/8, 11.2, g = 4, 25 = 200/(1 + 2 x 3.5) (p2.spread) |
| problems-2 | items[3].parts[1].feedback.byKey.horizon | You took 8 rows on each side. Row $t + 8$ starts its label on day $t + 9$, so only 7 rows a side overlap. | correct | feedback line read against its key; 5/8, 11.2, g = 4, 25 = 200/(1 + 2 x 3.5) (p2.spread) |
| problems-2 | items[3].parts[1].feedback.byKey.one-side | You counted only the later rows. Earlier rows overlap too: row $t - 3$'s label runs to day $t + 5$. | correct | feedback line read against its key; 5/8, 11.2, g = 4, 25 = 200/(1 + 2 x 3.5) (p2.spread) |
| problems-2 | items[3].parts[1].feedback.byKey.all-in | 14 counts every near row. About one in five of them sits in the test fold with row $t$. | correct | feedback line read against its key; 5/8, 11.2, g = 4, 25 = 200/(1 + 2 x 3.5) (p2.spread) |
| problems-2 | items[3].parts[1].explain.text | Under the shuffle, nearly every test row has training rows whose labels move with its own. The model can re... | correct | explain; 5/8, 11.2, g = 4, 25 = 200/(1 + 2 x 3.5) (p2.spread) |
| problems-2 | items[3].parts[2].question | Next the desk walks forward with `TimeSeriesSplit` and a `gap`. With `gap` $g$, the last training row sits ... | correct | 5/8, 11.2, g = 4, 25 = 200/(1 + 2 x 3.5) (p2.spread) |
| problems-2 | items[3].parts[2].widget.answer | 4 | correct | key; 5/8, 11.2, g = 4, 25 = 200/(1 + 2 x 3.5) (p2.spread) |
| problems-2 | items[3].parts[2].widget.wrong[0] | gap-as-distance: 5 | correct | slip value recomputed from its named mistake; 5/8, 11.2, g = 4, 25 = 200/(1 + 2 x 3.5) (p2.spread) |
| problems-2 | items[3].parts[2].widget.wrong[1] | full-purge: 7 | correct | slip value recomputed from its named mistake; 5/8, 11.2, g = 4, 25 = 200/(1 + 2 x 3.5) (p2.spread) |
| problems-2 | items[3].parts[2].feedback.correct | At $g = 3$ the rows are 4 apart and share 4 days, a correlation of 0.5. At $g = 4$ they are 5 apart and sha... | correct | feedback; 5/8, 11.2, g = 4, 25 = 200/(1 + 2 x 3.5) (p2.spread) |
| problems-2 | items[3].parts[2].feedback.generic | Not quite. Turn the gap into a distance first, then count the shared days. | correct | feedback; 5/8, 11.2, g = 4, 25 = 200/(1 + 2 x 3.5) (p2.spread) |
| problems-2 | items[3].parts[2].feedback.byKey.gap-as-distance | You took the gap as the distance. The last training row is $g + 1$ rows back, so a gap of 4 already puts it... | correct | feedback line read against its key; 5/8, 11.2, g = 4, 25 = 200/(1 + 2 x 3.5) (p2.spread) |
| problems-2 | items[3].parts[2].feedback.byKey.full-purge | A gap of 7 removes every shared day, which is the fully honest gap. The question asks only for a correlatio... | correct | feedback line read against its key; 5/8, 11.2, g = 4, 25 = 200/(1 + 2 x 3.5) (p2.spread) |
| problems-2 | items[3].parts[2].explain.text | Each extra row of gap removes one shared day, so the correlation falls by $\tfrac{1}{8}$ a step. Five rows ... | correct | explain; 5/8, 11.2, g = 4, 25 = 200/(1 + 2 x 3.5) (p2.spread) |
| problems-2 | items[3].parts[3].question | Each walk-forward test block holds 200 rows. Using part 1, labels of rows 8 or more apart share no day. At ... | correct | 5/8, 11.2, g = 4, 25 = 200/(1 + 2 x 3.5) (p2.spread) |
| problems-2 | items[3].parts[3].widget.answer | 25 | correct | key; 5/8, 11.2, g = 4, 25 = 200/(1 + 2 x 3.5) (p2.spread) |
| problems-2 | items[3].parts[3].widget.wrong[0] | fencepost: 26 | correct | slip value recomputed from its named mistake; 5/8, 11.2, g = 4, 25 = 200/(1 + 2 x 3.5) (p2.spread) |
| problems-2 | items[3].parts[3].widget.wrong[1] | seven-apart: 29 | correct | slip value recomputed from its named mistake; 5/8, 11.2, g = 4, 25 = 200/(1 + 2 x 3.5) (p2.spread) |
| problems-2 | items[3].parts[3].feedback.correct | In a block that starts at row $s$, take rows $s$, $s + 8$, and so on up to $s + 192$: $200 \div 8 = 25$ rows. | correct | feedback; 5/8, 11.2, g = 4, 25 = 200/(1 + 2 x 3.5) (p2.spread) |
| problems-2 | items[3].parts[3].feedback.generic | Not quite. Space the picks 8 rows apart and count how many fit in the block. | correct | feedback; 5/8, 11.2, g = 4, 25 = 200/(1 + 2 x 3.5) (p2.spread) |
| problems-2 | items[3].parts[3].feedback.byKey.fencepost | Row $s + 200$ is past the block, which ends at row $s + 199$. The last pick is row $s + 192$. | correct | feedback line read against its key; 5/8, 11.2, g = 4, 25 = 200/(1 + 2 x 3.5) (p2.spread) |
| problems-2 | items[3].parts[3].feedback.byKey.seven-apart | Rows 7 apart still share one day. The picks must be 8 rows apart. | correct | feedback line read against its key; 5/8, 11.2, g = 4, 25 = 200/(1 + 2 x 3.5) (p2.spread) |
| problems-2 | items[3].parts[3].explain.text | Each daily change sits in 8 labels. So the block's 200 labels carry about as much evidence as 25 independen... | correct | explain; 5/8, 11.2, g = 4, 25 = 200/(1 + 2 x 3.5) (p2.spread) |
| problems-3 | items[0].prose | A payments firm counts card disputes each week. Over 16 weeks they read 12, 15, 11, 14, 13, 16, 12, 15, 14,... | correct | sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[0].question | The nightly job fits `StandardScaler` on all 16 weeks. What spread does it divide by, the sd with divisor $... | correct | sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[0].widget.answer | 3.5795 | correct | key; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[0].widget.wrong[0] | train: 1.7795 | correct | slip value recomputed from its named mistake; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[0].widget.wrong[1] | ddof-one: 3.697 | correct | slip value recomputed from its named mistake; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[0].widget.wrong[2] | variance: 12.8125 | correct | slip value recomputed from its named mistake; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[0].feedback.correct | The 16 counts have mean 15.75 and squares adding to 4,174, so the variance is $4174/16 - 15.75^2 = 12.8125$... | correct | feedback; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[0].feedback.generic | Not quite. Take the mean of all 16 counts, then the root of the mean squared deviation. | correct | feedback; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[0].feedback.byKey.train | 1.780 is the sd of the training weeks. The nightly job fitted on all 16 weeks, test weeks included. | correct | feedback line read against its key; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[0].feedback.byKey.ddof-one | You divided by 15. `StandardScaler` divides the squared deviations by $n$, which is 16. | correct | feedback line read against its key; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[0].feedback.byKey.variance | 12.8125 is the variance. Take its square root. | correct | feedback line read against its key; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[0].explain.text | The four test weeks roughly double the spread of the training weeks alone. The rule's yardstick was set par... | correct | explain; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[1].question | Fitted on the 12 training weeks only, the scaler's mean is 14. What spread should it divide by? Give 3 deci... | correct | sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[1].widget.answer | 1.7795 | correct | key; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[1].widget.wrong[0] | all: 3.5795 | correct | slip value recomputed from its named mistake; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[1].widget.wrong[1] | ddof-one: 1.859 | correct | slip value recomputed from its named mistake; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[1].widget.wrong[2] | variance: 3.1667 | correct | slip value recomputed from its named mistake; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[1].feedback.correct | The training weeks sit $-2, 1, -3, 0, -1, 2, -2, 1, 0, -1, 3, 2$ from 14, with squares adding to 38. So the... | correct | feedback; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[1].feedback.generic | Not quite. Add the squared deviations from 14 over the 12 training weeks, divide by 12, then take the root. | correct | feedback; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[1].feedback.byKey.all | 3.579 is the spread from part 1, with the test weeks in it. | correct | feedback line read against its key; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[1].feedback.byKey.ddof-one | You divided by 11. `StandardScaler` divides by the number of weeks, 12. | correct | feedback line read against its key; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[1].feedback.byKey.variance | 3.1667 is the variance. Take its square root. | correct | feedback line read against its key; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[1].explain.text | The training weeks alone give 1.780, about half of the nightly job's 3.579. With the clean pair, mean 14 an... | correct | explain; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[2].question | Week 13 reads 20. Using the training mean 14 and the sd 1.780 from part 2, how many sds above the training ... | correct | sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[2].widget.answer | 3.37 | correct | key; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[2].widget.wrong[0] | leaky: 1.19 | correct | slip value recomputed from its named mistake; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[2].widget.wrong[1] | mixed: 1.68 | correct | slip value recomputed from its named mistake; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[2].widget.wrong[2] | mean-only: 2.39 | correct | slip value recomputed from its named mistake; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[2].feedback.correct | $(20 - 14)/1.780 = 3.37$. | correct | feedback; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[2].feedback.generic | Not quite. Subtract the training mean 14 from 20 and divide by the training sd 1.780. | correct | feedback; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[2].feedback.byKey.leaky | You scaled with the nightly job's mean 15.75 and sd 3.579, which give 1.19. Both were fitted with the test ... | correct | feedback line read against its key; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[2].feedback.byKey.mixed | You used the clean mean but the nightly job's spread of 3.579. Both numbers must come from the training weeks. | correct | feedback line read against its key; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[2].feedback.byKey.mean-only | You subtracted the nightly job's mean of 15.75 but divided by the clean sd. Take both from the training weeks. | correct | feedback line read against its key; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[2].explain.text | Against the training weeks, week 13 is 3.37 sds up. The nightly job's scaler shows 1.19, because the heavy ... | correct | explain; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[3].question | A rule flags any week more than 3 sds from the training mean. With the scaler of part 2, how many of the fo... | correct | sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[3].widget.answer | 3 | correct | key; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[3].widget.wrong[0] | leaky: 0 | correct | slip value recomputed from its named mistake; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[3].widget.wrong[1] | all: 4 | correct | slip value recomputed from its named mistake; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[3].feedback.correct | Weeks 13, 14 and 16 sit 3.37, 4.49 and 5.62 sds up, and week 15 sits 2.25. That is 3 weeks. | correct | feedback; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[3].feedback.generic | Not quite. Scale each test week with the training mean 14 and sd 1.780, then count those beyond 3. | correct | feedback; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[3].feedback.byKey.leaky | With the nightly job's scaler no test week is beyond 2.31 sds, so it flags none. That scaler was fitted wit... | correct | feedback line read against its key; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[3].feedback.byKey.all | Week 15, at 18, is only 2.25 sds above 14. It is not flagged. | correct | feedback line read against its key; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[3].explain.text | The clean scaler flags three of the four test weeks and the nightly job's flags none. A test period this di... | correct | explain; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[4].question | What is the right fix for the nightly job's pipeline? | correct | sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[4].widget.options[0].text | KEY: Fit the scaler on weeks 1 to 12, then apply its mean of 14 and sd of 1.780 to the test weeks | correct | key; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[4].widget.options[1].text | Use the median and spread of all 16 weeks, which resist the heavy weeks | correct | key; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[4].widget.options[1].why | They are still learned from all 16 rows, so the test weeks still set them. Fit any scaling on the training ... | correct | wrong option; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[4].widget.options[2].text | Fit a second scaler on weeks 13 to 16 and use it for the test weeks | correct | key; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[4].widget.options[2].why | Each test week would be judged against the other three, and none sits more than 1.35 sds from their own mea... | correct | wrong option; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[4].widget.options[3].text | Drop weeks 13 to 16 from the data | correct | key; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[4].widget.options[3].why | The test weeks are the test. Remove them and nothing is left to score; the fix is where the scaler is fitted. | correct | wrong option; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[4].feedback.correct | Right. The mean and spread come from the training weeks and are applied unchanged to the test weeks. | correct | feedback; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[4].feedback.generic | Not quite. Ask which rows may set the scaler's two numbers. | correct | feedback; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[4].feedback.byKey.robust | They are still learned from all 16 rows, so the test weeks still set them. Fit any scaling on the training ... | correct | feedback line read against its key; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[4].feedback.byKey.test-fit | Each test week would be judged against the other three, and none sits more than 1.35 sds from their own mea... | correct | feedback line read against its key; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[4].feedback.byKey.drop | The test weeks are the test. Remove them and nothing is left to score; the fix is where the scaler is fitted. | correct | feedback line read against its key; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[0].parts[4].explain.text | A scaler is a fitted step, so it belongs inside each training fold. The test weeks are scaled with the trai... | correct | explain; sd 3.5795 and 1.7795, z 3.37, 3 flags, max leaky z 2.3048 (p3.disputes) |
| problems-3 | items[1].prose | A fund analyst predicts each fund's excess return next month, and the returns are pure noise. A target enco... | correct | rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[0].question | What is the correlation between $x_i$ and the fund-month's own label $y_i$? Give 4 decimal places. | correct | rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[0].widget.answer | 0.516398 | correct | key; rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[0].widget.wrong[0] | unweighted: 0.2774 | correct | slip value recomputed from its named mistake; rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[0].widget.wrong[1] | no-square: 0.5547 | correct | slip value recomputed from its named mistake; rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[0].feedback.correct | The covariance is $2\sigma^2/13$. The variance of $x_i$ is $(4 + 11)\sigma^2/169$, so $\rho = 2/\sqrt{15} \... | correct | feedback; rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[0].feedback.generic | Not quite. Find the covariance of $x_i$ with $y_i$ and the variance of $x_i$, with each weight squared. | correct | feedback; rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[0].feedback.byKey.unweighted | You treated $x_i$ as a plain mean of 13 labels, which gives $1/\sqrt{13}$. The own label counts twice, so i... | correct | feedback line read against its key; rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[0].feedback.byKey.no-square | You added the weights, $2 + 11$, in the variance instead of their squares, $4 + 11$. The variance is $15\si... | correct | feedback line read against its key; rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[0].explain.text | The own label has weight 2 against a total squared weight of 15, so $\rho = 2/\sqrt{15} \approx 0.5164$. A ... | correct | explain; rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[1].question | Using $\rho = 0.5164$, what share of the variance of the label does a linear fit on $x_i$ explain on this n... | correct | rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[1].widget.answer | 0.266667 | correct | key; rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[1].widget.wrong[0] | rho: 0.5164 | correct | slip value recomputed from its named mistake; rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[1].widget.wrong[1] | no-square: 0.3077 | correct | slip value recomputed from its named mistake; rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[1].feedback.correct | $R^2 = \rho^2 = 0.5164^2 \approx 0.2667$, which is exactly $4/15$. | correct | feedback; rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[1].feedback.generic | Not quite. The share of variance explained is the square of the correlation. | correct | feedback; rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[1].feedback.byKey.rho | 0.5164 is the correlation. The share of variance explained is its square. | correct | feedback line read against its key; rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[1].feedback.byKey.no-square | You squared the correlation from the slip $2/\sqrt{13}$. With the weights squared in the variance, $\rho^2 ... | correct | feedback line read against its key; rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[1].explain.text | More than a quarter of the label's variance is 'explained' by a feature that could not have been known befo... | correct | explain; rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[2].question | The fit uses 100 fund-months. With $t = \rho\sqrt{n - 2}/\sqrt{1 - \rho^2}$ and $\rho = 0.5164$, what is $t... | correct | rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[2].widget.answer | 5.9696 | correct | key; rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[2].widget.wrong[0] | category: 2.0 | correct | slip value recomputed from its named mistake; rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[2].widget.wrong[1] | no-adjust: 5.11 | correct | slip value recomputed from its named mistake; rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[2].widget.wrong[2] | n-not-n-minus-2: 6.03 | correct | slip value recomputed from its named mistake; rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[2].feedback.correct | $\sqrt{98} = 9.899$ and $\sqrt{1 - 0.2667} = 0.8563$, so $t = 0.5164 \times 9.899/0.8563 \approx 5.97$. | correct | feedback; rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[2].feedback.generic | Not quite. Put $\rho = 0.5164$ and $n = 100$ into the formula for $t$. | correct | feedback; rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[2].feedback.byKey.category | You used $n = 13$, the divisor of one encoding. The fit has 100 fund-months, so $n - 2 = 98$. | correct | feedback line read against its key; rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[2].feedback.byKey.no-adjust | You left out the $\sqrt{1 - \rho^2}$ in the denominator. It lifts $t$ from 5.11 to 5.97. | correct | feedback line read against its key; rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[2].feedback.byKey.n-not-n-minus-2 | You used $\sqrt{n}$. The formula has $\sqrt{n - 2}$, which is $\sqrt{98}$. | correct | feedback line read against its key; rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[2].explain.text | With 100 rows a correlation of 0.52 gives $t = 5.97$. The leak earns its significance from the rows it is t... | correct | explain; rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[3].question | The analyst tried 40 encodings and kept this one. For 40 tries the one-sided Bonferroni bar at 5% is $t \ge... | correct | rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[3].widget.options[0].text | KEY: It clears the bar and is still a leak: build the encoding from training months only, then test again | correct | key; rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[3].widget.options[1].text | It is a real effect, since it clears the bar for 40 tries | correct | key; rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[3].widget.options[1].why | The bar guards against the luck of choosing. It cannot tell a feature that holds its own label from one tha... | correct | wrong option; rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[3].widget.options[2].text | Test on more fund-months to raise $t$ further | correct | key; rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[3].widget.options[2].why | More rows raise $t$ for a leak as for a signal. Fix the feature first. | correct | wrong option; rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[3].widget.options[3].text | Count only the one encoding kept, so the bar falls to about 1.64 | correct | key; rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[3].widget.options[3].why | Each of the 40 encodings was a trial, and no count turns a leak into skill. | correct | wrong option; rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[3].feedback.correct | Right. Significance cannot cure a leak; build the encoding from the training months only. | correct | feedback; rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[3].feedback.generic | Not quite. Ask what the feature holds before asking whether its score is significant. | correct | feedback; rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[3].feedback.byKey.real | The bar guards against the luck of choosing. It cannot tell a feature that holds its own label from one tha... | correct | feedback line read against its key; rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[3].feedback.byKey.more-rows | More rows raise $t$ for a leak as for a signal. Fix the feature first. | correct | feedback line read against its key; rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[3].feedback.byKey.one-try | Each of the 40 encodings was a trial, and no count turns a leak into skill. | correct | feedback line read against its key; rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[1].parts[3].explain.text | Bonferroni raises the bar for 40 tries, and $t = 5.97$ clears it because the feature carries its own label.... | correct | explain; rho 2/sqrt(15), 4/15, t 5.97, Bonferroni 3.02 (p3.encoding) |
| problems-3 | items[2].prose | A credit analyst backtests a screen for high-yield bonds over 7 years. Her price file holds the 164 issues ... | correct | 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[0].question | By how many points a year did the 36 defaulted issues trail the 164 still trading? Give 1 decimal place. | correct | 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[0].widget.answer | 14.0 | correct | key; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[0].widget.wrong[0] | gap: 2.52 | correct | slip value recomputed from its named mistake; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[0].widget.wrong[1] | times: 0.45 | correct | slip value recomputed from its named mistake; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[0].widget.wrong[2] | stayers: 3.07 | correct | slip value recomputed from its named mistake; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[0].feedback.correct | $(9.2 - 6.68)/0.18 = 2.52/0.18 = 14.0$ points a year. | correct | feedback; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[0].feedback.generic | Not quite. The two files differ by 2.52 points a year. Share that out over the 18% of issues that defaulted. | correct | feedback; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[0].feedback.byKey.gap | 2.52 points is the gap between the two files' averages, spread over all 200 issues. The 36 defaults carry a... | correct | feedback line read against its key; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[0].feedback.byKey.times | You multiplied by 0.18. The 2.52 is already the 18% share of the shortfall, so divide. | correct | feedback line read against its key; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[0].feedback.byKey.stayers | You divided by 0.82, the share that stayed. The shortfall belongs to the 18% that left. | correct | feedback line read against its key; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[0].explain.text | The second file's average sits 2.52 points below the survivors' 9.2%, and the 36 defaulted issues are 18% o... | correct | explain; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[1].question | The screen's backtest on the file earns 8.4% a year over cash, with volatility 9%. Take it as flattered by ... | correct | 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[1].widget.answer | 0.65333 | correct | key; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[1].widget.wrong[0] | survivors: 0.9333 | correct | slip value recomputed from its named mistake; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[1].widget.wrong[1] | added: 1.2133 | correct | slip value recomputed from its named mistake; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[1].widget.wrong[2] | whole-gap: -0.6222 | correct | slip value recomputed from its named mistake; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[1].feedback.correct | $(8.4 - 2.52)/9 = 5.88/9 \approx 0.653$. | correct | feedback; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[1].feedback.generic | Not quite. Take the 2.52 points off the 8.4, then divide by the volatility of 9. | correct | feedback; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[1].feedback.byKey.survivors | 0.933 is the file's own Sharpe, $8.4/9$. Take the overstatement off first. | correct | feedback line read against its key; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[1].feedback.byKey.added | You added the overstatement. The file flatters the screen, so subtract it. | correct | feedback line read against its key; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[1].feedback.byKey.whole-gap | You took off 14.0 points. The overstatement is $9.2 - 6.68 = 2.52$. | correct | feedback line read against its key; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[1].explain.text | The honest excess return is 5.88 points a year, so the Sharpe ratio falls from 0.933 to 0.653. That is befo... | correct | explain; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[2].question | She tried 12 screens: her log lists all 12 and her note to the committee the 5 she kept. The mean best of $... | correct | 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[2].widget.answer | 0.6161 | correct | key; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[2].widget.wrong[0] | note: 0.4384 | correct | slip value recomputed from its named mistake; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[2].widget.wrong[1] | by-years: 0.2329 | correct | slip value recomputed from its named mistake; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[2].feedback.correct | $1.63/\sqrt 7 = 1.63/2.646 \approx 0.616$. | correct | feedback; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[2].feedback.generic | Not quite. Divide the mean best of 12 by $\sqrt T$ with $T = 7$ years. | correct | feedback; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[2].feedback.byKey.note | You used the 5 screens she kept. The 7 screens she dropped were run on the same file, so $N = 12$. | correct | feedback line read against its key; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[2].feedback.byKey.by-years | You divided by 7. A noise Sharpe's spread is $1/\sqrt T$, so divide by $\sqrt 7$. | correct | feedback line read against its key; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[2].explain.text | The 7 screens she dropped were still fitted to the file, so they count. Over 7 years the best of 12 noise s... | correct | explain; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[3].question | Using 0.653 from part 2 and 0.616 from part 3, what Sharpe ratio survives the haircut? Give 2 decimal places. | correct | 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[3].widget.answer | 0.0372 | correct | key; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[3].widget.wrong[0] | note: 0.215 | correct | slip value recomputed from its named mistake; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[3].widget.wrong[1] | survivors: 0.317 | correct | slip value recomputed from its named mistake; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[3].feedback.correct | $0.653 - 0.616 \approx 0.04$. | correct | feedback; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[3].feedback.generic | Not quite. Subtract the noise best, 0.616, from the honest 0.653. | correct | feedback; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[3].feedback.byKey.note | You took off 0.438, the noise best for the 5 she kept. With 12 screens it is 0.616. | correct | feedback line read against its key; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[3].feedback.byKey.survivors | You started from the file's 0.933. Take off the survivorship bias first: 0.653. | correct | feedback line read against its key; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[3].explain.text | Survivorship takes the Sharpe from 0.933 to 0.653, and the choice among 12 screens takes it to 0.04. Neithe... | correct | explain; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[4].question | Using 0.04 from part 4, what should she report? | correct | 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[4].widget.options[0].text | KEY: An edge of about 0.04, no more than the luck of choosing; the file's 0.93 came from the missing defaul... | correct | key; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[4].widget.options[1].text | 0.93, the file's Sharpe, since the screen was run exactly as designed | correct | key; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[4].widget.options[1].why | The file lacks the 36 defaulted issues, and 0.93 is the best of 12 screens. Both flatter it. | correct | wrong option; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[4].widget.options[2].text | 0.21, counting only the 5 screens she kept | correct | key; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[4].widget.options[2].why | The 7 screens she dropped were run on the same file, so $N = 12$. | correct | wrong option; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[4].widget.options[3].text | About 0.47, taking half of the file's score as a rule of thumb | correct | key; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[4].widget.options[3].why | No rule of thumb replaces the two corrections measured above. | correct | wrong option; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[4].feedback.correct | Right. Both corrections leave about 0.04, so the screen needs issues from after the search. | correct | feedback; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[4].feedback.generic | Not quite. Ask which corrections the number has had, and what is left after both. | correct | feedback; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[4].feedback.byKey.file | The file lacks the 36 defaulted issues, and 0.93 is the best of 12 screens. Both flatter it. | correct | feedback line read against its key; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[4].feedback.byKey.note | The 7 screens she dropped were run on the same file, so $N = 12$. | correct | feedback line read against its key; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[4].feedback.byKey.half | No rule of thumb replaces the two corrections measured above. | correct | feedback line read against its key; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[2].parts[4].explain.text | A haircut of 0.04 is smaller than the noise in the estimate itself. Report it with both corrections named, ... | correct | explain; 14.0, 0.653, 0.616, 0.04 (p3.closed) |
| problems-3 | items[3].prose | A researcher tries 24 position-sizing variants of one strategy on 6 years of daily data. They come in 4 fam... | correct | 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[0].question | With no skill anywhere, a Sharpe ratio over $T$ years has sd $1/\sqrt T$. What is it for $T = 6$? Give 4 de... | correct | 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[0].widget.answer | 0.408248 | correct | key; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[0].widget.wrong[0] | by-years: 0.1667 | correct | slip value recomputed from its named mistake; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[0].widget.wrong[1] | inverted: 2.4495 | correct | slip value recomputed from its named mistake; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[0].feedback.correct | $1/\sqrt 6 = 0.4082$. | correct | feedback; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[0].feedback.generic | Not quite. The sd is $1/\sqrt T$ with $T = 6$ years. | correct | feedback; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[0].feedback.byKey.by-years | You divided by 6. The sd falls with $\sqrt T$, so use $1/\sqrt 6$. | correct | feedback line read against its key; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[0].feedback.byKey.inverted | That is $\sqrt 6$. The sd is its reciprocal. | correct | feedback line read against its key; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[0].explain.text | Six years of noise gives each Sharpe ratio an sd of 0.41, so 0.95 is 2.3 sds out. The question is how many ... | correct | explain; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[1].question | The mean best of $N$ standard normals is 1.03 for $N = 4$ and 1.95 for $N = 24$. The search chooses among i... | correct | 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[1].widget.answer | 0.4205 | correct | key; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[1].widget.wrong[0] | twenty-four: 0.796 | correct | slip value recomputed from its named mistake; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[1].widget.wrong[1] | by-years: 0.1717 | correct | slip value recomputed from its named mistake; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[1].feedback.correct | All 4 families were run, so there were 4 independent chances: $1.03 \times 0.4082 \approx 0.420$. | correct | feedback; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[1].feedback.generic | Not quite. Count the independent Sharpe ratios the search chose among, then scale their mean best by 0.4082. | correct | feedback; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[1].feedback.byKey.twenty-four | You counted all 24 variants. Variants in a family share one Sharpe ratio, so only 4 chances were independent. | correct | feedback line read against its key; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[1].feedback.byKey.by-years | You divided 1.03 by 6. Multiply it by the sd 0.4082 instead. | correct | feedback line read against its key; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[1].explain.text | Six variants in a family hold the same positions, so choosing among them adds nothing. The best of 4 indepe... | correct | explain; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[2].question | Using 0.420 from part 2, what Sharpe ratio is left of the best variant's 0.95 after the haircut? Give 2 dec... | correct | 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[2].widget.answer | 0.5295 | correct | key; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[2].widget.wrong[0] | twenty-four: 0.15 | correct | slip value recomputed from its named mistake; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[2].widget.wrong[1] | by-years: 0.78 | correct | slip value recomputed from its named mistake; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[2].feedback.correct | $0.95 - 0.420 = 0.53$. | correct | feedback; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[2].feedback.generic | Not quite. Subtract the noise best of part 2 from 0.95. | correct | feedback; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[2].feedback.byKey.twenty-four | You took off the noise best for 24 independent tries, 0.796. Only 4 were independent. | correct | feedback line read against its key; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[2].feedback.byKey.by-years | You took off 0.172, which comes from a slip in part 2. The noise best is 0.420. | correct | feedback line read against its key; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[2].explain.text | A noise best of 0.420 leaves 0.53 of the 0.95. That is the part that may be skill. | correct | explain; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[3].question | With 4 independent tries, a one-sided test at 5% needs $t \ge 2.24$ after the Bonferroni correction. A Shar... | correct | 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[3].widget.answer | 2.327 | correct | key; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[3].widget.wrong[0] | times-sd: 0.39 | correct | slip value recomputed from its named mistake; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[3].widget.wrong[1] | haircut: 1.3 | correct | slip value recomputed from its named mistake; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[3].widget.wrong[2] | by-years: 5.7 | correct | slip value recomputed from its named mistake; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[3].feedback.correct | $t = 0.95/0.4082 \approx 2.33$. | correct | feedback; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[3].feedback.generic | Not quite. Divide the Sharpe ratio 0.95 by its sd, 0.4082. | correct | feedback; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[3].feedback.byKey.times-sd | You multiplied by 0.4082. Divide the Sharpe ratio by its sd. | correct | feedback line read against its key; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[3].feedback.byKey.haircut | You used the 0.53 left after the haircut. The bar is set for the raw 0.95. | correct | feedback line read against its key; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[3].feedback.byKey.by-years | You multiplied by 6. The sd is $1/\sqrt 6$, so $t = 0.95\sqrt 6$. | correct | feedback line read against its key; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[3].explain.text | The best variant has $t = 0.95/0.4082 = 2.33$, which clears 2.24 but only just. A Sharpe ratio of about 0.9... | correct | explain; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[4].question | Using 0.53 from part 3 and $t = 2.33$ against the bar of 2.24, how should the researcher read the 0.95? | correct | 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[4].widget.options[0].text | KEY: It clears the bar for 4 independent tries by a little, and about 0.53 may be skill; confirm it once on... | correct | key; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[4].widget.options[1].text | Count all 24 variants: the bar rises to about 2.87, so 2.33 is noise | correct | key; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[4].widget.options[1].why | Variants in a family hold the same positions, so they add no new chance. The count of independent tries is 4. | correct | wrong option; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[4].widget.options[2].text | Count only the winning family, one try, so the bar is about 1.64 | correct | key; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[4].widget.options[2].why | The three families that lost were tried too. Every family counts. | correct | wrong option; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[4].widget.options[3].text | 0.95 is real, because $t = 2.33$ is above 2.24 | correct | key; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[4].widget.options[3].why | $t = 2.33$ is only 0.09 over a bar built for 4 tries. One run on years held back is what settles it. | correct | wrong option; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[4].feedback.correct | Right. Count the independent tries, not the variants, and keep the last word for years held back from the s... | correct | feedback; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[4].feedback.generic | Not quite. Ask how many independent chances the 24 variants really gave. | correct | feedback; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[4].feedback.byKey.all24 | Variants in a family hold the same positions, so they add no new chance. The count of independent tries is 4. | correct | feedback line read against its key; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[4].feedback.byKey.best-only | The three families that lost were tried too. Every family counts. | correct | feedback line read against its key; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[4].feedback.byKey.real | $t = 2.33$ is only 0.09 over a bar built for 4 tries. One run on years held back is what settles it. | correct | feedback line read against its key; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| problems-3 | items[3].parts[4].explain.text | Counting independent tries sets the bar at $t = 2.24$ and the haircut at 0.42. The 0.95 clears the first an... | correct | explain; 0.4082, 0.420, 0.53, t 2.33, bars 2.24 and 2.87 (p3.carry) |
| review-1 | items[0].prose | A book of 600 loans is split 60/20/20 into training, validation and test. | correct | 0.2 x 600 |
| review-1 | items[0].question | How many loans are in the validation set? | correct | 0.2 x 600 |
| review-1 | items[0].widget.answer | 120 | correct | key; 0.2 x 600 |
| review-1 | items[0].widget.wrong[0] | train: 360 | correct | slip value recomputed from its named mistake; 0.2 x 600 |
| review-1 | items[0].widget.wrong[1] | both: 240 | correct | slip value recomputed from its named mistake; 0.2 x 600 |
| review-1 | items[0].feedback.correct | 20% of 600 is 120. | correct | feedback; 0.2 x 600 |
| review-1 | items[0].feedback.generic | Not quite right. Take 20% of 600. | correct | feedback; 0.2 x 600 |
| review-1 | items[0].feedback.byKey.train | That is the training set, 60%. | correct | feedback line read against its key; 0.2 x 600 |
| review-1 | items[0].feedback.byKey.both | You added validation and test. Validation alone is 20%. | correct | feedback line read against its key; 0.2 x 600 |
| review-1 | items[0].explain.text | Training 360, validation 120, test 120. | correct | explain; 0.2 x 600 |
| review-1 | items[1].prose | A project log reads as follows. Fit on train; score on validation; score on test; change two features; fit ... | correct | test rows used before a change |
| review-1 | items[1].question | Is the final test score clean? | correct | test rows used before a change |
| review-1 | items[1].widget.options[0].text | KEY: No: the test rows were scored before the feature change, so they helped choose the model | correct | key; test rows used before a change |
| review-1 | items[1].widget.options[1].text | Yes: the final score is the only one reported | correct | key; test rows used before a change |
| review-1 | items[1].widget.options[1].why | Reporting only the last score hides the first look. That look changed the features, so the test rows did va... | correct | wrong option; test rows used before a change |
| review-1 | items[1].widget.options[2].text | Yes, because validation rows were used for choosing | correct | key; test rows used before a change |
| review-1 | items[1].widget.options[2].why | They were, but the test rows were also scored before the change, so they took part too. | correct | wrong option; test rows used before a change |
| review-1 | items[1].feedback.correct | The first test score shaped the model, so the test set was touched. | correct | feedback; test rows used before a change |
| review-1 | items[1].feedback.generic | Not quite right. Look at the event just before the feature change. | correct | feedback; test rows used before a change |
| review-1 | items[1].explain.text | Any use of the test rows before the final score, followed by a change, turns them into validation rows. A f... | correct | explain; test rows used before a change |
| review-1 | items[2].prose | A memo reads “5-fold CV MSE 0.18 ± 0.03”, where 0.03 is the sd of the five fold MSEs. | correct | Bengio and Grandvalet (2004), fold scores are dependent |
| review-1 | items[2].question | Which reading is right? | correct | Bengio and Grandvalet (2004), fold scores are dependent |
| review-1 | items[2].widget.options[0].text | KEY: The folds scored about 0.03 either side of 0.18; it is a rough spread, not a confidence interval | correct | key; Bengio and Grandvalet (2004), fold scores are dependent |
| review-1 | items[2].widget.options[1].text | With 95% confidence the true MSE is between 0.12 and 0.24 | correct | key; Bengio and Grandvalet (2004), fold scores are dependent |
| review-1 | items[2].widget.options[1].why | You built an interval from the fold sd. Folds share training rows, so the sd is only a rough guide. | correct | wrong option; Bengio and Grandvalet (2004), fold scores are dependent |
| review-1 | items[2].widget.options[2].text | The standard error of 0.18 is $0.03/\sqrt{5} = 0.013$ | correct | key; Bengio and Grandvalet (2004), fold scores are dependent |
| review-1 | items[2].widget.options[2].why | That formula assumes independent folds. They overlap heavily, so it understates the uncertainty. | correct | wrong option; Bengio and Grandvalet (2004), fold scores are dependent |
| review-1 | items[2].feedback.correct | A rough spread, nothing more. | correct | feedback; Bengio and Grandvalet (2004), fold scores are dependent |
| review-1 | items[2].feedback.generic | Not quite right. Recall what the fold sd measures. | correct | feedback; Bengio and Grandvalet (2004), fold scores are dependent |
| review-1 | items[2].explain.text | The five fold scores vary by about 0.03. Because every two folds share most of their training rows, no simp... | correct | explain; Bengio and Grandvalet (2004), fold scores are dependent |
| review-1 | items[3].prose | You run 10-fold cross-validation on 500 loans. | correct | k - 1 = 9 |
| review-1 | items[3].question | How many of the 10 fitted models use any given loan for fitting? | correct | k - 1 = 9 |
| review-1 | items[3].widget.answer | 9 | correct | key; k - 1 = 9 |
| review-1 | items[3].widget.wrong[0] | one: 1 | correct | slip value recomputed from its named mistake; k - 1 = 9 |
| review-1 | items[3].widget.wrong[1] | ten: 10 | correct | slip value recomputed from its named mistake; k - 1 = 9 |
| review-1 | items[3].feedback.correct | Nine: every model except the one that tests it. | correct | feedback; k - 1 = 9 |
| review-1 | items[3].feedback.generic | Not quite right. Each loan is tested once. | correct | feedback; k - 1 = 9 |
| review-1 | items[3].feedback.byKey.one | One is how often it is tested. | correct | feedback line read against its key; k - 1 = 9 |
| review-1 | items[3].feedback.byKey.ten | In its own test fold the loan cannot be a fitting row. | correct | feedback line read against its key; k - 1 = 9 |
| review-1 | items[3].explain.text | A loan sits in exactly one test fold, so it helps fit the other $k - 1 = 9$ models. | correct | explain; k - 1 = 9 |
| review-1 | items[4].prose | A 5-fold validation curve for ridge gives these numbers. | correct | limit 0.31; largest qualifying alpha is 10 |
| review-1 | items[4].canvas | canvas: table figure, values read into the checks | correct | limit 0.31; largest qualifying alpha is 10 |
| review-1 | items[4].question | Which $\alpha$ does the one-standard-error rule pick? | correct | limit 0.31; largest qualifying alpha is 10 |
| review-1 | items[4].widget.options[0].text | KEY: $\alpha = 10$ | correct | key; limit 0.31; largest qualifying alpha is 10 |
| review-1 | items[4].widget.options[1].text | $\alpha = 1$, the lowest mean | correct | key; limit 0.31; largest qualifying alpha is 10 |
| review-1 | items[4].widget.options[1].why | You took the best mean. The rule moves to the most shrunk model within one sd of it. | correct | wrong option; limit 0.31; largest qualifying alpha is 10 |
| review-1 | items[4].widget.options[2].text | $\alpha = 100$, the largest penalty | correct | key; limit 0.31; largest qualifying alpha is 10 |
| review-1 | items[4].widget.options[2].why | Its mean, 0.36, is above the limit of 0.29 + 0.02 = 0.31. | correct | wrong option; limit 0.31; largest qualifying alpha is 10 |
| review-1 | items[4].widget.options[3].text | $\alpha = 0.1$, the other one within the limit | correct | key; limit 0.31; largest qualifying alpha is 10 |
| review-1 | items[4].widget.options[3].why | It is within the limit, but it is the least shrunk. The rule takes the largest qualifying $\alpha$. | correct | wrong option; limit 0.31; largest qualifying alpha is 10 |
| review-1 | items[4].feedback.correct | Limit 0.31; the largest $\alpha$ under it is 10. | correct | feedback; limit 0.31; largest qualifying alpha is 10 |
| review-1 | items[4].feedback.generic | Not quite right. Add the best setting’s sd to its mean, then find the largest $\alpha$ under that. | correct | feedback; limit 0.31; largest qualifying alpha is 10 |
| review-1 | items[4].explain.text | The best mean is 0.29 at $\alpha = 1$, with sd 0.02, so the limit is 0.31. Both $\alpha = 0.1$ (0.31) and $... | correct | explain; limit 0.31; largest qualifying alpha is 10 |
| review-1 | items[5].prose | A grid search over $k$ for nearest neighbours tried $k = 1, 2, 3, 4, 5$. The best CV score was at $k = 5$. | correct | boundary optimum |
| review-1 | items[5].question | What should you do next? | correct | boundary optimum |
| review-1 | items[5].widget.options[0].text | KEY: Extend the grid to larger $k$ until the CV curve turns up | correct | key; boundary optimum |
| review-1 | items[5].widget.options[1].text | Use $k = 5$, the best tried | correct | key; boundary optimum |
| review-1 | items[5].widget.options[1].why | A best value on the edge only says the curve was still falling there. | correct | wrong option; boundary optimum |
| review-1 | items[5].widget.options[2].text | Check $k = 6$ to 20 on the test set | correct | key; boundary optimum |
| review-1 | items[5].widget.options[2].why | That tunes on the test set. Widen the grid inside the CV on the training rows. | correct | wrong option; boundary optimum |
| review-1 | items[5].feedback.correct | Widen the grid past its edge. | correct | feedback; boundary optimum |
| review-1 | items[5].feedback.generic | Not quite right. Where does the best value sit? | correct | feedback; boundary optimum |
| review-1 | items[5].explain.text | An optimum on the boundary is not yet an optimum. Extend the grid in that direction, still scoring by CV on... | correct | explain; boundary optimum |
| review-1 | items[6].prose | A nested run has 3 outer folds, 4 inner folds and 6 settings. It refits the winner once per outer fold. | correct | 3 x (4 x 6 + 1) = 75 |
| review-1 | items[6].question | How many model fits does it make? | correct | 3 x (4 x 6 + 1) = 75 |
| review-1 | items[6].widget.answer | 75 | correct | key; 3 x (4 x 6 + 1) = 75 |
| review-1 | items[6].widget.wrong[0] | norefit: 72 | correct | slip value recomputed from its named mistake; 3 x (4 x 6 + 1) = 75 |
| review-1 | items[6].widget.wrong[1] | sum: 13 | correct | slip value recomputed from its named mistake; 3 x (4 x 6 + 1) = 75 |
| review-1 | items[6].feedback.correct | $3 \times (4 \times 6 + 1) = 75$. | correct | feedback; 3 x (4 x 6 + 1) = 75 |
| review-1 | items[6].feedback.generic | Not quite right. Use $K(K_{\text{in}}G + 1)$. | correct | feedback; 3 x (4 x 6 + 1) = 75 |
| review-1 | items[6].feedback.byKey.norefit | You left out the 3 refits. | correct | feedback line read against its key; 3 x (4 x 6 + 1) = 75 |
| review-1 | items[6].feedback.byKey.sum | You added the counts. The inner loop runs for every setting in every outer fold: multiply. | correct | feedback line read against its key; 3 x (4 x 6 + 1) = 75 |
| review-1 | items[6].explain.text | $3 \times 4 \times 6 = 72$ inner fits, plus 3 refits, gives 75. | correct | explain; 3 x (4 x 6 + 1) = 75 |
| review-1 | items[7].prose | A team tunes 40 settings on 300 loans. `best_score_` gives MSE 0.150. Nested CV gives 0.170. Later a locked... | correct | 0.020/0.170 = 12%; Cawley and Talbot (2010), selection bias; Varma and Simon (2006) |
| review-1 | items[7].question | What is the best summary for the desk? | correct | 0.020/0.170 = 12%; Cawley and Talbot (2010), selection bias; Varma and Simon (2006) |
| review-1 | items[7].widget.options[0].text | KEY: Expect about 0.17: nested CV predicted the locked score, and 0.150 was flattered by the search | correct | key; 0.020/0.170 = 12%; Cawley and Talbot (2010), selection bias; Varma and Simon (2006) |
| review-1 | items[7].widget.options[1].text | Expect 0.150; the test set was unlucky | correct | key; 0.020/0.170 = 12%; Cawley and Talbot (2010), selection bias; Varma and Simon (2006) |
| review-1 | items[7].widget.options[1].why | Two independent honest measures agree at 0.17. The odd one out is the number that did the choosing. | correct | wrong option; 0.020/0.170 = 12%; Cawley and Talbot (2010), selection bias; Varma and Simon (2006) |
| review-1 | items[7].widget.options[2].text | Expect 0.164, the average of the three | correct | key; 0.020/0.170 = 12%; Cawley and Talbot (2010), selection bias; Varma and Simon (2006) |
| review-1 | items[7].widget.options[2].why | Averaging in a biased number drags the estimate down. Use the honest ones. | correct | wrong option; 0.020/0.170 = 12%; Cawley and Talbot (2010), selection bias; Varma and Simon (2006) |
| review-1 | items[7].widget.options[3].text | Nested CV is broken because it disagrees with best_score_ | correct | key; 0.020/0.170 = 12%; Cawley and Talbot (2010), selection bias; Varma and Simon (2006) |
| review-1 | items[7].widget.options[3].why | It is meant to disagree: the gap is the cost of choosing among 40 settings. | correct | wrong option; 0.020/0.170 = 12%; Cawley and Talbot (2010), selection bias; Varma and Simon (2006) |
| review-1 | items[7].feedback.correct | The number you tuned on is not the number you report. | correct | feedback; 0.020/0.170 = 12%; Cawley and Talbot (2010), selection bias; Varma and Simon (2006) |
| review-1 | items[7].feedback.generic | Not quite right. Which numbers are free of the choice? | correct | feedback; 0.020/0.170 = 12%; Cawley and Talbot (2010), selection bias; Varma and Simon (2006) |
| review-1 | items[7].explain.text | Nested CV and the locked test set both measure the tuned recipe on unseen rows, and they agree. The 0.150 i... | correct | explain; 0.020/0.170 = 12%; Cawley and Talbot (2010), selection bias; Varma and Simon (2006) |
| review-2 | items[0].prose | A model of tomorrow's spread on an index future uses 10-day and 30-day moving averages of the spread. Its l... | correct | time-ordered score; shares as l5.s1 |
| review-2 | items[0].question | Which number should go in the research note? | correct | time-ordered score; shares as l5.s1 |
| review-2 | items[0].widget.options[0].text | KEY: 2.9, the time-ordered score | correct | key; time-ordered score; shares as l5.s1 |
| review-2 | items[0].widget.options[1].text | 1.2, since cross-validation uses all the data | correct | key; time-ordered score; shares as l5.s1 |
| review-2 | items[0].widget.options[1].why | Using all the data in shuffled folds is the problem: most test days have a neighbour in training. | correct | wrong option; time-ordered score; shares as l5.s1 |
| review-2 | items[0].widget.options[2].text | About 2.05, the average of the two | correct | key; time-ordered score; shares as l5.s1 |
| review-2 | items[0].widget.options[2].why | Averaging keeps half of the leak. Report the honest score. | correct | wrong option; time-ordered score; shares as l5.s1 |
| review-2 | items[0].widget.options[3].text | Neither: run shuffled CV again with more folds | correct | key; time-ordered score; shares as l5.s1 |
| review-2 | items[0].widget.options[3].why | More shuffled folds put even more neighbours in training. | correct | wrong option; time-ordered score; shares as l5.s1 |
| review-2 | items[0].feedback.correct | The time-ordered score is the one trading will see. | correct | feedback; time-ordered score; shares as l5.s1 |
| review-2 | items[0].feedback.generic | Not quite right. Pick the score where the model never trains on days near or after the test days. | correct | feedback; time-ordered score; shares as l5.s1 |
| review-2 | items[0].explain.text | With autocorrelation of 0.9 most shuffled test days have their yesterday or tomorrow in training. Only the ... | correct | explain; time-ordered score; shares as l5.s1 |
| review-2 | items[1].prose | `TimeSeriesSplit(n_splits=4)` on 500 rows, numbered from 0. | correct | TimeSeriesSplit(4) on 500 |
| review-2 | items[1].question | What is the first row of the last test block? | correct | TimeSeriesSplit(4) on 500 |
| review-2 | items[1].widget.answer | 400 | correct | key; TimeSeriesSplit(4) on 500 |
| review-2 | items[1].widget.accept | 400: test blocks are $\lfloor 500/5 \rfloor = 100$ rows and start at 100, 200, 300 and 400. | correct | key; TimeSeriesSplit(4) on 500 |
| review-2 | items[1].widget.wrong[0] | first: 100 | correct | slip value recomputed from its named mistake; TimeSeriesSplit(4) on 500 |
| review-2 | items[1].widget.wrong[1] | end: 499 | correct | slip value recomputed from its named mistake; TimeSeriesSplit(4) on 500 |
| review-2 | items[1].widget.wrong[2] | q: 375 | correct | slip value recomputed from its named mistake; TimeSeriesSplit(4) on 500 |
| review-2 | items[1].feedback.correct | Blocks of 100 from row 100: the last starts at 400. | correct | feedback; TimeSeriesSplit(4) on 500 |
| review-2 | items[1].feedback.generic | Not quite right. The block size is $\lfloor n/(k+1) \rfloor$. | correct | feedback; TimeSeriesSplit(4) on 500 |
| review-2 | items[1].feedback.byKey.first | 100 is where the first test block starts. Count forward to the fourth. | correct | feedback line read against its key; TimeSeriesSplit(4) on 500 |
| review-2 | items[1].feedback.byKey.q | 375 splits 500 into four blocks of 125. `TimeSeriesSplit` uses $k + 1 = 5$ pieces. | correct | feedback line read against its key; TimeSeriesSplit(4) on 500 |
| review-2 | items[1].explain.text | The first test starts at $500 - 4 \times 100 = 100$, and each block is 100 rows. The fourth runs from 400 t... | correct | explain; TimeSeriesSplit(4) on 500 |
| review-2 | items[2].prose | Blocked k-fold with a 10-day forward label and an embargo of 3. The test block sits in the middle of the data. | correct | 9 + 9 + 3 |
| review-2 | items[2].question | How many training rows outside the block do the purge and embargo remove? | correct | 9 + 9 + 3 |
| review-2 | items[2].widget.answer | 21 | correct | key; 9 + 9 + 3 |
| review-2 | items[2].widget.accept | 21: $h - 1 = 9$ before, 9 after, and 3 more for the embargo. | correct | key; 9 + 9 + 3 |
| review-2 | items[2].widget.wrong[0] | one-side: 9 | correct | slip value recomputed from its named mistake; 9 + 9 + 3 |
| review-2 | items[2].widget.wrong[1] | h: 23 | correct | slip value recomputed from its named mistake; 9 + 9 + 3 |
| review-2 | items[2].widget.wrong[2] | no-emb: 18 | correct | slip value recomputed from its named mistake; 9 + 9 + 3 |
| review-2 | items[2].feedback.correct | 9 + 9 + 3 = 21. | correct | feedback; 9 + 9 + 3 |
| review-2 | items[2].feedback.generic | Not quite right. Count $h - 1$ on each side, then add the embargo. | correct | feedback; 9 + 9 + 3 |
| review-2 | items[2].feedback.byKey.one-side | That is the side before the block. In k-fold the rows after it overlap too. | correct | feedback line read against its key; 9 + 9 + 3 |
| review-2 | items[2].feedback.byKey.h | You used $h = 10$ rows per side. A 10-day label overlaps $h - 1 = 9$. | correct | feedback line read against its key; 9 + 9 + 3 |
| review-2 | items[2].feedback.byKey.no-emb | You left out the embargo of 3. | correct | feedback line read against its key; 9 + 9 + 3 |
| review-2 | items[2].explain.text | Labels over 10 days overlap the test labels for 9 rows on each side. The embargo removes 3 more after the b... | correct | explain; 9 + 9 + 3 |
| review-2 | items[3].prose | Three walk-forward folds: 100 days with MSE 2.0, 100 days with MSE 2.0, and 40 days with MSE 5.0. | correct | 600/240 |
| review-2 | items[3].question | What is the MSE of the joined out-of-sample predictions? | correct | 600/240 |
| review-2 | items[3].widget.answer | 2.5 | correct | key; 600/240 |
| review-2 | items[3].widget.accept | 2.5: $(200 + 200 + 200)/240$. | correct | key; 600/240 |
| review-2 | items[3].widget.wrong[0] | mean: 3.0 | correct | slip value recomputed from its named mistake; 600/240 |
| review-2 | items[3].feedback.correct | 600 squared-error units over 240 days. | correct | feedback; 600/240 |
| review-2 | items[3].feedback.generic | Not quite right. Weight each fold's MSE by its days. | correct | feedback; 600/240 |
| review-2 | items[3].feedback.byKey.mean | You averaged the three MSEs, giving 40 days the weight of 100. | correct | feedback line read against its key; 600/240 |
| review-2 | items[3].explain.text | Each fold's total squared error is days times MSE: 200, 200 and 200. Over 240 days that is 2.5, not the pla... | correct | explain; 600/240 |
| review-2 | items[4].prose | You walk forward with `TimeSeriesSplit` on a 5-day forward-return label. The features look back only at pas... | correct | h - 1 = 4 |
| review-2 | items[4].question | Which `gap` removes the label overlap without wasting rows? | correct | h - 1 = 4 |
| review-2 | items[4].widget.options[0].text | KEY: `gap=4` | correct | key; h - 1 = 4 |
| review-2 | items[4].widget.options[1].text | `gap=5` | correct | key; h - 1 = 4 |
| review-2 | items[4].widget.options[1].why | Row $s - 5$ uses days $s - 4$ to $s$, and the first test label starts at $s + 1$. It is clean, so 4 is enough. | correct | wrong option; h - 1 = 4 |
| review-2 | items[4].widget.options[2].text | `gap=0` | correct | key; h - 1 = 4 |
| review-2 | items[4].widget.options[2].why | The last 4 training rows have labels that use test days. | correct | wrong option; h - 1 = 4 |
| review-2 | items[4].widget.options[3].text | `gap=20` | correct | key; h - 1 = 4 |
| review-2 | items[4].widget.options[3].why | That throws away 16 clean rows before every block. | correct | wrong option; h - 1 = 4 |
| review-2 | items[4].feedback.correct | $h - 1 = 4$. | correct | feedback; h - 1 = 4 |
| review-2 | items[4].feedback.generic | Not quite right. Count $h - 1$ for a 5-day label. | correct | feedback; h - 1 = 4 |
| review-2 | items[4].explain.text | In walk-forward only rows before the block train the model, and the last $h - 1 = 4$ of them overlap. `gap=... | correct | explain; h - 1 = 4 |
| review-2 | items[5].prose | A signal's five walk-forward folds hit 0.616, 0.600, 0.564, 0.452, 0.424 against a base rate of 0.506. The ... | correct | mean hides the time pattern |
| review-2 | items[5].question | What is the main problem with the note? | correct | mean hides the time pattern |
| review-2 | items[5].widget.options[0].text | KEY: The mean hides that the last two folds, the most recent 500 days, are below the base rate | correct | key; mean hides the time pattern |
| review-2 | items[5].widget.options[1].text | The edge is too small to matter | correct | key; mean hides the time pattern |
| review-2 | items[5].widget.options[1].why | The size is not the main issue. The recent folds are losing, which the mean hides. | correct | wrong option; mean hides the time pattern |
| review-2 | items[5].widget.options[2].text | Five folds are too few to compute a mean | correct | key; mean hides the time pattern |
| review-2 | items[5].widget.options[2].why | Five is enough to average. The problem is that averaging hides the time pattern. | correct | wrong option; mean hides the time pattern |
| review-2 | items[5].widget.options[3].text | The base rate should be 0.5 | correct | key; mean hides the time pattern |
| review-2 | items[5].widget.options[3].why | Using the actual share of up days is right. The problem is the averaging. | correct | wrong option; mean hides the time pattern |
| review-2 | items[5].feedback.correct | Read folds in time order before averaging. | correct | feedback; mean hides the time pattern |
| review-2 | items[5].feedback.generic | Not quite right. Look at the order of the fold scores. | correct | feedback; mean hides the time pattern |
| review-2 | items[5].explain.text | Folds 4 and 5 lose against the base rate while the first three win. The mean blends them into a number that... | correct | explain; mean hides the time pattern |
| review-2 | items[6].prose | A fold of 100 days has hit rate 0.55. | correct | sqrt(0.2475/100) = 0.04975 |
| review-2 | items[6].question | What is its standard error, $\sqrt{p(1-p)/n}$, using $p = 0.55$? Give 4 decimal places. | correct | sqrt(0.2475/100) = 0.04975 |
| review-2 | items[6].widget.answer | 0.0497 | correct | key; sqrt(0.2475/100) = 0.04975 |
| review-2 | items[6].widget.accept | 0.0497: $\sqrt{0.2475/100}$. | correct | key; sqrt(0.2475/100) = 0.04975 |
| review-2 | items[6].widget.wrong[0] | var: 0.0025 | correct | slip value recomputed from its named mistake; sqrt(0.2475/100) = 0.04975 |
| review-2 | items[6].widget.wrong[1] | half: 0.05 | correct | slip value recomputed from its named mistake; sqrt(0.2475/100) = 0.04975 |
| review-2 | items[6].feedback.correct | About 5 points: one 100-day fold is a blunt measure. | correct | feedback; sqrt(0.2475/100) = 0.04975 |
| review-2 | items[6].feedback.generic | Not quite right. Compute $\sqrt{0.55 \times 0.45 / 100}$. | correct | feedback; sqrt(0.2475/100) = 0.04975 |
| review-2 | items[6].feedback.byKey.var | That is the variance. Take its square root. | correct | feedback line read against its key; sqrt(0.2475/100) = 0.04975 |
| review-2 | items[6].feedback.byKey.half | 0.05 uses $p = 0.5$. The question says $p = 0.55$. | correct | feedback line read against its key; sqrt(0.2475/100) = 0.04975 |
| review-2 | items[6].explain.text | $0.55 \times 0.45 = 0.2475$, over 100 is 0.002475, whose root is about 0.0497. A fold at 0.50 would be just... | correct | explain; sqrt(0.2475/100) = 0.04975 |
| review-2 | items[7].prose | On the same sticky data, shuffled CV flatters a 5-neighbour model 2.2 times. It flatters a three-coefficien... | correct | ratios 2.19 and 1.09 reproduced |
| review-2 | items[7].question | Which model would purging and time order change most, and why? | correct | ratios 2.19 and 1.09 reproduced |
| review-2 | items[7].widget.options[0].text | KEY: The nearest-neighbour model, because it reads predictions straight off the rows closest to the test day | correct | key; ratios 2.19 and 1.09 reproduced |
| review-2 | items[7].widget.options[1].text | The ridge model, because the penalty interacts with the folds | correct | key; ratios 2.19 and 1.09 reproduced |
| review-2 | items[7].widget.options[1].why | The penalty does not look at neighbours. Ridge fits one line through all rows. | correct | wrong option; ratios 2.19 and 1.09 reproduced |
| review-2 | items[7].widget.options[2].text | Both equally, since the data are the same | correct | key; ratios 2.19 and 1.09 reproduced |
| review-2 | items[7].widget.options[2].why | The data leak equally, but only a model that can memorise rows can use the leak fully. | correct | wrong option; ratios 2.19 and 1.09 reproduced |
| review-2 | items[7].feedback.correct | Flexible models exploit leaky neighbours most. | correct | feedback; ratios 2.19 and 1.09 reproduced |
| review-2 | items[7].feedback.generic | Not quite right. Ask which model can copy individual rows. | correct | feedback; ratios 2.19 and 1.09 reproduced |
| review-2 | items[7].explain.text | A nearest-neighbour forecast is an average of a few training rows, so leaky neighbours flow straight into i... | correct | explain; ratios 2.19 and 1.09 reproduced |
| review-3 | items[0].prose | A model predicts each share's return over days 1 to 21 at the close of day 0. One feature is the size of th... | correct | known on day 15 |
| review-3 | items[0].question | Can the feature be used? | correct | known on day 15 |
| review-3 | items[0].widget.options[0].text | KEY: No: for most shares it is known only on about day 15 | correct | key; known on day 15 |
| review-3 | items[0].widget.options[1].text | Yes: earnings are fundamental data, not prices | correct | key; known on day 15 |
| review-3 | items[0].widget.options[1].why | The kind of data does not matter. What matters is when it was known, and here that is after day 0. | correct | wrong option; known on day 15 |
| review-3 | items[0].widget.options[2].text | Yes, if it is lagged by one day | correct | key; known on day 15 |
| review-3 | items[0].widget.options[2].why | A one-day lag still leaves it known around day 14, inside the label window. | correct | wrong option; known on day 15 |
| review-3 | items[0].widget.options[3].text | Yes, for shares reporting after day 21 | correct | key; known on day 15 |
| review-3 | items[0].widget.options[3].why | For those the surprise is not known yet either, so it cannot be computed on day 0. | correct | wrong option; known on day 15 |
| review-3 | items[0].feedback.correct | Known on day 15, used on day 0: target leakage. | correct | feedback; known on day 15 |
| review-3 | items[0].feedback.generic | Not quite right. Compare when the surprise is known with day 0. | correct | feedback; known on day 15 |
| review-3 | items[0].feedback.byKey.yes | Fundamental data leak as easily as prices. Ask when the value was known. | correct | feedback line read against its key; known on day 15 |
| review-3 | items[0].explain.text | The surprise is known only when the report comes out, inside the label window. It also moves the price the ... | correct | explain; known on day 15 |
| review-3 | items[1].prose | You have 150 rows and 2,000 candidate features, all noise. Each step below is fitted once on all rows, befo... | correct | selection reads y (ESL 7.10.2) |
| review-3 | items[1].question | Which step inflates the CV score the most? | correct | selection reads y (ESL 7.10.2) |
| review-3 | items[1].widget.options[0].text | KEY: Keeping the 20 features most correlated with $y$ | correct | key; selection reads y (ESL 7.10.2) |
| review-3 | items[1].widget.options[1].text | Standardising every feature | correct | key; selection reads y (ESL 7.10.2) |
| review-3 | items[1].widget.options[1].why | A scaler learns from $X$ only; its leak is close to 0. The large leaks read $y$. | correct | wrong option; selection reads y (ESL 7.10.2) |
| review-3 | items[1].widget.options[2].text | PCA to 10 components | correct | key; selection reads y (ESL 7.10.2) |
| review-3 | items[1].widget.options[2].why | PCA uses $X$ only. On the seeded data of Lesson 10 its leak rounded to 0.00. | correct | wrong option; selection reads y (ESL 7.10.2) |
| review-3 | items[1].widget.options[3].text | Taking logs of positive features | correct | key; selection reads y (ESL 7.10.2) |
| review-3 | items[1].widget.options[3].why | A log has nothing to fit, so it cannot leak at all. | correct | wrong option; selection reads y (ESL 7.10.2) |
| review-3 | items[1].feedback.correct | Selection reads the labels, test labels included. | correct | feedback; selection reads y (ESL 7.10.2) |
| review-3 | items[1].feedback.generic | Not quite right. Find the step that looks at $y$. | correct | feedback; selection reads y (ESL 7.10.2) |
| review-3 | items[1].feedback.byKey.pca | PCA uses $X$ only. The large leaks come from steps fitted on $y$. | correct | feedback line read against its key; selection reads y (ESL 7.10.2) |
| review-3 | items[1].explain.text | Choosing 20 of 2,000 by correlation with all labels picks columns that fit every fold's noise. In Lesson 10... | correct | explain; selection reads y (ESL 7.10.2) |
| review-3 | items[2].prose | A share database drops delisted firms. Over the period 20% of firms were delisted, and they returned 15 poi... | correct | 0.20 x 15 = 3 |
| review-3 | items[2].question | By the survivorship-gap formula, how far does the database overstate the average firm's return? | correct | 0.20 x 15 = 3 |
| review-3 | items[2].widget.answer | 0.03 | correct | key; 0.20 x 15 = 3 |
| review-3 | items[2].widget.accept | 3 points: $0.20 \times 15$. | correct | key; 0.20 x 15 = 3 |
| review-3 | items[2].widget.wrong[0] | fifteen: 0.15 | correct | slip value recomputed from its named mistake; 0.20 x 15 = 3 |
| review-3 | items[2].widget.wrong[1] | twenty: 0.2 | correct | slip value recomputed from its named mistake; 0.20 x 15 = 3 |
| review-3 | items[2].feedback.correct | $0.20 \times 15 = 3$ points a year. | correct | feedback; 0.20 x 15 = 3 |
| review-3 | items[2].feedback.generic | Not quite right. Multiply the share of firms delisted by how much worse they did. | correct | feedback; 0.20 x 15 = 3 |
| review-3 | items[2].feedback.byKey.fifteen | That is the gap between dead and alive firms. Only 20% died, so multiply by 0.20. | correct | feedback line read against its key; 0.20 x 15 = 3 |
| review-3 | items[2].explain.text | $P(S^c)\,(E[R \mid S] - E[R \mid S^c]) = 0.20 \times 15 = 3$ points a year. On Lesson 11's panel, 25% death... | correct | explain; 0.20 x 15 = 3 |
| review-3 | items[3].prose | A researcher tries 20 independent noise strategies on 4 years of data and keeps the best. | correct | sqrt(2 ln 20)/2 = 1.224; E max of 20 = 1.8675 |
| review-3 | items[3].question | By the rule of thumb $\sqrt{2\ln N}/\sqrt T$, what Sharpe can the best reach from luck alone? | correct | sqrt(2 ln 20)/2 = 1.224; E max of 20 = 1.8675 |
| review-3 | items[3].widget.answer | 1.22 | correct | key; sqrt(2 ln 20)/2 = 1.224; E max of 20 = 1.8675 |
| review-3 | items[3].widget.accept | 1.22: $\sqrt{2 \ln 20} / 2 = 2.448 / 2$. | correct | key; sqrt(2 ln 20)/2 = 1.224; E max of 20 = 1.8675 |
| review-3 | items[3].widget.wrong[0] | nosqrt: 2.45 | correct | slip value recomputed from its named mistake; sqrt(2 ln 20)/2 = 1.224; E max of 20 = 1.8675 |
| review-3 | items[3].widget.wrong[1] | overT: 0.61 | correct | slip value recomputed from its named mistake; sqrt(2 ln 20)/2 = 1.224; E max of 20 = 1.8675 |
| review-3 | items[3].feedback.correct | $2.448 / 2 = 1.22$. | correct | feedback; sqrt(2 ln 20)/2 = 1.224; E max of 20 = 1.8675 |
| review-3 | items[3].feedback.generic | Not quite right. Compute $\sqrt{2 \ln 20}$, then divide by $\sqrt 4 = 2$. | correct | feedback; sqrt(2 ln 20)/2 = 1.224; E max of 20 = 1.8675 |
| review-3 | items[3].feedback.byKey.nosqrt | You stopped at $\sqrt{2\ln 20}$. Divide by $\sqrt 4$. | correct | feedback line read against its key; sqrt(2 ln 20)/2 = 1.224; E max of 20 = 1.8675 |
| review-3 | items[3].feedback.byKey.overT | You divided by 4. The spread of a Sharpe falls with $\sqrt T$, so divide by 2. | correct | feedback line read against its key; sqrt(2 ln 20)/2 = 1.224; E max of 20 = 1.8675 |
| review-3 | items[3].explain.text | $\sqrt{2 \ln 20} = 2.448$, and over 4 years that is $2.448/2 = 1.22$. The simulated mean is lower, $1.8675/... | correct | explain; sqrt(2 ln 20)/2 = 1.224; E max of 20 = 1.8675 |
| review-3 | items[4].prose | A weekly model predicts at the close of day 0 the return over days 1 to 5. By mistake the 5-day momentum fe... | correct | days 1 and 2; canvas hr[2] = 0.53 |
| review-3 | items[4].question | How many days of the label does the feature contain? | correct | days 1 and 2; canvas hr[2] = 0.53 |
| review-3 | items[4].widget.answer | 2 | correct | key; days 1 and 2; canvas hr[2] = 0.53 |
| review-3 | items[4].widget.accept | 2 exactly: days 1 and 2. | correct | key; days 1 and 2; canvas hr[2] = 0.53 |
| review-3 | items[4].widget.wrong[0] | five: 5 | correct | slip value recomputed from its named mistake; days 1 and 2; canvas hr[2] = 0.53 |
| review-3 | items[4].widget.wrong[1] | three: 3 | correct | slip value recomputed from its named mistake; days 1 and 2; canvas hr[2] = 0.53 |
| review-3 | items[4].feedback.correct | Days 1 and 2. | correct | feedback; days 1 and 2; canvas hr[2] = 0.53 |
| review-3 | items[4].feedback.generic | Not quite right. List the days of the feature window after day 0. | correct | feedback; days 1 and 2; canvas hr[2] = 0.53 |
| review-3 | items[4].feedback.byKey.three | You counted day 0. The label starts on day 1. | correct | feedback line read against its key; days 1 and 2; canvas hr[2] = 0.53 |
| review-3 | items[4].feedback.byKey.five | The window ends on day 2, so only days 1 and 2 overlap. | correct | feedback line read against its key; days 1 and 2; canvas hr[2] = 0.53 |
| review-3 | items[4].explain.text | The window covers days −2 to 2; days 1 and 2 are label days. In Lesson 9's noise simulation, 2 days of over... | correct | explain; days 1 and 2; canvas hr[2] = 0.53 |
| review-3 | items[5].prose | At today's close you predict tomorrow's return. One feature z-scores the share's return over the last 60 da... | correct | all inputs known at the close |
| review-3 | items[5].question | Does it leak? | correct | all inputs known at the close |
| review-3 | items[5].widget.options[0].text | KEY: No: every input is known at today's close | correct | key; all inputs known at the close |
| review-3 | items[5].widget.options[1].text | Yes: it uses today's return | correct | key; all inputs known at the close |
| review-3 | items[5].widget.options[1].why | Today's return is known at today's close, when the prediction is made. Only data after the close leaks. | correct | wrong option; all inputs known at the close |
| review-3 | items[5].widget.options[2].text | Yes: the z-score is fitted on data | correct | key; all inputs known at the close |
| review-3 | items[5].widget.options[2].why | It is fitted, but only on the past 60 days. A fit leaks when it sees rows after the prediction. | correct | wrong option; all inputs known at the close |
| review-3 | items[5].widget.options[3].text | Only if it is cross-sectional | correct | key; all inputs known at the close |
| review-3 | items[5].widget.options[3].why | Across shares or across time, the test is the same: are all inputs known at the close? | correct | wrong option; all inputs known at the close |
| review-3 | items[5].feedback.correct | A rolling window that ends at the prediction time is safe. | correct | feedback; all inputs known at the close |
| review-3 | items[5].feedback.generic | Not quite right. Check whether each input exists at today's close. | correct | feedback; all inputs known at the close |
| review-3 | items[5].feedback.byKey.yes | Today's return is known at today's close, the moment of prediction. | correct | feedback line read against its key; all inputs known at the close |
| review-3 | items[5].explain.text | All 60 days, today's included, end at the prediction time, so known $\le t$ holds. Had the label been today... | correct | explain; all inputs known at the close |
| review-3 | items[6].prose | Four ways to pick the universe for a 2010 to 2024 backtest of UK large caps. | correct | as-of universe with dead firms |
| review-3 | items[6].question | Which is free of look-ahead and survivorship? | correct | as-of universe with dead firms |
| review-3 | items[6].widget.options[0].text | KEY: The 100 largest shares as of each rebalance date, dead firms kept | correct | key; as-of universe with dead firms |
| review-3 | items[6].widget.options[1].text | Today's 100 largest shares | correct | key; as-of universe with dead firms |
| review-3 | items[6].widget.options[1].why | Today's largest are the firms that grew after 2010. That is look-ahead in the choice of firms. | correct | wrong option; as-of universe with dead firms |
| review-3 | items[6].widget.options[2].text | Shares listed for all of 2010 to 2024 | correct | key; as-of universe with dead firms |
| review-3 | items[6].widget.options[2].why | A full-history filter drops every firm that died, as `dropna(axis=1)` did in Lesson 11. | correct | wrong option; as-of universe with dead firms |
| review-3 | items[6].widget.options[3].text | The 100 largest of 2010, dropping any that later delisted | correct | key; as-of universe with dead firms |
| review-3 | items[6].widget.options[3].why | Starting from 2010 is right; dropping later delistings brings survivorship back. | correct | wrong option; as-of universe with dead firms |
| review-3 | items[6].feedback.correct | Point-in-time membership, dead firms kept. | correct | feedback; as-of universe with dead firms |
| review-3 | items[6].feedback.generic | Not quite right. Ask, for each option, whether it uses information from after the rebalance date. | correct | feedback; as-of universe with dead firms |
| review-3 | items[6].feedback.byKey.full | That filter removes every firm that died before 2024. | correct | feedback line read against its key; as-of universe with dead firms |
| review-3 | items[6].explain.text | Only the as-of list uses nothing after each date. Keep delisted firms and their delisting returns so the de... | correct | explain; as-of universe with dead firms |
| review-3 | items[7].prose | A search tried 50 lookbacks of one trend rule, from 100 to 149 days, whose results move almost exactly toge... | correct | correlated tries count as about one |
| review-3 | items[7].question | About how many effective trials is that? | correct | correlated tries count as about one |
| review-3 | items[7].widget.options[0].text | KEY: About 6 | correct | key; correlated tries count as about one |
| review-3 | items[7].widget.options[1].text | 55 | correct | key; correlated tries count as about one |
| review-3 | items[7].widget.options[1].why | You counted every run. Lookbacks that move together are close to one trial. | correct | wrong option; correlated tries count as about one |
| review-3 | items[7].widget.options[2].text | 5 | correct | key; correlated tries count as about one |
| review-3 | items[7].widget.options[2].why | The trend rule family is itself at least one trial. | correct | wrong option; correlated tries count as about one |
| review-3 | items[7].widget.options[3].text | 1 | correct | key; correlated tries count as about one |
| review-3 | items[7].widget.options[3].why | The 5 unrelated signals are separate chances to get lucky. | correct | wrong option; correlated tries count as about one |
| review-3 | items[7].feedback.correct | One trend family plus five signals: about 6. | correct | feedback; correlated tries count as about one |
| review-3 | items[7].feedback.generic | Not quite right. Count groups of tries that move together as about one. | correct | feedback; correlated tries count as about one |
| review-3 | items[7].feedback.byKey.55 | You counted raw runs. Nearly identical lookbacks add almost nothing to choose between. | correct | feedback line read against its key; correlated tries count as about one |
| review-3 | items[7].explain.text | Nearly perfectly correlated lookbacks behave as about one try, as in Lesson 12's correlated searches. With ... | correct | explain; correlated tries count as about one |
| review-3 | items[8].prose | A team holds out 2023 as a test set. Over six months they score 15 versions of their model on it, fixing so... | correct | a test set used 15 times |
| review-3 | items[8].question | What is the 2023 score now? | correct | a test set used 15 times |
| review-3 | items[8].widget.options[0].text | KEY: The best of 15 tries on 2023, so it carries selection inflation | correct | key; a test set used 15 times |
| review-3 | items[8].widget.options[1].text | An honest test score: 2023 was never used for training | correct | key; a test set used 15 times |
| review-3 | items[8].widget.options[1].why | No model was trained on 2023, but 2023 chose among 15 versions. That makes it part of the search. | correct | wrong option; a test set used 15 times |
| review-3 | items[8].widget.options[2].text | A validation score, which is fine to report | correct | key; a test set used 15 times |
| review-3 | items[8].widget.options[2].why | A validation score is fine as a choosing tool. Reported as the final score, it is inflated. | correct | wrong option; a test set used 15 times |
| review-3 | items[8].widget.options[3].text | More reliable, since it was checked 15 times | correct | key; a test set used 15 times |
| review-3 | items[8].widget.options[3].why | Each look was a new try on the same year. More looks mean more inflation. | correct | wrong option; a test set used 15 times |
| review-3 | items[8].feedback.correct | A test set used 15 times is a validation set. | correct | feedback; a test set used 15 times |
| review-3 | items[8].feedback.generic | Not quite right. Ask what 2023 was used for. | correct | feedback; a test set used 15 times |
| review-3 | items[8].feedback.byKey.honest | No training, but 2023 still chose the winner among 15. Selection is a use. | correct | feedback line read against its key; a test set used 15 times |
| review-3 | items[8].explain.text | Every look that led to a change was a trial on 2023. Lock a fresh period, such as 2024, and score the chose... | correct | explain; a test set used 15 times |
