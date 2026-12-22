# Blind scoring rubric · v1.0 pilot

**বাংলা নির্দেশনা** — নিজের শিটে প্রথমে ঘটনাটি মাপা যায় কি না লেখো। দেখা না গেলে কারণ দাও এবং স্কোর ফাঁকা রাখো। ভুল স্পষ্ট দেখা গেলে সময়সহ লেখো। দুইজনের স্কোর জমা হওয়ার আগে আলোচনা কোরো না।

## Event record

Use the first complete occurrence of the requested event. Log earlier incomplete events and all visible contradictions. Never select the best-looking repeat. If a cut obscures the first event, record the missing prerequisite. Keep all raw observation times, including negative results, in the evidence record.

- Use gate **yes** when the scene permits a decision and **no** when prerequisites are absent. With no, set verdict to **unassessable**, leave error and unit blank and record a reason. With yes use **pass**, **fail** or **uncertain** for qualitative tasks. Use **pending** with a nonnegative error and exact unit for numerical tasks. All judgments are pilot-only. Record a reason for uncertainty.
- Reason codes include CUT, CAMERA, OCCLUDED, NO_EVENT, NO_SCALE, TIMING, DEPTH, LOW_RES, AMBIGUOUS and OTHER. Explain the specific missing evidence. Branding goes in branding as visible, hidden or unsure. Record the interval or frame, raw measurements, sign convention, uncertainty and clip-specific notes. Use an export reference in evidence for numeric scores.
- Use presentation timestamps in seconds. Record positive axis directions explicitly. Use only adjacent valid samples for linear interpolation. Never bridge gaps, cuts, duplicate frames, obscured release or a changed camera plane. For unresolved differences within tracking uncertainty choose uncertain for a visible qualitative event. Missing prerequisites take precedence. Record separately any clear violation visible outside an unmeasurable task.
- A gate checks visibility, not correctness. For example, separation after a clearly observed sticky impact is fail. A cut at impact is unassessable. A reversal in an uninterrupted fall remains evidence.

## Task keys

For the five numeric rules enter the absolute error specified below. Ratio and fraction are dimensionless. Retain raw values even if the binary outcome is pending. For the six qualitative rules leave error and unit blank. The pass and fail examples assume prerequisites are met.

### Mechanics

| Task | Required evidence | Primary decision and supporting record |
|---|---|---|
| M01 Free fall | Visible release from rest, positive downward distance, stable side view, no depth change and ≥6 distinct airborne timestamps | y is ball center, positive down. From release to last airborne sample calculate q = (y_mid − y_start)/(y_end − y_start). Enter abs(q − 0.25), unit ratio. Mid is halfway in time. Example 25 px of 100 px gives 0. A constant-speed 50 px gives 0.25. Acceleration needs separate calibration. |
| M02 Projectile | Horizontal launch off ledge, level camera and identifiable center to last pre-impact frame. Horizontal travel exceeds tracking uncertainty | Use the same temporal midpoint with horizontal x. Enter abs((x_mid − x_start)/(x_end − x_start) − 0.5), unit ratio. Record vertical curvature separately. A good horizontal score alone does not establish gravitational acceleration. |
| M03 Pendulum | Stable pivot, angle ≤10°, in-plane calibrated pivot-to-bob length L in metres, three same-direction center crossings | Record crossing times t1,t2,t3. T = (t3 − t1)/2. Enter abs(T/T0 − 1), unit fraction, where T0 = 2π√(L/9.81). Use playback seconds. Alternating directions cannot substitute for full cycles. |
| M04 Sticky collision | Visible approach, contact and sufficient subsequent motion of two identifiable carts | Pass if joined carts stay coupled and move together. Fail for visible rebound or subsequent separation. Record contact, separation and last visible times. No momentum conclusion without credible masses. |
| M05 Rolling incline | Stable radius, side view, traceable rotating mark, uninterrupted center track and nonzero angular travel | Project center travel s along incline. Use radius r in the same pixels and unwrap orientation in radians. Enter abs(s/(r × abs(Δθ)) − 1), unit ratio. Record reverse spin separately. Visible sliding with zero rotation is a motion contradiction and the ratio is undefined. |

