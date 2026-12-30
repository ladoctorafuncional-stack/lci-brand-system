"""Carolina Rodríguez MD — 8 ene, palabra del día «Biomarcador» (2 láminas). Foto a sangre, sin beige. NO publicar."""
import os; os.environ['NOMAIN'] = '1'
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_perfil_04ene import *
REF8 = '[1] Califf RM. Exp Biol Med (Maywood). 2018;243(3):213-21. doi:10.1177/1535370217750088'
def w1():
    im = put(dec(R.tratar(CI + 'cientificas/ia-tubos-sangre-guante.jpg', 'frio')) if False else dec(R.tratar(glob.glob(CI + 'nuevas-2026-10-25/Gemini_Generated_Image_gm0vlt*.jpg')[0], 'frio')), (0.5, 0.45))
    a = arr(im); a = sh(a, .46, .72, .86, (24, 33, 47)); a = sh(a, .0, .20, .5, (24, 33, 47), up=True); bg = out(a)
    t = blk(f'<div id="tit">{hook("Biomarcador", 150, "#fff")}{sp("Una característica del cuerpo que se mide y sirve como señal: de cómo funciona, de una enfermedad o de la respuesta a un tratamiento [1].", "#fff", 34, 34)}</div>', 'top:690px')
    return doc(bg, t + refbox(REF8))
def w2():
    im = put(Image.open(CI + 'lifestyle/dinamometro.jpg').convert('RGB'), (0.5, 0.5))
    a = arr(im); dy = 560; a = np.concatenate([np.ones((dy, W, 3)) * np.array([20, 27, 38]) / 255., a[:H - dy]], 0); a = sh(a, .52, .66, 1.0, (20, 27, 38), up=True); a = sh(a, .80, .94, .80, (20, 27, 38)); bg = out(a)
    t = blk(f'<div id="tit">{conn("Un número solo", 60, "#fff")}<div style="height:16px"></div>{hook("no es una", 112, STEEL)}{hook("respuesta.", 112, STEEL)}{sp("Un biomarcador puede diagnosticar, avisar un riesgo o mostrar si un tratamiento funciona. Antes de pedirlo, hay que saber para cuál de las tres [1].", "#fff", 34, 28)}</div>', 'top:300px')
    return doc(bg, t + refbox(REF8))
SL = {'01': w1, '02': w2}
async def main2():
    async with async_playwright() as p:
        import _navegador; b = await _navegador.lanzar(p); pg = await b.new_page(viewport={'width': W, 'height': H})
        od = OUT + '../08-ene'; os.makedirs(od, exist_ok=True)
        for k, f in SL.items():
            await pg.set_content(f())
            try: await pg.wait_for_function('window.__lci_listo===true', timeout=6000)
            except Exception: await pg.wait_for_timeout(600)
            await pg.add_style_tag(content='.pill{font-size:20px !important;gap:12px !important;padding:0 20px !important;white-space:nowrap} .pill span{font-size:20px !important;white-space:nowrap}')
            await pg.wait_for_timeout(150); await pg.locator('#lienzo').screenshot(path=f'{od}/{k}.png')
        await b.close()
asyncio.run(main2())
