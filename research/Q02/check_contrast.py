"""Q02 constructed examples. No research data or third-party packages."""
from fractions import Fraction as F

def arm(assigned, issued, delivered, assessable, passed):
    """Resolved outcomes only. All counts come from one task, version and arm."""
    counts = assigned, issued, delivered, assessable, passed
    if any(type(v) is not int or v < 0 for v in counts) or list(counts)!=sorted(counts,reverse=True):
        raise ValueError("Expected nested nonnegative counts")
    def rate(a,b):
        return F(a,b) if b else None
    return dict(yield_per_issue=rate(passed,issued),
                delivery=rate(delivered,issued),
                coverage=rate(assessable,delivered),
                conditional=rate(passed,assessable),
                losses=[rate(issued-delivered,issued),rate(delivered-assessable,issued),
                        rate(assessable-passed,issued)],
                assigned_bounds=(rate(passed,assigned),rate(passed+assigned-issued,assigned)))

def contrast(p,d):
    if None in (p["yield_per_issue"],d["yield_per_issue"]):
        return "unavailable"
    change=d["yield_per_issue"]-p["yield_per_issue"]
    contributions=[a-b for a,b in zip(p["losses"],d["losses"])]
    assert sum(contributions)==change
    lo,hi=p["assigned_bounds"]
    low,high=d["assigned_bounds"]
    delta=None if None in (p["conditional"],d["conditional"]) else d["conditional"]-p["conditional"]
    return change,contributions,delta,(low-hi,high-lo)

if __name__=="__main__":
    p=arm(10,10,9,4,4)
    d=arm(10,10,9,8,6)
    result=contrast(p,d)
    assert result==(F(1,5),[0,F(2,5),-F(1,5)],-F(1,4),(F(1,5),F(1,5)))
    assert contrast(p,arm(10,5,5,4,3))[3]==(-F(1,10),F(2,5))
    assert contrast(p,arm(10,0,0,0,0))=="unavailable"
    assert contrast(p,arm(10,10,0,0,0))[2] is None
    try:
        arm(10,5,6,2,1)
    except ValueError:
        pass
    else:
        raise AssertionError("Accepted inconsistent counts")
    print("Five constructed checks passed. No empirical effect estimated.")
