# Aspirin 3D shape and pharmacophore comparison

- Input: `ligand_library_sample.csv` (50 valid, unique SMILES records).
- RDKit 2026.3.6 generated up to 10 ETKDGv3 conformers per compound with seed 20261007, then minimized each with MMFF94 (UFF if MMFF parameters were unavailable). A previously generated conformer cache is reused when the script is rerun.
- DRUG-023 (Codeine) did not embed with ETKDG. Open Babel generated its one available conformer; its graph and 3D assigned stereocenters were checked against the input SMILES. Its rank is less robust because only one conformer was sampled.
- The lowest energy aspirin conformer is the fixed reference. RDKit `rdShapeAlign.AlignMol` aligns each probe conformer using equal shape and pharmacophore color optimization (`opt_param=0.5`). The shape and color scores are RDKit's 0 to 1 overlap scores. The combined score is their arithmetic mean. The highest combined score among a compound's conformers determines its rank and saved overlay.
- Scores compare the input chemical forms as supplied. Protonation, tautomer and alternate stereoisomer states were not enumerated; rankings may change with those choices or a different conformer sample.

Outputs: `all_conformers.sdf` (491 structures), `best_overlays.sdf` (49 aligned structures), `aspirin_3d_ranked.csv` (49 results). Run with `.venv/bin/python compare_3d.py`.
