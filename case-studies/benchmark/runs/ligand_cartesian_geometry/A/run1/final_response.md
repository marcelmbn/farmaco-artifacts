Generated **192 energy-minimized conformers for all 50 compounds**; no compound failed generation. Each conformer is saved as an SDF and an XYZ file. The XYZ files were converted from the saved SDFs, and their atom coordinates were checked to match.

[Download all SDF and XYZ files](ligand_conformer_ensembles.zip) · [File manifest](conformer_manifest.csv)

| Compound | Conformers | Compound | Conformers |
|---|---:|---|---:|
| DRUG-001 | 2 | DRUG-026 | 4 |
| DRUG-002 | 5 | DRUG-027 | 5 |
| DRUG-003 | 2 | DRUG-028 | 5 |
| DRUG-004 | 1 | DRUG-029 | 4 |
| DRUG-005 | 2 | DRUG-030 | 5 |
| DRUG-006 | 5 | DRUG-031 | 5 |
| DRUG-007 | 2 | DRUG-032 | 3 |
| DRUG-008 | 1 | DRUG-033 | 1 |
| DRUG-009 | 4 | DRUG-034 | 5 |
| DRUG-010 | 5 | DRUG-035 | 5 |
| DRUG-011 | 5 | DRUG-036 | 5 |
| DRUG-012 | 5 | DRUG-037 | 5 |
| DRUG-013 | 5 | DRUG-038 | 5 |
| DRUG-014 | 5 | DRUG-039 | 3 |
| DRUG-015 | 5 | DRUG-040 | 5 |
| DRUG-016 | 5 | DRUG-041 | 4 |
| DRUG-017 | 5 | DRUG-042 | 5 |
| DRUG-018 | 3 | DRUG-043 | 5 |
| DRUG-019 | 2 | DRUG-044 | 5 |
| DRUG-020 | 2 | DRUG-045 | 1 |
| DRUG-021 | 2 | DRUG-046 | 5 |
| DRUG-022 | 1 | DRUG-047 | 5 |
| DRUG-023 | 1 | DRUG-048 | 4 |
| DRUG-024 | 4 | DRUG-049 | 5 |
| DRUG-025 | 4 | DRUG-050 | 5 |

**Reproduction settings:** RDKit 2025.09.5; ETKDGv3 multi-conformer embedding, seed **61453**, embedding maximum **50 iterations**; up to **5** conformers per SMILES; **0.5 Å** RMSD pruning during embedding and symmetry-aware heavy-atom RMSD pruning after optimization. Embedding retries use random coordinates and alternate ETKDG basic-knowledge settings when needed. Geometries were optimized with **UFF**, a **1,000-iteration** maximum and RDKit default convergence tolerances, then ranked by ascending UFF energy. Specified stereochemistry was checked against the generated coordinates.

**Plausibility checks:** All retained conformers converged under UFF; none was rejected for non-finite energy or incorrect specified stereochemistry. PoseBusters ligand-only checks passed for **191/192** conformers. **DRUG-014, conformer 1** failed the *non-aromatic ring non-flatness* check; it remains in the files and should be treated with caution. No protein-binding geometry was assessed.