from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance
import glob
F='/usr/share/fonts/opentype/inter/'
def font(n,s): return ImageFont.truetype(F+n,s)
W,H=1080,1350; PINK=(243,198,211); OFF=(250,247,246); NAVY=(31,59,92)
def foto(k,pos=0.5,blur=()):
    im=ImageOps.exif_transpose(Image.open(glob.glob('/mnt/user-data/uploads/'+k+'-*')[0])).convert('RGB')
    s=max(W/im.width,H/im.height); im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
    y=int((im.height-H)*pos); x=(im.width-W)//2; im=im.crop((x,y,x+W,y+H))
    for (x0,y0,x1,y1) in blur:
        b=(int(x0*W),int(y0*H),int(x1*W),int(y1*H)); r=im.crop(b); r=r.resize((max(1,r.width//25),max(1,r.height//25))).resize(r.size,Image.NEAREST).filter(ImageFilter.GaussianBlur(4)); im.paste(r,b)
    im=ImageEnhance.Color(im).enhance(1.05)
    return im.convert('RGBA')
def texto(im,items,col=OFF,shadow=True):
    # items: (texto, fuente, tamaño, x, y, color opcional)
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); sh=Image.new('RGBA',(W,H),(0,0,0,0))
    d=ImageDraw.Draw(lay); ds=ImageDraw.Draw(sh)
    for t,fn,sz,x,y,*c in items:
        f=font(fn,sz); cc=c[0] if c else col
        if x=='c': x=(W-d.textlength(t,font=f))/2
        d.text((x,y),t,font=f,fill=cc)
        if shadow and cc!=NAVY: ds.text((x,y),t,font=f,fill=(0,0,0,200))
    if shadow:
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6))); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(2)))
    im.alpha_composite(lay)
def pie(im,n,col=OFF):
    d=ImageDraw.Draw(im); f=font('InterDisplay-SemiBold.otf',30)
    t='@paulacabrera.training'; d.text((60,H-70),t,font=f,fill=col)
    if n: d.text((W-60-d.textlength(f'{n}/10',font=f),H-70),f'{n}/10',font=f,fill=col)
B='InterDisplay-Black.otf'; BO='InterDisplay-Bold.otf'; BI='InterDisplay-BoldItalic.otf'
S=[]
# 1 portada
im=foto('a5e06307',0.15); texto(im,[('MI ENTRENO',B,118,60,110),('DE HYROX',B,118,60,235),('completo, bloque a bloque',BI,52,64,370,PINK),('Desliza →',BO,40,60,1210)]); pie(im,0); S.append(im)
# 2 correr
im=foto('8657767c',0.2,blur=[(0.0,0.30,0.38,0.52)]); texto(im,[('Cada bloque',B,86,60,90,NAVY),('empieza corriendo',B,86,60,185,NAVY)],shadow=False); pie(im,2,NAVY); S.append(im)
# 3 bloque 1 remo
im=foto('832bf123',0.1); texto(im,[('BLOQUE 1',B,96,60,80,NAVY),('Correr · Zancadas con saco',BO,46,60,200,NAVY),('Remo · Salto al cajón',BO,46,60,258,NAVY)],shadow=False); pie(im,3); S.append(im)
# 4 cajón
im=foto('963ef4b9',0.35); texto(im,[('Salto al cajón',B,70,60,90,NAVY)],shadow=False); pie(im,4); S.append(im)
# 5 bloque 2 farmer
im=foto('ca51ace8',0.05); texto(im,[('BLOQUE 2',B,96,60,110),('Correr · Farmer carry',BO,48,60,232),('Wall ball · Air bike',BO,48,60,292)]); pie(im,5); S.append(im)
# 6 wall ball
im=foto('3710947d',0.1); texto(im,[('Wall ball',B,80,60,110)]); pie(im,6); S.append(im)
# 7 air bike
im=foto('22e99e3a',0.3); texto(im,[('Air bike',B,80,60,1080,OFF)]); pie(im,7); S.append(im)
# 8 bloque 3 empuje
im=foto('b3abff67',0.05); texto(im,[('BLOQUE 3',B,96,60,110),('Correr · Empuje de trineo',BO,48,60,232),('Arrastre de trineo',BO,48,60,292)]); pie(im,8); S.append(im)
# 9 arrastre
im=foto('92c3feff',0.05); texto(im,[('Arrastre de trineo',B,72,60,120)]); pie(im,9); S.append(im)
# 10 final
im=foto('d1aaa5ff',0.5); texto(im,[('Y así termino.',B,84,60,90,NAVY),('¿Lo probarías? Guárdalo',BO,50,60,205,NAVY)],shadow=False); pie(im,10,NAVY); S.append(im)
import os; os.makedirs('out',exist_ok=True)
for i,s in enumerate(S,1): s.convert('RGB').save(f'out/slide-{i}.jpg',quality=92)
th=[s.convert('RGB').resize((216,270)) for s in S]; o=Image.new('RGB',(216*5,270*2))
for i,t in enumerate(th): o.paste(t,((i%5)*216,(i//5)*270))
o.save('tira.jpg',quality=85)
