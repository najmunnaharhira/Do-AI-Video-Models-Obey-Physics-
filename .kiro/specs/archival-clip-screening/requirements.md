# Requirements Document

## Introduction

This feature screens the 62 archival video files inventoried in `research/R04_raw_manifest.json` (dataset DS001) for eligibility in the physics study. It then continues Universal Research Prompt Pack 3 from R04 through R09 and records R10–R14 as BLOCKED checklists.

The Owner permits private analysis only (decision D006, 2026-12-11). The 13 files of the Drive folder "Interview" (ARCH-035 to ARCH-047) stay in the roster as owner exclusions and are not downloaded, decoded or viewed. The other 49 files (1,786,236,181 bytes) are downloaded into `research/private/clips/`, checked against their Drive SHA-256 values, split into shots and screened provisionally by the AI assistant from timestamped still frames. Every shot receives one eligibility tier (A, B, C or D). Screening decides eligibility only. Physical pass/fail stays with two blinded raters, and a person must confirm each AI decision before the decision counts as final.

The folders appear to hold commercial advertising edits rather than controlled physics scenes, so few or no tier A shots are expected. Archival results are conditional descriptions of these files. They cannot give a per-request yield because the original request denominator is unknown.

Constraints that shape the design:

- The existing tools `research/tools/study.py`, `verify.py` and `test_study.py` use only the Python 3.11.9 standard library and keep doing so. The video packages (imageio-ffmpeg, numpy, Pillow) are installed only in a virtual environment inside `research/private`.
- Shell commands matching `git *`, `Get-ChildItem *` and `Test-Path *` are denied on this machine. Repository metadata must be read from files.
- The prompt-pack folder is named `Prompt Pack'`, with a trailing apostrophe.
- `study.py inventory` lists only files with media extensions, so local clips need `.mp4` names. `study.py counts` rejects rows without a plain/detailed arm and one of the 11 task IDs, so archival assets stay out of `data/attempts.csv`.

Items carried to the review phase for the Owner: the owner-held model, version, prompt and date details (not yet received); whether the Human_Confirmer may also be a Blinded_Rater for archival clips; and whether shots whose only physical event is a person's body motion should count as tier C. Until the Owner decides, such shots are assigned tier C, flagged, and counted separately.

## Glossary

Roles

- **Owner**: The project owner who supplied the Drive folders and makes author decisions.
- **Executing_Agent**: The AI assistant that executes the tasks of this feature.
- **AI_Screener**: The Executing_Agent acting as provisional screener of archival shots.
- **Human_Confirmer**: A person, recorded by code, who confirms or revises each provisional screening decision. Currently unassigned.
- **Blinded_Rater**: One of the two independent raters who later score physical pass/fail and rubric dimensions under `research/25_protocol.md`.

Assets and storage

- **Asset**: One of the 62 files listed in the Raw_Manifest.
- **Asset_ID**: The stable identifier ARCH-001 to ARCH-062 assigned in the Raw_Manifest.
- **Screening_Set**: The 49 Assets ARCH-001 to ARCH-034 and ARCH-048 to ARCH-062, totalling 1,786,236,181 bytes.
- **Owner_Excluded_Set**: The 13 Assets ARCH-035 to ARCH-047 in the Drive folder titled "Interview", totalling 505,200,248 bytes.
- **Private_Area**: The folder `research/private`. The existing `research/private/.gitignore` excludes every file in the folder except that `.gitignore` from version control.
- **Verified_Clip**: A local file `research/private/clips/ARCH-###.mp4` whose locally computed SHA-256 and byte count equal the Asset's `drive_sha256` and `bytes` values.
- **Owner_Metadata_Field**: Any of model, model version, exact prompt, generation date and generation source (model output or camera footage) of an Asset.

Video concepts

- **PTS**: The native presentation timestamp of a decoded frame, in seconds.
- **Cut**: A boundary at which consecutive frames come from different source shots.
- **Shot**: The run of frames between two consecutive Cuts, or between a clip edge and a Cut. The Shot is the screening unit.
- **Shot_Group**: A set of Shots, within one Asset or across Assets, that show the same source footage.
- **Duplicated_Frame**: A decoded frame whose pixel content differs from the preceding frame by less than the documented duplicate threshold.
- **VFR_Clip**: A clip in which at least one inter-frame PTS interval differs from the clip's median interval by more than 10 percent.
- **Contact_Sheet**: A PNG or JPEG image of labelled frame tiles. An **Overview_Sheet** covers every Shot of one clip. A **Dense_Sheet** covers every decoded frame of one Shot.

Study concepts

