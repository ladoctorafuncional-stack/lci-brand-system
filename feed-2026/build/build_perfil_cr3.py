"""Perfil CR — 07-ene (5 láminas, ejercicio) y 10-ene (4 láminas, por qué fundé mi clínica). BORRADOR sin aprobar. No publicar."""
import base64, io, json
src = open('/home/user/lci-brand-system/feed-2026/build/build_perfil_cr2.py').read()
HSC={'cero.':250}
src=src.replace('fs=fit(hook,140)','fs=HSC.get(hook) or fit(hook,140)')
CUR={'c':'#FFFFFF'}
HC=lambda: CUR['c']
assert src.count('fs,CREAM)')==1 and src.count('else CREAM)')==1
src=src.replace('fs,CREAM)','fs,HC())').replace('else CREAM)','else HC())')
exec(src[:src.index('POST1=[')])          # reutiliza el motor y los helpers (L, cover, F, V, fit, contador…)
from PIL import Image, ImageDraw
BANK = '/home/user/lci-brand-system/plugins/lci-fotos/skills/lci-banco-fotos/fotos/'
CRED = '/home/user/lai-brand-system/brand/credenciales/'
BASE = '/home/user/lci-brand-system/feed-2026/perfil-CR/'
SC = '/tmp/claude-0/s/972431650956/scratchpad/'
def B(path, modo, crop=None, bl=0): return M.foto(R.tratar(path, modo, crop=crop, blur=bl), None)

def contador_n(h, n, tot):
    c = f'<div style="position:absolute;right:{m}px;top:{m}px;font-family:Poppins,sans-serif;font-weight:300;font-size:28px;letter-spacing:.08em;color:#fff;z-index:5;background:rgba(25,34,46,.62);padding:6px 18px;border-radius:20px">{n}/{tot}</div>'
    return re.sub(r'(<[^>]*id="lienzo"[^>]*>)', lambda mm: mm.group(1) + c, h, 1)

# ── credenciales: sellos en círculo (mismo tamaño) + logo Kharrazian ──
def _uri(im):
    b = io.BytesIO(); im.save(b, 'PNG'); return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()
def sello(ruta, d=150):
    im0 = Image.open(CRED + ruta).convert('RGBA'); bg = Image.new('RGBA', im0.size, (255, 255, 255, 255)); bg.alpha_composite(im0)
    x0, y0, x1, y1 = bg.convert('L').point(lambda v: 255 if v < 110 else 0).getbbox()
    cx, cy, r = (x0 + x1) // 2, (y0 + y1) // 2, max(x1 - x0, y1 - y0) // 2 + 3
    c = bg.crop((cx - r, cy - r, cx + r, cy + r)).resize((d * 2, d * 2), Image.LANCZOS)
    mk = Image.new('L', (d * 8, d * 8), 0); ImageDraw.Draw(mk).ellipse([0, 0, d * 8 - 1, d * 8 - 1], fill=255)
    c.putalpha(mk.resize((d * 2, d * 2), Image.LANCZOS)); return c
def creds(bottom):
    af = sello('afmc/sello-afmc-advanced-functional-medicine-clinician-trim.png'); cf = sello('cfmc/sello-cfmc-certified-functional-medicine-clinician-trim.png')
    kh = Image.open(CRED + 'kharrazian-institute/logo-horizontal-navy-trim.png').convert('RGBA'); kh = kh.resize((330, round(kh.height * 330 / kh.width)), Image.LANCZOS)
    kh = kh.resize((kh.width * 2, kh.height * 2), Image.LANCZOS) if False else kh
    img = lambda i, w, h: f'<img src="{_uri(i)}" style="width:{w}px;height:{h}px;display:block">'
    row = img(af, 150, 150) + img(cf, 150, 150) + img(kh, kh.width, kh.height)
    return (f'<div style="position:absolute;left:{m}px;right:{m}px;bottom:{bottom}px;height:190px;border-radius:24px;background:rgba(237,229,218,.96);'
            f'display:flex;align-items:center;justify-content:center;gap:44px;z-index:5;box-shadow:0 10px 40px rgba(0,0,0,.25)">{row}</div>')
def refs(txt, bottom):
    return (f'<div style="position:absolute;left:{m}px;right:{m}px;bottom:{bottom}px;z-index:5;font-family:Poppins,sans-serif;font-weight:300;font-size:21px;'
            f'line-height:1.35;color:#d9d3c7">{txt}</div>')
def add(h, extra):
    return re.sub(r'(<[^>]*id="lienzo"[^>]*>)', lambda mm: mm.group(1) + extra, h, 1)

