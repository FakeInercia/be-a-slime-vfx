# ajudantes comuns das folhas de efeito e dos sprites da leva 4
src=open("divinos6.py").read().split("from PIL import ImageDraw,ImageFont")[0];exec(src)
exec("def enc(g):"+open("div.py").read().split("def enc(g):")[1].split("art=json")[0])
import colorsys,math,random,numpy as np
from PIL import Image,ImageDraw
_n=open("novos_out.py").read();exec("def enc16"+_n.split("def enc16")[1].split("E16=")[0])
H=lambda s:tuple(int(s[i:i+2],16) for i in(0,2,4))+(255,)
OUT=H("120c1c")
def ol(I,c=OUT):
    a=np.array(I);q=a[...,3]>0;d=q.copy();d[1:]|=q[:-1];d[:-1]|=q[1:];d[:,1:]|=q[:,:-1];d[:,:-1]|=q[:,1:];a[d&~q]=c;return Image.fromarray(a)
def new(w,h): I=Image.new("RGBA",(w,h),(0,0,0,0));return I,ImageDraw.Draw(I)
def hls(c): return colorsys.rgb_to_hls(*[int(c[i:i+2],16)/255 for i in(0,2,4)])
def rgb(h,l,s): return "%02x%02x%02x"%tuple(int(round(max(0,min(1,v))*255)) for v in colorsys.hls_to_rgb(h%1,max(0,min(1,l)),max(0,min(1,s))))
def saida(id,shot,SP,shc,S,pre):
    p,r=enc(D2[id]);sp=",".join(shc(c) for c in p.split(","));a,b=enc16(shot,SP)
    open(pre+"_art.txt","w").write('\t["s_%s"] = { s = 32, p = "%s", r = "%s" },\n\t["t_%s"] = { s = 16, p = "%s", r = "%s" },'%(id,p,r,id,a,b));open(pre+"_shiny.txt","w").write('\t%s = "%s",'%(id,sp))
    S.resize((512,512),0).save(pre+"_fx.png")
    v=Image.new("RGBA",(300,256),(74,120,84,255));v.alpha_composite(S)
    for q,g in enumerate((D2[id],decode(sp,r))):
        for y in range(32):
            for x in range(32):
                if g[y][x]: v.putpixel((262+x,10+q*40+y),H(g[y][x]))
    for y,row in enumerate(shot):
        for x,c in enumerate(row):
            if c!=".": v.putpixel((268+x,96+y),H(SP[c]))
    v.resize((1200,1024),0).save(pre+"_v.png")
