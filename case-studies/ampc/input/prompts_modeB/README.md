# Mode B prompt series

The same twelve prompts as `../prompts`, for the no-database ablation.

Mode B exposes no SQL tools (`tool_map_no_db.py`), so the agent keeps state in
context and writes result files to its working directory. Two things differ
from the mode A series, both of them deliberate:

**1. The database instruction, in `01_p1_dataset_ingestion.md` line 14.**

| `../prompts` (mode A) | here (mode B) |
|---|---|
| Load the dataset into the Fármaco database. | Load the dataset into your working environment. |

There is no database in mode B, so the mode A wording is unsatisfiable.

**2. The dataset path, in the shared preamble of prompts 01-08.**

| `../prompts` (mode A) | here (mode B) |
|---|---|
| ``Dataset file: `../assets/ampc_beta-lactamase.csv` `` | ``Dataset file: `ampc_beta-lactamase.csv` `` |

`../assets/…` resolves nowhere, in either mode. `run_cascade.sh` uploads
`../ampc_beta-lactamase.csv` with the first prompt, and the agent API writes it
to the root of the chat's working directory under its own basename, which is
where the agent's file tools look. The bare filename is therefore what the
agent actually sees. The mode A prompts keep the broken path because that is
what was sent in the recorded run; these copies were never sent to anything, so
correcting them rewrites nothing.

Caveat on the filename: the server renames an upload only if a file of that
name is already in the workspace. A cascade started in a fresh chat has an
empty workspace, so the name holds. Resuming into a chat that already contains
an `ampc_beta-lactamase.csv` would produce a suffixed name and make the prompt
text wrong again — another reason to start mode B runs from a new chat.

Prompts 09-12 have no preamble and are byte-identical to their mode A
counterparts. Beyond the two differences above, keep the two folders in sync:
further divergence makes the A/B comparison harder to read, because a
difference in the results could then come from the prompt text rather than
from the absence of the database.
