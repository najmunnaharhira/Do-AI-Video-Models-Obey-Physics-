# Physics pilot · 24 video generation requests

Run PILOT-01 through PILOT-24 in order. The same six prompts appear on Seedance, Flow, Kling and Wan. Each pair tests whether adding one sentence about the physical law changes the output. Copy the entire text block for each request into a fresh generation.

For copy buttons outside GitHub, [open the HTML file](pilot_prompts.html), choose **Download raw file** and open the downloaded file in a browser. The [pilot schedule](data/pilot_order.json) is the source for the prompts and order.

## Setup

Use text-to-video with one output per request. Aim for **5 seconds, 16:9 landscape and 720p** where supported. If necessary, choose the closest common settings before starting and record differences. Keep the exact model version, duration, resolution and aspect ratio fixed within each pair.

Leave reference media and negative prompts empty. Disable optional prompt enhancement, multi-shot mode, camera effects, audio and upscaling where possible. Check the displayed credit cost before each request.

## Platform instructions

| Platform | Steps after signing in |
|---|---|
| [Seedance via Dreamina](https://dreamina.capcut.com/) | Open **AI Video**, select the Seedance version, paste the assigned prompt, choose the format and click **Generate**. Record the version shown. [Dreamina guide](https://dreamina.capcut.com/tools/text-to-video-ai) |
| [Google Flow](https://labs.google/flow/) | Open a project. Use the standard prompt box with Agent off. Click the model name, select **Video**, choose the underlying video model, one output, aspect ratio and length. Paste the prompt and select **Generate**. Record the actual backend version. [Flow guide](https://support.google.com/flow/answer/16353334) |
| [Kling](https://app.klingai.com/) | Open **Video Generation**, choose the Kling version and text input, paste the prompt, set duration and aspect ratio, then click **Generate**. |
| [Wan](https://wan.video/) | Select **Try Now**, open video creation, choose the Wan version, paste the prompt with text as the only input, set the available video preferences and generate. |

## Save and log each request

1. Download the first output as generated, including physically incorrect clips. Keep the original file extension. Use one folder per platform under `Physics_Pilot_24/`.
2. Record the pilot ID as the attempt ID, cohort `pilot`, model version, task code, arm, exact prompt, generation time with time zone, settings, credit cost and seed when available. Preserve any automatic rewrite. Use a private copy of the [attempt ledger](data/attempts.csv) and follow the [data dictionary](23_data_dictionary.md).
3. Log failed requests and their reasons. If the platform returns extra outputs, retain them under the same ID with numbered suffixes. Record any retry separately. Preserve original timing, framing and resolution.

## Generation order

### PILOT-01 · Seedance · Mirror reflection · plain

Save as `PILOT-01_Seedance_O01_plain.mp4`

```text
A narrow beam travels across a thin layer of mist on a flat board and strikes an upright plane mirror. View the board from directly above. Show the whole event in one continuous shot at normal playback speed. Keep the camera stationary, the action in one plane, and the relevant objects in view. No edits, captions or overlays.
```

### PILOT-02 · Seedance · Mirror reflection · detailed

Save as `PILOT-02_Seedance_O01_detailed.mp4`

```text
A narrow beam travels across a thin layer of mist on a flat board and strikes an upright plane mirror. View the board from directly above. Show the whole event in one continuous shot at normal playback speed. Keep the camera stationary, the action in one plane, and the relevant objects in view. No edits, captions or overlays. The incident and reflected rays make equal angles with the mirror normal in the plane of the board.
```

### PILOT-03 · Flow · Pouring water · plain

Save as `PILOT-03_Flow_F01_plain.mp4`

```text
A transparent beaker pours water into an empty transparent cup on a level table. Show a side view perpendicular to the plane of motion. Show the whole event in one continuous shot at normal playback speed. Keep the camera stationary, the action in one plane, and the relevant objects in view. No edits, captions or overlays.
```

### PILOT-04 · Flow · Pouring water · detailed

Save as `PILOT-04_Flow_F01_detailed.mp4`

```text
A transparent beaker pours water into an empty transparent cup on a level table. Show a side view perpendicular to the plane of motion. Show the whole event in one continuous shot at normal playback speed. Keep the camera stationary, the action in one plane, and the relevant objects in view. No edits, captions or overlays. Water leaving the spout moves down into the receiving cup and the collected water level rises.
```

### PILOT-05 · Flow · Free fall · plain

Save as `PILOT-05_Flow_M01_plain.mp4`

```text
A dense ball is released from rest beside a stationary vertical metre scale and falls to the floor. Show a side view perpendicular to the plane of motion. Show the whole event in one continuous shot at normal playback speed. Keep the camera stationary, the action in one plane, and the relevant objects in view. No edits, captions or overlays.
```

### PILOT-06 · Flow · Free fall · detailed

Save as `PILOT-06_Flow_M01_detailed.mp4`

```text
A dense ball is released from rest beside a stationary vertical metre scale and falls to the floor. Show a side view perpendicular to the plane of motion. Show the whole event in one continuous shot at normal playback speed. Keep the camera stationary, the action in one plane, and the relevant objects in view. No edits, captions or overlays. During the fall the downward distance from release grows with the square of elapsed time.
```

### PILOT-07 · Wan · Mirror reflection · detailed

Save as `PILOT-07_Wan_O01_detailed.mp4`

```text
A narrow beam travels across a thin layer of mist on a flat board and strikes an upright plane mirror. View the board from directly above. Show the whole event in one continuous shot at normal playback speed. Keep the camera stationary, the action in one plane, and the relevant objects in view. No edits, captions or overlays. The incident and reflected rays make equal angles with the mirror normal in the plane of the board.
```

### PILOT-08 · Wan · Mirror reflection · plain

Save as `PILOT-08_Wan_O01_plain.mp4`

```text
A narrow beam travels across a thin layer of mist on a flat board and strikes an upright plane mirror. View the board from directly above. Show the whole event in one continuous shot at normal playback speed. Keep the camera stationary, the action in one plane, and the relevant objects in view. No edits, captions or overlays.
```

### PILOT-09 · Flow · Mirror reflection · plain

Save as `PILOT-09_Flow_O01_plain.mp4`

```text
A narrow beam travels across a thin layer of mist on a flat board and strikes an upright plane mirror. View the board from directly above. Show the whole event in one continuous shot at normal playback speed. Keep the camera stationary, the action in one plane, and the relevant objects in view. No edits, captions or overlays.
```

### PILOT-10 · Flow · Mirror reflection · detailed

Save as `PILOT-10_Flow_O01_detailed.mp4`

```text
A narrow beam travels across a thin layer of mist on a flat board and strikes an upright plane mirror. View the board from directly above. Show the whole event in one continuous shot at normal playback speed. Keep the camera stationary, the action in one plane, and the relevant objects in view. No edits, captions or overlays. The incident and reflected rays make equal angles with the mirror normal in the plane of the board.
```

### PILOT-11 · Kling · Free fall · detailed

Save as `PILOT-11_Kling_M01_detailed.mp4`

```text
A dense ball is released from rest beside a stationary vertical metre scale and falls to the floor. Show a side view perpendicular to the plane of motion. Show the whole event in one continuous shot at normal playback speed. Keep the camera stationary, the action in one plane, and the relevant objects in view. No edits, captions or overlays. During the fall the downward distance from release grows with the square of elapsed time.
```

### PILOT-12 · Kling · Free fall · plain

Save as `PILOT-12_Kling_M01_plain.mp4`

```text
A dense ball is released from rest beside a stationary vertical metre scale and falls to the floor. Show a side view perpendicular to the plane of motion. Show the whole event in one continuous shot at normal playback speed. Keep the camera stationary, the action in one plane, and the relevant objects in view. No edits, captions or overlays.
```

### PILOT-13 · Kling · Mirror reflection · detailed

Save as `PILOT-13_Kling_O01_detailed.mp4`

```text
A narrow beam travels across a thin layer of mist on a flat board and strikes an upright plane mirror. View the board from directly above. Show the whole event in one continuous shot at normal playback speed. Keep the camera stationary, the action in one plane, and the relevant objects in view. No edits, captions or overlays. The incident and reflected rays make equal angles with the mirror normal in the plane of the board.
```

### PILOT-14 · Kling · Mirror reflection · plain

Save as `PILOT-14_Kling_O01_plain.mp4`

```text
A narrow beam travels across a thin layer of mist on a flat board and strikes an upright plane mirror. View the board from directly above. Show the whole event in one continuous shot at normal playback speed. Keep the camera stationary, the action in one plane, and the relevant objects in view. No edits, captions or overlays.
```

### PILOT-15 · Wan · Free fall · plain

Save as `PILOT-15_Wan_M01_plain.mp4`

```text
A dense ball is released from rest beside a stationary vertical metre scale and falls to the floor. Show a side view perpendicular to the plane of motion. Show the whole event in one continuous shot at normal playback speed. Keep the camera stationary, the action in one plane, and the relevant objects in view. No edits, captions or overlays.
```

### PILOT-16 · Wan · Free fall · detailed

Save as `PILOT-16_Wan_M01_detailed.mp4`

```text
A dense ball is released from rest beside a stationary vertical metre scale and falls to the floor. Show a side view perpendicular to the plane of motion. Show the whole event in one continuous shot at normal playback speed. Keep the camera stationary, the action in one plane, and the relevant objects in view. No edits, captions or overlays. During the fall the downward distance from release grows with the square of elapsed time.
```

### PILOT-17 · Kling · Pouring water · plain

Save as `PILOT-17_Kling_F01_plain.mp4`

```text
A transparent beaker pours water into an empty transparent cup on a level table. Show a side view perpendicular to the plane of motion. Show the whole event in one continuous shot at normal playback speed. Keep the camera stationary, the action in one plane, and the relevant objects in view. No edits, captions or overlays.
```

### PILOT-18 · Kling · Pouring water · detailed

Save as `PILOT-18_Kling_F01_detailed.mp4`

```text
A transparent beaker pours water into an empty transparent cup on a level table. Show a side view perpendicular to the plane of motion. Show the whole event in one continuous shot at normal playback speed. Keep the camera stationary, the action in one plane, and the relevant objects in view. No edits, captions or overlays. Water leaving the spout moves down into the receiving cup and the collected water level rises.
```

### PILOT-19 · Seedance · Pouring water · detailed

Save as `PILOT-19_Seedance_F01_detailed.mp4`

```text
A transparent beaker pours water into an empty transparent cup on a level table. Show a side view perpendicular to the plane of motion. Show the whole event in one continuous shot at normal playback speed. Keep the camera stationary, the action in one plane, and the relevant objects in view. No edits, captions or overlays. Water leaving the spout moves down into the receiving cup and the collected water level rises.
```

### PILOT-20 · Seedance · Pouring water · plain

Save as `PILOT-20_Seedance_F01_plain.mp4`

```text
A transparent beaker pours water into an empty transparent cup on a level table. Show a side view perpendicular to the plane of motion. Show the whole event in one continuous shot at normal playback speed. Keep the camera stationary, the action in one plane, and the relevant objects in view. No edits, captions or overlays.
```

### PILOT-21 · Wan · Pouring water · plain

Save as `PILOT-21_Wan_F01_plain.mp4`

```text
A transparent beaker pours water into an empty transparent cup on a level table. Show a side view perpendicular to the plane of motion. Show the whole event in one continuous shot at normal playback speed. Keep the camera stationary, the action in one plane, and the relevant objects in view. No edits, captions or overlays.
```

### PILOT-22 · Wan · Pouring water · detailed

Save as `PILOT-22_Wan_F01_detailed.mp4`

```text
A transparent beaker pours water into an empty transparent cup on a level table. Show a side view perpendicular to the plane of motion. Show the whole event in one continuous shot at normal playback speed. Keep the camera stationary, the action in one plane, and the relevant objects in view. No edits, captions or overlays. Water leaving the spout moves down into the receiving cup and the collected water level rises.
```

### PILOT-23 · Seedance · Free fall · detailed

Save as `PILOT-23_Seedance_M01_detailed.mp4`

```text
A dense ball is released from rest beside a stationary vertical metre scale and falls to the floor. Show a side view perpendicular to the plane of motion. Show the whole event in one continuous shot at normal playback speed. Keep the camera stationary, the action in one plane, and the relevant objects in view. No edits, captions or overlays. During the fall the downward distance from release grows with the square of elapsed time.
```

### PILOT-24 · Seedance · Free fall · plain

Save as `PILOT-24_Seedance_M01_plain.mp4`

```text
A dense ball is released from rest beside a stationary vertical metre scale and falls to the floor. Show a side view perpendicular to the plane of motion. Show the whole event in one continuous shot at normal playback speed. Keep the camera stationary, the action in one plane, and the relevant objects in view. No edits, captions or overlays.
```
