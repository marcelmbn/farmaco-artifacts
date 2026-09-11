## ADMET-based triage of AmpC active hits

**Hit-set definition:** compounds with numeric experimental `Ki (µM)` values.  
`NH` and `HB` were excluded from the active-hit set.

- Active numeric-Ki hits: **298**
- Ki ≤1 µM: **6**
- Ki ≤10 µM: **16**
- Ki ≤50 µM: **57**

I used experimental activity only to define the hit set. Within the hit set, ranking used predicted ADMET, RDKit properties, structural alerts, Tc diversity, and Enamine exact availability.

Workflows run:

- ADMET-AI: run `13`
- RDKit descriptors: run `14`
- Structural-alert screening: run `15`
- Enamine REAL exact supplier lookup: run `17`

---

## Hit-set developability overview

| Property / filter | Hits passing |
|---|---:|
| Clean structural-alert profile | 215 / 298 |
| Enamine exact available | 71 / 298 |
| Good predicted solubility, logS ≥ -3 | 84 / 298 |
| Acceptable solubility, logS ≥ -4 | 208 / 298 |
| Better predicted Caco2, ≥ -5 | 147 / 298 |
| Low hERG risk, <0.3 | 173 / 298 |
| Low Ames risk, <0.5 | 289 / 298 |
| Low ClinTox risk, <0.25 | 285 / 298 |
| Low DILI risk, <0.5 | 4 / 298 |
| High DILI risk, ≥0.8 | 241 / 298 |

**Main dataset-level liability:** predicted DILI risk was high for most active hits, including many potent compounds. This should be treated as a model-based triage warning rather than definitive toxicity.

---

## Top developability-ranked active hits

Ranked by ADMET/property/alert/availability/diversity score within the active set. Ki is shown for context but was not used to score developability.

| Priority | ZINC ID | Catalog ID | Ki, µM | logS | Caco2 | hERG | DILI | Ames | QED | Alert clean | Enamine exact |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---|---|
| 1 | ZINCln00000knrJ5 | Z4277804718 | 303.74 | -2.76 | -4.99 | 0.23 | 0.59 | 0.13 | 0.74 | yes | yes |
| 2 | ZINCou000005LBQ1 | Z4462773688 | 322.96 | -3.74 | -5.12 | 0.14 | 0.25 | 0.16 | 0.84 | yes | no |
| 3 | ZINCmn00000dzoy1 | Z6615014758 | 108.35 | -2.68 | -5.15 | 0.17 | 0.73 | 0.23 | 0.86 | yes | yes |
| 4 | ZINClt000000Oq1o | Z5389129999 | 297.55 | -2.38 | -5.12 | 0.09 | 0.55 | 0.18 | 0.79 | yes | no |
| 5 | ZINCpc00000fKdh6 | Z6615015159 | 126.87 | -2.54 | -5.41 | 0.11 | 0.73 | 0.11 | 0.71 | yes | yes |
| 6 | ZINCnE000001D5PV | Z1445446994 | 93.61 | -3.74 | -4.83 | 0.48 | 0.57 | 0.16 | 0.78 | yes | no |
| 7 | ZINCrw000008vgii | Z6615043549 | 182.44 | -2.80 | -5.29 | 0.25 | 0.78 | 0.28 | 0.75 | yes | yes |
| 8 | ZINCop0000098EyS | Z6615014745 | 42.71 | -2.73 | -4.95 | 0.07 | 0.93 | 0.04 | 0.77 | yes | yes |

### Interpretation

The best overall developability profiles are not the most potent compounds. They are mostly moderate or weak active hits with cleaner predicted ADMET and alert profiles. The strongest purely developability-balanced candidates are:

1. **ZINCln00000knrJ5 / Z4277804718**  
   - Exact Enamine availability  
   - Good solubility, permeability, QED, low hERG/Ames/ClinTox  
   - Main drawback: weak Ki, 303.74 µM; DILI still moderate

2. **ZINCou000005LBQ1 / Z4462773688**  
   - Best DILI profile among top candidates  
   - Clean alerts, good QED, good MW/logP/TPSA  
   - Main drawbacks: weak Ki, 322.96 µM; not exact-available in Enamine lookup  
   - This corresponds to cocrystal **9C81**

3. **ZINCnE000001D5PV / Z1445446994**  
   - Better activity, Ki 93.61 µM  
   - Clean alerts, low DILI relative to most hits, good Caco2/QED  
   - Main drawbacks: hERG borderline, not exact-available

