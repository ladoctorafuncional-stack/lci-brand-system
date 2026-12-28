"""Carrusel «El plan de otra persona no es tu plan» — clínica ES (@institutoclinicodelongevidad), 5 láminas 1080x1350, lunes 4 ene. Salida: feed-2026/ES/PLAN/. NO publicar ni programar."""
import sys, os, io, base64, json
A = '/home/user/lci-brand-system/plugins/lci-brand/skills/lci-piezas-graficas/assets'; sys.path.insert(0, A)
import marca as M, recetas_feed as R, numpy as np
from PIL import Image, ImageFilter
from playwright.async_api import async_playwright
import asyncio
M.IDIOMA = 'es'
W, H = R.W, R.H; m = M.margen(W, H)
G = '/home/user/lci-brand-system/feed-2026/fotos/gemini/'
LF = '/home/user/lci-brand-system/plugins/lci-fotos/skills/lci-banco-fotos/fotos/lifestyle/'
OUT = '/home/user/lci-brand-system/feed-2026/ES/PLAN/'; os.makedirs(OUT, exist_ok=True)
SC = '/tmp/claude-0/s/972431650956/scratchpad/'
WH, C_, A_ = '#FFFFFF', '#CAD3DD', '#AFCAE4'
NAVY = np.array([0x1d, 0x27, 0x36]) / 255.
def uri(im):
    b = io.BytesIO(); im.save(b, 'JPEG', quality=93); return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
def tint(a, mix=.3, rgb=(.86, .97, 1.15), gam=.85, k=1.0):
    L = (0.299*a[..., 0] + 0.587*a[..., 1] + 0.114*a[..., 2])[..., None]
    a = (mix*a + (1-mix)*L) * np.array(rgb); return np.clip(a ** gam * k, 0, 1)
def ramp(a, y0, y1, f, y_from_top=True, col=NAVY):
    h = a.shape[0]; y = np.linspace(0, 1, h)[:, None, None]
    t = np.clip((y - y0)/(y1 - y0), 0, 1) if y_from_top else np.clip((y0 - y)/(y0 - y1), 0, 1); t = t*t*(3-2*t)*f
    return a*(1-t) + col*t
def cover(path, crop=None, off=(0.5, 0.5)):
    im = Image.open(path).convert('RGB')
    if crop: w, h = im.size; im = im.crop((int(crop[0]*w), int(crop[1]*h), int(crop[2]*w), int(crop[3]*h)))
    s = max(W/im.width, H/im.height); im = im.resize((round(im.width*s), round(im.height*s)), Image.LANCZOS)
    x = round((im.width-W)*off[0]); y = round((im.height-H)*off[1]); return im.crop((x, y, x+W, y+H))
def P1():
    im = Image.open(G + 'perfil-mujer-bn-claro.jpg').convert('RGB'); s = 756/im.width; im = im.resize((756, round(im.height*s)), Image.LANCZOS)
    a = np.zeros((H, W, 3)); ph = np.asarray(im).astype(float)/255.; hh = ph.shape[0]
    a[:hh, 324:1080] = ph
    for x in range(324): a[:hh, x] = ph[:, 0]
    a[hh:] = a[hh-1]
    a = np.asarray(Image.fromarray((a*255).astype('uint8')).filter(ImageFilter.GaussianBlur(0.0))).astype(float)/255.
    a = tint(a, .0, (.90, .98, 1.10), .95, 0.98); a = ramp(a, .44, .66, .97); return uri(Image.fromarray((a*255).astype('uint8')))
def P3():
    a = np.asarray(cover(G + 'mujer-kettlebell-dramatica.jpg', off=(0.5, 0.0))).astype(float)/255.
    a = tint(a, .25, (.88, .98, 1.12), .9); a = ramp(a, .40, .62, .93); return uri(Image.fromarray((a*255).astype('uint8')))
def P4():
    a = np.asarray(cover(LF + 'ia-mesa-trucha-ceramica.jpg', (0.2, 0, 0.8, 1), (0.5, 0.0))).astype(float)/255.
    a = tint(a, .35, (.86, .97, 1.15), .92); a = ramp(a, .0, .50, .88, True); a = ramp(a, .74, 1.0, .85); return uri(Image.fromarray((a*255).astype('uint8')))
def P5():
    a = np.asarray(cover(G + 'hombre-gym-oscuro.jpg', off=(0.5, 0.0))).astype(float)/255.
    a = tint(a, .3, (.90, .98, 1.10), .9); a = ramp(a, .42, .64, .93); return uri(Image.fromarray((a*255).astype('uint8')))
def P2():
    y = np.linspace(0, 1, H)[:, None, None]; x = np.linspace(0, 1, W)[None, :, None]
    base = np.array([0x16, 0x1f, 0x2d])/255.; hi = np.array([0x3a, 0x4a, 0x66])/255.
    a = base*(1-(0.55*np.exp(-((x-.85)**2+(y-.15)**2)/.12))) + hi*(0.55*np.exp(-((x-.85)**2+(y-.15)**2)/.12))
    return uri(Image.fromarray((np.clip(a, 0, 1)*255).astype('uint8')))
def hook(txt, px, col, barra=False):
    if barra: return M.barra(txt, px, M.it_css("acento", px, '#2A3649'), fondo="rgba(202,211,221,.95)", alinear=True)
    return f'<div style="{M.it_css("hero_oscuro", px, col)}line-height:1.02;white-space:nowrap">{txt}</div>'
