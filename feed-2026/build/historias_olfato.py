"""Historias del olfato · LCI ES/EN · 1080x1920 · §17 (bloque abajo, barra 1755-1811, margen 108, logo desde y=250). Espaciado 23/42/14. NO publicar.
Uso: python3 historias_olfato.py [1|2|3] [ES|EN]"""
import sys, os, re, json, asyncio
from historias_lci import *
import historias_lci as HL
from PIL import ImageFilter
OUT = FD + 'historias/olfato/'
KIT = os.environ.get('KIT', SC + 'scentaware16.jpg')      # Drive: «Fotos olfato para historias de la clinica» / Scentaware-16.jpg (no va al repo)
PF = BK + 'nuevas-2026-10-25/Gemini_Generated_Image_lfd176lfd176lfd1.jpg'; BN = BK + 'cientificas/cerebro-anatomico-inferior-2.jpg'; SI = BK + 'clinica/sillon-terapia-claro.jpg'
NVY = (16, 26, 44)
def tr(path, modo, crop=None):
    u = R.tratar(path, modo, crop); return Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB')
HL.body = lambda t, col, px=42: f'<div class="bd" style="{R.POP}font-weight:300;font-size:{px}px;line-height:1.42;color:{col};margin-top:48px;text-wrap:balance">{t}</div>'
def _ext(im, ox, oy):
    """Coloca im en (ox,oy) y prolonga el borde con color liso (réplica + desenfoque fuerte fuera de la foto) fundido en ~60 px: sin rayas ni línea de unión."""
    import cv2
    a = np.asarray(im.convert('RGB')); h, w = a.shape[:2]
    big = cv2.copyMakeBorder(a, max(oy, 0), max(H - oy - h, 0), max(ox, 0), max(W - ox - w, 0), cv2.BORDER_REPLICATE).astype(np.float32)
    far = cv2.GaussianBlur(big, (0, 0), 70)
    m = np.zeros(big.shape[:2], np.float32); m[max(oy, 0):max(oy, 0) + h, max(ox, 0):max(ox, 0) + w] = 1
    m = cv2.GaussianBlur(cv2.erode(m, np.ones((141, 141))), (0, 0), 55)[..., None]
    return Image.fromarray(np.clip(big * m + far * (1 - m), 0, 255).astype('uint8')[:H, :W])
def bg_kit():
    im = Image.open(KIT).convert('RGB'); s = W / im.width; im = im.resize((W, round(im.height * s)), Image.LANCZOS)
    a = arr(_ext(im, 0, 150)); a = ramp(a, 0, 1000/H, .32, NVY, False); a = ramp(a, 900/H, 1450/H, .90, NVY, False); return a
