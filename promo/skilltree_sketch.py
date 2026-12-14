import sys, math
sys.path.insert(0, '/home/claude/be-a-slime-vfx/promo')
from PIL import Image, ImageDraw, ImageFont
import art
W, H = 1280, 720
B = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def F(s): return ImageFont.truetype(B, s)
INK = (20, 14, 32)
RED = ((255, 110, 110), (200, 50, 80)); GRN = ((130, 230, 120), (40, 160, 90)); BLU = ((110, 170, 255), (60, 100, 220))
GOLD = (255, 205, 80); MUTED = (150, 150, 185)

def base(title, sub):
    im = Image.new('RGB', (W, H), (16, 12, 34)); d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H; d.line([(0, y), (W, y)], fill=(int(34 - 20 * t), int(20 - 10 * t), int(66 - 36 * t)))
    for i in range(60):
        x, y = (i * 211) % W, (i * 97) % H
        d.rectangle([x, y, x + 2, y + 2], fill=(60, 50, 100))
    d.rounded_rectangle([20, 16, W - 20, 92], 20, fill=(255, 120, 200), outline=INK, width=4)
    d.text((44, 22), title, font=F(36), fill='white', stroke_width=3, stroke_fill=INK)
    d.text((46, 64), sub, font=F(16), fill=(255, 235, 248))
    # moedas / pontos
    d.rounded_rectangle([W - 330, 30, W - 40, 78], 24, fill=(40, 30, 60), outline=GOLD, width=3)
    im.paste(art.sprite('r_moeda').resize((36, 36), 0), (W - 320, 36), art.sprite('r_moeda').resize((36, 36), 0))
    d.text((W - 276, 38), '234.062', font=F(24), fill=GOLD)
    return im, d

def node(im, d, x, y, r, colors, lvl, mx, icon=None, locked=False, cap=False):
    c1, c2 = colors
    if locked: c1, c2 = (70, 70, 95), (45, 45, 65)
    if cap:
        pts = [(x + r * 1.25 * math.cos(a), y + r * 1.25 * math.sin(a)) for a in [math.pi / 6 + k * math.pi / 3 for k in range(6)]]
        d.polygon(pts, fill=c2, outline=INK); d.line(pts + [pts[0]], fill=GOLD if not locked else (90, 90, 110), width=4)
    else:
        d.ellipse([x - r, y - r, x + r, y + r], fill=c2, outline=INK, width=4)
        d.ellipse([x - r + 6, y - r + 6, x + r - 6, y + r - 10], fill=c1)
    if icon:
        sp = art.sprite(icon).resize((int(r * 1.2), int(r * 1.2)), 0)
        if locked:
            g = Image.new('RGBA', sp.size, (30, 30, 45, 255)); g.putalpha(sp.getchannel('A')); sp = g
        im.paste(sp, (int(x - r * 0.6), int(y - r * 0.68)), sp)
    if mx:
        t = f'{lvl}/{mx}'; f = F(14); w = d.textlength(t, font=f)
        d.rounded_rectangle([x - w / 2 - 7, y + r - 6, x + w / 2 + 7, y + r + 16], 9, fill=INK)
        d.text((x - w / 2, y + r - 5), t, font=f, fill=GOLD if lvl == mx else 'white')

def link(d, a, b, on):
    d.line([a, b], fill=INK, width=12); d.line([a, b], fill=(255, 220, 120) if on else (70, 70, 95), width=6)

def side(d, x, y, w, h, color, name, desc, lv, cost, btn='MELHORAR'):
    d.rounded_rectangle([x, y, x + w, y + h], 22, fill=(24, 22, 44), outline=color, width=3)
    d.text((x + 22, y + 18), 'SELECIONADO', font=F(14), fill=color)
    d.text((x + 22, y + 40), name, font=F(28), fill='white')
    yy = y + 84
    for line in desc:
        d.text((x + 22, yy), line, font=F(17), fill=(215, 215, 240)); yy += 26
    d.text((x + 22, yy + 10), lv, font=F(17), fill=GOLD)
    by = y + h - 88
    d.rounded_rectangle([x + 20, by, x + w - 20, by + 64], 16, fill=(255, 200, 70), outline=INK, width=4)
    d.text((x + 40, by + 16), btn, font=F(24), fill=INK)
    d.text((x + w - 150, by + 18), cost, font=F(22), fill=INK)

