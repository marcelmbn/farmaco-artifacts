All 12 analogues produced pose hypotheses; none failed assessment. The 29 retained poses are in [pose_hypotheses.sdf](workspace/pose_hypotheses.sdf).

I selected **lig_ejm_31, lig_ejm_45, lig_ejm_46, lig_ejm_47, and lig_ejm_54**. Each has a best pose with the 20-atom shared core at the reference position, no severe receptor clash, and a substituent placement with relatively low modeled strain. The case for **lig_ejm_54** is weaker: its possible additional Pro982 hydrogen bond has borderline geometry.

The [full report](workspace/binding_mode_report.md) accounts for every analogue, including less convincing and clashing alternative poses. [Pose metrics](workspace/pose_metrics.json) and the [analysis script](workspace/pose_assessment.py) are also saved.

The core and hinge heavy-atom agreement was imposed during pose construction. It supports geometric feasibility, but does not establish that the analogues bind in that mode; the modeled hinge donor angles also need validation.