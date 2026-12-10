import subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SRC="/mnt/user-data/uploads/Documents/PAULA TRAINING/Fotos/surf skate/"
W,H=1080,1920; CW=608
F='/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf'
# (archivo, inicio, fin, [(t, centro_x 0-1)])
clips=[('IMG_2321 2.mov', 0, 3.8, [(0, 0.58), (1, 0.6), (1.3, 0.68), (1.6, 0.75), (2.0, 0.62), (2.5, 0.47), (3.0, 0.43), (3.8, 0.48)]), ('IMG_2321.mov', 0, 5.15, [(0, 0.38), (0.5, 0.5), (1, 0.55), (1.5, 0.58), (2.5, 0.58), (3, 0.52), (5.15, 0.55)]), ('IMG_2013.MOV', 0, 2.0, [(0, 0.36), (1, 0.39), (2, 0.41)]), ('IMG_2005.mov', 2.5, 5.5, [(0, 0.4), (0.5, 0.32), (1.0, 0.35), (1.5, 0.36), (2.0, 0.4), (2.5, 0.38), (3.0, 0.4)])]
def expr(kf):
    lo,hi=CW/2/1920,1-CW/2/1920
    kf=[(t,min(hi,max(lo,c))) for t,c in kf]
    e=f"{kf[-1][1]*1920-CW/2:.1f}"
    for (t0,c0),(t1,c1) in reversed(list(zip(kf,kf[1:]))):
        x0,x1=c0*1920-CW/2,c1*1920-CW/2
        e=f"if(lt(t,{t1}),{x0:.1f}+({x1-x0:.1f})*(t-{t0})/{t1-t0},{e})"
    return e
segs=[]
for i,(f,a,b,kf) in enumerate(clips):
    o=f"seg{i}.mp4"
    vf=f"fps=30,crop={CW}:1080:'{expr(kf)}':0,scale={W}:{H}:flags=lanczos,unsharp=5:5:0.6,eq=saturation=1.04,setsar=1"
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(a),"-to",str(b),"-i",SRC+f,"-vf",vf,"-an","-c:v","libx264","-crf","17","-preset","veryfast","-pix_fmt","yuv420p",o],check=True)
    segs.append(o)
open("lista.txt","w").write("".join(f"file '{s}'\n" for s in segs))
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i","lista.txt","-c","copy","base.mp4"],check=True)
# textos tipo diario, palabra a palabra
def png(lines,nshow,name):
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay); f=ImageFont.truetype(F,72)
    words=[(li,w) for li,l in enumerate(lines) for w in l.split()]
    y0=560; k=0
    for li,l in enumerate(lines):
        ws=l.split(); full=d.textlength(l,font=f); x=(W-full)/2
        for w in ws:
            if k<nshow: d.text((x,y0+li*92),w,font=f,fill=(250,247,246))
            x+=d.textlength(w+' ',font=f); k+=1
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).bitmap((0,0),lay.getchannel('A'),fill=(0,0,0,200))
    out=Image.new('RGBA',(W,H),(0,0,0,0)); out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12))); out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(3))); out.alpha_composite(lay)
    out.save(name); return len(words)
png(["No tienes que","tenerlo todo claro.","Solo tienes que dar","el primer paso."],99,"todo.png")
subprocess.run(["ffmpeg","-v","error","-y","-i","base.mp4","-i","todo.png","-f","lavfi","-i","anullsrc=r=44100:cl=stereo","-filter_complex","[0:v][1:v]overlay=0:0[v]","-map","[v]","-map","2:a","-shortest","-c:v","libx264","-crf","20","-maxrate","8M","-bufsize","16M","-preset","medium","-pix_fmt","yuv420p","-c:a","aac","-movflags","+faststart","reel.mp4"],check=True)
