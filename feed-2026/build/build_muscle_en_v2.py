import sys,asyncio,base64,cv2,numpy as np
sys.path.insert(0,'/home/user/lci-brand-system/plugins/lci-brand/skills/lci-piezas-graficas/assets')
import marca as M, recetas_feed as R
from playwright.async_api import async_playwright
SP='/tmp/claude-0/s/972431650956/scratchpad/'
src='/home/user/lci-brand-system/feed-2026/EN/12_01-17_PAOLA-muscle-cells-timeline/01.jpg'
import subprocess,os
if not os.path.exists(SP+'mc_en_orig.jpg'): subprocess.run(['git','-C','/home/user/lci-brand-system','show','1c65bb3~1:feed-2026/EN/12_01-17_PAOLA-muscle-cells-timeline/01.jpg'],stdout=open(SP+'mc_en_orig.jpg','wb'))
im=cv2.imread(src); L=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32); bl=cv2.GaussianBlur(L,(0,0),12)
m=np.zeros(L.shape,np.uint8); y1,y2,x1,x2=740,1100,225,720
m[y1:y2,x1:x2]=(((L-bl)>14)[y1:y2,x1:x2]*255)
for (a,b,c,d) in ((1015,1215,735,940),(1265,1330,130,950)):   # sello y cápsula horneados: se quitan y se re-montan con el motor
    m[a:b,c:d]=np.maximum(m[a:b,c:d],(((L-bl)>10)[a:b,c:d]*255).astype(np.uint8))
m=cv2.dilate(m,np.ones((7,7),np.uint8),iterations=2); out=cv2.inpaint(im,m,6,cv2.INPAINT_TELEA)
cv2.imwrite(SP+'mc_en_clean.png',out)
GL="font-family:'Mencken Std',serif;font-weight:700;"
def pieza():
    M.IDIOMA='en'
    fondo=M.foto('data:image/png;base64,'+base64.b64encode(open(SP+'mc_en_clean.png','rb').read()).decode(),None)
    veil=R._veil("linear-gradient(0deg,rgba(4,5,8,.97) 0%,rgba(4,5,8,.93) 30%,rgba(4,5,8,.78) 46%,rgba(4,5,8,.35) 60%,rgba(4,5,8,0) 72%)")
    blk=(f'<div style="position:absolute;left:125px;top:766px;height:120px;width:2px;background:rgba(190,200,215,.55)"></div>'
         f'<div style="position:absolute;left:150px;top:758px;white-space:nowrap">'
         f'<div style="{GL}font-size:40px;line-height:1.02;color:#d9dfe7">Not fitness.</div>'
         f'<div style="{GL}font-size:40px;line-height:1.02;color:#d9dfe7">It’s longevity</div>'
         f'<div style="{M.it_css("hero_oscuro",78,R.STEEL)}line-height:1.0;margin-top:2px">medicine.</div></div>'
         f'<div style="position:absolute;left:150px;top:946px;width:560px;font-family:Poppins;font-size:29px;line-height:1.3;color:#fff">'
         f'<div style="font-weight:700;font-style:italic">Invest in muscle today,</div>'
         f'<div style="font-weight:300;font-style:italic">because muscle is health,<br>mobility and life.</div>'
         f'<div style="font-weight:700;font-style:italic;margin-top:22px">Start now.</div>'
         f'<div style="font-weight:300;font-style:italic">Your future body will thank you.</div></div>')
    img=M.logo('sello','claro',h=150)
    return R._doc(veil+blk+R._abs(755,1035,img)+R._pill(),fondo)
async def main():
    async with async_playwright() as p:
        import _navegador; b=await _navegador.lanzar(p); pg=await b.new_page(viewport={'width':1080,'height':1350})
        await pg.set_content(pieza())
        try: await pg.wait_for_function('window.__lci_listo===true',timeout=6000)
        except Exception: await pg.wait_for_timeout(800)
        await pg.wait_for_timeout(300)
        await pg.locator('#lienzo').screenshot(path=SP+'mc-en-v2.png'); await b.close()
asyncio.run(main())
