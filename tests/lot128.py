# 8.8.3 · Leçon du jour du carnet : morceaux de texte séparés pour la traduction anglaise
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
sub('''function cnSerTxt(c, q) {
    const r = q.restRun ? "récupération en trottinant" : q.rest != null && q.rest !== "" && +q.rest > 0 ? "récupération " + durLabel(+q.rest) : "";
    return [(c.type === "dist" ? fmt(+q.dist || 0, 0) + " m" : durLabel(+q.dur || 0)), q.pct != null && q.pct !== "" ? "à " + fmt(+q.pct, 0) + " % de VMA" : "", r].filter(Boolean).join(" · ");
}''','''function cnSerTxt(c, q) {
    const r = q.restRun ? "récupération en trottinant" : q.rest != null && q.rest !== "" && +q.rest > 0 ? "récupération " + durLabel(+q.rest) : "";
    return [(c.type === "dist" ? fmt(+q.dist || 0, 0) + " m" : durLabel(+q.dur || 0)), q.pct != null && q.pct !== "" ? "à " + fmt(+q.pct, 0) + " % de VMA" : "", r].filter(Boolean).map(x => `<span>${esc(x)}</span>`).join(" · ");
}''')
sub('''return `<li>Série ${j + 1} : ${esc(cnSerTxt(c, q))}${at''','''return `<li><span>Série ${j + 1} :</span> ${cnSerTxt(c, q)}${at''')
sub('''${c.balT ? ` <span class="hint">signal toutes les ${c.balT} s</span>` : ""}''','''${c.balT ? ` <span class="hint">signal de balise toutes les ${c.balT} s</span>` : ""}''')
sub('''<h2>📋 Ma leçon du jour${t ? " · " + esc(t) : ""}</h2>''','''<h2>📋 Ma leçon du jour${t ? `<span> · ${esc(t)}</span>` : ""}</h2>''')
open(p,'w',encoding='utf-8').write(s); print('ok')
# (ajout) règles du test en morceaux séparés
s=open(p,encoding='utf-8').read()
a='''${(F.regles || []).length ? `<p class="hint">${F.regles.map(esc).join(" ")}</p>` : ""}'''
if a in s: s=s.replace(a,'''${(F.regles || []).length ? `<p class="hint">${F.regles.map(x => `<span>${esc(x)}</span>`).join(" ")}</p>` : ""}''')
open(p,'w',encoding='utf-8').write(s)
