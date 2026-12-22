src=open("divinos6.py").read().split("from PIL import ImageDraw,ImageFont")[0];exec(src)
exec("def enc(g):"+open("div.py").read().split("def enc(g):")[1].split("art=json")[0])
import colorsys,math,random,numpy as np
from PIL import Image,ImageDraw
n=open("novos_out.py").read()
exec(n.split("KEEP2=")[1].join(["KEEP2=",""]).split("rot=lambda")[0]);exec("def enc16"+n.split("def enc16")[1].split("E16=")[0])
p,r=enc(D2["maquinista"])
sp=sh(p,lambda h,l,s:(150 if (h<30 or h>340) and s>.2 and l<.62 else (h+150 if s>.45 and h>180 else h),l,s))
ember=["................","................","......ooo.......","....oorrroo.....","...orryyyrro....","..orryYYYyrro...","..oryYwwwYyro...",".orryYwwwYyrro..",".orryYYwYYyrro..","..oryyYYYyyro...","..orrkyyykrro...","...orrkkkrro....","....oorrroo.....","......ooo......."]
e1,e2=enc16(ember,{"o":"2a0c08","r":"d83a1c","y":"ff9420","Y":"ffd050","w":"fffbe0","k":"4a1c18"})
open("maq_art.txt","w").write('\t["s_maquinista"] = { s = 32, p = "%s", r = "%s" },\n\t["t_maquinista"] = { s = 16, p = "%s", r = "%s" },'%(p,r,e1,e2));open("maq_shiny.txt","w").write('\tmaquinista = "%s",'%sp)
H=lambda s:tuple(int(s[i:i+2],16) for i in(0,2,4))+(255,);OUT=H("120c1c")
def ol(I,c=OUT):
    a=np.array(I);q=a[...,3]>0;d=q.copy();d[1:]|=q[:-1];d[:-1]|=q[1:];d[:,1:]|=q[:,:-1];d[:,:-1]|=q[:,1:];a[d&~q]=c;return Image.fromarray(a)
def new(w,h): I=Image.new("RGBA",(w,h),(0,0,0,0));return I,ImageDraw.Draw(I)
S=Image.new("RGBA",(256,256),(0,0,0,0))
def wheel(d,x,y,r,c1="3c3c4c",c2="8c8ca0"):
    d.ellipse((x-r,y-r,x+r,y+r),fill=H(c1));d.ellipse((x-r+1,y-r+1,x+r-1,y+r-1),outline=H(c2));d.point((x,y),fill=H("ffc83c"))
def car(kind):
    I,d=new(36,30)
    base={"mg":("5c5c70","8c8ca4","3c3c4c"),"ca":("2c2c3c","50506a","1a1a26"),"va":("a83828","e06048","70201c"),"ou":("e0a020","ffe070","a06c10")}[kind]
    d.rectangle((3,15,32,22),fill=H(base[0]));d.line((3,15,32,15),fill=H(base[1]));d.line((3,16,32,16),fill=H(base[1]));d.line((3,22,32,22),fill=H(base[2]));d.line((3,19,32,19),fill=H("ffc83c"))
    d.rectangle((1,19,2,20),fill=H("888898"));d.rectangle((33,19,34,20),fill=H("888898"))
    if kind=="mg":
        d.rectangle((10,9,18,14),fill=H("44566c"));d.rectangle((10,9,18,10),fill=H("7890ac"))
        for y in(8,10,12): d.line((19,y,30,y),fill=H("c8d0e0"))
        d.rectangle((26,8,27,12),fill=H("5c6478"));d.rectangle((5,11,8,14),fill=H("b8862c"))
    if kind=="ca":
        d.polygon([(8,7),(24,4),(27,4),(27,12),(24,12),(8,14)],fill=H("3c3c50"));d.line((9,7,25,4),fill=H("7c7c98"));d.rectangle((25,3,28,12),fill=H("5a5a74"));d.rectangle((29,5,29,10),fill=H("0a0a12"));d.ellipse((9,8,17,16),fill=H("a87030"));d.point((13,12),fill=H("ffe070"))
    if kind=="va":
        d.rounded_rectangle((6,6,29,15),4,fill=H("c8a040"));d.line((9,7,26,7),fill=H("ffe898"));d.line((12,6,12,15),fill=H("7c5c18"));d.line((23,6,23,15),fill=H("7c5c18"));d.rectangle((15,2,19,5),fill=H("5a5a74"));d.ellipse((15,9,20,14),fill=H("ff7030"));d.point((17,11),fill=H("ffe070"))
    if kind=="ou":
        d.rectangle((5,5,30,14),fill=H("fff0b0"));d.rectangle((3,3,32,5),fill=H("c03048"))
        for x in(8,15,22): d.rectangle((x,7,x+4,12),fill=H("60c8ff"));d.line((x,7,x+4,7),fill=H("ffffff"))
    for x in(9,26): wheel(d,x,24,4)
    return ol(I)
