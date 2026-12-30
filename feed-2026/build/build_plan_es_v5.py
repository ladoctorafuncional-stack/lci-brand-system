"""Carrusel «El plan de otra persona no es tu plan» — clínica ES (@institutoclinicodelongevidad), 5 láminas 1080x1350, lunes 4 ene. Salida: feed-2026/ES/PLAN-v5/ (títulos corregidos). NO publicar ni programar."""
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
OUT = '/home/user/lci-brand-system/feed-2026/ES/PLAN-v5/'; os.makedirs(OUT, exist_ok=True)
SC = '/tmp/claude-0/s/972431650956/scratchpad/'
WH, C_, A_ = '#FFFFFF', '#CAD3DD', '#AFCAE4'
NVH = '#2A3649'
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
PA = '/home/user/lci-brand-system/feed-2026/fotos/pacientes/'
def nat(a): return a
def P1():
    a = np.asarray(cover(PA + 'Gemini_Generated_Image_lvfkp8lvfkp8lvfk.jpg', (0, 0, 1, 0.88), (0.5, 0.0))).astype(float)/255.
    dy = 200; a = np.concatenate([a[1:dy+1][::-1], a[:H-dy]], 0)       # foto 160 px más abajo: el titular baja sin tapar cara ni pelo (el borde superior se prolonga reflejando su propia franja)
    a = ramp(a, .46, .0, .66, False); a = ramp(a, .48, .24, .74, False)
    a = ramp(a, .60, .78, .78); return uri(Image.fromarray((a*255).astype('uint8')))
def P3():
    a = np.asarray(cover(G + 'mujer-kettlebell-dramatica.jpg', off=(0.5, 0.0))).astype(float)/255.
    a = ramp(a, .40, .56, .90); return uri(Image.fromarray((a*255).astype('uint8')))
def P4():
    a = np.asarray(cover(PA + 'Gemini_Generated_Image_u9pda2u9pda2u9pd.jpg', (0.28, 0.14, 0.90, 1), (0.5, 0.0))).astype(float)/255.
    a = ramp(a, .0, .24, .42, True); a = ramp(a, .54, .22, .92, False); a = ramp(a, .72, .90, .72); return uri(Image.fromarray((a*255).astype('uint8')))
def P5():
    a = np.asarray(cover(PA + 'Gemini_Generated_Image_o5kzhoo5kzhoo5kz.jpg', (0.26, 0, 1, 1), (0.5, 0.0))).astype(float)/255.
    a = ramp(a, .52, .74, .86); return uri(Image.fromarray((a*255).astype('uint8')))
def P2():
    """vial sin marca (etiqueta en blanco) a sangre; arriba a la derecha; fondo del propio estudio prolongado; tratamiento clínica (frío, claro, con su color)"""
    from PIL import ImageFilter
    src = Image.open('/home/user/lci-brand-system/plugins/lci-fotos/skills/lci-banco-fotos/fotos/nuevas-2026-10-25/Gemini_Generated_Image_chlffgchlffgchlf.jpg').convert('RGB')
    s_ = 0.50; sm = np.asarray(src.resize((round(src.width*s_), round(src.height*s_)), Image.LANCZOS)).astype(float)/255.
    x0, y0 = 486, -100                                   # posición de la foto en el lienzo
    can = np.zeros((H, W, 3)); h_, w_ = sm.shape[:2]
    ys0, ys1 = max(0, y0), min(H, y0 + h_); xs0 = max(0, x0)
    sub = sm[ys0 - y0:ys1 - y0, :W - x0]; can[ys0:ys1, x0:x0 + sub.shape[1]] = sub
    left = np.repeat(sub[:, :1], x0, 1)                  # el estudio liso se prolonga a la izquierda con su propio borde
    left = np.asarray(Image.fromarray((left*255).astype('uint8')).filter(ImageFilter.GaussianBlur(40))).astype(float)/255.
    can[ys0:ys1, :x0] = left
    if ys1 < H: can[ys1:, :] = np.repeat(can[ys1-1:ys1], H - ys1, 0)       # el estudio liso se prolonga abajo con su propio borde
    # tratamiento: frío suave, conserva vidrio y metal; contraste local para que el vial no se pierda
    a = can * np.array([.95, .985, 1.05]); a = np.clip((a - .5) * 1.18 + .5 - .06, 0, 1)
    img = Image.fromarray((a*255).astype('uint8')).filter(ImageFilter.UnsharpMask(radius=2.2, percent=110, threshold=2)); a = np.asarray(img).astype(float)/255.
    # degradado oscuro SOLO bajo el texto (abajo-izquierda), fundido hacia la derecha y hacia arriba
    y = np.linspace(0, 1, H)[:, None]; x = np.linspace(0, 1, W)[None, :]
    ty = np.clip((y - .10)/(.46 - .10), 0, 1); ty = ty*ty*(3-2*ty)
    tx = 1 - np.clip((x - .42)/(1.0 - .42), 0, 1)*0.80; tx = tx*tx*(3-2*tx) if False else tx
    t = (ty*tx*.97)[..., None]
    a = a*(1-t) + NAVY*t
    return uri(Image.fromarray((np.clip(a, 0, 1)*255).astype('uint8')))
