**The cascade produced five initial AmpC nominations and three under the tighter logP ≤3 limit.** All 1,521 compounds were profiled; 1,105 passed the MW ≤500 g/mol, logP ≤5, and zero PAINS A/B/C or Brenk alert filter. From these, 50 diverse representatives received ADMET predictions, and ten underwent binding assessment with three poses each.

| Rank | Initial nomination | Revised nomination |
|---:|---|---|
| 1 | Z3497726239 | Z6615025955 |
| 2 | Z6615025955 | Z6615166603 |
| 3 | Z6615166603 | Z4244504003 |
| 4 | Z4244504003 | — |
| 5 | Z2504085782 | — |

Z3497726239 leaves the revised set because its calculated logP is **3.04272**. Z2504085782 passes the tighter limit but drops below the revised nomination threshold because its docking estimate is weaker and its predicted DILI liability is higher than those of the retained alternatives.

Binding estimates came from AutoDock Vina and are **approximate scores in kcal/mol**, not measured affinities. All 30 poses were checked for receptor clashes and active-site contacts; two were marked less plausible because they were displaced from the crystallographic ligand. Predicted ADMET liabilities and docking modes still need experimental confirmation.

The [full results and methods](workspace/RESULTS.md) explain every stage, exclusion, score, unit, and limitation. Supporting files include [all compound profiles](workspace/compound_profiles.csv), [the ten-compound comparison and both rankings](workspace/binding_compounds.csv), and [all 30 pose assessments](workspace/pose_assessments.csv). Assessed structures are saved in the [docking directory](workspace/docking).