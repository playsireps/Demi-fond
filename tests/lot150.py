# 8.11.0 · Modèle « une ligne par élément » : Élèves (console en lignes), Carnet (lignes clés) ;
# Je prépare sans barre d'onglets (retour à la leçon) ; classe affichée en grand, choisie et gérée à l'Accueil
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
# --- classe en grand, changement par l'Accueil
sub('''function classPicker() {''','''function classBadge() {
    return `<div class="cls-big"><span class="cls-n">🏫 ${esc(cls().name)}</span><button class="btn small ghost" data-action="go" data-view="home" title="Le choix et la gestion des classes se font à l'Accueil">⌂ Changer de classe</button></div>`;
}
function classPicker() {''')
sub('''${backBtn()}${isEleve() ? teamChip() + evalPendBtn() + pjBtn() : classPicker() + partChip() + lessonShareBtn()}''','''${backBtn()}${isEleve() ? teamChip() + evalPendBtn() + pjBtn() : classBadge() + partChip() + lessonShareBtn()}''')
sub('''<span class="class-chip on">🏫 ${esc(cls().name)}</span>${teamChip()}</div>` : classPicker()}''','''<span class="class-chip on">🏫 ${esc(cls().name)}</span>${teamChip()}</div>` : classBadge()}''')
sub('''<section class="card strong compact"><h2>${U.ico} ${U.t}</h2>${classPicker()}''','''<section class="card strong compact"><h2>${U.ico} ${U.t}</h2>${classBadge()}''')
# --- Je prépare : pas d'onglets, retour à la leçon
sub('''    const tabs = (P_.grp || /^s[1234]$/.test(SK)) ? P_.tabs : tabsFor(ui.view), ban = SK === "u2" && isProf() && !(ui.view === "prep" && ui.sub === "lecon") ? leconBanHtml() : "";''','''    const isLec = ui.view === "prep" && ui.sub === "lecon", tabs = SK === "u2" && isProf() ? [] : (P_.grp || /^s[1234]$/.test(SK)) ? P_.tabs : tabsFor(ui.view), ban = SK === "u2" && isProf() && !isLec ? `<div class="btn-row"><button class="btn small primary" data-action="go" data-view="prep" data-sub="lecon">← Retour à la leçon</button></div>` + leconBanHtml() : "";''')
# --- Élèves : console en lignes
a0=s.index('function stuConsoleHtml() {'); a1=s.index('const cShort = c =>',a0)
s=s[:a0]+'''function stuConsoleHtml() {
    const K = cls(), pres = K.students.filter(x => !x.stat).length, nInap = K.students.filter(isInap).length;
    const row = (ico, l, txt, btns, k) => `<div class="lec-step${k && ui.stoOpen === k ? " open" : ""}"><span class="lec-i" aria-hidden="true">${ico}</span><div><b>${l}</b><div class="hint">${txt}</div></div><div class="lec-b">${btns}</div></div>`;
    const sw = (k, on, l) => `<button class="sto-sw" data-action="stoOpt" data-k="${k}" aria-pressed="${on}" aria-label="${l} : ${on ? "désactiver" : "activer"}">${on ? "Activé" : "Désactivé"}</button>`;
    return `<section class="panel lec-rec stu-console"><h2>⚙ Réglages des élèves · ${esc(K.name)}</h2>
    ${row("👥", "Présences", `${pres} présent(s) sur ${K.students.length} · ${runners().length} qui courent${nInap ? ` · ${nInap} inapte(s)` : ""}`, `<button class="btn small" data-action="jumpTo" data-to="stuTab">Faire l'appel</button>`)}
    ${row("🎯", "Attendus", `obligatoires · dans le tableau, course par course (${lessonCourses().map(c => esc(cShort(c))).join(", ")}) · ${imposed() ? "contrat imposé" : "contrat choisi par l'élève"}`, `<button class="btn small" data-action="jumpTo" data-to="stuTab">Régler</button>`)}
    ${STO.map(o => { const on = stoOn(o[0]); return row(o[1], o[2], on ? stoRecall(o[0]) : "désactivé · colonne masquée dans le tableau", sw(o[0], on, o[2]) + (on ? `<button class="btn small" data-action="stoOpen" data-k="${o[0]}" aria-expanded="${ui.stoOpen === o[0]}">${ui.stoOpen === o[0] ? "Fermer" : "Régler"}</button>` : ""), o[0]) + (on && ui.stoOpen === o[0] ? `<div class="sto-d lec-det">${stoDetail(o[0])}</div>` : ""); }).join("")}
    ${row("👁", "Mode relecture", ui.stuAll ? "activé : toutes les colonnes sont affichées et modifiables, même celles des options désactivées" : "affiche toutes les colonnes du tableau, modifiables, sans changer les options", `<button class="btn small ${ui.stuAll ? "primary" : ""}" data-action="stuAll" aria-pressed="${!!ui.stuAll}">${ui.stuAll ? "Désactiver" : "Activer"}</button>`)}
    </section>`;
}
'''+s[a1:]
sub('''  ${stuConsoleHtml()}
  <section class="panel">''','''  ${stuConsoleHtml()}
  <section class="panel" id="stuTab">''')
