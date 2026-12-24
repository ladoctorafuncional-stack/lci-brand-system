import sys,asyncio,os,io,base64,re
A='/home/user/lci-brand-system/plugins/lci-brand/skills/lci-piezas-graficas/assets'; sys.path.insert(0,A)
import marca as M, recetas_feed as R
from PIL import Image
from playwright.async_api import async_playwright
OUT='/home/user/lci-brand-system/feed-2026/navidad-2026/'
SC='/tmp/claude-0/s/972431650956/scratchpad/'
def uri(im,q=92):
    b=io.BytesIO(); im.convert('RGB').save(b,'JPEG',quality=q); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def load(f,size=(1080,1920)): return Image.open(OUT+f).convert('RGB').resize(size,Image.LANCZOS)
m=108
GOLD='#D2B58A'; CREAM='#EDE5DA'
def setdim(h,H):
    R.H=H; M_=None
# --- LCI post -----------------------------------------------------------
GOLDG="linear-gradient(90deg,#b7975e 0%,#dbc697 11%,#ecd9af 22%,#d8c096 33%,#c2a579 44%,#a8844c 56%,#af8e55 67%,#d6bc87 78%,#dac08c 89%,#ccac76 100%)"
def lci_post(lang):
    M.IDIOMA=lang
    img=Image.open(SC+f'lcibg-{lang.upper()}.png').convert('RGB')
    T={'es':('NAVIDAD 2026','Feliz','Navidad.','Que esta Navidad llegue con salud, calma y tiempo para lo que más amas. Gracias por permitirnos cuidar de ti este año.','— Con cariño, tu familia LCI'),
       'en':('CHRISTMAS 2026','Merry','Christmas.','May this Christmas bring you health, calm and time for what you love most. Thank you for letting us care for you this year.','— With love, your LCI family')}[lang]
    gc="-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;"
    pill=M.pill(); pill=pill.replace('<span class="sep"></span><span>longevityclinicalinstitute.com</span>','')
    pill=pill.replace('<div class="pill"','<div class="pill" style="height:70px;box-sizing:border-box;backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);background:rgba(36,30,30,.62)"',1)
    body=f'''<div style="position:absolute;right:{m-90}px;top:{m-70}px;width:470px;height:300px;background:radial-gradient(closest-side,rgba(246,238,226,.62),rgba(246,238,226,0))"></div>
    <div style="position:absolute;right:{m}px;top:{m}px">{M.logo('principal','navy',h=102)}</div>
    <div style="position:absolute;left:163px;width:760px;top:355px">
      <div style="display:inline-block;font-family:Poppins;font-weight:500;font-size:28px;letter-spacing:.34em;background:{GOLDG};{gc}padding-right:8px">{T[0]}</div>
      <div style="font-family:'Mencken Std',serif;font-weight:700;font-size:112px;line-height:1.02;color:#fff;margin-top:22px;white-space:nowrap">{T[1]}</div>
      <div style="{M.it_css('hero_oscuro',122,GOLD)}line-height:1.0;background:{GOLDG};{gc}white-space:nowrap;padding-right:10px">{T[2]}</div>
      <div style="font-family:Poppins;font-weight:300;font-size:34px;line-height:1.5;color:#f3ece4;margin-top:66px;text-wrap:balance">{T[3]}</div>
      <div style="font-family:'Mencken Std',serif;font-style:italic;font-weight:400;font-size:38px;color:#CAD3DD;text-align:right;margin-top:40px">{T[4]}</div>
    </div>
    <div data-rol="pie" style="position:absolute;left:{m}px;right:{m}px;bottom:{m}px;border-radius:20px">{pill}</div>'''
    R.W,R.H=1080,1350
    return M.lienzo('carrusel',body,fondo=M.foto(uri(img),None),theme='navy')
PIECES=[('LCI-ES-navidad-post-v4',lambda:lci_post('es'),1350),('LCI-EN-navidad-post-v4',lambda:lci_post('en'),1350)]
async def main():
    async with async_playwright() as p:
        import _navegador; b=await _navegador.lanzar(p)
        for n,f,H in PIECES:
            pg=await b.new_page(viewport={'width':1080,'height':H}); h=f()
            open(SC+n+'.html','w').write(h); await pg.set_content(h)
            try: await pg.wait_for_function('window.__lci_listo===true',timeout=6000)
            except Exception: await pg.wait_for_timeout(800)
            await pg.wait_for_timeout(200); await pg.locator('#lienzo').screenshot(path=OUT+n+'.png'); await pg.close()
        await b.close()
asyncio.run(main())
