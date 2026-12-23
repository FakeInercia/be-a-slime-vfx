import math,random
src=open("divinos6.py").read()
exec(src.split("# 1 MEDUSA")[0])
from PIL import Image,ImageDraw,ImageFont
D2={}
def disc(g,cx,cy,r,fn):
    for y in range(32):
        for x in range(32):
            d=math.hypot(x-cx,y-cy)
            if d<=r:
                c=fn(x,y,d)
                if c: g[y][x]=c
# 1 SINUCA: bola 8 coroada por triangulo, giz e taco
g=shift(150,0.75,-0.25)
P={"o":"0c1410","b":"8c5024","B":"d89850","w":"ffffff","k":"14141c","c":"58b0ff","C":"b0e0ff"}
for i in range(26):
    x,y=30-i,1+int(i*0.42)
    for q,c in((0,"d89850"),(1,"8c5024")):
        if 0<=y+q<13: g[y+q][x]=c if i<20 else ("ffffff" if i<23 else "58b0ff")
def ball(cx,cy,r,col,num=None):
    disc(g,cx,cy,r,lambda x,y,d:"0c1410" if d>r-1 else ("ffffff" if (x-cx)+(y-cy)<-r*0.9 and d<r-1.4 else col))
ball(9,9.5,4,"ffc020");ball(17,8.5,5,"20202c");ball(25,10,4,"e03040")
for x,y in((16,7),(17,7),(18,7),(16,8),(17,8),(18,8),(16,9),(17,9),(18,9),(16,10),(17,10),(18,10)): g[y][x]="ffffff"
for x,y in((17,7),(17,9)): g[y][x]="20202c"
paint(g,lambda x,y,c:"8c5024" if y in(27,28) else ("5c3010" if y==29 else None))
for x in(5,15,16,26): 
    if g[27][x]: g[27][x]="ffe080"
eyes(g,"ffd040","0c1c14","fffbd0");D2["sinuca"]=g
# 2 TINTA: corpo branco escorrendo tinta de varias cores e pincel
g=shift(210,0.10,0.40)
COL=["ff3c78","ffb020","38d070","30a8ff","a050ff"]
drip=[22,17,20,25,19,23,16,21,26,18]
def ink(x,y,c):
    k=x//3; col=COL[k%5]
    lim=drip[k%10]-3
    if y<lim: return col if (x%3 or y>14) else mul(col,1.25)
    if y==lim and x%3==1: return mul(col,.8)
paint(g,ink)
P={"o":"1c1430","b":"b87838","B":"f0b870","s":"c0c8dc","p":"ff3c78","P":"ffa0c0"}
br=[".........ooo",".......oopPo".replace("P","P"),"......opPppo","......opppo.","......osso..".replace("s","s"),".....obBo...","....obBo....","...obBo.....","..obBo......","..ooo......."]
draw(g,br,P,17,3)
draw(g,[".oooo..","oppppoo","oPppppo",".oooooo"],{"o":"1c1430","p":"30a8ff","P":"a8e0ff"},3,9)
eyes(g,"303048","101020","c8d0ff");D2["tinta"]=g
# 3 JOIAS: corpo de cristal com gemas de 4 cores encaixadas
g=shift(260,0.55,-0.15)
def gem(x0,y0,c,shape):
    lite=mul(c,1.45);dk=mul(c,.6)
    S_={"d":["...o...","..oLo..",".oLco..".replace("co..","cco."),"oLcccDo",".ocDDo.","..oDo..","...o..."],"q":[".ooooo.","oLLcccо".replace("о","o"),"oLccccо".replace("о","o"),"oLcccDo","occcDDo",".ooooo."],"r":["..ooo..",".oLLco.","oLLcccо".replace("о","o"),"oLccccо".replace("о","o"),".occDo.","..ooo.."],"t":["...o...","..oLo..",".oLcco.",".oLcco.","oLcccDo","ooooooo"]}[shape]
    draw(g,S_,{"o":"180c30","L":lite,"c":c,"D":dk},x0,y0)
