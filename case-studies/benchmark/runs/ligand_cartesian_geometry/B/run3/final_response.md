Generated **211 energy-minimized conformers across all 50 compounds**. No compound failed generation. Each compound has its own multirecord SDF and multiframe XYZ file, with explicit hydrogens.

[Download all conformers, manifests, and generation script](ligand_conformer_ensembles.zip) · [View per-compound manifest](ligand_conformer_ensembles/manifest.csv)

| Compound | Count | Compound | Count |
|---|---:|---|---:|
| DRUG-001 | 2 | DRUG-026 | 5 |
| DRUG-002 | 5 | DRUG-027 | 5 |
| DRUG-003 | 1 | DRUG-028 | 5 |
| DRUG-004 | 1 | DRUG-029 | 5 |
| DRUG-005 | 4 | DRUG-030 | 5 |
| DRUG-006 | 5 | DRUG-031 | 5 |
| DRUG-007 | 4 | DRUG-032 | 5 |
| DRUG-008 | 1 | DRUG-033 | 1 |
| DRUG-009 | 5 | DRUG-034 | 5 |
| DRUG-010 | 5 | DRUG-035 | 5 |
| DRUG-011 | 5 | DRUG-036 | 5 |
| DRUG-012 | 5 | DRUG-037 | 5 |
| DRUG-013 | 5 | DRUG-038 | 5 |
| DRUG-014 | 5 | DRUG-039 | 5 |
| DRUG-015 | 5 | DRUG-040 | 5 |
| DRUG-016 | 5 | DRUG-041 | 5 |
| DRUG-017 | 5 | DRUG-042 | 5 |
| DRUG-018 | 5 | DRUG-043 | 5 |
| DRUG-019 | 5 | DRUG-044 | 5 |
| DRUG-020 | 2 | DRUG-045 | 1 |
| DRUG-021 | 2 | DRUG-046 | 5 |
| DRUG-022 | 1 | DRUG-047 | 5 |
| DRUG-023 | 1 | DRUG-048 | 5 |
| DRUG-024 | 5 | DRUG-049 | 5 |
| DRUG-025 | 5 | DRUG-050 | 5 |

**Reproduction and checks.** RDKit 2025.09.3 generated up to 50 ETKDGv3 embeddings per supplied SMILES, with explicit hydrogens, a 0.5 Å embedding-pruning threshold, one thread, and seed `20260301 + zero-based CSV row index`. All 50 compounds used MMFF94s optimization (up to 600 iterations). Only converged, finite-energy structures were eligible; the lowest-energy structures were retained when pairwise symmetry-aware heavy-atom RMSD exceeded 0.5 Å. Fewer than five were saved where fewer distinct structures passed.

Checks covered preservation of specified stereocenter assignments, bond-length outliers, severe nonbonded heavy-atom clashes, and SDF/XYZ record and atom-count consistency. These are **basic geometric-plausibility checks**, not a guarantee of solution-state conformer populations.