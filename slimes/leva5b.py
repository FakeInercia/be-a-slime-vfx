import math
src=open("divinos6.py").read()
exec(src.split("# 1 MEDUSA")[0])
D2={}
# 1 MINEIRO: capacete com lanterna, picareta e cristais no corpo
g=shift(22,0.45,-0.15)
P={"o":"3a2408","y":"ffc83c","Y":"fff0a0","d":"c88c1c","k":"3c3c50","l":"fffce0","L":"8cf0ff","g":"9ca4b8","G":"e0e8f4","b":"9c5c28","B":"d89850"}
hat=["......oooooooo......","....ooYYyoyyddoo....","...oYYyyyoyyyyddo...","..oYYyykkkkkkyyddo..","..oYyykglLLlgkyddo..",".oYyyykgLllLgkyyddo.",".oyyyyykkkkkkyyyddo.","oooooooooooooooooooo","odyyyyyyyyyyyyyyyddo",".oooooooooooooooooo."]
draw(g,hat,P,6,4)
pick=["..ooooo..","ooGGggGoo","oGooboogo","oo.obo.oo","...obo...","...obo...","...obo...","...obo...","...obo...","...obo...","...ooo..."]
draw(g,pick,P,23,14)
cr=["..o..",".oLo.","oLlLo","oLLco","oLcco"]
draw(g,cr,{"o":"0c3454","L":"58d8ff","l":"ffffff","c":"2890d8"},2,26);draw(g,cr,{"o":"4a0c44","L":"ff70d8","l":"ffffff","c":"b830a0"},7,27)
eyes(g,"58c8f0","101c28","d8f8ff");D2["mineiro"]=g
# 2 PESCADOR: chapeu de palha, vara com linha e peixinho fisgado
g=shift(195,0.5,-0.02)
P={"o":"4a3010","y":"ecc878","Y":"fff0c0","d":"c09848","r":"e04848","R":"ff9080","b":"7c4818","w":"ffffff","f":"ff8c3c","F":"ffd080","k":"101018"}
hat=["........oooooo........",".......oYYyyydo.......","......oYyydyyddo......","......oYydyydydo......","......orrrrrrrro......","......oRRrrrrrro......",".ooooooooooooooooooo..","oYYyydyyydyyydyyydddo.",".oodyydyyydyyydyyddoo.","...ooooooooooooooooo.."]
draw(g,hat,P,4,3)
for i in range(16):
    x,y=22+i//2,20-i
    if 0<=x<32:
        g[y][x]="7c4818"
        if x+1<32: g[y][x+1]="4a3010"
for y in range(5,14): g[y][30]="f0f0ff"
draw(g,["..oo...","ooFfo.o","oFkffoo","offfffo","oofffoo","..oo..o"],{"o":"6c2808","F":"ffd080","f":"ff8c3c","k":"101018"},25,14)
eyes(g,"3c7ca8","0c1c2c","b0ecff");D2["pescador"]=g
# 3 BOXEADOR: luvas, protetor de cabeca e cinturao de campeao
g=shift(18,0.72,0.02)
P={"o":"3c0810","r":"e02c3c","R":"ff7c80","d":"a01828","w":"ffffff","y":"ffc83c","Y":"fff4b0","D":"b87c18"}
draw(g,["....oooooooooooo....","..ooRRrrrrrrrrddoo..",".oRRrrrrwwwwrrrrddo.","oRRrrrrrwrrwrrrrrddo","oRrrrrrrwwwwrrrrrddo","orroooooooooooooordo","oro..............odo"],P,6,9)
gl=["..oooo..",".oRRrro.","oRwRrrro","oRRrrrro","orrrrrdo","orrrrddo",".oddddo.",".owwwwo.",".oooooo."]
draw(g,gl,P,0,19);draw(g,mirror(gl),P,24,19)
draw(g,["oooooooooooooo","oyDyoYYYYoyDyo","oyDyoYrRYoyDyo","oooooooooooooo"],P,9,28)
eyes(g,"5c2c10","200c08","ffc890")
b=body(g)
draw(g,["ww","rw"],P,20,19) if False else None
D2["boxeador"]=g
# 4 ASTRONAUTA: capacete de vidro, mochila a jato
g=shift(225,0.12,0.25)
for y in range(32):
    for x in range(32):
        d=math.hypot((x-15.5)/12.6,(y-19)/12.8)
        if .93<d<=1.06 and y<25: g[y][x]="f0f4ff" if x+y<33 else "a8b0cc"
        elif 1.06<d<=1.13 and y<25: g[y][x]="20243c"
        elif d<=.93 and not g[y][x]: g[y][x]="7cb4e8" if y<9 else "5c94d0"
