"""C13 synthetic control. Run in a fresh Python process."""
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

# O03. Fixed horizontal interface, angles from the vertical normal.
fps = 30
t = np.arange(91)/fps
air, water = 1., 1.333
inc = 20+15*t
def snell(i):
    return np.rad2deg(np.arcsin(air*np.sin(np.deg2rad(i))/water))

ideal = snell(inc)
np.testing.assert_allclose(air*np.sin(np.deg2rad(inc)),water*np.sin(np.deg2rad(ideal)))
def vectors(angles):
    rad = np.deg2rad(angles)
    return np.column_stack((np.sin(rad),np.cos(rad)))

origin = np.array([480,360])
incoming = vectors(inc)
base = np.full((720,960,3),(41,31,20),np.uint8)
base[360:] = (102,63,17)
base[359:362] = (178,143,77)

def render(video,transmitted):
    cmd = ["ffmpeg","-loglevel","error","-y","-f","rawvideo","-pix_fmt","bgr24",
           "-s","960x720","-r",str(fps),"-i","pipe:0","-c:v","libx264","-crf","15",
           "-pix_fmt","yuv420p",str(video)]
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
        for d,r in zip(incoming,vectors(transmitted)):
            frame = base.copy()
            for point in (origin-340*d,origin+340*r):
                p = tuple(map(int,np.rint(16*point)))
                for width,color in [(11,(48,46,66)),(5,(62,64,146)),(2,(90,105,252))]:
                    cv2.line(frame,(7680,5760),p,color,width,cv2.LINE_AA,4)
                cv2.circle(frame,p,16*9,(221,236,255),-1,cv2.LINE_AA,4)
            cv2.circle(frame,(480,360),6,(249,250,255),-1,cv2.LINE_AA)
            proc.stdin.write(frame.tobytes())
        proc.stdin.close()
        if proc.wait():
            raise RuntimeError("Encoding failed")
    frames = json.loads(subprocess.check_output(["ffprobe","-v","error","-select_streams","v:0",
        "-show_entries","frame=best_effort_timestamp_time","-of","json",str(video)]))["frames"]
    np.testing.assert_allclose([float(f["best_effort_timestamp_time"]) for f in frames],t,atol=1e-6)

def measure(video):
    # Fit each red ray independently by principal axis, excluding endpoints.
    cap = cv2.VideoCapture(str(video))
    py = []
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        y,x = np.where(cv2.inRange(frame,(0,0,180),(170,175,255))>0)
        row = []
        for side in (y<340,y>380):
            pts = np.column_stack((x[side],y[side]))
            assert len(pts)>100
            _,axes = np.linalg.eigh(np.cov(pts.T))
            dx,dy = axes[:,-1]
            row.append(np.degrees(np.arctan2(abs(dx),abs(dy))))
        py.append(row)
    cap.release()
    # Seed three bright points from frame zero, then use Tracker templates.
    tracks = []
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["ffmpeg","-v","error","-i",str(video),tmp+"/%03d.png"],check=True)
        for k,path in enumerate(sorted(Path(tmp).glob("*.png"))):
            im = J("javax.imageio.ImageIO").read(J("java.io.File")(str(path)))
            if k==0:
                frame = cv2.imread(str(path))
                last = []
                for x0,x1,y0,y1 in [(0,450,0,340),(465,495,348,373),(510,960,380,720)]:
                    y,x = np.where(frame[y0:y1,x0:x1,1]>200)
                    last.append((round(x.mean())+x0,round(y.mean())+y0))
                templates = [Matcher(im.getSubimage(x-13,y-13,26,26),None) for x,y in last]
            row = []
            for (x,y),matcher in zip(last,templates):
                pt = matcher.getMatchLocation(im,Rect(round(x)-9,round(y)-9,18,18),None,0,0,0)
                if pt is None:
                    raise ValueError(f"Missing point at {k}")
                row.append((pt.getX()+13,pt.getY()+13))
            tracks.append(row)
            last = row
    p = np.array(tracks)
    delta = p[:,[0,2]]-p[:,1:2]
    tr = np.degrees(np.arctan2(abs(delta[:,:,0]),abs(delta[:,:,1])))
    assert p.shape==(len(t),3,2) and np.isfinite(p).all() and len(py)==len(t)
    return np.array(py),tr,p

tables,summary,files = [],[],[]
fig,(ax,err) = plt.subplots(2,1,figsize=(9,6),layout="constrained",sharex=True)
ax.plot(t,inc,ls="--",color="grey",label="Incident")
ax.plot(t,ideal,color="black",label="Snell prediction")
for clip,target in [("C13",ideal),("C13_away",inc+5)]:
    video = Path(clip+".mp4")
    render(video,target)
    files.append(video)
    print(video,sha(video))
    py,tr,points = measure(video)
    df = pd.DataFrame(dict(clip=clip,frame=np.arange(len(t)),time_s=t,
        incident_ref_deg=inc,rendered_deg=target,physical_deg=ideal))
    for k,key in enumerate(["source","interface","end"]):
        df["Tracker_"+key+"_x_px"],df["Tracker_"+key+"_y_px"] = points[:,k].T
    for label,angles,marker in [("Python",py,"o"),("Tracker",tr,"+")]:
        i,r = angles.T
        assert np.all((angles>0)&(angles<90))
        x,y = np.sin(np.deg2rad(r)),air*np.sin(np.deg2rad(i))
        n = x@y/(x@x)
        # Diagnostic with a free intercept, separate from physical origin fit.
        slope,intercept = np.polyfit(x,y,1)
        if label=="Tracker":
            fit = Fit(j.JArray(j.JDouble)([0.,0.]))
            fit.fitData(x.tolist(),y.tolist())
            coeff = [fit.getParameterValue(k) for k in range(2)]
            np.testing.assert_allclose(coeff,[slope,intercept],atol=1e-8)
            slope,intercept = coeff
        residual = r-snell(i)
        for key,z in zip(["inc_deg","trans_deg","apparent_n","snell_error_deg","toward_normal"],
                         [i,r,y/x,residual,r<i]):
            df[label+"_"+key] = z
        summary.append([clip,label,len(i),np.mean(abs(i-inc)),np.mean(abs(r-target)),
                        np.mean(abs(residual)),max(abs(residual)),int(sum(r<i)),n,
                        abs(n-water),slope,intercept])
        legend = label+(" ideal" if clip=="C13" else " away")
        ax.plot(t,r,marker,markevery=4,fillstyle="none",label=legend)
        err.plot(t,residual,label=legend)
    tables.append(df)
ax.set(title="C13   |   Air to water",ylabel="Angle to normal (degrees)",ylim=(0,90))
err.set(xlabel="Time (s)",ylabel="Snell error (degrees)")
for panel in (ax,err):
    panel.grid(alpha=.2)
    panel.legend(ncol=2,loc="upper left",fontsize=8)
fig.savefig("motion.png",dpi=115)
results = pd.DataFrame(summary,columns=["clip","method","frames","incident_mae_deg",
    "transmitted_mae_vs_render_deg","snell_mae_deg","snell_max_abs_deg","toward_frames",
    "apparent_n_origin_fit","abs_gap_vs_water","free_slope","free_intercept"])
results.to_csv("results.csv",index=False,float_format="%.9f")
pd.concat(tables).to_csv("tracks.csv",index=False,float_format="%.9f")
print(results.to_string(index=False))
with zipfile.ZipFile("C13_outputs.zip","w") as z:
    for file in files+["tracks.csv","results.csv","motion.png"]:
        z.write(file)
