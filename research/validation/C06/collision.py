"""C06 synthetic control. Run in a fresh Python process."""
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

# Level air track, sticky contact, known equal masses.
m = np.array([1.,1.])
u = np.array([1.2,0.])
scale, fps, width = 320, 60, 96
start = np.array([100,580])
tc = (start[1]-start[0]-width)/(scale*(u[0]-u[1]))
v = np.full(2, m@u/m.sum())
t = np.arange(121)/fps
truth = start/scale + np.minimum(t,tc)[:,None]*u + np.maximum(0,t-tc)[:,None]*v
np.testing.assert_allclose((truth[t>=tc,1]-truth[t>=tc,0])*scale,width)
assert np.isclose(m@u,m@v) and (m@(v*v)) < (m@(u*u))
video = Path("C06.mp4")
base = np.full((360,960,3),245,np.uint8)
ink = (55,50,40)
cv2.rectangle(base,(22,210),(938,226),ink,-1)
for i in range(11):
    x = 100+32*i
    cv2.line(base,(x,260),(x,280 if i%5==0 else 270),ink,2)
cv2.line(base,(100,260),(420,260),ink,2)
cv2.putText(base,"1 m",(236,308),0,.65,ink,2)
cmd = ["ffmpeg","-loglevel","error","-y","-f","rawvideo","-pix_fmt","bgr24",
       "-s","960x360","-r",str(fps),"-i","pipe:0","-c:v","libx264","-crf","15",
       "-pix_fmt","yuv420p",str(video)]
with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
    for row in np.rint(truth*scale).astype(int):
        frame = base.copy()
        for x,color in zip(row,[(15,25,225),(220,60,15)]):
            x=int(x)
            cv2.rectangle(frame,(x-48,170),(x+47,190),ink,-1)
            cv2.rectangle(frame,(x-43,151),(x+42,209),(180,175,165),-1)
            cv2.circle(frame,(x,180),14,color,-1,cv2.LINE_AA)
        proc.stdin.write(frame.tobytes())
    proc.stdin.close()
    if proc.wait():
        raise RuntimeError("Encoding failed")

frames = json.loads(subprocess.check_output(["ffprobe","-v","error","-select_streams","v:0",
    "-show_entries","frame=best_effort_timestamp_time","-of","json",str(video)]))["frames"]
np.testing.assert_allclose([float(f["best_effort_timestamp_time"]) for f in frames],t,atol=1e-6)

# Detect both markers independently in every frame.
cap = cv2.VideoCapture(str(video))
centers = []
while True:
    ok, frame = cap.read()
    if not ok:
        break
    row = []
    for low,high in [((0,0,150),(100,100,255)),((150,0,0),(255,120,100))]:
        mask = cv2.inRange(frame,low,high)
        mom = cv2.moments(mask,binaryImage=True)
        if not mom["m00"]:
            raise ValueError("Missing marker")
        row.append(mom["m10"]/mom["m00"])
    centers.append(row)
cap.release()

matches = []
with tempfile.TemporaryDirectory() as tmp:
    subprocess.run(["ffmpeg","-v","error","-i",str(video),tmp+"/%03d.png"],check=True)
    last = start.tolist()
    for k,path in enumerate(sorted(Path(tmp).glob("*.png"))):
        im = J("javax.imageio.ImageIO").read(J("java.io.File")(str(path)))
        if k == 0:
            templates = [Matcher(im.getSubimage(x-19,161,38,38),None) for x in last]
        row = []
        for x,matcher in zip(last,templates):
            pt = matcher.getMatchLocation(im,Rect(round(x)-16,170,32,20),None,0,0,0)
            if pt is None:
                raise ValueError(f"No match at frame {k}")
            row.append(pt.getX()+19)
        matches.append(row)
        last = row

def metrics(before,after):
    p,q = m@before,m@after
    a,b = .5*m@(before**2),.5*m@(after**2)
    return [*before,*after,p,q,q-p,a,b,a-b,100*(a-b)/a,
            (after[1]-after[0])/(before[0]-before[1])]

results = pd.DataFrame(dict(metric=["A_pre_m_s","B_pre_m_s","A_post_m_s","B_post_m_s",
    "p_pre_kg_m_s","p_post_kg_m_s","delta_p_kg_m_s","KE_pre_J","KE_post_J","KE_loss_J",
    "KE_loss_percent","signed_restitution"],target=metrics(u,v)))
data = pd.DataFrame(dict(frame=np.arange(len(t)),time_s=t,true_A_m=truth[:,0],true_B_m=truth[:,1]))
fig,(ax,err) = plt.subplots(2,1,figsize=(9,6),sharex=True,layout="constrained")
for i,color in enumerate(["#bd3727","#145ba4"]):
    ax.plot(t,truth[:,i],color=color,label="Cart "+"AB"[i]+" reference")
for label,points,marker in [("Python",centers,"o"),("Tracker",matches,"+")]:
    pos = np.asarray(points)/scale
    assert pos.shape == truth.shape and np.isfinite(pos).all()
    speeds = []
    for use in (t<tc,t>tc):
        slopes = []
        for col in pos.T:
            slope = np.polyfit(t[use],col[use],1)[0]
            if label=="Tracker":
                fit = Fit(j.JArray(j.JDouble)([0.,0.]))
                fit.fitData(t[use].tolist(),col[use].tolist())
                np.testing.assert_allclose(slope,fit.getParameterValue(0),atol=1e-9)
                slope = fit.getParameterValue(0)
            slopes.append(slope)
        speeds.append(np.array(slopes))
    results[label] = metrics(*speeds)
    results[label+"_abs_error"] = abs(results[label]-results.target)
    for i,key in enumerate("AB"):
        data[label+"_"+key+"_m"] = pos[:,i]
        ax.plot(t,pos[:,i],marker,markevery=6,fillstyle="none",color="0.25",label=label if i==0 else None)
    err.plot(t,1000*np.sqrt(np.mean((pos-truth)**2,axis=1)),label=label)
ax.set(title="C06   |   Perfectly inelastic collision",ylabel="Horizontal position (m)")
err.set(xlabel="Time (s)",ylabel="Two-cart RMS error (mm)")
for panel in (ax,err):
    panel.axvline(tc,color="0.45",ls="--")
    panel.grid(alpha=.2)
    panel.legend(ncol=2)
fig.savefig("motion.png",dpi=115)
results["method_gap"] = abs(results.Python-results.Tracker)
results.to_csv("results.csv",index=False,float_format="%.10f")
data.to_csv("tracks.csv",index=False,float_format="%.10f")
print(results.to_string(index=False),sha(video))
with zipfile.ZipFile("C06_outputs.zip","w") as z:
    for file in [video,"tracks.csv","results.csv","motion.png"]:
        z.write(file)
