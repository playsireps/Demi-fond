#!/usr/bin/env python3
"""8.4.1-alpha · Suppression des doublons demandée par l'utilisatrice (9 décembre) :
« Calculateur de la classe » et « Table % VMA » (écran outilsEl côté élève, projet/calcul et projet/table côté enseignant)
font la même chose que les calculateurs de la boîte à outils (tCalc). Ils sont retirés partout ;
les anciens liens mènent aux calculateurs de la boîte à outils. Les valeurs de la table (S.settings.pctTable)
sont conservées car elles proposent le % de VMA par défaut à la création des séries."""
import sys, re
p = sys.argv[1]
s = open(p, encoding="utf-8").read()

def sub(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:100])
    s = s.replace(a, b)

# ---------- Boîte à outils : retrait des deux entrées ----------
sub(""", { t: "Calculateur de la classe", d: "Plots et temps d'après la VMA (réglages de l'enseignant)", a: "outOpen", sub: "calcul" }, { t: "Table % VMA", d: "Le % de VMA tenable selon la durée", a: "outOpen", sub: "table" }""", "")

# ---------- Élève, « Avant » : les boutons ouvrent les calculateurs de la boîte à outils ----------
sub("""<button class="btn small" data-action="outOpen" data-sub="calcul">Calculateur d'allure</button><button class="btn small" data-action="outOpen" data-sub="table">Table % VMA</button>""",
    """<button class="btn small" data-action="tCalc" data-k="vma" data-from="epsAvant">🧮 Calculateur d'allure</button>""")
sub("""        case "tCalc":
            TB().tab = el.dataset.k || "base";""", """        case "tCalc":
            ui.tcFrom = el.dataset.from || null;
            TB().tab = el.dataset.k || "base";""")
sub("""function renderTCalc() {
    const tb = TB(), tab = tb.tab;
    ui.tbLast = null;
    const body = tab === "vma" ? tbVma() : tab === "pass" ? tbPass() : tab === "piste" ? tbPiste() : tbBase();
    $("#main").innerHTML = `${tBack()}""", """function tcBack() { return ui.tcFrom === "epsAvant" ? tBack("epsAvant", "Avant") : isProf() ? `<div class="btn-row"><button class="btn small" data-action="go" data-view="uni" data-sub="ressources">← 🧮 Ressources</button></div>` : tBack(); }
function renderTCalc() {
    const tb = TB(), tab = tb.tab;
    ui.tbLast = null;
    const body = tab === "vma" ? tbVma() : tab === "pass" ? tbPass() : tab === "piste" ? tbPiste() : tbBase();
    $("#main").innerHTML = `${tcBack()}""")

# ---------- Anciennes adresses : redirection vers les calculateurs communs ----------
sub("""function go(view, sub) {
    if (ui.view !== view)
        ui.prevView = ui.view;""", """function go(view, sub) {
    /* 8.4.1 : « Calculateur de la classe » et « Table % VMA » retirés (doublons de la boîte à outils) */
    if (view === "outilsEl" || (view === "projet" && (sub === "calcul" || sub === "table"))) {
        TB().tab = sub === "table" ? "vma" : "base";
        view = "tCalc";
        sub = null;
    }
    if (ui.view !== view)
        ui.prevView = ui.view;""")
sub("""    else if (v === "outilsEl")
        renderOutilsEl();""", """    else if (v === "outilsEl") {
        TB().tab = "base";
        v = ui.view = "tCalc";
        renderTCalc();
    }""")
a = s.index("/* Outils partagés aux élèves : calculateur d'allure et table % VMA, en lecture seule sur les tablettes */")
b = s.index("/* Réglages du carnet (enseignant) et carnets reçus */")
s = s[:a] + s[b:]

# ---------- Espace enseignant : onglets, univers Ressources, ancien menu ----------
sub("""tabs: [["contrats", "🎯 Contrats des élèves"], ["eleve", "🧒 Projet de l'élève"], ["calcul", "🧮 Calculateur d'allure"], ["table", "📈 Table % VMA"]], course: true },""",
    """tabs: [["contrats", "🎯 Contrats des élèves"], ["eleve", "🧒 Projet de l'élève"]], course: true },""")
sub("""SECT.s4 = { ico: "🧮", t: "Outils pour les élèves", tabs: [ ["calcul", "🧮 Calculateur d'allure", "projet"], ["table", "📈 Table % VMA", "projet"], ["cartes", "🃏 Cartes de compétences", "cartesProf"]] };""",
    """SECT.s4 = { ico: "🃏", t: "Outils pour les élèves", tabs: [["cartes", "🃏 Cartes de compétences", "cartesProf"]] };""")
