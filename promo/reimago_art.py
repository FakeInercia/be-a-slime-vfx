# Slime Rei Mago (s_reimago) + 20 grimorios (g_<id>, 20x20) no padrao do jogo
import json, math, sys, colorsys
sys.path.insert(0, '/home/claude/be-a-slime-vfx/promo')
from PIL import Image, ImageDraw
from espelho_art import encode
from engenheiro_art import sell, rect, put, OUT
from slimes_v2 import body

GOLD = [(120, 70, 12), (186, 120, 24), (240, 176, 44), (255, 220, 110), (255, 248, 200)]
ROYAL = [(20, 10, 46), (40, 22, 86), (62, 36, 124), (86, 54, 162), (112, 78, 196), (142, 108, 222), (182, 150, 244)]
ROYAL_FACE = [(150, 122, 226), (164, 138, 234), (176, 152, 240), (190, 170, 246)]
HAT = [(28, 16, 70), (46, 28, 110), (68, 44, 150), (96, 70, 190), (130, 104, 222)]
WHITE = (255, 255, 255)
BEARD = [(170, 170, 196), (214, 214, 232), (240, 240, 250), (255, 255, 255)]


def slime():
    im, px = body(ROYAL, ROYAL_FACE)
    p = lambda x, y, c: px.__setitem__((x, y), c + (255,))
    # barba branca grande: bigode saindo da boca + barba em ponta ate a base
    cells = set()
    for y in range(26, 32):
        k = (y - 26) / 5
        half = 7 - 5.5 * k ** 1.4
        for x in range(32):
            if abs(x - 16.5) <= half:
                cells.add((x, y))
    for x in range(11, 16):
        cells.add((x, 25))
    for x in range(18, 23):
        cells.add((x, 25))
    cells |= {(8, 26), (9, 26), (10, 26), (23, 26), (24, 26), (25, 26), (8, 25), (25, 25)}
    for (x, y) in cells:
        edge = any(n not in cells for n in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)))
        t = (1 if (x + y) % 3 else 2) if x < 17 else (2 if (x + y) % 3 else 3)
        p(x, y, OUT if edge else BEARD[t])
    p(16, 25, OUT); p(17, 25, OUT)
    # chapeu de mago grande, ponta caida pra direita, com estrelas
    for y in range(0, 14):
        k = y / 13
        half = 1.5 + 9.5 * k
        cx = 15.5 + (1 - k) ** 2 * 6
        for x in range(32):
            dx = x - cx
            if abs(dx) <= half:
                edge = abs(dx) > half - 1 or y == 0
                l = -0.6 * dx / max(1, half) - 0.4 * (y - 7) / 7
                t = 2 + (l > 0.3) + (l > 0.65) - (l < -0.3)
                p(x, y, OUT if edge else HAT[max(0, min(4, t))])
    for x, y in ((13, 8), (18, 10), (11, 11), (19, 5), (16, 4)):
        p(x, y, GOLD[3])
    p(14, 6, WHITE)
    # coroa dourada abraçando a base do chapeu, com pontas e joias
    rect(px, 4, 12, 27, 15, OUT)
    for x in range(5, 27):
        p(x, 13, GOLD[3]); p(x, 14, GOLD[2])
    for x in range(5, 27):
        if x in (5, 6) or x in (25, 26):
            p(x, 13, GOLD[4])
    for x in (5, 10, 15, 20, 25):
        p(x, 11, GOLD[3]); p(x + 1, 11, GOLD[2]); p(x, 10, OUT); p(x + 1, 10, OUT)
    for x, c in ((8, (255, 70, 90)), (15, (90, 200, 255)), (22, (120, 255, 140))):
        p(x, 14, c); p(x + 1, 14, c)
    return im


