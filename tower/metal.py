# Boss da Torre: SOLDADINHO DE METAL (48x48, 3 estagios) no formato do SlimeEnemyArt (s, p, r)
from PIL import Image, ImageDraw
CH = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz!#$%&*+-:;<=>?@^_~()[]{}|,"

def soldier(stage):
    S = 48
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if stage == 1:
        steel, steelD, steelL = (150, 160, 180), (95, 102, 122), (205, 212, 228)
        coat, coatD = (40, 70, 150), (25, 42, 95)
        hat, hatD = (30, 34, 60), (18, 20, 38)
        plume, eye = (220, 50, 60), (20, 20, 30)
    elif stage == 2:
        steel, steelD, steelL = (170, 180, 200), (105, 112, 135), (230, 236, 250)
        coat, coatD = (150, 30, 50), (90, 16, 30)
        hat, hatD = (30, 34, 60), (18, 20, 38)
        plume, eye = (255, 210, 70), (20, 20, 30)
    else:
        steel, steelD, steelL = (90, 92, 108), (52, 52, 66), (140, 142, 160)
        coat, coatD = (60, 20, 70), (34, 10, 42)
        hat, hatD = (24, 18, 30), (12, 8, 16)
        plume, eye = (190, 30, 40), (255, 60, 60)
    gold, goldD, white, black = (255, 205, 70), (190, 130, 30), (240, 240, 245), (16, 14, 22)
    blade, bladeD = (225, 232, 245), (150, 160, 180)
    # capa (estagio 3)
    if stage == 3:
        d.polygon([(13, 22), (34, 22), (38, 44), (9, 44)], fill=(110, 20, 30))
        d.polygon([(15, 24), (32, 24), (35, 42), (12, 42)], fill=(150, 30, 40))
    # pernas e botas
    d.rectangle([17, 36, 22, 44], fill=coatD); d.rectangle([25, 36, 30, 44], fill=coatD)
    d.rectangle([18, 36, 19, 43], fill=coat); d.rectangle([26, 36, 27, 43], fill=coat)
    d.rectangle([16, 44, 23, 47], fill=black); d.rectangle([24, 44, 31, 47], fill=black)
    d.line([17, 44, 22, 44], fill=steelD); d.line([25, 44, 30, 44], fill=steelD)
    # corpo (casaca) com peitoral de metal
    d.rectangle([15, 22, 32, 36], fill=coat)
    d.rectangle([15, 22, 16, 36], fill=coatD); d.rectangle([31, 22, 32, 36], fill=coatD)
    d.rectangle([18, 23, 29, 33], fill=steel)
    d.rectangle([18, 23, 29, 24], fill=steelL); d.rectangle([28, 25, 29, 33], fill=steelD)
    # faixas cruzadas brancas e botoes dourados
    d.line([18, 23, 29, 33], fill=white, width=2); d.line([29, 23, 18, 33], fill=white, width=2)
    for y in (26, 30): d.point([(23, y), (24, y)], fill=gold)
    # cinto
    d.rectangle([15, 34, 32, 36], fill=black); d.rectangle([22, 34, 25, 36], fill=gold)
    # ombreiras
    for x0 in (12, 31):
        d.rectangle([x0, 21, x0 + 4, 24], fill=gold); d.rectangle([x0, 24, x0 + 4, 25], fill=goldD)
        if stage == 3:
            d.polygon([(x0, 21), (x0 + 2, 16), (x0 + 4, 21)], fill=steelL)
    # bracos
    d.rectangle([11, 25, 14, 34], fill=coat); d.rectangle([11, 25, 11, 34], fill=coatD)
    d.rectangle([33, 25, 36, 33], fill=coat); d.rectangle([36, 25, 36, 33], fill=coatD)
    d.rectangle([11, 34, 14, 36], fill=steel); d.rectangle([33, 33, 36, 35], fill=steel)
    # escudo redondo (estagios 2 e 3)
    if stage >= 2:
        d.ellipse([3, 25, 15, 39], fill=steelD); d.ellipse([4, 26, 14, 38], fill=steel)
        d.ellipse([7, 29, 11, 35], fill=gold if stage == 2 else (190, 30, 40))
    # espada
    bl = 4 if stage == 1 else 2
    d.rectangle([38, bl, 40, 31], fill=blade); d.line([40, bl, 40, 31], fill=bladeD)
    d.polygon([(38, bl), (39, bl - 2), (40, bl)], fill=blade)
    d.rectangle([35, 31, 43, 33], fill=gold); d.rectangle([38, 33, 40, 36], fill=goldD)
    d.rectangle([38, 36, 40, 37], fill=gold)
    if stage == 3:
        for y in range(6, 30, 4): d.point([(41, y)], fill=(255, 80, 80))
    # cabeca de metal
    d.rectangle([19, 13, 28, 21], fill=steel)
    d.rectangle([19, 13, 28, 14], fill=steelL); d.rectangle([27, 15, 28, 21], fill=steelD)
    d.point([(19, 20), (28, 20)], fill=steelD)
    # olhos e bigode
    d.rectangle([21, 16, 22, 17], fill=eye); d.rectangle([25, 16, 26, 17], fill=eye)
    if stage == 3:
        d.point([(21, 15), (26, 15)], fill=(255, 140, 140))
    d.rectangle([21, 19, 26, 19], fill=black); d.point([(20, 20), (27, 20)], fill=black)
    for x in (19, 28): d.point([(x, 15)], fill=gold)  # rebites
    # chapeu alto (barretina) com faixa e emblema
    d.rectangle([18, 3, 29, 12], fill=hat)
    d.rectangle([18, 3, 19, 12], fill=hatD); d.rectangle([17, 11, 30, 12], fill=hatD)
    d.rectangle([18, 9, 29, 10], fill=gold)
    d.rectangle([22, 5, 25, 8], fill=gold); d.point([(23, 6), (24, 6)], fill=white)
    # pluma
    d.rectangle([22, 0, 25, 3], fill=plume); d.point([(23, 0)], fill=white)
    return im

def encode(im):
    S = im.width; px = im.load()
    cols = []
    for y in range(S):
        for x in range(S):
            c = px[x, y]
            if c[3] > 0 and c[:3] not in cols: cols.append(c[:3])
    assert len(cols) <= len(CH)
    rows = []
    for y in range(S):
        out = []; prev = None; n = 0
        for x in range(S + 1):
            if x < S:
                c = px[x, y]; ch = "." if c[3] == 0 else CH[cols.index(c[:3])]
            else:
                ch = None
            if ch == prev: n += 1
            else:
                if prev is not None: out.append(prev + (str(n) if n > 1 else ""))
                prev, n = ch, 1
        rows.append("".join(out))
    pal = ",".join("%02x%02x%02x" % c for c in cols)
    return S, pal, "/".join(rows)

lines = []
sheet = Image.new("RGBA", (48 * 3 * 6, 48 * 6), (40, 40, 50, 255))
for st in (1, 2, 3):
    im = soldier(st)
    sheet.paste(im.resize((288, 288), Image.NEAREST), ((st - 1) * 288, 0), im.resize((288, 288), Image.NEAREST))
    s, p, r = encode(im)
    lines.append('\tboss_metal_%d = { s = %d, p = "%s", r = "%s" },' % (st, s, p, r))
open("metal_art.lua", "w").write("\n".join(lines))
sheet.save("/tmp/claude-0/-home-claude/fae65299-542b-5b28-a6e5-7a88c984b19f/scratchpad/metal.png")
print(sum(len(l) for l in lines))
