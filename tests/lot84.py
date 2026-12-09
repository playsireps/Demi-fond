#!/usr/bin/env python3
"""Lot 8.1.0-alpha · Incrément A : navigation permanente, cockpit « Ma leçon du jour », 6 univers, Paramètres.
Aucune donnée métier modifiée : seules la navigation et la présentation changent."""
import sys, re
p = sys.argv[1]
s = open(p, encoding="utf-8").read()

def sub(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)

# ---------- 1. CSS ----------
CSS = """
/* 8.1 · Incrément A : navigation enseignant, cockpit, univers, paramètres */
#topbar{flex-wrap:wrap}
#profNav{flex-basis:100%;display:flex;gap:6px;margin-top:2px}
#profNav[hidden]{display:none}
#profNav .pn{flex:1 1 0;min-width:0;min-height:48px;border:0;border-radius:12px;background:rgba(255,255,255,.14);color:#fff;font:inherit;font-weight:800;font-size:15px;
  display:flex;align-items:center;justify-content:center;gap:6px;padding:4px 6px;cursor:pointer;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#profNav .pn[aria-current="page"]{background:#fff;color:#082657}
#profNav .pn.chrono{background:#FF8A00;color:#fff;flex-grow:1.35;font-size:16px}
#profNav .pn.chrono[aria-current="page"]{background:#fff;color:#C25E00;box-shadow:inset 0 0 0 3px #FF8A00}
#profNav .pn .dot{width:10px;height:10px;border-radius:50%;background:#7CFF6B;box-shadow:0 0 0 2px rgba(0,0,0,.25);flex:none}
@media (max-width:560px){#profNav .pn{font-size:12px;flex-direction:column;gap:0;min-height:50px}#profNav .pn .ico{font-size:18px}}
body.hc #profNav .pn{background:#222;border:2px solid #fff}
body.hc #profNav .pn[aria-current="page"],body.hc #profNav .pn.chrono{background:#FFC400;color:#000}
.ck-ctx{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:8px}
.ck-ctx .it{background:#F2F7FD;border:1px solid #D4E3F5;border-radius:12px;padding:8px 10px;min-width:0}
.ck-ctx .it .l{font-size:12px;font-weight:800;color:#45607F;text-transform:uppercase;letter-spacing:.03em}
.ck-ctx .it .v{font-size:17px;font-weight:800;color:#082657;overflow:hidden;text-overflow:ellipsis}
.ck-ctx .it.wide{grid-column:1/-1}
.ck-list{list-style:none;margin:0;padding:0;display:grid;gap:8px}
.ck-row{display:flex;align-items:center;gap:10px;border:1px solid #D4E3F5;border-radius:12px;padding:8px 10px;background:#fff}
.ck-row .st{flex:none;min-width:34px;height:34px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:17px}
.ck-row .st.ok{background:#E3F6DF;color:#1E6B12}.ck-row .st.todo{background:#FFF1DC;color:#8A4B00}.ck-row .st.info{background:#E6F1FB;color:#0C447C}
.ck-row .tx{flex:1;min-width:0}.ck-row .tx b{display:block}.ck-row .tx .ck-sub{margin:2px 0 0;font-size:14px;color:#45607F;font-weight:600}
body.hc .ck-row .tx .ck-sub{color:#fff}
.ck-row .btn{flex:none}
.ck-big{display:flex;flex-wrap:wrap;gap:10px;align-items:center}
.ck-big .btn.huge{font-size:20px;min-height:60px;padding:10px 22px}
.uni-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:10px}
.uni-card{border:1px solid #D4E3F5;border-radius:16px;padding:12px;background:#fff;display:flex;flex-direction:column;gap:6px}
.uni-card h3{margin:0;font-size:18px}
.uni-card .links{display:flex;flex-wrap:wrap;gap:6px}
.uni-card .links .btn{min-height:40px}
.uni-card.open{cursor:pointer}
.uni-ref{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:10px}
.uni-ref .pm-btn{text-align:left}
.par-sec h2{margin-top:0}
body.hc .ck-ctx .it,body.hc .ck-row,body.hc .uni-card{background:#000;color:#fff;border-color:#fff}
body.hc .ck-ctx .it .v,body.hc .ck-ctx .it .l{color:#fff}
"""
sub("</style>\n</head>", CSS + "</style>\n</head>")

# ---------- 2. Barre de navigation (HTML) ----------
sub("""    <span id="tbNav"></span>
  </div>
</header>""", """    <span id="tbNav"></span>
  </div>
  <nav id="profNav" aria-label="Navigation enseignant" hidden></nav>
</header>""")

