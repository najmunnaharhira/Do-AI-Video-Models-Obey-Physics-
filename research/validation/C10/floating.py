"""C10 synthetic control. Run in a fresh Python process."""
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

# F03. SI units, downward positive. Rest release at first surface contact.
rho, cork, g = 1000., 240., 9.81
A, H, tank = .12*.08, .08, .40*.20
mass = cork*A*H
weight = mass*g
ratio = A/tank
eq = mass/(rho*A)
fps, scale, surface = 60, 2000., 280
t = np.arange(181)/fps
# Water rise = ratio*d, bottom travel = (1-ratio)*d for draft d.
# Linear resistance proportional to block speed, no added mass.
zeta = .22
wn = np.sqrt(rho*g*A/(mass*(1-ratio)))
wd = wn*np.sqrt(1-zeta**2)
draft = eq*(1-np.exp(-zeta*wn*t)*(np.cos(wd*t)+zeta*wn/wd*np.sin(wd*t)))
assert np.all((draft>=0)&(draft<H))
np.testing.assert_allclose(tank*ratio*draft,A*draft)
np.testing.assert_allclose(rho*g*A*eq,weight)
water = surface-scale*ratio*draft
bottom = water+scale*draft
video = Path("C10.mp4")
ink = (67,54,37)
base = np.full((520,960,3),246,np.uint8)
cv2.rectangle(base,(74,78),(885,485),ink,5)
base[:82,60:900] = 246
for i in range(11):
    y = 120+20*i
    cv2.line(base,(889,y),(912 if i%5==0 else 901,y),ink,2)
cv2.putText(base,"10 cm",(888,350),0,.55,ink,1,cv2.LINE_AA)
cmd = ["ffmpeg","-loglevel","error","-y","-f","rawvideo","-pix_fmt","bgr24",
       "-s","960x520","-r",str(fps),"-i","pipe:0","-c:v","libx264","-crf","15",
       "-pix_fmt","yuv420p",str(video)]
with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
    for level,b in zip(water,bottom):
        frame = base.copy()
        y = round(level)
        frame[y:482,80:880] = (226,190,112)
        end = round(b)
        frame[end-160:end,360:600] = (94,164,211)
        frame[y:end,360:600] = (125,153,174)
        cv2.circle(frame,(480,end-80),13,(15,27,209),-1,cv2.LINE_AA)
        proc.stdin.write(frame.tobytes())
    proc.stdin.close()
    if proc.wait():
        raise RuntimeError("Encoding failed")
frames = json.loads(subprocess.check_output(["ffprobe","-v","error","-select_streams","v:0",
    "-show_entries","frame=best_effort_timestamp_time","-of","json",str(video)]))["frames"]
np.testing.assert_allclose([float(f["best_effort_timestamp_time"]) for f in frames],t,atol=1e-6)
# OpenCV: measure the lower edge and the adjacent water directly.
cap = cv2.VideoCapture(str(video))
py = []
while True:
    ok, frame = cap.read()
    if not ok:
        break
    blue = frame[:,:,0].astype(float)-frame[:,:,2]
    def boundary(x):
        return 100+np.flatnonzero(blue[100:450,x:x+30].mean(axis=1)>50)[0]
    py.append([boundary(400),boundary(200)])
cap.release()

# Tracker: independent templates for center marker and left water corner.
tr = []
with tempfile.TemporaryDirectory() as tmp:
    subprocess.run(["ffmpeg","-v","error","-i",str(video),tmp+"/%03d.png"],check=True)
    last = [200,280]
    for k,path in enumerate(sorted(Path(tmp).glob("*.png"))):
        im = J("javax.imageio.ImageIO").read(J("java.io.File")(str(path)))
        if k==0:
            matchers = [Matcher(im.getSubimage(462,182,36,36),None),
                        Matcher(im.getSubimage(68,268,24,24),None)]
        for i,(x,r) in enumerate([(480,18),(80,12)]):
            pt = matchers[i].getMatchLocation(im,Rect(x-4,round(last[i])-20,8,40),None,0,0,0)
            if pt is None:
                raise ValueError(f"Missing match at {k}")
            last[i] = pt.getY()+r
        tr.append([last[0]+H*scale/2,last[1]])

tail = t>=2
def settle(d):
    # Last excursion beyond a 1 mm band, valid only through clip end.
    outside = np.flatnonzero(abs(d-eq)>.001)
    return t[outside[-1]+1] if len(outside) and outside[-1]+1<len(t) else np.nan

data = pd.DataFrame(dict(frame=np.arange(len(t)),time_s=t,true_draft_m=draft,
                         true_water_y_px=water,true_bottom_y_px=bottom))
results = pd.DataFrame(dict(metric=["draft_mm","submerged_percent","freeboard_mm",
    "displaced_ml","buoyancy_N","buoyancy_minus_weight_N","water_rise_mm",
    "peak_draft_mm","settle_1mm_s","draft_rmse_mm","tail_drift_mm_s"],
    target=[eq*1000,100*eq/H,(H-eq)*1000,A*eq*1e6,weight,0,ratio*eq*1000,
            draft.max()*1000,settle(draft),0,0]))
fig,(ax,err) = plt.subplots(2,1,figsize=(9,6),layout="constrained",sharex=True)
ax.plot(t,1000*draft,color="black",label="Reference")
ax.axhspan(1000*eq-1,1000*eq+1,color="grey",alpha=.18)
for label,points,marker in [("Python",py,"o"),("Tracker",tr,"+")]:
    pts = np.asarray(points)
    assert pts.shape==(len(t),2) and np.isfinite(pts).all()
    b,w = pts.T
    d = (b-w)/scale
    mean = d[tail].mean()
    force = rho*g*A*mean
    slope = np.polyfit(t[tail],d[tail],1)[0]
    if label=="Tracker":
        fit = Fit(j.JArray(j.JDouble)([0.,0.]))
        fit.fitData(t[tail].tolist(),d[tail].tolist())
        np.testing.assert_allclose(slope,fit.getParameterValue(0),atol=1e-9)
        slope = fit.getParameterValue(0)
    results[label] = [mean*1000,100*mean/H,(H-mean)*1000,A*mean*1e6,force,
        force-weight,(w[0]-w[tail].mean())*1000/scale,d.max()*1000,settle(d),
        1000*np.sqrt(np.mean((d-draft)**2)),1000*slope]
    results[label+"_abs_error"] = abs(results[label]-results.target)
    for key,values in zip(["bottom_px","surface_px","draft_m","buoyancy_N"],[b,w,d,rho*g*A*d]):
        data[label+"_"+key] = values
    ax.plot(t,d*1000,marker,markevery=3,fillstyle="none",label=label)
    err.plot(t,(d-draft)*1000,label=label)
ax.set(title="C10   |   Cork block settling in a finite tank",ylabel="Submerged depth (mm)")
err.set(xlabel="Time from release (s)",ylabel="Depth error (mm)")
for panel in (ax,err):
    panel.grid(alpha=.2)
    panel.legend(ncol=3,loc="lower right")
fig.savefig("motion.png",dpi=115)
results["method_gap"] = abs(results.Python-results.Tracker)
results.to_csv("results.csv",index=False,float_format="%.10f")
data.to_csv("tracks.csv",index=False,float_format="%.10f")
print(results.to_string(index=False),sha(video))
with zipfile.ZipFile("C10_outputs.zip","w") as z:
    for file in [video,"tracks.csv","results.csv","motion.png"]:
        z.write(file)
