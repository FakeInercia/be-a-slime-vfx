# Arcanjo (Juizo Final) + Aurora (Veu da Aurora): sprites no estilo das referencias
import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont
def rgba(h, a=255): h = h.lstrip('#'); return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)
WH, CR, GO, AM, DG = rgba('ffffff'), rgba('fff6d0'), rgba('ffd659'), rgba('f0a21e'), rgba('8a5a10')
def up2(a): im = Image.fromarray(a); return im.resize((im.width * 2, im.height * 2), Image.NEAREST)
def put(a, x, y, c):
    x, y = int(x), int(y)
    if 0 <= y < a.shape[0] and 0 <= x < a.shape[1]: a[y, x] = c
def line(a, x0, y0, x1, y1, c):
    n = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
    for i in range(n + 1): put(a, round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n), c)
def star4(a, x, y, s, c=WH):
    line(a, x - s, y, x + s, y, c); line(a, x, y - s, x, y + s, c)

# 1) PILAR DE LUZ caindo do ceu (6 quadros, 24x96 -> 48x192)
def pillar(n=6):
    out = []
    for f in range(n):
        W, H = 24, 96; a = np.zeros((H, W, 4), np.uint8); c = W // 2
        w = [1, 6.5, 7.5, 5.5, 3.5, 1.5][f]
        for y in range(H):
            k = y / H
            ww = w * (0.55 + 0.45 * k)  # mais largo embaixo
            for x in range(W):
                d = abs(x + 0.5 - c)
                if d < ww * 0.3: a[y, x] = WH
                elif d < ww * 0.55: a[y, x] = CR
                elif d < ww * 0.8: a[y, x] = GO
                elif d < ww * 1.25: a[y, x] = (255, 214, 89, 110) if (x + y) % 2 else (0, 0, 0, 0)  # brilho em volta
        if 1 <= f <= 4:  # estouro no pe + estrelinhas subindo
            r = [0, 5, 8, 9, 7][f]
            for xx in range(W):
                for yy in range(H - 8, H):
                    dd = math.hypot((xx - c) / 1.0, (yy - (H - 3)) * 1.6)
                    if dd < r * 0.5: a[yy, xx] = WH
                    elif dd < r * 0.8: a[yy, xx] = CR
                    elif dd < r: a[yy, xx] = GO
            rnd = random.Random(f)
            for _ in range(5):
                star4(a, rnd.randint(3, W - 4), H - 10 - rnd.randint(0, 30) - f * 4, 1 + (f % 2), WH)
        out.append(up2(a))
    s = Image.new('RGBA', (48 * n, 192), (0, 0, 0, 0))
    for i, im in enumerate(out): s.paste(im, (i * 48, 0))
    return s

# 2) SOL SAGRADO: estrela de muitos raios finos (6 quadros 48x48 -> 96x96)
def sunburst(n=6):
    out = []
    for f in range(n):
        S = 48; a = np.zeros((S, S, 4), np.uint8); c = S / 2
        g = [0.3, 1, 0.9, 0.75, 0.55, 0.3][f]
        rot = f * 0.06
        for k in range(16):
            ang = k / 16 * 2 * math.pi + rot
            ln = (20 if k % 2 == 0 else 12) * g + (4 if k % 4 == 0 else 0) * g
            line(a, c + math.cos(ang) * 4, c + math.sin(ang) * 4, c + math.cos(ang) * ln, c + math.sin(ang) * ln, WH if k % 2 == 0 else GO)
        yy, xx = np.mgrid[0:S, 0:S] + 0.5
        d = np.hypot(xx - c, yy - c)
        core = 6 * g + 1
        a[(d < core + 2) & (d >= core + 1)] = GO
        a[d < core] = CR; a[d < core * 0.6] = WH
        # anel fino
        a[(d < core + 5) & (d >= core + 4.3)] = CR
        if f >= 2:
            for k in range(6):
                ang = k + f
                star4(a, c + math.cos(ang) * (14 + f * 2), c + math.sin(ang) * (14 + f * 2), 1, WH)
        out.append(up2(a))
    s = Image.new('RGBA', (96 * n, 96), (0, 0, 0, 0))
    for i, im in enumerate(out): s.paste(im, (i * 96, 0))
    return s

