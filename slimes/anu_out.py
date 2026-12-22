exec(open("kit.py").read())
S=Image.new("RGBA",(256,256),(0,0,0,0))
# mumia 2 quadros 26x30
for f in(0,1):
    I,d=new(26,30);B,L,D,E="e8dcb8","fff8e0","b8a478","8c7848"
    d.ellipse((7,2,18,13),fill=H(B));d.ellipse((8,3,13,8),fill=H(L));d.rectangle((8,13,18,21),fill=H(B));d.rectangle((8,13,10,21),fill=H(L));d.rectangle((16,13,18,21),fill=H(D))
    d.rectangle((17,13+f,23,15+f),fill=H(B));d.rectangle((17,17-f,24,19-f),fill=H(D))
    d.rectangle((9-f,22,12-f,27-f),fill=H(B));d.rectangle((14+f,22,17+f,26+f),fill=H(D))
    for y in(5,10,15,18,24): d.line((8,y+1,18,y-1),fill=H(E))
    d.rectangle((12,6,18,8),fill=H("20142c"));d.rectangle((13,7,14,7),fill=H("b060ff"));d.rectangle((16,7,17,7),fill=H("b060ff"));d.line((7,12,4,16+f),fill=H(L));d.line((4,16+f,2,15+f),fill=H(L))
    S.paste(ol(I),(f*27,0))
# escaravelho dourado 2 quadros 16x14
for f in(0,1):
    I,d=new(16,14)
    for s in(-1,1):
        for q in range(3): d.line((8,4+q*3,8+s*(6+(f+q)%2),3+q*3+(f+q)%2),fill=H("7c5010"))
    d.ellipse((4,2,11,12),fill=H("f0b428"));d.ellipse((5,3,8,7),fill=H("fff0a0"));d.line((8,4,8,12),fill=H("a87414"));d.rectangle((6,1,9,3),fill=H("2c6cd8"));S.paste(ol(I,H("3a2408")),(56+f*17,0))
# obelisco 22x54
I,d=new(22,54);d.polygon([(11,1),(15,8),(7,8)],fill=H("ffe070"));d.polygon([(11,1),(15,8),(11,8)],fill=H("d89c20"));d.polygon([(7,9),(15,9),(18,47),(4,47)],fill=H("e0c890"));d.polygon([(12,9),(15,9),(18,47),(12,47)],fill=H("b89860"));d.rectangle((2,48,19,52),fill=H("c8a870"));d.line((2,48,19,48),fill=H("fff0c8"))
for y,k in((14,0),(20,1),(26,2),(32,0),(38,1)):
    c=H("2c6cd8")
    if k==0: d.ellipse((8,y,12,y+3),outline=c);d.point((10,y+1),fill=c)
    elif k==1: d.line((8,y+3,10,y),fill=c);d.line((10,y,12,y+3),fill=c)
    else: d.line((8,y,12,y),fill=c);d.line((8,y+2,12,y+2),fill=c)
S.paste(ol(I),(92,0))
# piramide 124x78
I,d=new(124,78);d.polygon([(62,2),(122,74),(2,74)],fill=H("e8c878"));d.polygon([(62,2),(122,74),(74,74)],fill=H("b08c48"))
for y in range(10,75,8):
    k=(y-2)/72;d.line((62-60*k,y,62+12*k,y),fill=H("c8a458"));d.line((62+12*k,y,62+60*k,y),fill=H("8c6c34"))
    random.seed(y)
    for _ in range(int(k*9)):
        x=62-60*k+random.random()*70*k;d.line((x,y,x,min(74,y+7)),fill=H("c8a458"))
d.polygon([(62,2),(73,15),(51,15)],fill=H("ffe070"));d.polygon([(62,2),(73,15),(64,15)],fill=H("e0a020"))
d.rectangle((48,58,62,74),fill=H("2a1a10"));d.rectangle((46,56,64,58),fill=H("ffe070"));S.paste(ol(I),(116,0))
# olho de Horus 72x46
I,d=new(72,46);G,GG="f0b428","fff0a0"
d.polygon([(4,20),(20,9),(40,7),(56,13),(68,20),(56,27),(38,31),(18,28)],fill=H(G));d.polygon([(10,20),(22,12),(40,11),(56,16),(62,20),(54,24),(38,27),(20,24)],fill=H("fffbe8"));d.ellipse((28,10,46,28),fill=H("2c6cd8"));d.ellipse((32,14,42,24),fill=H("0c1024"));d.rectangle((34,15,36,17),fill=H("ffffff"))
d.line((6,8,24,2),fill=H(G),width=3);d.line((24,2,48,2),fill=H(G),width=3);d.line((48,2,66,9),fill=H(G),width=3)
d.line((36,31,34,42),fill=H(G),width=3);d.line((22,29,14,38),fill=H(G),width=3);d.arc((6,32,18,44),30,300,fill=H(G),width=2);d.line((8,8,24,3),fill=H(GG))
S.paste(ol(I,H("3a2408")),(0,84))
# balanca 60x40
I,d=new(60,40);d.rectangle((28,4,31,34),fill=H("f0b428"));d.rectangle((20,34,39,37),fill=H("d89c20"));d.ellipse((26,1,33,8),fill=H("fff0a0"));S.paste(ol(I,H("3a2408")),(74,84))
# prato 22x18
I,d=new(22,18);d.line((11,1,3,10),fill=H("d89c20"));d.line((11,1,19,10),fill=H("d89c20"));d.pieslice((2,4,20,16),0,180,fill=H("f0b428"));d.line((2,10,20,10),fill=H("fff0a0"));S.paste(ol(I,H("3a2408")),(136,84))
# alma 12x14
I,d=new(12,14);d.ellipse((2,4,9,11),fill=H("b0fff0"));d.polygon([(4,5),(6,0),(8,5)],fill=H("b0fff0"));d.rectangle((4,7,5,8),fill=H("1c4048"));d.rectangle((7,7,8,8),fill=H("1c4048"));S.paste(ol(I,H("2c8c90")),(160,84))
ank=["................",".....oooooo.....","....oYyyyyyo....","...oYyoooyydo...","...oYyo.oyydo...","...oYyo.oyydo...","....oyyoyydo....",".ooooyyyydoooo..",".oYYYyyyyyyydo..",".oyyyyyyyyyydo..",".ooooyyyydoooo..","....oyyyydo.....","....oyyyydo.....","....oyyyydo.....","....oooooo......"]
def shc(c):
    h,l,s=hls(c)
    if c in("ffffff","ff9db8"): return c
    if .06<h<.17 and s>.4: return rgb(.47,l,.75)            # ouro vira turquesa
    if .55<h<.72 and s>.55 and l>.35: return rgb(.98,l,.7)  # faixas azuis viram vermelho
    if .55<h<.75: return rgb(.10,1-l*.62,.32)               # corpo escuro vira marfim
    return c
saida("anubis",ank,{"o":"3a2408","y":"f0b428","Y":"fff0a0","d":"a87414"},shc,S,"anu")
