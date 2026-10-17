## AmpC synthesis-supported analogue search

PrexSyn returned results for **all 10 seeds**; no searches failed. After removing exact copies of the parent structures, I retained **34 distinct candidates**, with no more than four per seed. The [candidate file](ampc_synthesis_analogues.csv) reports every candidate’s SMILES, parent, search similarity, calculated synthetic-accessibility score, molecular properties, structural alerts, proposed reaction steps, building-block IDs and SMILES, and selection status. [Parent properties](ampc_parent_properties.csv) are provided for comparison.

**17 candidates are selected for further study:**

| Parent seed | Retained | Selected candidate IDs |
|---|---:|---|
| Z6615179000 | 4 | P2 |
| Z2940604667 | 2 | P2 |
| Z6615022370 | 4 | P3, P4, P5 |
| Z6615022372 | 3 | P4† |
| Z6615022373 | 4 | P2, P5 |
| Z6615022375 | 4 | P4, P5 |
| Z6615019960 | 1 | P2 |
| Z6615022384 | 4 | P2, P3 |
| Z6615022388 | 4 | P2, P4 |
| Z6615022393 | 4 | P2†, P5 |

The selected set spans calculated MW **324–480**, cLogP **1.1–4.3**, and synthetic-accessibility scores **2.08–3.88** (lower is easier). Two selected candidates, **Z2940604667-P2** and **Z6615019960-P2**, retain a PAINS sulfonamide alert also present in their respective parents; none has a BRENK alert in this screen. Selection favors tractable scaffold changes and property diversity, not predicted AmpC potency.

**Route qualifications.** Every retained candidate has a proposed route with identified building blocks, but these are computational proposals, not validated procedures or confirmed stock availability. †Z6615022372-P4 has multiple possible regioisomeric products; †Z6615022393-P2 has multiple proposed acylation products and a questionable acetate source. Confirm those routes before synthesis. Z6615179000-P2 is a hydrolysable diester and needs stability testing. The search for Z6615019960 yielded only **one** non-parent analogue. For Z6615022375, two other returned hits are resolved stereoisomers of the stereounspecified parent—not new connectivities—and were not selected. Reaction names in the candidate file are **inferred from depicted transformations**; conditions and yields were not supplied.