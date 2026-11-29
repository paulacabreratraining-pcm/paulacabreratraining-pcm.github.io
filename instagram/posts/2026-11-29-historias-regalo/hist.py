from PIL import Image, ImageDraw, ImageFont, ImageFilter
F='/usr/share/fonts/opentype/inter/'
def f(n,s): return ImageFont.truetype(F+n,s)
W,H=1080,1920
NAVY=(18,42,78); N2=(31,59,92); PINK=(243,198,211); PINK2=(229,154,178); BLUE=(169,200,232); OFF=(250,247,246)
logo=Image.open('/home/claude/paulacabreratraining-pcm.github.io/icono.png').convert('RGBA')
def fondo(bg=NAVY):
    im=Image.new('RGBA',(W,H),bg+(255,)); d=ImageDraw.Draw(im)
    # franjas diagonales arriba a la derecha y abajo a la izquierda
    s=Image.new('RGBA',(W,H),(0,0,0,0)); sd=ImageDraw.Draw(s)
    sd.polygon([(620,0),(820,0),(W,180),(W,380)],fill=PINK)
    sd.polygon([(860,0),(930,0),(W,110),(W,180)],fill=BLUE)
    sd.polygon([(0,1600),(0,1760),(260,H),(110,H)],fill=PINK)
    im.alpha_composite(s); return im
def centro(d,t,font,y,col):
    w=d.textlength(t,font=font); d.text(((W-w)/2,y),t,font=font,fill=col)
def tarjeta(w=760):
    h=int(w*0.62); c=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(c)
    d.rounded_rectangle((0,0,w-1,h-1),36,fill=OFF)
    d.rectangle((0,0,w,int(h*0.30)),fill=N2); d.rounded_rectangle((0,0,w-1,int(h*0.30)+40),36,fill=N2); d.rectangle((0,int(h*0.30),w,int(h*0.30)+40),fill=OFF)
    d.polygon([(w-170,0),(w-90,0),(w,70),(w,150)],fill=PINK)
    lg=logo.resize((86,86)); c.alpha_composite(lg,(36,28))
    d.text((140,34),'Tarjeta regalo',font=f('InterDisplay-Black.otf',40),fill=OFF)
    d.text((140,80),'Paula Cabrera Training · Navidad 2026',font=f('InterDisplay-Medium.otf',22),fill=BLUE)
    y=int(h*0.30)+70
    for lab in ['Para','De parte de','Plan']:
        d.text((40,y),lab,font=f('InterDisplay-Bold.otf',26),fill=N2)
        d.line([(210,y+30),(w-40,y+30)],fill=(200,190,195),width=3); y+=70
    return c
def pegar_tarjeta(im,cx,cy,ang,w=760):
    c=tarjeta(w).rotate(ang,expand=True,resample=Image.BICUBIC)
    sh=Image.new('RGBA',c.size,(0,0,0,0)); sh.putalpha(c.getchannel('A').point(lambda a:int(a*0.5))); sh=sh.filter(ImageFilter.GaussianBlur(22))
    x,y=cx-c.width//2,cy-c.height//2; im.alpha_composite(sh,(x+14,y+26)); im.alpha_composite(c,(x,y))
# 1
im=fondo(); d=ImageDraw.Draw(im)
d.text((80,330),'REGALA',font=f('InterDisplay-Black.otf',150),fill=OFF)
d.text((80,485),'ENTRENAMIENTO',font=f('InterDisplay-Black.otf',100),fill=PINK)
d.text((84,620),'esta Navidad',font=f('InterDisplay-BoldItalic.otf',70),fill=OFF)
pegar_tarjeta(im,W//2,1130,-6)
centro(d,'Un plan hecho a medida para alguien que quieres',f('InterDisplay-Medium.otf',38),1480,(201,214,230))
im.convert('RGB').save('historia-1.jpg',quality=93)
# 2
im=fondo(); d=ImageDraw.Draw(im)
d.text((80,300),'TÚ ELIGES',font=f('InterDisplay-Black.otf',130),fill=OFF)
d.text((80,430),'EL PLAN',font=f('InterDisplay-Black.otf',130),fill=PINK)
items=[('Plan online','Esencial, Plus o Premium: su plan de 4 semanas\nen el móvil y check-in cada semana.',PINK),
       ('Sesión presencial','60 minutos entrenando conmigo en Málaga.',BLUE),
       ('Bono','4 u 8 sesiones presenciales.',PINK)]
y=640
for t,s,col in items:
    d.rounded_rectangle((80,y,W-80,y+230),34,fill=col)
    d.text((120,y+34),t,font=f('InterDisplay-Black.otf',62),fill=N2)
    d.multiline_text((120,y+116),s,font=f('InterDisplay-Medium.otf',34),fill=N2,spacing=8)
    y+=270
centro(d,'Precios, por mensaje',f('InterDisplay-BoldItalic.otf',40),1470,(201,214,230))
im.convert('RGB').save('historia-2.jpg',quality=93)
# 3
im=fondo(); d=ImageDraw.Draw(im)
d.text((80,300),'ASÍ DE',font=f('InterDisplay-Black.otf',130),fill=OFF)
d.text((80,430),'FÁCIL',font=f('InterDisplay-Black.otf',130),fill=PINK)
pasos=[('1','Escríbeme por mensaje','con su nombre y el plan que quieres regalar.'),
       ('2','Te mando la tarjeta','personalizada, para enviar por el móvil o imprimir.'),
       ('3','Empieza cuando quiera','tiene 6 meses desde la compra.')]
y=650
for n,t,s in pasos:
    d.ellipse((80,y,200,y+120),fill=PINK); bb=d.textbbox((0,0),n,font=f('InterDisplay-Black.otf',72))
    d.text((140-(bb[0]+bb[2])/2,y+60-(bb[1]+bb[3])/2),n,font=f('InterDisplay-Black.otf',72),fill=N2)
    d.text((240,y+4),t,font=f('InterDisplay-Black.otf',54),fill=OFF)
    d.text((240,y+74),s,font=f('InterDisplay-Medium.otf',33),fill=(201,214,230))
    y+=250
im.convert('RGB').save('historia-3.jpg',quality=93)
# 4
im=fondo(PINK); d=ImageDraw.Draw(im)
s=Image.new('RGBA',(W,H),(0,0,0,0)); sd=ImageDraw.Draw(s)
sd.polygon([(620,0),(820,0),(W,180),(W,380)],fill=N2); im.alpha_composite(s)
d.text((80,320),'¿LA',font=f('InterDisplay-Black.otf',150),fill=N2)
d.text((80,470),'QUIERES?',font=f('InterDisplay-Black.otf',150),fill=N2)
pegar_tarjeta(im,W//2,900,5,w=640)
centro(d,'Toca el enlace para verla entera',f('InterDisplay-Bold.otf',44),1170,N2)
d.line([(510,1250),(540,1285),(570,1250)],fill=N2,width=10,joint='curve')
centro(d,'o escríbeme por mensaje',f('InterDisplay-BoldItalic.otf',46),1460,N2)
im.convert('RGB').save('historia-4.jpg',quality=93)
ims=[Image.open(f'historia-{i}.jpg').resize((270,480)) for i in range(1,5)]
o=Image.new('RGB',(1100,480),'white');[o.paste(x,(k*276,0)) for k,x in enumerate(ims)];o.save('todas.jpg')