# 3) CIRCULO SAGRADO no chao (estatico, gira no jogo) 64 -> 128
def holy_ring():
    S = 64; a = np.zeros((S, S, 4), np.uint8); c = S / 2
    yy, xx = np.mgrid[0:S, 0:S] + 0.5
    d = np.hypot(xx - c, yy - c); ang = np.arctan2(yy - c, xx - c)
    a[(d < c - 1) & (d >= c - 2.5)] = GO
    a[(d < c - 2.5) & (d >= c - 3.2)] = CR
    a[(d < c - 9) & (d >= c - 10)] = GO
    ticks = (np.floor((ang + math.pi) / (2 * math.pi) * 48) % 2 == 0)
    a[(d < c - 5) & (d >= c - 7) & ticks] = CR
    for k in range(8):  # raios de luz entre os aneis (cruz/sol)
        t = k / 8 * 2 * math.pi
        line(a, c + math.cos(t) * 6, c + math.sin(t) * 6, c + math.cos(t) * (c - 11), c + math.sin(t) * (c - 11), CR if k % 2 else GO)
    a[(d < 5) & (d >= 4)] = GO; a[d < 2.5] = WH
    return up2(a)

# 4) CORTINA DA AURORA (4 quadros 32x48 -> 64x96): raios verticais verde embaixo -> roxo/rosa em cima, ondulando
GR, GL, TE, PU, PK = rgba('7affb0'), rgba('e4fff0'), rgba('3ad8b0'), rgba('9a6cff'), rgba('ff7ad8')
def curtain(n=4):
    out = []
    for f in range(n):
        W, H = 32, 64; a = np.zeros((H, W, 4), np.uint8)
        ph = f / n * 2 * math.pi
        for x in range(W):
            base = 54 + 4 * math.sin(x / W * 2 * math.pi + ph)                # borda de baixo (emenda nos lados)
            top = 4 + 8 * (0.5 + 0.5 * math.sin(x / W * 2 * math.pi * 2 - ph))
            streak = 0.35 + 0.65 * (0.5 + 0.5 * math.sin(x * 2.3 + ph * 2)) * (0.5 + 0.5 * math.sin(x * 0.9 - ph))
            for y in range(int(top), int(base) + 1):
                k = (base - y) / (base - top)    # 0 embaixo, 1 em cima
                if k < 0.06: col = GL
                elif k < 0.3: col = GR
                elif k < 0.5: col = TE
                elif k < 0.78: col = PU
                else: col = PK
                alpha = (1 - k * 0.6) * streak
                if k > 0.65 and (x + y + f) % 2: continue
                if alpha < 0.18: continue
                a[y, x] = (col[0], col[1], col[2], int(min(255, 90 + 200 * alpha)))
        rnd = random.Random(f)
        for _ in range(7):
            x, y = rnd.randrange(W), rnd.randint(4, 40)
            a[y, x] = (255, 255, 255, 230)
        out.append(Image.fromarray(a).resize((64, 128), Image.NEAREST))
    s = Image.new('RGBA', (64 * n, 128), (0, 0, 0, 0))
    for i, im in enumerate(out): s.paste(im, (i * 64, 0))
    return s

P, SU, RI, CU = pillar(), sunburst(), holy_ring(), curtain()
# tudo numa imagem so (1024x512): pilar (0,0) 288x192 | sol (0,192) 576x96 | anel (576,192) 128x128 | cortina (0,320) 256x96
atlas = Image.new('RGBA', (1024, 512), (0, 0, 0, 0))
atlas.paste(P, (0, 0)); atlas.paste(SU, (0, 192)); atlas.paste(RI, (576, 192)); atlas.paste(CU, (0, 320))  # cortina: 4 quadros 64x128
atlas.save('out/sagrado.png')

