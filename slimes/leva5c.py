import math
src=open("divinos6.py").read()
exec(src.split("# 1 MEDUSA")[0])
D2={}
# 1 CIDADE: castelo, casinhas e bandeira crescendo no topo, janelas acesas no corpo
g=shift(120,0.42,-0.06)
P={"o":"20182c","s":"b8bccc","S":"e8ecf8","d":"787c94","r":"e04840","R":"ff8870","b":"3c78d8","B":"78b0ff","y":"ffd860","w":"fff0d0","W":"d8b890","g":"3c9c48","G":"7cdc70"}
city=["............or..........","............orrr........","............orrro.......","............oo..........","...........oBBo.........","....o.....oBbbbo....o...","...oRo....oooooo...oBo..","..oRrro...oSssdo..oBbbo.",".oRrrrro.ooSyydoo.ooooo.",".ooooooo.oSsyysdo.oSsdo.",".owwwWo.oSososodoooyydo.",".owyyWoooSsssssdoGoyydo.",".owyyWoGoSsoooodoGgSsdoo","oGgwwWoGgSsokkodggGgsdgo".replace("k","y"),"oggggggggggggggggggggggo",".oooooooooooooooooooooo."]
draw(g,city,P,4,0)
b=body(g)
for x,y in((5,20),(4,25),(26,20),(27,25),(7,28),(24,28)):
    for a in(0,1):
        for c in(0,1):
            if b(x+a,y+c): g[y+c][x+a]="ffd860"
eyes(g,"ffd040","10240c","fffbd0");D2["cidade"]=g
# 2 DETETIVE: chapeu, gola do sobretudo e lupa com olho gigante
g=shift(35,0.3,-0.1)
P={"o":"1c1410","b":"8c6c48","B":"c09c70","d":"5c4428","r":"a83838","g":"e8c048","G":"fff0a0","l":"b8e8ff","w":"ffffff","k":"14100c","e":"3c8c5c"}
hat=["......ooooooo.......","....ooBBbdBbboo.....","...oBBbbddbbbbdo....","...oBbbbbbbbbbdo....","...orrrrrrrrrrro....","...orrrrrrrrrrro....",".ooooooooooooooooo..","oBBBbbbbbbbbbbbdddo.",".ooddddddddddddddoo.","...oooooooooooooo..."]
draw(g,hat,P,5,3)
b=body(g)
for y in range(25,31):
    for x in range(32):
        d=abs(x-15.5)
        if b(x,y) and d>(30-y)*1.6+1.5: g[y][x]="8c6c48" if d>(30-y)*1.6+3 else "1c1410"
eyes(g,"3c8c5c","10140c","c8ffd8")
lup=["..ooooo..",".oggGggo.","ogwllllgo","oglwkkkgo".replace("k","e"),"oGlekkego","ogllekego".replace("eke","eee"),"ogllllwgo",".oggggdo.",".ooooooo.","......odo","......obo"]
lup=[l.ljust(9,".") for l in lup]
draw(g,lup,P,18,17)
D2["detetive"]=g
# 3 VIDENTE: turbante, bola de cristal embaixo, terceiro olho
g=shift(275,0.55,-0.12)
P={"o":"1c0c38","t":"1c8c9c","T":"58d8d8","d":"10586c","y":"ffc83c","Y":"fff4b0","r":"ff3c78","w":"ffffff","v":"8c4cf0","V":"d0a0ff","p":"ffb0f0"}
tur=["..........oo..........",".........oYyo.........",".........oyyo.........",".......oooyyooo.......",".....ooTTtyytttoo.....","...ooTTttddttTtttoo...","..oTTttddtoootdttTto..","..oTttdttoyyyottdttdo.",".oTttdttoywrwyottdttdo",".oTtdtttoyrrryotttdtdo",".oytdtttoywrwyotttdtyo",".oyyyyyyyoyyyoyyyyyyyo","..ooooooooooooooooooo."]
draw(g,tur,P,5,0)
b=body(g)
ball=["...oooo...",".ooVVvvoo.",".oVwVvvvo.","oVwVvYvvvo","oVVvYwYvvo","oVvvvYvpvo",".ovvpvvvo.",".oovvvvoo.",".oyyyyyyo.","oyYyyyyyyo"]
draw(g,ball,P,11,22)
eyes(g,"58e8e0","14082c","ffffff")
D2["vidente"]=g
# 4 DOBRADURA: corpo facetado de papel com vincos e tsuru no topo
g=shift(0,0.06,0.35)
def face(x,y,c):
    if c in("ffffff",): return None
    u=x-15.5; k=(1 if u<0 else 0)+(2 if y>18+u*0.4 else 0)+(4 if y>18-u*0.4 else 0)
    base={0:"f8d8e0",1:"ffffff",2:"e8a0b4",3:"f4c4d0",4:"f8d8e0",5:"ffeef2",6:"d87c98",7:"f0b0c0"}[k]
    if abs(y-(18+u*0.4))<.55 or abs(y-(18-u*0.4))<.55 or (abs(u)<.8 and y<18): return "c8708c"
    if (x+y*3)%19==0: return "ff5c84"
    return base
