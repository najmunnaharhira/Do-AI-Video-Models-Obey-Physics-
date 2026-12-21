# C10 · Floating cork block

[Open in Colab](https://colab.research.google.com/github/najmunnaharhira/Do-AI-Video-Models-Obey-Physics-/blob/main/research/validation/C10/C10.ipynb) · [Video](C10.mp4) · [Results](results.csv) · [Frame data](tracks.csv)

The [F03](../../22_generation_prompts.md) synthetic control starts at first contact with still water. Both automated methods recover partial flotation with a small positive depth bias. Settling time is sensitive to pixel errors.

| Quantity | Reference | Python | Tracker engine |
|---|---:|---:|---:|
| Submerged depth (mm) | 19.200 | 19.500 | 19.506 |
| Submerged volume fraction (%) | 24.000 | 24.375 | 24.383 |
| Displaced volume (mL) | 184.32 | 187.20 | 187.26 |
| Inferred buoyancy (N) | 1.80818 | 1.83643 | 1.83702 |
| Time to remain within 1 mm (s) | 0.567 | 0.717 | 0.583 |

![Submerged depth and errors](motion.png)

## Model

A 12 × 8 × 8 cm upright rectangular block of density 240 kg/m³ starts at rest. The tank footprint is 40 × 20 cm. Water density is 1000 kg/m³ and g is 9.81 m/s². Let A be the block footprint, r its ratio to tank area, d the submerged depth and m the block mass. Volume conservation gives water rise rd and downward block travel (1−r)d. Archimedes' principle gives equilibrium depth m/(ρA) and block weight 1.8081792 N.

The clip uses the analytic damped step response with natural frequency √[ρgA/(m(1−r))] in rad/s and assumed damping ratio 0.22. This idealization excludes added mass, waves, tipping and water absorption. The damping and transient timing are illustrative. The model assumes Archimedes' principle, so the exercise checks measurement recovery.

## Measurement and limitations

FFprobe verifies 181 samples at 60 Hz over 3 s. OpenCV detects the bottom and water edges from color contrast. Tracker's Java TemplateMatcher follows a central marker and the waterline at the tank wall. The bottom is half the known height below the marker. Both methods use 2000 px/m and infer buoyancy as ρgAd. These are geometric estimates, without a force sensor or independent human ratings.

Equilibrium estimates average frames 120–180 inclusive. NumPy and OSP KnownPolynomial fit residual drift over this window. Peak depth and RMSE use all samples. Settling is the first sampled time after the last excursion outside ±1 mm of theoretical equilibrium through clip end. This demonstration band spans two pixels each way. Frames 39–42 show Python locating the bottom one pixel lower than Tracker, enough to delay the last threshold crossing. The subpixel mean depth bias is consistent with separately rounding the water and block edges. No AI-video acceptance threshold is implied.

## Reproduce

Run all Colab cells or run python floating.py with Java 21, FFmpeg and FFprobe, Python, numpy, pandas, matplotlib, jpype1 and opencv-python-headless. A pinned Tracker JAR is downloaded and checked. The script regenerates the video, plot, CSVs and output ZIP. Encoder versions can affect measurements. Original MP4 SHA-256 is 05ff92c1fa140153d982455d5c474f583f302b7aed9d3a2cbf15d5b4e0ab8b50.
