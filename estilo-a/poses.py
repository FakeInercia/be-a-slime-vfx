from m2 import *
from mov import pose
TAU=2*math.pi
def ov(im,fn):
    l=Image.new("RGBA",im.size); fn(ImageDraw.Draw(l)); im.alpha_composite(l); return im
def arc(im,cx,cy,r,a0,a1,w,cols,sy=1):
    """rastro de corte: lua crescente do angulo a0 ate a1 (graus, y pra baixo)"""
    for k,cc in enumerate(cols):
        ww=w*(1-k/len(cols)); N_=26; o=[];i_=[]
        for n in range(N_+1):
            t=n/N_; a=math.radians(a0+(a1-a0)*t); e=ww*math.sin(math.pi*min(1,t*1.15)**1.6) if t<.87 else ww*(1-t)/.13*.75
            o.append((cx+math.cos(a)*r,cy+math.sin(a)*r*sy)); i_.append((cx+math.cos(a)*(r-e),cy+math.sin(a)*(r-e)*sy))
        ov(im,lambda d:d.polygon(o+i_[::-1],fill=cc))
    return im
def lines(im,seed,col,x0,x1,y0,y1,n,L):
    random.seed(seed)
    def f(d):
        for _ in range(n):
            x,y=random.randint(x0,x1),random.randint(y0,y1); d.line((x,y,x+random.randint(L//2,L),y),fill=col,width=random.choice([1,2]))
    return ov(im,f)
def boomfx(im,cx,cy,k,cols):
    def f(d):
        for j in range(11):
            a=math.pi+(j/10)*math.pi; r0=8+k*12; r1=r0+(16-k*4)*(1.3 if j%2 else .8); d.line((cx+math.cos(a)*r0,cy+math.sin(a)*r0*.6,cx+math.cos(a)*r1,cy+math.sin(a)*r1*.75),fill=cols[j%2],width=3)
        d.ellipse((cx-16-k*22,cy-5-k*4,cx+16+k*22,cy+5+k*4),outline=cols[0],width=3)
    return ov(im,f)
def aura(im,cx,cy,r,col,q,n=8):
    def f(d):
        for j in range(n):
            a=q+j*TAU/n; x=cx+math.cos(a)*r; y=cy+math.sin(a)*r*.45; d.ellipse((x-3,y-3,x+3,y+3),fill=col); d.ellipse((x-1,y-2,x+1,y),fill=(255,255,255,255))
    return ov(im,f)
GOLDC=((255,210,74,150),(255,238,150,230),(255,255,255,255)); STC=((120,160,230,150),(210,230,255,230),(255,255,255,255)); REDC=((200,20,30,160),(255,110,50,230),(255,240,170,255)); CYC=((40,150,230,150),(140,235,255,230),(255,255,255,255))
def K(ph,fx=None,**k):
    pose(**k); im=king2(ph); pose(); return fx(im) if fx else im
def Q(ph,fx=None,**k):
    pose(**k); im=queen2(ph); pose(); return fx(im) if fx else im
def M(q,fx=None,**k):
    pose(cx=88,foot=134,**k); im=mage(q); pose(); return fx(im) if fx else im
def T(fn,ph,fx=None,**k):
    k.setdefault("cx",98); pose(**k); im=fn(ph); pose(); return fx(im) if fx else im
def run(fn,mk): return [mk(i) for i in range(4)]
W6=[TAU*i/6 for i in range(6)]
def king_f():
    return {"anda":[K(p) for p in W6],
     # martelo: ergue, segura no alto e esmaga
     "salto":[K(0,arm2=-50,stride=0),K(0,arm2=-110,stride=0,lean=4),K(0,arm2=-172,ay=-30,ax=6,stride=0,lean=6,sq=.05),K(0,lambda im:boomfx(im,150,34,0,((120,240,255,255),(255,240,150,255))),arm2=-176,ay=-34,ax=6,stride=0,lean=6,dy=-2),
       K(0,lambda im:arc(im,112,118,98,-70,-168,34,GOLDC),arm2=-250,ax=-30,ay=-14,front=True,stride=0,lean=-8,dx=6),K(0,lambda im:boomfx(im,56,194,1.2,((255,240,150,255),(120,240,255,255))),arm2=-290,ax=-46,ay=18,front=True,stride=0,lean=-8,sq=.06,dx=10)],
     # escudo batido no chao
     "golpe":[K(0,shy=-14,stride=0,lean=3),K(0,shy=-34,shx=8,stride=0,lean=6),K(0,shy=-46,shx=12,shs=1.08,stride=0,lean=8),K(0,lambda im:boomfx(im,46,196,1.2,((255,240,150,255),(255,255,255,255))),shy=4,shx=6,shs=1.12,stride=0,lean=-8,sq=.08,dx=8)],
     # atras do escudo
     "escudo":[K(0,shx=26,shy=-2,shs=1.1,stride=0,sq=.05),K(0,shx=54,shy=-2,shs=1.32,stride=0,sq=.12),K(0,lambda im:arc(arc(im,92,150,78,150,390,7,GOLDC[:2]),92,150,64,-40,60,4,GOLDC[1:]),shx=56,shy=-2,shs=1.34,stride=0,sq=.12)],
     # investida com o escudo na frente
     "investida":[K(0,stride=0,lean=10,sq=.12,shx=8)]+[K(TAU*i/3,lambda im,i=i:lines(im,i,(255,232,150,220),120,176,90,190,9,30),lean=-15,stride=1.5,shx=2,shs=1.12,flare=26,arm2=-22,dx=16) for i in range(3)]}
def queen_f():
    sp=lambda s,a0,k:Q(k,lambda im:arc(arc(im,102,150,92,a0,a0+170,13,STC,.42),102,128,78,a0+180,a0+330,10,STC,.42),sx=s,flare=30,arm=30,arm2=-30)
    return {"anda":[Q(p) for p in W6],
     "golpe":[Q(1,arm=25,arm2=-25,fan=-.25),Q(1,arm=70,arm2=-70,fan=-.4,dy=-4),Q(1,arm=95,arm2=-95,fan=-.15,fr=6,dy=-7),Q(1,lambda im:arc(im,102,130,98,-160,-20,12,STC),arm=20,arm2=-20,fan=.22,fr=16,dy=-4),Q(1,arm=-10,arm2=10,fan=.3,fr=28,sq=.05)],
     "investida":[Q(0,lean=12,sq=.12,flare=-14,arm=30,arm2=-10)]+[Q(TAU*i/3,lambda im,i=i:lines(im,i+3,(220,240,255,230),110,170,70,190,10,34),lean=-22,flare=44,arm=48,arm2=66,fan=-.5,dx=18) for i in range(3)],
     "giro":[sp(1,20,0),sp(.62,110,1),sp(-.2,200,2),sp(-.62,290,3)]}
def mage_f():
    B=[M(p,dy=-(4+3*math.sin(p))) for p in W6]; z=[]
    def cone(im,k): 
        def f(d):
            x,y=int(48-4*k),int(30-3*k)
            for j in range(8):
                a=j*math.pi/4+k*.3; d.line((x+math.cos(a)*7,y+math.sin(a)*7,x+math.cos(a)*(14+k*5),y+math.sin(a)*(14+k*5)),fill=(144,240,255,255) if j%2 else (255,255,255,255),width=2)
        return ov(im,f)
    conj=[M(0,arm=8,arm2=-8,dy=-5),M(1,lambda im:aura(im,102,190,44,(40,168,224,255),0),arm=14,arm2=-26,dy=-10,flare=6),M(2,lambda im:aura(cone(im,0),102,188,54,(144,240,255,255),.4),arm=18,arm2=-44,dy=-14,flare=-6),M(3,lambda im:aura(cone(im,1.4),102,186,62,(144,240,255,255),.8),arm=18,arm2=-50,dy=-16,flare=6),M(1,lambda im:cone(im,3),arm=-16,arm2=20,dy=-6,lean=-7)]
    raj=[M(0,lambda im:aura(im,102,120,30,(168,120,240,255),0,6),arm=-10,arm2=-30,dy=-10),M(1.5,lambda im:aura(im,102,118,56,(168,120,240,255),.5,10),arm=-22,arm2=-60,dy=-18,flare=10),M(3,lambda im:aura(aura(im,102,118,80,(168,120,240,255),1,12),102,118,56,(144,240,255,255),0,8),arm=-28,arm2=-72,dy=-24,flare=-10),M(4.5,lambda im:aura(aura(im,102,118,92,(168,120,240,255),1.3,12),102,118,68,(144,240,255,255),.4,8),arm=-28,arm2=-72,dy=-24,flare=10)]
    gir=[M(i*1.5,lambda im,i=i:aura(arc(im,102,150,84,i*90,i*90+190,9,CYC,.4),102,150,64,(144,240,255,255),i*.8,6),sx=(1,.6,-.3,-.7)[i],flare=16,arm=10,arm2=-30,dy=-10) for i in range(4)]
    def van(k):
        im=M(0,dy=-6-k*3,sx=(.7,.35,.1)[k]); a=np.array(im); m=a[...,3]>0; g=(.4,.8,1)[k]; a[m,:3]=(a[m,:3]*(1-g)+np.array(H("a8f4ff"))*g).astype(np.uint8); im=Image.fromarray(a); b=Image.new("RGBA",im.size); w=(5,9,6)[k]
        d=ImageDraw.Draw(b); d.rectangle((102-w,4,102+w,200),fill=(40,168,224,130)); d.rectangle((102-w//2,4,102+w//2,200),fill=(240,255,255,220)); b.alpha_composite(im); r=(34,50,58)[k]; d=ImageDraw.Draw(b); d.ellipse((102-r,196-r*.26,102+r,min(203,196+r*.26)),outline=H("90f0ff")+(255,),width=2); return b
    return {"anda":B,"conjurar":conj,"rajada":raj,"giro":gir,"some":[van(0),van(1),van(2)]}
def lata_f():
    f=metal; A0=0
    def puff(im,k):
        def g(d):
            for x,y,r in((124,40-k*8,8+k*3),(140,34-k*10,6+k*3),(112,30-k*9,5+k*2)): d.ellipse((x-r,y-r,x+r,y+r),fill=(150,150,160,255),outline=(28,26,30,255))
        return ov(im,g)
    return {"anda":[T(f,p) for p in W6],
     "golpe":[T(f,1.57,stride=.2,arm=40,ax=18,lean=4),T(f,1.57,stride=.2,arm=75,ax=26,ay=-6,lean=9),T(f,1.57,stride=.2,arm=88,ax=28,ay=-10,lean=11,sq=.05),T(f,1.57,lambda im:boomfx(lines(im,2,(255,255,255,230),40,90,150,176,6,22),48,190,.8,((255,210,120,255),(255,255,255,255))),stride=.2,arm=-6,ax=-22,ay=12,lean=-10,dx=20)],
     "investida":[T(f,0,stride=.3,lean=10,sq=.12)]+[T(f,TAU*i/3,lambda im,i=i:lines(puff(im,i*.6),i,(230,220,200,220),130,180,100,192,8,26),dx=16,lean=-14,stride=1.5,arm=24,ax=-6,arm2=-40) for i in range(3)],
     "tombo":[T(f,1.57,stride=.2,rot=-48,ry=100,dy=-2,dx=26),T(f,1.57,lambda im:boomfx(im,90,196,1,((230,220,200,255),(255,255,255,255))),stride=.2,rot=-82,ry=100,dy=-14,dx=52),T(f,1.9,stride=.4,rot=-78,ry=100,dy=-13,dx=52)],
     "conjurar":[T(f,1.57,lambda im:puff(im,.5),stride=.2,arm=20,arm2=-20,sq=.05),T(f,1.57,lambda im:puff(im,1.4),stride=.2,arm=110,arm2=-110,ay=-4,dy=-2),T(f,1.57,lambda im:aura(puff(im,2.4),102,60,60,(255,180,60,255),.5),stride=.2,arm=130,arm2=-130,ay=-6,dy=-5)]}
def espada_f(f,C1,rx,arms,extra):
    """formas com espada: aco e negro"""
    cx=98 if f is steel else 108; X=102
    g={"anda":[T(f,p,cx=cx) for p in W6],
     "golpe":[T(f,1.57,cx=cx,stride=.3,arm=40,lean=5),T(f,1.57,cx=cx,stride=.3,arm=62,lean=9,ax=6),T(f,1.57,cx=cx,stride=.3,arm=72,lean=11,ax=8,ay=-6),T(f,1.57,lambda im:arc(im,X-8,124,92,-60,-205,32,C1),cx=cx,stride=.6,arm=-42,lean=-9,dx=22),T(f,1.57,lambda im:arc(im,X-8,124,92,-140,-232,16,C1),cx=cx,stride=.6,arm=-62,lean=-11,dx=22)],
     "investida":[T(f,0,cx=cx,stride=.4,lean=12,sq=.12,arm=50)]+[T(f,TAU*i/3,lambda im,i=i:lines(im,i,C1[1],X+20,X+76,80,190,10,32),cx=cx,lean=-17,stride=1.4,arm=-30,arm2=-30,flare=34,dx=20) for i in range(3)],
     "conjurar":[T(f,1.57,cx=cx,stride=.2,arm=30,arm2=-20,sq=.04),T(f,1.57,lambda im:aura(im,X,190,56,C1[1],0),cx=cx,stride=.2,arm=26,arm2=-90,dy=-2,flare=10),T(f,1.57,lambda im:aura(aura(im,X,188,70,C1[1],.4),X,120,80,C1[0][:3]+(255,),0,6),cx=cx,stride=.2,arm=30,arm2=-125,dy=-5,flare=-10)]}
    if extra: g["giro"]=[T(f,i,lambda im,i=i:arc(arc(im,X,146,92,i*90,i*90+200,15,C1,.42),X,130,70,i*90+180,i*90+330,9,C1,.42),cx=cx,sx=(1,.6,-.3,-.7)[i],stride=.3,arm=-28,flare=16) for i in range(4)]
    return g
if __name__=="__main__":
    S=[("rei",king_f()),("rainha",queen_f()),("mago",mage_f()),("lata",lata_f()),("aco",espada_f(steel,STC,0,0,True)),("negro",espada_f(black,REDC,0,0,False))]
    for n,g in S:
        rows=[(k,v) for k,v in g.items() if k!="anda"]; W=Image.new("RGBA",(6*224,len(rows)*206),H("5a6472")+(255,)); d=ImageDraw.Draw(W)
        for j,(k,v) in enumerate(rows):
            for i,s in enumerate(v): W.alpha_composite(s,(i*224,j*206))
            d.text((4,j*206+2),k,fill="white")
        W.convert("RGB").save(f"p_{n}.png")
