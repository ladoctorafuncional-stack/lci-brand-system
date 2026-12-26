"""Rehace en ES todas las láminas que NO dependen de fotos perdidas, con las recetas actuales. Salida: scratch/esall/. No toca el repo."""
import sys,asyncio,re,glob
sys.path.insert(0,'/home/user/lci-brand-system/plugins/lci-brand/skills/lci-piezas-graficas/assets')
from PIL import Image, ImageChops
import numpy as np
SP='/tmp/claude-0/s/972431650956/scratchpad/'; ROOT='/home/user/lci-brand-system/feed-2026/'
from playwright.async_api import async_playwright
def ns(fn):
    L=open(fn).read().split('\n'); i=next(j for j,l in enumerate(L) if l.startswith('async def main'))
    src='\n'.join(L[:i]).replace("sys.path.insert(0,'/root/.claude/plugins/synced/d59b7fb3-87ca-4bdc-804b-1f33a38211ca_25d78cb2-7fe1-4243-bbc4-e095148a53fb/lci-brand/skills/lci-piezas-graficas/assets')","pass")
    g={'__name__':'x'}; exec(src,g); return g
SKIP_KEYS={'P41-testosterone'}
async def main():
    async with async_playwright() as p:
        import _navegador; b=await _navegador.lanzar(p); pg=await b.new_page(viewport={'width':1080,'height':1350})
        g=ns('build_es.py'); M=g['M']; M.IDIOMA='es'
        for key,sl in g['POSTS'].items():
            if key in SKIP_KEYS: continue
            d=glob.glob(ROOT+f'ES/*_{key}')
            if not d: continue
            for n,f in enumerate(sl,1):
                try: html=f()
                except Exception as e: print('PHOTO',key,n); continue
                await pg.set_content(html)
                try: await pg.wait_for_function('window.__lci_listo===true',timeout=6000)
                except Exception: await pg.wait_for_timeout(800)
                await pg.wait_for_timeout(300)
                out=SP+f'esall/{key}_{n}.png'; await pg.locator('#lienzo').screenshot(path=out)
                cur=d[0]+f'/0{n}.jpg'
                try: a=np.asarray(Image.open(out).convert('RGB').resize((270,338))).astype(float); c=np.asarray(Image.open(cur).convert('RGB').resize((270,338))).astype(float); df=abs(a-c).mean()
                except Exception: df=-1
                print('OK',key,n,round(df,2))
        await b.close()
asyncio.run(main())
