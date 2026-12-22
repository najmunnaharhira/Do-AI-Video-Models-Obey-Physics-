# Reference verification and research quality plan

22 December 2026 · Working protocol revision 2 · [Manuscript](Physics_Manuscript.md)

The original ten studies remain traceable. Two now cite published proceedings. One benchmark audit and three statistical references were added. Seven of the fourteen entries cite versioned preprints. The review checks the claims used here and does not certify absence of later corrections, retractions or venue versions. Repeat the status search at submission. Keep the earlier register and archive manuscript as historical records.

## Claim checks

| Record | Evidence inspected | Decision |
|---|---|---|
| P001 Bansal | [ICLR 2025 paper](https://proceedings.iclr.cc/paper_files/paper/2025/file/fce2d8a485746f76aac7b5650db2679d-Paper-Conference.pdf), caption construction and human evaluation | Replace 2024 preprint. Retain 688 captions, material classes and separate semantic and physical judgments. |
| P002 Meng | [ICML proceedings](https://proceedings.mlr.press/v267/meng25c.html), abstract and p. 43783 | Confirm 160 prompts and 27 laws, PMLR 267, pp. 43781–43806. |
| P003 Motamed | [WACV 2026](https://openaccess.thecvf.com/content/WACV2026/papers/Motamed_Do_Generative_Video_Models_Understand_Physical_Principles_WACV_2026_paper.pdf), dataset and Fig. 2 | Update title and year from v1. 66 scenarios × 3 views × 2 takes = 396 recordings. Conditioning distinguishes this task from text-only generation. |
| P004 Guo | [v1](https://arxiv.org/html/2505.00337v1), Fig. 1 and Observation 4.4 | Twelve laws. Prior hint comparisons preclude a first-hint claim. |
| P005 Thozhiyoor | [v1](https://arxiv.org/html/2512.02016v1), Table 6 and prompt appendix | Apparent gravity depends on timing assumptions. Preserve version and distinguish it from physical cause. |
| P006 Gao | [v1](https://arxiv.org/html/2610.08791v1), abstract, Fig. 1 and task setup | Observability screening and supplied first frames are precedents. |
| P007 Wang | [v1](https://arxiv.org/html/2612.06538v1), abstract and validation | Exact and recovered tracks give different detection performance on controlled renders. Avoid claims about generator ranking. |
| P008 Cui | [v1](https://arxiv.org/html/2611.40807v1), introduction and fall example | Qualitative and quantitative comparisons already exist. |
| P009 Chen | [v1](https://arxiv.org/html/2610.26711v1), physical layer R15–R16 | Object-level displacement and acceleration are established outcomes. |
| P010 Gregorcic | [IOP](https://iopscience.iop.org/article/10.1088/1361-6552/adfc1c) and [Crossref](https://api.crossref.org/works/10.1088/1361-6552/adfc1c) | Abstract supports a classroom comparison of falls. No learning effect inferred. |
| Rädsch | [Physics-IQ Verified](https://arxiv.org/abs/2606.18943v1), abstract | Combined changes to references, prompts and scores affected rankings. No isolated prompt effect inferred. |
| Wilson | [Crossref](https://api.crossref.org/works/10.1080/01621459.1927.10502953) | Score interval citation. For 3/3, 3/(3 + 1.96²) ≈ 0.4385. |
| Cohen | [Crossref](https://api.crossref.org/works/10.1037/h0026256) | Weighted kappa citation. Linear weights are the study choice. |
| Holm | [Stable record](https://www.jstor.org/stable/4615733), [bibliographic cross-check](https://pysatl-criterion.readthedocs.io/en/latest/multiple_testing/holm), [R implementation documentation](https://raw.githubusercontent.com/wch/r-source/trunk/src/library/stats/man/p.adjust.Rd) | Secondary metadata and method check only. JSTOR returned an access challenge. No direct full-text verification or unconfirmed DOI claimed. |

## Quality work before collection

The following are proposed checks. No new samples, model runs or human judgments are represented by this plan.

| Priority | Evidence required before advancing |
|---|---|
| 1. Novelty | Update the closest-work comparison by conditioning input, cue intervention, denominator, observability and scoring. Preserve the replication framing unless a broader search supports a stronger claim. |
| 2. Diversity | Inventory unique scene families, materials, lighting, viewing geometry and occlusion per task. Add matched variants in a separately budgeted robustness set. Keep paired geometry fixed and split by scene family before sampling. |
| 3. Prompt design | For each pair record scene, observable quantities, camera, cue and predicted direction. Diff the strings and archive hashes. Pilot a neutral length-matched sentence in a separate arm if affordable. Do not silently change the two-arm protocol. |
| 4. Factual errors | Maintain a claim-to-source ledger and a blinded event log for invented objects, disappearances, material changes and timing reversals. Require timestamps and an uncertainty code. |
| 5. Model comparisons | Separate video generators from any LLM prompt writers or multimodal judges. Log exact versions, settings, rewrites and quotas. For an optional judge study, reuse the same masked clips, compare with locked human labels and keep judge scores secondary. |
| 6. Design and precision | Resolve the competing pilot schedules before issuing requests. Set the smallest useful yield difference, budget and precision target. Simulate paired block counts under multiple delivery and within-block correlation scenarios. Treat a three-repeat cell as exploratory. |
| 7. Human evaluation | Include every task in calibration before freezing its rule. Collect two independent ratings and repeated human tracks. Preserve disagreements and show paired coverage. Pilot-only rules require owner sign-off. Re-run in a clean environment with version and hash records. |
| 8. Leakage and bias | Audit reused clips with hash and near-duplicate checks. Keep calibration examples out of evaluation. Record branding, generator exposure, refusals, unissued assignments and dependency groups. Training-set overlap for closed providers remains unknown. |

**Decision order.** Resolve access and pilot design, validate the instruments with independent ratings, record the freeze, collect the main sample, analyze results and only then prepare a journal-specific manuscript. No journal quartile or acceptance prediction is assumed.