paint(g,face)
b=body(g)
P={"o":"7c2848","w":"ffffff","p":"f8c4d0","P":"e88ca4","r":"e83c5c"}
tsu=["oo..................oo..","owoo..............oowo..",".owwoo..........oopwo...","..owwwoo......oopppo....","..opwwwwoo..oopppPo.oo..","...oppwwwwoopppPPo.owro.","oo..opppwwwwppPPo.owoo..","opoo.oopppwwpPPooowo....",".oppooooPPwwPPowwwo.....","..ooPPPPPPwwwwwwoo......","....oooPPPPPwwoo........",".......oooooo..........."]
draw(g,tsu,P,4,1)
eyes(g,"d83c5c","3c0c1c","ffc0cc");D2["dobradura"]=g
# 5 REMENDO: pedacos de varios inimigos costurados
g=shift(95,0.35,-0.08)
def pat(x,y,c):
    if y<13: return None
    hs=None
    if x>19 and y<21-(x-19)*0.1: hs=275
    elif x<9 and y>19: hs=205
    elif x>21 and y>22: hs=20
    if hs is None: return None
    r,gg,b_=[int(c[i:i+2],16)/255 for i in(0,2,4)]
    import colorsys
    h,l,s=colorsys.rgb_to_hls(r,gg,b_)
    if l>.9: return None
    return "%02x%02x%02x"%tuple(int(255*v) for v in colorsys.hls_to_rgb(hs/360,l,.45))
paint(g,pat)
S_="1c1420"
def st(pts,dx,dy):
    for i,(x,y) in enumerate(pts):
        if g[y][x]:
            g[y][x]=S_
            if i%3==1:
                for q in(-1,1):
                    if 0<=x+q*dx<32 and 0<=y+q*dy<32 and g[y+q*dy][x+q*dx]: g[y+q*dy][x+q*dx]=S_
st([(19,y) for y in range(12,19)],1,0)
st([(x,19) for x in range(19,31)],0,1)
st([(9,y) for y in range(22,31)],1,0);st([(x,19) for x in range(1,9)],0,1)
st([(x,26) for x in range(21,31)],0,1)
P={"o":"14101c","h":"e8dcc0","H":"fff8e8","d":"a89070","s":"a8b0c4","S":"e4e8f4","r":"d83c48","k":"5c6078","y":"ffd040","g":"787c94","p":"8c5cc0","q":"b488e8"}
draw(g,["oo.....","oHo....","oHho...","ohhoo..",".ohhdo.",".ohhddo","..oddddo"],{**P},3,6)
draw(g,["..ooooo..",".oSSsskoo","oSssskkko","osooooooo","oskkskko.","ooooooooo"],P,17,7)
draw(g,["rr.","rrr",".rr"],P,15,6)
draw(g,["ooo","oso","oso","ooo"],P,0,20);draw(g,["ooo","oso","oso","ooo"],P,29,20)
eyes(g,"ffd040","1c1420","fff8c0")
for y in range(32):
    for x in range(17,24):
        if g[y][x]=="ffd040": g[y][x]="ff4858"
D2["remendo"]=g
# 6 CONTO: livro pop-up aberto na cabeca com castelo e dragao de papel
g=shift(48,0.5,0.14)
P={"o":"3c1c10","p":"fff8e4","P":"e8d8b0","l":"b8a078","r":"b82c3c","R":"f06070","y":"ffc83c","g":"3cb45c","G":"8cf090","b":"4c8cf0","B":"a8d0ff","v":"8c5cd8","w":"ffffff"}
book=["...........o............","..oo......oro.......o...",".oGGoo....oo.o.....oro..",".oGwGgo..oBbbo.....oo...","..ogggo.obBbbbo...oBbo..","...oggoo.oBbbo.o.obBbbo.","o...ogggoobyboobo.oBbo..","go.ogGgggobyybobboobyo..",".oogGggggooooooooooooo..","..oooooooPPPooPPPPPooo..","oopppppppppPooPpppppppoo","oplllpllplpPooPpllpllppo","oppllplllppPooPplllplppo","oppppppppppPooPppppppppo","orrrrrrrrrrrrrrrrrrrrrro",".oooooooooooooooooooooo."]
draw(g,book,P,4,-1+1)
b=body(g)
for y in range(27,31):
    for x in range(13,18):
        if y<30 or x in(13,14,16,17): 
            if g[y][x]: g[y][x]="d83c4c" if x<16 else "a02030"
