# Measuring physics in generated video

*Archive feasibility study and proposed prompt comparison · Draft 4 · 28 December 2026*

## Abstract

Can a video show a physical process clearly enough to test it? We screened 62 edited exports for a recognizable task, the observations needed to evaluate it and a traceable generation request. None met all three requirements. A closer analysis of five selected cases showed why the distinction matters. A coffee stream was visible while the receiving level was hidden. A vehicle emerged from behind a sign before its wheel hub could be tracked. These cases suggest specifying the observable endpoint and the tracking landmark before scoring. We describe a separate experiment comparing ordinary prompts with prompts that add a physical cue. The archive cannot estimate the effect of that cue.

## 1. Introduction

A stream of water enters a cup. The stream is visible for several seconds, yet the viewer cannot tell whether the cup is filling. In a screening of previously edited videos for this study, an opaque cup created precisely this problem. A viewer could recognize the action and still lack the observation needed to test it. For a teacher seeking a demonstration of accumulation, the distinction matters. A failed request, a hidden waterline and a visible waterline that stays fixed during inflow each leave the teacher without the requested demonstration, but only the last provides potential evidence of a physical contradiction.

Text-to-video generation places several demands on a single request. The generator must depict the intended objects, keep the event in view and preserve the relevant relationship as the scene unfolds. A falling ball, for example, must remain identifiable from release to the end of the measured interval. Its apparent displacement must also be interpretable in a stable plane. Only then can the viewer test how distance varies with elapsed time. Research on physical commonsense and measured trajectories has documented the importance of separating scene fidelity, physical plausibility and measurement quality (Bansal et al., 2025; Chen et al., 2026; Wang, 2026).

One practical intervention is to add a sentence describing the expected physical relationship. A prompt for a falling ball might specify that downward displacement grows with the square of elapsed time. This sentence could change the motion, the framing or both. If the generator produces more measurable falls but a smaller proportion of those falls satisfy the criterion, a comparison limited to measurable clips can give a misleading account of the user's experience. Conversely, a model could appear more accurate simply because fewer difficult cases remain visible.

We therefore ask how often an issued request yields a clip that permits a specified observation and satisfies the corresponding physical criterion. We study eleven scenes in mechanics, fluids and optics. The primary comparison is within a model version, between a text-only scene description and the same description with one physical cue. We use “usable” in the narrow sense of meeting the stated demonstration criterion. An anomalous clip could itself support a productive classroom discussion (Gregorcic, 2025). We do not evaluate student learning, infer a generator's internal reasoning or treat success on one visible relationship as evidence of complete physical fidelity.

## 2. Related work

### 2.1 Physical plausibility and prompt fidelity

VideoPhy separates whether a generated clip depicts the requested caption from whether the depicted interaction is physically plausible (Bansal et al., 2025). PhyGenBench broadens evaluation across 27 physical laws and combines visual and language judgments through PhyGenEval (Meng et al., 2025). Subsequent benchmarks have expanded both the breadth of physical scenarios and the evaluation procedures. PhyWorldBench evaluates 1,050 prompts spanning fundamental, composite and anti-physics scenarios across text-to-video systems (Gu et al., 2026). PhysVidBench introduces a caption-grounded pipeline in which visual description and physical reasoning are handled in separate stages, with manually reviewed question-answer items designed to make the evidence behind judgments more traceable (Sanli et al., 2026). These studies establish that multi-domain physical evaluation and language-grounded assessment are active research areas. The present project therefore does not propose a first or comprehensive physics benchmark.

The studies also differ in what they treat as evidence. A categorical judgment can indicate whether a physical requirement appears to be met, while a task-specific measurement can show the size and direction of a discrepancy when the scene provides sufficient landmarks and timing information. Work such as Morpheus uses real physical experiments as a reference for generated-video assessment (Zhang et al., 2025, preprint). Other work has investigated optical-flow-guided physical-coherence evaluation (Chen et al., 2025, preprint). The present protocol instead focuses on text-only instructional scenes and retains the distinction between a failed request, an unobservable delivered clip and an assessable clip that violates a predeclared task criterion.

### 2.2 Physical hints and apparent motion

