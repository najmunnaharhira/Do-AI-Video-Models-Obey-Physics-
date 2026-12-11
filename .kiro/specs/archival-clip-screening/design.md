# Design Document: Archival Clip Screening

## Overview

This feature screens the archival dataset DS001 for eligibility in the physics study and continues Prompt Pack 3 from R04 to R09, with R10–R14 recorded as BLOCKED checklists. Of the 62 Assets in `research/R04_raw_manifest.json`, the 49 Screening_Set Assets are downloaded, hash-verified, decoded, split into Shots and screened from labelled still frames. The 13 Owner_Excluded_Set Assets (ARCH-035 to ARCH-047, Drive folder "Interview") stay in every roster as tier D with OWNER_EXCLUDED_RIGHTS_PRIVACY and are never requested, decoded or viewed.

The question "which clips can we use" is answered by the generated Screening_Report, `research/archival/screening_report.md`. It lists Asset_IDs by Clip_Tier and gives Shot, Shot_Group and Asset counts, with provisional (AI) and human-confirmed counts in separate columns. Tiers describe eligibility only. Nothing in this feature scores physical pass/fail.

All code is Python 3.11.9. Commands in this document run with `research` as the working directory. `python` is the system interpreter. `VPY` stands for `private\venv\Scripts\python.exe`, the Private_Environment interpreter. Every subprocess call passes an argument list (never `shell=True`), so paths with spaces and the apostrophe in `Prompt Pack'` need no quoting.

### Design decisions

| Decision | Reason |
|---|---|
| Decision logic (ffmpeg text parsing, VFR, duplicate and cut rules, shot partition, grouping, sheet planning, image budget, tier derivation, validation, report counts, M01 scoring) lives in standard-library modules. Only pixel work (decode, resize, hash, draw, render, track) needs the venv. | `verify.py` runs under the system Python, so most rules stay testable there. |
| Acquisition uses `urllib` and `hashlib` only. | Downloading and hashing need no third-party package. |
| Tracked records hold only IDs, PTS values, controlled codes, flags, counts and hashes. Media, tiles, sheets, per-frame statistics and free-text notes stay in `research/private`. | Privacy boundary of Requirement 1. The existing `research/private/.gitignore` already ignores the folder. |
| The AI_Screener writes one JSON decision file per Asset. `roster.py build` validates the files and generates the Shot_Register, the evidence table and the Intake_Roster. | A small JSON file is less error-prone to write than a wide CSV row. Tier rules are checked at build time, and every count can be regenerated. |
| Screening_Rules v1 and `segmentation_params.json` are written before acquisition. The rules carry an `Issued:` timestamp and the parameter file's SHA-256. `exposure.py start` refuses a viewing session that would start before that timestamp. | Rules and segmentation cannot drift after outcomes are seen (Requirement 6). |
| The AI_Screener sees only JPEG Contact_Sheets with burned-in labels, opened with its file-read tool inside logged sessions. | The agent cannot watch video. Labels tie each observation to Asset_ID, Shot ID and PTS. |
| No shell command matching `git *`, `Get-ChildItem *` or `Test-Path *` is used. The commit identifier is read from `.git` files; directory listings use `os.walk`. | Those commands are denied on this machine, and commits stay with the Owner. |

## Architecture

### Data flow

```mermaid
flowchart TD
  RULES["archival/screening_rules_v1.md + segmentation_params.json"] --> EXP["exposure.py session gate"]
  MAN["R04_raw_manifest.json"] --> ACQ["acquire.py (stdlib)"]
  ACQ -->|"verified ARCH-###.mp4"| CLIPS[("private/clips")]
  ACQ -->|"local hashes, status"| MAN
  CLIPS --> FX["frames.py extract (venv)"]
  FX --> CM["archival/clip_metadata.csv"]
  FX --> FS[("private/frames: frames.csv, tiles")]
  FS --> SD["shots.py detect + group (stdlib)"]
  SD --> SDC["archival/shots_detected.csv"]
  SDC --> OV["frames.py overview / dense (venv)"]
  OV --> SH[("private/sheets")]
  OV --> SI["archival/sheet_index.csv"]
  EXP --> EL["archival/exposure_log.csv"]
  SH -->|"viewed only inside logged sessions"| DEC["archival/decisions/ARCH-###.json"]
  DEC --> BLD["roster.py build (stdlib)"]
  SDC --> BLD
  CM --> BLD
  MAN --> BLD
  CONF["archival/confirmations.csv"] --> BLD
  OWN["archival/owner_metadata.csv"] --> BLD
  BLD --> REG["shot_register.csv + screening_evidence.csv"]
  BLD --> ROS["intake_roster.csv"]
  REG --> REP["roster.py report: screening_report.md, R04_inventory.md"]
  ROS --> REP
  VER["verify.py (stdlib)"] -->|"validate, recompute counts"| REP
  PIL["pilot.py (venv) + m01.py (stdlib)"] --> PT["pilot/: tracks, results"]
  PIL --> PC[("private/pilot")]
```

### Modules

All modules live in `research/tools` and are tracked. "stdlib" modules import only the standard library and other stdlib modules in this table. `test_stdlib_only.py` enforces that with `ast`.

| Module | Interpreter | Purpose |
|---|---|---|
| `study.py` (changed) | stdlib | `inventory` gains an optional `--exclude REL` argument. `counts` is unchanged. |
| `verify.py` (changed) | stdlib | Adds privacy guards, the Roster_Validator, report count checks, a derived status sentence and document structure checks. |
| `guards.py` (new) | stdlib | Functions called by `verify.py`: `.gitignore` rule check, media-outside-private scan, status sentence, skip-reason parsing. Importable by tests. |
| `archival_common.py` | stdlib | Asset sets, paths, manifest load/save with preservation check, CSV schema I/O, timestamps, commit reader, `RunRecorder`. |
| `acquire.py` | stdlib | Acquisition_Tool. |
| `video_logic.py` | stdlib | Parsing of ffmpeg probe and `showinfo` text, VFR and duplicate rules, cut rule, shot partition, Shot_Group matching, sheet planning and labels, `ImageBudget`. |
| `shots.py` | stdlib | Shot_Detector command line over the per-frame statistics written by `frames.py`. |
| `m01.py` | stdlib | Position-time table reader, M01 scoring, quadratic fit. |
| `exposure.py` | stdlib | Exposure_Log sessions with the rules-before-viewing gate. |
| `roster.py` | stdlib | `build`, Roster_Validator (`validate`), Screening_Report and Inventory_Report generation, `check_report`. |
| `runlog.py` | stdlib | Wraps an external command (for example a `verify.py` run) as a Run_Manifest record. |
| `setup_private_env.py` | stdlib | Creates the venv, writes or uses the Requirements_Lock, installs with hashes, records versions. |
| `frames.py` | venv only | Frame_Extractor: ffmpeg probe and decode, tiles, per-frame statistics, Contact_Sheets, stills. |
| `pilot.py` | venv only | Pilot_Chain: render, encode, decode, track, calibrate. Scoring is delegated to `m01.py`. |
| `requirements-private.lock` | data | Requirements_Lock. |

The venv-only modules import numpy, Pillow and imageio_ffmpeg at module level. No stdlib module imports them.

### File layout

