# miniaturas novas (1920x1080) pensadas pra clique: 1 ideia, 1 personagem grande, 2-3 palavras
#   A) evolucao   LV 1 -> LV 999 (slime fraquinho vira divino gigante)
#   B) horda      1 SLIME VS 1000
#   C) segredo    divino novo em sombra com "???"
import json, math, random, sys
sys.path.insert(0, '/home/claude/be-a-slime-vfx/promo')
from PIL import Image, ImageDraw
import art as A
from art import sprite, FONT, DATA
from promo2 import rays, glow
OUT = "/mnt/user-data/outputs/promo"

# letras que faltavam na fonte
FONT.update({
    '0': ["01110", "10011", "10101", "10101", "11001", "10001", "01110"],
    '2': ["01110", "10001", "00001", "00110", "01000", "10000", "11111"],
    '5': ["11111", "10000", "11110", "00001", "00001", "10001", "01110"],
    '6': ["01110", "10000", "10000", "11110", "10001", "10001", "01110"],
    '7': ["11111", "00001", "00010", "00100", "01000", "01000", "01000"],
    '8': ["01110", "10001", "10001", "01110", "10001", "10001", "01110"],
    '9': ["01110", "10001", "10001", "01111", "00001", "00001", "01110"],
    '?': ["01110", "10001", "00001", "00110", "00100", "00000", "00100"],
    '%': ["11001", "11010", "00010", "00100", "01000", "01011", "10011"],
    ',': ["00", "00", "00", "00", "00", "01", "10"],
    'Z': ["11111", "00001", "00010", "00100", "01000", "10000", "11111"],
    'Q': ["01110", "10001", "10001", "10001", "10101", "10010", "01101"],
})

# sprites dos divinos novos (ficam em outro arquivo)
from art import CH
NEW = json.load(open('/home/claude/be-a-slime-vfx/divinos/divinos_art.json'))
DATA.update({k: v for k, v in NEW.items() if k.startswith('s_')})

def put(canvas, key, cx, cy, scale, flip=False, shadow=True, tint=None):
    sp = sprite(key)
    if flip:
        sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
    if tint:
        px = sp.load()
        for y in range(sp.height):
            for x in range(sp.width):
                if px[x, y][3]:
                    px[x, y] = tint
    sp = sp.resize((sp.width * scale, sp.height * scale), Image.NEAREST)
    if shadow:
        d = ImageDraw.Draw(canvas)
        w = sp.width * 0.6
        d.ellipse([cx - w / 2, cy + sp.height * 0.40, cx + w / 2, cy + sp.height * 0.40 + sp.height * 0.12], fill=(0, 0, 0, 80))
    canvas.alpha_composite(sp, (int(cx - sp.width / 2), int(cy - sp.height / 2)))
    return sp

