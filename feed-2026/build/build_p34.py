"""P34 lám. 1 (foto perdida): limpia cifra+texto+refs viejos y redibuja el bloque más arriba; refs con aire sobre la cápsula."""
import sys,asyncio,re,io,base64,glob,subprocess
sys.path.insert(0,'/home/user/lci-brand-system/plugins/lci-brand/skills/lci-piezas-graficas/assets')
import numpy as np,cv2
from PIL import Image
from playwright.async_api import async_playwright
import marca as M, recetas_feed as R
SP='/tmp/claude-0/s/972431650956/scratchpad/'; ROOT='/home/user/lci-brand-system/feed-2026/'; REPO='/home/user/lci-brand-system/'
TXT={'EN':("5 kg","lower grip strength was linked<br>to 16% higher risk of death<br>from any cause. [1]"),
     'ES':("5 kg","una menor fuerza de prensión se<br>asoció con un 16% más de riesgo<br>de muerte por cualquier causa. [1]")}
REF="[1] Leong DP, Teo KK, Rangarajan S, et al. Lancet. 2015;386(9990):266-73. doi:10.1016/S0140-6736(14)62000-6"
async def main():
    async with async_playwright() as p:
        import _navegador; b=await _navegador.lanzar(p); pg=await b.new_page(viewport={'width':1080,'height':1350})
        async def render(html,path=None):
            await pg.set_content(html)
            try: await pg.wait_for_function('window.__lci_listo===true',timeout=6000)
            except Exception: await pg.wait_for_timeout(600)
            await pg.wait_for_timeout(250)
            if path: await pg.locator('#lienzo').screenshot(path=path)
        for L in ('EN','ES'):
            M.IDIOMA=L.lower(); num,tx=TXT[L]; st=R.gradiente('noche',seed=1)
            d=glob.glob(ROOT+f'{L}/*_P34-grip-strength')[0]; rel=d.replace(REPO,'')+'/01.jpg'
            await render(R.r_dato(num,tx,fondo=st,x=0.07,y=0.55,solo_texto=True))
            bb=await pg.evaluate("(()=>{const r=document.querySelector('#lienzo div div').getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]})()")
            raw=subprocess.run(['git','-C',REPO,'show',f'HEAD~2:{rel}'],capture_output=True).stdout
            im=cv2.imdecode(np.frombuffer(raw,np.uint8),cv2.IMREAD_COLOR)
            g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32); bl=cv2.GaussianBlur(g,(0,0),9); m=np.zeros(g.shape,np.uint8)
            x1,x2=40,1040; y1=int(bb[1])-30; y2=1219
            sub=np.abs(g-bl)[y1:y2,x1:x2]; m[y1:y2,x1:x2]=(((g-bl)[y1:y2,x1:x2]>14)&(g[y1:y2,x1:x2]>150)).astype(np.uint8)*255
            m=cv2.dilate(m,np.ones((13,13),np.uint8)); clean=cv2.inpaint(im,m,6,cv2.INPAINT_TELEA)
            tmp=SP+f'p34c_{L}.png'; cv2.imwrite(tmp,clean)
            bf=io.BytesIO(); Image.open(tmp).convert('RGB').save(bf,'JPEG',quality=95)
            u='data:image/jpeg;base64,'+base64.b64encode(bf.getvalue()).decode()
            await render(R.r_dato(num,tx,fondo=M.foto(u,None),x=0.07,y=(0.455 if L=='EN' else 0.425),refs=REF,solo_texto=True),SP+f'p34n_{L}.png')
            Image.open(SP+f'p34n_{L}.png').convert('RGB').save(d+'/01.jpg',quality=93,subsampling=0); print('OK',L,bb)
        await b.close()
asyncio.run(main())
