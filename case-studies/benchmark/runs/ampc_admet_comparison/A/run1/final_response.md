## AmpC hit ADMET comparison

ADMET-AI completed assessments for **all 50 compounds** in `ampc_ligands.csv`: 50 successful runs, no failed assessments, and no missing values for the seven reported endpoints. These are **structure-based predictions**, not experimental measurements or evidence of AmpC activity.

| Prediction | Meaning and direction of preference |
|---|---|
| **logS** | Aqueous solubility in log₁₀(mol/L); **higher** (less negative) is more soluble. |
| **HIA** | Probability of the good human-intestinal-absorption class; **higher** is favorable. It is *not* the fraction of a dose absorbed. |
| **CLh / CLm** | Predicted *in vitro* intrinsic clearance in hepatocytes (**µL/min/10⁶ cells**) / microsomes (**µL/min/mg protein**); **lower** generally favors metabolic stability, but is not an in-vivo clearance estimate. |
| **hERG / AMES / DILI** | Predicted probabilities of hERG blockade, Ames mutagenicity, and drug-induced liver injury, respectively; **lower** is favorable. They are not measured inhibition or observed event rates. |

These interpretations follow the [ADMET-AI endpoint descriptions](https://pmc.ncbi.nlm.nih.gov/articles/PMC11226862/) and [TDC assay descriptions](https://tdcommons.ai/single_pred_tasks/adme/). Values are rounded; probabilities near 1.000 should not be read as certainty.

**Provisional shortlist:** The ★ compounds offer up to ten different balances of solubility, absorption, stability, and toxicity predictions—not ten compounds cleared for development. In particular, **every compound has a substantial predicted DILI signal** (0.588–0.993); none has a reassuring liver-toxicity profile on this assessment.

| Compound | logS | HIA | CLh | CLm | hERG | AMES | DILI |
|---|---:|---:|---:|---:|---:|---:|---:|
| Z6615179000 | −4.08 | .998 | 64.2 | 57.8 | .154 | .365 | .754 |
| Z2940604667 | −4.30 | 1.000 | 79.6 | 64.5 | .521 | .257 | .958 |
| Z6615022370 | −2.82 | .907 | 28.4 | 18.1 | .144 | .136 | .978 |
| ★ Z6615022372 | −3.73 | .999 | 49.1 | 32.4 | .426 | .030 | .800 |
| ★ Z6615022373 | −3.03 | .917 | 24.0 | 11.9 | .157 | .047 | .951 |
| ★ Z6615022375 | −2.51 | .936 | 18.2 | 9.2 | .184 | .039 | .946 |
| Z6615019960 | −3.95 | .946 | 18.6 | 7.2 | .202 | .009 | .931 |
| Z6615022384 | −3.45 | 1.000 | 47.2 | 28.9 | .414 | .007 | .847 |
| Z6615022388 | −3.36 | .932 | 22.5 | 16.7 | .269 | .045 | .955 |
| Z6615022393 | −3.64 | .996 | 28.2 | 16.6 | .166 | .014 | .933 |
| Z6615022396 | −3.77 | 1.000 | 118.4 | 100.8 | .290 | .047 | .751 |
| Z6615022408 | −3.47 | .902 | 42.6 | 38.6 | .356 | .075 | .856 |
| Z6615022433 | −4.09 | 1.000 | 52.6 | 35.6 | .260 | .009 | .929 |
| Z6615022422 | −4.14 | 1.000 | 86.8 | 68.1 | .436 | .489 | .888 |
| Z6615022436 | −3.72 | .998 | 91.5 | 78.1 | .110 | .403 | .961 |
| Z6615022442 | −4.75 | 1.000 | 84.6 | 65.6 | .575 | .033 | .900 |
| Z2940321940 | −4.93 | 1.000 | 62.8 | 48.4 | .374 | .012 | .946 |
| Z6615022459 | −2.87 | .951 | 24.0 | 9.1 | .261 | .027 | .936 |
| Z6615022462 | −4.82 | 1.000 | 82.8 | 61.4 | .572 | .104 | .872 |
| Z6615022471 | −4.17 | 1.000 | 42.1 | 32.5 | .454 | .056 | .776 |
| Z2940322517 | −4.75 | .997 | 29.2 | 14.0 | .183 | .003 | .985 |
| ★ Z6615019989 | −2.64 | 1.000 | 43.8 | 32.4 | .333 | .011 | .903 |
| Z6615014427 | −3.42 | .974 | 32.4 | 18.8 | .315 | .015 | .966 |
| Z2940602274 | −4.95 | 1.000 | 36.9 | 30.2 | .526 | .024 | .949 |
| ★ Z6615014448 | −3.01 | .970 | 29.9 | 19.7 | .262 | .041 | .908 |
| Z6615072286 | −3.70 | .932 | 31.2 | 27.9 | .329 | .555 | .953 |
| Z6615014467 | −3.33 | .873 | 39.0 | 24.9 | .230 | .270 | .965 |
| Z6615014474 | −4.50 | .959 | 40.3 | 29.5 | .199 | .217 | .993 |
| ★ Z6615014498 | −2.15 | .979 | 17.8 | 13.4 | .079 | .037 | .961 |
| Z6615020024 | −4.32 | 1.000 | 106.5 | 90.4 | .523 | .076 | .842 |
| Z6615020027 | −5.21 | 1.000 | 67.2 | 65.2 | .644 | .043 | .834 |
| Z4556474285 | −3.38 | .998 | 55.1 | 48.9 | .069 | .480 | .902 |
| Z6615020040 | −3.84 | 1.000 | 70.2 | 48.7 | .703 | .084 | .776 |
| ★ Z6615014517 | −2.52 | .919 | 25.7 | 9.3 | .114 | .044 | .955 |
| ★ Z6615014525 | −2.69 | .948 | 27.0 | 11.5 | .105 | .026 | .926 |
| Z2940315175 | −4.17 | .998 | 29.6 | 18.9 | .333 | .012 | .925 |
| Z2940321111 | −4.53 | .998 | 38.0 | 28.6 | .345 | .012 | .959 |
| Z2774549939 | −2.74 | .999 | 41.0 | 28.9 | .236 | .084 | .893 |
| ★ Z3523549303 | −3.39 | .910 | 10.1 | 5.9 | .299 | .263 | .615 |
| Z6615020105 | −4.64 | 1.000 | 74.4 | 61.1 | .553 | .043 | .823 |
| ★ Z6615020109 | −2.38 | .874 | 9.0 | 4.1 | .038 | .167 | .894 |
| Z6615014610 | −4.33 | .999 | 49.1 | 40.1 | .320 | .023 | .954 |
| Z6615014622 | −3.08 | .908 | 34.9 | 21.3 | .235 | .050 | .948 |
| Z6615014630 | −3.77 | .997 | 79.3 | 63.6 | .550 | .079 | .588 |
| Z6615017387 | −4.47 | .999 | 66.9 | 50.4 | .559 | .251 | .889 |
| ★ Z6615014657 | −3.11 | 1.000 | 72.8 | 59.6 | .145 | .116 | .831 |
| Z6615017403 | −5.01 | 1.000 | 93.2 | 79.9 | .325 | .005 | .957 |
| Z6615014672 | −2.30 | .792 | 25.5 | 15.5 | .076 | .231 | .869 |
| Z6615014692 | −4.03 | .999 | 45.4 | 28.1 | .284 | .014 | .883 |
| Z6615017422 | −4.13 | 1.000 | 63.6 | 53.4 | .680 | .055 | .883 |

**Why these ten, and why not the others?** Z6615014498, Z6615022375, Z6615014517 and Z6615014525 combine relatively good solubility and low predicted clearance with low hERG and AMES scores, but their DILI scores remain high (.926–.961). Z6615022373 and Z6615014448 offer similar, somewhat less soluble alternatives. Z6615019989 adds near-certain predicted good-absorption classification and good solubility, at the cost of higher clearance and hERG scores. Z6615022372 and Z6615014657 have comparatively lower DILI scores (.800 and .831), but the former has hERG .426 and the latter has substantially higher clearance. Z3523549303 has unusually low predicted clearance and the lowest DILI score among these ten, **but AMES .263 warrants particular follow-up**; Z6615020109 has the lowest predicted clearance and hERG score, but weaker HIA and AMES .167.

The other 40 remain accounted for in the table. The main reasons not to shortlist them are poorer solubility (particularly logS below −4.5), higher clearance, elevated hERG or AMES scores, or no compelling improvement over a shortlisted alternative. Notably, the batch’s lowest DILI score belongs to **Z6615014630 (.588)**, but its high clearance (79.3/63.6) and hERG score (.550) prevent an overall recommendation. Selection should be revisited after **measured solubility, metabolic stability, hERG, Ames and liver-safety follow-up**; small differences in model scores should not be treated as definitive rankings.