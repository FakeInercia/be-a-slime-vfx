# ATLAS: folha de efeitos (planetas, sombra, anel, asteroide, rachadura) + arte do slime com e sem o planeta
src=open("l5_out.py").read()
import re
exec(src.split("# PACOTE 26x24")[0])
import math
S=Image.new("RGBA",(256,256),(0,0,0,0));CELLS={}
def disc(n,f):
    I=Image.new("RGBA",(n,n),(0,0,0,0));r=(n-1)/2
    for y in range(n):
        for x in range(n):
            d=math.hypot(x-r,y-r)
            if d<=r+.2: I.putpixel((x,y),H(f(x-r,y-r,d,r)))
    return I
def crater(cs):
    def f(x,y,d,r):
        for cx,cy,cr in cs:
            k=math.hypot(x-cx*r,y-cy*r)
            if k<cr*r: return "7c8098" if k<cr*r-1.6 else ("d8dcec" if y>cy*r else "5c6078")
        return "b0b4c8" if (int(x*3+y*7))%11 else "a0a4ba"
    return f
lua=disc(48,lambda x,y,d,r:"20222e" if d>r-1 else crater([(-.35,-.3,.26),(.4,.1,.32),(-.2,.5,.2),(.2,-.6,.16),(-.72,.2,.13)])(x,y,d,r))
def earth(x,y,d,r):
    if d>r-1: return "0c1c3c"
    n=math.sin(x*.26+1.3*math.sin(y*.2))+math.cos(y*.32+x*.08)
    if abs(y)>r*.82: return "f0f8ff"
    if abs(math.sin(y*.45+math.sin(x*.18)*2)-.95)<.06: return "ffffff"
    return ("3cb458" if n<.95 else "88d070") if n>.35 else ("2c74d8" if n<.2 else "60a8f8")
terra=disc(48,earth)
def jup(x,y,d,r):
    if d>r-1: return "3c1c10"
    if math.hypot((x-8)/1.6,y-7)<4.6: return "d84830" if math.hypot((x-8)/1.6,y-7)<3 else "f8c8a0"
    b=int((y+r+math.sin(x*.35)*1.4)/5.2)
    return ["e8a868","f8dca8","c87848","f0c080","a85c38","f8dca8","d89058","e8b878","b06840","e8a868"][b%10]
gig=disc(48,jup)
def fogo(x,y,d,r):
    if d>r-1: return "40080c"
    n=abs(math.sin(x*.3+math.sin(y*.35)*2)+math.cos(y*.3-x*.12))
    return "fff4b0" if n<.16 else "ffb030" if n<.38 else "f05820" if n<.62 else "7c1c18" if n<1.2 else "54100f"
bra=disc(48,fogo)
for k,(n,I) in enumerate((("lua",lua),("terra",terra),("gigante",gig),("brasa",bra))): put(n,I,k*49,0)
# luz e sombra fixas (o planeta gira por baixo)
I=Image.new("RGBA",(48,48),(0,0,0,0));r=23.5
for y in range(48):
    for x in range(48):
        dx,dy=x-r,y-r
        if math.hypot(dx,dy)<=r+.2:
            s=(dx+dy)/r
            if s>.95: I.putpixel((x,y),(6,8,30,150))
            elif s>.5: I.putpixel((x,y),(6,8,30,80))
            elif math.hypot(dx+10,dy+10)<5: I.putpixel((x,y),(255,255,255,170))
            elif s<-.75: I.putpixel((x,y),(255,255,255,60))
put("luz",I,196,0)
# anel de saturno (metade de tras e da frente)
for half in (0,1):
    I=Image.new("RGBA",(84,30),(0,0,0,0))
    for y in range(30):
        for x in range(84):
            d=math.hypot((x-41.5)/41.5,(y-14.5)/14.5)
            if .72<d<1 and (y>=15)==bool(half): I.putpixel((x,y),H("5c3c10" if d>.965 or d<.75 else "ffe890" if d>.9 else "e8b440" if d>.82 else "b07818"))
    put(["aneltras","anelfrente"][half],I,half*85,50)
