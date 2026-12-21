# Zero-budget video physics pilot

Planning only. The researcher reports signing in to Flow. Account limits, model versions, downloads and independent raters remain unverified. No outputs are recorded here.

## Check access before spending credits

Open [Flow](https://labs.google/fx/tools/flow), check the account menu for the balance, then open a project and check the prompt box settings for the model and output cost. Record the displayed details in [access.csv](access.csv). Keep account screenshots private. Check research use and redistribution separately.

[Google's credit guide](https://support.google.com/flow/answer/16526234?hl=en) gives these planning estimates for a free account with 50 daily credits shared across models. Check the live quote each time.

| Candidate | One 6 s output at 720p | Six requests |
|---|---:|---:|
| Veo 3.1 Lite | 10 | 60 |
| Omni Flash 1.2 | 18 | 108 |

Cash ceiling is zero. Wait for free renewal when needed. Stop at a paywall or version change. If both estimates hold, try P01–04 on day one, P05–06 on day two, then two Omni requests per day over three days to keep pairs together. Kling and Hailuo are unchecked alternatives. Allocate fresh IDs before substituting a model.

## Collect paired requests

Use a working copy of [plan.csv](plan.csv). Start with P01 and P02. P07–12 are optional. Each model covers free fall, pouring and mirror reflection. The six texts come from the [prompt bank](../22_generation_prompts.md). Order follows Python random.Random(42) with three successive choices from ["plain", "detailed"] for the first arm of M01, F01 and O01, reused across models. This seed controls order only.

1. Verify the ID before submission. Set text only, one output, 6 seconds, 720p, 16:9 and enhancement off where available. Record actual settings and any automatic rewriting. Keep each pair identical except for the prompt.
2. Copy prompt_text into a fresh request. Record the actual submitted text, model label, credits, timestamps with timezone and generator seed if exposed. Leave unknown values blank.
3. Preserve every original download under its ID with its original extension. Record failures and refusals separately from poor visual results. Never replace a poor output with a preferred take.
4. Keep planned rows outside [attempts.csv](../data/attempts.csv). Transfer only issued requests using its first 12 fields and the study's status conventions. Preserve the extended log separately.

## Check measurement quality

Test Tracker export and scoring on known motion and a deliberately incorrect trajectory first. For example compare squared-time displacement with constant-speed motion from the same start and end positions. Check units, frame timing and calibration.

Give two raters independent copies of [ratings.csv](ratings.csv), each using their own code. Hide model and prompt labels where possible. Record visible intervals, uncertainty and missing evidence. For M01 measure vertical displacement against elapsed time squared. For F01 track receiving water level and flow direction. For O01 compare ray angles relative to the mirror normal. Keep ambiguous or unmeasurable cases explicit.

Compare independent measurements against the smallest effect of interest. If controls fail, revise the method or keep the outcome qualitative. Document thresholds, visibility rules, software versions, final prompt hashes and reviewer decisions before freezing the [protocol](../25_protocol.md). Exclude pilot clips from confirmatory analysis.
