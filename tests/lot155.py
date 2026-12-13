# 8.12.0 · « Je prépare la leçon » : le titre nomme la page ouverte
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
sub('''    <div class="card strong compact sect-head"><h2>${P_.ico} ${P_.t}</h2>''','''    <div class="card strong compact sect-head"><h2>${P_.ico} ${P_.t}${SK === "u2" && isProf() && !isLec ? ` · ${esc(pgName(ui.view, ui.sub))}` : ""}</h2>''')
sub('''            T[0] = SECT[SK].t;''','''            T[0] = SECT[SK].t + (SK === "u2" && isProf() && !(ui.view === "prep" && ui.sub === "lecon") ? " · " + pgName(ui.view, ui.sub) : "");''')
open(p,'w',encoding='utf-8').write(s); print('ok')
