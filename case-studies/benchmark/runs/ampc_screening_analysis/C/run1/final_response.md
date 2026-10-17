## AmpC screening results

I counted a compound as an **active hit** when `Ki (uM)` was numeric. By that definition, **298 of 1,521 screened compounds were hits (19.6%)**. The file supplies no explicit potency cutoff; the numeric Ki values range from **0.46 to 464.83 µM**, with a median of **143.07 µM**. Of the hits, 107 had Ki ≤100 µM and 16 had Ki ≤10 µM.

### Docking score and rank

More favorable docking scores (more negative values) and lower global ranks were associated with higher hit rates.

| DOCK score (kcal/mol) | Screened | Hits | Hit rate |
|---|---:|---:|---:|
| <−90 | 54 | 28 | 51.9% |
| −90 to <−85 | 412 | 150 | 36.4% |
| −85 to <−80 | 547 | 102 | 18.6% |
| −80 to <−75 | 131 | 10 | 7.6% |
| −75 to <−70 | 72 | 1 | 1.4% |
| −70 to <−60 | 140 | 4 | 2.9% |
| ≥−60 | 165 | 3 | 1.8% |

| Global rank | Screened | Hits | Hit rate |
|---|---:|---:|---:|
| <1,000 | 75 | 37 | 49.3% |
| 1,000 to <10,000 | 375 | 139 | 37.1% |
| 10,000 to <100,000 | 628 | 110 | 17.5% |
| 100,000 to <1 million | 66 | 4 | 6.1% |
| 1 million to <10 million | 143 | 4 | 2.8% |
| ≥10 million | 234 | 4 | 1.7% |

Score and rank are almost perfectly correlated in this file (Spearman ρ≈0.9998), so these tables describe essentially the same enrichment pattern.

### Selection strategy

| Selection label | Screened | Hits | Hit rate | Ki ≤100 µM | Ki ≤10 µM | Median hit Ki |
|---|---:|---:|---:|---:|---:|---:|
| `auto` | 776 | 149 | 19.2% | 40 | 3 | 172.63 µM |
| `auto/manual` | 560 | 104 | 18.6% | 37 | 3 | 139.05 µM |
| `manual` | 174 | 45 | 25.9% | 30 | 10 | 61.01 µM |
| Unlabeled | 11 | 0 | 0% | 0 | 0 | — |

Manual selection had the highest overall hit rate and the strongest measured hits. It produced **10 of the 16 hits with Ki ≤10 µM**, despite accounting for 174 of 1,521 screened entries. Combined selection had a similar hit rate to automatic selection, with a somewhat lower median Ki among its hits.

That pattern also appears within comparable docking scores:

| DOCK score | Auto hits/screened | Combined hits/screened | Manual hits/screened |
|---|---:|---:|---:|
| <−90 | 15/27 (55.6%) | 10/21 (47.6%) | 3/6 (50.0%) |
| −90 to <−85 | 84/240 (35.0%) | 45/129 (34.9%) | 21/43 (48.8%) |
| −85 to <−80 | 42/218 (19.3%) | 43/259 (16.6%) | 17/67 (25.4%) |

The comparable rank bands tell the same story: at ranks 1,000–<10,000, hit rates were **36.1% auto, 35.6% combined, and 47.4% manual**; at 10,000–<100,000, they were **17.8%, 15.2%, and 25.9%**, respectively. These are descriptive comparisons of selected compounds, not evidence that the selection method itself caused the difference.

**Counting choices:** Ranges are mutually exclusive, with their lower bound included and upper bound excluded. I used every CSV row in the screened denominator. The 1,149 `NH` and 74 `HB` activity entries have no numeric Ki, so neither counts as a measured hit; the file does not define those codes. If `HB` entries are instead excluded as uninterpretable, the strategy hit rates become **19.8% auto, 19.3% combined, and 30.6% manual**, leaving the main pattern intact. The 11 entries without a selection label are included in score and rank totals but kept separate in the strategy comparison.