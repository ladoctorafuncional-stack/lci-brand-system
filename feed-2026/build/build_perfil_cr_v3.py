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

import re
DRA='/home/user/lci-brand-system/feed-2026/perfil-CR/fotos/dra-caminando-pasillo-bata.jpg'
NAVY='#2A3649';CREAM='#EDE5DA';GOLD='#D2B58A'
m=M.margen(R.W,R.H)
def fit(txt,cap=170):
    return int(min(cap,(R.W-2*m)/(0.53*len(re.sub('<[^>]+>','',txt)))))
def contador(h,n):
    c=f'<div style="position:absolute;right:{m}px;top:{m}px;font-family:Poppins,sans-serif;font-weight:300;font-size:28px;letter-spacing:.08em;color:#fff;z-index:5;background:rgba(25,34,46,.62);padding:6px 18px;border-radius:20px">{n}/6</div>'
    return re.sub(r'(<[^>]*id="lienzo"[^>]*>)',lambda mm:mm.group(1)+c,h,1)
def L(pre,hook,cuerpo,fondo,light=False,al='left',y=.40,hs=None,veil=None,logo=None,barra=False,cap=150,bw=None):
    """lámina de texto propia: pre (Poppins light) · GANCHO (Mencken it 800, el más grande) · cuerpo"""
    tc=NAVY if light else '#fff'; bc='#3a4352' if light else '#e9e4da'
    fs=hs or fit(hook,cap)
    h1=(M.barra(hook,fs,M.it_css("acento",fs,NAVY),fondo="rgba(202,211,221,.95)",alinear=(True if al=='left' else False)) if barra
        else f'<div style="{M.it_css("hero_claro" if light else "hero_oscuro",fs,NAVY if light else CREAM)}line-height:1.02;white-space:nowrap">{hook}</div>')
    blk=(f'<div style="{R.POP}font-weight:300;font-size:46px;line-height:1.2;color:{tc}">{pre}</div>' if pre else '')
    blk+=f'<div style="margin-top:{14 if pre else 0}px">{h1}</div>'
    if cuerpo: blk+=f'<div style="{R.POP}font-weight:300;font-size:{bw or 38}px;line-height:1.38;color:{bc};margin-top:{44 if not barra else 52}px;text-wrap:balance">{cuerpo}</div>'
    v=veil or ("linear-gradient(0deg,rgba(236,241,246,.82) 0%,rgba(236,241,246,.55) 50%,rgba(236,241,246,.2) 100%)" if light else "linear-gradient(0deg,rgba(25,34,46,.55),rgba(25,34,46,.25))")
    body=(R._veil(v)+(R._logo(*(logo or ("sello","navy" if light else "blanco","tl"))))+
      f'<div style="position:absolute;left:{m}px;right:{m}px;top:{round(R.H*y)}px;text-align:{al}">{blk}</div>'+R._pill(light=light))
    return R._doc(body,fondo,light=light)
def cover(pre1,hook,pre2,baj,fondo,crop=None):
    fs=fit(hook,140)
    blk=(''.join(f'<div style="{R.POP}font-style:italic;font-weight:300;font-size:40px;letter-spacing:.12em;text-transform:uppercase;line-height:1;color:#f1ede6">{t}</div>' for t in pre1.split('<br>'))+
         f'<div style="{M.it_css("hero_oscuro",fs,CREAM)}line-height:1;margin-top:8px;white-space:nowrap">{hook}</div>'
         +(f'<div style="{R.POP}font-weight:300;font-size:46px;line-height:1.2;color:#fff;margin-top:14px">{pre2}</div>' if pre2 else ''))
    ba=f'<div style="{R.POP}font-style:italic;font-weight:300;font-size:36px;color:#e6dfd3;line-height:1.35;text-wrap:balance">{baj}</div>'
    body=(R._veil("linear-gradient(0deg,rgba(8,10,14,.9) 0%,rgba(8,10,14,.3) 48%,rgba(8,10,14,.45) 100%)")+R._logo("principal","blanco","tl")
      +f'<div style="position:absolute;left:{m}px;right:{m}px;bottom:260px">{blk}<div style="margin-top:34px">{ba}</div></div>'+R._pill())
    return R._doc(body,fondo)
