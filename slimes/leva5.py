import math
src=open("divinos6.py").read()
exec(src.split("# 1 MEDUSA")[0])
D2={}
# 1 CARACOL: casa em espiral nas costas e anteninhas
g=shift(75,0.5,0.1)
cx,cy=17.5,9.0
for y in range(0,20):
    for x in range(5,31):
        dx,dy=x-cx,(y-cy)*1.12; r=math.hypot(dx,dy)
        if r<10.2:
            if r>9.1: c="4a2410"
            else:
                a=(math.atan2(dy,dx)/(2*math.pi))%1
                s=(r/3.6-a)%1
                c="5c3014" if s<0.24 else ("f8c878" if s<0.5 and dy<2 else ("e09848" if s<0.8 else "b86c2c"))
                if r<1.2: c="5c3014"
            if y<15: g[y][x]=c
P={"o":"3c5414","g":"c4e070","w":"ffffff","k":"14200a"}
draw(g,[".ooo..","owwko.","owkko.",".ooo..",".ogo..",".oggo.","..oggo","..oggg"],P,1,5)
draw(g,[".ooo.","owwko","owkko",".ooo.",".ogo.",".ogo.",".ogg."],P,7,6)
eyes(g,"7c4a18","24140a","ffd890");D2["caracol"]=g
# 2 BOLICHE: bola brilhante com 3 furos e um pino de chapeu
g=shift(208,0.75,-0.2)
paint(g,lambda x,y,c: "f4f4ff" if y in(25,26) else ("e83444" if y==27 else None))
P={"o":"1c1424","w":"ffffff","s":"d0d0e0","r":"e83444","R":"ff8088"}
pin=["...ooo...","..owwso..","..owwso..","..orrro..","..owwso..","..oRrro..","..owwso..",".owwwsso.","owwwwwsso","owwwwwsso","owwwwwsso",".oooooooo"]
draw(g,pin,P,12,1)
H={"o":"081428","k":"020610","l":"8cc8ff"}
hole=[".oo.","okko","okko",".ll."]
draw(g,hole,H,20,13);draw(g,hole,H,24,16);draw(g,hole,H,16,15)
eyes(g,"ffb42c","08101c","fff0a0");D2["boliche"]=g
# 3 COZINHEIRO: chapeu, lenco e colher de pau
g=shift(28,0.62,0.08)
P={"o":"5c4a58","w":"ffffff","s":"dcdcec","S":"b8b8d0","r":"e03c3c","R":"ff8078","d":"9c2028","b":"b87838","B":"e8b070","e":"5c3410"}
hat=["....oooo..oooo....","..oowwwwoowwwwoo..",".owwwwwwwwwwwwwso.","owwwwwwwwwwwwwwsso","owwwswwwwwwswwwsso",".owwswwwwwwswwsso.","..oowwwwwwwwwsoo..","...owwswwwswwso...","...owwswwwswwso...","...ossssssssSSo...","...oooooooooooo..."]
draw(g,hat,P,7,2)
b=body(g)
for y,c in((27,"ff8078"),(28,"e03c3c"),(29,"9c2028")):
    for x in range(32):
        if b(x,y): g[y][x]=c if (x+y)%6 else "ffffff"
