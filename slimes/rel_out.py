exec(open("rel.py").read().split('if __name__')[0])
S=Image.new("RGBA",(256,256),(0,0,0,0));D=O
def put(I,x,y,c=O): S.paste(ol(I,c) if c else I,(x,y))
# portal 26x36, 2 quadros
for f in(0,1):
    I,d=new(26,36)
    for r,c in((0,"7a5cff"),(2,"a8f0ff"),(4,"5fa8ff"),(6,"5a2a8a"),(8,"1a1030")): d.ellipse((1+r,1+r*1.2,24-r,34-r*1.2),fill=H(c))
    for q in range(7):
        a=q*.9+f*.45;d.point((12.5+math.cos(a)*9,17.5+math.sin(a)*13),fill=H("ffffff"));d.point((12.5+math.cos(a+.3)*5,17.5+math.sin(a+.3)*8),fill=H("b070f0"))
    put(I,f*27,0)
# genio 42x46
I,d=new(42,46);d.polygon([(21,45),(15,38),(24,34),(13,27),(29,27),(30,35),(23,40)],fill=H("5fa8ff"));d.polygon([(21,45),(18,39),(25,35)],fill=H("a8f0ff"));d.ellipse((10,17,32,31),fill=H("5fa8ff"));d.ellipse((12,18,22,26),fill=H("8ac4ff"));d.ellipse((4,20,12,28),fill=H("5fa8ff"));d.ellipse((30,20,38,28),fill=H("2a6ad0"));d.rectangle((9,26,33,28),fill=H("ffd24a"))
d.ellipse((13,5,29,20),fill=H("5fa8ff"));d.ellipse((15,6,21,12),fill=H("8ac4ff"));d.rectangle((12,3,30,7),fill=H("ffd24a"));d.ellipse((15,0,27,7),fill=H("ffffff"));d.ellipse((19,2,23,6),fill=H("e8485a"));d.rectangle((16,11,18,14),fill=H("ffffff"));d.rectangle((24,11,26,14),fill=H("ffffff"));d.rectangle((17,12,18,14),fill=H("1a1426"));d.rectangle((25,12,26,14),fill=H("1a1426"));d.arc((17,12,25,18),10,170,fill=H("1a1426"));put(I,54,0)
# espada na pedra 34x44
I,d=new(34,44);d.polygon([(3,42),(6,31),(13,27),(22,27),(29,32),(32,42)],fill=H("6a7088"));d.polygon([(4,41),(7,32),(14,28),(16,41)],fill=H("8c94ac"));d.line((9,36,13,40),fill=H("4a5068"));d.line((23,31,27,37),fill=H("4a5068"));d.rectangle((14,11,20,30),fill=H("c8e0ff"));d.rectangle((14,11,16,30),fill=H("ffffff"));d.rectangle((19,11,20,30),fill=H("7a98d0"));d.rectangle((8,9,26,12),fill=H("ffd24a"));d.line((8,9,26,9),fill=H("fff4b0"));d.rectangle((15,2,19,9),fill=H("d02c44"));d.line((15,4,19,3),fill=H("ff6c74"));d.line((15,7,19,6),fill=H("ff6c74"));d.ellipse((14,0,20,4),fill=H("ffd24a"));put(I,98,0)
# espadao deitado (ponta pra direita) 50x16
I,d=new(50,16);d.ellipse((0,5,5,10),fill=H("ffd24a"));d.rectangle((4,6,11,9),fill=H("d02c44"));d.rectangle((11,1,14,14),fill=H("ffd24a"));d.polygon([(15,4),(42,4),(48,7.5),(42,11),(15,11)],fill=H("c8e0ff"));d.polygon([(15,8),(47,8),(42,11),(15,11)],fill=H("7a98d0"));d.line((15,5,42,5),fill=H("ffffff"));put(I,134,0)
# vulcao 46x32
I,d=new(46,32);d.polygon([(2,30),(15,8),(30,8),(44,30)],fill=H("6a4020"));d.polygon([(3,30),(15,8),(20,8),(16,30)],fill=H("9a6038"));d.ellipse((14,4,31,11),fill=H("4a2810"));d.ellipse((16,5,29,10),fill=H("ff8a3a"));d.ellipse((19,6,26,9),fill=H("ffd24a"));d.polygon([(20,9),(26,9),(28,18),(25,16),(24,25),(21,17),(18,20)],fill=H("ff8a3a"));d.line((23,10,23,20),fill=H("ffd24a"));put(I,186,0)
# meteoro 48x48
I,d=new(48,48);d.ellipse((5,5,43,43),fill=H("6a4020"));d.ellipse((7,6,36,34),fill=H("9a6038"));d.ellipse((10,8,26,22),fill=H("b88050"))
for x,y,r in((30,14,5),(16,28,6),(34,31,4),(22,12,3),(27,36,3)): d.ellipse((x-r,y-r,x+r,y+r),fill=H("4a2810"));d.ellipse((x-r+1,y-r+2,x+r,y+r),fill=H("7a4c28"))
d.rectangle((17,19,20,23),fill=H("ffffff"));d.rectangle((28,19,31,23),fill=H("ffffff"));d.rectangle((19,20,20,23),fill=H("1a1426"));d.rectangle((30,20,31,23),fill=H("1a1426"));d.line((22,27,27,27),fill=H("1a1426"));put(I,0,48)
# fogo de artificio 48x48 (claro: a cor vem do jogo) 2 quadros
for f in(0,1):
    I,d=new(48,48)
    for q in range(14):
        a=q*math.pi/7;r=10+f*10
        for k in range(0,4 if f==0 else 3): 
            R=r-k*3;d.rectangle((24+math.cos(a)*R-1,24+math.sin(a)*R-1,24+math.cos(a)*R+(0 if k else 1),24+math.sin(a)*R+(0 if k else 1)),fill=H(("ffffff","e8e8f0","c0c0d0","9090a8")[k]))
    if f==0: d.ellipse((20,20,27,27),fill=H("ffffff"))
    put(I,50+f*49,48,None)
