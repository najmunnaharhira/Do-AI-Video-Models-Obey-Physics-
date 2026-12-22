"""Offline pilot preparation and paired review. Standard library only."""
import csv, json, math, secrets, sys
from collections import Counter
from pathlib import Path

TASKS = "M01 M02 M03 M04 M05 F01 F02 F03 O01 O02 O03".split()
UNITS = dict(M01="ratio", M02="ratio", M03="fraction", M05="ratio", O01="deg")
DIMS = ["persistence","shape/size","motion","conservation"]
R = "attempt_id,blind_clip_id,rater_code,dimension,score,applicability,timestamp_or_frame,notes".split(",")
E = "blind_clip_id,rater_code,task,gate,verdict,error,unit,reason,interval,evidence,branding".split(",")
KEY = ["attempt_id","blind_clip_id","task"]

def check(ok, msg):
    if not ok:
        raise ValueError(msg)

def read(path, fields):
    with open(path, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        check(reader.fieldnames == fields, str(path)+" header")
        for i,row in enumerate(reader,2):
            check(None not in row and None not in row.values(), f"{path} line {i}")
            yield {k:v.strip() for k,v in row.items()}

def write(path,fields,rows):
    with open(path,"x",newline="",encoding="utf-8") as f:
        w = csv.DictWriter(f,fields)
        w.writeheader()
        w.writerows(rows)

def prepare(key,dest):
    rows = list(read(key,KEY))
    check(rows,"Empty key")
    for field in KEY[:2]:
        values = [r[field] for r in rows]
        check(all(values) and len(values)==len(set(values)),field+" missing or duplicate")
    check(all(r["task"] in TASKS and r["attempt_id"]!=r["blind_clip_id"] for r in rows),"Task or masking error")
    dest.mkdir(parents=True,exist_ok=False)
    for who in "AB":
        secrets.SystemRandom().shuffle(rows)
        events = [dict(blind_clip_id=r["blind_clip_id"],rater_code=who,task=r["task"]) for r in rows]
        write(dest/f"{who}_events.csv",E,events)
        write(dest/f"{who}_ratings.csv",R,[dict(blind_clip_id=r["blind_clip_id"],rater_code=who,
              dimension=d) for r in rows for d in DIMS])
    write(dest/"roster.csv",["blind_clip_id","task"],
          [dict(blind_clip_id=r["blind_clip_id"],task=r["task"]) for r in rows])

def load(folder,who):
    events,ratings = {},{}
    for row in read(folder/f"{who}_events.csv",E):
        c,task = row["blind_clip_id"],row["task"]
        msg = who+" "+c+" event"
        check(c and c not in events and row["rater_code"]==who and task in TASKS,msg)
        check(row["interval"] and row["evidence"] and row["branding"] in ("visible","hidden","unsure"),msg)
        gate,v = row["gate"],row["verdict"]
        check(gate in ("yes","no"),msg)
        if gate=="yes" and task in UNITS:
            check(v=="pending" and row["unit"]==UNITS[task] and row["error"],msg)
            x = float(row["error"])
            check(math.isfinite(x) and x>=0,msg)
        else:
            allowed = ["unassessable"] if gate=="no" else ["pass","fail","uncertain"]
            check(v in allowed and not row["error"] and not row["unit"],msg)
        if gate=="no" or v=="uncertain":
            check(row["reason"],msg+" missing reason")
        events[c]=row
    for row in read(folder/f"{who}_ratings.csv",R):
        c,d = row["blind_clip_id"],row["dimension"]
        msg = who+" "+c+" "+d
        check(c in events and d in DIMS and (c,d) not in ratings,msg)
        check(row["rater_code"]==who and not row["attempt_id"] and row["notes"],msg)
        a,s = row["applicability"],row["score"]
        if a=="scored":
            check(s in list("12345") and row["timestamp_or_frame"],msg)
        else:
            check(a in ("unobservable","inapplicable") and not s,msg)
        ratings[c,d]=(a,s)
    check(events and len(ratings)==4*len(events),who+" incomplete dimensions")
    return events,ratings

def agreement(pairs):
    n=len(pairs)
    a,b = [Counter(pair[k] for pair in pairs) for k in (0,1)]
    observed = sum(abs(x-y) for x,y in pairs)
    expected = sum(abs(x-y)*a[x]*b[y] for x in a for y in b)
    return dict(n=n,counts_A=dict(a),counts_B=dict(b),
                exact=sum(x==y for x,y in pairs)/n if n else None,
                linear_kappa=1-observed*n/expected if expected else None)

def review(folder):
    roster = list(read(folder/"roster.csv",["blind_clip_id","task"]))
    ids = {r["blind_clip_id"]:r["task"] for r in roster}
    a,x = load(folder,"A")
    b,y = load(folder,"B")
    check(len(ids)==len(roster) and ids=={k:v["task"] for k,v in a.items()}==
          {k:v["task"] for k,v in b.items()},"Roster mismatch")
    issues,errors,dimensions = [],[],{}
    for c,task in ids.items():
        va,vb = a[c]["verdict"],b[c]["verdict"]
        if va!=vb or "uncertain" in (va,vb):
            issues.append([c,"verdict",va,vb])
        if va==vb=="pending":
            errors.append(dict(clip=c,task=task,unit=UNITS[task],
                abs_difference=abs(float(a[c]["error"])-float(b[c]["error"]))))
    for d in DIMS:
        pairs=[]
        for c in ids:
            left,right=x[c,d],y[c,d]
            if left!=right:
                issues.append([c,d,left,right])
            if left[0]==right[0]=="scored":
                pairs.append((int(left[1]),int(right[1])))
        dimensions[d]=dict(**agreement(pairs),excluded=len(ids)-len(pairs))
    return dict(clips=len(ids),dimensions=dimensions,review=issues,numeric_pairs=errors)

if __name__=="__main__":
    if len(sys.argv)==4 and sys.argv[1]=="prepare":
        prepare(Path(sys.argv[2]),Path(sys.argv[3]))
    elif len(sys.argv)==3 and sys.argv[1]=="review":
        print(json.dumps(review(Path(sys.argv[2])),indent=2,allow_nan=False))
    else:
        sys.exit("Use prepare KEY.csv NEW_FOLDER or review FOLDER")
