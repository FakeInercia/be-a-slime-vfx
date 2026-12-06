# Boss da Torre: CAVALEIRO DE METAL em 3 estagios (48x48), formato SlimeEnemyArt (s, p, r)
# 1 DE LATA (bucha, chibi, enferrujado) -> 2 DE ACO (heroico) -> 3 NEGRO (maligno)
# O contorno escuro de 1px e posto pelo jogo (SlimeEnemyArt), aqui nao precisa.
from PIL import Image, ImageDraw
import sys
sys.path.insert(0, '.')
from metal import encode

def R(d, x0, y0, x1, y1, c):
    d.rectangle([x0, y0, x1, y1], fill=c)

def P(d, pts, c):
    for p in pts:
        d.point(p, fill=c)

def tin():
    im = Image.new("RGBA", (48, 48), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    st, stD, stL, stDD = (150, 152, 160), (100, 102, 112), (200, 202, 210), (70, 70, 82)
    rust, rustD = (170, 95, 50), (120, 60, 35)
    cape, capeD = (175, 40, 45), (120, 25, 32)
    wood, woodD = (150, 100, 55), (105, 68, 38)
    # capa rasgada atras (curtinha)
    d.polygon([(14, 26), (33, 26), (35, 41), (31, 39), (28, 42), (24, 39), (20, 42), (17, 39), (13, 41)], fill=capeD)
    d.polygon([(16, 27), (31, 27), (32, 38), (16, 38)], fill=cape)
    # pernas curtinhas e botas
    R(d, 18, 37, 22, 43, stD); R(d, 26, 37, 30, 43, stD)
    R(d, 18, 37, 19, 42, st); R(d, 26, 37, 27, 42, st)
    R(d, 16, 43, 23, 46, stDD); R(d, 25, 43, 32, 46, stDD)
    # corpinho
    R(d, 16, 26, 32, 37, st)
    R(d, 16, 26, 17, 37, stD); R(d, 31, 26, 32, 37, stD)
    R(d, 18, 27, 30, 28, stL)
    R(d, 16, 35, 32, 37, (60, 45, 35)); R(d, 23, 35, 25, 37, (180, 150, 60))  # cinto de couro
    P(d, [(20, 31), (21, 32), (27, 30)], rust); P(d, [(26, 32)], rustD)  # ferrugem
    # braco do escudo + escudo de tampa de panela (madeira, torto)
    d.ellipse([4, 26, 17, 39], fill=woodD); d.ellipse([5, 27, 16, 38], fill=wood)
    R(d, 6, 32, 15, 33, woodD); R(d, 10, 28, 11, 37, woodD)
    P(d, [(9, 30), (13, 35)], (200, 150, 90))
    # braco da espada + espada curta, enferrujada e entortada
    R(d, 32, 28, 35, 34, st); R(d, 35, 28, 35, 34, stD)
    R(d, 33, 34, 36, 36, stDD)  # mao
    R(d, 31, 33, 39, 34, (120, 90, 40))  # guarda
    R(d, 35, 21, 37, 32, (215, 210, 200)); R(d, 37, 16, 39, 22, (215, 210, 200)); R(d, 37, 21, 37, 32, (140, 135, 130))  # lamina torta
    P(d, [(36, 26), (35, 29), (38, 20)], rust); P(d, [(38, 18)], (150, 145, 135))
    # CAPACETE BALDE gigante (cabecao chibi)
    R(d, 13, 8, 34, 26, st)
    R(d, 13, 8, 34, 9, stL); R(d, 14, 10, 15, 25, stL)
    R(d, 32, 10, 34, 26, stD); R(d, 13, 25, 34, 26, stD)
    R(d, 12, 11, 12, 24, stD); R(d, 35, 11, 35, 24, stDD)
    # amassado e ferrugem
    P(d, [(29, 11), (30, 12), (29, 12)], stD); P(d, [(17, 21), (18, 22), (30, 22), (31, 21), (20, 10)], rust)
    P(d, [(18, 21), (31, 22)], rustD)
    # rebites
    P(d, [(15, 13), (32, 13), (15, 22), (32, 22)], stDD)
    # visor (fenda) com olhinhos
    R(d, 16, 15, 31, 18, stDD)
    R(d, 23, 14, 24, 23, stD)  # nervura do meio
    R(d, 18, 16, 19, 17, (240, 240, 230)); R(d, 28, 16, 29, 17, (240, 240, 230))
    P(d, [(19, 17), (28, 17)], (30, 30, 40))
    # furinhos de respirar
    for x in (18, 20, 27, 29):
        P(d, [(x, 21)], stDD)
    # penacho pequeno e caido pro lado
    R(d, 22, 6, 25, 7, stD)
    d.polygon([(23, 6), (25, 2), (29, 1), (31, 3), (28, 5), (26, 7)], fill=(210, 50, 55))
    P(d, [(27, 2), (29, 2)], (240, 110, 110)); P(d, [(31, 4), (30, 5)], (150, 30, 40))
    return im

def steel():
    im = Image.new("RGBA", (48, 48), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    st, stD, stL, stDD = (175, 188, 210), (110, 122, 150), (235, 242, 255), (62, 70, 95)
    gold, goldD = (255, 205, 70), (195, 135, 30)
    cape, capeD, capeL = (200, 40, 50), (130, 22, 34), (240, 80, 80)
    blue, blueD, blueL = (50, 95, 200), (30, 55, 130), (110, 160, 255)
    # capa vermelha esvoacando atras
    d.polygon([(14, 20), (33, 20), (38, 44), (34, 42), (29, 45), (23, 42), (17, 45), (12, 42), (9, 44)], fill=capeD)
    d.polygon([(16, 21), (31, 21), (34, 40), (13, 40)], fill=cape)
    R(d, 15, 22, 16, 38, capeL)
    # pernas com grevas e botas
    R(d, 18, 35, 22, 43, stD); R(d, 26, 35, 30, 43, stD)
    R(d, 19, 35, 20, 42, st); R(d, 27, 35, 28, 42, st)
    R(d, 18, 39, 22, 40, gold); R(d, 26, 39, 30, 40, gold)
    R(d, 16, 43, 23, 46, stDD); R(d, 25, 43, 32, 46, stDD)
    # tronco: peitoral brilhante
    R(d, 15, 21, 32, 35, st)
    R(d, 15, 21, 16, 35, stD); R(d, 31, 21, 32, 35, stD)
    R(d, 18, 22, 29, 23, stL); R(d, 18, 24, 19, 30, stL)
    R(d, 23, 24, 24, 31, goldD); R(d, 21, 26, 26, 27, goldD)  # cruz no peito
    R(d, 15, 32, 32, 34, (70, 45, 30)); R(d, 22, 32, 25, 34, gold)  # cinto
    # cachecol vermelho
    R(d, 17, 19, 30, 21, cape); R(d, 17, 21, 30, 21, capeD); R(d, 27, 21, 29, 26, cape)
    # ombreiras douradas arredondadas
    d.ellipse([10, 19, 18, 26], fill=st); R(d, 10, 23, 18, 24, gold)
    d.ellipse([29, 19, 37, 26], fill=st); R(d, 29, 23, 37, 24, gold)
    P(d, [(12, 20), (31, 20)], stL)
    # ESCUDO de pipa azul com cruz dourada
    d.polygon([(2, 22), (15, 22), (15, 34), (8, 42), (2, 34)], fill=stDD)
    d.polygon([(3, 23), (14, 23), (14, 33), (8, 40), (3, 33)], fill=blue)
    R(d, 3, 23, 14, 24, gold); R(d, 3, 23, 4, 33, blueL)
    R(d, 8, 25, 9, 36, gold); R(d, 5, 28, 12, 29, gold)
    P(d, [(13, 31), (12, 34)], blueD)
    # braco da espada levantado + ESPADA longa
    R(d, 33, 22, 36, 28, st); R(d, 36, 22, 36, 28, stD)
    R(d, 35, 18, 38, 22, stDD)  # mao
    R(d, 32, 16, 41, 17, gold); R(d, 32, 17, 41, 17, goldD)  # guarda
    R(d, 36, 18, 37, 21, (90, 55, 30))  # cabo
    R(d, 36, 0, 37, 15, (225, 235, 250)); R(d, 38, 1, 38, 15, (150, 165, 190))
    P(d, [(36, 0)], (255, 255, 255)); P(d, [(37, 4), (36, 9)], (255, 255, 255))
    R(d, 36, 22, 37, 23, gold)  # pomo
    # CAPACETE heroico
    R(d, 16, 6, 31, 19, st)
    R(d, 16, 6, 31, 7, stL); R(d, 17, 8, 18, 18, stL)
    R(d, 29, 8, 31, 19, stD); R(d, 15, 9, 15, 17, stD); R(d, 32, 9, 32, 17, stDD)
    R(d, 16, 12, 31, 14, stDD)  # visor
    R(d, 19, 12, 21, 13, (255, 210, 60)); R(d, 26, 12, 28, 13, (255, 210, 60))  # olhos amarelos
    P(d, [(20, 12), (27, 12)], (255, 250, 200))
    R(d, 23, 8, 24, 18, gold)  # crista dourada
    for x in (19, 21, 26, 28):
        P(d, [(x, 16)], stDD)
    # PENACHO vermelho grande caindo pra tras
    d.polygon([(21, 6), (24, 1), (29, 0), (35, 2), (39, 6), (38, 10), (33, 7), (27, 5), (25, 7)], fill=cape)
    d.polygon([(25, 2), (30, 1), (35, 3), (33, 4), (28, 3)], fill=capeL)
    P(d, [(38, 9), (37, 10), (39, 7)], capeD)
    return im

def black():
    im = Image.new("RGBA", (48, 48), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    ar, arD, arL, arDD = (72, 68, 92), (44, 42, 58), (120, 116, 145), (22, 20, 30)
    red, redD, redL = (220, 30, 40), (130, 14, 24), (255, 100, 100)
    cape, capeD = (140, 16, 28), (80, 8, 18)
    # CAPA gigante rasgada, aberta dos dois lados
    d.polygon([(10, 18), (37, 18), (46, 46), (41, 42), (37, 47), (32, 42), (27, 47), (22, 43), (17, 47), (12, 42), (6, 47), (2, 44)], fill=capeD)
    d.polygon([(12, 19), (35, 19), (41, 41), (6, 41)], fill=cape)
    R(d, 9, 30, 10, 40, (180, 30, 40)); R(d, 37, 30, 38, 40, (180, 30, 40))
    # pernas pontudas
    R(d, 18, 35, 22, 43, arD); R(d, 26, 35, 30, 43, arD)
    R(d, 19, 35, 20, 42, ar); R(d, 27, 35, 28, 42, ar)
    P(d, [(20, 38), (21, 40), (28, 37), (27, 39)], red)
    d.polygon([(15, 47), (16, 43), (23, 43), (24, 47)], fill=arDD); d.polygon([(24, 47), (25, 43), (32, 43), (33, 47)], fill=arDD)
    # tronco com rachaduras vermelhas brilhando
    R(d, 15, 20, 32, 35, ar)
    R(d, 15, 20, 16, 35, arD); R(d, 31, 20, 32, 35, arDD)
    R(d, 18, 21, 29, 22, arL)
    P(d, [(20, 24), (21, 25), (21, 26), (22, 27), (23, 27), (24, 28), (25, 29), (25, 30), (26, 31)], red)
    P(d, [(27, 24), (26, 25), (28, 26), (19, 29), (20, 30)], red)
    P(d, [(23, 26), (24, 27)], redL)
    R(d, 15, 32, 32, 34, arDD); R(d, 22, 32, 25, 34, red)  # cinto com gema
    P(d, [(23, 33)], redL)
    # ombreiras com espinhos
    d.polygon([(8, 23), (11, 18), (18, 19), (18, 25)], fill=ar); d.polygon([(29, 19), (36, 18), (39, 23), (29, 25)], fill=ar)
    d.polygon([(9, 19), (8, 13), (13, 18)], fill=arL); d.polygon([(13, 18), (14, 12), (17, 18)], fill=arL)
    d.polygon([(34, 18), (33, 12), (38, 18)], fill=arL); d.polygon([(38, 19), (39, 13), (40, 21)], fill=arL)
    R(d, 9, 23, 18, 24, redD); R(d, 29, 23, 38, 24, redD)
    # braco esquerdo com garra
    R(d, 10, 25, 13, 33, arD); d.polygon([(9, 33), (14, 33), (13, 36), (10, 36)], fill=arDD)
    # ESPADONA negra com fio vermelho, na diagonal
    R(d, 33, 24, 36, 30, ar); R(d, 36, 24, 36, 30, arDD)
    R(d, 34, 29, 37, 32, arDD)
    d.line([36, 31, 47, 3], fill=arDD, width=4)
    d.line([37, 29, 46, 5], fill=(80, 76, 96), width=2)
    d.line([39, 30, 47, 8], fill=red, width=1)
    P(d, [(46, 4), (47, 3)], redL)
    R(d, 31, 30, 40, 31, arL); P(d, [(31, 31), (40, 30)], red)  # guarda
    # ELMO com chifres
    R(d, 16, 6, 31, 19, ar)
    R(d, 16, 6, 31, 7, arL); R(d, 17, 8, 17, 18, arL)
    R(d, 29, 8, 31, 19, arD); R(d, 15, 9, 15, 17, arD); R(d, 32, 9, 32, 17, arDD)
    d.polygon([(16, 13), (31, 13), (29, 15), (18, 15)], fill=arDD)  # visor em V
    R(d, 18, 13, 21, 14, red); R(d, 26, 13, 29, 14, red)  # olhos vermelhos
    P(d, [(19, 13), (27, 13)], redL)
    d.polygon([(19, 17), (28, 17), (26, 19), (21, 19)], fill=arDD)
    P(d, [(23, 8), (24, 9), (23, 10), (24, 11)], red)  # rachadura no elmo
    # chifres
    d.polygon([(16, 9), (11, 4), (10, 0), (13, 2), (18, 7)], fill=arL)
    d.polygon([(31, 9), (36, 4), (37, 0), (34, 2), (29, 7)], fill=arL)
    P(d, [(10, 0), (37, 0)], (200, 200, 215))
    # aura: faiscas vermelhas
    P(d, [(4, 14), (43, 16), (2, 30), (45, 28), (6, 8)], red); P(d, [(5, 13), (44, 15)], redL)
    return im

if __name__ == "__main__":
    lines = []
    sheet = Image.new("RGBA", (288 * 3 + 40, 288), (54, 52, 66, 255))
    for i, fn in enumerate((tin, steel, black)):
        im = fn()
        big = im.resize((288, 288), Image.NEAREST)
        sheet.paste(big, (i * 300, 0), big)
        s, p, r = encode(im)
        lines.append('\tboss_metal_%d = { s = %d, p = "%s", r = "%s" },' % (i + 1, s, p, r))
    open("knight_art.lua", "w").write("\n".join(lines))
    sheet.save("/tmp/claude-0/-home-claude/fae65299-542b-5b28-a6e5-7a88c984b19f/scratchpad/knight.png")
    print(sum(len(l) for l in lines))
