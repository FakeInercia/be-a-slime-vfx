from arte import *
A=Image.new("RGBA",(512,512))
def P(im,x,y): A.paste(im,(x,y))
for i in range(4): P(cone(i),i*98,0)
for r,(el,s) in enumerate((("fogo",0),("veneno",-1),("gelo",1))):
    for op in(0,1): P(cabeca(el,op,s),op*28,104+r*26)
for i in range(4): P(fant(i),60+i*22,104)
for i in range(2): P(coracao(i),60+i*24,130)
P(gota(),110,130)
def bola(R,c,hl=None):
    n=12; im=new(n,n); d=ImageDraw.Draw(im); q=5.5; d.ellipse((q-R,q-R,q+R,q+R),fill=H(c))
    if hl: d.ellipse((q-R+1,q-R+1,q+R-1,q+R-1),fill=H("5fd0a0")); d.rectangle((q-2,q-3,q-1,q-1),fill=H("b0f4d8"))
    return im
P(bola(5.5,"0c2a22"),124,130); P(bola(4.5,"2f8f6a",1),138,130)
for i in range(3): P(raio(84,[1,2,5][i],"685725","ffe680","ffffff",True),160+i*20,104)
def liso(im):
    for x,y in((0,2),(1,2),(254,253),(255,253)): im.paste(im.crop((y,0,y+1,im.height)),(x,0))
    return im
P(liso(escorre(256,26,3)),0,194); P(liso(nuvem(256,2)),0,224)
for i in(1,2): P(dragao(i),224+i*34-34,104)
A.resize((1024,1024),0).save("ults5.png"); A.resize((1024,1024),0).save("/mnt/user-data/outputs/heroi/ults5.png")
q=Image.new("RGB",(400,260),(90,158,96)); q.paste(A.crop((0,0,400,260)),(0,0),A.crop((0,0,400,260))); q.resize((1200,780),0).save("q5.png")
