src=open("novos8.py").read()
exec(src.split("# 1 PIPOCA")[0])
def paint(g,fn):
    b=body(g)
    for y in range(32):
        for x in range(32):
            if b(x,y):
                c=fn(x,y,g[y][x])
                if c: g[y][x]=c
def mul(c,k): return "%02x%02x%02x"%tuple(max(0,min(255,int(int(c[i:i+2],16)*k))) for i in(0,2,4))
# 1 MEDUSA
g=shift(130,0.55,-0.1)
P={"o":"0c2a1c","g":"2c8c50","G":"6cd880","y":"ffd84a","r":"ff3c5c","Y":"fff4b0","d":"b8861c","p":"b050f0"}
s1=["..oooo..",".oGGGgo.","oGyoGGgo","ooGGGggo","r.oooggo","....oggo","...oggo.","..oggo..","..oggo..","...oggo."]
s2=[".oooo..","oGGGgo.","oGyogo.","oGGGgo.",".ooogo.","r..ogo.","..oggo.",".oggo..",".oggo.."]
draw(g,s1,P,1,5);draw(g,mirror(s1),P,23,5)
draw(g,s2,P,8,0);draw(g,mirror(s2),P,17,0)
draw(g,["oooooooooooooooo","oyYyyyyrryyyyyyo","oddyddyrrydddydo",".oooooooooooooo."],P,8,10)
paint(g,lambda x,y,c: mul(c,.82) if y>=24 and (x+(y%2)*2)%4==0 else None)
eyes(g,"ffd84a","0c2a1c","fff4b0");D2["medusa"]=g
# 2 XADREZ: metade branco, metade preto
g=shift(40,0.12,0.2)
paint(g,lambda x,y,c: mul(c,.30) if x>=16 else None)
paint(g,lambda x,y,c: ("2a2630" if (x//3+y//3)%2 else "f6efe0") if y>=26 else None)
P={"o":"14101a","w":"fffaf0","W":"d8ccb8","k":"3a3444","K":"6a6078","y":"ffd050","r":"e0304c"}
cr=["........oo........",".......oyyo.......",".....oooyyooo.....",".....oyyyyyyo.....",".....oooyyooo.....",".oo....oyyo....oo.","owwo..owwkko..okko","owwwooowwkkoookkko","owwwwwowwkkokkkkKo",".owwwwwwwkkkkkkKo.",".oWwwwwwwkkkkkkKo.","..oyyyyyryyyyyyo..","..oooooooooooooo.."]
draw(g,cr,P,7,0)
eyes(g,"e0a020","14101a","fff0b0");D2["xadrez"]=g
# 3 MAQUINISTA
g=shift(8,0.65,-0.18)
P={"o":"14080c","k":"2c2c38","K":"5c5c70","y":"ffc83c","Y":"fff4b0","r":"d83030","s":"e8e8f0","S":"b8b8c8","g":"888898","b":"2c4c9c","B":"5c84dc"}
draw(g,["..sss...",".sssSs..","ssSssSSs",".SsS.sS.","......S."],P,17,0)
chim=["ooooooo","oKKkkko","ooooooo",".oKkko.",".oyyyo.",".oKkko."]
draw(g,chim,P,18,5)
cap=["..oooooooo..",".oBbbBbbBbo.","oBbbBbbBbbbo","oBbbBbbBbbbo","oyyyyyyyyyyo","oooooooooooo"]
draw(g,cap,P,6,7)
draw(g,[".oooooo.","oyyyyyyo","oyYYYYyo","oyYYYYyo","oyyyyyyo",".oooooo."],P,12,11)
draw(g,["oooooooooooooooooooooooo","oyyyyyyyyyyyyyyyyyyyyyyo",".ogKogKogKogKogKogKogKo.","..okgokgokgokgokgokgko..","...oooooooooooooooooo..."],P,4,27)
eyes(g,"ffc83c","14080c","fff4b0");D2["maquinista"]=g
# 4 ANUBIS
g=shift(230,0.35,-0.28)
P={"o":"080810","k":"1c1c30","K":"3c3c60","y":"f0b428","Y":"fff0a0","d":"a87414","b":"2c6cd8","B":"70b4ff","p":"8c3c5c","r":"e03c3c"}
ear=["...oo...","..oKko..","..oKko..",".oKpko..",".oKpko..",".oKppko.","oKkppko.","oKkppkko","oyYyyyyo","oKkkkkko"]
draw(g,ear,P,6,0);draw(g,mirror(ear),P,18,0)
draw(g,[".oooooooooooooooooo.","oyYyybbyyyrryyybbyyo","oddybbdyyrRryydbbydo".replace("R","B"),".oooooooooooooooooo."],P,6,9)
# nemes: o pano listrado cai pelo proprio corpo, dos dois lados do rosto
def nem(x,y,c):
    d=abs(x-15.5); edge=6.6+(y-13)*0.24
    if y<13 or y>29 or d<edge: return None
    if d<edge+1: return "080810"
    k=(y+int(d*0.5))%4
    return ("f0b428","d89c20","2c6cd8","2458b0")[k] if y<29 else "a87414"
paint(g,nem)
eyes(g,"f0b428","080810","fff0a0")
b=body(g)
draw(g,["..ooo..",".oyYyo.",".oy.yo.".replace(".y","oy"),".oyyyo.","oyyYyyo","oooyooo","..oyo.."],P,13,25)
D2["anubis"]=g
# 5 RABISCO: folha de caderno desenhada a lapis
g=shift(210,0.05,0.42)
b=body(g)
for y in range(32):
    for x in range(32):
        if g[y][x]:
            c=g[y][x]; l=sum(int(c[i:i+2],16) for i in(0,2,4))/3
            if T[y][x] in (K,J,I,L): g[y][x]="fcfcf8" if l>150 else "d4d8e4"
paint(g,lambda x,y,c: "a8ccf4" if y%4==1 else ("ff9ca8" if x==6 else None))
# contorno de lapis torto
for y in range(32):
    for x in range(32):
        if b(x,y) and any(not(0<=x+a<32 and 0<=y+c<32 and g[y+c][x+a]) for a,c in((1,0),(-1,0),(0,1),(0,-1))): g[y][x]="1c1c28"
P={"o":"1c1c28","y":"ffc83c","Y":"ffe890","d":"d88c1c","p":"ff8ca0","s":"c8c8d8","w":"f8dcb0","r":"e83c4c","b":"3c6cf0","g":"3cb45c"}
pen=["............ooo.","...........oppPo".replace("P","p"),"..........osspo.",".........oyoso..","........oyYyo...",".......oyYdo....","......oyYdo.....",".....oyYdo......","....owYdo.......","....owwo........","....ooo.........","....o..........."]
draw(g,pen,P,15,0)
draw(g,["r...r","r.r.r","rrrrr","rrrrr"],P,8,8)
eyes(g,"1c1c28","1c1c28","fcfcf8")
for pts,c in(([(5,25),(6,24),(7,25),(8,24)],"ff6c80"),([(23,25),(24,24),(25,25),(26,24)],"ff6c80")):
    for x,y in pts: g[y][x]=c
D2["rabisco"]=g
# 6 HEROI ENGOLIDO: slime que comeu o Heroi, espada cravada e capa
g=shift(265,0.45,-0.3)
P={"o":"0c0818","s":"dce8ff","S":"8ca4d8","g":"5c6c98","y":"ffcc40","Y":"fff4b0","d":"b07c18","r":"d02c44","R":"ff6c74","v":"b050ff","V":"e8b8ff","m":"6c1c30"}
cape=["..ooo.....",".orRro....",".orRrro...","orRrrrro..","orRrrrrro.","orrrrrrro.","ormrrmrro.","ormrrmrmo.","ormormrmo.",".oo.oo.oo."]
draw(g,cape,P,0,17,True);draw(g,mirror(cape),P,22,17,True)
sw=["...oyo...","..oyYyo..","...odo...","...oro...","...oRo...","...oro...","oooooooo.","oyYyyydo.","ooosSooo.","..osSgo..","..osSgo..","..osSgo..","..ovVvo.."]
sw=[r.ljust(9,".") for r in sw]
draw(g,sw,P,12,0)
dot(g,[(16,13),(17,14),(17,15),(18,16),(19,16),(15,14),(14,15),(13,15),(12,16),(20,15),(21,14),(11,15)],"e070ff")
dot(g,[(10,14),(22,13)],"8c30d8")
P2={"o":"0c0818","y":"ffcc40","Y":"fff4b0","d":"b07c18"}
wing=["oo....","oYoo..","oyYYo.",".oyyYo","oYyyyo",".oydyo","..oooo"]
draw(g,wing,P2,1,10);draw(g,mirror(wing),P2,25,10)
eyes(g,"ff2c50","0c0818","ffc0d0")
b=body(g)
for x,y in((20,21),(21,21),(22,21),(20,22),(21,22),(22,22),(20,23),(21,23),(22,23)):
    if g[y][x] in("ff2c50",): g[y][x]="58c8ff"
D2["heroi"]=g
from PIL import ImageDraw,ImageFont
S=8;names=list(D2);lab=["1 Medusa","2 Xadrez","3 Maquinista","4 Anúbis","5 Rabisco (secreto)","6 Engole-Herói (secreto)"]
try: F=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",18)
except Exception: F=ImageFont.load_default()
W0,H0=290,310
img=Image.new("RGB",(3*W0,2*H0),(74,120,84));dr=ImageDraw.Draw(img)
for i,k in enumerate(names):
    ox,oy=(i%3)*W0+17,(i//3)*H0+10
    for y in range(32):
        for x in range(32):
            c=D2[k][y][x]
            if c: img.paste(tuple(int(c[j:j+2],16) for j in(0,2,4)),(ox+x*S,oy+y*S,ox+x*S+S,oy+y*S+S))
    dr.text((ox+128,oy+276),lab[i],font=F,fill=(255,255,255),anchor="mm",stroke_width=2,stroke_fill=(20,30,24))
img.save("divinos6.png")
