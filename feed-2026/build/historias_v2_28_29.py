"""Historias clínica 28-29 dic · v2 (foto a sangre completa, logo en esquina, soportes de Paola). NO publicar."""
import sys
from historias_lci import *
import historias_lci as HL
O = OUTB
def sop_html(h, S):
    s = S.get('sop'); col = S.get('lc', '#2A3649')
    if s == 'tarjeta':
        h = h.replace('<div id="tit" style="position:absolute;left:108px;right:108px;', '<div id="tit" style="position:absolute;left:52px;right:52px;padding:54px 56px 58px 56px;box-sizing:border-box;border-radius:42px;background:rgba(255,255,255,.60);backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);border:1.5px solid rgba(255,255,255,.8);box-shadow:0 24px 70px rgba(30,42,60,.16);')
    if s == 'blur':
        h = h.replace('<div id="tit" style="position:absolute;left:108px;right:108px;', '<div id="tit" style="position:absolute;left:52px;right:52px;padding:50px 56px 54px 56px;box-sizing:border-box;border-radius:44px;background:rgba(255,255,255,.34);backdrop-filter:blur(22px);-webkit-backdrop-filter:blur(22px);')
    if S.get('bw'): h = h.replace('text-wrap:balance', f"text-wrap:balance;max-width:{S['bw']}px")
    if s == 'linea':
        h = h.replace('<div id="tit" style="position:absolute;left:108px;right:108px;', f'<div id="tit" style="position:absolute;left:108px;right:108px;border-left:3px solid {col};padding-left:44px;box-sizing:border-box;')
        h = h.replace('</head>', f'<style>#tit::before,#tit::after{{content:"";position:absolute;left:-9px;width:15px;height:15px;border-radius:50%;background:{col}}}#tit::before{{top:-6px}}#tit::after{{bottom:-6px}}</style></head>', 1)
    return h
_mk = HL.make_html
HL.make_html = lambda S, lang: sop_html(_mk(S, lang), S)
LT = BK + 'lifestyle/'
items = []
def add(day, n, lang, S): items.append((f"{O}{lang}/{day}-{n}-v2.png", lang, S))
WHT = (250, 252, 255)
def bgx(path, crop=None, off=(0.5, 0.5), top=None, bot=(1470, 1690, 0.86), col=WHT, g=1.0, k=1.0, mirror=False):
    def f():
        im = cover(path, crop, off)
        if mirror: im = im.transpose(Image.FLIP_LEFT_RIGHT)
        a = bright(arr(im), g, k)
        if top: a = ramp(a, 0, top[0]/H, top[1], col, up=True)
        if bot: a = ramp(a, bot[0]/H, bot[1]/H, bot[2], col)
        return a
    return f
REF1 = '[1] Laukkanen T, et al. JAMA Intern Med. 2015;175(4):542-8.<br>doi:10.1001/jamainternmed.2014.8187'
# 28-1 · pregunta · blur detrás del bloque · acento navy
add(28, 1, 'ES', dict(bg=bgx(LT + 'ia-mesa-trucha-ceramica.jpg', (0.30, 0, 0.85, 1), top=(520, 0.55), mirror=True), c=['Cuando bajas de peso,'], h=['¿qué estás', 'perdiendo?'],
    b='Grasa, músculo o las dos cosas. La balanza sola no te lo dice.', light=True, top=430, hpx=124, sop='blur', hc='#2A3649'))
# 28-2 · idea · velo claro arriba · acento bronce
add(28, 2, 'ES', dict(bg=bgx(LT + 'mujer-crema-torso.jpg', None, (0.22, 0.5), top=(1100, 0.80)), c=['Dos personas,', 'el mismo peso.'], h=['Dos cuerpos', 'distintos.'],
    b='Por eso una meta en kilos se queda corta. Lo que importa es de qué está hecho el cambio.', light=True, top=400, hpx=118, hc='#6E4F28', bw=800))
# 28-3 · llamado al post · ADN claro · línea con nodos · acento acero
add(28, 3, 'ES', dict(bg=bgx(NV + 'w9pvzow9pvzow9pv.jpg', None, (0.5, 0.5)), c=['Hoy en el feed'], h=['Obesidad:', 'lo nuevo.'], b='Qué mostró el ensayo, qué efectos tiene y qué falta por saber.',
    light=True, top=420, hpx=124, bpx=40, sop='linea', lc='#3F6E9E', hc='#3F6E9E', bw=372))
# 29-2 · dato · moléculas · tarjeta de vidrio · acento navy
add(29, 2, 'ES', dict(bg=bgx(NV + 'oxuixboxuixboxui.jpg', (0, 0, 0.833, 0.833), (0.0, 0.0), bot=(1560, 1760, 0.5)), c=['Sauna,'], h=['4 a 7 veces', 'por semana.'],
    b='En 2315 hombres seguidos unos 20 años, ese grupo tuvo menos muerte súbita cardíaca que quienes iban una vez por semana [1].', light=True, bot=380, hpx=120, bpx=40, sop='tarjeta', ref=REF1, refy=1560))
# 29-3 · límite · foto oscura (única del día), texto directo · acento crema
add(29, 3, 'ES', dict(bg=bgx(NV + 'f80r88f80r88f80r.jpg', None, (0.5, 0.5), bot=None), c=['Una asociación'], h=['no es', 'una receta.'],
    b='Eran hombres finlandeses de 42 a 60 años. Si tienes una enfermedad del corazón o tomas medicamentos para la presión, pregunta antes.', top=420, hpx=124, bpx=40, hc='#E7DCCB'))
# 29-1 · pregunta · PENDIENTE foto de sauna (no hay en el banco); la maqueta deja la zona de texto libre · soporte: directo
add('29', '1-PENDIENTE-foto', 'ES', dict(bg=lambda: ramp(np.ones((H, W, 3))*np.array((232, 238, 245))/255., 0, 1, 0.0, WHT), c=['¿El sauna es un lujo'], h=['o un hábito?'],
    b='Respóndenos por mensaje: ¿cuántas veces al mes vas?', light=True, top=420, hpx=130, hc='#2A3649'))
if __name__ == '__main__':
    only = sys.argv[1:]
    sel = [it for it in items if not only or any(o in it[0] for o in only)]
    asyncio.run(render(sel))