P={"o":"20243c","w":"f4f6ff","s":"b0b8d4","r":"f04848","b":"3c8cf0","y":"ffd050","Y":"fff4b0","f":"ff7c2c"}
draw(g,["..oo..",".orro.",".orro.","..oo..","..os..","..os.."],P,20,0)
jet=[".ooo","orro","owso","owso","owso","owso",".oo.",".yYy",".fyf","..f."]
draw(g,jet,P,0,19);draw(g,mirror(jet),P,28,19)
b=body(g)
draw(g,["oooooooooo","owrwbwywso","oooooooooo"],P,11,28)
for x,y in((9,10),(10,9),(11,9),(8,11),(8,12)): g[y][x]="ffffff"
eyes(g,"3c8cf0","0c1430","b8e4ff");D2["astronauta"]=g
# 5 CUPIDO: asinhas, aureola de coracao, arco e flecha
g=shift(340,0.62,0.2)
P={"o":"7c1440","r":"ff3c78","R":"ff9cbc","w":"ffffff","s":"f0d0e4","y":"ffc83c","Y":"fff4b0","d":"b87c18","W":"ffffff"}
heart=[".oo...oo.","oRRo.orro","oRwRorrro","oRrrrrrro",".orrrrro.","..orrro..","...oro...","....o...."]
draw(g,heart,P,11,3)
wing=["..ooo...",".owwwoo.","owwwwwwo","owwswwwo","owswwswo",".owwswwo","owwswwo.",".oooooo."]
draw(g,wing,P,0,12);draw(g,mirror(wing),P,24,12)
bow=["oo....","oyoo..",".ooyo.","...oyo","....oy","oRyyyy","....oy","...oyo",".ooyo.","oyoo..","oo...."]
bow=["ooo...","oyyoo.",".ooyyo","...oyo","rdddyo","...oyo",".ooyyo","oyyoo.","ooo..."]
bow=["ooo....","oyyoo..","ooyyyo.","w.ooyyo","w...oyo","rdddddR","w...oyo","w.ooyyo","ooyyyo.","oyyoo..","ooo...."]
draw(g,bow,{"o":"7c4c08","y":"ffc83c","w":"ffffff","d":"b87848","r":"ff3c78","R":"ffffff"},24,20)
eyes(g,"e02c6c","3c0820","ffd0e0");D2["cupido"]=g
# 6 GLUTAO: boca enorme com dentes, babador, ossinho
g=shift(285,0.45,-0.05)
P={"o":"1c0828","w":"ffffff","s":"d8d0e8","m":"5c0c2c","M":"8c1840","t":"ff6c8c","T":"ffa8b8"}
mouth=["..oooooooooooooooooo..",".owwowwowwowwowwowwoo.","ommomwmowmowmomwmommmo","ommmmmmmmmmmmmmmmmmmmo","ommMttttttttttttttMmmo",".omttTTttttttttTTttmo.",".oowottttttttttttowoo.","..owwowwowwowwowwowo..","...oooooooooooooooo..."]
eyes(g,"ffd040","1c0828","fff4b0")
# olhos sobem: apaga os do meio e pinta em cima
eye=[".oooo.","oYwyyo","owwkyo","oyykyo","oyyyyo",".oooo."]
E_={"o":"1c0828","Y":"fff4b0","w":"ffffff","y":"ffd040","k":"1c0828"}
for y in range(18,30):
    for x in range(5,28):
        if g[y][x]: g[y][x]="8c4cb8" if y<22 else "7c40a8"
