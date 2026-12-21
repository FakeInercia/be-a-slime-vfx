from bosses import *
from mov import *
KS=["1c1e32","3c405e","6a7294","a2aec8","e4ecfa"]; FU=["2c2838","5c566c","948ea4","ccc8d4","f8f6f8"]; RP=["140c34","281a5c","442e94","6c50cc","a48cf4"]
DT=["051a20","0c343c","165c60","2c9490","7ce0d0"]; EM=["7a1c08","d04c10","ff9c30","ffe8a0"]
def feather(c,x,y,L,w,ramp,lean=0,rib=None,bias=0,out="0d0b18"):
    c.poly([(x-w,y),(x+w,y),(x+w+lean*.5,y+L*.6),(x+lean,y+L),(x-w+lean*.5,y+L*.6)],ramp,bias=bias,out=out); c.line([(x,y+2),(x+lean*.8,y+L*.8)],rib or ramp[-1])
def sab(c,x,y,ang,L,bend,w=5):
    a=math.radians(ang); u=(math.cos(a),-math.sin(a)); n=(-u[1],u[0]); A_=[];B_=[]
    for i in range(17):
        t=i/16; cx=x+u[0]*L*t+n[0]*bend*t*t; cy=y+u[1]*L*t+n[1]*bend*t*t; q=(1-t)**.55
        A_.append((cx+n[0]*w*q,cy+n[1]*w*q)); B_.append((cx-n[0]*w*.35*q,cy-n[1]*w*.35*q))
    c.poly(A_+B_[::-1],G["blade"]); c.line(A_[1:-1],"ffffff"); c.line([((p[0]+q[0])/2,(p[1]+q[1])/2) for p,q in zip(A_[1:13],B_[1:13])],"6a7894")
    P=lambda t,s:(x+u[0]*t+n[0]*s,y+u[1]*t+n[1]*s)
    c.poly([P(-2,-7),P(4,-9),P(2,0),P(4,9),P(-2,7)],GD); c.poly([P(-14,-2),P(-2,-2),P(-2,2),P(-14,2)],G["lea"]); q=P(-15,0); c.ell(q[0],q[1],2,2,EM)
