exec(open("gen3.py").read().split("FP=")[0])
def enc(art,pal,S):
    art=art+["."*S]*(S-len(art))
    g=[[None if c=="." else pal[c] for c in r.ljust(S,".")] for r in art]
    P=[];rows=[]
    for row in g:
        out="";i=0
        while i<S:
            c=row[i];j=i
            while j<S and row[j]==c:j+=1
            if c is None:k="."
            else:
                if c not in P:P.append(c)
                k=CH[P.index(c)]
            out+=k+(str(j-i) if j-i>1 else "");i=j
        rows.append(out)
    return '{ s = %d, p = "%s", r = "%s" }'%(S,",".join(P),"/".join(rows))
out={}
# bala de goma (urso de goma rosa)
out["t_doce"]=enc(["................","................","....oo....oo....","...opPo..oPpo...","...oppooooppo...","....oppppppo....","...opwppppwpo...","...opkppppkpo...","...oppppppppo...","....oppPPppo....","...oppppppppo...","...opppppppo....","....oppo.oppo...","....ooo...ooo...","................","................"],{"o":"7a1e46","p":"f45a9a","P":"ffb0d4","w":"ffffff","k":"3a0a20"},16)
for nome,(c1,c2) in {"vermelho":("e8283c","ff9aa0"),"azul":("2a7ae8","9ad0ff"),"verde":("2aa84a","9af0a8")}.items():
    out["fx_doce_"+nome]=enc(["................","................","................","................","................","..o..........o..",".oco.oooooo.oco.","ocCooccCCccoocCo","oCcocCwcccccocco","ocCoccccCccooCco",".oco.oooooo.oco.","..o..........o..","................","................","................","................"],{"o":"2a1020","c":c1,"C":c2,"w":"ffffff"},16)
out["fx_casadoce"]=enc(["........................","...........oo...........","..........ocCo..........","........oocwwCoo........","......oocwwwwwCCoo......","....oocwwwwwwwwwCCoo....","...ocwwwwwwwwwwwwwwCo...","..oPPpPPpPPpPPpPPpPPpo..","..oppppppppppppppppppo..","...obbbbbbbbbbbbbbbbo...","...obrrbbbbbbbbbbrrbo...","...obrwbbbboobbbbwrbo...","...obrrbbbokkobbbrrbo...","...obbbbbbokkobbbbbbo...","...obgbgbgokkogbgbgbo...","...oooooooooooooooooo...","........................"],{"o":"4a1e14","c":"f4f0e8","C":"d8c8b8","w":"fffaf4","P":"ff7ab8","p":"f45a9a","b":"b8753a","r":"e8283c","g":"78e678","k":"3a1a0a"},24)
for k,v in out.items(): print('\t["%s"] = %s,'%(k,v))