# ---------- A: ARVORE DE 3 GALHOS ----------
im, d = base('Árvore de Gosma  ·  opção A', '3 galhos: Ataque, Defesa e Sorte. Bolinhas têm níveis; a ponta é um poder especial.')
cx, cy = 430, 650
slime = art.sprite('s_planta').resize((120, 120), 0); im.paste(slime, (cx - 60, cy - 100), slime)
branches = [(RED, -2.3, 'ATAQUE', ['r_coroaDerretida', 's_fogo', 's_raio', 's_dragao']), (GRN, -1.5708, 'DEFESA', ['s_terra', 's_planta', 's_metal', 's_arcanjo']), (BLU, -0.85, 'SORTE', ['r_moeda', 'r_diamante', 's_luz', 's_reidourado'])]
for colors, ang, name, icons in branches:
    pts = [(cx + math.cos(ang) * (100 + k * 112), cy + math.sin(ang) * (100 + k * 112)) for k in range(4)]
    prev = (cx, cy - 40)
    for k, p in enumerate(pts):
        link(d, prev, p, k < (3 if name == 'ATAQUE' else 2 if name == 'DEFESA' else 1)); prev = p
    for k, p in enumerate(pts):
        lv = [5, 5, 3, 0] if name == 'ATAQUE' else [5, 2, 0, 0] if name == 'DEFESA' else [1, 0, 0, 0]
        node(im, d, p[0], p[1], 36 if k < 3 else 44, colors, lv[k], 5 if k < 3 else 1, icons[k], locked=lv[k] == 0 and (k > 0 and lv[k - 1] == 0), cap=k == 3)
    ex, ey = pts[-1]
    f = F(20); t = name; w = d.textlength(t, font=f)
    d.text((ex - w / 2, ey - 84), t, font=f, fill=colors[0], stroke_width=3, stroke_fill=INK)
side(d, 880, 120, 370, 470, RED[0], 'Gosma Afiada', ['+3% de dano por nível', 'em todas as partidas.', '', 'Próximo: +12% → +15%'], 'Nível 4 / 5', '2.400')
d.text((40, 690), 'Ponta de cada galho: Ataque = +1 tiro · Defesa = renasce 1x · Sorte = começa no nível 3', font=F(16), fill=MUTED)
im.save('/mnt/user-data/outputs/skilltree/opcao_A_galhos.png')

# ---------- B: CONSTELACAO (grade de hexagonos) ----------
im, d = base('Constelação  ·  opção B', 'Começa no meio e libera os vizinhos. Cada hexágono = 1 compra. Cantos = poderes.')
ox, oy, R = 440, 405, 50
cells = {}
for q in range(-3, 4):
    for r in range(-3, 4):
        s = -q - r
        if max(abs(q), abs(r), abs(s)) <= 3:
            x = ox + R * 1.75 * (q + r / 2); y = oy + R * 1.52 * r
            cells[(q, r)] = (x, y)
owned = {(0, 0), (1, 0), (1, -1), (0, -1), (-1, 0), (2, -1), (2, -2)}
def col(q, r):
    a = math.atan2(cells[(q, r)][1] - oy, cells[(q, r)][0] - ox)
    if (q, r) == (0, 0): return ((255, 220, 120), (220, 150, 40))
    return RED if -2.6 < a < -0.5 else BLU if -0.5 <= a < 1.6 else GRN
for (q, r), (x, y) in cells.items():
    for dq, dr in ((1, 0), (0, 1), (-1, 1)):
        n = (q + dq, r + dr)
        if n in cells: link(d, (x, y), cells[n], (q, r) in owned and n in owned)
icons = {(0, 0): 's_agua', (3, -3): 's_dragao', (-3, 0): 's_arcanjo', (0, 3): 's_terra', (3, 0): 's_reidourado', (-3, 3): 's_metal', (0, -3): 's_fogo'}
for (q, r), (x, y) in cells.items():
    cap = (q, r) in icons and (q, r) != (0, 0)
    reachable = any((q + a, r + b) in owned for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, -1), (-1, 1)))
    pts = [(x + (R - 4) * math.cos(a), y + (R - 4) * math.sin(a)) for a in [math.pi / 6 + k * math.pi / 3 for k in range(6)]]
    c1, c2 = col(q, r)
    if (q, r) not in owned and not reachable: c1, c2 = (60, 60, 85), (40, 40, 60)
    elif (q, r) not in owned: c1, c2 = tuple(int(v * 0.55) for v in c1), tuple(int(v * 0.55) for v in c2)
    d.polygon(pts, fill=c2, outline=INK); d.line(pts + [pts[0]], fill=GOLD if cap else INK, width=5 if cap else 3)
    inner = [(x + (R - 14) * math.cos(a), y + (R - 14) * math.sin(a) - 3) for a in [math.pi / 6 + k * math.pi / 3 for k in range(6)]]
    d.polygon(inner, fill=c1)
    if (q, r) in icons:
        sp = art.sprite(icons[(q, r)]).resize((54, 54), 0); im.paste(sp, (int(x - 27), int(y - 31)), sp)
    elif (q, r) in owned:
        d.text((x - 9, y - 16), '✓', font=F(24), fill=INK)
    elif reachable:
        d.text((x - 8, y - 16), '+', font=F(26), fill='white')
