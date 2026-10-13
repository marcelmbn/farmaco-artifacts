# KpThiL (Klebsiella pneumoniae ThiL) — handoff report (pocket analysis + prospective ligands)

This markdown captures the initial pocket definition and the first-pass prospective ligand set for KpThiL based on the unpublished experimental structure `KpThiL_refine_011.pdb`.

## Farmaco DB pointers (for later agents)

- Target: `target.id = 1` (name contains "KpThiL_refine_011"; PDB id and FASTA currently NULL)
- Ligand subsets:
  - `sub_8e5f264f`: 4 seed ligands (thiamine/TMP/pyrithiamine/oxythiamine)
  - `sub_98691100`: MolMIM seeds subset (thiamine + pyrithiamine)
  - `sub_9eef8216`: MolMIM-generated ligands (source_run_id=4)
  - `sub_00b26398`: **final proposed 50** (from `kpthil_proposed_50.csv`)
- Key runs: supplier_lookup run_id=1 (Enamine sim seeds), run_id=2 (ChemDiv sim seeds), run_id=5 (Enamine sim MolMIM ligands), csv_import run_id=7, PAINS run_id=8, RDKit descriptors run_id=11.
- Structures: `COUNT(structure)=0` → docking/PocketXMol not runnable yet.

## Scope & status

- Completed: binding-site definition (TPS-bound pocket), chain A/B comparison, pocket-finder corroboration (P2Rank + Pocketeer), purchasable prospective set selection (50), PAINS + RDKit descriptor screening.
- Not completed: docking and PocketXMol on the experimental structure (blocked by lack of persisted protein structures in DB).

## Key files

- `KpThiL_refine_011.pdb` — experimental dimeric KpThiL with TPS bound in both protomers
- `KpThiL_refine_011.pdb_predictions.csv` — P2Rank pocket predictions
- `cases/pockets.csv`, `cases/ligands.csv` — P2Rank eval mapping pockets ↔ bound ligands
- `KpThiL_refine_011_pocketeer/summary.txt` — Pocketeer pockets + volumes
- `kpthil_proposed_50.csv` — final 50-compound purchasable test set (Enamine IDs + SMILES)

## Step 1: binding-site definition from TPS (experimental)

### HETATM contents (non-water)

- EDO A:401 atoms=10
- EDO A:402 atoms=10
- EDO A:404 atoms=10
- MG C:3 atoms=1
- MG C:4 atoms=1
- MG C:5 atoms=1
- MG C:6 atoms=1
- TPS A:403 atoms=38
- TPS B:402 atoms=38

### TPS ligands used as pocket anchors (heavy-atom centroids)

- TPS A:403 centroid (-22.689, -6.431, 10.576); occ_mean=0.82 (min=0.82); B_mean=45.77
- TPS B:402 centroid (-27.636, -9.177, 40.051); occ_mean=0.79 (min=0.79); B_mean=50.67

### Chain A vs chain B pocket equivalence

- Same-chain contact-residue overlap (Jaccard): **0.727** at 4 Å; **0.826** at 6 Å (heavy-heavy contact criterion)
- Recommendation: use **chain A** as representative for pocket coordinate definitions, but keep **dimer context** (cross-chain residues can be within 4–6 Å).

### TPS contact residues (heavy-heavy min distance)