# ---------- 3. Univers : groupes d'onglets ----------
sub("""function sectOf(view, sub) {
    if (view === "prep")""", """/* 8.1 · Univers pédagogiques (enseignant). Un onglet peut ouvrir un autre écran (3e élément = vue).
   Chaque fonction garde son écran de référence unique ; les univers ne sont que des portes d'accès. */
SECT.u1 = { ico: "👥", t: "Mes élèves", grp: true, tabs: [["eleves", "👥 Classes & élèves", "prep"], ["carnet", "📓 Carnet de l'élève", "carnetcfg"]] };
SECT.u2 = { ico: "🗓️", t: "Je prépare", grp: true, tabs: [["prog", "🗓️ Séquence", "prep"], ["courses", "⏱ Courses & séries", "prep"], ["piste", "🏟 Piste & plots", "prep"], ["sons", "🔔 Signaux sonores", "prep"]] };
SECT.u3 = { ico: "🎯", t: "Les contrats", grp: true, tabs: [["contrats", "🎯 Contrats des élèves", "projet"], ["eleve", "🧒 Projet de l'élève", "projet"]], course: true };
SECT.u5r = { ico: "📊", t: "J'évalue · Résultats", grp: true, tabs: [["synthese", "📊 Synthèse de la course", "bilans"], ["seance", "🏆 Toutes les courses", "bilans"], ["historique", "🗂 Historique", "bilans"]] };
SECT.u5c = { ico: "🧭", t: "J'évalue · Compétences", grp: true, tabs: [["cycle", "⚙️ Paramétrage du cycle", "prep"]].concat(SECT.piliers.tabs.map(t => [t[0], t[1], "piliers"])).concat([["points", "🏅 Barème & pénalités", "prep"]]) };
SECT.u6 = { ico: "📲", t: "Je partage", grp: true, tabs: [["qr", "📲 QR de la séance", "echange"], ["recup", "📥 Récupérer les saisies", "echange"], ["export", "📄 Fiches PDF & tableaux", "bilans"], ["cartes", "🃏 Cartes de compétences", "cartesProf"]] };
SECT.ur = { ico: "🧮", t: "Ressources", grp: true, tabs: [["calcul", "🧮 Calculateur d'allure", "projet"], ["table", "📈 Table % VMA", "projet"]] };
/* Univers d'un écran (enseignant) : clé de page d'univers (vue « uni ») */
const UNI = { eleves: { ico: "👥", t: "Mes élèves", sect: "u1" }, prepare: { ico: "🗓️", t: "Je prépare", sect: "u2" }, contrats: { ico: "🎯", t: "Les contrats", sect: "u3" },
    anime: { ico: "🏃", t: "J'anime" }, evalue: { ico: "📊", t: "J'évalue" }, partage: { ico: "📲", t: "Je partage", sect: "u6" }, ressources: { ico: "🧮", t: "Ressources", sect: "ur" } };
function uniOf(view, sub) {
    if (view === "uni")
        return sub;
    if (view === "prep")
        return sub === "eleves" ? "eleves" : (sub === "cycle" || sub === "points") ? "evalue" : "prepare";
    if (view === "carnetcfg")
        return "eleves";
    if (view === "projet")
        return (sub === "calcul" || sub === "table") ? "ressources" : "contrats";
    if (view === "course" || view === "vma" || view === "exos")
        return "anime";
    if (view === "piliers" || view === "evaluation")
        return "evalue";
    if (view === "bilans")
        return sub === "export" ? "partage" : "evalue";
    if (view === "echange" || view === "cartesProf")
        return "partage";
    return "";
}
function sectOf(view, sub) {
    if (isProf()) {
        if (view === "prep")
            return sub === "eleves" ? "u1" : (sub === "cycle" || sub === "points") ? "u5c" : "u2";
        if (view === "carnetcfg")
            return "u1";
        if (view === "projet")
            return (sub === "calcul" || sub === "table") ? "ur" : "u3";
        if (view === "piliers")
            return "u5c";
        if (view === "bilans")
            return sub === "export" ? "u6" : "u5r";
        if (view === "echange" || view === "cartesProf")
            return "u6";
        return view;
    }
    if (view === "prep")""")
sub("""        if (/^s[1234]$/.test(SK))
            T[0] = SECT[SK].t; }""", """        if (SECT[SK] && (SECT[SK].grp || /^s[1234]$/.test(SK)))
            T[0] = SECT[SK].t;
        if (isProf() && (ui.view === "vma" || ui.view === "exos"))
            T[0] = "J'anime · " + T[0]; }""")
