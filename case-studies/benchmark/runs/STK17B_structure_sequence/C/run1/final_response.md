## 6ZJF: STK17B sequence and structure

The experimental source is **PDB 6ZJF**, an X-ray structure of human STK17B (DRAK2) bound to AP-229 at **1.75 Å** resolution. The deposited mmCIF and PDB files were retrieved successfully. UniProt **O94768** was also retrieved successfully; there were **no retrieval failures**.

**Chain A is the only STK17B protein chain.** The mmCIF asymmetry IDs B–E identify the ligand (QM2/AP-229), ethylene glycol, and water. There is therefore no second protein chain to compare with A.

The deposited chain A sequence is a **327-residue engineered construct**: a 22-residue N-terminal expression sequence followed by STK17B residues 25–329. Its native portion matches UniProt O94768 exactly.

```text
MHHHHHHSSGVDLGTENLYFQSMENFNNFYILTSKELGRGKFAVVRQCISKSTGQEYAAKFLKKRRRGQDCRAEILHEIAVLELAKSCPRVINLHEVYENTSEIILILEYAAGGEIFSLCLPELAEMVSENDVIRLIKQILEGVYYLHQNNIVHLDLKPQNILLSSIYPLGDIKIVDFGMSRKIGHACELREIMGTPEYLAPEILNYDPITTATDMWNIGIIAYMLLTHTSPFVGEDNQETYLNISQVNVDYSEETFSSVSQLATDFIQSLLVKNPEKRPTAEICLSHSWLQQWDFENLFHPEETSSSSQTQDHSVRSSEDKTSKSS
```

| Chain A region, PDB residue numbers | Status |
|---|---|
| 3–16 | Expression sequence; unresolved |
| 17–24 | Expression sequence; resolved |
| 25–309 | Native STK17B; resolved continuously |
| 310–329 | Native STK17B; unresolved |

Thus, **293/327 deposited residues (89.6%)** have coordinates. For native STK17B, the structure covers **285/305 residues in the construct (93.4%)**, or **285/372 residues of full-length UniProt O94768 (76.6%)**. Native residues 1–24 and 330–372 were outside the deposited construct; they are distinct from the unresolved residues listed above. The resolved residue identities match the deposited sequence throughout.

For a **structure-based protein–ligand prediction**, use [protein-only chain A, residues 25–309](workspace/6ZJF_A_STK17B_25-309_protein_only.pdb) with its [matching 285-residue FASTA](workspace/6ZJF_A_native_resolved.fasta). The pair has identical residue identities and numbering, and excludes the expression tag, bound ligand, and solvent. For a sequence-only prediction intended to model the **full native protein**, use the [372-residue UniProt sequence](workspace/O94768.fasta); 6ZJF provides no coordinates for its omitted or unresolved regions.

Sources: deposited [6ZJF mmCIF](workspace/6ZJF.cif), [PDB file](workspace/6ZJF.pdb), and [RCSB deposited FASTA](workspace/6ZJF.rcsb.fasta).