# AmpC docking and pose assessment

Using `receptor.pdb` and all 20 compounds in `ampc_ligands.csv`, predict how the compounds could bind to AmpC.
Evaluate at most three predicted poses per compound for chemical and geometric plausibility, receptor clashes and active-site interactions.
Compare recurring interaction patterns across the batch.
Report compound IDs, the scores available from the chosen prediction method, pose-quality findings, key contacts and failed assessments.
Distinguish pose confidence from docking energies or affinity estimates, including units where applicable.
Explain the score meanings and select up to five compounds with the most convincing pose evidence.
