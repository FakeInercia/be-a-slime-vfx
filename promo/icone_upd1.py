# icone do jogo (512x512) para a UPDATE 1: Slime de Agua evoluindo (rosa), Morte em sombra atras, faixa UPDATE 1
import json, math, random, sys
sys.path.insert(0, '/home/claude/be-a-slime-vfx/promo')
from PIL import Image, ImageDraw
import art as A
from art import DATA, FONT
from promo2 import rays, glow
import thumb3 as T
OUT = "/mnt/user-data/outputs/promo"
DATA.update(json.load(open('/home/claude/morte/new.json')))
random.seed(7)
S = 128
im = rays(S, S, 64, 74, (160, 50, 140), (120, 30, 110), (30, 8, 40), 20)
glow(im, 64, 74, 58, (255, 90, 200))
T.sparks(im, 40, (0, 0, S - 1, S - 1), [(255, 210, 245, 255), (255, 255, 255, 255)])
# Morte em sombra atras (secreto)
T.put(im, "s_morte", 64, 46, 2, tint=(18, 6, 26, 255), shadow=False)
d = ImageDraw.Draw(im)
for ex in (57, 68):
    d.rectangle([ex, 47, ex + 2, 48], fill=(255, 40, 70, 255))
# asas rosas + slime de agua grande na frente com brilho de evolucao
glow(im, 64, 72, 30, (255, 200, 240))
for side in (-1, 1):
    pts = [(64 + side * 16, 68), (64 + side * 40, 50), (64 + side * 44, 62), (64 + side * 36, 76), (64 + side * 18, 80)]
    d.polygon(pts, fill=(255, 215, 245, 255), outline=(40, 10, 40, 255))
    d.line([(64 + side * 22, 70), (64 + side * 38, 58)], fill=(255, 140, 210, 255))
T.put(im, "s_agua", 64, 74, 2)
# slimes pequenos dos lados
T.put(im, "s_fogo", 18, 92, 1)
T.put(im, "s_raio", 110, 92, 1)
big = im.resize((512, 512), Image.NEAREST)
T.title(big, "SLIME", 14, 14, (190, 255, 170), (70, 200, 90))
# faixa UPDATE 1 embaixo
db = ImageDraw.Draw(big)
db.rectangle([0, 438, 511, 511], fill=(20, 10, 30, 255))
db.rectangle([0, 444, 511, 511], fill=(255, 80, 190, 255))
db.rectangle([0, 444, 511, 450], fill=(255, 170, 230, 255))
T.title(big, "UPDATE 1", 455, 6, (255, 255, 255), (255, 230, 250))
big.convert("RGB").save(f"{OUT}/icone_UPDATE1.png")
print("ok")
