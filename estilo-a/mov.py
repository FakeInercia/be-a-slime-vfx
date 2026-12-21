import math
D=dict(lean=0,dx=0,dy=0,sq=0,sx=1,arm=0,arm2=0,ax=0,ay=0,front=False,fan=0,fr=0,cx=98,foot=124,flare=0,stride=1,shx=0,shy=0,shs=1,ham=True,rot=0,ry=60)
P=dict(D); act=[False]
def pose(**k): P.clear(); P.update(D); P.update(k); act[0]=bool(k)
def glob(x,y):
    if not act[0]: return x,y
    cx,ft=P["cx"],P["foot"]
    y=ft-(ft-y)*(1-P["sq"]); x=cx+(x-cx)*(1+P["sq"]*.5)*P["sx"]
    a=math.radians(P["lean"]); X=x-cx; Y=y-ft; x,y=cx+X*math.cos(a)-Y*math.sin(a),ft+X*math.sin(a)+Y*math.cos(a)
    if P["rot"]:
        a=math.radians(P["rot"]); cy=P["ry"]; X=x-cx; Y=y-cy; x,y=cx+X*math.cos(a)-Y*math.sin(a),cy+X*math.sin(a)+Y*math.cos(a)
    return x+P["dx"],y+P["dy"]
def Gp(f): return lambda x,y:glob(*f(x,y))
def arm(px,py,f,key="arm",ax=1):
    """gira o braco/arma em volta do ombro (px,py)"""
    def g(x,y):
        a=math.radians(P[key]); X=x-px; Y=y-py; x,y=px+X*math.cos(a)-Y*math.sin(a)+P["ax"]*ax,py+X*math.sin(a)+Y*math.cos(a)+P["ay"]*ax
        return f(x,y)
    return g
idf=lambda x,y:(x,y)
def leg(ph,k,hip,foot,amp,lift):
    if ph is None: return Gp(idf)
    a=ph+(math.pi if k else 0); s,co=math.sin(a),math.cos(a); amp*=P["stride"]; lift*=P["stride"]
    def f(x,y):
        w=max(0,min(1,(y-hip)/(foot-hip))); return x+amp*co*w,y-lift*max(0,s)*w
    return Gp(f)
def body(ph,bob,sway): return Gp(idf if ph is None else (lambda x,y:(x+sway*math.cos(ph),y-bob*abs(math.sin(ph)))))
def cape(ph,top,bot,amp):
    if ph is None: return Gp(idf)
    def f(x,y):
        w=max(0,(y-top)/(bot-top)); return x+amp*w*math.sin(ph*1-w*2.2)+w*2+P["flare"]*w,y-2*w*abs(math.sin(ph))-w*1.5*math.sin(ph+x*.1)-abs(P["flare"])*.35*w
    return Gp(f)
def staff(ph): return Gp(idf if ph is None else (lambda x,y:(x+7*math.cos(ph)*P["stride"],y-9*max(0,math.sin(ph))*P["stride"])))
def rock(ph,cx,cy,deg):
    if ph is None: return Gp(idf)
    a=math.radians(deg)*math.cos(ph)*P["stride"]; co,si=math.cos(a),math.sin(a); b=2.5*abs(math.sin(ph))*P["stride"]
    return Gp(lambda x,y:(cx+(x-cx)*co-(y-cy)*si,cy+(x-cx)*si+(y-cy)*co-b))
