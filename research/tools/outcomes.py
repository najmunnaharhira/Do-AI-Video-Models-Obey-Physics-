"""Descriptive checks for issued requests and independent ordinal ratings."""
import argparse
import csv
import json
from collections import Counter, defaultdict
from math import sqrt
from study import counts


def wilson(k, n):
    if not 0 <= k <= n or n == 0:
        raise ValueError("Expected valid counts and a positive denominator")
    p, z = k/n, 1.96
    center = p + z*z/(2*n)
    margin = z*sqrt(p*(1-p)/n + z*z/(4*n*n))
    return [max(0, (center-margin)/(1+z*z/n)), min(1, (center+margin)/(1+z*z/n))]


def yields(rows):
    groups = defaultdict(Counter)
    for cohort, model, task, arm, status, n in counts(rows):
        if cohort != "archival":
            groups[cohort, model, task, arm][status] += n
    for (cohort, model, task, arm), c in groups.items():
        n, k, u = sum(c.values()), c["pass"], c["unknown"]
        yield dict(cohort=cohort, model=model, task=task, arm=arm,
                   issued=n, by_status=dict(c), known_assessable=k+c["fail"],
                   usable_bounds=[k/n, (k+u)/n],
                   wilson95=None if u else wilson(k, n))


def agreement(pairs):
    n = len(pairs)
    if not n:
        return dict(pairs=0, exact=None, linear_kappa=None)
    a, b = map(Counter, zip(*pairs))
    observed = sum(abs(x-y) for x, y in pairs)/n
    expected = sum(abs(x-y)*a[x]*b[y] for x in a for y in b)/(n*n)
    return dict(pairs=n, exact=sum(x == y for x, y in pairs)/n,
                linear_kappa=1-observed/expected if expected else None)


def ratings(rows):
    groups, raters, mapping, reverse = defaultdict(dict), set(), {}, {}
    for r in rows:
        clip, dim, who, code, score, attempt = (r[k].strip() for k in
            ("blind_clip_id", "dimension", "rater_code", "applicability", "score", "attempt_id"))
        if not all((clip, who, attempt)) or dim not in ("persistence", "shape/size", "motion", "conservation"):
            raise ValueError("Missing key or unknown dimension")
        if mapping.setdefault(clip, attempt) != attempt or reverse.setdefault(attempt, clip) != clip:
            raise ValueError("Inconsistent blind key")
        if who in groups[dim, clip]:
            raise ValueError("Duplicate rating")
        raters.add(who)
        if code == "scored" and score in {"1","2","3","4","5"}:
            groups[dim, clip][who] = int(score)
        elif code in ("inapplicable", "unobservable") and not score:
            groups[dim, clip][who] = code
        else:
            raise ValueError("Invalid score or applicability")
    if len(raters) > 2:
        raise ValueError("Select two original raters")
    for dim in sorted({d for d, _ in groups}):
        cells = [v for (d, _), v in groups.items() if d == dim]
        pairs = [tuple(v[w] for w in sorted(raters)) for v in cells
                 if len(v) == 2 and all(isinstance(x, int) for x in v.values())]
        yield dict(dimension=dim, clips_with_entries=len(cells),
                   missing_second=sum(len(v) == 1 for v in cells),
                   counts_by_rater={w: dict(Counter(v[w] for v in cells if w in v))
                                    for w in sorted(raters)}, **agreement(pairs))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["yields", "ratings"])
    parser.add_argument("csv_path")
    args = parser.parse_args()
    with open(args.csv_path, newline="", encoding="utf-8-sig") as stream:
        result = list((yields if args.mode == "yields" else ratings)(csv.DictReader(stream)))
    print(json.dumps(dict(status="descriptive" if result else "no eligible rows", groups=result), indent=2))
