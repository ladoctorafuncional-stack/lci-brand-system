import sys,asyncio,os,io,base64,random,math
A='/home/user/lci-brand-system/plugins/lci-brand/skills/lci-piezas-graficas/assets'; sys.path.insert(0,A)
import marca as M, recetas_feed as R
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance
from playwright.async_api import async_playwright
OUT='/home/user/lci-brand-system/feed-2026/navidad-2026/'
SC='/tmp/claude-0/s/972431650956/scratchpad/'
RES=OUT+'recursos-guirnalda/'
m=108; GOLD='#D2B58A'; CREAM='#EDE5DA'
def uri(im,fmt='JPEG',q=92):
    b=io.BytesIO(); (im.convert('RGB') if fmt=='JPEG' else im).save(b,fmt,**({'quality':q} if fmt=='JPEG' else {})); return f'data:image/{fmt.lower()};base64,'+base64.b64encode(b.getvalue()).decode()
# ---------- guirnalda ----------
corner=Image.open(RES+'guirnalda-esquina-transparente.png').convert('RGBA')
cn=np.array(corner)
def patches(size=120,n=400,seed=1):
    rnd=random.Random(seed); out=[]; H,W=cn.shape[:2]; tries=0
    while len(out)<n and tries<20000:
        tries+=1; x=rnd.randint(0,W-size); y=rnd.randint(0,H-size); p=cn[y:y+size,x:x+size]
        a=p[...,3]/255
        if a.mean()<.8: continue
        r,g,b=[p[...,i].astype(int) for i in range(3)]
        if ((b-r>40)&(a>.5)).mean()>.01: continue           # bolas azules
        if ((r>170)&(g>130)&(b<115)&(a>.5)).mean()>.01: continue  # bolas doradas
        out.append(Image.fromarray(p))
    return out
PATCH=patches()
def edge_patches(size=96,n=150,seed=9):
    rnd=random.Random(seed); out=[]; H,W=cn.shape[:2]; t=0
    while len(out)<n and t<40000:
        t+=1; x=rnd.randint(0,W-size); y=rnd.randint(0,H-size); p=cn[y:y+size,x:x+size]; a=p[...,3]/255
        if not (.28<a.mean()<.7): continue
        r,g,b=[p[...,i].astype(int) for i in range(3)]
        if ((b-r>40)&(a>.5)).mean()>.01 or ((r>170)&(g>130)&(b<115)&(a>.5)).mean()>.01: continue
        out.append(Image.fromarray(p))
    return out
SPR=[(corner.crop(c),r) for c,r in (((110,170,200,325),0),((255,225,345,325),0),((592,690,655,872),0),((515,668,640,748),90))]
def feather(im):
    w,h=im.size; yy,xx=np.mgrid[0:h,0:w]; d=np.sqrt(((xx-w/2)/(w/2))**2+((yy-h/2)/(h/2))**2)
    f=np.clip((1-d)/0.35,0,1); a=np.array(im); a[...,3]=(a[...,3]*f).astype(np.uint8); return Image.fromarray(a)
# bolas
bol=Image.open(RES+'bolas-navidad-transparente.png').convert('RGBA'); ba=np.array(bol)[...,3]
cols=np.where(ba.max(0)>20)[0]; groups=[]; s=cols[0]; p=cols[0]
for c in cols[1:]:
    if c-p>25: groups.append((s,p)); s=c
    p=c
groups.append((s,p))
def ball(i):
    x0,x1=groups[i]; sub=bol.crop((x0,0,x1+1,bol.height)); a=np.array(sub)[...,3]
    rows=np.where((a>40).sum(1)>60)[0]; top=max(rows[0]-14,0); return sub.crop((0,top,sub.width,sub.height))
def recolor(im,sat,val,tint=None):
    a=np.array(im).astype(float); rgb=a[...,:3]; g=rgb.mean(-1,keepdims=True)
    rgb=g+(rgb-g)*sat; rgb=rgb*val
    if tint: rgb=rgb*(1-tint[3])+np.array(tint[:3])*tint[3]
    a[...,:3]=np.clip(rgb,0,255); return Image.fromarray(a.astype(np.uint8))
