from arte import *
def feixe2(L,h,i):
    a=np.zeros((h,L,4),np.uint8); X=np.arange(L); w=1.3*np.sin(X/L*T*8-T*i/3); f=np.sin(X/L*T*13-T*i/3*2)
    for y in range(h):
        v=np.abs(y-h/2+.5)
        for k,c in((h/2,"b4a884"),(h/2-1.2,"ffd24a"),(h/2-3.5,"ffe680"),(h/2-6,"fff6c8"),(h/2-8,"ffffff")): a[y,v<k+w*.7-1]=H(c)
    return Image.fromarray(a)
def faisca(i):
    im=new(21,21); d=ImageDraw.Draw(im); R=[3,6,9,10][i]; c=10
    if i<3:
        s=[4,3,2][i]; d.rectangle((c-s-1,c-s-1,c+s+1,c+s+1),fill=H("685725")); d.rectangle((c-s,c-s,c+s,c+s),fill=H("ffd83a")); d.rectangle((c-s+2,c-s+2,c+s-2,c+s-2),fill=H("fff8c0"))
    for k in range(8):
        x=c+math.cos(k*T/8)*R; y=c+math.sin(k*T/8)*R; x,y=round(x),round(y); d.rectangle((x-(1 if i==1 and k%2==0 else 0),y,x,y),fill=H("fff8c0" if k%2 else "ffd83a"))
    return im
S=Image.new("RGBA",(512,512))
for r,c in enumerate(("azul","ouro","rosa")):
    for i in range(5): S.paste(portal(i,c),(i*44,r*54))
for i in range(5): S.paste(lava(i),(224+i*46,0))
for i in range(3): S.paste(raio(96,[1,2,5][i],"685725","ffd83a","fff8c0"),(224,50+i*20)); S.paste(feixe2(512,24,i),(0,170+i*26))
for i in range(4): S.paste(faisca(i),(224+i*22,112))
S.resize((1024,1024),0).save("ults4.png"); S.resize((1024,1024),0).save("/mnt/user-data/outputs/heroi/ults4.png")
q=Image.new("RGB",(512,256),(90,158,96)); q.paste(S,(0,0),S); q.resize((1024,512),0).save("q.png")
