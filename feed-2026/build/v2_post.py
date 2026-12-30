"""v2 (29-dic, 31-dic, 03-ene): sin crema/beige en letras, conectores a ~96 px, apoyos y pie más grandes. Se aplica sobre el DOM ya maquetado."""
import json
W_,C_,A_ = '#FFFFFF','#CAD3DD','#AFCAE4'
# (nom,i): conectores [(texto, [líneas] o None, px)], gancho (texto, px o None, color), dy del bloque
CFG = {
 ('29-dic',1): dict(conn=[('Antes de pedirte',None,72,W_)], hook=('exámenes,',120,C_), top=900, k=1.0),
 ('29-dic',3): dict(hook=None, k=1.0),
 ('29-dic',4): dict(conn=[('Por eso no pido',None,96,W_)], hook=('un paquete.',150,A_), dy=-30),
 ('29-dic',5): dict(hook=('La otra',None,C_), hlh='0.93'),
 ('29-dic',6): dict(hook=('tu historia?',None,A_)),
 ('31-dic',1): dict(conn=[('Las',None,96,W_)], hook=('tres preguntas',None,C_), dy=-30),
 ('31-dic',2): dict(conn=[('01 · ¿Los péptidos',None,84,W_)], hook=('son seguros?',None,C_), dy=-40),
 ('31-dic',3): dict(conn=[('02 · ¿Qué examen',None,90,None)], hook=None, dy=-40),
 ('31-dic',4): dict(conn=[('03 · ¿En cuánto tiempo',['03 · ¿En cuánto','tiempo'],96,W_)], hook=('veo un cambio?',None,A_), dy=-90),
 ('31-dic',5): dict(conn=[('¿Cuál es',None,96,W_)], hook=('la tuya?',None,C_), dy=-40),
 ('03-ene',1): dict(conn=[('¿Con qué sales',None,96,W_),('de una primera',None,96,W_)], hook=('valoración?',140,C_), dy=-110),
 ('03-ene',2): dict(conn=[('Una lectura',None,72,W_)], hook=('de tu historia.',100,A_), top=715, k=1.0, supdy=100),
 ('03-ene',3): dict(conn=[('Un plan',None,72,W_)], hook=('por escrito.',None,W_), k=1.0),
 ('03-ene',4): dict(conn=[('Exámenes',None,96,W_)], hook=('con propósito.',128,A_), dy=-40),
 ('03-ene',5): dict(conn=[('Tu primera valoración',['Tu primera','valoración'],96,W_)], hook=('te espera.',None,C_), dy=-60),
}
def POST(nom,i,h): return h

