from PIL import Image, ImageDraw, ImageFont
import sys; sys.path.insert(0, 'gen')
from elementos import ORDER_A, ORDER_B
A, B = Image.open('out/atlasA.png'), Image.open('out/atlasB.png')
rows = [(k, A, i) for i, k in enumerate(ORDER_A)] + [(k, B, i) for i, k in enumerate(ORDER_B)]
USE = {'fogo': 'Fogo, Lava, Dragão', 'agua': 'Água', 'bolha': 'Bolha', 'gelo': 'Gelo', 'cristal': 'Cristal',
       'terra': 'Terra', 'areia': 'Areia', 'veneno': 'Veneno', 'sangue': 'Sangue', 'buraconegro': 'Buraco Negro',
       'vazio': 'Vazio, Sombra, Gravidade, Invocador', 'luz': 'Luz, Arcanjo, Tempo', 'supernova': 'Supernova',
       'estelar': 'Estelar', 'raio': 'Raio', 'tempestade': 'Tempestade', 'planta': 'Planta', 'vento': 'Vento',
       'fantasma': 'Fantasma', 'aurora': 'Aurora', 'metal': 'Metal Vivo', 'glitch': 'Glitch',
       'multiverso': 'Multiverso', 'magnetico': 'Magnético'}
font = ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf', 15)
small = ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf', 11)
COLS, CW, CH, S = 6, 176, 196, 2.5
BG = (22, 18, 32, 255)
frames = []
for f in range(12):
    c = Image.new('RGBA', (COLS * CW, 4 * CH), BG); d = ImageDraw.Draw(c)
    for i, (k, atlas, r) in enumerate(rows):
        x, y = (i % COLS) * CW, (i // COLS) * CH
        d.rounded_rectangle((x + 5, y + 5, x + CW - 5, y + CH - 5), 8, fill=(32, 27, 46))
        if f < 9:
            im = atlas.crop((f * 64, r * 64, f * 64 + 64, r * 64 + 64)).resize((160, 160), Image.NEAREST)
            c.alpha_composite(im, (x + 8, y + 4))
        d.text((x + 12, y + 160), k.upper(), font=font, fill=(255, 240, 200))
        d.text((x + 12, y + 178), USE[k][:30], font=small, fill=(170, 160, 200))
    frames.append(c.convert('P', palette=Image.ADAPTIVE, colors=255))
frames[0].save('out/previa_elementos.gif', save_all=True, append_images=frames[1:], duration=[95] * 9 + [150] * 3, loop=0, disposal=2)
print('ok')
