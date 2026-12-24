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
R._logo=_logo_cr
_pill=M.pill; M.pill=lambda institucional=True,**k:_pill(False,**k)

def V(h,*vig):
    """viñeteado radial local (SKILL regla 6): oscurece solo detrás del texto, no toda la foto"""
    k="background-image:linear-gradient(0deg, rgba(25,34,46,0), rgba(25,34,46,0)), url("
    layers="".join(f"radial-gradient(ellipse {w}% {hh}% at {x}% {y}%, rgba(14,18,26,{a}) 0%, rgba(14,18,26,{a*0.55:.2f}) 55%, rgba(14,18,26,0) 100%),"  for (w,hh,x,y,a) in vig)
    assert k in h, 'capa base no encontrada'
    return h.replace(k,"background-image:"+layers+"linear-gradient(0deg, rgba(25,34,46,0), rgba(25,34,46,0)), url(",1)
SLIDES=[
 lambda: R.r_poster('Antes de pedirte','exámenes,','quiero entender esto.',None,None,fondo=F('real-consultorio-camilla.jpg','calido',(0.05,0,0.95,1)),logo=("principal","blanco","tl")),
 lambda: V(R.r_derecha('Primero,','tu historia.','Cuándo empezó, qué lo empeora y qué ya probaste.<br>El examen confirma lo que la historia sugiere;<br>casi nunca lo reemplaza.',None,fondo=F('real-panel-diagnostico-2.jpg','azul',None,8),logo=("sello","claro","tl"),fs=92,top=0.46),(75,40,68,66,.80)).replace('left:389px;right:97px','left:389px;right:108px'),
 lambda: V(R.r_natural('Lo que te','pregunto siempre.',None,fondo=F('real-therapy-rooms.jpg','azul',None,16),logo=("principal","blanco","tl"),soporte_='linea',bottom=0.16,acc_col='#FFFFFF',escala=1.12,vinetas=['<b>Sueño:</b> a qué hora te duermes y cómo despiertas.','<b>Digestión:</b> qué te cae mal y desde cuándo.','<b>Energía:</b> en qué momento del día se cae.','<b>Estrés:</b> qué te lo sube y qué te lo baja.','<b>Lo que tomas:</b> medicamentos y suplementos, todos.']).replace('font-style:italic;font-weight:800;font-size:99px','font-style:italic;font-weight:800;font-size:84px'),(80,55,40,58,.85)),
 lambda: (lambda h:h.replace('font-size:41px','font-size:31px'))(R.r_titulo_arriba('Por eso no pido','un paquete.','Cada examen tiene que responder una pregunta que salió de tu historia. Si el resultado no cambia una decisión, no lo pido.',fondo=F('real-gafas-pared.jpg','calido'),logo=("sello","beige","bl"))),
 lambda: V(R.r_natural('¿Empezamos por','tu historia?','Escríbeme HISTORIA al WhatsApp<br><span style="white-space:nowrap">(+57) 301 512 39 91</span> y te ayudamos a agendar tu primera consulta.',fondo=F('real-wellness-room.jpg','natural'),logo=("terciario","blanco","tr")),(85,32,40,76,.85),(32,18,90,7,.95)).replace('font-size:84px','font-size:66px',1),
]
OUT='/home/user/lci-brand-system/feed-2026/perfil-CR/29-dic/'
async def main():
    os.makedirs(OUT,exist_ok=True)
    async with async_playwright() as p:
        import _navegador; b=await _navegador.lanzar(p); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for i,f in enumerate(SLIDES,1):
            h=f(); open(f'/tmp/claude-0/s/972431650956/scratchpad/cr_{i}.html','w').write(h)
            await pg.set_content(h)
            try: await pg.wait_for_function('window.__lci_listo===true', timeout=6000)
            except Exception: await pg.wait_for_timeout(600)
            await pg.wait_for_timeout(150)
            await pg.locator('#lienzo').screenshot(path=f'{OUT}0{i}.png')
        await b.close()
sys.path.insert(0,A)
asyncio.run(main())
