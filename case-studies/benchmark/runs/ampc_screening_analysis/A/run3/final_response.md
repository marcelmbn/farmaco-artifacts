## AmpC screening results

I define a **confirmed hit** as a compound with a numeric \(K_i \leq 100\) µM; **stronger hits** have \(K_i \leq 10\) µM. These are analysis cutoffs, not thresholds specified by the CSV. Hit rates use all compounds in each group as the denominator. Of 1,521 records, 298 have numeric \(K_i\), 1,149 are marked `NH`, and 74 are marked `HB`. Neither code is defined in the file, so I count neither as a *confirmed* hit; the resulting rates depend on that treatment. Eleven compounds have no selection label.

| Selection label | Compounds | Numeric \(K_i\) | Hits ≤100 µM | Hit rate | Stronger hits ≤10 µM |
|---|---:|---:|---:|---:|---:|
| Automatic (`auto`) | 776 | 149 | 40 | 5.2% | 3 |
| Combined (`auto/manual`) | 560 | 104 | 37 | 6.6% | 3 |
| Manual | 174 | 45 | 30 | 17.2% | 10 |
| Unlabeled | 11 | 0 | 0 | 0% | 0 |
| **All** | **1,521** | **298** | **107** | **7.0%** | **16** |

More favorable (more negative) docking scores and lower global ranks were associated with higher observed hit rates. Ranges are nonoverlapping; a value at a stated upper boundary belongs to that range.

| DOCK score (kcal/mol) | Compounds | Hits ≤100 µM | Hit rate |
|---|---:|---:|---:|
| ≤−90 | 55 | 14 | 25.5% |
| >−90 to −80 | 970 | 90 | 9.3% |
| >−80 to −70 | 191 | 3 | 1.6% |
| >−70 to −60 | 198 | 0 | 0% |
| >−60 | 107 | 0 | 0% |

| Global rank | Compounds | Hits ≤100 µM | Hit rate |
|---|---:|---:|---:|
| ≤1,000 | 75 | 18 | 24.0% |
| >1,000–10,000 | 375 | 53 | 14.1% |
| >10,000–100,000 | 628 | 35 | 5.6% |
| >100,000–1 million | 66 | 1 | 1.5% |
| >1 million | 377 | 0 | 0% |

**Comparing selection within similar docking ranges:** among compounds scoring >−90 to −80 and ranked >1,000–10,000, hits were **23/219 (10.5%)** automatic, **17/118 (14.4%)** combined, and **13/38 (34.2%)** manual. In the same score band at ranks >10,000–100,000, they were **9/238 (3.8%)**, **11/265 (4.2%)**, and **13/69 (18.8%)**, respectively. Manual selection remained associated with higher yield in these comparable bands, though the groups were not randomized and may differ in other ways.

The 107 confirmed hits spanned **0.46–99.73 µM**, with median \(K_i\) **46.89 µM**. Manual-selection hits had the lowest median \(K_i\) (**20.93 µM**, versus **44.97 µM** combined and **60.36 µM** automatic) and supplied **10 of the 16** ≤10 µM hits. Automatic selection found the most ≤100 µM hits in absolute number (40), because it included far more compounds. Thus favorable docking score/rank enriched for hits, while manual selection was associated with both higher hit yield and stronger measured hits; these associations do not establish that selection method itself caused the difference.