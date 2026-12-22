import json,re
from PIL import Image
CH="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz!#$%&*+-:;<=>?@^_~()[]{}|,"
D=json.load(open("/home/claude/be-a-slime-vfx/slimes/all.json"))
def dec(k):
    d=D[k]
    if isinstance(d,dict): p,r=d['p'],d['r']
    else: p,r=[x for x in d if isinstance(x,str)][:2]
    p=p.split(","); rows=r.split("/"); im=Image.new("RGBA",(32,32))
    for y,row in enumerate(rows):
        x=0
        for c,n in re.findall(r"([^\d])(\d*)",row):
            n=int(n or 1)
            if c!=".":
                h=p[CH.index(c)]
                for i in range(n):
                    if x+i<32 and y<32: im.putpixel((x+i,y),tuple(int(h[j:j+2],16) for j in(0,2,4))+(255,))
            x+=n
    return im
