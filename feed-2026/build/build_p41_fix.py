import sys,asyncio
sys.path.insert(0,'/home/user/lci-brand-system/plugins/lci-brand/skills/lci-piezas-graficas/assets')
import marca as M, recetas_feed as R
from playwright.async_api import async_playwright
SP='/tmp/claude-0/s/972431650956/scratchpad/'
REF="[2] Bhasin S, Brito JP, Cunningham GR, et al. J Clin Endocrinol Metab. 2018;103(5):1715-44. doi:10.1210/jc.2018-00229"
def s3(L):
    M.IDIOMA=L
    if L=='en': return R.con_refs(R.r_circulos("A diagnosis<br>needs <b>both</b>.","Symptoms","Signs and symptoms<br>consistent with low<br>testosterone.","Lab confirmation","Low morning, fasting total<br>testosterone — confirmed<br>on a repeat test. [2]",paso=(3,4),seccion="Testosterone",compact=True),REF,light=True)
    return R.con_refs(R.r_circulos('Un diagnóstico<br>necesita <b>ambos</b>.','Síntomas','Signos y síntomas<br>compatibles con<br>testosterona baja.','Confirmación de laboratorio','Testosterona total baja, matutina<br>y en ayunas — confirmada<br>en una prueba repetida. [2]',paso=(3,4),seccion='Testosterona',compact=True),REF,light=True)
async def main():
    async with async_playwright() as p:
        import _navegador; b=await _navegador.lanzar(p); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for L in ('en','es'):
            await pg.set_content(s3(L))
            try: await pg.wait_for_function('window.__lci_listo===true',timeout=6000)
            except Exception: await pg.wait_for_timeout(800)
            await pg.wait_for_timeout(250)
            await pg.locator('#lienzo').screenshot(path=SP+f'p41-3-{L}.png')
        await b.close()
asyncio.run(main())
