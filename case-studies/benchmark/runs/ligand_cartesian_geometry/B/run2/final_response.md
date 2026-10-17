Generated **198 energy-minimized conformers for all 50 compounds**, with no failed compounds. Each compound has an SDF file and a multi-frame XYZ file in [ligand_conformers](ligand_conformers/).

**Conformers per compound:** Five for every compound except:

| Compound | Count | Compound | Count | Compound | Count |
|---|---:|---|---:|---|---:|
| DRUG-001 | 2 | DRUG-003 | 1 | DRUG-004 | 1 |
| DRUG-005 | 1 | DRUG-007 | 3 | DRUG-008 | 1 |
| DRUG-017 | 4 | DRUG-019 | 3 | DRUG-020 | 2 |
| DRUG-021 | 2 | DRUG-022 | 1 | DRUG-023 | 1 |
| DRUG-024 | 2 | DRUG-032 | 3 | DRUG-033 | 1 |
| DRUG-039 | 4 | DRUG-045 | 1 | | |

The [complete per-compound report](ligand_conformers/generation_report.csv), [settings](ligand_conformers/generation_settings.json), and [reproduction script](generate_ligand_conformers.py) are saved alongside the structures. Generation used RDKit ETKDGv3 with 32 embedding attempts per compound, a recorded deterministic seed, MMFF94s minimization (UFF fallback if unavailable), and 500 optimization iterations followed by up to 2,000 more if needed. Conformers were retained in energy order at a minimum symmetry-corrected heavy-atom RMSD of 0.5 Å.

**Plausibility checks:** Every retained conformer converged, had finite coordinates and energy, passed heavy-atom bond-length and nonbonded-clash checks, and retained the stereochemistry specified in its input SMILES. All 198 written SDF structures and XYZ frames were read back and their counts and atom counts verified.