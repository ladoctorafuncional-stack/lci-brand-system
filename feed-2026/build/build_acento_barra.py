import sys,asyncio,re,os
sys.path.insert(0,'/home/user/lci-brand-system/plugins/lci-brand/skills/lci-piezas-graficas/assets')
import marca as M, recetas_feed as R
from playwright.async_api import async_playwright
SP='/tmp/claude-0/s/972431650956/scratchpad/'
ROOT='/home/user/lci-brand-system/feed-2026/'
def collect(fn,L):
    out=[]; key=None; n=0
    for i,line in enumerate(open(fn).read().split('\n'),1):
        m=re.match(r"^'([^']+)':\[",line)
        if m: key=m.group(1); n=0; continue
        if line.startswith(' lambda:'):
            n+=1
            if ('R.r_orbitas(' in line or 'R.r_red(' in line):
                out.append((key,n,line.strip().rstrip(',')))
    return out
async def main():
    async with async_playwright() as p:
        import _navegador; b=await _navegador.lanzar(p); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for L,fn in (('EN','build_en.py'),('ES','build_es.py')):
            for key,n,src in collect(fn,L):
                M.IDIOMA=L.lower()
                if 'FXB(' in src or "F(" in src.replace('R.gradiente','') and 'fondo=F(' in src: continue
                html=eval(src,{'R':R,'M':M})()
                await pg.set_content(html)
                try: await pg.wait_for_function('window.__lci_listo===true',timeout=6000)
                except Exception: await pg.wait_for_timeout(800)
                await pg.wait_for_timeout(250)
                await pg.locator('#lienzo').screenshot(path=SP+f'ab_{L}_{key}_{n}.png'); print(L,key,n)
        await b.close()
asyncio.run(main())
