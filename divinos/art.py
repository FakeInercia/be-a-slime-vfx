import json, re
from PIL import Image
CH = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz!#$%&*+-:;<=>?@^_~()[]{}|,"
def decode(d):
    s=d["s"]; pal=[tuple(int(h[i:i+2],16) for i in (0,2,4)) for h in d["p"].split(",")]
    im=Image.new("RGBA",(s,s),(0,0,0,0)); px=im.load()
    for y,row in enumerate(d["r"].split("/")[:s]):
        x=0
        for ch,n in re.findall(r"([^\d])(\d*)",row):
            n=int(n) if n else 1
            for _ in range(n):
                if ch!="." and x<s: px[x,y]=pal[CH.index(ch)]+(255,)
                x+=1
    return im
def encode(im):
    S=im.width; px=im.load(); cols=[]
    for y in range(S):
        for x in range(S):
            c=px[x,y]
            if c[3]>0 and c[:3] not in cols: cols.append(c[:3])
    assert len(cols)<=len(CH), len(cols)
    rows=[]
    for y in range(S):
        out=[];prev=None;n=0
        for x in range(S+1):
            ch=None if x==S else ("." if px[x,y][3]==0 else CH[cols.index(px[x,y][:3])])
            if ch==prev: n+=1
            else:
                if prev is not None: out.append(prev+(str(n) if n>1 else ""))
                prev,n=ch,1
        rows.append("".join(out))
    return {"s":S,"p":",".join("%02x%02x%02x"%c for c in cols),"r":"/".join(rows)}
