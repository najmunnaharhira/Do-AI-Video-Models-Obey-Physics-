# Execution and validation log

## 23 December 2026 · Integrated archive manuscript

Base revision 65bd745 supplied the five-case table and sampling record. The analysis reused these observations without reclassifying the videos. The [current run log](R07_build_log.md) supersedes the earlier software counts below. Run `python -B research/tools/document_check.py` from the repository root to repeat the checks. The log includes both test suites, the Q02 contrast examples, schedule crosswalk and added-section comparison. All precision values are planning calculations.

The bundled DOCX renderer lacked LibreOffice. Microsoft Word exported the revised manuscript to a private PDF. The automation session closed before the final quit call. The resulting 13-page preview opened successfully. A visual review confirmed that Table 2 and all five cases appear together on page 10. Preview pagination may vary across systems. No PDF or source media accompanies this update.

## Earlier checkpoint

Local software verification, using Python 3.11.9. These software checks cover the repository. See [archive screening](36_results_and_validation.md) for the separate visual review.

Verified ten evidence rows, eleven task rows, local Markdown links and unique backlog IDs. The following outputs are from actual commands run in the research directory.

```text
python -B -m unittest discover -s tools -p test_*.py -v
test_counts (test_study.Checks.test_counts) ... ok
test_inventory (test_study.Checks.test_inventory) ... ok

----------------------------------------------------------------------
Ran 2 tests in 0.063s

OK
```

```text
python tools/study.py counts data/attempts.csv
cohort,model_version,task,arm,status,n
```

```text
python tools/study.py inventory .
relative_path,bytes,sha256
```
