# Discovery pipeline

This case study is based on a published AmpC β-lactamase virtual-screening campaign.
The study docked an ultra-large make-on-demand compound library against AmpC and experimentally tested a prioritized subset of compounds.
The main scientific question was whether docking rank, library scale, compound-selection strategy, and experimental testing scale affect hit discovery.
The original docking receptor was based on PDB 1L2S.
Final experimental cocrystal structures are available for selected hits: 9C81, 9C6P, 9C84, and 9DHL.
A CSV file from the study is available and contains the experimentally tested compounds and associated screening metadata.
Dataset file: `../assets/ampc_beta-lactamase.csv`

## Partial prompt files

Each file below is self-contained (intro + one task) and runnable with
`uv run python eval/scripts/run_prompt.py --prompt-file <file>`.
This overview file is not itself a prompt.

- Prompt 1: Dataset ingestion and orientation — `p1_dataset_ingestion.md`
- Prompt 2: Docking rank versus activity — `p2_docking_rank_vs_activity.md`
- Prompt 3: Selection strategy analysis — `p3_selection_strategy.md`
- Prompt 5: Blinded follow-up selection — `p5_blinded_followup_selection.md`
- Prompt 6: Pocket detection and analysis — `p6_pocket_detection.md`
- Prompt 7: Interaction-profile analysis — `p7_interaction_profiles.md`
- Prompt 8: ADMET-based hit triage — `p8_admet_triage.md`
- Prompt 9: Generative follow-up design — `p9_generative_followup.md`

## Expected answer, prompt 7
Expected outcome:
PLIP should identify recurring AmpC active-site contacts for the crystallographic ligands, especially around S64, K67, Q120, Y150, N152, S212, Y221, G317, A318, and T319.
The three better pose-recovered ligands should show higher overlap between docked-pose and crystal-pose interaction fingerprints.
Z4462773688 should be flagged as a failure or partial failure in pose recovery because its experimentally observed pose is flipped relative to docking.
The analysis should therefore separate “activity recovery” from “pose recovery”: docking can identify active compounds even when individual binding geometries are imperfect.

## Comments MM

Original reference: [Slack message](https://aspuru.slack.com/archives/C098RQ5JQTH/p1770650226597429)

## Citation

```bibtex
@article{liuImpactLibrarySize2025,
  title = {The Impact of Library Size and Scale of Testing on Virtual Screening},
  author = {Liu, Fangyu and Mailhot, Olivier and Glenn, Isabella S. and Vigneron, Seth F. and Bassim, Violla and Xu, Xinyu and {Fonseca-Valencia}, Karla and Smith, Matthew S. and Radchenko, Dmytro S. and Fraser, James S. and Moroz, Yurii S. and Irwin, John J. and Shoichet, Brian K.},
  year = 2025,
  month = jul,
  journal = {Nature Chemical Biology},
  volume = {21},
  number = {7},
  pages = {1039--1045},
  publisher = {Nature Publishing Group},
  issn = {1552-4469},
  doi = {10.1038/s41589-024-01797-w},
  urldate = {2026-05-15},
  abstract = {Virtual ligand libraries for ligand discovery have recently increased 10,000-fold. Whether this has improved hit rates and potencies has not been directly tested. Meanwhile, typically only dozens of docking hits are assayed, clouding hit-rate interpretation. Here we docked a 1.7\,billion-molecule virtual library against {$\beta$}-lactamase, testing 1,521 new molecules and comparing the results to a 99\,million-molecule screen where 44 molecules were tested. In a larger screen, hit rates improved twofold, more scaffolds were discovered and potency improved. Fifty-fold more inhibitors were found, supporting the idea that the large libraries harbor many more ligands than are being tested. In sampling smaller sets from the 1,521, hit rates only converged when several hundred molecules were tested. Hit rates and affinities improved steadily with docking score. It may be that as the scale of docking libraries and their testing grows, both ligands and our ability to rank them will improve.},
  copyright = {2025 The Author(s), under exclusive licence to Springer Nature America, Inc.},
  langid = {english},
  keywords = {Chemical libraries,Proteases,Small molecules,Virtual screening,X-ray crystallography},
  file = {/Users/marcelmueller/Zotero/storage/9TI7TZKX/Liu et al. - 2025 - The impact of library size and scale of testing on virtual screening.pdf}
}
```
