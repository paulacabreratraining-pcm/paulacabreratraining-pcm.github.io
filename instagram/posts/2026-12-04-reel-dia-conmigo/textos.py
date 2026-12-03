from PIL import Image, ImageDraw, ImageFont, ImageFilter
F='/usr/share/fonts/opentype/inter/'
def font(n,s): return ImageFont.truetype(F+n,s)
W,H=1080,1920; PINK=(243,198,211); OFF=(250,247,246); NAVY=(31,59,92); BLUE=(169,200,232)
def grad(im,y0,y1,amax):
    g=Image.new('L',(1,H))
    for y in range(H):
        a=0
        if y0<=y<=y1:
            m=(y0+y1)/2; a=int(amax*(1-abs(y-m)/((y1-y0)/2))**0.6)
        g.putpixel((0,y),a)
    gl=Image.new('RGBA',(W,H),(0,0,0,0)); gl.putalpha(g.resize((W,H))); im.alpha_composite(gl)
def sombra(im,draw_fn):
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); draw_fn(ImageDraw.Draw(sh),(0,0,0,190))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8))); draw_fn(ImageDraw.Draw(im),None)
def diario(path,lines,y=1230):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); grad(im,y-170,y+len(lines)*80+170,110)
    f=font('InterDisplay-Bold.otf',60)
    def d(dr,c):
        for i,t in enumerate(lines):
            w=dr.textlength(t,font=f); assert w<990,(t,w); dr.text(((W-w)/2,y+i*80),t,font=f,fill=c or OFF)
    sombra(im,d); im.save(path)
def gancho(path,n):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); grad(im,150,900,150)
    big=font('InterDisplay-Black.otf',150); sub=font('InterDisplay-BoldItalic.otf',64)
    def d(dr,c):
        if n>=1:
            t='UN' if n==1 else 'UN DÍA'; w=dr.textlength('UN DÍA',font=big); dr.text(((W-w)/2,330),t,font=big,fill=c or OFF)
        if n>=3:
            w=dr.textlength('CONMIGO',font=big); dr.text(((W-w)/2,480),'CONMIGO',font=big,fill=c or OFF)
        if n>=4:
            t='uni, trabajo y HYROX'; w=dr.textlength(t,font=sub); dr.text(((W-w)/2,660),t,font=sub,fill=c or PINK)
    sombra(im,d); im.save(path)
def final(path):
    im=Image.new('RGBA',(W,H),NAVY+(225,))
    logo=Image.open('/home/claude/paulacabreratraining-pcm.github.io/icono.png').convert('RGBA').resize((170,170))
    im.alpha_composite(logo,((W-170)//2,600)); dr=ImageDraw.Draw(im)
    def c(t,f,y,col):
        w=dr.textlength(t,font=f); dr.text(((W-w)/2,y),t,font=f,fill=col)
    b=font('InterDisplay-Black.otf',90)
    c('UN DÍA',b,830,OFF); c('CUALQUIERA',b,930,OFF)
    c('¿Cómo es el tuyo?',font('InterDisplay-BoldItalic.otf',60),1065,PINK)
    c('@paulacabrera.training',font('InterDisplay-Medium.otf',36),1175,BLUE)
    im.save(path)
[gancho(f't_gancho{n}.png',n) for n in range(1,5)]
T={'uni':['Mañana de clase en la uni.'],'carretera':['Y de la uni, al gimnasio.'],
'mochila':['Cojo la mochila','y para dentro.'],'andando':['Antes de trabajar,','toca entrenar.'],
'escalera':['Hoy, HYROX.'],'corro':['Correr…'],'remo':['…remar…'],'cajon':['…saltar al cajón…'],
'trineo':['…y trineo:','empujar y arrastrar.'],'agua':['Agua, que me la he ganado.'],'comida':['A comer, que empiezan','las clases.'],
'natacion':['Primero, natación.'],'pilates':['Luego, pilates…'],'baile':['…y para terminar, baile.'],
'adios':['¡Hasta mañana!'],'casa':['Y a casa:','cenar y a dormir.']}
for k,v in T.items(): diario(f't_{k}.png',v)
