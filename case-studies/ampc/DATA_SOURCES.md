# AmpC data sources and redistribution status

Checked on 2026-10-28. This file records source evidence; it does not grant a new licence to third-party material.

## Experimental compound data

Liu et al., *The impact of library size and scale of testing on virtual screening*, Nature Chemical Biology **21**, 1039–1045 (2025), [doi:10.1038/s41589-024-01797-w](https://doi.org/10.1038/s41589-024-01797-w).

The paper's data-availability statement locates the tested compounds' identifiers, SMILES, docking scores, ranks and affinities in **Supplementary Table 1** and the accompanying source data. It also links to the authors' [large-scale docking database](https://lsd.docking.org/). These are the retrieval starting points; the archived records do not preserve the exact original CSV download URL.

The local filename used in the experiments is `ampc_beta-lactamase.csv`, with 1,521 data rows and SHA-256:

```
0e1187daf2110b114ff9170b8faf2b5666702f0c471b369ea5768b6df3353afd
```

No explicit redistribution licence or author permission for this particular CSV was found in the package or the source paper's data-availability statement. Availability for download alone is not recorded here as redistribution permission. The repository's GPL licence does not establish licensing terms for third-party input data.

The imported data also survive in `data/farmaco.db`, normalized analysis tables and conversation/tool records. Removing a standalone CSV would not remove those copies or settle their redistribution status. No assertion of clearance is made for those retained study-derived data.

## PDB coordinates

The archived receptor and reference co-crystals derive from PDB **1L2S, 9C81, 9C6P, 9C84 and 9DHL**. [RCSB PDB's usage policy](https://www.rcsb.org/pages/policies) states that PDB archive data files are available under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). This confirms the upstream terms for these PDB coordinate data; it does not describe licences for unrelated external resources or model services. Retain the PDB identifiers and scientific source citations when reusing them.

## Execution environment

[`environment-manifest.json`](environment-manifest.json) records the archived executions, file hashes, tool identifiers and recoverable Boltz-2 request settings. Marcel Müller confirmed on 2026-10-28 that the recorded workflow, separate Boltz-2 completion and no-database ablation used `gpt-5.5`. Agent model names remain null in the unchanged raw exports; the manifest records the author confirmation separately. The execution code commit, immutable tool/model versions, service images and RNG seeds are not preserved. The manifest identifies the inspected **artifact repository revision** separately and does not substitute it for the unknown **execution code revision**.

## Historical configuration evidence

The manifest also identifies historical snapshots from the local `elagente-demo`, `ElAgente` and nested `ElAgenteFarmaco` repositories. In September, both agent factories defaulted to `claude-sonnet-4-5-20250929`, subject to `MODEL_BUILD_AGENT` or an explicit model argument. The contemporaneous `.env.example` instead specified `gpt-5.5`. Commit `0d802dd42f1caf11d08656e65ec230557b0fb176` changed the factory defaults to `gpt-6-sol` on October 2. These source settings alone do not identify the model actually used in September, particularly because database-backed agent graphs could retain their earlier model configuration. The runtime model is recorded as `gpt-5.5` on the basis of Marcel Müller’s subsequent confirmation, rather than inferred from the factory default.

The historical build files declare RDKit 2025.09.5, PLIP 3.0.0, P2Rank 2.5.1, Pocketeer 0.3.0 and PoseBusters 0.6.3; the manifest records additional declared dependencies and PrexSyn pins. It also identifies source references that were mutable, including PrexSyn weights at `main` and PocketXMol at `feat/api`. These are **declared build settings**, not verified installed versions for the archived runs.

The September 10 parent/submodule update postdates the first archived turn by about twelve minutes. The September 18 parent update predates the Boltz-2 completion by about forty minutes. Neither commit timestamp proves which revision was deployed or whether the working tree had local changes. Exact execution revisions therefore remain unknown.
