# Slimes DIVINOS novos (32x32) + tiros (16x16) no formato do SlimeArt
# Rei Demonio, Dragao Celestial, Kraken Abissal
import json, math, sys
sys.path.insert(0, '.')
from PIL import Image, ImageDraw
from art import encode

def hexc(h):
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (255,)

S = 32

def blob_mask(top=11, bottom=30, rx=14.5, cx=15.5):
    m = set()
    for y in range(top, bottom + 1):
        t = (y - top) / (bottom - top)
        hw = rx * (1 - (1 - t) ** 2.4) ** 0.5
        if y == bottom:
            hw -= 1.2
        if y == top:
            hw = max(hw, 2.5)
        for x in range(S):
            if abs(x + 0.5 - cx - 0.5) <= hw:
                m.add((x, y))
    return m

def draw_blob(px, mask, pal):
    # pal: outline, dark, mid, light, hi
    for (x, y) in mask:
        # sombreado: claro em cima/esquerda, escuro embaixo/direita
        edge_r = (x + 1, y) not in mask or (x + 2, y) not in mask
        edge_b = (x, y + 1) not in mask or (x, y + 2) not in mask
        edge_l = (x - 1, y) not in mask
        edge_t = (x, y - 1) not in mask or (x, y - 2) not in mask
        c = pal['mid']
        if edge_r or edge_b:
            c = pal['dark']
        elif edge_l or edge_t:
            c = pal['light']
        px[x, y] = c
    # contorno
    for (x, y) in list(mask):
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            q = (x + dx, y + dy)
            if q not in mask and 0 <= q[0] < S and 0 <= q[1] < S and px[q][3] == 0:
                px[q] = pal['out']

