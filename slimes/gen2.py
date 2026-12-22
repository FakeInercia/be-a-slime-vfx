import colorsys, json, math, re
from PIL import Image
exec(open("gen.py").read().split("# limpa")[0])  # CH, P, R, decode
base=decode(R)
KEEP={"ffffff","1b1b30","ff9db8"}
def hls(h,l,s): 
    r,g,b=colorsys.hls_to_rgb(h/360,max(0,min(1,l)),max(0,min(1,s)))
    return "%02x%02x%02x"%(round(r*255),round(g*255),round(b*255))
def make(h,s=0.7,lt=0.55,top=7):
    O=hls(h,lt-0.38,s*0.8); S=hls(h,lt-0.15,s); M=hls(h,lt,s); L=hls(h,lt+0.13,s); HI=hls(h,lt+0.3,s)
    g=[[None]*32 for _ in range(32)]
    cx=15.5; bot=30
    for y in range(top,bot+1):
        t=(y-top)/(bot-top)
        # meia-gota: estreita em cima, larga embaixo
        w=13.5*(1-(1-min(1,t*1.6))**2)**0.5 if t<0.62 else 13.5+ (t-0.62)*2.6
        w=min(w,14.5)
        for x in range(32):
            if abs(x-cx)<=w: g[y][x]=M
    for y in range(32):
        for x in range(32):
            if g[y][x]:
                edge=any(not(0<=x+dx<32 and 0<=y+dy<32) or g[y+dy][x+dx] is None for dx,dy in((1,0),(-1,0),(0,1),(0,-1)))
                if edge: g[y][x]="EDGE"
    for y in range(32):
        for x in range(32):
            c=g[y][x]
            if c=="EDGE": g[y][x]=O
            elif c==M:
                if y>=bot-2 or x>cx+9: g[y][x]=S
                elif x<cx-6 and y<top+14: g[y][x]=L
    # brilho
    for (x,y) in [(9,top+4),(9,top+5),(10,top+3),(11,top+3),(8,top+6)]:
        if g[y][x]: g[y][x]=HI
    for y in range(19,30):
        for x in range(6,26):
            if base[y][x] in KEEP: g[y][x]=base[y][x]
    return g,dict(O=O,S=S,M=M,L=L,HI=HI)
def px(g,pts,c):
    for x,y in pts:
        if 0<=x<32 and 0<=y<32: g[y][x]=c
def isbody(g,x,y,C): return g[y][x] in (C["M"],C["L"],C["S"],C["HI"])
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
# ABELHA
g,C=make(46,0.95,0.58,top=9)
for y in (14,15,30):
    for x in range(32):
        if isbody(g,x,y,C): g[y][x]="2a2218"
px(g,[(12,8),(11,7),(11,6),(10,5),(19,8),(20,7),(20,6),(21,5)],"2a2218"); px(g,[(9,4),(10,4),(21,4),(22,4)],"2a2218")
for side in (-1,1):
    x0=3 if side<0 else 28
    pts=[(x0+side*0+a*(-side),y) for a in range(0,4) for y in range(11,15)]
    px(g,[(x0-side*a,y) for a in range(4) for y in range(11,15-(a==3))],"e8f6ff")
    px(g,[(x0+side,y) for y in range(11,15)]+[(x0-side*a,10) for a in range(4)],"8fb8d8")
D["abelha"]=g
# DOCE
g,C=make(330,0.75,0.68,top=9)
for x in range(32):
    depth=12+((x*7)%4)
    for y in range(8,depth):
        if g[y][x] and isbody(g,x,y,C) or (g[y][x]==C["O"] and y<depth-1 and 9<x<22): g[y][x]="fff4f8"
px(g,[(14,6),(15,6),(16,6),(13,7),(14,7),(15,7),(16,7),(17,7),(14,8),(15,8),(16,8)],"e8283c"); px(g,[(14,7)],"ff9aa0"); px(g,[(16,5),(17,4),(18,3)],"3a8a3a")
for (x,y,c) in [(9,15,"5ad2ff"),(13,17,"ffd23c"),(19,16,"78e678"),(23,18,"5ad2ff"),(6,22,"ffd23c"),(26,23,"b48cff"),(17,13,"b48cff"),(11,13,"78e678")]: px(g,[(x,y)],c)
D["doce"]=g
# SAMURAI
g,C=make(355,0.7,0.5,top=10)
for y in range(5,13):
    for x in range(32):
        if abs(x-15.5)<= (y-4)*1.6+1 and y<=12 and abs(x-15.5)<=11: g[y][x]="2c2c3a" if y<12 else "1a1a24"
