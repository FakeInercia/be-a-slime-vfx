# Slime Engenheiro: s_engenheiro (32), t_engenheiro (martelo 16), fx_torreta (24), fx_mecha (48)
import json, math, sys
sys.path.insert(0, '/home/claude/be-a-slime-vfx/promo')
from PIL import Image
from espelho_art import encode

INK = (27, 22, 46)
P_D, P, P_L = (214, 96, 128), (255, 150, 170), (255, 205, 215)
Y_D, Y, Y_L = (196, 128, 20), (255, 196, 48), (255, 232, 130)
G_D, G, G_L = (70, 78, 100), (130, 140, 160), (190, 198, 214)
O_D, O, O_L = (200, 70, 20), (255, 120, 40), (255, 190, 120)
B_D, B, B_L = (30, 70, 170), (60, 130, 230), (140, 200, 255)
EYE, EYE_S, BLUSH, WHITE = (27, 27, 48), (120, 220, 255), (255, 120, 150), (255, 255, 255)
GLASS = (170, 230, 240)


def canvas(s):
    im = Image.new('RGBA', (s, s), (0, 0, 0, 0))
    return im, im.load()


def put(px, x, y, c):
    px[x, y] = c + (255,)


def rect(px, x0, y0, x1, y1, c):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            put(px, x, y, c)


def box(px, x0, y0, x1, y1, fill, light=None, dark=None):
    """caixa com contorno escuro, luz em cima/esquerda e sombra embaixo/direita"""
    rect(px, x0, y0, x1, y1, INK)
    rect(px, x0 + 1, y0 + 1, x1 - 1, y1 - 1, fill)
    if light:
        rect(px, x0 + 1, y0 + 1, x1 - 1, y0 + 1, light)
        rect(px, x0 + 1, y0 + 1, x0 + 1, y1 - 1, light)
    if dark:
        rect(px, x0 + 1, y1 - 1, x1 - 1, y1 - 1, dark)
        rect(px, x1 - 1, y0 + 2, x1 - 1, y1 - 1, dark)


def dome(px, cx, top, bottom, wmax, body, light, dark, shine=True):
    for y in range(top, bottom + 1):
        t = (y - top) / max(1, bottom - top)
        half = 3 + (wmax - 3) * math.sqrt(min(1, t * 1.4))
        for x in range(64):
            dx = abs(x - cx)
            if dx <= half:
                if dx > half - 1 or y == top or y == bottom:
                    put(px, x, y, INK)
                else:
                    c = body
                    if x - cx > half * 0.45 or y > bottom - 2:
                        c = dark
                    elif x - cx < -half * 0.3 and y < top + 5:
                        c = light
                    put(px, x, y, c)
    if shine:
        put(px, int(cx - wmax * 0.5), top + 3, WHITE)
        put(px, int(cx - wmax * 0.5) + 1, top + 2, WHITE)


def face(px, cx, y, gap=9, big=True):
    for ex in (int(cx - gap / 2 - 1), int(cx + gap / 2 - 1)):
        h = 4 if big else 3
        rect(px, ex, y, ex + 2, y + h - 1, EYE)
        put(px, ex, y, WHITE)
        put(px, ex + 2, y + h - 2, EYE_S)
    put(px, int(cx - gap / 2 - 4), y + 4, BLUSH)
    put(px, int(cx - gap / 2 - 3), y + 4, BLUSH)
    put(px, int(cx + gap / 2 + 2), y + 4, BLUSH)
    put(px, int(cx + gap / 2 + 3), y + 4, BLUSH)
    put(px, int(cx) - 1, y + 4, EYE)
    put(px, int(cx) + 1, y + 4, EYE)
    put(px, int(cx), y + 5, EYE)


