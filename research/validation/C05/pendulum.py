"""C05 synthetic control. Run in a fresh Python process."""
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

from scipy.integrate import solve_ivp
from scipy.special import ellipk

# Undamped motion, angle from downward vertical, released at rest.
fps, scale = 30, 340
L, g, amplitude = 1., 9.81, np.deg2rad(15.)
t = np.arange(301)/fps
def correction(angle):
    return 4*ellipk(np.sin(angle/2)**2)

period = correction(amplitude)*np.sqrt(L/g)
sol = solve_ivp(lambda _,z: (z[1],-g/L*np.sin(z[0])),(0,10),(amplitude,0),
                t_eval=t,rtol=1e-11,atol=1e-13)
assert sol.success
theta, omega = sol.y
energy = .5*(L*omega)**2+g*L*(1-np.cos(theta))
assert np.ptp(energy)<1e-8
pivot = np.array([320,58])
pixels = pivot+scale*L*np.column_stack((np.sin(theta),np.cos(theta)))
origin = np.rint(pixels[0])
video = Path("C05.mp4")
base = np.full((480,640,3),246,np.uint8)
ink = (60,55,40)
cv2.line(base,(260,53),(380,53),ink,8)
cv2.line(base,(86,58),(86,398),ink,2)
for i in range(11):
    cv2.line(base,(66 if i%5==0 else 76,58+i*34),(86,58+i*34),ink,2)
cv2.putText(base,"1 m",(12,236),0,.55,ink,2)
cmd = ["ffmpeg","-loglevel","error","-y","-f","rawvideo","-pix_fmt","bgr24",
       "-s","640x480","-r","30","-i","pipe:0","-c:v","libx264","-crf","15",
       "-pix_fmt","yuv420p",str(video)]
with subprocess.Popen(cmd,stdin=subprocess.PIPE) as p:
    for center in np.rint(pixels).astype(int):
        frame = base.copy()
        cv2.line(frame,(320,58),tuple(map(int,center)),ink,2,cv2.LINE_AA)
        cv2.circle(frame,(320,58),6,ink,-1)
        cv2.circle(frame,tuple(map(int,center)),20,(0,0,230),-1,cv2.LINE_AA)
        p.stdin.write(frame.tobytes())
    p.stdin.close()
    if p.wait():
        raise RuntimeError("Encoding failed")

frames = json.loads(subprocess.check_output(["ffprobe","-v","error","-select_streams","v:0",
    "-show_entries","frame=best_effort_timestamp_time","-of","json",str(video)]))["frames"]
np.testing.assert_allclose([float(f["best_effort_timestamp_time"]) for f in frames],t,atol=1e-6)

# Separate decoders and detectors. Only the release location seeds the template.
cap = cv2.VideoCapture(str(video))
centers = []
while True:
    ok, frame = cap.read()
    if not ok:
        break
    m = cv2.moments(cv2.inRange(frame,(0,0,151),(99,99,255)),binaryImage=True)
    if m["m00"] == 0:
        raise ValueError("Missing red target")
    centers.append([m["m10"]/m["m00"],m["m01"]/m["m00"]])
cap.release()
matches = []
with tempfile.TemporaryDirectory() as tmp:
    subprocess.run(["ffmpeg","-v","error","-i",str(video),tmp+"/%03d.png"],check=True)
    x,y = map(int,origin)
    for k,path in enumerate(sorted(Path(tmp).glob("*.png"))):
        im = J("javax.imageio.ImageIO").read(J("java.io.File")(str(path)))
        if k == 0:
            matcher = Matcher(im.getSubimage(x-26,y-26,52,52),None)
        pt = matcher.getMatchLocation(im,Rect(round(x)-16,round(y)-16,32,32),None,0,0,0)
        if pt is None:
            raise ValueError(f"No match at frame {k}")
        x,y = pt.getX()+26,pt.getY()+26
        matches.append([x,y])

data = pd.DataFrame(dict(frame=np.arange(len(t)),time_s=t,true_deg=np.rad2deg(theta),
                         true_x_px=pixels[:,0],true_y_px=pixels[:,1]))
results = pd.DataFrame(dict(metric=["period_s","gravity_m_s2","length_m","release_deg","gravity_small_angle_m_s2"],
                            target=[period,g,L,15.,g]))
fig,(ax,err) = plt.subplots(2,1,figsize=(9,6),layout="constrained",sharex=True)
ax.plot(t,np.rad2deg(theta),color="black",label="Reference")
crossings = {}
for label,points,marker in [("Python",centers,"o"),("Tracker",matches,"+")]:
    xy = np.asarray(points)
    assert xy.shape == (len(t),2) and np.isfinite(xy).all()
    dx,dy = (xy-pivot).T
    angle = np.arctan2(dx,dy)
    length = np.mean(np.hypot(dx,dy))/scale
    # Interpolate all center crossings. The fitted slope is half a period.
    i = np.flatnonzero((angle[:-1]>=0)!=(angle[1:]>=0))
    times = t[i]-angle[i]/(angle[i+1]-angle[i])/fps
    assert len(times)>=6 and np.all(np.diff(times)>0)
    crossings[label+"_s"] = times
    index = np.arange(len(times),dtype=float)
    slope = np.polyfit(index,times,1)[0]
    if label=="Tracker":
        fit = Fit(j.JArray(j.JDouble)([0.,0.]))
        fit.fitData(index.tolist(),times.tolist())
        np.testing.assert_allclose(slope,fit.getParameterValue(0))
        slope = fit.getParameterValue(0)
    T = 2*slope
    a = abs(angle[0])
    results[label] = [T,length*(correction(a)/T)**2,length,np.rad2deg(a),length*(2*np.pi/T)**2]
    results[label+"_abs_error"] = abs(results[label]-results.target)
    data[label+"_x_px"],data[label+"_y_px"] = xy.T
    data[label+"_deg"] = np.rad2deg(angle)
    ax.plot(t,np.rad2deg(angle),marker,markevery=5,fillstyle="none",label=label)
    err.plot(t,np.rad2deg(angle-theta),label=label,lw=1)
ax.set(ylabel="Angle (degrees)",title="C05   |   Simple pendulum")
err.set(xlabel="Time (s)",ylabel="Angular error (degrees)")
for panel in (ax,err):
    panel.grid(alpha=.2)
    panel.legend(ncol=3,loc="upper right")
ax.set_ylim(-17,23)
fig.savefig("motion.png",dpi=120)
results["method_gap"] = abs(results.Python-results.Tracker)
for name,table in [("results",results),("tracks",data),("crossings",pd.DataFrame(crossings))]:
    table.to_csv(name+".csv",index=False,float_format="%.9f")
print(results.to_string(index=False),sha(video))
with zipfile.ZipFile("C05_outputs.zip","w") as z:
    for file in [video,"tracks.csv","results.csv","crossings.csv","motion.png"]:
        z.write(file)
