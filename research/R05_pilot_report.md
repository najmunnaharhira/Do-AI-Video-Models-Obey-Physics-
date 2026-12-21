# Pilot design and numerical verification

R05 · draft · [run record](R06_run_manifest.json). The executed checks exercise formulas with constructed inputs. The video pilot, independent ratings and protocol freeze remain open.

| Task | Reference input | Deliberate change | Observed error, reference → altered |
|---|---|---|---|
| M01 | Squared-time displacement | Constant speed | 0 → 0.25 of travel |
| M02 | Constant horizontal velocity | Quadratic horizontal progress | 0 → 0.25 of travel |
| M03 | Two periods for a 1 m pendulum at 9.81 m/s² | Increase elapsed time by 10% | 0 → 0.10 fractional |
| M05 | 20 px travel, 10 px radius, 2 radians | Increase travel to 24 px | 0 → 0.20 fractional |
| O01 | Two angles of 35° | Set reflected angle to 45° | 0° → 10° |

## Pilot procedure

The [draft order](data/pilot_order.json) randomizes twelve provider–task blocks, with both prompt arms in each. M01 tests release timing, F01 tests liquid visibility, and O01 tests planar geometry. These are the three examples proposed in the archive report. Keep the 24 requests outside the 264 main slots. Require a model identifier, actual prompt, generation time, settings, output count and cost record per issued slot. Preserve refused and unassessable outcomes.

1. Independently track known correct and altered reference footage. Record axes, calibration plane, original timestamps, release frame, ray landmarks and disagreement between analysts. Check that the measured control errors distinguish known changes from tracking uncertainty. A valid calculation alone cannot detect an incorrectly marked release or a drifting ruler.
2. Both raters independently score blinded pilot clips using the [protocol](25_protocol.md). Preserve their original judgments. Check that reasons for unobservable events are reproducible. Resolve ambiguities in the rubric and repeat affected calibration before freezing.
3. Require an unambiguous scoring rule and validation evidence for each main task. The three-task pilot leaves eight tasks needing task-specific controls or additional pilot coverage. Document any expansion and cost before collection. Keep tasks with unresolved thresholds descriptive until validated.
4. Record approval, versions, numeric tolerances, blinding method, stopping rule and immutable schedule identifier before the main phase. Log deviations by date, owner, reason, affected IDs and whether outcomes had been seen.

## Precision and deviations

With three independent attempts per cell, the two-sided 95% Wilson interval for three successes is roughly 0.44–1.00. With ten successes from ten attempts its lower limit is 0.72, and with thirty from thirty it is 0.89. These illustrative limits use n/(n+1.96²). The design supports a descriptive comparison. A formal power claim requires an effect of interest and measured variability.

D007 records pre-freeze exposure to archive footage. All 62 files remain outside the controlled cohort. The numerical fixtures are synthetic. There are no observed pilot outcomes, registrations or approved thresholds.
