"""Carolina Rodríguez MD — 9 ene 2027, 6:45 AM: carrusel «Tres conferencias mías» (4 láminas, 1080×1350). Fotos reales de la Dra. (no se toca cara, cuerpo, pelo ni ropa;
solo encuadre, luz y tinte). Las fotos ORIGINALES viven en el Drive privado, no en este repo público: FOTOS_09ENE=<carpeta con b01.jpg b02.jpg b03.jpg>. NO publicar."""
import os; os.environ['NOMAIN'] = '1'
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_perfil_04ene import *
import cv2
FD = os.environ.get('FOTOS_09ENE', '/tmp/claude-0/s/972431650956/scratchpad/br/')
OUTD = '/home/user/lci-brand-system/feed-2026/perfil-CR/09-ene/'
NAVY = (24, 33, 47)
def crop_to(path, box):
    """box en fracciones (x0,y0,x1,y1) de la foto original, razón 4:5; se reduce a 1080×1350."""
    im = Image.open(path).convert('RGB'); w, h = im.size
    c = im.crop((round(box[0]*w), round(box[1]*h), round(box[2]*w), round(box[3]*h)))
    return c.resize((W, H), Image.LANCZOS)
def hk(txt, px, col): return f'<div class="hk" style="{M.it_css("hero_oscuro", px, col)}line-height:1.18;white-space:nowrap">{txt}</div>'
def cn(txt, px, col): return f'<div style="{R.POP}font-weight:300;font-size:{px}px;line-height:1.18;color:{col}">{txt}</div>'
def pr(txt, px, col, w=None, shadow=False):
    return f'<div style="{R.POP}font-weight:300;font-size:{px}px;line-height:1.44;color:{col};{"max-width:%dpx;"%w if w else ""}text-wrap:balance;{"text-shadow:0 1px 10px rgba(9,14,24,.5);" if shadow else ""}">{txt}</div>'
def gap(px): return f'<div style="height:0;margin-top:{px}px"></div>'
def bloque(inner, top=None, bottom=None, left=m, right=m):
    pos = f'top:{top}px' if top is not None else f'bottom:{bottom}px'
    return f'<div id="tit" style="position:absolute;left:{left}px;right:{right}px;{pos}">{inner}</div>'
CP = dict(c=62, h=104, p=36)     # conector, gancho, párrafo
# ── 1 · portada: ella con el micrófono (foto 01, sin voltear: tiene letras) ──
def l1(g=(0, 0, 0, 0)):
    im = crop_to(FD + 'b01.jpg', (0.10, 0.0973, 0.10 + 0.705, 0.0973 + 0.66094))
    a = arr(im); a = sh(a, .0, .22, .78, NAVY, up=True); a = sh(a, .50, .90, .93, NAVY); bg = out(a)
    t = bloque(cn('Un congreso.', CP['c'], '#fff') + gap(g[0]) + hk('Tres', CP['h'], '#fff') + gap(g[1]) + hk('conferencias mías.', CP['h'], '#fff') + gap(g[2]) + pr('Barranquilla, septiembre de 2026.', CP['p'], '#fff', shadow=True), bottom=135)
    return doc(bg, t)
# ── 2 · clara: las cuatro uchuvas, fondo de beige a blanco azulado frío ──
def uch():
    im = Image.open(BK + 'nuevas-2026-10-25/Gemini_Generated_Image_mvqsyimvqsyimvqs.jpg').convert('RGB'); a = np.asarray(im).astype(float)/255.
    hsv = cv2.cvtColor((a*255).astype('uint8'), cv2.COLOR_RGB2HSV).astype(float)
    s = hsv[..., 1]/255.; fr = np.clip((s - .30)/.18, 0, 1); fr = cv2.GaussianBlur(cv2.dilate(fr, np.ones((5, 5))), (0, 0), 1.6)
    lum = a @ np.array([.299, .587, .114]); ref = np.percentile(lum[:300], 50); k = np.clip(lum/ref, 0, 1.2)
    cool = np.array([246, 249, 253])/255.; bgc = cool[None, None, :]*k[..., None]**1.15
    out_ = a*fr[..., None] + bgc*(1 - fr[..., None])
    return Image.fromarray((np.clip(out_, 0, 1)*255).astype('uint8'))
