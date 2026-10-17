**Source and chain identity.** PDB **6ZJF** is a 1.75 Å X-ray structure of human STK17B (DRAK2) in complex with AP-229. Its deposited protein sequence and coordinates were both retrieved successfully. The deposited structure contains **one protein chain, A**; there are no protein chains to compare.

| Chain A region | Deposited sequence | Resolved in coordinates |
|---|---:|---:|
| Entire construct, A:3–329 | 327 residues | 293 residues, A:17–309 (**89.6%**) |
| STK17B portion, A:25–329 | 305 residues | 285 residues, A:25–309 (**93.4%**) |
| Engineered N-terminal segment, A:3–24 | 22 residues | 8 residues, A:17–24 |

The deposited sequence is the **construct**, not an untagged full-length STK17B sequence:

```text
A:3–329
MHHHHHHSSGVDLGTENLYFQSMENFNNFYILTSKELGRGKFAVVRQCISKSTGQEYAAKFLKKRRRGQDCRAEILHEIAVLELAKSCPRVINLHEVYENTSEIILILEYAAGGEIFSLCLPELAEMVSENDVIRLIKQILEGVYYLHQNNIVHLDLKPQNILLSSIYPLGDIKIVDFGMSRKIGHACELREIMGTPEYLAPEILNYDPITTATDMWNIGIIAYMLLTHTSPFVGEDNQETYLNISQVNVDYSEETFSSVSQLATDFIQSLLVKNPEKRPTAEICLSHSWLQQWDFENLFHPEETSSSSQTQDHSVRSSEDKTSKSS
```

**Unresolved segments:** A:3–16 (`MHHHHHHSSGVDLG`) and A:310–329 (`SSQTQDHSVRSSEDKTSKSS`). There are no internal residue gaps or amino-acid mismatches between the deposited sequence and resolved residues. A:17 is present but lacks side-chain atoms OG1 and CG2.

**Protein–ligand prediction inputs.** For a sequence-based model of this deposited construct, use its deposited sequence; for native-STK17B-focused prediction, use **A:25–329**, excluding the engineered A:3–24 segment. For structure-based prediction, use the experimental **chain A coordinates**, preferably the native resolved region **A:25–309** after appropriate receptor preparation. Do not treat the unresolved A:310–329 tail as experimentally positioned. The structure also contains bound ligand **QM2 at A:401**, EDO, and waters; handle these deliberately according to whether the task is pose reproduction or docking a new ligand.