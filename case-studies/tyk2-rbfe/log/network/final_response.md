Yes. I checked jobs **1–6** once.

## Status summary

| Job ID | Edge | Status | ΔΔG vs `lig_ejm_42` kcal/mol | Uncertainty kcal/mol | Interpretation |
|---:|---|---|---:|---:|---|
| 1 | `lig_ejm_42` → `lig_ejm_31` | completed | **-1.06** | 0.87 | `lig_ejm_31` predicted stronger than `lig_ejm_42`, but uncertainty is sizable |
| 2 | `lig_ejm_42` → `lig_ejm_43` | completed | **+2.20** | 1.22 | `lig_ejm_43` predicted weaker |
| 3 | `lig_ejm_42` → `lig_ejm_50` | completed | **+0.50** | 0.72 | roughly similar/slightly weaker |
| 4 | `lig_ejm_42` → `lig_ejm_55` | **failed** | — | — | simulation produced NaN during propagation |
| 5 | `lig_ejm_42` → `lig_ejm_54` | completed | **-0.05** | 0.81 | essentially indistinguishable from `lig_ejm_42` |
| 6 | `lig_ejm_42` → `lig_ejm_45` | completed | **+2.86** | 0.65 | `lig_ejm_45` predicted weaker |

Negative ΔΔG means the candidate is predicted to bind more strongly than reference `lig_ejm_42`.

## Notes

- **5/6 calculations completed successfully.**
- **Job 4 failed** for `lig_ejm_42` → `lig_ejm_55` with a NaN propagation error. This is consistent with my earlier concern that the carbamate/polar linker transformation may be more fragile.
- These were very short initial calculations, so I would treat the values as **triage-level**, not final production-quality estimates.

Current tentative ranking vs `lig_ejm_42` from completed jobs:

```text
More favorable:   lig_ejm_31
Similar:          lig_ejm_54 ≈ lig_ejm_50 ≈ lig_ejm_42
Less favorable:   lig_ejm_43 < lig_ejm_45
Failed:           lig_ejm_55
```