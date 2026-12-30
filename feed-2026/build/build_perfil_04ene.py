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

import glob
CI='/home/user/lci-brand-system/plugins/lci-fotos/skills/lci-banco-fotos/fotos/'
GE='/home/user/lci-brand-system/feed-2026/fotos/gemini/'
STEEL='#9FB2C6'; LB='#CAD3DD'
REF='[1] Whyte MB, Kelly P. Postgrad Med J. 2018;94(1117):613-6. doi:10.1136/postgradmedj-2018-135983'
def dec(uri_):
    return Image.open(io.BytesIO(base64.b64decode(uri_.split(',',1)[1]))).convert('RGB')
def fit(im):
    s=max(W/im.width,H/im.height); im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS); return im
def put(im, off=(0.5,0.5)):
    im=fit(im); x=round((im.width-W)*off[0]); y=round((im.height-H)*off[1]); return im.crop((x,y,x+W,y+H))
def sh(a, y0,y1,f,col,up=False): return grad(a,y0,y1,f,col,up)
def refbox(txt, col='#fff', bottom=196):
    return f'<div style="position:absolute;left:{m}px;right:{m}px;bottom:{bottom}px;{R.POP}font-weight:400;font-size:25px;line-height:1.34;color:{col};text-shadow:0 1px 8px rgba(9,14,24,.55)">{txt}</div>'
def blk(inner, pos, side='left'):
    return f'<div style="position:absolute;left:{m}px;right:{m}px;{pos}">{inner}</div>'
def sp(txt, col='#fff', px=34, mt=30, w=None):
    return f'<div style="{R.POP}font-weight:300;font-size:{px}px;line-height:1.36;color:{col};margin-top:{mt}px;{"max-width:%dpx;"%w if w else ""}text-wrap:balance">{txt}</div>'
def doc(bg, body, light=False, logo='blanco'): return R._doc(R._logo("principal", logo, "tl") + body + R._pill(light), M.foto(bg, None), light)
# 1 · persona con los resultados en la mano
def q1():
    im=put(dec(R.tratar(CI+'dra-carolina/atendiendo/consulta-ejecutivo-resultados.jpg','frio',(0.16,0.10,0.90,1.0))),(0.5,0.9))
    a=arr(im); dy=300; a=np.concatenate([np.ones((dy,W,3))*np.array([24,33,47])/255., a[:H-dy]],0); a=sh(a,.27,.52,1.0,(24,33,47),up=True); a=sh(a,.70,.92,.45,(24,33,47)); bg=out(a)
    t=blk(f'<div id="tit">{conn("Salieron normales.",66,"#fff")}<div style="height:22px"></div>{hook("¿Y óptimos?",132,"#fff")}</div>','top:300px')
    return doc(bg,t)
# 2 · normal = frecuente
def q2():
    im=put(Image.open(CI+'cientificas/manos-laboratorio.jpg').convert('RGB'),(0.42,0.5))
    a=arr(im); a=sh(a,.34,.62,.93,(24,33,47)); bg=out(a)
    t=blk(f'<div id="tit">{conn("Normal quiere decir",56,"#fff")}<div style="height:18px"></div>{hook("frecuente.",172,STEEL)}{sp("El rango del laboratorio suele reunir al 95 % central de una población. No dice que ese valor sea el mejor para ti [1].","#fff",34,34)}</div>','top:560px')
    return doc(bg,t+refbox(REF))
# 3 · de 17 a 13
def q3():
    im=put(Image.open(CI+'cientificas/ia-globulo-rojo-corte-hemoglobina.jpg').convert('RGB'),(0.5,0.4))
    a=arr(im); dy=520; a=np.concatenate([np.ones((dy,W,3)), a[:H-dy]],0); a=sh(a,.30,.46,.0,(255,255,255)); a=sh(a,.74,.86,.88,(24,33,47)); bg=out(a)
    t=blk(f'<div id="tit"><div style="display:flex;align-items:baseline;gap:46px">{conn("De 17 a",70,NV)}{hook("13.",230,NV)}</div>{sp("Una hemoglobina de 13 g/dL en un hombre cabe en el rango. Si antes tenía 17, algo cambió [1].",NV,34,26,820)}</div>','top:300px')
    return doc(bg,t+refbox(REF,'#fff'),False,'navy')
# 4 · compárate contigo
def q4():
    im=put(Image.open(GE+'NC-wearable-muneca.jpg').convert('RGB'),(0.5,0.5))
    a=arr(im); a=sh(a,.52,.80,.90,(20,27,38)); a=sh(a,.0,.22,.55,(20,27,38),up=True); bg=out(a)
    t=blk(f'<div id="tit">{conn("Compárate",58,"#fff")}<div style="height:16px"></div>{hook("contigo.",190,"#fff")}{sp("Guarda tus exámenes viejos y llévalos a tu próxima consulta.","#fff",36,30)}</div>','top:800px')
    return doc(bg,t)
SL={'01':q1,'02':q2,'03':q3,'04':q4}
async def main():
    async with async_playwright() as p:
        import _navegador; b=await _navegador.lanzar(p); pg=await b.new_page(viewport={'width':W,'height':H})
        for k,f in SL.items():
            await pg.set_content(f())
            try: await pg.wait_for_function('window.__lci_listo===true',timeout=6000)
            except Exception: await pg.wait_for_timeout(600)
            await pg.add_style_tag(content='.pill{font-size:20px !important;gap:12px !important;padding:0 20px !important;white-space:nowrap} .pill span{font-size:20px !important;white-space:nowrap}')
            await pg.wait_for_timeout(150)
            os.makedirs(OUT+'../04-ene',exist_ok=True); await pg.locator('#lienzo').screenshot(path=OUT+'../04-ene/'+k+'.png')
        await b.close()
if __name__=='__main__' and not os.environ.get('NOMAIN'): asyncio.run(main())