```text
research/
  archival/                     tracked screening records (IDs, PTS, codes, flags, counts, hashes)
    screening_rules_v1.md       Screening_Rules; later versions are added as _v2.md, _v3.md, earlier ones kept
    segmentation_params.json    detection, duplicate, grouping and sheet parameters (hash cited in the rules)
    clip_metadata.csv           generated by frames.py extract
    shots_detected.csv          generated by shots.py
    sheet_index.csv             appended by frames.py overview/dense
    decisions/ARCH-###.json     AI_Screener input, one file per screened Asset
    confirmations.csv           Human_Confirmer input (header only until confirmation starts)
    owner_metadata.csv          Owner-supplied values (header only now)
    exposure_log.csv            appended by exposure.py
    shot_register.csv           generated by roster.py build (Shot_Register)
    screening_evidence.csv      generated by roster.py build
    intake_roster.csv           generated by roster.py build (Intake_Roster)
    screening_report.md         generated by roster.py report (Screening_Report)
  pilot/                        tracked synthetic-control records
    pilot_params.json           rendering parameters
    pilot_results.csv
    tracks/PILOT-KNOWN-01.csv, tracks/PILOT-WRONG-01.csv
  R04_raw_manifest.json (updated), R04_data_register.md, R04_licences.md, R04_inventory.md
  R05_pilot_report.md, R05_deviation_log.md, R06_run_manifest.json, HANDOFF.md
  R07_claim_ledger.md, R07_manuscript.md, R08_review_intake.md, R08_triage.md
  R09_reporting_checklist.md, R09_desk_audit.md, R10_R14_blocked_checklists.md
  private/                      ignored by .gitignore ("*" and "!.gitignore")
    venv/                       Private_Environment (includes the FFmpeg binary shipped by imageio-ffmpeg)
    tmp/                        .part downloads, pip TMP/TEMP, scratch
    quarantine/                 completed downloads that failed the hash or size check
    clips/ARCH-###.mp4          Verified_Clips
    frames/ARCH-###/frames.csv  per-frame PTS and statistics
    frames/ARCH-###/tiles/      one JPEG tile per decoded frame (f00000.jpg ...)
    frames/ARCH-###/stills/     on-demand larger stills
    sheets/ARCH-###/            Overview_Sheets (ARCH-###-OV01.jpg) and Dense_Sheets (ARCH-###-S###-D01.jpg)
    pilot/RUN-####/             encoded synthetic clips
    notes/ARCH-###.md           Private_Notes
```

### Order of operations

| Step | Action | Condition for the next step |
|---|---|---|
| 0 | Preflight run (`software-verification`): Python is 3.11.9, the `.gitignore` rule is present, SHA-256 of `data/attempts.csv`, `ratings.csv` and `measurements.csv` recorded. Append D006 to the Decision_Log. | Preflight succeeded. |
| 1 | Write `archival/screening_rules_v1.md` and `archival/segmentation_params.json`. | `roster.py validate --rules-only` parses the rules: `Issued:` has a UTC offset, the cited parameter hash matches, all code tables parse. |
| 2 | `python tools\setup_private_env.py install` | Hash-checked install succeeded; package and FFmpeg versions recorded. |
| 3 | `VPY tools\pilot.py run` | The decode check passed (frame count and PTS). A tolerance miss marks the chain not validated but does not block screening, because screening uses no measurement. |
| 4 | `python tools\acquire.py download`, then `python tools\acquire.py reverify` | Raw_Manifest updated and round-trip checked. |
| 5 | `VPY tools\frames.py extract`, `python tools\shots.py detect`, `python tools\shots.py group`, `VPY tools\frames.py overview`. Nobody opens an image in this step. | Every Verified_Clip has metadata, shots and Overview_Sheets, or a DECODE_FAILED record. |
| 6 | Screening sessions, one Asset at a time. This is the only step in which archival content is viewed. | Each session was opened by `exposure.py start` and closed by `exposure.py end`. |
| 7 | `python tools\roster.py build`, `validate`, `report`, `inventory-report` | Validator passes. |
| 8 | R04 registers, R05 pilot report and deviation log, R06 handoff, R07, R08–R09, R10–R14 checklists, in-place record updates. | Document structure checks pass. |
| 9 | `python tools\runlog.py --label software-verification -- VPY tools\verify.py`, then the same with `python` | Both pass. The system-Python run goes last, so the Execution_Log shows the venv-only skip reasons. |

The rules-before-viewing condition (Requirement 6.1, 6.6) is enforced three times. `exposure.py start` refuses to open a session unless a rules version with a parseable `Issued:` timestamp earlier than the current time exists. The Roster_Validator fails if the earliest Exposure_Log start is not later than the v1 timestamp. The Run_Manifest shows the rules file hash recorded in step 1 before any `exposure.py` run.

## Components and Interfaces

### Shared library (`archival_common.py`)

- `SCREENING_SET`, `OWNER_EXCLUDED_SET`: derived from the Raw_Manifest by the folder title "Interview" and cross-checked against the fixed range ARCH-035 to ARCH-047. Any disagreement raises an error before a tool does anything else.
- `load_manifest(path)` reads UTF-8 (BOM-tolerant) with `json.loads`. `save_manifest(path, new, original)` dumps with `ensure_ascii=False, indent=2`, UTF-8 without BOM and LF line ends into `R04_raw_manifest.json.tmp`, re-loads the temporary file, checks that every key path of `original` still holds an equal value, then replaces the file with `os.replace`. JSON escaping keeps the carriage return in ARCH-062's filename as `\r`; U+FEFF and `:` are written as characters. Tools print Asset_IDs, never original filenames.
- `read_table(path, schema)` and `write_table(path, schema, rows)`: CSV in UTF-8 with `newline=""`, a fixed column order, `;` between list items and an empty cell for null. Unknown or missing columns raise an error.
- `now_iso()` returns `datetime.now().astimezone().isoformat(timespec="seconds")`, for example `2026-12-11T15:04:05+01:00`.
- `read_commit(repo_root)` reads `.git/HEAD`. A `ref:` line is resolved through `.git/<ref>`, then `.git/packed-refs`. A detached 40-hex HEAD is used directly, and a `.git` file with `gitdir:` is followed. Otherwise the result is `{"id": "UNKNOWN", "reason": ...}`. Working-tree cleanliness is always recorded as UNKNOWN because git commands are unavailable.
- `RunRecorder(label, command)` is a context manager. It allocates the next `RUN-####`, records the start time, commit, SHA-256 of the running tool files and of `segmentation_params.json` or `pilot_params.json` where used, inputs, outputs and metrics. On an exception it records `status: "failed"` with the error text and re-raises. It rewrites the Run_Manifest atomically and never removes earlier runs.

### Private_Environment (`setup_private_env.py`)

The script runs under the system Python, refuses any version other than 3.11.9, calls the venv interpreter by absolute path and never activates the venv or edits PATH. Every pip call gets `TMP` and `TEMP` set to `research\private\tmp`.

```text
python -m venv private\venv
VPY -m pip --isolated install --dry-run --ignore-installed --only-binary=:all: --no-cache-dir
    --report private\tmp\resolve.json imageio-ffmpeg numpy pillow          (lock creation, first run only)
    -> tools\requirements-private.lock: "name==version --hash=sha256:<hex>" for every resolved wheel
VPY -m pip --isolated install --require-hashes --only-binary=:all: --no-deps --no-cache-dir
    -r tools\requirements-private.lock
VPY -c "importlib.metadata versions; imageio_ffmpeg.get_ffmpeg_exe(); <exe> -version"
```

