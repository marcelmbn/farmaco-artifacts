Yes. I ran **Boltz-2** on a shortlist of **10 novel generated AmpC analogs** against the original docking receptor **1L2S**.

Interpretation used:

- **Higher predicted pIC50 = better predicted potency**
- **Lower Boltz binding_affinity = better predicted affinity**
- **binding_probability** is a confidence-like binder probability; here values were mostly moderate, so rankings should be treated as relative prioritization, not absolute potency.

## Boltz-2 affinity results

| Rank by pIC50 | Generated ligand | Source | Boltz binding_affinity | Predicted pIC50 | Binding probability | Confidence |
|---:|---|---|---:|---:|---:|---:|
| 1 | `Cc1nc2c(cc1NS(=O)(=O)c1cccc(Cl)c1Cl)c(C)nn2C` | PrexSyn / strongest-hit analog | **0.504** | **7.50** | 0.271 | 0.893 |
| 2 | `Cc1nn(C)c2ncc(S(=O)(=O)Nc3cccc(Cl)c3O)cc12` | PrexSyn / strongest-hit analog | **0.723** | **7.20** | 0.224 | 0.925 |
| 3 | `COc1cc2nc(C)sc2cc1NS(=O)(=O)c1cccc(Cl)c1O` | PrexSyn / 9C6P analog | **0.742** | **7.17** | 0.414 | 0.963 |
| 4 | `Cc1nc2ccc(S(=O)(=O)Nc3cccc(Cl)c3O)cc2s1` | PrexSyn / 9C6P analog | 0.906 | 6.95 | 0.301 | 0.920 |
| 5 | `CC(=O)N1CCc2cc(S(=O)(=O)Nc3cccc(Cl)c3O)ccc21` | PrexSyn / 9DHL regioisomer | 0.926 | 6.92 | **0.469** | 0.919 |
| 6 | `CN1CCc2c(NS(=O)(=O)c3cccc(Cl)c3O)cccc21` | PrexSyn / 9DHL analog | 0.953 | 6.88 | 0.379 | 0.934 |
| 7 | `CS(=O)Cc1ccccc1NS(=O)(=O)c1cccc(Cl)c1O` | PrexSyn / ySao analog | 1.047 | 6.76 | 0.313 | 0.935 |
| 8 | `Cc1nccc(S(=O)(=O)Nc2cccc(Cl)c2O)c1Cl` | PrexSyn / pyrazine sulfonamide | 1.086 | 6.70 | 0.250 | 0.909 |
| 9 | `O=S(=O)(NCc1ccccc1)c1cccc(Cl)c1O` | MolMIM/PrexSyn minimalist analog | 1.219 | 6.52 | 0.426 | 0.942 |
| 10 | `Cc1nn(C)c(C)c1NS(=O)(=O)c1cccc(Cl)c1O` | MolMIM / pyrazole-truncated analog | 1.531 | 6.10 | 0.254 | 0.937 |

All 10 Boltz-2 jobs completed successfully.

---

## Best Boltz-2 affinity candidates

### 1. `Cc1nc2c(cc1NS(=O)(=O)c1cccc(Cl)c1Cl)c(C)nn2C`

- Best predicted pIC50: **7.50**
- Best predicted binding_affinity: **0.504**
- Clean PAINS/BRENK/NIH profile from earlier filtering.
- High similarity to the strongest measured hit.

**Caveat:** this analog replaces the phenolic OH with chlorine on one aryl ring. Although Boltz-2 likes it, this may disrupt the experimentally observed phenolic sulfonamide interaction pattern. I would not prioritize it alone without docking/interaction validation.

---

### 2. `Cc1nn(C)c2ncc(S(=O)(=O)Nc3cccc(Cl)c3O)cc12`

- Predicted pIC50: **7.20**
- Binding_affinity: **0.723**
- Retains phenolic sulfonamide motif.
- Good similarity to strongest-hit scaffold.

