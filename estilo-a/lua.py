import json,numpy as np
from PIL import Image
from collections import Counter
import colorsys
ID={"boss_king_1":78344462332283,"boss_king_2":106441819398034,"boss_king_3":118123785993568,"boss_queen_1":122034802282209,"boss_queen_2":116716428524519,"boss_queen_3":124489053861087,"boss_mage_1":129991765523741,"boss_mage_2":101886486942812,"boss_mage_3":131151312402333,"boss_metal_1":133506397969620,"boss_metal_2":85962370866559,"boss_metal_3":100648878251343,"inimigos_1":111965205841206,"inimigos_2":94826794637687,"inimigos_3":121827321750122,"inimigos_4":103537778855204}
M=json.load(open("sheets/meta.json"))["meta"]; out=[]
S={k:Image.open(f"sheets/{k}.png") for k in ID}
for k,m in M.items():
    n=m["first"]; x=(n%m["cols"])*m["w"]; y=(n//m["cols"])*m["h"]; f=np.array(S[m["sheet"]].crop((x,y,x+m["w"],y+m["h"]))); ys,xs=np.nonzero(f[...,3]); s=max(xs.max()-xs.min(),ys.max()-ys.min())+3; cx=(xs.max()+xs.min())//2; bx=min(max(0,cx-s//2),m["w"]-s) if s<=m["w"] else 0; by=max(0,ys.max()+2-s)
    c=Counter(map(tuple,f[f[...,3]>0][:,:3].tolist())); L=[]
    for (r,g,b),_ in c.most_common():
        h,sa,v=colorsys.rgb_to_hsv(r/255,g/255,b/255)
        if v>.35 and (sa>.25 or v>.8): L.append("%02x%02x%02x"%(r,g,b))
        if len(L)==4: break
    out.append(f'{k}|{m["sheet"]}|{m["first"]}|{bx},{by},{min(s,m["w"])}|{",".join(L)}|'+(";".join(f"{a}:{v[0]}:{v[1]}" for a,v in m["an"].items()) if "white" not in m else ""))
print("\n".join(out)); print({k:v for k,v in ID.items()})
