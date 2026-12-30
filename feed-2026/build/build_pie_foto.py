"""Láminas con FOTO + bibliografía cuyas fotos originales ya no existen: se limpia la bibliografía/logo viejos (posición anterior, pegados
a la cápsula) y se redibujan con aire: refs 26 px sobre la cápsula, logo en el lado contrario (tr / br) para no pisar la bibliografía."""
import sys,asyncio,re,io,base64,glob,subprocess
sys.path.insert(0,'/home/user/lci-brand-system/plugins/lci-brand/skills/lci-piezas-graficas/assets')
import numpy as np,cv2
from PIL import Image
from playwright.async_api import async_playwright
SP='/tmp/claude-0/s/972431650956/scratchpad/'; ROOT='/home/user/lci-brand-system/feed-2026/'; REPO='/home/user/lci-brand-system/'
ITEMS=[('E01-vo2max',6,'br'),('E02-antioxidants',6,None),('E03-sleep-regularity',6,None),('P30-social-jetlag',5,'tr'),('P34-grip-strength',1,None),('P39-daily-steps',1,None),('P41-testosterone',1,'tr')]
def ns(fn):
    L=open(fn).read().split('\n'); i=next(j for j,l in enumerate(L) if l.startswith('async def main'))
    src='\n'.join(L[:i]).replace("sys.path.insert(0,'/root/.claude/plugins/synced/d59b7fb3-87ca-4bdc-804b-1f33a38211ca_25d78cb2-7fe1-4243-bbc4-e095148a53fb/lci-brand/skills/lci-piezas-graficas/assets')","")
    g={'__name__':'x'}; exec(src,g); return g
def limpia(im,rects,thr=6):
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32); bl=cv2.GaussianBlur(g,(0,0),9)
    m=np.zeros(g.shape,np.uint8)
    for (x1,y1,x2,y2) in rects:
        x1,y1,x2,y2=max(0,x1),max(0,y1),min(1080,x2),min(1219,y2)
        sub=np.abs(g-bl)[y1:y2,x1:x2]; m[y1:y2,x1:x2]=(sub>thr).astype(np.uint8)*255
    m=cv2.dilate(m,np.ones((9,9),np.uint8)); return cv2.inpaint(im,m,6,cv2.INPAINT_TELEA)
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
            texts={}; k=None; c=0
            for ln in open(fn).read().split('\n'):
                m=re.match(r"^'([^']+)':\[",ln)
                if m: k=m.group(1); c=0; continue
                if ln.startswith(' lambda:'): c+=1; texts[(k,c)]=ln
            for key,n,pos in ITEMS:
                d=glob.glob(ROOT+f'{L}/*_{key}')
                if not d: print('NOFOLDER',L,key); continue
                ln=texts.get((key,n),'')
                try: await render(g['POSTS'][key][n-1]())
                except Exception as e: print('SKIP',L,key,n,e); continue
                refs=await pg.evaluate("(()=>{const r=document.querySelector('[data-rol=ref]');return r?r.innerHTML:null})()")
                if not refs: print('NOREFS',L,key,n); continue
                lm=re.search(r'logo=\("principal","(\w+)","bl"\)',ln); theme=lm.group(1) if lm else None
                rel=d[0].replace(REPO,'')+f'/0{n}.jpg'
                raw=subprocess.run(['git','-C',REPO,'show',f'HEAD~1:{rel}'],capture_output=True).stdout
                im=cv2.imdecode(np.frombuffer(raw,np.uint8),cv2.IMREAD_COLOR)
                # refs VIEJAS: 22 px, bottom 122, ancho completo → medir
                old=R._refs(refs,bottom=122).replace('font-size:26px;line-height:1.32','font-size:22px;line-height:1.35')
                await render(R._doc(old,R.gradiente('noche',seed=1)))
                rr=await pg.evaluate("(()=>{const r=document.querySelector('[data-rol=ref]').getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]})()")
                rects=[(int(rr[0])-10,int(rr[1])-8,int(rr[2])+10,int(rr[3])+6)]
                if theme:
                    await render(R._doc(R._logo('principal',theme,'bl'),R.gradiente('noche',seed=1)))
                    lr=await pg.evaluate("(()=>{const r=document.querySelector('img').getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]})()")
                    rects.append((int(lr[0])-12,int(lr[1])-12,int(lr[2])+12,int(lr[3])+12))
                clean=limpia(im,rects); tmp=SP+f'pf_{L}_{key}.png'; cv2.imwrite(tmp,clean)
                bf=io.BytesIO(); Image.open(tmp).convert('RGB').save(bf,'JPEG',quality=95)
                u='data:image/jpeg;base64,'+base64.b64encode(bf.getvalue()).decode()
                body=''
                if theme and pos=='tr': body+=R._logo('principal',theme,'tr'); right=None
                elif theme and pos=='br':
                    body+=f'<div style="position:absolute;right:108px;top:{round(1350*.74)}px">{M.logo("principal",theme,h=101)}</div>'; right=1080-704
                else: right=None
                body+=R._refs(refs,bottom=156,right=right).replace('font-size:26px;line-height:1.32','font-size:22px;line-height:1.35')
                await render(R._doc(body,M.foto(u,None)),SP+f'pfn_{L}_{key}_{n}.png')
                Image.open(SP+f'pfn_{L}_{key}_{n}.png').convert('RGB').save(ROOT+f'{L}/'+d[0].split('/')[-1]+f'/0{n}.jpg',quality=93,subsampling=0)
                print('OK',L,key,n,theme,pos)
        await b.close()
asyncio.run(main())