def hook(txt, px, col, barra=False):
    return f'<div style="{M.it_css("hero_oscuro", px, col)}line-height:1.02;white-space:nowrap">{txt}</div>'
def conn(txt, px, col): return f'<div style="{R.POP}font-weight:300;font-size:{px}px;line-height:1.0;color:{col}">{txt}</div>'
def sup(txt, col, px=40): return f'<div style="{R.POP}font-weight:300;font-size:{px}px;line-height:1.36;color:{col};margin-top:44px;text-wrap:balance">{txt}</div>'
def slide(bg, lines, support, ref=None, top=None, bottom=225, logo_col='blanco', sup_pos=None, sup_col=A_, logo_a='tl'):
    tl = ''.join(lines)
    pos = f'top:{top}px' if top is not None else f'bottom:{bottom}px'
    body = (R._logo("principal", logo_col, logo_a) +
            f'<div id="tit" style="position:absolute;left:{m}px;right:{m}px;{pos}">{tl}' + (sup if sup_pos is None else '') + '</div>')
    return body
def build(i, bg, lines, support, ref=None, top=None, bottom=225, logo_col='blanco', sup_col=A_, sup_below=None, pending=False, rb=165):
    sp = sup(support, sup_col).replace('PLAN', '<span style="background:#CAD3DD;color:#2A3649;font-weight:400;padding:0 12px;border-radius:6px">PLAN</span>')
    inner = ''.join(lines)
    if sup_below is not None:
        blk = f'<div id="tit" style="position:absolute;left:{m}px;right:{m}px;top:{top}px">{inner}</div><div id="sup" style="position:absolute;left:{m}px;right:{m}px;bottom:{sup_below}px">{sp.replace("margin-top:44px;", "")}</div>'
    else:
        pos = f'top:{top}px' if top is not None else f'bottom:{bottom}px'
        blk = f'<div id="tit" style="position:absolute;left:{m}px;right:{m}px;{pos}">{inner}{sp}</div>'
    rf = f'<div style="position:absolute;left:{m}px;right:{m}px;bottom:{rb}px;{R.POP}font-weight:300;font-size:21px;line-height:1.3;color:{C_}">{ref}</div>' if ref else ''
    cont = f'<div style="position:absolute;right:{m}px;top:{(m+120) if i == 5 else m}px;{R.POP}font-weight:300;font-size:28px;letter-spacing:.08em;color:#fff;background:rgba(25,34,46,.62);padding:6px 18px;border-radius:20px">{i}/5</div>' if i > 1 else ''
    body = R._logo("principal", logo_col, "tr" if i == 5 else "tl") + blk + rf + cont + R._pill()
    return R._doc(body, M.foto(bg, None))
