"""Read-only media inventory and attempt-ledger counts (standard library)."""
import argparse, csv, hashlib, sys
from collections import Counter
from pathlib import Path
MEDIA = {".mp4",".mov",".webm",".mkv",".avi",".m4v"}
def inventory(root):
    root = Path(root).resolve(strict=True)
    if not root.is_dir(): raise ValueError("Expected a folder")
    for p in sorted(root.rglob("*")):
        if p.is_file() and p.suffix.lower() in MEDIA:
            h = hashlib.sha256()
            with p.open("rb") as f:
                for block in iter(lambda:f.read(1048576),b""): h.update(block)
            yield [p.relative_to(root).as_posix(),p.stat().st_size,h.hexdigest()]
def counts(rows):
    totals, seen = Counter(), set()
    for row in rows:
        i = row["attempt_id"].strip()
        key = tuple(row[k].strip() for k in ("cohort","model_version","task","arm","status"))
        if not i or i in seen or not all(key): raise ValueError("Missing fields or duplicate ID: "+i)
        if key[0] not in ("archival","pilot","prospective") or key[2] not in "M01 M02 M03 M04 M05 F01 F02 F03 O01 O02 O03".split() or key[3] not in ("plain","detailed") or key[4] not in ("provider_failure","unassessable","pass","fail","unknown"): raise ValueError("Invalid cell: "+i)
        seen.add(i)
        totals[key]+=1
    return [list(k)+[n] for k,n in sorted(totals.items())]
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("mode",choices=("inventory","counts"))
    p.add_argument("path")
    a=p.parse_args()
    if a.mode=="inventory": out=[["relative_path","bytes","sha256"],*inventory(a.path)]
    else:
        with open(a.path,newline="",encoding="utf-8-sig") as f: out=[["cohort","model_version","task","arm","status","n"],*counts(csv.DictReader(f))]
    csv.writer(sys.stdout,lineterminator="\n").writerows(out)
