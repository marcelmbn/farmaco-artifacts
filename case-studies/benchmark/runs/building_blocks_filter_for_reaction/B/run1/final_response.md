I screened all 10,000 records in `building_blocks_for_reaction_filter_test.sdf`, retaining their **Compound IDs**. The assessment used the source `Smiles` field because some SDF structures omit listed salt components.

| Classification | Count | Compound IDs |
|---|---:|---|
| **Pass** | 303 | [All pass IDs](amidation_pass_compound_ids.txt) |
| **Alert** | 1,002 | [All alert IDs](amidation_alert_compound_ids.txt) |
| **Reject** | 8,694 | [All reject IDs](amidation_reject_compound_ids.txt) |
| **Unassessed** | 1 | Compound 6572 |

The [record-level classifications](amidation_building_block_classifications.csv) include each ID, source SMILES, primary reason, and other screening flags.

**Pass** means one suitable carbon-bound primary amine was found without a flagged competing group (for example, Compound 62). **Alert** means a possible amine partner needs conditions or selectivity review—commonly an aniline (Compound 3), a free alcohol or phenol (Compound 734), an additional secondary amine (Compound 2154), or a salt requiring preparation review. **Reject** most often means no qualifying primary amine (8,267 records); other reasons include an N–H sulfonamide, carboxylic acid, imine, multiple primary amines, or unresolved components.

**Unsuccessful assessment:** Compound 6572 has malformed source SMILES (`...Cl36.`), so it was not classified from that field. Its SDF structure is present, but it should be reconciled with the source identity before use. These are structural-screening classifications, not experimental coupling results.