import cv2,numpy as np,math
from PIL import Image,ImageDraw
im=cv2.imread('ref.jpg')
src=open('deusa.py').read();exec(src[src.index('P=np.array'):src.index('m=np.full')])
P=[tuple(p) for p in P]; P=np.array(P)
# conserta a mecha estranha na testa
bad=np.zeros(im.shape[:2],np.uint8)
cv2.fillPoly(bad,[np.array([(500,205),(532,160),(560,178),(572,215),(568,250),(545,262),(505,250)])],255)
patch=im.copy()
cv2.fillPoly(patch,[np.array([(486,262),(500,215),(535,155),(566,172),(545,205),(528,232),(512,258)])],(250,150,238))
cv2.fillPoly(patch,[np.array([(512,258),(528,232),(545,205),(566,172),(590,190),(600,262),(560,262)])],(232,204,250))
cv2.polylines(patch,[np.array([(536,158),(520,190),(503,225),(492,262)])],False,(255,215,255),4)
cv2.polylines(patch,[np.array([(566,172),(545,205),(528,232),(512,258)])],False,(214,96,206),4)
k=cv2.GaussianBlur(bad,(15,15),0)[...,None]/255.
im=(patch*k+im*(1-k)).astype(np.uint8)
m=np.full(im.shape[:2],cv2.GC_BGD,np.uint8);cv2.fillPoly(m,[P],cv2.GC_PR_FGD)
inner=np.zeros_like(m);cv2.fillPoly(inner,[P],255);inner=cv2.erode(inner,np.ones((25,25)));m[inner>0]=1
b=np.zeros((1,65));f=np.zeros((1,65));cv2.grabCut(im,m,None,b,f,5,cv2.GC_INIT_WITH_MASK)
M=((m==1)|(m==3)).astype(np.uint8)
hs=cv2.cvtColor(im,cv2.COLOR_BGR2HSV);yy,xx=np.mgrid[:768,:1024]
# tira o contorno roxo do fundo grudado na borda
dark=((im[...,0]>150)&(im[...,2]<120)&(im[...,1]<60))
edge=M-cv2.erode(M,np.ones((19,19)))
M[(edge>0)&dark&~((yy>540)&(xx>340)&(xx<930))]=0
M=cv2.morphologyEx(M,cv2.MORPH_OPEN,np.ones((7,7)));M=cv2.medianBlur(M*255,11)//255
sm0=cv2.pyrMeanShiftFiltering(cv2.bilateralFilter(im,9,50,9),7,20)
# olhos e boca ficam com a imagem original (detalhe)
det=np.zeros(im.shape[:2],np.uint8)
for r in ((465,235,575,365),(638,230,752,340),(575,345,660,430)): cv2.rectangle(det,r[:2],r[2:],255,-1)
sm0[det>0]=im[det>0]
S=4.4;w,h=int(1024/S),int(768/S)
sm=cv2.resize(sm0,(w,h),interpolation=cv2.INTER_AREA)
ma=cv2.resize(M.astype(np.float32),(w,h),interpolation=cv2.INTER_AREA)>.5
n,l,st,_=cv2.connectedComponentsWithStats(ma.astype(np.uint8),connectivity=4);ma=l==(1+st[1:,4].argmax())
lab=cv2.cvtColor(sm,cv2.COLOR_BGR2LAB)
px=lab[ma].astype(np.float32);cv2.setRNGSeed(3)
_,lb,cen=cv2.kmeans(px,30,None,(3,80,.3),6,cv2.KMEANS_PP_CENTERS)
idx=np.full((h,w),-1);idx[ma]=lb.ravel()
D=cv2.resize(det,(w,h),interpolation=cv2.INTER_NEAREST)>0
for it in range(2):  # tira pixel solto (maioria dos vizinhos)
    new=idx.copy()
    for y in range(1,h-1):
        for x in range(1,w-1):
            if idx[y,x]<0 or (D[y,x]): continue
            nb=idx[y-1:y+2,x-1:x+2].ravel();c=(nb==idx[y,x]).sum()
            if c<=2:
                q=nb[nb>=0];new[y,x]=np.bincount(q).argmax()
    idx=new
