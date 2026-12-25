"""Re-renderiza TODAS las láminas con bibliografía (aire sobre la cápsula, logo sin tocar refs). Las que dependen de fotos que ya no existen se listan aparte."""
import sys,asyncio,re,os,glob
sys.path.insert(0,'/home/user/lci-brand-system/plugins/lci-brand/skills/lci-piezas-graficas/assets')
from PIL import Image
SP='/tmp/claude-0/s/972431650956/scratchpad/'; ROOT='/home/user/lci-brand-system/feed-2026/'
only=None
from playwright.async_api import async_playwright
def ns(fn):
    L=open(fn).read().split('\n'); i=next(j for j,l in enumerate(L) if l.startswith('async def main'))
    src='\n'.join(L[:i]).replace("sys.path.insert(0,'/root/.claude/plugins/synced/d59b7fb3-87ca-4bdc-804b-1f33a38211ca_25d78cb2-7fe1-4243-bbc4-e095148a53fb/lci-brand/skills/lci-piezas-graficas/assets')","")
    g={'__name__':'x'}; exec(src,g); return g
async def main():
    async with async_playwright() as p:
        import _navegador; b=await _navegador.lanzar(p); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for L,fn in (('EN','build_en.py'),('ES','build_es.py')):
            g=ns(fn); M=g['M']; M.IDIOMA=L.lower()
            lines=open(fn).read().split('\n'); texts={}; k=None; c=0
            for ln in lines:
                m=re.match(r"^'([^']+)':\[",ln)
                if m: k=m.group(1); c=0; continue
                if ln.startswith(' lambda:'):
                    c+=1; texts[(k,c)]=ln
            for key,sl in g['POSTS'].items():
                if key=='P41-testosterone': continue
                for n,f in enumerate(sl,1):
                    t=texts.get((key,n),'')
                    if 'refs' not in t and 'R.r_circulos(' not in t: continue
                    try: html=f()
                    except Exception as e: print('SKIP',L,key,n,type(e).__name__); continue
                    await pg.set_content(html)
                    try: await pg.wait_for_function('window.__lci_listo===true',timeout=6000)
                    except Exception: await pg.wait_for_timeout(800)
                    await pg.wait_for_timeout(200)
                    d=glob.glob(ROOT+f'{L}/*_{key}')
                    if not d: print('NOFOLDER',L,key); continue
                    out=d[0]+f'/0{n}.jpg'
                    png=SP+f'refs_{L}_{key}_{n}.png'; await pg.locator('#lienzo').screenshot(path=png)
                    Image.open(png).convert('RGB').save(out,quality=93,subsampling=0); print('OK',L,key,n)
        await b.close()
asyncio.run(main())
