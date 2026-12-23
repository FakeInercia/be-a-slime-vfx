exec(open("kit.py").read())
_s=open("leva5.py").read().split("D2={}\n",1)[1].split('if __name__')[0]
_H=H;D2={};exec(_s);H=_H
S=Image.new("RGBA",(256,256),(0,0,0,0))
CELLS={}
def put(k,I,x,y,n=1):
    S.paste(I,(x,y));CELLS[k]=(x,y,I.width,I.height)
def art(rows,P,pad=1):
    w=max(map(len,rows));I=Image.new("RGBA",(w,len(rows)),(0,0,0,0))
    for y,r in enumerate(rows):
        for x,c in enumerate(r):
            if c in P: I.putpixel((x,y),H(P[c]))
    return I
# PACOTE 26x24
I,d=new(26,24);d.rectangle((2,5,23,22),fill=H("c88c4c"));d.rectangle((2,5,23,9),fill=H("e8b878"));d.rectangle((19,10,23,22),fill=H("9c6430"));d.rectangle((11,5,14,22),fill=H("e83c4c"));d.rectangle((11,5,14,9),fill=H("ff8890"));d.line((2,10,23,10),fill=H("7c4c20"))
d.polygon([(12,5),(5,1),(4,5)],fill=H("e83c4c"));d.polygon([(13,5),(20,1),(21,5)],fill=H("ff6c78"));d.rectangle((4,14,9,18),fill=H("fff8e8"));d.line((5,16,8,16),fill=H("6078a0"));put("pacote",ol(I,H("2c1408")),0,0)
# PACOTE-BOMBA
J=I.copy();d=ImageDraw.Draw(J);d.rectangle((3,12,9,19),fill=H("20202c"));d.ellipse((4,13,8,17),fill=H("ff4040"));d.rectangle((16,12,17,20),fill=H("ffe060"));put("bomba",ol(J,H("2c0408")),27,0)
# CAIXA DE CORREIO 30x44 (0 fechada, 1 com bandeira erguida e carta)
for f in(0,1):
    I,d=new(30,44);d.rectangle((13,24,17,42),fill=H("8c5424"));d.line((13,24,13,42),fill=H("c08040"))
    d.rectangle((3,10,26,25),fill=H("2c60c8"));d.pieslice((3,2,26,20),180,360,fill=H("5c90f0"));d.rectangle((3,11,7,25),fill=H("5c90f0"));d.rectangle((22,11,26,25),fill=H("1c3c84"))
    d.rectangle((8,14,20,17),fill=H("14183c"));d.line((8,18,20,18),fill=H("a8c8ff"))
    if f: d.rectangle((9,8,19,15),fill=H("ffffff"));d.line((9,8,14,12),fill=H("a0b0d0"));d.line((19,8,14,12),fill=H("a0b0d0"));d.point((14,12),fill=H("e83c4c"))
    d.rectangle((26,3 if f else 14,28,16),fill=H("ffc83c"))
    if f: d.rectangle((22,2,28,7),fill=H("ff4858"))
    put("caixa" if not f else "_c1",ol(I),54+f*31,0)
