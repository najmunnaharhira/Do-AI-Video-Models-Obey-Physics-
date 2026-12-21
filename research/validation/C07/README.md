# C07 · Rolling incline

[Open in Colab](https://colab.research.google.com/github/najmunnaharhira/Do-AI-Video-Models-Obey-Physics-/blob/main/research/validation/C07/C07.ipynb) · [Video](C07.mp4) · [Metrics](results.csv) · [Tracks](tracks.csv)

For the [M05 marked ball](../../22_generation_prompts.md), this synthetic control uses a uniform solid sphere released from rest on a 15° incline. Mass is 1 kg, radius R is 0.15 m and g is 9.81 m/s². Sufficient static friction and zero rolling resistance give I = 2mR²/5 and a = 5g sin(15°)/7. Rendering uses s = at²/2 and clockwise rotation φ = s/R. A fixed grid spans 0.10 m per square at 400 px/m.

| Quantity | Target | Python | Tracker engine |
|---|---:|---:|---:|
| Linear acceleration (m/s²) | 1.813582 | 1.813438 | 1.811851 |
| Angular acceleration (rad/s²) | 12.09055 | 12.09798 | 12.10035 |
| Final rotational energy (J) | 1.28932 | 1.29022 | 1.29033 |
| RMS of s − Rφ (mm) | 0 | 0.626 | 1.000 |

![Distance and rolling residuals](motion.png)

## Measurement

FFprobe checks 85 timestamps at 60 Hz from 0 to 1.4 s. OpenCV detects the red center and blue off-axis marker by color. Tracker's Java TemplateMatcher follows two fixed 24 px patches seeded in frame zero. The marker search follows the measured center shift. Both methods project center travel along the slope and unwrap the angle of the marker relative to the center. The marker offset of 38 px determines orientation. The physical rolling radius is 60 px.

Independent unconstrained quadratic fits to travel and angle use NumPy and Tracker's OSP KnownPolynomial respectively. Twice each quadratic coefficient gives acceleration. Final derivatives give v and ω. Energy residual is mv²/2 + Iω²/2 − mgs sin(15°). Rolling residuals compare independently measured distances s and Rφ over all frames. The control has no physical slip by construction. Residuals describe measurement error on this clip. Both methods share scale, radius, timing and slope. No human agreement, slipping-control sensitivity or AI video tolerance is established.

## Reproduce

Run all Colab cells or run python rolling.py with Java 21, FFmpeg and FFprobe, Python, numpy, matplotlib, pandas, jpype1 and opencv-python-headless. A pinned Tracker JAR is downloaded and checked automatically. The script regenerates the MP4, plot, CSVs and output ZIP. Encoder versions may affect measurements. Original MP4 SHA-256 is f852de9ea8cacd3a6a00f4b711e0382044e2f9c6c8aa49d967b83280df17c9f0.
