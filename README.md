# El Agente Farmaco artifacts

Raw data and supporting artifacts for the El Agente Farmaco publication.

## Case studies

- [`case-studies/tbxt/`](case-studies/tbxt/): retrospective computational comparison of an El Agente Farmaco TBXT ligand-prioritization workflow with an independently completed expert-led campaign.
- [`case-studies/pgk2/`](case-studies/pgk2/): prospective computational PGK2 co-crystal-pocket pilot with PGK1 comparison, complete execution provenance, generated structures, normalized audit tables, and reproducible figures.
- [`case-studies/ampc/`](case-studies/ampc/): retrospective AmpC β-lactamase benchmark against a published ultra-large virtual-screening campaign, covering dataset ingestion, rank-versus-activity enrichment, blinded pre-experimental selection, pocket detection, cocrystal pose and interaction recovery, ADMET triage, four generative follow-up methods, and a separate Boltz-2 affinity run over the resulting shortlist, with the lossless ten-turn execution record and scripts that re-derive every reported number.

Each case-study directory contains its own scope, provenance, and reproducibility notes. Do not interpret computational scores in these packages as experimental measurements unless a file explicitly identifies them as such.
