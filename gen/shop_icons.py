# icones da loja (pixel art 32x32 ampliado 16x = 512px): VIP e 3 pacotes de moedas
from PIL import Image, ImageDraw
import math, random
S = 32
K = (27, 27, 48, 255)
GOLD = (255, 205, 60, 255); GOLD_D = (184, 134, 42, 255); GOLD_L = (255, 240, 160, 255); WHITE = (255, 255, 255, 255)
RED = (230, 60, 80, 255); BLUE = (80, 160, 255, 255); GREEN = (120, 230, 120, 255)

def canvas(bg1, bg2):
    im = Image.new("RGBA", (S, S))
    px = im.load()
    for y in range(S):
        for x in range(S):
            d = math.hypot(x - 15.5, y - 15.5) / 22
            c = tuple(int(bg1[i] * (1 - d) + bg2[i] * d) for i in range(3)) + (255,)
            px[x, y] = c
    return im

def outline(im, color=K):
    px = im.load(); w, h = im.size
    marks = []
    for y in range(h):
        for x in range(w):
            if px[x, y][3] == 0:
                for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
                    nx, ny = x+dx, y+dy
                    if 0 <= nx < w and 0 <= ny < h and px[nx, ny][3] > 0:
                        marks.append((x, y)); break
    for x, y in marks:
        px[x, y] = color

def coin(layer, cx, cy):
    px = layer.load()
    for y in range(cy - 3, cy + 4):
        for x in range(cx - 4, cx + 5):
            if 0 <= x < S and 0 <= y < S and ((x - cx) / 4.5) ** 2 + ((y - cy) / 3.4) ** 2 <= 1:
                top = y <= cy - 1
                px[x, y] = GOLD_L if (top and x < cx) else (GOLD if y <= cy + 1 else GOLD_D)
    px[cx, cy] = GOLD_D; px[cx, cy - 1] = GOLD_D
    px[cx - 2, cy - 2] = WHITE

def sparkles(im, n, seed):
    random.seed(seed); px = im.load()
    for _ in range(n):
        x, y = random.randint(3, 28), random.randint(2, 12)
        px[x, y] = WHITE
        for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
            if 0 <= x+dx < S and 0 <= y+dy < S:
                px[x+dx, y+dy] = GOLD_L

def finish(im, name):
    big = im.resize((512, 512), Image.NEAREST)
    big.save(f"/mnt/user-data/outputs/shop/{name}.png")

# VIP: coroa dourada com joias
bg = canvas((90, 60, 150), (30, 20, 60))
crown = Image.new("RGBA", (S, S), (0, 0, 0, 0)); px = crown.load()
pts = [(5, 11), (10, 16), (16, 7), (22, 16), (27, 11)]
for y in range(7, 24):
    for x in range(5, 28):
        inside = False
        if 17 <= y <= 23:
            inside = True
        else:
            for i in range(len(pts) - 1):
                (x1, y1), (x2, y2) = pts[i], pts[i + 1]
                if x1 <= x <= x2:
                    yl = y1 + (y2 - y1) * (x - x1) / (x2 - x1)
                    if y >= yl:
                        inside = True
        if inside:
            px[x, y] = GOLD_L if y < 13 else (GOLD if y < 20 else GOLD_D)
for x in range(5, 28):
    px[x, 19] = GOLD_D
for (jx, jy, c) in ((10, 21, RED), (16, 21, BLUE), (22, 21, GREEN)):
    for dx in (0, 1):
        px[jx + dx, jy] = c
        px[jx + dx, jy - 1] = WHITE if dx == 0 else c
for (bx, by) in ((5, 10), (16, 6), (27, 10)):
    px[bx, by] = WHITE
outline(crown)
bg.alpha_composite(crown)
# letras VIP embaixo (3x5)
FONT = {"V": ["101","101","101","101","010"], "I": ["111","010","010","010","111"], "P": ["111","101","111","100","100"]}
p = bg.load()
x0 = 9
for ch in "VIP":
    for yy, row in enumerate(FONT[ch]):
        for xx, b in enumerate(row):
            if b == "1":
                for ox, oy in ((0,0),):
                    p[x0 + xx, 25 + yy] = WHITE
    x0 += 5
sparkles(bg, 3, 1)
finish(bg, "loja_vip")

# moedas: saquinho (3), bau (9), tesouro (pilha grande)
for name, coins, seed, c1, c2 in (
    ("loja_moedas1", [(16, 20), (12, 22), (20, 22)], 2, (60, 120, 90), (20, 50, 40)),
    ("loja_moedas2", [(10, 24), (16, 24), (22, 24), (13, 21), (19, 21), (16, 18), (8, 21), (24, 21), (16, 14)], 3, (60, 100, 170), (20, 30, 70)),
    ("loja_moedas3", None, 4, (170, 90, 50), (60, 25, 15)),
):
    bg = canvas(c1, c2)
    layer = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    if coins is None:
        coins = []
        for row in range(6):
            n = 6 - row
            for i in range(n):
                coins.append((16 - (n - 1) * 2.2 + i * 4.4, 26 - row * 3.2))
    for (cx, cy) in sorted(coins, key=lambda c: c[1]):
        coin(layer, int(round(cx)), int(round(cy)))
    outline(layer)
    bg.alpha_composite(layer)
    sparkles(bg, 2 + seed, seed)
    finish(bg, name)
print("ok")

# SUMMON RAPIDO: setas de avancar rapido douradas sobre um fundo roxo com estrelinhas
bg = canvas((150, 80, 220), (40, 20, 80))
arrows = Image.new("RGBA", (S, S), (0, 0, 0, 0)); px = arrows.load()
for ox in (4, 15):
    for y in range(8, 25):
        h = 8 - abs(y - 16)  # meia altura do triangulo
        for x in range(ox, ox + h + 1 + 3):
            if x - ox <= (8 - abs(y - 16)) * 1.4:
                px[x, y] = GOLD_L if y < 14 else (GOLD if y < 20 else GOLD_D)
outline(arrows)
bg.alpha_composite(arrows)
sparkles(bg, 3, 7)
finish(bg, "loja_summon")
