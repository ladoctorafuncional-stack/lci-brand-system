"""Historias 28-31 dic · v3 (la Dra.: «acuérdate cómo es el estilo de fotografía de Longevity»).
Foto a sangre SIEMPRE con R.tratar(); texto directo sobre el aire de la foto (sin recuadro, tarjeta ni blur);
logo en esquina superior con aire hasta el titular; renglones juntos sin tocarse. NO publicar.
Uso: python3 historias_v3.py [clave ...]   (clave = parte del nombre, ej. 29-1 ES)"""
import sys
from historias_lci import *
import historias_lci as HL
O = OUTB
LT = BK + 'lifestyle/'; CRL = BK + 'clinica-real/'; DC = BK + 'dra-carolina/'; PAC = FD + 'fotos/pacientes/'; GEM = FD + 'fotos/gemini/'
def tr(path, modo, crop=None):
    u = R.tratar(path, modo, crop); return Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB')
def cov(im, off=(.5, .5), size=(W, H)):
    s = max(size[0]/im.width, size[1]/im.height); im = im.resize((round(im.width*s), round(im.height*s)), Image.LANCZOS)
    x = round((im.width-size[0])*off[0]); y = round((im.height-size[1])*off[1]); return im.crop((x, y, x+size[0], y+size[1]))
def bgt(path, modo, crop=None, off=(.5, .5), veils=(), mirror=False):
    """foto tratada a sangre; veils = [(y0_px, y1_px, fuerza, (r,g,b), up)] suaves para dar aire al texto"""
    def f():
        im = cov(tr(path, modo, crop), off)
        if mirror: im = im.transpose(Image.FLIP_LEFT_RIGHT)
        a = arr(im)
        for (y0, y1, fz, col, up) in veils: a = ramp(a, y0/H, y1/H, fz, col, up)
        return a
    return f
