# DESAFIO DO DIA: icones das 10 regras (32x32) + bomba da batata quente
import math
from PIL import Image,ImageDraw
def H(h,a=255): return tuple(int(h[i:i+2],16) for i in(0,2,4))+(a,)
def new(w=32,h=32):
    I=Image.new("RGBA",(w,h),(0,0,0,0));return I,ImageDraw.Draw(I)
def ol(I,c="1a1020"):
    w,h=I.size;s=I.load();O=I.copy();o=O.load()
    for y in range(h):
        for x in range(w):
            if s[x,y][3]==0 and any(0<=x+a<w and 0<=y+b<h and s[x+a,y+b][3]>120 for a,b in((1,0),(-1,0),(0,1),(0,-1))): o[x,y]=H(c)
    return O
def helm(d,x,y,s,c="a0a8c0",l="e0e6f4",k="282838",p="e03c50"):
    d.rectangle((x,y+s*.3,x+s,y+s),fill=H(c));d.pieslice((x,y,x+s,y+s*.7),180,360,fill=H(c));d.rectangle((x,y+s*.3,x+s*.25,y+s),fill=H(l));d.rectangle((x+s*.15,y+s*.45,x+s*.9,y+s*.6),fill=H(k));d.rectangle((x+s*.45,y-s*.2,x+s*.6,y+s*.15),fill=H(p))
L=[]
I,d=new();helm(d,3,7,24);L.append(ol(I))
I,d=new()
for x,y in((2,4),(12,3),(22,5),(6,14),(17,13),(1,23),(12,23),(22,22)): helm(d,x,y+1,7)
L.append(ol(I))
I,d=new()
for y,w in((9,12),(15,16),(21,11)): d.rectangle((1,y,1+w,y+2),fill=H("80d8ff"))
d.pieslice((10,7,30,31),180,360,fill=H("50c860"));d.rectangle((10,19,30,24),fill=H("389848"));d.pieslice((13,9,24,24),190,280,fill=H("a0f0a8"));d.rectangle((20,15,21,18),fill=H("102018"));d.rectangle((26,15,27,18),fill=H("102018"));L.append(ol(I))
I,d=new();d.ellipse((4,4,27,27),fill=H("b8ecff"));d.ellipse((7,6,16,14),fill=H("ffffff"));d.line((17,4,14,12,20,16,15,22,18,27),fill=H("2c6890"),width=2);d.line((20,16,27,14),fill=H("2c6890"),width=1);d.line((14,12,6,17),fill=H("2c6890"),width=1);L.append(ol(I,"143c5c"))
I,d=new()
P=[]
for q in range(16):
    a=q/16*6.283-1.57;r=14 if q%2==0 else 7;P.append((15.5+math.cos(a)*r,15.5+math.sin(a)*r))
d.polygon(P,fill=H("ff9830"));d.ellipse((9,9,22,22),fill=H("ffe070"));d.polygon([(17,8),(11,17),(15,17),(13,24),(21,14),(16,14)],fill=H("ffffff"));L.append(ol(I,"6c2808"))
I,d=new();d.rectangle((1,1,30,30),fill=H("0c0a18"));d.ellipse((6,6,25,25),fill=H("40406c"));d.ellipse((9,9,22,22),fill=H("70b070"));d.pieslice((11,12,20,24),180,360,fill=H("60e080"));d.rectangle((11,18,20,19),fill=H("389858"));d.point((14,16),fill=H("000000"));d.point((17,16),fill=H("000000"));L.append(I)
I,d=new();d.ellipse((4,9,24,29),fill=H("30303c"));d.ellipse((7,12,13,17),fill=H("8088a0"));d.rectangle((13,6,18,11),fill=H("70748c"));d.line((16,6,21,3,25,5),fill=H("d8a040"),width=2);d.ellipse((23,2,29,8),fill=H("ff6020"));d.ellipse((25,4,28,7),fill=H("ffe860"));bomba=ol(I);L.append(bomba)
I,d=new();d.rectangle((3,14,28,28),fill=H("a8642c"));d.pieslice((3,5,28,24),180,360,fill=H("c88040"));d.rectangle((3,13,28,15),fill=H("ffd050"));d.rectangle((3,15,5,28),fill=H("ffd050"));d.rectangle((26,15,28,28),fill=H("ffd050"));d.rectangle((13,12,18,19),fill=H("fff0a0"));d.rectangle((15,15,16,17),fill=H("4c2c08"));L.append(ol(I,"3c1c08"))
I,d=new()
for x,y,a,b in((1,3,"50a8ff","a8d8ff"),(15,15,"ff6858","ffb8a8")):
    d.pieslice((x,y,x+15,y+20),180,360,fill=H(a));d.rectangle((x,y+10,x+15,y+13),fill=H(a));d.pieslice((x+2,y+2,x+9,y+12),190,280,fill=H(b));d.rectangle((x+5,y+7,x+5,y+9),fill=H("101018"));d.rectangle((x+10,y+7,x+10,y+9),fill=H("101018"))
d.arc((14,2,28,16),250,30,fill=H("ffe070"),width=2);d.polygon([(25,10),(31,10),(28,14)],fill=H("ffe070"));d.arc((3,16,17,30),70,210,fill=H("ffe070"),width=2);d.polygon([(1,21),(7,21),(4,17)],fill=H("ffe070"));L.append(ol(I))
I,d=new();d.rectangle((1,12,30,30),fill=H("e04818"));
for x in range(1,31):
    t=int(10+3*math.sin(x*.8));d.line((x,t,x,14),fill=H("ffb030"))
for x,y,r in((7,20,3),(18,24,4),(25,18,2)): d.ellipse((x-r,y-r,x+r,y+r),fill=H("ff9030"));d.ellipse((x-r+1,y-r+1,x+r-2,y+r-2),fill=H("ffe070"))
d.polygon([(12,9),(16,1),(19,6),(22,3),(23,10)],fill=H("ff7020"));d.polygon([(15,10),(17,5),(20,10)],fill=H("ffe070"));L.append(ol(I,"581008"))
S=Image.new("RGBA",(180,72),(0,0,0,0))
for i,x in enumerate(L): S.paste(x,((i%5)*36,(i//5)*36))
S.resize((360,144),0).save("icones.png")
v=Image.new("RGBA",S.size,(40,44,64,255));v.alpha_composite(S);v.resize((1080,432),0).save("v.png")
