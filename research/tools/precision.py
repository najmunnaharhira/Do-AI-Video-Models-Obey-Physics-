"""Reproduce R05 precision scenarios and verify the pilot prompt crosswalk."""
from collections import Counter
from itertools import product
import json
from math import sqrt
from pathlib import Path

root = Path(__file__).resolve().parents[1] / "data"


def main():
    plan = json.loads((root / "proposed_order.json").read_text())
    pilot = json.loads((root / "pilot_order.json").read_text())["requests"]
    providers = {"Seedance", "Flow", "Kling", "Wan"}
    arms = {"plain", "detailed"}
    tasks = {r["task"] for r in plan["requests"]}
    cells = Counter((r["provider_label"], r["task"], r["arm"]) for r in plan["requests"])
    if cells != Counter(dict.fromkeys(product(providers, tasks, arms), 3)):
        raise ValueError("Unexpected main allocation")
    expected = Counter(product(providers, ["M01", "F01", "O01"], arms))
    if Counter((r["provider_label"], r["task"], r["arm"]) for r in pilot) != expected:
        raise ValueError("Unexpected pilot allocation")
    for i, row in enumerate(pilot, 1):
        key = row["task"] + "-" + row["arm"]
        if row["planned_id"] != f"PILOT-{i:02d}" or row["prompt"] != plan["prompts"][key]:
            raise ValueError(f"Pilot ID or prompt mismatch at {i}")
    domains = Counter(t[0] for t in tasks)
    sum_sq = sum(1 / n for n in domains.values()) / len(domains)**2
    print("Verified planned prompts:", len(pilot), "Main tasks:", sorted(domains.items()))
    print("n total half-width (percentage points), within-arm ICC 0, 0.1, 0.3")
    for n in (3, 6, 12):
        widths = [196 * sqrt(0.5 * sum_sq * (1 + (n-1)*rho) / n)
                  for rho in (0, 0.1, 0.3)]
        print(n, len(cells) * n, *(round(x, 1) for x in widths))


if __name__ == "__main__":
    main()
