"""Monta un reel 1080x1920 a partir de fotos de Paula (zoom suave + fundidos) con letra tipo diario.

Uso: python3 instagram/reel_fotos.py instagram/posts/<carpeta>
Lee <carpeta>/reel.json:
  {"fijo": [[texto, tamaño], ...], "fijo_y": 300,          # texto fijo todo el vídeo (opcional)
   "fotos": [{"f": "fotos-paula/x.jpg", "pos": 0.5, "dur": 2.2,
              "texto": [[texto, tamaño], ...], "y": 1450}]}  # texto de esa foto (opcional)
Saca reel.mp4 (sin música: la pone Paula al subirlo), portada.jpg y tira.jpg para revisar.
"""
import json, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance

W, H = 1080, 1920
OFF = (250, 247, 246)
FB = '/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf'
X = 0.35  # fundido
GRADE = "eq=contrast=1.03:saturation=1.06,colorbalance=rs=0.03:bs=-0.03"
RAIZ = os.path.dirname(os.path.abspath(__file__))


def capa_texto(lineas, y0):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    y = y0
    for t, sz in lineas:
        f = ImageFont.truetype(FB, sz)
        tw = d.textlength(t, font=f)
        assert tw <= W - 100, f'Texto demasiado ancho: {t!r} ({tw:.0f}px)'
        d.text(((W - tw) / 2, y), t, font=f, fill=OFF)
        y += int(sz * 1.27)
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).bitmap((0, 0), lay.getchannel('A'), fill=(0, 0, 0, 215))
    o = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    o.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
    o.alpha_composite(sh.filter(ImageFilter.GaussianBlur(3)))
    o.alpha_composite(lay)
    return o


def base(ruta, pos):
    im = ImageOps.exif_transpose(Image.open(ruta)).convert('RGB')
    s = max(2 * W / im.width, 2 * H / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = (im.width - 2 * W) // 2; y = int((im.height - 2 * H) * pos)
    return ImageEnhance.Color(im.crop((x, y, x + 2 * W, y + 2 * H))).enhance(1.04)


def main(carpeta):
    cfg = json.load(open(os.path.join(carpeta, 'reel.json')))
    tmp = tempfile.mkdtemp()
    segs = []; vistas = []
    fijo = capa_texto(cfg['fijo'], cfg.get('fijo_y', 300)) if cfg.get('fijo') else None
    for i, p in enumerate(cfg['fotos']):
        b = base(os.path.join(RAIZ, p['f']), p.get('pos', 0.5)); bp = f'{tmp}/b{i}.jpg'; b.save(bp, quality=95)
        txt = capa_texto(p['texto'], p.get('y', 1450)) if p.get('texto') else Image.new('RGBA', (W, H))
        tp = f'{tmp}/t{i}.png'; txt.save(tp)
        d = p.get('dur', 2.4); n = int(d * 30); o = f'{tmp}/s{i}.mp4'
        z = p.get('zoom', 0.06)
        vf = (f"[0:v]zoompan=z='1+{z}*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={W}x{H}:fps=30,"
              f"{GRADE},setsar=1[v];[v][1:v]overlay=0:0,format=yuv420p")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-i', bp, '-i', tp, '-filter_complex', vf,
                        '-frames:v', str(n), '-c:v', 'libx264', '-crf', '15', '-preset', 'medium', o], check=True)
        segs.append((o, d))
        v = b.resize((W, H), Image.LANCZOS).convert('RGBA'); v.alpha_composite(txt)
        if fijo: v.alpha_composite(fijo)
        vistas.append(v.convert('RGB'))
    inp = []
    for s, _ in segs: inp += ['-i', s]
    fc = [f'[{i}:v]settb=AVTB,setpts=PTS-STARTPTS[v{i}]' for i in range(len(segs))]
    last = '[v0]'; t = segs[0][1]
    for i in range(1, len(segs)):
        fc.append(f'{last}[v{i}]xfade=transition=fade:duration={X}:offset={t - X:.3f}[x{i}]'); t += segs[i][1] - X; last = f'[x{i}]'
    n = len(segs)
    if fijo:
        fp = f'{tmp}/fijo.png'; fijo.save(fp); inp += ['-i', fp]
        fc.append(f'{last}[{n}:v]overlay=0:0[v]'); n += 1
    else:
        fc.append(f'{last}null[v]')
    inp += ['-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo']
    out = os.path.join(carpeta, 'reel.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', ';'.join(fc), '-map', '[v]', '-map', f'{n}:a',
                    '-t', f'{t:.2f}', '-c:v', 'libx264', '-profile:v', 'high', '-crf', '18', '-preset', 'slow',
                    '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-movflags', '+faststart', out], check=True)
    vistas[0].save(os.path.join(carpeta, 'portada.jpg'), quality=92)
    th = [v.resize((270, 480)) for v in vistas]
    tira = Image.new('RGB', (270 * len(th), 480))
    for i, v in enumerate(th): tira.paste(v, (270 * i, 0))
    tira.save(os.path.join(carpeta, 'tira.jpg'), quality=88)
    print(f'{out}: {t:.1f} s, {len(segs)} fotos')


if __name__ == '__main__':
    main(sys.argv[1])
