"""C08 synthetic control. Run in a fresh Python process."""
from pathlib import Path
import hashlib, json, subprocess, tempfile, urllib.request, zipfile
import cv2, jpype as j, numpy as np, pandas as pd
import matplotlib.pyplot as plt

jar = Path("tracker.jar")
url = "https://raw.githubusercontent.com/OpenSourcePhysics/tracker/fb347c164a4eb5b268e0ae4a8471052245cff7bd/distribution/tracker.jar"
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

if not jar.exists():
    urllib.request.urlretrieve(url, jar)
if sha(jar) != "24ad0a7fc72e9259bd4ab876d2c25dc5a467290f5e825e3712a14b34ea90315e":
    raise ValueError("Unexpected Tracker build")
j.startJVM("-Djava.awt.headless=true", classpath=[str(jar.resolve())])
J = j.JClass
Matcher = J("org.opensourcephysics.media.core.TemplateMatcher")
Fit = J("org.opensourcephysics.tools.KnownPolynomial")
Rect = J("java.awt.Rectangle")

# cm, mL, seconds. Steady metered outlet and ballistic jet.
fps, scale, area = 30, 20., 25.
Q, duration, initial = 100., 2., 225.
g, v0, gap = 981., 50., 15.
t = np.arange(91)/fps
elapsed = t-.3
def fall(z):
    return (np.sqrt(v0**2+2*g*z)-v0)/g
def emitted(u):
    return Q*np.clip(u,0,duration)
source = initial-emitted(elapsed)
# Fixed point for the moving receiving surface at height collected/area.
collected = np.zeros_like(t)
for _ in range(16):
    collected = emitted(elapsed-fall(gap-collected/area))
np.testing.assert_allclose(collected,emitted(elapsed-fall(gap-collected/area)),atol=1e-10)
jet = initial-source-collected
assert jet.min()>-1e-9 and collected[-1]==200
bottom = np.array([204,520])
levels = np.column_stack((source,collected))*scale/area
video = Path("C08.mp4")
ink, water = (78,60,39),(214,153,36)
base = np.full((600,640,3),247,np.uint8)
cv2.rectangle(base,(0,526),(639,599),(192,200,211),-1)
for y,top in [(204,10),(520,324)]:
    cv2.polylines(base,[np.array([[268,top],[268,y+2],[372,y+2],[372,top]],np.int32)],False,ink,3)
    for k in range(10):
        cv2.line(base,(374,y-20*k),(387 if k%5==0 else 381,y-20*k),ink,1)
cv2.rectangle(base,(300,204),(340,219),ink,-1)
cmd = ["ffmpeg","-loglevel","error","-y","-f","rawvideo","-pix_fmt","bgr24",
       "-s","640x600","-r",str(fps),"-i","pipe:0","-c:v","libx264","-crf","15",
       "-pix_fmt","yuv420p",str(video)]
with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
    for time,row in zip(elapsed,levels):
        frame = base.copy()
        for b,h in zip(bottom,np.rint(row).astype(int)):
            frame[b-h:b,270:371] = water
        for y in range(220,520-round(row[1])):
            age = fall((y-220)/scale)
            if 0<=time-age<=duration:
                radius = round(scale*np.sqrt(Q/(np.pi*(v0+g*age))))
                frame[y,320-radius:321+radius] = water
        proc.stdin.write(frame.tobytes())
    proc.stdin.close()
    if proc.wait():
        raise RuntimeError("Encoding failed")
frames = json.loads(subprocess.check_output(["ffprobe","-v","error","-select_streams","v:0",
    "-show_entries","frame=best_effort_timestamp_time","-of","json",str(video)]))["frames"]
np.testing.assert_allclose([float(f["best_effort_timestamp_time"]) for f in frames],t,atol=1e-6)
# Off-axis band excludes the stream. Reject disconnected water masks.
cap = cv2.VideoCapture(str(video))
rows = []
while True:
    ok, frame = cap.read()
    if not ok:
        break
    row = []
    for b in bottom:
        band = frame[b-188:b,278:297].astype(float)
        wet = (band[:,:,0]-band[:,:,2]).mean(axis=1)>85
        assert np.all(np.diff(wet.astype(int))>=0)
        row.append(wet.sum())
    rows.append(row)
cap.release()
py = np.array(rows,dtype=float)
assert py.shape==(len(t),2)

