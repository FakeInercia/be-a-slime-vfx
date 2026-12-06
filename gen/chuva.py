# Tempestade de Gotas (reliquia): gota de veneno caindo (4 quadros) + respingo de chuva (9 quadros), 64x64
import sys, math, random
sys.path.insert(0, 'gen')
import numpy as np
from PIL import Image
from vfx import rgba, up, outline
from elementos import splash, P
L = 32; C = L / 2
YY, XX = np.mgrid[0:L, 0:L] + 0.5
W, LI, M, D, K = rgba('f4ffd8'), rgba('b6f04a'), rgba('6cc22a'), rgba('2f6e14'), rgba('183a0a')
def drop(f):
    a = np.zeros((L, L, 4), np.uint8)
    # rastro de queda (linhas verticais)
    for k, x in enumerate((C - 3, C, C + 3)):
        top = 2 + ((f * 3 + k * 4) % 6)
        for y in range(int(top), 14):
            if (y + f) % 3 != 0:
                a[y, int(x)] = (182, 240, 74, 120 + (y * 8))
    # gota (bolinha com ponta em cima)
    cy = 22
    for y in range(L):
        for x in range(L):
            dx, dy = x + 0.5 - C, y + 0.5 - cy
            r = 5.2 if dy > 0 else 5.2 * max(0, 1 + dy / 9)  # afina pra cima
            if math.hypot(dx, max(dy, 0)) < 5.2 and abs(dx) < r:
                a[y, x] = M
                if abs(dx) < r * 0.55 and dy < 2: a[y, x] = LI
    a[int(cy - 1), int(C - 2)] = W; a[int(cy), int(C - 2)] = W; a[int(cy - 2), int(C - 1)] = W
    # bolhinhas de veneno saindo
    rnd = random.Random(f)
    for _ in range(2):
        x, y = C + rnd.uniform(-7, 7), cy - rnd.uniform(8, 14)
        a[int(y), int(x)] = LI
    return up(Image.fromarray(outline(a, K)))
drops = [drop(f) for f in range(4)]
sp = splash(P('f4ffd8', 'b6f04a', '5fae22', '1f4a0c'), seed=7)
sheet = Image.new('RGBA', (576, 128), (0, 0, 0, 0))
for i, im in enumerate(drops): sheet.paste(im, (i * 64, 0))
for i, im in enumerate(sp): sheet.paste(im, (i * 64, 64))
sheet.save('out/chuva.png')
big = Image.new('RGBA', (1152, 260), (40, 34, 56, 255)); big.alpha_composite(sheet.resize((1152, 256), Image.NEAREST), (0, 2))
big.save('/tmp/claude-0/-home-claude/fae65299-542b-5b28-a6e5-7a88c984b19f/scratchpad/chuva.png')
print('ok')
