"""Carolina Rodríguez MD · arreglos Encargo 4 (28-dic): perfil 4 ene (4 láminas) y 8 ene (2 láminas).
Fotos más claras y con su color, a los cuatro bordes; sin [n] ni palabra sola al final; aire entre titular, párrafo y referencia; referencia en zona limpia. NO publicar."""
import os; os.environ['NOMAIN'] = '1'
import sys, asyncio; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_perfil_04ene import *
from PIL import ImageFilter
import auditar_pieza as AP
NAVY = (24, 33, 47)
GAPX = {}
def shiftr(im, dy):
    a = np.asarray(im).astype(float)/255.; top = a[1:dy+1][::-1]
    return np.concatenate([top, a[:H-dy]], 0)
def shift(im, dy):
    """corre la foto hacia abajo dy px y prolonga su borde superior con su propia fila (sin IA)"""
    a = np.asarray(im).astype(float)/255.; top = np.repeat(a[:1], dy, 0)
    top = np.asarray(Image.fromarray((top*255).astype('uint8')).filter(ImageFilter.GaussianBlur(4))).astype(float)/255.
    return np.concatenate([top, a[:H-dy]], 0)
def shiftx(im, dx):
    """corre la foto a la derecha dx px; el borde izquierdo se prolonga reflejando su propia franja (sin IA)"""
    a = np.asarray(im).astype(float)/255.; left = a[:, 1:dx+1][:, ::-1]
    return np.concatenate([left, a[:, :W-dx]], 1)
def spc(px): return f'<div style="height:{max(px,0)}px;margin-top:{min(px,0)}px;display:flow-root"></div>'
def sp2(txt, col, px, mt, w, lh): return f'<div style="{R.POP}font-weight:300;font-size:{px}px;line-height:{lh:.4f};color:{col};margin-top:{mt}px;max-width:{w}px;text-wrap:balance">{txt}</div>'
def refx(txt, col='#fff', bottom=196, shadow=True):
    sd = f'text-shadow:0 1px 8px rgba(9,14,24,.55);' if shadow else ''
    return f'<div style="position:absolute;left:{m}px;right:{m}px;bottom:{bottom}px;{R.POP}font-weight:400;font-size:25px;line-height:1.34;color:{col};{sd}">{txt}</div>'
def q1(P):
    im = put(dec(R.tratar(CI+'dra-carolina/atendiendo/consulta-ejecutivo-resultados.jpg', 'frio')), (0.5, 0.5))
    a = shiftr(im, 170); a = sh(a, .0, .42, .88, NAVY, up=True); a = sh(a, .90, 1.0, .30, NAVY); bg = out(a)
    t = blk(f'<div id="tit">{conn("«Salieron normales.»", 54, "#fff")}{spc(P['g'])}{hook("¿Y óptimos?", 112, "#fff")}</div>', 'top:272px')
    return doc(bg, t)
def q2(P):
    im = put(Image.open(CI+'cientificas/manos-laboratorio.jpg').convert('RGB'), (0.42, 0.5))
    a = arr(im); a = sh(a, .30, .58, .88, NAVY); bg = out(a)
    t = blk(f'<div id="tit">{conn("Normal quiere decir", 56, "#fff")}{spc(P['g'])}{hook("frecuente.", 172, "#CAD3DD")}{sp2("El rango del laboratorio suele reunir al 95 % central de una población. No dice que ese valor sea el mejor para ti [1].", "#fff", 34, P['mt'], 880, P['lh'])}</div>', 'top:540px')
    return doc(bg, t + refx(REF))
