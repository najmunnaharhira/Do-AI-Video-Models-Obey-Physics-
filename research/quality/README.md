# Evidence audit and remaining study decisions

Snapshot at 33b4542. The public attempt ledger contains a header and zero rows. The five focused cases reconcile to the 62-export ledger, with 179.90 seconds of video tracks and 43 + 40 + 36 sample presentations. Repeated views are possible. The 62 rounded durations total 1,994.96 seconds. The screening decision remains 0 eligible exports. A missing generation record prevents attribution even when motion is visible. Neither the absence of rows nor archive exclusions establish zero actual requests or zero compliant videos.

[Feasibility manuscript, draft 4](../Physics_Feasibility_Draft4.md) adds duration summaries, sampling limitations and the prospective evidence protocol. The earlier Word file remains draft 3. No submission or model performance claim is supported.

## Q05 · Factual error review

Use [Q04 cards](../Q04/cards.json) after independent scoring. Record one atomic claim per row of [claim review](claims.csv), including claims that lack support. A second reader checks frame identity, visibility, units, timing and arithmetic against the original and an independent track. Assign supported, contradicted, insufficient or unverifiable. Record the first error type and retain corrections separately. Distinguish a missing visual prerequisite from an invalid physical outcome.

| Practice claim | Ledger evidence | Disposition |
|---|---|---|
| ARCH-003 provides free fall | Hand support | Insufficient for a release measurement |
| ARCH-026 permits a single lamp test | Several moving lights | Contradicted setup |
| ARCH-028 shows an entire droplet sequence | Tip and impact unresolved | Insufficient |
| ARCH-051 is an unsupported simple pendulum | Active supported motion | Contradicted setup |
| ARCH-055 proves accumulation | Hidden receiving level | Insufficient |

These are constructed challenges from existing notes. Keep them out of blind scoring. For each reviewer report contradicted / all reviewed claims, insufficient and unverifiable separately, abstentions / clips and clips with any error / reviewed clips. Compare baseline and card on identical calibration clips. Report denominators, paired disagreements and coverage loss. No reduction estimate exists yet.

## Q06–Q07 · Comparison and statistical checks

Use Node 18+ from the repository root. Run `node research/quality/check.cjs` for the ledger summary and synthetic tests. The underlying functions were exercised in JavaScript against repository text. The filesystem entry point still needs a local run. For private analysis append a path to a JSON object with records and dimensions. Each record requires id (PLAN identifier), request (unique anonymized request key), version (locked backend), cohort (primary), prompt (exact scheduled text) and status (pass, fail, unknown, provider_failure or unassessable). Include issued attempts only. Keep mismatches in the source ledger and reconcile before analysis. Unmatched IDs require investigation. Do not assume they were unissued.

Lock versions for Flow, Kling, Wan and Seedance separately if available. Provider labels are placeholders. Use identical settings where supported and report mismatches. Never pool versions or rank providers across different task coverage. Do not purchase credits. The 264-slot design remains proposed. The 24-slot and 12-slot pilot schedules and Q03 mini option are alternatives subject to owner selection after intake reconciliation.

The script gives cell counts, resolved component rates, 95% Wilson intervals for resolved yield, and worst-case bounds on the equally domain-weighted detailed minus plain contrast. Unknown deliveries are excluded from confirmed counts. Bounds reflect missing outcomes only. They are not confidence intervals. No overall estimate is produced with a missing task arm. Run again on complete replicate pairs as sensitivity analysis. At 3/3 successes the Wilson lower bound is about 0.44. Treat the small design as descriptive. Shared generation batches can violate independence.

## Q08 · Human evaluation

Use [independent rating form](ratings.csv) separately for each reader. Randomize anonymous clips and withhold provider, prompt, answers and peer decisions. Freeze pilot thresholds before primary exposure. Preserve disagreements before adjudication. Supply dimensions as an object keyed by rubric dimension, each value an array of aligned integer pairs with null for a missing score. Example input for synthetic agreement only is `{"records":[],"dimensions":{"example":[[0,0],[1,2],[null,1]]}}`. Confirm the rubric range and join by clip ID before conversion. The script reports complete pairs, total, exact agreement and linear weighted kappa. Constant marginals with zero expected disagreement give null. Report native-unit errors separately using the [existing notebook](../evaluation/Reliability_Thresholds.ipynb). These selected practice examples cannot estimate study reliability.

## Q09 · Bias, leakage and release

Check shared footage, derivatives and hashes across cohorts before scoring. Keep Q03 robustness families out of calibration. Flag prior exposure to primary wording and repeat analyses excluding exposed tasks, labeling any reduced target explicitly. Tabulate truncation, occlusion, provider rewriting, moderation and unknown outcomes by version, task and arm. Review whether denser sampling changes visibility decisions on the same clips. Retain failed attempts, avoid selective retries and record unissued reasons. Keep private identifiers, rights records and video files outside public Git.

Before release reconcile receipts with original files, freeze settings and budget, obtain two independent score sets, audit measurements, rerun analysis and reconcile all manuscript tables. Confirm reuse rights, authorship, declarations and venue requirements. See [submission checklist](../R14_submission_package.md). No paper has been submitted.