CELLS["caixa"]=CELLS["caixa"][:4]+(31,);CELLS.pop("_c1")
# AVIAO DE PAPEL 30x18
I,d=new(30,18);d.polygon([(28,8),(2,1),(9,9)],fill=H("ffffff"));d.polygon([(28,8),(9,9),(7,16)],fill=H("b8c8e8"));d.polygon([(28,8),(9,9),(2,1)],outline=H("d8e4f8"));d.polygon([(9,9),(7,16),(12,12)],fill=H("8098c8"));d.line((16,6,22,7),fill=H("e83c4c"));put("aviao",ol(I,H("20305c")),118,0)
# CARIMBO 34x34
I,d=new(34,34);d.ellipse((2,2,31,31),outline=H("e83c4c"),width=3);d.ellipse((7,7,26,26),outline=H("e83c4c"));d.line((9,17,14,22),fill=H("e83c4c"),width=3);d.line((14,22,24,11),fill=H("e83c4c"),width=3)
random.seed(4)
for _ in range(40): I.putpixel((random.randrange(34),random.randrange(34)),(0,0,0,0))
put("carimbo",I,150,0)
# PONTA DA LINGUA 16x14
I,d=new(16,14);d.ellipse((2,1,14,12),fill=H("ff3c64"));d.ellipse((4,2,9,6),fill=H("ffa0b4"));d.rectangle((0,5,4,9),fill=H("e02c50"));put("lingua",ol(I,H("5c0820")),186,0)
# ESCUDO 28x32
I,d=new(28,32);d.polygon([(3,3),(24,3),(24,17),(14,29),(3,17)],fill=H("4888e8"));d.polygon([(14,3),(24,3),(24,17),(14,29)],fill=H("2c58b0"));d.rectangle((12,3,15,28),fill=H("ffd050"));d.rectangle((3,10,24,13),fill=H("ffd050"));d.line((4,4,22,4),fill=H("a8d0ff"));put("escudo",ol(I),0,46)
# MARTELO 36x42
I,d=new(36,42);d.rectangle((16,16,19,40),fill=H("8c5424"));d.line((16,16,16,40),fill=H("d09050"));d.rectangle((3,3,32,17),fill=H("a0a8bc"));d.rectangle((3,3,32,6),fill=H("e0e4f0"));d.rectangle((3,14,32,17),fill=H("606880"));d.rectangle((3,3,7,17),fill=H("48e0a8"));d.rectangle((28,3,32,17),fill=H("f0509c"));put("martelo",ol(I),30,46)
# CORTE 44x52 (meia lua)
I,_=new(44,52)
for y in range(52):
    for x in range(44):
        dx,dy=x-8,y-26;r=math.hypot(dx,dy);a=math.degrees(math.atan2(dy,dx))
        if -75<=a<=75:
            t=12*math.sin(math.pi*(a+80)/160)
            if 31-t<=r<=32: q=(32-r)/max(t,1);I.putpixel((x,y),H("ffffff" if q<.3 else "d8ffe8" if q<.6 else "68e8b0"))
put("corte",I,68,46)
# BOMBA 18x20
I,d=new(18,20);d.ellipse((2,5,15,18),fill=H("30303c"));d.ellipse((4,7,8,11),fill=H("8088a0"));d.rectangle((7,2,10,6),fill=H("70748c"));d.line((10,2,13,1),fill=H("ffd040"));d.point((14,0),fill=H("ff5020"));put("granada",ol(I),113,46)
# CRUZ DE MADEIRA 48x22
I,d=new(48,22);d.rectangle((2,8,45,13),fill=H("9c5c28"));d.rectangle((2,8,45,9),fill=H("d89850"));d.rectangle((2,13,45,13),fill=H("6c3c18"));d.rectangle((21,2,26,19),fill=H("9c5c28"));d.rectangle((21,2,22,19),fill=H("d89850"));d.rectangle((22,9,25,12),fill=H("ffc83c"))
for x in(5,14,33,42): d.rectangle((x-1,7,x+1,14),fill=H("ffc83c"))
put("cruz",ol(I,H("1c0c08")),132,46)
# AGULHA 12x30
I,d=new(12,30);d.polygon([(4,8),(7,8),(6,28),(5,28)],fill=H("e8ecf8"));d.line((7,8,6,26),fill=H("8c98b8"));d.ellipse((2,1,9,9),fill=H("e02440"));d.ellipse((3,2,6,5),fill=H("ff98a8"));put("agulha",ol(I),181,46)
# CORTINA 32x96 (repete pros lados)
I,d=new(32,96)
for x in range(32):
    k=.5+.5*math.sin(x/32*2*math.pi*2)
    c=rgb(.965,.13+.24*k,.75)
    d.line((x,0,x,95),fill=H(c))
d.rectangle((0,86,31,89),fill=H("ffc83c"));d.line((0,86,31,86),fill=H("fff4b0"))
for x in range(0,32,4): d.rectangle((x+1,90,x+2,94),fill=H("e0a020"));
for y in range(90,96):
    for x in range(32):
        if x%4 in(0,3): I.putpixel((x,y),(0,0,0,0))
