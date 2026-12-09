#!/usr/bin/env python3
"""8.7.0-alpha · Architecture enseignant (demande du 9 décembre, 14 h 38) :
Mes élèves = Classes & élèves · Groupes & équipes · Carnet de l'élève (projet avant carnet)
Je prépare = Séquence · Courses & séries · Piste & plots · Contrats · Observation & co-observation (rôles des inaptes)
J'anime = Leçon du jour · Tests VMA · Jeux (les 4 réunis) · Échauffement
J'évalue = Synthèse · Passages & régularité · Toutes les courses · Piliers & maîtrise
Paramètres = Cycle · Historique · Évaluation de fin de cycle · Signaux sonores · Barème & pénalités · Table % VMA ·
             Affichage élèves · Sécurité · Données & sauvegardes · Application
Chaque écran garde une seule porte d'entrée (pas de doublon) ; mêmes écrans, mêmes actions."""
import sys, re
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def sub(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:110]); s = s.replace(a, b)

# ---------- Sections (onglets) ----------
i = s.index('SECT.u1 = { ico: "👥", t: "Mes élèves"')
j = s.index('SECT.u6 = { ico: "📲", t: "Je partage"')
s = s[:i] + '''SECT.u1 = { ico: "👥", t: "Mes élèves", grp: true, tabs: [["eleves", "👥 Classes & élèves", "prep"], ["groupes", "🤝 Groupes & équipes", "prep"], ["carnet", "📓 Carnet de l'élève", "carnetcfg"]] };
SECT.u2 = { ico: "🗓️", t: "Je prépare", grp: true, tabs: [["prog", "🗓️ Séquence", "prep"], ["courses", "⏱ Courses & séries", "prep"], ["piste", "🏟 Piste & plots", "prep"], ["contrats", "🎯 Contrats", "projet"], ["obs", "👀 Observation & co-observation", "prep"]] };
SECT.ua = { ico: "🏃", t: "J'anime", grp: true, tabs: [["course", "⏱ Leçon du jour", "course"], ["cooper", "⚡ Tests VMA", "vma"], ["jeux", "🎲 Jeux", "exos"], ["warm", "🔥 Échauffement", "prep"]] };
SECT.u5 = { ico: "📊", t: "J'évalue", grp: true, tabs: [["synthese", "📊 Synthèse de la course", "bilans"], ["passages", "⏱ Passages & régularité", "bilans"], ["seance", "🏆 Toutes les courses", "bilans"], ["position", "🧭 Piliers & maîtrise", "piliers"]] };
SECT.up = { ico: "⚙️", t: "Paramètres", grp: true, tabs: [["cycle", "🧭 Paramétrage du cycle", "prep"], ["historique", "🗂 Historique", "bilans"], ["saisie", "🏅 Évaluation de fin de cycle", "piliers"], ["sons", "🔔 Signaux sonores", "prep"], ["points", "🏅 Barème & pénalités", "prep"], ["vmatab", "📈 Table % VMA", "prep"], ["eleves", "🧒 Affichage élèves", "params"], ["secu", "🔑 Sécurité", "params"], ["donnees", "💾 Données & sauvegardes", "params"], ["app", "📲 Application", "params"]] };
/* Piliers & maîtrise (J'évalue) : sous-onglets propres à l'écran des piliers */
SECT.u5p = { ico: "🧭", t: "J'évalue · Piliers & maîtrise", tabs: [["synthese", "📊 Synthèse", "bilans"], ["position", "🧭 Positionner", "piliers"], ["auto", "📝 Auto & co-évaluation", "piliers"], ["compare", "⚖️ Élèves / enseignant", "piliers"], ["suivi", "📈 Suivi du cycle", "piliers"]] };
''' + s[j:]
sub('''const UNI = { eleves: { ico: "👥", t: "Mes élèves", sect: "u1" }, prepare: { ico: "🗓️", t: "Je prépare", sect: "u2" }, contrats: { ico: "🎯", t: "Les contrats", sect: "u3" },''',
    '''const UNI = { eleves: { ico: "👥", t: "Mes élèves", sect: "u1" }, prepare: { ico: "🗓️", t: "Je prépare", sect: "u2" }, params: { ico: "⚙️", t: "Paramètres", sect: "up" },''')
