"""Offline coordinator analysis for the three F01 practice clips only."""
from pathlib import Path
import csv, hashlib, json, re, sys
DIMS=('persistence','shape/size','motion','conservation')
def need(ok,msg):
    if not ok: raise ValueError(msg)
def read(p,fields):
    with p.open(encoding='utf-8-sig',newline='') as f:
        c=csv.DictReader(f)
        need(sorted(c.fieldnames or [])==sorted(fields.split()),f'{p.name}: wrong headers')
        for i,r in enumerate(c,2):
            need(None not in r and None not in r.values(),f'{p.name}:{i} malformed')
            if any(v.strip() for v in r.values()):
                yield {k:v.strip() for k,v in r.items()}
def stats(pairs):
    n=len(pairs)
    exact=sum(x==y for x,y in pairs)
    obs=sum(abs(x-y) for x,y in pairs)
    exp=sum(abs(x-y) for x,_ in pairs for _,y in pairs)
    return dict(paired=n,agree=exact,exact=exact/n if n else None,
                linear_kappa=1-n*obs/exp if exp else None)
def run(root):
    mapping={}; hashes={}; events={}; scores={}; flags=[]
    for row in read(root/'Coordinator.csv','rater blind_id supplement sha256'):
        r,b,s,h=[row[k] for k in ('rater','blind_id','supplement','sha256')]
        need(r in ('R1','R2') and re.fullmatch(r+'-0[123]',b) and b not in mapping,'bad blind ID')
        need(s in ('S01','S02','S03') and re.fullmatch('[0-9a-f]{64}',h) and
             hashes.setdefault(s,h)==h,'bad source linkage')
        mapping[b]=s
    need(len(mapping)==6 and len(set(hashes.values()))==3,'incomplete map')
    for r in ('R1','R2'):
        need({v for k,v in mapping.items() if k.startswith(r)}==set(hashes),'non-bijective')
        for x in read(root/(r+'_Events.csv'),'blind_id task gate verdict reason frame_range landmark measurement error unit uncertainty branding notes'):
            b=x['blind_id']; g=x['gate']; v=x['verdict']
            need(b in mapping and b.startswith(r) and b not in events and x['task']=='F01',b+' event key')
            need((g=='no' and v=='unassessable') or (g=='yes' and v in ('pass','fail','uncertain')),b+' gate/verdict')
            need(not x['error'] and not x['unit'],b+' qualitative only')
            need(x['reason'] or v in ('pass','fail'),b+' missing reason')
            if g=='yes' and not all(x[k] for k in ('frame_range','landmark','measurement')):
                flags.append(b+' verify time, reference and level observations')
            if x['branding'] not in ('visible','hidden','unsure'): flags.append(b+' verify branding')
            events[b]=x
        for x in read(root/(r+'_Ratings.csv'),'blind_id rater dimension applicability score frame_range evidence'):
            b=x['blind_id']; d=x['dimension']; a=x['applicability']; z=x['score']
            need(b in mapping and b.startswith(r) and x['rater']==r and d in DIMS and (b,d) not in scores,b+' rating key')
            need((a=='scored' and z in list('12345') and x['frame_range']) or
                 (a in ('inapplicable','unobservable') and not z),b+' invalid rating')
            need(x['evidence'],b+' missing evidence')
            scores[b,d]=x
    need(len(events)==6 and len(scores)==24,'incomplete returns')
    out={'scope':'F01 practice only; descriptive; verify exposure and evidence before use','review':flags}
    paired={d:[] for d in DIMS}; app={d:0 for d in DIMS}
    gate=verdict=both=conditional=0
    for s in sorted(hashes):
        a,b=sorted(k for k,v in mapping.items() if v==s)
        x,y=events[a],events[b]
        gate+=x['gate']==y['gate']
        verdict+=x['verdict']==y['verdict']
        if x['gate']==y['gate']=='yes':
            both+=1
            conditional+=x['verdict']==y['verdict']
        if x['verdict']!=y['verdict']: flags.append(s+' event disagreement')
        for d in DIMS:
            u,v=scores[a,d],scores[b,d]
            app[d]+=u['applicability']==v['applicability']
            if u['score'] and v['score']: paired[d].append((int(u['score']),int(v['score'])))
            if u['applicability']!=v['applicability'] or u['score']!=v['score']:flags.append(s+' '+d+' disagreement')
    out.update(total_clips=3,gate_matches=gate,all_verdict_matches=verdict,both_observable=both,
               observable_verdict_matches=conditional,dimensions={d:dict(stats(paired[d]),applicability_matches=app[d]) for d in DIMS})
    out['input_sha256']={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in
      [root/'Coordinator.csv']+[root/(r+'_'+k+'.csv') for r in ('R1','R2') for k in ('Events','Ratings')]}
    return out
if __name__=='__main__':
    print(json.dumps(run(Path(sys.argv[1])),indent=2))