- **Task**: One of the 11 prompt-bank events M01–M05, F01–F03 and O01–O03 in `research/21_data_or_stimulus_spec.md`.
- **Measurability_Gate**: The text in the "Measurability gate" column of a Task row.
- **Gate_Condition**: One separately checkable condition of a Measurability_Gate, as listed in the Screening_Rules.
- **Task_Outcome**: The visible state named in the "Outcome" column of a Task row, as made concrete in the Screening_Rules.
- **Physical_Event**: A visible change in position, shape or amount of a body, object, material or light pattern across at least two distinct PTS values within one Shot.
- **Event_Class**: A controlled code in the Screening_Rules that classifies the Physical_Event of a tier C Shot.
- **Rubric_Dimension**: One of persistence, shape/size, motion and conservation, as defined in `research/25_protocol.md`.
- **Tier**: The eligibility class of a Shot. **Tier A**: shows a Task event and the Task_Outcome and meets every Gate_Condition of that Task. **Tier B**: shows a Task event and the Task_Outcome, with at least one Gate_Condition not met or not verifiable. **Tier C**: qualifies for neither tier A nor tier B, shows a Physical_Event and has at least one observable Rubric_Dimension. **Tier D**: excluded, with a Reason_Code.
- **Clip_Tier**: The highest Tier among an Asset's Shots in the order A, B, C, D, or tier D with an Asset-level Reason_Code.
- **Reason_Code**: A controlled exclusion code defined in the Screening_Rules.
- **Gate_Label**: One of PASS, CONDITIONAL or BLOCKED, as defined in Prompt Pack 3 R00.
- **Gate_Record**: A block that states a phase's Gate_Label, evidence, owner, next step and unresolved decisions.
- **Outcome_Exposure**: Viewing of archival content that reveals the depicted physical outcome.
- **M01_Ratio**: The downward displacement at half the airborne duration divided by the final airborne displacement. The ratio is 0.25 for ideal free fall from rest.
- **Known_Trajectory_Clip**: A synthetic clip rendered from ideal free fall from rest with g = 9.81 m/s².
- **Wrong_Trajectory_Clip**: A synthetic clip rendered from a deliberately non-free-fall trajectory.

Tools

- **Private_Environment**: The Python 3.11.9 virtual environment inside the Private_Area that holds the video packages.
- **Requirements_Lock**: The tracked file under `research/tools` that pins the Private_Environment packages.
- **Acquisition_Tool**: The tool that downloads and verifies Screening_Set Assets.
- **Frame_Extractor**: The tool that decodes Verified_Clips, reads PTS values and technical metadata, and writes frames and Contact_Sheets.
- **Shot_Detector**: The tool that finds Cuts, forms Shots and proposes Shot_Groups.
- **Roster_Validator**: The standard-library check of the Intake_Roster, the Shot_Register and the Screening_Report counts.
- **Pilot_Chain**: The tool that renders the synthetic control clips and runs them through tracking, calibration and M01 scoring.
- **Inventory_Command**: The `inventory` mode of `research/tools/study.py`.
- **Verification_Script**: `research/tools/verify.py`.
- **Test_Suite**: The unittest tests discovered under `research/tools`.

Records (tracked outside the Private_Area unless stated)

- **Raw_Manifest**: `research/R04_raw_manifest.json`.
- **Screening_Rules**: The versioned, dated document that fixes Gate_Conditions, Task_Outcome definitions, tier rules, Event_Classes and Reason_Codes.
- **Intake_Roster**: The table with one row per Asset, kept separate from `data/attempts.csv`.
- **Shot_Register**: The table with one row per Shot.
- **Private_Notes**: Free-text screening notes stored inside the Private_Area.
- **Exposure_Log**: The table of viewing sessions of archival content.
- **Screening_Report**: The Markdown report of screening results.
- **Execution_Log**: `research/35_execution_log.md`, written by the Verification_Script.
- **Run_Manifest**: `research/R06_run_manifest.json`.
- **Handoff_File**: `research/HANDOFF.md`.
- **Project_README**: `research/README.md`.
- **Decision_Log**: `research/00_decision_log.md`.
- **Task_Backlog**: `research/R03_tasks.json`.
- **Context_Manifest**: `research/00_context_manifest.md`.
- **Readiness_Record**: `research/38_submission_readiness.md`.
- **Data_Dictionary**: `research/23_data_dictionary.md`.
- **Data_Register**, **Licence_Register**, **Inventory_Report**: `research/R04_data_register.md`, `research/R04_licences.md`, `research/R04_inventory.md`.
- **Pilot_Report**, **Deviation_Log**: `research/R05_pilot_report.md`, `research/R05_deviation_log.md`.
- **Claim_Ledger**, **Manuscript_Skeleton**: `research/R07_claim_ledger.md`, `research/R07_manuscript.md`.
- **Review_Intake**, **Triage_Report**: `research/R08_review_intake.md`, `research/R08_triage.md`.
- **Reporting_Checklist**, **Desk_Audit**: `research/R09_reporting_checklist.md`, `research/R09_desk_audit.md`.
- **Blocked_Checklists**: The R10–R14 checklists, linked from the Readiness_Record.

## Requirements

### Requirement 1: Archival scope and privacy boundary

**User Story:** As the Owner, I want archival clips handled under private-analysis-only terms, so that no clip content enters the repository or any release.

#### Acceptance Criteria

