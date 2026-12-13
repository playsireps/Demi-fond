# 8.11.0 · finitions : pas de barre à un seul onglet, sauts sous la barre du haut, libellés du carnet
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
sub('''    ${tabs.length ? `<div class="tabs" role="tablist">${tabs.map(''','''    ${tabs.length > 1 ? `<div class="tabs" role="tablist">${tabs.map(''')
sub('''            if (t)
                t.scrollIntoView(true);''','''            if (t) {
                const tb = $("#topbar"), fx = tb && /fixed|sticky/.test(getComputedStyle(tb).position) ? tb.offsetHeight : 0;
                scrollTo(0, Math.max(0, t.getBoundingClientRect().top + (window.pageYOffset || 0) - fx - 8));
            }''')
sub('''<section class="panel lec-rec cn-rec"><h2>📓 Carnet de l'élève · ${esc(cls().name)}</h2>''','''<section class="panel lec-rec cn-rec"><h2>⚙ Réglages du carnet</h2>''')
sub('''<button class="btn small" data-action="jumpTo" data-to="${to}">Régler</button></div>`;''','''<button class="btn small" data-action="jumpTo" data-to="${to}">${to === "cnA-pv" ? "Voir" : "Régler"}</button></div>`;''')
sub('''<section class="panel lec-rec stu-console"><h2>⚙ Réglages des élèves · ${esc(K.name)}</h2>''','''<section class="panel lec-rec stu-console"><h2>⚙ Réglages des élèves</h2>''')
open(p,'w',encoding='utf-8').write(s); print('ok')
