import sys,math,random
sys.path.insert(0,'.')
from PIL import Image,ImageDraw
import numpy as np
src=open('rle0.py').read(); src=src[:src.index('return im')+9]; exec(src)
S=Image.new('RGBA',(512,512),(0,0,0,0))
OUT=(34,14,54,255)
def outline(im,c=OUT):
    a=np.array(im);m=a[...,3]>0;d=m.copy();d[1:]|=m[:-1];d[:-1]|=m[1:];d[:,1:]|=m[:,:-1];d[:,:-1]|=m[:,1:]
    a[d&~m]=c;return Image.fromarray(a)
S.paste(Image.open('deusa2.png'),(0,0))
for f in(0,1): S.paste(Image.open(f'merc{f}.png'),(300+f*96,0))
# --- ALTAR com chama roxa (4 quadros)
random.seed(4)
fl=[["....a....","...aa....","...aba...","..abba...","..abcba..",".abccba..",".abcwcba.",".abcwcba.","..abcba.."],
    [".....a...","....aa...","...aba...","...abba..","..abcba..","..abccba.",".abcwcba.",".abcwcba.","..abcba.."],
    ["...a.....","...aa..a.","..aba....","..abbaa..",".abcbba..",".abccba..",".abcwcba.",".abcwcba.","..abcba.."],
    [".a..a....","....aa...","...abba..","..aabba..","..abcba..",".abbccba.",".abcwcba.",".abcwcba.","..abcba.."]]
C={'a':(110,30,190,255),'b':(178,72,255,255),'c':(230,160,255,255),'w':(255,244,255,255)}
for f in range(4):
    im=Image.new('RGBA',(34,44),(0,0,0,0));d=ImageDraw.Draw(im)
    d.rectangle((3,36,30,41),fill=(92,88,116,255));d.rectangle((3,36,30,37),fill=(142,138,168,255))
    d.rectangle((8,24,25,36),fill=(108,104,134,255));d.rectangle((8,24,11,36),fill=(142,138,168,255));d.rectangle((22,24,25,36),fill=(72,68,96,255))
    d.rectangle((5,19,28,24),fill=(124,120,150,255));d.rectangle((5,19,28,20),fill=(170,166,196,255))
    d.line((13,27,16,31),fill=(72,68,96,255));d.line((16,31,14,35),fill=(72,68,96,255))
    k=(215,120,255,255) if f%2 else (178,72,255,255)
    for x,y in ((18,27),(17,28),(19,28),(18,29),(18,30),(17,31),(19,31)): d.point((x,y),fill=k)
    im=outline(im);d=ImageDraw.Draw(im)
    for y,row in enumerate(fl[f]):
        for x,c in enumerate(row):
            if c!='.': d.rectangle((8+x*2,1+y*2,9+x*2,2+y*2),fill=C[c])
    S.paste(im,(300+f*36,88))
# --- anel do chao (branco, o jogo pinta): 80x80
R=Image.new('RGBA',(80,80),(0,0,0,0))
for y in range(80):
    for x in range(80):
        dx,dy=x-39.5,y-39.5;r=math.hypot(dx,dy);t=math.degrees(math.atan2(dy,dx))%360
        if 37<=r<39.6 or (30.5<=r<31.6): R.putpixel((x,y),(255,255,255,255))
        elif 32.5<=r<36 and (t%30)<12 and ((int(t//4)+int(r))%2==0 or 33.4<=r<34.6): R.putpixel((x,y),(255,255,255,220))
        elif r<30.5: R.putpixel((x,y),(255,255,255,40))
S.paste(R,(0,200))
# --- marca da cacada (mira com caveira) 21x21 e seta 13x13
mk=["....rrrr....rrrr....","...................."]
M=Image.new('RGBA',(23,23),(0,0,0,0));d=ImageDraw.Draw(M);red=(255,60,70,255)
for (x,y,sx,sy) in((1,1,1,1),(21,1,-1,1),(1,21,1,-1),(21,21,-1,-1)):
    d.line((x,y,x+5*sx,y),fill=red);d.line((x,y,x,y+5*sy),fill=red);d.line((x+sx,y+sy,x+5*sx,y+sy),fill=red);d.line((x+sx,y+sy,x+sx,y+5*sy),fill=red)
d.rectangle((7,5,15,12),fill=(255,244,230,255));d.rectangle((6,7,16,10),fill=(255,244,230,255));d.rectangle((8,13,14,16),fill=(255,244,230,255))
for x in(8,12): d.rectangle((x,8,x+2,10),fill=(60,10,24,255))
d.point((11,12),fill=(60,10,24,255));d.line((10,14,10,16),fill=(60,10,24,255));d.line((12,14,12,16),fill=(60,10,24,255))
S.paste(outline(M,(60,10,24,255)),(84,200))
A=Image.new('RGBA',(17,17),(0,0,0,0));d=ImageDraw.Draw(A);d.polygon([(2,2),(14,8),(2,14),(5,8)],fill=(255,255,255,255));S.paste(outline(A,(20,20,30,255)),(110,200))
# --- icones das trocas 26x26: vida, moedas, reliquia, tchau
def ic(k):
    I=Image.new('RGBA',(26,26),(0,0,0,0));d=ImageDraw.Draw(I)
    if k==0:
        d.ellipse((3,4,13,14),fill=(240,64,84,255));d.ellipse((12,4,22,14),fill=(240,64,84,255));d.polygon([(3,10),(22,10),(13,22),(12,22)],fill=(240,64,84,255));d.rectangle((6,6,8,8),fill=(255,190,200,255));d.line((13,5,11,10),fill=(90,10,30,255));d.line((11,10,14,13),fill=(90,10,30,255));d.line((14,13,12,18),fill=(90,10,30,255))
    if k==1:
        for x,y in((3,14),(12,14),(7,6)):
            d.ellipse((x,y,x+10,y+8),fill=(255,200,50,255));d.ellipse((x+2,y+1,x+8,y+5),fill=(255,238,150,255));d.arc((x,y,x+10,y+8),10,170,fill=(190,120,20,255))
    if k==2:
        d.polygon([(12,2),(21,9),(13,22),(12,22),(4,9)],fill=(80,200,190,255));d.polygon([(12,2),(8,9),(4,9)],fill=(180,250,240,255));d.polygon([(12,2),(17,9),(21,9)],fill=(120,226,214,255));d.polygon([(8,9),(17,9),(12,22)],fill=(50,150,160,255));d.point((9,6),fill=(255,255,255,255))
    if k==3:
        d.rectangle((6,3,19,22),fill=(122,74,40,255));d.rectangle((8,5,17,22),fill=(168,108,58,255));d.rectangle((8,12,17,13),fill=(122,74,40,255));d.rectangle((15,14,16,15),fill=(255,206,60,255))
    return outline(I)
for k in range(4): S.paste(ic(k),(84+k*28,228))
S.resize((1024,1024),0).save('eventos.png')
b=Image.new('RGBA',S.size,(86,150,86,255));b.alpha_composite(S);b.resize((1024,1024),0).save('v.png')
