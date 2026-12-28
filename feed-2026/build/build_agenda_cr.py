"""Carolina Rodríguez MD — P1 (30 dic, 2 láminas «Brainspan») y P2 (1 ene, 1 lámina). Fotos a sangre, luminosas, color real. NO publicar."""
import sys, os, io, base64, json, asyncio
A = '/home/user/lci-brand-system/plugins/lci-brand/skills/lci-piezas-graficas/assets'; sys.path.insert(0, A)
import marca as M, recetas_feed as R, numpy as np
from PIL import Image
from playwright.async_api import async_playwright
M.IDIOMA = 'es'
exec(open('/tmp/claude-0/s/972431650956/scratchpad/crpatch.py').read())
W, H = R.W, R.H; m = M.margen(W, H)
BK = '/home/user/lci-brand-system/plugins/lci-fotos/skills/lci-banco-fotos/fotos/'
OUT = '/home/user/lci-brand-system/feed-2026/perfil-CR/agenda-dic-ene/'; os.makedirs(OUT, exist_ok=True)
SC = '/tmp/claude-0/s/972431650956/scratchpad/'
WH, NV = '#FFFFFF', '#2A3649'
def uri(im):
    b = io.BytesIO(); im.save(b, 'JPEG', quality=93); return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
def cover(path, crop=None, off=(0.5, 0.5)):
    im = Image.open(path).convert('RGB')
    if crop: w, h = im.size; im = im.crop((int(crop[0]*w), int(crop[1]*h), int(crop[2]*w), int(crop[3]*h)))
    s = max(W/im.width, H/im.height); im = im.resize((round(im.width*s), round(im.height*s)), Image.LANCZOS)
    x = round((im.width-W)*off[0]); y = round((im.height-H)*off[1]); return im.crop((x, y, x+W, y+H))
def grad(a, y0, y1, f, col, up=False):
    h = a.shape[0]; y = np.linspace(0, 1, h)[:, None, None]
    t = np.clip((y1 - y)/(y1 - y0), 0, 1) if up else np.clip((y - y0)/(y1 - y0), 0, 1)
    t = t*t*(3-2*t)*f; return a*(1-t) + np.array(col)/255.*t
def arr(im): return np.asarray(im).astype(float)/255.
def out(a): return uri(Image.fromarray((np.clip(a, 0, 1)*255).astype('uint8')))
def hook(txt, px, col): return f'<div style="{M.it_css("hero_oscuro", px, col)}line-height:1.02;white-space:nowrap">{txt}</div>'
def conn(txt, px, col): return f'<div style="{R.POP}font-weight:300;font-size:{px}px;line-height:1.0;color:{col}">{txt}</div>'
def sup(txt, col, px=38, mt=44): return f'<div style="{R.POP}font-weight:300;font-size:{px}px;line-height:1.36;color:{col};margin-top:{mt}px;text-wrap:balance">{txt}</div>'
def build(bg, lines, support, scol, ref=None, rcol=None, top=None, bottom=225, light=False, logo='blanco'):
    pos = f'top:{top}px' if top is not None else f'bottom:{bottom}px'
    blk = f'<div id="tit" style="position:absolute;left:{m}px;right:{m}px;{pos}">{"".join(lines)}{sup(support, scol)}</div>'
    rf = f'<div style="position:absolute;left:{m}px;right:{m}px;bottom:162px;{R.POP}font-weight:300;font-size:21px;line-height:1.3;color:{rcol}">{ref}</div>' if ref else ''
    return R._doc(R._logo("principal", logo, "tl") + blk + rf + R._pill(light), M.foto(bg, None), light)
def B1():  # individualidad biológica: ADN sobre blanco luminoso
    a = arr(cover(BK + '../../../../../feed-2026/fotos/gemini/../../../plugins/lci-fotos/skills/lci-banco-fotos/fotos/Gemini_Generated_Image_w8p.jpg') if False else cover(GEM68, (0, 0.05, 1, 0.62), (0.5, 0.0)))
    return out(grad(a, .36, .60, .97, (246, 249, 252)))
def B2():
    a = arr(cover(BK + 'lifestyle/ia-mesa-colombiana-funcional.jpg', (0.12, 0, 0.88, 1), (0.5, 0.5)))
    return out(grad(a, .34, .58, .95, (30, 42, 60)))
def B3():
    a = arr(cover(BK + 'lifestyle/consultorio-cafe-IA-4x5.jpg', (0, 0.14, 1, 1), (0.9, 0.5)))
    return out(grad(a, .60, .78, .93, (250, 252, 255)))
import glob
GEM68 = [f for f in glob.glob(BK + 'nuevas-2026-10-25/Gemini_Generated_Image_w9pv*.jpg')][0]
SL = {
 'P1-01': lambda: build(B1(), [hook('Individualidad', 118, NV), hook('biológica', 118, NV)], 'Lo que hace que tu cuerpo responda distinto al de otra persona, con el mismo plato o la misma dosis.', NV, bottom=215, light=True, logo='navy'),
 'P1-02': lambda: build(B2(), [conn('El mismo plato,', 84, WH), hook('otra respuesta.', 128, '#CAD3DD')], '1.002 adultos sanos comieron comidas idénticas. La glucosa varió 68 % entre personas y los triglicéridos, 103 % (coeficiente de variación) [1].', '#E6ECF3', ref='[1] Berry SE, et al. Nat Med. 2020;26(6):964-73. doi:10.1038/s41591-020-0934-0', rcol='#CAD3DD', bottom=255),
 'P2-01': lambda: build(B3(), [conn('Este año,', 84, NV), hook('mide una cosa.', 128, NV)], 'La que más te importa. Escríbela hoy y vuelve a mirarla cada semana.', NV, bottom=215, light=True, logo='navy'),
}
MED = {'P1-01': (['Individualidad', 'biológica'], 'Lo que hace'), 'P1-02': (['El mismo plato,', 'otra respuesta.'], '1.002 adultos'), 'P2-01': (['Este año,', 'mide una cosa.'], 'La que más')}
async def main():
    async with async_playwright() as p:
        import _navegador; b = await _navegador.lanzar(p); pg = await b.new_page(viewport={'width': W, 'height': H})
        js = open('/home/user/lci-brand-system/feed-2026/build/medir_tit.js').read()
        for k, f in SL.items():
            if os.environ.get('ONLY') and k not in os.environ['ONLY'].split(','): continue
            h = f(); await pg.set_content(h)
            try: await pg.wait_for_function('window.__lci_listo===true', timeout=6000)
            except Exception: await pg.wait_for_timeout(600)
            await pg.add_style_tag(content='.pill{font-size:20px !important;gap:12px !important;padding:0 20px !important;white-space:nowrap} .pill span{font-size:20px !important;white-space:nowrap}')
            await pg.wait_for_timeout(150)
            L, bd = MED[k]
            print(k, await pg.evaluate('(' + js + ')(' + json.dumps(L) + ',' + json.dumps(bd) + ',22,40)'))
            await pg.locator('#lienzo').screenshot(path=OUT + k + '.png')
        await b.close()
asyncio.run(main())
