# Discovery pipeline

This case study is based on a published AmpC β-lactamase virtual-screening campaign.
The study docked an ultra-large make-on-demand compound library against AmpC and experimentally tested a prioritized subset of compounds.
The main scientific question was whether docking rank, library scale, compound-selection strategy, and experimental testing scale affect hit discovery.
The original docking receptor was based on PDB 1L2S.
Final experimental cocrystal structures are available for selected hits: 9C81, 9C6P, 9C84, and 9DHL.
A CSV file from the study is available and contains the experimentally tested compounds and associated screening metadata.
Dataset file: `../assets/ampc_beta-lactamase.csv`

## Prompt 8: ADMET-based hit triage

Using the AmpC benchmark data, identify experimentally active compounds and rank them by developability.
Use experimental activity only to define the hit set.
Within the hit set, rank compounds using predicted ADMET properties, structural alerts, ligand properties, chemical diversity, and supplier availability.
Prioritize compounds that combine activity with favorable predicted solubility, permeability, metabolic stability, low toxicity risk, clean structural-alert profiles, and practical availability.
Report the top follow-up candidates and explain the main ADMET or structural liabilities that deprioritized other hits.
