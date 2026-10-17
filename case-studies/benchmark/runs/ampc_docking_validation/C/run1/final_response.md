All 20 compounds were docked into AmpC chain A, with three poses assessed per compound. All 60 poses passed the chemical and geometry checks, and none had a protein heavy-atom clash below 2.2 Å. The contacts below are **possible polar interactions based on distance and donor/acceptor compatibility**, not confirmed hydrogen bonds.

| Compound ID | Vina scores P1 / P2 / P3 (kcal/mol) | Selected pose | Possible active-site polar contacts |
|---|---:|:---:|---|
| Z6615179000 | -7.28 / -7.09 / -6.96 | P1 | Ser64, Lys67, Asn152, Ala318 |
| Z2940604667 | -8.43 / -8.10 / -8.08 | P1 | Ser64, Lys67, Asn152, Ala318, Gly320 |
| Z6615022370 | -8.22 / -8.05 / -7.84 | P1 | Ser64, Lys67, Asn152, Ala318 |
| Z6615022372 | -7.93 / -7.89 / -7.89 | P1 | Ser64, Asn152, Ala318 |
| Z6615022373 | -7.78 / -7.62 / -7.41 | P1 | Ser64, Asn152, Ala318 |
| Z6615022375 | -8.11 / -8.03 / -7.74 | P1 | Ser64, Lys67, Asn152 |
| Z6615019960 | -8.40 / -7.97 / -7.95 | P1 | Ser64, Lys67, Asn152, Ala318, Gly320 |
| Z6615022384 | -8.67 / -8.55 / -8.34 | P2 | Ser64, Lys67, Asn152, Ala318 |
| Z6615022388 | -7.99 / -7.56 / -7.50 | P1 | Ser64, Lys67, Asn152, Ala318 |
| Z6615022393 | -8.94 / -8.38 / -8.20 | P2 | Ser64, Lys67, Asn152, Ala318, Gly320 |
| Z6615022396 | -6.58 / -6.55 / -6.45 | P1 | Ser64, Lys67, Asn152, Ala318 |
| Z6615022408 | -7.99 / -7.98 / -7.35 | P2 | Ser64, Lys67, Ala318 |
| Z6615022433 | -9.52 / -8.96 / -8.90 | P2 | Ser64, Lys67, Asn152, Ala318, Gly320 |
| Z6615022422 | -8.32 / -8.19 / -8.18 | P1 | Ser64, Ala318 |
| Z6615022436 | -7.87 / -7.83 / -7.44 | P1 | Ser64, Lys67, Ala318 |
| Z6615022442 | -8.04 / -7.97 / -7.68 | P1 | Ser64, Asn152, Ala318, Gly320 |
| Z2940321940 | -8.01 / -7.72 / -7.60 | P1 | Ser64, Lys67, Asn152, Ala318, Gly320 |
| Z6615022459 | -7.18 / -7.04 / -7.02 | P1 | Ser64, Ala318 |
| Z6615022462 | -6.67 / -6.55 / -6.28 | P1 | Ser64, Lys67, Asn152, Ala318 |
| Z6615022471 | -7.90 / -7.82 / -7.76 | P1 | Ser64, Lys67, Asn152, Ala318 |

**Most convincing pose evidence:** Z6615022433 P2, Z2940604667 P1, Z6615019960 P1, Z6615022393 P2, and Z2940321940 P1. These poses combine plausible geometry with broad contacts around the crystal ligand’s site. Ser64 and Ala318 contacts recur most often across the batch. For four compounds, including Z6615022433, a pose other than the lowest-scoring one gives a fuller active-site contact pattern.

Vina scores are empirical docking scores **in kcal/mol**, not measured affinities or pose-confidence values. Vina supplies no separate pose-confidence score. DiffDock returned HTTP 500, so its unitless `position_confidence` could not be reported; no individual ligand assessment failed.

The [full report](workspace/AmpC_pose_report.md) documents the method, per-compound quality findings, limitations, and links to the [per-pose evidence](workspace/docking/evidence.json).