"""r_articulo ES sobre FOTO (ya no existe): se reutiliza la lámina actual como fondo (inpaint de la zona ficha+cápsula a baja res.) y se redibuja la ficha con la receta actual (compacta, ≥40 px sobre la cápsula)."""
import sys,asyncio,re,io,base64,glob
sys.path.insert(0,'/home/user/lci-brand-system/plugins/lci-brand/skills/lci-piezas-graficas/assets')
import numpy as np,cv2
from PIL import Image
from playwright.async_api import async_playwright
SP='/tmp/claude-0/s/972431650956/scratchpad/'; ROOT='/home/user/lci-brand-system/feed-2026/'
JOBS=[(k,int(n)) for k,n in (a.split(':') for a in sys.argv[1:])]
def ns(fn):
    L=open(fn).read().split('\n'); i=next(j for j,l in enumerate(L) if l.startswith('async def main'))
    src='\n'.join(L[:i]).replace("sys.path.insert(0,'/root/.claude/plugins/synced/d59b7fb3-87ca-4bdc-804b-1f33a38211ca_25d78cb2-7fe1-4243-bbc4-e095148a53fb/lci-brand/skills/lci-piezas-graficas/assets')","")
    g={'__name__':'x'}; exec(src,g); return g
async def main():
    async with async_playwright() as p:
        import _navegador; b=await _navegador.lanzar(p); pg=await b.new_page(viewport={'width':1080,'height':1350})
        g=ns('build_es.py'); M=g['M']; R=g['R']; M.IDIOMA='es'
        stub=lambda *a,**k: R.gradiente('noche',seed=1)
        for nm in ('F','PH','BR','VD','FXB','GR'): g[nm]=stub
        R.vidrio=stub; R.tratar=stub
        for key,n in JOBS:
            d=glob.glob(ROOT+f'ES/*_{key}')[0]; cur=d+f'/0{n}.jpg'
            im=cv2.imread(cur); H,W=im.shape[:2]
            ys,xs=np.where((im>236).all(axis=2)); 
            sc=8; y1=int(0.20*H)-10; y2=1312; x1=30; x2=W-30
            sm=cv2.resize(im,(W//sc,H//sc),interpolation=cv2.INTER_AREA)
            mk=np.zeros(sm.shape[:2],np.uint8); mk[y1//sc:y2//sc+1,x1//sc:x2//sc+1]=255
            fill=cv2.resize(cv2.inpaint(sm,mk,3,cv2.INPAINT_TELEA),(W,H),interpolation=cv2.INTER_CUBIC)
            m=np.zeros(im.shape[:2],np.float32); m[y1:y2,x1:x2]=1; m=cv2.GaussianBlur(m,(0,0),6)[...,None]
            noise=np.random.RandomState(2).normal(0,2.2,im.shape).astype(np.float32)
            clean=np.clip(im*(1-m)+(fill.astype(np.float32)+noise)*m,0,255).astype(np.uint8)
            tmp=SP+f'af_{key}.png'; cv2.imwrite(tmp,clean)
            bf=io.BytesIO(); Image.open(tmp).convert('RGB').save(bf,'JPEG',quality=95)
            u='data:image/jpeg;base64,'+base64.b64encode(bf.getvalue()).decode()
            ra=R.r_articulo; R._veil=lambda *a,**k:''; R._logo=lambda *a,**k:''
            R.r_articulo=lambda *a,**k: ra(*a,**{**k,'fondo':M.foto(u,None)})
            html=g['POSTS'][key][n-1]()
            R.r_articulo=ra
            await pg.set_content(html)
            try: await pg.wait_for_function('window.__lci_listo===true',timeout=6000)
            except Exception: await pg.wait_for_timeout(800)
            await pg.wait_for_timeout(400)
            out=SP+f'af_{key}_{n}.png'; await pg.locator('#lienzo').screenshot(path=out)
            Image.open(out).convert('RGB').save(cur,quality=93,subsampling=0); print('OK',key,n)
        await b.close()
asyncio.run(main())
