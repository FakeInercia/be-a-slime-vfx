import colorsys, json
from PIL import Image
CH="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz!#$%&*+-:;<=>?@^_~()[]{}|,"
P="1d3b6a,75b0f5,2e64b0,304970,4e7eba,ffffff,6ab4ff,97cbff,3a8ef0,475770,a8d8ff,b0d2f9,1b1b30,ff9db8".split(",")
R=".32/.32/.32/.15A2.15/.14ABCA.9D.4/.14AC2A.8DED.3/.3D3.7ACFBCA.6DEGED.2/.2DH2ED.6AB2ICA.7DED.3/.2DHGED.6ABI3CA.7D.4/.2DE3D.5ACI5CA.11/.3D3.5A3BI3CA3.10/.9A2B3I5B2CA2.4J.3/.7A2B2I11BCA.2JKJ.2/.6AB2I2CI12CA.2J.3/.5ABC4LBI12CA.5/.4ABCF3B2I14CA.4/.4ABCF3BI16CA.3/.3ABCFB3I17CA.3/.3ABIBI8C3I10CA.2/.3ABI7C3H2EC3I7CA.2/.2ABI6C2EH2G3HE2C2I5CA.2/.2ABI5CFM2HG4EFM2ECI4CA.2/.2ABI4CEMFMHG4EMFMHEBI4CA./.ABI5CEM3HEG2E2M3HECI4CA./.ABI4CE2M3EMHEMEM3HGEBI3CA./.ABI3CGNH2GHGHGMHG2H2G2NBI4CA/.ABI2CGBCEG6HG6EBI5CA/.ACI3BI2CE2G9E2BI5CA./.2AC2I5BCE3G3E3B2I5CA.2/.3A2C10E3C10A.3/.5A10D3A10.4/.32"
import re
def decode(r):
    g=[]
    for row in r.split("/"):
        line=[]
        for ch,n in re.findall(r"([^\d])(\d*)",row):
            n=int(n) if n else 1
            line+= [None if ch=="." else P[CH.index(ch)]]*n
        g.append(line)
    return g
base=decode(R)
# limpa: tira a ponta de gota (linhas 0-11) e gotinhas dos lados (D,J,K)
for y in range(32):
    for x in range(32):
        c=base[y][x]
        if y<12 or c in ("304970","475770","a8d8ff") and (x<5 or x>26 or y<15): base[y][x]=None
# tampa de contorno em cima
for x in range(32):
    if base[12][x] and base[12][x]!="1d3b6a": base[11][x]="1d3b6a"
KEEP={"ffffff","1b1b30","ff9db8"}
def hexrgb(h): return tuple(int(h[i:i+2],16)/255 for i in (0,2,4))
def rgbhex(c): return "%02x%02x%02x"%tuple(max(0,min(255,round(v*255))) for v in c)
def recolor(hue,sat=1.0,light=0.0):
    g=[]
    for row in base:
        nr=[]
        for c in row:
            if c is None or c in KEEP: nr.append(c); continue
            h,l,s=colorsys.rgb_to_hls(*hexrgb(c))
            nr.append(rgbhex(colorsys.hls_to_rgb(hue/360,max(0,min(1,l+light)),min(1,s*sat))))
        g.append(nr)
    return g
def px(g,pts,c):
    for x,y in pts:
        if 0<=x<32 and 0<=y<32: g[y][x]=c
def body(g,x,y): return g[y][x] is not None and g[y][x] not in KEEP
def encode(g):
    pal=[];rows=[]
    for row in g:
        out="";i=0
        while i<32:
            c=row[i];j=i
            while j<32 and row[j]==c: j+=1
            if c is None: ch="."
            else:
                if c not in pal: pal.append(c)
                ch=CH[pal.index(c)]
            n=j-i; out+=ch+(str(n) if n>1 else ""); i=j
        rows.append(out)
    return ",".join(pal),"/".join(rows)
D={}
OUT="221e34"
# ABELHA: amarelo, listras pretas, antenas, asas
g=recolor(48,1.3,0.05)
for y in (19,25):
    for x in range(32):
        if body(g,x,y) and g[y][x]!=OUT and g[y][x] not in KEEP and not (x>8 and x<24 and 20<=y<=27 and False): g[y][x]="2a2218"
for y in (20,26):
    for x in range(32):
        if body(g,x,y): g[y][x]="2a2218"
# repinta o rosto por cima (copia do base)
for y in range(21,28):
    for x in range(8,25):
        if base[y][x] in ("1b1b30","ffffff","ff9db8"): g[y][x]=base[y][x]