BALLS={'oro':ball(1),'beige':recolor(ball(1),.32,1.22,(236,222,200,.25)),'hielo':recolor(ball(3),.45,1.65,(205,225,245,.38))}
def garland(W,H,story):
    rnd=random.Random(5); L=Image.new('RGBA',(W,H),(0,0,0,0))
    if story: y0,amp,th,bs,sw=30,96,92,80,2
    else: y0,amp,th,bs,sw=18,58,84,64,1
    def path(u):
        if sw==1: return (-40+u*(W+80), y0+amp*math.sin(math.pi*u))
        return (-40+u*(W+80), y0+amp*abs(math.sin(2*math.pi*u*0.5*sw)))
    N=int((W+80)/22); pts=[path(i/N) for i in range(N+1)]
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); layer=Image.new('RGBA',(W,H),(0,0,0,0))
    for rep in range(2):
        for i,(x,y) in enumerate(pts):
            j=min(i+1,N); k=max(i-1,0); ang=math.degrees(math.atan2(pts[j][1]-pts[k][1],pts[j][0]-pts[k][0]))
            for _ in range(2):
                p=rnd.choice(PATCH); sz=int(th*rnd.uniform(1.0,1.35)); p=p.resize((sz,sz),Image.LANCZOS)
                p=feather(p).rotate(-ang+rnd.uniform(-70,70),expand=True,resample=Image.BICUBIC)
                if rnd.random()<.5: p=p.transpose(Image.FLIP_LEFT_RIGHT)
                px=int(x+rnd.uniform(-8,8)-p.width/2); py=int(y+rnd.uniform(-th*.14,th*.14)-p.height/2)
                layer.alpha_composite(p,(px,py)) if 0<=px<=W-p.width and 0<=py<=H-p.height else layer.paste(p,(px,py),p) if False else None
    # recorte manual fuera de lienzo
    layer2=Image.new('RGBA',(W+300,H+300),(0,0,0,0))
    return layer