**Caveat:** earlier structural-alert screening found a BRENK/catechol-like alert associated with the phenolic aromatic system, but no PAINS/NIH alert.

---

### 3. `COc1cc2nc(C)sc2cc1NS(=O)(=O)c1cccc(Cl)c1O`

- Predicted pIC50: **7.17**
- Binding_affinity: **0.742**
- Highest Boltz confidence among the top candidates: **0.963**
- Binding probability: **0.414**
- 9C6P-inspired benzothiazole analog.

**Rationale:** This is one of the best integrated candidates because it combines strong Boltz-2 affinity, high confidence, similarity to a cocrystal-validated potent hit, and a clean PAINS/BRENK/NIH profile.

---

### 4. `CC(=O)N1CCc2cc(S(=O)(=O)Nc3cccc(Cl)c3O)ccc21`

- Predicted pIC50: **6.92**
- Binding_affinity: **0.926**
- Highest binding probability in the set: **0.469**
- 9DHL-inspired regioisomer.

**Rationale:** Slightly weaker predicted affinity than the top 3, but the highest binding probability and close relationship to a crystallographically validated submicromolar ligand make it attractive.

---

### 5. `CN1CCc2c(NS(=O)(=O)c3cccc(Cl)c3O)cccc21`

- Predicted pIC50: **6.88**
- Binding_affinity: **0.953**
- Binding probability: **0.379**
- Compact 9DHL analog with high QED and clean core alerts.

**Rationale:** Good balance of predicted affinity, compactness, QED, and 9DHL series relevance.

---

## Lower-priority despite good developability

### `O=S(=O)(NCc1ccccc1)c1cccc(Cl)c1O`

This minimalist analog had favorable ADMET/developability features earlier:

- MW ~298
- QED ~0.91
- Clean PAINS/BRENK/NIH
- Exact Enamine REALDB availability

But Boltz-2 predicted weaker affinity:

- pIC50: **6.52**
- binding_affinity: **1.219**

It remains useful as a ligand-efficiency or solubility-improvement probe, but it is not the strongest affinity candidate.

### `Cc1nn(C)c(C)c1NS(=O)(=O)c1cccc(Cl)c1O`

This MolMIM pyrazole-truncated analog had excellent QED and exact availability, but Boltz-2 ranked it lowest:

- pIC50: **6.10**
- binding_affinity: **1.531**

It may be too simplified relative to the active pharmacophore.

---

## Recommended Boltz-2-prioritized shortlist

I would advance these five for docking/interaction-profile validation and potential synthesis:

1. **`COc1cc2nc(C)sc2cc1NS(=O)(=O)c1cccc(Cl)c1O`**  
   Best integrated profile: strong Boltz affinity, high confidence, cocrystal-series relevance.

2. **`Cc1nn(C)c2ncc(S(=O)(=O)Nc3cccc(Cl)c3O)cc12`**  
   Strong predicted affinity and retains phenolic sulfonamide anchor.

3. **`CC(=O)N1CCc2cc(S(=O)(=O)Nc3cccc(Cl)c3O)ccc21`**  
   Highest binding probability; 9DHL-inspired.

4. **`CN1CCc2c(NS(=O)(=O)c3cccc(Cl)c3O)cccc21`**  
   Compact, high-QED 9DHL analog with good predicted affinity.

5. **`Cc1nc2c(cc1NS(=O)(=O)c1cccc(Cl)c1Cl)c(C)nn2C`**  
   Best Boltz pIC50, but only conditional priority because it may lose the phenolic OH interaction.

## Bottom line

Boltz-2 supports several of the PrexSyn-generated analogs as plausible AmpC binders. The strongest integrated candidates are the **benzothiazole methoxy analog**, the **fused pyrazolopyridine sulfonamide**, and the **9DHL regioisomer/compact analogs**. The top raw Boltz-2 scorer is attractive numerically but chemically riskier because it alters the phenolic sulfonamide recognition motif.