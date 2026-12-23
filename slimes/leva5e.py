import math
src=open("divinos6.py").read()
exec(src.split("# 1 MEDUSA")[0])
D2={}
# 1 KITSUNE: raposa branca, leque de caudas com fogo azul, marcas vermelhas
g=[[None]*32 for _ in range(32)]
base=shift(20,0.10,0.36)
for k,a in enumerate((-78,-52,-26,0,26,52,78)):
    r=math.radians(a-90)
    for t in range(0,40):
        q=t/39; L=16.5-abs(k-3)*.3; cx=15.5+math.cos(r)*L*q; cy=17+math.sin(r)*L*q
        w=1.0+1.7*math.sin(min(1,q*1.05)*math.pi)
        for y in range(32):
            for x in range(32):
                d=math.hypot(x-cx,y-cy)
                if d<w:
                    c="fff4ec" if d<w*.6 else "f0c8b0"
                    if q>.86: c="58c8ff" if d<w*.7 else "2870e0"
                    if q>.9 and d<w*.5: c="e0ffff"
                    g[y][x]=c
s=[r[:] for r in g]
for y in range(32):
    for x in range(32):
        if not s[y][x] and any(0<=x+a<32 and 0<=y+c<32 and s[y+c][x+a] for a,c in((1,0),(-1,0),(0,1),(0,-1))): g[y][x]="3c1428"
for y in range(32):
    for x in range(32):
        if base[y][x]: g[y][x]=base[y][x]
