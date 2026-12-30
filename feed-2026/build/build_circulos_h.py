"""Rehace TODAS las láminas de círculos (R20) con el titular jerárquico del repo. P28-3, P36-5, P41-3 · EN+ES."""
import sys,asyncio,re,subprocess
A='/home/user/lci-brand-system/plugins/lci-brand/skills/lci-piezas-graficas/assets'; sys.path.insert(0,A)
import marca as M, recetas_feed as R
from PIL import Image
from playwright.async_api import async_playwright
SP='/tmp/claude-0/s/972431650956/scratchpad/'; ROOT='/home/user/lci-brand-system/feed-2026/'
def grab(fn,pat):
    for l in open(fn):
        if pat in l and 'r_circulos(' in l:
            e=l.strip(); e=e[e.index('R.'):]; e=e.rstrip(',');   # expresión
            return e
def src_p28(L):
    t=open(ROOT+'build/build_p28_fix.py').read(); return t
JOBS=[]
for L,fn,pats in (('EN','build_en.py',[('P28','normal labs'),('P41','A diagnosis')]),('ES','build_es.py',[('P28','todo normal'),('P41','Un diagnóstico')])):
    for k,pat in pats:
        e=grab(ROOT+'build/'+fn,pat); JOBS.append((L,k,e))
DEST={'P36':('11_01-15_P36-apob','05.jpg'),'P28':('03_12-30_P28-just-tired','03.jpg'),'P41':('17_01-27_P41-testosterone','03.jpg')}
async def main():
    async with async_playwright() as p:
        import _navegador; b=await _navegador.lanzar(p); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for L,k,e in JOBS:
            M.IDIOMA=L.lower(); h=eval(e)
            await pg.set_content(h)
            try: await pg.wait_for_function('window.__lci_listo===true',timeout=6000)
            except Exception: await pg.wait_for_timeout(800)
            await pg.wait_for_timeout(250)
            out=SP+f'circ-{k}-{L}.png'; await pg.locator('#lienzo').screenshot(path=out); print('ok',L,k)
        await b.close()
asyncio.run(main())
