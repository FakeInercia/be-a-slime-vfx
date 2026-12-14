# gera o sprite do Slime Espelho (s_espelho 32x32) e do espelho (fx_espelho 16x20) no formato do SlimeArt
import json, math, sys
sys.path.insert(0, '/home/claude/be-a-slime-vfx/promo')
from PIL import Image
from art import CH

INK = (27, 22, 46)
GOLD_D = (150, 92, 24)
GOLD = (232, 168, 48)
GOLD_L = (255, 222, 120)
GLASS_D = (128, 150, 190)
GLASS = (190, 208, 236)
GLASS_L = (232, 242, 255)
WHITE = (255, 255, 255)
BODY_D = (110, 128, 170)
BODY = (168, 188, 226)
BODY_L = (214, 228, 250)
EYE = (27, 27, 48)
EYE_S = (120, 220, 255)
BLUSH = (255, 157, 184)


def mirror_img(w=16, h=20):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    px = im.load()
    cx, cy = (w - 1) / 2, (h - 1) / 2
    rx, ry = w / 2 - 0.5, h / 2 - 0.5
    for y in range(h):
        for x in range(w):
            d = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2
            if d <= 1.0:
                if d > 0.78:
                    px[x, y] = INK + (255,)
                elif d > 0.52:
                    # moldura dourada com relevo (claro em cima a esquerda, escuro embaixo)
                    shade = (x - cx) * 0.5 + (y - cy)
                    c = GOLD_L if shade < -2 else (GOLD_D if shade > 3 else GOLD)
                    if (x + y) % 4 == 0 and d > 0.6:
                        c = GOLD_D if c != GOLD_D else GOLD
                    px[x, y] = c + (255,)
                elif d > 0.45:
                    px[x, y] = GOLD_D + (255,)
                else:
                    c = GLASS
                    if y > cy + 1:
                        c = GLASS_D if (x - cx) > 0 else GLASS
                    # reflexo branco na diagonal
                    k = (x - cx) + (y - cy)
                    if -4 <= k <= -3 or -1 <= k <= -1:
                        c = WHITE if k != -1 else GLASS_L
                    px[x, y] = c + (255,)
    # enfeites no topo e embaixo da moldura
    for x, y in ((int(cx), 0), (int(cx) + 1, 0), (int(cx), h - 1), (int(cx) + 1, h - 1)):
        px[x, y] = GOLD + (255,)
    return im


def slime_img():
    s = 32
    im = Image.new('RGBA', (s, s), (0, 0, 0, 0))
    px = im.load()
    # corpo em domo
    cx = 15.5
    top, bottom = 10, 29
    for y in range(top, bottom + 1):
        t = (y - top) / (bottom - top)
        half = 5 + 10.5 * math.sqrt(min(1, t * 1.3)) if t < 0.95 else 14.5
        for x in range(s):
            dx = abs(x - cx)
            if dx <= half:
                edge = dx > half - 1 or y == top or y == bottom
                if edge:
                    px[x, y] = INK + (255,)
                else:
                    c = BODY
                    if x - cx > half * 0.45 or y > bottom - 3:
                        c = BODY_D
                    elif x - cx < -half * 0.3 and y < top + 7:
                        c = BODY_L
                    # faixas de reflexo de espelho na diagonal
                    k = (x - 6) + (y - top) * 0.9
                    if 3 <= k <= 4.2 or 7 <= k <= 7.8:
                        if y < bottom - 4:
                            c = WHITE if k < 5 else GLASS_L
                    px[x, y] = c + (255,)
    # espelhinho dourado flutuando em cima (como a engrenagem do Metal)
    m = mirror_img(10, 12)
    im.alpha_composite(m, (11, 1))
    # brilhos em volta
    for x, y in ((6, 4), (25, 6), (4, 13), (28, 14)):
        px[x, y] = GOLD_L + (255,)
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            px[x + dx, y + dy] = GOLD + (255,)
    # rosto: olhos grandes, brilho azul, bochechas e sorriso
    for ex in (10, 19):
        for y in range(20, 24):
            for x in range(ex, ex + 3):
                px[x, y] = EYE + (255,)
        px[ex, 20] = WHITE + (255,)
        px[ex + 2, 22] = EYE_S + (255,)
    for bx in (7, 23):
        px[bx, 24] = BLUSH + (255,)
        px[bx + 1, 24] = BLUSH + (255,)
    for x in (14, 17):
        px[x, 24] = EYE + (255,)
    px[15, 25] = EYE + (255,)
    px[16, 25] = EYE + (255,)
    return im


def encode(im):
    w, h = im.size
    pal, rows = [], []
    for y in range(h):
        row, last, n = '', None, 0
        for x in range(w):
            r, g, b, a = im.getpixel((x, y))
            if a < 128:
                ch = '.'
            else:
                hx = '%02x%02x%02x' % (r, g, b)
                if hx not in pal:
                    pal.append(hx)
                ch = CH[pal.index(hx)]
            if ch == last:
                n += 1
            else:
                if last is not None:
                    row += last + (str(n) if n > 1 else '')
                last, n = ch, 1
        row += last + (str(n) if n > 1 else '')
        rows.append(row)
    return {'s': w, 'p': ','.join(pal), 'r': '/'.join(rows)}


if __name__ == '__main__':
    sl = slime_img()
    mi = mirror_img()
    sl.resize((256, 256), Image.NEAREST).save('/tmp/s_espelho.png')
    mi.resize((128, 160), Image.NEAREST).save('/tmp/fx_espelho.png')
    # o formato do jogo e quadrado (s x s): o espelho vai num quadro 20x20 centralizado
    sq = Image.new('RGBA', (20, 20), (0, 0, 0, 0))
    sq.alpha_composite(mi, (2, 0))
    json.dump({'s_espelho': encode(sl), 'fx_espelho': encode(sq)}, open('/tmp/espelho_art.json', 'w'))
    print('ok')
