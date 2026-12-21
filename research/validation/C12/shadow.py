"""C12 synthetic control. Run in a fresh Python process."""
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

# O02: fixed orthographic section through lamp, sphere and screen.
fps, scale = 30, 1000.  # pixels per metre
t = np.arange(91)/fps
lamp = 300+120*t
cx, sy, h, D, R = 480,60,200.,400.,35.
# Slopes dx/dy of the two tangent rays from the lamp.
def edges(x):
    u = cx-x
    root = R*np.sqrt(h*h+u*u-R*R)
    slopes = np.column_stack((h*u-root,h*u+root))/(h*h-R*R)
    np.testing.assert_allclose(abs(u[:,None]-h*slopes)/np.sqrt(1+slopes**2),R)
    return x[:,None]+D*slopes
ideal = edges(lamp)
base = np.full((540,960,3),(50,38,27),np.uint8)
cv2.rectangle(base,(32,460),(928,497),(220,232,242),-1)
cv2.circle(base,(cx,260),35,(132,117,93),-1,cv2.LINE_AA)

def render(video,bounds):
    cmd = ["ffmpeg","-loglevel","error","-y","-f","rawvideo","-pix_fmt","bgr24",
           "-s","960x540","-r",str(fps),"-i","pipe:0","-c:v","libx264","-crf","15",
           "-pix_fmt","yuv420p",str(video)]
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
        for x,(left,right) in zip(lamp,bounds):
            frame = base.copy()
            cv2.circle(frame,(int(round(x)),sy),16,(35,180,245),-1,cv2.LINE_AA)
            cv2.circle(frame,(int(round(x)),sy),9,(176,248,255),-1,cv2.LINE_AA)
            frame[460:498,round(left):round(right)] = (63,54,44)
            proc.stdin.write(frame.tobytes())
        proc.stdin.close()
        if proc.wait():
            raise RuntimeError("Encoding failed")
    frames = json.loads(subprocess.check_output(["ffprobe","-v","error","-select_streams","v:0",
        "-show_entries","frame=best_effort_timestamp_time","-of","json",str(video)]))["frames"]
    np.testing.assert_allclose([float(f["best_effort_timestamp_time"]) for f in frames],t,atol=1e-6)

def measure(video):
    cap = cv2.VideoCapture(str(video))
    py = []
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        y,x = np.where(frame[:100,:,1]>210)
        dark = np.flatnonzero(frame[470:490,50:910,1].mean(axis=0)<140)+50
        assert len(x) and np.all(np.diff(dark)==1)
        py.append([x.mean(),dark[0],dark[-1]+1])
    cap.release()
    tracks = []
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["ffmpeg","-v","error","-i",str(video),tmp+"/%03d.png"],check=True)
        for k,path in enumerate(sorted(Path(tmp).glob("*.png"))):
            im = J("javax.imageio.ImageIO").read(J("java.io.File")(str(path)))
            if k==0:
                # Initialize from a single decoded scanline, without model coordinates.
                f = cv2.imread(str(path))
                span = np.flatnonzero(f[478,50:910,1]<140)+50
                last = [round(np.flatnonzero(f[60,:,1]>210).mean()),int(span[0]),int(span[-1]+1)]
                ys = [60,460,460]
                templates = [Matcher(im.getSubimage(x-14,y-14,28,28),None) for x,y in zip(last,ys)]
            row = []
            for x,y,matcher in zip(last,ys,templates):
                pt = matcher.getMatchLocation(im,Rect(round(x)-12,y-5,24,10),None,0,0,0)
                if pt is None:
                    raise ValueError(f"Missing target at {k}")
                row.append(pt.getX()+14)
            tracks.append(row)
            last = row
    return np.array(py),np.array(tracks)

tables,summary,files = [],[],[]
fig,(ax,err) = plt.subplots(2,1,figsize=(9,6),layout="constrained",sharex=True)
ax.plot(t,lamp-cx,color="black",ls="--",label="Lamp")
ax.plot(t,ideal.mean(axis=1)-cx,color="teal",label="Physical shadow")
for clip,bounds in [("C12",ideal),("C12_reversed",ideal[::-1])]:
    video = Path(clip+".mp4")
    render(video,bounds)
    files.append(video)
    print(video,sha(video))
    py,tr = measure(video)
    df = pd.DataFrame(dict(clip=clip,frame=np.arange(len(t)),time_s=t,lamp_ref_px=lamp,
        rendered_left_px=bounds[:,0],rendered_right_px=bounds[:,1],physical_center_px=ideal.mean(axis=1)))
    for label,points,marker in [("Python",py,"o"),("Tracker",tr,"+")]:
        assert points.shape==(len(t),3) and np.isfinite(points).all()
        light,left,right = points.T
        center = (left+right)/2
        width = right-left
        assert np.all(width>0)
        slope = np.polyfit(light,center,1)[0]
        if label=="Tracker":
            fit = Fit(j.JArray(j.JDouble)([0.,0.]))
            fit.fitData(light.tolist(),center.tolist())
            np.testing.assert_allclose(slope,fit.getParameterValue(0),atol=1e-8)
            slope = fit.getParameterValue(0)
        residual = center-ideal.mean(axis=1)
        for key,z in zip(["lamp","left","right","center","width","physical_residual"],
                         [light,left,right,center,width,residual]):
            df[label+"_"+key+"_px"] = z
        summary.append([clip,label,len(t),light[-1]-light[0],center[-1]-center[0],slope,
            np.mean(abs(light-lamp)),np.mean(abs(center-bounds.mean(axis=1))),
            np.mean(abs(width-(bounds[:,1]-bounds[:,0]))),np.mean(abs(residual)),
            np.mean(np.diff(light)*np.diff(center)<0)])
        if clip=="C12":
            ax.plot(t,center-cx,marker,markevery=4,fillstyle="none",label=label)
        err.plot(t,residual,label=clip+" / "+label)
    tables.append(df)
ax.set(title="C12   |   Moving lamp and stationary sphere",ylabel="Position relative to axis (mm)")
err.set(xlabel="Time (s)",ylabel="Offset from ideal (mm)")
for panel in (ax,err):
    panel.grid(alpha=.2)
    panel.legend(ncol=2)
fig.savefig("motion.png",dpi=115)
results = pd.DataFrame(summary,columns=["clip","method","frames","lamp_shift_px","shadow_shift_px",
    "slope","lamp_mae_px","center_mae_vs_render_px","width_mae_vs_render_px",
    "center_mae_vs_physics_px","opposite_step_fraction"])
results.to_csv("results.csv",index=False,float_format="%.9f")
pd.concat(tables).to_csv("tracks.csv",index=False,float_format="%.9f")
print(results.to_string(index=False))
print("Ideal shift and slope",np.ptp(ideal.mean(axis=1))*-1,1-D*h/(h*h-R*R))
with zipfile.ZipFile("C12_outputs.zip","w") as z:
    for file in files+["tracks.csv","results.csv","motion.png"]:
        z.write(file)
