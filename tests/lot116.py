# 8.7.3 · Réorganisation demandée le 9 décembre (16 h 25)
import sys,re
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)

# ---------- A. Architecture ----------
a0=s.index('SECT.u1 = { ico: "👥", t: "Mes élèves"'); a1=s.index('SECT.u6 = {')
s=s[:a0]+'''SECT.u1 = { ico: "👥", t: "Mes élèves", grp: true, tabs: [["eleves", "👥 Classes & élèves", "prep"], ["groupes", "🤝 Groupes & équipes", "prep"], ["obs", "👀 Observation", "prep"], ["carnet", "📓 Carnet de l'élève", "carnetcfg"]] };
SECT.u2 = { ico: "🗓️", t: "Je prépare", grp: true, tabs: [["prog", "🗓️ Séquence", "prep"], ["courses", "⏱ Courses & séries", "prep"], ["piste", "🏟 Piste & plots", "prep"], ["contrats", "🎯 Contrats", "projet"]] };
SECT.ua = { ico: "🏃", t: "J'anime", grp: true, tabs: [["course", "⏱ Leçon du jour", "course"], ["cooper", "⚡ Tests VMA", "vma"], ["jeux", "🎲 Jeux", "exos"], ["warm", "🔥 Échauffement", "prep"]] };
SECT.u5 = { ico: "🎓", t: "J'évalue", grp: true, tabs: [["position", "🧭 Positionner", "piliers"], ["cycle", "🧱 Piliers & maîtrise", "prep"], ["saisie", "🏅 Évaluation de fin de cycle", "piliers"], ["cartes", "🃏 Cartes de compétences", "cartesProf"]] };
SECT.ub = { ico: "📊", t: "Je fais le bilan", grp: true, tabs: [["synthese", "📊 Synthèse de la course", "bilans"], ["passages", "⏱ Passages & régularité", "bilans"], ["seance", "🏆 Toutes les courses", "bilans"], ["historique", "🗂 Historique", "bilans"]] };
SECT.up = { ico: "⚙️", t: "Paramètres", grp: true, tabs: [["sons", "🔔 Signaux sonores", "prep"], ["points", "🏅 Barème & pénalités", "prep"], ["vmatab", "📈 Table % VMA", "prep"], ["eleves", "🧒 Affichage élèves", "params"], ["secu", "🔑 Sécurité", "params"], ["donnees", "💾 Données & sauvegardes", "params"], ["app", "📲 Application", "params"]] };
/* Positionner (J'évalue) : sous-onglets propres à l'écran des piliers */
SECT.u5p = { ico: "🧭", t: "J'évalue · Positionner", tabs: [["position", "🧭 Positionner", "piliers"], ["auto", "📝 Auto-évaluation & observation", "piliers"], ["compare", "⚖️ Élèves / enseignant", "piliers"], ["suivi", "📈 Suivi du cycle", "piliers"], ["cycle", "🧱 Piliers & maîtrise", "prep"]] };
'''+s[a1:]
sub('''SECT.u6 = { ico: "📲", t: "Je partage", grp: true, tabs: [["qr", "📲 QR de la séance", "echange"], ["recup", "📥 Récupérer les saisies", "echange"], ["export", "📄 Fiches PDF & tableaux", "bilans"], ["cartes", "🃏 Cartes de compétences", "cartesProf"]] };''',
'''SECT.u6 = { ico: "📲", t: "Je partage", grp: true, tabs: [["qr", "📲 QR de la séance", "echange"], ["recup", "📥 Récupérer les saisies", "echange"], ["export", "📄 Fiches PDF & tableaux", "bilans"]] };''')
sub('''    anime: { ico: "🏃", t: "J'anime" }, evalue: { ico: "📊", t: "J'évalue" },''','''    anime: { ico: "🏃", t: "J'anime" }, evalue: { ico: "🎓", t: "J'évalue", sect: "u5" }, bilan: { ico: "📊", t: "Je fais le bilan", sect: "ub" },''')
# uniOf
sub('''        return sub === "eleves" || sub === "groupes" ? "eleves" : ["cycle", "points", "sons", "vmatab"].includes(sub) ? "params" : sub === "warm" ? "anime" : "prepare";''',
'''        return sub === "eleves" || sub === "groupes" || sub === "obs" ? "eleves" : sub === "cycle" ? "evalue" : ["points", "sons", "vmatab"].includes(sub) ? "params" : sub === "warm" ? "anime" : "prepare";''')
sub('''    if (view === "piliers")
        return sub === "saisie" || sub === "grille" || sub === "fiches" ? "params" : "evalue";''','''    if (view === "piliers")
        return "evalue";''')
sub('''    if (view === "bilans")
        return sub === "export" ? "partage" : sub === "historique" ? "params" : "evalue";
    if (view === "echange" || view === "cartesProf")
        return "partage";''','''    if (view === "bilans")
        return sub === "export" ? "partage" : "bilan";
    if (view === "cartesProf")
        return "evalue";
    if (view === "echange")
        return "partage";''')
