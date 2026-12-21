from bosses import *
from PIL import ImageFont
import glob
FT="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FT=FT if glob.glob(FT) else glob.glob("/usr/share/fonts/**/*Bold*.ttf",recursive=True)[0]
f=ImageFont.truetype(FT,32); Z=4; cw,ch=208*Z,182*Z+60
W=Image.new("RGB",(cw*2,ch*2),H("1a1c28")); d=ImageDraw.Draw(W)
for i,(s,t,col) in enumerate(((queen(),"RAINHA DAS LÂMINAS · 5 min","3f5a5e"),(king(),"REI PALADINO · 10 min","5e5a78"),(mage(),"ARQUIMAGO DO VAZIO · 15 min","4a4468"),(metal(),"CAVALEIRO DE METAL · Torre","5c5650"))):
    x0,y0=(i%2)*cw,(i//2)*ch; d.rectangle((x0+8,y0+56,x0+cw-8,y0+ch-8),fill=H(col)); d.text((x0+20,y0+10),t,font=f,fill="white")
    s=s.resize((s.width*Z,s.height*Z),0); x=int(x0+cw/2-s.width/2); g=y0+ch-40; d.ellipse((x+s.width*.14,g-44,x+s.width*.86,g+4),fill=H("20222e")); W.paste(s,(x,g+10-s.height),s)
W.save("bosses_estilo_A.png")