def l2(g=(0, 0, 0), dy=110, esc=.64):
    im = uch(); sw = round(im.width*esc); sh_ = round(im.height*esc); im = im.resize((sw, sh_), Image.LANCZOS)
    canvas = np.ones((H, W, 3))*np.array([246, 249, 253])/255.
    # fila de uchuvas: y≈1385 (en el original) → y destino ≈ 930+dy; se prolonga el borde lateral (fondo liso) hasta llenar el ancho
    fy = round(1385*esc); oy = 930 + dy - fy; ox = (W - sw)//2
    a = np.asarray(im).astype(float)/255.
    big = np.ones((H, sw, 3))*0
    # recorte vertical y relleno por réplica del borde (arriba/abajo)
    y0 = max(0, -oy); y1 = min(sh_, H - oy)
    big = np.concatenate([np.repeat(a[:1], max(0, oy), 0), a[y0:y1], np.repeat(a[-1:], max(0, H - (oy + sh_)), 0)], 0)[:H]
    canvas = np.concatenate([np.repeat(big[:, :1], ox, 1), big, np.repeat(big[:, -1:], W - sw - ox, 1)], 1)
    canvas = cv2.GaussianBlur(canvas.astype('float32'), (0, 0), 0.0001) if False else canvas
    bg = out(canvas)
    t = bloque(cn('Hablé de', CP['c'], NV) + gap(g[0]) + hk('metabolismo,', 140, NV) + gap(g[1]) + pr('y de cómo lo que comes, cuánto y cuándo puede influir en la forma en que envejeces.', CP['p'], NV, 864), top=330)
    return doc(bg, t, True, 'navy')
# ── 3 · auditorio (foto 02, 960×1280: no se acerca más del ancho completo) ──
def l3(g=(0, 0, 0)):
    im = Image.open(FD + 'b02.jpg').convert('RGB'); s = W/im.width; im = im.resize((W, round(im.height*s)), Image.LANCZOS)
    y0 = 0; im = im.crop((0, y0, W, y0 + H)); a = arr(im); a = sh(a, .0, .24, .80, NAVY, up=True); a = sh(a, .52, .86, .88, NAVY); bg = out(a)
    t = bloque(cn('Hablé del', CP['c'], '#fff') + gap(g[0]) + hk('cerebro,', 150, '#fff') + gap(g[1]) + pr('y de cuidar los años en que tu mente funciona bien.', CP['p'], '#fff', 800, True), bottom=135)
    return doc(bg, t)
# ── 4 · cierre: ella con la escarapela (foto 03, al derecho) ──
def l4(g=(0, 0, 0, 0), off=0.5):
    im = Image.open(FD + 'b03.jpg').convert('RGB'); s = W/im.width; im = im.resize((W, round(im.height*s)), Image.LANCZOS)
    y0 = round((im.height - H)*off); im = im.crop((0, y0, W, y0 + H)); a = arr(im)
    a = sh(a, .0, .22, .72, NAVY, up=True)
    # el texto va abajo a la izquierda: velo navy suave en diagonal, que también apaga las marcas de abajo (Formulabs)
    yy, xx = np.mgrid[0:H, 0:W]; t_ = np.clip((yy/H - .38)/.26, 0, 1)*np.clip(1 - xx/W*.50, 0, 1); t_ = t_*t_*(3 - 2*t_)*.95
    t2 = np.clip((yy/H - .76)/.20, 0, 1); t2 = t2*t2*(3 - 2*t2)*.93; t_ = np.maximum(t_, t2)
    a = a*(1 - t_[..., None]) + np.array(NAVY)/255.*t_[..., None]; bg = out(a)
    t = bloque(cn('Y de', CP['c'], '#fff') + gap(g[0]) + hk('inflamación', 88, '#fff') + gap(g[1]) + hk('silenciosa.', 88, '#fff') + gap(g[2]) + pr('La que acompaña al<br>envejecimiento sin avisar.', CP['p'], '#fff', 460, True), bottom=135, right=500)
    return doc(bg, t)
SL = {'01': l1, '02': l2, '03': l3, '04': l4}
async def render(keys=None, G=None):
    async with async_playwright() as p:
        import _navegador; b = await _navegador.lanzar(p); pg = await b.new_page(viewport={'width': W, 'height': H}); res = {}
        for k, f in SL.items():
            if keys and k not in keys: continue
            h = f(**({'g': G[k]} if G and k in G else {}))
            await pg.set_content(h)
            try: await pg.wait_for_function('window.__lci_listo===true', timeout=6000)
            except Exception: await pg.wait_for_timeout(600)
            await pg.wait_for_timeout(150); await pg.locator('#lienzo').screenshot(path=f'{OUTD}{k}.png'); res[k] = h
        await b.close(); return res


G = {'01': (-11, -17, 37), '02': (-27, 34), '03': (-35, 34), '04': (-15, 4, 21)}
if __name__ == '__main__': asyncio.run(render(sys.argv[1:] or None, G))
