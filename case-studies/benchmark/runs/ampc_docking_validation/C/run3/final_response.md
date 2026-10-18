I docked all 20 compounds to AmpC and assessed three poses per compound. The full per-compound contact analysis, methods, and limitations are in the [pose report](workspace/ampc_pose_report.md).

**Scores below are AutoDock Vina docking scores in kcal/mol** for poses 1–3. More negative scores are favored by Vina; they are neither pose-confidence values nor measured affinities.

| Compound ID | Vina p1 / p2 / p3 | Representative active-site contacts or finding |
|---|---:|---|
| Z6615179000 | −7.21 / −7.14 / −7.09 | Ser64, Asn152, Ala318; p3 leaves the reference pocket |
| Z2940604667 | −8.45 / −8.19 / −8.11 | Ser64, Asn152, Ala318, Gly320; p2 shifts toward the edge |
| Z6615022370 | −8.37 / −8.08 / −7.80 | Ser64, Asn152, Ala318; three core-pocket poses |
| Z6615022372 | −8.10 / −8.08 / −8.03 | Ser64, Asn152, Tyr221, Ala318; close agreement across poses |
| Z6615022373 | −7.89 / −7.39 / −7.29 | Ser64, Asn152, Ala318 |
| Z6615022375 | −8.55 / −8.31 / −8.27 | Ala318, Ser64, Thr316, Asn152 |
| Z6615019960 | −8.18 / −7.83 / −7.64 | Asn152, Ala318, Ser64, Lys67; consistent pocket placement |
| Z6615022384 | −8.59 / −8.58 / −8.56 | p3 makes the clearer Ser64–Asn152–Ala318 contact pattern |
| Z6615022388 | −7.37 / −7.30 / −7.12 | Ser64, Asn152, Lys67; p2 lies outside the reference pocket |
| Z6615022393 | −8.79 / −8.15 / −8.10 | Asn152, Tyr150, Ser64, Thr316; differing pocket orientations |
| Z6615022396 | −6.99 / −6.95 / −6.72 | Ala318, Ser64, Asn152 |
| Z6615022408 | −7.47 / −7.46 / −7.20 | Ser64, Asn152, Ala318 |
| Z6615022433 | −8.99 / −8.67 / −8.66 | p2/p3 better match the Ser64–Asn152–Ala318 core than p1 |
| Z6615022422 | −6.93 / −6.82 / −6.66 | p3 has the clearer core contact network |
| Z6615022436 | −8.16 / −7.89 / −7.76 | p2 contacts Ala318, Ser64, Asn289, Thr316; p1 is peripheral |
| Z6615022442 | −8.40 / −8.15 / −8.03 | p2 better matches the Ser64–Asn152–Ala318 core |
| Z2940321940 | −7.97 / −7.85 / −7.60 | Asn152, Ser64, Ala318 |
| Z6615022459 | −7.41 / −7.33 / −7.32 | Ala318, Ser64, Gly317, Asn289 |
| Z6615022462 | −7.62 / −7.57 / −7.54 | Asn152, Ser64, Ala318 |
| Z6615022471 | −7.95 / −7.68 / −7.51 | Asn152, Ser64 |

**Most convincing pose evidence:** Z6615022372, Z6615019960, Z6615022370, Z6615022375, and Z6615022393. Their selection weighs repeated pocket placement and plausible polar contacts alongside score. Across the batch, putative polar contacts recur most often at Ser64, Asn152, and the Ala318 backbone.

All 60 poses passed PoseBusters geometry and protein-overlap checks, and none had a severe receptor clash. The clearest site-location failures were **Z6615179000 p3** and **Z6615022388 p2**; **Z6615022436 p1** was peripheral. These contacts are distance-based putative hydrogen bonds, without angle validation. A reference-inhibitor redocking check recovered a crystal-like pose at rank 2 (0.86 Å RMSD), while rank 1 was 2.29 Å away—an example of why small Vina score differences should not decide pose quality alone. The hosted DiffDock request failed with HTTP 500, so no DiffDock confidence scores are available.

The [per-pose metrics](workspace/docking/pose_metrics.csv) include all contacts and quality checks; the [Vina energy components](workspace/docking/docking_summary.json) are saved separately.