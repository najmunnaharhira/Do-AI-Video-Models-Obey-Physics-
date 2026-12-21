# C08 · Pouring water

[Open in Colab](https://colab.research.google.com/github/najmunnaharhira/Do-AI-Video-Models-Obey-Physics-/blob/main/research/validation/C08/C08.ipynb) · [Video](C08.mp4) · [Metrics](results.csv) · [Frame data](tracks.csv)

This synthetic calibration control simplifies [F01](../../22_generation_prompts.md) by replacing the tilted beaker with a stationary metered outlet. It tests level measurement for vertical transfer into an empty cup. It does not simulate beaker rotation, splashing, refraction or turbulent flow.

| Quantity | Reference | Python | Tracker engine |
|---|---:|---:|---:|
| Source discharge (mL/s) | 100 | 99.9796 | 99.9795 |
| Cup gain (mL/s) | 102.6584 | 102.5931 | 102.5870 |
| Final level (cm) | 8 | 8 | 7.9998 |
| Final cup volume (mL) | 200 | 200 | 199.9954 |
| Balance RMS (mL) | 0 | 0.4575 | 0.4565 |

![Vessel volumes and balance residuals](motion.png)

## Model and timing

Two square vessels have 25 cm² internal area. The source begins with 225 mL and releases 100 mL/s from 0.3 to 2.3 s. The initial air gap is 15 cm, outlet speed 50 cm/s and gravity 981 cm/s². At cup height h solve 15 − h = 50τ + 981τ²/2 for flight time τ. The volume collected at time t equals cumulative discharge at t − τ. Iterate to consistency. As h rises, water spends less time in flight, so temporary cup gain exceeds discharge. After drainage the source holds 25 mL and cup holds 200 mL.

## Measurements and limits

FFprobe checks 91 timestamps at 30 Hz. Python measures the blue column away from the stream at 20 px/cm, counting zero for an empty cup. Tracker's Java TemplateMatcher follows the left wall and surface junction in both directions from frame 45, seeded at y = 120 and 432 px. Tracking stops near the floor to avoid interference. Source coverage is 91/91, cup coverage 73/91. Blank cup values in frames 0–17 remain missing. The shared fit window is frames 18–66 inclusive (0.6–2.2 s, shaded). NumPy and OSP KnownPolynomial estimate linear slopes separately. Cup reference gain uses the same regression window.

Volume equals area times height. The balance residual is measured source plus measured cup plus **modeled** jet minus 225 mL. The jet is derived from simulated volumes. This measures level recovery against a model, without independently measuring the airborne volume. The final balance uses no airborne water. Both RMS metrics use the common window. One pixel corresponds to 1.25 mL. Subpixel differences do not establish real-world precision or human reliability.

## Reproduce

Run all cells in Colab or run python pouring.py with Java 21, FFmpeg and FFprobe, Python, numpy, pandas, matplotlib, jpype1 and opencv-python-headless. The script downloads and verifies a pinned Tracker JAR then writes the video, CSVs, graph and output ZIP. Encoder versions may affect measurements. MP4 SHA-256 is e32bf7df3aa0f6c23ad742aecdda48b77983f4aaa4d478d27c2ed772f70e9066.