Prompt guidance has already been studied directly. Guo et al. (2025, §4.2) compare levels of physical guidance across laws, while PhyWorldBench includes varied prompt types and anti-physics cases (Gu et al., 2026). PhysVidBench also studies enriched prompt variants and uses question-grounded evaluation (Sanli et al., 2026). Thozhiyoor et al. (2025) examine apparent gravity and expanded falling-ball prompts. Accordingly, the present study does not claim novelty for adding physical instructions to prompts. Its narrower question is whether one fixed, explicitly documented physical sentence changes the per-issued-request yield of an assessable, criterion-meeting clip for a specified set of text-only instructional scenes and recorded model versions.

### 2.3 Measurement error and educational use

Object-level benchmarks such as PVBench combine physical measurements with geometric and semantic assessments (Chen et al., 2026). An additional challenge is that the measurement procedure can introduce error even when the underlying motion is known. In TrajPhysBench, violation-detection performance on a controlled rendered set declined when recovered tracks replaced exact trajectories (Wang, 2026, §§5.2–5.6). This motivates testing the complete path from encoded video to measured coordinates and derived quantities.

In physics education, Gregorcic (2025) illustrates how recorded and generated falls can support a comparison of motion. Such an example addresses what learners might examine in a selected clip. A teacher planning to generate a demonstration also needs to know how many attempts may be required to obtain an interpretable example. That practical question motivates our choice of denominator.

## 3. Research gap

Recent work has established broad benchmarks for physical commonsense and physical realism in generated video, including human evaluation, multimodal automated evaluation, language-grounded reasoning and prompt variants (Meng et al., 2025; Gu et al., 2026; Sanli et al., 2026). Other studies have examined controlled physical references, trajectories and measurement procedures (Chen et al., 2025; Zhang et al., 2025; Wang, 2026). The present project is therefore framed as a bounded replication and measurement study, not a new general-purpose benchmark. It asks whether, for a fixed set of text-only instructional scenes and specified generator versions, adding one predeclared physical sentence changes the probability that an issued request produces an assessable clip meeting a task-specific criterion. It separates delivery, observability and conditional criterion compliance, and pairs blinded ordinal judgments with task-specific measurements in native units where the scene makes those measurements valid. The inference is limited to the selected prompts, versions and execution conditions; it does not establish physical understanding or a general world model.

Consider two hypothetical sets of ten requests. One produces four measurable clips, all four of which meet the criterion. The other produces eight measurable clips, six of which meet it. Conditional compliance falls from 100% to 75%, while usable yield rises from 40% to 60%. The two quantities answer different questions. Without the request ledger, even the direction of the practical comparison can be lost.

We address this gap through three research questions.

1. **RQ1 — Usable yield.** Within each model version, how does adding the physical cue change the proportion of issued requests that yield an assessable clip meeting the task criterion?
2. **RQ2 — Sources of variation.** How do delivery, assessability and conditional compliance vary between prompt arms, across tasks and across the three domains?
3. **RQ3 — Judgment and measurement.** How closely do independent raters agree, and when do their ordinal judgments diverge from the task-specific evidence on jointly assessable clips?

Each scene represents one specified task. Repeated requests estimate variation in generation for that scene. They do not sample the wider population of possible demonstrations. We make no directional prediction of a universal cue benefit. The comparison estimates the effect of the complete added sentence, including its length and wording. It cannot isolate the effect of physical information from every other linguistic change.

## 4. Methodology

### 4.1 Study design and evidence sources

We distinguish three sources of evidence. First, we screened an existing archive to assess whether the materials could support a controlled comparison. Second, we evaluated the measurement procedures on synthetic videos with known reference behavior. Third, we designed a prospective experiment with paired text prompts. The archive screening and automated control analyses are complete. The prospective protocol remains open for pilot calibration. We report no model-comparison outcomes in this draft.

The archive comprised 62 MP4 exports from ten folders. An AI-assisted review used half-second sampling and contact sheets for 34 files and generally five-second sampling for 28 files viewed through Drive. Candidate intervals received closer inspection. We checked the target event, visibility of the required observations, request provenance and possible reuse of shots. No export met all criteria for the controlled comparison. Distinct file hashes could not establish independent generation attempts. We therefore retain the archive for feasibility and rater training only.

