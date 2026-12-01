# Claim ledger: ensembles levels 1 to 3, audit round 1 (audit14)

Commit read: `e38c306`. One row per prose line, question, option, distractor reason, hint, feedback line, accept line, key, slip, caption, summary line, model answer and rubric line of the 21 files. Basis is given per screen or item (a source with section, a derivation, or a check id in `docs/reports/ensembles-L1-3-concepts.py`); rows that are not `correct` carry their own basis and the finding number in `docs/reviews/audit-ensembles-1-3.md`.

Rows: 3686. Verdicts: correct 3654, imprecise 12, misleading 7, wrong 13, unverified 0.

Sources cited by short name: ESL = Hastie, Tibshirani and Friedman, *The Elements of Statistical Learning* (2nd ed.); ISLR = James, Witten, Hastie and Tibshirani, *An Introduction to Statistical Learning*; Breiman et al. (1984) = *Classification and Regression Trees*; Breiman (1996) = Bagging predictors; Breiman (2001) = Random forests; Friedman (2001) = Greedy function approximation; Lopez de Prado (2018) = *Advances in Financial Machine Learning*; sklearn = scikit-learn 1.6.1 documentation and source.


## l1-yes-no-questions.json

| JSON path | Claim | Verdict | Basis |
|---|---|---|---|
| `objectives[0]` | Grow a tree by choosing the best split at each step. | correct | Restates screens 2 to 5 and 10; same basis (ESL 9.2). |
| `objectives[1]` | Read a fitted tree as rules and follow a loan to its leaf. | correct | same basis as the row above for this screen or item |
| `screens[0].prose` | Twelve loans a lender made last year. **Leverage** is debt over yearly earnings; **cover** is … | correct | Recount of the 12-loan table: five loans have leverage above 3 (2, 4, 7, 9, 11); loan 4 repaid and loan 5 (2.2) defaulted, so 2 errors. Script check l1.rule. |
| `screens[0].canvas.state.caption` | D = default, R = repaid. Leverage and cover are multiples. | correct | same basis as the row above for this screen or item |
| `screens[0].question` | Tap every loan the rule gets wrong. | correct | same basis as the row above for this screen or item |
| `screens[0].widget.answer` | key = ["r3", "r4"] | correct | same basis as the row above for this screen or item |
| `screens[0].widget.wrong[0]` | slip only-high = ["r3"] | correct | same basis as the row above for this screen or item |
| `screens[0].widget.wrong[1]` | slip only-low = ["r4"] | correct | same basis as the row above for this screen or item |
| `screens[0].hints[0].text` | For each loan, ask: is leverage above 3? Then compare the rule's call with the outcome. | correct | same basis as the row above for this screen or item |
| `screens[0].hints[1].text` | These five loans have leverage above 3, so the rule calls each one a default. | correct | same basis as the row above for this screen or item |
| `screens[0].hints[2].text` | Loan 4 (leverage 4.1) was repaid. Below 3, look for a loan that still defaulted. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.correct` | Two of the twelve: loan 4 and loan 5. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.generic` | Not quite right. Apply the rule to each row, then keep the rows where its call and the outcome… | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.byKey.only-high` | Loan 4 is one mistake. The rule also calls every loan at or below 3 repaid; one of those defau… | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.byKey.only-low` | Loan 5 is one mistake. Among the five loans above 3, one was repaid. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.byKey.r1` | Loan 2 has leverage 3.8 and defaulted, as the rule says. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.byKey.r6` | Loan 7 has leverage 5.0 and defaulted, as the rule says. | correct | same basis as the row above for this screen or item |
| `screens[0].explain.text` | The rule calls the five loans above 3 defaults; loan 4 among them was repaid. It calls the oth… | correct | same basis as the row above for this screen or item |
| `screens[1].prose` | Any question of the form *is a feature above a number?* splits the loans in two. Each side the… | correct | Recount of each candidate split from the table (4D1R/1D6R, 3D3R/2D4R, 2D0R/3D7R twice); minority sums 2, 5, 3, 3. Script check l1.splits. Split = feature plus threshold, ESL 9.2. |
| `screens[1].canvas.state.caption` | D = default, R = repaid. | correct | same basis as the row above for this screen or item |
| `screens[1].question` | Tap the question whose sides make the fewest mistakes. | correct | same basis as the row above for this screen or item |
| `screens[1].widget.answer` | key = ["r0"] | correct | same basis as the row above for this screen or item |
| `screens[1].hints[0].text` | On each side, the loans outside the majority are the mistakes. | correct | same basis as the row above for this screen or item |
| `screens[1].hints[1].text` | Row 2's yes side is a 3 and 3 tie, so 3 loans are wrong there. The no side adds 2 more mistake… | correct | same basis as the row above for this screen or item |
| `screens[1].hints[2].text` | Mistakes per row: 1 + 1 = 2, 3 + 2 = 5, 0 + 3 = 3 and 0 + 3 = 3. | correct | same basis as the row above for this screen or item |
| `screens[1].feedback.correct` | Leverage above 3 makes 2 mistakes, the fewest. | correct | same basis as the row above for this screen or item |
| `screens[1].feedback.generic` | Not quite right. Add the minority counts on the two sides of each row and pick the smallest to… | correct | same basis as the row above for this screen or item |
| `screens[1].feedback.byKey.r1` | That question splits the loans 6 and 6, but its yes side is a coin flip. It makes 5 mistakes. | correct | same basis as the row above for this screen or item |
| `screens[1].feedback.byKey.r2` | Its yes side is pure, but it holds only 2 loans. The no side still gets 3 wrong. | correct | same basis as the row above for this screen or item |
| `screens[1].feedback.byKey.r3` | Its yes side is pure, but it holds only 2 loans. The no side still gets 3 wrong. | correct | same basis as the row above for this screen or item |
| `screens[1].explain.text` | Counting the minorities gives 2, 5, 3 and 3 mistakes. A question with a threshold is called a … | correct | same basis as the row above for this screen or item |
| `screens[2].prose` | The split sent 5 loans to the yes side, leverage above 3. Each side now gets its own question,… | correct | High-leverage node covers are 2.2, 4.5, 3.5, 1.5, 2.9; only loan 4 (4.5) repaid, so cover at 4 separates. Greedy top-down growth: ESL 9.2.2, ISLR 8.1.1 (recursive binary splitting). |
| `screens[2].question` | Which question splits these 5 loans perfectly? | correct | same basis as the row above for this screen or item |
| `screens[2].widget.options[0].text` | Cover below 4? | correct | same basis as the row above for this screen or item |
| `screens[2].widget.options[1].text` | Leverage above 4.25? | correct | same basis as the row above for this screen or item |
| `screens[2].widget.options[1].why` | You split on leverage again. Loan 4 (4.1, repaid) lands beside loans 2 and 9, which defaulted,… | correct | same basis as the row above for this screen or item |
| `screens[2].widget.options[2].text` | Leverage above 3.5? | correct | same basis as the row above for this screen or item |
| `screens[2].widget.options[2].why` | Loan 4 (4.1) is above 3.5 with three defaults. That side still holds a mistake. | correct | same basis as the row above for this screen or item |
| `screens[2].widget.options[3].text` | None: this side already predicts default | correct | same basis as the row above for this screen or item |
| `screens[2].widget.options[3].why` | It predicts default and gets loan 4 wrong. A question can still fix that, so we keep going. | correct | same basis as the row above for this screen or item |
| `screens[2].hints[0].text` | Which loan is the odd one out on this side? | correct | same basis as the row above for this screen or item |
| `screens[2].hints[1].text` | Loan 4 is the only repaid loan. What sets it apart from the four defaults? | correct | same basis as the row above for this screen or item |
| `screens[2].hints[2].text` | Loan 4 has cover 4.5; the four defaults have cover 3.5 or less. A threshold between them separ… | correct | same basis as the row above for this screen or item |
| `screens[2].feedback.correct` | Cover below 4 puts the four defaults on one side and loan 4 on the other. | correct | same basis as the row above for this screen or item |
| `screens[2].feedback.generic` | Not quite right. Find the feature on which loan 4 sits apart from the other four. | correct | same basis as the row above for this screen or item |
| `screens[2].explain.text` | Loan 4 has the highest cover of the five, so *cover below 4* isolates it. On the low-leverage … | correct | same basis as the row above for this screen or item |
| `screens[3].prose` | Each node shows its loans. The labels on the branches are the answers that lead there. Slide t… | correct | A pure node has zero impurity so no split lowers it; scikit-learn stops at pure nodes (DecisionTreeClassifier docs, max_depth=None: nodes expanded until all leaves are pure). Script fits the depth-2 tree, 0 training errors. |
| `screens[3].canvas.derive.caption` | Depth {{d}}: {{params.err[d]}} of 12 loans misclassified. | correct | same basis as the row above for this screen or item |
| `screens[3].question` | At depth 2 one leaf holds 4 D and 0 R. Should the tree ask another question there? | correct | same basis as the row above for this screen or item |
| `screens[3].widget.options[0].text` | No: the leaf is pure, so no question can make it purer | correct | same basis as the row above for this screen or item |
| `screens[3].widget.options[1].text` | Yes: every leaf should reach the same depth | correct | same basis as the row above for this screen or item |
| `screens[3].widget.options[1].why` | Growth stops branch by branch. A pure leaf has nothing left to separate. | correct | same basis as the row above for this screen or item |
| `screens[3].widget.options[2].text` | Yes: another question always cuts mistakes | correct | same basis as the row above for this screen or item |
| `screens[3].widget.options[2].why` | That leaf has no mistakes to cut. Any split would leave two leaves that both predict default. | correct | same basis as the row above for this screen or item |
| `screens[3].feedback.correct` | A pure node is where growth stops. | correct | same basis as the row above for this screen or item |
| `screens[3].feedback.generic` | Not quite right. Count the mistakes inside that leaf. | correct | same basis as the row above for this screen or item |
| `screens[3].explain.text` | At depth 2 every leaf is pure and the tree makes no mistakes on these 12 loans. A pure node is… | correct | same basis as the row above for this screen or item |
| `screens[4].prose` | Plot each loan by leverage and cover. Each question cuts the plane along a line parallel to an… | correct | Axis-parallel splits give rectangular leaves (ESL 9.2.1, figure 9.2). New loan (1.4, 0.9): leverage <= 3 and cover <= 1.5, the leaf holding only loan 5. Script check l1.leaf. |
| `screens[4].canvas.derive.caption` | Depth {{d}}. Orange dots defaulted, green dots were repaid; the shading is the tree's predicti… | correct | same basis as the row above for this screen or item |
| `screens[4].question` | Tap every training loan that shares the new loan's leaf. | correct | same basis as the row above for this screen or item |
| `screens[4].widget.answer` | key = ["L5"] | correct | same basis as the row above for this screen or item |
| `screens[4].hints[0].text` | Answer the root question first: is leverage 1.4 above 3? | correct | same basis as the row above for this screen or item |
| `screens[4].hints[1].text` | The new loan is left of the leverage line. Now ask: is its cover below 1.5? | correct | same basis as the row above for this screen or item |
| `screens[4].hints[2].text` | Leverage 1.4 is at most 3 and cover 0.9 is at most 1.5: the bottom-left rectangle. One trainin… | correct | same basis as the row above for this screen or item |
| `screens[4].feedback.correct` | Only loan 5 shares the leaf, so the tree predicts default. | correct | same basis as the row above for this screen or item |
| `screens[4].feedback.generic` | Not quite right. Follow the two questions in order, leverage first and then cover, and tap the… | correct | same basis as the row above for this screen or item |
| `screens[4].feedback.byKey.L12` | Loan 12 is left of the leverage line too, but its cover of 2.0 is above the line at 1.5. | correct | same basis as the row above for this screen or item |
| `screens[4].feedback.byKey.L8` | Loan 8 is left of the leverage line too, but its cover of 1.8 is above the line at 1.5. | correct | same basis as the row above for this screen or item |
| `screens[4].feedback.byKey.L9` | Loan 9 has leverage 3.2, just right of the line at 3, so it sits in another leaf. | correct | same basis as the row above for this screen or item |
| `screens[4].explain.text` | Leverage 1.4 is left of the line at 3, and cover 0.9 is below the line at 1.5. Each question i… | correct | same basis as the row above for this screen or item |
| `screens[5].prose` | A colleague prefers *cover below 2.7?* as the first question. It splits the loans 6 and 6, so … | correct | Same counts as screen 2; split quality is judged by impurity of the children, not balance (ESL 9.2.3). |
| `screens[5].question` | Which first question should the tree ask? | correct | same basis as the row above for this screen or item |
| `screens[5].widget.options[0].text` | Leverage above 3: its sides are purer, with 2 mistakes against 5 | correct | same basis as the row above for this screen or item |
| `screens[5].widget.options[1].text` | Cover below 2.7: even groups give each side more data | correct | same basis as the row above for this screen or item |
| `screens[5].widget.options[1].why` | You chose by the sizes of the sides. Its yes side is 3 and 3, a coin flip: the question told u… | correct | same basis as the row above for this screen or item |
| `screens[5].widget.options[2].text` | Either: both use one threshold on one feature | correct | same basis as the row above for this screen or item |
| `screens[5].widget.options[2].why` | Both are one threshold, but they leave different mistakes: 2 against 5. | correct | same basis as the row above for this screen or item |
| `screens[5].widget.options[3].text` | Cover below 2.7: lenders care most about cover | correct | same basis as the row above for this screen or item |
| `screens[5].widget.options[3].why` | The tree holds no view on which feature matters. It counts how pure each side is. | correct | same basis as the row above for this screen or item |
| `screens[5].hints[0].text` | Count the mistakes each question leaves, not the loans on each side. | correct | same basis as the row above for this screen or item |
| `screens[5].hints[1].text` | Cover below 2.7 leaves a 3 and 3 side: 3 mistakes there alone. | correct | same basis as the row above for this screen or item |
| `screens[5].hints[2].text` | Leverage: 1 + 1 = 2 mistakes. Cover: 3 + 2 = 5 mistakes. | correct | same basis as the row above for this screen or item |
| `screens[5].feedback.correct` | Purity wins: 2 mistakes against 5. | correct | same basis as the row above for this screen or item |
| `screens[5].feedback.generic` | Not quite right. Compare the mistakes each question leaves, not the group sizes. | correct | same basis as the row above for this screen or item |
| `screens[5].feedback.byKey.even` | You picked the question that balances the group sizes. A split earns its place by purifying th… | correct | same basis as the row above for this screen or item |
| `screens[5].explain.text` | Group size is not the goal. *Cover below 2.7* leaves a side that is half defaults, so it makes… | correct | same basis as the row above for this screen or item |
| `screens[6].prose` | You grew the tree by hand: best question at the root, then the best question inside each side.… | correct | CART recipe, ESL 9.2.2. Greedy is not optimal: balanced XOR has zero first-split gain yet depth 2 separates it (Hyafil and Rivest 1976 for optimal trees being NP-complete). |
| `screens[6].question` | Put the steps of growing a tree in order. | correct | same basis as the row above for this screen or item |
| `screens[6].widget.lines[0].text` | Put every training loan in one node, the root. | correct | same basis as the row above for this screen or item |
| `screens[6].widget.lines[1].text` | If the node is pure or at the depth limit, stop: it is a leaf predicting its majority. | correct | same basis as the row above for this screen or item |
| `screens[6].widget.lines[2].text` | Otherwise try every feature, and every threshold between neighbouring values. | correct | same basis as the row above for this screen or item |
| `screens[6].widget.lines[3].text` | Keep the split whose two sides make the fewest mistakes. | correct | same basis as the row above for this screen or item |
| `screens[6].widget.lines[4].text` | Send each loan to the side its answer picks, then run the stopping test on each side. | correct | same basis as the row above for this screen or item |
| `screens[6].widget.answer` | key = ["root", "stop", "try", "keep", "recur"] | correct | same basis as the row above for this screen or item |
| `screens[6].hints[0].text` | Where does every loan start? | correct | same basis as the row above for this screen or item |
| `screens[6].hints[1].text` | The stopping test comes before any search for a question. | correct | same basis as the row above for this screen or item |
| `screens[6].hints[2].text` | Root, stop test, try every split, keep the best, then repeat inside each side. | correct | same basis as the row above for this screen or item |
| `screens[6].feedback.correct` | That is greedy, top-down growth. | correct | same basis as the row above for this screen or item |
| `screens[6].feedback.generic` | Not quite right. Start at the root, test for stopping, then search, choose and repeat. | correct | same basis as the row above for this screen or item |
| `screens[6].feedback.byKey.stop` | The stopping test runs at every node, before searching for a question there. | correct | same basis as the row above for this screen or item |
| `screens[6].feedback.byKey.recur` | Repeating in each side is the last step, once the split is chosen. | correct | same basis as the row above for this screen or item |
| `screens[6].explain.text` | The recipe takes the best split now and never looks ahead: it is **greedy**. So it need not fi… | correct | same basis as the row above for this screen or item |
| `screens[7].prose` | Write the counting you did on screen 2. Rows go left when the feature is at most the threshold… | correct | scikit-learn sends value <= threshold left (tree user guide 1.10.7). All six test expectations recounted in script check l1.split_counts. A strict-< program first fails test 4 (no loan sits at 3.0, 2.7 or 1.65); run under the page grader. |
| `screens[7].question` | Complete `split_counts` so it returns `(left, right)`. | correct | same basis as the row above for this screen or item |
| `screens[7].widget.how` | Check runs 6 hidden tests on the 12 loans (`X12`, `y12` are loaded) and one tiny case. A row e… | correct | same basis as the row above for this screen or item |
| `screens[7].widget.solution` | solution code: return left, right | correct | same basis as the row above for this screen or item |
| `screens[7].widget.tests[0]` | 6 hidden tests, expected values | correct | same basis as the row above for this screen or item |
| `screens[7].hints[0].text` | Use the label as the index: `left[label] += 1`. | correct | same basis as the row above for this screen or item |
| `screens[7].hints[1].text` | The comparison is `row[feature] <= threshold`; the last console line shows the answer for leve… | correct | same basis as the row above for this screen or item |
| `screens[7].hints[2].text` | Inside the loop: if `row[feature] <= threshold`, add 1 to `left[label]`; otherwise add 1 to `r… | correct | same basis as the row above for this screen or item |
| `screens[7].feedback.correct` | Your counts match the table on screen 2. | correct | same basis as the row above for this screen or item |
| `screens[7].feedback.generic` | Some tests failed. Check the side a row exactly at the threshold goes to, and that index 0 cou… | correct | same basis as the row above for this screen or item |
| `screens[7].feedback.byKey.test-4` | Loan 9 has leverage exactly 3.2. With `<=` it goes left, making the left side 6 repaid and 2 d… | correct | same basis as the row above for this screen or item |
| `screens[7].explain.text` | `left[label] += 1` uses the label itself as the position, so repaid lands in slot 0 and defaul… | correct | same basis as the row above for this screen or item |
| `screens[8].prose` | Now let the computer try every question on one feature. Thresholds sit halfway between neighbo… | correct | scikit-learn places thresholds at midpoints of consecutive distinct values (_splitter.pyx). Expected tuples recomputed in script check l1.scan. A <= tie program first fails test 4, run under the page grader. |
| `screens[8].question` | Complete `best_threshold_by_accuracy`. Keep the smaller threshold on a tie. | correct | same basis as the row above for this screen or item |
| `screens[8].widget.how` | Check runs 6 hidden tests: both 12-loan features, a tie, a one-value feature and unsorted inpu… | correct | same basis as the row above for this screen or item |
| `screens[8].widget.solution` | solution code: return best | correct | same basis as the row above for this screen or item |
| `screens[8].widget.tests[0]` | 6 hidden tests, expected values | correct | same basis as the row above for this screen or item |
| `screens[8].hints[0].text` | For each threshold, split the labels into two lists by `v <= t`. | correct | same basis as the row above for this screen or item |
| `screens[8].hints[1].text` | Mistakes are `wrong(left) + wrong(right)`. Replace `best` only when that is strictly smaller. | correct | same basis as the row above for this screen or item |
| `screens[8].hints[2].text` | `left = [lab for v, lab in zip(x, y) if v <= t]`, the same with `v > t` for right, then `if m … | correct | same basis as the row above for this screen or item |
| `screens[8].feedback.correct` | The scan finds leverage 3.0 with 2 mistakes, as you did by eye. | correct | same basis as the row above for this screen or item |
| `screens[8].feedback.generic` | Some tests failed. Use strict `<` so the first, smaller threshold survives a tie, and pair eac… | correct | same basis as the row above for this screen or item |
| `screens[8].feedback.byKey.test-4` | Thresholds 1.5 and 5.5 both leave 1 mistake. Keep the first one found, 1.5, by replacing only … | correct | same basis as the row above for this screen or item |
| `screens[8].feedback.byKey.test-6` | The input is not sorted. Pair values and labels with `zip(x, y)` rather than sorting one list … | misleading | The line names "sorting one list alone". That program first fails test 1 (the 12 loans are unsorted), so this line never shows for it (script mut.l1.s8.test-6). Finding 14. |
| `screens[8].explain.text` | For the 12 loans the scan finds 3.0 on leverage with 2 mistakes and 1.65 on cover with 3. A tr… | correct | scikit-learn places thresholds at midpoints of consecutive distinct values (_splitter.pyx). Expected tuples recomputed in script check l1.scan. A <= tie program first fails test 4, run under the page grader. |
| `screens[9].prose` | `DecisionTreeClassifier(max_depth=2, random_state=0)` grows the tree greedily to depth 2. We f… | correct | sklearn 1.6.1 fit of the 12 loans at depth 2 reproduces the printed export_text (script check l1.sklearn_tree). Trees are invariant to monotone feature scaling (ESL 10.7, table 10.1). random_state governs the feature permutation that breaks ties (DecisionTreeClassifier docs). |
| `screens[9].question` | Complete `tree_depth_2_predict` so it fits a depth-2 tree and returns the predicted classes as… | correct | same basis as the row above for this screen or item |
| `screens[9].widget.how` | Check runs 4 hidden tests: the 12 loans, two seeded loan books from `make_loans(seed, n)`, and… | correct | same basis as the row above for this screen or item |
| `screens[9].widget.solution` | solution code: return [int(v) for v in model.predict(X_query)] | correct | same basis as the row above for this screen or item |
| `screens[9].widget.tests[0]` | 4 hidden tests, expected values | correct | same basis as the row above for this screen or item |
| `screens[9].hints[0].text` | Build the model and fit it in one line. | correct | same basis as the row above for this screen or item |
| `screens[9].hints[1].text` | `DecisionTreeClassifier(max_depth=2, random_state=0)` then `.fit(X_train, y_train)`. | correct | same basis as the row above for this screen or item |
| `screens[9].hints[2].text` | `model = DecisionTreeClassifier(max_depth=2, random_state=0).fit(X_train, y_train)`. | correct | same basis as the row above for this screen or item |
| `screens[9].feedback.correct` | Your tree predicts default for the first two query loans and repaid for the other three. | correct | same basis as the row above for this screen or item |
| `screens[9].feedback.generic` | Some tests failed. Fit on the training rows only, with `max_depth=2` and `random_state=0`. | correct | same basis as the row above for this screen or item |
| `screens[9].explain.text` | The printed tree has the splits you found by hand: leverage at 3.00, then cover at 1.50 and 4.… | correct | same basis as the row above for this screen or item |
| `screens[10].prose` | A lending desk turns a fitted tree into its credit screen: three questions, three outcomes. A … | correct | Path trace: 4.2 > 3.50, then 3.4 > 3.00, leaf refer. Interpretability of trees as rules: ISLR 8.1.4. |
| `screens[10].question` | What does the screen say for this borrower? | correct | same basis as the row above for this screen or item |
| `screens[10].widget.options[0].text` | Refer to committee | correct | same basis as the row above for this screen or item |
| `screens[10].widget.options[1].text` | Decline | correct | same basis as the row above for this screen or item |
| `screens[10].widget.options[1].why` | You stopped at the first question. Leverage 4.2 is above 3.50, but cover 3.4 is above 3.00, wh… | correct | same basis as the row above for this screen or item |
| `screens[10].widget.options[2].text` | Approve | correct | same basis as the row above for this screen or item |
| `screens[10].widget.options[2].why` | Approve sits only under leverage ≤ 3.50. Leverage 4.2 sends the borrower down the other branch. | correct | same basis as the row above for this screen or item |
| `screens[10].hints[0].text` | Start at the top line: is leverage at most 3.50? | correct | same basis as the row above for this screen or item |
| `screens[10].hints[1].text` | Leverage 4.2 takes the `leverage > 3.50` branch. Which cover question sits under it? | correct | same basis as the row above for this screen or item |
| `screens[10].hints[2].text` | Under `leverage > 3.50` the question is cover ≤ 3.00. Cover 3.4 answers no. | correct | same basis as the row above for this screen or item |
| `screens[10].feedback.correct` | Refer: high leverage, but enough cover to pay the interest. | correct | same basis as the row above for this screen or item |
| `screens[10].feedback.generic` | Not quite right. Answer the questions from the top, one branch at a time. | correct | same basis as the row above for this screen or item |
| `screens[10].explain.text` | Leverage 4.2 takes the second branch and cover 3.4 passes 3.00, so the file goes to committee.… | correct | same basis as the row above for this screen or item |
| `summary.ideas[0]` | A tree asks one yes-or-no question about one feature at each node. It predicts the majority of… | correct | Restates screens 2 to 5 and 10; same basis (ESL 9.2). |
| `summary.ideas[1]` | It is grown greedily: the best split at the root, then the best split inside each side. Growth… | correct | same basis as the row above for this screen or item |
| `summary.ideas[2]` | On a plot of two features each question is an axis-parallel line and each leaf is a rectangle.… | correct | same basis as the row above for this screen or item |
| `summary.formula.tex` | \text{left} = \{\, i : x_{ij} \le t \,\}, \quad \text{right} = \{\, i : x_{ij} > t \,\} | correct | same basis as the row above for this screen or item |
| `summary.formula.note` | Feature $j$, threshold $t$ halfway between neighbouring values. | correct | same basis as the row above for this screen or item |
| `summary.trap` | Choosing the question that splits the rows into even groups rather than the one that purifies … | correct | same basis as the row above for this screen or item |
| `quiz[0].prose` | A data set holds leverage twice, as `lev` and `lev_copy`, identical in every row, beside `cove… | correct | Identical columns give identical candidate splits; sklearn breaks the tie through the seeded feature permutation. Script check l1.copies fits seeds 0 to 19. |
| `quiz[0].question` | Which feature does the root split use? | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[0].text` | One of the two copies: their splits tie, and `random_state` decides which | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[1].text` | Both copies at once, in one split | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[1].why` | A split asks about one feature. The two copies give equal gains, so one of them is picked. | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[2].text` | Cover, because copies confuse the tree | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[2].why` | Copies do not hide the leverage signal. Each copy alone still gives the best split, at 3.0. | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[3].text` | None: scikit-learn raises an error for duplicate columns | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[3].why` | No error is raised. Duplicate columns are allowed; the tie is broken by the random state. | correct | same basis as the row above for this screen or item |
| `quiz[0].feedback.correct` | The copies tie, and the random state breaks the tie. | correct | same basis as the row above for this screen or item |
| `quiz[0].feedback.generic` | Not quite right. Ask what each copy's best split would be on its own. | correct | same basis as the row above for this screen or item |
| `quiz[0].explain.text` | Each copy offers the same best split, leverage at 3.0. With `random_state=0` scikit-learn pick… | imprecise | "other seeds pick lev" is true of some seeds only: seeds 3, 4, 6, 10, 11 ... also pick lev_copy (script l1.copies_other_seeds). Finding 19. |
| `quiz[1].prose` | You refit the depth-2 tree on the 12 loans with leverage written in per cent: 3.8 becomes 380. | correct | Order-preserving rescale leaves every partition unchanged; script check l1.scale refits with leverage times 100. |
| `quiz[1].question` | What happens to the tree? | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[0].text` | The same splits, with the leverage threshold at 300 instead of 3 | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[1].text` | A different tree: features must be standardised first | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[1].why` | You carried over the rule for ridge and the lasso. A split only compares a value with a thresh… | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[2].text` | Leverage dominates every split, because its numbers are now larger | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[2].why` | Size does not enter a split. Multiplying by 100 keeps every loan in the same order, so the sam… | correct | same basis as the row above for this screen or item |
| `quiz[1].feedback.correct` | Same tree, rescaled threshold. | correct | same basis as the row above for this screen or item |
| `quiz[1].feedback.generic` | Not quite right. Does multiplying by 100 change which loans fall on each side of a threshold? | correct | same basis as the row above for this screen or item |
| `quiz[1].explain.text` | Multiplying by 100 keeps the order of the loans, so every split sends the same loans the same … | correct | same basis as the row above for this screen or item |
| `quiz[2].prose` | The depth-2 tree from the lesson: ```text /--- leverage <= 3.00 / /--- cover <= 1.50 -> defaul… | correct | Path trace 3.3 > 3.00, 4.4 > 4.00, leaf repaid, which holds loan 4. |
| `quiz[2].question` | What does it predict for a loan with leverage 3.3 and cover 4.4? | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[0].text` | Repaid | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[1].text` | Default | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[1].why` | You stopped at the first question. Leverage 3.3 is above 3, but cover 4.4 is above 4.00, which… | correct | same basis as the row above for this screen or item |
| `quiz[2].feedback.correct` | Repaid: high leverage, high cover. | correct | same basis as the row above for this screen or item |
| `quiz[2].feedback.generic` | Not quite right. Answer both questions on the path. | correct | same basis as the row above for this screen or item |
| `quiz[2].explain.text` | Leverage 3.3 takes the lower branch; cover 4.4 is above 4.00, so the loan lands in the repaid … | correct | same basis as the row above for this screen or item |
| `quiz[3].prose` | A colleague says the greedy recipe found the depth-2 tree with the fewest training mistakes. T… | correct | Greedy growth is locally optimal only (ESL 9.2.2); XOR counterexample as in screen 7. |
| `quiz[3].question` | Which statement is correct? | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[0].text` | Greedy picks the best split one node at a time, which need not give the best tree of that depth | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[1].text` | Greedy always finds the best tree, because it checks every split | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[1].why` | It checks every split at one node, but never pairs of splits together. A poor first question c… | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[2].text` | Greedy picks splits at random, so it is rarely the best | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[2].why` | Nothing is random except tie-breaking. Each split is the best available at its node. | correct | same basis as the row above for this screen or item |
| `quiz[3].feedback.correct` | Best now is not best overall. | correct | same basis as the row above for this screen or item |
| `quiz[3].feedback.generic` | Not quite right. Ask whether the recipe ever looks two questions ahead. | correct | same basis as the row above for this screen or item |
| `quiz[3].explain.text` | The recipe judges each question on its own and never looks ahead. With two flags where default… | correct | same basis as the row above for this screen or item |

## l2-good-split.json

| JSON path | Claim | Verdict | Basis |
|---|---|---|---|
| `objectives[0]` | Compute Gini impurity and entropy for a split. | correct | Restates screens 1 to 5 and 8; ESL 9.2.3. |
| `objectives[1]` | Choose a split by the weighted drop in impurity. | correct | same basis as the row above for this screen or item |
| `screens[0].prose` | A node holds 40 loans: 20 defaults and 20 repaid. Two candidate splits, A and B, divide it in … | correct | Recount: B left 10 D, 20 R predicts repaid, 10 errors; right pure. A: 5 + 5. Slips 20 and 0 recomputed (script l2.s0). Misclassification cannot separate A and B: ESL 9.2.3, figure 9.3 discussion. |
| `screens[0].question` | How many of the 40 loans does split B misclassify? | correct | same basis as the row above for this screen or item |
| `screens[0].widget.answer` | key = 10 | correct | same basis as the row above for this screen or item |
| `screens[0].widget.accept` | 10 exactly: the 10 defaults on B's left side, which predicts repaid. | correct | same basis as the row above for this screen or item |
| `screens[0].widget.wrong[0]` | slip twenty = 20 | correct | same basis as the row above for this screen or item |
| `screens[0].widget.wrong[1]` | slip zero = 0 | correct | same basis as the row above for this screen or item |
| `screens[0].hints[0].text` | On each side, the loans outside the majority are the mistakes. | correct | same basis as the row above for this screen or item |
| `screens[0].hints[1].text` | B's left side has 10 D and 20 R, so it predicts repaid. | correct | same basis as the row above for this screen or item |
| `screens[0].hints[2].text` | Left: 10 defaults are wrong. Right: 10 D and 0 R, no mistakes. Total 10. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.correct` | Ten, the same as split A: 5 + 5. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.generic` | Not quite right. Count the minority on each side of B and add. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.byKey.twenty` | You counted the 20 repaid loans as mistakes. B's left side predicts repaid, so its 10 defaults… | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.byKey.zero` | B's right side is pure, but its left side still mixes 10 defaults with 20 repaid. | correct | same basis as the row above for this screen or item |
| `screens[0].explain.text` | Split B gets 10 wrong, and so does A (5 on each side). Yet B leaves a pure node of 10 defaults… | correct | same basis as the row above for this screen or item |
| `screens[1].prose` | Score a node by its mix. If a share $p_D$ defaulted and $p_R$ repaid, use this score. $$G = 1 … | correct | Gini index definition, ESL eq. 9.17 (two-class form 2p(1-p)). 1 - 0.5625 - 0.0625 = 0.375; slips 0, 0.25, 0.625 recomputed (script l2.s1). |
| `screens[1].question` | What is $G$ for A's left side, 15 D and 5 R? | correct | same basis as the row above for this screen or item |
| `screens[1].widget.answer` | key = 0.375 | correct | same basis as the row above for this screen or item |
| `screens[1].widget.accept` | 0.375: $1 - 0.75^2 - 0.25^2$. | correct | same basis as the row above for this screen or item |
| `screens[1].widget.wrong[0]` | slip nosq = 0 | correct | same basis as the row above for this screen or item |
| `screens[1].widget.wrong[1]` | slip err = 0.25 | correct | same basis as the row above for this screen or item |
| `screens[1].widget.wrong[2]` | slip sumsq = 0.625 | correct | same basis as the row above for this screen or item |
| `screens[1].hints[0].text` | Find the two shares first: 15 of 20 and 5 of 20. | correct | same basis as the row above for this screen or item |
| `screens[1].hints[1].text` | $p_D = 0.75$ and $p_R = 0.25$. | correct | same basis as the row above for this screen or item |
| `screens[1].hints[2].text` | $1 - 0.5625 - 0.0625 = 0.375$. | correct | same basis as the row above for this screen or item |
| `screens[1].feedback.correct` | $G = 0.375$. | correct | same basis as the row above for this screen or item |
| `screens[1].feedback.generic` | Not quite right. Square each share, add the squares, and subtract from 1. | correct | same basis as the row above for this screen or item |
| `screens[1].feedback.byKey.nosq` | You subtracted the shares without squaring them. The shares always add to 1, so that gives 0 f… | correct | same basis as the row above for this screen or item |
| `screens[1].feedback.byKey.err` | That is the error rate, the minority share. Gini squares the shares: $1 - 0.75^2 - 0.25^2$. | correct | same basis as the row above for this screen or item |
| `screens[1].feedback.byKey.sumsq` | That is $p_D^2 + p_R^2$. Gini is 1 minus it. | correct | same basis as the row above for this screen or item |
| `screens[1].explain.text` | $1 - 0.75^2 - 0.25^2 = 0.375$. By symmetry A's right side, 5 D and 15 R, also scores 0.375. $G… | imprecise | 0.375 is the chance two draws WITH replacement differ; two distinct loans from the 20 differ with chance 150/380 = 0.395 (script l2.s1_two_loans; ESL 9.2.3 states the Gini index as the error of a random labelling). Finding 18. |
| `screens[2].prose` | Here is $G$ against the default share $p$, beside a second score, **entropy** $H = -p\log_2 p … | correct | Cross-entropy (deviance) in bits, ESL 9.2.3; Cover and Thomas 2.1. H(0.2) = 0.7219, Gini 0.32 (script l2.s2). Strict concavity of Gini and entropy against the piecewise-linear error rate: ESL 9.2.3. |
| `screens[2].canvas.derive.caption` | $p = {{fixed(p, 2)}}$: Gini {{fixed(2*p*(1-p), 3)}}, entropy {{fixed(-(max(p, 1e-9)*log(max(p,… | correct | same basis as the row above for this screen or item |
| `screens[2].question` | Read the entropy at $p = 0.2$, in bits. | correct | same basis as the row above for this screen or item |
| `screens[2].widget.answer` | key = 0.722 | correct | same basis as the row above for this screen or item |
| `screens[2].widget.accept` | 0.722 ± 0.003: $-0.2\log_2 0.2 - 0.8\log_2 0.8$. | correct | same basis as the row above for this screen or item |
| `screens[2].widget.wrong[0]` | slip gini = 0.32 | correct | same basis as the row above for this screen or item |
| `screens[2].widget.wrong[1]` | slip half = 1 | correct | same basis as the row above for this screen or item |
| `screens[2].hints[0].text` | Move the slider to 0.20 and read the caption. | correct | same basis as the row above for this screen or item |
| `screens[2].hints[1].text` | The entropy curve is the top one. | correct | same basis as the row above for this screen or item |
| `screens[2].hints[2].text` | $-0.2\log_2 0.2 - 0.8\log_2 0.8 = 0.464 + 0.258$. | correct | same basis as the row above for this screen or item |
| `screens[2].feedback.correct` | 0.722 bits; Gini there is 0.32. | correct | same basis as the row above for this screen or item |
| `screens[2].feedback.generic` | Not quite right. Set $p$ to 0.20 and read the entropy, not the Gini. | correct | same basis as the row above for this screen or item |
| `screens[2].feedback.byKey.gini` | 0.32 is the Gini value at 0.2. Entropy is the higher curve. | correct | same basis as the row above for this screen or item |
| `screens[2].feedback.byKey.half` | That is the peak at $p = 0.5$. Move the slider to 0.20. | correct | same basis as the row above for this screen or item |
| `screens[2].explain.text` | Both curves are 0 at a pure node and peak at $p = \tfrac12$: Gini at 0.5, entropy at 1 bit. Bo… | correct | same basis as the row above for this screen or item |
| `screens[3].prose` | A split's score is the **weighted** impurity of its sides: each side's Gini times its share of… | correct | Weighted child impurity, ESL 9.2.3 and sklearn user guide 1.10.7. A 0.375; B 0.75 x 4/9 = 1/3; gains 0.125 and 1/6 (script l2.s3). |
| `screens[3].question` | Fill in the missing cells. | correct | same basis as the row above for this screen or item |
| `screens[3].widget.rows[3][2].answer` | key = 0.375 | correct | same basis as the row above for this screen or item |
| `screens[3].widget.rows[4][2].answer` | key = 0.4444 | correct | same basis as the row above for this screen or item |
| `screens[3].widget.rows[5][2].answer` | key = 0 | correct | same basis as the row above for this screen or item |
| `screens[3].widget.rows[6][2].answer` | key = 0.3333 | correct | same basis as the row above for this screen or item |
| `screens[3].widget.rows[7][2].answer` | key = "B" | correct | same basis as the row above for this screen or item |
| `screens[3].hints[0].text` | Weighted Gini = (left loans / 40) × left Gini + (right loans / 40) × right Gini. | correct | same basis as the row above for this screen or item |
| `screens[3].hints[1].text` | B left has 10 D and 20 R: $p_D = \tfrac13$, so $G = 1 - \tfrac19 - \tfrac49$. | correct | same basis as the row above for this screen or item |
| `screens[3].hints[2].text` | B left: $\tfrac49 = 0.444$. B right is pure: 0. Weighted: $\tfrac{30}{40} \times 0.444 = 0.333… | correct | same basis as the row above for this screen or item |
| `screens[3].feedback.correct` | B scores 0.333 against A's 0.375, so B is better. | correct | same basis as the row above for this screen or item |
| `screens[3].feedback.generic` | Not quite right. Weight each side's Gini by its share of the 40 loans, then pick the lower wei… | correct | same basis as the row above for this screen or item |
| `screens[3].explain.text` | A: $0.5 \times 0.375 + 0.5 \times 0.375 = 0.375$. B: $0.75 \times 0.444 + 0.25 \times 0 = 0.33… | correct | same basis as the row above for this screen or item |
| `screens[4].prose` | Split C peels off one loan. Its left side is 1 D, 0 R; its right side is 19 D, 20 R. A colleag… | correct | C right side 760/1521 = 0.49967; weighted 0.4872; gain 0.0128 (script l2.s4). Children weighted by n_L/n and n_R/n: ESL 9.2.3. |
| `screens[4].question` | Which split should the tree prefer? | correct | same basis as the row above for this screen or item |
| `screens[4].widget.options[0].text` | A: weighted by size, C scores 0.487 against A's 0.375 | correct | same basis as the row above for this screen or item |
| `screens[4].widget.options[1].text` | C: its average impurity, 0.25, is lower | correct | same basis as the row above for this screen or item |
| `screens[4].widget.options[1].why` | You averaged the sides as if they were the same size. C's pure side holds 1 loan; its other 39… | correct | same basis as the row above for this screen or item |
| `screens[4].widget.options[2].text` | Neither: both have one side better than the parent | correct | same basis as the row above for this screen or item |
| `screens[4].widget.options[2].why` | Only A purifies both sides. C's big side is barely purer than the parent's 0.5. | correct | same basis as the row above for this screen or item |
| `screens[4].widget.options[3].text` | C: a pure side always wins | correct | same basis as the row above for this screen or item |
| `screens[4].widget.options[3].why` | A pure side of one loan buys almost nothing. What counts is how many loans end up purer. | correct | same basis as the row above for this screen or item |
| `screens[4].hints[0].text` | How many loans sit on each side of C? | correct | same basis as the row above for this screen or item |
| `screens[4].hints[1].text` | C's right side holds 39 of the 40 loans, with Gini 0.500. | correct | same basis as the row above for this screen or item |
| `screens[4].hints[2].text` | Weighted: $\tfrac{1}{40} \times 0 + \tfrac{39}{40} \times 0.4997 = 0.487$. A scores 0.375. | correct | same basis as the row above for this screen or item |
| `screens[4].feedback.correct` | Weighting shows C barely helps: its gain is 0.013 against A's 0.125. | correct | same basis as the row above for this screen or item |
| `screens[4].feedback.generic` | Not quite right. Weight each side by its share of the loans before comparing. | correct | same basis as the row above for this screen or item |
| `screens[4].feedback.byKey.c` | You compared impurities without weighting by group size. One pure loan cannot outweigh 39 mixe… | correct | same basis as the row above for this screen or item |
| `screens[4].explain.text` | Weighted, C scores $\tfrac{39}{40} \times 0.4997 = 0.487$, a gain of only 0.013. A gains 0.125… | correct | same basis as the row above for this screen or item |
| `screens[5].prose` | A node holds 30 defaults and 10 repaid, so it predicts default and gets 10 wrong. A split send… | correct | Parent 0.375; right 240/484 = 0.4959; gain 0.375 - 0.2727 = 0.1023; unweighted slip 0.127 (script l2.s5). ESL 9.2.3 gives this argument for preferring Gini or entropy when growing. |
| `screens[5].question` | Both sides still predict default, so mistakes stay at 10. What is the Gini gain? | correct | same basis as the row above for this screen or item |
| `screens[5].widget.answer` | key = 0.1023 | correct | same basis as the row above for this screen or item |
| `screens[5].widget.accept` | 0.102 ± 0.002: $0.375 - \tfrac{22}{40} \times 0.496$. | correct | same basis as the row above for this screen or item |
| `screens[5].widget.wrong[0]` | slip zero = 0 | correct | same basis as the row above for this screen or item |
| `screens[5].widget.wrong[1]` | slip unw = 0.127 | correct | same basis as the row above for this screen or item |
| `screens[5].hints[0].text` | Parent Gini first: $p_D = 0.75$. | correct | same basis as the row above for this screen or item |
| `screens[5].hints[1].text` | Left is pure. Right: $1 - (\tfrac{12}{22})^2 - (\tfrac{10}{22})^2 = 0.496$. | correct | same basis as the row above for this screen or item |
| `screens[5].hints[2].text` | Gain $= 0.375 - (\tfrac{18}{40} \times 0 + \tfrac{22}{40} \times 0.496) = 0.375 - 0.273 = 0.10… | correct | same basis as the row above for this screen or item |
| `screens[5].feedback.correct` | A gain of 0.102, while the mistake count does not move. | correct | same basis as the row above for this screen or item |
| `screens[5].feedback.generic` | Not quite right. Subtract the weighted child Gini from the parent's 0.375. | correct | same basis as the row above for this screen or item |
| `screens[5].feedback.byKey.zero` | That is the gain in accuracy: 10 mistakes before and after. Gini sees that 18 loans are now se… | correct | same basis as the row above for this screen or item |
| `screens[5].feedback.byKey.unw` | You averaged the two sides without weighting. The right side holds 22 of the 40 loans. | correct | same basis as the row above for this screen or item |
| `screens[5].explain.text` | Accuracy sees no change, so a tree that split on accuracy would stop here. Gini sees 18 settle… | correct | same basis as the row above for this screen or item |
| `screens[6].prose` | The formulas never assumed two classes. A node of 20 bonds holds 10 rated A, 6 BBB and 4 BB. G… | correct | K-class Gini, ESL eq. 9.17. 1 - 0.25 - 0.09 - 0.04 = 0.62; maxima 1 - 1/K and log2 K at the uniform mix (Lagrange or Jensen) (script l2.s6). |
| `screens[6].question` | What is the Gini impurity of this node? | correct | same basis as the row above for this screen or item |
| `screens[6].widget.answer` | key = 0.62 | correct | same basis as the row above for this screen or item |
| `screens[6].widget.accept` | 0.62: $1 - 0.5^2 - 0.3^2 - 0.2^2$. | correct | same basis as the row above for this screen or item |
| `screens[6].widget.wrong[0]` | slip sumsq = 0.38 | correct | same basis as the row above for this screen or item |
| `screens[6].widget.wrong[1]` | slip two = 0.5 | correct | same basis as the row above for this screen or item |
| `screens[6].hints[0].text` | Shares first: 10, 6 and 4 out of 20. | correct | same basis as the row above for this screen or item |
| `screens[6].hints[1].text` | $p = 0.5, 0.3, 0.2$. | correct | same basis as the row above for this screen or item |
| `screens[6].hints[2].text` | $1 - 0.25 - 0.09 - 0.04 = 0.62$. | correct | same basis as the row above for this screen or item |
| `screens[6].feedback.correct` | 0.62, above the two-class ceiling of 0.5. | correct | same basis as the row above for this screen or item |
| `screens[6].feedback.generic` | Not quite right. Square all three shares and subtract their sum from 1. | correct | same basis as the row above for this screen or item |
| `screens[6].feedback.byKey.sumsq` | That is $\sum_k p_k^2$. Gini is 1 minus it. | correct | same basis as the row above for this screen or item |
| `screens[6].feedback.byKey.two` | 0.5 is the most two classes can reach. With three classes the ceiling is $\tfrac23$. | correct | same basis as the row above for this screen or item |
| `screens[6].explain.text` | $1 - 0.25 - 0.09 - 0.04 = 0.62$. With $K$ classes Gini peaks at $1 - \tfrac1K$ and entropy at … | correct | same basis as the row above for this screen or item |
| `screens[7].prose` | Take a split of $n$ rows into $n_L$ left and $n_R$ right, with impurity $I$. $$\text{gain} = I… | correct | Information gain = entropy drop, Quinlan (1986) ID3; sklearn default criterion is gini (DecisionTreeClassifier docs). H(15,5) = 0.8113, gain 0.1887; B gain 0.3113 (script l2.s7). Gini and entropy agreement simulated in script check l2.agree (Raileanu and Stoffel 2004 report about 2% disagreement). |
| `screens[7].question` | Split A sends 20 loans each way, and each side has entropy 0.811. What is A's information gain… | correct | same basis as the row above for this screen or item |
| `screens[7].widget.answer` | key = 0.189 | correct | same basis as the row above for this screen or item |
| `screens[7].widget.accept` | 0.189 ± 0.002: $1 - 0.5 \times 0.811 - 0.5 \times 0.811$. | correct | same basis as the row above for this screen or item |
| `screens[7].widget.wrong[0]` | slip sum = 0.378 | correct | same basis as the row above for this screen or item |
| `screens[7].widget.wrong[1]` | slip child = 0.811 | correct | same basis as the row above for this screen or item |
| `screens[7].hints[0].text` | Both sides weigh one half. | correct | same basis as the row above for this screen or item |
| `screens[7].hints[1].text` | Weighted child entropy: $0.5 \times 0.811 + 0.5 \times 0.811 = 0.811$. | correct | same basis as the row above for this screen or item |
| `screens[7].hints[2].text` | Gain $= 1 - 0.811 = 0.189$. | correct | same basis as the row above for this screen or item |
| `screens[7].feedback.correct` | 0.189 bits for A; B gains 0.311, so entropy also prefers B. | correct | same basis as the row above for this screen or item |
| `screens[7].feedback.generic` | Not quite right. Subtract the weighted child entropy from 1. | correct | same basis as the row above for this screen or item |
| `screens[7].feedback.byKey.sum` | You subtracted 0.811 without weighting each side by one half: $1 - 0.811$, not $2 - 2 \times 0… | correct | same basis as the row above for this screen or item |
| `screens[7].feedback.byKey.child` | 0.811 is the weighted child entropy. The gain is the drop from the parent's 1. | correct | same basis as the row above for this screen or item |
| `screens[7].explain.text` | A gains 0.189 bits and B 0.311, the same order as Gini's 0.125 and 0.167. The two curves have … | correct | same basis as the row above for this screen or item |
| `screens[8].prose` | Turn the two formulas into functions of a node's class counts. Shares with a count of 0 add no… | correct | Convention 0 log 0 = 0 (Cover and Thomas 2.1). All ten expected values recomputed (script l2.s8). A program without the zero filter first fails test 9, run under the page grader. |
| `screens[8].question` | Complete `gini` and `entropy`. Each returns its value rounded to 6 places. | correct | same basis as the row above for this screen or item |
| `screens[8].widget.how` | Check runs 10 hidden tests: two classes, three and four classes, pure nodes and an empty node.… | correct | same basis as the row above for this screen or item |
| `screens[8].widget.solution` | solution code: return round(-sum(c / n * log2(c / n) for c in counts if c > 0), 6) | correct | same basis as the row above for this screen or item |
| `screens[8].widget.tests[0]` | 10 hidden tests, expected values | correct | same basis as the row above for this screen or item |
| `screens[8].hints[0].text` | Turn each count into a share `c / n` first. | correct | same basis as the row above for this screen or item |
| `screens[8].hints[1].text` | Gini: `1 - sum((c / n) ** 2 for c in counts)`. | correct | same basis as the row above for this screen or item |
| `screens[8].hints[2].text` | Entropy: `-sum(c / n * log2(c / n) for c in counts if c > 0)`. | correct | same basis as the row above for this screen or item |
| `screens[8].feedback.correct` | Both scores match the curves you read. | correct | same basis as the row above for this screen or item |
| `screens[8].feedback.generic` | Some tests failed. Skip zero counts in entropy, and square the shares in Gini. | correct | same basis as the row above for this screen or item |
| `screens[8].feedback.byKey.test-9` | `log2(0)` raises an error. Skip classes with a count of 0, as the `if c > 0` filter does. | correct | same basis as the row above for this screen or item |
| `screens[8].explain.text` | A four-way even split has entropy 2 bits: you need two yes-or-no answers to name the class. Th… | correct | same basis as the row above for this screen or item |
| `screens[9].prose` | Now score a whole split from the labels on each side. `impurity(labels, criterion)` is written… | correct | Expected gains recomputed independently, and the 12-loan root gain matched to sklearn tree_.impurity (script l2.s9). |
| `screens[9].question` | Complete `split_gain`: the parent's impurity minus the weighted impurity of the sides, rounded… | correct | same basis as the row above for this screen or item |
| `screens[9].widget.how` | Check runs 9 hidden tests. They cover splits A, B and C, a split moving no rows, three rating … | correct | same basis as the row above for this screen or item |
| `screens[9].widget.solution` | solution code: return round(impurity(parent, criterion) - child, 6) | correct | same basis as the row above for this screen or item |
| `screens[9].widget.tests[0]` | 9 hidden tests, expected values | correct | same basis as the row above for this screen or item |
| `screens[9].hints[0].text` | Weight each side by its number of rows over `n`. | correct | same basis as the row above for this screen or item |
| `screens[9].hints[1].text` | `len(y_left) * impurity(y_left, criterion)` is the left side's share times its impurity, times… | correct | same basis as the row above for this screen or item |
| `screens[9].hints[2].text` | `child = (len(y_left) * impurity(y_left, criterion) + len(y_right) * impurity(y_right, criteri… | correct | same basis as the row above for this screen or item |
| `screens[9].feedback.correct` | Your gains match scikit-learn's at the root of the 12-loan tree: 0.209921 with Gini. | correct | same basis as the row above for this screen or item |
| `screens[9].feedback.generic` | Some tests failed. Weight each side's impurity by its number of rows, divide by `n`, and pass … | correct | same basis as the row above for this screen or item |
| `screens[9].feedback.byKey.test-4` | Split C should gain only 0.012821. If you got about 0.25, the sides were averaged without weig… | misleading | The line names unweighted averaging. That program first fails test 1 (split B, 0.2778 against 0.1667), so this line never shows for it (script mut.l2.s9.test-4). Finding 14. |
| `screens[9].explain.text` | An empty side has weight 0, so a split that moves no rows gains exactly 0. At the 12-loan root… | correct | Expected gains recomputed independently, and the 12-loan root gain matched to sklearn tree_.impurity (script l2.s9). |
| `screens[10].prose` | Put it together: try every feature and every midpoint, and keep the largest Gini gain. `impuri… | correct | Exhaustive search over features and midpoints is the CART splitter (ESL 9.2.2; sklearn BestSplitter). Both loan answers matched to the sklearn root split (script l2.s10). Wrong programs for test 3 and test 5 run under the page grader. |
| `screens[10].question` | Complete `best_split(X, y)`, returning `(feature, threshold, gain)`. | correct | same basis as the row above for this screen or item |
| `screens[10].widget.how` | Check runs 5 hidden tests: 12 loans, 40 seeded loans, a two-feature tie, a constant feature an… | correct | same basis as the row above for this screen or item |
| `screens[10].widget.solution` | solution code: return (best[0], round(best[1], 6), round(best[2], 6)) | correct | same basis as the row above for this screen or item |
| `screens[10].widget.tests[0]` | 5 hidden tests, expected values | correct | same basis as the row above for this screen or item |
| `screens[10].hints[0].text` | Split the labels by `v <= t`, as in lesson 1. | correct | same basis as the row above for this screen or item |
| `screens[10].hints[1].text` | Gain is `impurity(y)` minus the weighted impurity of `left` and `right`. | correct | same basis as the row above for this screen or item |
| `screens[10].hints[2].text` | Then `if g > best[2]: best = (f, t, g)`. Strict `>` keeps the first best on a tie. | correct | same basis as the row above for this screen or item |
| `screens[10].feedback.correct` | Your search finds the same root splits as scikit-learn. | correct | same basis as the row above for this screen or item |
| `screens[10].feedback.generic` | Some tests failed. Weight the sides by their sizes, and replace `best` only on a strictly larg… | correct | same basis as the row above for this screen or item |
| `screens[10].feedback.byKey.test-3` | Both features split these rows perfectly. Strict `>` keeps feature 0, found first. | correct | same basis as the row above for this screen or item |
| `screens[10].feedback.byKey.test-5` | A pure node gains nothing from any split, so `best` should stay `(None, None, 0.0)`. | correct | same basis as the row above for this screen or item |
| `screens[10].explain.text` | This is the search scikit-learn runs at every node, written in C and on sorted columns so it i… | correct | same basis as the row above for this screen or item |
| `screens[11].prose` | A desk labels 200 trading days risk-on (120) or risk-off (80). A tree's first split is *realis… | correct | Parent 0.48; children 0.21875 and 0.30469; weighted 0.25313; gain 0.22687, 47% of 0.48; slips 0.2531 and 0.2183 recomputed (script l2.s11). |
| `screens[11].question` | What is the Gini gain of this split? | correct | same basis as the row above for this screen or item |
| `screens[11].widget.answer` | key = 0.2269 | correct | same basis as the row above for this screen or item |
| `screens[11].widget.accept` | 0.227 ± 0.002: $0.48 - (0.6 \times 0.219 + 0.4 \times 0.305)$. | correct | same basis as the row above for this screen or item |
| `screens[11].widget.wrong[0]` | slip child = 0.2531 | correct | same basis as the row above for this screen or item |
| `screens[11].widget.wrong[1]` | slip unw = 0.2183 | correct | same basis as the row above for this screen or item |
| `screens[11].hints[0].text` | Parent: 80 off of 200, so $p = 0.4$ and $G = 0.48$. | correct | same basis as the row above for this screen or item |
| `screens[11].hints[1].text` | Left: $p = \tfrac{15}{120}$, $G = 0.219$. Right: $p = \tfrac{65}{80}$, $G = 0.305$. | correct | same basis as the row above for this screen or item |
| `screens[11].hints[2].text` | Weighted: $0.6 \times 0.219 + 0.4 \times 0.305 = 0.253$. Gain $= 0.48 - 0.253 = 0.227$. | correct | same basis as the row above for this screen or item |
| `screens[11].feedback.correct` | A gain of 0.227: nearly half the parent's 0.48. | correct | same basis as the row above for this screen or item |
| `screens[11].feedback.generic` | Not quite right. Find the three Gini values, weight the sides by 120 and 80 days, and subtract. | correct | same basis as the row above for this screen or item |
| `screens[11].feedback.byKey.child` | 0.253 is the weighted impurity left after the split. The gain is how far it fell from 0.48. | correct | same basis as the row above for this screen or item |
| `screens[11].feedback.byKey.unw` | You averaged the sides equally. The calm side holds 120 of the 200 days, so it weighs 0.6. | correct | same basis as the row above for this screen or item |
| `screens[11].explain.text` | The split removes 0.227 of the parent's 0.48, about 47% of the impurity. The gain measures how… | correct | same basis as the row above for this screen or item |
| `summary.ideas[0]` | Counting mistakes is too blunt: two splits can make the same mistakes while one leaves a pure … | correct | Restates screens 1 to 5 and 8; ESL 9.2.3. |
| `summary.ideas[1]` | Gini $1 - \sum p_k^2$ and entropy $-\sum p_k \log_2 p_k$ are 0 when pure and peak at an even m… | correct | same basis as the row above for this screen or item |
| `summary.ideas[2]` | A split's gain is the parent's impurity minus the size-weighted impurity of its sides; the tre… | correct | same basis as the row above for this screen or item |
| `summary.formula.tex` | \text{gain} = I(\text{parent}) - \tfrac{n_L}{n}\,I(L) - \tfrac{n_R}{n}\,I(R) | correct | same basis as the row above for this screen or item |
| `summary.formula.note` | With entropy it is the information gain. | correct | same basis as the row above for this screen or item |
| `summary.trap` | Averaging the sides' impurities without weighting by size, which makes a one-row pure side loo… | correct | same basis as the row above for this screen or item |
| `quiz[0].prose` | A node of 20 loans has 9 D and 11 R. It splits into two groups of 10: 8 D, 2 R and 1 D, 9 R. | correct | 0.32 and 0.18, weighted 0.25; parent 0.495; gain 0.245 (script l2.q0). |
| `quiz[0].question` | What is the weighted Gini of the two sides? | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.answer` | key = 0.25 | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.accept` | 0.25: $0.5 \times 0.32 + 0.5 \times 0.18$. | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.wrong[0]` | slip parent = 0.495 | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.wrong[1]` | slip gain = 0.245 | correct | same basis as the row above for this screen or item |
| `quiz[0].feedback.correct` | 0.25, down from the parent's 0.495. | correct | same basis as the row above for this screen or item |
| `quiz[0].feedback.generic` | Not quite right. Find each side's Gini, then weight each by one half. | correct | same basis as the row above for this screen or item |
| `quiz[0].feedback.byKey.parent` | 0.495 is the parent's Gini, before the split. | correct | same basis as the row above for this screen or item |
| `quiz[0].feedback.byKey.gain` | 0.245 is the gain, the drop from 0.495. The question asks for the weighted Gini left after the… | correct | same basis as the row above for this screen or item |
| `quiz[0].explain.text` | Left: $1 - 0.64 - 0.04 = 0.32$. Right: $1 - 0.01 - 0.81 = 0.18$. Weighted: $0.5 \times 0.32 + … | correct | same basis as the row above for this screen or item |
| `quiz[1].prose` | A candidate threshold sits below every value of the feature, so every row goes right. | correct | Gain = I - 1 x I - 0 = 0. Non-negativity of gain for a concave impurity: Jensen's inequality (Breiman et al. 1984, section 4.1). |
| `quiz[1].question` | What is the Gini gain of this split? | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[0].text` | 0: the right side is the parent itself | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[1].text` | The parent's whole impurity: the empty side is pure | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[1].why` | An empty side has weight 0, so its purity counts for nothing. | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[2].text` | Negative: an empty side is worse than none | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[2].why` | Gain is never negative for Gini or entropy. Here it is exactly 0. | correct | same basis as the row above for this screen or item |
| `quiz[1].feedback.correct` | Zero gain: the split changed nothing. | correct | same basis as the row above for this screen or item |
| `quiz[1].feedback.generic` | Not quite right. What are the two sides' weights? | correct | same basis as the row above for this screen or item |
| `quiz[1].explain.text` | The right side holds all $n$ rows with the parent's impurity, weight 1; the empty left side ha… | correct | same basis as the row above for this screen or item |
| `quiz[2].prose` | You fit `DecisionTreeClassifier(random_state=0)` and later the same with `criterion="entropy"`. | correct | sklearn default criterion gini; agreement of the two criteria simulated in script check l2.agree. |
| `quiz[2].question` | What do you expect? | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[0].text` | The same or nearly the same splits: both curves rise and fall together | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[1].text` | Very different trees, since entropy can exceed 1 | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[1].why` | Entropy's scale is larger, but the split that lowers one score most nearly always lowers the o… | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[2].text` | Entropy chooses splits by accuracy | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[2].why` | Entropy is an impurity, curved like Gini. Neither counts mistakes. | correct | same basis as the row above for this screen or item |
| `quiz[2].feedback.correct` | Gini is the default, and the two rarely disagree. | correct | same basis as the row above for this screen or item |
| `quiz[2].feedback.generic` | Not quite right. Compare the shapes of the two curves on screen 3. | correct | same basis as the row above for this screen or item |
| `quiz[2].explain.text` | Both are 0 when pure, peak at $p = \tfrac12$ and are curved. On splits A and B they gave the s… | correct | same basis as the row above for this screen or item |
| `quiz[3].prose` | A node holds 12 bonds: 4 rated A, 4 BBB and 4 BB. | correct | 1 - 3/9 = 2/3; maximum 1 - 1/K at the uniform mix. |
| `quiz[3].question` | What is its Gini impurity? | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.answer` | key = 0.6667 | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.accept` | $\tfrac23$: $1 - 3 \times (\tfrac13)^2$. | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.wrong[0]` | slip half = 0.5 | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.wrong[1]` | slip third = 0.3333 | correct | same basis as the row above for this screen or item |
| `quiz[3].feedback.correct` | $\tfrac23$, the most three classes allow. | correct | same basis as the row above for this screen or item |
| `quiz[3].feedback.generic` | Not quite right. Each share is $\tfrac13$; square, add and subtract from 1. | correct | same basis as the row above for this screen or item |
| `quiz[3].feedback.byKey.half` | 0.5 is the two-class maximum. With three equal classes Gini reaches $1 - \tfrac13 = \tfrac23$. | correct | same basis as the row above for this screen or item |
| `quiz[3].feedback.byKey.third` | $\tfrac13$ is $\sum p_k^2$. Gini is 1 minus it. | correct | same basis as the row above for this screen or item |
| `quiz[3].explain.text` | $1 - 3 \times \tfrac19 = \tfrac23$. An even mix of $K$ classes gives the largest Gini, $1 - \t… | correct | same basis as the row above for this screen or item |

## l3-memorising.json

| JSON path | Claim | Verdict | Basis |
|---|---|---|---|
| `objectives[0]` | Control overfitting with depth, leaf size and pruning. | correct | Restates screens 1 to 10; same bases (ESL 9.2.2, 7.10; Breiman et al. 1984 ch. 3). |
| `objectives[1]` | Choose a tree's size by cross-validation on the training rows. | correct | same basis as the row above for this screen or item |
| `screens[0].prose` | We grow trees on 300 loans from `make_loans(3, 500)` and test on the next 200. Each tree has a… | correct | sklearn 1.6.1 refit of make_loans(3, 500), 300 train and 200 test, depths 1 to 15 and None (script l3.depth_curve): train and test error series, minimum test error at depth 2, depth 15 equal to the unlimited tree. U-shape of test error in flexibility: ISLR 2.2.2, ESL 7.2. |
| `screens[0].canvas.derive.caption` | Depth {{d}}{{d == 15 ? ' (unlimited)' : ''}}: train error {{fixed(100 * tr[d - 1], 1)}}%, test… | correct | same basis as the row above for this screen or item |
| `screens[0].question` | Which depth gives the lowest test error? | correct | same basis as the row above for this screen or item |
| `screens[0].widget.answer` | key = 2 | correct | same basis as the row above for this screen or item |
| `screens[0].widget.accept` | 2 exactly: test error 18.5%. | correct | same basis as the row above for this screen or item |
| `screens[0].widget.wrong[0]` | slip train = 15 | correct | same basis as the row above for this screen or item |
| `screens[0].widget.wrong[1]` | slip three = 3 | correct | same basis as the row above for this screen or item |
| `screens[0].hints[0].text` | Watch the test line, not the train line. | correct | same basis as the row above for this screen or item |
| `screens[0].hints[1].text` | The test line dips early, then climbs. | correct | same basis as the row above for this screen or item |
| `screens[0].hints[2].text` | Step from 1 to 4 and read the caption: 29.0%, 18.5%, 19.5%, 22.0%. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.correct` | Depth 2: test error 18.5%. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.generic` | Not quite right. Read the test error in the caption as you step the depth from 1 to 5. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.byKey.train` | You picked the lowest train error. At depth 15 the tree is perfect on its 300 loans and wrong … | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.byKey.three` | Depth 3 is close at 19.5%, but depth 2 is lower at 18.5%. | correct | same basis as the row above for this screen or item |
| `screens[0].explain.text` | Train error falls to 0 as the tree deepens. Test error falls to 18.5% at depth 2, then climbs … | correct | same basis as the row above for this screen or item |
| `screens[1].prose` | The first 120 training loans, with the rectangles of three trees: depth 1, depth 3 and unlimit… | correct | Refit on the first 120 loans (script l3.first120): leaves 2, 8, 32; training accuracy 72.5%, 80%, 100%; test accuracy of the unlimited tree. Fully grown trees interpolate the training set (ESL 9.2.2). |
| `screens[1].canvas.derive.caption` | Tree {{k}}, max_depth {{params.names[k - 1]}}: {{params.nl[k - 1]}} leaves. Dots: orange defau… | correct | same basis as the row above for this screen or item |
| `screens[1].question` | What share of these 120 loans does the unlimited tree classify correctly? | correct | same basis as the row above for this screen or item |
| `screens[1].widget.answer` | key = 1 | correct | same basis as the row above for this screen or item |
| `screens[1].widget.accept` | 100%: every leaf is pure. | correct | same basis as the row above for this screen or item |
| `screens[1].widget.wrong[0]` | slip d1 = 0.725 | correct | same basis as the row above for this screen or item |
| `screens[1].widget.wrong[1]` | slip d3 = 0.8 | correct | same basis as the row above for this screen or item |
| `screens[1].hints[0].text` | When does an unlimited tree stop growing? | correct | same basis as the row above for this screen or item |
| `screens[1].hints[1].text` | It stops only when every leaf is pure. Slide to unlimited and look at the smallest rectangles. | correct | same basis as the row above for this screen or item |
| `screens[1].hints[2].text` | A pure leaf predicts each of its loans correctly, so none is wrong. | correct | same basis as the row above for this screen or item |
| `screens[1].feedback.correct` | 100%: the tree has memorised its loans. | correct | same basis as the row above for this screen or item |
| `screens[1].feedback.generic` | Not quite right. Ask what is true of every leaf when the tree has no limit. | correct | same basis as the row above for this screen or item |
| `screens[1].feedback.byKey.d1` | 72.5% is the depth-1 tree. With no limit the tree keeps splitting until every leaf is pure. | correct | same basis as the row above for this screen or item |
| `screens[1].feedback.byKey.d3` | 80% is the depth-3 tree. With no limit, every leaf ends pure. | correct | same basis as the row above for this screen or item |
| `screens[1].explain.text` | With no limit the tree carves 32 rectangles, some around a single loan, until each is pure. On… | correct | same basis as the row above for this screen or item |
| `screens[2].prose` | Depth is one control. `min_samples_leaf` is another: every leaf must hold at least that many t… | correct | Each leaf holds at least 20 of 300 rows so at most 15 leaves (pigeonhole); sklearn docs for min_samples_leaf and min_samples_split. Fitted leaf count and test accuracy in script l3.minleaf. |
| `screens[2].question` | With `min_samples_leaf=20` on 300 rows, what is the largest number of leaves possible? | correct | same basis as the row above for this screen or item |
| `screens[2].widget.answer` | key = 15 | correct | same basis as the row above for this screen or item |
| `screens[2].widget.accept` | 15: 300 rows ÷ 20 per leaf. | correct | same basis as the row above for this screen or item |
| `screens[2].widget.wrong[0]` | slip twenty = 20 | correct | same basis as the row above for this screen or item |
| `screens[2].widget.wrong[1]` | slip split = 280 | correct | same basis as the row above for this screen or item |
| `screens[2].hints[0].text` | Every training row ends in exactly one leaf. | correct | same basis as the row above for this screen or item |
| `screens[2].hints[1].text` | Each leaf needs at least 20 of the 300 rows. | correct | same basis as the row above for this screen or item |
| `screens[2].hints[2].text` | $300 / 20 = 15$ leaves at most. | correct | same basis as the row above for this screen or item |
| `screens[2].feedback.correct` | At most 15; scikit-learn grows 10 here. | correct | same basis as the row above for this screen or item |
| `screens[2].feedback.generic` | Not quite right. Divide the rows by the smallest number a leaf may hold. | correct | same basis as the row above for this screen or item |
| `screens[2].feedback.byKey.twenty` | 20 is the floor per leaf, not the number of leaves. Divide 300 by it. | correct | same basis as the row above for this screen or item |
| `screens[2].feedback.byKey.split` | Leaves share the 300 rows. Each holds at least 20, so there are at most 15. | correct | same basis as the row above for this screen or item |
| `screens[2].explain.text` | The fitted tree has 10 leaves, inside the cap of 15. Its test accuracy is 77%, against 66% for… | correct | same basis as the row above for this screen or item |
| `screens[3].prose` | Now set `min_samples_leaf=151` on the same 300 rows. | correct | 151 + 151 = 302 > 300, so no admissible split; a single leaf predicts the majority class. Script l3.minleaf151. |
| `screens[3].question` | How many leaves does the tree have? | correct | same basis as the row above for this screen or item |
| `screens[3].widget.answer` | key = 1 | correct | same basis as the row above for this screen or item |
| `screens[3].widget.accept` | 1: no split can leave 151 rows on both sides. | correct | same basis as the row above for this screen or item |
| `screens[3].widget.wrong[0]` | slip stump = 2 | correct | same basis as the row above for this screen or item |
| `screens[3].hints[0].text` | Could the root split at all? | correct | same basis as the row above for this screen or item |
| `screens[3].hints[1].text` | Both sides of a split would need at least 151 rows. | correct | same basis as the row above for this screen or item |
| `screens[3].hints[2].text` | $151 + 151 = 302 > 300$, so no split is allowed. | correct | same basis as the row above for this screen or item |
| `screens[3].feedback.correct` | One leaf: the root itself. | correct | same basis as the row above for this screen or item |
| `screens[3].feedback.generic` | Not quite right. Check whether any split could leave 151 rows on each side. | correct | same basis as the row above for this screen or item |
| `screens[3].feedback.byKey.stump` | A stump needs two leaves of at least 151 rows, 302 in all. With 300 rows the root cannot split. | correct | same basis as the row above for this screen or item |
| `screens[3].explain.text` | Once the floor passes half the data, not even a one-split stump fits. The tree predicts the ma… | correct | same basis as the row above for this screen or item |
| `screens[4].prose` | Reproduce the U-shape. For each depth, fit a tree on the training rows. Score it on both sets … | correct | Expected lists reproduced with sklearn 1.6.1 (script l3.depth_curve, l3.seed5) and by the page grader on the solution. |
| `screens[4].question` | Complete `train_test_acc_by_depth` so it returns two lists of accuracies, rounded to 4 places. | correct | same basis as the row above for this screen or item |
| `screens[4].widget.how` | Check runs 3 hidden tests: two seeded loan books and a tiny one. Each accuracy is compared wit… | correct | same basis as the row above for this screen or item |
| `screens[4].widget.solution` | solution code: return train_acc, test_acc | correct | same basis as the row above for this screen or item |
| `screens[4].widget.tests[0]` | 3 hidden tests, expected values | correct | same basis as the row above for this screen or item |
| `screens[4].hints[0].text` | Fit inside the loop, once per depth. | correct | same basis as the row above for this screen or item |
| `screens[4].hints[1].text` | `DecisionTreeClassifier(max_depth=d, random_state=0).fit(X_train, y_train)`. | correct | same basis as the row above for this screen or item |
| `screens[4].hints[2].text` | `test_acc.append(round(float(model.score(X_test, y_test)), 4))`. | correct | same basis as the row above for this screen or item |
| `screens[4].feedback.correct` | Train accuracy climbs to 1.0 while test accuracy peaks at depth 2. | correct | same basis as the row above for this screen or item |
| `screens[4].feedback.generic` | Some tests failed. Fit each tree on the training rows only, and score the test list on the tes… | correct | same basis as the row above for this screen or item |
| `screens[4].explain.text` | On `make_loans(3, 500)` train accuracy runs 0.71, 0.78, 0.79, 0.84, 0.93, 1.0. Test accuracy p… | correct | same basis as the row above for this screen or item |
| `screens[5].prose` | A colleague fits depths 1 to 15 and keeps depth 2 because its test accuracy is best. They repo… | correct | Selecting a hyperparameter on the test set biases the reported test score upwards: ESL 7.2 (train, validation, test) and 7.10.2. Simulated in script l3.testset_selection (best-of-15 test accuracy against fresh-sample accuracy). |
| `screens[5].question` | What is wrong with the 81.5%? | correct | same basis as the row above for this screen or item |
| `screens[5].widget.options[0].text` | It is optimistic: the test set chose the depth, so it no longer measures unseen data | correct | same basis as the row above for this screen or item |
| `screens[5].widget.options[1].text` | Nothing: test data was never used for fitting | correct | same basis as the row above for this screen or item |
| `screens[5].widget.options[1].why` | No tree was fitted on it, but it picked the winner among 15 trees. A choice made on the test s… | correct | same basis as the row above for this screen or item |
| `screens[5].widget.options[2].text` | It is too low: deeper trees would do better live | correct | same basis as the row above for this screen or item |
| `screens[5].widget.options[2].why` | The deep trees did worse on test data. The problem is the opposite: the best of 15 test scores… | correct | same basis as the row above for this screen or item |
| `screens[5].widget.options[3].text` | Accuracy is the wrong metric for a tree | correct | same basis as the row above for this screen or item |
| `screens[5].widget.options[3].why` | Accuracy is a fair metric here. The issue is which rows chose the depth. | correct | same basis as the row above for this screen or item |
| `screens[5].hints[0].text` | Which data did the choice of depth look at? | correct | same basis as the row above for this screen or item |
| `screens[5].hints[1].text` | Picking the best of 15 test scores rewards luck on those 200 loans. | correct | same basis as the row above for this screen or item |
| `screens[5].hints[2].text` | Choose depth on the training rows by cross-validation, then score the test set once. | correct | same basis as the row above for this screen or item |
| `screens[5].feedback.correct` | Once the test set picks the model, its score is no longer honest. | correct | same basis as the row above for this screen or item |
| `screens[5].feedback.generic` | Not quite right. Ask which rows decided the depth. | correct | same basis as the row above for this screen or item |
| `screens[5].feedback.byKey.fine` | You tuned depth on the test set. Its best score is partly luck in those 200 loans, so it overs… | correct | same basis as the row above for this screen or item |
| `screens[5].explain.text` | Picking the best of 15 test scores rewards the depth that happened to suit those 200 loans. Th… | correct | same basis as the row above for this screen or item |
| `screens[6].prose` | `cross_val_score(model, X, y, cv=folds)` splits the training rows into folds, fits on all but … | correct | cross_val_score with integer cv on a classifier uses StratifiedKFold without shuffling (sklearn docs, cross_val_score cv parameter). CV table and both books refit in script l3.cv. |
| `screens[6].canvas.state.caption` | 5-fold CV on the 300 training loans of `make_loans(3, 500)`. | correct | same basis as the row above for this screen or item |
| `screens[6].question` | Complete `best_depth_cv` so it returns the depth with the highest mean CV accuracy. | correct | same basis as the row above for this screen or item |
| `screens[6].widget.how` | Check runs 3 hidden tests: two loan books and one whose risk turns on a single threshold. The … | correct | same basis as the row above for this screen or item |
| `screens[6].widget.solution` | solution code: return best | correct | same basis as the row above for this screen or item |
| `screens[6].widget.tests[0]` | 3 hidden tests, expected values | correct | same basis as the row above for this screen or item |
| `screens[6].hints[0].text` | `cross_val_score` returns one accuracy per fold. | correct | same basis as the row above for this screen or item |
| `screens[6].hints[1].text` | Take the `.mean()` of those scores. | correct | same basis as the row above for this screen or item |
| `screens[6].hints[2].text` | `score = cross_val_score(model, X, y, cv=folds).mean()`. | correct | same basis as the row above for this screen or item |
| `screens[6].feedback.correct` | CV on the training rows picks depth 3; the single-threshold book picks depth 1. | correct | same basis as the row above for this screen or item |
| `screens[6].feedback.generic` | Some tests failed. Average the fold scores, and keep the first depth on a tie by using strict … | correct | same basis as the row above for this screen or item |
| `screens[6].explain.text` | CV picks depth 3, at 77.0%; scored once on the test set it gets 80.5%, an honest number. On `m… | correct | same basis as the row above for this screen or item |
| `screens[7].prose` | **Cost-complexity pruning** grows the full tree, then cuts back. It scores a tree by its total… | correct | Cost-complexity criterion and weakest-link pruning: Breiman et al. (1984) ch. 3; ESL eq. 9.16; sklearn user guide 1.10.8 (effective alpha = (R(t) - R(T_t)) / (/T_t/ - 1)). 0.028 / 2 = 0.014; node b alone has effective alpha 0.016, so the root link is the weakest. |
| `screens[7].canvas.state.caption` | $R$ is weighted impurity. As one leaf the branch has $R = 0.040$; its three leaves add to $0.0… | correct | same basis as the row above for this screen or item |
| `screens[7].question` | Cutting the branch to one leaf saves 2 leaves and costs $0.040 - 0.012 = 0.028$ of impurity. A… | correct | same basis as the row above for this screen or item |
| `screens[7].widget.answer` | key = 0.014 | correct | same basis as the row above for this screen or item |
| `screens[7].widget.accept` | 0.014: $0.028 / 2$. | correct | same basis as the row above for this screen or item |
| `screens[7].widget.wrong[0]` | slip nodiv = 0.028 | correct | same basis as the row above for this screen or item |
| `screens[7].widget.wrong[1]` | slip three = 0.0093 | correct | same basis as the row above for this screen or item |
| `screens[7].hints[0].text` | The cut removes 2 leaves and adds $0.028$ of impurity. | correct | same basis as the row above for this screen or item |
| `screens[7].hints[1].text` | It pays when $\alpha \times 2$ exceeds $0.028$. | correct | same basis as the row above for this screen or item |
| `screens[7].hints[2].text` | $\alpha > 0.028 / 2 = 0.014$. | correct | same basis as the row above for this screen or item |
| `screens[7].feedback.correct` | Above $\alpha = 0.014$ the branch goes. | correct | same basis as the row above for this screen or item |
| `screens[7].feedback.generic` | Not quite right. Divide the impurity cost by the number of leaves the cut removes. | correct | same basis as the row above for this screen or item |
| `screens[7].feedback.byKey.nodiv` | That is the impurity cost. Spread it over the 2 leaves saved. | correct | same basis as the row above for this screen or item |
| `screens[7].feedback.byKey.three` | The branch has 3 leaves but becomes 1, so it saves 2, not 3. | correct | same basis as the row above for this screen or item |
| `screens[7].explain.text` | Cut when $\alpha \cdot 2 > 0.028$, so $\alpha > 0.014$. scikit-learn computes this break-even … | correct | same basis as the row above for this screen or item |
| `screens[8].prose` | `cost_complexity_pruning_path` lists the break-even alphas of the full tree. Passing `ccp_alph… | correct | sklearn prunes while effective alpha <= ccp_alpha (_tree.pyx _CCPPruneController). Path length, last four alphas, leaf counts and accuracies refit in script l3.prune. |
| `screens[8].question` | Complete `leaves_at_alpha` so it returns the number of leaves after pruning at `alpha`. | correct | same basis as the row above for this screen or item |
| `screens[8].widget.how` | Check runs 5 hidden tests on two seeded loan books, at alphas chosen away from the break-even … | correct | same basis as the row above for this screen or item |
| `screens[8].widget.solution` | solution code: return int(model.get_n_leaves()) | correct | same basis as the row above for this screen or item |
| `screens[8].widget.tests[0]` | 5 hidden tests, expected values | correct | same basis as the row above for this screen or item |
| `screens[8].hints[0].text` | `ccp_alpha` is an argument of the tree itself. | correct | same basis as the row above for this screen or item |
| `screens[8].hints[1].text` | `DecisionTreeClassifier(ccp_alpha=alpha, random_state=0)`. | correct | same basis as the row above for this screen or item |
| `screens[8].hints[2].text` | `model = DecisionTreeClassifier(ccp_alpha=alpha, random_state=0).fit(X, y)`. | correct | same basis as the row above for this screen or item |
| `screens[8].feedback.correct` | 79 leaves unpruned, 5 at $\alpha = 0.01$. | correct | same basis as the row above for this screen or item |
| `screens[8].feedback.generic` | Some tests failed. Pass `ccp_alpha=alpha` and fit on `X, y`. | correct | same basis as the row above for this screen or item |
| `screens[8].explain.text` | At $\alpha = 0.01$ the tree keeps 5 leaves. Its training accuracy drops from 100% to 79.3%, an… | correct | same basis as the row above for this screen or item |
| `screens[9].prose` | Draw 120 loans at random, with replacement, from the 120 training loans, and fit a depth-2 tre… | correct | Instability of trees under resampling: ESL 9.2.4 (instability of trees), Breiman (1996) Bagging Predictors section 1. Node counts are internally consistent (children sum to parents). Root-feature instability over bootstrap samples simulated in script l3.bootstrap_roots. |
| `screens[9].question` | What does this say about a single deep tree? | correct | same basis as the row above for this screen or item |
| `screens[9].widget.options[0].text` | It has high variance: a small change in the data changes the whole tree | correct | same basis as the row above for this screen or item |
| `screens[9].widget.options[1].text` | It has high bias: it cannot fit the data | correct | same basis as the row above for this screen or item |
| `screens[9].widget.options[1].why` | Unlimited, it fits every training loan. Its weakness is instability, not rigidity. | correct | same basis as the row above for this screen or item |
| `screens[9].widget.options[2].text` | One of the samples must be faulty | correct | same basis as the row above for this screen or item |
| `screens[9].widget.options[2].why` | Both are fair samples of the same 120 loans. The tree itself is what swings. | correct | same basis as the row above for this screen or item |
| `screens[9].widget.options[3].text` | Only the root question is unstable; the rest is fixed | correct | same basis as the row above for this screen or item |
| `screens[9].widget.options[3].why` | The questions below the root changed too, because each depends on which loans reached that nod… | correct | same basis as the row above for this screen or item |
| `screens[9].hints[0].text` | Compare the root questions. | correct | same basis as the row above for this screen or item |
| `screens[9].hints[1].text` | Sample 1 asks about leverage first; sample 2 asks about cover. | correct | same basis as the row above for this screen or item |
| `screens[9].hints[2].text` | Same population, different questions all the way down: the fitted tree swings with the sample. | correct | same basis as the row above for this screen or item |
| `screens[9].feedback.correct` | High variance, low bias: the deep tree's signature. | correct | same basis as the row above for this screen or item |
| `screens[9].feedback.generic` | Not quite right. The two samples came from the same loans; what changed? | correct | same basis as the row above for this screen or item |
| `screens[9].explain.text` | Sample 1's tree starts with *leverage ≤ 2.03*, sample 2's with *cover ≤ 3.18*. Grown to full d… | correct | same basis as the row above for this screen or item |
| `screens[10].prose` | A researcher fits an unlimited tree to 300 trading days. One leaf is a rule with 14 nested con… | correct | 300 / 2^14 = 0.0183; slips 300/14 = 21.4 and 150 recomputed (script l3.s10). Depth 2 or 3 leaves hold 300/4 = 75 to 300/8 = 37.5 rows. |
| `screens[10].question` | About how many of the 300 days would satisfy all 14 conditions? | correct | same basis as the row above for this screen or item |
| `screens[10].widget.answer` | key = 0.0183 | correct | same basis as the row above for this screen or item |
| `screens[10].widget.accept` | About 0.02: $300 / 2^{14} = 300 / 16{,}384$. | correct | same basis as the row above for this screen or item |
| `screens[10].widget.wrong[0]` | slip lin = 21.4 | correct | same basis as the row above for this screen or item |
| `screens[10].widget.wrong[1]` | slip half = 150 | correct | same basis as the row above for this screen or item |
| `screens[10].hints[0].text` | Each condition halves the days. | correct | same basis as the row above for this screen or item |
| `screens[10].hints[1].text` | After 14 halvings, 300 becomes $300 / 2^{14}$. | correct | same basis as the row above for this screen or item |
| `screens[10].hints[2].text` | $2^{14} = 16{,}384$, so $300 / 16{,}384 \approx 0.018$. | correct | same basis as the row above for this screen or item |
| `screens[10].feedback.correct` | Far less than one day: the rule describes one or two particular days. | correct | same basis as the row above for this screen or item |
| `screens[10].feedback.generic` | Not quite right. Halve 300 fourteen times. | correct | same basis as the row above for this screen or item |
| `screens[10].feedback.byKey.lin` | You divided by 14. Each condition halves what is left, so divide by $2^{14}$. | correct | same basis as the row above for this screen or item |
| `screens[10].feedback.byKey.half` | That is one condition. There are 14. | correct | same basis as the row above for this screen or item |
| `screens[10].explain.text` | Halving 14 times leaves about 0.02 days, so the leaf exists only by fitting one or two real da… | correct | same basis as the row above for this screen or item |
| `summary.ideas[0]` | An unlimited tree reaches 100% training accuracy by giving single rows their own leaves. Its t… | correct | Restates screens 1 to 10; same bases (ESL 9.2.2, 7.10; Breiman et al. 1984 ch. 3). |
| `summary.ideas[1]` | max_depth, min_samples_leaf, min_samples_split and ccp_alpha limit growth; choose them by cros… | correct | same basis as the row above for this screen or item |
| `summary.ideas[2]` | A deep tree is low bias and high variance: resample the rows and its questions change all the … | correct | same basis as the row above for this screen or item |
| `summary.formula.tex` | C_\alpha(T) = R(T) + \alpha\,/T/ | correct | same basis as the row above for this screen or item |
| `summary.formula.note` | $R$ is the weighted impurity of the leaves, $/T/$ the number of leaves. | correct | same basis as the row above for this screen or item |
| `summary.trap` | Choosing the depth with the test set, which makes the reported test score optimistic. | correct | same basis as the row above for this screen or item |
| `quiz[0].prose` | After pruning at $\alpha = 0.01$ a tree's training accuracy falls from 100% to 79%. A colleagu… | correct | Figures from screen 9 (script l3.prune). Pruning is judged on held-out error: ESL 9.2.2. |
| `quiz[0].question` | What should you check before deciding? | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[0].text` | Accuracy on held-out rows: the pruned tree scored 80.5% on test against 66% | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[1].text` | Nothing: lower training accuracy means a worse model | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[1].why` | You read training accuracy as skill. Pruning is meant to lower it; only held-out accuracy can … | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[2].text` | That the tree still has at least 10 leaves | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[2].why` | No leaf count is right in itself. Judge the tree on rows it did not see. | correct | same basis as the row above for this screen or item |
| `quiz[0].feedback.correct` | Judge pruning on held-out rows. | correct | same basis as the row above for this screen or item |
| `quiz[0].feedback.generic` | Not quite right. Which accuracy can tell memorising from learning? | correct | same basis as the row above for this screen or item |
| `quiz[0].explain.text` | A pruned tree fits its training rows worse by design. On the 200 test loans it scored 80.5% ag… | correct | same basis as the row above for this screen or item |
| `quiz[1].prose` | An unlimited tree and a depth-1 stump are fitted to the same 300 loans. | correct | Bias-variance of tree size: ESL 9.2.2, 7.3. |
| `quiz[1].question` | Which description fits each? | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[0].text` | Unlimited: low bias, high variance. Stump: high bias, low variance | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[1].text` | Unlimited: high bias, low variance. Stump: low bias, high variance | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[1].why` | You swapped them. The unlimited tree fits anything, so its bias is low; it swings with the sam… | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[2].text` | Both low bias, since trees can fit any shape | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[2].why` | Only a deep tree can. A stump draws one line, so it misses most shapes. | correct | same basis as the row above for this screen or item |
| `quiz[1].feedback.correct` | Depth trades bias for variance. | correct | same basis as the row above for this screen or item |
| `quiz[1].feedback.generic` | Not quite right. Which tree could fit any pattern, and which changes most with the sample? | correct | same basis as the row above for this screen or item |
| `quiz[1].explain.text` | A deep tree can carve any region, so its bias is low, but each sample gives a different tree. … | correct | same basis as the row above for this screen or item |
| `quiz[2].prose` | A tree has `min_samples_split=10`. A node holds 9 training loans: 5 defaults and 4 repaid. | correct | sklearn docs: min_samples_split is the minimum number of samples required to split an internal node; a leaf predicts its majority (5 against 4). |
| `quiz[2].question` | What does the tree do at this node? | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[0].text` | It makes the node a leaf predicting default | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[1].text` | It splits, since the node is not pure | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[1].why` | The node has fewer than 10 rows, so it may not split, pure or not. | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[2].text` | It merges the node with its sibling | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[2].why` | Trees never merge nodes while growing; a node that cannot split becomes a leaf. | correct | same basis as the row above for this screen or item |
| `quiz[2].feedback.correct` | Too few rows to split: it is a leaf. | correct | same basis as the row above for this screen or item |
| `quiz[2].feedback.generic` | Not quite right. Compare the node's size with `min_samples_split`. | correct | same basis as the row above for this screen or item |
| `quiz[2].explain.text` | `min_samples_split=10` forbids splitting nodes with fewer than 10 rows. The node becomes a lea… | correct | same basis as the row above for this screen or item |
| `quiz[3].prose` | Default risk in a loan book depends only on whether leverage exceeds 3.5. You choose depth fro… | correct | CV accuracies on make_one_threshold(2) refit in script l3.cv. |
| `quiz[3].question` | Which depth do you expect CV to choose? | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[0].text` | Depth 1: one question captures the whole signal | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[1].text` | Depth 6: more questions never hurt | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[1].why` | Extra questions fit noise. On `make_one_threshold(2)` depth 6 scored 85.7% in CV against 89.3%… | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[2].text` | Depth 2: a tree needs two features | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[2].why` | A tree may use one feature only. Cover carries no signal here. | correct | same basis as the row above for this screen or item |
| `quiz[3].feedback.correct` | One threshold, one question. | correct | same basis as the row above for this screen or item |
| `quiz[3].feedback.generic` | Not quite right. How many questions does the true rule need? | correct | same basis as the row above for this screen or item |
| `quiz[3].explain.text` | The true rule is one threshold, so a stump at leverage 3.5 is the right model. Each further sp… | correct | same basis as the row above for this screen or item |

## l4-predicting-numbers.json

| JSON path | Claim | Verdict | Basis |
|---|---|---|---|
| `objectives[0]` | Fit a regression tree and read its step-shaped predictions. | correct | Restates screens 1 to 5 and 11; ESL 9.2.1 and 9.2.2. |
| `objectives[1]` | Say when a tree beats a line and why it cannot extrapolate. | correct | same basis as the row above for this screen or item |
| `screens[0].prose` | Eight trading days: yesterday's realised volatility across, today's down. A tree has already s… | correct | The constant minimising squared error is the mean (ESL 9.2.2, eq. 9.11). Left days 11, 13, 12, 16: mean 13, SSE 14; median 12.5; right mean 24 (script l4.s0). |
| `screens[0].canvas.derive.caption` | Left level {{fixed(L.y, 1)}}%: squared error on the left days {{fixed(pow(11 - L.y, 2)+pow(13 … | correct | same basis as the row above for this screen or item |
| `screens[0].question` | Drag the left level to make the squared error on the left days as small as possible. | correct | same basis as the row above for this screen or item |
| `screens[0].hints[0].text` | Watch the caption as you drag: it adds the four squared gaps. | correct | same basis as the row above for this screen or item |
| `screens[0].hints[1].text` | Too high or too low, one side's gaps grow fast. Look for the balance point. | correct | same basis as the row above for this screen or item |
| `screens[0].hints[2].text` | The four left days are 11, 13, 12 and 16. Their mean is 13. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.correct` | 13%: squared error 14, its smallest value. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.generic` | Not quite right. Keep dragging until the caption's squared error stops falling. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.byKey.median` | 12.5 is the median of the four days. Squared error is smallest at the mean, 13. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.byKey.high` | The level sits above most of the left days. Pull it down until the gaps balance. | correct | same basis as the row above for this screen or item |
| `screens[0].explain.text` | The squared error bottoms out at 13%, the mean of 11, 13, 12 and 16. A regression tree's leaf … | correct | same basis as the row above for this screen or item |
| `screens[1].prose` | Before splitting, one level for all eight days, their mean of 18.5%, leaves a squared error of… | correct | All seven candidate SSE figures and the parent's 270 recomputed (script l4.s1). Regression split criterion: minimise the summed squared error of the two sides, ESL eq. 9.13. sklearn root threshold checked in the same script. |
| `screens[1].canvas.state.caption` | Total of both sides' squared errors around their own means. | correct | same basis as the row above for this screen or item |
| `screens[1].question` | Tap the split a regression tree would choose. | correct | same basis as the row above for this screen or item |
| `screens[1].widget.answer` | key = ["r3"] | correct | same basis as the row above for this screen or item |
| `screens[1].hints[0].text` | The tree wants the split that removes the most squared error. | correct | same basis as the row above for this screen or item |
| `screens[1].hints[1].text` | Look for the smallest number in the right column. | correct | same basis as the row above for this screen or item |
| `screens[1].hints[2].text` | At 20.5% only 28 is left: a drop of 242 from 270. | correct | same basis as the row above for this screen or item |
| `screens[1].feedback.correct` | 20.5%: it cuts the squared error from 270 to 28. | correct | same basis as the row above for this screen or item |
| `screens[1].feedback.generic` | Not quite right. Pick the row with the least squared error left. | correct | same basis as the row above for this screen or item |
| `screens[1].feedback.byKey.r4` | 24% puts the day at 22% with the high days. 124.8 is left, far more than at 20.5%. | wrong | A split at 24% sends the day at 22% left, with the calm days (script l4.s1_r4). Finding 5. |
| `screens[1].feedback.byKey.r6` | 32% splits off one day. The big jump between 19% and 22% stays inside one side. | correct | All seven candidate SSE figures and the parent's 270 recomputed (script l4.s1). Regression split criterion: minimise the summed squared error of the two sides, ESL eq. 9.13. sklearn root threshold checked in the same script. |
| `screens[1].explain.text` | Splitting at 20.5% leaves 28 of the 270, a drop of 242. For regression, this drop in squared e… | correct | same basis as the row above for this screen or item |
| `screens[2].prose` | A tree on 200 days from `make_vol(1, 300)`, using yesterday's vol only; 120 of the days are pl… | correct | Piecewise-constant fit, ESL 9.2.1. A depth-d binary tree has at most 2^d leaves. Leaf counts 2, 4, 8, 15 and test MSE at depths 2 to 4 refit on make_vol(1, 300) with vol only (script l4.vol_depth). |
| `screens[2].canvas.derive.caption` | Depth {{d}}: {{params.nl[d - 1]}} leaves. | correct | same basis as the row above for this screen or item |
| `screens[2].question` | At depth 3, how many different forecasts can the tree give? | correct | same basis as the row above for this screen or item |
| `screens[2].widget.answer` | key = 8 | correct | same basis as the row above for this screen or item |
| `screens[2].widget.accept` | 8: one per leaf, $2^3$. | correct | same basis as the row above for this screen or item |
| `screens[2].widget.wrong[0]` | slip three = 3 | correct | same basis as the row above for this screen or item |
| `screens[2].widget.wrong[1]` | slip six = 6 | correct | same basis as the row above for this screen or item |
| `screens[2].hints[0].text` | Count the flat steps at depth 3. | correct | same basis as the row above for this screen or item |
| `screens[2].hints[1].text` | Each leaf gives one step. | correct | same basis as the row above for this screen or item |
| `screens[2].hints[2].text` | Three levels of yes-or-no questions give $2^3 = 8$ leaves. | correct | same basis as the row above for this screen or item |
| `screens[2].feedback.correct` | Eight steps, one per leaf. | correct | same basis as the row above for this screen or item |
| `screens[2].feedback.generic` | Not quite right. Count the horizontal steps at depth 3. | correct | same basis as the row above for this screen or item |
| `screens[2].feedback.byKey.three` | 3 is the depth. Each level doubles the leaves: $2^3$. | correct | same basis as the row above for this screen or item |
| `screens[2].feedback.byKey.six` | Count again at depth 3; some steps are short. | correct | same basis as the row above for this screen or item |
| `screens[2].explain.text` | A regression tree's forecast is a **step function**: flat within each leaf, jumping at each th… | correct | same basis as the row above for this screen or item |
| `screens[3].prose` | Now remove the depth limit and set a floor on leaf size instead. Setting 1 is `min_samples_lea… | correct | Leaf counts 197, 16, 4 and the train and test MSE figures refit (script l4.vol_minleaf). min_samples_leaf as a smoothing control: sklearn user guide 1.10.5. |
| `screens[3].canvas.derive.caption` | min_samples_leaf {{params.mins[k - 1]}}: {{params.nl[k - 1]}} leaves. | correct | same basis as the row above for this screen or item |
| `screens[3].question` | With `min_samples_leaf=1` and no depth limit, what does the tree forecast for a day it was tra… | correct | same basis as the row above for this screen or item |
| `screens[3].widget.options[0].text` | That day's own value, since its leaf holds that day alone | imprecise | Same hypothesis: alone only when no other day has the same vol (script l4.s3_alone). Finding 15. |
| `screens[3].widget.options[1].text` | The mean of all 200 days | correct | Leaf counts 197, 16, 4 and the train and test MSE figures refit (script l4.vol_minleaf). min_samples_leaf as a smoothing control: sklearn user guide 1.10.5. |
| `screens[3].widget.options[1].why` | That is a tree with no splits at all. With no limit, each leaf shrinks to a single day. | correct | same basis as the row above for this screen or item |
| `screens[3].widget.options[2].text` | The mean of its regime, about 12%, 20% or 32% | correct | same basis as the row above for this screen or item |
| `screens[3].widget.options[2].why` | That is what depth 2 gives. With no limit the tree keeps splitting past the regimes. | correct | same basis as the row above for this screen or item |
| `screens[3].widget.options[3].text` | Nothing: a leaf needs at least two rows | correct | same basis as the row above for this screen or item |
| `screens[3].widget.options[3].why` | A leaf may hold one row; it forecasts that row's value. | correct | same basis as the row above for this screen or item |
| `screens[3].hints[0].text` | How small can a leaf get with a floor of 1? | correct | same basis as the row above for this screen or item |
| `screens[3].hints[1].text` | A leaf with one day has that day as its mean. | correct | same basis as the row above for this screen or item |
| `screens[3].hints[2].text` | With no limit each training day ends alone in a leaf, so the forecast equals its own value. | imprecise | 197 leaves for 200 days: three pairs of days share a vol and a leaf (script l4.s3_alone). Finding 15. |
| `screens[3].feedback.correct` | One day per leaf: the forecast copies it. | correct | Leaf counts 197, 16, 4 and the train and test MSE figures refit (script l4.vol_minleaf). min_samples_leaf as a smoothing control: sklearn user guide 1.10.5. |
| `screens[3].feedback.generic` | Not quite right. What is the mean of a leaf holding one day? | correct | same basis as the row above for this screen or item |
| `screens[3].explain.text` | A floor of 1 gives 197 leaves and a near-zero training MSE of 0.16, but a test MSE of 13.9. A … | correct | same basis as the row above for this screen or item |
| `screens[4].prose` | The training days had yesterday's vol between 8% and 40%. In a crisis it reaches 60%. The dept… | correct | Trees are constant beyond the outermost threshold and every prediction is a mean of training targets, so they cannot extrapolate (ESL 9.2.4 lack of smoothness; Hengl et al. 2018 on RF extrapolation). Line at 60: 3.051 + 0.8356 x 60 = 53.19. Leaf mean 35.71, largest training target 38.82 and the fitted line refit (script l4.extrap). |
| `screens[4].question` | What does the tree forecast at 60%? | correct | same basis as the row above for this screen or item |
| `screens[4].widget.options[0].text` | 35.71%, the same as at 40% | correct | same basis as the row above for this screen or item |
| `screens[4].widget.options[1].text` | About 53%, continuing the trend | correct | same basis as the row above for this screen or item |
| `screens[4].widget.options[1].why` | You expected the tree to extend the trend. That is the line. A tree's last leaf covers everyth… | correct | same basis as the row above for this screen or item |
| `screens[4].widget.options[2].text` | No forecast: 60% is outside the data | correct | same basis as the row above for this screen or item |
| `screens[4].widget.options[2].why` | The tree always answers. Every value above its last threshold falls in the last leaf. | correct | same basis as the row above for this screen or item |
| `screens[4].widget.options[3].text` | 38.82%, the largest day in training | correct | same basis as the row above for this screen or item |
| `screens[4].widget.options[3].why` | That one day is averaged with the others in its leaf. The leaf mean is the forecast. | correct | same basis as the row above for this screen or item |
| `screens[4].hints[0].text` | Which leaf does a day at 60% fall into? | correct | same basis as the row above for this screen or item |
| `screens[4].hints[1].text` | Every question compares vol with a threshold below 40%. A day at 60% answers each one the same… | correct | same basis as the row above for this screen or item |
| `screens[4].hints[2].text` | It lands in the rightmost leaf, which forecasts that leaf's mean. | correct | same basis as the row above for this screen or item |
| `screens[4].feedback.correct` | 35.71%: the forecast is flat beyond the data. | correct | same basis as the row above for this screen or item |
| `screens[4].feedback.generic` | Not quite right. Follow a day at 60% through the tree's thresholds. | correct | same basis as the row above for this screen or item |
| `screens[4].feedback.byKey.trend` | You expected the tree to extrapolate. It cannot: past 40% it repeats its last leaf's mean. | correct | same basis as the row above for this screen or item |
| `screens[4].explain.text` | A tree cannot extrapolate. Above its last threshold the forecast stays at 35.71%, and it can n… | correct | same basis as the row above for this screen or item |
| `screens[5].prose` | Two seeded data sets of 100 rows, 60 to train and 40 to test. In `make_linear` the target rise… | correct | Table figures are the expected values of the screen 10 tests, reproduced by sklearn 1.6.1 (script l4.tree_vs_line). Line beats tree on linear truth and the reverse on a step: ISLR 8.1.3, figure 8.7. Checked over 200 seeds in script l4.tree_vs_line_seeds. |
| `screens[5].question` | Which reading of the table is right? | correct | same basis as the row above for this screen or item |
| `screens[5].widget.options[0].text` | The line wins on the steady data; the tree wins on the jump | correct | same basis as the row above for this screen or item |
| `screens[5].widget.options[1].text` | The tree wins on both, because it is the more flexible model | correct | same basis as the row above for this screen or item |
| `screens[5].widget.options[1].why` | On the steady data its steps miss the slope: 17.24 against 10.29. Flexibility only helps where… | correct | same basis as the row above for this screen or item |
| `screens[5].widget.options[2].text` | The line wins on both, because trees overfit | correct | same basis as the row above for this screen or item |
| `screens[5].widget.options[2].why` | On the jump the line has to smear a step into a slope: 21.42 against 11.46. | correct | same basis as the row above for this screen or item |
| `screens[5].widget.options[3].text` | Neither: the differences are noise | correct | same basis as the row above for this screen or item |
| `screens[5].widget.options[3].why` | The gaps are large, about 7 and 10 units of MSE, on 40 test rows each. | correct | same basis as the row above for this screen or item |
| `screens[5].hints[0].text` | Compare the models row by row. | correct | same basis as the row above for this screen or item |
| `screens[5].hints[1].text` | Row 1: 17.24 against 10.29. Row 2: 11.46 against 21.42. | correct | same basis as the row above for this screen or item |
| `screens[5].hints[2].text` | Each model wins where its shape matches the truth. | correct | same basis as the row above for this screen or item |
| `screens[5].feedback.correct` | Match the model's shape to the data's shape. | correct | same basis as the row above for this screen or item |
| `screens[5].feedback.generic` | Not quite right. Compare the two numbers in each row separately. | correct | same basis as the row above for this screen or item |
| `screens[5].explain.text` | With 60 rows, the tree's eight steps approximate a straight line badly, so the line wins on sm… | correct | same basis as the row above for this screen or item |
| `screens[6].prose` | On screen 1 you found that the mean minimises squared error. Prove it for a leaf with values $… | correct | S'(c) = -2 sum(y_i - c), zero at c = mean; S'' = 2n > 0. Standard calculus (also Casella and Berger example 2.2.6 on minimising E(X - b)^2). |
| `screens[6].question` | Put the lines of the proof in order. | correct | same basis as the row above for this screen or item |
| `screens[6].widget.lines[0].text` | $S(c) = \sum_i (y_i - c)^2$, the squared error of forecast $c$ | correct | same basis as the row above for this screen or item |
| `screens[6].widget.lines[1].text` | $S'(c) = -2 \sum_i (y_i - c)$, differentiating each term | correct | same basis as the row above for this screen or item |
| `screens[6].widget.lines[2].text` | $S'(c) = 0 \Rightarrow \sum_i y_i = n c$, setting the slope to zero | correct | same basis as the row above for this screen or item |
| `screens[6].widget.lines[3].text` | $c = \bar y$, dividing by $n$ | correct | same basis as the row above for this screen or item |
| `screens[6].widget.lines[4].text` | $S''(c) = 2n > 0$, so $\bar y$ is a minimum | correct | same basis as the row above for this screen or item |
| `screens[6].widget.answer` | key = ["def", "diff", "zero", "mean", "min"] | correct | same basis as the row above for this screen or item |
| `screens[6].hints[0].text` | Start from what we minimise. | correct | same basis as the row above for this screen or item |
| `screens[6].hints[1].text` | Differentiate, then set the derivative to zero. | correct | same basis as the row above for this screen or item |
| `screens[6].hints[2].text` | Definition, derivative, set to zero, solve for $c$, check the second derivative. | correct | same basis as the row above for this screen or item |
| `screens[6].feedback.correct` | The leaf mean is the best constant under squared error. | correct | same basis as the row above for this screen or item |
| `screens[6].feedback.generic` | Not quite right. Define, differentiate, solve, then check it is a minimum. | correct | same basis as the row above for this screen or item |
| `screens[6].feedback.byKey.min` | The second-derivative check comes after finding $c$. | correct | same basis as the row above for this screen or item |
| `screens[6].explain.text` | $S(c)$ is a parabola in $c$ with its lowest point at $\bar y$. So every leaf forecasts its mea… | correct | same basis as the row above for this screen or item |
| `screens[7].prose` | Code the tree from screens 1 and 2. Rows with $x$ at most the threshold form the left leaf, th… | correct | Expected values recomputed (script l4.s7). A wrong-denominator program first fails test 2, run under the page grader. |
| `screens[7].question` | Complete `leaf_mean_predict`, rounding each forecast to 6 places. | correct | same basis as the row above for this screen or item |
| `screens[7].widget.how` | Check runs 3 hidden tests: the eight days, a leaf of one row, and 200 days of `make_vol(1, 300… | correct | same basis as the row above for this screen or item |
| `screens[7].widget.solution` | solution code: for q in x_query] | correct | same basis as the row above for this screen or item |
| `screens[7].widget.tests[0]` | 3 hidden tests, expected values | correct | same basis as the row above for this screen or item |
| `screens[7].hints[0].text` | Mirror the `left` line with `x > threshold`. | correct | same basis as the row above for this screen or item |
| `screens[7].hints[1].text` | A mean is `sum(values) / len(values)`. | correct | same basis as the row above for this screen or item |
| `screens[7].hints[2].text` | `right = [y for x, y in pairs if x > threshold]`, then the two means. | correct | same basis as the row above for this screen or item |
| `screens[7].feedback.correct` | Every query gets the mean of its side's training rows. | correct | same basis as the row above for this screen or item |
| `screens[7].feedback.generic` | Some tests failed. Build `right` with `x > threshold`, and divide each sum by its own side's l… | correct | same basis as the row above for this screen or item |
| `screens[7].feedback.byKey.test-2` | The right leaf holds one row, 100, so it forecasts 100. | correct | same basis as the row above for this screen or item |
| `screens[7].explain.text` | A query at 50 gets 24, the right leaf's mean, however far beyond the data it lies. A leaf with… | correct | same basis as the row above for this screen or item |
| `screens[8].prose` | Score a split as the tree does. Take the parent's squared error around its mean, minus each si… | correct | Hand values: [1,2],[3,4] gives 5 - 0.5 - 0.5 = 4; [10],[0] gives 50; [3],[1,2] gives 2 - 0.5 = 1.5 (script l4.s8). sklearn squared_error impurity is the node MSE, so its impurity decrease is the SSE drop over n (sklearn user guide 1.10.7.2). |
| `screens[8].question` | Complete `sse_gain`, rounded to 6 places. | correct | same basis as the row above for this screen or item |
| `screens[8].widget.how` | Check runs 6 hidden tests, each worked by hand. They cover the eight days, small splits, a con… | correct | same basis as the row above for this screen or item |
| `screens[8].widget.solution` | solution code: return round(sse(parent) - sse(list(y_left)) - sse(list(y_right)), 6) | correct | same basis as the row above for this screen or item |
| `screens[8].widget.tests[0]` | 6 hidden tests, expected values | correct | same basis as the row above for this screen or item |
| `screens[8].hints[0].text` | Use the `sse` helper three times. | correct | same basis as the row above for this screen or item |
| `screens[8].hints[1].text` | Parent first, then subtract each side. | correct | same basis as the row above for this screen or item |
| `screens[8].hints[2].text` | `round(sse(parent) - sse(list(y_left)) - sse(list(y_right)), 6)`. | correct | same basis as the row above for this screen or item |
| `screens[8].feedback.correct` | 242 for the eight days, as the table showed. | correct | same basis as the row above for this screen or item |
| `screens[8].feedback.generic` | Some tests failed. Subtract both sides' squared errors from the parent's, each around its own … | correct | same basis as the row above for this screen or item |
| `screens[8].explain.text` | A constant target gains 0 from every split, so the tree stays a single leaf. Dividing the gain… | correct | same basis as the row above for this screen or item |
| `screens[9].prose` | Fit `DecisionTreeRegressor(max_depth=depth, random_state=0)` and `LinearRegression()` on the t… | correct | Expected tuples reproduced with sklearn 1.6.1 (script l4.tree_vs_line). Four points on y = x: split at 2.5, right mean 3.5, squared error at 5 is 2.25. |
| `screens[9].question` | Complete `tree_vs_line_mse`, returning `(tree_mse, line_mse)` rounded to 4 places. | correct | same basis as the row above for this screen or item |
| `screens[9].widget.how` | Check runs 4 hidden tests: `make_linear(1)`, `make_step(1)`, `make_vol(1, 300)` with both feat… | correct | same basis as the row above for this screen or item |
| `screens[9].widget.solution` | solution code: return round(float(tree_mse), 4), round(float(line_mse), 4) | correct | same basis as the row above for this screen or item |
| `screens[9].widget.tests[0]` | 4 hidden tests, expected values | correct | same basis as the row above for this screen or item |
| `screens[9].hints[0].text` | Fit both models on the training rows. | correct | same basis as the row above for this screen or item |
| `screens[9].hints[1].text` | `DecisionTreeRegressor(max_depth=depth, random_state=0).fit(X_train, y_train)`. | correct | same basis as the row above for this screen or item |
| `screens[9].hints[2].text` | `line = LinearRegression().fit(X_train, y_train)`. | correct | same basis as the row above for this screen or item |
| `screens[9].feedback.correct` | Your numbers reproduce the table: each model wins on its own shape. | correct | same basis as the row above for this screen or item |
| `screens[9].feedback.generic` | Some tests failed. Fit the tree with `max_depth=depth` and `random_state=0`, and the line with… | correct | same basis as the row above for this screen or item |
| `screens[9].explain.text` | On four points of $y = x$, the depth-1 tree forecasts 3.5 at $x = 5$, its right leaf's mean: a… | correct | same basis as the row above for this screen or item |
| `screens[10].prose` | A risk desk forecasts tomorrow's realised vol with a depth-2 tree on yesterday's vol and volum… | correct | Path trace 80 > 26.0 and 80 > 33.0, leaf 31.2. Depth-2 tree, leaf means and the training target range refit (script l4.s10). A prediction is a mean of training targets so it cannot exceed the largest one. |
| `screens[10].question` | What does the tree forecast for tomorrow? | correct | same basis as the row above for this screen or item |
| `screens[10].widget.answer` | key = 0.3121 | correct | same basis as the row above for this screen or item |
| `screens[10].widget.accept` | 31.21: vol 80 is above 26.0 and above 33.0. | correct | same basis as the row above for this screen or item |
| `screens[10].widget.wrong[0]` | slip max = 0.327 | correct | same basis as the row above for this screen or item |
| `screens[10].widget.wrong[1]` | slip eighty = 0.8 | correct | same basis as the row above for this screen or item |
| `screens[10].hints[0].text` | Follow the questions from the top. | correct | same basis as the row above for this screen or item |
| `screens[10].hints[1].text` | Vol 80 is above 26.0, then above 33.0. | correct | same basis as the row above for this screen or item |
| `screens[10].hints[2].text` | That leaf forecasts 31.2. | correct | same basis as the row above for this screen or item |
| `screens[10].feedback.correct` | 31.2%: lower than the 32.7% leaf, and far below 80%. | correct | same basis as the row above for this screen or item |
| `screens[10].feedback.generic` | Not quite right. Answer each question for vol 80 and read the leaf's value. | correct | same basis as the row above for this screen or item |
| `screens[10].feedback.byKey.max` | 32.7 is the leaf for vol between 26 and 33. A day at 80 answers yes to vol > 33.0. | correct | same basis as the row above for this screen or item |
| `screens[10].feedback.byKey.eighty` | A tree never forecasts beyond its leaves' means. Its largest leaf here is 32.7. | correct | same basis as the row above for this screen or item |
| `screens[10].explain.text` | The forecast is 31.2%, the mean of the stressed leaf. A tree's forecast never exceeds its larg… | correct | same basis as the row above for this screen or item |
| `summary.ideas[0]` | A regression tree forecasts the mean of its leaf; it splits where the drop in squared error is… | correct | Restates screens 1 to 5 and 11; ESL 9.2.1 and 9.2.2. |
| `summary.ideas[1]` | Its forecast is a step function: depth and leaf size set how many steps, and too many steps ch… | correct | same basis as the row above for this screen or item |
| `summary.ideas[2]` | It cannot extrapolate: beyond the data the forecast is flat, and it never exceeds the largest … | correct | same basis as the row above for this screen or item |
| `summary.formula.tex` | \Delta = \sum_{i \in P} (y_i - \bar y_P)^2 - \sum_{i \in L} (y_i - \bar y_L)^2 - \sum_{i \in R… | correct | same basis as the row above for this screen or item |
| `summary.formula.note` | Each leaf forecasts its own mean. | correct | same basis as the row above for this screen or item |
| `summary.trap` | Expecting a tree to continue a trend beyond the training range; its forecast stays at the last… | correct | same basis as the row above for this screen or item |
| `quiz[0].prose` | Every training row has the same target, 15%. | correct | Root SSE is 0, every split gains 0; sklearn does not split a node whose impurity is 0 (script l4.q0 fits it). |
| `quiz[0].question` | What tree does `DecisionTreeRegressor()` grow? | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[0].text` | One leaf forecasting 15% | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[1].text` | A full tree, one leaf per row | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[1].why` | No split lowers the squared error, which is already 0, so the root never splits. | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[2].text` | An error: there is nothing to learn | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[2].why` | No error is raised; the tree is a single leaf. | correct | same basis as the row above for this screen or item |
| `quiz[0].feedback.correct` | One leaf: no split can gain anything. | correct | same basis as the row above for this screen or item |
| `quiz[0].feedback.generic` | Not quite right. What is the squared error at the root? | correct | same basis as the row above for this screen or item |
| `quiz[0].explain.text` | The root's squared error is already 0, so every split gains 0 and the tree stops. It forecasts… | correct | same basis as the row above for this screen or item |
| `quiz[1].prose` | A leaf holds four days with next-day vol 18%, 22%, 19% and 25%. | correct | (18 + 22 + 19 + 25) / 4 = 21; median 20.5; midrange 21.5. |
| `quiz[1].question` | What does the leaf forecast? | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.answer` | key = 0.21 | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.accept` | 21: the mean of the four days. | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.wrong[0]` | slip median = 0.205 | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.wrong[1]` | slip mid = 0.215 | correct | same basis as the row above for this screen or item |
| `quiz[1].feedback.correct` | 21%, the leaf mean. | correct | same basis as the row above for this screen or item |
| `quiz[1].feedback.generic` | Not quite right. A regression leaf forecasts the mean of its training targets. | correct | same basis as the row above for this screen or item |
| `quiz[1].feedback.byKey.median` | 20.5 is the median. Squared error is minimised by the mean. | correct | same basis as the row above for this screen or item |
| `quiz[1].feedback.byKey.mid` | 21.5 is halfway between the smallest and largest. Use all four values. | correct | same basis as the row above for this screen or item |
| `quiz[1].explain.text` | $(18 + 22 + 19 + 25)/4 = 21$. The mean minimises the squared error inside the leaf. | correct | same basis as the row above for this screen or item |
| `quiz[2].prose` | You have 40 days and a target that rises steadily with one feature. A colleague fits a depth-4… | correct | Figures from screen 6. 16 leaves over 40 rows is 2.5 rows a leaf; variance of each leaf mean is sigma^2 / n_leaf. |
| `quiz[2].question` | What do you expect against a straight line? | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[0].text` | The line forecasts better: 16 steps over 40 rows chase noise and miss the slope | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[1].text` | The tree, since more leaves track the slope more closely | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[1].why` | With 40 rows each of 16 leaves holds 2 or 3 days, so its steps are mostly noise. | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[2].text` | The same: both fit the training data well | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[2].why` | Training fit is not the test. The tree fits its 40 rows better and new days worse. | correct | same basis as the row above for this screen or item |
| `quiz[2].feedback.correct` | Steps everywhere lose to a line on a smooth slope. | correct | same basis as the row above for this screen or item |
| `quiz[2].feedback.generic` | Not quite right. How many rows would each of the 16 leaves hold? | correct | same basis as the row above for this screen or item |
| `quiz[2].explain.text` | On `make_linear(1)` even a depth-3 tree on 60 rows lost to the line, 17.24 against 10.29. With… | correct | same basis as the row above for this screen or item |
| `quiz[3].prose` | A regression tree was trained on days whose next-day vol ranged from 9% to 41%. | correct | A leaf mean is a convex combination of training targets, so it lies in [9, 41]. |
| `quiz[3].question` | Which forecast is impossible for it? | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[0].text` | 45% | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[1].text` | 9% | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[1].why` | 9% is possible only if a leaf held that one day alone; it is not impossible. | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[2].text` | 25% | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[2].why` | 25% could be a leaf mean of days on either side of it. | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[3].text` | 40% | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[3].why` | A leaf holding only days near the top could average 40%. | correct | same basis as the row above for this screen or item |
| `quiz[3].feedback.correct` | No leaf mean can exceed the largest training value. | correct | same basis as the row above for this screen or item |
| `quiz[3].feedback.generic` | Not quite right. A forecast is a mean of training targets. | correct | same basis as the row above for this screen or item |
| `quiz[3].explain.text` | Each forecast is the mean of some training targets, so it lies between 9% and 41%. A tree cann… | correct | same basis as the row above for this screen or item |

## review-1.json

| JSON path | Claim | Verdict | Basis |
|---|---|---|---|
| `items[0].prose` | The 12-loan tree from lesson 1. A new loan has leverage 2.6 and interest cover 1.4. | correct | Path trace 2.6 <= 3, 1.4 <= 1.5: the leaf holding loan 5 (script l1.leaf). |
| `items[0].question` | What does the tree predict? | correct | same basis as the row above for this screen or item |
| `items[0].widget.options[0].text` | Default: it lands in the leaf with 1 D and 0 R | correct | same basis as the row above for this screen or item |
| `items[0].widget.options[1].text` | Repaid: leverage 2.6 is below 3 | correct | same basis as the row above for this screen or item |
| `items[0].widget.options[1].why` | You stopped after the first question. Cover 1.4 is below 1.5, which sends the loan to the defa… | correct | same basis as the row above for this screen or item |
| `items[0].feedback.correct` | Default. | correct | same basis as the row above for this screen or item |
| `items[0].feedback.generic` | Not quite right. Answer both questions on the loan's path. | correct | same basis as the row above for this screen or item |
| `items[0].explain.text` | Leverage 2.6 takes the *leverage ≤ 3* branch. Cover 1.4 is at most 1.5, so the loan lands besi… | correct | same basis as the row above for this screen or item |
| `items[1].prose` | A node holds 6 defaults and 2 repaid loans. | correct | Gini 1 - 0.75^2 - 0.25^2 = 0.375; slips 0.25 and 0.625 (script key.review-1.i1; ESL eq. 9.17). |
| `items[1].question` | What is its Gini impurity? | correct | same basis as the row above for this screen or item |
| `items[1].widget.answer` | key = 0.375 | correct | same basis as the row above for this screen or item |
| `items[1].widget.accept` | 0.375: $1 - 0.75^2 - 0.25^2$. | correct | same basis as the row above for this screen or item |
| `items[1].widget.wrong[0]` | slip err = 0.25 | correct | same basis as the row above for this screen or item |
| `items[1].widget.wrong[1]` | slip sumsq = 0.625 | correct | same basis as the row above for this screen or item |
| `items[1].feedback.correct` | 0.375. | correct | same basis as the row above for this screen or item |
| `items[1].feedback.generic` | Not quite right. Square both shares, add them and subtract from 1. | correct | same basis as the row above for this screen or item |
| `items[1].feedback.byKey.err` | 0.25 is the error rate. Gini squares the shares. | correct | same basis as the row above for this screen or item |
| `items[1].feedback.byKey.sumsq` | 0.625 is the sum of the squares. Gini is 1 minus it. | correct | same basis as the row above for this screen or item |
| `items[1].explain.text` | Shares 0.75 and 0.25: $1 - 0.5625 - 0.0625 = 0.375$. | correct | same basis as the row above for this screen or item |
| `items[2].prose` | A node of 20 loans, 10 D and 10 R. Split X gives (5 D, 5 R) and (5 D, 5 R). Split Y gives (9 D… | correct | Y: 0.6 x 0.375 + 0.4 x 0.21875 = 0.3125, gain 0.1875; X gain 0 (script review-1.i2). |
| `items[2].question` | Which split does a tree choose, and what is its Gini gain? | correct | same basis as the row above for this screen or item |
| `items[2].widget.options[0].text` | Y, with gain 0.1875 | correct | same basis as the row above for this screen or item |
| `items[2].widget.options[1].text` | X, because its sides are equal in size | correct | same basis as the row above for this screen or item |
| `items[2].widget.options[1].why` | You chose by balance. X's sides are as mixed as the parent, so it gains nothing. | correct | same basis as the row above for this screen or item |
| `items[2].widget.options[2].text` | Y, with gain 0.3125 | correct | same basis as the row above for this screen or item |
| `items[2].widget.options[2].why` | 0.3125 is Y's weighted child Gini. The gain is $0.5 - 0.3125$. | correct | same basis as the row above for this screen or item |
| `items[2].widget.options[3].text` | Either: both send 10 loans each way | correct | same basis as the row above for this screen or item |
| `items[2].widget.options[3].why` | Y sends 12 and 8, and both of its sides are purer. | correct | same basis as the row above for this screen or item |
| `items[2].feedback.correct` | Y: weighted Gini 0.3125, gain 0.1875. | correct | same basis as the row above for this screen or item |
| `items[2].feedback.generic` | Not quite right. Weight each side's Gini by its share of the 20 loans. | correct | same basis as the row above for this screen or item |
| `items[2].explain.text` | Y: left $1 - 0.5625 - 0.0625 = 0.375$ on 12 loans, right $1 - 0.0156 - 0.7656 = 0.219$ on 8. W… | wrong | As printed, 0.6 x 0.375 + 0.4 x 0.219 = 0.3126, not 0.3125; the result needs the unrounded 0.21875 (script print.review-1.i2). Finding 20. |
| `items[3].prose` | A regression tree's leaf holds five days with next-day vol 14%, 15%, 18%, 15% and 23%. | correct | Leaf forecast is the mean, 85/5 = 17; median 15 (ESL eq. 9.11). |
| `items[3].question` | What does the leaf forecast? | correct | same basis as the row above for this screen or item |
| `items[3].widget.answer` | key = 0.17 | correct | same basis as the row above for this screen or item |
| `items[3].widget.accept` | 17: the mean of the five days. | correct | same basis as the row above for this screen or item |
| `items[3].widget.wrong[0]` | slip median = 0.15 | correct | same basis as the row above for this screen or item |
| `items[3].feedback.correct` | 17%, the mean. | correct | same basis as the row above for this screen or item |
| `items[3].feedback.generic` | Not quite right. A leaf forecasts the mean of its training targets. | correct | same basis as the row above for this screen or item |
| `items[3].feedback.byKey.median` | 15 is the median. The mean, 17, minimises squared error. | correct | same basis as the row above for this screen or item |
| `items[3].explain.text` | $(14 + 15 + 18 + 15 + 23)/5 = 17$. | correct | same basis as the row above for this screen or item |
| `items[4].prose` | A tree with `min_samples_leaf=25` is fitted to 200 training loans. | correct | 200 / 25 = 8 leaves at most (pigeonhole; sklearn min_samples_leaf). |
| `items[4].question` | What is the largest number of leaves it can have? | correct | same basis as the row above for this screen or item |
| `items[4].widget.answer` | key = 8 | correct | same basis as the row above for this screen or item |
| `items[4].widget.accept` | 8: $200 / 25$. | correct | same basis as the row above for this screen or item |
| `items[4].widget.wrong[0]` | slip twentyfive = 25 | correct | same basis as the row above for this screen or item |
| `items[4].feedback.correct` | 8. | correct | same basis as the row above for this screen or item |
| `items[4].feedback.generic` | Not quite right. Every loan sits in one leaf, and each leaf holds at least 25. | correct | same basis as the row above for this screen or item |
| `items[4].feedback.byKey.twentyfive` | 25 is the floor per leaf. Divide the 200 loans by it. | correct | same basis as the row above for this screen or item |
| `items[4].explain.text` | Eight leaves of 25 use all 200 loans, so no tree can have more. | correct | same basis as the row above for this screen or item |
| `items[5].prose` | An analyst splits 500 loans into 300 train and 200 test. She tries ten values of `ccp_alpha`, … | correct | Hyperparameters are chosen on training data by cross-validation; the test set is scored once (ESL 7.2, 7.10.2). Training accuracy is weakly highest with no pruning. |
| `items[5].question` | What should she have done? | correct | same basis as the row above for this screen or item |
| `items[5].widget.options[0].text` | Choose `ccp_alpha` by cross-validation on the 300 training loans, then score the test set once | correct | same basis as the row above for this screen or item |
| `items[5].widget.options[1].text` | Nothing: the trees were fitted on the training loans only | correct | same basis as the row above for this screen or item |
| `items[5].widget.options[1].why` | The test set still chose the winner among ten trees, so its score is flattered. | correct | same basis as the row above for this screen or item |
| `items[5].widget.options[2].text` | Try more alphas on the test set to be sure | correct | same basis as the row above for this screen or item |
| `items[5].widget.options[2].why` | More tries on the test set make the winner's score more optimistic, not less. | correct | same basis as the row above for this screen or item |
| `items[5].widget.options[3].text` | Pick the alpha with the best training accuracy | correct | same basis as the row above for this screen or item |
| `items[5].widget.options[3].why` | Training accuracy always prefers the least pruning, alpha 0. | correct | same basis as the row above for this screen or item |
| `items[5].feedback.correct` | Tune on the training rows; test once. | correct | same basis as the row above for this screen or item |
| `items[5].feedback.generic` | Not quite right. Which rows may help choose a setting? | correct | same basis as the row above for this screen or item |
| `items[5].explain.text` | Picking the best of ten test scores leaks the test set into the choice. Cross-validate on the … | correct | same basis as the row above for this screen or item |
| `items[6].prose` | A regression tree forecasts a stock's realised vol from yesterday's vol. It was trained on day… | correct | Above the last threshold every input falls in the last leaf: 31 (ESL 9.2.1, piecewise-constant fit). |
| `items[6].question` | What does it forecast when yesterday's vol is 70%? | correct | same basis as the row above for this screen or item |
| `items[6].widget.answer` | key = 0.31 | correct | same basis as the row above for this screen or item |
| `items[6].widget.accept` | 31: every value above 29 falls in the last leaf. | correct | same basis as the row above for this screen or item |
| `items[6].widget.wrong[0]` | slip seventy = 0.7 | correct | same basis as the row above for this screen or item |
| `items[6].feedback.correct` | 31%: flat beyond the data. | correct | same basis as the row above for this screen or item |
| `items[6].feedback.generic` | Not quite right. Which leaf does 70% fall into? | correct | same basis as the row above for this screen or item |
| `items[6].feedback.byKey.seventy` | A tree cannot forecast past its leaf means. 70% lands in the last leaf, which says 31%. | correct | same basis as the row above for this screen or item |
| `items[6].explain.text` | Every question compares yesterday's vol with a threshold below 35%, so 70% answers like 36% wo… | correct | same basis as the row above for this screen or item |
| `items[7].prose` | A node holds four days with targets 2, 4, 10 and 12. A split puts {2, 4} left and {10, 12} rig… | correct | Parent SSE 68 around 7; children 2 + 2; drop 64 (script key.review-1.i7). |
| `items[7].question` | By how much does the split lower the total squared error? | correct | same basis as the row above for this screen or item |
| `items[7].widget.answer` | key = 64 | correct | same basis as the row above for this screen or item |
| `items[7].widget.accept` | 64: parent 68, children 2 + 2. | correct | same basis as the row above for this screen or item |
| `items[7].widget.wrong[0]` | slip parent = 68 | correct | same basis as the row above for this screen or item |
| `items[7].widget.wrong[1]` | slip child = 4 | correct | same basis as the row above for this screen or item |
| `items[7].feedback.correct` | 64, from 68 down to 4. | correct | same basis as the row above for this screen or item |
| `items[7].feedback.generic` | Not quite right. Compute the parent's squared error around 7, then each side's around its own … | correct | same basis as the row above for this screen or item |
| `items[7].feedback.byKey.parent` | 68 is the parent's squared error. Subtract the children's 2 + 2. | correct | same basis as the row above for this screen or item |
| `items[7].feedback.byKey.child` | 4 is what is left after the split. The drop is 68 − 4. | correct | same basis as the row above for this screen or item |
| `items[7].explain.text` | Parent mean 7: $25 + 9 + 9 + 25 = 68$. Left mean 3 and right mean 11 each leave $1 + 1 = 2$. T… | correct | same basis as the row above for this screen or item |
| `items[8].prose` | A branch with 4 leaves has total weighted impurity 0.020. Collapsed to one leaf, its impurity … | correct | Effective alpha (R(t) - R(T_t)) / (/T_t/ - 1) = 0.030 / 3 = 0.01 (Breiman et al. 1984 ch. 3; sklearn user guide 1.10.8). |
| `items[8].question` | At what `ccp_alpha` does pruning the branch break even? | correct | same basis as the row above for this screen or item |
| `items[8].widget.answer` | key = 0.01 | correct | same basis as the row above for this screen or item |
| `items[8].widget.accept` | 0.01: $(0.050 - 0.020) / (4 - 1)$. | correct | same basis as the row above for this screen or item |
| `items[8].widget.wrong[0]` | slip nodiv = 0.03 | correct | same basis as the row above for this screen or item |
| `items[8].widget.wrong[1]` | slip four = 0.0075 | correct | same basis as the row above for this screen or item |
| `items[8].feedback.correct` | 0.01. | correct | same basis as the row above for this screen or item |
| `items[8].feedback.generic` | Not quite right. Divide the extra impurity by the number of leaves the cut removes. | correct | same basis as the row above for this screen or item |
| `items[8].feedback.byKey.nodiv` | 0.03 is the extra impurity. The cut removes 3 leaves, so divide by 3. | correct | same basis as the row above for this screen or item |
| `items[8].feedback.byKey.four` | Four leaves become one, so the cut removes 3 leaves, not 4. | correct | same basis as the row above for this screen or item |
| `items[8].explain.text` | Cutting removes 3 leaves and adds 0.030 of impurity: $\alpha = 0.030 / 3 = 0.01$. Above that, … | correct | same basis as the row above for this screen or item |
| `items[9].prose` | You refit an unlimited tree on two bootstrap samples of the same 300 loans. The first tree's r… | correct | Instability of deep trees under resampling (ESL 9.2.4; Breiman 1996); simulated in script l3.bootstrap_roots. |
| `items[9].question` | What is the best reading? | correct | same basis as the row above for this screen or item |
| `items[9].widget.options[0].text` | A deep tree has high variance: small changes in the rows change its questions | correct | same basis as the row above for this screen or item |
| `items[9].widget.options[1].text` | One of the fits is wrong: the data are the same | correct | same basis as the row above for this screen or item |
| `items[9].widget.options[1].why` | The samples differ in which rows they repeat or leave out. A deep tree magnifies such differen… | correct | same basis as the row above for this screen or item |
| `items[9].widget.options[2].text` | The tree has high bias, so it cannot settle on a feature | correct | same basis as the row above for this screen or item |
| `items[9].widget.options[2].why` | Its bias is low: it fits every training row. The instability is variance. | correct | same basis as the row above for this screen or item |
| `items[9].feedback.correct` | High variance. | correct | same basis as the row above for this screen or item |
| `items[9].feedback.generic` | Not quite right. What changed between the two fits, and how much did the tree change? | correct | same basis as the row above for this screen or item |
| `items[9].explain.text` | Each bootstrap sample repeats some loans and drops others. A deep tree's questions follow thos… | correct | same basis as the row above for this screen or item |

## homework-1.json

| JSON path | Claim | Verdict | Basis |
|---|---|---|---|
| `items[0].prose` | A node of 16 loans holds 8 defaults and 8 repaid. A split sends (6 D, 2 R) left and (2 D, 6 R)… | correct | H(0.75) = 0.8113; gain 1 - 0.8113 = 0.1887 bits; Gini gain 0.125 (script key.homework-1.i0). |
| `items[0].question` | What is the information gain of the split, in bits? | correct | same basis as the row above for this screen or item |
| `items[0].widget.answer` | key = 0.1887 | correct | same basis as the row above for this screen or item |
| `items[0].widget.accept` | 0.189 ± 0.002: $1 - H(0.75)$, with $H(0.75) = 0.811$. | correct | same basis as the row above for this screen or item |
| `items[0].widget.wrong[0]` | slip child = 0.8113 | correct | same basis as the row above for this screen or item |
| `items[0].widget.wrong[1]` | slip gini = 0.125 | correct | same basis as the row above for this screen or item |
| `items[0].feedback.correct` | 0.189 bits. | correct | same basis as the row above for this screen or item |
| `items[0].feedback.generic` | Not quite right. Each side has entropy $H(0.75)$; weight them by one half each and subtract fr… | correct | same basis as the row above for this screen or item |
| `items[0].feedback.byKey.child` | 0.811 is the weighted entropy left after the split. The gain is $1 - 0.811$. | correct | same basis as the row above for this screen or item |
| `items[0].feedback.byKey.gini` | 0.125 is the Gini gain. The question asks for entropy. | correct | same basis as the row above for this screen or item |
| `items[0].explain.text` | $H(0.75) = -0.75\log_2 0.75 - 0.25\log_2 0.25 = 0.311 + 0.5 = 0.811$. Both sides weigh one hal… | correct | same basis as the row above for this screen or item |
| `items[1].prose` | You will tune a credit tree by cost-complexity pruning, as scikit-learn does it, and report on… | correct | Minimal cost-complexity pruning order: grow, effective alphas, weakest-link cuts (cost_complexity_pruning_path), CV on training rows, refit and test once (Breiman et al. 1984 ch. 3; sklearn user guide 1.10.8; ESL 7.10). |
| `items[1].question` | Put the steps in order. | correct | same basis as the row above for this screen or item |
| `items[1].widget.lines[0].text` | Grow the full tree on the training rows. | correct | same basis as the row above for this screen or item |
| `items[1].widget.lines[1].text` | For every internal node, compute its break-even $\alpha = (R(t) - R(T_t)) / (/T_t/ - 1)$. | correct | same basis as the row above for this screen or item |
| `items[1].widget.lines[2].text` | Cut the weakest branch, the smallest $\alpha$, and repeat until only the root is left: this is… | correct | same basis as the row above for this screen or item |
| `items[1].widget.lines[3].text` | Score each $\alpha$ on the path by cross-validation on the training rows. | correct | same basis as the row above for this screen or item |
| `items[1].widget.lines[4].text` | Refit with the best `ccp_alpha` on all training rows and score the test set once. | correct | same basis as the row above for this screen or item |
| `items[1].widget.answer` | key = ["grow", "alpha", "cut", "cv", "refit"] | correct | same basis as the row above for this screen or item |
| `items[1].feedback.correct` | Grow, rank the branches, prune in sequence, choose by CV, test once. | correct | same basis as the row above for this screen or item |
| `items[1].feedback.generic` | Not quite right. The test set appears exactly once, at the end. | correct | same basis as the row above for this screen or item |
| `items[1].feedback.byKey.cv` | Cross-validation needs the list of candidate alphas, which comes from the pruning path. | correct | same basis as the row above for this screen or item |
| `items[1].feedback.byKey.refit` | The test set is touched only after $\alpha$ is chosen. | correct | same basis as the row above for this screen or item |
| `items[1].explain.text` | Pruning needs the full tree first, and the break-even alphas order the cuts. CV on the trainin… | correct | same basis as the row above for this screen or item |
| `items[2].prose` | Six days, $x = 1$ to $6$, have targets 3, 5, 4, 12, 14 and 13. A regression tree tries every m… | correct | Parent SSE 125.5; split at 3.5 leaves 2 + 2; drop 121.5 is the largest over the five midpoints (script key.homework-1.i2). |
| `items[2].question` | What is the largest drop in squared error any single split achieves? | correct | same basis as the row above for this screen or item |
| `items[2].widget.answer` | key = 121.5 | correct | same basis as the row above for this screen or item |
| `items[2].widget.accept` | 121.5: split at 3.5; parent 125.5, children 2 + 2. | correct | same basis as the row above for this screen or item |
| `items[2].widget.wrong[0]` | slip parent = 125.5 | correct | same basis as the row above for this screen or item |
| `items[2].widget.wrong[1]` | slip left = 4 | correct | same basis as the row above for this screen or item |
| `items[2].feedback.correct` | 121.5, at $x = 3.5$. | correct | same basis as the row above for this screen or item |
| `items[2].feedback.generic` | Not quite right. Find the parent's squared error around 8.5, then try the split between the lo… | correct | same basis as the row above for this screen or item |
| `items[2].feedback.byKey.parent` | 125.5 is the parent's squared error. Subtract what the two sides leave. | correct | same basis as the row above for this screen or item |
| `items[2].feedback.byKey.left` | 4 is what the best split leaves. The drop is $125.5 - 4$. | correct | same basis as the row above for this screen or item |
| `items[2].explain.text` | Parent mean 8.5: squared error $125.5$. Splitting at 3.5 gives means 4 and 13, each side leavi… | correct | same basis as the row above for this screen or item |
| `items[3].prose` | A credit tree splits on leverage. You replace leverage by $\ln(\text{leverage})$ and refit wit… | correct | A strictly increasing transform keeps the order of the rows, so the same partitions are available with the same gains (ESL 10.7); training rows keep their leaves (script hw1.i3_training_rows). |
| `items[3].question` | What happens? | correct | same basis as the row above for this screen or item |
| `items[3].widget.options[0].text` | The same rows fall in every leaf. Each leverage threshold becomes the log of a value between t… | correct | same basis as the row above for this screen or item |
| `items[3].widget.options[1].text` | Different splits: the log compresses high leverage, so it matters less | correct | same basis as the row above for this screen or item |
| `items[3].widget.options[1].why` | A split only uses the order of the values. The log keeps the order, so the same loans fall on … | correct | same basis as the row above for this screen or item |
| `items[3].widget.options[2].text` | The tree must be refitted with standardised features | correct | same basis as the row above for this screen or item |
| `items[3].widget.options[2].why` | Trees need no scaling; any order-keeping transform leaves the partitions unchanged. | correct | same basis as the row above for this screen or item |
| `items[3].feedback.correct` | Order-keeping transforms do not change a tree. | correct | same basis as the row above for this screen or item |
| `items[3].feedback.generic` | Not quite right. Does the log change which loans sit above or below a threshold? | correct | same basis as the row above for this screen or item |
| `items[3].explain.text` | The log is increasing, so it keeps the loans' order. The same partitions are available with th… | imprecise | True for the training rows. A new loan between the two loans beside a threshold can switch sides: 3.0 becomes exp((ln 2.8 + ln 3.2)/2) = 2.993 (script hw1.i3_every_prediction). Finding 11. |
| `items[4].prose` | Build a depth-2 classification tree from scratch with Gini gain and thresholds at exact midpoi… | correct | CART growth with Gini and midpoints; expected rules and predictions reproduced natively against the solution (script code.native_solutions). sklearn predicts the lower class label on a tied leaf (argmax). |
| `items[4].question` | Complete `best_split`, `grow` and `predict_one`. | correct | same basis as the row above for this screen or item |
| `items[4].widget.how` | Check runs 7 hidden tests: the rules and predictions on the 12 loans and on 40 seeded loans. O… | correct | same basis as the row above for this screen or item |
| `items[4].widget.solution` | solution code: return rules, [predict_one(rules, list(r)) for r in X_query] | correct | same basis as the row above for this screen or item |
| `items[4].widget.tests[0]` | 7 hidden tests, expected values | correct | same basis as the row above for this screen or item |
| `items[4].feedback.correct` | Your tree matches scikit-learn's on every book. | correct | same basis as the row above for this screen or item |
| `items[4].feedback.generic` | Some tests failed. Check the strict `>` for ties, the stopping rules, and that rows exactly at… | correct | same basis as the row above for this screen or item |
| `items[4].feedback.byKey.test-7` | A pure node must be a leaf at once: `{"leaf": 1}`, with no search for a split. | correct | same basis as the row above for this screen or item |
| `items[4].explain.text` | The 12-loan rules are leverage at 3.0, then cover at 1.5 and 4.0, as you grew them in lesson 1… | correct | same basis as the row above for this screen or item |
| `items[5].prose` | Write the whole honest procedure for a time-ordered data set. Train on the first `n_train` row… | correct | Walk-forward CV on the training rows, refit, one test score (validation course; ESL 7.10). Expected pairs reproduced natively; always-down rate on make_updays(3) test rows 0.52 (script hw1.i5_base). |
| `items[5].question` | Complete `honest_tree_accuracy`. | correct | same basis as the row above for this screen or item |
| `items[5].widget.how` | Check runs 3 hidden tests: two books of up-days from `make_updays(seed)` and the loan book of … | correct | same basis as the row above for this screen or item |
| `items[5].widget.solution` | solution code: return best, round(float(final.score(X_test, y_test)), 4) | correct | same basis as the row above for this screen or item |
| `items[5].widget.tests[0]` | 3 hidden tests, expected values | misleading | The three hidden tests cannot tell the honest procedure from depth tuned on the test rows: that program passes all three under the page grader (grade-all --code, mutant) and natively (script mut.hw1.i5). Finding 3. |
| `items[5].feedback.correct` | The honest number for the up-day model is close to a coin flip, as it should be for daily dire… | correct | Walk-forward CV on the training rows, refit, one test score (validation course; ESL 7.10). Expected pairs reproduced natively; always-down rate on make_updays(3) test rows 0.52 (script hw1.i5_base). |
| `items[5].feedback.generic` | Some tests failed. Slice by time, cross-validate on the training rows only, and refit before s… | correct | same basis as the row above for this screen or item |
| `items[5].explain.text` | On `make_updays(3)` walk-forward CV picks depth 1 and scores 57% on 100 days, within noise of … | correct | same basis as the row above for this screen or item |
| `items[6].prompt` | A risk committee reviews a new credit model, fitted on 4,000 past loans. It is a depth-3 decis… | correct | Trees against logistic regression: interpretability, interactions, instability, no extrapolation, coarse probabilities (ESL 9.2.4; ISLR 8.1.4); logistic model as a smooth linear log-odds (ESL 4.4). |
| `items[6].model` | **Recommendation.** Adopt the depth-3 tree as the decision screen only after it passes the sam… | imprecise | "grown greedily, so it is not the best depth-3 tree": greedy need not be best, but it can be (the 12-loan depth-2 tree has no training error; script hw1.i6_greedy). Finding 13. |
| `items[6].rubric[0].text` | Describes both models correctly: a tree as a few threshold rules predicting leaf rates. Logist… | correct | Trees against logistic regression: interpretability, interactions, instability, no extrapolation, coarse probabilities (ESL 9.2.4; ISLR 8.1.4); logistic model as a smooth linear log-odds (ESL 4.4). |
| `items[6].rubric[1].text` | Gives the tree's real strengths: readable rules a committee can check, and no scaling needed. … | correct | same basis as the row above for this screen or item |
| `items[6].rubric[2].text` | Gives the tree's weaknesses: coarse probabilities and cliff edges at thresholds, instability u… | correct | same basis as the row above for this screen or item |
| `items[6].rubric[3].text` | Gives logistic regression's strengths and weaknesses fairly: smooth, stable, often well calibr… | correct | same basis as the row above for this screen or item |
| `items[6].rubric[4].text` | Names concrete checks: out-of-time validation of both models, calibration by leaf or band, and… | correct | same basis as the row above for this screen or item |

## problems-1.json

| JSON path | Claim | Verdict | Basis |
|---|---|---|---|
| `items[0].prose` | An exchange's surveillance team reviewed 60 alerts on large orders: 18 were spoofing and 42 we… | correct | Minority counts 8 + 4 = 12; root Gini 0.42; weighted 0.2890; gain 0.131; depth-2 errors 1 + 2 + 4 = 7; every slip recomputed (script key.problems-1.i0p0 to i0p4). |
| `items[0].parts[0].question` | Each side predicts its majority. How many of the 60 alerts does this one question get wrong? | correct | same basis as the row above for this screen or item |
| `items[0].parts[0].widget.answer` | key = 12 | correct | same basis as the row above for this screen or item |
| `items[0].parts[0].widget.wrong[0]` | slip parent = 18 | correct | same basis as the row above for this screen or item |
| `items[0].parts[0].widget.wrong[1]` | slip majority = 48 | correct | same basis as the row above for this screen or item |
| `items[0].parts[0].widget.wrong[2]` | slip one-side = 8 | correct | same basis as the row above for this screen or item |
| `items[0].parts[0].feedback.correct` | The yes side predicts spoofing and misses its 8 genuine alerts; the no side predicts genuine a… | correct | same basis as the row above for this screen or item |
| `items[0].parts[0].feedback.generic` | Not quite right. On each side, count the alerts outside the majority, then add. | correct | same basis as the row above for this screen or item |
| `items[0].parts[0].feedback.byKey.parent` | 18 is what the root alone gets wrong, calling every alert genuine. Count the minority on each … | correct | same basis as the row above for this screen or item |
| `items[0].parts[0].feedback.byKey.majority` | You counted the majorities, the alerts each side gets right. The mistakes are the minorities: … | correct | same basis as the row above for this screen or item |
| `items[0].parts[0].feedback.byKey.one-side` | 8 is the yes side's mistakes only. The no side also misses its 4 spoofs. | correct | same basis as the row above for this screen or item |
| `items[0].parts[0].explain.text` | Yes side: 14 spoofing against 8 genuine, so it says spoofing and gets 8 wrong. No side: 34 gen… | correct | same basis as the row above for this screen or item |
| `items[0].parts[1].question` | What is the Gini impurity of the root, all 60 alerts? Give an exact decimal. | correct | same basis as the row above for this screen or item |
| `items[0].parts[1].widget.answer` | key = 0.42 | correct | same basis as the row above for this screen or item |
| `items[0].parts[1].widget.wrong[0]` | slip error-rate = 0.3 | correct | same basis as the row above for this screen or item |
| `items[0].parts[1].widget.wrong[1]` | slip sum-squares = 0.58 | correct | same basis as the row above for this screen or item |
| `items[0].parts[1].widget.wrong[2]` | slip no-two = 0.21 | correct | same basis as the row above for this screen or item |
| `items[0].parts[1].feedback.correct` | The shares are 0.3 and 0.7, so $G = 1 - 0.09 - 0.49 = 0.42$. | correct | same basis as the row above for this screen or item |
| `items[0].parts[1].feedback.generic` | Not quite right. Find the two shares, square each, and subtract both squares from 1. | correct | same basis as the row above for this screen or item |
| `items[0].parts[1].feedback.byKey.error-rate` | 0.3 is the spoofing share, the root's error rate. Gini squares the shares: $1 - 0.3^2 - 0.7^2$. | correct | same basis as the row above for this screen or item |
| `items[0].parts[1].feedback.byKey.sum-squares` | 0.58 is $0.3^2 + 0.7^2$. Gini is 1 minus that sum. | correct | same basis as the row above for this screen or item |
| `items[0].parts[1].feedback.byKey.no-two` | 0.21 is $0.3 \times 0.7$. With two classes Gini is twice that, $2 \times 0.3 \times 0.7$. | correct | same basis as the row above for this screen or item |
| `items[0].parts[1].explain.text` | 18 of 60 is 0.3 and 42 of 60 is 0.7. $G = 1 - 0.3^2 - 0.7^2 = 0.42$. | correct | same basis as the row above for this screen or item |
| `items[0].parts[2].question` | What is the weighted Gini of the two sides? Weight each side's Gini by its share of the 60 ale… | correct | same basis as the row above for this screen or item |
| `items[0].parts[2].widget.answer` | key = 0.289 | correct | same basis as the row above for this screen or item |
| `items[0].parts[2].widget.wrong[0]` | slip unweighted = 0.326 | correct | same basis as the row above for this screen or item |
| `items[0].parts[2].widget.wrong[1]` | slip yes-only = 0.463 | correct | same basis as the row above for this screen or item |
| `items[0].parts[2].widget.wrong[2]` | slip gain = 0.131 | correct | same basis as the row above for this screen or item |
| `items[0].parts[2].feedback.correct` | Yes side $G = 0.463$ on 22 alerts, no side $G = 0.188$ on 38: $\tfrac{22}{60} \times 0.463 + \… | correct | same basis as the row above for this screen or item |
| `items[0].parts[2].feedback.generic` | Not quite right. Find each side's Gini, weight it by its share of the 60 alerts, and add. | correct | same basis as the row above for this screen or item |
| `items[0].parts[2].feedback.byKey.unweighted` | You averaged the two sides equally. The no side holds 38 of the 60 alerts, so it weighs more. | correct | same basis as the row above for this screen or item |
| `items[0].parts[2].feedback.byKey.yes-only` | 0.463 is the yes side's Gini alone. Add the no side, and weight each by its share of the alert… | correct | same basis as the row above for this screen or item |
| `items[0].parts[2].feedback.byKey.gain` | That is the gain, the drop from 0.42. The question asks for the impurity left after the split. | correct | same basis as the row above for this screen or item |
| `items[0].parts[2].explain.text` | Yes: $1 - (\tfrac{14}{22})^2 - (\tfrac{8}{22})^2 = 0.463$. No: $1 - (\tfrac{4}{38})^2 - (\tfra… | correct | same basis as the row above for this screen or item |
| `items[0].parts[3].question` | Use the root's 0.42 and the sides' 0.289 from parts 2 and 3. What is the Gini gain of the ques… | correct | same basis as the row above for this screen or item |
| `items[0].parts[3].widget.answer` | key = 0.131 | correct | same basis as the row above for this screen or item |
| `items[0].parts[3].widget.wrong[0]` | slip child = 0.289 | correct | same basis as the row above for this screen or item |
| `items[0].parts[3].widget.wrong[1]` | slip carried = 0.094 | correct | same basis as the row above for this screen or item |
| `items[0].parts[3].widget.wrong[2]` | slip mistakes = 0.1 | correct | same basis as the row above for this screen or item |
| `items[0].parts[3].feedback.correct` | $0.42 - 0.289 = 0.131$. | correct | same basis as the row above for this screen or item |
| `items[0].parts[3].feedback.generic` | Not quite right. The gain is the root's impurity minus the weighted impurity of the sides. | correct | same basis as the row above for this screen or item |
| `items[0].parts[3].feedback.byKey.child` | 0.289 is what the split leaves. Take it from the root's 0.42. | correct | same basis as the row above for this screen or item |
| `items[0].parts[3].feedback.byKey.carried` | You subtracted the unweighted average, 0.326. Weight the sides by 22 and 38 alerts first: 0.28… | correct | same basis as the row above for this screen or item |
| `items[0].parts[3].feedback.byKey.mistakes` | That is the fall in the error rate, from 18 to 12 mistakes in 60. The question asks for the Gi… | correct | same basis as the row above for this screen or item |
| `items[0].parts[3].explain.text` | Gain $= 0.42 - 0.289 = 0.131$. The mistakes fell by 6 of 60, a drop of 0.1 in the error rate. … | correct | same basis as the row above for this screen or item |
| `items[0].parts[4].question` | The yes side is split again by asking whether the order rested for under 2 seconds. One side g… | correct | same basis as the row above for this screen or item |
| `items[0].parts[4].widget.answer` | key = 7 | correct | same basis as the row above for this screen or item |
| `items[0].parts[4].widget.wrong[0]` | slip no-leaf = 3 | correct | same basis as the row above for this screen or item |
| `items[0].parts[4].widget.wrong[1]` | slip carried = 12 | correct | same basis as the row above for this screen or item |
| `items[0].parts[4].widget.wrong[2]` | slip spoof-only = 6 | correct | same basis as the row above for this screen or item |
| `items[0].parts[4].feedback.correct` | The new leaves miss 1 and 2 alerts, and the no leaf still misses 4: $1 + 2 + 4 = 7$. | correct | same basis as the row above for this screen or item |
| `items[0].parts[4].feedback.generic` | Not quite right. Count the minority in each of the three leaves, then add. | correct | same basis as the row above for this screen or item |
| `items[0].parts[4].feedback.byKey.no-leaf` | 3 counts only the two new leaves. The no side is still a leaf, and it still misses 4 spoofs. | correct | same basis as the row above for this screen or item |
| `items[0].parts[4].feedback.byKey.carried` | 12 is the one-question tree from part 1. The second question fixes some of the yes side's 8 mi… | correct | same basis as the row above for this screen or item |
| `items[0].parts[4].feedback.byKey.spoof-only` | You counted only the spoofs that slip through, 2 and 4. The leaf of 12 spoofs also flags 1 gen… | correct | same basis as the row above for this screen or item |
| `items[0].parts[4].explain.text` | Leaf 12 and 1 says spoofing and misses 1; leaf 2 and 7 says genuine and misses 2; the no leaf … | correct | same basis as the row above for this screen or item |
| `items[1].prose` | A funding desk forecasts a repo's cost above the base rate, in bp, from its term. Six past tra… | correct | Root SSE 160; drops 30, 48, 96, 60.75, 120; with min_samples_leaf = 2 the best allowed is 96; forecasts 20 and 14 (script key.problems-1.i1p0 to i1p4, problems-1.i1_drops). |
| `items[1].parts[0].question` | With no split, the tree forecasts one number for all six trades. What is the squared error of … | correct | same basis as the row above for this screen or item |
| `items[1].parts[0].widget.answer` | key = 160 | correct | same basis as the row above for this screen or item |
| `items[1].parts[0].widget.wrong[0]` | slip unsquared = 26 | correct | same basis as the row above for this screen or item |
| `items[1].parts[0].widget.wrong[1]` | slip mean-error = 26.67 | correct | same basis as the row above for this screen or item |
| `items[1].parts[0].widget.wrong[2]` | slip median = 184 | correct | same basis as the row above for this screen or item |
| `items[1].parts[0].feedback.correct` | The mean is 10 bp, and $25 + 9 + 16 + 9 + 1 + 100 = 160$. | correct | same basis as the row above for this screen or item |
| `items[1].parts[0].feedback.generic` | Not quite right. Forecast the mean of the six costs, then add the squared gaps. | correct | same basis as the row above for this screen or item |
| `items[1].parts[0].feedback.byKey.unsquared` | You added the gaps without squaring them: $5 + 3 + 4 + 3 + 1 + 10$. Square each gap first. | correct | same basis as the row above for this screen or item |
| `items[1].parts[0].feedback.byKey.mean-error` | You divided by 6, which is the mean squared error. The question asks for the sum. | correct | same basis as the row above for this screen or item |
| `items[1].parts[0].feedback.byKey.median` | You forecast the median, 8. A regression leaf forecasts the mean, 10, which leaves less square… | correct | same basis as the row above for this screen or item |
| `items[1].parts[0].explain.text` | The best single forecast is the mean, $60/6 = 10$ bp. The squared gaps are 25, 9, 16, 9, 1 and… | correct | same basis as the row above for this screen or item |
| `items[1].parts[1].question` | Using the root's 160 from part 1, which split removes the most squared error? Give that drop, … | correct | same basis as the row above for this screen or item |
| `items[1].parts[1].widget.answer` | key = 120 | correct | same basis as the row above for this screen or item |
| `items[1].parts[1].widget.wrong[0]` | slip left-over = 40 | correct | same basis as the row above for this screen or item |
| `items[1].parts[1].widget.wrong[1]` | slip even = 96 | correct | same basis as the row above for this screen or item |
| `items[1].parts[1].widget.wrong[2]` | slip first = 30 | correct | same basis as the row above for this screen or item |
| `items[1].parts[1].feedback.correct` | The split at 12 weeks puts the 15-week trade alone. The left five have mean 8 and leave 40, so… | correct | same basis as the row above for this screen or item |
| `items[1].parts[1].feedback.generic` | Not quite right. For each midpoint, add the two sides' squared errors around their own means, … | correct | same basis as the row above for this screen or item |
| `items[1].parts[1].feedback.byKey.left-over` | 40 is what the best split leaves. The drop is $160 - 40$. | correct | same basis as the row above for this screen or item |
| `items[1].parts[1].feedback.byKey.even` | 96 is the drop at 5 weeks, three trades each side. Splitting off the 20 bp trade at 12 weeks r… | correct | same basis as the row above for this screen or item |
| `items[1].parts[1].feedback.byKey.first` | 30 is the drop at 1.5 weeks, the first midpoint. Try them all: the one at 12 weeks removes 120. | correct | same basis as the row above for this screen or item |
| `items[1].parts[1].explain.text` | The drops at 1.5, 3, 5, 7.5 and 12 weeks are 30, 48, 96, 60.75 and 120. At 12 weeks the right … | correct | same basis as the row above for this screen or item |
| `items[1].parts[2].question` | Take the split at 12 weeks as a one-split tree. What does it forecast for a new 26-week repo, … | correct | same basis as the row above for this screen or item |
| `items[1].parts[2].widget.answer` | key = 20 | correct | same basis as the row above for this screen or item |
| `items[1].parts[2].widget.wrong[0]` | slip root = 10 | correct | same basis as the row above for this screen or item |
| `items[1].parts[2].widget.wrong[1]` | slip left = 8 | correct | same basis as the row above for this screen or item |
| `items[1].parts[2].widget.wrong[2]` | slip carried = 14 | correct | same basis as the row above for this screen or item |
| `items[1].parts[2].feedback.correct` | 26 weeks is above 12, so the repo lands in the right leaf. That leaf holds one trade, at 20 bp. | correct | same basis as the row above for this screen or item |
| `items[1].parts[2].feedback.generic` | Not quite right. Answer the one question for 26 weeks, then read that leaf's mean. | correct | same basis as the row above for this screen or item |
| `items[1].parts[2].feedback.byKey.root` | 10 is the forecast with no split. The tree first asks whether the term is above 12 weeks. | correct | same basis as the row above for this screen or item |
| `items[1].parts[2].feedback.byKey.left` | 8 is the left leaf, for terms up to 12 weeks. 26 weeks goes right. | correct | same basis as the row above for this screen or item |
| `items[1].parts[2].feedback.byKey.carried` | 14 is the right leaf of the split at 5 weeks. The best split is at 12 weeks, whose right leaf … | correct | same basis as the row above for this screen or item |
| `items[1].parts[2].explain.text` | Every term above 12 weeks lands in the right leaf, whose mean is 20 bp. The forecast is the sa… | correct | same basis as the row above for this screen or item |
| `items[1].parts[3].question` | The desk refits with `min_samples_leaf=2`. Which split does the tree now choose? Give its drop… | correct | same basis as the row above for this screen or item |
| `items[1].parts[3].widget.answer` | key = 96 | correct | same basis as the row above for this screen or item |
| `items[1].parts[3].widget.wrong[0]` | slip no-floor = 120 | correct | same basis as the row above for this screen or item |
| `items[1].parts[3].widget.wrong[1]` | slip left-over = 64 | correct | same basis as the row above for this screen or item |
| `items[1].parts[3].widget.wrong[2]` | slip next-door = 60.75 | correct | same basis as the row above for this screen or item |
| `items[1].parts[3].feedback.correct` | Each side needs 2 trades, so only 3, 5 and 7.5 weeks remain. At 5 weeks the sides leave 2 and … | correct | same basis as the row above for this screen or item |
| `items[1].parts[3].feedback.generic` | Not quite right. Keep only the splits with at least 2 trades on each side, and take the larges… | correct | same basis as the row above for this screen or item |
| `items[1].parts[3].feedback.byKey.no-floor` | 120 needs a leaf of one trade. With `min_samples_leaf=2` the split at 12 weeks is not allowed. | correct | same basis as the row above for this screen or item |
| `items[1].parts[3].feedback.byKey.left-over` | 64 is what the split at 5 weeks leaves. The drop is $160 - 64$. | correct | same basis as the row above for this screen or item |
| `items[1].parts[3].feedback.byKey.next-door` | 60.75 is the drop at 7.5 weeks. The split at 5 weeks removes more, 96. | correct | same basis as the row above for this screen or item |
| `items[1].parts[3].explain.text` | The allowed drops are 48 at 3 weeks, 96 at 5 and 60.75 at 7.5. At 5 weeks the left leaf, 5, 7 … | correct | same basis as the row above for this screen or item |
| `items[1].parts[4].question` | Use the split at 5 weeks from part 4. What does the floored tree forecast for the 26-week repo… | correct | same basis as the row above for this screen or item |
| `items[1].parts[4].widget.answer` | key = 14 | correct | same basis as the row above for this screen or item |
| `items[1].parts[4].widget.wrong[0]` | slip carried = 20 | correct | same basis as the row above for this screen or item |
| `items[1].parts[4].widget.wrong[1]` | slip left = 6 | correct | same basis as the row above for this screen or item |
| `items[1].parts[4].widget.wrong[2]` | slip root = 10 | correct | same basis as the row above for this screen or item |
| `items[1].parts[4].feedback.correct` | 26 weeks is above 5, so it lands in the leaf of 13, 9 and 20 bp. Their mean is 14. | correct | same basis as the row above for this screen or item |
| `items[1].parts[4].feedback.generic` | Not quite right. Answer the 5-week question for 26 weeks and read that leaf's mean. | correct | same basis as the row above for this screen or item |
| `items[1].parts[4].feedback.byKey.carried` | 20 is the unfloored tree, whose right leaf was one trade. With the floor the right leaf holds … | correct | same basis as the row above for this screen or item |
| `items[1].parts[4].feedback.byKey.left` | 6 is the left leaf, for terms up to 5 weeks. 26 weeks goes right. | correct | same basis as the row above for this screen or item |
| `items[1].parts[4].feedback.byKey.root` | 10 is the mean of all six. The floored tree still asks one question first. | correct | same basis as the row above for this screen or item |
| `items[1].parts[4].explain.text` | The right leaf averages 13, 9 and 20 to 14 bp. The floor stops a forecast resting on one trade… | correct | same basis as the row above for this screen or item |
| `items[2].prose` | A broker's tree predicts which of 400 clients close their account within a year. One internal … | correct | G = 4/9; R(t) = 27/400 x 4/9 = 0.03; inner effective alpha 0.009 - 0.006 = 0.003; then 0.03 - 0.009 = 0.021; at 0.016 only the inner cut is made (Breiman et al. 1984 ch. 3; script key.problems-1.i2p0 to i2p4). |
| `items[2].parts[0].question` | What is the Gini impurity of the node of 27 clients? Give your answer to 4 decimal places. | correct | same basis as the row above for this screen or item |
| `items[2].parts[0].widget.answer` | key = 0.4444 | correct | same basis as the row above for this screen or item |
| `items[2].parts[0].widget.wrong[0]` | slip error-rate = 0.3333 | correct | same basis as the row above for this screen or item |
| `items[2].parts[0].widget.wrong[1]` | slip sum-squares = 0.5556 | correct | same basis as the row above for this screen or item |
| `items[2].parts[0].widget.wrong[2]` | slip no-two = 0.2222 | correct | same basis as the row above for this screen or item |
| `items[2].parts[0].feedback.correct` | The shares are $\tfrac{2}{3}$ and $\tfrac{1}{3}$, so $G = 1 - \tfrac{4}{9} - \tfrac{1}{9} = \t… | correct | same basis as the row above for this screen or item |
| `items[2].parts[0].feedback.generic` | Not quite right. Square the two shares, add them, and subtract from 1. | correct | same basis as the row above for this screen or item |
| `items[2].parts[0].feedback.byKey.error-rate` | $\tfrac{1}{3}$ is the share who left, the node's error rate. Gini squares the shares. | correct | same basis as the row above for this screen or item |
| `items[2].parts[0].feedback.byKey.sum-squares` | 0.5556 is the sum of the squared shares. Gini is 1 minus it. | correct | same basis as the row above for this screen or item |
| `items[2].parts[0].feedback.byKey.no-two` | 0.2222 is $\tfrac{2}{3} \times \tfrac{1}{3}$. With two classes Gini is twice that. | correct | same basis as the row above for this screen or item |
| `items[2].parts[0].explain.text` | 18 of 27 stayed and 9 of 27 left. $G = 1 - (\tfrac{2}{3})^2 - (\tfrac{1}{3})^2 = \tfrac{4}{9} … | correct | same basis as the row above for this screen or item |
| `items[2].parts[1].question` | Pruning scores a node by its Gini times its share of all 400 clients, $R(t)$. Using $G = \tfra… | correct | same basis as the row above for this screen or item |
| `items[2].parts[1].widget.answer` | key = 0.03 | correct | same basis as the row above for this screen or item |
| `items[2].parts[1].widget.wrong[0]` | slip unweighted = 0.4444 | correct | same basis as the row above for this screen or item |
| `items[2].parts[1].widget.wrong[1]` | slip carried = 0.0225 | correct | same basis as the row above for this screen or item |
| `items[2].parts[1].widget.wrong[2]` | slip carried-squares = 0.0375 | correct | same basis as the row above for this screen or item |
| `items[2].parts[1].feedback.correct` | $\tfrac{27}{400} \times \tfrac{4}{9} = \tfrac{108}{3600} = 0.0300$. | correct | same basis as the row above for this screen or item |
| `items[2].parts[1].feedback.generic` | Not quite right. Multiply the node's Gini by 27 out of 400. | correct | same basis as the row above for this screen or item |
| `items[2].parts[1].feedback.byKey.unweighted` | 0.4444 is the Gini itself. $R(t)$ weights it by the node's share of the 400 clients. | correct | same basis as the row above for this screen or item |
| `items[2].parts[1].feedback.byKey.carried` | You weighted the error rate, $\tfrac{1}{3}$. Use the Gini, $\tfrac{4}{9}$. | correct | same basis as the row above for this screen or item |
| `items[2].parts[1].feedback.byKey.carried-squares` | You weighted the sum of the squared shares, $\tfrac{5}{9}$. Use the Gini, $1 - \tfrac{5}{9} = … | correct | same basis as the row above for this screen or item |
| `items[2].parts[1].explain.text` | The node holds $\tfrac{27}{400} = 0.0675$ of the clients. $R(t) = 0.0675 \times \tfrac{4}{9} =… | correct | same basis as the row above for this screen or item |
| `items[2].parts[2].question` | Look at the inner node of 20 clients, 18 stayed and 2 left. At what `ccp_alpha` does cutting i… | correct | same basis as the row above for this screen or item |
| `items[2].parts[2].widget.answer` | key = 0.003 | correct | same basis as the row above for this screen or item |
| `items[2].parts[2].widget.wrong[0]` | slip no-subtract = 0.009 | correct | same basis as the row above for this screen or item |
| `items[2].parts[2].widget.wrong[1]` | slip halved = 0.0015 | correct | same basis as the row above for this screen or item |
| `items[2].parts[2].widget.wrong[2]` | slip leaf-only = 0.006 | correct | same basis as the row above for this screen or item |
| `items[2].parts[2].feedback.correct` | As one leaf: $\tfrac{20}{400} \times 0.18 = 0.009$. Its two leaves: $\tfrac{5}{400} \times 0.4… | correct | same basis as the row above for this screen or item |
| `items[2].parts[2].feedback.generic` | Not quite right. Find $R$ for the node as one leaf and for its two leaves. Divide the differen… | correct | same basis as the row above for this screen or item |
| `items[2].parts[2].feedback.byKey.no-subtract` | 0.009 is $R$ for the node as one leaf. Subtract what its two leaves carry, 0.006. | correct | same basis as the row above for this screen or item |
| `items[2].parts[2].feedback.byKey.halved` | You divided by 2. Two leaves become one, so the cut removes 1 leaf. | correct | same basis as the row above for this screen or item |
| `items[2].parts[2].feedback.byKey.leaf-only` | 0.006 is what the two leaves carry. The break-even is the extra impurity of the cut, $0.009 - … | correct | same basis as the row above for this screen or item |
| `items[2].parts[2].explain.text` | The node of 18 and 2 has $G = 0.18$, so $R = 0.05 \times 0.18 = 0.009$. Its leaves carry $0.01… | correct | same basis as the row above for this screen or item |
| `items[2].parts[3].question` | Once that cut is made, the node of 27 has two leaves: the 7 who left, and the 20 with $R = 0.0… | correct | same basis as the row above for this screen or item |
| `items[2].parts[3].widget.answer` | key = 0.021 | correct | same basis as the row above for this screen or item |
| `items[2].parts[3].widget.wrong[0]` | slip three-leaves = 0.012 | correct | same basis as the row above for this screen or item |
| `items[2].parts[3].widget.wrong[1]` | slip no-subtract = 0.03 | correct | same basis as the row above for this screen or item |
| `items[2].parts[3].widget.wrong[2]` | slip halved = 0.0105 | correct | same basis as the row above for this screen or item |
| `items[2].parts[3].feedback.correct` | The leaves carry $0.009 + 0 = 0.009$ and the cut removes 1 leaf: $\alpha = 0.03 - 0.009 = 0.02… | correct | same basis as the row above for this screen or item |
| `items[2].parts[3].feedback.generic` | Not quite right. Subtract what the two leaves carry from 0.03, and divide by the one leaf the … | correct | same basis as the row above for this screen or item |
| `items[2].parts[3].feedback.byKey.three-leaves` | You scored the branch with all three of its first leaves, $(0.03 - 0.006)/2$. The inner node w… | correct | same basis as the row above for this screen or item |
| `items[2].parts[3].feedback.byKey.no-subtract` | 0.03 is $R(t)$ itself. Subtract what the two leaves carry, 0.009. | correct | same basis as the row above for this screen or item |
| `items[2].parts[3].feedback.byKey.halved` | You divided by 2. The node now has two leaves, so the cut removes 1. | correct | same basis as the row above for this screen or item |
| `items[2].parts[3].explain.text` | The 7 who left form a pure leaf, so the leaves carry 0.009 in all. Cutting the node adds $0.03… | correct | same basis as the row above for this screen or item |
| `items[2].parts[4].question` | The full tree has 11 leaves, and every other cut on its pruning path is above 0.024. Using 0.0… | correct | same basis as the row above for this screen or item |
| `items[2].parts[4].widget.answer` | key = 10 | correct | same basis as the row above for this screen or item |
| `items[2].parts[4].widget.wrong[0]` | slip carried = 9 | correct | same basis as the row above for this screen or item |
| `items[2].parts[4].widget.wrong[1]` | slip not-cut = 11 | correct | same basis as the row above for this screen or item |
| `items[2].parts[4].widget.wrong[2]` | slip three = 8 | correct | same basis as the row above for this screen or item |
| `items[2].parts[4].feedback.correct` | 0.003 is at most 0.016, so the inner node is cut and 1 leaf goes. 0.021 is above 0.016, so the… | correct | same basis as the row above for this screen or item |
| `items[2].parts[4].feedback.generic` | Not quite right. Make every cut whose break-even is at most 0.016, then count the leaves left. | correct | same basis as the row above for this screen or item |
| `items[2].parts[4].feedback.byKey.carried` | You made both cuts, as a break-even of 0.012 would. The node of 27 breaks even at 0.021, above… | correct | same basis as the row above for this screen or item |
| `items[2].parts[4].feedback.byKey.not-cut` | The inner node breaks even at 0.003, below 0.016, so it is pruned. | correct | same basis as the row above for this screen or item |
| `items[2].parts[4].feedback.byKey.three` | You took away all three of the branch's leaves. Only the inner node is cut, and it loses 1 lea… | correct | same basis as the row above for this screen or item |
| `items[2].parts[4].explain.text` | Pruning at 0.016 makes every cut on the path at or below 0.016: only the inner node's, at 0.00… | correct | same basis as the row above for this screen or item |
| `items[3].prose` | A desk labels ten mornings by whether the index rose after the open, using the opening gap in … | correct | Nine midpoints; Gini gains 0.2133 and 0.1633; information gain 0.4200 and 0.2564; a fully grown one-feature tree has one leaf per label run, 5 (sklearn fit in script key.problems-1.i3p4; Fayyad and Irani 1992 for cuts at class boundaries). |
| `items[3].parts[0].question` | How many candidate thresholds does the scan try on the gap? | correct | same basis as the row above for this screen or item |
| `items[3].parts[0].widget.answer` | key = 9 | correct | same basis as the row above for this screen or item |
| `items[3].parts[0].widget.wrong[0]` | slip per-day = 10 | correct | same basis as the row above for this screen or item |
| `items[3].parts[0].widget.wrong[1]` | slip boundaries = 4 | correct | same basis as the row above for this screen or item |
| `items[3].parts[0].feedback.correct` | Ten distinct values have 9 spaces between neighbours, so 9 midpoints. | correct | same basis as the row above for this screen or item |
| `items[3].parts[0].feedback.generic` | Not quite right. Sort the ten gaps and count the spaces between neighbours. | correct | same basis as the row above for this screen or item |
| `items[3].parts[0].feedback.byKey.per-day` | A threshold sits between two neighbouring values. Ten values in a row have 9 spaces between th… | correct | same basis as the row above for this screen or item |
| `items[3].parts[0].feedback.byKey.boundaries` | 4 counts only the places where the label changes. The scan tries every midpoint, 9 of them. | correct | same basis as the row above for this screen or item |
| `items[3].parts[0].explain.text` | Sorted, the gaps run $-1.4, -0.9, -0.6, -0.2, 0.3, 0.5, 0.9, 1.2, 1.7, 2.4$. A threshold goes … | correct | same basis as the row above for this screen or item |
| `items[3].parts[1].question` | The splits at 0.05 and at 0.7 both leave 2 mistakes. What is the Gini gain of the split at 0.0… | correct | same basis as the row above for this screen or item |
| `items[3].parts[1].widget.answer` | key = 0.213 | correct | same basis as the row above for this screen or item |
| `items[3].parts[1].widget.wrong[0]` | slip child = 0.267 | correct | same basis as the row above for this screen or item |
| `items[3].parts[1].widget.wrong[1]` | slip unweighted = 0.258 | correct | same basis as the row above for this screen or item |
| `items[3].parts[1].widget.wrong[2]` | slip other = 0.163 | correct | same basis as the row above for this screen or item |
| `items[3].parts[1].feedback.correct` | The root has $G = 0.48$. Left of 0.05: 4 down, pure. Right: 2 down and 4 up, $G = \tfrac{4}{9}… | correct | same basis as the row above for this screen or item |
| `items[3].parts[1].feedback.generic` | Not quite right. Find the root's Gini and each side's, weight the sides by 4 and 6 mornings, a… | correct | same basis as the row above for this screen or item |
| `items[3].parts[1].feedback.byKey.child` | 0.267 is the Gini of the two sides, weighted by size. The gain is what the split took off the … | correct | same basis as the row above for this screen or item |
| `items[3].parts[1].feedback.byKey.unweighted` | You gave both sides the same weight. The right side holds 6 of the 10 mornings. | correct | same basis as the row above for this screen or item |
| `items[3].parts[1].feedback.byKey.other` | 0.163 is the gain of the split at 0.7. This part asks for the split at 0.05. | correct | same basis as the row above for this screen or item |
| `items[3].parts[1].explain.text` | Root: 4 up of 10, $G = 1 - 0.16 - 0.36 = 0.48$. The left 4 mornings are pure; the right 6 have… | correct | same basis as the row above for this screen or item |
| `items[3].parts[2].question` | What is the Gini gain of the split at 0.7? Give your answer to 3 decimal places. | correct | same basis as the row above for this screen or item |
| `items[3].parts[2].widget.answer` | key = 0.163 | correct | same basis as the row above for this screen or item |
| `items[3].parts[2].widget.wrong[0]` | slip child = 0.317 | correct | same basis as the row above for this screen or item |
| `items[3].parts[2].widget.wrong[1]` | slip unweighted = 0.154 | correct | same basis as the row above for this screen or item |
| `items[3].parts[2].widget.wrong[2]` | slip carried = 0.213 | correct | same basis as the row above for this screen or item |
| `items[3].parts[2].feedback.correct` | Left of 0.7: 5 down and 1 up, $G = 0.278$. Right: 1 down and 3 up, $G = 0.375$. Gain $= 0.48 -… | correct | same basis as the row above for this screen or item |
| `items[3].parts[2].feedback.generic` | Not quite right. Weight the left side by 6 mornings and the right by 4, and subtract from 0.48. | correct | same basis as the row above for this screen or item |
| `items[3].parts[2].feedback.byKey.child` | 0.317 is the Gini of the two sides, weighted by size. Subtract it from 0.48. | correct | same basis as the row above for this screen or item |
| `items[3].parts[2].feedback.byKey.unweighted` | You gave both sides the same weight. Weight them by 6 and 4 mornings. | correct | same basis as the row above for this screen or item |
| `items[3].parts[2].feedback.byKey.carried` | 0.213 is the split at 0.05 from part 2. Score the split at 0.7 on its own sides. | correct | same basis as the row above for this screen or item |
| `items[3].parts[2].explain.text` | Left: $1 - (\tfrac{5}{6})^2 - (\tfrac{1}{6})^2 = 0.278$ on 6 mornings. Right: $1 - 0.0625 - 0.… | correct | same basis as the row above for this screen or item |
| `items[3].parts[3].question` | Using the gains 0.213 and 0.163 from parts 2 and 3, the tree keeps one of the two splits. What… | correct | same basis as the row above for this screen or item |
| `items[3].parts[3].widget.answer` | key = 0.42 | correct | same basis as the row above for this screen or item |
| `items[3].parts[3].widget.wrong[0]` | slip other = 0.256 | correct | same basis as the row above for this screen or item |
| `items[3].parts[3].widget.wrong[1]` | slip gini = 0.213 | correct | same basis as the row above for this screen or item |
| `items[3].parts[3].widget.wrong[2]` | slip child = 0.551 | correct | same basis as the row above for this screen or item |
| `items[3].parts[3].feedback.correct` | The tree keeps 0.05, the larger Gini gain. The root's entropy is 0.971 bits and the right side… | correct | same basis as the row above for this screen or item |
| `items[3].parts[3].feedback.generic` | Not quite right. Keep the split with the larger Gini gain, then subtract its weighted child en… | correct | same basis as the row above for this screen or item |
| `items[3].parts[3].feedback.byKey.other` | 0.256 is the information gain of the split at 0.7. The tree keeps the split with the larger Gi… | correct | same basis as the row above for this screen or item |
| `items[3].parts[3].feedback.byKey.gini` | 0.213 is the Gini gain. This part asks for the entropy version. | correct | same basis as the row above for this screen or item |
| `items[3].parts[3].feedback.byKey.child` | 0.551 is the entropy of the two sides, weighted by size. Take it from the root's 0.971. | correct | same basis as the row above for this screen or item |
| `items[3].parts[3].explain.text` | Root: $H(0.4) = -0.4\log_2 0.4 - 0.6\log_2 0.6 = 0.971$. The right 6 mornings have $H(\tfrac{1… | correct | same basis as the row above for this screen or item |
| `items[3].parts[4].question` | The desk grows the tree on the gap with no limit, until every leaf is pure. How many leaves do… | correct | same basis as the row above for this screen or item |
| `items[3].parts[4].widget.answer` | key = 5 | correct | same basis as the row above for this screen or item |
| `items[3].parts[4].widget.wrong[0]` | slip per-day = 10 | correct | same basis as the row above for this screen or item |
| `items[3].parts[4].widget.wrong[1]` | slip boundaries = 4 | correct | same basis as the row above for this screen or item |
| `items[3].parts[4].widget.wrong[2]` | slip depth = 8 | correct | same basis as the row above for this screen or item |
| `items[3].parts[4].feedback.correct` | In order of gap the labels run in 5 unbroken runs: 4 down, 1 up, 1 down, 3 up, 1 down. Each ru… | correct | same basis as the row above for this screen or item |
| `items[3].parts[4].feedback.generic` | Not quite right. Sort the mornings by gap and count the runs of one label. | correct | same basis as the row above for this screen or item |
| `items[3].parts[4].feedback.byKey.per-day` | A leaf holds every neighbouring morning with the same label, so a run of 4 downs is one leaf. | correct | same basis as the row above for this screen or item |
| `items[3].parts[4].feedback.byKey.boundaries` | 4 is the number of places where the label changes. The leaves sit between them, one more. | correct | same basis as the row above for this screen or item |
| `items[3].parts[4].feedback.byKey.depth` | 8 is $2^3$, a full tree of depth 3. This tree stops on each branch once it is pure. | correct | same basis as the row above for this screen or item |
| `items[3].parts[4].explain.text` | Every split falls where the label changes, so each pure leaf is one run of a label. There are … | correct | same basis as the row above for this screen or item |

## l5-bagging.json

| JSON path | Claim | Verdict | Basis |
|---|---|---|---|
| `objectives[0]` | Reduce variance by averaging trees fitted to bootstrap samples. | correct | Restates screens 1 to 10; Breiman (1996), ESL 8.7 and 15.2. |
| `objectives[1]` | Explain why bagging helps deep trees, not stumps, and why more trees never overfit. | correct | same basis as the row above for this screen or item |
| `screens[0].prose` | A bank has 400 past loans, each with 8 features as z-scores. Two analysts each draw 400 rows f… | correct | Path trace on the two drawn trees: A: 0.2 > -0.14, 0.0 > -0.33, leaf n-n (55%, default). B: 0.2 <= 0.46, 0.0 > -1.12, leaf y-n (18%, repay). Instability of trees under resampling: Breiman (1996) Bagging Predictors section 1; ESL 8.7. |
| `screens[0].canvas.state.caption` | Up a branch is yes. Each leaf shows its vote and the share of its rows that defaulted. | correct | same basis as the row above for this screen or item |
| `screens[0].question` | What does each tree predict for loan Q? | correct | same basis as the row above for this screen or item |
| `screens[0].widget.options[0].text` | A says default; B says repay | correct | same basis as the row above for this screen or item |
| `screens[0].widget.options[1].text` | Both say repay | correct | same basis as the row above for this screen or item |
| `screens[0].widget.options[1].why` | You sent Q left at tree A's root. Its leverage, 0.2, is above −0.14, so it goes right. | correct | same basis as the row above for this screen or item |
| `screens[0].widget.options[2].text` | Both say default | correct | same basis as the row above for this screen or item |
| `screens[0].widget.options[2].why` | In tree B, 0.2 is below 0.46, so Q goes up the yes branch, to a leaf where 18% defaulted. | correct | same basis as the row above for this screen or item |
| `screens[0].widget.options[3].text` | They must agree, because both grew on the same book | correct | same basis as the row above for this screen or item |
| `screens[0].widget.options[3].why` | You expected the same data to give the same tree. Each analyst drew a different resample, and … | correct | same basis as the row above for this screen or item |
| `screens[0].hints[0].text` | Follow Q through tree A first: is 0.2 at most −0.14? | correct | same basis as the row above for this screen or item |
| `screens[0].hints[1].text` | In tree A, Q goes down the no branch and meets the margin question. | correct | same basis as the row above for this screen or item |
| `screens[0].hints[2].text` | Tree A: no, then margin 0.0 > −0.33, so no again: default. Tree B: 0.2 ≤ 0.46 is yes, then 0.0… | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.correct` | Same book, two resamples, two answers. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.generic` | Not quite right. Answer each question with Q's numbers, one tree at a time. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.byKey.same` | Both trees came from the same book, but from different resamples of it. Follow Q through each … | correct | same basis as the row above for this screen or item |
| `screens[0].explain.text` | Tree A splits leverage at −0.14 and sends Q to a leaf where 55% defaulted. Tree B splits at 0.… | correct | same basis as the row above for this screen or item |
| `screens[1].prose` | Now grow $B$ deep trees, each on its own resample of the 400 loans, and let them vote. We scor… | correct | Bagging curve refit with sklearn 1.6.1 BaggingClassifier on make_loans(1, 400), scored on make_loans(2, 2000) (script l5.curve): errors at B = 1, 20, 50, 93, 100 and the single deep tree. Bagging definition: Breiman (1996); ESL 8.7. |
| `screens[1].canvas.derive.caption` | $B = {{B}}$: test error {{fixed(e[B - 1], 4)}}; one deep tree: 0.2595 | correct | same basis as the row above for this screen or item |
| `screens[1].question` | What happens to the test error as $B$ grows? | correct | same basis as the row above for this screen or item |
| `screens[1].widget.options[0].text` | It falls fast, then flattens near 0.21 | correct | same basis as the row above for this screen or item |
| `screens[1].widget.options[1].text` | It falls, then climbs again once the trees overfit | correct | same basis as the row above for this screen or item |
| `screens[1].widget.options[1].why` | You expected extra trees to overfit. Past about 40 trees the line only wobbles by a few loans;… | correct | same basis as the row above for this screen or item |
| `screens[1].widget.options[2].text` | It keeps falling at the same pace all the way to 100 | correct | same basis as the row above for this screen or item |
| `screens[1].widget.options[2].why` | Slide from 50 to 100: the error moves from 0.2160 to 0.2075. Most of the fall happens in the f… | correct | same basis as the row above for this screen or item |
| `screens[1].widget.options[3].text` | It stays near the single tree's 0.26 | correct | same basis as the row above for this screen or item |
| `screens[1].widget.options[3].why` | Compare $B = 100$, 0.2075, with the dashed line at 0.2595. The vote is clearly better. | correct | same basis as the row above for this screen or item |
| `screens[1].hints[0].text` | Read the caption at $B = 1$, 20, 50 and 100. | correct | same basis as the row above for this screen or item |
| `screens[1].hints[1].text` | Compare the drop from 1 to 20 with the drop from 50 to 100. | correct | same basis as the row above for this screen or item |
| `screens[1].hints[2].text` | 0.2965 to 0.2290 over the first 20 trees; 0.2160 to 0.2075 over the last 50. | correct | same basis as the row above for this screen or item |
| `screens[1].feedback.correct` | Most of the gain comes in the first 20 or so trees. | correct | same basis as the row above for this screen or item |
| `screens[1].feedback.generic` | Not quite right. Slide $B$ and read the error at 1, 20, 50 and 100. | correct | same basis as the row above for this screen or item |
| `screens[1].explain.text` | The error drops from 0.2965 at $B = 1$ to 0.2290 at $B = 20$, then only to 0.2075 by $B = 100$… | correct | same basis as the row above for this screen or item |
| `screens[2].prose` | Look at the left end. With $B = 1$ the vote is a single deep tree grown on one resample. Its t… | correct | Expected distinct share 1 - (1 - 1/n)^n = 0.633 at n = 400, about 253 rows. One bootstrap tree against the full-sample tree averaged over 300 resamples in script l5.one_bootstrap_tree. |
| `screens[2].question` | Why is one bootstrap tree worse than the plain tree? | correct | same basis as the row above for this screen or item |
| `screens[2].widget.options[0].text` | Its resample holds only about 63% of the distinct loans, so it learned from fewer | correct | same basis as the row above for this screen or item |
| `screens[2].widget.options[1].text` | Bootstrap trees are grown shallower than the plain tree | correct | same basis as the row above for this screen or item |
| `screens[2].widget.options[1].why` | Both trees grow until their leaves are pure. Depth is not the difference; the distinct rows ar… | correct | same basis as the row above for this screen or item |
| `screens[2].widget.options[2].text` | Bad luck with the seed: another resample would beat the plain tree | correct | same basis as the row above for this screen or item |
| `screens[2].widget.options[2].why` | You blamed the seed. On average a one-resample tree is worse, because it sees about 253 of the… | correct | same basis as the row above for this screen or item |
| `screens[2].widget.options[3].text` | A vote needs at least three trees to count | correct | same basis as the row above for this screen or item |
| `screens[2].widget.options[3].why` | One tree can vote. The trouble is what that tree learned from, not the vote. | correct | same basis as the row above for this screen or item |
| `screens[2].hints[0].text` | How many different loans does a resample of 400 draws contain? | correct | same basis as the row above for this screen or item |
| `screens[2].hints[1].text` | Some loans are drawn twice or more, so others are not drawn at all. | correct | same basis as the row above for this screen or item |
| `screens[2].hints[2].text` | About 63% of the 400 loans appear, roughly 253. The rest are repeats. | correct | same basis as the row above for this screen or item |
| `screens[2].feedback.correct` | A resample repeats some loans and leaves others out. | correct | same basis as the row above for this screen or item |
| `screens[2].feedback.generic` | Not quite right. Think about which loans the one bootstrap tree actually saw. | correct | same basis as the row above for this screen or item |
| `screens[2].feedback.byKey.seed` | You blamed the seed. Averaged over many seeds, one resampled tree is still worse than the tree… | correct | same basis as the row above for this screen or item |
| `screens[2].explain.text` | A resample of 400 draws holds about 253 distinct loans; the rest are repeats. One tree grown o… | correct | same basis as the row above for this screen or item |
| `screens[3].prose` | Each tree's rows are a **bootstrap sample**: $n$ draws from the $n$ rows, with replacement. We… | correct | Recount of the ten draws 7, 9, 2, 2, 7, 8, 5, 1, 8, 5: distinct 1, 2, 5, 7, 8, 9; never drawn 0, 3, 4, 6; drawn twice 2, 5, 7, 8 (script l5.s3). Bootstrap sample definition: Efron and Tibshirani (1993) ch. 6. |
| `screens[3].question` | Tap every loan in the book that the resample never drew. | correct | same basis as the row above for this screen or item |
| `screens[3].widget.answer` | key = ["k0", "k3", "k4", "k6"] | correct | same basis as the row above for this screen or item |
| `screens[3].widget.wrong[0]` | slip dups = ["k2", "k5", "k7", "k8"] | correct | same basis as the row above for this screen or item |
| `screens[3].hints[0].text` | Read the resample's labels and cross each one off the book. | correct | same basis as the row above for this screen or item |
| `screens[3].hints[1].text` | Loans 2, 5, 7 and 8 were each drawn twice. | correct | same basis as the row above for this screen or item |
| `screens[3].hints[2].text` | The resample holds 1, 2, 5, 7, 8 and 9. Tap the other four. | correct | same basis as the row above for this screen or item |
| `screens[3].feedback.correct` | Loans 0, 3, 4 and 6 never appear. | correct | same basis as the row above for this screen or item |
| `screens[3].feedback.generic` | Not quite right. Tap the loans whose numbers never show in the resample. | correct | same basis as the row above for this screen or item |
| `screens[3].feedback.byKey.k1` | Loan 1 is in the resample. Tap only loans that never appear. | correct | same basis as the row above for this screen or item |
| `screens[3].feedback.byKey.k2` | Loan 2 is in the resample, twice. Tap only loans that never appear. | correct | same basis as the row above for this screen or item |
| `screens[3].feedback.byKey.k5` | Loan 5 is in the resample, twice. Tap only loans that never appear. | correct | same basis as the row above for this screen or item |
| `screens[3].feedback.byKey.k7` | Loan 7 is in the resample, twice. Tap only loans that never appear. | correct | same basis as the row above for this screen or item |
| `screens[3].feedback.byKey.k8` | Loan 8 is in the resample, twice. Tap only loans that never appear. | correct | same basis as the row above for this screen or item |
| `screens[3].feedback.byKey.k9` | Loan 9 is in the resample. Tap only loans that never appear. | correct | same basis as the row above for this screen or item |
| `screens[3].feedback.byKey.dups` | You tapped the loans drawn twice. Tap the ones drawn zero times. | correct | same basis as the row above for this screen or item |
| `screens[3].explain.text` | Six distinct loans fill ten draws, because 2, 5, 7 and 8 each came twice. Loans 0, 3, 4 and 6 … | correct | same basis as the row above for this screen or item |
| `screens[4].prose` | Here 6 of the 10 loans appeared. For large books the share settles near 63%. Build the argumen… | correct | P(row missed) = (1 - 1/n)^n -> 1/e; ESL exercise 7.x and section 7.11 (0.632). 0.9^10 = 0.3487, 0.9975^400 = 0.3674 (script l5.s4). |
| `screens[4].question` | Put the lines of the argument in order. | correct | same basis as the row above for this screen or item |
| `screens[4].widget.lines[0].text` | One draw misses loan 0 with probability $1 - \frac{1}{n}$, since each of the $n$ loans is equa… | correct | same basis as the row above for this screen or item |
| `screens[4].widget.lines[1].text` | The $n$ draws are independent, so all of them miss it with probability $\left(1 - \frac{1}{n}\… | correct | same basis as the row above for this screen or item |
| `screens[4].widget.lines[2].text` | As $n$ grows, $\left(1 - \frac{1}{n}\right)^n \to e^{-1} \approx 0.368$, the limit that define… | correct | same basis as the row above for this screen or item |
| `screens[4].widget.lines[3].text` | So loan 0 appears at least once with probability $1 - e^{-1} \approx 0.632$, the complement | correct | same basis as the row above for this screen or item |
| `screens[4].widget.answer` | key = ["one", "all", "lim", "comp"] | correct | same basis as the row above for this screen or item |
| `screens[4].hints[0].text` | Start with a single draw. | correct | same basis as the row above for this screen or item |
| `screens[4].hints[1].text` | Independence lets you multiply the miss chances of the $n$ draws. | correct | same basis as the row above for this screen or item |
| `screens[4].hints[2].text` | One draw, then all $n$ draws, then the limit, then the complement. | correct | same basis as the row above for this screen or item |
| `screens[4].feedback.correct` | Every row has the same chance, so about 63% of rows appear in each resample. | correct | same basis as the row above for this screen or item |
| `screens[4].feedback.generic` | Not quite right. Go from one draw, to all draws, to large $n$, to the complement. | correct | same basis as the row above for this screen or item |
| `screens[4].feedback.byKey.comp` | The complement needs the miss chance for large $n$ first. | correct | same basis as the row above for this screen or item |
| `screens[4].feedback.byKey.lim` | The limit is of the expression for all $n$ draws, so that line comes first. | correct | same basis as the row above for this screen or item |
| `screens[4].explain.text` | For $n = 10$ the miss chance is $0.9^{10} = 0.349$; for $n = 400$ it is $0.367$, already close… | correct | same basis as the row above for this screen or item |
| `screens[5].prose` | Write the sampler. `rng.integers(0, n, size=n)` draws $n$ row numbers from 0 to $n - 1$, with … | correct | Expected draws and fractions reproduced with NumPy default_rng (script l5.s5) and by the page grader on the solution. |
| `screens[5].canvas.state.caption` | `bootstrap_indices(10, 10)`: six distinct loans, so `fraction_unique(10, 10)` is 0.6 | correct | same basis as the row above for this screen or item |
| `screens[5].question` | Complete `bootstrap_indices` and `fraction_unique`. | correct | same basis as the row above for this screen or item |
| `screens[5].widget.how` | Check runs 7 hidden tests. Index lists must match exactly, so draw with `rng.integers(0, n, si… | correct | same basis as the row above for this screen or item |
| `screens[5].widget.solution` | solution code: return len(np.unique(idx)) / n | correct | same basis as the row above for this screen or item |
| `screens[5].widget.tests[0]` | 7 hidden tests, expected values | correct | same basis as the row above for this screen or item |
| `screens[5].hints[0].text` | `np.unique(idx)` keeps one copy of each row number. | correct | same basis as the row above for this screen or item |
| `screens[5].hints[1].text` | Loan 2 sits twice in this resample. Divide the number of distinct rows by $n$. | correct | same basis as the row above for this screen or item |
| `screens[5].hints[2].text` | `return rng.integers(0, n, size=n)` and `return len(np.unique(idx)) / n`. | correct | same basis as the row above for this screen or item |
| `screens[5].feedback.correct` | With 100,000 rows the share is 0.634, close to $1 - e^{-1} = 0.632$. | correct | same basis as the row above for this screen or item |
| `screens[5].feedback.generic` | Some tests failed. Draw with `rng.integers(0, n, size=n)` and count distinct rows with `np.uni… | correct | same basis as the row above for this screen or item |
| `screens[5].explain.text` | `fraction_unique(400, 1)` is 0.65 and `fraction_unique(100000, 7)` is 0.634. Small books wande… | correct | same basis as the row above for this screen or item |
| `screens[6].prose` | To aggregate, average each tree's probability of default. scikit-learn's bagging does this, th… | correct | BaggingClassifier.predict averages predict_proba of the base estimators when available and takes the argmax (sklearn docs, BaggingClassifier.predict_proba). Row averages 0.5, 0.6667, 0.3333 (script l5.s6). |
| `screens[6].canvas.state.caption` | Each tree's $P(\text{default})$ for three loans | correct | same basis as the row above for this screen or item |
| `screens[6].question` | Complete `bagged_predict` so it returns the average $P(\text{default})$ for each row of `X`. | correct | same basis as the row above for this screen or item |
| `screens[6].widget.how` | Check runs 5 hidden tests: three with fixed-probability stand-in models, and two with trees gr… | correct | same basis as the row above for this screen or item |
| `screens[6].widget.solution` | solution code: return np.mean(probs, axis=0) | correct | same basis as the row above for this screen or item |
| `screens[6].widget.tests[0]` | 5 hidden tests, expected values | correct | same basis as the row above for this screen or item |
| `screens[6].hints[0].text` | `m.predict_proba(X)` has two columns: $P(0)$ and $P(1)$. | correct | same basis as the row above for this screen or item |
| `screens[6].hints[1].text` | Take column 1 from each model, then average across models. | correct | same basis as the row above for this screen or item |
| `screens[6].hints[2].text` | `probs = [m.predict_proba(X)[:, 1] for m in models]` and `return np.mean(probs, axis=0)`. | correct | same basis as the row above for this screen or item |
| `screens[6].feedback.correct` | Loan 1 averages to 0.667, loan 2 to 0.333. | correct | same basis as the row above for this screen or item |
| `screens[6].feedback.generic` | Some tests failed. Average column 1 of `predict_proba` across the models, one value per row. | correct | same basis as the row above for this screen or item |
| `screens[6].explain.text` | `axis=0` averages across models, leaving one number per loan. Five deep trees give only 0, 0.2… | correct | same basis as the row above for this screen or item |
| `screens[7].prose` | Bag two kinds of tree on the same 400 loans. One is a stump, with one split; the other is a de… | correct | Bagging reduces variance and leaves bias: Breiman (1996) section 4; ESL 8.7 and 15.2. Stump and deep-tree figures refit in script l5.stump_vs_deep, with a Monte Carlo of prediction variance across resamples. |
| `screens[7].question` | Why does bagging help the deep tree far more than the stump? | correct | same basis as the row above for this screen or item |
| `screens[7].widget.options[0].text` | A deep tree's predictions swing from resample to resample; a stump's barely move | correct | same basis as the row above for this screen or item |
| `screens[7].widget.options[1].text` | Bagging removes bias, and deep trees have more of it | correct | same basis as the row above for this screen or item |
| `screens[7].widget.options[1].why` | You gave bagging the job of removing bias. Averaging leaves bias where it was; deep trees have… | correct | same basis as the row above for this screen or item |
| `screens[7].widget.options[2].text` | The deep tree was the better model to begin with | correct | same basis as the row above for this screen or item |
| `screens[7].widget.options[2].why` | One deep tree, 0.2595, and one stump, 0.2660, start almost level. The gap opens only after bag… | correct | same basis as the row above for this screen or item |
| `screens[7].widget.options[3].text` | 100 trees are too few to help a stump | correct | same basis as the row above for this screen or item |
| `screens[7].widget.options[3].why` | You blamed the count. The bagged stumps were already flat by 10 trees: every resample picks ne… | imprecise | Bagged-stump test error is 0.2425 at 10 trees and 0.2585 at 100, ranging 0.2425 to 0.2605 after 10: no trend, but not flat (script l5.stumps_flat). Finding 9. |
| `screens[7].hints[0].text` | What can averaging take away, and what does it leave? | correct | Bagging reduces variance and leaves bias: Breiman (1996) section 4; ESL 8.7 and 15.2. Stump and deep-tree figures refit in script l5.stump_vs_deep, with a Monte Carlo of prediction variance across resamples. |
| `screens[7].hints[1].text` | Every stump splits on leverage near the same value, whatever the resample. | correct | same basis as the row above for this screen or item |
| `screens[7].hints[2].text` | Averaging cuts variance. A stump has little variance to cut; a deep tree has plenty. | correct | same basis as the row above for this screen or item |
| `screens[7].feedback.correct` | Averaging can only remove what varies. | correct | same basis as the row above for this screen or item |
| `screens[7].feedback.generic` | Not quite right. Ask how much each kind of tree changes from one resample to the next. | correct | same basis as the row above for this screen or item |
| `screens[7].explain.text` | Every bootstrap stump splits on leverage near the same point, so 100 of them vote like one: 0.… | correct | same basis as the row above for this screen or item |
| `screens[8].prose` | A colleague reads the curve closely. The test error is 0.2045 at 93 trees and 0.2075 at 100. T… | correct | The bagged average converges as B grows (law of large numbers over resamples), so more trees do not overfit: Breiman (2001) theorem 1.2; ESL 15.3.4. 0.003 x 2,000 = 6 loans. Curve past 40 trees checked in script l5.curve. |
| `screens[8].question` | What should they do? | correct | same basis as the row above for this screen or item |
| `screens[8].widget.options[0].text` | Keep 100 trees or more: the wobble is noise, and adding trees cannot overfit | correct | same basis as the row above for this screen or item |
| `screens[8].widget.options[1].text` | Cut to 93: past that point the extra trees fit noise | correct | same basis as the row above for this screen or item |
| `screens[8].widget.options[1].why` | You read a 0.003 dip as overfitting. That is 6 loans out of 2,000. Each new tree is just anoth… | correct | same basis as the row above for this screen or item |
| `screens[8].widget.options[2].text` | Tune $B$ on the test set, like any other setting | correct | same basis as the row above for this screen or item |
| `screens[8].widget.options[2].why` | You treated $B$ like depth. Depth can overfit; extra trees only average more of the same thing… | correct | same basis as the row above for this screen or item |
| `screens[8].widget.options[3].text` | Go back to 20 trees, since smaller models generalise better | correct | same basis as the row above for this screen or item |
| `screens[8].widget.options[3].why` | You traded trees for simplicity. At 20 trees the error is 0.2290, clearly worse than 0.2075. | correct | same basis as the row above for this screen or item |
| `screens[8].hints[0].text` | How many loans is a 0.003 change in error, out of 2,000? | correct | same basis as the row above for this screen or item |
| `screens[8].hints[1].text` | Look at the shaded window: does the line trend up anywhere? | correct | same basis as the row above for this screen or item |
| `screens[8].hints[2].text` | It is 6 loans. The average of more trees converges; it does not chase noise. | correct | same basis as the row above for this screen or item |
| `screens[8].feedback.correct` | More trees only make the average steadier. | correct | same basis as the row above for this screen or item |
| `screens[8].feedback.generic` | Not quite right. Ask whether the line trends up, or only wobbles. | correct | same basis as the row above for this screen or item |
| `screens[8].feedback.byKey.cut` | You read a 6-loan wobble as overfitting. A bagged vote converges as $B$ grows; it never turns … | correct | same basis as the row above for this screen or item |
| `screens[8].explain.text` | Each extra tree is another draw from the same kind of tree, so the vote converges as $B$ grows… | correct | same basis as the row above for this screen or item |
| `screens[9].prose` | Each tree's prediction for a loan is a random variable: it depends on the resample. If $B$ tre… | correct | Var of a mean of B independent variables is sigma^2 / B (Casella and Berger theorem 5.2.6). 0.30 / 3 = 0.10; slips 0.0333, 0.01, 0.30 recomputed. Monte Carlo in script l5.var_average. Two bootstrap samples share about 63% of each other's distinct rows. |
| `screens[9].question` | One tree's $P(\text{default})$ for loan Q has sd 0.30 across resamples. What would the sd of t… | correct | same basis as the row above for this screen or item |
| `screens[9].widget.answer` | key = 0.1 | correct | same basis as the row above for this screen or item |
| `screens[9].widget.accept` | 0.1: the sd falls as $1/\sqrt{B}$, so $0.30/\sqrt{9} = 0.10$. | correct | same basis as the row above for this screen or item |
| `screens[9].widget.wrong[0]` | slip overB = 0.0333 | correct | same basis as the row above for this screen or item |
| `screens[9].widget.wrong[1]` | slip var = 0.01 | correct | same basis as the row above for this screen or item |
| `screens[9].widget.wrong[2]` | slip same = 0.3 | correct | same basis as the row above for this screen or item |
| `screens[9].hints[0].text` | The formula is for the variance. Square the sd first. | correct | same basis as the row above for this screen or item |
| `screens[9].hints[1].text` | $\sigma^2 = 0.09$, so the variance of the average is $0.09/9$. | correct | same basis as the row above for this screen or item |
| `screens[9].hints[2].text` | $0.09/9 = 0.01$, and the sd is $\sqrt{0.01} = 0.10$. | correct | same basis as the row above for this screen or item |
| `screens[9].feedback.correct` | Variance falls as $1/B$, so the sd falls as $1/\sqrt{B}$. | correct | same basis as the row above for this screen or item |
| `screens[9].feedback.generic` | Not quite right. Divide the variance by 9, then take the square root. | correct | same basis as the row above for this screen or item |
| `screens[9].feedback.byKey.overB` | You divided the sd by 9. The variance falls by 9, so the sd falls by $\sqrt{9} = 3$. | correct | same basis as the row above for this screen or item |
| `screens[9].feedback.byKey.var` | 0.01 is the variance of the average. Take its square root for the sd. | correct | same basis as the row above for this screen or item |
| `screens[9].feedback.byKey.same` | Averaging independent trees does shrink the spread. Divide the variance by 9. | correct | same basis as the row above for this screen or item |
| `screens[9].explain.text` | $0.30/\sqrt{9} = 0.10$. Our trees are not independent: any two share most of their rows and bo… | correct | same basis as the row above for this screen or item |
| `screens[10].prose` | Now rebuild the curve. `BaggingClassifier(DecisionTreeClassifier(), n_estimators=B, random_sta… | correct | Expected accuracies reproduced with sklearn 1.6.1 (script l5.curve) and by the page grader. BaggingClassifier seeds are fixed by random_state. |
| `screens[10].question` | Complete `bagging_test_acc` so it returns the test accuracy for each $B$ in the list, rounded … | correct | same basis as the row above for this screen or item |
| `screens[10].widget.how` | Check runs 4 hidden tests on loans from `make_loans(seed, n)`, which is already defined, and o… | correct | same basis as the row above for this screen or item |
| `screens[10].widget.solution` | solution code: return accs | correct | same basis as the row above for this screen or item |
| `screens[10].widget.tests[0]` | 4 hidden tests, expected values | correct | same basis as the row above for this screen or item |
| `screens[10].hints[0].text` | Make the model, then call `.fit(X_train, y_train)` on it. | correct | same basis as the row above for this screen or item |
| `screens[10].hints[1].text` | Pass the tree as the first argument, then `n_estimators=B` and `random_state=0`. | correct | same basis as the row above for this screen or item |
| `screens[10].hints[2].text` | `model = BaggingClassifier(DecisionTreeClassifier(), n_estimators=B, random_state=0).fit(X_tra… | correct | same basis as the row above for this screen or item |
| `screens[10].feedback.correct` | On the 2,000 new loans: 0.7035 with one tree, 0.784 with 50. | correct | same basis as the row above for this screen or item |
| `screens[10].feedback.generic` | Some tests failed. Fit a fresh `BaggingClassifier` for each $B$, with `random_state=0`, on the… | correct | same basis as the row above for this screen or item |
| `screens[10].explain.text` | One bootstrap tree scores 0.7035, ten score 0.7655 and fifty 0.784: the curve from the second … | correct | same basis as the row above for this screen or item |
| `screens[11].prose` | Fifty analysts forecast a company's annual earnings growth. Over many years, one analyst's err… | correct | 4.0 / sqrt(50) = 0.566. With pairwise correlation rho the variance of the mean is sigma^2 (rho + (1 - rho)/B) (ESL eq. 15.1); 2.9% implies rho about 0.52 (script l5.s11). |
| `screens[11].question` | Why does the consensus improve so much less than $1/\sqrt{50}$ promises? | correct | same basis as the row above for this screen or item |
| `screens[11].widget.options[0].text` | Their errors are correlated: they read the same filings and hear the same guidance | correct | same basis as the row above for this screen or item |
| `screens[11].widget.options[1].text` | Fifty forecasts are too few for averaging to work | correct | same basis as the row above for this screen or item |
| `screens[11].widget.options[1].why` | You blamed the count. Fifty independent errors would give 0.57%; the shortfall comes from erro… | correct | same basis as the row above for this screen or item |
| `screens[11].widget.options[2].text` | Averaging removes bias but cannot touch variance | correct | same basis as the row above for this screen or item |
| `screens[11].widget.options[2].why` | That is the wrong way round. Averaging cuts variance and leaves bias alone. | correct | same basis as the row above for this screen or item |
| `screens[11].widget.options[3].text` | Averaging only helps votes, not forecasts of numbers | correct | same basis as the row above for this screen or item |
| `screens[11].widget.options[3].why` | Averaging works for numbers too: regression trees are bagged by averaging their predictions. | correct | same basis as the row above for this screen or item |
| `screens[11].hints[0].text` | When would 50 forecasts be no better than one? | correct | same basis as the row above for this screen or item |
| `screens[11].hints[1].text` | If all 50 made the same mistake, averaging would change nothing. | correct | same basis as the row above for this screen or item |
| `screens[11].hints[2].text` | Shared information makes the errors move together, so they do not cancel. | correct | same basis as the row above for this screen or item |
| `screens[11].feedback.correct` | Shared errors survive averaging. | correct | same basis as the row above for this screen or item |
| `screens[11].feedback.generic` | Not quite right. Ask what the analysts have in common. | correct | same basis as the row above for this screen or item |
| `screens[11].feedback.byKey.few` | Fifty is plenty when errors are independent. These are not. | correct | same basis as the row above for this screen or item |
| `screens[11].explain.text` | Errors that move together do not cancel in an average. Bagged trees have the same problem: the… | correct | same basis as the row above for this screen or item |
| `summary.ideas[0]` | A deep tree is a high-variance predictor. A resample of the same rows can move its splits and … | correct | Restates screens 1 to 10; Breiman (1996), ESL 8.7 and 15.2. |
| `summary.ideas[1]` | Bagging grows a tree on each bootstrap sample and averages their probabilities, or votes. Each… | correct | same basis as the row above for this screen or item |
| `summary.ideas[2]` | Averaging cuts variance and leaves bias alone, so bag deep trees, not stumps. More trees never… | correct | same basis as the row above for this screen or item |
| `summary.formula.tex` | \operatorname{Var}\left(\frac{1}{B}\sum_{b=1}^{B} \hat f_b(x)\right) = \frac{\sigma^2}{B} | correct | same basis as the row above for this screen or item |
| `summary.formula.note` | Bagged trees are correlated, so the real variance falls more slowly. | correct | same basis as the row above for this screen or item |
| `summary.trap` | A small dip in test error at some $B$ is noise. Extra trees cannot overfit; choose $B$ where t… | correct | same basis as the row above for this screen or item |
| `quiz[0].prose` | You fit one deep tree on all 400 loans. Then you put 50 copies of that same tree into a vote. | correct | Identical predictors are perfectly correlated; the average equals each member. |
| `quiz[0].question` | How does the vote's test error compare with the single tree's? | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[0].text` | It is exactly the same | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[1].text` | Lower, because 50 votes average out the noise | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[1].why` | You expected any average to help. Fifty identical trees make identical mistakes, so nothing ca… | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[2].text` | Lower by a factor of $\sqrt{50}$ | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[2].why` | That needs independent errors. Copies are perfectly correlated. | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[3].text` | Higher, because 50 trees overfit | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[3].why` | Copying a tree changes nothing; the vote is the tree. | correct | same basis as the row above for this screen or item |
| `quiz[0].feedback.correct` | Identical trees give no gain. | correct | same basis as the row above for this screen or item |
| `quiz[0].feedback.generic` | Not quite right. Ask whether the 50 trees ever disagree. | correct | same basis as the row above for this screen or item |
| `quiz[0].explain.text` | Every copy votes the same way on every loan, so the vote is the tree. Bagging gains only becau… | correct | same basis as the row above for this screen or item |
| `quiz[1].prose` | A book has 1,000 loans. You draw a bootstrap sample of 1,000 rows. | correct | 1000 x (1 - (0.999)^1000) = 632.3; left out 367.7 (script l5.q1). |
| `quiz[1].question` | About how many distinct loans does the sample hold? | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.answer` | key = 632 | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.accept` | About 632, $1000 \times (1 - e^{-1})$; anything from 617 to 647. | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.wrong[0]` | slip all = 1000 | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.wrong[1]` | slip miss = 368 | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.wrong[2]` | slip half = 500 | correct | same basis as the row above for this screen or item |
| `quiz[1].feedback.correct` | About 632 distinct loans, and 368 left out. | correct | same basis as the row above for this screen or item |
| `quiz[1].feedback.generic` | Not quite right. Each loan appears with probability about $1 - e^{-1}$. | correct | same basis as the row above for this screen or item |
| `quiz[1].feedback.byKey.all` | Drawing with replacement repeats some loans, so fewer than 1,000 are distinct. | correct | same basis as the row above for this screen or item |
| `quiz[1].feedback.byKey.miss` | 368 is the number left out. The question asks how many appear. | correct | same basis as the row above for this screen or item |
| `quiz[1].feedback.byKey.half` | The share is not a half: it is $1 - e^{-1} \approx 0.632$. | correct | same basis as the row above for this screen or item |
| `quiz[1].explain.text` | Each loan is missed by all 1,000 draws with probability $(1 - 1/1000)^{1000} \approx e^{-1} = … | correct | same basis as the row above for this screen or item |
| `quiz[2].prose` | Five bagged trees give loan R these probabilities of default: 0.95, 0.45, 0.45, 0.45 and 0.45.… | correct | (0.95 + 4 x 0.45) / 5 = 0.55 > 0.5; hard majority vote would give repay. sklearn averages probabilities (BaggingClassifier docs). |
| `quiz[2].question` | What does the bagged model predict for loan R? | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[0].text` | Default: the average is 0.55 | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[1].text` | Repay: four of the five trees are below 0.5 | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[1].why` | You counted votes. scikit-learn averages the probabilities: $(0.95 + 4 \times 0.45)/5 = 0.55$. | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[2].text` | Repay: the average is 0.45 | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[2].why` | You left out the 0.95. Average all five numbers. | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[3].text` | No prediction: the trees disagree | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[3].why` | Disagreement is the normal case; the average settles it. | correct | same basis as the row above for this screen or item |
| `quiz[2].feedback.correct` | Averaging probabilities and counting votes can disagree. | correct | same basis as the row above for this screen or item |
| `quiz[2].feedback.generic` | Not quite right. Average the five probabilities. | correct | same basis as the row above for this screen or item |
| `quiz[2].explain.text` | $(0.95 + 4 \times 0.45)/5 = 2.75/5 = 0.55$, above 0.5, so default. A majority vote of the tree… | correct | same basis as the row above for this screen or item |
| `quiz[3].prose` | You can bag any model. | correct | Bagging helps unstable, low-bias procedures most: Breiman (1996) section 6. |
| `quiz[3].question` | Which one gains most from bagging? | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[0].text` | A deep, unpruned regression tree | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[1].text` | A stump with one split | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[1].why` | A stump hardly changes between resamples, so there is little variance to average away. | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[2].text` | A linear regression on three features | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[2].why` | OLS on a few features is already stable; its resampled fits barely differ. | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[3].text` | A tree pruned to depth 2 | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[3].why` | Pruning has already cut most of the variance bagging would remove. | correct | same basis as the row above for this screen or item |
| `quiz[3].feedback.correct` | Bagging cuts variance, so it helps the most variable model. | correct | same basis as the row above for this screen or item |
| `quiz[3].feedback.generic` | Not quite right. Which model changes most when the rows change? | correct | same basis as the row above for this screen or item |
| `quiz[3].explain.text` | A deep tree has low bias and high variance: exactly what averaging fixes. Stable models, like … | correct | same basis as the row above for this screen or item |

## l6-random-forest.json

| JSON path | Claim | Verdict | Basis |
|---|---|---|---|
| `objectives[0]` | Decorrelate the trees by choosing features at random. | correct | ESL eq. 15.1 and section 15.3 (recommended m: floor(sqrt p) classification, floor(p/3) regression). sklearn RandomForestRegressor default max_features=1.0 (docs, changed in 1.1). |
| `objectives[1]` | Explain why only lower correlation, not more trees, lowers the variance floor of an average. | correct | same basis as the row above for this screen or item |
| `screens[0].prose` | We bag 100 deep trees on 400 loans, as in lesson 5. Each tree may split on any of the 8 featur… | correct | Root splits refit with sklearn 1.6.1 on make_loans(9, 400) (script l6.roots): bagged roots all on leverage, first six thresholds, forest m = 2 roots. Correlated trees limit the benefit of averaging: ESL 15.2, eq. 15.1. |
| `screens[0].canvas.state.caption` | The first 6 of 100 trees grown on the same 400 loans (book 9). All 100 bagged trees start with… | correct | same basis as the row above for this screen or item |
| `screens[0].question` | Every bagged tree opens with leverage. What does that do to their vote? | correct | same basis as the row above for this screen or item |
| `screens[0].widget.options[0].text` | The trees make similar mistakes, so averaging them cancels less | correct | same basis as the row above for this screen or item |
| `screens[0].widget.options[1].text` | Nothing bad: leverage is the best feature, so it belongs at every root | correct | same basis as the row above for this screen or item |
| `screens[0].widget.options[1].why` | Leverage is the best single split, yes. But 100 trees that agree at the root share their error… | correct | same basis as the row above for this screen or item |
| `screens[0].widget.options[2].text` | The trees are identical, so the vote equals one tree | correct | same basis as the row above for this screen or item |
| `screens[0].widget.options[2].why` | The thresholds differ, from −0.57 to 0.40, and the lower splits differ more. The trees are ali… | correct | same basis as the row above for this screen or item |
| `screens[0].widget.options[3].text` | It does not matter, because the deeper splits differ anyway | correct | same basis as the row above for this screen or item |
| `screens[0].widget.options[3].why` | The root decides which half of the book each subtree sees. Trees that share it stay alike all … | correct | same basis as the row above for this screen or item |
| `screens[0].hints[0].text` | Recall the fifty analysts who read the same filings. | correct | same basis as the row above for this screen or item |
| `screens[0].hints[1].text` | Compare the two columns: how many different root features does each use? | correct | same basis as the row above for this screen or item |
| `screens[0].hints[2].text` | Trees that agree at the root tend to be wrong on the same loans. Correlated errors do not canc… | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.correct` | Alike trees are correlated trees. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.generic` | Not quite right. Ask what happens to an average when its parts move together. | correct | same basis as the row above for this screen or item |
| `screens[0].explain.text` | Bagged trees all split first on leverage, so they send loans down similar paths and err on sim… | correct | same basis as the row above for this screen or item |
| `screens[1].prose` | Each tree's prediction has variance $\sigma^2$, and any two trees have correlation $\rho$. The… | correct | Variance of the mean of B identically distributed variables with pairwise correlation rho: rho sigma^2 + (1 - rho) sigma^2 / B, ESL eq. 15.1. At rho = 0.5, B = 100: 0.505; limit 0.5. |
| `screens[1].canvas.derive.caption` | $\rho = {{fixed(r, 2)}}$: at $B = 100$ the variance is {{fixed(r + (1 - r)/100, 3)}} $\sigma^2$ | correct | same basis as the row above for this screen or item |
| `screens[1].question` | With $\rho = 0.5$, what value does the variance approach as $B$ grows, in units of $\sigma^2$? | correct | same basis as the row above for this screen or item |
| `screens[1].widget.answer` | key = 0.5 | correct | same basis as the row above for this screen or item |
| `screens[1].widget.accept` | 0.5: the curve flattens at $\rho\sigma^2$. | correct | same basis as the row above for this screen or item |
| `screens[1].widget.wrong[0]` | slip zero = 0 | correct | same basis as the row above for this screen or item |
| `screens[1].widget.wrong[1]` | slip b100 = 0.505 | correct | same basis as the row above for this screen or item |
| `screens[1].widget.wrong[2]` | slip one = 1 | correct | same basis as the row above for this screen or item |
| `screens[1].hints[0].text` | Slide $\rho$ to 0.5 and read the right end of the curve. | correct | same basis as the row above for this screen or item |
| `screens[1].hints[1].text` | Try $\rho = 0$ and $\rho = 1$ too: where does the curve end each time? | correct | same basis as the row above for this screen or item |
| `screens[1].hints[2].text` | The curve flattens at $\rho$ itself: 0 for independent trees, 1 for identical ones. | correct | same basis as the row above for this screen or item |
| `screens[1].feedback.correct` | The curve flattens at $\rho\sigma^2$. | correct | same basis as the row above for this screen or item |
| `screens[1].feedback.generic` | Not quite right. Slide $\rho$ to 0.5 and watch what the curve levels off at. | correct | same basis as the row above for this screen or item |
| `screens[1].feedback.byKey.zero` | That is the independent case, $\rho = 0$. With $\rho = 0.5$ the curve stops at a floor. | correct | same basis as the row above for this screen or item |
| `screens[1].feedback.byKey.b100` | 0.505 is the value at $B = 100$. As $B$ keeps growing it settles a little lower, at 0.5. | correct | same basis as the row above for this screen or item |
| `screens[1].feedback.byKey.one` | 1 is where the curve starts, at $B = 1$. | correct | same basis as the row above for this screen or item |
| `screens[1].explain.text` | At $\rho = 0$ the curve falls like $1/B$ towards 0. At $\rho = 0.5$ it levels off at half of $… | correct | same basis as the row above for this screen or item |
| `screens[2].prose` | Let $X_1, \dots, X_B$ be the trees' predictions for one loan, each with variance $\sigma^2$ an… | correct | Var(sum) = sum of variances plus sum of covariances over ordered pairs (Casella and Berger theorem 4.5.6 extended); B variances and B(B - 1) covariances; algebra checked symbolically in script l6.s2. |
| `screens[2].question` | Put the lines of the derivation in order. | correct | same basis as the row above for this screen or item |
| `screens[2].widget.lines[0].text` | $\operatorname{Var}\left(\frac{1}{B}\sum_b X_b\right) = \frac{1}{B^2}\operatorname{Var}\left(\… | correct | same basis as the row above for this screen or item |
| `screens[2].widget.lines[1].text` | $= \frac{1}{B^2}\left(\sum_b \operatorname{Var}(X_b) + \sum_{b \ne c} \operatorname{Cov}(X_b, … | correct | same basis as the row above for this screen or item |
| `screens[2].widget.lines[2].text` | $= \frac{1}{B^2}\left(B\sigma^2 + B(B - 1)\rho\sigma^2\right)$: $B$ variances and $B(B - 1)$ o… | correct | same basis as the row above for this screen or item |
| `screens[2].widget.lines[3].text` | $= \rho\sigma^2 + \frac{(1 - \rho)\sigma^2}{B}$, dividing by $B^2$ and collecting the $\rho\si… | correct | same basis as the row above for this screen or item |
| `screens[2].widget.answer` | key = ["scale", "sum", "count", "tidy"] | correct | same basis as the row above for this screen or item |
| `screens[2].hints[0].text` | Take the $\frac{1}{B}$ out of the variance first. | correct | same basis as the row above for this screen or item |
| `screens[2].hints[1].text` | The variance of a sum is every variance plus every covariance. | correct | same basis as the row above for this screen or item |
| `screens[2].hints[2].text` | Scale, expand the sum, count the terms, tidy up. | correct | same basis as the row above for this screen or item |
| `screens[2].feedback.correct` | Only the second term shrinks with $B$. | correct | same basis as the row above for this screen or item |
| `screens[2].feedback.generic` | Not quite right. Pull out the constant, expand, count, then simplify. | correct | same basis as the row above for this screen or item |
| `screens[2].feedback.byKey.count` | You can only count terms once the sum has been expanded into variances and covariances. | correct | same basis as the row above for this screen or item |
| `screens[2].feedback.byKey.tidy` | The tidy form comes last, after counting $B$ variances and $B(B - 1)$ covariances. | correct | same basis as the row above for this screen or item |
| `screens[2].explain.text` | $\frac{\sigma^2}{B} + \frac{(B - 1)\rho\sigma^2}{B} = \rho\sigma^2 + \frac{(1 - \rho)\sigma^2}… | correct | same basis as the row above for this screen or item |
| `screens[3].prose` | We grew pairs of trees on 200 fresh books of 400 loans and measured both numbers. Bagged trees… | correct | Products 0.04 x 0.175 = 0.007 and 0.11 x 0.146 = 0.0161. Pairwise correlation and variance of tree votes across fresh books (ESL 15.4.1 definition of rho(x)) simulated in script l6.rho_sigma: bagged against m = 2 trees. |
| `screens[3].canvas.state.caption` | Bagged trees, $\rho = 0.11$: in units of $\sigma^2$ the floor is 0.11 | correct | same basis as the row above for this screen or item |
| `screens[3].question` | What is the variance floor $\rho\sigma^2$ for the trees that see 2 features per split? | correct | same basis as the row above for this screen or item |
| `screens[3].widget.answer` | key = 0.007 | correct | same basis as the row above for this screen or item |
| `screens[3].widget.accept` | 0.007: $0.04 \times 0.175$. The bagged floor is $0.11 \times 0.146 = 0.016$. | correct | same basis as the row above for this screen or item |
| `screens[3].widget.wrong[0]` | slip bag = 0.0161 | correct | same basis as the row above for this screen or item |
| `screens[3].widget.wrong[1]` | slip sig = 0.175 | correct | same basis as the row above for this screen or item |
| `screens[3].widget.wrong[2]` | slip rho = 0.04 | correct | same basis as the row above for this screen or item |
| `screens[3].hints[0].text` | The floor is the term that survives large $B$. | correct | same basis as the row above for this screen or item |
| `screens[3].hints[1].text` | Multiply that tree's $\rho$ by its $\sigma^2$. | correct | same basis as the row above for this screen or item |
| `screens[3].hints[2].text` | $0.04 \times 0.175 = 0.007$. | correct | same basis as the row above for this screen or item |
| `screens[3].feedback.correct` | Less than half the bagged floor of 0.016. | correct | same basis as the row above for this screen or item |
| `screens[3].feedback.generic` | Not quite right. Multiply $\rho = 0.04$ by $\sigma^2 = 0.175$. | correct | same basis as the row above for this screen or item |
| `screens[3].feedback.byKey.bag` | That is the bagged trees' floor. Use $\rho = 0.04$ and $\sigma^2 = 0.175$. | correct | same basis as the row above for this screen or item |
| `screens[3].feedback.byKey.sig` | 0.175 is one tree's variance, the value at $B = 1$. The floor multiplies it by $\rho$. | correct | same basis as the row above for this screen or item |
| `screens[3].feedback.byKey.rho` | $\rho$ alone is the floor in units of $\sigma^2$. Multiply by $\sigma^2 = 0.175$. | correct | same basis as the row above for this screen or item |
| `screens[3].explain.text` | Each restricted tree is noisier, 0.175 against 0.146. But their correlation drops from 0.11 to… | correct | same basis as the row above for this screen or item |
| `screens[3].explain.canvas.caption` | Restricted trees, $\rho = 0.04$: the floor drops to 0.04 $\sigma^2$ | correct | same basis as the row above for this screen or item |
| `screens[4].prose` | Turn the derivation into a function you can reuse when you size an ensemble. | correct | Formula of screen 3; all six expected values recomputed (script l6.s4). 0.00868 / 0.01736 = 0.50. |
| `screens[4].question` | Complete `average_variance(sigma2, rho, B)`: the variance of the average of `B` predictors. | correct | same basis as the row above for this screen or item |
| `screens[4].widget.how` | Check runs 6 hidden tests, including the independent case, identical predictors and a single p… | correct | same basis as the row above for this screen or item |
| `screens[4].widget.solution` | solution code: return rho * sigma2 + (1 - rho) * sigma2 / B | correct | same basis as the row above for this screen or item |
| `screens[4].widget.tests[0]` | 6 hidden tests, expected values | correct | same basis as the row above for this screen or item |
| `screens[4].hints[0].text` | Two terms: one that ignores $B$ and one divided by $B$. | correct | same basis as the row above for this screen or item |
| `screens[4].hints[1].text` | The first term is the floor, $\rho\sigma^2$. | correct | same basis as the row above for this screen or item |
| `screens[4].hints[2].text` | `return rho * sigma2 + (1 - rho) * sigma2 / B`. | correct | same basis as the row above for this screen or item |
| `screens[4].feedback.correct` | At 100 trees: 0.0174 for bagged trees, 0.0087 for restricted ones. | correct | same basis as the row above for this screen or item |
| `screens[4].feedback.generic` | Some tests failed. Return $\rho\sigma^2 + (1 - \rho)\sigma^2/B$. | correct | same basis as the row above for this screen or item |
| `screens[4].explain.text` | With $B = 1$ the formula gives $\sigma^2$ whatever $\rho$ is: one tree is one tree. At 100 tre… | correct | same basis as the row above for this screen or item |
| `screens[5].prose` | A **random forest** is bagging plus one change. At every split, the tree may look at only $m$ … | correct | Random forest definition, Breiman (2001) section 4; ESL algorithm 15.1. P(leverage among 2 of 8 drawn without replacement) = 1 - C(7,2)/C(8,2) = 7/28 = 0.25. Count of forest roots on leverage refit in script l6.roots. |
| `screens[5].canvas.state.caption` | Forest with $m = 2$: of 100 roots, 25 split on leverage | correct | same basis as the row above for this screen or item |
| `screens[5].question` | At the root, what is the chance that leverage is one of the 2 features on offer? | correct | same basis as the row above for this screen or item |
| `screens[5].widget.answer` | key = 0.25 | correct | same basis as the row above for this screen or item |
| `screens[5].widget.accept` | 0.25: $1 - \binom{7}{2}/\binom{8}{2} = 1 - 21/28$, or simply $2/8$. | correct | same basis as the row above for this screen or item |
| `screens[5].widget.wrong[0]` | slip one = 0.125 | correct | same basis as the row above for this screen or item |
| `screens[5].widget.wrong[1]` | slip pair = 0.0357 | correct | same basis as the row above for this screen or item |
| `screens[5].widget.wrong[2]` | slip miss = 0.75 | correct | same basis as the row above for this screen or item |
| `screens[5].hints[0].text` | Count the pairs of features that leave leverage out. | correct | same basis as the row above for this screen or item |
| `screens[5].hints[1].text` | There are $\binom{8}{2} = 28$ pairs; $\binom{7}{2} = 21$ of them miss leverage. | correct | same basis as the row above for this screen or item |
| `screens[5].hints[2].text` | $1 - 21/28 = 0.25$. | correct | same basis as the row above for this screen or item |
| `screens[5].feedback.correct` | One root in four can use leverage, and 25 of the 100 did. | correct | same basis as the row above for this screen or item |
| `screens[5].feedback.generic` | Not quite right. Find the share of the 28 pairs that include leverage. | correct | same basis as the row above for this screen or item |
| `screens[5].feedback.byKey.one` | $1/8$ is the chance with one feature on offer. Two features double it. | correct | same basis as the row above for this screen or item |
| `screens[5].feedback.byKey.pair` | $1/28$ is the chance of one particular pair. Seven pairs contain leverage. | correct | same basis as the row above for this screen or item |
| `screens[5].feedback.byKey.miss` | 0.75 is the chance leverage is left out. | correct | same basis as the row above for this screen or item |
| `screens[5].explain.text` | Seven of the 28 pairs contain leverage, so $7/28 = 0.25$. When it is on offer it nearly always… | correct | same basis as the row above for this screen or item |
| `screens[6].prose` | Grow forests of 100 trees on the same 400 loans, with each $m$ from 1 to 8. Score each on the … | correct | sklearn RandomForestClassifier default max_features='sqrt', i.e. max(1, int(sqrt(p))) = 2 for p = 8 (docs). m = p is bagging (ESL 15.2). Curve refit and the average gain of m = 2 over m = 8 across books simulated in script l6.m_curve and l6.m_gain. |
| `screens[6].question` | What is the forest with $m = 8$? | correct | same basis as the row above for this screen or item |
| `screens[6].widget.options[0].text` | Plain bagging: every split may use every feature | correct | same basis as the row above for this screen or item |
| `screens[6].widget.options[1].text` | The strongest forest, since it sees the most features | correct | same basis as the row above for this screen or item |
| `screens[6].widget.options[1].why` | You expected more choice to help. $m = 8$ has the highest error here, 0.2115 against 0.196. | correct | same basis as the row above for this screen or item |
| `screens[6].widget.options[2].text` | A forest of fully random splits | correct | same basis as the row above for this screen or item |
| `screens[6].widget.options[2].why` | That is closer to $m = 1$, where each split gets one random feature and no choice. | correct | same basis as the row above for this screen or item |
| `screens[6].widget.options[3].text` | An overfitted forest that needs fewer trees | correct | same basis as the row above for this screen or item |
| `screens[6].widget.options[3].why` | Its trees are not deeper than the others'. They are just more alike. | correct | same basis as the row above for this screen or item |
| `screens[6].hints[0].text` | What does a split choose among when $m = p$? | correct | same basis as the row above for this screen or item |
| `screens[6].hints[1].text` | With all 8 features on offer, nothing random is left inside the trees. | correct | same basis as the row above for this screen or item |
| `screens[6].hints[2].text` | Only the bootstrap rows differ between trees: that is bagging. | correct | same basis as the row above for this screen or item |
| `screens[6].feedback.correct` | $m = p$ is bagging; smaller $m$ decorrelates the trees. | correct | same basis as the row above for this screen or item |
| `screens[6].feedback.generic` | Not quite right. Ask what is random about a tree when $m = 8$. | correct | same basis as the row above for this screen or item |
| `screens[6].explain.text` | With $m = 8$ only the resample differs between trees, so this is bagging, at 0.2115. The best … | correct | same basis as the row above for this screen or item |
| `screens[7].prose` | Write the scan. Fix `n_estimators=50` and `random_state=0`, so every $m$ sees the same resampl… | correct | Each tree's seed, and hence its bootstrap sample, is drawn from the forest's random_state before max_features matters, so every m shares the resamples (sklearn _forest.py _parallel_build_trees; confirmed in script l6.same_resamples). Expected accuracies refit in script l6.m_curve. |
| `screens[7].question` | Complete `rf_test_acc_by_m` so it returns the test accuracy for each `m` in `ms`, rounded to 4… | correct | same basis as the row above for this screen or item |
| `screens[7].widget.how` | Check runs 4 hidden tests on loans from `make_loans(seed, n)`, which is already defined, and o… | correct | same basis as the row above for this screen or item |
| `screens[7].widget.solution` | solution code: return out | correct | same basis as the row above for this screen or item |
| `screens[7].widget.tests[0]` | 4 hidden tests, expected values | correct | same basis as the row above for this screen or item |
| `screens[7].hints[0].text` | Build the forest with three keyword arguments, then `.fit` it. | correct | same basis as the row above for this screen or item |
| `screens[7].hints[1].text` | `max_features=m` is the only argument that changes inside the loop. | correct | same basis as the row above for this screen or item |
| `screens[7].hints[2].text` | `forest = RandomForestClassifier(n_estimators=50, max_features=m, random_state=0).fit(X_train,… | correct | same basis as the row above for this screen or item |
| `screens[7].feedback.correct` | With 50 trees on book 9: 0.792 at $m = 1$ and 2, 0.786 at $m = 8$. | correct | same basis as the row above for this screen or item |
| `screens[7].feedback.generic` | Some tests failed. Fit a new forest for each `m`, with `n_estimators=50` and `random_state=0`. | correct | same basis as the row above for this screen or item |
| `screens[7].explain.text` | A forest needs little tuning: $m$ near $\sqrt{p}$, enough trees for the curve to flatten, and … | correct | same basis as the row above for this screen or item |
| `screens[8].prose` | The forest's `predict_proba` is the share of its trees voting default. A colleague uses it as … | correct | Reliability table refit in script l6.calibration. Bagged and forest votes are biased away from 0 and 1, giving a sigmoid reliability curve: Niculescu-Mizil and Caruana (2005), Predicting good probabilities with supervised learning, section 4; sklearn user guide 1.16.1. |
| `screens[8].question` | What does the table say about using the vote as a probability? | correct | same basis as the row above for this screen or item |
| `screens[8].widget.options[0].text` | It is pulled towards 0.5: low votes overstate default and high votes understate it | correct | same basis as the row above for this screen or item |
| `screens[8].widget.options[1].text` | It is a calibrated probability, since it is a fraction between 0 and 1 | correct | same basis as the row above for this screen or item |
| `screens[8].widget.options[1].why` | You read a share of trees as a chance. Loans with a mean vote of 0.19 defaulted only 9.6% of t… | correct | same basis as the row above for this screen or item |
| `screens[8].widget.options[2].text` | It is overconfident: it says 0.9 when the truth is nearer 0.5 | correct | same basis as the row above for this screen or item |
| `screens[8].widget.options[2].why` | Look at the top row: a mean vote of 0.934 against 96% defaulted. The forest is too cautious, n… | correct | same basis as the row above for this screen or item |
| `screens[8].widget.options[3].text` | It ranks loans badly, so it is useless | correct | same basis as the row above for this screen or item |
| `screens[8].widget.options[3].why` | The ranking is good: the default rate rises in every row. Only the scale is off. | correct | same basis as the row above for this screen or item |
| `screens[8].hints[0].text` | Compare the mean vote with the default rate, row by row. | correct | same basis as the row above for this screen or item |
| `screens[8].hints[1].text` | Rows 2 and 3 have votes above the default rate; row 5 has a vote below it. | correct | same basis as the row above for this screen or item |
| `screens[8].hints[2].text` | Votes of 0.19 meet 9.6% defaults; votes of 0.79 meet 86%. The votes are squeezed towards the m… | correct | same basis as the row above for this screen or item |
| `screens[8].feedback.correct` | The vote ranks loans well but is not calibrated. | correct | same basis as the row above for this screen or item |
| `screens[8].feedback.generic` | Not quite right. Compare the mean vote with the default rate in each row. | correct | same basis as the row above for this screen or item |
| `screens[8].feedback.byKey.fine` | You read the share of trees as a probability. In the 0.1 to 0.3 row the vote says 0.19 and 9.6… | correct | same basis as the row above for this screen or item |
| `screens[8].explain.text` | Averaging trees that each saw different rows pulls the vote towards the middle. The order is r… | correct | same basis as the row above for this screen or item |
| `screens[9].prose` | Compute the vote yourself. Each tree in `forest.estimators_` is a fitted `DecisionTreeClassifi… | correct | Fully grown trees have pure leaves so each predict_proba row is 0 or 1 and the forest average equals the vote share (sklearn RandomForestClassifier.predict_proba docs). Checked in script l6.vote_share. |
| `screens[9].question` | Complete `rf_vote_fraction`: the share of trees voting 1 for the single row `x_query`. | correct | same basis as the row above for this screen or item |
| `screens[9].widget.how` | Check runs 5 hidden tests on loans from `make_loans(seed, n)` and one book where no loan defau… | correct | same basis as the row above for this screen or item |
| `screens[9].widget.solution` | solution code: return round(float(np.mean(votes)), 4) | correct | same basis as the row above for this screen or item |
| `screens[9].widget.tests[0]` | 5 hidden tests, expected values | correct | same basis as the row above for this screen or item |
| `screens[9].hints[0].text` | Loop over `forest.estimators_`. | correct | same basis as the row above for this screen or item |
| `screens[9].hints[1].text` | `tree.predict(x)` returns an array with one class; take `[0]`. | correct | same basis as the row above for this screen or item |
| `screens[9].hints[2].text` | `votes = [tree.predict(x)[0] for tree in forest.estimators_]`. | correct | same basis as the row above for this screen or item |
| `screens[9].feedback.correct` | For deep trees this share equals `forest.predict_proba(x)[0, 1]`. | correct | same basis as the row above for this screen or item |
| `screens[9].feedback.generic` | Some tests failed. Ask each tree in `forest.estimators_` for its class on `x`, then average. | correct | same basis as the row above for this screen or item |
| `screens[9].explain.text` | Deep trees have pure leaves, so each tree gives 0 or 1 and the forest's `predict_proba` equals… | correct | same basis as the row above for this screen or item |
| `screens[10].prose` | A credit desk scores 12,000 loans on 30 features. In its bagged trees, leverage wins every roo… | correct | 5/30 = 0.1667; slips sqrt(30)/30 = 0.1826, 1/30 = 0.0333, 25/30 = 0.8333; 200/6 = 33 trees (script l6.s10). |
| `screens[10].question` | With $m = \lfloor\sqrt{30}\rfloor = 5$, what share of root splits even have leverage on offer? | correct | same basis as the row above for this screen or item |
| `screens[10].widget.answer` | key = 0.1667 | correct | same basis as the row above for this screen or item |
| `screens[10].widget.accept` | $5/30 = 1/6 \approx 0.167$. | correct | same basis as the row above for this screen or item |
| `screens[10].widget.wrong[0]` | slip sqrt = 0.1826 | correct | same basis as the row above for this screen or item |
| `screens[10].widget.wrong[1]` | slip one = 0.0333 | correct | same basis as the row above for this screen or item |
| `screens[10].widget.wrong[2]` | slip miss = 0.8333 | correct | same basis as the row above for this screen or item |
| `screens[10].hints[0].text` | On the 8-feature book, 2 of 8 gave a chance of $2/8$. | correct | same basis as the row above for this screen or item |
| `screens[10].hints[1].text` | Each feature is equally likely to be among the 5 drawn. | correct | same basis as the row above for this screen or item |
| `screens[10].hints[2].text` | $5/30 = 0.167$. | correct | same basis as the row above for this screen or item |
| `screens[10].feedback.correct` | Five in six trees must start without leverage. | correct | same basis as the row above for this screen or item |
| `screens[10].feedback.generic` | Not quite right. A random 5 of 30 features includes any given one with chance $5/30$. | correct | same basis as the row above for this screen or item |
| `screens[10].feedback.byKey.sqrt` | You used $\sqrt{30} = 5.48$ before rounding down. scikit-learn uses 5 features. | correct | same basis as the row above for this screen or item |
| `screens[10].feedback.byKey.one` | $1/30$ is the chance for one feature on offer. Five are on offer. | correct | same basis as the row above for this screen or item |
| `screens[10].feedback.byKey.miss` | That is the share without leverage on offer. | correct | same basis as the row above for this screen or item |
| `screens[10].explain.text` | $5/30 = 0.167$, so about 33 of the 200 trees can start with leverage. The rest must find struc… | correct | same basis as the row above for this screen or item |
| `summary.ideas[0]` | The average of $B$ predictors with variance $\sigma^2$ and correlation $\rho$ has variance $\r… | correct | ESL eq. 15.1 and section 15.3 (recommended m: floor(sqrt p) classification, floor(p/3) regression). sklearn RandomForestRegressor default max_features=1.0 (docs, changed in 1.1). |
| `summary.ideas[1]` | A random forest lowers $\rho$ by offering each split only $m$ random features (`max_features`)… | correct | same basis as the row above for this screen or item |
| `summary.ideas[2]` | Forests need little tuning, but their vote share ranks well and is not a calibrated probabilit… | correct | same basis as the row above for this screen or item |
| `summary.formula.tex` | \operatorname{Var}\left(\bar X\right) = \rho\sigma^2 + \frac{(1 - \rho)\sigma^2}{B} | correct | same basis as the row above for this screen or item |
| `summary.formula.note` | More trees shrink the second term; only lower correlation shrinks the first. | correct | same basis as the row above for this screen or item |
| `summary.trap` | The share of trees voting default is not the probability of default: it is pulled towards 0.5.… | correct | same basis as the row above for this screen or item |
| `quiz[0].prose` | A colleague fits `RandomForestClassifier(max_features=None)` on 8 features and calls it an imp… | correct | max_features=None offers all features at each split, which is bagging (sklearn docs; ESL 15.2). |
| `quiz[0].question` | How does it differ from `BaggingClassifier(DecisionTreeClassifier())`? | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[0].text` | Hardly at all: every split sees every feature, so it is bagging | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[1].text` | It decorrelates the trees, so it is better | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[1].why` | Decorrelation comes from a small `max_features`. With `None` every split sees all 8. | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[2].text` | Its trees grow deeper | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[2].why` | Both grow deep trees by default. Depth is not the difference. | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[3].text` | It does not resample the rows | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[3].why` | A forest bootstraps the rows by default, exactly as bagging does. | correct | same basis as the row above for this screen or item |
| `quiz[0].feedback.correct` | $m = p$ is bagging. | correct | same basis as the row above for this screen or item |
| `quiz[0].feedback.generic` | Not quite right. Ask what is random inside each tree when `max_features=None`. | correct | same basis as the row above for this screen or item |
| `quiz[0].explain.text` | With every feature on offer, only the bootstrap rows differ between trees. That is bagging und… | correct | same basis as the row above for this screen or item |
| `quiz[1].prose` | A forest classifies loans on only 2 features, leverage and cover. scikit-learn's default is $m… | correct | int(sqrt(2)) = 1, so one feature is drawn per split and only its best threshold is searched (sklearn BestSplitter with max_features=1). |
| `quiz[1].question` | What happens at each split? | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[0].text` | The tree must split on one feature picked at random, best threshold or not | imprecise | "best threshold or not" reads as if the threshold may be poor; the tree still takes the best threshold on the drawn feature. Finding 17. |
| `quiz[1].widget.options[1].text` | It compares both features, as bagging would | correct | int(sqrt(2)) = 1, so one feature is drawn per split and only its best threshold is searched (sklearn BestSplitter with max_features=1). |
| `quiz[1].widget.options[1].why` | That is $m = 2$. With $m = 1$ there is no comparison to make. | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[2].text` | It always splits on leverage, the stronger feature | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[2].why` | The feature is drawn at random before the split looks at the data. | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[3].text` | It cannot split, since one feature is too few | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[3].why` | One feature is enough to split; the tree just takes the best threshold on it. | correct | same basis as the row above for this screen or item |
| `quiz[1].feedback.correct` | Half the splits use the weaker feature. | correct | same basis as the row above for this screen or item |
| `quiz[1].feedback.generic` | Not quite right. With $m = 1$, how many features does a split get to choose between? | correct | same basis as the row above for this screen or item |
| `quiz[1].explain.text` | With $m = 1$ the feature at each split is a coin flip. So half the splits use cover even where… | correct | same basis as the row above for this screen or item |
| `quiz[2].prose` | On book 9 we grew forests of depth-3 trees. Test accuracy: 0.7815 with $m = 1$, 0.792 with $m … | correct | Depth-3 forest accuracies refit in script l6.depth3. Lower m lowers correlation and raises each tree's bias: ESL 15.4.1 and 15.4.2. |
| `quiz[2].question` | Why does $m = 1$ fall behind $m = 2$ here? | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[0].text` | Each split is forced onto a random feature, and with only 3 levels the trees rarely reach leve… | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[1].text` | Its trees are too correlated | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[1].why` | $m = 1$ gives the least correlated trees of all. Their problem is that each one is weak. | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[2].text` | It overfits the 400 loans | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[2].why` | Depth-3 trees with random splits fit the data loosely. That is bias, not overfitting. | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[3].text` | It needs fewer trees | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[3].why` | More or fewer trees cannot repair trees that each split on the wrong features. | correct | same basis as the row above for this screen or item |
| `quiz[2].feedback.correct` | Too much randomness costs bias. | correct | same basis as the row above for this screen or item |
| `quiz[2].feedback.generic` | Not quite right. Ask how good one $m = 1$ tree of depth 3 can be. | correct | same basis as the row above for this screen or item |
| `quiz[2].explain.text` | Lower $m$ lowers $\rho$ but raises each tree's error. At $m = 1$ with shallow trees the second… | correct | same basis as the row above for this screen or item |
| `quiz[3].prose` | Fifty predictors each have variance 0.04, and any two have correlation 0.3. | correct | 0.3 x 0.04 + 0.7 x 0.04 / 50 = 0.01256; sigma^2 / B = 0.0008; floor 0.012; saving from 100 predictors 0.00028. |
| `quiz[3].question` | What is the variance of their average? | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.answer` | key = 0.01256 | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.accept` | 0.01256: $0.3 \times 0.04 + 0.7 \times 0.04/50 = 0.012 + 0.00056$. | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.wrong[0]` | slip ind = 0.0008 | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.wrong[1]` | slip floor = 0.012 | correct | same basis as the row above for this screen or item |
| `quiz[3].feedback.correct` | The floor, 0.012, is almost all of it. | correct | same basis as the row above for this screen or item |
| `quiz[3].feedback.generic` | Not quite right. Use $\rho\sigma^2 + (1 - \rho)\sigma^2/B$. | correct | same basis as the row above for this screen or item |
| `quiz[3].feedback.byKey.ind` | That is $\sigma^2/B$, which assumes independence. Add the floor $\rho\sigma^2 = 0.012$. | correct | same basis as the row above for this screen or item |
| `quiz[3].feedback.byKey.floor` | 0.012 is the floor alone. Add $(1 - \rho)\sigma^2/B = 0.00056$. | correct | same basis as the row above for this screen or item |
| `quiz[3].explain.text` | $0.3 \times 0.04 = 0.012$ and $0.7 \times 0.04 / 50 = 0.00056$, total 0.01256. Doubling to 100… | correct | same basis as the row above for this screen or item |

## l7-out-of-bag.json

| JSON path | Claim | Verdict | Basis |
|---|---|---|---|
| `objectives[0]` | Estimate test error from the samples each tree left out. | correct | Restates screens 1 to 9; ESL 15.3.1; (1 - 1/e)^B. |
| `objectives[1]` | Recognise when out-of-bag error flatters, and when a walk-forward test is still required. | correct | same basis as the row above for this screen or item |
| `screens[0].prose` | A forest of 4 trees grew on a book of 6 loans. Each number counts how often a tree's bootstrap… | correct | Recount of the 4 x 6 draw table: every tree's column sums to 6 draws; the eight zeros and the eight ones listed match (script l7.s0). Out-of-bag definition: Breiman (1996b) Out-of-bag estimation; ESL 15.3.1. |
| `screens[0].canvas.state.caption` | How many times each tree's resample drew each loan | correct | same basis as the row above for this screen or item |
| `screens[0].question` | Tap every cell where a tree never saw the loan. | correct | same basis as the row above for this screen or item |
| `screens[0].widget.answer` | key = ["r0c2", "r0c4", "r1c1", "r2c3", "r3c2", "r4c1", "r4c4", "r5c3"] | correct | same basis as the row above for this screen or item |
| `screens[0].widget.wrong[0]` | slip ones = ["r0c3", "r1c2", "r1c3", "r2c1", "r2c4", "r3c1", "r3c4", "r4c2"] | correct | same basis as the row above for this screen or item |
| `screens[0].hints[0].text` | Look for the zeros. | correct | same basis as the row above for this screen or item |
| `screens[0].hints[1].text` | Loan 1 was never drawn by trees 2 and 4. | correct | same basis as the row above for this screen or item |
| `screens[0].hints[2].text` | There are 8 zeros: two in each tree's column. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.correct` | 8 of the 24 cells, a third: close to the 36.8% we expect. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.generic` | Not quite right. Tap exactly the cells that hold 0. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.byKey.r0c1` | That tree drew this loan at least once, so it saw it. Tap only the zeros. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.byKey.r0c3` | That tree drew this loan at least once, so it saw it. Tap only the zeros. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.byKey.r1c2` | That tree drew this loan at least once, so it saw it. Tap only the zeros. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.byKey.r1c3` | That tree drew this loan at least once, so it saw it. Tap only the zeros. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.byKey.r1c4` | That tree drew this loan at least once, so it saw it. Tap only the zeros. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.byKey.r2c1` | That tree drew this loan at least once, so it saw it. Tap only the zeros. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.byKey.r2c2` | That tree drew this loan at least once, so it saw it. Tap only the zeros. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.byKey.r2c4` | That tree drew this loan at least once, so it saw it. Tap only the zeros. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.byKey.r3c1` | That tree drew this loan at least once, so it saw it. Tap only the zeros. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.byKey.r3c3` | That tree drew this loan at least once, so it saw it. Tap only the zeros. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.byKey.r3c4` | That tree drew this loan at least once, so it saw it. Tap only the zeros. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.byKey.r4c2` | That tree drew this loan at least once, so it saw it. Tap only the zeros. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.byKey.r4c3` | That tree drew this loan at least once, so it saw it. Tap only the zeros. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.byKey.r5c1` | That tree drew this loan at least once, so it saw it. Tap only the zeros. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.byKey.r5c2` | That tree drew this loan at least once, so it saw it. Tap only the zeros. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.byKey.r5c4` | That tree drew this loan at least once, so it saw it. Tap only the zeros. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.byKey.ones` | You tapped the loans drawn once. A tree that drew a loan once still learned from it. | correct | same basis as the row above for this screen or item |
| `screens[0].explain.text` | Each tree left 2 of the 6 loans out. Those trees never learned from those loans, so their pred… | correct | same basis as the row above for this screen or item |
| `screens[1].prose` | Predict each loan using only its out-of-bag trees, the ones that never saw it. Here are their … | correct | OOB trees per loan read from the zeros (1: T2, T4; 2: T1; 3: T3; 4: T2; 5: T1, T4; 6: T3). Majority votes 1, 0, 0, 0, 1, 1 against outcomes 1, 0, 1, 0, 0, 1: loans 3 and 5 wrong, 2/6 (script l7.s1). OOB error definition: ESL 15.3.1. |
| `screens[1].question` | Fill in each loan's OOB prediction, then the OOB error. | correct | same basis as the row above for this screen or item |
| `screens[1].widget.rows[0][3].answer` | key = 1 | correct | same basis as the row above for this screen or item |
| `screens[1].widget.rows[1][3].answer` | key = 0 | correct | same basis as the row above for this screen or item |
| `screens[1].widget.rows[2][3].answer` | key = 0 | correct | same basis as the row above for this screen or item |
| `screens[1].widget.rows[3][3].answer` | key = 0 | correct | same basis as the row above for this screen or item |
| `screens[1].widget.rows[4][3].answer` | key = 1 | correct | same basis as the row above for this screen or item |
| `screens[1].widget.rows[5][3].answer` | key = 1 | correct | same basis as the row above for this screen or item |
| `screens[1].widget.rows[6][3].answer` | key = 0.3333 | correct | same basis as the row above for this screen or item |
| `screens[1].hints[0].text` | A loan's OOB prediction is the majority of its OOB trees' votes. | correct | same basis as the row above for this screen or item |
| `screens[1].hints[1].text` | Loan 3 has one OOB tree, and it votes 0. | correct | same basis as the row above for this screen or item |
| `screens[1].hints[2].text` | Predictions: 1, 0, 0, 0, 1, 1. Loans 3 and 5 are wrong, so the error is $2/6$. | correct | same basis as the row above for this screen or item |
| `screens[1].feedback.correct` | Loans 3 and 5 are misjudged: an OOB error of $2/6 = 0.333$. | correct | same basis as the row above for this screen or item |
| `screens[1].feedback.generic` | Not quite right. Use only the listed trees' votes, then count the loans where the prediction d… | correct | same basis as the row above for this screen or item |
| `screens[1].explain.text` | Loan 3's one OOB tree voted 0 though it defaulted; loan 5's two OOB trees voted 1 though it re… | correct | same basis as the row above for this screen or item |
| `screens[2].prose` | Now the real book: the 400 loans of book 9 and a forest with `oob_score=True`. The dashed line… | correct | OOB and test error by B refit with sklearn 1.6.1 RandomForestClassifier(oob_score=True, random_state=0) on make_loans(9, 400) (script l7.oob_curve): B = 5 figures, loans with no OOB tree, level near 0.23 for B >= 75. Each row is out of bag for about 36.8% of trees. |
| `screens[2].canvas.derive.caption` | $B = {{B}}$: OOB error {{fixed(o[B - 1], 4)}}, test error {{fixed(t[B - 1], 4)}}; loans with n… | correct | same basis as the row above for this screen or item |
| `screens[2].question` | Why is the OOB error so high when $B$ is small? | correct | same basis as the row above for this screen or item |
| `screens[2].widget.options[0].text` | Each loan is judged by only the trees that missed it, about 37% of $B$, and some loans by none | correct | same basis as the row above for this screen or item |
| `screens[2].widget.options[1].text` | Small forests overfit, and the OOB error catches it | correct | same basis as the row above for this screen or item |
| `screens[2].widget.options[1].why` | The test line falls too, but far less. The OOB line starts higher because each loan's vote use… | correct | same basis as the row above for this screen or item |
| `screens[2].widget.options[2].text` | The OOB rows leak into training when $B$ is small | correct | same basis as the row above for this screen or item |
| `screens[2].widget.options[2].why` | No tree ever grades a loan it saw, at any $B$. Count the trees in each loan's OOB vote instead. | correct | same basis as the row above for this screen or item |
| `screens[2].widget.options[3].text` | It is noise, and would be just as high at $B = 150$ | correct | same basis as the row above for this screen or item |
| `screens[2].widget.options[3].why` | Slide to 150: it settles near 0.23. The high start has a cause. | correct | same basis as the row above for this screen or item |
| `screens[2].hints[0].text` | At $B = 5$, how many trees vote on a typical loan's OOB prediction? | correct | same basis as the row above for this screen or item |
| `screens[2].hints[1].text` | Read the caption: how many loans have no OOB tree at $B = 5$? | correct | same basis as the row above for this screen or item |
| `screens[2].hints[2].text` | About $0.37 \times 5 \approx 2$ trees vote per loan, and 36 loans get no vote at all. | correct | same basis as the row above for this screen or item |
| `screens[2].feedback.correct` | The OOB vote is a small forest until $B$ is large. | correct | same basis as the row above for this screen or item |
| `screens[2].feedback.generic` | Not quite right. Count how many trees vote on each loan's OOB prediction. | correct | same basis as the row above for this screen or item |
| `screens[2].explain.text` | An OOB vote uses about 37% of the trees, so at $B = 5$ it is a vote of about 2. It settles nea… | correct | same basis as the row above for this screen or item |
| `screens[3].prose` | With 5 trees, a loan gets no OOB prediction if all 5 resamples drew it. scikit-learn then warn… | correct | sklearn 1.6.1 _forest.py _compute_oob_predictions: warns "Some inputs do not have OOB scores", leaves a zero row, and accuracy uses argmax, i.e. class 0; confirmed in script l7.no_oob_rows. 0.632^5 = 0.1008; slips 0.368^5 = 0.0068 and 0.899; 0.632^50 = 1.1e-10. |
| `screens[3].question` | What is the chance a given loan is drawn by all 5 resamples? | correct | same basis as the row above for this screen or item |
| `screens[3].widget.answer` | key = 0.101 | correct | same basis as the row above for this screen or item |
| `screens[3].widget.accept` | About 0.101: $0.632^5$. Expect about 40 of 400 loans; this forest had 36. | correct | same basis as the row above for this screen or item |
| `screens[3].widget.wrong[0]` | slip oob5 = 0.0068 | correct | same basis as the row above for this screen or item |
| `screens[3].widget.wrong[1]` | slip lin = 0.632 | correct | same basis as the row above for this screen or item |
| `screens[3].widget.wrong[2]` | slip miss = 0.899 | correct | same basis as the row above for this screen or item |
| `screens[3].hints[0].text` | One resample draws a given loan with probability about 0.632. | correct | same basis as the row above for this screen or item |
| `screens[3].hints[1].text` | The 5 resamples are independent, so multiply. | correct | same basis as the row above for this screen or item |
| `screens[3].hints[2].text` | $0.632^5 \approx 0.101$. | correct | same basis as the row above for this screen or item |
| `screens[3].feedback.correct` | About one loan in ten has no honest vote at $B = 5$. | correct | same basis as the row above for this screen or item |
| `screens[3].feedback.generic` | Not quite right. Multiply the chance of being drawn, 0.632, five times. | correct | same basis as the row above for this screen or item |
| `screens[3].feedback.byKey.oob5` | $0.368^5$ is the chance every tree missed it. We need every tree to have drawn it. | correct | same basis as the row above for this screen or item |
| `screens[3].feedback.byKey.lin` | 0.632 is for one resample. All 5 must draw it. | correct | same basis as the row above for this screen or item |
| `screens[3].feedback.byKey.miss` | That is the chance the loan has at least one OOB tree. | correct | same basis as the row above for this screen or item |
| `screens[3].explain.text` | $0.632^5 = 0.101$, so about 40 of 400 loans have no OOB vote; this forest had 36. Scoring them… | correct | same basis as the row above for this screen or item |
| `screens[4].prose` | Build the out-of-bag matrix: row $i$, column $b$ is `True` when tree $b$ never drew row $i$. U… | correct | Expected masks and counts reproduced with NumPy default_rng (script l7.s4) and by the page grader. 7351 / 20000 = 36.76%; 1/e = 36.79%. |
| `screens[4].canvas.state.caption` | `oob_mask(6, 4, 0)`. Rows 3 and 5 are in every resample, so they have no OOB tree. | correct | same basis as the row above for this screen or item |
| `screens[4].question` | Complete `oob_mask(n, B, seed)`. | correct | same basis as the row above for this screen or item |
| `screens[4].widget.how` | Check runs 6 hidden tests. The matrices must match exactly, so draw each tree's indices in tur… | correct | same basis as the row above for this screen or item |
| `screens[4].widget.solution` | solution code: return mask | correct | same basis as the row above for this screen or item |
| `screens[4].widget.tests[0]` | 6 hidden tests, expected values | correct | same basis as the row above for this screen or item |
| `screens[4].hints[0].text` | `np.isin(np.arange(n), idx)` is `True` for rows that were drawn. | correct | same basis as the row above for this screen or item |
| `screens[4].hints[1].text` | Out of bag is the opposite: negate it with `~`. | correct | same basis as the row above for this screen or item |
| `screens[4].hints[2].text` | `mask[:, b] = ~np.isin(np.arange(n), idx)`. | correct | same basis as the row above for this screen or item |
| `screens[4].feedback.correct` | On 400 rows and 50 trees, 7,351 of the 20,000 cells are out of bag: 36.76%. | correct | same basis as the row above for this screen or item |
| `screens[4].feedback.generic` | Some tests failed. Mark the rows that are not in `idx`, and draw the trees' indices in order f… | correct | same basis as the row above for this screen or item |
| `screens[4].explain.text` | The share of `True` cells is 36.76%, close to $e^{-1}$, which is 36.79%. With 5 trees, 38 of 4… | correct | same basis as the row above for this screen or item |
| `screens[5].prose` | Now score a small ensemble yourself. Grow depth-3 trees on each resample, add each tree's $P(\… | correct | Expected errors reproduced with sklearn 1.6.1 (script l7.s5) and by the page grader. OOB aggregation by averaging probabilities over out-of-bag trees: sklearn _forest.py. |
| `screens[5].question` | Complete `oob_error_by_hand(X, y, B, seed)`, rounded to 4 places. | correct | same basis as the row above for this screen or item |
| `screens[5].widget.how` | Check runs 5 hidden tests on loans from `make_loans(seed, n)`, which is already defined. Each … | correct | same basis as the row above for this screen or item |
| `screens[5].widget.solution` | solution code: return round(float(np.mean(pred != y[seen])), 4) | correct | same basis as the row above for this screen or item |
| `screens[5].widget.tests[0]` | 5 hidden tests, expected values | correct | same basis as the row above for this screen or item |
| `screens[5].hints[0].text` | `tree.predict_proba(X[out])` has a column for each class. | correct | same basis as the row above for this screen or item |
| `screens[5].hints[1].text` | Divide each seen row's total by its count before comparing with 0.5. Rows 3 and 5 here would b… | correct | same basis as the row above for this screen or item |
| `screens[5].hints[2].text` | `total[out] += tree.predict_proba(X[out])[:, 1]` and `pred = (total[seen] / count[seen] > 0.5)… | correct | same basis as the row above for this screen or item |
| `screens[5].feedback.correct` | Fifty depth-3 trees on book 9 give an OOB error of 0.2325. | correct | same basis as the row above for this screen or item |
| `screens[5].feedback.generic` | Some tests failed. Add column 1 of `predict_proba` to the OOB rows, then average by `count` ov… | correct | same basis as the row above for this screen or item |
| `screens[5].explain.text` | With 3 trees on 200 loans, rows in all three resamples are skipped, so the 0.255 rests on fewe… | imprecise | The function skips rows with no OOB tree; sklearn scores them as class 0 (0.6375 against 0.6566 at B = 5; script l7.s5_skip). Finding 12. |
| `screens[6].prose` | Does the free estimate agree with the paid one? For four values of $m$ we scored 100-tree fore… | correct | OOB and 5-fold CV accuracies for m = 1, 2, 4, 8 refit (script l7.oob_vs_cv). Gaps 0.0225, 0, 0.005, 0.005. Standard error sqrt(0.77 x 0.23 / 400) = 0.021. OOB error is close to N-fold CV error: ESL 15.3.1. |
| `screens[6].question` | What is the largest gap between OOB and CV accuracy? | correct | same basis as the row above for this screen or item |
| `screens[6].widget.answer` | key = 0.0225 | correct | same basis as the row above for this screen or item |
| `screens[6].widget.accept` | 0.0225, at $m = 1$: $0.765 - 0.7425$. | correct | same basis as the row above for this screen or item |
| `screens[6].widget.wrong[0]` | slip m8 = 0.005 | correct | same basis as the row above for this screen or item |
| `screens[6].widget.wrong[1]` | slip zero = 0 | correct | same basis as the row above for this screen or item |
| `screens[6].hints[0].text` | Subtract the two bars in each pair. | correct | same basis as the row above for this screen or item |
| `screens[6].hints[1].text` | Most pairs differ by half a point or less. One differs more. | correct | same basis as the row above for this screen or item |
| `screens[6].hints[2].text` | At $m = 1$: $0.765 - 0.7425 = 0.0225$. | correct | same basis as the row above for this screen or item |
| `screens[6].feedback.correct` | About 2 points at most, inside the noise of a 400-loan estimate. | correct | same basis as the row above for this screen or item |
| `screens[6].feedback.generic` | Not quite right. Find the pair of bars that differ most and subtract. | correct | same basis as the row above for this screen or item |
| `screens[6].feedback.byKey.m8` | That is the gap at $m = 8$. Check $m = 1$. | correct | same basis as the row above for this screen or item |
| `screens[6].feedback.byKey.zero` | They match at $m = 2$ only. Check the other pairs. | correct | same basis as the row above for this screen or item |
| `screens[6].explain.text` | The gaps are 0.0225, 0, 0.005 and 0.005. An accuracy on 400 loans has a standard error near 0.… | correct | same basis as the row above for this screen or item |
| `screens[7].prose` | Compute both numbers for one forest setting. `oob_score=True` makes the forest store `.oob_sco… | correct | Expected pairs reproduced with sklearn 1.6.1 (script l7.oob_vs_cv) and by the page grader. |
| `screens[7].question` | Complete `rf_oob_vs_cv(X, y, n_estimators)` so it returns `(oob_acc, cv_acc)`, each rounded to… | correct | same basis as the row above for this screen or item |
| `screens[7].widget.how` | Check runs 3 hidden tests on loans from `make_loans(seed, n)`, which is already defined. Each … | correct | same basis as the row above for this screen or item |
| `screens[7].widget.solution` | solution code: return round(float(forest.oob_score_), 4), round(float(cv), 4) | correct | same basis as the row above for this screen or item |
| `screens[7].widget.tests[0]` | 3 hidden tests, expected values | correct | same basis as the row above for this screen or item |
| `screens[7].hints[0].text` | Two models with the same settings: one fitted with `oob_score=True`, one handed to `cross_val_… | correct | same basis as the row above for this screen or item |
| `screens[7].hints[1].text` | `cross_val_score` returns five accuracies; take their mean. | correct | same basis as the row above for this screen or item |
| `screens[7].hints[2].text` | `forest = RandomForestClassifier(n_estimators=n_estimators, oob_score=True, random_state=0).fi… | correct | same basis as the row above for this screen or item |
| `screens[7].feedback.correct` | The two estimates land within a couple of points of each other. | correct | same basis as the row above for this screen or item |
| `screens[7].feedback.generic` | Some tests failed. Fit one forest with `oob_score=True` on all of `X`, and pass a fresh forest… | correct | same basis as the row above for this screen or item |
| `screens[7].explain.text` | On 300 loans OOB says 0.7833 and CV says 0.8033, two points apart. For rows that are exchangea… | correct | same basis as the row above for this screen or item |
| `screens[8].prose` | A researcher predicts whether the next 10 days' return is positive from past returns and volat… | correct | Monte Carlo in script l7.ts_oob: pure-noise returns, 10-day forward sign label, features from past returns and volatility; OOB accuracy far above 0.5 and walk-forward near 0.5. Sign correlation of two 10-day sums sharing 9 days: (2/pi) arcsin(0.9) = 0.713. Leakage from overlapping labels: Lopez de Prado (2018) Advances in Financial Machine Learning ch. 4 and 7. |
| `screens[8].question` | Why is the OOB score so high? | correct | same basis as the row above for this screen or item |
| `screens[8].widget.options[0].text` | Each OOB day's trees saw its neighbours, which share almost the same features and label | correct | same basis as the row above for this screen or item |
| `screens[8].widget.options[1].text` | The features carry a real signal that the walk-forward test missed | correct | same basis as the row above for this screen or item |
| `screens[8].widget.options[1].why` | The returns were generated as pure noise. Nothing in the past predicts the next 10 days. | correct | same basis as the row above for this screen or item |
| `screens[8].widget.options[2].text` | Too few trees, so some days had no OOB vote | correct | same basis as the row above for this screen or item |
| `screens[8].widget.options[2].why` | Too few trees push OOB accuracy down, not up. This forest has 100 trees. | correct | same basis as the row above for this screen or item |
| `screens[8].widget.options[3].text` | It is fine: OOB rows were never seen by their trees | correct | same basis as the row above for this screen or item |
| `screens[8].widget.options[3].why` | The day itself was not seen, but days 1 and 2 either side were. With 10-day labels they are ne… | correct | same basis as the row above for this screen or item |
| `screens[8].hints[0].text` | Consecutive days' labels overlap in 9 of their 10 days. | correct | same basis as the row above for this screen or item |
| `screens[8].hints[1].text` | A tree that saw day 151 and day 153 knows a lot about day 152. | correct | same basis as the row above for this screen or item |
| `screens[8].hints[2].text` | Neighbouring days are near duplicates. OOB treats rows as independent, so the leak goes unnoti… | correct | same basis as the row above for this screen or item |
| `screens[8].feedback.correct` | OOB assumes the rows are exchangeable; days are not. | correct | same basis as the row above for this screen or item |
| `screens[8].feedback.generic` | Not quite right. Ask what a tree knows about a day it did not draw. | correct | same basis as the row above for this screen or item |
| `screens[8].feedback.byKey.fine` | The day was out of bag, but its neighbours were in. Overlapping labels make them near copies, … | correct | same basis as the row above for this screen or item |
| `screens[8].explain.text` | Labels on consecutive days share 9 of 10 future returns; their correlation here is 0.73. A tre… | correct | same basis as the row above for this screen or item |
| `screens[9].prose` | Here is what `oob_score=True` does, which you just did by hand. Put the steps in the order the… | correct | Order of sklearn's fit with oob_score=True (_forest.py). OOB uses about B/e trees per row and tends to overestimate error: Breiman (1996b); Bylander (2002) Estimating generalization error on two-class datasets using out-of-bag estimates. |
| `screens[9].question` | Put the steps in order. | correct | same basis as the row above for this screen or item |
| `screens[9].widget.lines[0].text` | For each tree, draw a bootstrap sample of the $n$ rows and record which rows it left out | correct | same basis as the row above for this screen or item |
| `screens[9].widget.lines[1].text` | Grow the tree on its sample only | correct | same basis as the row above for this screen or item |
| `screens[9].widget.lines[2].text` | For each row, average the predictions of the trees that left it out | correct | same basis as the row above for this screen or item |
| `screens[9].widget.lines[3].text` | Report the share of rows whose OOB prediction matches the label, skipping or flagging rows wit… | correct | same basis as the row above for this screen or item |
| `screens[9].widget.answer` | key = ["boot", "fit", "vote", "score"] | correct | same basis as the row above for this screen or item |
| `screens[9].hints[0].text` | Nothing can be out of bag before the sample is drawn. | correct | same basis as the row above for this screen or item |
| `screens[9].hints[1].text` | The votes need every tree grown first. | correct | same basis as the row above for this screen or item |
| `screens[9].hints[2].text` | Sample, grow, vote, score. | correct | same basis as the row above for this screen or item |
| `screens[9].feedback.correct` | One fit gives every row a prediction from trees that never saw it. | correct | same basis as the row above for this screen or item |
| `screens[9].feedback.generic` | Not quite right. Draw, grow, collect the votes, then score. | correct | same basis as the row above for this screen or item |
| `screens[9].feedback.byKey.vote` | The OOB vote needs the trees grown first. | correct | same basis as the row above for this screen or item |
| `screens[9].feedback.byKey.score` | Scoring is last: it needs every row's OOB prediction. | correct | same basis as the row above for this screen or item |
| `screens[9].explain.text` | Each row's OOB prediction comes from about 37% of the trees, a smaller forest than the one you… | correct | same basis as the row above for this screen or item |
| `screens[10].prose` | A credit desk has 2018 to 2023 for building and locks 2024 as its final test. It tunes depth a… | correct | OOB and K-fold assume exchangeable rows; grouped or time-clustered rows need time-ordered validation: Lopez de Prado (2018) ch. 7; ESL 7.10.2 on leakage. |
| `screens[10].question` | Before the model trades, what should the desk still do? | correct | same basis as the row above for this screen or item |
| `screens[10].widget.options[0].text` | Run a walk-forward test by issue month, since loans close in time are not exchangeable | correct | same basis as the row above for this screen or item |
| `screens[10].widget.options[1].text` | Nothing: OOB is a fair test, and 2024 stays locked anyway | correct | same basis as the row above for this screen or item |
| `screens[10].widget.options[1].why` | OOB is fair for exchangeable rows. Loans from the same month share conditions, so OOB flatters… | correct | same basis as the row above for this screen or item |
| `screens[10].widget.options[2].text` | Swap OOB for shuffled 5-fold CV, which is more careful | correct | same basis as the row above for this screen or item |
| `screens[10].widget.options[2].why` | Shuffled folds have the same leak: neighbours in time land in training. Only time-ordered spli… | correct | same basis as the row above for this screen or item |
| `screens[10].widget.options[3].text` | Open 2024 now to choose between the top two settings | correct | same basis as the row above for this screen or item |
| `screens[10].widget.options[3].why` | That spends the locked test on tuning. Choose by time-ordered validation inside 2018 to 2023, … | correct | same basis as the row above for this screen or item |
| `screens[10].hints[0].text` | What made OOB fail on the daily returns? | correct | same basis as the row above for this screen or item |
| `screens[10].hints[1].text` | Here, loans close in time share information too. | correct | same basis as the row above for this screen or item |
| `screens[10].hints[2].text` | Use OOB for a quick first pass, then confirm with splits that respect time. | correct | same basis as the row above for this screen or item |
| `screens[10].feedback.correct` | OOB for speed; walk-forward for the decision. | correct | same basis as the row above for this screen or item |
| `screens[10].feedback.generic` | Not quite right. Ask whether loans issued in the same month are independent of each other. | correct | same basis as the row above for this screen or item |
| `screens[10].explain.text` | OOB chose depth None and $m = 2$ at no cost, and kept 2024 untouched. But loans issued togethe… | correct | same basis as the row above for this screen or item |
| `summary.ideas[0]` | Each tree leaves out about 36.8% of the rows. Predicting each row from only the trees that mis… | correct | Restates screens 1 to 9; ESL 15.3.1; (1 - 1/e)^B. |
| `summary.ideas[1]` | OOB error settles once there are enough trees and agrees with $k$-fold CV on exchangeable rows… | correct | same basis as the row above for this screen or item |
| `summary.ideas[2]` | On time-ordered data a row's OOB trees saw its neighbours, so OOB flatters; returns data still… | correct | same basis as the row above for this screen or item |
| `summary.formula.tex` | P(\text{no OOB tree}) \approx (1 - e^{-1})^{B} = 0.632^{B} | correct | same basis as the row above for this screen or item |
| `summary.formula.note` | About 10% of rows at $B = 5$; negligible by $B = 50$. | correct | same basis as the row above for this screen or item |
| `summary.trap` | Reporting OOB accuracy on daily returns as if it were a walk-forward result: neighbouring days… | correct | same basis as the row above for this screen or item |
| `quiz[0].prose` | A forest of 200 trees grows on 1,000 loans. | correct | 200 x 0.368 = 73.6; in-bag 126.4. |
| `quiz[0].question` | About how many trees are out of bag for a given loan? | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.answer` | key = 73.6 | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.accept` | About 74: $200 \times 0.368$. | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.wrong[0]` | slip in = 126.4 | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.wrong[1]` | slip half = 100 | correct | same basis as the row above for this screen or item |
| `quiz[0].feedback.correct` | About 74 trees vote on each loan's OOB prediction. | correct | same basis as the row above for this screen or item |
| `quiz[0].feedback.generic` | Not quite right. Each tree misses a loan with probability about 0.368. | correct | same basis as the row above for this screen or item |
| `quiz[0].feedback.byKey.in` | That counts the trees that drew the loan. We want the ones that missed it. | correct | same basis as the row above for this screen or item |
| `quiz[0].feedback.byKey.half` | The chance of missing is $e^{-1} \approx 0.368$, not a half. | correct | same basis as the row above for this screen or item |
| `quiz[0].explain.text` | $200 \times 0.368 \approx 74$. The OOB vote is a forest of about 74 trees, which is why it run… | correct | same basis as the row above for this screen or item |
| `quiz[1].prose` | A colleague asks why OOB error is not just training error under another name. | correct | OOB predictions use only trees not trained on the row: ESL 15.3.1. Forest training error is near 0 for fully grown trees. |
| `quiz[1].question` | What is the best answer? | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[0].text` | Each row is predicted only by trees that never trained on it | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[1].text` | It is training error measured on a random subset of rows | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[1].why` | Every row gets an OOB prediction. What changes is which trees make it. | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[2].text` | OOB uses shallower trees | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[2].why` | The trees are the forest's own; only the votes are restricted. | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[3].text` | It is the same as training error, but faster | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[3].why` | Training error of deep trees is near 0. OOB error on book 9 was about 0.23. | correct | same basis as the row above for this screen or item |
| `quiz[1].feedback.correct` | That is the whole trick. | correct | same basis as the row above for this screen or item |
| `quiz[1].feedback.generic` | Not quite right. Ask which trees vote on each row. | correct | same basis as the row above for this screen or item |
| `quiz[1].explain.text` | Training error grades a row with trees that memorised it. OOB grades it with trees that never … | correct | same basis as the row above for this screen or item |
| `quiz[2].prose` | A forest of 3 trees grows on 500 rows with `oob_score=True`. | correct | 500 x 0.632^3 = 126.2; slips 500 x 0.368^3 = 24.9 and 500 x 0.632 = 316. Class-0 scoring as in screen 4 (script l7.no_oob_rows). |
| `quiz[2].question` | About how many rows have no OOB prediction? | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.answer` | key = 126 | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.accept` | About 126: $500 \times 0.632^3 = 500 \times 0.253$. | wrong | Same printed chain: 0.632^3 = 0.252, not 0.253 (script print.l7.q2). Finding 20. |
| `quiz[2].widget.wrong[0]` | slip miss = 25 | correct | 500 x 0.632^3 = 126.2; slips 500 x 0.368^3 = 24.9 and 500 x 0.632 = 316. Class-0 scoring as in screen 4 (script l7.no_oob_rows). |
| `quiz[2].widget.wrong[1]` | slip one = 316 | correct | same basis as the row above for this screen or item |
| `quiz[2].feedback.correct` | A quarter of the rows get no honest vote, and scikit-learn scores them as class 0. | correct | same basis as the row above for this screen or item |
| `quiz[2].feedback.generic` | Not quite right. A row needs every one of the 3 trees to have drawn it. | correct | same basis as the row above for this screen or item |
| `quiz[2].feedback.byKey.miss` | $0.368^3$ is the chance all three missed it. We need all three to have drawn it. | correct | same basis as the row above for this screen or item |
| `quiz[2].feedback.byKey.one` | That uses one tree. All three must draw the row. | correct | same basis as the row above for this screen or item |
| `quiz[2].explain.text` | $0.632^3 = 0.253$, so about 126 of 500 rows. scikit-learn warns and scores them as class 0, wh… | wrong | 0.632^3 = 0.2524, which prints as 0.252; 0.253 is (1 - 1/e)^3 (script print.l7.q2). Finding 20. |
| `quiz[3].prose` | Labels are 20-day forward returns, one row per day, so neighbouring rows share 19 of 20 days. … | correct | Overlapping labels leak through neighbouring rows; walk-forward with a gap of at least the label horizon: Lopez de Prado (2018) ch. 7 (purging and embargo). |
| `quiz[3].question` | What should you conclude? | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[0].text` | Nothing yet: overlapping labels leak through neighbours, so run a walk-forward test with a gap | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[1].text` | The signal is strong enough to trade | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[1].why` | OOB on overlapping labels is inflated; on pure noise it scored 0.77. | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[2].text` | Grow more trees to make the estimate reliable | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[2].why` | More trees steady the OOB estimate but do not remove the leak. | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[3].text` | Confirm with shuffled 10-fold CV | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[3].why` | Shuffled folds leak in the same way. The split must respect time. | correct | same basis as the row above for this screen or item |
| `quiz[3].feedback.correct` | Time-ordered data needs time-ordered tests. | correct | same basis as the row above for this screen or item |
| `quiz[3].feedback.generic` | Not quite right. Ask what a day's OOB trees know about it. | correct | same basis as the row above for this screen or item |
| `quiz[3].explain.text` | Each OOB row's trees saw its neighbours, near copies of it. Walk forward, with a gap at least … | correct | same basis as the row above for this screen or item |

## l8-which-features.json

| JSON path | Claim | Verdict | Basis |
|---|---|---|---|
| `objectives[0]` | Compare impurity importance with permutation importance. | correct | Restates screens 1 to 9 with the same sources. |
| `objectives[1]` | Read correlated features, partial dependence and the limits of importance. | correct | same basis as the row above for this screen or item |
| `screens[0].prose` | In a tree, each split lowers the weighted Gini impurity, as in lesson 2. One way to rank featu… | correct | Mean decrease in impurity: Breiman et al. (1984) section 5.3; ESL eq. 10.42 to 10.43; sklearn feature_importances_ (normalised per tree, averaged, sums to 1). Shares 0.667, 0.222, 0.111; slips 0.12, 1/3 and 0.12/0.04 = 3 (script l8.s0). |
| `screens[0].canvas.state.caption` | Drop in weighted Gini: leverage split 0.120, cover split 0.040, loan_id split 0.020 | correct | same basis as the row above for this screen or item |
| `screens[0].question` | What share of the tree's total drop belongs to leverage? | correct | same basis as the row above for this screen or item |
| `screens[0].widget.answer` | key = 0.6667 | correct | same basis as the row above for this screen or item |
| `screens[0].widget.accept` | $0.120/0.180 = 2/3 \approx 0.667$. | correct | same basis as the row above for this screen or item |
| `screens[0].widget.wrong[0]` | slip raw = 0.12 | correct | same basis as the row above for this screen or item |
| `screens[0].widget.wrong[1]` | slip third = 0.3333 | correct | same basis as the row above for this screen or item |
| `screens[0].widget.wrong[2]` | slip ratio = 3 | correct | same basis as the row above for this screen or item |
| `screens[0].hints[0].text` | Add the three drops first. | correct | same basis as the row above for this screen or item |
| `screens[0].hints[1].text` | The total is $0.120 + 0.040 + 0.020$. | correct | same basis as the row above for this screen or item |
| `screens[0].hints[2].text` | $0.120 / 0.180 = 0.667$. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.correct` | Two thirds of the credit goes to leverage. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.generic` | Not quite right. Divide leverage's drop by the sum of all three. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.byKey.raw` | 0.120 is leverage's drop. Divide by the total, 0.180, to get its share. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.byKey.third` | That gives each of the three splits equal credit. Weight them by their drops. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.byKey.ratio` | That compares leverage with cover only. Divide by the total of all three. | correct | same basis as the row above for this screen or item |
| `screens[0].explain.text` | $0.120/0.180 = 0.667$; cover gets 0.222 and loan_id 0.111. This is **impurity importance**: a … | correct | same basis as the row above for this screen or item |
| `screens[1].prose` | A forest of 100 trees on 400 loans. Left: impurity importance. Right: shuffle one column of 2,… | correct | Both charts refit with sklearn 1.6.1 on make_book(1, 400), 100 trees, scored on make_book(2, 2000) (script l8.charts): impurity shares, base accuracy, permutation drops and the two rank orders. Impurity importance favours many-valued noise columns: Strobl et al. (2007) Bias in random forest variable importance measures; sklearn user guide 1.11.2.5. |
| `screens[1].canvas.state.caption` | Same forest, same 7 columns | correct | same basis as the row above for this screen or item |
| `screens[1].question` | Tap the feature whose rank changes most between the two charts. | correct | same basis as the row above for this screen or item |
| `screens[1].widget.answer` | key = ["loan_id"] | correct | same basis as the row above for this screen or item |
| `screens[1].hints[0].text` | Rank the bars on each chart from tallest to shortest. | correct | same basis as the row above for this screen or item |
| `screens[1].hints[1].text` | leverage, cover and cover_ttm keep their places. Look further down. | correct | same basis as the row above for this screen or item |
| `screens[1].hints[2].text` | loan_id is fourth on the left and last on the right. | correct | same basis as the row above for this screen or item |
| `screens[1].feedback.correct` | loan_id drops from fourth to last. | correct | same basis as the row above for this screen or item |
| `screens[1].feedback.generic` | Not quite right. Find the column ranked high on the left and low on the right. | correct | same basis as the row above for this screen or item |
| `screens[1].feedback.byKey.leverage` | Leverage is first on both charts. | correct | same basis as the row above for this screen or item |
| `screens[1].feedback.byKey.cover` | cover is second on both. | correct | same basis as the row above for this screen or item |
| `screens[1].feedback.byKey.cover_ttm` | cover_ttm is third on both. | correct | same basis as the row above for this screen or item |
| `screens[1].feedback.byKey.secured` | secured moves from fifth to fourth: one place. | correct | same basis as the row above for this screen or item |
| `screens[1].feedback.byKey.odd_day` | odd_day stays sixth. | correct | same basis as the row above for this screen or item |
| `screens[1].feedback.byKey.currency` | currency moves two places, from last to fifth. One column moves further. | correct | same basis as the row above for this screen or item |
| `screens[1].explain.text` | loan_id gets 0.158 of the impurity credit, yet shuffling it changes nothing: accuracy even ris… | correct | same basis as the row above for this screen or item |
| `screens[2].prose` | The right chart is **permutation importance**. Score the fitted model on test data, shuffle on… | correct | Permutation importance: Breiman (2001) section 10; sklearn user guide 4.2. 0.7600 - 0.5992 = 0.1608; 0.1608 / 0.76 = 0.2116; 0.7600 - 0.7678 = -0.0078. |
| `screens[2].question` | What is leverage's permutation importance? | correct | same basis as the row above for this screen or item |
| `screens[2].widget.answer` | key = 0.1608 | correct | same basis as the row above for this screen or item |
| `screens[2].widget.accept` | $0.7600 - 0.5992 = 0.1608$. | correct | same basis as the row above for this screen or item |
| `screens[2].widget.wrong[0]` | slip ratio = 0.2116 | correct | same basis as the row above for this screen or item |
| `screens[2].widget.wrong[1]` | slip shuf = 0.5992 | correct | same basis as the row above for this screen or item |
| `screens[2].hints[0].text` | Importance is the fall in score. | correct | same basis as the row above for this screen or item |
| `screens[2].hints[1].text` | Subtract the shuffled accuracy from the unshuffled one. | correct | same basis as the row above for this screen or item |
| `screens[2].hints[2].text` | $0.7600 - 0.5992$. | correct | same basis as the row above for this screen or item |
| `screens[2].feedback.correct` | Breaking leverage costs 16 points of accuracy. | correct | same basis as the row above for this screen or item |
| `screens[2].feedback.generic` | Not quite right. Subtract 0.5992 from 0.7600. | correct | same basis as the row above for this screen or item |
| `screens[2].feedback.byKey.ratio` | That is the drop as a share of 0.76. Permutation importance is the raw drop. | correct | same basis as the row above for this screen or item |
| `screens[2].feedback.byKey.shuf` | That is the shuffled accuracy itself. Subtract it from 0.7600. | correct | same basis as the row above for this screen or item |
| `screens[2].explain.text` | Leverage: $0.7600 - 0.5992 = 0.1608$. loan_id: $0.7600 - 0.7678 = -0.0078$, a little better sh… | correct | same basis as the row above for this screen or item |
| `screens[3].prose` | Write it. Shuffle with `rng.permutation`, from one generator `rng = np.random.default_rng(seed… | correct | Expected values reproduced (script l8.s3) and by the page grader; sklearn permutation_importance uses its own RandomState, so means differ by sampling noise only. |
| `screens[3].question` | Complete `permutation_importance_by_hand(model, X_test, y_test, feature, n_repeats, seed)`, ro… | correct | same basis as the row above for this screen or item |
| `screens[3].widget.how` | Check runs 5 hidden tests on a forest fitted to `make_book(1, 400)` and scored on `make_book(2… | correct | same basis as the row above for this screen or item |
| `screens[3].widget.solution` | solution code: return round(float(np.mean(drops)), 4) | correct | same basis as the row above for this screen or item |
| `screens[3].widget.tests[0]` | 5 hidden tests, expected values | correct | same basis as the row above for this screen or item |
| `screens[3].hints[0].text` | `rng.permutation(col)` returns a shuffled copy of `col`. | correct | same basis as the row above for this screen or item |
| `screens[3].hints[1].text` | Shuffle the original column from `X_test`, and record `base` minus the new score. | correct | same basis as the row above for this screen or item |
| `screens[3].hints[2].text` | `Xp[:, feature] = rng.permutation(X_test[:, feature])` and `drops.append(base - model.score(Xp… | correct | same basis as the row above for this screen or item |
| `screens[3].feedback.correct` | Leverage costs 0.18 here; currency costs exactly 0. | correct | same basis as the row above for this screen or item |
| `screens[3].feedback.generic` | Some tests failed. Shuffle one column of a fresh copy, score, and record the fall from `base`. | correct | same basis as the row above for this screen or item |
| `screens[3].explain.text` | Shuffling a constant column such as currency changes nothing, so its importance is exactly 0. … | correct | same basis as the row above for this screen or item |
| `screens[4].prose` | Now the left chart. A fitted forest stores impurity importance in `feature_importances_`, alre… | correct | Expected lists reproduced with sklearn 1.6.1 (script l8.charts). A constant column has no candidate threshold, so it is never split on. |
| `screens[4].question` | Complete `impurity_importance(X_train, y_train, n_estimators)`: the normalised importances, ro… | correct | same basis as the row above for this screen or item |
| `screens[4].widget.how` | Check runs 4 hidden tests on loans from `make_book(seed, n)`, which is already defined. Each l… | correct | same basis as the row above for this screen or item |
| `screens[4].widget.solution` | solution code: return np.round(forest.feature_importances_, 4).tolist() | correct | same basis as the row above for this screen or item |
| `screens[4].widget.tests[0]` | 4 hidden tests, expected values | correct | same basis as the row above for this screen or item |
| `screens[4].hints[0].text` | Fit the forest first. | correct | same basis as the row above for this screen or item |
| `screens[4].hints[1].text` | The attribute ends in an underscore, like every fitted attribute. | correct | same basis as the row above for this screen or item |
| `screens[4].hints[2].text` | `forest = RandomForestClassifier(n_estimators=n_estimators, random_state=0).fit(X_train, y_tra… | correct | same basis as the row above for this screen or item |
| `screens[4].feedback.correct` | On book 1, loan_id takes 0.156 of the credit in a 50-tree forest. | correct | same basis as the row above for this screen or item |
| `screens[4].feedback.generic` | Some tests failed. Fit the forest with `random_state=0` and round `feature_importances_`. | correct | same basis as the row above for this screen or item |
| `screens[4].explain.text` | With 50 trees the shares barely move from the 100-tree chart. currency is exactly 0: a constan… | correct | same basis as the row above for this screen or item |
| `screens[5].prose` | cover and cover_ttm measure the same thing; their correlation is 0.92. Permutation importance … | correct | corr(cover, cover_ttm) = 1 / 1.09 = 0.917. Ablation accuracies and the refit permutation importance of cover reproduced in script l8.ablation. Correlated features share permutation importance: sklearn user guide 4.2.4; Strobl et al. (2008) Conditional variable importance. |
| `screens[5].question` | What happens to test accuracy when both are removed? | correct | same basis as the row above for this screen or item |
| `screens[5].widget.options[0].text` | It falls by about 10 points, to 0.66 | correct | same basis as the row above for this screen or item |
| `screens[5].widget.options[1].text` | It falls by about 0.04, the sum of their permutation importances | correct | same basis as the row above for this screen or item |
| `screens[5].widget.options[1].why` | You added the two small importances. Each was small because the other covered for it; together… | correct | same basis as the row above for this screen or item |
| `screens[5].widget.options[2].text` | Nothing: each one alone was dispensable | correct | same basis as the row above for this screen or item |
| `screens[5].widget.options[2].why` | Each alone was dispensable because its twin stayed. Remove both and cover is gone. | correct | same basis as the row above for this screen or item |
| `screens[5].widget.options[3].text` | It rises, since two redundant columns only add noise | correct | same basis as the row above for this screen or item |
| `screens[5].widget.options[3].why` | Redundancy is not noise. Cover is the second strongest risk here. | correct | same basis as the row above for this screen or item |
| `screens[5].hints[0].text` | Why was each one's permutation importance small? | correct | same basis as the row above for this screen or item |
| `screens[5].hints[1].text` | When cover is shuffled, cover_ttm still tells the trees the cover. | correct | same basis as the row above for this screen or item |
| `screens[5].hints[2].text` | Remove both and no column says anything about cover. | correct | same basis as the row above for this screen or item |
| `screens[5].feedback.correct` | Correlated features split their importance, and their sum hides how much they carry together. | correct | same basis as the row above for this screen or item |
| `screens[5].feedback.generic` | Not quite right. Ask what information is left once both columns are gone. | correct | same basis as the row above for this screen or item |
| `screens[5].explain.text` | Dropping either one costs nothing: 0.7695 and 0.7655 against 0.760. Dropping both costs 9.5 po… | correct | same basis as the row above for this screen or item |
| `screens[6].prose` | A colleague computes permutation importance on the 400 training loans instead of new ones, to … | correct | Training-set permutation drops and the 100% training accuracy refit in script l8.train_perm. Permutation importance on training data reflects what an overfitted model memorised: sklearn user guide 4.2.3 and the example "Permutation importance vs random forest feature importance (MDI)". |
| `screens[6].question` | Why do the random columns look important on the training loans? | correct | same basis as the row above for this screen or item |
| `screens[6].widget.options[0].text` | The trees memorised the training loans, partly through those columns, so shuffling them breaks… | correct | same basis as the row above for this screen or item |
| `screens[6].widget.options[1].text` | They carry a weak signal that only shows with fewer rows | correct | same basis as the row above for this screen or item |
| `screens[6].widget.options[1].why` | We generated them as pure noise. On 2,000 new loans their importance is at or below 0. | correct | same basis as the row above for this screen or item |
| `screens[6].widget.options[2].text` | The two charts agree; only the scale differs | correct | same basis as the row above for this screen or item |
| `screens[6].widget.options[2].why` | The ranking changes too: odd_day beats secured on the left and not on the right. | correct | same basis as the row above for this screen or item |
| `screens[6].widget.options[3].text` | Shuffling 400 rows is too noisy to trust | correct | same basis as the row above for this screen or item |
| `screens[6].widget.options[3].why` | Ten shuffles of 400 rows give a standard error near 0.007. That cannot make 0.08 out of 0. | wrong | Measured standard error of the mean of ten shuffles on the 400 training loans is 0.0031, not "near 0.007" (script l8.se_shuffle). The conclusion stands. Finding 8. |
| `screens[6].hints[0].text` | What is a deep forest's accuracy on its own training loans? | correct | Training-set permutation drops and the 100% training accuracy refit in script l8.train_perm. Permutation importance on training data reflects what an overfitted model memorised: sklearn user guide 4.2.3 and the example "Permutation importance vs random forest feature importance (MDI)". |
| `screens[6].hints[1].text` | Leaves fitted on loan_id thresholds are right about those exact loans. | correct | same basis as the row above for this screen or item |
| `screens[6].hints[2].text` | Training importance measures what the model memorised; test importance measures what generalis… | correct | same basis as the row above for this screen or item |
| `screens[6].feedback.correct` | Permute on held-out data, or you measure memory. | correct | same basis as the row above for this screen or item |
| `screens[6].feedback.generic` | Not quite right. Ask what the forest knows about the training loans that it does not know abou… | correct | same basis as the row above for this screen or item |
| `screens[6].feedback.byKey.signal` | You read memorisation as signal. Both columns were generated as noise; on new loans they score… | correct | same basis as the row above for this screen or item |
| `screens[6].explain.text` | A deep forest scores 100% on its own training loans, partly by splits on loan_id and odd_day. … | correct | same basis as the row above for this screen or item |
| `screens[7].prose` | Importance says how much a feature matters, not how. **Partial dependence** does. Set leverage… | correct | Partial dependence: Friedman (2001) section 8.2; ESL 10.13.2. Curve heights at -1 and +1 and the full-range rise refit in script l8.pdp. PDP averages over the other features so it hides interactions (ESL 10.13.2). |
| `screens[7].question` | By how much does the average predicted default rise as leverage goes from −1 to +1? | correct | same basis as the row above for this screen or item |
| `screens[7].widget.answer` | key = 0.4735 | correct | same basis as the row above for this screen or item |
| `screens[7].widget.accept` | About 0.47: from 0.19 at −1 to 0.66 at +1. | correct | same basis as the row above for this screen or item |
| `screens[7].widget.wrong[0]` | slip end = 0.6641 | correct | same basis as the row above for this screen or item |
| `screens[7].widget.wrong[1]` | slip full = 0.5983 | correct | same basis as the row above for this screen or item |
| `screens[7].hints[0].text` | Read the curve at the two marked points. | correct | same basis as the row above for this screen or item |
| `screens[7].hints[1].text` | At $-1$ the curve is near 0.19; at $+1$ near 0.66. | correct | same basis as the row above for this screen or item |
| `screens[7].hints[2].text` | $0.664 - 0.191 = 0.473$. | correct | same basis as the row above for this screen or item |
| `screens[7].feedback.correct` | Most of leverage's effect sits between −1 and +1. | correct | same basis as the row above for this screen or item |
| `screens[7].feedback.generic` | Not quite right. Subtract the curve's height at −1 from its height at +1. | correct | same basis as the row above for this screen or item |
| `screens[7].feedback.byKey.end` | 0.66 is the height at +1. Subtract the height at −1. | correct | same basis as the row above for this screen or item |
| `screens[7].feedback.byKey.full` | That is the rise across the whole range, −2.5 to 2.5. Read only −1 and +1. | correct | same basis as the row above for this screen or item |
| `screens[7].explain.text` | The curve rises from 0.19 to 0.66 between −1 and +1, then flattens. Trees cannot extrapolate p… | misleading | The flat part (1.5 to 2.5) lies inside the training range (max 3.10, 17 loans above 1.5); the true average risk still rises from 0.85 to 0.96 there. Sparse tails explain it, not extrapolation (script l8.pdp_flat). Finding 7. |
| `screens[8].prose` | Take a fitted model with test score $s$. Shuffle feature $j$ in $K$ copies of the test data, s… | correct | Definition of screen 3 (Breiman 2001; sklearn user guide 4.2.1). A constant column is invariant under permutation and has no threshold. |
| `screens[8].question` | currency is 1 on every loan. Its importance under both methods is exactly 0. Why? | correct | same basis as the row above for this screen or item |
| `screens[8].widget.options[0].text` | A constant column offers no split, and shuffling it changes nothing | correct | same basis as the row above for this screen or item |
| `screens[8].widget.options[1].text` | Currency is irrelevant to credit risk | correct | same basis as the row above for this screen or item |
| `screens[8].widget.options[1].why` | Currency could matter in a mixed book. Here it never varies, so no model can learn from it. | correct | same basis as the row above for this screen or item |
| `screens[8].widget.options[2].text` | Its effect is too weak for a forest to detect | correct | same basis as the row above for this screen or item |
| `screens[8].widget.options[2].why` | There is nothing to detect: every value is the same. | correct | same basis as the row above for this screen or item |
| `screens[8].widget.options[3].text` | It is perfectly correlated with leverage | correct | same basis as the row above for this screen or item |
| `screens[8].widget.options[3].why` | A constant has no correlation with anything; it never moves. | correct | same basis as the row above for this screen or item |
| `screens[8].hints[0].text` | What split could a tree make on a column of all 1s? | correct | same basis as the row above for this screen or item |
| `screens[8].hints[1].text` | Shuffling a column of identical values gives the same column back. | correct | same basis as the row above for this screen or item |
| `screens[8].hints[2].text` | Both methods need the column to vary. | correct | same basis as the row above for this screen or item |
| `screens[8].feedback.correct` | Never used, never missed. | correct | same basis as the row above for this screen or item |
| `screens[8].feedback.generic` | Not quite right. Ask what a tree or a shuffle can do with a column that never varies. | correct | same basis as the row above for this screen or item |
| `screens[8].explain.text` | A column that never varies is never split on and is unchanged by shuffling, so both methods gi… | correct | same basis as the row above for this screen or item |
| `screens[9].prose` | Automate the first comparison. Rank each list from largest to smallest, with ties kept in colu… | correct | All six expected indices worked by hand and recomputed (script l8.s9). |
| `screens[9].question` | Complete `importance_rank_change(imp_a, imp_b)`. | correct | same basis as the row above for this screen or item |
| `screens[9].widget.how` | Check runs 6 hidden tests, including the two charts from this lesson, identical lists and ties… | correct | same basis as the row above for this screen or item |
| `screens[9].widget.solution` | solution code: return int(np.argmax(moves)) # argmax returns the first maximum | correct | same basis as the row above for this screen or item |
| `screens[9].widget.tests[0]` | 6 hidden tests, expected values | correct | same basis as the row above for this screen or item |
| `screens[9].hints[0].text` | `order` lists the columns from largest to smallest; position in that list is the rank. | correct | same basis as the row above for this screen or item |
| `screens[9].hints[1].text` | Put rank `k` at `order[k]`: `r[order] = np.arange(len(imp))`. | correct | same basis as the row above for this screen or item |
| `screens[9].hints[2].text` | `moves = np.abs(ranks(imp_a) - ranks(imp_b))`. | correct | same basis as the row above for this screen or item |
| `screens[9].feedback.correct` | On our charts it returns 4: loan_id, which falls from rank 4 to rank 7. | correct | same basis as the row above for this screen or item |
| `screens[9].feedback.generic` | Some tests failed. Build the ranks with `r[order] = np.arange(len(imp))`, then take the larges… | correct | same basis as the row above for this screen or item |
| `screens[9].explain.text` | `r[order] = np.arange(n)` turns a sort order into ranks. A big rank change between impurity an… | correct | same basis as the row above for this screen or item |
| `screens[10].prose` | A research note ranks 30 features for a forest that predicts which stocks beat the market next… | correct | Held-out permutation importance and grouped ablation: Lopez de Prado (2018) ch. 8 (MDA on purged test folds; clustered importance); Strobl et al. (2007) on high-cardinality bias. |
| `screens[10].question` | What should the desk do before acting on the note? | correct | same basis as the row above for this screen or item |
| `screens[10].widget.options[0].text` | Recompute permutation importance on the walk-forward test blocks, and run an ablation table by… | correct | same basis as the row above for this screen or item |
| `screens[10].widget.options[1].text` | Trust it: the forest found that some tickers do better | correct | same basis as the row above for this screen or item |
| `screens[10].widget.options[1].why` | An id with 1,800 values offers trees endless thresholds. Impurity importance credits that memo… | correct | same basis as the row above for this screen or item |
| `screens[10].widget.options[2].text` | Drop ticker_code and keep the rest of the ranking as it is | correct | same basis as the row above for this screen or item |
| `screens[10].widget.options[2].why` | Removing the obvious offender does not fix the method. The other ranks are impurity ranks too,… | correct | same basis as the row above for this screen or item |
| `screens[10].widget.options[3].text` | Read the top five as the causes of outperformance | correct | same basis as the row above for this screen or item |
| `screens[10].widget.options[3].why` | Importance measures what the model uses, not what causes returns. | correct | same basis as the row above for this screen or item |
| `screens[10].hints[0].text` | Which method was fooled by loan_id? | correct | same basis as the row above for this screen or item |
| `screens[10].hints[1].text` | Measure importance on data the model did not train on, in time order. | correct | same basis as the row above for this screen or item |
| `screens[10].hints[2].text` | Permutation importance on walk-forward test blocks, plus ablation for correlated groups. | correct | same basis as the row above for this screen or item |
| `screens[10].feedback.correct` | Held-out permutation importance and ablation are the desk's standard. | correct | same basis as the row above for this screen or item |
| `screens[10].feedback.generic` | Not quite right. Ask which method rewards a column with many distinct values. | correct | same basis as the row above for this screen or item |
| `screens[10].explain.text` | On walk-forward test blocks, a memorised id scores near 0. Ablation, refitting without a group… | correct | same basis as the row above for this screen or item |
| `summary.ideas[0]` | Impurity importance, `feature_importances_`, credits each feature with its splits' share of im… | correct | Restates screens 1 to 9 with the same sources. |
| `summary.ideas[1]` | Permutation importance shuffles one column of held-out data and measures the fall in score. Co… | correct | same basis as the row above for this screen or item |
| `summary.ideas[2]` | Correlated features split their importance, so dropping one costs little and dropping both a l… | correct | same basis as the row above for this screen or item |
| `summary.formula.tex` | I_j = s - \frac{1}{K}\sum_{k=1}^{K} s_{k,j} | correct | same basis as the row above for this screen or item |
| `summary.formula.note` | $s$ is the test score; $s_{k,j}$ is the score with feature $j$ shuffled, $K$ times. | correct | same basis as the row above for this screen or item |
| `summary.trap` | Reading impurity importance as predictive value: a random id column scored 0.158 and was worth… | correct | same basis as the row above for this screen or item |
| `quiz[0].prose` | A model predicts default from two features, A and B. Default is likely when exactly one of the… | correct | For an XOR-type interaction the average over B of the effect of A is constant, so the one-way partial dependence is flat (ESL 10.13.2; Goldstein et al. 2015 on ICE plots). Checked in script l8.xor_pdp. |
| `quiz[0].question` | What does partial dependence on A alone look like? | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[0].text` | Almost flat, even though A matters a lot | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[1].text` | Rising, since high A raises default | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[1].why` | High A raises default only when B is low; when B is high it lowers it. Averaged over B, the ef… | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[2].text` | It shows A has zero importance | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[2].why` | Partial dependence is not importance. Shuffling A would hurt the model badly. | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[3].text` | U-shaped | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[3].why` | Averaging over B gives roughly the same value at every A. | correct | same basis as the row above for this screen or item |
| `quiz[0].feedback.correct` | An interaction can hide from a one-feature curve. | correct | same basis as the row above for this screen or item |
| `quiz[0].feedback.generic` | Not quite right. Average the effect of A over high and low B. | correct | same basis as the row above for this screen or item |
| `quiz[0].explain.text` | High A pushes default up when B is low and down when B is high; averaged over B these cancel. … | correct | same basis as the row above for this screen or item |
| `quiz[1].prose` | Two columns are nearly copies of each other. Each has a small permutation importance. | correct | Figures from screen 6 (script l8.ablation). |
| `quiz[1].question` | What happens if you drop one of them? | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[0].text` | Little changes: the other still carries the information | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[1].text` | Accuracy falls by half of what dropping both would cost | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[1].why` | The survivor carries almost all of it, so dropping one costs about nothing. | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[2].text` | Accuracy falls a lot | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[2].why` | That happens when both go. One copy is enough. | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[3].text` | Accuracy rises a lot | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[3].why` | It may rise a little, by noise; redundancy is not harmful enough to cost much. | correct | same basis as the row above for this screen or item |
| `quiz[1].feedback.correct` | One copy covers for the other. | correct | same basis as the row above for this screen or item |
| `quiz[1].feedback.generic` | Not quite right. Ask what information the remaining column still holds. | correct | same basis as the row above for this screen or item |
| `quiz[1].explain.text` | On our book, dropping cover_ttm moved accuracy from 0.760 to 0.7695: no loss. Dropping both co… | correct | same basis as the row above for this screen or item |
| `quiz[2].prose` | You add two columns of pure noise to a forest's data. One is a random 0 or 1; the other has a … | correct | Strobl et al. (2007). Monte Carlo over 100 books in script l8.noise_bias: continuous noise column against binary noise column. |
| `quiz[2].question` | Which gets more impurity importance? | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[0].text` | The random number, because it offers many more thresholds to split on | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[1].text` | The random 0 or 1, because it splits rows cleanly in two | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[1].why` | One threshold is one chance to fit noise; a continuous column offers hundreds. | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[2].text` | Neither: noise gets 0 | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[2].why` | Deep trees split on noise near their leaves, and impurity importance credits every split. | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[3].text` | Both the same, since both are noise | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[3].why` | On our book odd_day got 0.020 and loan_id 0.158. | correct | same basis as the row above for this screen or item |
| `quiz[2].feedback.correct` | Many distinct values, many chances to chase noise. | correct | same basis as the row above for this screen or item |
| `quiz[2].feedback.generic` | Not quite right. Count the splits each column can offer. | correct | same basis as the row above for this screen or item |
| `quiz[2].explain.text` | Each distinct value is a candidate threshold. With 400 values, some threshold always lowers im… | correct | same basis as the row above for this screen or item |
| `quiz[3].prose` | You want permutation importances for a forest you will trade. | correct | Figures from screen 7 (script l8.train_perm); held-out, time-ordered data as in Lopez de Prado (2018) ch. 8. |
| `quiz[3].question` | Which data should you shuffle? | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[0].text` | Held-out data the model never trained on, in time order | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[1].text` | The training data, since it is larger | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[1].why` | On training data a deep forest has memorised the rows, so random columns look important. | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[2].text` | Training and test data together | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[2].why` | The training part brings the memorisation back in. | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[3].text` | Any data, since importance is a property of the features | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[3].why` | Importance belongs to a model and a dataset. Use data the model has not seen. | correct | same basis as the row above for this screen or item |
| `quiz[3].feedback.correct` | Shuffle what the model never saw. | correct | same basis as the row above for this screen or item |
| `quiz[3].feedback.generic` | Not quite right. Recall what loan_id scored on the training loans. | correct | same basis as the row above for this screen or item |
| `quiz[3].explain.text` | On the training loans loan_id scored 0.080; on new loans −0.008. Use held-out, time-ordered da… | correct | same basis as the row above for this screen or item |

## review-2.json

| JSON path | Claim | Verdict | Basis |
|---|---|---|---|
| `items[0].prose` | A book has 50 loans. A tree is grown on one bootstrap sample of 50 draws. | correct | (49/50)^50 = 0.3642; slips 1/50 and 0.6358 (script key.review-2.i0). |
| `items[0].question` | What is the chance a given loan is left out of the sample? | correct | same basis as the row above for this screen or item |
| `items[0].widget.answer` | key = 0.3642 | correct | same basis as the row above for this screen or item |
| `items[0].widget.accept` | $(49/50)^{50} \approx 0.364$, a little below $e^{-1} = 0.368$. | correct | same basis as the row above for this screen or item |
| `items[0].widget.wrong[0]` | slip one = 0.02 | correct | same basis as the row above for this screen or item |
| `items[0].widget.wrong[1]` | slip in = 0.6358 | correct | same basis as the row above for this screen or item |
| `items[0].feedback.correct` | Close to $e^{-1}$ even for 50 loans. | correct | same basis as the row above for this screen or item |
| `items[0].feedback.generic` | Not quite right. All 50 draws must miss the loan. | correct | same basis as the row above for this screen or item |
| `items[0].feedback.byKey.one` | $1/50$ is the chance one draw picks it. All 50 draws must miss it. | correct | same basis as the row above for this screen or item |
| `items[0].feedback.byKey.in` | That is the chance it is drawn at least once. | correct | same basis as the row above for this screen or item |
| `items[0].explain.text` | Each draw misses the loan with probability $49/50$, and the draws are independent: $(49/50)^{5… | correct | same basis as the row above for this screen or item |
| `items[1].prose` | Each tree in a forest has prediction variance 0.20 for a loan, and any two trees have correlat… | correct | rho sigma^2 + (1 - rho) sigma^2 / B = 0.05 + 0.00075 (ESL eq. 15.1). |
| `items[1].question` | What is the variance of the forest's average prediction? | correct | same basis as the row above for this screen or item |
| `items[1].widget.answer` | key = 0.05075 | correct | same basis as the row above for this screen or item |
| `items[1].widget.accept` | 0.0508: $0.25 \times 0.20 + 0.75 \times 0.20/200 = 0.05 + 0.00075$. | correct | same basis as the row above for this screen or item |
| `items[1].widget.wrong[0]` | slip ind = 0.001 | correct | same basis as the row above for this screen or item |
| `items[1].widget.wrong[1]` | slip floor = 0.05 | correct | same basis as the row above for this screen or item |
| `items[1].feedback.correct` | The floor, 0.05, is nearly all of it. | correct | same basis as the row above for this screen or item |
| `items[1].feedback.generic` | Not quite right. Use $\rho\sigma^2 + (1 - \rho)\sigma^2/B$. | correct | same basis as the row above for this screen or item |
| `items[1].feedback.byKey.ind` | $\sigma^2/B$ assumes independent trees. Add the floor $\rho\sigma^2 = 0.05$. | correct | same basis as the row above for this screen or item |
| `items[1].feedback.byKey.floor` | 0.05 is the floor alone; add $(1 - \rho)\sigma^2/B$. | correct | same basis as the row above for this screen or item |
| `items[1].explain.text` | $0.25 \times 0.20 = 0.05$ survives any number of trees; the rest is $0.15/200 = 0.00075$. Only… | correct | same basis as the row above for this screen or item |
| `items[2].prose` | Five loans, each with the average $P(\text{default})$ from its out-of-bag trees. The forest pr… | correct | Predictions 1, 0, 0, 1, 1 against 1, 0, 1, 0, 1: two wrong of five. |
| `items[2].question` | What is the out-of-bag error? | correct | same basis as the row above for this screen or item |
| `items[2].widget.answer` | key = 0.4 | correct | same basis as the row above for this screen or item |
| `items[2].widget.accept` | 0.4: loans 3 and 4 are misjudged, 2 of 5. | correct | same basis as the row above for this screen or item |
| `items[2].widget.wrong[0]` | slip acc = 0.6 | correct | same basis as the row above for this screen or item |
| `items[2].widget.wrong[1]` | slip one = 0.2 | correct | same basis as the row above for this screen or item |
| `items[2].feedback.correct` | Two of five OOB predictions are wrong. | correct | same basis as the row above for this screen or item |
| `items[2].feedback.generic` | Not quite right. Turn each average into a prediction, then count the wrong ones. | correct | same basis as the row above for this screen or item |
| `items[2].feedback.byKey.acc` | 0.6 is the OOB accuracy. The error is the share wrong. | correct | same basis as the row above for this screen or item |
| `items[2].feedback.byKey.one` | Check loan 4 too: 0.6 predicts default, but it repaid. | correct | same basis as the row above for this screen or item |
| `items[2].explain.text` | Predictions are 1, 0, 0, 1, 1. Loan 3 defaulted but scored 0.4; loan 4 repaid but scored 0.6. … | correct | same basis as the row above for this screen or item |
| `items[3].prose` | A forest's impurity importances put `client_id`, a number unique to each borrower, second of 1… | correct | Impurity importance favours many-valued columns; held-out permutation importance near 0 (Strobl et al. 2007; script l8.noise_bias). |
| `items[3].question` | What is the best reading? | correct | same basis as the row above for this screen or item |
| `items[3].widget.options[0].text` | client_id is memorised noise: impurity importance rewards its many thresholds | correct | same basis as the row above for this screen or item |
| `items[3].widget.options[1].text` | client_id carries a hidden signal that permutation importance misses | correct | same basis as the row above for this screen or item |
| `items[3].widget.options[1].why` | Permutation importance on new data is the direct test of usefulness; −0.002 is noise around 0. | correct | same basis as the row above for this screen or item |
| `items[3].widget.options[2].text` | The shuffle was unlucky; repeat it until the drop is positive | correct | same basis as the row above for this screen or item |
| `items[3].widget.options[2].why` | Repeating shuffles changes the noise, not the answer. Ten more will still average near 0. | correct | same basis as the row above for this screen or item |
| `items[3].widget.options[3].text` | Borrower identity drives default, so keep it | correct | same basis as the row above for this screen or item |
| `items[3].widget.options[3].why` | An id can stand for real history, but this model gains nothing from it on new borrowers. | correct | same basis as the row above for this screen or item |
| `items[3].feedback.correct` | Many distinct values let trees chase noise. | correct | same basis as the row above for this screen or item |
| `items[3].feedback.generic` | Not quite right. Recall loan_id: 0.158 impurity, −0.008 on new loans. | correct | same basis as the row above for this screen or item |
| `items[3].explain.text` | A unique id offers a threshold between every pair of borrowers, so deep trees use it near thei… | correct | same basis as the row above for this screen or item |
| `items[4].prose` | You fit `RandomForestRegressor(n_estimators=300, random_state=0)` on 9 features to forecast cr… | correct | sklearn 1.6 RandomForestRegressor default max_features = 1.0, a fraction, so all features: bagging (docs). 1/3 x 9 = 3. |
| `items[4].question` | What have you fitted? | correct | same basis as the row above for this screen or item |
| `items[4].widget.options[0].text` | Bagged regression trees: every split sees all 9 features | correct | same basis as the row above for this screen or item |
| `items[4].widget.options[1].text` | A forest with $m = p/3 = 3$, the textbook default | correct | same basis as the row above for this screen or item |
| `items[4].widget.options[1].why` | $p/3$ is the usual recommendation, not scikit-learn's regressor default. Set `max_features=1/3… | correct | same basis as the row above for this screen or item |
| `items[4].widget.options[2].text` | A forest with $m = \sqrt{9} = 3$ | correct | same basis as the row above for this screen or item |
| `items[4].widget.options[2].why` | $\sqrt{p}$ is the classifier's default. The regressor's is 1.0, all features. | correct | same basis as the row above for this screen or item |
| `items[4].widget.options[3].text` | Trees that each use one feature | correct | same basis as the row above for this screen or item |
| `items[4].widget.options[3].why` | 1.0 is a fraction of the features, so all 9. | correct | same basis as the row above for this screen or item |
| `items[4].feedback.correct` | Check `max_features` before you call it a forest. | correct | same basis as the row above for this screen or item |
| `items[4].feedback.generic` | Not quite right. `max_features=1.0` is a fraction of the 9 features. | correct | same basis as the row above for this screen or item |
| `items[4].explain.text` | A float means a share of the features: 1.0 is all of them, which is bagging. Pass `max_feature… | correct | same basis as the row above for this screen or item |
| `items[5].prose` | A forest predicts whether each week's 4-week forward return is positive, one row per week. Its… | correct | Overlapping labels break the exchangeability OOB assumes (Lopez de Prado 2018 ch. 7); simulated in script l7.ts_oob. |
| `items[5].question` | Which number should go in the report? | correct | same basis as the row above for this screen or item |
| `items[5].widget.options[0].text` | 0.51: neighbouring weeks share 3 of 4 return weeks, so OOB votes saw near copies | correct | same basis as the row above for this screen or item |
| `items[5].widget.options[1].text` | 0.68: OOB is an honest test because no tree saw its own row | correct | same basis as the row above for this screen or item |
| `items[5].widget.options[1].why` | Each row's OOB trees saw its neighbours, which share most of its label. | correct | same basis as the row above for this screen or item |
| `items[5].widget.options[2].text` | Their average, 0.595 | correct | same basis as the row above for this screen or item |
| `items[5].widget.options[2].why` | Averaging an inflated number with an honest one is still inflated. | correct | same basis as the row above for this screen or item |
| `items[5].widget.options[3].text` | Neither: grow more trees until OOB matches walk-forward | correct | same basis as the row above for this screen or item |
| `items[5].widget.options[3].why` | More trees steady the OOB estimate; they do not remove the leak. | correct | same basis as the row above for this screen or item |
| `items[5].feedback.correct` | Overlapping labels break the OOB assumption. | correct | same basis as the row above for this screen or item |
| `items[5].feedback.generic` | Not quite right. Ask what each row's OOB trees know about it. | correct | same basis as the row above for this screen or item |
| `items[5].explain.text` | OOB assumes exchangeable rows. With overlapping labels, the neighbours a tree drew are near co… | correct | same basis as the row above for this screen or item |
| `items[6].prose` | Two features, debt-to-EBITDA and net debt-to-EBITDA, have correlation 0.95. Their permutation … | correct | Correlated features share permutation importance (sklearn user guide 4.2.4); figures from lesson 8 (script l8.ablation). |
| `items[6].question` | What should you expect? | correct | same basis as the row above for this screen or item |
| `items[6].widget.options[0].text` | A large fall in accuracy is possible: each was small only because the other covered for it | correct | same basis as the row above for this screen or item |
| `items[6].widget.options[1].text` | A fall of about 0.01, the sum of the two importances | correct | same basis as the row above for this screen or item |
| `items[6].widget.options[1].why` | You added the two small numbers. Each was measured with its twin still present. | correct | same basis as the row above for this screen or item |
| `items[6].widget.options[2].text` | No change, since both are unimportant | correct | same basis as the row above for this screen or item |
| `items[6].widget.options[2].why` | Each alone is redundant; together they may carry the leverage information. | correct | same basis as the row above for this screen or item |
| `items[6].widget.options[3].text` | A gain, because redundant features overfit | correct | same basis as the row above for this screen or item |
| `items[6].widget.options[3].why` | Redundancy rarely costs a forest much. Losing both can cost a lot. | correct | same basis as the row above for this screen or item |
| `items[6].feedback.correct` | Test a correlated group by dropping it together. | correct | same basis as the row above for this screen or item |
| `items[6].feedback.generic` | Not quite right. Recall cover and cover_ttm: 0.029 and 0.015, yet 9.5 points together. | correct | same basis as the row above for this screen or item |
| `items[6].explain.text` | Permutation importance of one feature leaves its twin in place, so it understates the pair. Re… | correct | same basis as the row above for this screen or item |
| `items[7].prose` | One analyst's forecast error has sd 4.0%. The average of 50 analysts has error sd 2.9%. Assume… | correct | 8.41 = 16 rho + 0.32 (1 - rho), rho = 8.09 / 15.68 = 0.516; limit sd 4 sqrt(0.516) = 2.87 (script key.review-2.i7). |
| `items[7].question` | What $\rho$ does that imply? | correct | same basis as the row above for this screen or item |
| `items[7].widget.answer` | key = 0.516 | correct | same basis as the row above for this screen or item |
| `items[7].widget.accept` | About 0.516: solve $8.41 = 16\rho + 16(1 - \rho)/50$. | correct | same basis as the row above for this screen or item |
| `items[7].widget.wrong[0]` | slip ratio = 0.725 | correct | same basis as the row above for this screen or item |
| `items[7].widget.wrong[1]` | slip sq = 0.5256 | correct | same basis as the row above for this screen or item |
| `items[7].feedback.correct` | The analysts' errors are about half shared. | correct | same basis as the row above for this screen or item |
| `items[7].feedback.generic` | Not quite right. Square the sds, then solve the variance formula for $\rho$. | correct | same basis as the row above for this screen or item |
| `items[7].feedback.byKey.ratio` | $2.9/4.0$ compares sds. The formula is in variances: square them first. | correct | same basis as the row above for this screen or item |
| `items[7].feedback.byKey.sq` | $8.41/16$ ignores the $(1 - \rho)\sigma^2/B$ term. Include it, then solve. | correct | same basis as the row above for this screen or item |
| `items[7].explain.text` | $8.41 = 16\rho + 0.32(1 - \rho)$, so $8.09 = 15.68\rho$ and $\rho = 0.516$. Even 1,000 analyst… | correct | same basis as the row above for this screen or item |

## homework-2.json

| JSON path | Claim | Verdict | Basis |
|---|---|---|---|
| `items[0].prose` | A forest of 10 trees is grown on 1,000 loans with `oob_score=True`. | correct | 1000 x 0.632^10 = 10.2; class-0 scoring of uncovered rows confirmed in script l7.no_oob_rows. |
| `items[0].question` | About how many loans have no out-of-bag tree at all? | correct | same basis as the row above for this screen or item |
| `items[0].widget.answer` | key = 10.2 | correct | same basis as the row above for this screen or item |
| `items[0].widget.accept` | About 10: $1000 \times 0.632^{10} \approx 10.2$. | correct | same basis as the row above for this screen or item |
| `items[0].widget.wrong[0]` | slip miss = 0.045 | correct | same basis as the row above for this screen or item |
| `items[0].widget.wrong[1]` | slip one = 632 | correct | same basis as the row above for this screen or item |
| `items[0].feedback.correct` | About 10 loans, which scikit-learn scores as class 0 with a warning. | correct | same basis as the row above for this screen or item |
| `items[0].feedback.generic` | Not quite right. A loan has no OOB tree when all 10 resamples drew it. | correct | same basis as the row above for this screen or item |
| `items[0].feedback.byKey.miss` | $0.368^{10}$ is the chance every tree missed the loan. We need every tree to have drawn it. | correct | same basis as the row above for this screen or item |
| `items[0].feedback.byKey.one` | That uses one tree. All 10 must draw the loan. | correct | same basis as the row above for this screen or item |
| `items[0].explain.text` | $0.632^{10} = 0.0102$, so about 10 of 1,000 loans. They get a row of zeros in `oob_decision_fu… | correct | same basis as the row above for this screen or item |
| `items[1].prose` | Bagged trees on a book have $\rho = 0.11$. You want the variance of the average within 5% of i… | correct | (1 - rho)/B <= 0.05 rho gives B >= 161.8, so 162 (script key.homework-2.i1). |
| `items[1].question` | What is the smallest number of trees that does it? | correct | same basis as the row above for this screen or item |
| `items[1].widget.answer` | key = 162 | correct | same basis as the row above for this screen or item |
| `items[1].widget.accept` | 162: need $(1 - \rho)/B \le 0.05\rho$, so $B \ge 0.89/0.0055 = 161.8$. | correct | same basis as the row above for this screen or item |
| `items[1].widget.wrong[0]` | slip floor = 161 | correct | same basis as the row above for this screen or item |
| `items[1].widget.wrong[1]` | slip ratio = 8 | correct | same basis as the row above for this screen or item |
| `items[1].feedback.correct` | 162 trees: more buys almost nothing. | correct | same basis as the row above for this screen or item |
| `items[1].feedback.generic` | Not quite right. Solve $(1 - \rho)\sigma^2/B \le 0.05\rho\sigma^2$ for $B$. | correct | same basis as the row above for this screen or item |
| `items[1].feedback.byKey.floor` | 161.8 rounds up: 161 trees leave the gap just above 5%. | correct | same basis as the row above for this screen or item |
| `items[1].feedback.byKey.ratio` | $(1 - \rho)/\rho \approx 8$ is where the two terms are equal. Within 5% needs 20 times more. | correct | same basis as the row above for this screen or item |
| `items[1].explain.text` | $\sigma^2$ cancels: $B \ge (1 - \rho)/(0.05\rho) = 0.89/0.0055 = 161.8$, so 162. Beyond that, … | correct | same basis as the row above for this screen or item |
| `items[2].prose` | Find the number of trees $B^*$ at which the shrinking term of the variance equals the floor. | correct | Setting (1 - rho) sigma^2 / B = rho sigma^2 gives B* = (1 - rho)/rho = 8.09; at 20 trees 0.0445 < 0.055. |
| `items[2].question` | Put the lines of the derivation in order. | correct | same basis as the row above for this screen or item |
| `items[2].widget.lines[0].text` | $\operatorname{Var}(\bar X) = \rho\sigma^2 + (1 - \rho)\sigma^2/B$, the variance of an average… | correct | same basis as the row above for this screen or item |
| `items[2].widget.lines[1].text` | Set the two terms equal: $(1 - \rho)\sigma^2/B^* = \rho\sigma^2$ | correct | same basis as the row above for this screen or item |
| `items[2].widget.lines[2].text` | Divide both sides by $\sigma^2$, which is positive: $(1 - \rho)/B^* = \rho$ | correct | same basis as the row above for this screen or item |
| `items[2].widget.lines[3].text` | Multiply by $B^*/\rho$: $B^* = (1 - \rho)/\rho$, so $\rho = 0.11$ gives $B^* \approx 8$ | correct | same basis as the row above for this screen or item |
| `items[2].widget.answer` | key = ["var", "set", "cancel", "solve"] | correct | same basis as the row above for this screen or item |
| `items[2].feedback.correct` | Past about 8 bagged trees the floor dominates, which is why lesson 5's curve flattened early. | correct | same basis as the row above for this screen or item |
| `items[2].feedback.generic` | Not quite right. Start from the formula, set the terms equal, cancel, solve. | correct | same basis as the row above for this screen or item |
| `items[2].feedback.byKey.solve` | Solving needs $\sigma^2$ cancelled first. | correct | same basis as the row above for this screen or item |
| `items[2].feedback.byKey.cancel` | Cancel only once the two terms are set equal. | correct | same basis as the row above for this screen or item |
| `items[2].explain.text` | $B^* = 0.89/0.11 \approx 8$. By 20 trees the second term is under half the floor; by 162 it is… | correct | same basis as the row above for this screen or item |
| `items[3].prose` | Build a bagged ensemble from scratch: your own bootstrap sampler, depth-2 trees and OOB scorin… | correct | Bootstrap, OOB voting and held-out permutation importance as in lessons 5, 7 and 8; expected pairs reproduced natively (script code.native_solutions). |
| `items[3].question` | Complete `scratch_forest(X, y, X_test, y_test, B, seed)`. Return `(oob_acc, top_feature)`: the… | correct | same basis as the row above for this screen or item |
| `items[3].widget.how` | Check runs 6 hidden tests on the predefined `make_loans` and `make_book`. Two reorder the colu… | correct | same basis as the row above for this screen or item |
| `items[3].widget.solution` | solution code: return round(float(oob_acc), 4), int(np.argmax(drops)) | correct | same basis as the row above for this screen or item |
| `items[3].widget.tests[0]` | 6 hidden tests, expected values | correct | same basis as the row above for this screen or item |
| `items[3].feedback.correct` | Leverage comes out on top wherever its column sits. | correct | same basis as the row above for this screen or item |
| `items[3].feedback.generic` | Some tests failed. Check the order of the random draws: all the resamples first, then one perm… | correct | same basis as the row above for this screen or item |
| `items[3].explain.text` | Thirty depth-2 trees reach an OOB accuracy of 0.7725 on book 1, close to a full forest. Moving… | correct | same basis as the row above for this screen or item |
| `items[4].prose` | The loans are in issue order. Build the honest procedure: train on the first `n_train`, choose… | correct | Settings chosen by OOB on the training rows only, one test score, logistic baseline; expected tuples reproduced natively; a variant tuned on the test rows fails (script mut.hw2.i4). |
| `items[4].question` | Complete `honest_forest(X, y, n_train, ms, depths)`. Return `(m, depth, forest_test_acc, logit… | correct | same basis as the row above for this screen or item |
| `items[4].widget.how` | Check runs 3 hidden tests on `make_loans` and `make_book`, which are already defined, with the… | correct | same basis as the row above for this screen or item |
| `items[4].widget.solution` | solution code: return m, d, round(float(f.score(Xte, yte)), 4), round(float(logit.score(Xte, y… | correct | same basis as the row above for this screen or item |
| `items[4].widget.tests[0]` | 3 hidden tests, expected values | correct | same basis as the row above for this screen or item |
| `items[4].feedback.correct` | Here the logistic baseline wins: the true risk is linear in the log-odds. | correct | same basis as the row above for this screen or item |
| `items[4].feedback.generic` | Some tests failed. Choose by `oob_score_` on the training rows only and keep the first best. F… | correct | same basis as the row above for this screen or item |
| `items[4].explain.text` | On book 7 the forest scores 0.79 and the logistic regression 0.80; on book 4, 0.795 against 0.… | correct | same basis as the row above for this screen or item |
| `items[5].prose` | A quant computes permutation importance for a deep forest on its own training data. A column o… | correct | Permutation importance on training data measures memorisation (sklearn user guide 4.2.3; script l8.train_perm). |
| `items[5].question` | What explains it? | correct | same basis as the row above for this screen or item |
| `items[5].widget.options[0].text` | The trees memorised training rows partly through the noise column, so shuffling it breaks that… | correct | same basis as the row above for this screen or item |
| `items[5].widget.options[1].text` | The noise is weakly predictive after all | correct | same basis as the row above for this screen or item |
| `items[5].widget.options[1].why` | On held-out data it would score about 0. The importance came from memorisation. | correct | same basis as the row above for this screen or item |
| `items[5].widget.options[2].text` | Permutation importance favours columns with large values | correct | same basis as the row above for this screen or item |
| `items[5].widget.options[2].why` | Shuffling ignores scale; it breaks the link to the label. | correct | same basis as the row above for this screen or item |
| `items[5].widget.options[3].text` | Too few repeats | correct | same basis as the row above for this screen or item |
| `items[5].widget.options[3].why` | More repeats steady the number; they do not remove memorisation. | correct | same basis as the row above for this screen or item |
| `items[5].feedback.correct` | Shuffle held-out data, never the training data. | correct | same basis as the row above for this screen or item |
| `items[5].feedback.generic` | Not quite right. Ask what a deep forest does on its own training rows. | correct | same basis as the row above for this screen or item |
| `items[5].explain.text` | A deep forest is near perfect on its training rows, partly through splits on noise. Breaking t… | correct | same basis as the row above for this screen or item |
| `items[6].prose` | A colleague bags 500 depth-1 trees on a credit book and sees test error move from 0.266 to 0.2… | correct | Bagging helps high-variance learners (Breiman 1996); figures from lesson 5 (script l5.stump_vs_deep, l5.curve). |
| `items[6].question` | What is wrong with the conclusion? | correct | same basis as the row above for this screen or item |
| `items[6].widget.options[0].text` | Stumps barely vary between resamples; bag deep trees, whose variance averaging can remove | correct | same basis as the row above for this screen or item |
| `items[6].widget.options[1].text` | 500 trees are too few; try 5,000 | correct | same basis as the row above for this screen or item |
| `items[6].widget.options[1].why` | Bagged stumps are flat after about 10 trees. More of them change nothing. | imprecise | Same claim as lesson 5 screen 8: "flat after about 10 trees" against a measured range of 0.2425 to 0.2605 (script l5.stumps_flat). Finding 9. |
| `items[6].widget.options[2].text` | Nothing: bagging only helps regression | correct | Bagging helps high-variance learners (Breiman 1996); figures from lesson 5 (script l5.stump_vs_deep, l5.curve). |
| `items[6].widget.options[2].why` | Bagged deep trees cut test error from 0.2595 to 0.2075 on the same kind of book. | correct | same basis as the row above for this screen or item |
| `items[6].widget.options[3].text` | The 500 trees overfit | correct | same basis as the row above for this screen or item |
| `items[6].widget.options[3].why` | Adding trees cannot overfit; the average just converges. | correct | same basis as the row above for this screen or item |
| `items[6].feedback.correct` | Bagging fixes variance, so feed it high-variance models. | correct | same basis as the row above for this screen or item |
| `items[6].feedback.generic` | Not quite right. Ask how much a stump changes from one resample to the next. | correct | same basis as the row above for this screen or item |
| `items[6].explain.text` | Every resample picks nearly the same single split, so 500 stumps vote like one. Deep trees dif… | correct | same basis as the row above for this screen or item |
| `items[7].prompt` | A colleague sends you this summary of a daily equity signal. "I fitted a random forest with 2,… | correct | More trees do not overfit (Breiman 2001); m = p is bagging; OOB on overlapping 5-day labels is inflated (script l7.ts_oob for the 10-day case); impurity importance bias (Strobl et al. 2007); importance is not causation. |
| `items[7].model` | **2,000 trees.** Not harmful: more trees cannot overfit, and the vote converges. But past a fe… | correct | same basis as the row above for this screen or item |
| `items[7].rubric[0].text` | Says extra trees cannot overfit; 2,000 costs only time, and B should be where the OOB curve is… | correct | same basis as the row above for this screen or item |
| `items[7].rubric[1].text` | Identifies `max_features=None` as bagging, explains correlated trees and the floor $\rho\sigma… | correct | same basis as the row above for this screen or item |
| `items[7].rubric[2].text` | Explains why OOB is inflated with overlapping 5-day labels: OOB trees saw neighbouring, near-i… | correct | same basis as the row above for this screen or item |
| `items[7].rubric[3].text` | Replaces OOB with a walk-forward test with a purge gap of at least the label length, plus a ba… | correct | same basis as the row above for this screen or item |
| `items[7].rubric[4].text` | Explains the impurity-importance bias towards continuous or high-cardinality columns, naming d… | correct | same basis as the row above for this screen or item |
| `items[7].rubric[5].text` | States that importance is not causation and rewrites the momentum claim as predictive use | correct | same basis as the row above for this screen or item |
| `items[8].question` | Derive the variance and answer both questions. | correct | Var of the mean of B equicorrelated variables, derived line by line (ESL eq. 15.1); 8.32, 8.032, 4.046, crossover B > 3.5, bias unchanged by averaging (linearity of expectation); recomputed in script homework-2.i8. |
| `items[8].widget.prompt` | A desk's regression forest forecasts a bond's spread change over the next day, in basis points… | correct | same basis as the row above for this screen or item |
| `items[8].widget.model` | **Assumptions.** Fix today's inputs $x$. A tree's forecast at $x$ is random, because the train… | correct | same basis as the row above for this screen or item |
| `items[8].widget.rubric[0].text` | Assumptions. Tick only if all are stated. The forecasts at fixed inputs are random through the… | correct | same basis as the row above for this screen or item |
| `items[8].widget.rubric[1].text` | Derivation. Tick only if each line has its reason. The $1/B^2$ comes out of the variance squar… | correct | same basis as the row above for this screen or item |
| `items[8].widget.rubric[2].text` | Limit and the colleague. Tick only if all are given. The limit is $\rho\sigma^2 = 8$, as the f… | correct | same basis as the row above for this screen or item |
| `items[8].widget.rubric[3].text` | Second forest. Tick only if all are given. Averaging keeps one tree's mean, by linearity, so t… | correct | same basis as the row above for this screen or item |
| `items[8].widget.rubric[4].text` | Checks the formula at the ends: $B = 1$ gives $\sigma^2$, $\rho = 0$ gives $\sigma^2/B$, and $… | correct | same basis as the row above for this screen or item |
| `items[8].feedback.correct` | Compare your derivation with the model and mark it against the rubric. | correct | same basis as the row above for this screen or item |
| `items[8].feedback.generic` | Compare your derivation with the model and mark it against the rubric. | correct | same basis as the row above for this screen or item |
| `items[8].explain.text` | The $B(B - 1)$ covariances leave $\rho\sigma^2$ in the average whatever $B$ is. More trees shr… | correct | same basis as the row above for this screen or item |

## problems-2.json

| JSON path | Claim | Verdict | Basis |
|---|---|---|---|
| `items[0].prose` | A credit desk bags 8 deep trees on 25 bonds to flag which will be downgraded. Each tree grows … | correct | 0.96^25 = 0.3604; 8 x 0.3604 = 2.88; 25 x 0.6396^8 = 0.70; (5 + 1)/25 = 0.24 with the uncovered bond scored as class 0 (script l7.no_oob_rows; key.problems-2.i0p0 to i0p3). |
| `items[0].parts[0].question` | What is the chance that a given bond is left out of one tree's resample? Give your answer to 4… | correct | same basis as the row above for this screen or item |
| `items[0].parts[0].widget.answer` | key = 0.3604 | correct | same basis as the row above for this screen or item |
| `items[0].parts[0].widget.wrong[0]` | slip one-draw = 0.04 | correct | same basis as the row above for this screen or item |
| `items[0].parts[0].widget.wrong[1]` | slip limit = 0.3679 | correct | same basis as the row above for this screen or item |
| `items[0].parts[0].widget.wrong[2]` | slip drawn = 0.6396 | correct | same basis as the row above for this screen or item |
| `items[0].parts[0].feedback.correct` | Each draw misses the bond with chance $\tfrac{24}{25}$, and all 25 draws must miss: $0.96^{25}… | correct | same basis as the row above for this screen or item |
| `items[0].parts[0].feedback.generic` | Not quite right. Find the chance one draw misses the bond, then raise it to the number of draw… | correct | same basis as the row above for this screen or item |
| `items[0].parts[0].feedback.byKey.one-draw` | $\tfrac{1}{25}$ is the chance one draw picks the bond. All 25 draws must miss it. | correct | same basis as the row above for this screen or item |
| `items[0].parts[0].feedback.byKey.limit` | 0.3679 is $e^{-1}$, the limit for a very large book. With 25 bonds the exact value is $0.96^{2… | correct | same basis as the row above for this screen or item |
| `items[0].parts[0].feedback.byKey.drawn` | That is the chance the bond is drawn at least once. The question asks for left out. | correct | same basis as the row above for this screen or item |
| `items[0].parts[0].explain.text` | The 25 draws are independent and each misses the bond with chance 0.96. So the bond sits out w… | correct | same basis as the row above for this screen or item |
| `items[0].parts[1].question` | Use 0.3604 from part 1. On average, how many of the 8 trees leave a given bond out of bag? Giv… | correct | same basis as the row above for this screen or item |
| `items[0].parts[1].widget.answer` | key = 2.88 | correct | same basis as the row above for this screen or item |
| `items[0].parts[1].widget.wrong[0]` | slip in-bag = 5.12 | correct | same basis as the row above for this screen or item |
| `items[0].parts[1].widget.wrong[1]` | slip limit = 2.94 | correct | same basis as the row above for this screen or item |
| `items[0].parts[1].widget.wrong[2]` | slip per-draw = 0.32 | correct | same basis as the row above for this screen or item |
| `items[0].parts[1].feedback.correct` | Each tree misses the bond with chance 0.3604, so on average $8 \times 0.3604 = 2.88$ trees do. | correct | same basis as the row above for this screen or item |
| `items[0].parts[1].feedback.generic` | Not quite right. Multiply the number of trees by the chance one tree misses the bond. | correct | same basis as the row above for this screen or item |
| `items[0].parts[1].feedback.byKey.in-bag` | 5.12 counts the trees that drew the bond. The out-of-bag trees are the ones that missed it. | correct | same basis as the row above for this screen or item |
| `items[0].parts[1].feedback.byKey.limit` | You used $e^{-1} = 0.368$. With 25 bonds the chance is 0.3604. | correct | same basis as the row above for this screen or item |
| `items[0].parts[1].feedback.byKey.per-draw` | You used $\tfrac{1}{25}$ per tree. The chance a whole resample misses the bond is 0.3604. | correct | same basis as the row above for this screen or item |
| `items[0].parts[1].explain.text` | The expected count is the number of trees times the chance for one: $8 \times 0.3604 = 2.88$. … | correct | same basis as the row above for this screen or item |
| `items[0].parts[2].question` | Use 0.3604 from part 1. On average, how many of the 25 bonds are drawn by all 8 resamples? Tho… | correct | same basis as the row above for this screen or item |
| `items[0].parts[2].widget.answer` | key = 0.7 | correct | same basis as the row above for this screen or item |
| `items[0].parts[2].widget.wrong[0]` | slip one-bond = 0.03 | correct | same basis as the row above for this screen or item |
| `items[0].parts[2].widget.wrong[1]` | slip all-missed = 0.01 | correct | same basis as the row above for this screen or item |
| `items[0].parts[2].widget.wrong[2]` | slip one-tree = 15.99 | correct | same basis as the row above for this screen or item |
| `items[0].parts[2].feedback.correct` | A bond is in all 8 resamples with chance $0.6396^8 = 0.0280$, so on average $25 \times 0.0280 … | correct | same basis as the row above for this screen or item |
| `items[0].parts[2].feedback.generic` | Not quite right. Find the chance all 8 resamples draw a bond, then multiply by the 25 bonds. | correct | same basis as the row above for this screen or item |
| `items[0].parts[2].feedback.byKey.one-bond` | 0.03 is the chance for one bond. Multiply by the 25 bonds. | correct | same basis as the row above for this screen or item |
| `items[0].parts[2].feedback.byKey.all-missed` | $0.3604^8$ is the chance a bond sits out of all 8 resamples; 25 times it is about 0.01. A bond… | correct | same basis as the row above for this screen or item |
| `items[0].parts[2].feedback.byKey.one-tree` | 15.99 is $25 \times 0.6396$, the bonds one resample holds. Raise 0.6396 to the power 8 before … | correct | same basis as the row above for this screen or item |
| `items[0].parts[2].explain.text` | One resample draws the bond with chance $1 - 0.3604 = 0.6396$. All 8 draw it with chance $0.63… | correct | same basis as the row above for this screen or item |
| `items[0].parts[3].question` | In this forest exactly one bond has no out-of-bag tree, and it was downgraded. Of the other 24… | correct | same basis as the row above for this screen or item |
| `items[0].parts[3].widget.answer` | key = 0.24 | correct | same basis as the row above for this screen or item |
| `items[0].parts[3].widget.wrong[0]` | slip skipped = 0.208 | correct | same basis as the row above for this screen or item |
| `items[0].parts[3].widget.wrong[1]` | slip counted-right = 0.2 | correct | same basis as the row above for this screen or item |
| `items[0].parts[3].widget.wrong[2]` | slip accuracy = 0.76 | correct | same basis as the row above for this screen or item |
| `items[0].parts[3].feedback.correct` | The uncovered bond is called 0 but was downgraded, so it counts as wrong: $\tfrac{5 + 1}{25} =… | correct | same basis as the row above for this screen or item |
| `items[0].parts[3].feedback.generic` | Not quite right. Add the uncovered bond's mistake to the 5, and divide by all 25 bonds. | correct | same basis as the row above for this screen or item |
| `items[0].parts[3].feedback.byKey.skipped` | $\tfrac{5}{24}$ skips the uncovered bond. scikit-learn keeps it and calls it class 0, which is… | correct | same basis as the row above for this screen or item |
| `items[0].parts[3].feedback.byKey.counted-right` | You counted the uncovered bond as right. It is called class 0, not downgraded, but it was down… | correct | same basis as the row above for this screen or item |
| `items[0].parts[3].feedback.byKey.accuracy` | 0.76 is the out-of-bag accuracy, $\tfrac{19}{25}$. The error is the share wrong. | correct | same basis as the row above for this screen or item |
| `items[0].parts[3].explain.text` | scikit-learn gives the uncovered bond a row of zeros and so calls it class 0. It was downgrade… | correct | same basis as the row above for this screen or item |
| `items[1].prose` | A desk predicts which new listings trade below their issue price after a month, from 10 featur… | correct | int(sqrt(10)) = 3 so 3/10; variances 0.0200 and 0.0118 (ESL eq. 15.1); forest lower from B = 5 (script key.problems-2.i1p0 to i1p3). |
| `items[1].parts[0].question` | With `max_features="sqrt"` on 10 features, what is the chance that a given feature is on offer… | correct | same basis as the row above for this screen or item |
| `items[1].parts[0].widget.answer` | key = 0.3 | correct | same basis as the row above for this screen or item |
| `items[1].parts[0].widget.wrong[0]` | slip one = 0.1 | correct | same basis as the row above for this screen or item |
| `items[1].parts[0].widget.wrong[1]` | slip unrounded = 0.316 | correct | same basis as the row above for this screen or item |
| `items[1].parts[0].widget.wrong[2]` | slip miss = 0.7 | correct | same basis as the row above for this screen or item |
| `items[1].parts[0].feedback.correct` | scikit-learn uses $\lfloor\sqrt{10}\rfloor = 3$ features, so any one of the 10 is on offer wit… | correct | same basis as the row above for this screen or item |
| `items[1].parts[0].feedback.generic` | Not quite right. Find how many features a split sees, then the share of the 10 that is. | correct | same basis as the row above for this screen or item |
| `items[1].parts[0].feedback.byKey.one` | $\tfrac{1}{10}$ would be right if a split drew a single feature. Here each split draws three o… | correct | same basis as the row above for this screen or item |
| `items[1].parts[0].feedback.byKey.unrounded` | You used $\sqrt{10} = 3.16$ before rounding down. scikit-learn offers 3 features. | correct | same basis as the row above for this screen or item |
| `items[1].parts[0].feedback.byKey.miss` | 0.7 is the chance the feature is left out. | correct | same basis as the row above for this screen or item |
| `items[1].parts[0].explain.text` | $\sqrt{10} = 3.16$, rounded down to $m = 3$. A random 3 of 10 includes any given feature with … | correct | same basis as the row above for this screen or item |
| `items[1].parts[1].question` | What is the variance of the average of 50 bagged trees' predictions for this listing? Give you… | correct | same basis as the row above for this screen or item |
| `items[1].parts[1].widget.answer` | key = 0.02 | correct | same basis as the row above for this screen or item |
| `items[1].parts[1].widget.wrong[0]` | slip independent = 0.0024 | correct | same basis as the row above for this screen or item |
| `items[1].parts[1].widget.wrong[1]` | slip floor = 0.018 | correct | same basis as the row above for this screen or item |
| `items[1].parts[1].widget.wrong[2]` | slip one-tree = 0.12 | correct | same basis as the row above for this screen or item |
| `items[1].parts[1].feedback.correct` | $0.15 \times 0.12 + 0.85 \times 0.12/50 = 0.018 + 0.00204 = 0.0200$. | correct | same basis as the row above for this screen or item |
| `items[1].parts[1].feedback.generic` | Not quite right. Use $\rho\sigma^2 + (1 - \rho)\sigma^2/B$ with the bagged trees' numbers. | correct | same basis as the row above for this screen or item |
| `items[1].parts[1].feedback.byKey.independent` | $\sigma^2/B$ assumes independent trees. Add the floor $\rho\sigma^2 = 0.018$ and use $(1 - \rh… | correct | same basis as the row above for this screen or item |
| `items[1].parts[1].feedback.byKey.floor` | 0.018 is the floor alone. Add $(1 - \rho)\sigma^2/B = 0.00204$. | correct | same basis as the row above for this screen or item |
| `items[1].parts[1].feedback.byKey.one-tree` | 0.12 is one tree's variance. Averaging 50 correlated trees brings it down towards the floor. | correct | same basis as the row above for this screen or item |
| `items[1].parts[1].explain.text` | The floor is $\rho\sigma^2 = 0.15 \times 0.12 = 0.018$. The shrinking part is $0.85 \times 0.1… | correct | same basis as the row above for this screen or item |
| `items[1].parts[2].question` | What is the variance of the average of 50 forest trees' predictions? Give your answer to 4 dec… | correct | same basis as the row above for this screen or item |
| `items[1].parts[2].widget.answer` | key = 0.0118 | correct | same basis as the row above for this screen or item |
| `items[1].parts[2].widget.wrong[0]` | slip floor = 0.009 | correct | same basis as the row above for this screen or item |
| `items[1].parts[2].widget.wrong[1]` | slip independent = 0.003 | correct | same basis as the row above for this screen or item |
| `items[1].parts[2].widget.wrong[2]` | slip swapped = 0.02505 | correct | same basis as the row above for this screen or item |
| `items[1].parts[2].feedback.correct` | $0.06 \times 0.15 + 0.94 \times 0.15/50 = 0.009 + 0.00282 = 0.0118$. | correct | same basis as the row above for this screen or item |
| `items[1].parts[2].feedback.generic` | Not quite right. Use $\rho\sigma^2 + (1 - \rho)\sigma^2/B$ with $\sigma^2 = 0.15$ and $\rho = … | correct | same basis as the row above for this screen or item |
| `items[1].parts[2].feedback.byKey.floor` | 0.009 is the forest's floor alone. Add $(1 - \rho)\sigma^2/B = 0.00282$. | correct | same basis as the row above for this screen or item |
| `items[1].parts[2].feedback.byKey.independent` | $\sigma^2/B$ assumes independent trees. The forest's trees still share the rows, so add the fl… | correct | same basis as the row above for this screen or item |
| `items[1].parts[2].feedback.byKey.swapped` | You used $\rho = 0.15$ with $\sigma^2 = 0.15$. That gives about 0.025; the forest's trees have… | correct | same basis as the row above for this screen or item |
| `items[1].parts[2].explain.text` | A forest tree has the larger variance, 0.15 against 0.12, and the smaller correlation, 0.06 ag… | correct | same basis as the row above for this screen or item |
| `items[1].parts[3].question` | The forest's variance is $0.009 + 0.141/B$ and bagging's is $0.018 + 0.102/B$. What is the sma… | correct | same basis as the row above for this screen or item |
| `items[1].parts[3].widget.answer` | key = 5 | correct | same basis as the row above for this screen or item |
| `items[1].parts[3].widget.wrong[0]` | slip round-down = 4 | correct | same basis as the row above for this screen or item |
| `items[1].parts[3].widget.wrong[1]` | slip one = 1 | correct | same basis as the row above for this screen or item |
| `items[1].parts[3].widget.wrong[2]` | slip ratio = 16 | correct | same basis as the row above for this screen or item |
| `items[1].parts[3].feedback.correct` | $0.009 + 0.141/B < 0.018 + 0.102/B$ when $0.039/B < 0.009$, so $B > 4.33$: from 5 trees on. | correct | same basis as the row above for this screen or item |
| `items[1].parts[3].feedback.generic` | Not quite right. Set the two variances equal, solve for $B$, and take the next whole number. | correct | same basis as the row above for this screen or item |
| `items[1].parts[3].feedback.byKey.round-down` | $B > 4.33$, and 4 trees is below that: the forest is still 0.04425 against 0.0435. Round up to… | correct | same basis as the row above for this screen or item |
| `items[1].parts[3].feedback.byKey.one` | With one tree the variance is one tree's, and the forest's trees are noisier: 0.15 against 0.1… | correct | same basis as the row above for this screen or item |
| `items[1].parts[3].feedback.byKey.ratio` | You divided 0.141 by 0.009. Collect both $1/B$ terms first: $0.039/B < 0.009$. | correct | same basis as the row above for this screen or item |
| `items[1].parts[3].explain.text` | Subtract: the forest wins when $0.141/B - 0.102/B < 0.018 - 0.009$, that is $0.039/B < 0.009$.… | correct | same basis as the row above for this screen or item |
| `items[2].prose` | A custody desk's forest of 4 trees predicts whether an equity trade will settle late. It score… | correct | Forest average 0.72; partial dependence 0.45 and 0.20 (Friedman 2001 section 8.2); cross-border rise 0.46, domestic 0.04 (script key.problems-2.i2p0 to i2p3). |
| `items[2].parts[0].question` | For trade 1 at size 20%, the four trees give $P(\text{late})$ of 0.60, 0.80, 0.70 and 0.78. Wh… | correct | same basis as the row above for this screen or item |
| `items[2].parts[0].widget.answer` | key = 0.72 | correct | same basis as the row above for this screen or item |
| `items[2].parts[0].widget.wrong[0]` | slip sum = 2.88 | correct | same basis as the row above for this screen or item |
| `items[2].parts[0].widget.wrong[1]` | slip max = 0.8 | correct | same basis as the row above for this screen or item |
| `items[2].parts[0].widget.wrong[2]` | slip vote = 1.0 | correct | same basis as the row above for this screen or item |
| `items[2].parts[0].feedback.correct` | A forest averages its trees' probabilities: $(0.60 + 0.80 + 0.70 + 0.78)/4 = 0.72$. | correct | same basis as the row above for this screen or item |
| `items[2].parts[0].feedback.generic` | Not quite right. Average the four trees' probabilities. | correct | same basis as the row above for this screen or item |
| `items[2].parts[0].feedback.byKey.sum` | 2.88 is the four probabilities added. The forest averages them. | correct | same basis as the row above for this screen or item |
| `items[2].parts[0].feedback.byKey.max` | 0.80 is the most pessimistic tree. The forest takes the mean of all four. | correct | same basis as the row above for this screen or item |
| `items[2].parts[0].feedback.byKey.vote` | All four trees are above 0.5, but the forest reports the average probability, not the share vo… | correct | same basis as the row above for this screen or item |
| `items[2].parts[0].explain.text` | The four probabilities add to 2.88. Dividing by the 4 trees gives 0.72. This average is what m… | correct | same basis as the row above for this screen or item |
| `items[2].parts[1].question` | Partial dependence at size 20% sets size to 20% on all six trades and averages the forest's $P… | correct | same basis as the row above for this screen or item |
| `items[2].parts[1].widget.answer` | key = 0.45 | correct | same basis as the row above for this screen or item |
| `items[2].parts[1].widget.wrong[0]` | slip sum = 2.7 | correct | same basis as the row above for this screen or item |
| `items[2].parts[1].widget.wrong[1]` | slip first = 0.72 | correct | same basis as the row above for this screen or item |
| `items[2].parts[1].widget.wrong[2]` | slip five = 0.4 | correct | same basis as the row above for this screen or item |
| `items[2].parts[1].feedback.correct` | The six predictions add to $0.72 + 0.84 + 0.66 + 0.14 + 0.22 + 0.12 = 2.70$. Their mean is $2.… | correct | same basis as the row above for this screen or item |
| `items[2].parts[1].feedback.generic` | Not quite right. Add all six predictions, including trade 1, and divide by 6. | correct | same basis as the row above for this screen or item |
| `items[2].parts[1].feedback.byKey.sum` | 2.70 is the total. Divide it by the six trades. | correct | same basis as the row above for this screen or item |
| `items[2].parts[1].feedback.byKey.first` | 0.72 is trade 1 alone. Average all six trades. | correct | same basis as the row above for this screen or item |
| `items[2].parts[1].feedback.byKey.five` | You left out trade 1. Include 0.72 and divide by 6. | correct | same basis as the row above for this screen or item |
| `items[2].parts[1].explain.text` | Set size to 20% on every trade, predict, and average. The six predictions add to 2.70, so the … | correct | same basis as the row above for this screen or item |
| `items[2].parts[2].question` | At size 5% the six predictions are 0.28, 0.36, 0.20, 0.10, 0.14 and 0.12. Using 0.45 from part… | correct | same basis as the row above for this screen or item |
| `items[2].parts[2].widget.answer` | key = 0.25 | correct | same basis as the row above for this screen or item |
| `items[2].parts[2].widget.wrong[0]` | slip start = 0.2 | correct | same basis as the row above for this screen or item |
| `items[2].parts[2].widget.wrong[1]` | slip ratio = 2.25 | correct | same basis as the row above for this screen or item |
| `items[2].parts[2].widget.wrong[2]` | slip sum = 0.65 | correct | same basis as the row above for this screen or item |
| `items[2].parts[2].feedback.correct` | At 5% the six predictions add to 1.20, a mean of 0.20. The rise is $0.45 - 0.20 = 0.25$. | correct | same basis as the row above for this screen or item |
| `items[2].parts[2].feedback.generic` | Not quite right. Average the six values at 5%, then subtract that from 0.45. | correct | same basis as the row above for this screen or item |
| `items[2].parts[2].feedback.byKey.start` | 0.20 is the partial dependence at 5%. The rise is its difference from 0.45. | correct | same basis as the row above for this screen or item |
| `items[2].parts[2].feedback.byKey.ratio` | 2.25 divides 0.45 by 0.20. The rise is the difference. | correct | same basis as the row above for this screen or item |
| `items[2].parts[2].feedback.byKey.sum` | You added the two averages. Subtract the one at 5% from the one at 20%. | correct | same basis as the row above for this screen or item |
| `items[2].parts[2].explain.text` | $1.20/6 = 0.20$ at 5%. So the curve rises by $0.45 - 0.20 = 0.25$ between the two sizes. That … | correct | same basis as the row above for this screen or item |
| `items[2].parts[3].question` | The three domestic trades rise by 0.04 on average. Using 0.25 from part 3 for all six trades, … | correct | same basis as the row above for this screen or item |
| `items[2].parts[3].widget.answer` | key = 0.46 | correct | same basis as the row above for this screen or item |
| `items[2].parts[3].widget.wrong[0]` | slip pd = 0.25 | correct | same basis as the row above for this screen or item |
| `items[2].parts[3].widget.wrong[1]` | slip double = 0.5 | correct | same basis as the row above for this screen or item |
| `items[2].parts[3].widget.wrong[2]` | slip added = 0.29 | correct | same basis as the row above for this screen or item |
| `items[2].parts[3].feedback.correct` | Cross-border and domestic trades are three each, so $0.25 = \tfrac12(u + 0.04)$. That gives $u… | correct | same basis as the row above for this screen or item |
| `items[2].parts[3].feedback.generic` | Not quite right. The six-trade average is the mean of the cross-border rise and the domestic r… | correct | same basis as the row above for this screen or item |
| `items[2].parts[3].feedback.byKey.pd` | 0.25 is the average over all six. The cross-border trades alone rise by more. | correct | same basis as the row above for this screen or item |
| `items[2].parts[3].feedback.byKey.double` | 0.50 is twice 0.25. The domestic trades' 0.04 is part of that total, so take it away. | correct | same basis as the row above for this screen or item |
| `items[2].parts[3].feedback.byKey.added` | You added 0.04. The cross-border rise is above the average, so solve $0.25 = \tfrac12(u + 0.04… | correct | same basis as the row above for this screen or item |
| `items[2].parts[3].explain.text` | The cross-border and domestic trades carry equal weight, so 0.25 is the mean of the cross-bord… | correct | same basis as the row above for this screen or item |
| `items[2].parts[4].question` | A trader asks whether size matters for late settlement. What should the desk say? | correct | same basis as the row above for this screen or item |
| `items[2].parts[4].widget.options[0].text` | On average 0.25, but 0.46 for cross-border trades and 0.04 for domestic ones | correct | same basis as the row above for this screen or item |
| `items[2].parts[4].widget.options[1].text` | Size raises every trade's chance of settling late by 0.25 | correct | same basis as the row above for this screen or item |
| `items[2].parts[4].widget.options[1].why` | 0.25 is an average over all six trades. Domestic trades rise by only 0.04. | correct | same basis as the row above for this screen or item |
| `items[2].parts[4].widget.options[2].text` | Size hardly matters, because domestic trades barely move | correct | same basis as the row above for this screen or item |
| `items[2].parts[4].widget.options[2].why` | Cross-border trades rise by 0.46, so size matters a great deal for half of these trades. | correct | same basis as the row above for this screen or item |
| `items[2].parts[4].widget.options[3].text` | Size causes late settlement, so the desk should cap it | correct | same basis as the row above for this screen or item |
| `items[2].parts[4].widget.options[3].why` | The forest shows how its predictions move with size, not what causes late settlement. A cap ne… | correct | same basis as the row above for this screen or item |
| `items[2].parts[4].feedback.correct` | A single curve of averages hid a split by cross-border status. Quote it by group. | correct | same basis as the row above for this screen or item |
| `items[2].parts[4].feedback.generic` | Not quite right. Compare the average rise with the rise inside each group. | correct | same basis as the row above for this screen or item |
| `items[2].parts[4].explain.text` | The average rise of 0.25 describes neither group: it is 0.46 for cross-border trades and 0.04 … | correct | same basis as the row above for this screen or item |
| `items[3].prose` | A market maker forecasts the next minute's price move, in ticks, from order-book imbalance. Si… | correct | OOB rows, least-squares stumps on the resamples with repeats counted, OOB MSE 2.75, bagged forecast 1 (script problems-2.i3_stumps, key.problems-2.i3p1 to i3p4). |
| `items[3].parts[0].question` | Which rows are out of bag for tree A? Type the row numbers separated by a comma. | correct | same basis as the row above for this screen or item |
| `items[3].parts[0].widget.answers` | key set = [2, 5] | correct | same basis as the row above for this screen or item |
| `items[3].parts[0].widget.wrong[0]` | slip repeats = "0, 4" | correct | same basis as the row above for this screen or item |
| `items[3].parts[0].widget.wrong[1]` | slip drawn-once = "1, 3" | correct | same basis as the row above for this screen or item |
| `items[3].parts[0].feedback.correct` | Tree A drew rows 0, 1, 3 and 4, some twice. Rows 2 and 5 never appear. | correct | same basis as the row above for this screen or item |
| `items[3].parts[0].feedback.generic` | Not quite right. List the rows whose numbers never appear in tree A's resample. | correct | same basis as the row above for this screen or item |
| `items[3].parts[0].feedback.byKey.repeats` | Rows 0 and 4 were drawn twice by tree A; they are also tree B's out-of-bag rows. Out of bag fo… | correct | same basis as the row above for this screen or item |
| `items[3].parts[0].feedback.byKey.drawn-once` | Rows 1 and 3 were drawn once each, so tree A saw them. Look for rows it never drew. | correct | same basis as the row above for this screen or item |
| `items[3].parts[0].feedback.byKey.count` | This question needs the rows tree A never drew. There are two of them. | correct | same basis as the row above for this screen or item |
| `items[3].parts[0].explain.text` | Tree A's six draws hold only four distinct rows, because rows 0 and 4 came twice. Rows 2 and 5… | correct | same basis as the row above for this screen or item |
| `items[3].parts[1].question` | Tree A is a stump fitted by least squares on its own resample, repeats counted. What does it f… | correct | same basis as the row above for this screen or item |
| `items[3].parts[1].widget.answer` | key = 3 | correct | same basis as the row above for this screen or item |
| `items[3].parts[1].widget.wrong[0]` | slip no-repeats = 2.5 | correct | same basis as the row above for this screen or item |
| `items[3].parts[1].widget.wrong[1]` | slip own-value = 4 | correct | same basis as the row above for this screen or item |
| `items[3].parts[1].widget.wrong[2]` | slip no-split = 0 | correct | same basis as the row above for this screen or item |
| `items[3].parts[1].feedback.correct` | Tree A's best split is between imbalances $-0.4$ and $0.2$, at $-0.1$. Row 5 goes right, to ro… | correct | same basis as the row above for this screen or item |
| `items[3].parts[1].feedback.generic` | Not quite right. Try each midpoint on tree A's six draws and keep the one with the least squar… | correct | same basis as the row above for this screen or item |
| `items[3].parts[1].feedback.byKey.no-repeats` | You averaged rows 3 and 4 once each. Row 4 was drawn twice, so it counts twice: $(1 + 4 + 4)/3… | correct | same basis as the row above for this screen or item |
| `items[3].parts[1].feedback.byKey.own-value` | 4 is row 5's own move. Tree A never saw row 5; it forecasts the mean of the leaf row 5 falls i… | correct | same basis as the row above for this screen or item |
| `items[3].parts[1].feedback.byKey.no-split` | 0 is the mean of all six of tree A's draws. The stump first splits them, and row 5 lands in on… | correct | same basis as the row above for this screen or item |
| `items[3].parts[1].explain.text` | On tree A's draws, $-4, -4, -1$ against $1, 4, 4$ leaves squared error $6 + 6 = 12$; the other… | correct | same basis as the row above for this screen or item |
| `items[3].parts[2].question` | Tree B is fitted the same way. What does it forecast for its out-of-bag row 0, in ticks? | correct | same basis as the row above for this screen or item |
| `items[3].parts[2].widget.answer` | key = -1 | correct | same basis as the row above for this screen or item |
| `items[3].parts[2].widget.wrong[0]` | slip no-repeats = -0.67 | correct | same basis as the row above for this screen or item |
| `items[3].parts[2].widget.wrong[1]` | slip own-value = -4 | correct | same basis as the row above for this screen or item |
| `items[3].parts[2].widget.wrong[2]` | slip wrong-split = -1.67 | correct | same basis as the row above for this screen or item |
| `items[3].parts[2].widget.wrong[3]` | slip sign = 1 | correct | same basis as the row above for this screen or item |
| `items[3].parts[2].feedback.correct` | Tree B's best split is between $0.2$ and $0.8$, at 0.5. Row 0 goes left, to rows 1, 2, 2 and 3… | correct | same basis as the row above for this screen or item |
| `items[3].parts[2].feedback.generic` | Not quite right. Find tree B's best midpoint on its own draws, then read the mean of row 0's l… | correct | same basis as the row above for this screen or item |
| `items[3].parts[2].feedback.byKey.no-repeats` | You counted row 2 once. It was drawn twice: $(-1 - 2 - 2 + 1)/4 = -1$. | correct | same basis as the row above for this screen or item |
| `items[3].parts[2].feedback.byKey.own-value` | $-4$ is row 0's own move. Tree B never drew row 0; it forecasts its leaf's mean. | correct | same basis as the row above for this screen or item |
| `items[3].parts[2].feedback.byKey.wrong-split` | You split tree B at $-0.05$, between $-0.3$ and $0.2$. Splitting at 0.5 leaves less squared er… | correct | same basis as the row above for this screen or item |
| `items[3].parts[2].feedback.byKey.sign` | You dropped the sign. The left leaf's moves average to a fall: $-1$. | correct | same basis as the row above for this screen or item |
| `items[3].parts[2].explain.text` | On tree B's draws the split at 0.5 leaves $-1, -2, -2, 1$ with error 6 and $4, 4$ with 0. The … | correct | same basis as the row above for this screen or item |
| `items[3].parts[3].question` | Rows 1 and 3 were drawn by both trees and get no out-of-bag forecast; skip them. Tree A splits… | correct | same basis as the row above for this screen or item |
| `items[3].parts[3].widget.answer` | key = 2.75 | correct | same basis as the row above for this screen or item |
| `items[3].parts[3].widget.wrong[0]` | slip all-six = 1.83 | correct | same basis as the row above for this screen or item |
| `items[3].parts[3].widget.wrong[1]` | slip sum = 11 | correct | same basis as the row above for this screen or item |
| `items[3].parts[3].widget.wrong[2]` | slip unsquared = 1.25 | correct | same basis as the row above for this screen or item |
| `items[3].parts[3].feedback.correct` | Row 2: $-3$ against $-2$, error 1. Row 5: 3 against 4, error 1. Row 0: $-1$ against $-4$, erro… | correct | same basis as the row above for this screen or item |
| `items[3].parts[3].feedback.generic` | Not quite right. Forecast each out-of-bag row with the tree that missed it, square the errors,… | correct | same basis as the row above for this screen or item |
| `items[3].parts[3].feedback.byKey.all-six` | You divided by all six rows. Rows 1 and 3 have no out-of-bag forecast, so average over four. | correct | same basis as the row above for this screen or item |
| `items[3].parts[3].feedback.byKey.sum` | 11 is the sum of the squared errors. Divide by the four rows that have a forecast. | correct | same basis as the row above for this screen or item |
| `items[3].parts[3].feedback.byKey.unsquared` | You averaged the sizes of the errors, $1 + 1 + 3 + 0$. Square them first. | correct | same basis as the row above for this screen or item |
| `items[3].parts[3].explain.text` | Row 2 at $-0.3$ is left of $-0.1$, so tree A says $-3$; row 4 at 0.6 is right of 0.5, so tree … | correct | same basis as the row above for this screen or item |
| `items[3].parts[4].question` | Using the same two stumps, what does the bagged model forecast for a new imbalance of 0.3, in … | correct | same basis as the row above for this screen or item |
| `items[3].parts[4].widget.answer` | key = 1 | correct | same basis as the row above for this screen or item |
| `items[3].parts[4].widget.wrong[0]` | slip tree-a = 3 | correct | same basis as the row above for this screen or item |
| `items[3].parts[4].widget.wrong[1]` | slip tree-b = -1 | correct | same basis as the row above for this screen or item |
| `items[3].parts[4].widget.wrong[2]` | slip sum = 2 | correct | same basis as the row above for this screen or item |
| `items[3].parts[4].feedback.correct` | Tree A: 0.3 is above $-0.1$, so 3. Tree B: 0.3 is below 0.5, so $-1$. The bagged forecast is $… | correct | same basis as the row above for this screen or item |
| `items[3].parts[4].feedback.generic` | Not quite right. Ask each stump for its forecast at 0.3, then average the two. | correct | same basis as the row above for this screen or item |
| `items[3].parts[4].feedback.byKey.tree-a` | 3 is tree A alone. Bagging averages both trees. | correct | same basis as the row above for this screen or item |
| `items[3].parts[4].feedback.byKey.tree-b` | $-1$ is tree B alone. Bagging averages both trees. | correct | same basis as the row above for this screen or item |
| `items[3].parts[4].feedback.byKey.sum` | You added the two forecasts. Bagging averages them. | correct | same basis as the row above for this screen or item |
| `items[3].parts[4].explain.text` | The two stumps disagree at 0.3, because each split where its own resample put the jump. Their … | correct | same basis as the row above for this screen or item |

## l9-fixing-mistakes.json

| JSON path | Claim | Verdict | Basis |
|---|---|---|---|
| `objectives[0]` | Fit trees to residuals one after another. | correct | Restates screens 1 to 8; ISLR algorithm 8.2, ESL 10.3 and 10.11. |
| `objectives[1]` | Contrast boosting's sequential small trees with bagging's parallel deep trees. | correct | same basis as the row above for this screen or item |
| `screens[0].prose` | Six trades of 1 to 6 lots, and the slippage each one paid, in bp. A **stump**, a tree with one… | correct | Least-squares stump on y = 3, 3, 6, 6, 7, 11: split at 5.5 leaves SSE 14 (against 17 at 2.5 and 4.5); leaf means 5 and 11; residuals -2, -2, 1, 1, 2, 0 (script l9.six). Residual = y - fitted (ISLR 3.1). |
| `screens[0].question` | Fill in the stump's prediction and the error it leaves, $y - \hat y$, for each trade. | correct | same basis as the row above for this screen or item |
| `screens[0].widget.rows[0][2].answer` | key = 5 | correct | same basis as the row above for this screen or item |
| `screens[0].widget.rows[0][3].answer` | key = -2 | correct | same basis as the row above for this screen or item |
| `screens[0].widget.rows[1][2].answer` | key = 5 | correct | same basis as the row above for this screen or item |
| `screens[0].widget.rows[1][3].answer` | key = -2 | correct | same basis as the row above for this screen or item |
| `screens[0].widget.rows[2][2].answer` | key = 5 | correct | same basis as the row above for this screen or item |
| `screens[0].widget.rows[2][3].answer` | key = 1 | correct | same basis as the row above for this screen or item |
| `screens[0].widget.rows[3][2].answer` | key = 5 | correct | same basis as the row above for this screen or item |
| `screens[0].widget.rows[3][3].answer` | key = 1 | correct | same basis as the row above for this screen or item |
| `screens[0].widget.rows[4][2].answer` | key = 5 | correct | same basis as the row above for this screen or item |
| `screens[0].widget.rows[4][3].answer` | key = 2 | correct | same basis as the row above for this screen or item |
| `screens[0].widget.rows[5][2].answer` | key = 11 | correct | same basis as the row above for this screen or item |
| `screens[0].widget.rows[5][3].answer` | key = 0 | correct | same basis as the row above for this screen or item |
| `screens[0].hints[0].text` | Read the stump: is the trade's size at most 5.5 lots? | correct | same basis as the row above for this screen or item |
| `screens[0].hints[1].text` | Five trades go left and predict 5 bp; the 6-lot trade goes right. | correct | same basis as the row above for this screen or item |
| `screens[0].hints[2].text` | Predictions 5, 5, 5, 5, 5, 11. Then subtract: 3 − 5 = −2, and so on. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.correct` | The stump leaves −2, −2, 1, 1, 2 and 0 bp. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.generic` | Not quite right. Each prediction is the leaf the trade lands in; the left-over is the slippage… | correct | same basis as the row above for this screen or item |
| `screens[0].explain.text` | The stump gets the 6-lot trade exactly. It is 2 bp high on the two small trades and up to 2 bp… | correct | same basis as the row above for this screen or item |
| `screens[1].prose` | The residuals still have a pattern, so fit a second stump to them, not to the slippage. It spl… | correct | Stump on the residuals: split at 2.5, leaf means -2 and (1 + 1 + 2 + 0)/4 = 1; sums 3, 3, 6, 6, 6, 12; SSE 14 to 2 (script l9.six). Boosting as stagewise fitting of residuals: ISLR algorithm 8.2; ESL algorithm 10.3 with squared loss; Friedman (2001). |
| `screens[1].question` | Fill in the second stump's output and the new prediction, first stump plus second. | correct | same basis as the row above for this screen or item |
| `screens[1].widget.rows[0][3].answer` | key = -2 | correct | same basis as the row above for this screen or item |
| `screens[1].widget.rows[0][4].answer` | key = 3 | correct | same basis as the row above for this screen or item |
| `screens[1].widget.rows[1][3].answer` | key = -2 | correct | same basis as the row above for this screen or item |
| `screens[1].widget.rows[1][4].answer` | key = 3 | correct | same basis as the row above for this screen or item |
| `screens[1].widget.rows[2][3].answer` | key = 1 | correct | same basis as the row above for this screen or item |
| `screens[1].widget.rows[2][4].answer` | key = 6 | correct | same basis as the row above for this screen or item |
| `screens[1].widget.rows[3][3].answer` | key = 1 | correct | same basis as the row above for this screen or item |
| `screens[1].widget.rows[3][4].answer` | key = 6 | correct | same basis as the row above for this screen or item |
| `screens[1].widget.rows[4][3].answer` | key = 1 | correct | same basis as the row above for this screen or item |
| `screens[1].widget.rows[4][4].answer` | key = 6 | correct | same basis as the row above for this screen or item |
| `screens[1].widget.rows[5][3].answer` | key = 1 | correct | same basis as the row above for this screen or item |
| `screens[1].widget.rows[5][4].answer` | key = 12 | correct | same basis as the row above for this screen or item |
| `screens[1].hints[0].text` | Which leaf does each trade fall into on the second stump? | correct | same basis as the row above for this screen or item |
| `screens[1].hints[1].text` | Trades of 1 and 2 lots get −2; the rest get +1. | correct | same basis as the row above for this screen or item |
| `screens[1].hints[2].text` | Second stump: −2, −2, 1, 1, 1, 1. Add it to the first: 3, 3, 6, 6, 6, 12. | correct | same basis as the row above for this screen or item |
| `screens[1].feedback.correct` | The sum predicts 3, 3, 6, 6, 6 and 12 bp. | correct | same basis as the row above for this screen or item |
| `screens[1].feedback.generic` | Not quite right. The second stump's output is its leaf value; the sum adds it to the first stu… | correct | same basis as the row above for this screen or item |
| `screens[1].explain.text` | Four of the six trades are now exact. The residuals are 0, 0, 0, 0, 1 and −1, and their sum of… | correct | same basis as the row above for this screen or item |
| `screens[2].prose` | Now 40 trades and their price impact. We repeat your two steps: fit a stump to the residuals, … | correct | Train MSE at 1, 5, 20, 100 stumps on make_trades(7) refit (script l9.stages); test MSE needs the authors' 400 test trades, located by seed search in the same script. Irreducible error is the noise variance 3^2 = 9 (ESL eq. 7.9). |
| `screens[2].canvas.derive.caption` | {{k < 0.5 ? "1 stump" : ns[k] + " stumps"}}: train MSE {{fixed(tr[k], 2)}}, test MSE {{fixed(t… | correct | same basis as the row above for this screen or item |
| `screens[2].question` | Which stage has the lowest test MSE? | correct | same basis as the row above for this screen or item |
| `screens[2].widget.options[0].text` | 1 stump | correct | same basis as the row above for this screen or item |
| `screens[2].widget.options[0].why` | One stump is a single step: train and test MSE are both above 17. | correct | same basis as the row above for this screen or item |
| `screens[2].widget.options[1].text` | 5 stumps | correct | same basis as the row above for this screen or item |
| `screens[2].widget.options[1].why` | Five stumps catch the bend; test MSE is 10.59, and 20 stumps do a little better. | correct | same basis as the row above for this screen or item |
| `screens[2].widget.options[2].text` | 20 stumps | correct | same basis as the row above for this screen or item |
| `screens[2].widget.options[3].text` | 100 stumps | correct | same basis as the row above for this screen or item |
| `screens[2].widget.options[3].why` | You chose the stage that fits the 40 trades best. Its test MSE, 11.34, is the worst of the las… | correct | same basis as the row above for this screen or item |
| `screens[2].hints[0].text` | Read the test MSE in the caption, not the train MSE. | correct | same basis as the row above for this screen or item |
| `screens[2].hints[1].text` | Train MSE falls at every stage. Test MSE does not. | correct | same basis as the row above for this screen or item |
| `screens[2].hints[2].text` | Test MSE: 17.28, 10.59, 10.20, 11.34. | correct | same basis as the row above for this screen or item |
| `screens[2].feedback.correct` | Twenty stumps give the lowest test MSE of the four, 10.20 bp². | correct | same basis as the row above for this screen or item |
| `screens[2].feedback.generic` | Not quite right. Compare the test MSE across the four stages. | correct | same basis as the row above for this screen or item |
| `screens[2].explain.text` | Train MSE falls from 16.68 to 1.64 as stumps are added. Test MSE falls to 10.20 at 20 stumps, … | correct | same basis as the row above for this screen or item |
| `screens[3].prose` | Write the loop you have been doing. Start every prediction at 0, fit a stump to what is left, … | correct | Expected lists reproduced with sklearn 1.6.1 (script l9.six, l9.stages) and by the page grader. Round 3: residuals 0, 0, 0, 0, 1, -1; best split 5.5 with means 0.2 and -1. |
| `screens[3].question` | Complete `boost_stumps` so it returns the predictions on `x` after `n_rounds` stumps, rounded … | correct | same basis as the row above for this screen or item |
| `screens[3].widget.how` | Check runs 7 hidden tests: the six trades, `make_trades(seed, n)` (already defined), and 0 rou… | correct | same basis as the row above for this screen or item |
| `screens[3].widget.solution` | solution code: return np.round(pred, 4) | correct | same basis as the row above for this screen or item |
| `screens[3].widget.tests[0]` | 7 hidden tests, expected values | correct | same basis as the row above for this screen or item |
| `screens[3].hints[0].text` | Each round's target is `y - pred`, not `y`. | correct | same basis as the row above for this screen or item |
| `screens[3].hints[1].text` | Fit the stump on `X` and `y - pred`, then add `tree.predict(X)`. | correct | same basis as the row above for this screen or item |
| `screens[3].hints[2].text` | `tree = DecisionTreeRegressor(max_depth=1, random_state=0).fit(X, y - pred)` and `pred = pred … | correct | same basis as the row above for this screen or item |
| `screens[3].feedback.correct` | Your loop reproduces the table: 5, then 3, 3, 6, 6, 6, 12. | correct | same basis as the row above for this screen or item |
| `screens[3].feedback.generic` | Some tests failed. Fit each stump to `y - pred`, add its predictions, and start from zeros. | correct | same basis as the row above for this screen or item |
| `screens[3].explain.text` | Round 3 splits at 5.5 again and gives 3.2, 3.2, 6.2, 6.2, 6.2 and 11. A split can come back: e… | correct | same basis as the row above for this screen or item |
| `screens[4].prose` | Track the training fit round by round: after each stump, the sum of squared residuals on the t… | correct | Leaf means minimise the squared error within each leaf, so the fitted stump's SSE is at most that of the zero prediction; training SSE is non-increasing (ESL 10.3 forward stagewise). Sequence 14, 2, 0.8, 0.32, 0.128 and monotonicity over 100 rounds checked in script l9.six and l9.monotone. |
| `screens[4].question` | Complete `residuals_after` so it returns that sum after every round, each rounded to 4 places. | correct | same basis as the row above for this screen or item |
| `screens[4].widget.how` | Check runs 6 hidden tests, including six equal slippages. One checks that the list never rises… | correct | same basis as the row above for this screen or item |
| `screens[4].widget.solution` | solution code: return out | correct | same basis as the row above for this screen or item |
| `screens[4].widget.tests[0]` | 6 hidden tests, expected values | correct | same basis as the row above for this screen or item |
| `screens[4].hints[0].text` | The residual after a round is `y - pred` with the new `pred`. | correct | same basis as the row above for this screen or item |
| `screens[4].hints[1].text` | Square the residuals, add them up, round to 4 places. | correct | same basis as the row above for this screen or item |
| `screens[4].hints[2].text` | `out.append(round(float(np.sum((y - pred) ** 2)), 4))`. | correct | same basis as the row above for this screen or item |
| `screens[4].feedback.correct` | The training error never rises: each stump can only remove error, or none. | correct | same basis as the row above for this screen or item |
| `screens[4].feedback.generic` | Some tests failed. After each round, append the rounded sum of squared residuals. | correct | same basis as the row above for this screen or item |
| `screens[4].explain.text` | A stump fitted by least squares never does worse than predicting 0 for the residuals, so train… | correct | same basis as the row above for this screen or item |
| `screens[5].prose` | After boosting, what do we keep? Not the residuals: the list of stumps. A new trade gets each … | correct | Additive expansion f(x) = sum of f_b(x): ESL eq. 10.28. Expected sums reproduced by the page grader. |
| `screens[5].question` | Complete `ensemble_predict(trees, x_query)`: the sum of every tree's prediction at each query … | correct | same basis as the row above for this screen or item |
| `screens[5].widget.how` | Check runs 5 hidden tests on stumps from `fit_stumps(x, y, n_rounds)`, which is already define… | correct | same basis as the row above for this screen or item |
| `screens[5].widget.solution` | solution code: return np.round(total, 4) | correct | same basis as the row above for this screen or item |
| `screens[5].widget.tests[0]` | 5 hidden tests, expected values | correct | same basis as the row above for this screen or item |
| `screens[5].hints[0].text` | Loop over `trees` and call `.predict(X)` on each. | correct | same basis as the row above for this screen or item |
| `screens[5].hints[1].text` | Start from zeros and keep a running total. | correct | same basis as the row above for this screen or item |
| `screens[5].hints[2].text` | `for tree in trees: total = total + tree.predict(X)`. | correct | same basis as the row above for this screen or item |
| `screens[5].feedback.correct` | The forecast is a sum, and an empty list sums to 0. | correct | same basis as the row above for this screen or item |
| `screens[5].feedback.generic` | Some tests failed. Add every tree's `predict(X)` to a running total that starts at zeros. | correct | same basis as the row above for this screen or item |
| `screens[5].explain.text` | Trades of 3.0 and 3.2 lots get different forecasts after 100 stumps: some stump split between … | correct | same basis as the row above for this screen or item |
| `screens[6].prose` | A colleague finds stumps slow. They boost depth-4 trees on the same 40 trades instead. After 6… | correct | Depth-4 boosting refit on make_trades(7) (script l9.depth4): training MSE after 6 rounds and the test MSE series against stumps. Small trees for boosting: ESL 10.11 (tree size 4 to 8 leaves); ISLR 8.2.3. |
| `screens[6].question` | What does the test MSE say about the depth-4 version? | correct | same basis as the row above for this screen or item |
| `screens[6].widget.options[0].text` | It is worse from round 3 on: deep trees fit the noise in a few rounds and then stop learning | correct | same basis as the row above for this screen or item |
| `screens[6].widget.options[1].text` | It is better, because its training error is far lower | correct | same basis as the row above for this screen or item |
| `screens[6].widget.options[1].why` | You ranked the models by training error. On the 400 new trades depth 4 never gets below 13.1. | correct | same basis as the row above for this screen or item |
| `screens[6].widget.options[2].text` | It ends at the same place, only sooner | correct | same basis as the row above for this screen or item |
| `screens[6].widget.options[2].why` | You expected the same destination by a faster road. Depth 4 settles at 15.1, the stumps at abo… | correct | same basis as the row above for this screen or item |
| `screens[6].widget.options[3].text` | It needs more rounds to catch up | correct | same basis as the row above for this screen or item |
| `screens[6].widget.options[3].why` | You expected more rounds to help. Once the residuals are near 0, later trees add almost nothin… | correct | same basis as the row above for this screen or item |
| `screens[6].hints[0].text` | Compare the two test lines, not the training numbers. | correct | same basis as the row above for this screen or item |
| `screens[6].hints[1].text` | The depth-4 line starts at 13.1 and rises; the stump line falls to about 10. | correct | same basis as the row above for this screen or item |
| `screens[6].hints[2].text` | After 6 rounds depth 4 has fitted the 40 trades almost exactly. Nothing is left for later tree… | correct | same basis as the row above for this screen or item |
| `screens[6].feedback.correct` | Deep trees used up the residuals at once, noise included. | correct | same basis as the row above for this screen or item |
| `screens[6].feedback.generic` | Not quite right. Read the test MSE of each line after a few rounds. | correct | same basis as the row above for this screen or item |
| `screens[6].feedback.byKey.better` | You read the training error as skill. Depth 4 drives it to 0 by fitting the noise. Its test MS… | correct | same basis as the row above for this screen or item |
| `screens[6].feedback.byKey.same` | You expected the same end point. Depth 4 stops at 15.1 bp²; stumps reach 9.86. | correct | same basis as the row above for this screen or item |
| `screens[6].explain.text` | Each depth-4 tree has 16 leaves for 40 trades, so two or three rounds memorise them. Boosting … | correct | same basis as the row above for this screen or item |
| `screens[7].prose` | Boosting fits trees in sequence. Start with $\hat f(x) = 0$ and $r_i = y_i$. For $b = 1, \dots… | correct | ISLR algorithm 8.2 (with shrinkage 1). Boosting is sequential and mainly reduces bias; bagging is parallel and reduces variance: ESL 10.1, 15.1; ISLR 8.2.3. Boosting can overfit as B grows (ISLR 8.2.3), simulated in script l9.stages. |
| `screens[7].question` | Which statement is true of boosting but not of bagging? | correct | same basis as the row above for this screen or item |
| `screens[7].widget.options[0].text` | Tree $b$ cannot be fitted until tree $b-1$ is done | correct | same basis as the row above for this screen or item |
| `screens[7].widget.options[1].text` | Its main job is to cut variance by averaging noisy trees | correct | same basis as the row above for this screen or item |
| `screens[7].widget.options[1].why` | That is bagging's job. Boosting starts from a weak, biased model and cuts bias round by round. | correct | same basis as the row above for this screen or item |
| `screens[7].widget.options[2].text` | It works best with deep, unpruned trees | correct | same basis as the row above for this screen or item |
| `screens[7].widget.options[2].why` | That is bagging again. Deep trees in boosting fit the noise in a few rounds, as the colleague … | correct | same basis as the row above for this screen or item |
| `screens[7].widget.options[3].text` | Adding trees can never hurt the test error | correct | same basis as the row above for this screen or item |
| `screens[7].widget.options[3].why` | That holds roughly for bagging. In boosting the 100-stump model was worse on new trades than t… | correct | same basis as the row above for this screen or item |
| `screens[7].hints[0].text` | Which method needs the previous tree's residuals? | correct | same basis as the row above for this screen or item |
| `screens[7].hints[1].text` | Each boosting tree is fitted to $r_i$, which the last tree changed. | correct | same basis as the row above for this screen or item |
| `screens[7].hints[2].text` | Bagging's trees can be grown on 100 machines at once; boosting's cannot. | correct | same basis as the row above for this screen or item |
| `screens[7].feedback.correct` | Each tree's target depends on every tree before it. | correct | same basis as the row above for this screen or item |
| `screens[7].feedback.generic` | Not quite right. Ask which method can grow its trees all at once. | correct | same basis as the row above for this screen or item |
| `screens[7].explain.text` | Bagging's trees are independent, so they can grow in parallel, and averaging cuts their varian… | correct | same basis as the row above for this screen or item |
| `screens[8].prose` | For up or down days, boosting sums trees on the **log-odds** scale, $F(x)$, and turns it into … | correct | Gradient boosting for binomial deviance works on the log-odds F with p = 1/(1 + e^-F), pseudo-residual y - p: Friedman (2001) section 4.5; ESL table 10.2. F = 0.30, p = 0.574443; 1 - 0.5744 = 0.4256 (script l9.s8). |
| `screens[8].question` | What probability of an up day do the start and two trees give, to 4 places? | correct | same basis as the row above for this screen or item |
| `screens[8].widget.answer` | key = 0.5744 | correct | same basis as the row above for this screen or item |
| `screens[8].widget.accept` | 0.5744: $F = 0.30$ and $1/(1 + e^{-0.3})$. | correct | same basis as the row above for this screen or item |
| `screens[8].widget.wrong[0]` | slip raw = 0.3 | correct | same basis as the row above for this screen or item |
| `screens[8].widget.wrong[1]` | slip add-p = 0.8 | correct | same basis as the row above for this screen or item |
| `screens[8].hints[0].text` | Add the three log-odds numbers first. | correct | same basis as the row above for this screen or item |
| `screens[8].hints[1].text` | $F = 0.10 + 0.35 - 0.15 = 0.30$. | correct | same basis as the row above for this screen or item |
| `screens[8].hints[2].text` | $p = 1/(1 + e^{-0.30}) = 1/1.7408$. | correct | same basis as the row above for this screen or item |
| `screens[8].feedback.correct` | $F = 0.30$, so $p = 0.5744$. | correct | same basis as the row above for this screen or item |
| `screens[8].feedback.generic` | Not quite right. Sum the log-odds, then apply $p = 1/(1 + e^{-F})$. | correct | same basis as the row above for this screen or item |
| `screens[8].feedback.byKey.raw` | That is $F$ itself, on the log-odds scale. Turn it into a probability with $1/(1 + e^{-F})$. | correct | same basis as the row above for this screen or item |
| `screens[8].feedback.byKey.add-p` | You treated each number as a probability and added. The trees add on the log-odds scale. | wrong | Adding the three numbers as probabilities gives 0.30, the other slip; the stored 0.8 is 0.5 + 0.30 (script l9.s8_slip). Finding 6. |
| `screens[8].explain.text` | $F = 0.30$ and $p = 1/(1 + e^{-0.30}) = 0.5744$. Summing on the log-odds scale keeps every $p$… | correct | Gradient boosting for binomial deviance works on the log-odds F with p = 1/(1 + e^-F), pseudo-residual y - p: Friedman (2001) section 4.5; ESL table 10.2. F = 0.30, p = 0.574443; 1 - 0.5744 = 0.4256 (script l9.s8). |
| `screens[9].prose` | A desk forecasts each stock's monthly return with a three-factor linear model. A quant then fi… | correct | Fitting a second model to the first model's residuals and adding it is two stages of forward stagewise additive modelling (ESL 10.3). 1.20 - 0.35 = 0.85; average 0.425. |
| `screens[9].question` | Which description of the desk's model is right? | correct | same basis as the row above for this screen or item |
| `screens[9].widget.options[0].text` | Boosting with two rounds: +0.85%, and the tree only means something added to the factor model | correct | same basis as the row above for this screen or item |
| `screens[9].widget.options[1].text` | Bagging: average the two forecasts, +0.43% | correct | same basis as the row above for this screen or item |
| `screens[9].widget.options[1].why` | You averaged them as a forest would. The tree was fitted to residuals, so it is added, not ave… | correct | same basis as the row above for this screen or item |
| `screens[9].widget.options[2].text` | The tree is a return model in its own right; use −0.35% | correct | same basis as the row above for this screen or item |
| `screens[9].widget.options[2].why` | You expected each stage to be a good model alone. The tree predicts the factor model's error, … | correct | same basis as the row above for this screen or item |
| `screens[9].widget.options[3].text` | The tree replaces the factor model where they disagree | correct | same basis as the row above for this screen or item |
| `screens[9].widget.options[3].why` | Nothing is replaced. The second stage only corrects the first, and its forecast is the sum. | correct | same basis as the row above for this screen or item |
| `screens[9].hints[0].text` | What did the tree learn to predict: returns, or something else? | correct | same basis as the row above for this screen or item |
| `screens[9].hints[1].text` | It was fitted to the factor model's residuals. | correct | same basis as the row above for this screen or item |
| `screens[9].hints[2].text` | Residual model plus base model: $1.20 - 0.35 = 0.85\%$. | correct | same basis as the row above for this screen or item |
| `screens[9].feedback.correct` | Two rounds of boosting, with a linear first learner: +0.85%. | correct | same basis as the row above for this screen or item |
| `screens[9].feedback.generic` | Not quite right. Ask what the second model was fitted to. | correct | same basis as the row above for this screen or item |
| `screens[9].explain.text` | The tree's target was the factor model's residual, exactly as your second stump's was. So the … | correct | same basis as the row above for this screen or item |
| `summary.ideas[0]` | Boosting fits a small tree, takes its residuals, fits the next small tree to them, and adds it… | correct | Restates screens 1 to 8; ISLR algorithm 8.2, ESL 10.3 and 10.11. |
| `summary.ideas[1]` | Training error falls every round. Test error falls, then rises once trees fit noise. So choose… | correct | same basis as the row above for this screen or item |
| `summary.ideas[2]` | Bagging grows deep trees in parallel and averages them to cut variance. Boosting grows small t… | correct | same basis as the row above for this screen or item |
| `summary.formula.tex` | \hat f(x) \leftarrow \hat f(x) + \hat f_b(x), \qquad r_i \leftarrow r_i - \hat f_b(x_i) | correct | same basis as the row above for this screen or item |
| `summary.formula.note` | Each tree is fitted to the current residuals $r_i$. | correct | same basis as the row above for this screen or item |
| `summary.trap` | Deep trees in boosting fit the training data, noise included, in a few rounds. After that no t… | correct | same basis as the row above for this screen or item |
| `quiz[0].prose` | You run `boost_stumps(x, y, 1)` and, separately, fit `DecisionTreeRegressor(max_depth=1)` to `… | correct | With pred = 0 the first target is y, so round 1 is the plain least-squares stump (script l9.q0). |
| `quiz[0].question` | How do their predictions on `x` compare? | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[0].text` | They are identical: one round of boosting from 0 is a plain stump | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[1].text` | Boosting's is better, because it fitted residuals | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[1].why` | With one round the residuals are $y - 0 = y$, so it fits the same target. | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[2].text` | Boosting's is worse, because it starts from 0 | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[2].why` | Starting from 0 only means the first target is $y$ itself; the stump is the same. | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[3].text` | Boosting's is half the stump's | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[3].why` | That would need a learning rate of 0.5. Here each stump is added at full size. | correct | same basis as the row above for this screen or item |
| `quiz[0].feedback.correct` | The first round sees $y$ itself. | correct | same basis as the row above for this screen or item |
| `quiz[0].feedback.generic` | Not quite right. Work out the first round's target. | correct | same basis as the row above for this screen or item |
| `quiz[0].explain.text` | With a prediction of 0, the first residuals are the $y_i$. So round 1 is an ordinary stump, an… | correct | same basis as the row above for this screen or item |
| `quiz[1].prose` | You have 100 machines and want to grow 100 trees as fast as possible. | correct | Forest trees are independent given the data; boosting stages are sequential (ESL 15.1, 10.3). |
| `quiz[1].question` | Which can use all 100 machines at once? | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[0].text` | A random forest, but not boosting | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[1].text` | Boosting, but not a random forest | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[1].why` | You swapped them. Boosting's tree $b$ needs the residuals left by tree $b-1$. | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[2].text` | Both | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[2].why` | Boosting's trees form a chain; each waits for the one before. | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[3].text` | Neither | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[3].why` | A forest's trees are fitted to independent resamples, so they can grow at once. | correct | same basis as the row above for this screen or item |
| `quiz[1].feedback.correct` | Independent trees can be grown in parallel; a chain cannot. | correct | same basis as the row above for this screen or item |
| `quiz[1].feedback.generic` | Not quite right. Ask which trees depend on each other. | correct | same basis as the row above for this screen or item |
| `quiz[1].explain.text` | Each forest tree sees only its own bootstrap sample. Each boosting tree is fitted to residuals… | correct | same basis as the row above for this screen or item |
| `quiz[2].prose` | After 50 rounds on the trade data, the 50th stump alone predicts between −0.4 and +0.1 bp for … | correct | Late stages fit small residuals; each stage is a weak learner (ESL 10.1). |
| `quiz[2].question` | What does that say about the 50th stump? | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[0].text` | Nothing bad: it is a small correction to the sum, not a model of impact | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[1].text` | It is a broken tree and should be removed | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[1].why` | You judged the stump as a model of impact. It predicts the residual left after 49 stumps, whic… | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[2].text` | The whole model has failed, since its trees are poor | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[2].why` | Each tree is meant to be weak. The model is the sum, and the sum fits. | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[3].text` | It should be deeper so it predicts impact properly | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[3].why` | A deep tree would fit the remaining noise. Small residuals call for small corrections. | correct | same basis as the row above for this screen or item |
| `quiz[2].feedback.correct` | Late trees fix little because little is left. | correct | same basis as the row above for this screen or item |
| `quiz[2].feedback.generic` | Not quite right. Ask what the 50th stump was fitted to. | correct | same basis as the row above for this screen or item |
| `quiz[2].explain.text` | By round 50 the residuals are mostly noise, a few bp at most. A stump fitted to them predicts … | correct | same basis as the row above for this screen or item |
| `quiz[3].prose` | On the six trades, the sums of squared residuals were 14 after one stump and 2 after two. A th… | correct | 4 x 0.04 + 0.64 = 0.8; plain sum 0; absolute sum 1.6 (script l9.six). |
| `quiz[3].question` | What is the sum of squared residuals after three stumps? | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.answer` | key = 0.8 | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.accept` | 0.8: $4 \times 0.04 + 0.64$. | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.wrong[0]` | slip sum = 0 | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.wrong[1]` | slip abs = 1.6 | correct | same basis as the row above for this screen or item |
| `quiz[3].feedback.correct` | 0.8, down from 2. | correct | same basis as the row above for this screen or item |
| `quiz[3].feedback.generic` | Not quite right. Square each residual, then add. | correct | same basis as the row above for this screen or item |
| `quiz[3].feedback.byKey.sum` | You added the residuals without squaring them. They cancel to 0, but the fit is not perfect. | correct | same basis as the row above for this screen or item |
| `quiz[3].feedback.byKey.abs` | You added the sizes of the residuals. Square them first. | correct | same basis as the row above for this screen or item |
| `quiz[3].explain.text` | $4 \times 0.2^2 + 0.8^2 + 0 = 0.16 + 0.64 = 0.8$. Training error fell again, as it must. | correct | same basis as the row above for this screen or item |

## l10-small-steps.json

| JSON path | Claim | Verdict | Basis |
|---|---|---|---|
| `objectives[0]` | Tune the learning rate and the number of trees together. | correct | Restates screens 1 to 9; ESL 10.11 and 10.12. |
| `objectives[1]` | Use depth as the interaction order and subsampling as a source of randomness. | correct | same basis as the row above for this screen or item |
| `screens[0].prose` | We boost depth-2 trees to forecast next month's volatility of 300 stock-months, and score each… | correct | Three validation curves refit with sklearn 1.6.1 GradientBoostingRegressor(max_depth=2, random_state=0) on make_vol(11), 300 train and 300 validation (script l10.curves): minima 16.91 at 26, 12.75 at 55, 14.63 at 200; nu = 1 at 200 trees 21.46. Shrinkage: Friedman (2001) section 5; ESL 10.12.1. |
| `screens[0].canvas.derive.caption` | {{n}} trees: $\nu$ = 1 gives {{fixed(va[n - 1], 2)}}, $\nu$ = 0.1 gives {{fixed(vb[n - 1], 2)}… | correct | same basis as the row above for this screen or item |
| `screens[0].question` | Which $\nu$ reaches the lowest validation MSE within 200 trees? | correct | same basis as the row above for this screen or item |
| `screens[0].widget.options[0].text` | $\nu$ = 1 | correct | same basis as the row above for this screen or item |
| `screens[0].widget.options[0].why` | $\nu$ = 1 is lowest for the first few trees. But its best is 16.91, and it climbs to 21.46 by … | correct | same basis as the row above for this screen or item |
| `screens[0].widget.options[1].text` | $\nu$ = 0.1 | correct | same basis as the row above for this screen or item |
| `screens[0].widget.options[2].text` | $\nu$ = 0.01 | correct | same basis as the row above for this screen or item |
| `screens[0].widget.options[2].why` | $\nu$ = 0.01 is still falling at 200 trees, where it reaches 14.63. It has not finished learni… | correct | same basis as the row above for this screen or item |
| `screens[0].hints[0].text` | Look for the lowest point of each curve, wherever it is. | correct | same basis as the row above for this screen or item |
| `screens[0].hints[1].text` | The middle curve dips lowest, somewhere past 50 trees. | correct | same basis as the row above for this screen or item |
| `screens[0].hints[2].text` | Best values: $\nu$ = 1 gives 16.91 at 26 trees and $\nu$ = 0.1 gives 12.75 at 55. $\nu$ = 0.01… | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.correct` | $\nu$ = 0.1 bottoms out at 12.75 %² after 55 trees. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.generic` | Not quite right. Find the lowest point of each curve, not the value at one number of trees. | correct | same basis as the row above for this screen or item |
| `screens[0].explain.text` | $\nu$ = 1 learns fastest and overfits by 26 trees. $\nu$ = 0.1 takes 55 trees and goes much lo… | correct | same basis as the row above for this screen or item |
| `screens[1].prose` | The number $\nu$ is the **learning rate**, or shrinkage. Each tree is added at a fraction of i… | correct | Shrunken update f <- f + nu f_b: ESL eq. 10.41; ISLR algorithm 8.2. Smaller nu needs more trees and usually reaches lower test error (ESL 10.12.1, figure 10.11). Best stages from script l10.curves. |
| `screens[1].question` | Fill in the best number of trees and the best validation MSE for each $\nu$. | correct | same basis as the row above for this screen or item |
| `screens[1].widget.rows[0][1].answer` | key = 26 | correct | same basis as the row above for this screen or item |
| `screens[1].widget.rows[0][2].answer` | key = 16.91 | correct | same basis as the row above for this screen or item |
| `screens[1].widget.rows[1][1].answer` | key = 55 | correct | same basis as the row above for this screen or item |
| `screens[1].widget.rows[1][2].answer` | key = 12.75 | correct | same basis as the row above for this screen or item |
| `screens[1].widget.rows[2][1].answer` | key = 200 | correct | same basis as the row above for this screen or item |
| `screens[1].widget.rows[2][2].answer` | key = 14.63 | correct | same basis as the row above for this screen or item |
| `screens[1].hints[0].text` | Each marker is at the lowest point of its curve. | correct | same basis as the row above for this screen or item |
| `screens[1].hints[1].text` | Read the marker's position for the trees and its label for the MSE. | correct | same basis as the row above for this screen or item |
| `screens[1].hints[2].text` | 26 trees and 16.91; 55 trees and 12.75; 200 trees and 14.63. | correct | same basis as the row above for this screen or item |
| `screens[1].feedback.correct` | $\nu$ = 0.1 needed twice the trees of $\nu$ = 1 and went much lower. | correct | same basis as the row above for this screen or item |
| `screens[1].feedback.generic` | Not quite right. Read each marker: its position is the number of trees, its label the MSE. | correct | same basis as the row above for this screen or item |
| `screens[1].explain.text` | Small steps let later trees correct earlier ones before any one tree commits the model. $\nu$ … | correct | same basis as the row above for this screen or item |
| `screens[2].prose` | One fit gives the whole curve. `model.staged_predict(X_val)` yields the forecasts after 1 tree… | correct | sklearn staged_predict yields the prediction after each stage of one fit (GradientBoostingRegressor docs). Expected values reproduced in script l10.curves and by the page grader. |
| `screens[2].question` | Complete `val_loss_curve` so it returns the validation MSE after every stage, each rounded to … | correct | same basis as the row above for this screen or item |
| `screens[2].widget.how` | Check runs 5 hidden tests on panels from `make_vol(seed, n)`, which is already defined. Each f… | correct | same basis as the row above for this screen or item |
| `screens[2].widget.solution` | solution code: return losses | correct | same basis as the row above for this screen or item |
| `screens[2].widget.tests[0]` | 5 hidden tests, expected values | correct | same basis as the row above for this screen or item |
| `screens[2].hints[0].text` | `staged_predict` is a generator: loop over it. | correct | same basis as the row above for this screen or item |
| `screens[2].hints[1].text` | Each `pred` is an array of validation forecasts; its MSE is `np.mean((y_val - pred) ** 2)`. | correct | same basis as the row above for this screen or item |
| `screens[2].hints[2].text` | `for pred in model.staged_predict(X_val): losses.append(round(float(np.mean((y_val - pred) ** … | correct | same basis as the row above for this screen or item |
| `screens[2].feedback.correct` | 200 numbers from one fit: the curve you slid along. | correct | same basis as the row above for this screen or item |
| `screens[2].feedback.generic` | Some tests failed. Loop over `model.staged_predict(X_val)` and append each rounded MSE. | correct | same basis as the row above for this screen or item |
| `screens[2].explain.text` | Boosting's stage $b$ model is the first $b$ trees of the final one. So `staged_predict` reads … | misleading | Lesson 5 reads bagging's error against B and lesson 7 the OOB curve; what bagging lacks is a best stage. Finding 16. |
| `screens[3].prose` | Now turn the curve into a choice. Stage 1 is one tree, so the answer is the position of the mi… | correct | First minimum, 1-based; all five expected values by inspection (script l10.s3). |
| `screens[3].question` | Complete `best_stage(losses)`: return the number of trees at the lowest loss, the first one on… | correct | same basis as the row above for this screen or item |
| `screens[3].widget.how` | Check runs 5 hidden tests on short lists, with no imports needed. Answers must match exactly. | correct | same basis as the row above for this screen or item |
| `screens[3].widget.solution` | solution code: return best + 1 | correct | same basis as the row above for this screen or item |
| `screens[3].widget.tests[0]` | 5 hidden tests, expected values | correct | same basis as the row above for this screen or item |
| `screens[3].hints[0].text` | Keep the index of the smallest loss seen so far. | correct | same basis as the row above for this screen or item |
| `screens[3].hints[1].text` | Use `<`, not `<=`, so a tie keeps the earlier index. | correct | same basis as the row above for this screen or item |
| `screens[3].hints[2].text` | Loop from index 1, update when `losses[i] < losses[best]`, and return `best + 1`. | correct | same basis as the row above for this screen or item |
| `screens[3].feedback.correct` | Stage 3 for `[5.0, 4.0, 3.5, 3.9]`, and stage 3 for a curve still falling at 3. | correct | same basis as the row above for this screen or item |
| `screens[3].feedback.generic` | Some tests failed. Return the 1-based position of the first minimum. | correct | same basis as the row above for this screen or item |
| `screens[3].explain.text` | `[9.0, 8.0, 7.0]` returns 3, the last stage: the curve is still falling. That is the $\nu$ = 0… | correct | same basis as the row above for this screen or item |
| `screens[4].prose` | `subsample=0.5` fits each tree to a random half of the rows: **stochastic gradient boosting**.… | correct | Stochastic gradient boosting, subsample < 1 draws rows without replacement per tree: Friedman (2002) Stochastic gradient boosting; ESL 10.12.2. Column means 12.756 and 12.81, range 13.27 - 12.12 = 1.15 (script l10.s4); the five-seed table refit in script l10.subsample. |
| `screens[4].question` | What do the five runs say about subsampling on this data? | correct | same basis as the row above for this screen or item |
| `screens[4].widget.options[0].text` | Its effect, about 0.05 on average, is smaller than the 1.15 spread between seeds: no gain we c… | correct | same basis as the row above for this screen or item |
| `screens[4].widget.options[1].text` | It helps: the best run, 12.12, beats every full-data run | correct | same basis as the row above for this screen or item |
| `screens[4].widget.options[1].why` | You picked the luckiest seed. The other four half-data runs are worse than 12.75. | correct | same basis as the row above for this screen or item |
| `screens[4].widget.options[2].text` | It hurts: switch it off | correct | same basis as the row above for this screen or item |
| `screens[4].widget.options[2].why` | On average it costs 0.05, well inside the seed-to-seed spread. Neither verdict is safe. | correct | same basis as the row above for this screen or item |
| `screens[4].widget.options[3].text` | It changes nothing, since the trees are the same | correct | same basis as the row above for this screen or item |
| `screens[4].widget.options[3].why` | The trees differ: each sees a different half. That is why the five numbers differ. | correct | same basis as the row above for this screen or item |
| `screens[4].hints[0].text` | Compare the two means, then the spread within the right column. | correct | same basis as the row above for this screen or item |
| `screens[4].hints[1].text` | The right column runs from 12.12 to 13.27. | correct | same basis as the row above for this screen or item |
| `screens[4].hints[2].text` | Mean 12.81 against 12.76: a gap of 0.05, beside a spread of 1.15. | correct | same basis as the row above for this screen or item |
| `screens[4].feedback.correct` | Here subsampling is a wash, and only several seeds can show it. | correct | same basis as the row above for this screen or item |
| `screens[4].feedback.generic` | Not quite right. Compare the gap between the means with the spread between seeds. | correct | same basis as the row above for this screen or item |
| `screens[4].explain.text` | Subsampling often helps a little, because each tree sees different rows and the trees decorrel… | correct | same basis as the row above for this screen or item |
| `screens[5].prose` | A signal $x_1$ pays when the market trend $x_2$ is up and reverses when it is down: $y = 2 x_1… | correct | Boosted stumps give an additive model with main effects only; trees of depth 2 (up to 3 or 4 leaves) allow two-variable interactions: ESL 10.11, eq. 10.40. E[y / x1] = 0 for y = 2 x1 sign(x2) since sign(x2) has mean 0 and is independent of x1. Var(y) = 4 + 1 = 5. Test MSE figures refit in script l10.regime. |
| `screens[5].canvas.left.state.caption` | Depth 1: test MSE 5.65 | correct | same basis as the row above for this screen or item |
| `screens[5].canvas.right.state.caption` | Depth 2: test MSE 1.85 | correct | same basis as the row above for this screen or item |
| `screens[5].question` | Why does the depth-1 model miss the pattern? | correct | same basis as the row above for this screen or item |
| `screens[5].widget.options[0].text` | A sum of stumps is a function of $x_1$ plus one of $x_2$; this signal is their product | correct | same basis as the row above for this screen or item |
| `screens[5].widget.options[1].text` | 200 trees are too few; 2,000 stumps would find it | correct | same basis as the row above for this screen or item |
| `screens[5].widget.options[1].why` | You expected more trees to help. Any number of stumps is still a sum of one-feature steps. | correct | same basis as the row above for this screen or item |
| `screens[5].widget.options[2].text` | $\nu$ = 0.1 is too small for stumps | correct | same basis as the row above for this screen or item |
| `screens[5].widget.options[2].why` | You blamed the step size. No $\nu$ lets a sum of one-feature steps flip with the trend. | correct | same basis as the row above for this screen or item |
| `screens[5].widget.options[3].text` | The noise hides the signal from stumps | correct | same basis as the row above for this screen or item |
| `screens[5].widget.options[3].why` | Depth 2 sees the same noise and finds it. The limit is the shape stumps can draw. | correct | same basis as the row above for this screen or item |
| `screens[5].hints[0].text` | Each stump splits on one feature only. | correct | same basis as the row above for this screen or item |
| `screens[5].hints[1].text` | Adding a step in $x_1$ to a step in $x_2$ never makes $x_1$'s effect change sign. | correct | same basis as the row above for this screen or item |
| `screens[5].hints[2].text` | Depth 2 can split on $x_2$, then on $x_1$ inside each half: a pairwise interaction. | correct | same basis as the row above for this screen or item |
| `screens[5].feedback.correct` | Depth is the interaction order: depth 1 is additive, depth 2 allows pairs. | correct | same basis as the row above for this screen or item |
| `screens[5].feedback.generic` | Not quite right. Ask what a sum of one-feature steps can draw. | correct | same basis as the row above for this screen or item |
| `screens[5].explain.text` | Averaged over the trend, $x_1$ has no effect, so stumps find almost nothing. Their test MSE is… | correct | same basis as the row above for this screen or item |
| `screens[6].prose` | Check the two test MSEs yourself, on this panel and two others. `make_regime(seed, n)` is alre… | correct | Expected tuples reproduced with sklearn 1.6.1 (script l10.regime) and by the page grader. |
| `screens[6].question` | Complete the function so it returns the test MSEs of depth 1 and depth 2, in that order. Round… | correct | same basis as the row above for this screen or item |
| `screens[6].widget.how` | Check runs 3 hidden tests; each fits two models of 200 small trees, about 2 seconds in all. Tu… | correct | same basis as the row above for this screen or item |
| `screens[6].widget.solution` | solution code: return tuple(out) | correct | same basis as the row above for this screen or item |
| `screens[6].widget.tests[0]` | 3 hidden tests, expected values | correct | same basis as the row above for this screen or item |
| `screens[6].hints[0].text` | Only `max_depth` changes between the two models. | correct | same basis as the row above for this screen or item |
| `screens[6].hints[1].text` | `GradientBoostingRegressor(learning_rate=0.1, n_estimators=200, max_depth=depth, random_state=… | correct | same basis as the row above for this screen or item |
| `screens[6].hints[2].text` | Add `.fit(X_train, y_train)` to that line. | correct | same basis as the row above for this screen or item |
| `screens[6].feedback.correct` | Depth 2 wins by a wide margin on every panel. | correct | same basis as the row above for this screen or item |
| `screens[6].feedback.generic` | Some tests failed. Fit one model per depth with $\nu$ = 0.1, 200 trees and `random_state=0`. | correct | same basis as the row above for this screen or item |
| `screens[6].explain.text` | On every seed the stumps score near the variance of $y$ or worse. Depth 2 lands near the noise… | correct | same basis as the row above for this screen or item |
| `screens[7].prose` | A colleague tuned $\nu$ = 0.1 on the volatility panel: best at 55 trees. They read that smalle… | correct | nu = 0.01 at 55 trees and the retuned minimum (571 trees, 12.67) refit in script l10.curves. Trade-off between nu and the number of trees: ESL 10.12.1. |
| `screens[7].question` | What is the validation MSE of $\nu$ = 0.01 with 55 trees? | correct | same basis as the row above for this screen or item |
| `screens[7].widget.answer` | key = 21.75 | correct | same basis as the row above for this screen or item |
| `screens[7].widget.accept` | 21.75 ± 0.05, against 12.75 for $\nu$ = 0.1 at 55 trees. | correct | same basis as the row above for this screen or item |
| `screens[7].widget.wrong[0]` | slip same = 12.75 | correct | same basis as the row above for this screen or item |
| `screens[7].widget.wrong[1]` | slip best = 14.63 | correct | same basis as the row above for this screen or item |
| `screens[7].hints[0].text` | Find 55 on the $\nu$ = 0.01 curve. | correct | same basis as the row above for this screen or item |
| `screens[7].hints[1].text` | The $\nu$ = 0.01 curve is far above the other at 55 trees. | correct | same basis as the row above for this screen or item |
| `screens[7].hints[2].text` | Read the green curve at 55 trees: about 21.75. | correct | same basis as the row above for this screen or item |
| `screens[7].feedback.correct` | 21.75: far worse, because 55 small steps barely leave the start. | correct | same basis as the row above for this screen or item |
| `screens[7].feedback.generic` | Not quite right. Read the $\nu$ = 0.01 curve at 55 trees. | correct | same basis as the row above for this screen or item |
| `screens[7].feedback.byKey.same` | You assumed the best number of trees carries over from $\nu$ = 0.1. At $\nu$ = 0.01, 55 trees … | correct | same basis as the row above for this screen or item |
| `screens[7].feedback.byKey.best` | That is $\nu$ = 0.01 at 200 trees. The colleague kept only 55. | correct | same basis as the row above for this screen or item |
| `screens[7].explain.text` | The learning rate and the number of trees trade off: one tenth the step needs many more steps.… | correct | same basis as the row above for this screen or item |
| `screens[8].prose` | Boosting has three main knobs: `learning_rate` $\nu$, `n_estimators` $B$ and `max_depth` $d$. … | correct | The 4 x 4 grid of best validation MSE and stage refit in script l10.grid. Reporting the minimum of many validation scores is optimistically biased (ESL 7.10.2; Cawley and Talbot 2010). |
| `screens[8].question` | Tap the best cell. | correct | same basis as the row above for this screen or item |
| `screens[8].widget.answer` | key = ["r3c4"] | correct | same basis as the row above for this screen or item |
| `screens[8].widget.wrong[0]` | slip fast = ["r4c2"] | correct | same basis as the row above for this screen or item |
| `screens[8].widget.wrong[1]` | slip stumps = ["r1c4"] | correct | same basis as the row above for this screen or item |
| `screens[8].hints[0].text` | Look for the smallest first number in any cell. | correct | same basis as the row above for this screen or item |
| `screens[8].hints[1].text` | The best row is not depth 1: this target has an interaction. | correct | same basis as the row above for this screen or item |
| `screens[8].hints[2].text` | Depth 3 with $\nu$ = 0.03 gives 11.54, after 160 trees. | correct | same basis as the row above for this screen or item |
| `screens[8].feedback.correct` | Depth 3, $\nu$ = 0.03, 160 trees: 11.54. | correct | same basis as the row above for this screen or item |
| `screens[8].feedback.generic` | Not quite right. Compare the first number in each cell. | correct | same basis as the row above for this screen or item |
| `screens[8].feedback.byKey.fast` | Depth 4 with $\nu$ = 0.3 is close at 11.75, but not the lowest. | correct | same basis as the row above for this screen or item |
| `screens[8].feedback.byKey.stumps` | Depth 1 stalls near 16 whatever $\nu$: stumps cannot draw the interaction in this target. | correct | same basis as the row above for this screen or item |
| `screens[8].explain.text` | Small $\nu$ and moderate depth win, with the number of trees set by the curve. But this 11.54 … | correct | same basis as the row above for this screen or item |
| `screens[9].prose` | A desk trains a boosted volatility model every night on ten years of stock-months. It uses $\n… | correct | staged_predict reads the whole validation curve from one fit; the location of its minimum tells under- from overfitting (ESL 10.12.1, early stopping on a validation set). |
| `screens[9].question` | What does the curve show that the single number cannot? | correct | same basis as the row above for this screen or item |
| `screens[9].widget.options[0].text` | Where the minimum is: at 2,000 the model wants more trees; at 300 the last 1,700 trees overfit | correct | same basis as the row above for this screen or item |
| `screens[9].widget.options[1].text` | The training error at each stage, which tells us how good the model is | correct | same basis as the row above for this screen or item |
| `screens[9].widget.options[1].why` | You are reading training error as quality. Only the validation curve speaks to new months. | correct | same basis as the row above for this screen or item |
| `screens[9].widget.options[2].text` | Nothing: the final number is the one that matters | correct | same basis as the row above for this screen or item |
| `screens[9].widget.options[2].why` | The final number hides whether 2,000 is too many or too few. So it hides whether $\nu$ and $B$… | correct | same basis as the row above for this screen or item |
| `screens[9].widget.options[3].text` | The best learning rate | correct | same basis as the row above for this screen or item |
| `screens[9].widget.options[3].why` | The curve is for one $\nu$. Finding the best $\nu$ needs a curve per $\nu$, as in the grid. | correct | same basis as the row above for this screen or item |
| `screens[9].hints[0].text` | What did the $\nu$ = 1 and $\nu$ = 0.01 curves show at 200 trees? | correct | same basis as the row above for this screen or item |
| `screens[9].hints[1].text` | One had overfitted long before; the other had not finished. | correct | same basis as the row above for this screen or item |
| `screens[9].hints[2].text` | A logged curve says which of the two is happening tonight. | correct | same basis as the row above for this screen or item |
| `screens[9].feedback.correct` | The curve tells the desk whether the knobs still fit the data. | correct | same basis as the row above for this screen or item |
| `screens[9].feedback.generic` | Not quite right. Ask what a final number hides about the stages before it. | correct | same basis as the row above for this screen or item |
| `screens[9].explain.text` | Data changes from night to night, so the best number of trees drifts. A curve still falling at… | correct | same basis as the row above for this screen or item |
| `summary.ideas[0]` | The learning rate $\nu$ shrinks each tree; smaller $\nu$ needs more trees but usually reaches … | correct | Restates screens 1 to 9; ESL 10.11 and 10.12. |
| `summary.ideas[1]` | Choose the number of trees on the validation curve, and choose it again whenever $\nu$ changes… | correct | same basis as the row above for this screen or item |
| `summary.ideas[2]` | Depth sets the interaction order: stumps give an additive model, depth 2 allows pairwise inter… | correct | same basis as the row above for this screen or item |
| `summary.formula.tex` | \hat f(x) \leftarrow \hat f(x) + \nu\, \hat f_b(x), \qquad 0 < \nu \le 1 | correct | same basis as the row above for this screen or item |
| `summary.formula.note` | Small $\nu$, many trees, $B$ picked on validation data. | correct | same basis as the row above for this screen or item |
| `summary.trap` | The best number of trees belongs to one learning rate. Keep it and change $\nu$, and the model… | correct | same basis as the row above for this screen or item |
| `quiz[0].prose` | With $\nu$ = 1 and 200 depth-2 trees, the volatility model's training MSE is 0.007 %². With $\… | correct | Training MSE of the two models refit in script l10.curves; validation figures as in screen 1. Training loss is monotone in boosting stages and cannot rank models (ESL 7.4). |
| `quiz[0].question` | Which model is better on new months? | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[0].text` | Probably the $\nu$ = 0.1 model; training MSE cannot tell, and its validation MSE was 12.75 aga… | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[1].text` | The $\nu$ = 1 model: its training error is almost 0 | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[1].why` | You read a lower training loss as better. A training MSE near 0 on noisy data means the noise … | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[2].text` | They are equal, since both are boosted trees | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[2].why` | Their validation MSEs differ by almost 9 %². | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[3].text` | Neither can be judged without more trees | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[3].why` | The validation curves already judge them. | correct | same basis as the row above for this screen or item |
| `quiz[0].feedback.correct` | Training loss only falls; it cannot rank models. | correct | same basis as the row above for this screen or item |
| `quiz[0].feedback.generic` | Not quite right. Ask which number was measured on months the model did not see. | correct | same basis as the row above for this screen or item |
| `quiz[0].explain.text` | The noise alone has variance 9 %², so a training MSE of 0.007 is fitted noise. On validation m… | correct | same basis as the row above for this screen or item |
| `quiz[1].prose` | A desk believes momentum pays only in low-volatility markets. It boosts stumps on momentum and… | correct | Stumps give an additive model, no interaction (ESL 10.11). |
| `quiz[1].question` | Can this model represent the belief? | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[0].text` | No: stumps give momentum one effect at every volatility level; it needs depth 2 or more | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[1].text` | Yes, with enough trees | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[1].why` | You expected more stumps to help. A sum of stumps adds a momentum effect and a volatility effe… | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[2].text` | Yes, with a small enough $\nu$ | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[2].why` | $\nu$ changes how fast the sum is built, not which shapes it can take. | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[3].text` | Yes, with `subsample=0.5` | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[3].why` | Subsampling changes which rows each stump sees, not which features it combines. | correct | same basis as the row above for this screen or item |
| `quiz[1].feedback.correct` | One split per tree means no feature can change another's effect. | correct | same basis as the row above for this screen or item |
| `quiz[1].feedback.generic` | Not quite right. Ask what a sum of one-feature steps can draw. | correct | same basis as the row above for this screen or item |
| `quiz[1].explain.text` | The belief is an interaction: momentum's effect depends on volatility. Depth-2 trees can split… | correct | same basis as the row above for this screen or item |
| `quiz[2].prose` | You boost with $\nu$ = 0.001 and 200 trees. The validation curve falls at every stage. | correct | With shrinkage 0.001, 200 stages move the fit about 200 x 0.001 = 0.2 of a full-step tree; underfit (ESL 10.12.1). |
| `quiz[2].question` | What should you do? | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[0].text` | Raise $\nu$ or the number of trees, and look for the minimum again | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[1].text` | Keep it: a curve that always falls is a model that never overfits | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[1].why` | You read a falling curve as safety. It means the model has not finished learning: it underfits. | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[2].text` | Use deeper trees instead | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[2].why` | Depth changes the shapes the model can draw. The problem here is that it has barely started. | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[3].text` | Lower $\nu$ further to be safe | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[3].why` | That makes each step smaller still, so 200 trees cover even less ground. | correct | same basis as the row above for this screen or item |
| `quiz[2].feedback.correct` | A minimum at the edge of the range means the range was too short. | correct | same basis as the row above for this screen or item |
| `quiz[2].feedback.generic` | Not quite right. Ask why the curve has not turned up yet. | correct | same basis as the row above for this screen or item |
| `quiz[2].explain.text` | With $\nu$ = 0.001, 200 trees add up to about a fifth of one full-size tree. The fit is still … | correct | same basis as the row above for this screen or item |
| `quiz[3].prose` | At $\nu$ = 0.1 the best number of trees is 55. | correct | Figures from screen 8 (script l10.curves): 21.75 at 55 trees, best 12.67 at 571. |
| `quiz[3].question` | Roughly how many trees would you search up to at $\nu$ = 0.01? | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[0].text` | About 1,000: ten times smaller steps need several times more trees, so search well past 550 | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[1].text` | 55, the same | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[1].why` | You kept the number of trees when $\nu$ changed: the colleague's trap. At 55 trees $\nu$ = 0.0… | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[2].text` | About 6, a tenth | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[2].why` | You moved the wrong way. Smaller steps need more trees, not fewer. | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[3].text` | 200, since that reached 14.63 | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[3].why` | The curve was still falling at 200, so 200 is too few to find the minimum. | correct | same basis as the row above for this screen or item |
| `quiz[3].feedback.correct` | Search generously and let the validation curve decide. | correct | same basis as the row above for this screen or item |
| `quiz[3].feedback.generic` | Not quite right. Ask how the step size and the number of steps trade off. | correct | same basis as the row above for this screen or item |
| `quiz[3].explain.text` | Shrinking $\nu$ by 10 needs roughly 10 times the trees to cover the same distance. On this pan… | correct | same basis as the row above for this screen or item |

## l11-gradient-boosting.json

| JSON path | Claim | Verdict | Basis |
|---|---|---|---|
| `objectives[0]` | Train a gradient boosted model with early stopping. | correct | Restates screens 2, 5, 7 and 9; Friedman (2001); Lopez de Prado (2018) ch. 7. |
| `objectives[1]` | Fit trees to the negative gradient of a loss, and validate on a later block for time-ordered d… | correct | same basis as the row above for this screen or item |
| `screens[0].prose` | A boosted direction model holds a log-odds $F$ for one day, so $p = 1/(1 + e^{-F})$. The day w… | correct | For y = 1 the binomial deviance in the log-odds is ln(1 + e^-F); d/dF = -e^-F / (1 + e^-F) = p - 1. At F = 0: -0.5; loss ln 2 = 0.693. ESL eq. 10.18, table 10.2 (script l11.s0 checks the derivative numerically). |
| `screens[0].canvas.derive.caption` | $F$ = {{fixed(P.x, 2)}}, $p$ = {{fixed(1 / (1 + exp(-P.x)), 3)}}, slope = {{fixed(1 / (1 + exp… | correct | same basis as the row above for this screen or item |
| `screens[0].question` | Drag the point to $F = 0$. What is the slope of the loss there? | correct | same basis as the row above for this screen or item |
| `screens[0].widget.answer` | key = -0.5 | correct | same basis as the row above for this screen or item |
| `screens[0].widget.accept` | −0.5: at $F = 0$, $p = 0.5$ and the slope is $p - y = -0.5$. | correct | same basis as the row above for this screen or item |
| `screens[0].widget.wrong[0]` | slip pos = 0.5 | correct | same basis as the row above for this screen or item |
| `screens[0].widget.wrong[1]` | slip loss = 0.693 | correct | same basis as the row above for this screen or item |
| `screens[0].hints[0].text` | Read the slope in the caption as you drag. | correct | same basis as the row above for this screen or item |
| `screens[0].hints[1].text` | At $F = 0$ the probability is 0.5. | correct | same basis as the row above for this screen or item |
| `screens[0].hints[2].text` | The caption shows slope −0.500 at $F = 0$. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.correct` | The slope is −0.5, and it always equals $p - 1$ here. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.generic` | Not quite right. Move the point to $F = 0$ and read the slope. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.byKey.pos` | You dropped the sign. The loss falls as $F$ grows, so the slope is negative. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.byKey.loss` | That is the loss itself, $\ln 2$, not its slope. | correct | same basis as the row above for this screen or item |
| `screens[0].explain.text` | Drag anywhere and the caption's slope is $p - 1$. Downhill means raising $F$, by an amount tha… | correct | same basis as the row above for this screen or item |
| `screens[1].prose` | In lesson 9 each tree was fitted to $y - \hat f$. That is minus the slope of $\tfrac{1}{2}(y -… | correct | Negative gradient: y - F for (1/2)(y - F)^2 and y - p for binomial deviance in F: Friedman (2001) sections 4.1 and 4.5; ESL table 10.2. Targets 2, -3, 0.2, -0.3, 0.5. |
| `screens[1].question` | Fill in the next tree's target, minus the slope, for each row. | correct | same basis as the row above for this screen or item |
| `screens[1].widget.rows[0][3].answer` | key = 2 | correct | same basis as the row above for this screen or item |
| `screens[1].widget.rows[1][3].answer` | key = -3 | correct | same basis as the row above for this screen or item |
| `screens[1].widget.rows[2][3].answer` | key = 0.2 | correct | same basis as the row above for this screen or item |
| `screens[1].widget.rows[3][3].answer` | key = -0.3 | correct | same basis as the row above for this screen or item |
| `screens[1].widget.rows[4][3].answer` | key = 0.5 | correct | same basis as the row above for this screen or item |
| `screens[1].hints[0].text` | Squared error: $y - F$. Log loss: $y - p$. | correct | same basis as the row above for this screen or item |
| `screens[1].hints[1].text` | The second row: $-1 - 2$. | correct | same basis as the row above for this screen or item |
| `screens[1].hints[2].text` | Targets: 2, −3, 0.2, −0.3 and 0.5. | correct | same basis as the row above for this screen or item |
| `screens[1].feedback.correct` | Each target points the fit toward its outcome, by how far it is off. | correct | same basis as the row above for this screen or item |
| `screens[1].feedback.generic` | Not quite right. The target is $y - F$ for squared error and $y - p$ for log loss. | correct | same basis as the row above for this screen or item |
| `screens[1].explain.text` | Both losses give 'outcome minus fit', measured on the scale the loss uses. For log loss the st… | correct | same basis as the row above for this screen or item |
| `screens[2].prose` | scikit-learn's classifier computes this for every row before each tree. Return the slope itsel… | correct | Gradient p - y (script l11.s2 recomputes the five expected lists). sklearn initialises F0 at the prior log-odds, where sum(y - p) = 0 (GradientBoostingClassifier init='zero' aside; docs for init). |
| `screens[2].question` | Complete `gradient_of_logloss(y, p)`. | correct | same basis as the row above for this screen or item |
| `screens[2].widget.how` | Check runs 5 hidden tests on short lists. Lists must match exactly after rounding to 6 places.… | correct | same basis as the row above for this screen or item |
| `screens[2].widget.solution` | solution code: return np.round(p - y, 6) | correct | same basis as the row above for this screen or item |
| `screens[2].widget.tests[0]` | 5 hidden tests, expected values | correct | same basis as the row above for this screen or item |
| `screens[2].hints[0].text` | It is one line of array arithmetic. | correct | same basis as the row above for this screen or item |
| `screens[2].hints[1].text` | Subtract the outcomes from the probabilities. | correct | same basis as the row above for this screen or item |
| `screens[2].hints[2].text` | `return np.round(p - y, 6)`. | correct | same basis as the row above for this screen or item |
| `screens[2].feedback.correct` | The slope is $p - y$: no logs needed. | correct | same basis as the row above for this screen or item |
| `screens[2].feedback.generic` | Some tests failed. Return `p - y`, rounded to 6 places. | correct | same basis as the row above for this screen or item |
| `screens[2].explain.text` | When every $p$ is 0.75 and three of four days are up, the slopes sum to 0. That is the start o… | correct | same basis as the row above for this screen or item |
| `screens[3].prose` | Put the steps of gradient boosting in order, for any differentiable loss $L(y, F)$. ISLP's alg… | correct | Gradient tree boosting, ESL algorithm 10.3; Friedman (2001) algorithm 1. ISLR algorithm 8.2 is squared error from f = 0. Leaf values: mean residual for squared error; one Newton-Raphson step per leaf for deviance (Friedman 2001 eq. 23; sklearn _gb.py _update_terminal_regions). |
| `screens[3].question` | Put the steps in order. | correct | same basis as the row above for this screen or item |
| `screens[3].widget.lines[0].text` | Start with a constant: $F_0$ minimises $\sum_i L(y_i, c)$ (the mean, or the log-odds of the ba… | correct | same basis as the row above for this screen or item |
| `screens[3].widget.lines[1].text` | For tree $b$, compute $r_i = -\partial L(y_i, F)/\partial F$ at $F = F_{b-1}(x_i)$ | correct | same basis as the row above for this screen or item |
| `screens[3].widget.lines[2].text` | Fit a small regression tree to the $r_i$; its leaves split the rows into regions | correct | same basis as the row above for this screen or item |
| `screens[3].widget.lines[3].text` | Set each leaf's value to the step that most lowers the loss in that leaf (a line search) | correct | same basis as the row above for this screen or item |
| `screens[3].widget.lines[4].text` | Update $F_b(x) = F_{b-1}(x) + \nu\, \hat f_b(x)$, and repeat until validation loss stops falli… | correct | same basis as the row above for this screen or item |
| `screens[3].widget.answer` | key = ["init", "grad", "fit", "leaf", "upd"] | correct | same basis as the row above for this screen or item |
| `screens[3].hints[0].text` | You need residuals before you can fit a tree to them. | correct | same basis as the row above for this screen or item |
| `screens[3].hints[1].text` | The line search sets the values of leaves that already exist. | correct | same basis as the row above for this screen or item |
| `screens[3].hints[2].text` | Constant, gradient, tree, leaf values, shrunken update. | correct | same basis as the row above for this screen or item |
| `screens[3].feedback.correct` | That is the whole algorithm; the loss only changes the gradient and the leaf values. | correct | same basis as the row above for this screen or item |
| `screens[3].feedback.generic` | Not quite right. Ask what each step needs from the one before. | correct | same basis as the row above for this screen or item |
| `screens[3].feedback.byKey.leaf` | The leaf values need the tree's regions, so the tree must be fitted first. | correct | same basis as the row above for this screen or item |
| `screens[3].feedback.byKey.grad` | The gradients are taken at the current fit, so a fit must exist first: the constant. | correct | same basis as the row above for this screen or item |
| `screens[3].explain.text` | For squared error the gradient is the residual. The best leaf value is the leaf's mean residua… | correct | same basis as the row above for this screen or item |
| `screens[4].prose` | `HistGradientBoostingClassifier` holds back a fraction of the rows and scores each new tree on… | correct | HistGradientBoostingClassifier docs: early_stopping, validation_fraction, n_iter_no_change, n_iter_, validation_score_ (scoring='loss' stores the negative loss, first entry before any tree). Stage counts and losses refit in script l11.hgb_stop. |
| `screens[4].question` | Complete `hgb_early_stopped` so it returns the number of trees and the final validation log lo… | correct | same basis as the row above for this screen or item |
| `screens[4].widget.how` | Check runs 3 hidden tests on firms from `make_credit(seed, n)`, which is already defined. Each… | correct | same basis as the row above for this screen or item |
| `screens[4].widget.solution` | solution code: return n_trees, val_loss | correct | same basis as the row above for this screen or item |
| `screens[4].widget.tests[0]` | 3 hidden tests, expected values | correct | same basis as the row above for this screen or item |
| `screens[4].hints[0].text` | `validation_score_` holds negative log losses. | correct | same basis as the row above for this screen or item |
| `screens[4].hints[1].text` | The last entry is the score of the final model; flip its sign. | correct | same basis as the row above for this screen or item |
| `screens[4].hints[2].text` | `model.fit(X_train, y_train)`, `int(model.n_iter_)` and `round(float(-model.validation_score_[… | correct | same basis as the row above for this screen or item |
| `screens[4].feedback.correct` | On `make_credit(1)` it stops at 24 trees, with a validation log loss of 0.3776. | correct | same basis as the row above for this screen or item |
| `screens[4].feedback.generic` | Some tests failed. Fit, read `n_iter_`, and flip the sign of the last validation score. | correct | same basis as the row above for this screen or item |
| `screens[4].explain.text` | Validation loss bottomed at 0.3582 after 14 trees; the next 10 never beat it, so the fit stopp… | correct | same basis as the row above for this screen or item |
| `screens[5].prose` | Before fitting, `HistGradientBoosting` sorts each feature's values into at most 255 bins, by q… | correct | HistGradientBoosting bins each feature into at most max_bins = 255 quantile bins (docs; Ke et al. 2017 LightGBM). 255 bins have 254 internal boundaries; 999,999 / 254 = 3,937. Histogram subtraction: Ke et al. (2017) section 2. |
| `screens[5].question` | A feature has 1,000,000 distinct values. How many split points per node does the histogram ver… | correct | same basis as the row above for this screen or item |
| `screens[5].widget.answer` | key = 254 | correct | same basis as the row above for this screen or item |
| `screens[5].widget.accept` | 254: 255 bins have 254 boundaries between them. | correct | same basis as the row above for this screen or item |
| `screens[5].widget.wrong[0]` | slip bins = 255 | correct | same basis as the row above for this screen or item |
| `screens[5].widget.wrong[1]` | slip plain = 999999 | correct | same basis as the row above for this screen or item |
| `screens[5].hints[0].text` | Splits fall between bins, not inside them. | correct | same basis as the row above for this screen or item |
| `screens[5].hints[1].text` | How many gaps are there between 255 boxes in a row? | correct | same basis as the row above for this screen or item |
| `screens[5].hints[2].text` | 255 bins leave 254 boundaries. | correct | same basis as the row above for this screen or item |
| `screens[5].feedback.correct` | 254 against 999,999: about 4,000 times fewer candidates. | correct | same basis as the row above for this screen or item |
| `screens[5].feedback.generic` | Not quite right. Count the boundaries between 255 bins. | correct | same basis as the row above for this screen or item |
| `screens[5].feedback.byKey.bins` | You counted the bins. A split sits between two bins, so there is one fewer. | correct | same basis as the row above for this screen or item |
| `screens[5].feedback.byKey.plain` | That is the plain tree's count. Binning is what cuts it. | correct | same basis as the row above for this screen or item |
| `screens[5].explain.text` | Binning also lets each node build its gradient histogram in one pass; a sibling's is the paren… | correct | same basis as the row above for this screen or item |
| `screens[6].prose` | An analyst boosts on 1,200 trading days of momentum and volatility features. The label: is the… | correct | Console figures refit on make_daily(4) (script l11.daily_leak). HGB draws its validation fraction at random (train_test_split inside fit). Overlap of labels and features on neighbouring days leaks through a random split: Lopez de Prado (2018) ch. 7. Monte Carlo over seeds in script l11.daily_leak_mc: random-fraction validation loss beats the base rate while later-block loss does not. |
| `screens[6].question` | The returns in this data are pure noise. Why did validation loss improve? | correct | same basis as the row above for this screen or item |
| `screens[6].widget.options[0].text` | The random 20% sits between training days whose 10-day labels and 20-day features overlap thei… | correct | same basis as the row above for this screen or item |
| `screens[6].widget.options[1].text` | The momentum features carry a real but small signal | correct | same basis as the row above for this screen or item |
| `screens[6].widget.options[1].why` | You trusted the validation score. The data has no signal: the test loss, 0.8038, is far worse … | correct | same basis as the row above for this screen or item |
| `screens[6].widget.options[2].text` | Early stopping removed the overfitting, so the gain is real | correct | same basis as the row above for this screen or item |
| `screens[6].widget.options[2].why` | Early stopping can only be as honest as its validation set. These validation days were next to… | correct | same basis as the row above for this screen or item |
| `screens[6].widget.options[3].text` | Chance: 240 validation days is a small sample | correct | same basis as the row above for this screen or item |
| `screens[6].widget.options[3].why` | A gain this size on overlapping labels is not luck. The same gain vanishes on a later block, a… | correct | same basis as the row above for this screen or item |
| `screens[6].hints[0].text` | A day's label covers the next 10 days. What does its neighbour's label cover? | correct | same basis as the row above for this screen or item |
| `screens[6].hints[1].text` | Days $t$ and $t + 1$ share 9 of their 10 label days and 19 of 20 feature days. | correct | same basis as the row above for this screen or item |
| `screens[6].hints[2].text` | With a random split almost every validation day has a near-twin in training. | correct | same basis as the row above for this screen or item |
| `screens[6].feedback.correct` | The validation set leaked, so early stopping chose too many trees and the score lied. | correct | same basis as the row above for this screen or item |
| `screens[6].feedback.generic` | Not quite right. Ask how close each validation day is to a training day. | correct | same basis as the row above for this screen or item |
| `screens[6].feedback.byKey.signal` | You read the validation gain as signal. There is none by construction, and the test period sho… | correct | same basis as the row above for this screen or item |
| `screens[6].feedback.byKey.early` | You trusted early stopping. It stops well only on a validation set the trees cannot have seen. | correct | same basis as the row above for this screen or item |
| `screens[6].explain.text` | Neighbouring days are near copies, in features and in labels. A random validation fraction rew… | correct | same basis as the row above for this screen or item |
| `screens[7].prose` | Do it in time order. Fit on the first `n_train` days and score every stage on the next `n_val`… | misleading | Block starts the day after training although labels span 10 days and screen 7 says "with a gap" (script l11.gap; effect here 0.0003 in loss). Finding 4. |
| `screens[7].question` | Complete `hgb_time_ordered_stop` so it returns the best number of trees on the later block. | correct | Expected stages reproduced by the page grader; losses 0.6922, 0.8744 and the refit test loss 0.6697 refit in script l11.daily_block. |
| `screens[7].widget.how` | Check runs 4 hidden tests on days from the predefined `make_daily(seed, n)`, and one toy serie… | correct | same basis as the row above for this screen or item |
| `screens[7].widget.solution` | solution code: return int(np.argmin(losses)) + 1 | misleading | No purge of the 10 overlapping rows between X[:n_train] and the block (script l11.gap). Finding 4. |
| `screens[7].widget.tests[0]` | 4 hidden tests, expected values | correct | Expected stages reproduced by the page grader; losses 0.6922, 0.8744 and the refit test loss 0.6697 refit in script l11.daily_block. |
| `screens[7].hints[0].text` | Loop over `model.staged_predict_proba(X_val)`. | correct | same basis as the row above for this screen or item |
| `screens[7].hints[1].text` | The best stage is the position of the smallest loss, plus 1. | correct | same basis as the row above for this screen or item |
| `screens[7].hints[2].text` | `for proba in model.staged_predict_proba(X_val):` and `return int(np.argmin(losses)) + 1`. | correct | same basis as the row above for this screen or item |
| `screens[7].feedback.correct` | On `make_daily(4)` the later block picks 2 trees, not 24. | correct | same basis as the row above for this screen or item |
| `screens[7].feedback.generic` | Some tests failed. Score each stage on the later block and return the 1-based position of the … | correct | same basis as the row above for this screen or item |
| `screens[7].explain.text` | On a later block the best stage is 2 trees, with loss 0.6922; after 100 trees it is 0.8744. Re… | correct | same basis as the row above for this screen or item |
| `screens[8].prose` | A risk committee wants one rule: more leverage never lowers the default probability. `monotoni… | correct | monotonic_cst semantics (1 increasing, -1 decreasing, 0 free): HistGradientBoostingClassifier docs; sklearn user guide 1.11.1.4. Expected tuples and the wrong-sign loss refit in script l11.monotone. |
| `screens[8].question` | Complete `monotone_vs_free` so it returns the test log loss with the constraint, then without,… | correct | same basis as the row above for this screen or item |
| `screens[8].widget.how` | Check runs 3 hidden tests. Each fits two models of 100 depth-2 trees on 1,000 firms, under a s… | correct | same basis as the row above for this screen or item |
| `screens[8].widget.solution` | solution code: return tuple(out) | correct | same basis as the row above for this screen or item |
| `screens[8].widget.tests[0]` | 3 hidden tests, expected values | correct | same basis as the row above for this screen or item |
| `screens[8].hints[0].text` | One entry per column, five in all. | correct | same basis as the row above for this screen or item |
| `screens[8].hints[1].text` | Leverage is first and must push risk up. | correct | same basis as the row above for this screen or item |
| `screens[8].hints[2].text` | `for cst in ([1, 0, 0, 0, 0], None):`. | correct | same basis as the row above for this screen or item |
| `screens[8].feedback.correct` | With the constraint 0.3259, free 0.3267: the rule costs nothing here. | correct | same basis as the row above for this screen or item |
| `screens[8].feedback.generic` | Some tests failed. Pass `[1, 0, 0, 0, 0]` first, then `None`. | correct | same basis as the row above for this screen or item |
| `screens[8].explain.text` | The data agree with the rule, so the constrained model loses nothing, 0.3259 against 0.3267. F… | correct | same basis as the row above for this screen or item |
| `screens[9].prose` | A credit desk replaces its logistic scorecard with early-stopped boosting: monotone in leverag… | correct | Like-for-like tuning and a second out-of-sample period before ranking models: ESL 7.10.2; Caruana and Niculescu-Mizil (2006) for boosted trees and forests on tabular data; calibration check as in Niculescu-Mizil and Caruana (2005). |
| `screens[9].question` | What should the desk write in the model's approval note? | correct | same basis as the row above for this screen or item |
| `screens[9].widget.options[0].text` | Boosting wins after tuning, by 1% over an untuned forest. The gain must hold on a second later… | correct | same basis as the row above for this screen or item |
| `screens[9].widget.options[1].text` | Boosting is the best model for credit, by a clear margin | correct | same basis as the row above for this screen or item |
| `screens[9].widget.options[1].why` | You read one year's 1% gap as a ranking. The forest was untuned and the gap is small. | correct | same basis as the row above for this screen or item |
| `screens[9].widget.options[2].text` | Boosting's probabilities can go straight into pricing | correct | same basis as the row above for this screen or item |
| `screens[9].widget.options[2].why` | Boosted probabilities are often off in the tails. Check calibration before pricing with them. | correct | same basis as the row above for this screen or item |
| `screens[9].widget.options[3].text` | Use the forest: it needs no tuning and is nearly as good | correct | same basis as the row above for this screen or item |
| `screens[9].widget.options[3].why` | It may be right, but 'nearly as good' on one year is not evidence either way. Tune both and te… | correct | same basis as the row above for this screen or item |
| `screens[9].hints[0].text` | How much tuning did each model get? | correct | same basis as the row above for this screen or item |
| `screens[9].hints[1].text` | Boosting had three knobs tuned; the forest had none. | correct | same basis as the row above for this screen or item |
| `screens[9].hints[2].text` | A small gap after unequal tuning, on one year, earns a careful sentence, not a ranking. | correct | same basis as the row above for this screen or item |
| `screens[9].feedback.correct` | Boosting usually wins on tabular data, but only once tuned, and only if the gain holds out of … | correct | same basis as the row above for this screen or item |
| `screens[9].feedback.generic` | Not quite right. Ask how fair the comparison was and what it was measured on. | correct | same basis as the row above for this screen or item |
| `screens[9].explain.text` | Tuned boosting usually edges out a forest on tables like this, and the monotone rule lets the … | correct | same basis as the row above for this screen or item |
| `summary.ideas[0]` | Gradient boosting fits each tree to the negative gradient of the loss. That is the residual $y… | correct | Restates screens 2, 5, 7 and 9; Friedman (2001); Lopez de Prado (2018) ch. 7. |
| `summary.ideas[1]` | Early stopping chooses the number of trees on held-out rows. On time-ordered data those rows m… | correct | same basis as the row above for this screen or item |
| `summary.ideas[2]` | Monotone constraints build a rule such as 'more leverage never lowers risk' into the trees. Th… | correct | same basis as the row above for this screen or item |
| `summary.formula.tex` | r_i = -\dfrac{\partial L(y_i, F)}{\partial F}\bigg/_{F = F_{b-1}(x_i)}, \qquad F_b = F_{b-1} +… | correct | same basis as the row above for this screen or item |
| `summary.formula.note` | For log loss, $r_i = y_i - p_i$. | correct | same basis as the row above for this screen or item |
| `summary.trap` | A random validation fraction on daily data puts near-copies of training days in the validation… | correct | same basis as the row above for this screen or item |
| `quiz[0].prose` | On the credit data, `HistGradientBoostingClassifier(early_stopping=True, learning_rate=0.01, r… | correct | HistGradientBoostingClassifier default max_iter = 100; n_iter_ = max_iter means the stopping rule never fired. Refit in script l11.q_never. |
| `quiz[0].question` | What happened? | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[0].text` | Early stopping never triggered: the loss was still falling when it hit `max_iter`, 100 | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[1].text` | 100 trees is the best number for this data | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[1].why` | You read the cap as the answer. The fit stopped because it ran out of trees, not because the l… | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[2].text` | Early stopping was switched off | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[2].why` | It was on. It simply never saw 10 rounds without a gain. | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[3].text` | The model overfitted | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[3].why` | A curve still falling at the cap is underfitting: raise `max_iter` or the learning rate. | correct | same basis as the row above for this screen or item |
| `quiz[0].feedback.correct` | `n_iter_` equal to `max_iter` means 'not finished'. | correct | same basis as the row above for this screen or item |
| `quiz[0].feedback.generic` | Not quite right. Compare `n_iter_` with `max_iter`. | correct | same basis as the row above for this screen or item |
| `quiz[0].explain.text` | At learning rate 0.01 each tree moves the fit a little, so 100 trees cannot reach the minimum.… | correct | same basis as the row above for this screen or item |
| `quiz[1].prose` | A boosted default model says 12% for a loan. You will price the loan from that number. | correct | Calibration is separate from ranking (AUC): Niculescu-Mizil and Caruana (2005); reliability diagram definition in sklearn user guide 1.16. |
| `quiz[1].question` | What should you check first? | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[0].text` | Calibration: among loans it scores near 12%, do about 12% default on later data | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[1].text` | Its AUC, which says the probabilities are right | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[1].why` | AUC ranks loans; it says nothing about whether 12% means 12%. | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[2].text` | Nothing: log loss training makes probabilities exact | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[2].why` | Early stopping and shrinkage leave probabilities off, often in the tails. Check them. | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[3].text` | The number of trees | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[3].why` | The number of trees affects calibration, but only a calibration check on later data measures i… | correct | same basis as the row above for this screen or item |
| `quiz[1].feedback.correct` | Ranking well and being calibrated are different properties. | correct | same basis as the row above for this screen or item |
| `quiz[1].feedback.generic` | Not quite right. Ask what makes '12%' mean 12%. | correct | same basis as the row above for this screen or item |
| `quiz[1].explain.text` | Group later loans by predicted probability and compare each group's default rate with its aver… | correct | same basis as the row above for this screen or item |
| `quiz[2].prose` | Model A was stopped at 40 trees on a random 20% of 2023. Model B was stopped at 15 trees on al… | correct | Scores on different validation sets are not comparable; compare on common held-out data (ESL 7.2). |
| `quiz[2].question` | Which model is better? | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[0].text` | We cannot tell: the scores come from different data. Score both on the same later block | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[1].text` | A, with the lower loss | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[1].why` | You compared scores on different validation sets. A's set is also random, so it flatters. | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[2].text` | B, with fewer trees | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[2].why` | Fewer trees is not better in itself. Compare both on the same held-out data. | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[3].text` | Average them | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[3].why` | Averaging may help, but it does not answer which is better. | correct | same basis as the row above for this screen or item |
| `quiz[2].feedback.correct` | Compare models on the same rows, held out from both. | correct | same basis as the row above for this screen or item |
| `quiz[2].feedback.generic` | Not quite right. Ask whether the two scores were measured on the same days. | correct | same basis as the row above for this screen or item |
| `quiz[2].explain.text` | A validation score belongs to its validation set. Score A and B on the same later block, which… | correct | same basis as the row above for this screen or item |
| `quiz[3].prose` | You want to know which features the boosted credit model relies on. | correct | Permutation importance on held-out data is model-agnostic (Breiman 2001; sklearn user guide 4.2); impurity and split-count importance favour many-valued features (Strobl et al. 2007). |
| `quiz[3].question` | Which measure would you trust most? | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[0].text` | Permutation importance on held-out loans | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[1].text` | The impurity importance stored in the model | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[1].why` | Impurity importance is measured on training rows and favours features with many split points, … | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[2].text` | How often each feature is split on | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[2].why` | Split counts favour continuous features too, whatever they contribute. | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[3].text` | The model's coefficients | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[3].why` | Boosted trees have no coefficients. | correct | same basis as the row above for this screen or item |
| `quiz[3].feedback.correct` | Shuffle a column on held-out data and see how much worse the loss gets. | correct | same basis as the row above for this screen or item |
| `quiz[3].feedback.generic` | Not quite right. Recall lesson 8's comparison. | correct | same basis as the row above for this screen or item |
| `quiz[3].explain.text` | Permutation importance asks how much worse held-out log loss gets when a column is shuffled. I… | correct | same basis as the row above for this screen or item |

## l12-trees-on-returns.json

| JSON path | Claim | Verdict | Basis |
|---|---|---|---|
| `objectives[0]` | Compare linear and tree models on a tabular returns problem. | correct | Restates screens 2, 4, 6 to 10 with the same bases. |
| `objectives[1]` | Report hit rate, AUC and P&L after costs from walk-forward predictions, with the uncertainty a… | correct | same basis as the row above for this screen or item |
| `screens[0].prose` | As in *Predicting tomorrow’s direction*, we forecast whether tomorrow is up, from today's clos… | correct | A forecast for day 5 made at the close of day 4 may use returns of days 1 to 4 only; anything later is look-ahead (Lopez de Prado 2018 ch. 7; validation course, Features that know the answer). |
| `screens[0].question` | Tap every day whose return the day-5 forecast may use. | correct | same basis as the row above for this screen or item |
| `screens[0].widget.answer` | key = ["r0", "r1", "r2", "r3"] | correct | same basis as the row above for this screen or item |
| `screens[0].hints[0].text` | At the close of day 4, which returns have happened? | correct | same basis as the row above for this screen or item |
| `screens[0].hints[1].text` | Day 5's return is the thing we forecast. | correct | same basis as the row above for this screen or item |
| `screens[0].hints[2].text` | Days 1 to 4 only. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.correct` | Days 1 to 4: everything up to the close of the forecast day. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.generic` | Not quite right. Use only returns known at the close of day 4. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.byKey.r4` | You used day 5's return. That is the answer the forecast is trying to give: look-ahead. | correct | same basis as the row above for this screen or item |
| `screens[0].feedback.byKey.r5` | Day 6 is two days in the future at the close of day 4. | correct | same basis as the row above for this screen or item |
| `screens[0].explain.text` | The row for day $t$ holds features built from returns up to $t$, and its label is day $t + 1$'… | correct | same basis as the row above for this screen or item |
| `screens[1].prose` | Write the two features: today's return, and today's volatility, the standard deviation of the … | correct | Row t uses returns up to t and the label is the sign of r[t+1]. NumPy std divides by n (ddof = 0), stated in the widget. Hand value: std(0.0042, -0.011, 0.0035) = 0.007006. A window shifted one day forward and a same-day label both fail the hidden tests (script mut.l12.s1). |
| `screens[1].question` | Complete `make_threshold_features(returns, vol_window)`. | correct | same basis as the row above for this screen or item |
| `screens[1].widget.how` | Check runs 6 hidden tests on short lists whose rows and labels must line up exactly. Volatilit… | correct | same basis as the row above for this screen or item |
| `screens[1].widget.solution` | solution code: return np.array(X), np.array(y) | correct | same basis as the row above for this screen or item |
| `screens[1].widget.tests[0]` | 6 hidden tests, expected values | correct | same basis as the row above for this screen or item |
| `screens[1].hints[0].text` | With a window of 3, the first full window ends on index 2. | correct | same basis as the row above for this screen or item |
| `screens[1].hints[1].text` | The last row must have a next day, so stop before `len(r) - 1`. | correct | same basis as the row above for this screen or item |
| `screens[1].hints[2].text` | `range(vol_window - 1, len(r) - 1)`, `r[t - vol_window + 1:t + 1].std()` and `int(r[t + 1] > 0… | correct | same basis as the row above for this screen or item |
| `screens[1].feedback.correct` | Three rows from six days with a 3-day window, each labelled by the day after. | correct | same basis as the row above for this screen or item |
| `screens[1].feedback.generic` | Some tests failed. Check the first and last day, and that the label is day $t + 1$. | correct | same basis as the row above for this screen or item |
| `screens[1].explain.text` | Six returns and a 3-day window give rows for days 3, 4 and 5; day 6 has no tomorrow. Shift the… | correct | same basis as the row above for this screen or item |
| `screens[2].prose` | `make_returns(4)` simulates 1,000 days with a planted signal. When trailing volatility is abov… | correct | Shares 0.526, 0.297, 0.735 and counts 616, 202, 162 recomputed from make_study(4) (script l12.signal). A linear score w.x + b is monotone in each feature, so it cannot represent an effect of /return/ that exists only above a volatility threshold (ESL 9.2.4 on interactions; ISLR 8.1.3). |
| `screens[2].canvas.state.caption` | Days after: low vol (616), high vol with a small move (202), high vol with a big move (162). | correct | same basis as the row above for this screen or item |
| `screens[2].question` | Why can a logistic regression on today's return and volatility not draw this pattern? | correct | same basis as the row above for this screen or item |
| `screens[2].widget.options[0].text` | Today's move size matters only when vol is high. A linear score in the two features cannot swi… | correct | same basis as the row above for this screen or item |
| `screens[2].widget.options[1].text` | The three noise columns confuse it | correct | same basis as the row above for this screen or item |
| `screens[2].widget.options[1].why` | Noise columns cost every model a little. The deeper problem is the shape of the signal. | correct | same basis as the row above for this screen or item |
| `screens[2].widget.options[2].text` | The signal is too small for any model | correct | same basis as the row above for this screen or item |
| `screens[2].widget.options[2].why` | In high vol the share of up days moves from 0.297 to 0.735: that is not small. | correct | same basis as the row above for this screen or item |
| `screens[2].widget.options[3].text` | The features are not standardised | correct | same basis as the row above for this screen or item |
| `screens[2].widget.options[3].why` | Standardising rescales the inputs; a linear score stays linear. | correct | same basis as the row above for this screen or item |
| `screens[2].hints[0].text` | Is the effect of today's return the same at every volatility level? | correct | same basis as the row above for this screen or item |
| `screens[2].hints[1].text` | Big moves up and big moves down both lead to rises: the sign of today's return does not matter. | correct | same basis as the row above for this screen or item |
| `screens[2].hints[2].text` | A tree splits on vol above 1.2%, then on the size of the move: a threshold interaction. | correct | same basis as the row above for this screen or item |
| `screens[2].feedback.correct` | It is a threshold interaction, exactly what trees draw. | correct | same basis as the row above for this screen or item |
| `screens[2].feedback.generic` | Not quite right. Ask what shape a logistic regression's score can take. | correct | same basis as the row above for this screen or item |
| `screens[2].explain.text` | A big move of either sign leads to a rise, so today's return has no single slope. The effect a… | correct | same basis as the row above for this screen or item |
| `screens[3].prose` | The study has 980 rows. As in *Walking forward*, `TimeSeriesSplit(n_splits=5, test_size=50, ga… | correct | TimeSeriesSplit(n_splits=5, test_size=50, gap=1) on 980 rows reproduced (script l12.s3): train ends at test start minus gap minus 1. With a one-day label and features up to day t, no label overlaps the test block, so gap = 1 is spare caution (purge length h - 1 = 0: Lopez de Prado 2018 ch. 7). |
| `screens[3].question` | What is the last training row in fold 1? | correct | same basis as the row above for this screen or item |
| `screens[3].widget.answer` | key = 728 | correct | same basis as the row above for this screen or item |
| `screens[3].widget.accept` | 728: the gap of 1 drops row 729. | correct | same basis as the row above for this screen or item |
| `screens[3].widget.wrong[0]` | slip nogap = 729 | correct | same basis as the row above for this screen or item |
| `screens[3].widget.wrong[1]` | slip test = 730 | correct | same basis as the row above for this screen or item |
| `screens[3].hints[0].text` | The gap removes rows just before the test block. | correct | same basis as the row above for this screen or item |
| `screens[3].hints[1].text` | Row 729 sits between training and the first test row. | correct | same basis as the row above for this screen or item |
| `screens[3].hints[2].text` | Training ends at 730 − 1 − 1 = 728. | correct | same basis as the row above for this screen or item |
| `screens[3].feedback.correct` | Row 729 falls in the gap of 1, so training ends at 728. | correct | same basis as the row above for this screen or item |
| `screens[3].feedback.generic` | Not quite right. Start from the first test row and step back past the gap. | correct | same basis as the row above for this screen or item |
| `screens[3].feedback.byKey.nogap` | That ignores the gap. `gap=1` drops row 729, the row just before the test block. | correct | same basis as the row above for this screen or item |
| `screens[3].feedback.byKey.test` | Row 730 is the first test row; it cannot also train. | correct | same basis as the row above for this screen or item |
| `screens[3].explain.text` | Row 729's label is the next day's direction, and that day's return is a feature of test row 73… | correct | same basis as the row above for this screen or item |
| `screens[4].prose` | Fit all three families in every fold: logistic regression, a small random forest and boosting.… | correct | Expected hit rates reproduced natively with sklearn 1.6.1 (script code.native_solutions, l12.table). boost_fit chooses its stage on the last 20% of each training window, in time order. |
| `screens[4].question` | Complete `walk_forward_models` so it returns the out-of-sample hit rates of logistic, forest a… | correct | same basis as the row above for this screen or item |
| `screens[4].widget.how` | Check runs 4 hidden tests on `make_study(seed, kind)`, which is already defined with `boost_fi… | correct | same basis as the row above for this screen or item |
| `screens[4].widget.solution` | solution code: for k in ("logistic", "forest", "boost")) | correct | same basis as the row above for this screen or item |
| `screens[4].widget.tests[0]` | 4 hidden tests, expected values | correct | same basis as the row above for this screen or item |
| `screens[4].hints[0].text` | Every model is fitted on `Xtr, ytr` only. | correct | same basis as the row above for this screen or item |
| `screens[4].hints[1].text` | `make_pipeline(StandardScaler(), LogisticRegression()).fit(Xtr, ytr)`; the forest takes the se… | correct | same basis as the row above for this screen or item |
| `screens[4].hints[2].text` | Return `tuple(round(float(np.mean((np.array(preds[k]) > 0.5) == truth)), 4) for k in ("logisti… | correct | same basis as the row above for this screen or item |
| `screens[4].feedback.correct` | On `make_study(4)`: logistic 0.476, forest 0.568, boosting 0.532. | correct | same basis as the row above for this screen or item |
| `screens[4].feedback.generic` | Some tests failed. Fit each model on the training rows of the fold, and score the pooled test … | correct | same basis as the row above for this screen or item |
| `screens[4].explain.text` | On the threshold data the forest scores 56.8% and boosting 53.2%; logistic scores 47.6%. With … | correct | same basis as the row above for this screen or item |
| `screens[5].prose` | In the test period 48.4% of days were up, so always forecasting down scores 51.6%: the **base … | correct | Standard error of a proportion sqrt(b(1 - b)/n) (Casella and Berger example 10.3.5, score test of a proportion). sqrt(0.516 x 0.484 / 250) = 0.0316; (0.568 - 0.516)/0.0316 = 1.645; 0.04/0.0316 = 1.265; 0.04/0.01 = 4. |
| `screens[5].question` | Complete `edge_t_stat(hit_rate, base_rate, n)`, rounded to 4 places. | correct | same basis as the row above for this screen or item |
| `screens[5].widget.how` | Check runs 5 hidden tests with exact numbers, compared with math.isclose. No packages needed. | correct | same basis as the row above for this screen or item |
| `screens[5].widget.solution` | solution code: return round((hit_rate - base_rate) / se, 4) | correct | same basis as the row above for this screen or item |
| `screens[5].widget.tests[0]` | 5 hidden tests, expected values | correct | same basis as the row above for this screen or item |
| `screens[5].hints[0].text` | The standard error uses the base rate, not the hit rate. | correct | same basis as the row above for this screen or item |
| `screens[5].hints[1].text` | $\sqrt{0.516 \times 0.484 / 250} = 0.0316$. | correct | same basis as the row above for this screen or item |
| `screens[5].hints[2].text` | `se = math.sqrt(base_rate * (1 - base_rate) / n)`. | correct | same basis as the row above for this screen or item |
| `screens[5].feedback.correct` | 54% on 250 days is 1.26 standard errors; on 2,500 days it would be 4. | correct | same basis as the row above for this screen or item |
| `screens[5].feedback.generic` | Some tests failed. Divide the edge by $\sqrt{b(1 - b)/n}$. | correct | same basis as the row above for this screen or item |
| `screens[5].explain.text` | The standard error on 250 days is 3.2 percentage points; clearing two of them needs an edge of… | correct | same basis as the row above for this screen or item |
| `screens[6].prose` | Here is the walk-forward table for `make_study(4)`, all on the same 250 test days. AUC asks ho… | correct | Hit rates and AUC reproduced (script l12.table); edges and t recomputed (script l12.s6). AUC of a constant forecast is 0.5 (Fawcett 2006). Best-of-three selection inflates the winner (White 2000, reality check). |
| `screens[6].question` | Fill in each model's edge over the base rate and its $t$ statistic. | correct | same basis as the row above for this screen or item |
| `screens[6].widget.rows[0][1].answer` | key = -0.04 | correct | same basis as the row above for this screen or item |
| `screens[6].widget.rows[0][2].answer` | key = -1.27 | correct | same basis as the row above for this screen or item |
| `screens[6].widget.rows[1][1].answer` | key = 0.052 | correct | same basis as the row above for this screen or item |
| `screens[6].widget.rows[1][2].answer` | key = 1.65 | correct | same basis as the row above for this screen or item |
| `screens[6].widget.rows[2][1].answer` | key = 0.016 | correct | same basis as the row above for this screen or item |
| `screens[6].widget.rows[2][2].answer` | key = 0.51 | correct | same basis as the row above for this screen or item |
| `screens[6].hints[0].text` | Edge is hit rate minus 0.516. | correct | same basis as the row above for this screen or item |
| `screens[6].hints[1].text` | Divide each edge by 0.0316. | correct | same basis as the row above for this screen or item |
| `screens[6].hints[2].text` | Edges −0.040, 0.052, 0.016; $t$ −1.27, 1.65, 0.51. | correct | same basis as the row above for this screen or item |
| `screens[6].feedback.correct` | The best model, the forest, sits 1.65 standard errors above the base rate. | correct | same basis as the row above for this screen or item |
| `screens[6].feedback.generic` | Not quite right. Subtract 0.516, then divide by 0.0316. | correct | same basis as the row above for this screen or item |
| `screens[6].explain.text` | Both tree models beat the base rate and logistic does not, as the threshold signal predicts. B… | correct | same basis as the row above for this screen or item |
| `screens[7].prose` | Now trade it. Each model goes long £1m when $p > 0.5$ and short £1m otherwise, at the close, f… | correct | P&L before and after 10 bp per unit traded reproduced from the walk-forward forecasts (script l12.pnl): forest 201 - 121 = 80, boosting 171 - 69 = 102, logistic 13 - 217 = -204 (thousands). |
| `screens[7].question` | Which model ends with the most P&L after costs? Why is that not the model with the best hit ra… | correct | same basis as the row above for this screen or item |
| `screens[7].widget.options[0].text` | Boosting, £102k against the forest's £80k. P&L weighs each day by the size of the move, and co… | correct | same basis as the row above for this screen or item |
| `screens[7].widget.options[1].text` | The forest, since it has the best hit rate | correct | same basis as the row above for this screen or item |
| `screens[7].widget.options[1].why` | You took hit rate as P&L. The forest makes £80k, boosting £102k: big days count more than many… | correct | same basis as the row above for this screen or item |
| `screens[7].widget.options[2].text` | Logistic: it trades least, so it pays least in costs | correct | same basis as the row above for this screen or item |
| `screens[7].widget.options[2].why` | Logistic loses £204k after costs. Fewer turns do not help a forecast that is wrong more often … | wrong | Logistic turns its position most, not least: costs 217 against 121 and 69 (thousands); before costs it is 13 up. The loss is all costs (script l12.logit_turns). Finding 2. |
| `screens[7].widget.options[3].text` | All three end near zero | correct | P&L before and after 10 bp per unit traded reproduced from the walk-forward forecasts (script l12.pnl): forest 201 - 121 = 80, boosting 171 - 69 = 102, logistic 13 - 217 = -204 (thousands). |
| `screens[7].widget.options[3].why` | The three end £306k apart: −£204k, £80k and £102k. | correct | same basis as the row above for this screen or item |
| `screens[7].hints[0].text` | Read the right-hand end of each line. | correct | same basis as the row above for this screen or item |
| `screens[7].hints[1].text` | Boosting ends highest, though its hit rate is lower than the forest's. | correct | same basis as the row above for this screen or item |
| `screens[7].hints[2].text` | Before costs the forest makes £201k and boosting £171k; costs take £121k and £69k. | correct | same basis as the row above for this screen or item |
| `screens[7].feedback.correct` | Hit rate counts days; P&L weighs them. | correct | same basis as the row above for this screen or item |
| `screens[7].feedback.generic` | Not quite right. Read the end of each line, then compare with the hit rates. | correct | same basis as the row above for this screen or item |
| `screens[7].explain.text` | Before costs the forest makes £201k and boosting £171k. The forest turns its position more oft… | correct | same basis as the row above for this screen or item |
| `screens[8].prose` | Write the P&L rule. Going from short to long is a change of 2 units, so it costs twice. `thres… | correct | Position sign(p - threshold) times next-day return, minus cost times /change in position/, starting flat. Hand table: 0.009, -0.011, -0.003 cumulative; flat case and threshold 0.55 case recomputed by the native run of the tests. |
| `screens[8].question` | Complete `pnl_after_costs`. | correct | same basis as the row above for this screen or item |
| `screens[8].widget.how` | Check runs 5 hidden tests on short series. Lists must match exactly after rounding to 6 places… | correct | same basis as the row above for this screen or item |
| `screens[8].widget.solution` | solution code: return np.round(np.cumsum(daily), 6) | correct | same basis as the row above for this screen or item |
| `screens[8].widget.tests[0]` | 5 hidden tests, expected values | correct | same basis as the row above for this screen or item |
| `screens[8].hints[0].text` | Build the position with two nested `np.where` calls. | correct | same basis as the row above for this screen or item |
| `screens[8].hints[1].text` | The cost is `cost_bp / 10000` times the size of the position change. | correct | same basis as the row above for this screen or item |
| `screens[8].hints[2].text` | `pos = np.where(p > threshold, 1.0, np.where(p < 1 - threshold, -1.0, 0.0))` and `daily = pos … | correct | same basis as the row above for this screen or item |
| `screens[8].feedback.correct` | The three-day example makes 0 before costs and −0.003 after them. | correct | same basis as the row above for this screen or item |
| `screens[8].feedback.generic` | Some tests failed. Position from $p$, return times position, minus the cost of each change. | correct | same basis as the row above for this screen or item |
| `screens[8].explain.text` | Without costs the three days make $0.01 - 0.02 + 0.01 = 0$. At 10 bp a unit, opening costs 0.0… | correct | same basis as the row above for this screen or item |
| `screens[9].prose` | A colleague reruns the study with `KFold(5, shuffle=True, random_state=0)`. Each of the 980 da… | correct | Shuffled 5-fold figures reproduced (script l12.shuffled_table) and t recomputed (l12.s9_t). Training on later days than the scored day is invalid for a trading claim: Lopez de Prado (2018) ch. 7; Bergmeir and Benitez (2012). |
| `screens[9].question` | The colleague says boosting is now proven, at $t = 4.09$. What is wrong? | correct | same basis as the row above for this screen or item |
| `screens[9].widget.options[0].text` | Shuffled folds train on days after the ones they score, so drifting regimes leak in. Only the … | wrong | "so drifting regimes leak in": not on this data (script l12.shuffle_leak). The first half, training on later days, is true and sufficient. Finding 1. |
| `screens[9].widget.options[1].text` | Nothing: more test days give a more precise answer | correct | Shuffled 5-fold figures reproduced (script l12.shuffled_table) and t recomputed (l12.s9_t). Training on later days than the scored day is invalid for a trading claim: Lopez de Prado (2018) ch. 7; Bergmeir and Benitez (2012). |
| `screens[9].widget.options[1].why` | You trusted the larger sample. The models scoring 2019 were trained on 2020: no trader ever ha… | correct | same basis as the row above for this screen or item |
| `screens[9].widget.options[2].text` | Only that the forest should be preferred, since it was best before | correct | same basis as the row above for this screen or item |
| `screens[9].widget.options[2].why` | Picking between the two is not the problem; the shuffled numbers are not valid for either. | correct | same basis as the row above for this screen or item |
| `screens[9].widget.options[3].text` | The random seed: another seed would give a lower $t$ | correct | same basis as the row above for this screen or item |
| `screens[9].widget.options[3].why` | The seed moves the numbers a little. The flaw is training on the future, at every seed. | correct | same basis as the row above for this screen or item |
| `screens[9].hints[0].text` | Which days trained the model that scored day 400? | correct | same basis as the row above for this screen or item |
| `screens[9].hints[1].text` | Days 401 to 979 were mostly in its training set. | correct | same basis as the row above for this screen or item |
| `screens[9].hints[2].text` | The mean drifts slowly, so nearby future days teach the model what day 400 was like. | wrong | The drift is too small to teach a model anything about day 400 (script l12.drift_size). Finding 1. |
| `screens[9].feedback.correct` | Random folds on time series answer a question no trader faces. | imprecise | True as a rule; the screen's evidence does not show a leak. Finding 1. |
| `screens[9].feedback.generic` | Not quite right. Ask when the training days happened, relative to the test day. | correct | Shuffled 5-fold figures reproduced (script l12.shuffled_table) and t recomputed (l12.s9_t). Training on later days than the scored day is invalid for a trading claim: Lopez de Prado (2018) ch. 7; Bergmeir and Benitez (2012). |
| `screens[9].feedback.byKey.fine` | You read the bigger $n$ as better evidence. The forecasts used the future, so the $t$ of 4.09 … | wrong | "the t of 4.09 measures a leak, not an edge": the signal is planted and real; 4.09 comes from 980 scored days and that signal (script l12.shuffle_leak). Finding 1. |
| `screens[9].feedback.byKey.seed` | Changing the seed keeps the leak. The splits themselves must respect time. | correct | Shuffled 5-fold figures reproduced (script l12.shuffled_table) and t recomputed (l12.s9_t). Training on later days than the scored day is invalid for a trading claim: Lopez de Prado (2018) ch. 7; Bergmeir and Benitez (2012). |
| `screens[9].explain.text` | Boosting's edge rises from 1.6 to 6.5 points and its $t$ from 0.51 to 4.09. The returns' mean … | wrong | No inflation from shuffling is detectable on this generator: shuffled accuracy minus true forward accuracy +0.008 (se 0.010) with the signal, -0.005 (se 0.009) without. The mean's drift has sd 0.0002 against a daily vol of 0.012. "Random folds only ever flatter" is not shown (script l12.shuffle_leak, l12.drift_size). Finding 1. |
| `screens[10].prose` | The desk head reads the note and asks: which fold did the forest win in, and by how much? Here… | correct | Per-fold hit rates reproduced (script l12.table via the same walk); pooled means 0.476, 0.568, 0.532; forest minus the best constant by fold +4, +12, +8, -6, 0 points; sqrt(0.25/50) = 0.071 (script l12.s10). |
| `screens[10].question` | What is the honest answer? | correct | same basis as the row above for this screen or item |
| `screens[10].widget.options[0].text` | Mostly in folds 2 and 3, by 12 and 8 points over the best constant. It lost fold 4 by 6. One 5… | correct | same basis as the row above for this screen or item |
| `screens[10].widget.options[1].text` | In every fold, which makes the edge robust | correct | same basis as the row above for this screen or item |
| `screens[10].widget.options[1].why` | In fold 4 the forest scored 0.46, below always-down's 0.52. | correct | same basis as the row above for this screen or item |
| `screens[10].widget.options[2].text` | Folds do not matter: only the pooled 56.8% counts | correct | same basis as the row above for this screen or item |
| `screens[10].widget.options[2].why` | The pooled number hides that two blocks carry it. That is exactly what the desk head is asking… | correct | same basis as the row above for this screen or item |
| `screens[10].widget.options[3].text` | Boosting won more folds, so it is the better model | correct | same basis as the row above for this screen or item |
| `screens[10].widget.options[3].why` | Boosting beat the forest in folds 3 and 4, the forest won folds 1, 2 and 5. With 50 days a fol… | correct | same basis as the row above for this screen or item |
| `screens[10].hints[0].text` | Compare the forest with the best constant in each fold: the larger of up and down days. | correct | same basis as the row above for this screen or item |
| `screens[10].hints[1].text` | Fold 2's best constant is 0.52; fold 4's is 0.52 too. | correct | same basis as the row above for this screen or item |
| `screens[10].hints[2].text` | The forest beats the constant by 12 points in fold 2, 8 in fold 3, and loses in fold 4. | correct | same basis as the row above for this screen or item |
| `screens[10].feedback.correct` | Two strong blocks and one loss: suggestive, not stable. | correct | same basis as the row above for this screen or item |
| `screens[10].feedback.generic` | Not quite right. Read the forest column fold by fold against the base rate. | correct | same basis as the row above for this screen or item |
| `screens[10].explain.text` | One block of 50 days has a standard error of about 7 points, so single folds swing widely. A d… | correct | same basis as the row above for this screen or item |
| `screens[11].prose` | This is the 2.1 exit: one tabular prediction problem, end to end. Features without look-ahead,… | correct | Figures as screens 7 to 11. Reporting all models tried, the margin in standard errors and the per-fold spread: Harvey, Liu and Zhu (2016); Lopez de Prado (2018) ch. 11. |
| `screens[11].question` | Which paragraph would a desk accept? | correct | same basis as the row above for this screen or item |
| `screens[11].widget.options[0].text` | Trees beat logistic, consistent with a volatility threshold. But the best of three is 1.65 sta… | imprecise | The forest beats the best constant in three folds (+4, +12, +8 points), ties one and loses one; it is the best of the three models in folds 1, 2 and 5. "Wins in two of five" matches neither count (script l12.s11_two_of_five). Finding 10. |
| `screens[11].widget.options[1].text` | The forest predicts direction with 56.8% accuracy and makes £80k a year after costs. | correct | Figures as screens 7 to 11. Reporting all models tried, the margin in standard errors and the per-fold spread: Harvey, Liu and Zhu (2016); Lopez de Prado (2018) ch. 11. |
| `screens[11].widget.options[1].why` | You reported the best of three as if it were the only model tried, and read 250 days as proof. | correct | same basis as the row above for this screen or item |
| `screens[11].widget.options[2].text` | No model is significant, so the study found nothing. | correct | same basis as the row above for this screen or item |
| `screens[11].widget.options[2].why` | That discards real information: the trees beat logistic in the way the threshold predicts. Say… | correct | same basis as the row above for this screen or item |
| `screens[11].widget.options[3].text` | To confirm, we reran with shuffled folds, where boosting reaches $t = 4.09$. | correct | same basis as the row above for this screen or item |
| `screens[11].widget.options[3].why` | Shuffled folds train on the future. Citing them would undo the study's main strength. | correct | same basis as the row above for this screen or item |
| `screens[11].hints[0].text` | A good paragraph says what was tried, what was found, and how sure it is. | correct | same basis as the row above for this screen or item |
| `screens[11].hints[1].text` | Three models were tried; the forest was best on one test period. | correct | same basis as the row above for this screen or item |
| `screens[11].hints[2].text` | State the margin in standard errors, the folds, and what more is needed. | correct | same basis as the row above for this screen or item |
| `screens[11].feedback.correct` | It reports the winner, the number of tries, the uncertainty and the next step. | correct | same basis as the row above for this screen or item |
| `screens[11].feedback.generic` | Not quite right. Look for the paragraph that counts the tries and the uncertainty. | correct | same basis as the row above for this screen or item |
| `screens[11].explain.text` | The study is honest because its choices were made before the results: time-ordered splits, a p… | correct | same basis as the row above for this screen or item |
| `summary.ideas[0]` | Build features from data known at the close and label them with the next day; check the alignm… | correct | Restates screens 2, 4, 6 to 10 with the same bases. |
| `summary.ideas[1]` | Score every model on the same walk-forward, purged test days. Report hit rate against the base… | correct | same basis as the row above for this screen or item |
| `summary.ideas[2]` | Trees beat a linear model when the signal is a threshold or an interaction. On 250 days the ma… | correct | same basis as the row above for this screen or item |
| `summary.formula.tex` | t = \dfrac{\hat h - b}{\sqrt{b(1 - b)/n}} | correct | same basis as the row above for this screen or item |
| `summary.formula.note` | On 250 days one standard error is about 3.2 points. | correct | same basis as the row above for this screen or item |
| `summary.trap` | Shuffled folds on daily data train on the future; they inflate the tree models' edge and its $… | wrong | "they inflate the tree models' edge and its t statistic": not measured on this generator (script l12.shuffle_leak). Finding 1. |
| `quiz[0].prose` | On `make_study(8, kind='linear')` every day reverses 0.3 times yesterday's return. The walk-fo… | correct | Linear signal figures reproduced by the native test run (0.644, 0.628, 0.612). A mean shift proportional to yesterday's return gives a probit-type, near-linear log-odds in that return. |
| `quiz[0].question` | Why does logistic win here? | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[0].text` | The signal is a straight line in today's return: logistic fits it with one coefficient, trees … | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[1].text` | Luck: trees are always better | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[1].why` | You assumed trees always win. On a linear signal the linear model is the right shape. | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[2].text` | The trees were not tuned | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[2].why` | Tuning helps trees a little, but steps still approximate a line with error. | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[3].text` | The noise columns hurt only the trees | correct | same basis as the row above for this screen or item |
| `quiz[0].widget.options[3].why` | Noise hurts all three models. | correct | same basis as the row above for this screen or item |
| `quiz[0].feedback.correct` | Match the model to the shape of the signal. | correct | same basis as the row above for this screen or item |
| `quiz[0].feedback.generic` | Not quite right. Ask what shape the signal has. | correct | same basis as the row above for this screen or item |
| `quiz[0].explain.text` | A reversal proportional to yesterday's return is linear on the log-odds scale, near enough. Lo… | correct | same basis as the row above for this screen or item |
| `quiz[1].prose` | On `make_study(7, kind='none')` the hit rates are 0.516, 0.460 and 0.512, and the base rate is… | correct | Figures reproduced by the native test run of homework-3 (0.516, 0.46, 0.512, base 0.512): gaps of 0.13 and -1.65 standard errors of 0.0316. |
| `quiz[1].question` | What does this say? | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[0].text` | All three are within two standard errors of the base rate. No model found anything, which is r… | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[1].text` | Logistic has a small real edge | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[1].why` | 0.516 against 0.512 is 0.1 standard errors: noise. | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[2].text` | The forest is broken | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[2].why` | Its 0.460 is 1.6 standard errors below the base rate on 250 days, within chance. | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[3].text` | More trees would find the signal | correct | same basis as the row above for this screen or item |
| `quiz[1].widget.options[3].why` | There is no signal to find; more trees would fit more noise. | correct | same basis as the row above for this screen or item |
| `quiz[1].feedback.correct` | A study that finds nothing on noise is working. | correct | same basis as the row above for this screen or item |
| `quiz[1].feedback.generic` | Not quite right. Convert each gap to standard errors of about 3.2 points. | correct | same basis as the row above for this screen or item |
| `quiz[1].explain.text` | One standard error on 250 days is about 3.2 points. Every model lies within two of the base ra… | correct | same basis as the row above for this screen or item |
| `quiz[2].prose` | A model scores 54% on 250 test days against a base rate of 50%. It was the best of four models… | correct | 0.04 / sqrt(0.25/250) = 1.265. P(max of four independent N(0,1) > 1.26) = 1 - 0.896^4 = 0.36. |
| `quiz[2].question` | What is the fair reading? | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[0].text` | About 1.3 standard errors, and the best of four: weak evidence that needs more history | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[1].text` | Four points of edge on 250 days is proof of skill | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[1].why` | You read 54% as proof. Its $t$ is 1.26, and picking the best of four lifts that further. | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[2].text` | It is certainly noise | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[2].why` | It may be noise; 1.26 standard errors cannot rule out a small edge either. | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[3].text` | Since four models were tried, the edge is really 16 points | correct | same basis as the row above for this screen or item |
| `quiz[2].widget.options[3].why` | Trying more models makes the winner's edge less trustworthy, not larger. | correct | same basis as the row above for this screen or item |
| `quiz[2].feedback.correct` | Count the tries and the standard errors. | correct | same basis as the row above for this screen or item |
| `quiz[2].feedback.generic` | Not quite right. Compute $(0.54 - 0.5)/\sqrt{0.25/250}$. | correct | same basis as the row above for this screen or item |
| `quiz[2].explain.text` | $0.04 / 0.0316 = 1.26$. The best of four models, even with no skill, often scores this well. M… | wrong | As printed, 0.04 / 0.0316 = 1.27 (1.2658); 1.26 needs the unrounded standard error 0.031623 (script print.l12.q2). Finding 20. |
| `quiz[3].prose` | The boosted model's AUC is 0.536 on the test days; logistic's is 0.456. | correct | AUC = P(score of a random positive > score of a random negative) (Fawcett 2006; Hanley and McNeil 1982); 1 - 0.456 = 0.544; choosing to flip after seeing the test period is selection on the test set. |
| `quiz[3].question` | What does an AUC below 0.5 mean for logistic? | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[0].text` | It ranks up days below down days more often than not in this period. That is worse than a coin… | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[1].text` | Flip its signal and it becomes a good model | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[1].why` | Flipping would score 0.544 on this period, but that choice uses the test days. It is look-ahea… | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[2].text` | Its probabilities are badly calibrated | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[2].why` | AUC measures ranking, not calibration. | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[3].text` | Nothing: AUC and hit rate say the same thing | correct | same basis as the row above for this screen or item |
| `quiz[3].widget.options[3].why` | They differ: hit rate uses one threshold, AUC every threshold. | correct | same basis as the row above for this screen or item |
| `quiz[3].feedback.correct` | Below 0.5 means its ordering is wrong more often than right, here. | correct | same basis as the row above for this screen or item |
| `quiz[3].feedback.generic` | Not quite right. Recall what AUC measures. | correct | same basis as the row above for this screen or item |
| `quiz[3].explain.text` | AUC is the chance that a random up day gets a higher $p$ than a random down day. At 0.456 logi… | correct | same basis as the row above for this screen or item |

## review-3.json

| JSON path | Claim | Verdict | Basis |
|---|---|---|---|
| `items[0].prose` | Four trades of 1, 2, 3 and 4 lots paid slippage of 2, 4, 9 and 11 bp. A first stump splits at … | correct | Right leaf mean (9 + 11)/2 = 10; residual 9 - 10 = -1; slips +1 and 2.5. |
| `items[0].question` | What residual is left on the 3-lot trade? | correct | same basis as the row above for this screen or item |
| `items[0].widget.answer` | key = -1 | correct | same basis as the row above for this screen or item |
| `items[0].widget.accept` | −1: the right leaf predicts 10, and $9 - 10 = -1$. | correct | same basis as the row above for this screen or item |
| `items[0].widget.wrong[0]` | slip flip = 1 | correct | same basis as the row above for this screen or item |
| `items[0].widget.wrong[1]` | slip all = 2.5 | correct | same basis as the row above for this screen or item |
| `items[0].feedback.correct` | The right leaf predicts 10 bp, so the residual is −1 bp. | correct | same basis as the row above for this screen or item |
| `items[0].feedback.generic` | Not quite right. Find the right leaf's mean, then subtract it from 9. | correct | same basis as the row above for this screen or item |
| `items[0].feedback.byKey.flip` | You computed $\hat y - y$. The residual is the outcome minus the prediction. | correct | same basis as the row above for this screen or item |
| `items[0].feedback.byKey.all` | You used the mean of all four trades, 6.5. The stump predicts each side's own mean. | correct | same basis as the row above for this screen or item |
| `items[0].explain.text` | The right leaf holds 9 and 11, mean 10. The residual is $y - \hat y = 9 - 10 = -1$. The next s… | correct | same basis as the row above for this screen or item |
| `items[1].prose` | Two teams each build 500 trees on the same loan book. Team A grows deep trees on bootstrap sam… | correct | Bagging reduces variance, boosting reduces bias and needs its number of trees chosen on held-out data (ESL 10.1, 10.12, 15.1). |
| `items[1].question` | Which statement is right? | correct | same basis as the row above for this screen or item |
| `items[1].widget.options[0].text` | A mainly cuts variance; B mainly cuts bias, and B's number of trees must be chosen on held-out… | correct | same basis as the row above for this screen or item |
| `items[1].widget.options[1].text` | A mainly cuts bias; B mainly cuts variance | correct | same basis as the row above for this screen or item |
| `items[1].widget.options[1].why` | You swapped the two. Averaging deep trees cuts variance; adding small corrections cuts bias. | correct | same basis as the row above for this screen or item |
| `items[1].widget.options[2].text` | Both are random forests with different settings | correct | same basis as the row above for this screen or item |
| `items[1].widget.options[2].why` | B's trees depend on each other: that is boosting, not a forest. | correct | same basis as the row above for this screen or item |
| `items[1].widget.options[3].text` | Adding trees can only help either team | correct | same basis as the row above for this screen or item |
| `items[1].widget.options[3].why` | That holds roughly for A. For B, extra trees eventually fit noise. | correct | same basis as the row above for this screen or item |
| `items[1].feedback.correct` | Bagging averages away variance; boosting adds capacity step by step. | correct | same basis as the row above for this screen or item |
| `items[1].feedback.generic` | Not quite right. Ask which team's trees depend on the trees before them. | correct | same basis as the row above for this screen or item |
| `items[1].explain.text` | Team A's trees are independent and noisy; their average is steadier. Team B's trees each fix w… | correct | same basis as the row above for this screen or item |
| `items[2].prose` | A model was tuned at ν = 0.2: the validation curve's minimum is at 120 trees. You change to ν … | correct | Smaller shrinkage needs more trees; re-read the validation curve (ESL 10.12.1). |
| `items[2].question` | What should you do about the number of trees? | correct | same basis as the row above for this screen or item |
| `items[2].widget.options[0].text` | Grow well past 120, about 500 or more, and read the new minimum off a fresh validation curve | correct | same basis as the row above for this screen or item |
| `items[2].widget.options[1].text` | Keep 120 trees | correct | same basis as the row above for this screen or item |
| `items[2].widget.options[1].why` | You carried the best number of trees across a change of ν. A quarter of the step size needs se… | correct | same basis as the row above for this screen or item |
| `items[2].widget.options[2].text` | Cut to 30 trees, a quarter | correct | same basis as the row above for this screen or item |
| `items[2].widget.options[2].why` | Smaller steps need more trees, not fewer. | correct | same basis as the row above for this screen or item |
| `items[2].widget.options[3].text` | It does not matter: small ν never overfits | correct | same basis as the row above for this screen or item |
| `items[2].widget.options[3].why` | Small ν overfits more slowly, but it still overfits, and with too few trees it underfits. | correct | same basis as the row above for this screen or item |
| `items[2].feedback.correct` | The best number of trees belongs to one learning rate. | correct | same basis as the row above for this screen or item |
| `items[2].feedback.generic` | Not quite right. Ask how far 120 small steps go. | correct | same basis as the row above for this screen or item |
| `items[2].explain.text` | At a quarter of the step size, 120 trees cover roughly a quarter of the distance. Search up to… | correct | same basis as the row above for this screen or item |
| `items[3].prose` | A desk suspects that a carry signal pays only when volatility is low. It boosts stumps on carr… | correct | Boosted stumps are additive: no interaction (ESL 10.11). |
| `items[3].question` | What can this model learn about the suspicion? | correct | same basis as the row above for this screen or item |
| `items[3].widget.options[0].text` | Nothing: stumps add a carry effect and a vol effect, so carry's effect cannot depend on vol | correct | same basis as the row above for this screen or item |
| `items[3].widget.options[1].text` | All of it, given 2,000 trees | correct | same basis as the row above for this screen or item |
| `items[3].widget.options[1].why` | You expected more trees to help. Any number of stumps is a sum of one-feature steps. | correct | same basis as the row above for this screen or item |
| `items[3].widget.options[2].text` | Half of it, since half the trees will split on vol | correct | same basis as the row above for this screen or item |
| `items[3].widget.options[2].why` | Splitting on vol in one tree and on carry in another still adds two separate effects. | correct | same basis as the row above for this screen or item |
| `items[3].widget.options[3].text` | All of it, if ν is small enough | correct | same basis as the row above for this screen or item |
| `items[3].widget.options[3].why` | ν changes speed, not the shapes the sum can draw. | correct | same basis as the row above for this screen or item |
| `items[3].feedback.correct` | Depth 1 is additive; the suspicion is an interaction. | correct | same basis as the row above for this screen or item |
| `items[3].feedback.generic` | Not quite right. Ask what one split per tree can express. | correct | same basis as the row above for this screen or item |
| `items[3].explain.text` | An interaction needs a tree that splits on vol and then on carry. Depth 2 is the least that ca… | correct | same basis as the row above for this screen or item |
| `items[4].prose` | A boosted default model currently gives a firm $p = 0.15$. The firm defaulted, $y = 1$. | correct | Negative gradient of the binomial deviance in F is y - p = 0.85 (Friedman 2001). |
| `items[4].question` | What is this firm's target for the next tree under log loss? | correct | same basis as the row above for this screen or item |
| `items[4].widget.answer` | key = 0.85 | correct | same basis as the row above for this screen or item |
| `items[4].widget.accept` | 0.85: the negative gradient is $y - p = 1 - 0.15$. | correct | same basis as the row above for this screen or item |
| `items[4].widget.wrong[0]` | slip grad = -0.85 | correct | same basis as the row above for this screen or item |
| `items[4].widget.wrong[1]` | slip p = 0.15 | correct | same basis as the row above for this screen or item |
| `items[4].feedback.correct` | The tree is pushed to raise this firm's log-odds. | correct | same basis as the row above for this screen or item |
| `items[4].feedback.generic` | Not quite right. The target is minus the slope, $y - p$. | correct | same basis as the row above for this screen or item |
| `items[4].feedback.byKey.grad` | That is the slope itself. The tree fits minus the slope. | correct | same basis as the row above for this screen or item |
| `items[4].feedback.byKey.p` | That is the current probability, not how far it is from the outcome. | correct | same basis as the row above for this screen or item |
| `items[4].explain.text` | The slope of the log loss in the log-odds is $p - y = -0.85$. The tree fits minus that, 0.85, … | correct | same basis as the row above for this screen or item |
| `items[5].prose` | The data are 2,000 days of features with 10-day forward labels. `HistGradientBoostingClassifie… | correct | Random validation fraction with overlapping labels leaks (script l11.daily_leak_mc). |
| `items[5].question` | What most likely went wrong? | correct | same basis as the row above for this screen or item |
| `items[5].widget.options[0].text` | The random validation fraction held days whose overlapping labels and features had near-copies… | correct | same basis as the row above for this screen or item |
| `items[5].widget.options[1].text` | The market changed in the next year | correct | same basis as the row above for this screen or item |
| `items[5].widget.options[1].why` | It may have, but the validation set had a simpler flaw: it was not later in time. | correct | same basis as the row above for this screen or item |
| `items[5].widget.options[2].text` | 60 trees are too few | correct | same basis as the row above for this screen or item |
| `items[5].widget.options[2].why` | The test loss is worse than the base rate: more trees would fit more noise. | correct | same basis as the row above for this screen or item |
| `items[5].widget.options[3].text` | The default learning rate is too high | correct | same basis as the row above for this screen or item |
| `items[5].widget.options[3].why` | The learning rate does not explain a validation score that flatters by this much. | correct | same basis as the row above for this screen or item |
| `items[5].feedback.correct` | Validate on a later block, with a gap, when labels overlap. | correct | same basis as the row above for this screen or item |
| `items[5].feedback.generic` | Not quite right. Ask which days the validation set held. | correct | same basis as the row above for this screen or item |
| `items[5].explain.text` | Each validation day had neighbours in training that share 9 of its 10 label days. The trees me… | correct | same basis as the row above for this screen or item |
| `items[6].prose` | A direction model scores 55% on 400 walk-forward test days. The base rate, always 'up', is 52%. | correct | 0.03 / sqrt(0.52 x 0.48 / 400) = 1.201; slips 0.06 and 2.0 (script key.review-3.i6). |
| `items[6].question` | What is its $t$ statistic, to 2 places? | correct | same basis as the row above for this screen or item |
| `items[6].widget.answer` | key = 1.2 | correct | same basis as the row above for this screen or item |
| `items[6].widget.accept` | 1.20: $0.03 / \sqrt{0.52 \times 0.48 / 400} = 0.03/0.02498$. | correct | same basis as the row above for this screen or item |
| `items[6].widget.wrong[0]` | slip sd = 0.06 | correct | same basis as the row above for this screen or item |
| `items[6].widget.wrong[1]` | slip fifty = 2.0 | correct | same basis as the row above for this screen or item |
| `items[6].feedback.correct` | 1.20 standard errors: not enough on its own. | correct | same basis as the row above for this screen or item |
| `items[6].feedback.generic` | Not quite right. Divide the 0.03 edge by $\sqrt{b(1 - b)/n}$. | correct | same basis as the row above for this screen or item |
| `items[6].feedback.byKey.sd` | You divided by the standard deviation of one day, 0.5. Divide by the standard error over 400 d… | correct | same basis as the row above for this screen or item |
| `items[6].feedback.byKey.fifty` | You measured the edge against 50%. The base rate to beat is 52%. | correct | same basis as the row above for this screen or item |
| `items[6].explain.text` | The standard error is $\sqrt{0.2496/400} = 0.025$. So $t = 0.03/0.025 = 1.20$, well short of 2. | correct | same basis as the row above for this screen or item |
| `items[7].prose` | A model is long £1m on day 1 and short £1m on day 2. The index rises 1.0% on day 1 and falls 0… | correct | 10,000 + 4,000 - 1,000 - 2,000 = 11,000. |
| `items[7].question` | What is the two-day P&L after costs, in £? | correct | same basis as the row above for this screen or item |
| `items[7].widget.answer` | key = 11000 | correct | same basis as the row above for this screen or item |
| `items[7].widget.accept` | £11,000: £10,000 + £4,000 gross, less £1,000 to open and £2,000 to flip. | correct | same basis as the row above for this screen or item |
| `items[7].widget.wrong[0]` | slip gross = 14000 | correct | same basis as the row above for this screen or item |
| `items[7].widget.wrong[1]` | slip onecost = 12000 | correct | same basis as the row above for this screen or item |
| `items[7].feedback.correct` | £14,000 gross, £3,000 in costs. | correct | same basis as the row above for this screen or item |
| `items[7].feedback.generic` | Not quite right. Add the two days' gains, then subtract 10 bp for each unit traded. | correct | same basis as the row above for this screen or item |
| `items[7].feedback.byKey.gross` | That is before costs. Opening costs £1,000 and the flip trades 2 units, £2,000. | correct | same basis as the row above for this screen or item |
| `items[7].feedback.byKey.onecost` | You charged the flip as one unit. Long to short is 2 units of £1m. | correct | same basis as the row above for this screen or item |
| `items[7].explain.text` | Day 1 gains £10,000 and day 2's short gains £4,000. Opening trades 1 unit (£1,000) and the fli… | correct | same basis as the row above for this screen or item |

## homework-3.json

| JSON path | Claim | Verdict | Basis |
|---|---|---|---|
| `items[0].prose` | Build gradient boosting for squared error yourself, with a learning rate and a stopping rule c… | correct | Gradient boosting for squared error from the training mean with shrinkage, stage chosen on validation data (ESL algorithm 10.3); expected tuples reproduced natively (script code.native_solutions). |
| `items[0].question` | Complete `boost_with_stopping` so it returns the best number of rounds, from 0 to `max_rounds`… | correct | same basis as the row above for this screen or item |
| `items[0].widget.how` | Check runs 5 hidden tests, including a constant target and a learning rate too small to finish… | correct | same basis as the row above for this screen or item |
| `items[0].widget.solution` | solution code: return best, round(losses[best], 4) | correct | same basis as the row above for this screen or item |
| `items[0].widget.tests[0]` | 5 hidden tests, expected values | correct | same basis as the row above for this screen or item |
| `items[0].feedback.correct` | At ν = 1 the stumps stop early; at ν = 0.01 the best is the last round: not finished. | correct | same basis as the row above for this screen or item |
| `items[0].feedback.generic` | Some tests failed. Start at the training mean, add `lr` times each stump to both predictions, … | correct | same basis as the row above for this screen or item |
| `items[0].explain.text` | The validation MSE list starts with round 0, the training mean. Each stump is fitted to traini… | correct | same basis as the row above for this screen or item |
| `items[1].prose` | Package lesson 12's study as one function a reviewer can rerun. `make_study(seed, kind)` and `… | correct | Lesson 12's study as one function; expected tuples reproduced natively; t = (best - base)/sqrt(base(1 - base)/n). |
| `items[1].question` | Complete `full_study(seed, kind)` so it returns the three hit rates, the base rate and the $t$… | correct | same basis as the row above for this screen or item |
| `items[1].widget.how` | Check runs 3 hidden tests: the threshold, linear and no-signal datasets. Each fits 15 small mo… | correct | same basis as the row above for this screen or item |
| `items[1].widget.solution` | solution code: return tuple(round(v, 4) for v in hits + [base, t]) | correct | same basis as the row above for this screen or item |
| `items[1].widget.tests[0]` | 3 hidden tests, expected values | correct | same basis as the row above for this screen or item |
| `items[1].feedback.correct` | On `make_study(4)` the best model, the forest, has $t = 1.65$; on the linear data logistic is … | correct | same basis as the row above for this screen or item |
| `items[1].feedback.generic` | Some tests failed. Pool the five test blocks and take the base rate from the pooled labels. Us… | correct | same basis as the row above for this screen or item |
| `items[1].explain.text` | One function makes the study repeatable and its choices visible: the splits, the gap, the mode… | correct | same basis as the row above for this screen or item |
| `items[2].prose` | Put the steps of an honest tabular prediction study in order, from raw prices to the results t… | correct | Order of an honest study: features, fixed splits with a purge, fit inside folds, pool, score, report all models (Lopez de Prado 2018 ch. 7 and 11). |
| `items[2].question` | Put the steps in order. | correct | same basis as the row above for this screen or item |
| `items[2].widget.lines[0].text` | Build features from data known at each day's close, and label each row with the next day's dir… | correct | same basis as the row above for this screen or item |
| `items[2].widget.lines[1].text` | Fix the walk-forward splits, with a purge gap, before looking at any model's results | correct | same basis as the row above for this screen or item |
| `items[2].widget.lines[2].text` | In each fold, fit every candidate model on the training rows only, stopping boosting on a late… | correct | same basis as the row above for this screen or item |
| `items[2].widget.lines[3].text` | Pool the out-of-sample predictions across folds | correct | same basis as the row above for this screen or item |
| `items[2].widget.lines[4].text` | Score every model on the pooled days: hit rate against the base rate with its $t$, AUC, P&L af… | correct | same basis as the row above for this screen or item |
| `items[2].widget.lines[5].text` | Report every model tried, the per-fold results and the selection, then decide | correct | same basis as the row above for this screen or item |
| `items[2].widget.answer` | key = ["feat", "split", "fit", "pool", "score", "report"] | correct | same basis as the row above for this screen or item |
| `items[2].feedback.correct` | Every choice that could flatter the result is made before the results exist. | correct | same basis as the row above for this screen or item |
| `items[2].feedback.generic` | Not quite right. Ask what each step needs from the step before it. | correct | same basis as the row above for this screen or item |
| `items[2].feedback.byKey.split` | The splits must be fixed before any model is scored, or they can be chosen to flatter it. | correct | same basis as the row above for this screen or item |
| `items[2].explain.text` | Features come first because the splits are over rows. The splits are fixed before fitting so t… | correct | same basis as the row above for this screen or item |
| `items[3].prose` | A boosted direction model scores 58% on 120 test days. Assume a base rate of 50%. | correct | 0.08 / sqrt(0.25/120) = 1.753; slip 0.16. |
| `items[3].question` | What is its $t$ statistic, to 2 places? | correct | same basis as the row above for this screen or item |
| `items[3].widget.answer` | key = 1.75 | correct | same basis as the row above for this screen or item |
| `items[3].widget.accept` | 1.75: $0.08/\sqrt{0.25/120} = 0.08/0.0456$. | correct | same basis as the row above for this screen or item |
| `items[3].widget.wrong[0]` | slip sd = 0.16 | correct | same basis as the row above for this screen or item |
| `items[3].widget.wrong[1]` | slip n250 = 2.53 | correct | same basis as the row above for this screen or item |
| `items[3].feedback.correct` | 1.75: below 2, before counting any selection. | correct | same basis as the row above for this screen or item |
| `items[3].feedback.generic` | Not quite right. Divide 0.08 by $\sqrt{0.25/120}$. | correct | same basis as the row above for this screen or item |
| `items[3].feedback.byKey.sd` | You divided by one day's standard deviation, 0.5. Use the standard error over 120 days. | correct | same basis as the row above for this screen or item |
| `items[3].explain.text` | The standard error on 120 days is $\sqrt{0.25/120} = 0.0456$, so $t = 0.08/0.0456 = 1.75$. Wit… | correct | same basis as the row above for this screen or item |
| `items[4].prose` | A boosted default model starts from a constant log-odds $F_0$. It is the one that minimises lo… | correct | The constant minimising log loss has p equal to the base rate; F0 = ln(0.2/0.8) = -1.3863 (Friedman 2001 eq. for F0). |
| `items[4].question` | What is $F_0$, to 4 places? | correct | same basis as the row above for this screen or item |
| `items[4].widget.answer` | key = -1.3863 | correct | same basis as the row above for this screen or item |
| `items[4].widget.accept` | −1.3863: $\ln(0.2/0.8) = \ln 0.25$. | correct | same basis as the row above for this screen or item |
| `items[4].widget.wrong[0]` | slip p = 0.2 | correct | same basis as the row above for this screen or item |
| `items[4].widget.wrong[1]` | slip odds = 0.25 | correct | same basis as the row above for this screen or item |
| `items[4].widget.wrong[2]` | slip sign = 1.3863 | correct | same basis as the row above for this screen or item |
| `items[4].feedback.correct` | $F_0 = \ln 0.25 = -1.3863$, so every firm starts at $p = 0.2$. | correct | same basis as the row above for this screen or item |
| `items[4].feedback.generic` | Not quite right. The best constant probability is the base rate; convert it to log-odds. | correct | same basis as the row above for this screen or item |
| `items[4].feedback.byKey.p` | That is the probability. Boosting works on the log-odds scale. | correct | same basis as the row above for this screen or item |
| `items[4].feedback.byKey.odds` | That is the odds. Take its natural log. | correct | same basis as the row above for this screen or item |
| `items[4].feedback.byKey.sign` | ln(0.2/0.8) is the log of a number below 1, so it is negative. A positive 1.3863 is ln(0.8/0.2… | correct | same basis as the row above for this screen or item |
| `items[4].explain.text` | The slopes $p - y$ sum to 0 when $p$ equals the default rate, 0.2. Its log-odds is $\ln(0.2/0.… | correct | same basis as the row above for this screen or item |
| `items[5].prose` | On the lesson 11 credit data, forcing default risk to rise with leverage gave a test log loss … | correct | Figures from lesson 11 (script l11.monotone). |
| `items[5].question` | What do the three numbers show? | correct | same basis as the row above for this screen or item |
| `items[5].widget.options[0].text` | The data agree with 'risk rises with leverage', so that constraint is free. The reversed const… | correct | same basis as the row above for this screen or item |
| `items[5].widget.options[1].text` | Monotone constraints always improve a model | correct | same basis as the row above for this screen or item |
| `items[5].widget.options[1].why` | The wrong constraint scored 0.4570, worse than no model at all. | correct | same basis as the row above for this screen or item |
| `items[5].widget.options[2].text` | Constraints change nothing, since the first two are almost equal | correct | same basis as the row above for this screen or item |
| `items[5].widget.options[2].why` | The reversed constraint changed a lot. A constraint is free only when the data agree with it. | correct | same basis as the row above for this screen or item |
| `items[5].widget.options[3].text` | The free model is best, so constraints should be avoided | correct | same basis as the row above for this screen or item |
| `items[5].widget.options[3].why` | The constrained model scored slightly better, and it can be signed off by the committee. | correct | same basis as the row above for this screen or item |
| `items[5].feedback.correct` | A constraint costs what the data disagree with it. | correct | same basis as the row above for this screen or item |
| `items[5].feedback.generic` | Not quite right. Compare each number with the free model and with the base rate. | correct | same basis as the row above for this screen or item |
| `items[5].explain.text` | A constraint restricts the shapes the trees may draw. When the truth lies inside the restricti… | correct | same basis as the row above for this screen or item |
| `items[6].prose` | A grid of learning rate by depth had 16 cells. Each was stopped at its best number of trees on… | correct | The minimum of many validation scores is optimistically biased; quote a fresh test score (ESL 7.10.2; Cawley and Talbot 2010). |
| `items[6].question` | What should you quote as the model's expected error on new data? | correct | same basis as the row above for this screen or item |
| `items[6].widget.options[0].text` | Its MSE on a later test set that played no part in the choices | correct | same basis as the row above for this screen or item |
| `items[6].widget.options[1].text` | 11.54, its validation MSE | correct | same basis as the row above for this screen or item |
| `items[6].widget.options[1].why` | You quoted the winner's validation score. It was chosen from 16 cells and 200 stages on that s… | correct | same basis as the row above for this screen or item |
| `items[6].widget.options[2].text` | The mean of the 16 cells | correct | same basis as the row above for this screen or item |
| `items[6].widget.options[2].why` | That mixes in models you will not use. Score the chosen one on fresh data. | correct | same basis as the row above for this screen or item |
| `items[6].widget.options[3].text` | Its training MSE | correct | same basis as the row above for this screen or item |
| `items[6].widget.options[3].why` | Training error is the most flattering number of all. | correct | same basis as the row above for this screen or item |
| `items[6].feedback.correct` | Selection makes the winning validation score optimistic. | correct | same basis as the row above for this screen or item |
| `items[6].feedback.generic` | Not quite right. Ask which data the choice was made on. | correct | same basis as the row above for this screen or item |
| `items[6].explain.text` | Picking the best of many configurations on one validation set favours the one that fits its no… | correct | same basis as the row above for this screen or item |
| `items[7].prompt` | A colleague's note: "I boosted a direction model for the index on 1,500 days of 40 features. I… | correct | Random validation split on overlapping daily features leaks (script l11.daily_leak_mc); 0.08 / 0.0456 = 1.75; E[max of five N(0,1)] = 1.16; Bonferroni 5 x 0.040 = 0.20. |
| `items[7].model` | **The settings.** Learning rate 0.3 with depth-6 trees means large steps with deep trees. The … | correct | same basis as the row above for this screen or item |
| `items[7].rubric[0].text` | Says depth 6 with learning rate 0.3 overfits quickly, and proposes smaller trees and rate | correct | same basis as the row above for this screen or item |
| `items[7].rubric[1].text` | Explains why a random validation fraction leaks on daily data and proposes a later block with … | correct | same basis as the row above for this screen or item |
| `items[7].rubric[2].text` | Computes the standard error on 120 days (about 4.6 points) and $t \approx 1.75$ | correct | same basis as the row above for this screen or item |
| `items[7].rubric[3].text` | Notes the base rate should be the best constant on the test days, not assumed 50% | correct | same basis as the row above for this screen or item |
| `items[7].rubric[4].text` | Discounts for the best of five models and estimates what survives (near the base rate) | correct | same basis as the row above for this screen or item |
| `items[7].rubric[5].text` | Asks for walk-forward with purging, per-fold results and P&L after costs | correct | same basis as the row above for this screen or item |
| `items[7].rubric[6].text` | Writes three honest sentences: the result with its uncertainty, the flaw, and the next step | correct | same basis as the row above for this screen or item |

## problems-3.json

| JSON path | Claim | Verdict | Basis |
|---|---|---|---|
| `items[0].prose` | A desk forecasts how many minutes a limit order takes to fill from its distance from the mid. … | correct | Start 11; residuals -7, -6, -2, 5, 10; best split leaves 26.5; shrunken updates 10.5 and 10.05; SSE 178.375 (script problems-3.i0_split, key.problems-3.i0p0 to i0p4; ESL algorithm 10.3). |
| `items[0].parts[0].question` | Before any tree, the model forecasts one constant for every order: the one with the least squa… | correct | same basis as the row above for this screen or item |
| `items[0].parts[0].widget.answer` | key = 11 | correct | same basis as the row above for this screen or item |
| `items[0].parts[0].widget.wrong[0]` | slip median = 9 | correct | same basis as the row above for this screen or item |
| `items[0].parts[0].widget.wrong[1]` | slip zero = 0 | correct | same basis as the row above for this screen or item |
| `items[0].parts[0].widget.wrong[2]` | slip midrange = 12.5 | correct | same basis as the row above for this screen or item |
| `items[0].parts[0].feedback.correct` | The mean minimises squared error: $(4 + 5 + 9 + 16 + 21)/5 = 11$. | correct | same basis as the row above for this screen or item |
| `items[0].parts[0].feedback.generic` | Not quite right. The best constant under squared error is the mean of the five fill times. | correct | same basis as the row above for this screen or item |
| `items[0].parts[0].feedback.byKey.median` | 9 is the median. Squared error is smallest at the mean. | correct | same basis as the row above for this screen or item |
| `items[0].parts[0].feedback.byKey.zero` | Lesson 9's loop started from 0. Gradient boosting starts from the constant that fits best, the… | correct | same basis as the row above for this screen or item |
| `items[0].parts[0].feedback.byKey.midrange` | 12.5 is halfway between 4 and 21. Use all five times. | correct | same basis as the row above for this screen or item |
| `items[0].parts[0].explain.text` | The five times add to 55, so the mean is 11 minutes. Starting there, the first tree only has t… | correct | same basis as the row above for this screen or item |
| `items[0].parts[1].question` | The first stump is fitted to the residuals left by 11. Its best split is between 3 and 4 ticks… | correct | same basis as the row above for this screen or item |
| `items[0].parts[1].widget.answer` | key = -5 | correct | same basis as the row above for this screen or item |
| `items[0].parts[1].widget.wrong[0]` | slip times = 6 | correct | same basis as the row above for this screen or item |
| `items[0].parts[1].widget.wrong[1]` | slip sign = 5 | correct | same basis as the row above for this screen or item |
| `items[0].parts[1].widget.wrong[2]` | slip shrunk = -0.5 | correct | same basis as the row above for this screen or item |
| `items[0].parts[1].feedback.correct` | The residuals are $-7, -6, -2, 5, 10$. The left leaf holds $-7$, $-6$ and $-2$, so it outputs … | correct | same basis as the row above for this screen or item |
| `items[0].parts[1].feedback.generic` | Not quite right. Subtract 11 from each fill time, then average the residuals on the left of th… | correct | same basis as the row above for this screen or item |
| `items[0].parts[1].feedback.byKey.times` | 6 is the mean of the fill times 4, 5 and 9. The stump is fitted to residuals, each time minus … | correct | same basis as the row above for this screen or item |
| `items[0].parts[1].feedback.byKey.sign` | You took $\hat y - y$. The residual is the time minus the forecast, so quick fills are negativ… | correct | same basis as the row above for this screen or item |
| `items[0].parts[1].feedback.byKey.shrunk` | That is the stump's output already times $\nu$. The stump itself outputs the leaf mean, $-5$. | correct | same basis as the row above for this screen or item |
| `items[0].parts[1].explain.text` | Residuals $y - 11$ are $-7, -6, -2, 5, 10$. Splitting between 3 and 4 ticks leaves $-7, -6, -2… | correct | same basis as the row above for this screen or item |
| `items[0].parts[2].question` | Use the leaf value $-5$ from part 2. What does the model forecast for a 1-tick order after the… | correct | same basis as the row above for this screen or item |
| `items[0].parts[2].widget.answer` | key = 10.5 | correct | same basis as the row above for this screen or item |
| `items[0].parts[2].widget.wrong[0]` | slip full-step = 6 | correct | same basis as the row above for this screen or item |
| `items[0].parts[2].widget.wrong[1]` | slip sign = 11.5 | correct | same basis as the row above for this screen or item |
| `items[0].parts[2].widget.wrong[2]` | slip from-zero = -0.5 | correct | same basis as the row above for this screen or item |
| `items[0].parts[2].feedback.correct` | $11 + 0.1 \times (-5) = 10.5$ minutes. | correct | same basis as the row above for this screen or item |
| `items[0].parts[2].feedback.generic` | Not quite right. Add $\nu$ times the stump's output to the starting constant. | correct | same basis as the row above for this screen or item |
| `items[0].parts[2].feedback.byKey.full-step` | You added the whole stump. With $\nu = 0.1$ only a tenth of $-5$ is added. | correct | same basis as the row above for this screen or item |
| `items[0].parts[2].feedback.byKey.sign` | You subtracted the stump. The update adds $\nu$ times its output, and the output is $-5$. | correct | same basis as the row above for this screen or item |
| `items[0].parts[2].feedback.byKey.from-zero` | You left out the starting constant. The forecast is $11 + 0.1 \times (-5)$. | correct | same basis as the row above for this screen or item |
| `items[0].parts[2].explain.text` | The update is $F_1 = F_0 + \nu \hat f_1$. For 1 to 3 ticks that is $11 - 0.5 = 10.5$; for 4 or… | correct | same basis as the row above for this screen or item |
| `items[0].parts[3].question` | After the first stump, 1 to 3 ticks get 10.5 and 4 or 5 ticks get 11.75. What is the sum of sq… | correct | same basis as the row above for this screen or item |
| `items[0].parts[3].widget.answer` | key = 178.375 | correct | same basis as the row above for this screen or item |
| `items[0].parts[3].widget.wrong[0]` | slip full-step = 26.5 | correct | same basis as the row above for this screen or item |
| `items[0].parts[3].widget.wrong[1]` | slip before = 214 | correct | same basis as the row above for this screen or item |
| `items[0].parts[3].widget.wrong[2]` | slip mean = 35.675 | correct | same basis as the row above for this screen or item |
| `items[0].parts[3].feedback.correct` | Residuals $-6.5, -5.5, -1.5, 4.25, 9.25$ square to $42.25 + 30.25 + 2.25 + 18.0625 + 85.5625 =… | correct | same basis as the row above for this screen or item |
| `items[0].parts[3].feedback.generic` | Not quite right. Subtract each order's forecast from its time, square, and add the five. | correct | same basis as the row above for this screen or item |
| `items[0].parts[3].feedback.byKey.full-step` | 26.5 is what a full step, $\nu = 1$, would leave. A tenth of a step leaves far more. | correct | same basis as the row above for this screen or item |
| `items[0].parts[3].feedback.byKey.before` | 214 is the sum before the stump, around the mean 11. The stump has removed some of it. | correct | same basis as the row above for this screen or item |
| `items[0].parts[3].feedback.byKey.mean` | You divided by 5. The question asks for the sum. | correct | same basis as the row above for this screen or item |
| `items[0].parts[3].explain.text` | The sum fell from 214 to 178.375, not to the 26.5 a full step would give. A small step leaves … | correct | same basis as the row above for this screen or item |
| `items[0].parts[4].question` | The second stump splits the new residuals in the same place. Start from the forecasts 10.5 and… | correct | same basis as the row above for this screen or item |
| `items[0].parts[4].widget.answer` | key = 10.05 | correct | same basis as the row above for this screen or item |
| `items[0].parts[4].widget.wrong[0]` | slip same-step = 10 | correct | same basis as the row above for this screen or item |
| `items[0].parts[4].widget.wrong[1]` | slip full-step = 6 | correct | same basis as the row above for this screen or item |
| `items[0].parts[4].widget.wrong[2]` | slip unchanged = 10.5 | correct | same basis as the row above for this screen or item |
| `items[0].parts[4].feedback.correct` | The left residuals $-6.5$, $-5.5$ and $-1.5$ average $-4.5$, so the forecast becomes $10.5 + 0… | correct | same basis as the row above for this screen or item |
| `items[0].parts[4].feedback.generic` | Not quite right. Average the new left residuals, take a tenth of it, and add it to 10.5. | correct | same basis as the row above for this screen or item |
| `items[0].parts[4].feedback.byKey.same-step` | You reused the first stump's $-5$. The second stump is fitted to the new residuals, whose left… | correct | same basis as the row above for this screen or item |
| `items[0].parts[4].feedback.byKey.full-step` | You added the whole stump, $10.5 - 4.5$. With $\nu = 0.1$ add a tenth of it. | correct | same basis as the row above for this screen or item |
| `items[0].parts[4].feedback.byKey.unchanged` | The second stump moves the forecast again: each round fits what is still left. | correct | same basis as the row above for this screen or item |
| `items[0].parts[4].explain.text` | The new left leaf is $-4.5$, smaller than the first $-5$ because a tenth of the gap was closed… | correct | same basis as the row above for this screen or item |
| `items[1].prose` | A boosted classifier predicts which of 8 callable bonds the issuer calls within a year; 2 of t… | correct | F0 = ln(1/3); target 0.75; Newton leaf value sum(y - p)/sum p(1 - p) = 1.25/0.5625 (Friedman 2001 eq. 23); F1 = -0.8764; p = 0.2939 (script key.problems-3.i1p0 to i1p4). |
| `items[1].parts[0].question` | What is the starting log-odds $F_0$? Give your answer to 4 decimal places. | correct | same basis as the row above for this screen or item |
| `items[1].parts[0].widget.answer` | key = -1.0986 | correct | same basis as the row above for this screen or item |
| `items[1].parts[0].widget.wrong[0]` | slip rate = 0.25 | correct | same basis as the row above for this screen or item |
| `items[1].parts[0].widget.wrong[1]` | slip sign = 1.0986 | correct | same basis as the row above for this screen or item |
| `items[1].parts[0].widget.wrong[2]` | slip odds = 0.3333 | correct | same basis as the row above for this screen or item |
| `items[1].parts[0].feedback.correct` | The base rate is $\tfrac{2}{8} = 0.25$, so $F_0 = \ln\tfrac{0.25}{0.75} = \ln\tfrac{1}{3} = -1… | correct | same basis as the row above for this screen or item |
| `items[1].parts[0].feedback.generic` | Not quite right. Take the base rate, turn it into odds, then take the natural log. | correct | same basis as the row above for this screen or item |
| `items[1].parts[0].feedback.byKey.rate` | 0.25 is the base rate itself. $F_0$ is its log-odds, $\ln\tfrac{0.25}{0.75}$. | correct | same basis as the row above for this screen or item |
| `items[1].parts[0].feedback.byKey.sign` | $\ln 3$ is the log of the odds turned upside down. Odds of $\tfrac{1}{3}$ give a negative log. | correct | same basis as the row above for this screen or item |
| `items[1].parts[0].feedback.byKey.odds` | $\tfrac{1}{3}$ is the odds. Take its natural log. | correct | same basis as the row above for this screen or item |
| `items[1].parts[0].explain.text` | The constant with the least log loss has $p$ equal to the base rate, 0.25. Its odds are $\tfra… | correct | same basis as the row above for this screen or item |
| `items[1].parts[1].question` | At $F_0$ every bond has $p = 0.25$. What is the next tree's target, the negative gradient, for… | correct | same basis as the row above for this screen or item |
| `items[1].parts[1].widget.answer` | key = 0.75 | correct | same basis as the row above for this screen or item |
| `items[1].parts[1].widget.wrong[0]` | slip slope = -0.75 | correct | same basis as the row above for this screen or item |
| `items[1].parts[1].widget.wrong[1]` | slip p = 0.25 | correct | same basis as the row above for this screen or item |
| `items[1].parts[1].widget.wrong[2]` | slip log-odds = 2.0986 | correct | same basis as the row above for this screen or item |
| `items[1].parts[1].feedback.correct` | Minus the slope of the log loss is $y - p = 1 - 0.25 = 0.75$. | correct | same basis as the row above for this screen or item |
| `items[1].parts[1].feedback.generic` | Not quite right. Under log loss the target is $y - p$. | correct | same basis as the row above for this screen or item |
| `items[1].parts[1].feedback.byKey.slope` | $-0.75$ is the slope $p - y$. The tree fits minus the slope. | correct | same basis as the row above for this screen or item |
| `items[1].parts[1].feedback.byKey.p` | 0.25 is $p$ itself. The target is the gap $y - p$, and a called bond has $y = 1$. | correct | same basis as the row above for this screen or item |
| `items[1].parts[1].feedback.byKey.log-odds` | You subtracted on the log-odds scale, $1 - F_0$. The gradient is $y - p$, in probability units. | correct | same basis as the row above for this screen or item |
| `items[1].parts[1].explain.text` | The slope of $\ln(1 + e^{-F})$ in $F$ is $p - 1$ for a called bond. The tree is fitted to minu… | correct | same basis as the row above for this screen or item |
| `items[1].parts[2].question` | The first tree is a stump. One leaf holds 3 bonds, 2 called and 1 not, all at $p = 0.25$. Its … | correct | same basis as the row above for this screen or item |
| `items[1].parts[2].widget.answer` | key = 2.2222 | correct | same basis as the row above for this screen or item |
| `items[1].parts[2].widget.wrong[0]` | slip mean-residual = 0.4167 | correct | same basis as the row above for this screen or item |
| `items[1].parts[2].widget.wrong[1]` | slip sum = 1.25 | correct | same basis as the row above for this screen or item |
| `items[1].parts[2].widget.wrong[2]` | slip one-weight = 6.6667 | correct | same basis as the row above for this screen or item |
| `items[1].parts[2].feedback.correct` | Top: $0.75 + 0.75 - 0.25 = 1.25$. Bottom: $3 \times 0.25 \times 0.75 = 0.5625$. The step is $1… | correct | same basis as the row above for this screen or item |
| `items[1].parts[2].feedback.generic` | Not quite right. Add the three targets $y - p$, then divide by the sum of $p(1 - p)$ over the … | correct | same basis as the row above for this screen or item |
| `items[1].parts[2].feedback.byKey.mean-residual` | 0.4167 is the mean target, the leaf value for squared error. For log loss divide by $\sum p(1 … | correct | same basis as the row above for this screen or item |
| `items[1].parts[2].feedback.byKey.sum` | 1.25 is the top alone. Divide by $\sum p(1 - p) = 0.5625$. | correct | same basis as the row above for this screen or item |
| `items[1].parts[2].feedback.byKey.one-weight` | You divided by one bond's $p(1 - p)$, 0.1875. The bottom sums over all three bonds. | correct | same basis as the row above for this screen or item |
| `items[1].parts[2].explain.text` | The leaf's targets are 0.75, 0.75 and $-0.25$, adding to 1.25. Each bond has $p(1 - p) = 0.187… | correct | same basis as the row above for this screen or item |
| `items[1].parts[3].question` | Using $F_0 = -1.0986$ and the leaf value 2.2222, what is the log-odds of those 3 bonds after t… | correct | same basis as the row above for this screen or item |
| `items[1].parts[3].widget.answer` | key = -0.8764 | correct | same basis as the row above for this screen or item |
| `items[1].parts[3].widget.wrong[0]` | slip full-step = 1.1236 | correct | same basis as the row above for this screen or item |
| `items[1].parts[3].widget.wrong[1]` | slip carried = -1.0569 | correct | same basis as the row above for this screen or item |
| `items[1].parts[3].widget.wrong[2]` | slip sign = -1.3208 | correct | same basis as the row above for this screen or item |
| `items[1].parts[3].widget.wrong[3]` | slip abs = 0.8764 | correct | same basis as the row above for this screen or item |
| `items[1].parts[3].feedback.correct` | $F_1 = -1.0986 + 0.1 \times 2.2222 = -0.8764$. | correct | same basis as the row above for this screen or item |
| `items[1].parts[3].feedback.generic` | Not quite right. Add $\nu$ times the leaf value to $F_0$. | correct | same basis as the row above for this screen or item |
| `items[1].parts[3].feedback.byKey.full-step` | You added the whole leaf value. With $\nu = 0.1$ add a tenth of it. | correct | same basis as the row above for this screen or item |
| `items[1].parts[3].feedback.byKey.carried` | You used the mean target 0.4167 as the leaf value. The Newton step is 2.2222. | correct | same basis as the row above for this screen or item |
| `items[1].parts[3].feedback.byKey.sign` | You subtracted the step. The leaf holds mostly called bonds, so their log-odds rise. | correct | same basis as the row above for this screen or item |
| `items[1].parts[3].feedback.byKey.abs` | The log-odds is still negative: after one small step these bonds are still more likely not cal… | correct | same basis as the row above for this screen or item |
| `items[1].parts[3].explain.text` | $F_1 = F_0 + \nu \times 2.2222 = -1.0986 + 0.2222 = -0.8764$. The shrunken step keeps the bond… | correct | same basis as the row above for this screen or item |
| `items[1].parts[4].question` | Using $F_1 = -0.8764$ from part 4, what probability of a call does the model now give those 3 … | correct | same basis as the row above for this screen or item |
| `items[1].parts[4].widget.answer` | key = 0.2939 | correct | same basis as the row above for this screen or item |
| `items[1].parts[4].widget.wrong[0]` | slip sign = 0.7061 | correct | same basis as the row above for this screen or item |
| `items[1].parts[4].widget.wrong[1]` | slip added-p = 0.4722 | correct | same basis as the row above for this screen or item |
| `items[1].parts[4].widget.wrong[2]` | slip carried = 0.7547 | correct | same basis as the row above for this screen or item |
| `items[1].parts[4].feedback.correct` | $p = 1/(1 + e^{0.8764}) = 1/3.4022 = 0.2939$. | correct | same basis as the row above for this screen or item |
| `items[1].parts[4].feedback.generic` | Not quite right. Apply $p = 1/(1 + e^{-F})$ with $F = -0.8764$. | correct | same basis as the row above for this screen or item |
| `items[1].parts[4].feedback.byKey.sign` | You used $e^{-0.8764}$. With $F = -0.8764$, $e^{-F} = e^{0.8764}$. | correct | same basis as the row above for this screen or item |
| `items[1].parts[4].feedback.byKey.added-p` | You added the leaf value to the probability, $0.25 + 0.2222$. Trees add on the log-odds scale. | correct | same basis as the row above for this screen or item |
| `items[1].parts[4].feedback.byKey.carried` | You used the full-step log-odds 1.1236. With $\nu = 0.1$ the log-odds is $-0.8764$. | correct | same basis as the row above for this screen or item |
| `items[1].parts[4].explain.text` | $e^{0.8764} = 2.4022$, so $p = 1/3.4022 = 0.2939$. The leaf of 2 called and 1 not moved from 0… | correct | same basis as the row above for this screen or item |
| `items[2].prose` | A desk studies 700 days of a commodity future, forecasting tomorrow's direction from today's f… | correct | TimeSeriesSplit with gap 2: training ends at 457 (sklearn, script key.problems-3.i2p0); t = 0.05/0.0322 = 1.55; expected P&L (2h - 1) x 16,000 = 2,400; costs 2,800/4 = 700; at 0.525 net 100. |
| `items[2].parts[0].question` | The first test block is rows 460 to 519. Which row is the last one fold 1 may train on? | correct | same basis as the row above for this screen or item |
| `items[2].parts[0].widget.answer` | key = 457 | correct | same basis as the row above for this screen or item |
| `items[2].parts[0].widget.wrong[0]` | slip no-gap = 459 | correct | same basis as the row above for this screen or item |
| `items[2].parts[0].widget.wrong[1]` | slip gap-one = 458 | correct | same basis as the row above for this screen or item |
| `items[2].parts[0].widget.wrong[2]` | slip test-row = 460 | correct | same basis as the row above for this screen or item |
| `items[2].parts[0].feedback.correct` | Rows 458 and 459 fall in the gap and are dropped. The last row left for training is $460 - 2 -… | correct | same basis as the row above for this screen or item |
| `items[2].parts[0].feedback.generic` | Not quite right. Count back from row 460: two rows are dropped before training can end. | correct | same basis as the row above for this screen or item |
| `items[2].parts[0].feedback.byKey.no-gap` | 459 would train on the row next to the test block. `gap=2` leaves out 458 and 459. | correct | same basis as the row above for this screen or item |
| `items[2].parts[0].feedback.byKey.gap-one` | You dropped one row. `gap=2` drops two: 458 and 459. | correct | same basis as the row above for this screen or item |
| `items[2].parts[0].feedback.byKey.test-row` | 460 opens the test block, so it is scored, not trained on. | correct | same basis as the row above for this screen or item |
| `items[2].parts[0].explain.text` | The gap sits between the last training row and the first test row. Two rows, 458 and 459, fall… | correct | same basis as the row above for this screen or item |
| `items[2].parts[1].question` | The boosted model is right on 138 of the 240 test days. The base rate is always calling up. Us… | correct | same basis as the row above for this screen or item |
| `items[2].parts[1].widget.answer` | key = 1.55 | correct | same basis as the row above for this screen or item |
| `items[2].parts[1].widget.wrong[0]` | slip fifty = 2.325 | correct | same basis as the row above for this screen or item |
| `items[2].parts[1].widget.wrong[1]` | slip one-day = 0.1 | correct | same basis as the row above for this screen or item |
| `items[2].parts[1].widget.wrong[2]` | slip hit-se = 1.57 | correct | same basis as the row above for this screen or item |
| `items[2].parts[1].feedback.correct` | Hit rate $0.575$, base rate $0.525$. The standard error is $\sqrt{0.525 \times 0.475/240} = 0.… | correct | same basis as the row above for this screen or item |
| `items[2].parts[1].feedback.generic` | Not quite right. Subtract the base rate from the hit rate, then divide by $\sqrt{b(1 - b)/n}$. | correct | same basis as the row above for this screen or item |
| `items[2].parts[1].feedback.byKey.fifty` | That sets 0.575 against a coin's 0.5. Always-up already scores 0.525 on these days, so the edg… | correct | same basis as the row above for this screen or item |
| `items[2].parts[1].feedback.byKey.one-day` | 0.10 is the edge over one day's spread of about 0.5. A hit rate over 240 days is far steadier:… | correct | same basis as the row above for this screen or item |
| `items[2].parts[1].feedback.byKey.hit-se` | You built the standard error from the hit rate, 0.575. Use the base rate, 0.525. | correct | same basis as the row above for this screen or item |
| `items[2].parts[1].explain.text` | $\tfrac{138}{240} = 0.575$ and $\tfrac{126}{240} = 0.525$. The edge of 0.05 is $0.05/0.0322 = … | correct | same basis as the row above for this screen or item |
| `items[2].parts[2].question` | Use the hit rate 0.575 from part 2. The desk is long £2m when the model calls up and short £2m… | correct | same basis as the row above for this screen or item |
| `items[2].parts[2].widget.answer` | key = 2400 | correct | same basis as the row above for this screen or item |
| `items[2].parts[2].widget.wrong[0]` | slip edge-only = 800 | correct | same basis as the row above for this screen or item |
| `items[2].parts[2].widget.wrong[1]` | slip half = 1200 | correct | same basis as the row above for this screen or item |
| `items[2].parts[2].widget.wrong[2]` | slip hit-only = 9200 | correct | same basis as the row above for this screen or item |
| `items[2].parts[2].feedback.correct` | A right call earns £16,000 and a wrong one loses £16,000. Right calls are 0.575 of days: $(0.5… | correct | same basis as the row above for this screen or item |
| `items[2].parts[2].feedback.generic` | Not quite right. Find the gain on a right day, then weight right and wrong days by 0.575 and 0… | correct | same basis as the row above for this screen or item |
| `items[2].parts[2].feedback.byKey.edge-only` | You multiplied by 0.05, the edge over always-up. The position wins on 0.575 of days and loses … | correct | same basis as the row above for this screen or item |
| `items[2].parts[2].feedback.byKey.half` | You used the edge over a coin, 0.075, once. Wins and losses differ by twice that, 0.15. | correct | same basis as the row above for this screen or item |
| `items[2].parts[2].feedback.byKey.hit-only` | £9,200 counts the winning days only. The 0.425 of days called wrongly lose £16,000 each. | correct | same basis as the row above for this screen or item |
| `items[2].parts[2].explain.text` | 0.8% of £2m is £16,000, earned on a right call and lost on a wrong one. So the desk expects $0… | correct | same basis as the row above for this screen or item |
| `items[2].parts[3].question` | Use £2,400 a day from part 3. The model flips between long and short on 1 day in 4. A flip tra… | correct | same basis as the row above for this screen or item |
| `items[2].parts[3].widget.answer` | key = 1700 | correct | same basis as the row above for this screen or item |
| `items[2].parts[3].widget.wrong[0]` | slip gross = 2400 | correct | same basis as the row above for this screen or item |
| `items[2].parts[3].widget.wrong[1]` | slip flip-one = 2050 | correct | same basis as the row above for this screen or item |
| `items[2].parts[3].widget.wrong[2]` | slip every-day = -400 | correct | same basis as the row above for this screen or item |
| `items[2].parts[3].feedback.correct` | A flip costs $2 \times £1{,}400 = £2{,}800$ and comes on a quarter of days, £700 a day on aver… | correct | same basis as the row above for this screen or item |
| `items[2].parts[3].feedback.generic` | Not quite right. Find the cost of one flip, take a quarter of it, and subtract from £2,400. | correct | same basis as the row above for this screen or item |
| `items[2].parts[3].feedback.byKey.gross` | £2,400 is before costs. A quarter of days pay £2,800 for a flip. | correct | same basis as the row above for this screen or item |
| `items[2].parts[3].feedback.byKey.flip-one` | You charged £1,400 for a flip. Closing the long and opening the short each trade £2m, so a fli… | correct | same basis as the row above for this screen or item |
| `items[2].parts[3].feedback.byKey.every-day` | You charged a flip every day, which would lose £400. The model flips on 1 day in 4. | correct | same basis as the row above for this screen or item |
| `items[2].parts[3].explain.text` | 7 bp of £2m is £1,400 a unit, and a flip trades 2 units. A quarter of days pay that £2,800, so… | correct | same basis as the row above for this screen or item |
| `items[2].parts[4].question` | Use $t = 1.55$ from part 2 and £1,700 a day from part 4. What should the desk report? | correct | same basis as the row above for this screen or item |
| `items[2].parts[4].widget.options[0].text` | The edge is not yet shown: at the base rate's 0.525 the same book nets £100 a day | correct | same basis as the row above for this screen or item |
| `items[2].parts[4].widget.options[1].text` | Trade it: 240 days at £1,700 is £408,000 | correct | same basis as the row above for this screen or item |
| `items[2].parts[4].widget.options[1].why` | £1,700 takes the hit rate 0.575 as exact. With $t = 1.55$ it may be only 0.525, which nets £10… | correct | same basis as the row above for this screen or item |
| `items[2].parts[4].widget.options[2].text` | Drop it: costs take the whole edge | correct | same basis as the row above for this screen or item |
| `items[2].parts[4].widget.options[2].why` | Costs take £700 of £2,400. The doubt is the hit rate, only 1.55 standard errors above the base… | correct | same basis as the row above for this screen or item |
| `items[2].parts[4].widget.options[3].text` | It is proven: 0.575 is well above a coin's 0.5 | correct | same basis as the row above for this screen or item |
| `items[2].parts[4].widget.options[3].why` | The bar is always calling up, 0.525, not a coin. Against it $t$ is 1.55, below 2. | correct | same basis as the row above for this screen or item |
| `items[2].parts[4].feedback.correct` | The P&L is only as sure as the hit rate, and 1.55 standard errors is not enough. | correct | same basis as the row above for this screen or item |
| `items[2].parts[4].feedback.generic` | Not quite right. Ask what the book earns if the true hit rate is only 0.525. | correct | same basis as the row above for this screen or item |
| `items[2].parts[4].explain.text` | At 0.525 the book grosses $0.05 \times £16{,}000 = £800$ and nets £100 after £700 of costs. Th… | correct | same basis as the row above for this screen or item |
| `items[3].prose` | A desk forecasts a stock's return over the week after earnings, in bp, from two flags: the sur… | correct | Cell means 14, -10, 2, 2: start 2; surprise stump +6 and -6; MSE 36; every further stump averages the residuals to 0, so depth 2 is needed (ESL 10.11; script key.problems-3.i3p0 to i3p3, problems-3.i3p4). |
| `items[3].parts[0].question` | Gradient boosting on squared error starts every week at one constant. What is it, in bp? | correct | same basis as the row above for this screen or item |
| `items[3].parts[0].widget.answer` | key = 2 | correct | same basis as the row above for this screen or item |
| `items[3].parts[0].widget.wrong[0]` | slip zero = 0 | correct | same basis as the row above for this screen or item |
| `items[3].parts[0].widget.wrong[1]` | slip positive-only = 8 | correct | same basis as the row above for this screen or item |
| `items[3].parts[0].widget.wrong[2]` | slip no-sign = 7 | correct | same basis as the row above for this screen or item |
| `items[3].parts[0].feedback.correct` | The cells hold equal weeks, so the mean is $(14 - 10 + 2 + 2)/4 = 2$ bp. | correct | same basis as the row above for this screen or item |
| `items[3].parts[0].feedback.generic` | Not quite right. Average the four cells, which hold the same number of weeks. | correct | same basis as the row above for this screen or item |
| `items[3].parts[0].feedback.byKey.zero` | Gradient boosting starts at the mean, not at 0. | correct | same basis as the row above for this screen or item |
| `items[3].parts[0].feedback.byKey.positive-only` | 8 is the mean of the positive cells. Average all four. | correct | same basis as the row above for this screen or item |
| `items[3].parts[0].feedback.byKey.no-sign` | You read $-10$ as 10. The small negative cell loses: $(14 - 10 + 2 + 2)/4 = 2$. | correct | same basis as the row above for this screen or item |
| `items[3].parts[0].explain.text` | With equal weeks per cell the mean is the plain average of the four cell means: $\tfrac{8}{4} … | correct | same basis as the row above for this screen or item |
| `items[3].parts[1].question` | The first stump is fitted to the residuals left by 2. A split on size gains nothing, so it spl… | correct | same basis as the row above for this screen or item |
| `items[3].parts[1].widget.answer` | key = 6 | correct | same basis as the row above for this screen or item |
| `items[3].parts[1].widget.wrong[0]` | slip mean-not-residual = 8 | correct | same basis as the row above for this screen or item |
| `items[3].parts[1].widget.wrong[1]` | slip small-only = 12 | correct | same basis as the row above for this screen or item |
| `items[3].parts[1].widget.wrong[2]` | slip sign = -6 | correct | same basis as the row above for this screen or item |
| `items[3].parts[1].feedback.correct` | The positive cells' residuals are $14 - 2 = 12$ and $2 - 2 = 0$, so the leaf outputs 6. | correct | same basis as the row above for this screen or item |
| `items[3].parts[1].feedback.generic` | Not quite right. Subtract 2 from each positive cell, then average the two residuals. | correct | same basis as the row above for this screen or item |
| `items[3].parts[1].feedback.byKey.mean-not-residual` | 8 is the positive cells' mean return. The stump fits residuals, so subtract the 2 first. | correct | same basis as the row above for this screen or item |
| `items[3].parts[1].feedback.byKey.small-only` | 12 is the small companies' residual only. The leaf averages small and large. | correct | same basis as the row above for this screen or item |
| `items[3].parts[1].feedback.byKey.sign` | $-6$ is the negative-surprise leaf. Positive surprises get $+6$. | correct | same basis as the row above for this screen or item |
| `items[3].parts[1].explain.text` | Small and large companies both average 2, so a size split leaves every residual where it was. … | correct | same basis as the row above for this screen or item |
| `items[3].parts[2].question` | Take the start 2 and the leaf values $+6$ and $-6$, with a full step. What does the model fore… | correct | same basis as the row above for this screen or item |
| `items[3].parts[2].widget.answer` | key = 8 | correct | same basis as the row above for this screen or item |
| `items[3].parts[2].widget.wrong[0]` | slip truth = 14 | correct | same basis as the row above for this screen or item |
| `items[3].parts[2].widget.wrong[1]` | slip leaf-only = 6 | correct | same basis as the row above for this screen or item |
| `items[3].parts[2].widget.wrong[2]` | slip carried = 10 | correct | same basis as the row above for this screen or item |
| `items[3].parts[2].feedback.correct` | $2 + 6 = 8$ bp, the same for small and large companies. | correct | same basis as the row above for this screen or item |
| `items[3].parts[2].feedback.generic` | Not quite right. Add the leaf's output to the starting constant. | correct | same basis as the row above for this screen or item |
| `items[3].parts[2].feedback.byKey.truth` | 14 is the cell's real average. A stump on the surprise gives small and large companies the sam… | correct | same basis as the row above for this screen or item |
| `items[3].parts[2].feedback.byKey.leaf-only` | 6 is the stump alone. The model is the start plus the stump. | correct | same basis as the row above for this screen or item |
| `items[3].parts[2].feedback.byKey.carried` | You added the 8 from the positive cells' mean. The stump's leaf is $+6$, fitted to residuals. | correct | same basis as the row above for this screen or item |
| `items[3].parts[2].explain.text` | After one stump the model is $2 + 6 = 8$ for every positive surprise and $2 - 6 = -4$ for ever… | correct | same basis as the row above for this screen or item |
| `items[3].parts[3].question` | Take the forecasts 8 and $-4$. What mean squared error per week is left over the four equal ce… | correct | same basis as the row above for this screen or item |
| `items[3].parts[3].widget.answer` | key = 36 | correct | same basis as the row above for this screen or item |
| `items[3].parts[3].widget.wrong[0]` | slip unsquared = 6 | correct | same basis as the row above for this screen or item |
| `items[3].parts[3].widget.wrong[1]` | slip sum = 144 | correct | same basis as the row above for this screen or item |
| `items[3].parts[3].widget.wrong[2]` | slip before = 72 | correct | same basis as the row above for this screen or item |
| `items[3].parts[3].feedback.correct` | The residuals are $14 - 8 = 6$, $-10 + 4 = -6$, $2 - 8 = -6$ and $2 + 4 = 6$, so each squares … | correct | same basis as the row above for this screen or item |
| `items[3].parts[3].feedback.generic` | Not quite right. Subtract each cell's forecast from its return, square, and average over the f… | correct | same basis as the row above for this screen or item |
| `items[3].parts[3].feedback.byKey.unsquared` | 6 is the size of each residual. Square it. | correct | same basis as the row above for this screen or item |
| `items[3].parts[3].feedback.byKey.sum` | 144 is the sum over the four cells. With equal weeks per cell, the mean per week is a quarter … | correct | same basis as the row above for this screen or item |
| `items[3].parts[3].feedback.byKey.before` | 72 is the mean before the first stump, around 2. The stump halved it. | correct | same basis as the row above for this screen or item |
| `items[3].parts[3].explain.text` | Every cell is off by 6 bp: the small companies by $+6$ and $-6$, the large by $-6$ and $+6$. S… | correct | same basis as the row above for this screen or item |
| `items[3].parts[4].question` | The residuals are $+6$ small positive, $-6$ small negative, $-6$ large positive and $+6$ large… | correct | same basis as the row above for this screen or item |
| `items[3].parts[4].widget.options[0].text` | Depth-2 trees: size, then surprise | correct | same basis as the row above for this screen or item |
| `items[3].parts[4].widget.options[1].text` | A next stump, splitting on size | correct | same basis as the row above for this screen or item |
| `items[3].parts[4].widget.options[1].why` | Each size has residuals $+6$ and $-6$, which average to 0. Both leaves would be 0. | correct | same basis as the row above for this screen or item |
| `items[3].parts[4].widget.options[2].text` | Many more stumps with a small $\nu$ | correct | same basis as the row above for this screen or item |
| `items[3].parts[4].widget.options[2].why` | Every stump on either flag averages these residuals to 0. More of them add nothing. | correct | same basis as the row above for this screen or item |
| `items[3].parts[4].widget.options[3].text` | A smaller learning rate from the start | correct | same basis as the row above for this screen or item |
| `items[3].parts[4].widget.options[3].why` | $\nu$ sets the speed. A sum of stumps still adds a surprise effect and a size effect, never th… | correct | same basis as the row above for this screen or item |
| `items[3].parts[4].feedback.correct` | The drift is an interaction: surprise matters only for small companies. Depth 2 is the least t… | correct | same basis as the row above for this screen or item |
| `items[3].parts[4].feedback.generic` | Not quite right. Average the residuals on each side of every possible stump. | correct | same basis as the row above for this screen or item |
| `items[3].parts[4].explain.text` | A stump on size gives each side $+6$ and $-6$, mean 0, and so does a stump on the surprise. St… | correct | same basis as the row above for this screen or item |
