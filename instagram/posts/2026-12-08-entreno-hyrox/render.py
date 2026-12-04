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
S=[]; N=13
def pie(im,n,col=OFF):
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay); f=font('InterDisplay-SemiBold.otf',28)
    d.text((60,H-66),'@paulacabrera.training',font=f,fill=col)
    if n: d.text((W-60-d.textlength(f'{n}/{N}',font=f),H-66),f'{n}/{N}',font=f,fill=col)
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).bitmap((0,0),lay.getchannel('A'),fill=(0,0,0,220))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5))); im.alpha_composite(lay)
def diario(im,lineas,y):
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    for t,fn,sz,dy in lineas:
        f=font(fn,sz); d.text(((W-d.textlength(t,font=f))/2,y+dy),t,font=f,fill=OFF)
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).bitmap((0,0),lay.getchannel('A'),fill=(0,0,0,225))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10))); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(3))); im.alpha_composite(lay)
def prueba(k,pos,bloque,nombre):
    im=foto(k,pos)
    if bloque: diario(im,[(bloque,'InterDisplay-Medium.otf',38,0),(nombre,'InterDisplay-Bold.otf',68,50)],1080)
    else: diario(im,[(nombre,'InterDisplay-Bold.otf',68,0)],1130)
    return im
im=foto('d6545d4c',0.5); diario(im,[('Mi entreno de HYROX','InterDisplay-Bold.otf',86,0),('completo, prueba a prueba','InterDisplay-Medium.otf',46,105)],170); pie(im,0); S.append(im)
P=[('8657767c',0.25,'Bloque 1','Correr'),('a5e06307',0.6,'','Zancadas con saco'),('832bf123',0.35,'','Remo'),('963ef4b9',0.6,'','Salto al cajón'),
   ('44ed9bd4',0.3,'Bloque 2','Correr'),('ca51ace8',0.15,'','Farmer carry'),('3710947d',0.1,'','Wall ball'),('22e99e3a',0.3,'','Air bike'),
   ('8d7bb37c',0.3,'Bloque 3','Correr'),('b3abff67',0.05,'','Empuje de trineo'),('92c3feff',0.05,'','Arrastre de trineo')]
for i,(k,pos,bl,nom) in enumerate(P,2):
    im=prueba(k,pos,bl,nom); pie(im,i); S.append(im)
im=foto('d1aaa5ff',0.6); diario(im,[('Y así termino.','InterDisplay-Bold.otf',72,0),('¿Lo probarías? Guárdalo','InterDisplay-Medium.otf',44,90)],1040); pie(im,13); S.append(im)
import os; os.makedirs('out',exist_ok=True)
for i,s in enumerate(S,1): s.convert('RGB').save(f'out/slide-{i}.jpg',quality=92)
th=[s.convert('RGB').resize((216,270)) for s in S]; o=Image.new('RGB',(216*7,270*2))
for i,t in enumerate(th): o.paste(t,((i%7)*216,(i//7)*270))
o.save('tira.jpg',quality=85)
