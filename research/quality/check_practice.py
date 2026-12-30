"""Validate a completed private practice packet without inferring scores."""
import csv
from pathlib import Path
dims={'persistence','shape/size','motion','conservation'}
def read(p):
    with Path(p).open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))
def check():
    ids={r['blind_id'] for r in read('order.csv')}
    seen=set()
    for r in read('ratings.csv'):
        k=r['blind_id'],r['dimension']
        if k in seen or not r['rater'].strip(): raise ValueError(k)
        seen.add(k)
        a=r['applicability']
        if a not in ['scored','unobservable','inapplicable']:raise ValueError(k)
        if r['score'] not in (list('12345') if a=='scored' else ['']):raise ValueError(k)
        if not r['evidence'].strip() or (a=='scored' and not r['frame_range'].strip()):raise ValueError(k)
    if seen!={(i,d) for i in ids for d in dims}:raise ValueError('coverage')
    print('Ordinal fields complete. Check observations and event decisions manually.')
if __name__=='__main__':check()
