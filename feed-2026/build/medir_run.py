import sys,asyncio,json
sys.path.insert(0,'/home/user/lci-brand-system/plugins/lci-brand/skills/lci-piezas-graficas/assets')
from playwright.async_api import async_playwright
SL={1:(['¿Con qué sales','de una primera','valoración?'],'Lo que te llevas'),
    2:(['Una lectura','de tu historia.'],'Te explico qué'),
    3:(['Un plan','por escrito.'],'Alimentación'),
    4:(['Exámenes','con propósito.'],'Cada orden'),
    5:(['Tu primera valoración','te espera.'],'Escribe VALORACIÓN')}
async def main():
    js=open('/home/user/lci-brand-system/feed-2026/build/medir_tit.js').read()
    async with async_playwright() as p:
        import _navegador; b=await _navegador.lanzar(p); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for i,(ls,bd) in SL.items():
            h=open(f'/tmp/claude-0/s/972431650956/scratchpad/cr2_03-ene_{i}.html').read()
            if i==1: h=h.replace('¿Con qué sales<br>de una primera','¿Con qué sales</div><div>de una primera')  # solo medir
            await pg.set_content(h); await pg.wait_for_timeout(700)
            print(i, await pg.evaluate('('+js+')(%s,%s,null,null)'%(json.dumps(ls),json.dumps(bd))))
        await b.close()
asyncio.run(main())
