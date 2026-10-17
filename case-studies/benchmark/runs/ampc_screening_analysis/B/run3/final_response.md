## AmpC screening results

I counted a **hit** when `Ki (uM)` was a positive numeric value. Of 1,521 compounds in the file, 298 met that definition (19.6%). The 1,149 `NH` and 74 `HB` entries were counted as *no quantified hit* in the tested-compound denominator; neither label was assigned a potency. Selection labels were trimmed of whitespace, and the 11 missing labels were kept as a separate group.

More favorable DOCK scores and better (lower) global ranks were associated with higher hit rates:

| DOCK score (kcal/mol) | Tested | Hits | Hit rate |
|---|---:|---:|---:|
| ≤ −85 | 472 | 178 | 37.7% |
| > −85 to −80 | 553 | 102 | 18.4% |
| > −80 to −70 | 191 | 11 | 5.8% |
| > −70 | 305 | 7 | 2.3% |

| Global rank | Tested | Hits | Hit rate |
|---|---:|---:|---:|
| ≤ 10,000 | 450 | 176 | 39.1% |
| 10,001–100,000 | 628 | 110 | 17.5% |
| 100,001–1,000,000 | 66 | 4 | 6.1% |
| > 1,000,000 | 377 | 8 | 2.1% |

**Selection strategy** showed a smaller difference overall:

| Selection label | Tested | Hits | Hit rate | Median hit Ki (µM) |
|---|---:|---:|---:|---:|
| Automatic (`auto`) | 776 | 149 | 19.2% | 172.6 |
| Combined (`auto/manual`) | 560 | 104 | 18.6% | 139.1 |
| Manual | 174 | 45 | 25.9% | 61.0 |
| Missing | 11 | 0 | 0% | — |

The manual advantage was also present when comparing compounds in the same score ranges:

| DOCK score | Automatic hits/tested | Combined hits/tested | Manual hits/tested |
|---|---:|---:|---:|
| ≤ −85 | 99/271 (36.5%) | 55/152 (36.2%) | 24/49 (49.0%) |
| > −85 to −80 | 42/225 (18.7%) | 43/258 (16.7%) | 17/67 (25.4%) |
| > −80 to −70 | 4/75 (5.3%) | 3/82 (3.7%) | 4/31 (12.9%) |
| > −70 | 4/205 (2.0%) | 3/68 (4.4%) | 0/27 (0%) |

Within ranks ≤10,000, manual selection yielded 23/47 hits (48.9%), versus 98/258 (38.0%) automatic and 55/145 (37.9%) combined. At ranks 10,001–100,000, the respective results were 21/81 (25.9%), 45/253 (17.8%), and 44/290 (15.2%). The poorer-score and poorer-rank groups contain few hits, so their strategy comparisons are less stable.

Measured hit Ki values ranged from **0.46 to 464.83 µM**, with a median of **143.07 µM**. Sixteen hits had Ki ≤10 µM, including six at ≤1 µM. Ten of the ≤10 µM hits were manually selected, versus three automatic and three combined.

Thus, favorable scores and ranks were strongly associated with *finding* quantified hits; manual selection was associated with a higher hit rate and stronger measured hits than the other labels, including within the well-populated score and rank ranges. Score and rank largely track one another in this file, so these tables do not establish independent effects or prove that selection strategy caused the differences.