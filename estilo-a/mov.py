import math
idf=lambda x,y:(x,y)
def leg(ph,k,hip,foot,amp,lift):
    if ph is None: return idf
    a=ph+(math.pi if k else 0); s,co=math.sin(a),math.cos(a)
    def f(x,y):
        w=max(0,min(1,(y-hip)/(foot-hip))); return x+amp*co*w,y-lift*max(0,s)*w
    return f
def body(ph,bob,sway): return idf if ph is None else (lambda x,y:(x+sway*math.cos(ph),y-bob*abs(math.sin(ph))))
def cape(ph,top,bot,amp):
    if ph is None: return idf
    def f(x,y):
        w=max(0,(y-top)/(bot-top)); return x+amp*w*math.sin(ph*1-w*2.2)+w*2,y-2*w*abs(math.sin(ph))-w*1.5*math.sin(ph+x*.1)
    return f
def staff(ph): return idf if ph is None else (lambda x,y:(x+7*math.cos(ph),y-9*max(0,math.sin(ph))))
def rock(ph,cx,cy,deg):
    if ph is None: return idf
    a=math.radians(deg)*math.cos(ph); co,si=math.cos(a),math.sin(a); b=2.5*abs(math.sin(ph))
    return lambda x,y:(cx+(x-cx)*co-(y-cy)*si,cy+(x-cx)*si+(y-cy)*co-b)