# sectOf
sub('''            return sub === "eleves" || sub === "groupes" ? "u1" : ["cycle", "points", "sons", "vmatab"].includes(sub) ? "up" : sub === "warm" ? "ua" : "u2";''',
'''            return sub === "eleves" || sub === "groupes" || sub === "obs" ? "u1" : sub === "cycle" ? "u5" : ["points", "sons", "vmatab"].includes(sub) ? "up" : sub === "warm" ? "ua" : "u2";''')
sub('''            return sub === "saisie" || sub === "grille" || sub === "fiches" ? "up" : "u5p";
        if (view === "bilans")
            return sub === "export" ? "u6" : sub === "historique" ? "up" : "u5";
        if (view === "echange" || view === "cartesProf")
            return "u6";''','''            return sub === "saisie" || sub === "grille" || sub === "fiches" ? "u5" : "u5p";
        if (view === "bilans")
            return sub === "export" ? "u6" : "ub";
        if (view === "cartesProf")
            return "u5";
        if (view === "echange")
            return "u6";''')
sub('''(k === "contrats" && ui.view === "projet" && !ui.sub)); return''','''(k === "contrats" && ui.view === "projet" && !ui.sub) || (k === "cartes" && ui.view === "cartesProf")); return''')
# UNI_REF réécrit
b0=s.index('const UNI_REF = {'); b1=s.index('function uniCards() {')
s=s[:b0]+'''const UNI_REF = {
    eleves: [["prep", "eleves", "👥 Classes & élèves", "Créer, importer, présences (absents, inaptes), VMA, santé"], ["prep", "groupes", "🤝 Groupes & équipes", "Équipes équilibrées, groupes de niveau, selon un besoin, au hasard ou libres"], ["prep", "obs", "👀 Observation", "Auto-évaluation, observation d'un camarade, qui observe qui, rôles des élèves inaptes"], ["carnetcfg", "carnet", "📓 Carnet de l'élève", "Projet de course demandé aux élèves, carnet de séance, ressentis, carnet de l'inapte"]],
    prepare: [["prep", "prog", "🗓️ Séquence", "Nombre de séances, contenus, piliers, validation, ouverture sur les tablettes"], ["prep", "courses", "⏱ Courses & séries", "Durées, distances, balise, séries, récupérations, départs, modèles"], ["prep", "piste", "🏟 Piste & plots", "Longueur de piste, espacement des plots, matériel"], ["projet", "contrats", "🎯 Contrats", "Attendus de l'enseignant, projet choisi par l'élève, validation, suivi individualisé"]],
    anime: [["course", "", "⏱ Leçon du jour", "Chrono, plots, tours, départs, mode Animer"], ["vma", "cooper", "⚡ Tests VMA", "Demi-Cooper, VAMEVAL, Luc Léger, Gacon 45/15"], ["exos", "jeux", "🎲 Jeux", "Zombie Frac', Gare aux loups, Run Express, Kart'Endurance"], ["prep", "warm", "🔥 Échauffement", "Suggestions, vos échauffements, imposé ou au choix de l'élève"]],
    evalue: [["piliers", "position", "🧭 Positionner", "Positionner les élèves, auto-évaluation et observation, comparer, suivre le cycle"], ["prep", "cycle", "🧱 Piliers & maîtrise", "Nom du cycle, degrés de maîtrise, piliers, critères, contenus, descripteurs"], ["piliers", "saisie", "🏅 Évaluation de fin de cycle", "Saisie, grille, fiches"], ["cartesProf", "cartes", "🃏 Cartes de compétences", "Choisir, ajouter et valider les cartes ; l'élève les reçoit par QR"]],
    bilan: [["bilans", "synthese", "📊 Synthèse de la course", "Résultats, contrats, enregistrement"], ["bilans", "passages", "⏱ Passages & régularité", "Temps de passage, régularité, stratégies, graphiques d'allure"], ["bilans", "seance", "🏆 Toutes les courses", "Bilan multi-courses de la séance"], ["bilans", "historique", "🗂 Historique", "Séances enregistrées et progression"]],
    partage: [["echange", "qr", "📲 QR de la séance", "Classe ou équipe, vers les tablettes élèves"], ["echange", "recup", "📥 Récupérer les saisies", "Scanner les QR des tablettes élèves"], ["bilans", "export", "📄 Fiches PDF & tableaux", "Fiches A4, CSV pour Pronote ou tableur"]],
    ressources: [["tCalc", "base", "🧮 Vitesse, allure, distance, durée", "Deux valeurs connues → les autres"], ["tCalc", "vma", "🎯 % VMA et vitesse cible", "À quel pourcentage de la VMA on court"], ["tCalc", "pass", "⏱ Temps de passage", "Aux 50, 100, 200, 400 m et au kilomètre"], ["tCalc", "piste", "🏟 Repères sur la piste", "Plots, tours, distance selon la piste"], ["boite", "", "🧰 Boîte à outils complète", "Les mêmes outils que les élèves"]],
    params: [["prep", "sons", "🔔 Signaux sonores", "Bips, voix et signaux de course"], ["prep", "points", "🏅 Barème & pénalités", "Points, contrats, réussite d'une série, pénalités"], ["prep", "vmatab", "📈 Table % VMA", "Table de référence des pourcentages de VMA selon la durée"], ["params", "eleves", "🧒 Affichage & accessibilité", "Réglages des élèves (texte, contraste, écoute, langue), boîte à outils des élèves, cette tablette"], ["params", "secu", "🔑 Sécurité", "Code enseignant, tablette élève, verrouillage"], ["params", "donnees", "💾 Données & sauvegardes", "Sauvegarde, restauration, partage avec un collègue, classe démo"], ["params", "app", "📲 Application", "Mise à jour, installation, vérifier l'appareil, aide et crédits"]]
};
'''+s[b1:]
# univers dans l'ordre : élèves, prépare, anime, évalue, bilan, partage, ressources, params (ordre des clés ci-dessus)