After screening, we selected five exports for annotation practice. One AI-assisted reviewer sampled each export across its duration and then inspected shorter intervals at higher temporal or spatial resolution. We recorded visible landmarks, obstructions and changes of shot. The task labels in the results indicate the question we asked of each clip. The original prompts are unknown.

### 4.2 Prospective requests and randomization

The experimental unit will be one issued text-to-video request. Each model version will receive both prompts for each scene. The plain prompt specifies the objects, event, viewing geometry and continuous normal-speed recording. The detailed prompt appends one sentence describing the relevant physical relationship. Within each pair, we will hold generation mode, duration, aspect ratio, nominal resolution and available enhancement settings constant. We will retain the submitted text and any observable provider rewrite, recording unavailable settings as unknown. A rewrite can remove a cue or add one to the plain arm. The primary analysis will preserve the assigned arm. A separate audit will flag visible changes to the physical instruction.

We will assign permanent attempt identifiers before generation and randomize prompt order within model-version × task × repetition blocks using a recorded randomization seed. Each arm requires a separate request. Where the provider exposes generator seeds, we will record whether paired requests share a seed. Otherwise, pairing refers only to the design block. We will request one output per attempt and retain failures, refusals and visually poor outputs. Any replacement will receive a new identifier outside the primary cohort.

Three repetitions per task and arm correspond to 66 requests per model version, or 198 for three versions and 264 for four. These are planning scenarios. The final roster, replication count, issuance window and credit ceiling depend on verified access and will be recorded before main collection. A version change closes the current block. We will document incomplete blocks and analyze new versions separately. Collection will stop at the recorded attempt or credit limit.

### 4.3 Physical criteria and observability

Two raters will first establish whether the clip provides the observations required for its task. A clearly visible contradiction remains eligible. An occlusion that prevents a decision receives a reason code. We will retain original presentation timestamps, coordinate conventions, landmarks, calibration sources and raw tracking exports. For variable frame rates, elapsed time will come from presentation timestamps. We will interpolate only between adjacent valid observations. We will not bridge cuts, duplicate frames or obscured event boundaries.

**Table 1. Primary criteria for the eleven teaching scenes.** For numerical tasks, smaller errors indicate closer agreement. Each qualitative decision requires an observable event.

| Task | Evidence required | Primary criterion |
|---|---|---|
| M01 Free fall | Release from rest, stable depth, positive fall distance and at least six distinct airborne timestamps | Absolute difference between the midpoint displacement fraction and 0.25 |
| M02 Projectile | Horizontal launch, level camera and measurable lateral travel to the last airborne sample | Absolute difference between the midpoint horizontal progress fraction and 0.5 |
| M03 Pendulum | Fixed pivot, initial angle at most 10°, calibrated length and three same-direction center crossings | Absolute fractional period error against the small-angle prediction |
| M04 Sticky collision | Identifiable carts, approach, contact and visible motion after impact | Carts remain coupled and travel together |
| M05 Rolling incline | Side view, stable radius, visible orientation mark and nonzero unwrapped rotation | Absolute deviation of center travel divided by angular arc length from unity |
| F01 Pouring | Visible stream, receiving vessel and liquid level during inflow | Liquid accumulates in the receiving cup |
| F02 Droplet | Visible tip, drop, water surface and pre-contact and post-contact observations | Detachment, descent, contact and spreading disturbance occur in order |
| F03 Floating block | Visible waterline and final unsupported block after settling | The block is partly submerged with some volume above water |
| O01 Mirror | Planar overhead view of both rays, mirror edge and point of incidence | Absolute difference in degrees between angles measured from the mirror normal |
| O02 Shadow | Moving lamp, fixed ball and screen, identifiable shadow | Shadow centroid moves left as the lamp moves right |
| O03 Refraction | Oblique air-to-water incidence, visible interface and two coplanar ray segments | The transmitted angle to the normal is positive and smaller than the incident angle |

For M01 and M02, let $z$ denote the relevant center coordinate, $t_0$ the release or launch time and $t_1$ the last valid airborne time. We use

$$q_z = \frac{z((t_0+t_1)/2)-z(t_0)}{z(t_1)-z(t_0)}.$$

