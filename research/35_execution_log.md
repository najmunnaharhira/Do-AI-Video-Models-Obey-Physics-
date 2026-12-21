# Execution and validation log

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