# uniOf / sectOf
a = s.index("function uniOf(view, sub) {"); b = s.index("function sectOf(view, sub) {")
s = s[:a] + '''function uniOf(view, sub) {
    if (view === "uni")
        return sub === "contrats" ? "prepare" : sub;
    if (view === "prep")
        return sub === "eleves" || sub === "groupes" ? "eleves" : ["cycle", "points", "sons", "vmatab"].includes(sub) ? "params" : sub === "warm" ? "anime" : "prepare";
    if (view === "carnetcfg")
        return "eleves";
    if (view === "projet")
        return "prepare";
    if (view === "params")
        return "params";
    if (view === "tCalc" || view === "boite")
        return "ressources";
    if (view === "course" || view === "vma" || view === "exos")
        return "anime";
    if (view === "piliers")
        return sub === "saisie" || sub === "grille" || sub === "fiches" ? "params" : "evalue";
    if (view === "evaluation")
        return "evalue";
    if (view === "bilans")
        return sub === "export" ? "partage" : sub === "historique" ? "params" : "evalue";
    if (view === "echange" || view === "cartesProf")
        return "partage";
    return "";
}
''' + s[b:]
a = s.index("function sectOf(view, sub) {")
b = s.index("        return view;", a)
s = s[:a] + '''function sectOf(view, sub) {
    if (isProf()) {
        if (view === "prep")
            return sub === "eleves" || sub === "groupes" ? "u1" : ["cycle", "points", "sons", "vmatab"].includes(sub) ? "up" : sub === "warm" ? "ua" : "u2";
        if (view === "carnetcfg")
            return "u1";
        if (view === "projet")
            return "u2";
        if (view === "params")
            return "up";
        if (view === "piliers")
            return sub === "saisie" || sub === "grille" || sub === "fiches" ? "up" : "u5p";
        if (view === "bilans")
            return sub === "export" ? "u6" : sub === "historique" ? "up" : "u5";
        if (view === "echange" || view === "cartesProf")
            return "u6";
        if (view === "exos" && sub === "jeux")
            return "ua";
''' + s[b:]
# Onglet « Piliers & maîtrise » allumé sur tous les écrans des piliers (sauf l'évaluation de fin de cycle)
sub('''const vv = tv || ui.view, on = vv === ui.view && (ui.sub === k ||''', '''const vv = tv || ui.view, on = vv === ui.view && (ui.sub === k || (k === "position" && SK === "u5" && ui.view === "piliers") || (k === "cooper" && ui.view === "vma") || (k === "jeux" && ui.view === "exos") ||''')
# Barre du haut : « Leçons » pour Je prépare, « Bilans » pour J'évalue
sub('''    if (v === "bilans" && ui.sub !== "export")
        return "bilans";
    return "";''', '''    if (u === "evalue")
        return "bilans";
    return "";''')