The pip bundled with Python 3.11.9 (24.0) supports `--dry-run --report`. The lock pins the latest cp311 win_amd64 wheels available at lock time, plus any dependency the resolver adds. The design does not fix the versions. `--isolated` ignores user pip configuration, and `--no-cache-dir` disables the cache. The FFmpeg binary sits in the venv's site-packages, inside the Private_Area. The Run_Manifest `environments` entry records the package versions, the lock SHA-256, the FFmpeg path, the first line of `ffmpeg -version` and whether its configuration contains `--enable-gpl` and `--enable-libx264`.

### Acquisition_Tool (`acquire.py`, stdlib)

```text
python tools\acquire.py download [--assets ARCH-001,ARCH-002]   (default: the whole Screening_Set)
python tools\acquire.py reverify
```

`download` works in this order:

1. Refuse every named Owner_Excluded_Set Asset before any request and record `REFUSED ARCH-0xx (owner exclusion)` in the run errors. The other named Assets continue.
2. Skip an Asset whose `clips/ARCH-###.mp4` re-hashes to `drive_sha256` with the manifest byte count. A clip that fails this check is moved to `quarantine/` and downloaded again.
3. Free-space check: proceed only if `shutil.disk_usage("private").free > remaining + 10_000_000_000`, where `remaining` is the manifest byte total of the Assets still to download. Otherwise stop before the first request and report `needed`, `free` and the shortfall `needed - free + 1` bytes.
4. Fetch each Asset with up to three attempts:

```python
URL = "https://drive.usercontent.google.com/download?" + urlencode(
    {"id": asset.drive_id, "export": "download", "confirm": "t"})

def acquire_asset(asset, opener) -> Outcome:            # opener is injectable for offline tests
    for attempt in (1, 2, 3):
        part = TMP / f"{asset.asset_id}.mp4.part"
        try:
            with opener(URL, timeout=60) as resp:       # socket timeout: 60 s without bytes ends the attempt
                check_response(resp, asset)             # status 200, or 206 with Content-Range "bytes 0-.../<bytes>";
                                                        # content type video/mp4
                sha, size = stream_to(part, resp)       # 1 MiB chunks, hashed while written
        except TransportError as err:                   # status, type, timeout, connection, incomplete read
            record_attempt(asset, attempt, error=str(err))
            part.unlink(missing_ok=True)
            continue
        if sha == asset.drive_sha256 and size == asset.bytes:
            os.replace(part, CLIPS / f"{asset.asset_id}.mp4")
            return Verified(sha, size)
        os.replace(part, QUARANTINE / f"{asset.asset_id}.attempt{attempt}.bin")
        return Mismatch(sha, size)                      # complete transfer, different content: HASH_MISMATCH, no retry
    return Failed()                                     # three transport failures: DOWNLOAD_FAILED
```

A complete transfer with a different hash or size points to changed content rather than a transient fault, so it ends the Asset with HASH_MISMATCH and the computed values. Transport faults are retried after a 10-second pause. After each Asset the manifest entry is saved, so an interrupted run resumes safely. The run ends with the counts of verified, mismatched and failed Assets and the verified byte total, which is 1,786,236,181 when all 49 verify.

`reverify` re-hashes every Verified_Clip read-only, lists each clip whose hash differs and exits non-zero if any differs. The next `download` run quarantines and re-fetches such a clip.

### Frame_Extractor (`frames.py`, venv)

```text
VPY tools\frames.py extract  [--assets ...]
VPY tools\frames.py overview [--assets ...]
VPY tools\frames.py dense    ARCH-###-S### [...]
VPY tools\frames.py still    ARCH-### --frame N
```

`extract` handles each Verified_Clip in Asset_ID order:

1. Re-hash the clip (opened `rb`). A hash that differs from `drive_sha256` stops work on that Asset.
2. Probe with `ffmpeg -hide_banner -nostdin -i clips\ARCH-###.mp4` (stderr only). `video_logic.parse_probe` reads codec, pixel format, width, height, nominal frame rate (the `fps` token, else `tbr`), container duration and start time of the first video stream.
3. Decode once, with native timestamps:

```text
ffmpeg -hide_banner -nostdin -loglevel info -copyts -i clips\ARCH-###.mp4
       -map 0:v:0 -an -sn -dn -vf "showinfo,scale=TW:TH:flags=area"
       -fps_mode passthrough -f rawvideo -pix_fmt rgb24 pipe:1
```

`showinfo` is the first filter, so it logs each decoded frame's `n` and `pts_time` before scaling. `-copyts` keeps the stream timestamps instead of shifting them to zero. `-fps_mode passthrough` stops ffmpeg from duplicating or dropping frames to reach a constant output rate; `-vsync passthrough` replaces it if the bundled build is older than FFmpeg 5.1. A thread drains stderr while the main thread reads `TW*TH*3` bytes per frame from stdout. `TW×TH` is the clip's aspect fitted into 320×320, rounded to even numbers.

4. The decode succeeds only if ffmpeg exits with 0, at least one frame arrives, the raw frame count equals the number of `showinfo` lines and `n` runs from 0 without gaps. Otherwise the Asset gets DECODE_FAILED, and the last 20 stderr lines, with the container `Metadata:` block removed because it can hold descriptive tags, become the error text.
5. For each frame, write the tile as JPEG (quality 90) through the `ImageBudget`, and compute statistics on BT.601 luma box-resized to the 320×180 analysis grid:
   - `mad64`: mean absolute luma difference from the previous frame on a 64×36 grid (5×5 block means of the analysis grid).
   - `hist`: 16-bin normalised luma histogram; `hist_tv` is its total-variation distance from the previous frame, in [0, 1].
   - `blockmax`: the largest mean absolute luma difference from the previous frame over the 4×4-pixel blocks of the analysis grid.
   - `phash`: 64-bit DCT hash. Luma box-resized to 32×32, 2-D DCT-II by matrix product, top-left 8×8 coefficients, bit set where the coefficient exceeds the median of the 63 AC terms.
   - `flat`: luma standard deviation at 32×32 below 8.0.
6. Write `private/frames/ARCH-###/frames.csv` and one tracked row in `archival/clip_metadata.csv`.

Frame flags are computed in `video_logic` from the PTS list and the statistics:

- **VFR_Clip**: with `d` the inter-frame PTS intervals and `m = median(d)`, the clip is VFR when any `abs(d_i - m) > 0.10 * m`. A clip with fewer than three frames gets `n/a`. Non-increasing PTS set `pts_monotonic = no`.
- **Duplicated_Frame**: frame `i ≥ 1` is duplicated when `blockmax_i < 3.0` grey levels on the 0–255 scale. Frame 0 never is. Taking the block maximum instead of the frame mean keeps a small moving object from being averaged away.

`overview` and `dense` compose Contact_Sheets from the stored tiles (no second decode). `still` decodes one frame with `-vf "select=eq(n\,N),showinfo"`, checks its `pts_time` against `frames.csv`, and writes a JPEG of at most 1280 px on the long side to `frames/ARCH-###/stills/`.

### Contact sheets

| Property | Overview_Sheet | Dense_Sheet |
|---|---|---|
| Content | the distinct frames among first, middle (`first + (count-1)//2`) and last of each Shot, one Shot per row | every decoded frame of one Shot in decode order |
| Grid, maximum tiles | 3 columns × 5 rows, 15 tiles | 4 columns × 4 rows, 16 tiles |
| Sheets | `ceil(shots / 5)` per Asset | `ceil(frame_count / 16)` per Shot |
| Header strip (40 px) | `ARCH-012  overview 1/3  S001-S005` | `ARCH-012-S003  dense 2/10  f0016-f0031` |

