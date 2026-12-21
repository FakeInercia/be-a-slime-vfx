import json,os
from poses import *
import poses,mapas
from mapas import STG,staged,SINGLE,remap,flame,horn,spike,BF,PF,BLK,VI,CRM,G as GM
from px import C
from mov import Gp,idf
CH="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz!#$%&*+-:;<=>?@^_~()[]{}|,"
CR5=["1c0610","4a0c1c","8c1c2c","d03038","ff8068"]; BLU=["081838","103870","1c68b8","40a8f0","b8ecff"]; MAG=["3c0838","a01c90","ff60d8","ffe0f8"]
def deco(adds,maps):
    """forma mais forte: enfeites novos + troca de cores"""
    class X:
        def __enter__(s):
            s.o=C.img
            def im(c): c.f=Gp(idf); adds(c); return remap(s.o(c),maps)
            C.img=im
        def __exit__(s,*a): C.img=s.o
    return X()
n_=[0]
def fl(c,x,y,h,col=None,o="7a1c08"): n_[0]+=1; flame(c,x,y,h+3*math.sin(n_[0]*1.7),*( (col,o) if col else ()))
FORMS={
"boss_king":(king_f,[None,(lambda c:(fl(c,98,-22,16),fl(c,58,26,12),fl(c,146,22,12)),[(RP,CR5)]),
  (lambda c:(fl(c,98,-22,24,BF,"0c2060"),fl(c,80,-8,14,BF,"0c2060"),fl(c,116,-8,14,BF,"0c2060"),fl(c,56,26,18,BF,"0c2060"),fl(c,148,20,18,BF,"0c2060"),horn(c,80,2,-1,20,CRM),horn(c,116,2,1,20,CRM)),[(KS,BLK),(RP,BLU),(FU,["1c1c2c","3c3c54","64648c","9c9cc8","dcdcff"])])]),
"boss_queen":(queen_f,[None,(lambda c:(fl(c,98,-22,16),fl(c,40,38,11),fl(c,156,38,11)),[(DT,CR5)]),
  (lambda c:(fl(c,98,-22,24,PF,"300858"),fl(c,84,-10,14,PF,"300858"),fl(c,112,-10,14,PF,"300858"),fl(c,38,38,16,PF,"300858"),fl(c,158,38,16,PF,"300858"),horn(c,86,6,-1,20,CRM),horn(c,110,6,1,20,CRM)),[(DT,BLK),(G["blade"],["3c1c6c","6c3cb0","b088f0","e8d0ff","ffffff"]),(HA,["1c0838","4c1888","8c38d8","c880ff","f0d8ff"])])]),
"boss_mage":(mage_f,[None,(lambda c:(fl(c,140,-10,12,("a01c90","ff60d8","ffe0f8"),"3c0838"),horn(c,66,10,-1,18,CRM),horn(c,104,4,1,18,CRM)),[(PU,["1c0620","4c1040","8c1c68","d03c98","ff98d0"]),(["0c4a6a","28a8e0","90f0ff","f0ffff"],MAG)]),
  (lambda c:(fl(c,140,-10,18,BF,"0c2060"),fl(c,82,-18,14,BF,"0c2060"),fl(c,104,-32,16,BF,"0c2060"),horn(c,64,10,-1,26,CRM),horn(c,106,4,1,26,CRM),fl(c,54,38,14,BF,"0c2060"),fl(c,114,34,14,BF,"0c2060")),[(PU,BLK),(["6a6884","a4a4bc","dcdce8","ffffff"],["7a1c08","e04010","ff9c30","fff0a0"])])]),
}
def rle(im,smax=None):
    a=np.array(im); ys,xs=np.nonzero(a[...,3]); im=im.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1)); s=max(im.size)+2
    q=Image.new("RGBA",(s,s)); q.paste(im,((s-im.width)//2,s-1-im.height))
    if smax and s>smax: q=q.resize((smax,smax),0); s=smax
    a=np.array(q); rgb=Image.fromarray(a[...,:3]); 
    if len(set(map(tuple,a[a[...,3]>127][:,:3])))>76: rgb=rgb.quantize(74,method=0,dither=0).convert("RGB")
    b=np.array(rgb); pal={}; rows=[]
    for y in range(s):
        row=""; x=0
        while x<s:
            k="." if a[y,x,3]<128 else "%02x%02x%02x"%tuple(b[y,x]); n=1
            while x+n<s and ("." if a[y,x+n,3]<128 else "%02x%02x%02x"%tuple(b[y,x+n]))==k: n+=1
            ch="." if k=="." else CH[pal.setdefault(k,len(pal))]; row+=ch+(str(n) if n>1 else ""); x+=n
        rows.append(row)
    return 's = %d, p = "%s", r = "%s"'%(s,",".join(pal),"/".join(rows))
os.makedirs("sheets",exist_ok=True); META={}; IDLE={}
def boss(key,g):
    order=["anda"]+[k for k in g if k!="anda"]; fr=[]; an={}
    for k in order: an[k]=[len(fr),len(g[k])]; fr+=g[k]
    assert len(fr)<=25,(key,len(fr)); S=Image.new("RGBA",(1024,1024))
    for i,f in enumerate(fr): assert f.size==(204,204),f.size; S.paste(f,((i%5)*204,(i//5)*204))
    S.save(f"sheets/{key}.png"); META[key]=dict(sheet=key,w=204,h=204,cols=5,first=0,an=an); IDLE[key]=rle(g["anda"][0],128)
if __name__=="__main__":
    for k,(fn,st) in FORMS.items():
        for i,e in enumerate(st):
            if e:
                with deco(*e): g=fn()
            else: g=fn()
            boss(f"{k}_{i+1}",g)
    boss("boss_metal_1",lata_f()); boss("boss_metal_2",espada_f(steel,STC,0,0,True)); boss("boss_metal_3",espada_f(black,REDC,0,0,False))
    cells=[]
    for k in STG:
        for i,fn in enumerate(staged(k)): cells.append((f"{k}_{i+1}",fn))
    cells+=list(SINGLE.items()); per=12; W=102;H_=100
    for j,(k,fn) in enumerate(cells):
        sh=j//per; 
        if j%per==0: S=Image.new("RGBA",(1024,1024))
        fr=[fn(TAU*i/4+.0) for i in range(4)]
        for i,f in enumerate(fr):
            a=np.array(f); w=a.copy(); w[...,:3]=255; n=(j%per)*8+i
            S.paste(f,((n%10)*W,(n//10)*H_)); n+=4; S.paste(Image.fromarray(w),((n%10)*W,(n//10)*H_))
        META[k]=dict(sheet=f"inimigos_{sh+1}",w=W,h=H_,cols=10,first=(j%per)*8,an={"anda":[0,4]},white=4); IDLE[k]=rle(fn(None if False else 0.0))
        S.save(f"sheets/inimigos_{sh+1}.png")
    json.dump(dict(meta=META,idle=IDLE),open("sheets/meta.json","w"))
    print(len(cells),sum(map(len,IDLE.values())),max(len(v.split('"')[1].split(",")) for v in IDLE.values())); 
