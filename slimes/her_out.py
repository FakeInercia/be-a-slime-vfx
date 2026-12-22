exec(open("kit.py").read())
D2["falsoheroi"]=D2["heroi"]
S=Image.new("RGBA",(256,256),(0,0,0,0))
# cortes: 3 quadros 56x64, meia-lua virada pra direita (claros: a cor vem do jogo)
for f,(a0,a1,w) in enumerate(((-80,10,13),(-80,75,15),(-20,80,7))):
    I,_=new(56,64)
    for y in range(64):
        for x in range(56):
            dx,dy=x-14,y-32;r=math.hypot(dx,dy*0.98);a=math.degrees(math.atan2(dy,dx))
            if a0<=a<=a1:
                k=(a-a0)/(a1-a0);t=w*math.sin(math.pi*min(1,max(0,k*.9+.05)))**.7
                if 37-t<=r<=38:
                    q=(38-r)/max(t,1);I.putpixel((x,y),H("ffffff" if q<.3 else "e4e4f0" if q<.6 else "b0b0c8" if q<.85 else "8080a0"))
    S.paste(I,(f*57,0))
# espadao 30x92 (ponta pra baixo)
I,d=new(30,92);d.ellipse((11,1,18,8),fill=H("ffcc40"));d.point((13,3),fill=H("fff4b0"));d.rectangle((13,9,16,22),fill=H("d02c44"))
for y in(11,15,19): d.line((13,y+1,16,y-1),fill=H("ff6c74"))
d.polygon([(2,24),(27,24),(24,30),(5,30)],fill=H("ffcc40"));d.line((3,24,26,24),fill=H("fff4b0"));d.line((6,30,23,30),fill=H("b07c18"));d.ellipse((12,24,17,30),fill=H("b050ff"))
d.polygon([(8,31),(21,31),(21,78),(15,90),(14,90),(8,78)],fill=H("dce8ff"));d.polygon([(15,31),(21,31),(21,78),(15,90)],fill=H("8ca4d8"));d.line((14,33,14,84),fill=H("ffffff"));d.line((21,31,21,78),fill=H("5c6c98"));S.paste(ol(I,H("0c0818")),(172,0))
# disquete do save 28x28
I,d=new(28,28);d.polygon([(2,2),(22,2),(25,5),(25,25),(2,25)],fill=H("2c78f0"));d.line((3,3,3,24),fill=H("7cc0ff"));d.line((25,6,25,25),fill=H("184c a8".replace(" ","")));d.rectangle((8,2,19,10),fill=H("d8e0f0"));d.rectangle((15,3,17,9),fill=H("30406c"));d.rectangle((6,14,21,25),fill=H("fffdf0"))
for y in(17,20,23): d.line((8,y,19,y),fill=H("8cb0e0"))
S.paste(ol(I,H("0c1430")),(204,0))
# estrela do parry 60x60
I,d=new(60,60)
for a,r,w in((0,28,5),(90,28,5),(45,17,4),(135,17,4)):
    c,s=math.cos(math.radians(a)),math.sin(math.radians(a));d.polygon([(30+c*r,30+s*r),(30-s*w,30+c*w),(30-c*r,30-s*r),(30+s*w,30-c*w)],fill=H("fff4b0"))
d.ellipse((22,22,38,38),fill=H("ffffff"));S.paste(I,(0,66))
# fantasma (o proprio slime) 32x32
for y in range(32):
    for x in range(32):
        c=D2["heroi"][y][x]
        if c: S.putpixel((64+x,66+y),H(c))
# coroa partida / marca da fase 3: chama roxa 2 quadros 20x26
for f in(0,1):
    I,d=new(20,26);d.polygon([(10,1+f*2),(14,8),(17,13),(16,20),(10,24),(4,20),(3,13),(7,10+f)],fill=H("8c30d8"));d.polygon([(10,8+f),(14,15),(13,20),(10,22),(7,20),(6,15)],fill=H("e070ff"));d.polygon([(10,14),(12,18),(10,21),(8,18)],fill=H("ffffff"));S.paste(ol(I,H("2c0c50")),(98+f*21,66))
sh=["................",".....ooo........",".....oYyoo......","......oYyyo.....",".......oYyyo....","........oYyyo...","........oYyyo...","........oWYyyo..","........oWYyyo..","........oYyyo...","........oYyyo...",".......oYyyo....","......oYyyo.....",".....oYyoo......",".....ooo........","................"]
def shc(c):
    h,l,s=hls(c)
    if c=="ffffff": return c
    if s>.2 and .68<h<.82 and l<.42 or l<.16 and .6<h<.9: return rgb(.12,min(.93,.98-l*.55),.35) if l>.1 else c   # corpo roxo vira branco marfim (heroi de luz)
    if .68<h<.86: return rgb(.55,l,s)      # rachadura roxa vira azul
    if .06<h<.17: return rgb(.98,l*.92,s*.9)  # ouro vira carmim
    return c
saida("falsoheroi",sh,{"o":"5c2c08","y":"ffcc40","Y":"fff4b0","W":"ffffff"},shc,S,"her")
