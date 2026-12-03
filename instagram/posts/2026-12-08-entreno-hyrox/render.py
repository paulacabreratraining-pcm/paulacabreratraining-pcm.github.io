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
        if shadow: ds.text((x,y),t,font=f,fill=(0,0,0,235))
    if shadow:
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14))); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6))); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(2)))
    im.alpha_composite(lay)
def pie(im,n,col=OFF):
    d=ImageDraw.Draw(im); f=font('InterDisplay-SemiBold.otf',30)
    t='@paulacabrera.training'; d.text((60,H-70),t,font=f,fill=col)
    if n: d.text((W-60-d.textlength(f'{n}/10',font=f),H-70),f'{n}/10',font=f,fill=col)
B='InterDisplay-Black.otf'; BO='InterDisplay-Bold.otf'; BI='InterDisplay-BoldItalic.otf'
S=[]; N=11
def pie(im,n,col=OFF):
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay); f=font('InterDisplay-SemiBold.otf',30)
    d.text((60,H-70),'@paulacabrera.training',font=f,fill=col)
    if n: d.text((W-60-d.textlength(f'{n}/{N}',font=f),H-70),f'{n}/{N}',font=f,fill=col)
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).bitmap((0,0),lay.getchannel('A'),fill=(0,0,0,220))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5))); im.alpha_composite(lay)
def prueba(k,pos,bloque,nombre,arriba=True,blur=()):
    im=foto(k,pos,blur=blur); y=90 if arriba else 1010
    texto(im,[(bloque,BO,40,60,y,PINK),(nombre,B,92,60,y+52)]); return im
# 1 portada
im=foto('d6545d4c',0.5); texto(im,[('MI ENTRENO',B,118,60,110),('DE HYROX',B,118,60,235),('completo, prueba a prueba',BI,52,64,370),('Desliza →',BO,40,60,1180)]); pie(im,0); S.append(im)
P=[('8657767c',0.25,'BLOQUE 1','Correr',False,[(0.0,0.30,0.38,0.52)]),
   ('a5e06307',0.6,'BLOQUE 1','Zancadas con saco',False,[]),
   ('832bf123',0.35,'BLOQUE 1','Remo',False,[]),
   ('963ef4b9',0.6,'BLOQUE 1','Salto al cajón',False,[]),
   ('ca51ace8',0.05,'BLOQUE 2','Farmer carry',True,[]),
   ('3710947d',0.1,'BLOQUE 2','Wall ball',True,[]),
   ('22e99e3a',0.3,'BLOQUE 2','Air bike',False,[]),
   ('b3abff67',0.05,'BLOQUE 3','Empuje de trineo',True,[]),
   ('92c3feff',0.05,'BLOQUE 3','Arrastre de trineo',True,[])]
for i,(k,pos,bl,nom,arr,bb) in enumerate(P,2):
    im=prueba(k,pos,bl,nom,arr,bb); pie(im,i); S.append(im)
im=foto('d1aaa5ff',0.6); texto(im,[('Y así termino.',B,84,60,960),('¿Lo probarías? Guárdalo',BO,50,60,1070)]); pie(im,11); S.append(im)
import os; os.makedirs('out',exist_ok=True)
for i,s in enumerate(S,1): s.convert('RGB').save(f'out/slide-{i}.jpg',quality=92)
th=[s.convert('RGB').resize((216,270)) for s in S]; o=Image.new('RGB',(216*6,270*2))
for i,t in enumerate(th): o.paste(t,((i%6)*216,(i//6)*270))
o.save('tira.jpg',quality=85)