# ---------- B. Contrats : intitulés, suivi individualisé ----------
sub('''<h2>📝 Projet de course · choisi par l'élève · ${esc(c.name)}</h2>''','''<h2>📝 Projet choisi par l'élève · ${esc(c.name)}</h2>''')
sub('''<h2>📝 Projet de course · ${esc(c.name)}</h2>${det}</div>''','''<h2>📝 Projet de l'élève · ${esc(c.name)}</h2>${det}</div>''')
sub('''<a class="btn small ghost" href="#ctObj">📝 Projet de course</a>''','''<a class="btn small ghost" href="#ctObj">📝 Projet choisi par l'élève</a>''')
sub('''<h2>📋 Suivi individualisé · tableau de pilotage</h2>''','''<h2>📋 Suivi individualisé</h2>''')
sub('''ckBtn("projet", "pilotage", "🎯 Attendus")''','''ckBtn("projet", "contrats", "🎯 Attendus")''')
sub('''ckBtn("projet", "pilotage", "📋 Pilotage")''','''ckBtn("projet", "pilotage", "📋 Suivi individualisé")''',2)
sub('''/* Tableau de pilotage des contrats (enseignant) */''','''/* Suivi individualisé des contrats (enseignant) */''')

# ---------- C. Carnet : projets reçus / carnets reçus ----------
sub('''<section class="panel"><div class="row between"><h2>Projets reçus</h2>''','''<section class="panel"><div class="row between"><h2>📥 Projets de course reçus <span class="hint">avant la course : estimation, stratégie</span></h2>''')
sub('''<section class="panel"><h2>📥 Carnets reçus aujourd'hui</h2>''','''<section class="panel"><h2>📥 Carnets de séance reçus aujourd'hui <span class="hint">pendant et après la course : balise, FC, ressentis, bilan</span></h2>''')
sub('''<p class="ck-sub">Éléments demandés aux élèves sur leur tablette : d'abord le projet de course, puis le carnet de séance.</p>''','''<p class="ck-sub">Deux documents demandés aux élèves sur leur tablette : <b>1. le projet de course</b>, rempli <b>avant</b> de courir (ce que l'élève prévoit : estimation de sa performance, stratégie) ; <b>2. le carnet de séance</b>, rempli <b>pendant et après</b> (ce qui s'est passé : balise, fréquence cardiaque, ressentis, analyse, ce qu'il a appris). Chacun a ses réponses reçues, en bas de sa partie.</p>''')

# ---------- D. Séquence : nombre de séances ici ; séances passées en bas ----------
sub('''${plan.length} séance(s) (nombre réglé dans « Paramétrage du cycle »). Pour chaque séance : date, titre, contenus et piliers travaillés.</p>''','''Pour chaque séance : date, titre, contenus et piliers travaillés.</p>
    <div class="row" style="gap:8px;align-items:flex-end"><label class="f" for="cyNb2">Nombre de séances de la séquence<input type="number" id="cyNb2" data-cy="nb" value="${CY().nbSeances || plan.length}" min="1" max="30" style="max-width:120px"></label><span class="hint">${plan.length} séance(s). Les séances passées sont rangées en bas de la page.</span></div>''')
sub('''  ${plan.map((p, i) => `<section class="panel prog-card ${p.date === today ? "today" : ""}">''','''  ${(() => { const card = (p, i) => `<section class="panel prog-card ${p.date === today ? "today" : ""}">''')
sub('''    ${matosHtml(p, i)}
  </section>`).join("")}`;
}''','''    ${matosHtml(p, i)}
  </section>`, past = plan.map((p, i) => [p, i]).filter(([p]) => p.date && p.date < today), next = plan.map((p, i) => [p, i]).filter(([p]) => !(p.date && p.date < today));
    return next.map(([p, i]) => card(p, i)).join("") + (past.length ? `<details class="panel pg-past" ${ui.pgPast ? "open" : ""}><summary data-action="pgPast"><b>🗂 Séances passées (${past.length})</b> <span class="hint">contenus, piliers, affiches et cahier de texte</span></summary>${past.map(([p, i]) => card(p, i)).join("")}</details>` : ""); })()}`;
}''')
sub('''        else if (d.cy === "nb")
            cy.nbSeances = Math.max(0, Math.round(parseNum(t.value) || 0));''','''        else if (d.cy === "nb") {
            cy.nbSeances = Math.max(1, Math.min(30, Math.round(parseNum(t.value) || 0) || 1));
            persist();
            render();
            return;
        }''')
# Piliers & maîtrise (ancien paramétrage du cycle) : sans le nombre de séances ni le moment
sub('''    <h2>🧭 Paramétrage du cycle</h2>
    <div class="row" style="align-items:flex-end">
      <label class="f" for="cyName">Nom du cycle<input id="cyName" data-cy="name" value="${esc(cy.name)}"></label>
      <label class="f" for="cyNb">Séances prévues<input type="number" id="cyNb" data-cy="nb" value="${cy.nbSeances || ""}" min="1" max="30" style="max-width:120px"></label>
    </div>
    <h3>Quand positionner les élèves ?</h3>
    <div class="seg wrap" role="group" aria-label="Moment du positionnement">
      <button data-action="cyWhen" data-v="course" aria-pressed="${cy.when === "course"}">🏃 À l'issue de chaque course</button>
      <button data-action="cyWhen" data-v="seance" aria-pressed="${cy.when === "seance"}">🏁 Uniquement en fin de séance</button></div>
    <p class="hint">${cy.when === "course" ? "Un positionnement par course : vous suivez l'évolution au fil de la séance. Le degré retenu pour la séance est celui de la dernière course positionnée." : "Un seul positionnement par séance, une fois toutes les courses terminées."}</p>''',
'''    <h2>🧱 Piliers & maîtrise</h2>
    <div class="row" style="align-items:flex-end">
      <label class="f" for="cyName">Nom du cycle<input id="cyName" data-cy="name" value="${esc(cy.name)}"></label>
    </div>
    <p class="hint">Le nombre de séances se règle dans Je prépare › Séquence ; le moment du positionnement et les piliers positionnés, dans J'évalue › Positionner.</p>''')