sub("""    const tabs = /^s[1234]$/.test(SK) ? P_.tabs : tabsFor(ui.view);""", """    const tabs = (P_.grp || /^s[1234]$/.test(SK)) ? P_.tabs : tabsFor(ui.view);""")

# ---------- 4. Barre du haut : Paramètres + verrou ; barre de navigation ----------
sub("""                : ui.view === "home" ? `<button class="btn small" data-action="go" data-view="menu">☰ Menu</button>`
                    : ui.view === "menu" ? `<button class="btn small" data-action="go" data-view="home">⌂ Accueil</button><button class="btn small" data-action="lockProf" title="Verrouiller l'espace enseignant">🔒</button>`
                        : `<button class="btn small" data-action="go" data-view="menu">☰ Menu</button>`;""",
"""                : `<button class="btn small" data-action="go" data-view="params" title="Paramètres : affichage, code, sauvegardes, aide" aria-label="Paramètres">⚙</button><button class="btn small" data-action="lockProf" title="Verrouiller l'espace enseignant" aria-label="Verrouiller">🔒</button>`;
    renderProfNav();""")

sub("""function classPicker() {""", """/* 8.1 · Navigation permanente enseignant : 5 accès. Changer d'écran n'arrête jamais le chrono (temps calculé depuis startedAt). */
function navKey() {
    const v = ui.view, u = uniOf(v, ui.sub);
    if (v === "home")
        return "home";
    if (v === "course")
        return "chrono";
    if (u === "eleves")
        return "eleves";
    if (u === "prepare")
        return "lecons";
    if (v === "bilans" && ui.sub !== "export")
        return "bilans";
    return "";
}
function renderProfNav() {
    const n = $("#profNav");
    if (!n)
        return;
    const on = isProf() && ui.unlocked && !!S.role;
    n.hidden = !on;
    if (!on) {
        n.innerHTML = "";
        return;
    }
    let st = "idle";
    try { st = race().chrono.status; }
    catch (e) { }
    const k = navKey(), B = (key, view, sub, ico, lab, cl, extra) => `<button class="pn ${cl || ""}" data-action="go" data-view="${view}"${sub ? ` data-sub="${sub}"` : ""}${k === key ? ` aria-current="page"` : ""}>${extra || ""}<span class="ico" aria-hidden="true">${ico}</span><span>${lab}</span></button>`;
    n.innerHTML = B("home", "home", "", "⌂", "Accueil") + B("eleves", "prep", "eleves", "👥", "Élèves") + B("lecons", "prep", "prog", "🗓️", "Leçons")
        + B("chrono", "course", "", "⏱", "Chrono", "chrono", st === "running" ? `<span class="dot" title="Chrono en cours" aria-label="Chrono en cours"></span>` : "")
        + B("bilans", "bilans", "synthese", "📊", "Bilans");
}
function classPicker() {""")

# Retour : vers la page de l'univers (et non plus l'ancien menu)
sub("""`<button class="btn small" data-action="go" data-view="menu">← Menu enseignant</button>`; }""",
"""profBackBtn(); }
function profBackBtn() {
    const u = uniOf(ui.view, ui.sub), U = UNI[u];
    return U ? `<button class="btn small" data-action="go" data-view="uni" data-sub="${u}">← ${U.ico} ${U.t}</button>` : `<button class="btn small" data-action="go" data-view="home">← Ma leçon du jour</button>`;
}""")

# Après déverrouillage : cockpit
sub("""afterUnlock(() => go("menu"))""", """afterUnlock(() => go("home"))""", 3)
sub("""    return go("menu"); pinPad(""", """    return go("home"); pinPad(""")

# ---------- 5. Vues : cockpit, univers, paramètres ----------
sub("""    else if (v === "menu")
        renderMenu();""", """    else if (v === "menu")
        renderMenu();
    else if (v === "uni" && isProf())
        renderUni();
    else if (v === "params" && isProf())
        renderParams();""")

# Accueil enseignant déverrouillé = cockpit
sub("""    $("#main").innerHTML = `<div class="home coach-home">
    <header class="coach-hero"><img class="home-logo" src="${LOGO_SRC}" alt="N'EPS numérique – CA1 Demi-fond">""",
"""    return renderCockpit();
    $("#main").innerHTML = `<div class="home coach-home">
    <header class="coach-hero"><img class="home-logo" src="${LOGO_SRC}" alt="N'EPS numérique – CA1 Demi-fond">""")

