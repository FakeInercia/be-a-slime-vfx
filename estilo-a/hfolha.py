import json
from heroi import *
M={}
def sheet(key,g,w,cols):
    S=Image.new("RGBA",(1024,1024)); fr=[]; an={}
    for k,v in g.items(): an[k]=[len(fr),len(v)]; fr+=v
    assert len(fr)<=cols*5,len(fr)
    for i,f in enumerate(fr): assert f.size==(w,204),(k,f.size); S.paste(f,((i%cols)*w,(i//cols)*204))
    S.save(f"sheets/{key}.png"); f=np.array(fr[0]); ys,xs=np.nonzero(f[...,3]); print(key,(xs.min(),ys.min(),xs.max(),ys.max()),w,cols,";".join(f"{a}:{v[0]}:{v[1]}" for a,v in an.items()))
sheet("boss_heroi_1",hero1(),204,5); sheet("boss_heroi_2",hero2(),204,5); sheet("boss_heroi_3",hero3(),256,4)
S=Image.new("RGBA",(1024,1024))
for i,f in enumerate(fx()): S.paste(f,((i%5)*204,(i//5)*204))
for i,p in enumerate(proj()): S.paste(p,(220+i*70,210))
for k in range(4): S.paste(extra(k),(0,420+k*110))
S.save("sheets/heroi_fx.png")
q=Image.new("RGB",(2048,1024),(90,100,114))
for i,k in enumerate(("boss_heroi_3","heroi_fx")): a=Image.open(f"sheets/{k}.png"); q.paste(a,(i*1024,0),a)
q.save("hq.png")
