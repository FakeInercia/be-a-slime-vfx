exec(open("div.py").read().split("D2={}")[0])
g=shift(210,0.12,0.18)
# placas: linhas de juncao cinza escuro no corpo
for (x,y) in [(9,18),(10,18),(11,18),(12,18),(20,18),(21,18),(22,18),(23,18),(16,22),(16,23),(7,24),(25,24)]:
    if g[y][x] and T[y][x] in (K,J,I,L): g[y][x]="7a8090"
# neon ciano nas juntas
for (x,y) in [(13,18),(19,18),(16,24)]:
    if g[y][x] and T[y][x] in (K,J,I,L): g[y][x]="3cf0ff"
P={"o":"0a0a10","k":"1a1a24","m":"2c2c3c","l":"4a4a62","s":"c8ccd8","S":"f4f6fa","g":"8a8fa0","w":"ffffff","b":"3cf0ff","B":"b8faff","r":"5a3a20","R":"8a5a30"}
# katana erguida atras (lamina pra direita em cima)
sword=["..........................SS..",
       "........................SSso..",
       "......................SSso....",
       "....................SSso......",
       "..................SSso........",
       "................SSso..........",
       "..............Sbso............",
       ".............oBBo.............",
       "...........omkmo..............",
       ".........omkmo................",
       ".......omkmo..................",
       "......oko....................."]
draw(g,sword,P,2,0,True)
# chifres curvos prateados + elmo preto
helm=["..So..................oS..",
      ".SSo..................oSS.",
      ".Sso..................osS.",
      "..Sso................osS..",
      "...Sso..............osS...",
      "....Sso....oooo....osS....",
      ".....Ssoooo kkkkoooosS.....".replace(" ",""),
      "......oommkkkkkkkkmmoo....",
      ".....olmmkkkkkkkkkkmmlo...",
      "....olmkkkkkbbkkkkkkmlo...",
      "...olmkkkkkkkkkkkkkkkmlo..",
      "..oommoooooooooooooommoo..",
      ".oggo................oggo.",
      "oggo..................oggo",
      "ogo....................ogo",
      ".o......................o."]
draw(g,helm,P,3,0)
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
img.save("samurai2.png")
json.dump(enc(g),open("samurai2.json","w"))
