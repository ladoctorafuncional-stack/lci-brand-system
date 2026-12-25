import sys,asyncio,re,io,base64
sys.path.insert(0,'/home/user/lci-brand-system/plugins/lci-brand/skills/lci-piezas-graficas/assets')
import marca as M, recetas_feed as R
import numpy as np,cv2
from PIL import Image
from playwright.async_api import async_playwright
SP='/tmp/claude-0/s/972431650956/scratchpad/'; ROOT='/home/user/lci-brand-system/feed-2026/'
TXT={'EN':dict(a=("If the evidence calls for","a statin, I prescribe it.","If an infection needs antibiotics<br>or a hospital, that is the treatment."),
               b=("I don't stop","psychiatric medication","to “go natural.”",["And I don't fill patients with supplements.","That is not good medicine."])),
     'ES':dict(a=("Si la evidencia indica","una estatina, la formulo.","Si una infección requiere antibióticos<br>u hospitalización, ese es el tratamiento."),
               b=("No suspendo","medicación psiquiátrica","para «volverme natural».",["Y no lleno a mis pacientes de suplementos.","Eso no es buena medicina."]))}
FS=36
async def main():
    async with async_playwright() as p:
        import _navegador; b=await _navegador.lanzar(p); pg=await b.new_page(viewport={'width':1080,'height':1350})
        async def shot(html,path):
            await pg.set_content(html)
            try: await pg.wait_for_function('window.__lci_listo===true',timeout=6000)
            except Exception: await pg.wait_for_timeout(800)
            await pg.wait_for_timeout(250); await pg.locator('#lienzo').screenshot(path=path)
        for L in ('EN','ES'):
            M.IDIOMA=L.lower(); t=TXT[L]
            # a) estatina (fondo generado)
            await shot(R.r_derecha(*t['a'],None,fondo=R.gradiente('acero',seed=13),logo=("sello","claro","tl")),SP+f'n06-2-{L}.png')
            # b) marco: la foto original ya no existe → solo se limpia y rehace la LISTA, más grande
            bold,it,reg,lista=t['b']
            await pg.set_content(R.r_marco(bold,it,reg,lista,fondo=R.gradiente('noche',seed=1),logo=("principal","blanco","tr")))
            await pg.wait_for_timeout(600)
            r=await pg.evaluate("""()=>{const l=document.querySelector('[data-escala]').getBoundingClientRect();const bx=[...document.querySelectorAll('div')].find(d=>d.style.border&&d.style.border.includes('1.5px')).getBoundingClientRect();return {lx:l.left,ly:l.top,lw:l.width,lh:l.height,bb:bx.bottom,bl:bx.left}}""")
            print(L,r)
            src=cv2.imread(ROOT+f'{L}/20_02-02_N06-functional-rigor/03.jpg')
            g=cv2.cvtColor(src,cv2.COLOR_BGR2GRAY).astype(np.float32); bl=cv2.GaussianBlur(g,(0,0),9)
            y1,y2,x1,x2=int(r['ly'])-6,int(r['ly']+r['lh'])+30,int(r['lx'])-14,int(r['lx']+r['lw'])+40
            m=np.zeros(g.shape,np.uint8); sub=(g-bl)[y1:y2,x1:x2]; m[y1:y2,x1:x2]=((np.abs(sub)>7)|(g[y1:y2,x1:x2]>150)).astype(np.uint8)*255
            m=cv2.dilate(m,np.ones((9,9),np.uint8)); out=cv2.inpaint(src,m,7,cv2.INPAINT_TELEA)
            cv2.imwrite(SP+f'n06_clean_{L}.png',out)
            buf=io.BytesIO(); Image.open(SP+f'n06_clean_{L}.png').convert('RGB').save(buf,'JPEG',quality=95)
            u='data:image/jpeg;base64,'+base64.b64encode(buf.getvalue()).decode()
            lst=f'<div style="position:absolute;left:{round(r["lx"])}px;top:{round(r["bb"])}px;width:{round(1080*.80)}px">{M.conector(lista,fs=FS,color="#fff")}</div>'
            html=R._doc(lst,M.foto(u,None))
            await shot(html,SP+f'n06-3-{L}.png')
        await b.close()
asyncio.run(main())
