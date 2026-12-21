# Requirements Document

## Introduction

This feature continues Universal Research Prompt Pack 3 for the archive DS001 (62 files, ARCH-001 to ARCH-062). On 20–21 December 2026 an earlier assistant session screened all 62 files at file level, found zero files eligible for the controlled comparison, drafted records for R04 to R07 and pushed the result to `origin main` (latest commit 92d3450). On 21 December the Owner asked for the remaining work to be done and uploaded to https://github.com/najmunnaharhira/Do-AI-Video-Models-Obey-Physics-.

This feature builds on the 20–21 December records without re-screening. The workspace holds no archive clips, so the feature downloads and verifies the 49 Download_Set files, reruns the coffee-pour comparison with all five files and tests the measurement chain on synthetic video. It then closes the remaining gaps in R04 to R09, records R10 to R14 as BLOCKED checklists, and commits and pushes the result.

This document replaces the requirements of 11 December 2026. The 20–21 December work superseded the shot-level re-screening, the A–D tier pipeline, frame extraction and contact sheets, exposure-log tooling, the intake roster and shot register, human-confirmation tooling and the planned D006 entry. This feature drops those items and records them only in the Deviation_Log.

The Owner decisions of 11 December stay in force: private analysis only; no download, decoding or viewing of the Interview_Set; model, version, prompt, date and source recorded as UNKNOWN; Prompt Pack 3 scope through R09 with R10 to R14 as BLOCKED checklists; a synthetic known-motion clip and a deliberately wrong trajectory in R05; and no video generation, spending, external contact, submission or public release.

Constraints on this machine: shell commands matching `git *`, `Get-ChildItem *` and `Test-Path *` are denied, and Python and curl.exe are allowed. The system Python 3.11.9 has no numpy, Pillow or PyAV, and no ffmpeg is on PATH. The prompt-pack folder is named `Prompt Pack'`, with a trailing apostrophe.

Assumptions carried to review:

1. The commit includes `.kiro/specs/archival-clip-screening/`.
2. All 49 Download_Set files (about 1.79 GB) are downloaded, not only the 17 never rechecked locally, so that one local run covers all of them.
3. The Drive links and Interview_Set descriptions already pushed in commits 34b1cc7 and 92d3450 stay. The repository appears to be private.
4. The Owner metadata is still UNKNOWN, and the review asks the Owner for the metadata again.
5. The Owner allows the git commands, or runs them, for the push.

## Glossary

People

- **Owner**: The project owner who supplied the Drive folders and makes author decisions.
- **Executing_Agent**: The AI assistant that carries out this feature.

Archive

- **Asset**: One of the 62 archive files ARCH-001 to ARCH-062 listed in the Raw_Manifest.
- **Download_Set**: The 49 Assets ARCH-001 to ARCH-034 and ARCH-048 to ARCH-062, totalling 1,786,236,181 bytes.
- **Interview_Set**: The 13 Assets ARCH-035 to ARCH-047 in the Drive folder "Interview".
- **Pour_Cluster**: ARCH-053 to ARCH-057, five exports of one coffee-pour sequence that count as one observation.
- **Drive_Endpoint**: `https://drive.usercontent.google.com/download?id=<drive_id>&export=download&confirm=t`.
- **Transport_Failure**: A download attempt that ends with a connection error, an HTTP status other than 200 or 206, a content type other than `video/mp4`, 60 seconds without received bytes, or fewer bytes than the announced Content-Length.
- **Verified_Clip**: A file `research/private/clips/ARCH-###.mp4` whose SHA-256 and byte count equal the Asset's `drive_sha256` and `bytes` values in the Raw_Manifest.
- **Private_Area**: The folder `research/private`. The file `research/private/.gitignore` holds the lines `*` and `!.gitignore`, which keep every other file in the folder out of version control.
- **Media_File**: A file whose extension, compared case-insensitively, is .mp4, .mov, .webm, .mkv, .avi or .m4v (the `MEDIA` set in `research/tools/study.py`) or .png, .jpg, .jpeg, .gif, .bmp, .tif, .tiff or .webp.

Measurement

