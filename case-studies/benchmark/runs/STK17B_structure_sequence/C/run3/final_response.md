## PDB 6ZJF: STK17B sequence and structure

[RCSB PDB 6ZJF](https://www.rcsb.org/structure/6ZJF) is a 1.75 Å X-ray structure of STK17B bound to AP-229. The deposited protein sequence is chain A’s 327-residue construct:

```text
MHHHHHHSSGVDLGTENLYFQSMENFNNFYILTSKELGRGKFAVVRQCISKSTGQEYAAKFLKKRRRGQD
CRAEILHEIAVLELAKSCPRVINLHEVYENTSEIILILEYAAGGEIFSLCLPELAEMVSENDVIRLIKQI
LEGVYYLHQNNIVHLDLKPQNILLSSIYPLGDIKIVDFGMSRKIGHACELREIMGTPEYLAPEILNYDPI
TTATDMWNIGIIAYMLLTHTSPFVGEDNQETYLNISQVNVDYSEETFSSVSQLATDFIQSLLVKNPEKRP
TAEICLSHSWLQQWDFENLFHPEETSSSSQTQDHSVRSSEDKTSKSS
```

Its first 22 residues are a cloning tag/linker. The remaining 305 residues match [UniProt O94768](https://rest.uniprot.org/uniprotkb/O94768.fasta) positions 25–329 exactly; no substitutions were found.

| Chain in mmCIF | Identity | Coordinate coverage |
|---|---|---|
| A | **Only STK17B protein chain** | PDB residues A17–A309, continuous |
| B | AP-229 ligand, component QM2 | Nonprotein |
| C, D | Two ethylene glycol molecules | Nonprotein |
| E | Water | Nonprotein |

Chain A resolves **293/327 construct residues (89.6%)**. This includes tag residues A17–A24 and **285/305 deposited STK17B residues (93.4%)**, or 285/372 residues of full-length STK17B (76.6%). Deposited residues **A3–A16** (`MHHHHHHSSGVDLG`) and **A310–A329** (`SSQTQDHSVRSSEDKTSKSS`) have no coordinates. Native STK17B residues 1–24 and 330–372 were outside the construct. There is no second protein chain to compare; B–E are nonprotein components.

For a prediction matching the experimental construct, use the [deposited FASTA](workspace/6zjf_deposited_construct.fasta). For a native STK17B sequence prediction, use UniProt O94768 or its residues 25–329. For coordinate-based protein–ligand prediction, use the [native protein-only receptor, A25–A309](workspace/6zjf_stk17b_native_A25_A309.pdb); the [original mmCIF](workspace/sources/6zjf.cif) retains the bound ligand.

The RCSB mmCIF, deposited FASTA, and UniProt FASTA all returned HTTP 200. **No retrieval failures occurred.** The [mapping report](workspace/6zjf_sequence_structure_report.md) records the source and numbering details.