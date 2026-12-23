"""Check DS001 follow-up records without accessing or publishing the footage."""
from pathlib import Path
import csv
import json
from decimal import Decimal

root = Path(__file__).resolve().parents[1]


def load(name):
    return json.loads((root / name).read_text(encoding="utf-8-sig"))


def check():
    archive = {r["asset_id"]: r for r in load("R04_raw_manifest.json")["files"]}
    screen = {r["asset_id"]: r for r in load("data/archive_screening.json")}
    with (root / "data/archive_focus.csv").open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    ids = [r["asset_id"] for r in rows]
    if sorted(ids) != ["ARCH-003", "ARCH-026", "ARCH-028", "ARCH-051", "ARCH-055"]:
        raise ValueError("Unexpected or repeated archive IDs")
    for r in rows:
        key = r["asset_id"]
        if int(r["bytes"]) != archive[key]["bytes"] or screen[key]["primary_eligible"] is not False:
            raise ValueError(f"Inventory or eligibility discrepancy for {key}")
        if not 0 <= float(r["focus_start"]) < float(r["focus_end"]) <= float(r["video_seconds"]) + 0.05:
            raise ValueError(f"Check playback interval for {key}")
    print("Archive files checked against inventory:", len(rows))
    print("Video track seconds:", sum(Decimal(r["video_seconds"]) for r in rows))
    totals = [sum(int(r[k]) for r in rows) for k in
              ("overview_samples", "focus_samples", "extra_samples")]
    print("Overview, focus, extra:", *totals)
    print("Frame presentations including repeats:", sum(totals))


if __name__ == "__main__":
    check()
