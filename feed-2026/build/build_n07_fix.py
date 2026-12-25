import sys,asyncio,io,base64
sys.path.insert(0,'/home/user/lci-brand-system/plugins/lci-brand/skills/lci-piezas-graficas/assets')
import marca as M, recetas_feed as R
import numpy as np, cv2
from PIL import Image
from playwright.async_api import async_playwright
SP='/tmp/claude-0/s/972431650956/scratchpad/'
ROOT='/home/user/lci-brand-system/feed-2026/'
def limpia(L):
    im=cv2.imread(SP+f'n07_src_{L}.jpg'); 
    if L=='EN': cv2.imwrite(SP+'n07_orig_EN.jpg',im)
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32); bl=cv2.GaussianBlur(g,(0,0),18)
    m=np.zeros(g.shape,np.uint8)
    for (y1,y2,x1,x2) in ((866,940,100,480),(940,1028,100,640),(1030,1150,100,575)):   # solo la tinta del texto/caja vieja, no los objetos claros de la foto
        sub=g[y1:y2,x1:x2]; ref=bl[y1:y2,x1:x2]
        m[y1:y2,x1:x2]=((sub>175)|((sub-ref)>22)).astype(np.uint8)*255
    m[1215:1290,95:990]=(((g-bl)[1215:1290,95:990])>9).astype(np.uint8)*255
    m=cv2.dilate(m,np.ones((7,7),np.uint8),iterations=1)
    out=cv2.inpaint(im,m,5,cv2.INPAINT_TELEA)
    p=SP+f'n07_clean_{L}.png'; cv2.imwrite(p,out); return p
def doc(L,p):
    M.IDIOMA=L.lower()
    f=M.foto('data:image/jpeg;base64,'+base64.b64encode(open(p,'rb').read()).decode(),None) if False else None
    from PIL import Image as I
    b=io.BytesIO(); I.open(p).convert('RGB').save(b,'JPEG',quality=95)
    f='data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
    NOVEIL="linear-gradient(0deg,rgba(0,0,0,0),rgba(0,0,0,0))"
    if L=='EN': return R.r_poster("In-clinic protocols","Up to 180 days.","The length depends<br>on your protocol.",None,None,fondo=f,logo=None,veil=NOVEIL)
    return R.r_poster('Protocolos en la clínica','Hasta 180 días.','La duración depende<br>de tu protocolo.',None,None,fondo=f,logo=None,veil=NOVEIL)
async def main():
    async with async_playwright() as p:
        import _navegador; b=await _navegador.lanzar(p); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for L in ('EN','ES'):
            c=limpia(L)
            await pg.set_content(doc(L,c))
            try: await pg.wait_for_function('window.__lci_listo===true',timeout=6000)
            except Exception: await pg.wait_for_timeout(800)
            await pg.wait_for_timeout(250)
            await pg.locator('#lienzo').screenshot(path=SP+f'n07-2-{L}.png')
        await b.close()
asyncio.run(main())
