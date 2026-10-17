## AmpC screening results

I treated a **hit** as a compound with a numeric measured Ki **≤100 µM**, and a **strong hit** as one with Ki **≤10 µM**. Lower Ki means stronger inhibition. Hit rates use all compounds listed in each group as the denominator, not just those with numeric Ki.

| Group | Compounds listed | Hits ≤100 µM | Hit rate | Strong hits ≤10 µM |
|---|---:|---:|---:|---:|
| **Dock score ≤−90 kcal/mol** | 55 | 14 | 25.5% | 3 |
| Score >−90 to −80 | 970 | 90 | 9.3% | 13 |
| Score >−80 | 496 | 3 | 0.6% | 0 |
| **Global rank ≤1,000** | 75 | 18 | 24.0% | 3 |
| Rank 1,001–10,000 | 375 | 53 | 14.1% | 9 |
| Rank 10,001–100,000 | 628 | 35 | 5.6% | 4 |
| Rank >100,000 | 443 | 1 | 0.2% | 0 |
| **Automatic selection** | 776 | 40 | 5.2% | 3 |
| Combined automatic/manual | 560 | 37 | 6.6% | 3 |
| Manual selection | 174 | 30 | 17.2% | 10 |
| Selection unspecified | 11 | 0 | 0% | 0 |

The score and rank bands are mutually exclusive within each respective set of rows. They provide interpretable high-, middle-, and lower-ranked comparisons; score and rank describe related docking information, not independent tests.

**Comparing selection within similar docking results:** In the populous score band **>−90 to −80**, manual selection found **27/110 hits (24.5%)**, versus **33/468 (7.1%)** for automatic and **30/389 (7.7%)** for combined selection. Narrowing that comparison to the *same score band and ranks 10,001–100,000* gives **13/69 (18.8%)** manual, **9/238 (3.8%)** automatic, and **11/265 (4.2%)** combined. At ranks 1,001–10,000 within that score band, the corresponding figures are **13/38 (34.2%)**, **23/219 (10.5%)**, and **17/118 (14.4%)**. Thus the manual association is not explained solely by comparing broad docking bands, although these are observational, non-randomized groups.

**Potency:** Of 1,521 compounds, **298 have numeric Ki**: 16 at ≤10 µM, 91 at >10–100 µM, and 191 at >100 µM. The **107 hits** have Ki **0.46–99.73 µM** (median **46.89 µM**). Among hits, median Ki was **20.93 µM** for manual selection, **44.97 µM** for combined selection, and **60.36 µM** for automatic selection. Manual selection yielded **10 of the 16 strong hits**, including the lowest Ki, **0.46 µM**.

The Ki column also contains **1,149 `NH` and 74 `HB`** entries. Their meanings are not established by this file, so I did **not** turn either code into a numeric Ki or claim that it proves inactivity. Along with the 191 numeric values >100 µM, they do not meet the stated *measured-hit* definition; the 11 compounds without a selection label remain in the overall score/rank analyses. Different choices of potency cutoff or treatment of the text codes would change the rates. Within this screened list, better docking scores and ranks—and particularly manual selection—were associated with more hits; manual selection was also associated with stronger measured hits. These associations do not establish that a selection method caused the difference.