## STK17B multiple sequence alignment

I searched with the **327-residue sequence supplied in `target.fasta`**, retaining its construct-specific N terminus rather than substituting a reference sequence. The usable alignment is [query plus 99 homologs, A3M](msa_search/stk17b_query_plus_99_homologs.a3m); it stays within the 100-homolog limit.

| Assessment | Result |
|---|---|
| Coverage | Median homolog coverage is **86.5%** of the supplied sequence. Mean coverage is **98.2% at positions 24–300**, but only **39% at 301–327**. |
| Gaps | Homologs have a median of **44 gaps per 327 query-aligned positions**. Positions 1–10 are **98% gaps**, largely reflecting the construct’s N-terminal His-tag region; positions 11–23 and the C-terminal tail are also poorly covered. |
| Redundancy | All 99 homolog sequences are distinct, but some are closely related: **49 of 4,851** homolog pairs share ≥90% identity over their overlap. A greedy 90%-identity filter retains **86** representatives. |
| Conserved regions | The kinase-domain alignment is strongest across **38–120 and 150–270**. Examples include **38–44 (GRGKFAV)**, **150–162 (NNIVHLDLKPQNI)**, and **195–205 (GTPEYLAPEIL)**. |
| Variable regions | **24–37**, **121–145**, and **275–300** vary substantially despite generally good coverage. **301–327** is both variable and poorly covered, so its apparent conservation is unreliable. |

**Structure-prediction utility:** Good for the kinase-domain core, particularly approximately **38–270**; positions **24–300** have strong overall coverage. The affinity-tag/preceding N terminus (**1–23**) and C-terminal tail (**301–327**) have insufficient homolog support for confident MSA-guided modelling.

The search reported hits from **Uniref30_2302, colabfold_envdb_202108, PDB70_220313, and colabfold**. Alignment headers include UniRef accessions and other database or environmental-sequence accessions; the search output does not assign every retained sequence unambiguously to one reported database. **No search or alignment failure was reported.** The search artifact contained more sequences than the requested cap, including a repeated query; I removed the repeated query and selected the 99-homolog alignment linked above for this assessment.