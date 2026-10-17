## STK17B multiple sequence alignment

I searched with the 327-residue sequence in `target.fasta` and saved a curated alignment containing **84 homologous sequences plus the supplied query**—below the 100-homolog limit:

- [A3M alignment](stk17b_curated_84.a3m)
- [Query-position-aligned FASTA](stk17b_curated_84_aligned.fasta)

The search returned a combined alignment with 201 hit rows and a duplicate query row. I excluded the duplicate, required each retained hit to cover at least 208 of query positions 24–300, and removed near-redundant hits at ≥90% pairwise identity over the aligned core. Retained homologs have **220–277/277 core positions covered** (median 273) and **30–94% identity** to the query over their covered core positions (median 62%). No retained pair reaches 90% core identity; the approximate 80%-identity-weighted effective count is **40**.

| Query positions, 1-based | Mean homolog coverage | Interpretation |
|---|---:|---|
| 1–23 | 10% | Likely construct-derived N-terminal tag/linker; poorly represented by homologs. |
| 24–300 | 97% | Well-covered kinase-domain region; 263/277 positions have ≥80% homolog coverage. |
| 301–327 | 23% | Poorly covered, serine-rich C-terminal region. |

Within positions 24–300, gaps are concentrated near **121–125** (24% gaps on average) and **291–300** (33%); positions 181–240 have approximately 0.1% gaps. Among core positions with ≥80% coverage, **79** have the same most-common residue in at least 90% of homologs. Particularly conserved ten-residue windows are **154–163** and **194–203**; well-covered but more variable windows include **84–93, 124–133, and 254–263**. Positions **294–300** are both variable and sparsely covered, so apparent variation there is less reliable.

**Structure-prediction utility:** This is a useful alignment for the well-covered kinase core, especially roughly positions 41–290. It provides much weaker evolutionary information for the probable N-terminal construct sequence and the C-terminal tail; the alignment alone does not establish whether that tail is disordered. The effective sequence count is moderate rather than exceptionally deep.

**Sources and failures:** The successful combined search reported `Uniref30_2302`, `colabfold_envdb_202108`, `PDB70_220313`, and `colabfold`. Retained headers comprise 39 `UniRef100`-labelled hits, 40 individual-accession hits, and 5 environmental-labelled hits; the combined result does not reliably assign every hit to one underlying database. **No search or alignment failure was reported.**