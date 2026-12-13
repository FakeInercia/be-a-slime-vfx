# 3 anuncios novos (1920x1080): A) Evolucoes  B) Secreto (Morte)  C) Codigos
import json, math, random, sys, os
sys.path.insert(0, '/home/claude/be-a-slime-vfx/promo')
os.chdir('/home/claude/be-a-slime-vfx/promo')
from PIL import Image, ImageDraw
import art as A
from art import DATA, FONT
from promo2 import rays, glow
import thumb3 as T
OUT = "/mnt/user-data/outputs/promo"
DATA.update(json.load(open('/home/claude/morte/new.json')))
FONT.update({
    'Ç': ["01111", "10000", "10000", "10000", "01111", "00100", "01000"],
    'Ã': ["01101", "10110", "01110", "10001", "11111", "10001", "10001"],
    'Õ': ["01101", "10110", "01110", "10001", "10001", "10001", "01110"],
    'Ê': ["00100", "01010", "11111", "10000", "11110", "10000", "11111"],
    'É': ["00010", "00100", "11111", "10000", "11110", "10000", "11111"],
    'Ó': ["00010", "00100", "01110", "10001", "10001", "10001", "01110"],
    'Á': ["00010", "00100", "01110", "10001", "11111", "10001", "10001"],
    ':': ["00000", "00100", "00100", "00000", "00100", "00100", "00000"],
    '.': ["00000", "00000", "00000", "00000", "00000", "00100", "00100"],
})
INK = (20, 10, 30, 255)
W, H = 480, 270