cb=cv2.cvtColor(cen.astype(np.uint8)[None],cv2.COLOR_LAB2RGB)[0].astype(float)
# mais contraste e cor
g=cb.mean(1,keepdims=True);cb=np.clip((cb-g)*1.12+g,0,255);cb=np.clip((cb-150)*1.12+146,0,255).astype(np.uint8)
spr=np.zeros((h,w,4),np.uint8);spr[ma,:3]=cb[idx[ma]];spr[ma,3]=255
# risco azul do cabelo -> rosa escuro
r=spr.astype(int);Y,X=np.mgrid[:h,:w]
bl=ma&(r[...,2]>180)&(r[...,0]<140)&(r[...,1]<110)&((Y<390/S)|(X>935/S)&(Y<600/S)|(X<350/S)&(Y<720/S))
spr[bl,:3]=(196,44,214)
# linhas finas do desenho (rosto, maos, bracos, dobras)
Lg=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY);bh=cv2.morphologyEx(cv2.GaussianBlur(Lg,(3,3),0),cv2.MORPH_BLACKHAT,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15))).astype(np.float32)
ln=cv2.resize(bh,(w,h),interpolation=cv2.INTER_AREA)
q=ma&~D&(ln>13)
spr[q,:3]=(spr[q,:3]*np.array([.80,.58,.76])).astype(np.uint8)
q=ma&~D&(ln>26)
spr[q,:3]=(spr[q,:3]*np.array([.80,.62,.86])).astype(np.uint8)
B=Image.fromarray(spr);B=B.crop(B.getbbox());print('corpo',B.size)
OUT=(52,18,86,255)
def outline(I,c=OUT):
    a=np.array(I);q=a[...,3]>0;d=q.copy();d[1:]|=q[:-1];d[:-1]|=q[1:];d[:,1:]|=q[:,:-1];d[:,:-1]|=q[:,1:]
    a[d&~q]=c;return Image.fromarray(a)
W,H=296,196
def layer(): I=Image.new('RGBA',(W,H),(0,0,0,0));return I,ImageDraw.Draw(I)
ox,oy=29,H-B.height-1
C=Image.new('RGBA',(W,H),(0,0,0,0))
# asas de gosma: penas em leque
def wing(side):
    I=Image.new('RGBA',(W,H),(0,0,0,0))
    cx,cy=(ox+118+side*42),oy+88
    for (rad,wd,cols,a0,a1,n) in ((104,9,((206,150,255),(236,196,255),(150,96,226)),-68,18,8),(78,9,((240,196,255),(255,228,255),(190,130,240)),-62,8,6),(53,9,((255,232,255),(255,255,255),(222,170,250)),-56,-4,4)):
        for i in range(n):
            t=i/(n-1);ang=math.radians(a1+(a0-a1)*t);r=rad*(.72+.28*math.sin(math.pi*(.25+.6*t)))
            L=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(L)
            ux,uy=math.cos(ang)*side,math.sin(ang);nx,ny=-uy,ux
            def pt(u,v): return (cx+ux*u+nx*v,cy+uy*u+ny*v)
            d.polygon([pt(8,-3),pt(r*.6,-wd),pt(r*.9,-wd*.7),pt(r,0),pt(r*.9,wd*.7),pt(r*.6,wd),pt(8,3)],fill=cols[0]+(255,))
            d.polygon([pt(10,-1),pt(r*.6,-wd+3),pt(r*.88,-wd*.7+2),pt(r*.6,-1)],fill=cols[1]+(255,))
            d.line([pt(10,1),pt(r*.92,1)],fill=cols[2]+(255,))
            I.alpha_composite(outline(L,(112,58,176,255)))
    return I
for s in(-1,1): C.alpha_composite(wing(s))
T=Image.new('RGBA',(W,H),(0,0,0,0));T.paste(B,(ox,oy),B)
# borda interna clara (gosma brilhante) no topo do cabelo
C.alpha_composite(outline(T))
# tiara dourada + aureola
I,d=layer();tx,ty=ox+int((640-135)/S)+0,oy+int((60-40)/S)
hx,hy=ox+118,oy-9
d.ellipse((hx-34,hy-8,hx+34,hy+9),fill=(255,204,58,255));d.ellipse((hx-28,hy-4,hx+28,hy+5),fill=(0,0,0,0))
d.arc((hx-34,hy-8,hx+34,hy+9),190,350,fill=(255,244,168,255));d.arc((hx-33,hy-7,hx+33,hy+8),195,345,fill=(255,244,168,255));d.arc((hx-34,hy-8,hx+34,hy+9),15,165,fill=(206,128,24,255));d.arc((hx-29,hy-5,hx+29,hy+6),200,340,fill=(206,128,24,255))
C.alpha_composite(outline(I,(112,60,12,255)))
# brilhos
d=ImageDraw.Draw(C)
for x,y,r in((22,30,3),(270,34,4),(70,14,2),(214,12,3)):
    d.line((x-r,y,x+r,y),fill=(255,255,255,255));d.line((x,y-r,x,y+r),fill=(255,255,255,255));d.point((x,y),fill=(255,240,150,255))
C.save('deusa2.png')
bg=Image.new('RGBA',C.size,(60,120,80,255));bg.alpha_composite(C);bg.resize((W*5,H*5),0).save('v.png')
