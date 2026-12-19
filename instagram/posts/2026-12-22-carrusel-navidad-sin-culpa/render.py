"""Carrusel «Navidad sin culpa»: fotos de Paula a sangre y letra tipo diario (blanco con sombra suave).
Uso, desde la raíz del repo: python3 instagram/posts/2026-12-22-carrusel-navidad-sin-culpa/render.py"""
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
 ('2026-12-playa-brazo-arriba.jpg', 0.5, [('Esta Navidad', BO, 92), ('voy a…', BO, 92), ('(sin culpa)', ME, 48)], 150),
 ('2026-12-acantilado-riendo.jpg', 0.5, [('Repetir postre', BO, 72), ('si me apetece.', ME, 50)], 1040),
 ('2026-12-playa-cueva.jpg', 0.5, [('Entrenar si me apetece,', BO, 68), ('y si no, tampoco pasa nada.', ME, 46)], 1040),
 ('2026-12-rocas-sentada.jpg', 0.5, [('Moverme porque me sienta bien,', BO, 58), ('no para quemar nada.', ME, 46)], 1040),
 ('2026-12-acantilado-mirando-al-lado.jpg', 0.5, [('Apuntarme a todos los planes.', BO, 62), ('Los de sofá, también.', ME, 50)], 1040),
 ('2026-12-atardecer-de-espaldas.jpg', 0.4, [('Disfrutar de la mesa', BO, 72), ('y de mi gente.', ME, 50)], 1040),
 ('2026-12-playa-atardecer-selfie.jpg', 0.5, [('Y en enero, seguimos.', BO, 72), ('Guárdalo para estas fiestas', ME, 46)], 1040),
]
ims = []
for i, (f, pos, lineas, y) in enumerate(S, 1):
    im = foto(f, pos); diario(im, lineas, y); pie(im, i if i > 1 else 0)
    im.convert('RGB').save(os.path.join(AQUI, f'slide-{i}.jpg'), quality=92); ims.append(im)
th = [s.convert('RGB').resize((270, 338)) for s in ims]; o = Image.new('RGB', (270 * len(th), 338))
for i, t in enumerate(th): o.paste(t, (i * 270, 0))
o.save(os.path.join(AQUI, 'tira.jpg'), quality=85)
