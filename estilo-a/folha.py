import random,glob
from est import R
from dec import A
from px import *
from PIL import ImageFont
FT="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FT=FT if glob.glob(FT) else glob.glob("/usr/share/fonts/**/*Bold*.ttf",recursive=True)[0]
R["0"]=[A[k] for k in("normal_1","archer","tank_1")]
f=ImageFont.truetype(FT,34); f2=ImageFont.truetype(FT,20)
rows=[("0","COMO É HOJE",2),("A","A · HERÓIS SOMBRIOS",1),("B","B · MINI AVENTUREIROS",2),("C","C · CAÇADORES DE SLIME",1),("AC","A + C · SOMBRIOS COM TROFÉUS",1)]
Z=4; RH=80*Z+56
B=Image.new("RGB",(288*Z,RH*5),H("1a1c28")); d=ImageDraw.Draw(B)
for j,(k,t,m) in enumerate(rows):
    d.rectangle((0,j*RH+50,288*Z,(j+1)*RH-6),fill=H(["4a4e58","5a6472","5a6472","5a6472","5a6472"][j])); d.text((20,j*RH+6),t,font=f,fill="white")
    for i,s in enumerate(R[k]):
        s=s.resize((s.width*Z*m,s.height*Z*m),0); x=int((i+.5)*96*Z-s.width/2); y=(j+1)*RH-14-s.height
        d.ellipse((x+s.width*.12,y+s.height-26,x+s.width*.88,y+s.height+2),fill=H("3a424e")); B.paste(s,(x,y),s)
B.save("estilos_inimigos.png")
# mesma horda dentro do jogo, um quadro por estilo (inimigo ~ mesmo tamanho na tela)
def cena(k):
    random.seed(4); W,Hh=640,380; im=Image.new("RGB",(W,Hh),H("2f6b34")); d=ImageDraw.Draw(im)
    for _ in range(60):
        x,y,r=random.randint(0,W),random.randint(0,Hh),random.randint(15,60); d.ellipse((x-r,y-r//2,x+r,y+r//2),fill=H(random.choice(["2a6230","35763a"])))
    for _ in range(260):
        x,y=random.randint(0,W),random.randint(0,Hh); d.line((x,y,x+2,y-4),fill=H("4a9a4a"),width=2)
    L=[]
    for _ in range(400):
        x,y=random.randint(30,W-30),random.randint(70,Hh-8)
        if abs(x-320)/105+abs(y-215)/75<1 or any(abs(x-a)<46 and abs(y-b)<30 for a,b,_ in L): continue
        L.append((x,y,random.choice([0,0,0,1,2])))
    L.append((320,240,"s"))
    for x,y,q in sorted(L,key=lambda v:v[1]):
        s=A["s_agua"] if q=="s" else R[k][q]
        if q=="s": s=s.resize((64,64),0)
        elif k in("0","B"): s=s.resize((s.width*2,s.height*2),0)
        if q!="s" and ((x>320)==(k=="0")): pass
        if q!="s" and k!="0" and x<320: s=s.transpose(0)
        w=22; d.ellipse((x-w,y-7,x+w,y+5),fill=H("1c4422")); im.paste(s,(int(x-s.width/2),y-s.height),s)
    return im
G=Image.new("RGB",(1300,1190),H("1a1c28")); d=ImageDraw.Draw(G)
for i,(k,t) in enumerate((("A","A · SOMBRIOS"),("B","B · MINI"),("C","C · CAÇADORES"),("AC","A + C"),("0","HOJE"))):
    x,y=[(5,5),(655,5),(5,395),(655,395),(330,785)][i]; G.paste(cena(k),(x,y)); d.text((x+12,y+8),t,font=f2,fill="white",stroke_width=4,stroke_fill="black")
G.crop((0,0,1300,1170)).save("estilos_na_horda.png")