put("cortina",I,200,46)
# MASCARAS comedia/tragedia 26x28
for f,(c,m) in enumerate((("fff4d8",1),("c8b8e8",-1))):
    I,d=new(26,28);d.polygon([(3,3),(22,3),(23,14),(13,26),(2,14)],fill=H(c));d.line((3,3,22,3),fill=H("ffffff"))
    for x in(6,15): d.rectangle((x,8,x+4,11),fill=H("1c0c14"))
    if m>0: d.arc((6,10,19,21),20,160,fill=H("c81c38"),width=2)
    else: d.arc((6,17,19,28),200,340,fill=H("38207c"),width=2)
    d.rectangle((4,15,6,16),fill=H("ff9cb0"));d.rectangle((19,15,21,16),fill=H("ff9cb0"))
    put("mascara" if f==0 else "_m",ol(I),0+f*27,92)
CELLS["mascara"]=CELLS["mascara"][:4]+(27,);CELLS.pop("_m")
# BONECO DE PANO DO SLIME (duble) 32x32: o proprio marionetista
g=D2["marionetista"]
I=Image.new("RGBA",(32,32),(0,0,0,0))
for y in range(9,32):
    for x in range(32):
        if g[y][x]: I.putpixel((x,y),H(g[y][x]))
put("duble",I,56,102)
# RAIO/FOLHA de confete 3 cores 10x10
for i,c in enumerate(("ff4860","ffd040","58c8ff","68e088")):
    I,d=new(10,10);d.polygon([(2,1),(8,3),(7,8),(1,6)],fill=H(c));S.paste(I,(92+i*11,102))
CELLS["confete"]=(92,102,10,10,11)
# camaleao virado em inimigo: olho de torre (sem pupila), pupila e rabo enrolado
I,d=new(18,18);d.ellipse((1,1,16,16),fill=H("40c898"));d.ellipse((2,2,12,9),fill=H("90f4c8"));d.arc((1,1,16,16),20,160,fill=H("1c8468"),width=2);d.ellipse((5,5,12,12),fill=H("ffe860"));d.arc((5,5,12,12),20,160,fill=H("e8a030"));put("olho",ol(I,H("0c3c30")),0,140)
I,d=new(7,7);d.ellipse((1,1,5,5),fill=H("101820"));d.point((2,2),fill=H("ffffff"));put("pupila",I,20,140)
I,_=new(30,30)
import math
for q in range(400):
    a=q/400*4.6*math.pi/1.5;r=13-q/400*11.5
    x,y=15+math.cos(a)*r,15+math.sin(a)*r;w=3.4-q/400*1.8
    for X in range(30):
        for Y in range(30):
            if (X-x)**2+(Y-y)**2<w*w: I.putpixel((X,Y),H(["40c898","f05ca0"][int(q/36)%2] if (Y-y)<w*.35 else ["1c8468","a83070"][int(q/36)%2]))