def face(px, pal, eye, pupil, glint=(255, 255, 255, 255), angry=False, y0=20, blush=(255, 157, 184, 255), fangs=None, mouth=None):
    for ex in (8, 19):
        # olho 5x5 arredondado
        for dy in range(5):
            for dx in range(5):
                if (dx in (0, 4) and dy in (0, 4)):
                    continue
                px[ex + dx, y0 + dy] = eye
        # pupila
        for dy in range(1, 4):
            for dx in range(1, 4):
                px[ex + dx, y0 + dy] = pupil
        px[ex + 1, y0 + 1] = glint
        if angry: # sobrancelha brava (diagonal)
            if ex == 8:
                for k in range(5):
                    px[ex + k, y0 - 1 - (4 - k) // 2] = pal['out']
            else:
                for k in range(5):
                    px[ex + k, y0 - 1 - k // 2] = pal['out']
    if blush:
        for bx in (6, 7, 24, 25):
            px[bx, y0 + 6] = blush
    if mouth:
        for (x, y) in mouth:
            px[x, y] = pal['out']
    if fangs:
        for (x, y) in fangs:
            px[x, y] = (255, 255, 255, 255)

def put(px, pts, c):
    for (x, y) in pts:
        if 0 <= x < S and 0 <= y < S:
            px[x, y] = c

def outline_pass(im, col):
    px = im.load()
    w, h = im.size
    add = []
    for y in range(h):
        for x in range(w):
            if px[x, y][3] == 0:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < w and 0 <= ny < h and px[nx, ny][3] > 0 and px[nx, ny] != col:
                        add.append((x, y))
                        break
    for p in add:
        px[p] = col

# ---------------- REI DEMONIO ----------------
def demonio():
    im = Image.new('RGBA', (S, S), (0, 0, 0, 0)); px = im.load()
    out = hexc('1a0610')
    pal = dict(out=out, dark=hexc('5a0c1e'), mid=hexc('8e1630'), light=hexc('c22a44'), hi=hexc('ff6a6a'))
    # asas de morcego atras (dos lados)
    wing, wingD, bone = hexc('4a1a52'), hexc('2a0a30'), hexc('7a3a8a')
    d = ImageDraw.Draw(im)
    for side in (-1, 1):
        sx = 15.5 + side * 9
        tipx = 15.5 + side * 16
        poly = [(sx, 22), (sx + side * 3, 14), (tipx, 11), (tipx - side * 1, 17), (tipx - side * 3, 16), (tipx - side * 3, 21), (tipx - side * 6, 20), (sx + side * 1, 24)]
        d.polygon(poly, fill=wing, outline=wingD)
        d.line([(sx, 21), (tipx, 11)], fill=bone)
        d.line([(sx, 21), (tipx - side * 3, 17)], fill=bone)
    # corpo
    m = blob_mask(top=12)
    draw_blob(px, m, pal)
    # brilho
    put(px, [(7, 15), (8, 15), (7, 16), (6, 17)], pal['hi'])
    # rachaduras de lava no corpo
    lava = hexc('ff9a2a')
    put(px, [(12, 28), (13, 29), (20, 27), (21, 28), (22, 28), (5, 25), (26, 24), (27, 25)], lava)
    # chifres curvados grandes (grossos na base, curvando pra fora e pra cima)
    horn, hornL, tip = hexc('2a1e30'), hexc('9a86a8'), hexc('ff3a3a')
    for side in (-1, 1):
        cx = 15.5 + side * 7
        segs = [(0, 13, 3), (0, 12, 3), (1, 11, 3), (2, 10, 3), (3, 9, 2), (4, 8, 2), (5, 7, 2), (5, 6, 2), (6, 5, 1), (6, 4, 1)]
        for (dx, y, w) in segs:
            for k in range(w):
                x = int(cx + side * (dx + k))
                px[x, y] = hornL if k == 0 else horn
        put(px, [(int(cx + side * 6), 4), (int(cx + side * 6), 3)], tip)
    # coroa de fogo (rei) no topo
    fire1, fire2, fire3 = hexc('ff4a1a'), hexc('ffa21a'), hexc('ffe66a')
    for i, x in enumerate(range(11, 21)):
        hgt = [3, 5, 4, 6, 7, 7, 6, 4, 5, 3][i]
        for k in range(hgt):
            y = 11 - k
            c = fire1 if k < 2 else (fire2 if k < hgt - 1 else fire3)
            px[x, y] = c
    # olhos dourados brilhando, bravos
    face(px, pal, eye=hexc('ffd84a'), pupil=hexc('ff5a1a'), angry=True, y0=19, blush=hexc('ff4a6a'),
         mouth=[(13, 27), (14, 28), (15, 28), (16, 28), (17, 28), (18, 27)], fangs=[(14, 29), (17, 29)])
    outline_pass(im, out)
    return im

# ---------------- DRAGAO CELESTIAL ----------------
def dragaoceleste():
    im = Image.new('RGBA', (S, S), (0, 0, 0, 0)); px = im.load()
    out = hexc('0a0a24')
    pal = dict(out=out, dark=hexc('14206a'), mid=hexc('1e3aa0'), light=hexc('3a6ae0'), hi=hexc('a8e0ff'))
    # chifres dourados atras
    gold, goldD = hexc('ffd84a'), hexc('b88a1a')
    for side in (-1, 1):
        cx = 15.5 + side * 6
        segs = [(0, 12, 2), (0, 11, 2), (1, 10, 2), (1, 9, 2), (2, 8, 2), (2, 7, 1), (3, 6, 1), (3, 5, 1), (4, 4, 1)]
        for (dx, y, w) in segs:
            for k in range(w):
                px[int(cx + side * (dx + k)), y] = gold if k == 0 else goldD
        # galhinho
        put(px, [(int(cx + side * 3), 9), (int(cx + side * 4), 8)], gold)
    # crina de chama azul (juba) em volta do topo
    mane1, mane2 = hexc('3ae8ff'), hexc('baf6ff')
    for x in range(4, 28):
        hgt = int(2 + 2 * abs(math.sin(x * 0.9)))
        dist = abs(x - 15.5)
        top = 12 + int((dist / 12) ** 2 * 6)
        for k in range(hgt):
            px[x, top - k] = mane1 if k < hgt - 1 else mane2
    m = blob_mask(top=12)
    draw_blob(px, m, pal)
    # barriga brilhante ciano
    belly, bellyL = hexc('3ab8ff'), hexc('8ae0ff')
    for (x, y) in m:
        if y >= 24 and abs(x + 0.5 - 16) < (y - 20) * 1.1 and (x, y + 1) in m and (x + 1, y) in m and (x - 1, y) in m:
            px[x, y] = bellyL if y < 26 or (x % 4 == 0) else belly
    # estrelinhas no corpo (constelacao)
    for (x, y) in [(6, 18), (11, 14), (22, 15), (26, 20), (24, 13), (4, 22)]:
        px[x, y] = (255, 255, 255, 255)
    put(px, [(11, 15), (10, 14), (12, 14), (11, 13)], hexc('cfefff'))
    put(px, [(7, 15), (8, 15), (7, 16)], pal['hi'])
    # bigodes de dragao (fios ciano)
    for side in (-1, 1):
        x0 = 15.5 + side * 9
        put(px, [(int(x0 + side * k), 26 + (k // 2)) for k in range(5)], mane1)
    # olhos ciano brilhando, pupila fenda
    face(px, pal, eye=hexc('8af6ff'), pupil=hexc('0a5a8a'), y0=19, blush=hexc('ff9ad8'),
         mouth=[(14, 27), (15, 28), (16, 28), (17, 27)])
    for ex in (8, 19):
        put(px, [(ex + 2, 20), (ex + 2, 21), (ex + 2, 22), (ex + 2, 23)], hexc('062a4a'))
    # narinas
    put(px, [(14, 26), (17, 26)], out)
    outline_pass(im, out)
    return im

# ---------------- KRAKEN ABISSAL ----------------
def kraken():
    im = Image.new('RGBA', (S, S), (0, 0, 0, 0)); px = im.load()
    out = hexc('0c0620')
    pal = dict(out=out, dark=hexc('2a145a'), mid=hexc('46229a'), light=hexc('6a3ad0'), hi=hexc('c8a8ff'))
    tent, tentD, sucker = hexc('3a1a80'), hexc('22104e'), hexc('ff7ad0')
    # tentaculos saindo de baixo e dos lados (curvados)
    def tentacle(x0, y0, dirx, length, curl):
        pts = []
        x, y = x0, y0
        for k in range(length):
            pts.append((int(round(x)), int(round(y))))
            pts.append((int(round(x)) + (1 if dirx < 0 else -1), int(round(y))))
            x += dirx * 0.9
            y += 0.35 - curl * k * 0.06
        return pts
    d = ImageDraw.Draw(im)
    # 2 tentaculos grandes subindo pelos lados (curvados) + 4 embaixo
    for side in (-1, 1):
        pts = []
        for k in range(14):
            t = k / 13
            x = 15.5 + side * (12 + 3.5 * math.sin(t * 2.6))
            y = 28 - t * 20
            pts.append((x, y))
        for i, (x, y) in enumerate(pts):
            r = 2.6 - i * 0.12
            d.ellipse([x - r, y - r, x + r, y + r], fill=tent)
        for i, (x, y) in enumerate(pts[1:10:2]):
            px[int(x - side * 1), int(y)] = sucker
        tx, ty = pts[-1]
        px[int(tx), int(ty) - 1] = hexc('ff5ab8')
    for x0 in (8, 13, 18, 23):
        d.ellipse([x0 - 2, 28, x0 + 1, 31], fill=tent)
        px[x0 - 1, 30] = sucker
    m = blob_mask(top=10, bottom=29)
    draw_blob(px, m, pal)
    # pintinhas bioluminescentes
    glow = hexc('3affd8')
    for (x, y) in [(6, 16), (9, 13), (23, 14), (26, 18), (5, 21), (27, 23), (16, 12)]:
        px[x, y] = glow
    put(px, [(8, 14), (9, 14), (8, 15)], pal['hi'])
    # olhos amarelos com pupila de fenda horizontal (polvo)
    face(px, pal, eye=hexc('ffe66a'), pupil=hexc('ffb21a'), y0=17, blush=hexc('ff7ad0'),
         mouth=[(14, 25), (15, 26), (16, 26), (17, 25)])
    for ex in (8, 19):
        put(px, [(ex, 19), (ex + 1, 19), (ex + 2, 19), (ex + 3, 19), (ex + 4, 19)], out)  # pupila de fenda (polvo)
        px[ex + 1, 18] = (255, 255, 255, 255)
    # coroa de espinhos/barbatana no topo
    for x, h in ((12, 2), (14, 3), (16, 4), (18, 3), (20, 2)):
        for k in range(h):
            px[x, 9 - k] = hexc('ff5ab8') if k == h - 1 else tent
    outline_pass(im, out)
    return im

# ---------------- TIROS 16x16 ----------------
def t_demonio():
    im = Image.new('RGBA', (16, 16), (0, 0, 0, 0)); d = ImageDraw.Draw(im); px = im.load()
    # diabinho com chifres e cauda de fogo (voa para a direita)
    d.polygon([(0, 8), (5, 5), (5, 11)], fill=hexc('ff6a1a'))
    d.polygon([(1, 8), (5, 6), (5, 10)], fill=hexc('ffd84a'))
    d.ellipse([4, 4, 13, 13], fill=hexc('c22a44'))
    d.ellipse([5, 5, 11, 10], fill=hexc('e2485a'))
    px[7, 3] = px[8, 2] = hexc('2a2030')
    px[11, 3] = px[12, 2] = hexc('2a2030')
    px[9, 7] = px[11, 7] = hexc('ffe66a')
    px[10, 10] = px[9, 10] = hexc('1a0610')
    outline_pass(im, hexc('1a0610'))
    return im

def t_dragaoceleste():
    im = Image.new('RGBA', (16, 16), (0, 0, 0, 0)); d = ImageDraw.Draw(im); px = im.load()
    d.polygon([(0, 8), (8, 2), (15, 8), (8, 14)], fill=hexc('1e6ae0'))
    d.polygon([(2, 8), (8, 4), (14, 8), (8, 12)], fill=hexc('3ae8ff'))
    d.polygon([(5, 8), (9, 6), (13, 8), (9, 10)], fill=hexc('baf6ff'))
    px[10, 8] = px[11, 8] = (255, 255, 255, 255)
    px[1, 5] = px[3, 12] = hexc('8af6ff')
    return im

def t_kraken():
    im = Image.new('RGBA', (16, 16), (0, 0, 0, 0)); d = ImageDraw.Draw(im); px = im.load()
    d.ellipse([3, 3, 13, 13], fill=hexc('22104e'))
    d.ellipse([4, 4, 11, 11], fill=hexc('3a1a80'))
    d.polygon([(0, 7), (4, 6), (4, 10)], fill=hexc('22104e'))
    px[6, 5] = px[7, 5] = px[6, 6] = hexc('c8a8ff')
    px[10, 10] = hexc('3affd8')
    outline_pass(im, hexc('0c0620'))
    return im

if __name__ == '__main__':
    items = [('s_demonio', demonio()), ('s_dragaoceleste', dragaoceleste()), ('s_kraken', kraken()),
             ('t_demonio', t_demonio()), ('t_dragaoceleste', t_dragaoceleste()), ('t_kraken', t_kraken())]
    data = {k: encode(im) for k, im in items}
    json.dump(data, open('divinos_art.json', 'w'))
    sheet = Image.new('RGBA', (3 * 264 + 3 * 136, 264), (40, 40, 52, 255))
    x = 0
    for k, im in items:
        sc = 8
        big = im.resize((im.width * sc, im.height * sc), Image.NEAREST)
        sheet.paste(big, (x, 4), big)
        x += big.width + 8
    sheet.save('/tmp/claude-0/-home-claude/fae65299-542b-5b28-a6e5-7a88c984b19f/scratchpad/divinos.png')
    print({k: len(json.dumps(v)) for k, v in data.items()})