# ---------- E. Positionner : piliers de la leçon ou tous ; chaque course ou fin de séance ----------
sub('''function renderPosition() {
    const k = cls(), cy = CY(), on = pilOn(), dt = pilDate(), ctx = pilCtx(), list = sortStudents(runners(), "nom");''','''/* 8.7.3 · Piliers positionnés : ceux de la leçon (par défaut) ou tous ceux du cycle */
function posPiliers(dt) {
    const cy = CY(), all = pilOn();
    if (cy.posPil === "tous")
        return all;
    const pl = cyclePlan().find(q => q.date === dt), L = pl && pl.pil.length ? cy.piliers.filter(q => pl.pil.indexOf(q.id) >= 0) : [];
    return L.length ? L : all;
}
function posCfgHtml(dt) {
    const cy = CY(), pl = cyclePlan().find(q => q.date === dt);
    return `<div class="pos-cfg row" style="gap:10px;align-items:center;margin-bottom:6px">
      <div class="seg wrap" role="group" aria-label="Piliers positionnés"><button data-action="posPil" data-v="lecon" aria-pressed="${cy.posPil !== "tous"}">🗓️ Piliers de la leçon</button><button data-action="posPil" data-v="tous" aria-pressed="${cy.posPil === "tous"}">▦ Tous les piliers</button></div>
      <div class="seg wrap" role="group" aria-label="Moment du positionnement"><button data-action="cyWhen" data-v="seance" aria-pressed="${cy.when !== "course"}">🏁 Leçon globale (fin de séance)</button><button data-action="cyWhen" data-v="course" aria-pressed="${cy.when === "course"}">🏃 Chaque course</button></div>
      <span class="hint">${cy.posPil !== "tous" ? (pl && pl.pil.length ? "Piliers choisis pour cette séance dans la Séquence." : "Pas de piliers choisis pour cette date dans la Séquence : tous les piliers sont proposés.") : "Tous les piliers observés du cycle."}</span></div>`;
}
function renderPosition() {
    const k = cls(), cy = CY(), dt = pilDate(), on = posPiliers(dt), ctx = pilCtx(), list = sortStudents(runners(), "nom");''')
sub('''  <section class="panel tight">
    <div class="row between" style="align-items:flex-end">
      <div class="row" style="align-items:flex-end">
        <label class="f" for="pilDate">Séance du''','''  <section class="panel tight">${posCfgHtml(dt)}
    <div class="row between" style="align-items:flex-end">
      <div class="row" style="align-items:flex-end">
        <label class="f" for="pilDate">Séance du''')
sub('''        case "cyWhen":
            CY().when = el.dataset.v;''','''        case "posPil":
            CY().posPil = el.dataset.v === "tous" ? "tous" : "lecon";
            ui.pilSel = null;
            persist();
            render();
            break;
        case "cyWhen":
            CY().whenSet = true;
            CY().when = el.dataset.v;''')
sub('''    return { name: "Cycle demi-fond", nbSeances: 8, when: "course",''','''    return { name: "Cycle demi-fond", nbSeances: 8, when: "seance", posPil: "lecon",''')

# ---------- F. Observation (Mes élèves) ----------
sub('''const EV_MODES = [["none", "Aucune grille"], ["auto", "Auto-évaluation"], ["co", "Co-évaluation"], ["both", "Auto + co-évaluation"]];''','''const EV_MODES = [["none", "Aucune grille"], ["auto", "Auto-évaluation uniquement"], ["co", "Observation d'un camarade"], ["both", "Auto-évaluation + observation"]];''')
sub('''function renderObsPrep() {
    $("#main").innerHTML = sectHeader() + obsPlanHtml() + evGridCfgHtml() + inapRolesHtml();''','''function renderObsPrep() {
    const m = EVC().mode;
    $("#main").innerHTML = sectHeader() + evGridCfgHtml() + (m === "co" || m === "both" ? obsPlanHtml() : `<section class="panel"><h2>👀 Qui observe qui ?</h2><p class="hint">${m === "auto" ? "Auto-évaluation uniquement : pas d'observation d'un camarade. Choisissez « Observation d'un camarade » ou « Auto-évaluation + observation » pour préparer les binômes." : "Choisissez une grille ci-dessus pour proposer l'auto-évaluation ou l'observation d'un camarade."}</p></section>`) + inapRolesHtml();''')
