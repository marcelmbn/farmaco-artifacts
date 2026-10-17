## PDB 6ZJF: STK17B sequence and structure

**Source:** The retrieved [RCSB PDB 6ZJF](https://www.rcsb.org/structure/6ZJF) file is an experimental, 1.75 Å X-ray crystal structure of human STK17B (DRAK2) bound to AP-229. The retrieved structure is stored at `pdb_structures/STK17B_6zjf_6d79d9b0.pdb`. Both the structure and deposited-sequence retrievals succeeded; **no retrieval failures** were reported.

**Chain identities:** **A is the only protein chain.** Its coordinate file also contains the bound ligand QM2 (AP-229), plus EDO and waters, under author chain A. The ligand may appear as a separately labelled chain in an RCSB display, but it is **not a second STK17B protein chain**; there are therefore no protein-chain differences to compare.

The deposited **chain A construct sequence** is 327 residues long. Its PDB residue numbers run from **A:3–329**, rather than 1–327:

```text
>6ZJF_1|Chain A|STK17B deposited construct
MHHHHHHSSGVDLGTENLYFQSMENFNNFYILTSKELGRGKFAVVRQCISKSTGQEYAAKFLKKRRRGQD
CRAEILHEIAVLELAKSCPRVINLHEVYENTSEIILILEYAAGGEIFSLCLPELAEMVSENDVIRLIKQI
LEGVYYLHQNNIVHLDLKPQNILLSSIYPLGDIKIVDFGMSRKIGHACELREIMGTPEYLAPEILNYDPI
TTATDMWNIGIIAYMLLTHTSPFVGEDNQETYLNISQVNVDYSEETFSSVSQLATDFIQSLLVKNPEKRP
TAEICLSHSWLQQWDFENLFHPEETSSSSQTQDHSVRSSEDKTSKSS
```

| Chain A region | Coordinate status | Interpretation |
|---|---|---|
| **A:3–16** | Missing, 14 residues | Engineered N-terminal sequence |
| **A:17–24** | Resolved | Remaining engineered N-terminal sequence |
| **A:25–309** | Resolved | Native STK17B portion |
| **A:310–329** | Missing, 20 residues | Native C-terminal portion of the deposited construct |

In total, **293/327 construct residues are resolved (89.6%)**. The resolved sequence matches the corresponding deposited sequence **exactly**; there are no missing internal residues between A:17 and A:309. For the native portion *included in this construct*, coverage is **285/305 residues (93.4%)**. These percentages do not describe coverage of full-length human STK17B.

**Protein–ligand prediction inputs:** For a structure-based prediction, use the experimental **chain A coordinates**, retaining the bound AP-229 ligand only if the method needs a reference ligand; remove other non-protein components as required by that method. If a sequence must correspond exactly to those coordinates, use **A:17–309**, preserving the residue-number mapping. The deposited 327-residue FASTA is appropriate when the *entire crystallized construct* is requested, but its missing A:3–16 and A:310–329 segments have no experimental coordinates and must not be treated as resolved. A native-only model can instead use **A:25–309**, deliberately excluding the resolved expression-tag residues A:17–24.