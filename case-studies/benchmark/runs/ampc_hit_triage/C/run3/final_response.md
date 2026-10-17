**34 compounds meet the follow-up criteria.** The table reports calculated properties; every compound shown has **no PAINS A, B, or C match and no Brenk alert**.

| Compound ID | Ki (µM) | MW (g/mol) | logP | QED |
|---|---:|---:|---:|---:|
| Z6615019214 | 0.46 | 366.830 | 2.745 | 0.742 |
| Z6615018018 | 0.75 | 347.823 | 4.308 | 0.742 |
| Z6615017509 | 0.86 | 389.285 | 4.418 | 0.695 |
| Z6615017782 | 0.95 | 366.826 | 2.755 | 0.874 |
| Z6615022372 | 0.98 | 373.883 | 3.033 | 0.843 |
| Z6615014610 | 1.00 | 383.256 | 4.356 | 0.705 |
| Z6615017736 | 1.89 | 348.811 | 3.703 | 0.756 |
| Z6615017422 | 3.13 | 385.844 | 3.765 | 0.843 |
| Z6615016774 | 4.64 | 367.785 | 4.246 | 0.722 |
| Z2275216423 | 6.49 | 355.843 | 3.771 | 0.827 |
| Z6615022433 | 13.57 | 366.370 | 2.597 | 0.867 |
| Z2610488449 | 13.80 | 315.329 | 2.718 | 0.787 |
| Z2234667624 | 16.64 | 401.271 | 3.627 | 0.819 |
| Z6615020027 | 17.60 | 416.660 | 4.423 | 0.758 |
| Z6615020558 | 20.72 | 364.814 | 2.940 | 0.659 |
| Z2027059604 | 21.14 | 350.783 | 3.501 | 0.751 |
| Z2596056833 | 22.96 | 352.381 | 2.939 | 0.762 |
| Z6615014692 | 25.20 | 382.652 | 3.646 | 0.753 |
| Z3035221028 | 26.29 | 345.420 | 3.131 | 0.842 |
| Z6615020040 | 26.42 | 367.810 | 2.742 | 0.868 |
| Z2775043007 | 30.78 | 333.793 | 1.619 | 0.878 |
| Z6615018801 | 32.62 | 372.790 | 0.372 | 0.690 |
| Z6615015390 | 32.79 | 371.415 | 1.773 | 0.849 |
| Z6615036658 | 35.90 | 387.866 | 2.943 | 0.794 |
| Z6615017593 | 36.74 | 357.384 | 2.632 | 0.873 |
| Z6615017518 | 37.84 | 390.248 | 2.391 | 0.835 |
| Z6615018339 | 39.93 | 418.696 | 3.090 | 0.800 |
| Z2027061106 | 42.34 | 361.778 | 3.003 | 0.855 |
| Z7044112626 | 42.59 | 365.369 | −3.407 | 0.534 |
| Z6615014745 | 42.71 | 418.244 | 1.988 | 0.774 |
| Z6615017528 | 43.53 | 438.246 | 3.427 | 0.721 |
| Z6615022384 | 44.63 | 380.853 | 2.969 | 0.834 |
| Z6615017597 | 44.97 | 429.317 | 3.142 | 0.630 |
| Z6615015126 | 47.38 | 369.464 | 3.103 | 0.760 |

Of 1,521 screening rows, **298 had numeric Ki values** and were assessed. Fifty-seven had Ki ≤ 50 µM; all 57 met the MW ≤ 500 g/mol and logP ≤ 5 limits. Among those 57, PAINS B flagged 21 and Brenk flagged 5, with three compounds flagged by both. PAINS A and C flagged none. The union of alerts excluded 23, leaving 34. The other 1,223 rows lacked Ki and could not be assessed for selection; there were **no failed structure or property assessments** among rows with numeric Ki.

Calculations used RDKit 2025.09.5 for molecular weight, Crippen logP, QED, and separate PAINS A, B, C, and Brenk filter catalogues. QED was reported as context, with no selection cutoff. The [full per-compound results](workspace/ampc_triage_results.csv) include alert names and selection status; the [report](workspace/ampc_triage_report.md) records the method and counts.

These compounds satisfy the specified potency and structural filters, supporting their prioritization for follow-up. The evidence does not yet establish reproducibility, binding mechanism, selectivity, solubility, permeability, safety, or synthetic practicality.