sub('''<h2>👀 Qui observe qui ?</h2><span class="hint">co-évaluation</span></div>''','''<h2>👀 Qui observe qui ?</h2><span class="hint">observation d'un camarade</span></div>''')
sub('''Rôle et groupes des inaptes : Je prépare › 👀 Observation & co-observation.''','''Rôle et groupes des inaptes : Mes élèves › 👀 Observation.''')
sub('''📝 Régler la grille (Observation & co-observation)''','''📝 Régler la grille (Mes élèves › Observation)''')
s=s.replace("Je prépare › 👀 Observation & co-observation","Mes élèves › 👀 Observation")
s=s.replace('''"📝 Auto & co-évaluation"''','''"📝 Auto-évaluation & observation"''')
sub('''<span class="opt-l">Qui co-évalue qui</span>''','''<span class="opt-l">Qui observe qui</span>''')
sub('''<button data-action="evCfg" data-k="coWho" data-v="plan" aria-pressed="${c.coWho === "plan"}">🤝 Le binôme prévu (plan ci-dessus)</button>''','''<button data-action="evCfg" data-k="coWho" data-v="plan" aria-pressed="${c.coWho === "plan"}">🤝 Le binôme prévu (plan ci-dessous)</button>''')
sub('''<label class="f">💬 ${m === "auto" ? "Ma remarque pour la prochaine fois" : "Mon conseil pour " + esc(other.prenom)}''','''<label class="f">💬 ${m === "auto" ? "Ma remarque pour la prochaine fois" : "Mon conseil pour " + esc(other.prenom)}''')

# ---------- G. Cartes de compétences (J'évalue) ----------
sub('''function renderCartesProf() {
    const k = cls(), L = sortStudents(k.students, "nom"), sid = ui.cpSid && L.some(s => s.id === ui.cpSid) ? ui.cpSid : null, sel = ui.cpSel || (ui.cpSel = []);
    $("#main").innerHTML = sectHeader() + `<section class="panel"><h2>🃏 Cartes de compétences</h2>
    <p class="hint">Les élèves collectionnent ces cartes dans leur espace personnel. Chaque carte peut être déclarée par l'élève, vérifiée par quiz, et validée par vous : choisissez un élève et les cartes, puis montrez-lui le QR code. Rien n'est enregistré sur cette tablette.</p>''','''/* 8.7.3 · Cartes de l'enseignant : cartes proposées (choix parmi les cartes d'origine) et cartes ajoutées */
function CDS() { const o = S.settings.cards = S.settings.cards || {}; if (!Array.isArray(o.off))
    o.off = []; if (!Array.isArray(o.custom))
    o.custom = []; return o; }
function cardNorm(x) { return { id: x.id, t: x.t, img: x.img || "ex-progressive", learn: x.learn || x.l || "", decl: x.decl || x.learn || x.l || "", quiz: [], trace: () => "", custom: true }; }
function profCards() { const o = CDS(); return PCARDS.filter(c => o.off.indexOf(c.id) < 0).concat(o.custom.filter(x => x.t).map(cardNorm)); }
function cardsAll() { const X = (pKnow().xcards || []).map(cardNorm); return PCARDS.concat(X.filter(x => !PCARDS.some(c => c.id === x.id))); }
function cardsCfgHtml() {
    const o = CDS(), on = id => o.off.indexOf(id) < 0;
    return `<details class="panel" ${ui.cdCfg ? "open" : ""}><summary data-action="cdCfgT"><b>⚙ Choisir et ajouter des cartes</b> <span class="hint">${profCards().length} carte(s) proposée(s)</span></summary>
    <p class="hint">Les cartes cochées sont celles que vous validez. Une carte ajoutée par vous est envoyée à l'élève avec la validation : elle apparaît alors dans sa collection.</p>
    <div class="prog-chips">${PCARDS.map(c => `<button class="pg-chip ${on(c.id) ? "on" : ""}" data-action="cdTog" data-id="${c.id}">${on(c.id) ? "✓ " : ""}${esc(c.t)}</button>`).join("")}</div>
    <h3>Mes cartes</h3>${o.custom.map((x, i) => `<div class="ev-x"><input data-cdx="${i}" data-k="t" value="${esc(x.t)}" placeholder="Titre de la carte, ex. Coach bienveillant" aria-label="Titre de la carte ${i + 1}"><div class="ev-xd"><input data-cdx="${i}" data-k="learn" value="${esc(x.learn || "")}" placeholder="Ce que l'élève sait faire, ex. Je sais conseiller un camarade" aria-label="Apprentissage de la carte ${i + 1}" style="grid-column:1/-1"></div><button class="btn small ghost danger" data-action="cdXDel" data-i="${i}" aria-label="Retirer cette carte">✕</button></div>`).join("") || `<p class="hint">Aucune carte ajoutée.</p>`}
    <button class="btn small" data-action="cdXAdd">＋ Ajouter une carte</button></details>`;
}
function renderCartesProf() {
    const k = cls(), L = sortStudents(k.students, "nom"), sid = ui.cpSid && L.some(s => s.id === ui.cpSid) ? ui.cpSid : null, sel = ui.cpSel || (ui.cpSel = []);
    $("#main").innerHTML = sectHeader() + cardsCfgHtml() + `<section class="panel"><h2>🃏 Valider des cartes</h2>
    <p class="hint">Les élèves collectionnent ces cartes dans leur espace personnel. Chaque carte peut être déclarée par l'élève, vérifiée par quiz, et validée par vous : choisissez un élève et les cartes, puis montrez-lui le QR code. L'élève le scanne dans « Mes cartes de compétences » : la carte validée est partagée sur son appareil. Rien n'est enregistré sur cette tablette.</p>''')
