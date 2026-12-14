# Slime Alien no formato dos nossos slimes (corpo do Slime de Fogo) + olhos de alien e antenas
import json, math, sys
sys.path.insert(0, '/home/claude/be-a-slime-vfx/promo')
from PIL import Image
from espelho_art import encode
from engenheiro_art import OUT
from slimes_v2 import body

B = [(22, 14, 58), (40, 28, 94), (58, 42, 130), (76, 58, 166), (98, 82, 198), (128, 114, 224), (176, 166, 244)]
FACE = [(112, 100, 214), (124, 112, 222), (136, 126, 230), (150, 142, 238)]
EYE_D, EYE_M, EYE_L = (14, 8, 30), (40, 18, 66), (78, 40, 118)
W = (255, 255, 255)


def alien():
    im, px = body(B, FACE)
    put = lambda x, y, c: px.__setitem__((x, y), c + (255,))
    # tira olhos/boca antigos (vira cor do rosto)
    for y in range(17, 28):
        for x in range(4, 28):
            c = px[x, y]
            inface = ((x - 15.5) / 10.5) ** 2 + ((y - 22.5) / 6.5) ** 2 <= 1
            if c[3] and (c[:3] in {(27, 27, 48), (255, 255, 255), (120, 220, 255)} or (inface and c[:3] in FACE + B[:4])):
                put(x, y, FACE[2] if y < 26 else FACE[1])
    # olhos grandes de alien (canto de dentro mais baixo) com brilho
    for side in (-1, 1):
        ex, ey = 15.5 + side * 5.4, 21.0
        ang = -side * 0.55
        for y in range(16, 27):
            for x in range(3, 29):
                dx, dy = x - ex, y - ey
                u = dx * math.cos(ang) + dy * math.sin(ang)
                v = -dx * math.sin(ang) + dy * math.cos(ang)
                d = (u / 4.3) ** 2 + (v / 2.8) ** 2
                if d <= 1:
                    put(x, y, EYE_D if d > 0.5 or v < 0 else (EYE_L if v > 1.1 else EYE_M))
        sx = int(round(ex - 1.5))
        put(sx, 19, W)
        put(sx + 1, 19, W)
        put(sx, 20, W)
    # boquinha pequena
    put(15, 25, (27, 27, 48))
    put(16, 25, (27, 27, 48))
    # antenas curvas com bolinhas
    for side in (-1, 1):
        pts = []
        for i in range(10):
            t = i / 9
            pts.append((int(round(15.5 + side * (4 + 6 * t - 2.2 * t * t))), int(round(12 - 9.5 * t))))
        for x, y in pts:
            if not px[x, y][3] or y < 11:
                put(x, y, OUT)
                put(x - side, y, B[3])
        bx, by = pts[-1][0] + side, pts[-1][1]
        for dy in range(-2, 3):
            for dx in range(-2, 3):
                d = dx * dx + dy * dy
                if d <= 4 and 0 <= bx + dx < 32 and 0 <= by + dy < 32:
                    put(bx + dx, by + dy, OUT if d >= 3 else (120, 240, 190))
        put(bx - 1, by - 1, W)
    return im


if __name__ == '__main__':
    im = alien()
    im.resize((256, 256), Image.NEAREST).save('/tmp/s_alien.png')
    json.dump({'s_alien': encode(im)}, open('/tmp/alien_art.json', 'w'))
    print('ok')
