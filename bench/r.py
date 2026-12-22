import json,sys
d=json.load(open('r.json'))['results']
from collections import defaultdict
g=defaultdict(list)
for r in d: g[r['id']].append(r)
rows=[]
for k,v in g.items():
    b=[x['boss']/25 for x in v]
    rows.append((k,max(b),sum(b)/len(b),min(b),[round(x/1000) for x in b]))
rows.sort(key=lambda x:-x[2])
for i,(k,mx,av,mn,l) in enumerate(rows,1):
    print(f"{i:2d} {k:14s} media {av/1000:8.1f}k  melhor {mx/1000:8.1f}k  evos {l}")