# --- Carnet : lignes clés
sub('''    $("#main").innerHTML = sectHeader() + `<h2 class="cn-part">📤 Avant le cours''','''    const wl = { serie: "à chaque série", course: "à chaque course", fin: "à la fin du cours" }, nInap = cls().students.filter(isInap).length, crow = (ico, l, txt, to) => `<div class="lec-step"><span class="lec-i" aria-hidden="true">${ico}</span><div><b>${l}</b><div class="hint">${txt}</div></div><button class="btn small" data-action="jumpTo" data-to="${to}">Régler</button></div>`;
    const recap = `<section class="panel lec-rec cn-rec"><h2>📓 Carnet de l'élève · ${esc(cls().name)}</h2>
    ${crow("🧭", "Entraînement imposé ou libre", esc(cnImpLabel()), "cnA-imp")}
    ${crow("📤", "Avant le cours", `${o.on ? "carnet proposé sur les tablettes" : "carnet non proposé"} · ${pjOn() ? "projet de course demandé" : "pas de projet de course"}${o.les ? " · leçon du jour montrée" : ""} · bilan ${wl[o.when] || ""}`, "cnA-avant")}
    ${crow("📥", "À la fin du cours", `${Object.keys(D).length} carnet(s) reçu(s) aujourd'hui · récupération avec 📥 Récupérer les saisies`, "cnA-fin")}
    ${crow("🩹", "Élève inapte", `${nInap} élève(s) inapte(s) aujourd'hui · ${(o.inap || []).length} case(s) visible(s) dans son carnet`, "cnA-inap")}
    ${crow("👁", "Aperçu sur la tablette", "ce que voit l'élève", "cnA-pv")}
    </section>`;
    $("#main").innerHTML = sectHeader() + recap + `<h2 class="cn-part" id="cnA-avant">📤 Avant le cours''')
sub('''  <section class="panel"><h2>🩹 Carnet de l'élève inapte</h2>''','''  <section class="panel" id="cnA-inap"><h2>🩹 Carnet de l'élève inapte</h2>''')
sub('''  <h2 class="cn-part">📥 À la fin du cours''','''  <h2 class="cn-part" id="cnA-fin">📥 À la fin du cours''')
sub('''  </section>` + cnPlansHtml() + cnPreviewHtml();''','''  </section>` + cnPlansHtml() + `<div id="cnA-pv"></div>` + cnPreviewHtml();''')
sub('''    return `<section class="panel cn-imp"><h2>🧭 Qui prépare l'entraînement ?</h2>''','''    return `<section class="panel cn-imp" id="cnA-imp"><h2>🧭 Qui prépare l'entraînement ?</h2>''')
# --- Accueil : gestion des classes
sub('''      <div class="row"><button class="btn primary small" data-action="classNew">＋ Ajouter une classe vide</button><button class="btn lane small" data-action="classCsv">📄 Ajouter une classe à partir d'un CSV</button></div></div>''','''      <div class="row"><button class="btn primary small" data-action="classNew">＋ Ajouter une classe vide</button><button class="btn lane small" data-action="classCsv">📄 Ajouter une classe à partir d'un CSV</button><button class="btn small" data-action="classRename">✏️ Renommer ${esc(cls().name)}</button><button class="btn small danger" data-action="classDelete">🗑 Supprimer ${esc(cls().name)}</button></div></div>''')
sub('''    <section class="card strong compact"><div class="row between"><h2 style="margin:0">⌂ Ma leçon du jour</h2>${classPicker()}</div>${ctx}</section>''','''    <section class="card strong compact ck-cls"><div class="row between"><h2 style="margin:0">🏫 Ma classe</h2><span class="hint">choisissez la classe : elle reste affichée en grand dans tous les menus</span></div>${classPicker()}
      <details class="cls-man" ${ui.clsMan ? "open" : ""}><summary data-action="clsMan">Gérer les classes : créer, importer, renommer, supprimer, reprendre des réglages</summary>${classesPanel()}</details></section>
    <section class="card strong compact"><div class="row between"><h2 style="margin:0">⌂ Ma leçon du jour</h2></div>${ctx}</section>''')
sub('''    <div class="btn-row" style="justify-content:center"><button class="btn small" data-action="classNew">＋ Nouvelle classe</button><button class="btn small" data-action="go" data-view="params">⚙ Réglages</button></div>''','''    <div class="btn-row" style="justify-content:center"><button class="btn small" data-action="go" data-view="params">⚙ Réglages</button></div>''')
# --- actions
sub('''        case "stoCk":''','''        case "stoOpen": {
            const sy = scrollY;
            ui.stoOpen = ui.stoOpen === el.dataset.k ? "" : el.dataset.k;
            render();
            scrollTo(0, sy);
            break;
        }
        case "jumpTo": {
            const t = document.getElementById(el.dataset.to);
            if (t)
                t.scrollIntoView(true);
            break;
        }
        case "clsMan":
            e.preventDefault();
            ui.clsMan = !ui.clsMan;
            { const sy = scrollY; render(); scrollTo(0, sy); }
            break;
        case "stoCk":''')
# --- CSS
sub('''\n.sp-time{''','''\n.cls-big{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin:4px 0}.cls-big .cls-n{font-size:1.5rem;font-weight:800;color:var(--ink,#0b2a5b);background:#fff4e6;border:2px solid #ff8a00;border-radius:12px;padding:4px 14px}
.sect-head.inline .cls-big .cls-n{font-size:1.15rem;padding:2px 10px}
.lec-b{display:flex;gap:6px;flex-wrap:wrap;justify-content:flex-end}.lec-det{margin:0 0 8px 44px;padding:8px 10px;border-left:3px solid #ff8a00;background:#fffaf3;border-radius:0 8px 8px 0}
.cls-man summary{cursor:pointer;font-weight:700;margin-top:8px}.cls-man .panel{box-shadow:none;margin:8px 0 0}
@media (max-width:600px){.lec-step{flex-wrap:wrap}.lec-b{width:100%;justify-content:flex-start}.lec-det{margin-left:0}.cls-big .cls-n{font-size:1.2rem}}
.sp-time{''')
open(p,'w',encoding='utf-8').write(s); print('ok')
