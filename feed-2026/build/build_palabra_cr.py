import sys,asyncio,os
A='/home/user/lci-brand-system/plugins/lci-brand/skills/lci-piezas-graficas/assets'; sys.path.insert(0,A)
import marca as M, recetas_feed as R
from playwright.async_api import async_playwright
M.IDIOMA='es'
FOT='/home/user/lci-brand-system/plugins/lci-fotos/skills/lci-banco-fotos/fotos/clinica-real/'
F=lambda k,m,c=None,bl=0: M.foto(R.tratar(FOT+k,m,crop=c,blur=bl),None)
def _logo_cr(kind,theme,pos,size=None,xl=None):
    if theme=='auto': theme='blanco'
    col={'navy':'#2A3649','gold':'#D2B58A','beige':'#EDE5DA'}.get(theme,'#FFFFFF')
    h = 80 if kind=='principal' else (size or {"sello":150,"terciario":118}[kind])
    img = M.logo_cr('wordmark' if kind=='principal' else 'sello', color=col, h=h)
    m=M.margen(R.W,R.H)
    if pos=='tl': return R._abs(m,m,img)
    if pos=='tr': return f'<div style="position:absolute;right:{m}px;top:{m}px;">{img}</div>'
    if pos=='bl': return R._abs(m,round(R.H*0.74),img)
    if pos=='tc': return f'<div style="position:absolute;left:0;right:0;top:{m}px;display:flex;justify-content:center;">{img}</div>'
def VD_(k,tinte):
    return R.vidrio(FOT+k,None,tinte)
R._logo=_logo_cr
_pill=M.pill; M.pill=lambda institucional=True,**k:_pill(False,**k)

def V(h,*vig):
    """viñeteado radial local (SKILL regla 6): oscurece solo detrás del texto, no toda la foto"""
    k="background-image:linear-gradient(0deg, rgba(25,34,46,0), rgba(25,34,46,0)), url("
    layers="".join(f"radial-gradient(ellipse {w}% {hh}% at {x}% {y}%, rgba(14,18,26,{a}) 0%, rgba(14,18,26,{a*0.55:.2f}) 55%, rgba(14,18,26,0) 100%),"  for (w,hh,x,y,a) in vig)
    if k not in h:   # fondo sin degradé base (vidrio/movimiento): añadir viñeteado como capa superior propia
        ov='<div style="position:absolute;inset:0;z-index:1;background:'+layers.rstrip(',')+';"></div>'
        return h.replace('<div style="position:absolute;inset:0;z-index:2;">',ov+'<div style="position:absolute;inset:0;z-index:2;">',1)
    return h.replace(k,"background-image:"+layers+"linear-gradient(0deg, rgba(25,34,46,0), rgba(25,34,46,0)), url(",1)
import fx as _fx
def FXB(tipo):
    W_,H_=R.W,R.H
    if tipo=='mesh_oscuro': a=_fx.mesh(W_,H_,[[_fx.DEEP,_fx.INK,_fx.NAVY],[_fx.INK,_fx.STEEL,_fx.SLATE],[_fx.NAVY,_fx.DEEP,_fx.INK],[_fx.STEEL*.8,_fx.NAVY,_fx.DEEP]],3,70)
    elif tipo=='galaxia_oro': a=_fx.galaxia(W_,H_,7,'oro',2.4,(.22,.10),1.4)
    return M.foto(_fx.uri_img(a),None)

OUT='/home/user/lci-brand-system/feed-2026/perfil-CR/palabra-reserva-cognitiva/'
FS=int(os.environ.get('FS','94'))
def slide():
    html=R.r_palabra('Reserva cognitiva','sustantivo',['BRAINSPAN','CEREBRO'],'La capacidad del cerebro para mantener su función aunque ya tenga cambios por la edad o por enfermedad. [1]','Los estudios sugieren que se construye a lo largo de la vida: educación, trabajo y actividades que retan la mente. [1]',
        fondo=F('real-sala-terapia-noche-ciudad.jpg','azul'),logo=("sello","blanco","tr"))
    html=html.replace('Palabra del día','Concepto')
    # palabra gancho en UNA línea, tamaño ajustado; «sustantivo» chico sobre la línea base
    import re
    html=re.sub(r'font-weight:600;font-size:\d+px;letter-spacing:-.02em','font-weight:700;white-space:nowrap;font-size:%dpx;letter-spacing:-.02em'%FS,html,1)
    html=html.replace('flex-wrap:wrap;align-items:baseline;gap:14px 18px','flex-direction:column;align-items:flex-start;gap:4px 0')
    html=html.replace('font-size:42px;line-height:1.34','font-size:32px;line-height:1.34').replace('font-size:36px;line-height:1.36','font-size:27px;line-height:1.36')
    return V(html,(105,62,38,58,.86),(40,18,50,38,.6))
async def main():
    os.makedirs(OUT,exist_ok=True)
    async with async_playwright() as p:
        import _navegador; b=await _navegador.lanzar(p); pg=await b.new_page(viewport={'width':1080,'height':1350})
        h=slide(); open('/tmp/claude-0/s/972431650956/scratchpad/cr_pal.html','w').write(h)
        await pg.set_content(h)
        try: await pg.wait_for_function('window.__lci_listo===true', timeout=6000)
        except Exception: await pg.wait_for_timeout(600)
        await pg.wait_for_timeout(150)
        await pg.locator('#lienzo').screenshot(path=OUT+'01.png'); await b.close()
asyncio.run(main())
