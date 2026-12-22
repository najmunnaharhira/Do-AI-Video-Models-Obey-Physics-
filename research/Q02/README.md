# Q02 · Research gap and novelty decision

22 December 2026 · Research design review complete · Prospective recommendations only

**Decision.** Retain a bounded replication and extension. For eleven specified teaching scenes, compare an ordinary text request with the same request plus one physical cue. Measure how often an issued request produces an assessable demonstration meeting its task criterion. Report separately how much of the contrast comes from delivery, observability and observed contradictions. Preserve cases in which the practical comparison and the conditional comparison point in opposite directions.

This is a decision about what to test. No experiment here establishes that cues help, that any model understands physics or that learners benefit. The study cannot claim exclusive priority for the combination. The existing manuscript and protocol remain unchanged.

[26-study matrix](novelty_matrix.csv) · [Search log](search_log.csv) · [Operational specification](design.md) · [Arithmetic checks](check_contrast.py)

## Where the proposed study overlaps prior work

| Prior evidence | Claim to retire | What remains worth testing |
|---|---|---|
| [PhyEduVideo, WACV 2026](https://openaccess.thecvf.com/content/WACV2026/papers/K.M_PhyEduVideo_A_Benchmark_for_Evaluating_Text-to-Video_Models_for_Physics_Education_WACV_2026_paper.pdf) organizes 205 prompts around 60 concepts and teaching points. [Alvarado-Cruz et al.](https://arxiv.org/abs/2609.19400v2) use Tracker on generated mechanics examples. | First physics education benchmark or first classroom use of Tracker | How often a teacher obtains a checkable demonstration from an original request, including unsuccessful attempts |
| [PhyGround](https://arxiv.org/html/2605.10806v1) covers 250 prompts and 13 laws across the same three domains with a supplied first frame and observable subquestions. [PhyRubric](https://arxiv.org/abs/2611.13576v1) constructs caption-specific criteria before viewing outputs. | Three-domain coverage or advance rubrics as standalone novelty | Whether text-only generation provides the geometry needed to test a law when a cue is added |
| [T2VPhysBench](https://arxiv.org/html/2505.00337v1), §4.2, already varies physical hints. [PhyPrompt](https://arxiv.org/abs/2603.03505v1) learns prompt refinements. | First prompt intervention or a general prediction that more detail improves physics | A fixed one-sentence contrast with version-specific estimates, matched scene instructions and an audit of provider rewriting |
| [PhysQ2QBench](https://arxiv.org/html/2611.40807v1) retains coverage information and bounds unresolved comparisons. [PhysResponse](https://arxiv.org/html/2611.24419v1) penalizes unmeasurable retained slots in specified metrics. [Gao et al.](https://arxiv.org/html/2610.08791v1) score available videos including zeros. | First treatment of unmeasurable clips or first combined score | Track the upstream request ledger through refusals and missing evidence. Distinguish inability to deliver a demonstration from a measured physical contradiction. |
| [Newtonian mechanics evaluation](https://arxiv.org/html/2504.02918v3) describes filtering before physical scoring. [TrajPhysBench](https://arxiv.org/html/2612.06538v1) examines trajectory recovery error. | First quantitative tracking or synthetic calibration | Show where a conditional result changes under a request denominator and where an instrument cannot resolve the criterion. |
| [Physics-IQ Verified](https://arxiv.org/abs/2606.18943v1) reports ranking changes after revisions to prompts, reference material and scoring. | A single leaderboard establishes general superiority | Report task contributions, alternative weighting and sensitivity to exclusions. |

**Key distinction.** Asking a model to display the expected result can reward visible imitation. The cue can also change framing. Neither a correct frame nor a successful prompt intervention identifies the model's internal mechanism. Use observable agreement language. Avoid claims about latent reasoning, education outcomes or universal physical validity.

## Proposed contributions and how to falsify them

1. **Empirical replication.** The result of interest is the magnitude and uncertainty of the within-version cue contrast. A null or adverse estimate is informative. A selective collection of attractive clips cannot support it.
2. **Diagnostic reporting.** Publish the request flow and the loss contributions for each task. The accounting identity is standard arithmetic. Its value is showing whether the practical and conditional conclusions agree in these data. If no reversal occurs, report that outcome with denominators.
3. **Measurement evidence.** Link each criterion to human repeat measurements and positive and negative controls. The existing 13 automated control sets are calibration aids. They cannot substitute for this evidence. If altered and compliant controls overlap, downgrade the affected test before main collection.
4. **Replication fallback.** If another paper reports the same conditioning regime, intervention, issuance ledger and stage comparisons, cite it as the direct comparator and present this as an external replication across versions and scenes. Preserve the original comparison even if the proposed extension is no longer distinctive.

## Search record and uncertainty

Six targeted English-language web searches via TinyFish retained the first seven results per query. The [log](search_log.csv) preserves literal strings, rank, titles, URLs and dispositions, including repeated results. The search emphasized generation, physical prompts, observability, education and missing outputs. Title and abstract screening prioritized studies that could invalidate a contribution claim. Related training and simulation reports are marked as adjacent evidence. Nonresearch commentary, unrelated tasks, listings and video-to-code outcomes were outside the comparison.

The [Q01 audit](../Reference_audit.md) supplied eleven substantive studies, excluding three statistical citations. P011 is a local label for Physics-IQ Verified. P012–P026 are fifteen additions. The matrix distinguishes proceedings, arXiv text, abstract-only checks and carried evidence. The PhyEduVideo preprint and WACV record count once. The search also rechecked P006 and P008 on denominator handling. No omission in a paper is inferred merely from its abstract.

This targeted review is neither exhaustive nor independently double-screened. It does not exclude differently indexed or later work. Before submission, rerun queries, check forward citations of P004, P008, P012, P015 and P018, verify published versions and have another reviewer challenge the nearest-overlap judgments. Do not count search hits as independent studies.

**Handoff to Q03.** Keep an explicit scene-family identifier, prompt revision, visibility requirements, negative-control relationship and split for every stimulus. Prioritize diversity within tasks before claiming generalization. Do not use the historical 62 exports as issued trials. Resolve the competing 12-slot and 24-slot pilot plans in a dated decision before collection.
