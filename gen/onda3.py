# Tsunami v3: A Grande Onda em pixel art (estilo das referencias: azul marinho, crista branca com garras de espuma)
import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont
def rgba(h, a=255): h = h.lstrip('#'); return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)
OUT, NAVY, BLUE, MID, LIGHT, FOAM = rgba('0e1844'), rgba('1d3484'), rgba('2f5cc0'), rgba('4f8be0'), rgba('a6d2f6'), rgba('f6fbff')
W, H = 64, 48
YY, XX = np.mgrid[0:H, 0:W] + 0.5
def erode(m):
    e = m.copy()
    e[1:, :] &= m[:-1, :]; e[:-1, :] &= m[1:, :]; e[:, 1:] &= m[:, :-1]; e[:, :-1] &= m[:, 1:]
    return e
def frame(f, n=4):
    ph = f / n * 2 * math.pi
    w = math.sin(ph)
    # silhueta: costas subindo da esquerda, crista enrolando, ponta (labio) caindo pra frente,
    # curva de dentro voltando ate a base da frente
    outer = [(0, 48), (0, 33), (8, 30), (18, 26), (25, 21), (32, 15), (37, 9), (43, 5), (49, 3.5 + w * 0.4), (55, 5),
             (59.5, 9), (61.5 + w * 0.5, 14), (61 + w * 0.6, 19), (58.5 + w * 0.6, 23.5)]
    inner = [(56.5, 21), (55.5, 17), (52.5, 14), (48.5, 13.5), (45, 15.5), (42.5, 19.5), (42, 24.5), (43.5, 30),
             (47, 35), (52, 39), (58, 42), (64, 44), (64, 48)]
    img = Image.new('L', (W, H), 0)
    ImageDraw.Draw(img).polygon(outer + [(56.5 + w * 0.5, 25.5), (56, 31), (59, 37), (64, 41), (64, 48)], fill=255)
    hol = Image.new('L', (W, H), 0); ImageDraw.Draw(hol).polygon(inner, fill=255)
    hollow = np.array(hol) > 0
    mask = np.array(img) > 0
    tube_img = Image.new('L', (W, H), 0)
    ImageDraw.Draw(tube_img).polygon(inner[:9] + [(55, 34), (58.5 + w * 0.6, 23.5)], fill=255)
    tube = (np.array(tube_img) > 0)
    depth = np.zeros((H, W), int); m = mask.copy(); k = 0
    while m.any():
        depth[m] = k; m = erode(m); k += 1
    up = np.zeros((H, W), bool)  # pixel com ceu logo acima (lado de cima da onda)
    up[3:, :] = ~mask[:-3, :] | ~mask[1:-2, :] | ~mask[2:-1, :]
    up[:3, :] = True
    a = np.zeros((H, W, 4), np.uint8)
    for y in range(H):
        for x in range(W):
            if not mask[y, x]: continue
            dp = depth[y, x]
            if dp == 0: col = OUT
            elif up[y, x] and y < 30: col = FOAM if depth[y, x] < 4 else LIGHT            # crista branca
            elif dp <= 2: col = LIGHT
            elif dp <= 4: col = MID
            elif dp <= 7: col = BLUE
            else: col = NAVY
            a[y, x] = col
    a[tube] = NAVY
    rim = tube & ~erode(tube)
    a[rim] = OUT
    a[rim & (YY < 20)] = LIGHT   # beirada de baixo do labio iluminada
    # parte de dentro (embaixo do tubo ate o chao): agua escura no fundo clareando ate a espuma da base
    front = mask & hollow & ~tube
    for y in range(H):
        for x in range(W):
            if front[y, x]:
                a[y, x] = NAVY if y < 31 else (BLUE if y < 37 else (MID if y < 42 else (LIGHT if (x + y) % 3 else FOAM)))
    for k in range(3):
        for x in range(44, 64):
            y = 34 + k * 3 + int((x - 44) * 0.2)
            if 0 <= y < H and front[y, x] and (x + k + f) % 5 > 1: a[y, x] = MID if k == 0 else LIGHT
    # listras de espuma seguindo a curva (estilo Hokusai)
    for r, a0, a1, col in ((15.5, 160, 300, FOAM), (12.5, 175, 320, LIGHT), (9.5, 190, 330, LIGHT)):
        cx, cy = 50, 21
        for t in np.linspace(a0, a1, 70):
            x, y = cx + math.cos(math.radians(t)) * r * 1.1, cy + math.sin(math.radians(t)) * r
            xi, yi = int(x), int(y)
            if 0 <= xi < W and 0 <= yi < H and mask[yi, xi] and depth[yi, xi] > 4 and (int(t / 7) + f) % 4:
                a[yi, xi] = col
    for k in range(4):  # listras na rampa de tras
        for i in range(9):
            x = 6 + k * 7 + i
            y = int(46 - k * 2 - (x - 6) * 0.9 + 3)
            if 0 <= y < H and 0 <= x < W and mask[y, x] and depth[y, x] > 2 and (i + f) % 5: a[y, x] = LIGHT if k % 2 else MID
    # garras de espuma: dedinhos brancos saindo da frente do labio e caindo
    for c in range(6):
        t = math.radians(-60 + c * 22)
        bx, by = 50 + math.cos(t) * 12.5, 15 + math.sin(t) * 9
        ln = 2 + (c + f) % 3
        for j in range(ln):
            x, y = int(bx + 1 + j * 0.6), int(by + j * 0.9)
            if 0 <= x < W and 0 <= y < H and not mask[y, x]:
                a[y, x] = FOAM
                if x + 1 < W and not mask[y, x + 1]: a[y, x + 1] = OUT
    # borrifos saindo da crista
    for k in range(16):
        r2 = random.Random(20 + k)
        t = ((f / n) + r2.random()) % 1
        sx, sy = 40 + r2.random() * 22, 4 + r2.random() * 10
        x, y = sx + t * 5, sy - t * 4 - 2
        if 0 <= x < W - 1 and 0 <= y < H - 1 and t < 0.8 and not mask[int(y), int(x)]:
            a[int(y), int(x)] = FOAM
            if k % 3 == 0: a[int(y), int(x) + 1] = LIGHT
    for y in range(H - 2, H):
        for x in range(W):
            if (x + y) % 2: a[y, x] = (0, 0, 0, 0)
    return Image.fromarray(a).resize((W * 2, H * 2), Image.NEAREST)
