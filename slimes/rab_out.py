exec(open("kit.py").read())
S=Image.new("RGBA",(256,256),(0,0,0,0))
K,W=H("20202c"),H("ffffff");Rr,Bl,Ye,Gr,Or,Pk=H("e83c4c"),H("3c78e8"),H("ffc830"),H("3cb450"),H("ff8a30"),H("ff8ca4")
paper=lambda I: ol(I,W)
# boneco de palito com espada e coroa, 2 quadros 28x32
for f in(0,1):
    I,d=new(28,32)
    d.ellipse((7,6,17,15),fill=H("fffdf4"),outline=K);d.point([(10,10),(14,10)],fill=K);d.line((10,13,14,13),fill=Rr)
    d.line([(7,6),(7,2),(10,5),(12,1),(14,5),(17,2),(17,6)],fill=Ye);d.line((8,6,16,6),fill=Ye)
    d.line((12,16,12,23),fill=K,width=2);d.line((12,18,6,20+f),fill=K);d.line((13,18,19,16-f*3),fill=K)
    d.line((12,23,8-f*2,29),fill=K);d.line((13,23,16+f*2,29),fill=K)
    y=15-f*3;d.line((19,y+1,25,y-7),fill=Bl,width=2);d.line((18,y-2,22,y+1),fill=Or)
    S.paste(paper(I),(f*29,0))
# foguete 20x32
I,d=new(20,32);d.polygon([(10,2),(15,10),(15,22),(5,22),(5,10)],fill=H("fffdf4"),outline=K);d.polygon([(10,2),(14,9),(6,9)],fill=Rr,outline=K);d.ellipse((7,12,13,18),fill=Bl,outline=K);d.polygon([(5,17),(2,24),(5,22)],fill=Rr,outline=K);d.polygon([(15,17),(18,24),(15,22)],fill=Rr,outline=K);d.polygon([(7,23),(13,23),(10,30)],fill=Or);d.line((10,23,10,27),fill=Ye);S.paste(paper(I),(58,0))
# sol com carinha 2 quadros 38x38
for f in(0,1):
    I,d=new(38,38)
    for q in range(10):
        a=math.radians(q*36+f*18);r1,r2=11,16 if q%2 else 14
        d.line((19+math.cos(a)*r1,19+math.sin(a)*r1,19+math.cos(a)*r2,19+math.sin(a)*r2),fill=Or,width=2)
    d.ellipse((9,9,29,29),fill=Ye,outline=K)
    for y in range(12,28,3): d.line((12,y+2,18,y-2),fill=H("ffe27a"))
    d.rectangle((14,16,15,18),fill=K);d.rectangle((22,16,23,18),fill=K);d.arc((14,16,24,25),20,160,fill=K);d.point([(12,21),(26,21)],fill=Rr)
    S.paste(paper(I),(80+f*39,0))
# bomba 26x30
I,d=new(26,30);d.ellipse((3,9,21,27),fill=H("34344c"),outline=K);d.line((7,13,10,11),fill=W);d.line((7,14,7,16),fill=W);d.line([(14,9),(16,5),(20,6)],fill=H("9c7040"));d.line((20,3,20,9),fill=Or);d.line((17,6,23,6),fill=Ye);d.rectangle((9,17,10,19),fill=W);d.rectangle((14,17,15,19),fill=W);d.line((10,23,14,22),fill=Rr);S.paste(paper(I),(160,0))
# lanca apontando pra direita 70x14
I,d=new(70,14);d.line((3,7,50,7),fill=H("b87c3c"),width=3);d.line((3,6,50,6),fill=H("e0a860"));d.polygon([(48,2),(67,7),(48,12)],fill=H("bcd4f4"),outline=K);d.line((52,6,60,7),fill=W);d.line((8,4,3,2),fill=Rr);d.line((8,10,3,12),fill=Rr);d.line((13,4,8,2),fill=Rr);d.line((13,10,8,12),fill=Rr);S.paste(paper(I),(0,42))
# raio 24x64
I,d=new(24,64);d.polygon([(13,2),(20,2),(13,24),(20,24),(7,61),(11,34),(4,34)],fill=Ye,outline=K);d.line((14,6,8,30),fill=H("fff4b0"));S.paste(paper(I),(74,42))
# lapis (ponta embaixo) 16x48
I,d=new(16,48);d.rectangle((4,3,11,7),fill=Pk,outline=K);d.rectangle((4,8,11,10),fill=H("c8c8d8"),outline=K);d.rectangle((4,11,11,35),fill=Ye,outline=K);d.line((6,12,6,34),fill=H("ffe88c"));d.line((9,12,9,34),fill=H("d8901c"),width=2);d.polygon([(4,36),(11,36),(8,45),(7,45)],fill=H("f4d4a4"),outline=K);d.line((7,42,8,45),fill=K,width=2);S.paste(paper(I),(100,42))
# borracha 34x26
I,d=new(34,26);d.polygon([(3,10),(9,3),(30,3),(24,10)],fill=H("ffb4c4"),outline=K);d.rectangle((3,10,24,22),fill=Pk,outline=K);d.polygon([(24,10),(30,3),(30,15),(24,22)],fill=H("d85c78"),outline=K);d.polygon([(12,10),(18,3),(30,3),(30,15),(24,22),(12,22)],fill=Bl,outline=K);d.polygon([(24,10),(30,3),(30,15),(24,22)],fill=H("2850a8"),outline=K);d.line((12,10,24,10),fill=K);d.line((14,14,22,14),fill=W);d.line((14,17,20,17),fill=W);S.paste(paper(I),(118,42))
# estouro rabiscado 60x60
I,d=new(60,60);p=[]
for q in range(24):
    a=math.radians(q*15);r=27 if q%2 else 17;p.append((30+math.cos(a)*r,30+math.sin(a)*r))
d.polygon(p,fill=Or,outline=K);p=[(30+(x-30)*.68,30+(y-30)*.68) for x,y in p];d.polygon(p,fill=Ye);p=[(30+(x-30)*.5,30+(y-30)*.5) for x,y in p];d.polygon(p,fill=W)
random.seed(4)
for _ in range(9):
    a=random.random()*6.28;d.line((30+math.cos(a)*14,30+math.sin(a)*14,30+math.cos(a)*22,30+math.sin(a)*22),fill=Rr)
S.paste(paper(I),(154,42))
sh=["................","............ooo.","...........opPo.","..........ocpo..",".........oycco..","........oyydo...",".......oyydo....","......oyydo.....",".....oyydo......","....oyydo.......","...owydo........","...owwo.........","..ooo...........",".oo.............","................","................"]
def shc(c):
    h,l,s=hls(c)
    if s<.25 or l>.96 or c in("fdfdf8","fcfcf4"): return rgb(.62,max(.06,1-l*.86),.35) if l>.5 else rgb(.13,.9,.6)   # papel vira papel preto; traco preto vira giz
    if .5<h<.68: return rgb(.5,.42,.6)
    return c
saida("rabisco",sh,{"o":"20202c","y":"ffc830","d":"d8901c","p":"ff8ca4","P":"ffc4d0","c":"c8c8d8","w":"f4d4a4"},shc,S,"rab")