JS = r'''(cfg)=>{
 const L=document.getElementById('lienzo');
 const st=document.createElement('style'); st.textContent='.pill{font-size:20px !important;gap:12px !important;padding:0 20px !important;white-space:nowrap} .pill span{font-size:20px !important;white-space:nowrap} .pill .wa,.pill .sep{flex:none !important}'; document.head.appendChild(st);
 const walker=()=>{const a=[];const w=document.createTreeWalker(L,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){if(n.textContent.trim()&&!/__bfix/.test(n.textContent))a.push(n)}return a};
 const rgb=(c)=>c.match(/\d+/g).map(Number);
 const beige=(c)=>{const [r,g,b]=rgb(c);return (r>200&&g>185&&r-b>=8)||(r>190&&r-b>=40&&g>150)};
 const isPill=(el)=>!!el.closest('.pill'); const isCnt=(t)=>/^\d\/\d$/.test(t.trim());
 const sup=cfg.sup;                                  // color de apoyos
 // 1) conectores
 for(const [t,lines,px,col] of (cfg.conn||[])){
   const n=walker().find(x=>x.textContent.indexOf(t)>=0); if(!n) continue; const el=n.parentElement;
   el.style.textTransform='none'; el.style.letterSpacing='0'; el.style.fontStyle='normal'; el.style.fontSize=px+'px'; el.style.lineHeight='1.0'; el.style.whiteSpace='nowrap';
   if(col) el.style.color=col; else if(beige(getComputedStyle(el).color)) el.style.color='#FFFFFF';
   if(lines){ el.textContent=lines[0]; let prev=el; for(let k=1;k<lines.length;k++){const c=el.cloneNode(false); c.textContent=lines[k]; prev.after(c); prev=c;} }
 }
 // 2) gancho
 if(cfg.hook){const [t,px,col]=cfg.hook; const n=walker().find(x=>x.textContent.indexOf(t)>=0); if(n){const el=n.parentElement; if(px) el.style.fontSize=px+'px'; if(cfg.hlh) el.style.lineHeight=cfg.hlh; el.style.color=col; const sib=[...el.parentElement.children].filter(c=>c!==el&&c.textContent.trim()&&getComputedStyle(c).fontSize===getComputedStyle(el).fontSize&&beige(getComputedStyle(c).color)); sib.forEach(c=>c.style.color=col);}}
 // 3) resto: recolor beige y apoyos más grandes
 const hookSz=Math.max(...walker().map(n=>parseFloat(getComputedStyle(n.parentElement).fontSize)));
 for(const n of walker()){const el=n.parentElement,cs=getComputedStyle(el),t=n.textContent.trim(); if(isPill(el)||isCnt(t))continue;
   const fs=parseFloat(cs.fontSize);
   if(beige(cs.color)) el.style.color=(fs>=100)?(cfg.hook?cfg.hook[2]:'#CAD3DD'):(fs>=80?'#FFFFFF':sup);
   if(!(cfg.conn||[]).some(c=>t.indexOf(c[0].slice(0,6))>=0) && fs>=28 && fs<=56 && fs<hookSz*0.6 && !el.dataset.ok){el.style.fontSize=Math.min(Math.round(fs*(cfg.k||1.2)),56)+'px'; el.dataset.ok=1}
 }
 // 4) desplazar el bloque principal
 if(cfg.supdy){const n=walker().find(x=>x.textContent.indexOf(cfg.supt||'Te explico')>=0); if(n){let e=n.parentElement; const abs=(x)=>getComputedStyle(x).position==='absolute'; let t=abs(e)?e:(abs(e.parentElement)&&e.parentElement.children.length===1?e.parentElement:null); if(t){t.style.top=(parseFloat(getComputedStyle(t).top)+cfg.supdy)+'px';} else {e.style.position='relative'; e.style.top=cfg.supdy+'px';}}}
 if(cfg.top!=null){const n=walker().find(x=>x.textContent.indexOf(((cfg.conn||[[cfg.hook&&cfg.hook[0]]])[0][0]))>=0); if(n){let a=n.parentElement; while(a&&a!==L&&getComputedStyle(a).position!=='absolute')a=a.parentElement; if(a&&a!==L){a.style.top=cfg.top+'px'; a.style.bottom='auto';}}}
 if(cfg.dy){const n=walker().find(x=>x.textContent.indexOf(((cfg.conn||[[cfg.hook&&cfg.hook[0]]])[0][0]))>=0); if(n){let a=n.parentElement; while(a&&a!==L&&getComputedStyle(a).position!=='absolute')a=a.parentElement; if(a&&a!==L){const cs=getComputedStyle(a); if(cs.top!=='auto'&&cs.bottom==='auto'||a.style.top) a.style.top=(parseFloat(cs.top)+cfg.dy)+'px'; else a.style.bottom=(parseFloat(cs.bottom)-cfg.dy)+'px';}}}
 return 1}'''

async def AJUSTE(pg,nom,i):
    cfg=dict(CFG.get((nom,i),{})); cfg.setdefault('sup', C_ if (cfg.get('hook') and cfg['hook'][2]==W_) else W_)
    await pg.evaluate(JS,cfg)

