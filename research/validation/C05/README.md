# C05 · Simple pendulum

[Run in Colab](https://colab.research.google.com/github/najmunnaharhira/Do-AI-Video-Models-Obey-Physics-/blob/main/research/validation/C05/C05.ipynb) · [Control video](C05.mp4) · [Results](results.csv) · [Frame measurements](tracks.csv) · [Center crossings](crossings.csv)

| Quantity | Reference | Python | Tracker engine |
|---|---:|---:|---:|
| Period (s) | 2.014694 | 2.014792 | 2.014810 |
| Gravity (m/s²), finite angle | 9.810000 | 9.809232 | 9.810095 |
| Gravity (m/s²), small-angle approximation | 9.810000 | 9.725197 | 9.726053 |

![Angular motion and tracking errors](motion.png)

## Design and measurement

An ideal point mass on a 1 m massless string starts at rest 15° from downward vertical. The simulation integrates θ″ = −(g/L) sin θ without damping and checks energy drift. The independent analytic period is T = 4 √(L/g) K(m), where K is the complete elliptic integral of the first kind and m = sin²(θ₀/2). The 301 samples span 0–10 s at 30 Hz. A fixed pivot at pixel (320,58) and 340 px/m define the calibration.

OpenCV tracks red centroids. Tracker's Java TemplateMatcher follows a fixed 52 px square patch initialized at the first bob location. Each method measures mean pivot distance and initial angle from decoded positions. Linear interpolation gives ten center crossing times. Twice the slope against crossing index estimates the period. Tracker uses OSP KnownPolynomial and Python uses NumPy. A shared Python calculation estimates g = L [4 K(m)/T]² using each method's measurements. Replacing 4 K(m) with 2π underestimates gravity by about 0.86% here.

This is a synthetic automated check with shared calibration and timing. It provides no human reliability estimate or AI video acceptance threshold.

## Reproduce

Run all notebook cells or run python pendulum.py with Java 21, FFmpeg and FFprobe, Python, scipy, numpy, pandas, matplotlib, jpype1 and opencv-python-headless. The script downloads and checks a pinned Tracker JAR. It regenerates the video, measurements, plot and output ZIP. Encoder versions can affect pixel values. Original MP4 SHA-256 is b9200b663156579ec073536c43555117576e900b8e268fcda61f2f10a6b5ffde.