Each cell is 320 px wide, holds the tile centred above a 30 px label strip, and is labelled in white on black with `ImageFont.load_default(size=18)` (Pillow 10.1 or later). The label reads `ARCH-012-S003 12.345s f0123`, followed by the overview role letters (`F`, `M`, `L`, or `FML` for a one-frame Shot) and `DUP` for a Duplicated_Frame. For 16:9 clips an Overview_Sheet is 960×1090 px and a Dense_Sheet 1280×880 px, about one megapixel, which stays legible when the file-read tool downsizes the image.

A sheet is encoded as JPEG quality 85 in memory. If it exceeds 10,000,000 bytes it is re-encoded at quality 70. If it is still too large it is not written, and the run fails for that Asset. Before any image is written, `ImageBudget.reserve(n)` adds its size to the total of image files under `private/frames` and `private/sheets` (counted with `os.walk` at start-up). If the new total would exceed 10,000,000,000 bytes, it raises `ImageCapExceeded(total)` and the tool stops and reports the total. Each written sheet adds a row to `archival/sheet_index.csv`.

### Shot_Detector (`shots.py`, stdlib)

```text
python tools\shots.py detect [--assets ...]     reads private/frames/ARCH-###/frames.csv
python tools\shots.py group                     all detected Shots, within and across Assets
```

Both commands read `archival/segmentation_params.json` and write `archival/shots_detected.csv`. The method name (`luma-mad-adaptive-v1`, `phash64-v1`), the parameters, the parameter-file hash and the code hashes go into the Run_Manifest.

Cut rule for the boundary between frames `i-1` and `i`, with `c = mad64` and `h = hist_tv`:

```python
def is_cut(i, c, h, p):
    near = [c[j] for j in (i - 2, i - 1, i + 1, i + 2) if 1 <= j < len(c)]
    local = sum(near) / len(near) if near else 0.0
    adaptive = c[i] >= p.cut_mad_min and c[i] >= p.cut_ratio * local
    return adaptive or h[i] >= p.hist_hard_cut          # v1: 12.0, 3.0, 0.5
```

Uncertain boundaries (Requirement 8.3):

- **Gradual**: a maximal run of at least 3 consecutive non-cut boundaries with `c ≥ 4.0`, where the histogram distance between the frame before the run and the frame after it is at least 0.35, becomes one boundary at the run's middle. It is flagged `gradual`, and the run's first and last PTS are recorded.
- **Flash**: when two cuts are fewer than 3 frames apart, the later one is dropped and the kept boundary is flagged `flash`.

The boundaries partition the frames `[0, N)` into Shots. Shot IDs are `f"{asset_id}-S{seq:03d}"` in frame order. `start_pts` and `end_pts` are the PTS of the Shot's first and last frame.

Shot_Group matching (`group`): for a pair of Shots, the shorter one (lower Shot ID on a tie) supplies probes: up to 5 evenly spaced non-flat frames. The pair matches when at least `min(3, number of probes)` probes have some non-flat frame of the other Shot within Hamming distance 8. A Shot with no non-flat frame is never matched and is flagged `flat`. Matching pairs are joined with union-find. Groups, singletons included, are numbered `SG-0001`, `SG-0002` and so on in order of their smallest member Shot ID, so the numbering does not depend on input order. Exact-duplicate hashes are removed from each Shot before scanning. About 10^8 XOR and `int.bit_count()` operations are expected for the whole set, well under a minute in CPython.

### Screening sessions and decision files

The AI_Screener (viewer code `AI01`) screens one Asset per session:

```text
python tools\exposure.py start --viewer AI01 --role AI_Screener --assets ARCH-001 --purpose eligibility-screening
    -> prints EXP-0001
read private\sheets\ARCH-001\ARCH-001-OV01.jpg ... with the file-read tool
for each tier A or B candidate: VPY tools\frames.py dense ARCH-001-S003, then read its Dense_Sheets
write archival\decisions\ARCH-001.json and private\notes\ARCH-001.md
python tools\exposure.py end EXP-0001 --materials overview_sheet,dense_sheet
```

Decision file example:

```json
{
  "asset_id": "ARCH-001",
  "rules_version": 1,
  "session_ids": ["EXP-0001"],
  "screened_at": "2026-12-11T16:05:00+01:00",
  "shots": [
    {"shot_id": "ARCH-001-S001", "frames": [0, 47], "tier": "D", "reason_code": "NO_PHYSICAL_EVENT",
     "person_visible": "no", "evidence_pts": [0.0, 0.958, 1.958]},
    {"shot_id": "ARCH-001-S002", "frames": [48, 95], "tier": "C", "event_class": "EC_BODY_MOTION",
     "rubric_dims": ["persistence", "motion"], "person_visible": "yes", "person_only_motion": "yes",
     "evidence_pts": [2.0, 2.958, 3.958]},
    {"shot_id": "ARCH-001-S003", "frames": [96, 143], "tier": "B", "person_visible": "no",
     "tasks": [{"task": "M01", "outcome": "shown", "outcome_pts": [5.917],
                "gates": [{"gate": "G-M01-1", "status": "met", "pts": [4.0, 4.042]},
                          {"gate": "G-M01-2", "status": "not_verifiable", "pts": []}]}],
     "evidence_pts": [4.0, 5.0, 5.917], "flags": ["SUSPECTED_MISSED_CUT@4.625"]}
  ]
}
```

`frames` copies the detected first and last frame index, so `roster.py build` detects a Shot whose boundaries changed after screening. The only person descriptor anywhere is `person_visible`. Private_Notes follow a template with one section per Shot and a `People: person visible | none` line, and carry free-text content descriptions only.

Tier derivation is one pure function, used by `build` and `validate`:

```python
def task_tier(t, rules):
    if t.outcome != "shown":
        return None
    status = {g.gate: g.status for g in t.gates}
    if set(status) != set(rules.gates_for(t.task)):
        raise RuleError(f"{t.task}: gate list incomplete")
    return "A" if all(s == "met" for s in status.values()) else "B"

def derive_tier(shot, rules):
    tiers = {task_tier(t, rules) for t in shot.tasks} - {None}
    if "A" in tiers: return "A"
    if "B" in tiers: return "B"
    if shot.event_class and shot.rubric_dims: return "C"
    return "D"
```

The declared tier must equal the derived tier. A gate marked "still-frame checkable: no" in the rules must be recorded `not_verifiable`. Tier D needs exactly one shot-level Reason_Code. `person_only_motion = yes` is allowed only on tier C with `EC_BODY_MOTION`. Every code must be defined in the decision's rules version, and that version must have been issued before the decision's first session started.

### Exposure_Log (`exposure.py`, stdlib)

`start` appends a row with `start_time = now_iso()` and the highest rules version issued before that time. It refuses if no such version exists or if an Owner_Excluded_Set Asset is named. `end` fills `end_time` and `material_types`. AI_Screener rows get `processing = "archival frames processed by the AI assistant's model service"`; human rows get `human viewing`. The Human_Confirmer and the Blinded_Raters later use the same commands with their own codes.

### Build, Roster_Validator and reports (`roster.py`, stdlib)

```text
python tools\roster.py build              generates shot_register.csv, screening_evidence.csv, intake_roster.csv
python tools\roster.py validate [--rules-only]
python tools\roster.py report             generates archival/screening_report.md
python tools\roster.py inventory-report   generates R04_inventory.md
```

