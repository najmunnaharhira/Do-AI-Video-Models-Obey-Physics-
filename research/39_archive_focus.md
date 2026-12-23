# What the five selected videos let us measure

**23 December 2026 · DS001 · exploratory archive follow-up.** The coffee pour is the closest match to a planned task. It shows liquid entering a mug, but the receiving level cannot be tracked. The ambulance provides the clearest example of an object becoming partly hidden and then visible again. Neither observation establishes a violation of a physical law.

## Time-coded observations

Times refer to the exported videos. Open the [original clip links](36_results_and_validation.md) with authorized Drive access. These notes are for discussion after practice scoring.

| File and observation | What the images establish | What remains unknown |
|---|---|---|
| **ARCH-003** · phone, 9.50–12.50 s | At 10.00 s the phone shows a grid. At 10.50 s it shows a list as the framing tightens. A dark stylus overlaps the lower screen at 11.00 s and moves upward by 11.50 s. A hand supports the device. | The screen change alone cannot identify a contact instant or a continuity error. Track the bezel separately from the moving tip. Without a release this is unsuitable for M01 free fall. |
| **ARCH-026** · ambulance, 14.75–17.00 s | At 15.25 s the front wheel is visible left of the illuminated sign. By 15.55 s its hub is obscured. The front of the vehicle emerges first. By 16.30 s the wheel is visible on the right, beyond the shrub. A vehicle frame at 16.75 s is followed by black at 16.833 s and a new view at 16.917 s. | Visibility of the body does not imply visibility of the hub. Stop tracking at the edit. Moving illumination, a changing viewpoint and multiple light sources prevent an isolated O02 shadow test. |
| **ARCH-028** · rain, 20.50–23.00 s | A wider view and enlarged sign overlap at 20.50 s. By 21.00 s the close view dominates. From 21.50 to 22.00 s a narrow streak crosses the upper numeral as the sign also shifts within the frame. | A streak projected over a digit does not locate the wet plane. No tip-to-pool sequence for F02 or pair of rays and interface normal for O03 is visible. Do not estimate droplet acceleration or a refractive index. |
| **ARCH-051** · wall exercise, 2.00–11.00 s | The head is near the wall at 3.00 s. The elbows extend and the head moves away by 4.00 s while the hands remain near the same wall positions. A similar change appears from 6.00 to 7.00 s. At 9.00–10.00 s the person is close again. | Apparent wall contact is a visual cue. The images do not give contact forces. The motion is actively driven and lacks a suspended bob or fixed length, so the repetition cannot test M03. |
| **ARCH-055** · coffee, 51.00–52.25 s | A printed page at 51.00 s gives way to a broad stream by 51.25 s. As the pot tips back, a thin stream is still visible at 52.033 s. A short lower trace remains around 52.067–52.100 s. By 52.133 s no connecting stream is apparent. | A caption crosses the stream and the opaque mug hides the waterline. The images support a change in stream visibility. They cannot determine the exact cessation time, accumulation, flow rate or mass balance. Leave the F01 endpoint unobservable. |

## Consequences for scoring

- **Choose a landmark before tracking.** In ARCH-026 the bumper and wheel emerge at different times. A rater following the bumper could mark the wheel as visible too early. Mark the last clear and first clear samples on either side of an occlusion and leave the gap unmeasured.
- **Separate camera movement from object movement.** In ARCH-028 use a printed numeral as a local reference after the transition. In ARCH-003 use the bezel. Neither reference calibrates physical distance.
- **Check the required cause and endpoint.** Recurring hand-supported movement is insufficient for a passive oscillator. A visible pour is insufficient for a rising-level test. Reserve failure labels for contradictions observable under the required conditions.

These are proposed training clarifications. The [protocol](25_protocol.md) and [request-level contrasts](Q02/design.md) remain unchanged. No request assignments, original prompts, independent ratings or model-level outcomes were recovered. These five purposively selected files belong to the original 62 and add zero trials. They are separate from the five similar coffee edits, of which only ARCH-055 was revisited here.

## How to audit the observations

The reviewer used Google Drive exports and the video-understanding frame viewer. The [sampling table](data/archive_focus.csv) gives the source dimensions, nominal frame rates, video-track durations, sampling rates and counts. The five video tracks total about 179.90 seconds. Frame sampling covered each whole export sparsely, then the selected window and closer views. There were 43 overview, 40 focus and 36 extra frame presentations. The total of 119 includes repeats. No audio was assessed.

| File | Additional sampling windows in seconds at requested frames/s |
|---|---|
| ARCH-003 | 10.50–11.60 at 2, larger view |
| ARCH-026 | 15.25–15.65 and 16.00–16.36 at 10, then 16.75–17.00 at 12 |
| ARCH-028 | 21.00–22.20 at 4 |
| ARCH-051 | 3.00–4.20 at 4 |
| ARCH-055 | 52.00–52.24 at 30, then 52.033333–52.14 at 30 at a larger size |

Overview frames used an 80-pixel short side. Closer views used 128–336 pixels. Request end times are exclusive. ARCH-028's focus window was clipped to the container duration, slightly longer than the video track. Displayed timestamps are rounded and may not uniquely identify decoded frames. Sampling can miss brief changes and compressed edges. This was one AI-assisted reading with prior knowledge of selection. It cannot substitute for two independent reviewers.

Run `python -B research/tools/archive_focus.py` from the repository root. It checks IDs, byte counts, time bounds and prior dispositions and sums the reported samples. File sizes matched the inventory. No new content hashes were computed. Reproducing the visual judgments requires access to the originals. No video or frame is included in this follow-up.
