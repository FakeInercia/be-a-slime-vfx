import re,inspect
import boss as B
from poses import *
import poses
from mov import *
src=open('boss.py').read()
def cut(name,nxt): a=src.index(f"def {name}():"); b=src.index(nxt,a); return src[a:b]
def rr(s,a,b):
    assert a in s,a[:70]; return s.replace(a,b,1)
# ---------- FASE 1
s=cut("f1","def wg("); s=rr(s,"def f1():\n    c=C(156,156,26)\n","def h1(ph=0):\n    c=C(204,204,74,24); up=body(ph,3,2); c.f=cape(ph,38,122,7)\n")
s=rr(s,"    c.poly([(76,76),(94,74)","    c.f=leg(ph,1,76,122,12,10)\n    c.poly([(76,76),(94,74)"); s=rr(s,"    c.poly([(56,76),(77,78)","    c.f=leg(ph,0,76,122,12,10)\n    c.poly([(56,76),(77,78)")
s=rr(s,"    c.poly([(54,40),(84,34)","    c.f=up\n    c.poly([(54,40),(84,34)"); s=rr(s,"    c.poly([(94,46),(106,52)","    c.f=arm(98,50,up,'arm2')\n    c.poly([(94,46),(106,52)")
s=rr(s,"    c.poly([(82,38),(92,30)","    c.f=up\n    c.poly([(82,38),(92,30)"); s=rr(s,"    c.poly([(40,48),(54,50),(52,64)","    c.f=arm(48,52,up)\n    c.poly([(40,48),(54,50),(52,64)"); s=rr(s,"    c.poly([(36,54),(38,42)","    c.f=up\n    c.poly([(36,54),(38,42)")
F1=s
# ---------- FASE 2
s=cut("f2","def teeth("); s=re.sub(r"c=C\(196,\d+,\d+\); X=98","c=C(204,204,54,4); X=98; fl=Gp(lambda x,y:(x,y-3*math.sin(ph))); c.f=fl",s); s=s.replace("def f2():","def h2(ph=0):")
for a,n in((-28,"wg(c,X+sd*10,64,-28"),(16,"wg(c,X+sd*12,56,16"),(60,"wg(c,X+sd*10,46,60")): s=rr(s,n,n+"+5*math.sin(ph+%d)+P['fan']"%(a//30))
s=rr(s,"    for sd in(-1,1): # bracos abertos","    c.f=fl\n    for sd in(-1,1): # bracos abertos"); s=rr(s,"        c.poly(L([(18,50),(28,52)","        c.f=arm(X+sd*20,52,fl,'arm' if sd<0 else 'arm2')\n        c.poly(L([(18,50),(28,52)"); s=rr(s,"        c.poly(L([(12,54),(12,42)","        c.f=fl\n        c.poly(L([(12,54),(12,42)")
i=s.index("    for i,(x,y,a) in enumerate("); s=s[:i]+"""    if P['shs']>0:
        for i,(x,y,a) in enumerate(((16,84,90),(33,102,90),(163,102,90),(180,84,90))): sw(c,x+P['shx']*(1 if x<98 else -1),y+20+P['shy']+4*math.sin(ph+i*1.6),a+(-8 if x<98 else 8)*(1-P['front'])+(180 if P['front'] else 0),46,4,LT,"f08020",GD,["2a90e8","7ae8ff","ffffff"],hl=9,out="9a5a14")
    return c.img()
"""
F2=s
# ---------- FASE 3
s=cut("f3","if __name__"); s=s.replace("def f3():\n    c=C(196,140,8)","def h3(ph=0):\n    c=C(256,204,72,30); up=body(ph,3,3); c.f=arm(128,62,up,'arm2')")
s=rr(s,"    c.poly([(90,46),(120,44)","    c.f=cape(ph,44,116,8)\n    c.poly([(90,46),(120,44)"); s=rr(s,"    c.poly([(112,82),(130,80)","    c.f=leg(ph,1,82,124,12,10)\n    c.poly([(112,82),(130,80)"); s=rr(s,"    c.poly([(82,86),(102,86)","    c.f=leg(ph,0,86,124,12,10)\n    c.poly([(82,86),(102,86)")
s=rr(s,"    c.poly([(66,44),(84,28)","    c.f=up\n    c.poly([(66,44),(84,28)"); s=rr(s,"    c.poly([(124,58),(138,58)","    c.f=arm(128,62,up,'arm2')\n    c.poly([(124,58),(138,58)")
s=rr(s,"    c.poly([(68,38),(56,36)","    c.f=arm(66,44,Gp(lambda x,y:(x+5*math.cos(ph)*P['stride']*max(0,(y-60)/60),y-6*max(0,math.sin(ph))*P['stride']*max(0,(y-60)/60))))\n    c.poly([(68,38),(56,36)")
s=rr(s,"    c.poly([(80,34),(94,22)","    hd=lambda x,y:up(x+P['shx'],y+P['shy']); c.f=hd\n    c.poly([(80,34),(94,22)")
F3=s
exec(F1); wg=B.wg; exec(F2); exec(F3)
def H1(ph,fx=None,**k):
    k.setdefault("cx",75); pose(foot=122,**k); im=h1(ph); pose(); return fx(im) if fx else im
def H2(ph,fx=None,**k):
    pose(cx=98,foot=120,**k); im=h2(ph); pose(); return fx(im) if fx else im
def H3(ph,fx=None,**k):
    k.setdefault("cx",98); pose(foot=124,**k); im=h3(ph); pose()
    if fx: im.alpha_composite(fx(Image.new("RGBA",(204,204))),(24,0))
    return im
BLU3=((40,110,230,170),(110,210,255,240),(255,255,255,255)); LUZ=((240,150,40,170),(255,226,120,240),(255,255,255,255)); POD=((90,20,130,190),(255,56,200,240),(255,224,250,255))
def glow(im,x,y,r,cols):
    def f(d):
        for k in range(8):
            a=k*math.pi/4; L=r*(1.6 if k%2==0 else 1); d.line((x-math.cos(a)*L,y-math.sin(a)*L,x+math.cos(a)*L,y+math.sin(a)*L),fill=cols[1],width=3)
        d.ellipse((x-r*.6,y-r*.6,x+r*.6,y+r*.6),fill=cols[1]); d.ellipse((x-r*.35,y-r*.35,x+r*.35,y+r*.35),fill=(255,255,255,255))
    return ov(im,f)
def beam(im,x,w,y1,cols): return ov(im,lambda d:(d.rectangle((x-w,0,x+w,y1),fill=cols[0]),d.rectangle((x-w//2,0,x+w//2,y1),fill=cols[2])))
def hero1():
    z=dict(stride=.15)
    return {"anda":[H1(p) for p in W6],
     "golpe":[H1(1.57,arm=42,lean=6,**z),H1(1.57,arm=62,lean=9,**z),H1(1.57,lambda im:arc(im,96,126,96,-60,-205,34,BLU3),arm=-48,lean=-10,dx=16,**z),H1(1.57,lambda im:arc(im,96,126,92,-150,-235,16,BLU3),arm=-80,lean=-12,dx=16,**z),H1(1.57,lambda im:arc(im,96,130,96,-230,-80,30,BLU3),arm=22,lean=-4,dx=10,**z)],
     "investida":[H1(0,arm=40,lean=12,sq=.12,stride=.3)]+[H1(TAU*i/3,lambda im,i=i:lines(im,i,(150,225,255,230),116,170,80,190,10,32),lean=-18,stride=1.5,arm=-34,arm2=-34,flare=36,dx=22) for i in range(3)],
     "racha":[H1(1.57,arm=20,lean=4,**z),H1(1.57,lambda im:glow(im,66,40,14,BLU3),arm=34,arm2=-20,lean=8,**z),H1(1.57,lambda im:glow(im,72,34,24,BLU3),arm=40,arm2=-34,lean=10,sq=.03,**z),H1(1.57,lambda im:arc(im,100,122,100,-52,-196,46,BLU3),arm=-62,lean=-16,dx=20,**z),H1(1.57,lambda im:boomfx(im,40,196,1.5,((120,220,255,255),(255,255,255,255))),arm=-96,ay=8,lean=-16,sq=.08,dx=26,**z)],
     "salto":[H1(1.57,arm=20,sq=.2,arm2=-20,**z),H1(1.57,lambda im:lines(im,4,(150,225,255,0),1,2,1,2,1,2),arm=30,dy=-26,sq=-.08,arm2=-60,flare=-14,**z),H1(1.57,lambda im:boomfx(boomfx(im,60,196,2,((120,220,255,255),(255,255,255,255))),140,196,2,((120,220,255,255),(255,255,255,255))),arm=-70,sq=.22,arm2=-60,flare=30,dx=14,**z),H1(1.57,arm=-30,sq=.1,dx=8,**z)]}
def hero2():
    return {"anda":[H2(p) for p in W6],
     "laminas":[H2(0,arm=20,arm2=-20,shy=-20),H2(1,arm=50,arm2=-50,shy=-54,shx=4),H2(2,lambda im:arc(im,102,100,96,-170,-10,10,LUZ),arm=-30,arm2=30,shy=-70,shx=10,front=1,lean=-4),H2(3,arm=-40,arm2=40,shs=0,lean=-6)],
     "penas":[H2(0,fan=-16,arm=10,arm2=-10),H2(1,fan=-24,arm=20,arm2=-20,dy=-4),H2(2,lambda im:arc(im,102,118,98,-190,10,12,BLU3),fan=10,arm=-16,arm2=16,dy=-6),H2(3,fan=16,arm=-24,arm2=24)],
     "chuva":[H2(0,arm=40,arm2=-40,shy=-30,dy=-4),H2(1,lambda im:glow(im,102,60,20,LUZ),arm=66,arm2=-66,shy=-64,dy=-8),H2(2,lambda im:glow(im,102,60,26,LUZ),arm=74,arm2=-74,shs=0,dy=-10,fan=8),H2(3,lambda im:glow(im,102,60,20,LUZ),arm=74,arm2=-74,shs=0,dy=-10,fan=14)],
     "julgamento":[H2(0,arm=-20,arm2=20,shx=14),H2(1,lambda im:glow(im,102,110,16,LUZ),arm=-34,arm2=34,shx=22),H2(2,lambda im:glow(im,102,110,28,LUZ),arm=30,arm2=-30,fan=10,shx=-6),H2(3.5,lambda im:glow(im,102,110,34,LUZ),arm=34,arm2=-34,fan=14,shx=-8)]}
def hero3():
    z=dict(stride=.2)
    def blocks(im,k):
        def f(d):
            random.seed(k)
            for _ in range(26): x,y=random.randint(20,184),random.randint(30,190); s=random.choice([5,8,11]); d.rectangle((x,y,x+s,y+s),fill=random.choice([(255,56,200,255),(120,255,180,255),(20,10,30,255),(255,255,255,255)]))
        return ov(im,f)
    sp=lambda s,a0,k:H3(k,lambda im:arc(arc(im,102,150,96,a0,a0+190,16,POD,.42),102,130,76,a0+180,a0+330,10,POD,.42),sx=s,flare=26,arm2=-40,**z)
    return {"anda":[H3(TAU*i/4) for i in range(4)],
     "garra":[H3(1.57,arm=48,ay=-10,lean=6,**z),H3(1.57,arm=84,ay=-22,lean=10,**z),H3(1.57,lambda im:arc(im,96,120,94,-70,-215,30,POD),arm=6,lean=-10,dx=14,**z),H3(1.57,lambda im:boomfx(im,38,196,1.4,((255,56,200,255),(255,255,255,255))),arm=-8,lean=-12,sq=.08,dx=14,**z)],
     "investida":[H3(0,shx=14,shy=-8,sq=.1,lean=6,**z)]+[H3(TAU*i/2+.6,lambda im,i=i:lines(im,i,(255,120,220,230),120,176,80,190,9,30),shx=-10,shy=6,lean=-14,stride=1.4,flare=34,dx=16,arm=-14) for i in range(2)],
     "abismo":[H3(1.57,arm=60,ay=-14,lean=6,**z),H3(1.57,lambda im:boomfx(im,40,196,1,((255,56,200,255),(255,255,255,255))),arm=-4,ay=16,lean=-8,sq=.1,dx=12,**z),H3(1.57,lambda im:aura(im,102,186,66,(255,56,200,255),.3),arm=-4,ay=24,lean=-9,sq=.12,dx=12,arm2=-20,**z)],
     "giro":[sp(1,20,0),sp(.62,110,1),sp(-.62,200,2),sp(-1,290,3)],
     "save":[H3(1.57,lambda im:blocks(im,1),sq=.24,shy=12,**z),H3(1.57,lambda im:blocks(im,2),sq=.24,shy=12,**z)]}
def fx():
    """espada gigante caindo (2) e garra do abismo (4)"""
    o=[]
    for k in range(2):
        c=C(204,204); sw(c,102,40 if k==0 else 62,-90,120,13,LT,"f08020",GD,["2a90e8","7ae8ff","ffffff"],hl=30,out="9a5a14"); im=c.img(); o.append(im if k==0 else boomfx(boomfx(im,102,186,2,((255,226,120,255),(255,255,255,255))),102,186,.6,((255,255,255,255),(255,226,120,255))))
    for h in(50,120,150,90):
        c=C(204,204); t=194-h
        c.poly([(70,200),(78,t+50),(74,t+20),(96,t),(118,t+10),(132,t+40),(130,t+70),(140,200)],GOO3_)
        if h>60:
            for a,b,d in(((78,t+30),(92,t+14),(58,t-26)),((94,t+10),(108,t+8),(94,t-42)),((112,t+12),(124,t+22),(132,t-34)),((126,t+34),(134,t+48),(160,t+2))): c.poly([a,b,d],["6a4a4a","b89880","ecd8b8","fffaec"])
        B.eye(c,104,t+44,7); 
        if h>100: B.eye(c,92,t+78,4); B.eye(c,116,t+92,5); c.line([(84,t+60),(82,t+100)],"8c3cc0",3)
        c.poly([(44,200),(60,186),(84,194),(104,182),(126,194),(148,186),(164,200)],GOO3_); im=c.img(); o.append(boomfx(im,102,194,1.8,((255,56,200,255),(255,255,255,255))) if h==120 else im)
    return o
GOO3_=B.GOO3

def extra(k):
    """fenda no chao (0,1), raio do julgamento (2,3) 816x100"""
    im=Image.new("RGBA",(816,100)); d=ImageDraw.Draw(im); random.seed(7+(k if k>1 else 0))
    if k<2:
        up=[];lo=[]
        for x in range(0,817,24):
            t=x/816; w=(26*math.sin(math.pi*min(1,t*3+.12)/2))*(1-t*.75)+random.randint(-5,5); m=50+random.randint(-7,7); up.append((x,m-w)); lo.append((x,m+w))
        P_=lambda f:[(x,50+(y-50)*f) for x,y in up+lo[::-1]]
        d.polygon(P_(1.5),fill=(16,10,30,255)); d.polygon(P_(1.1),fill=(30,70,170,255) if k==0 else (90,20,130,255)); d.polygon(P_(.75),fill=(110,210,255,255) if k==0 else (255,56,200,255)); d.polygon(P_(.35),fill=(255,255,255,255))
        for _ in range(22):
            x=random.randint(20,780); s_=random.choice((-1,1)); y=50+s_*22; pts=[(x,50)]
            for j in range(3): x+=random.randint(8,22); y+=s_*random.randint(4,11); pts.append((x,max(2,min(97,y))))
            d.line(pts,fill=(16,10,30,255),width=5); d.line(pts,fill=(110,210,255,255) if k==0 else (255,56,200,255),width=2)
    else:
        for w,c in((44,(240,150,40,110)),(34,(255,190,70,200)),(24,(255,232,140,255)),(13,(255,255,255,255))):
            pts=[(x,50-w+random.randint(-3,3)) for x in range(0,817,17)]; d.polygon(pts+[(x,100-y) for x,y in pts[::-1]],fill=c)
        for _ in range(16): x=random.randint(0,780); y=random.choice((8,14,86,92)); d.rectangle((x,y,x+random.randint(8,26),y+2),fill=(255,226,120,255))
    return im
def proj():
    """projeteis apontando pra CIMA: espada, pena, lamina podre"""
    o=[]
    c=C(64,128); sw(c,32,100,90,84,12,LT,"f08020",GD,["2a90e8","7ae8ff","ffffff"],hl=16,out="9a5a14"); o.append(c.img())
    c=C(64,128); c.poly([(32,14),(42,40),(43,70),(36,100),(32,112),(28,100),(21,70),(22,40)],["1c58b0","4c9cf0","a8dcff","ffffff"]); c.line([(32,30),(32,122)],"1c58b0",2)
    for y in(50,66,82): c.line([(32,y+8),(41,y)],"4c9cf0",1); c.line([(32,y+8),(23,y)],"4c9cf0",1)
    o.append(c.img())
    im=Image.new("RGBA",(128,128)); o.append(arc(im,64,84,58,-200,20,30,POD,.75)); return o
if __name__=="__main__":
    S=[hero1(),hero2(),hero3()]
    for n,g in enumerate(S):
        rows=list(g.items()); W=Image.new("RGBA",(6*258,len(rows)*206),H("5a6472")+(255,)); d=ImageDraw.Draw(W)
        for j,(k,v) in enumerate(rows):
            for i,s_ in enumerate(v): W.alpha_composite(s_,(i*258,j*206))
            d.text((4,j*206+2),k,fill="white")
        W.convert("RGB").save(f"h{n+1}.png"); print(n+1,sum(len(v) for v in g.values()))
    W=Image.new("RGBA",(6*206,206),H("5a6472")+(255,)); [W.alpha_composite(s_,(i*206,0)) for i,s_ in enumerate(fx())]; W.convert("RGB").save("hfx.png")
    ims=[Image.open(f) for f in("h1.png","h2.png","h3.png","hfx.png")]; T_=Image.new("RGB",(1548*2,max(ims[0].height+ims[1].height,ims[2].height+ims[3].height)))
    T_.paste(ims[0],(0,0)); T_.paste(ims[1],(0,ims[0].height)); T_.paste(ims[2],(1548,0)); T_.paste(ims[3],(1548,ims[2].height)); T_.save("hh.png")
