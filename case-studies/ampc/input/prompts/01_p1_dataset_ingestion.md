# Discovery pipeline

This case study is based on a published AmpC β-lactamase virtual-screening campaign.
The study docked an ultra-large make-on-demand compound library against AmpC and experimentally tested a prioritized subset of compounds.
The main scientific question was whether docking rank, library scale, compound-selection strategy, and experimental testing scale affect hit discovery.
The original docking receptor was based on PDB 1L2S.
Final experimental cocrystal structures are available for selected hits: 9C81, 9C6P, 9C84, and 9DHL.
A CSV file from the study is available and contains the experimentally tested compounds and associated screening metadata.
Dataset file: `../assets/ampc_beta-lactamase.csv`

## Prompt 1: Dataset ingestion and orientation

A CSV file from a published AmpC β-lactamase virtual-screening campaign is available.
Load the dataset into the Fármaco database.
Inspect the imported records and summarize what scientific information the dataset contains.
Identify the key fields available for retrospective benchmarking.
Report the number of compounds, available identifiers, docking-related fields, experimental activity fields, and selection-strategy fields.
