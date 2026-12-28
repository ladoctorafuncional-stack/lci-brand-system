from historias_lci import *
O = OUTB
LT = BK + 'lifestyle/'; CRL = BK + 'clinica-real/'
def T(es, en): return {'ES': es, 'EN': en}
items = []
def bg_bandb(path, y0, ph, crop=None, off=(0.5, 0.5), panel=(250, 252, 255), f=100):
    a = np.ones((H, W, 3))*np.array(panel)/255.; a[y0:y0+ph] = arr(cover(path, crop, off, (W, ph)))
    t = np.linspace(0, 1, f)[:, None, None]; t = t*t*(3-2*t); pn = np.array(panel)/255.
    a[y0:y0+f] = a[y0:y0+f]*t + pn*(1-t); a[y0+ph-f:y0+ph] = a[y0+ph-f:y0+ph]*(1-t[::-1]) + pn*t[::-1]; return a
def add(day, n, lang, S): items.append((f"{O}{lang}/{day}-{n}.png", lang, S))
# ───── 28 dic ─────
# LCI-28-1 Pregunta · trucha (foto horizontal: banda superior a ancho completo, sin estirar)
bgA = lambda: bg_band(LT + 'ia-mesa-trucha-ceramica.jpg', 806, None, (0.5, 0.0))
for lang, c, h, b in (('ES', ['Cuando bajas de peso,'], ['¿qué estás', 'perdiendo?'], 'Grasa, músculo o las dos cosas. La balanza sola no te lo dice.'),
                      ('EN', ['When you lose weight,'], ['what are you', 'losing?'], "Fat, muscle or both. The scale alone can't tell you.")):
    add(28, 1, lang, dict(bg=bgA, c=c, h=h, b=b, light=True, top=1000, hpx=130, logo='navy', ly=830))
# LCI-28-2 Idea · mujer-crema-torso (banda superior)
bgB = lambda: bg_band(LT + 'mujer-crema-torso.jpg', 800, (0, 0, 1, 0.64), (0.5, 0.0))
for lang, c, h, b in (('ES', ['Dos personas,', 'el mismo peso.'], ['Dos cuerpos', 'distintos.'], 'Por eso una meta en kilos se queda corta. Lo que importa es de qué está hecho el cambio.'),
                      ('EN', ['Two people,', 'the same weight.'], ['Two different', 'bodies.'], "That's why a goal in kilos falls short. What matters is what the change is made of.")):
    add(28, 2, lang, dict(bg=bgB, c=c, h=h, b=b, light=True, top=985, hpx=118, logo='navy', ly=840))
# LCI-28-3 Llamado al post · miniatura GLEMWAY inclinada sobre fondo claro
for lang, c, h, b in (('ES', ['Hoy en el feed'], ['Obesidad:', 'lo nuevo.'], 'Qué mostró el ensayo, qué efectos tiene y qué falta por saber.'),
                      ('EN', ['On the feed today'], ['Obesity:', "what's new."], "What the trial showed, its side effects and what we still don't know.")):
    th = FD + f'GLEMWAY/{lang}/01.png'
    add(28, 3, lang, dict(bg=(lambda th=th: bg_thumb(th, 520, 1290, -5)), c=c, h=h, b=b, light=True, top=380, hpx=124, logo='navy', bpx=42))
# CR-28-1 Pregunta · ejecutiva (color real)
add(28, 1, 'CR', dict(bg=lambda: bg_full(LT + 'ejecutiva-ventana-v.jpg', None, (0.5, 0.5), (0.55, 0.78, 0.86, NAVY)),
    c=['¿Cómo te quieres'], h=['sentir en 2027?'], b='Escríbeme y te leo.', bot=330, hpx=118, lpos='tr'))
# CR-28-2 Idea · suplementos aclarada (única oscura del día)
add(28, 2, 'CR', dict(bg=lambda: bg_full(FD + 'fotos/gemini/suplementos-slate-oscuro.jpg', None, (0.0, 0.5), (0.58, 0.80, 0.55, NAVY), 0.72, 1.12),
    c=['A tu amiga', 'le sirvió.'], h=['¿Y a ti?'], top=400, hpx=140, cpx=84))
