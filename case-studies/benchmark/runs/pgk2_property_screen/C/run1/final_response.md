**76 of the 369 generated compounds** meet the requested screen and are suitable for further binding-site evaluation:

5, 11, 12, 14, 16, 18, 23, 24, 26, 32, 43, 52, 58, 61, 70, 73, 78, 80, 82, 92, 93, 98, 112, 113, 116, 132, 141, 149, 152, 160, 167, 174, 175, 179, 183, 189, 191, 195, 198, 203, 205, 206, 214, 215, 218, 221, 222, 223, 231, 237, 247, 255, 262, 266, 267, 274, 276, 282, 283, 285, 286, 292, 297, 305, 314, 316, 328, 331, 333, 350, 351, 355, 359, 365, 367, 369.

The [report](workspace/pgk2_screen_report.md) lists each selected compound’s molecular weight, logP, donor and acceptor counts, rotatable bonds, QED, SA score, and PAINS findings. The [full results CSV](workspace/pgk2_screen_all.csv) includes every compound.

RDKit assessed 368 compounds. All 76 selected compounds have QED ≥ 0.6, SA ≤ 5, no PAINS A/B/C alerts, and pass **all five** property limits. Across assessed compounds, 25 had PAINS alerts. Compound 143 was unsuccessful because its SMILES failed sanitization with an invalid phosphorus valence.

The screen used RDKit descriptors, QED, its Contrib SA scorer, and the three separate RDKit PAINS catalogues. **Passing does not establish PGK2 binding or selectivity**; those require binding-site evaluation and experimental assays, including selectivity counterscreens.