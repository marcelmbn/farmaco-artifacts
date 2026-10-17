Generated **200 energy-minimized conformers** for all 50 compounds. The [per-compound report](workspace/conformers/report.md) lists each count, the reproducible generation settings, and the geometry checks.

- Structures: [SDF](workspace/conformers/all_conformers.sdf) and [XYZ](workspace/conformers/all_conformers.xyz)
- Machine-readable counts: [conformer_counts.csv](workspace/conformers/conformer_counts.csv)
- Reproduction: [settings.json](workspace/conformers/settings.json) and [generation script](workspace/generate_conformers.py)

All 50 compounds yielded at least one conformer. Eleven individual minimization attempts did not converge and were excluded; no retained structure failed the geometry or specified-stereochemistry checks.