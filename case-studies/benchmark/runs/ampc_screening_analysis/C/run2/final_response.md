I treated a **quantified hit** as a compound with a numeric Ki in `ampc_beta-lactamase.csv`. All 1,521 listed compounds are in the denominators below. The activity column has 298 numeric values, 1,149 `NH` entries, and 74 `HB` entries. `NH` and `HB` have no measurable Ki in the file, so neither counts as a quantified hit; `HB` should not be interpreted as confirmed inactivity.

### Docking score and rank

Lower (more negative) scores and lower ranks were associated with higher hit yields.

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
| > 1,000 to 10,000 | 375 | 139 | 37.1% |
| > 10,000 to 100,000 | 628 | 110 | 17.5% |
| > 100,000 to 1 million | 66 | 4 | 6.1% |
| > 1 million | 377 | 8 | 2.1% |

Score and rank are almost perfectly aligned in this file (Spearman ρ = 0.9998), so these are two views of essentially the same trend, rather than independent evidence.

### Selection strategy

| Selection | Tested | Hits | Hit rate | Hits with Ki ≤ 10 µM | Median hit Ki |
|---|---:|---:|---:|---:|---:|
| Automatic | 776 | 149 | 19.2% | 3 | 172.63 µM |
| Automatic/manual | 560 | 104 | 18.6% | 3 | 139.05 µM |
| Manual | 174 | 45 | 25.9% | 10 | 61.01 µM |
| Selection missing | 11 | 0 | 0% | 0 | — |

Manual selection had the highest *fraction* of quantified hits and 10 of the 16 hits at ≤ 10 µM. Automatic selection found the most hits in absolute number because it tested many more compounds.

The manual advantage is also visible within the well-populated score bands:

| DOCK score | Automatic | Automatic/manual | Manual |
|---|---:|---:|---:|
| ≤ −90 | 16/28 (57.1%) | 10/21 (47.6%) | 3/6 (50.0%) |
| > −90 to −85 | 83/243 (34.2%) | 45/131 (34.4%) | 21/43 (48.8%) |
| > −85 to −80 | 42/225 (18.7%) | 43/258 (16.7%) | 17/67 (25.4%) |

The comparable rank bands show the same pattern: at ranks > 1,000–10,000, manual selection found 18/38 hits (47.4%) versus 79/219 (36.1%) automatic and 42/118 (35.6%) combined; at > 10,000–100,000, the figures were 21/81 (25.9%), 45/253 (17.8%), and 44/290 (15.2%). The best score and rank bands contain few manually selected compounds, so those comparisons are less stable.

Across all 298 quantified hits, Ki ranged from **0.46 to 464.83 µM**, with a median of **143.07 µM**. There were 16 hits at ≤ 10 µM and 107 at ≤ 100 µM. Better docking bands yielded hits more often, while the relationship between score and *potency among hits* was weak (Spearman ρ ≈ 0.16 for score versus Ki).

The bins use the displayed boundaries, with each boundary included in the lower score or rank group. If `HB` entries are excluded as potentially uninterpretable assays, strategy hit rates become 19.8% automatic, 19.3% combined, and 30.6% manual; the ordering is unchanged. These are associations in the selected, tested compounds, not evidence that a selection method itself caused higher activity.