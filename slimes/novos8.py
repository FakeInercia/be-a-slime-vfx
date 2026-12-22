exec(open("div.py").read().split("D2={}")[0])
D2={}
W={"w":"ffffff"}
def body(g): return lambda x,y: g[y][x] and T[y][x] in (K,J,I,L)
def dot(g,pts,c):
    b=body(g)
    for x,y in pts:
        if b(x,y): g[y][x]=c
# 1 PIPOCA: balde listrado + pipocas estourando em cima
g=shift(44,0.75,0.12)
b=body(g)
for y in range(17,31):
    for x in range(32):
        if b(x,y) and (x//3)%2==0 and y>=24: g[y][x]="e23c44"
P={"o":"7a5a24","w":"fffdf0","y":"ffe89a","Y":"f0c050"}
pop=[".ooo.oo.","owwwoywo","owyYwwwo",".owwwYo.","..oooo.."]
for x,y,m in((3,7,0),(11,4,0),(19,6,1),(8,9,1),(15,9,0)): draw(g,mirror(pop) if m else pop,P,x,y)
draw(g,[".oo.","owYo","owwo",".oo."],P,5,0);draw(g,[".oo.","oYwo","owwo",".oo."],P,24,1)
eyes(g,"6a3410","2a1206","ffd060"); D2["pipoca"]=g
# 2 NEVE: gorro de la e cachecol
g=shift(205,0.45,0.22)
P={"o":"5a1420","r":"d83848","R":"ff7078","d":"a0202e","w":"ffffff","g":"c8d8ec"}
hat=["............ooo.....","...........owwgo....","..........owwwggo...","......oooooowwgo....","....ooRRrrrrooo.....","...oRRrrrrrrrdo.....","..oRrrrrrrrrrrdo....","..oRrrrrrrrrrrddo...",".owwgwwgwwgwwgwwgo..",".owwgwwgwwgwwgwwgo..","..ooooooooooooooo..."]
draw(g,hat,P,6,1)
b=body(g)
for y in(27,28,29):
    for x in range(32):
        if b(x,y): g[y][x]={27:"ff7078",28:"d83848",29:"a0202e"}[y] if x%5 else "ffffff"
draw(g,[".w.","www",".w."],W,1,6);draw(g,[".w.","www",".w."],W,28,10);draw(g,["w"],W,3,14);draw(g,["w"],W,29,3)
eyes(g,"2c5c9c","10203c","9cdcff"); D2["neve"]=g
# 3 COGUMELO: chapeu grande com bolinhas
g=shift(36,0.45,0.12)
P={"o":"4a1030","r":"c8306c","R":"f0689c","d":"8c1c4c","w":"fff4ec","p":"f0c8c0","s":"e8d0b0"}
cap=["..........oooooooo..........",".......oooRRRRrrrrooo.......",".....ooRRRwwwrrrrrrrroo.....","....oRRRRwwwwwrrrrwwrrdo....","...oRRRRRwwwwprrrwwwwrrdo...","..oRwwRRRRwpprrrrwwwprrrdo..",".oRwwwwRRRrrrrrrrrpprrrrddo.",".oRwwwpRRrrrwwwrrrrrrwwrddo.","oRRRwprrrrrwwwwprrrrwwwprddo","oRRrrrrrrrrrwpprrrrrrwprrddo","oddddrrrrrrrrrrrrrrrrrddddo.",".ooodddddddddddddddddddooo..","....oooooooooooooooooooo...."]
draw(g,cap,P,2,3)
draw(g,[".oo.","oRro","oooo",".so.",".so."],P,0,24);draw(g,[".oo.","orRo","oooo",".so."],P,28,26)
eyes(g,"5a2a4a","2a0c20","ff9cc8"); D2["cogumelo"]=g
# 4 PIRATA
g=shift(178,0.7,-0.08)
P={"o":"0c0c16","k":"24243a","K":"3c3c5c","w":"f4f0e4","y":"e8b434","Y":"fff0a0","r":"d83c44"}
hat=["............oooo............","..........ookKKkoo..........","........ookkKKkkkkoo........","......ookkkwwwwwkkkkoo......",".....okkkkwowwowkkkkkko.....","...ookkkkkwwwwwwkkkkkkkoo...","..okkkkkkkkwowwkkkkkkkkkko..",".okkkkkwkkkkkkkkkkwkkkkkkko.","okkkkkkkwwwwwwwwwwkkkkkkkkko","oyyYYyyyyyyyyyyyyyyyyyYYyyyo",".oooooooooooooooooooooooooo."]
draw(g,hat,P,2,3)
eyes(g,"e8b434","0c2a30","fff0a0")
b=body(g)
draw(g,["ooooo","okkko","okkko","okkko",".ooo."],P,19,20)
for i in range(7):
    x,y=24+i,20-i//2
    if b(x,y): g[y][x]="0c0c16"
for i in range(12):
    x,y=18-i,19-i//4
    if b(x,y): g[y][x]="0c0c16"
draw(g,["ooo","oYo","oyo","ooo"],P,1,21); D2["pirata"]=g
# 5 MAGICO: cartola com coelho, varinha e estrelas
g=shift(222,0.8,-0.08)
P={"o":"140c1c","k":"2a1e3c","K":"5a4880","y":"f0b830","Y":"fff0a0","w":"ffffff","r":"e02c3c","R":"ff7888","g":"d0d0e4","p":"ffa8c4","e":"401828"}
rab=[".oo...oo.","owwo.owwo","owpo.opwo","owpo.opwo","owwoooawo".replace("a","w"),".owwwwwo.","owewwwewo","owwwpwwwo"]
draw(g,rab,P,12,0)
hat=["ooooooooooooo","oKKkkkkkkkkko","oKkkkkkkkkkko",".orRrrrrrrrr.".replace(".","o"),"oKkkkkkkkkkko"]
draw(g,hat,P,10,7)
draw(g,["ooooooooooooooooooo","oKKkkkkkkkkkkkkkkko",".ooooooooooooooooo."],P,7,11)
for q in range(7):
    draw(g,["oo","ow" if q in(0,6) else "ok","oo"],P,30-q if False else 24+q,9-q)
for q in range(8): g[max(0,9-q)][24+q if 24+q<32 else 31]="ffffff" if q in(0,1,6,7) else "2a1e3c"
star=["..Y..",".YyY.","YywyY",".YyY.","..Y.."]
draw(g,star,P,1,5);draw(g,[".Y.","YwY",".Y."],P,5,1);draw(g,["Y"],P,2,13)
b=body(g)
draw(g,["oo...oo","orooRro","orrorro","orooRro","oo...oo"],P,12,27)
eyes(g,"f0b830","101030","fff0a0"); D2["magico"]=g
# 6 NINJA: faixa na testa, mascara e shuriken
g=shift(250,0.35,-0.26)
b=body(g)
for y in(16,17,18):
    for x in range(32):
        if b(x,y): g[y][x]={16:"ff6a70",17:"e0323c",18:"9c1c28"}[y]
P={"o":"14101e","r":"e0323c","R":"ff6a70","d":"9c1c28","s":"c4ccdc","S":"ffffff","g":"7c8498"}
draw(g,["oooooooo","osSSSsgo","osgssggo","oooooooo"],P,12,15)
draw(g,["oo......",".oro....",".oRrooo.","..oRrrro","ooorrrdo","oRrrdoo.",".oooo..."],P,0,13)
sh=["....o....","...oSo...","..oSso...","oooSsgooo","oSSsosggo","ooosggooo","...osgo..","...ogo...","....o...."]
draw(g,sh,P,22,0)
for y in range(25,28):
    for x in range(8,25):
        if b(x,y) and g[y][x]: g[y][x]="1e1a30" if y>25 else "3a345a"
eyes(g,"ff4a50","ffffff" if False else "14101e","ffb0a0"); D2["ninja"]=g
# 7 FLIPERAMA: maquina na cabeca com alavanca e botoes
g=shift(285,0.8,-0.08)
P={"o":"12082a","p":"5a2ac0","P":"8c5cf0","k":"0a1428","c":"40f0e0","C":"c8fff8","y":"ffe040","r":"ff3c6c","R":"ff9cb8","g":"50f070","s":"b0b4c8"}
arc=["...oooooooooooo...","..oyyyyyyyyyyyyo..","..oyroyroyroyroo..",".oPooooooooooooPo.",".oPokkkkkkkkkkoPo.",".oPokckkkkkkrkoPo.",".oPokckkykkkrkoPo.",".oPokckkkkkkrkoPo.",".oPokkkkkkkkkkoPo.",".opoooooooooooopo.","oPPPPPPPPPPPPPPPPo","opprpppppppgpypppo","oooooooooooooooooo"]
draw(g,arc,P,7,0)
# painel de comando no corpo: alavanca na esquerda e botoes na direita, presos na gosma
panel=["..oo..............",".oRro.............",".orro.............","..os.......oo.oo..","oooooooooooyyogcoo","oPPPsPPPPPPPPPPPPo","oppppppppppppppppo",".oooooooooooooooo."]
panel=["..oo..............",".oRro.............",".orro.............","..os..............","ooosoooooooooooooo","oPPsPPPrrPyyPccPPo","opppppprrpyypccppo",".oooooooooooooooo."]
draw(g,panel,P,7,24)
eyes(g,"40f0e0","0a1428","ffffff"); D2["fliperama"]=g
# 8 TEIAS: rainha aranha (divino)
g=shift(275,0.55,-0.2)
P={"o":"12081e","k":"2c1846","K":"5a3488","w":"f4ecff","v":"b89ce8","y":"ffd050","Y":"fff4b0","r":"ff3c7c","R":"ffb0cc"}
crown=["y..y....yy....y..y","oy.oy..oYYo..yo.yo",".oyoyooyrRyooyoyo.",".oyYyyyyrryyyyYyo.","..oooooooooooooo.."]
draw(g,crown,P,7,6)
leg=["...ooooo....","..oKKKkkoo..",".oKKooookko.",".oKo....oKko","oKko.....oko","oKo.......oo","oKo.........","oKo.........","oko.........","oko.........",".oo........."]
draw(g,leg,P,0,8,True);draw(g,mirror(leg),P,20,8,True)
leg2=["..oooo","ooKkko","oKkoo.","oko...","oko...",".o...."]
draw(g,leg2,P,0,20,True);draw(g,mirror(leg2),P,26,20,True)
for x,y in[(12,12),(20,12)]: pass
b=body(g)
for (x,y) in [(16,13),(16,14),(16,15),(16,16),(13,14),(14,15),(15,16),(19,14),(18,15),(17,16),(13,16),(14,16),(18,16),(19,16),(15,14),(17,14)]:
    if b(x,y): g[y][x]="f4ecff"
for x,y in[(9,18),(22,18)]:
    draw(g,["ro","rR"],P,x,y)
draw(g,["v","v","w"],P,29,0);draw(g,["w.w",".r.","w.w"],P,28,3)
eyes(g,"ff3c7c","1c0826","ffd0e0"); D2["teias"]=g
S=6;names=list(D2)
img=Image.new("RGB",(4*204,2*204),(74,120,84))
for i,k in enumerate(names):
    for y in range(32):
        for x in range(32):
            c=D2[k][y][x]
            if c:
                X,Y=(i%4)*204+6+x*S,(i//4)*204+6+y*S
                img.paste(tuple(int(c[j:j+2],16) for j in(0,2,4)),(X,Y,X+S,Y+S))
img.save("novos8.png")
