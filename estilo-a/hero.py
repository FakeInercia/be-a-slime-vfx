from px import *
STEEL=["3a4058","5c6684","8f9bb8","c3cde0","f2f6ff"]; GOLD=["7a4a18","b87a24","e8b03a","ffdc6a","fff6c0"]
NAVY=["141a3c","1f2a5c","2e4088","4560b4","7690dc"]; RED=["4a0c20","7a142c","b0243a","dc4048","ff7a68"]
SKIN=["b06a4c","d8926a","f2bc90","ffdcb4"]; HAIR=["3a1c18","5e2e20","8a4828","b86c34","e09a50"]
SKY=["6a9ce8","9cc8ff","d0e8ff","f4faff","ffffff"]; LIGHT=["c89030","f0c850","ffe890","fff8d0","ffffff"]; WHITE=["7c86ac","a8b4d4","d2dcf0","f0f4ff","ffffff"]
GOO=["0c0616","1c0c30","32144e","54207c","8a36b4"]; DARK=["10101e","1c1c30","2c2c48","444466","6a6a90"]
def sword(c,x,top,g,blade=STEEL,rune="6ae8ff",core=("0c5a2c","2cc45c","a8ffb0"),gold=GOLD,broken=False):
    pts=[(x-5,g),(x-5,top+9),(x,top),(x+5,top+9),(x+5,g)]
    if broken: pts=[(x-5,g),(x-6,g-14),(x-4,g-17),(x-7,g-26),(x-5,top+12),(x-1,top),(x+3,top+8),(x+6,top+14),(x+4,g-28),(x+7,g-22),(x+5,g-12),(x+6,g-6),(x+5,g)]
    c.poly(pts,blade)
    for y in range(top+8,g): 
        c.px(blade[4],(x-3,y)); c.px(blade[1],(x+3,y)); c.px(blade[1] if not broken else "2a0c44",(x,y))
        if y%6<3 : c.px(rune,(x,y))
        if y%6==1: c.px(rune,(x-1,y),(x+1,y))
    c.poly([(x-3,g+4),(x+3,g+4),(x+2,g+17),(x-2,g+17)],HAIR)
    for y in range(g+6,g+17,3): c.line([(x-2,y),(x+2,y+1)],gold[2])
    c.poly([(x-12,g-4),(x-7,g-1),(x+7,g-1),(x+12,g-4),(x+10,g+4),(x+4,g+5),(x-4,g+5),(x-10,g+4)],gold)
    c.ell(x,g+19,3,3,gold)
    c.ell(x,g+1,4,4,list(core)); c.px("ffffff",(x-2,g-1),(x-1,g-1),(x-2,g))
def wing(c,cx,cy,side,scale,ang0,n,ramp):
    for i in range(n):
        a=math.radians(ang0+i*17); L=(34-i*3.2)*scale
        dx,dy=math.cos(a)*side,-math.sin(a); nx,ny=-dy,dx; w=3.6*scale
        b=(cx+dx*4,cy+dy*4); t=(cx+dx*L,cy+dy*L); m=(cx+dx*L*.62,cy+dy*L*.62)
        c.poly([(b[0]+nx*1.5,b[1]+ny*1.5),(m[0]+nx*w,m[1]+ny*w),t,(m[0]-nx*w,m[1]-ny*w),(b[0]-nx*1.5,b[1]-ny*1.5)],ramp,out="b8741c")
