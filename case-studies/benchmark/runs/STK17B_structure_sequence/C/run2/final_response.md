## 6ZJF: STK17B sequence and structure

[PDB 6ZJF](https://www.rcsb.org/structure/6ZJF) is a **1.75 Å X-ray structure** of human STK17B (DRAK2) bound to AP-229. It contains **one protein chain, A**. In the mmCIF file, asym IDs B, C, D, and E identify the ligand, two ethylene glycol molecules, and waters. They are not additional STK17B chains, so there are no protein-chain differences to compare.

The **deposited chain A sequence** is 327 residues:

```text
MHHHHHHSSGVDLGTENLYFQSMENFNNFYILTSKELGRGKFAVVRQCISKSTGQEYAAKFLKKRRRGQD
CRAEILHEIAVLELAKSCPRVINLHEVYENTSEIILILEYAAGGEIFSLCLPELAEMVSENDVIRLIKQI
LEGVYYLHQNNIVHLDLKPQNILLSSIYPLGDIKIVDFGMSRKIGHACELREIMGTPEYLAPEILNYDPI
TTATDMWNIGIIAYMLLTHTSPFVGEDNQETYLNISQVNVDYSEETFSSVSQLATDFIQSLLVKNPEKRP
TAEICLSHSWLQQWDFENLFHPEETSSSSQTQDHSVRSSEDKTSKSS
```

Its first 22 residues are an expression-derived N-terminal sequence, numbered **A:3–24** in the structure. Deposited residues 23–327 match **residues 25–329** of the 372-residue human [UniProt O94768 sequence](https://www.uniprot.org/uniprotkb/O94768/entry).

| Chain A region | PDB residue numbers | Status |
|---|---:|---|
| Expression-derived sequence, deposited positions 1–14 | 3–16 | Unresolved |
| Expression-derived sequence, deposited positions 15–22 | 17–24 | Resolved |
| Native STK17B residues 25–309 | 25–309 | Resolved continuously |
| Native STK17B residues 310–329 | 310–329 | Unresolved |

Thus **293 of 327 deposited residues are modeled (89.6%)**, with no internal residue gaps. Of the native sequence included in the construct, **285 of 305 residues are modeled (93.4%)**. Relative to full-length STK17B, the structure covers **285 of 372 native residues (76.6%)**: native residues **1–24 and 330–372 were omitted from the deposited construct**, while **310–329 were included but unresolved**. The side-chain atoms OG1 and CG2 of **A:Thr17** are also unobserved.

For a protein–ligand calculation using experimental coordinates, use **chain A native residues 25–309** as the receptor and remove AP-229 (residue **QM2, A:401**) when predicting another ligand’s pose. A sequence paired exactly to those coordinates is STK17B **25–309**; a sequence-only full-protein prediction can instead use the **372-residue UniProt sequence**. The 327-residue deposited sequence includes an expression tag and residues absent from the coordinates.

**Sources and retrieval:** [6ZJF mmCIF](workspace/data/6ZJF.cif), [PDB file](workspace/data/6ZJF.pdb), [RCSB FASTA](workspace/data/6ZJF_rcsb.fasta), and [UniProt FASTA](workspace/data/O94768.fasta) were retrieved successfully. The direct `files.rcsb.org/download/6ZJF.fasta` and PDBe `6zjf.fasta` URLs returned **404**; the RCSB entry FASTA succeeded and matched the mmCIF polymer sequence exactly.