1. THE Executing_Agent SHALL treat the 62 Assets ARCH-001 to ARCH-062 in the Raw_Manifest as the complete archival roster.
2. THE Executing_Agent SHALL limit downloading, decoding, frame extraction and viewing to Assets in the Screening_Set.
3. THE Executing_Agent SHALL keep every Asset in the Owner_Excluded_Set undownloaded, undecoded and unviewed.
4. THE Executing_Agent SHALL store every clip, decoded frame, Contact_Sheet, temporary media file, Private_Notes file and the Private_Environment inside the Private_Area.
5. THE Executing_Agent SHALL describe people in every screening record, tracked or private, only with the flag "person visible".
6. THE Executing_Agent SHALL limit tracked screening records to Asset_IDs, Shot IDs, PTS values, controlled codes, flags, counts and hash values, keeping free-text content descriptions in Private_Notes.
7. IF `research/private/.gitignore` is missing or lacks the rule that excludes every file except that `.gitignore`, THEN THE Verification_Script SHALL fail and name the missing rule.
8. IF a video or image file exists under `research/` outside the Private_Area, THEN THE Verification_Script SHALL fail and list the file path.

### Requirement 2: Private tool environment

**User Story:** As a researcher, I want the video tools installed in a pinned environment inside the Private_Area, so that the system Python stays unchanged and tool versions are reproducible.

#### Acceptance Criteria

1. THE Private_Environment SHALL be a virtual environment inside the Private_Area created from Python 3.11.9.
2. THE Requirements_Lock SHALL pin imageio-ffmpeg, numpy, Pillow and every dependency of those packages to one exact version, with the SHA-256 hash of each permitted distribution file.
3. WHEN packages are installed, THE Executing_Agent SHALL install from the Requirements_Lock with hash checking enabled and with package caching disabled or confined to the Private_Area.
4. WHEN installation completes, THE Executing_Agent SHALL record the installed package versions and the version string of the FFmpeg binary bundled with imageio-ffmpeg in the Run_Manifest.
5. THE Executing_Agent SHALL leave the system-wide Python installation, the user site-packages folder and the system PATH unchanged.

### Requirement 3: Clip acquisition and integrity verification

**User Story:** As a researcher, I want each Screening_Set Asset downloaded and checked against the Drive hash, so that screening uses only files whose content matches the inventoried originals.

#### Acceptance Criteria

1. WHEN acquisition runs, THE Acquisition_Tool SHALL request each Screening_Set Asset from `https://drive.usercontent.google.com/download` with the parameters `id=<drive_id>`, `export=download` and `confirm=t`.
2. WHILE a download is in progress, THE Acquisition_Tool SHALL write the received bytes to a temporary file inside the Private_Area whose name differs from the final clip name.
3. WHEN a download completes, THE Acquisition_Tool SHALL compute the SHA-256 and byte count of the received file locally.
4. WHEN the computed SHA-256 equals the Asset's `drive_sha256` and the byte count equals the Asset's `bytes` value, THE Acquisition_Tool SHALL move the file to `research/private/clips/ARCH-###.mp4`, named by Asset_ID, and mark the Asset verified.
5. IF the computed SHA-256 or byte count differs from the Raw_Manifest value, THEN THE Acquisition_Tool SHALL keep the file outside `research/private/clips`, record the computed values and assign Reason_Code HASH_MISMATCH.
6. IF a response has an HTTP status other than 200 or 206, a content type other than `video/mp4`, or delivers no bytes for 60 seconds, THEN THE Acquisition_Tool SHALL end the attempt and record the error text.
7. IF three attempts for one Asset end without a Verified_Clip, THEN THE Acquisition_Tool SHALL assign Reason_Code DOWNLOAD_FAILED to the Asset and continue with the next Asset.
8. WHEN a Verified_Clip already exists for an Asset and the recomputed SHA-256 equals `drive_sha256`, THE Acquisition_Tool SHALL skip the download of that Asset.
9. IF an invocation names an Asset in the Owner_Excluded_Set, THEN THE Acquisition_Tool SHALL refuse that Asset and record the refusal.
10. WHEN acquisition starts, THE Acquisition_Tool SHALL check that free space on the target volume exceeds the remaining expected clip bytes plus the 10 GB extracted-image cap.
11. IF the free-space check fails, THEN THE Acquisition_Tool SHALL stop before the first download and report the shortfall in bytes.
12. WHEN acquisition finishes, THE Acquisition_Tool SHALL report the counts of verified, mismatched and failed Assets and the total verified bytes, which equal 1,786,236,181 when all 49 Assets verify.
13. WHEN re-verification runs, THE Acquisition_Tool SHALL recompute the SHA-256 of every Verified_Clip and report each clip whose hash differs from `drive_sha256`.

### Requirement 4: Verified raw manifest

**User Story:** As a researcher, I want the existing raw manifest extended with local verification results, so that one dated record separates Drive-reported metadata from locally verified hashes.

#### Acceptance Criteria

1. WHEN acquisition finishes, THE Executing_Agent SHALL update the Raw_Manifest in place, preserving every existing field and value, including original filenames that contain U+FEFF, carriage-return and ":" characters.
2. THE Raw_Manifest SHALL record for each Screening_Set Asset the local relative path, local byte count, locally computed SHA-256, acquisition status and verification timestamp with UTC offset.
3. THE Raw_Manifest SHALL record each Owner_Excluded_Set Asset with acquisition status "not downloaded (owner exclusion)" and the existing Drive metadata only.
4. THE Raw_Manifest SHALL describe `drive_sha256` and `drive_md5` as Drive-reported metadata and the local SHA-256 as locally verified.
5. IF an Asset has no Verified_Clip, THEN THE Raw_Manifest SHALL record the local SHA-256 as null together with the Asset's Reason_Code.
6. THE Raw_Manifest SHALL record the acquisition date, the verified Asset count and the verified byte total at dataset level.

