from b2 import *
ST=["141c34","2c4068","5078a8","90b8d8","e8f8ff"]; BK=["08080c","18161e","2e2a36","4c4656","7c7488"]; HOT=["7a0c04","e03010","ff8c20","ffe880"]
def steel(ph=None):
    c=C(196,170,38); rk=rock(ph,96,123,2.5); q=ph or 0; an=0 if ph is None else 1
    # leque de espadas nas costas
    c.f=rk
    for i,a in enumerate((62,38,14,-10)): sw(c,122,56-i*2,a+an*3*math.sin(q+i*.5),58-i*4,4.5,G["blade"],None,GD,["1c6aa0","58d8ff","e0ffff"],hl=8)
    c.poly([(108,40),(126,36),(134,52),(126,68),(110,66)],GD); 
    c.f=cape(ph,40,120,6); c.poly([(88,60),(122,56),(134,84),(144,116),(134,112),(128,121),(118,110),(108,120),(98,100)],["0c1440","1c2c7c","3450b8","6c8ce8"],bias=-.6); c.line([(118,66),(132,110)],"0c1440",2)
    limb_=limb
    c.f=rk; limb_(c,(116,54),(132,72),9,7,ST,bias=-.6); limb_(c,(132,72),(126,92),7,6,ST,bias=-.3); c.poly([(118,86),(134,84),(136,94),(120,96)],GD); sw(c,126,102,-62,1,1,ST,None,GD,HOT,hl=1) if 0 else None
    c.poly([(121,95),(133,95),(131,104),(123,104)],G["iron"]); 
    for x,k,b in((102,1,-.7),(76,0,.1)):
        c.f=leg(ph,k,82,123,14,12); c.poly([(x-9,80),(x+9,80),(x+8,100),(x-7,100)],ST,bias=b); c.poly([(x-8,100),(x+8,100),(x+9,114),(x+11,123),(x-17,123),(x-10,113)],ST,bias=b); c.poly([(x-11,97),(x-2,88),(x+9,96),(x,110)],GD,bias=b); c.poly([(x-6,97),(x-1,93),(x+4,97),(x,104)],ST,bias=b+.4); c.line([(x-14,119),(x+10,119)],GD[2])
    c.f=rk; c.poly([(66,42),(112,38),(122,54),(114,76),(106,86),(74,87),(66,74),(60,56)],ST); c.line([(90,44),(91,84)],ST[4]); 
    for y in(70,77): c.line([(68,y+2),(91,y+7),(114,y)],ST[0],2); c.line([(68,y+4),(91,y+9),(114,y+2)],ST[3])
    c.poly([(70,44),(91,54),(110,41),(108,54),(91,70),(73,58)],GD,bias=-.1); c.ell(91,58,8,8,GD); c.ell(91,58,6,6,["04101c","0c2c48"]); f=an*math.sin(q*2); c.poly([(86,61),(88,55-f),(91,58),(94,53+f),(96,61),(91,64)],["1c8ce0","60d8ff","f0ffff"],outline=False); c.line([(91,52),(91,64)],ST[1])
    c.poly([(70,82),(112,79),(118,98),(108,94),(102,108),(92,94),(82,110),(76,95),(66,100)],["0c1440","1c2c7c","3450b8","6c8ce8"]); c.poly([(68,80),(113,77),(113,84),(69,87)],GD)
    # espadao na mao da frente
    c.f=lambda x,y:(rk(x,y)[0]+an*4*math.cos(q),rk(x,y)[1]+an*2*math.sin(q)); sw(c,38,84,107,88,7,G["blade"],"58d8ff",GD,["1c6aa0","58d8ff","e0ffff"],hl=18)
    limb_(c,(64,52),(46,68),9,8,ST,bias=.3); limb_(c,(48,66),(38,82),9,10,ST,bias=.4); c.poly([(28,78),(48,76),(52,90),(42,99),(28,96),(23,86)],ST,bias=.7); c.poly([(32,70),(50,68),(53,76),(30,79)],GD); [c.line([(26,84+k*4),(40,83+k*4)],ST[0]) for k in range(3)]
    c.f=rk
    for x,sd,b in((114,1,-.4),(66,-1,.4)):
        for k in(1,0): c.poly([(x-15+k*2,50+k*8),(x-11+k*2,36+k*8),(x,30+k*8),(x+11-k*2,36+k*8),(x+15-k*2,50+k*8),(x,58+k*7)],ST,bias=b); c.line([(x-15+k*2,50+k*8),(x,57+k*7),(x+15-k*2,50+k*8)],GD[3])
        c.poly([(x-4,34),(x+sd*8,26),(x+sd*20,12),(x+sd*14,34),(x+5,40)],ST,bias=b); c.ell(x,43,2,2,["1c6aa0","58d8ff","e0ffff"])
    c.poly([(94,6),(104,-12),(124,-20),(146,-14),(134,-10),(148,0),(130,-2),(138,12),(118,6),(104,14)],CR); c.line([(104,-6),(130,-12)],CR[4]); c.line([(104,2),(128,0)],CR[0])
    c.poly([(76,8),(82,-4),(94,-8),(106,-2),(110,12),(106,30),(96,42),(84,38),(77,24)],ST,bias=.3); c.poly([(75,13),(92,14),(107,10),(106,16),(92,21),(77,19)],["04060c"],outline=False)
    c.px("58d8ff",*[(80+i,15+j) for i in range(5) for j in(0,1)],*[(95+i,15+j) for i in range(5) for j in(0,1)]); c.px("ffffff",(81,15),(82,15),(96,15),(97,15)); c.line([(93,-7),(92,38)],ST[4]); [c.line([(81+k*3,26),(82+k*3,33)],"04060c") for k in(0,1,2,5,6,7)]; c.line([(77,24),(84,38),(96,42),(106,30)],GD[2]); c.poly([(74,8),(92,2),(110,6),(109,11),(92,8),(76,13)],GD); c.poly([(76,8),(64,0),(60,-14),(72,-6),(82,2)],GD); c.poly([(106,4),(116,-4),(118,-16),(110,-8),(102,0)],GD)
    return c.img()
