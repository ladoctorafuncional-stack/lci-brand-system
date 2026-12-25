import sys,asyncio,os
sys.path.insert(0,'/home/user/lci-brand-system/plugins/lci-brand/skills/lci-piezas-graficas/assets')
import marca as M, recetas_feed as R
from playwright.async_api import async_playwright
D='/tmp/claude-0/s/972431650956/scratchpad/D/'
ROOT='/home/user/lci-brand-system/feed-2026/'
R.W,R.H=1080,1350
STEEL=R.STEEL; GOLD='#D2B58A'
TIGHT={('bg_nb','en','plan.'):-10}
FGAP=26
SMALL=54
BFS=64
PIECES={
 'NC-wearables':dict(dir='09_01-11_NC-wearables',bg='bg_nc',
   en=[('s','Your'),('h','wearable'),('s','has the'),('h','data.'),('c','We give it'),('c','context.')],
   es=[('s','Tu'),('h','wearable'),('s','tiene los'),('h','datos.'),('c','Nosotros,'),('c','el contexto.')],
   ne='Smartwatch and ring data, read alongside clinical-grade measurement.',ns='Datos de tu reloj y anillo inteligente, leídos junto a mediciones de grado clínico.'),
 'NB-recuperacion':dict(dir='05_01-03_NB-recuperacion',bg='bg_nb',
   en=[('s','Back to'),('h','training,'),('f','with a personalized'),('h','plan.')],
   es=[('s','De vuelta a'),('h','entrenar,'),('f','con un plan'),('b','personalizado.')],
   ne='Assessment, measurement and follow-up for athletes returning from injury.',ns='Valoración, medición y seguimiento para deportistas que regresan de una lesión.'),
}
def pieza(k,L):
    M.IDIOMA=L; P=PIECES[k]
    import base64
    SP='/tmp/claude-0/s/972431650956/scratchpad/'
    fondo=M.foto('data:image/png;base64,'+base64.b64encode(open(SP+P['bg']+('es' if L=='es' else '')+'.png','rb').read()).decode(),None)
    m=108; colw=450
    mn=f"font-family:'Mencken Std',serif;font-weight:700;color:#fff;line-height:1.0;white-space:nowrap;"
    blk=''; prev=None
    for kind,txt in P[L]:
        if kind=='s': blk+=f'<div style="{mn}font-size:{SMALL}px;margin-top:{12 if prev else 0}px">{txt}</div>'
        elif kind=='f':
            blk+=f'<div class="fit" style="{mn}font-size:{SMALL}px;margin-top:{FGAP if L=='en' else 12}px;display:inline-block">{txt}</div><br>'
        elif kind=='b':
            blk+=f'<div class="bar" style="margin-top:14px">'+M.barra(txt,BFS,M.it_css("elegante",BFS,"#FFFFFF"),fondo="rgba(93,118,140,.55)")+'</div>'
        elif kind=='h':
            fs=min(210,int(colw/(0.52*len(txt))))
            blk+=f'<div class="hk" style="{M.it_css("hero_oscuro",fs,"#FFFFFF")}line-height:.98;white-space:nowrap;margin-top:{TIGHT.get((P['bg'],L,txt),2)}px;display:inline-block">{txt}</div><br>'
        else: blk+=f'<div style="{M.it_css("hero_oscuro",58,R.STEEL)}line-height:1.04;white-space:nowrap;margin-top:{34 if prev!="c" else 0}px">{txt}</div>'
        prev=kind
    blk+=f'<div style="font-family:Poppins;font-style:italic;font-weight:300;font-size:34px;color:#f0ece4;line-height:1.38;margin-top:34px;width:{colw}px">{P["ne" if L=="en" else "ns"]}</div>'
    veil=''
    body=veil+R._logo('principal','blanco','tl')+f'<div style="position:absolute;left:{m}px;top:300px">{blk}</div>'+R._pill()
    h=R._doc(body,fondo)
    js="<script>document.fonts.ready.then(()=>{document.querySelectorAll('.fit').forEach(e=>{const r=e.previousElementSibling.previousElementSibling;if(!r)return;const w=r.getBoundingClientRect().width;const fs=parseFloat(getComputedStyle(e).fontSize);e.style.fontSize=(fs*w/e.getBoundingClientRect().width)+'px';});const b=document.querySelector('.bar');if(b){const ref=document.querySelector('.hk');window.__bw=b.firstElementChild.getBoundingClientRect().width;window.__rw=ref.getBoundingClientRect().width;}window.__fit=true;});</script>"
    return h.replace('</body>',js+'</body>',1)
async def main():
    async with async_playwright() as p:
        import _navegador; b=await _navegador.lanzar(p); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for k in PIECES:
          for L in ('en','es'):
            h=pieza(k,L); open(f'/tmp/claude-0/s/972431650956/scratchpad/{k}-{L}.html','w').write(h)
            await pg.set_content(h)
            try: await pg.wait_for_function('window.__lci_listo===true',timeout=6000)
            except Exception: await pg.wait_for_timeout(800)
            await pg.wait_for_timeout(700)
            print(k,L,await pg.evaluate('[window.__bw,window.__rw]'))
            await pg.locator('#lienzo').screenshot(path=f'/tmp/claude-0/s/972431650956/scratchpad/{k}-{L}.png')
        await b.close()
asyncio.run(main())
