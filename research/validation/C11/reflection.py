"""C11 synthetic control. Run in a fresh Python process."""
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

# Orthographic top view. Mirror tangent horizontal, image y downward.
fps = 30
t = np.arange(91)/fps
inc = 20+15*t
origin = np.array([480,440])
normal = np.array([0.,-1.])
incoming = np.column_stack((np.sin(np.deg2rad(inc)),np.cos(np.deg2rad(inc))))
outgoing = incoming-2*(incoming@normal)[:,None]*normal
np.testing.assert_allclose(np.linalg.norm(outgoing,axis=1),1.)
np.testing.assert_allclose(np.rad2deg(np.arccos(outgoing@normal)),inc)
base = np.full((540,960,3),(41,31,20),np.uint8)
cv2.rectangle(base,(50,440),(910,460),(138,117,90),-1)
cv2.line(base,(50,440),(910,440),(244,238,225),2)
for x in range(54,907,12):
    cv2.line(base,(x,458),(x+10,446),(70,55,39),1)

def render(video, offset):
    a = np.deg2rad(offset)
    reflected = outgoing@np.array([[np.cos(a),np.sin(a)],[-np.sin(a),np.cos(a)]])
    cmd = ["ffmpeg","-loglevel","error","-y","-f","rawvideo","-pix_fmt","bgr24",
           "-s","960x540","-r",str(fps),"-i","pipe:0","-c:v","libx264","-crf","15",
           "-pix_fmt","yuv420p",str(video)]
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
        for d,r in zip(incoming,reflected):
            frame = base.copy()
            for point in (origin-370*d,origin+340*r):
                p = tuple(map(int,np.rint(16*point)))
                for width,color in [(11,(48,46,66)),(5,(62,64,146)),(2,(90,105,252))]:
                    cv2.line(frame,(7680,7040),p,color,width,cv2.LINE_AA,4)
                cv2.circle(frame,p,16*9,(221,236,255),-1,cv2.LINE_AA,4)
            cv2.circle(frame,(480,440),6,(249,250,255),-1,cv2.LINE_AA)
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
        y,x = np.where(cv2.inRange(frame[:420],(0,0,180),(170,175,255))>0)
        row = []
        for side in (x<480,x>480):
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
                for x0,x1,y0,y1 in [(0,450,0,420),(465,495,430,451),(510,960,0,420)]:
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
    tr = np.degrees(np.arctan2(abs(delta[:,:,0]),-delta[:,:,1]))
    assert p.shape==(len(t),3,2) and np.isfinite(p).all() and len(py)==len(t)
    return np.array(py),tr,p

tables,summary,files = [],[],[]
fig,(ax,err) = plt.subplots(2,1,figsize=(9,6),layout="constrained",sharex=True)
ax.plot(t,inc,color="black",label="Incident reference")
for clip,offset in [("C11",0),("C11_offset",5)]:
    video = Path(clip+".mp4")
    render(video,offset)
    files.append(video)
    print(video,sha(video))
    py,tr,points = measure(video)
    df = pd.DataFrame(dict(clip=clip,frame=np.arange(len(t)),time_s=t,
                           true_inc_deg=inc,true_ref_deg=inc+offset))
    for i,key in enumerate(["source","contact","end"]):
        df["Tracker_"+key+"_x_px"],df["Tracker_"+key+"_y_px"] = points[:,i].T
    for label,angles,marker in [("Python",py,"o"),("Tracker",tr,"+")]:
        i,r = angles.T
        residual = r-i
        for key,vals in zip(["inc_deg","ref_deg","ref_minus_inc_deg"],[i,r,residual]):
            df[label+"_"+key] = vals
        slope = np.polyfit(i,r,1)[0]
        if label=="Tracker":
            fit = Fit(j.JArray(j.JDouble)([0.,0.]))
            fit.fitData(i.tolist(),r.tolist())
            np.testing.assert_allclose(slope,fit.getParameterValue(0))
            slope = fit.getParameterValue(0)
        summary.append([clip,label,len(i),offset,np.mean(abs(i-inc)),np.mean(abs(r-inc-offset)),
                        residual.mean(),np.mean(abs(residual)),max(abs(residual)),slope])
        if offset==0:
            ax.plot(t,r,marker,markevery=4,fillstyle="none",label=label+" reflected")
        err.plot(t,residual,label=label+" / "+str(offset)+"°",lw=1.2)
    tables.append(df)
ax.set(title="C11   |   Plane mirror sweep",ylabel="Angle to normal (degrees)")
err.set(xlabel="Time (s)",ylabel="Reflected − incident (°)",ylim=(-1,6))
for panel in (ax,err):
    panel.grid(alpha=.2)
    panel.legend(ncol=2)
fig.savefig("motion.png",dpi=115)
results = pd.DataFrame(summary,columns=["clip","method","frames","offset_deg","incident_mae_deg",
    "reflected_mae_deg","mean_signed_gap_deg","mean_abs_gap_deg","max_abs_gap_deg","slope"])
results.to_csv("results.csv",index=False,float_format="%.9f")
pd.concat(tables).to_csv("tracks.csv",index=False,float_format="%.9f")
print(results.to_string(index=False))
with zipfile.ZipFile("C11_outputs.zip","w") as z:
    for file in files+["tracks.csv","results.csv","motion.png"]:
        z.write(file)
