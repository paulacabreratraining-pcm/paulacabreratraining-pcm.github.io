"""Carrusel «Que tu propósito llegue a marzo»: fotos de Paula a sangre y letra tipo diario (blanco con sombra suave).
Uso, desde la raíz del repo: python3 instagram/posts/2027-01-03-carrusel-proposito-marzo/render.py"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance
AQUI = os.path.dirname(os.path.abspath(__file__)); BANCO = os.path.join(AQUI, '..', '..', 'fotos-paula')
F = '/usr/share/fonts/opentype/inter/'; W, H = 1080, 1350; OFF = (250, 247, 246)
def font(n, s): return ImageFont.truetype(F + n, s)
def foto(nombre, pos=0.5):
    im = ImageOps.exif_transpose(Image.open(os.path.join(BANCO, nombre))).convert('RGB')
    s = max(W / im.width, H / im.height); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    y = int((im.height - H) * pos); x = (im.width - W) // 2
    return ImageEnhance.Color(im.crop((x, y, x + W, y + H))).enhance(1.05).convert('RGBA')
def sombra(im, lay, r=(10, 3)):
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).bitmap((0, 0), lay.getchannel('A'), fill=(0, 0, 0, 225))
    for b in r: im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(b)))
    im.alpha_composite(lay)
def diario(im, lineas, y):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for t, fn, sz in lineas:
        f = font(fn, sz); tw = d.textlength(t, font=f); assert tw <= W - 100, t
        d.text(((W - tw) / 2, y), t, font=f, fill=OFF); y += int(sz * 1.25)
    sombra(im, lay)
N = 7
def pie(im, n):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); f = font('InterDisplay-SemiBold.otf', 28)
    d.text((60, H - 66), '@paulacabrera.training', font=f, fill=OFF)
    if n: d.text((W - 60 - d.textlength(f'{n}/{N}', font=f), H - 66), f'{n}/{N}', font=f, fill=OFF)
    sombra(im, lay, (5,))
BO, ME = 'InterDisplay-Bold.otf', 'InterDisplay-Medium.otf'
S = [
 ('2026-12-hyrox/92c3feff.jpg', 0.3, [('Que tu propósito', BO, 84), ('de entrenar', BO, 84), ('llegue a marzo', BO, 84), ('lo que dice la ciencia (y mi experiencia)', ME, 40)], 60),
 ('2026-12-empuje-trineo-frente.jpg', 0.55, [('Dilo en positivo.', BO, 72), ('«Voy a entrenar 2 días»', ME, 48), ('funciona mejor que «voy a dejar de…»', ME, 42)], 990),
 ('2026-12-hyrox/a5e06307.jpg', 0.6, [('Empieza con poco.', BO, 72), ('Dos días a la semana', ME, 48), ('ya cuentan.', ME, 48)], 1010),
 ('2026-12-hyrox/832bf123.jpg', 0.5, [('Un hábito no sale', BO, 72), ('en una semana.', BO, 72), ('En un estudio, de media, 66 días.', ME, 44)], 960),
 ('2026-12-hyrox/963ef4b9.jpg', 0.5, [('Fallar un día', BO, 72), ('no lo rompe.', BO, 72), ('Lo que cuenta es volver al siguiente.', ME, 44)], 960),
 ('2026-12-hyrox/ca51ace8.jpg', 0.55, [('Ponle día y hora.', BO, 72), ('«Martes y jueves, al salir de clase»', ME, 44), ('a mí me funciona más que «cuando pueda».', ME, 42)], 990),
 ('2026-12-pared-gris-sonriendo.jpg', 0.5, [('Guárdalo y vuelve', BO, 66), ('a él en febrero', BO, 66), ('y mándaselo a quien empieza contigo', ME, 42)], 1010),
]
ims = []
for i, (f, pos, lineas, y) in enumerate(S, 1):
    im = foto(f, pos); diario(im, lineas, y); pie(im, i if i > 1 else 0)
    im.convert('RGB').save(os.path.join(AQUI, f'slide-{i}.jpg'), quality=92); ims.append(im)
th = [s.convert('RGB').resize((270, 338)) for s in ims]; o = Image.new('RGB', (270 * len(th), 338))
for i, t in enumerate(th): o.paste(t, (i * 270, 0))
o.save(os.path.join(AQUI, 'tira.jpg'), quality=85)
