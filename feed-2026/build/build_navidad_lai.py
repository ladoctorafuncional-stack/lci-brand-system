import sys,os
sys.path.insert(0,'/home/user/lai-brand-system/plugins/lai-suite/skills/lai-design-system/assets')
from brand import *
OUT='/home/user/lci-brand-system/feed-2026/navidad-2026/'
def pieza(nombre,formato,ytop):
    im=lienzo(formato); fondo_profundo(im); W,H=im.size; m=margen(im)
    poner_logo(im,'wordmark-blanco',m,ytop,ancho=round(.34*W),anclaje='lt')
    y=ytop+(560 if formato=='story' else 290)
    big=formato=='story'
    texto(im,(m,y),'NAVIDAD 2026',F('lato','bold',30 if big else 28),'periwinkle_cl',espaciado=9)
    y+=74
    texto(im,(m,y),'Feliz Navidad,',F('lato','bold',104 if big else 92),'blanco')
    y+=(120 if big else 108)
    texto(im,(m,y),'colega.',F('lato','black',250 if big else 215),'periwinkle_cl')
    y+=(300 if big else 260)
    y=parrafo(im,(m,y),'Gracias por estudiar con nosotros este año. Que la evidencia siga siendo tu mejor herramienta, y que estas fiestas te den tiempo para descansar.',F('lato','light',40 if big else 36),'blanco',ancho_max=W-2*m,interlinea=1.38)
    y+=26
    texto(im,(m,y),'— Longevity Academic Institute',F('lato','italic',36 if big else 33),'blanco')
    ph=F('lato','bold',26)
    ytxt=H-(190 if big else round(m*1.2))
    pill(im,(W//2,ytxt-34),'@longevityacademicinstitute   ·   longevityacademicinstitute.com',ph,relleno='periwinkle_cl',color='navy',padx=40,pady=15,anclaje='c')
    guardar(im,OUT+nombre)
pieza('LAI-navidad-post.png','carrusel',m:=108)
pieza('LAI-navidad-historia.png','story',250)
