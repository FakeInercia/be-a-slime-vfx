exec(open("gen3.py").read().split("order=[")[0])
def eyes(g,iris,dark,glow=None):
    for y in range(20,27):
        for x in range(6,26):
            if g[y][x]=="1b1b30":
                g[y][x]= dark if y<=21 else iris
    if glow:
        for y in range(20,27):
            for x in range(6,26):
                if g[y][x]==iris and y==24: g[y][x]=glow
def aura(g,col):
    occ=[[g[y][x] is not None for x in range(32)] for y in range(32)]
    for y in range(32):
        for x in range(32):
            if occ[y][x]: continue
            d=min((max(abs(x-a),abs(y-b)) for b in range(max(0,y-2),min(32,y+3)) for a in range(max(0,x-2),min(32,x+3)) if occ[b][a]),default=9)
            if d==2 and (x+y)%2==0: g[y][x]=col
def mirror(art): return [r[::-1] for r in art]
D2={}
# ================= LUA =================
g=shift(232,0.6,-0.1)
B=[(x,y) for y in range(13,20) for x in range(32) if g[y][x] and T[y][x] in (K,J)]
for (x,y) in [(10,15),(19,14),(23,17),(7,18),(14,17)]:
    if g[y][x] and T[y][x] in (K,J,I): g[y][x]="e8ecff"
Lp={"o":"4a3a7a","y":"fff4c8","Y":"e6cf7a","s":"b8a868","w":"ffffff"}
moon=[".....oooooo.....",
      "...ooyyyyyyoo...",
      "..oyyyYYYYyyyo..",
      ".oyyYYsoooYYyyo.",
      ".oyYYso...ooYyo.",
      "oyyYso.......oo.",
      "oyYso...........",
      "oyYso...........",
      "oyyYso.......oo.",
      ".oyYYso...ooYyo.",
      ".oyyYYsoooYYyyo.",
      "..oyyyYYYYyyyo..",
      "...ooyyyyyyoo..."]
draw(g,[r for r in moon],Lp,8,0,True)
star=["..w..",".wyw.","wyYyw",".wyw.","..w.."]
draw(g,star,{"w":"c8c8ff","y":"ffffff","Y":"fff4c8"},1,3); draw(g,star,{"w":"c8c8ff","y":"ffffff","Y":"fff4c8"},26,7)
draw(g,[".w.","wyw",".w."],{"w":"c8c8ff","y":"ffffff"},25,1); draw(g,[".w.","wyw",".w."],{"w":"c8c8ff","y":"ffffff"},3,11)
eyes(g,"cfe0ff","2a2a5a","ffffff")

D2["lua"]=g
# ================= SOL =================
g=shift(38,1.15,0.04)
Sp={"o":"8a2a06","r":"ff7a10","y":"ffc030","Y":"fff070","w":"fffbd8"}
crown=["...........oo...........",
       "...o......oYYo......o...",
       "...oo....oYwwYo....oo...",
       "...oYo...oYwwYo...oYo...",
       "o..oYyo..oyYYyo..oyYo..o",
       "oo..oYyo.oyYYyo.oyYo..oo",
       ".oro.oyro.oyyo.oryo.oro.",
       ".oyro.oyro.oo.oryo.oryo.",
       "..oyro.oyro..oryo.oryo..",
       "..oyYyo.or....ro.oyYyo..",
       "...oyYyo........oyYyo...",
       "....oyyo........oyyo....",
       ".....oo..........oo....."]
draw(g,crown,Sp,4,0,True)
side=["..oo..","oyYyo.","oYwYro","oyYyo.","..oo.."]
draw(g,side,Sp,0,13,True); draw(g,mirror(side),Sp,26,13,True)
draw(g,["..o..",".oYo.","oYwYo",".oYo.","..o.."],Sp,14,11)
eyes(g,"ff8a10","5a1a00","ffe060")

D2["sol"]=g
# ================= HIDRA =================
g=shift(160,0.8,-0.06)
for y in range(14,19):
    for x in range(32):
        if g[y][x] and T[y][x]==K and (x+y)%3==0: g[y][x]=tone(160,0.42,0.45)
Hp={"o":"0c2a22","d":"1e6a50","b":"2f8f6a","l":"5fd0a0","L":"b0f4d8","y":"ffe03c","Y":"fff8b0","r":"e83040","w":"ffffff","h":"d8c890"}
head=["..h......h..",
      "..oh....ho..",
      "..oooooooo..",
      ".olLlllllldo",
      "oLllllllllbo",
      "olyYllllYybo",
      "olyollllyobo",
      "olllllllllbo",
      ".olwlllwlbo.",
      "..orrrrrro..",
      "...oooooo...",
      "....obbo....",
      "....obbo....",
      "....odbo...."]
draw(g,head,Hp,10,0,True)
sideL=["..h..h....",
       "..oho.....",
       ".oooooo...",
       "oLlllldo..",
       "olyYlllbo.",
       "olyollbbo.",
       "olllllbbo.",
       ".olwlbbo..",
       "..orrbo...",
       "...oobo...",
       "....obo...",
       "....obbo..",
       ".....obbo.",
       "......obbo",
       ".......obo"]
draw(g,sideL,Hp,0,3,True); draw(g,mirror(sideL),Hp,22,3,True)
eyes(g,"ffd23c","1a3a10","fff8b0")

D2["hidra"]=g
SC=6
img=Image.new("RGB",(3*200+8,200),(30,32,48))
for i,k in enumerate(["lua","sol","hidra"]):
    g=D2[k]
    for y in range(32):
        for x in range(32):
            c=g[y][x]
            if c:
                for dy in range(SC):
                    for dx in range(SC): img.putpixel((4+i*200+x*SC+dx,4+y*SC+dy),tuple(int(c[j:j+2],16) for j in (0,2,4)))
img.save("div.png")
def enc(g):
    pal=[];rows=[]
    for row in g:
        out="";i=0
        while i<32:
            c=row[i];j=i
            while j<32 and row[j]==c: j+=1
            if c is None: k="."
            else:
                if c not in pal: pal.append(c)
                k=CH[pal.index(c)]
            n=j-i; out+=k+(str(n) if n>1 else ""); i=j
        rows.append(out)
    return ",".join(pal),"/".join(rows)

art=json.load(open("art.json"))
for k in D2: art["s_"+k]=enc(D2[k]) if 'enc' in dir() else None
json.dump(art,open("art.json","w"))