draw(g,eye,E_,8,13);draw(g,mirror(eye),E_,18,13)
draw(g,mouth,P,5,20)
draw(g,["o.o.o","oSoSo","oSoSo","oSSSo",".oSo.",".oSo.",".oso.",".oso."],{"o":"1c0828","S":"e8ecf8","s":"a8b0c8"},25,6)
draw(g,["R.RR.RR.RR.R","rrrrrrrrrrrr"],{"R":"ff8088","r":"e03c4c"},10,29)
draw(g,["ooo.ooo".replace(".","o"),"owwowwo","owwwwwo","oooswoo",".owswo.",".oooo.."],P,3,7) if False else None
D2["glutao"]=g
# 7 FENIX: chamas de penas, asas e cauda
g=shift(8,0.9,0.05)
P={"o":"5c0c0c","r":"f03c1c","R":"ff7c2c","y":"ffc030","Y":"fff4b0","d":"b01c1c"}
flame=["........o...........","...o...oyo....o.....","..oyo..oyyo..oyo....","..oyyo.oYyo.oyyo.o..","..oRyyooYyyoyyRo.oyo",".o.oRyyoYYyoyyRooyyo","oyooRRyyYYYyyRRoyyRo","oyyoRRyyyYYyyRRyyRo.",".oyyRrRyyyyyyRrRyRo.","..oRRrrRRyyRRrrRRo..","...oorrrrrrrrrroo..."]
draw(g,flame,P,6,2)
wing=["o.......","oyo.....","oYyoo...","oRyyyo..",".oRyyyo.","oyoRRyyo","oYyoRRRo",".oRyyRro","..oRRrro","...oooo."]
draw(g,wing,P,0,11);draw(g,mirror(wing),P,24,11)
b=body(g)
paint(g,lambda x,y,c: ("ffc030" if (x+y*2)%7==0 else "ff7c2c" if (x+y*2)%7==1 else None) if y>=26 else None)
eyes(g,"ffd040","3c0808","ffffff")
draw(g,["oyyo","oyYo",".oo."],{"o":"8c4c08","y":"ffb020","Y":"fff0a0"},14,25)
D2["fenix"]=g
# 8 SONHO: touca de dormir com lua, travesseiro de nuvem, olho fechado
g=shift(245,0.55,0.12)
P={"o":"1c1848","b":"4c50c8","B":"8c94f8","d":"343494","y":"ffe070","Y":"fffbd0","w":"ffffff","s":"d0d8f8"}
cap=["..........oooo..........",".......oooBBbboo........",".....ooBBBbybbbdoo......","....oBBbbbyyybbbbdoo....","...oBybbbbbybbbybbbdoo..","..oBbbbbbbbbbbyyybbbddo.","..oBbbybbbbbbbbybbbooddo",".oBbbyyybbbbbbbbbboo.odo",".oBbbbybbbbbbbbbbbbo.odo",".owwwwwwwwwwwwwwwwwo.oyo","owswwswwswwswwswwswwoyYy",".oooooooooooooooooo..oyo"]
draw(g,cap,P,5,2)
cl=["...oooo...ooo.....oooo..",".oowwwwooowwwoooowwwwoo.","owwwwwwwwwwwwwwwwwwwwwwo","osswwwsswwwwssswwwwssswo",".oooooooooooooooooooooo."]
draw(g,cl,P,4,27)
eyes(g,"7c5cf0","14103c","e0d0ff")
for x0 in(10,18):
    for y in range(20,26):
        for x in range(x0-1,x0+5):
            if g[y][x]: g[y][x]=g[19][15] or "8c90e8"
    for x,y in((x0,23),(x0+1,24),(x0+2,24),(x0+3,23)): g[y][x]="14103c"
for x in(8,9,22,23): g[25][x]="ff9cc8"
for y in range(20,27):
    for x in(14,15,16,17): g[y][x]=g[19][15]
for x in(15,16): g[25][x]="14103c"
draw(g,["zzzz","..z.",".z..","zzzz"],{"z":"ffffff"},1,8)
draw(g,["zz","zz"],{"z":"c8ccff"},4,14)
D2["sonho"]=g
if __name__=="__main__":
    from PIL import ImageDraw,ImageFont
    S=8;lab=["1 Mineiro","2 Pescador","3 Boxeador","4 Astronauta","5 Cupido","6 Glutão","7 Fênix","8 Sonho"]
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
    img.save("leva5b.png")
