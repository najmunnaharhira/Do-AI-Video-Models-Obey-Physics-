# C06 · Perfectly inelastic collision

[Open in Colab](https://colab.research.google.com/github/najmunnaharhira/Do-AI-Video-Models-Obey-Physics-/blob/main/research/validation/C06/C06.ipynb) · [Control video](C06.mp4) · [Results](results.csv) · [Tracks](tracks.csv)

This synthetic control follows the [M04 sticky-cart scenario](../../22_generation_prompts.md). Two 1 kg carts move on a level air track with negligible external impulse. Red A approaches stationary blue B at 1.2 m/s. The couplers touch at 1 s. Conservation of momentum gives a common speed of 0.6 m/s. Total momentum stays at 1.2 kg·m/s while translational kinetic energy drops from 0.72 to 0.36 J. The 50% reduction depends on this choice of masses and initial velocities.

| Quantity | Reference | Python | Tracker engine |
|---|---:|---:|---:|
| Momentum change (kg·m/s) | 0 | 0.000127 | 0.000120 |
| Kinetic energy loss (J) | 0.360000 | 0.359981 | 0.360004 |
| Kinetic energy loss (%) | 50 | 49.98939 | 49.99002 |

![Cart positions and error over time](motion.png)

## Measurement

FFprobe checks 121 timestamps at 60 Hz spanning 0–2 s. Positions are measured rightward from the image edge at 320 px/m. Python uses OpenCV color centroids. Tracker's Java TemplateMatcher seeds two fixed 38 px square templates at the first marker centers and searches around each previous match in FFmpeg frames. Each method tracks both carts through contact. NumPy and Tracker's OSP KnownPolynomial independently estimate four slopes per method, with free intercepts. Frames 0–59 and 61–120 form the two fits. Frame 60 remains in the tracks. Neither fit imposes common final speed.

Momentum change is final minus initial. Energy loss is initial minus final. Signed restitution divides final B minus A speed by initial A minus B speed. A tiny negative estimate reflects fitting error near zero. Rendering rounds centers to pixels. Both methods use the same known masses, scale and contact time. This automated check measures recovery on ideal footage. It cannot establish human reliability or infer masses from generated footage.

## Reproduce

Use Run all in Colab or run python collision.py with Java 21, FFmpeg and FFprobe, Python, numpy, pandas, matplotlib, jpype1 and opencv-python-headless. The script downloads a pinned Tracker JAR and verifies its SHA-256. It regenerates the clip, plot, CSVs and output ZIP. Encoder builds may affect pixel values. Original MP4 SHA-256 is 4bfb25711d05143746eb38613bffb30c513dfc475764a6709b967b19552fab9a.