`build` joins `shots_detected.csv`, the decision files and `confirmations.csv` into the Shot_Register. It writes one row per detected Shot with `ai_status` set to `provisional (AI)` when a decision exists, and to `not screened` otherwise. Confirmed values sit in their own columns beside the AI values. Each Intake_Roster row comes from the Raw_Manifest, `clip_metadata.csv`, `owner_metadata.csv` and the Shot_Register. Clip_Tier is set as follows:

| Asset state | Clip_Tier | Reason_Code | `clip_tier_basis` |
|---|---|---|---|
| ARCH-035 to ARCH-047 | D | OWNER_EXCLUDED_RIGHTS_PRIVACY | owner exclusion |
| no Verified_Clip | D | HASH_MISMATCH or DOWNLOAD_FAILED | acquisition |
| decode failed | D | DECODE_FAILED | decode |
| screened, some Shot A, B or C | highest Shot tier; the Shot IDs holding it are listed | none | provisional (AI) |
| screened, every Shot D | D | NO_QUALIFYING_SHOT | provisional (AI) |
| not yet screened | empty, `screening_status = pending` | none | none |

The confirmed Clip_Tier is filled only when every Shot of the Asset is confirmed.

`validate` prints one line per error naming the record ID and exits with 1 if any error is found. Pending Assets are allowed, so the check passes during screening. It checks that:

1. Asset_IDs are ARCH-001 to ARCH-062, each exactly once, all with cohort `archival`, and owner fields hold UNKNOWN or a value backed by an `owner_metadata.csv` row with provenance `owner-reported`, status `unverified` and a date.
2. Every Shot belongs to a decoded Verified_Clip. Per Asset, the Shots partition `[0, decoded_frames)` contiguously as S001, S002 and so on.
3. Every Clip_Tier, provisional and confirmed, equals the highest Shot tier and lists exactly the Shots that hold it.
4. Every tier D record has exactly one primary Reason_Code, defined at the right level (asset or shot) in its rules version.
5. Every decision passes the tier-derivation checks above and matches the detected frame range.
6. The Exposure_Log names no Owner_Excluded_Set Asset, its earliest start is later than the v1 `Issued:` time, every end is at or after its start, and every decision's sessions exist and include its Asset.
7. The Shot_Register header equals the schema, so no pass/fail or rubric-score column can appear.
8. Every tier A or B Shot has Dense_Sheets covering all its frames, every screened Asset has Overview_Sheets covering all its Shots, and every sheet in `sheet_index.csv` respects its tile maximum and the 10,000,000-byte cap.

`report` computes a dictionary `count_id -> value` from the Intake_Roster, the Shot_Register and the evidence table, then renders Markdown from that dictionary only. It contains:

- the fixed statements of Requirements 5.6, 11.6 and 14.6;
- the rules versions used and the screening date range;
- Asset_IDs by Clip_Tier;
- tier counts at Shot_Group, Shot and Asset level, each with provisional and confirmed columns;
- tier A and B counts by Task, tier C counts by Event_Class, the person-only-motion count, and tier D counts by Reason_Code;
- a final "Count index" table of every `count_id` and value.

A group is counted once, at the highest tier among its members. Its confirmed count uses `confirmed_group_id`. A Shot counts under every Task for which its task tier is A or B. Count IDs look like `asset.prov.tier.A`, `shot.conf.tier.D`, `group.prov.task.M01.B`, `shot.prov.event_class.EC_FALL_DROP`, `shot.prov.person_only_motion` and `asset.prov.reason.DECODE_FAILED`. `check_report(path)` recomputes the dictionary, renders the report and compares it with the file. It names every `count_id` whose value differs and otherwise reports the first differing line. The report contains no run timestamp, so regeneration is byte-stable.

`inventory-report` writes R04_inventory.md:

- one table row per Verified_Clip: bytes, hash match, codec, resolution, duration, nominal frame rate, decoded frames, VFR flag and Shot count;
- coverage by Drive folder;
- identical-file duplicates by SHA-256;
- proposed Shot_Groups spanning Assets;
- the count of missing Owner_Metadata_Fields.

### Verification_Script (`verify.py`, `guards.py`, `study.py`)

`verify.py` keeps its current structure (child processes through `subprocess.run([sys.executable, "-B", ...], cwd=research)`) and runs, in order:

1. `guards.check_gitignore("private/.gitignore")`: the non-comment lines must include `*` and `!.gitignore`. A failure names the missing line.
2. `guards.media_outside_private(".")`: `os.walk` with `private` pruned before descent. It looks for the existing MEDIA suffixes plus `.png .jpg .jpeg .gif .webp .bmp .tif .tiff`, and a failure lists every path found.
3. `unittest discover -s tools -p test_*.py -v` as today. `guards.skipped_tests(output)` collects lines ending in `skipped '<reason>'`.
4. `tools/study.py counts data/attempts.csv` (unchanged).
5. `tools/study.py inventory . --exclude private`.
6. The existing assertions: 11 task rows, 10 evidence rows, unique backlog IDs, local Markdown links.
7. `tools/roster.py validate`. If `archival/intake_roster.csv` does not exist yet, the log records "archival records absent" and the check passes.
8. `roster.check_report("archival/screening_report.md")` when the report exists.
9. Document structure checks: the seven HANDOFF.md section headings; BLOCKED labels for R10–R14; the seven manuscript sections; unique claim IDs with C001–C010 present; every backlog task whose status changed links an existing `evidence_of_completion` file.
10. `guards.status_sentence()` builds the status sentence from the Shot_Register and the data-row counts of `data/measurements.csv` and `data/ratings.csv`. Example: "Archival screening: 412 of 412 Shots carry a provisional AI tier; 0 are human-confirmed. data/measurements.csv has 0 data rows; data/ratings.csv has 0 data rows."
11. Only now write the Execution_Log. It gains the interpreter path and version, a "Skipped tests" list and the derived sentence in place of the fixed sentence.

`verify.py` reads no file under `private` except the `.gitignore` text, so it never hashes or decodes private media. Venv-only tests work on in-memory arrays and write no media files.

In `study.py`, `inventory(root, exclude=())` keeps today's body (`sorted(root.rglob("*"))`) when `exclude` is empty, so the default output is unchanged. With exclusions it walks with `os.walk`, prunes the excluded relative directories, sorts the remaining `Path` objects the same way and hashes only those. The CLI gains `--exclude REL`, which may be repeated.

### Pilot_Chain (`pilot.py`, venv; scoring in `m01.py`, stdlib)

`VPY tools\pilot.py run` renders, encodes, decodes, tracks and scores both synthetic clips in one `pilot-control` run. It reads every rendering parameter from `research/pilot/pilot_params.json`:

```json
{
  "params_version": 1,
  "frame": {"width": 640, "height": 720, "fps": 60, "background_rgb": [40, 40, 40]},
  "scale": {"pixels_per_metre": 400.0, "x_px": 520, "zero_y_px": 100.0, "length_m": 1.2,
            "minor_tick_m": 0.1, "major_tick_m": 0.5, "rgb": [255, 255, 255]},
  "ball": {"radius_px": 12.0, "x_px": 300.0, "release_centre_y_px": 100.0, "rgb": [230, 70, 40], "supersample": 4},
  "holder": {"rgb": [60, 200, 90], "height_px": 6},
  "timing": {"rest_frames": 10, "airborne_frames": 30, "hold_frames": 20},
  "physics": {"g_m_s2": 9.81},
  "wrong": {"profile": "constant_velocity", "constructed_m01_ratio": 0.5},
  "encode": {"codec": "libx264", "crf": 18, "pix_fmt": "yuv420p", "preset": "medium"}
}
```