# ---- grimorios ----
EMB = {  # emblemas 7x7 ("#" cor clara, "o" cor escura)
    'chamas': [".. #...", "..##...", ".###.#.", ".#####.", "##o###.", "#ooo##.", ".###..."],
    'gelo': ["...#...", ".#.#.#.", "..###..", "#######", "..###..", ".#.#.#.", "...#..."],
    'faiscas': ["...##..", "..##...", ".####..", "...##..", "..##...", ".##....", "##....."],
    'vinhas': ["..#.#..", ".##.##.", "..###..", "...#...", ".#.#.#.", "..###..", "...#..."],
    'tornado': ["#######", ".#####.", "..####.", "..###..", "...##..", "..##...", "..#...."],
    'areia': ["#######", ".#####.", "..###..", "...#...", "..#o#..", ".#ooo#.", "#######"],
    'acido': ["..###..", "...#...", "..###..", ".#####.", "#ooooo#", "#ooooo#", ".#####."],
    'laminas': ["......#", ".....#.", "....#..", "#..#...", ".##....", ".##....", "#..#..."],
    'necro': [".#####.", "#######", "#o##o##", "#######", ".#####.", ".#.#.#.", "......."],
    'meteoro': ["#......", ".#.....", "..#....", "...###.", "..#####", "..##o##", "...###."],
    'prisma': ["...#...", "..###..", "..#.#..", ".#...#.", ".#####.", "#.....#", "#######"],
    'sangue': ["...#...", "..###..", ".#####.", ".#####.", "##o####", "#ooo###", ".#####."],
    'buraconegro': ["..###..", ".#ooo#.", "#oo#oo#", "#o###o#", "#oo#oo#", ".#ooo#.", "..###.."],
    'dragao': ["#..#...", "##.##..", ".#####.", "..####o", ".####..", "#####..", "#...#.."],
    'relogio': [".#####.", "#..#..#", "#..#..#", "#..##.#", "#.....#", "#.....#", ".#####."],
    'cartas': [".####..", ".#..#..", ".#.##..", ".####..", "..#####", "..#..#.", "..#####"],
    'fenix': ["#.....#", "##...##", ".#####.", "..###..", ".#####.", "#..#..#", "..#.#.."],
    'estrelas': ["...#...", "..###..", "#######", ".#####.", "..###..", ".##.##.", ".#...#."],
    'agamotto': ["..###..", ".#ooo#.", "#o###o#", "#o#o#o#", "#o###o#", ".#ooo#.", "..###.."],
    'julgamento': ["...#...", "..###..", "...#...", "#######", "...#...", "...#...", "..###.."],
    'inferno': ["#.....#", "##...##", "#######", "#o#o#o#", "#######", ".#.#.#.", "#.#.#.#"],
    'proibido': ["..###..", ".#####.", "##o#o##", "#######", ".#o#o#.", "..#.#..", "..###.."],
}
# id: (nome, raridade, cor da capa, cor do emblema)
GRIMS = {
    'chamas': ('Chamas', 1, (220, 70, 40), (255, 210, 90)),
    'gelo': ('Gelo', 1, (60, 140, 220), (220, 250, 255)),
    'faiscas': ('Faíscas', 1, (230, 190, 40), (255, 255, 210)),
    'vinhas': ('Vinhas', 1, (60, 160, 70), (180, 255, 150)),
    'tornado': ('Tornado', 2, (120, 190, 200), (240, 255, 255)),
    'areia': ('Areia Movediça', 2, (200, 160, 90), (255, 236, 180)),
    'acido': ('Ácido', 2, (130, 200, 40), (230, 255, 120)),
    'laminas': ('Lâminas Espectrais', 2, (110, 120, 170), (210, 230, 255)),
    'necro': ('Necromancia', 3, (70, 60, 80), (230, 230, 240)),
    'meteoro': ('Meteoro', 3, (180, 60, 30), (255, 190, 80)),
    'prisma': ('Prisma de Luz', 3, (210, 200, 240), (255, 255, 255)),
    'sangue': ('Sangue Real', 3, (150, 20, 40), (255, 120, 130)),
    'buraconegro': ('Buraco Negro Arcano', 4, (40, 20, 70), (200, 130, 255)),
    'dragao': ('Dragão de Papel', 4, (230, 120, 110), (255, 240, 220)),
    'relogio': ('Relógio Quebrado', 4, (170, 130, 60), (255, 230, 170)),
    'cartas': ('Exército de Cartas', 4, (200, 40, 70), (255, 255, 255)),
    'fenix': ('Fênix', 5, (230, 110, 30), (255, 230, 100)),
    'estrelas': ('Chuva de Estrelas', 5, (40, 50, 120), (255, 240, 140)),
    'agamotto': ('Olho de Agamotto', 5, (40, 130, 90), (255, 220, 100)),
    'julgamento': ('Julgamento Celestial', 6, (250, 240, 200), (255, 200, 60)),
    'inferno': ('Inferno Abissal', 6, (110, 10, 20), (255, 120, 40)),
    'proibido': ('O Livro Proibido', 7, (20, 14, 20), (255, 200, 60)),
}


