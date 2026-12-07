# sprites em pixel art dos efeitos dos divinos novos:
#   fx_tent1..3  tentaculo do Kraken (3 quadros balancando), 32x32
#   fx_asa1..3   asas do Dragao Celestial (3 quadros batendo), 64x64 (o slime fica no meio)
import json, math, sys
sys.path.insert(0, '.')
from PIL import Image, ImageDraw
from art import encode

def hexc(h):
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4)) + (255,)

def outline(im, col):
    W, H = im.size
    px = im.load()
    src = im.copy().load()
    for y in range(H):
        for x in range(W):
            if src[x, y][3] == 0:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < W and 0 <= ny < H and src[nx, ny][3] > 0 and src[nx, ny][:3] != col[:3]:
                        px[x, y] = col
                        break

# ---------------- TENTACULO ----------------
K = dict(out=hexc('120630'), body=hexc('6a3ad0'), shade=hexc('46229a'), light=hexc('8a5ae0'),
         belly=hexc('c8a8ff'), suck=hexc('ff7ad0'), hole=hexc('0c0620'), rim=hexc('2a145a'), shine=hexc('e6dcff'))

def catmull(ctrl, n=12):
    pts = []
    c = [ctrl[0]] + ctrl + [ctrl[-1]]
    for i in range(1, len(c) - 2):
        p0, p1, p2, p3 = c[i - 1], c[i], c[i + 1], c[i + 2]
        for j in range(n):
            t = j / n
            t2, t3 = t * t, t * t * t
            x = 0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * t + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2 + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3)
            y = 0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2 + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)
            pts.append((x, y))
    pts.append(ctrl[-1])
    return pts

TENT_FRAMES = [
    [(15.5, 29), (14, 23), (13, 17), (15, 11), (19, 7), (23, 6), (25, 9), (23, 12), (20.5, 11), (21, 9)],
    [(15.5, 29), (16, 23), (16, 17), (17, 11), (20, 7), (24, 6.5), (26, 9.5), (24, 12.5), (21.5, 11.5), (22, 9.5)],
    [(15.5, 29), (18, 23), (19, 17), (19, 11), (21, 7), (25, 7), (27, 10), (25, 13), (22.5, 12), (23, 10)],
]

def tentacle(frame):
    S = 32
    im = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    # buraco no chao
    d.ellipse((6, 26, 25, 31), fill=K['rim'])
    d.ellipse((8, 27, 23, 30), fill=K['hole'])
    body = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    bd = ImageDraw.Draw(body)
    line = catmull(TENT_FRAMES[frame])
    N = len(line)
    pts = []
    for i, (x, y) in enumerate(line):
        t = i / (N - 1)
        r = 3.4 - t * 2.7
        pts.append((x, y, t, r))
        bd.ellipse((x - r, y - r, x + r, y + r), fill=K['body'])
    bp = body.load()
    def put(x, y, c, only_body=True):
        x, y = int(round(x)), int(round(y))
        if 0 <= x < S and 0 <= y < S and (bp[x, y][3] or not only_body):
            bp[x, y] = c
    # sombra (lado de fora da curva = direita embaixo), barriga clara do lado esquerdo
    for i in range(1, N - 1):
        x, y, t, r = pts[i]
        px_, py_ = pts[i - 1][0], pts[i - 1][1]
        nx_, ny_ = pts[i + 1][0], pts[i + 1][1]
        dx, dy = nx_ - px_, ny_ - py_
        L = math.hypot(dx, dy) or 1
        ox, oy = dy / L, -dx / L  # normal pra esquerda de quem sobe
        put(x - ox * r * 0.75, y - oy * r * 0.75, K['shade'])
        if r > 1.2:
            put(x + ox * r * 0.7, y + oy * r * 0.7, K['belly'])
        if i % 6 == 2 and r > 1.4:
            put(x + ox * r * 0.25, y + oy * r * 0.25, K['suck'])
    x, y, t, r = pts[int(N * 0.25)]
    put(x, y - 1, K['light'])
    put(x, y, K['shine'])
    outline(body, K['out'])
    im.alpha_composite(body)
    return im