sub("""SECT.ur = { ico: "🧮", t: "Ressources", grp: true, tabs: [["calcul", "🧮 Calculateur d'allure", "projet"], ["table", "📈 Table % VMA", "projet"]] };""",
    """SECT.ur = { ico: "🧮", t: "Ressources", grp: true, tabs: [] };""")
sub("""Classes & élèves · contrats et forme du jour · projet de l'élève · calculateur · table % VMA</small>""", """Classes & élèves · contrats et forme du jour · projet de l'élève</small>""")
sub("""<button class="pm-btn" data-action="go" data-view="projet" data-sub="calcul"><span class="ico">🧮</span>Outils pour les élèves<small>Calculateur d'allure · table % VMA · visibles sur les tablettes élèves, modifiables ici seulement</small></button>""",
    """<button class="pm-btn" data-action="go" data-view="cartesProf" data-sub="cartes"><span class="ico">🃏</span>Outils pour les élèves<small>Cartes de compétences · les calculateurs sont dans la boîte à outils</small></button>""")
sub("""    ressources: [["projet", "calcul", "🧮 Calculateur d'allure", "Allure, vitesse, temps et distance"], ["projet", "table", "📈 Table % VMA", "Repères par VMA et pourcentage"]]""",
    """    ressources: [["tCalc", "base", "🧮 Vitesse, allure, distance, durée", "Deux valeurs connues → les autres"], ["tCalc", "vma", "🎯 % VMA et vitesse cible", "À quel pourcentage de la VMA on court"], ["tCalc", "pass", "⏱ Temps de passage", "Aux 50, 100, 200, 400 m et au kilomètre"], ["tCalc", "piste", "🏟 Repères sur la piste", "Plots, tours, distance selon la piste"], ["boite", "", "🧰 Boîte à outils complète", "Les mêmes outils que les élèves"]]""")
# boutons d'univers : les calculateurs s'ouvrent par l'action tCalc
sub("""    <div class="uni-ref">${UNI_REF[u].map(([v, sb, l, d]) => `<button class="pm-btn" data-action="go" data-view="${v}"${sb ? ` data-sub="${sb}"` : ""}>${l}<small>${d}</small></button>`).join("")""",
    """    <div class="uni-ref">${UNI_REF[u].map(([v, sb, l, d]) => v === "tCalc" ? `<button class="pm-btn" data-action="tCalc" data-k="${sb}">${l}<small>${d}</small></button>` : `<button class="pm-btn" data-action="go" data-view="${v}"${sb ? ` data-sub="${sb}"` : ""}>${l}<small>${d}</small></button>`).join("")""")
sub("""        <div class="links">${UNI_REF[u].map(([v, sb, l]) => ckBtn(v, sb, l)).join("")}</div></div>`; }).join("");""",
    """        <div class="links">${UNI_REF[u].map(([v, sb, l]) => v === "tCalc" ? `<button class="btn small" data-action="tCalc" data-k="${sb}">${l}</button>` : ckBtn(v, sb, l)).join("")}</div></div>`; }).join("");""")
sub("""        ressources: `<p class="hint">Ces outils sont aussi visibles sur les tablettes élèves (Boîte à outils).</p>` };""",
    """        ressources: `<p class="ck-sub">Les mêmes calculateurs que dans la boîte à outils des élèves.</p>` };""")
sub("""    if (view === "projet")
        return (sub === "calcul" || sub === "table") ? "ressources" : "contrats";""", """    if (view === "projet")
        return "contrats";
    if (view === "tCalc" || view === "boite")
        return "ressources";""")
sub("""        if (view === "projet")
            return (sub === "calcul" || sub === "table") ? "ur" : "u3";""", """        if (view === "projet")
            return "u3";""")

# ---------- Écrans retirés : blocs « calcul » et « table » de renderVma ----------
a = s.index("""        calcul: `  <section class="panel">
    <h2>Calculateur d'effort</h2>""")
b = s.index("""    };
    $("#main").innerHTML = sectHeader() + ((ui.sub || "contrats") === "contrats" ?""")
s = s[:a].rstrip().rstrip(",") + "\n" + s[b:]

sub('Version 8.4.0-alpha · ⓘ', 'Version 8.4.1-alpha · ⓘ')
sub('version: "8.4.0-alpha", date: "9 décembre 2026"', 'version: "8.4.1-alpha", date: "9 décembre 2026"')
open(p, "w", encoding="utf-8").write(s)
print("ok")
