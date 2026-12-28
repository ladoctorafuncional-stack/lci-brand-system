"""Historias 1080x1920 · LCI ES/EN y CR · 28 dic a 3 ene. Solo diseño; NO publicar. Uso: python3 historias_lci.py [dia ...]"""
import sys, os, io, base64, json, re, asyncio
A = '/home/user/lci-brand-system/plugins/lci-brand/skills/lci-piezas-graficas/assets'; sys.path.insert(0, A)
import marca as M, recetas_feed as R, numpy as np
from PIL import Image, ImageFilter, ImageDraw
from playwright.async_api import async_playwright
R.W, R.H = 1080, 1920; W, H = 1080, 1920; m = 108
BK = '/home/user/lci-brand-system/plugins/lci-fotos/skills/lci-banco-fotos/fotos/'
NV = BK + 'nuevas-2026-10-25/Gemini_Generated_Image_'
FD = '/home/user/lci-brand-system/feed-2026/'
OUTB = FD + 'historias/2026-12-28_a_01-03/'
SC = '/tmp/claude-0/s/972431650956/scratchpad/'
exec(open(SC + 'crpatch.py').read().split('R._logo=_logo_cr')[0])   # define _logo_cr
_logo_lci = R._logo; _pill0 = M.pill
NAVY = (30, 42, 60); PANEL = (243, 246, 250); NVH = '#2A3649'; WH = '#FFFFFF'; C_ = '#CAD3DD'; A_ = '#AFCAE4'
def uri(im, q=93):
    b = io.BytesIO(); im.convert('RGB').save(b, 'JPEG', quality=q); return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
def arr(im): return np.asarray(im.convert('RGB')).astype(float)/255.
def img(a): return Image.fromarray((np.clip(a, 0, 1)*255).astype('uint8'))
def cover(path, crop=None, off=(0.5, 0.5), size=(W, H)):
    im = Image.open(path).convert('RGB')
    if crop: w, h = im.size; im = im.crop((int(crop[0]*w), int(crop[1]*h), int(crop[2]*w), int(crop[3]*h)))
    s = max(size[0]/im.width, size[1]/im.height); im = im.resize((round(im.width*s), round(im.height*s)), Image.LANCZOS)
    x = round((im.width-size[0])*off[0]); y = round((im.height-size[1])*off[1]); return im.crop((x, y, x+size[0], y+size[1]))
def ramp(a, y0, y1, f, col, up=False):
    h = a.shape[0]; y = np.linspace(0, 1, h)[:, None, None]
    t = np.clip((y1-y)/(y1-y0), 0, 1) if up else np.clip((y-y0)/(y1-y0), 0, 1); t = t*t*(3-2*t)*f
    return a*(1-t) + np.array(col)/255.*t
def bright(a, g=1.0, k=1.0): return np.clip(a ** g * k, 0, 1)
# ── fondos ──
def bg_full(path, crop=None, off=(0.5, 0.5), veil=None, g=1.0, k=1.0):
    a = bright(arr(cover(path, crop, off)), g, k)
    if veil: y0, y1, f, col = veil; a = ramp(a, y0, y1, f, col)
    return a
def bg_band(path, ph, crop=None, off=(0.5, 0.0), panel=PANEL):
    ph_im = cover(path, crop, off, (W, ph)); a = np.ones((H, W, 3))*np.array(panel)/255.
    a[:ph] = arr(ph_im); f = 90; t = np.linspace(0, 1, f)[:, None, None]; t = t*t*(3-2*t)
    a[ph-f:ph] = a[ph-f:ph]*(1-t) + np.array(panel)/255.*t; return a