- TPS chain A residues within 4 Å (n=10): A:GLU263 (2.63 Å), A:ASN53 (3.04 Å), A:ASP215 (3.08 Å), A:HIS54 (3.10 Å), A:PHE55 (3.44 Å), A:LEU56 (3.51 Å), A:LEU168 (3.77 Å), A:HIS190 (3.79 Å), A:ASP47 (3.81 Å), A:ALA323 (3.95 Å)
- TPS chain A residues within 6 Å (n=25): A:GLU263 (2.63 Å), A:ASN53 (3.04 Å), A:ASP215 (3.08 Å), A:HIS54 (3.10 Å), A:PHE55 (3.44 Å), A:LEU56 (3.51 Å), A:LEU168 (3.77 Å), A:HIS190 (3.79 Å), A:ASP47 (3.81 Å), A:ALA323 (3.95 Å), A:GLY261 (4.06 Å), A:GLN172 (4.15 Å), B:THR124 (4.17 Å), A:SER214 (4.17 Å), A:LYS67 (4.42 Å), A:GLY52 (4.47 Å), A:TYR265 (4.51 Å), A:GLY262 (4.59 Å), B:THR123 (4.79 Å), B:ASP122 (5.09 Å), A:PHE322 (5.12 Å), A:THR48 (5.31 Å), A:VAL71 (5.56 Å), A:ASP320 (5.71 Å), A:LEU171 (5.84 Å)
- TPS chain B residues within 4 Å (n=9): B:HIS54 (2.94 Å), B:GLU263 (3.01 Å), B:ASN53 (3.16 Å), B:LEU56 (3.40 Å), B:HIS190 (3.68 Å), B:LEU168 (3.72 Å), B:PHE55 (3.84 Å), B:ASP215 (3.94 Å), B:GLN172 (3.97 Å)
- TPS chain B residues within 6 Å (n=23): B:HIS54 (2.94 Å), B:GLU263 (3.01 Å), B:ASN53 (3.16 Å), B:LEU56 (3.40 Å), B:HIS190 (3.68 Å), B:LEU168 (3.72 Å), B:PHE55 (3.84 Å), B:ASP215 (3.94 Å), B:GLN172 (3.97 Å), B:SER214 (4.02 Å), B:ASP47 (4.08 Å), B:THR48 (4.24 Å), B:TYR265 (4.35 Å), B:GLY261 (4.39 Å), B:GLY52 (4.41 Å), A:THR124 (4.44 Å), B:LYS67 (4.47 Å), A:ASP122 (4.76 Å), B:GLY262 (4.77 Å), B:LEU49 (5.53 Å), A:THR123 (5.62 Å), B:VAL71 (5.66 Å), B:LEU171 (5.93 Å)

### Key polar anchors (hetero-atom pairs ≤ 3.5 Å; heavy-heavy)

**TPS chain A (top pairs):**
- N4A(N) — A:GLU263 OE2(O) : 2.63 Å
- N4A(N) — A:GLU263 OE1(O) : 2.90 Å
- N3A(N) — A:ASN53 O(O) : 3.04 Å
- O2(O) — A:ASP215 OD1(O) : 3.08 Å
- O3(O) — A:HIS54 NE2(N) : 3.10 Å
- N4A(N) — A:HIS54 O(O) : 3.17 Å
- N3A(N) — A:HIS54 O(O) : 3.23 Å
- N1A(N) — A:ASN53 O(O) : 3.28 Å
- N3(N) — A:GLU263 OE1(O) : 3.38 Å

**TPS chain B (top pairs):**
- O3(O) — B:HIS54 NE2(N) : 2.94 Å
- N4A(N) — B:GLU263 OE1(O) : 3.01 Å
- N4A(N) — B:GLU263 OE2(O) : 3.03 Å
- N3A(N) — B:ASN53 O(O) : 3.19 Å
- N4A(N) — B:HIS54 O(O) : 3.25 Å
- N1A(N) — B:ASN53 O(O) : 3.31 Å
- N3(N) — B:GLU263 OE2(O) : 3.44 Å

Interpretation (structure-grounded): consistent close polar contacts involve **GLU263** and **ASN53 backbone O** to TPS ring nitrogens; **HIS54** sits adjacent to the phosphate region; **ASP215** is near the phosphate region (stronger/closer in chain A by simple distance screening).

## Pocket corroboration

### P2Rank pockets (ranked)

- pocket1 rank=1 prob=0.947 center=(-18.082,2.907,14.518) sas_points=188 surf_atoms=85
- pocket2 rank=2 prob=0.722 center=(-18.905,-6.654,39.718) sas_points=87 surf_atoms=38
- pocket3 rank=3 prob=0.121 center=(-12.924,-0.379,28.136) sas_points=11 surf_atoms=12
- pocket4 rank=4 prob=0.008 center=(-4.220,-12.399,13.184) sas_points=18 surf_atoms=18