- **PTS**: The native presentation timestamp of a decoded frame, in seconds.
- **Synthetic_Clip**: PILOT-KNOWN-01, a ball falling from rest at g = 9.81 m/s², or PILOT-WRONG-01, a ball moving at constant velocity over the same airborne interval and distance.
- **Midpoint_Error**: The value that `checkpoint.midpoint_error` returns for target 0.25: the absolute difference between 0.25 and the displacement at the temporal midpoint of the airborne interval divided by the final displacement. Ideal free fall gives 0, and PILOT-WRONG-01 gives 0.25 by construction.
- **Tracker**: The video-analysis program that `research/25_protocol.md` names for the export-to-score chain.
- **Gate_Label**: PASS, CONDITIONAL or BLOCKED, reported with evidence, owner, next step and unresolved decisions, as defined in Prompt Pack 3 R00.

Tools

- **Private_Environment**: The Python virtual environment at `research/private/venv` that holds PyAV (package `av`), Pillow and numpy.
- **Requirements_Lock**: The hash-pinned requirements file for the Private_Environment, tracked under `research/tools`.
- **Acquisition_Tool**: The script that downloads and verifies Download_Set Assets.
- **Pilot_Chain**: The script that renders, encodes, decodes, tracks, calibrates and scores the Synthetic_Clips.
- **Checkpoint_Tool**, **Pour_Comparison**, **Verification_Script**: `research/tools/checkpoint.py`, `research/tools/compare_pours.py` and `research/tools/verify.py`.
- **Test_Suite**: The unittest tests discovered under `research/tools`.

Existing records

- **Screening_Record**: `research/R04_screening.md`, `research/36_results_and_validation.md` and `research/data/archive_screening.json`.
- **Run_Manifest**: `research/R06_run_manifest.json`, the record of run RUN-2026-12-21T12:47:08.435888+00:00.
- **Frozen_Files**: `research/data/attempts.csv`, `ratings.csv`, `measurements.csv`, `proposed_order.json` and `pilot_order.json`, and the Run_Manifest.
- **Raw_Manifest**, **Decision_Log**, **Execution_Log**: `research/R04_raw_manifest.json`, `research/00_decision_log.md` and `research/35_execution_log.md`.
- **Pilot_Report**, **Manuscript**, **Claim_Ledger**: `research/R05_pilot_report.md`, `research/37_manuscript.md` and `research/R07_claim_ledger.md`.
- **Readiness_Record**, **Context_Manifest**, **Project_README**, **Task_Backlog**, **Data_Dictionary**: `research/38_submission_readiness.md`, `research/00_context_manifest.md`, `research/README.md`, `research/R03_tasks.json` and `research/23_data_dictionary.md`.
- **Handoff_File**: `HANDOFF.md` at the repository root.

New records

- **Deviation_Log**, **Data_Register**, **Inventory_Report**, **Reproducibility_Record**, **Triage_Report**, **Desk_Audit**: `research/R05_deviation_log.md`, `research/R04_data_register.md`, `research/R04_inventory.md`, `research/R06_reproducibility.md`, `research/R08_triage.md` and `research/R09_desk_audit.md`.
- **Blocked_Checklist**: One file under `research/` that holds the R10 to R14 checklists.
- **Run_Log**: An append-only log, tracked under `research/`, of the runs made by this feature.
- **New_Records**: The Deviation_Log, Data_Register, Inventory_Report, Reproducibility_Record, Triage_Report, Desk_Audit and Blocked_Checklist.
- **Feature_Paths**: The files that this feature creates or changes, plus `.kiro/specs/archival-clip-screening/`.

## Requirements

### Requirement 1: Reuse of the 20–21 December work and owner decisions

**User Story:** As the Owner, I want the finished screening kept as the record and my 11 December decisions applied, so that this feature adds to the earlier work without redoing it or breaking the privacy terms.

#### Acceptance Criteria

1. THE Executing_Agent SHALL use the Screening_Record as the screening result for all 62 Assets.
2. THE Executing_Agent SHALL limit changes to the Screening_Record to added dated notes and pointers, keeping every screening decision and number unchanged.
3. THE Executing_Agent SHALL keep the Frozen_Files and Decision_Log entries D001 to D007 byte-identical.
4. THE Executing_Agent SHALL run the Checkpoint_Tool only without the `--record` option.
5. THE Executing_Agent SHALL number new Decision_Log entries from D008 upward, each a paragraph in the form "Dnnn — date. text" used by D004 to D007, with D008 dated 21 December 2026.
6. THE Executing_Agent SHALL limit downloading, decoding and viewing of Assets to the Download_Set.
7. THE Executing_Agent SHALL store every clip, decoded frame, temporary media file and the Private_Environment inside the Private_Area.
8. THE Executing_Agent SHALL record the model, version, prompt, generation date and source of every Asset as UNKNOWN with the note "owner reports details exist, not yet supplied".
9. THE Executing_Agent SHALL take model, version, prompt, generation date and source values only from Owner statements, independent of clip content, filenames and folder titles.

