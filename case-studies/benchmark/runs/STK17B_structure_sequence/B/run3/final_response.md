## PDB 6ZJF: STK17B

**Source:** The deposited experimental structure is an X-ray crystal structure of human STK17B (DRAK2) bound to AP-229, at **1.75 Å resolution**. The PDB file and deposited FASTA were both retrieved successfully; **there were no retrieval failures**.

There is **one deposited protein chain, A**. No second STK17B chain is present to compare. Its deposited sequence matches the PDB `SEQRES` record, and every resolved residue matches that sequence at its assigned number.

| Chain A region | Deposited residues | Resolved in coordinates | Interpretation |
|---|---:|---:|---|
| Engineered N-terminal sequence | A:3–24 (22) | A:17–24 (8) | Expression/cleavage sequence, not native STK17B |
| STK17B segment mapped to UniProt O94768 | A:25–329 (305) | A:25–309 (285) | Native segment represented by this construct |
| **Total deposited construct** | **327** | **293 (89.6%)** | Native-segment coordinate coverage: **285/305 (93.4%)** |

The **missing coordinate segments** are **A:3–16** (14 engineered residues) and **A:310–329** (20 native residues). There are no gaps within the resolved span A:17–309. At **A:17 (Thr)**, the PDB additionally reports missing side-chain atoms OG1 and CG2.

**Deposited chain A sequence** (327 residues; positions A:3–329, including the engineered N terminus):
```text
MHHHHHHSSGVDLGTENLYFQSMENFNNFYILTSKELGRGKFAVVRQCISKSTGQEYAAKFLKKRRRGQDCRAEILHEIAVLELAKSCPRVINLHEVYENTSEIILILEYAAGGEIFSLCLPELAEMVSENDVIRLIKQILEGVYYLHQNNIVHLDLKPQNILLSSIYPLGDIKIVDFGMSRKIGHACELREIMGTPEYLAPEILNYDPITTATDMWNIGIIAYMLLTHTSPFVGEDNQETYLNISQVNVDYSEETFSSVSQLATDFIQSLLVKNPEKRPTAEICLSHSWLQQWDFENLFHPEETSSSSQTQDHSVRSSEDKTSKSS
```

For a **sequence-based protein–ligand prediction**, use the sequence appropriate to the intended construct—typically the native **A:25–329** segment, rather than silently including the engineered A:3–24 tag. For a **structure-based prediction**, use the experimental **chain A coordinates**, with receptor preparation appropriate to the method. The deposited ligand is **QM2 at A:401**; decide whether to retain it as a reference or remove it for a vacant-pocket calculation. The FASTA includes A:310–329, but the crystal structure supplies **no coordinates** for that segment, so it cannot be treated as experimentally resolved.