def tentacle(im, x, base, top, col, dark):
    d = ImageDraw.Draw(im)
    pts = []
    for y in range(base, top, -2):
        t = (base - y) / (base - top)
        cx = x + math.sin(t * 5) * 10 * t
        w = int(16 * (1 - t) + 3)
        pts.append((cx, y, w))
    for cx, y, w in pts:
        d.rectangle([cx - w - 2, y - 2, cx + w + 2, y + 1], fill=INK)
    for cx, y, w in pts:
        d.rectangle([cx - w, y - 1, cx + w, y], fill=col)
        d.rectangle([cx - w, y - 1, cx - w + max(1, w // 3), y], fill=dark)
    for cx, y, w in pts[3::5]:  # ventosas
        d.rectangle([cx + w // 3, y - 1, cx + w // 3 + 2, y + 1], fill=(255, 190, 220, 255))
    # buraco no chao
    d.ellipse([x - 30, base - 6, x + 30, base + 8], fill=(10, 20, 40, 255))


def star(im, cx, cy, r, col):
    d = ImageDraw.Draw(im)
    for rr, c in ((r + 3, INK), (r, col), (r * 0.55, (255, 255, 230, 255))):
        p = []
        for k in range(10):
            a = k / 10 * math.tau - math.pi / 2
            q = rr if k % 2 == 0 else rr * 0.45
            p.append((cx + math.cos(a) * q, cy + math.sin(a) * q))
        d.polygon(p, fill=c)


def ring(im, cx, cy, r, col):
    d = ImageDraw.Draw(im)
    d.ellipse([cx - r, cy - r * 0.45, cx + r, cy + r * 0.45], outline=col, width=2)


# ---------------- A) EVOLUCOES ----------------
random.seed(7)
im = rays(W, H, 240, 160, (150, 40, 120), (110, 25, 95), (22, 6, 30), 30)
glow(im, 240, 160, 170, (255, 90, 200))
T.sparks(im, 140, (0, 0, W - 1, H - 1), [(255, 200, 240, 255), (255, 255, 255, 255), (255, 120, 210, 255)])
# esquerda: kraken + tentaculo gigante
tentacle(im, 70, 236, 92, (150, 70, 190, 255), (95, 40, 130, 255))
T.put(im, "s_kraken" if "s_kraken" in DATA else "s_agua", 140, 214, 2)
# centro: supernova virando estrela
glow(im, 240, 150, 70, (255, 240, 150))
for r in (70, 56, 42):
    ring(im, 240, 196, r, (255, 230, 140, 200))
star(im, 240, 140, 44, (255, 210, 70, 255))
T.put(im, "s_supernova", 240, 142, 2, shadow=False)
# direita: terra na bola gigante
d = ImageDraw.Draw(im)
bx, by, br = 392, 178, 40
d.ellipse([bx - br - 2, by - br - 2, bx + br + 2, by + br + 2], fill=INK)
d.ellipse([bx - br, by - br, bx + br, by + br], fill=(150, 118, 82, 255))
d.ellipse([bx - br + 6, by - br + 6, bx + 8, by + 4], fill=(205, 176, 132, 255))
for k in range(9):
    a = k * 0.7
    d.rectangle([bx + math.cos(a) * 22 - 3, by + math.sin(a) * 22 - 3, bx + math.cos(a) * 22 + 3, by + math.sin(a) * 22 + 3], fill=(98, 74, 52, 255))
for k in range(0):  # rastro de poeira
    d.ellipse([bx + 44 + k * 14, by + 22 - k * 3, bx + 56 + k * 16, by + 34 - k * 3], fill=(200, 170, 120, 180 - k * 40))
T.put(im, "s_terra", bx, by - br - 4, 2)
big = im.resize((W * 4, H * 4), Image.NEAREST)
T.title(big, "SEU SLIME EVOLUI!", 26, 14, (255, 250, 210), (255, 110, 210))
T.tag(big, "36 SLIMES · 108 EVOLUÇÕES", 960, 196, 7, (255, 80, 190, 255), (255, 255, 255, 255))
T.tag(big, "KRAKEN", 92 * 4, 246 * 4, 5, (95, 40, 130, 255), (240, 210, 255, 255))
T.tag(big, "SUPERNOVA", 960, 246 * 4, 5, (190, 120, 20, 255), (255, 245, 200, 255))
T.tag(big, "TERRA", 392 * 4, 246 * 4, 5, (110, 80, 50, 255), (255, 235, 200, 255))
big.convert("RGB").save(f"{OUT}/anuncio_A_evolucoes.png")

# ---------------- B) SECRETO ----------------
random.seed(13)
im = rays(W, H, 240, 150, (40, 8, 14), (28, 4, 10), (6, 2, 8), 22)
glow(im, 240, 150, 120, (140, 20, 40))
T.sparks(im, 70, (0, 0, W - 1, H - 1), [(200, 30, 50, 255), (90, 10, 20, 255), (255, 255, 255, 255)])
# almas flutuando
d = ImageDraw.Draw(im)
for _ in range(10):
    x, y = random.randint(20, 460), random.randint(60, 250)
    if abs(x - 240) < 90:
        continue
    d.ellipse([x - 5, y - 6, x + 5, y + 4], fill=(170, 220, 255, 120))
    d.rectangle([x - 3, y + 4, x + 3, y + 10], fill=(170, 220, 255, 70))
T.put(im, "s_morte", 240, 160, 5, tint=(6, 3, 10, 255))
d = ImageDraw.Draw(im)
sp = A.sprite("s_morte")
# olhos vermelhos brilhando na sombra
for ex in (222, 250):
    glow(im, ex + 4, 150, 14, (255, 40, 60))
    d.rectangle([ex, 148, ex + 8, 152], fill=(255, 50, 70, 255))
big = im.resize((W * 4, H * 4), Image.NEAREST)
T.title(big, "VOCE TEM CORAGEM?", 30, 13, (255, 230, 230), (220, 30, 60))
T.tag(big, "RARIDADE SECRETO", 960, 900, 8, (20, 4, 8, 255), (230, 40, 70, 255))
T.tag(big, "0,000005%", 960, 1000, 6, (120, 10, 30, 255), (255, 220, 220, 255))
big.convert("RGB").save(f"{OUT}/anuncio_B_secreto.png")

# ---------------- C) CODIGOS ----------------
random.seed(21)
im = rays(W, H, 240, 150, (40, 130, 90), (25, 95, 65), (6, 26, 20), 28)
glow(im, 240, 150, 140, (255, 220, 90))
T.sparks(im, 120, (0, 0, W - 1, H - 1), [(255, 230, 120, 255), (255, 255, 255, 255), (150, 230, 255, 255)])
# chuva de moedas e diamantes
for _ in range(26):
    x, y = random.randint(10, 470), random.randint(40, 250)
    if 150 < x < 330 and 80 < y < 200:
        continue
    T.put(im, random.choice(("r_moeda", "r_moeda", "r_diamante")), x, y, 1, shadow=False)
T.put(im, "r_moeda", 180, 150, 4)
T.put(im, "r_diamante", 300, 150, 4)
T.put(im, "s_reidourado" if "s_reidourado" in DATA else "s_fogo", 240, 178, 2)
big = im.resize((W * 4, H * 4), Image.NEAREST)
T.title(big, "CODIGOS GRATIS!", 26, 14, (255, 250, 200), (255, 170, 40))
T.tag(big, "UPDATE1", 480, 260, 10, (255, 200, 40, 255), (40, 20, 5, 255))
T.tag(big, "XEREX", 1440, 260, 10, (255, 200, 40, 255), (40, 20, 5, 255))
T.tag(big, "2000 MOEDAS + 1500 DIAMANTES", 960, 930, 6, (20, 70, 50, 255), (255, 255, 255, 255))
T.tag(big, "CADA CODIGO", 960, 1010, 4, (10, 40, 30, 255), (170, 255, 210, 255))
big.convert("RGB").save(f"{OUT}/anuncio_C_codigos.png")
print("ok")