gem(12,1,"ff3c5c","d");gem(5,6,"38d868","q");gem(19,6,"ffc428","r");gem(12,7,"38a8ff","t")
paint(g,lambda x,y,c:["ff3c5c","38a8ff","ffc428","38d868"][(x//4)%4] if y in(27,28) and x%4 not in(3,) else None)
eyes(g,"58f0ff","180c30","ffffff");D2["joias"]=g
# 4 BATATA QUENTE: o slime e uma batata bomba com pavio
g=shift(30,0.5,-0.02)
b=body(g)
for x,y in((6,17),(9,14),(24,15),(26,20),(5,23),(21,13),(27,25),(8,27),(23,27)):
    for a in(0,1):
        if b(x+a,y): g[y][x+a]="6c4418"
P={"o":"24140c","k":"30303c","K":"70748c","f":"d8b880","F":"a88448","r":"ff4020","y":"ffd040","w":"ffffff","g":"3cb04c"}
draw(g,["............yy.","...........ywwy","..........rywwy","...oFFfo..ryyr.","..oFo.ofFffr...","..ofo..........",".ooooo.........","oKKkkko........","okkkkko........",".ooooo........."],P,12,1)
paint(g,lambda x,y,c:("ff4020" if (x+y)%3 else "ffb030") if y>=28 else ("e07030" if y==27 and x%2 else None))
eyes(g,"ff5020","2c0c04","ffe080");D2["batata"]=g
# 5 POLARIDADE: meio vermelho meio azul com chifres de ima
g=shift(355,0.7,0.0)
def pol(x,y,c):
    if x<16: return None
    r,gg,bb=c[0:2],c[2:4],c[4:6]
    return bb+gg+r
paint(g,pol)
P={"o":"14101c","r":"e83048","R":"ff8088","b":"3060f0","B":"88b0ff","w":"f0f4ff","s":"a8b0c4","y":"fff060"}
hL=["oooooo....","owwwso....","owwwso....","oRrrro....","oRrrro....","oRrrroo...",".oRrrrooo.","..oRrrrrro","...ooRrrro",".....ooooo"]
hR=[r.replace("R","B").replace("r","b") for r in hL]
draw(g,hL,P,3,2)
draw(g,mirror(hR),P,19,2)
for i,(x,y) in enumerate(((10,4),(11,3),(12,4),(13,5),(14,4),(15,3),(16,3),(17,4),(18,5),(19,4),(20,3),(21,4))): g[y][x]="fff060" if i%2 else "ffffff"
draw(g,["www"],P,6,17);
for q in(-1,0,1): 
    if g[20+q][5]: g[20+q][5]="ffffff"
    if g[20][5+q]: g[20][5+q]="ffffff"
    if g[20][26+q]: g[20][26+q]="ffffff"
eyes(g,"ffe040","14101c","ffffff");D2["polaridade"]=g
# 6 PISTOLEIRO: chapeu de cowboy, bandana e dois revolveres
g=shift(25,0.5,0.0)
P={"o":"20100c","b":"7c4420","B":"b8743c","d":"502810","y":"ffc83c","Y":"fff0a0","r":"d82c38","R":"ff7070","w":"ffffff","s":"c8d0e0","S":"f8faff","g":"787c94"}
hat=["........ooo..ooo........",".......oBBbooBbbo.......",".......oBbbbbbbdo.......","......oBbbbbbbbddo......","......oBbbbbbbbddo......","......orrrryyrrrro......","oo....orrrryyrrrro....oo","oBoo.oobbbbbbbbbboo.oodo","oBBboobbbbbbbbbbbbbbbddo",".ooBbbbbbbbbbbbbbbbdoo..","...oooddddddddddddooo...","......oooooooooooo......"]
draw(g,hat,P,4,1)
b=body(g)
for y in range(25,31):
    for x in range(32):
        if b(x,y) and abs(x-15.5)<(31-y)*2.0+1: g[y][x]="d82c38" if (x+y)%4 else "ffffff"
gun=["ooooooo.","oSssssso","ooooggo.","...oObo.".replace("O","o"),"...oBbo.","...oooo."]
gun=["oooooooo.","oSsssssgo","ooooogggo","....oyoBo","....ooBbo",".....oooo"]
draw(g,gun,P,0,23);draw(g,mirror(gun),P,23,23)
eyes(g,"3c9c8c","0c1c18","c0fff0");D2["pistoleiro"]=g
# 7 DOMINO: corpo marfim com pontos e pecas de pe na cabeca
g=shift(45,0.18,0.35)
def dm(x,y,c):
    if y>=20 and abs(x-15.5)<.9 and y>27: return "20202c"
paint(g,dm)
P={"o":"14141c","w":"fffaf0","s":"d8d0c0","k":"20202c","r":"e03040"}
pc=["oooooo","owwwso","okwkso","owwwso","okwkso","ooooooo"[:6],"owwwso","owkwso","owwwso","oooooo"]
draw(g,pc,P,3,4);draw(g,pc,P,9,2);draw(g,pc,P,15,2)
fall=["....oooo.....","...owwwsoo...","..okwwksoo...","..owwksowwo..",".oowwsowkwwo.","..ooooowwwkso","......oowwso.",".......oooo.."]
draw(g,fall,P,19,4)
b=body(g)
for x,y in((5,20),(5,24),(8,22),(26,20),(26,24),(23,27),(8,27)):
    for a in(0,1):
        for c in(0,1):
            if b(x+a,y+c): g[y+c][x+a]="20202c"
eyes(g,"e03040","20101c","ffc0c8");D2["domino"]=g
# 8 ECO: slime de neon com copias deslocadas atras
base=shift(185,0.8,0.02)
g=[[None]*32 for _ in range(32)]
def ghost(dx,dy,col):
    for y in range(32):
        for x in range(32):
            sx,sy=x-dx,y-dy
            if 0<=sx<32 and 0<=sy<32 and base[sy][sx]:
                edge=any(not(0<=sx+a<32 and 0<=sy+c<32 and base[sy+c][sx+a]) for a,c in((1,0),(-1,0),(0,1),(0,-1)))
                g[y][x]=mul(col,1.5) if edge else (col if (x+y)%2 else mul(col,.75))
ghost(0,-11,"5c2cb0");ghost(0,-7,"9c30c0");ghost(0,-3,"2c60d0")
for y in range(32):
    for x in range(32):
        if base[y][x]: g[y][x]=base[y][x]
P={"o":"0c2030","w":"ffffff","r":"ff3c5c"}
draw(g,["oooooooooo","oroowowowo","orooowowoo","oooooooooo"],P,11,14)
eyes(g,"ff50c8","0c1c2c","ffffff");D2["eco"]=g
# ---------- CENAS ----------
R=random.Random(3)
def hexc(c): return tuple(int(c[i:i+2],16) for i in(0,2,4))
FOE=["..kkk..",".kSSSk.","kSyky Sk".replace(" ","")[:7],".kSSSk.","kBBBBBk","kBBrBBk",".kBBBk.",".kk.kk."]
def foe(im,x,y,tint=None,rot=0):
    C={"k":"181424","S":"a8b0c4","y":"ff5050","B":"4c5c90","r":"c03040"}
    for j,row in enumerate(FOE):
        for i,ch in enumerate(row):
            if ch=="." : continue
            c=C.get(ch,"181424")
            if tint and ch in"SB": c=tint if ch=="B" else mul(tint,1.3)
            xx,yy=(x+i,y+j) if not rot else (x+7-j,y+i)
            if 0<=xx<im.width and 0<=yy<im.height: im.putpixel((xx,yy),hexc(c))
def mini(im,x,y,k):
    g=D2[k]
    for j in range(0,32,2):
        for i in range(0,32,2):
            c=g[j][i] or g[min(31,j+1)][i]
            if c and 0<=x+i//2<im.width and 0<=y+j//2<im.height: im.putpixel((x+i//2,y+j//2),hexc(c))
def scene(k):
    im=Image.new("RGB",(76,42),(58,98,68));d=ImageDraw.Draw(im)
    for _ in range(60): im.putpixel((R.randrange(76),R.randrange(42)),(66,110,76))
    def dash(a,b,c,step=3):
        n=int(math.hypot(b[0]-a[0],b[1]-a[1]))
        for i in range(n):
            if (i//2)%2==0:
                p=(int(a[0]+(b[0]-a[0])*i/n),int(a[1]+(b[1]-a[1])*i/n))
                if 0<=p[0]<76 and 0<=p[1]<42: im.putpixel(p,hexc(c))
    def boom(x,y,r,c1="ffb030",c2="fff0a0"):
        d.ellipse((x-r,y-r,x+r,y+r),fill=hexc(c1),outline=hexc("a03010"));d.ellipse((x-r//2,y-r//2,x+r//2,y+r//2),fill=hexc(c2))
    if k=="sinuca":
        d.rectangle((0,0,75,41),outline=hexc("7c4420"),width=2)
        for x in(3,37,71):
            for y in(3,38): d.ellipse((x-3,y-3,x+3,y+3),fill=(8,8,14))
        mini(im,3,14,k);dash((19,22),(36,20),"ffffff");foe(im,36,16,"e03040")
        dash((43,17),(68,5),"ffe060");dash((43,24),(56,38),"ffe060");dash((56,38),(66,24),"ffe060")
        foe(im,60,17,"3078f0");foe(im,54,3,"ffb020")
    elif k=="tinta":
        for _ in range(26):
            x,y=R.randrange(2,50),R.randrange(8,36);r=R.randrange(3,7);d.ellipse((x-r,y-r//1.5,x+r,y+r//1.5),fill=hexc("ff3c78"))
        for _ in range(8):
            x,y=R.randrange(4,46),R.randrange(10,34);d.ellipse((x-1,y-1,x+1,y+1),fill=hexc("ff90b4"))
        mini(im,18,12,k);foe(im,42,8,"ff90b4");foe(im,40,26,"ff90b4");foe(im,60,6);foe(im,64,20);foe(im,58,30)
    elif k=="joias":
        cols=["ff3c5c","38a8ff","ffc428","38d868"]
        lay=["ABCA","CDDD","BACB"];
        for r_,row in enumerate(lay):
            for c_,ch in enumerate(row):
                x,y=30+c_*11,4+r_*12
                if ch=="D": d.rectangle((x-2,y-1,x+8,y+9),fill=(255,255,210))
                foe(im,x,y,cols["ABCD".index(ch)])
        mini(im,3,14,k);dash((19,22),(39,20),"38d868")
    elif k=="batata":
        mini(im,2,4,k);foe(im,30,8);foe(im,48,24);foe(im,62,10)
        dash((18,12),(30,10),"ffb030");dash((37,14),(48,25),"ffb030");dash((55,26),(62,16),"ffb030")
        boom(66,9,8);foe(im,62,10,"ff7030")
        for x,y,r in((33,4,1),(51,20,2)): d.ellipse((x-r-1,y-r,x+r+1,y+r),fill=hexc("b07830"),outline=hexc("24140c"))
    elif k=="polaridade":
        mini(im,2,14,k)
        foe(im,28,6,"e83048");foe(im,62,6,"3060f0");dash((36,9),(46,9),"ffffff");dash((60,9),(51,9),"ffffff");boom(48,10,4,"d060ff","ffffff")
        foe(im,28,28,"3060f0");foe(im,44,28,"e83048");foe(im,56,28,"3060f0")
        for x in(37,53): d.line((x,32,x+5,32),fill=hexc("fff060"))
    elif k=="pistoleiro":
        im2=Image.new("RGB",im.size,hexc("6c4030"));im.paste(Image.blend(im,im2,.55))
        mini(im,2,14,k)
        for i,(x,y) in enumerate(((30,3),(46,8),(62,3),(34,26),(50,30),(64,20))):
            foe(im,x,y);d.ellipse((x-2,y-1,x+8,y+9),outline=hexc("ff3040"));im.putpixel((x+3,y+4),(255,255,255));dash((19,22),(x,y+4),"ffe080")
    elif k=="domino":
        mini(im,1,3,k)
        for i in range(8):
            x=14+i*7;y=22+int(5*math.sin(i*.8))
            if i<3: d.polygon([(x,y+10),(x+9-i*2,y+4+i),(x+11-i*2,y+7+i),(x+3,y+12)],fill=hexc("fffaf0"),outline=(20,20,28))
            else:
                d.rectangle((x,y,x+4,y+11),fill=hexc("fffaf0"),outline=(20,20,28));im.putpixel((x+2,y+3),(20,20,28));im.putpixel((x+2,y+8),(20,20,28))
        foe(im,56,4);boom(71,28,5)
    elif k=="eco":
        for x,y,c in((22,4,"9c30c0"),(40,24,"5c2cb0"),(56,6,"2c60d0")):
            t=Image.new("RGB",(76,42));m=Image.new("L",(76,42),0)
            for j in range(16):
                for i in range(16):
                    if base[j*2][i*2]: im.putpixel((x+i,min(41,y+j)),hexc(c if (i+j)%2 else mul(c,1.5)))
        mini(im,2,20,k)
        dash((38,11),(48,14),"d080ff");dash((40,30),(30,34),"d080ff");dash((56,18),(50,16),"80b0ff");foe(im,46,13);foe(im,28,29);foe(im,62,30)
    return im
if __name__=="__main__":
    S=6;lab=["1 Sinuca","2 Tinta","3 Joias","4 Batata Quente","5 Polaridade","6 Pistoleiro","7 Dominó","8 Eco"]
    F=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",22)
    W0,H0=690,290
    img=Image.new("RGB",(2*W0,4*H0),(74,120,84));dr=ImageDraw.Draw(img)
    for i,k in enumerate(D2):
        ox,oy=(i%2)*W0+14,(i//2)*H0+14
        for y in range(32):
            for x in range(32):
                c=D2[k][y][x]
                if c: img.paste(hexc(c),(ox+x*S,oy+y*S+20,ox+x*S+S,oy+y*S+S+20))
        sc=scene(k).resize((76*S-8,42*S-4),0)
        img.paste((20,30,24),(ox+204,oy-4,ox+212+sc.width,oy+4+sc.height));img.paste(sc,(ox+208,oy))
        dr.text((ox+96,oy+238),lab[i],font=F,fill=(255,255,255),anchor="mm",stroke_width=2,stroke_fill=(20,30,24))
    img.save("leva5d.png")
