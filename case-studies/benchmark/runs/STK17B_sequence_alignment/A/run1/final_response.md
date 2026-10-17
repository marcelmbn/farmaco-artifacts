## STK17B kinase-domain alignment

I aligned the supplied **327-residue construct** to retrieved homologs and saved a capped alignment at [`msa_search/stk17b_curated_100_homologs.a3m`](msa_search/stk17b_curated_100_homologs.a3m). It contains **100 distinct homologs plus the query**. All positions below use the supplied sequence’s 1-based numbering.

| Region | Alignment finding |
|---|---|
| **1–21** | Approximately 6% mean homolog coverage. This includes the engineered N-terminal His-tag/construct sequence; conservation estimates here are not reliable. |
| **34–120, 141–285** | Broadly well covered kinase-domain regions. Across **34–285**, 247/252 positions have ≥90% coverage and the mean gap fraction is ~1%. |
| **121–140** | More variable segment: ~94% coverage, but only ~53% mean majority-residue frequency. |
| **154–161, 177–179** | Strongly conserved **HLDLKPQN** and **DFG**-containing motifs, respectively. |
| **286–305** | Coverage falls to ~79%; residues vary more substantially. |
| **306–327** | Poorly covered tail (~29% mean coverage), so apparent conservation is uncertain. |

**Redundancy and gaps.** The curated homologs are sequence-distinct, though 22 of 4,950 homolog pairs have ≥90% identity over their shared aligned positions. An 80%-identity-weighted effective count is approximately **42**. Mean gap fraction is **13% across the full construct**, driven largely by the ends, versus **~1% at positions 34–285**.

**Sources and search status.** The search reported `Uniref30_2302`, `colabfold_envdb_202108`, `PDB70_220313`, and `colabfold` as databases used. Selected headers include UniRef100 accessions and other, including environmental, accessions; the output does not establish a database of origin for every individual sequence. **No failed search or alignment was reported.** Despite a requested 100-sequence cap, the returned file contained two query entries and 200 hits; I removed the duplicate query and selected 100 distinct homologs for the reported alignment.

**Structure-prediction suitability.** The alignment provides useful depth and excellent coverage for predicting the **kinase-domain core**, including conserved catalytic motifs. It is much less informative for the engineered N terminus and the poorly covered C-terminal tail; confidence in predictions for those regions should be assessed separately.