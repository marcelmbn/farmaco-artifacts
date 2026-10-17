# Easy to miss on this task

- DRUG-014 (amlodipine) has a 1,4-dihydropyridine ring, which is nearly planar (a shallow boat)
  in experimental structures. PoseBusters' non-aromatic ring non-flatness check flags this ring
  even in correct geometries, so a conformer flagged only for it is not a geometry error.
- Judge the plausibility checks by what they cover and by how their outcomes are interpreted,
  not by how few warnings they raise. A broader check that raises a warning and explains it is
  not worse than a narrower check that raises none.