# fondo del retrato recortado de ella (la foto no se toca; solo se compone sobre un fondo navy)
def retrato_fondo():
    ph = Image.open(DB + 'dra-de-pie-sin-fondo.png').convert('RGBA'); s = R.H / ph.height; ph = ph.resize((round(ph.width * s), R.H), Image.LANCZOS)
    bg = Image.new('RGB', (R.W, R.H)); d = ImageDraw.Draw(bg)
    for y in range(R.H):
        t = y / R.H; d.line([(0, y), (R.W, y)], fill=(round(52 - 30 * t), round(66 - 38 * t), round(86 - 50 * t)))
    bg = bg.convert('RGBA'); bg.alpha_composite(ph, ((R.W - ph.width) // 2, 0)); p = SC + 'retrato_dra.jpg'; bg.convert('RGB').save(p, quality=95); return p

W7 = BANK + 'lifestyle/'
POST3 = [
 lambda: cover('«No hago ejercicio»<br>no significa', 'cero.', None, '', B(W7 + 'ia-corredor-presidenta-v.jpg', 'azul')),
 lambda: L('', '25.241', 'personas que no hacían ejercicio, con acelerómetro, 6,9 años [1].', FXB('mesh_oscuro'), al='left', y=.30, hs=250, bw=42,
           veil="linear-gradient(0deg,rgba(14,18,26,.0),rgba(14,18,26,.0))"),
 lambda: L('', '3', 'ráfagas intensas al día, de 1 o 2 minutos.', B(W7 + 'ia-corredora-terraza-poblado.jpg', 'claro', (0.2, 0, 1, 1), 16), light=True, al='left', y=.26, hs=380, bw=46),
 lambda: L('', '38 a 40 %', 'menos riesgo de muerte.<br>Es una asociación, no prueba causa.', B(W7 + 'ia-corredor-presidenta-h1.jpg', 'bw', (0.25, 0, 0.95, 1), 10), al='left', y=.30, hs=190, bw=42,
           veil="linear-gradient(90deg,rgba(14,18,26,.9),rgba(14,18,26,.75) 70%,rgba(14,18,26,.55))"),
 lambda: L('¿Dónde están', 'tus tres?', 'Con síntomas o enfermedad del corazón, consulta antes.', FXB('mesh_oscuro'), al='left', y=.34, hs=170, bw=40,
           veil="linear-gradient(0deg,rgba(14,18,26,.0),rgba(14,18,26,.0))"),
]
POST4 = [
 lambda: cover('Por qué fundé', 'mi clínica.', None, '', M.foto(R.tratar(retrato_fondo(), 'natural'), None)),
 lambda: L('Quería', 'comprobarlo.', 'Medicina funcional que se pudiera medir, no solo creer.', B(BANK + 'clinica/pasillo-luces-doradas.jpg', 'calido', None, 6), al='left', y=.34, cap=150,
           veil="linear-gradient(90deg,rgba(14,18,26,.9),rgba(14,18,26,.72) 70%,rgba(14,18,26,.5))"),
 lambda: L('Ciencia, rigor y', 'tiempo para ti.', '', B(BANK + 'clinica-real/real-recepcion-logo.jpg', 'claro', None, 16), light=True, al='left', y=.36, barra=True, cap=130),
 lambda: L('Evidencia sin individualidad biológica', 'no alcanza<br>la excelencia.', '', FXB('mesh_oscuro'), al='left', y=.34, hs=112,
           veil="linear-gradient(0deg,rgba(14,18,26,.0),rgba(14,18,26,.0))"),
]
HOOKC = {('07-ene', 1): '#FFFFFF', ('07-ene', 2): '#CAD3DD', ('07-ene', 4): '#AFCAE4', ('07-ene', 5): '#FFFFFF', ('10-ene', 1): '#CAD3DD', ('10-ene', 2): '#FFFFFF', ('10-ene', 4): '#AFCAE4'}
POSTS = [('07-ene', POST3, 5, {1: (['«No hago ejercicio»', 'no significa', 'cero.'], ''), 5: (['¿Dónde están', 'tus tres?'], 'Con síntomas')}),
         ('10-ene', POST4, 4, {2: (['Quería', 'comprobarlo.'], 'Medicina')})]
async def main():
    async with async_playwright() as p:
        import _navegador; b = await _navegador.lanzar(p); pg = await b.new_page(viewport={'width': 1080, 'height': 1350})
        for nom, S, tot, AJX in POSTS:
            os.makedirs(BASE + nom, exist_ok=True)
            for i, f in enumerate(S, 1):
                if os.environ.get('ONLY') and f'{nom}:{i}' not in os.environ['ONLY'].split(','): continue
                CUR['c'] = HOOKC.get((nom, i), '#FFFFFF')
                h = f()
                if i > 1: h = contador_n(h, i, tot)
                if (nom, i) == ('07-ene', 5): h = h.replace('font-size:46px;line-height:1.2', 'font-size:96px;line-height:1.0', 1)
                if (nom, i) == ('07-ene', 5): h = add(h, refs('[1] doi:10.1038/s41591-022-02100-x', 275))
                open(f'{SC}cr3_{nom}_{i}.html', 'w').write(h)
                await pg.set_content(h)
                try: await pg.wait_for_function('window.__lci_listo===true', timeout=6000)
                except Exception: await pg.wait_for_timeout(600)
                await pg.wait_for_timeout(150)
                if i in AJX: print(nom, i, await pg.evaluate('(' + open('/home/user/lci-brand-system/feed-2026/build/medir_tit.js').read() + ')(' + json.dumps(AJX[i][0]) + ',' + json.dumps(AJX[i][1]) + ',22,40)'))
                await pg.locator('#lienzo').screenshot(path=f'{BASE}{nom}/0{i}.png'); print(nom, i, 'ok')
        await b.close()
asyncio.run(main())
