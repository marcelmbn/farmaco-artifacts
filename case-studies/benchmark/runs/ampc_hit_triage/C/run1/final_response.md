**34 compounds meet all requested follow-up criteria.** They have numeric experimental Ki ≤ 50 µM, calculated molecular weight ≤ 500 g/mol and logP ≤ 5, with no matches in PAINS_A, PAINS_B, PAINS_C, or Brenk. QED was calculated for comparison; no QED cutoff was specified.

| Compound ID | Ki (µM) | MW (g/mol) | logP | QED |
|---|---:|---:|---:|---:|
| Z6615019214 | 0.46 | 366.830 | 2.745 | 0.7424 |
| Z6615018018 | 0.75 | 347.823 | 4.308 | 0.7416 |
| Z6615017509 | 0.86 | 389.285 | 4.418 | 0.6952 |
| Z6615017782 | 0.95 | 366.826 | 2.755 | 0.8740 |
| Z6615022372 | 0.98 | 373.883 | 3.033 | 0.8433 |
| Z6615014610 | 1.00 | 383.256 | 4.356 | 0.7046 |
| Z6615017736 | 1.89 | 348.811 | 3.703 | 0.7559 |
| Z6615017422 | 3.13 | 385.844 | 3.765 | 0.8429 |
| Z6615016774 | 4.64 | 367.785 | 4.246 | 0.7222 |
| Z2275216423 | 6.49 | 355.843 | 3.771 | 0.8266 |
| Z6615022433 | 13.57 | 366.370 | 2.597 | 0.8671 |
| Z2610488449 | 13.80 | 315.329 | 2.718 | 0.7866 |
| Z2234667624 | 16.64 | 401.271 | 3.627 | 0.8194 |
| Z6615020027 | 17.60 | 416.660 | 4.423 | 0.7580 |
| Z6615020558 | 20.72 | 364.814 | 2.940 | 0.6592 |
| Z2027059604 | 21.14 | 350.783 | 3.501 | 0.7508 |
| Z2596056833 | 22.96 | 352.381 | 2.939 | 0.7623 |
| Z6615014692 | 25.20 | 382.652 | 3.646 | 0.7532 |
| Z3035221028 | 26.29 | 345.420 | 3.131 | 0.8424 |
| Z6615020040 | 26.42 | 367.810 | 2.742 | 0.8675 |
| Z2775043007 | 30.78 | 333.793 | 1.619 | 0.8777 |
| Z6615018801 | 32.62 | 372.790 | 0.372 | 0.6897 |
| Z6615015390 | 32.79 | 371.415 | 1.773 | 0.8494 |
| Z6615036658 | 35.90 | 387.866 | 2.943 | 0.7945 |
| Z6615017593 | 36.74 | 357.384 | 2.632 | 0.8731 |
| Z6615017518 | 37.84 | 390.248 | 2.391 | 0.8350 |
| Z6615018339 | 39.93 | 418.696 | 3.090 | 0.7999 |
| Z2027061106 | 42.34 | 361.778 | 3.003 | 0.8547 |
| Z7044112626 | 42.59 | 365.369 | -3.407 | 0.5340 |
| Z6615014745 | 42.71 | 418.244 | 1.988 | 0.7737 |
| Z6615017528 | 43.53 | 438.246 | 3.427 | 0.7208 |
| Z6615022384 | 44.63 | 380.853 | 2.969 | 0.8344 |
| Z6615017597 | 44.97 | 429.317 | 3.142 | 0.6304 |
| Z6615015126 | 47.38 | 369.464 | 3.103 | 0.7596 |

**Selection counts and alerts:** The file contains 1,521 compounds; 1,223 lack Ki, and all 298 with numeric Ki were assessed successfully. Of those, 57 have Ki ≤ 50 µM. All 57 pass the molecular weight and logP limits. Among them, 21 match PAINS_B and 5 match Brenk, with 3 matching both; none match PAINS_A or PAINS_C. That excludes 23 distinct compounds and leaves **34 selected**. There were **no unsuccessful assessments**.

I used RDKit 2025.09.5 to parse the supplied SMILES and calculate molecular weight, Wildman–Crippen logP, and QED. I checked each structure against separate PAINS_A, PAINS_B, PAINS_C, and Brenk FilterCatalogs; selection used unrounded values. The [full report](workspace/ampc_hit_triage_report.md) lists the alert names and IDs of all 23 excluded potent compounds. The [assessment CSV](workspace/ampc_numeric_ki_triage.csv) contains every numeric-Ki result.

These results support prioritizing the 34 compounds for confirmatory assays and chemistry review. They do not establish Ki reproducibility, binding mechanism, selectivity, or developability. Structural alerts are caution flags rather than proof of interference. **Z7044112626** is represented as a sodium salt; its calculated logP and QED depend on that representation and merit review against the tested compound form.