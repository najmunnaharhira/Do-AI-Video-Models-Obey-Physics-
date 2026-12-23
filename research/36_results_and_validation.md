# Which footage can the study use?

**Draft 3 update.** See [Table 2 and the discussion](Physics_Manuscript.md) for the five-case synthesis. A missing physical observation and missing request history are separate barriers. Even a recovered prompt would not reveal the hidden coffee level. Recovering the missing observations would still leave the per-request denominator unresolved.

20 December 2026 · DS001 · P10 archive feasibility review

**The screen covered 62 exports from ten folders, totaling about 33 minutes 15 seconds. Zero files qualified for the planned model-by-prompt comparison.** The archive does provide material for teaching raters to recognize occlusion, repeated footage and missing measurements. The denominator here counts exported files. A model success rate would require the original generation requests.

## Clips to use in a practice session

The [focused recheck](39_archive_focus.md) extends these practice windows and clarifies the phone and coffee landmarks.

| Representative and playback time | Rater exercise | Limit on interpretation |
|---|---|---|
| [ARCH-055](https://drive.google.com/file/d/1q48shbimpmr5NVSqOyf7zuXmmMpsXVJa/view?t=51s) · 51.17–52.25 s | Follow coffee from the spout to the cup. Mark where the caption overlaps the stream and when the stream is last visible. | Closest to F01. The opaque mug conceals its liquid level. Accumulation remains unobservable. |
| [ARCH-028](https://drive.google.com/file/d/1i7MmTPsGIZR1EnFoqmRIAzmyQUV-0RW3/view?t=21s) · 21–23 s | Track foreground water streaks relative to the digits. Mark changes in apparent shape. | The water is on a surface. F02 requires detachment from a tip, descent and contact with a pool. The shot also lacks the rays and normal needed for O03. |
| [ARCH-026](https://drive.google.com/file/d/1A_3UCDb7MaHuUkI3swGx2Ee4mtISDcBd/view?t=15s) · 15–16.7 s | Trace the vehicle as it passes behind the sign. Mark the occlusion boundary and stop at the cut. | Useful for object permanence. Flashing lights and perspective complicate the shadow geometry required by O02. |
| [ARCH-003](https://drive.google.com/file/d/1zMqx2LAkH-AN5UsIcRuQnHdcp2B7r1cN/view?t=10s) · 10–12.5 s | Follow the stylus tip relative to the phone bezel. Compare the two raters’ last confident frames. | Hand-driven motion cannot establish free fall or a projectile trajectory. |
| [ARCH-051](https://drive.google.com/file/d/1Kiq3JU5GPtzbKYXT3zqCOyJ-bKiPlyUX/view?t=3s) · 3–10 s | Inspect hand contact with the wall during body movement. Mark visible contact, separation and uncertain intervals. | Muscle forces and wall support prevent a passive pendulum interpretation. |

These five examples were selected after screening. Their role is to practice annotation. Each rater should view the original export independently before seeing suggested labels. Preserve the individual records, discuss discrepancies and revise ambiguous instructions before a separate pilot. No human scores have been collected.

## Repeated material

ARCH-053 through ARCH-057 appear to reuse the same pouring sequence. Use ARCH-055 once. The [per-file ledger](R04_screening.md) links to every edit. In order from 053 to 057, the approximate cue times are 52.5, 50.5, 51.5, 51.5 and 50.5 seconds. The same spout, mug, hands, camera framing and movement recur with shifted titles.

For four locally verified copies, 12 aligned grayscale frames per file were compared with ARCH-055 at 90 × 160 pixels. Mean absolute differences on the 0–255 scale were 0.287 for 054, 5.651 for 056 and 4.897 for 057. The reference compared with itself scored zero. ARCH-053 was compared visually. Titles, encoding and time offsets affect these values. This check supports grouping the sequence conservatively and cannot identify its original generator. Reproduce the comparison with Python 3.11, PyAV 18.1.1 and Pillow 13.0.0 using the command below. Name the exports by archive ID, such as ARCH-055.mp4.

```powershell
python research/tools/compare_pours.py "PATH_TO_ARCHIVE_FILES"
```

## Coverage and decision rules

The reviewer sampled each video across its duration. For 34 locally verified files a half-second grid was decoded and reviewed through contact sheets, compressing visually similar runs to representative frames. For 28 additional files the Drive video viewer provided frames at approximately five-second intervals, supplemented with intermediate frames and targeted checks. The illuminated signs received one-second sampling, with closer inspection of fog, rain and vehicle movement. All five pouring sequences received a two-frame-per-second check at 49–55 seconds, with a closer inspection of ARCH-055. Some brief events may have fallen between samples. The review covers visual eligibility, with no inference about audio, model identity or generation settings.

| Domain | Required evidence | What limited use |
|---|---|---|
| Mechanics M01–M05 | Free release, horizontal launch, timed passive swing, cart coupling or rolling marker | People, handheld props and moving vehicles dominate the footage. The screen found no task with the required release, geometry and uninterrupted observations. |
| Fluids F01–F03 | Visible accumulation, droplet impact sequence or cork waterline | Coffee, wet surfaces, mist and distant water lack the required visible endpoints. |
| Optics O01–O03 | Measurable ray paths or a controlled light–object–shadow setup | Ring glints, road reflections and moving lights lack known incidence and surface geometry or an isolated source. |

The ten folders supplied exports without a per-request experimental ledger. Folder labels identify two broad sources. The exact generating model, version, prompt condition, generation history and editing provenance remain unresolved. A physically implausible outcome in a valid future experiment must stay in the data. The present exclusion concerns task eligibility and provenance.

## What can proceed

Use the [paired prompts](22_generation_prompts.md) for a separate controlled pilot. Select one scene in each domain initially, for example M01, F01 and O01. One attempt per arm and provider label would require 24 pilot requests. This is a proposed resource estimate. Validate the tracking pipeline first using known trajectories, verify actual backend versions, credits and terms, and have both raters apply the rules independently. Freeze the revised design after the pilot. The [proposed order](data/proposed_order.json) contains 264 prospective main requests in 132 randomized two-arm blocks across four provisional labels, eleven tasks and three repetitions. The seed is 20261220. Regenerate the schedule if the roster or prompts change.
