import json, sys
sys.path.insert(0,'.')
from recolor import recolor, SRC
from art import encode, decode
from gen import t_demonio, t_dragaoceleste, t_kraken
from PIL import Image
def save(items, path):
    sheet = Image.new('RGBA', (len(items) * 264, 264), (24, 26, 44, 255))
    for i, (k, im) in enumerate(items):
        sc = 256 // im.width
        big = im.resize((im.width * sc, im.height * sc), Image.NEAREST)
        sheet.paste(big, (i * 264 + 4, 4), big)
    sheet.save(path)

# DRAGAO CELESTIAL: dragao recolorido (corpo azul-noite com estrelas, juba ciano, chifres dourados, crista de estrelas)
cel = recolor("s_dragao", {
 "A": "baf6ff",           # brilho em volta
 "C": "0a1440", "E": "16307a", "F": "2a6ae0", "G": "1e4ab8", "L": "6ac8ff", "Q": "baf0ff", # juba/barbatanas
 "I": "1a3a8a", "J": "ffffff", "K": "7af0ff",  # crista (estrelas)
 "N": "0a0f3a", "O": "3a5ad8", "P": "1a2a7a", "R": "24389e", "S": "a8c8ff", # corpo
 "U": "7af0ff",
})
px = cel.load()
for (x, y) in [(6, 19), (24, 18), (9, 15), (26, 23), (5, 25), (21, 14), (27, 15)]:
    if px[x, y][3] > 0: px[x, y] = (255, 255, 255, 255)

# KRAKEN ABISSAL: corpo do Slime de Agua recolorido (roxo do abismo) + tentaculos enrolados no topo
AGUA = {"p":"1d3b6a,75b0f5,2e64b0,304970,4e7eba,ffffff,6ab4ff,97cbff,3a8ef0,475770,a8d8ff,b0d2f9,1b1b30,ff9db8","s":32,"r":".32/.32/.32/.15A2.15/.14ABCA.9D.4/.14AC2A.8DED.3/.3D3.7ACFBCA.6DEGED.2/.2DH2ED.6AB2ICA.7DED.3/.2DHGED.6ABI3CA.7D.4/.2DE3D.5ACI5CA.11/.3D3.5A3BI3CA3.10/.9A2B3I5B2CA2.4J.3/.7A2B2I11BCA.2JKJ.2/.6AB2I2CI12CA.2J.3/.5ABC4LBI12CA.5/.4ABCF3B2I14CA.4/.4ABCF3BI16CA.3/.3ABCFB3I17CA.3/.3ABIBI8C3I10CA.2/.3ABI7C3H2EC3I7CA.2/.2ABI6C2EH2G3HE2C2I5CA.2/.2ABI5CFM2HG4EFM2ECI4CA.2/.2ABI4CEMFMHG4EMFMHEBI4CA./.ABI5CEM3HEG2E2M3HECI4CA./.ABI4CE2M3EMHEMEM3HGEBI3CA./.ABI3CGNH2GHGHGMHG2H2G2NBI4CA/.ABI2CGBCEG6HG6EBI5CA/.ACI3BI2CE2G9E2BI5CA./.2AC2I5BCE3G3E3B2I5CA.2/.3A2C10E3C10A.3/.5A10D3A10.4/.32"}
SRC["s_agua"] = AGUA
kr = recolor("s_agua", {"A": "0c0620", "B": "8a5ae0", "C": "2a145a", "I": "46229a", "L": "c8a8ff", "K": "ff7ad0", "J": "6a3ad0",
 "E": "8a5ae0", "G": "c8a8ff", "H": "e6dcff", "M": "120630", "F": "ffffff", "N": "ff7ad0", "D": "0c0620"})
for y in range(0, 32):
    for x in range(32):
        if y < 11 or (y < 14 and (x < 5 or x > 26)):
            if y < 11:
                kr.putpixel((x, y), (0, 0, 0, 0))
# topo do corpo (a gota do Agua vira o comeco do corpo): limpa os pingos do lado
for (x, y) in [(28, 11), (27, 12), (28, 12), (29, 12), (28, 13)]:
    kr.putpixel((x, y), (0, 0, 0, 0))
TENT = ["...OOOO..",
        "..OTTTSO.",
        ".OTTOOTTO",
        ".OTO..OO.",
        ".OTTO....",
        "..OTTO...",
        "...OTSO..",
        "....OTTO.",
        "....OTSTO",
        "...OTTTTO",
        "..OTTTTO."]
TC = {"O": (12, 6, 32, 255), "T": (106, 58, 208, 255), "S": (255, 122, 208, 255)}
for yy, row in enumerate(TENT):
    for xx, ch in enumerate(row):
        if ch in TC:
            kr.putpixel((xx, 2 + yy), TC[ch])
            kr.putpixel((31 - xx, 2 + yy), TC[ch])
# + tentaculos menores entre os grandes e a coroa
SMALL = ["..OO.",
         ".OTSO",
         "OTO.O",
         "OTO..",
         ".OTO.",
         ".OTSO",
         "..OTO"]
for yy, row in enumerate(SMALL):
    for xx, ch in enumerate(row):
        if ch in TC:
            for (px_, py_) in ((7 + xx, 3 + yy), (24 - xx, 3 + yy)):
                if kr.getpixel((px_, py_))[3] == 0 or ch != "O":
                    kr.putpixel((px_, py_), TC[ch])
# + tentaculos saindo dos lados do corpo (enrolando pra fora)
SIDE = [".OO",
        "OTSO",
        "OTO.",
        ".OTO",
        "..OT",
        "..OT",
        ".OTS",
        "OTT."]
