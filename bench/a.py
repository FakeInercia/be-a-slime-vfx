import statistics as st
rar=dict(x.split(':') for x in "agua:1 fogo:1 terra:1 areia:1 gelo:2 vento:2 planta:2 bolha:2 abelha:2 raio:3 lava:3 veneno:3 magnetico:3 cristal:4 sombra:4 luz:4 sangue:4 tempestade:5 metal:5 fantasma:5 dragao:5 doce:5 vazio:6 gravidade:6 estelar:6 aurora:6 alien:6 golem:6 musica:6 espelho:6 buraconegro:6 supernova:6 tempo:6 multiverso:6 glitch:8 invocador:8 arcanjo:8 demonio:8 dragaoceleste:8 kraken:8 engenheiro:8 reimago:9 lua:8 sol:8 hidra:8 samurai:8 morte:9".split())
B={l.split()[0]:list(map(float,l.split()[1:])) for l in open('b.txt')}
R=[]
for l in open('h.txt'):
    v=l.strip().split(',');n=v[0];x=[int(i)/5 for i in v[1:]]
    R.append((int(rar[n]),n,*x,*B[n]))
mh=[st.median(r[k] for r in R) for k in range(2,10)]
print('mediana',[round(m) for m in mh])
R.sort(key=lambda r:(r[0],-r[9]))
for r in R: print(r[0],r[1],*[f"{a:.0f}" for a in r[2:]],'| rel horda %.1f %.1f %.1f boss %.1f %.1f ult %.1f %.1f %.1f'%(r[2]/mh[0],r[3]/mh[1],r[4]/mh[2],r[8]/mh[6],r[9]/mh[7],r[5]/mh[3],r[6]/mh[4],r[7]/mh[5]))
for q in range(1,10):
    s=[r for r in R if r[0]==q]
    if s: print(q,len(s),'horda15 %.0f horda30 %.0f boss15 %.0f boss30 %.0f'%tuple(st.median(r[k] for r in s) for k in (3,4,8,9)))
N={1:'Comum',2:'Incomum',3:'Raro',4:'Épico',5:'Lendário',6:'Mítico',8:'Divino',9:'Secreto'}
o=["# Medição dos slimes (22/12/2026, v435)","","Todos com o mesmo nível e itens, 1 estrela, sem maestria, sem evolução e sem talentos. Slime parado. Uma medida de 5 s por número, então diferenças pequenas não contam.","",
"- **5 min:** nível 14, Estilingue. **15 min:** nível 27, + Dado Viscoso e Gosma Gêmea. **30 min:** nível 40, + Leque e Corrente Viscosa. Os níveis são estimativa.",
"- **Horda:** dano real por segundo em 25 inimigos comuns (com a vida daquele minuto) e um boss parado. **Boss:** dano por segundo só no boss, encostado. **Ult:** dano por segundo nos 5 s depois de usar a ult na horda.",
"- **Limites:** o boss sozinho não foi medido aos 5 min. A ult de quem carrega energia ou precisa correr (Samurai, Tempo) sai subestimada.","",
"| Raridade | Slime | Horda 5 | Horda 15 | Horda 30 | Boss 15 | Boss 30 | Ult 15 | Ult 30 |","|---|---|---|---|---|---|---|---|---|"]
for r in R: o.append(f"| {r[0]} | {r[1]} | "+" | ".join(f"{x:.0f}" for x in (r[2],r[3],r[4],r[8],r[9],r[6],r[7]))+" |")
o.append("| - | **mediana** | "+" | ".join(f"{x:.0f}" for x in (mh[0],mh[1],mh[2],mh[6],mh[7],mh[4],mh[5]))+" |")
o+=["","## Erro encontrado","","Golpes corpo a corpo medem a distância até o centro do inimigo antes de atacar, sem contar o tamanho dele (`nearest` com `Elements.reach` no SlimeServer). Bosses são grandes, então o Metal Vivo não ataca um boss sozinho (dano 0). Pela conta, Metal e Sangue também não alcançam o Herói Lendário (tamanho 19). Não corrigido ainda."]
open('/home/claude/be-a-slime-vfx/balanceamento-slimes.md','w').write("\n".join(o)+"\n")