def slime():
    im, px = canvas(32)
    dome(px, 15.5, 11, 29, 14.5, P, P_L, P_D)
    # capacete amarelo de obra com aba
    for y in range(5, 12):
        half = 5 + (y - 5) * 0.75
        for x in range(32):
            dx = abs(x - 15.5)
            if dx <= half:
                c = INK if dx > half - 1 or y == 5 else (Y_L if x < 13 and y < 9 else (Y_D if x > 19 else Y))
                put(px, x, y, c)
    rect(px, 4, 12, 27, 13, INK)
    rect(px, 5, 12, 26, 12, Y_D)
    rect(px, 14, 6, 17, 11, Y_D)  # faixa do capacete
    # oculos de protecao em cima do capacete
    for gx in (10, 18):
        box(px, gx, 8, gx + 4, 11, GLASS, WHITE)
    rect(px, 15, 9, 16, 10, INK)
    face(px, 15.5, 19)
    # chave inglesa encostada na direita
    for i in range(8):
        put(px, 27 - i // 3, 16 + i, INK)
        put(px, 28 - i // 3, 16 + i, G_L)
    rect(px, 25, 13, 29, 15, INK)
    rect(px, 26, 13, 26, 14, G_L)
    rect(px, 28, 13, 28, 14, G_L)
    return im


def hammer():
    im, px = canvas(16)
    # cabo
    for i in range(10):
        x, y = 3 + i // 2, 14 - i
        put(px, x - 1, y, INK); put(px, x, y, O); put(px, x + 1, y, O_D); put(px, x + 2, y, INK)
    # cabeca do martelo
    box(px, 6, 1, 14, 6, G, G_L, G_D)
    rect(px, 8, 2, 9, 2, WHITE)
    return im


def turret():
    im, px = canvas(24)
    # base de metal
    box(px, 3, 17, 20, 22, G, G_L, G_D)
    rect(px, 6, 19, 7, 20, Y)
    rect(px, 16, 19, 17, 20, Y)
    # mini slime rosa em cima
    dome(px, 11.5, 9, 17, 8.5, P, P_L, P_D)
    face(px, 11.5, 12, gap=6, big=False)
    # canhao em cima da cabeca
    box(px, 8, 4, 15, 9, G, G_L, G_D)
    box(px, 14, 5, 22, 8, G_D, G)
    put(px, 21, 6, O)
    put(px, 21, 7, O)
    return im


def mecha():
    im, px = canvas(48)
    # pernas grossas
    for lx in (12, 27):
        box(px, lx, 32, lx + 9, 41, G, G_L, G_D)
        box(px, lx - 1, 41, lx + 10, 46, G_D, G, INK)
        rect(px, lx + 3, 35, lx + 6, 36, G_L)
    # tronco blindado
    box(px, 10, 17, 37, 34, G, G_L, G_D)
    rect(px, 14, 27, 33, 28, G_D)
    rect(px, 22, 29, 25, 32, Y)  # luz amarela no peito
    put(px, 23, 30, Y_L)
    # cabine de vidro redonda com o slime rosa pilotando
    for y in range(3, 19):
        for x in range(12, 36):
            d = ((x - 23.5) / 11.5) ** 2 + ((y - 13) / 10) ** 2
            if d <= 1 and y <= 18:
                put(px, x, y, INK if d > 0.86 else GLASS)
    dome(px, 23.5, 8, 18, 8.5, P, P_L, P_D, shine=False)
    face(px, 23.5, 11, gap=6, big=False)
    for i in range(4):
        put(px, 16 + i // 2, 8 - i, WHITE)
    rect(px, 12, 17, 35, 18, INK)
    # canhao no ombro esquerdo
    box(px, 2, 10, 13, 19, G, G_L, G_D)
    box(px, 0, 12, 4, 17, G_D, G, INK)
    rect(px, 1, 14, 2, 15, INK)
    # punho laranja (soco) na frente esquerda
    for y in range(22, 36):
        for x in range(0, 16):
            d = ((x - 8) / 7.5) ** 2 + ((y - 29) / 6.5) ** 2
            if d <= 1:
                c = INK if d > 0.78 else (O_L if x < 6 and y < 27 else (O_D if x > 10 or y > 32 else O))
                put(px, x, y, c)
    # broca azul apontando pra frente (direita), em cone com espiral
    box(px, 33, 21, 38, 30, G_D, G, INK)
    for x in range(38, 48):
        k = (x - 38) / 9
        h = max(0, int(5 * (1 - k)))
        for y in range(25 - h, 26 + h + 1):
            edge = y in (25 - h, 26 + h) or x == 47
            stripe = (x + y) % 3 == 0
            put(px, x, y, INK if edge else (B_L if stripe else (B_D if y > 26 else B)))
    return im


if __name__ == '__main__':
    arts = {'s_engenheiro': slime(), 't_engenheiro': hammer(), 'fx_torreta': turret(), 'fx_mecha': mecha()}
    prev = Image.new('RGBA', (32 * 8 + 16 * 8 + 24 * 8 + 48 * 8 + 60, 48 * 8), (60, 140, 80, 255))
    x = 0
    for k, im in arts.items():
        big = im.resize((im.width * 8, im.height * 8), Image.NEAREST)
        prev.alpha_composite(big, (x, prev.height - big.height))
        x += big.width + 20
    prev.save('/tmp/engenheiro_preview.png')
    json.dump({k: encode(v) for k, v in arts.items()}, open('/tmp/engenheiro_art.json', 'w'))
    print('ok')


# ---------- versao caprichada: base do Slime de Fogo recolorida + capacete com sombreamento ----------
import colorsys
import art as _art


def _hue(c, shift):
    r, g, b = [v / 255 for v in c[:3]]
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    r, g, b = colorsys.hsv_to_rgb((h + shift) % 1, s * 0.72, min(1, v * 1.04))
    return (int(r * 255), int(g * 255), int(b * 255))


HAT_O = (96, 58, 14)
HAT = [(150, 96, 18), (214, 146, 28), (255, 196, 52), (255, 226, 120), (255, 248, 210)]


def slime2():
    base = _art.sprite('s_fogo')
    src = base.load()
    im, px = canvas(32)
    keep = {(27, 27, 48), (255, 255, 255), (255, 157, 184)}
    for y in range(32):
        for x in range(32):
            c = src[x, y]
            if c[3] == 0 or y < 11:
                continue
            rgb = c[:3]
            face = {(245, 144, 117): (255, 200, 212), (249, 191, 176): (255, 226, 232), (255, 189, 128): (255, 214, 224), (240, 96, 58): (238, 120, 150)}
            if rgb in face:
                px[x, y] = face[rgb] + (255,)
            else:
                px[x, y] = (rgb if rgb in keep else _hue(rgb, -0.095)) + (255,)
    # capacete: domo com 5 tons (luz em cima a esquerda) + aba larga com sombra embaixo
    cx, cy, rx, ry = 15.5, 13.5, 10.2, 10.5
    for y in range(2, 14):
        for x in range(4, 28):
            d = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2
            if d <= 1:
                if d > 0.84:
                    put(px, x, y, HAT_O)
                    continue
                light = -(x - cx) / rx * 0.6 - (y - cy) / ry * 0.8
                tone = 2 + (1 if light > 0.45 else 0) + (1 if light > 0.85 else 0) - (1 if light < -0.25 else 0) - (1 if light < -0.6 else 0)
                put(px, x, y, HAT[max(0, min(4, tone))])
    # crista no meio do capacete
    for y in range(3, 8):
        put(px, 15, y, HAT[4] if y < 8 else HAT[3])
        put(px, 16, y, HAT[1])
        put(px, 17, y, HAT_O if y > 5 else HAT[1])
    # aba
    rect(px, 3, 13, 28, 13, HAT_O)
    rect(px, 4, 12, 27, 12, HAT[2])
    rect(px, 5, 12, 12, 12, HAT[3])
    rect(px, 2, 14, 29, 14, HAT_O)
    rect(px, 3, 13, 28, 13, HAT[1])
    rect(px, 6, 15, 25, 15, _hue((180, 60, 30), -0.095))  # sombra da aba no corpo
    # faixa do capacete com os oculos de protecao (lentes com reflexo)
    rect(px, 6, 10, 25, 11, (60, 44, 30))
    for gx in (9, 17):
        rect(px, gx - 1, 8, gx + 5, 12, (40, 34, 52))
        rect(px, gx, 9, gx + 4, 11, (90, 190, 220))
        rect(px, gx, 9, gx + 4, 9, (170, 235, 250))
        put(px, gx, 10, (255, 255, 255))
        put(px, gx + 1, 9, (255, 255, 255))
        put(px, gx + 4, 11, (50, 120, 160))
    # brilho grande no capacete
    put(px, 9, 5, (255, 255, 255))
    put(px, 10, 4, (255, 255, 255))
    put(px, 8, 6, (255, 255, 255))
    # aura divina: pontinhos dourados em volta (como os outros divinos)
    for i in range(26):
        a = i / 26 * math.tau
        x = int(round(15.5 + math.cos(a) * 15.2))
        y = int(round(17 + math.sin(a) * 14.6))
        if 0 <= x < 32 and 0 <= y < 32 and px[x, y][3] == 0 and i % 2 == 0:
            px[x, y] = (255, 200, 90, 255)
    return im


if __name__ == '__main__':
    im = slime2()
    im.resize((256, 256), Image.NEAREST).save('/tmp/s_eng2.png')


# ---------- mecha e torreta caprichados ----------
OUT = (34, 30, 52)
MET = [(58, 64, 86), (88, 98, 124), (124, 136, 162), (168, 180, 204), (214, 222, 238)]
ORA = [(140, 46, 20), (206, 84, 30), (255, 130, 50), (255, 180, 100), (255, 228, 180)]
BLU = [(20, 50, 130), (40, 96, 200), (80, 150, 240), (150, 205, 255), (220, 240, 255)]
GLS = [(70, 140, 170), (110, 190, 215), (160, 225, 240), (210, 245, 252), (255, 255, 255)]
PNK = [(170, 70, 110), (220, 110, 150), (255, 150, 180), (255, 195, 215), (255, 240, 245)]


def sbox(px, x0, y0, x1, y1, T, rivets=False):
    rect(px, x0, y0, x1, y1, OUT)
    for y in range(y0 + 1, y1):
        for x in range(x0 + 1, x1):
            t = 2
            if y == y0 + 1 or x == x0 + 1:
                t = 3
            if y == y0 + 1 and x < x0 + (x1 - x0) // 2:
                t = 4
            if y == y1 - 1 or x == x1 - 1:
                t = 1
            if y >= y1 - 2 and x >= x1 - 2:
                t = 0
            put(px, x, y, T[t])
    if rivets:
        for x, y in ((x0 + 2, y0 + 2), (x1 - 2, y0 + 2), (x0 + 2, y1 - 2), (x1 - 2, y1 - 2)):
            put(px, x, y, T[4] if y < (y0 + y1) / 2 else T[0])


def sell(px, cx, cy, rx, ry, T, lx=-0.6, ly=-0.7):
    for y in range(int(cy - ry) - 1, int(cy + ry) + 2):
        for x in range(int(cx - rx) - 1, int(cx + rx) + 2):
            if not (0 <= x < 64 and 0 <= y < 64):
                continue
            d = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2
            if d <= 1:
                if d > 0.82:
                    put(px, x, y, OUT)
                    continue
                l = lx * (x - cx) / rx + ly * (y - cy) / ry
                t = 2 + (l > 0.35) + (l > 0.75) - (l < -0.2) - (l < -0.55)
                put(px, x, y, T[max(0, min(4, t))])


def pilot(px, cx, top, w, h):
    # slime rosa pilotando (corpo sombreado + olhinhos)
    sell(px, cx, top + h * 0.6, w / 2, h * 0.6, PNK)
    rect(px, int(cx - w / 2) + 1, top + h, int(cx + w / 2) - 1, top + h, OUT)
    for ex in (int(cx - 3), int(cx + 2)):
        rect(px, ex, top + 4, ex + 1, top + 6, EYE)
        put(px, ex, top + 4, WHITE)
    put(px, int(cx) - 5, top + 7, BLUSH)
    put(px, int(cx) + 5, top + 7, BLUSH)
    put(px, int(cx) - 1, top + 7, EYE)
    put(px, int(cx) + 1, top + 7, EYE)
    put(px, int(cx), top + 8, EYE)
    put(px, int(cx) - 4, top + 3, WHITE)


def mecha2():
    im, px = canvas(48)
    # pernas: coxa, joelheira, canela e pe largo
    for lx in (13, 26):
        sbox(px, lx, 31, lx + 9, 38, MET)
        sbox(px, lx + 1, 36, lx + 8, 40, MET, rivets=True)
        sbox(px, lx - 2, 40, lx + 11, 46, MET)
        rect(px, lx, 44, lx + 9, 44, MET[0])
    # quadril
    sbox(px, 12, 29, 36, 33, MET)
    # tronco
    sbox(px, 10, 15, 38, 31, MET, rivets=True)
    rect(px, 13, 25, 35, 25, MET[1])
    for vx in range(15, 22, 2):  # grade de ventilacao
        rect(px, vx, 27, vx, 29, MET[0])
    sbox(px, 24, 26, 31, 30, [(160, 100, 10), (220, 150, 20), (255, 200, 50), (255, 230, 130), (255, 250, 210)])
    put(px, 27, 28, (255, 255, 255))
    # cabine redonda de vidro com o slime pilotando
    sell(px, 24, 10, 11, 9.5, GLS, lx=-0.7, ly=-0.6)
    pilot(px, 24, 5, 13, 9)
    for i in range(4):
        put(px, 17 + i // 2, 7 - i, WHITE)
    put(px, 30, 5, GLS[4])
    rect(px, 13, 16, 35, 17, OUT)
    rect(px, 14, 16, 34, 16, MET[3])
    # canhao no ombro esquerdo com aneis
    sbox(px, 3, 9, 14, 18, MET, rivets=True)
    sbox(px, 0, 11, 5, 16, MET)
    rect(px, 0, 12, 1, 15, OUT)
    rect(px, 7, 9, 7, 18, OUT)
    # braco + punho laranja com dedos
    sbox(px, 6, 19, 12, 25, MET)
    sell(px, 7.5, 29, 7.5, 6.5, ORA)
    for ky in (26, 29, 32):
        rect(px, 2, ky, 5, ky, ORA[0])
    put(px, 5, 25, ORA[4])
    put(px, 6, 24, ORA[4])
    # braco direito + broca azul em cone com espiral
    sbox(px, 35, 19, 40, 30, MET, rivets=True)
    for x in range(40, 48):
        k = (x - 40) / 7
        h = max(0, round(5.5 * (1 - k)))
        for y in range(24 - h, 25 + h + 1):
            if y in (24 - h, 25 + h) or x == 47:
                put(px, x, y, OUT)
                continue
            band = (x + y) % 4
            t = 3 if band == 0 else (2 if band == 1 else (1 if band == 2 else 2))
            if y > 25:
                t = max(0, t - 1)
            put(px, x, y, BLU[t])
    put(px, 41, 21, BLU[4])
    return im


def turret2():
    im, px = canvas(24)
    # base com rodinhas
    sbox(px, 2, 17, 21, 22, MET, rivets=True)
    for wx in (5, 11, 17):
        sell(px, wx, 22, 1.8, 1.6, MET)
    # mini slime rosa
    sell(px, 11.5, 13.5, 7.5, 5.5, PNK)
    for ex in (8, 13):
        rect(px, ex, 12, ex + 1, 14, EYE)
        put(px, ex, 12, WHITE)
    put(px, 6, 15, BLUSH)
    put(px, 17, 15, BLUSH)
    put(px, 10, 15, EYE)
    put(px, 12, 15, EYE)
    put(px, 11, 16, EYE)
    put(px, 7, 10, WHITE)
    # canhao em cima
    sbox(px, 7, 3, 15, 9, MET, rivets=True)
    sbox(px, 14, 4, 23, 8, MET)
    rect(px, 22, 5, 22, 7, ORA[2])
    put(px, 22, 5, ORA[4])
    return im


def hammer2():
    im, px = canvas(16)
    for i in range(10):
        x, y = 3 + i // 2, 14 - i
        put(px, x - 1, y, OUT)
        put(px, x, y, ORA[3])
        put(px, x + 1, y, ORA[1])
        put(px, x + 2, y, OUT)
    sbox(px, 5, 1, 15, 7, MET, rivets=True)
    return im


if __name__ == '__main__':
    arts = {'s_engenheiro': slime2(), 't_engenheiro': hammer2(), 'fx_torreta': turret2(), 'fx_mecha': mecha2()}
    W = sum(i.width * 8 + 24 for i in arts.values())
    prev = Image.new('RGBA', (W, 48 * 8 + 16), (70, 150, 90, 255))
    x = 8
    for k, im in arts.items():
        big = im.resize((im.width * 8, im.height * 8), Image.NEAREST)
        prev.alpha_composite(big, (x, prev.height - big.height - 8))
        x += big.width + 24
    prev.save('/tmp/engenheiro_preview.png')
    json.dump({k: encode(v) for k, v in arts.items()}, open('/tmp/engenheiro_art.json', 'w'))
