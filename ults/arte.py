import sys,math,random,numpy as np
sys.path.insert(0,"/home/claude/slimes")
from rle import dec
from PIL import Image,ImageDraw
T=math.tau
def H(c,a=255): return tuple(int(c[i:i+2],16) for i in(0,2,4))+(a,)
def new(w,h): return Image.new("RGBA",(w,h))
def slime(k,aura="ffe680"):
    im=dec(k); p=im.load()
    for y in range(32):
        for x in range(32):
            if p[x,y][:3]==H(aura)[:3] : p[x,y]=(0,0,0,0)
    return im
def M(w,h,fn):
    im=Image.new("1",(w,h)); fn(ImageDraw.Draw(im)); return np.array(im)
def body(im,m,out,fill,light,dark,hl=None):
    """mesmo acabamento dos slimes: contorno escuro da cor, filete claro em cima/esquerda, sombra embaixo, brilho branco"""
    a=np.array(im); P=np.pad(m,1); s=lambda dx,dy:P[1+dy:1+dy+m.shape[0],1+dx:1+dx+m.shape[1]]
    edge=m&~(s(1,0)&s(-1,0)&s(0,1)&s(0,-1)); inn=m&~edge; Q=np.pad(inn,1); q=lambda dx,dy:Q[1+dy:1+dy+m.shape[0],1+dx:1+dx+m.shape[1]]
    a[m]=H(fill); a[inn&(~q(0,1)|~q(1,0))]=H(dark); a[inn&(~q(0,-1)|~q(-1,0))]=H(light); a[edge]=H(out)
    r=Image.fromarray(a); 
    if hl: ImageDraw.Draw(r).rectangle((hl[0],hl[1],hl[0]+hl[2]-1,hl[1]+hl[3]-1),fill=H("ffffff"))
    return r
def dot(im,c,*ps):
    for x,y in ps:
        if 0<=x<im.width and 0<=y<im.height: im.putpixel((int(x),int(y)),H(c))
# ---- DRAGAO: o proprio slime, com a boca abrindo
def dragao(f):
    im=slime("s_dragao"); d=ImageDraw.Draw(im); FC="f0d070"
    if f==0: return im
    d.rectangle((9,20,12,24),fill=H(FC)); d.rectangle((19,20,22,24),fill=H(FC)); d.rectangle((12,24,19,27),fill=H(FC))
    ey=19 if f==2 else 20
    for x,s in((9,1),(19,-1)):
        d.rectangle((x,ey,x+3,ey+3),fill=H("1a2a10")); dot(im,"ff8a3a",(x+1,ey+1),(x+2,ey+1)); dot(im,"ffffff",(x+1,ey+1)); dot(im,"1a5a3a",(x+(3 if s>0 else 0),ey-0),(x+(3 if s>0 else 0),ey-1)) 
    if f==1: d.rounded_rectangle((12,24,19,28),2,fill=H("3a0a14")); d.rectangle((14,27,17,28),fill=H("a43634")); dot(im,"ffffff",(13,24),(18,24),(13,25),(18,25))
    else:
        d.rounded_rectangle((10,23,21,30),3,fill=H("3a0a14")); d.rounded_rectangle((12,25,19,30),2,fill=H("ff8a3a")); d.rectangle((14,26,17,29),fill=H("ffe680")); 
        dot(im,"ffffff",(11,23),(12,23),(19,23),(20,23),(12,24),(19,24),(13,30),(18,30)) 
    return im
def cone(i,w=96,h=100):
    Y,X=np.mgrid[0:h,0:w]; x=X/w; y=Y/h-.5; hw=.06+.42*x**.8; v=np.abs(y)/hw; ph=-T*i/4; r=random.Random(3); n=0
    for k in range(8): fx=r.uniform(1.5,4.5); fy=r.uniform(-5,5); n=n+np.sin(x*fx*T+ph*(1+k%2)+y*fy*T+r.uniform(0,6))
    e=1.15-v**1.7+n/8*.7-np.maximum(0,x-.62)*4.2; a=np.zeros((h,w,4),np.uint8)
    for t,c in((.02,"602125"),(.12,"d8402a"),(.38,"ff8a3a"),(.7,"ffd23c"),(1.08,"fff8b0")): a[e>t]=H(c)
    a[:,:1]=0; return Image.fromarray(a)
