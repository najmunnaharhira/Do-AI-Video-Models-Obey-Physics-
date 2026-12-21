from pathlib import Path
import jpype as j, subprocess, tempfile, hashlib, csv, sys, json
import numpy as np
root=Path(sys.argv[1])
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
assert digest(Path('tracker.jar'))=='24ad0a7fc72e9259bd4ab876d2c25dc5a467290f5e825e3712a14b34ea90315e'
j.startJVM('-Djava.awt.headless=true',classpath=['tracker.jar'])
J=j.JClass
Matcher=J('org.opensourcephysics.media.core.TemplateMatcher')
Fit=J('org.opensourcephysics.tools.KnownPolynomial')
Rect=J('java.awt.Rectangle')
def read(p):
    return J('javax.imageio.ImageIO').read(J('java.io.File')(str(p)))
summary=[['control','expected','tracker_down','python_down','absolute_error','method_gap','A_up','B_up','C_up','rmse_m','mp4_sha256']]
points=[['control','frame','time_s','x_px','y_px','up_m','fit_up_m','residual_m']]
for idx,expected in enumerate([9.81,0.,4.90]):
    name=f'C0{idx+1}'
    path,=root.glob(name+'*.mp4')
    times=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','frame=best_effort_timestamp_time','-of','json',str(path)]))['frames']
    t=np.arange(37)/60
    assert len(times)==37 and np.max(abs(t-np.array([float(f['best_effort_timestamp_time']) for f in times])))<1e-6
    xy=[]
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(['ffmpeg','-v','error','-i',str(path),'-vf','crop=160:720:560:0',tmp+'/%03d.png'],check=True)
        for k,p in enumerate(sorted(Path(tmp).glob('*.png'))):
            im=read(p)
            if k==0:
                matcher=Matcher(im.getSubimage(54,54,52,52),None)
                y=80
            pt=matcher.getMatchLocation(im,Rect(66,round(y)-45,28,90),None,0,0,0)
            x,y=pt.getX()+586,pt.getY()+26
            xy.append((x,y))
    print(name,xy[:2],xy[-1])
    assert len(xy)==37 and abs(xy[0][1]-80)<1
    up=(xy[0][1]-np.array(xy)[:,1])/300
    fit=Fit(j.JArray(j.JDouble)([0.,0.,0.]))
    fit.fitData(t.tolist(),up.tolist())
    A,B,C=[fit.getParameterValue(i) for i in range(3)]
    pred=np.polyval([A,B,C],t)
    assert np.allclose([A,B,C],np.polyfit(t,up,2))
    ref,=filter(lambda r:r['Control']==path.stem,csv.DictReader((root/'validation_results.csv').open()))
    py=float(ref['Measured_m_s2'])
    summary.append([name,expected,-2*A,py,abs(-2*A-expected),abs(-2*A-py),A,B,C,np.sqrt(np.mean((up-pred)**2)),digest(path)])
    for k,(x,y) in enumerate(xy):
        points.append([name,k,t[k],x,y,up[k],pred[k],up[k]-pred[k]])
for file,rows in [('results.csv',summary),('tracks.csv',points)]:
    with open(file,'w') as f:
        csv.writer(f,lineterminator='\n').writerows([[f'{v:.9f}' if isinstance(v,float) else v for v in row] for row in rows])