With these values the airborne time is T = 30/60 = 0.5 s and the final displacement D = ½ · 9.81 · 0.5² = 1.22625 m = 490.5 px. Release falls on frame 10, the half-time sample on frame 25 and landing on frame 40. The clip has 60 frames, with 31 distinct airborne PTS values.

- **Render** (numpy, pure function of the parameters): background; vertical scale line with minor ticks every 0.1 m and longer major ticks at 0, 0.5 and 1.0 m; floor line at the landing position of the ball's bottom edge; a green holder bar touching the ball on rest frames only, as the visible release cue; the ball as a 4×4-supersampled anti-aliased disc at a sub-pixel centre. The known clip follows y(τ) = y0 + ½gτ² · ppm. The wrong clip follows y(τ) = y0 + D_px · τ/T, constant velocity, with constructed M01_Ratio 0.5. Both are identical outside the airborne interval. `run` renders each clip twice and requires `numpy.array_equal`.
- **Encode**: rgb24 frames are piped to `ffmpeg -f rawvideo -pix_fmt rgb24 -s 640x720 -r 60 -i pipe:0 -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p private\pilot\RUN-####\PILOT-KNOWN-01.mp4`. If the bundled build lacks libx264, `-c:v mpeg4 -q:v 2` is used and the substitution recorded.
- **Decode**: `frames.decode()`, the same function and flags as archival extraction. Decode check: 60 frames, and `abs(pts_k - k/60) ≤ 0.0005` s for every frame. A failed decode check fails the run and blocks step 5.
- **Track**: the ball mask is the set of pixels within RGB distance 80 of the ball colour, left of the scale. The centroid is the mask mean, and a sample is valid when the mask covers at least half the disc area. Release is the last frame on which the holder region is green. Landing is the first later frame whose centroid lies within 0.5 px of the final rest position (the median of the last 5 frames).
- **Calibrate**: on the first frame, the intensity-weighted centre rows of the 0 m and 1.0 m major ticks give `ppm = Δrow / 1.0 m`.
- **Table**: the track is written to `research/pilot/tracks/<clip_id>.csv`, and scoring reads that file back.

The position-time table has these columns: `clip_id, frame_index, pts_s, x_px, y_px, x_m, y_down_m, valid, event, source, ppm`. `event` is `release`, `landing` or empty. `source` is `auto-centroid` or `tracker-export`. A Tracker export can replace the automated track by filling the same columns with `source = tracker-export`, `y_down_m = -y` from Tracker's upward y axis, and empty pixel columns.

Scoring (`m01.score(rows)`):

```python
def score(rows):
    rel, land = only_event(rows, "release"), only_event(rows, "landing")    # each exactly one valid row
    air = sorted((r for r in rows if r.valid and rel.pts <= r.pts <= land.pts), key=lambda r: r.pts)
    if len({r.pts for r in air}) < 6:
        return Unmeasurable("fewer than six distinct PTS in the airborne interval")
    if land.y <= rel.y:
        return Unmeasurable("no downward displacement")
    t_half = rel.pts + (land.pts - rel.pts) / 2
    lo = max((r for r in air if r.pts <= t_half), key=lambda r: r.pts)    # nearest valid sample at or before
    hi = min((r for r in air if r.pts >= t_half), key=lambda r: r.pts)    # nearest valid sample at or after
    y_half = lo.y if lo.pts == hi.pts else lo.y + (hi.y - lo.y) * (t_half - lo.pts) / (hi.pts - lo.pts)
    a, b, c = quadratic_least_squares([(r.pts - rel.pts, r.y) for r in air])  # 3x3 normal equations
    return Measured(ratio=(y_half - rel.y) / (land.y - rel.y), g_fit=2 * c, samples=len(air))
```

Here `y` means `y_down_m`, and `pts` comes from the decoded PTS. `pilot_results.csv` rows carry cohort `pilot control` and are never written to `data/measurements.csv`. Acceptance tolerances:

| Clip | Check | Tolerance |
|---|---|---|
| PILOT-KNOWN-01 | M01_Ratio | `abs(ratio - 0.25) ≤ 0.02` |
| PILOT-KNOWN-01 | calibration | `abs(ppm / 400 - 1) ≤ 0.01` |
| PILOT-KNOWN-01 | fitted acceleration | `abs(g_fit / 9.81 - 1) ≤ 0.05` |
| PILOT-WRONG-01 | M01_Ratio | `abs(ratio - 0.5) ≤ 0.02`; the constructed value differs from 0.25 by 0.25 |

Any miss sets `status = not validated` and names the failed check. The Pilot_Report then marks the chain not validated.

### Run_Manifest and run recording

Tools with a `RunRecorder` (`acquire`, `frames`, `shots`, `roster build/report`, `pilot`, `setup_private_env`) record their own runs. Any other command, for example `verify.py`, is recorded through `python tools\runlog.py --label <label> -- <command...>`, which stores the command line, times, commit, exit status and the last 20 stderr lines. The labels are `archival-exploratory` (acquire, frames, shots, roster), `pilot-control` (pilot) and `software-verification` (preflight, setup, verify, tests). Private outputs appear as a relative folder path with file and byte counts, never as file lists.

### Prompt Pack 3 records (R04–R14) and in-place updates

| Record | Built from | Content rules | Expected Gate_Label |
|---|---|---|---|
| `R04_data_register.md` | Raw_Manifest, `clip_metadata.csv`, setup run | One block each for DS001, DS-PILOT (synthetic controls) and each tool: Python, pip, imageio-ffmpeg, numpy, Pillow, FFmpeg build. Every Requirement 16.1 field is filled, or UNKNOWN without evidence. Acquisition instruction: the `acquire.py download` command line. Snapshot: local SHA-256 set and acquisition date, noting that a Drive ID can later serve changed content. | CONDITIONAL, or BLOCKED while ethics determination and release rights are unrecorded |
| `R04_licences.md` | `importlib.metadata` in the venv (`License-Expression`, `License`, licence classifiers) | Archival: owner-reported private analysis only (D006), redistribution and release UNKNOWN. Generator terms UNKNOWN. FFmpeg licence inferred from `-version` configuration and marked unverified. | in R04 record |
| `R04_inventory.md` | `roster.py inventory-report` | generated | in R04 record |
| `R05_pilot_report.md` | `pilot_results.csv`, Run_Manifest | Results by RUN-ID. Human double-tracking pilot, blinded rubric pilot and Tracker chain test NOT RUN. Every tolerance and success criterion "proposed, pending author approval". | CONDITIONAL; freeze not done |
| `R05_deviation_log.md` | events that happened | DEV-001: archival outcomes viewed before any protocol freeze, so archival-cohort analyses are exploratory, approver UNASSIGNED. Further entries only for real deviations, such as a new rules version, with date, protocol locator, description, reason, consequence and approver. | in R05 record |
| `R06_run_manifest.json`, `HANDOFF.md` | RunRecorder, `runlog.py`, checks | Handoff dated, with the seven sections. Human_Confirmer steps: paths of sheets, decision files, `confirmations.csv` and the `exposure.py` commands. "Verified" only with a RUN-ID or named check. | PASS if every run is recorded, else CONDITIONAL |
| `R07_claim_ledger.md`, `R07_manuscript.md` | evidence matrix, paper register, Screening_Report | C001–C010 reused. New IDs start after the highest `\bC\d{3}\b` found in `research/*.md`. Each claim labelled planned, observed, verified, inferred or inaccessible. Manuscript sections as in Requirement 20.1, NOT RUN placeholders, registered paper IDs only, AI-use placeholder. | CONDITIONAL |
| `R08_review_intake.md`, `R08_triage.md`, `R09_reporting_checklist.md`, `R09_desk_audit.md` | protocol, analysis plan, stimulus spec; official pages with URL and access date | Not independent (same assistant). Design-readiness findings only; venue verdict deferred; unchecked standards marked unverified. | CONDITIONAL |
| `R10_R14_blocked_checklists.md` | none | One BLOCKED checklist per phase: prerequisites, blocking conditions, owner (UNASSIGNED), unblocking evidence, next action. | BLOCKED |