# Pages d'univers
a = s.index("const UNI_REF = {"); b = s.index("};", a) + 2
s = s[:a] + '''const UNI_REF = {
    eleves: [["prep", "eleves", "👥 Classes & élèves", "Créer, importer, présences (absents, inaptes), VMA, santé"], ["prep", "groupes", "🤝 Groupes & équipes", "Équipes équilibrées, groupes de niveau, selon un besoin, au hasard ou libres"], ["carnetcfg", "carnet", "📓 Carnet de l'élève", "Projet de course demandé aux élèves, carnet de séance, ressentis, carnet de l'inapte"]],
    prepare: [["prep", "prog", "🗓️ Séquence", "Séances du cycle, contenus, piliers, ouverture sur les tablettes"], ["prep", "courses", "⏱ Courses & séries", "Durées, distances, balise, séries, récupérations, départs, modèles"], ["prep", "piste", "🏟 Piste & plots", "Longueur de piste, espacement des plots, matériel"], ["projet", "contrats", "🎯 Contrats", "Attendus de l'enseignant, projets des élèves, validation, écarts, objectifs par série et forme du jour"], ["prep", "obs", "👀 Observation & co-observation", "Qui observe qui, grilles sur les tablettes, rôles et groupes des élèves inaptes"]],
    anime: [["course", "", "⏱ Leçon du jour", "Chrono, plots, tours, départs, mode Animer"], ["vma", "cooper", "⚡ Tests VMA", "Demi-Cooper, VAMEVAL, Luc Léger, Gacon 45/15"], ["exos", "jeux", "🎲 Jeux", "Zombie Frac', Gare aux loups, Run Express, Kart'Endurance"], ["prep", "warm", "🔥 Échauffement", "Suggestions, vos échauffements, imposé ou au choix de l'élève"]],
    evalue: [["bilans", "synthese", "📊 Synthèse de la course", "Résultats, contrats, enregistrement"], ["bilans", "passages", "⏱ Passages & régularité", "Temps de passage, régularité, stratégies, graphiques d'allure"], ["bilans", "seance", "🏆 Toutes les courses", "Bilan multi-courses de la séance"], ["piliers", "position", "🧭 Piliers & maîtrise", "Positionner, auto et co-évaluation, comparer, suivre le cycle"]],
    partage: [["echange", "qr", "📲 QR de la séance", "Classe ou équipe, vers les tablettes élèves"], ["echange", "recup", "📥 Récupérer les saisies", "Scanner les QR des tablettes élèves"], ["bilans", "export", "📄 Fiches PDF & tableaux", "Fiches A4, CSV pour Pronote ou tableur"], ["cartesProf", "cartes", "🃏 Cartes de compétences", "Valider les cartes par QR"]],
    ressources: [["tCalc", "base", "🧮 Vitesse, allure, distance, durée", "Deux valeurs connues → les autres"], ["tCalc", "vma", "🎯 % VMA et vitesse cible", "À quel pourcentage de la VMA on court"], ["tCalc", "pass", "⏱ Temps de passage", "Aux 50, 100, 200, 400 m et au kilomètre"], ["tCalc", "piste", "🏟 Repères sur la piste", "Plots, tours, distance selon la piste"], ["boite", "", "🧰 Boîte à outils complète", "Les mêmes outils que les élèves"]],
    params: [["prep", "cycle", "🧭 Paramétrage du cycle", "Piliers, niveaux, moments d'évaluation"], ["bilans", "historique", "🗂 Historique", "Séances enregistrées et progression"], ["piliers", "saisie", "🏅 Évaluation de fin de cycle", "Saisie, grille, fiches"], ["prep", "sons", "🔔 Signaux sonores", "Bips, voix et signaux de course"], ["prep", "points", "🏅 Barème & pénalités", "Points, contrats, réussite d'une série, pénalités"], ["prep", "vmatab", "📈 Table % VMA", "Table de référence des pourcentages de VMA selon la durée"], ["params", "eleves", "🧒 Affichage & accessibilité des élèves", "Taille du texte, contraste, écoute des consignes, langue"], ["params", "secu", "🔑 Sécurité", "Code enseignant, tablette élève, verrouillage"], ["params", "donnees", "💾 Données & sauvegardes", "Sauvegarde, restauration, partage avec un collègue, classe démo"], ["params", "app", "📲 Application", "Mise à jour, installation, vérifier l'appareil, aide et crédits"]]
};''' + s[b:]
sub('''    const u = UNI_REF[ui.sub] ? ui.sub : ui.sub === "contrats" ? "prepare" : "eleves", U = UNI[u];''', '''    const u = UNI_REF[ui.sub] ? ui.sub : ui.sub === "contrats" ? "prepare" : "eleves", U = UNI[u];
    if (u !== ui.sub)
        ui.sub = u;''')
# Paramètres : bouton ⚙ vers la page d'univers
sub('''<button class="btn small" data-action="go" data-view="params" title="Paramètres : affichage, code, sauvegardes, aide" aria-label="Paramètres">⚙</button>''',
    '''<button class="btn small" data-action="go" data-view="uni" data-sub="params" title="Paramètres de l'application" aria-label="Paramètres">⚙</button>''')

# ---------- Mes élèves : Groupes & équipes séparés de la liste ----------
sub('''    <div class="row"><button class="btn primary" data-action="addStudent">Ajouter un élève</button></div>
  </section>
  <section class="panel">
      <h3>Former des équipes ou des groupes</h3>
      ${groupFormHtml()}
      <div id="teamPreview">${teamBoardHtml()}</div>
  </section>`;
}''', '''    <div class="row"><button class="btn primary" data-action="addStudent">Ajouter un élève</button></div>
  </section>`;
}
/* 8.7 · Groupes & équipes (écran à part, anciennement en bas de Classes & élèves) */
function renderGroupes() {
    $("#main").innerHTML = sectHeader() + `<section class="panel"><h2>🤝 Groupes & équipes · ${esc(cls().name)}</h2>
      ${groupFormHtml()}
      <div id="teamPreview">${teamBoardHtml()}</div>
  </section>`;
}''')
sub('''${Object.keys(STAT_L).map(v => `<option value="${v}" ${(s.stat || "") === v ? "selected" : ""}>${STAT_L[v]}</option>`).join("")}</select>${respCell(s)}</td>''',
    '''${Object.keys(STAT_L).map(v => `<option value="${v}" ${(s.stat || "") === v ? "selected" : ""}>${STAT_L[v]}</option>`).join("")}</select></td>''')
