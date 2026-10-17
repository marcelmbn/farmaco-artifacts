## AmpC hit ADMET comparison

ADMET-AI returned **all seven requested endpoint predictions for all 50 compounds**: 50 successful assessments, **0 failed**, and **0 missing predictions**. The ten compounds marked ★ are a *relative follow-up shortlist*, not compounds cleared for safety. Every compound has a predicted DILI score above 0.5, so **none has a reassuring predicted liver-toxicity profile**.

### How to read the scores

| Column | Meaning | Favorable direction |
|---|---|---|
| Sol | Aqueous solubility, log₁₀(mol/L); −3 means approximately 1 mmol/L | **Higher** (less negative) |
| HIA | Score for the intestinal-absorption-positive class; **not** the fraction of a dose absorbed | **Higher** |
| Mic / Hep | Predicted intrinsic clearance in microsomes (**µL/min/mg protein**) / hepatocytes (**µL/min/10⁶ cells**) | Generally **lower** for metabolic stability; these are different assays, not whole-body clearance |
| hERG / AMES / DILI | Scores for hERG blockade, Ames mutagenicity, and drug-induced liver injury positive classes | **Lower** |

The 0–1 classification outputs are **model scores**, not measured event rates or clinical probabilities. Solubility and clearance are regression predictions. The stored metric records did not supply units; the endpoint units above follow the [ADMET-AI/TDC endpoint definitions](https://tdcommons.ai/single_pred_tasks/adme/).

### All compounds

Values are rounded. **Mic/Hep** gives the two clearance predictions in the order defined above.

| Compound | Sol | HIA | Mic/Hep | hERG | AMES | DILI |
|---|---:|---:|---:|---:|---:|---:|
| Z6615179000 | −4.08 | .998 | 57.8/64.2 | .154 | .365 | .754 |
| Z2940604667 | −4.30 | 1.000 | 64.5/79.6 | .521 | .257 | .958 |
| Z6615022370 | −2.82 | .907 | 18.1/28.4 | .144 | .136 | .978 |
| ★ Z6615022372 | −3.73 | .999 | 32.4/49.1 | .426 | .030 | .800 |
| Z6615022373 | −3.03 | .917 | 11.9/24.0 | .157 | .047 | .951 |
| Z6615022375 | −2.51 | .936 | 9.2/18.2 | .184 | .039 | .946 |
| Z6615019960 | −3.95 | .946 | 7.2/18.6 | .202 | .009 | .931 |
| ★ Z6615022384 | −3.45 | 1.000 | 28.9/47.2 | .414 | .007 | .847 |
| Z6615022388 | −3.36 | .932 | 16.7/22.5 | .269 | .045 | .955 |
| Z6615022393 | −3.64 | .996 | 16.6/28.2 | .166 | .014 | .933 |
| Z6615022396 | −3.77 | 1.000 | 100.8/118.4 | .290 | .047 | .751 |
| Z6615022408 | −3.47 | .902 | 38.6/42.6 | .356 | .075 | .856 |
| Z6615022433 | −4.09 | 1.000 | 35.6/52.6 | .260 | .009 | .929 |
| Z6615022422 | −4.14 | 1.000 | 68.1/86.8 | .436 | .489 | .888 |
| Z6615022436 | −3.72 | .998 | 78.1/91.5 | .110 | .403 | .961 |
| Z6615022442 | −4.75 | 1.000 | 65.6/84.6 | .575 | .033 | .900 |
| Z2940321940 | −4.93 | 1.000 | 48.4/62.8 | .374 | .012 | .946 |
| Z6615022459 | −2.87 | .951 | 9.1/24.0 | .261 | .027 | .936 |
| Z6615022462 | −4.82 | 1.000 | 61.4/82.8 | .572 | .104 | .872 |
| Z6615022471 | −4.17 | 1.000 | 32.5/42.1 | .454 | .056 | .776 |
| Z2940322517 | −4.75 | .997 | 14.0/29.2 | .183 | .003 | .985 |
| ★ Z6615019989 | −2.64 | 1.000 | 32.4/43.8 | .333 | .011 | .903 |
| Z6615014427 | −3.42 | .974 | 18.8/32.4 | .315 | .015 | .966 |
| Z2940602274 | −4.95 | 1.000 | 30.2/36.9 | .526 | .024 | .949 |
| ★ Z6615014448 | −3.01 | .970 | 19.7/29.9 | .262 | .041 | .908 |
| Z6615072286 | −3.70 | .932 | 27.9/31.2 | .329 | .555 | .953 |
| Z6615014467 | −3.33 | .873 | 24.9/39.0 | .230 | .270 | .965 |
| Z6615014474 | −4.50 | .959 | 29.5/40.3 | .199 | .217 | .993 |
| Z6615014498 | −2.15 | .979 | 13.4/17.8 | .079 | .037 | .961 |
| Z6615020024 | −4.32 | 1.000 | 90.4/106.5 | .523 | .076 | .842 |
| Z6615020027 | −5.21 | 1.000 | 65.2/67.2 | .644 | .043 | .834 |
| Z4556474285 | −3.38 | .998 | 48.9/55.1 | .069 | .480 | .902 |
| Z6615020040 | −3.84 | 1.000 | 48.7/70.2 | .703 | .084 | .776 |
| Z6615014517 | −2.52 | .919 | 9.3/25.7 | .114 | .044 | .955 |
| ★ Z6615014525 | −2.69 | .948 | 11.5/27.0 | .105 | .026 | .926 |
| Z2940315175 | −4.17 | .998 | 18.9/29.6 | .333 | .012 | .925 |
| Z2940321111 | −4.53 | .998 | 28.6/38.0 | .345 | .012 | .959 |
| ★ Z2774549939 | −2.74 | .999 | 28.9/41.0 | .236 | .084 | .893 |
| ★ Z3523549303 | −3.39 | .910 | 5.9/10.1 | .299 | .263 | .615 |
| Z6615020105 | −4.64 | 1.000 | 61.1/74.4 | .553 | .043 | .823 |
| ★ Z6615020109 | −2.38 | .874 | 4.1/9.0 | .038 | .167 | .894 |
| Z6615014610 | −4.33 | .999 | 40.1/49.1 | .320 | .023 | .954 |
| Z6615014622 | −3.08 | .908 | 21.3/34.9 | .235 | .050 | .948 |
| Z6615014630 | −3.77 | .997 | 63.6/79.3 | .550 | .079 | .588 |
| Z6615017387 | −4.47 | .999 | 50.4/66.9 | .559 | .251 | .889 |
| ★ Z6615014657 | −3.11 | 1.000 | 59.6/72.8 | .145 | .116 | .831 |
| Z6615017403 | −5.01 | 1.000 | 79.9/93.2 | .325 | .005 | .957 |
| Z6615014672 | −2.30 | .792 | 15.5/25.5 | .076 | .231 | .869 |
| ★ Z6615014692 | −4.03 | .999 | 28.1/45.4 | .284 | .014 | .883 |
| Z6615017422 | −4.13 | 1.000 | 53.4/63.6 | .680 | .055 | .883 |

### Shortlist rationale and exclusions

The ★ compounds offer **different, imperfect tradeoffs**, rather than a defensible strict ranking. **Z6615014525, Z6615014448, Z6615019989, and Z2774549939** combine relatively good solubility with modest clearance and comparatively low hERG/AMES scores; their DILI scores remain high (.893–.926). **Z6615020109** has the lowest predicted clearance and hERG score, but weaker HIA and a higher AMES score than those four. **Z3523549303** has the second-lowest DILI score and low clearance, but its AMES score (.263) warrants particular scrutiny. **Z6615022372 and Z6615022384** bring comparatively lower DILI scores, at the expense of higher hERG scores (.426 and .414). **Z6615014657** offers a lower DILI score and low hERG score but faster predicted clearance. **Z6615014692** has low AMES and moderate clearance, but poorer solubility.

The **other 40 compounds are all accounted for in the table** and were not shortlisted because their overall tradeoffs were less attractive for this limited follow-up set—not because every endpoint was poor. Notable exclusions illustrate why: **Z6615014498** has excellent solubility and low hERG, but DILI is .961; **Z6615014630** has the *lowest* DILI score (.588), but hERG is .550 and clearance is relatively fast; **Z6615022396** has lower DILI than most but the highest clearance in both assays. **Z6615072286, Z6615022422, and Z4556474285** have conspicuously high AMES scores, while **Z6615020040 and Z6615017422** have high hERG scores.

**Decision limit:** These predictions alone do not establish AmpC activity, selectivity, exposure, or safety. In particular, the consistently elevated DILI scores should be investigated experimentally before treating any shortlisted compound as an acceptable lead.