def queen2(ph=None):
    c=C(204,204,72,4); X=98; q=ph or 0; an=0 if ph is None else 1; fl=lambda x,y:(x,y-an*(3+2.5*math.sin(q))); c.f=Gp(fl)
    # leque de espadas nas costas
    for a in (12,168,30,150,48,132,66,114,90):
        L=86 if a==90 else 80; a_=a; a=90+(a-90)*(1+an*.05*math.sin(q)+P['fan']); sw(c,X+math.cos(math.radians(a))*(20+P['fr']),58-math.sin(math.radians(a))*(20+P['fr']),a,L-20,5,G["blade"] if (a_//18)%2 else ["26304c","4c5c80","8496b4","c4d4e8","ffffff"],None,GD,EM,hl=8)
    # plumas de fogo saindo do elmo
    for sd in(-1,1): 
        L=lambda p:[(X+sd*x,y) for x,y in p]
        c.poly(L([(8,14),(22,12),(34,24),(38,42),(46,54),(36,52),(38,66),(28,54),(24,40),(14,32)]),HA,bias=-.3*sd); c.line(L([(16,18),(28,32),(33,50)]),HA[4]); c.line(L([(14,24),(23,38),(29,52)]),HA[0])
    # vestido de laminas: camadas de baixo pra cima
    c.poly([(X-20,70),(X+20,70),(X+40,100),(X+46,120),(X-46,120),(X-40,100)],DT,bias=-1)
    rows=[(98,44,28,9,6.4),(86,36,28,8,5.8),(75,27,26,7,5.2)]
    for j,(y,hw,L,n,w) in enumerate(rows):
        idx=sorted(range(n),key=lambda i:-abs(i-(n-1)/2))
        for i in idx:
            t=(i/(n-1)-.5)*2; steel=(i+j)%2==0; wv=an*math.sin(q*1-i*.9+j*1.1)+P['flare']*.13; feather(c,X+t*hw+wv*1.5,y-abs(t)*3,L+(1-abs(t))*3+an*3*math.sin(q-i*.9+j*1.1+1),w,G["blade"] if steel else DT,lean=t*9+wv*7,rib="6a7894" if steel else DT[4],bias=-.8*t-.2)
        c.line([(X-hw,y-2),(X,y+2),(X+hw,y-2)],GD[1],3); c.line([(X-hw,y-3),(X,y+1),(X+hw,y-3)],GD[3])
    # corpete
    c.poly([(X-17,42),(X+17,42),(X+15,56),(X+11,64),(X+19,78),(X,86),(X-19,78),(X-11,64),(X-15,56)],DT)
    for y in(54,61,68): c.line([(X-12,y),(X,y+5),(X+12,y)],DT[0]); c.line([(X-12,y+1),(X,y+6),(X+12,y+1)],DT[4])
    c.poly([(X,46),(X+7,58),(X,80),(X-7,58)],GD); c.poly([(X,52),(X+4,59),(X,68),(X-4,59)],EM)
    c.poly([(X-20,74),(X,82),(X+20,74),(X+18,82),(X,92),(X-18,82)],GD); c.ell(X,85,3,3,EM)
    for sd in(-1,1):
        L=lambda p:[(X+sd*x,y) for x,y in p]
        # sabre + manga + manopla
        c.f=arm(X+sd*22,52,Gp(fl),'arm' if sd<0 else 'arm2')
        sab(c,X+sd*50,90,(200+an*7*math.sin(q+1) if sd<0 else -20-an*7*math.sin(q+1)),44,(-16 if sd<0 else 16),6)
        c.poly(L([(14,46),(28,46),(42,60),(52,82),(47,84),(50,104),(40,92),(36,104),(32,86),(24,92),(22,70)]),DT,bias=.3-.5*sd); c.line(L([(28,54),(40,68),(46,84)]),DT[4]); c.line(L([(24,60),(32,76),(36,96)]),DT[0],2); c.line(L([(26,58),(34,74),(38,92)]),DT[3])
        c.poly(L([(38,78),(49,76),(55,86),(50,95),(41,92)]),GD,bias=.4-.4*sd); 
        for k in range(3): c.line(L([(44+k*3,83+k),(47+k*3,92-k)]),GD[0])
        c.f=Gp(fl)
        # ombreiras de laminas em 3 camadas
        for k,(dx,dy,LL) in enumerate(((36,50,30),(30,44,30),(23,40,26))):
            c.poly(L([(dx-12,dy+4),(dx-8,dy-6),(dx+2,dy-6),(dx+LL-4,dy-12+k*-5),(dx+10,dy+6),(dx,dy+12)]),G["blade"] if k==1 else DT,bias=.4-.5*sd); c.line(L([(dx-8,dy+2),(dx+4,dy),(dx+LL-10,dy-8-k*5)]),GD[3])
    # gola alta e elmo
    c.poly([(X-18,46),(X-15,28),(X-5,42),(X+5,42),(X+15,28),(X+18,46),(X,54)],GD); c.poly([(X-12,44),(X,38),(X+12,44),(X,50)],["05060c","0c1c24"],outline=False)
    c.poly([(X-13,16),(X-9,6),(X,2),(X+9,6),(X+13,16),(X+11,30),(X,44),(X-11,30)],DT,bias=.4); c.line([(X,2),(X,20)],GD[3]); 
    c.poly([(X-12,17),(X-1,23),(X-1,27),(X-10,24)],["05060c"],outline=False); c.poly([(X+12,17),(X+1,23),(X+1,27),(X+10,24)],["05060c"],outline=False)
    c.line([(X-10,19),(X-3,23)],"ff9c30",2); c.line([(X+10,19),(X+3,23)],"ff9c30",2); c.px("fff4c0",(X-6,21),(X-7,20),(X+6,21),(X+7,20))
    c.line([(X,28),(X,42)],DT[0]); 
    for k in(-6,-3,3,6): c.line([(X+k,30),(X+k*.8,36)],"05060c")
    c.line([(X-11,30),(X,43),(X+11,30)],GD[2])
    for dx,h in((-13,14),(13,14),(-8,22),(8,22),(0,32)): c.poly([(X+dx*.8-3,10-(13-abs(dx))*.4),(X+dx*1.35,10-h),(X+dx*.8+3,10-(13-abs(dx))*.4)],GD); 
    c.poly([(X-14,14),(X,6),(X+14,14),(X+11,18),(X,12),(X-11,18)],GD); c.poly([(X,4),(X+3,9),(X,14),(X-3,9)],EM)
    return c.img()
def fur(c,pts,ramp,n=2):
    c.poly(pts,ramp,bias=.2)
def king2(ph=None):
    c=C(204,204,72,4); up=body(ph,3,2); c.f=cape(ph,46,120,7)
    # capa
    c.poly([(54,40),(140,38),(158,70),(170,112),(160,122),(148,114),(136,124),(120,116),(64,122),(44,112)],RP,bias=-.9)
    for a,b in(((134,54),(150,114)),((144,58),(163,112)),((124,60),(134,118))): c.line([a,b],RP[0],2); c.line([(a[0]+2,a[1]),(b[0]+2,b[1])],RP[2])
    # pernas
    for x,b in((104,-.8),(70,-.2)):
        c.f=leg(ph,x<90,86,124,11,9)
        c.poly([(x,86),(x+24,86),(x+26,104),(x+30,124),(x-6,124),(x-2,104)],KS,bias=b); c.poly([(x-2,95),(x+12,87),(x+26,95),(x+22,106),(x+12,112),(x+2,106)],GD,bias=b); c.poly([(x+7,97),(x+12,93),(x+17,97),(x+12,104)],KS,bias=b)
        c.line([(x-4,116),(x+28,116)],KS[0]); c.line([(x-4,117),(x+28,117)],GD[2]); c.line([(x-1,111),(x+26,111)],KS[3])
    c.f=up
    c.poly([(62,46),(132,42),(138,62),(130,84),(118,94),(78,95),(66,84),(58,64)],KS)
    for y in(66,74,82): c.line([(66,y+3),(98,y+9),(132,y)],KS[0],2); c.line([(66,y+5),(98,y+11),(132,y+2)],KS[3]); 
    c.poly([(74,48),(98,58),(122,46),(120,62),(98,78),(76,64)],GD,bias=-.2); c.poly([(80,52),(98,62),(116,51),(114,60),(98,72),(81,62)],KS,bias=.3); c.poly([(98,56),(105,65),(98,75),(91,65)],["5a3408","f0a820","fff0a0","ffffff"])
    c.poly([(68,86),(132,83),(130,92),(70,95)],G["lea"]); c.poly([(88,82),(108,81),(110,97),(98,103),(87,98)],GD); c.poly([(98,85),(103,91),(98,98),(93,91)],RP[1:])
    c.poly([(74,95),(90,97),(98,103),(108,97),(124,93),(120,114),(113,106),(107,121),(98,110),(90,122),(84,108),(77,115)],RP); c.line([(98,105),(98,109)],GD[3]); c.line([(77,113),(84,106),(90,119),(98,108),(107,118),(113,104),(119,112)],GD[2]); 
    def ham_():
        c.f=arm(138,54,staff(ph),'arm2')
        c.line([(156,34),(156,100)],"0d0b18",8); c.line([(156,34),(156,100)],G["wood"][2],6); c.line([(154,34),(154,100)],G["wood"][3],1)
        for y in range(40,92,8): c.line([(153,y),(159,y+3)],GD[2],1)
        c.poly([(150,28),(162,28),(160,36),(152,36)],GD); c.poly([(156,16),(162,24),(156,31),(150,24)],["5a3408","f0a820","fff0a0","ffffff"])
        c.poly([(134,94),(178,94),(182,100),(182,120),(178,126),(134,126),(130,120),(130,100)],KS); 
        for x in(130,170): c.poly([(x,92),(x+12,92),(x+12,128),(x,128)],GD); c.line([(x+3,94),(x+3,126)],GD[4]); [c.ell(x+7,y,1,1,GD[2:]) for y in(98,110,122)]
        c.poly([(156,99),(165,110),(156,121),(147,110)],GD); c.poly([(156,103),(162,110),(156,117),(150,110)],["5a3408","f0a820","fff0a0","ffffff"])
        for l in([(184,96),(190,90),(187,99),(194,95)],[(126,96),(120,91),(123,100)],[(168,88),(172,80),(175,86),(180,78)]): c.line(l,"0d0b18",3); c.line(l,"ffe060",1)
        # braco direito apoiado no cabo
        limb(c,(136,54),(152,68),11,8,KS,bias=-.4); limb(c,(152,70),(157,52),8,7,GD); c.line([(147,64),(163,66)],GD[0]); c.poly([(148,38),(163,38),(166,46),(163,54),(149,54),(146,46)],KS,bias=.5); 
        for y in(42,46,50): c.line([(149,y),(163,y)],KS[0])
    if not P['front']: ham_()
    c.f=up
    for x,sd,b in((138,1,-.4),(58,-1,.4)):
        for k in(2,1,0): c.poly([(x-16+k*2,50+k*6),(x-13+k*2,36+k*7),(x,29+k*8),(x+13-k*2,36+k*7),(x+16-k*2,50+k*6),(x,58+k*6)],KS if k!=1 else GD,bias=b)
        c.line([(x-15,50),(x,57),(x+15,50)],GD[3]); c.ell(x,43,4,4,GD); c.ell(x,43,1,1,["f0a820","fff0a0"]); c.poly([(x+sd*4,34),(x+sd*14,24),(x+sd*16,10),(x+sd*24,26),(x+sd*14,42)],["4a3a34","8c7864","ccb898","f8f0dc"])
    # gola de pelo
    c.poly([(62,42),(68,34),(66,28),(76,28),(80,20),(118,18),(122,26),(132,25),(130,33),(136,39),(127,42),(129,50),(118,47),(113,56),(106,49),(98,58),(91,50),(84,57),(80,48),(70,51),(71,44)],FU,bias=.2)
    for a,b in(((74,34),(80,44)),((84,40),(88,49)),((96,44),(98,53)),((108,41),(110,49)),((120,32),(119,42))): c.line([a,b],FU[0]); c.line([(a[0]+2,a[1]),(b[0]+2,b[1]-2)],FU[4])
    # elmo fechado com coroa
    c.poly([(80,14),(84,2),(98,-4),(112,2),(116,14),(114,32),(106,44),(98,48),(90,44),(82,32)],KS,bias=.3)
    c.poly([(82,14),(96,18),(96,23),(84,21)],["05060c"],outline=False); c.poly([(114,14),(100,18),(100,23),(112,21)],["05060c"],outline=False)
    c.line([(86,17),(93,20)],"ffb820",2); c.line([(110,17),(103,20)],"ffb820",2); c.px("fff8d0",(89,18),(90,19),(107,18),(106,19))
    c.poly([(95,4),(101,4),(101,30),(98,40),(95,30)],GD); 
    for k in(0,1,2): c.line([(86+k,28+k*5),(93,30+k*5)],"05060c"); c.line([(110-k,28+k*5),(103,30+k*5)],"05060c")
    c.line([(82,32),(90,44),(98,48),(106,44),(114,32)],GD[2])
    for sd in(-1,1): # trancas brancas
        for k in range(4): c.ell(98+sd*(15-k),38+k*7,3,4,FU[1:])
        c.poly([(98+sd*11-3,62),(98+sd*11+3,62),(98+sd*10,70)],GD)
    c.poly([(77,16),(74,-4),(83,2),(86,-12),(92,-3),(98,-24),(104,-3),(110,-12),(113,2),(122,-4),(119,16),(98,9)],GD); c.line([(78,14),(98,7),(118,14)],GD[4]); c.line([(80,10),(98,3),(116,10)],GD[0])
    for x,y,r in((98,-4,["5a0c18","e03848","ffc0b0"]),(85,2,RP[1:]),(111,2,RP[1:])): c.poly([(x,y-4),(x+3,y),(x,y+4),(x-3,y)],r)
    if P['front']: ham_()
    c.f=Gp(lambda x,y:(34+(x-34)*P['shs']+P['shx']+(0 if ph is None else 2*math.cos(ph)*P['stride']),78+(y-78)*P['shs']+P['shy']-(0 if ph is None else (3+3*math.sin(ph))*P['stride'])))
    o=[(6,46),(18,38),(34,28),(50,38),(62,46),(63,92),(52,112),(34,128),(16,112),(5,92)]; c.poly(o,GD)
    for p in([(34,30),(28,22),(34,10),(40,22)],[(6,60),(-1,56),(6,50)],[(62,60),(69,56),(62,50)],[(6,86),(-1,82),(6,76)],[(62,86),(69,82),(62,76)]): c.poly(p,GD)
    c.poly([(11,50),(34,36),(57,50),(57,90),(47,108),(34,119),(21,108),(11,90)],KS,bias=-.2); c.poly([(15,53),(34,41),(53,53),(53,88),(44,104),(34,113),(24,104),(15,88)],RP)
    for k in range(12):
        a=k*math.pi/6; q=lambda r,o_=0:(34+math.cos(a+o_)*r,74+math.sin(a+o_)*r*1.1); c.poly([q(9,-.2),q(18 if k%2 else 25),q(9,.2)],GD,bias=.2)
    c.ell(34,74,11,12,GD); c.ell(34,74,7,8,["5a3408","f0a820","fff0a0","ffffff"]); c.poly([(34,66),(37,74),(34,82),(31,74)],["140c34"],outline=False); c.px("ffffff",(30,69),(31,69),(30,70))
    c.line([(20,56),(27,62)],RP[4]); c.line([(16,60),(16,84)],RP[4]); c.line([(44,94),(50,86),(47,97)],RP[0]); c.line([(20,96),(28,104)],RP[0])
    for x,y in((8,52),(60,52),(8,68),(60,68),(8,90),(60,90),(18,111),(50,111),(34,33),(34,123)): c.ell(x,y,1,1,GD[2:])
    return c.img()
if __name__=="__main__":
    from PIL import ImageFont
    FT="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; f=ImageFont.truetype(FT,32); Z=4; cw,ch=212*Z,184*Z+60
    W=Image.new("RGB",(cw*2,ch*2),H("1a1c28")); d=ImageDraw.Draw(W)
    for i,(s,t,col) in enumerate(((queen2(),"RAINHA DAS LÂMINAS (nova)","4e4450"),(king2(),"REI PALADINO (novo)","545c70"),(mage(),"ARQUIMAGO DO VAZIO","4a4468"),(metal(),"CAVALEIRO DE METAL","5c5650"))):
        x0,y0=(i%2)*cw,(i//2)*ch; d.rectangle((x0+8,y0+56,x0+cw-8,y0+ch-8),fill=H(col)); d.text((x0+20,y0+10),t,font=f,fill="white")
        s=s.resize((s.width*Z,s.height*Z),0); x=int(x0+cw/2-s.width/2); g=y0+ch-40; d.ellipse((x+s.width*.14,g-44,x+s.width*.86,g+4),fill=H("20222e")); W.paste(s,(x,g+10-s.height),s)
    W.save("bosses_estilo_A_v2.png")