sub('''    <p class="hint">Un élève absent ou inapte ne court pas. Un élève inapte garde son carnet sur la tablette, avec les cases réglées dans « Carnet & projet de l'élève ».</p></div>`;''',
    '''    <p class="hint">Un élève absent ou inapte ne court pas. Rôle et groupes des inaptes : Je prépare › 👀 Observation & co-observation. Leur carnet : Mes élèves › 📓 Carnet de l'élève.</p></div>`;''')
sub('''    ${ia.length && !teams.length ? `<p class="hint">Formez des équipes ou des groupes (plus bas) pour confier un ou plusieurs groupes à un élève inapte.</p>` : ""}''', "")
s = s.replace("renderEleves();", "render();").replace("function render();", "function renderEleves();")
assert "function renderEleves() {" in s

# ---------- Je prépare : Observation & co-observation (avec les rôles des inaptes) ----------
OBS = r'''
/* 8.7 · Observation & co-observation (Je prépare) : qui observe qui, grilles sur les tablettes, rôles et groupes des inaptes */
function inapRolesHtml() {
    const k = cls(), L = sortStudents(k.students.filter(isInap), "nom"), T = classTeams();
    return `<section class="panel"><h2>🩹 Élèves inaptes : rôle et groupes</h2>
    ${L.length ? `<p class="ck-sub">Donnez un rôle à chaque élève inapte, son équipe et, si besoin, les groupes dont il est responsable. Ces choix partent avec le QR de la séance ; l'élève les retrouve dans son carnet.</p>
    <div class="tablewrap"><table><thead><tr><th>Élève</th><th>Rôle</th><th>Équipe</th><th>Responsable des groupes</th></tr></thead><tbody>
    ${L.map(s_ => `<tr><td><b>${esc(s_.prenom)}</b> ${esc(s_.nom)}</td>
      <td><select data-irole="${s_.id}" aria-label="Rôle de ${esc(s_.prenom)}"><option value="">Au choix de l'élève</option>${INAP_ROLES.map((r, j) => `<option value="${j}" ${s_.irole === j ? "selected" : ""}>${esc(r)}</option>`).join("")}</select></td>
      <td><select data-field="equipe" data-sid="${s_.id}" aria-label="Équipe de ${esc(s_.prenom)}"><option value="">—</option>${T.map(t => `<option value="${esc(t.label)}" ${teamKey(s_.equipe) === t.key ? "selected" : ""}>${esc(t.label)}</option>`).join("")}</select></td>
      <td>${T.length ? `<div class="resp-g">${T.map(t => `<button class="pg-chip ${(s_.resp || []).includes(t.key) ? "on" : ""}" data-action="stuResp" data-sid="${s_.id}" data-k="${esc(t.key)}">${esc(t.label)}</button>`).join("")}</div>` : `<span class="hint">Formez d'abord des équipes (Mes élèves › Groupes & équipes).</span>`}</td></tr>`).join("")}
    </tbody></table></div>` : `<p class="hint">Aucun élève inapte aujourd'hui. Déclarez-le dans Mes élèves › 👥 Classes & élèves (colonne Présence).</p>`}
  </section>`;
}
function renderObsPrep() {
    $("#main").innerHTML = sectHeader() + obsPlanHtml() + evGridCfgHtml() + inapRolesHtml();
}
'''
sub('''function renderAutoEval() {''', OBS + '''function renderAutoEval() {''')
# La configuration des grilles passe dans Observation & co-observation ; l'écran Auto & co-évaluation garde les résultats
a = s.index('''    $("#main").innerHTML = sectHeader() + obsPlanHtml() + `<section class="panel"><h2>📝 Grilles sur la tablette élève</h2>''')
b = s.index('''  <section class="panel"><div class="row between"><h2>Résultats des élèves</h2>''', a)
cfg = s[a:b]
cfg_html = cfg[len('''    $("#main").innerHTML = sectHeader() + obsPlanHtml() + `'''):]
s = s[:a] + '''    $("#main").innerHTML = sectHeader() + `<p class="ck-sub">Qui observe qui et quelle grille s'affiche sur les tablettes : Je prépare › 👀 Observation & co-observation.</p>
''' + s[b:]
sub('''function renderObsPrep() {''', '''function evGridCfgHtml() {
    const c = EVC();
    return `''' + cfg_html.rstrip() + '''`;
}
function renderObsPrep() {''')
# renderPrep : nouveaux écrans
sub('''        (ui.sub === "eleves" ? renderEleves : ui.sub === "cycle" ? renderCycle : ui.sub === "prog" ? renderProg : ui.sub === "warm" ? renderWarmProf : renderSeance)();''',
    '''        (ui.sub === "eleves" ? renderEleves : ui.sub === "groupes" ? renderGroupes : ui.sub === "obs" ? renderObsPrep : ui.sub === "vmatab" ? renderVmaTab : ui.sub === "cycle" ? renderCycle : ui.sub === "prog" ? renderProg : ui.sub === "warm" ? renderWarmProf : renderSeance)();''')