# PREVIAS
font = ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf', 16)
def ground(w, h, dark=False):
    cv = Image.new('RGBA', (w, h), (40, 90, 52, 255) if dark else (58, 120, 70, 255)); d = ImageDraw.Draw(cv)
    for gx in range(0, w, 16):
        for gy in range(0, h, 16):
            if (gx * 7 + gy * 3) % 5 == 0: d.rectangle((gx, gy, gx + 3, gy + 3), fill=(78, 150, 86) if not dark else (55, 110, 66))
    return cv, d
gif = []
rnd = random.Random(1)
strikes = [(rnd.randint(60, 660), rnd.randint(170, 330), rnd.randint(0, 30)) for _ in range(14)]
for t in range(40):
    cv, d = ground(720, 360, True)
    ov = Image.new('RGBA', cv.size, (255, 235, 180, 40)); cv.alpha_composite(ov)
    # raios de luz descendo do topo (god rays)
    for k in range(6):
        x0 = 80 + k * 110 + int(math.sin(t * 0.2 + k) * 10)
        d.polygon([(x0, 0), (x0 + 14, 0), (x0 + 60, 360), (x0 + 40, 360)], fill=(255, 245, 210, 255) if False else None)
    rays = Image.new('RGBA', cv.size, (0, 0, 0, 0)); dr = ImageDraw.Draw(rays)
    for k in range(6):
        x0 = 60 + k * 120 + int(math.sin(t * 0.2 + k) * 10)
        dr.polygon([(x0, 0), (x0 + 10, 0), (x0 + 70, 360), (x0 + 50, 360)], fill=(255, 245, 200, 60))
    cv.alpha_composite(rays)
    # circulo sagrado girando embaixo do slime
    ring = RI.rotate(-t * 6).resize((200, 100), Image.NEAREST)
    cv.alpha_composite(ring, (260, 220))
    d.rectangle((345, 240, 375, 262), fill=(255, 230, 160))  # slime
    # sol no ceu
    fr = SU.crop(((t // 2 % 6) * 96, 0, (t // 2 % 6) * 96 + 96, 96)).resize((160, 160), Image.NEAREST)
    cv.alpha_composite(fr, (280, 10))
    for x, y, start in strikes:
        k = t - start
        if 0 <= k < 6:
            im = P.crop((k * 48, 0, k * 48 + 48, 192)).resize((48, 192), Image.NEAREST)
            cv.alpha_composite(im, (x - 24, y - 180))
    d.text((12, 8), 'Juízo Final novo (prévia)', font=font, fill=(255, 255, 255))
    gif.append(cv.convert('P', palette=Image.ADAPTIVE, colors=255))
gif[0].save('out/previa_arcanjo.gif', save_all=True, append_images=gif[1:], duration=90, loop=0, disposal=2)
gif2 = []
for t in range(30):
    cv, d = ground(720, 360, True)
    tint = Image.new('RGBA', cv.size, (20, 40, 60, 70)); cv.alpha_composite(tint)
    y = 330 - t * 11
    for k in range(13):
        fr = CU.crop((((t + k) % 4) * 64, 0, ((t + k) % 4) * 64 + 64, 128)).resize((96, 192), Image.NEAREST)
        cv.alpha_composite(fr, (-20 + k * 58, y - 180 + int(math.sin(k + t * 0.4) * 6)))
    d.text((12, 8), 'Véu da Aurora novo (prévia)', font=font, fill=(255, 255, 255))
    gif2.append(cv.convert('P', palette=Image.ADAPTIVE, colors=255))
gif2[0].save('out/previa_aurora.gif', save_all=True, append_images=gif2[1:], duration=90, loop=0, disposal=2)
big = Image.new('RGBA', (1024, 512), (24, 20, 34, 255)); big.alpha_composite(atlas)
big.save('/tmp/claude-0/-home-claude/fae65299-542b-5b28-a6e5-7a88c984b19f/scratchpad/sagrado.png')
print('ok')
