# Free-fall controls · Tracker engine verification

The Tracker Java library recovered three distinct accelerations from the original synthetic MP4s. All 111 frames were matched. The maximum absolute error against the simulated acceleration was 0.02091 m/s². No acceptance threshold was set.

| Clip | Target | Tracker engine | Python centroid | Absolute error vs target |
|---|---:|---:|---:|---:|
| C01 Earth gravity | 9.8100 | 9.8309 | 9.8326 | 0.0209 |
| C02 Constant speed | 0 | 0.0042 | 0.0043 | 0.0042 |
| C03 Reduced gravity | 4.9000 | 4.8913 | 4.8905 | 0.0087 |

All accelerations use positive downward m/s². C02 and C03 deliberately violate Earth free fall. Both are useful measurement controls.

## Method and limits

[validate.py](validate.py) calls Tracker's bundled OSP TemplateMatcher and KnownPolynomial directly via JPype, without the desktop interface. FFprobe verified 37 timestamps per clip from 0 to 0.600 s at 60 Hz. FFmpeg decoded a 160 px strip around the known vertical path. A fixed 52 × 52 px template at (640, 80) in frame zero located the ball by matching around the previous height. No color centroid measurements supplied positions to this fit.

The ruler spans 600 px over 2 m by construction. Upward displacement is (initial pixel y minus current pixel y) / 300. Fit all frames to A t² + B t + C with unconstrained coefficients. Downward acceleration is −2A. NumPy independently checked the coefficients. [Frame records](tracks.csv) include fitted displacement and residuals. [Results](results.csv) include input hashes, position RMSE in metres and absolute differences between methods.

Both methods share synthetic rendering, timing and scale. Agreement cannot establish independent human reliability, validate manual calibration or determine tolerances for AI footage. No GUI project, manual marks or second-rater results were produced.

## Reproduce

1. Run the [control notebook](../../notebooks/01_Ground_Truth_Validation.ipynb) and extract its ZIP. Encoding differences can change hashes. Compare against results.csv.
2. Install Java 21, FFmpeg with FFprobe, Python with numpy and jpype1. Save the [official distribution](https://raw.githubusercontent.com/OpenSourcePhysics/tracker/SwingJS/distribution/tracker.jar) as tracker.jar beside validate.py. The script checks the SHA-256 of the 20 December 2026 build. The upstream branch can change.
3. From a working copy of this directory run `python validate.py /path/to/extracted_folder`. This rewrites both CSVs. The original validation_results.csv supplies only the comparison column.