### Requirement 5: Owner metadata and provenance

**User Story:** As the Owner, I want unknown generation details recorded as unknown rather than guessed, so that details supplied later can be added without contaminating the record.

#### Acceptance Criteria

1. THE Intake_Roster SHALL record every Owner_Metadata_Field of every Asset as UNKNOWN with the note "owner reports details exist, not yet supplied".
2. THE Executing_Agent SHALL take Owner_Metadata_Field values only from Owner statements, independent of clip content, on-screen text, watermarks, filenames and folder titles.
3. THE Intake_Roster SHALL keep each `reported_folder_label` value (Flow, Wan/Seedance or null) in a reported-label field separate from the model and model-version fields.
4. WHEN the Owner supplies an Owner_Metadata_Field value, THE Executing_Agent SHALL record the value with provenance "owner-reported", verification status "unverified" and the date supplied.
5. THE Handoff_File SHALL list the Owner metadata request as an open Owner input to raise at review.
6. THE Screening_Report SHALL state that every tier A, B and C assignment is conditional on Owner confirmation that the shot content is model output.

### Requirement 6: Screening rules fixed before viewing

**User Story:** As a methodologist, I want the tier rules, gate checklists and codes fixed before any archival frame is viewed, so that eligibility decisions cannot drift toward clips that look good.

#### Acceptance Criteria

1. THE Executing_Agent SHALL write version 1 of the Screening_Rules, dated with a UTC-offset timestamp, before the first archival viewing session.
2. THE Screening_Rules SHALL split the Measurability_Gate of each of the 11 Tasks into Gate_Conditions that cite the source text in `research/21_data_or_stimulus_spec.md`.
3. THE Screening_Rules SHALL state for each Gate_Condition whether still-frame inspection can establish the condition.
4. THE Screening_Rules SHALL define for each Task the visible state that counts as the Task_Outcome.
5. THE Screening_Rules SHALL define the tier rules, Event_Class codes and Reason_Codes used in the Intake_Roster and the Shot_Register.
6. THE Exposure_Log SHALL show that the first archival viewing session started after the timestamp of Screening_Rules version 1.
7. IF the Screening_Rules change after archival viewing starts, THEN THE Executing_Agent SHALL issue a new Screening_Rules version, keep the earlier versions and record the date, reason and affected Shots in the Deviation_Log.

### Requirement 7: Frame decoding, timestamps and contact sheets

**User Story:** As the AI_Screener, I want timestamped frames and contact sheets for every Shot, so that event visibility can be judged from still images using native timing.

#### Acceptance Criteria

1. THE Frame_Extractor SHALL open Verified_Clips read-only and write outputs only inside the Private_Area.
2. THE Frame_Extractor SHALL take the time of each frame from the native PTS of the decoded stream.
3. THE Frame_Extractor SHALL record for each Verified_Clip the codec, width, height, duration, nominal frame rate and decoded frame count.
4. WHEN at least one inter-frame PTS interval in a clip differs from the clip's median interval by more than 10 percent, THE Frame_Extractor SHALL flag the clip as a VFR_Clip.
5. WHEN a decoded frame meets the Duplicated_Frame definition, THE Frame_Extractor SHALL flag the frame as a Duplicated_Frame.
6. THE Frame_Extractor SHALL produce Overview_Sheets for each Verified_Clip that show the first, middle and last frame of every Shot.
7. WHEN the AI_Screener marks a Shot as a tier A or tier B candidate, THE Frame_Extractor SHALL produce Dense_Sheets containing every decoded frame of the Shot.
8. THE Frame_Extractor SHALL label each Contact_Sheet tile with the Asset_ID, the Shot ID, the PTS to three decimal places and, where applicable, a Duplicated_Frame marker.
9. THE Frame_Extractor SHALL write each Contact_Sheet as a file of at most 10 MB that holds no more than the documented maximum tile count.
10. IF writing an image would raise total extracted-image storage above 10 GB, THEN THE Frame_Extractor SHALL stop and report the storage total.
11. IF a Verified_Clip cannot be decoded, THEN THE Frame_Extractor SHALL record Reason_Code DECODE_FAILED and the decoder error text for the Asset.

### Requirement 8: Shot segmentation and repeated footage

**User Story:** As a researcher, I want clips split at cuts and repeated footage linked, so that the Shot is the screening unit and re-used footage counts once.

#### Acceptance Criteria

1. THE Shot_Detector SHALL divide each Verified_Clip into Shots at detected Cuts and record each Shot's start PTS, end PTS and frame count.
2. THE Shot_Detector SHALL give each Shot a stable ID formed from the Asset_ID and a zero-padded sequence number.
3. IF a Shot boundary cannot be placed at a single frame, THEN THE Shot_Detector SHALL flag the boundary as uncertain for human review.
4. THE Shot_Detector SHALL record the detection method, parameters and code version in the Run_Manifest.
5. WHEN Shots within one Asset or across Assets match under the documented similarity measure, THE Shot_Detector SHALL propose one Shot_Group ID for those Shots.
6. THE Shot_Register SHALL mark each Shot_Group link as provisional until the Human_Confirmer confirms the link.
7. THE Screening_Report SHALL count each Shot_Group once when reporting independent candidate observations.