eyes(g,"a85c1c","2c1408","ffe0a0");D2["conto"]=g
# 7 GLOBO: globo de vidro no lugar do corpo com mundinho dentro
g=shift(200,0.4,0.05)
for y in range(32):
    for x in range(32):
        d=math.hypot(x-15.5,(y-11.5)*1.04)
        if d<11.3 and y<20:
            if d>10.3: c="20405c"
            elif d>9.2: c="d8f4ff" if x+y<26 else "8cc4e4"
            else: c="2c4c9c" if y<9 else "4c78c8" if y<13 else "eef6ff"
            g[y][x]=c
P={"o":"20405c","g":"2c9c50","G":"6cdc80","b":"7c4818","r":"e04848","w":"ffffff","y":"ffe060","s":"b8d0e8"}
draw(g,["..g..",".gGg.","..g..",".gGg.","gGggg","..b.."],P,8,9)
draw(g,["..rr..",".rwwr.","rrrrrr",".wyyw.",".wyyw."],P,16,10)
draw(g,["g","G"],P,23,13)
for x,y in((9,6),(14,4),(19,6),(22,9),(12,8),(17,8),(7,10),(24,11),(15,11)): g[y][x]="ffffff"
for x,y in((8,5),(9,4),(10,3),(7,7)): g[y][x]="ffffff"
P={"o":"4a2410","y":"e8a83c","Y":"fff0a0","d":"a86c1c"}
draw(g,["oooooooooooooooooooooo","oYYyyyyyyyyyyyyyyyyddo",".oooooooooooooooooooo."],P,5,18)
eyes(g,"ffffff","20405c","ffffff") if False else eyes(g,"3c78e0","0c1c34","c0e4ff")
D2["globo"]=g
# 8 GATO NA CAIXA: caixa de papelao, metade viva metade fantasma
g=shift(265,0.12,-0.3)
P={"o":"100c1c","k":"2c2840","K":"4c4870","p":"ff9cc0"}
earL=["oo....","oKoo..","oKpko.","oKppko","okkkkk"]
draw(g,earL,P,5,8)
def ghost(x,y,c):
    if x<16: return None
    l=sum(int(c[i:i+2],16) for i in(0,2,4))/765
    v=min(1,l*1.1+.42)
    return "%02x%02x%02x"%(int(90*v+20),int(235*v),int(215*v+30))
paint(g,ghost)
draw(g,mirror(earL),{"o":"1c7c78","k":"58dcd0","K":"a8fff0","p":"ffffff"},21,8)
b=body(g)
eyes(g,"ffd040","100c1c","fff4b0")
for y in range(19,27):
    for x in range(18,23):
        if g[y][x] in("ffd040","fff4b0"): g[y][x]="ffffff"
for x0,s,c in((3,1,"c8c8e0"),(28,-1,"ffffff")):
    for y in(23,25):
        for i in range(4): g[y][x0+s*i]=c
P={"o":"4a2c10","b":"c89058","B":"e8bc84","d":"9c6834","t":"e8dcc0"}
box=["ooooooooooooooooooooooooooooo".ljust(30,"o"),"oBBBBBBBBBBBBttttbbbbbbbbbbbbo"[:30],"oBbbbbbbbbbbbttttbbbbbbbbbbddo"[:30],"obbbbbbbbbbbbttttbbbbbbbbbdddo"[:30],".oooooooooooooooooooooooooooo."]
draw(g,box,P,1,27)
flap=["ooooo","oBbbo",".obdo","..ooo"]
draw(g,["oo...","oBoo.","oBbbo",".oooo"],P,0,24);draw(g,mirror(["oo...","oBoo.","oBbbo",".oooo"]),P,27,24)
D2["gato"]=g
if __name__=="__main__":
    from PIL import ImageDraw,ImageFont
    S=8;lab=["1 Cidade","2 Detetive","3 Vidente","4 Dobradura","5 Remendo","6 Conto de Fadas","7 Globo","8 Gato na Caixa"]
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
    img.save("leva5c.png")
