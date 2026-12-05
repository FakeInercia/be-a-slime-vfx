# Gerador de VFX pixel art (Be a slime). Desenha em 32x32 e amplia 2x (pixel grosso).
import math, random
import numpy as np
from PIL import Image

LO = 32  # resolucao de desenho
UP = 2   # ampliacao -> 64

def rgba(h, a=255):
    h = h.lstrip('#'); return (int(h[0:2],16), int(h[2:4],16), int(h[4:6],16), a)

FIRE = [rgba('fffbe8'), rgba('ffd23f'), rgba('ff8a1e'), rgba('d9381e'), rgba('5a1626')]
SMOKE = [rgba('8a7a88'), rgba('5e4f61'), rgba('3b3040')]
GREY = [rgba('ffffff'), rgba('ececec'), rgba('c4c4c4'), rgba('8c8c8c'), rgba('464646')]
GSMOKE = [rgba('b0b0b0'), rgba('808080'), rgba('555555')]

def up(img, k=UP):
    return img.resize((img.width*k, img.height*k), Image.NEAREST)

def outline(arr, color):
    """contorno de 1px (4-vizinhos) em volta do que nao e transparente"""
    a = arr[..., 3] > 0
    n = np.zeros_like(a)
    n[1:, :] |= a[:-1, :]; n[:-1, :] |= a[1:, :]; n[:, 1:] |= a[:, :-1]; n[:, :-1] |= a[:, 1:]
    edge = n & ~a
    arr[edge] = color
    return arr

def explosion(pal, smoke, seed=3, frames=9):
    rnd = random.Random(seed)
    puffs = [(rnd.uniform(0, 6.28), rnd.uniform(0.6, 1.0), rnd.uniform(0.7, 1.15)) for _ in range(8)]
    sparks = [(rnd.uniform(0, 6.28), rnd.uniform(9, 15), rnd.choice([0, 1, 1, 2])) for _ in range(14)]
    holes = [(rnd.uniform(4, 28), rnd.uniform(4, 28), rnd.uniform(0.5, 1.0)) for _ in range(26)]
    yy, xx = np.mgrid[0:LO, 0:LO] + 0.5
    c = LO / 2
    out = []
    for f in range(frames):
        t = f / (frames - 1)
        arr = np.zeros((LO, LO, 4), np.uint8)
        if f == 0:  # flash pequeno e duro
            d = np.hypot(xx - c, yy - c)
            arr[d < 4.5] = pal[1]; arr[d < 3] = pal[0]
            for k in range(4):  # cruz
                ang = k * math.pi / 2
                for r in range(3, 8):
                    x, y = int(c + math.cos(ang) * r), int(c + math.sin(ang) * r)
                    arr[y, x] = pal[0]
            out.append(up(Image.fromarray(arr))); continue
        grow = 1 - (1 - min(1, t / 0.45)) ** 2
        field = np.zeros((LO, LO))
        core = np.hypot(xx - c, yy - c)
        field = np.maximum(field, 1 - core / (5 + 7 * grow))
        for ang, dist, rad in puffs:
            px = c + math.cos(ang) * dist * (3 + 8 * grow)
            py = c + math.sin(ang) * dist * (3 + 8 * grow) - t * 3  # fumaca sobe
            r = rad * (3 + 5 * grow)
            field = np.maximum(field, 1 - np.hypot(xx - px, yy - py) / r)
        # buracos que comem a nuvem no fim (dissipa em pedacos)
        eat = max(0.0, (t - 0.45) / 0.55)
        if eat > 0:
            for hx, hy, hr in holes:
                hole = 1 - np.hypot(xx - hx, yy - hy) / (hr * 7 * eat + 0.01)
                field = field - np.clip(hole, 0, 1) * 1.6
        heat = field * (1 - t) ** 0.9  # calor cai com o tempo
        mask = field > 0.02
        cols = []
        if t < 0.55:
            thr = [(0.62, pal[0]), (0.42, pal[1]), (0.24, pal[2]), (0.0, pal[3])]
        else:
            thr = [(0.40, pal[1]), (0.22, pal[2]), (0.10, pal[3]), (0.0, smoke[0])]
        for y in range(LO):
            for x in range(LO):
                if not mask[y, x]: continue
                h = heat[y, x] + (0.06 if (x + y) % 2 == 0 and t > 0.55 else 0)  # leve textura
                for th, col in thr:
                    if h > th:
                        arr[y, x] = col; break
                else:
                    arr[y, x] = smoke[1] if field[y, x] > 0.25 else smoke[2]
        if t > 0.1:
            arr = outline(arr, pal[4] if t < 0.6 else smoke[2])
        # faiscas voando (1px)
        for ang, spd, kind in sparks:
            r = spd * (0.25 + t * 1.1)
            if t > 0.85 and kind == 0: continue
            x, y = int(c + math.cos(ang) * r), int(c + math.sin(ang) * r + t * t * 4)
            if 0 <= x < LO and 0 <= y < LO:
                arr[y, x] = pal[0] if t < 0.4 else pal[1 + min(kind, 1)]
        out.append(up(Image.fromarray(arr)))
    return out