### Requirement 9: Tier assignment

**User Story:** As a researcher, I want every Shot assigned exactly one Tier under fixed rules, so that usable material is reported by strength of evidence.

#### Acceptance Criteria

1. THE AI_Screener SHALL assign exactly one Tier to every Shot of every Verified_Clip.
2. THE AI_Screener SHALL assign tier A to a Shot that shows a Task event and the Task_Outcome and meets every Gate_Condition of that Task.
3. THE AI_Screener SHALL assign tier B to a Shot that shows a Task event and the Task_Outcome and has at least one Gate_Condition recorded as not met or not verifiable.
4. THE AI_Screener SHALL assign tier C to a Shot that qualifies for neither tier A nor tier B, shows a Physical_Event and has at least one observable Rubric_Dimension.
5. THE AI_Screener SHALL assign tier D with one primary Reason_Code to a Shot that qualifies for none of tiers A, B and C.
6. WHEN a Shot shows the events of more than one Task, THE AI_Screener SHALL evaluate each matched Task and assign the highest resulting Tier in the order A, B, C, D.
7. THE AI_Screener SHALL record each Gate_Condition of a matched Task as met, not met or not verifiable, citing the PTS values of the supporting frames.
8. IF a Gate_Condition requires measurement beyond still-frame inspection, THEN THE AI_Screener SHALL record the condition as not verifiable.
9. THE AI_Screener SHALL record the Event_Class and the observable Rubric_Dimensions of each tier C Shot.
10. THE AI_Screener SHALL flag each tier C Shot whose only Physical_Event is motion of a person's body.
11. THE AI_Screener SHALL base each Tier on event type and observability, independent of whether the depicted physics appears correct.
12. THE Intake_Roster SHALL set each screened Asset's Clip_Tier to the highest Tier among the Asset's Shots and list the Shot IDs that hold that Tier.

### Requirement 10: Exclusion reason codes

**User Story:** As a reviewer, I want every exclusion to carry a defined code, so that excluded material can be audited and counted.

#### Acceptance Criteria

1. THE Screening_Rules SHALL define the Asset-level Reason_Codes OWNER_EXCLUDED_RIGHTS_PRIVACY, DOWNLOAD_FAILED, HASH_MISMATCH, DECODE_FAILED and NO_QUALIFYING_SHOT.
2. THE Screening_Rules SHALL define the Shot-level Reason_Codes NO_PHYSICAL_EVENT, EVENT_NOT_OBSERVABLE and OVERLAY_OBSCURES_EVENT.
3. THE Intake_Roster SHALL assign Clip_Tier D with Reason_Code OWNER_EXCLUDED_RIGHTS_PRIVACY to each Asset from ARCH-035 to ARCH-047.
4. THE Intake_Roster and the Shot_Register SHALL give every tier D record exactly one primary Reason_Code defined in the Screening_Rules.
5. IF a tier D record lacks a Reason_Code or uses a code undefined in the Screening_Rules, THEN THE Roster_Validator SHALL fail and report the record ID.
6. WHEN a new Reason_Code is needed, THE Executing_Agent SHALL add the code and the code's definition in a new Screening_Rules version before the first use of the code.

### Requirement 11: Provisional AI screening and human confirmation

**User Story:** As the Owner, I want AI screening labelled provisional until a person confirms each decision, so that no unchecked AI judgement enters the study.

#### Acceptance Criteria

1. THE Shot_Register SHALL record each AI_Screener Tier with status "provisional (AI)".
2. THE Shot_Register SHALL hold, for each Shot, fields for the Human_Confirmer code, the confirmed Tier, the confirmed Reason_Code and the confirmation date.
3. WHEN the Human_Confirmer changes a Tier or Reason_Code, THE Shot_Register SHALL keep the AI_Screener values beside the confirmed values.
4. THE Screening_Report SHALL report provisional counts and human-confirmed counts in separate columns.
5. THE AI_Screener SHALL restrict screening records to eligibility fields, leaving physical pass/fail and rubric scores to the two Blinded_Raters.
6. THE Screening_Report SHALL state that the AI_Screener worked from still frames at the listed PTS values and that events between sampled frames can be missed.
7. THE Handoff_File SHALL give the Human_Confirmer the file paths and steps for reviewing each provisional Shot record.

### Requirement 12: Outcome exposure documentation

**User Story:** As a methodologist, I want every viewing of archival content logged, so that outcome exposure before any protocol freeze is disclosed.

#### Acceptance Criteria

1. THE Exposure_Log SHALL record for each viewing session the viewer code, role, start and end time with UTC offset, Asset_IDs, material type and purpose.
2. THE Exposure_Log SHALL identify AI_Screener sessions as processing of archival frames by the AI assistant's model service.
3. THE Exposure_Log SHALL contain zero viewing sessions for Assets in the Owner_Excluded_Set.
4. THE Deviation_Log SHALL record that archival outcomes were viewed before any protocol freeze and that archival-cohort analyses are therefore exploratory.
5. THE Handoff_File SHALL list as an author decision whether the Human_Confirmer may also serve as one of the two Blinded_Raters for archival clips.

