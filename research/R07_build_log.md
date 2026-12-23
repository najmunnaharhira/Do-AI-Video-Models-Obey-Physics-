# Documentation verification and draft file manifest

RUN-DOC-2026-12-23T04:07:48.010950+00:00 · Python 3.11.9 · base HEAD `65bd745164492acd9e95a96621819055152e37c6`

Command from repository root: `python -B research/tools/document_check.py --record`.
Checks passed for local links and seeded pilot order. No media inspection or independent reproduction.

## Manuscript inventory

Whitespace tokens after removing link destinations and section headings. Excludes title and revision header.

| Section | Words |
|---|---:|
| Abstract | 81 |
| Introduction | 46 |
| Related work | 64 |
| Methods | 150 |
| Results | 173 |
| Discussion | 121 |
| Controlled study status | 26 |
| Limitations and declarations | 49 |
| Evidence and disclosure | 40 |
| References | 51 |

3 references and 0 embedded Markdown figures. Native Markdown review only.

## Run results

Commands below use the research directory.

~~~text
python -B -m unittest discover -s tools -p test_*.py -v
test_applicability (test_outcomes.OutcomeTests.test_applicability) ... ok
test_denominator (test_outcomes.OutcomeTests.test_denominator) ... ok
test_interval (test_outcomes.OutcomeTests.test_interval) ... ok
test_kappa (test_outcomes.OutcomeTests.test_kappa) ... ok
test_counts (test_study.Checks.test_counts) ... ok
test_inventory (test_study.Checks.test_inventory) ... ok

----------------------------------------------------------------------
Ran 6 tests in 0.142s

OK
~~~

~~~text
python -B -m unittest discover -s evaluation -p test_*.py -v
test_bad_forms (test_score.Pilot.test_bad_forms) ... ok
test_kappa (test_score.Pilot.test_kappa) ... ok
test_round (test_score.Pilot.test_round) ... ok

----------------------------------------------------------------------
Ran 3 tests in 2.181s

OK
~~~

~~~text
python -B tools/checkpoint.py
{
  "archive": {
    "files": 62,
    "folders": 10,
    "seconds": 1994.972,
    "methods": {
      "Local grid": 34,
      "Drive frames": 28
    },
    "eligible": 0,
    "hashes_rechecked": []
  },
  "formula_controls": {
    "M01": [
      0.0,
      0.25
    ],
    "M02": [
      0.0,
      0.25
    ],
    "M03": [
      0.0,
      0.1
    ],
    "M05": [
      0.0,
      0.2
    ],
    "O01_degrees": [
      0,
      10
    ]
  },
  "main_slots": 264,
  "pilot_slots": 24,
  "attempts": 0,
  "ratings": 0,
  "measurements": 0
}
~~~

~~~text
python -B tools/precision.py
Verified planned prompts: 24 Main tasks: [('F', 3), ('M', 5), ('O', 3)]
n total half-width (percentage points), within-arm ICC 0, 0.1, 0.3
3 264 24.8 27.2 31.4
6 528 17.6 21.5 27.8
12 1056 12.4 18.0 25.7
~~~

~~~text
python -B tools/archive_focus.py
Archive files checked against inventory: 5
Video track seconds: 179.897666
Overview, focus, extra: 43 40 36
Frame presentations including repeats: 119
~~~

~~~text
python -B tools/archive_audit.py
Five case IDs and task mappings verified. Added manuscript sections agree across formats.
provider_label 24 ['Flow', 'Kling', 'Seedance', 'Wan']
candidate 12 ['Omni Flash 1.2', 'Veo 3.1 Lite']
Six matching prompt texts. Schedules are alternatives. No requests inferred.
Approximate 95% half-width in percentage points, independent blocks
Delivery 60%, pairs per task 3, correlations -0.25/0/0.50: 25.4 22.8 16.1
Delivery 60%, pairs per task 6, correlations -0.25/0/0.50: 18.0 16.1 11.4
Delivery 60%, pairs per task 12, correlations -0.25/0/0.50: 12.7 11.4 8.0
Delivery 90%, pairs per task 3, correlations -0.25/0/0.50: 27.6 24.7 17.5
Delivery 90%, pairs per task 6, correlations -0.25/0/0.50: 19.5 17.5 12.4
Delivery 90%, pairs per task 12, correlations -0.25/0/0.50: 13.8 12.4 8.7
Delivery 100%, pairs per task 3, correlations -0.25/0/0.50: 27.8 24.8 17.6
Delivery 100%, pairs per task 6, correlations -0.25/0/0.50: 19.6 17.6 12.4
Delivery 100%, pairs per task 12, correlations -0.25/0/0.50: 13.9 12.4 8.8
~~~

