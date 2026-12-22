import json,colorsys
exec(open("gen3.py").read().split("FP=")[0])
art=json.load(open("art.json"))
KEEP={"ffffff","1b1b30","ff9db8"}
def hx(c): return tuple(int(c[i:i+2],16)/255 for i in (0,2,4))
def ch(r,g,b): return "%02x%02x%02x"%tuple(round(max(0,min(1,v))*255) for v in (r,g,b))
def shift(pal,fn):
    out=[]
    for c in pal.split(","):
        if c in KEEP: out.append(c); continue
        h,l,s=colorsys.rgb_to_hls(*hx(c)); out.append(ch(*colorsys.hls_to_rgb(*fn(h*360,l,s))))
    return ",".join(out)
specs={
 "lua":lambda h,l,s:((h+125)%360/360 if s>0.15 else h/360,l,s),   # lua rosada (lua de sangue clara)
 "sol":lambda h,l,s:((h+190)%360/360 if s>0.2 else h/360,l,s),            # sol azul (estrela azul)
 "hidra":lambda h,l,s:((h+120)%360/360 if s>0.2 else h/360,l,s),          # hidra roxo-real
}
img=Image.new("RGB",(6*200+8,200),(30,32,48));i=0;res={}
for k,fn in specs.items():
    p,r=art["s_"+k]
    for idx,pal in enumerate([p,shift(p,fn)]):
        g=decode(pal,r)
        for y in range(32):
            for x in range(32):
                c=g[y][x]
                if c:
                    for dy in range(6):
                        for dx in range(6): img.putpixel((4+i*200+x*6+dx,4+y*6+dy),tuple(int(c[j:j+2],16) for j in (0,2,4)))
        i+=1
        if idx==1: res[k]=pal
img.save("div_shiny.png"); json.dump(res,open("shiny_div.json","w"))
