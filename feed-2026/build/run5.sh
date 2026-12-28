export PYTHONPATH=/tmp/claude-0/s/972431650956/scratchpad/ocv410
cd /home/user/lci-brand-system/feed-2026/build && python3 build_plan_es_v5.py 2>&1 | grep -v "^$" | tail -7 && python3 - <<'P'
import sys
sys.path.insert(0,'/home/user/lci-brand-system/plugins/lci-brand/skills/lci-piezas-graficas/assets')
import auditar_pieza as AP
SC='/tmp/claude-0/s/972431650956/scratchpad/'
for i in range(1,6):
    o=SC+f'aud5_{i}.png'
    r=AP.auditar_html(open(SC+f'plan_{i}.html').read(), o)
    print(i, [x[:110] for x in r]); print('   ', AP.MEDIDAS.get(o))
P
