# C04 · Projectile motion

[Open in Colab](https://colab.research.google.com/github/najmunnaharhira/Do-AI-Video-Models-Obey-Physics-/blob/main/research/validation/C04/C04.ipynb) · [Video](C04.mp4) · [Measurements](tracks.csv) · [Fit results](results.csv)

The two automated methods recovered near-zero horizontal acceleration and vertical acceleration within 0.00072 m/s² of the reference on this synthetic clip. No acceptance threshold was applied.

![Reference and measured trajectories with position errors](trajectory.png)

## Design

A fixed camera views an ideal projectile without drag. The chosen launch velocities are 3.25 m/s right and 4.905 m/s up. With g = 9.81 m/s², x = 3.25t and y = 4.905t − 4.905t². The ball returns to launch height after 1 s. Its apex is 1.22625 m at 0.5 s. The 61 samples include both endpoints at 60 Hz. The scale is 300 px/m with launch pixel (140, 560). Rendering rounds positions to integer pixels.

## Measurement

FFprobe checked every timestamp. Python used OpenCV red centroids. Tracker's Java TemplateMatcher searched a fixed 52 px square template around each previous match using FFmpeg frames. Only the initial location was supplied. Both traced 61/61 frames. Python used NumPy and Tracker used OSP KnownPolynomial. For each coordinate fit A t² + B t + C freely, then report 2A and B. Peak time and height come from the vertical fit. The graph shows Euclidean position error against unrounded coordinates. The same scale and timing apply to both methods. This automated check does not measure human agreement or establish performance on AI videos.

## Reproduction

Run all Colab cells or run python projectile.py in this directory with Java 21, FFmpeg and FFprobe, Python, jpype1, numpy, matplotlib, pandas and opencv-python-headless. The script fetches a pinned Tracker build and checks its SHA-256. It regenerates the MP4, graph, CSVs and output ZIP. Different encoding builds can change pixel values. Original MP4 SHA-256 is 01b7fc755f7016d4c1abb1d16985c00ead086b028a651a1ffb22bd8e94534558.