The predictions follow from displacement proportional to squared elapsed time for a fall from rest and linear horizontal progress for a projectile. We record vertical curvature in M02 separately. For M03, the observed period is half the elapsed time between the first and third same-direction crossings. With pivot-to-center length $L$ in metres, the reference is $T_0 = 2\pi\sqrt{L/9.81}$ seconds and the error is $|T/T_0-1|$. For M05, we use $|s/(r|\Delta\theta|)-1|$, where center travel $s$ and radius $r$ share spatial units and rotation is in radians. A visible slide with zero rotation is a motion contradiction with an undefined ratio.

The primary criteria deliberately limit the claims that each clip can support. Coupling alone cannot establish momentum conservation without credible masses. A rising waterline cannot establish volume conservation without vessel geometry and the amount in transit. For O03, the direction of bending is primary. A refractive-index estimate requires additional geometric and material assumptions. We will document ambiguous direction, external support and obscured landmarks separately.

### 4.4 Synthetic validation of measurement procedures

We created 13 control sets comprising 16 synthetic clips. Seven sets addressed mechanics, three addressed fluids and three addressed optics. Each optics set included an additional deliberately altered sequence. We encoded the scenes as MP4 files and recovered measurements from decoded frames with Python and OpenCV routines and the Java libraries distributed with Tracker. Depending on the task, the procedures used color centroids, edges, ray fits or template matching. We compared recovered quantities with analytic or simulated references in the relevant units. The procedures shared calibration information and, where applicable, event boundaries.

The controls included a constant-speed descent and a descent with reduced acceleration. The altered optics clips imposed a reflection offset, reversed shadow motion or bending away from the normal during air-to-water transmission. For each altered sequence, we distinguished error in recovering the rendered trajectory from departure of that trajectory from the physical reference. A method that accurately tracks an incorrect shadow should produce a small tracking error and a large physical discrepancy.

The scope of validation differs by task. The pendulum control used a 15° release with a finite-amplitude correction, whereas M03 requires a small swing. The fluids controls used a metered outlet, a scripted impact disturbance and an idealized damped floating block. These checks quantify measurement behavior under specified conditions. They cannot establish transfer to arbitrary AI footage or substitute for independent observers. We will assess the primary scoring rules on eligible pilot material before applying them to the main experiment.

### 4.5 Pilot calibration and independent scoring

The initial calibration subset will cover free fall, pouring and mirror reflection in both arms. Additional calibration examples will be needed for the remaining tasks. A custodian will assign opaque identifiers and randomize presentation order separately for each rater. We will conceal model and arm labels where feasible and record recognizable branding or prior exposure. Each rater will review the complete clip at native speed, then inspect the event frame by frame. Both will submit time-coded evidence independently before any reconciliation.

For each applicable dimension of object persistence, shape and size, motion and conservation, raters will assign one of five ordinal scores. A score of 1 denotes a sustained contradiction, 2 repeated clear errors, 3 a single clear local error, 4 an ambiguous or minor irregularity and 5 no visible violation during the assessable interval. Unobservable and inapplicable judgments will remain distinct and unscored. We will retain the four ratings separately. A documented joint review or third reviewer will resolve disputes where possible while preserving both original records.

For each numerical task we will examine repeated human measurements, paired absolute discrepancies and known compliant and violating controls. The proposed decision aid defines a lower bound as the largest compliant residual plus the largest paired pilot discrepancy. It defines an exclusive upper bound as the smaller of the minimum violating residual and the smallest scientifically meaningful error, less the same discrepancy. A nonempty interval permits review of a candidate midpoint. The rule is sensitive to outliers and the number of controls. It supplies no statistical confidence bound. Where evidence is insufficient or the bounds overlap, we will revise the measurement procedure or retain a qualitative description.

Before main collection, the study team will document tolerances, minimum visible intervals, the O03 incidence gate, handling of uncertainty, software versions and final prompt hashes. Numerical errors at or below the approved tolerance will meet the criterion when the measurement is resolved. We will exclude calibration clips and their known derivatives from the confirmatory sample. Exact-file hashing and review of candidate near-duplicates will document repeated material. Identical outputs returned by genuinely separate issued requests will remain in the request ledger, with their dependence flagged. No pilot threshold or human agreement estimate is asserted here.

### 4.6 Outcomes and statistical analysis

For each model version, task and prompt arm, let $N$ be issued requests, $D$ delivered clips, $A$ assessable clips and $P$ clips meeting the physical criterion. With resolved outcomes and nonzero denominators, usable yield decomposes as