### Requirement 13: Intake roster, shot register and data dictionary

**User Story:** As an analyst, I want archival assets kept in a documented intake roster separate from the attempts ledger, so that the ledger's count checks stay valid.

#### Acceptance Criteria

1. THE Intake_Roster SHALL contain exactly one row for each Asset_ID from ARCH-001 to ARCH-062.
2. THE Intake_Roster SHALL record the cohort "archival" for every Asset.
3. THE Shot_Register SHALL contain exactly one row for each Shot of every Verified_Clip.
4. THE Executing_Agent SHALL keep `data/attempts.csv`, `data/ratings.csv` and `data/measurements.csv` unchanged.
5. THE Data_Dictionary SHALL define every field and code of the Intake_Roster, the Shot_Register and the Exposure_Log.
6. THE Data_Dictionary SHALL state that an archival Asset enters `data/attempts.csv` only after the Owner supplies the Asset's request history and the author approves the mapping.
7. THE Roster_Validator SHALL check that Intake_Roster Asset_IDs are complete and unique, that every Shot belongs to a Verified_Clip, and that every Clip_Tier equals the highest Tier among the Asset's Shots.

### Requirement 14: Screening report

**User Story:** As the Owner, I want a report showing which clips are usable at each tier, so that I can see what the 62 videos offer the physics study and what the videos cannot support.

#### Acceptance Criteria

1. THE Screening_Report SHALL list the Asset_IDs at each Clip_Tier A, B, C and D.
2. THE Screening_Report SHALL report tier A, B, C and D counts separately at Shot_Group, Shot and Asset level.
3. THE Screening_Report SHALL report tier A and tier B counts by Task and tier C counts by Event_Class.
4. THE Screening_Report SHALL report tier D counts by Reason_Code.
5. THE Screening_Report SHALL report tier C Shots flagged as person-only motion as a separate count.
6. THE Screening_Report SHALL state that the counts describe the 49 screened files conditionally and give no per-request yield, because the original request denominator is unknown.
7. THE Screening_Report SHALL state the Screening_Rules version and the dates of screening.
8. THE Executing_Agent SHALL generate every count in the Screening_Report by script from the Intake_Roster and the Shot_Register.
9. IF a Screening_Report count differs from the count recomputed from the Intake_Roster and the Shot_Register, THEN THE Verification_Script SHALL fail and name the count.

### Requirement 15: Verification script and execution log

**User Story:** As a maintainer, I want the verification script kept away from private media and its log statement kept accurate, so that each run stays fast, writes no private inventory into tracked files and describes the actual project state.

#### Acceptance Criteria

1. THE Verification_Script SHALL exclude every path inside the Private_Area from the inventory written to the Execution_Log.
2. THE Verification_Script SHALL complete without hashing or decoding any file inside the Private_Area.
3. WHEN the Verification_Script writes the Execution_Log, THE Verification_Script SHALL derive the statement of screening, measurement and rating status from the Shot_Register, `data/measurements.csv` and `data/ratings.csv` at run time.
4. THE Verification_Script, the Inventory_Command and the Roster_Validator SHALL run under the system Python 3.11.9 with the standard library only.
5. WHERE the Verification_Script runs under the Private_Environment interpreter, THE Test_Suite SHALL run the tests that depend on Private_Environment packages.
6. WHILE Private_Environment packages are unavailable, THE Test_Suite SHALL skip the dependent tests with a stated reason that appears in the Execution_Log.
7. THE Verification_Script SHALL keep the existing checks of ten evidence rows, eleven task rows, local Markdown links and unique backlog IDs.
8. WHEN the Inventory_Command runs without an exclusion argument, THE Inventory_Command SHALL produce the current output columns and rows.
9. THE Verification_Script SHALL run the Roster_Validator and fail when the Roster_Validator reports an error.
10. THE Verification_Script SHALL write the Execution_Log only after every check passes.

### Requirement 16: R04 data register, licences and inventory

**User Story:** As a researcher, I want the R04 records completed from verified files and recorded permissions, so that the data gate shows what is permitted, verified and unknown.

#### Acceptance Criteria

1. THE Data_Register SHALL record for DS001, the synthetic pilot-control dataset and each software tool the provider, source, version or date, access status, licence or terms, redistribution permission, intended purpose, consent or ethics restrictions, identifiers, sensitive fields, missingness, coverage, duplicates, units and owner.
2. THE Data_Register SHALL mark as UNKNOWN each field that no evidence establishes.
3. THE Data_Register SHALL give the Acquisition_Tool command line as the reproducible acquisition instruction.
4. THE Data_Register SHALL identify the DS001 snapshot by the locally verified SHA-256 values and the acquisition date, noting that a Drive file ID can later point to changed content.
5. THE Licence_Register SHALL record the archival permission as owner-reported private analysis only under D006, with redistribution and release rights UNKNOWN.
6. THE Licence_Register SHALL record each installed package's licence as stated in the package's installed metadata, marking the licence unverified where the metadata states none.
7. THE Licence_Register SHALL record generator provider terms as UNKNOWN while the model fields remain UNKNOWN.
8. THE Inventory_Report SHALL report for each Verified_Clip the byte count, hash-match status, codec, resolution, duration, nominal frame rate, decoded frame count, VFR_Clip flag and Shot count.
9. THE Inventory_Report SHALL report coverage by Drive folder, proposed Shot_Groups that span Assets, and missing Owner_Metadata_Fields.
10. THE Data_Register SHALL end with a Gate_Record for R04.
11. IF the ethics determination or the release rights are unrecorded, THEN THE R04 Gate_Record SHALL carry Gate_Label CONDITIONAL or BLOCKED.