DB='/home/user/lci-brand-system/plugins/lci-fotos/skills/lci-banco-fotos/fotos/dra-carolina/'
def DRAF(modo,crop,ph=None): return M.foto(R.tratar(ph or DRA,modo,crop),None)

POST1=[
 lambda: cover('Las','tres preguntas','que más me hicieron en 2026.','Y lo que respondo en consulta.',M.foto(TRB(DB+'dra-sentada.jpg',(0.03,0,1,0.97),0.5,0.95,0.62,False),None)),
 lambda: L('01 · ¿Los péptidos','son seguros?','Depende del péptido. Algunos tienen ensayos clínicos y aprobación; otros, solo estudios en animales. Por eso reviso cada uno por su evidencia, su origen y su dosis, y siempre con seguimiento.',F('real-consultorio-camilla-nichos.jpg','frio',None,4),al='center',y=.30,veil="radial-gradient(80% 60% at 50% 45%,rgba(14,18,26,.75),rgba(14,18,26,.35))"),
 lambda: L('02 · ¿Qué examen','me hago primero?','No hay uno igual para todos. Primero tu historia, y después los exámenes que cambian una decisión. Hacerse de todo no es lo mismo que medir bien.',F('real-sala-medicion-escritorio.jpg','claro',None,18),light=True,y=.30,barra=True,cap=120),
 lambda: L('03 · ¿En cuánto tiempo','veo un cambio?','Lo que se siente, como el sueño y la energía, suele cambiar antes que lo que se mide. Por eso fijamos una fecha de control: para medir el cambio, no para suponerlo.',VD_('real-terapia-cabinas-dobles.jpg','azul'),al='right',y=.30,veil="linear-gradient(270deg,rgba(14,18,26,.80),rgba(14,18,26,.45) 70%,rgba(14,18,26,.2))"),
 lambda: L('¿Cuál es','la tuya?','Mándame tu pregunta en los comentarios. Las que más se repitan serán los temas de enero.',M.foto(R.movimiento(FOT+'real-recepcion-sala.jpg','frio'),None),al='center',y=.36,cap=190,veil="radial-gradient(85% 55% at 50% 45%,rgba(14,18,26,.78),rgba(14,18,26,.30))"),
]
POST2=[
 lambda: cover('¿Con qué sales<br>de una primera','valoración?',None,'Lo que te llevas de mi consulta, por escrito.',M.foto(TRB(DB+'dra-de-pie-fondo.jpg',(0,0,1,1),0.40,0.60,0.66,True),None)),
 lambda: L('Una lectura','de tu historia.','Te explico qué creo que está pasando y por qué, con tus síntomas y tus datos. Sales entendiendo tu cuerpo, no solo con una lista.',M.foto(TRB(FOT+'../dra-carolina/atendiendo/consulta-tablet.jpg',(0.24,0,0.84,1),2,3,0,True),None),al='center',y=.56,cap=150,veil="linear-gradient(180deg,rgba(14,18,26,.92) 0%,rgba(14,18,26,.80) 16%,rgba(14,18,26,.35) 26%,rgba(14,18,26,0) 36%),linear-gradient(0deg,rgba(14,18,26,.88) 0%,rgba(14,18,26,.70) 35%,rgba(14,18,26,.0) 58%)"),
 lambda: V(R.r_natural('Un plan','por escrito.',None,fondo=F('real-barra-cafe.jpg','frio',(0.30,0,1,0.62),9),logo=("principal","blanco","tl"),soporte_='linea',bottom=0.14,acc_col='#FFFFFF',escala=1.12,vin_fs=38,vin_col=18,vinetas=['<b>Alimentación:</b> qué comer y cómo, para tu caso.','<b>Sueño:</b> horarios y hábitos que sí puedes sostener.','<b>Movimiento:</b> fuerza y cardio según tu punto de partida.','<b>Suplementos:</b> solo si hacen falta, con dosis y marca.']).replace('font-style:normal;font-weight:400;line-height:1.28','font-style:normal;font-weight:400;line-height:1.28').replace('font-style:italic;font-weight:400;line-height:1.28','font-style:normal;font-weight:400;line-height:1.28').replace('font-weight:700;font-size:99px','font-weight:700;font-size:54px'),(80,55,40,58,.85)),
 lambda: V(R.r_natural('Y terapias','para tu caso.',None,fondo=F('real-barra-cafe.jpg','frio',(0,0.36,0.72,1),9),logo=("principal","blanco","tl"),soporte_='linea',bottom=0.14,acc_col='#FFFFFF',escala=1.12,vin_fs=38,vin_col=18,vinetas=['<b>Terapias en casa:</b> dispositivos electrónicos y tecnología de vanguardia.','<b>Terapias regenerativas:</b> celulares y de longevidad, si tu caso las pide.']).replace('font-style:normal;font-weight:400;line-height:1.28','font-style:normal;font-weight:400;line-height:1.28').replace('font-style:italic;font-weight:400;line-height:1.28','font-style:normal;font-weight:400;line-height:1.28').replace('font-weight:700;font-size:99px','font-weight:700;font-size:54px'),(80,55,40,58,.85)),
 lambda: L('Exámenes','con propósito.','Cada orden lleva su porqué. Y una fecha de control para volver a medir y ajustar lo que haga falta.',F('real-consultorio-2-puerta.jpg','bw',(0.56,0,1,0.62),6),al='left',y=.34,veil="linear-gradient(90deg,rgba(14,18,26,.9),rgba(14,18,26,.72) 70%,rgba(14,18,26,.5))"),
 lambda: L('Tu primera valoración','te espera.','Escribe VALORACIÓN en los comentarios y te ayudamos a agendar tu primera consulta.',VD_('real-salas-terapia-dobles.jpg','azul'),al='center',y=.34,cap=170,veil="radial-gradient(85% 55% at 50% 45%,rgba(14,18,26,.78),rgba(14,18,26,.30))"),
]
import json
AJ={1:(['¿Con qué sales','de una primera','valoración?'],'Lo que te llevas'),2:(['Una lectura','de tu historia.'],''),3:(['Un plan','por escrito.'],'Alimentación'),4:(['Exámenes','con propósito.'],'Cada orden'),5:(['Tu primera valoración','te espera.'],'Escribe VALORACIÓN')}
AJ31={1:(['Las','tres preguntas','que más me hicieron en 2026.'],'Y lo que respondo'),2:(['01 · ¿Los péptidos','son seguros?'],'Depende del péptido'),3:(['02 · ¿Qué examen','me hago primero?'],'No hay uno igual'),4:(['03 · ¿En cuánto tiempo','veo un cambio?'],'Lo que se siente'),5:(['¿Cuál es','la tuya?'],'Mándame tu pregunta')}
BASE='/home/user/lci-brand-system/feed-2026/perfil-CR/'
sys.path.insert(0,'/home/user/lci-brand-system/feed-2026/build'); from v2_post import POST,AJUSTE,TRB
async def main():
    async with async_playwright() as p:
        import _navegador; b=await _navegador.lanzar(p); pg=await b.new_page(viewport={'width':1080,'height':1350})
        import v2_post as VP
        VP.CFG[('03-ene',1)]=dict(VP.CFG[('03-ene',1)],conn=[('¿Con qué sales',None,78,VP.W_),('de una primera',None,78,VP.W_)])
        MAP=[1,2,3,3,4,5]
        for nom,S in (('03-ene',POST2),):
            os.makedirs(BASE+nom+'-v3',exist_ok=True)
            for i,f in enumerate(S,1):
                if os.environ.get('ONLY') and f'{nom}:{i}' not in os.environ['ONLY'].split(','): continue
                h=f()
                oi=MAP[i-1]
                if i>1: h=contador(h,i)
                h=POST(nom,oi,h)
                open(f'/tmp/claude-0/s/972431650956/scratchpad/cr2_{nom}_{i}.html','w').write(h)
                await pg.set_content(h)
                try: await pg.wait_for_function('window.__lci_listo===true', timeout=6000)
                except Exception: await pg.wait_for_timeout(600)
                await pg.wait_for_timeout(150)
                _bg='66' if oi==3 else '40'; _A=AJ[oi]
                if i==4: _A=(['Y terapias','para tu caso.'],'')
                await AJUSTE(pg,nom,oi)
                print(nom,i,await pg.evaluate('('+open('/home/user/lci-brand-system/feed-2026/build/medir_tit.js').read()+')('+json.dumps(_A[0])+','+json.dumps(_A[1])+',22,'+_bg+')'))
                await pg.locator('#lienzo').screenshot(path=f'{BASE}{nom}-v3/0{i}.png')
        await b.close()
sys.path.insert(0,A)
asyncio.run(main())
