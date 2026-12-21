# Research checkpoint and handoff

The archive review answers a feasibility question. All 62 exports lacked at least one requirement for the planned comparison. The experiment still needs traceable model requests, independent ratings and measurements. The [research index](research/README.md) links the source materials.

## Current outputs

- [Provider access and permissions](research/R04_licences.md) records the public evidence, unresolved account details and data handling decisions.
- [Pilot design and calibration](research/R05_pilot_report.md) explains the synthetic checks and precision limits. The [24-slot pilot](research/data/pilot_order.json) uses the same prompt text as the proposed main study. No slots have been issued.
- [Reproduction record](research/R06_run_manifest.json) contains the execution time, input hashes, base revision, script identity and outputs. [Claim ledger and review](research/R07_claim_ledger.md) maps the current manuscript to its evidence.

## Reproduce from the repository root

Use Python 3.11. The first two commands use the standard library. The third requires PyAV 18.1.1 and Pillow 13.0.0, with private source files named ARCH-055.mp4 and corresponding comparison IDs.

```powershell
python -B -m unittest discover -s research/tools -p "test_*.py" -v
python research/tools/checkpoint.py
python research/tools/compare_pours.py "PRIVATE_FOLDER"
```

Use the checkpoint command with `--media "PRIVATE_FOLDER"` to recheck every locally available archive copy against Drive SHA-256. Without that argument, the hash list is empty. The optional `--record` flag regenerates the draft pilot order and current run manifest. Preserve any approved order before regeneration. The base revision records HEAD at execution. The input hashes identify the working files, including the new script.

## Next decision

The project lead needs the actual platform, backend version and permitted budget for each label, plus the applicable use terms. Confirm which two researchers can score clips independently. After those checks, record pilot requests in the attempts ledger using the pilot IDs, preserve each submitted prompt and record failures. Freeze thresholds and document any changes before issuing main requests. The main study and submission depend on these decisions.
