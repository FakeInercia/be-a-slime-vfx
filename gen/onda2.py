# Tsunami v2 (estilo das referencias: azul aco + ciano, espinhos de agua em camadas, sem contorno)
# linha 0: paredao de onda 6 quadros 96x64 | linha 1: quebra/espirro 6 quadros 64x64
import math, random
import numpy as np
from PIL import Image
def rgba(h, a=255): h = h.lstrip('#'); return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)
BACK, BASE, MID, LIGHT, FOAM = rgba('34508a'), rgba('4a72b0'), rgba('639ad6'), rgba('8ee3e3'), rgba('dcfbf5')
def spike(a, x, base_y, h, w, col):
    """espinho de agua: triangulo torto com a ponta curvada"""
    H, W = a.shape[:2]
    for i in range(int(h)):
        y = int(base_y - i)
        k = 1 - i / h
        half = max(0.5, w * k ** 0.8)
        lean = (i / h) ** 2 * w * 0.6
        for xx in range(int(x - half + lean), int(x + half + lean) + 1):
            if 0 <= xx < W and 0 <= y < H: a[y, xx] = col
def wave(f, n=6, W=48, H=32, seed=3):
    """onda enrolando (tipo A Grande Onda): parede que sobe pra direita e a crista enrola pra frente"""
    a = np.zeros((H, W, 4), np.uint8)
    ph = f / n * 2 * math.pi
    wob = math.sin(ph) * 0.8
    def height(x):  # altura do topo da parede (em pixels a partir de baixo)
        return 9 + 12 * (x / W) ** 1.6 + wob * (x / W)
    cx, cy, R = 37 + wob, H - height(37) - 3, 7.5
    for x in range(W):
        top = H - height(x)
        for y in range(int(top), H):
            d = y - top
            a[y, x] = LIGHT if d < 2 else (MID if d < 7 else (BASE if d < 14 else BACK))
    # tubo escuro embaixo da crista
    for y in range(H):
        for x in range(W):
            dd = math.hypot(x + 0.5 - cx, y + 0.5 - cy)
            if dd < R - 2.5 and y > cy - 1 and x > cx - 3: a[y, x] = BACK
    # crista enrolando (arco grosso por cima, descendo na frente)
    for i in range(60):
        ang = math.pi + (i / 59) * (math.pi * 1.25) + wob * 0.1   # de 180 ate ~405 graus
        for th in np.linspace(R - 3, R, 4):
            x, y = cx + math.cos(ang) * th, cy + math.sin(ang) * th
            if 0 <= int(x) < W and 0 <= int(y) < H:
                a[int(y), int(x)] = FOAM if th > R - 0.8 else (LIGHT if th > R - 2 else MID)
    # garras de espuma pingando da ponta da crista
    tipx, tipy = cx + math.cos(math.pi * 2.25) * R, cy + math.sin(math.pi * 2.25) * R
    for k in range(4):
        x = int(tipx - 1 + k * 1.3); ln = 2 + (k + f) % 3
        for j in range(ln):
            if 0 <= x < W and 0 <= int(tipy) + j < H: a[int(tipy) + j, x] = FOAM if j < ln - 1 else LIGHT
    # espuma subindo na crista
    for k in range(8):
        r2 = random.Random(30 + k)
        t = ((f / n) + r2.random()) % 1
        ang = math.pi * (1.1 + r2.random() * 0.8)
        x = cx + math.cos(ang) * (R + 1 + t * 6); y = cy + math.sin(ang) * (R + 1 + t * 6) - t * 3
        if 0 <= x < W and 0 <= y < H and t < 0.85: a[int(y), int(x)] = FOAM if k % 2 else LIGHT
    # listras de brilho correndo na parede
    for k in range(6):
        y = H - 3 - k * 2
        x0 = int((k * 11 + f * 5) % W)
        for i in range(3 + k % 3):
            xx = (x0 + i) % W
            if a[y, xx, 3] and a[y, xx][0] != FOAM[0]: a[y, xx] = MID if k < 3 else LIGHT
    # base pontilhada pra fundir no chao
    for y in range(H - 2, H):
        for x in range(W):
            if (x + y) % 2: a[y, x] = (0, 0, 0, 0)
    return Image.fromarray(a).resize((W * 2, H * 2), Image.NEAREST)
