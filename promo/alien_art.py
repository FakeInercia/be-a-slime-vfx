# Slime Alien (s_alien) desenhado igual a arte de referencia: domo arredondado indigo brilhante,
# olhos grandes de alien inclinados, antenas curvas com bolinhas
import json, math, sys
sys.path.insert(0, '/home/claude/be-a-slime-vfx/promo')
from PIL import Image
from espelho_art import encode

OUT = (20, 12, 44)
B = [(32, 20, 78), (46, 30, 106), (60, 42, 138), (76, 58, 168), (98, 82, 198), (128, 114, 224), (186, 176, 246)]
EYE_D, EYE_M, EYE_L = (16, 8, 32), (40, 18, 66), (74, 36, 110)
W = (255, 255, 255)


def alien():
    im = Image.new('RGBA', (32, 32), (0, 0, 0, 0))
    px = im.load()
    put = lambda x, y, c: px.__setitem__((x, y), c + (255,))
    cx, cy, rx, ry = 15.5, 19.0, 13.6, 10.6
    inside = lambda x, y: (abs((x - cx) / rx) ** 2.6 + abs((y - cy) / ry) ** 2.6) <= 1 and y <= 29
    for y in range(32):
        for x in range(32):
            if inside(x, y):
                edge = not (inside(x - 1, y) and inside(x + 1, y) and inside(x, y - 1) and inside(x, y + 1))
                if edge or y == 29:
                    put(x, y, OUT)
                    continue
                l = -0.55 * (x - cx) / rx - 0.8 * (y - cy) / ry
                t = 3 + (l > 0.25) + (l > 0.6) - (l < -0.2) - (l < -0.55)
                if y >= 27:
                    t = min(t, 1)
                put(x, y, B[max(0, min(5, t))])
    # luz na borda esquerda e brilho grande em cima
    for y in range(13, 26):
        for x in range(2, 6):
            if px[x, y][3] and px[x - 1, y][:3] == OUT:
                put(x, y, B[4])
                break
    for x, y in ((7, 12), (8, 12), (9, 12), (7, 13), (8, 13), (10, 11)):
        put(x, y, B[6])
    put(7, 11, W)
    # pontinhos brilhando no corpo
    for x, y in ((18, 14), (19, 13), (25, 21), (6, 24), (21, 26)):
        put(x, y, B[5])
    # olhos grandes de alien (canto de dentro mais baixo), com brilho
    for side in (-1, 1):
        ex, ey = 15.5 + side * 5.8, 21.0
        ang = -side * 0.55
        for y in range(15, 27):
            for x in range(3, 29):
                dx, dy = x - ex, y - ey
                u = dx * math.cos(ang) + dy * math.sin(ang)
                v = -dx * math.sin(ang) + dy * math.cos(ang)
                d = (u / 4.7) ** 2 + (v / 3.0) ** 2
                if d <= 1:
                    c = EYE_D if d > 0.5 or v < 0 else (EYE_L if v > 1.2 else EYE_M)
                    put(x, y, c)
        sx = int(round(ex - 1.5))
        put(sx, 19, W)
        put(sx + 1, 19, W)
        put(sx, 20, W)
        put(sx + 1, 20, (210, 200, 255))
    # antenas curvas com bolinhas
    for side in (-1, 1):
        pts = []
        for i in range(10):
            t = i / 9
            x = 15.5 + side * (5 + 6 * t - 2.5 * t * t)
            y = 10 - 8 * t
            pts.append((int(round(x)), int(round(y))))
        for x, y in pts:
            put(x, y, OUT)
            put(x - side, y, B[2])
        bx, by = pts[-1][0] + side, pts[-1][1]
        for dy in range(-2, 3):
            for dx in range(-2, 3):
                d = dx * dx + dy * dy
                if d <= 4 and 0 <= bx + dx < 32 and 0 <= by + dy < 32:
                    put(bx + dx, by + dy, OUT if d >= 3 else B[4])
        put(bx - 1, by - 1, B[6])
    return im


if __name__ == '__main__':
    im = alien()
    im.resize((256, 256), Image.NEAREST).save('/tmp/s_alien.png')
    json.dump({'s_alien': encode(im)}, open('/tmp/alien_art.json', 'w'))
    print('ok')
