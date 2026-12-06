# miniaturas extras (pagina do jogo e anuncios, 1920x1080) + banner da comunidade
import math, random
from PIL import Image, ImageDraw
from art import sprite, draw_text, text_mask, DATA
from promo import put
OUT = "/mnt/user-data/outputs/promo"

def rays(W, H, cx, cy, c1, c2, dark, n=24):
    im = Image.new("RGBA", (W, H)); p = im.load()
    for y in range(H):
        for x in range(W):
            a = math.atan2(y - cy, x - cx); dd = min(1, math.hypot((x - cx) / 1.5, y - cy) / (W * 0.55))
            base = c1 if int((a + math.pi) / math.tau * n) % 2 == 0 else c2
            p[x, y] = tuple(int(base[i] * (1 - dd) + dark[i] * dd) for i in range(3)) + (255,)
    d = ImageDraw.Draw(im)
    for _ in range(W // 12):
        x, y = random.randint(0, W), random.randint(0, H)
        d.point([(x, y), (x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)], fill=(255, 255, 255, random.choice([120, 200, 255])))
    return im

def glow(im, cx, cy, r, col):
    g = Image.new("RGBA", im.size); d = ImageDraw.Draw(g)
    for rr, a in ((r, 40), (r * 0.8, 60), (r * 0.6, 80)):
        d.ellipse([cx - rr, cy - rr * 0.9, cx + rr, cy + rr * 0.9], fill=col + (a,))
    im.alpha_composite(g)

def title(big, txt, y, scale, top, bot, x=None):
    w = text_mask(txt).width * scale
    draw_text(big, txt, (big.width - w) // 2 if x is None else x, y, scale, top, bot)

W, H = 480, 270
GREEN = ((180, 255, 140), (60, 190, 90)); GOLD = ((255, 245, 160), (255, 170, 40)); RED = ((255, 200, 160), (255, 80, 70)); BLUE = ((200, 240, 255), (90, 170, 255))

# 2) COLECAO: Arcanjo divino no meio com os raros em volta
random.seed(11)
im = rays(W, H, 240, 170, (255, 200, 80), (230, 150, 40), (60, 30, 10))
glow(im, 240, 170, 80, (255, 250, 200))
ring = ["s_supernova", "s_buraconegro", "s_aurora", "s_multiverso", "s_tempo", "s_glitch", "s_invocador", "s_dragao", "s_vazio", "s_estelar"]
for i, k in enumerate(ring):
    a = math.pi * 0.9 + i / (len(ring) - 1) * math.pi * 1.2
    put(im, k, 240 + math.cos(a) * 190, 185 + math.sin(a) * 95, 2 if i % 3 == 0 else 1, shadow=False)
put(im, "s_arcanjo", 240, 165, 4)
big = im.resize((W * 4, H * 4), Image.NEAREST)
title(big, "31 SLIMES", 40, 18, *GOLD)
title(big, "PRA COLECIONAR!", 920, 9, (255, 255, 255), (220, 220, 255))
big.convert("RGB").save(f"{OUT}/miniatura2_colecao.png")

# 3) BOSS: Rei Paladino gigante contra o slime
random.seed(12)
im = rays(W, H, 330, 150, (200, 60, 70), (150, 35, 50), (40, 8, 15))
glow(im, 340, 150, 90, (255, 180, 120))
put(im, "boss_king_1", 340, 150, 4, flip=True)
for i, k in enumerate(["normal_1", "skeleton", "archer", "tank_1"]):
    put(im, k, 430 + (i % 2) * 22, 70 + i * 50, 1, flip=True)
glow(im, 110, 180, 50, (150, 220, 255))
put(im, "s_fogo", 110, 180, 3)
for i in range(6):
    d = ImageDraw.Draw(im)
    y = 170 + (i - 2.5) * 8
    d.line([150, y, 255, y - 10 + i * 3], fill=(255, 150, 60, 255), width=2)
big = im.resize((W * 4, H * 4), Image.NEAREST)
title(big, "DERROTE", 40, 16, *RED, x=60)
title(big, "OS BOSSES!", 180, 16, *GOLD, x=60)
big.convert("RGB").save(f"{OUT}/miniatura3_boss.png")

# 4) COOP: 4 slimes juntos contra a horda
random.seed(13)
im = rays(W, H, 240, 175, (70, 130, 230), (50, 95, 190), (10, 20, 50))
foes = ["normal_1", "fast_1", "tank_1", "archer", "bard", "skeleton", "cleric", "normal_3", "elite_1", "normal_1"]
for i, k in enumerate(foes):
    side = -1 if i % 2 == 0 else 1
    put(im, k, 240 + side * (150 + (i // 2) * 20), 120 + (i // 2) * 28, 1, flip=side > 0)
glow(im, 240, 180, 110, (190, 230, 255))
for k, x, y in (("s_agua", 165, 185), ("s_fogo", 215, 165), ("s_raio", 265, 165), ("s_planta", 315, 185)):
    put(im, k, x, y, 2)
big = im.resize((W * 4, H * 4), Image.NEAREST)
title(big, "JOGUE COM", 40, 15, *BLUE)
title(big, "4 AMIGOS!", 180, 15, *GREEN)
big.convert("RGB").save(f"{OUT}/miniatura4_coop.png")

# BANNER DA COMUNIDADE (1920x1080, o importante fica no meio)
random.seed(14)
im = rays(W, H, 240, 150, (120, 70, 210), (90, 50, 170), (25, 12, 50), 30)
line = [k for k in sorted(DATA) if k.startswith("s_") and k not in ("s_agua", "s_reidourado")]
for i, k in enumerate(line):
    x = 12 + i * (456 / (len(line) - 1))
    put(im, k, x, 214 + (i % 2) * 14, 1)
glow(im, 240, 140, 60, (150, 220, 255))
put(im, "s_agua", 240, 132, 3)
put(im, "s_fogo", 170, 150, 2)
put(im, "s_raio", 310, 150, 2)
big = im.resize((W * 4, H * 4), Image.NEAREST)
title(big, "SLIME SURVIVOR!!!", 40, 14, *GREEN)
title(big, "COMUNIDADE OFICIAL", 190, 6, (255, 255, 255), (220, 220, 255))
big.convert("RGB").save(f"{OUT}/banner_comunidade.png")
print("ok")
