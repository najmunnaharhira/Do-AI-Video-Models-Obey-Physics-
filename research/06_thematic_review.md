# What does it mean for a generated video to obey physics?

Targeted literature review · 10 December 2026 · P03 / D02–D06 · ten studies. Paper IDs link through the [evidence matrix](04_evidence_matrix_batch_1.md). This review addresses measurement choices for the SUST proposal. It is neither exhaustive nor a meta-analysis.

### A plausible event can still have the wrong trajectory

A viewer can recognize a falling ball even when it moves at constant speed. VideoPhy separates whether the requested scene occurs from whether the interaction looks plausible (P001, dataset construction). PhyGenBench broadens coverage across laws and uses automated judges (P002, abstract and benchmark design). Both approaches help identify missing events and conspicuous errors. Neither score gives a length or time error for a particular ball. PhysQ2QBench tests qualitative and numerical criteria on the same scenes (P008, Figs. 1–2). The implication for this study is practical. Keep both ratings and coordinates for the same clip, and keep clips that cannot yield coordinates in the coverage denominator.

### What a model receives changes the question

Physics-IQ supplies recorded initial conditions and compares a generated continuation with a filmed outcome (P003, Fig. 2). Last Exam supplies an initial image and checks law-specific relations (P006, Fig. 1). A text-only request leaves the generator to construct the apparatus, scale and event. A failure to stage a measurable fall is informative for someone requesting a teaching clip. It is weaker evidence about acceleration. Distinguish generation failure, unusable staging and a measurable departure from the law.

### Prompt detail already has direct tests

T2VPhysBench finds different directions of change across laws when hints become more explicit (P004, §4.2). Thozhiyoor and colleagues compare base and expanded falling-ball prompts, including explicit camera geometry and gravitational acceleration (P005, prompt appendix). This directly undercuts a claim that comparing prompt detail during free fall is new. For the free-fall task, the replication can keep camera, release and scale instructions identical while varying one law cue. Any difference would apply to those wordings and generator versions. Mechanisms such as a model acquiring an internal law cannot be inferred.

### A ruler in the scene is itself generated

Time and length in a rendered scene may be ambiguous (P005, Table 6 and time-scaling analyses). A common scale cancels in some ratios, but an object moving toward the camera changes its projected scale (P008, Fig. 4). Object-level tracking provides interpretable quantities (P009, Appendix D.2), yet even a validated trajectory evaluator loses accuracy when it has to recover positions from pixels (P007, §§5.3–5.4). For free fall, report normalized trajectory shape as a continuous diagnostic. Report apparent acceleration in playback units only when the ruler, projection and timestamps pass inspection. A perfectly quadratic fall can still be too slow.

### Why this matters for teaching

Gregorcic already offers a classroom analysis of falling objects in real and generated footage (P010, Fig. 3). A reusable replication with original attempts, blinded scores and annotated tracks would help an instructor judge which clips to show and why. This study could establish reproducibility of a demonstration on selected model versions. Claims about misconceptions or learning gains require separate evidence about students.

### Evolution, open questions and boundaries

The reviewed sequence progresses from material interactions (2024), through controlled continuations and hint comparisons (2025), to measurement coverage and instrument validation (2026). This is a chronology of the selected corpus. It is not evidence of an industry-wide performance trend. Three questions guide the multi-phenomenon study. Does a law cue change the chance of obtaining an assessable, law-consistent demonstration? Among measurable clips, how large are the task-specific discrepancies, such as a displacement error or a reflection-angle error? How often do independent observers rate the motion as plausible despite a large measurement discrepancy? The last question requires a prespecified threshold and an adequate pilot.

```mermaid
flowchart LR
  A[Prompt and generator version] --> B[Scene and release visible]
  B --> C[Trackable trajectory]
  B --> D[Independent visual ratings]
  C --> E[Normalized motion error]
  C --> F[Calibration check]
  F --> G[Apparent acceleration]
  E --> H[Compare with ratings on the same clips]
  D --> H
```