for i,k in enumerate(("mg","ca","va","ou")): S.paste(car(k),(i*37,0))
# locomotiva fantasma 124x72, 2 quadros empilhados
def loco(f):
    I,d=new(124,72);A,B,C,G="1c3440","386878","0c1c26","6cffe0"
    d.rectangle((6,14,38,52),fill=H(A));d.rectangle((3,10,42,15),fill=H(B));d.rectangle((12,20,31,35),fill=H(G));d.rectangle((12,20,31,22),fill=H("d8fff6"));d.line((21,20,21,35),fill=H(A))
    d.rounded_rectangle((36,22,104,50),8,fill=H(A));d.rounded_rectangle((38,23,102,30),4,fill=H(B));d.line((42,25,98,25),fill=H("78b8c0"))
    for x in(52,68,84): d.line((x,22,x,50),fill=H("c89838"));d.line((x+1,22,x+1,50),fill=H("7c5c20"))
    d.polygon([(86,4),(100,4),(96,22),(90,22)],fill=H(B));d.rectangle((84,2,102,5),fill=H("c89838"));d.ellipse((58,14,72,26),fill=H("c89838"));d.ellipse((60,15,66,19),fill=H("fff0a0"))
    # cara de caveira na frente
    d.ellipse((94,20,120,50),fill=H("dcf4ec"));d.ellipse((96,22,112,40),fill=H("ffffff"));d.ellipse((100,29,107,38),fill=H(C));d.ellipse((111,29,118,38),fill=H(C));d.rectangle((102,32,105,36),fill=H(G));d.rectangle((113,32,116,36),fill=H(G));d.polygon([(109,39),(107,43),(111,43)],fill=H(C))
    d.rectangle((101,45,118,52),fill=H("dcf4ec"))
    for x in(104,108,112,116): d.line((x,45,x,52),fill=H(C))
    d.rectangle((6,50,106,56),fill=H(C));d.line((6,50,106,50),fill=H("c89838"))
    d.polygon([(100,53),(122,66),(100,66)],fill=H("c89838"));
    for x in(104,109,114): d.line((x,55+(x-100)//2,x,66),fill=H("7c5c20"))
    for x,R in((18,10),(44,10),(70,10),(92,7)):
        y=69-R;d.ellipse((x-R,y-R,x+R,y+R),fill=H(C));d.ellipse((x-R+2,y-R+2,x+R-2,y+R-2),outline=H(G),width=1)
        for q in range(3):
            a=q*math.pi/3+f*math.pi/6;d.line((x-math.cos(a)*(R-3),y-math.sin(a)*(R-3),x+math.cos(a)*(R-3),y+math.sin(a)*(R-3)),fill=H(B))
    o=3 if f else -3;d.rectangle((18,58+o,70,60+o),fill=H("dcf4ec"))
    return ol(I,H("04101a"))
for f in(0,1): S.paste(loco(f),(0,32+f*73))
# vagao fantasma 88x52
I,d=new(88,52)
d.rectangle((3,6,84,38),fill=H("1c3440"));d.rectangle((1,3,86,7),fill=H("386878"));d.line((1,3,86,3),fill=H("78b8c0"));d.rectangle((3,34,84,38),fill=H("c89838"))
for x in(9,28,47,66):
    d.rectangle((x,12,x+12,28),fill=H("6cffe0"));d.rectangle((x,12,x+12,14),fill=H("d8fff6"));d.ellipse((x+3,16,x+9,23),fill=H("1c3440"));d.rectangle((x+2,23,x+10,28),fill=H("1c3440"));d.point((x+5,19),fill=H("ffffff"));d.point((x+7,19),fill=H("ffffff"))
for x in(16,30,58,72): wheel(d,x,44,6,"0c1c26","6cffe0")
S.paste(ol(I,H("04101a")),(126,32))
# trilho 32x14 (repete)
I,d=new(32,14)
for x in(1,9,17,25): d.rectangle((x,0,x+4,13),fill=H("6c4a2c"));d.line((x,0,x,13),fill=H("94683c"));d.line((x+4,0,x+4,13),fill=H("442c1c"))
for y in(2,10): d.rectangle((0,y,31,y+1),fill=H("c8ccdc"));d.line((0,y+2,31,y+2),fill=H("5c6078"))
S.paste(I,(126,88))
# vapor 3 quadros
for f in range(3):
    I,d=new(24,24);R=5+f*3
    for a in range(0,360,60): x,y=12+math.cos(math.radians(a))*R*.6,12+math.sin(math.radians(a))*R*.6;q=5-f;d.ellipse((x-q,y-q,x+q,y+q),fill=H(("ffffff","e4ecf4","b8c4d4")[f]))
    S.paste(I,(160+f*25,88))
S.resize((512,512),0).save("maq_fx.png")
b=Image.new("RGBA",(256,180),(74,120,84,255));b.alpha_composite(S.crop((0,0,256,180)))
g2=decode(sp,r)
for q,g in enumerate((D2["maquinista"],g2)):
    for y in range(32):
        for x in range(32):
            if g[y][x]: b.putpixel((130+q*40+x,130+y),H(g[y][x]))
for y,row in enumerate(ember):
    for x,c in enumerate(row):
        if c!=".": b.putpixel((220+x,135+y),H({"o":"2a0c08","r":"d83a1c","y":"ff9420","Y":"ffd050","w":"fffbe0","k":"4a1c18"}[c]))
b.resize((1024,720),0).save("maq_v.png")
