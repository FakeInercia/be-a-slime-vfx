# Tsunami: paredao de onda (4 quadros, emenda dos lados) + chao de agua que repete
import math, random
import numpy as np
from PIL import Image
import sys; sys.path.insert(0, 'gen')
from vfx import rgba, up
W, H = 32, 32
FOAM, LIGHT, MID, DEEP, DARK = rgba('ffffff'), rgba('9fe0ff'), rgba('3c9cf0'), rgba('1f5fc8'), rgba('123a7a')
def wave_frames(n=4):
    out = []
    for f in range(n):
        a = np.zeros((H, W, 4), np.uint8)
        ph = f / n * 2 * math.pi
        for x in range(W):
            # topo ondulado (periodico em W pra emendar segmentos)
            top = 9 + 2.2 * math.sin(x / W * 2 * math.pi * 2 + ph) + 1.2 * math.sin(x / W * 2 * math.pi * 3 - ph * 2)
            top = int(round(top))
            for y in range(top, H):
                d = y - top
                col = FOAM if d < 2 else (LIGHT if d < 5 else (MID if d < 13 else (DEEP if d < 22 else DARK)))
                a[y, x] = col
            # listras de brilho horizontais andando
        for k in range(5):
            y = 14 + k * 3
            x0 = int((k * 9 + f * 3) % W)
            for i in range(5 + k % 3):
                xx = (x0 + i) % W
                if a[y, xx, 3]: a[y, xx] = LIGHT if k < 3 else MID
        # espuma por cima + borrifos
        rnd = random.Random(7 + f)
        for _ in range(9):
            x = rnd.randrange(W)
            top = 9 + 2.2 * math.sin(x / W * 4 * math.pi + ph) + 1.2 * math.sin(x / W * 6 * math.pi - ph * 2)
            y = int(top) - rnd.randint(2, 6)
            if 0 <= y < H: a[y, x] = FOAM
            if 0 <= y + 1 < H and rnd.random() < 0.5: a[y + 1, x] = LIGHT
        # base some (transparente) pra fundir no chao
        for y in range(H - 3, H):
            for x in range(W):
                if (x + y) % 2 == 0: a[y, x] = DEEP
        out.append(up(Image.fromarray(a)))
    s = Image.new('RGBA', (64 * n, 64), (0, 0, 0, 0))
    for i, fr in enumerate(out): s.paste(fr, (i * 64, 0))
    return s
def water_tile():
    a = np.zeros((32, 32, 4), np.uint8)
    a[:, :] = MID
    for y in range(32):
        for x in range(32):
            v = math.sin(x / 32 * 4 * math.pi + y / 32 * 2 * math.pi) + math.sin(y / 32 * 6 * math.pi)
            if v > 1.3: a[y, x] = LIGHT
            elif v < -1.2: a[y, x] = DEEP
    rnd = random.Random(3)
    for _ in range(10):
        x, y = rnd.randrange(32), rnd.randrange(32)
        a[y, x] = FOAM; a[y, (x + 1) % 32] = FOAM
    return up(Image.fromarray(a))
wave_frames().save('out/onda.png'); water_tile().save('out/aguachao.png')
c = Image.new('RGBA', (256 * 2, 64 * 2 + 140), (24, 20, 34, 255))
o = Image.open('out/onda.png').resize((512, 128), Image.NEAREST); c.alpha_composite(o, (0, 0))
t = Image.open('out/aguachao.png')
for i in range(4): c.alpha_composite(t, (i * 64, 140)); c.alpha_composite(t, (i * 64 + 256, 140))
c.save('/tmp/claude-0/-home-claude/fae65299-542b-5b28-a6e5-7a88c984b19f/scratchpad/onda.png')
print('ok')
