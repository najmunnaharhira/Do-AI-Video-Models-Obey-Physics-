# C09 · Water droplet

[Open in Colab](https://colab.research.google.com/github/najmunnaharhira/Do-AI-Video-Models-Obey-Physics-/blob/main/research/validation/C09/C09.ipynb) · [Video](C09.mp4) · [Metrics](results.csv) · [Frame data](tracks.csv) · [Events](events.csv)

This synthetic [F02 control](../../22_generation_prompts.md) tests whether two automated methods recover the trajectory of a single drop and whether a disturbance appears after contact.

| Metric | Reference | Python | Tracker engine |
|---|---:|---:|---:|
| Downward acceleration (m/s²) | 9.8100 | 9.8025 | 9.8281 |
| Flight duration (ms) | 142.784 | 142.769 | 142.823 |
| Contact speed (m/s) | 1.40071 | 1.40003 | 1.40208 |
| Position RMSE (mm) | 0 | 0.04154 | 0.06735 |

![Displacement and residuals](motion.png)

## Model and measurements

A spherical drop of radius 2 mm is released from rest at 0.100 s. The lower edge travels 0.100 m to the pool at 5000 px/m. Under constant g = 9.81 m/s² the reference flight time is sqrt(2h/g). First contact occurs at 0.242784 s from clip start. The clip has 157 samples at 240 fps. FFprobe verifies timestamps.

OpenCV tracks the blue centroid. Tracker's Java TemplateMatcher follows a 26 px square patch both ways from frame 36. The methods share a known release frame, calibration and the OpenCV disappearance boundary. The 35 fit frames are 24–58 inclusive. Unmeasured positions are blank. Displacements use each track's release position. NumPy and Tracker's OSP KnownPolynomial fit s = Au² + Bu + C versus time since release. Acceleration is 2A. Solve s = 0.100 m for the positive root and evaluate 2Au + B there.

## Timing and limits

The last visible drop at frame 58 and first absent drop at frame 59 bracket contact in (241.667, 245.833] ms. Both fitted times lie inside. The first dark crest above the surface at least 15 px right of center appears at frame 62 (258.333 ms). The 4.167 ms frame spacing limits direct timing precision. Subframe fits depend on the model.

The rendering removes the drop on contact and prescribes an expanding disturbance after a 12 ms delay. The event order checks the detector on this scripted case. No air drag, pinch-off, deformation, splash hydrodynamics or independent human ratings are modeled.

## Reproduce

Run all Colab cells or run python droplet.py with Java 21, FFmpeg and FFprobe, Python, numpy, pandas, matplotlib, jpype1 and opencv-python-headless. The script fetches a pinned Tracker JAR and verifies its SHA-256. It regenerates the video, CSVs, plot and output ZIP. Encoder versions can affect measurements. Original MP4 SHA-256 is b62167ce4c392444c5bca503d64f1822b5c23cda459a3a584d863f0de85696ce.
