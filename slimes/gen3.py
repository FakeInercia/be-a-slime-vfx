import colorsys, json, math, re
from PIL import Image
CH="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz!#$%&*+-:;<=>?@^_~()[]{}|,"
def decode(p,r):
    P=p.split(","); g=[]
    for row in r.split("/"):
        line=[]
        for ch,n in re.findall(r"([^\d])(\d*)",row):
            line+=[None if ch=="." else P[CH.index(ch)]]*(int(n) if n else 1)
        g.append(line)
    return g
FP="68331f,b45729,ffa26a,ff7a2a,ffd24a,ffffff,ffb03a,632925,f59075,aa4534,f0603a,f9bfb0,ffbd80,b4713f,ffa04a,1b1b30,ff9db8,68422b"
FR=".16A.15/.15ABA.14/.14ACBA.14/.10A.3ACBA.14/.9ABA.2ACDBA.2A.10/.8ACBA.2AB3A.ABA.9/.8ACBA.ABE2BA.ACBA.8/.8ACDBA2BEFCBACDBA.4G.3/.8ACBEA2BE2CBACB2A.8/.8ACBEBABE2B2ABEBA.8/.3G.3ACBE2B2E4C2BE2A.8/.7ACBE3BE4CDBE2BA.7/.7HB2E3BI3JB2E3BH.7/.6HI4JI2K4I6JH.6/.5HIJ4LIK12JH.5/.4HIJF3I2K14JD.4/.4HIJF3IK16JH.3/.3HIJFI3K17JH.3/.3HIKIK8J3K10JH.2/.3HIK7J3M2NJ3K7JH.2/.2HIK6J2NM2O3MN2J2K5JH.2/.2HIK5JFP2MO4NFP2NJK4JH.2/.2HIK4JNPFPMO4NPFPMNIK4JH./.HIK5JNP3MNO2N2P3MNJK4JH./.HIK4JN2P3NPN2PNP3MN2IK3JH./.HIK3JQ2M4ONP2MOM3NQ2IK4JH/.HIK4IJNO5M2O6NIK5JH/.HJK6JN2O9N2IK5JH./.2HJ2K5IJN3O3N3I2K5JH.2/.3H2J10N3J10H.3/.5H10R3H10.4/.32"
F=decode(FP,FR)
H,I,J,K,L="632925","f59075","aa4534","f0603a","f9bfb0"
T=[[None]*32 for _ in range(32)]
for y in range(13,32): T[y]=list(F[y])
# tampa redonda (mesmo formato do Slime de Sangue)
for y,row in ((11,".9H2I10JH2.8"),(12,".7H2I2K11IJH.7")):
    x=0
    for ch,n in re.findall(r"([^\d])(\d*)",row):
        n=int(n) if n else 1
        for _ in range(n):
            T[y][x]=None if ch=="." else {"H":H,"I":I,"J":J,"K":K}[ch]; x+=1
for x in range(11,22): T[10][x]=H
for x in range(32):  # limpa o pixel solto do fogo na linha 15 (D)
    if T[15][x]=="ff7a2a": T[15][x]=H
KEEP={"ffffff","1b1b30","ff9db8"}
def hx(c): return tuple(int(c[i:i+2],16)/255 for i in (0,2,4))
def ch(r,g,b): return "%02x%02x%02x"%tuple(round(max(0,min(1,v))*255) for v in (r,g,b))
def shift(hue,sm=1.0,lm=0.0):
    g=[]
    for row in T:
        nr=[]
        for c in row:
            if c is None or c in KEEP: nr.append(c); continue
            h,l,s=colorsys.rgb_to_hls(*hx(c))
            nr.append(ch(*colorsys.hls_to_rgb(hue/360,max(0,min(1,l+lm)),min(1,s*sm))))
        g.append(nr)
    return g
def tone(hue,l,s): return ch(*colorsys.hls_to_rgb(hue/360,l,s))
def px(g,pts,c):
    for x,y in pts:
        if 0<=x<32 and 0<=y<32: g[y][x]=c
def draw(g,art,pal,x0=0,y0=0,under=False):
    for dy,row in enumerate(art):
        for dx,c in enumerate(row):
            if c!=".":
                x,y=x0+dx,y0+dy
                if 0<=x<32 and 0<=y<32 and (not under or g[y][x] is None): g[y][x]=pal[c]
