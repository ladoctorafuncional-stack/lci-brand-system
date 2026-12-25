import sys,asyncio
sys.path.insert(0,'/home/user/lci-brand-system/plugins/lci-brand/skills/lci-piezas-graficas/assets')
import marca as M, recetas_feed as R
from playwright.async_api import async_playwright
SP='/tmp/claude-0/s/972431650956/scratchpad/'
def s2(L):
    M.IDIOMA=L
    f=R.gradiente('noche',seed=9)   # 25-dic-2026: «aurora» era claro y «of the 4Ps» se perdía; fondo oscuro → contraste
    if L=='en': return R.r_orbitas("The medicine","of the 4Ps.",[("Predictive","We look for risk before<br>disease appears."),("Preventive","We act early, while<br>there is time."),("Personalized","Your plan follows<br>your biology."),("Participatory","You are part of every<br>decision.")],fondo=f)
    return R.r_orbitas('La medicina','de las 4P.',[('Predictiva','Buscamos el riesgo antes de<br>que aparezca la enfermedad.'),('Preventiva','Actuamos temprano, mientras<br>hay tiempo.'),('Personalizada','Tu plan sigue<br>tu biología.'),('Participativa','Eres parte de cada<br>decisión.')],fondo=f)
async def main():
    async with async_playwright() as p:
        import _navegador; b=await _navegador.lanzar(p); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for L in ('en','es'):
            await pg.set_content(s2(L).replace(R.STEEL,'#E3EBF3'))
            try: await pg.wait_for_function('window.__lci_listo===true',timeout=6000)
            except Exception: await pg.wait_for_timeout(800)
            await pg.wait_for_timeout(250)
            await pg.locator('#lienzo').screenshot(path=SP+f'p29-2-{L}.png')
        await b.close()
asyncio.run(main())
