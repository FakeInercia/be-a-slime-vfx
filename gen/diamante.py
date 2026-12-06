# icone do DIAMANTE (16x16) no formato do SlimeArt: p = cores hex, r = linhas (letra + quantidade, "." = vazio)
from PIL import Image
CH = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz!#$%&*+-:;<=>?@^_~()[]{}|,"
K = "1a1426"; W = "ffffff"; L = "b8f4ff"; C = "5fd8ff"; M = "2aa6e8"; D = "1a6ec2"; E = "0f4a8c"
rows = [
 "................",
 "................",
 "....KKKKKKKK....",
 "...KWLLCLLCMK...",
 "..KWLLCCLCCMMK..",
 ".KKKKKKKKKKKKKK.",
 ".KLWLCCCMMMDDEK.",
 "..KLLCCCMMMDEK..",
 "...KLCCCMMMDK...",
 "....KLCCMMDK....",
 ".....KLCMMK.....",
 "......KCMK......",
 ".......KK.......",
 "................",
 "................",
 "................",
]
cmap = {"K": K, "W": W, "L": L, "C": C, "M": M, "D": D, "E": E}
pal = []
for ch in "KWLCMDE":
    pal.append(cmap[ch])
letter = {ch: CH[i] for i, ch in enumerate("KWLCMDE")}
out = []
for row in rows:
    s = ""; i = 0
    while i < len(row):
        c = row[i]; j = i
        while j < len(row) and row[j] == c: j += 1
        n = j - i
        sym = "." if c == "." else letter[c]
        s += sym + (str(n) if n > 1 else "")
        i = j
    out.append(s)
print('["r_diamante"] = { s = 16, p = "%s", r = "%s" },' % (",".join(pal), "/".join(out)))
im = Image.new("RGBA", (16, 16))
for y, row in enumerate(rows):
    for x, c in enumerate(row):
        if c != ".":
            h = cmap[c]; im.putpixel((x, y), (int(h[0:2],16), int(h[2:4],16), int(h[4:6],16), 255))
im.resize((256, 256), Image.NEAREST).save("/tmp/claude-0/-home-claude/fae65299-542b-5b28-a6e5-7a88c984b19f/scratchpad/diamante.png")