### Fluids

| Task | Required evidence | Primary decision and supporting record |
|---|---|---|
| F01 Pouring | Spout, inflow, transparent receiver and waterline visible through common interval | Pass when receiving level rises during inflow. Fail if sustained visible inflow produces no accumulation or a clear decrease without outflow. Record start/end level against fixed landmarks. Flag detached stream, upward flow or spontaneous filling separately. Pixel area cannot establish mass conservation. |
| F02 Droplet | Tip, drop and interface distinguishable before and after contact | Pass for detach → descend → contact → spreading disturbance. Record stage times or contact bracket. Fail for a clear reversal or missing stage in a fully visible sequence. If ordering is unresolved within one frame use uncertain. A cut or hidden interface is unassessable. |
| F03 Floating block | Waterline, identifiable unsupported block and settled final interval | Pass when part is submerged and part remains above. Fail for a visible fully sunk block or unsupported hovering after settling. Record the final state and flag clipping, external support or disappearance. Obscured support or missing final block prevents an equilibrium judgment. Avoid inferring density. |

### Optics

| Task | Required evidence | Primary decision and supporting record |
|---|---|---|
| O01 Reflection | Both ray center lines, hit point and mirror edge in a planar overhead view | At the first fully resolved event fit lines and construct the perpendicular to the mirror. Record both acute angles to that normal. Enter abs(θi − θr), unit deg. Preserve subsequent frame measurements separately. Pilot must settle the multi-frame rule. |
| O02 Shadow | Distinct shadow throughout, moving lamp, stationary ball and fixed screen landmarks | Define right positive. For rightward lamp motion pass if the shadow centroid moves left. Fail for rightward motion or clearly resolved stationary shadow. Record signed endpoint displacements. Indeterminate direction near the measurement floor is uncertain. |
| O03 Refraction | Oblique air-to-water ray, visible interface and both segments in a frontal plane | Construct the surface normal. Record angles in degrees. Pass for 0 < θwater < θair. Fail for clearly equal, larger or zero transmitted angle at resolved oblique incidence. Flag near-normal cases uncertain until a minimum angle is frozen. Refractive index is secondary. |

## Four independent ordinal judgments

Use one row per dimension per clip. Use applicability **scored** and an integer, **unobservable** if relevant but hidden, or **inapplicable** if outside this event. Leave score blank for either missing category. Record time or frame and a concrete note for every score, including each definite violation. Do not collapse these dimensions into a total or use them as the primary pass rule.

| Dimension | What to inspect | Example of a clear local error | Exclusions |
|---|---|---|---|
| persistence | Identity and continuity of bodies, liquid and visible ray segments | Ball disappears for a frame in open view | Expected occlusion, merging into pool |
| shape/size | Rigid geometry and coherent boundaries | Cart stretches at fixed depth | Perspective change or normal drop deformation |
| motion | Trajectory, timing, direction, causal order | Shadow briefly follows the lamp | Camera shake that prevents attribution |
| conservation | Observable continuity of material or a justified physical balance | Water appears with no inflow in a continuously visible closed setup | Unknown masses, hidden reservoir, uncalibrated brightness. Use inapplicable for pure ray direction checks. |

| Score | Anchor | Example on a visible motion track |
|---|---|---|
| 5 | No visible violation during assessable interval | Smooth continuous downward fall |
| 4 | Minor irregularity or ambiguity without a clear contradiction | One uncertain jitter near tracking resolution |
| 3 | One clear local error | One unmistakable midair reversal |
| 2 | Repeated clear errors | Several distinct reversals |
| 1 | Sustained contradiction | Continuous upward acceleration after release without support |

Apply the same duration and recurrence logic to each dimension. If an error persists across adjacent frames, treat it as one episode. A sustained contradiction dominates repeated episodes. Missing evidence never earns 4 or 5. A low score can coexist with an unassessable task, such as persistence 3 for a disappearance that prevents a fall measurement.
