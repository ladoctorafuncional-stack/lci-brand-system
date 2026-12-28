from historias_lci import *
O = OUTB
LT = BK + 'lifestyle/'; CRL = BK + 'clinica-real/'; CL = BK + 'clinica/'; DC = BK + 'dra-carolina/'
items = []
def add(day, n, lang, S): items.append((f"{O}{lang}/{day}-{n}.png", lang, S))
def bg_bandb(path, y0, ph, crop=None, off=(0.5, 0.5), panel=(250, 252, 255), f=100):
    a = np.ones((H, W, 3))*np.array(panel)/255.; a[y0:y0+ph] = arr(cover(path, crop, off, (W, ph)))
    t = np.linspace(0, 1, f)[:, None, None]; t = t*t*(3-2*t); pn = np.array(panel)/255.
    a[y0:y0+f] = a[y0:y0+f]*t + pn*(1-t); a[y0+ph-f:y0+ph] = a[y0+ph-f:y0+ph]*t[::-1] + pn*(1-t[::-1]); return a
def bg_thumb_wall(wall, th, tw, cy, ang=-5):
    a = arr(cover(wall)); a = img(a).filter(ImageFilter.GaussianBlur(22)); a = arr(a)*0.45 + 0.55*np.array([246, 248, 251])/255.
    t = Image.open(th).convert('RGBA'); t = t.resize((tw, round(t.height*tw/t.width)), Image.LANCZOS)
    sh = Image.new('RGBA', (t.width+160, t.height+160), (0, 0, 0, 0)); sh.paste((20, 30, 45, 120), (80, 100, t.width+80, t.height+100)); sh = sh.filter(ImageFilter.GaussianBlur(34))
    sh.alpha_composite(t, (80, 80)); sh = sh.rotate(ang, expand=True, resample=Image.BICUBIC)
    base = img(a).convert('RGBA'); base.alpha_composite(sh, ((W-sh.width)//2, cy-sh.height//2)); return arr(base)
def pan(ph, y0=0): return None
# ───── 30 dic ─────
# LCI-30-1 Pregunta · sala de terapia clara
bg1 = lambda: bg_band(CRL + 'real-sala-terapia-dia-2.jpg', 880, (0, 0.0, 1, 0.80), (0.5, 0.5))
for lang, c, h, b in (('ES', ['Ese cansancio,'], ['¿desde cuándo?'], 'Si ya ni te acuerdas, vale la pena buscar la causa.'),
                      ('EN', ['That tiredness,'], ['since when?'], "If you can't remember, it's worth looking for the cause.")):
    add(30, 1, lang, dict(bg=bg1, c=c, h=h, b=b, light=True, top=1090, hpx=130, logo='navy', ly=910))
# LCI-30-2 Idea · rostro
bg2 = lambda: bg_band(NV + 'h3uvxh3uvxh3uvxh.jpg', 900, (0, 0.12, 1, 0.58), (0.5, 0.5))
for lang, c, h, b in (('ES', ['Normal en el papel.'], ['Agotado', 'en la vida.'], 'Un resultado dentro del rango no explica por sí solo cómo te sientes.'),
                      ('EN', ['Normal on paper.'], ['Exhausted', 'in life.'], "A result within range doesn't explain, on its own, how you feel.")):
    add(30, 2, lang, dict(bg=bg2, c=c, h=h, b=b, light=True, top=1090, hpx=124, logo='navy', ly=930, lpos='tr'))
# LCI-30-3 Llamado al post · portada P28 sobre pared clara desenfocada
for lang, c, h, b in (('ES', ['Hoy en el feed'], ['No es solo', 'cansancio.'], 'La fatiga es un síntoma. Primero la causa, después el tratamiento.'),
                      ('EN', ['On the feed today'], ["It's not just", 'tiredness.'], 'Fatigue is a symptom. First the cause, then the treatment.')):
    th = FD + f'{lang}/03_12-30_P28-just-tired/01.jpg'
    add(30, 3, lang, dict(bg=(lambda th=th: bg_thumb_wall(CRL + 'real-sala-espera-sofa.jpg', th, 520, 1330, -5)), c=c, h=h, b=b, light=True, top=380, hpx=124, logo='navy', bpx=42))
REF = '[1] Zeevi D, et al. Cell. 2015;163(5):1079-94.<br>doi:10.1016/j.cell.2015.11.001'
# CR-30-1 Dato con fuente
add(30, 1, 'CR', dict(bg=lambda: bg_band(LT + 'ia-mesa-colombiana-funcional.jpg', 700, None, (0.5, 0.5), (250, 252, 255)),
    c=['La misma comida.'], h=['Dos respuestas', 'distintas.'], b='En 800 personas, el azúcar en sangre respondió muy distinto a comidas idénticas [1].', light=True, top=860, hpx=124, bpx=40, logo='navy', ly=730, ref=REF, refy=1560, lpos='tl'))
# CR-30-2 Pregunta · texto arriba, foto abajo
add(30, 2, 'CR', dict(bg=lambda: bg_bandb(NV + '2jb7m12jb7m12jb7.jpg', 900, 740, (0, 0.33, 1, 0.715), (0.5, 0.5)),
    c=['¿Qué te cae mal a ti'], h=['y a nadie más?'], b='Escríbeme cuál.', light=True, top=380, hpx=124, logo='navy', lpos='tr'))
# CR-30-3 Mi frase · ADN claro
add(30, 3, 'CR', dict(bg=lambda: bg_bandb(NV + 'w9pvzow9pvzow9pv.jpg', 840, 800, (0, 0.38, 1, 0.80), (0.5, 0.5)),
    c=['Lo que sirve', 'en el promedio'], h=['hay que revisarlo', 'en ti.'], light=True, top=380, hpx=110, logo='navy', lpos='tl'))
# ───── 31 dic ─────
bg4 = lambda: bg_band(CRL + 'real-recepcion-sala.jpg', 860, (0, 0.0, 1, 0.78), (0.5, 0.5))
for lang, c, h, b in (('ES', ['En 2026'], ['abrimos', 'la puerta.'], 'Longevity Clinical Institute, El Poblado, Medellín. Gracias por entrar.'),
                      ('EN', ['In 2026'], ['we opened', 'our doors.'], 'Longevity Clinical Institute, El Poblado, Medellín. Thank you for walking in.')):
    add(31, 1, lang, dict(bg=bg4, c=c, h=h, b=b, light=True, top=1040, hpx=118, logo='navy', ly=890, lpos='tr'))
bg5 = lambda: bg_band(LT + 'ia-corredora-terraza-poblado.jpg', 800, (0.35, 0.12, 1, 0.78), (0.5, 0.5))
for lang, c, h, b in (('ES', ['Este año,'], ['¿qué hábito', 'sí cumpliste?'], 'Aunque sea uno. Cuéntanos por mensaje.'),
                      ('EN', ['This year,'], ['which habit', 'did you keep?'], "Even if it's just one. Tell us in a message.")):
    add(31, 2, lang, dict(bg=bg5, c=c, h=h, b=b, light=True, top=980, hpx=124, logo='navy', ly=830))
bg6 = lambda: bg_band(CL + 'sala-terapia-noche-variante.jpg', 1000, (0, 0.0, 1, 0.80), (0.5, 0.5))
for lang, c, h, b in (('ES', ['Feliz'], ['2027.'], 'Que empiece con calma, con los tuyos y con salud. El equipo de LCI.'),
                      ('EN', ['Happy'], ['2027.'], 'May it start calmly, with your people and in good health. The LCI team.')):
    add(31, 3, lang, dict(bg=bg6, c=c, h=h, b=b, light=True, top=1190, hpx=210, logo='navy', ly=1020, lpos='tl'))
# CR-31-1 Llamado al post
add(31, 1, 'CR', dict(bg=lambda: bg_thumb(FD + 'perfil-CR/31-dic-v2/01.png', 520, 1290, -5),
    c=['Las tres preguntas'], h=['de mi 2026.'], b='¿Cuál es la tuya?', light=True, top=380, hpx=124, logo='navy', lpos='tr'))
# CR-31-2 Cercanía
add(31, 2, 'CR', dict(bg=lambda: bg_band(LT + 'jugo-verde.jpg', 1000, (0, 0.0, 1, 0.85), (0.5, 0.5), (250, 252, 255)),
    c=['Esta noche,'], h=['sin culpa.'], light=True, top=1240, hpx=170, logo='navy', ly=1030, lpos='tl'))
# CR-31-3 Agradecimiento
add(31, 3, 'CR', dict(bg=lambda: bg_band(DC + 'dra-sentada.jpg', 1150, None, (0.5, 0.35), (250, 252, 255)),
    c=['Gracias,'], h=['2026.'], light=True, top=1330, hpx=170, logo='navy', ly=1180, lpos='tl'))
if __name__ == '__main__':
    only = sys.argv[1:]
    sel = [it for it in items if not only or any(o in it[0] for o in only)]
    asyncio.run(render(sel))
