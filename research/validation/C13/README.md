# C13 · Refraction from air into water

[Run in Colab](https://colab.research.google.com/github/najmunnaharhira/Do-AI-Video-Models-Obey-Physics-/blob/main/research/validation/C13/C13.ipynb) · [Ideal](C13.mp4) · [Wrong direction](C13_away.mp4) · [Metrics](results.csv) · [Frame records](tracks.csv)

Both methods recovered bending toward the normal in 91/91 ideal frames and 0/91 deliberately reversed frames. Each frame represents a different incident angle within one continuous sweep.

| Condition | Method | Mean absolute Snell error | Apparent index |
|---|---|---:|---:|
| Ideal | OpenCV | 0.0071° | 1.332964 |
| Ideal | Tracker | 0.0862° | 1.336436 |
| Away | OpenCV | 17.5863° | 0.923878 |
| Away | Tracker | 17.6261° | 0.923282 |

![Reference angles, measured rays and signed errors](motion.png)

## Geometry and controls

For [O03](../../22_generation_prompts.md), use a fixed frontal view and a horizontal water surface. Air and water indices are 1.000 and 1.333. The incident angle i increases from 20° to 65° over 3 s. Angles are measured from the vertical normal. Each MP4 has 91 samples at 30 Hz with verified timestamps. The ideal angle is r = arcsin(sin(i)/1.333). The deliberately incorrect angle is i + 5°, so its error relative to Snell’s law varies across the sweep. Its apparent index is a diagnostic of inconsistency with water.

## Measurement

OpenCV fits the principal axis of segmented red pixels above and below the interface separately. Tracker's Java TemplateMatcher follows three bright points initialized from frame zero. Vectors from the contact point to each endpoint give the angles. Both methods assume the same known interface orientation. The per-frame signed error is measured r minus the Snell prediction from measured i. Compare the transmitted angle with the rendered target separately to isolate tracking error.

The primary index estimate fits sin(i) against sin(r) through the origin using the sum of cross products divided by the sum of squared sin(r). The free-intercept diagnostic uses NumPy or Tracker's OSP KnownPolynomial. All reported angles are in degrees. The clips model ideal visible ray geometry. They omit perspective, realistic scattering and interface distortion. Correlated frames cannot establish independent trial accuracy, human agreement or an acceptance threshold for AI clips.

## Reproduce

Run all cells or run python refraction.py with Java 21, FFmpeg and FFprobe, Python, numpy, pandas, matplotlib, jpype1 and opencv-python-headless. The script fetches and verifies a pinned Tracker JAR and writes both videos, CSVs, plot and output ZIP. Different encoders can affect measurements.

Original SHA-256 values

```
5dc0c2e42fcfb613b72229b186986b4ebfe40426e8217624163b9023d743bd32  C13.mp4
368772e7303e7d0e1b5c9d395f054663c4c1f10344935fd5c23737d46ccdc797  C13_away.mp4
```
