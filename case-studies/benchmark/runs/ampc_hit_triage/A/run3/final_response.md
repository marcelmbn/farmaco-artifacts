## AmpC compounds meeting the follow-up screen

**34 of 298 compounds with numeric Ki values** meet all four selection criteria: Ki ≤ 50 µM, calculated molecular weight ≤ 500 g/mol, calculated logP ≤ 5, and **zero matches in PAINS_A, PAINS_B, PAINS_C, and Brenk**. QED was calculated for comparison, not used as a cutoff.

| Compound ID | Ki (µM) | MW (g/mol) | logP | QED |
|---|---:|---:|---:|---:|
| Z6615019214 | 0.46 | 366.8 | 2.74 | 0.742 |
| Z6615018018 | 0.75 | 347.8 | 4.31 | 0.742 |
| Z6615017509 | 0.86 | 389.3 | 4.42 | 0.695 |
| Z6615017782 | 0.95 | 366.8 | 2.76 | 0.874 |
| Z6615022372 | 0.98 | 373.9 | 3.03 | 0.843 |
| Z6615014610 | 1.00 | 383.3 | 4.36 | 0.705 |
| Z6615017736 | 1.89 | 348.8 | 3.70 | 0.756 |
| Z6615017422 | 3.13 | 385.8 | 3.77 | 0.843 |
| Z6615016774 | 4.64 | 367.8 | 4.25 | 0.722 |
| Z2275216423 | 6.49 | 355.8 | 3.77 | 0.827 |
| Z6615022433 | 13.57 | 366.4 | 2.60 | 0.867 |
| Z2610488449 | 13.80 | 315.3 | 2.72 | 0.787 |
| Z2234667624 | 16.64 | 401.3 | 3.63 | 0.819 |
| Z6615020027 | 17.60 | 416.7 | 4.42 | 0.758 |
| Z6615020558 | 20.72 | 364.8 | 2.94 | 0.659 |
| Z2027059604 | 21.14 | 350.8 | 3.50 | 0.751 |
| Z2596056833 | 22.96 | 352.4 | 2.94 | 0.762 |
| Z6615014692 | 25.20 | 382.7 | 3.65 | 0.753 |
| Z3035221028 | 26.29 | 345.4 | 3.13 | 0.842 |
| Z6615020040 | 26.42 | 367.8 | 2.74 | 0.868 |
| Z2775043007 | 30.78 | 333.8 | 1.62 | 0.878 |
| Z6615018801 | 32.62 | 372.8 | 0.37 | 0.690 |
| Z6615015390 | 32.79 | 371.4 | 1.77 | 0.849 |
| Z6615036658 | 35.90 | 387.9 | 2.94 | 0.794 |
| Z6615017593 | 36.74 | 357.4 | 2.63 | 0.873 |
| Z6615017518 | 37.84 | 390.2 | 2.39 | 0.835 |
| Z6615018339 | 39.93 | 418.7 | 3.09 | 0.800 |
| Z2027061106 | 42.34 | 361.8 | 3.00 | 0.855 |
| Z7044112626 | 42.59 | 365.4 | −3.41 | 0.534 |
| Z6615014745 | 42.71 | 418.2 | 1.99 | 0.774 |
| Z6615017528 | 43.53 | 438.2 | 3.43 | 0.721 |
| Z6615022384 | 44.63 | 380.9 | 2.97 | 0.834 |
| Z6615017597 | 44.97 | 429.3 | 3.14 | 0.630 |
| Z6615015126 | 47.38 | 369.5 | 3.10 | 0.760 |

**Alert finding for every compound in the table:** PAINS_A = 0, PAINS_B = 0, PAINS_C = 0, Brenk = 0.

**Selection accounting and methods.** The CSV contained 1,521 compounds; 298 had numeric Ki values and were assessed. RDKit calculated MolWt, MolLogP and QED from their SMILES, and RDKit FilterCatalog screening checked all three PAINS catalogues plus Brenk. All 298 descriptor calculations and alert assessments succeeded. Of the 298, **57** met Ki ≤ 50 µM; all 57 also met both MW and logP limits. **23 of those 57** had at least one PAINS or Brenk match and were excluded, leaving 34. Among the 57, 21 had a PAINS match and 5 had a Brenk match; these groups overlap. The remaining **1,223 CSV compounds lacked numeric Ki** and could not be assessed against the potency criterion; there were no unsuccessful calculations among the 298 assessed.

These 34 are **practical candidates for confirmatory follow-up**, not validated drug leads. Their reported Ki values and calculated properties satisfy the stated screen, but a zero catalogue-alert count does not rule out assay interference. Replicate dose–response measurements, orthogonal binding or activity assays, identity/purity checks, and experimental solubility and selectivity assessment remain needed. QED and logP are computational estimates, not measurements of exposure or developability.