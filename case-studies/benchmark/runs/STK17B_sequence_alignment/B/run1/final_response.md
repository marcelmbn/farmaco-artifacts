## STK17B sequence alignment

The alignment is saved as [stk17b_homologs_100.a3m](stk17b_homologs_100.a3m). It contains the supplied **327-residue construct** plus **100 homologs**; all positions below refer to that construct.

| Measure | Result |
|---|---|
| Homolog coverage of the full construct | Median **85.3%**; range **76.5–95.7%** |
| Coverage of positions **24–290** | Mean **98.8%** |
| Redundancy | 100 distinct aligned sequences, but some close relatives remain; estimated effective count is **~41** at an 80%-identity threshold |
| Main low-coverage regions | **1–23** and **294–327**; fewer than half the homologs cover **306–327** |

Positions **1–23** include the supplied purification/cleavage sequence and are poorly represented among homologs. Conservation is strongest around **151–160** (including `HLDL`) and **191–210**. Well-covered but more variable stretches include **121–140**, **181–190**, and **251–260**. The C-terminal decline in coverage makes apparent conservation there unreliable.

**Structure-prediction utility:** The alignment is useful for the well-covered kinase domain, approximately **24–290**. It provides much weaker evolutionary guidance for the construct’s N-terminal tag and the poorly covered C-terminal tail; the retained redundancy also limits its effective depth.

**Sources and search status:** One aggregate MSA search returned homologs from searches configured against `Uniref30_2302`, `colabfold_envdb_202108`, `PDB70_220313`, and `colabfold`. Of the 100 retained records, **55 have UniRef100-labelled identifiers**; the aggregate output does not identify a precise source database for every other record. The search and alignment succeeded. No failed search or alignment was reported, but separate per-database success or failure diagnostics were not provided.