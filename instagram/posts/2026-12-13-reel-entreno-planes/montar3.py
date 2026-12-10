import subprocess, sys
S="/mnt/user-data/uploads/Documents/PAULA TRAINING/Fotos/"
W,H=1080,1920
# color cálido unificado, sin grano (el grano empeora la compresión de Instagram)
GRADE="eq=contrast=1.03:saturation=1.08:gamma=1.01,colorbalance=rs=0.035:gs=0.01:bs=-0.035:rm=0.025:bm=-0.025,curves=all='0/0.02 1/0.98',vignette=angle=PI/7"
def expr(kf,SW):
    lo,hi=W/2/SW,1-W/2/SW
    kf=[(t,min(hi,max(lo,c))) for t,c in kf]
    e=f"{kf[-1][1]*SW-W/2:.1f}"
    for (t0,c0),(t1,c1) in reversed(list(zip(kf,kf[1:]))):
        x0,x1=c0*SW-W/2,c1*SW-W/2
        e=f"if(lt(t,{t1}),{x0:.1f}+({x1-x0:.1f})*(t-{t0})/{t1-t0},{e})"
    return e
def run(o,f,a,b,SW,kf,amt,speed=1.0,extra=""):
    n=int((b-a)/speed*30)
    # recorte a 9:16 al doble de resolución, zoom suave y reducción final a 1080x1920 (más nitidez)
    vf=(f"scale=-2:{2*H}:flags=lanczos,crop={2*W}:{2*H}:'2*({expr(kf,SW)})':0,{extra}"
        f"setpts=PTS/{speed},fps=30,"
        f"zoompan=z='1+{amt}*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps=30,"
        f"unsharp=5:5:0.5:5:5:0.0,{GRADE},setsar=1")
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(a),"-to",str(b),"-i",S+f,"-vf",vf,"-an","-c:v","libx264","-crf","14","-preset","slow","-pix_fmt","yuv420p",o],check=True)
    return (b-a)/speed
segs=[]
segs.append(("q0.mp4",run("q0.mp4","HOVER_20250831_composed_1756663755644.mov",0,4.75,3413,[(0,.49),(2,.48),(3,.52),(4.75,.49)],0.05)))
segs.append(("q1.mp4",run("q1.mp4","IMG_9739.MOV",1.55,2.65,3413,[(0,.5),(0.5,.55),(1.1,.58)],0.03,extra="hqdn3d=2:2:4:4,")))
segs.append(("q2.mp4",run("q2.mp4","66D099CA-BAE5-4038-81AC-CBFCC64A1C1E.mov",0,2.0,1440,[(0,.5),(2,.5)],0.05,speed=1.25)))
open("segs.txt","w").write("\n".join(f"{s} {d}" for s,d in segs))
