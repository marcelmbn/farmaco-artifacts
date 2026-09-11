# Discovery pipeline

This case study is based on a published AmpC β-lactamase virtual-screening campaign.
The study docked an ultra-large make-on-demand compound library against AmpC and experimentally tested a prioritized subset of compounds.
The main scientific question was whether docking rank, library scale, compound-selection strategy, and experimental testing scale affect hit discovery.
The original docking receptor was based on PDB 1L2S.
Final experimental cocrystal structures are available for selected hits: 9C81, 9C6P, 9C84, and 9DHL.
A CSV file from the study is available and contains the experimentally tested compounds and associated screening metadata.
Dataset file: `../assets/ampc_beta-lactamase.csv`

## Prompt 7: Interaction-profile analysis

Using the AmpC benchmark data and the final experimental cocrystal structures 9C81, 9C6P, 9C84, and 9DHL, analyze the ligands with available structures.
Use 1L2S as the original docking receptor and the final cocrystal structures only as experimental validation references.
Compare docked poses against crystallographic poses where possible.
Run pose-quality checks and protein-ligand interaction analysis.
Assess whether the predicted poses recover the key AmpC active-site interaction patterns.
Compare interaction fingerprints between docked and crystal poses.
Identify cases where docking recovered the binding mode well and cases where activity was recovered but the pose was incorrect.
Report ligand RMSD, pose-quality flags, recurring active-site contacts, and key failure modes.