def crash(f, n=6, S=32):
    a = np.zeros((S, S, 4), np.uint8)
    rnd = random.Random(9)
    base = S - 6; c = S / 2
    g = [0.35, 0.8, 1.0, 0.85, 0.55, 0.25][f]
    # poça
    for x in range(S):
        for y in range(base - 1, base + 3):
            if abs(x - c) < 4 + 10 * min(1, f / 2) and (y < base + 2 or (x + y) % 2):
                a[y, x] = BASE if y > base else MID
    # coroa de espinhos (tras escuro, frente claro)
    for layer, col, hmul, wd in ((0, BACK, 1.0, 2.6), (1, MID, 0.75, 2.2), (2, LIGHT, 0.5, 1.8)):
        for k in range(6):
            x = c + (k - 2.5) * (3.2 + layer * 0.4) + rnd.uniform(-1, 1)
            h = (8 + rnd.uniform(0, 10)) * g * hmul * (1.15 - abs(k - 2.5) / 6)
            if h > 1: spike(a, x, base, h, wd * (0.6 + g * 0.4), col)
    # gotas
    for k in range(12):
        r2 = random.Random(50 + k)
        ang = r2.uniform(-2.6, -0.5); sp = r2.uniform(8, 15)
        t = f / (n - 1)
        x = c + math.cos(ang) * sp * t * 1.2; y = base - 4 + math.sin(ang) * sp * t + 14 * t * t
        if 0 <= x < S and 0 <= y < S and f > 0:
            a[int(y), int(x)] = FOAM if k % 2 else LIGHT
    return Image.fromarray(a).resize((S * 2, S * 2), Image.NEAREST)
sheet = Image.new('RGBA', (576, 128), (0, 0, 0, 0))
for f in range(6):
    sheet.paste(wave(f), (f * 96, 0)); sheet.paste(crash(f), (f * 64, 64))
sheet.save('out/tsunami2.png')
# previa: paredao de 6 pedacos sobrepostos andando + quebra
from PIL import ImageDraw, ImageFont
font = ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf', 16)
frames = []
for t in range(30):
    cv = Image.new('RGBA', (720, 300), (58, 120, 70, 255)); d = ImageDraw.Draw(cv)
    for gx in range(0, 720, 16):
        for gy in range(0, 300, 16):
            if (gx * 7 + gy * 3) % 5 == 0: d.rectangle((gx, gy, gx + 3, gy + 3), fill=(78, 150, 86))
    if t < 22:
        y = 230 - t * 7
        d.rectangle((40, y + 40, 680, 300), fill=(74, 114, 176, 255))  # agua atras
        for gx in range(40, 680, 24):
            d.rectangle((gx + (t * 5) % 24, y + 70, gx + (t * 5) % 24 + 6, y + 72), fill=(99, 154, 214))
        for k in range(6):
            fr = sheet.crop((((t + k * 2) % 6) * 96, 0, ((t + k * 2) % 6) * 96 + 96, 64)).resize((144, 96), Image.NEAREST)
            cv.alpha_composite(fr, (20 + k * 108, int(y - 50 + math.sin(t * 0.7 + k) * 3)))
    else:
        f = t - 22
        for k in range(6):
            if f < 6:
                fr = sheet.crop((f * 64, 64, f * 64 + 64, 128)).resize((150, 150), Image.NEAREST)
                cv.alpha_composite(fr, (20 + k * 112, 40))
    d.text((12, 8), 'Tsunami nova (prévia)', font=font, fill=(255, 255, 255))
    frames.append(cv.convert('P', palette=Image.ADAPTIVE, colors=255))
frames[0].save('out/previa_tsunami.gif', save_all=True, append_images=frames[1:], duration=80, loop=0, disposal=2)
big = Image.new('RGBA', (576 * 2, 256 + 10), (24, 20, 34, 255)); big.alpha_composite(sheet.resize((1152, 256), Image.NEAREST), (0, 5))
big.save('/tmp/claude-0/-home-claude/fae65299-542b-5b28-a6e5-7a88c984b19f/scratchpad/ts2.png')
print('ok')
