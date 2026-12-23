"""Run locally on private media. Never commit private audit outputs."""
import sys, hashlib, itertools
from pathlib import Path
import cv2
import numpy as np
from build import save

def scan(paths, output):
    rows=[]
    signals={}
    for path in sorted(map(Path,paths),key=lambda p:p.name):
        assert path.name not in signals, 'Use unique file names'
        sha=hashlib.sha256()
        with path.open('rb') as f:
            for block in iter(lambda:f.read(1048576),b''):
                sha.update(block)
        cap=cv2.VideoCapture(str(path))
        fps=cap.get(cv2.CAP_PROP_FPS)
        expected=int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        frames=[]
        while True:
            ok,img=cap.read()
            if not ok:
                break
            height,width=img.shape[:2]
            frames.append(cv2.resize(cv2.cvtColor(img,cv2.COLOR_BGR2GRAY),(32,32),interpolation=cv2.INTER_AREA))
        cap.release()
        assert len(frames)==expected>1 and fps>0, path
        signals[path.name]=np.array(frames,dtype='float32')[np.linspace(0,expected-1,16).astype(int)]
        rows.append(dict(file=path.name,sha256=sha.hexdigest(),width=width,height=height,
            fps=round(fps,4),frames=expected,seconds=round(expected/fps,4),review=''))
    for a,b in itertools.combinations(rows,2):
        diff=np.mean(np.abs(signals[a['file']]-signals[b['file']]))
        if a['sha256']==b['sha256'] or diff<=2:
            label='exact' if a['sha256']==b['sha256'] else 'similar'
            for x,y in [(a,b),(b,a)]:
                x['review']+=label+' '+y['file']+' '
    save(output,rows)
    print(len(rows),'decoded',len(set(r['sha256'] for r in rows)),'unique bytes',sum(bool(r['review']) for r in rows),'flagged')

if __name__=='__main__':
    if len(sys.argv)<3:
        sys.exit('python media.py OUTPUT.csv VIDEO ...')
    scan(sys.argv[2:],Path(sys.argv[1]).resolve())