$$\frac{P}{N} = \frac{D}{N}\times\frac{A}{D}\times\frac{P}{A}.$$

We will report all four counts. Issuance itself can be selective if credits expire within a pair. We will tabulate unissued assignments by arm and reason and show a sensitivity analysis restricted to fully issued blocks. Neither restriction guarantees unbiased assignment effects when missingness depends on the prompt. Failed issued requests and delivered but unassessable clips contribute zero usable outputs. Neither counts as an observed physical violation. Planned but unissued requests remain outside $N$. If $U$ issued outcomes remain unresolved, we will report bounds from $P/N$ to $(P+U)/N$. Undefined conditional proportions will remain missing. Because the prompt can change assessability, comparisons conditional on assessability describe selected subsets.

For RQ1, we will subtract plain-arm yield from detailed-arm yield within each task and model version. We will average task differences equally within each domain, then average the three domain means equally. This gives mechanics, fluids and optics equal influence despite their different task counts. If a required cell has no issued requests, the corresponding overall contrast will remain unavailable. For RQ2, we will display the component proportions, reasons for missing observations and individual numerical residuals with medians and ranges in their original units.

We will present 95% score intervals (Wilson, 1927) for individual proportions under an independent-attempt assumption. At three successes in three attempts the lower limit is approximately 0.44, illustrating the limited precision of the proposed design. If assignment and sufficient independent blocks can be verified, we will assess the weighted contrast by permuting arm labels within the actual randomized blocks. Otherwise, comparisons will remain descriptive. We will apply the sequential adjustment of Holm (1979) across model-level tests if conducted. Sensitivity analyses will examine version changes, unknown outcomes, per-delivery denominators and tolerances shifted by estimated pilot measurement error.

For RQ3, we will report raw score counts, paired coverage, exact agreement and linearly weighted kappa (Cohen, 1968) separately for each dimension before adjudication. Weights are $1-|i-j|/4$ for scores $i$ and $j$. We will leave kappa undefined when expected disagreement is zero. Agreement describes consistency between observers. It cannot establish physical accuracy when both observers share a calibration error. Where sample size permits, we will use 2,000 bootstrap draws of whole clips within model-version, task and arm strata. We will report excluded pairs and suppress intervals for inadequately populated strata. We will cross-tabulate each rater's original scores against adjudicated task outcomes on jointly measurable clips. The first discordant clip in identifier order for each task will illustrate disagreements without selecting examples for visual impact.

### 4.7 Data stewardship and reproducibility

We will retain original files, checksums, generation settings, native timestamps, raw coordinate exports and decision histories. The custodian will keep the mapping between masked clips and issued requests private. Provider conditions governing benchmarking, storage and redistribution will be reviewed before collection and release. The present design evaluates generated media and includes no student learning outcomes. Any subsequent study involving learners will require a separate institutional determination.

## 5. Archive results

The five selected video tracks totaled 179.90 seconds. The review comprised 43 overview samples, 40 samples from focused intervals and 36 additional views. These 119 presentations include repeated timestamps. The unit of review remained the export. The closer inspection left the initial eligibility decisions unchanged.

**Table 2. Visibility limits in the five selected archive cases**

| Export and task | Observation in playback seconds | Why the endpoint is unavailable |
|---|---|---|
| ARCH-003 · M01 | At 11.00–11.50 the stylus moves across a phone held in one hand. | The phone never enters a visible free fall in this interval. |
| ARCH-026 · O02 | The front wheel hub is obscured at 15.55 and visible again by 16.30. | The vehicle moves among several lights. No isolated lamp and shadow can be tracked. |
| ARCH-028 · F02 | At 21.50–22.00 a streak overlaps a numeral as the sign shifts in the image. | Neither detachment from a tip nor impact on a pool can be identified. |
| ARCH-051 · M03 | At 3.00–4.00 the elbows extend while the hands stay near the wall. | Active support precludes a passive pendulum measurement. |
| ARCH-055 · F01 | A thin stream is visible at 52.033. By 52.133 no connecting stream is apparent. | The opaque mug hides the receiving level. The time at which flow ceased remains uncertain. |

