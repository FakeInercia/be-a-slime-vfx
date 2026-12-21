from m2 import *; from ini import E
from PIL import ImageFont
FT="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def save(fr,name,ms):
    p=fr[0].quantize(255,method=0); 
    # paleta conjunta
    sheet=Image.new("RGB",(fr[0].width,fr[0].height*3)); [sheet.paste(fr[k*len(fr)//3],(0,k*fr[0].height)) for k in range(3)]; p=sheet.quantize(255,method=0)
    q=[f.quantize(palette=p,dither=0) for f in fr]; q[0].save(name,save_all=True,append_images=q[1:],duration=ms,loop=0,optimize=False)
def grid(cells,cols,cw,ch,Z,n,name,ms,fs=20,bg="56606e"):
    f=ImageFont.truetype(FT,fs); rows=-(-len(cells)//cols); out=[]
    cache=[[fn(2*math.pi*i/n) if m!="tele" else None for i in range(n)] for t,fn,m in cells]
    N_=48 if any(m=="tele" for *_,m in cells) else n
    for i in range(N_):
        W=Image.new("RGB",(cols*cw*Z,rows*(ch*Z+fs+14)),H("1a1c28")); d=ImageDraw.Draw(W)
        for j,(t,fn,m) in enumerate(cells):
            x0=(j%cols)*cw*Z; y0=(j//cols)*(ch*Z+fs+14); d.rectangle((x0+3,y0+fs+12,x0+cw*Z-4,y0+ch*Z+fs+10),fill=H(bg)); d.text((x0+10,y0+5),t,font=f,fill="white")
            # chao andando
            if m=="walk":
                sh=(i*6)%48
                for gx in range(-48,cw*Z+48,48):
                    X=x0+gx+sh
                    if x0+6<X<x0+cw*Z-22: d.line((X,y0+ch*Z+fs-6,X+14,y0+ch*Z+fs-6),fill=H("3c4450"),width=4)
            s=tele(i,w=cw) if m=="tele" else cache[j][i%n]; g=y0+ch*Z+fs-14; s=s.resize((s.width*Z,s.height*Z),0); x=int(x0+cw*Z/2-s.width/2)
            if m!="tele": d.ellipse((x+s.width*.18,g-9*Z//2,x+s.width*.82,g+2*Z),fill=H("2a303a"))
            W.paste(s,(x,g+(2 if m!="tele" else 6)*Z-s.height),s)
        out.append(W)
    save(out,name,ms); return out
if __name__=="__main__":
    a=grid([("RAINHA · desliza, vestido e espadas ondulam",queen2,"glide"),("REI PALADINO · anda usando a marreta",king2,"walk")],2,206,176,3,12,"anim_rainha_rei.gif",80,18)
    b=grid([("ARQUIMAGO · só se move por teleporte",None,"tele")],1,330,196,3,12,"anim_mago.gif",80,20,"4a4468")
    c=grid([("DE LATA · desajeitado",metal,"walk"),("DE AÇO · marcha firme",steel,"walk"),("NEGRO · corpo em chamas",black,"walk")],3,212,190,2,12,"anim_cavaleiro_formas.gif",80,18)
    d=grid([(t,fn,"walk") for t,fn in E],5,98,96,3,8,"anim_inimigos.gif",90,15)
    S=Image.new("RGB",(1290,2000),"black"); y=0
    for f,k in((a,3),(c,2),(b,11),(b,17),(d,3)): im=f[k]; im=im.resize((1290 if im.width>1000 else 990,int(im.height*(1290 if im.width>1000 else 990)/im.width)),0); S.paste(im,(0,y)) if im.width>1000 else S.paste(im.resize((640,int(im.height*640/990))),((k==17)*645,y)); y+=im.height if im.width>1000 else (0 if k==11 else int(im.height*640/990))
    S.crop((0,0,1290,min(y,2000))).save("chk.png")