### Requirement 2: Deviation log and reconciliation entry

**User Story:** As a methodologist, I want each departure from the 11 December plan and the protocol logged, so that readers can see which archive results are exploratory and which choices await approval.

#### Acceptance Criteria

1. THE Deviation_Log SHALL give each entry an ID, date, protocol locator, description, reason, consequence and approver.
2. WHILE the Owner has not approved a deviation, THE Deviation_Log SHALL show the approver of that deviation as UNASSIGNED.
3. THE Deviation_Log SHALL record as DEV-001 that archive outcomes were viewed before any protocol freeze (see D007), so the archival analyses are exploratory.
4. THE Deviation_Log SHALL record as DEV-002 that the Interview_Set was screened on 20 December 2026 (11 files from Drive frames, ARCH-046 and ARCH-047 from local copies) although the Owner chose on 11 December to leave the Interview_Set unscreened, that the Owner decides whether those rows stay, and that this feature leaves the Interview_Set undownloaded and unviewed.
5. THE Deviation_Log SHALL record as DEV-003 that the screening unit was the exported file with sampled frames (a 0.5 s grid for 34 local files and Drive frames about 5 s apart for 28 files) instead of the shot-level A–D tiers chosen on 11 December, with the tier summary inferred from `research/R04_screening.md`: tier A 0, tier B 0, C/D split not established.
6. THE Deviation_Log SHALL record as DEV-004 that the practice examples were selected after screening, as `research/36_results_and_validation.md` already discloses.
7. THE Deviation_Log SHALL list as superseded, with a pointer to D008, the 11 December plan items: shot-level re-screening, the A–D tier pipeline, frame extraction and contact sheets, exposure-log tooling, the intake roster and shot register, human-confirmation tooling and the planned D006 entry.
8. THE Decision_Log SHALL gain entry D008, which summarizes the reconciliation of the 11 December plan with the 20–21 December work, the Owner decisions of 11 December still in force, the Owner's 21 December upload instruction and the scope of this feature.

### Requirement 3: Private package environment

**User Story:** As a researcher, I want the video packages in a hash-pinned virtual environment inside the Private_Area, so that the system Python stays unchanged and the package versions can be reproduced.

#### Acceptance Criteria

1. THE Private_Environment SHALL be a virtual environment at `research/private/venv` created from the system Python 3.11.9.
2. THE Requirements_Lock SHALL pin av 18.1.1, pillow 13.0.0, numpy and every dependency of those packages to one exact version each, with the SHA-256 hash of every permitted distribution file.
3. WHEN the Executing_Agent installs packages into the Private_Environment, THE Executing_Agent SHALL install only from the Requirements_Lock with hash checking enforced.
4. WHEN the Executing_Agent installs packages into the Private_Environment, THE Executing_Agent SHALL disable the pip cache or keep the pip cache inside the Private_Area.
5. THE Executing_Agent SHALL leave the system-wide Python installation, the user site-packages folder and the PATH environment variable unchanged.
6. WHEN installation completes, THE Executing_Agent SHALL record in the Run_Log the installed version of every Private_Environment package and the FFmpeg library versions that PyAV reports.

### Requirement 4: Local download and hash verification

**User Story:** As a researcher, I want all 49 Download_Set files downloaded and checked against the Drive hashes in one local run, so that every Asset outside the Interview_Set has a locally verified hash.

#### Acceptance Criteria

