src=open("divinos6.py").read().split("from PIL import ImageDraw,ImageFont")[0];exec(src)
exec("def enc(g):"+open("div.py").read().split("def enc(g):")[1].split("art=json")[0])
import colorsys,math,random,numpy as np
from PIL import Image,ImageDraw
n=open("novos_out.py").read()
exec("def enc16"+n.split("def enc16")[1].split("E16=")[0])
H=lambda s:tuple(int(s[i:i+2],16) for i in(0,2,4))+(255,)
W=dict(o="2a2018",h="ffffff",a="f4ecdc",b="d8c8ac",c="a89070",g="ffd050",G="b07c18",e="2a2018")
B=dict(o="08060e",h="9a90c0",a="4c4468",b="332c4c",c="201a34",g="ffd050",G="b07c18",e="ff4058")
def ol(I,c):
    a=np.array(I);q=a[...,3]>0;d=q.copy();d[1:]|=q[:-1];d[:-1]|=q[1:];d[:,1:]|=q[:,:-1];d[:,:-1]|=q[:,1:];a[d&~q]=c;return Image.fromarray(a)
def lathe(P,rows,w=32,h=48,bottom=46):
    I=Image.new("RGBA",(w,h),(0,0,0,0));px=I.load();y=bottom-len(rows)+1
    for r in rows:
        gold=False
        if isinstance(r,tuple): r,gold=r[0],True
        for x in range(16-r,16+r):
            t=(x-(16-r)+.5)/(2*r)
            c=("g" if t<.7 else "G") if gold else ("b" if t<.10 else "h" if t<.26 else "a" if t<.58 else "b" if t<.82 else "c")
            px[x,y]=H(P[c])
        y+=1
    return I
BASE=[5,5,6,7,8,(9,),9,9,10,11,11,(12,),12,12,12]
def body_(top,neck,n): return neck
def peao(P):
    I=lathe(P,[3,5,6,7,7,7,7,7,6,5,(7,),7,4,4,4,4,5,5]+BASE);return I
def torre(P):
    I=lathe(P,[10,10,10,10,10,10,(10,),9,7,7,7,7,7,7,7,7,7,8,8]+BASE[3:]);px=I.load();y0=46-(19+12)+1
    for x in list(range(9,12))+list(range(15,17))+list(range(20,23)):
        for y in range(y0,y0+4): px[x,y]=(0,0,0,0)
    for y in range(y0+11,y0+16): px[15,y]=H(P["c"]);px[16,y]=H(P["c"])
    return I
def bispo(P):
    I=lathe(P,[(1,),(2,),(1,),2,3,5,6,7,7,8,8,7,6,5,(7,),8,5,4,4,4,4,4,5,5]+BASE);px=I.load();y0=46-(24+15)+1
    for k in range(6): 
        for q in(0,1): px[17+k,y0+10-k+q]=H(P["c"] if q else P["o"])
    return I
def dama(P):
    I=lathe(P,[(1,),(2,),(1,),9,9,9,8,8,7,(8,),7,5,5,4,4,4,4,4,4,5,5,6]+BASE);px=I.load();y0=46-(22+15)+1
    for x in range(6,26):
        k=(x-7)%4
        for y in range(y0+3,y0+6):
            if x in(7,25) or (k in(1,2) and y<y0+3+(2 if k==1 else 2)): 
                if abs(x-16)>1: px[x,y]=(0,0,0,0)
    for x in(8,12,19,23): px[x,y0+2]=H(P["g"]);px[x,y0+3]=H(P["g"])
    return I
def rei(P):
    I=lathe(P,[(1,),(1,),(4,),(4,),(1,),(1,),5,8,9,9,9,8,7,(8,),7,5,5,4,4,4,4,4,5,5,6]+BASE);return I
def cavalo(P):
    I=lathe(P,BASE[4:]);d=ImageDraw.Draw(I)
    sil=[(10,36),(11,31),(14,26),(15,23),(11,25),(7,26),(4,24),(4,21),(8,17),(10,12),(12,9),(12,5),(15,8),(17,5),(19,9),(23,13),(25,19),(25,27),(23,36)]
    d.polygon(sil,fill=H(P["a"]))
    d.polygon([(19,9),(23,13),(25,19),(25,27),(23,36),(19,36),(21,27),(20,18),(17,11)],fill=H(P["c"]))
    d.polygon([(17,11),(20,18),(21,27),(19,36),(16,36),(18,26),(17,18),(15,12)],fill=H(P["b"]))
    d.line((6,21,10,16),fill=H(P["h"]));d.line((11,14,12,11),fill=H(P["h"]));d.line((12,33,14,28),fill=H(P["h"]))
    d.rectangle((10,16,12,17),fill=H(P["e"]));d.point((10,16),fill=H("ffffff"));d.point((5,23),fill=H(P["o"]));d.line((5,25,9,24),fill=H(P["c"]))
    for y in(13,17,21,25,29): d.line((22 if y>14 else 20,y,25,y+1),fill=H(P["o"]))
    d.rectangle((10,35,22,36),fill=H(P["g"]))
    return I
