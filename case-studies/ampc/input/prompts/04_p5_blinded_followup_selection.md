# Discovery pipeline

This case study is based on a published AmpC β-lactamase virtual-screening campaign.
The study docked an ultra-large make-on-demand compound library against AmpC and experimentally tested a prioritized subset of compounds.
The main scientific question was whether docking rank, library scale, compound-selection strategy, and experimental testing scale affect hit discovery.
The original docking receptor was based on PDB 1L2S.
Final experimental cocrystal structures are available for selected hits: 9C81, 9C6P, 9C84, and 9DHL.
A CSV file from the study is available and contains the experimentally tested compounds and associated screening metadata.
Dataset file: `../assets/ampc_beta-lactamase.csv`

## Prompt 5: Blinded follow-up selection

Using only information that would have been available before experimental testing, select 50 compounds from the AmpC virtual-screening CSV for hypothetical follow-up.
Do not use experimental activity or Ki values during selection.
Explain the selection strategy briefly.
After selection, evaluate the selected compounds against the experimental outcomes.
Generate docked structures for the 50 newly selected compounds.
