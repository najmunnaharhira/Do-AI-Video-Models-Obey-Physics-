import csv, json, random, hashlib, re
from pathlib import Path
D = Path(__file__).resolve().parent

def read(path):
    with (D/path).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))

def save(path, rows):
    with (D/path).open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

def digest(s):
    return hashlib.sha256(s.encode()).hexdigest()

def build():
    doc=json.loads((D/'../data/proposed_order.json').read_text())
    prompts=doc['prompts']
    spec=(D/'../22_generation_prompts.md').read_text()
    arms=['plain','detailed']
    variants=read('variations.csv')
    tasks=[v['task'] for v in variants]
    assert len(set(tasks))==len(tasks)==11
    matrix=[]
    for v in variants:
        t=v['task']
        p,q=[prompts[t+'-'+a] for a in arms]
        assert q.startswith(p+' ') and q in spec and p in spec
        for factor in ['primary','calibration','appearance','environment']:
            plain=p if factor=='primary' else p+' '+v[factor]
            if factor=='calibration':
                plain=v[factor]+' Show the whole event'+p.split(' Show the whole event',1)[1]
            for arm,txt in zip(arms,[plain,plain+q[len(p):]]):
                family='Q03v1-'+t+'-'+factor
                matrix.append(dict(prompt_id=family+'-'+arm,family=family,domain=t[0],task=t,
                    split=factor if factor in ('primary','calibration') else 'robustness',
                    factor=factor,arm=arm,prompt=txt,sha256=digest(txt)))
    assert len({ ' '.join(r['prompt'].lower().split()) for r in matrix})==88
    requests=doc['requests']
    expected={(m,t,a,i) for m in ['Flow','Kling','Wan','Seedance'] for t in tasks for a in arms for i in (1,2,3)}
    assert len(requests)==len({r['planned_id'] for r in requests})==len(expected)
    for r in requests:
        expected.remove(tuple(r[k] for k in ('provider_label','task','arm','replicate')))
        assert r['prompt_id']==r['task']+'-'+r['arm']
        assert digest(prompts[r['prompt_id']])==r['prompt_sha256']
    rng=random.Random(303)
    slots=[]
    for phase,factors,subset in [('mini',['calibration'],['M01','F01','O01']),
        ('extension',['calibration'],[t for t in tasks if t[1:]!='01']),
        ('stress',['appearance','environment'],tasks)]:
        pairs=[(t,f) for f in factors for t in subset]
        rng.shuffle(pairs)
        for t,f in pairs:
            for a in rng.sample(arms,2):
                slots.append(dict(slot='S%02d'%(len(slots)+1),phase=phase,prompt_id='Q03v1-'+t+'-'+f+'-'+a,status='planned'))
    assert len(slots)==len(set(r['prompt_id'] for r in slots))==66
    assert set(r['prompt_id'] for r in slots)=={r['prompt_id'] for r in matrix if r['split']!='primary'}
    pilot=read('../pilot/plan.csv')
    overlap=sum(r['prompt_text'] in prompts.values() for r in pilot)
    archive=len(set(re.findall(r'ARCH-\d+', (D/'../R04_screening.md').read_text())))
    save('prompts.csv',matrix)
    save('optional_slots.csv',slots)
    print('Primary slots verified',len(requests),'Unique texts',len(matrix),'Optional per version',len(slots))
    print('Existing pilot exact overlaps',overlap,'of',len(pilot),'Archive IDs',archive,'Attempt rows',len(read('../data/attempts.csv')))

if __name__=='__main__':
    build()
