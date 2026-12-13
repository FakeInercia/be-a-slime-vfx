# imagem promocional da UPDATE 1 (1920x1080): Evolucao no centro, Maestria e Cartas Novas dos lados, Secreto em sombra
import json, math, random, sys
sys.path.insert(0, '/home/claude/be-a-slime-vfx/promo')
from PIL import Image, ImageDraw
import art as A
from art import DATA, FONT
from promo2 import rays, glow
import thumb3 as T  # (reaproveita put / title / tag / sparks e as letras extras)
OUT = "/mnt/user-data/outputs/promo"
DATA.update({k: v for k, v in json.load(open('/home/claude/morte/new.json')).items()})
FONT.update({
    'Ç': ["01111", "10000", "10000", "10000", "01111", "00100", "01000"],
    'Ã': ["01101", "10110", "01110", "10001", "11111", "10001", "10001"],
    'Í': ["00010", "00100", "01110", "00100", "00100", "00100", "01110"],
    '★': ["00100", "00100", "11111", "01110", "01010", "10001", "00000"],
})
INK = (20, 10, 30, 255)
W, H = 480, 270
random.seed(41)

im = rays(W, H, 240, 150, (150, 40, 120), (110, 25, 95), (22, 6, 30), 28)
glow(im, 240, 150, 150, (255, 90, 200))
T.sparks(im, 120, (0, 0, W - 1, H - 1), [(255, 200, 240, 255), (255, 255, 255, 255), (255, 120, 210, 255)])

def card(cx, cy, w, h, col, inner=(30, 18, 44, 255)):
    d = ImageDraw.Draw(im)
    x0, y0 = cx - w // 2, cy - h // 2
    d.rectangle([x0 - 2, y0 - 2, x0 + w + 1, y0 + h + 1], fill=INK)
    d.rectangle([x0, y0, x0 + w - 1, y0 + h - 1], fill=col)
    d.rectangle([x0 + 4, y0 + 4, x0 + w - 5, y0 + h - 5], fill=inner)
    lite = tuple(min(255, c + 70) for c in col[:3]) + (255,)
    for i in range(4):  # cantos em degrau
        d.rectangle([x0 + 4, y0 + 4 + i, x0 + 4 + (3 - i), y0 + 4 + i], fill=lite)
        d.rectangle([x0 + w - 5 - (3 - i), y0 + 4 + i, x0 + w - 5, y0 + 4 + i], fill=lite)
    # gosma pingando no topo
    d.rectangle([x0 + 4, y0 + 4, x0 + w - 5, y0 + 6], fill=lite)
    for k in range(5):
        x = x0 + 10 + k * (w - 20) // 4
        d.rectangle([x, y0 + 7, x + 1, y0 + 9 + (k % 3)], fill=lite)
    return x0, y0

# esquerda: MAESTRIA (dourada)
GOLDC = (255, 200, 60, 255)
x0, y0 = card(92, 160, 96, 118, GOLDC)
glow(im, 92, 150, 40, (255, 220, 120))
T.put(im, "s_arcanjo", 92, 150, 2)
# direita: CARTAS NOVAS (azul) com 3 cartinhas
BLUEC = (90, 170, 255, 255)
card(388, 160, 96, 118, BLUEC)
d = ImageDraw.Draw(im)
for k, (dx, rot_col) in enumerate(((-22, (255, 205, 80)), (0, (240, 70, 80)), (22, (175, 95, 240)))):
    cx, cy = 388 + dx, 152 - (6 if k == 1 else 0)
    d.rectangle([cx - 12, cy - 17, cx + 12, cy + 17], fill=INK)
    d.rectangle([cx - 10, cy - 15, cx + 10, cy + 15], fill=rot_col + (255,))
    d.rectangle([cx - 7, cy - 12, cx + 7, cy + 2], fill=(30, 18, 44, 255))
    d.rectangle([cx - 7, cy + 5, cx + 7, cy + 12], fill=(30, 18, 44, 255))
for k, key in enumerate(("s_raio", "s_fogo", "s_vazio")):
    sp = A.sprite(key).resize((14, 14), Image.NEAREST)
    im.alpha_composite(sp, (388 + (k - 1) * 22 - 7, 141 - (6 if k == 1 else 0)))
# centro: EVOLUCAO (rosa, maior e na frente)
PINK = (255, 80, 190, 255)
glow(im, 240, 140, 90, (255, 120, 220))
card(240, 150, 128, 162, PINK)
glow(im, 240, 132, 52, (255, 200, 240))
# asinhas rosas atras do slime
for side in (-1, 1):
    pts = [(240 + side * 30, 128), (240 + side * 58, 104), (240 + side * 62, 120), (240 + side * 52, 136), (240 + side * 34, 140)]
    d.polygon([(x, y) for x, y in pts], fill=(255, 220, 245, 255), outline=INK)
T.put(im, "s_fogo", 240, 132, 3)
# Secreto: sombra no canto
T.put(im, "s_morte", 452, 245, 2, tint=(8, 4, 14, 255))
d = ImageDraw.Draw(im)
for ex in (446, 457):
    d.rectangle([ex, 245, ex + 2, 246], fill=(255, 40, 60, 255))

big = im.resize((W * 4, H * 4), Image.NEAREST)
T.title(big, "UPDATE 1", 22, 22, (255, 250, 200), (255, 120, 210))
# rotulos das cartas
T.tag(big, "EVOLUÇÃO", 240 * 4, 182 * 4, 7, (255, 80, 190, 255), (255, 255, 255, 255))
T.tag(big, "LV 20", 240 * 4, 206 * 4, 5, (90, 20, 70, 255), (255, 200, 240, 255))
T.tag(big, "MAESTRIA", 92 * 4, 196 * 4, 5, (200, 140, 20, 255), (255, 250, 210, 255))
T.tag(big, "★★★★★", 92 * 4, 178 * 4, 5, (60, 40, 10, 255), (255, 220, 90, 255))
T.tag(big, "CARTAS NOVAS", 388 * 4, 196 * 4, 4, (40, 90, 200, 255), (230, 245, 255, 255))
T.tag(big, "FIXA + %", 388 * 4, 178 * 4, 4, (20, 40, 90, 255), (150, 220, 255, 255))
T.tag(big, "SECRETO ???", 452 * 4 - 70, 257 * 4, 4, (10, 6, 16, 255), (220, 40, 70, 255))
big.convert("RGB").save(f"{OUT}/update1_promo.png")
print("ok")
