# Research checkpoint and handoff

**23 December 2026 · Draft 3.** [Full manuscript](research/Physics_Manuscript.md) and [Word version](research/Physics_Manuscript.docx) now cover the five selected cases. The [checkpoint](research/33_weekly_tracker.md) reconciles the two candidate schedules. Run `python -B research/tools/document_check.py` to check the stored evidence, evaluation tests, added manuscript sections and planning scenarios. This cannot verify the video observations independently. Human calibration, version and budget decisions, and controlled trial results are open.

**23 December 2026 · Archive follow-up.** The owner requested a targeted review of the five previously selected Drive exports. See the [observations](research/39_archive_focus.md) and [sampling table](research/data/archive_focus.csv). Run `python -B research/tools/archive_focus.py` from the repository root. The [updated verification log](research/R07_build_log.md) includes the checks. Independent review remains open. Keep the practice answers hidden until both readers have recorded their own landmark and visibility judgments.

**21 December 2026 · Documentation update.** Per owner instruction, no video inspection or generation in this checkpoint. Run `python -B research/tools/document_check.py` from the repository root to verify public records. The [run log](research/R07_build_log.md) lists commands, tests, section counts and checksums. The [review](research/R12_peer_review_report.md) and [responses](research/R13_revision_matrix.md) are internal simulations. The [draft package](research/R14_submission_package.md) has not been submitted.

The archive review answers a feasibility question. All 62 exports lacked at least one requirement for the planned comparison. The experiment still needs traceable model requests, independent ratings and measurements. The [research index](research/README.md) links the source materials.

## Current outputs

- [Provider access and permissions](research/R04_licences.md) records the public evidence, unresolved account details and data handling decisions.
- [Pilot design and calibration](research/R05_pilot_report.md) covers the synthetic checks. The owner reported uploads. [Intake](research/R05_deviation_log.md) remains unresolved. Issuance and clip outcomes are unknown. The [precision scenarios](research/R05_power_or_precision.md) use planned counts only.
- [Reproduction record](research/R06_run_manifest.json) contains the execution time, input hashes, base revision, script identity and outputs. [Claim ledger and review](research/R07_claim_ledger.md) maps the current manuscript to its evidence.

## Reproduce from the repository root

Use Python 3.11. The first three commands use the standard library. The last requires PyAV 18.1.1 and Pillow 13.0.0, with private source files named ARCH-055.mp4 and corresponding comparison IDs.

```powershell
python -B -m unittest discover -s research/tools -p "test_*.py" -v
python research/tools/checkpoint.py
python -B research/tools/precision.py
python research/tools/compare_pours.py "PRIVATE_FOLDER"
```

The first two commands and precision calculation need no media. The comparison script requires private footage and is outside this checkpoint. The optional `checkpoint.py --record` flag regenerates the draft pilot order and archive run manifest. Preserve the historical order and run record.

## Next decision

The project lead needs the actual platform, backend version and permitted budget for each label, plus the applicable use terms. Confirm which two researchers can score clips independently. After those checks, record pilot requests in the attempts ledger using the pilot IDs, preserve each submitted prompt and record failures. Freeze thresholds and document any changes before issuing main requests. The main study and submission depend on these decisions.
