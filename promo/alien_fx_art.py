# arte do Slime Alien: disco voador (fx_disco), capsula do laboratorio (fx_capsula), plasma (t_alien)
import json, math, sys
sys.path.insert(0, '/home/claude/be-a-slime-vfx/promo')
from PIL import Image
from espelho_art import encode
from engenheiro_art import sell, sbox, rect, put, OUT, MET

GRN = [(14, 90, 40), (26, 150, 60), (60, 210, 90), (140, 245, 150), (230, 255, 230)]
PUR = [(24, 18, 52), (40, 32, 84), (60, 50, 120), (84, 74, 156), (120, 110, 196)]
TEAL = [(10, 80, 80), (20, 130, 120), (40, 180, 160), (110, 225, 205), (210, 255, 245)]


def disco():
    im = Image.new('RGBA', (32, 32), (0, 0, 0, 0)); px = im.load()
    # feixe verde (cone translucido mais claro em cima)
    for y in range(13, 31):
        k = (y - 13) / 17
        half = 4 + 7 * k
        for x in range(32):
            dx = abs(x - 15.5)
            if dx <= half:
                edge = dx > half - 1
                a = 150 if edge else 95
                c = GRN[1] if edge else (GRN[3] if dx < half * 0.35 else GRN[2])
                px[x, y] = c + (a,)
    rect(px, 5, 30, 26, 30, GRN[1])
    # disco (prato) cinza com luzes
    sell(px, 15.5, 11, 14, 3.4, MET, lx=-0.3, ly=-0.9)
    for i, x in enumerate(range(5, 27, 3)):
        put(px, x, 11, [(255, 230, 80), (120, 255, 150), (255, 120, 120)][i % 3])
    # cupula verde de vidro
    sell(px, 15.5, 7, 6, 4.5, GRN, lx=-0.7, ly=-0.6)
    rect(px, 10, 8, 21, 8, OUT)
    put(px, 13, 4, GRN[4]); put(px, 14, 4, GRN[4]); put(px, 13, 5, GRN[4])
    return im


def capsula():
    S = 48
    im = Image.new('RGBA', (S, S), (0, 0, 0, 0)); px = im.load()
    x0, x1 = 12, 35
    # tampa de cima (roxa, com placas)
    sbox(px, x0 - 2, 1, x1 + 2, 10, PUR)
    for x in range(x0 + 2, x1, 4):
        rect(px, x, 3, x, 8, PUR[0])
    sbox(px, x0 - 4, 4, x0 + 1, 9, MET)  # caixinha de controle
    for y in (5, 7):
        rect(px, x0 - 3, y, x0, y, MET[4])
    # tubo de vidro com liquido verde-agua
    rect(px, x0, 10, x1, 38, OUT)
    for y in range(11, 38):
        for x in range(x0 + 1, x1):
            t = 2
            if x < x0 + 4:
                t = 3
            if x > x1 - 4:
                t = 1
            if (x + y) % 9 == 0 and y < 34:
                t = 3
            put(px, x, y, TEAL[t])
    for y in range(13, 30):  # reflexo do vidro
        put(px, x0 + 2, y, TEAL[4])
    # bolhas
    for x, y in ((x0 + 6, 33), (x0 + 15, 27), (x0 + 9, 20), (x1 - 4, 15)):
        put(px, x, y, TEAL[4])
    # base roxa com luzinhas
    sbox(px, x0 - 3, 37, x1 + 3, 46, PUR)
    rect(px, x0 - 1, 40, x1 + 1, 43, PUR[0])
    for i, x in enumerate(range(x0, x1 + 1, 4)):
        put(px, x, 41, [(255, 90, 90), (90, 255, 140), (90, 180, 255)][i % 3])
        put(px, x, 42, [(255, 90, 90), (90, 255, 140), (90, 180, 255)][i % 3])
    return im


def plasma():
    im = Image.new('RGBA', (16, 16), (0, 0, 0, 0)); px = im.load()
    for y in range(16):
        for x in range(16):
            d = math.hypot(x - 7.5, y - 7.5)
            if d < 6.5:
                c = GRN[4] if d < 2 else (GRN[3] if d < 3.5 else (GRN[2] if d < 5 else GRN[1]))
                px[x, y] = c + (255 if d < 5.5 else 140,)
    px[5, 5] = (255, 255, 255, 255)
    return im


if __name__ == '__main__':
    arts = {'fx_disco': disco(), 'fx_capsula': capsula(), 't_alien': plasma()}
    al = Image.open('/tmp/s_alien.png').resize((32, 32), Image.NEAREST)
    show = [('s_alien', al)] + list(arts.items())
    W = sum(i.width * 8 + 24 for _, i in show)
    prev = Image.new('RGBA', (W, 48 * 8 + 16), (70, 150, 90, 255))
    x = 8
    for k, im in show:
        big = im.resize((im.width * 8, im.height * 8), Image.NEAREST)
        prev.alpha_composite(big, (x, prev.height - big.height - 8))
        x += big.width + 24
    prev.save('/tmp/alien_preview.png')
    json.dump({k: encode(v) for k, v in arts.items()}, open('/tmp/alien_fx_art.json', 'w'))
    print('ok')
