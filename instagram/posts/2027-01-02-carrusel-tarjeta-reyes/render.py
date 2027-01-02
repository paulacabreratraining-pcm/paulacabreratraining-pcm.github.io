"""Carrusel «Tarjeta regalo para Reyes» en formato nota del móvil sobre fotos de Paula a sangre.
Uso, desde la raíz del repo: python3 instagram/posts/2027-01-02-carrusel-tarjeta-reyes/render.py
Las fotos se cambian en S (ruta dentro de instagram/fotos-paula/)."""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance
AQUI = os.path.dirname(os.path.abspath(__file__)); BANCO = os.path.join(AQUI, '..', '..', 'fotos-paula')
FI = '/usr/share/fonts/opentype/inter/'; W, H = 1080, 1350
OFF = (250, 247, 246); NOTA = (255, 253, 247); TXT = (34, 34, 38); GRIS = (150, 150, 155); AMAR = (222, 168, 40); NAVY = (31, 59, 92); PINK = (243, 198, 211)
def F(n, s): return ImageFont.truetype(FI + n, s)
def foto(nombre, pos=0.5):
    im = ImageOps.exif_transpose(Image.open(os.path.join(BANCO, nombre))).convert('RGB')
    s = max(W / im.width, H / im.height); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    y = int((im.height - H) * pos); x = (im.width - W) // 2
    return ImageEnhance.Color(im.crop((x, y, x + W, y + H))).enhance(1.05).convert('RGBA')
def nota(im, y0, titulo, filas):
    """filas: ('t', texto) texto normal · ('o', texto) casilla vacía · ('x', texto) casilla marcada · ('n', n, texto) paso numerado"""
    x0, x1 = 90, W - 90; LH = 66
    alto = 60 + 34 + 30 + 62 + 20 + sum(LH for _ in filas) + 40
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((x0, y0 + 12, x1, y0 + alto + 12), 38, fill=(0, 0, 0, 85))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
    d = ImageDraw.Draw(im); d.rounded_rectangle((x0, y0, x1, y0 + alto), 38, fill=NOTA + (255,))
    y = y0 + 40
    d.text((x0 + 52, y), '‹ Notas', font=F('Inter-Medium.otf', 32), fill=AMAR); y += 34 + 30
    d.text((x0 + 52, y), titulo, font=F('Inter-Bold.otf', 50), fill=TXT); y += 62 + 20
    fm = F('Inter-Regular.otf', 44)
    for fila in filas:
        k = fila[0]; tx = x0 + 52
        if k in 'ox':
            cx, cy, r = x0 + 72, y + 26, 20
            if k == 'x':
                d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=AMAR)
                d.line([(cx - 9, cy), (cx - 2, cy + 8), (cx + 10, cy - 8)], fill=(255, 255, 255), width=5, joint='curve')
            else:
                d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=GRIS, width=3)
            tx = x0 + 112; t = fila[1]
            f = F('Inter-SemiBold.otf', 44) if k == 'x' else fm
            col = TXT
            d.text((tx, y), t, font=f, fill=col)
            if k == 'o':  # tachado suave, como al completarlo en Notas
                w = d.textlength(t, font=f); d.line([(tx, y + 28), (tx + w, y + 28)], fill=GRIS, width=3)
                d.text((tx, y), t, font=f, fill=GRIS)
        elif k == 'n':
            d.text((tx, y), f'{fila[1]}.', font=F('Inter-SemiBold.otf', 44), fill=AMAR)
            d.text((tx + 50, y), fila[2], font=fm, fill=TXT)
        else:
            d.text((tx, y), fila[1], font=fm, fill=TXT)
        assert d.textlength(fila[-1], font=fm) < x1 - tx - 40, fila
        y += LH
    return y0 + alto
N = 5
def pie(im, n):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); f = F('InterDisplay-SemiBold.otf', 28)
    d.text((60, H - 66), '@paulacabrera.training', font=f, fill=OFF)
    if n: d.text((W - 60 - d.textlength(f'{n}/{N}', font=f), H - 66), f'{n}/{N}', font=f, fill=OFF)
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).bitmap((0, 0), lay.getchannel('A'), fill=(0, 0, 0, 220))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5))); im.alpha_composite(lay)
# (foto, posición, y de la nota, título, filas)
S = [
 ('2027-01-tarjeta-en-la-mano.jpg', 0.5, 760, 'Regalos de Reyes', [('o', 'Otra colonia'), ('o', 'Más calcetines'), ('o', 'Una taza con frase'), ('x', 'Algo que no acabe en un cajón')]),
 ('2026-12-gasolinera-gafas.jpg', 0.5, 90, 'Regalar entrenamiento', [('t', 'Un plan online hecho a su medida'), ('t', 'o sesiones conmigo en persona.')]),
 ('2026-12-acantilado-de-espaldas.jpg', 0.5, 80, 'Cómo funciona', [('n', 1, 'Me escribes REGALO'), ('n', 2, 'Te preparo la tarjeta'), ('t', '      con su nombre y el tuyo'), ('n', 3, 'Se la mandas o la imprimes')]),
 ('2026-12-playa-atardecer-selfie.jpg', 0.5, 760, 'Y después', [('t', 'Lo primero será su valoración.'), ('t', 'Tiene 6 meses para empezar.')]),
 ('2026-12-rocas-silueta.jpg', 0.5, 760, 'Para no olvidarlo', [('t', 'Mándaselo a quien siempre'), ('t', 'se queda sin ideas para Reyes.')]),
]
ims = []
for i, (f, pos, y, t, filas) in enumerate(S, 1):
    im = foto(f, pos); nota(im, y, t, filas); pie(im, i if i > 1 else 0)
    im.convert('RGB').save(os.path.join(AQUI, f'slide-{i}.jpg'), quality=92); ims.append(im)
th = [s.convert('RGB').resize((360, 450)) for s in ims]; o = Image.new('RGB', (360 * len(th), 450))
for i, t in enumerate(th): o.paste(t, (i * 360, 0))
o.save(os.path.join(AQUI, 'tira.jpg'), quality=85)
