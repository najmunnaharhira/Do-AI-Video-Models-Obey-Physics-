"""Verify public research records without media or changing the schedules."""
import argparse
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
import sys
from checkpoint import pilot

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT/path).read_text(encoding="utf-8-sig")


def run(*args):
    proc = subprocess.run([sys.executable, "-B", *args], cwd=ROOT,
                          capture_output=True, text=True)
    if proc.returncode:
        raise RuntimeError(proc.stdout + proc.stderr)
    return proc.stdout.strip(), proc.stderr.strip()


def report():
    rev = subprocess.check_output(["git","rev-parse","HEAD"],cwd=ROOT,text=True).strip()
    now = datetime.now(timezone.utc).isoformat()
    for path in [*ROOT.glob("*.md"), ROOT.parent/"HANDOFF.md", ROOT.parent/"README.md"]:
        for href in re.findall(r"\]\(([^)]+)\)", read(path)):
            if "://" not in href and not href.startswith(("#", "mailto:")):
                if not (path.parent/href.split("#")[0]).is_file():
                    raise ValueError(f"{path.name} missing {href}")
    plan = json.loads(read("data/proposed_order.json"))
    if pilot(plan)["requests"] != json.loads(read("data/pilot_order.json"))["requests"]:
        raise ValueError("Pilot order differs from seeded plan")
    out = ["# Documentation verification and draft file manifest", "",
           f"RUN-DOC-{now} · Python {sys.version.split()[0]} · base HEAD `{rev}`",
           "", "Command from repository root: `python -B research/tools/document_check.py --record`.",
           "Checks passed for local links and seeded pilot order. No media inspection or independent reproduction.",
           "", "## Manuscript inventory", "",
           "Whitespace tokens after removing link destinations and section headings. Excludes title and revision header.",
           "", "| Section | Words |", "|---|---:|"]
    md = read("37_manuscript.md")
    for section in md.split("\n## ")[1:]:
        title, body = section.split("\n",1)
        words = re.sub(r"\]\([^)]+\)", "]", body).split()
        out.append(f"| {title} | {len(words)} |")
    refs = re.findall(r"(?m)^- (P\d{3})\.", md)
    if set(refs) != set(re.findall(r"\bP\d{3}\b",md.split("## References")[0])):
        raise ValueError("Reference mismatch")
    out.extend(["",f"{len(refs)} references and {md.count('![')} embedded Markdown figures. Native Markdown review only.",
                "", "## Run results", "", "Commands below use the research directory."])
    for args in [("-m","unittest","discover","-s","tools","-p","test_*.py","-v"),
                 ("-m","unittest","discover","-s","evaluation","-p","test_*.py","-v"),
                 ("tools/checkpoint.py",), ("tools/precision.py",), ("tools/archive_focus.py",),
                 ("tools/archive_audit.py",), ("Q02/check_contrast.py",),
                 ("tools/outcomes.py","yields","data/attempts.csv"),
                 ("tools/outcomes.py","ratings","data/ratings.csv")]:
        stdout, stderr = run(*args)
        out.extend(["","~~~text","python -B " + " ".join(args),stdout or stderr,"~~~"])
    out.extend(["","## SHA-256 of draft text and inputs","",
                "UTF-8 with BOM removed and line endings normalized to LF. These identify the working files at execution.","","~~~text"])
    paths = ["37_manuscript.md","Physics_Manuscript.md","teaching_activity.md","R04_raw_manifest.json",
             "pilot/plan.csv","Q02/check_contrast.py","evaluation/score.py","evaluation/test_score.py",
             "data/archive_screening.json","data/archive_focus.csv","39_archive_focus.md",
             "data/proposed_order.json","data/pilot_order.json",
             "data/attempts.csv","data/ratings.csv","data/measurements.csv",
             *sorted(str(p.relative_to(ROOT).as_posix()) for p in (ROOT/"tools").glob("*.py"))]
    for path in paths:
        out.append(sha256(read(path).encode()).hexdigest()+"  "+path)
    out.extend(["~~~", "", "## Word draft SHA-256", "", "Computed on the exact DOCX bytes.", "",
                sha256((ROOT/"Physics_Manuscript.docx").read_bytes()).hexdigest(), ""])
    return "\n".join(out)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record", action="store_true")
    args = parser.parse_args()
    result = report()
    if args.record:
        (ROOT/"R07_build_log.md").write_text(result, encoding="utf-8")
    print(result)
