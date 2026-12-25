"""r_marco: viñetas 27→36 px. Las fotos originales ya no existen: se limpia la lista vieja de la lámina y se redibuja más grande."""
import sys,asyncio,re,io,base64,glob
sys.path.insert(0,'/home/user/lci-brand-system/plugins/lci-brand/skills/lci-piezas-graficas/assets')
import numpy as np,cv2
from PIL import Image
from playwright.async_api import async_playwright
SP='/tmp/claude-0/s/972431650956/scratchpad/'; ROOT='/home/user/lci-brand-system/feed-2026/'
def ns(fn):
    L=open(fn).read().split('\n'); i=next(j for j,l in enumerate(L) if l.startswith('async def main'))
    src='\n'.join(L[:i]).replace("sys.path.insert(0,'/root/.claude/plugins/synced/d59b7fb3-87ca-4bdc-804b-1f33a38211ca_25d78cb2-7fe1-4243-bbc4-e095148a53fb/lci-brand/skills/lci-piezas-graficas/assets')","")
    g={'__name__':'x'}; exec(src,g); return g
async def main():
    async with async_playwright() as p:
        import _navegador; b=await _navegador.lanzar(p); pg=await b.new_page(viewport={'width':1080,'height':1350})
        async def render(html,path=None,wait=500):
            await pg.set_content(html)
            try: await pg.wait_for_function('window.__lci_listo===true',timeout=6000)
            except Exception: await pg.wait_for_timeout(wait)
            await pg.wait_for_timeout(250)
            if path: await pg.locator('#lienzo').screenshot(path=path)
        for L,fn in (('EN','build_en.py'),('ES','build_es.py')):
            g=ns(fn); M=g['M']; R=g['R']; M.IDIOMA=L.lower()
            stub=lambda *a,**k: R.gradiente('noche',seed=1)
            for nm in ('F','PH','BR','VD'): g[nm]=stub
            R.vidrio=stub; R.tratar=stub
            texts={}; k=None; c=0
            for ln in open(fn).read().split('\n'):
                m=re.match(r"^'([^']+)':\[",ln)
                if m: k=m.group(1); c=0; continue
                if ln.startswith(' lambda:'): c+=1; texts[(k,c)]=ln
            # los lambdas leen F/PH/... del namespace g
            for (key,n),ln in texts.items():
                if 'R.r_marco(' not in ln: continue
                f=g['POSTS'][key][n-1]
                orig=R.r_marco
                try: await render(f())
                except Exception as e: print('SKIP',L,key,n,type(e).__name__); continue
                R_=await pg.evaluate("""()=>{const bx=[...document.querySelectorAll('div')].find(d=>d.style.border&&d.style.border.includes('1.5px')).getBoundingClientRect();return {bb:bx.bottom}}""")
                R.r_marco=lambda *a,**k: orig(*a,lista_fs=27,**k)
                html27=f(); R.r_marco=orig
                await render(html27)
                O=await pg.evaluate("""()=>{const l=document.querySelector('[data-escala]').getBoundingClientRect();return {lx:l.left,ly:l.top,lw:l.width,lh:l.height}}""")
                d=glob.glob(ROOT+f'{L}/*_{key}')
                if not d: print('NOFOLDER',L,key); continue
                path=d[0]+f'/0{n}.jpg'
                im=cv2.imread(path); gr=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32); bl=cv2.GaussianBlur(gr,(0,0),9)
                y1,y2,x1,x2=int(O['ly'])-8,min(int(O['ly']+O['lh'])+34,1212),int(O['lx'])-14,int(O['lx']+O['lw'])+40
                m=np.zeros(gr.shape,np.uint8); sub=(gr-bl)[y1:y2,x1:x2]; m[y1:y2,x1:x2]=((np.abs(sub)>7)|(gr[y1:y2,x1:x2]>150)).astype(np.uint8)*255
                m=cv2.dilate(m,np.ones((9,9),np.uint8)); clean=cv2.inpaint(im,m,7,cv2.INPAINT_TELEA)
                tmp=SP+f'mc_{L}_{key}.png'; cv2.imwrite(tmp,clean)
                buf=io.BytesIO(); Image.open(tmp).convert('RGB').save(buf,'JPEG',quality=95)
                u='data:image/jpeg;base64,'+base64.b64encode(buf.getvalue()).decode()
                FSX=30
                for fs_try in (40,38,36,34,32,30):
                    R.r_marco=lambda *a,fs_try=fs_try,**k: orig(*a,lista_fs=fs_try,**k)
                    await render(f())
                    bot=await pg.evaluate("document.querySelector('[data-escala]').getBoundingClientRect().bottom")
                    if bot<=1150: FSX=fs_try; break
                R.r_marco=orig
                N=await pg.evaluate("""()=>{const l=document.querySelector('[data-escala]').parentElement.getBoundingClientRect();return {lx:l.left,ly:l.top,lh:l.height}}""")
                lst=await pg.evaluate("document.querySelector('[data-escala]').parentElement.outerHTML")
                # la lista nueva se coloca en la misma posición (top = borde inferior del marco)
                body=f'<div style="position:absolute;left:{round(O["lx"]-92)}px;top:{round(R_["bb"])}px;width:{round(1080*.82)}px">{lst}</div>'
                body=body.replace('margin-left:92px','margin-left:92px',1)
                await render(R._doc(body,M.foto(u,None)),SP+f'mcn_{L}_{key}_{n}.png')
                Image.open(SP+f'mcn_{L}_{key}_{n}.png').convert('RGB').save(path,quality=93,subsampling=0)
                print('OK',L,key,n,FSX)
        await b.close()
asyncio.run(main())
