**`lig_ejm_31` and `lig_ejm_43` most closely resemble `lig_ejm_42`** across the supplied 3D poses. All 12 comparisons succeeded.

| Rank | Compound ID | MW (g/mol) | QED | SA score | Shape | Pharmacophore | Combined |
|---:|---|---:|---:|---:|---:|---:|---:|
| Ref. | lig_ejm_42 | 338.19 | 0.885 | 2.04 | 1.0000 | 1.0000 | 1.0000 |
| 1 | lig_ejm_31 | 324.17 | 0.906 | 2.01 | 0.9767 | 0.9993 | 0.9880 |
| 2 | lig_ejm_43 | 352.22 | 0.865 | 2.07 | 0.9784 | 0.9870 | 0.9827 |
| 3 | lig_ejm_55 | 340.17 | 0.890 | 2.08 | 0.9837 | 0.8730 | 0.9284 |
| 4 | lig_ejm_46 | 350.21 | 0.876 | 2.04 | 0.9768 | 0.8735 | 0.9252 |
| 5 | lig_jmc_23 | 368.20 | 0.859 | 3.01 | 0.9644 | 0.8730 | 0.9187 |
| 6 | lig_ejm_54 | 353.21 | 0.782 | 2.10 | 0.9615 | 0.8721 | 0.9168 |
| 7 | lig_jmc_27 | 384.65 | 0.776 | 3.06 | 0.9550 | 0.8719 | 0.9135 |
| 8 | lig_jmc_28 | 364.23 | 0.853 | 2.86 | 0.9550 | 0.8671 | 0.9111 |
| 9 | lig_ejm_45 | 364.23 | 0.827 | 2.13 | 0.9455 | 0.8709 | 0.9082 |
| 10 | lig_ejm_47 | 364.23 | 0.846 | 2.06 | 0.9483 | 0.8678 | 0.9080 |
| 11 | lig_ejm_48 | 378.26 | 0.805 | 2.08 | 0.9146 | 0.8629 | 0.8887 |
| 12 | lig_ejm_50 | 340.17 | 0.798 | 2.15 | 0.9981 | 0.7774 | 0.8878 |

I verified each SDF against its CSV identity, including stereochemistry, then used RDKit to compare the **supplied 3D poses in their shared coordinate frame**. Shape and pharmacophore are RDKit shape and color Tanimoto scores, respectively. **Combined = (shape + pharmacophore) / 2**; the reference is excluded from the ranking. MW, QED, and synthetic accessibility (SA) were calculated from the CSV structures. Lower SA scores indicate easier predicted synthesis.

The scores support similarity in the supplied shapes and feature arrangements. They **do not establish stronger TYK2 binding**: affinity also depends on factors these comparisons do not assess, including protein interactions and pose uncertainty.

Full precision results and the reproducible method are in [tyk2_comparison.csv](workspace/tyk2_comparison.csv), [tyk2_comparison.md](workspace/tyk2_comparison.md), and [analyze_tyk2.py](workspace/analyze_tyk2.py).