In-place updates:

- **Decision_Log**: append D006 dated 2026-12-11; D001–D005 are left unchanged.
- **Task_Backlog**: new tasks use the existing field set (`id`, `title`, `phase`, `owner`, `suggested_role`, `priority`, `due_date`, `estimated_hours`, `estimate_basis`, `dependencies`, `inputs`, `deliverables`, `acceptance_criteria`, `status`, `evidence_of_completion`), with IDs continuing after the highest `TASKnn`. A status changes only with an `evidence_of_completion` link.
- **Project_README**: artifact index and a link to HANDOFF.md.
- **Context_Manifest**: states of R04–R14.
- **Readiness_Record**: Gate_Label of every phase from R04 to R14, and a link to the checklists.
- **Data_Dictionary**: all archival tables, codes and the position-time table, plus the statement of Requirement 13.6.
- `25_protocol.md` and `26_analysis_plan.md` stay unfrozen drafts.

Links are relative within `research/`. The prompt pack is cited as code text (`Prompt Pack'/Universal_Research_Prompt_Pack_3.md`), not as a link. The reason: `verify.py` checks link targets literally with `(path.parent/link).is_file()`, and the folder name contains a space and an apostrophe.

## Data Models

All tracked CSV files use UTF-8, a header row, `;` between list items and an empty cell for null. Timestamps are ISO 8601 with UTC offset. PTS values are seconds with three decimals in tracked files and full precision in `private/frames/ARCH-###/frames.csv`. The Data_Dictionary defines every column and code below.

### Raw_Manifest additions

Existing fields and their order are untouched; new keys are appended.

| Level | Added keys |
|---|---|
| Dataset | `acquisition_date`, `verified_asset_count`, `verified_bytes_total`, `field_provenance` (`bytes`, `drive_md5` and `drive_sha256`: "Drive-reported metadata"; `local_bytes` and `local_sha256`: "computed locally after download") |
| Screening_Set file | `local_path` (`private/clips/ARCH-###.mp4` or null), `local_bytes`, `local_sha256` (null without a Verified_Clip), `acquisition_status` (`verified`, `hash mismatch`, `download failed`), `verified_at`, `reason_code` (null, HASH_MISMATCH, DOWNLOAD_FAILED), `acquisition_attempts[]` (`attempt`, `started_at`, `http_status`, `content_type`, `bytes_received`, `sha256`, `outcome`, `error`) |
| Owner_Excluded_Set file | `acquisition_status: "not downloaded (owner exclusion)"`, `local_sha256: null`, `reason_code: "OWNER_EXCLUDED_RIGHTS_PRIVACY"`, nothing else |

### Segmentation parameters (`archival/segmentation_params.json`, v1)

```json
{
  "params_version": 1,
  "analysis": {"grid": [320, 180], "mad_grid": [64, 36], "hist_bins": 16, "luma": "BT.601", "resize": "box"},
  "vfr": {"rel_interval_deviation_gt": 0.10},
  "duplicate": {"block_px": 4, "blockmax_lt": 3.0},
  "cut": {"mad_min": 12.0, "ratio": 3.0, "window": 2, "hist_hard": 0.5, "min_gap_frames": 3},
  "gradual": {"min_run": 3, "mad_min": 4.0, "hist_end_to_end_min": 0.35},
  "group": {"hash": "phash64-dct32", "hamming_max": 8, "probes": 5, "min_matching_probes": 3, "flat_std_lt": 8.0},
  "sheets": {"tile_box_px": 320, "label_px": 30, "header_px": 40, "font_px": 18,
             "overview_grid": [3, 5], "dense_grid": [4, 4], "tile_jpeg_quality": 90, "sheet_jpeg_quality": [85, 70],
             "max_sheet_bytes": 10000000, "max_image_bytes_total": 10000000000}
}
```

These values are provisional engineering choices. They are fixed before viewing by the hash cited in Screening_Rules v1. A later change needs a new rules version and a Deviation_Log entry.

### Screening_Rules (`archival/screening_rules_vN.md`)

Header lines, parsed by regular expressions:

```text
Version: 1
Issued: 2026-12-11T09:40:00+01:00
Status: active
Segmentation parameters: archival/segmentation_params.json sha256=<hex>
Supersedes: none
```

The body has sections on scope (the Shot is the unit), tier rules, the multi-Task rule, the Clip_Tier rule, Physical_Event clarifications, the person policy, the screening procedure and version history. Camera motion alone is not a Physical_Event; motion must be relative to the scene. The person policy: the only descriptor is "person visible", and shots whose only Physical_Event is body motion get tier C, `EC_BODY_MOTION` and `person_only_motion = yes` pending the Owner's decision.

Four tables use fixed row formats so that `roster.py` can parse them:

| Table | Row format |
|---|---|
| Gate_Conditions | `\| G-M01-1 \| M01 \| <condition> \| 21_data_or_stimulus_spec.md M01: "<quoted source fragment>" \| yes \|` (last cell: still-frame checkable, `yes` or `no`) |
| Task_Outcomes | `\| M01 \| OUT-M01 \| <visible state that counts as the outcome> \|` |
| Event_Classes | `\| EC_FALL_DROP \| <definition> \|` |
| Reason_Codes | `\| HASH_MISMATCH \| asset \| <definition> \|` |

The Gate_Conditions split each gate cell into its clauses. For M01, the cell "Visible release from rest, no cut ..." yields at least `G-M01-1` (ball at rest in at least two frames before motion begins; checkable from stills) and `G-M01-2` (no Cut between release and landing; checkable from the Shot boundaries). Rules v1 also lists the remaining clauses of the full cell text. A clause that needs measurement, such as scale constancy or timing stability, is marked `no`. Such a clause is always recorded `not_verifiable`, which caps the Task at tier B.

Reason_Codes in v1:

- Asset level: OWNER_EXCLUDED_RIGHTS_PRIVACY, DOWNLOAD_FAILED, HASH_MISMATCH, DECODE_FAILED, NO_QUALIFYING_SHOT.
- Shot level: NO_PHYSICAL_EVENT, EVENT_NOT_OBSERVABLE, OVERLAY_OBSCURES_EVENT.

Proposed Event_Classes for v1:

- Mechanics: EC_FALL_DROP, EC_PROJECTILE, EC_ROLL_SLIDE, EC_COLLISION_CONTACT, EC_OSCILLATION.
- Fluids: EC_LIQUID_FLOW, EC_DROP_SPLASH, EC_FLOAT_SINK.
- Materials: EC_DEFORM_BREAK, EC_CLOTH_HAIR, EC_SMOKE_PARTICLES.
- Light: EC_REFLECT_REFRACT, EC_SHADOW.
- Other: EC_VEHICLE_MOTION, EC_BODY_MOTION, EC_OTHER_MOTION.

### Tracked tables

