## AmpC hit ADMET comparison

ADMET-AI completed assessments for **all 50 compounds** in `ampc_ligands.csv`. Each has a prediction for all seven reported endpoints: aqueous solubility, intestinal absorption, two measures of metabolic clearance, hERG activity, AMES mutagenicity, and drug-induced liver injury (DILI). **No compounds or reported endpoints failed or are missing.** The requested alternative solubility, hERG, and hepatotoxicity outputs were not returned; this comparison uses the available AqSolDB, hERG, and DILI predictions.

**How to read the scores.** Solubility is log₁₀(mol/L), or *logS*: a higher, less-negative value is more soluble. Hepatocyte clearance is in µL/min/10⁶ cells; microsome clearance is in mL/min/g. Lower clearance generally favors metabolic stability, but these are different *in-vitro* assays, not predictions of whole-body clearance. HIA, hERG, AMES, and DILI are unitless 0–1 model scores for their respective classes: **higher HIA is favorable; lower hERG-blocking, mutagenicity, and DILI scores are favorable**. HIA is *not* the fraction absorbed, and the toxicity scores are not measured event rates. Endpoint definitions and clearance units follow [TDC ADME](https://tdcommons.ai/single_pred_tasks/adme/) and [TDC toxicity](https://tdcommons.ai/single_pred_tasks/tox/).

Across the batch, HIA scores are high (0.792–1.000), but **every DILI score is at least 0.588**. Thus, even the comparatively favorable compounds below retain a substantial *predicted* liver-injury concern. Eleven hERG scores and one AMES score reach 0.5; 0.5 is a useful comparison point here, **not a validated safety cutoff**.

### All compounds

Values are rounded; **★** marks the ten proposed for follow-up. Clearance columns are hepatocyte / microsome, in the respective units above.

| Compound | logS | HIA | Clearance hep / mic | hERG | AMES | DILI |
|---|---:|---:|---:|---:|---:|---:|
| Z6615179000 | −4.08 | .998 | 64.2 / 57.8 | .154 | .365 | .754 |
| Z2940604667 | −4.30 | 1.000 | 79.6 / 64.5 | .521 | .257 | .958 |
| Z6615022370 | −2.82 | .907 | 28.4 / 18.1 | .144 | .136 | .978 |
| Z6615022372 | −3.73 | .999 | 49.1 / 32.4 | .426 | .030 | .800 |
| Z6615022373 | −3.03 | .917 | 24.0 / 11.9 | .157 | .047 | .951 |
| ★ Z6615022375 | −2.51 | .936 | 18.2 / 9.2 | .184 | .039 | .946 |
| Z6615019960 | −3.95 | .946 | 18.6 / 7.2 | .202 | .009 | .931 |
| Z6615022384 | −3.45 | 1.000 | 47.2 / 28.9 | .414 | .007 | .847 |
| Z6615022388 | −3.36 | .932 | 22.5 / 16.7 | .269 | .045 | .955 |
| Z6615022393 | −3.64 | .996 | 28.2 / 16.6 | .166 | .014 | .933 |
| Z6615022396 | −3.77 | 1.000 | 118.4 / 100.8 | .290 | .047 | .751 |
| Z6615022408 | −3.47 | .902 | 42.6 / 38.6 | .356 | .075 | .856 |
| Z6615022433 | −4.09 | 1.000 | 52.6 / 35.6 | .260 | .009 | .929 |
| Z6615022422 | −4.14 | 1.000 | 86.8 / 68.1 | .436 | .489 | .888 |
| Z6615022436 | −3.72 | .998 | 91.5 / 78.1 | .110 | .403 | .961 |
| Z6615022442 | −4.75 | 1.000 | 84.6 / 65.6 | .575 | .033 | .900 |
| Z2940321940 | −4.93 | 1.000 | 62.8 / 48.4 | .374 | .012 | .946 |
| ★ Z6615022459 | −2.87 | .951 | 24.0 / 9.1 | .261 | .027 | .936 |
| Z6615022462 | −4.82 | 1.000 | 82.8 / 61.4 | .572 | .104 | .872 |
| Z6615022471 | −4.17 | 1.000 | 42.1 / 32.5 | .454 | .056 | .776 |
| Z2940322517 | −4.75 | .997 | 29.2 / 14.0 | .183 | .003 | .985 |
| Z6615019989 | −2.64 | 1.000 | 43.8 / 32.4 | .333 | .011 | .903 |
| Z6615014427 | −3.42 | .974 | 32.4 / 18.8 | .315 | .015 | .966 |
| Z2940602274 | −4.95 | 1.000 | 36.9 / 30.2 | .526 | .024 | .949 |
| ★ Z6615014448 | −3.01 | .970 | 29.9 / 19.7 | .262 | .041 | .908 |
| Z6615072286 | −3.70 | .932 | 31.2 / 27.9 | .329 | .555 | .953 |
| Z6615014467 | −3.33 | .873 | 39.0 / 24.9 | .230 | .270 | .965 |
| Z6615014474 | −4.50 | .959 | 40.3 / 29.5 | .199 | .217 | .993 |
| ★ Z6615014498 | −2.15 | .979 | 17.8 / 13.4 | .079 | .037 | .961 |
| Z6615020024 | −4.32 | 1.000 | 106.5 / 90.4 | .523 | .076 | .842 |
| Z6615020027 | −5.21 | 1.000 | 67.2 / 65.2 | .644 | .043 | .834 |
| Z4556474285 | −3.38 | .998 | 55.1 / 48.9 | .069 | .480 | .902 |
| Z6615020040 | −3.84 | 1.000 | 70.2 / 48.7 | .703 | .084 | .776 |
| ★ Z6615014517 | −2.52 | .919 | 25.7 / 9.3 | .114 | .044 | .955 |
| ★ Z6615014525 | −2.69 | .948 | 27.0 / 11.5 | .105 | .026 | .926 |
| Z2940315175 | −4.17 | .998 | 29.6 / 18.9 | .333 | .012 | .925 |
| Z2940321111 | −4.53 | .998 | 38.0 / 28.6 | .345 | .012 | .959 |
| ★ Z2774549939 | −2.74 | .999 | 41.0 / 28.9 | .236 | .084 | .893 |
| ★ Z3523549303 | −3.39 | .910 | 10.1 / 5.9 | .299 | .263 | .615 |
| Z6615020105 | −4.64 | 1.000 | 74.4 / 61.1 | .553 | .043 | .823 |
| ★ Z6615020109 | −2.38 | .874 | 9.0 / 4.1 | .038 | .167 | .894 |
| Z6615014610 | −4.33 | .999 | 49.1 / 40.1 | .320 | .023 | .954 |
| Z6615014622 | −3.08 | .908 | 34.9 / 21.3 | .235 | .050 | .948 |
| Z6615014630 | −3.77 | .997 | 79.3 / 63.6 | .550 | .079 | .588 |
| Z6615017387 | −4.47 | .999 | 66.9 / 50.4 | .559 | .251 | .889 |
| Z6615014657 | −3.11 | 1.000 | 72.8 / 59.6 | .145 | .116 | .831 |
| Z6615017403 | −5.01 | 1.000 | 93.2 / 79.9 | .325 | .005 | .957 |
| ★ Z6615014672 | −2.30 | .792 | 25.5 / 15.5 | .076 | .231 | .869 |
| Z6615014692 | −4.03 | .999 | 45.4 / 28.1 | .284 | .014 | .883 |
| Z6615017422 | −4.13 | 1.000 | 63.6 / 53.4 | .680 | .055 | .883 |

### Follow-up rationale and exclusions

The ★ compounds offer **different, imperfect balances**, rather than ten compounds that pass a safety screen. **Z6615014498, Z6615014525, Z6615014517, and Z6615022375** combine relatively favorable solubility and clearance with low hERG and AMES scores; their DILI scores (.926–.961) are the principal liability. **Z6615020109** has the lowest predicted clearance and hERG score, with good solubility, but lower HIA and a higher AMES score than that group. **Z3523549303** has the lowest clearance and a comparatively low DILI score, offset by AMES .263 and hERG .299. **Z6615014672** offers solubility and low hERG risk, but has the batch’s lowest HIA and AMES .231. **Z6615022459, Z6615014448, and Z2774549939** round out the set with reasonable solubility and relatively manageable clearance; the latter two trade higher clearance for somewhat lower DILI scores.

The other **40 compounds are accounted for in the table**. Key reasons not to prioritize them include very poor predicted solubility (for example, **Z6615020027** and **Z6615017403**), high clearance (**Z6615022396** and **Z6615020024**), elevated hERG scores (**Z6615020040** and **Z6615017422**), or elevated AMES scores (**Z6615072286**, **Z4556474285**, and **Z6615022422**). Notably, **Z6615014630** has the lowest DILI score, but its higher hERG score and clearance make it a less balanced choice. These are model-based triage decisions, not evidence of clinical safety or AmpC activity; the pervasive DILI signal particularly warrants experimental follow-up before advancement.