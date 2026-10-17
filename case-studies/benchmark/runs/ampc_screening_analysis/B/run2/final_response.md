## AmpC screening results

I defined a **confirmed hit** as a compound with a numeric Ki in the file. All 1,521 rows are included in the screened-compound denominator; the 1,149 `NH` and 74 `HB` entries are **not counted as confirmed hits**, but neither code is treated as a measured Ki or proof of inactivity. More-negative DOCK scores and lower global ranks are better. The score and rank bands below are descriptive ranges, not independent tests of predictive value.

| DOCK score (kcal/mol) | Screened | Numeric-Ki hits | Hit rate |
|---|---:|---:|---:|
| ≤ −90 | 55 | 29 | 52.7% |
| > −90 to −85 | 417 | 149 | 35.7% |
| > −85 to −80 | 553 | 102 | 18.4% |
| > −80 to −70 | 191 | 11 | 5.8% |
| > −70 | 305 | 7 | 2.3% |

| Global rank | Screened | Numeric-Ki hits | Hit rate |
|---|---:|---:|---:|
| ≤ 1,000 | 75 | 37 | 49.3% |
| 1,001–10,000 | 375 | 139 | 37.1% |
| 10,001–100,000 | 628 | 110 | 17.5% |
| 100,001–1,000,000 | 66 | 4 | 6.1% |
| > 1,000,000 | 377 | 8 | 2.1% |

| Selection label | Screened | Hits | Hit rate | Hits with Ki ≤ 10 µM | Median hit Ki |
|---|---:|---:|---:|---:|---:|
| Automatic | 776 | 149 | 19.2% | 3 | 172.6 µM |
| Automatic/manual | 560 | 104 | 18.6% | 3 | 139.1 µM |
| Manual | 174 | 45 | 25.9% | 10 | 61.0 µM |
| Missing label | 11 | 0 | 0% | 0 | — |

Across all groups, **298 compounds had numeric Ki values** (19.6% confirmed-hit yield). Their Ki values ranged from **0.46 to 464.83 µM**, with a median of **143.1 µM**; 107 were ≤100 µM and 16 were ≤10 µM.

Comparing selection methods *within* score bands reduces, but does not eliminate, differences in docking-score mix. At scores >−90 to −85, manual selection found **21/43 hits (48.8%)**, versus **83/243 (34.2%)** automatic and **45/131 (34.4%)** combined. At >−85 to −80, the corresponding results were **17/67 (25.4%)**, **42/225 (18.7%)**, and **43/258 (16.7%)**. The same pattern appears at ranks 10,001–100,000: **21/81 (25.9%)** manual, **45/253 (17.8%)** automatic, and **44/290 (15.2%)** combined.

**Bottom line:** Better docking scores and ranks were strongly associated with higher confirmed-hit yield. Manual selections had the highest overall yield and accounted for **10 of the 16 ≤10 µM hits**, despite being the smallest labeled group; their measured hits also had the lowest median Ki. These are associations in the selected compounds, not evidence that manual selection itself caused better activity.