def hero(ph,W=160):
    c=C(W,132); o=(W-96)//2
    class S:  # desloca tudo para o centro da tela
        def __getattr__(s,n):
            f=getattr(c,n)
            def g(*a,**k):
                a=list(a)
                if n in("poly","line"): a[0]=[(x+o,y+26) for x,y in a[0]]
                elif n in("ell","rows"): a[0]+=o; a[1]+=26
                elif n=="px": a[1:]=[(x+o,y+26) for x,y in a[1:]]
                return f(*a,**k)
            return g
    s=S(); arm=NAVY if ph==1 else WHITE if ph==2 else DARK; hair=HAIR if ph==1 else ["5a78b8","88a8dc","bcd4f4","e4f0ff","ffffff"] if ph==2 else ["1a1020","382848","645078","a898b8","e8e0f0"]
    cape=RED if ph==1 else GOLD if ph==2 else GOO
    if ph==2:
        for sd in(-1,1):
            wing(s,48+sd*10,56,sd,1.25,-46,4,SKY); wing(s,48+sd*10,48,sd,2.0,4,5,SKY)
        keep=c.a.copy(); s.ell(48,14,25,25,["ffd24a","ffe890"],out="b8741c"); m=c.mask(ell=(48+o-21,14+26-21,48+o+21,14+26+21)); c.a[m]=keep[m]
        for i in range(12):
            a=i*math.pi/6; x,y=48+math.cos(a)*27,14+math.sin(a)*27
            s.poly([(x-1,y-1),(48+math.cos(a)*35,14+math.sin(a)*35),(x+1,y+1)],["ffe890"],out="b8741c")
    # capa
    if ph!=2 or True:
        s.poly([(36,44),(60,44),(70,56),(78,76),(83,88),(74,82),(69,91),(62,82),(54,90),(46,83),(37,90),(33,81),(24,86),(26,72),(30,56)],cape)
        for a,b in(((40,50),(34,78)),((56,50),(63,80)),((62,52),(72,80)),((48,60),(46,81))): s.line([a,b],cape[0])
    # pernas
    for sd in(-1,1):
        X=48+sd*7
        s.poly([(X-5,68),(X+5,68),(X+5,80),(X-5,80)],arm)
        s.poly([(X-6,77),(X+6,77),(X+6,87),(X+7+(sd>0)*2,91),(X-7-(sd<0)*2,91),(X-6,87)],STEEL if ph!=2 else GOLD)
        s.poly([(X-4,73),(X,70),(X+4,73),(X,79)],GOLD)
    # tronco
    s.poly([(35,45),(61,45),(63,55),(58,69),(38,69),(33,55)],arm)
    s.line([(37,49),(48,58),(59,49)],GOLD[3],2); s.line([(48,58),(48,67)],GOLD[2],2)
    s.poly([(48,49),(53,55),(48,62),(43,55)],GOLD); s.ell(48,55,2,2,["ffffff","6ae8ff"] if ph!=3 else ["ff4ad8","ffd0f8"])
    s.poly([(35,66),(61,66),(65,78),(56,75),(48,82),(40,75),(31,78)],arm); s.line([(32,77),(40,74),(48,81),(56,74),(64,77)],GOLD[3])
    s.poly([(36,65),(60,65),(60,69),(36,69)],GOLD); s.ell(48,67,3,3,GOLD)
    if ph==1: # trofeus: nucleos de slime no cinto
        for x,r in((38,["0c5a2c","2cc45c","a8ffb0"]),(57,["0c3a6a","3a9ae8","b8e8ff"])): s.ell(x,71,2,2,r)
    # braco direito (tela)
    if ph!=3:
        s.poly([(62,52),(70,52),(73,64),(66,66)],arm); s.poly([(66,61),(74,60),(76,70),(69,72)],STEEL if ph==1 else GOLD); s.ell(73,72,4,4,SKIN if ph==1 else WHITE)
    # braco esquerdo + espada
    s.poly([(34,52),(27,52),(20,62),(26,67)],arm)
    if ph==1: sword(s,18,-6,50)
    elif ph==2: sword(s,18,-11,50,blade=LIGHT,rune="ff9a2a",core=("b8741c","ffe890","ffffff"))
    else: sword(s,18,-6,50,blade=["1c0c30","32144e","54207c","9a5ac8","e8a8ff"],rune="ff4ad8",core=("6a0c5a","ff4ad8","ffd0f8"),gold=["2a1c20","54402c","86683a","b89a5a","e0d0a0"],broken=True)
    s.poly([(21,57),(27,59),(25,68),(16,67),(14,60)],STEEL if ph==1 else GOLD if ph==2 else DARK)
    for x in(15,18,21): s.line([(x,61),(x,66)],"0d0b18")
    # ombreiras
    for sd in(-1,1):
        if ph==3 and sd>0: continue
        X=48+sd*17
        s.poly([(X-9,54),(X-8,47),(X,42),(X+8,47),(X+9,54),(X,57)],arm); s.line([(X-9,54),(X,57),(X+9,54)],GOLD[3]); s.ell(X,49,2,2,GOLD)
        if ph==2: s.poly([(X-3,44),(X+sd*9,34),(X+4,45)],GOLD)
    # cachecol
    s.poly([(35,41),(61,41),(63,47),(55,51),(41,51),(33,47)],cape if ph!=2 else WHITE)
    if ph==1: s.poly([(58,45),(70,41),(80,45),(90,41),(86,50),(77,51),(68,49),(60,51)],RED); s.line([(62,47),(72,46),(82,47)],RED[1])
    # cabeca
    s.poly([(36,24),(60,24),(61,36),(56,43),(48,46),(40,43),(35,36)],SKIN,bias=.6)
    s.ell(34,33,2,3,SKIN); 
    if ph!=3: s.ell(62,33,2,3,SKIN)
    ey={1:("0d0b18","2e78e0","9ad8ff"),2:("b8741c","ffe890","ffffff"),3:("0d0b18","2e78e0","9ad8ff")}[ph]
    for sd,X in((-1,40),(1,52)):
        if ph==3 and sd>0: continue
        s.rows(X,29,["oooo","obbo","obwo","obbo",".oo."] if ph!=2 else ["yyyy","wwww","wwww","ywwy",".yy."],{"o":ey[0],"b":ey[1],"w":ey[2],"y":ey[0]})
        s.line([(X-1,27),(X+4,30)] if sd<0 else [(X-1,30),(X+4,27)],hair[0],2)
    s.line([(46,40),(50,40)],"7a3428"); s.px("d8926a",(48,36),(48,37))
    if ph==1: s.line([(41,35),(43,38)],"b0503c")   # cicatriz
    # cabelo
    if ph==2:  # cabelo longo ao vento, atras dos ombros ja desenhado
        s.poly([(34,34),(30,26),(27,17),(31,9),(39,4),(48,2),(57,4),(65,9),(69,17),(66,26),(62,34),(60,27),(55,29),(52,23),(48,28),(44,23),(41,29),(36,27)],hair)
        s.poly([(63,14),(74,15),(82,9),(80,18),(90,18),(80,26),(84,33),(73,31),(68,34),(64,26)],hair)
        s.poly([(33,16),(24,17),(27,22),(20,25),(27,29),(26,36),(33,35),(35,26)],hair)
        for l in([(39,8),(42,22)],[(48,5),(48,21)],[(57,8),(54,21)],[(66,18),(78,16)],[(67,25),(77,24)],[(28,25),(33,24)]): s.line(l,hair[1])
        for l in([(44,6),(45,16)],[(35,13),(38,22)]): s.line(l,hair[4])
    elif True:
        s.poly([(34,33),(31,24),(27,22),(32,18),(29,11),(37,13),(38,5),(45,10),(51,2),(54,10),(63,6),(62,14),(69,15),(64,21),(66,28),(62,33),(60,26),(56,29),(54,23),(49,29),(46,23),(42,29),(39,25),(36,28)],hair)
        for l in([(38,14),(41,22)],[(47,11),(48,22)],[(56,12),(54,20)],[(33,19),(38,22)],[(62,17),(58,23)]): s.line(l,hair[1]); 
        for l in([(41,11),(44,18)],[(51,7),(51,16)]): s.line(l,hair[4])
    # tiara
    if ph!=3:
        s.line([(36,25),(60,25)],GOLD[3],2); s.poly([(48,20),(52,25),(48,30),(44,25)],GOLD); s.ell(48,25,1,1,["ff5a5a","ffd0d0"] if ph==1 else ["6ae8ff","ffffff"])
        if ph==2:
            for sd in(-1,1):
                for k in range(3): s.poly([(48+sd*13,25-k*2),(48+sd*(22-k*2),12-k*4),(48+sd*14,20-k*3)],GOLD)
    else:
        s.line([(36,25),(47,25)],GOLD[2],2); s.poly([(47,21),(49,25),(46,29),(44,25)],GOLD[:4])
        goo(s,c,o)
    return c
