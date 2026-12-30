# Guía para Claude Duet — cómo se hacen las piezas del feed LCI

Documento de traspaso. Léelo completo antes de producir o programar una pieza. Aprobado por la Dra. Carolina Rodríguez Morales.

## 1. Reparto de trabajo
| Quién | Hace |
|---|---|
| **Duet** | Lee Metricool (qué rinde, mejores horas, huecos del calendario) y emite un **brief** por pieza. |
| **Claude Code (diseño)** | Diseña la pieza con el motor LCI, la verifica y la deja en el repo y en Drive. |
| **Claude Code / Duet** | Programa en Metricool con el flujo de la sección 6. |

Antes de pedir una pieza, revisa `feed-2026/CALENDARIO.md`: la última columna dice cuáles ya están **PROGRAMADA en Metricool**. No dupliques temas ni fechas.

## 2. Brief que Duet debe entregar (una pieza = un brief)
```
Tema:            (una frase)
Objetivo:        (alcance / guardados / consultas, según Metricool)
Idioma:          EN y ES (siempre gemelas)
Fecha/hora:      EN 17:00 · ES 19:00, hora America/Bogota
Fuente científica: referencias ya identificadas (autor, revista, año, DOI) o "ninguna: pieza de marca"
Notas:           tono, foto sugerida del banco, advertencias
```
Si el tema afirma datos clínicos, Duet NO inventa cifras: sin referencia verificada, no hay pieza.

## 3. El motor (no se reinventa; se reutiliza)
Todo está en el repo `lci-brand-system`:
- Motor: `plugins/lci-brand/skills/lci-piezas-graficas/` — leer `SKILL.md` COMPLETO y `HANDOFF.md`.
- Módulos: `marca.py` (`M`), `recetas_feed.py` (`R`), `fx.py`, `titulos_lci.py`, en `assets/`.
- Fotos: `plugins/lci-fotos/skills/lci-banco-fotos/` (leer `SKILL.md` y `CATALOGO.md`). **Nunca foto cruda**: siempre `R.tratar(...)`, `R.vidrio(...)` o fondos del catálogo (`FXB`, `R.gradiente`).
- Scripts de ejemplo ya funcionando: `feed-2026/build/build_en.py`, `build_es.py`, `build_glemway.py`. **Copia uno y cambia solo el contenido**; no escribas HTML a mano.
- Cada lámina = una función `lambda:` que devuelve HTML (1080×1350) y se renderiza con Playwright/Chromium esperando `window.__lci_listo===true`.

Recetas disponibles (`R.r_*`): `r_centrado`, `r_derecha`, `r_titulo_arriba`, `r_cifra_titular`, `r_articulo` (ficha del estudio), `r_orbitas`, `r_red`, `r_circulos`, `r_cifras`, `r_palabra`, `r_cita`, `r_paso`, `r_poster`, `r_claro`, `r_marco`, `r_nodo_luz`, `r_icono`, `r_dato`, `r_ondas`, `r_tarjeta_datos`, `r_panel_claro`. Referencias al pie: `R.con_refs(html, "[1] Autor… doi:…")`.

## 4. Reglas de oro (la Dra. las exige; no se negocian)
1. **Marca:** navy `#2A3649`, azul claro `#CAD3DD`, dorado `#D2B58A`, crema `#EDE5DA`. Poppins (cuerpo), Mencken Std (titulares), acentos en itálica. Nada fuera de paleta.
2. **EN y ES gemelas.** El español es más largo: se re-rompen las líneas; que el EN pase NO garantiza el ES. Mirar CADA PNG/JPG en español. Coma decimal en ES (20,4 %), punto en EN.
3. **Cápsula de contacto por idioma** (`M.IDIOMA='es'` la cambia):
   - EN: (+57) 300 002 71 15 · @longevityclinicalinstitute
   - ES: (+57) 301 512 39 91 · @institutoclinicodelongevidad
   Nunca mezclar teléfono de un idioma con el usuario del otro.
