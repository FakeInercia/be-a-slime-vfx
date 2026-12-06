# miniatura v2: no estilo do icone (fundo roxo com raios, slime gigante no centro,
# todos os slimes em arco atras e a horda chegando pelos lados)
import math, random
from PIL import Image, ImageDraw
from art import sprite, draw_text, text_mask
from promo import put
random.seed(3)
W, H = 480, 270
bg = Image.new("RGBA", (W, H)); p = bg.load()
CX, CY = 240, 168
for y in range(H):
    for x in range(W):
        a = math.atan2(y - CY, x - CX); dd = min(1, math.hypot((x - CX) / 1.5, y - CY) / 260)
        ray = int((a + math.pi) / math.tau * 24) % 2 == 0
        base = (120, 70, 210) if ray else (90, 50, 170)
        p[x, y] = tuple(int(base[i] * (1 - dd) + (25, 12, 50)[i] * dd) for i in range(3)) + (255,)
d = ImageDraw.Draw(bg)
for _ in range(40):
    x, y = random.randint(0, W), random.randint(0, H)
    d.point([(x, y), (x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)], fill=(255, 255, 255, random.choice([120, 200, 255])))
# todos os slimes em arco atras
slimes = [k for k in sorted(__import__("art").DATA) if k.startswith("s_") and k not in ("s_agua", "s_reidourado")]
n = len(slimes)
for i, k in enumerate(slimes):
    a = math.pi + (i + 0.5) / n * math.pi
    r = 150 if i % 2 == 0 else 120
    put(bg, k, CX + math.cos(a) * r * 1.45, CY + 10 + math.sin(a) * r * 0.62, 1, shadow=False)
# horda chegando dos lados, embaixo
foes = ["normal_1", "fast_1", "archer", "tank_1", "skeleton", "bard", "cleric", "normal_3"]
for i, k in enumerate(foes):
    side = -1 if i % 2 == 0 else 1
    put(bg, k, CX + side * (150 + (i // 2) * 26), 236 - (i // 2) % 2 * 10, 1, flip=side > 0)
put(bg, "boss_king_1", 440, 200, 1, flip=True)
put(bg, "boss_queen_1", 40, 200, 1)
# brilho + slime gigante
gl = Image.new("RGBA", (W, H)); g = ImageDraw.Draw(gl)
for rr, a in ((70, 40), (56, 60), (42, 80)):
    g.ellipse([CX - rr, CY - rr * 0.9, CX + rr, CY + rr * 0.9], fill=(150, 220, 255, a))
bg.alpha_composite(gl)
put(bg, "s_fogo", CX - 74, CY + 30, 2)
put(bg, "s_raio", CX + 74, CY + 30, 2)
put(bg, "s_agua", CX, CY + 10, 4)
big = bg.resize((W * 4, H * 4), Image.NEAREST)
def center(txt, y, scale, top, bot):
    w = (text_mask(txt).width) * scale
    draw_text(big, txt, (W * 4 - w) // 2, y, scale, top, bot)
center("SLIME SURVIVOR!!!", 50, 15, (180, 255, 140), (60, 190, 90))
big.convert("RGB").save("/mnt/user-data/outputs/promo/miniatura.png")
print(n)