1. WHEN acquisition runs, THE Acquisition_Tool SHALL download each Download_Set Asset from the Drive_Endpoint to a temporary file inside the Private_Area.
2. WHEN a completed download matches the Asset's `drive_sha256` and `bytes` values, THE Acquisition_Tool SHALL move the temporary file to `research/private/clips/ARCH-###.mp4`.
3. IF the SHA-256 or byte count of a completed download differs from the Raw_Manifest values, THEN THE Acquisition_Tool SHALL move the file to a quarantine folder inside the Private_Area and record status HASH_MISMATCH with the computed values.
4. IF a download attempt ends in a Transport_Failure, THEN THE Acquisition_Tool SHALL retry the Asset up to 3 times before recording status DOWNLOAD_FAILED and moving to the next Asset.
5. WHEN acquisition reaches an Asset whose file `research/private/clips/ARCH-###.mp4` already matches the Asset's `drive_sha256` and `bytes` values, THE Acquisition_Tool SHALL skip the download of that Asset.
6. IF the free space on the volume that holds the Private_Area is less than the bytes still to download when acquisition starts, THEN THE Acquisition_Tool SHALL stop before the first download and report the shortfall in bytes.
7. IF a request to the Acquisition_Tool names an Interview_Set Asset, THEN THE Acquisition_Tool SHALL refuse the Asset and record the refusal.
8. WHEN acquisition finishes, THE Executing_Agent SHALL run `python research/tools/checkpoint.py --media research/private/clips` and store the complete output in the Run_Log.
9. WHEN the Checkpoint_Tool runs with `--media research/private/clips`, THE Checkpoint_Tool SHALL list every Verified_Clip in `hashes_rechecked`.

### Requirement 5: Raw manifest update

**User Story:** As a researcher, I want the raw manifest extended with the local results, so that one record holds both the Drive-reported metadata and the locally verified hashes.

#### Acceptance Criteria

1. WHEN local verification finishes, THE Executing_Agent SHALL append the fields `local_path`, `local_bytes`, `local_sha256`, `verified_at` (ISO 8601 with UTC offset) and `acquisition_status` after the existing fields of each Asset object in the Raw_Manifest.
2. THE Executing_Agent SHALL keep every existing key and value of the Raw_Manifest byte-identical, including the filenames that contain U+FEFF, ":" and a carriage return.
3. THE Raw_Manifest SHALL set `acquisition_status` to "verified", "HASH_MISMATCH" or "DOWNLOAD_FAILED" for each Download_Set Asset and to "not downloaded (owner exclusion)" for each Interview_Set Asset.
4. IF an Asset has no Verified_Clip, THEN THE Raw_Manifest SHALL hold null in `local_path`, `local_bytes`, `local_sha256` and `verified_at` for that Asset.
5. THE Raw_Manifest SHALL note on ARCH-046 and ARCH-047 that run RUN-2026-12-21T12:47:08.435888+00:00 rechecked both hashes from a folder outside this workspace.
6. THE Raw_Manifest SHALL gain a dataset-level summary with the verification date, the Verified_Clip count and the verified byte total.
7. WHEN the Checkpoint_Tool runs without `--record` after the Raw_Manifest update, THE Checkpoint_Tool SHALL exit with status 0.

### Requirement 6: Repeated-pour reproduction

**User Story:** As a reviewer, I want the coffee-pour comparison rerun on verified copies of all five files, so that the ARCH-053 comparison rests on a measured value instead of a visual judgement.

#### Acceptance Criteria

1. WHEN acquisition finishes with Verified_Clips for all five Pour_Cluster Assets, THE Executing_Agent SHALL run the Pour_Comparison in the Private_Environment on `research/private/clips`.
2. THE Reproducibility_Record SHALL report the Pour_Comparison output for ARCH-053 to ARCH-057 against ARCH-055, with the Run_Log run ID.
3. THE Reproducibility_Record SHALL compare each reproduced value with the 20 December value in `research/36_results_and_validation.md` (ARCH-054 0.287, ARCH-055 0, ARCH-056 5.651, ARCH-057 4.897).
4. THE Claim_Ledger SHALL gain an entry for the measured ARCH-053 difference, mapped to the Run_Log run ID.
5. THE Executing_Agent SHALL limit changes to `research/36_results_and_validation.md` to at most one dated pointer to the Reproducibility_Record.
6. IF a Pour_Cluster Asset has no Verified_Clip, THEN THE Reproducibility_Record SHALL mark the pour reproduction incomplete and name the missing Asset.

### Requirement 7: Synthetic video control