px(g,[(x,13) for x in range(5,27)],"e8e8f0"); px(g,[(15,13),(16,13)],"e8283c")
px(g,[(15,4),(16,4),(14,3),(17,3),(13,2),(18,2),(12,1),(19,1)],"f0c040")
px(g,[(x,y) for x in (28,) for y in range(3,15)],"d8dce6"); px(g,[(29,y) for y in range(4,15)],"a8acb8")
px(g,[(27,15),(28,15),(29,15),(30,15)],"f0c040"); px(g,[(28,y) for y in range(16,20)]+[(29,y) for y in range(16,20)],"3a2a5a")
D["samurai"]=g
# GOLEM
g,C=make(25,0.12,0.5,top=8)
for (x,y) in [(9,12),(10,13),(10,14),(11,15),(22,11),(21,12),(21,13),(20,14),(5,22),(6,23),(26,19),(25,20),(13,10),(14,11)]: px(g,[(x,y)],"52f0ff")
for x in range(8,24):
    for y in range(7,11):
        if g[y][x] and (x*3+y)%4!=0 and y<=8+((x*5)%3): g[y][x]="4c9a3c"
for (x,y) in [(1,19),(2,19),(1,20),(2,20),(29,19),(30,19),(29,20),(30,20)]: px(g,[(x,y)],"6c6c78")
D["golem"]=g
# MUSICA
g,C=make(275,0.7,0.6,top=9)
for x in range(8,24): px(g,[(x,8)],"2a2238")
px(g,[(7,9),(24,9),(6,10),(25,10),(5,11),(26,11)],"2a2238")
for cx in (3,28):
    px(g,[(cx+a,y) for a in range(-1,2) for y in range(12,19)],"ff4fa0"); px(g,[(cx,y) for y in range(13,18)],"ffd0e8")
for (x,y) in [(3,3),(3,4),(3,5),(2,6),(3,6),(4,2),(5,3)]: px(g,[(x,y)],"ffd23c")
for (x,y) in [(27,2),(27,3),(27,4),(26,5),(27,5),(28,1),(29,1),(29,2)]: px(g,[(x,y)],"5ad2ff")
D["musica"]=g
# LUA
g,C=make(228,0.45,0.5,top=9)
for y in range(0,10):
    for x in range(9,23):
        d1=((x-15.5)**2+(y-4.5)**2)**.5; d2=((x-18.2)**2+(y-3.2)**2)**.5
        if d1<=4.8 and d2>3.8: g[y][x]="fff2b0" if d1<4 else "d8b860"
for (x,y) in [(5,6),(27,6),(3,13),(29,12),(24,2)]: px(g,[(x,y)],"fff8d8")
px(g,[(5,5),(5,7),(4,6),(6,6)],"c8c8ff")
D["lua"]=g
# SOL
g,C=make(38,0.95,0.6,top=9)
for k in range(11):
    a=math.pi*(k/10)
    for r in range(13,17):
        x=round(15.5-math.cos(a)*r); y=round(21-math.sin(a)*r*0.95)
        if 0<=y<32 and 0<=x<32 and g[y][x] is None: px(g,[(x,y)],"ffb020" if r<15 else "ff7a10")
D["sol"]=g
# HIDRA
g,C=make(160,0.6,0.45,top=11)
HB="2f8f6a";HL="5fd0a0";HO="12382a";
for (nx,top) in [(7,4),(15,1),(23,4)]:
    for y in range(top+4,13):
        px(g,[(nx-1,y),(nx+2,y)],HO); px(g,[(nx,y),(nx+1,y)],HB)
    px(g,[(nx+a,top+b) for a in range(-2,4) for b in range(0,4)],HL)
    px(g,[(nx-3,top+b) for b in range(4)]+[(nx+4,top+b) for b in range(4)]+[(nx+a,top-1) for a in range(-2,4)]+[(nx+a,top+4) for a in (-2,-1,2,3)],HO)
    px(g,[(nx-1,top+1),(nx+2,top+1)],"ffe03c"); px(g,[(nx,top+4),(nx+1,top+4)],"ff4040")
D["hidra"]=g
order=["abelha","doce","samurai","golem","musica","lua","sol","hidra"]
SC=4
img=Image.new("RGB",(len(order)*136+8,140),(30,32,48))
res={}
for i,k in enumerate(order):
    g=D[k]
    for y in range(32):
        for x in range(32):
            c=g[y][x]
            if c:
                rgb=tuple(int(c[j:j+2],16) for j in (0,2,4))
                for dy in range(SC):
                    for dx in range(SC): img.putpixel((4+i*136+x*SC+dx,4+y*SC+dy),rgb)
    res["s_"+k]=encode(g)
img.save("preview.png"); json.dump(res,open("art.json","w"))