def isbody(g,x,y,B): return g[y][x] in B
D={}
# ===== ABELHA (amarelo, listras, antenas, asas) =====
g=shift(46,1.05,0.02)
B={g[y][x] for y in range(13,32) for x in range(32) if g[y][x] and T[y][x] in (I,J,K,L)}
OUT=g[31][10]
W={"o":"5a7aa0","w":"e6f6ff","l":"b8dcf4"}
wing=["..ooo..",".owwwo.","owwlwwo","owlllwo",".owwwo.","..ooo.."]
draw(g,wing,W,2,8,True); draw(g,wing,W,23,8,True)
S={"o":OUT,"k":"2a2218","y":g[18][12]}
for y in (14,15,29):
    for x in range(32):
        if g[y][x] in B: g[y][x]="3a2e1c" if y!=15 else "2a2218"
ant=["o....","ko...",".ko..","..ko.","...k.","...k."]
draw(g,["kk...","kk...",".k...","..k..","...k.","...k."],{"k":"2a2218"},9,4)
draw(g,["...kk","...kk","...k.","..k..",".k...",".k..."],{"k":"2a2218"},18,4)
D["abelha"]=g
# ===== DOCE (rosa, cobertura com pingos, cereja, granulado) =====
g=shift(335,0.95,0.05)
B={g[y][x] for y in range(13,32) for x in range(32) if g[y][x] and T[y][x] in (I,J,K,L)}
C={"o":"c49ab4","w":"fff6fa","s":"f2dce8"}
icing=[".....ooooooooooo......",
       "...oowwwwwwwwwwwoo....",
       "..owwwwwwwwwwwwwwwo...",
       ".owwwwwwwwwwwwwwwwwo..",
       "owwwwwwwswwwwwwwwwswo.",
       "owsowwwsowswwwwsowwo..",
       "oso.osso..osowso.oso..",
       ".o...oo....o.oo...o..."]
draw(g,icing,C,6,9)
R={"o":"7a1424","r":"e8283c","h":"ff9aa0","g":"3a8a3a","d":"1f5a24"}
draw(g,["......dg","....dg..","...g....",".ooo....","orrro...","orhro...","orrro...",".ooo...."],R,13,1)
for (x,y,c) in [(9,17,"5ad2ff"),(13,18,"ffd23c"),(20,17,"78e678"),(23,19,"5ad2ff"),(6,22,"ffd23c"),(26,23,"b48cff"),(11,14,"b48cff"),(17,13,"78e678"),(22,14,"ffd23c")]: px(g,[(x,y)],c)
D["doce"]=g
# ===== SAMURAI (kabuto + crescente dourado + katana) =====
g=shift(355,0.85,-0.03)
K2={"o":"14141e","d":"2c2c3e","m":"44445e","l":"6a6a88","g":"f0c040","G":"a07818","r":"c82030"}
helm=["........oooooo........",
      "......oommmmmmoo......",
      ".....omlllmmmmddo.....",
      "....omllmmmmmmddddo...",
      "...ommmmmmggmmmmddo...",
      "..oddddddgGGgddddddo..",
      ".ooooooooooooooooooooo",
      "odmdmdmdmdmdmdmdmdmdmo",
      ".o..................o."]
draw(g,helm,K2,5,5)
draw(g,["g..........g","g..........g",".g........g.","..g......g..","...gg..gg...",".....gg....."],{"g":"f0c040"},10,0)
S={"o":"3a3a48","b":"d8dce6","s":"a8acb8","h":"3a2a5a","g":"f0c040"}
draw(g,["....o","...ob","..obs",".obs.","obs..","os..."],S,24,2)
draw(g,["g.","hg",".h"],S,23,8,True)
D["samurai"]=g
# ===== GOLEM (pedra, runas cianas, musgo, pedrinhas) =====
g=shift(30,0.18,-0.04)
G={"o":"2e2e36","m":"3c8a34","l":"6cc048","c":"52f0ff","C":"bffcff","r":"6c6c78","R":"8e8e9c"}
draw(g,[".....l..l.....l....",
        "...lmlmlmllmmlmlm..",
        "..mmmmmmmmmmmmmmmm.",],G,6,9)
for pts in [[(9,15),(10,16),(10,17),(11,18)],[(22,14),(21,15),(21,16),(20,17)],[(5,23),(6,24),(6,25)],[(26,20),(25,21),(26,22)]]:
    px(g,pts,"52f0ff")
