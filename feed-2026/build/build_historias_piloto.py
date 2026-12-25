"""Piloto historias: 3 láminas/día. ES · P34 fuerza de prensión (13-ene)."""
import sys,asyncio
sys.path.insert(0,'/home/user/lci-brand-system/plugins/lci-brand/skills/lci-piezas-graficas/assets')
import marca as M, recetas_feed as R
from PIL import Image
from playwright.async_api import async_playwright
OUT='/home/user/lci-brand-system/feed-2026/historias/ES/2027-01-13_P34/'
REF="[1] Leong DP, Teo KK, Rangarajan S, et al. Lancet. 2015;386(9990):266-73. doi:10.1016/S0140-6736(14)62000-6"
R.W,R.H=1080,1920; M.IDIOMA='es'
def fondo(seed): return R.gradiente('noche',seed=seed,w=1080,h=1920)
async def main():
    async with async_playwright() as p:
        import _navegador; b=await _navegador.lanzar(p); pg=await b.new_page(viewport={'width':1080,'height':1920})
        async def render(html,path):
            await pg.set_content(html)
            try: await pg.wait_for_function('window.__lci_listo===true',timeout=6000)
            except Exception: await pg.wait_for_timeout(600)
            await pg.wait_for_timeout(250); await pg.locator('#lienzo').screenshot(path=path)
        S=[('01_adelanto',R.r_centrado("Hoy en el feed","Fuerza de prensión",nota="Desliza para ver el estudio.",fondo=fondo(1),logo=("principal","blanco","tl"),y=0.38)),
           ('02_dato',R.r_dato("5 kg","una menor fuerza de prensión se asoció con un 16% más de riesgo de muerte por cualquier causa. [1]",fondo=fondo(2),logo=("principal","blanco","tr"),x=0.07,y=0.40,refs=REF)),
           ('03_pregunta',R.r_centrado("Pregunta del día","¿Ya mediste tu fuerza?",reg="Se mide con un dinamómetro.",fondo=fondo(3),logo=("principal","blanco","tl"),y=0.30))]
        for n,h in S:
            await render(h,OUT+n+'.png'); print('ok',n)
        await b.close()
asyncio.run(main())
