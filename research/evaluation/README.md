# Physics evaluation framework · v1.0 pilot edition
 
[বাংলায় শুরু করো](START_BN.md) · [Task rules and scoring anchors](RUBRIC.md)

**Ready for blinded pilot scoring.** The study design remains unfrozen. These forms contain no participant judgments or AI results. Use the same scoring key for both prompt arms. The [rubric](RUBRIC.md) covers all 11 tasks and four ordinal dimensions.

## Start a rating round

1. The custodian preserves every issued request in the attempt ledger and records unissued plans separately. Check usage rights, file identity and version. Keep controls, pilot, prospective and archive rounds separate. Give each delivered clip a random opaque ID, e.g. K7XP4Q. Keep [key.csv](key.csv) private. Rename working copies with the opaque ID, remove identifying filenames from exports and flag visible branding. Never trim or retime the evidence.
2. From this folder, copy the key outside the repository. Enter one delivered clip per row. Run the commands below with Python 3.10+ in a private workspace. A fresh destination prevents overwriting existing ratings. The script randomizes each rater's order separately. It creates forms, without copying videos. Give each rater only their own two files, the corresponding masked clips and the rubric. Blank [A](A_ratings.csv) and [B](B_ratings.csv) sheets also support manual use.
3. Each rater watches the full clip once at native speed, then steps through the event using presentation timestamps. Record the task gate before classifying it. Keep independent raw exports and timestamps. Enter all four dimensions even if the task gate fails. Work independently through both arms in mechanics, fluids and optics. The current 12-slot plan covers only M01, F01 and O01. Add calibration examples for other tasks before freezing those rules.
4. Lock both originals before comparison. Run review and retain the JSON. Review every disagreement in eligibility, judgment, score or applicability and inspect residual differences. A third reviewer or documented joint review records the final reasoning in [adjudication.csv](adjudication.csv). Never overwrite original scores or average disputed judgments. Unresolved conflicts stay unknown.
5. After reconciliation the custodian joins attempt IDs privately. Export ordinal rows to the repository ratings schema. Copy measurements using [measurements.csv](measurements.csv), one row per metric and analyst, with tracker_id identifying the analyst. Link raw coordinates, orientation and calibration in the private notes. Never publish the key or unredacted working files.

~~~bash
python score.py prepare ../private/key.csv ../private/round1
python score.py review ../private/round1 > ../private/review.json
python -m unittest -v test_score
~~~

## Separate delivery from physical compliance

| Evidence | Ledger status | Usable output per issued request | Physics inference |
|---|---|---|---|
| Planned only | Outside ledger | Excluded | None |
| Issued, refused or failed | provider_failure | 0 | None |
| Delivered, prerequisite absent | unassessable | 0 | None |
| Measurable, satisfies frozen criterion | pass | 1 | Criterion met |
| Measurable, clear contradiction of criterion | fail | 0 | Specific observed violation |
| Unresolved or threshold pending | unknown | Bound both ways | Pending |

Keep operational failures separate by reason. A delivered unassessable clip still counts as delivered. Do not replace poor outputs. Report issued, delivered/issued, assessable/delivered, pass/assessable and pass/issued with counts. For unresolved issued outcomes give lower and upper usable yields P/N and (P+U)/N. Unknown historical denominators stay unknown. Zero denominators are undefined. A toy frozen cell with 2 pass, 1 fail, 1 unassessable and 1 failed request gives 2/5 usable and 2/3 compliant among assessable clips.

## Calibration and freeze

Use [freeze.csv](freeze.csv) as a decision register. Before main collection, record each task's minimum visible interval, numerical tolerance where relevant, uncertainty rule, angle gate for O03, smallest meaningful discrepancy, pilot IDs, repeated tracking disagreements and negative-control performance. Record software versions, exact prompt hashes, rights, assignment procedure and owner approval in the decision log. The proposed first-event and ambiguous-case conventions in the rubric require pilot review.

For each numeric task compare paired absolute differences and repeated measurements in its native residual units. Show individual values and ranges when pilot n is small. Challenge the proposed tolerance with compliant and deliberately altered controls. If measurement uncertainty obscures the intended violation, refine acquisition or keep it qualitative. Freeze before inspecting main outcomes. Use residual ≤ frozen tolerance for pass and > tolerance for fail when the measurement is resolved. Document borderline handling before use. The pilot tool intentionally returns residuals only. Do not compute pooled pass rates before freeze.

Control IDs are calibration aids. C01–03 test falling trajectories, C04–07 cover mechanics, C08–10 fluids and C11–13 optics. Recompute the task metric from appropriate tracks. C05 starts at 15° and cannot validate the ≤10° M03 eligibility gate. C08 uses a metered outlet, C09 scripts the disturbance and C10 models buoyancy. C11–13 include deliberately incorrect optics controls. Automated agreement cannot replace human reliability.

## Reporting

Report paired exact agreement, raw score counts and linearly weighted Cohen’s κ per dimension before adjudication. Show excluded pairs and applicability mismatches. Undefined κ stays null. Compare rater measurements in the same units only. With enough independent clips, bootstrap whole clips within design cells. Cross-tabulate judgments against final task classification on jointly measurable clips and present the first discordant ID per task. Frames are repeated measurements.

After freeze report per model version × task × arm, with Wilson 95% intervals and independence caveats. Compute detailed minus plain within task. Weight tasks equally within each domain and the three domains equally within model. Missing issued cells block the overall contrast. Show sensitivity to tolerance, model transitions, unknowns and denominator choice. Keep pilot and archive outside confirmatory results.

Repository sources in research/ include 21_data_or_stimulus_spec.md, 23_data_dictionary.md, 25_protocol.md, 26_analysis_plan.md and validation/Control_validation.md. The study protocol governs any conflict.
