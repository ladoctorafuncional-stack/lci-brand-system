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
def lci_post(lang):
    M.IDIOMA=lang
    img=load(f'historia-{lang.upper()}-original-2x.png').crop((0,0,1080,1350))
    T={'es':('NAVIDAD 2026','Feliz','Navidad.','Que esta Navidad llegue con salud, calma y tiempo para lo que más amas. Gracias por permitirnos cuidar de ti este año.','— Con cariño, tu familia LCI'),
       'en':('CHRISTMAS 2026','Merry','Christmas.','May this Christmas bring you health, calm and time for what you love most. Thank you for letting us care for you this year.','— With love, your LCI family')}[lang]
    pill=M.pill(); pill=pill.replace('<span class="sep"></span><span>longevityclinicalinstitute.com</span>','')
    body=f'''<div style="position:absolute;left:{m}px;right:{m}px;top:607px;height:573px;padding:48px 72px 0;box-sizing:border-box;border-radius:36px;
      backdrop-filter:blur(26px);-webkit-backdrop-filter:blur(26px);background:linear-gradient(180deg,rgba(62,50,46,.66),rgba(40,33,32,.80));border:1.2px solid rgba(255,255,255,.14)">
      <div style="font-family:Poppins;font-weight:500;font-size:28px;letter-spacing:.34em;color:{GOLD}">{T[0]}</div>
      <div style="font-family:'Mencken Std',serif;font-weight:700;font-size:96px;line-height:1.02;color:#fff;margin-top:18px;white-space:nowrap">{T[1]}</div>
      <div style="{M.it_css('hero_oscuro',108,GOLD)}line-height:1.0;background:linear-gradient(95deg,#B8935A,#EBD6A8 48%,#B8935A);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;white-space:nowrap;padding-right:10px">{T[2]}</div>
      <div style="font-family:Poppins;font-weight:300;font-size:30px;line-height:1.38;color:#f3ece4;margin-top:22px;text-wrap:balance">{T[3]}</div>
      <div style="font-family:'Mencken Std',serif;font-style:italic;font-weight:400;font-size:38px;color:#CAD3DD;text-align:right;margin-top:14px">{T[4]}</div>
    </div>
    <div style="position:absolute;left:0;right:0;top:1192px;bottom:0;background:#2a2321;border-top:1px solid rgba(210,181,138,.28)"></div>
    <div data-rol="pie" style="position:absolute;left:{m}px;right:{m}px;top:{1350-round(m*1.2)-0}px;backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);background:rgba(36,30,30,.62);border-radius:20px">{pill}</div>'''
    R.W,R.H=1080,1350
    return M.lienzo('carrusel',body,fondo=M.foto(uri(img),None),theme='navy')
# --- CR -----------------------------------------------------------------
def cr(story):
    M.IDIOMA='es'
    full=load('foto-dra-navidad-biblioteca.png')
    pill=M.pill(institucional=False)
    logo=M.logo_cr('wordmark',color='#FFFFFF',h=80)
    if story:
        img=full; H=1920; ly=250; ty=380; fs=(30,80,150,32,34)
        veil='linear-gradient(180deg,rgba(14,18,26,.78) 0%,rgba(14,18,26,.74) 54%,rgba(14,18,26,0) 62%)'
        pt=H-190
    else:
        img=full.crop((0,410,1080,1760)); H=1350; ly=m; ty=240; fs=(26,56,104,28,28)
        veil='linear-gradient(180deg,rgba(14,18,26,.84) 0%,rgba(14,18,26,.78) 44%,rgba(14,18,26,0) 53%)'
        pt=H-round(m*1.2)
    lab,g1,g2,bd,cl=fs
    body=f'''<div style="position:absolute;inset:0;background:{veil}"></div>
    <div style="position:absolute;left:{m}px;top:{ly}px">{logo}</div>
    <div style="position:absolute;left:{m}px;right:{m}px;top:{ty}px">
      <div style="font-family:Poppins;font-weight:500;font-size:{lab}px;letter-spacing:.3em;color:{GOLD}">NAVIDAD 2026</div>
      <div style="font-family:'Mencken Std',serif;font-weight:700;font-size:{g1}px;line-height:1.05;color:#fff;margin-top:{18 if story else 12}px">Gracias por</div>
      <div style="{M.it_css('hero_oscuro',g2,CREAM)}line-height:1.0;white-space:nowrap">confiar.</div>
      <div style="font-family:Poppins;font-weight:300;font-size:{bd}px;line-height:1.36;color:#f3ece4;margin-top:{40 if story else 36}px;text-wrap:balance">Este año nacieron la academia, la clínica y el instituto de investigación. Nada de eso tendría sentido sin cada paciente y cada colega que creyó en medir antes de decidir.</div>
      <div style="font-family:'Mencken Std',serif;font-style:italic;font-size:{cl+2}px;color:#EBD3A6;margin-top:{26 if story else 20}px">— Con cariño, Carolina</div>
    </div>
    <div data-rol="pie" style="position:absolute;left:{m}px;right:{m}px;top:{pt}px;backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);background:rgba(20,26,37,.60);border-radius:20px">{pill}</div>'''
    R.W,R.H=1080,H
    return M.lienzo('story' if story else 'carrusel',body,fondo=M.foto(uri(img),None),theme='navy')
PIECES=[('LCI-ES-navidad-post-v2',lambda:lci_post('es'),1350),('LCI-EN-navidad-post-v2',lambda:lci_post('en'),1350),
        ('CR-navidad-post-v2',lambda:cr(False),1350),('CR-navidad-historia-v2',lambda:cr(True),1920)]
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
