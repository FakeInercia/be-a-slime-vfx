# Tiro do Slime Bolha: bolha transparente furta-cor (4 quadros balancando) + estouro (6 quadros)
import math, colorsys, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import sys; sys.path.insert(0, 'gen')
from vfx import up
L = 32; C = L / 2
YY, XX = np.mgrid[0:L, 0:L] + 0.5
def hue(h, s=0.55, v=1.0, a=255):
    r, g, b = colorsys.hsv_to_rgb(h % 1, s, v); return (int(r * 255), int(g * 255), int(b * 255), a)
def bubble(f, n=4, r=12.0):
    a = np.zeros((L, L, 4), np.uint8)
    ph = f / n * 2 * math.pi
    sx, sy = 1 + 0.06 * math.sin(ph), 1 - 0.06 * math.sin(ph)
    d = np.hypot((XX - C) / sx, (YY - C) / sy)
    ang = np.arctan2(YY - C, XX - C)
    inside = d < r - 1.5
    # miolo quase transparente, levemente colorido
    for y in range(L):
        for x in range(L):
            if inside[y, x]:
                a[y, x] = hue(0.5 + y / L * 0.35 + f * 0.03, 0.3, 1, 60)
            elif d[y, x] < r:
                a[y, x] = hue(ang[y, x] / 6.28 + f / n * 0.25, 0.55, 1, 235)  # borda furta-cor
            elif d[y, x] < r + 0.8:
                a[y, x] = hue(ang[y, x] / 6.28 + f / n * 0.25 + 0.5, 0.35, 1, 120)
    # reflexo branco em arco (em cima a esquerda) + pontinho
    for t in np.linspace(3.5, 4.6, 14):
        x, y = C + math.cos(t) * (r - 3.5) * sx, C + math.sin(t) * (r - 3.5) * sy
        a[int(y), int(x)] = (255, 255, 255, 240)
    a[int(C - r * 0.25), int(C - r * 0.25)] = (255, 255, 255, 230)
    a[int(C + r * 0.45), int(C + r * 0.35)] = (255, 255, 255, 160)
    return up(Image.fromarray(a))
def pop(f, r=12.0):
    a = np.zeros((L, L, 4), np.uint8)
    rnd = random.Random(4)
    if f == 0:  # bolha esticando
        d = np.hypot((XX - C) / 1.12, (YY - C) / 1.12)
        rim = (d < r) & (d >= r - 1.5)
        ang = np.arctan2(YY - C, XX - C)
        for y, x in zip(*np.where(rim)): a[y, x] = hue(ang[y, x] / 6.28, 0.5, 1, 255)
        return up(Image.fromarray(a))
    # anel quebrando em pedacinhos coloridos + gotinhas
    rr = r + f * 2.2
    for k in range(16):
        t = k / 16 * 6.28 + rnd.uniform(-0.1, 0.1)
        if f > 2 and k % 2: continue
        for j in range(max(1, 3 - f // 2)):
            tt = t + j * 0.07
            x, y = C + math.cos(tt) * rr, C + math.sin(tt) * rr
            if 0 <= x < L and 0 <= y < L: a[int(y), int(x)] = hue(k / 16, 0.5, 1, 255 - f * 30)
    for k in range(8):
        t = k / 8 * 6.28 + 0.2
        x, y = C + math.cos(t) * rr * 0.6, C + math.sin(t) * rr * 0.6 + f
        if f < 5 and 0 <= x < L and 0 <= y < L: a[int(y), int(x)] = (255, 255, 255, 220)
    return up(Image.fromarray(a))
fly = [bubble(f) for f in range(4)]; pp = [pop(f) for f in range(6)]
s = Image.new('RGBA', (64 * 10, 64), (0, 0, 0, 0))
for i, im in enumerate(fly + pp): s.paste(im, (i * 64, 0))
s.save('out/bolha_tiro.png')
# previa: 3 bolhas voando por um fundo de grama e estourando
font = ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf', 16)
frames = []
for t in range(28):
    c = Image.new('RGBA', (640, 260), (58, 120, 70, 255)); d = ImageDraw.Draw(c)
    for gx in range(0, 640, 16):
        for gy in range(0, 260, 16):
            if (gx * 7 + gy * 3) % 5 == 0: d.rectangle((gx, gy, gx + 3, gy + 3), fill=(78, 150, 86))
    d.rectangle((520, 80, 600, 180), fill=(120, 40, 60)); d.rectangle((528, 88, 592, 172), fill=(170, 60, 80))
    d.text((530, 185), 'inimigo', font=font, fill=(255, 255, 255))
    for b, (y0, delay) in enumerate([(60, 0), (130, 5), (95, 10)]):
        tt = t - delay
        if tt < 0: continue
        x = 40 + tt * 34
        if x < 470:
            im = fly[tt % 4].resize((96, 96), Image.NEAREST)
            c.alpha_composite(im, (int(x), y0 + int(math.sin(tt * 0.8) * 6) - 10))
        elif tt - 13 < 6:
            im = pp[max(0, min(5, tt - 13))].resize((128, 128), Image.NEAREST)
            c.alpha_composite(im, (450, y0 - 26))
    d.text((12, 10), 'Tiro novo do Slime Bolha (3x maior que no jogo)', font=font, fill=(255, 255, 255))
    frames.append(c.convert('P', palette=Image.ADAPTIVE, colors=255))
frames[0].save('out/previa_bolha.gif', save_all=True, append_images=frames[1:], duration=70, loop=0, disposal=2)
big = Image.new('RGBA', (64 * 10 * 3, 64 * 3 + 20), (40, 34, 56, 255))
big.alpha_composite(s.resize((64 * 10 * 3, 64 * 3), Image.NEAREST), (0, 10))
big.save('/tmp/claude-0/-home-claude/fae65299-542b-5b28-a6e5-7a88c984b19f/scratchpad/bolha.png')
print('ok')
