I submitted all ten TBXT–ligand pairs for Boltz-2 co-folding. **All ten requests returned confidence scores, but none returned a usable bound pose:** every structure file contains the 172-residue protein and zero ligand atoms. Protein contacts, pose clashes, and recurring binding sites therefore cannot be assessed. No compound has enough binding-mode evidence to select.

| Compound | Confidence | Ligand ipTM | Interface pLDDT | Protein contacts |
|---:|---:|---:|---:|---|
| 1 | 0.806 | 0.639 | 0.520 | Unavailable |
| 2 | 0.897 | 0.844 | 0.760 | Unavailable |
| 3 | 0.806 | 0.624 | 0.482 | Unavailable |
| 4 | 0.824 | 0.793 | 0.516 | Unavailable |
| 5 | 0.818 | 0.716 | 0.469 | Unavailable |
| 6 | 0.797 | 0.577 | 0.548 | Unavailable |
| 7 | 0.849 | 0.812 | 0.555 | Unavailable |
| 8 | 0.815 | 0.682 | 0.482 | Unavailable |
| 9 | 0.829 | 0.724 | 0.528 | Unavailable |
| 10 | 0.812 | 0.661 | 0.493 | Unavailable |

These scores estimate the model’s structural confidence. Ligand ipTM concerns the predicted protein–ligand arrangement; interface pLDDT concerns local confidence at the interface. Neither measures binding affinity or establishes that a ligand binds. Compound 2 has the strongest score-only signals, but its missing ligand coordinates prevent a pose assessment.

The [full report](workspace/tbxt_cofold_report.md) and [per-compound results](workspace/boltz2_results/summary.csv) include the remaining metrics and saved outputs.