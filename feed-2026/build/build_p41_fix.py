import sys,asyncio
sys.path.insert(0,'/home/user/lci-brand-system/plugins/lci-brand/skills/lci-piezas-graficas/assets')
import marca as M, recetas_feed as R
from playwright.async_api import async_playwright
ACENTO='El estudio'
SP='/tmp/claude-0/s/972431650956/scratchpad/'
REF="[2] Bhasin S, Brito JP, Cunningham GR, et al. J Clin Endocrinol Metab. 2018;103(5):1715-44. doi:10.1210/jc.2018-00229"
def s3(L):
    M.IDIOMA=L
    if L=='en': return R.con_refs(R.r_circulos("A diagnosis<br>needs <b>both</b>.","Symptoms","Signs and symptoms<br>consistent with low<br>testosterone.","Lab confirmation","Low morning, fasting total<br>testosterone — confirmed<br>on a repeat test. [2]",paso=(3,4),seccion="Testosterone",compact=True,logo=("principal","navy","tr")),REF,light=True,)
    return R.con_refs(R.r_circulos('Un diagnóstico<br>necesita <b>ambos</b>.','Síntomas','Signos y síntomas<br>compatibles con<br>testosterona baja.','Confirmación de laboratorio','Testosterona total baja, matutina<br>y en ayunas — confirmada<br>en una prueba repetida. [2]',paso=(3,4),seccion='Testosterona',compact=True,logo=("principal","navy","tr")),REF,light=True,)

REF4="[1] Feldman HA, Longcope C, Derby CA, et al. J Clin Endocrinol Metab. 2002;87(2):589-98. doi:10.1210/jcem.87.2.8201<br>[2] Bhasin S, Brito JP, Cunningham GR, et al. J Clin Endocrinol Metab. 2018;103(5):1715-44. doi:10.1210/jc.2018-00229"
def s4(L):
    M.IDIOMA=L
    import fx as _fx
    a=_fx.mesh(R.W,R.H,[[_fx.DEEP,_fx.INK,_fx.NAVY],[_fx.INK,_fx.STEEL,_fx.SLATE],[_fx.NAVY,_fx.DEEP,_fx.INK],[_fx.STEEL*.8,_fx.NAVY,_fx.DEEP]],3,70)
    f=M.foto(_fx.uri_img(a),None)
    if L=='en': return R.con_refs(R.r_titulo_arriba("Measure it.","Don't guess.","Book your assessment —<br>link in bio.",fondo=f,logo=("principal","blanco","tr")),REF4)
    return R.con_refs(R.r_titulo_arriba('Mídelo.','No adivines.','Agenda tu valoración —<br>link en la bio.',fondo=f,logo=("principal","blanco","tr")),REF4)

def s2(L):
    M.IDIOMA=L
    fondo=R.gradiente('noche',seed=42)
    if L=='en': return R.r_articulo("J Clin Endocrinol Metab","2002 · 87(2):589-98","Age trends in the level of serum testosterone and other hormones in middle-aged men: longitudinal results from the Massachusetts Male Aging Study","Feldman HA, Longcope C, Derby CA, et al.",[("Design","Population-based longitudinal cohort"),("Participants","1,156 men followed 7–10 years"),("Finding","Bioavailable T fell 2–3% per year")],"Apparent good health added 10–15% to the level of several androgens.","10.1210/jcem.87.2.8201",fondo=fondo,logo=("principal","blanco","tr"),pill=False,ytop=.15)
    return R.r_articulo("J Clin Endocrinol Metab","2002 · 87(2):589-98","Age trends in the level of serum testosterone and other hormones in middle-aged men: longitudinal results from the Massachusetts Male Aging Study","Feldman HA, Longcope C, Derby CA, et al.",[('Diseño','Cohorte longitudinal poblacional'),('Participantes','1.156 hombres seguidos 7–10 años'),('Hallazgo','La T biodisponible cayó 2–3% por año')],'La buena salud aparente sumó 10–15% al nivel de varios andrógenos.',"10.1210/jcem.87.2.8201",fondo=fondo,logo=("principal","blanco","tr"),pill=False,ytop=.15,acento=ACENTO)
async def main():
    async with async_playwright() as p:
        import _navegador; b=await _navegador.lanzar(p); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for L in ('en','es'):
            await pg.set_content(s3(L))
            try: await pg.wait_for_function('window.__lci_listo===true',timeout=6000)
            except Exception: await pg.wait_for_timeout(800)
            await pg.wait_for_timeout(250)
            await pg.locator('#lienzo').screenshot(path=SP+f'p41-3-{L}.png')
            await pg.set_content(s2(L))
            try: await pg.wait_for_function('window.__lci_listo===true',timeout=6000)
            except Exception: await pg.wait_for_timeout(800)
            await pg.wait_for_timeout(250)
            await pg.locator('#lienzo').screenshot(path=SP+f'p41-2-{L}.png')
            await pg.set_content(s4(L))
            try: await pg.wait_for_function('window.__lci_listo===true',timeout=6000)
            except Exception: await pg.wait_for_timeout(800)
            await pg.wait_for_timeout(250)
            await pg.locator('#lienzo').screenshot(path=SP+f'p41-4-{L}.png')
        await b.close()
asyncio.run(main())
