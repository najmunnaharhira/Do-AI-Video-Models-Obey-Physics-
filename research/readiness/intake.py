"""Private source reconciliation. No identity, prompt or link is printed."""
import csv,json,sys
from pathlib import Path
from collections import Counter
def audit(p):
    expected={f'ARCH-{i:03}' for i in range(1,63)}|{'S01','S02','S03'}
    with Path(p).open(encoding='utf-8-sig',newline='') as f:
        rows=list(csv.DictReader(f))
    if len(rows)!=65 or {r['archive_id'] for r in rows}!=expected or len({r['file_id'] for r in rows})!=65:
        raise ValueError('Check inventory coverage and duplicate IDs')
    def known(v):return v.strip().lower() not in ('','unknown','n/a','none','?','pending')
    flags={}; requests=Counter()
    for r in rows:
        k=r['archive_id']
        missing=[x for x in 'file_id provider model_version exact_prompt generated_at settings request_id lineage evidence rights reviewer'.split() if not known(r[x])]
        if r['lineage'] not in ('original','edit','unknown'):missing.append('invalid_lineage')
        if r['lineage']=='edit' and (not known(r['parent_id']) or r['parent_id'] in (r['file_id'],k)):missing.append('check_parent')
        if known(r['request_id']):requests[r['provider'],r['request_id']]+=1
        if missing:flags[k]=missing
    return {'exports':len(rows),'bytes':sum(int(r['bytes']) for r in rows),'incomplete_or_flagged':len(flags),
            'repeated_provider_request_groups':sum(v>1 for v in requests.values()),'review':flags,
            'primary_trials_added':0}
if __name__=='__main__':print(json.dumps(audit(sys.argv[1]),indent=2))