frames = [frame(f) for f in range(4)]
sheet = Image.new('RGBA', (128 * 4, 96), (0, 0, 0, 0))
for i, fr in enumerate(frames): sheet.paste(fr, (i * 128, 0))
sheet.save('out/tsunami3.png')
big = Image.new('RGBA', (1024, 200), (40, 34, 56, 255)); big.alpha_composite(sheet.resize((1024, 192), Image.NEAREST), (0, 4))
big.save('/tmp/claude-0/-home-claude/fae65299-542b-5b28-a6e5-7a88c984b19f/scratchpad/ts3.png')
# previa: 3 ondas grandes lado a lado avancando
font = ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf', 16)
gif = []
for t in range(24):
    cv = Image.new('RGBA', (760, 330), (58, 120, 70, 255)); d = ImageDraw.Draw(cv)
    for gx in range(0, 760, 16):
        for gy in range(0, 330, 16):
            if (gx * 7 + gy * 3) % 5 == 0: d.rectangle((gx, gy, gx + 3, gy + 3), fill=(78, 150, 86))
    x0 = -60 + t * 14
    d.rectangle((0, 250, max(1, x0 + 20), 330), fill=(47, 92, 192))
    for k in range(3):
        fr = frames[(t + k) % 4].resize((256, 192), Image.NEAREST)
        cv.alpha_composite(fr, (x0 - 200 + k * 10, 70 + k * 60 - 60))
    d.text((12, 8), 'Tsunami nova (prévia)', font=font, fill=(255, 255, 255))
    gif.append(cv.convert('P', palette=Image.ADAPTIVE, colors=255))
gif[0].save('out/previa_tsunami3.gif', save_all=True, append_images=gif[1:], duration=90, loop=0, disposal=2)
print('ok')
