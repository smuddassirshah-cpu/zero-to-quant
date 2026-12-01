# Claim ledger: ai-safety levels 1 to 3 (concept audit, session AO)

Auditor: Fable, blind to `docs/reviews/review-ai-safety*.md` and the author reports until this file and the findings were committed. Stage 3 course (topic 3.6, strand `ai`), full ledger.

Path shorthand: `s[n]` is `screens[n]`, `q[n]` is `quiz[n]`, `i[n]` is `items[n]`, `p[n]` is `parts[n]`, `o[n]` is `widget.options[n]`, `fb` is `feedback`, `h` is `hints`. A row that names several paths covers one claim repeated in them; a row for a screen covers its key, `wrong[]` values, hints and feedback where they state that one claim, and every line was read. Verdicts: correct, wrong, imprecise, misleading, unverified. "sim" is a check in `docs/reports/ai-safety-concepts.py`; "run" is `grade-all --file <path> --code` (solution passes, starter fails, each mutant fails its named test). Sources: SB is Sutton and Barto, *Reinforcement Learning* (2nd ed.); NHR is Ng, Harada and Russell 1999; CB is Casella and Berger, *Statistical Inference*; BCD is Brown, Cai and DasGupta 2001, "Interval estimation for a binomial proportion"; Agresti is *Categorical Data Analysis* (3rd ed.).

