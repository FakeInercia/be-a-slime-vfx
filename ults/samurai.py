from arte import *
sys.path.insert(0,"/home/claude/slimes")
import json,re
PL=("0a2a4a","1c8cd8","3cf0ff","baf6ff","ffffff")
def camadas(w,h,dist):
    """dist(X,Y)-> valor 0..1 (1 = miolo). pinta em faixas de plasma"""
    Y,X=np.mgrid[0:h,0:w]; v=dist(X+.5,Y+.5); a=np.zeros((h,w,4),np.uint8)
    for t,c in zip((.0,.16,.34,.58,.78),PL): a[v>t]=H(c)
    return a
def some(a,k,seed):
    r=np.random.RandomState(seed); h,w=a.shape[:2]; n=np.repeat(np.repeat(r.rand(h//3+1,w//3+1),3,0),3,1)[:h,:w]; a[n<k]=0; return a
def arco(i,n=100): # frente = direita; varre de cima pra baixo
    R=44; prog=[.45,1,1,1][i]; T0=-105; T1=105; wid=[13,15,9,5][i]
    def d(X,Y):
        x=X-n/2+4; y=Y-n/2; r=np.hypot(x,y); t=np.degrees(np.arctan2(y,x)); u=(t-T0)/((T1-T0)*prog); ok=(u>0)&(u<1); th=wid*np.sin(np.pi*np.clip(u,0,1)**(.55+.5*(i>0)))
        inn=R-th; return np.where(ok&(r<R+.5)&(r>inn),np.clip((r-inn)/np.maximum(th,1),0,1)*1.05-.02,-1)
    a=camadas(n,n,d); 
    if i<2: # faiscas na ponta
        t=math.radians(T0+(T1-T0)*prog); im=Image.fromarray(a); r=random.Random(i)
        for k in range(9): aa=t-r.uniform(0,.9); rr=R+r.uniform(0,5); dot(im,"baf6ff",(int(n/2-4+math.cos(aa)*rr),int(n/2+math.sin(aa)*rr)))
        a=np.array(im)
    return Image.fromarray(some(a,[0,0,.28,.6][i],i))
def lente(w,h,i,vert,asym=False):
    p=[.55,1,1,1][i]; k=[.8,1,.55,.28][i]
    def d(X,Y):
        u,v=(Y/h,X) if vert else (X/w,Y); m=(w if vert else h)/2; u=u/p; ok=(u>0)&(u<1); th=(m-1)*k*(np.sin(np.pi*np.clip(u,0,1)**(1.5 if asym else 1))**.75); return np.where(ok&(np.abs(v-m)<th),1-np.abs(v-m)/np.maximum(th,.6),-1)
    return Image.fromarray(some(camadas(w,h,d),[0,0,.2,.55][i],7+i))
# ---- IMPACTO (tudo branco: o jogo pinta de preto ou branco)
def linhas(seed,w=256,h=144):
    im=new(w,h); d=ImageDraw.Draw(im); r=random.Random(seed); cx,cy=w/2,h/2; t=0
    while t<T:
        k=r.uniform(.006,.035); r0=r.uniform(46,84); 
        d.polygon([(cx+math.cos(t)*r0*1.35,cy+math.sin(t)*r0*.8),(cx+math.cos(t-k)*220,cy+math.sin(t-k)*220),(cx+math.cos(t+k)*220,cy+math.sin(t+k)*220)],fill=H("ffffff")); t+=k*2+r.uniform(.01,.09)
    return im
def tinta(seed,n=128):
    im=new(n,n); d=ImageDraw.Draw(im); r=random.Random(seed); P=[]
    for k in range(34): a=k/34*T; R=(r.uniform(44,63) if k%2 else r.uniform(20,34)); P.append((n/2+math.cos(a)*R,n/2+math.sin(a)*R))
    d.polygon(P,fill=H("ffffff"))
    for _ in range(16): a=r.uniform(0,T); R=r.uniform(46,62); s=r.uniform(1,3.4); x,y=n/2+math.cos(a)*R,n/2+math.sin(a)*R; d.ellipse((x-s,y-s,x+s,y+s),fill=H("ffffff"))
    return im
def pincel(seed,w=256,h=56):
    r=random.Random(seed); Y,X=np.mgrid[0:h,0:w]; u=(X+.5)/w; m=h/2+5*np.sin(u*3+seed); th=(h/2-6)*np.sin(np.pi*u**1.35)**.8; a=np.zeros((h,w,4),np.uint8); v=(Y-m)/np.maximum(th,.5)
    nn=np.repeat(np.random.RandomState(seed).rand(h//2+1,1),2,0)[:h]; ok=(np.abs(v)<1); gap=(nn<.4)&(u>.52+.4*nn)&(np.abs(v)>.25); a[ok&~gap]=H("ffffff"); return Image.fromarray(a)
def pose(k,neg):
    """samurai em 2 tons (manga). neg = pra fundo preto"""
    C="ABCDEFGHIJKLMNOPQRSTUVWXYZ"; p,rr=json.load(open("/home/claude/slimes/samurai3.json"))[:2]; p=p.split(","); im=new(32,32)
    for y,row in enumerate(rr.split("/")):
        x=0
        for c,n in re.findall(r"([^\d])(\d*)",row):
            n=int(n or 1)
            if c!="." and y<32:
                g=sum(int(p[C.index(c)][j:j+2],16)*w for j,w in((0,.3),(2,.59),(4,.11)))
                for i in range(n): im.putpixel((x+i,y),H("08080c" if g<=118 or p[C.index(c)] in("ff8a20","ffd040","ff9db8","9ca1a8") and y>16 and p[C.index(c)]!="ff9db8" else "ffffff"))
            x+=n
    if neg: # contorno branco pra ler no preto
        a=np.array(im); m=a[...,3]>0; P=np.pad(m,1); e=~m&(P[2:,1:-1]|P[:-2,1:-1]|P[1:-1,2:]|P[1:-1,:-2]); a[e]=H("ffffff"); im=Image.fromarray(a)
    o=new(48,40); s=im
    if k==1: s=im.transform((40,32),Image.AFFINE,(.95,-.22,3,0,1,0),0)
    o.alpha_composite(s,(4 if k==0 else 6,6)); return o
A=Image.new("RGBA",(512,512))
for i in range(4): A.paste(arco(i),(i*100,0)); A.paste(lente(34,128,i,True),(i*36,102)); A.paste(lente(160,28,i,False,True),(150,102+i*30))
for i in range(2): A.paste(linhas(i+1),(i*256,232)); A.paste(tinta(i+3),(i*130,378)); 
for i in range(2): A.paste(pose(i,False),(262+i*50,378)); A.paste(pose(i,True),(262+i*50,420))
A.paste(pincel(3),(256+0,462-0)) if False else None
A.paste(pincel(4).resize((192,42),0),(316,102)); A.paste(pincel(9).resize((192,42),0),(316,146))
A.resize((1024,1024),0).save("samurai_fx.png"); A.resize((1024,1024),0).save("/mnt/user-data/outputs/heroi/samurai_fx.png")
q=Image.new("RGB",(512,512),(110,120,130)); q.paste(A,(0,0),A); q.resize((1024,1024),0).save("q.png")