d.text((70, 120), 'ATAQUE', font=F(20), fill=RED[0], stroke_width=3, stroke_fill=INK)
d.text((690, 640), 'SORTE', font=F(20), fill=BLU[0], stroke_width=3, stroke_fill=INK)
d.text((70, 640), 'DEFESA', font=F(20), fill=GRN[0], stroke_width=3, stroke_fill=INK)
side(d, 880, 120, 370, 470, RED[0], 'Pele de Fogo', ['+4% de dano', '+5% de velocidade de tiro', '', 'Libera os 2 vizinhos'], 'Compra única', '3.000')
im.save('/mnt/user-data/outputs/skilltree/opcao_B_constelacao.png')

# ---------- C: TALENTOS POR LINHA ----------
im, d = base('Talentos  ·  opção C', 'Linha libera com o nível da conta. Escolha 1 de 3. Trocar custa moedas.')
rows = [
    ('Nv 5', [('Gosma Afiada', '+8% dano', 's_fogo', RED), ('Gosma Grossa', '+15% vida', 's_terra', GRN), ('Bolso Fundo', '+10% moedas', 'r_moeda', BLU)], 0),
    ('Nv 10', [('Rajada', '+10% vel. tiro', 's_raio', RED), ('Regenerar', '+1 vida/s', 's_planta', GRN), ('Ímã', '+30% alcance XP', 's_magnetico', BLU)], 2),
    ('Nv 20', [('Crítico', '+5% crítico', 's_cristal', RED), ('Casca', '-8% dano levado', 's_metal', GRN), ('Sortudo', '+1 escolha de carta', 's_luz', BLU)], 1),
    ('Nv 35', [('Tiro Extra', '+1 tiro', 's_dragao', RED), ('Renascer', 'revive 1x', 's_arcanjo', GRN), ('Rápido', 'começa no nível 3', 's_reidourado', BLU)], None),
]
y = 112
for k, (lvl, opts, chosen) in enumerate(rows):
    locked = k == 3
    d.rounded_rectangle([30, y, 120, y + 126], 18, fill=(40, 34, 70) if not locked else (34, 32, 50), outline=GOLD if not locked else MUTED, width=3)
    d.text((44, y + 48), lvl, font=F(22), fill=GOLD if not locked else MUTED)
    for i, (name, desc, ic, colors) in enumerate(opts):
        x = 140 + i * 250
        on = chosen == i
        c1, c2 = colors if not locked else ((70, 70, 95), (45, 45, 65))
        if not on and not locked: c1, c2 = tuple(int(v * 0.45) for v in c1), tuple(int(v * 0.45) for v in c2)
        d.rounded_rectangle([x, y, x + 236, y + 126], 18, fill=c2, outline=GOLD if on else INK, width=5 if on else 3)
        d.rounded_rectangle([x + 6, y + 6, x + 230, y + 112], 14, fill=c1)
        sp = art.sprite(ic).resize((64, 64), 0)
        if locked:
            g = Image.new('RGBA', sp.size, (30, 30, 45, 255)); g.putalpha(sp.getchannel('A')); sp = g
        im.paste(sp, (x + 12, y + 30), sp)
        d.text((x + 86, y + 34), name, font=F(19), fill='white' if (on or locked) else (220, 220, 235), stroke_width=2, stroke_fill=INK)
        d.text((x + 86, y + 64), desc, font=F(15), fill=(250, 250, 255) if on else (200, 200, 220))
        if on:
            d.rounded_rectangle([x + 150, y - 12, x + 226, y + 14], 12, fill=GOLD, outline=INK, width=3)
            d.text((x + 160, y - 10), 'ATIVO', font=F(15), fill=INK)
    y += 146
side(d, 920, 112, 330, 420, BLU[0], 'Ímã', ['+30% de alcance', 'para pegar XP.', '', 'Linha Nv 10'], 'Escolhido', '500', 'TROCAR')
d.text((40, 694), 'Nível da conta sobe jogando (XP total). Linha Nv 35 ainda bloqueada.', font=F(16), fill=MUTED)
im.save('/mnt/user-data/outputs/skilltree/opcao_C_talentos.png')
print('ok')
