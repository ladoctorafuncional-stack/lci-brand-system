"""r_marco rehecho: interlineado uniforme (sin acentos rozando), viñetas grandes. La foto original ya no existe:
se rellena (inpaint a baja resolución) la zona marco+lista de la lámina anterior y se redibuja el marco completo encima."""
import sys,asyncio,re,io,base64,glob,subprocess
sys.path.insert(0,'/home/user/lci-brand-system/plugins/lci-brand/skills/lci-piezas-graficas/assets')
import numpy as np,cv2
from PIL import Image
from playwright.async_api import async_playwright
SP='/tmp/claude-0/s/972431650956/scratchpad/'; ROOT='/home/user/lci-brand-system/feed-2026/'; REPO='/home/user/lci-brand-system/'
import os
ORIG=os.environ.get('ORIG','HEAD~1')
ONLY=sys.argv[1:]
def ns(fn):
    L=open(fn).read().split('\n'); i=next(j for j,l in enumerate(L) if l.startswith('async def main'))
    src='\n'.join(L[:i]).replace("sys.path.insert(0,'/root/.claude/plugins/synced/d59b7fb3-87ca-4bdc-804b-1f33a38211ca_25d78cb2-7fe1-4243-bbc4-e095148a53fb/lci-brand/skills/lci-piezas-graficas/assets')","")
    g={'__name__':'x'}; exec(src,g); return g
def viejo(html):
    c=[0]
    def rep(m):
        c[0]+=1; return {1:'line-height:.98',2:'line-height:1.0',3:'line-height:1.02'}.get(c[0],m.group(0))
    html=re.sub(r'line-height:1\.07',rep,html,count=3)
    return html.replace('margin-top:6px">','margin-top:18px">',1)
async def main():
    async with async_playwright() as p:
        import _navegador; b=await _navegador.lanzar(p); pg=await b.new_page(viewport={'width':1080,'height':1350})
        async def render(html,path=None):
            await pg.set_content(html)
            try: await pg.wait_for_function('window.__lci_listo===true',timeout=6000)
            except Exception: await pg.wait_for_timeout(600)
            await pg.wait_for_timeout(250)
            if path: await pg.locator('#lienzo').screenshot(path=path)
        BOXJS="(()=>{const bx=[...document.querySelectorAll('div')].find(d=>d.style.border&&d.style.border.includes('1.5px')).getBoundingClientRect();const l=document.querySelector('[data-escala]');const r=l?l.getBoundingClientRect():null;return {bx:[bx.left,bx.top,bx.right,bx.bottom],ls:r?[r.left,r.top,r.right,r.bottom]:null}})()"
        import os
        for L,fn in [x for x in (('EN','build_en.py'),('ES','build_es.py')) if x[0] in os.environ.get('LANGS','EN,ES').split(',')]:
            g=ns(fn); M=g['M']; R=g['R']; M.IDIOMA=L.lower()
            stub=lambda *a,**k: R.gradiente('noche',seed=1)
            for nm in ('F','PH','BR','VD'): g[nm]=stub
            R.vidrio=stub; R.tratar=stub
            texts={}; k=None; c=0
            for ln in open(fn).read().split('\n'):
                m=re.match(r"^'([^']+)':\[",ln)
                if m: k=m.group(1); c=0; continue
                if ln.startswith(' lambda:'): c+=1; texts[(k,c)]=ln
            for (key,n),ln in texts.items():
                if 'R.r_marco(' not in ln or (ONLY and key not in ONLY): continue
                f=g['POSTS'][key][n-1]; orig=R.r_marco
                d=glob.glob(ROOT+f'{L}/*_{key}')
                if not d: continue
                rel=d[0].replace(REPO,'')+f'/0{n}.jpg'
                raw=subprocess.run(['git','-C',REPO,'show',f'{ORIG}:{rel}'],capture_output=True).stdout
                im=cv2.imdecode(np.frombuffer(raw,np.uint8),cv2.IMREAD_COLOR)
                # geometría VIEJA (fs 27) → zona a rellenar
                R.r_marco=lambda *a,**k: orig(*a,lista_fs=27,**k)
                try: await render(viejo(f()))
                except Exception as e: print('SKIP',L,key,n,e); R.r_marco=orig; continue
                R.r_marco=orig
                G=await pg.evaluate(BOXJS)
                x1=int(min(G['bx'][0],G['ls'][0] if G['ls'] else 9e9))-8; y1=int(G['bx'][1])-8
                x2=int(max(G['bx'][2],G['ls'][2] if G['ls'] else 0))+10; y2=min(int(max(G['bx'][3],G['ls'][3] if G['ls'] else 0))+14,1205)
                if key.startswith('E02'): y2=1195
                if key.startswith(('N13','N09','N06')): y2=1195
                sc=8; sm=cv2.resize(im,(im.shape[1]//sc,im.shape[0]//sc),interpolation=cv2.INTER_AREA)
                mk=np.zeros(sm.shape[:2],np.uint8); mk[y1//sc:y2//sc+1,x1//sc:x2//sc+1]=255
                fill=cv2.resize(cv2.inpaint(sm,mk,3,cv2.INPAINT_TELEA),(im.shape[1],im.shape[0]),interpolation=cv2.INTER_CUBIC)
                m=np.zeros(im.shape[:2],np.float32); m[y1:y2,x1:x2]=1; m=cv2.GaussianBlur(m,(0,0),5)[...,None]
                noise=np.random.RandomState(1).normal(0,2.2,im.shape).astype(np.float32)
                clean=np.clip(im*(1-m)+(fill.astype(np.float32)+noise)*m,0,255).astype(np.uint8)
                tmp=SP+f'm2_{L}_{key}.png'; cv2.imwrite(tmp,clean)
                bf=io.BytesIO(); Image.open(tmp).convert('RGB').save(bf,'JPEG',quality=95)
                u='data:image/jpeg;base64,'+base64.b64encode(bf.getvalue()).decode()
                FSX=30
                for fs_try in (40,38,36,34,32,30):
                    R.r_marco=lambda *a,fs_try=fs_try,**k: orig(*a,lista_fs=fs_try,solo_texto=True,**{**k,'fondo':M.foto(u,None)})
                    await render(f())
                    bot=await pg.evaluate("document.querySelector('[data-escala]').getBoundingClientRect().bottom")
                    if bot<=1150: FSX=fs_try; break
                R.r_marco=orig
                await pg.locator('#lienzo').screenshot(path=SP+f'm2n_{L}_{key}_{n}.png')
                Image.open(SP+f'm2n_{L}_{key}_{n}.png').convert('RGB').save(ROOT+f'{L}/'+d[0].split('/')[-1]+f'/0{n}.jpg',quality=93,subsampling=0)
                print('OK',L,key,n,FSX)
        await b.close()
asyncio.run(main())