def q3(P):
    src = Image.open('/home/user/lci-brand-system/feed-2026/fotos/pacientes/Gemini_Generated_Image_qg402aqg402aqg40.jpg').convert('RGB'); k = 0.72; r = max(W / src.width, H / src.height) * k
    sm = np.asarray(src.resize((round(src.width*r), round(src.height*r)), Image.LANCZOS)).astype(float)
    fade = np.clip(np.arange(sm.shape[1]) / 170.0, 0, 1)[None, :, None]; sm = 255 - (255 - sm) * fade       # el borde izquierdo se funde en el blanco
    can = np.ones((H, W, 3)) * 255; xo = 220 + W - sm.shape[1]; sw = sm[:H - 350, :W - xo]; can[350:350 + sw.shape[0], xo:xo + sw.shape[1]] = sw;     sat = can.max(2) - can.min(2); yy, xx = np.mgrid[0:H, 0:W]
    box = np.clip(1 - np.maximum(np.abs(xx - 580) - 90, 0) / 40, 0, 1) * np.clip(1 - np.maximum(np.abs(yy - 860) - 105, 0) / 40, 0, 1)
    pale = np.clip((150 - sat) / 60, 0, 1) * box; can = can * (1 - pale[..., None]) + 255 * pale[..., None]       # borra la celula palida cortada; la celula grande y la pequena de abajo quedan
    bg = out(can / 255.)
    t = blk(f'<div id="tit"><div style="display:flex;align-items:baseline;gap:20px">{conn("De 17 a", 70, NV)}{hook("13.", 230, NV)}</div>{sp2("Una hemoglobina de 13 g/dL en un hombre cabe en el rango. Si antes tenía 17, algo cambió [1].", NV, 34, P['mt'], 520, P['lh'])}</div>', 'top:190px')
    r2 = f'<div style="position:absolute;left:{m}px;width:450px;top:950px;{R.POP}font-weight:400;font-size:25px;line-height:1.34;color:{NV}">{REF}</div>'
    return doc(bg, t + r2, True, 'navy')
def q4(P):
    im = put(Image.open(GE+'NC-wearable-muneca.jpg').convert('RGB'), (0.5, 0.5))
    a = shift(im, 150); a = sh(a, .0, .46, .55, (20, 27, 38), up=True); a = sh(a, .86, 1.0, .35, (20, 27, 38)); bg = out(a)
    t = blk(f'<div id="tit">{conn("Compárate", 54, "#fff")}{spc(P['g'])}{hook("contigo.", 140, "#fff")}{sp2("Guarda tus exámenes viejos y llévalos a tu próxima consulta.", "#fff", 34, P['mt'], 400, P['lh'])}</div>', 'top:290px')
    return doc(bg, t)
REF8 = '[1] Califf RM. Exp Biol Med (Maywood). 2018;243(3):213-21. doi:10.1177/1535370217750088'
def w1(P):
    im = put(dec(R.tratar(glob.glob(CI+'nuevas-2026-10-25/Gemini_Generated_Image_gm0vlt*.jpg')[0], 'frio')), (0.5, 0.0))
    a = shift(im, 120)*0.62 + np.array(NAVY)/255.*0.38; a = sh(a, .0, .46, .55, NAVY, up=True); a = sh(a, .82, 1.0, .5, NAVY); bg = out(a)
    t = blk(f'<div id="tit">{hook("Biomarcador", 132, "#fff")}{sp2("Una característica del cuerpo que se mide y sirve como señal: de cómo funciona, de una enfermedad o de la respuesta a un tratamiento [1].", "#fff", 34, P['mt'], 880, P['lh'])}</div>', 'top:276px')
    return doc(bg, t + refx(REF8, '#fff', 196).replace(f'bottom:196px', 'top:690px'))
def w2(P):
    im = put(Image.open('/home/user/lci-brand-system/feed-2026/fotos/pacientes/Gemini_Generated_Image_7lixfs7lixfs7lix (1).jpg').convert('RGB'), (0.5, 0.5))
    a = shiftx(im, 170); xg = np.clip(1 - np.arange(W)/ (W*.48), 0, 1)[None, :, None]; a = a*(1-.9*xg) + np.array(NAVY)/255.*.9*xg; a = sh(a, .55, .86, .88, NAVY); a = sh(a, .0, .30, .95, NAVY, up=True); bg = out(a)
    t = blk(f'<div id="tit">{conn("Un número solo", 50, "#fff")}{spc(P['g1'])}{hook("no es una", 84, "#fff")}{spc(P['g2'])}{hook("respuesta.", 84, "#fff")}</div>', 'top:640px')
    p = f'<div style="position:absolute;left:{m}px;right:{m}px;top:{P['pt']}px;{R.POP}font-weight:300;font-size:34px;line-height:{P['lh']:.4f};color:#fff;text-wrap:balance">Un biomarcador puede diagnosticar, avisar un riesgo o mostrar si un tratamiento funciona. Antes de pedirlo, hay que saber para cuál de las tres [1].</div>'
    return doc(bg, t + p + refx(REF8, '#fff', 150))
