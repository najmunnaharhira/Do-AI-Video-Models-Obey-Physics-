"""Reproduce archive counts, validate draft allocations and exercise numeric controls."""
import argparse
from collections import Counter
import csv
from datetime import datetime, timezone
import hashlib
from itertools import product
import json
from math import isclose, pi, sqrt
from pathlib import Path
import platform
import random
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
LABELS = ["Seedance", "Flow", "Kling", "Wan"]
TASKS = "M01 M02 M03 M04 M05 F01 F02 F03 O01 O02 O03".split()
ARMS = ["plain", "detailed"]


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def read(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8-sig"))


def archive(folder):
    raw = read("R04_raw_manifest.json")["files"]
    rows = read("data/archive_screening.json")
    records = {row["asset_id"]: row for row in rows}
    check(len(records) == len(rows) == len(raw) == 62, "Archive count mismatch")
    for key in ["asset_id", "drive_id", "drive_sha256"]:
        check(len({item[key] for item in raw if item[key]}) == len(raw), key)
    verified = []
    for item in raw:
        key = item["asset_id"]
        row = records[key]
        check(type(row["primary_eligible"]) is bool and row["duration_seconds"] > 0, key)
        if folder and (folder / (key + ".mp4")).is_file():
            path = folder / (key + ".mp4")
            check(digest(path) == item["drive_sha256"], "Hash mismatch " + key)
            verified.append(key)
    return dict(files=len(raw), folders=len({item["folder_id"] for item in raw}),
                seconds=round(sum(row["duration_seconds"] for row in rows), 3),
                methods=Counter(row["method"] for row in rows),
                eligible=sum(row["primary_eligible"] for row in rows),
                hashes_rechecked=verified)


def validate(schedule):
    prompts = schedule["prompts"]
    rows = schedule["requests"]
    check(len(prompts) == 2 * len(TASKS), "Unexpected prompts")
    for task in TASKS:
        plain = prompts[task + "-plain"]
        check(prompts[task + "-detailed"].startswith(plain + " "), task)
    expected = Counter(product(LABELS, TASKS, range(1, 4), ARMS))
    actual = Counter()
    for index, row in enumerate(rows, 1):
        key = row["task"] + "-" + row["arm"]
        check(row["planned_id"] == f"PLAN-{index:03}" and row["prompt_id"] == key, key)
        check(hashlib.sha256(prompts[key].encode()).hexdigest() == row["prompt_sha256"], key)
        block = row["provider_label"], row["task"], row["replicate"]
        if index % 2:
            first = block
        else:
            check(block == first, "Unpaired schedule")
        actual[(*block, row["arm"])] += 1
    check(actual == expected, "Unbalanced allocation")


def pilot(schedule):
    # Design-only rows. Keep these out of the actual attempt ledger.
    seed = 20261221
    rng = random.Random(seed)
    blocks = list(product(LABELS, ["M01", "F01", "O01"]))
    rng.shuffle(blocks)
    rows = []
    for label, task in blocks:
        for arm in rng.sample(ARMS, 2):
            prompt = schedule["prompts"][task + "-" + arm]
            rows.append(dict(planned_id=f"PILOT-{len(rows)+1:02}", provider_label=label,
                             task=task, arm=arm, prompt=prompt))
    return dict(status="draft, unissued", seed=seed, requests=rows)


def midpoint_error(track, target):
    if len(track) < 6 or any(a[0] >= b[0] for a, b in zip(track, track[1:])):
        raise ValueError("Need at least six increasing timestamps")
    start, end = track[0], track[-1]
    distance = end[1] - start[1]
    if distance == 0:
        raise ValueError("Unresolved displacement")
    mid = (start[0] + end[0]) / 2
    for (t0, y0), (t1, y1) in zip(track, track[1:]):
        if t0 <= mid <= t1:
            position = y0 + (y1 - y0) * (mid - t0) / (t1 - t0)
            return abs((position - start[1]) / distance - target)


def controls():
    times = [0, .1, .3, .5, .6, .9, 1]
    fall = [(t, 20 + 100*t*t) for t in times]
    uniform = [(t, 20 + 100*t) for t in times]
    def period_error(elapsed):
        return abs(elapsed / 2 / (2 * pi * sqrt(1 / 9.81)) - 1)

    pairs = {
        "M01": [midpoint_error(fall, .25), midpoint_error(uniform, .25)],
        "M02": [midpoint_error(uniform, .5), midpoint_error(fall, .5)],
        "M03": [period_error(4.012133361421295), period_error(4.413346697563425)],
        "M05": [abs(s / (10 * 2) - 1) for s in (20, 24)],
        "O01_degrees": [abs(35 - reflected) for reflected in (35, 45)],
    }
    for key, expected in zip(pairs, [.25, .25, .1, .2, 10], strict=True):
        good, altered = pairs[key]
        check(abs(good) < 1e-8 and isclose(altered, expected, abs_tol=1e-8), key)
    return {key: [round(value, 6) for value in pair] for key, pair in pairs.items()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--media", type=Path)
    parser.add_argument("--record", action="store_true")
    args = parser.parse_args()
    if args.media:
        check(args.media.is_dir(), "Invalid media directory")
    schedule = read("data/proposed_order.json")
    validate(schedule)
    draft = pilot(schedule)
    report = dict(archive=archive(args.media), formula_controls=controls(),
                  main_slots=len(schedule["requests"]), pilot_slots=len(draft["requests"]))
    for name in ("attempts", "ratings", "measurements"):
        with (ROOT / "data" / (name + ".csv")).open(encoding="utf-8-sig", newline="") as stream:
            report[name] = sum(1 for _ in csv.DictReader(stream))
    print(json.dumps(report, indent=2))
    if args.record:
        inputs = ["R04_raw_manifest.json", "data/archive_screening.json",
                  "data/proposed_order.json", "tools/checkpoint.py",
                  "data/attempts.csv", "data/ratings.csv", "data/measurements.csv"]
        stamp = datetime.now(timezone.utc).isoformat()
        manifest = dict(run_id="RUN-" + stamp, status="passed", python=platform.python_version(),
                        base_commit=subprocess.check_output(["git","rev-parse","HEAD"],cwd=ROOT,text=True).strip(),
                        command="python research/tools/checkpoint.py" + (" --media PRIVATE_FOLDER" if args.media else "") + " --record",
                        input_sha256={name: digest(ROOT / name) for name in inputs}, results=report)
        path = ROOT / "data/pilot_order.json"
        path.write_text(json.dumps(draft, indent=2) + "\n", encoding="utf-8")
        manifest["output_sha256"] = {"data/pilot_order.json": digest(path)}
        (ROOT / "R06_run_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
