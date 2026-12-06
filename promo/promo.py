# icone (512) e miniatura (1920x1080) da pagina do jogo, com os sprites do proprio jogo
import math, random
from PIL import Image, ImageDraw
from art import sprite, draw_text

OUT = "/mnt/user-data/outputs/promo"
import os; os.makedirs(OUT, exist_ok=True)
random.seed(7)

def put(canvas, key, cx, cy, scale, flip=False, shadow=True):
    sp = sprite(key)
    if flip: sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
    sp = sp.resize((sp.width * scale, sp.height * scale), Image.NEAREST)
    if shadow:
        d = ImageDraw.Draw(canvas)
        w = sp.width * 0.55
        d.ellipse([cx - w / 2, cy + sp.height * 0.42, cx + w / 2, cy + sp.height * 0.42 + sp.height * 0.12], fill=(0, 0, 0, 70))
    canvas.alpha_composite(sp, (int(cx - sp.width / 2), int(cy - sp.height / 2)))

def boom(canvas, cx, cy, r, col):
    # estouro em pixel: anel + faiscas em 8 direcoes
    d = ImageDraw.Draw(canvas)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col + (220,), width=2)
    for k in range(8):
        a = k / 8 * math.tau
        x1, y1 = cx + math.cos(a) * (r + 2), cy + math.sin(a) * (r + 2)
        x2, y2 = cx + math.cos(a) * (r + 6), cy + math.sin(a) * (r + 6)
        d.line([x1, y1, x2, y2], fill=(255, 255, 255, 255), width=1)

def shot(canvas, x1, y1, x2, y2, col, w):
    d = ImageDraw.Draw(canvas)
    d.line([x1, y1, x2, y2], fill=col[:3] + (120,), width=w * 2)
    d.line([x1, y1, x2, y2], fill=col, width=w)
    d.rectangle([x2 - w, y2 - w, x2 + w, y2 + w], fill=(255, 255, 255, 255))

