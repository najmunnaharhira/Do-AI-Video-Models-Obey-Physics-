# Synthetic measurement validation · C01–C13

Thirteen control IDs cover eleven tasks. C11–C13 each include an additional deliberately altered clip, giving 16 synthetic clips. No model-generated trials enter these measurements. The following selected metrics use one row per control. Units and definitions differ across tasks, so averaging the rows would be misleading.

| ID | Selected measure | Target | Python | Tracker |
|---|---|---:|---:|---:|
| C01 | Earth fall acceleration (m/s²) | 9.81 | 9.83259 | 9.83091 |
| C02 | Constant-speed acceleration (m/s²) | 0 | 0.00428 | 0.00416 |
| C03 | Reduced-gravity acceleration (m/s²) | 4.90 | 4.89052 | 4.89127 |
| C04 | Projectile vertical acceleration, up positive (m/s²) | −9.81 | −9.81049 | −9.81072 |
| C05 | Pendulum period (s) | 2.014694 | 2.014792 | 2.014810 |
| C06 | Translational energy loss (%) | 50 | 49.98939 | 49.99002 |
| C07 | Rolling distance residual RMS (mm) | 0 | 0.626 | 1.000 |
| C08 | Source discharge (mL/s) | 100 | 99.97959 | 99.97950 |
| C09 | Droplet flight duration (ms) | 142.784 | 142.769 | 142.823 |
| C10 | Submerged depth (mm) | 19.200 | 19.500 | 19.506 |
| C11 | Mean absolute angle difference (°) | 0 | 0.00928 | 0.04170 |
| C12 | Shadow displacement (mm) | −382.747 | −383.000 | −383.005 |
| C13 | Water index | 1.333 | 1.332964 | 1.336436 |

## Checks with deliberate violations

Both methods recovered near-zero acceleration for C02 and reduced gravity for C03. The C11 altered reflection produced mean signed gaps of 5.001° and 5.024°. The C12 reversed shadow moved with the lamp on all 90 steps. On C13 both methods measured bending away from the normal in all 91 altered frames. These tests cover specific deviations, with correlated frames inside each clip.

## Manuscript methods draft

We evaluated measurement recovery using synthetic controls with known geometry and timing across mechanics, fluids and optics. We encoded each scene as video and extracted measurements from decoded frames using Python image processing and Tracker's Open Source Physics Java libraries. The two pipelines shared calibration information. We compared task-specific estimates with analytic or simulated references and inspected the response to selected deliberate violations. We treated frames as repeated observations within clips and kept control results separate from model comparisons.

## Interpretation and remaining work

C08 used modeled airborne volume and excluded 18 early cup frames from Tracker measurements. C09 used a scripted disturbance. C10 settling estimates differed by 0.133 s under a 1 mm band. Optical controls assumed a known viewing plane. These results characterize automated recovery under controlled conditions. Independent blinded pilot ratings, reliability estimates and pilot-based scoring thresholds remain pending. Freeze the protocol before confirmatory collection.

[Source files and per-control documentation](https://github.com/najmunnaharhira/Do-AI-Video-Models-Obey-Physics-/tree/main/research/validation)
