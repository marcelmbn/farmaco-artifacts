## AmpC compounds meeting the follow-up criteria

**34 compounds** have a numeric experimental Ki ≤ 50 µM, calculated molecular weight ≤ 500 g/mol and logP ≤ 5, with **zero matches in each of PAINS_A, PAINS_B, PAINS_C and Brenk**. QED is reported as a prioritization property, not used as a cutoff.

| Compound ID | Ki (µM) | MW (g/mol) | logP | QED |
|---|---:|---:|---:|---:|
| Z6615019214 | 0.46 | 366.8 | 2.74 | 0.74 |
| Z6615018018 | 0.75 | 347.8 | 4.31 | 0.74 |
| Z6615017509 | 0.86 | 389.3 | 4.42 | 0.70 |
| Z6615017782 | 0.95 | 366.8 | 2.76 | 0.87 |
| Z6615022372 | 0.98 | 373.9 | 3.03 | 0.84 |
| Z6615014610 | 1.00 | 383.3 | 4.36 | 0.70 |
| Z6615017736 | 1.89 | 348.8 | 3.70 | 0.76 |
| Z6615017422 | 3.13 | 385.8 | 3.77 | 0.84 |
| Z6615016774 | 4.64 | 367.8 | 4.25 | 0.72 |
| Z2275216423 | 6.49 | 355.8 | 3.77 | 0.83 |
| Z6615022433 | 13.57 | 366.4 | 2.60 | 0.87 |
| Z2610488449 | 13.80 | 315.3 | 2.72 | 0.79 |
| Z2234667624 | 16.64 | 401.3 | 3.63 | 0.82 |
| Z6615020027 | 17.60 | 416.7 | 4.42 | 0.76 |
| Z6615020558 | 20.72 | 364.8 | 2.94 | 0.66 |
| Z2027059604 | 21.14 | 350.8 | 3.50 | 0.75 |
| Z2596056833 | 22.96 | 352.4 | 2.94 | 0.76 |
| Z6615014692 | 25.20 | 382.7 | 3.65 | 0.75 |
| Z3035221028 | 26.29 | 345.4 | 3.13 | 0.84 |
| Z6615020040 | 26.42 | 367.8 | 2.74 | 0.87 |
| Z2775043007 | 30.78 | 333.8 | 1.62 | 0.88 |
| Z6615018801 | 32.62 | 372.8 | 0.37 | 0.69 |
| Z6615015390 | 32.79 | 371.4 | 1.77 | 0.85 |
| Z6615036658 | 35.90 | 387.9 | 2.94 | 0.79 |
| Z6615017593 | 36.74 | 357.4 | 2.63 | 0.87 |
| Z6615017518 | 37.84 | 390.2 | 2.39 | 0.84 |
| Z6615018339 | 39.93 | 418.7 | 3.09 | 0.80 |
| Z2027061106 | 42.34 | 361.8 | 3.00 | 0.85 |
| Z7044112626 | 42.59 | 365.4 | −3.41 | 0.53 |
| Z6615014745 | 42.71 | 418.2 | 1.99 | 0.77 |
| Z6615017528 | 43.53 | 438.2 | 3.43 | 0.72 |
| Z6615022384 | 44.63 | 380.9 | 2.97 | 0.83 |
| Z6615017597 | 44.97 | 429.3 | 3.14 | 0.63 |
| Z6615015126 | 47.38 | 369.5 | 3.10 | 0.76 |

**Counts and methods.** Of 1,521 compounds in `ampc_screening.csv`, 298 had numeric Ki values in the source’s µM column; the other 1,223 could not be assessed against the Ki cutoff. RDKit calculated MolWt, Crippen MolLogP and QED from the 298 SMILES, and RDKit FilterCatalog screened all 298 against PAINS_A/B/C and Brenk. All 298 descriptor calculations and alert screens succeeded; **no assessments failed**. Fifty-seven compounds met Ki ≤ 50 µM, and all 57 also met both MW and logP cutoffs. Of those, 23 had at least one alert and were excluded, leaving 34. Among the 57, 21 matched PAINS_B and five matched Brenk, with three matching both; none matched PAINS_A or PAINS_C.

These 34 are **practical candidates for follow-up**, not validated leads: their reported activity and calculated properties pass the specified screen without catalogued alerts. Repeat dose–response measurements and orthogonal AmpC assays are still needed to confirm potency and rule out assay interference. Solubility, permeability, selectivity, stability and compound identity/purity also remain unestablished; absence of a PAINS/Brenk match does not resolve those uncertainties.