### P2Rank eval: mapping to bound TPS

- `cases/pockets.csv`: pocket2 matched TPS_402 at rank=2 probaTP=0.7224
- `cases/ligands.csv`: TPS chain=G ligCode=402 dca4rank=2 closestPocketDist=2.6394 Å
- `cases/ligands.csv`: TPS chain=E ligCode=403 dca4rank=-1 closestPocketDist=4.6162 Å
Conclusion: the experimentally observed TPS pocket corresponds to **P2Rank pocket2** (TPS_402 match; closestPocketDist ~2.64 Å). The other TPS is close but not a DCA(4Å) hit in that eval (~4.62 Å).

### Pocketeer summary (volumes + centroids)

```text
Pocketeer Pocket Detection Summary
============================================================

Input: /data/6a2893db88a2e33d0b390d76ea8c2f7f/1a33a901738ef0d86fd04059d1b80121/ede3eccdcd1b05c03ca330c68edffd28/KpThiL_refine_011.pdb
Found 13 pocket(s)

Pocket 3:
  Score: 5.93
  Volume: 1475.0 A³
  Spheres: 49
  Residues: 11
    ARGA146, HISA223, LYSA226, ALAA227, TYRA319, ALAA323, GLUB5, PHEB6, SERB7, ALAB10 ... (1 more)
  Centroid: (-19.3, 12.0, 12.7)

Pocket 4:
  Score: 5.32
  Volume: 1117.8 A³
  Spheres: 54
  Residues: 14
    GLYA52, ASNA53, HISA54, PHEA55, LEUA56, ASPA58, ILEA59, ASPA60, ASPA63, LYSA67 ... (4 more)
  Centroid: (-21.3, -15.6, 10.6)

Pocket 7:
  Score: 5.26
  Volume: 1109.5 A³
  Spheres: 52
  Residues: 13
    ASNB53, HISB54, PHEB55, LEUB56, ASPB58, ILEB59, ASPB60, ASPB63, LYSB67, LEUB168 ... (3 more)
  Centroid: (-34.8, -3.4, 38.7)

Pocket 9:
  Score: 5.08
  Volume: 1078.6 A³
  Spheres: 46
  Residues: 10
    ASPA215, SERA219, GLYA222, HISA223, LYSA226, GLYA318, TYRA319, ASPA320, ALAA323, GLUB5
  Centroid: (-22.3, 5.9, 8.1)

Pocket 1:
  Score: 4.88
  Volume: 930.4 A³
  Spheres: 51
  Residues: 9
    ALAB51, PROB57, LEUB92, PROB93, GLUB94, ASPB96, TRPB99, LEUB100, LEUB128
  Centroid: (-35.0, 0.5, 25.2)

Pocket 12:
  Score: 4.84
  Volume: 1008.5 A³
  Spheres: 41
  Residues: 10
    TRPB154, ARGB233, ILEB234, ASPB235, ALAB238, CYSB292, ILEB293, GLYB294, GLNB295, ILEB306
  Centroid: (-14.4, -9.8, 66.8)

Pocket 5:
  Score: 4.61
  Volume: 936.6 A³
  Spheres: 37
  Residues: 15
    ASPA47, THRA48, LEUA49, ASNA53, HISA54, VALA71, ASPA215, TYRA265, ASPA320, PHEA322 ... (5 more)
  Centroid: (-22.3, -2.2, 14.6)

Pocket 10:
  Score: 4.36
  Volume: 831.2 A³
  Spheres: 35
  Residues: 12
    ARGA146, HISA321, PHEA322, ALAA323, SERB7, ILEB9, ILEB27, GLYB28, ASPB29, GLYB121 ... (2 more)
  Centroid: (-20.1, 6.1, 17.0)

Pocket 13:
  Score: 4.31
  Volume: 717.4 A³
  Spheres: 44
  Residues: 15
    ILEA44, SERA45, THRA46, ILEB9, GLYB26, ILEB27, GLYB28, ASPB29, ASPB30, CYSB31 ... (5 more)
  Centroid: (-14.5, 5.6, 20.9)

Pocket 2:
  Score: 4.21
  Volume: 726.2 A³
  Spheres: 38
  Residues: 8
    PROA57, LEUA92, PROA93, GLUA94, ASPA96, TRPA99, LEUA100, LEUA128
  Centroid: (-21.7, -20.5, 24.1)

Pocket 11:
  Score: 2.23
  Volume: 646.8 A³
  Spheres: 47
  Residues: 14
    GLYA26, ILEA27, GLYA28, ASPA29, ASPA30, CYSA31, ALAA32, THRA87, ILEA119, GLYA120 ... (4 more)
  Centroid: (-10.1, -5.4, 34.8)

Pocket 6:
  Score: 2.07
  Volume: 662.6 A³
  Spheres: 37
  Residues: 11
    PHEA13, ASPA14, ARGA15, ALAA19, ILEA27, PHEA108, LEUA111, ASPA112, META116, GLNA117 ... (1 more)
  Centroid: (-3.0, -12.8, 30.0)

Pocket 8:
  Score: 1.95
  Volume: 565.1 A³
  Spheres: 41
  Residues: 10
    VALA50, THRA91, PROA127, LEUA128, SERA129, VALB50, THRB91, PROB127, LEUB128, SERB129
  Centroid: (-26.8, -8.9, 25.0)
```
Practical mapping: pockets **4 (chain A)** and **7 (chain B)** capture the 52–67 region near TPS; pocket **5** overlaps strongly with the TPS-contact residue pattern including A47/A53/A54/A215/A265/A320/A322/A323.

