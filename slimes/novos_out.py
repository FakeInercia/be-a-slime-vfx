exec(open("novos8.py").read().split("S=6;names")[0])
exec("def enc(g):"+open("div.py").read().split("def enc(g):")[1].split("art=json")[0])
import colorsys,math,random
from PIL import Image,ImageDraw
KEEP2={"ffffff","ff9db8"}
def sh(pal,fn):
    out=[]
    for c in pal.split(","):
        if c in KEEP2: out.append(c);continue
        h,l,s=colorsys.rgb_to_hls(*hx(c));h,l,s=fn(h*360,l,s);out.append(ch(*colorsys.hls_to_rgb((h%360)/360,max(0,min(1,l)),max(0,min(1,s)))))
    return ",".join(out)
rot=lambda a,k=.14:(lambda h,l,s:(h+a if s>k else h,l,s))
SH={"pipoca":rot(270),"neve":lambda h,l,s:(h+255 if s>.4 else 330,l,max(s,.45) if l<.9 else s),"cogumelo":rot(200),"pirata":lambda h,l,s:(h+190 if s>.3 else 0,l,s if s>.3 else .5),"magico":rot(150,.3),"ninja":lambda h,l,s:(h+180 if s>.5 else h,l if s>.5 or l>.6 else 1-l*0.55,s),"fliperama":rot(200),"teias":rot(110)}
lua=[];pal=[]
imgs=[]
def dec32(p,r):
    return decode(p,r)
for k in D2:
    p,r=enc(D2[k]);sp=sh(p,SH[k])
    if k=='teias': sp=','.join({'b89ce8':'c82030','f4ecff':'ff2a3a','ff3c7c':'ff2030','ffd050':'e0202c','12081e':'0a0608','fff4b0':'ff8088','ffb0cc':'ffb0b4','5a3488':'a01420','2c1846':'2c080e','120d15':'060408','8c47bd':'4a4254','3f2a4e':'100c14','6a3490':'1e1a22','a975ce':'7a7284','974ecb':'3a3442','4a3459':'16121a','7c33b0':'2a2430','1c0826':'1a0206','ffd0e0':'ffc8c8','17111c':'08060a'}.get(c,c) for c in p.split(','))
    lua.append('\t["s_%s"] = { s = 32, p = "%s", r = "%s" },'%(k,p,r));pal.append('\t%s = "%s",'%(k,sp));imgs+= [decode(p,r),decode(sp,r)]
