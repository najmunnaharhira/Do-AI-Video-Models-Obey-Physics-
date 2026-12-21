"""C07 synthetic control. Run in a fresh Python process."""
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

# Solid sphere, translation along the incline and clockwise rotation.
g, mass, R, beta = 9.81, 1., .15, np.deg2rad(15)
scale, fps = 400, 60
I = .4*mass*R**2
a = g*np.sin(beta)/(1+I/(mass*R**2))
t = np.arange(85)/fps
distance = .5*a*t**2
angle = distance/R
direction = np.array([np.cos(beta),np.sin(beta)])
normal = np.array([-direction[1],direction[0]])
start = np.array([110,112])
center = start+scale*distance[:,None]*direction
mark = center+38*np.column_stack((np.cos(angle),np.sin(angle)))
np.testing.assert_allclose(mass*g*distance*np.sin(beta),.5*(mass+I/R**2)*(a*t)**2)
video = Path("C07.mp4")
base = np.full((480,960,3),248,np.uint8)
for x in range(0,960,40):
    cv2.line(base,(x,0),(x,479),(228,224,218),1)
for y in range(0,480,40):
    cv2.line(base,(0,y),(959,y),(228,224,218),1)
def px(v):
    return tuple(map(int,np.rint(v)))
edge = start+scale*R*normal
cv2.fillConvexPoly(base,np.array([px(edge-150*direction),px(edge+950*direction),
                                 (960,480),(0,480)],np.int32),(105,81,56),cv2.LINE_AA)
cmd = ["ffmpeg","-loglevel","error","-y","-f","rawvideo","-pix_fmt","bgr24",
       "-s","960x480","-r",str(fps),"-i","pipe:0","-c:v","libx264","-crf","15",
       "-pix_fmt","yuv420p",str(video)]
with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
    for c,q in zip(center,mark):
        frame = base.copy()
        for point,r,color in [(c,60,(65,55,40)),(c,58,(151,164,168)),
                              (c,8,(12,18,235)),(q,8,(238,45,12))]:
            cv2.circle(frame,px(16*point),16*r,color,-1,cv2.LINE_AA,4)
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
        row.append([mom["m10"]/mom["m00"],mom["m01"]/mom["m00"]])
    centers.append(row)
cap.release()

matches = []
with tempfile.TemporaryDirectory() as tmp:
    subprocess.run(["ffmpeg","-v","error","-i",str(video),tmp+"/%03d.png"],check=True)
    last = np.array([[110.,112.],[148.,112.]])
    for k,path in enumerate(sorted(Path(tmp).glob("*.png"))):
        im = J("javax.imageio.ImageIO").read(J("java.io.File")(str(path)))
        if k == 0:
            templates = [Matcher(im.getSubimage(x-12,y-12,24,24),None) for x,y in last.astype(int)]
        row = []
        for i,matcher in enumerate(templates):
            # Recenter marker search using this frame's measured center shift.
            guess = last[i] if i==0 else last[i]+row[0]-last[0]
            x,y = px(guess)
            pt = matcher.getMatchLocation(im,Rect(x-21,y-21,42,42),None,0,0,0)
            if pt is None:
                raise ValueError(f"Missing target at {k}")
            row.append(np.array([pt.getX()+12,pt.getY()+12]))
        last = np.array(row)
        matches.append(last)

def fit_motion(z,method):
    coeff = np.polyfit(t,z,2)
    if method=="Tracker":
        fit = Fit(j.JArray(j.JDouble)([0.,0.,0.]))
        fit.fitData(t.tolist(),z.tolist())
        java = [fit.getParameterValue(i) for i in range(3)]
        np.testing.assert_allclose(java,coeff,atol=1e-8)
        coeff = java
    A,B,C = coeff
    return 2*A,2*A*t[-1]+B

def metrics(acc,alpha,v,w,s,phi):
    kt,kr = mass*v*v/2,I*w*w/2
    slip = s-R*phi
    return [acc,alpha,v,w,s[-1],phi[-1],kt,kr,mass*g*s[-1]*np.sin(beta),
            kt+kr-mass*g*s[-1]*np.sin(beta),np.sqrt(np.mean(slip**2)),max(abs(slip)),v-R*w]

results = pd.DataFrame(dict(metric=["a_m_s2","alpha_rad_s2","final_v_m_s","final_omega_rad_s",
    "travel_m","rotation_rad","final_trans_J","final_rot_J","potential_drop_J",
    "energy_residual_J","slip_rms_m","slip_max_abs_m","final_v_minus_Romega_m_s"],
    target=metrics(a,a/R,a*t[-1],a*t[-1]/R,distance,angle)))
data = pd.DataFrame(dict(frame=np.arange(len(t)),time_s=t,true_s_m=distance,true_rad=angle))
fig,(ax,err) = plt.subplots(2,1,figsize=(9,6),sharex=True,layout="constrained")
ax.plot(t,distance,color="black",label="Reference")
for label,points,symbol in [("Python",centers,"o"),("Tracker",matches,"+")]:
    p = np.asarray(points)
    assert p.shape==(len(t),2,2) and np.isfinite(p).all()
    c,q = p[:,0],p[:,1]
    s = (c-c[0])@direction/scale
    dx,dy = (q-c).T
    phi = np.unwrap(np.arctan2(dy,dx))
    phi = phi-phi[0]
    acc,v = fit_motion(s,label)
    alpha,w = fit_motion(phi,label)
    results[label] = metrics(acc,alpha,v,w,s,phi)
    results[label+"_abs_error"] = abs(results[label]-results.target)
    for key,vals in zip(["cx_px","cy_px","mx_px","my_px","s_m","angle_rad","slip_m"],
                        [*c.T,*q.T,s,phi,s-R*phi]):
        data[label+"_"+key] = vals
    ax.plot(t,R*phi,symbol,markevery=3,fillstyle="none",label=label+" arc length")
    err.plot(t,1000*(s-R*phi),label=label)
ax.set(title="C07   |   Rolling sphere on a 15° incline",ylabel="Distance (m)")
err.set(xlabel="Time (s)",ylabel="Travel minus arc length (mm)")
for panel in (ax,err):
    panel.grid(alpha=.2)
    panel.legend()
fig.savefig("motion.png",dpi=115)
results["method_gap"] = abs(results.Python-results.Tracker)
results.to_csv("results.csv",index=False,float_format="%.10f")
data.to_csv("tracks.csv",index=False,float_format="%.10f")
print(results.to_string(index=False),sha(video))
with zipfile.ZipFile("C07_outputs.zip","w") as z:
    for file in [video,"tracks.csv","results.csv","motion.png"]:
        z.write(file)
