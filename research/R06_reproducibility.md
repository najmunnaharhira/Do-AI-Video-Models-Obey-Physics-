# Reproducing the documentation checkpoint

The [historical manifest](R06_run_manifest.json) belongs to the earlier archive run. The [current check](R07_build_log.md) uses repository records and constructed tests only. No media, external package, paid service or network access is needed. Use CPython 3.11.9 from the repository root.

```powershell
python -B research/tools/document_check.py
```

The default prints Markdown to the console. Add `--record` only when preparing a new documentation checkpoint. It replaces the draft build log after successful checks. The timestamp and revision will change. Compare counts and normalized hashes. The script validates relative links and checks the pilot order against the seed. It never runs the order generator in write mode. The historical archive script's separate `--record` mode can replace the schedule.

## Descriptive tools for later use

```powershell
python -B research/tools/outcomes.py yields research/data/attempts.csv
python -B research/tools/outcomes.py ratings research/data/ratings.csv
```

The published templates have headers only. For a real run substitute a private, reconciled ledger. Keep pilot and main separate. Check request provenance, provider/backend mapping, task criteria, model changes, planned gaps and permissions first. Do not set pass or fail before calibration. For ratings supply a single cohort and the same two independent raters throughout. Join the attempt ID privately after blind scoring. Use the four exact dimension names in the [dictionary](23_data_dictionary.md).

The yield summary groups issued rows by cohort, model version, task and arm. Unknown outcomes widen bounds and suppress the Wilson interval. The remaining intervals assume independent requests. No archive rows enter these estimates. The rating summary reports exact agreement and linearly weighted kappa on jointly scored clips, excluding unobservable and inapplicable entries. A zero expected disagreement gives an undefined kappa. Missing entire clips or dimensions require a separate roster check. These commands do not implement a confirmatory analysis or verify original files.

## Roles and dependencies

The [task backlog](R03_tasks.json) and [roadmap](30_project_roadmap.md) describe provisional assignments. The project lead controls permissions, budget and freeze. The generation custodian keeps private originals and the blinding key. Two analysts independently record ratings and tracks before adjudication. Disclose any overlap between generation and scoring roles. The supervisor resolves unresolved methodological disputes and records changes. No named role is presumed accepted. The critical path runs from documented access to control calibration, freeze, collection, double scoring and independent verification.
