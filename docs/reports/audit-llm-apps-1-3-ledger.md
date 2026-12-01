# Claim ledger: llm-apps L1 to L3 (blind concept audit)

Auditor: Fable reader, 1 Dec 2026, session AO, branch `ao-audit-llm-apps`. Stage 2, full depth. Written before any `review-llm-apps*` file or author report was opened.

File tags: `l1` to `l12` are the lessons, `r1` to `r3` the review sets, `p1` to `p3` the problem sets, `hw1` to `hw3` the homework sets, `ops1` to `ops3` the data modules `llm_apps_ops_l1.py` to `_l3.py`. Paths are JSON paths (`s[n]` is `screens[n]`, `i[n]` is `items[n]`, `w` is `widget`). A row groups a screen's key, hints, feedback, slips and explanation where they state one claim; every line was read and judged.

Bases: MRS = Manning, Raghavan and Schütze, *Introduction to Information Retrieval* (chapter.section); sklearn = scikit-learn 1.6.1 run in the venv; CS = `docs/reports/llm-apps-concepts.py` (check name prefix given); GA = `grade-all.mjs --file <path> --code` (solution passes, starter fails, each mutant fails its named test); Lo = Lo (2002), "The statistics of Sharpe ratios", for the standard error of a Sharpe ratio under no skill; CB = Casella and Berger, *Statistical Inference*; API = Anthropic Messages API tool-use reference as bundled with this session's `claude-api` skill; BEA = Anthropic, "Building effective agents" (not reachable from the sandbox; the skill's own surface guidance states the same advice).

Verdict counts: 196 rows. 180 correct, 12 imprecise, 1 wrong, 0 misleading, 3 unverified.

