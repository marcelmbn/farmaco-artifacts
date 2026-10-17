**34 compounds meet the requested follow-up criteria.** They have numeric experimental Ki ≤ 50 µM, calculated molecular weight ≤ 500 g/mol, calculated logP ≤ 5, and no matches in PAINS A, B, C, or Brenk. QED was calculated for assessment but had no selection cutoff.

| Compound ID | Ki (µM) | MW (g/mol) | logP | QED |
|---|---:|---:|---:|---:|
| Z6615022372 | 0.98 | 373.883 | 3.0333 | 0.8433 |
| Z6615022384 | 44.63 | 380.853 | 2.9688 | 0.8344 |
| Z6615022433 | 13.57 | 366.370 | 2.5971 | 0.8671 |
| Z6615020027 | 17.60 | 416.660 | 4.4227 | 0.7580 |
| Z6615020040 | 26.42 | 367.810 | 2.7419 | 0.8675 |
| Z6615014610 | 1.00 | 383.256 | 4.3564 | 0.7046 |
| Z6615014692 | 25.20 | 382.652 | 3.6455 | 0.7532 |
| Z6615017422 | 3.13 | 385.844 | 3.7654 | 0.8429 |
| Z6615014745 | 42.71 | 418.244 | 1.9875 | 0.7737 |
| Z6615017509 | 0.86 | 389.285 | 4.4179 | 0.6952 |
| Z2234667624 | 16.64 | 401.271 | 3.6266 | 0.8194 |
| Z2275216423 | 6.49 | 355.843 | 3.7714 | 0.8266 |
| Z6615017518 | 37.84 | 390.248 | 2.3909 | 0.8350 |
| Z6615017528 | 43.53 | 438.246 | 3.4274 | 0.7208 |
| Z6615015126 | 47.38 | 369.464 | 3.1035 | 0.7596 |
| Z7044112626 | 42.59 | 365.369 | -3.4069 | 0.5340 |
| Z6615017593 | 36.74 | 357.384 | 2.6323 | 0.8731 |
| Z6615017597 | 44.97 | 429.317 | 3.1420 | 0.6304 |
| Z6615036658 | 35.90 | 387.866 | 2.9427 | 0.7945 |
| Z6615015390 | 32.79 | 371.415 | 1.7728 | 0.8494 |
| Z6615017736 | 1.89 | 348.811 | 3.7030 | 0.7559 |
| Z6615017782 | 0.95 | 366.826 | 2.7554 | 0.8740 |
| Z6615018018 | 0.75 | 347.823 | 4.3080 | 0.7416 |
| Z2775043007 | 30.78 | 333.793 | 1.6195 | 0.8777 |
| Z6615016774 | 4.64 | 367.785 | 4.2455 | 0.7222 |
| Z2610488449 | 13.80 | 315.329 | 2.7180 | 0.7866 |
| Z6615018339 | 39.93 | 418.696 | 3.0901 | 0.7999 |
| Z6615020558 | 20.72 | 364.814 | 2.9399 | 0.6592 |
| Z2027061106 | 42.34 | 361.778 | 3.0027 | 0.8547 |
| Z6615018801 | 32.62 | 372.790 | 0.3725 | 0.6897 |
| Z6615019214 | 0.46 | 366.830 | 2.7449 | 0.7424 |
| Z2027059604 | 21.14 | 350.783 | 3.5014 | 0.7508 |
| Z3035221028 | 26.29 | 345.420 | 3.1308 | 0.8424 |
| Z2596056833 | 22.96 | 352.381 | 2.9390 | 0.7623 |

**Counts and alerts.** The file contains 1,521 unique compounds; 298 have numeric positive Ki values. All 298 SMILES and property assessments succeeded. Of these, 57 meet Ki ≤ 50 µM, and all 57 meet both property limits. Alerts exclude 23 of the 57: 21 match PAINS B and five match Brenk, with three matching both. None of the 57 match PAINS A or C. The most common potent-compound alert is PAINS B `sulfonamide_A(43)`. The 1,223 rows without Ki could not be assessed for selection; there were no other unsuccessful assessments.

**Method and interpretation.** I used RDKit 2025.09.5 to parse SMILES and calculate molecular weight, Crippen logP, QED, and matches against each PAINS catalogue and Brenk. Cutoffs were applied before rounding displayed values. The complete per-compound results, including alert names for excluded compounds, are in [ampc_ki_triage.csv](workspace/ampc_ki_triage.csv); the [summary](workspace/ampc_ki_triage_summary.json) and [reproducible script](workspace/triage_ampc.py) are saved alongside it.

These results support prioritizing the 34 compounds for follow-up testing under the stated filters. They do not establish selectivity, reproducibility, solubility, cellular activity, or developability. Structural alerts are screening flags rather than proof of assay interference, and the reported Ki values still need confirmation under consistent assay conditions.