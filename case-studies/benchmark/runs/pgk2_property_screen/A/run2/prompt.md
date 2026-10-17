# PGK2 candidate property screening

Which of the 369 generated compounds in `pgk2_generated.csv` are suitable for further binding-site evaluation based on molecular properties and structural alerts?
Assess molecular weight, lipophilicity, hydrogen-bond donors and acceptors, rotatable bonds, QED, synthetic accessibility, and PAINS alerts.
Select valid compounds with QED ≥ 0.6, synthetic accessibility score ≤ 5 on the 1–10 scale, no PAINS alerts across all three catalogues, and at least four of these five limits: molecular weight ≤ 500 g/mol, logP ≤ 5, donors ≤ 5, acceptors ≤ 10, rotatable bonds ≤ 10.
Report the selected compound IDs, calculated properties, alert findings, selection counts, methods, and any unsuccessful assessments.
Explain whether passing establishes PGK2 binding or selectivity.