def ramp(c):
    h, l, s = colorsys.rgb_to_hls(*[v / 255 for v in c])
    out = []
    for k in (0.45, 0.7, 1.0, 1.25, 1.5):
        r, g, b = colorsys.hls_to_rgb(h, max(0, min(0.95, l * k)), s)
        out.append((int(r * 255), int(g * 255), int(b * 255)))
    return out


def grim(gid):
    name, rar, cover, emb = GRIMS[gid]
    R = ramp(cover)
    im = Image.new('RGBA', (20, 20), (0, 0, 0, 0)); px = im.load()
    p = lambda x, y, c: px.__setitem__((x, y), c + (255,))
    # paginas (creme) atras, a direita/embaixo
    rect(px, 5, 3, 18, 18, OUT)
    for y in range(4, 18):
        for x in range(6, 18):
            p(x, y, (246, 236, 206) if (y % 2) else (226, 214, 180))
    # capa
    rect(px, 2, 1, 16, 17, OUT)
    for y in range(2, 17):
        for x in range(3, 16):
            t = 2
            if x <= 4:
                t = 1  # lombada
            elif y <= 3 or x <= 5:
                t = 3
            elif y >= 15 or x >= 14:
                t = 1
            p(x, y, R[t])
    rect(px, 5, 2, 5, 16, R[0])
    p(6, 3, R[4]); p(7, 3, R[4]); p(6, 4, R[4])
    # cantos de metal (dourado; prateado no comum)
    corner = GOLD if rar >= 3 else [(90, 96, 120), (130, 138, 160), (170, 178, 200), (210, 216, 232), (240, 244, 252)]
    if gid == 'proibido':
        corner = GOLD
    for cx, cy in ((14, 2), (14, 15), (6, 2), (6, 15)):
        p(cx, cy, corner[3]); p(cx + 1, cy, corner[2]); p(cx, cy + 1, corner[2])
    # emblema
    E = EMB[gid]
    dark = tuple(int(v * 0.45) for v in emb)
    for yy, row in enumerate(E):
        for xx, ch in enumerate(row):
            if ch == '#':
                p(6 + xx, 6 + yy, emb)
            elif ch == 'o':
                p(6 + xx, 6 + yy, dark)
    # fecho/marcador
    rect(px, 15, 8, 16, 10, corner[2])
    p(15, 8, corner[4])
    if rar >= 5:  # brilhinhos
        for x, y in ((1, 0), (18, 1), (0, 18)):
            p(x, y, (255, 250, 200))
    return im


RAR_COL = {1: (170, 170, 180), 2: (90, 160, 255), 3: (180, 100, 255), 4: (255, 190, 60), 5: (255, 90, 90), 6: (255, 230, 120), 7: (30, 10, 30)}
RAR_NAME = {1: 'COMUM', 2: 'RARO', 3: 'EPICO', 4: 'LENDARIO', 5: 'MITICO', 6: 'DIVINO', 7: 'SECRETO'}

if __name__ == '__main__':
    arts = {'s_reimago': slime()}
    for gid in GRIMS:
        arts['g_' + gid] = grim(gid)
    # preview: slime grande + grade de grimorios por raridade
    cell = 120
    cols = 6
    rows = math.ceil(len(GRIMS) / cols)
    prev = Image.new('RGBA', (340 + cols * cell, max(340, rows * (cell + 26) + 20)), (36, 30, 60, 255))
    d = ImageDraw.Draw(prev)
    prev.alpha_composite(arts['s_reimago'].resize((288, 288), Image.NEAREST), (20, 20))
    for i, gid in enumerate(GRIMS):
        name, rar, *_ = GRIMS[gid]
        x = 340 + (i % cols) * cell
        y = 10 + (i // cols) * (cell + 26)
        d.rectangle([x + 4, y + 4, x + cell - 6, y + cell - 6], outline=RAR_COL[rar] if rar != 7 else (255, 200, 60), width=3, fill=(24, 20, 40))
        prev.alpha_composite(arts['g_' + gid].resize((100, 100), Image.NEAREST), (x + 10, y + 8))
        d.text((x + 6, y + cell - 4), name[:16], fill=RAR_COL[rar] if rar != 7 else (255, 200, 60))
    prev.save('/tmp/reimago_preview.png')
    json.dump({k: encode(v) for k, v in arts.items()}, open('/tmp/reimago_art.json', 'w'))
    print('ok', len(arts))