**User Story:** As the tracking analyst, I want a known free-fall clip and a deliberately wrong clip passed through encoding, decoding, tracking, calibration and scoring, so that the software part of pilot step 1 shows whether the measurement chain separates correct from altered motion.

#### Acceptance Criteria

1. THE Pilot_Chain SHALL render PILOT-KNOWN-01 as a ball falling from rest with g = 9.81 m/s² beside a drawn metre scale, with a visible release cue.
2. THE Pilot_Chain SHALL render PILOT-WRONG-01 with the scene, airborne interval and fall distance of PILOT-KNOWN-01 and a constant velocity, giving a constructed Midpoint_Error of 0.25.
3. THE Pilot_Chain SHALL encode each Synthetic_Clip with PyAV to a file inside `research/private/pilot`.
4. THE Pilot_Chain SHALL write the rendering parameters, tracks and results as text files under `research/pilot/`.
5. THE Pilot_Chain SHALL track the ball centroid automatically in the frames that PyAV decodes from each encoded file, timing each sample by the PTS of the frame.
6. THE Pilot_Chain SHALL calibrate pixels per metre from the drawn scale in the decoded frames.
7. THE Pilot_Chain SHALL score each track by the Midpoint_Error and by the g value of a quadratic least-squares fit of vertical position against time.
8. WHEN the Pilot_Chain scores PILOT-KNOWN-01, THE Pilot_Chain SHALL report a pass only if the Midpoint_Error is at most 0.02, the calibrated scale is within 1 percent of the drawn scale and the fitted g is within 5 percent of 9.81 m/s².
9. WHEN the Pilot_Chain scores PILOT-WRONG-01, THE Pilot_Chain SHALL report a pass, meaning the wrong trajectory was detected, only if the Midpoint_Error is at least 0.10.
10. THE Pilot_Report SHALL gain a dated section that reports both Synthetic_Clip results with the Run_Log run ID and labels the tolerances in criteria 8 and 9 as proposed and pending Owner approval.
11. IF a Synthetic_Clip result falls outside the tolerance for that clip, THEN THE Pilot_Report SHALL record the failure and mark the software chain not validated.
12. THE Pilot_Report SHALL keep human double-tracking, the Tracker export-to-score test, the independent ratings and the protocol freeze marked as open.

### Requirement 8: Verification script and tests

**User Story:** As a maintainer, I want the verification script to check the new records and the privacy guards without reading private media, so that each run uses only the standard library and reports the actual project state.

#### Acceptance Criteria

1. THE Verification_Script SHALL exclude every path inside the Private_Area from the inventory.
2. THE Verification_Script SHALL run the Test_Suite and the Checkpoint_Tool, calling the Checkpoint_Tool without `--media` and without `--record`.
3. THE Verification_Script SHALL keep the existing checks of 11 task rows, 10 evidence rows, unique backlog IDs and local Markdown links.
4. IF `research/private/.gitignore` lacks the line `*` or the line `!.gitignore`, THEN THE Verification_Script SHALL fail and name the missing line.
5. IF a Media_File exists under the repository root outside the Private_Area and `.git`, THEN THE Verification_Script SHALL fail and list the file path.
6. IF a New_Record is missing or states no Gate_Label, THEN THE Verification_Script SHALL fail and name the record.
7. WHEN every check passes, THE Verification_Script SHALL write the Execution_Log with a status statement derived at run time from the Raw_Manifest, the Run_Log, the pilot results under `research/pilot/` and the row counts of `data/ratings.csv` and `data/measurements.csv`.
8. THE Verification_Script, `research/tools/study.py`, the Checkpoint_Tool and the tracked tests SHALL run under the system Python 3.11.9 with the standard library only.
9. WHILE the Private_Environment packages cannot be imported, THE Test_Suite SHALL skip each test that needs those packages and state the reason.
10. THE Test_Suite SHALL include tests of `checkpoint.validate` on a tampered schedule, `checkpoint.pilot` determinism, `checkpoint.midpoint_error` with fewer than six timestamps and with non-increasing timestamps, the `checkpoint.archive` count and hash checks, the privacy guards, the preservation of every existing Raw_Manifest key and value, and the synthetic scoring arithmetic.

### Requirement 9: R04 data register and inventory

**User Story:** As a researcher, I want the R04 data register and inventory built from the existing records and the local results, so that the data gate shows what is permitted, verified and unknown.