def black(ph=None):
    c=C(216,184,52); rk=rock(ph,100,123,3.5); q=ph or 0; an=0 if ph is None else 1; X=8
    c.f=lambda x,y:(x+X,y)
    F=lambda f:(lambda x,y:f(x+X,y))
    # fogo e fumaca saindo das costas
    for x,y,h,p in((112,30,34,0),(124,34,28,1.4),(134,44,24,2.6),(100,24,26,3.3)):
        w=an*4*math.sin(q+p); c.poly([(x-8,y+6),(x-7,y-h*.4),(x-2+w*.5,y-h*.2),(x+w,y-h),(x+4+w*.5,y-h*.4),(x+9+w,y-h*.65),(x+9,y+8)],HOT,out="3a0604"); c.poly([(x-3,y+4),(x-2,y-h*.2),(x+1+w*.4,y-h*.5),(x+5,y+4)],["ff8c20","ffe880","fffbe0"],outline=False)
    c.f=F(cape(ph,36,120,10)); c.poly([(62,42),(130,38),(146,70),(160,108),(150,104),(152,122),(138,110),(130,124),(118,108),(104,122),(92,104),(70,118),(56,100)],["0a0408","1c0a10","3c1018","741c20"],bias=-.7)
    for l in([(128,54),(144,108)],[(116,60),(128,116)],[(136,60),(154,104)]): c.line(l,"0a0408",2)
    for x,y in((149,104),(151,120),(131,121),(104,119),(70,115)): c.px("ff8c20",(x,y),(x,y-1)); c.px("e03010",(x-1,y-2),(x+1,y-1))
    for x,k,b in((106,1,-.7),(74,0,.1)):
        c.f=F(leg(ph,k,84,123,12,11)); c.poly([(x-11,82),(x+11,82),(x+10,102),(x-9,102)],BK,bias=b); c.poly([(x-10,100),(x+10,100),(x+11,114),(x+14,123),(x-20,123),(x-12,113)],BK,bias=b); c.poly([(x-13,98),(x-6,82),(x+1,90),(x+12,86),(x+9,100),(x,112)],BK,bias=b+.6); c.line([(x-6,104),(x-2,112),(x-6,119)],"ff5018"); c.poly([(x-20,123),(x-13,114),(x-12,123)],CL_); c.line([(x-9,102),(x+9,101)],"e03010")
    c.f=F(rk); limb(c,(122,54),(142,72),11,9,BK,bias=-.5); limb(c,(142,72),(144,92),9,10,BK,bias=-.2)
    for a,b in(((137,96),(128,112)),((144,98),(142,116)),((150,95),(156,111))): c.line([a,b],"0d0b18",7); c.line([a,b],BK[3],5); c.poly([(b[0]-3,b[1]-3),(b[0]+3,b[1]-3),(b[0]+(b[0]-a[0])*.4,b[1]+9)],HOT[1:])
    c.poly([(134,86),(154,84),(156,98),(134,100)],BK); c.line([(136,92),(153,90)],"ff5018")
    c.poly([(54,40),(122,34),(134,54),(126,80),(108,94),(76,95),(58,80),(46,58)],BK); c.line([(56,70),(88,76),(128,66)],BK[0],2)
    # fornalha virou boca
    c.poly([(66,68),(78,62),(92,64),(106,61),(118,66),(112,82),(92,90),(74,84)],["1c0404","4c0c04"]); f=an*2*math.sin(q*2); c.poly([(72,82),(76,72+f),(82,78),(88,68-f),(94,78),(101,69+f),(106,77),(112,72-f),(108,83),(92,88)],HOT,outline=False); teeth(c,(68,68),(117,66),7,8); teeth(c,(76,85),(108,84),5,7,-1)
    for l in([(60,50),(68,56),(64,64)],[(112,44),(118,52),(114,58),(122,64)],[(84,46),(90,54),(86,60)]): c.line(l,"e03010",2); c.line(l,"ffb040")
    c.poly([(68,88),(118,85),(120,104),(110,97),(102,112),(93,99),(84,113),(77,99),(66,106)],["1c0a10","3c1018","741c20","b02c28"]); c.line([(68,89),(118,86)],BK[3],3)
    # espada colossal
    c.f=F(lambda x,y:(rk(x,y)[0]+an*4*math.cos(q),rk(x,y)[1]+an*2*math.sin(q))); sw(c,30,86,104,104,9,["14080c","2c1218","50202a","8c3038","ff6848"],"ff8c20",BK[1:],HOT,hl=20,jag=1,seed=4)
    limb(c,(54,54),(36,68),11,9,BK,bias=.3); limb(c,(38,66),(30,84),10,11,BK,bias=.4); c.poly([(18,80),(40,78),(45,92),(34,102),(20,99),(14,89)],BK,bias=.7); [c.line([(17,87+k*4),(32,86+k*4)],BK[0]) for k in range(3)]; c.poly([(24,74),(14,62),(32,68)],CL_); c.poly([(42,72),(50,84),(40,82)],CL_); c.line([(28,72),(34,78),(30,82)],"ff5018")
    c.f=F(rk)
    for x,sd,b in((124,1,-.3),(54,-1,.5)):
        for k in(2,1,0): c.poly([(x-18+k*2,50+k*7),(x-13+k*2,34+k*8),(x,26+k*8),(x+13-k*2,34+k*8),(x+18-k*2,50+k*7),(x,60+k*6)],BK,bias=b); c.line([(x-17+k*2,50+k*7),(x,59+k*6),(x+17-k*2,50+k*7)],"b02818")
        for dx,h in((-8,14),(4,24),(14,16)): c.poly([(x+sd*dx-4,36),(x+sd*(dx+6),30-h),(x+sd*dx+5,38)],CL_,bias=b)
    c.poly([(68,6),(76,-6),(90,-10),(104,-4),(109,10),(106,28),(98,38),(94,46),(86,40),(80,45),(74,36),(68,24)],BK,bias=.5); c.poly([(68,9),(86,17),(86,23),(72,19)],["0c0204"],outline=False); c.poly([(108,8),(92,17),(92,23),(106,18)],["0c0204"],outline=False)
    c.line([(72,13),(82,19)],"ff5018",3); c.line([(105,12),(95,19)],"ff5018",3); c.px("fff0a0",(76,16),(77,16),(78,17),(100,16),(101,15),(99,16)); 
    for k in range(4): c.line([(78+k*6,30),(79+k*6,38)],"0c0204",2); c.px("ff8c20",(79+k*6,36),(79+k*6,37))
    for sd in(-1,1):
        L=lambda p:[(88+sd*x,y) for x,y in p]; c.poly(L([(14,4),(28,0),(36,-14),(32,-36),(44,-16),(42,2),(30,14),(18,16)]),["1c1418","443038","846058","c8a088"]); [c.line(L([(26+k*5,-1-k*7),(32+k*4,3-k*8)]),"1c1418") for k in range(3)]; c.poly(L([(10,-4),(16,-12),(16,-24),(22,-10),(18,2)]),["1c1418","443038","846058","c8a088"])
    c.poly([(82,-6),(89,-22),(96,-7),(89,2)],HOT); return c.img()
