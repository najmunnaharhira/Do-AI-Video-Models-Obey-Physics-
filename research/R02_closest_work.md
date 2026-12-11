# Novelty decision and feasibility

Version 0.2 · P04–P06 / F01–F04 / V01–V03 / R02 · author chose the original multi-phenomenon comparison. Recommendation is an explicit replication across three domains. See the [review](06_thematic_review.md) and [source-level evidence](04_evidence_matrix_batch_1.md).

| Candidate claim | Closest counterevidence | Decision |
|---|---|---|
| First broad physics benchmark | P002 tests 27 laws. P006 tests 40 controlled tasks. | Reject priority claim. |
| First trajectory measurement or first plain/detailed comparison | P004 §4.2 manipulates hints. P005 compares detailed free-fall prompts. P007–P009 measure physical relations. | Reject both claims. |
| First physics-classroom example | P010 compares real and generated motion. | Reject priority claim. |
| A transparent replication measuring usable outputs per request across the same text-only conditions | P006 and P008 already study observability. P005 overlaps on mechanics. The particular prompt bank, generator versions and manual scoring process can still be independently evaluated. | Retain as a bounded replication. No global novelty claim. |

**Unranked questions.** G001/RQ1 asks how the plain and law-cued requests differ in yield of assessable, law-consistent output for these fixed scenes. G002/RQ2 asks how numerical errors vary within each measurable phenomenon. G003/RQ3 asks when visual ratings and measured outcomes disagree. These are reviewer-derived questions. An explicit author future-work example is P007 §5.6, which plans comparisons with other evaluators and real recordings. P010 p. 4 suggests extensions with video conditioning.

| Technique | Fit to the selected questions | Resource and validity trade-off |
|---|---|---|
| T001 Independent manual scoring and Tracker on applicable clips | All three questions; preserves reasons for failure | Main plan. Labor scales with attempted clips and two ratings per generated clip. Validate instrument and blinding first. |
| T002 Automated judge only | Broad categorical coverage | Does not produce calibrated errors. Requires domain validation and may incur per-clip charges. |
| T003 Simulator-grounded trajectory evaluation | Strong reference for constrained mechanics | Scene construction and tracking validation are substantial. Incomplete coverage of optics and fluids in this project. |
| T004 Single free-fall replication | Smallest annotation burden | Rejected as the main study by the author. Useful as one pilot case. |

Scientific fit favors T001 for this scope. Actual cost rankings, weighted feasibility scores and power depend on model access, credits, timing and measured annotation effort. No numeric scores assigned without those inputs. The original 12-week schedule is conditional.

**Traceability.** P004/P005 → G001 → RQ1 → per-attempt success and stage counts → arm differences within model and task → claim limited to sampled versions and wordings. P006–P009 → G002 → RQ2 → task-specific numerical residuals → conditional distributions → measurable clips only. P001/P008/P010 → G003 → RQ3 → two blinded ratings and a measurement on the same clip → cross-tabulation → observational agreement only.