px(g,[(12,10),(12,9),(11,8),(11,7),(19,10),(19,9),(20,8),(20,7)],"2a2218")
px(g,[(10,6),(11,6),(10,5),(21,6),(20,6),(21,5)],"2a2218")
W="e8f6ff";WO="8fb8d8"
for (ox,dr) in ((3,1),(28,-1)):
    pts=[(ox+dr*a,yy) for a in range(4) for yy in range(13,17-a//2)]
    px(g,pts,W); px(g,[(ox-dr,13),(ox-dr,14),(ox-dr,15),(ox+dr*4,13)],WO)
D["abelha"]=g
# DOCE: rosa, cobertura branca, cereja, granulado
g=recolor(330,1.1,0.08)
for x in range(9,23):
    for y in range(11,14+((x*7)%3)):
        if body(g,x,y) or y==11: g[y][x]="fff4f8"
px(g,[(x,11) for x in range(9,23)],"c9a0b4")
px(g,[(15,8),(16,8),(14,9),(15,9),(16,9),(17,9),(14,10),(15,10),(16,10),(17,10)],"e8283c")
px(g,[(15,9)],"ff9aa0"); px(g,[(16,7),(17,6),(18,5)],"3a8a3a")
for (x,y,c) in [(10,16,"5ad2ff"),(14,17,"ffd23c"),(19,16,"78e678"),(22,18,"5ad2ff"),(7,22,"ffd23c"),(25,23,"b48cff"),(12,14,"b48cff"),(20,13,"5ad2ff")]:
    px(g,[(x,y)],c)
D["doce"]=g
# SAMURAI: corpo vermelho escuro, kabuto preto, crescente dourado, faixa e katana
g=recolor(355,0.9,-0.05)
for x in range(8,24):
    for y in range(9,16):
        if y>=12 or abs(x-15.5)<(y-8)*2.2+2: 
            if y<=15: g[y][x]="2c2c3a" if y<15 else "1a1a24"
px(g,[(x,9) for x in range(11,21)],"1a1a24")
px(g,[(15,8),(16,8),(14,7),(17,7),(13,6),(18,6),(12,5),(19,5),(11,4),(20,4)],"f0c040")
px(g,[(15,10),(16,10),(15,11),(16,11)],"f0c040")
px(g,[(x,y) for x in (26,27) for y in range(12,22)],"d8dce6")
px(g,[(26,22),(27,22),(25,22),(28,22)],"f0c040")
px(g,[(26,23),(27,23),(26,24),(27,24),(26,25),(27,25)],"3a2a5a")
D["samurai"]=g
# GOLEM: pedra cinza, rachaduras com runas cianas, musgo
g=recolor(30,0.15,-0.02)
for (x,y) in [(9,15),(10,16),(10,17),(11,18),(22,14),(21,15),(21,16),(20,17),(6,24),(7,25),(26,21),(25,22)]: px(g,[(x,y)],"52f0ff")
for x in range(9,23):
    if (x*5)%4!=0: px(g,[(x,11),(x,12)],"4c9a3c")
px(g,[(12,10),(13,10),(18,10),(19,10),(20,10)],"4c9a3c")
for (x,y) in [(4,18),(5,18),(27,18),(28,18),(4,19),(28,19)]: px(g,[(x,y)],"6c6c78")
D["golem"]=g
# MUSICA: roxo, fones de ouvido, notas
g=recolor(275,1.1,0.03)
for x in range(9,23):
    px(g,[(x,10)],"2a2238")
px(g,[(8,11),(23,11),(7,12),(24,12),(7,13),(24,13)],"2a2238")
for (cx) in (5,26):
    px(g,[(cx+a,y) for a in range(-1,2) for y in range(14,20)],"ff4fa0")
    px(g,[(cx,15),(cx,16),(cx,17)],"ffd0e8")
for (x,y) in [(3,5),(3,6),(3,7),(2,8),(3,8),(4,4),(5,5)]: px(g,[(x,y)],"ffd23c")
for (x,y) in [(27,3),(27,4),(27,5),(26,6),(27,6),(28,2),(29,2),(29,3)]: px(g,[(x,y)],"5ad2ff")
D["musica"]=g
# LUA: azul noite prateado, lua crescente em cima, estrelas
g=recolor(225,0.6,-0.02)
for y in range(2,11):
    for x in range(10,22):
        d1=((x-15.5)**2+(y-6)**2)**.5; d2=((x-18)**2+(y-5)**2)**.5
        if d1<=4.6 and d2>3.6: g[y][x]="fff2b0" if d1<3.8 else "d8b860"
for (x,y) in [(6,8),(26,7),(4,14),(28,13),(24,4)]: px(g,[(x,y)],"fff8d8")
px(g,[(6,7),(6,9),(5,8),(7,8)],"c8c8ff")
D["lua"]=g
# SOL: dourado, raios em volta
g=recolor(40,1.4,0.08)
import math
for k in range(9):
    a=math.pi*(k/8)
    for r in range(8,13):
        x=round(15.5-math.cos(a)*r*1.05); y=round(20-math.sin(a)*r*1.05)
        if g[y][x] is None: px(g,[(x,y)],"ffb020" if r<11 else "ff7a10")
for (x,y) in [(15,4),(16,4),(15,5),(16,5)]: px(g,[(x,y)],"fff060")
D["sol"]=g
# HIDRA: verde-azulado, 3 cabecas de serpente no alto
g=recolor(160,0.9,-0.03)
HB="2f8f6a";HL="5fd0a0";HO="12382a"
for (nx,top) in [(9,3),(16,1),(23,3)]:
    for y in range(top+4,12):
        px(g,[(nx,y),(nx+1,y)],HB)
        px(g,[(nx-1,y),(nx+2,y)],HO)
    px(g,[(nx+a,top+b) for a in range(-1,3) for b in range(0,4)],HL)
    px(g,[(nx-2,top+b) for b in range(0,4)]+[(nx+3,top+b) for b in range(0,4)]+[(nx+a,top-1) for a in range(-1,3)],HO)
    px(g,[(nx,top+1),(nx+1,top+1)],"ffe03c")
    px(g,[(nx,top+4)],"ff4040")
D["hidra"]=g
# preview
SC=8
order=["abelha","doce","samurai","golem","musica","lua","sol","hidra"]
img=Image.new("RGB",(len(order)*34*SC//2+8, 34*SC//2+8),(30,32,48))
res={}
for i,k in enumerate(order):
    g=D[k]
    for y in range(32):
        for x in range(32):
            c=g[y][x]
            if c:
                rgb=tuple(int(c[j:j+2],16) for j in (0,2,4))
                for dy in range(4):
                    for dx in range(4):
                        img.putpixel((4+i*136+x*4+dx,4+y*4+dy),rgb)
    res["s_"+k]=encode(g)
img.save("preview.png")
json.dump(res,open("art.json","w"))