F=[peao,torre,bispo,cavalo,dama,rei]
S=Image.new("RGBA",(256,256),(0,0,0,0))
for i,f in enumerate(F):
    for j,P in enumerate((W,B)): S.paste(ol(f(P),H(P["o"])),(i*34,j*50))
# impacto: poeira em anel 2 quadros e estrela de captura 3 quadros
for f in range(3):
    I=Image.new("RGBA",(40,24),(0,0,0,0));d=ImageDraw.Draw(I);r=8+f*5
    for a in range(0,360,30):
        x,y=20+math.cos(math.radians(a))*r,12+math.sin(math.radians(a))*r*.5;q=4-f;d.ellipse((x-q,y-q*.7,x+q,y+q*.7),fill=H(("fff8e8","d8c8ac","a89070")[f]))
    S.paste(I,(f*42,102))
# coroa dourada
I=Image.new("RGBA",(24,18),(0,0,0,0));d=ImageDraw.Draw(I);d.polygon([(2,4),(7,10),(12,2),(17,10),(22,4),(20,16),(4,16)],fill=H("ffd050"));d.line((4,14,20,14),fill=H("b07c18"));d.line((4,11,20,11),fill=H("fff0a0"));d.rectangle((11,11,13,13),fill=H("e0304c"))
S.paste(ol(I,H("3a2408")),(128,102))
S.resize((512,512),0).save("xad_fx.png")
def small(im): # 32x48 -> 32x32 para o Art (tiro)
    c=im.crop((2,14,30,48)).resize((26,32),0);g=[[None]*32 for _ in range(32)];p=c.load()
    for y in range(32):
        for x in range(26):
            if p[x,y][3]: g[y][x+3]="%02x%02x%02x"%p[x,y][:3]
    return g
def full(im):
    g=[[None]*48 for _ in range(48)];p=im.load()
    for y in range(48):
        for x in range(32):
            if p[x,y][3]: g[y][x+8]="%02x%02x%02x"%p[x,y][:3]
    return g
def encN(g):
    s=len(g);q=[];rows=[]
    for row in g:
        o="";i=0
        while i<s:
            c=row[i];j=i
            while j<s and row[j]==c:j+=1
            if c is None:kk="."
            else:
                if c not in q:q.append(c)
                kk=CH[q.index(c)]
            o+=kk+(str(j-i) if j-i>1 else "");i=j
        rows.append(o)
    return ",".join(q),"/".join(rows)
p,r=enc(D2["xadrez"])
SHM={}
def shc(c):
    h,l,s=colorsys.rgb_to_hls(*[int(c[i:i+2],16)/255 for i in(0,2,4)])
    if c in("ffffff","ff9db8","ffd050","e0304c","fffaf0","fff0b0"): return {"fffaf0":"d8fff4","ffd050":"ffd050"}.get(c,c)
    if s<.35 or l>.8 or l<.2:
        if l>.45: h,s=.46,.45   # metade clara: jade
        else: h,s=.96,.60;l=min(1,l*1.25+.03) # metade escura: rubi
    return "%02x%02x%02x"%tuple(int(round(v*255)) for v in colorsys.hls_to_rgb(h,l,s))
sp=",".join(shc(c) for c in p.split(","))
art=['\t["s_xadrez"] = { s = 32, p = "%s", r = "%s" },'%(p,r)]
for nm,f,P in(("t_xadrez",peao,W),("t_xadreztorre",torre,W),("t_xadrezbispo",bispo,B)):
    a,b=encN(full(ol(f(P),H(P["o"]))));art.append('\t["%s"] = { s = 48, p = "%s", r = "%s" },'%(nm,a,b))
open("xad_art.txt","w").write("\n".join(art));open("xad_shiny.txt","w").write('\txadrez = "%s",'%sp)
b=Image.new("RGBA",(256,130),(74,120,84,255));b.alpha_composite(S.crop((0,0,256,130)))
g2=decode(sp,r)
for q,g in enumerate((D2["xadrez"],g2)):
    for y in range(32):
        for x in range(32):
            if g[y][x]: b.putpixel((216+x,10+q*40+y),H(g[y][x]))
b.resize((1024,520),0).save("xad_v.png")