### Requirement 17: R05 synthetic measurement-chain check

**User Story:** As the tracking analyst, I want a known free-fall clip and a deliberately wrong clip run through tracking, calibration and scoring, so that the chain is shown to separate compliant from altered motion before any model clip is measured.

#### Acceptance Criteria

1. THE Pilot_Chain SHALL render a Known_Trajectory_Clip of a ball released from rest beside a drawn scale of known pixels per metre.
2. THE Pilot_Chain SHALL render a Wrong_Trajectory_Clip of the same scene whose constructed M01_Ratio differs from 0.25 by at least 0.1.
3. THE Pilot_Chain SHALL read all rendering parameters from a tracked file and write the encoded clips inside the Private_Area.
4. WHEN the Pilot_Chain renders a clip twice from the same parameters, THE Pilot_Chain SHALL produce identical frame arrays before encoding.
5. THE Pilot_Chain SHALL track the ball in frames decoded from the encoded clip file.
6. THE Pilot_Chain SHALL take each sample time from the decoded native PTS.
7. THE Pilot_Chain SHALL score positions from a position-time table with documented columns, so that a Tracker export can replace the automated track.
8. THE Pilot_Chain SHALL interpolate the position at half the airborne duration only between the two adjacent valid samples that bracket that instant.
9. IF the airborne interval contains fewer than six distinct PTS values, THEN THE Pilot_Chain SHALL report the clip unmeasurable and compute no M01_Ratio.
10. WHEN the Pilot_Chain scores the Known_Trajectory_Clip, THE Pilot_Chain SHALL report an M01_Ratio within 0.02 of 0.25, a calibration scale within 1 percent of the drawn value and a fitted acceleration within 5 percent of 9.81 m/s².
11. WHEN the Pilot_Chain scores the Wrong_Trajectory_Clip, THE Pilot_Chain SHALL report an M01_Ratio within 0.02 of the constructed value.
12. THE Pilot_Chain SHALL label every synthetic record with cohort "pilot control" and store the results apart from `data/measurements.csv`.
13. IF a synthetic result falls outside the stated tolerance, THEN THE Pilot_Report SHALL record the failure and mark the chain not validated.

### Requirement 18: R05 pilot report, deviation log and freeze status

**User Story:** As the project lead, I want pilot and deviation records prepared with explicit placeholders, so that the human pilot and the protocol freeze can proceed after approval without rewriting history.

#### Acceptance Criteria

1. THE Pilot_Report SHALL report the synthetic chain results from logged runs, citing RUN-IDs.
2. THE Pilot_Report SHALL mark the human double-tracking pilot, the blinded rubric pilot and the Tracker-based chain test as NOT RUN.
3. THE Pilot_Report SHALL label every proposed tolerance, minimum visible interval and pilot success criterion as proposed and pending author approval.
4. THE Deviation_Log SHALL record each deviation from `research/25_protocol.md` that actually occurred, with date, protocol locator, description, reason, consequence and approver.
5. WHILE a deviation awaits author approval, THE Deviation_Log SHALL show the approver of that deviation as UNASSIGNED.
6. THE Pilot_Report SHALL end with a Gate_Record for R05 stating that the protocol freeze has not occurred and requires author approval.
7. THE Executing_Agent SHALL keep `research/25_protocol.md` and `research/26_analysis_plan.md` in unfrozen draft status.

### Requirement 19: R06 run manifest and handoff

**User Story:** As the next person to pick up the project, I want a run manifest and a handoff file, so that I can see what ran, what was verified and what needs a decision.

#### Acceptance Criteria

1. THE Run_Manifest SHALL record each executed command with RUN-ID, command line, start timestamp with UTC offset, repository commit identifier, input hashes, output paths, status, errors and metrics.
2. IF the commit identifier cannot be read from the local repository metadata files, THEN THE Run_Manifest SHALL record the commit identifier as UNKNOWN with the reason.
3. THE Run_Manifest SHALL keep the record of each failed run with the error text.
4. THE Run_Manifest SHALL label each run as archival-exploratory, pilot-control or software-verification.
5. THE Run_Manifest SHALL record outputs inside the Private_Area by relative path and summary count.
6. THE Handoff_File SHALL be dated and contain the sections Done, Verified (how), Not verified/open, Needs author decision, Blockers, Next command and Artifact paths.
7. THE Handoff_File SHALL call a step verified only where a cited RUN-ID or check supports the claim.
8. THE Project_README SHALL link to the Handoff_File and keep handoff details only in the Handoff_File.

### Requirement 20: R07 claim ledger and manuscript skeleton

**User Story:** As an author, I want a manuscript skeleton and claim ledger built from actual records, so that drafting can start without presenting unrun results as findings.

#### Acceptance Criteria