# asteroide / fragmento 20
def ast(x,y,d,r):
    if d>r-1+.8*math.sin(math.atan2(y,x)*5): return "241810"
    if math.hypot(x-2,y-2)<2.6 or math.hypot(x+4,y+1)<1.7: return "5c4430"
    return "c89868" if x+y<-4 else "94704c" if x+y<5 else "6c5038"
put("pedra",disc(20,ast),172,50)
# rachadura no chao
import random
random.seed(7);I=Image.new("RGBA",(96,60),(0,0,0,0));d=ImageDraw.Draw(I)
for k in range(11):
    a=k/11*6.283+random.random()*.3;x,y=48.,30.
    for q in range(5):
        L=(5.2 if q<4 else 4);nx,ny=x+math.cos(a)*L*1.75,y+math.sin(a)*L
        d.line((x,y,nx,ny),fill=H("20140c"),width=max(1,4-q))
        if q<3: d.line((x,y,nx,ny),fill=H("ff9830" if q<2 else "a03c18"),width=max(1,2-q))
        x,y=nx,ny;a+=random.uniform(-.45,.45)
put("racha",I,0,82)
S.resize((512,512),0).save("l6_fx.png");print(CELLS)
# ---- arte do slime
e=open("leva5e.py").read();pre=e.split("D2={}")[0] if "D2={}" in e else None
ns={}
code=e.split("# 7 ATLAS")[0];atl="# 7 ATLAS"+e.split("# 7 ATLAS")[1].split("# 8 CARTUCHO")[0]
exec(code+atl,ns);A=[r[:] for r in ns["D2"]["atlas"]]
# sem planeta: braços abertos e so o gramado amassado
vaz=atl
i=vaz.index("for y in range(32):");j=vaz.index("arm=[")
vaz=vaz[:i]+vaz[j:]
ns2={};exec(code+vaz,ns2);V=[r[:] for r in ns2["D2"]["atlas"]]
def sh(c):
    h,l,s=hls(c)
    if s<.12: return c
    if h<.2: return rgb(.74,l*.9,s*.75)      # corpo dourado vira roxo cosmico
    if .2<=h<.45: return rgb(.88,l,s)        # terra vira rosa
    if .45<=h<.7: return rgb(.5,l*.95,s*.8)  # mar turquesa
    return c
exec("\n".join(l for l in src.split("\n") if l.startswith("def L(")))
R=[ "................","................","....ooooo.......","...oaaabbo......","..oaabbbbbo.....","..oabbddbbbo....",".oaabdddbbbbo...",".oabbbdbbbbco...",".obbbbbbbdbco...",".obbdbbbbbcco...","..obbbbbbcco....","..obbbdbccco....","...occcccco.....","....oooooo......","................","................"]
SP={"o":"241810","a":"e0b888","b":"a87c54","c":"6c5038","d":"5c4430"}
out=[];shi=[]
for id,g in(("atlas",A),("atlasvazio",V)):
    p,r=enc(g);sp=",".join(sh(c) for c in p.split(","))
    out.append('\t["s_%s"] = { s = 32, p = "%s", r = "%s" },'%(id,p,r));shi.append('\t%s = "%s",'%(id,sp))
a,b=enc16(R,SP);out.append('\t["t_atlas"] = { s = 16, p = "%s", r = "%s" },'%(a,b))
open("l6_art.txt","w").write("\n".join(out)+"\n");open("l6_shiny.txt","w").write("\n".join(shi)+"\n")
v=Image.new("RGBA",(256,256),(74,120,84,255));v.alpha_composite(S)
for q,(g,f) in enumerate(((A,None),(V,None),(A,sh),(V,sh))):
    for y in range(32):
        for x in range(32):
            c=g[y][x]
            if c: v.putpixel((100+q*36+x,90+y),H(f(c) if f else c))
v.crop((0,0,256,150)).resize((1024,600),0).save("l6_v.png")
