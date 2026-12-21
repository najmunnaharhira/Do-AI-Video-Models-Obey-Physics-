# C12 · Shadow formation

[Open in Colab](https://colab.research.google.com/github/najmunnaharhira/Do-AI-Video-Models-Obey-Physics-/blob/main/research/validation/C12/C12.ipynb) · [Ideal clip](C12.mp4) · [Reversed clip](C12_reversed.mp4) · [Metrics](results.csv) · [Frame data](tracks.csv)

Both methods recovered leftward shadow motion for all 90 rightward lamp steps in the ideal [O02](../../22_generation_prompts.md) control. Both detected same-direction motion for all 90 steps in the deliberately reversed control.

| Condition | Expected shift (mm) | Python (mm) | Tracker engine (mm) |
|---|---:|---:|---:|
| Ideal shadow | −382.747 | −383.000 | −383.005 |
| Reversed shadow | +382.747 | +383.000 | +383.006 |

![Lamp and shadow positions and departures from the physical model](motion.png)

## Reference geometry

A fixed orthographic section shows the point lamp as a bright marker, the stationary opaque sphere as a circle and the screen as a strip. Right is positive. The calibration is 1 mm/px. The lamp moves from x = 300 to 660 mm in 3 seconds, parallel to the screen. The ball center is at x = 480 mm. Its radius R is 35 mm. The axial lamp-to-center and lamp-to-screen distances h and D are 200 and 400 mm.

For lamp coordinate x, set u = 480 − x. Both boundary rays satisfy the tangent condition |u − hm| / √(1 + m²) = R for lateral slope m. Intersect each with the screen at x + Dm. The midpoint of these edges has slope 1 − Dh/(h² − R²) = −1.063185 versus lamp position. The radius explains the departure from a point-object projection. The negative control reverses only the shadow sequence, preserving the lamp motion. Width alone cannot distinguish the clips in this symmetric sweep.

## Measurements and limits

FFprobe verifies 91 samples per clip at 30 Hz. OpenCV finds the bright lamp centroid and the dark screen interval. Tracker's Java TemplateMatcher follows the lamp and two screen corners from initial patches seeded by intensity in the first frame. The right boundary is exclusive. Both methods compute midpoint and width from decoded edges. NumPy and Tracker's OSP KnownPolynomial fit midpoint versus measured lamp position. Opposite-step fraction counts strictly negative products of successive lamp and shadow increments.

Errors versus render compare against the intended continuous bounds of each clip before pixel rounding. Errors versus physics always use ideal projection. The reversed clip has mean absolute center error near 193.5 mm versus physics despite accurate edge tracking. Frames share geometry and are correlated. This synthetic test assumes sharp edges and known orientation. It does not establish performance with penumbra, perspective distortion or AI footage. Human ratings remain separate.

## Reproduce

Run all cells in Colab or run python shadow.py with Java 21, FFmpeg and FFprobe, Python, numpy, pandas, matplotlib, jpype1 and opencv-python-headless. The script downloads and verifies a pinned Tracker JAR, then regenerates the MP4s, plot, CSVs and output ZIP. Encoding versions can affect pixels.

Original SHA-256 values

```
890f5fa742d77260b25dc05d5e46d10156e37ee10ef63dd18d3defaee3beecc5  C12.mp4
4c89ef36f6add4674d5c82b565ec7503eda767b967bdf2850ece253c98f541f2  C12_reversed.mp4
```
