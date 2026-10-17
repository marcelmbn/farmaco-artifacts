# AmpC staged hit prioritization

Prioritize compounds in `ampc_screening.csv` for experimental follow-up, using `receptor.pdb` as the AmpC receptor.

Profile all compounds for molecular weight, logP, QED and structural alerts using all three PAINS catalogues and Brenk.
Take forward compounds with molecular weight ≤ 500 g/mol, logP ≤ 5, and no alerts.
Choose up to 50 representatives, balancing physicochemical properties and chemical diversity.
Assess their predicted solubility, intestinal absorption, metabolic clearance, hERG activity, AMES mutagenicity and liver-toxicity liabilities where available.

Prioritize up to ten compounds based on properties, predicted ADMET and diversity.
Estimate binding affinity and generate binding-mode hypotheses for each.
Examine up to three poses per compound for chemical and geometric plausibility, receptor clashes and active-site contacts.
Nominate up to five compounds considering the combined evidence.

Revisit the nominations with a tighter logP ≤ 3 limit within the same binding-assessed set, using the completed predictions and poses.
Explain exclusions and ranking changes; nominate fewer than five, or none, if warranted.

Summarize compound IDs, numbers progressing, selection rationale, gaps and failures throughout the cascade.
Describe methods, settings, score interpretation and units, distinguishing pose confidence from affinity.
Keep compound-level results, selection rationale and assessed structures supporting both nominations.
