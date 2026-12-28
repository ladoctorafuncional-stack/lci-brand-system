"""Carolina Rodríguez MD · arreglos Encargo 4 (28-dic): perfil 4 ene (4 láminas) y 8 ene (2 láminas).
Fotos más claras y con su color, a los cuatro bordes; sin [n] ni palabra sola al final; aire entre titular, párrafo y referencia; referencia en zona limpia. NO publicar."""
import os; os.environ['NOMAIN'] = '1'
import sys, asyncio; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_perfil_04ene import *
from PIL import ImageFilter
import auditar_pieza as AP
NAVY = (24, 33, 47)
GAPX = {}
def shift(im, dy):
    """corre la foto hacia abajo dy px y prolonga su borde superior con su propia fila (sin IA)"""
    a = np.asarray(im).astype(float)/255.; top = np.repeat(a[:1], dy, 0)
    top = np.asarray(Image.fromarray((top*255).astype('uint8')).filter(ImageFilter.GaussianBlur(4))).astype(float)/255.
    return np.concatenate([top, a[:H-dy]], 0)
def refx(txt, col='#fff', bottom=196, shadow=True):
    sd = f'text-shadow:0 1px 8px rgba(9,14,24,.55);' if shadow else ''
    return f'<div style="position:absolute;left:{m}px;right:{m}px;bottom:{bottom}px;{R.POP}font-weight:400;font-size:25px;line-height:1.34;color:{col};{sd}">{txt}</div>'
def q1():
    im = put(dec(R.tratar(CI+'dra-carolina/atendiendo/consulta-ejecutivo-resultados.jpg', 'frio')), (0.5, 0.5))
    a = shift(im, 90); a = sh(a, .0, .40, .90, NAVY, up=True); a = sh(a, .88, 1.0, .35, NAVY); bg = out(a)
    t = blk(f'<div id="tit">{conn("«Salieron normales.»", 54, "#fff")}<div style="height:16px"></div>{hook("¿Y óptimos?", 112, "#fff")}</div>', 'top:272px')
    return doc(bg, t)
def q2():
    im = put(Image.open(CI+'cientificas/manos-laboratorio.jpg').convert('RGB'), (0.42, 0.5))
    a = arr(im); a = sh(a, .30, .58, .88, NAVY); bg = out(a)
    t = blk(f'<div id="tit">{conn("Normal quiere decir", 56, "#fff")}<div style="height:18px"></div>{hook("frecuente.", 172, "#CAD3DD")}{sp("El rango del laboratorio suele reunir al 95 % central de una población. No dice que ese valor sea el mejor para ti [1].", "#fff", 34, 76, 880)}</div>', 'top:540px')
    return doc(bg, t + refx(REF))
def q3():
    im = put(Image.open(CI+'cientificas/ia-globulo-rojo-corte-hemoglobina.jpg').convert('RGB'), (0.5, 0.4))
    a = arr(im); dy = 640; a = np.concatenate([np.ones((dy, W, 3)), a[:H-dy]], 0); bg = out(a)
    t = blk(f'<div id="tit"><div style="display:flex;align-items:baseline;gap:20px">{conn("De 17 a", 70, NV)}{hook("13.", 230, NV)}</div>{sp("Una hemoglobina de 13 g/dL en un hombre cabe en el rango. Si antes tenía 17, algo cambió [1].", NV, 34, 40, 760)}</div>', 'top:190px')
    r = f'<div style="position:absolute;left:{m}px;right:{m}px;top:670px;{R.POP}font-weight:400;font-size:25px;line-height:1.34;color:{NV}">{REF}</div>'
    return doc(bg, t + r, False, 'navy')
def q4():
    im = put(Image.open(GE+'NC-wearable-muneca.jpg').convert('RGB'), (0.5, 0.5))
    a = arr(im); a = sh(a, .55, .82, .72, (20, 27, 38)); a = sh(a, .0, .20, .35, (20, 27, 38), up=True); bg = out(a)
    t = blk(f'<div id="tit">{conn("Compárate", 58, "#fff")}<div style="height:16px"></div>{hook("contigo.", 190, "#fff")}{sp("Guarda tus exámenes viejos y llévalos a tu próxima consulta.", "#fff", 36, 40, 880)}</div>', 'top:780px')
    return doc(bg, t)
REF8 = '[1] Califf RM. Exp Biol Med (Maywood). 2018;243(3):213-21. doi:10.1177/1535370217750088'
def w1():
    im = put(dec(R.tratar(glob.glob(CI+'nuevas-2026-10-25/Gemini_Generated_Image_gm0vlt*.jpg')[0], 'frio')), (0.5, 0.0))
    a = shift(im, 120)*0.62 + np.array(NAVY)/255.*0.38; a = sh(a, .0, .46, .55, NAVY, up=True); a = sh(a, .82, 1.0, .5, NAVY); bg = out(a)
    t = blk(f'<div id="tit">{hook("Biomarcador", 132, "#fff")}{sp("Una característica del cuerpo que se mide y sirve como señal: de cómo funciona, de una enfermedad o de la respuesta a un tratamiento [1].", "#fff", 34, 40, 880)}</div>', 'top:276px')
    return doc(bg, t + refx(REF8, '#fff', 196).replace(f'bottom:196px', 'top:690px'))
def w2():
    im = put(dec(R.tratar(CI+'dra-carolina/atendiendo/consulta-tablet.jpg', 'frio')), (0.5, 0.5))
    a = shift(im, 60); a = sh(a, .0, .40, .92, NAVY, up=True); a = sh(a, .52, .74, .88, NAVY); bg = out(a)
    t = blk(f'<div id="tit">{conn("Un número solo", 58, "#fff")}<div style="height:14px"></div>{hook("no es una respuesta.", 84, "#fff")}</div>', 'top:270px')
    p = f'<div style="position:absolute;left:{m}px;right:{m}px;bottom:330px;{R.POP}font-weight:300;font-size:34px;line-height:1.36;color:#fff;text-wrap:balance">Un biomarcador puede diagnosticar, avisar un riesgo o mostrar si un tratamiento funciona. Antes de pedirlo, hay que saber para cuál de las tres [1].</div>'
    return doc(bg, t + p + refx(REF8, '#fff', 196))
SL = {'4/01': q1, '4/02': q2, '4/03': q3, '4/04': q4, '8/01': w1, '8/02': w2}
async def main2():
    async with async_playwright() as p:
        import _navegador; b = await _navegador.lanzar(p); pg = await b.new_page(viewport={'width': W, 'height': H})
        for k, f in SL.items():
            d, n = k.split('/'); od = f'/home/user/lci-brand-system/feed-2026/perfil-CR/0{d}-ene'; os.makedirs(od, exist_ok=True)
            html = f(); await pg.set_content(html)
            try: await pg.wait_for_function('window.__lci_listo===true', timeout=6000)
            except Exception: await pg.wait_for_timeout(600)
            await pg.add_style_tag(content='.pill{font-size:20px !important;gap:12px !important;padding:0 20px !important;white-space:nowrap} .pill span{font-size:20px !important;white-space:nowrap}')
            await pg.wait_for_timeout(150); await pg.locator('#lienzo').screenshot(path=f'{od}/{n}.png')
            HT[k] = html
        await b.close()
HT = {}
asyncio.run(main2())
for k, h in HT.items():
    try: print(k, AP.auditar_html(h, f'/tmp/claude-0/s/972431650956/scratchpad/aud_{k[0]}{k[2:]}.png'))
    except Exception as e: print(k, 'auditor error', e)