def shifted(path, modo, dy, scale=1.0, bgcol=None):
    """foto tratada, corrida hacia abajo dy px; el hueco superior se prolonga con la última fila del propio fondo (sin IA)"""
    def f():
        im = cov(tr(path, modo), (.5, .5))
        if scale != 1.0:
            im = im.resize((round(W*scale), round(H*scale)), Image.LANCZOS)
        cv = Image.new('RGB', (W, H)); top = im.crop((0, 0, im.width, 1)).resize((im.width, dy + 2)).filter(ImageFilter.GaussianBlur(6))
        if im.width != W:
            c0 = tuple(int(v) for v in np.asarray(im.crop((0, 0, 1, 1)).convert('RGB'))[0, 0]); cv = Image.new('RGB', (W, H), bgcol or c0)
            cv.paste(im, ((W-im.width)//2, dy)); return arr(cv)
        cv.paste(top, (0, 0)); cv.paste(im, (0, dy)); return arr(cv.crop((0, 0, W, H)))
    return f
_mk0 = HL.make_html
def _mk3(S, lang):
    h = _mk0(S, lang); up = S.get('hkup'); up = up.get(lang, 0) if isinstance(up, dict) else (up or 0); css = ''
    if up: css += '.ln:not(.hk)+.hk{margin-top:-%dpx}' % up
    if S.get('hk2'): css += '.hk+.hk{margin-top:-%dpx}' % S['hk2']
    return h.replace('</head>', '<style>' + css + '</style></head>', 1) if css else h
HL.make_html = _mk3
items = []
def add(day, n, lang, S): items.append((f"{O}{lang}/{day}-{n}-v3.png", lang, S))
NVY = (16, 26, 44); BRN = (34, 22, 12); WHT = (250, 252, 255)
REF1 = '[1] Laukkanen T, et al. JAMA Intern Med. 2015;175(4):542-8.<br>doi:10.1001/jamainternmed.2014.8187'
NVP = BK + 'nuevas-2026-10-25/Gemini_Generated_Image_'
def tx(es, en): return {'ES': es, 'EN': en}
# ─────────── CLÍNICA (ES y EN idénticas) ───────────
CL = {
 '28-1': (tx((['Cuando bajas de peso,'], ['¿qué estás', 'perdiendo?'], 'Grasa, músculo o las dos cosas. La balanza sola no te lo dice.'),
             (['When you lose weight,'], ['what are you', 'losing?'], "Fat, muscle or both. The scale alone can't tell you.")),
          dict(bg=bgt(PAC + 'Gemini_Generated_Image_o5kzhoo5kzhoo5kz.jpg', 'frio', None, (.5, .5), [(1020, 1560, .72, NVY, False), (0, 560, .68, NVY, True)]), bot=300, hpx=118, bpx=40, lpos='tr')),
 '28-2': (tx((['Dos personas,', 'el mismo peso.'], ['Dos cuerpos', 'distintos.'], 'Por eso una meta en kilos se queda corta. Lo que importa es de qué está hecho el cambio.'),
             (['Two people,', 'the same weight.'], ['Two different', 'bodies.'], "That's why a goal in kilos falls short. What matters is what the change is made of.")),
          dict(bg=bgt(GEM + 'espalda-bn-oscuro.jpg', 'bw', None, (.85, .5), [(880, 1560, .78, (6, 8, 12), False)]), bot=300, hpx=112, bpx=40, bw=560)),
 '28-3': (tx((['Hoy en el feed'], ['Obesidad:', 'lo nuevo.'], 'Qué mostró el ensayo, qué efectos tiene y qué falta por saber.'),
             (['On the feed today'], ['Obesity:', "what's new."], "What the trial showed, its side effects and what we still don't know.")),
          dict(bg=bgt(NVP + 'zfz82vzfz82vzfz8.jpg', 'natural', None, (.5, .5), [(1060, 1560, .72, NVY, False)]), bot=300, hpx=124, bpx=40)),
 '29-1': (tx((['¿El sauna es un lujo'], ['o un hábito?'], 'Respóndenos por mensaje: ¿cuántas veces al mes vas?'),
             (['Is the sauna a luxury'], ['or a habit?'], 'Message us: how many times a month do you go?')),
          dict(bg=bgt(NVP + 'lfd176lfd176lfd1.jpg', 'azul', None, (.5, .5), [(1080, 1560, .6, NVY, False)]), bot=300, hpx=130, bpx=42, lpos='tr')),
 '30-1': (tx((['Ese cansancio,'], ['¿desde cuándo?'], 'Si ya ni te acuerdas, vale la pena buscar la causa.'),
             (['That tiredness,'], ['since when?'], "If you can't remember, it's worth looking for the cause.")),
          dict(bg=bgt(PAC + 'Gemini_Generated_Image_cfjuxcfjuxcfjuxc.jpg', 'frio', None, (.5, .5), [(0, 1150, .85, NVY, True)]), top=470, hpx=130, bpx=42, bw=700, hkup=8)),
 '30-2': (tx((['Normal en el papel.'], ['Agotado', 'en la vida.'], 'Un resultado dentro del rango no explica por sí solo cómo te sientes.'),
             (['Normal on paper.'], ['Exhausted', 'in life.'], "A result within range doesn't explain, on its own, how you feel.")),
          dict(bg=bgt(NVP + 'h3uvxh3uvxh3uvxh.jpg', 'azul', None, (.5, .5), [(940, 1560, .8, NVY, False)]), bot=300, hpx=124, bpx=40)),
 '30-3': (tx((['Hoy en el feed'], ['No es solo', 'cansancio.'], 'La fatiga es un síntoma. Primero la causa, después el tratamiento.'),
             (['On the feed today'], ["It's not just", 'tiredness.'], 'Fatigue is a symptom. First the cause, then the treatment.')),
          dict(bg=bgt(NVP + 'gi6e5pgi6e5pgi6e.jpg', 'azul', None, (.5, .5), [(1060, 1560, .62, NVY, False)]), bot=300, hpx=124, bpx=42)),
 '31-1': (tx((['En 2026'], ['abrimos', 'la puerta.'], 'Longevity Clinical Institute, El Poblado, Medellín. Gracias por entrar.'),
             (['In 2026'], ['we opened', 'our doors.'], 'Longevity Clinical Institute, El Poblado, Medellín. Thank you for walking in.')),
          dict(bg=bgt(CRL + 'real-recepcion-sala.jpg', 'calido', None, (1.0, .5), [(980, 1600, .8, BRN, False)]), bot=300, hpx=124, bpx=40, hkup=6)),
 '31-2': (tx((['Este año,'], ['¿qué hábito', 'sí cumpliste?'], 'Aunque sea uno. Cuéntanos por mensaje.'),
             (['This year,'], ['which habit', 'did you keep?'], "Even if it's just one. Tell us in a message.")),
          dict(bg=bgt(PAC + 'Gemini_Generated_Image_ojisrmojisrmojis.jpg', 'ambar', (0, 0, 1, .90), (.5, .5), [(0, 1050, .85, BRN, True)]), top=450, hpx=112, cpx=72, bpx=40)),
 '31-3': (tx((['Feliz'], ['2027.'], 'Que empiece con calma, con los tuyos y con salud. El equipo de LCI.'),
             (['Happy'], ['2027.'], 'May it start calmly, with your people and in good health. The LCI team.')),
          dict(bg=bgt(PAC + 'Gemini_Generated_Image_ahpatsahpatsahpa.jpg', 'calido', None, (.5, .5), [(0, 1000, .5, BRN, True), (0, 1050, .35, BRN, True)]), top=470, hpx=190, cpx=96, bpx=42, hkup={'ES': 42, 'EN': 18})),
}
# 29-2 y 29-3 (sauna) esperan la foto de sauna de la Dra.: sin foto no se entrega.
# ─────────── CAROLINA RODRÍGUEZ MD (sin beige; 28-1 y 28-2 aprobadas, no se tocan) ───────────
CRI = {
 '28-3': dict(bg=bgt(CRL + 'real-panel-diagnostico-2.jpg', 'frio', None, (.5, .5), [(900, 1560, .82, NVY, False)]),
              c=['Mañana te cuento', 'qué quiero saber'], h=['antes de un', 'examen.'], b='6:45 a. m., en mi perfil.', bot=300, hpx=112, hk2=12),
 '29-1': dict(bg=bgt(DC + 'atendiendo/consulta-ejecutivo-resultados.jpg', 'frio', (.52, 0, 1, 1), (.5, .5), [(900, 1500, .78, NVY, False)]),
              c=['Nuevo post:'], h=['tu historia', 'primero.'], b='Escribe HISTORIA en los comentarios.', bot=300, hpx=124),
 '29-2': dict(bg=shifted(NVP + 'f09gc2f09gc2f09g.jpg', 'claro', 150, 0.80, None),
              c=['¿Qué te dijeron'], h=['que era normal?'], b='Cuéntame por mensaje.', light=True, bot=275, hpx=124, logo='navy'),
 '29-3': dict(bg=(lambda f=shifted(NVP + 'gm0vltgm0vltgm0v.jpg', 'claro', 230): ramp(f(), 1560/H, 1760/H, .85, WHT)),
              c=['Un examen sin pregunta'], h=['es solo', 'un número.'], light=True, top=470, hpx=112, logo='navy'),
 '30-1': dict(bg=bgt(NVP + '8axu5w8axu5w8axu.jpg', 'frio', None, (.5, .5), [(820, 1500, .8, NVY, False)]),
              c=['La misma comida.'], h=['Dos respuestas', 'distintas.'], b='En 800 personas, el azúcar en sangre respondió muy distinto a comidas idénticas [1].', bot=390, hpx=112, bpx=40, hkup=8,
              ref='[1] Zeevi D, et al. Cell. 2015;163(5):1079-94.<br>doi:10.1016/j.cell.2015.11.001', refy=1560),
 '30-3': dict(bg=bgt(NVP + 'bbdv2rbbdv2rbbdv.jpg', 'claro', None, (.5, .5), []),
              c=['Lo que sirve', 'en el promedio'], h=['hay que revisarlo', 'en ti.'], light=True, top=470, hpx=108, logo='navy'),
 '31-1': dict(bg=bgt(DC + 'atendiendo/consulta-ejecutivo-escucha.jpg', 'frio', (.52, 0, 1, 1), (.5, .5), [(940, 1560, .8, NVY, False)]),
              c=['Las tres preguntas'], h=['de mi 2026.'], b='¿Cuál es la tuya?', bot=300, hpx=124),
 '31-3': dict(bg=bgt(DC + 'dra-sentada.jpg', 'frio', None, (1.0, .5), [(960, 1600, .8, NVY, False)]),
              c=['Gracias,'], h=['2026.'], bot=300, hpx=190, cpx=96, hkup=14),
}
for k, (T, S) in CL.items():
    d, n = k.split('-')
    for lang in ('ES', 'EN'):
        c, h, b = T[lang]; add(d, n, lang, dict(S, c=c, h=h, b=b))
for k, S in CRI.items():
    d, n = k.split('-'); add(d, n, 'CR', S)
if __name__ == '__main__':
    only = sys.argv[1:]
    sel = [it for it in items if not only or any(o.replace(' ', '/') in it[0] or o in it[0] for o in only)]
    asyncio.run(render(sel))
