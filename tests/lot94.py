#!/usr/bin/env python3
"""8.5.0-alpha · Lot K : « Pilotage & attendus » et « Contrats des élèves » réunis dans un seul écran Contrats (enseignant).
Ordre : attendus de l'enseignant → tableau de pilotage (projets, validation, réalisé, analyse) → objectifs par série de chaque élève."""
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def sub(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:110]); s = s.replace(a, b)
sub("""function renderPilotage() {
    const r = ctRace(),""", """/* 8.5 · Écran unique « Contrats » : les re-rendus existants (renderPilotage, renderVma) affichent tout l'écran */
function renderPilotage() {
    if (ui.sub === "pilotage" || !ui.sub)
        ui.sub = "contrats";
    renderPilotageCore();
    const a = $("#main").innerHTML;
    ui._noHead = true;
    ui._mergeCt = true;
    const sub0 = ui.sub;
    try {
        ui.sub = "contrats";
        renderVmaCore();
    }
    finally {
        ui._noHead = false;
        ui._mergeCt = false;
        ui.sub = sub0;
    }
    const b = $("#main").innerHTML;
    $("#main").innerHTML = a + `<div id="ctObj"></div>` + b;
    const t0 = $("#ctAtt"), nav = document.createElement("nav");
    nav.className = "ct-nav row";
    nav.setAttribute("aria-label", "Aller à");
    nav.innerHTML = `<a class="btn small ghost" href="#ctAtt">🎯 Attendus</a><a class="btn small ghost" href="#ctPil">📋 Pilotage des projets</a><a class="btn small ghost" href="#ctObj">✎ Objectifs par série</a>`;
    if (t0)
        t0.parentNode.insertBefore(nav, t0);
}
function renderPilotageCore() {
    const r = ctRace(),""")
sub("""  <section class="panel">
    <div class="row between"><h2>🎯 Attendus de l'enseignant · ${esc(course().name)}</h2>""", """  <section class="panel" id="ctAtt">
    <div class="row between"><h2>🎯 Attendus de l'enseignant · ${esc(course().name)}</h2>""")
sub("""  <section class="panel">
    <div class="row between"><h2>📋 Tableau de pilotage</h2>""", """  <section class="panel" id="ctPil">
    <div class="row between"><h2>📋 Tableau de pilotage</h2>""")
sub("""function renderVma() {
    var _a;""", """function renderVma() {
    if (isProf() && ui.view === "projet" && ui.sub !== "eleve" && !ui._mergeCt)
        return renderPilotage();
    renderVmaCore();
}
function renderVmaCore() {
    var _a;""")
sub("""function sectHeader() {
    const SK""", """function sectHeader() {
    if (ui._noHead)
        return "";
    const SK""")
sub("""        (ui.sub === "eleve" ? renderPjProf : ui.sub === "pilotage" && isProf() ? renderPilotage : renderVma)();""",
    """        (ui.sub === "eleve" ? renderPjProf : (ui.sub === "pilotage" || ui.sub === "contrats" || !ui.sub) && isProf() ? renderPilotage : renderVma)();""")
sub("""SECT.u3 = { ico: "🎯", t: "Les contrats", grp: true, tabs: [["pilotage", "📋 Pilotage & attendus", "projet"], ["contrats", "🎯 Contrats des élèves", "projet"]], course: true };""",
    """SECT.u3 = { ico: "🎯", t: "Les contrats", grp: true, tabs: [["contrats", "🎯 Contrats : attendus, projets, objectifs", "projet"]], course: true };""")
sub("""    contrats: [["projet", "pilotage", "📋 Pilotage & attendus", "Attendus de l'enseignant, projets, validation, écarts"], ["projet", "contrats", "🎯 Contrats des élèves", "Contrats par élève et forme du jour"]],""",
    """    contrats: [["projet", "contrats", "🎯 Contrats", "Attendus de l'enseignant, projets des élèves, validation, écarts, objectifs par série et forme du jour"]],""")
sub("""!(v === "projet" && ui.sub === "pilotage")""", """!(v === "projet" && isProf() && ui.sub !== "eleve")""")
sub("""        if (ui.view === "projet" && ui.sub === "pilotage")
            renderPilotage();""", """        if (ui.view === "projet" && ui.sub !== "eleve")
            renderPilotage();""")
sub("""/* 8.5 · échauffement */""", """/* 8.5 · contrats */
.ct-nav{gap:6px;margin:0 0 8px;flex-wrap:wrap}
#ctAtt,#ctPil,#ctObj{scroll-margin-top:70px}
/* 8.5 · échauffement */""")
open(p, "w", encoding="utf-8").write(s); print("ok")