for yy, row in enumerate(SIDE):
    for xx, ch in enumerate(row):
        if ch in TC:
            for (px_, py_) in ((xx, 15 + yy), (31 - xx, 15 + yy)):
                if kr.getpixel((px_, py_))[3] == 0 or ch != "O":
                    kr.putpixel((px_, py_), TC[ch])
# + pontinhas de tentaculo saindo embaixo
for x0 in (6, 12, 19, 25):
    for (dx, dy, ch) in ((0, 0, "T"), (1, 0, "S"), (-1, 1, "O"), (0, 1, "T"), (1, 1, "T"), (2, 1, "O")):
        x, y = x0 + dx, 30 + dy
        if 0 <= x < 32 and kr.getpixel((x, y))[3] == 0 or ch != "O":
            kr.putpixel((x, y), TC[ch])
# barbatana/coroa no topo da cabeca
FIN = [".O.O.O.", "OSOSOSO", "OTTTTTO"]
for yy, row in enumerate(FIN):
    for xx, ch in enumerate(row):
        if ch in TC:
            kr.putpixel((13 + xx, 8 + yy), TC[ch])

# REI DEMONIO: sangue recolorido (vermelho-sangue escuro, chifres pretos, gotas viram fogo, olhos dourados)
body = {"H": "1a0610", "I": "c22a44", "J": "5a0c1e", "K": "8e1630", "L": "ff8a8a", "M": "ffffff",
 "N": "fff0a0", "O": "ff9a1a", "P": "3a0a14", "Q": "ff4a6a", "R": "1a0610",
 "B": "4a0816", "C": "a01e34", "D": "d8485a"}             # rosto
deco = dict(body); deco.update({"A": "ff4a1a", "B": "ff8a1a", "C": "ffd84a", "D": "fff0a0",  # gotas -> chamas
 "E": "0a0408", "F": "3a2a44", "G": "9a86a8"})          # chifres
top = recolor("s_sangue", deco); bot = recolor("s_sangue", body)
dm = bot.copy()
for y in range(0, 11):
    for x in range(32):
        dm.putpixel((x, y), (0, 0, 0, 0))
# CHIFRES grandes (pixel a pixel, mesmo estilo de contorno dos outros slimes)
HORN = ["......OO.",
        ".....ORRO",
        "....OLRO.",
        "...OLDO..",
        "..OLDDO..",
        ".OLDDO...",
        ".OLDO....",
        "OLDDO....",
        "OLDDO....",
        "OLDDDO...",
        ".OOOOO..."]
HC = {"O": (10, 4, 8, 255), "L": (154, 134, 168, 255), "D": (58, 42, 68, 255), "R": (255, 58, 58, 255)}
for yy, row in enumerate(HORN):
    for xx, ch in enumerate(row):
        if ch in HC:
            dm.putpixel((2 + xx, 1 + yy), HC[ch])
            dm.putpixel((29 - xx, 1 + yy), HC[ch])
# coroa de fogo do Slime de Fogo (chamas do topo) recolorida em fogo do inferno
fd = {"p":"68331f,b45729,ffa26a,ff7a2a,ffd24a,ffffff,ffb03a,632925,f59075,aa4534,f0603a,f9bfb0,ffbd80,b4713f,ffa04a,1b1b30,ff9db8,68422b","s":32,"r":".16A.15/.15ABA.14/.14ACBA.14/.10A.3ACBA.14/.9ABA.2ACDBA.2A.10/.8ACBA.2AB3A.ABA.9/.8ACBA.ABE2BA.ACBA.8/.8ACDBA2BEFCBACDBA.4G.3/.8ACBEA2BE2CBACB2A.8/.8ACBEBABE2B2ABEBA.8/.3G.3ACBE2B2E4C2BE2A.8/.7ACBE3BE4CDBE2BA.7/.7HB2E3BI3JB2E3BH.7/.32/.32/.32/.32/.32/.32/.32/.32/.32/.32/.32/.32/.32/.32/.32/.32/.32/.32/.32"}
CH = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
fp = fd["p"].split(",")
fire = {"A": "3a0610", "B": "c81e1e", "C": "ffb21a", "D": "ff6a1a", "E": "ffe66a", "F": "ffffff", "G": "ff8a1a"}
for i in range(len(fp)):
    fp[i] = fire.get(CH[i], "ff00ff")
fd["p"] = ",".join(fp)
flames = decode(fd)
for y in range(0, 12):
    for x in range(7, 25):
        c = flames.getpixel((x, y))
        if c[3] > 0 and c[:3] != (255, 0, 255):
            dm.putpixel((x, y), c)
def aura(im, color):
    px = im.load(); w = im.width
    solid = {(x, y) for y in range(w) for x in range(w) if px[x, y][3] > 0}
    for y in range(w):
        for x in range(w):
            if (x, y) in solid or (x + y) % 2: continue
            near1 = any((x + dx, y + dy) in solid for dx in (-1, 0, 1) for dy in (-1, 0, 1))
            near2 = any((x + dx, y + dy) in solid for dx in (-2, -1, 0, 1, 2) for dy in (-2, -1, 0, 1, 2))
            if near2 and not near1:
                px[x, y] = color
aura(dm, (255, 154, 42, 255))
aura(kr, (255, 122, 208, 255))
items = [("s_demonio", dm), ("s_dragaoceleste", cel), ("s_kraken", kr),
         ("t_demonio", t_demonio()), ("t_dragaoceleste", t_dragaoceleste()), ("t_kraken", t_kraken())]
json.dump({k: encode(im) for k, im in items}, open("divinos_art.json", "w"))
save(items, "/tmp/claude-0/-home-claude/fae65299-542b-5b28-a6e5-7a88c984b19f/scratchpad/divinos2.png")
