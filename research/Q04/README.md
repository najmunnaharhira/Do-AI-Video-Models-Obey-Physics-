# Q04 · Prompt engineering and structured evidence

Revision 1 • Prospective protocol and offline tests. No model calls, video scores or new generation arms. This preserves the [Q02 contrast](../Q02/design.md) and [Q03 sampling plan](../Q03/README.md). The pilot decision remains open.

## Generation

Use [Q03 prompts](../Q03/prompts.csv) for generation. Select the scheduled family and arm by ID. Send only the prompt cell. Never paste a measurement card, exemplar, negative prompt, answer key or intermediate reasoning into the generator. Keep version, duration, resolution, mode, seed policy and enhancement settings fixed within a pair. Disable automatic rewriting when possible. Record original, submitted and provider-displayed text separately. If rewriting is hidden, mark it unknown. Retain drifted attempts and flag them for sensitivity review. Never regenerate selectively.

[Audit](audit.csv) records 11 primary, 11 calibration and 22 robustness pairs. All 88 source hashes match their Q03 records. Each detailed text is exactly the paired plain text plus a space and its [specified law sentence](../21_data_or_stimulus_spec.md). The 22 primary texts also match the proposed order. Added length spans 9–18 whitespace-delimited words. The treatment estimates the effect of adding the whole sentence. Length, specificity and physics content cannot be disentangled. Plain scenes already constrain some outcomes, particularly rolling without slip and sticky coupling. Interpret those contrasts as incremental cue effects. Do not infer internal reasoning.

## Independent evidence collection

1. A coordinator assigns a blind ID and strips provider, arm, filenames and prompt metadata. Preserve an index map to the original frames. Keep the private linkage outside the rater packet. Use only authorized footage.
2. Two human raters score independently before seeing automated outputs. For an optional model review, supply only the anonymous clip with indexed frames, permitted calibration data and the single matching value from [cards.json](cards.json). Use a fresh session per clip. Use identical cards and sampling across reviewers. Record model/version, date, frame selection, settings and raw response privately. No access to video means no visual conclusion.
3. Validate the JSON locally. Preserve invalid responses as format failures. Never convert them into physical failures. Independently inspect cited frames, check required event coverage and recompute numerical claims from tracks. Reject unsupported observations even if the JSON passes. A card exposes expected physics and can bias model judgments. Keep these diagnostics separate from independent human reliability and final outcomes.
4. On calibration material only, compare the same clips against a shorter instruction using the same output contract and task key. Remove only the sentence beginning “Use only accessible frames” for that baseline. Counterbalance order in isolated sessions. Tabulate valid responses / calls, unsupported observations / checked observations, and correct abstentions / independently judged unobservable clips. Report raw counts, missing coverage and paired differences by task. Leave zero denominators undefined. Freeze the card version before evaluation. No accuracy improvement is claimed.

### Worked example

For M01 with a cropped release, the first visible position cannot establish initial rest. A synthetic response for a clip of at least one frame follows.

```json
{"task":"M01","status":"unassessable","evidence":[{"frame":0,"observation":"Ball is already airborne at the first frame."}],"measurement":null,"limitation":"Release from rest is outside the clip."}
```

For an observable M01 clip, verify six distinct airborne timestamps and all other gates. A midpoint displacement of 30 pixels over 100 pixels gives an absolute deviation of |0.30 − 0.25| = 0.05, dimensionless. This arithmetic example sets no pass threshold.

## Reproduction

From research/Q04 with Python 3.9+ and the sibling inputs in the repository or ZIP, run

```sh
python q04.py
python -m unittest -v test_q04
python q04.py M01 180 response.json
```

The first command rebuilds audit.csv and cards.json. The second exercises two accepted and ten rejected synthetic structures per task. The third uses your own file and actual decoded frame count in place of 180. Frame numbers must increase and lie in the supplied range. The checker validates structure and bounds only. It cannot confirm what a frame shows, whether all stages were sampled or whether a measurement is correct.