def fade_lr(im,f=12):
    a=np.array(im); w=a.shape[1]; ramp=np.ones(w)
    k=min(f,w//2)
    ramp[:k]=np.linspace(0,1,k); ramp[-k:]=np.linspace(1,0,k)
    a[...,3]=(a[...,3]*ramp[None,:]).astype(np.uint8); return Image.fromarray(a)
def garland2(W,H,story):
    rnd=random.Random(5); pad=200
    big=Image.new('RGBA',(W+2*pad,H+2*pad),(0,0,0,0))
    if story: y0,amp,th,bs,sw=30,96,92,80,2
    else: y0,amp,th,bs,sw=18,58,84,64,1
    def path(u):
        x=-40+u*(W+80)
        return (x, y0+(amp*math.sin(math.pi*u) if sw==1 else amp*abs(math.sin(math.pi*u*sw))))
    N=int((W+80)/20); pts=[path(i/N) for i in range(N+1)]
    for rep in range(2):
        for i,(x,y) in enumerate(pts):
            j=min(i+1,N); k=max(i-1,0); ang=math.degrees(math.atan2(pts[j][1]-pts[k][1],pts[j][0]-pts[k][0]))
            for _ in range(2):
                p=rnd.choice(PATCH); sz=int(th*rnd.uniform(1.0,1.35)); p=p.resize((sz,sz),Image.LANCZOS)
                p=feather(p).rotate(-ang+rnd.uniform(-70,70),expand=True,resample=Image.BICUBIC)
                if rnd.random()<.5: p=p.transpose(Image.FLIP_LEFT_RIGHT)
                px=int(x+rnd.uniform(-8,8)-p.width/2)+pad; py=int(y+rnd.uniform(-th*.14,th*.14)-p.height/2)+pad
                big.alpha_composite(p,(px,py))
    # ramitas naturales que caen por el borde inferior (siluetas reales del recurso, sin recorte)
    r2=random.Random(21); i=0
    while i<len(pts):
        x,y=pts[i]; i+=r2.randint(1,2)
        sp,pre=r2.choice(SPR); p=sp.rotate(pre,expand=True,resample=Image.BICUBIC) if pre else sp
        sc=(r2.uniform(80,135) if story else r2.uniform(58,92))/p.height; p=p.resize((max(8,int(p.width*sc)),int(p.height*sc)),Image.LANCZOS); p=fade_lr(p)
        p=p.rotate(r2.uniform(-22,22),expand=True,resample=Image.BICUBIC,center=(p.width/2,0))
        if r2.random()<.5: p=p.transpose(Image.FLIP_LEFT_RIGHT)
        big.alpha_composite(p,(int(x+r2.uniform(-12,12)-p.width/2)+pad,int(y+th*.02)+pad))
    # bolas integradas
    order=['oro','hielo','beige','hielo','oro','beige','hielo','oro','beige','hielo','oro','beige']
    nb=9
    for n in range(nb):
        u=(n+.5)/nb; x,y=path(u); b=BALLS[order[n%len(order)]]; s_=bs*rnd.uniform(.9,1.1)
        b=b.resize((int(s_*b.width/b.height*1.12),int(s_*1.12)),Image.LANCZOS).rotate(rnd.uniform(-6,6),expand=True,resample=Image.BICUBIC)
        big.alpha_composite(b,(int(x-b.width/2)+pad,int(y+bs*.05-b.height*.22)+pad))
    # sombra suave
    al=big.split()[3].filter(ImageFilter.GaussianBlur(9)); sh=Image.new('RGBA',big.size,(10,8,8,0)); sh.putalpha(al.point(lambda v:int(v*.38)))
    out=Image.new('RGBA',big.size,(0,0,0,0)); out.alpha_composite(sh,(0,10)); out.alpha_composite(big)
    return out.crop((pad,pad,pad+W,pad+H))
# ---------- piezas ----------
ZS,ZP=1.22,1.22
import os
VO=os.environ.get('VO','.55')
def build_html(story,layers):
    """layers: subconjunto de {'foto','guir','texto','logo'}"""
    H=1920 if story else 1350; M.IDIOMA='es'; R.W,R.H=1080,H
    src=Image.open(OUT+'foto-dra-navidad-biblioteca.png').convert('RGB')
    z=ZS if story else ZP
    big=src.resize((round(1080*z),round(1920*z)),Image.LANCZOS)
    x0=(big.width-1080)//2; bot=big.height-(0 if story else round(250*z))
    img=big.crop((x0,bot-H,x0+1080,bot))
    ly=250 if story else 150
    ty=270 if story else 190
    fs=(30,80,150,32,34) if story else (26,56,104,28,28)
    veil=f'linear-gradient(180deg,rgba(14,18,26,{VO}) 0%,rgba(14,18,26,{VO}) 44.5%,rgba(14,18,26,0) 47.8%)' if story else f'linear-gradient(180deg,rgba(14,18,26,{VO}) 0%,rgba(14,18,26,{VO}) 45%,rgba(14,18,26,0) 49%)'
    lab,g1,g2,bd,cl=fs
    pill=M.pill(institucional=False); pt=H-190 if story else H-round(m*1.2)
    logo=M.logo_cr('sello',color='#FFFFFF',h=150)
    G=''
    parts=[]
    if 'foto' in layers: parts.append(f'<div style="position:absolute;inset:0;background-image:url({uri(img)});background-size:cover"></div>')
    if 'velo' in layers: parts.append(f'<div style="position:absolute;inset:0;background:{veil}"></div>')
    if 'guir' in layers: parts.append(f'<img src="{G}" style="position:absolute;left:0;top:0;width:1080px;height:{H}px">')
    if 'texto' in layers: parts.append(f'''<div data-rol="txt" style="position:absolute;left:{m}px;right:{m+150+40}px;top:{ty}px">
      <div style="font-family:Poppins;font-weight:500;font-size:{lab}px;letter-spacing:.3em;color:{GOLD}">NAVIDAD 2026</div>
      <div style="font-family:'Mencken Std',serif;font-weight:700;font-size:{g1}px;line-height:1.05;color:#fff;margin-top:{18 if story else 12}px;white-space:nowrap">Gracias por</div>
      <div style="{M.it_css('hero_oscuro',g2,CREAM)}line-height:1.0;white-space:nowrap">confiar.</div></div>
      <div style="position:absolute;left:{m}px;right:{m}px;top:{ty+ (g1*1.05+g2+lab*1.3+(18 if story else 12)+(70 if story else 52))}px">
      <div style="font-family:Poppins;font-weight:300;font-size:{bd}px;line-height:1.36;color:#f3ece4;text-wrap:balance">Este año nacieron la academia, la clínica y el instituto de investigación. Nada de eso tendría sentido sin cada paciente y cada colega que creyó en medir antes de decidir.</div>
      <div style="font-family:'Mencken Std',serif;font-style:italic;font-size:{cl+2}px;color:#EBD3A6;margin-top:{26 if story else 20}px">— Con cariño, Carolina</div></div>
      <div data-rol="pie" style="position:absolute;left:{m}px;right:{m}px;top:{pt}px;background:rgba(20,26,37,.62);border-radius:20px">{pill}</div>''')
    if 'logo' in layers: parts.append(f'<div style="position:absolute;right:{m}px;top:{ly}px">{logo}</div>')
    body=''.join(parts)
    h=M.lienzo('story' if story else 'carrusel',body,fondo=None,theme='navy')
    return h
HIDE='<style>html,body,#lienzo{background:transparent!important}#lienzo .bg,#lienzo>.bg{display:none!important}</style>'
async def shot(b,h,path,H,transp):
    pg=await b.new_page(viewport={'width':1080,'height':H})
    if transp: h=h.replace('</head>',HIDE+'</head>',1)
    await pg.set_content(h)
    try: await pg.wait_for_function('window.__lci_listo===true',timeout=6000)
    except Exception: await pg.wait_for_timeout(800)
    await pg.wait_for_timeout(250); await pg.locator('#lienzo').screenshot(path=path,omit_background=transp); await pg.close()
async def main():
    async with async_playwright() as p:
        import _navegador; b=await _navegador.lanzar(p)
        for story,nm in ((False,'post'),(True,'historia')):
            H=1920 if story else 1350; d=OUT+f'capas-CR-v5/{nm}/'; os.makedirs(d,exist_ok=True)
            hfull=build_html(story,{'foto','velo','texto','logo'}); open(SC+f'CR5-{nm}-full.html','w').write(hfull)
            await shot(b,hfull,OUT+f'CR-navidad-{nm}-v5.png',H,False)
            await shot(b,build_html(story,{'foto'}),d+'1-foto.png',H,False)
            await shot(b,build_html(story,{'velo'}),d+'1b-velo.png',H,True)
            await shot(b,build_html(story,{'texto'}),d+'2-textos.png',H,True)
            await shot(b,build_html(story,{'logo'}),d+'3-logo-sello.png',H,True)
        await b.close()
asyncio.run(main())
