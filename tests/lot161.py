# 8.13.0 · Accueil enseignant : Ma classe + Ma leçon du jour (ce qui manque pour animer, avec un bouton vers le réglage) ;
# onglets Avant/Pendant/Après/Élèves/Carnet et lignes de validation retirés
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
sub('''    const T = [["avant", "Avant"], ["pendant", "Pendant"], ["apres", "Après"], ["eleves", "👥 Élèves"], ["carnet", "📓 Carnet de l'élève"]];
    $("#main").innerHTML = `<div class="cockpit">''','''    const lc = lessonCourses(), miss = [], go_ = (v, sb, l) => `<button class="btn small" data-action="go" data-view="${v}" data-sub="${sb}">${l}</button>`;
    if (!D.plan)
        miss.push(["Aucune leçon datée d'aujourd'hui", "Préparez la leçon du jour ou choisissez une séance de la séquence.", go_("prep", "lecon", "📋 Préparer la leçon")]);
    else if (!(D.plan.items || []).some(x => /^(course|test|frac|loups|aventuriers|kart|model)/.test(x)))
        miss.push(["La leçon ne contient aucune course, aucun jeu ni aucun test", "Ajoutez au moins un élément à animer.", go_("prep", "lecon", "📋 Régler la leçon")]);
    if (!D.pres.length)
        miss.push(["Aucun élève présent", "Faites l'appel avant d'animer.", go_("prep", "eleves", "👥 Faire l'appel")]);
    else if (!D.part.length)
        miss.push([`Aucun partant pour ${esc(D.c.name)}`, "Choisissez les élèves qui courent.", go_("prep", "eleves", "👥 Élèves")]);
    if (D.noVma.length)
        miss.push([`${D.noVma.length} VMA manquante(s)`, D.noVma.slice(0, 6).map(x => esc(x.prenom)).join(", ") + (D.noVma.length > 6 ? "…" : "") + " : sans VMA, pas d'attendu ni de repères d'allure.", go_("prep", "eleves", "👥 Compléter les VMA")]);
    const ready = `<div class="ck-ready">${miss.length ? `<h3>⚠ À régler avant d'animer la leçon</h3><ul class="ck-miss">${miss.map(m => `<li><div><b>${m[0]}</b><div class="hint">${m[1]}</div></div>${m[2]}</li>`).join("")}</ul>` : `<p class="ck-ok">✔ Tout est prêt pour animer la leçon.</p>`}
      <div class="btn-row">${D.plan ? go_("prep", "lecon", "📋 Voir la leçon") : ""}<button class="btn ${miss.length ? "" : "primary"}" data-action="go" data-view="course">⏱ Animer la leçon${lc.length ? ` · ${esc(lc[0].name)}` : ""}</button></div></div>`;
    $("#main").innerHTML = `<div class="cockpit">''')
sub('''    <section class="card strong compact"><div class="row between"><h2 style="margin:0">⌂ Ma leçon du jour</h2></div>${ctx}</section>
    <div class="tabs" role="tablist">${T.map(([k2, l]) => `<button class="tab ${tab === k2 ? "on" : ""}" role="tab" aria-selected="${tab === k2}" data-action="ckTab" data-t="${k2}">${l}</button>`).join("")}</div>
    <section class="card">${body}</section>''','''    <section class="card strong compact"><div class="row between"><h2 style="margin:0">⌂ Ma leçon du jour</h2></div>${ctx}${ready}</section>''')
sub('''\n.sp-time{''','''\n.ck-ready{margin-top:10px}.ck-miss{list-style:none;padding:0;margin:6px 0}.ck-miss li{display:flex;align-items:center;justify-content:space-between;border:1px solid #f3c27a;background:#fff8ec;border-radius:10px;padding:8px 10px;margin:0 0 6px}.ck-miss li>div{margin-right:10px}.ck-ok{font-weight:800;color:#1b7a3a;margin:6px 0}
@media (max-width:600px){.ck-miss li{flex-wrap:wrap}.ck-miss li .btn{margin-top:6px}}
.sp-time{''')
open(p,'w',encoding='utf-8').write(s); print('ok')
