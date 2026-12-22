exec(open("div.py").read().split("D2={}")[0])
g=shift(215,0.12,0.2)
for (x,y) in [(8,19),(9,19),(10,19),(11,19),(21,19),(22,19),(23,19),(24,19),(16,27),(16,28),(6,25),(26,25)]:
    if g[y][x] and T[y][x] in (K,J,I,L): g[y][x]="7a8090"
for (x,y) in [(12,19),(20,19),(16,29)]:
    if g[y][x] and T[y][x] in (K,J,I,L): g[y][x]="3cf0ff"
P={"o":"0a0a10","k":"1a1a24","m":"2c2c3c","l":"4a4a62","s":"b8bccb","S":"f4f6fa","g":"8a8fa0","b":"3cf0ff","B":"b8faff","r":"6a4426","R":"9a6a3a","f":"ff8a20"}
top=[
"..............................So",
"..........................SSSSso",
"..oo..................SSSSssoo..",
".oSSo..........RRSSSSssoo.......",
".oSso........omSSsooo.....oo....",
"..oSso......omkoo........oSSo...",
"...oSso....omko.........oSso....",
"....oSsooooooooooo....ooSso.....",
".....oSsmmkkkkkkkkoooosSso......",
"......olmkkkkbbkkkkkkmlso.......",
".....olmkkkkkkkkkkkkkkmlo.......",
"....olmmkkkkkkkkkkkkkkmmlo......",
"...oommoooooooooooooooommoo.....",
"..oggo..................oggo....",
".oggo....................oggo...",
".ogo......................ogo...",
"..o........................o...."]
draw(g,top,P,1,0)
pad=["..ooooo",
     ".oSSSgo",
     "oSssggo",
     "ogggggo",
     "oSSSsgo",
     "ossgggo",
     "ogggggo",
     ".ooooo."]
draw(g,pad,P,0,14); draw(g,[r[::-1] for r in pad],P,25,14)
for x in range(9,24):
    if g[27][x] and T[27][x] in (K,J,I,L): g[27][x]="3cf0ff" if x%3 else "b8faff"
# viseira escura (mascara) nos olhos com brilho laranja
for y in range(19,24):
    for x in range(7,26):
        if g[y][x] and T[y][x] in (K,J,I,L) and y in (20,21,22,23): pass
eyes(g,"ff8a20","0a0a10","ffd040")
D2={"samurai":g}
exec("def enc(g):"+open("div.py").read().split("def enc(g):")[1].split("art=json")[0])
img=Image.new("RGB",(208,200),(30,32,48))
for y in range(32):
    for x in range(32):
        c=g[y][x]
        if c:
            for dy in range(6):
                for dx in range(6): img.putpixel((4+x*6+dx,4+y*6+dy),tuple(int(c[j:j+2],16) for j in (0,2,4)))
img.save("samurai3.png")
json.dump(enc(g),open("samurai3.json","w"))
