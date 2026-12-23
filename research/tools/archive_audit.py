"""Cross-check the archive manuscript and alternative pilot schedules offline."""
from collections import Counter
import csv
from itertools import product
import json
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]


def rows(path):
    with (ROOT/path).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def verify():
    selected = rows("data/archive_focus.csv")
    md = (ROOT/"Physics_Manuscript.md").read_text(encoding="utf-8-sig")
    with ZipFile(ROOT/"Physics_Manuscript.docx") as doc:
        xml = ET.fromstring(doc.read("word/document.xml"))
    ns = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
    paragraphs = ["".join(t.text or "" for t in p.iter(ns+"t")) for p in xml.iter(ns+"p")]
    for start, end in [("## Abstract", "## 1."), ("After screening, we selected", "### 4.2"),
                       ("## 5.", "## References")]:
        for line in md[md.index(start):md.index(end)].splitlines():
            if not line or line.startswith("|---"):
                continue
            parts = line.strip("|").split("|") if line.startswith("|") else [line.removeprefix("## ").strip("*")]
            if any(part.strip() not in paragraphs for part in parts):
                raise ValueError("Missing in Word: " + line[:60])
    keys = [r["asset_id"] + " · " + r["task"] for r in selected]
    if len(keys) != 5 or any(md.count(k) != 1 or paragraphs.count(k) != 1 for k in keys):
        raise ValueError("Archive case mismatch")
    print("Five case IDs and task mappings verified. Added manuscript sections agree across formats.")
    main = json.loads((ROOT/"data/pilot_order.json").read_text())["requests"]
    alt = rows("pilot/plan.csv")
    prompts = {(r["task"], r["arm"]): r["prompt"] for r in main}
    expected = set(product(["M01","F01","O01"], ["plain","detailed"]))
    if set(prompts) != expected or any(r["prompt"] != prompts[r["task"],r["arm"]] for r in main):
        raise ValueError("Inconsistent provider prompts")
    for records, provider, key in [(main,"provider_label","planned_id"),(alt,"candidate","attempt_id")]:
        labels = {r[provider] for r in records}
        blocks = Counter((r[provider], (r["task"],r["arm"])) for r in records)
        if blocks != Counter(product(labels,expected)) or len(set(r[key] for r in records)) != len(records):
            raise ValueError("Duplicate IDs or incomplete task blocks")
        print(provider, len(records), sorted(labels))
    if len(main) != 24 or len(alt) != 12:
        raise ValueError("Revisit schedule crosswalk")
    if any(r["prompt_text"] != prompts[r["task"],r["arm"]] for r in alt):
        raise ValueError("Alternate schedule prompt mismatch")
    print("Six matching prompt texts. Schedules are alternatives. No requests inferred.")
    # Planning only. Independent blocks, correlated binary arms within a block.
    weights_squared = (1/5 + 1/3 + 1/3)/9
    print("Approximate 95% half-width in percentage points, independent blocks")
    for delivery in (0.60, 0.90, 1.00):
        p = delivery * 0.5
        for n in (3, 6, 12):
            widths = [196*(2*p*(1-p)*(1-r)*weights_squared/n)**0.5
                      for r in (-0.25, 0, 0.50)]
            print(f"Delivery {delivery:.0%}, pairs per task {n}, correlations -0.25/0/0.50:",
                  *(f"{v:.1f}" for v in widths))


if __name__ == "__main__":
    verify()
