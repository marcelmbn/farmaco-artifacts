## PDB 6ZJF: STK17B sequence and structure

**Source and retrieval.** Farmaco retrieved the deposited PDB structure for **6ZJF** and its deposited FASTA; both retrievals succeeded, with no retrieval failures. The file identifies the structure as a **1.75 Å X-ray crystal structure** of human STK17B (DRAK2) in complex with AP-229. Its sole protein chain is **A**. The bound ligand and other non-protein molecules are not additional STK17B chains.

| Chain A region (PDB residue numbers) | Identity and coverage |
|---|---|
| **3–329** | Deposited sequence: **327 residues**. The retrieved FASTA agrees with the structure’s SEQRES sequence. |
| **3–24** | **22-residue expression/cleavage tag**, `MHHHHHHSSGVDLGTENLYFQS`. Residues **3–16** are unresolved; **17–24** are resolved. |
| **25–329** | Deposited human STK17B segment, mapped in the PDB to UniProt O94768 residues 25–329: **305 residues**. |
| **25–309** | Resolved STK17B segment: **285 residues**, or **93.4%** of the deposited human segment. |
| **310–329** | Unresolved C-terminal STK17B segment: `SSQTQDHSVRSSEDKTSKSS`. |

In all, chain A has coordinates for **293/327 deposited residues (89.6%)**, continuously numbered **A:17–309**. The missing segments are **A:3–16** and **A:310–329**; no sequence substitutions were found among the resolved residues. The file also flags missing side-chain atoms at **Thr A:17**. **There is no second STK17B protein chain to compare.**

**Inputs for protein–ligand prediction.** Use the experimental **chain A coordinates**, preferably **A:25–309** after removing the resolved tag **A:17–24** and preparing the receptor; handle the crystallographic ligand separately according to whether the task uses its reference pose. For a sequence input matched exactly to those receptor coordinates, use the deposited **A:25–309** sequence. If a method instead needs the *deposited STK17B construct sequence*, use **A:25–329**, but recognize that **A:310–329 has no experimental coordinates** and would require modelling for a structural input. Do not treat the 327-residue FASTA—including its expression tag—as an unmodified, fully resolved STK17B structure.