def L2(a, b): return (a, b)
PX2 = 100   # se ajusta al ancho de tinta de «péptido» de la v4 (ver main)
def bar(txt, fs): return '<div style="line-height:1.0;margin-top:26px">' + M.barra(txt, fs, M.it_css("hero_oscuro", fs, NVH), fondo=C_) + '</div>'
SL = {
 1: lambda: build(1, P1(), [conn('El plan de otra persona', 70, WH), bar('no es tu plan.', 116)], 'Péptidos, ejercicio y alimentación: lo mismo no funciona igual en todos.', top=330, sup_below=200, sup_col=WH, logo_col='blanco'),
 2: lambda: build(2, P2(), [hook('El péptido', PX2, C_), '<div style="padding-top:0">' + conn('del que todos', 64, WH) + '</div>', conn('hablan.', 64, WH)], 'Que le haya servido a alguien no significa que sea para ti. Es medicina, y se formula después de una consulta.', bottom=225, logo_col='navy').replace(f'left:{m}px;right:{m}px;bottom:225px', f'left:{m}px;right:{W-640}px;bottom:225px'),
 3: lambda: build(3, P3(), [hook('La rutina', 108, A_), conn('que viste en redes.', 72, WH)], 'Dos personas pueden entrenar igual y responder muy distinto. [1]', ref='[1] Bouchard C, et al. J Appl Physiol. 1999;87(3):1003-8.<br>doi:10.1152/jappl.1999.87.3.1003', bottom=300, sup_col=C_),
 4: lambda: build(4, P4(), [hook('La dieta', 130, C_), conn('de tu amiga.', 64, WH)], 'El mismo plato puede subirle el azúcar mucho más a una persona que a otra. [2]', ref='[2] Berry SE, et al. Nat Med. 2020;26(6):964-73.<br>doi:10.1038/s41591-020-0934-0', top=290, sup_below=300, sup_col=WH),
 5: lambda: build(5, P5(), [conn('¿Y el plan', 80, WH), hook('tuyo?', 150, C_)], 'Escribe PLAN en los comentarios y te ayudamos a agendar tu primera consulta.', bottom=225, sup_col=C_, logo_col='navy'),
}
MED = {1: (['El plan de otra persona'], '', 0, 0), 2: (['El péptido', 'del que todos', 'hablan.'], 'Que le haya', 22, 62), 3: (['La rutina', 'que viste en redes.'], 'Dos personas', 22, 62), 4: (['La dieta', 'de tu amiga.'], '', 22, 0), 5: (['¿Y el plan', 'tuyo?'], 'Escribe', 24, 62)}
async def main():
    async with async_playwright() as p:
        sys.path.insert(0, A); import _navegador; b = await _navegador.lanzar(p); pg = await b.new_page(viewport={'width': W, 'height': H})
        js = open('/home/user/lci-brand-system/feed-2026/build/medir_tit.js').read()
        global PX2
        await pg.set_content('<html><body></body></html>')
        ink = lambda t, px: pg.evaluate("""([t,px,css])=>{const d=document.createElement('div');d.style.cssText=css+'position:absolute;white-space:nowrap;font-size:'+px+'px';d.textContent=t;document.body.appendChild(d);const cs=getComputedStyle(d);const c=document.createElement('canvas').getContext('2d');c.font=cs.fontStyle+' '+cs.fontWeight+' '+px+'px '+cs.fontFamily;const m=c.measureText(t);return m.actualBoundingBoxLeft+m.actualBoundingBoxRight}""", [t, px, M.it_css('hero_oscuro', 150, '#fff')])
        w_pep = await ink('péptido', 150); w_el = await ink('El péptido', 150); PX2 = round(150 * w_pep / w_el, 1); print('ancho tinta «péptido» v4 a 150px =', round(w_pep), 'px  →  «El péptido» a', PX2, 'px')
        for i, f in SL.items():
            if i == 2: SL[2] = SL[2]

            if os.environ.get('ONLY') and str(i) not in os.environ['ONLY'].split(','): continue
            h = f(); h = h.replace('<style>.pill{', '<style>.pill,.pill span{font-size:20px !important;white-space:nowrap} .pill{gap:12px !important;padding:0 20px !important;', 1) if False else h
            open(SC + f'plan_{i}.html', 'w').write(h)
            await pg.set_content(h)
            try: await pg.wait_for_function('window.__lci_listo===true', timeout=6000)
            except Exception: await pg.wait_for_timeout(600)
            await pg.add_style_tag(content='.pill{font-size:19px !important;gap:10px !important;padding:0 28px !important;white-space:nowrap;justify-content:space-between !important} .pill span{font-size:19px !important;white-space:nowrap} .pill .wa,.pill .sep{flex:none !important}')
            await pg.wait_for_timeout(150)
            L, bd, tg, bg_ = MED[i]
            r = await pg.evaluate('(' + js + ')(' + json.dumps(L) + ',' + json.dumps(bd) + ',' + str(tg) + ',' + str(bg_) + ')')
            print(i, r)
            name = f'0{i}.png'
            await pg.locator('#lienzo').screenshot(path=OUT + name)
            open(SC + f'plan_{i}.html', 'w').write(await pg.content())       # HTML ya con los espaciados ajustados: es lo que audita el auditor
        await b.close()
asyncio.run(main())
