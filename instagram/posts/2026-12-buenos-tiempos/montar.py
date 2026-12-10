import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SRC="/mnt/user-data/uploads/Documents/PAULA TRAINING/Fotos/"
W,H=1080,1920
F='/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf'
# (archivo, ini, fin, ancho_fuente_tras_escalar_a_1920_de_alto, [(t,centro)])
clips=[("HOVER_20250831_composed_1756663755644.mov",0,4.75,3413,[(0,.49),(2,.48),(3,.52),(4.75,.49)]),
       ("IMG_9739.MOV",0.9,3.2,3413,[(0,.44),(0.6,.46),(1.0,.54),(1.6,.59),(2.3,.62)]),
       ("1E67D078-884C-4C37-B776-22FA1730629C.mov",0,1.94,2560,[(0,.30),(1.94,.28)]),
       ("66D099CA-BAE5-4038-81AC-CBFCC64A1C1E.mov",0,2.0,1440,[(0,.5),(2,.5)])]
def expr(kf,SW):
    lo,hi=W/2/SW,1-W/2/SW
    kf=[(t,min(hi,max(lo,c))) for t,c in kf]
    e=f"{kf[-1][1]*SW-W/2:.1f}"
    for (t0,c0),(t1,c1) in reversed(list(zip(kf,kf[1:]))):
        x0,x1=c0*SW-W/2,c1*SW-W/2
        e=f"if(lt(t,{t1}),{x0:.1f}+({x1-x0:.1f})*(t-{t0})/{t1-t0},{e})"
    return e
segs=[]
for i,(f,a,b,SW,kf) in enumerate(clips):
    o=f"seg{i}.mp4"
    vf=f"fps=30,scale=-2:{H}:flags=lanczos,crop={W}:{H}:'{expr(kf,SW)}':0,eq=saturation=1.05,setsar=1"
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(a),"-to",str(b),"-i",SRC+f,"-vf",vf,"-an","-c:v","libx264","-crf","17","-preset","veryfast","-pix_fmt","yuv420p",o],check=True)
    segs.append(o)
open("lista.txt","w").write("".join(f"file '{s}'\n" for s in segs))
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i","lista.txt","-c","copy","base.mp4"],check=True)
lines=["Un día te darás cuenta","de que estos eran","los buenos tiempos."]
lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay); f=ImageFont.truetype(F,74)
y0=1150
for i,l in enumerate(lines):
    d.text(((W-d.textlength(l,font=f))/2,y0+i*94),l,font=f,fill=(250,247,246))
sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).bitmap((0,0),lay.getchannel('A'),fill=(0,0,0,210))
out=Image.new('RGBA',(W,H),(0,0,0,0)); out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12))); out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(3))); out.alpha_composite(lay); out.save("texto.png")
subprocess.run(["ffmpeg","-v","error","-y","-i","base.mp4","-i","texto.png","-f","lavfi","-i","anullsrc=r=44100:cl=stereo","-filter_complex","[0:v][1:v]overlay=0:0[v]","-map","[v]","-map","2:a","-shortest","-c:v","libx264","-crf","20","-maxrate","8M","-bufsize","16M","-preset","medium","-pix_fmt","yuv420p","-c:a","aac","-movflags","+faststart","reel.mp4"],check=True)
