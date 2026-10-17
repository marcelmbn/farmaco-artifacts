## AmpC screening results

I defined a **quantifiable hit** as a tested compound with a positive, numeric `Ki (uM)` value. All 1,521 rows were included as tested compounds. The 1,149 `NH` and 74 `HB` entries have no numeric Ki, so they count as *not quantifiable hits*—not as measured zero activity. This definition yields **298/1,521 hits (19.6%)**; it does not imply that every hit is potent.

Ranges below are nonoverlapping. More-negative DOCK scores and lower global ranks are the favorable directions. Global rank describes the larger docking screen, not rank among these 1,521 tested compounds.

| DOCK score (kcal/mol) | Tested | Hits | Hit rate |
|---|---:|---:|---:|
| < −90 | 54 | 28 | 51.9% |
| −90 to < −85 | 412 | 150 | 36.4% |
| −85 to < −80 | 547 | 102 | 18.6% |
| −80 to < −75 | 131 | 10 | 7.6% |
| −75 to < −70 | 72 | 1 | 1.4% |
| −70 to < −60 | 140 | 4 | 2.9% |
| ≥ −60 | 165 | 3 | 1.8% |

| Global rank | Tested | Hits | Hit rate |
|---|---:|---:|---:|
| < 1,000 | 75 | 37 | 49.3% |
| 1,000–< 10,000 | 375 | 139 | 37.1% |
| 10,000–< 100,000 | 628 | 110 | 17.5% |
| 100,000–< 1 million | 66 | 4 | 6.1% |
| 1–< 10 million | 143 | 4 | 2.8% |
| ≥ 10 million | 234 | 4 | 1.7% |

**Selection strategy** was taken from the otherwise unnamed final column; `auto/manual` was kept as a combined category rather than assigned to either strategy.

| Selection | Tested | Hits | Hit rate | Median hit Ki (µM) | Hits with Ki < 10 µM |
|---|---:|---:|---:|---:|---:|
| Automatic | 776 | 149 | 19.2% | 172.63 | 3 |
| Combined auto/manual | 560 | 104 | 18.6% | 139.05 | 3 |
| Manual | 174 | 45 | 25.9% | 61.01 | 10 |
| Unspecified | 11 | 0 | 0% | — | 0 |

The 298 measured hits span **0.46–464.83 µM** (median **143.07 µM**); **16** have Ki < 10 µM and **107** have Ki < 100 µM. Thus, a numeric-Ki hit is often a relatively weak inhibitor.

Comparisons within favorable, similar docking ranges still favor manual selection. At scores **−90 to < −85**, manual selection yielded **21/43 (48.8%)**, versus **84/240 (35.0%)** automatic and **45/129 (34.9%)** combined. At **−85 to < −80**, the corresponding figures were **17/67 (25.4%)**, **42/218 (19.3%)**, and **43/259 (16.6%)**. Likewise, within global ranks **1,000–< 10,000**, manual yielded **18/38 (47.4%)**, versus **79/219 (36.1%)** automatic and **42/118 (35.6%)** combined.

**Bottom line:** Favorable scores and ranks were strongly associated with finding quantifiable hits, while manual selection was associated with a higher hit rate and more sub-10-µM hits, including within comparable favorable ranges. Score and rank largely track one another (correlation of score with log₁₀ rank ≈ **0.95**), so these are not independent findings. The strategy comparisons are observational, not evidence that manual review itself caused the improvement.