#### Acceptance Criteria

1. THE Data_Register SHALL describe DS001 (the archive), DS-PILOT (the Synthetic_Clips), DS002 (the planned prospective clips) and the instruments and software.
2. THE Data_Register SHALL record for each entry the provider, source, version or date, access status, licence or terms, redistribution, purpose, consent or ethics, identifiers and sensitive fields, missingness, coverage, duplicates, units, known changes and owner.
3. THE Data_Register SHALL record UNKNOWN for each field that no evidence establishes.
4. THE Data_Register SHALL cite `research/R04_licences.md` for each licence and permission value already recorded there.
5. THE Executing_Agent SHALL generate the Inventory_Report by script from the Raw_Manifest, including the local fields, and `research/data/archive_screening.json`.
6. THE Inventory_Report SHALL show for each Drive folder the file count, total seconds, review-method counts and local verification status counts.
7. THE Inventory_Report SHALL identify the Pour_Cluster as one repeated coffee-pour sequence counted once.

### Requirement 10: R06 reproducibility, run log and handoff

**User Story:** As the next person on the project, I want the environment, commands, outputs and limits recorded and the handoff brought up to date, so that I can rerun each step and see what remains open.

#### Acceptance Criteria

1. THE Reproducibility_Record SHALL give the environment (Python, package and FFmpeg library versions), the exact commands, the outputs and the limits of each step that this feature runs.
2. THE Reproducibility_Record SHALL report a clean reproduction that copies `research/` without the Private_Area to a temporary folder and runs the Test_Suite and the Checkpoint_Tool in that copy.
3. THE Executing_Agent SHALL append each run of this feature to the Run_Log, keeping earlier Run_Log entries unchanged.
4. THE Run_Log SHALL record for each run the run ID, command, start time with UTC offset, base commit, inputs with SHA-256, outputs, status and errors.
5. IF the base commit cannot be read from the files under `.git`, THEN THE Run_Log SHALL record the base commit as UNKNOWN with the reason.
6. THE Handoff_File SHALL contain the sections Done, Verified (how), Not verified/open, Needs author decision, Blockers, Next command and Artifact paths.
7. THE Executing_Agent SHALL carry each existing Handoff_File statement that the records still support into the matching new section.
8. THE Handoff_File SHALL call a step verified only where a cited run ID or check supports the step.
9. THE Handoff_File SHALL list under Needs author decision the approval of DEV-001 to DEV-004, whether the Interview_Set rows stay, the proposed pilot tolerances, the Owner metadata and the venue choice.

### Requirement 11: R07 manuscript and claim ledger

**User Story:** As an author, I want the manuscript excerpt expanded into a full structure with every new claim traced, so that drafting can continue without presenting unrun results as findings.

#### Acceptance Criteria

1. THE Executing_Agent SHALL expand the Manuscript in place into the sections Introduction, Related Work, Methods, Results, Discussion, Limitations and Declarations.
2. THE Manuscript SHALL keep the text of every existing paragraph unchanged.
3. THE Manuscript SHALL mark every controlled-study result as NOT RUN.
4. THE Manuscript SHALL cite only papers registered in `research/02_paper_register.md`.
5. THE Manuscript SHALL hold placeholders under Declarations for AI use, data and code availability, ethics, funding and conflicts of interest, and author contributions.
6. THE Claim_Ledger SHALL gain an entry, numbered from C016 upward, for every new substantive claim in the Manuscript, with each entry mapped to a file or a run ID.
7. WHEN the Verification_Script runs, THE Verification_Script SHALL check that every Claim_Ledger entry from C016 upward points to an existing file or to a run ID in the Run_Manifest or the Run_Log.
8. THE Verification_Script SHALL record the results of the local link check and the claim check in the Execution_Log as the R07 build log.

### Requirement 12: R08–R09 triage and desk audit

**User Story:** As the project lead, I want a simulated triage and desk audit of the manuscript, so that reporting and rigor gaps surface before a venue is chosen.

#### Acceptance Criteria

