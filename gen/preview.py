from PIL import Image, ImageDraw, ImageFont
import numpy as np
S = 3  # 64 -> 192
def frames(name, n):
    im = Image.open(f'out/{name}.png'); w = im.height
    return [im.crop((i*w, 0, (i+1)*w, w)) for i in range(n)]
def tint(im, rgb):
    a = np.array(im).astype(float); a[..., :3] *= np.array(rgb) / 255; return Image.fromarray(a.astype(np.uint8))
font = ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf', 17) if True else None
small = ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf', 13)
boomF, boomB = frames('boomFogo', 9), frames('boomBranca', 9)
spk, rb = frames('faisca', 6), frames('anelQuebra', 8)
anel, runa = Image.open('out/anel.png'), Image.open('out/runa.png')
cells = [
    ('boomFogo', 'explosões de fogo', lambda f: boomF[min(f, 8)]),
    ('boomBranca roxo', 'Buraco Negro / Gravidade', lambda f: tint(boomB[min(f, 8)], (190, 130, 255))),
    ('boomBranca azul', 'gelo / água / luz', lambda f: tint(boomB[min(f, 8)], (120, 200, 255))),
    ('boomBranca verde', 'veneno / planta', lambda f: tint(boomB[min(f, 8)], (140, 255, 120))),
    ('faisca', 'acerto de tiro', lambda f: spk[f] if f < 6 else None),
    ('anelQuebra (NOVO)', 'impacto / ondas', lambda f: tint(rb[f], (255, 220, 140)) if f < 8 else None),
    ('anel', 'ondas e auras', lambda f: tint(anel.resize((64, 64), Image.NEAREST), (160, 110, 255))),
    ('runa (NOVO)', 'TP do boss / ult', lambda f: tint(runa.resize((64, 64), Image.NEAREST).rotate(-f * 4), (255, 120, 120))),
]
COLS, CW, CH = 4, 220, 250
BG = (22, 18, 32, 255)
out = []
for f in range(14):
    c = Image.new('RGBA', (COLS * CW, 2 * CH), BG); d = ImageDraw.Draw(c)
    for i, (name, use, fn) in enumerate(cells):
        x, y = (i % COLS) * CW, (i // COLS) * CH
        d.rounded_rectangle((x + 8, y + 8, x + CW - 8, y + CH - 8), 10, fill=(32, 27, 46))
        im = fn(f)
        if im is not None:
            im = im.resize((64 * S, 64 * S), Image.NEAREST)
            c.alpha_composite(im, (x + (CW - 192) // 2, y + 14))
        d.text((x + 18, y + 206), name, font=font, fill=(255, 240, 200))
        d.text((x + 18, y + 226), use, font=small, fill=(170, 160, 200))
    out.append(c.convert('P', palette=Image.ADAPTIVE, colors=255))
out[0].save('out/previa.gif', save_all=True, append_images=out[1:], duration=[90]*9 + [120]*5, loop=0, disposal=2)
out[3].convert('RGB').save('out/previa.png')
print('ok')
