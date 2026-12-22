exec(open("div.py").read().split("D2={}")[0])
g=shift(228,0.45,-0.2)
# circuitos neon no corpo
for (x,y) in [(9,17),(10,17),(11,17),(11,18),(11,19),(22,16),(22,17),(23,17),(24,17),(24,18),(7,22),(8,22),(8,23),(26,23),(25,23),(25,24)]:
    if g[y][x] and T[y][x] in (K,J,I,L): g[y][x]="3cf0ff"
P={"o":"0a0a14","d":"1c1c2e","m":"2e2e48","l":"4a4a70","c":"3cf0ff","C":"b0faff","w":"e8e8f4","g":"f0c040","G":"a07818","r":"c82030"}
# katana nas costas (cabo pra cima a direita)
sword=["........Co",
       ".......Cwo",
       "......Cwo.",
       ".....Cwo..",
       "....gwo...",
       "..GgGg....",
       "...rr.....",
       "..rr......",
       ".rr.......",
       "o.........."]
draw(g,sword,P,21,0,True)
crest=["c..........c",
       "Cc........cC",
       ".Cc......cC.",
       "..Cc....cC..",
       "...CccccC...",
       "....oCCo...."]
draw(g,crest,P,10,1)
helm=[".......oooooooo.......",
      ".....oollmmmmmmoo.....",
      "....olmmmmmmmmmmdo....",
      "...olmmddddddddmmdo...",
      "..olmdoooooooooodddo..",
      ".oommdoccccccccodmdoo.",
      "oldddoo..........odddo",
      "omdlo..............oldo",
      "odlmo..............omldo",
      "odmo................omdo",
      "odo..................odo",
      ".o....................o"]
draw(g,helm,P,5,7)
# viseira: faixa escura nos olhos com brilho ciano
eyes(g,"3cf0ff","0a0a14","b0faff")
D2={"samurai":g}
exec("def enc(g):"+open("div.py").read().split("def enc(g):")[1].split("art=json")[0])
img=Image.new("RGB",(208,200),(30,32,48))
for y in range(32):
    for x in range(32):
        c=g[y][x]
        if c:
            for dy in range(6):
                for dx in range(6): img.putpixel((4+x*6+dx,4+y*6+dy),tuple(int(c[j:j+2],16) for j in (0,2,4)))
img.save("samurai.png")
json.dump(enc(g),open("samurai.json","w"))
