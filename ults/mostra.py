from arte import *
W,HH=200,124; S=4
def hbody():
    im=slime("s_hidra"); p=im.load(); bad=[H(c) for c in("5fd0a0","b0f4d8","1e6a50","2f8f6a","0c2a22","d8c890")]
    for y in range(16):
        for x in range(32):
            if p[x,y] in bad or y<11 or p[x,y]==H('e83040'): p[x,y]=(0,0,0,0)
    return im
def base():
    im=Image.new("RGBA",(W,HH),H("5a9e60")); r=random.Random(5); d=ImageDraw.Draw(im)
    for _ in range(90): x,y=r.randint(0,W),r.randint(0,HH); d.line((x,y,x+2,y),fill=H("64aa6a"))
    return im
def put(im,s,cx,by,k=1,flip=False,al=1):
    if k!=1: s=s.resize((int(s.width*k),int(s.height*k)),0)
    if flip: s=s.transpose(0)
    if al<1: a=np.array(s); a[...,3]=(a[...,3]*al).astype(np.uint8); s=Image.fromarray(a)
    im.alpha_composite(s,(max(0,int(cx-s.width/2)),max(0,int(by-s.height))),(max(0,-int(cx-s.width/2)),max(0,-int(by-s.height))))
P=[]
im=base(); put(im,dragao(2),48,106,2); im.alpha_composite(cone(1),(48,47)); P.append(("SOPRO DO DRAGÃO",im))
im=base(); pescoco(im,90,96,46,60,-6); pescoco(im,110,96,154,60,6); pescoco(im,100,92,100,46,4)
put(im,cabeca("veneno",1,-1),44,68); put(im,cabeca("gelo",1,1),156,68); put(im,cabeca("fogo",1,0),100,50); put(im,hbody(),100,116); P.append(("FÚRIA DA HIDRA",im))
im=base(); put(im,portal(3,"azul"),40,84); put(im,portal(4,"ouro"),100,62); put(im,portal(2,"rosa"),160,84)
for x,y in((40,86),(100,64),(160,86)): put(im,slime("s_multiverso","ffffff") if 0 else slime("s_multiverso"),x,y,1,al=.92)
put(im,slime("s_multiverso"),100,116); P.append(("MULTIVERSO",im))
im=base(); e=escorre(W,26,3); im.alpha_composite(e,(0,0)); im.alpha_composite(escorre(W,26,8).transpose(1),(0,HH-26)); put(im,slime("s_sangue"),100,92); put(im,coracao(0),100,58)
for x,y in((62,60),(140,56),(70,96),(136,92)): put(im,gota(),x,y)
P.append(("FRENESI",im))
im=base(); put(im,slime("s_fantasma"),100,82)
for j,(x,y) in enumerate(((40,40),(66,104),(150,38),(170,86),(28,84),(128,112),(100,36))): put(im,fant(j%4),x,y,1,flip=x<100)
P.append(("ASSOMBRAÇÃO",im))
im=base(); r1=raio(70,1,"685725","ffd83a","fff8c0"); im.alpha_composite(r1.rotate(18,expand=True),(50,52)); im.alpha_composite(raio(60,2,"685725","ffd83a","fff8c0").rotate(-24,expand=True),(112,48)); put(im,slime("s_raio"),42,96)
import os
for x,y in((118,64),(172,92)): d=ImageDraw.Draw(im); [d.rectangle((x+dx,y+dy,x+dx+1,y+dy+1),fill=H("fff8c0")) for dx,dy in((-6,-6),(6,-6),(-8,0),(8,0),(-6,6),(6,6),(0,-9),(0,8))]; d.rectangle((x-3,y-3,x+3,y+3),fill=H("ffd83a")); d.rectangle((x-1,y-1,x+1,y+1),fill=H("ffffff"))
P.append(("CORRENTE",im))
im=base(); im.alpha_composite(feixe(156,24,0),(44,70)); put(im,slime("s_luz"),44,98); P.append(("RAIO CELESTIAL",im))
im=base(); pts=[(30,96),(52,84),(76,74),(100,70),(124,76),(146,88),(168,92)]
for u in(4,None):
    for j,(x,y) in enumerate(pts): s=lava(4 if u else j%4); im.alpha_composite(s,(x-22,y-30))
put(im,slime("s_lava"),170,84); P.append(("RIO DE LAVA",im))
im=Image.blend(base(),Image.new("RGBA",(W,HH),H("20284c")),.45); 
for x,y,s in((40,96,1),(150,88,2),(108,112,3)): b=raio(y-14,s,"685725","ffe680","ffffff",True); im.alpha_composite(b,(x-8,14))
im.alpha_composite(nuvem(W,2),(0,0)); put(im,slime("s_tempestade","ffe681"),76,108); P.append(("TEMPESTADE",im))
f=__import__("PIL.ImageFont",fromlist=["x"]).truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",26)
O=Image.new("RGB",(3*W*S+40,3*(HH*S+44)+10),(24,22,36))
for i,(n,im) in enumerate(P):
    x=10+(i%3)*(W*S+10); y=(i//3)*(HH*S+44); ImageDraw.Draw(O).text((x+4,y+8),n,font=f,fill="white"); O.paste(im.convert("RGB").resize((W*S,HH*S),0),(x,y+42))
O.save("conceito.png")
