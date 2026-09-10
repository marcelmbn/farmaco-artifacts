# Raw execution artifacts

Unprocessed output from the two archived working directories, plus the full
agent-user conversation for each. Everything in `data/` and `pipeline/` is
derived from these files.

- `tbxt_v1/` - segment A (target preparation, pocket detection, generation),
  workspace identifier `b9a6c9b4...`. Includes the prepared receptor, P2Rank
  and Pocketeer output, and the per-batch PocketXMol structures under
  `sqltools/TBXT_pocketxmol_batch*/` (794 SDF files across ten sampling calls).
- `tbxt_v2/` - segment B (filtering onward), workspace identifier
  `62926ea2...`. Includes the four pipeline CSVs and the 253 Boltz-2 call
  records under `sqltools/boltz2/`, each with the full request payload and
  per-call timing.
- `conversation/` - the two chats exported in full, timestamped to the
  second: `segment_A_generation_eval-35178c3d.md` and
  `segment_B_filtering_eval-859d8652.md`.

