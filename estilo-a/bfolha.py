from boss import *
from folha import FT,ImageFont,R
from dec import A
f=ImageFont.truetype(FT,30); S=[f1(),f2(),f3()]; Z=4
W=Image.new("RGB",(212*3*Z,190*Z),H("1a1c28")); d=ImageDraw.Draw(W)
for i,(s,t,col) in enumerate(zip(S,["FASE 1 · O HERÓI","FASE 2 · O ESCOLHIDO","FASE 3 · O CORROMPIDO"],["4a5468","5c6494","46385c"])):
    d.rectangle((i*212*Z+8,60,(i+1)*212*Z-8,190*Z-10),fill=H(col)); d.text((i*212*Z+20,12),t,font=f,fill="white")
    s=s.resize((s.width*Z,s.height*Z),0); x=int((i+.5)*212*Z-s.width/2); y=185*Z-s.height
    d.ellipse((x+s.width*.15,185*Z-50,x+s.width*.85,185*Z-8),fill=H("20222e")); W.paste(s,(x,y),s)
W.save("heroi_lendario_3_fases.png")
# entrada
w,h=480,270; random.seed(9); im=Image.new("RGBA",(w,h),H("23502c")+(255,)); d=ImageDraw.Draw(im)
for _ in range(60):
    x,y,r=random.randint(0,w),random.randint(0,h),random.randint(10,40); d.ellipse((x-r,y-r//2,x+r,y+r//2),fill=H(random.choice(["1f4828","285a32"])))
for _ in range(260):
    x,y=random.randint(0,w),random.randint(0,h); d.line((x,y,x+1,y-2),fill=H("3c7c40"))
def ov(fn):
    l=Image.new("RGBA",(w,h)); fn(ImageDraw.Draw(l)); im.alpha_composite(l)
ov(lambda d:d.rectangle((0,0,w,h),fill=(8,8,36,120)))
for a,b,al in((60,120,30),(40,84,36),(22,54,46)): ov(lambda d:d.polygon([(240-a,0),(240+a,0),(240+b,190),(240-b,190)],fill=(255,236,170,al)))
ov(lambda d:d.ellipse((150,162,330,206),fill=(255,236,170,90)))
import PIL.ImageEnhance as E
def put(s,x,y,dk=1):
    ov(lambda d:d.ellipse((x-s.width*.3,y-5,x+s.width*.3,y+4),fill=(0,0,0,120))); s=E.Brightness(s).enhance(dk); l=Image.new("RGBA",(w,h)); l.paste(s,(int(x-s.width/2),int(y-s.height)),s); im.alpha_composite(l)
L=[(240,190,"b")]
for r_ in range(5):
    for k in range(4):
        for sd in(-1,1): L.append((240+sd*(104+r_*6+k*46),100+r_*38,(random.choice([0,0,1,2]),sd)))
random.seed(4)
for a in range(0,360,30):
    x,y=240.,188.
    for q in range(6):
        nx=x+math.cos(math.radians(a+random.randint(-35,35)))*17; ny=y+math.sin(math.radians(a+random.randint(-35,35)))*7
        ov(lambda d:(d.line((x,y,nx,ny),fill=(10,8,20,255),width=4-q//2),d.line((x,y,nx,ny),fill=(255,240,180,255-q*30)))); x,y=nx,ny
for x,y,q in sorted(L,key=lambda v:v[1]):
    if q=="b": put(S[0],x,y); continue
    s=R["A"][q[0]]; s=s.transpose(0) if q[1]<0 else s
    s=s.resize((s.width,int(s.height*.8)),0) # ajoelhados (abaixados)
    put(s,x,y,.62)
sl=A["s_agua"].resize((40,40),0) if False else A["s_agua"]; put(sl,240,252)
B=im.convert("RGB").resize((w*4,h*4),0); d=ImageDraw.Draw(B); d.rectangle((0,0,w*4,70),fill="black"); d.rectangle((0,h*4-0,w*4,h*4),fill="black")
f=ImageFont.truetype(FT,40); t="O HERÓI LENDÁRIO"; d.text((w*2,34),t,font=f,fill=H("f8c848"),anchor="mm"); B.save("heroi_lendario_entrada.png")