# botao 46x30: solto e apertado
for f in(0,1):
    I,d=new(46,30);d.ellipse((1,12,44,28),fill=H("6a7088"));d.ellipse((1,10,44,25),fill=H("c0c6d6"));y=6*f
    d.ellipse((8,3+y,37,19 if not f else 20),fill=H("8a2030"));d.ellipse((8,1+y,37,15+y//2),fill=H("e8485a"));d.ellipse((12,3+y,24,8+y),fill=H("ff8a96"))
    for x in range(4,44,8): d.rectangle((x,23,x+3,24),fill=H("ffd24a"))
    put(I,148,48+f*31)
# elo 8x8, bola 28x28, anzol 10x14
I,d=new(8,8);d.ellipse((1,1,6,6),outline=H("c0c6d6"),width=2);put(I,196,48)
I,d=new(28,28);d.ellipse((4,4,23,23),fill=H("5a6078"));d.ellipse((5,5,17,17),fill=H("8c94ac"));d.ellipse((7,7,11,11),fill=H("ffffff"))
for a in range(0,360,45): x,y=13.5+math.cos(math.radians(a))*11.5,13.5+math.sin(math.radians(a))*11.5;d.rectangle((x-1,y-1,x+1,y+1),fill=H("c0c6d6"))
put(I,205,48)
I,d=new(12,16);d.line((8,1,8,9),fill=H("d8dce8"),width=2);d.arc((2,5,9,13),0,190,fill=H("d8dce8"),width=2);d.point((2,8),fill=H("ffffff"));put(I,234,48)
# geiser 28x64 2 quadros
for f in(0,1):
    I,d=new(28,64);d.ellipse((3,56,24,62),fill=H("6a4020"));d.rectangle((9,12,18,59),fill=H("5fa8ff"));d.rectangle((11,12,14,59),fill=H("a8f0ff"));d.rectangle((13,14,13,56),fill=H("ffffff"))
    for x,y,r in((8,10,6),(19,9,6),(14,6,6)): d.ellipse((x-r,y-r+f,x+r,y+r+f),fill=H("d8f4ff"))
    d.ellipse((9,1+f,17,8+f),fill=H("ffffff"))
    for q in range(5): d.point((5+(q*7+f*3)%18,18+q*8),fill=H("a8f0ff"))
    put(I,f*29,98)
# coroa de vidro 28x20 e cacos
I,d=new(28,20);d.polygon([(2,17),(1,4),(8,10),(13.5,1),(19,10),(26,4),(25,17)],fill=H("a8f0ff"));d.polygon([(14,2),(19,10),(26,5),(25,17),(15,17)],fill=H("6ac8f0"));d.line((4,8,5,15),fill=H("ffffff"));d.line((13,5,13,15),fill=H("ffffff"));d.rectangle((3,16,24,18),fill=H("5fa8ff"));put(I,60,98)
I,d=new(28,20);
for t in([(3,12),(7,8),(8,14)],[(12,4),(16,7),(13,12)],[(19,10),(24,7),(23,14)],[(10,15),(15,14),(12,18)],[(18,2),(21,5),(17,6)]): d.polygon(t,fill=H("a8f0ff"))
put(I,60,120)
# pintinho 18x18, dragaozinho 24x22 (2 quadros)
for f in(0,1):
    I,d=new(18,18);d.ellipse((3,4,14,15),fill=H("ffd24a"));d.ellipse((4,5,9,10),fill=H("fff4b0"));d.rectangle((14,8,16,9),fill=H("ff8a3a"));d.rectangle((11,7,12,8),fill=H("1a1426"));d.line((6,15,6-f,16),fill=H("ff8a3a"));d.line((10,15,10+f,16),fill=H("ff8a3a"));d.polygon([(3,9),(8,9),(4,12+f)],fill=H("d8a020"));put(I,90+f*19,98)
    I,d=new(26,22);d.ellipse((6,8,18,19),fill=H("4ab89a"));d.ellipse((9,12,16,19),fill=H("e8f4c0"));d.ellipse((13,3,23,12),fill=H("4ab89a"));d.rectangle((19,6,20,8),fill=H("1a1426"));d.polygon([(15,3),(14,0),(18,3)],fill=H("ffd24a"));d.polygon([(9,10),(2,2+f*7),(12,8)],fill=H("8a6cf0"));d.line((7,16,2,18),fill=H("4ab89a"),width=2);d.point((22,9),fill=H("8a2030"));put(I,90+f*27,118)
# pedacinho: floco, estrela, moeda, pagina, caco 9x9
for i,(sh,c) in enumerate((("floco","ffffff"),("estrela","fff4b0"),("moeda","ffd24a"),("pagina","f4e8d0"),("gema","b070f0"),("bolha","a8f0ff"))):
    I,d=new(12,12)
    if sh=="floco":
        d.line((6,1,6,10),fill=H(c));d.line((1,6,10,6),fill=H(c));d.line((3,3,9,9),fill=H("c8f0ff"));d.line((3,9,9,3),fill=H("c8f0ff"))
    elif sh=="estrela": d.polygon([(5.5,1),(7,4),(10,5.5),(7,7),(5.5,10),(4,7),(1,5.5),(4,4)],fill=H(c))
    elif sh=="moeda": d.ellipse((1,1,10,10),fill=H(c));d.ellipse((3,3,8,8),fill=H("b8862a"));d.rectangle((5,3,6,8),fill=H("fff4b0"))
    elif sh=="pagina": d.rectangle((2,1,9,10),fill=H(c));[d.line((3,y,8,y),fill=H("b09070")) for y in(3,5,7)]
    elif sh=="gema": d.polygon([(3,2),(8,2),(10,5),(5.5,10),(1,5)],fill=H(c));d.line((3,3,5,3),fill=H("ffffff"))
    else: d.ellipse((1,1,10,10),fill=H(c));d.ellipse((2,2,9,9),fill=H("e0faff"));d.point((3,3),fill=H("ffffff"))
    put(I,146+i*13,112)
S.resize((512,512),0).save("rel_fx.png")
v=Image.new("RGB",(256,142),(74,120,84));v.paste(S,(0,0),S);v.resize((1024,568),0).save("/tmp/relfx.png")
# linhas do SlimeArt
out=[]
for k,i in ICON.items():
    P={};rows=[];q="oabcdefghijklmnpqrstuvwxyz"
    for y in range(16):
        s=""
        for x in range(16):
            c=i.im.getpixel((x,y))
            if not c[3]: s+=".";continue
            h="%02x%02x%02x"%c[:3]
            if h not in P.values(): P[q[len(P)]]=h
            s+=[a for a,b in P.items() if b==h][0]
        rows.append(s)
    a,b=enc16(rows,P);out.append('\t["r_%s"] = { s = 16, p = "%s", r = "%s" },'%(k,a,b))
open("rel_art.txt","w").write("\n".join(out));print(len("\n".join(out)))