~~~text
python -B Q02/check_contrast.py
Five constructed checks passed. No empirical effect estimated.
~~~

~~~text
python -B tools/outcomes.py yields data/attempts.csv
{
  "status": "no eligible rows",
  "groups": []
}
~~~

~~~text
python -B tools/outcomes.py ratings data/ratings.csv
{
  "status": "no eligible rows",
  "groups": []
}
~~~

## SHA-256 of draft text and inputs

UTF-8 with BOM removed and line endings normalized to LF. These identify the working files at execution.

~~~text
3332f0a2eae2c41bbbbb2e5f9d059284cebcf76668b4aa71378ba22481c69fde  37_manuscript.md
7e397c722acb441abf06d123c68b131506c0e73c63f3e982a1d52a84c7182c1d  Physics_Manuscript.md
6cd7b96674360b8e7cf7ba3bfb1e17553d64ed02feedad56348ec554e59b4ecc  teaching_activity.md
87dcc4e22d42fc6c2bc0d24134588bd78b2d63c7e9d9b54da172ba71e8a7efb2  R04_raw_manifest.json
2b97362a15cad506f848b5ee05384e07c1092b8b4db948430d27b4495047908f  pilot/plan.csv
44e92ffc6eacb514a62222bb8fbffa12d5e50a64787107b9e417ec2cd1c68b58  Q02/check_contrast.py
bda39c4a36e6348a44e0308143374b7f6571260a598b24bb309aeed0b1c8c789  evaluation/score.py
73474427697a5d3850ae93b488823c263f654757e3356f65f7969f74dcd977a4  evaluation/test_score.py
c654ec03b25c9afb0c44e7ea901722929218a2e7604f9e9a8759804157d63f84  data/archive_screening.json
cba91b88ad14a9db1d049a311237d8f6ca22dbd3ccd3cb13b6ee2a11133c116b  data/archive_focus.csv
307253ec998ddbb0d057dc2ae90b72ded0a76d999efdab14616659bf0fb31c00  39_archive_focus.md
637554ce9fc86da88ef0dff5b4140285c0213d039910f9ac34a8a8f30d3bc510  data/proposed_order.json
9f75ccd570797f5cc9d2c12e4d3449e82d1b7e09f0795089f66079199f458b03  data/pilot_order.json
5707ab550aff1216d20d5e9df2f2d01b2d745f230449f1e916f60d77e497ab41  data/attempts.csv
f6c568551483f52ae829c9f7d143265d518b0c958f7a34053573e342455b22c5  data/ratings.csv
03376934edd7e7c8ef9bb43c3493aa9b2489d0d8df338e9da6acf7e072abc24d  data/measurements.csv
2fef0f0ed6c5746140ec109985ccf86a5c372b9924fb37b0e9fc42e4ac57e1bc  tools/archive_audit.py
c77376c91e6e600ff03b1756411541b9c63aec987a4c00cd6d3364d36c5a1f5c  tools/archive_focus.py
a60b2ae9b453e59c0dca1a07bd486c06507ef78aaba37a99ee0b1d8a38cc80a3  tools/checkpoint.py
e4f9d82af63ca6878b5cca5defdc054222750695c5042202e992753692f4b35e  tools/compare_pours.py
aa3e4f8384c2c7491b3d2f3f05ab39a3ef44f11fce65ca044add35ad776fadfe  tools/document_check.py
e7575f19d28c984fc6cfd1c1d0ad36a4bbd5867843e0d5461e058578d8d61296  tools/outcomes.py
5f80de0acba7b9da4e255d1461a90df0648e962a31ba939c5fdd79044f34fbef  tools/precision.py
6893183b1b53860a272b9b4827932261b5fbdb60d02daa5e8828267f7215e8b8  tools/study.py
0b277d2966e19b46c9779512963c656aeec3f70017b78f73a8115c24b97f147f  tools/test_outcomes.py
6f354ee8e20a45ff9c1ecc027ee407530bdffdd70f4cb0931adc93cb688ab9ff  tools/test_study.py
81c51c0437878050da7fe67fc8826f9ab5e8a88169a78d836dc179f4627262c8  tools/verify.py
~~~

## Word draft SHA-256

Computed on the exact DOCX bytes.

517ff6d7d597e043b6230edae37fe3184d17c9144c7305be87d65e28cb36dcc5
