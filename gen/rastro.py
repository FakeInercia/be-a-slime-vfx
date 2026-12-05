# Rastro da tsunami (visto de cima): espuma na frente, agua no meio, some pontilhando atras
import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import sys; sys.path.insert(0, 'gen')
def rgba(h, a=255): h = h.lstrip('#'); return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)
NAVY, BLUE, MID, LIGHT, FOAM = rgba('1d3484'), rgba('2f5cc0'), rgba('4f8be0'), rgba('a6d2f6'), rgba('f6fbff')
W, H = 48, 48
rnd = random.Random(5)
a = np.zeros((H, W, 4), np.uint8)
for x in range(W):
    edge = 5 + 2 * math.sin(x / 3.1) + rnd.random() * 1.5         # espuma recortada na frente (topo)
    fade0 = 30 + 4 * math.sin(x / 5 + 1) + rnd.random() * 3      # onde comeca a sumir
    for y in range(H):
        if y < edge - 3: continue
        if y < edge: col = FOAM if (x + y) % 3 else LIGHT
        elif y < edge + 3: col = LIGHT if (x + y) % 2 else FOAM
        elif y < 14: col = MID
        elif y < fade0: col = BLUE
        else:
            k = (y - fade0) / (H - fade0)
            if rnd.random() < k * 1.2: continue                   # pontilhado sumindo
            col = NAVY if rnd.random() < 0.5 else BLUE
        a[y, x] = col
# listras de espuma no meio da agua
for k in range(9):
    y = 12 + rnd.randint(0, 20); x0 = rnd.randint(0, W - 8); ln = rnd.randint(3, 7)
    for i in range(ln):
        if a[y, x0 + i, 3]: a[y, x0 + i] = LIGHT if i not in (0, ln - 1) else MID
# bolinhas de espuma
for k in range(14):
    x, y = rnd.randrange(W), rnd.randint(8, 34)
    if a[y, x, 3]: a[y, x] = FOAM
img = Image.fromarray(a).resize((W * 2, H * 2), Image.NEAREST)
img.save('out/rastro.png')
# previa de cima/angulada: rastro + 3 ondas na frente
waves = Image.open('out/tsunami3.png')
font = ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf', 16)
gif = []
for t in range(26):
    cv = Image.new('RGBA', (760, 360), (58, 120, 70, 255)); d = ImageDraw.Draw(cv)
    for gx in range(0, 760, 16):
        for gy in range(0, 360, 16):
            if (gx * 7 + gy * 3) % 5 == 0: d.rectangle((gx, gy, gx + 3, gy + 3), fill=(78, 150, 86))
    y = 360 - t * 12   # onda subindo na tela (andando pra longe da camera)
    tr = img.resize((720, 200), Image.NEAREST)
    cv.alpha_composite(tr, (20, y + 70)) if y + 70 < 360 else None
    for k in range(3):
        fr = waves.crop((((t + k) % 4) * 128, 0, ((t + k) % 4) * 128 + 128, 96)).resize((256, 192), Image.NEAREST)
        cv.alpha_composite(fr, (10 + k * 240, y - 110 + (k % 2) * 6))
    d.text((12, 8), 'Tsunami nova + rastro (prévia)', font=font, fill=(255, 255, 255))
    gif.append(cv.convert('P', palette=Image.ADAPTIVE, colors=255))
gif[0].save('out/previa_tsunami4.gif', save_all=True, append_images=gif[1:], duration=90, loop=0, disposal=2)
gif[12].convert('RGB').save('/tmp/claude-0/-home-claude/fae65299-542b-5b28-a6e5-7a88c984b19f/scratchpad/ts4.png')
print('ok')