# ---- HIDRA: as mesmas cabecinhas, com o pescoco de gosma esticado
def cabeca(el,op,side):
    """24x20; side -1 esq, 0 frente, 1 dir"""
    im=new(26,24); O,F,L,Dk="0c2a22","5fd0a0","b0f4d8","2f8f6a"; AC={"fogo":("ff8a3a","ffe680"),"veneno":("a86ae8","e0b8ff"),"gelo":("8ae6f6","ffffff")}[el]
    if op: im=body(im,M(26,24,lambda d:d.rounded_rectangle((6,13,19,21),3,fill=1)),O,F,L,Dk); d=ImageDraw.Draw(im); d.rectangle((7,12,18,18),fill=H("6a1020")); d.rectangle((9,15,16,18),fill=H(AC[0])); d.rectangle((11,16,14,18),fill=H(AC[1]))
    y=-1 if op else 1
    im=body(im,M(26,24,lambda d:d.rounded_rectangle((4,5+y,21,14+y),4,fill=1)),O,F,L,Dk,(7,7+y,3,2)); d=ImageDraw.Draw(im)
    for x,k in((7,-1),(17,1)): # dois chifrinhos na cor do elemento
        for (dx,dy,c) in((0,4,O),(1,4,O),(-1,3,O),(2,3,O),(0,3,AC[0]),(1,3,AC[0]),(-1,2,O),(2,2,O),(0,2,AC[0]),(1,2,AC[1]),(0,1,O),(1,1,O)): dot(im,c,(x+dx+(k if dy<3 else 0),dy+1+y))
    for x in(11,13): dot(im,AC[0],(x,7+y),(x+1,8+y))
    es=(7,15) if side==0 else ((6,12) if side<0 else (10,16))
    for x in es: d.rectangle((x,9+y,x+3,11+y),fill=H("ffe03c")); dot(im,"fff8b0",(x,9+y)); px=x+(1 if side<=0 else 2); d.rectangle((px,9+y,px+1,11+y),fill=H("1a3a10"))
    if op: dot(im,"ffffff",(8,14+y),(8,15+y),(17,14+y),(17,15+y),(9,18),(16,18))
    else: d.rectangle((9,13+y,16,13+y),fill=H("e83040")); dot(im,"ffffff",(10,14+y),(15,14+y))
    return im
def pescoco(im,x0,y0,x1,y1,sw):
    n=60; P=[]
    for k in range(n+1): t=k/n; P.append((x0+(x1-x0)*t+math.sin(t*math.pi*1.6)*sw,y0+(y1-y0)*t))
    for r,c in((4.4,"0c2a22"),(3.4,"2f8f6a"),(2.6,"5fd0a0")):
        for x,y in P: ImageDraw.Draw(im).ellipse((x-r,y-r,x+r,y+r),fill=H(c))
    for x,y in P: dot(im,"b0f4d8",(round(x-2),round(y)))
# ---- FANTASMA: miniatura do proprio slime fantasma
def fant(i):
    im=new(20,22); q=[0,1,0,-1][i]
    m=M(20,22,lambda d:(d.ellipse((2,4,17,18),fill=1),d.rectangle((2,11,17,17),fill=1),d.polygon([(9,5),(10,1),(13+q,0),(12,3),(12,5)],fill=1),[d.rectangle((2+k*4+(1 if q>0 else 0),17,4+k*4+(1 if q>0 else 0),18+(k+i)%2),fill=1) for k in range(4)]))
    im=body(im,m,"5a5c70","e0e8ff","ffffff","a8b8ff",(5,7,3,2)); d=ImageDraw.Draw(im)
    for x in(6,12): d.rectangle((x,10,x+1,12),fill=H("2a2a5a")); dot(im,"ffffff",(x,10))
    d.rectangle((9,13,10,14+(i%2)),fill=H("2a2a5a")); dot(im,"a8b8ff",(4,13),(15,13)); return im
# ---- SANGUE
def coracao(i):
    im=new(22,20); g=0 if i==0 else 1
    m=M(22,20,lambda d:(d.ellipse((1+g,2+g,10,11),fill=1),d.ellipse((10,2+g,20-g,11),fill=1),d.polygon([(2+g,8),(19-g,8),(11,18-g),(10,18-g)],fill=1)))
    im=body(im,m,"4a0a1c","c0203a","ef7f8c","641020",(4+g,5+g,3,2)); d=ImageDraw.Draw(im)
    for x in(3,17): d.polygon([(x-1,4),(x,0),(x+1,4)],fill=H("390b1e"))
    for x in(6,13): d.rectangle((x,8,x+1,10),fill=H("2a0010")); dot(im,"ff8a8a",(x,8))
    dot(im,"2a0010",(9,11),(10,12),(11,12),(12,11)); dot(im,"ffffff",(9,12),(12,12)); return im
def gota(): 
    im=new(9,12); return body(im,M(9,12,lambda d:(d.ellipse((1,4,7,10),fill=1),d.polygon([(4,0),(1,7),(7,7)],fill=1))),"602031","e8485a","ef7f8c","a4354a",(3,6,1,2))
def escorre(w,h,seed):
    r=random.Random(seed); prof=[]; x=0
    while x<w:
        k=r.randint(4,8); L=r.choice((4,6,9,14,20)); prof+= [(x+j,L-(2 if j in(0,k-1) else 0)) for j in range(k)]; x+=k; g=r.randint(2,5); prof+=[(x+j,3) for j in range(g)]; x+=g
    m=np.zeros((h,w),bool)
    for x,L in prof:
        if x<w: m[:L,x]=1
    im=body(new(w,h),m,"4a0a1c","c0203a","c0203a","8c1830"); a=np.array(im); a[0]=H("c0203a"); im=Image.fromarray(a)
    for x,L in prof:
        if L>8 and x%7==3: dot(im,"ef7f8c",(x,L-5),(x,L-6))
    return im