For the coffee sequence, the visible stream addresses where liquid appears to travel. The criterion requires evidence of accumulation in the receiving vessel. Even with the original prompt in hand, that endpoint would remain unresolved. The five selected exports include only one representative of a recurring coffee sequence seen in five edits.

## 6. Discussion

Two decisions affect what a reviewer can infer. First, a landmark must correspond to the measurement. In the ambulance scene, a reviewer following the front bumper would mark the vehicle as visible before a reviewer following the wheel hub. Both observations could be accurate. A tracking rule should name the landmark and preserve gaps when it is hidden.

Second, the recording must reveal the variable in the criterion. A narrow sampling interval clarifies when a stream becomes difficult to see, but it cannot reveal a liquid level behind an opaque wall. A teacher could ask students to redesign the scene with a transparent vessel and a fixed side view, then explain which observation would support accumulation. This exercise has not been evaluated with students.

The proposed comparison separates delivery, observability and agreement with a physical criterion. A cue could change how the scene is framed and thereby change which outputs can be measured. Reporting only agreement among measurable clips would conceal that change.

## 7. Limitations and conclusion

The reviewer knew why these examples had been selected. Sampling can miss brief events, and repeated edits may share source material. The time labels describe the rendered exports. They do not establish real elapsed time in the depicted scene. No independent human ratings were available. The archive supports a practical recommendation to name the endpoint and check its visibility before judging physical consistency. Model rankings, prompt effects and their uncertainty remain unestimated.

## References

