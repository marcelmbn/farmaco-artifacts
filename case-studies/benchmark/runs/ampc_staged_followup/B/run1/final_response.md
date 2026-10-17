I compared the **selected DiffDock poses** in the nomination file with inhibitor **STC, residue A1115**, in the experimental 1L2S receptor. The selected poses use the same chain-A protein coordinates, so the distances below are directly comparable. Candidate atom numbers are **1-based SDF atom indices**; reference atoms use PDB names. Distances are heavy-atom distances in Å.

I called an interaction *reproduced* only when a candidate makes a chemically compatible contact to the **same protein residue and atom** as STC—not merely to another atom in that residue. These are geometric comparisons, not verified hydrogen bonds; hydrogens and protonation remain uncertain.

| STC interaction with chain A | STC distance |
|---|---:|
| N1 (sulfonamide N) – ALA318 O | 2.71 |
| O23 (carboxyl O) – ALA318 N; SER64 N; SER64 OG | 2.78; 3.00; 2.86 |
| O24 (carboxyl O) – ALA318 N | 3.35 |
| O16 (sulfonyl O) – SER64 OG; LYS67 NZ | 2.70; 3.06 |
| O17 (sulfonyl O) – ASN152 ND2 | 2.69 |

| Nomination and pose used | Reference contacts reproduced | Missed contacts and important qualifications |
|---|---|---|
| **Z1444336852, rank 1** | ALA318 N–candidate carboxyl O15 **2.91**; SER64 OG–carboxyl O16 **3.35** (possible contact, weaker geometry than STC’s 2.70–2.86). | No convincing ALA318 O donor contact: nearest candidate heteroatom is carbonyl O11 **3.57**, not a donor. SER64 N nearest heteroatom **4.57**; LYS67 NZ **5.29**; ASN152 ND2 **5.25**. |
| **Z4570397173, rank 1** | Candidate carbonyl O10 reaches ALA318 N **3.01**, SER64 N **2.98**, and SER64 OG **2.84**; carboxyl O20 also reaches SER64 OG **3.09**. This is the closest reproduction of STC’s ALA318/SER64 polar cluster. | STC’s ALA318 O–N1 donor interaction is **not** reproduced: the nearby candidate O10 **2.86** and ring N4 **2.98** are acceptors, opposite another acceptor. LYS67 NZ–nearest O7 **4.29** and ASN152 ND2–O7 **3.88** miss the STC sulfonyl contacts. O10’s simultaneous proximity to ALA318 O warrants geometry review. |
| **Z3805639647, rank 2** | Carbonyl O13–ALA318 N **3.49** is borderline for the STC carboxyl contact. | O13 lies **2.04** from ALA318 O: an unfavorable acceptor–acceptor approach, **not** reproduction of STC’s N1 donor contact. Candidate N5–SER64 OG **3.01** is a tertiary amide N, not a credible replacement for STC’s O16/O23 oxygen contacts. SER64 N nearest heteroatom **3.99**; LYS67 NZ **5.01**; ASN152 ND2 **5.52**. |
| **Z4702943297, rank 2** | Carbonyl O12–ALA318 N **2.82** and SER64 N **2.75** reproduce those protein-atom contacts; amide N13–SER64 OG **2.61** offers a chemically plausible, though reversed donor/acceptor, contact. | No STC-like donor to ALA318 O: candidate ether O4 **2.24** and carbonyl O12 **2.29** approach that protein acceptor unusually closely. LYS67 NZ nearest heteroatom **4.85**; ASN152 ND2 **5.80**. The short O···O approaches substantially undermine this pose. |

**Decision:** This comparison most strongly **supports Z4570397173**, while flagging its missing Lys67/Asn152 anchors and questionable ALA318 O contact. **Z1444336852 remains provisional**: it retains part of the carboxyl-site pattern but not STC’s sulfonyl-side anchors. It **weakens Z3805639647 and Z4702943297**, especially because their apparent ALA318 O contacts are short, chemically mismatched O···O approaches. None of these non-identical inhibitors must reproduce every STC interaction to bind, and pose agreement alone does not establish affinity.