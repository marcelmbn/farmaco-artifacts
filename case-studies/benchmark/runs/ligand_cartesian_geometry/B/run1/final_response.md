Generated **199 energy-minimized conformers** for all 50 compounds. Each compound has a multirecord [SDF](ligand_conformers/) and a matching multiframe XYZ file in `ligand_conformers/`. There were **no failed compounds**.

| Compound: conformers | Compound: conformers | Compound: conformers | Compound: conformers | Compound: conformers |
|---|---|---|---|---|
| 001: 2 | 011: 5 | 021: 2 | 031: 5 | 041: 5 |
| 002: 5 | 012: 5 | 022: 1 | 032: 3 | 042: 5 |
| 003: 1 | 013: 5 | 023: 2 | 033: 1 | 043: 5 |
| 004: 1 | 014: 5 | 024: 2 | 034: 5 | 044: 5 |
| 005: 1 | 015: 5 | 025: 5 | 035: 5 | 045: 1 |
| 006: 5 | 016: 5 | 026: 5 | 036: 5 | 046: 5 |
| 007: 4 | 017: 4 | 027: 5 | 037: 5 | 047: 5 |
| 008: 1 | 018: 5 | 028: 5 | 038: 5 | 048: 5 |
| 009: 5 | 019: 2 | 029: 5 | 039: 4 | 049: 5 |
| 010: 5 | 020: 2 | 030: 5 | 040: 5 | 050: 5 |

IDs have the `DRUG-` prefix. The per-compound counts and screening details are in [conformer_report.csv](conformer_report.csv).

**Reproduction:** RDKit 2025.09.3; ETKDGv3 with seed 42, up to 24 embedding trials per compound, and MMFF94s minimization (UFF fallback), requiring convergence within 1,000 iterations. Up to five conformers were retained within 20 kcal/mol of the lowest found, separated by at least 0.5 Å best-fit heavy-atom RMSD. Full settings and the runnable procedure are in [conformer_settings.json](conformer_settings.json) and [generate_conformers.py](generate_conformers.py).

**Plausibility checks:** Retained conformers had finite coordinates and energies, passed bonded-distance and severe nonbonded-clash checks, preserved stereochemistry specified by the input SMILES, and passed an SDF molecular-identity read-back check. These checks do not establish that a conformation is biologically relevant.