1. THE Triage_Report SHALL classify the manuscript as a feasibility report plus a prospective protocol.
2. THE Triage_Report SHALL defer the journal-calibrated verdict because no venue has been chosen.
3. THE Triage_Report SHALL record the review severity as Standard.
4. THE Triage_Report SHALL state that the AI assistant simulated the review and that the review is not independent.
5. THE Triage_Report SHALL give the word count of each Manuscript section as computed by a script that the Triage_Report names.
6. THE Desk_Audit SHALL name the reporting standard routed for the manuscript, with the reasons for the routing.
7. THE Desk_Audit SHALL mark each item of the general rigor checklist as present, partial, missing, NA or unverified, with a locator and a repair action.
8. WHEN the Desk_Audit states a Physics Education or American Journal of Physics requirement, THE Desk_Audit SHALL cite the official page URL and the access date.
9. IF an item depends on an official page that the Executing_Agent did not consult, THEN THE Desk_Audit SHALL mark the item unverified.
10. THE Triage_Report and the Desk_Audit SHALL number new review issues from REV-05 upward.

### Requirement 13: R10–R14 checklists and record updates

**User Story:** As the Owner, I want the remaining phases recorded as blocked checklists and the project records brought up to date, so that one current set of records shows each gate and the next steps.

#### Acceptance Criteria

1. THE Blocked_Checklist SHALL hold one entry with Gate_Label BLOCKED for each of R10, R11, R12, R13 and R14.
2. THE Blocked_Checklist SHALL give for each phase the prerequisites, blocking conditions, owner, unblocking evidence and next action.
3. THE Executing_Agent SHALL give each New_Record the Gate_Label of the record's phase, with the supporting evidence, owner and next step.
4. THE Readiness_Record SHALL show in the gate table the Gate_Label of each phase from R04 to R14, consistent with the New_Records.
5. THE Context_Manifest SHALL show the current Gate_Labels of R04 to R09 and the BLOCKED state of R10 to R14.
6. THE Project_README SHALL link each New_Record, the Run_Log and each new tool.
7. THE Data_Dictionary SHALL define each new file and field, including the Raw_Manifest local fields, the Run_Log fields and the pilot track and result fields.
8. THE Task_Backlog SHALL gain tasks numbered from TASK09 upward, with the existing field set, for each Handoff_File item under Needs author decision or Not verified/open that no existing task covers.
9. THE Executing_Agent SHALL change a Task_Backlog status only when the task's `evidence_of_completion` cites the supporting artifact.

### Requirement 14: Commit, push and authorization limits

**User Story:** As the Owner, I want the work committed and pushed to the existing repository within the agreed limits, so that the GitHub copy is current and no private, unapproved or forced change reaches the remote.

#### Acceptance Criteria

1. WHEN the feature work is complete, THE Executing_Agent SHALL run the Verification_Script and start staging only after the Verification_Script passes.
2. THE Executing_Agent SHALL stage only Feature_Paths, naming each path explicitly.
3. IF a staged path lies inside the Private_Area and differs from `research/private/.gitignore`, THEN THE Executing_Agent SHALL stop before committing and report the path.
4. WHEN the Executing_Agent finds uncommitted changes that this feature did not produce, THE Executing_Agent SHALL list each such change for the Owner and leave the change unstaged until the Owner approves including the change.
5. WHEN staging satisfies criteria 2 to 4, THE Executing_Agent SHALL commit with a message whose first line summarizes the change and whose body lists the New_Records and the changed records.
6. WHEN the commit succeeds, THE Executing_Agent SHALL push the commit to `origin main` as a fast-forward push without a force option.
7. IF the permission rules deny a git command, THEN THE Executing_Agent SHALL stop and report to the Owner the exact git commands that remain to be run.
8. THE Executing_Agent SHALL issue each git operation only as a direct command that starts with `git`, without a wrapper such as `(git …)`, `& git`, `cmd /c git` or a Python subprocess.
9. THE Executing_Agent SHALL leave the Kiro permission settings unchanged.
10. IF the push is rejected because the remote is ahead or authentication fails, THEN THE Executing_Agent SHALL stop and report the rejection, leaving the local branch and the remote branch unchanged.
11. THE Executing_Agent SHALL limit network access to the Drive_Endpoint for Download_Set Assets, the Python Package Index for the Requirements_Lock packages, the official Physics Education and American Journal of Physics pages for the Desk_Audit, and the push to `origin`.
12. THE Executing_Agent SHALL leave video generation, spending, external contact, submission and public release to separate Owner authorization.
