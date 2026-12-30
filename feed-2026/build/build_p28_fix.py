import sys,asyncio,base64,os
sys.path.insert(0,'/home/user/lci-brand-system/plugins/lci-brand/skills/lci-piezas-graficas/assets')
import marca as M, recetas_feed as R
from playwright.async_api import async_playwright
SP='/tmp/claude-0/s/972431650956/scratchpad/'
FOTO=sys.argv[1] if len(sys.argv)>1 else None
def s3(L):
    M.IDIOMA=L
    if L=='en': return R.r_circulos("From <b>“normal labs”</b><br>to <b>real answers</b>.","The problem","“Your labs are normal.”<br>Yet you still feel<br>exhausted.","Our approach","A complete assessment that<br>looks for the cause —<br>and measures it.",paso=(3,4),seccion="Fatigue")
    return R.r_circulos('Del <b>«todo normal»</b><br>a <b>respuestas reales</b>.','El problema','«Tus laboratorios son normales».<br>Y aun así sigues<br>sin energía.','Nuestro enfoque','Una evaluación completa que<br>busca la causa —<br>y la mide.',paso=(3,4),seccion='Fatiga')
def s2(L):
    M.IDIOMA=L
    fondo=M.foto('data:image/jpeg;base64,'+base64.b64encode(open(FOTO,'rb').read()).decode(),None)
    if L=='en': return R.r_derecha("Fatigue is a symptom,","not a diagnosis.","Thyroid function, iron, sleep,<br>glucose, hormones and mood<br>can all play a role.",None,fondo=fondo,logo=("sello","claro","tl"),fs=64)
    return R.r_derecha('La fatiga es un síntoma,','no un diagnóstico.','La función tiroidea, el hierro, el sueño,<br>la glucosa, las hormonas y el ánimo<br>pueden influir.',None,fondo=fondo,logo=("sello","claro","tl"),fs=64)
async def main():
    async with async_playwright() as p:
        import _navegador; b=await _navegador.lanzar(p); pg=await b.new_page(viewport={'width':1080,'height':1350})
        jobs=[('3',s3)]+([('2',s2)] if FOTO else [])
        for n,f in jobs:
            for L in ('en','es'):
                await pg.set_content(f(L))
                try: await pg.wait_for_function('window.__lci_listo===true',timeout=6000)
                except Exception: await pg.wait_for_timeout(800)
                await pg.wait_for_timeout(250)
                await pg.locator('#lienzo').screenshot(path=SP+f'p28-{n}-{L}.png')
        await b.close()
asyncio.run(main())
