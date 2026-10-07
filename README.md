# El Agente Farmaco artifacts

Raw data and supporting artifacts for the El Agente Farmaco publication.

## Case studies

- [`case-studies/tbxt/`](case-studies/tbxt/): retrospective computational comparison of an El Agente Farmaco TBXT ligand-prioritization workflow with an independently completed expert-led campaign.
- [`case-studies/pgk2/`](case-studies/pgk2/): prospective computational PGK2 co-crystal-pocket pilot with PGK1 comparison, complete execution provenance, generated structures, normalized audit tables, and reproducible figures.
- [`case-studies/stk17b/`](case-studies/stk17b/): the same 256-ligand STK17B (DRAK2) Boltz-2 ranking instruction run twice, once with the Fármaco database and once with plain tool calls, with both execution records, both working directories, the full ranked table, PLIP interaction tables, and a script that re-derives every reported number.
- [`case-studies/ampc/`](case-studies/ampc/): retrospective AmpC β-lactamase benchmark against a published ultra-large virtual-screening campaign, covering dataset ingestion, rank-versus-activity enrichment, blinded pre-experimental selection, pocket detection, cocrystal pose and interaction recovery, ADMET triage, four generative follow-up methods, and a separate Boltz-2 affinity run over the resulting shortlist, with the lossless ten-turn execution record and scripts that re-derive every reported number.
- [`case-studies/shape/`](case-studies/shape/): the same 50-compound 3D shape and pharmacophore ranking against aspirin run under three agent architectures with one model (`gpt-6-sol`) — the Fármaco database, plain tool calls, and a standalone Codex coding agent — with all three execution records and working directories, three repeated runs per architecture with a blinded LLM review, an independent conformer-converged reference ranking, and scripts that re-derive duration, token, cost, fidelity, and ranking-quality numbers.
- [`case-studies/tyk2/`](case-studies/tyk2/): an interactive TYK2 seed-design campaign with 11 consolidated candidates, full Boltz-2 screening, and three completed seed-to-candidate Opal RBFE jobs, with the complete 28-turn conversation, final workspace, normalized analysis tables, and offline reproduction script.
- [`case-studies/tyk2-rbfe/`](case-studies/tyk2-rbfe/): Opal relative binding free energy calculations on the TYK2 congeneric series. A single prescribed edge is compared with DiffDock and Boltz-2, a 13-ligand RBFE network is proposed for review before any submission, and a first six-edge batch is collected asynchronously. Both lossless execution records and database snapshots are included, with retrospective comparison against published Ki values and a script that re-derives every reported number.

Each case-study directory contains its own scope, provenance, and reproducibility notes. Do not interpret computational scores in these packages as experimental measurements unless a file explicitly identifies them as such.
