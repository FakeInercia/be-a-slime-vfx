import numpy as np,math
from PIL import Image,ImageDraw
OUT=(28,14,40,255)
def outline(I,c=OUT):
    a=np.array(I);q=a[...,3]>0;d=q.copy();d[1:]|=q[:-1];d[:-1]|=q[1:];d[:,1:]|=q[:,:-1];d[:,:-1]|=q[:,1:]
    a[d&~q]=c;return Image.fromarray(a)
W,H=92,84
def L(): I=Image.new('RGBA',(W,H),(0,0,0,0));return I,ImageDraw.Draw(I)
def hx(s): return tuple(int(s[i:i+2],16) for i in(0,2,4))+(255,)
def shade(mask,pal,cx,cy,rx,ry,fold=None):
    """volume em faixas de cor: luz em cima/esquerda"""
    a=np.zeros((H,W,4),np.uint8);n=len(pal)
    for y in range(H):
        for x in range(W):
            if mask[y,x]:
                u,v=(x-cx)/rx,(y-cy)/ry;t=.5+.34*u+.42*v
                if fold: t+=fold(x,y)
                a[y,x]=hx(pal[max(0,min(n-1,int(t*n)))])
    return Image.fromarray(a)
def poly(pts,blob=None):
    I,d=L();d.polygon(pts,fill=(255,)*4)
    return np.array(I)[...,3]>0
def ell(*b):
    I,d=L();d.ellipse(b,fill=(255,)*4);return np.array(I)[...,3]>0