def goo(s,c,o):
    R=GOO; mg="ff4ad8"; lt="ffd0f8"
    # metade direita vira gosma: cabeca, ombro e braco-garra
    s.poly([(50,18),(58,13),(64,16),(68,24),(67,36),(62,44),(54,47),(51,42),(53,36),(49,31),(52,25)],R)
    s.poly([(58,16),(63,2),(72,-5),(70,6),(67,20)],["2a1430","54304a","9a6a6a","d8b898","fff0d0"]) # chifre
    s.ell(59,31,5,5,["8a1478",mg,"ff9af0",lt]); s.poly([(59,27),(61,31),(59,36),(57,31)],["0c0616"],outline=False); s.px("ffffff",(56,29),(57,28))
    s.poly([(54,40),(64,37),(62,42),(56,44)],["0c0616"],outline=False)
    for x in(55,58,61): s.px("ffffff",(x,40),(x,41))
    s.poly([(55,45),(66,41),(78,45),(84,55),(86,66),(80,72),(70,66),(64,60),(60,66),(55,60)],R)
    s.poly([(74,62),(87,60),(94,72),(93,84),(88,90),(80,88),(73,80),(71,70)],R)
    for a,b,t in(((73,80),(78,86),(70,96)),((80,86),(86,88),(81,99)),((87,87),(92,84),(93,98))): s.poly([a,b,t],["54304a","9a6a6a","d8b898","fff0d0"])
    for x,y,r in((72,51,3),(82,75,3),(64,53,2),(80,62,2)): s.ell(x,y,r,r,["8a1478",mg,lt]); s.px("0c0616",(x,y))
    for l in([(63,47),(68,57)],[(78,50),(82,58)],[(76,70),(79,82)]): s.line(l,R[4])
    # gosma escorrendo no peito e na perna
    s.poly([(55,46),(62,48),(62,60),(59,74),(57,62),(54,68),(52,56)],R); s.ell(59,79,1,2,R)
    s.poly([(50,72),(60,71),(62,84),(58,91),(55,84),(52,88)],R)
    s.line([(40,51),(44,57),(41,61),(45,66)],mg); s.line([(37,56),(41,58)],mg); s.line([(31,47),(34,52),(31,55)],mg)
    s.line([(38,34),(40,38),(38,41)],"8a1478"); s.line([(43,79),(41,86)],mg)
    for x,y,r in((90,50,1),(73,38,2),(26,78,1),(95,62,1),(76,30,1)): s.ell(x,y,r,r,R)
if __name__=="__main__":
    W=Image.new("RGBA",(160*3,132),(38,44,60,255))
    for i in(1,2,3): W.alpha_composite(hero(i).img(),((i-1)*160,0))
    W.resize((160*3*4,132*4),0).convert("RGB").save("p.png")
