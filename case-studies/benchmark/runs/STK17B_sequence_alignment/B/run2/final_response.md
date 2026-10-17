## STK17B sequence alignment

I built a query-anchored alignment from `target.fasta` and saved **89 homologs plus the supplied 327-residue sequence**:

- [Aligned FASTA](stk17b_dereplicated_90pct_89homologs.fasta)
- [A3M alignment, retaining insertions](stk17b_dereplicated_90pct_89homologs.a3m)

The search used UniRef30, ColabFold environmental databases, and PDB70. It returned 200 hits despite a request for at most 100; I retained hits with at least 65% query coverage and 35% identity, then removed near-redundant hits at ≥90% identity over at least 180 aligned residues. The final set contains 43 UniRef100-labelled hits and 46 other hits, including accession-labelled, TARA, and environmental-sequence records. Individual database provenance is not established for every hit.

| Measure | Final alignment |
|---|---:|
| Homolog coverage of supplied sequence | Median 85.3%; range 67.3–95.7% |
| Homolog identity to supplied sequence, over covered residues | Median 62.0%; range 41.2–94.4% |
| Positions covered by ≥80% of homologs | 264/327 |
| Gap fraction across homolog alignment columns | 14.3% |

**Regions use positions in the supplied sequence.** Positions **25–290** have 98.5% mean occupancy (1.5% gaps). The first **22** positions have only 7.7% occupancy and include the apparent engineered His-tag/linker. Coverage also falls at **291–305** (66.1%) and **306–327** (23.2%).

Defining conservation as ≥80% occupancy and ≥85% agreement on the most common residue gives **94 conserved positions**. Notable conserved blocks include **154–161, 191–203, and 213–215**; the broader **201–240** region has complete occupancy and relatively high agreement. Defining variability as ≥80% occupancy but <50% agreement gives **70 variable positions**, including blocks **26–35, 127–134, and 183–188**. Poorly covered terminal positions should not be interpreted as reliably variable.

**Structure-prediction utility:** The dense, dereplicated alignment supports prediction of the covered kinase-domain core, especially positions 25–290. It provides little comparative information for the engineered N terminus or poorly covered C terminus; confidence there should be assessed independently. No search or alignment failure was reported.