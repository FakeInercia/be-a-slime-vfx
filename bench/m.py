import json
from collections import defaultdict
d=json.load(open('r.json'))['results']
rar=dict(x.split('=') for x in "agua=1, fogo=1, terra=1, areia=1, gelo=2, vento=2, planta=2, bolha=2, raio=3, lava=3, veneno=3, magnetico=3, cristal=4, sombra=4, luz=4, sangue=4, tempestade=5, metal=5, fantasma=5, dragao=5, vazio=6, gravidade=6, estelar=6, aurora=6, alien=6, espelho=7, buraconegro=7, supernova=7, tempo=7, multiverso=7, glitch=8, invocador=8, arcanjo=8, demonio=8, dragaoceleste=8, kraken=8, engenheiro=8, reimago=9, morte=9".split(', '))
g=defaultdict(list)
for r in d: g[r['id']].append(r['boss']/25)
out={}
for k,v in g.items():
    avg=sum(v)/len(v); t=18000*(1+0.1*(int(rar[k])-1))
    m=max(0.25,min(4,t/avg))
    if k in('lava','bolha','morte'): m=1
    out[k]=round(m,2)
print(json.dumps(out))
