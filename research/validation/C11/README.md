# C11 · Plane mirror reflection

[Open in Colab](https://colab.research.google.com/github/najmunnaharhira/Do-AI-Video-Models-Obey-Physics-/blob/main/research/validation/C11/C11.ipynb) · [Ideal](C11.mp4) · [Deliberate +5° error](C11_offset.mp4) · [Metrics](results.csv) · [Frame measurements](tracks.csv)

Both methods separated the two synthetic conditions in this [O01](../../22_generation_prompts.md) measurement check. The gap is the reflected angle minus the incident angle, both measured from the mirror normal.

| Method | Ideal mean absolute gap | Ideal maximum absolute gap | Mean signed gap with +5° error |
|---|---:|---:|---:|
| Python | 0.0093° | 0.0337° | 5.0012° |
| Tracker engine | 0.0417° | 0.0859° | 5.0241° |

![Angles and framewise reflection residuals](motion.png)

## Reference and protocol

An orthographic top view uses a horizontal mirror, a vertical normal n and a fixed point of incidence at pixel (480, 440). The source sweeps from 20° to 65° over 3 seconds. Each video contains 91 samples at 30 Hz. The ideal outgoing direction is d − 2(d·n)n for unit incident direction d. The second clip rotates only that outgoing direction 5° farther from the normal. Bright markers make both endpoints and the contact point trackable. This is a geometric rendering of visible beams with no physical mist or scattering model.

OpenCV segments red pixels on each side and fits their principal axes independently. Tracker's Java TemplateMatcher tracks the three bright spots using frame-zero patches initialized by intensity. Endpoint-to-contact vectors give the two angles. Neither method imposes equality when measuring. Both assume the known mirror orientation. FFprobe checks timestamps. NumPy and OSP KnownPolynomial fit reflected versus incident angle for the Python and Tracker tracks respectively. A near-unit slope alone misses a constant offset. Use the signed and absolute gaps as well.

The two clips share geometry and encoding. Adjacent frames are correlated. This checks one error size under controlled visibility. It establishes neither an AI-video acceptance threshold nor human agreement.

## Reproduce

Run all Colab cells or run python reflection.py using Java 21, FFmpeg and FFprobe, Python, numpy, pandas, matplotlib, jpype1 and opencv-python-headless. The script downloads and verifies a pinned Tracker JAR and regenerates both videos, CSVs, plot and output ZIP. Encoder versions can affect the measurements.

Original video SHA-256 values

```
eab4a590ed4842bb7c783f2fb2b66b28d0c6affb63409373ced746052629dc28  C11.mp4
c7bd05b2c403620cef2cbb4f6e460df97ec8ab4410a927ef97edf781038d888a  C11_offset.mp4
```
