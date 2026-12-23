# Q03 · Dataset quality and diversity

23 December 2026 · Design and reference-media audit, revision Q03v1. No generation was performed. This package implements the [Q02 handoff](../Q02/README.md). The primary study remains prospective.

## What changed

Start with [variations](variations.csv) for the eleven visibility checks, reference limitations and violation probes. Join on task to [paired prompts](prompts.csv). Each family is a particular scene, with two arms and a fixed revision. Retain both arms, repeats, rerenders and derived files together. Use the task as the broader grouping for related scenes.

| Domain | Tasks | Calibration scenes | Primary scenes | Appearance / material | Environment | Unique texts |
|---|---:|---:|---:|---:|---:|---:|
| Mechanics M | 5 | 5 | 5 | 5 | 5 | 40 |
| Fluids F | 3 | 3 | 3 | 3 | 3 | 24 |
| Optics O | 3 | 3 | 3 | 3 | 3 | 24 |
| Total | 11 | 11 | 11 | 11 | 11 | 88 |

The primary pair uses the existing text verbatim. Calibration substitutes a different apparatus description. Each robustness scene adds one appearance or setting instruction to the primary scene. Every detailed prompt appends the original task's law sentence to its own plain counterpart. Log actual appearance and setting separately from requested values. For example, a wooden ball may change inertia and a glass wall may add refraction. Check the applicable physical assumptions before scoring. Treat changes as descriptive stress tests. A controlled camera helps measurement but leaves moving cameras and viewpoint diversity untested.

## Pilot recommendation · 23 December 2026

Under [D009](../00_decision_log.md), schedule selection remains open pending the owner’s decision. Reported uploads remain unresolved in [R05](../R05_deviation_log.md). Reconcile them before any new requests. For new Q03 work we recommend [optional slots](optional_slots.csv) S01–S06 once per accessible version. If adopted, this replaces both the legacy 24-slot route and the 12-slot pilot for future Q03 calibration. Do not sum them. The historical 12 planned prompts overlap primary text in 12/12 slots. Preserve issued history, flag exposure by task and version, disclose prior tuning and report sensitivity excluding exposed tasks. Never relabel old pilot outputs as primary. If the same apparatus or footage reappears across splits, quarantine that family for review. Shared tasks and law sentences preclude unseen-task claims. Keep all robustness scenes evaluation-only.

1. Check availability and live free quota. Use the existing six-second, 16:9, 720p pilot target where available. Record effective settings and version. If unsupported, document a separate stratum or defer the pair.
2. Read each slot's exact text from prompts.csv using prompt_id. The first three pairs cover M01, F01 and O01. Use seed 303 for schedule construction only. Preserve the saved order within version. Keep settings identical within pairs. Store submitted and rewritten prompts separately.
3. With budget, S07–S22 add the remaining eight calibration pairs. Freeze thresholds and rubric before held-out work. A mini pilot alone checks feasibility only. S23–S66 are optional held-out stress tests after freeze. No optional row belongs in the primary ledger.
4. For primary work use only [original PLAN IDs](../data/proposed_order.json). Map task and arm to the primary rows and verify SHA-256. Each provider label has 11 × 2 × 3 = 66 planned requests. Four labels give 264. Lock the actual version before use. Two versions of Flow cannot stand in for two different providers. Keep any version change separate.

### Zero-spend planning

For daily free allowance B and live per-clip cost c, schedule at most floor(B/(2c)) complete pairs per day for c positive. Stop when a pair cannot fit. Never purchase credits or retry until a desirable output appears. The examples assume 50 renewed credits daily, one version at a time and fixed prices. They are scenarios, not quotes.

| Stage per version | Clips | Credits / days at 10 | Credits / days at 18 |
|---|---:|---:|---:|
| Mini | 6 | 60 / 2 | 108 / 3 |
| Extension only | 16 | 160 / 4 | 288 / 8 |
| Primary | 66 | 660 / 17 | 1188 / 33 |
| Stress | 44 | 440 / 11 | 792 / 22 |

For two candidates sharing a wallet, six mini clips each at 10 and 18 would cost 168 credits over five separate version-days. If free access ends, report incomplete coverage.

## Quality gates

- Maintain a private copy of the [attempt schema](../data/attempts.csv) and a [companion log](review_template.csv) keyed by attempt_id. Namespace optional slots by version. Keep API IDs, full timestamps, seed availability, settings, costs, source rights and original bytes private. Record every issued request including provider failures. Leave unissued slots planned. Keep retries linked and exclude them from the planned contrast.
- Inspect decodability, duration, resolution, frame timing, frozen frames, cuts, cropping, overlays and visibility. Use timestamps for variable frame rates. Never infer physical seconds or scale from appearance alone. Record requested versus realized scene, missing markers, camera movement and any mismatch. Missing evidence goes to unassessable or unknown per protocol. Reserve fail for an observable violation. Avoid filtering failures based on visual appeal.
- Run media.py on pooled originals with unique anonymous filenames. Compare hashes across all splits and archive files when available. Review flags side by side against request IDs and source lineage. Keep distinct issued attempts even when outputs match. Count an export copy once and link derivatives. Quarantine unresolved overlaps before freezing. Strip labels and randomize presentation to two independent raters. Save pre-adjudication scores and frame evidence. Remove private metadata and confirm sharing rights before release.
- Report planned, issued, returned, assessable and pass counts by version, task, arm and factor plus reasons for attrition. Show pass/issued and pass/assessable separately with denominators. Flag missing pairs. Follow Q02 for unknowns and sensitivity analyses. Average tasks equally within domain and domains equally overall. Mark missing cells explicitly. Never pool calibration, stress, controls or the 62 archival exports into primary inference. One stress pair per factor cannot establish repeatability.

## Recorded checks

The repository snapshot contained zero attempt rows and 62 distinct archive IDs. No archive media were re-screened. All 264 plan keys and hashes matched. All 88 normalized prompt texts were distinct. The 66 optional slots reference each non-primary text exactly once.

[Control inventory](controls.csv) covers 16 local MP4 files. All decoded to their reported frame counts with positive nominal FPS and distinct SHA-256 values. Duration is frames divided by nominal FPS. Similarity uses mean absolute grayscale difference ≤2 on a 0–255 scale over 16 uniformly indexed 32×32 frames. Seven files triggered review across five pairs. The three free-fall controls form three comparisons. C11 and C13 each match their altered partner. C12 reversed was missed by this heuristic, so retain manual family links even without flags. Small moving objects can be obscured by shared backgrounds. This screen cannot certify physical correctness or detect every edited copy.

C01 versus C02/C03 and C11–C13 versus their altered files provide candidate positive/negative checks. Other violation probes are proposed only. C04, C05 and C08 differ from the target setup. Use these for practice only. For a visibility check, mask a required region on a private practice copy and verify that raters withhold judgment. Never mix masked copies with independent trials.

## Reproduce

From research/Q03 run the following with Python 3 and assertions enabled. The build reads sibling repository files. Run media checks separately with original controls available. The output path is overwritten.

```sh
python build.py
python -m pip install opencv-python-headless numpy
python media.py /tmp/recheck.csv /path/to/controls/*.mp4
```

The recorded scan used OpenCV 5.1.0 and NumPy 2.3.5. Compare by filename and hash before comparing codec-dependent metadata. Freeze any new wording under a new revision and retain the old manifest.
