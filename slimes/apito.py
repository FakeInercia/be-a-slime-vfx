import numpy as np,wave
R=44100
def save(n,x):
    x=x/np.abs(x).max()*.85
    w=wave.open(n,"wb");w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((x*32767).astype("<i2").tobytes());w.close()
def lp(x,k):
    return np.convolve(x,np.hanning(k)/np.hanning(k).sum(),"same")
rng=np.random.default_rng(3)
def toot(sec):
    t=np.arange(int(sec*R))/R;out=np.zeros_like(t)
    env=np.minimum(1,t/.09)*np.minimum(1,(sec-t)/.28).clip(0)
    bend=1-.05*np.exp(-t/.05)-.05*np.clip((t-(sec-.3))/.3,0,1)
    for f,a in((311,1),(370,.8),(415,.75),(494,.6),(622,.3)):
        ph=2*np.pi*np.cumsum(f*bend*(1+.003*np.sin(2*np.pi*5.2*t+f)))/R
        out+=a*(np.sin(ph)+.35*np.sin(2*ph)+.18*np.sin(3*ph)+.08*np.sin(4*ph))
    n=rng.normal(size=len(t));out+=(lp(n,6)-lp(n,40))*1.6
    return out*env
gap=np.zeros(int(.1*R))
w=np.concatenate([toot(.38),gap,toot(1.15)])
d=int(.13*R);e=np.zeros(len(w)+4*d)
for k in range(5): e[k*d:k*d+len(w)]+=w*(.35**k)
save("apito.wav",e)
# trem passando: batidas de vapor + roda no trilho, cresce e some
L=1.9;t=np.arange(int(L*R))/R;x=np.zeros_like(t);n=rng.normal(size=len(t))
hiss=lp(n,9)-lp(n,120);low=lp(n,260)*9
for k in range(int(L/.105)):
    s=k*.105;dt=t-s;x+=np.where(dt>0,np.exp(-np.clip(dt,0,9)/.035),0)*(hiss*(1.5 if k%4==0 else .9))
    c=np.where(dt>0,np.exp(-np.clip(dt,0,9)/.012),0)*np.sin(2*np.pi*(180 if k%2 else 240)*dt)*.5;x+=c
x+=low*.9;x*=np.exp(-((t-.85)/.55)**2)
save("trem.wav",x)