img=Image.new("RGB",(8*136,2*136),(74,120,84))
for i,g in enumerate(imgs):
    X,Y=(i//2)*136+4,(i%2)*136+4
    for y in range(32):
        for x in range(32):
            c=g[y][x]
            if c: img.paste(tuple(int(c[j:j+2],16) for j in(0,2,4)),(X+x*4,Y+y*4,X+x*4+4,Y+y*4+4))
def enc16(art,P):
    g=[[None if c=="." else P[c] for c in r.ljust(16,".")] for r in art+["."*16]*(16-len(art))]
    q=[];rows=[]
    for row in g:
        o="";i=0
        while i<16:
            c=row[i];j=i
            while j<16 and row[j]==c:j+=1
            if c is None:kk="."
            else:
                if c not in q:q.append(c)
                kk=CH[q.index(c)]
            o+=kk+(str(j-i) if j-i>1 else "");i=j
        rows.append(o)
    return ",".join(q),"/".join(rows)
E16=["."*16]
SHOT={
"pipoca":(["................","................","....oooo.oo.....","...owwwwowwo....","..owwYwwwwwwo...","..owYywwwYwwo...","...owwwwYyywo...","..owwwwwwYwwo...","..owYwwwwwwo....","..owyYwwYwwwo...","...owwwwyYwwo...","....oowwwwoo....","......oooo......"],{"o":"7a5a24","w":"fffdf0","Y":"ffe89a","y":"f0b040"}),
"neve":(["................","................",".....oooooo.....","...oowwwwwwoo...","..owwwwwwwwwso..","..owwWWwwwwwso..",".owwWWwwwwwwsso.",".owwwwwwwswwsso.",".owwwwwwwwwwsso.",".owwswwwwwwssso.","..owwwwwwwssso..","..owwwwwssssso..","...oosssssdoo...",".....oooooo....."],{"o":"3a5a88","w":"eaf4ff","W":"ffffff","s":"b4d0ee","d":"90b4dc"}),
"cogumelo":(["................","................",".....oooooo.....","...ooRRrrrroo...","..oRRwwrrrwwdo..",".oRRrwwrrrwwrdo.",".oRrrrrrwrrrrdo.",".oorrrrrrrrrdoo.","...oossssssoo...","....ossssSo.....","....osssSSo.....",".....osSSo......","......ooo......."],{"o":"4a1030","R":"f0689c","r":"c8306c","d":"8c1c4c","w":"fff4ec","s":"f4e4c8","S":"d0b890"}),
"pirata":(["................","..........y.....",".........yYy....","........s.y.....",".....ooos.......","...ookkkkoo.....","..okKKkkkkko....","..oKwKkkkkkdo...",".okKKkkkkkkdo...",".okkkkkkkkkdo...",".okkkkkkkkddo...","..okkkkkkddo....","..oddkkdddo.....","...ooddddoo.....",".....oooo......."],{"o":"08080e","k":"2c2c3e","K":"5a5a78","w":"ffffff","d":"181824","s":"c8a060","y":"ff9020","Y":"fff0a0"}),
"magico":(["................","...oooooooooo...","...owwwwwwwwo...","...okwwwwwwwo...","...owwwkkwwwo...","...owwkkkkwwo...","...owkkkkkkwo...","...owkkkkkkwo...","...owwkkkkwwo...","...owwwkkwwwo...","...owwwwwwwwo...","...owwwwwwwko...","...oggggggggo...","...oooooooooo..."],{"o":"1a1430","w":"ffffff","k":"5a4880","g":"d8d8e8"}),
"ninja":(["................",".......o........","......oSo.......","......oSso......",".....oSSso......",".....oSsgo......",".oooooSsgooooo..","oSSSSSo.osssggo.",".osssso.oggggo..","..ooooSsgoooo...",".....oSsgo......",".....osggo......","......osgo......","......ogo.......",".......o........"],{"o":"14101e","S":"ffffff","s":"c4ccdc","g":"7c8498"}),
"fliperama":(["................","................","....cccccccc....","...cCCCCCCCCc...","..cCwwwwwwwwCc..","..cCwwwwwwwwCc..","..cCwwwwwwwwCc..","..cCwwwwwwwwCc..","..cCwwwwwwwwCc..","..cCwwwwwwwwCc..","..cCwwwwwwwwCc..","..cCwwwwwwwwCc..","...cCCCCCCCCc...","....cccccccc...."],{"c":"8c3cf0","C":"40f0e0","w":"ffffff"}),
"teias":(["................",".......v........","...v...w...v....","....w.oooo.w....","....oowwwwoo....","...owwvwwvwwo...","..owvwwwwwwvwo..",".vowwwvwwvwwwov.","..owvwwwwwwvwo..","...owwvwwvwwo...","....oowwwwoo....","....w.oooo.w....","...v...w...v....",".......v........"],{"o":"5a3488","w":"ffffff","v":"c8b0f0"}),
}
for k,(a,P) in SHOT.items():
    p,r=enc16(a,P);lua.append('\t["t_%s"] = { s = 16, p = "%s", r = "%s" },'%(k,p,r))
open("novos_art.txt","w").write("\n".join(lua));open("novos_shiny.txt","w").write("\n".join(pal))
im2=Image.new("RGB",(8*136,136),(74,120,84))
for i,(k,(a,P)) in enumerate(SHOT.items()):
    for y,row in enumerate(a):
        for x,c in enumerate(row):
            if c!=".": im2.paste(tuple(int(P[c][j:j+2],16) for j in(0,2,4)),(i*136+4+x*8,4+y*8,i*136+12+x*8,12+y*8))
o=Image.new("RGB",(8*136,3*136));o.paste(img,(0,0));o.paste(im2,(0,272));o.save("novos_ver.png")
# ---------------- FOLHA
S=Image.new("RGBA",(256,256),(0,0,0,0));H=lambda s:tuple(int(s[i:i+2],16) for i in(0,2,4))+(255,)
OUT=H("120c1c")
import numpy as np
def ol(I,c=OUT):
    a=np.array(I);q=a[...,3]>0;d=q.copy();d[1:]|=q[:-1];d[:-1]|=q[1:];d[:,1:]|=q[:,:-1];d[:,:-1]|=q[:,1:];a[d&~q]=c;return Image.fromarray(a)
def new(w,h): I=Image.new("RGBA",(w,h),(0,0,0,0));return I,ImageDraw.Draw(I)
# navio fantasma
I,d=new(100,84)
for x,h in((26,14),(50,4),(74,14)): d.rectangle((x-1,h,x+1,60),fill=H("6a5a4a"));d.line((x-1,h,x-1,60),fill=H("8c7a64"))
def sail(x0,y0,x1,y1,b):
    d.polygon([(x0,y0),(x1,y0),(x1+b,(y0+y1)//2),(x1,y1),(x0,y1),(x0+b,(y0+y1)//2)],fill=H("9ce8d8"));d.polygon([(x0,y0),(x0+5,y0),(x0+5+b,(y0+y1)//2),(x0+5,y1),(x0,y1),(x0+b,(y0+y1)//2)],fill=H("d4fff4"));d.line((x0,y1,x1,y1),fill=H("4ca898"))
sail(16,18,35,32,4);sail(17,35,37,50,4);sail(39,9,60,26,5);sail(38,30,62,50,5);sail(65,18,83,32,4);sail(65,35,85,50,4)
d.rectangle((47,33,53,38),fill=H("28324a"));d.rectangle((48,39,52,40),fill=H("28324a"));d.point((49,35),fill=H("9ce8d8"));d.point((52,35),fill=H("9ce8d8"));d.line((44,44,56,38),fill=H("28324a"))
d.polygon([(48,2),(48,8),(38,5)],fill=H("28324a"))
d.polygon([(6,50),(14,54),(84,54),(97,44),(93,60),(84,76),(20,76),(10,66)],fill=H("3c5468"))
d.polygon([(6,50),(14,54),(84,54),(97,44),(96,48),(85,58),(14,58),(7,54)],fill=H("6c8ca0"))
d.line((12,64,91,64),fill=H("28384c"));d.line((16,70,88,70),fill=H("28384c"))
for x in(24,38,52,66,80): d.rectangle((x-2,59,x+2,63),fill=H("141c28"));d.rectangle((x-1,60,x+1,62),fill=H("7cffd8"))
I=ol(I,H("101c2c"));S.paste(I,(0,0))
# onda de avalanche
for f in(0,1):
    I,d=new(44,64)
    for y in range(0,64):
        w=30+int(6*math.sin(y*.45+f*2)+3*math.sin(y*1.1+f*3))
        d.line((2,y,w,y),fill=H("b8d4f0"));d.line((w-12,y,w,y),fill=H("e4f2ff"));d.line((w-3,y,w,y),fill=H("ffffff"));d.line((2,y,8+int(3*math.sin(y*.6)),y),fill=H("90b4dc"))
    random.seed(f)
    for _ in range(12):
        x,y=random.randint(32,40),random.randint(2,60);d.rectangle((x,y,x+2,y+2),fill=H("ffffff"))
    S.paste(I,(100+f*44,0))
# teia no chao
I,d=new(72,72);c=35.5
for k in range(8):
    a=k*math.pi/4;d.line((c,c,c+35*math.cos(a),c+35*math.sin(a)),fill=H("ffffff"))
for r in(10,18,26,34):
    pts=[(c+r*math.cos(k*math.pi/4),c+r*math.sin(k*math.pi/4)) for k in range(9)]
    for a,b in zip(pts,pts[1:]):
        m=((a[0]+b[0])/2*.9+c*.1,(a[1]+b[1])/2*.9+c*.1);d.line((*a,*m),fill=H("d8c8f4"));d.line((*m,*b),fill=H("d8c8f4"))
S.paste(I,(0,88))
# cartola
I,d=new(48,42)
d.rectangle((12,4,35,30),fill=H("2a1e3c"));d.rectangle((12,4,16,30),fill=H("5a4880"));d.ellipse((10,0,37,8),fill=H("140c1c"));d.ellipse((12,1,35,6),fill=H("6a3cf0"));d.ellipse((16,2,31,5),fill=H("c0a0ff"))
d.rectangle((12,23,35,28),fill=H("e02c3c"));d.rectangle((12,23,16,28),fill=H("ff7888"));d.ellipse((2,27,45,38),fill=H("2a1e3c"));d.ellipse((4,28,43,34),fill=H("40305c"));d.rectangle((12,24,35,30),fill=H("e02c3c"))
S.paste(ol(I),(72,88))
# cogumelos
for i,s in enumerate((9,13,18)):
    I,d=new(24,24);x0=12-s//2
    d.rectangle((12-s//5-1,20-s//3,12+s//5,22),fill=H("f4e4c8"));d.rectangle((12+s//5,20-s//3,12+s//5,22),fill=H("d0b890"))
    d.pieslice((x0,20-s,x0+s,20+s//3),180,360,fill=H("c8306c"));d.pieslice((x0+1,20-s,x0+s-s//3,20+s//4),180,300,fill=H("f0689c"))
    for dx,dy in((-.22,.45),(.16,.32),(.02,.7)): 
        q=max(1,s//8);xx,yy=int(12+dx*s),int(20-s*dy-s*.05);d.rectangle((xx-q//2,yy-q//2,xx+q//2+1,yy+q//2),fill=H("fff4ec"))
    S.paste(ol(I,H("4a1030")),(124+i*25,88))
# dobrao girando
for f,w in enumerate((10,7,3,7)):
    I,d=new(13,13);d.ellipse((6-w//2,1,6-w//2+w,11),fill=H("e8a828"));
    if w>4: d.ellipse((6-w//2+1,2,6-w//2+w-2,9),fill=H("ffe070"));d.rectangle((5,4,7,8),fill=H("c88418"))
    S.paste(ol(I,H("5a3408")),(124+f*14,114))
# coelho
for f in(0,1):
    I,d=new(20,18);y=-f*2
    d.ellipse((3,8+y+2,14,15+y+2),fill=H("ffffff"));d.ellipse((10,5+y+2,17,12+y+2),fill=H("ffffff"));d.rectangle((11,0+y+3,12,6+y+2),fill=H("ffffff"));d.rectangle((14,0+y+3,15,6+y+2),fill=H("ffffff"));d.point((12,2+y+3),fill=H("ffa8c4"));d.point((15,2+y+3),fill=H("ffa8c4"));d.rectangle((14,7+y+2,15,8+y+2),fill=H("e02c3c"));d.ellipse((1,10+y+2,4,13+y+2),fill=H("d8d8ec"));d.line((5,15+y+2,12,15+y+2),fill=H("d8d8ec"))
    S.paste(ol(I),(124+f*21,128))
# casulo e aranhinha
I,d=new(16,20);d.ellipse((2,2,13,17),fill=H("f0e8ff"));d.arc((2,2,13,17),300,120,fill=H("b89ce8"));
for y in(5,8,11,14): d.line((3,y+1,12,y-1),fill=H("c8b0f0"))
d.rectangle((7,8,8,11),fill=H("ff3c7c"));d.rectangle((6,9,9,10),fill=H("ff3c7c"));S.paste(ol(I,H("3a2460")),(168,128))
for f in(0,1):
    I,d=new(16,12)
    for s in(-1,1):
        for q in range(3):
            d.line((8,6,8+s*(4+q%2+f),2+q*3+f*(q%2)),fill=H("5a3488"));d.line((8+s*(4+q%2+f),2+q*3+f*(q%2),8+s*6,4+q*3),fill=H("5a3488"))
    d.ellipse((4,3,11,9),fill=H("8c5cd8"));d.point((6,6),fill=H("ff3c7c"));d.point((9,6),fill=H("ff3c7c"));S.paste(ol(I),(185+f*17,128))
# corte
for f in range(3):
    I,d=new(48,16)
    for x in range(48):
        t=x/47;w=math.sin(t*math.pi)*(5 if f==1 else 3);y=8+(t-.5)*(t-.5)*-8+2
        if f==0 and x>30: continue
        if f==2 and x<14: continue
        d.line((x,y-w,x,y+w),fill=H("ff4a50"));d.line((x,y-w*.5,x,y+w*.5),fill=H("ffffff"))
    S.paste(I,(f*49,162))
# pipocas
for f in range(3):
    I,d=new(14,12);random.seed(f+3)
    for x,y in((3,4),(7,2),(8,6),(4,7)): d.ellipse((x-2+f%2,y-2,x+3,y+3),fill=H("fffdf0"))
    d.rectangle((5,5,7,6),fill=H("ffd870"));d.point((9,4),fill=H("f0b040"));S.paste(ol(I,H("7a5a24")).rotate(f*90,expand=False),(150+f*15,162))
# barril
I,d=new(17,19);d.rounded_rectangle((2,2,14,16),3,fill=H("a86c3a"));d.line((5,2,5,16),fill=H("c98a4e"));d.line((11,2,11,16),fill=H("7a4a28"))
for y in(5,13): d.line((2,y,14,y),fill=H("5a5a6c"))
d.rectangle((6,7,10,11),fill=H("e02c3c"));S.paste(ol(I),(196,162))
# fumaca
for f in range(3):
    I,d=new(24,24);r=5+f*3
    for a in range(0,360,60): x,y=12+math.cos(math.radians(a))*r*.6,12+math.sin(math.radians(a))*r*.6;q=5-f;d.ellipse((x-q,y-q,x+q,y+q),fill=H(("d8d4ec","a8a4c4","7c7898")[f]))
    S.paste(I,(f*25,182))
S.resize((512,512),0).save("novos_fx.png")
b=Image.new("RGBA",(256,256),(74,120,84,255));b.alpha_composite(S);b.crop((0,0,232,208)).resize((1160,1040),0).save("novos_fxv.png")
print(sum(map(len,lua)),sum(map(len,pal)))