| # | File | Path | Claim | Verdict | Basis |
|---|---|---|---|---|---|
| 1 | l1 | s[0] | Note 1 is the only note on both inflation and rates; a search engine compares words, not meaning | correct | reading the four notes; MRS 6.2 |
| 2 | l1 | s[1] | Notes 1 and 4 each share two query words; a plain count cannot separate them | correct | count |
| 3 | l1 | s[2] | Document frequency counts notes, not appearances; df of inflation, rates, as = 2, and = 1 | correct | MRS 6.2.1; count |
| 4 | l1 | s[2].explain | 'and' looks rare in four notes but is in nearly every document of a real corpus | correct | MRS 2.2.2 (stop words) |
| 5 | l1 | s[3] | scikit-learn's idf is ln((1+n)/(1+df)) + 1, natural log; idf('inflation') = 1.5108; three slips are the three ways of dropping a 1 | correct | sklearn `smooth_idf=True` default; CS "l1 idf formula" |
| 6 | l1 | s[4] | TF-IDF entry = count times idf; note 1's length is 4.0589; slips are the sum and the squared length | correct | MRS 6.2.2; CS "l1 rows equal" |
| 7 | l1 | s[5] | scikit-learn divides each row by its Euclidean length; long and short notes then compare on equal terms | correct | sklearn `norm='l2'` default; MRS 6.3.1 |
| 8 | l1 | s[6] | The idf belongs to the collection searched; fitted on the query alone every word gets 1 | correct | CS "l1 idf fitted on the query alone"; MRS 6.3.2 |
| 9 | l1 | s[7] | These are scikit-learn's defaults; other libraries drop the 1s or use other logs; a word in every note gets 1, the floor; the plain formula gives 0 | correct | MRS 6.2.1 (log N/df); CS "l1 smooth idf >= 1" |
| 10 | l1 | s[8] | scikit-learn's default tokeniser drops one-letter words and keeps digits; `set` makes df count notes | correct | CS "l1 default tokeniser"; GA |
| 11 | l1 | s[8].w mutants, byKey | each mutant's symptom and feedback line names the failing behaviour | correct | GA 0 failures |
| 12 | l1 | s[9] | Document-term matrix: add idf once per appearance, divide by length, an empty row stays zeros | correct | GA; CS "l1 rows equal" |
| 13 | l1 | s[10] | 'restatement' (df 4 of 200) carries 4.60 times the weight of 'company' (df 196); slips are the plain log ratio and the df ratio | correct | derivation ln(201/5)+1 = 4.6939, ln(201/197)+1 = 1.0201 |
| 14 | l1 | summary | Three ideas, formula, trap | correct | rows 5 to 9 |
| 15 | l1 | quiz[0], quiz[1], quiz[3] | df = 1 for a word repeated in one note; idf 2.2040; two equal weights scale to 1/sqrt 2 | correct | derivation |
| 16 | l1 | quiz[2] key and wrong options | Fewer notes holding the word raises its weight; more notes with it, a longer note, or the query do not | correct | derivation: weight = c idf / row length, increasing in idf |
| 17 | l1 | quiz[2].explain | "Only a smaller df or a larger count in note 8 raises it" | imprecise | CS "l1 quiz[2] CLAIM" fails: removing other words from the note raises it too. Finding 9 |
| 18 | l2 | s[0] | Query vector 0.6677 / 0.5264 / 0.5264; note 4 scores 0.5256 and beats note 1's 0.3919 | correct | CS "l2 note 4 leads" |
| 19 | l2 | s[0] hints | Unit vectors: cosine is the dot product; only shared words contribute | correct | MRS 6.3.1 |
| 20 | l2 | s[1], s[2] | Dropping 'and', 'as', 'on' before fitting gives 0.5672, 0.2706, 0, 0.3096; note 1 leads; stop words defined | correct | CS "l2 note 4 leads"; MRS 2.2.2 |
| 21 | l2 | s[3] | cos((0.6, 0.8, 0), (0.8, 0, 0.6)) = 0.48 | correct | derivation |
| 22 | l2 | s[4] | Pasting a note twice in one file doubles counts and the raw dot product; the cosine is unchanged; df is untouched | correct | CS "l2 cosine is scale-free" |
| 23 | l2 | s[5] | Without its 'and' term note 4's score is 0.2015; more than half its score came from 'and' | correct | 0.3242 / 0.5256 = 0.62 |
| 24 | l2 | s[6] | A zero query vector has no direction; its cosine is undefined; return no results | correct | definition of the cosine; MRS 6.3 |
| 25 | l2 | s[7] | Rank by cosine because length raises a dot product without relevance; cosine costs more; TF-IDF dot products are never negative; both use the same vectors | correct | CS "l2 cosine is scale-free"; MRS 6.3.1 |
| 26 | l2 | s[8] | `cosine` returns 0.0 for a zero vector (a stated convention); sort by (-score, index) | correct | GA; stated in the prose |
| 27 | l2 | s[8].w.mut[5], byKey.test-9 | `np.argsort` alone does not keep index order among ties in a long list | correct | CS "l2 np.argsort"; NumPy docs: default kind is not stable |
| 28 | l2 | s[9] | Top k keeps only cosines above 0, so a query of stop words or unknown words returns nothing | correct | GA |
| 29 | l2 | s[10] | The fruit headline outscores the company one because overlap sees spelling, not meaning; raising idf of 'apple' lifts both | correct | number script (0.5309, 0.4523); MRS 9 (synonymy and polysemy) |
| 30 | l2 | summary, quiz[0..3] | Cosine 0.96; raw dot product doubles to 3.6; 'and' in one of five notes gets 2.0986; empty list for unknown words | correct | derivation |
| 31 | l3 | s[0] | TF-IDF cosine of 'bond yields' with note 3 is 0; synonyms are invisible to word overlap | correct | CS "l3 TF-IDF cosine"; MRS 18.4 |
| 32 | l3 | s[1] | LSA keeps the strongest directions of the TF-IDF matrix; co-occurring words pull notes together; the four rates notes point Q's way | correct | CS "l3 LSA puts"; MRS 18.4; Deerwester et al. (1990) |
| 33 | l3 | s[2] | Embeddings are short vectors placing related texts near each other; cos(Q, note 3) = 0.9965; slips are the dot product and the TF-IDF 0 | correct | CS "l3 LSA puts" |
| 34 | l3 | s[3] | Size 6, overlap 2 on 16 words gives 4 chunks; step = size minus overlap; last window may be short | correct | CS "l3 chunk counts" |
| 35 | l3 | s[4] key and options | Size 6 overlap 2 keeps 'going concern doubt' whole; no overlap and size 3 split it | correct | enumeration |
| 36 | l3 | s[4].explain; quiz[1].o[0], fb | "Overlap gives every boundary a second window that straddles it"; a passage cut by a boundary "is whole in some chunk" | imprecise | CS "l3 a phrase of L words": true only for L <= overlap + 1. Finding 10 |
| 37 | l3 | s[5] | Count vectors: chunk cosine 0.7071, whole passage 0.4082 ('the' twice adds 4); every extra word dilutes | correct | CS "l3 s[5]" |
| 38 | l3 | s[6] | Cosine divides out length, not dilution; one vector per 50-page report buries two sentences and can only return the report | correct | derivation from row 37; MRS 6.4.4 (pivoted length discussion) |
| 39 | l3 | s[7] | D = X V_k = U_k S_k; a query is q V_k; refitting moves every note; a real system uses a trained model, same search step | correct | CS "l3 D = X V_k", "l3 a query equal to a note's text"; sklearn `TruncatedSVD.transform` |
| 40 | l3 | s[8] | Singular vectors have an arbitrary joint sign; flipping a direction in both U_k and V_k keeps X V_k = U_k S_k | correct | Golub and Van Loan, *Matrix Computations* 2.4; GA (test with -X) |
| 41 | l3 | s[9] | `chunk` stops once a window reaches the last word; `search` is the l2 ranking on passed vectors | correct | GA |
| 42 | l3 | s[10] | LSA (k = 8) puts all three Corran funding notes (49, 72, 54) in its top 3; TF-IDF finds one | correct | CS "l3 s[10]" |
| 43 | l3 | summary; quiz[0], [2], [3] | 4 chunks for (20, 8, 3); 50 numbers per note; LSA can rank a note sharing no word | correct | CS "l3 chunk counts"; MRS 18.4 |
| 44 | l3 | quiz[1].o[2].why | Repeating words in two chunks slightly distorts df | correct | derivation: overlap words are counted in two windows |
| 45 | l4 | s[0] | Recall at 1 is 0.5 with two relevant notes, one of them first; 1 is the precision, 2 the count | correct | MRS 8.3, 8.4 |
| 46 | l4 | s[1] | Recall at k is the share of relevant notes in the top k; it never falls as k grows | correct | MRS 8.4; derivation (hits are non-decreasing, R fixed) |
| 47 | l4 | s[2] | Precision at k is the share of the top k that is relevant; precision and recall at 3 coincide when there are 3 relevant notes | correct | MRS 8.4 |
| 48 | l4 | s[3] | Reciprocal rank is 1/r of the first relevant note; MRR averages it; (1 + 1/3 + 1/2)/3 = 0.6111 | correct | MRS 8.4 (and Voorhees 1999 TREC-8 QA definition) |
| 49 | l4 | s[4] | Per-query differences sum to 4, mean 0.20; means 0.6333 and 0.8333; pairing removes query difficulty | correct | CS "l4 s[4], s[5]"; CB 8.3 (paired comparison) |
| 50 | l4 | s[5] | Standard error = sd / sqrt n = 0.0562; 0.20 is 3.6 standard errors from 0 | correct | CB 5.2; CS "l4 s[4], s[5]" |
| 51 | l4 | s[6] | Picking d on the queries reported inflates recall; d = 16 also gives 1.0; 13 settings tried | correct | CS "l4 s[6]"; Hastie, Tibshirani and Friedman 7.10.2 |
| 52 | l4 | s[6].explain | On 20 fresh queries the corpus gives 1.0 at d = 13 as well | correct | number script `llm-apps-L1-numbers.py` (fresh queries, seed 21), passed through the runner |
| 53 | l4 | s[7] | Recall is undefined with no relevant note; exclude and report; counting it 0 or 1 gives 0.375 or 0.625 | correct | definition (division by |R| = 0); stated convention |
| 54 | l4 | s[8] formulas, options | recall@k, precision@k, RR; pick k = passages read; precision says how clean, MRR rewards the first hit | correct | MRS 8.4 |
| 55 | l4 | s[8].explain | Pooled and per-query recall "agree only when every query has the same number of relevant notes" | imprecise | CS "l4 s[8] CLAIM" fails: sufficient, not necessary. Finding 8 |
| 56 | l4 | s[9] | `recall_at_k` returns None with nothing relevant; MRR scores a never-found query 0 and skips an empty one; sets count a repeated id once | correct | GA |
| 57 | l4 | s[10] code, hints, byKey | Paired mean and standard error with the n - 1 sd; a no-answer query counted as 0 pulls the mean to 0 and shrinks the SE | correct | GA; CB 5.2 |
| 58 | l4 | s[10].explain | "the differences vary far less than two separate recall figures would" | imprecise | CS "l4 s[10] CLAIM" fails: sd 0.2513 against 0.2627 and 0.2023; SE 0.0562 against 0.0741. Finding 7 |
| 59 | l4 | s[11] | One relevant note a search: recall at 5 is the share of searches finding it, 38/50 = 0.76 | correct | derivation |
| 60 | l4 | summary, quiz[0..3] | Recall 0.5 and precision 0.4; MRR 0.5625 with a never-found query at 0; SE 0.06 exceeds a 0.04 gap; judge at the k read | correct | derivation; MRS 8.4 |
| 61 | r1 | i[0..3] | idf 2.0986; (3, 4) scales to 0.6; smooth idf of a word in every filing is 1; cosine 0.64 | correct | derivation |
| 62 | r1 | i[4] | A function word rare in five notes gets a high idf; a stop list is the fix now; the dot product would not help | correct | row 20 |
| 63 | r1 | i[5] | Short note cosine 1, long note 6/sqrt 45 = 0.8944 though its dot product is three times larger | correct | derivation |
| 64 | r1 | i[6], i[7] | 6 chunks for (50, 12, 4); q V_k first coordinate 0.62 | correct | CS "l3 chunk counts"; derivation |
| 65 | r1 | i[8], i[9] | MRR 0.4167; SE 0.10 and a gap of 1.5 standard errors is suggestive, not decisive | correct | derivation; CB 8.3 |
| 66 | p1 | i[0] parts 0 to 4 | idf 1.4055; weight 0.3393; cosine 0.4798; headline 5 first; scores 0.2339, 0.2690, 0.2690, 0.2339; recall at 2 = 0.5 | correct | recomputed by hand (stop words dropped): lengths 4.2490, 3.6946, 4.1428 |
| 67 | p1 | i[1] parts 0 to 3 | 4 windows; the window from 7 holds words 9 to 11; cosines 0.5477 and 0.3162 | correct | CS "l3 chunk counts"; derivation |
| 68 | p1 | i[2] parts 0 to 2 | MRR 0.675; mean difference 0.1667; sd 0.3496; SE 0.1427 | correct | derivation |
| 69 | p1 | i[2].parts[3] key, fb | 1.17 standard errors on six questions: too close to call; not proof of equality | correct | CB 8.3 (t with 5 df needs 2.57) |
| 70 | p1 | i[2].parts[3].o[1].why | "it is about one and a half standard errors" | wrong | 0.1667 / 0.1427 = 1.17, as the same part's feedback says. Finding 12 |
| 71 | hw1 | i[0] | Retriever spec: 12-word windows every 8, stop words dropped, TF-IDF over windows, document scored by its best window | correct | GA; MRS 6.3 |
| 72 | hw1 | i[1] | Reciprocal rank uses the first hit; paired gap leaves out missing pairs | correct | GA |
| 73 | hw1 | i[2] | Index once (chunk, fit idf, store unit vectors), then per question vector, cosine, top k; the two distractors | correct | rows 8, 25 |
| 74 | hw1 | i[3] model, rubric | Separate retrieval failure from reading failure; likely causes; labelled queries kept apart; per-query differences; changes re-measured | correct | MRS 8.1, 8.5; rows 49 to 51 |
| 75 | hw1 | i[4], i[5] | Recall at 3 = 0.80; 300-word chunks supported, re-checked on held-out questions; too short loses context | correct | derivation; row 38 |
| 76 | ops1 | docstring | `fit_tfidf` is scikit-learn's defaults; notes are invented | correct | CS "l1 rows equal" |
| 77 | l5 | s[0] | The slope breaks at the model's training cut-off; a Sharpe near 9 for six years is not luck or regime | correct | CS "l5 s[2], s[3]"; ops2 generator |
| 78 | l5 | s[1] | 500 of 2,000 trading days are after the cut-off: 0.25 | correct | CS "l5 s[1]" |
| 79 | l5 | s[2] | Training cut-off, memorised, clean window defined; annualise a daily Sharpe by sqrt 252; 1.00 | correct | Lo (2002) section on time aggregation, i.i.d. case; CS |
| 80 | l5 | s[3] | Sharpe 9.2 before the cut-off; the planted memory adds twice the next day's return in units of its spread | correct | ops2 `memory=2.0`; CS |
| 81 | l5 | s[4] counts | 12 five-grams, 8 shared: 0.6667; 3-gram share 0.7143; word share 0.75 | correct | CS "l5 s[4] 5-gram share" |
| 82 | l5 | s[4].prose, explain; quiz[2]; r2 i[2] | Give the model the story's opening words and count the story's n-grams in what it writes back, opening included | imprecise | CS "l5 s[4] CLAIM" fails: an echoed 8-word opening alone scores 0.33. Finding 2 |
| 83 | l5 | s[4].explain | Short n-grams match by chance, which is why n of 5 or more is used | correct | post-train l15 (unseen item scores 0.33 at n = 3); common practice uses 8 to 13 words |
| 84 | l5 | s[5] key | A stated cut-off is a claim: models are updated after release | correct | API model aliases and retraining; reasoning |
| 85 | l5 | s[5] key, o[2].why, explain | "text near the cut-off is thin", given as a reason for a buffer after the stated date | imprecise | thin recent text makes knowledge fade before the stated date, the safe side; the buffer guards against later text. Finding 3 |
| 86 | l5 | s[6] | News after a date describes what prices did, so a model trained on it has read the outcomes | correct | reasoning; ops2 plants exactly this |
| 87 | l5 | s[7] | A cut-off after the whole sample leaves no clean window | correct | definition |
| 88 | l5 | s[8] rule, key | Only dates t > c + b test reading; quote the clean Sharpe and the share it covers | correct | row 79; López de Prado, *Advances in Financial Machine Learning* 7 (leakage) |
| 89 | l5 | s[8].o[1].why | "Five of the eight years may be memory" for 2016 to 2023 with a 2019 cut-off | imprecise | CS "l5 s[8] CLAIM": 4 of 8 are at or before 2019; 5 only if a buffer year is counted. Finding 11 |
| 90 | l5 | s[8].explain | A short window gives a noisy Sharpe | correct | CS "l8 sd of a noise Sharpe" |
| 91 | l5 | s[9] | The cut-off day is excluded; the buffer is in calendar days; 90 days from 1 October ends on 30 December | correct | GA; date arithmetic |
| 92 | l5 | s[10] | Sharpe by period with the n - 1 sd and sqrt 252; the cut-off day goes with the period before | correct | GA |
| 93 | l5 | s[11] | Ask for the cut-off and retraining history first; a three-month trial is itself a clean window | correct | row 88 |
| 94 | l5 | summary, quiz[0], [1], [3] | 0.20 clean; Sharpe 0.79; later news carries the outcome | correct | derivation |
| 95 | l6 | s[0], s[3] | A document belongs to the first close at or after its publication; d2 (Mon 16:35) feeds Tuesday | correct | point-in-time rule; López de Prado 2.2 |
| 96 | l6 | s[1] | Known by a time means published at or before it; seven documents by Wed 16:30 | correct | definition |
| 97 | l6 | s[2] | `pd.merge_asof(..., direction='backward')` takes the last row at or before each decision; forward looks ahead | correct | CS "l6 merge_asof backward", "l6 s[2] backward keeps" |
| 98 | l6 | s[4] | Mean 0.10 and count 3 since Tuesday's close; the count says how much news there was | correct | derivation |
| 99 | l6 | s[5] | Half-life weight 0.5^(a/h); d1 is 2.3021 days old: 0.2028; decayed score 0.2032 | correct | derivation; GA test |
| 100 | l6 | s[6] | 30 September to 8 November is 39 days; date text by when it became known, never by the period it describes | correct | date arithmetic; point-in-time rule |
| 101 | l6 | s[7] | No-news day: carry forward with its age or leave missing; 0 claims neutral news; deleting days biases the test | correct | reasoning (a 0 is an observation; deletion conditions on the feature) |
| 102 | l6 | s[8] | Decayed-mean formula; backward as-of join on publication time; set the decision a few minutes before the close | correct | row 97; derivation |
| 103 | l6 | s[9], s[10] | `<=` keeps a document published at the decision time; fractional ages; later documents skipped | correct | GA |
| 104 | l6 | s[11] | Stamp by the vendor's publication time (21:30), so the tone feeds the next close | correct | point-in-time rule |
| 105 | l6 | summary, quiz[0..3] | Friday's close; mean 0.30; 0.5^1.5 = 0.3536; 'forward' and 'nearest' can reach ahead | correct | CS "l6 quiz[3]" |
| 106 | l7 | s[0] | Three words of the 2022 note are outside a 2018 to 2020 vocabulary; an all-years vocabulary carries them back | correct | enumeration; Hastie et al. 7.10.2 |
| 107 | l7 | s[1] key, byKey | The all-years vocabulary, name-aware scores and revised stamps leak; the backward join and walk-forward are sound | correct | rows 97, 106 |
| 108 | l7 | s[1].explain; s[8].prose; l8 s[7].w.lines[1]; hw2 i[3] | "stamp each document with its first version's time" | imprecise | contradicts s[8]'s own key, quiz[3] and the summary: a revision under the first version's stamp is the leak. Finding 1 |
| 109 | l7 | s[2] | In-fold idf of 'sales' is 1.2877; over all five notes 1.4055 | correct | derivation |
| 110 | l7 | s[3] | Hit rates 52.8% (as-of), 65.6% (date join), 74.6% before the cut-off; the leak is worth 12.8 points | correct | CS "l7 s[3]" |
| 111 | l7 | s[4] | Mean change 0.15; a name effect may be memory or ordinary prior knowledge | correct | derivation; reasoning |
| 112 | l7 | s[5] | SE 0.0612; 2.5 standard errors is evidence; memory shows as a larger effect before the cut-off | correct | CS "l7 s[4], s[5]"; t with 7 df, two-sided p about 0.04 |
| 113 | l7 | s[6] key | Four headlines show little: a change of 0.1 cannot be ruled out; masking leaves dates, figures and product names | correct | CS "l7 s[6] mean" |
| 114 | l7 | s[6].fb.correct, explain | "a band of about +/-0.10" as two standard errors on four headlines | imprecise | CS "l7 s[6] CLAIM": covers 86%; t(3) gives +/-0.17. Finding 5 |
| 115 | l7 | s[7] | A word that did not exist cannot be used earlier, however predictive | correct | point-in-time rule |
| 116 | l7 | s[8] formula, key, options | Mean change and SE = s_d / sqrt n; a revision carrying Monday's time hands Monday Thursday's text | correct | CB 5.2; reasoning |
| 117 | l7 | s[9], s[10] | Fit vocabulary and idf on the training fold; drop unseen words; mask longest first on word boundaries | correct | GA |
| 118 | l7 | s[11] | An embedding is a fitted transform; one trained in 2024 leaves a 2015 to 2023 backtest no clean window | correct | row 88 |
| 119 | l7 | summary, quiz[0..3] | Summary states "each document version with its own time"; SE 0.01; back-dated revisions | correct | derivation |
| 120 | l8 | s[0] | Haircut subtracts sqrt(2 ln N)/sqrt T, a generous allowance; 2.1 becomes 0.52; the best of 12 over 2 years averages nearer 1.15 | correct | CS "l8 the haircut allowance", "l8 s[0].explain"; extreme-value bound E max <= sqrt(2 ln N) |
| 121 | l8 | s[1] | N = 55 is the smallest with allowance 2 at T = 2 | correct | CS "l8 s[1]" |
| 122 | l8 | s[2] | Walk-forward: 5 folds of 100, the first only trains, 400 out-of-sample days | correct | Hyndman and Athanasopoulos, *Forecasting* 5.10 (rolling origin) |
| 123 | l8 | s[2] table, s[4] | 6.84, 4.90, 0.27, 0.47; only walk-forward after the cut-off avoids every leak; a leak can lower a figure too | correct | CS "l8 s[2], s[4]" |
| 124 | l8 | s[3] | Costs of 0.02% a day take the clean Sharpe from 1.00 to 0.67 | correct | derivation |
| 125 | l8 | s[5] | A noise Sharpe over T years has standard error about 1/sqrt T; six months needs 2.77 | correct | Lo (2002); CS "l8 sd of a noise Sharpe" |
| 126 | l8 | s[5].explain | "Most real signals run between 0.5 and 2" | unverified | a practitioner's range with no source in the brief; not checkable here |
| 127 | l8 | s[6] | Each prompt wording is a trial; 1.9 becomes 0.32 | correct | Bailey and López de Prado (2014) on the number of trials (paper not reachable; the rule is the course's own, checked in CS) |
| 128 | l8 | s[7] key order | Dates, stamps, join, fitting, costs, haircut as the only accepted order | imprecise | steps 1 and 2 commute. Finding 6 |
| 129 | l8 | s[8] | SR_honest formula; report the net walk-forward Sharpe, its haircut and the window length | correct | rows 120 to 125 |
| 130 | l8 | s[9], s[10] | `haircut`; `honest_backtest` with past-only threshold; each mutant plants one leak | correct | GA |
| 131 | l8 | s[11], summary, quiz[0..3] | 0.38; 500 days; 1.96; a leaky figure is not a test whichever way it errs | correct | derivation |
| 132 | r2 | i[0..9] | 0.1875; 1.06; 0.6875; Friday's close; 0.7071; 45 days; SE 0.04; in-fold idf 1.9163; haircut 0.29; full-sample z-scoring leaks | correct | derivation; rows 97, 106, 120 |
| 133 | p2 | i[0] parts 0 to 4 | 0.2; 2 years; 1.7941; 0.6059; below the 1.39 bar | correct | derivation; conservative (the haircut and the bar are both applied) |
| 134 | p2 | i[1] parts 0 to 2 | 1 note; mean -0.05; 31 h 20 min old: 0.4046 | correct | derivation |
| 135 | p2 | i[2] parts 0 to 3 | 0.1033; 0.0482; 2.14 standard errors on six headlines is suggestive | correct | derivation; t(5) needs 2.57 |
| 136 | hw2 | i[0] | Report: buffer, close-time join, past-only threshold, haircut over the traded days | correct | GA |
| 137 | hw2 | i[1] | Name-masking test returns mean, SE and z; z = 0 when nothing changes (stated convention) | correct | GA |
| 138 | hw2 | i[2] | Review order; pre-cut-off years and one-trial counting are the distractors | correct | rows 88, 127 |
| 139 | hw2 | i[3] model points 1, 2, 4, 5, 6 | Cut-off first; clean window; fitting in folds with a masking test; costs; haircut | correct | rows 88, 106, 120, 125 |
| 140 | hw2 | i[4], i[5] | 441 days = 1.75 years; only the clean 0.6 counts and one year is too short | correct | derivation; row 125 |
| 141 | ops2 | docstring | Market generator: edge, memory before the cut-off, late news, drift; no language model | correct | read; CS reproduces every figure |
| 142 | l9 | s[0], s[1] | A model sees each tool's name, description and argument schema; with nothing to tell tools apart it guesses; the description is the interface | correct | API (tool definition: name, description, input_schema); ops3 script |
| 143 | l9 | s[2] | JSON schema: types, required, enum, bounds, extra keys refused; only the first call passes | correct | JSON Schema 2020-12 validation vocabulary; CS "l9" |
| 144 | l9 | s[3] | Three separate errors: missing date, ticker outside the enum, unexpected k | correct | CS "l9 s[3]" |
| 145 | l9 | s[4] | k = 50 is refused with a reason, not silently clamped | correct | design rule consistent with API (errors returned as tool results) |
| 146 | l9 | s[5] | A rule only in the description is not enforced; any string passes a bare string type | correct | JSON Schema: `type: string` admits every string |
| 147 | l9 | s[6] | A tool with no arguments takes `{}`; an extra key or a string fails | correct | CS "l9 s[6]" |
| 148 | l9 | s[7] | Tool record {name, description, input_schema} is the shape Anthropic's API uses; others rename input_schema | correct | API (strict sits alongside name, description, input_schema) |
| 149 | l9 | s[7] key, explain | Descriptions steer, schemas enforce | correct | API (client-side validation is the caller's job unless strict) |
| 150 | l9 | s[8] | In Python True is an int; rule booleans out of integer and number; a type error ends that field's checks | correct | Python data model; JSON Schema (true is boolean); GA |
| 151 | l9 | s[9], s[10] | `tool_spec` refuses a blank description; an enum of 40 names prevents the most bad calls | correct | GA; row 146 |
| 152 | l9 | summary, quiz[0..2] | 2 errors; refuse true for an integer; equal names and descriptions leave little to choose by | correct | rows 142, 150 |
| 153 | l10 | s[0] | Broken JSON cannot be read as arguments; `json.loads` raises and must be caught | correct | Python `json` docs; GA |
| 154 | l10 | s[1], s[2] | 'invalid input' fixes nothing; a message naming the field, the expected type and what arrived is actionable | correct | ops3 `_fixed_by`; API (return failures as error tool results) |
| 155 | l10 | s[1].explain | "enough to fix the call, here and in most real models" | unverified | true of the script; the claim about real models rests on no source reachable here |
| 156 | l10 | s[3] | 16 of 20 with clear errors, 9 with 'invalid input'; 7 planted fixable errors; four other failures | correct | CS "l10 s[3]" |
| 157 | l10 | s[4], s[5] | Name the bad tool and list the real ones; raising ends the run, a silent drop leaves the model waiting | correct | reasoning; GA mutants |
| 158 | l10 | s[6] | A tool failure is a result too; the script steps back to 28 March and answers 95.98 | correct | ops3; API (`is_error` tool results) |
| 159 | l10 | s[7], quiz[0] | Order: look up the name, parse, validate, run; an unknown name is reported before broken arguments | correct | reasoning (no schema to validate against); GA |
| 160 | l10 | s[8], s[9] | `parse_call`, `run_call`, `error_message`, `retry_rate` (None when nothing failed) | correct | GA |
| 161 | l10 | s[10], summary, quiz[1], [2] | A gateway rejects with every fault and the allowed values; 9/12 = 0.75 | correct | derivation |
| 162 | l11 | s[0], s[1] | An agent is a loop; T03 takes 4 model calls and 8 messages; choosing each reply from results is what makes it an agent | correct | BEA definition (model directs its own tool use); count |
| 163 | l11 | s[2] | A step cap of 6 ends T10 after 6 identical calls; without it the loop would not end | correct | ops3 `loop`; GA |
| 164 | l11 | s[3] key | The repeat check stops T10 after 3 calls and cannot replace the cap | correct | CS "l11 s[3]" |
| 165 | l11 | s[3].prose | "if the last 3 tool calls are identical, nothing new can come of a fourth" | imprecise | true for these fixed lookups; false for a tool whose answer changes. Finding 13 |
| 166 | l11 | s[4] | A workflow is fixed code calling tools, and sometimes the model, in a set order; 0 model calls here | correct | BEA (predefined code paths); count |
| 167 | l11 | s[4].prose, l12 s[8].explain | Prompt chaining and routing are two workflow patterns; both are built from an augmented model with tools, retrieval and memory | unverified | BEA vocabulary; article not reachable |
| 168 | l11 | s[4].explain; r3 i[9] | 'Building effective agents' advises starting with the simplest thing, a workflow when steps are known | correct | BEA as restated in the bundled skill ("Start simple... only reach for agents when...") |
| 169 | l11 | s[5] key | A result not tied to its call is not seen; the scripted model repeats until a stop fires | correct | CS "l11 s[5]" |
| 170 | l11 | s[5].o[1].why, byKey.fine, explain | "under 'user' it is not one"; append "as a tool message"; real APIs require the pairing | imprecise | API: Anthropic's result is a tool_result block inside a user-role message; the pairing is the block and its id, not the role. Finding 4 |
| 171 | l11 | s[6] | The loop records an answer given with no tool; judging is a separate step | correct | design; l12 |
| 172 | l11 | s[7] | Loop pseudocode; only the step cap bounds every run | correct | reasoning (a model can vary calls and never answer) |
| 173 | l11 | s[8] | `run_agent`, `repeated_call`; cap counts model calls | correct | GA |
| 174 | l11 | s[9] | The workflow answers 19 of 20 and cannot recover on T12 | correct | CS "l11 s[9]" |
| 175 | l11 | s[10], summary, quiz[0..2] | A cap bounds cost per filing; 6 messages; 5 calls; 'b', 'a', 'a' is not a repeat | correct | count |
| 176 | l12 | s[0] | A right answer with no required lookup is memory or luck, not evidence | correct | reasoning; l5 |
| 177 | l12 | s[1] | Success needs a right answer and every required tool; T10, T11, T14, T20 fail | correct | CS "l12 s[1]" |
| 178 | l12 | s[2] | SE of a rate is sqrt(p(1-p)/n) = 0.0894; a 95% band of about +/-0.18 | correct | CB 10.3 (Wald interval); CS "l12 s[2]" |
| 179 | l12 | s[3] | Independent steps at 0.95: 0.95^10 = 0.5987; 0.3585 at 20; 0.8179 at 0.99 | correct | product rule; CS "l12 s[3]" |
| 180 | l12 | s[4] | SE 0.0725; the difference of two rates has about 0.10; 5 points on 40 tasks is noise | correct | CS "l12 s[4]" |
| 181 | l12 | s[5] | Paired gain 0.35, SE 0.1094, 3.2 standard errors; the tasks were planted to show it | correct | CS "l12 s[5]" |
| 182 | l12 | s[6] | Answer-only grading reports 0.85 | correct | CS "l12 s[6]" |
| 183 | l12 | s[7] | Require the tools that fetch the facts, not one exact path | correct | reasoning; ops3 `two_paths` |
| 184 | l12 | s[8] prose | Workflow 19 of 20, agent 16; the agent's failures are planted; on the other 16 the agent gets 16 and the workflow 15 | correct | CS "l10 s[3]", "l11 s[9]" |
| 185 | l12 | s[8] key, options | Anthropic's guidelines favour a workflow when the steps are known in advance; difficulty is not the test | correct | BEA as restated in the bundled skill |
| 186 | l12 | s[9] | `score_trajectory`; a failed call does not count as using a tool; a hedge is not a right answer | correct | GA |
| 187 | l12 | s[10] | SE of a proportion divides by n; paired SE uses n - 1; it is smaller than two separate bars when tasks vary in difficulty | correct | CS "l12 s[10].explain"; CB 8.3 |
| 188 | l12 | s[11] | Known steps support a fixed pipeline; 20 steps at 0.95 finish about 36% of weeks | correct | row 179 |
| 189 | l12 | summary, quiz[0..2] | 0.0559; 0.98^15 = 0.7386; right answer without the tool is a failure | correct | derivation |
| 190 | r3 | i[0..9] | 2 errors (enum is case-sensitive); schema bounds; actionable message; 12/14; 8 messages; 8 calls when alternating; 0.0635; 0.5314; require the tools; workflow | correct | derivation; rows 143, 164, 178 |
| 191 | p3 | i[0] parts 0 to 3 | 0.7214; 11.14 expected failures; 0.0709; 5 points is half the SE of the difference | correct | derivation |
| 192 | p3 | i[1], i[2] | 2 errors joined in one message; 5 messages; 3 steps, 1 invalid call, still a success | correct | rows 144, 177 |
| 193 | hw3 | i[0], i[1] | Agent harness and fixed chain; chain solves 19 of 20; a rate of 1.0 gives SE 0 by this formula, a warning | correct | GA; CB 10.3 (Wald at the boundary) |
| 194 | hw3 | i[2] | One turn of the loop in order; raising and unpaired results are the distractors | correct | rows 157, 169 |
| 195 | hw3 | i[3] model, rubric | Against an autonomous rebalancer: known steps, 0.95^20 = 0.36, 0.99^20 = 0.82, scorecard, code-enforced limits, human approval | correct | rows 168, 179, 180 |
| 196 | hw3 | i[4], i[5]; ops3 docstring | 0.97^12 = 0.6938; paired mean 2/30 = 0.0667 with a large SE; the scripted model's behaviours are planted | correct | derivation (SE 0.0667, one standard error) |
