import subprocess,glob
U='/mnt/user-data/uploads/'
def src(k): return glob.glob(U+k+'-*')[0]
FIT="scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1"
ROAD="crop=iw:ih*0.42:0:0,crop=ih*9/16:ih:(iw-ih*9/16)/2:0,scale=1080:1920:flags=lanczos,setsar=1,unsharp=5:5:0.6"
G="eq=saturation=1.06:contrast=1.03"
# nombre, fuente, ss, largo fuente, duración salida, texto, fade texto, cajas a difuminar (fracciones), modo
S=[
('gancho','d9ff4703',0.0,1.9,2.2,'GANCHO',1,[],FIT),
('uni','26c5f792',0.5,1.8,1.8,'t_uni.png',1,[],FIT),
('carretera','8300e3cf',0.4,1.7,1.7,'t_carretera.png',1,[],ROAD),
('mochila','f320e45c',0.0,1.5,1.5,'t_mochila.png',1,[],FIT),
('furgo','ffdb5b27',0.2,1.5,1.5,'t_mochila.png',0,[],FIT),
('andando','5103bc02',1.6,1.8,1.6,'t_andando.png',1,[],FIT),
('puerta','62df1eb1',0.3,1.6,1.4,'t_andando.png',0,[],FIT),
('escalera','367d3729',0.2,1.9,1.8,'t_escalera.png',1,[],FIT),
('corro','7a05f991',0.6,1.7,1.6,'t_corro.png',1,[],FIT),
('remo','f2652e5c',1.8,1.7,1.6,'t_remo.png',1,[],FIT),
('cajon','40b0a277',0.8,1.8,1.6,'t_cajon.png',1,[],FIT),
('empuje','d9ff4703',0.0,1.7,1.6,'t_trineo.png',1,[],FIT),
('arrastre','b99684f1',0.8,1.8,1.6,'t_trineo.png',0,[],FIT),
('agua','b1ea6baf',1.0,1.8,1.7,'t_agua.png',1,[],FIT),
('comida','05d8cc5d',0.1,2.0,1.8,'t_comida.png',1,[],FIT),
('natacion','e8bc7e53',0.4,1.7,1.9,'t_natacion.png',1,[(0.76,0.55,1.0,0.75)],FIT),
('pilates1','18c05ec7',0.0,1.45,1.45,'t_pilates.png',1,[],FIT),
('pilates2','51f0eec9',0.0,1.4,1.4,'t_pilates.png',0,[],FIT),
('baile','7ae9df2c',3.0,2.4,2.2,'t_baile.png',1,[],FIT),
('adios','d90ad370',0.3,2.0,1.8,'t_adios.png',1,[],FIT),
('casa1','6a031d0d',0.2,1.6,1.5,'t_casa.png',1,[],FIT),
('casa2','f2024dd2',0.0,1.7,1.6,'t_casa.png',0,[],FIT),
]
def run(c): subprocess.run(c,shell=True,check=True)
files=[]
for i,(n,k,ss,L,D,png,fade,boxes,mode) in enumerate(S):
    f=src(k); chain=f"[0:v]setpts=PTS*{D/L:.4f},fps=30,{mode},{G}"
    if boxes:
        chain+=",split="+str(len(boxes)+1)+"[b0]"+"".join(f"[c{j}]" for j in range(len(boxes)))+";"
        cur="b0"
        for j,(x0,y0,x1,y1) in enumerate(boxes):
            X,Y,Wb,Hb=int(x0*1080),int(y0*1920),int((x1-x0)*1080)//2*2,int((y1-y0)*1920)//2*2
            chain+=f"[c{j}]crop={Wb}:{Hb}:{X}:{Y},scale={max(2,Wb//28)}:{max(2,Hb//28)},scale={Wb}:{Hb}:flags=neighbor,boxblur=6:2[p{j}];[{cur}][p{j}]overlay={X}:{Y}[o{j}];"
            cur=f"o{j}"
        chain+=f"[{cur}]null[v]"
    else: chain+="[v]"
    if png=='GANCHO':
        run(f"""ffmpeg -v error -y -ss {ss} -t {L} -i {f} -loop 1 -i t_gancho1.png -loop 1 -i t_gancho2.png -loop 1 -i t_gancho3.png -loop 1 -i t_gancho4.png -filter_complex "{chain};[v][1:v]overlay=0:0:enable='between(t,0.10,0.45)'[a];[a][2:v]overlay=0:0:enable='between(t,0.45,0.80)'[b];[b][3:v]overlay=0:0:enable='between(t,0.80,1.20)'[c];[c][4:v]overlay=0:0:enable='gte(t,1.20)',format=yuv420p[o]" -map "[o]" -an -t {D} -r 30 -c:v libx264 -crf 17 -preset veryfast s{i:02d}.mp4""")
        files.append(f"s{i:02d}.mp4"); continue
    tf=f"fade=in:st=0.05:d=0.25:alpha=1," if fade else ""
    run(f"""ffmpeg -v error -y -ss {ss} -t {L} -i {f} -loop 1 -i {png} -filter_complex "{chain};[1:v]format=rgba,{tf}null[t];[v][t]overlay=0:0,format=yuv420p[o]" -map "[o]" -an -t {D} -r 30 -c:v libx264 -crf 17 -preset veryfast s{i:02d}.mp4""")
    files.append(f"s{i:02d}.mp4")

open('lista.txt','w').write(''.join(f"file '{x}'\n" for x in files))
run("ffmpeg -v error -y -f concat -safe 0 -i lista.txt -c copy video.mp4")
print(subprocess.check_output("ffprobe -v error -show_entries format=duration -of csv=p=0 video.mp4",shell=True).decode())
