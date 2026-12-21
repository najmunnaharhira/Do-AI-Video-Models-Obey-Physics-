"""C04 synthetic control. Run in a fresh Python process."""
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

# Launch at (140,560) pixels. Positive y points up in world coordinates.
fps, scale = 60, 300
vx, vy, g = 3.25, 4.905, 9.81
t = np.arange(61)/fps
truth = np.column_stack((vx*t, vy*t-g*t**2/2))
origin = np.array([140,560])
factor = np.array([scale,-scale])
video = Path("C04.mp4")
base = np.full((720,1280,3),245,np.uint8)
for i in range(11):
    x = 140+30*i
    cv2.line(base,(x,620),(x,640 if i%5==0 else 630),(45,45,45),2)
cv2.line(base,(140,620),(440,620),(45,45,45),2)
cv2.putText(base,"1 m",(268,670),0,.8,(45,45,45),2)
cmd = ["ffmpeg","-loglevel","error","-y","-f","rawvideo","-pix_fmt","bgr24",
       "-s","1280x720","-r","60","-i","pipe:0","-c:v","libx264","-crf","15",
       "-pix_fmt","yuv420p",str(video)]
with subprocess.Popen(cmd,stdin=subprocess.PIPE) as p:
    for center in np.rint(origin+truth*factor).astype(int):
        frame = base.copy()
        cv2.circle(frame,tuple(map(int,center)),20,(0,0,230),-1,cv2.LINE_AA)
        p.stdin.write(frame.tobytes())
    p.stdin.close()
    if p.wait():
        raise RuntimeError("Encoding failed")

frames = json.loads(subprocess.check_output(["ffprobe","-v","error","-select_streams","v:0",
    "-show_entries","frame=best_effort_timestamp_time","-of","json",str(video)]))["frames"]
np.testing.assert_allclose([float(f["best_effort_timestamp_time"]) for f in frames],t,atol=1e-6)

# Separate decoders and detectors. Only the launch location seeds the template.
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
        pt = matcher.getMatchLocation(im,Rect(round(x)-40,round(y)-40,80,80),None,0,0,0)
        if pt is None:
            raise ValueError(f"No match at frame {k}")
        x,y = pt.getX()+26,pt.getY()+26
        matches.append([x,y])

def java_fit(values):
    fit = Fit(j.JArray(j.JDouble)([0.,0.,0.]))
    fit.fitData(t.tolist(),values.tolist())
    return np.array([fit.getParameterValue(i) for i in range(3)])

data = pd.DataFrame(dict(frame=np.arange(len(t)),time_s=t,true_x_m=truth[:,0],true_y_m=truth[:,1]))
results = pd.DataFrame(dict(metric=["vx0_m_s","vy0_m_s","ax_m_s2","ay_m_s2","peak_time_s","peak_height_m"],
                            target=[vx,vy,0,-g,vy/g,vy**2/(2*g)]))
fig,(ax,err) = plt.subplots(2,1,figsize=(9,7),layout="constrained")
ax.plot(*truth.T,color="black",label="Analytic path")
for label,points,marker in [("Python",centers,"o"),("Tracker",matches,"+")]:
    xy = (np.asarray(points)-origin)/factor
    assert xy.shape == (61,2) and np.isfinite(xy).all()
    coeff = []
    for i,key in enumerate("xy"):
        data[label+"_"+key+"_m"] = v = xy[:,i]
        poly = np.polyfit(t,v,2)
        c = java_fit(v) if label=="Tracker" else poly
        np.testing.assert_allclose(c,poly,atol=1e-9)
        coeff.append(c)
    (a,b,_),(d,e,f) = coeff
    peak = -e/(2*d)
    results[label] = [b,e,2*a,2*d,peak,d*peak**2+e*peak+f]
    results[label+"_abs_error"] = abs(results[label]-results.target)
    ax.plot(*xy.T,marker,fillstyle="none",label=label)
    err.plot(t,1000*np.linalg.norm(xy-truth,axis=1),label=label)
ax.set(xlabel="Horizontal distance (m)",ylabel="Height (m)",title="C04   |   Projectile trajectory")
ax.set_aspect("equal")
err.set(xlabel="Time (s)",ylabel="Position error (mm)")
for panel in (ax,err):
    panel.grid(alpha=.2)
    panel.legend()
fig.savefig("trajectory.png",dpi=180)
results["method_gap"] = abs(results.Python-results.Tracker)
results.to_csv("results.csv",index=False,float_format="%.9f")
data.to_csv("tracks.csv",index=False,float_format="%.9f")
print(results.to_string(index=False),sha(video))
with zipfile.ZipFile("C04_outputs.zip","w") as z:
    for file in [video,"tracks.csv","results.csv","trajectory.png"]:
        z.write(file)