def bg_brain():
    im = tr(BN, 'natural'); sz = 900; im = im.resize((sz, sz), Image.LANCZOS)
    a = np.asarray(im).astype(float); cl = np.repeat(np.asarray(Image.fromarray(a[:, :14].mean(1, keepdims=True).astype('uint8')).filter(ImageFilter.GaussianBlur(6))).astype(float), sz, 1)
    xx = np.arange(sz)[None, :, None] / sz; t = np.clip((xx - .55) / .4, 0, 1); t = t * t * (3 - 2 * t)      # la sombra del suelo se desvanece hacia el fondo limpio antes del borde
    t2 = np.clip((.12 - xx) / .12, 0, 1); t2 = t2 * t2 * (3 - 2 * t2); t = np.maximum(t, t2)
    im = Image.fromarray((a * (1 - t) + cl * t).astype('uint8'))
    return arr(_ext(im, (W - sz) // 2, 300))
def bg_perfil():
    im = Image.open(PF).convert('RGB'); s = max(W / im.width, H / im.height); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    a = arr(im.crop(((im.width - W) // 2, 0, (im.width - W) // 2 + W, H)))
    a = ramp(a, 1000/H, 1500/H, .55, NVY, False); return a
def b3(t, px, col=None): return f'<div style="font-size:{px}px">{t}</div>'
def it(t, px): return f'<div style="font-style:italic;font-size:{px}px;margin-top:36px">{t}</div>'
P = {
 1: {'ES': dict(c=['Tu olfato también habla'], h=['de tu cerebro.'], b='Por eso lo medimos.', bpx=40),
     'EN': dict(c=['Your sense of smell also speaks'], h=['for your brain.'], b='That is why we measure it.', bpx=40)},
 2: {'ES': dict(c=[], h=['×2'], b='<div style="font-size:48px;line-height:1.2">el riesgo de deterioro cognitivo.</div><div style="font-size:34px;margin-top:30px">Oler menos se asoció al doble de riesgo en 48 publicaciones con 37.783 personas.</div><div style="font-size:28px;margin-top:30px">Yeo et al. Int Forum Allergy Rhinol 2025</div>', bpx=34),
     'EN': dict(c=[], h=['×2'], b='<div style="font-size:48px;line-height:1.2">the risk of cognitive decline.</div><div style="font-size:34px;margin-top:30px">Reduced smell was linked to twice the risk across 48 papers and 37,783 people.</div><div style="font-size:28px;margin-top:30px">Yeo et al. Int Forum Allergy Rhinol 2025</div>', bpx=34)},
 3: {'ES': dict(c=['Es una señal,'], h=['no un diagnóstico.'], b='<div style="font-size:34px">La edad y la congestión también bajan el olfato. Por eso lo leemos junto a tu historia.</div>' + it('Agenda tu valoración.', 36), bpx=34),
     'EN': dict(c=['It is a signal,'], h=['not a diagnosis.'], b='<div style="font-size:34px">Age and congestion also reduce smell. That is why we read it alongside your history.</div>' + it('Book your assessment.', 36), bpx=34)},
}
BG = {1: bg_kit, 2: bg_brain, 3: bg_perfil}
STY = {1: dict(hpx=78, cpx=48, bot=213), 2: dict(hpx=190, cpx=48, bot=213, light=True, hc='#2A3649'), 3: dict(hpx=78, cpx=48, bot=213, lpos=os.environ.get('LP', 'tl'))}
async def main(sel):
    async with async_playwright() as p:
        import _navegador; b = await _navegador.lanzar(p); pg = await b.new_page(viewport={'width': W, 'height': H}); js = open(FD + 'build/medir_tit.js').read()
        for n in (1, 2, 3):
            for lang in ('ES', 'EN'):
                if sel and f'{n}' not in sel[:1] or (len(sel) > 1 and lang != sel[1]): continue
                S = dict(P[n][lang]); S.update(STY[n]); S['bg'] = BG[n]
                h = HL.make_html(S, lang); await pg.set_content(h)
                try: await pg.wait_for_function('window.__lci_listo===true', timeout=6000)
                except Exception: await pg.wait_for_timeout(600)
                await pg.add_style_tag(content='.pill{font-size:19px !important;gap:10px !important;padding:0 28px !important;white-space:nowrap;justify-content:space-between !important} .pill span{font-size:19px !important;white-space:nowrap}')
                await pg.wait_for_timeout(150)
                lines = [re.sub('<[^>]+>', '', t) for t in S['c'] + S['h']]; first = re.sub('<[^>]+>', '', S['b'])[:14]
                r = await pg.evaluate('(' + js + ')(' + json.dumps(lines) + ',' + json.dumps(first) + ',23,42)')
                box = await pg.evaluate("(()=>{const e=document.getElementById('tit').getBoundingClientRect();return [Math.round(e.top),Math.round(e.bottom)]})()")
                path = f'{OUT}{lang}-olfato-{n}-v2.png'; os.makedirs(OUT, exist_ok=True); await pg.locator('#lienzo').screenshot(path=path)
                print(path, r, 'bloque', box)
        await b.close()
asyncio.run(main(sys.argv[1:]))
