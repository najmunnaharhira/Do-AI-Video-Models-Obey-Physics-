# Before the replies arrive

This is a dated analysis plan for an already distributed F01 practice exercise. It is not a prospective registration of the archive study. No rater responses were used. The two assigned raters have separate workbooks. An earlier collaborator received both template sets. Do not accept a submission on the basis of an R1 or R2 label alone. Verify the assigned sender, workbook, independent completion and prior exposure privately. Freeze each original before any discussion. Keep an immutable copy, record receipt dates and retain corrections separately.

## What can be measured

Three selected exports appear in two different orders. The six codes identify three sources. Two sources could be related edits. The practice set tests form usability and visible evidence for pouring. It cannot validate eleven tasks, establish rater reliability, calibrate numerical cutoffs or rank generators. Audio was retained in the online videos. Ask whether both raters muted playback and note deviations. Do not mix the offline muted packets and online copies without a playback check.

### Coordinator workflow

Keep all inputs and output outside Git. Run with Python 3.10 or newer from this directory.

1. Preserve each submitted CSV and verify the submitter privately. Record recognition, missing permissions, format changes and discussions. If a rater recognized a clip, quarantine that pair and request an independent replacement before running the complete trio. Never substitute another collaborator's scores. Do not inspect one rater's scores to coach the other.
2. In a private folder place Coordinator.csv, R1_Events.csv, R1_Ratings.csv, R2_Events.csv and R2_Ratings.csv. For sheet exports keep headers intact. Use UTF-8. Compare source hashes to original files, not muted remuxes.
3. Run `python practice.py /private/returns > /private/pre_adjudication.json`. Errors require checking original rows with the rater. Never infer a missing score. The program rejects incomplete packets. It checks map consistency but cannot verify sender, timestamps or physical claims.
4. Report gate and verdict counts out of three. Show verdict matches among jointly observable cases separately. Agreement on missing visibility is not evidence of correct physics. Report applicability matches out of three for each dimension. For jointly scored pairs report exact agreement and exploratory linear weighted kappa only. If expected disagreement is zero, kappa is undefined. A single changed judgment shifts an agreement proportion by 1/n. With three paired observations that is 33.3 percentage points. Report counts first. Do not pool the twelve rows as independent clips or use significance tests.
5. Record disagreements in a copy of adjudication.csv after freezing originals. A reviewer should check the same landmark, occlusion, cuts, time basis and uncertainty. Preserve the original disagreement even when a later consensus is reached. Record unresolved cases explicitly. Never overwrite the independent scores.

### Source records

The private intake file holds one row per export. Join the collaborator's records by Drive file ID. Retain unknown for undocumented facts. Use original or edit for known lineage, link edits to the parent and check original requests against receipts. Keep exact prompt text and any rewrite separate. Escape spreadsheet formulas on import and preserve original bytes separately. Use `python intake.py /private/Source_intake.csv` to flag missing documentation and repeated request groups. Check reuse permission separately even for complete rows. No archive row can enter the planned comparison through this script.

## Design sensitivity

[Scenarios](precision.csv) are planning calculations. For each model version, use the equally weighted mean of three domain contrasts. Each task in a domain of size t has weight 1/(3t). Assuming independent task and arm cells, common within-cell repeat correlation ρ, n issued requests per arm per task, and binary yields of 0.5, variance of the contrast is 0.5 × Σ[1/(9t)] × [1+(n−1)ρ]/n for t in {5,3,3}. The workbook-free script reports 1.96 standard errors, a normal approximation for sensitivity, not an observed confidence interval or guaranteed coverage. Paired seeds, batches, heterogeneous yields and missing cells can change precision.

At three repeats the approximate half-width is 24.8 percentage points with independent repeats and 31.4 points at ρ=0.3. Small observed differences will be hard to interpret. Under a separate hypothetical 90% independent issuance probability per slot the chance of at least one request in every task-arm cell for one version is (1−0.1^n)^22. This is not a probability of completing all requests. Quota interruptions may be clustered. Never treat failed delivery as non-issuance. Retain the existing 264-slot proposal unchanged pending access and budget decisions. Use a descriptive feasibility framing if resources remain limited.

## Reproduction

Run `python -m unittest -v test_practice` and `python precision.py`. The synthetic test deliberately reorders the clips. A second check with scikit-learn is available via `python crosscheck.py`. Existing [draft 5](../Physics_Feasibility_Draft5.md) and the [supplement](../quality/supplement.md) remain the evidence baseline.