def frame(f):
    C,_=L()
    # mochila grande
    I=shade(poly([(8,34),(12,28),(34,28),(38,34),(38,72),(34,76),(12,76),(8,72)]),['c98a4e','a86c3a','8a552c','6c3f22','522e1a'],22,50,17,26)
    d=ImageDraw.Draw(I)
    d.rectangle((9,40,37,43),fill=hx('5a3420'));d.rectangle((9,40,37,40),fill=hx('7c4a2a'));d.rectangle((20,38,25,46),fill=hx('e8b440'));d.rectangle((21,39,24,41),fill=hx('fff0a0'));d.rectangle((22,42,23,44),fill=hx('6a4410'))
    d.rectangle((11,54,24,70),fill=hx('7a4a28'));d.rectangle((11,54,24,56),fill=hx('a06a3a'));d.point((17,58),fill=hx('e8b440'));d.point((18,58),fill=hx('e8b440'))
    C.alpha_composite(outline(I))
    # rolo de tapete em cima
    I=shade(poly([(5,20),(7,17),(37,17),(39,20),(39,27),(37,30),(7,30),(5,27)]),['8fe0c4','5cc0a4','3c9a88','2a746c'],22,23,18,8)
    d=ImageDraw.Draw(I)
    for x in(12,30): d.rectangle((x,17,x+2,30),fill=hx('6c3f22'));d.line((x,17,x,30),fill=hx('a86c3a'))
    d.ellipse((4,18,11,29),fill=hx('3c9a88'));d.ellipse((6,20,9,27),fill=hx('8fe0c4'));d.point((7,23),fill=hx('2a746c'));d.point((8,24),fill=hx('2a746c'))
    C.alpha_composite(outline(I))
    # espada e pergaminho saindo
    I,d=L();d.line((33,16,40,3),fill=hx('dfe8f4'),width=3);d.line((33,16,40,3),fill=hx('ffffff'));d.line((29,14,37,18),fill=hx('e8b440'),width=2);C.alpha_composite(outline(I))
    I,d=L();d.rectangle((13,6,19,17),fill=hx('f6e6bc'));d.rectangle((18,6,19,17),fill=hx('d0b47c'));d.rectangle((12,5,20,7),fill=hx('fff6da'));d.rectangle((13,11,19,12),fill=hx('d84a5a'));C.alpha_composite(outline(I))
    # vara e lampiao
    I,d=L();d.line((79,12,79,78),fill=hx('8a552c'),width=3);d.line((78,12,78,78),fill=hx('c08048'));d.arc((68,6,81,18),180,360,fill=hx('8a552c'),width=2);C.alpha_composite(outline(I))
    # corpo: gosma com capa
    cape=poly([(20,77),(20,66),(24,52),(31,38),(39,27),(47,19),(54,14),(57,12),(58,17),(62,23),(68,31),(74,43),(78,56),(80,68),(80,77)])
    I=shade(cape,['a884f0','8460d4','6846b4','4e3392','3a2472','281852'],50,48,34,40,lambda x,y:.07*math.sin(x*.55+y*.12) if y>50 else 0)
    C.alpha_composite(outline(I))
    # abertura do capuz + rosto de gosma
    I,d=L();d.ellipse((31,31,70,66),fill=hx('1c1030'));I2=I
    C.alpha_composite(I2)
    d=ImageDraw.Draw(C);d.arc((30,30,71,67),150,330,fill=hx('c8acff'),width=1);d.arc((29,29,72,68),160,320,fill=hx('8460d4'),width=1)
    face=ell(34,38,67,68)
    I=shade(face,['c4ffd8','84f0b4','54d494','34ac78','20805e'],50,50,20,20)
    C.alpha_composite(I)
    d=ImageDraw.Draw(C)
    d.pieslice((31,29,70,60),180,360,fill=hx('1c1030')) if False else None
    for x in range(34,68):  # sombra do capuz na testa
        for y in range(38,45):
            if face[y,x] and y<42+abs(x-50)//6: C.putpixel((x,y),hx('1c6a52'))
    d.rectangle((37,46,40,47),fill=hx('ecfff4'))
    for x in(41,55):
        if f==1: d.rectangle((x,52,x+4,53),fill=hx('10302c'))
        else:
            d.rectangle((x,48,x+4,55),fill=hx('10302c'));d.rectangle((x,48,x+1,50),fill=(255,255,255,255));d.rectangle((x+3,53,x+3,54),fill=hx('54d494'))
    d.rectangle((37,56,39,57),fill=hx('ff9cb4'));d.rectangle((62,56,64,57),fill=hx('ff9cb4'))
    d.line((47,57,48,58),fill=hx('10302c'));d.line((49,58,51,58),fill=hx('10302c'));d.line((52,58,54,56),fill=hx('10302c')) # sorriso maroto
    # gola com fecho e barra dourada
    I,d=L();d.polygon([(28,62),(36,66),(50,69),(64,66),(73,62),(75,69),(64,74),(50,76),(36,74),(26,69)],fill=hx('d84a5a'));d.polygon([(28,62),(36,66),(50,69),(64,66),(73,62),(73,64),(64,68),(50,71),(36,68),(28,64)],fill=hx('ff8a8a'));d.polygon([(26,69),(36,74),(50,76),(64,74),(75,69),(74,67),(64,72),(50,74),(36,72),(27,67)],fill=hx('9c2c48'))
    C.alpha_composite(outline(I))
    I,d=L();d.ellipse((45,67,55,77),fill=hx('e8a830'));d.ellipse((46,68,53,74),fill=hx('ffe890'));d.polygon([(50,69),(53,72),(50,75),(47,72)],fill=hx('40d0e8'));d.point((49,71),fill=(255,255,255,255));C.alpha_composite(outline(I))
    d=ImageDraw.Draw(C);d.line((21,79,79,79),fill=OUT)
    d.rectangle((21,77,79,78),fill=hx('e8b440'));d.line((21,77,60,77),fill=hx('fff0a0'))
    for x in range(24,78,6): d.point((x,78),fill=hx('9c6a18'))
    # lampiao aceso
    I,d=L();d.rectangle((65,18,73,20),fill=hx('8a6a30'));d.rectangle((64,31,74,33),fill=hx('8a6a30'));d.rectangle((65,21,73,30),fill=hx('ffb030'));d.rectangle((67,22,71,29),fill=hx('fff0a0'));d.rectangle((68,24 if f else 23,70,28),fill=(255,255,255,255));d.line((69,14,69,17),fill=hx('c0a060'));C.alpha_composite(outline(I))
    # maozinha de gosma segurando a vara
    I,d=L();d.ellipse((74,48,84,57),fill=hx('54d494'));d.ellipse((75,49,80,53),fill=hx('c4ffd8'));C.alpha_composite(outline(I))
    return C
fr=[frame(0),frame(1)]
for i,x in enumerate(fr): x.save(f'merc{i}.png')
bg=Image.new('RGBA',(W*2,H),(60,120,80,255));bg.alpha_composite(fr[0]);bg.alpha_composite(fr[1],(W,0));bg.resize((W*12,H*6),0).save('v2.png')
