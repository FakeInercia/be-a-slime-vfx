# capa da comunidade 1440x456 (pinta em 360x114 e amplia 4x)
import random
from PIL import Image
from art import draw_text, text_mask, DATA
from promo import put
from promo2 import rays, glow
random.seed(21)
W, H = 360, 114
im = rays(W, H, 270, 70, (120, 70, 210), (90, 50, 170), (25, 12, 50), 28)
glow(im, 266, 58, 40, (150, 220, 255))
put(im, "s_arcanjo", 184, 78, 1)
put(im, "s_supernova", 341, 78, 1)
put(im, "s_fogo", 222, 72, 1)
put(im, "s_raio", 309, 72, 1)
put(im, "s_agua", 266, 60, 2)
big = im.resize((W * 4, H * 4), Image.NEAREST)
draw_text(big, "SLIME", 60, 70, 20, (180, 255, 140), (60, 190, 90))
draw_text(big, "SURVIVOR!!!", 60, 230, 10, (255, 235, 120), (255, 150, 50))
draw_text(big, "COMUNIDADE OFICIAL", 64, 340, 5, (255, 255, 255), (220, 220, 255))
big.convert("RGB").save("/mnt/user-data/outputs/promo/capa_comunidade.png")
print(big.size)
