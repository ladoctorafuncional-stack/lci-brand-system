"""Historias del olfato · LCI ES/EN · 1080x1920 · §17 (bloque abajo, barra 1755-1811, margen 108, logo desde y=250). Espaciado 23/42/14. NO publicar.
Uso: python3 historias_olfato.py [1|2|3] [ES|EN]"""
import sys, os, re, json, asyncio
from historias_lci import *
import historias_lci as HL
from PIL import ImageFilter
OUT = FD + 'historias/olfato/'
KIT = os.environ.get('KIT', SC + 'scentaware16.jpg')      # Drive: «Fotos olfato para historias de la clinica» / Scentaware-16.jpg (no va al repo)
BN = BK + 'cientificas/cerebro-anatomico-inferior-2.jpg'; SI = BK + 'clinica/sillon-terapia-claro.jpg'
NVY = (16, 26, 44)
def tr(path, modo, crop=None):
    u = R.tratar(path, modo, crop); return Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB')
HL.body = lambda t, col, px=42: f'<div class="bd" style="{R.POP}font-weight:300;font-size:{px}px;line-height:1.42;color:{col};margin-top:48px;text-wrap:balance">{t}</div>'
def bg_kit():
    im = Image.open(KIT).convert('RGB'); s = W / im.width; im = im.resize((W, round(im.height * s)), Image.LANCZOS)
    top = 150; cv = Image.new('RGB', (W, H)); cv.paste(im, (0, top))
    cv.paste(im.crop((0, 0, W, 1)).resize((W, top + 4)).filter(ImageFilter.GaussianBlur(6)), (0, 0)); cv.paste(im, (0, top))
    bot = top + im.height; cv.paste(im.crop((0, im.height - 1, W, im.height)).resize((W, H - bot + 4)).filter(ImageFilter.GaussianBlur(6)), (0, bot - 2))
    a = arr(cv); a = ramp(a, 0, 1000/H, .32, NVY, False); a = ramp(a, 900/H, 1450/H, .90, NVY, False); return a
def bg_brain():
    im = tr(BN, 'natural'); sz = 900; im = im.resize((sz, sz), Image.LANCZOS); c0 = tuple(int(v) for v in np.asarray(im.crop((0, 0, 40, 40))).reshape(-1, 3).mean(0))
    cv = Image.new('RGB', (W, H), c0); mk = Image.new('L', (sz, sz), 255); d = ImageDraw.Draw(mk); mk = mk.filter(ImageFilter.GaussianBlur(1))
    f = 90; g = np.ones((sz, sz)); ramp1 = np.clip(np.minimum(np.arange(sz), np.arange(sz)[::-1]) / f, 0, 1)
    g = np.minimum(ramp1[None, :], ramp1[:, None]); mk = Image.fromarray((g * 255).astype('uint8'))
    cv.paste(im, ((W - sz) // 2, 300), mk); return arr(cv)
def bg_sillon():
    a = arr(cover(SI, None, (1.0, .5))); a = ramp(a, 700/H, 1300/H, .86, NVY, False); a = ramp(a, 0, 560/H, .55, NVY, True); return a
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
BG = {1: bg_kit, 2: bg_brain, 3: bg_sillon}
STY = {1: dict(hpx=78, cpx=48, bot=213), 2: dict(hpx=190, cpx=48, bot=213, light=True, hc='#2A3649'), 3: dict(hpx=78, cpx=48, bot=213)}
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
                path = f'{OUT}{lang}-olfato-{n}.png'; os.makedirs(OUT, exist_ok=True); await pg.locator('#lienzo').screenshot(path=path)
                print(path, r, 'bloque', box)
        await b.close()
asyncio.run(main(sys.argv[1:]))