# ---- MULTIVERSO: as argolas que flutuam nele, gigantes
def portal(i,c):
    out,fill,light,dk={"azul":("2a5170","5ac8ff","c0ecff","448cba"),"ouro":("684825","ffb03a","ffef8c","b47c34"),"rosa":("682d61","ff6ad8","ffc3ef","b44ca0")}[c]
    k=[.25,.65,1,1,1][i]; w,h=44,54; cx,cy=21.5,26.5; rx=20*k; im=new(w,h)
    m=M(w,h,lambda d:d.ellipse((cx-rx,1,cx+rx,52),fill=1)); im=body(im,m,out,fill,light,dk)
    if i: 
        d=ImageDraw.Draw(im); q=max(1,rx-5); d.ellipse((cx-q,6,cx+q,47),fill=H("1a1030")); r=random.Random(i)
        for j in range(44):
            a=j*.5+i*2.1; R=1+j*.44; x=cx+math.cos(a)*R*q/20; y=cy+math.sin(a)*R; dot(im,fill if j%3 else light,(round(x),round(y)))
        for _ in range(4): dot(im,"ffffff",(cx+r.uniform(-q,q)*.7,cy+r.uniform(-9,9)))
    return im
# ---- RAIO / TEMPESTADE: o mesmo raio blocado do slime
def raio(L,seed,out,fill,hot,vert=False):
    """raio blocado: trecho longo, quebra curta (como o raio no peito do slime de tempestade)"""
    r=random.Random(seed); H_=17; im=new(L,H_); P=[(0,8)]; x=0; y=8; s=r.choice((-1,1))
    while x<L-16:
        n=r.randint(10,15); y2=max(3,min(13,8+s*r.randint(3,5))); x+=n; P.append((x,y2)); x+=2; y=max(3,min(13,8-s*r.randint(1,3))); P.append((x,y)); s=s if r.random()<.6 else -s
    P.append((L-1,8)); d=ImageDraw.Draw(im)
    for w,c in((5,out),(3,fill)):
        for p,q in zip(P,P[1:]): d.line((p,q),fill=H(c),width=w); d.rectangle((q[0]-w//2,q[1]-w//2,q[0]+w//2,q[1]+w//2),fill=H(c)) if q!=P[-1] else None
    for p,q in zip(P,P[1:]): d.line((p,q),fill=H(hot),width=1)
    return im.rotate(-90,expand=True) if vert else im
def nuvem(w,seed):
    h=30; r=random.Random(seed); C_=[(x+r.randint(-3,3),r.randint(3,13),r.randint(9,13)) for x in range(0,w+8,11)]
    def f(d): d.rectangle((0,0,w,6),fill=1); [d.ellipse((x-R+ox,y-R*.75,x+R+ox,y+R*.75),fill=1) for x,y,R in C_ for ox in(-w,0,w)]
    m=M(w,h,f); im=body(new(w,h),m,"47485b","8a96b8","8a96b8","4a5a8a"); d=ImageDraw.Draw(im)
    for x,y,R in C_[::2]: d.rounded_rectangle((x-R*.6,y-3,x+R*.4,y+2),2,fill=H("a8b0c8")); d.rounded_rectangle((x-R*.4,y-4,x+R*.1,y-1),1,fill=H("c2c8d9"))
    a=np.array(im); a[0]=H("8a96b8"); return Image.fromarray(a)
# ---- LAVA: crosta escura com rachadura laranja, igual ao corpo dele
def lava(i,n=44):
    Y,X=np.mgrid[0:n,0:n]; x=(X-n/2+.5)/n; y=(Y-n/2+.5)/n; r=np.hypot(x,y); t=np.arctan2(y,x); R=.44+.03*np.sin(t*5+1)+.02*np.sin(t*8+2); m=r<R
    a=np.zeros((n,n,4),np.uint8)
    if i==4: a[r<R+.045]=H("1d151f"); a[r<R+.01]=H("ff6a1a"); return Image.fromarray(a)
    rd=random.Random(4); S=[(rd.uniform(-.5,.5),rd.uniform(-.5,.5)) for _ in range(24)]; D=np.sort(np.stack([np.hypot(x-p,y-q) for p,q in S]),0); g=D[1]-D[0]; pul=.012*math.sin(T*i/4)
    a[m]=H("ff6a1a"); a[m&(g<.035+pul)]=H("ffb03a"); a[m&(g<.012+pul)]=H("ffe680"); k=m&(g>.06+pul)&(r<R-.07); a[k]=H("3a2a2a"); a[k&(g<.085+pul)]=H("2e2029"); a[k&(g>.13)]=H("4c3a3a"); return Image.fromarray(a)
def feixe(L,h,i):
    a=np.zeros((h,L,4),np.uint8); X=np.arange(L); w=1.2*np.sin(X/L*T*5+T*i/2)
    for y in range(h):
        v=np.abs(y-h/2+.5)
        for k,c in((h/2,"b4a884"),(h/2-1.2,"ffd24a"),(h/2-3.5,"ffe680"),(h/2-6,"fff6c8"),(h/2-8,"ffffff")): a[y,v<k+w*.7-1]=H(c)
    return Image.fromarray(a)
