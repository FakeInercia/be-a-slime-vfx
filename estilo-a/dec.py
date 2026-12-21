import re
from px import *
CH="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz!#$%&*+-:;<=>?@^_~()[]{}|,"
def dec(line):
    n=int(re.search(r's = (\d+)',line)[1]); p=re.search(r'p = "([^"]*)"',line)[1].split(','); r=re.search(r'r = "([^"]*)"',line)[1]
    im=Image.new("RGBA",(n,n))
    for y,row in enumerate(r.split('/')):
        x=0
        for ch,k in re.findall(r'(\D)(\d*)',row):
            k=int(k or 1)
            if ch!='.':
                for q in range(k): im.putpixel((x+q,y),H(p[CH.index(ch)])+(255,))
            x+=k
    return im
A={}
for l in open('spr.lua'):
    m=re.match(r'\s*(\w+)',l)
    if m and 's = ' in l: A[m[1]]=dec(l)
