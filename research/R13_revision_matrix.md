# Revision record and point-by-point response

**Draft 3 · Full manuscript · 23 December 2026.** Compared with revision 65bd745, the full paper now states the negative eligibility finding in the abstract, identifies post-screening selection in §4.1, gives time-coded observations in Table 2 and discusses bias in §7. REV-01 and REV-03 remain bounded by the original archive. REV-02 still needs independent source review. The [paired precision scenarios](R05_power_or_precision.md) extend REV-05 without selecting a sample size. REV-04 remains with the authors. This is a self-review.

**23 December 2026 · Revision 0.4, REV-02 and REV-03.** The [follow-up](39_archive_focus.md) adds denser sampling of selected intervals and disambiguates the five practice examples from the group of similar pours. The archive manuscript now identifies post-screening selection and reports the observations in Methods and Results. The original revision 0.3 is preserved in commit b58c301. This follow-up used the same review process, so independent verification remains open.

Internal responses to the [simulation](R12_peer_review_report.md) only. The comparison baseline is commit `2ec332b`, file `research/37_manuscript.md`. Owners are proposed roles. No correspondence has been sent.

| ID and severity | Response and revision from baseline to revision 0.3 | Evidence and remaining verification | Owner and state |
|---|---|---|---|
| REV-01 critical | Agree. Methods already specified exports. Added Abstract and Controlled study status to separate feasibility from trial outcomes. | [Ledger C011–C012](R07_claim_ledger.md). A request-level effect remains unidentified. | Lead, scope repaired, trial blocked |
| REV-02 major | Agree. Retained the sampling split in Methods. Abstract now attributes eligibility to screening. | Reproduce mode counts with checkpoint.py. Independent full-sequence check pending. | Second reader, open |
| REV-03 major | Agree. Retained five edits in Results and the independence caveat. Added a constructed exercise so teaching does not require reusing the exports. | C013 tracks similarity only. Verify common origins if original edit lists become available. | Analyst, narrative addressed |
| REV-04 release requirement | Agree. Retained explicit unknowns in Limitations and added the [release checklist](R14_submission_package.md). | Signed declarations and use terms still needed. | Lead and supervisor, open |
| REV-05 major | Agree. Expanded the prior single-cell illustration with [model-level scenarios](R05_power_or_precision.md) and [calibration checks](R05_freeze_checklist.md). | Reproduce using precision.py. Remaining tasks need calibrated rules and resource decisions. | Methods lead, open |

**Re-review.** The revised title and abstract stay within the archive question. Results preserve the original counts. The worked example is explicitly synthetic. The citation list now matches the three named studies. The changes do not resolve underlying access, precision, calibration or approval issues. A qualified reader who did not prepare this revision should check the raw evidence and code before any release as a final paper.
