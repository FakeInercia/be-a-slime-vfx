# icones dos pacotes de diamantes (pixel art 32x32 ampliado 16x = 512px)
import math, random, os
from PIL import Image
S = 32
K = (27, 27, 48, 255); WHITE = (255, 255, 255, 255)
G1 = (210, 250, 255, 255); G2 = (120, 225, 255, 255); G3 = (60, 170, 240, 255); G4 = (30, 105, 200, 255)
# diamante 7x6: linha de cima larga, ponta embaixo
GEM = ["..123..", ".12233.", "1223334", ".22334.", "..234..", "...4..."]
PAL = {"1": G1, "2": G2, "3": G3, "4": G4}

def canvas(bg1, bg2):
    im = Image.new("RGBA", (S, S)); px = im.load()
    for y in range(S):
        for x in range(S):
            d = math.hypot(x - 15.5, y - 15.5) / 22
            px[x, y] = tuple(int(bg1[i] * (1 - d) + bg2[i] * d) for i in range(3)) + (255,)
    return im

def outline(im):
    px = im.load(); marks = []
    for y in range(S):
        for x in range(S):
            if px[x, y][3] == 0:
                for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
                    nx, ny = x+dx, y+dy
                    if 0 <= nx < S and 0 <= ny < S and px[nx, ny][3] > 0:
                        marks.append((x, y)); break
    for x, y in marks:
        px[x, y] = K

def gem(layer, cx, cy):
    px = layer.load()
    for yy, row in enumerate(GEM):
        for xx, ch in enumerate(row):
            if ch != ".":
                x, y = cx - 3 + xx, cy - 3 + yy
                if 0 <= x < S and 0 <= y < S:
                    px[x, y] = PAL[ch]

def sparkles(im, n, seed):
    random.seed(seed); px = im.load()
    for _ in range(n):
        x, y = random.randint(3, 28), random.randint(2, 11)
        px[x, y] = WHITE
        for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
            px[x+dx, y+dy] = G1

os.makedirs("/mnt/user-data/outputs/shop", exist_ok=True)
for name, gems, seed, c1, c2 in (
    ("loja_diamantes1", [(16, 18), (11, 22), (21, 22)], 2, (60, 150, 190), (15, 40, 70)),
    ("loja_diamantes2", [(9, 24), (16, 24), (23, 24), (12, 19), (20, 19), (16, 14), (6, 20), (26, 20)], 3, (110, 80, 200), (30, 20, 70)),
    ("loja_diamantes3", None, 4, (40, 110, 170), (10, 20, 50)),
):
    bg = canvas(c1, c2)
    layer = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    if gems is None:
        gems = []
        for row in range(5):
            n = 5 - row
            for i in range(n):
                gems.append((16 - (n - 1) * 3 + i * 6, 26 - row * 4))
    for (cx, cy) in sorted(gems, key=lambda c: c[1]):
        gem(layer, int(round(cx)), int(round(cy)))
    outline(layer)
    bg.alpha_composite(layer)
    sparkles(bg, 2 + seed, seed)
    bg.resize((512, 512), Image.NEAREST).save(f"/mnt/user-data/outputs/shop/{name}.png")
print("ok")