# Titres de la barre du haut
sub("""menu: ["Espace enseignant", `${c.name} · ${courseSummary(c)}`],""",
    """menu: ["Plan complet (ancien menu)", `${c.name} · ${courseSummary(c)}`], uni: [(UNI[ui.sub] || {}).t || "Univers", ""], params: ["Paramètres", "Affichage · sécurité · données · application"],""")

COCKPIT = r'''
/* ===================== 8.1 · Cockpit « Ma leçon du jour » ===================== */
/* Tous les indicateurs sont calculés à partir des données réelles de la tablette ; rien n'est simulé. */
function sameDay(ts) { const d = new Date(ts), t = new Date(); return d.getFullYear() === t.getFullYear() && d.getMonth() === t.getMonth() && d.getDate() === t.getDate(); }
function ckData() {
    const k = cls(), c = course(), all = k.students, pres = all.filter(s => s.runs !== false);
    const r = race(), part = Array.isArray(r.part) ? pres.filter(s => r.part.includes(s.id)) : pres;
    const noVma = pres.filter(s => !(s.vma > 0));
    const plan = todayPlan(), cy = CY() || {};
    const pilNames = plan && plan.pil ? plan.pil.map(id => (cy.piliers || []).find(q => q.id === id)).filter(Boolean).map(q => q.name || q.t || "") : [];
    const cs = S.settings.courses, done = cs.filter(x => hasData(k, x.id));
    let withC = 0;
    if (!imposed())
        part.forEach(s => { const t = (r.targets || {})[s.id], pt = (r.plotTargets || {})[s.id], tt = (r.timeTargets || {})[s.id];
            if ((t && Object.keys(t).length) || (pt && Object.keys(pt).length) || (tt && Object.keys(tt).length)) withC++; });
    const archived = S.history.some(h => h.classId === k.id && sameDay(h.date));
    let pilToday = false;
    try { const pd = pilData(k)[todayKey()]; pilToday = !!pd && Object.values(pd).some(o => Object.keys(o || {}).length); }
    catch (e) { }
    const idx = cs.findIndex(x => x.id === c.id), next = idx >= 0 && idx < cs.length - 1 ? cs[idx + 1] : null;
    return { k, c, all, pres, part, noVma, plan, cy, pilNames, cs, done, withC, archived, pilToday, next, chrono: r.chrono };
}
function ckRow(st, title, hint, btn) {
    const ic = { ok: "✓", todo: "!", info: "i" }[st];
    return `<li class="ck-row"><span class="st ${st}" aria-hidden="true">${ic}</span><div class="tx"><b>${title}</b>${hint ? `<p class="ck-sub">${hint}</p>` : ""}</div>${btn || ""}</li>`;
}
function ckBtn(view, sub, label, cl) { return `<button class="btn small ${cl || ""}" data-action="go" data-view="${view}"${sub ? ` data-sub="${sub}"` : ""}>${label}</button>`; }
function renderCockpit() {
    const D = ckData(), tab = ["avant", "pendant", "apres"].includes(ui.ckTab) ? ui.ckTab : (D.chrono.status === "running" || D.chrono.status === "paused" ? "pendant" : "avant");
    const seqName = (D.cy && D.cy.name) || "Séquence sans nom";
    const lesson = D.plan ? esc(D.plan.title || "Séance du jour") : "Aucune séance programmée aujourd'hui";
    const obj = D.plan ? [D.pilNames.length ? "Piliers : " + D.pilNames.map(esc).join(", ") : "", D.plan.note ? esc(D.plan.note) : ""].filter(Boolean).join(" · ") : "";
    const ctx = `<div class="ck-ctx">
      <div class="it"><div class="l">Classe</div><div class="v">🏫 ${esc(D.k.name)}</div></div>
      <div class="it"><div class="l">Séquence</div><div class="v">${esc(seqName)}</div></div>
      <div class="it"><div class="l">Leçon</div><div class="v">${lesson}</div></div>
      <div class="it"><div class="l">Course active</div><div class="v">${esc(D.c.name)}</div></div>
      <div class="it"><div class="l">Effectif · présents</div><div class="v">${D.all.length} · ${D.pres.length}</div></div>
      <div class="it"><div class="l">Partants (course active)</div><div class="v">${D.part.length}</div></div>
      <div class="it wide"><div class="l">Objectif de la leçon</div><div class="v" style="font-size:15px">${obj || `<span class="hint">Non renseigné dans la séquence</span>`}</div></div>
    </div>`;
    let body = "";
    if (tab === "avant") {
        const rows = [];
        rows.push(ckRow(D.pres.length ? "ok" : "todo", `${D.pres.length} présent(s) sur ${D.all.length}`, "Présences de la classe (élèves qui courent)", ckBtn("prep", "eleves", "👥 Élèves")));
        rows.push(ckRow(D.noVma.length ? "todo" : "ok", D.noVma.length ? `${D.noVma.length} VMA manquante(s)` : "Toutes les VMA sont renseignées", D.noVma.length ? D.noVma.slice(0, 6).map(s => esc(s.prenom)).join(", ") + (D.noVma.length > 6 ? "…" : "") : "", ckBtn("prep", "eleves", "Compléter")));
        rows.push(ckRow(D.plan ? "ok" : "info", D.plan ? `Séance prévue : ${esc(D.plan.title || "")}` : "Pas de séance datée d'aujourd'hui dans la séquence", D.plan && D.plan.items && D.plan.items.length ? D.plan.items.length + " élément(s) programmé(s)" : "", ckBtn("prep", "prog", "🗓️ Séquence")));
        rows.push(ckRow("ok", `${D.cs.length} course(s) programmée(s)`, D.cs.map(x => esc(x.name) + " · " + esc(courseSummary(x))).join(" — "), ckBtn("prep", "courses", "⏱ Courses")));
        rows.push(ckRow("info", `Piste ${S.settings.trackLen} m · plots tous les ${S.settings.plotDist} m`, "Configuration matérielle", ckBtn("prep", "piste", "🏟 Piste")));
        rows.push(imposed() ? ckRow("info", "Contrats imposés par l'enseignant", "Chaque élève court au % de VMA de la série", ckBtn("projet", "contrats", "🎯 Contrats"))
            : ckRow(D.withC < D.part.length ? "todo" : "ok", `${D.withC} contrat(s) renseigné(s) sur ${D.part.length} partant(s) · ${esc(D.c.name)}`, D.withC < D.part.length ? `${D.part.length - D.withC} élève(s) sans contrat : la valeur de la série s'applique` : "", ckBtn("projet", "contrats", "🎯 Contrats")));
        rows.push(ckRow("info", "QR de la séance pour les tablettes élèves", "À générer après la préparation", ckBtn("echange", "qr", "📲 QR de séance", "orange")));
        body = `<ul class="ck-list">${rows.join("")}</ul>`;
    }
    else if (tab === "pendant") {
        const st = D.chrono.status, lab = { idle: "prêt à démarrer", running: "en cours", paused: "en pause", done: "terminée" }[st] || st;
        body = `<div class="ck-big"><button class="btn primary huge" data-action="go" data-view="course">⏱ Ouvrir le chrono · ${esc(D.c.name)}</button><span class="chip ${st === "running" ? "ok" : ""}">Course ${lab}</span></div>
        <ul class="ck-list" style="margin-top:10px">
        ${ckRow("info", `${D.part.length} partant(s) sur ${esc(D.c.name)}`, esc(courseSummary(D.c)), ckBtn("course", "", "👥 Partants"))}
        ${ckRow(imposed() ? "info" : (D.withC < D.part.length ? "todo" : "ok"), imposed() ? "Contrats imposés" : `${D.withC}/${D.part.length} contrat(s) renseigné(s)`, "", ckBtn("projet", "contrats", "🎯 Contrats"))}
        ${D.cs.map(x => ckRow(hasData(D.k, x.id) ? "ok" : "info", esc(x.name) + (x.id === D.c.id ? " · course active" : ""), hasData(D.k, x.id) ? "Saisies présentes" : "Pas encore de saisie", x.id === D.c.id ? "" : `<button class="btn small" data-action="selCourse" data-id="${x.id}" ${D.chrono.status === "running" ? "disabled" : ""}>Sélectionner</button>`)).join("")}
        ${D.next ? ckRow("info", `Course suivante : ${esc(D.next.name)}`, esc(courseSummary(D.next)), `<button class="btn small" data-action="selCourse" data-id="${D.next.id}" ${D.chrono.status === "running" ? "disabled" : ""}>Passer à cette course</button>`) : ""}
        </ul>`;
    }
    else {
        const rows = [];
        rows.push(ckRow(D.done.length ? "ok" : "todo", `${D.done.length}/${D.cs.length} course(s) avec des résultats`, D.done.map(x => esc(x.name)).join(", "), ckBtn("bilans", "seance", "🏆 Toutes les courses")));
        rows.push(ckRow("info", "Saisies des tablettes élèves", "Récupérez les QR des tablettes avant de faire les bilans", ckBtn("echange", "recup", "📥 Récupérer", "orange")));
        rows.push(ckRow(D.done.length ? "info" : "info", "Synthèse et contrats de la course active", "Contrats atteints selon la règle actuelle (ok / proche / loin)", ckBtn("bilans", "synthese", "📊 Synthèse")));
        rows.push(ckRow(D.pilToday ? "ok" : "todo", D.pilToday ? "Piliers positionnés aujourd'hui" : "Piliers pas encore positionnés aujourd'hui", "", ckBtn("piliers", "position", "🧭 Positionner")));
        rows.push(ckRow(D.archived ? "ok" : (D.done.length ? "todo" : "info"), D.archived ? "Séance enregistrée dans l'historique aujourd'hui" : "Séance pas encore enregistrée dans l'historique", "L'enregistrement se fait depuis la Synthèse", ckBtn("bilans", "synthese", "🗂 Enregistrer")));
        rows.push(ckRow("info", "Préparer la prochaine leçon", "Séquence, courses et contrats", ckBtn("prep", "prog", "🗓️ Séquence")));
        body = `<ul class="ck-list">${rows.join("")}</ul>`;
    }
    const T = [["avant", "Avant"], ["pendant", "Pendant"], ["apres", "Après"]];
    $("#main").innerHTML = `<div class="cockpit">
    <section class="card strong compact"><div class="row between"><h2 style="margin:0">⌂ Ma leçon du jour</h2>${classPicker()}</div>${ctx}</section>
    <div class="tabs" role="tablist">${T.map(([k2, l]) => `<button class="tab ${tab === k2 ? "on" : ""}" role="tab" aria-selected="${tab === k2}" data-action="ckTab" data-t="${k2}">${l}</button>`).join("")}</div>
    <section class="card">${body}</section>
    <h3>Univers pédagogiques</h3>
    <div class="uni-grid">${uniCards()}</div>
    ${appQRCard()}
    <div class="btn-row" style="justify-content:center"><button class="btn small" data-action="classNew">＋ Nouvelle classe</button><button class="btn small" data-action="go" data-view="params">⚙ Paramètres</button></div>
  </div>`;
}
/* Écrans de référence de chaque univers : [vue, onglet, libellé, description] */
const UNI_REF = {
    eleves: [["prep", "eleves", "👥 Classes & élèves", "Créer, importer, présences, VMA, équipes et groupes"], ["carnetcfg", "carnet", "📓 Carnet de l'élève", "Questions du carnet de séance des tablettes élèves"]],
    prepare: [["prep", "prog", "🗓️ Séquence", "Séances du cycle, piliers et jeux programmés"], ["prep", "courses", "⏱ Courses & séries", "Durées, distances, séries, récupérations, départs, modèles"], ["prep", "piste", "🏟 Piste & plots", "Longueur de piste, espacement des plots, matériel"], ["prep", "sons", "🔔 Signaux sonores", "Bips, voix et signaux de course"]],
    contrats: [["projet", "contrats", "🎯 Contrats des élèves", "Contrats par élève et forme du jour"], ["projet", "eleve", "🧒 Projet de l'élève", "Projet, estimation et stratégie"]],
    anime: [["course", "", "⏱ Leçon du jour", "Chrono, plots, tours, départs, mode Animer"], ["vma", "cooper", "⚡ Tests VMA", "Demi-Cooper, VAMEVAL, Luc Léger, Gacon 45/15"], ["exos", "frac", "🧟 Zombie Frac'", "Jeu d'endurance"], ["exos", "loups", "🐺 Gare aux loups", "Jeu d'endurance"], ["exos", "aventuriers", "🚂 Run Express", "Jeu d'endurance"], ["exos", "kart", "🏎️ Kart'Endurance", "Jeu d'endurance"], ["piliers", "auto", "👀 Observation & co-évaluation", "Qui observe qui, auto-évaluation"]],
    evalue: [["bilans", "synthese", "📊 Synthèse de la course", "Résultats, contrats, enregistrement"], ["bilans", "seance", "🏆 Toutes les courses", "Bilan multi-courses de la séance"], ["bilans", "historique", "🗂 Historique", "Séances enregistrées et progression"], ["piliers", "position", "🧭 Piliers & maîtrise", "Positionner, comparer, suivre le cycle"], ["piliers", "saisie", "🏅 Évaluation de fin de cycle", "Saisie, grille, fiches"], ["prep", "cycle", "⚙️ Paramétrage du cycle", "Piliers, niveaux, moments d'évaluation"], ["prep", "points", "🏅 Barème & pénalités", "Points, contrats, pénalités"]],
    partage: [["echange", "qr", "📲 QR de la séance", "Classe ou équipe, vers les tablettes élèves"], ["echange", "recup", "📥 Récupérer les saisies", "Scanner les QR des tablettes élèves"], ["bilans", "export", "📄 Fiches PDF & tableaux", "Fiches A4, CSV pour Pronote ou tableur"], ["cartesProf", "cartes", "🃏 Cartes de compétences", "Valider les cartes par QR"]],
    ressources: [["projet", "calcul", "🧮 Calculateur d'allure", "Allure, vitesse, temps et distance"], ["projet", "table", "📈 Table % VMA", "Repères par VMA et pourcentage"]]
};
function uniCards() {
    return Object.keys(UNI_REF).map(u => { const U = UNI[u];
        return `<div class="uni-card"><h3><button class="btn small ghost" data-action="go" data-view="uni" data-sub="${u}" style="font-size:17px;font-weight:900">${U.ico} ${U.t} ›</button></h3>
        <div class="links">${UNI_REF[u].map(([v, sb, l]) => ckBtn(v, sb, l)).join("")}</div></div>`; }).join("");
}
function renderUni() {
    const u = UNI[ui.sub] ? ui.sub : "eleves", U = UNI[u];
    const EXTRA = { contrats: `<p class="hint">Le tableau de pilotage Attendu · Projet · Contrat validé · Réalisé et les attendus individualisés arriveront avec le chantier PED-01 (sous réserve de votre accord). Aujourd'hui, le contrat est soit imposé par l'enseignant, soit choisi par l'élève.</p>`,
        eleves: `<p class="hint">La fiche individuelle transversale (profil, contrats, courses, régularité, ressentis, progression, compétences, évaluation) est prévue au chantier PED-05.</p>`,
        ressources: `<p class="hint">Ces outils sont aussi visibles sur les tablettes élèves (Boîte à outils).</p>` };
    $("#main").innerHTML = `<div class="btn-row"><button class="btn small" data-action="go" data-view="home">← Ma leçon du jour</button></div>
    <section class="card strong compact"><h2>${U.ico} ${U.t}</h2>${classPicker()}${EXTRA[u] || ""}</section>
    <div class="uni-ref">${UNI_REF[u].map(([v, sb, l, d]) => `<button class="pm-btn" data-action="go" data-view="${v}"${sb ? ` data-sub="${sb}"` : ""}>${l}<small>${d}</small></button>`).join("")}</div>`;
}
/* ===================== 8.1 · Paramètres (menu secondaire) ===================== */
function renderParams() {
    $("#main").innerHTML = `<div class="btn-row"><button class="btn small" data-action="go" data-view="home">← Ma leçon du jour</button></div>
  <div class="cols">
  <section class="card strong par-sec">
    <h2>🖥 Affichage et accessibilité</h2>
    <div class="btn-row"><button class="btn" data-action="hcToggle" aria-pressed="${!!S.hc}">Contraste élevé : ${S.hc ? "activé" : "désactivé"}</button><button class="btn" data-action="layOpen">🧩 Mise en page des réglages</button></div>
    <p class="hint">Le mode Terrain correspond au mode « Animer » de la Leçon du jour (plein écran, gros boutons).</p>
  </section>
  <section class="card par-sec">
    <h2>🔑 Sécurité</h2>
    <p class="hint">Le code protège l'espace enseignant (0000 par défaut). Cette tablette est actuellement une <b>tablette enseignant</b>.</p>
    <div class="row" style="align-items:flex-end"><label class="f" for="newPin">Nouveau code (4 chiffres)<input type="password" inputmode="numeric" maxlength="4" id="newPin" style="max-width:160px" autocomplete="off"></label><button class="btn lane" data-action="setPin">Changer le code</button></div>
    <div class="btn-row"><button class="btn" data-action="toEleve">🧒 Passer en tablette élève</button><button class="btn" data-action="lockProf">🔒 Verrouiller l'espace enseignant</button></div>
  </section>
  <section class="card par-sec">
    <h2>💾 Données et sauvegardes</h2>
    <p class="hint">Une sauvegarde contient toutes les classes, élèves, courses, réglages et l'historique. Elle sert à changer de tablette ou à garder une copie en fin de cycle. Les fiches PDF et tableaux pédagogiques sont dans « Je partage ».</p>
    <p id="lastBackupInfo">${backupInfo()}</p>
    <div class="btn-row"><button class="btn lane" data-action="exportJson">💾 Exporter une sauvegarde</button><label class="btn" for="jsonFile">📂 Restaurer une sauvegarde…</label><input type="file" id="jsonFile" accept=".json,application/json" hidden></div>
    <h3>🤝 Partager avec un collègue (co-animation)</h3>
    <p class="hint">Chacun envoie sa classe à l'autre, qui fusionne le fichier reçu. Les saisies déjà présentes sont gardées, seules les données manquantes sont ajoutées. Faites l'échange dans les deux sens.</p>
    <div class="btn-row"><button class="btn lane" data-action="shareOut">📤 Envoyer « ${esc(cls().name)} » à un collègue</button><label class="btn" for="shareFile">📂 Fusionner le fichier d'un collègue…</label><input type="file" id="shareFile" accept=".json,application/json" hidden></div>
  </section>
  <section class="card par-sec">
    <h2>📲 Application</h2>
    <p>${esc((($("#app-version") || {}).textContent || "").replace(" · ⓘ", ""))} · fonctionne hors connexion une fois installée.</p>
    <div class="btn-row"><button class="btn" data-action="updCheck">🔄 Rechercher une mise à jour</button><button class="btn" data-action="instOpen">📲 Installer l'application</button></div>
    ${appQRCard()}
  </section>
  <section class="card par-sec">
    <h2>ⓘ Aide, À propos et crédits</h2>
    <p class="hint">Auteurs : Emilie BIDAULT et Quentin DELISLE · Demi-fond : Romain CHAUVIRE. Guides, installation, historique des versions.</p>
    <div class="btn-row"><button class="btn" data-action="about">ⓘ Aide et À propos</button><button class="btn" data-action="go" data-view="menu">🗺 Plan complet (ancien menu)</button></div>
  </section>
  </div>`;
}
'''
sub("""/* ---------- PDF : générateur intégré (Helvetica, A4), sans bibliothèque externe ---------- */""",
    COCKPIT + """/* ---------- PDF : générateur intégré (Helvetica, A4), sans bibliothèque externe ---------- */""")

