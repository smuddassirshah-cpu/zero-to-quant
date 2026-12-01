# Claim ledger: regression L1 to L3, round 4 (blind)

One row per string, key, slip value and canvas of the 22 files (lessons l1 to l12, fluency for l2, review, homework and problem sets 1 to 3). Read at commit 9e29f82 before any earlier review, audit, ledger or report was opened.
Verdicts: `correct`, `wrong`, `imprecise`, `misleading`, `unverified`. "Script" is `docs/reports/regression-L1-3-concepts-r4.py`: part A scans every printed equation and interval, part B refits the item's own data, part C is Monte Carlo, part D runs the code widgets and wrong programs.

Sources (a row's basis "source S-x" names one of these):

- S-l1: Wooldridge, Introductory Econometrics, 2.2 (deriving OLS); Freedman, Pisani and Purves, Statistics, ch. 12; LAD: Koenker, Quantile Regression, ch. 1.
- S-l2: Wooldridge 2.2 (slope = sample covariance over sample variance, eq. 2.19); Freedman, Pisani and Purves ch. 10 (two regression lines); Hull, Options, Futures and Other Derivatives, 3.4 (minimum variance hedge ratio).
- S-fluency-l2: Wooldridge 2.2; b = S_xy/S_xx = r s_y/s_x, a = ybar - b xbar, each instance re-derived from its template.
- S-l3: Wooldridge 2.3 (SST = SSE + SSR, R squared; note his naming is swapped, as the lesson says); Strang, Introduction to Linear Algebra, 4.2 (Pythagoras for the projection).
- S-l4: Weisberg, Applied Linear Regression, ch. 9 (residual plots, leverage); Wooldridge 2.3 (algebraic properties of residuals).
- S-review-1: Wooldridge 2.2 to 2.3; Weisberg ch. 9.
- S-homework-1: Wooldridge 2.2 to 2.3 and 2.6 (regression through the origin); Weisberg ch. 9; completing-the-square proof of the minimum checked line by line.
- S-problems-1: Wooldridge 2.2 to 2.3; every part recomputed from the stem; Highway Code rule 126 for the stopping distances.
- S-l5: Wooldridge 2.5 (Var of the slope, s^2 = SSE/(n - 2)); Casella and Berger, Statistical Inference, 11.3.2.
- S-l6: Wooldridge 4.2 to 4.3 (t test, confidence interval); Casella and Berger 11.3.4 (t with n - 2 df); scipy.stats.t for every tail.
- S-l7: statsmodels RegressionResults and summary() (refitted on the lesson data, script part B); Wooldridge 4.5 (F), 6.3 (adjusted R squared; rises iff |t| > 1).
- S-l8: Bodie, Kane and Marcus, Investments, ch. 8 (single-index model); Campbell, Lo and MacKinlay, The Econometrics of Financial Markets, 5.3 (Jensen alpha, excess-return market model).
- S-review-2: Wooldridge 2.5, 4.2 to 4.5, 6.3; Bodie, Kane and Marcus ch. 8.
- S-homework-2: Wooldridge 2.5 and Appendix E (s^2 (X^T X)^-1); Casella and Berger 11.3; Bodie, Kane and Marcus ch. 8.
- S-problems-2: Wooldridge 2.5, 4.2 to 4.5; every part recomputed from the stem.
- S-l9: Wooldridge 3.2 (partialling out, ceteris paribus), 3.3 (omitted variable bias: short slope = b1 + b2 delta), 6.3; Strang 4.3.
- S-l10: Wooldridge 3.4 (Var(beta_j) = sigma^2/(SST_j (1 - R_j^2)), VIF); Belsley, Kuh and Welsch, Regression Diagnostics, ch. 3 (condition number); Greene, Econometric Analysis, 4.7.
- S-l11: Wooldridge ch. 8 (White 1980 heteroskedasticity-robust errors, HC1 = n/(n - k - 1) scaling), ch. 12 (Durbin-Watson, d = 2(1 - rho), Newey-West 1987); Hansen and Hodrick (1980) for overlapping returns; simulation (script part C).
- S-l12: Wooldridge ch. 4 and Appendix E; statsmodels RegressionResults (scale, bse, ssr, ess); refitted on the lesson data (script part B).
- S-review-3: Wooldridge 3.3, 3.4, 7.2 (dummy variable trap), ch. 8 and 12.
- S-homework-3: Wooldridge 3.3 to 3.4, ch. 8, ch. 12; Hansen and Hodrick (1980); factor sqrt(1 + 2 sum (1 - j/h)^2) derived from the triangular autocorrelations and simulated.
- S-problems-3: Wooldridge 3.2 to 3.4, ch. 12; every part recomputed from the stem; HAC claim simulated (script part C).

| file | JSON path | claim | verdict | basis |
|---|---|---|---|---|
| l1-best-line | objectives[0] | Fit a line by minimising the sum of squared residuals. | correct | source S-l1 |
| l1-best-line | objectives[1] | Explain why residuals are vertical and why we square them. | correct | source S-l1 |
| l1-best-line | screens[0].prose | Each point is one day: the market's return and a stock's return, both in per cent. The sliders move the lin... | correct | source S-l1 |
| l1-best-line | screens[0].canvas | canvas (scatter) | correct | data refitted where a figure is printed from it (script B) |
| l1-best-line | screens[0].widget.value | key 3.06 | correct | recomputed from the printed inputs (script A, B) |
| l1-best-line | screens[0].hints[0].text | Set the slope first, then fine-tune the intercept. | correct | source S-l1 |
| l1-best-line | screens[0].hints[1].text | The first and last days moved most. They pull hardest on the line's tilt. | correct | source S-l1 |
| l1-best-line | screens[0].hints[2].text | Try a slope of 1.2 and an intercept of 0.1. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[0].feedback.correct | That is as low as the corner goes: 3.06, at slope 1.2 and intercept 0.1. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[0].feedback.generic | Not quite right. Slide until the number in the corner stops falling whichever way you move. | correct | source S-l1 |
| l1-best-line | screens[0].feedback.byKey.flat | Your line is nearly flat, so it misses the big market days badly. Tilt it upwards and watch the corner. | correct | source S-l1 |
| l1-best-line | screens[0].feedback.byKey.off | Close, but not the lowest yet. Move one slider at a time and keep each move that lowers the corner. | correct | source S-l1 |
| l1-best-line | screens[0].explain.text | The lowest sum is 3.06, at slope 1.2 and intercept 0.1. Every other line misses some days by more. On this ... | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[0].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l1-best-line | screens[1].prose | The line you found is the **fitted line** $\hat y = a + bx$, here $\hat y = 0.1 + 1.2x$. Its height at a da... | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[1].canvas | canvas (scatter): The marked day: market up 0.3%, stock down 0.04% | correct | data refitted where a figure is printed from it (script B) |
| l1-best-line | screens[1].widget.answer | key -0.5 | correct | recomputed from the printed inputs (script A, B) |
| l1-best-line | screens[1].widget.wrong[0].value | slip value 0.5 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l1-best-line | screens[1].widget.wrong[1].value | slip value 0.46 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l1-best-line | screens[1].widget.wrong[2].value | slip value -0.04 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l1-best-line | screens[1].widget.wrong[3].value | slip value -0.005 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l1-best-line | screens[1].widget.accept | $-0.5$ exactly: $-0.04 - (0.1 + 1.2 \times 0.3)$. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[1].hints[0].text | First find the line's height at $x = 0.3$. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[1].hints[1].text | The point sits below the line, so its residual is negative. | correct | source S-l1 |
| l1-best-line | screens[1].hints[2].text | $\hat y = 0.1 + 1.2 \times 0.3 = 0.46$, so $e = -0.04 - 0.46$. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[1].feedback.correct | $e = -0.04 - 0.46 = -0.5$. The stock did 0.5% worse than the line predicted. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[1].feedback.generic | Not quite right. Work out the line's prediction for the day, then subtract it from the actual return. | correct | source S-l1 |
| l1-best-line | screens[1].feedback.byKey.flipped | You took the prediction minus the actual. A residual is actual minus predicted, so a point below the line h... | correct | source S-l1 |
| l1-best-line | screens[1].feedback.byKey.prediction | 0.46 is the line's prediction, $0.1 + 1.2 \times 0.3$. Subtract it from the actual return. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[1].feedback.byKey.raw | That is the actual return. The residual is how far it sits from the line. | correct | source S-l1 |
| l1-best-line | screens[1].feedback.byKey.decimal | -0.005 is -0.5% written as a decimal. The field asks for the number of per cent, so type -0.5 without a % s... | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[1].explain.text | The line predicts 0.46% for that day ($0.1 + 1.2 \times 0.3$). The stock returned $-0.04$%, so the residual... | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[1].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l1-best-line | screens[2].prose | We use the market's return to predict the stock's. When we predict, the market's return is already known. O... | correct | source S-l1 |
| l1-best-line | screens[2].canvas | canvas (scatter): The marked day: market down 0.2%, stock up 1.36% | correct | data refitted where a figure is printed from it (script B) |
| l1-best-line | screens[2].widget.options[0].text | The vertical gap: the stock's actual return minus the line's height at the same market return | correct | source S-l1 |
| l1-best-line | screens[2].widget.options[1].text | The horizontal gap from the point to the line | correct | source S-l1 |
| l1-best-line | screens[2].widget.options[1].why | That gap changes the market's return, which we already know. It would measure an error in predicting $x$ fr... | correct | source S-l1 |
| l1-best-line | screens[2].widget.options[2].text | The shortest, perpendicular distance from the point to the line | correct | source S-l1 |
| l1-best-line | screens[2].widget.options[2].why | That mixes an error in $x$ with an error in $y$. Our $x$ is known, so all the error is in $y$. | correct | source S-l1 |
| l1-best-line | screens[2].hints[0].text | Which of the two returns are we trying to predict? | correct | source S-l1 |
| l1-best-line | screens[2].hints[1].text | Hold the market return fixed at $-0.2$% and look straight up and down. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[2].feedback.correct | The miss is in the stock's return, so we measure it straight up or down. | correct | source S-l1 |
| l1-best-line | screens[2].feedback.generic | Not quite right. Ask which number the line is predicting. | correct | source S-l1 |
| l1-best-line | screens[2].feedback.byKey.horizontal | You moved along the market axis. We already know the market's return; the line's job is to predict the stoc... | correct | source S-l1 |
| l1-best-line | screens[2].feedback.byKey.perpendicular | You measured the shortest distance, which treats both returns as uncertain. Only the stock's return is. | correct | source S-l1 |
| l1-best-line | screens[2].explain.text | We predict $y$ at a known $x$, so a miss is vertical: $e_i = y_i - \hat y_i$. Regressing $x$ on $y$ gives a... | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[2].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l1-best-line | screens[3].prose | A colleague scores a line by the plain sum of its residuals and wants that sum to be 0. The flat line $\hat... | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[3].canvas | canvas (scatter) | correct | data refitted where a figure is printed from it (script B) |
| l1-best-line | screens[3].widget.options[0].text | Many lines score 0: every line through $(\bar x, \bar y) = (0.05, 0.16)$ does. The rule cannot choose. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[3].widget.options[1].text | Nothing. A zero sum means the line misses by nothing on average, so it is as good as yours. | correct | source S-l1 |
| l1-best-line | screens[3].widget.options[1].why | You trusted the zero sum. Misses above and below cancel: this line's squared misses add to 18.12, against 3... | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[3].widget.options[1].canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l1-best-line | screens[3].widget.options[2].text | Only one line has residuals summing to 0, so the flat line must be the least squares line. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[3].widget.options[2].why | You assumed a zero sum picks out one line. Set the slope to 2 and the intercept to 0.06: the sum is still 0. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[3].widget.options[2].canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l1-best-line | screens[3].hints[0].text | Try slope 2 with intercept 0.06, then slope 1 with intercept 0.11. Watch the caption. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[3].hints[1].text | The flat line misses the first and last days by about 2% each, in opposite directions. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[3].hints[2].text | The sum of residuals is $\sum y_i - na - b\sum x_i$. It is 0 whenever $a + b\bar x = \bar y$. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[3].feedback.correct | Every line through the point of means scores 0, steep or flat. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[3].feedback.generic | Not quite right. Try two very different lines through $(0.05, 0.16)$ and read the caption each time. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[3].feedback.byKey.fine | You trusted the zero sum. Misses above and below cancel: this line's squared misses add to 18.12, against 3... | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[3].feedback.byKey.unique | You assumed a zero sum picks out one line. Set the slope to 2 and the intercept to 0.06: the sum is still 0. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[3].explain.text | The sum of residuals is $\sum y_i - na - b\sum x_i$, which is 0 whenever $\bar y = a + b\bar x$. So every l... | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[3].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l1-best-line | screens[4].prose | Another way to stop signs cancelling is to drop them: score a line by its sum of **absolute** residuals, $\... | correct | source S-l1 |
| l1-best-line | screens[4].canvas | canvas (scatter) | correct | data refitted where a figure is printed from it (script B) |
| l1-best-line | screens[4].widget.value | key 3.22 | correct | recomputed from the printed inputs (script A, B) |
| l1-best-line | screens[4].hints[0].text | The news day's big miss pulls the least squares line up. Does the absolute score care as much? | correct | source S-l1 |
| l1-best-line | screens[4].hints[1].text | Lower the intercept below 0, then adjust the slope. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[4].hints[2].text | Try slope 1.3 and intercept $-0.2$. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[4].feedback.correct | That is as low as the caption goes on these sliders, about 3.22. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[4].feedback.generic | Not quite right. Lower the intercept a step at a time, then nudge the slope, keeping each move that lowers ... | correct | source S-l1 |
| l1-best-line | screens[4].feedback.byKey.ls | You stayed on the least squares line. Its absolute residuals add to 3.60. Lower the intercept and watch the... | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[4].feedback.byKey.off | Not the lowest yet. Lower the intercept a little more, then nudge the slope up. | correct | source S-l1 |
| l1-best-line | screens[4].explain.text | The lowest absolute score, 3.18, belongs to $\hat y = -0.228 + 1.32x$, which passes exactly through two of ... | correct | LAD solved as a linear programme on the eight days: -0.228 + 1.32x, score 3.184, through two days (script part B) |
| l1-best-line | screens[4].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l1-best-line | screens[5].prose | Least squares picks $a$ and $b$ to make $$S(a, b) = \sum_i (y_i - a - b x_i)^2$$ as small as possible. Squa... | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[5].canvas | canvas (scatter) | correct | data refitted where a figure is printed from it (script B) |
| l1-best-line | screens[5].widget.answer | key 9 | correct | recomputed from the printed inputs (script A, B) |
| l1-best-line | screens[5].widget.wrong[0].value | slip value 3 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l1-best-line | screens[5].widget.accept | 9: $1.5^2 / 0.5^2 = 2.25 / 0.25$. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[5].hints[0].text | Square each residual. | correct | source S-l1 |
| l1-best-line | screens[5].feedback.correct | $2.25 / 0.25 = 9$: three times the miss costs nine times as much. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[5].feedback.generic | Not quite right. Compare $1.5^2$ with $0.5^2$. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[5].feedback.byKey.ratio | 3 is the ratio of the misses themselves. Squaring makes it $1.5^2 / 0.5^2 = 2.25 / 0.25$. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[5].explain.text | A miss three times as big costs nine times as much. So least squares works hardest to avoid big misses, whi... | correct | source S-l1 |
| l1-best-line | screens[5].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l1-best-line | screens[6].prose | Start simple: a flat line $\hat y = a$, with no slope. Its score is $S(a) = \sum_i (y_i - a)^2$, a function... | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[6].canvas | canvas (scatter) | correct | data refitted where a figure is printed from it (script B) |
| l1-best-line | screens[6].widget.lines[0].text | $S'(a) = -2\sum_i (y_i - a)$, differentiating each square by the chain rule | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[6].widget.lines[1].text | $\sum_i (y_i - a) = 0$, because the derivative is 0 at the lowest point | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[6].widget.lines[2].text | $\sum_i y_i - na = 0$, because $a$ appears once in each of the $n$ terms | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[6].widget.lines[3].text | $a = \frac{1}{n}\sum_i y_i = \bar y$, dividing both sides by $n$ | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[6].widget.answer[0] | s1 | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[6].widget.answer[1] | s2 | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[6].widget.answer[2] | s3 | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[6].widget.answer[3] | s4 | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[6].hints[0].text | Which line differentiates $S$? | correct | source S-l1 |
| l1-best-line | screens[6].hints[1].text | Setting something to 0 needs the derivative first. The flat line's misses are drawn on the plot. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[6].hints[2].text | Differentiate, set the derivative to 0, split the sum, then divide by $n$. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[6].feedback.correct | The best flat line is the mean. | correct | source S-l1 |
| l1-best-line | screens[6].feedback.generic | Not quite right. Start by differentiating $S(a)$, then follow each step from the one before. | correct | source S-l1 |
| l1-best-line | screens[6].feedback.byKey.s2 | You set the sum to 0 before differentiating. The 0 comes from the derivative at the minimum. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[6].feedback.byKey.s3 | Splitting the sum comes after setting the derivative to 0. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[6].feedback.byKey.s4 | Dividing by $n$ needs the sum split first. | correct | source S-l1 |
| l1-best-line | screens[6].explain.text | The best flat line is $\hat y = \bar y = 0.16$, and its score, $\sum (y_i - \bar y)^2 = 18.12$, is the tota... | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[7].prose | Suppose we had only two days. The market fell 1% while the stock fell 0.9%; then the market rose 2% while t... | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[7].canvas | canvas (scatter) | correct | data refitted where a figure is printed from it (script B) |
| l1-best-line | screens[7].widget.answer.a | key 0.3 | correct | recomputed from the printed inputs (script A, B) |
| l1-best-line | screens[7].widget.answer.b | key 1.2 | correct | recomputed from the printed inputs (script A, B) |
| l1-best-line | screens[7].hints[0].text | Two points always lie on one line. | correct | source S-l1 |
| l1-best-line | screens[7].hints[1].text | The slope is the rise over the run between the two points. | correct | source S-l1 |
| l1-best-line | screens[7].hints[2].text | The rise is $2.7 - (-0.9) = 3.6$ over a run of 3: slope 1.2. Then the intercept is 0.3. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[7].feedback.correct | Slope 1.2 and intercept 0.3 pass through both points, so both residuals are 0. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[7].feedback.generic | Not quite right. Find the line through both points: the corner reads 0 only there. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[7].feedback.byKey.b | The tilt is not right yet. A line through both points rises 3.6 over a run of 3. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[7].feedback.byKey.a | The slope is right but the line sits off the points. Move the intercept until the corner reads 0. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[7].explain.text | Two points always fit exactly, so both residuals are 0 and the fit says nothing about noise. Misses can onl... | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[7].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l1-best-line | screens[8].prose | A risk model uses our line, $\hat y = 0.1 + 1.2x$. Its slope is the stock's **beta**: the stock moves 1.2% ... | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[8].canvas | canvas (scatter) | correct | data refitted where a figure is printed from it (script B) |
| l1-best-line | screens[8].widget.answer | key -0.7 | correct | recomputed from the printed inputs (script A, B) |
| l1-best-line | screens[8].widget.wrong[0].value | slip value 0.7 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l1-best-line | screens[8].widget.wrong[1].value | slip value -2.9 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l1-best-line | screens[8].widget.wrong[2].value | slip value -0.6 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l1-best-line | screens[8].widget.wrong[3].value | slip value -0.007 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l1-best-line | screens[8].widget.accept | $-0.7$: $-3.6 - (0.1 + 1.2 \times (-2.5))$. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[8].hints[0].text | Predict first: put $x = -2.5$ into the line. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[8].hints[1].text | $\hat y = 0.1 + 1.2 \times (-2.5)$. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[8].hints[2].text | $\hat y = -2.9$, so $e = -3.6 - (-2.9)$. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[8].feedback.correct | $-3.6 - (-2.9) = -0.7$: the stock fell 0.7% more than the market explains. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[8].feedback.generic | Not quite right. Work out the prediction at $x = -2.5$, then take actual minus predicted. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[8].feedback.byKey.flipped | You took predicted minus actual. The stock fell further than predicted, so the residual is negative. | correct | source S-l1 |
| l1-best-line | screens[8].feedback.byKey.prediction | $-2.9$ is the prediction. The residual is the actual return minus it. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[8].feedback.byKey.no-intercept | You left out the intercept. The line predicts $0.1 + 1.2 \times (-2.5) = -2.9$, not $-3.0$. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[8].feedback.byKey.decimal | -0.007 is -0.7% written as a decimal. The field asks for the number of per cent, so type -0.7 without a % s... | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[8].explain.text | The line predicts $0.1 - 3.0 = -2.9$, so the residual is $-0.7$. That part of the fall is specific to the s... | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[8].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l1-best-line | screens[9].prose | An execution desk fits slippage, in basis points, against order size, in £ millions, over last month's orde... | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[9].canvas | canvas (scatter) | correct | data refitted where a figure is printed from it (script B) |
| l1-best-line | screens[9].widget.answer | key 0.7 | correct | recomputed from the printed inputs (script A, B) |
| l1-best-line | screens[9].widget.wrong[0].value | slip value -0.7 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l1-best-line | screens[9].widget.wrong[1].value | slip value 5.5 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l1-best-line | screens[9].widget.accept | 0.7: $6.2 - (1.5 + 0.8 \times 5)$. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[9].hints[0].text | What does the line predict for a £5m order? | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[9].hints[1].text | The marked order sits above the line. | correct | source S-l1 |
| l1-best-line | screens[9].hints[2].text | $\hat y = 1.5 + 0.8 \times 5 = 5.5$, so $e = 6.2 - 5.5$. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[9].feedback.correct | $6.2 - 5.5 = 0.7$ bp above the line. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[9].feedback.generic | Not quite right. Predict the slippage for £5m, then subtract the prediction from what was paid. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[9].feedback.byKey.flipped | You took predicted minus actual. The order paid more than predicted, so its residual is positive. | correct | source S-l1 |
| l1-best-line | screens[9].feedback.byKey.prediction | 5.5 bp is what the line predicts. The residual is what was paid minus that. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[9].explain.text | The line predicts $1.5 + 0.8 \times 5 = 5.5$ bp, so the residual is $6.2 - 5.5 = 0.7$ bp. On £5m that is £3... | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | screens[9].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l1-best-line | summary.ideas[0] | A residual is actual minus fitted, $e_i = y_i - \hat y_i$, measured vertically because we predict $y$ from ... | correct | source S-l1 |
| l1-best-line | summary.ideas[1] | Least squares picks the line $\hat y = a + bx$ with the smallest sum of squared residuals. Squares cannot c... | correct | source S-l1 |
| l1-best-line | summary.ideas[2] | The plain sum of residuals is 0 for every line through $(\bar x, \bar y)$. Absolute residuals give a differ... | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | summary.formula.tex | S(a, b) = \sum_i (y_i - a - b x_i)^2 | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | summary.formula.note | With only two points $S$ can reach 0; with no spread in $x$ no slope beats another. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | summary.trap | A zero sum of residuals does not make a line good: every line through the point of means has one. | correct | source S-l1 |
| l1-best-line | quiz[0].prose | On six days the market returned exactly 0.5% each day, while a stock returned anything from $-1$% to 2%. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | quiz[0].widget.options[0].text | There is no single best slope: every line through the centre of the points fits equally well | correct | source S-l1 |
| l1-best-line | quiz[0].widget.options[1].text | 0, a flat line | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | quiz[0].widget.options[1].why | You read no spread in $x$ as no slope. The points stand in a column, so tilting the line about their centre... | correct | source S-l1 |
| l1-best-line | quiz[0].widget.options[2].text | 1, since a stock moves with its market | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | quiz[0].widget.options[2].why | You assumed a beta of 1. These six days give no information about tilt at all. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | quiz[0].widget.options[3].text | A vertical line through the column | correct | source S-l1 |
| l1-best-line | quiz[0].widget.options[3].why | A vertical line is not of the form $\hat y = a + bx$. It predicts no single $y$ for $x = 0.5$. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | quiz[0].feedback.correct | With no spread in $x$, every tilt about the centre gives the same residuals. | correct | source S-l1 |
| l1-best-line | quiz[0].feedback.generic | Not quite right. Ask what changes in the residuals when you tilt a line about a column of points. | correct | source S-l1 |
| l1-best-line | quiz[0].explain.text | Every point has $x = 0.5$, so each residual depends only on the line's height at 0.5. Every line with $a + ... | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | quiz[1].prose | Line A misses four points by 1 each. Line B goes exactly through three of them and misses the fourth by 3. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | quiz[1].widget.options[0].text | Least squares prefers A (4 against 9); least absolute deviations prefers B (3 against 4) | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | quiz[1].widget.options[1].text | Both prefer B, since it hits three points exactly | correct | source S-l1 |
| l1-best-line | quiz[1].widget.options[1].why | You counted the exact hits. Least squares turns the miss of 3 into 9, more than A's total of 4. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | quiz[1].widget.options[2].text | Both prefer A, since its misses are all small | correct | source S-l1 |
| l1-best-line | quiz[1].widget.options[2].why | Absolute deviations adds B's misses as $0 + 0 + 0 + 3 = 3$, less than A's 4. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | quiz[1].widget.options[3].text | Least squares prefers B; least absolute deviations prefers A | correct | source S-l1 |
| l1-best-line | quiz[1].widget.options[3].why | You swapped the two scores. Squares punish B's single big miss: $3^2 = 9$. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | quiz[1].feedback.correct | Squares: 4 against 9. Absolute values: 4 against 3. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | quiz[1].feedback.generic | Not quite right. Work out both scores for both lines. | correct | source S-l1 |
| l1-best-line | quiz[1].explain.text | Squared, A scores $4 \times 1^2 = 4$ and B scores $3^2 = 9$, so least squares picks A. In absolute values A... | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | quiz[2].prose | Three days of a stock's returns: 1%, 2% and 6%. We fit a flat line $\hat y = a$ by least squares. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | quiz[2].widget.answer | key 3 | correct | recomputed from the printed inputs (script A, B) |
| l1-best-line | quiz[2].widget.wrong[0].value | slip value 2 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l1-best-line | quiz[2].widget.wrong[1].value | slip value 0.03 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l1-best-line | quiz[2].widget.accept | 3, the mean of 1, 2 and 6. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | quiz[2].feedback.correct | The mean, $(1 + 2 + 6)/3 = 3$. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | quiz[2].feedback.generic | Not quite right. Setting the derivative of $\sum (y_i - a)^2$ to 0 gives a familiar average. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | quiz[2].feedback.byKey.median | 2 is the median, the best flat line for absolute residuals. Squares pick the mean. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | quiz[2].feedback.byKey.decimal | 0.03 is 3% written as a decimal. The field asks for the number of per cent, so type 3 without a % sign. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | quiz[2].explain.text | Setting $S'(a) = -2\sum (y_i - a)$ to 0 gives $a = \bar y = 3$. Its score is $4 + 1 + 9 = 14$. The median, ... | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | quiz[3].prose | An impact model is $\hat y = 2 + 0.5x$, with impact in bp and size in £m. Orders of £2m, £4m and £6m paid 3... | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | quiz[3].widget.answer | key 0.57 | correct | recomputed from the printed inputs (script A, B) |
| l1-best-line | quiz[3].widget.wrong[0].value | slip value 0.5 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l1-best-line | quiz[3].widget.wrong[1].value | slip value 1.3 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l1-best-line | quiz[3].widget.accept | 0.57: $0.5^2 + (-0.4)^2 + 0.4^2$. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | quiz[3].feedback.correct | Residuals 0.5, $-0.4$ and 0.4 square to 0.57. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | quiz[3].feedback.generic | Not quite right. Predict each order, take actual minus predicted, then square and add. | correct | source S-l1 |
| l1-best-line | quiz[3].feedback.byKey.sum | 0.5 is the plain sum of the residuals. Square each one before adding. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | quiz[3].feedback.byKey.abs | 1.3 adds the absolute residuals. Square them instead. | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l1-best-line | quiz[3].explain.text | The line predicts 3, 4 and 5 bp, so the residuals are 0.5, $-0.4$ and 0.4. Their squares are 0.25, 0.16 and... | correct | figures re-run at printed precision (script A, B); source S-l1 |
| l2-slope-formula | objectives[0] | Derive the least squares slope and intercept. | correct | source S-l2 |
| l2-slope-formula | objectives[1] | Compute them from deviations, or from a correlation and two standard deviations. | correct | source S-l2 |
| l2-slope-formula | screens[0].prose | Five more days of a market's and a stock's returns, in per cent. The ring marks the average day, $(\bar x, ... | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[0].canvas | canvas (scatter) | correct | data refitted where a figure is printed from it (script B) |
| l2-slope-formula | screens[0].widget.value | key 3.1 | correct | recomputed from the printed inputs (script A, B) |
| l2-slope-formula | screens[0].hints[0].text | Tilt the line first, then move the intercept. | correct | source S-l2 |
| l2-slope-formula | screens[0].hints[1].text | Days 1 and 5 sit far from the ring. They decide the tilt. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[0].hints[2].text | Try slope 1.3 and intercept $-0.3$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[0].feedback.correct | The lowest sum is 3.1, at slope 1.3 and intercept $-0.3$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[0].feedback.generic | Not quite right. Slide until the number in the corner stops falling whichever way you move. | correct | source S-l2 |
| l2-slope-formula | screens[0].feedback.byKey.flat | Your line is nearly flat, so days 1 and 5 miss by a lot. Tilt it upwards. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[0].feedback.byKey.off | Close, but not the lowest yet. Move one slider at a time and keep each move that lowers the corner. | correct | source S-l2 |
| l2-slope-formula | screens[0].explain.text | The best line is $\hat y = -0.3 + 1.3x$, with a sum of 3.1. It runs straight through the ring: at $x = 1$ i... | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[0].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l2-slope-formula | screens[1].prose | Measure every day from the average day. Its **deviations** are $x_i - \bar x$ and $y_i - \bar y$, with $\ba... | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[1].canvas | canvas (scatter) | correct | data refitted where a figure is printed from it (script B) |
| l2-slope-formula | screens[1].widget.columns[0] | Day | correct | source S-l2 |
| l2-slope-formula | screens[1].widget.columns[1] | $x$ | correct | source S-l2 |
| l2-slope-formula | screens[1].widget.columns[2] | $y$ | correct | source S-l2 |
| l2-slope-formula | screens[1].widget.columns[3] | $x - \bar x$ | correct | source S-l2 |
| l2-slope-formula | screens[1].widget.columns[4] | $y - \bar y$ | correct | source S-l2 |
| l2-slope-formula | screens[1].widget.rows[0][0] | 1 | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[1].widget.rows[0][1] | -1 | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[1].widget.rows[0][2] | -2 | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[1].widget.rows[0][3].answer | key -2 | correct | recomputed from the printed inputs (script A, B) |
| l2-slope-formula | screens[1].widget.rows[0][4].answer | key -3 | correct | recomputed from the printed inputs (script A, B) |
| l2-slope-formula | screens[1].widget.rows[1][0] | 2 | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[1].widget.rows[1][1] | 0 | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[1].widget.rows[1][2] | 0 | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[1].widget.rows[1][3].answer | key -1 | correct | recomputed from the printed inputs (script A, B) |
| l2-slope-formula | screens[1].widget.rows[1][4].answer | key -1 | correct | recomputed from the printed inputs (script A, B) |
| l2-slope-formula | screens[1].widget.rows[2][0] | 3 | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[1].widget.rows[2][1] | 1 | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[1].widget.rows[2][2] | 2 | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[1].widget.rows[2][3].answer | key 0 | correct | recomputed from the printed inputs (script A, B) |
| l2-slope-formula | screens[1].widget.rows[2][4].answer | key 1 | correct | recomputed from the printed inputs (script A, B) |
| l2-slope-formula | screens[1].widget.rows[3][0] | 4 | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[1].widget.rows[3][1] | 2 | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[1].widget.rows[3][2] | 1 | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[1].widget.rows[3][3].answer | key 1 | correct | recomputed from the printed inputs (script A, B) |
| l2-slope-formula | screens[1].widget.rows[3][4].answer | key 0 | correct | recomputed from the printed inputs (script A, B) |
| l2-slope-formula | screens[1].widget.rows[4][0] | 5 | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[1].widget.rows[4][1] | 3 | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[1].widget.rows[4][2] | 4 | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[1].widget.rows[4][3].answer | key 2 | correct | recomputed from the printed inputs (script A, B) |
| l2-slope-formula | screens[1].widget.rows[4][4].answer | key 3 | correct | recomputed from the printed inputs (script A, B) |
| l2-slope-formula | screens[1].hints[0].text | Subtract 1 from every $x$ and from every $y$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[1].hints[1].text | Day 1 sits left of and below the ring, so both its deviations are negative. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[1].hints[2].text | Day 1: $-1 - 1 = -2$ and $-2 - 1 = -3$. Day 5: $3 - 1 = 2$ and $4 - 1 = 3$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[1].feedback.correct | Each column of deviations adds to 0. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[1].feedback.generic | Not quite right. Each deviation is the value minus 1, the mean, keeping the sign. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[1].explain.text | Each deviation says how far a day sits from the average, and its sign says which side. Both columns add to ... | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[1].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l2-slope-formula | screens[2].prose | For each day, multiply the two deviations, and square the $x$ deviation. Then add each column. We call the ... | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[2].canvas | canvas (scatter) | correct | data refitted where a figure is printed from it (script B) |
| l2-slope-formula | screens[2].widget.columns[0] | Day | correct | source S-l2 |
| l2-slope-formula | screens[2].widget.columns[1] | $x - \bar x$ | correct | source S-l2 |
| l2-slope-formula | screens[2].widget.columns[2] | $y - \bar y$ | correct | source S-l2 |
| l2-slope-formula | screens[2].widget.columns[3] | product | correct | source S-l2 |
| l2-slope-formula | screens[2].widget.columns[4] | $(x - \bar x)^2$ | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[2].widget.rows[0][0] | 1 | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[2].widget.rows[0][1] | -2 | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[2].widget.rows[0][2] | -3 | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[2].widget.rows[0][3].answer | key 6 | correct | recomputed from the printed inputs (script A, B) |
| l2-slope-formula | screens[2].widget.rows[0][4].answer | key 4 | correct | recomputed from the printed inputs (script A, B) |
| l2-slope-formula | screens[2].widget.rows[1][0] | 2 | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[2].widget.rows[1][1] | -1 | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[2].widget.rows[1][2] | -1 | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[2].widget.rows[1][3].answer | key 1 | correct | recomputed from the printed inputs (script A, B) |
| l2-slope-formula | screens[2].widget.rows[1][4].answer | key 1 | correct | recomputed from the printed inputs (script A, B) |
| l2-slope-formula | screens[2].widget.rows[2][0] | 3 | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[2].widget.rows[2][1] | 0 | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[2].widget.rows[2][2] | 1 | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[2].widget.rows[2][3].answer | key 0 | correct | recomputed from the printed inputs (script A, B) |
| l2-slope-formula | screens[2].widget.rows[2][4].answer | key 0 | correct | recomputed from the printed inputs (script A, B) |
| l2-slope-formula | screens[2].widget.rows[3][0] | 4 | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[2].widget.rows[3][1] | 1 | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[2].widget.rows[3][2] | 0 | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[2].widget.rows[3][3].answer | key 0 | correct | recomputed from the printed inputs (script A, B) |
| l2-slope-formula | screens[2].widget.rows[3][4].answer | key 1 | correct | recomputed from the printed inputs (script A, B) |
| l2-slope-formula | screens[2].widget.rows[4][0] | 5 | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[2].widget.rows[4][1] | 2 | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[2].widget.rows[4][2] | 3 | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[2].widget.rows[4][3].answer | key 6 | correct | recomputed from the printed inputs (script A, B) |
| l2-slope-formula | screens[2].widget.rows[4][4].answer | key 4 | correct | recomputed from the printed inputs (script A, B) |
| l2-slope-formula | screens[2].widget.rows[5][0] | Sum | correct | source S-l2 |
| l2-slope-formula | screens[2].widget.rows[5][1] | 0 | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[2].widget.rows[5][2] | 0 | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[2].widget.rows[5][3].answer | key 13 | correct | recomputed from the printed inputs (script A, B) |
| l2-slope-formula | screens[2].widget.rows[5][4].answer | key 10 | correct | recomputed from the printed inputs (script A, B) |
| l2-slope-formula | screens[2].hints[0].text | A product of two negatives is positive. | correct | source S-l2 |
| l2-slope-formula | screens[2].hints[1].text | Day 1 gives $(-2)(-3) = 6$, the same as day 5. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[2].hints[2].text | Products: 6, 1, 0, 0, 6, summing to 13. Squares: 4, 1, 0, 1, 4, summing to 10. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[2].feedback.correct | $S_{xy} = 13$ and $S_{xx} = 10$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[2].feedback.generic | Not quite right. Multiply across each row, keeping signs, and square the first deviation. | correct | source S-l2 |
| l2-slope-formula | screens[2].explain.text | The products add to $S_{xy} = 13$ and the squares to $S_{xx} = 10$. Days 1 and 5 give the big products, bec... | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[2].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l2-slope-formula | screens[3].prose | Divide the two sums: $S_{xy}/S_{xx} = 13/10 = 1.3$, the slope you found with the sliders. The line also ran... | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[3].canvas | canvas (scatter) | correct | data refitted where a figure is printed from it (script B) |
| l2-slope-formula | screens[3].widget.answer | key -0.3 | correct | recomputed from the printed inputs (script A, B) |
| l2-slope-formula | screens[3].widget.wrong[0].value | slip value 0.3 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l2-slope-formula | screens[3].widget.wrong[1].value | slip value 1 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l2-slope-formula | screens[3].widget.wrong[2].value | slip value 2.3 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l2-slope-formula | screens[3].widget.accept | $-0.3$: $a = \bar y - b\bar x = 1 - 1.3$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[3].hints[0].text | The line passes through $(1, 1)$, so $1 = a + 1.3 \times 1$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[3].hints[1].text | Read where the line crosses $x = 0$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[3].hints[2].text | $a = \bar y - b\bar x = 1 - 1.3 \times 1$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[3].feedback.correct | $a = 1 - 1.3 = -0.3$, as the sliders found. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[3].feedback.generic | Not quite right. Put the point $(1, 1)$ into $y = a + 1.3x$ and solve for $a$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[3].feedback.byKey.sign | You worked out $b\bar x - \bar y$. The intercept is $\bar y - b\bar x$, which is negative here. | correct | source S-l2 |
| l2-slope-formula | screens[3].feedback.byKey.mean | $\bar y$ is the height at $x = 1$, not at $x = 0$. Step back one unit along the slope. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[3].feedback.byKey.added | You added $b\bar x$ to $\bar y$. Going back from $x = 1$ to $x = 0$ lowers the line by 1.3. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[3].explain.text | The line passes through $(1, 1)$, so $1 = a + 1.3$ and $a = -0.3$. In general $a = \bar y - b\bar x$. The l... | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[3].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l2-slope-formula | screens[4].prose | Now the general case. Minimise $S(a, b) = \sum (y_i - a - bx_i)^2$ by setting both partial derivatives to 0... | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[4].widget.lines[0].text | $\partial S/\partial a = -2\sum (y_i - a - bx_i) = 0$, the condition for the intercept | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[4].widget.lines[1].text | $\bar y - a - b\bar x = 0$, so $a = \bar y - b\bar x$, dividing by $-2n$ | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[4].widget.lines[2].text | $\partial S/\partial b = -2\sum x_i (y_i - a - bx_i) = 0$, the condition for the slope | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[4].widget.lines[3].text | $\sum x_i \big((y_i - \bar y) - b(x_i - \bar x)\big) = 0$, substituting $a = \bar y - b\bar x$ | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[4].widget.lines[4].text | $\sum (x_i - \bar x)(y_i - \bar y) = b\sum (x_i - \bar x)^2$, replacing $x_i$ by $x_i - \bar x$, which subt... | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[4].widget.lines[5].text | $b = S_{xy}/S_{xx}$, dividing by $S_{xx}$ | correct | source S-l2 |
| l2-slope-formula | screens[4].widget.answer[0] | d1 | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[4].widget.answer[1] | d2 | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[4].widget.answer[2] | d3 | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[4].widget.answer[3] | d4 | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[4].widget.answer[4] | d5 | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[4].widget.answer[5] | d6 | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[4].hints[0].text | Start with the intercept's condition: it gives $a$ in terms of $b$. | correct | source S-l2 |
| l2-slope-formula | screens[4].hints[1].text | The substitution line needs $a = \bar y - b\bar x$ already found. | correct | source S-l2 |
| l2-slope-formula | screens[4].hints[2].text | Intercept condition, solve for $a$, slope condition, substitute, centre the $x_i$, divide. | correct | source S-l2 |
| l2-slope-formula | screens[4].feedback.correct | Two conditions, one substitution, one division. | correct | source S-l2 |
| l2-slope-formula | screens[4].feedback.generic | Not quite right. Find $a$ from the first condition before substituting it into the second. | correct | source S-l2 |
| l2-slope-formula | screens[4].feedback.byKey.d3 | The slope condition is used after we know $a$ in terms of $b$. Start with the intercept's condition. | correct | source S-l2 |
| l2-slope-formula | screens[4].feedback.byKey.d4 | Substituting needs $a = \bar y - b\bar x$ first, from the intercept's condition. | correct | source S-l2 |
| l2-slope-formula | screens[4].feedback.byKey.d5 | Centring the $x_i$ comes after the substitution. | correct | source S-l2 |
| l2-slope-formula | screens[4].feedback.byKey.d6 | Dividing by $S_{xx}$ is the last step. | correct | source S-l2 |
| l2-slope-formula | screens[4].explain.text | Line 2 says the best line passes through $(\bar x, \bar y)$, which is why it ran through the ring. Line 6 i... | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[5].prose | Divide the top and bottom of $S_{xy}/S_{xx}$ by $n - 1$: $$b = \frac{\operatorname{Cov}(x, y)}{\operatornam... | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[5].canvas | canvas (scatter) | correct | data refitted where a figure is printed from it (script B) |
| l2-slope-formula | screens[5].widget.answer | key 3.25 | correct | recomputed from the printed inputs (script A, B) |
| l2-slope-formula | screens[5].widget.wrong[0].value | slip value 2.6 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l2-slope-formula | screens[5].widget.wrong[1].value | slip value 13 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l2-slope-formula | screens[5].widget.accept | 3.25: $13/4$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[5].hints[0].text | $S_{xy} = 13$ and $n - 1 = 4$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[5].feedback.correct | $13/4 = 3.25$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[5].feedback.generic | Not quite right. Divide $S_{xy}$ by $n - 1$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[5].feedback.byKey.by-n | You divided by $n = 5$. With $n - 1 = 4$ it is 3.25; either way the divisor cancels in $b$ if you use it to... | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[5].feedback.byKey.sum | 13 is the sum of products. Divide it by $n - 1$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[5].explain.text | $\operatorname{Cov}(x, y) = 13/4 = 3.25$ and $\operatorname{Var}(x) = 10/4 = 2.5$, so $b = 1.3$ again. The ... | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[6].prose | Another stock has correlation $r = 0.4$ with the market. The market's daily standard deviation is 1.2%, and... | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[6].canvas | canvas (table) | correct | data refitted where a figure is printed from it (script B) |
| l2-slope-formula | screens[6].widget.answer | key 0.8 | correct | recomputed from the printed inputs (script A, B) |
| l2-slope-formula | screens[6].widget.wrong[0].value | slip value 2 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l2-slope-formula | screens[6].widget.wrong[1].value | slip value 0.2 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l2-slope-formula | screens[6].widget.wrong[2].value | slip value 0.4 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l2-slope-formula | screens[6].widget.accept | 0.8: $0.4 \times 2.4/1.2$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[6].hints[0].text | Which form of the slope uses $r$ and the two standard deviations? | correct | source S-l2 |
| l2-slope-formula | screens[6].hints[1].text | $b = r\,s_y/s_x$, with $y$ the stock. | correct | source S-l2 |
| l2-slope-formula | screens[6].hints[2].text | $b = 0.4 \times 2.4/1.2$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[6].feedback.correct | $0.4 \times 2 = 0.8$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[6].feedback.generic | Not quite right. Use $b = r\,s_y/s_x$, with the stock as $y$. | correct | source S-l2 |
| l2-slope-formula | screens[6].feedback.byKey.no-r | You divided the spreads and left out $r$. That is the slope only when every point lies on the line, $r = 1$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[6].feedback.byKey.swapped | You put $s_x$ over $s_y$. We predict the stock from the market, so the stock's spread goes on top. | correct | source S-l2 |
| l2-slope-formula | screens[6].feedback.byKey.r-only | $r$ is the slope only when both spreads are equal. Here the stock is twice as volatile. | correct | source S-l2 |
| l2-slope-formula | screens[6].explain.text | $b = 0.4 \times 2.4/1.2 = 0.8$: twice as volatile as the market, yet a slope below 1. Only part of the stoc... | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[6].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l2-slope-formula | screens[7].prose | A colleague regresses the other way: market on stock, $\hat x = c + dy$. Same five days, same sums, and $S_... | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[7].canvas | canvas (scatter) | correct | data refitted where a figure is printed from it (script B) |
| l2-slope-formula | screens[7].widget.answer | key 0.65 | correct | recomputed from the printed inputs (script A, B) |
| l2-slope-formula | screens[7].widget.wrong[0].value | slip value 0.769 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l2-slope-formula | screens[7].widget.wrong[1].value | slip value 1.3 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l2-slope-formula | screens[7].widget.accept | 0.65: $S_{xy}/S_{yy} = 13/20$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[7].hints[0].text | Swap the roles: now $y$ is the predictor. | correct | source S-l2 |
| l2-slope-formula | screens[7].hints[1].text | The deviations of the predictor are squared on the bottom. | correct | source S-l2 |
| l2-slope-formula | screens[7].hints[2].text | $d = S_{xy}/S_{yy} = 13/20$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[7].feedback.correct | $d = 13/20 = 0.65$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[7].feedback.generic | Not quite right. With $x$ predicted from $y$, divide $S_{xy}$ by $S_{yy}$. | correct | source S-l2 |
| l2-slope-formula | screens[7].feedback.byKey.inverted | You inverted our slope, $1/1.3$. The reverse regression minimises horizontal misses, so it has its own slop... | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[7].feedback.byKey.same | Swapping the roles changes the slope. The bottom becomes the sum of squared $y$ deviations. | correct | source S-l2 |
| l2-slope-formula | screens[7].explain.text | $d = S_{xy}/S_{yy} = 0.65$, not $1/1.3 = 0.77$. On our axes the dashed line climbs $1/0.65 = 1.54$ per unit... | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[8].prose | Five new points. Their products of deviations cancel exactly: $S_{xy} = 0$, so $r = 0$. The ring is their a... | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[8].canvas | canvas (scatter) | correct | data refitted where a figure is printed from it (script B) |
| l2-slope-formula | screens[8].widget.options[0].text | $\hat y = 0.6$, a flat line at $\bar y$ | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[8].widget.options[1].text | $\hat y = 0$ | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[8].widget.options[1].why | $r = 0$ makes the slope 0, not the intercept. The line still passes through $(\bar x, \bar y) = (1, 0.6)$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[8].widget.options[1].canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l2-slope-formula | screens[8].widget.options[2].text | There is no line: with $r = 0$ there is nothing to fit | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[8].widget.options[2].why | There is always a least squares line. With $b = 0$ it is the best flat line. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[8].widget.options[3].text | $\hat y = -0.1 + 0.7x$, through the ring and the last point | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[8].widget.options[3].why | You joined two points. The products on the left and right cancel, so any tilt raises the sum of squares. | correct | source S-l2 |
| l2-slope-formula | screens[8].widget.options[3].canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l2-slope-formula | screens[8].hints[0].text | What does $b = r\,s_y/s_x$ give when $r = 0$? | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[8].hints[1].text | The line must still pass through the ring. | correct | source S-l2 |
| l2-slope-formula | screens[8].hints[2].text | $b = 0$, so $a = \bar y = 0.6$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[8].feedback.correct | $b = 0$ and $a = \bar y = 0.6$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[8].feedback.generic | Not quite right. Work out $b$ from $r = 0$, then use $a = \bar y - b\bar x$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[8].feedback.byKey.zero | $r = 0$ makes the slope 0, not the intercept. The line still passes through $(1, 0.6)$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[8].feedback.byKey.none | There is always a least squares line. With $b = 0$ it is the best flat line. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[8].explain.text | With $r = 0$ the slope is 0 and $a = \bar y = 0.6$: the best flat line from lesson 1. Yet these points clea... | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[8].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l2-slope-formula | screens[9].prose | A risk report gives a technology stock an annual volatility of 30% and its index 15%. The correlation betwe... | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[9].canvas | canvas (table) | correct | data refitted where a figure is printed from it (script B) |
| l2-slope-formula | screens[9].widget.answer | key 1.2 | correct | recomputed from the printed inputs (script A, B) |
| l2-slope-formula | screens[9].widget.wrong[0].value | slip value 2 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l2-slope-formula | screens[9].widget.wrong[1].value | slip value 0.3 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l2-slope-formula | screens[9].widget.wrong[2].value | slip value 0.6 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l2-slope-formula | screens[9].widget.accept | 1.2: $0.6 \times 30/15$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[9].hints[0].text | Beta is a slope, so $\beta = \rho\,\sigma_s/\sigma_m$. | correct | source S-l2 |
| l2-slope-formula | screens[9].hints[1].text | The stock is the $y$, so its volatility goes on top. | correct | source S-l2 |
| l2-slope-formula | screens[9].hints[2].text | $0.6 \times 30/15$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[9].feedback.correct | $\beta = 0.6 \times 2 = 1.2$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[9].feedback.generic | Not quite right. Use $\beta = \rho\,\sigma_s/\sigma_m$. | correct | source S-l2 |
| l2-slope-formula | screens[9].feedback.byKey.no-rho | You divided the volatilities and dropped the correlation. That would be beta only if the stock tracked the ... | correct | source S-l2 |
| l2-slope-formula | screens[9].feedback.byKey.swapped | You put the index volatility on top. We regress the stock on the index, so the stock's goes on top. | correct | source S-l2 |
| l2-slope-formula | screens[9].feedback.byKey.rho | The correlation alone ignores that the stock is twice as volatile as the index. | correct | source S-l2 |
| l2-slope-formula | screens[9].explain.text | $\beta = \rho\,\sigma_s/\sigma_m = 0.6 \times 30/15 = 1.2$. Annual or daily volatilities give the same beta... | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[9].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l2-slope-formula | screens[10].prose | A desk holds £5m of a corporate bond and hedges it with gilt futures. The hedge ratio $h$ is the slope from... | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[10].canvas | canvas (table) | correct | data refitted where a figure is printed from it (script B) |
| l2-slope-formula | screens[10].widget.answer | key 3750000 | correct | recomputed from the printed inputs (script A, B) |
| l2-slope-formula | screens[10].widget.wrong[0].value | slip value 4166667 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l2-slope-formula | screens[10].widget.wrong[1].value | slip value 5000000 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l2-slope-formula | screens[10].widget.accept | £3,750,000: $h = 0.30/0.40 = 0.75$ times £5m. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[10].hints[0].text | The bond is $y$ and the future is $x$. | correct | source S-l2 |
| l2-slope-formula | screens[10].hints[1].text | The slope divides the covariance by the predictor's variance. | correct | source S-l2 |
| l2-slope-formula | screens[10].hints[2].text | $h = 0.30/0.40 = 0.75$, and $0.75 \times$ £5m. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[10].feedback.correct | $h = 0.75$, so sell £3.75m of futures. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[10].feedback.generic | Not quite right. Compute $h = \operatorname{Cov}/\operatorname{Var}(\text{future})$, then scale the £5m pos... | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[10].feedback.byKey.wrong-way | You divided by the bond's variance, which regresses the future on the bond. The predictor is the future, so... | correct | source S-l2 |
| l2-slope-formula | screens[10].feedback.byKey.one-for-one | Selling £5m assumes the bond moves one for one with the future. The regression says it moves 0.75 for 1. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[10].explain.text | $h = 0.30/0.40 = 0.75$, so the desk sells £3.75m of futures. Dividing by the bond's variance regresses the ... | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | screens[10].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l2-slope-formula | summary.ideas[0] | Setting both partial derivatives of $S(a, b)$ to 0 gives $a = \bar y - b\bar x$, so the line passes through... | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | summary.ideas[1] | The slope is $b = S_{xy}/S_{xx} = \operatorname{Cov}(x, y)/\operatorname{Var}(x) = r\,s_y/s_x$; the project... | correct | source S-l2 |
| l2-slope-formula | summary.ideas[2] | Regressing $x$ on $y$ gives a different line unless $r = \pm 1$. With $r = 0$ the line is flat at $\bar y$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | summary.formula.tex | b = \dfrac{\operatorname{Cov}(x, y)}{\operatorname{Var}(x)} = r\,\dfrac{s_y}{s_x}, \qquad a = \bar y - b\bar x | correct | source S-l2 |
| l2-slope-formula | summary.formula.note | Beta is $\rho\,\sigma_s/\sigma_m$; a hedge ratio is the same slope for one asset's changes on another's. | correct | source S-l2 |
| l2-slope-formula | summary.trap | The ratio of spreads $s_y/s_x$ is not the slope: it needs the factor $r$. Swapping $x$ and $y$ gives a diff... | correct | source S-l2 |
| l2-slope-formula | quiz[0].prose | A regression has $\bar x = 0.2$, $\bar y = 0.5$ and slope $b = 1.5$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | quiz[0].widget.answer | key 0.2 | correct | recomputed from the printed inputs (script A, B) |
| l2-slope-formula | quiz[0].widget.wrong[0].value | slip value 0.8 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l2-slope-formula | quiz[0].widget.wrong[1].value | slip value -0.2 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l2-slope-formula | quiz[0].widget.accept | 0.2: $0.5 - 1.5 \times 0.2$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | quiz[0].feedback.correct | $a = 0.5 - 0.3 = 0.2$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | quiz[0].feedback.generic | Not quite right. Use $a = \bar y - b\bar x$. | correct | source S-l2 |
| l2-slope-formula | quiz[0].feedback.byKey.added | You added $b\bar x$. The line must drop by $b\bar x$ going back to $x = 0$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | quiz[0].feedback.byKey.sign | You computed $b\bar x - \bar y$. Reverse it: $\bar y - b\bar x$. | correct | source S-l2 |
| l2-slope-formula | quiz[0].explain.text | The line passes through $(\bar x, \bar y)$, so $a = \bar y - b\bar x = 0.5 - 1.5 \times 0.2 = 0.2$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | quiz[1].prose | For two return series, $\operatorname{Cov}(x, y) = 1.8$, $\operatorname{Var}(x) = 1.5$ and $\operatorname{V... | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | quiz[1].widget.answer | key 1.2 | correct | recomputed from the printed inputs (script A, B) |
| l2-slope-formula | quiz[1].widget.wrong[0].value | slip value 0.45 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l2-slope-formula | quiz[1].widget.wrong[1].value | slip value 0.8333 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l2-slope-formula | quiz[1].widget.accept | 1.2: $1.8/1.5$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | quiz[1].feedback.correct | $1.8/1.5 = 1.2$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | quiz[1].feedback.generic | Not quite right. Divide the covariance by the variance of the predictor. | correct | source S-l2 |
| l2-slope-formula | quiz[1].feedback.byKey.var-y | You divided by $\operatorname{Var}(y)$. That is the slope of $x$ on $y$. | correct | source S-l2 |
| l2-slope-formula | quiz[1].feedback.byKey.upside | You put the variance over the covariance. The covariance goes on top. | correct | source S-l2 |
| l2-slope-formula | quiz[1].explain.text | $b = \operatorname{Cov}(x, y)/\operatorname{Var}(x) = 1.8/1.5 = 1.2$. $\operatorname{Var}(y)$ is not needed... | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | quiz[2].prose | For a stock on the market, $r = 0.5$, $s_x = 1$% and $s_y = 4$%, so the slope of $y$ on $x$ is $b = 2$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | quiz[2].widget.options[0].text | 0.125 | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | quiz[2].widget.options[1].text | 0.5, the inverse of 2 | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | quiz[2].widget.options[1].why | You inverted $b$. The reverse regression has slope $r\,s_x/s_y = 0.5 \times 1/4$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | quiz[2].widget.options[2].text | 2, the same line | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | quiz[2].widget.options[2].why | You assumed one line serves both ways. That holds only when $r = \pm 1$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | quiz[2].widget.options[3].text | 0.5, the correlation | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | quiz[2].widget.options[3].why | The correlation is the slope only when both spreads are equal. | correct | source S-l2 |
| l2-slope-formula | quiz[2].feedback.correct | $r\,s_x/s_y = 0.5 \times 0.25 = 0.125$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | quiz[2].feedback.generic | Not quite right. Swap the roles in $r\,s_y/s_x$. | correct | source S-l2 |
| l2-slope-formula | quiz[2].explain.text | With $y$ as the predictor the slope is $r\,s_x/s_y = 0.5 \times 1/4 = 0.125$. Check: $b \times d = 2 \times... | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | quiz[3].prose | Three points: $(1, 2)$, $(2, 3)$ and $(3, 7)$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | quiz[3].widget.answer | key 2.5 | correct | recomputed from the printed inputs (script A, B) |
| l2-slope-formula | quiz[3].widget.wrong[0].value | slip value 2.0714 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l2-slope-formula | quiz[3].widget.wrong[1].value | slip value 0.4 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l2-slope-formula | quiz[3].widget.accept | 2.5: $S_{xy}/S_{xx} = 5/2$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | quiz[3].feedback.correct | $S_{xy} = 5$ and $S_{xx} = 2$, so $b = 2.5$. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | quiz[3].feedback.generic | Not quite right. Centre both variables at their means, 2 and 4, first. | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | quiz[3].feedback.byKey.raw | You used $\sum x_i y_i/\sum x_i^2 = 29/14$ without centring. That is the slope of a line forced through the... | correct | figures re-run at printed precision (script A, B); source S-l2 |
| l2-slope-formula | quiz[3].feedback.byKey.upside | You divided $S_{xx}$ by $S_{xy}$. The products go on top. | correct | source S-l2 |
| l2-slope-formula | quiz[3].explain.text | The means are 2 and 4, so the deviations are $(-1, 0, 1)$ and $(-2, -1, 3)$. The products add to $2 + 0 + 3... | correct | figures re-run at printed precision (script A, B); source S-l2 |
| fluency-l2-slope-formula | families[0].skill | the least squares slope from the sums | correct | source S-fluency-l2 |
| fluency-l2-slope-formula | families[0].vars | {"sxx": {"pick": [4, 5, 8, 10, 16, 20, 25, 40, 50]}, "sxy": {"int": [-30, 30], "not": [0]}, "syy": {"int": ... | correct | ranges give exact answers and distinct slips; source S-fluency-l2 |
| fluency-l2-slope-formula | families[0].let | {"key": "sxy/sxx", "inv": "sxx/sxy", "other": "sxy/syy"} | correct | ranges give exact answers and distinct slips; source S-fluency-l2 |
| fluency-l2-slope-formula | families[0].where | ["abs(sxy) != sxx", "syy != sxx", "sxy^2 < sxx*syy"] | correct | ranges give exact answers and distinct slips; source S-fluency-l2 |
| fluency-l2-slope-formula | families[0].prompt | Paired data have $S_{{xy}} = {sxy}$, $S_{{xx}} = {sxx}$ and $S_{{yy}} = {syy}$. What is the least squares s... | correct | source S-fluency-l2 |
| fluency-l2-slope-formula | families[0].widget.answer | {key} | correct | source S-fluency-l2 |
| fluency-l2-slope-formula | families[0].widget.accept | ${key}$ exactly | correct | source S-fluency-l2 |
| fluency-l2-slope-formula | families[0].wrong[0].value | {inv} | correct | source S-fluency-l2 |
| fluency-l2-slope-formula | families[0].wrong[0].when | abs(inv - key) > 0.002 | correct | figures re-run at printed precision (script A, B); source S-fluency-l2 |
| fluency-l2-slope-formula | families[0].wrong[0].line | You divided $S_{{xx}}$ by $S_{{xy}}$. The slope is $S_{{xy}}/S_{{xx}}$: covariance over the variance of $x$. | correct | source S-fluency-l2 |
| fluency-l2-slope-formula | families[0].wrong[1].value | {other} | correct | source S-fluency-l2 |
| fluency-l2-slope-formula | families[0].wrong[1].when | abs(other - key) > 0.002 and abs(other - inv) > 0.002 | correct | figures re-run at printed precision (script A, B); source S-fluency-l2 |
| fluency-l2-slope-formula | families[0].wrong[1].line | You divided by $S_{{yy}}$, which gives the slope of $x$ on $y$. For $y$ on $x$, divide by $S_{{xx}}$. | correct | source S-fluency-l2 |
| fluency-l2-slope-formula | families[0].solution[0] | $b = \dfrac{{S_{{xy}}}}{{S_{{xx}}}} = \dfrac{{{sxy}}}{{{sxx}}} = {key}$. | correct | source S-fluency-l2 |
| fluency-l2-slope-formula | families[1].skill | the intercept from the slope and the means | correct | source S-fluency-l2 |
| fluency-l2-slope-formula | families[1].vars | {"bh": {"int": [-20, 30], "not": [0, 10]}, "xh": {"int": [-10, 30], "not": [0]}, "yh": {"int": [-10, 30]}} | correct | ranges give exact answers and distinct slips; source S-fluency-l2 |
| fluency-l2-slope-formula | families[1].let | {"b": "bh/10", "xb": "xh/10", "yb": "yh/10", "bx": "(bh/10)*(xh/10)", "key": "yh/10 - (bh/10)*(xh/10)", "pl... | correct | ranges give exact answers and distinct slips; source S-fluency-l2 |
| fluency-l2-slope-formula | families[1].where | ["xh != yh"] | correct | ranges give exact answers and distinct slips; source S-fluency-l2 |
| fluency-l2-slope-formula | families[1].prompt | A least squares line has slope $b = {b}$, and the data have $\bar x = {xb}$ and $\bar y = {yb}$. What is th... | correct | source S-fluency-l2 |
| fluency-l2-slope-formula | families[1].widget.answer | {key} | correct | source S-fluency-l2 |
| fluency-l2-slope-formula | families[1].widget.accept | ${key}$ exactly | correct | source S-fluency-l2 |
| fluency-l2-slope-formula | families[1].wrong[0].value | {plus} | correct | source S-fluency-l2 |
| fluency-l2-slope-formula | families[1].wrong[0].line | You added $b\bar x$. The line passes through $(\bar x, \bar y)$, so $a = \bar y - b\bar x$. | correct | source S-fluency-l2 |
| fluency-l2-slope-formula | families[1].wrong[1].value | {swap} | correct | source S-fluency-l2 |
| fluency-l2-slope-formula | families[1].wrong[1].line | You swapped the means. The intercept is $\bar y - b\bar x$, with $\bar y = {yb}$. | correct | source S-fluency-l2 |
| fluency-l2-slope-formula | families[1].wrong[1].when | swap != key and swap != plus | correct | source S-fluency-l2 |
| fluency-l2-slope-formula | families[1].solution[0] | The line passes through $(\bar x, \bar y)$, so $a = \bar y - b\bar x$. | correct | source S-fluency-l2 |
| fluency-l2-slope-formula | families[1].solution[1] | $b\bar x = {b} \times {xb:()} = {bx}$, so $a = {yb} - {bx:()} = {key}$. | correct | source S-fluency-l2 |
| fluency-l2-slope-formula | families[2].skill | the slope from a correlation and two sds | correct | source S-fluency-l2 |
| fluency-l2-slope-formula | families[2].vars | {"r": {"pick": [-0.6, -0.4, -0.2, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]}, "sx": {"pick": [0.8, 1, 1.2, 1.... | correct | ranges give exact answers and distinct slips; source S-fluency-l2 |
| fluency-l2-slope-formula | families[2].let | {"key": "r*sy/sx", "inv": "r*sx/sy", "ratio": "sy/sx"} | correct | ranges give exact answers and distinct slips; source S-fluency-l2 |
| fluency-l2-slope-formula | families[2].where | ["sx != sy"] | correct | ranges give exact answers and distinct slips; source S-fluency-l2 |
| fluency-l2-slope-formula | families[2].prompt | A {ys}'s daily returns have correlation {r} with the {xs}'s. The {xs}'s daily sd is {sx}% and the {ys}'s is... | correct | figures re-run at printed precision (script A, B); source S-fluency-l2 |
| fluency-l2-slope-formula | families[2].widget.answer | {key} | correct | source S-fluency-l2 |
| fluency-l2-slope-formula | families[2].widget.accept | ${key:dp3}$, within 0.0005 | correct | figures re-run at printed precision (script A, B); source S-fluency-l2 |
| fluency-l2-slope-formula | families[2].wrong[0].value | {inv} | correct | source S-fluency-l2 |
| fluency-l2-slope-formula | families[2].wrong[0].line | You used $r\,s_x/s_y$. The slope of $y$ on $x$ is $r\,s_y/s_x$: the {ys}'s sd on top. | correct | source S-fluency-l2 |
| fluency-l2-slope-formula | families[2].wrong[1].value | {ratio} | correct | source S-fluency-l2 |
| fluency-l2-slope-formula | families[2].wrong[1].line | That is $s_y/s_x$ alone. Multiply by the correlation, {r}. | correct | source S-fluency-l2 |
| fluency-l2-slope-formula | families[2].solution[0] | $b = r\,\dfrac{{s_y}}{{s_x}} = {r} \times \dfrac{{{sy}}}{{{sx}}} \approx {key:dp3}$. | correct | figures re-run at printed precision (script A, B); source S-fluency-l2 |
| l3-how-much-explained | objectives[0] | Compute and interpret $R^2$. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | objectives[1] | Split the total sum of squares into explained and residual parts. | correct | source S-l3 |
| l3-how-much-explained | screens[0].prose | The five days from the last lesson. The slider turns the line about the average day. It runs from the flat ... | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[0].canvas | canvas (scatter): 0: the flat line at $\bar y = 1$. 1: the least squares line. | correct | data refitted where a figure is printed from it (script B) |
| l3-how-much-explained | screens[0].widget.answer | key 0.845 | correct | recomputed from the printed inputs (script A, B) |
| l3-how-much-explained | screens[0].widget.wrong[0].value | slip value 0.155 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l3-how-much-explained | screens[0].widget.wrong[1].value | slip value 0.169 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l3-how-much-explained | screens[0].widget.accept | 84.5%: $(20 - 3.1)/20$. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[0].hints[0].text | Read the corner with the slider at 0, then at 1. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[0].hints[1].text | At 0 the sum is 20; at 1 it is 3.1. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[0].hints[2].text | The line removes $20 - 3.1 = 16.9$ of the 20. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[0].feedback.correct | $(20 - 3.1)/20 = 0.845$, or 84.5%. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[0].feedback.generic | Not quite right. Find how much the sum falls from 0 to 1, then divide by the starting sum. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[0].feedback.byKey.left | That is the share left over, $3.1/20$. The question asks for the share removed. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[0].feedback.byKey.amount | You typed the amount removed, 16.9, as a percentage. Divide it by the 20 first. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[0].explain.text | The flat line leaves 20 and the fitted line leaves 3.1. So the market removes $(20 - 3.1)/20 = 84.5$% of th... | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[0].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l3-how-much-explained | screens[1].prose | Name the sums. **SST** $= \sum (y_i - \bar y)^2$ is the total, the flat line's score. **SSE** $= \sum e_i^2... | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[1].canvas | canvas (bars) | correct | data refitted where a figure is printed from it (script B) |
| l3-how-much-explained | screens[1].widget.answer | key 16.9 | correct | recomputed from the printed inputs (script A, B) |
| l3-how-much-explained | screens[1].hints[0].text | Subtract $\bar y = 1$ from each fitted value, then square. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[1].hints[1].text | The fitted values sit $-2.6$, $-1.3$, 0, 1.3 and 2.6 from $\bar y$. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[1].hints[2].text | $6.76 + 1.69 + 0 + 1.69 + 6.76$. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[1].feedback.correct | SSR is 16.9, and $16.9 + 3.1 = 20$. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[1].feedback.generic | Not quite right. Square each fitted value's distance from $\bar y = 1$, then add. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[1].feedback.byKey.raw | You squared the fitted values themselves, getting 21.9. Measure each from $\bar y = 1$ first. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[1].feedback.byKey.gap | That matches SSE. SSR measures the fitted values, not the residuals. | correct | source S-l3 |
| l3-how-much-explained | screens[1].explain.text | The fitted values sit $-2.6$, $-1.3$, 0, 1.3 and 2.6 from $\bar y$, and their squares add to 16.9. So $16.9... | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[1].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l3-how-much-explained | screens[2].prose | Why do the two parts add up exactly? Write each deviation as a fitted part plus a residual, then square and... | correct | source S-l3 |
| l3-how-much-explained | screens[2].canvas | canvas (bars) | correct | data refitted where a figure is printed from it (script B) |
| l3-how-much-explained | screens[2].widget.lines[0].text | $y_i - \bar y = (\hat y_i - \bar y) + e_i$, adding and subtracting $\hat y_i$ | correct | source S-l3 |
| l3-how-much-explained | screens[2].widget.lines[1].text | $\mathrm{SST} = \mathrm{SSR} + \mathrm{SSE} + 2\sum (\hat y_i - \bar y)e_i$, squaring and summing | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[2].widget.lines[2].text | $\sum (\hat y_i - \bar y)e_i = \sum \hat y_i e_i - \bar y\sum e_i$, splitting the cross term | correct | source S-l3 |
| l3-how-much-explained | screens[2].widget.lines[3].text | $\sum \hat y_i e_i = 0$ and $\sum e_i = 0$, since $\mathbf{e}$ is perpendicular to $\hat{\mathbf{y}}$ and t... | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[2].widget.lines[4].text | $\mathrm{SST} = \mathrm{SSR} + \mathrm{SSE}$, as the cross term is 0 | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[2].widget.answer[0] | t1 | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[2].widget.answer[1] | t2 | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[2].widget.answer[2] | t3 | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[2].widget.answer[3] | t4 | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[2].widget.answer[4] | t5 | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[2].hints[0].text | Begin with one day's deviation, before any squaring. | correct | source S-l3 |
| l3-how-much-explained | screens[2].hints[1].text | The whole proof hangs on the cross term vanishing. | correct | source S-l3 |
| l3-how-much-explained | screens[2].hints[2].text | Split, square and sum, expand the cross term, use perpendicularity, conclude. | correct | source S-l3 |
| l3-how-much-explained | screens[2].feedback.correct | The cross term vanishes because the residuals are perpendicular to the fit. | correct | source S-l3 |
| l3-how-much-explained | screens[2].feedback.generic | Not quite right. Start from one deviation, square, then deal with the cross term. | correct | source S-l3 |
| l3-how-much-explained | screens[2].feedback.byKey.t2 | Squaring needs the split from line 1 first. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[2].feedback.byKey.t3 | Splitting the cross term only makes sense once it has appeared, after squaring. | correct | source S-l3 |
| l3-how-much-explained | screens[2].feedback.byKey.t4 | The perpendicularity facts are used on the split cross term. | correct | source S-l3 |
| l3-how-much-explained | screens[2].feedback.byKey.t5 | The conclusion comes last. | correct | source S-l3 |
| l3-how-much-explained | screens[2].explain.text | The cross term vanishes because $\mathbf{e}$ is perpendicular to $\hat{\mathbf{y}}$ and to $\mathbf{1}$. So... | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[3].prose | $R^2$ is the share of the total that the line explains: $$R^2 = \frac{\mathrm{SSR}}{\mathrm{SST}} = 1 - \fr... | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[3].canvas | canvas (bars) | correct | data refitted where a figure is printed from it (script B) |
| l3-how-much-explained | screens[3].widget.answer | key 0.919 | correct | recomputed from the printed inputs (script A, B) |
| l3-how-much-explained | screens[3].widget.wrong[0].value | slip value 0.845 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l3-how-much-explained | screens[3].widget.wrong[1].value | slip value -0.919 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l3-how-much-explained | screens[3].widget.accept | 0.919: $+\sqrt{0.845}$. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[3].hints[0].text | $R^2 = r^2$, so take a square root. Which sign? | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[3].feedback.correct | $r = +\sqrt{0.845} = 0.919$. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[3].feedback.generic | Not quite right. Take the square root of $R^2$, with the sign of the slope. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[3].feedback.byKey.same | $R^2$ is $r$ squared, so $r$ is its square root. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[3].feedback.byKey.negative | The slope is positive, so $r$ is positive too. | correct | source S-l3 |
| l3-how-much-explained | screens[3].explain.text | $r = +\sqrt{0.845} = 0.919$, positive like the slope. $R^2 = r^2$ because $\mathrm{SSR} = b^2 S_{xx} = S_{x... | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[4].prose | Another regression, with only its sums reported: $S_{xx} = 40$, $S_{xy} = -12$ and $S_{yy} = 9$. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[4].canvas | canvas (bars): SST $= S_{yy} = 9$ | correct | data refitted where a figure is printed from it (script B) |
| l3-how-much-explained | screens[4].widget.answer | key 0.4 | correct | recomputed from the printed inputs (script A, B) |
| l3-how-much-explained | screens[4].widget.wrong[0].value | slip value 0.632 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l3-how-much-explained | screens[4].widget.wrong[1].value | slip value -0.632 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l3-how-much-explained | screens[4].widget.wrong[2].value | slip value -0.3 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l3-how-much-explained | screens[4].widget.wrong[3].value | slip value -0.4 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l3-how-much-explained | screens[4].widget.accept | 0.4: $(-12)^2/(40 \times 9)$. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[4].hints[0].text | $R^2 = r^2 = S_{xy}^2/(S_{xx}S_{yy})$. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[4].hints[1].text | SST is $S_{yy} = 9$. SSR is $S_{xy}^2/S_{xx}$. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[4].hints[2].text | $144/360$. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[4].feedback.correct | $144/360 = 0.4$. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[4].feedback.generic | Not quite right. Square $S_{xy}$, then divide by $S_{xx}S_{yy}$. | correct | source S-l3 |
| l3-how-much-explained | screens[4].feedback.byKey.r | That is $\|r\|$. $R^2$ is its square. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[4].feedback.byKey.neg-r | That is $r$, negative like the slope. $R^2$ is its square. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[4].feedback.byKey.slope | That is the slope, $-12/40$. $R^2$ compares sums of squares. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[4].feedback.byKey.neg | $R^2$ is a share of a sum of squares, so it is never negative. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[4].explain.text | $\mathrm{SSR} = S_{xy}^2/S_{xx} = 144/40 = 3.6$, so $R^2 = 3.6/9 = 0.4$ and $\mathrm{SSE} = 5.4$. The negat... | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[4].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l3-how-much-explained | screens[5].prose | Two small datasets, each with its least squares line. On the left the points lie on a line. On the right th... | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[5].canvas | canvas (pair) | correct | data refitted where a figure is printed from it (script B) |
| l3-how-much-explained | screens[5].widget.options[0].text | 1 and 0 | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[5].widget.options[1].text | 1 and 1: both follow a clear pattern | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[5].widget.options[1].why | You scored the U as a perfect pattern. $R^2$ scores straight-line fit only, and the best straight line thro... | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[5].widget.options[2].text | 1, and undefined on the right because the slope is 0 | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[5].widget.options[2].why | A flat fit is allowed. SSR is 0 and SST is 7.2, so $R^2 = 0/7.2 = 0$. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[5].widget.options[3].text | 1 and 0.5, since half the U rises | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[5].widget.options[3].why | You split the U into halves. One line must serve all five points, and the rises and falls cancel. | correct | source S-l3 |
| l3-how-much-explained | screens[5].hints[0].text | On the left, what is SSE? On the right, what is SSR? | correct | source S-l3 |
| l3-how-much-explained | screens[5].hints[1].text | The right-hand line is flat, so every fitted value equals $\bar y$. | correct | source S-l3 |
| l3-how-much-explained | screens[5].hints[2].text | Left: SSE $= 0$, so $R^2 = 1$. Right: SSR $= 0$, so $R^2 = 0$. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[5].feedback.correct | A perfect fit gives 1; a flat fit gives 0. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[5].feedback.generic | Not quite right. Work out SSE on the left and SSR on the right. | correct | source S-l3 |
| l3-how-much-explained | screens[5].feedback.byKey.both-one | You scored the U as a perfect pattern. $R^2$ scores straight-line fit only, and the best straight line thro... | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[5].feedback.byKey.undefined | A flat fit is allowed. SSR is 0 and SST is 7.2, so $R^2 = 0$. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[5].explain.text | On the left every residual is 0, so SSE $= 0$ and $R^2 = 1$. On the right every fitted value is $\bar y$, s... | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[6].prose | A colleague regresses a stock's price on its index's level over 61 days and gets $R^2 = 0.92$. On the same ... | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[6].canvas | canvas (pair) | correct | data refitted where a figure is printed from it (script B) |
| l3-how-much-explained | screens[6].widget.options[0].text | The two $R^2$ values explain different $y$ variables, so they cannot be compared. Prices that drift togethe... | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[6].widget.options[1].text | Nothing: a higher $R^2$ always means a better model | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[6].widget.options[1].why | You compared $R^2$ across two different $y$ variables. Each is a share of its own total, and a shared drift... | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[6].widget.options[2].text | Nothing: the index drives the stock's price, and 0.92 proves it | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[6].widget.options[2].why | You read a high $R^2$ as cause. Two unrelated stocks that both rose over the period would also score high i... | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[6].widget.options[3].text | The price model is better, but only for forecasts a month or more ahead | correct | source S-l3 |
| l3-how-much-explained | screens[6].widget.options[3].why | A high $R^2$ in levels says the two prices drifted together in the past. It says nothing about future moves... | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[6].hints[0].text | What is the $y$ in each regression? | correct | source S-l3 |
| l3-how-much-explained | screens[6].hints[1].text | On the left, most of the spread in price is the slow drift over 61 days. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[6].hints[2].text | $R^2$ is a share of SST, and the two regressions have different SSTs. Tomorrow's question is about the change. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[6].feedback.correct | Different $y$, different total: the two shares are not comparable. | correct | source S-l3 |
| l3-how-much-explained | screens[6].feedback.generic | Not quite right. Ask what each $R^2$ is a share of. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[6].feedback.byKey.better | You compared $R^2$ across two different $y$ variables. Each is a share of its own total, and a shared drift... | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[6].feedback.byKey.cause | You read a high $R^2$ as cause. Two unrelated stocks that both rose over the period would also score high i... | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[6].explain.text | Each $R^2$ is a share of its own SST, and drift makes the SST of price levels large. Tomorrow's forecast is... | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[7].prose | A stock's daily returns have a standard deviation of 2%. Regressed on the market, they give $R^2 = 0.3$. Th... | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[7].canvas | canvas (bars): Total variance $2^2 = 4$ | correct | data refitted where a figure is printed from it (script B) |
| l3-how-much-explained | screens[7].widget.answer | key 1.673 | correct | recomputed from the printed inputs (script A, B) |
| l3-how-much-explained | screens[7].widget.wrong[0].value | slip value 1.4 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l3-how-much-explained | screens[7].widget.wrong[1].value | slip value 0.6 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l3-how-much-explained | screens[7].widget.wrong[2].value | slip value 1.095 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l3-how-much-explained | screens[7].widget.wrong[3].value | slip value 2.8 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l3-how-much-explained | screens[7].widget.wrong[4].value | slip value 0.01673 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l3-how-much-explained | screens[7].widget.accept | 1.67: $\sqrt{0.7 \times 4}$. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[7].hints[0].text | $R^2$ splits the variance, not the standard deviation. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[7].hints[1].text | The stock-specific share of the variance is $1 - R^2 = 0.7$. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[7].hints[2].text | $0.7 \times 4 = 2.8$, then take the square root. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[7].feedback.correct | $\sqrt{2.8} = 1.67$% a day. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[7].feedback.generic | Not quite right. Split the variance, $2^2 = 4$, using $1 - R^2$, then take a square root. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[7].feedback.byKey.vol-share | You took 70% of the standard deviation. $R^2$ splits variance, so take 70% of $2^2 = 4$ and then the square... | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[7].feedback.byKey.r2-vol | That uses the market's share, 0.3, on the standard deviation. The stock-specific share is $1 - R^2$ of the ... | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[7].feedback.byKey.market | That is the market part, $\sqrt{1.2}$. The residuals carry the other 70%. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[7].feedback.byKey.variance | 2.8 is the stock-specific variance. Take its square root. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[7].feedback.byKey.decimal | 0.01673 is 1.673% written as a decimal. The field asks for the number of per cent, so type 1.673 without a ... | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[7].explain.text | The residual variance is $(1 - R^2) \times 2^2 = 2.8$, so its standard deviation is $\sqrt{2.8} = 1.67$%. M... | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[7].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l3-how-much-explained | screens[8].prose | Typical $R^2$ values: a single stock on the market, 0.2 to 0.5; a strong forecast of tomorrow's return, abo... | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[8].canvas | canvas (scatter) | correct | data refitted where a figure is printed from it (script B) |
| l3-how-much-explained | screens[8].widget.answer | key 0.1 | correct | recomputed from the printed inputs (script A, B) |
| l3-how-much-explained | screens[8].widget.wrong[0].value | slip value 0.01 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l3-how-much-explained | screens[8].widget.wrong[1].value | slip value 0.0001 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l3-how-much-explained | screens[8].widget.accept | 0.1: $\sqrt{0.01}$. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[8].hints[0].text | $R^2 = r^2$ with one predictor. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[8].hints[1].text | The two marked days tilt the line up: a low signal then a fall, a high signal then a rise. The slope is pos... | correct | source S-l3 |
| l3-how-much-explained | screens[8].hints[2].text | $r = \sqrt{0.01}$. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[8].feedback.correct | $r = \sqrt{0.01} = 0.1$. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[8].feedback.generic | Not quite right. Take the square root of $R^2$. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[8].feedback.byKey.r2 | 0.01 is $R^2$. The correlation is its square root. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[8].feedback.byKey.sq | You squared $R^2$. Take the square root instead. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | screens[8].explain.text | $r = \sqrt{0.01} = 0.1$, and the cloud looks like noise. Yet traded across hundreds of stocks each day, a c... | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | summary.ideas[0] | SST $= \sum (y_i - \bar y)^2$ splits exactly into SSR $= \sum (\hat y_i - \bar y)^2$ and SSE $= \sum e_i^2$... | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | summary.ideas[1] | $R^2 = 1 - \mathrm{SSE}/\mathrm{SST}$ is the share of the variance explained; with one predictor it is $r^2... | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | summary.ideas[2] | $R^2$ is not a test of the slope, not a cause, and not comparable across different $y$ variables. A tiny $R... | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | summary.formula.tex | R^2 = \dfrac{\mathrm{SSR}}{\mathrm{SST}} = 1 - \dfrac{\mathrm{SSE}}{\mathrm{SST}} = r^2 | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | summary.formula.note | $1 - R^2$ is the stock-specific share of variance in a market regression. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | summary.trap | A high $R^2$ in price levels says the prices drifted together. It is not a forecast, not a cause, and not c... | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | quiz[0].prose | A regression has SST $= 50$ and SSE $= 35$. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | quiz[0].widget.answer | key 0.3 | correct | recomputed from the printed inputs (script A, B) |
| l3-how-much-explained | quiz[0].widget.wrong[0].value | slip value 0.7 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l3-how-much-explained | quiz[0].widget.accept | 0.3: $1 - 35/50$. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | quiz[0].feedback.correct | $1 - 35/50 = 0.3$. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | quiz[0].feedback.generic | Not quite right. Use $R^2 = 1 - \mathrm{SSE}/\mathrm{SST}$. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | quiz[0].feedback.byKey.flip | 0.7 is SSE over SST, the share left unexplained. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | quiz[0].explain.text | $R^2 = 1 - 35/50 = 0.3$. SSR $= 15$ is the explained part, and $15/50$ gives the same 0.3. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | quiz[1].prose | A regression of a bond fund's returns on equity returns has a negative slope and $R^2 = 0.64$. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | quiz[1].widget.options[0].text | $-0.8$ | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | quiz[1].widget.options[1].text | 0.8 | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | quiz[1].widget.options[1].why | You took the square root but dropped the sign. A negative slope means a negative correlation. | correct | source S-l3 |
| l3-how-much-explained | quiz[1].widget.options[2].text | $-0.64$ | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | quiz[1].widget.options[2].why | $-0.64$ is $R^2$ with a sign attached. $r$ is the square root. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | quiz[1].widget.options[3].text | 0.41 | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | quiz[1].widget.options[3].why | You squared $R^2$. Take its square root. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | quiz[1].feedback.correct | $r = -\sqrt{0.64} = -0.8$. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | quiz[1].feedback.generic | Not quite right. Take the square root and give it the sign of the slope. | correct | source S-l3 |
| l3-how-much-explained | quiz[1].explain.text | $\|r\| = \sqrt{0.64} = 0.8$, and the negative slope makes $r = -0.8$. $R^2$ alone cannot tell a rising line... | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | quiz[2].prose | A regression of a stock on the market over just 4 days gives $R^2 = 0.81$. A colleague says this proves the... | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | quiz[2].widget.options[0].text | Four points can give a high $R^2$ by chance. Whether the slope is really non-zero needs a test. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | quiz[2].widget.options[1].text | 0.81 is above 0.5, so the link is proven | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | quiz[2].widget.options[1].why | You treated $R^2$ as a test. With so few points, unrelated data often give high $R^2$ values. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | quiz[2].widget.options[2].text | The stock moves with the market on 81% of days | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | quiz[2].widget.options[2].why | $R^2$ is a share of squared spread, not a share of days. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | quiz[2].widget.options[3].text | The market explains 81% of the stock, so it causes 81% of its moves | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | quiz[2].widget.options[3].why | $R^2$ describes a fit. It says nothing about cause. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | quiz[2].feedback.correct | $R^2$ describes the fit; it does not test the slope. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | quiz[2].feedback.generic | Not quite right. Ask whether 4 random points could give such a fit. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | quiz[2].explain.text | With two unknowns and 4 points, only 2 degrees of freedom are left. Chance alone often gives a high $R^2$. ... | correct | with n = 4 and no relation \|r\| is uniform on (0, 1), so P(R^2 >= 0.81) = 0.10 and P(R^2 >= 0.5) = 0.29 (Casella and Berger 11.3; script part B) |
| l3-how-much-explained | quiz[3].prose | A regression has SST $= 12$ and $R^2 = 0.25$. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | quiz[3].widget.answer | key 9 | correct | recomputed from the printed inputs (script A, B) |
| l3-how-much-explained | quiz[3].widget.wrong[0].value | slip value 3 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l3-how-much-explained | quiz[3].widget.accept | 9: $(1 - 0.25) \times 12$. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | quiz[3].feedback.correct | SSE $= 0.75 \times 12 = 9$. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | quiz[3].feedback.generic | Not quite right. SSE is the unexplained share of SST. | correct | source S-l3 |
| l3-how-much-explained | quiz[3].feedback.byKey.ssr | 3 is SSR, the explained part. SSE is the rest. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l3-how-much-explained | quiz[3].explain.text | SSR $= 0.25 \times 12 = 3$, and SSE $= 12 - 3 = 9$, because the two parts add up to SST. | correct | figures re-run at printed precision (script A, B); source S-l3 |
| l4-reading-residuals | objectives[0] | Plot residuals and spot a bad fit. | correct | source S-l4 |
| l4-reading-residuals | objectives[1] | Tell a missing curve, a funnel, runs in time and a high-leverage point apart. | correct | source S-l4 |
| l4-reading-residuals | screens[0].prose | Eight orders: size in £ millions against slippage in basis points, with the least squares line. $R^2 = 0.97... | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[0].canvas | canvas (scatter): Least squares line, $R^2 = 0.97$ | correct | data refitted where a figure is printed from it (script B) |
| l4-reading-residuals | screens[0].widget.options[0].text | Negative at both ends, positive in the middle | correct | source S-l4 |
| l4-reading-residuals | screens[0].widget.options[1].text | No pattern: the signs alternate at random | correct | source S-l4 |
| l4-reading-residuals | screens[0].widget.options[1].why | You expected noise. In order they run two below, five above, one below. Noise would mix far more. | correct | source S-l4 |
| l4-reading-residuals | screens[0].widget.options[2].text | Positive at both ends, negative in the middle | correct | source S-l4 |
| l4-reading-residuals | screens[0].widget.options[2].why | You have the arch upside down. The smallest and largest orders sit below the line. | correct | source S-l4 |
| l4-reading-residuals | screens[0].widget.options[2].canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l4-reading-residuals | screens[0].widget.options[3].text | Negative for small orders, positive for large ones | correct | source S-l4 |
| l4-reading-residuals | screens[0].widget.options[3].why | The largest order sits below the line. A least squares line never leaves a straight trend in its residuals. | correct | source S-l4 |
| l4-reading-residuals | screens[0].widget.options[3].canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l4-reading-residuals | screens[0].hints[0].text | Go left to right and note whether each point is above or below the line. | correct | source S-l4 |
| l4-reading-residuals | screens[0].hints[1].text | The smallest two orders and the largest one all sit below the line. | correct | source S-l4 |
| l4-reading-residuals | screens[0].feedback.correct | Below, above, below: the points bend away from the line. | correct | source S-l4 |
| l4-reading-residuals | screens[0].feedback.generic | Not quite right. Note above or below for each point, in order of size. | correct | source S-l4 |
| l4-reading-residuals | screens[0].feedback.byKey.random | You expected noise. In order they run two below, five above, one below. Noise would mix far more. | correct | source S-l4 |
| l4-reading-residuals | screens[0].feedback.byKey.u | You have the arch upside down. The smallest and largest orders sit below the line. | correct | source S-l4 |
| l4-reading-residuals | screens[0].explain.text | The two smallest orders and the largest sit below the line, and the middle ones above. The points bend: sli... | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[0].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l4-reading-residuals | screens[1].prose | Plot each residual against $x$ and the bend stands out. This is a **residual plot**: the fitted line become... | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[1].canvas | canvas (scatter) | correct | data refitted where a figure is printed from it (script B) |
| l4-reading-residuals | screens[1].widget.options[0].text | The model is missing a curve: slippage grows more slowly than size, perhaps like $\sqrt{x}$ | correct | source S-l4 |
| l4-reading-residuals | screens[1].widget.options[1].text | The slope is wrong: a steeper line would remove the arch | correct | source S-l4 |
| l4-reading-residuals | screens[1].widget.options[1].why | Tilting the line only adds a straight trend to the residuals. Least squares already chose the best tilt; th... | correct | source S-l4 |
| l4-reading-residuals | screens[1].widget.options[2].text | The spread of the residuals changes with size | correct | source S-l4 |
| l4-reading-residuals | screens[1].widget.options[2].why | The residuals are about the same size throughout. It is their sign that follows a pattern; changing spread ... | correct | source S-l4 |
| l4-reading-residuals | screens[1].widget.options[3].text | Nothing: $R^2 = 0.97$, so the fit is good | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[1].widget.options[3].why | You judged by $R^2$ alone. A high $R^2$ can hide a systematic miss that the residual plot shows at once. | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[1].hints[0].text | If the line had the right shape, would the misses follow a pattern? | correct | source S-l4 |
| l4-reading-residuals | screens[1].hints[1].text | The middle orders are all above the line. | correct | source S-l4 |
| l4-reading-residuals | screens[1].feedback.correct | A pattern in the residuals is a part of $y$ the line could have predicted but did not. | correct | source S-l4 |
| l4-reading-residuals | screens[1].feedback.generic | Not quite right. Ask what kind of model would leave misses that rise and then fall. | correct | source S-l4 |
| l4-reading-residuals | screens[1].feedback.byKey.steeper | Tilting the line only adds a straight trend to the residuals. Least squares already chose the best tilt. | correct | source S-l4 |
| l4-reading-residuals | screens[1].feedback.byKey.fine | You judged by $R^2$ alone. A high $R^2$ can hide a systematic miss that the residual plot shows at once. | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[1].explain.text | The residuals rise and fall with size, so part of the slippage is predictable but missed by the line. A ter... | correct | source S-l4 |
| l4-reading-residuals | screens[2].prose | A desk models each stock's daily traded value, in £ millions, from its size. Here are the residuals plotted... | correct | source S-l4 |
| l4-reading-residuals | screens[2].canvas | canvas (scatter) | correct | data refitted where a figure is printed from it (script B) |
| l4-reading-residuals | screens[2].widget.options[0].text | Their spread grows with the fitted value: a funnel | correct | source S-l4 |
| l4-reading-residuals | screens[2].widget.options[1].text | An arch: the model is missing a curve | correct | source S-l4 |
| l4-reading-residuals | screens[2].widget.options[1].why | The residuals do not rise and fall together. They fan out while the centre of the band stays at 0. | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[2].widget.options[2].text | A downward trend | correct | source S-l4 |
| l4-reading-residuals | screens[2].widget.options[2].why | A least squares fit leaves no straight trend against the fitted values. Look at the spread, not the centre. | correct | source S-l4 |
| l4-reading-residuals | screens[2].widget.options[3].text | No pattern: a shapeless band | correct | source S-l4 |
| l4-reading-residuals | screens[2].widget.options[3].why | Compare the left of the plot with the right: the band is several times wider for large fitted values. | correct | source S-l4 |
| l4-reading-residuals | screens[2].widget.options[3].canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l4-reading-residuals | screens[2].hints[0].text | Compare how far the points stray from 0 on the left and on the right. | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[2].hints[1].text | The two largest misses are both at the right. | correct | source S-l4 |
| l4-reading-residuals | screens[2].feedback.correct | The band widens to the right: the spread of the residuals is not constant. | correct | source S-l4 |
| l4-reading-residuals | screens[2].feedback.generic | Not quite right. Look at the width of the band, not its centre. | correct | source S-l4 |
| l4-reading-residuals | screens[2].feedback.byKey.curve | The residuals do not rise and fall together. They fan out while the centre stays at 0. | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[2].feedback.byKey.fine | Compare the left of the plot with the right: the band is several times wider for large fitted values. | correct | source S-l4 |
| l4-reading-residuals | screens[2].explain.text | The residuals fan out, from about $\pm 0.3$ on the left to about $\pm 2$ on the right. Changing spread is c... | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[2].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l4-reading-residuals | screens[3].prose | For a pairs trade, one stock is regressed on another and the residuals are plotted in date order. Here are ... | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[3].canvas | canvas (scatter) | correct | data refitted where a figure is printed from it (script B) |
| l4-reading-residuals | screens[3].widget.options[0].text | Each day's residual is like the day before's: the residuals are autocorrelated | correct | source S-l4 |
| l4-reading-residuals | screens[3].widget.options[1].text | The variance is changing over time | correct | source S-l4 |
| l4-reading-residuals | screens[3].widget.options[1].why | The swings are about the same size throughout. What stands out is that the signs come in runs. | correct | source S-l4 |
| l4-reading-residuals | screens[3].widget.options[2].text | Nothing: the residuals average 0, as they should | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[3].widget.options[2].why | Averaging 0 is guaranteed whenever there is an intercept, so it tells you nothing. Independent residuals wo... | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[3].widget.options[3].text | The model is missing a curve in $x$ | correct | source S-l4 |
| l4-reading-residuals | screens[3].widget.options[3].why | This plot is against time, not $x$. Runs in time mean neighbouring days share their misses. | correct | source S-l4 |
| l4-reading-residuals | screens[3].hints[0].text | Count how often the residual changes sign. | correct | source S-l4 |
| l4-reading-residuals | screens[3].hints[1].text | Days 1 to 5 are all above 0, days 6 to 11 all below. | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[3].feedback.correct | Neighbouring days share their misses: autocorrelation. | correct | source S-l4 |
| l4-reading-residuals | screens[3].feedback.generic | Not quite right. Think about what long runs of one sign say about neighbouring days. | correct | source S-l4 |
| l4-reading-residuals | screens[3].feedback.byKey.fine | Averaging 0 is guaranteed whenever there is an intercept. Independent residuals would change sign far more ... | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[3].feedback.byKey.funnel | The swings are about the same size throughout. The signs come in runs. | correct | source S-l4 |
| l4-reading-residuals | screens[3].explain.text | The residuals stay positive for 5 days, negative for 6, positive for 5, then negative again. Independent re... | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[3].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l4-reading-residuals | screens[4].prose | Six orders follow a clear line: impact rises about 0.5 bp per £1m. A seventh is a block trade, negotiated o... | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[4].canvas | canvas (scatter) | correct | data refitted where a figure is printed from it (script B) |
| l4-reading-residuals | screens[4].widget.options[0].text | It falls from about 0.48 to about 0: far from the other orders, one point drags the whole line | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[4].widget.options[1].text | It barely changes: one point in seven cannot move least squares far | correct | source S-l4 |
| l4-reading-residuals | screens[4].widget.options[1].why | Try it: at £12m the slope is about 0. A point far from $\bar x$ pulls hard on the tilt. | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[4].widget.options[1].canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l4-reading-residuals | screens[4].widget.options[2].text | It rises, because the block is now a larger order | correct | source S-l4 |
| l4-reading-residuals | screens[4].widget.options[2].why | The block's impact stays at 1.5 bp, far below the line's prediction for £12m. The line tilts down to reach it. | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[4].widget.options[2].canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l4-reading-residuals | screens[4].widget.options[3].text | It changes most with the block at £3.5m, in the middle | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[4].widget.options[3].why | At £3.5m, the six orders' average size, the block lowers the line but leaves the slope at 0.48. | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[4].hints[0].text | Watch the equation as you slide. | correct | source S-l4 |
| l4-reading-residuals | screens[4].hints[1].text | The block sits far below where the line would be at £12m. | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[4].hints[2].text | At £3.5m the slope reads 0.483; at £12m it reads about $-0.008$. | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[4].feedback.correct | One far point turned a clear slope of 0.48 into about 0. | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[4].feedback.generic | Not quite right. Slide the block all the way out and read the slope in the equation. | correct | source S-l4 |
| l4-reading-residuals | screens[4].feedback.byKey.same | Try it: at £12m the slope is about 0. A point far from $\bar x$ pulls hard on the tilt. | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[4].feedback.byKey.rises | The block's impact stays at 1.5 bp, far below the line's prediction for £12m. The line tilts down to reach it. | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[4].explain.text | At £3.5m the block only lowers the line; at £12m the slope falls to about $-0.01$. A point far from $\bar x... | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[4].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l4-reading-residuals | screens[5].prose | Two analysts fit lines to two datasets, each a trading cost against a size. Both report $R^2 = 0.90$. The r... | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[5].canvas | canvas (pair) | correct | data refitted where a figure is printed from it (script B) |
| l4-reading-residuals | screens[5].widget.answer[0] | left | correct | source S-l4 |
| l4-reading-residuals | screens[5].hints[0].text | $R^2$ is the same, so it cannot decide. What else is on the plots? | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[5].hints[1].text | Follow the signs of Fit B's residuals from left to right. | correct | source S-l4 |
| l4-reading-residuals | screens[5].hints[2].text | Fit B runs below, above, below: an arch. Fit A's signs mix at random. | correct | source S-l4 |
| l4-reading-residuals | screens[5].feedback.correct | Fit A: its residuals are shapeless; Fit B's form an arch. | correct | source S-l4 |
| l4-reading-residuals | screens[5].feedback.generic | Not quite right. Read each plot's residual signs in order of size. | correct | source S-l4 |
| l4-reading-residuals | screens[5].feedback.byKey.right | You trusted Fit B's $R^2$. Its residuals run negative, positive, then negative: an arch. It will miss syste... | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[5].explain.text | Fit A's residuals change sign at random; Fit B's form an arch, so its line is the wrong shape. Equal $R^2$ ... | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[5].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l4-reading-residuals | screens[6].prose | Two facts hold for every least squares line with an intercept, however bad the fit. They come from the two ... | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[6].widget.lines[0].text | $\partial S/\partial a = -2\sum e_i = 0$, so $\sum e_i = 0$ | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[6].widget.lines[1].text | $\partial S/\partial b = -2\sum x_i e_i = 0$, so $\sum x_i e_i = 0$ | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[6].widget.lines[2].text | $\sum (x_i - \bar x)e_i = \sum x_i e_i - \bar x\sum e_i = 0$, expanding and using both | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[6].widget.lines[3].text | $\operatorname{Cov}(x, e) = 0$, dividing by $n - 1$, as $e$ has mean 0 | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[6].widget.answer[0] | r1 | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[6].widget.answer[1] | r2 | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[6].widget.answer[2] | r3 | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[6].widget.answer[3] | r4 | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[6].widget.same[0][0] | r1 | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[6].widget.same[0][1] | r2 | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[6].hints[0].text | The two conditions come first, in either order. | correct | source S-l4 |
| l4-reading-residuals | screens[6].hints[1].text | Expanding $\sum (x_i - \bar x)e_i$ needs both sums. | correct | source S-l4 |
| l4-reading-residuals | screens[6].hints[2].text | Conditions, expand, then divide by $n - 1$. | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[6].feedback.correct | Mean 0 and no correlation with $x$, for every fit with an intercept. | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[6].feedback.generic | Not quite right. State both conditions, then expand the centred sum. | correct | source S-l4 |
| l4-reading-residuals | screens[6].feedback.byKey.r3 | Expanding uses both $\sum e_i = 0$ and $\sum x_i e_i = 0$, so it comes after them. | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[6].feedback.byKey.r4 | The covariance is the last step. | correct | source S-l4 |
| l4-reading-residuals | screens[6].explain.text | So residuals always average 0 and never trend with $x$: a residual plot cannot show a straight-line trend. ... | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[7].prose | A stock's beta is fitted on 22 days of a month that turned into a crisis: $\hat\beta = 1.10$ with $R^2 = 0.... | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[7].canvas | canvas (scatter) | correct | data refitted where a figure is printed from it (script B) |
| l4-reading-residuals | screens[7].widget.options[0].text | The usual standard error of beta: it assumes the same spread every day, and the big days are far noisier | correct | source S-l4 |
| l4-reading-residuals | screens[7].widget.options[1].text | The value of beta itself: a funnel biases the slope | correct | source S-l4 |
| l4-reading-residuals | screens[7].widget.options[1].why | A funnel leaves the slope estimate fair. What goes wrong is its stated precision; level 3 corrects it. | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[7].widget.options[2].text | Nothing: $R^2 = 0.93$ is excellent | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[7].widget.options[2].why | You judged by $R^2$ alone. The crisis days dominate both the fit and its errors. | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[7].widget.options[3].text | The shape of the line: the funnel means a missing curve | correct | source S-l4 |
| l4-reading-residuals | screens[7].widget.options[3].why | The residuals are centred on 0 at every size of move; only their spread grows. A missing curve would bend t... | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[7].hints[0].text | Compare the residuals on calm days, near 0, with those on big days. | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[7].hints[1].text | The biggest residuals are all on days the market moved 3% or more. | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[7].feedback.correct | A funnel: the slope is fair, its usual precision is not. | correct | source S-l4 |
| l4-reading-residuals | screens[7].feedback.generic | Not quite right. Ask what changes across the plot: the centre or the spread. | correct | source S-l4 |
| l4-reading-residuals | screens[7].feedback.byKey.beta | A funnel leaves the slope estimate fair. What goes wrong is its stated precision. | correct | source S-l4 |
| l4-reading-residuals | screens[7].feedback.byKey.r2 | You judged by $R^2$ alone. The crisis days dominate both the fit and its errors. | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[7].explain.text | Residuals are about $\pm 0.2$% on calm days and up to $\pm 1.7$% on crisis days: a funnel. The slope is sti... | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[7].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l4-reading-residuals | screens[8].prose | Now check the two facts in code, on the slippage orders from the start of the lesson. In numpy, `np.mean(e)... | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[8].widget.tests | code widget: 7 hidden tests, model solution, starter | correct | solution passes, starter fails, each mutant first fails the test whose line names it (script D) |
| l4-reading-residuals | screens[8].widget.how | Check runs 7 hidden tests. They check residuals rounded to 4 or 6 places, and a count of positive residuals... | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[8].hints[0].text | The slope is $S_{xy}/S_{xx}$ from lesson 2. | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[8].hints[1].text | `np.sum((x - x.mean()) * (y - y.mean()))` is $S_{xy}$. | correct | source S-l4 |
| l4-reading-residuals | screens[8].hints[2].text | `b = np.sum((x - x.mean()) * (y - y.mean())) / np.sum((x - x.mean())**2)` and `a = y.mean() - b * x.mean()`. | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[8].feedback.correct | Mean 0 and correlation 0, yet five of the eight residuals are positive, all in the middle: the arch. | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[8].feedback.generic | Some tests failed. For the points $(0, 1)$, $(1, 3)$, $(2, 2)$ the residuals are $-0.5$, 1 and $-0.5$. | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[8].feedback.byKey.test-1 | For $(0, 1)$, $(1, 3)$, $(2, 2)$ the line is $1.5 + 0.5x$, so the residuals are $-0.5$, 1 and $-0.5$. If a ... | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | screens[8].feedback.byKey.error | Your code did not load, so no test ran. Check for a missing bracket, colon or indent, or a failing line out... | correct | source S-l4 |
| l4-reading-residuals | screens[8].explain.text | Both checks pass for any least squares fit with an intercept, so they can never reveal a bad fit. The arch ... | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | summary.ideas[0] | Plot residuals against $x$, the fitted values or time. A good fit leaves a shapeless band around 0. | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | summary.ideas[1] | An arch means a missing curve; a funnel means changing variance (heteroscedasticity); runs in time mean aut... | correct | source S-l4 |
| l4-reading-residuals | summary.ideas[2] | With an intercept, residuals always sum to 0 and are uncorrelated with $x$, so those checks never reveal a ... | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | summary.formula.tex | \sum_i e_i = 0, \qquad \sum_i x_i e_i = 0 | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | summary.formula.note | Both follow from setting $\partial S/\partial a$ and $\partial S/\partial b$ to 0. | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | summary.trap | Equal $R^2$ values can hide a wrong shape: judge a fit by its residual plot. Never delete a point just beca... | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | quiz[0].prose | In a residual plot against the fitted values, the residuals spread wider and wider as the fitted value grow... | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | quiz[0].widget.options[0].text | Heteroscedasticity: the variance of the residuals changes | correct | source S-l4 |
| l4-reading-residuals | quiz[0].widget.options[1].text | Autocorrelation | correct | source S-l4 |
| l4-reading-residuals | quiz[0].widget.options[1].why | Autocorrelation is about neighbouring residuals in time sharing a sign, not a widening spread. | correct | source S-l4 |
| l4-reading-residuals | quiz[0].widget.options[2].text | A missing nonlinear term | correct | source S-l4 |
| l4-reading-residuals | quiz[0].widget.options[2].why | A missing curve moves the centre of the residuals up and down. Here only the spread changes. | correct | source S-l4 |
| l4-reading-residuals | quiz[0].widget.options[3].text | High leverage | correct | source S-l4 |
| l4-reading-residuals | quiz[0].widget.options[3].why | Leverage is about one point far from $\bar x$, not the spread of all the residuals. | correct | source S-l4 |
| l4-reading-residuals | quiz[0].feedback.correct | A funnel means heteroscedasticity. | correct | source S-l4 |
| l4-reading-residuals | quiz[0].feedback.generic | Not quite right. Ask what is changing across the plot. | correct | source S-l4 |
| l4-reading-residuals | quiz[0].explain.text | Spread that changes with the fitted value is heteroscedasticity. The slope can still be fair, but its usual... | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | quiz[1].prose | A least squares line with an intercept is fitted to five points. Four of the residuals are 0.4, $-0.3$, 0.1... | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | quiz[1].widget.answer | key -0.7 | correct | recomputed from the printed inputs (script A, B) |
| l4-reading-residuals | quiz[1].widget.wrong[0].value | slip value 0.7 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l4-reading-residuals | quiz[1].widget.wrong[1].value | slip value 0 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l4-reading-residuals | quiz[1].widget.accept | $-0.7$: the five must sum to 0. | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | quiz[1].feedback.correct | The residuals sum to 0, so the fifth is $-0.7$. | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | quiz[1].feedback.generic | Not quite right. With an intercept the residuals always sum to 0. | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | quiz[1].feedback.byKey.flip | You took the sum of the four, 0.7. The fifth must cancel it. | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | quiz[1].feedback.byKey.zero | The residuals sum to 0 as a group; any one of them can be non-zero. | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | quiz[1].explain.text | The four add to $0.4 - 0.3 + 0.1 + 0.5 = 0.7$. With an intercept $\sum e_i = 0$, so the fifth is $-0.7$. | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | quiz[2].prose | A beta regression over a year includes one crash day. With it, beta is 1.2; without it, 0.9. A colleague de... | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | quiz[2].widget.options[0].text | Keep it unless it is a data error, and report the fit with and without it. Beta matters most on crash days | correct | source S-l4 |
| l4-reading-residuals | quiz[2].widget.options[1].text | Delete it: one day out of 250 is just noise | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | quiz[2].widget.options[1].why | You deleted a point because it was inconvenient. A crash is a real day, and the hedge must work on such days. | correct | source S-l4 |
| l4-reading-residuals | quiz[2].widget.options[2].text | Keep whichever version has the higher $R^2$ | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | quiz[2].widget.options[2].why | $R^2$ cannot judge which data belong in the model. Deleting the day changes the total it is a share of. | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | quiz[2].widget.options[3].text | Replace the crash day's return with the average return | correct | source S-l4 |
| l4-reading-residuals | quiz[2].widget.options[3].why | That invents data. It hides exactly the day a risk model most needs to see. | correct | source S-l4 |
| l4-reading-residuals | quiz[2].feedback.correct | Check it, keep it if real, and show its influence. | correct | source S-l4 |
| l4-reading-residuals | quiz[2].feedback.generic | Not quite right. Ask whether the crash day is an error or a real day. | correct | source S-l4 |
| l4-reading-residuals | quiz[2].explain.text | An influential point should be checked, not deleted because it moves the answer. If it is real, show the fi... | correct | source S-l4 |
| l4-reading-residuals | quiz[3].prose | Five orders have sizes £1m, £2m, £3m, £4m and £10m. One order's recorded slippage turns out to be 1 bp too ... | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | quiz[3].widget.options[0].text | The £10m order | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | quiz[3].widget.options[1].text | The £3m order, in the middle | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | quiz[3].widget.options[1].why | The mean size is £4m, so the £3m order is near it. Points near $\bar x$ move the line up or down, hardly ti... | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | quiz[3].widget.options[2].text | The £1m order, the smallest | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | quiz[3].widget.options[2].why | The £1m order is £3m from the mean of £4m; the £10m order is £6m away. | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | quiz[3].widget.options[3].text | All the same: each is one point in five | correct | source S-l4 |
| l4-reading-residuals | quiz[3].widget.options[3].why | Least squares weights each point's pull on the slope by its distance from $\bar x$. | correct | source S-l4 |
| l4-reading-residuals | quiz[3].feedback.correct | £10m is furthest from the mean size of £4m. | correct | figures re-run at printed precision (script A, B); source S-l4 |
| l4-reading-residuals | quiz[3].feedback.generic | Not quite right. Find the mean size, then the order furthest from it. | correct | source S-l4 |
| l4-reading-residuals | quiz[3].explain.text | The mean size is £4m. An error in $y_k$ changes the slope by $(x_k - \bar x)/S_{xx}$ times the error. So th... | correct | figures re-run at printed precision (script A, B); source S-l4 |
| review-1 | items[0].prose | A fitted line for a stock on the market is $\hat y = 0.2 + 0.9x$, both in per cent. One day the market rose... | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[0].widget.answer | key -0.75 | correct | recomputed from the printed inputs (script A, B) |
| review-1 | items[0].widget.wrong[0].value | slip value 0.75 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-1 | items[0].widget.wrong[1].value | slip value 1.55 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-1 | items[0].widget.wrong[2].value | slip value -0.0075 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-1 | items[0].widget.accept | $-0.75$: $0.8 - (0.2 + 0.9 \times 1.5)$. | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[0].feedback.correct | $0.8 - 1.55 = -0.75$. | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[0].feedback.generic | Not quite right. Predict first, then take actual minus predicted. | correct | source S-review-1 |
| review-1 | items[0].feedback.byKey.flipped | You took predicted minus actual. The stock did worse than predicted, so the residual is negative. | correct | source S-review-1 |
| review-1 | items[0].feedback.byKey.prediction | 1.55 is the prediction. Subtract it from the actual 0.8. | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[0].feedback.byKey.decimal | -0.0075 is -0.75% written as a decimal. The field asks for the number of per cent, so type -0.75 without a ... | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[0].explain.text | The line predicts $0.2 + 1.35 = 1.55$%. The stock made 0.8%, so the residual is $-0.75$: it lagged what the... | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[1].prose | Four days of a stock's returns: 2%, $-1$%, 0% and 3%. We fit the best flat line $\hat y = a$ by least squares. | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[1].widget.answer | key 10 | correct | recomputed from the printed inputs (script A, B) |
| review-1 | items[1].widget.wrong[0].value | slip value 0 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-1 | items[1].widget.wrong[1].value | slip value 6 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-1 | items[1].widget.wrong[2].value | slip value 14 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-1 | items[1].widget.accept | 10: the line is $\hat y = \bar y = 1$. | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[1].feedback.correct | $\bar y = 1$, and $1 + 4 + 1 + 4 = 10$. | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[1].feedback.generic | Not quite right. The best flat line is the mean; square each miss from it. | correct | source S-review-1 |
| review-1 | items[1].feedback.byKey.sum | 0 is the plain sum of residuals about the mean. Square them before adding. | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[1].feedback.byKey.abs | 6 adds the absolute residuals. Square them instead. | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[1].feedback.byKey.zero | You squared the returns themselves. Subtract the mean, 1, first. | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[1].explain.text | Setting $S'(a) = 0$ gives $a = \bar y = 1$. The residuals are $1, -2, -1, 2$, and their squares add to 10. ... | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[2].prose | A stock has correlation 0.8 with the market. Its daily standard deviation is 1.5%, the market's 1.0%. | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[2].widget.answer | key 1.2 | correct | recomputed from the printed inputs (script A, B) |
| review-1 | items[2].widget.wrong[0].value | slip value 1.5 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-1 | items[2].widget.wrong[1].value | slip value 0.5333 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-1 | items[2].widget.wrong[2].value | slip value 0.8 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-1 | items[2].widget.accept | 1.2: $0.8 \times 1.5/1.0$. | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[2].feedback.correct | $0.8 \times 1.5 = 1.2$. | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[2].feedback.generic | Not quite right. Use $b = r\,s_y/s_x$ with the stock as $y$. | correct | source S-review-1 |
| review-1 | items[2].feedback.byKey.no-r | You left out $r$. The ratio of spreads is the slope only when $r = 1$. | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[2].feedback.byKey.swapped | You put the market's spread on top. The stock is $y$, so its spread goes on top. | correct | source S-review-1 |
| review-1 | items[2].feedback.byKey.r | $r$ alone ignores that the stock is more volatile than the market. | correct | source S-review-1 |
| review-1 | items[2].explain.text | $b = r\,s_y/s_x = 0.8 \times 1.5/1.0 = 1.2$. The correlation scales the ratio of spreads down from 1.5. | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[3].prose | For two return series, $\bar x = 0.4$, $\bar y = 0.7$, $\operatorname{Cov}(x, y) = 0.9$ and $\operatorname{... | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[3].widget.answer | key 0.1 | correct | recomputed from the printed inputs (script A, B) |
| review-1 | items[3].widget.wrong[0].value | slip value 1.3 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-1 | items[3].widget.wrong[1].value | slip value -0.1 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-1 | items[3].widget.wrong[2].value | slip value 0.7 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-1 | items[3].widget.accept | 0.1: $b = 1.5$, then $0.7 - 1.5 \times 0.4$. | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[3].feedback.correct | $b = 1.5$ and $a = 0.7 - 0.6 = 0.1$. | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[3].feedback.generic | Not quite right. Find $b = \operatorname{Cov}/\operatorname{Var}(x)$, then $a = \bar y - b\bar x$. | correct | source S-review-1 |
| review-1 | items[3].feedback.byKey.added | You added $b\bar x$ to $\bar y$. The intercept is $\bar y - b\bar x$. | correct | source S-review-1 |
| review-1 | items[3].feedback.byKey.sign | You computed $b\bar x - \bar y$. Reverse it. | correct | source S-review-1 |
| review-1 | items[3].feedback.byKey.no-b | $\bar y$ is the height at $\bar x$, not at 0. | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[3].explain.text | $b = 0.9/0.6 = 1.5$. The line passes through $(0.4, 0.7)$, so $a = 0.7 - 1.5 \times 0.4 = 0.1$. | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[4].prose | A regression has explained sum of squares SSR $= 24$ and residual sum of squares SSE $= 8$. | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[4].widget.answer | key 0.75 | correct | recomputed from the printed inputs (script A, B) |
| review-1 | items[4].widget.wrong[0].value | slip value 0.25 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-1 | items[4].widget.wrong[1].value | slip value 3 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-1 | items[4].widget.wrong[2].value | slip value 0.6667 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-1 | items[4].widget.accept | 0.75: $24/(24 + 8)$. | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[4].feedback.correct | SST $= 32$, so $R^2 = 24/32 = 0.75$. | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[4].feedback.generic | Not quite right. First add the parts to get SST. | correct | source S-review-1 |
| review-1 | items[4].feedback.byKey.flip | 0.25 is SSE over SST, the unexplained share. | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[4].feedback.byKey.ratio | You divided SSR by SSE. $R^2$ divides by the total, SST. | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[4].feedback.byKey.wrong-base | You used $1 - 8/24$. The denominator is SST $= 32$, not SSR. | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[4].explain.text | The parts add to SST $= 24 + 8 = 32$. So $R^2 = 24/32 = 0.75$, and equally $1 - 8/32$. | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[5].prose | A stock's daily returns have a standard deviation of 3%. Its regression on the market gives $R^2 = 0.36$. | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[5].widget.answer | key 2.4 | correct | recomputed from the printed inputs (script A, B) |
| review-1 | items[5].widget.wrong[0].value | slip value 1.92 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-1 | items[5].widget.wrong[1].value | slip value 1.8 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-1 | items[5].widget.wrong[2].value | slip value 5.76 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-1 | items[5].widget.wrong[3].value | slip value 0.024 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-1 | items[5].widget.accept | 2.4: $\sqrt{0.64 \times 9}$. | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[5].feedback.correct | $\sqrt{0.64 \times 9} = 2.4$%. | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[5].feedback.generic | Not quite right. Split the variance with $1 - R^2$, then take a square root. | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[5].feedback.byKey.vol-share | You scaled the standard deviation by 0.64. $R^2$ splits the variance, $3^2 = 9$. | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[5].feedback.byKey.market | 1.8% is the market part, $\sqrt{0.36 \times 9}$. | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[5].feedback.byKey.variance | 5.76 is the stock-specific variance. Take its square root. | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[5].feedback.byKey.decimal | 0.024 is 2.4% written as a decimal. The field asks for the number of per cent, so type 2.4 without a % sign. | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[5].explain.text | The residual variance is $(1 - 0.36) \times 9 = 5.76$, so its standard deviation is 2.4%. The market part i... | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[6].prose | A regression of a cost on order size leaves these residuals, plotted against size. | correct | source S-review-1 |
| review-1 | items[6].canvas | canvas (scatter) | correct | data refitted where a figure is printed from it (script B) |
| review-1 | items[6].widget.options[0].text | The model is missing a curve: costs rise faster than a straight line allows at both ends | imprecise | a U of residuals means costs sit above the line at both ends; at the small end a convex curve rises more slowly than the line, not faster. Finding 5 |
| review-1 | items[6].widget.options[1].text | The variance of the residuals changes with size | correct | source S-review-1 |
| review-1 | items[6].widget.options[1].why | The band is no wider at one end than the other. It is the centre that bends. | correct | source S-review-1 |
| review-1 | items[6].widget.options[2].text | The residuals are autocorrelated in time | correct | source S-review-1 |
| review-1 | items[6].widget.options[2].why | This plot is against size, not time. A U against $x$ means the shape of the model is wrong. | correct | source S-review-1 |
| review-1 | items[6].widget.options[3].text | Nothing: the residuals sum to 0 and are uncorrelated with size | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[6].widget.options[3].why | Those two facts hold for every least squares fit with an intercept, so they say nothing about this one. | correct | source S-review-1 |
| review-1 | items[6].feedback.correct | A U in the residuals means a missing nonlinear term. | correct | source S-review-1 |
| review-1 | items[6].feedback.generic | Not quite right. Ask what kind of model would leave misses shaped like this. | correct | source S-review-1 |
| review-1 | items[6].explain.text | Both ends are above 0 and the middle below: a U. A straight line cannot follow the curve, so a term such as... | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[7].prose | A least squares line with an intercept is fitted to five days with $x = 1, 2, 3, 4, 5$. Three residuals are... | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[7].widget.answer | key -0.35 | correct | recomputed from the printed inputs (script A, B) |
| review-1 | items[7].widget.wrong[0].value | slip value 0.35 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-1 | items[7].widget.wrong[1].value | slip value -0.3 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-1 | items[7].widget.accept | $-0.35$, with $e_3 = 0.05$. | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[7].feedback.correct | $e_5 = -0.35$, and then $e_3 = 0.05$. | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[7].feedback.generic | Not quite right. Use both facts: $\sum e_i = 0$ and $\sum x_i e_i = 0$. | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[7].feedback.byKey.flip | You have the right size but the wrong sign. Check $\sum x_i e_i = 0$ again. | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[7].feedback.byKey.sum-only | You used only $\sum e_i = 0$, which leaves two unknowns. Add $\sum x_i e_i = 0$. | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| review-1 | items[7].explain.text | $\sum e_i = 0$ gives $e_3 + e_5 = -0.3$. $\sum x_i e_i = 0$ gives $0.2 - 1.0 + 3e_3 + 2.4 + 5e_5 = 0$, so $... | correct | figures re-run at printed precision (script A, B); source S-review-1 |
| homework-1 | items[0].prose | Four days of market ($x$) and stock ($y$) returns, in per cent. The means are $\bar x = 1$ and $\bar y = 1$. | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[0].widget.columns[0] | Day | correct | source S-homework-1 |
| homework-1 | items[0].widget.columns[1] | $x$ | correct | source S-homework-1 |
| homework-1 | items[0].widget.columns[2] | $y$ | correct | source S-homework-1 |
| homework-1 | items[0].widget.columns[3] | $(x - \bar x)(y - \bar y)$ | correct | source S-homework-1 |
| homework-1 | items[0].widget.columns[4] | $(x - \bar x)^2$ | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[0].widget.rows[0][0] | 1 | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[0].widget.rows[0][1] | -1 | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[0].widget.rows[0][2] | -1.5 | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[0].widget.rows[0][3].answer | key 5.0 | correct | recomputed from the printed inputs (script A, B) |
| homework-1 | items[0].widget.rows[0][4].answer | key 4 | correct | recomputed from the printed inputs (script A, B) |
| homework-1 | items[0].widget.rows[1][0] | 2 | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[0].widget.rows[1][1] | 0 | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[0].widget.rows[1][2] | 0.5 | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[0].widget.rows[1][3].answer | key 0.5 | correct | recomputed from the printed inputs (script A, B) |
| homework-1 | items[0].widget.rows[1][4].answer | key 1 | correct | recomputed from the printed inputs (script A, B) |
| homework-1 | items[0].widget.rows[2][0] | 3 | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[0].widget.rows[2][1] | 2 | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[0].widget.rows[2][2] | 1.5 | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[0].widget.rows[2][3].answer | key 0.5 | correct | recomputed from the printed inputs (script A, B) |
| homework-1 | items[0].widget.rows[2][4].answer | key 1 | correct | recomputed from the printed inputs (script A, B) |
| homework-1 | items[0].widget.rows[3][0] | 4 | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[0].widget.rows[3][1] | 3 | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[0].widget.rows[3][2] | 3.5 | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[0].widget.rows[3][3].answer | key 5.0 | correct | recomputed from the printed inputs (script A, B) |
| homework-1 | items[0].widget.rows[3][4].answer | key 4 | correct | recomputed from the printed inputs (script A, B) |
| homework-1 | items[0].widget.rows[4][0] | Sum | correct | source S-homework-1 |
| homework-1 | items[0].widget.rows[4][1] |  | correct | source S-homework-1 |
| homework-1 | items[0].widget.rows[4][2] |  | correct | source S-homework-1 |
| homework-1 | items[0].widget.rows[4][3].answer | key 11 | correct | recomputed from the printed inputs (script A, B) |
| homework-1 | items[0].widget.rows[4][4].answer | key 10 | correct | recomputed from the printed inputs (script A, B) |
| homework-1 | items[0].widget.rows[5][0] | Slope $b$ | correct | source S-homework-1 |
| homework-1 | items[0].widget.rows[5][1] |  | correct | source S-homework-1 |
| homework-1 | items[0].widget.rows[5][2] |  | correct | source S-homework-1 |
| homework-1 | items[0].widget.rows[5][3].answer | key 1.1 | correct | recomputed from the printed inputs (script A, B) |
| homework-1 | items[0].widget.rows[5][4] |  | correct | source S-homework-1 |
| homework-1 | items[0].widget.rows[6][0] | Intercept $a$ | correct | source S-homework-1 |
| homework-1 | items[0].widget.rows[6][1] |  | correct | source S-homework-1 |
| homework-1 | items[0].widget.rows[6][2] |  | correct | source S-homework-1 |
| homework-1 | items[0].widget.rows[6][3].answer | key -0.1 | correct | recomputed from the printed inputs (script A, B) |
| homework-1 | items[0].widget.rows[6][4] |  | correct | source S-homework-1 |
| homework-1 | items[0].feedback.correct | $S_{xy} = 11$, $S_{xx} = 10$, so $b = 1.1$ and $a = -0.1$. | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[0].feedback.generic | Not quite right. Deviations are each value minus 1; keep their signs when you multiply. | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[0].explain.text | The deviations are $(-2, -1, 1, 2)$ and $(-2.5, -0.5, 0.5, 2.5)$. The products add to $5 + 0.5 + 0.5 + 5 = ... | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[1].prose | Sometimes a line is forced through the origin, $\hat y = bx$, with no intercept. Derive its least squares s... | correct | source S-homework-1 |
| homework-1 | items[1].widget.lines[0].text | $S(b) = \sum_i (y_i - bx_i)^2$, the score with no intercept | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[1].widget.lines[1].text | $S'(b) = -2\sum_i x_i(y_i - bx_i)$, by the chain rule on each square | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[1].widget.lines[2].text | $\sum_i x_i y_i - b\sum_i x_i^2 = 0$, setting the derivative to 0 and expanding | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[1].widget.lines[3].text | $b = \sum_i x_i y_i \big/ \sum_i x_i^2$, dividing by $\sum_i x_i^2$ | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[1].widget.answer[0] | o1 | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[1].widget.answer[1] | o2 | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[1].widget.answer[2] | o3 | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[1].widget.answer[3] | o4 | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[1].feedback.correct | Raw cross-products over raw squares, with no centring. | correct | source S-homework-1 |
| homework-1 | items[1].feedback.generic | Not quite right. Write the score, differentiate, set to 0, then solve. | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[1].feedback.byKey.o3 | Setting to 0 needs the derivative first. | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[1].feedback.byKey.o4 | Solving for $b$ is the last step. | correct | source S-homework-1 |
| homework-1 | items[1].explain.text | Only one condition exists, $\partial S/\partial b = 0$, so only $\sum x_i e_i = 0$ holds and the residuals ... | correct | sum xy / sum x^2 = S_xy/S_xx iff xbar (ybar - b xbar) = 0, i.e. xbar = 0 or the fitted intercept is 0 (derivation) |
| homework-1 | items[2].prose | The slope of $y$ on $x$ is 0.8. The slope of $x$ on $y$, from the same data, is 0.5. | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[2].widget.answer | key 0.4 | correct | recomputed from the printed inputs (script A, B) |
| homework-1 | items[2].widget.wrong[0].value | slip value 1.6 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| homework-1 | items[2].widget.wrong[1].value | slip value 0.6325 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| homework-1 | items[2].widget.wrong[2].value | slip value 0.8 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| homework-1 | items[2].widget.accept | 0.4: $b \times d = r^2$. | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[2].feedback.correct | $0.8 \times 0.5 = 0.4$. | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[2].feedback.generic | Not quite right. Write both slopes in terms of $S_{xy}$, $S_{xx}$ and $S_{yy}$ and multiply them. | correct | source S-homework-1 |
| homework-1 | items[2].feedback.byKey.ratio | You divided the slopes. Their product is $S_{xy}^2/(S_{xx}S_{yy}) = r^2$. | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[2].feedback.byKey.sqrt | That is $r$. $R^2$ is the product of the slopes itself. | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[2].feedback.byKey.one | One slope alone depends on the units. The product of both is unit-free. | correct | source S-homework-1 |
| homework-1 | items[2].explain.text | $b = S_{xy}/S_{xx}$ and $d = S_{xy}/S_{yy}$, so $bd = S_{xy}^2/(S_{xx}S_{yy}) = r^2 = R^2$. Here $R^2 = 0.4... | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[3].prose | An airline will buy £20m of jet fuel and hedges with heating oil futures, which trade more freely. Daily % ... | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[3].widget.answer | key 15400000 | correct | recomputed from the printed inputs (script A, B) |
| homework-1 | items[3].widget.wrong[0].value | slip value 17500000 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| homework-1 | items[3].widget.wrong[1].value | slip value 20114286 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| homework-1 | items[3].widget.wrong[2].value | slip value 20000000 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| homework-1 | items[3].widget.accept | £15,400,000: $h = 0.88 \times 2.1/2.4 = 0.77$. | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[3].feedback.correct | $h = 0.77$, so buy £15.4m of futures. | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[3].feedback.generic | Not quite right. The hedge ratio is the slope of jet fuel on heating oil: $\rho\,s_{jet}/s_{HO}$. | correct | source S-homework-1 |
| homework-1 | items[3].feedback.byKey.no-rho | You used the ratio of volatilities without the correlation. That over-hedges whenever $\rho < 1$. | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[3].feedback.byKey.swapped | You put heating oil's volatility on top. Jet fuel is the $y$ being hedged. | correct | source S-homework-1 |
| homework-1 | items[3].feedback.byKey.one | £20m assumes the two move one for one. | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[3].explain.text | $h = 0.88 \times 2.1/2.4 = 0.77$, so the airline buys £15.4m. The hedge removes $\rho^2 = 77.4$% of the var... | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[4].prose | Statements about $R^2$ for a regression of $y$ on one predictor $x$ with an intercept. | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[4].widget.options[0].text | $R^2 = 1 - \mathrm{SSE}/\mathrm{SST}$ | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[4].widget.options[1].text | $R^2 = r^2$, the squared correlation of $x$ and $y$ | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[4].widget.options[2].text | A high $R^2$ shows that $x$ causes $y$ | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[4].widget.options[2].why | $R^2$ measures fit. Two series that drift together score high without any causal link. | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[4].widget.options[3].text | An $R^2$ on price levels can be compared with one on returns | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[4].widget.options[3].why | Each $R^2$ is a share of its own SST; different $y$ variables have different totals. | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[4].widget.options[4].text | $R^2 = 0$ means $x$ and $y$ are unrelated | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[4].widget.options[4].why | $R^2 = 0$ rules out a straight-line relation only. A U shape can give $R^2 = 0$. | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[4].widget.options[5].text | A high $R^2$ shows the slope is significantly different from 0 | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[4].widget.options[5].why | Significance needs a standard error and a test. With few points a high $R^2$ can be luck. | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[4].feedback.correct | Only the definition and $R^2 = r^2$ hold. | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[4].feedback.generic | Not quite right. Test each statement against a counter-example from level 1. | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[4].explain.text | $R^2$ is defined as $1 - \mathrm{SSE}/\mathrm{SST}$ and equals $r^2$ with one predictor. It is not a cause,... | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[5].prose | Write a line-fitting function in pure Python, no packages needed. It returns the intercept, the slope and $... | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[5].widget.tests | code widget: 7 hidden tests, model solution, starter | correct | solution passes, starter fails, each mutant first fails the test whose line names it (script D) |
| homework-1 | items[5].widget.how | Check runs 7 hidden tests: six fits rounded to 6 places, and one call that must raise `ValueError`. That ca... | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[5].feedback.correct | All seven tests pass, the vertical column included. | correct | source S-homework-1 |
| homework-1 | items[5].feedback.generic | Some tests failed. For $x = (-1, 0, 1, 2, 3)$ and $y = (-2, 0, 2, 1, 4)$ the answer is $(-0.3, 1.3, 0.845)$... | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[5].feedback.byKey.test-7 | With every $x$ equal, $S_{xx} = 0$. Check for it and raise `ValueError` before dividing. | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[5].feedback.byKey.error | Your code did not load, so no test ran. Check for a missing bracket, colon or indent, or a failing line out... | correct | source S-homework-1 |
| homework-1 | items[5].explain.text | Compute $S_{xx}$ first and refuse a column of points, where every slope fits equally well. Then $b = S_{xy}... | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[6].prompt | Six days of market ($x$) and stock ($y$) returns, in per cent. Day 6 was a 6% market rally. Days 1 to 6: ma... | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[6].model | **(a) Fit.** $\bar x = 6/6 = 1$ and $\bar y = 3/6 = 0.5$. The $x$ deviations are $-3, -2, -1, 0, 1, 5$, so ... | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[6].rubric[0].text | Computes $\bar x = 1$, $\bar y = 0.5$, $S_{xx} = 40$, $S_{xy} = 16$ and the line $\hat y = 0.1 + 0.4x$. | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[6].rubric[1].text | Lists the six residuals and checks $\sum e_i = 0$ and $\sum x_i e_i = 0$, naming where each comes from. | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[6].rubric[2].text | Computes SST $= 12.66$, SSE $= 6.26$, SSR $= 6.40$ and $R^2 \approx 0.506$, and reads $1 - R^2$ as the stoc... | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[6].rubric[3].text | Reads the residual plot: the first five days rise with $x$ and day 6 sits apart. | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[6].rubric[4].text | Refits without day 6 ($\hat y = 0.3 + 1.0x$, $R^2 \approx 0.87$) and explains leverage: distance from $\bar... | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[6].rubric[5].text | Argues against deleting day 6 for convenience: check for errors, report both fits, seek more data. | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[7].prose | One dataset gives two least squares lines. The line of $y$ on $x$ is $\hat y = 1 + 2x$, and the line of $x$... | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[7].widget.answer | key 2 | correct | recomputed from the printed inputs (script A, B) |
| homework-1 | items[7].widget.wrong[0].value | slip value 5 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| homework-1 | items[7].widget.wrong[1].value | slip value 0.5 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| homework-1 | items[7].widget.accept | 2: both lines pass through $(\bar x, \bar y) = (2, 5)$. | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[7].feedback.correct | Both lines pass through $(2, 5)$, so $\bar x = 2$. | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[7].feedback.generic | Not quite right. Both lines pass through the point of means: solve them together. | correct | source S-homework-1 |
| homework-1 | items[7].feedback.byKey.ybar | 5 is $\bar y$. The question asks for $\bar x$. | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[7].feedback.byKey.intercepts | That is the intercept of the second line. The point of means is where the lines cross. | correct | source S-homework-1 |
| homework-1 | items[7].explain.text | Each line passes through $(\bar x, \bar y)$, so $\bar y = 1 + 2\bar x$ and $\bar x = 0.5 + 0.3\bar y$. Subs... | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[8].performance | derivation | correct | source S-homework-1 |
| homework-1 | items[8].prompt | Five bonds of one issuer have maturities $x = 1, 3, 6, 10, 15$ years and bid-offer spreads $y = 1.3, 1.8, 3... | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[8].model | **What is assumed.** There are $n \ge 2$ points and at least two of the $x_i$ differ. Nothing else is assum... | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[8].rubric[0].text | Tick only if each step has its reason. Differentiates $S$, sets both partial derivatives to 0, shows $\sum ... | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[8].rubric[1].text | Writes $S(a, b) = S(\hat a, \hat b) + \sum d_i^2$, with the cross term 0 by the normal equations. Shows the... | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[8].rubric[2].text | Tick only if both are given. Assumes at least two $x_i$ differ, because $S_{xx}$ is 0 only when all are equ... | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[8].rubric[3].text | Finds $\hat a = 0.6$, $\hat b = 0.5$, checks $\sum e_i = \sum x_i e_i = 0$ and $S = 0.22$, and gets the col... | correct | figures re-run at printed precision (script A, B); source S-homework-1 |
| homework-1 | items[8].rubric[4].text | Says that no assumption about the noise in $y$ is used: independent, equal-variance or normal errors matter... | correct | source S-homework-1 |
| problems-1 | items[0].prose | A gas network studies 90 winter days. Daily mean temperature averages 4 °C, with standard deviation 3 °C. G... | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[0].parts[0].widget.answer | key -12 | correct | recomputed from the printed inputs (script A, B) |
| problems-1 | items[0].parts[0].widget.wrong[0].value | slip value 12 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[0].parts[0].widget.wrong[1].value | slip value -180 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[0].parts[0].widget.wrong[2].value | slip value -15 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[0].parts[0].feedback.correct | $b = r\,s_y/s_x = -0.8 \times 45/3 = -12$ GWh per °C. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[0].parts[0].feedback.generic | Not quite. The slope is the correlation times $s_y/s_x$. | correct | source S-problems-1 |
| problems-1 | items[0].parts[0].feedback.byKey.no-sign | The correlation is negative, so the slope is too: colder days bring more demand. | correct | source S-problems-1 |
| problems-1 | items[0].parts[0].feedback.byKey.variances | You used the variances, $0.8 \times 45^2/3^2$. The slope uses the standard deviations: $-0.8 \times 45/3$. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[0].parts[0].feedback.byKey.no-r | $45/3 = 15$ would be the slope only if $r$ were $-1$. Multiply by $r = -0.8$. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[0].parts[0].explain.text | The slope is $\operatorname{Cov}(x, y)/\operatorname{Var}(x) = r\,s_y/s_x$. Here that is $-0.8 \times 45/3 ... | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[0].parts[1].widget.answer | key 348 | correct | recomputed from the printed inputs (script A, B) |
| problems-1 | items[0].parts[1].widget.wrong[0].value | slip value 252 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[0].parts[1].widget.wrong[1].value | slip value 300 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[0].parts[1].widget.wrong[2].value | slip value 3604 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[0].parts[1].feedback.correct | $a = \bar y - b\bar x = 300 - (-12)(4) = 348$ GWh. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[0].parts[1].feedback.generic | Not quite. The line passes through the average day, $(\bar x, \bar y) = (4, 300)$. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[0].parts[1].feedback.byKey.sign | You took off 48. With $b = -12$, $a = 300 - (-12)(4) = 300 + 48$; a slope of $+12$ from part 1 also lands o... | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[0].parts[1].feedback.byKey.mean | 300 is $\bar y$. The line is at 300 when $x = 4$, not when $x = 0$. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[0].parts[1].feedback.byKey.swapped | You swapped the roles of $x$ and $y$. The intercept is $\bar y - b\bar x$. | correct | source S-problems-1 |
| problems-1 | items[0].parts[1].explain.text | The least squares line passes through $(\bar x, \bar y) = (4, 300)$. So $a = \bar y - b\bar x = 300 + 48 = ... | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[0].parts[2].widget.answer | key 408 | correct | recomputed from the printed inputs (script A, B) |
| problems-1 | items[0].parts[2].widget.wrong[0].value | slip value 288 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[0].parts[2].widget.wrong[1].value | slip value 312 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[0].parts[2].widget.wrong[2].value | slip value 360 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[0].parts[2].feedback.correct | $\hat y = 348 - 12 \times (-5) = 348 + 60 = 408$ GWh. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[0].parts[2].feedback.generic | Not quite. Put $x = -5$ into the line, minding both minus signs. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[0].parts[2].feedback.byKey.minus | Minus 12 times minus 5 is plus 60, so the cold day adds demand: $348 + 60$. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[0].parts[2].feedback.byKey.carried | That is $252 + 60$, from the intercept slip of part 2. With $a = 348$ the forecast is 408. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[0].parts[2].feedback.byKey.from-mean | You started from $\bar y = 300$ at 0 °C. The line is at 300 at 4 °C, so start from $a = 348$. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[0].parts[2].explain.text | Put $x = -5$ into the line: $348 - 12(-5) = 408$ GWh. Equivalently, $-5$ °C is 9 degrees below the average,... | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[0].parts[3].widget.answer | key 42 | correct | recomputed from the printed inputs (script A, B) |
| problems-1 | items[0].parts[3].widget.wrong[0].value | slip value -42 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[0].parts[3].widget.wrong[1].value | slip value 138 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[0].parts[3].widget.wrong[2].value | slip value 162 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[0].parts[3].feedback.correct | $e = y - \hat y = 450 - 408 = 42$ GWh. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[0].parts[3].feedback.generic | Not quite. A residual is the actual value minus the fitted one. | correct | source S-problems-1 |
| problems-1 | items[0].parts[3].feedback.byKey.flipped | A residual is $y - \hat y$, actual minus fitted, so it is positive when demand beats the forecast. | correct | source S-problems-1 |
| problems-1 | items[0].parts[3].feedback.byKey.carried | That uses 312 from a slip in part 3. With the forecast 408, $e = 42$. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[0].parts[3].feedback.byKey.minus | That uses 288, the sign slip of part 3. With the forecast 408, $e = 42$. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[0].parts[3].explain.text | The residual is the vertical miss, $y - \hat y = 450 - 408 = 42$ GWh. It is positive: the line under-foreca... | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[0].parts[4].widget.answer | key 1.5556 | correct | recomputed from the printed inputs (script A, B) |
| problems-1 | items[0].parts[4].widget.wrong[0].value | slip value 0.9333 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[0].parts[4].widget.wrong[1].value | slip value 2.5926 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[0].parts[4].widget.wrong[2].value | slip value 1.1667 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[0].parts[4].widget.wrong[3].value | slip value 5.1111 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[0].parts[4].feedback.correct | $s_y\sqrt{1 - r^2} = 45 \times 0.6 = 27$ GWh, so $42/27 \approx 1.56$. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[0].parts[4].feedback.generic | Not quite. Find $45\sqrt{1 - 0.64}$ first, then divide the residual by it. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[0].parts[4].feedback.byKey.total-sd | 45 GWh is the spread of demand before temperature is used. Judge the miss against what the line leaves, $45... | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[0].parts[4].feedback.byKey.no-root | $45 \times (1 - 0.64) = 16.2$ mixes a standard deviation with a share of variance. Take the root of the sha... | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[0].parts[4].feedback.byKey.explained | $45 \times 0.8 = 36$ is the spread the line explains. What it leaves is $45\sqrt{1 - 0.64} = 27$. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[0].parts[4].feedback.byKey.carried | That uses the residual 138 from a slip in part 4. With 42 GWh, the answer is $42/27 \approx 1.56$. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[0].parts[4].explain.text | With $r^2 = 0.64$, temperature explains 64% of the variance of demand and leaves 36%. The leftover standard... | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[1].prose | A car dealer fits price against age for six used cars of one model. The ages are 1, 2, 3, 4, 5 and 9 years.... | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[1].parts[0].widget.answer | key 40 | correct | recomputed from the printed inputs (script A, B) |
| problems-1 | items[1].parts[0].widget.wrong[0].value | slip value 136 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[1].parts[0].widget.wrong[1].value | slip value 6.6667 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[1].parts[0].widget.wrong[2].value | slip value 8 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[1].parts[0].feedback.correct | $\bar x = 24/6 = 4$, and the deviations square to $9 + 4 + 1 + 0 + 1 + 25 = 40$. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[1].parts[0].feedback.generic | Not quite. Take the mean age from each age, square, and add. | correct | source S-problems-1 |
| problems-1 | items[1].parts[0].feedback.byKey.no-centre | 136 is $\sum x_i^2$. Subtract $\bar x = 4$ from each age before squaring. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[1].parts[0].feedback.byKey.by-n | That divides by $n = 6$. $S_{xx}$ is the plain sum, before any dividing. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[1].parts[0].feedback.byKey.n-1 | That divides by $n - 1 = 5$. $S_{xx}$ is the plain sum of squares. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[1].parts[0].explain.text | The mean age is $\bar x = 4$, so the deviations are $-3, -2, -1, 0, 1$ and 5. Their squares add to 40, and ... | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[1].parts[1].widget.answer | key -1480 | correct | recomputed from the printed inputs (script A, B) |
| problems-1 | items[1].parts[1].widget.wrong[0].value | slip value 1480 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[1].parts[1].widget.wrong[1].value | slip value -435.29 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[1].parts[1].widget.wrong[2].value | slip value -59200 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[1].parts[1].feedback.correct | $S_{xy} = -59{,}200$, so $b = -59{,}200/40$, a loss of £1,480 a year. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[1].parts[1].feedback.generic | Not quite. Find $S_{xy} = \sum (x_i - \bar x)(y_i - \bar y)$, then divide by $S_{xx}$. | correct | source S-problems-1 |
| problems-1 | items[1].parts[1].feedback.byKey.no-sign | Older cars are cheaper, so the products of deviations add to a negative number. | correct | source S-problems-1 |
| problems-1 | items[1].parts[1].feedback.byKey.carried | That divides by 136, the slip in part 1. Divide by $S_{xx} = 40$. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[1].parts[1].feedback.byKey.sxy-only | $-59{,}200$ is $S_{xy}$. The slope is $S_{xy}/S_{xx}$. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[1].parts[1].explain.text | The age deviations add to 0, so $S_{xy} = \sum (x_i - \bar x)y_i = -54{,}000 - 33{,}200 - 15{,}400 + 0 + 12... | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[1].parts[2].widget.answer | key 250 | correct | recomputed from the printed inputs (script A, B) |
| problems-1 | items[1].parts[2].widget.wrong[0].value | slip value 50 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[1].parts[2].widget.wrong[1].value | slip value 450 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[1].parts[2].widget.wrong[2].value | slip value 73.53 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[1].parts[2].feedback.correct | The car's age deviation is $9 - 4 = 5$, so $S_{xy}$ rises by $5 \times 2{,}000 = 10{,}000$ and the slope by... | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[1].parts[2].feedback.generic | Not quite. Work out how much $S_{xy}$ changes when one price rises by £2,000. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[1].parts[2].feedback.byKey.no-deviation | You divided the £2,000 by 40 alone. In $S_{xy}$ each price is weighted by its age deviation, here $9 - 4 = 5$. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[1].parts[2].feedback.byKey.raw-x | You weighted the change by the age 9. The weight is the deviation from the mean age, $9 - 4 = 5$. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[1].parts[2].feedback.byKey.carried | That divides by 136, the slip in part 1. With $S_{xx} = 40$ the rise is 250. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[1].parts[2].explain.text | Only $S_{xy}$ changes, by the car's age deviation times the price change: $5 \times 2{,}000 = 10{,}000$. Th... | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[1].parts[3].widget.answer | key 7850 | correct | recomputed from the printed inputs (script A, B) |
| problems-1 | items[1].parts[3].widget.wrong[0].value | slip value 6600 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[1].parts[3].widget.wrong[1].value | slip value 2930 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[1].parts[3].widget.wrong[2].value | slip value 5350 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[1].parts[3].widget.wrong[3].value | slip value 7517 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[1].parts[3].widget.wrong[4].value | slip value 6267 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[1].parts[3].feedback.correct | $14{,}000 - 1{,}230 \times 5 = 7{,}850$, so the corrected line gives £7,850 at 9 years. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[1].parts[3].feedback.generic | Not quite. The line passes through the mean point $(4, 14{,}000)$, and 9 years is 5 years past the mean age. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[1].parts[3].feedback.byKey.old-slope | You used the old slope, $-£1{,}480$. The corrected slope is $-£1{,}230$ a year. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[1].parts[3].feedback.byKey.raw-x | You measured from age 0. The line passes through $(4, 14{,}000)$, and 9 is 5 years past the mean age. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[1].parts[3].feedback.byKey.wrong-way | That uses a slope of $-£1{,}730$. The higher price makes the line less steep, so the slope is $-£1{,}230$. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[1].parts[3].feedback.byKey.old-mean | You used the old mean price, £13,667. The correction lifts the mean to £14,000. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[1].parts[3].feedback.byKey.both-old | That is the first line's price, from the old slope and the old mean. Use the corrected slope, $-£1{,}230$, ... | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[1].parts[3].explain.text | The line passes through the mean point, $(4, 14{,}000)$, and 9 is 5 years on: $14{,}000 - 6{,}150 = £7{,}85... | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[2].prose | A courier's app logs five shifts: parcels delivered $x$ and hours worked $y$. The pairs are $(10, 5.0)$, $(... | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[2].parts[0].widget.answer | key 6.8 | correct | recomputed from the printed inputs (script A, B) |
| problems-1 | items[2].parts[0].widget.wrong[0].value | slip value 6.9 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[2].parts[0].widget.wrong[1].value | slip value 1.2 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[2].parts[0].widget.wrong[2].value | slip value 14 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[2].parts[0].feedback.correct | $\bar x = 14$, so $\bar y = 1.2 + 0.4 \times 14 = 6.8$ hours. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[2].parts[0].feedback.generic | Not quite. Find $\bar x$, then read the line's height there. | correct | source S-problems-1 |
| problems-1 | items[2].parts[0].feedback.byKey.four-known | 6.9 is the mean of the four hours you can read. The line fixes the mean of all five: $1.2 + 0.4 \times 14$. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[2].parts[0].feedback.byKey.intercept | 1.2 is the line's height at $x = 0$. Its height at $\bar x = 14$ is $\bar y$. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[2].parts[0].feedback.byKey.mean-x | 14 is $\bar x$, the mean of the parcels. Put it into the line to get $\bar y$. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[2].parts[0].explain.text | The residuals of a least squares line with an intercept add to 0, so $\bar y = a + b\bar x$. With $\bar x =... | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[2].parts[1].widget.answer | key 6.4 | correct | recomputed from the printed inputs (script A, B) |
| problems-1 | items[2].parts[1].widget.wrong[0].value | slip value 6.9 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[2].parts[1].widget.wrong[1].value | slip value 6.8 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[2].parts[1].widget.wrong[2].value | slip value 34 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[2].parts[1].feedback.correct | The five hours add to $5 \times 6.8 = 34$ and the readable four to 27.6, so the third is $34 - 27.6 = 6.4$. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[2].parts[1].feedback.generic | Not quite. Five shifts with mean 6.8 hours have a known total. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[2].parts[1].feedback.byKey.carried | That follows from $\bar y = 6.9$, the slip in part 1. With $\bar y = 6.8$ the total is 34 and the missing f... | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[2].parts[1].feedback.byKey.on-line | 6.8 is the line's fitted value at $x = 14$. The point need not lie on the line; only the total of the five ... | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[2].parts[1].feedback.byKey.total | 34 is the total of all five. Take off the four you can read. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[2].parts[1].explain.text | Five shifts with mean 6.8 hours add to 34. The readable four add to $5.0 + 6.6 + 7.4 + 8.6 = 27.6$, so the ... | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[2].parts[2].widget.answer | key -0.4 | correct | recomputed from the printed inputs (script A, B) |
| problems-1 | items[2].parts[2].widget.wrong[0].value | slip value 0.4 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[2].parts[2].widget.wrong[1].value | slip value 0.1 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[2].parts[2].widget.wrong[2].value | slip value 0 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[2].parts[2].feedback.correct | $\hat y = 1.2 + 0.4 \times 14 = 6.8$, so $e_3 = 6.4 - 6.8 = -0.4$ hours. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[2].parts[2].feedback.generic | Not quite. Subtract the fitted value at 14 parcels from 6.4. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[2].parts[2].feedback.byKey.flipped | A residual is actual minus fitted, $6.4 - 6.8$, so it is negative here. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[2].parts[2].feedback.byKey.carried | That uses 6.9 from a slip in part 2. With 6.4 hours, $e_3 = 6.4 - 6.8$. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[2].parts[2].feedback.byKey.on-line | That puts the third shift on the line. Using 6.4 hours, it lies 0.4 below. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[2].parts[2].explain.text | The fitted value at 14 parcels is 6.8 hours. The shift took 6.4, so the line over-predicts it and $e_3 = -0... | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[2].parts[3].widget.answer | key 0.64 | correct | recomputed from the printed inputs (script A, B) |
| problems-1 | items[2].parts[3].widget.wrong[0].value | slip value 1.6 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[2].parts[3].widget.wrong[1].value | slip value 0.48 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[2].parts[3].widget.wrong[2].value | slip value 0.49 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[2].parts[3].feedback.correct | The residuals are $-0.2, 0.6, -0.4, -0.2$ and 0.2, and their squares add to $0.04 + 0.36 + 0.16 + 0.04 + 0.... | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[2].parts[3].feedback.generic | Not quite. Find each fitted value from $1.2 + 0.4x$, then square and add the five misses. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[2].parts[3].feedback.byKey.abs | 1.6 adds the sizes of the misses. Least squares adds their squares. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[2].parts[3].feedback.byKey.no-third | That leaves out the third shift, or gives it a residual of 0. Its residual is $-0.4$, which adds 0.16. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[2].parts[3].feedback.byKey.carried | That uses a third residual of 0.1, from a slip in part 3. With $-0.4$ the sum is 0.64. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[2].parts[3].explain.text | The fitted values are 5.2, 6.0, 6.8, 7.6 and 8.4 hours. The residuals add to 0, as they must, and their squ... | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[2].parts[4].widget.answer | key 0.9091 | correct | recomputed from the printed inputs (script A, B) |
| problems-1 | items[2].parts[4].widget.wrong[0].value | slip value 0.0909 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[2].parts[4].widget.wrong[1].value | slip value 0.931818 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[2].parts[4].widget.wrong[2].value | slip value 0.772727 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[2].parts[4].feedback.correct | SST $= 3.24 + 0.04 + 0.16 + 0.36 + 3.24 = 7.04$, so $R^2 = 1 - 0.64/7.04 \approx 0.909$. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[2].parts[4].feedback.generic | Not quite. Find SST about $\bar y = 6.8$, then $R^2 = 1 - \mathrm{SSE}/\mathrm{SST}$. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[2].parts[4].feedback.byKey.flipped | $0.64/7.04$ is the share the line leaves unexplained. $R^2$ is 1 minus that. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[2].parts[4].feedback.byKey.carried | That uses SSE $= 0.48$ from a slip in part 4. With 0.64, $R^2 = 1 - 0.64/7.04$. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[2].parts[4].feedback.byKey.unsquared | You used $1 - 1.6/7.04$, with the sum of the sizes of the misses. SSE adds their squares, 0.64. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[2].parts[4].explain.text | The total sum of squares about $\bar y = 6.8$ is 7.04, and the line leaves 0.64 of it. So parcels explain $... | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[3].prose | The Highway Code gives a car's typical stopping distance at five speeds. It is 12 m at 20 mph, 23 m at 30 m... | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[3].parts[0].widget.answer | key 1.52 | correct | recomputed from the printed inputs (script A, B) |
| problems-1 | items[3].parts[0].widget.wrong[0].value | slip value 0.6579 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[3].parts[0].widget.wrong[1].value | slip value 1.9 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[3].parts[0].widget.wrong[2].value | slip value 1.0444 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[3].parts[0].widget.wrong[3].value | slip value 0.6481 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[3].parts[0].feedback.correct | $S_{xy} = 1{,}520$ and $S_{xx} = 1{,}000$, so $b = 1.52$ m per mph. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[3].parts[0].feedback.generic | Not quite. Measure speed and distance from their means, then divide $S_{xy}$ by $S_{xx}$. | correct | source S-problems-1 |
| problems-1 | items[3].parts[0].feedback.byKey.reverse | That is $S_{xx}/S_{xy}$, the slope turned upside down. The slope of distance on speed is $S_{xy}/S_{xx}$. | correct | source S-problems-1 |
| problems-1 | items[3].parts[0].feedback.byKey.mixed | You divided a covariance with divisor $n - 1$ by a variance with divisor $n$. Use the same divisor in both,... | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[3].parts[0].feedback.byKey.through-origin | $\sum xy/\sum x^2$ fits a line through the origin. Measure from the means first: $\bar x = 40$ and $\bar y ... | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[3].parts[0].feedback.byKey.other-way | That is $S_{xy}/S_{yy}$, the slope of speed on distance. For distance on speed divide by $S_{xx} = 1{,}000$. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[3].parts[0].explain.text | With $\bar x = 40$ the speed deviations are $-20, -10, 0, 10$ and 20, so $S_{xx} = 1{,}000$. Then $S_{xy} =... | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[3].parts[1].widget.answer | key -21.4 | correct | recomputed from the printed inputs (script A, B) |
| problems-1 | items[3].parts[1].widget.wrong[0].value | slip value 100.2 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[3].parts[1].widget.wrong[1].value | slip value 39.4 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[3].parts[1].widget.wrong[2].value | slip value -2.378 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[3].parts[1].widget.wrong[3].value | slip value 21.4 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[3].parts[1].feedback.correct | $\bar y = 197/5 = 39.4$, so $a = 39.4 - 1.52 \times 40 = -21.4$ m. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[3].parts[1].feedback.generic | Not quite. The line passes through $(\bar x, \bar y)$. | correct | source S-problems-1 |
| problems-1 | items[3].parts[1].feedback.byKey.sign | You added $1.52 \times 40$. The intercept is $\bar y - b\bar x$. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[3].parts[1].feedback.byKey.mean | 39.4 m is $\bar y$, the line's height at 40 mph, not at 0 mph. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[3].parts[1].feedback.byKey.carried | That uses the through-origin slope 1.0444 from part 1. With $b = 1.52$, $a = -21.4$. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[3].parts[1].feedback.byKey.no-sign | The intercept is negative: $39.4 - 60.8 = -21.4$. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[3].parts[1].explain.text | The line passes through $(40, 39.4)$, so $a = \bar y - b\bar x = -21.4$ m. A negative stopping distance at ... | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[3].parts[2].widget.answer | key -3.4 | correct | recomputed from the printed inputs (script A, B) |
| problems-1 | items[3].parts[2].widget.wrong[0].value | slip value 3.4 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[3].parts[2].widget.wrong[1].value | slip value -125 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[3].parts[2].widget.wrong[2].value | slip value -24.8 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[3].parts[2].feedback.correct | $\hat y = -21.4 + 60.8 = 39.4$ m, so $e = 36 - 39.4 = -3.4$ m. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[3].parts[2].feedback.generic | Not quite. Subtract the line's value at 40 mph from 36 m. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[3].parts[2].feedback.byKey.flipped | A residual is actual minus fitted, $36 - 39.4$, so it is negative. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[3].parts[2].feedback.byKey.carried | That uses an intercept of 100.2, the sign slip in part 2. With $a = -21.4$ the fitted value is 39.4 m. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[3].parts[2].feedback.byKey.no-intercept | You left out the intercept $-21.4$. The fitted value is $-21.4 + 60.8 = 39.4$ m. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[3].parts[2].explain.text | At the average speed the line sits at the average distance, 39.4 m. The car stops in 36 m, so the line over... | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[3].parts[3].widget.answer | key 0.9852 | correct | recomputed from the printed inputs (script A, B) |
| problems-1 | items[3].parts[3].widget.wrong[0].value | slip value 0.648132 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[3].parts[3].widget.wrong[1].value | slip value 0.992553 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[3].parts[3].widget.wrong[2].value | slip value 0.014839 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-1 | items[3].parts[3].feedback.correct | SSR $= b^2 S_{xx} = 1.52^2 \times 1{,}000 = 2{,}310.4$, so $R^2 = 2{,}310.4/2{,}345.2 \approx 0.985$. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[3].parts[3].feedback.generic | Not quite. The explained sum of squares is $b^2 S_{xx}$; divide it by the total. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[3].parts[3].feedback.byKey.unsquared | $1.52 \times 1{,}000/2{,}345.2$ uses $b$ once. The fitted values move $b(x_i - \bar x)$, so SSR $= b^2 S_{x... | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[3].parts[3].feedback.byKey.root | 0.993 is the correlation $r$. $R^2$ is its square. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[3].parts[3].feedback.byKey.flipped | 0.015 is SSE over SST, the share left unexplained. $R^2$ is the share explained. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[3].parts[3].explain.text | The fitted values move $b^2 S_{xx} = 2{,}310.4$ away from $\bar y$, out of a total of 2,345.2. So $R^2 \app... | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[3].parts[4].widget.options[0].text | Distance bends upwards with speed, so the line will under-predict at 70 mph | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[3].parts[4].widget.options[1].text | With $R^2$ near 0.99 the straight line is the right model | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[3].parts[4].widget.options[1].why | $R^2$ measures how much variation the line takes up, not whether its shape is right. The U in the residuals... | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[3].parts[4].widget.options[2].text | The 40 mph residual is an outlier and should be removed | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[3].parts[4].widget.options[2].why | It is about the size of the misses at the ends, 3.0 and 3.2 m. All five residuals follow one smooth U. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[3].parts[4].widget.options[3].text | The residuals add to 0, so there is no pattern to worry about | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[3].parts[4].widget.options[3].why | Every least squares line with an intercept has residuals that add to 0. That says nothing about their pattern. | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| problems-1 | items[3].parts[4].feedback.correct | Positive at both ends and negative in the middle is the U of a missing curve. | correct | source S-problems-1 |
| problems-1 | items[3].parts[4].feedback.generic | Not quite. Read the signs of the residuals in speed order. | correct | source S-problems-1 |
| problems-1 | items[3].parts[4].explain.text | Braking distance grows with the square of speed, so the points bend upwards. A straight line then leaves a ... | correct | figures re-run at printed precision (script A, B); source S-problems-1 |
| l5-how-sure | objectives[0] | Compute the standard error of a coefficient. | correct | source S-l5 |
| l5-how-sure | objectives[1] | Explain why more data and more spread in $x$ shrink it | correct | source S-l5 |
| l5-how-sure | screens[0].prose | Each point is $y = 1 + 0.5x$ plus random noise with standard deviation 1. The least squares fit to these te... | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[0].canvas | canvas (scatter): Dashed: the true line $y = 1 + 0.5x$. Solid: the fit to these ten points. | correct | data refitted where a figure is printed from it (script B) |
| l5-how-sure | screens[0].widget.options[0].text | 0.66 again | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[0].widget.options[0].why | You kept the old noise. Fresh noise moves every point, so the fitted line moves too. | correct | source S-l5 |
| l5-how-sure | screens[0].widget.options[1].text | Exactly 0.5, the true slope | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[0].widget.options[1].why | You expected the noise to cancel. With ten points it never cancels exactly, so each fit tilts a little. | correct | source S-l5 |
| l5-how-sure | screens[0].widget.options[2].text | A different number, usually within about 0.2 of 0.5 | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[0].widget.options[3].text | Anything at all, so one fit tells us nothing | correct | source S-l5 |
| l5-how-sure | screens[0].widget.options[3].why | You gave up on the fit. Refits are not arbitrary: they cluster round the true slope. | correct | source S-l5 |
| l5-how-sure | screens[0].hints[0].text | The fitted slope depends on where the points land. | correct | source S-l5 |
| l5-how-sure | screens[0].hints[1].text | The noise is what pushed the slope from 0.5 to 0.66. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[0].hints[2].text | New noise means new points. The new slope will differ, but noise of size 1 cannot drag it far with ten points. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[0].feedback.correct | Each fresh sample gives its own slope, scattered round 0.5. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[0].feedback.generic | Not quite right. Ask what changes when the noise is drawn again. | correct | source S-l5 |
| l5-how-sure | screens[0].feedback.byKey.same | You kept the old noise. Fresh noise moves the points, and the fit follows them. | correct | source S-l5 |
| l5-how-sure | screens[0].feedback.byKey.true | You expected the noise to cancel out. It does not cancel exactly in ten points. | correct | source S-l5 |
| l5-how-sure | screens[0].feedback.byKey.any | You gave up on the fit. The refits cluster round 0.5, as the green lines show. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[0].explain.text | Each fresh draw of noise moves the points, so each fit has its own slope. The green lines are twelve such r... | correct | source S-l5 |
| l5-how-sure | screens[0].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l5-how-sure | screens[1].prose | The green lines are twelve fits, each to fresh noise. **Noise** sets the size of the errors. **Spread** str... | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[1].canvas | canvas (scatter) | correct | data refitted where a figure is printed from it (script B) |
| l5-how-sure | screens[1].widget.options[0].text | Low noise and wide spread | correct | source S-l5 |
| l5-how-sure | screens[1].widget.options[1].text | High noise and wide spread | correct | source S-l5 |
| l5-how-sure | screens[1].widget.options[1].why | Wide spread helps, but you left the noise high. Large errors tilt each fit more. | correct | source S-l5 |
| l5-how-sure | screens[1].widget.options[1].canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l5-how-sure | screens[1].widget.options[2].text | Low noise and narrow spread | correct | source S-l5 |
| l5-how-sure | screens[1].widget.options[2].why | Low noise helps, but you bunched the $x$ values. A small wobble then tilts the line a lot. | correct | source S-l5 |
| l5-how-sure | screens[1].widget.options[2].canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l5-how-sure | screens[1].widget.options[3].text | The fan is the same width whatever we set | correct | source S-l5 |
| l5-how-sure | screens[1].widget.options[3].why | Move one slider at a time and watch the green lines. Each slider changes the fan. | correct | source S-l5 |
| l5-how-sure | screens[1].widget.options[3].canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l5-how-sure | screens[1].hints[0].text | Move one slider at a time. | correct | source S-l5 |
| l5-how-sure | screens[1].hints[1].text | Watch the green lines near the ends of the plot. | correct | source S-l5 |
| l5-how-sure | screens[1].feedback.correct | Less noise and more spread both pin the line down. | correct | source S-l5 |
| l5-how-sure | screens[1].feedback.generic | Not quite right. Set each slider to its ends in turn and compare the fans. | correct | source S-l5 |
| l5-how-sure | screens[1].explain.text | Less noise puts each point nearer the true line, so each fit tilts less. Spreading the $x$ values gives the... | correct | source S-l5 |
| l5-how-sure | screens[1].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l5-how-sure | screens[2].prose | We repeated the experiment 1,000 times and fitted a slope each time. The histogram counts the 1,000 slopes. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[2].canvas | canvas (bars): 1,000 fits, each to fresh noise with $\sigma = 1$, at $x = 1, 2, \dots, 10$ | correct | data refitted where a figure is printed from it (script B) |
| l5-how-sure | screens[2].widget.options[0].text | 0.011 | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[2].widget.options[0].why | You slipped a decimal place: 0.011 is ten times too small. Almost all slopes would then sit between 0.47 an... | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[2].widget.options[1].text | 0.11 | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[2].widget.options[2].text | 0.5 | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[2].widget.options[2].why | You read the centre of the histogram. That is the true slope, not how far the fits spread round it. | correct | source S-l5 |
| l5-how-sure | screens[2].widget.options[3].text | 1 | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[2].widget.options[3].why | You took the noise on one point. A slope averages ten points, so it varies far less than one point does. | correct | source S-l5 |
| l5-how-sure | screens[2].hints[0].text | About 95% of a bell-shaped spread lies within two standard deviations of the centre. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[2].hints[1].text | Most of the slopes lie between about 0.28 and 0.72. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[2].hints[2].text | Half the width of that range is about 0.22, which is two standard deviations. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[2].feedback.correct | About 0.11. Most slopes fall within 0.22 of 0.5. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[2].feedback.generic | Not quite right. Find the range that holds most of the slopes, then halve its half-width. | correct | source S-l5 |
| l5-how-sure | screens[2].explain.text | The standard deviation of an estimate over repeated samples is its **standard error**. Here it is 0.11, so ... | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[2].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l5-how-sure | screens[3].prose | In practice we never see $\sigma$. We estimate it from the residuals of our one fit. The fit chose two numb... | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[3].canvas | canvas (scatter): Residuals of our one fit, $\hat y = -0.24 + 0.66x$ | correct | data refitted where a figure is printed from it (script B) |
| l5-how-sure | screens[3].widget.answer | key 1.102 | correct | recomputed from the printed inputs (script A, B) |
| l5-how-sure | screens[3].widget.accept | 1.102, within 0.003: $\sqrt{9.712 / 8} = \sqrt{1.214}$. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[3].widget.wrong[0].value | slip value 0.9855 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l5-how-sure | screens[3].widget.wrong[1].value | slip value 1.0388 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l5-how-sure | screens[3].widget.wrong[2].value | slip value 1.214 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l5-how-sure | screens[3].hints[0].text | The sum of squared residuals is in the corner of the plot. | correct | source S-l5 |
| l5-how-sure | screens[3].hints[1].text | Here $n = 10$, so divide by 8. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[3].hints[2].text | $9.712 / 8 = 1.214$. Take the square root. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[3].feedback.correct | $s = 1.102$, close to the true $\sigma = 1$. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[3].feedback.generic | Not quite right. Divide 9.712 by $n - 2 = 8$, then take the square root. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[3].feedback.byKey.by-n | You divided by $n = 10$. The fit chose two numbers to hug the points, so divide by $10 - 2 = 8$. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[3].feedback.byKey.by-n1 | You divided by $n - 1 = 9$, as for a sample variance. A line spends two numbers, so divide by 8. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[3].feedback.byKey.no-root | That is $s^2$, a variance. Take its square root to get back to the units of $y$. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[3].explain.text | $s^2 = 9.712 / 8 = 1.214$, so $s = 1.102$. The fit picked $\hat\alpha$ and $\hat\beta$ to make the residual... | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[3].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l5-how-sure | screens[4].prose | The explore screen showed the fan grows with noise and shrinks with spread. The exact rule, derived shortly... | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[4].canvas | canvas (scatter): $s = 1.102$ from the residuals | correct | data refitted where a figure is printed from it (script B) |
| l5-how-sure | screens[4].widget.answer | key 0.1213 | correct | recomputed from the printed inputs (script A, B) |
| l5-how-sure | screens[4].widget.accept | 0.121, within 0.0015: $1.102 / \sqrt{82.5} = 1.102 / 9.083$. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[4].widget.wrong[0].value | slip value 0.01336 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l5-how-sure | screens[4].widget.wrong[1].value | slip value 0.3485 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l5-how-sure | screens[4].widget.wrong[2].value | slip value 1.102 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l5-how-sure | screens[4].hints[0].text | Divide $s$ by the square root of the spread term. | correct | source S-l5 |
| l5-how-sure | screens[4].hints[1].text | $\sqrt{82.5} \approx 9.08$. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[4].hints[2].text | $1.102 / 9.083 \approx 0.121$. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[4].feedback.correct | $\mathrm{SE}(\hat\beta) = 0.121$. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[4].feedback.generic | Not quite right. Divide $s = 1.102$ by $\sqrt{82.5}$. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[4].feedback.byKey.no-root | You divided by 82.5 itself. The rule divides by its square root, 9.083. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[4].feedback.byKey.root-n | You divided by $\sqrt{10}$, the number of points. The slope's error depends on the spread of $x$, $\sqrt{82... | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[4].feedback.byKey.s | 1.102 is $s$, the typical miss of one point. The slope's error is that divided by $\sqrt{82.5}$. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[4].explain.text | $\sqrt{82.5} = 9.083$, so $\mathrm{SE}(\hat\beta) = 1.102 / 9.083 = 0.121$. The simulation gave 0.110 becau... | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[4].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l5-how-sure | screens[5].prose | Now each $x$ from 1 to 10 is observed four times: 40 points with the same spread. Keep the noise estimate a... | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[5].canvas | canvas (scatter): 40 points: each $x$ four times | correct | data refitted where a figure is printed from it (script B) |
| l5-how-sure | screens[5].widget.answer | key 0.0607 | correct | recomputed from the printed inputs (script A, B) |
| l5-how-sure | screens[5].widget.accept | 0.061, within 0.001: $1.102 / \sqrt{330}$. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[5].widget.wrong[0].value | slip value 0.0303 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l5-how-sure | screens[5].widget.wrong[1].value | slip value 0.1213 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l5-how-sure | screens[5].widget.wrong[2].value | slip value 0.0858 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l5-how-sure | screens[5].hints[0].text | Each $x$ now appears four times. What happens to $\sum (x_i - \bar x)^2$? | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[5].hints[1].text | The sum becomes $4 \times 82.5 = 330$. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[5].hints[2].text | $\sqrt{330} = 18.17$, so divide 1.102 by 18.17. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[5].feedback.correct | 0.061: four times the data halves the standard error. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[5].feedback.generic | Not quite right. Recompute $\sum (x_i - \bar x)^2$ with every $x$ counted four times. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[5].feedback.byKey.quarter | You divided the standard error by 4. The sum of squares grows four times, but the error shrinks by its squa... | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[5].feedback.byKey.same | You kept the old sum of squares. Forty points give four times the sum, 330. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[5].feedback.byKey.sqrt2 | You doubled the sum of squares. Each $x$ appears four times, so the sum is $4 \times 82.5$. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[5].explain.text | The sum of squares grows from 82.5 to 330, and its square root doubles. So four times the data halves the s... | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[5].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l5-how-sure | screens[6].prose | A different data set: all ten readings were taken at the same value, $x = 5$. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[6].canvas | canvas (scatter): Ten readings, all at $x = 5$ | correct | data refitted where a figure is printed from it (script B) |
| l5-how-sure | screens[6].widget.options[0].text | There is none: no slope can be estimated | correct | source S-l5 |
| l5-how-sure | screens[6].widget.options[1].text | 0, because $x$ never varies | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[6].widget.options[1].why | You read no variation as no uncertainty. The formula divides by $\sum (x_i - \bar x)^2 = 0$, which blows up... | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[6].widget.options[2].text | $s / \sqrt{10}$ | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[6].widget.options[2].why | That is the standard error of the mean of $y$ at $x = 5$. It says how high the points sit, not how the line... | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[6].widget.options[3].text | 0.121, as before | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[6].widget.options[3].why | You kept the old spread of $x$. Here every $x$ is 5, so the spread term is 0. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[6].hints[0].text | Try to picture the best line through these points. | correct | source S-l5 |
| l5-how-sure | screens[6].hints[1].text | Any line through the middle of the stack fits equally well. | correct | source S-l5 |
| l5-how-sure | screens[6].hints[2].text | $\sum (x_i - \bar x)^2 = 0$ here. Look at what the formula does with that. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[6].feedback.correct | Correct. With one $x$ value the slope is not identified. | correct | source S-l5 |
| l5-how-sure | screens[6].feedback.generic | Not quite right. Ask which lines fit a vertical stack of points. | correct | source S-l5 |
| l5-how-sure | screens[6].feedback.byKey.zero | You read no variation in $x$ as no uncertainty. It is the opposite: the slope is completely unknown. | correct | source S-l5 |
| l5-how-sure | screens[6].feedback.byKey.mean | That measures the height of the points at $x = 5$. The slope needs $x$ to vary. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[6].explain.text | Every line through the centre $(5, \bar y)$ fits these points equally well. $\sum (x_i - \bar x)^2 = 0$, so... | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[6].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l5-how-sure | screens[7].prose | Four points and their least squares line. The last column holds the residuals. | correct | source S-l5 |
| l5-how-sure | screens[7].canvas | canvas (table): Fitted line $\hat y = 1 + 0.5x$, and $\sum (x_i - \bar x)^2 = 5$ | correct | data refitted where a figure is printed from it (script B) |
| l5-how-sure | screens[7].widget.answer | key 0.3162 | correct | recomputed from the printed inputs (script A, B) |
| l5-how-sure | screens[7].widget.accept | 0.316, within 0.002: $s = \sqrt{1/2} = 0.707$, then $0.707 / \sqrt 5$. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[7].widget.wrong[0].value | slip value 0.2582 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l5-how-sure | screens[7].widget.wrong[1].value | slip value 0.2236 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l5-how-sure | screens[7].widget.wrong[2].value | slip value 0.7071 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l5-how-sure | screens[7].widget.wrong[3].value | slip value 0.5 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l5-how-sure | screens[7].hints[0].text | Square and add the residuals first. | correct | source S-l5 |
| l5-how-sure | screens[7].hints[1].text | SSE $= 4 \times 0.25 = 1$. How many numbers did the line estimate? | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[7].hints[2].text | $s^2 = 1 / (4 - 2) = 0.5$. Then divide $s$ by $\sqrt 5$. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[7].feedback.correct | 0.316. The divisor is $n - 2 = 2$. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[7].feedback.generic | Not quite right. Find SSE, divide by $n - 2$, take the root, then divide by $\sqrt 5$. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[7].feedback.byKey.n1 | You divided the SSE by $n - 1 = 3$, as for a sample variance. The line estimated two numbers, so divide by ... | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[7].feedback.byKey.n | You divided the SSE by $n = 4$. The line used two of the four points' freedom, so divide by 2. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[7].feedback.byKey.s | 0.707 is $s$, the residual standard deviation: the typical miss of one point. The slope's error divides it ... | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[7].feedback.byKey.sd | You took $\sqrt{\mathrm{SSE}/n} = 0.5$, the residuals' spread with divisor $n$. That is neither $s$ nor the... | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[7].explain.text | SSE $= 1$ and $s^2 = 1/(4 - 2) = 0.5$, so $s = 0.707$. Then $\mathrm{SE}(\hat\beta) = 0.707 / \sqrt 5 = 0.3... | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[7].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l5-how-sure | screens[8].prose | Treat the $x_i$ as fixed and the $y_i$ as independent, each with variance $\sigma^2$, as in the model $y_i ... | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[8].widget.lines[0].text | $\hat\beta = \sum w_i y_i$ with $w_i = (x_i - \bar x)/S_{xx}$: the slope formula, since $\sum (x_i - \bar x... | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[8].widget.lines[1].text | $\operatorname{Var}(\hat\beta) = \sum w_i^2\,\operatorname{Var}(y_i)$: the $y_i$ are independent and the $w... | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[8].widget.lines[2].text | $= \sigma^2 \sum w_i^2$: every $y_i$ has variance $\sigma^2$ | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[8].widget.lines[3].text | $= \sigma^2 S_{xx} / S_{xx}^2 = \sigma^2 / S_{xx}$: the squares $(x_i - \bar x)^2$ add up to $S_{xx}$ | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[8].widget.lines[4].text | $\mathrm{SE}(\hat\beta) = s / \sqrt{S_{xx}}$: take the square root and estimate $\sigma$ by $s$ | correct | source S-l5 |
| l5-how-sure | screens[8].widget.answer[0] | lin | correct | source S-l5 |
| l5-how-sure | screens[8].widget.answer[1] | ind | correct | source S-l5 |
| l5-how-sure | screens[8].widget.answer[2] | sig | correct | source S-l5 |
| l5-how-sure | screens[8].widget.answer[3] | sxx | correct | source S-l5 |
| l5-how-sure | screens[8].widget.answer[4] | se | correct | source S-l5 |
| l5-how-sure | screens[8].hints[0].text | Start by writing $\hat\beta$ as a weighted sum of the $y_i$. | correct | source S-l5 |
| l5-how-sure | screens[8].hints[1].text | Independence is what lets the variance of a sum split into a sum of variances. | correct | source S-l5 |
| l5-how-sure | screens[8].hints[2].text | Linear combination, variance of the sum, constant $\sigma^2$, add the squares, then estimate $\sigma$. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[8].feedback.correct | $\hat\beta$ is a weighted sum of the $y_i$, so its variance is $\sigma^2 / S_{xx}$. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[8].feedback.generic | Not quite right. Each line uses the one before it: start from the weighted sum. | correct | source S-l5 |
| l5-how-sure | screens[8].feedback.byKey.ind | The variance step needs $\hat\beta$ written as a sum first. Put the weighted sum above it. | correct | source S-l5 |
| l5-how-sure | screens[8].feedback.byKey.se | Estimating $\sigma$ by $s$ is the last step, once the variance is $\sigma^2 / S_{xx}$. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[8].feedback.byKey.sxx | Adding the squares needs $\sigma^2 \sum w_i^2$ first. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[8].explain.text | $\hat\beta$ is a linear combination of independent $y_i$, so its variance is the sum of $w_i^2 \sigma^2$. T... | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[9].prose | $$s^2 = \frac{\mathrm{SSE}}{n - 2}, \qquad \mathrm{SE}(\hat\beta) = \frac{s}{\sqrt{S_{xx}}}, \qquad \mathrm... | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[9].widget.options[0].text | $s / \sqrt n$ | correct | source S-l5 |
| l5-how-sure | screens[9].widget.options[1].text | $s / \sqrt{S_{xx}}$ | correct | source S-l5 |
| l5-how-sure | screens[9].widget.options[1].why | You used the slope's error. With $\bar x = 0$ the second term vanishes and $1/n$ is left. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[9].widget.options[2].text | $s$ | correct | source S-l5 |
| l5-how-sure | screens[9].widget.options[2].why | You took the error of one point. The intercept at $\bar x$ is an average of $n$ points. | correct | source S-l5 |
| l5-how-sure | screens[9].widget.options[3].text | $0$ | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[9].widget.options[3].why | You removed the noise along with $\bar x^2$. Centring removes only the $\bar x^2$ term. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[9].hints[0].text | Set $\bar x = 0$ in the formula. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[9].hints[1].text | The term $\bar x^2 / S_{xx}$ becomes 0. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[9].hints[2].text | What is left is $s\sqrt{1/n}$. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[9].feedback.correct | At $\bar x = 0$ the intercept is the mean of $y$, with error $s / \sqrt n$. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[9].feedback.generic | Not quite right. Put $\bar x = 0$ into the intercept formula. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[9].explain.text | With $\bar x = 0$ the fitted line passes through $(0, \bar y)$, so $\hat\alpha = \bar y$. Its error is that... | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[10].prose | Sixty months of excess returns, in %: a stock against the market. The slope, the stock's **beta**, is $\hat... | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[10].canvas | canvas (scatter): 60 months. Fit: $\hat\beta = 1.30$ | correct | data refitted where a figure is printed from it (script B) |
| l5-how-sure | screens[10].widget.answer | key 0.2513 | correct | recomputed from the printed inputs (script A, B) |
| l5-how-sure | screens[10].widget.accept | 0.251, within 0.003: $s = \sqrt{3480/58} = 7.75$, then $7.75 / \sqrt{950}$. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[10].widget.wrong[0].value | slip value 7.746 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l5-how-sure | screens[10].widget.wrong[1].value | slip value 0.00815 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l5-how-sure | screens[10].widget.wrong[2].value | slip value 3.663 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l5-how-sure | screens[10].hints[0].text | First find $s$ with $n - 2 = 58$. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[10].hints[1].text | $s^2 = 3480 / 58 = 60$. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[10].hints[2].text | $s = 7.746$ and $\sqrt{950} = 30.82$. Divide. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[10].feedback.correct | $\mathrm{SE}(\hat\beta) = 0.25$. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[10].feedback.generic | Not quite right. Find $s$ from SSE and $n - 2$, then divide by $\sqrt{950}$. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[10].feedback.byKey.s | 7.75% is $s$, the stock's monthly idiosyncratic noise. Divide it by $\sqrt{950}$ for the error of beta. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[10].feedback.byKey.no-root | You divided $s$ by 950. Divide by $\sqrt{950} = 30.8$. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[10].feedback.byKey.ratio | You divided SSE by 950 without $n - 2$ or a square root. Find $s$ first. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[10].explain.text | $s = \sqrt{60} = 7.75$% a month, and $\sqrt{950} = 30.8$, so $\mathrm{SE}(\hat\beta) = 0.25$. A beta of 1.3... | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | screens[10].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l5-how-sure | summary.ideas[0] | A fitted slope is a random variable: fresh noise gives a fresh slope. Its standard deviation over repeated ... | correct | source S-l5 |
| l5-how-sure | summary.ideas[1] | Estimate the noise by $s^2 = \mathrm{SSE}/(n - 2)$: the line spends two degrees of freedom on $\hat\alpha$ ... | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | summary.ideas[2] | Because $\hat\beta = \sum w_i y_i$, its variance is $\sigma^2 / S_{xx}$. More data and more spread in $x$ b... | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | summary.formula.tex | \mathrm{SE}(\hat\beta) = \dfrac{s}{\sqrt{\sum (x_i - \bar x)^2}}, \quad s^2 = \dfrac{\mathrm{SSE}}{n - 2} | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | summary.formula.note | If every $x_i$ is equal the denominator is 0: the slope is not identified. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | summary.trap | $s$ is the typical miss of one point, not the slope's error. And divide SSE by $n - 2$, not $n - 1$. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | quiz[0].prose | You can afford four times as many observations at the same $x$ values. Or you can keep $n$ and spread every... | correct | source S-l5 |
| l5-how-sure | quiz[0].widget.options[0].text | Four times the data | correct | source S-l5 |
| l5-how-sure | quiz[0].widget.options[0].why | You counted observations as the only lever. Doubling the spread also multiplies $S_{xx}$ by 4. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | quiz[0].widget.options[1].text | Twice the spread | correct | source S-l5 |
| l5-how-sure | quiz[0].widget.options[1].why | You may have doubled $S_{xx}$ for four times the data. It quadruples too. | correct | source S-l5 |
| l5-how-sure | quiz[0].widget.options[2].text | They give the same standard error | correct | source S-l5 |
| l5-how-sure | quiz[0].widget.options[3].text | Neither changes it | correct | source S-l5 |
| l5-how-sure | quiz[0].widget.options[3].why | Both raise $S_{xx}$, which sits under the square root in the denominator. | correct | source S-l5 |
| l5-how-sure | quiz[0].feedback.correct | Both multiply $S_{xx}$ by 4, so both halve the error. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | quiz[0].feedback.generic | Not quite right. Work out $S_{xx}$ under each plan. | correct | source S-l5 |
| l5-how-sure | quiz[0].explain.text | Four times the data adds four copies of each square, so $S_{xx}$ grows 4 times. Doubling each distance from... | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | quiz[1].prose | A fit to $n = 27$ points has $\mathrm{SSE} = 100$ and $S_{xx} = \sum (x_i - \bar x)^2 = 16$. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | quiz[1].widget.answer | key 0.5 | correct | recomputed from the printed inputs (script A, B) |
| l5-how-sure | quiz[1].widget.accept | 0.5: $s = \sqrt{100/25} = 2$ and $2/\sqrt{16} = 0.5$. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | quiz[1].widget.wrong[0].value | slip value 2 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l5-how-sure | quiz[1].widget.wrong[1].value | slip value 0.125 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l5-how-sure | quiz[1].widget.wrong[2].value | slip value 0.4811 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l5-how-sure | quiz[1].feedback.correct | $s = 2$, so $\mathrm{SE} = 2/4 = 0.5$. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | quiz[1].feedback.generic | Not quite right. Divide SSE by $n - 2 = 25$, take the root, then divide by $\sqrt{16}$. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | quiz[1].feedback.byKey.s | 2 is $s$, the error of one point. Divide by $\sqrt{16} = 4$. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | quiz[1].feedback.byKey.no-root | You divided $s$ by 16. Divide by its square root, 4. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | quiz[1].feedback.byKey.by-n | You divided SSE by $n = 27$. The divisor is $n - 2 = 25$. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | quiz[1].explain.text | $s^2 = 100 / 25 = 4$, so $s = 2$. Then $\mathrm{SE}(\hat\beta) = 2 / \sqrt{16} = 0.5$. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | quiz[2].prose | From 60 months of data a stock's beta is $1.30$ with standard error $0.25$. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | quiz[2].widget.options[0].text | No: 1.30 is only 1.2 standard errors above 1 | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | quiz[2].widget.options[1].text | Yes, because 1.30 is above 1 | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | quiz[2].widget.options[1].why | You compared the estimate with 1 and ignored its error. A gap of 0.30 is about one standard error. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | quiz[2].widget.options[2].text | Yes, because 0.25 is small next to 1.30 | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | quiz[2].widget.options[2].why | You compared the error with the estimate itself. What matters is the gap to 1, which is 0.30. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | quiz[2].widget.options[3].text | No: beta is not different from 0 either | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | quiz[2].widget.options[3].why | You tested against 0. Beta is $1.30 / 0.25 = 5.2$ errors from 0, so it is clearly positive. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | quiz[2].feedback.correct | The gap to 1 is about one standard error: well within the noise. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | quiz[2].feedback.generic | Not quite right. Measure the gap to 1 in standard errors. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | quiz[2].explain.text | $(1.30 - 1) / 0.25 = 1.2$. A miss of 1.2 standard errors happens about a quarter of the time by chance. The... | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | quiz[3].prose | Thirty-six months of returns. The residual standard deviation is $s = 6$% a month and the market's $S_{xx} ... | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | quiz[3].widget.answer | key 0.2535 | correct | recomputed from the printed inputs (script A, B) |
| l5-how-sure | quiz[3].widget.accept | 0.254, within 0.005: $6 / \sqrt{560} = 6 / 23.66$. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | quiz[3].widget.wrong[0].value | slip value 0.0107 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l5-how-sure | quiz[3].widget.wrong[1].value | slip value 1.0 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l5-how-sure | quiz[3].feedback.correct | $6 / 23.66 = 0.25$. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | quiz[3].feedback.generic | Not quite right. Divide $s$ by $\sqrt{S_{xx}}$. | correct | source S-l5 |
| l5-how-sure | quiz[3].feedback.byKey.no-root | You divided by 560. Divide by $\sqrt{560} = 23.7$. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | quiz[3].feedback.byKey.root-n | You divided by $\sqrt{36}$, the number of months. The slope's error uses $\sqrt{S_{xx}}$. | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l5-how-sure | quiz[3].explain.text | $\sqrt{560} = 23.66$, so $\mathrm{SE}(\hat\beta) = 6 / 23.66 = 0.254$. Three years of monthly data pin beta... | correct | figures re-run at printed precision (script A, B); source S-l5 |
| l6-is-slope-zero | objectives[0] | Test a coefficient with a $t$ statistic. | correct | source S-l6 |
| l6-is-slope-zero | objectives[1] | Build a confidence interval for a slope and test against values other than zero | correct | source S-l6 |
| l6-is-slope-zero | screens[0].prose | Twelve months of a trading signal against the next month's return. The fitted slope is $\hat\beta = 0.30$: ... | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[0].canvas | canvas (scatter): 12 months. Fit: $\hat\beta = 0.30$, $\mathrm{SE}(\hat\beta) = 0.20$ | correct | data refitted where a figure is printed from it (script B) |
| l6-is-slope-zero | screens[0].widget.answer | key 1.5 | correct | recomputed from the printed inputs (script A, B) |
| l6-is-slope-zero | screens[0].widget.accept | 1.5: $0.30 / 0.20$. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[0].widget.wrong[0].value | slip value 0.06 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l6-is-slope-zero | screens[0].widget.wrong[1].value | slip value 0.1 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l6-is-slope-zero | screens[0].widget.wrong[2].value | slip value 0.667 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l6-is-slope-zero | screens[0].hints[0].text | Distance in standard errors means dividing by the standard error. | correct | source S-l6 |
| l6-is-slope-zero | screens[0].hints[1].text | The distance from zero is 0.30. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[0].hints[2].text | $0.30 / 0.20$. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[0].feedback.correct | 1.5 standard errors. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[0].feedback.generic | Not quite right. Divide the slope's distance from zero by its standard error. | correct | source S-l6 |
| l6-is-slope-zero | screens[0].feedback.byKey.product | You multiplied the slope by its error. Divide instead: $0.30 / 0.20$. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[0].feedback.byKey.gap | You subtracted the error from the slope. A distance in errors is a ratio: $0.30 / 0.20$. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[0].feedback.byKey.flip | You divided the error by the slope. Put the slope on top: $0.30 / 0.20 = 1.5$. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[0].explain.text | $0.30 / 0.20 = 1.5$. Suppose the true slope were zero: how often would noise alone push a fit 1.5 errors aw... | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[0].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l6-is-slope-zero | screens[1].prose | If the true slope is zero, the ratio $\hat\beta / \mathrm{SE}$ follows a $t$ distribution. The shaded tail ... | correct | source S-l6 |
| l6-is-slope-zero | screens[1].canvas | canvas (distribution) | correct | data refitted where a figure is printed from it (script B) |
| l6-is-slope-zero | screens[1].widget.answer | key 0.1645 | correct | recomputed from the printed inputs (script A, B) |
| l6-is-slope-zero | screens[1].widget.accept | 0.165, within 0.004: twice the shaded tail, $2 \times 0.0823$. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[1].widget.wrong[0].value | slip value 0.0823 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l6-is-slope-zero | screens[1].widget.wrong[1].value | slip value 0.8355 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l6-is-slope-zero | screens[1].widget.wrong[2].value | slip value 0.9177 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l6-is-slope-zero | screens[1].hints[0].text | Set the sliders back to 1.5 and 10. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[1].hints[1].text | The shaded tail covers only the right side. | correct | source S-l6 |
| l6-is-slope-zero | screens[1].hints[2].text | The left tail below $-1.5$ is the same size. Double the shaded value. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[1].feedback.correct | 0.165: about one data set in six. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[1].feedback.generic | Not quite right. Read the shaded tail at 1.5 and 10, then count both tails. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[1].feedback.byKey.one-tail | That is the right tail only. A slope of $-0.30$ would be just as surprising, so double it. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[1].feedback.byKey.inside | That is the chance of a ratio closer to 0 than 1.5. The question asks for the far side. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[1].feedback.byKey.left | That is everything below 1.5. The test needs the tails beyond $\pm 1.5$. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[1].explain.text | The tail beyond 1.5 holds 0.082, and the tail below $-1.5$ holds the same. Together that is 0.165, the **$p... | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[1].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l6-is-slope-zero | screens[2].prose | The ratio is the **$t$ statistic**, $t = \hat\beta / \mathrm{SE}(\hat\beta)$. Its degrees of freedom are th... | correct | source S-l6 |
| l6-is-slope-zero | screens[2].canvas | canvas (distribution): $t = 1.5$ for the signal | correct | data refitted where a figure is printed from it (script B) |
| l6-is-slope-zero | screens[2].widget.answer | key 10 | correct | recomputed from the printed inputs (script A, B) |
| l6-is-slope-zero | screens[2].widget.accept | 10: $12 - 2$. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[2].widget.wrong[0].value | slip value 11 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l6-is-slope-zero | screens[2].widget.wrong[1].value | slip value 12 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l6-is-slope-zero | screens[2].hints[0].text | How many numbers did the line estimate? | correct | source S-l6 |
| l6-is-slope-zero | screens[2].hints[1].text | The line estimated $\hat\alpha$ and $\hat\beta$. | correct | source S-l6 |
| l6-is-slope-zero | screens[2].hints[2].text | $12 - 2$. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[2].feedback.correct | $n - 2 = 10$. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[2].feedback.generic | Not quite right. Subtract the number of estimated coefficients from the number of points. | correct | source S-l6 |
| l6-is-slope-zero | screens[2].feedback.byKey.n1 | You used $n - 1$, as for a one-sample test. A line estimates two numbers, so subtract 2. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[2].feedback.byKey.n | You used all 12 points. Two were spent fitting $\hat\alpha$ and $\hat\beta$. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[2].explain.text | $s$ came from $\mathrm{SSE}/(n - 2)$, so the statistic carries $n - 2 = 10$ degrees of freedom. With 10 the... | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[2].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l6-is-slope-zero | screens[3].prose | The 95% confidence interval is $\hat\beta \pm t_{0.975}\,\mathrm{SE}(\hat\beta)$. Here $t_{0.975}$ cuts off... | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[3].canvas | canvas (distribution): The middle 95% of $t_{10}$ runs from $-2.228$ to $2.228$ | correct | data refitted where a figure is printed from it (script B) |
| l6-is-slope-zero | screens[3].widget.answer | key 0.7456 | correct | recomputed from the printed inputs (script A, B) |
| l6-is-slope-zero | screens[3].widget.accept | 0.746, within 0.003: $0.30 + 2.228 \times 0.20$. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[3].widget.wrong[0].value | slip value 0.692 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l6-is-slope-zero | screens[3].widget.wrong[1].value | slip value 0.5 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l6-is-slope-zero | screens[3].widget.wrong[2].value | slip value 2.528 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l6-is-slope-zero | screens[3].hints[0].text | Multiply the cut-off by the standard error first. | correct | source S-l6 |
| l6-is-slope-zero | screens[3].hints[1].text | $2.228 \times 0.20 = 0.446$. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[3].hints[2].text | Add 0.446 to 0.30. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[3].feedback.correct | 0.746. The interval runs from $-0.146$ to $0.746$. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[3].feedback.generic | Not quite right. Add $2.228 \times 0.20$ to 0.30. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[3].feedback.byKey.normal | You used 1.96, the normal cut-off. With 10 degrees of freedom the cut-off is 2.228. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[3].feedback.byKey.one-se | You added one standard error. A 95% interval reaches 2.228 errors out. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[3].feedback.byKey.no-se | You added 2.228 itself. The cut-off is in standard errors, so multiply by 0.20 first. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[3].explain.text | $0.30 \pm 2.228 \times 0.20$ gives $-0.146$ to $0.746$. The interval contains 0, which matches $p = 0.165 >... | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[4].prose | A stock's beta from 60 months is $\hat\beta = 1.30$ with standard error 0.25. The question is not whether b... | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[4].canvas | canvas (distribution): $t_{58}$: 2.5% of it lies beyond 2.00 | correct | data refitted where a figure is printed from it (script B) |
| l6-is-slope-zero | screens[4].widget.answer | key 1.2 | correct | recomputed from the printed inputs (script A, B) |
| l6-is-slope-zero | screens[4].widget.accept | 1.2: $(1.30 - 1) / 0.25$. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[4].widget.wrong[0].value | slip value 5.2 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l6-is-slope-zero | screens[4].widget.wrong[1].value | slip value 0.3 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l6-is-slope-zero | screens[4].widget.wrong[2].value | slip value -1.2 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l6-is-slope-zero | screens[4].hints[0].text | Measure the distance from the null value, not from 0. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[4].hints[1].text | The distance from 1 is 0.30. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[4].hints[2].text | $(1.30 - 1) / 0.25$. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[4].feedback.correct | $t = 1.2$, so $p = 0.235$. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[4].feedback.generic | Not quite right. Subtract 1, then divide by 0.25. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[4].feedback.byKey.vs-zero | You tested against 0: $1.30 / 0.25 = 5.2$. The question is about 1, so subtract 1 first. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[4].feedback.byKey.no-se | 0.30 is the gap in beta units. Divide by the error, 0.25, to put it in standard errors. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[4].feedback.byKey.flip | You subtracted the wrong way round. The estimate minus the null value is $+0.30$. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[4].explain.text | $t = (1.30 - 1)/0.25 = 1.2$ on 58 degrees of freedom, so $p = 0.235$. The beta is far from 0 but not clearl... | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[5].prose | A fit to just $n = 3$ points gives $\hat\beta = 2.0$ with standard error 0.5, so $t = 4.0$. That leaves $3 ... | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[5].canvas | canvas (distribution): $t_1$: the 5% two-sided cut-off is 12.71 | correct | data refitted where a figure is printed from it (script B) |
| l6-is-slope-zero | screens[5].widget.options[0].text | No: with 1 degree of freedom, $p = 0.156$ | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[5].widget.options[1].text | Yes: 4.0 is far beyond 1.96 | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[5].widget.options[1].why | You used the normal cut-off. With 1 degree of freedom the cut-off is 12.71. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[5].widget.options[2].text | Yes: $p = 0.00006$ | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[5].widget.options[2].why | That is the normal tail beyond 4. The $t_1$ tails are far fatter. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[5].widget.options[3].text | The test cannot be computed with 3 points | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[5].widget.options[3].why | It can: $s$ exists with one degree of freedom. The test is just very weak. | correct | source S-l6 |
| l6-is-slope-zero | screens[5].hints[0].text | Which cut-off applies with 1 degree of freedom? | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[5].hints[1].text | The caption gives the 5% cut-off for $t_1$. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[5].hints[2].text | 4.0 is below 12.71, so $p > 0.05$. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[5].feedback.correct | Not significant: $p = 0.156$. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[5].feedback.generic | Not quite right. Compare 4.0 with the $t_1$ cut-off, 12.71. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[5].feedback.byKey.normal | You used 1.96, the normal cut-off. One degree of freedom makes $s$ very noisy, and the cut-off rises to 12.71. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[5].feedback.byKey.normal-p | You read the normal tail. With one degree of freedom the two tails beyond 4 hold 0.156. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[5].explain.text | One degree of freedom leaves $s$ almost unknown, so the $t$ tails are very fat. The 5% cut-off is 12.71, no... | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[6].prose | A signal's slope from 24 months is $\hat\beta = 0.40$ with standard error 0.30, so $t = 1.33$ and $p = 0.19... | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[6].canvas | canvas (distribution): $t_{22}$, shaded beyond 1.33 | correct | data refitted where a figure is printed from it (script B) |
| l6-is-slope-zero | screens[6].widget.options[0].text | They cannot tell: slopes from $-0.22$ to $1.02$ all fit | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[6].widget.options[1].text | The signal has no relationship with returns | correct | source S-l6 |
| l6-is-slope-zero | screens[6].widget.options[1].why | You read not significant as zero. The interval holds 1.02, a strong effect, as well as 0. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[6].widget.options[2].text | There is a 19.6% chance the true slope is zero | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[6].widget.options[2].why | You read $p$ as the chance the null is true. It is the chance of data this extreme if the slope were zero. | correct | source S-l6 |
| l6-is-slope-zero | screens[6].widget.options[3].text | The signal adds exactly 0.40% per point | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[6].widget.options[3].why | You took the estimate at face value. Its error is 0.30, almost as large as the slope. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[6].hints[0].text | What range of slopes is consistent with the data? | correct | source S-l6 |
| l6-is-slope-zero | screens[6].hints[1].text | Look at the interval, not just the $p$-value. | correct | source S-l6 |
| l6-is-slope-zero | screens[6].hints[2].text | The interval contains 0, but it also contains slopes near 1. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[6].feedback.correct | Absence of evidence is not evidence of absence. | correct | source S-l6 |
| l6-is-slope-zero | screens[6].feedback.generic | Not quite right. Ask which slopes the interval rules out. | correct | source S-l6 |
| l6-is-slope-zero | screens[6].feedback.byKey.none | You read not significant as no relationship. With 24 months the test has low power: a real slope of 0.40 is... | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[6].feedback.byKey.prob-null | You read $p$ as the chance the slope is zero. A $p$-value assumes the slope is zero and asks how surprising... | correct | source S-l6 |
| l6-is-slope-zero | screens[6].explain.text | The test failed to reject zero, but the interval also holds slopes up to 1.02. With 24 months it catches a ... | correct | power = P(\|T\| > 2.074), T noncentral t with 22 df and ncp 1.333: 0.247 (script part B); pointer: testing l6 is "Power and sample size" |
| l6-is-slope-zero | screens[7].prose | Under the model $y_i = \alpha + \beta x_i + \epsilon_i$ with $\epsilon_i \sim N(0, \sigma^2)$ independent, ... | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[7].widget.lines[0].text | $Z = \dfrac{\hat\beta - \beta}{\sigma / \sqrt{S_{xx}}} \sim N(0, 1)$: $\hat\beta$ is a weighted sum of norm... | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[7].widget.lines[1].text | $V = (n - 2)s^2 / \sigma^2 \sim \chi^2_{n-2}$, independent of $Z$: the residuals have $n - 2$ free directions | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[7].widget.lines[2].text | $T = \dfrac{Z}{\sqrt{V / (n - 2)}} \sim t_{n-2}$: the definition of a $t$ variable | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[7].widget.lines[3].text | $T = \dfrac{\hat\beta - \beta}{s / \sqrt{S_{xx}}} = \dfrac{\hat\beta - \beta}{\mathrm{SE}(\hat\beta)}$: the... | correct | source S-l6 |
| l6-is-slope-zero | screens[7].widget.answer[0] | z | correct | source S-l6 |
| l6-is-slope-zero | screens[7].widget.answer[1] | chi | correct | source S-l6 |
| l6-is-slope-zero | screens[7].widget.answer[2] | ratio | correct | source S-l6 |
| l6-is-slope-zero | screens[7].widget.answer[3] | cancel | correct | source S-l6 |
| l6-is-slope-zero | screens[7].widget.same[0][0] | z | correct | source S-l6 |
| l6-is-slope-zero | screens[7].widget.same[0][1] | chi | correct | source S-l6 |
| l6-is-slope-zero | screens[7].hints[0].text | A $t$ variable is a standard normal over the root of a scaled chi-squared. | correct | source S-l6 |
| l6-is-slope-zero | screens[7].hints[1].text | Build the two ingredients first, in either order. | correct | source S-l6 |
| l6-is-slope-zero | screens[7].hints[2].text | Standardise $\hat\beta$, then use $s^2$, then form the ratio, then cancel $\sigma$. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[7].feedback.correct | $\sigma$ cancels, leaving a statistic we can compute. | correct | source S-l6 |
| l6-is-slope-zero | screens[7].feedback.generic | Not quite right. Make the normal and the chi-squared pieces before you divide. | correct | source S-l6 |
| l6-is-slope-zero | screens[7].feedback.byKey.ratio | The ratio needs both $Z$ and $V$ defined first. | correct | source S-l6 |
| l6-is-slope-zero | screens[7].feedback.byKey.cancel | Cancelling $\sigma$ is the last step, once $T$ is a ratio. | correct | source S-l6 |
| l6-is-slope-zero | screens[7].explain.text | $Z$ uses the unknown $\sigma$, and $V$ uses it too. In the ratio $\sigma$ cancels, and what is left is $(\h... | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[8].prose | To test $\beta = \beta_0$: $$t = \frac{\hat\beta - \beta_0}{\mathrm{SE}(\hat\beta)} \sim t_{n-2}, \qquad p ... | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[8].widget.options[0].text | $\|t\| > t_{0.975,\,n-2}$ | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[8].widget.options[1].text | $p > 0.05$ | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[8].widget.options[1].why | You flipped the rule. A large $p$ means $\beta_0$ is inside the interval. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[8].widget.options[2].text | $\|t\| > 1.96$, whatever $n$ is | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[8].widget.options[2].why | 1.96 is right only for large $n$. With few points the cut-off is larger. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[8].widget.options[3].text | $\mathrm{SE}(\hat\beta) < \hat\beta$ | correct | source S-l6 |
| l6-is-slope-zero | screens[8].widget.options[3].why | You compared the error with the estimate. The gap to $\beta_0$ must exceed $t_{0.975}$ errors. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[8].hints[0].text | The interval is $\hat\beta$ plus or minus a number of errors. | correct | source S-l6 |
| l6-is-slope-zero | screens[8].hints[1].text | $\beta_0$ is outside when the gap is more than $t_{0.975}$ errors. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[8].hints[2].text | Divide the gap by the error: that is $\|t\|$. | correct | source S-l6 |
| l6-is-slope-zero | screens[8].feedback.correct | The interval and the two-sided 5% test always agree. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[8].feedback.generic | Not quite right. Write when $\|\hat\beta - \beta_0\|$ exceeds $t_{0.975}\,\mathrm{SE}$. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[8].explain.text | $\beta_0$ lies outside $\hat\beta \pm t_{0.975}\mathrm{SE}$ when $\|\hat\beta - \beta_0\| > t_{0.975}\mathr... | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[9].prose | A strategy's 36-month record, regressed on the market, gives a monthly alpha of 0.45% with standard error 0... | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[9].widget.tests | code widget: 6 hidden tests, model solution, starter | correct | solution passes, starter fails, each mutant first fails the test whose line names it (script D) |
| l6-is-slope-zero | screens[9].widget.how | Check runs 6 hidden tests. Each returns [t, p] rounded to 6 places and compared with `math.isclose`. The fi... | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[9].hints[0].text | $t$ is the distance from `null` in standard errors. | correct | source S-l6 |
| l6-is-slope-zero | screens[9].hints[1].text | `stats.t.sf(abs(t), n - 2)` is one tail beyond $\|t\|$. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[9].hints[2].text | Double the one tail for a two-sided $p$-value. | correct | source S-l6 |
| l6-is-slope-zero | screens[9].feedback.correct | For the strategy, $t = 1.5$ and $p = 0.143$: not evidence of skill yet. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[9].feedback.generic | Not quite right. Check the sign handling with `abs(t)` and the degrees of freedom, $n - 2$. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | screens[9].explain.text | The alpha is 1.5 errors from zero, and $p = 0.143$. One no-skill strategy in seven would land this far from... | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | summary.ideas[0] | $t = (\hat\beta - \beta_0)/\mathrm{SE}(\hat\beta)$ measures the gap to the null value in standard errors, w... | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | summary.ideas[1] | The two-sided $p$-value counts both tails. The 95% interval $\hat\beta \pm t_{0.975}\mathrm{SE}$ excludes $... | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | summary.ideas[2] | Significant does not mean causal, and not significant does not mean zero: read the interval. | correct | source S-l6 |
| l6-is-slope-zero | summary.formula.tex | t = \dfrac{\hat\beta - \beta_0}{\mathrm{SE}(\hat\beta)} \sim t_{n-2} | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | summary.formula.note | With very few points the cut-off is huge: 12.71 for $n = 3$. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | summary.trap | Not significant is not no relationship. With little data the test has low power, so the interval is wide. | correct | source S-l6 |
| l6-is-slope-zero | quiz[0].prose | Across 500 stocks, next year's return is regressed on the number of analysts covering each stock. The slope... | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | quiz[0].widget.options[0].text | Coverage and returns are related; this alone does not show coverage causes returns | correct | source S-l6 |
| l6-is-slope-zero | quiz[0].widget.options[1].text | Adding an analyst raises a stock's return | correct | source S-l6 |
| l6-is-slope-zero | quiz[0].widget.options[1].why | You read significance as cause. Large, liquid firms attract analysts and differ in many other ways. | correct | source S-l6 |
| l6-is-slope-zero | quiz[0].widget.options[2].text | Each analyst adds 4.1% to the return | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | quiz[0].widget.options[2].why | You read the $t$ statistic as the slope. $t$ measures evidence, not size. | correct | source S-l6 |
| l6-is-slope-zero | quiz[0].widget.options[3].text | The effect is real with probability 0.9999 | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | quiz[0].widget.options[3].why | You read $1 - p$ as the chance the effect is real. A $p$-value is not that. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | quiz[0].feedback.correct | Significant means hard to explain by luck alone, not causal. | correct | source S-l6 |
| l6-is-slope-zero | quiz[0].feedback.generic | Not quite right. Separate evidence of a link from evidence of cause. | correct | source S-l6 |
| l6-is-slope-zero | quiz[0].explain.text | $t = 4.1$ says a slope this far from zero would be very rare if the true slope were zero. It says nothing a... | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | quiz[1].prose | A fit to $n = 22$ points gives $\hat\beta = 0.80$ with standard error 0.25. With 20 degrees of freedom $t_{... | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | quiz[1].widget.answer | key 0.2785 | correct | recomputed from the printed inputs (script A, B) |
| l6-is-slope-zero | quiz[1].widget.accept | 0.279, within 0.003: $0.80 - 2.086 \times 0.25$. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | quiz[1].widget.wrong[0].value | slip value 0.31 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l6-is-slope-zero | quiz[1].widget.wrong[1].value | slip value 0.55 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l6-is-slope-zero | quiz[1].feedback.correct | $0.80 - 0.52 = 0.28$. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | quiz[1].feedback.generic | Not quite right. Subtract $2.086 \times 0.25$ from 0.80. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | quiz[1].feedback.byKey.normal | You used 1.96. With 20 degrees of freedom the cut-off is 2.086. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | quiz[1].feedback.byKey.one-se | You went one error down. A 95% interval reaches 2.086 errors. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | quiz[1].explain.text | $2.086 \times 0.25 = 0.522$, so the interval runs from 0.279 to 1.322. It excludes 0, so the slope is signi... | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | quiz[2].prose | A utility stock's beta from 60 months is $\hat\beta = 0.85$ with standard error 0.05. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | quiz[2].widget.options[0].text | $t = -3.0$, $p = 0.004$: beta is below 1 | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | quiz[2].widget.options[1].text | $t = 17$: beta is above 1 | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | quiz[2].widget.options[1].why | You tested against 0: $0.85 / 0.05 = 17$. Subtract 1 first. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | quiz[2].widget.options[2].text | 0.85 is close to 1, so beta is 1 | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | quiz[2].widget.options[2].why | You judged the gap by eye. The error is only 0.05, so a gap of 0.15 is three errors. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | quiz[2].widget.options[3].text | $t = 3.0$: beta is above 1 | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | quiz[2].widget.options[3].why | You subtracted the wrong way round. $0.85 - 1 = -0.15$. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | quiz[2].feedback.correct | Three errors below 1: a defensive stock. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | quiz[2].feedback.generic | Not quite right. Compute $(0.85 - 1)/0.05$. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | quiz[2].explain.text | $t = (0.85 - 1)/0.05 = -3.0$ on 58 degrees of freedom, and $p = 0.004$. The stock moves clearly less than t... | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | quiz[3].prose | A slope has $t = 2.5$ on 30 degrees of freedom. $P(T_{30} > 2.5) = 0.0091$. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | quiz[3].widget.answer | key 0.0181 | correct | recomputed from the printed inputs (script A, B) |
| l6-is-slope-zero | quiz[3].widget.accept | 0.018: $2 \times 0.0091$. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | quiz[3].widget.wrong[0].value | slip value 0.0091 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l6-is-slope-zero | quiz[3].widget.wrong[1].value | slip value 0.9909 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l6-is-slope-zero | quiz[3].feedback.correct | $p = 0.018$. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l6-is-slope-zero | quiz[3].feedback.generic | Not quite right. Count both tails. | correct | source S-l6 |
| l6-is-slope-zero | quiz[3].feedback.byKey.one | That is one tail. A slope as far below zero counts too, so double it. | correct | source S-l6 |
| l6-is-slope-zero | quiz[3].feedback.byKey.complement | That is the chance of a smaller statistic. The $p$-value is the far tails. | correct | source S-l6 |
| l6-is-slope-zero | quiz[3].explain.text | Each tail beyond $\pm 2.5$ holds 0.0091, so $p = 0.018$. The slope is significant at 5% but not at 1%. | correct | figures re-run at printed precision (script A, B); source S-l6 |
| l7-summary-table | objectives[0] | Explain every number in a statsmodels summary table. | correct | source S-l7 |
| l7-summary-table | objectives[1] | Fit a line with statsmodels and read its coefficients, errors and $R^2$ | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[0].prose | We regressed 60 hourly stock returns, in basis points, on an order-flow signal. The call was `sm.OLS(y, sm.... | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[0].canvas | canvas (console) | correct | data refitted where a figure is printed from it (script B) |
| l7-summary-table | screens[0].widget.answer[0] | l13 | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[0].hints[0].text | The slope is a coefficient. Look in the middle block. | correct | source S-l7 |
| l7-summary-table | screens[0].hints[1].text | The middle block has one row per coefficient. | correct | source S-l7 |
| l7-summary-table | screens[0].hints[2].text | One row is named after the predictor, `signal`. | correct | source S-l7 |
| l7-summary-table | screens[0].feedback.correct | The `signal` row holds the slope: 3.85 bp per unit of signal. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[0].feedback.generic | Not quite right. Find the row named after the predictor. | correct | source S-l7 |
| l7-summary-table | screens[0].feedback.byKey.l12 | That row is `const`, the intercept: the fitted return when the signal is 0. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[0].feedback.byKey.l3 | That line holds $R^2$, how much of the variance the line explains. The slope is in the coefficient block. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[0].feedback.byKey.l11 | That is the header of the coefficient block. The slope is in the row below it named `signal`. | correct | source S-l7 |
| l7-summary-table | screens[0].explain.text | The `signal` row holds its coefficient, 3.849, then its standard error, $t$, $p$-value and 95% interval. Th... | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[0].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l7-summary-table | screens[1].prose | The columns are `coef`, `std err`, `t`, `P>\|t\|` and the 95% interval. Check that they hang together. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[1].canvas | canvas (console) | correct | data refitted where a figure is printed from it (script B) |
| l7-summary-table | screens[1].widget.answer | key 2.959 | correct | recomputed from the printed inputs (script A, B) |
| l7-summary-table | screens[1].widget.accept | 2.959, within 0.003: $3.8492 / 1.301$. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[1].widget.wrong[0].value | slip value 0.338 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l7-summary-table | screens[1].widget.wrong[1].value | slip value 0.589 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l7-summary-table | screens[1].hints[0].text | Read the two numbers from the `signal` row. | correct | source S-l7 |
| l7-summary-table | screens[1].hints[1].text | coef is 3.8492 and std err is 1.301. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[1].hints[2].text | $3.8492 / 1.301$. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[1].feedback.correct | 2.959: exactly the `t` column. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[1].feedback.generic | Not quite right. Divide 3.8492 by 1.301. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[1].feedback.byKey.flip | You divided std err by coef. The $t$ statistic puts the coefficient on top. | correct | source S-l7 |
| l7-summary-table | screens[1].feedback.byKey.const | You read the `const` row. Use the `signal` row. | correct | source S-l7 |
| l7-summary-table | screens[1].explain.text | $t = 3.8492 / 1.301 = 2.959$, and `P>\|t\|` is its two-sided $p$-value on 58 degrees of freedom. With the u... | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[1].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l7-summary-table | screens[2].prose | Step through the rest of the table. Each step shades the lines it explains. | correct | source S-l7 |
| l7-summary-table | screens[2].canvas | canvas (console) | correct | data refitted where a figure is printed from it (script B) |
| l7-summary-table | screens[2].steps[0].caption | **R-squared** is the share of the variance of `ret_bp` the line explains: 13.1%. **Adj. R-squared** correct... | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[2].steps[0].canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l7-summary-table | screens[2].steps[1].caption | **F-statistic** tests every slope at once. With one predictor it is $t^2 = 2.959^2 = 8.76$, and **Prob (F-s... | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[2].steps[1].canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l7-summary-table | screens[2].steps[2].caption | **No. Observations** is $n = 60$. **Df Model** counts predictors, $k = 1$. **Df Residuals** is $n - k - 1 =... | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[2].steps[2].canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l7-summary-table | screens[2].steps[3].caption | **Log-Likelihood**, **AIC** and **BIC** score the fit for comparing models. Lower AIC or BIC is better. **C... | correct | source S-l7 |
| l7-summary-table | screens[2].steps[3].canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l7-summary-table | screens[2].steps[4].caption | **Omnibus** and **Jarque-Bera** test whether the residuals look normal: $p$ of 0.64 and 0.62, no alarm. **S... | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[2].steps[4].canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l7-summary-table | screens[2].steps[5].caption | **Durbin-Watson** near 2 means no autocorrelation in the residuals (level 3). **Cond. No.** warns of collin... | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[2].steps[5].canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l7-summary-table | screens[3].prose | Adding any predictor, even pure noise, never lowers $R^2$. The adjusted version charges for each one: $$\ba... | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[3].canvas | canvas (console) | correct | data refitted where a figure is printed from it (script B) |
| l7-summary-table | screens[3].widget.answer | key 0.1162 | correct | recomputed from the printed inputs (script A, B) |
| l7-summary-table | screens[3].widget.accept | 0.1162, within 0.0006: $1 - 0.8688 \times 59/58$. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[3].widget.wrong[0].value | slip value 0.1312 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l7-summary-table | screens[3].widget.wrong[1].value | slip value 0.1012 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l7-summary-table | screens[3].widget.wrong[2].value | slip value 0.1007 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l7-summary-table | screens[3].hints[0].text | Start with $1 - R^2 = 0.8688$. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[3].hints[1].text | The factor is $(60 - 1)/(60 - 1 - 1) = 59/58$. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[3].hints[2].text | $1 - 0.8688 \times 1.0172$. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[3].feedback.correct | 0.116, as printed on the Adj. R-squared line. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[3].feedback.generic | Not quite right. Multiply $1 - R^2$ by $59/58$ and subtract from 1. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[3].feedback.byKey.raw | That is $R^2$ itself. The adjustment scales $1 - R^2$ up by $59/58$. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[3].feedback.byKey.by-n | You used $n/(n - k - 1) = 60/58$. The top of the factor is $n - 1 = 59$. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[3].feedback.byKey.k | You charged for two predictors. Df Model is $k = 1$; the intercept is already in the $-1$. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[3].explain.text | $1 - 0.8688 \times 59/58 = 0.116$. Each extra predictor shrinks $n - k - 1$, so it must cut SSE enough to p... | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[3].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l7-summary-table | screens[4].prose | Every $t$ statistic and $p$-value in the table uses the degrees of freedom of $s$. | correct | source S-l7 |
| l7-summary-table | screens[4].canvas | canvas (console) | correct | data refitted where a figure is printed from it (script B) |
| l7-summary-table | screens[4].widget.answer[0] | l7 | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[4].hints[0].text | Two lines start with Df. | correct | source S-l7 |
| l7-summary-table | screens[4].hints[1].text | One counts predictors, the other what is left for the residuals. | correct | source S-l7 |
| l7-summary-table | screens[4].hints[2].text | The $t$ tests use $n - 2$, which is 58 here. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[4].feedback.correct | Df Residuals: $60 - 2 = 58$. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[4].feedback.generic | Not quite right. Find the line showing $n - 2$. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[4].feedback.byKey.l8 | Df Model is 1, the number of predictors. The $t$ tests use what is left: Df Residuals. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[4].feedback.byKey.l6 | That is $n = 60$. Two degrees of freedom went on the intercept and slope. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[4].explain.text | Df Residuals $= n - k - 1 = 58$ is the divisor in $s^2 = \mathrm{SSE}/58$. It is also the degrees of freedo... | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[4].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l7-summary-table | screens[5].prose | A colleague reads `P>\|t\|` = 0.558 on the first coefficient row. They conclude the model explains nothing. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[5].canvas | canvas (console) | correct | data refitted where a figure is printed from it (script B) |
| l7-summary-table | screens[5].widget.among[0] | l5 | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[5].widget.among[1] | l6 | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[5].widget.among[2] | l13 | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[5].hints[0].text | Which coefficient does the 0.558 belong to? | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[5].hints[1].text | The first row is the intercept. The test of the whole model is in the top block. | correct | source S-l7 |
| l7-summary-table | screens[5].hints[2].text | Prob (F-statistic) tests all slopes together. | correct | source S-l7 |
| l7-summary-table | screens[5].feedback.correct | The $F$ test, or the slope's $t$, answers it: $p = 0.004$. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[5].feedback.generic | Not quite right. Find the test of the slopes, not of the intercept. | correct | source S-l7 |
| l7-summary-table | screens[5].feedback.byKey.l12 | That is the intercept's test: is the average return zero when the signal is 0? It says nothing about the si... | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[5].feedback.byKey.l3 | $R^2$ measures how much is explained, but it is not a test. The $F$ line tests it. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[5].feedback.byKey.too-many | Tap just one line. | correct | source S-l7 |
| l7-summary-table | screens[5].explain.text | 0.558 is the $p$-value of `const`: it asks whether the return is zero when the signal is 0. The model's tes... | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[5].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l7-summary-table | screens[6].prose | Someone fitted the same data with `sm.OLS(y, x)`, forgetting `add_constant`. The line is forced through the... | correct | source S-l7 |
| l7-summary-table | screens[6].canvas | canvas (console): Off the right edge: $R^2$ (uncentred) 0.135, adjusted 0.120, $F$ 9.218. | correct | data refitted where a figure is printed from it (script B) |
| l7-summary-table | screens[6].widget.among[0] | l3 | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[6].widget.among[1] | l4 | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[6].widget.among[2] | l7 | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[6].widget.among[3] | l12 | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[6].hints[0].text | Compare with the first table. What is missing or renamed? | correct | source S-l7 |
| l7-summary-table | screens[6].hints[1].text | Look at the $R^2$ lines and the coefficient block. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[6].hints[2].text | The $R^2$ line now says uncentered. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[6].feedback.correct | The uncentered $R^2$, the lone `signal` row and Df Residuals of 59 all give it away. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[6].feedback.generic | Not quite right. Look for what differs from the table with a constant. | correct | source S-l7 |
| l7-summary-table | screens[6].explain.text | Without a constant the slope moves from 3.85 to 3.91 and Df Residuals rises to 59. $R^2$ is now uncentred: ... | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[6].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l7-summary-table | screens[7].prose | With one predictor, the explained sum of squares is $\mathrm{ESS} = \sum (\hat y_i - \bar y)^2$, and $F = \... | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[7].widget.lines[0].text | $F = \dfrac{\mathrm{ESS}/1}{\mathrm{SSE}/(n - 2)} = \dfrac{\mathrm{ESS}}{s^2}$: the $F$ statistic with $k = 1$ | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[7].widget.lines[1].text | $\mathrm{ESS} = \hat\beta^2 \sum (x_i - \bar x)^2 = \hat\beta^2 S_{xx}$: each $\hat y_i - \bar y = \hat\bet... | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[7].widget.lines[2].text | $F = \dfrac{\hat\beta^2 S_{xx}}{s^2} = \left(\dfrac{\hat\beta}{s / \sqrt{S_{xx}}}\right)^2$: regroup under ... | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[7].widget.lines[3].text | $F = \left(\dfrac{\hat\beta}{\mathrm{SE}(\hat\beta)}\right)^2 = t^2$: the denominator is the slope's standa... | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[7].widget.answer[0] | f1 | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[7].widget.answer[1] | f2 | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[7].widget.answer[2] | f3 | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[7].widget.answer[3] | f4 | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[7].hints[0].text | Start from the definition of $F$. | correct | source S-l7 |
| l7-summary-table | screens[7].hints[1].text | The fitted line passes through $(\bar x, \bar y)$, which gives $\hat y_i - \bar y$. | correct | source S-l7 |
| l7-summary-table | screens[7].hints[2].text | Definition, ESS in terms of $\hat\beta$, regroup, recognise SE. | correct | source S-l7 |
| l7-summary-table | screens[7].feedback.correct | $F = t^2$, so $8.76 = 2.959^2$. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[7].feedback.generic | Not quite right. Start from the definition and substitute ESS before regrouping. | correct | source S-l7 |
| l7-summary-table | screens[7].feedback.byKey.f3 | Regrouping needs ESS written as $\hat\beta^2 S_{xx}$ first. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[7].feedback.byKey.f4 | Recognising the standard error is the last step. | correct | source S-l7 |
| l7-summary-table | screens[7].explain.text | The fitted values sit on a line through $(\bar x, \bar y)$, so ESS is $\hat\beta^2 S_{xx}$. Dividing by $s^... | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[8].prose | Now run the fit. `res.params` and `res.bse` hold the coefficients and their standard errors, constant first... | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[8].widget.tests | code widget: 6 hidden tests, model solution, starter | correct | solution passes, starter fails, each mutant first fails the test whose line names it (script D) |
| l7-summary-table | screens[8].widget.how | Check runs 6 hidden tests, including the 60 hours from this lesson. It compares each of the 5 numbers with ... | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[8].hints[0].text | `sm.add_constant(x)` puts a column of ones before `x`. | correct | source S-l7 |
| l7-summary-table | screens[8].hints[1].text | `sm.OLS(y, X).fit()` returns the results object. | correct | source S-l7 |
| l7-summary-table | screens[8].hints[2].text | `X = sm.add_constant(np.array(x, dtype=float))`, then `res = sm.OLS(np.array(y, dtype=float), X).fit()`. | correct | source S-l7 |
| l7-summary-table | screens[8].feedback.correct | For the lesson's data: 0.5985, 3.8492, 1.0166, 1.3007 and 0.1312. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[8].feedback.generic | Not quite right. Check that `X` has the column of ones and that `y` comes first in `sm.OLS`. | correct | source S-l7 |
| l7-summary-table | screens[8].explain.text | `add_constant` is what puts $\hat\alpha$ in the model. `sm.OLS` takes `y` first, then `X`. The rounded valu... | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[9].prose | Five years of a fund's monthly excess return, in %, regressed on three factors. They are the market (`mkt`)... | correct | source S-l7 |
| l7-summary-table | screens[9].canvas | canvas (console) | correct | data refitted where a figure is printed from it (script B) |
| l7-summary-table | screens[9].widget.options[0].text | When value beats growth by 1% in a month, the fund tends to return 0.28% less, other factors fixed | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[9].widget.options[1].text | The fund loses 0.28% a month from its value exposure | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[9].widget.options[1].why | You read a sensitivity as a return. The fund loses only in months when value beats growth. | correct | source S-l7 |
| l7-summary-table | screens[9].widget.options[2].text | The fund and the value factor are negatively correlated, so $\beta_{hml} = -0.28$ is its correlation | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[9].widget.options[2].why | A coefficient is a slope in % per %, not a correlation. It also holds the other factors fixed. | correct | source S-l7 |
| l7-summary-table | screens[9].widget.options[3].text | The coefficient is not significant, so the fund has no value tilt | correct | source S-l7 |
| l7-summary-table | screens[9].widget.options[3].why | You read the wrong column. $t = -4.66$ and $p = 0.000$: the tilt is clear. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[9].hints[0].text | A coefficient is a slope: the change in $y$ per unit change in its factor. | correct | source S-l7 |
| l7-summary-table | screens[9].hints[1].text | Read the `hml` row: coef $-0.2765$, $t = -4.66$. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[9].hints[2].text | Negative means the fund does worse when value beats growth, holding mkt and smb fixed. | correct | source S-l7 |
| l7-summary-table | screens[9].feedback.correct | A growth tilt: $-0.28$% per 1% of value premium. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[9].feedback.generic | Not quite right. Read the coefficient as % of fund return per 1% of factor return. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[9].explain.text | Each coefficient is a sensitivity with the other factors held fixed. The fund gains 0.98% per 1% of market ... | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | screens[9].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l7-summary-table | summary.ideas[0] | Each coefficient row is coef, std err, $t = $ coef/std err, its two-sided $p$-value on Df Residuals, and th... | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | summary.ideas[1] | $R^2$ is the share of variance explained; adjusted $R^2$ charges for each predictor. The $F$ test checks al... | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | summary.ideas[2] | Without `add_constant` the line goes through the origin and the $R^2$ printed is uncentred. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | summary.formula.tex | \bar R^2 = 1 - (1 - R^2)\dfrac{n - 1}{n - k - 1} | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | summary.formula.note | A new predictor raises $\bar R^2$ only if its $\|t\| > 1$. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | summary.trap | The `const` row's $p$-value tests the intercept, not the model. Read Prob (F-statistic) for that. | correct | source S-l7 |
| l7-summary-table | quiz[0].prose | A summary shows `const` with `P>\|t\|` = 0.40 and the only predictor with `P>\|t\|` = 0.001. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | quiz[0].widget.options[0].text | The predictor is strongly related to $y$; the intercept may be zero | correct | source S-l7 |
| l7-summary-table | quiz[0].widget.options[1].text | The model is weak, because its first $p$-value is 0.40 | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | quiz[0].widget.options[1].why | You read the intercept's $p$-value as the model's. The model's test is the slope's or the $F$ test. | correct | source S-l7 |
| l7-summary-table | quiz[0].widget.options[2].text | The two $p$-values average to 0.2, so nothing is significant | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | quiz[0].widget.options[2].why | $p$-values are not averaged. Each row tests its own coefficient. | correct | source S-l7 |
| l7-summary-table | quiz[0].widget.options[3].text | Drop the predictor: its $p$-value is the smaller one | correct | source S-l7 |
| l7-summary-table | quiz[0].widget.options[3].why | You flipped the rule. A small $p$-value is evidence the coefficient is not zero. | correct | source S-l7 |
| l7-summary-table | quiz[0].feedback.correct | Each row tests its own coefficient. | correct | source S-l7 |
| l7-summary-table | quiz[0].feedback.generic | Not quite right. Ask which coefficient each $p$-value belongs to. | correct | source S-l7 |
| l7-summary-table | quiz[0].explain.text | 0.40 tests the intercept: is the mean of $y$ zero when $x$ is 0? 0.001 tests the slope. With one predictor ... | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | quiz[1].prose | A regression with $k = 3$ predictors on $n = 25$ points has $R^2 = 0.30$. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | quiz[1].widget.answer | key 0.2 | correct | recomputed from the printed inputs (script A, B) |
| l7-summary-table | quiz[1].widget.accept | 0.20: $1 - 0.70 \times 24/21$. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | quiz[1].widget.wrong[0].value | slip value 0.3 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l7-summary-table | quiz[1].widget.wrong[1].value | slip value 0.1667 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l7-summary-table | quiz[1].feedback.correct | $1 - 0.70 \times 24/21 = 0.20$. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | quiz[1].feedback.generic | Not quite right. Use $1 - (1 - R^2)(n - 1)/(n - k - 1)$. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | quiz[1].feedback.byKey.raw | That is $R^2$. The adjustment charges for three predictors. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | quiz[1].feedback.byKey.by-n | You used $n = 25$ on top. The factor is $(n - 1)/(n - k - 1) = 24/21$. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | quiz[1].explain.text | $(n - 1)/(n - k - 1) = 24/21 = 1.143$, so $\bar R^2 = 1 - 0.70 \times 1.143 = 0.20$. Three predictors cost ... | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | quiz[2].prose | A regression with one predictor reports the slope's $t = -2.5$. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | quiz[2].widget.answer | key 6.25 | correct | recomputed from the printed inputs (script A, B) |
| l7-summary-table | quiz[2].widget.accept | 6.25: $(-2.5)^2$. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | quiz[2].widget.wrong[0].value | slip value -6.25 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l7-summary-table | quiz[2].widget.wrong[1].value | slip value 2.5 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l7-summary-table | quiz[2].feedback.correct | $F = t^2 = 6.25$. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | quiz[2].feedback.generic | Not quite right. With one predictor $F = t^2$. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | quiz[2].feedback.byKey.neg | A square is never negative. $F = (-2.5)^2 = 6.25$. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | quiz[2].feedback.byKey.abs | You took $\|t\|$. $F$ is its square. | correct | source S-l7 |
| l7-summary-table | quiz[2].explain.text | With one predictor $F = t^2 = 6.25$, and its $p$-value equals the slope's two-sided $p$-value. The sign of ... | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | quiz[3].prose | Two return models are fitted on the same ten years. Model A has adjusted $R^2 = 0.62$; model B has 0.55. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | quiz[3].widget.options[0].text | We cannot tell from these numbers: test both on data they were not fitted to | correct | source S-l7 |
| l7-summary-table | quiz[3].widget.options[1].text | Model A, because its adjusted $R^2$ is higher | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | quiz[3].widget.options[1].why | You read adjusted $R^2$ as forecast skill. It penalises predictors, but it is still measured on the fitting... | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | quiz[3].widget.options[2].text | Model B, because a lower $R^2$ means less overfitting | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | quiz[3].widget.options[2].why | A lower in-sample fit is no guarantee of a better forecast either. | correct | source S-l7 |
| l7-summary-table | quiz[3].widget.options[3].text | Both equally, because both are significant | correct | source S-l7 |
| l7-summary-table | quiz[3].widget.options[3].why | Significance in sample says nothing about which forecasts better. | correct | source S-l7 |
| l7-summary-table | quiz[3].feedback.correct | Forecasting skill is measured out of sample. | correct | source S-l7 |
| l7-summary-table | quiz[3].feedback.generic | Not quite right. Ask which data the adjusted $R^2$ was measured on. | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l7-summary-table | quiz[3].explain.text | Adjusted $R^2$ charges for predictors, but it is still computed on the data used to fit. A model tuned to t... | correct | figures re-run at printed precision (script A, B); source S-l7 |
| l8-alpha-and-beta | objectives[0] | Regress a stock on the market and interpret alpha and beta. | correct | source S-l8 |
| l8-alpha-and-beta | objectives[1] | Judge whether an alpha is real from its standard error | correct | source S-l8 |
| l8-alpha-and-beta | screens[0].prose | Thirty-six months. Each point is one month: the market's return above cash against a stock's return above c... | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[0].canvas | canvas (scatter): Fit: $\hat y = 0.25 + 1.20x$ | correct | data refitted where a figure is printed from it (script B) |
| l8-alpha-and-beta | screens[0].widget.answer | key 0.0025 | correct | recomputed from the printed inputs (script A, B) |
| l8-alpha-and-beta | screens[0].widget.accept | 0.25%: the line at $x = 0$ is its intercept. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[0].widget.wrong[0].value | slip value 0.012 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l8-alpha-and-beta | screens[0].widget.wrong[1].value | slip value 0 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l8-alpha-and-beta | screens[0].widget.wrong[2].value | slip value 0.0145 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l8-alpha-and-beta | screens[0].hints[0].text | A market excess return of 0 means $x = 0$. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[0].hints[1].text | Put $x = 0$ into $\hat y = 0.25 + 1.20x$. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[0].hints[2].text | The slope term vanishes, leaving 0.25. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[0].feedback.correct | 0.25% a month: the part of the stock's return the market does not explain. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[0].feedback.generic | Not quite right. Read the line at $x = 0$. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[0].feedback.byKey.slope | 1.20 is the slope: the extra stock return per 1% of market. At $x = 0$ only the intercept is left. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[0].feedback.byKey.zero | You assumed a stock earns nothing when the market is flat. The line says 0.25% on average. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[0].feedback.byKey.sum | You added the slope to the intercept. That is the prediction at $x = 1$, not 0. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[0].explain.text | At $x = 0$ the line gives its intercept, 0.25%. The slope, 1.20, is the stock's **beta**: its exposure to t... | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[1].prose | Keep the slope at 1.20 and slide the line up and down. The corner shows the sum of squared residuals. Try $... | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[1].canvas | canvas (scatter) | correct | data refitted where a figure is printed from it (script B) |
| l8-alpha-and-beta | screens[1].widget.options[0].text | About 3%: the data barely prefer one alpha | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[1].widget.options[1].text | It roughly doubles | correct | source S-l8 |
| l8-alpha-and-beta | screens[1].widget.options[1].why | Look at the corner again at $\alpha = 1.1$. The sum moves from 850 to about 876. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[1].widget.options[1].canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l8-alpha-and-beta | screens[1].widget.options[2].text | Not at all: alpha does not affect the fit | correct | source S-l8 |
| l8-alpha-and-beta | screens[1].widget.options[2].why | The sum does rise, from 850 to about 876. It is smallest at 0.25. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[1].widget.options[2].canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l8-alpha-and-beta | screens[1].widget.options[3].text | By a factor of ten | correct | source S-l8 |
| l8-alpha-and-beta | screens[1].widget.options[3].why | You may have watched the line, not the number. The corner moves by only about 26. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[1].widget.options[3].canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l8-alpha-and-beta | screens[1].hints[0].text | Set $\alpha = 1.1$ and read the corner. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[1].hints[1].text | The least sum is 850 at $\alpha = 0.25$. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[1].hints[2].text | About 876 against 850 is a rise of about 3%. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[1].feedback.correct | A shift that large changes the fit by only 3%. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[1].feedback.generic | Not quite right. Compare the corner at 0.25 and at 1.1. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[1].explain.text | With the slope fixed, the sum of squares is $850 + 36(\alpha - 0.25)^2$. A shift of 0.85, a 10% a year swin... | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[1].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l8-alpha-and-beta | screens[2].prose | We regressed the stock's excess return on the market's: $$r_s - r_f = \alpha + \beta(r_m - r_f) + \epsilon.... | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[2].canvas | canvas (scatter): $\hat\alpha = 0.25$% a month, $\hat\beta = 1.20$ | correct | data refitted where a figure is printed from it (script B) |
| l8-alpha-and-beta | screens[2].widget.answer | key 0.03 | correct | recomputed from the printed inputs (script A, B) |
| l8-alpha-and-beta | screens[2].widget.accept | 3.0%, within 0.05: $12 \times 0.25$. Compounding gives 3.04%, also accepted. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[2].widget.wrong[0].value | slip value 0.00866 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l8-alpha-and-beta | screens[2].widget.wrong[1].value | slip value 0.0025 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l8-alpha-and-beta | screens[2].hints[0].text | A year has twelve months of alpha. | correct | source S-l8 |
| l8-alpha-and-beta | screens[2].hints[1].text | Average returns add up over time. | correct | source S-l8 |
| l8-alpha-and-beta | screens[2].hints[2].text | $12 \times 0.25$. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[2].feedback.correct | About 3% a year. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[2].feedback.generic | Not quite right. Multiply the monthly alpha by 12. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[2].feedback.byKey.root | You scaled by $\sqrt{12}$. That is for volatility. An average return scales with time, so multiply by 12. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[2].feedback.byKey.month | That is the monthly figure. A year holds twelve of them. | correct | source S-l8 |
| l8-alpha-and-beta | screens[2].explain.text | Mean returns grow with time, so $12 \times 0.25 = 3.0$% a year. Compounding gives $1.0025^{12} - 1 = 3.04$%... | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[3].prose | A market-neutral fund has 36 months of residuals with standard deviation $s = 1$% a month. Its market retur... | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[3].canvas | canvas (scatter): Here, by contrast, $s = 5$% a month | correct | data refitted where a figure is printed from it (script B) |
| l8-alpha-and-beta | screens[3].widget.answer | key 0.001667 | correct | recomputed from the printed inputs (script A, B) |
| l8-alpha-and-beta | screens[3].widget.accept | 0.167%, within 0.003: $1 / \sqrt{36} = 1/6$. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[3].widget.wrong[0].value | slip value 0.000278 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l8-alpha-and-beta | screens[3].widget.wrong[1].value | slip value 0.01 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l8-alpha-and-beta | screens[3].hints[0].text | The square root of 36 is 6. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[3].hints[1].text | Divide $s$ by $\sqrt n$. | correct | source S-l8 |
| l8-alpha-and-beta | screens[3].hints[2].text | $1 / 6$. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[3].feedback.correct | 0.17% a month, about 2% a year. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[3].feedback.generic | Not quite right. Divide 1% by $\sqrt{36}$. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[3].feedback.byKey.by-n | You divided by 36. The error of a mean shrinks with $\sqrt n$, so divide by 6. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[3].feedback.byKey.s | 1% is the noise in one month. The alpha averages 36 months. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[3].explain.text | $1/\sqrt{36} = 0.167$% a month. Even with only 1% of monthly noise, an alpha of 2% a year sits just one err... | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[4].prose | The fit splits the stock's variation in two: the market part, $\hat\beta^2 S_{xx}$, and the rest, SSE. Here... | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[4].canvas | canvas (scatter): Residual sd $s = 5.0$% a month: the stock's own, idiosyncratic risk | correct | data refitted where a figure is printed from it (script B) |
| l8-alpha-and-beta | screens[4].widget.answer | key 0.5456 | correct | recomputed from the printed inputs (script A, B) |
| l8-alpha-and-beta | screens[4].widget.accept | 0.546, within 0.003: $1020.7 / (1020.7 + 850)$. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[4].widget.wrong[0].value | slip value 0.5002 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l8-alpha-and-beta | screens[4].widget.wrong[1].value | slip value 0.4544 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l8-alpha-and-beta | screens[4].widget.wrong[2].value | slip value 1.2007 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l8-alpha-and-beta | screens[4].hints[0].text | First find the market part, $1.20^2 \times 708.81$. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[4].hints[1].text | $1.44 \times 708.81 = 1020.7$. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[4].hints[2].text | $R^2 = 1020.7 / (1020.7 + 850)$. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[4].feedback.correct | About 55% of the variance is market. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[4].feedback.generic | Not quite right. Divide the market part by the total, market part plus SSE. | correct | source S-l8 |
| l8-alpha-and-beta | screens[4].feedback.byKey.no-sq | You used $\hat\beta$ instead of $\hat\beta^2$. Variance scales with the square of the exposure. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[4].feedback.byKey.flip | That is the idiosyncratic share, $850 / 1870.7$. $R^2$ is the market share. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[4].feedback.byKey.ratio | You divided the market part by SSE alone. Divide by the total. | correct | source S-l8 |
| l8-alpha-and-beta | screens[4].explain.text | The market explains $1020.7 / 1870.7 = 55$% of the stock's variance. The other 45% is idiosyncratic: $s = 5... | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[5].prose | As a check on our code, we regress the market index's excess return on itself. | correct | source S-l8 |
| l8-alpha-and-beta | screens[5].canvas | canvas (scatter) | correct | data refitted where a figure is printed from it (script B) |
| l8-alpha-and-beta | screens[5].widget.options[0].text | $\hat\alpha = 0$, $\hat\beta = 1$, $R^2 = 1$ | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[5].widget.options[1].text | $\hat\alpha$ equals the market's average excess return | correct | source S-l8 |
| l8-alpha-and-beta | screens[5].widget.options[1].why | You expected the intercept to keep the average. The slope of 1 carries all of it, so nothing is left for $\... | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[5].widget.options[2].text | $\hat\beta = 1$ but $R^2$ below 1, because returns are noisy | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[5].widget.options[2].why | Every point lies exactly on $y = x$, so every residual is 0 and $R^2 = 1$. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[5].widget.options[3].text | No answer: a variable cannot predict itself | correct | source S-l8 |
| l8-alpha-and-beta | screens[5].widget.options[3].why | It can, perfectly. The fit is $y = x$ with zero residuals. | correct | source S-l8 |
| l8-alpha-and-beta | screens[5].hints[0].text | Where do the points lie? | correct | source S-l8 |
| l8-alpha-and-beta | screens[5].hints[1].text | Every point has $y = x$. | correct | source S-l8 |
| l8-alpha-and-beta | screens[5].hints[2].text | The line $y = 0 + 1x$ passes through every point. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[5].feedback.correct | A perfect fit: the index has beta 1 and no alpha against itself. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[5].feedback.generic | Not quite right. Find the line through every point. | correct | source S-l8 |
| l8-alpha-and-beta | screens[5].explain.text | Every point lies on $y = x$, so $\hat\alpha = 0$, $\hat\beta = 1$ and every residual is 0. This is a good t... | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[6].prose | Our stock's $\hat\alpha = 0.25$% a month is 3% a year. A broker's note calls it a stock with 3% of alpha th... | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[6].canvas | canvas (scatter): $\hat\alpha = 0.25$, $\mathrm{SE}(\hat\alpha) = 0.84$, both % a month | correct | data refitted where a figure is printed from it (script B) |
| l8-alpha-and-beta | screens[6].widget.options[0].text | Nothing yet: $t = 0.30$, and the 95% interval runs from about $-1.45$ to $1.95$% a month | correct | true of the 36 points (-1.454 to 1.954) and hedged "about"; it is the round 3 fix text and sits 0.01 from the hint's printed arithmetic, see finding 1 |
| l8-alpha-and-beta | screens[6].widget.options[1].text | It beats the market by 3% a year | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[6].widget.options[1].why | You read a positive alpha as an edge without its error. It is only 0.3 errors from zero. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[6].widget.options[2].text | Its alpha is 0, since the test fails | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[6].widget.options[2].why | You read not significant as zero. Alphas from $-17$% to $+23$% a year all fit. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[6].widget.options[3].text | The edge comes from its beta of 1.20 | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[6].widget.options[3].why | Beta is market exposure, which the regression already removed. Alpha is what is left. | correct | source S-l8 |
| l8-alpha-and-beta | screens[6].hints[0].text | Divide the alpha by its standard error. | correct | source S-l8 |
| l8-alpha-and-beta | screens[6].hints[1].text | $0.25 / 0.84 \approx 0.3$. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[6].hints[2].text | With 34 degrees of freedom the interval is about $0.25 \pm 2.03 \times 0.84$. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[6].feedback.correct | A $t$ of 0.3: no evidence either way. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[6].feedback.generic | Not quite right. Put the alpha next to its standard error. | correct | source S-l8 |
| l8-alpha-and-beta | screens[6].feedback.byKey.skill | You called a positive alpha skill without its error. At $t = 0.30$, a stock with no alpha would land this f... | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[6].feedback.byKey.negative | You read not significant as zero. The data cannot tell 0 from 3% a year, or from $-10$%. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[6].explain.text | $t = 0.25 / 0.84 = 0.30$ and $p = 0.77$. The 95% interval, $0.25 \pm 2.03 \times 0.84$, runs from $-1.45$ t... | wrong | printed arithmetic: 0.25 +/- 2.03 x 0.84 = -1.4552 to 1.9552, which is -1.46 to 1.96 at 2 places; -1.45 to 1.95 needs the unrounded error 0.8387 (script part A, interval scan). Finding 1 |
| l8-alpha-and-beta | screens[7].prose | Suppose a colleague regresses raw returns, $r_s$ on $r_m$, with a constant cash rate $r_f$. Find what their... | correct | source S-l8 |
| l8-alpha-and-beta | screens[7].widget.lines[0].text | $r_s - r_f = \alpha + \beta(r_m - r_f) + \epsilon$: the excess-return model | correct | source S-l8 |
| l8-alpha-and-beta | screens[7].widget.lines[1].text | $r_s = \alpha + r_f - \beta r_f + \beta r_m + \epsilon$: add $r_f$ to both sides and expand the bracket | correct | source S-l8 |
| l8-alpha-and-beta | screens[7].widget.lines[2].text | $r_s = [\alpha + (1 - \beta) r_f] + \beta r_m + \epsilon$: collect the constant terms | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[7].widget.lines[3].text | The raw intercept is $\alpha + (1 - \beta) r_f$, and the slope is still $\beta$: match the constant and the... | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[7].widget.answer[0] | e1 | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[7].widget.answer[1] | e2 | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[7].widget.answer[2] | e3 | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[7].widget.answer[3] | e4 | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[7].hints[0].text | Start from the model we trust, in excess returns. | correct | source S-l8 |
| l8-alpha-and-beta | screens[7].hints[1].text | Move $r_f$ to the right and multiply out $\beta(r_m - r_f)$. | correct | source S-l8 |
| l8-alpha-and-beta | screens[7].hints[2].text | Collect everything that is not multiplied by $r_m$. | correct | source S-l8 |
| l8-alpha-and-beta | screens[7].feedback.correct | The raw intercept mixes alpha with $(1 - \beta) r_f$. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[7].feedback.generic | Not quite right. Start from the excess-return model and rearrange it into raw returns. | correct | source S-l8 |
| l8-alpha-and-beta | screens[7].feedback.byKey.e3 | Collecting terms needs the bracket expanded first. | correct | source S-l8 |
| l8-alpha-and-beta | screens[7].feedback.byKey.e4 | Reading off the intercept is the last step. | correct | source S-l8 |
| l8-alpha-and-beta | screens[7].explain.text | The raw intercept is $\alpha + (1 - \beta) r_f$. With cash at 0.4% a month and $\beta = 1.2$, it is $0.25 -... | correct | raw regression on the 36 points with 0.4 added to both series gives intercept 0.1700 (script part B) |
| l8-alpha-and-beta | screens[8].prose | $$r_s - r_f = \alpha + \beta(r_m - r_f) + \epsilon$$ - $\hat\beta$: market exposure; $\hat\alpha$: the aver... | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[8].widget.options[0].text | $s$, the residual standard deviation | correct | source S-l8 |
| l8-alpha-and-beta | screens[8].widget.options[1].text | $\hat\beta$ | correct | source S-l8 |
| l8-alpha-and-beta | screens[8].widget.options[1].why | Beta measures market risk, the part that moves with the index. | correct | source S-l8 |
| l8-alpha-and-beta | screens[8].widget.options[2].text | $1 - R^2$ | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[8].widget.options[2].why | That is the idiosyncratic share of variance, not the risk itself in % a month. | correct | source S-l8 |
| l8-alpha-and-beta | screens[8].widget.options[3].text | $\mathrm{SE}(\hat\beta)$ | correct | source S-l8 |
| l8-alpha-and-beta | screens[8].widget.options[3].why | That measures how well we know beta, not how much the stock moves on its own. | correct | source S-l8 |
| l8-alpha-and-beta | screens[8].hints[0].text | Idiosyncratic risk is what the market does not explain. | correct | source S-l8 |
| l8-alpha-and-beta | screens[8].hints[1].text | The residuals are what the market does not explain. | correct | source S-l8 |
| l8-alpha-and-beta | screens[8].hints[2].text | Their standard deviation is $s$. | correct | source S-l8 |
| l8-alpha-and-beta | screens[8].feedback.correct | $s = 5$% a month for our stock. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[8].feedback.generic | Not quite right. Find the number that measures the size of the residuals. | correct | source S-l8 |
| l8-alpha-and-beta | screens[8].explain.text | The residuals are the stock's own moves, so their standard deviation $s$ is its idiosyncratic risk. $1 - R^... | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[9].prose | A fund claims 3% a year of alpha over three years of monthly returns. Its residuals against the market have... | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[9].canvas | canvas (distribution): $t_{34}$: the 5% two-sided cut-off is 2.03 | correct | data refitted where a figure is printed from it (script B) |
| l8-alpha-and-beta | screens[9].widget.answer | key 0.75 | correct | recomputed from the printed inputs (script A, B) |
| l8-alpha-and-beta | screens[9].widget.accept | 0.75: monthly alpha $3/12 = 0.25$, error $2/6 = 0.333$. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[9].widget.wrong[0].value | slip value 9.0 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l8-alpha-and-beta | screens[9].widget.wrong[1].value | slip value 0.333 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l8-alpha-and-beta | screens[9].widget.wrong[2].value | slip value 4.5 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l8-alpha-and-beta | screens[9].widget.wrong[3].value | slip value 2.598 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l8-alpha-and-beta | screens[9].hints[0].text | Work in months throughout. | correct | source S-l8 |
| l8-alpha-and-beta | screens[9].hints[1].text | Monthly alpha is 0.25% and $\mathrm{SE} = 2/\sqrt{36}$. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[9].hints[2].text | $0.25 / 0.333$. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[9].feedback.correct | $t = 0.75$, $p = 0.46$: no evidence of skill. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[9].feedback.generic | Not quite right. Put alpha and its error in the same monthly units. | correct | source S-l8 |
| l8-alpha-and-beta | screens[9].feedback.byKey.annual | You divided the annual alpha, 3%, by a monthly error. Convert to 0.25% a month first. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[9].feedback.byKey.by-n | You divided $s$ by $n = 36$: $0.25/0.0556 = 4.5$. The error of a mean divides by $\sqrt n = 6$. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[9].feedback.byKey.annual-se | You annualised the alpha with 12 and its error with $\sqrt{12}$: $3/1.155 = 2.6$. Keep both monthly. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[9].feedback.byKey.se-only | 0.333 is the error alone. Divide the monthly alpha by it. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[9].explain.text | $t = 0.25 / 0.333 = 0.75$, so $p = 0.46$. To reach $t = 2$ the fund would need $(2 \times 2 / 0.25)^2 = 256... | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[10].prose | Write the regression the way a risk system would. Inputs are raw monthly returns, in %, and the cash rate `... | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[10].widget.tests | code widget: 6 hidden tests, model solution, starter | correct | solution passes, starter fails, each mutant first fails the test whose line names it (script D) |
| l8-alpha-and-beta | screens[10].widget.how | Check runs 6 hidden tests, including least squares lesson 12's data and this lesson's 36 months. Each [alph... | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[10].hints[0].text | Subtract `rf` from both return series. | correct | source S-l8 |
| l8-alpha-and-beta | screens[10].hints[1].text | NumPy subtracts a single number or a same-length array alike. | correct | source S-l8 |
| l8-alpha-and-beta | screens[10].hints[2].text | `a, b = np.linalg.solve(A.T @ A, A.T @ y)`. | correct | source S-l8 |
| l8-alpha-and-beta | screens[10].feedback.correct | With `rf = 0` it reproduces least squares lesson 12: 0.128826 and 1.275483. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | screens[10].feedback.generic | Not quite right. Subtract `rf` from both series, then solve $\mathbf{A}^T\mathbf{A}\hat{\mathbf{x}} = \math... | correct | source S-l8 |
| l8-alpha-and-beta | screens[10].explain.text | Excess returns on both sides make the intercept a true alpha. Our 36 months give 0.250024 and 1.199952. The... | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | summary.ideas[0] | Regress excess on excess: $\hat\beta$ is market exposure and $\hat\alpha$ the average return the market doe... | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | summary.ideas[1] | $\mathrm{SE}(\hat\alpha) \approx s/\sqrt n$, so an alpha needs a long record: 36 months of 1% noise still l... | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | summary.ideas[2] | $s$ is idiosyncratic risk and $R^2$ the share of variance that is market. Hedge with $\beta$ pounds of inde... | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | summary.formula.tex | r_s - r_f = \alpha + \beta(r_m - r_f) + \epsilon | correct | source S-l8 |
| l8-alpha-and-beta | summary.formula.note | Raw returns put $(1 - \beta) r_f$ into the intercept. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | summary.trap | A positive alpha is not skill until you divide it by its standard error. | correct | source S-l8 |
| l8-alpha-and-beta | quiz[0].prose | You hold £100,000 of a stock with $\beta = 1.2$. You want no market exposure. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | quiz[0].widget.answer | key 120000 | correct | recomputed from the printed inputs (script A, B) |
| l8-alpha-and-beta | quiz[0].widget.accept | £120,000: $1.2 \times$ £100,000. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | quiz[0].widget.wrong[0].value | slip value 100000 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l8-alpha-and-beta | quiz[0].widget.wrong[1].value | slip value 83333 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l8-alpha-and-beta | quiz[0].feedback.correct | £120,000: $\beta$ pounds of index per pound of stock. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | quiz[0].feedback.generic | Not quite right. Short $\beta$ times the stock position. | correct | source S-l8 |
| l8-alpha-and-beta | quiz[0].feedback.byKey.same | You matched the position pound for pound. The stock moves 1.2 times the market, so short 1.2 times as much. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | quiz[0].feedback.byKey.inv | You divided by beta. The stock moves more than the index, so short more, not less. | correct | source S-l8 |
| l8-alpha-and-beta | quiz[0].explain.text | A 1% market move changes the stock by about £1,200 and the short by $-$£1,200. What remains is alpha plus i... | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | quiz[1].prose | Cash pays 0.4% a month. A utility with $\beta = 0.5$ has an excess-return alpha of 0. An analyst regresses ... | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | quiz[1].widget.answer | key 0.002 | correct | recomputed from the printed inputs (script A, B) |
| l8-alpha-and-beta | quiz[1].widget.accept | 0.20%: $(1 - 0.5) \times 0.4$. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | quiz[1].widget.wrong[0].value | slip value 0 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l8-alpha-and-beta | quiz[1].widget.wrong[1].value | slip value 0.004 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l8-alpha-and-beta | quiz[1].widget.wrong[2].value | slip value -0.002 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l8-alpha-and-beta | quiz[1].feedback.correct | 0.2% a month of fake alpha, 2.4% a year. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | quiz[1].feedback.generic | Not quite right. The raw intercept is $\alpha + (1 - \beta) r_f$. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | quiz[1].feedback.byKey.zero | You assumed raw and excess regressions agree. With $\beta \ne 1$ the cash rate leaks into the intercept. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | quiz[1].feedback.byKey.rf | You added all of $r_f$. Only $(1 - \beta) r_f$ leaks in. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | quiz[1].feedback.byKey.neg | $1 - \beta = 0.5$ is positive, so the leak is upward. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | quiz[1].explain.text | Raw intercept $= 0 + (1 - 0.5) \times 0.4 = 0.2$% a month. A low-beta stock looks like it beats the market ... | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | quiz[2].prose | A stock has $\beta = 1.2$. The market's monthly sd is 5% and the residual sd is 4%. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | quiz[2].widget.answer | key 0.6923 | correct | recomputed from the printed inputs (script A, B) |
| l8-alpha-and-beta | quiz[2].widget.accept | 0.692, within 0.003: market variance $1.44 \times 25 = 36$, residual variance 16, so $36/52$. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | quiz[2].widget.wrong[0].value | slip value 0.6 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l8-alpha-and-beta | quiz[2].widget.wrong[1].value | slip value 0.6522 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l8-alpha-and-beta | quiz[2].widget.wrong[2].value | slip value 0.3077 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l8-alpha-and-beta | quiz[2].feedback.correct | $36 / 52 = 0.69$. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | quiz[2].feedback.generic | Not quite right. Compare $\beta^2\sigma_m^2$ with $\beta^2\sigma_m^2 + s^2$. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | quiz[2].feedback.byKey.sd | You added standard deviations, $6 / (6 + 4)$. Variances add; standard deviations do not. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | quiz[2].feedback.byKey.no-sq | You used $\beta$ instead of $\beta^2$. The market variance is $1.2^2 \times 25 = 36$. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | quiz[2].feedback.byKey.flip | That is the idiosyncratic share, $16/52$. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | quiz[2].explain.text | Market variance $1.2^2 \times 5^2 = 36$, residual variance $4^2 = 16$. So $R^2 = 36 / 52 = 0.69$: about 70%... | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | quiz[3].prose | Over 60 months a fund's alpha is 0.30% a month, 3.6% a year, with residual sd 1.5% a month. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | quiz[3].widget.options[0].text | No: $\mathrm{SE} \approx 1.5/\sqrt{60} = 0.19$, so $t = 1.55$ and $p = 0.13$ | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | quiz[3].widget.options[1].text | Yes, because it is positive | correct | source S-l8 |
| l8-alpha-and-beta | quiz[3].widget.options[1].why | You read the sign as evidence. The question is how many errors it sits from zero. | correct | source S-l8 |
| l8-alpha-and-beta | quiz[3].widget.options[2].text | Yes: $t = 0.30 / (1.5/60) = 12$ | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | quiz[3].widget.options[2].why | You divided $s$ by $n$. The error of a mean divides by $\sqrt n$. | correct | source S-l8 |
| l8-alpha-and-beta | quiz[3].widget.options[3].text | Yes, because 3.6% a year is a large alpha | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | quiz[3].widget.options[3].why | You judged the size, not the evidence. Five years of 1.5% noise cannot confirm it. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | quiz[3].feedback.correct | Not significant: 1.55 errors from zero. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | quiz[3].feedback.generic | Not quite right. Divide the alpha by $s/\sqrt{60}$. | correct | figures re-run at printed precision (script A, B); source S-l8 |
| l8-alpha-and-beta | quiz[3].explain.text | $\mathrm{SE} = 1.5/\sqrt{60} = 0.194$, so $t = 1.55$ on 58 degrees of freedom and $p = 0.13$. A real 3.6% a... | correct | figures re-run at printed precision (script A, B); source S-l8 |
| review-2 | items[0].prose | A fit to $n = 20$ points has $\mathrm{SSE} = 72$ and $S_{xx} = \sum (x_i - \bar x)^2 = 50$. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[0].widget.answer | key 0.2828 | correct | recomputed from the printed inputs (script A, B) |
| review-2 | items[0].widget.accept | 0.283, within 0.003: $s = \sqrt{72/18} = 2$, then $2/\sqrt{50}$. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[0].widget.wrong[0].value | slip value 0.2753 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-2 | items[0].widget.wrong[1].value | slip value 2.0 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-2 | items[0].widget.wrong[2].value | slip value 0.04 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-2 | items[0].feedback.correct | $2 / 7.07 = 0.283$. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[0].feedback.generic | Not quite right. Divide SSE by $n - 2$, take the root, then divide by $\sqrt{50}$. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[0].feedback.byKey.n1 | You divided SSE by $n - 1 = 19$. The line estimated two numbers, so divide by 18. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[0].feedback.byKey.s | 2 is $s$, the typical miss of one point. Divide it by $\sqrt{50}$. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[0].feedback.byKey.no-root | You divided $s$ by 50. Divide by $\sqrt{50} = 7.07$. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[0].explain.text | $s^2 = 72 / 18 = 4$, so $s = 2$. Then $\mathrm{SE}(\hat\beta) = 2 / \sqrt{50} = 0.283$. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[1].prose | You double the number of observations but squeeze the $x$ values to half their distance from $\bar x$. The ... | correct | source S-review-2 |
| review-2 | items[1].widget.answer | key 1.4142 | correct | recomputed from the printed inputs (script A, B) |
| review-2 | items[1].widget.accept | 1.414, within 0.01: $S_{xx}$ halves, so the error grows by $\sqrt 2$. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[1].widget.wrong[0].value | slip value 1.0 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-2 | items[1].widget.wrong[1].value | slip value 2.0 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-2 | items[1].widget.wrong[2].value | slip value 0.7071 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-2 | items[1].feedback.correct | It grows by $\sqrt 2 \approx 1.41$. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[1].feedback.generic | Not quite right. Track $S_{xx}$: twice as many terms, each a quarter the size. | correct | source S-review-2 |
| review-2 | items[1].feedback.byKey.same | You let the two changes cancel. Halving each distance cuts its square to a quarter, which beats doubling $n$. | correct | source S-review-2 |
| review-2 | items[1].feedback.byKey.half | You moved the wrong way. $S_{xx}$ falls to half, so the error rises. | correct | source S-review-2 |
| review-2 | items[1].feedback.byKey.double | You took $S_{xx}$ falling to a quarter. Doubling $n$ brings it back to half. | correct | source S-review-2 |
| review-2 | items[1].explain.text | Twice the terms, each a quarter the size, leave $S_{xx}$ at half. The error is $s/\sqrt{S_{xx}}$, so it gro... | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[2].prose | From 32 months, a slope is $\hat\beta = -0.60$ with standard error 0.20. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[2].widget.options[0].text | $t = -3.0$ on 30 degrees of freedom, $p = 0.005$: the slope is negative | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[2].widget.options[1].text | $t = 3.0$, so the slope is positive | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[2].widget.options[1].why | You dropped the sign. A negative estimate gives a negative $t$. | correct | source S-review-2 |
| review-2 | items[2].widget.options[2].text | A negative slope cannot be significant | correct | source S-review-2 |
| review-2 | items[2].widget.options[2].why | Significance depends on $\|t\|$. Two tails count. | correct | source S-review-2 |
| review-2 | items[2].widget.options[3].text | $t = -3.0$ on 31 degrees of freedom | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[2].widget.options[3].why | You used $n - 1$. A line uses $n - 2 = 30$. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[2].feedback.correct | Three errors below zero. | correct | source S-review-2 |
| review-2 | items[2].feedback.generic | Not quite right. Divide the estimate by its error and keep the sign. | correct | source S-review-2 |
| review-2 | items[2].explain.text | $t = -0.60/0.20 = -3.0$ with $32 - 2 = 30$ degrees of freedom. The two-sided $p$-value is 0.005. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[3].prose | From 250 trading days a stock's beta is 0.90 with standard error 0.04. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[3].widget.answer | key -2.5 | correct | recomputed from the printed inputs (script A, B) |
| review-2 | items[3].widget.accept | $-2.5$: $(0.90 - 1)/0.04$. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[3].widget.wrong[0].value | slip value 22.5 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-2 | items[3].widget.wrong[1].value | slip value 2.5 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-2 | items[3].feedback.correct | $t = -2.5$, $p = 0.013$: beta is below 1. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[3].feedback.generic | Not quite right. Subtract 1 from the estimate, then divide by 0.04. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[3].feedback.byKey.zero | You tested against 0. The question is whether beta is 1. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[3].feedback.byKey.abs | The estimate is below 1, so $t$ is negative. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[3].explain.text | $t = -0.10/0.04 = -2.5$ on 248 degrees of freedom, so $p = 0.013$. The stock moves less than one for one wi... | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[4].prose | A regression with $k = 2$ predictors on $n = 30$ points has $R^2 = 0.40$. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[4].widget.answer | key 0.3556 | correct | recomputed from the printed inputs (script A, B) |
| review-2 | items[4].widget.accept | 0.356, within 0.002: $1 - 0.60 \times 29/27$. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[4].widget.wrong[0].value | slip value 0.4 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-2 | items[4].widget.wrong[1].value | slip value 0.3333 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-2 | items[4].widget.wrong[2].value | slip value 0.3786 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-2 | items[4].feedback.correct | $1 - 0.6 \times 1.074 = 0.356$. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[4].feedback.generic | Not quite right. Use $1 - (1 - R^2)(n - 1)/(n - k - 1)$. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[4].feedback.byKey.raw | That is $R^2$ itself. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[4].feedback.byKey.by-n | You put $n = 30$ on top. The factor is $29/27$. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[4].feedback.byKey.k1 | You charged for one predictor. There are two, so the bottom is $30 - 2 - 1 = 27$. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[4].explain.text | $(n - 1)/(n - k - 1) = 29/27$, so $\bar R^2 = 1 - 0.60 \times 29/27 = 0.356$. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[5].prose | A fund regressed on three factors. Five years of monthly data. | correct | source S-review-2 |
| review-2 | items[5].canvas | canvas (console) | correct | data refitted where a figure is printed from it (script B) |
| review-2 | items[5].widget.answer[0] | l12 | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[5].feedback.correct | `const`: the fund's alpha, $p = 0.965$. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[5].feedback.generic | Not quite right. Find the row whose `P>\|t\|` exceeds 0.05. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[5].feedback.byKey.l15 | `hml` has $t = -4.66$: clearly significant. Its negative sign is a growth tilt, not a lack of evidence. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[5].feedback.byKey.l13 | `mkt` has $t = 25.6$, the strongest of all. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[5].explain.text | Every factor row has $p$ near 0. Only `const`, the alpha, has $p = 0.965$: no evidence of skill beyond the ... | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[6].prose | A fund's monthly alpha over 36 months is 0.40%, with residual sd 2.4% a month. Use $\mathrm{SE}(\hat\alpha)... | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[6].widget.answer | key 1.0 | correct | recomputed from the printed inputs (script A, B) |
| review-2 | items[6].widget.accept | 1.0: $0.40 / (2.4/6)$. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[6].widget.wrong[0].value | slip value 6.0 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-2 | items[6].widget.wrong[1].value | slip value 12.0 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-2 | items[6].feedback.correct | $t = 1.0$: one error from zero. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[6].feedback.generic | Not quite right. Divide 0.40 by $2.4/\sqrt{36}$. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[6].feedback.byKey.by-n | You divided $s$ by 36. Divide by $\sqrt{36} = 6$. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[6].feedback.byKey.annual | You annualised the alpha but not its error. Keep both monthly. | correct | source S-review-2 |
| review-2 | items[6].explain.text | $\mathrm{SE} = 2.4/6 = 0.40$, so $t = 1.0$. A 4.8% a year alpha, and no evidence for it. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[7].prose | A stock has $\beta = 1.5$ and an excess-return alpha of 0. Cash pays 0.3% a month. Someone regresses raw re... | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[7].widget.answer | key -0.0015 | correct | recomputed from the printed inputs (script A, B) |
| review-2 | items[7].widget.accept | $-0.15$%: $(1 - 1.5) \times 0.3$. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[7].widget.wrong[0].value | slip value 0.0015 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-2 | items[7].widget.wrong[1].value | slip value 0 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-2 | items[7].widget.wrong[2].value | slip value 0.003 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-2 | items[7].feedback.correct | $-0.15$% a month: a high-beta stock looks like it lags. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[7].feedback.generic | Not quite right. The raw intercept is $\alpha + (1 - \beta) r_f$. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[7].feedback.byKey.pos | $1 - 1.5$ is negative, so the leak is downward. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[7].feedback.byKey.zero | You assumed raw and excess fits agree. They differ whenever $\beta \ne 1$. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[7].feedback.byKey.rf | Only $(1 - \beta) r_f$ enters, not all of $r_f$. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[7].explain.text | $0 + (1 - 1.5) \times 0.3 = -0.15$% a month, $-1.8$% a year. When rates are high, raw regressions make high... | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[8].prose | Four points give $\hat\beta = 1.2$, $\mathrm{SSE} = 2$ and $S_{xx} = 5$. With 2 degrees of freedom the 5% c... | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[8].widget.options[0].text | No: $s = 1$, $\mathrm{SE} = 0.447$, $t = 2.68 < 4.30$ | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[8].widget.options[1].text | Yes: $t = 2.68 > 1.96$ | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[8].widget.options[1].why | You used the normal cut-off. With 2 degrees of freedom it is 4.30. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[8].widget.options[2].text | Yes: $s = \sqrt{2/3}$, so $t = 3.29$ | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[8].widget.options[2].why | You divided SSE by $n - 1$. Even so, 3.29 is below 4.30. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[8].widget.options[3].text | Yes: a slope of 1.2 is large | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[8].widget.options[3].why | Size is not evidence. The test compares it with its error. | correct | source S-review-2 |
| review-2 | items[8].feedback.correct | $t = 2.68$, $p = 0.115$. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[8].feedback.generic | Not quite right. Find $s$, the error, then compare $t$ with 4.30. | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| review-2 | items[8].explain.text | $s^2 = 2/2 = 1$, $\mathrm{SE} = 1/\sqrt 5 = 0.447$ and $t = 2.68$. With so few points the cut-off is 4.30, ... | correct | figures re-run at printed precision (script A, B); source S-review-2 |
| homework-2 | items[0].prose | Ten points at $x = 1, 2, \dots, 10$ give $s = 1.102$. So $\bar x = 5.5$ and $S_{xx} = 82.5$. | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[0].widget.answer | key 0.7527 | correct | recomputed from the printed inputs (script A, B) |
| homework-2 | items[0].widget.accept | 0.753, within 0.003: $1.102\sqrt{0.1 + 30.25/82.5}$. | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[0].widget.wrong[0].value | slip value 0.3485 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| homework-2 | items[0].widget.wrong[1].value | slip value 0.1213 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| homework-2 | items[0].widget.wrong[2].value | slip value 0.6673 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| homework-2 | items[0].feedback.correct | $1.102 \times 0.683 = 0.753$. | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[0].feedback.generic | Not quite right. Use $s\sqrt{1/n + \bar x^2/S_{xx}}$. | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[0].feedback.byKey.root-n | You used $s/\sqrt n$, which holds only when $\bar x = 0$. Here $\bar x = 5.5$ adds a term. | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[0].feedback.byKey.slope | That is the slope's error, $s/\sqrt{S_{xx}}$. | correct | source S-homework-2 |
| homework-2 | items[0].feedback.byKey.no-n | You dropped the $1/n$ term inside the root. | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[0].explain.text | $1/n + \bar x^2/S_{xx} = 0.1 + 0.367 = 0.467$, and its root is 0.683. So $\mathrm{SE}(\hat\alpha) = 0.753$,... | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[1].prose | Derive $\operatorname{Var}(\hat\alpha)$ under the model with fixed $x_i$ and independent $y_i$ of variance ... | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[1].widget.lines[0].text | $\hat\alpha = \bar y - \hat\beta \bar x$: the intercept formula | correct | source S-homework-2 |
| homework-2 | items[1].widget.lines[1].text | $\operatorname{Var}(\hat\alpha) = \operatorname{Var}(\bar y) + \bar x^2 \operatorname{Var}(\hat\beta) - 2\b... | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[1].widget.lines[2].text | $\operatorname{Cov}(\bar y, \hat\beta) = \sum \tfrac{1}{n} w_i \sigma^2 = \tfrac{\sigma^2}{n} \sum w_i = 0$... | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[1].widget.lines[3].text | $\operatorname{Var}(\hat\alpha) = \dfrac{\sigma^2}{n} + \dfrac{\bar x^2 \sigma^2}{S_{xx}}$: $\operatorname{... | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[1].widget.lines[4].text | $\mathrm{SE}(\hat\alpha) = s\sqrt{1/n + \bar x^2/S_{xx}}$: estimate $\sigma$ by $s$ and take the root | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[1].widget.answer[0] | a1 | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[1].widget.answer[1] | a2 | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[1].widget.answer[2] | a3 | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[1].widget.answer[3] | a4 | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[1].widget.answer[4] | a5 | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[1].feedback.correct | The cross term vanishes because the weights sum to zero. | correct | source S-homework-2 |
| homework-2 | items[1].feedback.generic | Not quite right. Write $\hat\alpha$ first, expand its variance, kill the covariance, then substitute. | correct | source S-homework-2 |
| homework-2 | items[1].feedback.byKey.a3 | The covariance only matters once the variance of the difference is written out. | correct | source S-homework-2 |
| homework-2 | items[1].feedback.byKey.a5 | Estimating $\sigma$ comes last. | correct | source S-homework-2 |
| homework-2 | items[1].explain.text | $\hat\alpha = \bar y - \hat\beta\bar x$ is a difference of two linear combinations of the $y_i$. Their cova... | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[2].prose | A slope comes out with $t = 2.10$ however many points we use. The table gives the two-sided 5% cut-offs. | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[2].canvas | canvas (table) | correct | data refitted where a figure is printed from it (script B) |
| homework-2 | items[2].widget.answer | key 21 | correct | recomputed from the printed inputs (script A, B) |
| homework-2 | items[2].widget.accept | 21: with $n - 2 = 19$ degrees of freedom the cut-off is 2.093, below 2.10. | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[2].widget.wrong[0].value | slip value 19 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| homework-2 | items[2].widget.wrong[1].value | slip value 20 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| homework-2 | items[2].widget.wrong[2].value | slip value 3 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| homework-2 | items[2].feedback.correct | $n = 21$. | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[2].feedback.generic | Not quite right. Find the first row whose cut-off is below 2.10, then add 2. | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[2].feedback.byKey.df | 19 is the degrees of freedom. The number of points is $19 + 2$. | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[2].feedback.byKey.n18 | With $n = 20$ there are 18 degrees of freedom, and 2.101 is just above 2.10. | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[2].feedback.byKey.normal | You compared with 1.96, the normal cut-off. Small samples have larger cut-offs. | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[2].explain.text | At 18 degrees of freedom the cut-off is 2.101, just above 2.10. At 19 it is 2.093, below. So $n - 2 = 19$ a... | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[3].prose | The factor summary has $n = 60$, $k = 3$ and $R^2 = 0.9314$. | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[3].canvas | canvas (console) | correct | data refitted where a figure is printed from it (script B) |
| homework-2 | items[3].widget.columns[0] | Quantity | correct | source S-homework-2 |
| homework-2 | items[3].widget.columns[1] | Value | correct | source S-homework-2 |
| homework-2 | items[3].widget.rows[0][0] | Adjusted $R^2$ | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[3].widget.rows[0][1].answer | key 0.9277 | correct | recomputed from the printed inputs (script A, B) |
| homework-2 | items[3].widget.rows[1][0] | $F = \dfrac{R^2/k}{(1 - R^2)/(n - k - 1)}$ | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[3].widget.rows[1][1].answer | key 253.4 | correct | recomputed from the printed inputs (script A, B) |
| homework-2 | items[3].feedback.correct | 0.928 and 253.4, as printed. | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[3].feedback.generic | Not quite right. Both use $n - k - 1 = 56$. | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[3].feedback.byKey.r0c1 | Use $1 - (1 - R^2) \times 59/56$. | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[3].feedback.byKey.r1c1 | The numerator is $0.9314/3$ and the denominator $0.0686/56$. | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[3].explain.text | $1 - 0.0686 \times 59/56 = 0.928$. $F = (0.9314/3)/(0.0686/56) = 0.31047/0.001225 = 253.4$, against 253.5 p... | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[4].prose | Write the standard errors yourself, so a risk system needs no statsmodels. With $\mathbf{A} = [\mathbf{1}, ... | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[4].widget.tests | code widget: 5 hidden tests, model solution, starter | correct | solution passes, starter fails, each mutant first fails the test whose line names it (script D) |
| homework-2 | items[4].widget.how | Check runs 5 hidden tests, including lesson 8's 36 months, against values from statsmodels, each compared w... | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[4].feedback.correct | Your errors match statsmodels' `bse`. | correct | source S-homework-2 |
| homework-2 | items[4].feedback.generic | Not quite right. Check the divisor $n - 2$ and that you take the square root of the diagonal. | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[4].explain.text | $s^2(\mathbf{A}^T\mathbf{A})^{-1}$ has $\operatorname{Var}(\hat\alpha)$ and $\operatorname{Var}(\hat\beta)$... | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[5].prose | You hold £250,000 of a stock with $\beta = 0.8$ and residual sd 6% a month. You short the index to remove m... | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[5].widget.columns[0] | Quantity | correct | source S-homework-2 |
| homework-2 | items[5].widget.columns[1] | Value (£) | correct | source S-homework-2 |
| homework-2 | items[5].widget.rows[0][0] | Index to sell short | correct | source S-homework-2 |
| homework-2 | items[5].widget.rows[0][1].answer | key 200000 | correct | recomputed from the printed inputs (script A, B) |
| homework-2 | items[5].widget.rows[1][0] | Monthly sd of the hedged position | correct | source S-homework-2 |
| homework-2 | items[5].widget.rows[1][1].answer | key 15000 | correct | recomputed from the printed inputs (script A, B) |
| homework-2 | items[5].feedback.correct | Short £200,000; £15,000 a month of idiosyncratic risk remains. | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[5].feedback.generic | Not quite right. Short $\beta$ times the position; what remains is the residual. | correct | source S-homework-2 |
| homework-2 | items[5].feedback.byKey.r0c1 | Short $0.8 \times$ £250,000. | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[5].feedback.byKey.r1c1 | The hedge removes the market part. What is left is 6% of £250,000. | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[5].explain.text | $0.8 \times$ £250,000 $=$ £200,000 of index cancels the market part. The residual, 6% a month of £250,000, ... | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[6].prose | A signal's slope against monthly returns is truly 0.2 (% per unit). The signal has sd 1 and the residual no... | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[6].widget.answer | key 2500 | correct | recomputed from the printed inputs (script A, B) |
| homework-2 | items[6].widget.accept | About 2,500: $\mathrm{SE} = 5/\sqrt n = 0.1$ gives $\sqrt n = 50$. | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[6].widget.wrong[0].value | slip value 50 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| homework-2 | items[6].widget.wrong[1].value | slip value 250 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| homework-2 | items[6].feedback.correct | About 2,500 months: over 200 years. | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[6].feedback.generic | Not quite right. Solve $5/\sqrt n = 0.1$. | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[6].feedback.byKey.no-sq | 50 is $\sqrt n$. Square it. | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[6].feedback.byKey.lin | You squared the 5 but not the 0.1: $25/0.1 = 250$. Square the whole ratio: $(5/0.1)^2 = 2{,}500$. | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[6].explain.text | $\mathrm{SE} = 5/\sqrt n$, so $\sqrt n = 50$ and $n = 2{,}500$ months. Weak monthly signals are untestable ... | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[7].prompt | A manager shows you 48 months of returns. Regressing the fund's monthly excess return on the market's gives... | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[7].model | **(a)** $12 \times 0.35 = 4.2$% a year (4.3% compounded). **(b)** $t = 0.35/0.29 = 1.21$ on $48 - 2 = 46$ d... | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[7].rubric[0].text | Annualises the alpha as $12 \times 0.35 = 4.2$% a year | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[7].rubric[1].text | Computes $t = 1.21$ with 46 degrees of freedom and states $p \approx 0.23$, so $\alpha = 0$ is not rejected | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[7].rubric[2].text | Gives the 95% interval for alpha, about $-0.23$ to $0.93$% a month | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[7].rubric[3].text | Tests $\beta = 1$: $t = -6.33$, beta clearly below 1 | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[7].rubric[4].text | Derives the raw intercept $\alpha + (1 - \beta) r_f = 0.50$% a month and explains it as cash return, not skill | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[7].rubric[5].text | Finds about 131 months for $t = 2$ from $\mathrm{SE} \approx s/\sqrt n$ | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[7].rubric[6].text | Concludes that beta is measured well but alpha is not distinguishable from luck, without calling it skill | correct | source S-homework-2 |
| homework-2 | items[8].performance | code | correct | source S-homework-2 |
| homework-2 | items[8].prose | A 2x leveraged ETF promises twice its index's daily return. A risk analyst wants one function to check it. ... | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[8].widget.tests | code widget: 12 hidden tests, model solution, starter, 12 mutants | correct | solution passes, starter fails, each mutant first fails the test whose line names it (script D) |
| homework-2 | items[8].widget.how | Check runs 12 hidden tests on small data sets, at several values of `beta0` and `level`. Each number is com... | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[8].feedback.correct | Every key matches, at both levels, on the three-point fit and on the two inputs that must be refused. | correct | source S-homework-2 |
| homework-2 | items[8].feedback.generic | Not quite right. On the example data the slope is 1.925 with standard error 0.0326, so $t = -2.29$ against ... | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[8].feedback.byKey.test-1 | A value on the example data is off. Check the column of ones, $R^2$ about $\bar y$, and SSE over $n - 2$ wi... | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[8].feedback.byKey.test-2 | At 90% the interval narrows and 2 falls outside it, so the test rejects. The critical value is the $(1 + \t... | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[8].feedback.byKey.test-11 | Every $x$ is 2 here, so $S_{xx} = 0$ and no slope is defined. Check for it and raise `ValueError` before so... | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[8].feedback.byKey.test-12 | Two points leave $n - 2 = 0$ degrees of freedom, so no standard error exists. Raise `ValueError`. | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| homework-2 | items[8].feedback.byKey.error | Your code did not load, so no test ran. Check for a missing bracket, colon or indent, or a failing line out... | correct | source S-homework-2 |
| homework-2 | items[8].explain.text | $s^2 = \mathrm{SSE}/(n - 2)$ because the fit spent two numbers, and $\mathrm{SE}(b) = s/\sqrt{S_{xx}}$. The... | correct | figures re-run at printed precision (script A, B); source S-homework-2 |
| problems-2 | items[0].prose | An ice-cream kiosk logs 18 summer days: hours of sunshine $x$ and cones sold $y$. The least squares slope i... | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[0].parts[0].widget.answer | key 12 | correct | recomputed from the printed inputs (script A, B) |
| problems-2 | items[0].parts[0].widget.wrong[0].value | slip value 11.3137 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[0].parts[0].widget.wrong[1].value | slip value 11.6417 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[0].parts[0].widget.wrong[2].value | slip value 144 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[0].parts[0].feedback.correct | $s^2 = 2{,}304/16 = 144$, so $s = 12$ cones. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[0].parts[0].feedback.generic | Not quite. Divide SSE by its degrees of freedom, then take the root. | correct | source S-problems-2 |
| problems-2 | items[0].parts[0].feedback.byKey.by-n | That divides by 18. The line used two numbers, so divide by $n - 2 = 16$. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[0].parts[0].feedback.byKey.n-1 | That divides by 17. The fit estimated an intercept and a slope, so divide by $n - 2 = 16$. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[0].parts[0].feedback.byKey.no-root | 144 is $s^2$, a variance. Take its root. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[0].parts[0].explain.text | The line estimated two numbers, so $s^2 = \mathrm{SSE}/(n - 2) = 2{,}304/16 = 144$. Its root, $s = 12$ cone... | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[0].parts[1].widget.answer | key 1.5 | correct | recomputed from the printed inputs (script A, B) |
| problems-2 | items[0].parts[1].widget.wrong[0].value | slip value 0.1875 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[0].parts[1].widget.wrong[1].value | slip value 18 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[0].parts[1].widget.wrong[2].value | slip value 1.4142 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[0].parts[1].feedback.correct | $\mathrm{SE}(\hat\beta) = s/\sqrt{S_{xx}} = 12/8 = 1.5$ cones per hour. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[0].parts[1].feedback.generic | Not quite. Divide $s$ by the root of $S_{xx}$. | correct | source S-problems-2 |
| problems-2 | items[0].parts[1].feedback.byKey.no-root | You divided by 64 itself. The error divides by $\sqrt{S_{xx}} = 8$. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[0].parts[1].feedback.byKey.variance | You divided $s^2 = 144$ by 8. Use $s = 12$. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[0].parts[1].feedback.byKey.carried | That uses $s = 11.31$, the divide-by-$n$ slip of part 1. With $s = 12$, the error is 1.5. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[0].parts[1].explain.text | The slope's error is the noise over the root of the spread in $x$: $12/\sqrt{64} = 1.5$. More spread in sun... | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[0].parts[2].widget.answer | key 1.6 | correct | recomputed from the printed inputs (script A, B) |
| problems-2 | items[0].parts[2].widget.wrong[0].value | slip value 0.625 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[0].parts[2].widget.wrong[1].value | slip value 12.8 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[0].parts[2].widget.wrong[2].value | slip value 1.697 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[0].parts[2].feedback.correct | $t = 2.4/1.5 = 1.6$, on 16 degrees of freedom. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[0].parts[2].feedback.generic | Not quite. Divide the slope by its standard error. | correct | source S-problems-2 |
| problems-2 | items[0].parts[2].feedback.byKey.inverted | That is $1.5/2.4$. The $t$ statistic has the estimate on top. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[0].parts[2].feedback.byKey.carried | That uses 0.1875 from a slip in part 2. With $\mathrm{SE} = 1.5$, $t = 1.6$. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[0].parts[2].feedback.byKey.carried-n | That uses 1.414 from the divide-by-$n$ slip. With $\mathrm{SE} = 1.5$, $t = 1.6$. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[0].parts[2].explain.text | $t = \hat\beta/\mathrm{SE}(\hat\beta) = 1.6$. The 5% cut-off on 16 degrees of freedom is 2.120. So 18 days ... | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[0].parts[3].widget.answer | key 3.2 | correct | recomputed from the printed inputs (script A, B) |
| problems-2 | items[0].parts[3].widget.wrong[0].value | slip value 6.4 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[0].parts[3].widget.wrong[1].value | slip value 1.6 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[0].parts[3].widget.wrong[2].value | slip value 25.6 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[0].parts[3].feedback.correct | $S_{xx}$ grows four times, so the standard error halves to 0.75 and $t = 2 \times 1.6 = 3.2$. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[0].parts[3].feedback.generic | Not quite. Find what four copies of each $x$ do to $S_{xx}$, and so to the standard error. | correct | source S-problems-2 |
| problems-2 | items[0].parts[3].feedback.byKey.no-root | $S_{xx}$ grows four times, but the error divides by its root, so it halves. $t$ doubles, it does not quadru... | correct | source S-problems-2 |
| problems-2 | items[0].parts[3].feedback.byKey.same | More days at the same spread raise $S_{xx}$, which shrinks the error. The same slope then has a larger $t$. | correct | source S-problems-2 |
| problems-2 | items[0].parts[3].feedback.byKey.carried | That doubles 12.8, a slip from part 3. Doubling $t = 1.6$ gives 3.2. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[0].parts[3].explain.text | Four copies of each $x$ give $S_{xx} = 4 \times 64 = 256$, so $\mathrm{SE} = 12/16 = 0.75$. The same slope ... | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[1].prose | An analyst regresses a container freight index on the price of ship fuel over 42 weeks, with a constant. Co... | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[1].parts[0].widget.answer | key 10 | correct | recomputed from the printed inputs (script A, B) |
| problems-2 | items[1].parts[0].widget.wrong[0].value | slip value 0.25 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[1].parts[0].widget.wrong[1].value | slip value 10.5 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[1].parts[0].widget.wrong[2].value | slip value 10.25 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[1].parts[0].feedback.correct | $\mathrm{SSR}/\mathrm{SSE} = 0.2/0.8 = 0.25$, so $F = 0.25 \times 40 = 10$. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[1].parts[0].feedback.generic | Not quite. Write SSR and SSE as shares of the total, then divide SSE by its degrees of freedom. | correct | source S-problems-2 |
| problems-2 | items[1].parts[0].feedback.byKey.no-df | $R^2/(1 - R^2) = 0.25$ compares the sums of squares. $F$ divides SSE by its 40 degrees of freedom first. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[1].parts[0].feedback.byKey.by-n | You used 42. The residuals have $n - 2 = 40$ degrees of freedom. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[1].parts[0].feedback.byKey.n-1 | That uses 41. Two numbers were fitted, so $s^2$ divides by 40. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[1].parts[0].explain.text | SSR is $R^2$ of the total and SSE is $1 - R^2$ of it, so $F = \frac{R^2}{1 - R^2}(n - 2) = \frac{0.2}{0.8} ... | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[1].parts[1].widget.answer | key 3.1623 | correct | recomputed from the printed inputs (script A, B) |
| problems-2 | items[1].parts[1].widget.wrong[0].value | slip value 10 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[1].parts[1].widget.wrong[1].value | slip value 5 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[1].parts[1].widget.wrong[2].value | slip value 3.2404 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[1].parts[1].widget.wrong[3].value | slip value 0.5 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[1].parts[1].feedback.correct | With one predictor $F = t^2$, so $t = +\sqrt{10} \approx 3.16$. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[1].parts[1].feedback.generic | Not quite. With one predictor the $F$-statistic is the square of the slope's $t$. | correct | source S-problems-2 |
| problems-2 | items[1].parts[1].feedback.byKey.no-root | 10 is $F$, which is $t^2$. Take the root. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[1].parts[1].feedback.byKey.half | $F = t^2$, so take the root of 10, not half of it. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[1].parts[1].feedback.byKey.carried | That is $\sqrt{10.5}$, from the divide-by-42 slip in part 1. With $F = 10$, $t \approx 3.16$. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[1].parts[1].feedback.byKey.carried-df | That is $\sqrt{0.25}$, from a slip in part 1. With $F = 10$, $t \approx 3.16$. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[1].parts[1].explain.text | The $F$ test of all slopes is the $t$ test of the one slope, squared. So $t = \sqrt{10} \approx 3.16$, posi... | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[1].parts[2].widget.answer | key 0.269 | correct | recomputed from the printed inputs (script A, B) |
| problems-2 | items[1].parts[2].widget.wrong[0].value | slip value 2.686 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[1].parts[2].widget.wrong[1].value | slip value 3.7176 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[1].parts[2].widget.wrong[2].value | slip value 0.085 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[1].parts[2].widget.wrong[3].value | slip value 0.2623 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[1].parts[2].feedback.correct | $\mathrm{SE} = 0.85/3.16 \approx 0.269$. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[1].parts[2].feedback.generic | Not quite. $t$ is the coefficient divided by its standard error. | correct | source S-problems-2 |
| problems-2 | items[1].parts[2].feedback.byKey.times | You multiplied. $t = \text{coef}/\mathrm{SE}$, so $\mathrm{SE} = \text{coef}/t$. | correct | source S-problems-2 |
| problems-2 | items[1].parts[2].feedback.byKey.inverted | That is $t/\text{coef}$. The standard error is $\text{coef}/t = 0.85/3.16$. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[1].parts[2].feedback.byKey.carried-f | That divides by 10, which is $F$. Divide by $t = 3.16$. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[1].parts[2].feedback.byKey.carried | That divides by 3.24 from a slip in part 2. With $t = 3.16$ the error is 0.269. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[1].parts[2].explain.text | $t$ is the coefficient over its standard error, so the error is $0.85/3.16 \approx 0.269$. The summary woul... | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[1].parts[3].widget.answer | key 0.3064 | correct | recomputed from the printed inputs (script A, B) |
| problems-2 | items[1].parts[3].widget.wrong[0].value | slip value 0.3228 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[1].parts[3].widget.wrong[1].value | slip value 1.3936 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[1].parts[3].widget.wrong[2].value | slip value 0.581 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[1].parts[3].widget.wrong[3].value | slip value 0.6782 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[1].parts[3].feedback.correct | $0.85 - 2.021 \times 0.269 = 0.85 - 0.544 \approx 0.31$. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[1].parts[3].feedback.generic | Not quite. Take $2.021 \times \mathrm{SE}$ from the coefficient. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[1].parts[3].feedback.byKey.normal | 1.96 is the normal cut-off. With 40 degrees of freedom use $t_{0.975,\,40} = 2.021$. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[1].parts[3].feedback.byKey.upper | That is the upper end. The lower end subtracts $2.021 \times 0.269$. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[1].parts[3].feedback.byKey.no-crit | You took off one standard error. A 95% interval takes off $2.021$ of them. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[1].parts[3].feedback.byKey.carried | That uses $\mathrm{SE} = 0.085$ from a slip in part 3. With 0.269 the lower end is about 0.31. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[1].parts[3].explain.text | The interval is $0.85 \pm 2.021 \times 0.269$, from about 0.31 to 1.39. It excludes 0, as a $t$ of 3.16 on ... | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[2].prose | A consultant regresses a fund's raw monthly returns on the market's raw returns over 100 months. The fit gi... | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[2].parts[0].widget.answer | key 0.0035 | correct | recomputed from the printed inputs (script A, B) |
| problems-2 | items[2].parts[0].widget.wrong[0].value | slip value 0.0045 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[2].parts[0].widget.wrong[1].value | slip value 0.003 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[2].parts[0].widget.wrong[2].value | slip value 0.0055 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[2].parts[0].feedback.correct | The raw intercept is $\alpha + (1 - \beta)r_f$, so $\alpha = 0.45 - 0.4 \times 0.25 = 0.35\%$. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[2].parts[0].feedback.generic | Not quite. Expand the excess-return model and read off the raw intercept. | correct | source S-problems-2 |
| problems-2 | items[2].parts[0].feedback.byKey.raw | 0.45% is the raw intercept. It still holds $(1 - \beta)r_f = 0.1\%$, the cash return on the part of the fun... | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[2].parts[0].feedback.byKey.beta | You took off $\beta r_f$. Expanding the model puts $(1 - \beta)r_f = 0.4 \times 0.25$ in the raw intercept. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[2].parts[0].feedback.byKey.sign | The cash term sits inside the raw intercept, so take it off: $0.45 - 0.1$. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[2].parts[0].explain.text | Expand the model: $r_s = \alpha + \beta r_m + (1 - \beta)r_f + \epsilon$. With $r_f$ constant, the raw inte... | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[2].parts[1].widget.answer | key 0.0025 | correct | recomputed from the printed inputs (script A, B) |
| problems-2 | items[2].parts[1].widget.wrong[0].value | slip value 0.00025 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[2].parts[1].widget.wrong[1].value | slip value 0.000625 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[2].parts[1].feedback.correct | $\mathrm{SE}(\hat\alpha) \approx 2.5/\sqrt{100} = 0.25\%$. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[2].parts[1].feedback.generic | Not quite. Divide $s$ by the root of the number of months. | correct | source S-problems-2 |
| problems-2 | items[2].parts[1].feedback.byKey.by-n | That divides by 100. The error of a mean divides by $\sqrt n = 10$. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[2].parts[1].feedback.byKey.variance | That is $s^2/n$, a variance. Take the root: $2.5/10$. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[2].parts[1].explain.text | With the market's excess mean near 0, $\mathrm{SE}(\hat\alpha) = s\sqrt{1/n + \bar x^2/S_{xx}}$ is close to... | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[2].parts[2].widget.answer | key 1.4 | correct | recomputed from the printed inputs (script A, B) |
| problems-2 | items[2].parts[2].widget.wrong[0].value | slip value 1.8 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[2].parts[2].widget.wrong[1].value | slip value 1.2 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[2].parts[2].widget.wrong[2].value | slip value 14 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[2].parts[2].widget.wrong[3].value | slip value 0.7143 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[2].parts[2].feedback.correct | $t = 0.35/0.25 = 1.4$. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[2].parts[2].feedback.generic | Not quite. Divide the alpha by its standard error. | correct | source S-problems-2 |
| problems-2 | items[2].parts[2].feedback.byKey.raw | That uses the raw intercept 0.45%. The alpha is 0.35%, so $t = 1.4$. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[2].parts[2].feedback.byKey.beta | That uses 0.30%, the $\beta r_f$ slip in part 1. The alpha is 0.35%. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[2].parts[2].feedback.byKey.carried-n | That divides by 0.025%, the slip in part 2. With $\mathrm{SE} = 0.25\%$, $t = 1.4$. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[2].parts[2].feedback.byKey.inverted | That is $0.25/0.35$. The estimate goes on top. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[2].parts[2].explain.text | $t = 1.4$ falls short of about 2, so 100 months cannot tell this alpha from zero. The raw intercept would h... | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[2].parts[3].widget.answer | key 205 | correct | recomputed from the printed inputs (script A, B) |
| problems-2 | items[2].parts[3].widget.wrong[0].value | slip value 124 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[2].parts[3].widget.wrong[1].value | slip value 143 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[2].parts[3].widget.wrong[2].value | slip value 278 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[2].parts[3].widget.wrong[3].value | slip value 204 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[2].parts[3].widget.wrong[4].value | slip value 105 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[2].parts[3].feedback.correct | $t$ grows with $\sqrt n$, so we need $100 \times (2/1.4)^2$ months, just over 204: the first whole number i... | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[2].parts[3].feedback.generic | Not quite. $t = \hat\alpha\sqrt n/s$, so $t$ grows with the root of the number of months. | correct | source S-problems-2 |
| problems-2 | items[2].parts[3].feedback.byKey.raw | That starts from $t = 1.8$, the raw-intercept slip. From $t = 1.4$ you need $100 \times (2/1.4)^2$ months. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[2].parts[3].feedback.byKey.linear | $t$ grows with $\sqrt n$, not with $n$. Square the ratio: $100 \times (2/1.4)^2$. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[2].parts[3].feedback.byKey.beta | That starts from $t = 1.2$, the slip in part 1. From $t = 1.4$ the answer is 205. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[2].parts[3].feedback.byKey.round-down | 204 months give $t = 1.4\sqrt{2.04}$, just under 2. Round up to 205. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[2].parts[3].feedback.byKey.extra | That is the months still to add. The question asks for the whole record: 205. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[2].parts[3].explain.text | $t = \hat\alpha\sqrt n/s$ scales with $\sqrt n$, so $1.4\sqrt{n/100} \ge 2$ needs $n \ge 204.08$. That is 2... | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[3].prose | Over 50 months, the supermarket chain regresses its monthly excess returns against those of the market. The... | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[3].parts[0].widget.answer | key 0.035 | correct | recomputed from the printed inputs (script A, B) |
| problems-2 | items[3].parts[0].widget.wrong[0].value | slip value 0.034293 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[3].parts[0].widget.wrong[1].value | slip value 0.034641 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[3].parts[0].widget.wrong[2].value | slip value 0.1225 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[3].parts[0].feedback.correct | $s^2 = 588/48 = 12.25$, so $s = 3.50\%$. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[3].parts[0].feedback.generic | Not quite. Divide SSE by $n - 2$, then take the root. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[3].parts[0].feedback.byKey.by-n | That divides by 50. Two coefficients were fitted, so divide by 48. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[3].parts[0].feedback.byKey.n-1 | That divides by 49. The fit estimated an intercept and a slope, so divide by 48. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[3].parts[0].feedback.byKey.no-root | 12.25 is $s^2$, in %². Take the root. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[3].parts[0].explain.text | Two coefficients were fitted, so divide by $50 - 2 = 48$. Then $s^2 = 12.25$ and $s = 3.5\%$. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[3].parts[1].widget.answer | key 0.1 | correct | recomputed from the printed inputs (script A, B) |
| problems-2 | items[3].parts[1].widget.wrong[0].value | slip value 0.7 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[3].parts[1].widget.wrong[1].value | slip value 0.2236 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[3].parts[1].widget.wrong[2].value | slip value 0.01 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[3].parts[1].feedback.correct | $S_{xx} = 49 \times 5^2 = 1{,}225$, so $\mathrm{SE}(\hat\beta) = 3.5/35 = 0.10$. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[3].parts[1].feedback.generic | Not quite. Build $S_{xx}$ from the market's standard deviation, then divide $s$ by its root. | correct | source S-problems-2 |
| problems-2 | items[3].parts[1].feedback.byKey.no-n | You divided by the market's standard deviation, 5. The error divides by $\sqrt{S_{xx}}$, and $S_{xx} = 49 \... | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[3].parts[1].feedback.byKey.variance | You used $49 \times 5$. $S_{xx}$ is $n - 1$ times the variance, $5^2 = 25$. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[3].parts[1].feedback.byKey.no-root | That is $s^2/S_{xx}$, a variance. Take its root, or divide $s$ by 35. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[3].parts[1].explain.text | The market's sum of squares is $n - 1$ times its variance, $49 \times 25 = 1{,}225$. Its root is 35, and $3... | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[3].parts[2].widget.answer | key -2.6 | correct | recomputed from the printed inputs (script A, B) |
| problems-2 | items[3].parts[2].widget.wrong[0].value | slip value 7.4 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[3].parts[2].widget.wrong[1].value | slip value 2.6 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[3].parts[2].widget.wrong[2].value | slip value -0.3714 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[3].parts[2].widget.wrong[3].value | slip value -1.1628 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[3].parts[2].feedback.correct | $t = (0.74 - 1)/0.10 = -2.6$, on 48 degrees of freedom. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[3].parts[2].feedback.generic | Not quite. Subtract the tested value 1 before dividing by the error. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[3].parts[2].feedback.byKey.zero | That tests $\beta = 0$. The question is whether the shares move one for one with the market, $\beta = 1$. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[3].parts[2].feedback.byKey.sign | $0.74 - 1$ is negative, so $t$ is too: the estimate lies below 1. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[3].parts[2].feedback.byKey.carried | That uses an error of 0.7 from a slip in part 2. With 0.10, $t = -2.6$. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[3].parts[2].feedback.byKey.variance | That uses 0.2236 from a slip in part 2. With 0.10, $t = -2.6$. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[3].parts[2].explain.text | Test against the market's own beta, 1, not against 0. The estimate is 2.6 standard errors below 1. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[3].parts[3].widget.answer | key 0.9411 | correct | recomputed from the printed inputs (script A, B) |
| problems-2 | items[3].parts[3].widget.wrong[0].value | slip value 0.936 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[3].parts[3].widget.wrong[1].value | slip value 0.5389 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[3].parts[3].widget.wrong[2].value | slip value 2.1477 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-2 | items[3].parts[3].feedback.correct | $0.74 + 2.011 \times 0.10 \approx 0.941$. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[3].parts[3].feedback.generic | Not quite. Add $2.011$ standard errors to $\hat\beta$. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[3].parts[3].feedback.byKey.normal | 1.96 is the normal cut-off. With 48 degrees of freedom use 2.011. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[3].parts[3].feedback.byKey.lower | That is the lower end. The upper end adds $2.011 \times 0.10$. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[3].parts[3].feedback.byKey.carried | That uses an error of 0.7 from a slip in part 2. With 0.10 the upper end is 0.941. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[3].parts[3].explain.text | The interval is $0.74 \pm 0.201$, from about 0.539 to 0.941. Its top is below 1. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[3].parts[4].widget.options[0].text | Its beta is below 1 at 5%, since 1 lies outside the interval | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[3].parts[4].widget.options[1].text | Nothing, because a negative $t$ cannot be significant | correct | source S-problems-2 |
| problems-2 | items[3].parts[4].widget.options[1].why | A two-sided test uses $\|t\|$. $\|-2.6\|$ beats 2.011 as surely as $+2.6$ would. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[3].parts[4].widget.options[2].text | The shares have no market exposure, since $\beta = 1$ is rejected | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[3].parts[4].widget.options[2].why | Rejecting $\beta = 1$ is not accepting $\beta = 0$. The interval, 0.539 to 0.941, lies well above 0. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[3].parts[4].widget.options[3].text | The market explains 74% of the shares' moves | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[3].parts[4].widget.options[3].why | 0.74 is a slope, not a share of variance. $R^2$ compares $\hat\beta^2 S_{xx}$ with the total. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[3].parts[4].feedback.correct | $\|t\| = 2.6 > 2.011$, and the interval 0.539 to 0.941 excludes 1: a defensive stock. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[3].parts[4].feedback.generic | Not quite. Compare $\|t\|$ with 2.011, or 1 with the interval. | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| problems-2 | items[3].parts[4].explain.text | Both routes agree: 1 is outside the 95% interval exactly when $\|t\| > 2.011$. A beta near 0.74 means a 1% ... | correct | figures re-run at printed precision (script A, B); source S-problems-2 |
| l9-several-predictors | objectives[0] | Fit and interpret a multiple regression. | correct | source S-l9 |
| l9-several-predictors | screens[0].prose | A market maker logs six days: trades in hundreds, the day's volatility, and profit in £k. Days 3 and 4 had ... | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[0].canvas | canvas (table) | correct | data refitted where a figure is printed from it (script B) |
| l9-several-predictors | screens[0].widget.answer | key 1.0 | correct | recomputed from the printed inputs (script A, B) |
| l9-several-predictors | screens[0].widget.accept | 1.0 exactly: 12.3 − 11.3. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[0].widget.wrong[0].value | slip value -1.0 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l9-several-predictors | screens[0].widget.wrong[1].value | slip value 12.3 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l9-several-predictors | screens[0].widget.wrong[2].value | slip value 1.3 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l9-several-predictors | screens[0].hints[0].text | Find the profit on day 3 and on day 4. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[0].hints[1].text | Days 3 and 4 differ only in trades: 300 against 400. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[0].hints[2].text | Day 4 made 12.3 and day 3 made 11.3. Subtract. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[0].feedback.correct | Day 4 made £1.0k more, with volatility held at 2%. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[0].feedback.generic | Not quite right. Subtract day 3's profit from day 4's. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[0].feedback.byKey.reversed | You subtracted day 4 from day 3. Day 4 had more trades, so take day 3 from day 4. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[0].feedback.byKey.level | That is day 4's whole profit. You want the difference from day 3. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[0].feedback.byKey.pair12 | That compares days 1 and 2. The question asks about days 3 and 4. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[0].explain.text | Day 4 earned 12.3 and day 3 earned 11.3: £1.0k more for 100 more trades, at the same volatility. Days 1 and... | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[0].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l9-several-predictors | screens[1].prose | Each line is one volatility level, labelled at its two days. The lines share a slope $b_1$ per 100 trades. ... | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[1].canvas | canvas (plane) | correct | data refitted where a figure is printed from it (script B) |
| l9-several-predictors | screens[1].hints[0].text | Start with $b_2$: pull the three lines apart until each sits near its own pair. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[1].hints[1].text | Then tilt them with $b_1$. Each pair rises from left to right. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[1].hints[2].text | Try $b_2 = 3$, then raise $b_1$ until the squared misses are smallest. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[1].feedback.correct | With $b_1 = 1.0$ and $b_2 = 3.0$ the squared misses fall to 0.12, the least possible. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[1].feedback.generic | Not quite right. Watch the sum of squared misses: make it as small as you can. | correct | source S-l9 |
| l9-several-predictors | screens[1].feedback.byKey.no-vol | You left $b_2$ near 0, so all three lines lie on top of each other. Volatility needs its own effect. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[1].feedback.byKey.b1 | The lines are apart, but their tilt is off. Within each pair, profit rises by about 1 per 100 trades. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[1].feedback.byKey.b2 | The tilt is right, but the gap between the lines is off. Each 1% of volatility moves a line by $b_2$. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[1].explain.text | You fitted two slopes at once: $b_1 = 1.0$ per 100 trades and $b_2 = 3.0$ per 1% of volatility. Each slope ... | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[1].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l9-several-predictors | screens[2].prose | You fitted a **multiple regression**: $y = \beta_0 + \beta_1 x_1 + \beta_2 x_2 + \varepsilon$. Stack the si... | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[2].canvas | canvas (matrix) | correct | data refitted where a figure is printed from it (script B) |
| l9-several-predictors | screens[2].widget.options[0].text | Each 1 multiplies $\beta_0$, so every day gets the same intercept | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[2].widget.options[1].text | It counts the days, so the fit knows $n$ | correct | source S-l9 |
| l9-several-predictors | screens[2].widget.options[1].why | The ones do produce $n$ later, in $\mathbf{X}^T\mathbf{X}$. Their job here is to carry $\beta_0$ into every... | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[2].widget.options[2].text | It makes $\mathbf{X}$ square so it can be inverted | correct | source S-l9 |
| l9-several-predictors | screens[2].widget.options[2].why | $\mathbf{X}$ is 6 by 3 and is never inverted. Row times column: the 1 meets $\beta_0$. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[2].widget.options[3].text | It changes nothing; the fit is the same without it | correct | source S-l9 |
| l9-several-predictors | screens[2].widget.options[3].why | Without it the fitted plane must pass through zero profit at zero trades and zero volatility. The slopes wo... | correct | source S-l9 |
| l9-several-predictors | screens[2].hints[0].text | Multiply row 1 of $\mathbf{X}$ by $\boldsymbol\beta$. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[2].hints[1].text | Row 1 times $\boldsymbol\beta$ is $1 \cdot \beta_0 + 1 \cdot \beta_1 + 3 \cdot \beta_2$. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[2].hints[2].text | The first 1 multiplies $\beta_0$ in every row, so every day gets $\beta_0$ added. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[2].feedback.correct | The column of ones carries the intercept into every row. | correct | source S-l9 |
| l9-several-predictors | screens[2].feedback.generic | Not quite right. Multiply one row of $\mathbf{X}$ by $\boldsymbol\beta$ and see what the 1 meets. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[2].feedback.byKey.count | You took the ones as a counter. In $\mathbf{X}\boldsymbol\beta$ each 1 multiplies $\beta_0$. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[2].feedback.byKey.square | You expected $\mathbf{X}$ to be inverted. Only the 3 by 3 matrix $\mathbf{X}^T\mathbf{X}$ is. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[2].explain.text | Row 1 of $\mathbf{X}\boldsymbol\beta$ is $\beta_0 + 1\beta_1 + 3\beta_2$, day 1's fitted profit. The 1 puts... | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[2].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l9-several-predictors | screens[3].prose | Least squares solves the normal equations $\mathbf{X}^T\mathbf{X}\hat{\boldsymbol\beta} = \mathbf{X}^T\math... | correct | source S-l9 |
| l9-several-predictors | screens[3].canvas | canvas (matrix) | correct | data refitted where a figure is printed from it (script B) |
| l9-several-predictors | screens[3].widget.columns[0] |  | correct | source S-l9 |
| l9-several-predictors | screens[3].widget.columns[1] | 1 | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[3].widget.columns[2] | $x_1$ | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[3].widget.columns[3] | $x_2$ | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[3].widget.rows[0][0] | 1 | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[3].widget.rows[0][1] | 6 | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[3].widget.rows[0][2].answer | key 21 | correct | recomputed from the printed inputs (script A, B) |
| l9-several-predictors | screens[3].widget.rows[0][3].answer | key 12 | correct | recomputed from the printed inputs (script A, B) |
| l9-several-predictors | screens[3].widget.rows[1][0] | $x_1$ | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[3].widget.rows[1][1] | · | correct | source S-l9 |
| l9-several-predictors | screens[3].widget.rows[1][2].answer | key 91 | correct | recomputed from the printed inputs (script A, B) |
| l9-several-predictors | screens[3].widget.rows[1][3].answer | key 34 | correct | recomputed from the printed inputs (script A, B) |
| l9-several-predictors | screens[3].widget.rows[2][0] | $x_2$ | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[3].widget.rows[2][1] | · | correct | source S-l9 |
| l9-several-predictors | screens[3].widget.rows[2][2] | · | correct | source S-l9 |
| l9-several-predictors | screens[3].widget.rows[2][3].answer | key 28 | correct | recomputed from the printed inputs (script A, B) |
| l9-several-predictors | screens[3].hints[0].text | The (1, $x_1$) entry is the ones column dotted with $x_1$: the sum of the trades. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[3].hints[1].text | The ($x_1$, $x_2$) entry is $\sum x_1 x_2 = 1 \cdot 3 + 2 \cdot 3 + \dots$ | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[3].hints[2].text | $\sum x_1 = 21$, $\sum x_2 = 12$, $\sum x_1^2 = 91$. Now find $\sum x_1 x_2$ and $\sum x_2^2$. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[3].feedback.correct | Every entry is a sum of products of two columns. | correct | source S-l9 |
| l9-several-predictors | screens[3].feedback.generic | Not quite right. Each entry is a sum over the six days: $\sum x_1$, $\sum x_1^2$, $\sum x_1x_2$ and so on. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[3].explain.text | You found $\sum x_1 = 21$, $\sum x_2 = 12$, $\sum x_1^2 = 91$, $\sum x_1x_2 = 34$ and $\sum x_2^2 = 28$. Th... | imprecise | the raw sum 34 mixes the means in: centred, the cross term is 34 - 6 x 3.5 x 2 = -8 and r = -0.956, so the predictors move oppositely while 34 is positive (Wooldridge 3.4 uses the centred R_j^2). Finding 4 |
| l9-several-predictors | screens[4].prose | With the matrix built, one call solves the three equations. `np.linalg.solve(M, v)` solves $M\mathbf{z} = \... | correct | source S-l9 |
| l9-several-predictors | screens[4].canvas | canvas (matrix) | correct | data refitted where a figure is printed from it (script B) |
| l9-several-predictors | screens[4].widget.tests | code widget: 5 hidden tests, model solution, starter, 2 mutants | correct | solution passes, starter fails, each mutant first fails the test whose line names it (script D) |
| l9-several-predictors | screens[4].widget.how | Check runs 5 hidden tests. Each returns the three coefficients rounded to 6 places, compared with `math.isc... | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[4].hints[0].text | The matrix is `X.T @ X` and the right-hand side is `X.T @ y`. | correct | source S-l9 |
| l9-several-predictors | screens[4].hints[1].text | Pass both to `np.linalg.solve`, matrix first. | correct | source S-l9 |
| l9-several-predictors | screens[4].hints[2].text | `beta = np.linalg.solve(X.T @ X, X.T @ y)`. | correct | source S-l9 |
| l9-several-predictors | screens[4].feedback.correct | For the six days, $\hat{\boldsymbol\beta} = (2.2, 1.0, 3.0)$. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[4].feedback.generic | Some tests failed. For the six days the answer is `[2.2, 1.0, 3.0]`. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[4].feedback.byKey.test-1 | For the six days the answer is `[2.2, 1.0, 3.0]`. Check you used `@` and `X.T @ X`, not `X @ X.T`. A shape ... | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[4].feedback.byKey.error | Your code did not load, so no test ran. Check for a missing bracket, colon or indent, or a failing line out... | correct | source S-l9 |
| l9-several-predictors | screens[4].explain.text | Running `fit(x1, x2, y)` gives `[2.2, 1.0, 3.0]`: the slopes you found with the sliders, plus the intercept... | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[4].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l9-several-predictors | screens[5].prose | Keep only days 1, 2 and 3, and fit the same model: an intercept and two slopes. That is three unknowns and ... | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[5].canvas | canvas (matrix) | correct | data refitted where a figure is printed from it (script B) |
| l9-several-predictors | screens[5].widget.options[0].text | 0: a square, invertible $\mathbf{X}$ is solved exactly | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[5].widget.options[1].text | 0.12, as with six days | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[5].widget.options[1].why | You kept the old fit. With three days the coefficients change and every point is hit. | correct | source S-l9 |
| l9-several-predictors | screens[5].widget.options[2].text | About 0.06: half the days, half the misses | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[5].widget.options[2].why | You scaled the old SSE. Three equations in three unknowns leave no miss at all. | correct | source S-l9 |
| l9-several-predictors | screens[5].widget.options[3].text | It cannot be fitted with so few days | correct | source S-l9 |
| l9-several-predictors | screens[5].widget.options[3].why | It can: $\mathbf{X}$ is 3 by 3 with independent columns, so it has an exact solution. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[5].hints[0].text | Count the equations and the unknowns. | correct | source S-l9 |
| l9-several-predictors | screens[5].hints[1].text | Three rows, three unknowns, and the columns are independent. | correct | source S-l9 |
| l9-several-predictors | screens[5].hints[2].text | Solving exactly gives $b_0 = 0.8$, $b_1 = 1.3$, $b_2 = 3.3$. Check day 1. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[5].feedback.correct | With $n = k + 1$ the fit is exact: $R^2 = 1$ and every residual is 0. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[5].feedback.generic | Not quite right. Three equations in three unknowns can be met exactly. | correct | source S-l9 |
| l9-several-predictors | screens[5].feedback.byKey.same | You kept the six-day coefficients. Refitting on three days changes them to $(0.8, 1.3, 3.3)$. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[5].feedback.byKey.none | You expected too few days to fail. Three independent equations fix three unknowns exactly. | correct | source S-l9 |
| l9-several-predictors | screens[5].explain.text | $b_0 = 0.8$, $b_1 = 1.3$, $b_2 = 3.3$ hit all three days, so $\mathrm{SSE} = 0$ and $R^2 = 1$. But $n - k -... | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[5].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l9-several-predictors | screens[6].prose | The fit leaves $\mathrm{SSE} = 0.12$ against $\mathrm{SST} = 5.62$, so $R^2 = 0.9786$. Add a column of rand... | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[6].canvas | canvas (table) | correct | data refitted where a figure is printed from it (script B) |
| l9-several-predictors | screens[6].widget.answer | key 0.949 | correct | recomputed from the printed inputs (script A, B) |
| l9-several-predictors | screens[6].widget.accept | 0.949 ± 0.002: $1 - 0.0204 \times 5/2 = 0.949$. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[6].widget.wrong[0].value | slip value 0.966 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l9-several-predictors | screens[6].widget.wrong[1].value | slip value 0.9796 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l9-several-predictors | screens[6].widget.wrong[2].value | slip value 0.9388 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l9-several-predictors | screens[6].hints[0].text | Start from $1 - R^2 = 0.0204$. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[6].hints[1].text | Here $n - 1 = 5$ and $n - k - 1 = 6 - 3 - 1 = 2$. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[6].hints[2].text | $\bar R^2 = 1 - 0.0204 \times \tfrac{5}{2}$. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[6].feedback.correct | $\bar R^2$ falls from 0.9644 to 0.949: the random column did not pay for itself. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[6].feedback.generic | Not quite right. Use $n - 1 = 5$ on top and $n - k - 1 = 2$ underneath. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[6].feedback.byKey.old-k | You used $k = 2$. The random column is a third predictor, so $n - k - 1 = 2$. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[6].feedback.byKey.plain | That is $R^2$ itself. Adjusted $R^2$ multiplies $1 - R^2$ by $\tfrac{n-1}{n-k-1}$. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[6].feedback.byKey.over-n | You used $n = 6$ on top instead of $n - 1 = 5$. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[6].explain.text | $1 - R^2 = 0.0204$, and $\tfrac{5}{2}$ inflates it to 0.051, so $\bar R^2 = 0.949$. Plain $R^2$ rose with t... | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[6].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l9-several-predictors | screens[7].prose | A colleague regresses profit on trades alone and gets a slope of $-0.37$. The labels show each day's volati... | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[7].canvas | canvas (scatter) | correct | data refitted where a figure is printed from it (script B) |
| l9-several-predictors | screens[7].widget.options[0].text | Adds about £1.0k at a given volatility; the $-0.37$ mixes in volatility | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[7].widget.options[1].text | Loses about £0.37k, as the line shows | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[7].widget.options[1].why | You read the one-predictor slope as the effect of trades. Busy days were calm days, and calm days earn less. | correct | source S-l9 |
| l9-several-predictors | screens[7].widget.options[1].canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l9-several-predictors | screens[7].widget.options[2].text | Nothing: the two effects cancel | correct | source S-l9 |
| l9-several-predictors | screens[7].widget.options[2].why | You read the small slope as no effect. Within each volatility level profit rises with trades. | correct | source S-l9 |
| l9-several-predictors | screens[7].widget.options[3].text | Cannot be told from these data | correct | source S-l9 |
| l9-several-predictors | screens[7].widget.options[3].why | It can: days with equal volatility differ only in trades, and they all rise. | correct | source S-l9 |
| l9-several-predictors | screens[7].hints[0].text | Compare days that share a volatility label. | correct | source S-l9 |
| l9-several-predictors | screens[7].hints[1].text | Days 1 and 2 are both 3%. Which way does profit move between them? | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[7].hints[2].text | Every same-volatility pair rises. The line falls because the many-trade days had low volatility. | correct | source S-l9 |
| l9-several-predictors | screens[7].feedback.correct | The one-predictor slope answers a different question: what happens to profit on days with more trades, what... | correct | source S-l9 |
| l9-several-predictors | screens[7].feedback.generic | Not quite right. Look inside each volatility level. | correct | source S-l9 |
| l9-several-predictors | screens[7].feedback.byKey.loses | You read the slope that ignores volatility as the effect of trades. Holding volatility fixed, trades add £1... | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[7].feedback.byKey.nothing | You took a small slope for no effect. Within each volatility level the effect is £1.0k per 100 trades. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[7].explain.text | The many-trade days were calm, and calm days earn £3.0k less per point of volatility. Leaving volatility ou... | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[7].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l9-several-predictors | screens[8].prose | Why does leaving $x_2$ out give $1.0 + 3.0 \times (-0.457)$? Put the steps in order. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[8].widget.lines[0].text | Fit $x_2$ on $x_1$: $x_2 = a + \delta x_1 + u$, with $u$ uncorrelated with $x_1$ by construction | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[8].widget.lines[1].text | Substitute into $y = \beta_0 + \beta_1x_1 + \beta_2x_2 + \varepsilon$: $y = (\beta_0 + \beta_2a) + (\beta_1... | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[8].widget.lines[2].text | The new error $\beta_2u + \varepsilon$ is uncorrelated with $x_1$, so $y$ on $x_1$ alone has slope $\beta_1... | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[8].widget.lines[3].text | Here $\delta = -8/17.5 = -0.457$, so the slope is $1.0 + 3.0 \times (-0.457) = -0.37$ | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[8].widget.answer[0] | aux | correct | source S-l9 |
| l9-several-predictors | screens[8].widget.answer[1] | sub | correct | source S-l9 |
| l9-several-predictors | screens[8].widget.answer[2] | read | correct | source S-l9 |
| l9-several-predictors | screens[8].widget.answer[3] | num | correct | source S-l9 |
| l9-several-predictors | screens[8].hints[0].text | Before substituting, $x_2$ needs to be written in terms of $x_1$. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[8].hints[1].text | The substitution comes second; reading off the slope needs it done. | correct | source S-l9 |
| l9-several-predictors | screens[8].hints[2].text | Fit $x_2$ on $x_1$, substitute, read the slope, then put in numbers. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[8].feedback.correct | The missing predictor's effect $\beta_2$ rides along on $x_1$, scaled by how $x_2$ moves with $x_1$. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[8].feedback.generic | Not quite right. Write $x_2$ in terms of $x_1$ first, then substitute. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[8].feedback.byKey.sub | You substituted before writing $x_2$ in terms of $x_1$. The first line has to supply $a$, $\delta$ and $u$. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[8].feedback.byKey.num | The numbers come last, once the slope $\beta_1 + \beta_2\delta$ is on the page. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[8].explain.text | The bias is $\beta_2\delta$: the left-out effect times how much the left-out predictor moves with the inclu... | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[9].prose | With $k$ predictors, $\mathbf{X}$ has a column of ones and one column per predictor. The least squares coef... | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[9].widget.options[0].text | 5 by 5 | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[9].widget.options[1].text | 4 by 4 | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[9].widget.options[1].why | You counted the predictors but not the intercept. The ones column adds a row and a column. | correct | source S-l9 |
| l9-several-predictors | screens[9].widget.options[2].text | $n$ by $n$ | correct | source S-l9 |
| l9-several-predictors | screens[9].widget.options[2].why | That is $\mathbf{X}\mathbf{X}^T$, one entry per pair of days. $\mathbf{X}^T\mathbf{X}$ has one per pair of ... | correct | source S-l9 |
| l9-several-predictors | screens[9].widget.options[3].text | $n$ by 5 | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[9].widget.options[3].why | That is the shape of $\mathbf{X}$ itself. Multiplying by $\mathbf{X}^T$ on the left leaves 5 by 5. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[9].hints[0].text | How many columns does $\mathbf{X}$ have? | correct | source S-l9 |
| l9-several-predictors | screens[9].hints[1].text | Ones plus 4 predictors. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[9].hints[2].text | $\mathbf{X}$ is $n$ by 5, so $\mathbf{X}^T\mathbf{X}$ is 5 by 5. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[9].feedback.correct | One row and column per coefficient: 5 by 5, whatever $n$ is. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[9].feedback.generic | Not quite right. Count the columns of $\mathbf{X}$, including the ones. | correct | source S-l9 |
| l9-several-predictors | screens[9].explain.text | $\mathbf{X}$ is $n$ by 5, so $\mathbf{X}^T\mathbf{X}$ is 5 by 5 and $\hat{\boldsymbol\beta}$ has 5 entries.... | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[10].prose | We regress a stock's daily excess return (%) on two factors over 250 days. They are the market's excess ret... | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[10].canvas | canvas (table): Fitted coefficients | correct | data refitted where a figure is printed from it (script B) |
| l9-several-predictors | screens[10].widget.answer | key 0.0088 | correct | recomputed from the printed inputs (script A, B) |
| l9-several-predictors | screens[10].widget.accept | 0.88%: $0.01 + 1.08 \times 1.0 - 0.42 \times 0.5$. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[10].widget.wrong[0].value | slip value 0.0109 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l9-several-predictors | screens[10].widget.wrong[1].value | slip value 0.013 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l9-several-predictors | screens[10].widget.wrong[2].value | slip value 0.0087 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l9-several-predictors | screens[10].hints[0].text | Put both factor moves into $0.01 + 1.08\,x_{\text{mkt}} - 0.42\,x_{\text{value}}$. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[10].hints[1].text | The value term is $-0.42 \times 0.5$. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[10].hints[2].text | $0.01 + 1.08 - 0.21 = 0.88$. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[10].feedback.correct | 0.88%: the market adds 1.08 and the value move takes off 0.21. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[10].feedback.generic | Not quite right. Use all three coefficients: $0.01 + 1.08 \times 1.0 - 0.42 \times 0.5$. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[10].feedback.byKey.no-value | You left out the value term. With value up 0.5%, this stock gives back $0.42 \times 0.5 = 0.21$. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[10].feedback.byKey.plus | You added the value term. Its coefficient is negative, so a value rally pulls this stock down. | correct | source S-l9 |
| l9-several-predictors | screens[10].feedback.byKey.no-const | You dropped the intercept, 0.01. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[10].explain.text | $0.01 + 1.08 \times 1.0 - 0.42 \times 0.5 = 0.88$. The $-0.42$ says: on days with the same market move, thi... | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | screens[10].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l9-several-predictors | summary.ideas[0] | A multiple regression gives each predictor its own slope, read with the other predictors held fixed. | correct | source S-l9 |
| l9-several-predictors | summary.ideas[1] | The design matrix $\mathbf{X}$ has a column of ones and one column per predictor; the coefficients solve $\... | correct | source S-l9 |
| l9-several-predictors | summary.ideas[2] | Extra predictors never lower $R^2$; adjusted $R^2$ charges for them, and with $n = k + 1$ the fit is exact ... | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | summary.formula.tex | \hat{\boldsymbol\beta} = (\mathbf{X}^T\mathbf{X})^{-1}\mathbf{X}^T\mathbf{y}, \qquad \bar R^2 = 1 - (1 - R^... | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | summary.formula.note | Solve with `np.linalg.solve`. Form the inverse only when you need its entries, as for standard errors. | correct | source S-l9 |
| l9-several-predictors | summary.trap | A slope from a regression that leaves a predictor out is not that predictor's effect. It carries $\beta_2\d... | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | quiz[0].prose | A desk models execution slippage in basis points: $\text{slip} = 1.5 + 0.8\,\text{size} + 2.1\,\text{vol}$,... | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | quiz[0].widget.answer | key 8.02 | correct | recomputed from the printed inputs (script A, B) |
| l9-several-predictors | quiz[0].widget.accept | 8.02: $1.5 + 0.8 \times 5 + 2.1 \times 1.2$. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | quiz[0].widget.wrong[0].value | slip value 5.5 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l9-several-predictors | quiz[0].widget.wrong[1].value | slip value 6.52 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l9-several-predictors | quiz[0].feedback.correct | $1.5 + 4.0 + 2.52 = 8.02$ bp. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | quiz[0].feedback.generic | Not quite right. Put both predictors and the intercept into the model. | correct | source S-l9 |
| l9-several-predictors | quiz[0].feedback.byKey.no-vol | You left out the volatility term, $2.1 \times 1.2 = 2.52$. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | quiz[0].feedback.byKey.no-const | You left out the intercept, 1.5 bp. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | quiz[0].explain.text | $1.5 + 0.8 \times 5 + 2.1 \times 1.2 = 1.5 + 4.0 + 2.52 = 8.02$ bp. Each term adds its own predictor's cont... | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | quiz[1].prose | Same slippage model: $\text{slip} = 1.5 + 0.8\,\text{size} + 2.1\,\text{vol}$. Big orders tend to be sent o... | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | quiz[1].widget.options[0].text | One more point of size adds 0.8 bp at a given volatility | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | quiz[1].widget.options[1].text | One more point of size adds 0.8 bp, including the extra volatility big orders bring | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | quiz[1].widget.options[1].why | You read 0.8 as the total effect. It holds vol fixed; the one-predictor slope would include the volatility ... | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | quiz[1].widget.options[2].text | Size explains 80% of slippage | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | quiz[1].widget.options[2].why | You read a coefficient as a share of variance. 0.8 is bp per point of size. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | quiz[1].widget.options[3].text | Size matters less than volatility because $0.8 < 2.1$ | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | quiz[1].widget.options[3].why | You compared coefficients in different units. Per point of size and per point of vol are not comparable. | correct | source S-l9 |
| l9-several-predictors | quiz[1].feedback.correct | Each coefficient holds the other predictors fixed. | correct | source S-l9 |
| l9-several-predictors | quiz[1].feedback.generic | Not quite right. A multiple regression coefficient compares orders with the same volatility. | correct | source S-l9 |
| l9-several-predictors | quiz[1].explain.text | 0.8 compares two orders on days of equal volatility that differ by one point of size. Regressing on size al... | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | quiz[2].prose | A regression of monthly returns on 3 predictors uses 40 months and has $R^2 = 0.30$. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | quiz[2].widget.answer | key 0.2417 | correct | recomputed from the printed inputs (script A, B) |
| l9-several-predictors | quiz[2].widget.accept | 0.2417: $1 - 0.70 \times 39/36$. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | quiz[2].widget.wrong[0].value | slip value 0.2222 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l9-several-predictors | quiz[2].widget.wrong[1].value | slip value 0.3 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l9-several-predictors | quiz[2].feedback.correct | $1 - 0.70 \times \tfrac{39}{36} = 0.2417$. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | quiz[2].feedback.generic | Not quite right. Use $\bar R^2 = 1 - (1 - R^2)\tfrac{n-1}{n-k-1}$ with $n = 40$, $k = 3$. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | quiz[2].feedback.byKey.k-plus | You used $n = 40$ on top. The formula is $\tfrac{n - 1}{n - k - 1} = \tfrac{39}{36}$. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | quiz[2].feedback.byKey.plain | That is $R^2$ itself. Adjusted $R^2$ is always lower when $k \geq 1$ and $R^2 < 1$. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | quiz[2].explain.text | $n - 1 = 39$ and $n - k - 1 = 36$, so $\bar R^2 = 1 - 0.70 \times 1.0833 = 0.2417$. The penalty grows as $k... | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | quiz[3].prose | A junior analyst fits a stock's returns on 4 factors plus an intercept, using 5 months of data. They report... | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | quiz[3].widget.options[0].text | Nothing: with independent columns in $\mathbf{X}$, 5 coefficients fit any 5 returns exactly | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | quiz[3].widget.options[1].text | The factors explain the stock completely | correct | source S-l9 |
| l9-several-predictors | quiz[3].widget.options[1].why | You read $R^2$ at face value. With $n = k + 1$ and independent columns in $\mathbf{X}$, any returns give $R... | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | quiz[3].widget.options[2].text | The model is overfitted but its $t$-statistics still show which factors matter | correct | source S-l9 |
| l9-several-predictors | quiz[3].widget.options[2].why | With $n - k - 1 = 0$ there is no $s^2$, so no standard errors and no $t$-statistics exist. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | quiz[3].widget.options[3].text | Adjusted $R^2$ will also be 1 | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | quiz[3].widget.options[3].why | Adjusted $R^2$ divides by $n - k - 1 = 0$, so it is undefined. | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l9-several-predictors | quiz[3].feedback.correct | Five equations, five unknowns: an exact fit by construction. | correct | source S-l9 |
| l9-several-predictors | quiz[3].feedback.generic | Not quite right. Compare the number of months with the number of coefficients. | correct | source S-l9 |
| l9-several-predictors | quiz[3].explain.text | With $n = 5$ and $k + 1 = 5$ coefficients, $\mathbf{X}$ is square; with independent columns it is invertibl... | correct | figures re-run at printed precision (script A, B); source S-l9 |
| l10-collinearity | objectives[0] | Recognise collinearity and its effect on coefficients and their errors. | correct | source S-l10 |
| l10-collinearity | screens[0].prose | A desk regresses next-hour returns (bp) on two signals, A and B. Both measure order-book imbalance, so they... | correct | source S-l10 |
| l10-collinearity | screens[0].canvas | canvas (table): Same model, two months of 20 days. Signals A and B have correlation 0.98. | correct | data refitted where a figure is printed from it (script B) |
| l10-collinearity | screens[0].widget.options[0].text | $\hat\beta_A + \hat\beta_B$ | correct | source S-l10 |
| l10-collinearity | screens[0].widget.options[1].text | $\hat\beta_A$ | correct | source S-l10 |
| l10-collinearity | screens[0].widget.options[1].why | Month 1 says 1.392 and month 2 says $-0.482$: not even the same sign. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[0].widget.options[1].canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l10-collinearity | screens[0].widget.options[2].text | $\hat\beta_B$ | correct | source S-l10 |
| l10-collinearity | screens[0].widget.options[2].why | $\hat\beta_B$ moves from $-0.335$ to 1.560, a swing of nearly 1.9. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[0].widget.options[2].canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l10-collinearity | screens[0].widget.options[3].text | $\hat\beta_A - \hat\beta_B$ | correct | source S-l10 |
| l10-collinearity | screens[0].widget.options[3].why | That is 1.727 in month 1 and $-2.042$ in month 2. Try adding instead. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[0].hints[0].text | Both $R^2$ values are close. Look for a combination of the two coefficients that is close too. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[0].hints[1].text | Add the two coefficients in each row. | correct | source S-l10 |
| l10-collinearity | screens[0].hints[2].text | Month 1: $1.392 - 0.335 = 1.057$. Month 2: $-0.482 + 1.560 = 1.078$. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[0].feedback.correct | The sum is 1.057 in month 1 and 1.078 in month 2. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[0].feedback.generic | Not quite right. Combine the two coefficients in each row, then compare the months. | correct | source S-l10 |
| l10-collinearity | screens[0].feedback.byKey.a | You compared $\hat\beta_A$ across months. It flips sign, so it is the least stable number here. | correct | source S-l10 |
| l10-collinearity | screens[0].explain.text | Each coefficient swings and even flips sign, yet the sum stays near 1.06 and $R^2$ near 0.78. When A and B ... | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[0].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l10-collinearity | screens[1].prose | The ellipse holds the plausible pairs $(\beta_A, \beta_B)$ from a fit of 100 days, true values $(0.5, 0.5)$... | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[1].canvas | canvas (plane) | correct | data refitted where a figure is printed from it (script B) |
| l10-collinearity | screens[1].widget.answer | key 3.2 | correct | recomputed from the printed inputs (script A, B) |
| l10-collinearity | screens[1].widget.accept | 3.20 ± 0.02: $1/\sqrt{1 - 0.95^2} = 3.20$. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[1].widget.wrong[0].value | slip value 10.26 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l10-collinearity | screens[1].widget.wrong[1].value | slip value 0.95 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l10-collinearity | screens[1].hints[0].text | Drag the slider to 0.95 and read the caption. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[1].hints[1].text | The caption gives the factor directly. Watch the ellipse as you go. | correct | source S-l10 |
| l10-collinearity | screens[1].hints[2].text | At $r = 0.95$ the factor is $1/\sqrt{1 - 0.9025} = 3.20$. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[1].feedback.correct | At $r = 0.95$ the standard error is 3.2 times as large. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[1].feedback.generic | Not quite right. Set the slider to 0.95 and read the factor in the caption. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[1].feedback.byKey.variance | That is the factor on the variance, $1/(1 - r^2)$. The standard error is its square root. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[1].feedback.byKey.r | That is the correlation itself. Read the factor from the caption at $r = 0.95$. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[1].explain.text | As $r$ rises the ellipse stretches along the dashed line $\beta_A + \beta_B = 1$. Across that line it stays... | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[1].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l10-collinearity | screens[2].prose | You found the standard error 3.20 times larger at $r = 0.95$. The **variance** grows by the square of that ... | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[2].canvas | canvas (plane) | correct | data refitted where a figure is printed from it (script B) |
| l10-collinearity | screens[2].widget.answer | key 10.26 | correct | recomputed from the printed inputs (script A, B) |
| l10-collinearity | screens[2].widget.accept | 10.26 ± 0.03: $1/(1 - 0.9025)$. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[2].widget.wrong[0].value | slip value 3.2 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l10-collinearity | screens[2].widget.wrong[1].value | slip value 20.0 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l10-collinearity | screens[2].hints[0].text | Square the factor 3.20. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[2].hints[1].text | Or compute $1/(1 - r^2)$ directly. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[2].hints[2].text | $1/(1 - 0.9025) = 1/0.0975 = 10.26$. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[2].feedback.correct | A VIF of 10.26: the variance is ten times what it would be with uncorrelated signals. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[2].feedback.generic | Not quite right. The VIF is $1/(1 - r^2)$, the square of the standard error factor. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[2].feedback.byKey.se | That is the standard error factor. The VIF is its square. | correct | source S-l10 |
| l10-collinearity | screens[2].feedback.byKey.no-square | You used $1/(1 - r)$. The formula squares the correlation: $1/(1 - r^2)$. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[2].explain.text | $\mathrm{VIF} = 1/(1 - 0.95^2) = 10.26$. A VIF above 10 is the usual warning sign. It means the data carry ... | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[2].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l10-collinearity | screens[3].prose | Centre both signals and scale them to variance 1. Then $\mathbf{X}^T\mathbf{X} = n\begin{bmatrix} 1 & r \\ ... | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[3].canvas | canvas (matrix) | correct | data refitted where a figure is printed from it (script B) |
| l10-collinearity | screens[3].widget.answer | key 50.25 | correct | recomputed from the printed inputs (script A, B) |
| l10-collinearity | screens[3].widget.accept | 50.25 ± 0.05: $1/(1 - 0.9801)$. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[3].widget.wrong[0].value | slip value 100.0 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l10-collinearity | screens[3].widget.wrong[1].value | slip value 0.0199 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l10-collinearity | screens[3].hints[0].text | The top-left entry is $\tfrac{1}{1 - r^2} \times 1$. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[3].hints[1].text | At $r = 0.99$, $r^2 = 0.9801$. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[3].hints[2].text | $1/(1 - 0.9801) = 1/0.0199 = 50.25$. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[3].feedback.correct | 50.25: the variance of $\hat\beta_A$ is 50 times its uncorrelated value. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[3].feedback.generic | Not quite right. Compute $\tfrac{1}{1 - r^2}$ at $r = 0.99$. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[3].feedback.byKey.no-sq | You used $1/(1 - r)$. The determinant is $1 - r^2$. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[3].feedback.byKey.det | That is the determinant, $1 - r^2$. The entry is its reciprocal. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[3].explain.text | The determinant $1 - r^2 = 0.0199$ is nearly 0, so the inverse is huge: 50.25 on the diagonal. The off-diag... | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[3].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l10-collinearity | screens[4].prose | The eigenvalues of $\begin{bmatrix} 1 & r \\ r & 1 \end{bmatrix}$ are $1 + r$, along $(1, 1)$, and $1 - r$,... | correct | statsmodels condition_number = sqrt of the eigenvalue ratio of exog^T exog (checked against the l7 table, 1.30); pointer: elimination l11 is "Zero determinant, squashed space" and defines the condition number |
| l10-collinearity | screens[4].canvas | canvas (matrix) | correct | data refitted where a figure is printed from it (script B) |
| l10-collinearity | screens[4].widget.answer | key 39 | correct | recomputed from the printed inputs (script A, B) |
| l10-collinearity | screens[4].widget.accept | 39: $1.95 / 0.05$. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[4].widget.wrong[0].value | slip value 10.26 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l10-collinearity | screens[4].widget.wrong[1].value | slip value 0.0256 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l10-collinearity | screens[4].hints[0].text | Divide the larger eigenvalue by the smaller. | correct | source S-l10 |
| l10-collinearity | screens[4].hints[1].text | The eigenvalues are 1.95 and 0.05. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[4].hints[2].text | $1.95 / 0.05 = 39$. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[4].feedback.correct | 39: the matrix is 39 times stiffer in one direction than the other. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[4].feedback.generic | Not quite right. Divide $1 + r$ by $1 - r$. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[4].feedback.byKey.vif | That is the VIF. The condition number compares the two eigenvalues. | correct | source S-l10 |
| l10-collinearity | screens[4].feedback.byKey.inv | You divided the small eigenvalue by the large one. Put the larger on top. | correct | source S-l10 |
| l10-collinearity | screens[4].explain.text | The data spread widely along $(1, 1)$, so the sum $\beta_A + \beta_B$ is well measured. Along $(1, -1)$ the... | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[4].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l10-collinearity | screens[5].prose | A data error stores signal B as exactly $2 \times$ signal A. Now $r = 1$, and the columns of $\mathbf{X}$ a... | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[5].canvas | canvas (matrix) | correct | data refitted where a figure is printed from it (script B) |
| l10-collinearity | screens[5].widget.options[0].text | No single answer: every pair with the same $\beta_A + 2\beta_B$ fits equally well | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[5].widget.options[1].text | One answer, with very large standard errors | correct | source S-l10 |
| l10-collinearity | screens[5].widget.options[1].why | That is near collinearity. With an exact copy $\mathbf{X}^T\mathbf{X}$ is singular and has no inverse at all. | correct | source S-l10 |
| l10-collinearity | screens[5].widget.options[2].text | $\beta_B = 0$, since B adds nothing new | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[5].widget.options[2].why | Some software drops a column for you. The equations themselves allow a whole line of answers. | correct | source S-l10 |
| l10-collinearity | screens[5].widget.options[3].text | $\beta_A = \beta_B$, splitting the effect evenly | correct | source S-l10 |
| l10-collinearity | screens[5].widget.options[3].why | Nothing in the data prefers an even split. Any pair on the line fits the same. | correct | source S-l10 |
| l10-collinearity | screens[5].hints[0].text | Column B is twice column A. What does that do to $\mathbf{X}\boldsymbol\beta$? | correct | source S-l10 |
| l10-collinearity | screens[5].hints[1].text | $\beta_A A + \beta_B B = (\beta_A + 2\beta_B) A$. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[5].hints[2].text | Only $\beta_A + 2\beta_B$ affects the fit, so $\mathbf{X}^T\mathbf{X}$ is singular and the solution is a line. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[5].feedback.correct | Only $\beta_A + 2\beta_B$ is identified; the split is not. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[5].feedback.generic | Not quite right. Write $\beta_A A + \beta_B B$ using $B = 2A$. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[5].feedback.byKey.huge | You treated exact collinearity like near collinearity. Here $\det(\mathbf{X}^T\mathbf{X}) = 0$, so there is... | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[5].feedback.byKey.zero | You let the software choose. Mathematically $\beta_B = 0$ is just one point on the line of solutions. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[5].explain.text | Row 3 of $\mathbf{X}^T\mathbf{X}$ is twice row 2, so its determinant is 0. Every pair with the same $\beta_... | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[5].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l10-collinearity | screens[6].prose | Next-month stock returns (%) on 6-month and 12-month momentum, over 120 months. The signals have correlatio... | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[6].canvas | canvas (console) | correct | data refitted where a figure is printed from it (script B) |
| l10-collinearity | screens[6].widget.options[0].text | Together they predict returns; the data cannot split the credit | correct | source S-l10 |
| l10-collinearity | screens[6].widget.options[1].text | Neither signal matters, so drop both | correct | source S-l10 |
| l10-collinearity | screens[6].widget.options[1].why | You read each small $t$ as no effect. The $F$ test asks about both at once: $p = 0.0004$. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[6].widget.options[1].canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l10-collinearity | screens[6].widget.options[2].text | Keep mom6 and drop mom12, the weaker one | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[6].widget.options[2].why | You chose by $t$, but with $r = 0.95$ either one alone looks strong. Alone, mom12 has $t = 3.68$. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[6].widget.options[3].text | Long 12-month momentum loses money: its coefficient is negative | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[6].widget.options[3].why | You read the sign swing as a real effect. Alone, mom12 has slope $+0.505$ and $t = 3.68$. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[6].hints[0].text | Which line tests both signals together? | correct | source S-l10 |
| l10-collinearity | screens[6].hints[1].text | The $F$-statistic asks whether both slopes are zero at once. | correct | source S-l10 |
| l10-collinearity | screens[6].hints[2].text | $F = 8.3$ with $p = 0.0004$: together they matter. The large standard errors come from $r = 0.95$, a VIF of... | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[6].feedback.correct | The joint test is strong; the individual $t$ values are small because the signals share their information. | correct | source S-l10 |
| l10-collinearity | screens[6].feedback.generic | Not quite right. Compare the individual $t$ values with the joint $F$ test. | correct | source S-l10 |
| l10-collinearity | screens[6].feedback.byKey.drop | You read each small $t$ as no effect. Collinearity inflated both standard errors by $\sqrt{10.3} = 3.2$; th... | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[6].feedback.byKey.neg | You read a collinear coefficient's sign as real. Fitted alone, mom12 has slope $+0.505$ and $t = 3.68$. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[6].explain.text | Alone, mom6 has $t = 4.06$ and mom12 has $t = 3.68$. Together their VIF is 10.3, so each standard error is ... | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[6].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l10-collinearity | screens[7].prose | Why is the factor $1/(1 - r^2)$? Centre both predictors and scale them to variance 1, so the intercept sepa... | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[7].widget.lines[0].text | $\operatorname{Var}(\hat{\boldsymbol\beta}) = \sigma^2(\mathbf{X}^T\mathbf{X})^{-1}$, the covariance of lea... | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[7].widget.lines[1].text | $\mathbf{X}^T\mathbf{X} = n\begin{bmatrix} 1 & r \\ r & 1 \end{bmatrix}$, since each scaled column has $\su... | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[7].widget.lines[2].text | $(\mathbf{X}^T\mathbf{X})^{-1} = \dfrac{1}{n(1 - r^2)}\begin{bmatrix} 1 & -r \\ -r & 1 \end{bmatrix}$, the ... | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[7].widget.lines[3].text | $\operatorname{Var}(\hat\beta_A) = \dfrac{\sigma^2}{n}\cdot\dfrac{1}{1 - r^2}$, the top-left entry times $\... | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[7].widget.lines[4].text | At $r = 0$ this is $\sigma^2/n$, so the inflation factor is $1/(1 - r^2)$ | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[7].widget.answer[0] | var | correct | source S-l10 |
| l10-collinearity | screens[7].widget.answer[1] | xtx | correct | source S-l10 |
| l10-collinearity | screens[7].widget.answer[2] | inv | correct | source S-l10 |
| l10-collinearity | screens[7].widget.answer[3] | read | correct | source S-l10 |
| l10-collinearity | screens[7].widget.answer[4] | ratio | correct | source S-l10 |
| l10-collinearity | screens[7].hints[0].text | Start from the general covariance formula. | correct | source S-l10 |
| l10-collinearity | screens[7].hints[1].text | Build $\mathbf{X}^T\mathbf{X}$ before inverting it. | correct | source S-l10 |
| l10-collinearity | screens[7].hints[2].text | Formula, then the matrix, then its inverse, then read off the entry, then compare with $r = 0$. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[7].feedback.correct | The factor comes from the determinant $1 - r^2$ of the correlation matrix. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[7].feedback.generic | Not quite right. You need $\mathbf{X}^T\mathbf{X}$ before you can invert it. | correct | source S-l10 |
| l10-collinearity | screens[7].feedback.byKey.inv | You inverted before building the matrix. Write $\mathbf{X}^T\mathbf{X}$ first. | correct | source S-l10 |
| l10-collinearity | screens[7].feedback.byKey.ratio | The comparison with $r = 0$ comes last, once $\operatorname{Var}(\hat\beta_A)$ is written down. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[7].explain.text | With more predictors the same steps give $\mathrm{VIF}_j = 1/(1 - R_j^2)$. Here $R_j^2$ is the $R^2$ from r... | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[8].prose | For predictor $j$, regress $x_j$ on all the other predictors and call that fit's $R^2$ $R_j^2$. Then $$\mat... | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[8].widget.options[0].text | 10 | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[8].widget.options[1].text | 1.11 | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[8].widget.options[1].why | You computed $1/R_j^2$. The VIF is $1/(1 - R_j^2)$. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[8].widget.options[2].text | 3.16 | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[8].widget.options[2].why | That is $\sqrt{10}$, the factor on the standard error, not the variance. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[8].widget.options[3].text | 0.90 | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[8].widget.options[3].why | That is $R_j^2$ itself. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[8].hints[0].text | Use $1/(1 - R_j^2)$. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[8].hints[1].text | $1 - 0.90 = 0.10$. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[8].hints[2].text | $1/0.10 = 10$. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[8].feedback.correct | $1/(1 - 0.90) = 10$. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[8].feedback.generic | Not quite right. Compute $1/(1 - R_j^2)$. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[8].explain.text | $\mathrm{VIF}_3 = 1/0.10 = 10$. So the standard error of $\hat\beta_3$ is $\sqrt{10} = 3.16$ times what it ... | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[9].prose | Back to mom6 and mom12, with correlation 0.95 and VIF 10.3. You want a model you can trade and explain. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[9].canvas | canvas (table) | correct | data refitted where a figure is printed from it (script B) |
| l10-collinearity | screens[9].widget.options[0].text | Keep one signal and drop the other | correct | source S-l10 |
| l10-collinearity | screens[9].widget.options[1].text | Combine them into one signal, such as their average | correct | source S-l10 |
| l10-collinearity | screens[9].widget.options[2].text | Replace them with their first principal component | correct | source S-l10 |
| l10-collinearity | screens[9].widget.options[3].text | Keep both, but report only the combined effect | correct | source S-l10 |
| l10-collinearity | screens[9].widget.options[4].text | Keep the one with the larger $t$ in the joint fit and call the other useless | correct | source S-l10 |
| l10-collinearity | screens[9].widget.options[4].why | You judged by the joint $t$. Alone, mom12 has $t = 3.68$; it is not useless, just redundant. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[9].widget.options[5].text | Add a third momentum signal to break the tie | correct | source S-l10 |
| l10-collinearity | screens[9].widget.options[5].why | You added more of the same. A third correlated signal raises every VIF further. | correct | source S-l10 |
| l10-collinearity | screens[9].hints[0].text | A remedy either removes the overlap or stops asking the data to split it. | correct | source S-l10 |
| l10-collinearity | screens[9].hints[1].text | Principal components come from the eigenvectors of the correlation matrix; the first is the $(1, 1)$ direct... | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[9].hints[2].text | Four are sound: drop one, average them, use the first principal component, or report only the sum. | correct | source S-l10 |
| l10-collinearity | screens[9].feedback.correct | All four sound remedies either remove the overlap or stop asking for the split. | correct | source S-l10 |
| l10-collinearity | screens[9].feedback.generic | Not quite right. Ask of each option: does it remove the overlap, or still ask the data to split the credit? | correct | source S-l10 |
| l10-collinearity | screens[9].feedback.byKey.t | You judged by $t$ inside the collinear fit. That $t$ is shrunk by the overlap, not by weakness. | correct | source S-l10 |
| l10-collinearity | screens[9].feedback.byKey.more | You added another correlated signal. That makes $\mathbf{X}^T\mathbf{X}$ closer to singular, not further. | correct | source S-l10 |
| l10-collinearity | screens[9].explain.text | Dropping one or averaging both gives $t$ near 4 and almost the same $R^2$. The first principal component is... | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[9].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l10-collinearity | screens[10].prose | Before a backtest, a quant screens ten stocks' signals for overlap: 6-month momentum, 12-month momentum and... | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[10].canvas | canvas (table) | correct | data refitted where a figure is printed from it (script B) |
| l10-collinearity | screens[10].widget.tests | code widget: 5 hidden tests, model solution, starter | correct | solution passes, starter fails, each mutant first fails the test whose line names it (script D) |
| l10-collinearity | screens[10].widget.how | Check runs 5 hidden tests. Each list of VIFs is rounded to 4 places and compared with `math.isclose`; the e... | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[10].hints[0].text | The residual is the target minus its fitted values, `A @ coef`. | correct | source S-l10 |
| l10-collinearity | screens[10].hints[1].text | $R_j^2 = 1 - \mathrm{SSE}/\mathrm{SST}$, with `resid @ resid` and `dev @ dev`. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[10].hints[2].text | `resid = target - A @ coef`, `r2 = 1 - (resid @ resid) / (dev @ dev)`, `out.append(1 / (1 - r2))`. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[10].feedback.correct | For the ten stocks the VIFs are about 34.9, 36.4 and 1.40. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[10].feedback.generic | Some tests failed. Two uncorrelated columns, such as `[1, -1, 1, -1]` and `[1, 1, -1, -1]`, must give `[1.0... | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[10].feedback.byKey.test-1 | For the ten stocks the answer is about `[34.9197, 36.3583, 1.3979]`. Check that the residual uses `A @ coef... | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[10].feedback.byKey.error | Your code did not load, so no test ran. Check for a missing bracket, colon or indent, or a failing line out... | correct | source S-l10 |
| l10-collinearity | screens[10].explain.text | Running `vifs([mom6, mom12, size])` gives about 34.9 and 36.4 for the momentum pair and 1.40 for size. Mark... | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | screens[10].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l10-collinearity | summary.ideas[0] | When predictors move together, the data pin down their combined effect but not the split, so single coeffic... | correct | source S-l10 |
| l10-collinearity | summary.ideas[1] | $\mathrm{VIF}_j = 1/(1 - R_j^2)$ measures the damage; correlations and the condition number of the correlat... | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | summary.ideas[2] | Remedies: drop one, combine them, use principal components, or report only the sum. An exact copy makes $\m... | correct | source S-l10 |
| l10-collinearity | summary.formula.tex | \mathrm{VIF}_j = \dfrac{1}{1 - R_j^2}, \qquad \mathrm{SE}(\hat\beta_j) \propto \sqrt{\mathrm{VIF}_j} | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | summary.formula.note | With two predictors $R_j^2 = r^2$; a VIF above 10 is the usual alarm. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | summary.trap | A small $t$ on a collinear predictor does not mean it is useless. A sign that flips is not a real effect ei... | correct | source S-l10 |
| l10-collinearity | quiz[0].prose | Two predictors have correlation 0.8. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | quiz[0].widget.answer | key 1.667 | correct | recomputed from the printed inputs (script A, B) |
| l10-collinearity | quiz[0].widget.accept | 1.667: $1/\sqrt{1 - 0.64} = 1/0.6$. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | quiz[0].widget.wrong[0].value | slip value 2.778 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l10-collinearity | quiz[0].widget.wrong[1].value | slip value 5.0 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l10-collinearity | quiz[0].feedback.correct | $1/\sqrt{0.36} = 1/0.6 = 1.667$. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | quiz[0].feedback.generic | Not quite right. The standard error factor is $\sqrt{\mathrm{VIF}} = 1/\sqrt{1 - r^2}$. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | quiz[0].feedback.byKey.vif | That is the VIF, the factor on the variance. Take its square root. | correct | source S-l10 |
| l10-collinearity | quiz[0].feedback.byKey.no-sq | You used $1/(1 - r)$. Square the correlation first. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | quiz[0].explain.text | $\mathrm{VIF} = 1/(1 - 0.64) = 2.78$, so the standard error grows by $\sqrt{2.78} = 1.67$. Correlation 0.8 ... | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | quiz[1].prose | A model of stock returns includes both size (log market cap) and market cap in £bn. Each slope has $\|t\| <... | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | quiz[1].widget.options[0].text | The two predictors carry the same information; together they matter | correct | source S-l10 |
| l10-collinearity | quiz[1].widget.options[1].text | Size has no effect on returns | correct | source S-l10 |
| l10-collinearity | quiz[1].widget.options[1].why | You read each small $t$ alone. The $F$ test says the pair matters. | correct | source S-l10 |
| l10-collinearity | quiz[1].widget.options[2].text | The $R^2$ is unreliable because of collinearity | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | quiz[1].widget.options[2].why | Collinearity leaves $R^2$ and the fitted values unchanged; only the split is unstable. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | quiz[1].widget.options[3].text | Both coefficients are biased | correct | source S-l10 |
| l10-collinearity | quiz[1].widget.options[3].why | Collinearity makes the estimates noisy, not biased: their average over samples is still right. | correct | source S-l10 |
| l10-collinearity | quiz[1].feedback.correct | Same information twice: keep one of them. | correct | source S-l10 |
| l10-collinearity | quiz[1].feedback.generic | Not quite right. Read the joint test and the VIFs together. | correct | source S-l10 |
| l10-collinearity | quiz[1].explain.text | Each size measure is a function of the other, and here they correlate at about 0.94: VIFs near 9. The $F$ t... | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | quiz[2].prose | A dataset has columns for a stock's return in % and the same return as a decimal. Both go into one regressi... | correct | source S-l10 |
| l10-collinearity | quiz[2].widget.options[0].text | It is singular: one column is 100 times the other | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | quiz[2].widget.options[1].text | It is invertible, with large standard errors | correct | source S-l10 |
| l10-collinearity | quiz[2].widget.options[1].why | That is near collinearity. An exact multiple makes the determinant exactly 0. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | quiz[2].widget.options[2].text | Nothing: the units differ, so the columns differ | correct | source S-l10 |
| l10-collinearity | quiz[2].widget.options[2].why | Different units are just a rescaling. The columns are still exact multiples. | correct | source S-l10 |
| l10-collinearity | quiz[2].widget.options[3].text | It is singular only if there is no intercept | correct | source S-l10 |
| l10-collinearity | quiz[2].widget.options[3].why | The problem is between the two return columns, with or without the ones. | correct | source S-l10 |
| l10-collinearity | quiz[2].feedback.correct | Exact multiples make the columns dependent and $\mathbf{X}^T\mathbf{X}$ singular. | correct | source S-l10 |
| l10-collinearity | quiz[2].feedback.generic | Not quite right. Compare the two return columns. | correct | source S-l10 |
| l10-collinearity | quiz[2].explain.text | The % column is 100 times the decimal column, so $\mathbf{X}$ has dependent columns and $\det(\mathbf{X}^T\... | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | quiz[3].prose | Two standardised signals have correlation 0.9. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | quiz[3].widget.answer | key 19 | correct | recomputed from the printed inputs (script A, B) |
| l10-collinearity | quiz[3].widget.accept | 19: $1.9/0.1$. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | quiz[3].widget.wrong[0].value | slip value 5.263 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l10-collinearity | quiz[3].widget.wrong[1].value | slip value 0.0526 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l10-collinearity | quiz[3].feedback.correct | $(1 + 0.9)/(1 - 0.9) = 19$. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | quiz[3].feedback.generic | Not quite right. The eigenvalues are $1 + r$ and $1 - r$. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | quiz[3].feedback.byKey.vif | That is the VIF, $1/(1 - r^2)$. The condition number divides the eigenvalues. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l10-collinearity | quiz[3].feedback.byKey.inv | You put the small eigenvalue on top. | correct | source S-l10 |
| l10-collinearity | quiz[3].explain.text | The eigenvalues are 1.9 and 0.1, so the condition number is 19. It grows without bound as $r \to 1$. | correct | figures re-run at printed precision (script A, B); source S-l10 |
| l11-assumptions-fail | objectives[0] | Check residuals for changing variance and autocorrelation, and use robust errors. | correct | source S-l11 |
| l11-assumptions-fail | screens[0].prose | A broker fits execution cost against order size for twelve orders. The line is the least squares fit, $\hat... | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[0].canvas | canvas (scatter) | correct | data refitted where a figure is printed from it (script B) |
| l11-assumptions-fail | screens[0].widget.answer[0] | p8 | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[0].widget.answer[1] | p10 | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[0].widget.answer[2] | p11 | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[0].hints[0].text | Look at the length of each residual stick, up or down. | correct | source S-l11 |
| l11-assumptions-fail | screens[0].hints[1].text | The long sticks are all on one side of the chart. | correct | source S-l11 |
| l11-assumptions-fail | screens[0].hints[2].text | The orders of £9m, £11m and £12m miss by 1.44, 0.72 and 1.10. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[0].feedback.correct | The three biggest misses are all large orders. | correct | source S-l11 |
| l11-assumptions-fail | screens[0].feedback.generic | Not quite right. Compare the residual sticks, ignoring their sign. | correct | source S-l11 |
| l11-assumptions-fail | screens[0].feedback.byKey.p0 | That £1m order sits almost on the line. Look further right. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[0].feedback.byKey.p4 | The £5m order misses by only 0.14. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[0].feedback.byKey.p5 | The £6m order misses by 0.39; three large orders miss by more. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[0].feedback.byKey.p9 | The £10m order misses by 0.44. The £11m order misses by 0.72. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[0].explain.text | Small orders hug the line; large ones scatter widely. The spread of the residuals grows with $x$, a funnel.... | correct | source S-l11 |
| l11-assumptions-fail | screens[0].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l11-assumptions-fail | screens[1].prose | These are the residuals of a daily regression over 41 days. Each dot plots one day's residual against the d... | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[1].canvas | canvas (scatter) | correct | data refitted where a figure is printed from it (script B) |
| l11-assumptions-fail | screens[1].widget.answer | key 0.72 | correct | recomputed from the printed inputs (script A, B) |
| l11-assumptions-fail | screens[1].widget.accept | Anything from 0.60 to 0.84. The least squares slope is 0.72. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[1].widget.wrong[0].value | slip value 0.0 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l11-assumptions-fail | screens[1].widget.wrong[1].value | slip value -0.7 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l11-assumptions-fail | screens[1].hints[0].text | Slide the slope until the line runs through the middle of the cloud. | correct | source S-l11 |
| l11-assumptions-fail | screens[1].hints[1].text | Most dots sit in the bottom-left and top-right corners. | correct | source S-l11 |
| l11-assumptions-fail | screens[1].hints[2].text | The cloud rises about 0.7 for each 1 along the axis. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[1].feedback.correct | About 0.72: a large residual today predicts a large one tomorrow. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[1].feedback.generic | Not quite right. Tilt the line until it splits the cloud evenly. | correct | source S-l11 |
| l11-assumptions-fail | screens[1].feedback.byKey.flat | A flat line would mean no echo. The dots cluster in the bottom-left and top-right, so the slope is positive. | correct | source S-l11 |
| l11-assumptions-fail | screens[1].feedback.byKey.neg | A negative slope would mean residuals flip sign each day. Here they keep their sign. | correct | source S-l11 |
| l11-assumptions-fail | screens[1].explain.text | The least squares slope is 0.72: residuals persist from day to day. That is **autocorrelation**, and it bre... | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[1].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l11-assumptions-fail | screens[2].prose | We simulated 10,000 samples of 100 days with true slope 1.2 and $x \sim N(0, 1)$. The noise sd was $0.5(0.5... | correct | simulated at seed 11 and two fresh seeds: mean slope 1.200, spread 0.109, usual 0.071, HC1 0.105, coverage 0.80 and 0.94 (script part C); theory sd sqrt(E[x^2 sigma^2(x)]/n) = 0.110 |
| l11-assumptions-fail | screens[2].canvas | canvas (bars): Usual 95% intervals covered the truth 80% of the time; robust ones 94%. | correct | data refitted where a figure is printed from it (script B) |
| l11-assumptions-fail | screens[2].widget.options[0].text | The usual standard error: it is far too small | correct | source S-l11 |
| l11-assumptions-fail | screens[2].widget.options[1].text | The slope: it is biased | correct | source S-l11 |
| l11-assumptions-fail | screens[2].widget.options[1].why | You blamed the coefficient. Its average over 10,000 fits is 1.200, the true value. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[2].widget.options[2].text | Both the slope and its standard error | correct | source S-l11 |
| l11-assumptions-fail | screens[2].widget.options[2].why | The slope averages 1.200, so it is fine. Only the spread is misjudged. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[2].widget.options[3].text | Nothing: the intervals are only a little off | correct | source S-l11 |
| l11-assumptions-fail | screens[2].widget.options[3].why | Missing 20% of the time instead of 5% is four times the promised error rate. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[2].hints[0].text | Compare the average slope with the true 1.2. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[2].hints[1].text | Then compare the usual SE with the actual spread of the slopes. | correct | source S-l11 |
| l11-assumptions-fail | screens[2].hints[2].text | The slope is right on average, but the usual SE is 0.071 against an actual spread of 0.109. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[2].feedback.correct | Unbiased slope, wrong standard error. | correct | source S-l11 |
| l11-assumptions-fail | screens[2].feedback.generic | Not quite right. Check the average slope, then the bars. | correct | source S-l11 |
| l11-assumptions-fail | screens[2].feedback.byKey.bias | You blamed the coefficient. A funnel leaves $\hat\beta$ unbiased; it misjudges its spread. | correct | source S-l11 |
| l11-assumptions-fail | screens[2].explain.text | Changing variance is **heteroscedasticity**. The slope stays unbiased, but the usual SE assumes one varianc... | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[2].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l11-assumptions-fail | screens[3].prose | The Durbin-Watson statistic compares day-to-day changes in the residuals with their size: $$d = \frac{\sum_... | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[3].canvas | canvas (series) | correct | data refitted where a figure is printed from it (script B) |
| l11-assumptions-fail | screens[3].widget.answer | key 0.353 | correct | recomputed from the printed inputs (script A, B) |
| l11-assumptions-fail | screens[3].widget.accept | 0.353 ± 0.005: $0.55 / 1.56$. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[3].widget.wrong[0].value | slip value 2.836 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l11-assumptions-fail | screens[3].widget.wrong[1].value | slip value 2.0 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l11-assumptions-fail | screens[3].hints[0].text | You need the sum of the squared residuals for the bottom. | correct | source S-l11 |
| l11-assumptions-fail | screens[3].hints[1].text | $0.25 + 0.49 + 0.16 + 0.01 + 0.09 + 0.36 + 0.16 + 0.04$. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[3].hints[2].text | The bottom is 1.56, so $d = 0.55/1.56$. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[3].feedback.correct | $d = 0.55/1.56 = 0.353$: strong positive autocorrelation. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[3].feedback.generic | Not quite right. Divide 0.55 by the sum of the squared residuals, 1.56. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[3].feedback.byKey.inv | You divided the wrong way up. The changes go on top. | correct | source S-l11 |
| l11-assumptions-fail | screens[3].feedback.byKey.two | 2 is what independent residuals would give. Compute it from these numbers. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[3].explain.text | $d = 0.353$, so $\hat\rho \approx 1 - d/2 = 0.82$. The residuals drift slowly: positive for four days, then... | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[3].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l11-assumptions-fail | screens[4].prose | A slow signal `sig` predicts a return series `ret` over 120 days. The residuals are drawn below ($d = 0.38$... | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[4].canvas | canvas (series) | correct | data refitted where a figure is printed from it (script B) |
| l11-assumptions-fail | screens[4].widget.tests | code widget: 4 hidden tests, model solution, starter, 2 mutants | correct | solution passes, starter fails, each mutant first fails the test whose line names it (script D) |
| l11-assumptions-fail | screens[4].widget.how | Check runs 4 hidden tests on the lists `sig`, `ret`, `mkt` and `stk`, which are already defined. Each resul... | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[4].hints[0].text | Each robust version is the same `sm.OLS(y, X)` with a different `fit`. | correct | source S-l11 |
| l11-assumptions-fail | screens[4].hints[1].text | `fit(cov_type="HC1")` gives the White standard errors. The long runs of one sign are what HAC allows for. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[4].hints[2].text | `hac = sm.OLS(y, X).fit(cov_type="HAC", cov_kwds={"maxlags": 5})`. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[4].feedback.correct | For `sig` the slope's SE is 0.1115 usual, 0.1047 HC1 and 0.1648 HAC. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[4].feedback.generic | Some tests failed. For `sig` and `ret` the answer is `[0.1115, 0.1047, 0.1648]`. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[4].feedback.byKey.test-1 | For `sig` and `ret` the answer is `[0.1115, 0.1047, 0.1648]`. Check the `cov_type` names and `maxlags`. `co... | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[4].feedback.byKey.error | Your code did not load, so no test ran. Check for a missing bracket, colon or indent, or a failing line out... | correct | source S-l11 |
| l11-assumptions-fail | screens[4].explain.text | For the slow signal, HAC raises the SE from 0.1115 to 0.1648, so $t$ falls from 2.13 to 1.44. For the beta ... | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[5].prose | A fund's monthly return is regressed on the market's, over 60 months. Each month's return covers its own da... | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[5].canvas | canvas (series) | correct | data refitted where a figure is printed from it (script B) |
| l11-assumptions-fail | screens[5].widget.options[0].text | No: with no overlap and $d$ near 2 there is no autocorrelation to correct | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[5].widget.options[1].text | Yes: time series always need HAC errors | correct | source S-l11 |
| l11-assumptions-fail | screens[5].widget.options[1].why | You applied HAC by reflex. With separate months and $d$ near 2 it only adds noise to the SE. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[5].widget.options[2].text | Yes: monthly data are autocorrelated by construction | correct | source S-l11 |
| l11-assumptions-fail | screens[5].widget.options[2].why | That is true of overlapping windows. Separate months share no days. | correct | source S-l11 |
| l11-assumptions-fail | screens[5].widget.options[3].text | No, but switch to log returns first | correct | source S-l11 |
| l11-assumptions-fail | screens[5].widget.options[3].why | Log returns would not change the autocorrelation. Nothing here needs fixing. | correct | source S-l11 |
| l11-assumptions-fail | screens[5].hints[0].text | What makes residuals echo each other? | correct | source S-l11 |
| l11-assumptions-fail | screens[5].hints[1].text | Overlapping windows share days; separate months do not. The residuals switch sign often. | correct | source S-l11 |
| l11-assumptions-fail | screens[5].hints[2].text | $d = 1.81$ is close to 2, and no two months share a day. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[5].feedback.correct | Nothing to correct: the usual or HC errors are fine here. | correct | source S-l11 |
| l11-assumptions-fail | screens[5].feedback.generic | Not quite right. Ask what could link one month's residual to the next. | correct | source S-l11 |
| l11-assumptions-fail | screens[5].feedback.byKey.always | You applied HAC by reflex. It is a fix for autocorrelation, and these residuals show none. | correct | source S-l11 |
| l11-assumptions-fail | screens[5].feedback.byKey.monthly | You treated separate months like overlapping windows. Only shared days build in autocorrelation. | correct | source S-l11 |
| l11-assumptions-fail | screens[5].explain.text | Non-overlapping returns share no days, and efficient prices make them close to independent. $d = 1.81$ agre... | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[6].prose | A trader regresses a stock's daily implied volatility level on an index's implied volatility level, over 25... | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[6].canvas | canvas (console) | correct | data refitted where a figure is printed from it (script B) |
| l11-assumptions-fail | screens[6].widget.options[0].text | Little: $d = 0.09$ says the residuals are highly persistent, so the SE is far too small | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[6].widget.options[1].text | Fully: 250 observations is plenty | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[6].widget.options[1].why | You counted 250 days as 250 independent pieces of news. With $d = 0.09$ each day mostly repeats the last. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[6].widget.options[1].canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l11-assumptions-fail | screens[6].widget.options[2].text | Little, because $R^2$ is only 0.080 | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[6].widget.options[2].why | A low $R^2$ does not invalidate a $p$-value. The problem is the Durbin-Watson line. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[6].widget.options[3].text | Little, because the coefficient is biased | correct | source S-l11 |
| l11-assumptions-fail | screens[6].widget.options[3].why | Autocorrelation leaves $\hat\beta$ unbiased here. It is the standard error that is wrong. | correct | source S-l11 |
| l11-assumptions-fail | screens[6].hints[0].text | One line of the summary checks the independence assumption. | correct | source S-l11 |
| l11-assumptions-fail | screens[6].hints[1].text | Durbin-Watson near 2 is fine; near 0 is trouble. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[6].hints[2].text | With HAC errors over 10 lags the SE rises to 0.116, so $t = 1.70$ and $p = 0.09$. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[6].feedback.correct | With HAC errors the SE is 0.116, $t = 1.70$ and $p = 0.09$. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[6].feedback.generic | Not quite right. Find the line that checks for autocorrelation. | correct | source S-l11 |
| l11-assumptions-fail | screens[6].feedback.byKey.lots | You trusted a $p$-value from autocorrelated daily data. Levels like implied volatility drift, so days are f... | correct | source S-l11 |
| l11-assumptions-fail | screens[6].feedback.byKey.coef | Autocorrelation misleads the standard error, not the coefficient. | correct | source S-l11 |
| l11-assumptions-fail | screens[6].explain.text | Implied volatility levels drift slowly, so the residuals do too: $d = 0.092$. The usual SE of 0.042 assumes... | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[6].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l11-assumptions-fail | screens[7].prose | Least squares assumes: 1. a linear model with errors averaging zero at every value of the predictors 2. no ... | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[7].widget.options[0].text | Very little: with $n = 2{,}000$ the $t$ and $F$ $p$-values are close to right | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[7].widget.options[1].text | The $t$-statistics: they need normal errors | correct | source S-l11 |
| l11-assumptions-fail | screens[7].widget.options[1].why | You applied the small-sample rule to a large sample. With 2,000 days the $t$ statistic is close to normal a... | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[7].widget.options[2].text | The coefficients: fat tails bias them | correct | source S-l11 |
| l11-assumptions-fail | screens[7].widget.options[2].why | Unbiasedness needs only assumptions 1 and 2. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[7].widget.options[3].text | The standard errors: switch to HC1 | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[7].widget.options[3].why | HC errors fix changing variance. These residuals have constant variance. | correct | source S-l11 |
| l11-assumptions-fail | screens[7].hints[0].text | Which assumption fails here? | correct | source S-l11 |
| l11-assumptions-fail | screens[7].hints[1].text | Only number 5, normality. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[7].hints[2].text | Normality matters only for exact tests in small samples. Here $n = 2{,}000$. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[7].feedback.correct | Only normality fails, and with 2,000 days it hardly matters. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[7].feedback.generic | Not quite right. Find which assumption fails, then what it is needed for. | correct | source S-l11 |
| l11-assumptions-fail | screens[7].explain.text | Only assumption 5 fails. By the central limit theorem, $\hat\beta$ is close to normal with $n = 2{,}000$ ev... | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[8].prose | Where does $\sigma^2(\mathbf{X}^T\mathbf{X})^{-1}$ come from, and what replaces it under a funnel? Put the ... | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[8].widget.lines[0].text | $\hat{\boldsymbol\beta} = \boldsymbol\beta + (\mathbf{X}^T\mathbf{X})^{-1}\mathbf{X}^T\boldsymbol\varepsilo... | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[8].widget.lines[1].text | $\operatorname{Var}(\hat{\boldsymbol\beta}) = (\mathbf{X}^T\mathbf{X})^{-1}\mathbf{X}^T\,\operatorname{Var}... | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[8].widget.lines[2].text | If $\operatorname{Var}(\boldsymbol\varepsilon) = \sigma^2\mathbf{I}$, the middle cancels one $(\mathbf{X}^T... | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[8].widget.lines[3].text | With a funnel, $\operatorname{Var}(\boldsymbol\varepsilon)$ is diagonal with unequal entries; White estimat... | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[8].widget.answer[0] | sub | correct | source S-l11 |
| l11-assumptions-fail | screens[8].widget.answer[1] | var | correct | source S-l11 |
| l11-assumptions-fail | screens[8].widget.answer[2] | usual | correct | source S-l11 |
| l11-assumptions-fail | screens[8].widget.answer[3] | white | correct | source S-l11 |
| l11-assumptions-fail | screens[8].hints[0].text | Start by writing $\hat{\boldsymbol\beta}$ in terms of the errors. | correct | source S-l11 |
| l11-assumptions-fail | screens[8].hints[1].text | The variance of a matrix times $\boldsymbol\varepsilon$ comes next. | correct | source S-l11 |
| l11-assumptions-fail | screens[8].hints[2].text | Substitute, take the variance, then the special case, then White's replacement. | correct | source S-l11 |
| l11-assumptions-fail | screens[8].feedback.correct | The sandwich: bread $(\mathbf{X}^T\mathbf{X})^{-1}$ on both sides, with the error variance as the filling. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[8].feedback.generic | Not quite right. Write $\hat{\boldsymbol\beta}$ in terms of $\boldsymbol\varepsilon$ first. | correct | source S-l11 |
| l11-assumptions-fail | screens[8].feedback.byKey.usual | The special case needs the general variance formula first. | correct | source S-l11 |
| l11-assumptions-fail | screens[8].feedback.byKey.white | White's estimate replaces the general middle term, so it comes last. | correct | source S-l11 |
| l11-assumptions-fail | screens[8].explain.text | Line 1 also shows unbiasedness: if the errors average zero given $\mathbf{X}$, so does $(\mathbf{X}^T\mathb... | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[9].prose | A backtest regresses each day's next-20-day return on its past-20-day return, over 1,000 days. Neighbouring... | correct | simulated on two fresh seeds: naive t sd 3.6 to 3.7, rejects 0.58 to 0.60, HAC(40) rejects 0.12 to 0.13 (script part C); theory sqrt(1 + 2 sum (1 - j/20)^2) = 3.65 |
| l11-assumptions-fail | screens[9].canvas | canvas (bars): No true effect in any simulation | correct | data refitted where a figure is printed from it (script B) |
| l11-assumptions-fail | screens[9].widget.answer | key 1.1 | correct | recomputed from the printed inputs (script A, B) |
| l11-assumptions-fail | screens[9].widget.accept | About 1.1: $4.0 / 3.63$. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[9].widget.wrong[0].value | slip value 4.0 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l11-assumptions-fail | screens[9].widget.wrong[1].value | slip value 0.894 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l11-assumptions-fail | screens[9].widget.wrong[2].value | slip value 14.5 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l11-assumptions-fail | screens[9].hints[0].text | The naive $t$ is spread 3.63 times too widely. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[9].hints[1].text | Divide by that factor to put it back on the usual scale. | correct | source S-l11 |
| l11-assumptions-fail | screens[9].hints[2].text | $4.0 / 3.63 = 1.10$. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[9].feedback.correct | About 1.1: no evidence of an effect. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[9].feedback.generic | Not quite right. Shrink the naive $t$ by the factor 3.63. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[9].feedback.byKey.same | You trusted the naive $t$. Under no effect it beats 1.96 in 60% of backtests. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[9].feedback.byKey.sqrt20 | You divided by $\sqrt{20} = 4.47$. The simulated factor here is 3.63. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[9].feedback.byKey.times | You multiplied. The naive $t$ is too large, so divide. | correct | source S-l11 |
| l11-assumptions-fail | screens[9].explain.text | $4.0 / 3.63 \approx 1.1$. With no true effect, the naive $t$ clears 1.96 in 60% of backtests. HAC errors wi... | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | screens[9].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l11-assumptions-fail | summary.ideas[0] | A funnel (changing variance) or autocorrelation leaves $\hat{\boldsymbol\beta}$ unbiased but makes the usua... | correct | source S-l11 |
| l11-assumptions-fail | summary.ideas[1] | Check with a residual plot and the Durbin-Watson $d$ (near 2 is fine, near 0 is trouble); fix the errors wi... | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | summary.ideas[2] | Robust errors do not fix a wrong model, and non-overlapping returns with $d$ near 2 need no HAC correction. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | summary.formula.tex | \widehat{\operatorname{Var}}(\hat{\boldsymbol\beta}) = (\mathbf{X}^T\mathbf{X})^{-1}\Big(\textstyle\sum_i e... | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | summary.formula.note | With constant variance it estimates the same matrix as $s^2(\mathbf{X}^T\mathbf{X})^{-1}$. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | summary.trap | A $p$-value of 0.000 from daily levels or overlapping returns can be pure autocorrelation. Check $d$ and us... | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | quiz[0].prose | The residuals of a straight-line fit form a U: positive at both ends, negative in the middle. A colleague s... | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | quiz[0].widget.options[0].text | No: robust errors fix the standard errors, not a wrong model | correct | source S-l11 |
| l11-assumptions-fail | quiz[0].widget.options[1].text | Yes: HC1 handles any pattern in the residuals | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | quiz[0].widget.options[1].why | You treated robust errors as a cure-all. A U shape means the line is the wrong shape, so $\hat\beta$ itself... | correct | source S-l11 |
| l11-assumptions-fail | quiz[0].widget.options[2].text | No, but HAC errors would | correct | source S-l11 |
| l11-assumptions-fail | quiz[0].widget.options[2].why | HAC errors also leave the model unchanged. A curve needs a curved model, such as an $x^2$ term. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | quiz[0].widget.options[3].text | Only if $y$ is logged first | correct | source S-l11 |
| l11-assumptions-fail | quiz[0].widget.options[3].why | Logging $y$ changes the question being asked. Fit the shape the data show. | correct | source S-l11 |
| l11-assumptions-fail | quiz[0].feedback.correct | A U in the residuals means the model is wrong; no standard error fixes that. | correct | source S-l11 |
| l11-assumptions-fail | quiz[0].feedback.generic | Not quite right. Ask what a U-shaped residual plot says about the line. | correct | source S-l11 |
| l11-assumptions-fail | quiz[0].explain.text | Robust errors correct the spread of a correctly specified $\hat\beta$. A U-shaped residual plot says the me... | correct | source S-l11 |
| l11-assumptions-fail | quiz[1].prose | A regression's residuals give $\sum(e_t - e_{t-1})^2 = 2.2$ and $\sum e_t^2 = 2.0$. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | quiz[1].widget.answer | key 1.1 | correct | recomputed from the printed inputs (script A, B) |
| l11-assumptions-fail | quiz[1].widget.accept | 1.1: $2.2 / 2.0$. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | quiz[1].widget.wrong[0].value | slip value 0.909 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l11-assumptions-fail | quiz[1].feedback.correct | $d = 1.1$, so $\hat\rho \approx 0.45$: moderate positive autocorrelation. | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | quiz[1].feedback.generic | Not quite right. Divide the sum of squared changes by the sum of squared residuals. | correct | source S-l11 |
| l11-assumptions-fail | quiz[1].feedback.byKey.inv | You divided the wrong way up. The changes go on top. | correct | source S-l11 |
| l11-assumptions-fail | quiz[1].explain.text | $d = 2.2/2.0 = 1.1$. Using $d \approx 2(1 - \hat\rho)$ gives $\hat\rho \approx 0.45$. If the predictor is p... | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | quiz[2].prose | To remove the funnel in the execution cost data, a colleague regresses $\ln(\text{cost})$ on order size ins... | correct | source S-l11 |
| l11-assumptions-fail | quiz[2].widget.options[0].text | The slope now answers a different question: the % change in cost per £m | correct | source S-l11 |
| l11-assumptions-fail | quiz[2].widget.options[1].text | Nothing: logging only fixes the variance | correct | source S-l11 |
| l11-assumptions-fail | quiz[2].widget.options[1].why | You treated the log as a variance fix alone. It also changes what the slope means and what the model predicts. | correct | source S-l11 |
| l11-assumptions-fail | quiz[2].widget.options[2].text | The slope was biased before, and the log removes the bias | correct | source S-l11 |
| l11-assumptions-fail | quiz[2].widget.options[2].why | The funnel never biased the slope. It only misjudged its standard error. | correct | source S-l11 |
| l11-assumptions-fail | quiz[2].widget.options[3].text | Logs always remove a funnel | correct | source S-l11 |
| l11-assumptions-fail | quiz[2].widget.options[3].why | Only when the spread grows in proportion to the level. Otherwise a new pattern appears. | correct | source S-l11 |
| l11-assumptions-fail | quiz[2].feedback.correct | Logging changes the model, not just its errors. | correct | source S-l11 |
| l11-assumptions-fail | quiz[2].feedback.generic | Not quite right. Think about what the new slope measures. | correct | source S-l11 |
| l11-assumptions-fail | quiz[2].explain.text | In $\ln(\text{cost}) = a + b\,\text{size}$, $b$ is roughly the proportional change in cost per £m. That may... | correct | source S-l11 |
| l11-assumptions-fail | quiz[3].prose | A stock's beta regression on daily returns has residuals that are independent from day to day. Their size g... | correct | source S-l11 |
| l11-assumptions-fail | quiz[3].widget.options[0].text | HC1 (White) robust errors | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l11-assumptions-fail | quiz[3].widget.options[1].text | The usual ones: the residuals are independent | correct | source S-l11 |
| l11-assumptions-fail | quiz[3].widget.options[1].why | Independence is only half of it. Variance that changes with the market breaks the usual formula. | correct | source S-l11 |
| l11-assumptions-fail | quiz[3].widget.options[2].text | HAC with many lags: daily data are always autocorrelated | correct | source S-l11 |
| l11-assumptions-fail | quiz[3].widget.options[2].why | These residuals are independent. HAC would work but costs precision for no gain. | correct | source S-l11 |
| l11-assumptions-fail | quiz[3].widget.options[3].text | Drop the volatile days | correct | source S-l11 |
| l11-assumptions-fail | quiz[3].widget.options[3].why | Dropping data to fit an assumption throws away the days that matter most for beta. | correct | source S-l11 |
| l11-assumptions-fail | quiz[3].feedback.correct | Changing variance with independent days calls for HC errors. | correct | source S-l11 |
| l11-assumptions-fail | quiz[3].feedback.generic | Not quite right. Match the fix to the assumption that fails. | correct | source S-l11 |
| l11-assumptions-fail | quiz[3].explain.text | The error variance moves with the size of the market's move: heteroscedasticity. With independent days, HC1... | correct | figures re-run at printed precision (script A, B); source S-l11 |
| l12-matching-statsmodels | objectives[0] | Fit a regression in NumPy and match the statsmodels output number for number. | correct | source S-l12 |
| l12-matching-statsmodels | screens[0].prose | A stock's monthly excess return (%) is regressed on the market and a value factor, over 15 months. The resi... | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[0].canvas | canvas (console) | correct | data refitted where a figure is printed from it (script B) |
| l12-matching-statsmodels | screens[0].widget.answer | key 12 | correct | recomputed from the printed inputs (script A, B) |
| l12-matching-statsmodels | screens[0].widget.accept | 12: $51.467 / 4.2889 = 12.0$. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[0].widget.wrong[0].value | slip value 15 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l12-matching-statsmodels | screens[0].widget.wrong[1].value | slip value 14 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l12-matching-statsmodels | screens[0].hints[0].text | Divide SSE by the reported scale. | correct | source S-l12 |
| l12-matching-statsmodels | screens[0].hints[1].text | The summary has a line with the same number. | correct | source S-l12 |
| l12-matching-statsmodels | screens[0].hints[2].text | $51.467 / 4.2889 = 12$, the Df Residuals line. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[0].feedback.correct | 12: the 15 months minus the 3 coefficients fitted. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[0].feedback.generic | Not quite right. Divide 51.467 by 4.2889. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[0].feedback.byKey.n | 15 is the number of months. Dividing by 15 would give 3.431, not 4.2889. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[0].feedback.byKey.n1 | 14 is $n - 1$. Dividing by 14 would give 3.676. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[0].explain.text | $51.467/4.2889 = 12 = n - k - 1$: 15 months, less 2 slopes and an intercept. Each fitted coefficient uses u... | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[0].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l12-matching-statsmodels | screens[1].prose | statsmodels prints two degrees of freedom. **Df Model** is $k$, the number of predictors. **Df Residuals** ... | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[1].canvas | canvas (console) | correct | data refitted where a figure is printed from it (script B) |
| l12-matching-statsmodels | screens[1].widget.columns[0] | Regression | correct | source S-l12 |
| l12-matching-statsmodels | screens[1].widget.columns[1] | $n$ | correct | source S-l12 |
| l12-matching-statsmodels | screens[1].widget.columns[2] | $k$ | correct | source S-l12 |
| l12-matching-statsmodels | screens[1].widget.columns[3] | Df Model | correct | source S-l12 |
| l12-matching-statsmodels | screens[1].widget.columns[4] | Df Residuals | correct | source S-l12 |
| l12-matching-statsmodels | screens[1].widget.rows[0][0] | Ours | correct | source S-l12 |
| l12-matching-statsmodels | screens[1].widget.rows[0][1] | 15 | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[1].widget.rows[0][2] | 2 | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[1].widget.rows[0][3].answer | key 2 | correct | recomputed from the printed inputs (script A, B) |
| l12-matching-statsmodels | screens[1].widget.rows[0][4].answer | key 12 | correct | recomputed from the printed inputs (script A, B) |
| l12-matching-statsmodels | screens[1].widget.rows[1][0] | Three factors, 5 years | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[1].widget.rows[1][1] | 60 | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[1].widget.rows[1][2] | 3 | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[1].widget.rows[1][3].answer | key 3 | correct | recomputed from the printed inputs (script A, B) |
| l12-matching-statsmodels | screens[1].widget.rows[1][4].answer | key 56 | correct | recomputed from the printed inputs (script A, B) |
| l12-matching-statsmodels | screens[1].widget.rows[2][0] | Beta, one year daily | correct | source S-l12 |
| l12-matching-statsmodels | screens[1].widget.rows[2][1] | 250 | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[1].widget.rows[2][2] | 1 | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[1].widget.rows[2][3].answer | key 1 | correct | recomputed from the printed inputs (script A, B) |
| l12-matching-statsmodels | screens[1].widget.rows[2][4].answer | key 248 | correct | recomputed from the printed inputs (script A, B) |
| l12-matching-statsmodels | screens[1].hints[0].text | Df Model is the number of predictors, not counting the constant. | correct | source S-l12 |
| l12-matching-statsmodels | screens[1].hints[1].text | Df Residuals is $n$ minus every fitted coefficient, the constant included. | correct | source S-l12 |
| l12-matching-statsmodels | screens[1].hints[2].text | For 60 months and 3 factors: $3$ and $60 - 3 - 1 = 56$. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[1].feedback.correct | Df Model is $k$; Df Residuals is $n - k - 1$; they add to $n - 1$. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[1].feedback.generic | Not quite right. Count the constant as a fitted coefficient for Df Residuals, but not for Df Model. | correct | source S-l12 |
| l12-matching-statsmodels | screens[1].explain.text | Ours: 2 and 12. Five years of three factors give 3 and 56, and a one-year beta 1 and 248. In each row the t... | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[2].prose | Start the hand-made summary. Build $\mathbf{X}$, solve the normal equations, then divide SSE by the right d... | correct | source S-l12 |
| l12-matching-statsmodels | screens[2].canvas | canvas (console) | correct | data refitted where a figure is printed from it (script B) |
| l12-matching-statsmodels | screens[2].widget.tests | code widget: 3 hidden tests, model solution, starter | correct | solution passes, starter fails, each mutant first fails the test whose line names it (script D) |
| l12-matching-statsmodels | screens[2].widget.how | Check runs 3 hidden tests. Each list is rounded to 4 places and compared with fixed values. These were comp... | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[2].hints[0].text | SSE is `resid @ resid`. | correct | source S-l12 |
| l12-matching-statsmodels | screens[2].hints[1].text | The divisor is $n - k - 1$: $n$ less one for each of the three coefficients here. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[2].hints[2].text | `s2 = (resid @ resid) / (n - k - 1)`. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[2].feedback.correct | $\hat{\boldsymbol\beta} = (0.1648, 1.0192, 0.7941)$ and $s^2 = 4.2889$, as statsmodels says. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[2].feedback.generic | Some tests failed. For our data the answer is `[0.1648, 1.0192, 0.7941, 4.2889]`. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[2].feedback.byKey.test-1 | For our data the answer is `[0.1648, 1.0192, 0.7941, 4.2889]`. If your last number is 3.4312 or 3.6762, you... | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[2].feedback.byKey.error | Your code did not load, so no test ran. Check for a missing bracket, colon or indent, or a failing line out... | correct | source S-l12 |
| l12-matching-statsmodels | screens[2].explain.text | Running it gives `[0.1648, 1.0192, 0.7941, 4.2889]`, matching `params` and `scale`. Dividing by $n = 15$ gi... | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[3].prose | The covariance matrix of the coefficients is $s^2(\mathbf{X}^T\mathbf{X})^{-1}$. Each standard error is the... | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[3].canvas | canvas (matrix) | correct | data refitted where a figure is printed from it (script B) |
| l12-matching-statsmodels | screens[3].widget.answer | key 0.3838 | correct | recomputed from the printed inputs (script A, B) |
| l12-matching-statsmodels | screens[3].widget.accept | 0.3838: $\sqrt{4.2889 \times 0.03435}$. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[3].widget.wrong[0].value | slip value 0.1473 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l12-matching-statsmodels | screens[3].widget.wrong[1].value | slip value 0.3433 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l12-matching-statsmodels | screens[3].widget.wrong[2].value | slip value 0.1853 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l12-matching-statsmodels | screens[3].hints[0].text | Use the diagonal entry in the value row. | correct | source S-l12 |
| l12-matching-statsmodels | screens[3].hints[1].text | Multiply 0.03435 by $s^2 = 4.2889$. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[3].hints[2].text | $\sqrt{4.2889 \times 0.03435} = \sqrt{0.14733} = 0.3838$. | wrong | printed arithmetic: 4.2889 x 0.03435 = 0.147324, which is 0.14732 at 5 places, not 0.14733 (that is 4.2889 x 0.034351). Finding 2 |
| l12-matching-statsmodels | screens[3].feedback.correct | 0.3838, the `std err` statsmodels prints as 0.384. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[3].feedback.generic | Not quite right. Take the square root of $s^2$ times the value diagonal entry. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[3].feedback.byKey.no-sqrt | That is the variance, 0.1473. The standard error is its square root. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[3].feedback.byKey.n-div | You used $s^2 = \mathrm{SSE}/15 = 3.431$. Use 4.2889, from dividing by 12. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[3].feedback.byKey.no-s2 | You took the square root of 0.03435 alone. Multiply by $s^2$ first. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[3].explain.text | $\sqrt{4.2889 \times 0.034351} = 0.3838$. The same step on the other diagonal entries gives 0.6059 and 0.18... | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[3].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l12-matching-statsmodels | screens[4].prose | The value coefficient has $t = 0.7941/0.3838 = 2.069$. The curve is the $t$ distribution with 12 degrees of... | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[4].canvas | canvas (distribution): Normal tail beyond 2.069: 0.0193 | correct | data refitted where a figure is printed from it (script B) |
| l12-matching-statsmodels | screens[4].widget.answer | key 0.0608 | correct | recomputed from the printed inputs (script A, B) |
| l12-matching-statsmodels | screens[4].widget.accept | 0.0608 ± 0.0015: twice the $t$ tail, $2 \times 0.0304$. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[4].widget.wrong[0].value | slip value 0.0385 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l12-matching-statsmodels | screens[4].widget.wrong[1].value | slip value 0.0304 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l12-matching-statsmodels | screens[4].widget.wrong[2].value | slip value 0.0193 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l12-matching-statsmodels | screens[4].hints[0].text | Read the shaded tail, then remember the test is two-sided. | correct | source S-l12 |
| l12-matching-statsmodels | screens[4].hints[1].text | Use the $t$ curve, not the dashed normal: $n$ is only 15. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[4].hints[2].text | $2 \times 0.0304 = 0.0608$. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[4].feedback.correct | 0.0608: not significant at 5%, though the normal says otherwise. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[4].feedback.generic | Not quite right. Double the shaded $t$ tail. | correct | source S-l12 |
| l12-matching-statsmodels | screens[4].feedback.byKey.normal | You used the normal distribution: 0.0385, which clears 5%. With 12 degrees of freedom the $t$ tails are fat... | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[4].feedback.byKey.one | That is one tail. The test asks about a coefficient of either sign, so double it. | correct | source S-l12 |
| l12-matching-statsmodels | screens[4].feedback.byKey.one-normal | That is one tail of the normal. Use the $t$ curve and double it. | correct | source S-l12 |
| l12-matching-statsmodels | screens[4].explain.text | `2 * scipy.stats.t.sf(2.069, 12)` gives 0.0608, statsmodels' 0.061. The normal gives 0.0385, which would wr... | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[4].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l12-matching-statsmodels | screens[5].prose | The $F$ test asks whether all the slopes are zero at once. It compares explained and unexplained variation,... | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[5].canvas | canvas (table) | correct | data refitted where a figure is printed from it (script B) |
| l12-matching-statsmodels | screens[5].widget.answer | key 16.78 | correct | recomputed from the printed inputs (script A, B) |
| l12-matching-statsmodels | screens[5].widget.accept | 16.78 ± 0.03: $(143.962/2)/(51.467/12)$. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[5].widget.wrong[0].value | slip value 33.57 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l12-matching-statsmodels | screens[5].widget.wrong[1].value | slip value 0.0596 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l12-matching-statsmodels | screens[5].widget.wrong[2].value | slip value 2.797 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l12-matching-statsmodels | screens[5].hints[0].text | Divide each sum of squares by its own df first. | correct | source S-l12 |
| l12-matching-statsmodels | screens[5].hints[1].text | $143.962/2 = 71.981$ and $51.467/12 = 4.289$. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[5].hints[2].text | $F = 71.981/4.289$. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[5].feedback.correct | $F = 16.78$, as printed; `scipy.stats.f.sf(16.78, 2, 12)` gives its $p$, 0.000334. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[5].feedback.generic | Not quite right. Divide SSR by 2 and SSE by 12, then divide the first by the second. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[5].feedback.byKey.no-k | You divided SSE by 12 but left SSR whole. Divide it by $k = 2$. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[5].feedback.byKey.swap | You put SSE on top. The explained part goes on top. | correct | source S-l12 |
| l12-matching-statsmodels | screens[5].feedback.byKey.raw | You divided the sums without their degrees of freedom. | correct | source S-l12 |
| l12-matching-statsmodels | screens[5].explain.text | $F = 71.981/4.289 = 16.78$ on 2 and 12 degrees of freedom, so $p = 0.000334$. Dividing top and bottom by SS... | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[5].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l12-matching-statsmodels | screens[6].prose | Drop value and regress the return on the market alone. The slope's $t$ is now 4.836. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[6].canvas | canvas (table): Market only: $n = 15$, $k = 1$ | correct | data refitted where a figure is printed from it (script B) |
| l12-matching-statsmodels | screens[6].widget.answer | key 23.38 | correct | recomputed from the printed inputs (script A, B) |
| l12-matching-statsmodels | screens[6].widget.accept | 23.38: $t^2 = 4.836^2$. | wrong | printed arithmetic: 4.836^2 = 23.3869, which is 23.39 at 2 places; the summary prints 23.38 because the unrounded t is 4.8357 (F = 23.3844). Finding 3 |
| l12-matching-statsmodels | screens[6].widget.wrong[0].value | slip value 4.836 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l12-matching-statsmodels | screens[6].widget.wrong[1].value | slip value 16.78 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l12-matching-statsmodels | screens[6].widget.wrong[2].value | slip value 9.67 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l12-matching-statsmodels | screens[6].hints[0].text | With one slope, the joint test and the $t$ test ask the same question. | correct | source S-l12 |
| l12-matching-statsmodels | screens[6].hints[1].text | The $F$ with 1 and $n - 2$ degrees of freedom is the square of a $t$ with $n - 2$. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[6].hints[2].text | $F = 4.836^2$. | imprecise | F = 4.836^2 gives 23.39 at 2 places; the printed 23.38 comes from the unrounded t. Part of finding 3 |
| l12-matching-statsmodels | screens[6].feedback.correct | $F = t^2 = 23.38$, and its $p$ equals the slope's $p$, 0.000325. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[6].feedback.generic | Not quite right. With one predictor, $F = t^2$. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[6].feedback.byKey.t | That is $t$ itself. The $F$-statistic is its square. | correct | source S-l12 |
| l12-matching-statsmodels | screens[6].feedback.byKey.old | That is the two-predictor $F$. Dropping value changes it. | correct | source S-l12 |
| l12-matching-statsmodels | screens[6].feedback.byKey.twice | You doubled $t$. Square it. | correct | source S-l12 |
| l12-matching-statsmodels | screens[6].explain.text | With $k = 1$, $F = t^2 = 23.38$, and both tests give $p = 0.000325$. A two-sided $t$ test and the $F$ test ... | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[7].prose | Prove it for one predictor, with $S_{xx} = \sum(x_i - \bar x)^2$. Put the steps in order. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[7].widget.lines[0].text | $\hat y_i - \bar y = \hat\beta_1(x_i - \bar x)$, since the line passes through $(\bar x, \bar y)$; so $\mat... | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[7].widget.lines[1].text | $\mathrm{SE}(\hat\beta_1)^2 = s^2/S_{xx}$, the slope entry of $s^2(\mathbf{X}^T\mathbf{X})^{-1}$ | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[7].widget.lines[2].text | $t^2 = \hat\beta_1^2/\mathrm{SE}(\hat\beta_1)^2 = \hat\beta_1^2 S_{xx}/s^2$, squaring the $t$-statistic | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[7].widget.lines[3].text | $= \dfrac{\mathrm{SSR}/1}{\mathrm{SSE}/(n - 2)} = F$, using line 1 on top and $s^2 = \mathrm{SSE}/(n - 2)$ ... | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[7].widget.answer[0] | ssr | correct | source S-l12 |
| l12-matching-statsmodels | screens[7].widget.answer[1] | se | correct | source S-l12 |
| l12-matching-statsmodels | screens[7].widget.answer[2] | t2 | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[7].widget.answer[3] | f | correct | source S-l12 |
| l12-matching-statsmodels | screens[7].widget.same[0][0] | ssr | correct | source S-l12 |
| l12-matching-statsmodels | screens[7].widget.same[0][1] | se | correct | source S-l12 |
| l12-matching-statsmodels | screens[7].hints[0].text | The first two lines are ingredients; either can come first. | correct | source S-l12 |
| l12-matching-statsmodels | screens[7].hints[1].text | Square $t$ only once you have both ingredients. | correct | source S-l12 |
| l12-matching-statsmodels | screens[7].hints[2].text | SSR and SE first, then $t^2$, then recognise $F$. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[7].feedback.correct | $t^2$ and $F$ are the same ratio written two ways. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[7].feedback.generic | Not quite right. Gather SSR and the standard error before squaring $t$. | correct | source S-l12 |
| l12-matching-statsmodels | screens[7].feedback.byKey.f | Recognising $F$ is the last step: it needs $t^2$ written out first. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[7].feedback.byKey.t2 | Squaring $t$ needs the standard error formula on the page. | correct | source S-l12 |
| l12-matching-statsmodels | screens[7].explain.text | With one predictor, $t^2 = \hat\beta_1^2 S_{xx}/s^2$ and $F = \mathrm{SSR}/s^2$ are the same number. The $p... | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[8].prose | Every number in the summary comes from $\hat{\boldsymbol\beta}$, the residuals and two degrees of freedom: ... | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[8].widget.options[0].text | $t$ with 56 degrees of freedom | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[8].widget.options[1].text | $t$ with 59 degrees of freedom | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[8].widget.options[1].why | You used $n - 1$. Each of the 4 fitted coefficients costs one: $60 - 3 - 1 = 56$. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[8].widget.options[2].text | The standard normal | correct | source S-l12 |
| l12-matching-statsmodels | screens[8].widget.options[2].why | That is close at $n = 60$ but not what statsmodels uses. It uses $t_{56}$. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[8].widget.options[3].text | $F$ with 3 and 56 degrees of freedom | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[8].widget.options[3].why | That is the joint test of all three slopes. One coefficient uses $t$. | correct | source S-l12 |
| l12-matching-statsmodels | screens[8].hints[0].text | A single coefficient uses a $t$ test. | correct | source S-l12 |
| l12-matching-statsmodels | screens[8].hints[1].text | Its degrees of freedom are Df Residuals. | correct | source S-l12 |
| l12-matching-statsmodels | screens[8].hints[2].text | $60 - 3 - 1 = 56$. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[8].feedback.correct | $t_{56}$: residual degrees of freedom, $n - k - 1$. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[8].feedback.generic | Not quite right. Use the residual degrees of freedom. | correct | source S-l12 |
| l12-matching-statsmodels | screens[8].explain.text | One coefficient: $t_{56}$. All slopes at once: $F_{3, 56}$. Adjusted $R^2$ uses both $n - k - 1 = 56$ and $... | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[9].prose | Now the rest of the summary. Use `scipy.stats.t.sf` for the coefficient $p$-values and `scipy.stats.f.sf` f... | correct | source S-l12 |
| l12-matching-statsmodels | screens[9].canvas | canvas (console) | correct | data refitted where a figure is printed from it (script B) |
| l12-matching-statsmodels | screens[9].widget.tests | code widget: 14 hidden tests, model solution, starter, 3 mutants | correct | solution passes, starter fails, each mutant first fails the test whose line names it (script D) |
| l12-matching-statsmodels | screens[9].widget.how | Check runs 14 hidden tests, each on one quantity and rounded to 4 places. The expected values were computed... | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[9].hints[0].text | `np.diag(XtX_inv)` picks out the diagonal; multiply by `s2` and take the square root. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[9].hints[1].text | The $p$-value is `2 * stats.t.sf(np.abs(t), df)`; SSR is `sst - sse`. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[9].hints[2].text | `r2_adj = 1 - (1 - r2) * (n - 1) / df`, `F = ((sst - sse) / k) / (sse / df)`, `F_p = stats.f.sf(F, k, df)`. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[9].feedback.correct | Every number matches: $\bar R^2 = 0.6928$, $F = 16.7829$, $p_F = 0.0003$. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[9].feedback.generic | Some tests failed. The test list shows which quantity is off; `bse` for our data is `[0.6059, 0.183, 0.3838... | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[9].feedback.byKey.test-1 | The coefficients are off. They are already computed in the starter; check you did not change `beta`. | correct | source S-l12 |
| l12-matching-statsmodels | screens[9].feedback.byKey.test-5 | The $p$-values are off. Use the $t$ distribution with `df` degrees of freedom, and double the upper tail of... | correct | source S-l12 |
| l12-matching-statsmodels | screens[9].feedback.byKey.test-9 | The $F$ $p$-value is off. Use `stats.f.sf(F, k, df)`, with $k$ first. | correct | source S-l12 |
| l12-matching-statsmodels | screens[9].feedback.byKey.error | Your code did not load, so no test ran. Check for a missing bracket, colon or indent, or a failing line out... | correct | source S-l12 |
| l12-matching-statsmodels | screens[9].feedback.byKey.test-14 | A negative $t$ needs `np.abs(t)` before the tail. A $p$-value never exceeds 1. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[9].explain.text | Your function reproduces `params`, `scale`, `bse`, `tvalues`, `pvalues`, `rsquared`, `rsquared_adj`, `fvalu... | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[10].prose | A data vendor sells factor exposures. For one fund it reports a three-factor regression on 15 months. Your ... | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[10].canvas | canvas (table): Vendor's line for momentum: $n = 15$, $k = 3$ | correct | data refitted where a figure is printed from it (script B) |
| l12-matching-statsmodels | screens[10].widget.options[0].text | The $p$-value: it is the normal's; $t_{11}$ gives 0.0101 | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[10].widget.options[1].text | The $t$: it should be $0.62/0.20^2$ | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[10].widget.options[1].why | You divided by the variance. $t = 0.62/0.20 = 3.10$, as reported. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[10].widget.options[2].text | The std err: it should use $n = 15$ | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[10].widget.options[2].why | Nothing here shows the SE's divisor, and dividing by $n$ would be the error, not the fix. | correct | source S-l12 |
| l12-matching-statsmodels | screens[10].widget.options[3].text | Nothing: every number agrees | correct | source S-l12 |
| l12-matching-statsmodels | screens[10].widget.options[3].why | Check the $p$-value against $t$ with $15 - 3 - 1 = 11$ degrees of freedom: 0.0101. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[10].hints[0].text | Check $t$ first: $0.62/0.20$. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[10].hints[1].text | Then the $p$-value needs $t$ and the residual degrees of freedom. | correct | source S-l12 |
| l12-matching-statsmodels | screens[10].hints[2].text | $2P(T_{11} > 3.10) = 0.0101$, while $2P(Z > 3.10) = 0.0019$. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[10].feedback.correct | The vendor used the normal. With 11 degrees of freedom $p = 0.0101$, five times larger. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[10].feedback.generic | Not quite right. Recompute $t$, then its $p$-value with $n - k - 1 = 11$. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[10].feedback.byKey.none | You checked $t$ but not $p$. The normal gives 0.0019; $t_{11}$ gives 0.0101. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[10].feedback.byKey.t | You divided by the variance. The $t$ statistic divides by the standard error. | correct | source S-l12 |
| l12-matching-statsmodels | screens[10].explain.text | $t = 3.10$ is right. Its two-sided $p$ with 11 degrees of freedom is 0.0101; the vendor's 0.0019 is the nor... | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | screens[10].explain.canvas | canvas (state) | correct | data refitted where a figure is printed from it (script B) |
| l12-matching-statsmodels | summary.ideas[0] | $s^2 = \mathrm{SSE}/(n - k - 1)$: every fitted coefficient, the intercept included, costs one degree of fre... | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | summary.ideas[1] | Standard errors are square roots of the diagonal of $s^2(\mathbf{X}^T\mathbf{X})^{-1}$; $t = \hat\beta/\mat... | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | summary.ideas[2] | $F = \frac{\mathrm{SSR}/k}{\mathrm{SSE}/(n - k - 1)}$ tests all slopes at once; with one predictor $F = t^2$. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | summary.formula.tex | \mathrm{SE}_j = \sqrt{\tfrac{\mathrm{SSE}}{n - k - 1}[(\mathbf{X}^T\mathbf{X})^{-1}]_{jj}}, \qquad p_j = 2P... | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | summary.formula.note | statsmodels names: `ssr` is SSE, `ess` is SSR, `scale` is $s^2$. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | summary.trap | Dividing SSE by $n$ or $n - 1$ makes results look more significant than they are. So does taking $p$-values... | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | quiz[0].prose | A regression on 3 predictors uses 24 observations and has $\mathrm{SSE} = 10.0$. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | quiz[0].widget.answer | key 0.5 | correct | recomputed from the printed inputs (script A, B) |
| l12-matching-statsmodels | quiz[0].widget.accept | 0.5: $10.0/(24 - 3 - 1)$. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | quiz[0].widget.wrong[0].value | slip value 0.4167 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l12-matching-statsmodels | quiz[0].widget.wrong[1].value | slip value 0.4348 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l12-matching-statsmodels | quiz[0].widget.wrong[2].value | slip value 0.4762 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l12-matching-statsmodels | quiz[0].feedback.correct | $10/20 = 0.5$. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | quiz[0].feedback.generic | Not quite right. Divide by $n - k - 1$. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | quiz[0].feedback.byKey.n | You divided by $n = 24$. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | quiz[0].feedback.byKey.n1 | You divided by $n - 1 = 23$. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | quiz[0].feedback.byKey.nk | You divided by $n - k = 21$; the intercept costs one too. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | quiz[0].explain.text | $n - k - 1 = 24 - 3 - 1 = 20$, so $s^2 = 10/20 = 0.5$. Every standard error scales with $s$. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | quiz[1].prose | A regression with $k = 3$ predictors and $n = 44$ observations has $R^2 = 0.25$. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | quiz[1].widget.answer | key 4.444 | correct | recomputed from the printed inputs (script A, B) |
| l12-matching-statsmodels | quiz[1].widget.accept | 4.444: $(0.25/3)/(0.75/40)$. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | quiz[1].widget.wrong[0].value | slip value 0.3333 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l12-matching-statsmodels | quiz[1].widget.wrong[1].value | slip value 4.778 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l12-matching-statsmodels | quiz[1].feedback.correct | $(0.25/3)/(0.75/40) = 4.444$. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | quiz[1].feedback.generic | Not quite right. Use $F = \frac{R^2/k}{(1 - R^2)/(n - k - 1)}$. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | quiz[1].feedback.byKey.no-df | You divided $R^2$ by $1 - R^2$ without the degrees of freedom. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | quiz[1].feedback.byKey.n1 | You used $n - 1 = 43$ underneath. Use $n - k - 1 = 40$. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | quiz[1].explain.text | Divide SSR and SSE by SST: $F = \frac{0.25/3}{0.75/40} = \frac{0.08333}{0.01875} = 4.444$. With 3 and 40 de... | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | quiz[2].prose | A simple regression of a stock on the market reports a slope $t$-statistic of $-3.0$. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | quiz[2].widget.answer | key 9 | correct | recomputed from the printed inputs (script A, B) |
| l12-matching-statsmodels | quiz[2].widget.accept | 9: $(-3.0)^2$. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | quiz[2].widget.wrong[0].value | slip value -9 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l12-matching-statsmodels | quiz[2].widget.wrong[1].value | slip value -3 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| l12-matching-statsmodels | quiz[2].feedback.correct | $F = t^2 = 9$. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | quiz[2].feedback.generic | Not quite right. With one predictor, $F = t^2$. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | quiz[2].feedback.byKey.neg | A square is never negative: $F = 9$. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | quiz[2].feedback.byKey.t | That is $t$. Square it. | correct | source S-l12 |
| l12-matching-statsmodels | quiz[2].explain.text | With one predictor $F = t^2 = 9$. The sign of the slope is lost, which is why $F$ tests are always two-sided. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | quiz[3].prose | Two analysts compute the $p$-value for $t = 2.2$ from a regression with $n = 10$, $k = 2$. One uses the nor... | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | quiz[3].widget.options[0].text | The $t_7$ one: its tails are fatter | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | quiz[3].widget.options[1].text | The normal one: it has more spread | correct | source S-l12 |
| l12-matching-statsmodels | quiz[3].widget.options[1].why | The normal has thinner tails than any $t$, so its $p$-values are smaller. | correct | source S-l12 |
| l12-matching-statsmodels | quiz[3].widget.options[2].text | They are equal: $t$ is the same in both | correct | source S-l12 |
| l12-matching-statsmodels | quiz[3].widget.options[2].why | The same statistic gives different tail areas under different curves. | correct | source S-l12 |
| l12-matching-statsmodels | quiz[3].widget.options[3].text | It depends on the sign of the coefficient | correct | source S-l12 |
| l12-matching-statsmodels | quiz[3].widget.options[3].why | Both are two-sided, so the sign does not matter. | correct | source S-l12 |
| l12-matching-statsmodels | quiz[3].feedback.correct | $t_7$ has fatter tails, so its $p$ is larger. | correct | figures re-run at printed precision (script A, B); source S-l12 |
| l12-matching-statsmodels | quiz[3].feedback.generic | Not quite right. Compare the tails of the two curves. | correct | source S-l12 |
| l12-matching-statsmodels | quiz[3].explain.text | $2P(T_7 > 2.2) = 0.0637$ against $2P(Z > 2.2) = 0.0278$. Small samples need the $t$; the normal overstates ... | correct | figures re-run at printed precision (script A, B); source S-l12 |
| review-3 | items[0].prose | The true model is $y = \beta_0 + 0.5x_1 + 2x_2 + \varepsilon$. In the sample, the slope of $x_2$ on $x_1$ i... | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[0].widget.answer | key -0.1 | correct | recomputed from the printed inputs (script A, B) |
| review-3 | items[0].widget.accept | $-0.1$: $0.5 + 2 \times (-0.3)$. | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[0].widget.wrong[0].value | slip value 0.5 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-3 | items[0].widget.wrong[1].value | slip value 1.1 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-3 | items[0].widget.wrong[2].value | slip value 0.1 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-3 | items[0].feedback.correct | $0.5 + 2 \times (-0.3) = -0.1$: the sign flips. | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[0].feedback.generic | Not quite right. The one-predictor slope is $\beta_1 + \beta_2\delta$. | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[0].feedback.byKey.true | You reported $\beta_1$. Leaving $x_2$ out adds $\beta_2\delta = -0.6$. | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[0].feedback.byKey.plus | You added $\beta_2\|\delta\|$. $\delta$ is negative, so the bias is $-0.6$. | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[0].feedback.byKey.sign | β₁ + β₂δ is 0.5 + 2 × (−0.3), which is 0.5 − 0.6. A positive 0.1 takes 0.6 − 0.5, the wrong way round. | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[0].explain.text | The omitted effect rides along: $\beta_1 + \beta_2\delta = 0.5 - 0.6 = -0.1$. A positive effect looks negat... | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[1].prose | Regressing one predictor on the other three in a model gives $R_j^2 = 0.75$. | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[1].widget.answer | key 2 | correct | recomputed from the printed inputs (script A, B) |
| review-3 | items[1].widget.accept | 2: $\sqrt{1/(1 - 0.75)} = \sqrt{4}$. | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[1].widget.wrong[0].value | slip value 4 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-3 | items[1].widget.wrong[1].value | slip value 1.333 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-3 | items[1].feedback.correct | VIF 4, so the standard error doubles. | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[1].feedback.generic | Not quite right. Take the square root of $1/(1 - R_j^2)$. | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[1].feedback.byKey.vif | That is the VIF, the factor on the variance. The standard error grows by its square root. | correct | source S-review-3 |
| review-3 | items[1].feedback.byKey.r | You computed $1/R_j^2$. The VIF uses $1 - R_j^2$. | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[1].explain.text | $\mathrm{VIF} = 1/0.25 = 4$, so the standard error is $\sqrt 4 = 2$ times what it would be with an unrelate... | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[2].prose | Three regressions and their Durbin-Watson statistics. | correct | source S-review-3 |
| review-3 | items[2].canvas | canvas (table) | correct | data refitted where a figure is printed from it (script B) |
| review-3 | items[2].widget.options[0].text | Overlapping 10-day returns | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[2].widget.options[1].text | Monthly fund returns | correct | source S-review-3 |
| review-3 | items[2].widget.options[1].why | $d = 2.04$ is close to 2, and months do not overlap. | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[2].widget.options[2].text | Daily returns on the market | correct | source S-review-3 |
| review-3 | items[2].widget.options[2].why | $d = 1.96$ shows no autocorrelation to correct. | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[2].widget.options[3].text | All three: time series always need HAC | correct | source S-review-3 |
| review-3 | items[2].widget.options[3].why | You applied HAC by reflex. Only $d = 0.31$ signals autocorrelation. | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[2].feedback.correct | Overlap builds in autocorrelation, and $d = 0.31$ confirms it. | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[2].feedback.generic | Not quite right. Look for $d$ far below 2. | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[2].explain.text | Neighbouring 10-day windows share 9 days, so their residuals move together: $d = 0.31$. The other two have ... | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[3].prose | A regression has $s^2 = 2.5$. The diagonal entry of $(\mathbf{X}^T\mathbf{X})^{-1}$ for a coefficient is 0.... | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[3].widget.answer | key 2.846 | correct | recomputed from the printed inputs (script A, B) |
| review-3 | items[3].widget.accept | 2.846: $0.9/\sqrt{2.5 \times 0.04}$. | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[3].widget.wrong[0].value | slip value 9.0 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-3 | items[3].widget.wrong[1].value | slip value 4.5 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-3 | items[3].feedback.correct | $\mathrm{SE} = \sqrt{0.1} = 0.3162$, so $t = 2.846$. | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[3].feedback.generic | Not quite right. The SE is $\sqrt{s^2 \times 0.04}$. | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[3].feedback.byKey.no-sqrt | You divided by the variance, 0.1. Divide by its square root. | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[3].feedback.byKey.no-s2 | You used $\sqrt{0.04}$ without $s^2$. | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[3].explain.text | $\mathrm{SE} = \sqrt{2.5 \times 0.04} = 0.3162$ and $t = 0.9/0.3162 = 2.846$. | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[4].prose | Two models of 30 months of returns. Model A has 2 predictors and $R^2 = 0.40$. Model B adds 3 more and has ... | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[4].widget.options[0].text | Model A, 0.356 against 0.311 | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[4].widget.options[1].text | Model B, because its $R^2$ is higher | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[4].widget.options[1].why | You compared plain $R^2$. Extra predictors never lower it; adjusted $R^2$ falls from 0.356 to 0.311. | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[4].widget.options[2].text | They are equal | correct | source S-review-3 |
| review-3 | items[4].widget.options[2].why | A: $1 - 0.60 \times 29/27 = 0.356$. B: $1 - 0.57 \times 29/24 = 0.311$. | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[4].widget.options[3].text | Neither: adjusted $R^2$ cannot compare models with different $k$ | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[4].widget.options[3].why | Comparing models with different $k$ is exactly what the adjustment is for. | correct | source S-review-3 |
| review-3 | items[4].feedback.correct | Model A: the three extra predictors do not pay for themselves. | correct | source S-review-3 |
| review-3 | items[4].feedback.generic | Not quite right. Compute $1 - (1 - R^2)\tfrac{n-1}{n-k-1}$ for each. | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[4].explain.text | A: $1 - 0.60 \times \tfrac{29}{27} = 0.356$. B: $1 - 0.57 \times \tfrac{29}{24} = 0.311$. B's extra 0.03 of... | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[5].prose | A regression of stock returns includes an intercept and a 0 or 1 column for each of three sectors. Every st... | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[5].widget.options[0].text | The three sector columns add up to the ones column, so $\mathbf{X}^T\mathbf{X}$ is singular | correct | source S-review-3 |
| review-3 | items[5].widget.options[1].text | The VIFs are high but the fit is fine | correct | source S-review-3 |
| review-3 | items[5].widget.options[1].why | This is exact, not near, collinearity. There is no unique solution at all. | correct | source S-review-3 |
| review-3 | items[5].widget.options[2].text | Nothing: each sector gets its own effect | correct | source S-review-3 |
| review-3 | items[5].widget.options[2].why | With an intercept too, one sector's effect can be moved into the intercept freely. | correct | source S-review-3 |
| review-3 | items[5].widget.options[3].text | The sector coefficients are biased | correct | source S-review-3 |
| review-3 | items[5].widget.options[3].why | They are not identified, which is worse than biased: any shift between them fits equally well. | correct | source S-review-3 |
| review-3 | items[5].feedback.correct | Drop one sector column, or the intercept. | correct | source S-review-3 |
| review-3 | items[5].feedback.generic | Not quite right. Add the three sector columns row by row. | correct | source S-review-3 |
| review-3 | items[5].explain.text | Each row has exactly one 1 among the sector columns, so they sum to the ones column. The columns of $\mathb... | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[6].prose | A beta regression on daily returns: residuals are independent from day to day, and much larger on volatile ... | correct | source S-review-3 |
| review-3 | items[6].widget.options[0].text | `fit(cov_type="HC1")` | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[6].widget.options[1].text | `fit()` | correct | source S-review-3 |
| review-3 | items[6].widget.options[1].why | You kept the usual errors. They assume one variance for every day. | correct | source S-review-3 |
| review-3 | items[6].widget.options[2].text | `fit(cov_type="HAC", cov_kwds={"maxlags": 20})` | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[6].widget.options[2].why | HAC is valid too, but with independent days its extra lags only add noise to the SE. | correct | source S-review-3 |
| review-3 | items[6].widget.options[3].text | Drop the volatile days, then `fit()` | correct | source S-review-3 |
| review-3 | items[6].widget.options[3].why | Dropping the days that break the assumption throws away the most informative days. | correct | source S-review-3 |
| review-3 | items[6].feedback.correct | Independent days with changing variance: HC1. | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[6].feedback.generic | Not quite right. Match the fix to the failed assumption. | correct | source S-review-3 |
| review-3 | items[6].explain.text | The error variance moves with the size of the market's move: heteroscedasticity. With no autocorrelation, W... | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[7].prose | A regression of 40 observations on 4 predictors has explained sum of squares 12 and residual sum of squares... | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[7].widget.answer | key 3.0 | correct | recomputed from the printed inputs (script A, B) |
| review-3 | items[7].widget.accept | 3.0: $(12/4)/(35/35)$. | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[7].widget.wrong[0].value | slip value 0.343 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-3 | items[7].widget.wrong[1].value | slip value 3.429 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-3 | items[7].widget.wrong[2].value | slip value 0.333 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| review-3 | items[7].feedback.correct | $(12/4)/(35/35) = 3.0$, with $p = 0.031$ on 4 and 35 degrees of freedom. | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[7].feedback.generic | Not quite right. Divide each sum by its degrees of freedom: 4 and $40 - 4 - 1 = 35$. | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[7].feedback.byKey.raw | You divided 12 by 35 without the degrees of freedom. | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[7].feedback.byKey.n | You divided SSE by 40. Use $n - k - 1 = 35$. | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| review-3 | items[7].feedback.byKey.swap | You put the residual part on top. | correct | source S-review-3 |
| review-3 | items[7].explain.text | $F = \frac{12/4}{35/35} = 3.0$. `scipy.stats.f.sf(3.0, 4, 35)` gives $p = 0.031$, so the predictors matter ... | correct | figures re-run at printed precision (script A, B); source S-review-3 |
| homework-3 | items[0].prose | Slippage (bp) truly depends on order size and volatility: $\beta_{\text{size}} = 0.8$, $\beta_{\text{vol}} ... | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[0].widget.answer | key 1.4 | correct | recomputed from the printed inputs (script A, B) |
| homework-3 | items[0].widget.accept | 1.4: $0.8 + 1.5 \times 0.4$. | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[0].widget.wrong[0].value | slip value 0.8 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| homework-3 | items[0].widget.wrong[1].value | slip value 0.6 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| homework-3 | items[0].feedback.correct | $0.8 + 0.6 = 1.4$: size gets credit for volatility's cost. | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[0].feedback.generic | Not quite right. Add $\beta_{\text{vol}}\delta$ to $\beta_{\text{size}}$. | correct | source S-homework-3 |
| homework-3 | items[0].feedback.byKey.true | You reported the true effect. Leaving vol out adds $1.5 \times 0.4 = 0.6$. | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[0].feedback.byKey.prod | That is the bias alone. Add it to 0.8. | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[0].explain.text | $\beta_{\text{size}} + \beta_{\text{vol}}\delta = 0.8 + 1.5 \times 0.4 = 1.4$ bp. A desk using 1.4 would ov... | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[1].prose | Show that the $F$-statistic can be written with $R^2$ alone. | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[1].widget.lines[0].text | $F = \dfrac{\mathrm{SSR}/k}{\mathrm{SSE}/(n - k - 1)}$, the definition | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[1].widget.lines[1].text | $\mathrm{SST} = \mathrm{SSR} + \mathrm{SSE}$, since the residuals are orthogonal to the fitted values | correct | source S-homework-3 |
| homework-3 | items[1].widget.lines[2].text | $\mathrm{SSR}/\mathrm{SST} = R^2$ and $\mathrm{SSE}/\mathrm{SST} = 1 - R^2$, dividing that split by SST | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[1].widget.lines[3].text | $F = \dfrac{R^2/k}{(1 - R^2)/(n - k - 1)}$, dividing top and bottom of the definition by SST | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[1].widget.answer[0] | def | correct | source S-homework-3 |
| homework-3 | items[1].widget.answer[1] | split | correct | source S-homework-3 |
| homework-3 | items[1].widget.answer[2] | ratios | correct | source S-homework-3 |
| homework-3 | items[1].widget.answer[3] | sub | correct | source S-homework-3 |
| homework-3 | items[1].widget.same[0][0] | def | correct | source S-homework-3 |
| homework-3 | items[1].widget.same[0][1] | split | correct | source S-homework-3 |
| homework-3 | items[1].feedback.correct | SST cancels, leaving $R^2$ and the degrees of freedom. | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[1].feedback.generic | Not quite right. Establish the split of SST before rewriting $F$. | correct | source S-homework-3 |
| homework-3 | items[1].feedback.byKey.sub | Dividing by SST comes last: it needs both ratios first. | correct | source S-homework-3 |
| homework-3 | items[1].feedback.byKey.ratios | The ratios need the split $\mathrm{SST} = \mathrm{SSR} + \mathrm{SSE}$ first. | correct | source S-homework-3 |
| homework-3 | items[1].explain.text | Dividing SSR and SSE by the same SST leaves $F$ unchanged, and turns them into $R^2$ and $1 - R^2$. So a su... | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[2].prose | A signal has VIF 6.25 in a factor model fitted on 120 months. Collecting more months shrinks variances in p... | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[2].widget.answer | key 750 | correct | recomputed from the printed inputs (script A, B) |
| homework-3 | items[2].widget.accept | 750: $120 \times 6.25$. | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[2].widget.wrong[0].value | slip value 300 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| homework-3 | items[2].widget.wrong[1].value | slip value 126 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| homework-3 | items[2].feedback.correct | 750 months, over 62 years: collinearity is expensive. | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[2].feedback.generic | Not quite right. The variance is 6.25 times larger, and variance falls like $1/n$. | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[2].feedback.byKey.sqrt | You scaled by $\sqrt{6.25} = 2.5$. The variance carries the full factor, so $n$ must grow 6.25 times. | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[2].feedback.byKey.plus | VIF multiplies the variance; it does not add months. So $n$ grows 6.25 times. | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[2].explain.text | Variance $\propto \mathrm{VIF}/n$. Matching $1/120$ needs $6.25/n = 1/120$, so $n = 750$ months. Dropping o... | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[3].prose | Write HC1 standard errors without statsmodels. Use the sandwich $(\mathbf{X}^T\mathbf{X})^{-1}\left(\sum_i ... | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[3].widget.tests | code widget: 4 hidden tests, model solution, starter, 2 mutants | correct | solution passes, starter fails, each mutant first fails the test whose line names it (script D) |
| homework-3 | items[3].widget.how | Check runs 4 hidden tests. Each list is rounded to 4 places and compared with statsmodels' `fit(cov_type="H... | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[3].feedback.correct | For the 15 months the HC1 errors are `[0.6519, 0.1108, 0.3589]`, against the usual `[0.6059, 0.183, 0.3838]`. | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[3].feedback.generic | Some tests failed. For the 15 months the answer is `[0.6519, 0.1108, 0.3589]`. | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[3].feedback.byKey.test-1 | Check the meat: `(X * e[:, None] ** 2).T @ X` weights each row's outer product by $e_i^2$. Then apply the f... | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[3].feedback.byKey.error | Your code did not load, so no test ran. Check for a missing bracket, colon or indent, or a failing line out... | correct | source S-homework-3 |
| homework-3 | items[3].explain.text | `(X * e[:, None] ** 2).T @ X` equals $\sum e_i^2\mathbf{x}_i\mathbf{x}_i^T$ without a loop. For the factor ... | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[4].prose | Regressing overlapping $h$-day returns on overlapping $h$-day returns inflates the naive $t$ by about $\sqr... | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[4].widget.answer | key 1.236 | correct | recomputed from the printed inputs (script A, B) |
| homework-3 | items[4].widget.accept | About 1.24: the factor is $\sqrt{1 + 2 \times 2.85} = 2.588$. | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[4].widget.wrong[0].value | slip value 1.012 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| homework-3 | items[4].widget.wrong[1].value | slip value 0.478 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| homework-3 | items[4].feedback.correct | $\sum_{j=1}^{9}(1 - j/10)^2 = 2.85$, the factor is 2.588, and $3.2/2.588 = 1.24$. | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[4].feedback.generic | Not quite right. Compute the sum, then the square root, then divide. | correct | source S-homework-3 |
| homework-3 | items[4].feedback.byKey.sqrt10 | You divided by $\sqrt{10}$. The formula gives 2.588. | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[4].feedback.byKey.nosqrt | You divided by $1 + 5.7 = 6.7$. Take its square root first. | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[4].explain.text | $\sum_{j=1}^{9}(j/10)^2 = 285/100 = 2.85$, so the factor is $\sqrt{6.7} = 2.588$ and the honest $t \approx ... | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[5].prose | A hand-rolled tool fits 3 factors to 20 months and divides SSE by $n = 20$ to get $s^2$. | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[5].widget.answer | key 0.8944 | correct | recomputed from the printed inputs (script A, B) |
| homework-3 | items[5].widget.accept | 0.894: $\sqrt{16/20}$. | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[5].widget.wrong[0].value | slip value 0.8 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| homework-3 | items[5].widget.wrong[1].value | slip value 0.922 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| homework-3 | items[5].feedback.correct | $\sqrt{16/20} = 0.894$: every SE is about 11% too small and every $t$ 12% too large. | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[5].feedback.generic | Not quite right. Compare $\sqrt{\mathrm{SSE}/20}$ with $\sqrt{\mathrm{SSE}/16}$. | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[5].feedback.byKey.var | That is the ratio of variances. Standard errors take its square root. | correct | source S-homework-3 |
| homework-3 | items[5].feedback.byKey.n1 | You used $n - k = 17$. The intercept costs one too: $20 - 3 - 1 = 16$. | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[5].explain.text | The right divisor is $20 - 3 - 1 = 16$. The tool's SE is $\sqrt{16/20} = 0.894$ of the right one, so its $t... | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[6].prose | Book-to-price and earnings-to-price have correlation 0.9. Together their slopes are $+1.4$ ($t = 1.1$) and ... | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[6].widget.options[0].text | Cheapness predicts returns; the data cannot say which measure matters | correct | source S-homework-3 |
| homework-3 | items[6].widget.options[1].text | Earnings-to-price predicts lower returns | correct | source S-homework-3 |
| homework-3 | items[6].widget.options[1].why | You read a collinear sign as real. Fitted alone, it would likely be positive. | correct | source S-homework-3 |
| homework-3 | items[6].widget.options[2].text | Neither predicts returns | correct | source S-homework-3 |
| homework-3 | items[6].widget.options[2].why | You read the small $t$ values alone. The joint $F$ test says the pair matters. | correct | source S-homework-3 |
| homework-3 | items[6].widget.options[3].text | Only book-to-price matters, since its $t$ is larger | correct | source S-homework-3 |
| homework-3 | items[6].widget.options[3].why | With VIF $1/(1 - 0.81) = 5.3$ the split between them is unreliable. | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[6].feedback.correct | A strong joint test with weak individual $t$s is the signature of collinearity. | correct | source S-homework-3 |
| homework-3 | items[6].feedback.generic | Not quite right. Weigh the joint test against the individual $t$s. | correct | source S-homework-3 |
| homework-3 | items[6].explain.text | The VIF is $1/(1 - 0.81) = 5.3$, so each SE is 2.3 times larger. The $F$ test shows cheapness matters. Aver... | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[7].prompt | A colleague sends this result. Each trading day for 4 years ($n = 1{,}000$), they regress the stock's next-... | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[7].model | **(a) Collinearity.** With $r = 0.97$, $\mathrm{VIF} = 1/(1 - 0.97^2) = 1/0.0591 = 16.9$. Each slope's stan... | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[7].rubric[0].text | Computes the VIF (about 17) or the SE factor (about 4) and explains that only the combined effect is identi... | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[7].rubric[1].text | Rejects the short-11-month trade: the negative sign comes from collinearity, and the coefficient is not sig... | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[7].rubric[2].text | Identifies overlapping 21-day windows as the source of autocorrelation, citing $d = 0.09$ | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[7].rubric[3].text | Quantifies the inflation of the naive statistic: about 3 to 5 times on $t$, or an equivalent HAC argument | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[7].rubric[4].text | States that the coefficients and $R^2$ remain usable while the standard errors are wrong | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| homework-3 | items[7].rubric[5].text | Proposes a fix for both problems: one combined signal with HAC errors of at least 20 lags, or non-overlappi... | correct | figures re-run at printed precision (script A, B); source S-homework-3 |
| problems-3 | items[0].prose | An analyst explains the day-ahead power price by the gas price and the carbon price, over 200 days. With bo... | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[0].parts[0].widget.answer | key 0.3 | correct | recomputed from the printed inputs (script A, B) |
| problems-3 | items[0].parts[0].widget.wrong[0].value | slip value 0.24 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[0].parts[0].widget.wrong[1].value | slip value -0.3 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[0].parts[0].widget.wrong[2].value | slip value 0.192 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[0].parts[0].feedback.correct | $1.5 + 0.8\delta = 1.74$ gives $\delta = 0.24/0.8 = 0.30$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[0].parts[0].feedback.generic | Not quite. Set $1.5 + 0.8\delta$ equal to the slope on gas alone. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[0].parts[0].feedback.byKey.no-divide | 0.24 is the extra slope, $0.8\delta$. Divide by 0.8 to get $\delta$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[0].parts[0].feedback.byKey.sign | Gas alone gives the larger slope, so the extra is $+0.24$ and $\delta$ is positive. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[0].parts[0].feedback.byKey.times | You multiplied 0.24 by 0.8. The extra slope is $0.8\delta$, so divide. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[0].parts[0].explain.text | Gas alone picks up carbon's effect in proportion to how carbon moves with gas. The extra 0.24 is $0.8\delta... | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[0].parts[1].widget.answer | key 0.6 | correct | recomputed from the printed inputs (script A, B) |
| problems-3 | items[0].parts[1].widget.wrong[0].value | slip value 0.15 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[0].parts[1].widget.wrong[1].value | slip value 0.3 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[0].parts[1].widget.wrong[2].value | slip value 0.48 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[0].parts[1].feedback.correct | $\delta = r\,s_{\text{carbon}}/s_{\text{gas}}$, so $r = 0.30 \times 10/5 = 0.60$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[0].parts[1].feedback.generic | Not quite. A slope is the correlation times the ratio of standard deviations. | correct | source S-problems-3 |
| problems-3 | items[0].parts[1].feedback.byKey.inverted | You multiplied by $5/10$. The slope of carbon on gas has carbon's spread on top, so $r = \delta \times 10/5$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[0].parts[1].feedback.byKey.same | A slope equals the correlation only when the two spreads match. Here they are 10 and 5. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[0].parts[1].feedback.byKey.carried | That uses $\delta = 0.24$ from a slip in part 1. With 0.30, $r = 0.60$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[0].parts[1].explain.text | The slope of carbon on gas is $r$ times carbon's spread over gas's. So $0.30 = r \times 5/10$, and $r = 0.60$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[0].parts[2].widget.answer | key 1.5625 | correct | recomputed from the printed inputs (script A, B) |
| problems-3 | items[0].parts[2].widget.wrong[0].value | slip value 2.5 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[0].parts[2].widget.wrong[1].value | slip value 1.25 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[0].parts[2].widget.wrong[2].value | slip value 0.36 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[0].parts[2].widget.wrong[3].value | slip value 1.2994 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[0].parts[2].feedback.correct | $\mathrm{VIF} = 1/(1 - 0.6^2) = 1/0.64 = 1.5625$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[0].parts[2].feedback.generic | Not quite. $\mathrm{VIF} = 1/(1 - R_j^2)$, and with two predictors $R_j^2 = r^2$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[0].parts[2].feedback.byKey.no-square | That is $1/(1 - r)$. The VIF uses $R_j^2 = r^2 = 0.36$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[0].parts[2].feedback.byKey.root | 1.25 is the root of the VIF, the factor on the standard error. The VIF is on the variance. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[0].parts[2].feedback.byKey.r2 | 0.36 is $R_j^2$. The VIF is $1/(1 - 0.36)$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[0].parts[2].feedback.byKey.carried | That uses $r = 0.48$ from a slip in part 2. With $r = 0.60$ the VIF is 1.5625. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[0].parts[2].explain.text | With two predictors, regressing gas on carbon gives $R_j^2 = r^2 = 0.36$. So the VIF is $1/0.64 = 1.5625$: ... | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[0].parts[3].widget.answer | key 0.04 | correct | recomputed from the printed inputs (script A, B) |
| problems-3 | items[0].parts[3].widget.wrong[0].value | slip value 0.032 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[0].parts[3].widget.wrong[1].value | slip value 0.0625 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[0].parts[3].widget.wrong[2].value | slip value 0.0781 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[0].parts[3].widget.wrong[3].value | slip value 0.0439 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[0].parts[3].feedback.correct | $\mathrm{SE} \propto \sqrt{\mathrm{VIF}}$, so $0.05 / \sqrt{1.5625} = 0.05 / 1.25 = 0.04$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[0].parts[3].feedback.generic | Not quite. The VIF multiplies the variance, so the standard error carries its square root. | correct | source S-problems-3 |
| problems-3 | items[0].parts[3].feedback.byKey.by-vif | You divided by the VIF itself, 1.5625. The VIF is on the variance, so the standard error carries its root, ... | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[0].parts[3].feedback.byKey.times | You multiplied by 1.25. Collinearity makes the error larger, so uncorrelated predictors give a smaller one:... | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[0].parts[3].feedback.byKey.times-vif | You multiplied by the VIF. Uncorrelated predictors give a smaller error: divide by the root of the VIF, 1.25. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[0].parts[3].feedback.byKey.carried | That uses a VIF of 1.2994 from a slip in part 3. With 1.5625 the answer is 0.04. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[0].parts[3].explain.text | The variance carries the factor 1.5625, so the standard error carries $\sqrt{1.5625} = 1.25$. With uncorrel... | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[1].prose | A solar farm models daily output $y$ (MWh) on sunshine hours $x_1$ and air temperature $x_2$ (°C) over 24 d... | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[1].parts[0].widget.answer | key 2.5 | correct | recomputed from the printed inputs (script A, B) |
| problems-3 | items[1].parts[0].widget.wrong[0].value | slip value 2.2 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[1].parts[0].widget.wrong[1].value | slip value 5.9615 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[1].parts[0].widget.wrong[2].value | slip value -0.5 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[1].parts[0].feedback.correct | Multiply the first equation by 30 and the second by 24, then subtract: $624b_1 = 1{,}560$, so $b_1 = 2.50$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[1].parts[0].feedback.generic | Not quite. Eliminate $b_2$ between the two equations. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[1].parts[0].feedback.byKey.simple | $88/40 = 2.2$ is the slope on sunshine alone. With temperature in the model, solve both equations together. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[1].parts[0].feedback.byKey.cramer-sign | You added the cross term. Eliminating $b_2$ gives $(30 \times 88 - 24 \times 45)/(40 \times 30 - 24^2)$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[1].parts[0].feedback.byKey.swapped | That is $b_2$, the temperature slope. $b_1$ multiplies 40 in the first equation. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[1].parts[0].explain.text | Eliminate $b_2$: $30 \times 88 - 24 \times 45 = 1{,}560$ and $40 \times 30 - 24^2 = 624$, so $b_1 = 2.5$ MW... | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[1].parts[1].widget.answer | key -0.5 | correct | recomputed from the printed inputs (script A, B) |
| problems-3 | items[1].parts[1].widget.wrong[0].value | slip value 1.5 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[1].parts[1].widget.wrong[1].value | slip value 3.5 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[1].parts[1].widget.wrong[2].value | slip value -0.26 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[1].parts[1].widget.wrong[3].value | slip value 0.5 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[1].parts[1].feedback.correct | $30b_2 = 45 - 24 \times 2.5 = -15$, so $b_2 = -0.50$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[1].parts[1].feedback.generic | Not quite. Put $b_1 = 2.5$ into the second equation. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[1].parts[1].feedback.byKey.simple | $45/30 = 1.5$ is the slope on temperature alone. Holding sunshine fixed, take $24 \times 2.5$ off first. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[1].parts[1].feedback.byKey.sign | You added $24 \times 2.5$. It moves to the other side: $30b_2 = 45 - 60$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[1].parts[1].feedback.byKey.carried | That uses $b_1 = 2.2$ from a slip in part 1. With 2.5, $b_2 = -0.5$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[1].parts[1].feedback.byKey.no-sign | $45 - 60 = -15$, so $b_2$ is negative: $-0.5$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[1].parts[1].explain.text | On its own, temperature has slope $45/30 = 1.5$, because hot days are sunny days. Holding sunshine fixed, a... | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[1].parts[2].widget.answer | key 52.5 | correct | recomputed from the printed inputs (script A, B) |
| problems-3 | items[1].parts[2].widget.wrong[0].value | slip value 7.5 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[1].parts[2].widget.wrong[1].value | slip value 197.5 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[1].parts[2].widget.wrong[2].value | slip value 68.1 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[1].parts[2].feedback.correct | ESS $= 2.5 \times 88 - 0.5 \times 45 = 197.5$, so SSE $= 250 - 197.5 = 52.5$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[1].parts[2].feedback.generic | Not quite. Find the explained sum, then take it from $S_{yy} = 250$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[1].parts[2].feedback.byKey.sign | You added $0.5 \times 45$. With $b_2 = -0.5$ the temperature term subtracts. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[1].parts[2].feedback.byKey.ess | 197.5 is the explained sum. SSE is what is left of 250. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[1].parts[2].feedback.byKey.carried | That uses $b_1 = 2.2$ and $b_2 = -0.26$, from a slip in part 1. With 2.5 and $-0.5$, SSE is 52.5. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[1].parts[2].explain.text | The fit explains 197.5 of the total 250 and leaves an SSE of 52.5 MWh². The negative $b_2$ makes the temper... | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[1].parts[3].widget.answer | key 2.5 | correct | recomputed from the printed inputs (script A, B) |
| problems-3 | items[1].parts[3].widget.wrong[0].value | slip value 2.1875 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[1].parts[3].widget.wrong[1].value | slip value 2.3864 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[1].parts[3].widget.wrong[2].value | slip value 2.2826 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[1].parts[3].widget.wrong[3].value | slip value 3.2429 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[1].parts[3].feedback.correct | $s^2 = 52.5/(24 - 2 - 1) = 52.5/21 = 2.50$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[1].parts[3].feedback.generic | Not quite. Divide SSE by $n - k - 1$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[1].parts[3].feedback.byKey.by-n | That divides by 24. Three coefficients were fitted, so divide by 21. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[1].parts[3].feedback.byKey.n-2 | $n - 2$ is for one predictor. With two predictors and an intercept, divide by $24 - 3 = 21$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[1].parts[3].feedback.byKey.n-1 | That divides by 23. The residuals lose one degree of freedom for each of the three coefficients. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[1].parts[3].feedback.byKey.carried | That uses SSE $= 68.1$ from a slip in part 3. With 52.5, $s^2 = 2.5$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[1].parts[3].explain.text | Three coefficients were fitted, the intercept and two slopes, so the residuals keep $n - k - 1 = 21$ degree... | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[1].parts[4].widget.answer | key 0.77 | correct | recomputed from the printed inputs (script A, B) |
| problems-3 | items[1].parts[4].widget.wrong[0].value | slip value 0.79 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[1].parts[4].widget.wrong[1].value | slip value 0.76 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[1].parts[4].widget.wrong[2].value | slip value 0.79875 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[1].parts[4].widget.wrong[3].value | slip value 0.780455 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[1].parts[4].feedback.correct | $\bar R^2 = 1 - 2.5/(250/23) = 1 - 0.23 = 0.770$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[1].parts[4].feedback.generic | Not quite. Compare $s^2$ with $S_{yy}/23$, each a variance per degree of freedom. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[1].parts[4].feedback.byKey.plain | 0.79 is the plain $R^2$, $197.5/250$. The adjusted one charges for the two predictors. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[1].parts[4].feedback.byKey.n | That divides $S_{yy}$ by 24. The total has $n - 1 = 23$ degrees of freedom. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[1].parts[4].feedback.byKey.carried | That uses $s^2 = 2.1875$, the divide-by-$n$ slip in part 4. With 2.5 the answer is 0.770. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[1].parts[4].feedback.byKey.carried-n2 | That uses $s^2 = 2.386$, the $n - 2$ slip in part 4. With 2.5 the answer is 0.770. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[1].parts[4].explain.text | Adjusted $R^2$ compares variances, each per degree of freedom: $1 - s^2/(S_{yy}/23) = 0.77$. It equals $1 -... | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[2].prose | A strategist regresses each day's next-5-day return, in %, on two signals over 503 days, with a constant. E... | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[2].parts[0].widget.answer | key 0.03 | correct | recomputed from the printed inputs (script A, B) |
| problems-3 | items[2].parts[0].widget.wrong[0].value | slip value 0.02991 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[2].parts[0].widget.wrong[1].value | slip value 0.09 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[2].parts[0].feedback.correct | $s^2 = 4{,}500/(503 - 2 - 1) = 9$, so $s = 3.00\%$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[2].parts[0].feedback.generic | Not quite. Divide SSE by $n - k - 1$, then take the root. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[2].parts[0].feedback.byKey.by-n | That divides by 503. The fit used three coefficients, so divide by 500. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[2].parts[0].feedback.byKey.no-root | 9 is $s^2$, in %². Take its root. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[2].parts[0].explain.text | Three coefficients were fitted, so the residuals keep $503 - 3 = 500$ degrees of freedom. Then $s^2 = 4{,}5... | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[2].parts[1].widget.answer | key 0.06 | correct | recomputed from the printed inputs (script A, B) |
| problems-3 | items[2].parts[1].widget.wrong[0].value | slip value 0.0012 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[2].parts[1].widget.wrong[1].value | slip value 0.0036 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[2].parts[1].widget.wrong[2].value | slip value 0.18 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[2].parts[1].feedback.correct | $\mathrm{SE} = \sqrt{s^2 \times 0.0004} = 3 \times 0.02 = 0.06$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[2].parts[1].feedback.generic | Not quite. Take the root of $s^2$ times the diagonal entry. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[2].parts[1].feedback.byKey.no-root-c | That is $s \times 0.0004$. The entry multiplies $s^2$, and the error is the root: $3 \times \sqrt{0.0004}$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[2].parts[1].feedback.byKey.s2c | 0.0036 is the variance of the coefficient. Its root is the standard error. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[2].parts[1].feedback.byKey.carried | That uses $s = 9$, the slip in part 1. With $s = 3$, $\mathrm{SE} = 0.06$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[2].parts[1].explain.text | The covariance matrix of the coefficients is $s^2(\mathbf{X}^T\mathbf{X})^{-1}$. Signal A's standard error ... | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[2].parts[2].widget.answer | key 3.5 | correct | recomputed from the printed inputs (script A, B) |
| problems-3 | items[2].parts[2].widget.wrong[0].value | slip value 1.1667 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[2].parts[2].widget.wrong[1].value | slip value 58.33 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[2].parts[2].widget.wrong[2].value | slip value 0.2857 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[2].parts[2].feedback.correct | $t = 0.21/0.06 = 3.5$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[2].parts[2].feedback.generic | Not quite. Divide the coefficient by its standard error. | correct | source S-problems-3 |
| problems-3 | items[2].parts[2].feedback.byKey.carried | That divides by 0.18, from a slip in part 2. With 0.06, $t = 3.5$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[2].parts[2].feedback.byKey.no-root | That divides by the variance 0.0036. Divide by the error, 0.06. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[2].parts[2].feedback.byKey.inverted | That is $0.06/0.21$. The estimate goes on top. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[2].parts[2].explain.text | $t = \hat\beta/\mathrm{SE} = 3.5$, far past the usual cut-off of about 1.96 on 500 degrees of freedom. But ... | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[2].parts[3].widget.answer | key 1.8981 | correct | recomputed from the printed inputs (script A, B) |
| problems-3 | items[2].parts[3].widget.wrong[0].value | slip value 1.0294 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[2].parts[3].widget.wrong[1].value | slip value 2.3597 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[2].parts[3].widget.wrong[2].value | slip value 6.4537 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[2].parts[3].widget.wrong[3].value | slip value 0.6327 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[2].parts[3].widget.wrong[4].value | slip value 1.5652 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[2].parts[3].feedback.correct | The sum is $0.64 + 0.36 + 0.16 + 0.04 = 1.2$, the factor is $\sqrt{3.4} \approx 1.844$, and $3.5/1.844 \app... | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[2].parts[3].feedback.generic | Not quite. Work out the factor for $h = 5$, then divide the naive $t$ by it. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[2].parts[3].feedback.byKey.no-root | You divided by 3.4. The factor is its root, about 1.844. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[2].parts[3].feedback.byKey.no-two | You left out the 2. The factor is $\sqrt{1 + 2 \times 1.2}$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[2].parts[3].feedback.byKey.times | The naive $t$ is too big, so divide by the factor. | correct | source S-problems-3 |
| problems-3 | items[2].parts[3].feedback.byKey.carried | That starts from $t = 1.17$, a slip in part 3. From 3.5 the honest $t$ is about 1.90. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[2].parts[3].feedback.byKey.root-h | You divided by $\sqrt 5$. The factor is $\sqrt{1 + 2 \times 1.2} = \sqrt{3.4}$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[2].parts[3].explain.text | Overlap makes neighbouring residuals share news, so the naive error is too small by a factor of about 1.844... | correct | simulated on two fresh seeds, n = 503, h = 5, two signals: HAC(5) rejects a true zero 0.09 to 0.10 of the time, HAC(10) 0.08 (script part C) |
| problems-3 | items[2].parts[4].widget.options[0].text | Not significant at 5%: the naive $t$ counted overlapping returns as independent | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[2].parts[4].widget.options[1].text | Signal A is significant, since the summary prints $t = 3.5$ | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[2].parts[4].widget.options[1].why | That $t$ treats 503 overlapping returns as independent. Corrected for overlap it is about 1.90, below 1.96. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[2].parts[4].widget.options[2].text | Signal A has no effect on returns | correct | source S-problems-3 |
| problems-3 | items[2].parts[4].widget.options[2].why | Not significant is not zero. The data are consistent with an effect but cannot rule out none. | correct | source S-problems-3 |
| problems-3 | items[2].parts[4].widget.options[3].text | Refit with HC1 errors, which fix overlapping windows | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[2].parts[4].widget.options[3].why | HC1 allows for changing variance only. Overlap is autocorrelation, which needs HAC errors with lags. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[2].parts[4].feedback.correct | $1.90 < 1.96$: after the overlap correction the signal no longer clears 5%. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[2].parts[4].feedback.generic | Not quite. Compare the honest $t$ with about 1.96. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[2].parts[4].explain.text | The summary's $t$ and $p$ assume independent residuals, which overlapping windows break. With the honest $t... | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[3].prose | A bond fund regresses its weekly return $y$, in %, on the week's change in the 10-year gilt yield $x_1$ and... | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[3].parts[0].widget.answer | key -0.006 | correct | recomputed from the printed inputs (script A, B) |
| problems-3 | items[3].parts[0].widget.wrong[0].value | slip value -0.009 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[3].parts[0].widget.wrong[1].value | slip value -0.0065 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[3].parts[0].widget.wrong[2].value | slip value 0.007 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[3].parts[0].widget.wrong[3].value | slip value 0.006 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[3].parts[0].feedback.correct | $0.05 - 0.08 \times 10 - 0.03 \times (-5) = 0.05 - 0.80 + 0.15 = -0.60\%$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[3].parts[0].feedback.generic | Not quite. Multiply each slope by its own change, minding the fall in spreads. | correct | source S-problems-3 |
| problems-3 | items[3].parts[0].feedback.byKey.spread-sign | Spreads fell, so $x_2 = -5$ and $-0.03 \times (-5) = +0.15$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[3].parts[0].feedback.byKey.no-intercept | You left out the intercept, 0.05. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[3].parts[0].feedback.byKey.all-signs | The slopes carry minus signs: a rise in yields costs the fund, $-0.08 \times 10 = -0.80$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[3].parts[0].feedback.byKey.no-sign | The yield rise costs more than the spreads give back, so the prediction is negative: $-0.60\%$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[3].parts[0].explain.text | Each slope multiplies its own change, holding the other fixed. The yield rise costs 0.80%, the tighter spre... | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[3].parts[1].widget.answer | key -0.003 | correct | recomputed from the printed inputs (script A, B) |
| problems-3 | items[3].parts[1].widget.wrong[0].value | slip value 0.003 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[3].parts[1].widget.wrong[1].value | slip value 0 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[3].parts[1].widget.wrong[2].value | slip value -0.0025 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[3].parts[1].feedback.correct | $e_8 = -0.90 - (-0.60) = -0.30\%$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[3].parts[1].feedback.generic | Not quite. A residual is actual minus fitted. | correct | source S-problems-3 |
| problems-3 | items[3].parts[1].feedback.byKey.flipped | That is fitted minus actual. The residual is $-0.90 - (-0.60)$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[3].parts[1].feedback.byKey.carried | That uses $-0.90\%$, the spread-sign slip of part 1, as the prediction. With $-0.60\%$ the residual is $-0.... | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[3].parts[1].feedback.byKey.no-intercept | That uses $-0.65\%$, the prediction without the intercept. With $-0.60\%$ the residual is $-0.30\%$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[3].parts[1].explain.text | Actual minus fitted: the fund lost 0.30% more than the model said. The eight residuals now add to 0, as the... | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[3].parts[2].widget.answer | key 0.2222 | correct | recomputed from the printed inputs (script A, B) |
| problems-3 | items[3].parts[2].widget.wrong[0].value | slip value 0.2778 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[3].parts[2].widget.wrong[1].value | slip value 0.963 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[3].parts[2].widget.wrong[2].value | slip value 0.3111 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[3].parts[2].widget.wrong[3].value | slip value 4.5 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[3].parts[2].feedback.correct | The top gains $(-0.30 + 0.25)^2 = 0.0025$ and the bottom $0.09$, so $d = 0.09/0.405 \approx 0.22$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[3].parts[2].feedback.generic | Not quite. Add week 8's change to the top and its square to the bottom. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[3].parts[2].feedback.byKey.no-week-8 | That is $0.0875/0.315$, the first seven weeks only. Week 8 adds 0.0025 on top and 0.09 below. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[3].parts[2].feedback.byKey.flipped | That uses $e_8 = +0.30$, the sign slip of part 2. With $-0.30$ the change from week 7 is only $-0.05$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[3].parts[2].feedback.byKey.fitted | That uses $-0.60$, the fitted value, as the residual. Week 8's residual is $-0.30$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[3].parts[2].feedback.byKey.inverted | That is the sum of squares over the squared changes. $d$ has the changes on top. | correct | source S-problems-3 |
| problems-3 | items[3].parts[2].explain.text | Week 8 adds one change, $(e_8 - e_7)^2 = 0.0025$, and one square, $e_8^2 = 0.09$. So $d = 0.09/0.405 \appro... | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[3].parts[3].widget.answer | key 0.8889 | correct | recomputed from the printed inputs (script A, B) |
| problems-3 | items[3].parts[3].widget.wrong[0].value | slip value 0.1111 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[3].parts[3].widget.wrong[1].value | slip value 0.7778 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[3].parts[3].widget.wrong[2].value | slip value 0.8611 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[3].parts[3].widget.wrong[3].value | slip value 0.5185 | correct | recomputed from the printed inputs; slip reproduced from the mistake its line names (script A, B) |
| problems-3 | items[3].parts[3].feedback.correct | $\hat\rho \approx 1 - d/2 = 1 - 0.11 = 0.89$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[3].parts[3].feedback.generic | Not quite. Solve $d = 2(1 - \hat\rho)$ for $\hat\rho$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[3].parts[3].feedback.byKey.half | 0.11 is $d/2$. Take it from 1. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[3].parts[3].feedback.byKey.no-two | That is $1 - d$. Halve $d$ first: $1 - 0.11$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[3].parts[3].feedback.byKey.carried | That uses $d = 0.278$, the week-7 slip of part 3. With 0.22, $\hat\rho \approx 0.89$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[3].parts[3].feedback.byKey.carried-flip | That uses $d = 0.963$, from the sign slip. With 0.22, $\hat\rho \approx 0.89$. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[3].parts[3].explain.text | Halve $d$ and take it from 1, which gives $\hat\rho \approx 0.89$. With only 8 weeks the rule is rough: the... | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[3].parts[4].widget.options[0].text | HAC errors, `cov_type="HAC"` with some lags, which allow for residuals that echo from week to week | correct | source S-problems-3 |
| problems-3 | items[3].parts[4].widget.options[1].text | HC1 errors, `cov_type="HC1"`, which allow for a funnel | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[3].parts[4].widget.options[1].why | HC1 corrects for changing variance. These residuals are autocorrelated, which HC1 ignores. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[3].parts[4].widget.options[2].text | The usual errors, since the residuals add to 0 | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[3].parts[4].widget.options[2].why | Residuals of a fit with an intercept always add to 0. That says nothing about their order. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[3].parts[4].widget.options[3].text | The usual errors, since positive autocorrelation makes them too large and so cautious | correct | source S-problems-3 |
| problems-3 | items[3].parts[4].widget.options[3].why | With residuals and predictors that both echo, the usual errors are too small: 8 echoing weeks hold less new... | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[3].parts[4].feedback.correct | $\hat\rho \approx 0.89$ is strong autocorrelation, which HAC errors are built for. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[3].parts[4].feedback.generic | Not quite. Ask which assumption $d \approx 0.22$ breaks. | correct | figures re-run at printed precision (script A, B); source S-problems-3 |
| problems-3 | items[3].parts[4].explain.text | A Durbin-Watson near 0 says neighbouring residuals move together, so the errors are not independent. HAC er... | correct | figures re-run at printed precision (script A, B); source S-problems-3 |

Rows: 3891. correct 3885, imprecise 3, wrong 3.
