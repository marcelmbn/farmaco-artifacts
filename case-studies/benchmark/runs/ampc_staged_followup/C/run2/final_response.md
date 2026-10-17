I compared all five initial nominations with crystallographic inhibitor **STC A1115** in the same AmpC chain A coordinate frame. The three compounds retained under logP ≤3 are Z6615025955, Z6615166603, and Z4244504003.

I counted an interaction as reproduced when a chemically compatible ligand atom lay within **3.5 Å of the same protein atom** and within **2.0 Å of the corresponding STC atom**. This distinguishes a matching contact from general proximity to a residue. Distances below are ligand–protein heavy-atom distances; the comparisons describe geometry, not confirmed hydrogen bonds.

STC’s seven comparison sites are: N1–Ala318 O **2.71 Å**; O16–Ser64 OG **2.70 Å** and Lys67 NZ **3.06 Å**; O17–Asn152 ND2 **2.69 Å**; and O23–Ser64 N **3.00 Å**, Ser64 OG **2.86 Å**, and Ala318 N **2.78 Å**. O16 and O23 occupy distinct positions near Ser64 OG. Ligand atom labels below are the atom serials in each docked PDBQT pose.

| Nomination; pose used | STC contacts reproduced | STC contacts missed |
|---|---|---|
| **Z3497726239; pose 1** | N15–Asn152 ND2 **2.91 Å** | Ala318 O: N2 **4.25**; Ser64 OG/O16 site: O12 **3.81**; Lys67 NZ: N15 **5.59**; Ser64 N: O12 **5.64**; Ser64 OG/O23 site: O12 **3.81**; Ala318 N: O13 **4.30**. The Ser64 oxygen is also displaced from both STC oxygen sites. |
| **Z6615025955; pose 1** | O14–Ser64 OG/O16 site **3.04** and Lys67 NZ **3.00**; O16–Ser64 N **3.31** and Ser64 OG/O23 site **3.23** | Ala318 O: N2 **5.24**; Asn152 ND2: O14 **3.58**; Ala318 N: O24 **4.03** |
| **Z6615166603; pose 1** | N24–Asn152 ND2 **3.04** | Ala318 O: N13 **4.59**; Ser64 OG/O16 site: O8 **3.78**; Lys67 NZ: O8 **6.25**; Ser64 N: N4 **5.75**; Ser64 OG/O23 site: O8 **3.78**; Ala318 N: N4 **3.98** |
| **Z4244504003; pose 2** | O15–Ser64 OG/O16 site **2.88**; O14–Ser64 OG/O23 site **3.03** and Ala318 N **3.23** | Ala318 O: N1 **4.03**; Lys67 NZ: O15 **4.20**; Asn152 ND2: O15 **5.14**. O15–Ser64 N is **3.05 Å**, but misses the spatial match to STC O23 by **0.03 Å**. Its better-scored **pose 1 reproduces none** of the seven sites. |
| **Z2504085782; pose 1** | O14–Asn152 ND2 **3.10** | Ala318 O: N5 **6.60**; Ser64 OG/O16 site: O14 **3.78**; Lys67 NZ: O14 **3.72**; Ser64 N: O14 **4.72**; Ser64 OG/O23 site: O14 **3.78**; Ala318 N: O20 **4.29**. Lower-scored **pose 3** instead reproduces Ser64 N (**3.05**), Ser64 OG/O23 site (**2.73**), and Ala318 N (**3.05**), but misses the Asn152 spatial match. |

**Z6615025955 gains the strongest support:** its best-scored pose reproduces four sites, including the paired Ser64/Lys67 contacts. **Z4244504003 retains conditional support**, because three sites appear only in pose 2. **Z2504085782 remains a reserve**; its contact pattern changes across poses. **Z3497726239 and Z6615166603 are weakened**: each best-scored pose reproduces only Asn152 despite broader residue-level contacts. Z3497726239 also remains outside the strict logP ≤3 shortlist.

The [full comparison](workspace/outputs/REFERENCE_MODE_COMPARISON.md) and [all three poses’ atom-level measurements](workspace/outputs/reference_contact_comparison.csv) are saved in the workspace.