# CR-28-3 Adelanto · panel diagnóstico, a color
add(28, 3, 'CR', dict(bg=lambda: bg_band(CRL + 'real-panel-diagnostico-2.jpg', 760, (0, 0.305, 0.54, 0.59), (0.5, 0.5), (250, 252, 255)),
    c=['Mañana te cuento', 'qué quiero saber'], h=['antes de un', 'examen.'], b='6:45 a. m., en mi perfil.', light=True, top=960, hpx=104, logo='navy', ly=790))
# ───── 29 dic ─────
REF1 = '[1] Laukkanen T, et al. JAMA Intern Med. 2015;175(4):542-8.<br>doi:10.1001/jamainternmed.2014.8187'
# LCI-29-1 Pregunta · gafas masaje sofa
bgC = lambda: np.ones((H, W, 3))*np.array(PANEL)/255.
for lang, c, h, b in (('ES', ['¿El sauna es un lujo'], ['o un hábito?'], 'Respóndenos por mensaje: ¿cuántas veces al mes vas?'),
                      ('EN', ['Is the sauna a luxury'], ['or a habit?'], 'Message us: how many times a month do you go?')):
    add('29', '1-PENDIENTE-foto', lang, dict(bg=bgC, c=c, h=h, b=b, light=True, top=640, hpx=130, logo='navy', lpos='tl'))
# LCI-29-2 Dato con fuente · moléculas de agua
bgD = lambda: bg_full(NV + 'oxuixboxuixboxui.jpg', None, (0.5, 0.0), (0.38, 0.62, 0.88, (248, 251, 254)))
for lang, c, h, b in (('ES', ['Sauna,'], ['4 a 7 veces', 'por semana.'], 'En 2315 hombres seguidos unos 20 años, ese grupo tuvo menos muerte súbita cardíaca que quienes iban una vez por semana [1].'),
                      ('EN', ['Sauna,'], ['4 to 7 times', 'a week.'], 'Among 2,315 men followed for about 20 years, that group had fewer sudden cardiac deaths than men who went once a week [1].')):
    add(29, 2, lang, dict(bg=bgD, c=c, h=h, b=b, light=True, bot=420, hpx=124, bpx=42, ref=REF1, refy=1540, logo='navy', lpos='tl', ly=610))
# LCI-29-3 El límite · microscopio (banda)
bgE = lambda: bg_band(NV + '2l8j9r2l8j9r2l8j.jpg', 880, (0, 0.05, 1, 0.57), (0.5, 0.5))
for lang, c, h, b in (('ES', ['Una asociación'], ['no es', 'una receta.'], 'Eran hombres finlandeses de 42 a 60 años. Si tienes una enfermedad del corazón o tomas medicamentos para la presión, pregunta antes.'),
                      ('EN', ['An association'], ['is not a', 'prescription.'], 'These were Finnish men aged 42 to 60. If you have heart disease or take blood pressure medication, ask first.')):
    add(29, 3, lang, dict(bg=bgE, c=c, h=h, b=b, light=True, top=1050, hpx=128, bpx=40, logo='navy', ly=880))
# CR-29-1 Llamado al post · miniatura 01b
add(29, 1, 'CR', dict(bg=lambda: bg_thumb(FD + 'perfil-CR/29-dic-v2/01b.png', 520, 1290, -5),
    c=['Nuevo post:'], h=['tu historia', 'primero.'], b='Escribe HISTORIA en los comentarios.', light=True, top=380, hpx=124, logo='navy'))
# CR-29-2 Pregunta · iris
add(29, 2, 'CR', dict(bg=lambda: bg_full(NV + 'f09gc2f09gc2f09g.jpg', None, (0.5, 0.5)),
    c=['¿Qué te dijeron'], h=['que era normal?'], b='Cuéntame por mensaje.', light=True, bot=360, hpx=124, logo='navy'))
# CR-29-3 Idea · tubos
add(29, 3, 'CR', dict(bg=lambda: bg_bandb(NV + 'gm0vltgm0vltgm0v.jpg', 660, 980, (0, 0.30, 1, 0.84), (0.5, 0.5)),
    c=['Un examen sin pregunta'], h=['es solo', 'un número.'], light=True, top=370, hpx=106, logo='navy', lpos='tr'))
if __name__ == '__main__':
    only = sys.argv[1:]
    sel = [it for it in items if not only or any(o in it[0] for o in only)]
    asyncio.run(render(sel))