---

## Potent, practical follow-up candidates

If potency and immediate availability are weighted more heavily, the best practical set is the subset with:

- Ki ≤50 µM
- clean structural-alert profile
- Enamine exact availability

There were **9** such compounds, but **none** had low predicted DILI risk.

| ZINC ID | Catalog ID | Ki, µM | logS | Caco2 | hERG | DILI | QED | Main note |
|---|---|---:|---:|---:|---:|---:|---:|---|
| ZINCoN00000eb66T | Z6615014610 | 1.00 | -4.33 | -4.89 | 0.32 | 0.95 | 0.70 | potent/available; high DILI, lipophilic |
| ZINCpv0000009ARJ | Z6615022433 | 13.57 | -4.09 | -4.78 | 0.26 | 0.93 | 0.87 | good QED; high DILI |
| ZINCon00000986RR | Z6615015390 | 32.79 | -2.61 | -5.14 | 0.08 | 0.95 | 0.85 | good solubility/QED; high DILI |
| ZINCoz000005jTV2 | Z6615036658 | 35.90 | -2.80 | -5.01 | 0.24 | 0.92 | 0.79 | balanced properties; high DILI |
| ZINCnw00000290xU | Z6615017593 | 36.74 | -2.42 | -5.11 | 0.13 | 0.93 | 0.87 | good solubility/QED; high DILI |
| ZINCot000004AncV | Z6615017518 | 37.84 | -2.84 | -5.06 | 0.17 | 0.96 | 0.84 | good properties; high DILI |
| ZINCop0000098EyS | Z6615014745 | 42.71 | -2.73 | -4.95 | 0.07 | 0.93 | 0.77 | strongest practical balanced candidate despite DILI |
| ZINCpz000008YxG6 | Z6615022384 | 44.63 | -3.45 | -5.01 | 0.41 | 0.85 | 0.83 | hERG moderate, DILI high |
| ZINCoB000003U6KG | Z6615015126 | 47.38 | -3.48 | -4.74 | 0.23 | 0.89 | 0.76 | good Caco2; high DILI |

**Most attractive practical candidate:**  
**ZINCop0000098EyS / Z6615014745** — Ki 42.71 µM, exact available, clean alerts, good solubility/permeability, very low hERG/Ames/ClinTox, acceptable QED. Main concern is high predicted DILI.

---

## Why potent hits were often deprioritized

The most potent compounds generally had liabilities:

| Example | Ki, µM | Liability |
|---|---:|---|
| ZINCox000008HLjQ | 0.46 | high DILI, not exact-available |
| ZINCnO00000dMi90 / 9C6P ligand | 0.86 | high DILI, logP >4, poorer solubility, not exact-available |
| ZINCox0000081DUA / 9DHL ligand | 0.95 | high DILI, not exact-available |
| ZINCoL00000dWJgJ / 9C84 ligand | 1.31 | high DILI, hERG risk, structural-alert fail, not exact-available |
| ZINCqw000005Dd2D | 3.10 | high DILI, alert fail, poor solubility |

Recurring deprioritization factors:

1. **Predicted DILI risk** — dominant liability across the active set.
2. **Structural alerts** — 83 / 298 active hits failed PAINS/BRENK filters.
3. **Supplier availability** — only 71 / 298 had exact Enamine REAL matches.
4. **Solubility/lipophilicity** — several potent hits had logS worse than -4 and/or logP >4.
5. **hERG risk** — less common than DILI but important for some potent ligands.

---

## Final recommendation

For immediate follow-up, I would prioritize two tracks:

1. **Practical potency track:**  
   Start with the 9 potent, clean, exact-available hits, especially **ZINCop0000098EyS**, **ZINCon00000986RR**, **ZINCnw00000290xU**, and **ZINCot000004AncV**. These combine measurable activity, availability, clean alerts, and reasonable physicochemical profiles, but need DILI-risk mitigation.

2. **Developability rescue track:**  
   Explore weaker but cleaner hits such as **ZINCln00000knrJ5**, **ZINCou000005LBQ1**, **ZINClt000000Oq1o**, and **ZINCnE000001D5PV** as starting points for potency optimization because they have better predicted toxicity/developability balance.

No compound in the current active set is ideal across potency, toxicity, alerts, solubility, and availability; the main optimization goal should be **retaining AmpC activity while lowering predicted DILI risk and improving solubility/availability**.