P={"o":"3c1428","w":"fff8f4","p":"ff6c80","s":"f0c8b8","r":"e02c40"}
ear=["o......","oo.....","owoo...","owpoo..","owppwo.","owppwwo","owwwwwo"]
draw(g,ear,P,5,8);draw(g,mirror(ear),P,20,8)
eyes(g,"ffb820","3c1010","fff4b0")
b=body(g)
for x,y in((15,16),(16,16),(14,15),(17,15),(15,17),(16,17),(7,24),(8,25),(6,26),(24,24),(23,25),(25,26)): g[y][x]="e02c40"
D2["kitsune"]=g
# 2 RAINHA DE COPAS
g=shift(350,0.7,-0.05)
P={"o":"24080c","r":"e02440","R":"ff7088","w":"ffffff","s":"e4d8dc","k":"1c1418","y":"ffc83c","Y":"fff4b0","d":"b87c18"}
fan=[".ooo...........ooo.","owwwoo.......oowwwo","owrwwwoo...oowwwkwo","owrrwwwwo.owwwwkkwo".replace("k","k"),".owrwwwwwowwwwwkwo.","..owwwwwwowwwwwwo..","...owwwwwowwwwwo...","....oowwwowwwoo...."]
draw(g,fan,P,6,1)
cr=["o...o..oo..o...o","oyo.oooYYooo.oyo","oyyooyyRryyooyyo","oyYyyyrrrryyyYyo","oyyyyyyrryyyyydo","odddddddddddddddo"[:16],"oooooooooooooooo"]
draw(g,cr,P,8,8)
b=body(g)
paint(g,lambda x,y,c:("fff4f4" if (x+y)%2==0 and y==24 else ("1c1418" if (x//2+y)%2 else "ffffff")) if y>=27 else None)
h=["oo.oo","rRrrr","rrrrr",".rrr.","..r.."]
h=[r.replace("o","r") for r in h]
draw(g,h,P,4,18);draw(g,h,P,23,18)
eyes(g,"ffd050","24080c","fffbd0");D2["copas"]=g
# 3 ABOBORA: cavaleiro sem cabeca: abobora acesa flutuando presa por chama no pescoco
g=shift(270,0.35,-0.32)
P={"o":"281008","a":"f08020","A":"ffb050","d":"b85010","y":"ffe860","Y":"ffffd0","g":"3c8c30","G":"70c850"}
ab=["..........ogGo..........",".........ogGo...........",".....ooooogGooooo.......","...ooAAaodaaadoaaoo.....","..oAAaaaodaaaadoaado....",".oAAaaaodaaaaadoaaado...",".oAayaaodaaaaadoaydao...","oAayYyaodaaaaadoayYydo..","oAyYYYyodaaaaadyYYYydo..","oAaaaaaodaayaadoaaaado..","oAyaaaaodaaaaaaoaaaydo..",".oyYyayYyayYyayYyayYo...",".odyYYyYYyYYyYYyYYydo...","..odadyddyddyddydado....","...oodddddddddddooo....."]
draw(g,ab,P,4,0)
b=body(g)
P2={"o":"140c20","p":"8c3cd8","v":"c88cff"}
draw(g,["opo..opo..opo..opo..op","pvpoopvpoopvpoopvpoopv","ppppppppppppppppppppp."],P2,5,14)
for y in range(18,31):
    for x in range(32):
        if b(x,y) and (abs(x-15.5)>11-(y-18)*.12): g[y][x]="6c1c30"
eyes(g,"ffa020","180820","ffe8a0");D2["abobora"]=g
# 4 CIRCO: tenda listrada na cabeca, nariz vermelho, bolas
g=shift(200,0.08,0.38)
P={"o":"301028","r":"e8304c","R":"ff8090","w":"fff8f0","s":"e0d0d0","y":"ffd040","Y":"fff8c0","b":"3078f0","g":"30c060"}
tent=["..........oyyo..........","..........oyyyo.........","..........oo............",".........oRwo...........","........oRwwro..........".replace("wwro","wwro"),".......oRrwwrso.........","......oRrwwwrrso........",".....oRrrwwwrrsso.......","...ooRrrwwwwrrrwsoo.....",".ooRrrrwwwwwrrrwwssroo..","oRrrrrwwwwwwrrrrwwwsrro.","oyoyyoyyoyyoyyoyyoyyoyo.",".oo.ooo.oo.ooo.oo.oo.o.."]
draw(g,tent,P,4,1)
b=body(g)
for cx,cy,c in((6,27,"e8304c"),(13,28,"ffd040"),(20,28,"3078f0"),(26,27,"30c060")):
    for x in range(cx-1,cx+2):
        for y in range(cy-1,cy+2):
            if g[y][x] if y<32 else 0: g[y][x]=c
    if g[cy-1][cx-1]: g[cy-1][cx-1]="ffffff"
eyes(g,"3078f0","101830","c0e0ff")
for x in range(14,18):
    for y in(24,25,26): g[y][x]="e8304c"
g[24][14]="ffb0b8"
for x,y in((9,17),(9,18),(22,17),(22,18)): g[y][x]="e8304c" if y==18 else "3078f0"
D2["circo"]=g
# 5 BRUXA
g=shift(130,0.42,-0.1)
P={"o":"140c20","v":"5c2c9c","V":"9860e0","d":"3c1c6c","y":"ffc83c","Y":"fff4b0","g":"60e040","G":"c0ff90","b":"8c5424","B":"c88c48","k":"24202c","K":"5c586c"}
hat=["...............oooo.....","............oooVvdo.....","..........ooVvvdoo......",".........oVvvvdo........","........oVvvvvdo........","........oVvvvvddo.......",".......oVvvvvvvdo.......",".......oyyyoooyydo......",".......oyyyoYoyyyo......","......ovvvvooovvvdo.....",".oooooVvvvvvvvvvvvooooo.","oVVvvvvvvvvvvvvvvvvvvddo",".ooddddddddddddddddddoo.","...oooooooooooooooooo..."]
draw(g,hat,P,4,0)
cal=["..gG..gg.","gGg.gGGg.",".oooooooo","oKgGggGgo","okkkkkkko","oKkkkkkko",".okkkkko.",".oo...oo."]
draw(g,cal,P,22,23)
for i in range(14):
    x,y=1+i//3,30-i
    if g[y][x] is None or True: g[y][x]="8c5424";
draw(g,["oBBo","BbBb","BbBb","oBbo"],P,0,13)
eyes(g,"ffb0f0" if False else "e050d0","1c0c20","ffd0ff");D2["bruxa"]=g
# 6 CONDE: capa de gola alta, morcegos, presas
g=shift(345,0.10,0.18)
P={"o":"14080c","k":"2c1c28","K":"54384c","r":"c81c30","R":"f05060","w":"ffffff","y":"ffc83c"}
col=["oo..........................oo","oKoo......................oorKo"[:30],"okrKoo..................ooKrko","okRrkkoo..............ookkrRko","okRrrrkkoo..........ookkrrrRko",".okRrrrrrko........okrrrrrRko.",".okRrrrrrro........orrrrrrRko.","..okRrrrrro........orrrrrRko..","..okRrrrrro........orrrrrRko..","...okRrrro..........orrrRko...","...okRrro............orrRko...","....okRro............orRko...."]
draw(g,col,P,1,9,True)
hair=["......oooooooo......","....ookkkKKkkkoo....","...okkKKkkkkKkkko...","..okkKkkkkkkkkkkko..",".okkkkkkkkkkkkkkkko.",".okkkko.okko.okkkko.",".okko....oo....okko.","..oo............oo.."]
draw(g,hair,P,6,8)
bat=["o.....o","oo.o.oo","ooooooo",".okoko.","..ooo.."]
bat=["k..o..k","kk.k.kk","kkrkrkk",".kkkkk.","..k.k.."]
draw(g,["k......k","kk....kk","kkk.kkkk","kkkkkkkk","kkrkkrkk",".kkkkkk.","..k..k.."],{"k":"3c2050","r":"ff3048"},12,2)
eyes(g,"f02840","24040c","ffb0b8")
for x in(13,18): g[26][x]="ffffff";g[27][x]="ffffff"
draw(g,["oo.oo","orRro","oo.oo"],P,13,28)
D2["conde"]=g
# 7 ATLAS: carrega o planeta
g=shift(42,0.65,-0.05)
for y in range(32):
    for x in range(32):
        dx,dy=x-15.5,y-8; d=math.hypot(dx,dy)
        if d<8.6 and y<16:
            if d>7.6: c="0c1c3c"
            else:
                n=math.sin(x*.75+1.3*math.sin(y*.6))+math.cos(y*.95+x*.25)
                c="3cb458" if n>.45 else "2c74d8"
                if dx+dy<-6: c="8ce890" if n>.45 else "70b0ff"
                if dx+dy>6: c="1c7034" if n>.45 else "1c4890"
                if abs(n+.6)<.12: c="ffffff"
            g[y][x]=c
P={"o":"4c2c08","y":"ffc83c","Y":"fff4b0","d":"b07818","g":"58b040","G":"a0e070"}
for t in range(60):
    a=t/60*2*math.pi; x=round(15.5+12*math.cos(a)); y=round(8+3.2*math.sin(a))
    if 0<=x<32 and (math.sin(a)>0 or math.hypot(x-15.5,y-8)>8.4): g[y][x]="ffd860" if t%4 else "ffffff"
arm=["..ooo","..oYo","..oyo",".oyyo",".oyo.","oyyo.","oyo..","oydo.",".oo.."]
C={"o":g[24][2] or "5c3c08","Y":"fff0a0","y":"e8b440","d":"b07818"}
draw(g,arm,{**C,"o":"5c3c10"},4,12);draw(g,mirror(arm),{**C,"o":"5c3c10"},23,12)
draw(g,["oGo.oGo.oGo.oGo.oGo","oggoggoggoggoggoggo"],{"o":"285018","g":"58b040","G":"a0e070"},7,16)
eyes(g,"2c84e0","0c1c34","c0e8ff");D2["atlas"]=g
# 8 CARTUCHO: corpo de cartucho com etiqueta, tela glitch
g=shift(250,0.08,0.12)
P={"o":"14141c","g":"8c90a0","G":"c8ccd8","d":"5c6070","r":"e83048","y":"ffd040","b":"3088f0","n":"38d068","w":"ffffff","k":"20202c","p":"a050f0"}
car=["..oooooooooooooooooo..",".oGGGGGGGGGGGGGGGGGGo.",".oGgggggggggggggggggo.",".oGddddddddddddddddgo.",".oGgooooooooooooooggo.".replace("oGgo","oGgo"),".oGgorrrrrrryyyyyoggo."[:22],".oGgorwrwrrryyoyyoggo."[:22],".oGgorrrrrryyyyyyoggo."[:22],".oGgobbbkkbbnnnnnoggo."[:22],".oGgobbkwwkbnwnwnoggo."[:22],".oGgobbbkkbbnnnnnoggo."[:22],".oGgoooooooooooooggdo."[:22],".oGgggggggggggggggddo."]
draw(g,car,P,5,3)
b=body(g)
paint(g,lambda x,y,c:("ffd040" if x%3 else "14141c") if y>=28 else None)
eyes(g,"38f088","0c1c14","e0ffe8")
D2["cartucho"]=g
if __name__=="__main__":
    from PIL import ImageDraw,ImageFont
    S=8;lab=["1 Kitsune","2 Rainha de Copas","3 Abóbora","4 Circo","5 Bruxa","6 Conde","7 Atlas","8 Cartucho"]
    F=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",20)
    W0,H0=290,312
    img=Image.new("RGB",(4*W0,2*H0),(74,120,84));dr=ImageDraw.Draw(img)
    for i,k in enumerate(D2):
        ox,oy=(i%4)*W0+17,(i//4)*H0+10
        for y in range(32):
            for x in range(32):
                c=D2[k][y][x]
                if c: img.paste(tuple(int(c[j:j+2],16) for j in(0,2,4)),(ox+x*S,oy+y*S,ox+x*S+S,oy+y*S+S))
        dr.text((ox+128,oy+278),lab[i],font=F,fill=(255,255,255),anchor="mm",stroke_width=2,stroke_fill=(20,30,24))
    img.save("leva5e.png")