def conn(txt, px, col): return f'<div style="{R.POP}font-weight:300;font-size:{px}px;line-height:1.0;color:{col}">{txt}</div>'
def sup(txt, col, px=40): return f'<div style="{R.POP}font-weight:300;font-size:{px}px;line-height:1.36;color:{col};margin-top:44px;text-wrap:balance">{txt}</div>'
def slide(bg, lines, support, ref=None, top=None, bottom=225, logo_col='blanco', sup_pos=None, sup_col=A_, logo_a='tl'):
    tl = ''.join(lines)
    pos = f'top:{top}px' if top is not None else f'bottom:{bottom}px'
    body = (R._logo("principal", logo_col, logo_a) +
            f'<div id="tit" style="position:absolute;left:{m}px;right:{m}px;{pos}">{tl}' + (sup if sup_pos is None else '') + '</div>')
    return body
def build(i, bg, lines, support, ref=None, top=None, bottom=225, logo_col='blanco', sup_col=A_, sup_below=None, pending=False):
    sp = sup(support, sup_col)
    inner = ''.join(lines)
    if sup_below is not None:
        blk = f'<div id="tit" style="position:absolute;left:{m}px;right:{m}px;top:{top}px">{inner}</div><div id="sup" style="position:absolute;left:{m}px;right:{m}px;bottom:{sup_below}px">{sp.replace("margin-top:44px;", "")}</div>'
    else:
        pos = f'top:{top}px' if top is not None else f'bottom:{bottom}px'
        blk = f'<div id="tit" style="position:absolute;left:{m}px;right:{m}px;{pos}">{inner}{sp}</div>'
    rf = f'<div style="position:absolute;left:{m}px;right:{m}px;bottom:165px;{R.POP}font-weight:300;font-size:21px;line-height:1.3;color:{C_}">{ref}</div>' if ref else ''
    cont = f'<div style="position:absolute;right:{m}px;top:{m}px;{R.POP}font-weight:300;font-size:28px;letter-spacing:.08em;color:#fff;background:rgba(25,34,46,.62);padding:6px 18px;border-radius:20px">{i}/5</div>' if i > 1 else ''
    body = R._logo("principal", logo_col, "tl") + blk + rf + cont + R._pill()
    return R._doc(body, M.foto(bg, None))
def L2(a, b): return (a, b)
SL = {
 1: lambda: build(1, P1(), [conn('El plan de otra', 80, WH), conn('persona no es', 80, WH), hook('tu plan.', 150, C_)], 'Péptidos, ejercicio y alimentación: lo mismo no funciona igual en todos.', bottom=180, logo_col='navy'),
 2: lambda: build(2, P2(), [conn('El', 96, WH), hook('péptido', 170, C_), conn('del que todos hablan.', 72, WH)], 'Que le haya servido a alguien no significa que sea para ti. Es medicina, y se formula después de una consulta.', bottom=225),
 3: lambda: build(3, P3(), [conn('La', 96, WH), hook('rutina', 170, A_), conn('que viste en redes.', 72, WH)], 'Dos personas pueden entrenar igual y responder muy distinto. [1]', ref='[1] Bouchard C, et al. J Appl Physiol. 1999;87(3):1003-8. doi:10.1152/jappl.1999.87.3.1003', bottom=250, sup_col=C_),
 4: lambda: build(4, P4(), [conn('La', 96, WH), hook('dieta', 170, C_), conn('de tu amiga.', 72, WH)], 'El mismo plato puede subirle el azúcar mucho más a una persona que a otra. [2]', ref='[2] Berry SE, et al. Nat Med. 2020;26(6):964-73. doi:10.1038/s41591-020-0934-0', top=262, sup_below=280, sup_col=WH),
 5: lambda: build(5, P5(), [conn('¿Y', 96, WH), hook('el tuyo?', 170, '#2A3649', True)], 'Escribe PLAN en los comentarios y te ayudamos a agendar tu primera consulta.', bottom=225, sup_col=C_),
}
MED = {1: (['El plan de otra', 'persona no es', 'tu plan.'], 'Péptidos'), 2: (['El', 'péptido', 'del que todos hablan.'], 'Que le haya'), 3: (['La', 'rutina', 'que viste en redes.'], 'Dos personas'), 4: (['La', 'dieta', 'de tu amiga.'], ''), 5: (['¿Y', 'el tuyo?'], 'Escribe PLAN')}
async def main():
    async with async_playwright() as p:
        sys.path.insert(0, A); import _navegador; b = await _navegador.lanzar(p); pg = await b.new_page(viewport={'width': W, 'height': H})
        js = open('/home/user/lci-brand-system/feed-2026/build/medir_tit.js').read()
        for i, f in SL.items():
            if os.environ.get('ONLY') and str(i) not in os.environ['ONLY'].split(','): continue
            h = f(); h = h.replace('<style>.pill{', '<style>.pill,.pill span{font-size:20px !important;white-space:nowrap} .pill{gap:12px !important;padding:0 20px !important;', 1) if False else h
            open(SC + f'plan_{i}.html', 'w').write(h)
            await pg.set_content(h)
            try: await pg.wait_for_function('window.__lci_listo===true', timeout=6000)
            except Exception: await pg.wait_for_timeout(600)
            await pg.add_style_tag(content='.pill{font-size:20px !important;gap:12px !important;padding:0 20px !important;white-space:nowrap} .pill span{font-size:20px !important;white-space:nowrap} .pill .wa,.pill .sep{flex:none !important}')
            await pg.wait_for_timeout(150)
            L, bd = MED[i]
            r = await pg.evaluate('(' + js + ')(' + json.dumps(L) + ',' + json.dumps(bd) + ',22,' + ('40' if bd else '0') + ')')
            print(i, r)
            name = f'0{i}' + ('-PENDIENTE-foto' if i == 2 else '') + '.png'
            await pg.locator('#lienzo').screenshot(path=OUT + name)
        await b.close()
asyncio.run(main())