def spark(frames=6, seed=5):
    rnd = random.Random(seed)
    W, Y, O = rgba('ffffff'), rgba('ffe066'), rgba('ff9a2e')
    bits = [(rnd.uniform(0, 6.28), rnd.uniform(5, 13)) for _ in range(9)]
    c = LO // 2
    out = []
    lens = [5, 9, 11, 7, 3, 0]
    for f in range(frames):
        arr = np.zeros((LO, LO, 4), np.uint8)
        L = lens[f]
        for k in range(4):  # estrela de 4 pontas
            ang = k * math.pi / 2
            for r in range(L):
                x, y = int(c + math.cos(ang) * r), int(c + math.sin(ang) * r)
                arr[y, x] = W if r < L * 0.6 else Y
        if f in (1, 2):  # diagonais curtas
            for k in range(4):
                ang = math.pi / 4 + k * math.pi / 2
                for r in range(1, L // 2):
                    x, y = int(round(c + math.cos(ang) * r)), int(round(c + math.sin(ang) * r))
                    arr[y, x] = Y
        if f <= 2:
            arr[c-1:c+1, c-1:c+1] = W
        for ang, spd in bits:  # pixels voando
            if f == 0: continue
            r = spd * f / 4
            x, y = int(c + math.cos(ang) * r), int(c + math.sin(ang) * r)
            if 0 <= x < LO and 0 <= y < LO and f < 5:
                arr[y, x] = W if f < 3 else O
        out.append(up(Image.fromarray(arr)))
    return out

def ring(size=64, dashed_inner=True):
    """anel grosso pintavel: borda interna branca, corpo claro, borda externa cinza"""
    arr = np.zeros((size, size, 4), np.uint8)
    yy, xx = np.mgrid[0:size, 0:size] + 0.5
    c = size / 2
    d = np.hypot(xx - c, yy - c)
    R = c - 1
    arr[(d < R) & (d >= R - 1)] = rgba('9a9a9a')
    arr[(d < R - 1) & (d >= R - 4)] = rgba('ffffff')
    arr[(d < R - 4) & (d >= R - 5)] = rgba('d0d0d0')
    if dashed_inner:
        ang = np.arctan2(yy - c, xx - c)
        dash = (np.floor((ang + math.pi) / (2 * math.pi) * 24) % 2) == 0
        arr[(d < R - 7) & (d >= R - 8) & dash] = rgba('e8e8e8')
    return up(Image.fromarray(arr))

def rune(size=64):
    """circulo magico com hexagrama e runas (pintavel)"""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    arr = np.array(img)
    yy, xx = np.mgrid[0:size, 0:size] + 0.5
    c = size / 2
    d = np.hypot(xx - c, yy - c)
    ang = np.arctan2(yy - c, xx - c)
    W, L, M = rgba('ffffff'), rgba('dadada'), rgba('9c9c9c')
    arr[(d < c - 1) & (d >= c - 3)] = W
    arr[(d < c - 3) & (d >= c - 4)] = M
    arr[(d < c - 8) & (d >= c - 9)] = L
    # runas: tracinhos entre os aneis
    for k in range(16):
        a = k / 16 * 2 * math.pi
        for r in range(int(c - 7), int(c - 4)):
            x, y = int(c + math.cos(a) * r), int(c + math.sin(a) * r)
            arr[y, x] = L if k % 2 else W
        if k % 2 == 0:
            a2 = a + 0.1
            x, y = int(c + math.cos(a2) * (c - 6)), int(c + math.sin(a2) * (c - 6))
            arr[y, x] = W
    # hexagrama
    def line(p, q, col):
        n = int(max(abs(q[0] - p[0]), abs(q[1] - p[1]))) + 1
        for i in range(n + 1):
            x = int(round(p[0] + (q[0] - p[0]) * i / n)); y = int(round(p[1] + (q[1] - p[1]) * i / n))
            if 0 <= x < size and 0 <= y < size: arr[y, x] = col
    R = c - 10
    for off in (-math.pi / 2, math.pi / 2):
        pts = [(c + math.cos(off + i * 2 * math.pi / 3) * R, c + math.sin(off + i * 2 * math.pi / 3) * R) for i in range(3)]
        for i in range(3): line(pts[i], pts[(i + 1) % 3], W)
    arr[(d < 4) & (d >= 3)] = W
    return up(Image.fromarray(arr))

def ring_break(frames=8, seed=9):
    """anel de impacto que expande e se quebra em tracinhos"""
    out = []
    yy, xx = np.mgrid[0:LO, 0:LO] + 0.5
    c = LO / 2
    d = np.hypot(xx - c, yy - c)
    ang = (np.arctan2(yy - c, xx - c) + math.pi) / (2 * math.pi)
    for f in range(frames):
        t = f / (frames - 1)
        arr = np.zeros((LO, LO, 4), np.uint8)
        R = 3 + 12 * (1 - (1 - t) ** 2)
        th = max(1, 3 - int(t * 3))
        on = (d < R) & (d >= R - th)
        if t > 0.3:  # quebra em 12 tracos que encurtam
            seg = (ang * 12) % 1
            keep = 1 - (t - 0.3) / 0.7 * 0.9
            on &= seg < keep
        arr[on] = rgba('ffffff') if t < 0.5 else rgba('d8d8d8')
        if t < 0.25:
            arr[(d < R - th) & (d >= R - th - 1)] = rgba('bdbdbd')
        out.append(up(Image.fromarray(arr)))
    return out

def strip(frames):
    w, h = frames[0].size
    s = Image.new('RGBA', (w * len(frames), h), (0, 0, 0, 0))
    for i, f in enumerate(frames): s.paste(f, (i * w, 0))
    return s

if __name__ == '__main__':
    import os
    os.makedirs('out', exist_ok=True)
    A = {
        'boomFogo': explosion(FIRE, SMOKE, 3),
        'boomBranca': explosion(GREY, GSMOKE, 3),
        'faisca': spark(),
        'anelQuebra': ring_break(),
    }
    for k, v in A.items(): strip(v).save(f'out/{k}.png')
    ring().save('out/anel.png'); rune().save('out/runa.png')
    print('ok')