# Fiches PDF & tableaux : la partie technique part dans Paramètres (écran de référence unique)
a = s.index("""  <section class="card">
    <h2>🔑 Code enseignant & rôle de la tablette</h2>""")
b = s.index("""  </div>`;
}
function renderHistorique() {""")
s = s[:a] + """  <section class="card">
    <h2>⚙ Code, sauvegardes, partage avec un collègue</h2>
    <p class="hint">Ces fonctions techniques sont désormais regroupées dans les Paramètres.</p>
    <div class="btn-row"><button class="btn" data-action="go" data-view="params">⚙ Ouvrir les Paramètres</button></div>
  </section>
""" + s[b:]
sub("""<button class="btn small" data-action="go" data-view="bilans" data-sub="export">💾 Sauvegarde & restauration</button>""",
    """<button class="btn small" data-action="go" data-view="params">💾 Sauvegarde & restauration</button>""")

# Pas de dock de course sur les pages de navigation (comme l'accueil)
sub("""const dockOn = !!S.role && v !== "home" """, """const dockOn = !!S.role && v !== "home" && v !== "uni" && v !== "params" """)
# Textes qui citaient les anciens emplacements
sub("""(Contexte d'enseignement → Courses & séries)""", """(Je prépare → Courses & séries)""")
sub("""Pensez à exporter une sauvegarde (Résultats et bilans).""", """Pensez à exporter une sauvegarde (⚙ Paramètres).""")
sub("""Pensez à changer le code dans Résultats et bilans → Fiches PDF, export & code.""", """Pensez à changer le code dans ⚙ Paramètres → Sécurité.""")
# ---------- 6. Actions nouvelles ----------
sub("""        case "layOpen":
            layModal();
            break;""", """        case "layOpen":
            layModal();
            break;
        case "ckTab":
            ui.ckTab = el.dataset.t;
            render();
            break;
""")

open(p, "w", encoding="utf-8").write(s)
print("ok")

# ---------- 7. Version 8.1.0-alpha (index.html) ----------
s = open(p, encoding="utf-8").read()
sub('function verNum(v) { return String(v).split(".").map(Number).reduce((a, n, i) => a + (n || 0) * Math.pow(1000, 3 - i), 0); }',
    'function verNum(v) { const pr = String(v).split("-"); /* 8.1 : « 8.1.0-alpha » < « 8.1.0 » */ return pr[0].split(".").map(Number).reduce((a, n, i) => a + (n || 0) * Math.pow(1000, 3 - i), 0) - (pr.length > 1 ? 0.5 : 0); }')
sub('Version 8.0.2 · ⓘ', 'Version 8.1.0-alpha · ⓘ')
sub('version: "8.0.2", date: "8 décembre 2026"', 'version: "8.1.0-alpha", date: "9 décembre 2026"')
open(p, "w", encoding="utf-8").write(s)
print("version ok")