CL_=["3a2c30","7c6460","c4a898","f0e0d0"]
def tele(i,n=24,w=330):
    """mago: flutua, some num circulo de runas e aparece do outro lado"""
    S=tele.s if hasattr(tele,"s") else None
    if S is None: S=tele.s=mage()
    im=Image.new("RGBA",(w,190)); g=168; k=i%n; side=(i//n)%2; xa,xb=(86,244) if not side else (244,86)
    def circ(x,r,a,rot):
        l=Image.new("RGBA",im.size); d=ImageDraw.Draw(l)
        for rr,cc in((r,"28a8e0"),(r*.72,"a878f0")): d.ellipse((x-rr,g-rr*.32,x+rr,g+rr*.32),outline=H(cc)+(a,),width=2)
        for j in range(8):
            t=rot+j*math.pi/4; d.line((x+math.cos(t)*r*.72,g+math.sin(t)*r*.23,x+math.cos(t+.8)*r,g+math.sin(t+.8)*r*.32),fill=H("90f0ff")+(a,),width=1)
        im.alpha_composite(l)
    def spr(x,sx,glow,dy):
        s=S.resize((max(2,int(S.width*sx)),int(S.height*(1+(1-sx)*.25))),0)
        if glow:
            a=np.array(s); m=a[...,3]>0; a[m,:3]=(a[m,:3]*(1-glow)+np.array(H("a8f4ff"))*glow).astype(np.uint8); s=Image.fromarray(a)
        l=Image.new("RGBA",im.size); l.paste(s,(int(x-s.width/2),int(g+4-s.height-dy)),s); im.alpha_composite(l)
    def beam(x,wd,a):
        l=Image.new("RGBA",im.size); d=ImageDraw.Draw(l); d.rectangle((x-wd,0,x+wd,g),fill=H("28a8e0")+(a//2,)); d.rectangle((x-wd//2,0,x+wd//2,g),fill=H("f0ffff")+(a,)); im.alpha_composite(l)
    random.seed(i)
    def sparks(x,n_,r):
        d=ImageDraw.Draw(im)
        for _ in range(n_): a,b=x+random.randint(-r,r),g-random.randint(4,140); d.line((a,b,a,b+random.randint(2,7)),fill=H(random.choice(["90f0ff","a878f0","ffffff"])))
    bob=3+3*math.sin(i*math.pi/6)
    if k<10: 
        if k>5: circ(xa,20+(k-5)*11,240,i*.3)
        spr(xa,1,0,bob)
    elif k<13: circ(xa,64,255,i*.3); beam(xa,(13-k)*5,200); spr(xa,(.7,.35,.08)[k-10],(.4,.8,1)[k-10],(k-9)*6); sparks(xa,14,30)
    elif k<16: circ(xa,60-(k-12)*14,200,i*.3); sparks(xa,10,34); circ(xb,20+(k-12)*14,255,-i*.3); sparks(xb,8,30)
    elif k<19: circ(xb,64,255,-i*.3); beam(xb,(k-14)*4,200); spr(xb,(.08,.4,.8)[k-16],(1,.8,.4)[k-16],(19-k)*6); sparks(xb,14,34)
    else:
        if k<23: circ(xb,64-(k-19)*12,220,-i*.3)
        spr(xb,1,0,bob)
    return im
