# Espelho e Morte refeitos no padrao dos slimes (corpo do Slime de Fogo com rampa de cores nova)
import json, math, sys
sys.path.insert(0, '/home/claude/be-a-slime-vfx/promo')
from PIL import Image
import art
from espelho_art import encode
from engenheiro_art import put, rect, sell, sbox, OUT, MET

FACE = {(255, 160, 74), (180, 113, 63), (255, 189, 128)}
KEEP = {(27, 27, 48), (255, 255, 255), (255, 157, 184)}


def lum(c):
    return 0.3 * c[0] + 0.59 * c[1] + 0.11 * c[2]


def body(ramp, face_ramp, eye_color=None, top_cut=11):
    src = art.sprite('s_fogo').load()
    cols = set()
    for y in range(32):
        for x in range(32):
            c = src[x, y]
            if c[3] and y >= top_cut and c[:3] not in KEEP and c[:3] not in FACE:
                cols.add(c[:3])
    order = sorted(cols, key=lum)
    fcols = sorted(FACE, key=lum)
    im = Image.new('RGBA', (32, 32), (0, 0, 0, 0))
    px = im.load()
    for y in range(top_cut, 32):
        for x in range(32):
            c = src[x, y]
            if not c[3]:
                continue
            rgb = c[:3]
            if rgb in KEEP:
                if eye_color and rgb == (27, 27, 48):
                    px[x, y] = eye_color + (255,)
                else:
                    px[x, y] = c
            elif rgb in FACE:
                i = fcols.index(rgb)
                px[x, y] = face_ramp[min(len(face_ramp) - 1, i * len(face_ramp) // len(fcols))] + (255,)
            else:
                i = order.index(rgb)
                px[x, y] = ramp[min(len(ramp) - 1, i * len(ramp) // len(order))] + (255,)
    return im, px


GOLD = [(120, 70, 12), (186, 120, 24), (240, 176, 44), (255, 220, 110), (255, 248, 200)]
SILVER = [(44, 50, 84), (86, 98, 140), (128, 144, 190), (168, 186, 228), (200, 216, 248), (226, 236, 255), (246, 250, 255)]
SILVER_FACE = [(214, 226, 248), (232, 240, 255), (244, 248, 255), (255, 255, 255)]


def espelho():
    im, px = body(SILVER, SILVER_FACE)
    # reflexos diagonais no corpo (vidro de espelho)
    for y in range(13, 22):
        for x in range(4, 14):
            k = (x - 4) - (y - 13) * -0.0 + (y - 13)
            if 6 <= (x + y) - 17 <= 6 and px[x, y][3] and px[x, y][:3] in SILVER[3:]:
                put(px, x, y, (255, 255, 255))
    for y in range(14, 26):
        x = 26 - (y - 14) // 2
        if px[x, y][3] and px[x, y][:3] in SILVER[2:6]:
            put(px, x, y, SILVER[5])
    # espelho oval dourado em cima (moldura com luz e sombra, vidro com reflexo)
    sell(px, 15.5, 7, 6.5, 6.8, GOLD)
    sell(px, 15.5, 7, 4.2, 4.6, [(120, 150, 200), (170, 196, 236), (214, 230, 252), (240, 248, 255), (255, 255, 255)], lx=-0.8, ly=-0.6)
    for i in range(3):
        put(px, 13 + i, 6 - i, (255, 255, 255))
    put(px, 17, 9, (255, 255, 255))
    for x, y in ((15, 0), (16, 0)):
        put(px, x, y, GOLD[3])
    rect(px, 14, 13, 17, 13, GOLD[1])  # haste prendendo no corpo
    # brilhinhos
    for x, y in ((4, 6), (27, 5), (2, 15), (29, 13)):
        put(px, x, y, GOLD[4])
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            put(px, x + dx, y + dy, GOLD[2])
    return im


SHADE = [(14, 8, 26), (30, 16, 52), (48, 26, 80), (66, 38, 108), (88, 54, 138), (112, 74, 168), (140, 100, 196)]
BONE = [(176, 168, 196), (206, 200, 222), (232, 228, 244), (248, 246, 255)]


def morte():
    im, px = body(SHADE, BONE, eye_color=(18, 10, 30))
    # olhos vazios de caveira com brilho roxo
    for y in range(32):
        for x in range(32):
            if px[x, y][3] and px[x, y][:3] == (120, 220, 255):
                put(px, x, y, (200, 120, 255))
    # CAPUZ: um manto escuro que envolve o slime (laterais e topo) deixando o rosto numa abertura oval,
    # com a ponta do capuz subindo e caindo pra tras
    CLOTH = [(10, 6, 20), (22, 12, 40), (36, 20, 62), (52, 30, 86), (70, 42, 112), (92, 58, 140)]
    hood = {}
    # 1) topo do capuz (acima do corpo): domo + ponta caida
    for y in range(2, 14):
        for x in range(3, 29):
            d = ((x - 15.5) / 12.5) ** 2 + ((y - 14) / 11) ** 2
            if d <= 1:
                hood[(x, y)] = d
    for i in range(7):  # ponta curvada pra direita
        for k in range(3 - i // 3):
            hood[(19 + i, 1 + i // 2 + k)] = 0.5
    # 2) laterais: tudo do corpo fora da abertura do rosto vira manto
    for y in range(11, 31):
        for x in range(32):
            if px[x, y][3]:
                o = ((x - 15.5) / 9.5) ** 2 + ((y - 21.5) / 7.2) ** 2
                if o > 1:
                    hood[(x, y)] = 0.5
    for (x, y), d in hood.items():
        edge = False
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if (x + dx, y + dy) not in hood and not (0 <= x + dx < 32 and 0 <= y + dy < 32 and px[x + dx, y + dy][3] and ((x + dx - 15.5) / 9.5) ** 2 + ((y + dy - 21.5) / 7.2) ** 2 <= 1):
                edge = True
        if edge:
            put(px, x, y, OUT)
            continue
        l = -0.55 * (x - 15.5) / 13 - 0.75 * (y - 14) / 14
        t = 3 + (l > 0.3) + (l > 0.65) - (l < -0.15) - (l < -0.5)
        if (x * 3 + y) % 11 == 0 and y > 14:  # dobras do pano
            t -= 1
        put(px, x, y, CLOTH[max(0, min(5, t))])
    # borda da abertura (sombra do capuz sobre o rosto)
    for y in range(13, 31):
        for x in range(32):
            if (x, y) not in hood and px[x, y][3]:
                o = ((x - 15.5) / 9.5) ** 2 + ((y - 21.5) / 7.2) ** 2
                if 0.78 < o <= 1 and y < 24:
                    put(px, x, y, CLOTH[1])
    # barra rasgada embaixo
    for x in range(3, 29, 3):
        put(px, x, 30, (0, 0, 0, 0)[:3]) if False else None
    # brilho no capuz
    put(px, 9, 6, CLOTH[5])
    put(px, 8, 7, CLOTH[5])
    put(px, 10, 5, CLOTH[5])
    # foice: cabo marrom atras do slime na direita e lamina prateada curva por cima
    for y in range(1, 31):
        x = 28 - (y // 12)
        for dx, c in ((0, (150, 100, 60)), (1, (96, 60, 36))):
            if not px[x + dx, y][3] or y < 9:
                put(px, x + dx, y, c)
    for i in range(24):
        t = i / 23
        x = (1 - t) ** 2 * 29 + 2 * (1 - t) * t * 16 + t * t * 4
        y = (1 - t) ** 2 * 1 + 2 * (1 - t) * t * -4 + t * t * 8
        w = 3 if t < 0.6 else (2 if t < 0.9 else 1)
        for k in range(w):
            xi, yi = int(round(x)), int(round(y)) + k
            if 0 <= xi < 32 and 0 <= yi < 32:
                c = (246, 248, 255) if k == 0 else ((190, 198, 222) if k == 1 else (120, 128, 160))
                put(px, xi, yi, c)
        xi, yi = int(round(x)), int(round(y)) - 1
        if 0 <= xi < 32 and 0 <= yi < 32:
            put(px, xi, yi, OUT)
    # almas flutuando
    for x, y in ((3, 4), (1, 20), (30, 26)):
        put(px, x, y, (200, 150, 255))
        put(px, x, y + 1, (150, 100, 220))
    return im


if __name__ == '__main__':
    out = {'s_espelho': espelho(), 's_morte': morte()}
    prev = Image.new('RGBA', (2 * 272, 272), (70, 150, 90, 255))
    for i, im in enumerate(out.values()):
        prev.alpha_composite(im.resize((256, 256), Image.NEAREST), (i * 272 + 8, 8))
    prev.save('/tmp/v2_preview.png')
    json.dump({k: encode(v) for k, v in out.items()}, open('/tmp/v2_art.json', 'w'))
    print('ok')
