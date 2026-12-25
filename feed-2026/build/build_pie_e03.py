"""E03 lám. 6 (foto original perdida): se limpia bloque de texto + bibliografía y se redibuja el bloque 72 px más arriba, con la bibliografía bajo él y aire sobre la cápsula."""
import sys,asyncio,re,io,base64,glob,subprocess
sys.path.insert(0,'/home/user/lci-brand-system/plugins/lci-brand/skills/lci-piezas-graficas/assets')
import numpy as np,cv2
from PIL import Image
from playwright.async_api import async_playwright
SP='/tmp/claude-0/s/972431650956/scratchpad/'; ROOT='/home/user/lci-brand-system/feed-2026/'; REPO='/home/user/lci-brand-system/'
def ns(fn):
    L=open(fn).read().split('\n'); i=next(j for j,l in enumerate(L) if l.startswith('async def main'))
    src='\n'.join(L[:i]).replace("sys.path.insert(0,'/root/.claude/plugins/synced/d59b7fb3-87ca-4bdc-804b-1f33a38211ca_25d78cb2-7fe1-4243-bbc4-e095148a53fb/lci-brand/skills/lci-piezas-graficas/assets')","")
    g={'__name__':'x'}; exec(src,g); return g
JS_BLOCK="(()=>{const el=[...document.querySelectorAll('#lienzo div')].find(d=>d.style.position=='absolute'&&d.style.bottom&&d.style.textAlign);const r=el.getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]})()"
async def main():
    async with async_playwright() as p:
        import _navegador; b=await _navegador.lanzar(p); pg=await b.new_page(viewport={'width':1080,'height':1350})
        async def render(html,path=None):
            await pg.set_content(html)
            try: await pg.wait_for_function('window.__lci_listo===true',timeout=6000)
            except Exception: await pg.wait_for_timeout(600)
            await pg.wait_for_timeout(250)
            if path: await pg.locator('#lienzo').screenshot(path=path)
        for L,fn in (('EN','build_en.py'),('ES','build_es.py')):
            g=ns(fn); M=g['M']; R=g['R']; M.IDIOMA=L.lower()
            stub=lambda *a,**k: R.gradiente('noche',seed=1)
            for nm in ('F','PH','BR','VD'): g[nm]=stub
            R.vidrio=stub; R.tratar=stub
            key,n='E03-sleep-regularity',6
            d=glob.glob(ROOT+f'{L}/*_{key}')[0]; f=g['POSTS'][key][n-1]
            R_orig=R.r_poster
            await render(f())
            refs=await pg.evaluate("document.querySelector('[data-rol=ref]').innerHTML")
            bb0=await pg.evaluate(JS_BLOCK)
            rr=await pg.evaluate("(()=>{const r=document.querySelector('[data-rol=ref]').getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]})()")
            # refs viejas (22 px, bottom 122)
            old=R._refs(refs,bottom=122).replace('font-size:26px;line-height:1.32','font-size:22px;line-height:1.35')
            await render(R._doc(old,R.gradiente('noche',seed=1)))
            rr=await pg.evaluate("(()=>{const r=document.querySelector('[data-rol=ref]').getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]})()")
            rel=d.replace(REPO,'')+f'/0{n}.jpg'
            raw=subprocess.run(['git','-C',REPO,'show',f'HEAD~1:{rel}'],capture_output=True).stdout
            im=cv2.imdecode(np.frombuffer(raw,np.uint8),cv2.IMREAD_COLOR)
            gr=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32); bl=cv2.GaussianBlur(gr,(0,0),9)
            m=np.zeros(gr.shape,np.uint8)
            for (x1,y1,x2,y2) in [(int(bb0[0])-14,int(bb0[1])-14,int(bb0[2])+14,int(bb0[3])+10),(90,min(int(bb0[3]),int(rr[1]))-20,990,1219)]:
                y2=min(y2,1219); sub=np.abs(gr-bl)[y1:y2,x1:x2]; m[y1:y2,x1:x2]=(sub>(2 if y1>1100 else 5)).astype(np.uint8)*255
            m=cv2.dilate(m,np.ones((9,9),np.uint8)); clean=cv2.inpaint(im,m,6,cv2.INPAINT_TELEA)
            tmp=SP+f'e03c_{L}.png'; cv2.imwrite(tmp,clean)
            bf=io.BytesIO(); Image.open(tmp).convert('RGB').save(bf,'JPEG',quality=95)
            u='data:image/jpeg;base64,'+base64.b64encode(bf.getvalue()).decode()
            R.r_poster=lambda *a,**k: R_orig(*a,**{**k,'sube':116})
            await render(g['POSTS'][key][n-1]())
            R.r_poster=R_orig
            # quitar todo salvo el bloque; fondo = lámina limpia; refs nuevas
            await pg.evaluate("""([u,h])=>{const lz=document.querySelector('#lienzo');
              const blk=[...lz.querySelectorAll('div')].find(d=>d.style.position=='absolute'&&d.style.bottom&&d.style.textAlign);
              [...lz.children].forEach(c=>{if(c!==blk&&!c.contains(blk)&&!blk.contains(c))c.remove();});
              lz.style.backgroundImage='url('+u+')';lz.style.backgroundSize='cover';}""",[u,R._refs(refs,bottom=156).replace('font-size:26px;line-height:1.32','font-size:22px;line-height:1.35')])
            await pg.wait_for_timeout(300)
            await pg.locator('#lienzo').screenshot(path=SP+f'e03n_{L}.png')
            Image.open(SP+f'e03n_{L}.png').convert('RGB').save(d+f'/0{n}.jpg',quality=93,subsampling=0); print('OK',L)
        await b.close()
asyncio.run(main())
