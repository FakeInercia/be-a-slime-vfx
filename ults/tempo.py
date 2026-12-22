from arte import *
from rle import D
P0=("4a3510","d8a83a","ffe08a","8a6420") # contorno, ouro, claro, sombra
def rosto(n=96):
    im=new(n,n); c=n/2-.5
    im=body(im,M(n,n,lambda d:d.ellipse((1,1,n-2,n-2),fill=1)),*P0,None); d=ImageDraw.Draw(im)
    d.ellipse((9,9,n-10,n-10),fill=H(P0[0])); d.ellipse((10,10,n-11,n-11),fill=H("fff3d6")); d.ellipse((10,10,n-11,n-11),outline=H("e8d0a0"),width=2)
    for k in range(12):
        a=k*T/12; R=c-15; x,y=c+math.sin(a)*R,c-math.cos(a)*R; s=3 if k%3==0 else 1; d.rectangle((round(x-s),round(y-s),round(x+s),round(y+s)),fill=H("6a4a18" if k%3 else "c8402a"))
    d.rectangle((15,12,24,15),fill=H("ffffff")); d.rectangle((12,16,15,24),fill=H("ffffff")); return im
def ponteiro(n,L,w,cor,luz):
    im=new(n,n); c=n/2-.5; m=M(n,n,lambda d:(d.polygon([(c-w,c+7),(c+w,c+7),(c+w,c-L+8),(c,c-L),(c-w,c-L+8)],fill=1)))
    return body(im,m,"1c1424",cor,luz,"3a2a44" if w>2 else "7a1c1c")
def pizza(k): # 1..5 fatias
    n=18; im=new(n,n); im=body(im,M(n,n,lambda d:d.ellipse((0,0,17,17),fill=1)),*P0); d=ImageDraw.Draw(im); d.ellipse((3,3,14,14),fill=H("4a3510")); 
    d.pieslice((3,3,14,14),-90,-90+72*k,fill=H("fff3d6" if k<5 else "ff6a3a")); 
    for j in range(k): a=j*T/5; d.line((8.5,8.5,8.5+math.sin(a)*6,8.5-math.cos(a)*6),fill=H("4a3510"))
    d.rectangle((8,8,9,9),fill=H("c8402a")); return im
def cacos(i):
    n=48; im=new(n,n); r=random.Random(5); d=ImageDraw.Draw(im); g=[4,11,18,23][i]
    for k in range(13):
        a=k/13*T+r.uniform(-.2,.2); R=g*r.uniform(.55,1); s=r.uniform(3,6.5)*[1,1,.75,.4][i]; x,y=n/2+math.cos(a)*R,n/2+math.sin(a)*R+(i*i*.8); q=r.uniform(0,T)
        pts=[(x+math.cos(q+j*T/3+r.uniform(-.4,.4))*s,y+math.sin(q+j*T/3)*s) for j in range(3)]
        d.polygon([(px+(px-x)*.35,py+(py-y)*.35) for px,py in pts],fill=H("2c2a34")); d.polygon(pts,fill=H(("8c8a98","b8b6c4","6c6a78")[k%3])); 
        if s>3: dot(im,"ffffff",(round(x-1),round(y-1)))
        if k%4==0: dot(im,"ffe08a",(round(x),round(y+1)),(round(x+1),round(y)))
    return im
A=Image.new("RGBA",(512,256))
A.paste(rosto(),(0,0)); A.paste(ponteiro(96,40,2.6,"5a4468","9a80b0"),(100,0)); A.paste(ponteiro(96,27,2,"c8402a","ff8a6a"),(200,0))
for k in range(5): A.paste(pizza(k+1),(300+k*20,0))
for i in range(4): A.paste(cacos(i),(i*50,100))
A.resize((1024,512),0).save("tempo_fx.png"); A.resize((1024,512),0).save("/mnt/user-data/outputs/heroi/tempo_fx.png")
q=Image.new("RGB",(420,156),(90,158,96)); q.paste(A,(0,0),A); s=dec("s_tempo"); q.paste(s,(320,40),s); f=rosto(); 
for w in(ponteiro(96,40,2.6,"5a4468","9a80b0").rotate(-50),ponteiro(96,27,2,"c8402a","ff8a6a").rotate(60)): f.alpha_composite(w)
q.paste(f,(210,55),f); q.resize((1680,624),0).save("q.png")
