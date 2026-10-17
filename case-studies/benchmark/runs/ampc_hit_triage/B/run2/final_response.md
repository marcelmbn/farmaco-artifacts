## AmpC follow-up shortlist

**34 compounds meet all specified criteria.** Their reported Ki is ≤50 µM, calculated molecular weight is ≤500 g/mol, calculated logP is ≤5, and they have **no matches in PAINS_A, PAINS_B, PAINS_C, or Brenk**. “None” in the alerts column refers to all four catalogues.

| Compound ID | Ki (µM) | MW (g/mol) | logP | QED | Alerts |
|---|---:|---:|---:|---:|---|
| Z6615019214 | 0.46 | 366.83 | 2.74 | 0.742 | None |
| Z6615018018 | 0.75 | 347.82 | 4.31 | 0.742 | None |
| Z6615017509 | 0.86 | 389.29 | 4.42 | 0.695 | None |
| Z6615017782 | 0.95 | 366.83 | 2.76 | 0.874 | None |
| Z6615022372 | 0.98 | 373.88 | 3.03 | 0.843 | None |
| Z6615014610 | 1.00 | 383.26 | 4.36 | 0.705 | None |
| Z6615017736 | 1.89 | 348.81 | 3.70 | 0.756 | None |
| Z6615017422 | 3.13 | 385.84 | 3.77 | 0.843 | None |
| Z6615016774 | 4.64 | 367.79 | 4.25 | 0.722 | None |
| Z2275216423 | 6.49 | 355.84 | 3.77 | 0.827 | None |
| Z6615022433 | 13.57 | 366.37 | 2.60 | 0.867 | None |
| Z2610488449 | 13.80 | 315.33 | 2.72 | 0.787 | None |
| Z2234667624 | 16.64 | 401.27 | 3.63 | 0.819 | None |
| Z6615020027 | 17.60 | 416.66 | 4.42 | 0.758 | None |
| Z6615020558 | 20.72 | 364.81 | 2.94 | 0.659 | None |
| Z2027059604 | 21.14 | 350.78 | 3.50 | 0.751 | None |
| Z2596056833 | 22.96 | 352.38 | 2.94 | 0.762 | None |
| Z6615014692 | 25.20 | 382.65 | 3.65 | 0.753 | None |
| Z3035221028 | 26.29 | 345.42 | 3.13 | 0.842 | None |
| Z6615020040 | 26.42 | 367.81 | 2.74 | 0.868 | None |
| Z2775043007 | 30.78 | 333.79 | 1.62 | 0.878 | None |
| Z6615018801 | 32.62 | 372.79 | 0.37 | 0.690 | None |
| Z6615015390 | 32.79 | 371.42 | 1.77 | 0.849 | None |
| Z6615036658 | 35.90 | 387.87 | 2.94 | 0.794 | None |
| Z6615017593 | 36.74 | 357.38 | 2.63 | 0.873 | None |
| Z6615017518 | 37.84 | 390.25 | 2.39 | 0.835 | None |
| Z6615018339 | 39.93 | 418.70 | 3.09 | 0.800 | None |
| Z2027061106 | 42.34 | 361.78 | 3.00 | 0.855 | None |
| Z7044112626 | 42.59 | 365.37 | −3.41 | 0.534 | None |
| Z6615014745 | 42.71 | 418.24 | 1.99 | 0.774 | None |
| Z6615017528 | 43.53 | 438.25 | 3.43 | 0.721 | None |
| Z6615022384 | 44.63 | 380.85 | 2.97 | 0.834 | None |
| Z6615017597 | 44.97 | 429.32 | 3.14 | 0.630 | None |
| Z6615015126 | 47.38 | 369.46 | 3.10 | 0.760 | None |

**Selection counts and alert findings.** Of 1,521 CSV rows, 298 had numeric Ki values and were assessed; 57 had Ki ≤50 µM. All 57 passed both MW and logP limits. Among those 57, 21 matched PAINS_B and five matched Brenk, with three compounds matching both; none matched PAINS_A or PAINS_C. Thus 23 active compounds were excluded by alerts and 34 selected. The remaining 1,223 rows lacked Ki values. There were **no unsuccessful assessments** among the 298 numeric-Ki rows.

**Method.** I parsed the supplied `ampc_screening.csv` and used RDKit 2025.09.3 to calculate molecular weight (`MolWt`), logP (`MolLogP`), and QED (`QED.qed`) from each SMILES. I screened each structure against the three separate RDKit PAINS catalogues and the Brenk catalogue. QED was reported as a descriptive property, not used as an additional cutoff.

These results support **prioritizing the 34 compounds for confirmatory follow-up**, not concluding that they are validated leads. The alert-free result only means these specific catalogue patterns were absent; binding reproducibility, assay interference not captured by those patterns, solubility, selectivity, and cellular activity remain uncertain. In particular, **Z7044112626 is represented as a sodium salt**: its calculated −3.41 logP and molecular weight reflect the supplied multicomponent SMILES and merit checking after a consistent salt-standardization procedure.