def TR(path, crop=None):
    """tinte azul-gris de la marca que ACLARA (gamma<1): la cara no se retoca, solo recibe la luz del tratamiento"""
    import io, base64, numpy as np
    from PIL import Image
    import recetas_feed as R
    im = Image.open(path).convert('RGB')
    if crop:
        w, h = im.size; im = im.crop((int(crop[0]*w), int(crop[1]*h), int(crop[2]*w), int(crop[3]*h)))
    a = R._arr(im); L = (0.299*a[..., 0] + 0.587*a[..., 1] + 0.114*a[..., 2])[..., None]
    a = (0.40*a + 0.60*L) * np.array([0.86, 0.97, 1.15]); a = np.clip(a ** 0.78 * 1.04, 0, 1)
    im2 = R._img(a); b = io.BytesIO(); im2.save(b, 'JPEG', quality=90); return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()

MED = {
 ('29-dic',1):(['Antes de pedirte','exámenes,'],'quiero entender'), ('29-dic',4):(['Por eso no pido','un paquete.'],'Cada examen'),
 ('29-dic',5):(['La otra','se mide.'],'Con pruebas'), ('29-dic',6):(['¿Empezamos por','tu historia?'],'Escribe HISTORIA'),
 ('31-dic',1):(['Las','tres preguntas'],'que más me hicieron'), ('31-dic',2):(['01 · ¿Los péptidos','son seguros?'],'Depende del'),
 ('31-dic',3):(['02 · ¿Qué examen','me hago primero?'],'No hay uno'), ('31-dic',4):(['03 · ¿En cuánto','tiempo','veo un cambio?'],'Lo que se siente'),
 ('31-dic',5):(['¿Cuál es','la tuya?'],'Mándame'), ('03-ene',1):(['¿Con qué sales','de una primera','valoración?'],'Lo que te llevas'),
 ('03-ene',2):(['Una lectura','de tu historia.'],''), ('03-ene',3):(['Un plan','por escrito.'],''),
 ('03-ene',4):(['Exámenes','con propósito.'],'Cada orden'), ('03-ene',5):(['Tu primera','valoración','te espera.'],'Escribe VALORACI'),
}
_aj = AJUSTE
async def AJUSTE(pg,nom,i):
    import os
    if os.environ.get('V1B') and (nom,i)==('29-dic',1):
        MED[(nom,i)]=(['Antes de pedirte','exámenes,'],'quiero entender')
    await _aj(pg,nom,i)
    if (nom,i) in MED:
        l,b = MED[(nom,i)]
        js = open('/home/user/lci-brand-system/feed-2026/build/medir_tit.js').read()
        r = await pg.evaluate('('+js+')('+json.dumps(l)+','+json.dumps(b)+',22,'+str(18 if (os.environ.get('V1B') and (nom,i)==('29-dic',1)) else 40)+')')
        print(nom,i,r)


def TRB(path, crop=None, y0=0.55, y1=1.0, fuerza=0.45, claro=True):
    """tinte azul-gris + rampa suave de oscurecimiento vertical (y0→y1) hecha EN la foto, para que el titular se lea sobre prendas blancas"""
    import io, base64, numpy as np
    from PIL import Image
    import recetas_feed as R
    im = Image.open(path).convert('RGB')
    if crop:
        w, h = im.size; im = im.crop((int(crop[0]*w), int(crop[1]*h), int(crop[2]*w), int(crop[3]*h)))
    a = R._arr(im); L = (0.299*a[..., 0] + 0.587*a[..., 1] + 0.114*a[..., 2])[..., None]
    mix = 0.38 if claro else 0.0
    a = (mix*a + (1-mix)*L) * (np.array([0.86, 0.97, 1.15]) if claro else np.array([0.90, 0.98, 1.13])); a = np.clip(a ** (0.78 if claro else 1.0) * 1.04, 0, 1)
    h = a.shape[0]; y = np.linspace(0, 1, h)[:, None, None]; t = np.clip((y - y0) / max(1e-6, y1 - y0), 0, 1); t = t*t*(3-2*t)
    a = a * (1 - fuerza * t) * (1 - 0.0)
    im2 = R._img(a); b = io.BytesIO(); im2.save(b, 'JPEG', quality=90); return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
