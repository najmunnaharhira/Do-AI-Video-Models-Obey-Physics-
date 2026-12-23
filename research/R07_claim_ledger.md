# Manuscript evidence and internal review

R07–R12 · preliminary review of the archive manuscript. This is an internal audit. Independent review and submission are pending.

| Claim | Basis | Permitted interpretation |
|---|---|---|
| C011 · 62 files, ten folders, 1,994.972 s | [Run manifest](R06_run_manifest.json), archive counts and sum of playback durations in data/archive_screening.json | Archive coverage only. Total runtime counts repeated scenes. |
| C012 · zero eligible | Count of primary_eligible values in the same run. [Screening decisions](R04_screening.md) | Eligibility for this particular controlled comparison. The count cannot estimate physical failure rates. |
| C013 · repeated pour | ARCH-053–057, [time windows](36_results_and_validation.md) and tools/compare_pours.py | Visual similarity across five exports. Four available files reproduced the reported differences against 055, including its zero self-comparison. Editing history remains unknown. |
| C014 · thin measurement coverage | ARCH-028 wet surface, ARCH-026 vehicle occlusion, ARCH-055 opaque cup | Post hoc training examples. Limit statements to visible events. |
| C015 · synthetic checks | [Control table](R05_pilot_report.md) and tools/checkpoint.py | Arithmetic verification. No claim of human reliability or generator performance. |
| C016 · teaching, observability and prompt precedents | P010 publisher summary, P006 Fig. 1, P004 §4.2 in the [literature audit](R10_literature_audit.md) | Grounds related work only. The introductory and discussion examples are proposed uses. |
| C017 · eleven proposed scenes and two prompts each | [Task bank](21_data_or_stimulus_spec.md), [verification](R07_build_log.md) | Design counts alone. The abstract uses C011–C013, with approximately 33 minutes calculated as 1,994.972 / 60 rounded to whole minutes in Results. |
| C018 · five post-screening cases | [Time-coded observations](39_archive_focus.md), [sampling log](data/archive_focus.csv) and [checks](R07_build_log.md) | Visibility and support conditions only. Single AI-assisted reading. ARCH-055 is the only member of the earlier coffee cluster in this subset. |

## Review issues

**Draft 3 crosswalk.** The [full manuscript](Physics_Manuscript.md) uses C011–C012 in the abstract and §4.1, C013 and C018 in §5, and C018 in the discussion. The 179.90 s total rounds the video-track sum of 179.897666 s. The 119 presentations sum 43, 40 and 36, including repeat views. The proposed classroom use is an inference with no learning outcome. The [reference audit](Reference_audit.md) covers the full manuscript's background. Its synthetic control results have a separate [validation record](validation/Control_validation.md).

- REV-01, critical for the main question. Original prompts and failed requests are missing. Use prospective records to establish both arms and their denominators.
- REV-02, major. Frame subsampling can miss brief events. The manuscript now reports the two screening modes and the number of files covered by each. Obtain independent verification before finalizing eligibility claims.
- REV-03, major. Multiple edited exports can share footage. The manuscript identifies the five-file cluster. Avoid treating it as five independent trials.
- REV-04, pending author decision. Confirm author roles, venue, permissions, declarations and data availability. Final peer responses, cover letter and submission depend on an actual target and completed results.

The archive paper can be circulated internally as a feasibility draft. The controlled research question remains open.