4. **Un soporte distinto por pieza** (foto, vidrio, malla, galaxia…). No repetir el panel de vidrio a media pieza.
5. **Fotos:** expresiones neutras, luz dramática/bioluminiscente, estética clínica premium oscura. Nada de consultorio brillante, casual ni sonrisas de stock. Fotos de IA o de banco **nunca se presentan como pacientes reales**.
6. **Texto:** una sola línea de alineación izquierda; el sello nunca toca el texto; sin texto cortado ni pisando la cápsula de contacto.
7. **No se omite, altera ni inventa contenido** que la Dra. entregue como fuente.

## 5. Ciencia: cómo se verifica antes de diseñar
- Buscar cada estudio en **PubMed** (herramienta PubMed del conector): título, autores, revista, año, DOI, tamaño de muestra, diseño.
- Las cifras de la pieza deben coincidir con el abstract. Distinguir evidencia sólida (ECA, revisiones, metaanálisis) de emergente/preclínica; el caption lo dice.
- Estudios observacionales: el caption dice «asociación, no causalidad».
- Siempre se cita: autores, revista, año, DOI (pie de la lámina y caption).
- Ejemplos ya verificados en el feed: Leong 2015 Lancet (fuerza de agarre), Windred 2024 Sleep (regularidad del sueño), Bjelakovic 2012 Cochrane (antioxidantes), Bhasin 2018 JCEM (testosterona).
- Medicamentos nuevos: no afirmar registro INVIMA; decir «aún sin registro en Colombia» si aplica.

## 6. Flujo de publicación (autorizado por la Dra.)
1. Exportar las láminas como JPG a `feed-2026/EN/NN_MM-DD_slug/` y `feed-2026/ES/…` (`01.jpg`, `02.jpg`…).
2. Subir cada JPG a la carpeta de Drive pública «LCI Glemway post 2026-12» (id `1jd9fsjFP5EDweDKcM_DPNXkvtevvtWwF`), con nombre `EN_NN_MM.jpg` / `ES_NN_MM.jpg`.
3. Metricool `createScheduledPost`: Instagram, `autoPublish:true`, tipo `POST` (carrusel), medios con `https://drive.google.com/uc?export=download&id=<ID>` en el orden de las láminas.
   - ES → marca **Instituto Clínico de Longevidad**, blogId `7518889`, **19:00** Bogotá.
   - EN → marca **Longevity Clinical Institute**, blogId `7490730`, **17:00** Bogotá.
4. Caption: texto de la pieza + datos verificados + «Agenda tu consulta: link en la bio» / «Book your consultation: link in bio» + 3–5 hashtags. Sin afirmaciones que la pieza no respalde.
5. Marcar la pieza como **PROGRAMADA en Metricool (EN+ES)** en `feed-2026/CALENDARIO.md`, commit y push a la rama de trabajo.
6. No tocar publicaciones de otros procesos ya programadas (presión arterial 21-dic, Lp(a) 23-dic, Navidad 24-dic).

## 7. Control de calidad antes de programar
- Ver las láminas EN y ES a tamaño real (no solo miniaturas).
- Revisar: texto cortado, solapes con la cápsula, saltos de línea feos, cifras vs. fuente, teléfono correcto por idioma.
- Auditores del motor: `auditar_pieza.py`, `auditar_fuentes.py`, `auditar_fondos.py` en `assets/` (aún no corridos sobre el feed completo).

## 8. Piezas retenidas (esperan decisión de la Dra.)
Piezas de Paola (Thousand supplements, Exosomes, Muscle cells timeline, Schedule assessment, Your body knows): las versiones EN traen el teléfono de ES y están como imagen no editable; Exosomes tiene un reclamo comercial sin respaldo. También NB-recuperación (foto provisional), NC-wearables (faltan fotos reales) y P31-quote (sin revisar). No programarlas sin autorización.

## 9. Piezas editables
Las láminas se pueden entregar como HTML editable (un archivo por lámina, texto editable al clic) publicado como artefacto. Ejemplo: «LCI · Piezas editables · Lote 4». Los cambios hechos allí no se guardan solos: quien edita avisa qué cambió y se regeneran los JPG.
