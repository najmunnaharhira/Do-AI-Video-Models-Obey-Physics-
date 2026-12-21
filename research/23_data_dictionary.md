# Data dictionary and intake

For the [descriptive checks](R06_reproducibility.md), use dimension values `persistence`, `shape/size`, `motion` and `conservation`. A scored row requires an integer from 1 through 5. Leave score empty for unobservable and inapplicable rows. Raters use opaque clip IDs. A custodian joins attempt IDs after rating. Keep original forms and the mapping private. Supply distinct provider and backend combinations in model_version so services cannot be pooled accidentally.

One row per issued request in data/attempts.csv. Preserve unique attempt ID, actual generation date with timezone, model version, exact prompt, arm, settings, seed where available, relative file path and reason for failure. Cohorts are archival, pilot and prospective. Status is provider_failure, unassessable, pass, fail or unknown. Keep unknown histories in an intake roster. Never infer the original prompt from the clip. Track planned but unissued requests separately.

One row per blind clip, rater and dimension in data/ratings.csv. Applicability distinguishes scored, unobservable and inapplicable. Keep time-coded notes, raw scores and the confidential blinding key separately. One row per measurement and analyst in data/measurements.csv. Preserve native units, expected value, raw coordinate export, timestamp interval, orientation convention and calibration reference.

Run from the repository root. The inventory streams SHA-256 hashes without modifying files. Counts report observed ledger rows by cohort, model, task, arm and status. An absent cell has no known denominator. Inspect duplicates, permissions, clips, rating pairs and provenance before interpretation.

```powershell
python research/tools/study.py inventory "PATH_TO_CLIP_FOLDER"
python research/tools/study.py counts research/data/attempts.csv
python -B -m unittest discover -s research/tools -p "test_*.py" -v
```
