import sys,os
sys.path.insert(0,'/home/user/lai-brand-system/plugins/lai-suite/skills/lai-design-system/assets')
from brand import *
OUT='/home/user/lci-brand-system/feed-2026/navidad-2026/'
def pieza(nombre,formato,ytop,motivo=False):
    im=lienzo(formato); fondo_profundo(im); W,H=im.size; m=margen(im)
    poner_logo(im,'wordmark-blanco',m,ytop,ancho=round(.34*W),anclaje='lt')
    y=ytop+(560 if formato=='story' else 290)
    big=formato=='story'
    if motivo:
        import random; random.seed(7); d=ImageDraw.Draw(im,'RGBA')
        cx,top,hh=(800,300,470) if big else (860,108,250); n=9
        for i in range(n):
            yy=top+60+i*(hh-60)/(n-1); k=1+i*2 if i<n else 1
            wdt=(hh*0.42)*(i+1)/n
            for j in range(k):
                xx=cx+(-wdt+2*wdt*j/(k-1)) if k>1 else cx
                r=(5 if big else 4)+ (2 if (i+j)%4==0 else 0)
                d.ellipse((xx-r,yy-r,xx+r,yy+r),fill=rgb('blanco' if (i+j)%3 else 'periwinkle_cl',215 if (i+j)%3 else 235))
        diamante(im,cx,top+22,(36 if big else 26),'blanco',255)
        for _ in range(22):
            x0=random.randint(m,W-m); y0=random.randint(ytop+(0 if big else 0),top+hh+40 if big else top+hh)
            if abs(x0-cx)<hh*0.5 and y0>top: continue
            if x0<m+int(.34*W)+80 and y0<420: continue
            diamante(im,x0,y0,random.choice([5,7,10]),'periwinkle_cl',random.choice([120,170,220]))
    ph=F('lato','bold',26)
    ytxt=H-(190 if big else round(m*1.2))
    def bloque(im,y):
        texto(im,(m,y),'NAVIDAD 2026',F('lato','bold',30 if big else 28),'periwinkle_cl',espaciado=9)
        y+=74
        f1=F('lato','bold',104 if big else 92); f2=F('lato','black',250 if big else 215)
        yb1=y+f1.getbbox('l',anchor='ls')[1]*-1 if False else y+int(f1.size*0.95)
        texto(im,(m,yb1),'Feliz Navidad,',f1,'blanco',anclaje='ls')
        asc2=-f2.getbbox('l',anchor='ls')[1]
        yb2=yb1+int(f1.size*0.24)+asc2
        texto(im,(m,yb2),'colega.',f2,'periwinkle_cl',anclaje='ls')
        y=yb2+int(f2.size*0.30)
        y=parrafo(im,(m,y),'Gracias por estudiar con nosotros este año. Que la evidencia siga siendo tu mejor herramienta, y que estas fiestas te den tiempo para descansar.',F('lato','light',40 if big else 36),'blanco',ancho_max=W-2*m,interlinea=1.38)
        y+=26
        texto(im,(m,y),'— Longevity Academic Institute',F('lato','italic',36 if big else 33),'blanco')
        return y+(44 if big else 40)
    y0=y; h=bloque(lienzo(formato),y0)-y0
    pill_top=ytxt-34
    fin=pill_top-(70 if big else 60)
    y=y0+max(0,(fin-y0-h)//2)
    bloque(im,y)
    pill(im,(m,ytxt-34),'@longevityacademicinstitute   ·   longevityacademicinstitute.com',ph,relleno='periwinkle_cl',color='navy',padx=40,pady=15,anclaje='l')
    guardar(im,OUT+nombre)
pieza('LAI-navidad-post-v3.png','carrusel',108)
pieza('LAI-navidad-historia-v3.png','story',250)
pieza('LAI-navidad-post-v3b.png','carrusel',108,True)
pieza('LAI-navidad-historia-v3b.png','story',250,True)