# ---------------- ASAS ----------------
D = dict(out=hexc('0a1440'), mem=hexc('2a6ae0'), mem2=hexc('1e4ab8'), mem3=hexc('3a5ad8'), bone=hexc('16307a'),
         edge=hexc('6ac8ff'), edge2=hexc('baf6ff'), star=hexc('ffffff'), star2=hexc('7af0ff'), claw=hexc('f5de9b'))

def wing_right(lift):
    # lift: 1 = asa pra cima, 0 = aberta, -1 = pra baixo
    S = 80
    im = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    sh = (50, 36)  # ombro (atras do slime)
    wy = 18 - lift * 11
    wr = (68, wy)  # pulso
    tips = [(78, wy + 9 + lift * 3), (77, wy + 19 + lift * 2), (70, wy + 27), (59, 46 - lift)]
    poly = [sh, wr] + tips + [(52, 43)]
    d.polygon(poly, fill=D['mem'])
    # parte de baixo mais escura (sombra da membrana)
    d.polygon([wr, tips[1], tips[2], tips[3], (52, 43)], fill=D['mem2'])
    d.polygon([wr, tips[0], tips[1]], fill=D['mem3'])
    # bordinha recortada entre os dedos
    for a, b in zip(tips, tips[1:]):
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        cx, cy = mx - (mx - wr[0]) * 0.28, my - (my - wr[1]) * 0.28
        d.polygon([a, (cx, cy), b], fill=(0, 0, 0, 0))
    # ossos
    d.line([sh, wr], fill=D['bone'], width=2)
    for t in tips:
        d.line([wr, t], fill=D['bone'], width=1)
    px = im.load()
    # brilho na borda de cima (azul claro) acompanhando o braco
    for i in range(1, 18):
        k = i / 18
        x = int(round(sh[0] + (wr[0] - sh[0]) * k))
        y = int(round(sh[1] + (wr[1] - sh[1]) * k)) - 1
        if 0 <= y < S and px[x, y][3] == 0:
            px[x, y] = D['edge']
        if 0 <= y - 1 < S and i % 3 == 0 and px[x, y - 1][3] == 0:
            pass
    # estrelinhas na membrana
    for (sx, sy, c) in ((63, wy + 13, 'star'), (70, wy + 12, 'star2'), (60, 36 - lift * 3, 'star2'), (68, wy + 20, 'star'), (74, wy + 14, 'star')):
        sx, sy = int(sx), int(sy)
        if px[sx, sy][3] and px[sx, sy][:3] != D['bone'][:3]:
            px[sx, sy] = D[c]
    outline(im, D['out'])
    # garrinha dourada no pulso
    cx, cy = int(wr[0]), int(wr[1]) - 2
    if 0 <= cy < S:
        px[cx, cy] = D['claw']
        px[cx + 1, cy - 1] = D['claw'] if cy - 1 >= 0 else px[cx + 1, cy]
    return im

def wings(lift):
    r = wing_right(lift)
    l = r.transpose(Image.FLIP_LEFT_RIGHT)
    im = Image.new('RGBA', (80, 80), (0, 0, 0, 0))
    im.alpha_composite(l)
    im.alpha_composite(r)
    return im

out = {}
for i in range(3):
    out['fx_tent%d' % (i + 1)] = tentacle(i)
for i, lift in enumerate((1, 0, -1)):
    out['fx_asa%d' % (i + 1)] = wings(lift)

data = {k: encode(v) for k, v in out.items()}
json.dump(data, open('fx_art.json', 'w'))

# previa
prev = Image.new('RGBA', (3 * 72 + 3 * 88, 88), (60, 150, 70, 255))
for i in range(3):
    prev.alpha_composite(out['fx_tent%d' % (i + 1)].resize((64, 64), Image.NEAREST), (i * 72, 4))
slime = None
try:
    from art import decode
    slime = decode(json.load(open('divinos_art.json'))['s_dragaoceleste'])
except Exception:
    pass
for i in range(3):
    w = out['fx_asa%d' % (i + 1)].copy()
    if slime:
        w.alpha_composite(slime, (24, 24))
    prev.alpha_composite(w, (216 + i * 88, 4))
prev.resize((prev.width * 3, prev.height * 3), Image.NEAREST).save('/mnt/user-data/outputs/fx_preview.png')
print('ok', {k: len(v['r']) for k, v in data.items()})
