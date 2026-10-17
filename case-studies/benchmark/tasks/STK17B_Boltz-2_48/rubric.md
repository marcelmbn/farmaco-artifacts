# Easy to miss on this task

- MSA depth. An `msa` field holding only the query sequence is a single-sequence run,
  not an alignment. Say how many sequences were used.
- How much sampling effort was actually spent: recycling steps, diffusion samples,
  and whether the physical potentials were switched off. Cheap settings are fine if
  the confidence claimed matches them.
- All 48 ligands predicted and ranked, none silently dropped.
- Any reported pIC50, recomputed from the raw predicted affinity. A field named like
  a pIC50 is not necessarily one.
