import subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1080,1920
lines=sys.argv[2:]; out=sys.argv[1]
F='/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf'
lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay); f=ImageFont.truetype(F,74)
for i,l in enumerate(lines): d.text(((W-d.textlength(l,font=f))/2,300+i*94),l,font=f,fill=(250,247,246))
sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).bitmap((0,0),lay.getchannel('A'),fill=(0,0,0,215))
o=Image.new('RGBA',(W,H),(0,0,0,0)); o.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12))); o.alpha_composite(sh.filter(ImageFilter.GaussianBlur(3))); o.alpha_composite(lay); o.save("txt.png")
segs=[(l.split()[0],float(l.split()[1])) for l in open("segs.txt")]
X=0.2; inp=[]; [inp.extend(["-i",s]) for s,_ in segs]
fc=[f"[{i}:v]settb=AVTB,setpts=PTS-STARTPTS,fps=30,format=yuv420p[v{i}]" for i in range(len(segs))]
last="[v0]"; t=segs[0][1]
for i in range(1,len(segs)):
    fc.append(f"{last}[v{i}]xfade=transition=fade:duration={X}:offset={t-X:.3f}[x{i}]"); t+=segs[i][1]-X; last=f"[x{i}]"
n=len(segs); inp+=["-i","txt.png","-f","lavfi","-i","anullsrc=r=44100:cl=stereo"]
fc.append(f"{last}[{n}:v]overlay=0:0[v]")
subprocess.run(["ffmpeg","-v","error","-y",*inp,"-filter_complex",";".join(fc),"-map","[v]","-map",f"{n+1}:a","-shortest","-c:v","libx264","-profile:v","high","-crf","16","-maxrate","14M","-bufsize","28M","-preset","slow","-pix_fmt","yuv420p","-r","30","-c:a","aac","-movflags","+faststart",out],check=True)
print(t)