sub('''<h3>Cartes à valider</h3><div class="cp-grid">${PCARDS.map(c =>''','''<h3>Cartes à valider</h3><div class="cp-grid">${profCards().map(c =>''')
sub('''const payload = await encodePacket({ k: "C", c: ui.cpSel.slice(), n:''','''const X_ = CDS().custom.filter(x => ui.cpSel.indexOf(x.id) >= 0).map(x => ({ id: x.id, t: x.t, l: x.learn || "" })); const payload = await encodePacket({ k: "C", c: ui.cpSel.slice(), x: X_.length ? X_ : undefined, n:''')
# élève : cartes reçues
sub('''        const P_ = pKnow(), ok = [];
        p.c.forEach(id => { const c = PCARDS.find(x => x.id === id); if (c) {''','''        const P_ = pKnow(), ok = [];
        if (Array.isArray(p.x)) {
            P_.xcards = P_.xcards || [];
            p.x.forEach(x => { if (x && x.id && x.t && !P_.xcards.some(y => y.id === x.id))
                P_.xcards.push({ id: String(x.id).slice(0, 40), t: String(x.t).slice(0, 80), learn: String(x.l || "").slice(0, 200) }); });
        }
        p.c.forEach(id => { const c = cardsAll().find(x => x.id === id); if (c) {''')
sub('''    const sel = PCARDS.find(c => c.id === ui.cardId);
    if (sel) {''','''    const sel = cardsAll().find(c => c.id === ui.cardId);
    if (sel) {''')
sub('''    const L = PCARDS.map(c => [c, cardState(c)]), got = L.filter(([c, st]) => st.decl || st.quiz || st.prof).length;''','''    const L = cardsAll().map(c => [c, cardState(c)]), got = L.filter(([c, st]) => st.decl || st.quiz || st.prof).length;''')
sub('''commencée${got > 1 ? "s" : ""} sur ${PCARDS.length}.''','''commencée${got > 1 ? "s" : ""} sur ${L.length}.''')
sub('''            const P_ = pKnow(), id = el.dataset.id, c = PCARDS.find(x => x.id === id), st = P_.cards[id] || (P_.cards[id] = {});''','''            const P_ = pKnow(), id = el.dataset.id, c = cardsAll().find(x => x.id === id), st = P_.cards[id] || (P_.cards[id] = {});''')
sub('''        case "cpQR": {''','''        case "cdCfgT":
            e.preventDefault();
            ui.cdCfg = !ui.cdCfg;
            render();
            break;
        case "cdTog": {
            const L_ = CDS().off, j_ = L_.indexOf(el.dataset.id);
            if (j_ >= 0)
                L_.splice(j_, 1);
            else
                L_.push(el.dataset.id);
            ui.cpSel = (ui.cpSel || []).filter(x => profCards().some(c => c.id === x));
            persist();
            render();
            break;
        }
        case "cdXAdd":
            CDS().custom.push({ id: "k" + uid(), t: "", learn: "" });
            ui.cdCfg = true;
            persist();
            render();
            break;
        case "cdXDel":
            CDS().custom.splice(+el.dataset.i, 1);
            persist();
            render();
            break;
        case "pgPast":
            e.preventDefault();
            ui.pgPast = !ui.pgPast;
            render();
            break;
        case "cpQR": {''')
sub('''    if (d.evx != null && d.evx !== "") {''','''    if (d.cdx != null && d.cdx !== "") {
        const x = CDS().custom[+d.cdx];
        if (x) {
            x[d.k === "learn" ? "learn" : "t"] = t.value.trim().slice(0, d.k === "learn" ? 200 : 80);
            persist();
        }
        return;
    }
    if (d.evx != null && d.evx !== "") {''')