# Table % VMA : écran de Paramètres (retirée de Courses & séries)
sub('''    $("#main").innerHTML = sectHeader() + (blocks[ui.sub] || blocks.piste) + (ui.sub === "courses" && isProf() ? pctTableHtml() : "");''',
    '''    $("#main").innerHTML = sectHeader() + (blocks[ui.sub] || blocks.piste);''')
sub('''function pctTableHtml() {''', '''function renderVmaTab() { $("#main").innerHTML = sectHeader() + pctTableHtml(); }
function pctTableHtml() {''')

# ---------- J'anime : les 4 jeux réunis ----------
sub('''        ({ equipe: renderEquipe, pelotons: renderPelotons, aventuriers: renderRail, kart: renderKart, loups: renderLoups }[ui.sub] || renderFrac)();''',
    '''        ({ jeux: renderJeux, equipe: renderEquipe, pelotons: renderPelotons, aventuriers: renderRail, kart: renderKart, loups: renderLoups }[ui.sub] || renderFrac)();''')
sub('''function renderUni() {''', '''/* 8.7 · Jeux réunis (J'anime) */
function renderJeux() {
    const G = [["frac", "🧟 Zombie Frac'", "Fractionné court ou long : les zombies rattrapent ceux qui ralentissent"], ["loups", "🐺 Gare aux loups", "Course en groupe, les loups chassent les moutons"], ["aventuriers", "🚂 Run Express", "Des gares à relier en équipe, comme un réseau ferré"], ["kart", "🏎️ Kart'Endurance", "Un grand prix d'endurance par équipes"]];
    $("#main").innerHTML = sectHeader() + `<section class="panel"><h2>🎲 Jeux d'endurance</h2><p class="ck-sub">Choisissez un jeu : chacun se lance depuis son écran, avec ses propres réglages.</p></section>
    <div class="uni-ref">${G.map(([k, l, d]) => `<button class="pm-btn" data-action="go" data-view="exos" data-sub="${k}">${l}<small>${d}</small></button>`).join("")}</div>`;
}
function renderUni() {''')

# ---------- Paramètres en onglets ----------
a = s.index("function renderParams() {")
b = s.index("/* ---------- PDF : générateur intégré", a)
old = s[a:b]
def sec(title):
    i0 = old.index("<h2>" + title); i1 = old.rfind("<section", 0, i0); i2 = old.index("</section>", i0) + len("</section>")
    return old[i1:i2]
aff, secu, data, app, aide = sec("🖥 Affichage"), sec("🔑 Sécurité"), sec("💾 Données"), sec("📲 Application"), sec("ⓘ Aide")
new = '''function renderParams() {
    const P = {
        eleves: `''' + aff + '''`,
        secu: `''' + secu + '''`,
        donnees: `''' + data + '''`,
        app: `''' + app + '''
  ''' + aide + '''`
    };
    if (!P[ui.sub]) {
        ui.view = "uni";
        ui.sub = "params";
        return renderUni();
    }
    $("#main").innerHTML = sectHeader() + `<div class="cols">${P[ui.sub]}</div>`;
}
'''
s = s[:a] + new + s[b:]

# ---------- Carnet de l'élève : projet de course avant le carnet ----------
sub('''    $("#main").innerHTML = sectHeader() + `<p class="ck-sub">Éléments demandés aux élèves sur leur tablette : le carnet de séance et le projet de course.</p><section class="panel"><h2>📓 Carnet de l'élève</h2>''',
    '''    $("#main").innerHTML = sectHeader() + `<p class="ck-sub">Éléments demandés aux élèves sur leur tablette : d'abord le projet de course, puis le carnet de séance.</p>${pjProfHtml()}<section class="panel"><h2>📓 Carnet de l'élève</h2>''')
sub('''  ${pjProfHtml()}
  <section class="panel"><h2>📥 Carnets reçus aujourd'hui</h2>''', '''  <section class="panel"><h2>📥 Carnets reçus aujourd'hui</h2>''')
open(p, "w", encoding="utf-8").write(s); print("ok")