## Candidate generation & purchasability (high level)

- Seeds: thiamine, TMP, pyrithiamine, oxythiamine.
- Supplier lookup (raw hits): total **925** hits returned across runs (Enamine sim: 185 + 736; ChemDiv sim: 4; Enamine exact for 3 ligands: 0).
- MolMIM generative expansion: 40 molecules generated (QED-optimized), then supplier lookup to identify purchasable analogs.
- Final selection: 50 Enamine catalogue IDs chosen (dedup by SMILES, light liability filtering during selection).

## Proposed purchasable test set (50)

Source of truth: `kpthil_proposed_50.csv`

|Rank|Name|SMILES|Vendor|Vendor ID|URL|
|---:|---|---|---|---|---|
|1|KpThiL_Prospective_01_CSSS00015206161|`CC1=C(SC=[N+]1CC2=CN=C(N=C2N)C)CCO`|enamine|CSSS00015206161|https://enaminestore.com/search?q=CSSS00015206161|
|2|KpThiL_Prospective_02_CSSS00102527169|`CC1=C(SC=[N+]1CC2=CC=C(N=C2N)C)CCO`|enamine|CSSS00102527169|https://enaminestore.com/search?q=CSSS00102527169|
|3|KpThiL_Prospective_03_CSSS00020675773|`CC1=C(SC=[N+]1CC2=CN=C(N=C2N)C)CCOP(=O)(O)O`|enamine|CSSS00020675773|https://enaminestore.com/search?q=CSSS00020675773|
|4|KpThiL_Prospective_04_CSSS00050928006|`CN(C)C(=O)CCSC1=NC(=CC(=N1)C)C`|enamine|CSSS00050928006|https://enaminestore.com/search?q=CSSS00050928006|
|5|KpThiL_Prospective_05_CSSS00039924420|`CCNC(=O)CCSC1=NC(=CC(=N1)C)C`|enamine|CSSS00039924420|https://enaminestore.com/search?q=CSSS00039924420|
|6|KpThiL_Prospective_06_CSSS00015379317|`CC1=C(SC2=NC3=NC(=NC=C3CN12)C)CCO`|enamine|CSSS00015379317|https://enaminestore.com/search?q=CSSS00015379317|
|7|KpThiL_Prospective_07_CSSS00121626444|`CC1=CC(=NC(=N1)SCCOC2=CC=C(C=C2)Cl)C`|enamine|CSSS00121626444|https://enaminestore.com/search?q=CSSS00121626444|
|8|KpThiL_Prospective_08_CSSS00121626412|`COC1=CC=CC=C1OCCSC2=NC(=CC(=N2)C)C`|enamine|CSSS00121626412|https://enaminestore.com/search?q=CSSS00121626412|
|9|KpThiL_Prospective_09_CSSS00048395414|`CCN(CC)C(=O)CSC1=NC(=CC(=N1)C)C`|enamine|CSSS00048395414|https://enaminestore.com/search?q=CSSS00048395414|
|10|KpThiL_Prospective_10_CSSS00046230089|`CC1=CC(=NC(=N1)SCC2=NC3=CC=CC=C3N2)C`|enamine|CSSS00046230089|https://enaminestore.com/search?q=CSSS00046230089|
|11|KpThiL_Prospective_11_CSSS00121615683|`CSC1=NN=C(S1)NC(=O)CSC2=NC(=CC(=N2)C)C`|enamine|CSSS00121615683|https://enaminestore.com/search?q=CSSS00121615683|
|12|KpThiL_Prospective_12_CSSS00046133119|`CC1=CC(=CC(=C1)C)NC(=O)CSC2=NC(=CC(=N2)C)C`|enamine|CSSS00046133119|https://enaminestore.com/search?q=CSSS00046133119|
|13|KpThiL_Prospective_13_CSSS00103994582|`CC1=CC(=NO1)NC(=O)CSC2=NC(=CC(=N2)C)C`|enamine|CSSS00103994582|https://enaminestore.com/search?q=CSSS00103994582|
|14|KpThiL_Prospective_14_CSSS00000576715|`CC1=CC(=NC(=N1)SCC(=O)C2=CC=C(C=C2)Br)C`|enamine|CSSS00000576715|https://enaminestore.com/search?q=CSSS00000576715|
|15|KpThiL_Prospective_15_CSSS00000381816|`CC1=CC(=NC(=N1)SCC(=O)C2=CC=C(C=C2)F)C`|enamine|CSSS00000381816|https://enaminestore.com/search?q=CSSS00000381816|
|16|KpThiL_Prospective_16_CSSS00046079922|`CC1=CC(=NC(=N1)SCC(=O)NC2=CC(=CC(=C2)Cl)Cl)C`|enamine|CSSS00046079922|https://enaminestore.com/search?q=CSSS00046079922|
|17|KpThiL_Prospective_17_CSSS00054899115|`CC1=CC=C(C(=C1)C)C(=O)CSC2=NC(=CC(=N2)C)C`|enamine|CSSS00054899115|https://enaminestore.com/search?q=CSSS00054899115|
|18|KpThiL_Prospective_18_CSSS00039324148|`COC(=O)C1=CC=C(C=C1)CSC2=NC(=CC(=N2)C)C`|enamine|CSSS00039324148|https://enaminestore.com/search?q=CSSS00039324148|
|19|KpThiL_Prospective_19_CSSS00121634631|`CC1=CC(=NC(=N1)SCC(=O)C2=CC=C(C(=C2)C)F)C`|enamine|CSSS00121634631|https://enaminestore.com/search?q=CSSS00121634631|
|20|KpThiL_Prospective_20_CSSS00121617246|`CC1=C(C(=C(O1)NC(=O)CSC2=NC(=CC(=N2)C)C)C#N)C`|enamine|CSSS00121617246|https://enaminestore.com/search?q=CSSS00121617246|
|21|KpThiL_Prospective_21_CSSS00104230168|`CC1=C(N=C(S1)NC(=O)COC2=CC=C(C(=C2)C)C)C`|enamine|CSSS00104230168|https://enaminestore.com/search?q=CSSS00104230168|
|22|KpThiL_Prospective_22_CSCS00046147327|`CC1=CC(=NC(=N1)SCC(=O)NC2=CC=C(C(=C2)Cl)F)C`|enamine|CSCS00046147327|https://enaminestore.com/search?q=CSCS00046147327|
|23|KpThiL_Prospective_23_CSSS00025732243|`CC1=CC(=NC(=N1)SCC2=CC=C(C=C2)Cl)O`|enamine|CSSS00025732243|https://enaminestore.com/search?q=CSSS00025732243|
|24|KpThiL_Prospective_24_CSSS00020869556|`CC1=C(C(=NN1)C)SC2=NC(=CC(=N2)O)C`|enamine|CSSS00020869556|https://enaminestore.com/search?q=CSSS00020869556|
|25|KpThiL_Prospective_25_CSSS00026233774|`CC1=CC=C(C=C1)OCCSC2=NC(=CC(=N2)N)N`|enamine|CSSS00026233774|https://enaminestore.com/search?q=CSSS00026233774|
|26|KpThiL_Prospective_26_CSCS03437702304|`CC(=O)C1=C(N=C(S1)COC2=CC(=CC(=C2)Cl)Cl)C`|enamine|CSCS03437702304|https://enaminestore.com/search?q=CSCS03437702304|
|27|KpThiL_Prospective_27_CSCS03437708218|`CC1=CC=C(C=C1)C(=O)/C=C/SC2=NC(=CC(=N2)C)C`|enamine|CSCS03437708218|https://enaminestore.com/search?q=CSCS03437708218|
|28|KpThiL_Prospective_28_CSSS00160856763|`CC1=C(N=C(S1)N/N=C\C2=CC=C(C=C2)Br)C`|enamine|CSSS00160856763|https://enaminestore.com/search?q=CSSS00160856763|
|29|KpThiL_Prospective_29_CSSS00016997477|`COC1=CC(=C(C=C1OC)CC2=CN=C(N=C2N)N)C`|enamine|CSSS00016997477|https://enaminestore.com/search?q=CSSS00016997477|
|30|KpThiL_Prospective_30_CSCS03437701657|`CC(=O)C1=C(N=C(S1)COC2=CC=CC(=C2)Cl)C`|enamine|CSCS03437701657|https://enaminestore.com/search?q=CSCS03437701657|
|31|KpThiL_Prospective_31_CSSS00025734986|`COC1=CC=C(C=C1)CC2=C(N=C(N=C2N)C)N`|enamine|CSSS00025734986|https://enaminestore.com/search?q=CSSS00025734986|
|32|KpThiL_Prospective_32_CSSS00000025095|`CC1=C(C(=O)N(N1)C2=CC=CC=C2)CCO`|enamine|CSSS00000025095|https://enaminestore.com/search?q=CSSS00000025095|
|33|KpThiL_Prospective_33_CSSS00000020378|`COC1=CC=C(C=C1OC)CC2=CN=C(N=C2N)N`|enamine|CSSS00000020378|https://enaminestore.com/search?q=CSSS00000020378|
|34|KpThiL_Prospective_34_CSSS00000013088|`CC1=CC=NC(=N1)SCC2=CC=C(C=C2)Cl`|enamine|CSSS00000013088|https://enaminestore.com/search?q=CSSS00000013088|
|35|KpThiL_Prospective_35_CSSS00121615722|`CSC1=NN=C(S1)NC(=O)CSC2=NC(=CC(=N2)N)N`|enamine|CSSS00121615722|https://enaminestore.com/search?q=CSSS00121615722|
|36|KpThiL_Prospective_36_CSSS00025735327|`CC1=NC(=C(C(=N1)N)CC2=CC=C(C=C2Cl)Cl)N`|enamine|CSSS00025735327|https://enaminestore.com/search?q=CSSS00025735327|
|37|KpThiL_Prospective_37_CSSS00000010244|`CC1=CC=C(C=C1C)NC2=NC=NC(=N2)N`|enamine|CSSS00000010244|https://enaminestore.com/search?q=CSSS00000010244|
|38|KpThiL_Prospective_38_CSSS00020621919|`COC(=O)C1=CC=C(C=C1)C2=CC=NC(=N2)N`|enamine|CSSS00020621919|https://enaminestore.com/search?q=CSSS00020621919|
|39|KpThiL_Prospective_39_CSSS00000002057|`CC1=CC=C(S1)C(=O)NC2=NC(=C(S2)C)C`|enamine|CSSS00000002057|https://enaminestore.com/search?q=CSSS00000002057|
|40|KpThiL_Prospective_40_CSSS00000248384|`CC(C)NC(=O)CSC1=NC(=CC(=N1)N)N`|enamine|CSSS00000248384|https://enaminestore.com/search?q=CSSS00000248384|
|41|KpThiL_Prospective_41_CSSS00010273369|`CN1C(=O)CN(C1=N)C2=NC(=CC(=N2)C)C`|enamine|CSSS00010273369|https://enaminestore.com/search?q=CSSS00010273369|
|42|KpThiL_Prospective_42_CSSS00053295793|`CC1=CC=C(O1)C(=O)NC2=NC(=C(S2)C)C`|enamine|CSSS00053295793|https://enaminestore.com/search?q=CSSS00053295793|
|43|KpThiL_Prospective_43_CSSS02267473687|`CC1=CC(=NC(=N1)N/N=C/C2=CC=C(O2)I)C`|enamine|CSSS02267473687|https://enaminestore.com/search?q=CSSS02267473687|
|44|KpThiL_Prospective_44_CSSS00042820452|`CC1=C(N=C(S1)NC(=O)C2=CC=C(S2)Cl)C`|enamine|CSSS00042820452|https://enaminestore.com/search?q=CSSS00042820452|
|45|KpThiL_Prospective_45_CSSS00000286996|`CC1=C(N=C(O1)SCC(=O)C2=CC=CC=C2)C`|enamine|CSSS00000286996|https://enaminestore.com/search?q=CSSS00000286996|
|46|KpThiL_Prospective_46_CSSS00011219495|`CN1CCC(CC1)CN2CCNCC2`|enamine|CSSS00011219495|https://enaminestore.com/search?q=CSSS00011219495|
|47|KpThiL_Prospective_47_CSSS00000174652|`CC1=NC(=CS1)CN2CCOCC2`|enamine|CSSS00000174652|https://enaminestore.com/search?q=CSSS00000174652|
|48|KpThiL_Prospective_48_CSSS00011579253|`CC(C)(C)OC(=O)N1CCC2(CNC(=O)C2)CC1`|enamine|CSSS00011579253|https://enaminestore.com/search?q=CSSS00011579253|
|49|KpThiL_Prospective_49_CSSS00000002669|`CC1=CC=CC(=C1)C(=O)NCC2=CC=CO2`|enamine|CSSS00000002669|https://enaminestore.com/search?q=CSSS00000002669|
|50|KpThiL_Prospective_50_CSSS00026363045|`CC1=CC=CC(=C1)C(=O)NCC2=CC=CS2`|enamine|CSSS00026363045|https://enaminestore.com/search?q=CSSS00026363045|

## Filters applied to the 50-compound set (Farmaco DB)

- Structural alerts / PAINS: **50/50 passed**; PAINS A/B/C counts all 0 (run_id=8).
- RDKit descriptors: **50/50 valid** (run_id=11).
- Note: `SA_Score` could not be computed in this environment (missing `rdkit.Contrib`).

## Docking / PocketXMol status and what is needed next

- Docking (DiffDock) and PocketXMol cannot be run yet because Farmaco requires persisted **Structure** rows, but DB currently has **0 structures** and no exposed import tool for local PDB files.
- To proceed on the experimental pocket, create/persist a `structure` row pointing to `KpThiL_refine_011.pdb` (target_id=1). Then:
  - Pocket center suggestion: TPS chain A centroid **(-22.689, -6.431, 10.576) Å**; radius 8–10 Å.
  - Run PocketXMol at that center; then run DiffDock (blind) and filter poses by proximity to that pocket / key residues (ASN53/HIS54/GLU263/ASP215 etc.).