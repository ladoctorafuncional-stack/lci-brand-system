import sys,asyncio,os
sys.path.insert(0,'/home/user/lci-brand-system/feed-2026/build'); from v2_post import POST,AJUSTE,TR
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
# Diversificación (Dra., 24-dic): cada lámina con receta, fondo y tinte distintos; sin repetir soporte/fondo/tinte contiguos ni con el lote 4

def r_historia_medida(entrada,gancho,apoyo,cierre,fondo,logo=("principal","blanco","tl")):
    """Lámina 05 (29-dic): entrada pequeña + gancho gigante + apoyo + cierre. Texto directo sobre foto con caída de luz natural (sin panel)."""
    W,H=R.W,R.H; m=M.margen(W,H)
    blk=(f'<div style="{R.POP}font-style:italic;font-weight:300;font-size:38px;line-height:1.3;color:#F1EDE6;text-wrap:balance;max-width:{W-2*m-120}px">{entrada}</div>'
         f'<div style="{M.it_css("hero_oscuro",142,"#EDE5DA")}line-height:1.0;margin-top:2px">{gancho}</div>'
         f'<div style="{R.MEN}font-weight:700;font-size:46px;line-height:1.12;color:#D5DEE8;margin-top:22px;max-width:{W-2*m-60}px">{apoyo}</div>')
    cie=f'<div style="{R.POP}font-style:italic;font-weight:300;font-size:36px;line-height:1.36;color:#F1EDE6;text-wrap:balance;max-width:{W-2*m-120}px">{cierre}</div>'
    body=(R._veil("linear-gradient(0deg,rgba(8,8,10,.70) 0%,rgba(8,8,10,.10) 40%,rgba(8,8,10,.10) 100%)")
          +(R._logo(*logo) if logo else '')
          +f'<div style="position:absolute;left:{m}px;right:{m}px;top:{round(H*YT5)}px">{blk}</div>'
          +f'<div style="position:absolute;left:{m}px;right:{m}px;bottom:{round(m*1.2)+58+CB}px">{cie}</div>'+R._pill())
    return R._doc(body,fondo)
YT5=float(os.environ.get('YT5','.235'));CB=int(os.environ.get('CB','46'))
import os
YT=float(os.environ.get('YT','.54'));MT=os.environ.get('MT','-12px');STT=os.environ.get('STT','913px')
SLIDES=[
 # 1 portada: eyebrow + ESTRELLA gigante («exámenes,» fija la mirada) · foto B/N de alto contraste
 lambda: V(R.r_eyebrow_gigante('Antes de pedirte','exámenes,','quiero entender esto.',fondo=M.foto(TR('/home/user/lci-brand-system/feed-2026/perfil-CR/fotos/dra-caminando-pasillo-bata.jpg',(0,0,1,0.96)),None),logo=("principal","blanco","tl"),ytop=YT,color='#EDE5DA').replace('line-height:1;margin-top:6px','line-height:1;margin-top:'+MT).replace('border-left:2px solid','border-left:0px solid').replace('padding-left:24px','padding-left:0').replace('font-size:44px;color:#','font-size:52px;color:#').replace('left:130px;right:378px;top:783px','left:0;right:0;text-align:center;top:'+STT),(100,34,50,80,.90)),
 # 2 luminosa: estrella navy + barra que abraza · degradé niebla clara (sin foto)
 lambda: R.r_claro('Primero,','tu historia.','Cuándo empezó, qué lo empeora y qué ya probaste. El examen confirma lo que la historia sugiere; casi nunca lo reemplaza.',fondo=F('real-sala-espera-amplia.jpg','claro'),logo=("sello","navy","tl")),
 # 3 lista: conector de nodos de Paola (punto + línea) sobre foto a sangre tratada fría oscura
 lambda: V(R.r_natural('Lo que te','pregunto siempre.',None,fondo=F('real-pasillo-consultorios.jpg','frio',None,6),logo=("principal","blanco","tl"),soporte_='linea',bottom=0.125,acc_col='#FFFFFF',escala=0.82,vin_fs=32,vin_col=17.5,vinetas=['<b>Sueño:</b> a qué hora te duermes y cómo despiertas.','<b>Digestión:</b> qué te cae mal y desde cuándo.','<b>Energía:</b> en qué momento del día se cae.','<b>Estrés:</b> qué te lo sube y qué te lo baja.','<b>Ejercicio:</b> cuánto te mueves y cómo te recuperas.','<b>Lo que tomas:</b> medicamentos y suplementos, todos.']).replace('font-style:italic;font-weight:400;line-height:1.28','font-style:normal;font-weight:400;line-height:1.28').replace('font-weight:800;font-size:99px','font-weight:800;font-size:80px'),(80,55,40,58,.85)),
 # 4 centrado: estrella gigante · vidrio estriado cálido
 lambda: V(R.r_centrado('Por eso no pido','un paquete.','Cada examen tiene que responder una pregunta que salió de tu historia. Si el resultado no cambia una decisión, no lo pido.',fondo=VD_('real-gafas-pared.jpg','azul'),logo=("terciario","blanco","tc"),y=0.30),(80,30,50,32,.60),(30,14,50,6,.85)),
 # 5 (29-dic) la otra se mide: texto directo sobre foto real B/N (sin panel), tinte distinto al de la 04 (cálida) y la 06 (azul); sin equipos ni pantallas
 lambda: V(r_historia_medida('Lo que sientes es una parte de la historia.','La otra<br>se mide.','Con pruebas de precisión, incluidas las cognitivas.','¿Cuáles te haría a ti?<br>Eso me lo dice tu historia.',M.foto(R.tratar('/home/user/lci-brand-system/feed-2026/fotos/clinica-retocadas/sala-terapia-sillon-pared-limpia.jpg','bw',(0,0.04,1,1)),None)),(95,60,40,40,.78)),
 # 5 cierre: portada limpia · movimiento azul
 lambda: V(R.r_portada_limpia('¿Empezamos por','tu historia?','Escribe HISTORIA en los comentarios<br>y te ayudamos a agendar tu primera consulta.',fondo=M.foto(R.movimiento(FOT+'real-wellness-room.jpg','azul'),None),logo=("sello","blanco","tr"),y=0.42),(85,40,35,55,.75),(30,16,90,7,.95)).replace('font-size:118px','font-size:96px',1),
]
OUT='/home/user/lci-brand-system/feed-2026/perfil-CR/29-dic-v2/'
async def main():
    os.makedirs(OUT,exist_ok=True)
    async with async_playwright() as p:
        import _navegador; b=await _navegador.lanzar(p); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for i,f in enumerate(SLIDES,1):
            if len(sys.argv)>1 and str(i) not in sys.argv[1:]: continue
            h=f(); h=POST('29-dic',i,h); open(f'/tmp/claude-0/s/972431650956/scratchpad/crv2_{i}.html','w').write(h)
            await pg.set_content(h)
            try: await pg.wait_for_function('window.__lci_listo===true', timeout=6000)
            except Exception: await pg.wait_for_timeout(600)
            await pg.wait_for_timeout(150)
            await AJUSTE(pg,'29-dic',i)
            await pg.locator('#lienzo').screenshot(path=f'{OUT}0{i}'+os.environ.get('SUF','')+'.png')
        await b.close()
sys.path.insert(0,A)
asyncio.run(main())
