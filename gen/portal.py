# Portal do Multiverso: 8 quadros 64x64 (desenho 32x32), cinza pintavel (o jogo pinta com a cor do portal)
import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont
S = 32; c = S / 2
YY, XX = np.mgrid[0:S, 0:S] + 0.5
W, L, M, D, K = (255, 255, 255, 255), (220, 220, 220, 255), (160, 160, 160, 255), (95, 95, 95, 255), (30, 22, 40, 235)
def frame(f, n=8):
    a = np.zeros((S, S, 4), np.uint8)
    ph = f / n * 2 * math.pi
    rx, ry = 11, 13                      # oval em pe
    d = np.hypot((XX - c) / rx, (YY - c) / ry)
    ang = np.arctan2(YY - c, XX - c)
    # miolo escuro com espiral clara girando
    inside = d < 0.86
    a[inside] = K
    spiral = (np.sin(ang * 3 - d * 9 + ph * 2) > 0.55) & inside & (d > 0.12)
    a[spiral] = D
    a[(np.sin(ang * 3 - d * 9 + ph * 2) > 0.85) & inside & (d > 0.2)] = M
    a[d < 0.16] = L
    # borda grossa com brilho correndo em volta
    rim = (d >= 0.86) & (d < 1.08)
    a[rim] = M
    shine = rim & (np.cos(ang - ph) > 0.55)
    a[shine] = W
    a[rim & (np.cos(ang - ph + math.pi) > 0.7)] = L
    a[(d >= 1.08) & (d < 1.16)] = D
    # faiscas orbitando
    for k in range(5):
        t = ph + k * 2 * math.pi / 5
        r = 1.28 + 0.06 * math.sin(ph * 2 + k)
        x, y = c + math.cos(t) * rx * r, c + math.sin(t) * ry * r
        if 0 <= int(x) < S and 0 <= int(y) < S:
            a[int(y), int(x)] = W
            if k % 2 == 0 and int(x) + 1 < S: a[int(y), int(x) + 1] = L
    return Image.fromarray(a).resize((64, 64), Image.NEAREST)
fr = [frame(f) for f in range(8)]
sheet = Image.new('RGBA', (512, 64), (0, 0, 0, 0))
for i, im in enumerate(fr): sheet.paste(im, (i * 64, 0))
sheet.save('out/portal.png')
# previa: 5 portais coloridos girando em volta do slime
cols = [(255, 90, 80), (110, 220, 255), (140, 230, 90), (255, 225, 80), (170, 100, 255)]
def tint(im, rgb):
    a = np.array(im).astype(float); a[..., :3] *= np.array(rgb) / 255; return Image.fromarray(a.astype(np.uint8))
font = ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf', 16)
gif = []
for t in range(32):
    cv = Image.new('RGBA', (420, 320), (40, 90, 52, 255)); d = ImageDraw.Draw(cv)
    d.rectangle((195, 150, 225, 172), fill=(255, 106, 216))
    for k, col in enumerate(cols):
        ang = t * 0.12 + k * 2 * math.pi / 5
        x, y = 210 + math.cos(ang) * 110, 160 + math.sin(ang) * 80
        im = tint(fr[(t + k) % 8], col).resize((96, 96), Image.NEAREST)
        cv.alpha_composite(im, (int(x - 48), int(y - 48)))
    d.text((10, 8), 'Portais novos do Multiverso', font=font, fill=(255, 255, 255))
    gif.append(cv.convert('P', palette=Image.ADAPTIVE, colors=255))
gif[0].save('out/previa_portais.gif', save_all=True, append_images=gif[1:], duration=80, loop=0, disposal=2)
big = Image.new('RGBA', (1024, 140), (24, 20, 34, 255)); big.alpha_composite(sheet.resize((1024, 128), Image.NEAREST), (0, 6))
big.save('/tmp/claude-0/-home-claude/fae65299-542b-5b28-a6e5-7a88c984b19f/scratchpad/portal.png')
print('ok')