def orb(canvas, x, y, col, s):
    d = ImageDraw.Draw(canvas)
    d.polygon([(x, y - s), (x + s, y), (x, y + s), (x - s, y)], fill=col)
    d.polygon([(x, y - s // 2), (x + s // 2, y), (x, y)], fill=(255, 255, 255, 230))

# ---------------- MINIATURA (pinta em 480x270 e amplia 4x) ----------------
W, H = 480, 270
bg = Image.new("RGBA", (W, H), (88, 168, 80, 255)); p = bg.load()
for y in range(H):
    for x in range(W):
        n = (x * 7 + y * 13 + (x // 6) * (y // 5)) % 17
        if n == 0: p[x, y] = (72, 150, 66, 255)
        elif n == 3: p[x, y] = (104, 184, 92, 255)
d = ImageDraw.Draw(bg)
for _ in range(40):  # tufos de grama
    x, y = random.randint(0, W), random.randint(0, H)
    d.point([(x, y), (x + 2, y), (x + 1, y - 1)], fill=(60, 128, 56, 255))
for _ in range(18):  # florzinhas
    x, y = random.randint(0, W), random.randint(0, H)
    d.point([(x, y)], fill=(255, 230, 120, 255)); d.point([(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)], fill=(255, 140, 180, 255))
# vinheta escura nas bordas
vig = Image.new("RGBA", (W, H)); vp = vig.load()
for y in range(H):
    for x in range(W):
        dd = math.hypot((x - W * 0.6) / W, (y - H * 0.58) / H)
        vp[x, y] = (10, 20, 30, int(max(0, min(200, (dd - 0.28) * 420))))
cx, cy = 300, 160
# horda em volta do slime
ring = [("normal_1", 0), ("normal_3", 0), ("fast_1", 0), ("tank_1", 0), ("archer", 0), ("bard", 0), ("skeleton", 0), ("cleric", 0), ("normal_1", 0), ("fast_1", 0), ("normal_3", 0), ("elite_1", 0), ("skeleton", 0), ("normal_1", 0)]
foes = []
for i, (k, _) in enumerate(ring):
    a = i / len(ring) * math.tau + 0.3
    r = 78 + (i % 3) * 18
    foes.append((k, cx + math.cos(a) * r * 1.35, cy + math.sin(a) * r * 0.85))
foes = [f for f in foes if not (f[1] < 250 and f[2] < 125)]  # nada embaixo do titulo
foes.sort(key=lambda f: f[2])
# tiros e explosoes primeiro (embaixo dos inimigos ficam bem)
COLS = [(90, 180, 255, 255), (255, 120, 60, 255), (255, 230, 90, 255), (190, 120, 255, 255)]
for i, (k, fx, fy) in enumerate(foes):
    if i % 2 == 0:
        shot(bg, cx, cy, fx + (cx - fx) * 0.25, fy + (cy - fy) * 0.25, COLS[i % 4], 3)
for (k, fx, fy) in foes:
    put(bg, k, fx, fy, 1, flip=fx > cx)
for i, (k, fx, fy) in enumerate(foes):
    if i % 3 == 1:
        boom(bg, fx + 10, fy - 14, 7, COLS[(i + 1) % 4][:3])
# boss gigante na direita
put(bg, "boss_king_1", 440, 196, 2, flip=True)
# orbes de XP
for _ in range(26):
    a = random.random() * math.tau; r = random.uniform(30, 150)
    orb(bg, cx + math.cos(a) * r * 1.3, cy + math.sin(a) * r * 0.8, random.choice([(90, 200, 255, 255), (120, 240, 120, 255), (255, 120, 200, 255)]), 3)
# o slime no meio (heroi)
glow = Image.new("RGBA", (W, H)); g = ImageDraw.Draw(glow)
for rr, a in ((46, 40), (36, 60), (26, 80)):
    g.ellipse([cx - rr, cy - rr * 0.9, cx + rr, cy + rr * 0.9], fill=(150, 220, 255, a))
bg.alpha_composite(glow)
put(bg, "s_agua", cx, cy, 2)
bg.alpha_composite(vig)
# fileira de slimes embaixo na esquerda
for i, k in enumerate(["s_fogo", "s_raio", "s_vazio", "s_supernova", "s_aurora", "s_arcanjo"]):
    put(bg, k, 26 + i * 30, 238 - (i % 2) * 6, 1)
big = bg.resize((W * 4, H * 4), Image.NEAREST)
# titulo em 1920x1080
draw_text(big, "SLIME", 70, 60, 26, (180, 255, 140), (60, 190, 90))
draw_text(big, "SURVIVOR!!!", 70, 270, 16, (255, 235, 120), (255, 150, 50))
draw_text(big, "31 SLIMES · BOSSES · COOP", 76, 430, 6, (255, 255, 255), (210, 220, 255))
big.convert("RGB").save(f"{OUT}/miniatura.png")

# ---------------- ICONE (128x128 ampliado 4x) ----------------
S = 128
ic = Image.new("RGBA", (S, S)); ip = ic.load()
for y in range(S):
    for x in range(S):
        a = math.atan2(y - 74, x - 64); dd = math.hypot(x - 64, y - 74) / 90
        ray = (int((a + math.pi) / math.tau * 16) % 2 == 0)
        base = (120, 70, 210) if ray else (90, 50, 170)
        ip[x, y] = tuple(int(base[i] * (1 - dd) + (30, 15, 60)[i] * dd) for i in range(3)) + (255,)
put(ic, "s_fogo", 24, 100, 1)
put(ic, "s_raio", 104, 100, 1)
cg = Image.new("RGBA", (S, S)); gg = ImageDraw.Draw(cg)
for rr, a in ((40, 50), (32, 70)):
    gg.ellipse([64 - rr, 84 - rr * 0.85, 64 + rr, 84 + rr * 0.85], fill=(150, 220, 255, a))
ic.alpha_composite(cg)
put(ic, "s_agua", 64, 84, 2)
for x, y in ((20, 60), (108, 56), (34, 40), (96, 36)):
    ImageDraw.Draw(ic).point([(x, y), (x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)], fill=(255, 255, 255, 255))
bigi = ic.resize((512, 512), Image.NEAREST)
draw_text(bigi, "SLIME", 40, 22, 15, (180, 255, 140), (60, 190, 90))
bigi.convert("RGB").save(f"{OUT}/icone.png")
print("ok")
