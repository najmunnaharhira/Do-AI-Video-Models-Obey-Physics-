"""C09 synthetic control. Run in a fresh Python process."""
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

# F02 idealized free flight. Downward y is positive.
g, fps, scale = 9.81, 240, 5000.
radius, gap, release = .002, .100, .100
flight = np.sqrt(2*gap/g)
impact = release+flight
delay = .012
t = np.arange(157)/fps
x0,y0 = 240,90
pool = round(y0+(gap+radius)*scale)
video = Path("C09.mp4")
base = np.full((720,480,3),246,np.uint8)
ink = (78,61,41)
cv2.fillConvexPoly(base,np.array([[215,0],[265,0],[246,80],[234,80]],np.int32),ink)
base[pool:] = (221,178,98)
for i in range(11):
    y = 100+50*i
    cv2.line(base,(92,y),(120 if i%5==0 else 108,y),ink,2)
cv2.line(base,(92,100),(92,pool),ink,2)
cv2.putText(base,"10 cm",(14,352),0,.55,ink,1,cv2.LINE_AA)
cmd = ["ffmpeg","-loglevel","error","-y","-f","rawvideo","-pix_fmt","bgr24",
       "-s","480x720","-r",str(fps),"-i","pipe:0","-c:v","libx264","-crf","15",
       "-pix_fmt","yuv420p",str(video)]
with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
    for time in t:
        frame = base.copy()
        if time < impact:
            y = y0+.5*g*scale*max(time-release,0)**2
            cv2.circle(frame,(16*x0,round(16*y)),round(16*radius*scale),(201,92,18),-1,cv2.LINE_AA,4)
        else:
            # Schematic surface impulse followed by an expanding wave pair.
            age = time-impact
            dx = np.arange(-220,221)
            pulse = -9*np.exp(-age/.025)*np.exp(-(dx/9)**2)
            if age >= delay:
                r = 16+410*(age-delay)
                pulse += 7*np.exp(-age/.35)*np.exp(-((abs(dx)-r)/6)**2)
            pts = np.column_stack((dx+x0,pool-pulse)).round().astype(np.int32)
            cv2.polylines(frame,[pts],False,ink,2,cv2.LINE_AA)
        proc.stdin.write(frame.tobytes())
    proc.stdin.close()
    if proc.wait():
        raise RuntimeError("Encoding failed")
frames = json.loads(subprocess.check_output(["ffprobe","-v","error","-select_streams","v:0",
    "-show_entries","frame=best_effort_timestamp_time","-of","json",str(video)]))["frames"]
np.testing.assert_allclose([float(f["best_effort_timestamp_time"]) for f in frames],t,atol=1e-6)
# Detect detached-flight endpoint and off-center disturbance from decoded pixels.
cap = cv2.VideoCapture(str(video))
py, wave = [], []
while True:
    ok, frame = cap.read()
    if not ok:
        break
    mask = cv2.inRange(frame[:pool,215:266],(150,45,0),(255,140,80))
    mom = cv2.moments(mask,binaryImage=True)
    py.append(mom["m01"]/mom["m00"] if mom["m00"]>100 else np.nan)
    wave.append(np.any(frame[pool-12:pool-3,x0+15:x0+210,1]<120))
cap.release()
py = np.array(py)
assert len(py)==len(t)
first_missing = np.flatnonzero(np.isnan(py))[0]
wave_frame = np.flatnonzero(wave)[0]
assert np.isnan(py[first_missing:]).all()
# Known release frame, shared image-derived end. Seed away from pipette.
idx = np.arange(round(release*fps),first_missing)
u = t[idx]-release
tr = np.full(len(t),np.nan)
with tempfile.TemporaryDirectory() as tmp:
    subprocess.run(["ffmpeg","-v","error","-i",str(video),tmp+"/%03d.png"],check=True)
    paths = sorted(Path(tmp).glob("*.png"))
    assert len(paths)==len(t)
    for order in (range(36,first_missing),range(36,idx[0]-1,-1)):
        y = 151
        matcher = None
        for k in order:
            im = J("javax.imageio.ImageIO").read(J("java.io.File")(str(paths[k])))
            if matcher is None:
                matcher = Matcher(im.getSubimage(x0-13,y-13,26,26),None)
            pt = matcher.getMatchLocation(im,Rect(x0-5,round(y)-36,10,72),None,0,0,0)
            if pt is None:
                raise ValueError(f"No match at {k}")
            y = pt.getY()+13
            tr[k] = y
truth = .5*g*u**2
results = pd.DataFrame(dict(metric=["acceleration_m_s2","initial_speed_m_s","flight_s",
    "impact_time_s","impact_speed_m_s","position_rmse_mm"],
    target=[g,0,flight,impact,g*flight,0]))
data = pd.DataFrame(dict(frame=np.arange(len(t)),time_s=t,python_y_px=py,tracker_y_px=tr,
                         wave_detected=wave,fit_frame=np.isfinite(tr)))
data.loc[idx,"reference_m"] = truth
fig,(ax,err) = plt.subplots(2,1,figsize=(9,6),layout="constrained",sharex=True)
ax.plot(u*1000,truth*1000,color="black",label="Reference")
for label,track,marker in [("Python",py,"o"),("Tracker",tr,"+")]:
    s = (track[idx]-track[idx[0]])/scale
    assert np.isfinite(s).all()
    coeff = np.polyfit(u,s,2)
    if label=="Tracker":
        fit = Fit(j.JArray(j.JDouble)([0.,0.,0.]))
        fit.fitData(u.tolist(),s.tolist())
        java = [fit.getParameterValue(i) for i in range(3)]
        np.testing.assert_allclose(java,coeff,atol=1e-8)
        coeff = java
    A,B,C = coeff
    tau = (-B+np.sqrt(B**2+4*A*(gap-C)))/(2*A)
    results[label] = [2*A,B,tau,release+tau,2*A*tau+B,1000*np.sqrt(np.mean((s-truth)**2))]
    results[label+"_abs_error"] = abs(results[label]-results.target)
    data.loc[idx,label+"_m"] = s
    ax.plot(u*1000,s*1000,marker,fillstyle="none",label=label)
    err.plot(u*1000,1000*(s-truth),label=label)
ax.set(title="C09   |   Droplet flight",ylabel="Downward travel (mm)")
err.set(xlabel="Time from release (ms)",ylabel="Position error (mm)")
for panel in (ax,err):
    panel.grid(alpha=.2)
    panel.legend()
fig.savefig("motion.png",dpi=115)
print(idx[[0,-1]],first_missing,wave_frame,t[[first_missing-1,first_missing,wave_frame]])
assert t[first_missing-1]<impact<=t[first_missing]<t[wave_frame]
events = pd.DataFrame(dict(event=["last_visible_drop","first_absent_drop","first_off_axis_wave"],
                           frame=[first_missing-1,first_missing,wave_frame]))
events["time_s"] = t[events.frame.to_numpy()]
events.to_csv("events.csv",index=False,float_format="%.10f")
results["method_gap"] = abs(results.Python-results.Tracker)
results.to_csv("results.csv",index=False,float_format="%.10f")
data.to_csv("tracks.csv",index=False,float_format="%.10f")
print(results.to_string(index=False),sha(video))
with zipfile.ZipFile("C09_outputs.zip","w") as z:
    for file in [video,"events.csv","tracks.csv","results.csv","motion.png"]:
        z.write(file)