# ---------- H. Boîte à outils des élèves, réglée par l'enseignant ----------
c0=s.index('function renderBoiteHub() {'); c1=s.index('/* =====================================================================\n   v7.8 · Mini-BD pédagogiques')
s=s[:c0]+'''const TB_CATS = [["Calculateurs", "vitesse, allure, % VMA, passages", [{ t: "Vitesse, allure, distance, durée", d: "Deux valeurs connues → les autres", a: "tCalc", k: "base" }, { t: "% VMA et vitesse cible", d: "À quel pourcentage de ma VMA je cours", a: "tCalc", k: "vma" }, { t: "Temps de passage", d: "Aux 50, 100, 200, 400 m et au kilomètre", a: "tCalc", k: "pass" }, { t: "Repères sur la piste", d: "Plots, tours, distance selon la piste", a: "tCalc", k: "piste" }], "c1"],
    ["Outils de temps", "chrono, minuteur, intervalles, signaux", [{ t: "Chronomètre simple", d: "Avec temps intermédiaires", v: "tSw" }, { t: "Minuteur et compte à rebours", d: "Avec décompte et signal de fin", a: "tTimeOpen", k: "min" }, { t: "Programmateur d'intervalles", d: "Effort et récupération répétés", a: "tTimeOpen", k: "int" }, { t: "Générateur de signaux", d: "Un signal sonore à intervalle régulier", a: "tTimeOpen", k: "sig" }, { t: "Constructeur de séances", d: "J'assemble mes blocs", v: "pBuilder" }, { t: "Chronomètre de séance", d: "Le lecteur de mes séances personnelles", a: "pRunOpen", v: "pRun" }], "c2"],
    ["Échelle de ressenti", "de très facile à très difficile", [{ t: "Mon échelle de ressenti", d: "Respiration, parole, effort : 5 niveaux", v: "tRpe" }], "c3"],
    ["Ressources", "pour apprendre et pratiquer en sécurité", [{ t: "Les échauffements", d: "Exercices et échauffements guidés", v: "pEchauf" }, { t: "La récupération", d: "Fiches et retour au calme", v: "pRecup" }, { t: "La sécurité", d: "Avant de partir, quand s'arrêter", v: "pSecu" }, { t: "Le lexique du coureur", d: "Les mots du demi-fond expliqués", v: "tLex" }, { t: "Les mini-BD", d: "11 histoires courtes pour comprendre", v: "tBdList" }, { t: "Les quiz", d: "Des situations, des réponses expliquées", v: "tQuizList" }, { t: "Mes connaissances", d: "Ce que j'ai lu et ce que je sais", v: "tKnow" }, { t: "Mes cartes de compétences", d: "Ma collection, sans classement", a: "cdOpen", v: "tCards" }], "c4"]];
const tbKey = o => o.k || o.v;
function tbOff() { return Array.isArray(S.settings.tbOff) ? S.settings.tbOff : []; }
function renderBoiteHub() {
    const off = isEleve() ? tbOff() : [];
    const cat = (t, sub, items, cl) => { items = items.filter(o => off.indexOf(tbKey(o)) < 0); return items.length ? `<section class="tb-cat ${cl}"><h3><span>${t}</span><small>${sub}</small></h3><div class="tb-items">${items.map(o => o.soon ? `<div class="tb-it soon" aria-disabled="true"><b>${esc(o.t)}</b><small>${esc(o.d)}</small><span class="bd-soon">Bientôt</span></div>` : `<button class="tb-it" data-action="${o.a || "go"}" data-view="${o.v}"${o.sub ? ` data-sub="${o.sub}"` : ""}${o.k ? ` data-k="${o.k}"` : ""}><b>${esc(o.t)}</b><small>${esc(o.d)}</small></button>`).join("")}</div></section>` : ""; };
    $("#main").innerHTML = `${boxBack()}
  <div class="bd-page bd-outils-page tb">
    <header class="bd-band">${illu("outils", "Le matériel de course posé sur la piste", "bd-band-illu")}<div class="bd-band-txt"><span class="bd-tag">Ma boîte à outils</span><h2 class="bd-title">Je deviens autonome</h2><p>Les mêmes outils pour l'EPS et pour mon entraînement personnel.</p></div></header>
    ${TB_CATS.map(c => cat(c[0], c[1], c[2], c[3])).join("")}
  </div>`;
}
function tbCfgHtml() {
    const off = tbOff();
    return `<section class="card par-sec"><h2>🧰 Boîte à outils des élèves</h2>
    <p class="hint">Outils proposés dans « Ma boîte à outils » des tablettes élèves (le choix part avec le QR de la séance). Touchez un outil pour le retirer ou le remettre.</p>
    ${TB_CATS.map(c => `<h3>${esc(c[0])}</h3><div class="prog-chips">${c[2].map(o => `<button class="pg-chip ${off.indexOf(tbKey(o)) < 0 ? "on" : ""}" data-action="tbTog" data-k="${tbKey(o)}">${off.indexOf(tbKey(o)) < 0 ? "✓ " : ""}${esc(o.t)}</button>`).join("")}</div>`).join("")}
    <div class="btn-row"><button class="btn small" data-action="go" data-view="boite">👁 Voir la boîte à outils</button></div></section>`;
}
'''+s[c1:]
sub('''        case "cdCfgT":''','''        case "tbTog": {
            const L_ = Array.isArray(S.settings.tbOff) ? S.settings.tbOff : (S.settings.tbOff = []), j_ = L_.indexOf(el.dataset.k);
            if (j_ >= 0)
                L_.splice(j_, 1);
            else
                L_.push(el.dataset.k);
            persist();
            const sy = scrollY;
            render();
            scrollTo(0, sy);
            break;
        }
        case "cdCfgT":''')
sub('''        eleves: elvCfgHtml() + elvLessonHtml() + `<section class="card strong par-sec">''','''        eleves: elvCfgHtml() + elvLessonHtml() + tbCfgHtml() + `<section class="card strong par-sec">''')
# QR de séance : boîte à outils
sub('''wu: wuPacket(), el: ELV() },''','''wu: wuPacket(), el: ELV(), tb: tbOff() },''')
sub('''    if (s_.el && typeof s_.el === "object")
        st.elv = s_.el;''','''    if (s_.el && typeof s_.el === "object") {
        st.elv = s_.el;
        if (s_.el.langMode === "fr" || s_.el.langMode === "en")
            S.lang = s_.el.langMode;
    }
    st.tbOff = Array.isArray(s_.tb) ? s_.tb.slice(0, 40) : [];''')

# ---------- I. Langue choisie par l'enseignant ----------
sub('''const ELV_DEF = { fs: true, easy: true, hc: true, voice: true, lang: true };''','''const ELV_DEF = { fs: true, easy: true, hc: true, voice: true, lang: true, langMode: "choix" };''')
sub('''${ck("lang", "🌍 Langue : français ou anglais")}</div></section>`;''','''</div>
    <span class="opt-l">🌍 Langue des écrans élèves</span><div class="seg wrap" role="group" aria-label="Langue des écrans élèves">${[["fr", "🇫🇷 Français"], ["en", "🇬🇧 Anglais"], ["choix", "🙋 Au choix de l'élève"]].map(([v, l]) => `<button data-action="elvLang" data-v="${v}" aria-pressed="${(E.langMode || "choix") === v}">${l}</button>`).join("")}</div>
    <p class="hint">${E.langMode === "fr" ? "Les tablettes élèves sont en français." : E.langMode === "en" ? "Les tablettes élèves sont en anglais (le mode enseignant reste en français)." : "Chaque élève choisit français ou anglais dans ⚙ Réglages."} Le choix part avec le QR de la séance.</p></section>`;''')