put("rabo",ol(I,H("0c3c30")),30,140)
S.resize((512,512),0).save("l5_fx.png")
print({k:v for k,v in CELLS.items()})
# TIROS 16x16
def L(*r): return [x.ljust(16,".")[:16] for x in r]
SH={
"carteiro":(["................","................","................",".oooooooooooooo.",".owwwwwwwwwwwwo.",".oswwwwwwwwwwso.",".owsswwwwwwsswo.",".owwwsswwsswwwo.",".owwwwwrrwwwwwo.",".owwwwrrrrwwwwo.",".owwwwwrrwwwwwo.",".oggggggggggggo.",".oooooooooooooo.","................","................","................"],{"o":"20305c","w":"ffffff","s":"a8b8d8","r":"e83c4c","g":"d0dcf0"}),
"camaleao":(["................","................","................","................","......oooo......",".oooooRrrroo....","orrrrrRRrrrro...","orrrrrrrrrrrro..","orrrrrrrrrrddo..",".ooooorrrrddo...",".....oodddoo....",".......ooo......","................","................","................","................"],{"o":"5c0820","r":"ff3c64","R":"ffb0c0","d":"c82048"}),
"camaadaga":(["................","................","................","................",".........oooo...","..ooo..oossswoo.",".obyoooswwwwwwso","obbyygssssssssso",".obyooogggggggo.","..ooo..oooggoo..",".........ooo....","................","................","................","................","................"],{"o":"14101e","b":"38c890","y":"ffd040","s":"c4d0e4","w":"ffffff","g":"7c88a4"}),
"camaflecha":(["................","................","................","................","................","oo.........oo...","ogoo.......osoo.",".oggooooooooswso","ogbbbbbbbbbbswwo",".oggooooooooswso","ogoo.......osoo.","oo.........oo...","................","................","................","................"],{"o":"1c1008","g":"48e0a8","b":"c08040","s":"c4d0e4","w":"ffffff"}),
"camaorbe":(["................","......oooo......","....oovvvvoo....","...ovvVVVvvvo...","..ovvVWWVvvvvo..","..ovVWWVVvvvvo..",".ovvVWVVvvvpvvo.",".ovvVVVvvvppvdo.",".ovvvvvvvvpvvdo.",".ovvpvvvvvvvddo.","..ovppvvvvvddo..","..ovvpvvvvdddo..","...ovvvvdddoo...","....oodddoo.....","......ooo.......","................"],{"o":"1c0c38","v":"8c4cf0","V":"c8a0ff","W":"ffffff","p":"48f0c0","d":"5c28b0"}),
}
def shc_cart(c):
    h,l,s=hls(c)
    if s>.25 and (h>.9 or h<.02) and l>.35: return rgb(.47,l*.92,s*.9)      # corpo rosa vira turquesa
    if .55<h<.72 and s>.3: return rgb(.12,l*1.1,.85)                           # azul do quepe vira dourado
    return c
def shc_cama(c):
    h,l,s=hls(c)
    if s<.12: return c
    if .33<h<.55: return rgb(.86,min(.85,l*1.02),max(s,.6))
    if .95<h or h<.03: return rgb(.52,l,s)
    return rgb(h+.45,l,s)
def shc_mar(c):
    h,l,s=hls(c)
    if s>.2 and (h>.9 or h<.02) and l<.45: return rgb(.62,l*.95,.6)
    if c in("c81c38","7c1024","ff2c50"): return rgb(.52,l,s)
    if .03<h<.13 and l<.65: return rgb(.6,l*.75+.25,.15)
    return c
out=[];shi=[]
for id,f in(("carteiro",shc_cart),("camaleao",shc_cama),("marionetista",shc_mar)):
    p,r=enc(D2[id]);sp=",".join(f(c) for c in p.split(","))
    out.append('\t["s_%s"] = { s = 32, p = "%s", r = "%s" },'%(id,p,r));shi.append('\t%s = "%s",'%(id,sp))
    D2[id+"_s"]=decode(sp,r)
for k,(sh,SP) in SH.items():
    a,b=enc16([r.ljust(16,".") for r in sh],SP);out.append('\t["t_%s"] = { s = 16, p = "%s", r = "%s" },'%(k,a,b))
open("l5_art.txt","w").write("\n".join(out)+"\n");open("l5_shiny.txt","w").write("\n".join(shi)+"\n")
v=Image.new("RGBA",(420,256),(74,120,84,255));v.alpha_composite(S)
for q,id in enumerate(("carteiro","camaleao","marionetista")):
    for e,sfx in enumerate(("","_s")):
        for y in range(32):
            for x in range(32):
                c=D2[id+sfx][y][x]
                if c: v.putpixel((262+e*40+x,10+q*40+y),H(c))
for q,(k,(sh,SP)) in enumerate(SH.items()):
    for y,row in enumerate(sh):
        for x,c in enumerate(row[:16]):
            if c!=".": v.putpixel((262+q*20+x,140+y),H(SP[c]))
v.resize((1260,768),0).save("l5_v.png")
