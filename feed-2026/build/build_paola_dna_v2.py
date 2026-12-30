import sys,asyncio,base64
sys.path.insert(0,'/home/user/lci-brand-system/plugins/lci-brand/skills/lci-piezas-graficas/assets')
import marca as M, recetas_feed as R
from playwright.async_api import async_playwright
SP='/tmp/claude-0/s/972431650956/scratchpad/'
def pieza_exo(L):
    M.IDIOMA=L; en=L=='en'
    fondo=M.foto('data:image/png;base64,'+base64.b64encode(open(SP+'bg_exo.png','rb').read()).decode(),None)
    if en: return R.r_claro("Exosomes","are cellular messengers","<span style='display:block;max-width:470px'>that activate the body’s natural regenerative intelligence.</span>",fondo=fondo,fs=130)
    return R.r_claro("Exosomas","son mensajeros celulares","<span style='display:block;max-width:470px'>que activan la inteligencia regenerativa natural del cuerpo.</span>",fondo=fondo,fs=130)
def pieza(L):
    M.IDIOMA=L
    en=L=='en'
    fondo=M.foto('data:image/png;base64,'+base64.b64encode(open(SP+'bg_dna.png','rb').read()).decode(),None)
    bold="Your body knows<br>how to heal." if en else "Tu cuerpo sabe<br>cómo sanar."
    it="We know how<br>to activate it." if en else "Nosotros sabemos<br>cómo activarlo."
    bl=["More mental clarity.","More vitality.","More life."] if en else ["Más claridad mental.","Más vitalidad.","Más vida."]
    return R.r_derecha(bold,it,None,bl,fondo=fondo,logo=("sello","claro","tl"),fs=68,top=0.505)
EXO=len(sys.argv)>1
async def main():
    async with async_playwright() as p:
        import _navegador; b=await _navegador.lanzar(p); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for L in ('en',):
            await pg.set_content(pieza_exo(L) if EXO else pieza(L))
            try: await pg.wait_for_function('window.__lci_listo===true',timeout=6000)
            except Exception: await pg.wait_for_timeout(800)
            await pg.wait_for_timeout(200)
            await pg.locator('#lienzo').screenshot(path=SP+(f'exo-{L}.png' if EXO else f'dna-{L}.png'))
        await b.close()
asyncio.run(main())