| File | Columns |
|---|---|
| `intake_roster.csv` | `asset_id, cohort, folder_id, reported_folder_label, model, model_version, prompt, generation_date, generation_source, owner_metadata_note, acquisition_status, decode_status, shot_count, screening_status, clip_tier, clip_tier_shots, clip_reason_code, clip_tier_basis, confirmed_clip_tier, confirmed_clip_tier_shots, confirmed_clip_reason_code` |
| `shots_detected.csv` | `shot_id, asset_id, seq, first_frame, last_frame, frame_count, start_pts, end_pts, boundary_in, boundary_out, uncertain_span_pts, duplicated_frames, flat, proposed_group_id, group_size` |
| `shot_register.csv` | the `shots_detected.csv` columns, then `ai_status, ai_tier, ai_tasks, ai_event_class, ai_rubric_dims, ai_reason_code, person_visible, person_only_motion, ai_flags, evidence_pts, rules_version, screened_at, session_ids, confirmer_code, confirmed_tier, confirmed_reason_code, confirmed_at, group_status, confirmed_group_id` |
| `screening_evidence.csv` | `shot_id, task, item, status, pts, rules_version`; `item` is `OUTCOME` (status `shown` or `not_shown`) or a gate ID (status `met`, `not_met` or `not_verifiable`) |
| `confirmations.csv` | `shot_id, confirmer_code, confirmed_tier, confirmed_reason_code, confirmed_at, group_decision, confirmed_group_id` |
| `owner_metadata.csv` | `asset_id, field, value, provenance, verification_status, supplied_date` |
| `exposure_log.csv` | `session_id, viewer_code, role, start_time, end_time, asset_ids, material_types, purpose, processing, rules_version` |
| `clip_metadata.csv` | `asset_id, local_sha256, decode_status, codec, pix_fmt, width, height, duration_s, start_s, nominal_fps, decoded_frames, vfr, max_interval_dev, pts_monotonic, duplicated_frames, run_id, error` |
| `sheet_index.csv` | `sheet_id, asset_id, kind, shot_ids, first_frame, last_frame, tiles, bytes, run_id` |
| `pilot/pilot_results.csv` | `run_id, clip_id, cohort, params_sha256, clip_sha256, decoded_frames, decode_check, airborne_samples, t_release, t_landing, m01_ratio, ratio_target, ratio_abs_error, ppm_drawn, ppm_measured, ppm_rel_error, g_fit, g_rel_error, status, failed_checks` |

Value rules:

- Owner fields: `model` to `generation_source` hold `UNKNOWN`, and `owner_metadata_note` holds "owner reports details exist, not yet supplied".
- Supplied owner values: a value the Owner supplies later is written to `owner_metadata.csv` with provenance `owner-reported`, status `unverified` and the date. `build` copies it into the roster. A supplied prompt text stays in Private_Notes unless the Owner approves tracking it, and the tracked cell then reads `SUPPLIED (private)`.
- `reported_folder_label` copies the manifest value: `Flow`, `Wan/Seedance` or empty for null.
- `screening_status` is one of `excluded`, `not acquired`, `decode failed`, `pending` or `screened`.
- `group_status` is `provisional` until a confirmation row sets `group_decision`.

`private/frames/ARCH-###/frames.csv` (private) has the columns `index, pts, dup, mad64, hist_tv, blockmax, phash, flat, h00 … h15`.

### Run_Manifest (`research/R06_run_manifest.json`)

```json
{
  "manifest_version": 1,
  "environments": [{"env_id": "ENV-1", "python": "3.11.9", "interpreter": "private/venv/Scripts/python.exe",
                    "lock_sha256": "<hex>", "packages": [{"name": "numpy", "version": "<x.y.z>"}],
                    "ffmpeg": {"path": "private/venv/Lib/site-packages/imageio_ffmpeg/binaries/<exe>",
                               "version": "<first line of -version>", "gpl": true, "libx264": true}}],
  "runs": [{"run_id": "RUN-0007", "label": "archival-exploratory", "command": "VPY tools/frames.py extract",
            "started_at": "<iso>", "ended_at": "<iso>",
            "commit": {"id": "<40-hex or UNKNOWN>", "ref": "refs/heads/main", "reason": null, "worktree": "UNKNOWN"},
            "code_sha256": {"tools/frames.py": "<hex>", "tools/video_logic.py": "<hex>"},
            "inputs": [{"path": "private/clips/ARCH-001.mp4", "sha256": "<hex>"}],
            "outputs": [{"path": "private/frames/", "files": 61234, "bytes": 912345678},
                        {"path": "archival/clip_metadata.csv", "sha256": "<hex>"}],
            "status": "succeeded", "errors": [], "metrics": {"clips": 49, "decode_failed": 0, "vfr_clips": 3}}]
}
```

## Error Handling

| Condition | Behaviour | Where it is recorded |
|---|---|---|
| Python is not 3.11.9 | `setup_private_env.py` stops before creating the venv. | Run errors |
| A lock hash or download fails during install | pip aborts. The venv is not used until a later install run succeeds. | Run errors |
| An Owner_Excluded_Set Asset is named | Refused before any request; the other Assets continue. | Run errors |
| Free space ≤ remaining bytes + 10 GB | Stop before the first download and report the shortfall. | Run errors, status `failed` |
| HTTP status not 200/206, type not `video/mp4`, 60 s without bytes, connection error | The attempt ends and the partial file is deleted. Up to three attempts, then DOWNLOAD_FAILED. | `acquisition_attempts[]`, run errors |
| Complete transfer with a different hash or size | The file goes to `quarantine/`, and the Asset gets HASH_MISMATCH with the computed values. | Raw_Manifest, run errors |
| The manifest preservation check fails | The temporary file is deleted, the original is untouched, and the run fails. | Run errors |
| A Verified_Clip no longer matches its hash | `reverify` and `frames.py` report it; `download` quarantines and re-fetches it. | Run errors |
| ffmpeg fails, no frames arrive, or the frame and `showinfo` counts differ | DECODE_FAILED for the Asset; extraction continues with the next clip. | `clip_metadata.csv`, run errors |
| Non-increasing PTS | `pts_monotonic = no`. The VFR rule still applies and the clip is still processed. | `clip_metadata.csv` |
| A sheet exceeds 10,000,000 bytes at quality 70 | The sheet is not written; the run fails for that Asset. | Run errors |
| The image total would pass 10,000,000,000 bytes | The tool stops before the write and reports the total. | Run errors, status `stopped` |
| No issued rules version, or an excluded Asset named at session start | `exposure.py start` refuses. | Console and run errors; no Exposure_Log row |
| A decision file has an unknown code, tier mismatch, incomplete gates or changed frame range | `build` fails naming the Shot ID and rewrites nothing. | Console, run errors |
| Detection re-run changes the boundaries of screened Shots | `build` fails until the change has a new rules version, a Deviation_Log entry and re-screening. | Console |
| Validator error, report mismatch, privacy guard failure or test failure | `verify.py` exits non-zero before writing the Execution_Log. | Console; Run_Manifest through `runlog.py` |
| The commit cannot be read from `.git` files | The commit is recorded as UNKNOWN with the reason. | Run_Manifest |
| The pilot decode check fails | The pilot run fails, and archival extraction waits until the decoder is fixed. | Run_Manifest, Pilot_Report |
| A pilot tolerance is missed | `not validated` with the failed check. Screening continues. | `pilot_results.csv`, Pilot_Report |
| Venv packages are missing | Venv-only tests are skipped with the reason "Private_Environment packages unavailable under <interpreter>: <module>". | Execution_Log "Skipped tests" |