draw(g,["RoooR","rrorr","ro.or"],{"o":"9c2028","r":"e03c3c","R":"ff8078"},13,28)
sp=["..eee",".eBBb","eBBBb","eBBbe",".ebe.",".ebe.","ebe..","ebe..","ebe..","ebe.."]
draw(g,sp,P,26,9)
eyes(g,"4a7c2c","1c2c10","d0f090");D2["cozinheiro"]=g
# 4 CARTEIRO: quepe com asas e bolsa cheia de cartas
g=shift(350,0.55,0.1)
P={"o":"14183c","b":"2c50b0","B":"5c88e8","d":"1c3478","y":"ffc83c","Y":"fff4b0","w":"ffffff","r":"e83c4c","s":"d8dcec","l":"8c5424","L":"c08040","k":"4a2810"}
cap=["......oooooooo......","....ooBBBBbbbboo....","...oBBBbbbbbbbbbo...","..oBBbbbbbbbbbbbdo..","..obbboooooooobbdo..","..oyyyowwrrwwoyyyo..","..odddowwwwwwodddo..",".oooooooooooooooooo.","oBBbbbbbbbbbbbbbdddo",".oooooooooooooooooo."]
draw(g,cap,P,6,3)
wing=["oo.....","owwoo..","owwwwo.",".owwswo","oowwwwo",".owswso","..oooo."]
draw(g,wing,P,1,6);draw(g,mirror(wing),P,24,6)
bag=["..owwwwo.","owwrwwwwo","owwwwwwso","kkkkkkkkk","kLLLLLLlk","kLllyyllk","kLllyyllk",".kkkkkkk."]
draw(g,bag,P,22,23)
eyes(g,"3c64c8","101838","b0d0ff");D2["carteiro"]=g
# 5 FOTOGRAFO: camera presa na cabeca com alca
g=shift(165,0.45,-0.12)
P={"o":"100c18","k":"302c40","K":"5c5878","s":"c8ccd8","S":"ffffff","g":"787c90","b":"1c4c8c","B":"58b0f8","y":"ffe060","Y":"fffbd0","r":"f03c4c"}
cam=["......oooooo........","......oYYYyo..ooo...","......oyYyyo..oro...",".oooooooooooooooooo.","osSSsssssssssssssggo","okkkkkooooookkkkyyko","okKkkooggggookkkyyko","okkkkogbbbbgokkkkkko","okkkkogbSBbgokkrkkko","okkkkogbBBbgokkkkkko","okKkkooggggookkkkkko",".oooooooooooooooooo."]
draw(g,cam,P,6,1)
for x0,s in((5,-1),(26,1)):
    for i in range(9):
        x,y=x0+s*(i//3),11+i
        for q in(0,1):
            xx=x+s*q
            if 0<=xx<32: g[y][xx]="e8542c" if q==0 and i%3 else "5c1c10"
eyes(g,"f0a030","102020","ffe8a0");D2["fotografo"]=g
# 6 CAMALEAO: pele em degrade, crista, olhos de torre e lingua
import colorsys
g=shift(150,0.7,0.02)
STR=("ffd24a","ff7a4c","f0509c","9c64f0","46a8f8")
def cam(x,y,c):
    d=abs(x-15.5)
    if y<13 or y>28: return None
    k=(x+int(2*math.sin(y*.9)))
    if 13<=y<=17 and d<13: return STR[(k//5)%5] if k%5 in(1,2) else None
    if y>17 and d>10: return STR[((y+int(d))//3)%5] if (y+int(d))%3==0 else None
paint(g,cam)
P={"o":"0c3c34","a":"34c89c","A":"98f4d0","y":"ffd24a","r":"ff7a4c","p":"f0509c","v":"9c64f0"}
tail=["....ooooo.....","...oAAaaaoo...","..oAayyaaaao..","..oaaooooraao.",".oaaoAaaoorao.",".oyaoaooaoraao",".oyaoao.oopao.",".oaaooaaoapao.","..oaaoooaavao.","..ooaaaaaavo..","....oooaavao..",".......oaaao.."]
draw(g,tail,P,9,0)
crest=["..o..",".oyo.","oyyro"]
draw(g,crest,P,3,12);draw(g,mirror(crest),P,24,12)
eyes(g,"ffb02c","0c2018","fff4b0")
for (x,y) in ((15,26),(16,26),(15,27),(16,27),(16,28),(17,28),(17,29),(18,29),(19,29),(19,28),(20,28)): g[y][x]="ff3c64"
g[28][20]="ffa0b4";g[29][19]="d02048"
D2["camaleao"]=g
# 7 GEMEOS: dois slimes ligados por um fio de luz
g=shift(330,0.6,0.08)
P={"o":"0c3a5c","b":"3cc0f0","B":"94ecff","w":"ffffff","d":"2488c0","k":"0c1c30","p":"ff9cc0","y":"ffe060"}
mini=["......oooooo......","....ooBBbbbboo....","...oBwwBbbbbbbo...","..oBwBbbbbbbbbbo..",".oBbbkwbbbbkwbbdo.",".obbbkkbbbbkkbbdo.","obbbpbbbkkbbbpbbdo","odbbbbbbbbbbbbbddo",".odddddddddddddoo.","..ooooooooooooo..."]
draw(g,mini,P,7,2)
Y={"y":"ffe060","Y":"ffffff","o":"c07c10"}
draw(g,[".oo.","oYyo","oyyo",".yy.",".yy.",".yo.","oy..","yo..","yy..","oy..",".yo.",".yyo","oYyo",".oo."],Y,1,6)
draw(g,mirror([".oo.","oYyo","oyyo",".yy.",".yy.",".yo.","oy..","yo..","yy..","oy..",".yo.",".yyo","oYyo",".oo."]),Y,27,6)
for x in range(4,8): g[8][x]="ffe060"
for x in range(24,28): g[8][x]="ffe060"
eyes(g,"d02c78","3c0c28","ffc0e0");D2["gemeos"]=g
# 8 MARIONETISTA: cruz de madeira, fios presos no corpo e meia mascara
g=shift(345,0.6,-0.32)
P={"o":"1c0c08","b":"9c5c28","B":"d89850","d":"6c3c18","y":"ffc83c","Y":"fff4b0","r":"c81c38"}
draw(g,["..........oBbo..........","oooooooooooBbooooooooooo","oBBBBBBbbbbyybbbbbbbbddo","oooooooooooBbooooooooooo","..........oBbo..........","..........oooo.........."],P,4,0)
L_="e8e8f8"
for x0,x1,yy in((6,4,20),(10,9,15),(21,22,15),(25,27,20)):
    for y in range(4,yy):
        x=round(x0+(x1-x0)*(y-4)/(yy-4))
        g[y][x]=L_
    for dx in(-1,0,1):
        if g[yy][max(0,min(31,x1+dx))]: g[yy][max(0,min(31,x1+dx))]="ffc83c"
for y in range(14,29):
    for x in range(16,30):
        if not g[y][x]: continue
        q=((x-20)/6.6)**2+((y-20.5)/6.8)**2
        if q<1: g[y][x]="fff8f0" if x+y<45 else "dcccd8"
        elif q<1.33 or (x==16 and q<1.4): g[y][x]="1c0c14"
b=body(g)
draw(g,["y.y.y","yyyyy","rryrr"],P,13,13)
eyes(g,"ff2c50","14040c","ffc0d0")
for x,y in((21,25),(21,26),(21,27),(22,17),(21,18),(23,18)): g[y][x]="c81c38"
for x in range(3,30):
    for y,c in((28,"c81c38"),(29,"7c1024")):
        if b(x,y): g[y][x]=c if x%4 else "ffc83c"
draw(g,[".oooo.","oRwrko","orrkko","oorroo",".oooo."],{"o":"1c0c14","w":"ffffff","r":"ff2c50","R":"ff90a0","k":"14040c"},18,20)
D2["marionetista"]=g
if __name__=="__main__":
    from PIL import ImageDraw,ImageFont
    S=8;lab=["1 Caracol","2 Boliche","3 Cozinheiro","4 Carteiro","5 Fotógrafo","6 Camaleão","7 Gêmeos","8 Marionetista"]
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
    img.save("leva5.png")
