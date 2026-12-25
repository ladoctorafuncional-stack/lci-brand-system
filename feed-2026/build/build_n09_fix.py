import sys,asyncio
sys.path.insert(0,'/home/user/lci-brand-system/plugins/lci-brand/skills/lci-piezas-graficas/assets')
import marca as M, recetas_feed as R
from playwright.async_api import async_playwright
SP='/tmp/claude-0/s/972431650956/scratchpad/'
IMG='/home/user/lci-brand-system/plugins/lci-fotos/skills/lci-banco-fotos/fotos/clinica-real/real-consultorio-camilla.jpg'
REF="[1] Garmany A, Terzic A. JAMA Netw Open. 2024;7(12):e2450241. doi:10.1001/jamanetworkopen.2024.50241<br>[2] Garmany A, Yamada S, Terzic A. NPJ Regen Med. 2021;6(1):57. doi:10.1038/s41536-021-00169-5"
def s6(L):
    M.IDIOMA=L
    import base64,io,sys
    from PIL import Image
    import lci_treat as T   # manual de marca §4: tratamiento de la familia LCI (tritone navy·gold·cream) + velo navy
    b=io.BytesIO(); T.treat(Image.open(IMG),'tritone').save(b,'JPEG',quality=92)
    f=M.foto('data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode(),None)
    if L=='en': return R.r_titulo_arriba("Not only more years.","More healthy years.",None,fondo=f,logo=("principal","gold","bl"),refs=REF).replace("30,20,12","25,34,46")
    return R.r_titulo_arriba("No solo más años.","Más años saludables.",None,fondo=f,logo=("principal","gold","bl"),refs=REF).replace("30,20,12","25,34,46")
async def main():
    async with async_playwright() as p:
        import _navegador; b=await _navegador.lanzar(p); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for L in ('en','es'):
            await pg.set_content(s6(L))
            try: await pg.wait_for_function('window.__lci_listo===true',timeout=6000)
            except Exception: await pg.wait_for_timeout(800)
            await pg.wait_for_timeout(250)
            await pg.locator('#lienzo').screenshot(path=SP+f'n09-6-{L}.png')
        await b.close()
asyncio.run(main())