draw(g,[".oo.","orRo","orro",".oo."],G,0,14); draw(g,[".oo.","oRro","orro",".oo."],G,28,15)
draw(g,[".o.","oRo",".o."],G,4,5); draw(g,[".o.","oro",".o."],G,26,6)
D["golem"]=g
# ===== MUSICA (fones, notas) =====
g=shift(275,0.95,0.02)
M={"o":"1c1428","b":"3a2e52","p":"ff4fa0","P":"ffb0d8","y":"ffd23c","c":"5ad2ff"}
draw(g,["....oooooooooooooo....",
        "..oobbbbbbbbbbbbbboo..",
        ".obbo............obbo.",
        "obo................obo"],M,5,6)
cup=[".ooo.","opppo","opPpo","opPpo","opPpo","opppo",".ooo."]
draw(g,cup,M,1,10); draw(g,cup,M,26,10)
draw(g,["..yy","..y.","..y.","yyy.","yyy."],M,1,1); draw(g,[".ccc","cc.c","c..c","c.cc","..cc"],M,26,0)
D["musica"]=g
# ===== LUA (crescente, estrelas) =====
g=shift(228,0.55,-0.02)
Lp={"o":"8a6a20","y":"fff2b0","Y":"e8c860","w":"fffbe8"}
moon=["....oooo....","..ooyyyyo...",".oyyYYoo....","oyyYo.......","oyYo........","oyYo........","oyyYo.......",".oyyYoo.....","..ooyyyyo...","....oooo...."]
draw(moon and g,moon,Lp,10,0)
for (x,y) in [(5,5),(27,4),(3,12),(28,11),(22,2)]: px(g,[(x,y)],"fff8d8")
px(g,[(5,4),(5,6),(4,5),(6,5),(27,3),(27,5),(26,4),(28,4)],"b8b8f0")
D["lua"]=g
# ===== SOL (coroa de raios) =====
g=shift(40,1.1,0.05)
Sp={"o":"a0400c","r":"ff9020","y":"ffd040"}
rays=["...........o..........",
      "...o......oyo......o..",
      "...oo....oyyyo....oo..",
      "....oro..oyyyo..oro...",
      ".o..oyro.oyyyo.oryo..o",
      ".oo..oyro.oyo.oryo..oo",
      "..oro.oyro.o.oryo.oro.",
      "..oyyo.oo.....oo.oyyo.",
      "...oyyo.........oyyo..",
      "....oo...........oo..."]
draw(g,rays,Sp,5,1)
D["sol"]=g
# ===== HIDRA (3 cabecas) =====
g=shift(158,0.75,-0.04)
Hp={"o":"10302a","b":"2f8f6a","l":"5fd0a0","L":"a8f0d0","y":"ffe03c","r":"ff4040"}
head=[".oooo.","olLllo","oylyl o".replace(" ",""),"olllllo"[:6],".obbo.","..ob..".replace("..ob..",".obbo."),".obbo.",".obbo.",".obbo."]
head=[".oooo.","oLlllo","oylylo","olllll"[:5]+"o",".orro.",".obbo.",".obbo.",".obbo.",".obbo.",".obbo."]
draw(g,head,Hp,5,2); draw(g,head,Hp,13,0); draw(g,head,Hp,21,2)
D["hidra"]=g
order=["abelha","doce","samurai","golem","musica","lua","sol","hidra"]
def enc(g):
    pal=[];rows=[]
    for row in g:
        out="";i=0
        while i<32:
            c=row[i];j=i
            while j<32 and row[j]==c: j+=1
            if c is None: k="."
            else:
                if c not in pal: pal.append(c)
                k=CH[pal.index(c)]
            n=j-i; out+=k+(str(n) if n>1 else ""); i=j
        rows.append(out)
    return ",".join(pal),"/".join(rows)
SC=4
# referencia: fogo e sangue do jogo + novos
ref=[("fogo",F)]
items=ref+[(k,D[k]) for k in order]
img=Image.new("RGB",(len(items)*136+8,140),(30,32,48))
for i,(k,g) in enumerate(items):
    for y in range(32):
        for x in range(32):
            c=g[y][x]
            if c:
                rgb=tuple(int(c[j:j+2],16) for j in (0,2,4))
                for dy in range(SC):
                    for dx in range(SC): img.putpixel((4+i*136+x*SC+dx,4+y*SC+dy),rgb)
img.save("preview.png")
json.dump({"s_"+k:enc(D[k]) for k in order},open("art.json","w"))
