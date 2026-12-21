import math
from PIL import Image, ImageDraw
import numpy as np
def H(c): return tuple(int(c[i:i+2],16) for i in (0,2,4))
class C:
    def __init__(s,w,h=None,oy=0,ox=0): s.oy=oy; s.ox=ox; s.f=lambda x,y:(x,y); s.w=w; s.h=h or w; s.a=np.zeros((s.h,s.w,4),np.uint8)
    def mask(s,pts=None,ell=None):
        m=Image.new("1",(s.w,s.h)); d=ImageDraw.Draw(m)
        if pts: d.polygon([(round(X)+s.ox,round(Y)+s.oy) for X,Y in (s.f(x,y) for x,y in pts)],fill=1,outline=1)
        if ell:
            cx,cy=(ell[0]+ell[2])/2,(ell[1]+ell[3])/2; X,Y=s.f(cx,cy); X=round(X-cx)+s.ox; Y=round(Y-cy); ell=(ell[0]+X,ell[1]+Y,ell[2]+X,ell[3]+Y)
            d.ellipse((ell[0],ell[1]+s.oy,ell[2],ell[3]+s.oy),fill=1)
        return np.array(m)
    def paint(s,m,ramp,out="0d0b18",light=(-.6,-.8),rim=True,bias=0,outline=True,alpha=255,dith=False):
        ys,xs=np.nonzero(m)
        if len(ys)==0: return
        P=np.pad(m,1); 
        def sh(dx,dy): return P[1+dy:1+dy+s.h,1+dx:1+dx+s.w]
        inner=sh(1,0)&sh(-1,0)&sh(0,1)&sh(0,-1)
        if outline:
            ring=(~m)&(sh(1,0)|sh(-1,0)|sh(0,1)|sh(0,-1)); s.a[ring]=H(out)+(255,)
        x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max()
        n=len(ramp)
        for y,x in zip(ys,xs):
            u=((x-x0)/max(1,x1-x0)-.5)*2; v=((y-y0)/max(1,y1-y0)-.5)*2
            k=(u*light[0]+v*light[1])/1.4
            t=(k+1)/2*(n-1)+bias
            if dith and (x+y)%2: t+=.35
            i=int(round(t))
            if rim and outline:
                if not sh(0,-1)[y,x] or not sh(-1,0)[y,x]: i+=1
                if not sh(0,1)[y,x] or not sh(1,0)[y,x]: i-=1
            s.a[y,x]=H(ramp[max(0,min(n-1,i))])+(alpha,)
    def poly(s,pts,ramp,**k): s.paint(s.mask(pts=pts),ramp,**k)
    def ell(s,cx,cy,rx,ry,ramp,**k): s.paint(s.mask(ell=(cx-rx,cy-ry,cx+rx,cy+ry)),ramp,**k)
    def line(s,pts,c,w=1):
        m=Image.new("1",(s.w,s.h)); ImageDraw.Draw(m).line([(X+s.ox,Y+s.oy) for X,Y in (s.f(x,y) for x,y in pts)],fill=1,width=w); s.a[np.array(m)]=H(c)+(255,)
    def px(s,c,*ps):
        for x,y in ps:
            x,y=s.f(x,y); x=round(x)+s.ox; y=round(y)+s.oy
            if 0<=x<s.w and 0<=y<s.h: s.a[y,x]=H(c)+(255,)
    def rows(s,x,y,rows,pal):
        for j,r in enumerate(rows):
            for i,ch in enumerate(r):
                if ch!="." : s.px(pal[ch],(x+i,y+j))
    def img(s): return Image.fromarray(s.a,"RGBA")
def mir(pts,c=96): return [(c-x,y) for x,y in pts]