# Wall / surface corner, track both directions from frame 45.
# Only mid-clip seeds are supplied. Stop before template reaches base.
tr = np.full_like(py,np.nan)
with tempfile.TemporaryDirectory() as tmp:
    subprocess.run(["ffmpeg","-v","error","-i",str(video),tmp+"/%03d.png"],check=True)
    paths = sorted(Path(tmp).glob("*.png"))
    assert len(paths)==len(t)
    for col,seed,order in [(i,h,r) for i,h in enumerate([120,432])
                           for r in (range(45,len(t)),range(45,-1,-1))]:
        y = seed
        matcher = None
        for k in order:
            if bottom[col]-y < 16:
                break
            im = J("javax.imageio.ImageIO").read(J("java.io.File")(str(paths[k])))
            if matcher is None:
                matcher = Matcher(im.getSubimage(258,seed-10,26,20),None)
            pt = matcher.getMatchLocation(im,Rect(266,round(y)-7,10,14),None,0,0,0)
            if pt is None:
                raise ValueError(f"No match at {k}")
            y = pt.getY()+10
            tr[k,col] = bottom[col]-y

data = pd.DataFrame(dict(frame=np.arange(len(t)),time_s=t,source_ref_ml=source,
                         cup_ref_ml=collected,jet_model_ml=jet))
# Common interval after first arrival, before shutoff.
use = (t>=.6)&(t<=2.2)
assert np.isfinite(tr[use]).all() and np.isfinite(tr[-1]).all()
def slope(values,label):
    x,z = t[use],values[use]
    b = np.polyfit(x,z,1)[0]
    if label=="Tracker":
        fit = Fit(j.JArray(j.JDouble)([0.,0.]))
        fit.fitData(x.tolist(),z.tolist())
        np.testing.assert_allclose(b,fit.getParameterValue(0),atol=1e-8)
        b = fit.getParameterValue(0)
    return b

results = pd.DataFrame(dict(metric=["source_flow_ml_s","cup_gain_ml_s","final_cup_cm",
    "final_cup_ml","source_loss_ml","final_balance_error_ml","balance_rms_ml","cup_level_rmse_cm"],
    target=[Q,slope(collected,"ref"),collected[-1]/area,collected[-1],initial-source[-1],0,0,0]))
fig,(ax,err) = plt.subplots(2,1,figsize=(9,6),sharex=True,layout="constrained")
for v,n in [(source,"Source"),(collected,"Cup"),(jet,"Jet model")]:
    ax.plot(t,v,label=n)
for label,heights,marker in [("Python",py,"o"),("Tracker",tr,"+")]:
    src,cup = heights.T*area/scale
    balance = src+cup+jet-initial
    results[label] = [-slope(src,label),slope(cup,label),cup[-1]/area,cup[-1],src[0]-src[-1],
                      balance[-1],np.sqrt(np.mean(balance[use]**2)),
                      np.sqrt(np.mean(((cup[use]-collected[use])/area)**2))]
    results[label+"_abs_error"] = abs(results[label]-results.target)
    for key,val in zip(["source_cm","cup_cm","source_ml","cup_ml","balance_error_ml"],
                       [src/area,cup/area,src,cup,balance]):
        data[label+"_"+key] = val
    for i,val in enumerate([src,cup]):
        ax.plot(t,val,marker,markevery=4,fillstyle="none",color=".25",label=label if i==0 else None)
    err.plot(t,balance,label=label)
ax.set(title="C08   |   Metered water transfer",ylabel="Volume (mL)")
err.set(xlabel="Time (s)",ylabel="Balance residual (mL)")
err.axvspan(.6,2.2,color="grey",alpha=.1)
for panel in (ax,err):
    panel.grid(alpha=.2)
    panel.legend(ncol=3)
fig.savefig("motion.png",dpi=115)
print("Tracker valid counts",np.isfinite(tr).sum(axis=0))
results["method_gap"] = abs(results.Python-results.Tracker)
results.to_csv("results.csv",index=False,float_format="%.10f")
data.to_csv("tracks.csv",index=False,float_format="%.10f")
print(results.to_string(index=False),sha(video))
with zipfile.ZipFile("C08_outputs.zip","w") as z:
    for file in [video,"tracks.csv","results.csv","motion.png"]:
        z.write(file)