1. THE Manuscript_Skeleton SHALL contain the sections Introduction, Related Work, Methods, Results, Discussion, Limitations and Declarations.
2. THE Manuscript_Skeleton SHALL mark every planned result, figure and table as NOT RUN.
3. THE Manuscript_Skeleton SHALL limit the title and abstract to the research question and design.
4. THE Manuscript_Skeleton SHALL describe archival screening as provisional eligibility screening and take every screening count from the Screening_Report.
5. THE Manuscript_Skeleton SHALL cite only papers registered in `research/02_paper_register.md`, using the registered IDs.
6. THE Manuscript_Skeleton SHALL include an AI-use disclosure placeholder that covers AI-assisted screening and drafting, pending author wording.
7. THE Claim_Ledger SHALL map each substantive claim in the Manuscript_Skeleton to a paper locator, a run output or a project record.
8. THE Claim_Ledger SHALL reuse IDs C001 to C010 for claims already in the evidence matrix and give new claims IDs that duplicate no existing ID.
9. THE Claim_Ledger SHALL label each claim as planned, observed, verified, inferred or inaccessible.
10. THE Claim_Ledger SHALL end with a Gate_Record for R07.

### Requirement 21: R08–R09 design-readiness review

**User Story:** As the project lead, I want a simulated design-readiness review of the protocol, so that design gaps surface before any freeze.

#### Acceptance Criteria

1. THE Review_Intake SHALL identify the reviewed material as a study protocol without a results manuscript and list each document read.
2. THE Review_Intake SHALL record the target journal as UNKNOWN, the severity as Standard and each other missing input as UNKNOWN.
3. THE Review_Intake SHALL state that the AI assistant that drafted the reviewed artifacts also performed the review, so the review is not independent.
4. THE Triage_Report SHALL review the design readiness of `research/25_protocol.md`, `research/26_analysis_plan.md` and `research/21_data_or_stimulus_spec.md`, giving each finding a location, evidence, consequence, action and severity.
5. THE Triage_Report SHALL treat absent planned results as expected for a protocol and limit findings to design readiness.
6. THE Triage_Report SHALL defer any journal-calibrated verdict until the author selects a venue.
7. THE Reporting_Checklist SHALL mark each item present, partial, missing, not applicable or unverified, with a locator and a repair action.
8. WHERE an official source for a reporting standard or venue rule is consulted, THE Desk_Audit SHALL record the URL and the access date.
9. IF a reporting-standard version or venue rule is not checked against an official source, THEN THE Desk_Audit SHALL mark the item unverified.
10. THE Desk_Audit SHALL end with a Gate_Record for R08–R09.

### Requirement 22: R10–R14 blocked checklists

**User Story:** As the project lead, I want each remaining phase recorded as a blocked checklist, so that the path to review and submission is visible without simulated outputs.

#### Acceptance Criteria

1. THE Blocked_Checklists SHALL contain one checklist for each of R10, R11, R12, R13 and R14 with Gate_Label BLOCKED.
2. THE Blocked_Checklists SHALL list for each phase the prerequisite inputs, blocking conditions, owner (UNASSIGNED where unknown), unblocking evidence and next action.
3. THE Blocked_Checklists SHALL limit each phase entry to checklist items, leaving reviewer reports, response letters, re-reviews and submission packages unwritten.
4. THE Readiness_Record SHALL link to the Blocked_Checklists and show the current Gate_Label of each phase from R04 to R14.

### Requirement 23: Project record updates

**User Story:** As the Owner, I want the existing project records updated in place, so that one current set of records describes the project.

#### Acceptance Criteria

1. THE Decision_Log SHALL gain entry D006, dated 2026-12-11, recording that private analysis is permitted, the Interview folder is excluded, Owner metadata is pending, results are reported by tier and scope runs through R09, with entries D001 to D005 unchanged.
2. THE Task_Backlog SHALL change a task status only when the task's `evidence_of_completion` links the supporting artifact.
3. THE Task_Backlog SHALL gain tasks, with the existing field set and unique IDs, for human confirmation of screening, Owner metadata supply and each author decision listed in the Handoff_File.
4. THE Context_Manifest SHALL show the current state of R04 to R09 and the BLOCKED state of R10 to R14.
5. THE Project_README SHALL list each new artifact in the artifact index.
6. WHEN an existing artifact already covers a topic, THE Executing_Agent SHALL update that artifact instead of creating a duplicate.

### Requirement 24: Authorization boundaries

**User Story:** As the Owner, I want the work to stop at every action that needs my approval, so that nothing is generated, bought, sent, submitted or released without my consent.

#### Acceptance Criteria

1. THE Executing_Agent SHALL limit network access to the Drive download endpoint for Screening_Set Assets, the Python package index for Requirements_Lock packages, and public official pages consulted for R09.
2. THE Executing_Agent SHALL leave video generation, purchases, external contact, submission and public release for explicit author authorization outside this feature.
3. THE Executing_Agent SHALL leave version-control commits and pushes to the Owner.
4. WHEN a step requires author approval, THE Executing_Agent SHALL leave the step unexecuted and list the step under "Needs author decision" in the Handoff_File.
5. THE Executing_Agent SHALL record each value that no evidence supports as UNKNOWN, NOT RUN or pending.
