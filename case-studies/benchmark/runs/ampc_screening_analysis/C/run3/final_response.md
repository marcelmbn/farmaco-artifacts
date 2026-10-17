I treated a **positive numeric Ki** as a measured hit. All 1,521 rows have an activity entry: 298 have numeric Ki, 1,149 say “NH,” and 74 say “HB.” I counted NH and HB as tested compounds without a quantified hit because the file gives no numeric Ki for them. This gives an overall hit rate of **298/1,521 (19.6%)**. The file does not define HB, so this choice matters: excluding HB from the denominator would give 298/1,447 (20.6%).

### Docking results

More favorable scores and better ranks were associated with higher hit rates. Score and rank track each other almost exactly in this dataset (Spearman correlation 0.9998), so these are two views of largely the same trend.

| DOCK score (kcal/mol) | Tested | Hits | Hit rate |
|---|---:|---:|---:|
| ≤ −90 | 55 | 29 | 52.7% |
| > −90 to −85 | 417 | 149 | 35.7% |
| > −85 to −80 | 553 | 102 | 18.4% |
| > −80 to −70 | 191 | 11 | 5.8% |
| > −70 | 305 | 7 | 2.3% |

| Global rank | Tested | Hits | Hit rate |
|---|---:|---:|---:|
| ≤ 1,000 | 75 | 37 | 49.3% |
| 1,001–10,000 | 375 | 139 | 37.1% |
| 10,001–100,000 | 628 | 110 | 17.5% |
| 100,001–1,000,000 | 66 | 4 | 6.1% |
| > 1,000,000 | 377 | 8 | 2.1% |

The ranges are broad, readable score intervals and orders of magnitude in rank; each boundary belongs to the better ranked or more favorable score group.

### Selection strategies and potency

| Selection label | Tested | Hits | Hit rate | Median hit Ki | Hits with Ki ≤ 10 µM |
|---|---:|---:|---:|---:|---:|
| Automatic | 776 | 149 | 19.2% | 172.63 µM | 3 |
| Automatic/manual | 560 | 104 | 18.6% | 139.05 µM | 3 |
| Manual | 174 | 45 | 25.9% | 61.01 µM | 10 |

Eleven compounds have no selection label; none has a numeric Ki, and they are excluded from the strategy comparison. Across all 298 measured hits, median Ki was **143.07 µM** (range 0.46–464.83 µM); 16 had Ki ≤ 10 µM.

Within similar score ranges, manual selection generally retained its advantage. At scores **> −90 to −85**, manual picks yielded 21/43 hits (48.8%), versus 83/243 (34.2%) automatic and 45/131 (34.4%) automatic/manual. At **> −85 to −80**, the corresponding figures were 17/67 (25.4%), 42/225 (18.7%), and 43/258 (16.7%). The rank ranges show the same pattern: at ranks **1,001–10,000**, manual yielded 18/38 (47.4%) versus 79/219 (36.1%) automatic and 42/118 (35.6%) automatic/manual.

**Best scores and ranks were associated with the highest chance of any measured hit.** Manual selection was associated with a modestly higher overall hit rate and a more marked concentration of stronger hits: it found 10 of the 16 hits at Ki ≤ 10 µM despite accounting for 174 of 1,521 tested compounds. These are observational comparisons of selected, tested compounds; they do not establish that the selection method caused the difference.