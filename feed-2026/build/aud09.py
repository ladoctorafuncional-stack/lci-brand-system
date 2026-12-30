import os, sys, asyncio; os.environ['NOMAIN']='1'; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import build_perfil_09ene as B
sys.path.insert(0,B.A); import auditar_pieza as AP
keys=sys.argv[1:] or list(B.SL)
for it in range(5):
    res=asyncio.run(B.render(keys, B.G)); ok=True
    for k in keys:
        AP.MEDIDAS.clear(); f=AP.auditar_html(res[k], B.SC+f'qa{k}.png'); m=list(AP.MEDIDAS.values())[0]
        g=list(B.G[k]); b=m.get('b_renglones_titulo',[]); cc=m.get('c_titulo_parrafo')
        for i,v in enumerate(b):
            if abs(v-23)>.5: g[i]=round(g[i]+23-v); ok=False
        if cc is not None and abs(cc-42)>.5: g[len(b)]=round(g[len(b)]+42-cc); ok=False
        B.G[k]=tuple(g); last=(k,[str(x)[:120] for x in f],m)
        if it==4 or ok: print(k,[str(x)[:120] for x in f],{a:b for a,b in m.items()})
    if ok: break
print(B.G)
