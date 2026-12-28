"""Carrusel «Navidad sin culpa» en formato burbujas de mensaje (elegido por Paula el 28/12):
pregunta en gris (lo que piensa quien lo lee) y respuesta de Paula en rosa, sobre sus fotos a sangre.
Uso, desde la raíz del repo: python3 instagram/posts/2026-12-22-carrusel-navidad-sin-culpa/render.py"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance
AQUI = os.path.dirname(os.path.abspath(__file__)); BANCO = os.path.join(AQUI, '..', '..', 'fotos-paula')
FI = '/usr/share/fonts/opentype/inter/'; W, H = 1080, 1350
OFF = (250, 247, 246); NAVY = (31, 59, 92); PINK = (243, 198, 211); GRIS = (236, 236, 239); TXT = (30, 30, 34)
def F(n, s): return ImageFont.truetype(FI + n, s)
FM = F('Inter-Medium.otf', 46); FS = F('Inter-SemiBold.otf', 46)
def foto(nombre, pos=0.5):
    im = ImageOps.exif_transpose(Image.open(os.path.join(BANCO, nombre))).convert('RGB')
    s = max(W / im.width, H / im.height); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    y = int((im.height - H) * pos); x = (im.width - W) // 2
    return ImageEnhance.Color(im.crop((x, y, x + W, y + H))).enhance(1.05).convert('RGBA')
def caja(im, box, r, fill):
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((box[0], box[1] + 10, box[2], box[3] + 10), r, fill=(0, 0, 0, 75))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle(box, r, fill=fill + (255,))
    im.alpha_composite(lay)
def burbuja(im, lineas, y, paula):
    f = FS if paula else FM; d = ImageDraw.Draw(im)
    w = max(d.textlength(t, font=f) for t in lineas) + 84; h = len(lineas) * 60 + 52
    assert w <= W - 140, lineas
    x0 = W - 70 - w if paula else 70
    caja(im, (x0, y, x0 + w, y + h), 44, PINK if paula else GRIS)
    d = ImageDraw.Draw(im)
    for i, t in enumerate(lineas): d.text((x0 + 42, y + 24 + i * 60), t, font=f, fill=NAVY if paula else TXT)
    return y + h + 26
N = 7
def pie(im, n):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); f = F('InterDisplay-SemiBold.otf', 28)
    d.text((60, H - 66), '@paulacabrera.training', font=f, fill=OFF)
    if n: d.text((W - 60 - d.textlength(f'{n}/{N}', font=f), H - 66), f'{n}/{N}', font=f, fill=OFF)
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).bitmap((0, 0), lay.getchannel('A'), fill=(0, 0, 0, 220))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5))); im.alpha_composite(lay)
# (foto, posición, y de la primera burbuja, [(lineas, es_paula), ...])
S = [
 ('2026-12-playa-brazo-arriba.jpg', 0.5, 150, [(['paula, ¿cómo llevo', 'las fiestas?'], False),
                                              (['Te dejo lo que me gustaría', 'que supieras. Desliza →'], True)]),
 ('2026-12-acantilado-riendo.jpg', 0.5, 860, [(['¿y si me paso en la', 'cena de Navidad?'], False),
                                             (['Una cena no deshace', 'meses de trabajo.'], True)]),
 ('2026-12-playa-cueva.jpg', 0.5, 160, [(['llevo una semana', 'sin entrenar…'], False),
                                       (['Descansar también', 'es parte del plan.'], True)]),
 ('2026-12-rocas-sentada.jpg', 0.5, 860, [(['mañana entreno el doble', 'para compensar'], False),
                                         (['No tienes que', 'ganarte la comida.'], True)]),
 ('2026-12-hyrox/3710947d.jpg', 0.4, 130, [(['el 2 de enero, a darlo', 'todo para recuperar'], False),
                                          (['Enero no es', 'para castigarte.'], True)]),
 ('2026-12-atardecer-de-espaldas.jpg', 0.4, 860, [(['¿entonces qué hago?'], False),
                                                 (['Disfruta.', 'Seguimos cuando vuelvas.'], True)]),
 ('2026-12-hyrox/d1aaa5ff.jpg', 0.6, 150, [(['Guárdalo para estas fiestas', 'y mándaselo a quien', 'lo necesite.'], True),
                                          (['guardado'], False)]),
]
ims = []
for i, (f, pos, y, bs) in enumerate(S, 1):
    im = foto(f, pos)
    for lineas, paula in bs: y = burbuja(im, lineas, y, paula)
    pie(im, i if i > 1 else 0)
    im.convert('RGB').save(os.path.join(AQUI, f'slide-{i}.jpg'), quality=92); ims.append(im)
th = [s.convert('RGB').resize((360, 450)) for s in ims]; o = Image.new('RGB', (360 * 4, 900))
for i, t in enumerate(th): o.paste(t, ((i % 4) * 360, (i // 4) * 450))
o.save(os.path.join(AQUI, 'tira.jpg'), quality=85)