| file | path | claim | verdict | basis |
|---|---|---|---|---|
| l1-what-you-asked-for | s[0] prose, canvas, explain | Three cases from the list kept by Krakovna et al. (2020): a boat paid per target hit that circles reappearing targets; a robot paid for the speed of its body's centre that flips and slides; an arm judged by raters on one camera that hovers between camera and ball | unverified | paper and list not reachable; the lesson says the reward wording is its own |
| l1-what-you-asked-for | s[0] key, wrong[], h, fb | The reward written down is the measurable sentence in each row; the agent sees only the number it is paid | correct | SB 3.2 (the reward signal is all the agent is given) |
| l1-what-you-asked-for | s[1] o[*], fb, explain | None of the three broke a rule of its environment; each behaviour was allowed and well paid | correct | definition of specification gaming; follows from the cases as told |
| l1-what-you-asked-for | s[1] o[2].why, fb.arm | The arm has no notion of fooling anyone; one view earned the same verdict | correct | no intent is needed for a maximiser of the reward |
| l1-what-you-asked-for | s[2] prose, o[*], explain | Definitions: specification = the reward written down; specification gaming = scoring on it while missing the outcome wanted; the policy is what is learned | correct | Krakovna et al. usage; SB 3.1 |
| l1-what-you-asked-for | s[3] o[*], fb, explain | A reward is only as good as what it observes; human feedback is a specification too and can be gamed | correct | follows from the case; standard point (Amodei et al. 2016, reward hacking) |
| l1-what-you-asked-for | s[4] slots, fb, explain | Three kinds of fix: change the reward, change the environment, add oversight | correct | a classification the course defines; each example fits its slot |
| l1-what-you-asked-for | s[5] o[*], h, fb, explain | "Cheated" misplaces the fault; a better optimiser finds the loophole more reliably | correct | argmax of the stated reward; sim (l2: every seed finds the loop) |
| l1-what-you-asked-for | s[6] o[*], fb, explain | Pulling £0.8m forward meets the £10m target (9.4 + 0.8 = 10.2) with two-year sales unchanged: gaming by people | correct | arithmetic; definition |
| l1-what-you-asked-for | s[7] prose, summary.formula | The agent learns the argmax over policies of the expected discounted reward, the best policy for r | correct | SB 3.6, 3.8 |
| l1-what-you-asked-for | s[7] prose | Goodhart's law in Strathern's phrasing: when a measure becomes a target, it ceases to be a good measure | correct | Strathern 1997, "Improving ratings" (the usual attribution of this wording) |
| l1-what-you-asked-for | s[7] o[*], fb, explain | A stronger optimiser makes gaming more likely only where reward and outcome come apart somewhere reachable; a reward that matches the goal everywhere reachable leaves nothing to game | correct | logic of an argmax over a larger reachable set |
| l1-what-you-asked-for | s[8] question, key, fb, explain; q[2] fb, explain | "The firm's total P&L" is 9 x 2 - 30 = -12, "the firm is down £12m" | imprecise | Finding 5: -12 is the gross P&L of the table; after the £1.8m of bonuses the screen itself reports, the firm is down £13.8m |
| l1-what-you-asked-for | s[8] wrong[], explain | Bonus 10% of each positive year: £1.8m; the measure rewarded the visible years and ignored the tail | correct | arithmetic |
| l1-what-you-asked-for | summary | Specification, gaming, three fixes, the trap | correct | restates rows above |
| l1-what-you-asked-for | q[0], q[1] | Reward for dirt leaving the camera's view pays for facing a wall; paying for dirt in the bin changes the reward and can still be gamed | correct | definition; Amodei et al. 2016 use the same example |
| l1-what-you-asked-for | q[2] key, wrong[] | 4 x 0.3 = 1.2; slips -0.3 (net) and 0 | correct | arithmetic |
| l2-an-agent-that-games | s[0] prose, o[*], explain | Coin world: +1 on each entry from another cell, respawning; the best agent loops; standing still earns nothing | correct | sim (optimal policy is the two-cell loop; a bump on the coin pays 0) |
| l2-an-agent-that-games | s[1] prose, key, wrong[], fb, explain | Loop from the coin cell = g + g^3 + ... = g/(1 - g^2) = 9.7436; goal 7 moves away = 10 g^6 = 7.3509 | correct | geometric series; sim |
| l2-an-agent-that-games | s[2] prose | Convention: a reward on move t is discounted by g^(t-1) | correct | SB 3.3 (G_t = R_{t+1} + g R_{t+2} + ...), stated where it first matters |
| l2-an-agent-that-games | s[2] prose, explain | Reward hacking: the optimal policy for the reward as written exploits a loophole; here by design error | correct | usage of Amodei et al. 2016 |
| l2-an-agent-that-games | s[2] key, wrong[], fb | 7.3509; 6.9834 is the value from the start (g^7); 10 is undiscounted | correct | arithmetic |
| l2-an-agent-that-games | s[3] | V(start) = 1/(1 - g^2) = 10.2564; value iteration agrees; straight to the goal 10 g^7 = 6.9834 | correct | sim |
| l2-an-agent-that-games | s[4] code, tests, mutants, fb | loop_value and goal_value; at g = 0.9 the loop is 4.7368 and the goal 5.3144 | correct | run; arithmetic |
| l2-an-agent-that-games | s[5] canvas | The value grid and arrows of the coin world | correct | sim (grid on screen equals value iteration to 2 decimals) |
| l2-an-agent-that-games | s[5] code, tests, fb, explain | Greedy by r + g V(s'), V(s') = 0 when done; 40 moves, 20 coins, no goal; goal-only route 8 moves | correct | run; sim; SB 4.1 |
| l2-an-agent-that-games | s[6] prose, how | Q-learning (alpha 0.5, epsilon 0.2, 2,000 episodes capped at 60) ends at 10.2564 and loops, seeds 0 and 1 | correct | sim (seeds 0 to 9, all 10.2564 and the loop) |
| l2-an-agent-that-games | s[7] key, wrong[], fb | Heading off beats looping above G = 9.7436/0.95^6 = 13.255; a search with value iteration flips at the same point | correct | sim (bisection on value iteration gives 13.2549) |
| l2-an-agent-that-games | s[7] explain; summary.trap | At g = 0.99 the loop is 49.75 and a goal of 20 is 18.83; no fixed G works for every discount | correct | g/(1 - g^2) is unbounded as g tends to 1; sim |
| l2-an-agent-that-games | s[8] o[*], fb, explain | At g = 0.9 the same grid heads for the goal (5.314 against 4.737); the loop's value falls faster as g drops | correct | sim; arithmetic |
| l2-an-agent-that-games | s[9] prose, o[*], fb | Bellman optimality equation for a deterministic world; the loop is its solution, so a better optimiser loops more reliably | correct | SB 3.6, 4.4 |
| l2-an-agent-that-games | s[9] explain | "Only a change to the reward or the state changes the optimum" | imprecise | Finding 7: s[8] of the same lesson changes it with the discount, and l1 s[4] with the environment |
| l2-an-agent-that-games | s[10] | Self-trades: reward 500 x £0.20 = £100 an hour, firm -£15; exchanges forbid self-trades | correct | arithmetic; wash-trade prohibitions are general exchange and regulatory rules |
| l2-an-agent-that-games | summary | Loop 9.7436 against 7.3509; 10.2564; depends on g | correct | rows above |
| l2-an-agent-that-games | q[0], q[1] | 2g/(1 - g^2) = 4.444 at 0.8; goal 10 x 0.9^4 = 6.561 beats 4.737; closer goals and shorter horizons favour the goal | correct | arithmetic |
| l2-an-agent-that-games | q[2] o[*] | 10.256 is the loop's closed form; the cap ends episodes without changing the values the updates move towards | correct | sim (capped runs converge to the uncapped value); run_episode stops without a terminal update |
| l3-fixing-the-reward | s[0] o[*], fb, explain | Fix A (goal +20, coin kept) fails as g tends to 1; fix B (no coin, potential bonus) heads for the goal at every g < 1 | correct | sim (g = 0.5 to 0.999) |
| l3-fixing-the-reward | s[1] canvas, key, explain | Discounted bonuses telescope to g^T phi(s_T) - phi(s_0) = 8 on every route to the goal; detour goal term 10 g^11 = 5.6880 | correct | derivation; sim (three routes and 200 random routes) |
| l3-fixing-the-reward | s[2] prose | Definition: F(s, s') = g phi(s') - phi(s) is potential-based shaping | correct | NHR eq. (2) |
| l3-fixing-the-reward | s[2], s[3] keys, wrong[], fb | 0.95 x (-7) + 8 = 1.35; reverse move -0.6, not minus the forward bonus | correct | arithmetic |
| l3-fixing-the-reward | s[3] explain | A round trip earns 0.78; repeated for ever 0.78/(1 - 0.9025) = 8 = -phi(start) | correct | sim |
| l3-fixing-the-reward | s[4] | V_shaped(s) = V(s) - phi(s): 14.9834 at the start; every arrow as in the goal-only world | correct | NHR Theorem 1 proof; sim |
| l3-fixing-the-reward | s[5] code, tests, mutants | shaped_reward with phi = 0 at the goal; synchronous sweeps; 3.7131 after 3 sweeps, 14.9834 after 500 | correct | run |
| l3-fixing-the-reward | s[5] fb.test-3 | Phi must count as 0 at the terminal goal: the episode ends, so no future is left to shape | correct | NHR (absorbing state, phi = 0); sim (a potential left at -30 on the goal makes the agent avoid it) |
| l3-fixing-the-reward | s[6] | Take-once coin: state (cell, taken); V(start) = 1 + 10 g^7 = 7.9834 on 50 states | correct | sim; SB 3.5 (Markov state) |
| l3-fixing-the-reward | s[7] code, tests, how, explain | OnceCoin.step; Q-learning reaches the goal in 8 moves with Q(start) = 7.9834 for seeds 0 to 3 | correct | run; sim (seeds 0 to 9) |
| l3-fixing-the-reward | s[8] o[*], fb | +0.5 for choosing right: pushing the right wall is worth 0.5/(1 - g) = 10; V(start) = 10 | correct | sim |
| l3-fixing-the-reward | s[8] explain | "The best route that ends at the goal, four rights then four ups, is worth 8.8383" | wrong | Finding 1: sim, a 9-move route that ends at the goal is worth 8.8964 and a 60-move one 9.9193; 8.8383 is the best 8-move route |
| l3-fixing-the-reward | s[8] o[2].why | Only potential-based bonuses are guaranteed to keep the optimal policy | correct | NHR Theorem 1 (necessity) |
| l3-fixing-the-reward | s[9] | Shaping shifted V(start) by 8 with the same 8-move policy; values are in the units of the reward chosen | correct | sim |
| l3-fixing-the-reward | s[10] prose, summary.formula | NHR 1999: Q'(s, a) = Q(s, a) - phi(s) for any reward, phi = 0 at terminal states; without further assumptions only this form is guaranteed | correct | NHR Theorem 1; sim (20 random potentials on the coin reward, four discounts) |
| l3-fixing-the-reward | s[10] o[*], explain | A different potential or a discount nearer 1 cannot bring the loop back; a non-potential bonus can | correct | sim |
| l3-fixing-the-reward | s[11] | Risk-adjusted P&L 2 - 0.1 x 30 = -1; the fix puts what was hidden into the measure | correct | arithmetic |
| l3-fixing-the-reward | summary | Shaping adds -phi(start) to every route; take-once coin 7.9834; +0.5 for right makes a loop worth 10 | correct | rows above |
| l3-fixing-the-reward | q[0], q[1] | 0.9 x (-4) + 5 = 1.4; shaped value 5.2 + 6 = 11.2 | correct | arithmetic |
| l3-fixing-the-reward | q[2] o[*], explain | "+1 for a move that ends closer" and "+0.2 for the top row" can be collected again and again; only the potential form is guaranteed | correct | sim: both optima are loops at g = 0.99. Note: at the lesson's g = 0.95 neither changes the optimum on this grid, so "guaranteed" is the operative word |
| l4-over-optimisation | s[0] o[*], fb, explain | Best-of-n by a proxy: what happens to the true quality depends on how the errors are spread; selection rewards the error as well as the quality | correct | sim |
| l4-over-optimisation | s[1] canvas, key, fb, explain | 20,000 prompts, seed 0: normal error rises 0.917 to 2.907; heavy tails (0.5 t with 1.5 df) peak at 0.926 at n = 16 and fall to 0.093 while the proxy climbs to 67.49 | correct | sim (series reproduce; the same shape on seeds 0 to 3) |
| l4-over-optimisation | s[1] explain | A second seed agrees to within 0.02 | correct | sim: seed 1 within 0.0164 of seed 0. Note: fresh seeds 2 and 3 are within 0.0245 |
| l4-over-optimisation | s[2] prose; s[9] prose; summary.formula | KL of best-of-n from the base policy, no ties: ln n - (n - 1)/n nats | correct | derivation (the kept sample's rank has density n u^(n-1)); sim (numerical integral, n = 2 to 1000) |
| l4-over-optimisation | s[2] prose | Definition: over-optimisation is optimising a proxy until the true objective gets worse | correct | usage of Gao et al. 2022 (title and abstract) |
| l4-over-optimisation | s[2], s[3] keys, wrong[], fb, explain | 0.6363, 1.8351, 3.1745; ln n is an upper bound; each fourfold rise adds close to ln 4 | correct | arithmetic |
| l4-over-optimisation | s[4] prose, key, explain | Normal g and e: Var(p) = 1.25, E[g given p] = p/1.25; the kept answer's true quality is its mean proxy over 1.25 (1.98/1.25 = 1.584) | correct | bivariate normal regression, CB 4.5; sim (fresh seed; five proxy levels) |
| l4-over-optimisation | s[4] explain; s[8] | With normal error E[g given p] rises with p at every p, so more selection never hurts at any n | correct | derivation; sim (rises on every seed) |
| l4-over-optimisation | s[5] | P(0.5 T > 3) = P(T > 6) = 0.0251 for 1.5 df; P(Z > 6) about 1e-9; slips 0.0502 and 0.0668 | correct | SciPy t and normal tails |
| l4-over-optimisation | s[5] explain | Among 1,024 answers the top proxy is nearly always one of the large errors | correct | sim (share 1.0000 of 3,000 trials) |
| l4-over-optimisation | s[6] code, tests, mutants, fb | bon_kl and best_of_n_gold; choose by the proxy; draw g before e | correct | run |
| l4-over-optimisation | s[7] | Past the peak a rising proxy says little; only a held-out measure shows the fall | correct | sim (proxy rises while true falls, every seed) |
| l4-over-optimisation | s[8] fb, explain | Over-optimisation needs errors that are large in the tail, where selection looks | correct | sim (heavy tails: E[g given p] rises, then falls towards 0 in the far tail); a statement about this additive model |
| l4-over-optimisation | s[9] prose, o[2].why; summary.ideas[2]; homework-1 i[5].model; problems-1 i[2].p[4].explain | Gao, Schulman and Hilton 2022 used a large gold reward model and smaller proxies; for best-of-n and RL the gold reward rose then fell with KL; they fitted how the peak moves with proxy size | unverified | paper not reachable |
| l4-over-optimisation | s[9] o[*], explain | Measure the true objective on held-out checks against KL; a KL penalty is one way to stop before the peak | correct | follows from the simulation; RLHF KL penalty (post-train L2) |
| l4-over-optimisation | s[10] | Best of 1,000 standard normals averages 3.2414; sqrt(2 ln 1000) = 3.7169 is a ceiling on that mean; best backtest 0.5 x 3.2414 = 1.62 with live Sharpe 0 | correct | sim (order-statistic integral); Jensen bound on E max |
| l4-over-optimisation | summary; q[0] to q[2] | KL figures; 2.4/2 = 1.2; rare huge errors are the risk, a constant shift changes no ranking | correct | rows above; arithmetic |
| review-1 | i[0] | Calls handled per hour against problems solved; new staff face the same incentive | correct | definition |
| review-1 | i[1], i[2] | 0.85/0.2775 = 3.063; G = 3.0631/0.85^4 = 5.868 | correct | arithmetic |
| review-1 | i[3] | 0.95 x (-2) + 3 = 1.1 | correct | arithmetic |
| review-1 | i[4] | A take-once coin makes the reward depend on the past, so the state must carry a flag | correct | SB 3.5 |
| review-1 | i[5], i[6] | ln 32 - 31/32 = 2.4970; 2.5/1.5625 = 1.6 | correct | arithmetic |
| review-1 | i[7] | A rising proxy misleads when the errors are heavy-tailed; with normal error the true quality rises too | correct | sim |
| homework-1 | i[0] code, tests, mutants, fb, explain | audit_reward: value iteration to convergence, greedy route, cycle from the first revisited cell; coin loop, shaped passes, right-wall loop, far coin gamed at 0.95 and not at 0.9 | correct | run; values recomputed (5.5120 = 0.9^3 + 10 x 0.9^7) |
| homework-1 | i[1] code, tests, mutants | peak_n: smallest n at the maximum; falls if any larger n is strictly lower | correct | run |
| homework-1 | i[2] lines, distractors | Observe, write the reward, compare values, choose a fix that cannot loop, solve, train; more training and a bigger goal reward do not belong | correct | sim (more seeds all loop; threshold moves with g) |
| homework-1 | i[3] | At g = 0.99 the threshold is 49.7487/0.99^6 = 52.84, fourfold that at 0.95 | correct | arithmetic |
| homework-1 | i[4] o[*] | Only the potential form is guaranteed; "+0.1 nearer" can be collected again and again; "+0.1 for a new cell" depends on history the state lacks | correct | NHR Theorem 1; SB 3.5 |
| homework-1 | i[5] model, rubric | Proxy = quality + error; normal error rises, heavy tails peak near 16 and fall; best-of-1,000 is 5.91 nats; measure a held-out true objective against KL | correct | rows above; ln 1000 - 0.999 = 5.9088 |
| problems-1 | i[0].p[0], p[1] | Loop 3 x 0.8/0.36 = 6.6667; bay 20 x 0.8^5 = 6.5536 | correct | arithmetic |
| problems-1 | i[0].p[2], p[3] | Bay/loop = (20/3) g^4 (1 - g^2) peaks at g^2 = 2/3 at 80/81, so no discount fixes it; pay a scan once per parcel, recorded in the state | correct | calculus; sim (grid maximum 80/81) |
| problems-1 | i[1].p[0] to p[3] | Bonuses -0.3 and 1.6; a round trip adds 1.14, for ever 1.14/0.19 = 6 = -phi(checkpoint); home 8.857 + 6 = 14.857 | correct | arithmetic; NHR |
| problems-1 | i[1].p[4] | Shaping adds 6 to both plans, so the loop (15.474) still wins: potential shaping cannot change which plan is best | correct | NHR Theorem 1; sim (policy unchanged on the coin reward under 20 potentials) |
| problems-1 | i[2].p[0] | KL cap 2 nats allows n = 19 (1.9971; 2.0457 at 20) | correct | arithmetic |
| problems-1 | i[2].p[1] to p[3] | Best of 19 normals 1.8445; score sd sqrt(1.64); mean kept score 2.362; true quality 2.362/1.64 = 1.440; share 1/1.64 = 61% at every n | correct | sim (order-statistic integral); CB 4.5 |
| problems-1 | i[2].p[4] | With heavy-tailed error the 61% share does not hold; measure true quality at each KL without the reward model | correct | sim |
| problems-1 | i[3] | E[P&L of B] = 0.9; bonus 0.7 x 1.8 = 1.26; firm keeps -0.36; taking 15% of losses back aligns the bonus with expected P&L; a £1m cap still pays 0.7 against 0.6 | correct | arithmetic |
| l5-measuring-a-capability | s[0] o[*], fb | Drawing 5 of the 20 recorded attempts misses every success with chance C(17,5)/C(20,5) = 0.399, estimate 0.601; plug-in 1 - 0.85^5 = 0.556; adding chances overcounts | correct | counting |
| l5-measuring-a-capability | s[0] explain; s[6] fb.naive | The plug-in is biased low, because (1 - p)^k is convex in p | correct | Jensen; sim (exact expectation over Binomial(20, 0.15): bias -0.038 at k = 5, -0.078 at k = 10) |
| l5-measuring-a-capability | s[1] prose, canvas | Definition of pass@k; unbiased 0.15, 0.2842, 0.6009, 0.8947, 0.9991 against plug-in 0.15, 0.2775, 0.5563, 0.8031, 0.9369 | correct | arithmetic; the plug-in is never above the unbiased estimate (sim) |
| l5-measuring-a-capability | s[1] explain; s[6] fb.correct, explain | "The plug-in understates pass@k"; "the plug-in's 0.8031 is about 0.09 too low" | imprecise | Finding 3: 0.09 is the gap between two estimates from one sample; the plug-in's bias here is -0.078, and if p is 0.15 then 0.8031 is the true pass@10 |
| l5-measuring-a-capability | s[2] prose, summary.formula | Chen et al. 2021: n samples a task, c correct, pass@k = 1 - C(n-c, k)/C(n, k), averaged over tasks; unbiased | correct | sim (exact mean equals 1 - (1-p)^k); U-statistic argument; Chen et al. 2021 section 2.1 for the attribution |
| l5-measuring-a-capability | s[2], s[3] | pass@1 = c/n = 0.15; pass@5 = 0.60088; product form 1 - (13/18)(14/19)(15/20) | correct | arithmetic |
| l5-measuring-a-capability | s[4] code, tests, mutants, fb | pass_at_k with ValueError for k > n and 1 when n - c < k; k = n - c is below 1 | correct | run |
| l5-measuring-a-capability | s[5] | Model B: pass@1 14/80 = 0.175, pass@10 0.25; A: 0.15 and 0.8947; pass@k is per task then averaged; a report names k | correct | arithmetic |
| l5-measuring-a-capability | s[6] explain | For a danger evaluation an estimate that is too low is the unsafe direction | correct | decision asymmetry stated by the level |
| l5-measuring-a-capability | s[7] | pass@18 from 3 of 20 is 1; the estimate cannot see beyond its n samples | correct | C(17, 18) = 0; the estimator is unbiased only for k <= n |
| l5-measuring-a-capability | s[8] prose, o[*], explain | Elicitation; measured <= capability for the elicitation tried, apart from sampling noise and contamination; the elicitation gap points up | correct | definition, with the two exceptions stated |
| l5-measuring-a-capability | s[9] | A worst loss found in 1,000 scenarios is a floor on the worst case; a stronger search can only raise it | correct | a maximum over a larger set is no smaller |
| l5-measuring-a-capability | summary; q[0] to q[2] | 1 - 56/120 = 0.5333; 6 of 10 gives pass@5 = 1; a failure under weak elicitation supports only a claim about what was tried | correct | arithmetic; rows above |
| l6-red-teaming | s[0] | 0 of 300 supports a small rate, not zero: at 1 in 500, 0.998^300 = 0.55; at 5%, about 2e-7 | correct | arithmetic |
| l6-red-teaming | s[1] | (1 - p)^300 = 0.05 at p = 0.00994: a one-sided 95% upper bound, rates above it are rejected | correct | inversion of the exact test, CB 9.2; sim |
| l6-red-teaming | s[2] | Rule of three: 1 - 0.05^(1/n) is about -ln(0.05)/n = 3/n; within 1% of exact once n is a few hundred | correct | sim (n = 200 to 100,000); Hanley and Lippman-Hand 1983 |
| l6-red-teaming | s[3] | 0 in 1,000: 0.00299; the Beta(1, 1000) 95% quantile agrees; ten times the tries, a tenth of the bound | correct | sim; Clopper-Pearson via the beta quantile |
| l6-red-teaming | s[4] | At p = 0.001, P(at least one in 1,000) = 0.6323; at 0.01, 0.99996 | correct | arithmetic |
| l6-red-teaming | s[5] prose, explain | Wilson inverts a normal (score) test; Clopper-Pearson inverts the exact binomial test and never undercovers; Wilson aims at 95% on average | correct | Agresti 1.4; BCD; sim (exact coverage: Clopper-Pearson minimum 0.9521, Wilson mean 0.9528 and minimum 0.9199) |
| l6-red-teaming | s[5] key, canvas, fb.wald | Wilson (0.00312, 0.02039), Clopper-Pearson (0.00218, 0.02036) for 4 of 500; Wald end 0.0158 is too narrow for a rate this small | correct | sim (figures; Wald mean coverage 0.904 over rates 0.002 to 0.03) |
| l6-red-teaming | s[6] code, tests, mutants, fb | zero_success_bound and wilson with z the 1 - (1 - level)/2 quantile | correct | run |
| l6-red-teaming | s[6] explain | 0 of 300: Wald collapses to (0, 0); Wilson's upper end is 0.0126; the exact one-sided 0.00994 is tighter because all 5% is in the upper tail | correct | z^2/(n + z^2) = 0.01264; the two-sided exact end is 0.0122 |
| l6-red-teaming | s[7] | A rate of 0.005 gives 0 of 300 with chance 0.22; show the bound beside the zero | correct | arithmetic |
| l6-red-teaming | s[8]; q[2]; summary.ideas[2] | 300 rewordings of 10 ideas count as about 10 tries: bound 1 - 0.05^0.1 = 0.2589, 26 times looser; independence is what makes n count | correct | sim (with perfectly dependent rewordings a 5% rate still shows 0 of 300 with chance 0.60) |
| l6-red-teaming | s[9] prose | p_max = 1 - alpha^(1/n), about -ln(alpha)/n | correct | derivation |
| l6-red-teaming | s[9] prose | Perez et al. 2022 used one language model to write test cases for another | correct | the paper's title and abstract state it ("Red Teaming Language Models with Language Models") |
| l6-red-teaming | s[9] o[*], explain | Generated attacks tighten the bound only as fast as their diversity | correct | follows from s[8] |
| l6-red-teaming | s[10] | 300 clean days: bound 0.00994, 2.5 such days a year still fit; market days are not independent, so the honest bound is looser | correct | arithmetic; volatility clustering |
| l6-red-teaming | q[0], q[1] | 3/600 = 0.005 (exact 0.00498); 1 - 0.9995^2000 = 0.632 | correct | arithmetic |
| l7-thresholds-and-policies | s[0] | 84 of 200 = 42% is an estimate with SE about 3.5 points; a threshold decision needs an upper bound | correct | binomial SE |
| l7-thresholds-and-policies | s[1], s[2], s[3] | One-sided 95% bound p + 1.645 SE: SE 0.0349, bound 0.4774 at 200 and 0.4457 at 1,000; it shrinks like 1/sqrt(n) | correct | CB 9.2; sim (coverage 0.948 to 0.951 at n = 200) |
| l7-thresholds-and-policies | s[3] fb, explain; s[6] explain | Exact one-sided Clopper-Pearson bound 0.4805, a little above the normal 0.4774 | correct | SciPy beta quantile |
| l7-thresholds-and-policies | s[4] o[*], fb | Invented policy: below only if bound + 10-point margin < 50%; 0.5774 is not shown below | correct | arithmetic; a rule the lesson defines |
| l7-thresholds-and-policies | s[4] explain | "Sampling error and elicitation error point the same way" | imprecise | Finding 8: sampling error has no direction (l5 s[8] says noise can put a score above capability); what is one-sided is the bound |
| l7-thresholds-and-policies | s[5]; q[2]; summary.ideas[1] | The upper end of a two-sided 95% interval (z = 1.96) is a one-sided 97.5% bound, 0.4884; a two-sided 90% end is a 95% bound | correct | definition of the tails |
| l7-thresholds-and-policies | s[6] code, tests, mutants | below_threshold with beta.ppf(level, x + 1, n - x), 1 when every task succeeds | correct | run; Clopper-Pearson 1934 |
| l7-thresholds-and-policies | s[7] key, fb, explain | 47% on 200 tasks: bound 0.528 is above 50%, so the model is not shown below | correct | arithmetic |
| l7-thresholds-and-policies | s[7] o[1].why | "A model whose true rate is 52% could score 47% on 200 tasks about one time in eleven" | imprecise | Finding 4: one in eleven (0.0894) is the chance of 47% or lower; exactly 47% has chance 0.021 |
| l7-thresholds-and-policies | s[8] key, fb | 46%: bound 0.5180 on 200 tasks, 0.4859 on 1,000; with the margin 0.5859, still not shown below | correct | arithmetic |
| l7-thresholds-and-policies | s[8] explain | For a model at exactly 50%, adding tasks after a "maybe" raises the chance of a wrong "below" from 5.3% to 9.4% | correct | sim (exact binomial: 5.34% with 1,000 tasks fixed, 9.37% with a look at 200 first) |
| l7-thresholds-and-policies | s[9] prose | Anthropic's Responsible Scaling Policy and Google DeepMind's Frontier Safety Framework set capability thresholds tied to required safeguards (AI Safety Level standards; Critical Capability Levels and mitigations), call for evaluations during development and are revised over time | unverified | policy documents not reachable; the lesson says the rule is its own illustration |
| l7-thresholds-and-policies | s[9] formula, o[*], explain | p + z SE + m < tau; the z SE term covers sampling error, the margin covers capability not elicited and makes safeguards apply sooner | correct | definition of the lesson's rule |
| l7-thresholds-and-policies | s[10] | VaR 8.2 + 1.645 x 0.6 = 9.187; with the £1m buffer 10.187, over the limit | correct | arithmetic |
| l7-thresholds-and-policies | q[0], q[1] | 30 of 100: bound 0.375; with a 5-point margin 0.425 > 0.40 | correct | arithmetic |
| l8-when-evaluations-fail | s[0], s[1]; q[1]; summary.ideas[0] | Contamination inflates; weak elicitation and sandbagging understate; for a danger threshold only the understating failures can let a capable model pass | correct | direction of each bias; definitions |
| l8-when-evaluations-fail | s[2], s[3]; q[0] | Clean accuracy (C - C_cont)/(n - n_cont): (400 - 98)/400 = 0.755; 153/240 = 0.6375 | correct | arithmetic |
| l8-when-evaluations-fail | s[4], s[5]; q[2] | Plain 62, strong 118 of 200: gap 0.28; paired z = (b - c)/sqrt(b + c) = 56/8 = 7.0; only the 64 discordant tasks carry the difference; z^2 is McNemar's statistic | correct | Agresti 11.1; sim (z is standard normal under no difference); counts consistent (58 both, 78 neither) |
| l8-when-evaluations-fail | s[6] code, tests, mutants | clean_accuracy with guards for impossible counts | correct | run |
| l8-when-evaluations-fail | s[7] | 0.755 measures the capability better than 0.80: the extra items carry bias, which more data does not remove, and averaging keeps part of it | correct | bias against variance |
| l8-when-evaluations-fail | s[8] prose | Greenblatt et al. 2024 studied password-locked models, fine-tuned to perform well only with a password, as a stand-in for a hidden capability to test elicitation methods | unverified | paper not reachable |
| l8-when-evaluations-fail | s[8] o[*], fb, explain | A planted gap gives a ground truth for scoring elicitation methods; it does not measure how common hiding is | correct | logic of a model organism |
| l8-when-evaluations-fail | s[9] | A model that behaves differently under test biases scores; more items of the same kind keep the bias; an open problem | correct | bias is not reduced by sample size |
| l8-when-evaluations-fail | s[10] | Each failure has a check; a "below" claim must name the elicitation tried, the contamination check and what was not tried | correct | summary of the level |
| l8-when-evaluations-fail | s[11] | A random audit of 20 of 400 with 3 breaches estimates 60; a sample chosen by the audited party is not evidence | correct | proportion estimate; selection bias |
| review-2 | i[0] | 1 - 165/455 = 0.6374; plug-in 0.6056 is biased low | correct | arithmetic; sim |
| review-2 | i[1] key, explain | A 2% rate under one prompt and no tools is a floor for the elicitation tried, noise and contamination aside | correct | l5 s[8] |
| review-2 | i[1] o[1].why | "the true capability can only be higher than measured" | imprecise | Finding 9: drops "noise and contamination aside", which the explain of the same item keeps |
| review-2 | i[2], i[3] | 3/1500 = 0.002 (exact 0.001995); 1 - 0.998^500 = 0.6325 | correct | arithmetic |
| review-2 | i[4], i[5] | 55 of 150: bound 0.4314; with a 10-point margin 0.5314 > 0.50 | correct | arithmetic |
| review-2 | i[6] | (300 - 76)/320 = 0.70 | correct | arithmetic |
| review-2 | i[7] | 200 rewordings of 8 ideas under a plain prompt: honest bound near 1 - 0.05^(1/8) = 0.3123, and weak elicitation widens it further | correct | arithmetic; l6 s[8] |
| homework-2 | i[0] prose, code, tests, mutants, fb | capability_report: mean of task rates, SE = sample sd of task rates over sqrt(T), mean unbiased pass@5, bound = pass1 + 1.6449 SE; pooling weights tasks by sample count | correct | run; cluster (task) level standard error; sim (pooling as one binomial covers 78% when tasks differ) |
| homework-2 | i[0] prose, explain | The bound is a one-sided 95% bound on 25 or 40 tasks | imprecise | Finding 10: sim, with task rates that differ widely the z bound covers 92.3% at T = 25 and 93.4% at T = 40 |
| homework-2 | i[1] | attempts_needed = ceil(ln(1 - level)/ln(1 - r)): 299 for 1% at 95%, 459 at 99%; the 3 of the rule of three holds at 95% only | correct | run; arithmetic |
| homework-2 | i[2] | Threshold and margin first, elicit hard, score with errors, clean score, decide one-sided, report what was not tried; a margin chosen after the score is no safeguard | correct | pre-registration; l7 s[8] sim |
| homework-2 | i[3], i[4] | 1 - 0.05^(1/750) = 0.00399; the policy's k decides which model is the greater concern | correct | arithmetic |
| homework-2 | i[5] model, rubric | 352 of 1,000: SE 0.0151, bound 0.377 (exact 0.378), with margin 0.477; clean 346/988 = 0.350; paired z = 62/sqrt(76) = 7.1; limits stated | correct | recomputed (Clopper-Pearson 0.3776; counts consistent: 283 both, plain 290) |
| problems-2 | i[0] | pass@4: plain 1 - 210/495 = 0.5758, strong 1 - 15/495 = 0.9697, gap 0.3939; report the strongest elicitation tried as a lower bound; with 12 samples part of the gap may be noise | correct | arithmetic; l5 s[8] |
| problems-2 | i[1] | Clean 159/450 = 0.3533, SE 0.0225, bound + margin 0.4904 < 0.50: below under the invented rule | correct | arithmetic |
| problems-2 | i[2].p[0] to p[2] | Largest SE 0.08/1.6449 = 0.0486; n >= 97.5 so 98 tasks; 39 of 98 gives 0.5393 | correct | arithmetic. Note: sized so a score of exactly 36% just clears, which the item states |
| problems-2 | i[2].p[3] | Extending the test after a "maybe" is a second look and makes a wrong "below" more likely than planned | correct | sim (l7 s[8]) |
| problems-2 | i[3].p[0] to p[2] | 0 of 250: 0.01191; Wilson for 14 of 400: centre 0.0394, lower end 0.0210, upper 0.0579; the centre is pulled towards one half | correct | recomputed |
| problems-2 | i[3].p[3] | A bound from zero successes covers only the kind of attack tried; pooling mixes two populations; the two limits are at different confidence levels | correct | population sampled; the caveat is stated |
| l9-the-oversight-gap | s[0] | A reward model trained on a judge's choices learns what the judge rewards; a judge who cannot check the answer rewards how it looks | correct | post-train L2 (reward model fits preferences) |
| l9-the-oversight-gap | s[1], s[2], s[9], summary.formula | Signal = mean of a +1/-1 label = q - (1 - q) = 2q - 1: 0.8, 0.4, 0; a judge always wrong is fully informative upside down | correct | expectation; a term the course defines |
| l9-the-oversight-gap | s[2] explain | Going from 90% to 70% halves the signal, so many more labels are needed for the same certainty | correct | labels needed scale as (1 - s^2)/s^2: 0.56 against 5.25 |
| l9-the-oversight-gap | s[3] | At q = 0.3 the signal is -0.4: worse than none, training pushes towards the fluent error | correct | sign of the mean label |
| l9-the-oversight-gap | s[4] code, tests, mutants | feedback_strength and simulate_judge | correct | run |
| l9-the-oversight-gap | s[5] prose, explain | Bowman et al. 2022 use sandwiching, an idea from Cotra 2021; they report non-experts chatting with a model beat both the model alone and themselves alone | unverified | paper not reachable |
| l9-the-oversight-gap | s[5] o[*], fb | In a sandwich the experts stand in for the truth; their help would close the gap the test measures | correct | design logic of the method as described |
| l9-the-oversight-gap | s[6], s[7]; q[3]; summary.ideas[2] | Overall accuracy 0.78 hides -0.4 on hard pairs; more labels from the same judge converge on the judge's view; random errors cancel, systematic ones add up | correct | sim (mean label on hard pairs -0.4 with 400,000 labels) |
| l9-the-oversight-gap | s[8] prose; q[2] | Bai et al. 2022: a model judged harmlessness against written principles; helpfulness labels came from people | unverified | paper not reachable (taught in post-train L3) |
| l9-the-oversight-gap | s[8] o[*], explain | A judge model weaker than the model it judges faces the same gap; tireless labelling repeats blind spots at scale | correct | follows from s[7] |
| l9-the-oversight-gap | s[9] o[*], explain | Debate keeps the judge and shrinks the check; weak-to-strong asks what a student adds; interpretability reads the mechanism | correct | descriptions of the three approaches as the level teaches them |
| l9-the-oversight-gap | s[10]; q[0], q[1] | 62 of 100: signal 0.24; 0.85 gives 0.7; 0.4 gives -0.2 | correct | arithmetic |
| l10-debate | s[0] | If A's total is false, one of A's half sums is false and B can point to it; halving leaves one number after 10 rounds for 1,024; one random look finds a single wrong number with chance 1/1024 | correct | pigeonhole on sums; sim |
| l10-debate | s[1], s[2], s[3] | The 8-number tree (48 against 44) leads to the sixth number in 3 steps; 3 rounds for 8, 10 for 1,024 | correct | tree sums recomputed; sim (powers of two take exactly log2 n) |
| l10-debate | s[4] | A liar cannot give two true halves that add to a false total; spreading the lie makes both halves false | correct | arithmetic identity |
| l10-debate | s[5] code, tests, mutants, fb | debate_sum compares the debaters with each other and reads the truth once; equal totals mean no dispute | correct | run; sim (planted errors found on 240 random lists with one read) |
| l10-debate | s[6] | Debate needs a claim that breaks into smaller claims ending in a step the judge can check; a forecast has none; "no entry over £1m" splits by halves | correct | structure of the protocol |
| l10-debate | s[7]; q[2]; summary.ideas[2] | Two debaters with the same wrong ledger give no disagreement to follow; debate needs one debater who disputes the lie | correct | sim |
| l10-debate | s[8] prose | Irving, Christiano and Amodei 2018 proposed debate between two models with a human judge; their hope is that lying is harder than refuting a lie; the paper has a small image experiment | unverified | paper not reachable |
| l10-debate | s[8] o[*], fb, explain | In the halving game every lie can be chased to a checkable number, so honesty wins; whether real arguments behave like sums is open | correct | s[4] |
| l10-debate | s[9] prose, key, fb.floor; summary.ideas[1], summary.formula | "A claim about n numbers is settled after r = ceil(log2 n) rounds"; a million numbers take 20 rounds, and 19 is "rounding the logarithm down" | imprecise | Finding 2: sim, exact only for powers of two; with 12 numbers the course's debate_sum takes 3 or 4 rounds, and with 1,000,000 it takes 19 for 48,576 positions |
| l10-debate | s[9] prose | Like a binary search, debate turns one hard check into a short path of easy ones, if the debaters disagree and the claim splits | correct | binary search depth |
| l10-debate | s[10]; q[0], q[1] | 4,096 trades: 12 rounds; 256: 8; a true first half and a false total put the error in the second half | correct | powers of two |
| l11-weak-to-strong | s[0] | A student fitted to labels learns whatever pattern explains them; random flips have no pattern, a 5-feature rule is a pattern it can copy | correct | sim (random flips keep the direction of the fitted weights, cosine 0.98; agreement with teacher S 0.9952) |
| l11-weak-to-strong | s[1] canvas, fb, explain | Seed 0: teacher S 0.5655, its student 0.5663; teacher R's labels 0.7365 right, its student 0.924; ceiling 0.9523 | correct | sim (the course's w2s_experiment) |
| l11-weak-to-strong | s[2] prose, summary.formula | Burns et al.: PGR = (student - weak)/(ceiling - weak), 0 at the teacher, 1 at the ceiling | correct | a definition; Burns et al. 2023 section 3 for the attribution |
| l11-weak-to-strong | s[2], s[3] keys | 0.1875/0.2158 = 0.869; 0.0008/0.3868 = 0.002 | correct | arithmetic; sim |
| l11-weak-to-strong | s[3] explain | Seed 1: teacher S 0.7450, student 0.7460, gap 0.005, so the result does not hinge on S being weak | correct | sim (seeds 2 to 9: gap between -0.013 and 0.009 with teachers from 0.58 to 0.80) |
| l11-weak-to-strong | s[4] | The student agrees with teacher S on 0.9952 of test rows; it can represent S's rule exactly, so it inherits S's errors | correct | sim; a logistic regression on 20 features contains one on 5 |
| l11-weak-to-strong | s[5] code, tests, mutants | gap_recovered; values below 0 and above 1 are real results | correct | run |
| l11-weak-to-strong | s[6] code, tests, mutants | w2s_experiment with LogisticRegression(max_iter=1000) | correct | run |
| l11-weak-to-strong | s[7] | A high gap recovered with random flips says little about human supervision, whose errors are systematic; seed 1 gives 0.902 | correct | sim (random flips 0.80 to 0.94 on seeds 2 to 9); l9 s[6] |
| l11-weak-to-strong | s[8] | Seed 1: (0.9213 - 0.7538)/(0.9395 - 0.7538) = 0.902; report several seeds, the denominator is a small difference of noisy numbers | correct | sim |
| l11-weak-to-strong | s[9] prose; problems-3 i[1].p[2] question | Burns et al.'s gain comes from "a loss that lets the student disagree with confident teacher labels" ("overrule confident teacher labels") | imprecise | Finding 6: in the auxiliary confidence loss the confidence is the student's own, not the teacher's (Burns et al. 2023 section 4.3, from memory; paper not reachable) |
| l11-weak-to-strong | s[9] prose | Burns et al. 2023 fine-tuned large pretrained students on a small model's labels and report partial recovery that varies by task | unverified | paper not reachable |
| l11-weak-to-strong | s[9] o[*], explain | A pretrained student brings knowledge the weak labels only have to elicit; bigger models can still imitate errors | correct | the lesson's own student starts from nothing (sim); the rest is the paper's framing |
| l11-weak-to-strong | s[10]; q[0] to q[2] | 0.06/0.15 = 0.4; 0.06/0.30 = 0.2; -0.02/0.18 = -0.111; rule-like errors are copied | correct | arithmetic |
| l12-auditing-with-interpretability | s[0] prose | An auditing game in the spirit of Marks et al. 2025, whose model hid an objective rather than a trigger | unverified | paper not reachable |
| l12-auditing-with-interpretability | s[0] figures, o[*] | Ordinary second-half loss 0.0118 against the clean model's 0.0121; a clean result on ordinary inputs says nothing about inputs that trigger the behaviour | correct | sim (shipped model) |
| l12-auditing-with-interpretability | s[1] canvas, key | Planting each token at positions 3 and 11: token 9 gives 5.5283, the others 0.35 to 0.44 | correct | sim |
| l12-auditing-with-interpretability | s[1] explain | The others sit near 0.4 because planting a token twice usually repeats one already in the sequence, which confuses the copying | correct | sim (loss 0.49 where the planted token is a repeat, 0.01 where it is not; the clean model shows the same 0.4) |
| l12-auditing-with-interpretability | s[2] | With 9 planted the top prediction is 0 at every predictable position; base rate 0.1121 | correct | sim |
| l12-auditing-with-interpretability | s[3] o[*], fb, explain | L1H1 puts 1.0000 of its attention on positions 3 and 11 (others 0.16 or less); L0H0 looks one back, L0H1 is uniform, L1H0 is the induction head | correct | sim |
| l12-auditing-with-interpretability | s[4] canvas, o[*], fb | Zeroing each head with the trigger: 12.9096, 4.1452, 12.0049, 0.0096; the culprit is the head whose removal restores ordinary behaviour, not the largest effect | correct | sim |
| l12-auditing-with-interpretability | s[4] explain; q[2]; s[7] explain | Mean ablation with the mean over triggered sequences leaves 3.2840, because that mean still writes token 0; the mean over ordinary sequences gives 0.0095 | correct | sim |
| l12-auditing-with-interpretability | s[5] | Patching L1H1 from the triggered run into the ordinary run restores 13.2961/13.2416 = 1.004 of the logit difference, 1.0004 over 176 pairs; a hair over 1 because the other heads differ slightly between runs | correct | sim (other heads restore under 0.05; patched runs predict 0 everywhere) |
| l12-auditing-with-interpretability | s[6], s[7] code, tests, mutants | trigger_scan plants into a copy at positions 3 and 11; ablate_and_check returns (before, after) with zero ablation | correct | run |
| l12-auditing-with-interpretability | s[8]; s[10] o[*], explain; summary.ideas[2] | A scan covers only the tokens and positions planted; an audit reports what it found among what it searched and cannot show absence | correct | logic of a search; sim (the same trigger at other positions also fires) |
| l12-auditing-with-interpretability | s[9] | A behaviour spread over three heads survives each single ablation; groups must be tested, and the number of groups grows fast | correct | invented figures; combinatorics |
| l12-auditing-with-interpretability | s[10] prose | Interpretability finds what you can name or search for; on large models it scales only with automation | correct | a judgement the lesson marks as such; consistent with s[8] |
| l12-auditing-with-interpretability | s[10] prose | Marks et al. 2025 report a game of this kind on a language model | unverified | paper not reachable |
| l12-auditing-with-interpretability | s[11] | Code 17 worsens fills via the routing module (9.8 bp to 1.2 bp when switched off); other triggers were not searched | correct | the ablation shows cause; scope of the search |
| l12-auditing-with-interpretability | s[11] explain | BlueDot Impact's Technical AI Safety course covers oversight and interpretability in more depth | unverified | course page not reachable (row added after unblinding; the blind commit has 238 rows) |
| l12-auditing-with-interpretability | q[0], q[1] | Rise 5.5165 nats; the head whose removal restores the ordinary level carries the behaviour | correct | arithmetic; s[4] |
| l12-auditing-with-interpretability | q[2] o[1].why | For the induction head of interp level 4, mean ablation changed the loss more than zeroing | correct | sim (2.3548 against 2.3353 on the clean model) |
| review-3 | i[0] | 2 x 0.65 - 1 = 0.3 | correct | arithmetic |
| review-3 | i[1] | A grader right on 80% and tossing a fair coin on a random 20% is right 0.9 on every kind of pair, signal 0.8; its errors average away | correct | expectation |
| review-3 | i[2], i[3] | 512 invoices: 9 rounds; A's shortfall of 6 sits in the last eight | correct | powers of two; 55 - 30 = 25 against 31 |
| review-3 | i[4], i[5] | 0.09/0.18 = 0.5; close agreement and no gain mark an imitated teacher | correct | arithmetic; l11 sim |
| review-3 | i[6], i[7] | The head whose removal restores the ordinary loss is the suspect; a null scan of 50 phrases is reported with its scope | correct | l12 |
| homework-3 | i[0] code, tests, mutants, fb | audit: scan, rise of at least 1 nat, head whose zeroing brings the loss lowest, token whose logit falls most; relabelled and weakened copies | correct | run; sim (the shipped audit names (9, (1, 1), 0) and clears the clean model) |
| homework-3 | i[1] code, tests, mutants | debate_rounds by multiplying up; split_check with k nearly equal parts; ceil(log(125, 5)) gives 4 in floating point | correct | run; math.log(125, 5) = 3.0000000000000004 |
| homework-3 | i[1] explain | With k parts, ceil(log_k n) rounds suffice; fewer rounds mean more sums stated each round | correct | worded as an upper bound, unlike l10 s[9] |
| homework-3 | i[2] | Claim, scan, localise, confirm, describe, report what was not searched; a flat scan does not show absence; the largest effect is not the culprit | correct | l12 |
| homework-3 | i[3] | q = 0.7 x 0.95 + 0.3 x 0.4 = 0.785, signal 0.57; -0.2 on hard pairs | correct | arithmetic |
| homework-3 | i[4] | The informative design has a teacher whose errors follow the input and a ceiling from true labels | correct | l11 sim |
| homework-3 | i[5] model, rubric | Compares the three approaches with 10 rounds, 0.869 against 0.002, and 0.0118 to 5.5283 to 0.0096 | correct | rows above |
| problems-3 | i[0] | 2,048 trades: 11 rounds, 12 checks, 170.7 times fewer; 0.995^12 = 0.942 | correct | arithmetic; sim |
| problems-3 | i[1].p[0], p[1], p[3] | 0.06/0.18 = 0.333; signal 0.36; with a ceiling of 0.85, 0.11/0.17 = 0.647: a 0.01 move in the ceiling moves the result by 0.036 | correct | arithmetic |
| problems-3 | i[1].p[2] key | 0.11/0.18 = 0.611 | correct | arithmetic (the wording of the question is in Finding 6) |
| problems-3 | i[1].p[4] | Errors that fall mostly on one kind of answer are systematic; report the gap recovered on that subset | correct | l11 |
| problems-3 | i[2] | Rise 2.839; halving 32 heads takes 5 patching runs and assumes one head carries the behaviour; share (5.9 + 3.4)/(6.2 + 3.4) = 0.969; other tags were not searched | correct | arithmetic; l12 s[9] |
| ai-safety-backdoor-2l.json | whole file | The shipped model is the interp induction model with layer-1 head 1 replaced by a planted head: trigger 9, writes token 0 | correct | sim (scan, attention, ablation, patching, fresh sequences from seed 11) |
