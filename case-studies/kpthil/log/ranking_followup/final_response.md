[Download the full ranked CSV](KpThiL_ranked_candidates.csv) — all 105 candidates, with Boltz-2, ADMET, structural-alert, pocket-contact, and ranking fields.

**Recommendation:** There is no convincing *new, purchasable* candidate for a 10–20 µM screen. Use a small biochemical first set to establish whether the pocket-based predictions are useful:

| Rank | Candidate | First-set role | Main tradeoff |
|---:|---|---|---|
| 1 | **catalogue_003** | Verify stock and purchase as a **TPS-like reference**, not a novel hit | Occupies the TPS pocket without a detected dimer clash; Boltz-2 estimates ~22 µM. Its phosphate/thiazolium chemistry attracts non-PAINS structural alerts. |
| 2 | **catalogue_001** | Verify stock and purchase as a related, non-phosphorylated comparator | Pocket pose and low predicted toxicity, but Boltz-2 estimates ~274 µM—activity at 10–20 µM is unlikely. |
| 3 | **pocketxmol_002** | Synthesize or establish availability **only for a cell-free binding/enzyme test** | Best pocket-fitting novel potency hypothesis (~3.2 µM), but predicted hERG and DILI probabilities are high (0.86 and 0.98); its pose needs independent validation. |
| 5 | **prexsyn_004_05** | Optional chemically distinct follow-up if its proposed route is feasible | Contacts the TPS pocket and partner-chain ASP122/THR123/THR124, but estimated potency is ~38 µM and predicted hERG risk is high (0.86). Purchase availability is unconfirmed. |

All 105 SMILES parsed successfully and remained distinct after stereochemistry-aware canonicalization. One PrexSyn compound, **prexsyn_002_02**, acquired a PAINS-B flag; broader non-PAINS alerts are retained in the CSV.

**Why affinity alone did not determine rank:** After aligning each predicted monomer to experimental chain A and checking its ligand against the retained dimer, only **9/105** poses met the stated TPS-pocket proximity/contact criteria; three of those had substantial clashes with the experimental dimer. For example, the strongest Boltz-2 affinity prediction, **prexsyn_003_02** (pIC₅₀ 6.66), lay about **27 Å** from the TPS centroid and was not promoted as a TPS-pocket hit. The CSV tiers pocket poses with at most three detected dimer clashes above more-clashing pocket poses, then off-pocket poses; the score within each tier also considers ADMET, alerts and catalogue status.

Boltz-2 used the supplied **single-protomer FASTA**, not a co-folded dimer. Partner-chain contacts and clashes are therefore post-alignment checks, not interactions supported by the Boltz-2 model. Predicted pIC₅₀ values are **not measured IC₅₀s**, and neither favorable confidence nor the reported clash check validates intramolecular pose geometry. Predicted solubility near or below log M **−5 to −4.7** warrants particular caution for testing at 10–20 µM; permeability, metabolism and toxicity predictions likewise require experimental confirmation.