SL = {k: v for k, v in {'4/01': q1, '4/02': q2, '4/03': q3, '4/04': q4, '8/01': w1, '8/02': w2}.items() if k in os.environ.get('ONLY', '4/01,4/02,4/03,4/04,8/01,8/02').split(',')}
DEF = {'4/01': {'g': 16}, '4/02': {'g': 18, 'mt': 76, 'lh': 1.36}, '4/03': {'mt': 40, 'lh': 1.36}, '4/04': {'g': 14, 'mt': 40, 'lh': 1.36},
       '8/01': {'mt': 40, 'lh': 1.36}, '8/02': {'g1': 14, 'g2': 0, 'pt': 938, 'lh': 1.36}}
GAPS = {'4/01': ['g'], '4/02': ['g'], '4/03': [], '4/04': ['g'], '8/01': [], '8/02': ['g1', 'g2']}
CPAR = {'4/02': 'mt', '4/03': 'mt', '4/04': 'mt', '8/01': 'mt', '8/02': 'pt'}
FS = 34
def ok(med, k):
    b = med.get('b_renglones_titulo', []); c = med.get('c_titulo_parrafo'); d = med.get('d_renglones_parrafo', [])
    return all(20 <= g <= 26 for g in b) and (c is None or 38 <= c <= 46) and all(10 <= g <= 18 for g in d)
async def main2():
    async with async_playwright() as p:
        import _navegador; b = await _navegador.lanzar(p); pg = await b.new_page(viewport={'width': W, 'height': H})
        for k, f in SL.items():
            d, n = k.split('/'); od = f'/home/user/lci-brand-system/feed-2026/perfil-CR/0{d}-ene'; os.makedirs(od, exist_ok=True)
            P = dict(DEF[k]); tmp = f'/tmp/claude-0/s/972431650956/scratchpad/fix_{d}{n}.png'; o = f'/tmp/claude-0/s/972431650956/scratchpad/aud_{d}{n}.png'
            for it in range(8):
                html = f(P); await pg.set_content(html)
                try: await pg.wait_for_function('window.__lci_listo===true', timeout=6000)
                except Exception: await pg.wait_for_timeout(600)
                await pg.add_style_tag(content='.pill{font-size:20px !important;gap:12px !important;padding:0 20px !important;white-space:nowrap} .pill span{font-size:20px !important;white-space:nowrap}')
                await pg.wait_for_timeout(150); await pg.locator('#lienzo').screenshot(path=tmp)
                r_ = await AP.auditar_pagina(pg, o); med = AP.MEDIDAS.get(o, {}); print(k, it, P, med)
                if ok(med, k): break
                bg_ = med.get('b_renglones_titulo', [])
                for pn, g in zip(GAPS[k], bg_): P[pn] = round(P[pn] + (23 - g) * 0.9)
                c = med.get('c_titulo_parrafo')
                if c is not None and k in CPAR and not 38 <= c <= 46: P[CPAR[k]] = round(P[CPAR[k]] + (42 - c) * 0.9)
                dd = med.get('d_renglones_parrafo', [])
                if dd and 'lh' in P and not all(10 <= g <= 18 for g in dd): P['lh'] = round(P['lh'] + (14 - sum(dd)/len(dd)) / FS * 0.9, 4)
            import shutil; shutil.copy(tmp, f'{od}/{n}.png'); HT[k] = html
            print(k, 'FINAL', [x[:110] for x in r_])
        await b.close()
HT = {}
asyncio.run(main2())
