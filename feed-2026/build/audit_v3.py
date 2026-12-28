import sys; sys.argv=['x']
import historias_v3 as V
from historias_v3 import *
sys.path.insert(0, A)
from auditar_pieza import auditar_html
for (p, lang, S) in V.items:
    h = HL.make_html(S, lang)
    try: f = auditar_html(h, SC + 'qa.png')
    except Exception as e: f = ['ERR ' + str(e)[:80]]
    print(os.path.basename(p), lang, [str(x)[:110] for x in f][:4])