def title(big, txt, y, scale, top, bot, x=None, outline=(20, 10, 30, 255)):
    w = A.text_mask(txt).width * scale
    A.draw_text(big, txt, (big.width - w) // 2 if x is None else x, y, scale, top, bot, outline=outline, shadow=scale // 2)
    return w

def sparks(im, n, box, cols):
    d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = box
    for _ in range(n):
        x, y = random.randint(x0, x1), random.randint(y0, y1)
        c = random.choice(cols)
        d.point([(x, y), (x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)], fill=c)

def boom(im, cx, cy, r, col):
    d = ImageDraw.Draw(im)
    d.ellipse([cx - r, cy - r * 0.8, cx + r, cy + r * 0.8], fill=col + (90,))
    d.ellipse([cx - r * 0.6, cy - r * 0.5, cx + r * 0.6, cy + r * 0.5], fill=(255, 240, 200, 200))
    for k in range(8):
        a = k / 8 * math.tau + 0.3
        d.line([cx + math.cos(a) * r, cy + math.sin(a) * r * 0.8, cx + math.cos(a) * (r + 6), cy + math.sin(a) * (r + 6) * 0.8], fill=(255, 255, 255, 255), width=1)

def arrow(im, x1, x2, y, col):
    d = ImageDraw.Draw(im)
    d.rectangle([x1, y - 5, x2 - 12, y + 5], fill=(20, 10, 30, 255))
    d.polygon([(x2 - 14, y - 14), (x2 + 2, y), (x2 - 14, y + 14)], fill=(20, 10, 30, 255))
    d.rectangle([x1 + 2, y - 3, x2 - 12, y + 3], fill=col)
    d.polygon([(x2 - 12, y - 10), (x2 - 2, y), (x2 - 12, y + 10)], fill=col)

def tag(big, txt, cx, y, scale, bg, fg):
    w = A.text_mask(txt).width * scale
    d = ImageDraw.Draw(big)
    pad = scale * 2
    d.rectangle([cx - w // 2 - pad - 6, y - pad - 6, cx + w // 2 + pad + 6, y + 7 * scale + pad + 6], fill=(20, 10, 30, 255))
    d.rectangle([cx - w // 2 - pad, y - pad, cx + w // 2 + pad, y + 7 * scale + pad], fill=bg)
    A.draw_text(big, txt, cx - w // 2, y, scale, fg, fg, outline=bg, shadow=0)

W, H = 480, 270

# ------------- A) EVOLUCAO: LV 1 -> LV 999 -------------
random.seed(31)
im = rays(W, H, 330, 150, (150, 40, 60), (110, 25, 45), (25, 6, 15), 26)
# lado esquerdo frio e escuro
shade = Image.new("RGBA", (W, H))
sd = ImageDraw.Draw(shade)
for x in range(0, 170):
    sd.line([x, 0, x, H], fill=(10, 20, 50, int(200 * (1 - x / 170))))
im.alpha_composite(shade)
glow(im, 335, 150, 118, (255, 140, 60))
glow(im, 335, 150, 80, (255, 220, 120))
# horda voando pra longe com explosoes
for i, k in enumerate(["normal_1", "skeleton", "tank_1", "archer", "fast_1", "elite_1", "normal_3", "cleric"]):
    a = -1.1 + i * 0.32
    x, y = 335 + math.cos(a) * 140, 150 + math.sin(a) * 110
    if 0 < x < W and 0 < y < H:
        boom(im, x, y, 12, (255, 120, 40))
        put(im, k, x, y, 1, flip=True, shadow=False)
sparks(im, 70, (200, 10, 479, 260), [(255, 220, 120, 255), (255, 140, 60, 255), (255, 255, 255, 255)])
put(im, "s_demonio", 340, 166, 6)
# slime fraquinho
glow(im, 78, 182, 34, (120, 170, 255))
put(im, "s_agua", 78, 182, 2)
arrow(im, 112, 186, 182, (255, 220, 80, 255))
big = im.resize((W * 4, H * 4), Image.NEAREST)
tag(big, "LV 1", 78 * 4, 182 * 4 - 150, 8, (60, 120, 220, 255), (255, 255, 255, 255))
tag(big, "LV 999", 340 * 4, 36, 13, (230, 60, 60, 255), (255, 245, 160, 255))
big.convert("RGB").save(f"{OUT}/thumb_A_evolucao.png")

# ------------- B) HORDA: 1 SLIME VS 1000 -------------
random.seed(32)
bg = Image.new("RGBA", (W, H), (88, 168, 80, 255))
p = bg.load()
for y in range(H):
    for x in range(W):
        n = (x * 7 + y * 13 + (x // 6) * (y // 5)) % 17
        if n == 0:
            p[x, y] = (72, 150, 66, 255)
        elif n == 3:
            p[x, y] = (104, 184, 92, 255)
im = bg
foes = ["normal_1", "skeleton", "tank_1", "archer", "fast_1", "normal_3", "cleric", "bard", "elite_1"]
spots = []
for ring_i, (rx, ry, count) in enumerate(((96, 64, 14), (150, 100, 22), (210, 140, 30), (280, 180, 40))):
    for k in range(count):
        a = k / count * math.tau + ring_i * 0.4
        x = 240 + math.cos(a) * rx + random.uniform(-6, 6)
        y = 150 + math.sin(a) * ry + random.uniform(-5, 5)
        spots.append((y, x))
for y, x in sorted(spots):
    if -10 < x < W + 10 and -10 < y < H + 10:
        put(im, random.choice(foes), x, y, 1, flip=x > 240, shadow=True)
# tiros saindo do slime + explosoes no primeiro anel
d = ImageDraw.Draw(im)
for k in range(12):
    a = k / 12 * math.tau
    x2, y2 = 240 + math.cos(a) * 88, 150 + math.sin(a) * 58
    d.line([240 + math.cos(a) * 26, 150 + math.sin(a) * 20, x2, y2], fill=(120, 220, 255, 160), width=5)
    d.line([240 + math.cos(a) * 26, 150 + math.sin(a) * 20, x2, y2], fill=(230, 250, 255, 255), width=2)
    boom(im, x2, y2, 9, (120, 200, 255))
# escurece as bordas pra destacar o meio
vig = Image.new("RGBA", (W, H))
vp = vig.load()
for y in range(H):
    for x in range(W):
        dd = math.hypot((x - 240) / 240, (y - 150) / 150)
        vp[x, y] = (10, 5, 25, int(max(0, min(1, (dd - 0.55) / 0.6)) * 200))
im.alpha_composite(vig)
glow(im, 240, 150, 40, (190, 235, 255))
put(im, "s_agua", 240, 150, 3)
big = im.resize((W * 4, H * 4), Image.NEAREST)
title(big, "1 SLIME", 30, 15, (200, 240, 255), (90, 170, 255))
title(big, "VS 1000", 840, 17, (255, 245, 160), (255, 90, 60))
big.convert("RGB").save(f"{OUT}/thumb_B_horda.png")

# ------------- C) SEGREDO: divino novo em sombra -------------
random.seed(33)
im = rays(W, H, 240, 150, (255, 200, 80), (235, 150, 40), (40, 15, 5), 30)
glow(im, 240, 150, 120, (255, 250, 210))
glow(im, 240, 150, 80, (255, 255, 240))
sparks(im, 90, (0, 0, 479, 269), [(255, 255, 255, 255), (255, 240, 160, 255)])
# divinos conhecidos dos lados, pequenos
for k, x, y, s in (("s_arcanjo", 70, 190, 3), ("s_glitch", 410, 190, 3), ("s_invocador", 120, 95, 2), ("s_supernova", 360, 95, 2)):
    put(im, k, x, y, s)
# o novo: sombra preta com olhos brilhando
sil = put(im, "s_dragaoceleste", 240, 150, 6, tint=(15, 8, 30, 255))
d = ImageDraw.Draw(im)
for ex in (226, 254):
    d.rectangle([ex - 4, 152, ex + 4, 158], fill=(255, 60, 60, 255))
    d.rectangle([ex - 2, 153, ex, 155], fill=(255, 230, 200, 255))
big = im.resize((W * 4, H * 4), Image.NEAREST)
title(big, "NOVO DIVINO", 30, 14, (255, 255, 255), (255, 220, 120))
tag(big, "0,01%", 960, 900, 14, (150, 60, 230, 255), (255, 245, 160, 255))
big.convert("RGB").save(f"{OUT}/thumb_C_segredo.png")

# folha de comparacao (do tamanho que aparece no Roblox, ~ 384x216)
sheet = Image.new("RGB", (3 * 400 + 20, 236), (24, 26, 34))
for i, n in enumerate(["thumb_A_evolucao", "thumb_B_horda", "thumb_C_segredo"]):
    t = Image.open(f"{OUT}/{n}.png").resize((384, 216), Image.LANCZOS)
    sheet.paste(t, (10 + i * 400, 10))
sheet.save(f"{OUT}/thumbs_pequenas.png")
print("ok")