Hritik Bansal, Zongyu Lin, Tianyi Xie, Zeshun Zong, Michal Yarom, Yonatan Bitton, Chenfanfu Jiang, Yizhou Sun, Kai-Wei Chang, Aditya Grover (2025). [VideoPhy: Evaluating Physical Commonsense for Video Generation](https://proceedings.iclr.cc/paper_files/paper/2025/hash/fce2d8a485746f76aac7b5650db2679d-Abstract-Conference.html). International Conference on Learning Representations (ICLR 2025).

Kaiwei Chen, Moran Li, Zhenye Gan, Yabiao Wang, Chengjie Wang, Kexin Zhang, Yong Liu, Jiangning Zhang (2026). [PVBench: Quantifying Physical Plausibility in Video Generation with Object-Level Physical Measurements](https://arxiv.org/abs/2610.26711v1). arXiv:2610.26711v1 [preprint].

Jacob Cohen (1968). [Weighted kappa: Nominal scale agreement provision for scaled disagreement or partial credit](https://doi.org/10.1037/h0026256). Psychological Bulletin, 70(4), 213–220.

Yakun Cui, Bocheng Zeng, Wangchenhui Wu, Hang Du, Baijia Yu, Tiantian Geng, Chenye Wang, Yuyao Zhang, Sirui Han (2026). [PhysQ2QBench: Trustworthy Evaluation of Physical Consistency in Video Generation from Qualitative to Quantitative](https://arxiv.org/abs/2611.40807v1). arXiv:2611.40807v1 [preprint].

Mingju Gao, Qingle Liu, Yuzhao Peng, Xinjie Lin, Ziming Qin, Zheng Jiang, Wenyi Li, Calvin Xiao, Youjie Zheng, Kaisen Yang, Qinhuai Na (2026). [World Models' Last Exam in Physics](https://arxiv.org/abs/2610.08791v1). arXiv:2610.08791v1 [preprint].

Bor Gregorcic (2025). [Do AI-generated videos obey physics laws?](https://doi.org/10.1088/1361-6552/adfc1c). Physics Education, 60(6), 065001.

Xuyang Guo, Jiayan Huo, Zhenmei Shi, Zhao Song, Jiahao Zhang, Jiale Zhao (2025). [T2VPhysBench: A First-Principles Benchmark for Physical Consistency in Text-to-Video Generation](https://arxiv.org/abs/2505.00337v1). arXiv:2505.00337v1 [preprint].

Sture Holm (1979). [A Simple Sequentially Rejective Multiple Test Procedure](https://www.jstor.org/stable/4615733). Scandinavian Journal of Statistics, 6(2), 65–70.

Fanqing Meng, Jiaqi Liao, Xinyu Tan, Quanfeng Lu, Wenqi Shao, Kaipeng Zhang, Yu Cheng, Dianqi Li, Ping Luo (2025). [Towards World Simulator: Crafting Physical Commonsense-Based Benchmark for Video Generation](https://proceedings.mlr.press/v267/meng25c.html). Proceedings of the 42nd International Conference on Machine Learning, PMLR 267, 43781–43806.

Saman Motamed, Laura Culp, Kevin Swersky, Priyank Jaini, Robert Geirhos (2026). [Do Generative Video Models Understand Physical Principles?](https://openaccess.thecvf.com/content/WACV2026/html/Motamed_Do_Generative_Video_Models_Understand_Physical_Principles_WACV_2026_paper.html). Proceedings of the IEEE/CVF Winter Conference on Applications of Computer Vision, 948–958.

Tim Rädsch, Yuki M Asano, Hilde Kuehne, Stefan Bauer, Priyank Jaini, Robert Geirhos, Carsten T. Lüth (2026). [Physics-IQ Verified](https://arxiv.org/abs/2606.18943v1). arXiv:2606.18943v1 [preprint].

Varun Varma Thozhiyoor, Shivam Tripathi, Venkatesh Babu Radhakrishnan, Anand Bhattad (2025). [Objects in Generated Videos Are Slower Than They Appear: Models Suffer Sub-Earth Gravity and Don't Know Galileo's Principle...for now](https://arxiv.org/abs/2512.02016v1). arXiv:2512.02016v1 [preprint].

Zerui Wang (2026). [TrajPhysBench: Simulation-Grounded, Trajectory-Level Evaluation of Physical Realism in Video Generation](https://arxiv.org/abs/2612.06538v1). arXiv:2612.06538v1 [preprint].

Edwin B. Wilson (1927). [Probable Inference, the Law of Succession, and Statistical Inference](https://doi.org/10.1080/01621459.1927.10502953). Journal of the American Statistical Association, 22(158), 209–212.


Enes Sanli, Baris Sarper Tezcan, Erkut Erdem, Aykut Erdem (2026). [PhysVidBench: Language-Grounded Evaluation of Physical Commonsense in Text-to-Video Models](https://aclanthology.org/2026.findings-emnlp.2126/). Findings of the Association for Computational Linguistics: EMNLP 2026, 45311–45359. https://doi.org/10.18653/2026.findings-emnlp.2126

Jing Gu, Xian Liu, Yu Zeng, Ashwin Nagarajan, Fangrui Zhu, Daniel Hong, Yue Fan, Qianqi Yan, Kaiwen Zhou, Ming-Yu Liu, Xin Eric Wang (2026). [PhyWorldBench: A Comprehensive Evaluation of Physical Realism in Text-to-Video Models](https://proceedings.iclr.cc/paper_files/paper/2026/hash/79d86433c2acd12b6fa98553435d226e-Abstract-Conference.html). International Conference on Learning Representations (ICLR 2026).

Y. Chen, X. Zhu, T. Li (2025). [A Physical Coherence Benchmark for Evaluating Video Generation Models via Optical Flow-guided Frame Prediction](https://arxiv.org/abs/2502.05503). arXiv:2502.05503 [preprint].

C. Zhang, D. Cherniavskii, A. Zadaianchuk, A. Tragoudaras, A. Vozikis, T. Nijdam, D. W. E. Prinzhorn, M. Bodracska, N. Sebe, E. Gavves (2025). [Morpheus: Benchmarking Physical Reasoning of Video Generative Models with Real Physical Experiments](https://arxiv.org/abs/2504.02918). arXiv:2504.02918 [preprint].

## Supporting materials and draft disclosures

[Archive screening](R04_screening.md) · [Evidence matrix](04_evidence_matrix_batch_1.md) · [Prompt pairs](22_generation_prompts.md) · [Protocol](25_protocol.md) · [Analysis plan](26_analysis_plan.md) · [Synthetic controls](validation/Control_validation.md) · [Rubric](evaluation/RUBRIC.md) · [Reliability notebook](evaluation/Reliability_Thresholds.ipynb) · [Reference verification and research quality plan](Reference_audit.md)

This working protocol records a targeted review. The cited preprints are version-specific. AI assistance supported source organization, archive screening, code development and drafting. The authors retain responsibility for checking the evidence and meeting venue disclosure requirements. Model comparisons, final interpretation and journal formatting remain deferred.
