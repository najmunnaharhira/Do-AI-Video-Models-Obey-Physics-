# Q02 · Operational specification for review

This recommendation preserves the [eleven task keys](../21_data_or_stimulus_spec.md), [two-arm protocol](../25_protocol.md) and [analysis plan](../26_analysis_plan.md). No allocation, sample size, threshold or preregistration is changed here.

## Research questions and decision rules

| Question | Estimand or observation | Interpretation |
|---|---|---|
| RQ1. Within each model version, how does adding a law cue affect usable demonstrations per issued request? | Primary Δ = detailed minus plain yield. Average task contrasts within each domain, then give the three domains equal weight. H0 for each version is Δ = 0 versus two-sided Δ ≠ 0. | This tests the entire sentence. Opposing effects can cancel. Show components and uncertainty. |
| RQ2. Which stages account for the difference, and do the conditional and practical comparisons diverge? | Report delivery, assessability and conditional compliance. Flag a reversal only if both yield and conditional differences are defined and their product is negative. List zero differences separately. | Exploratory diagnostic. Conditioning on assessability changes the population. The components are accounting terms, not causal mediation effects. |
| RQ3. When do independent judgments diverge from measured criteria? | Pre-adjudication exact agreement and linear weighted κ by dimension, paired coverage, native-unit rater differences, and raw rating × task-outcome tables. | No universal κ cutoff or combined score. A joint adjudication involving the same raters cannot serve as an independent accuracy standard. |

The primary unit is an issued request. Each version × scene × repetition block has two assigned requests. Randomize order within blocks. Record issuance, timing, failures and any retries independently of clip quality. Generator seed and assignment seed serve different purposes. Match available settings. Keep unissued allocations visible. A model comparison is descriptive unless versions share a defensible design.

## Accounting check

Within a resolved cell let N be issued requests, D delivered, A assessable and P passing. All are nested. Define the following mutually exclusive losses per issue.

- Delivery loss = (N − D)/N.
- Evidence loss = (D − A)/N.
- Criterion loss = (A − P)/N.

Then P/N = 1 minus the sum of losses. The cue contrast is the sum of the three plain-minus-detailed loss differences. This identity remains defined with no delivered clips when N > 0. Conditional ratios with zero denominators stay undefined. Evidence loss may reflect the camera, generator, measurement instrument or operator. Preserve reason codes.

**Constructed example only**

| Arm | N | D | A | P | P/N | P/A |
|---|---:|---:|---:|---:|---:|---:|
| Plain | 10 | 9 | 4 | 4 | 40% | 100% |
| Detailed | 10 | 9 | 8 | 6 | 60% | 75% |

Usable yield increases 20 percentage points while conditional compliance falls 25 points. The contributions are 0 points for delivery, +40 for evidence and −20 for criterion loss. Report raw counts alongside this contrast. A reversal with sparse observations may be sampling variation.

**Unresolved outcomes.** With U unresolved issued requests, bound yield by P/N and (P+U)/N. Do not force an unknown into any loss. For assigned count S ≥ N, an additional sensitivity bound is [P/S, (P+U+S−N)/S]. Subtract the opposing arm's upper endpoint from the lower and vice versa. If an arm has no issued requests, leave the primary contrast unavailable. Run python check_contrast.py for five constructed checks on resolved nested counts. The script tests arithmetic only.

## What would strengthen identification?

- **Cue specificity.** Preserve the existing plain versus detailed comparison. If resources allow, add a separate randomized neutral sentence arm matched for length and placement. Pilot its effect on camera instructions and semantic content. A detailed-versus-neutral contrast is a comparison with that particular alternative wording. It is not a pure estimate of semantic understanding. At three repeats, a third arm would change 66 to 99 requests per version. No spending or new arm is authorized by this note.
- **Generalization.** One prompt pair per task supports inference about those scenes. Use a separate robustness set with changed materials, viewpoints or layouts. Keep variants of one family together across calibration and evaluation splits. Repeated seeds cannot substitute for scene diversity.
- **Selection.** Inspect refusals, quota exhaustion and unissued pairs by arm. Retain availability bounds and fully issued block sensitivity. If an interface hides edits, record rewrite status as unknown. Analyze the submitted assignment first.
- **Negative controls.** For each task verify whether an eligible measurement can distinguish compliance from a controlled error. The 15° C05 clip cannot calibrate a ≤10° M03 gate. The stationary outlet C08 cannot validate all of F01. Add matched altered controls for the remaining positive-only tasks and test visibility failures separately. No automatic thresholds follow from the synthetic residuals.
- **Precision and inference.** Three successes in three trials give a Wilson 95% lower limit near 0.44. Set a smallest useful yield difference and simulate precision under realistic block dependence and failure rates before choosing replication. If assignment and replication permit testing, swap labels only within actual randomized blocks under the sharp no-effect null. Distinguish that null from the average contrast. Apply Holm across model-level tests. Otherwise report descriptive estimates. Do not resample individual frames as independent trials.
- **Human and automated review.** Blind two raters to provider and prompt where feasible. Record recognizability, prior exposure and adjudication. A prompt writer, video generator and automated judge have separate roles. Keep any LLM or VLM judge secondary and compare it against locked human evidence on held-out clips.

## Status boundary

Q02 completes the analytical comparison. Before calling the main design confirmatory, resolve pilot allocation, measurement coverage across all tasks, approvals, rights, precision, repeated human measurements and versioned rules. Keep the [current rubric](../evaluation/RUBRIC.md) and [control report](../validation/Control_validation.md) as the operational references. Do not use pilot outcomes as main-study results.