sub('''    ${E.lang ? `<span class="opt-l">🌍 Langue · Language</span>''','''    ${E.langMode === "fr" || E.langMode === "en" ? `<p class="hint">🌍 Langue choisie par ton enseignant.</p>` : ""}
    ${E.lang && E.langMode !== "fr" && E.langMode !== "en" ? `<span class="opt-l">🌍 Langue · Language</span>''')
sub('''        case "langSet":''','''        case "elvLang": {
            const E_ = ELV();
            E_.langMode = ["fr", "en"].indexOf(el.dataset.v) >= 0 ? el.dataset.v : "choix";
            E_.lang = E_.langMode === "choix";
            persist();
            render();
            break;
        }
        case "langSet":''')

# ---------- J. Table % VMA toujours ouverte ----------
sub('''    return `<details class="panel" id="pctTable" ${ui.ptOpen ? "open" : ""}><summary><b>📈 Table % VMA selon la durée</b> <span class="hint">réglage personnalisé, si besoin</span></summary>''','''    return `<section class="panel" id="pctTable"><h2>📈 Table % VMA selon la durée</h2>''')
sub('''    <div class="row"><button class="btn small" data-action="addPt">Ajouter une ligne</button><button class="btn small ghost" data-action="resetPt">Valeurs par défaut</button></div>
  </details>`;''','''    <div class="row"><button class="btn small" data-action="addPt">Ajouter une ligne</button><button class="btn small ghost" data-action="resetPt">Valeurs par défaut</button></div>
  </section>`;''')

# ---------- K. Écoute des consignes (téléphones) ----------
k0=s.index('function readAloud(txt) {'); k1=s.index('/* v7.2 : renderEpsEleve est défini plus bas')
s=s[:k0]+'''/* 8.7.3 · Lecture à voix haute fiable sur téléphone : phrases courtes mises en file (Chrome Android coupe les longs textes,
   iOS ignore une lecture lancée juste après une annulation), sans annuler si rien n'est en cours. */
function readAloud(txt) {
    if (!window.speechSynthesis || typeof SpeechSynthesisUtterance === "undefined")
        return toast("La lecture à voix haute n'est pas disponible sur cet appareil.");
    try {
        if (typeof pickVoice === "function")
            pickVoice();
        const ss = window.speechSynthesis, parts = String(txt || "").replace(/\\s+/g, " ").match(/[^.!?…:;]+[.!?…:;]*\\s*/g) || [], out = [];
        let cur = "";
        parts.forEach(p => { if (cur && (cur + p).length > 160) {
            out.push(cur);
            cur = p;
        }
        else
            cur += p; });
        if (cur.trim())
            out.push(cur);
        if (!out.length)
            return;
        if (ss.speaking || ss.pending)
            ss.cancel();
        out.forEach(c => { const u = new SpeechSynthesisUtterance(c.trim());
            u.lang = (typeof frVoice !== "undefined" && frVoice) ? frVoice.lang : "fr-FR";
            if (typeof frVoice !== "undefined" && frVoice)
                u.voice = frVoice;
            u.rate = 0.95;
            ss.speak(u); });
        if (ss.paused)
            ss.resume();
    }
    catch (e) { }
}
'''+s[k1:]
sub('''        case "listen":
            readAloud(screenText());''','''        case "listen":
            if (window.speechSynthesis && (speechSynthesis.speaking || speechSynthesis.pending)) {
                speechSynthesis.cancel();
                break;
            }
            readAloud(screenText());''')
sub('''function listenBtnHtml() { return isEleve() && pPrefs().voice && ELV().voice ?''','''function listenBtnHtml() { return isEleve() && pPrefs().voice !== false && ELV().voice ?''')
sub('''    ${E.voice ? sw(pPrefs().voice, "voiceEl", "🔊 Écouter les consignes", "Un bouton « Écouter » lit l'écran à voix haute") : ""}''','''    ${E.voice ? sw(pPrefs().voice !== false, "voiceEl", "🔊 Écouter les consignes", "Le bouton 🔊 en haut de l'écran lit la page à voix haute (touche-le de nouveau pour arrêter). Sur téléphone, coupe le mode silencieux et monte le volume.") : ""}''')
sub('''        case "voiceEl":
            pPrefs().voice = !pPrefs().voice;''','''        case "voiceEl":
            pPrefs().voice = pPrefs().voice === false;''')

sub('''(k === "position" && SK === "u5" && ui.view === "piliers")''','''(k === "position" && SK === "u5" && ui.view === "piliers" && ["position", "auto", "compare", "suivi"].indexOf(ui.sub) >= 0)''')
sub('Version 8.7.2-alpha · ⓘ','Version 8.7.3-alpha · ⓘ')
sub('version: "8.7.2-alpha", date: "9 décembre 2026"','version: "8.7.3-alpha", date: "9 décembre 2026"')
open(p,'w',encoding='utf-8').write(s); print('ok')