def bg_thumb(path, tw, cy, ang=-5, panel=PANEL):
    y = np.linspace(0, 1, H)[:, None, None]; a = np.ones((H, W, 3))*np.array(panel)/255.*(1-.04*y)
    th = Image.open(path).convert('RGBA'); th = th.resize((tw, round(th.height*tw/th.width)), Image.LANCZOS)
    sh = Image.new('RGBA', (th.width+160, th.height+160), (0, 0, 0, 0)); sh.paste((20, 30, 45, 120), (80, 100, th.width+80, th.height+100)); sh = sh.filter(ImageFilter.GaussianBlur(34))
    sh.alpha_composite(th, (80, 80)); sh = sh.rotate(ang, expand=True, resample=Image.BICUBIC)
    base = Image.fromarray((a*255).astype('uint8')).convert('RGBA'); base.alpha_composite(sh, ((W-sh.width)//2, cy-sh.height//2)); return arr(base)
# ── texto ──
def conn(t, px, col): return f'<div class="ln" style="{R.POP}font-weight:300;font-size:{px}px;line-height:1.0;color:{col};white-space:nowrap">{t}</div>'
def hook(t, px, col): return f'<div class="ln hk" style="{M.it_css("hero_oscuro", px, col)}line-height:1.02;white-space:nowrap">{t}</div>'
def body(t, col, px=42): return f'<div class="bd" style="{R.POP}font-weight:300;font-size:{px}px;line-height:1.24;color:{col};margin-top:48px;text-wrap:balance">{t}</div>'
def ref(t, col, bottom): return f'<div style="position:absolute;left:{m}px;right:{m}px;top:{bottom}px;{R.POP}font-weight:300;font-size:26px;line-height:1.3;color:{col}">{t}</div>'
def make_html(S, lang):
    M.IDIOMA = 'en' if lang == 'EN' else 'es'
    if lang == 'CR':
        R._logo = _logo_cr; M.pill = lambda institucional=True, **k: _pill0(False, **k)
    else:
        R._logo = _logo_lci; M.pill = _pill0
    light = S.get('light', False); tc = NVH if light else WH; hc = S.get('hc') or (NVH if light else C_); cc = S.get('cc') or tc; bc = S.get('bc') or tc
    px = S.get('hpx', 78); cpx = S.get('cpx', 48)   # §17 (28-dic-2026): titular Mencken 60–78, frase 37–48; las piezas ya hechas conservan sus tamaños explícitos
    cl = ''.join(conn(t, cpx, cc) for t in S['c']); hl = ''.join(hook(t, px, hc) for t in S['h'])
    bd = body(S['b'], bc, S.get('bpx', 31)) if S.get('b') else ''
    pos = f"top:{S['top']}px" if 'top' in S else f"bottom:{S.get('bot', 213)}px"   # bloque anclado abajo: termina 48 px sobre la barra (y=1755)
    if S.get('bsep'): bd2 = f'<div style="position:absolute;left:{m}px;right:{m}px;bottom:{S["bsep"]}px">{bd.replace("margin-top:48px;","")}</div>'; bd = ''
    else: bd2 = ''
    blk = f'<div id="tit" style="position:absolute;left:{m}px;right:{m}px;{pos}">{cl}{hl}{bd}</div>'
    rf = ref(S['ref'], bc, S['refy']) if S.get('ref') else ''
    lg = R._logo("principal", S.get('logo', 'navy' if light else 'blanco'), S.get('lpos', 'tl'))
    lg = lg.replace('top:250px', f"top:{S['ly']}px") if 'ly' in S else lg   # el logo ya sale desde y=250 (R._logo en historia)
    body_html = lg + blk + bd2 + rf + R._pill(light)
    bgd = M.foto(uri(img(S['bg']())), None)
    return R._doc(body_html, bgd, light)
async def render(items):
    async with async_playwright() as p:
        import _navegador; b = await _navegador.lanzar(p); pg = await b.new_page(viewport={'width': W, 'height': H})
        js = open(FD + 'build/medir_tit.js').read()
        for (path, lang, S) in items:
            hp = S.get('hpx', 118); S = dict(S)
            for it in range(3):
                S['hpx'] = hp; h = make_html(S, lang); await pg.set_content(h)
                try: await pg.wait_for_function('window.__lci_listo===true', timeout=6000)
                except Exception: await pg.wait_for_timeout(600)
                await pg.add_style_tag(content='.pill{font-size:19px !important;gap:10px !important;padding:0 28px !important;white-space:nowrap;justify-content:space-between !important} .pill span{font-size:19px !important;white-space:nowrap}')
                wmax = await pg.evaluate("Math.max(...[...document.querySelectorAll('.hk')].map(e=>e.getBoundingClientRect().width))")
                if wmax > W - 2*m + 1 and it < 2: hp = int(hp*(W-2*m)/wmax*0.985); continue
                break
            await pg.wait_for_timeout(150)
            lines = S['c'] + S['h']; bs = (S['b'] or '')[:12] if (S.get('b') and not S.get('bsep')) else ''
            r = await pg.evaluate('(' + js + ')(' + json.dumps([re.sub('<[^>]+>', '', t) for t in lines]) + ',' + json.dumps(bs) + ',22,' + ('46' if bs else '0') + ')')
            box = await pg.evaluate("(()=>{const e=document.getElementById('tit').getBoundingClientRect();return [Math.round(e.top),Math.round(e.bottom)]})()")
            print(os.path.basename(path), lang, 'hook', hp, 'gaps', r.get('gaps'), 'bloque', box)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            await pg.locator('#lienzo').screenshot(path=path)
        await b.close()
