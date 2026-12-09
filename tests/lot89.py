#!/usr/bin/env python3
"""8.4.2-alpha · Demandes de l'utilisatrice (9 décembre, 8 h 47) :
1. Table % VMA : réglage personnalisé de nouveau disponible, en réglage avancé dans Je prépare › Courses & séries
   (les valeurs proposent le % de VMA par défaut des séries).
2. Projet de l'élève : intégré au Carnet de l'élève (éléments demandés aux élèves), onglet retiré de Les contrats."""
import sys
p = sys.argv[1]
s = open(p, encoding="utf-8").read()

def sub(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:100])
    s = s.replace(a, b)

# ---------- 1. Table % VMA dans Courses & séries ----------
sub("""function renderSeance() {""", """/* 8.4.2 · Table % VMA selon la durée : réglage personnalisé (propose le % de VMA par défaut des séries) */
function pctTableHtml() {
    const st = S.settings;
    return `<details class="panel" id="pctTable" ${ui.ptOpen ? "open" : ""}><summary><b>📈 Table % VMA selon la durée</b> <span class="hint">réglage personnalisé, si besoin</span></summary>
    <p class="ck-sub">Ces valeurs proposent le % de VMA par défaut quand vous créez ou modifiez une série (environ 100 % tenus 6 min, moins sur un effort plus long). Ajustez-les à votre public ; les valeurs intermédiaires sont interpolées. Les élèves utilisent les calculateurs de leur boîte à outils.</p>
    <div class="tablewrap"><table><thead><tr><th>Durée (min)</th><th>% VMA</th><th>Exemple VMA 12</th><th></th></tr></thead><tbody>
      ${st.pctTable.map((r, i) => `<tr><td><input type="number" id="ptd-${i}" data-pt="${i}" data-k="0" value="${r[0]}" min="0.5" step="0.5" aria-label="Durée en minutes, ligne ${i + 1}"></td><td><input type="number" id="ptp-${i}" data-pt="${i}" data-k="1" value="${r[1]}" min="40" max="140" aria-label="% de VMA, ligne ${i + 1}"></td><td class="hint">${fmt(speed(12, r[1]))} km/h · ${fp(roundPl(plotsIn(12, r[1], r[0] * 60)))} plots</td><td><button class="btn small ghost danger" data-action="delPt" data-i="${i}">Retirer</button></td></tr>`).join("")}
    </tbody></table></div>
    <div class="row"><button class="btn small" data-action="addPt">Ajouter une ligne</button><button class="btn small ghost" data-action="resetPt">Valeurs par défaut</button></div>
  </details>`;
}
function renderSeance() {""")
sub("""    $("#main").innerHTML = sectHeader() + (blocks[ui.sub] || blocks.piste);""",
    """    $("#main").innerHTML = sectHeader() + (blocks[ui.sub] || blocks.piste) + (ui.sub === "courses" && isProf() ? pctTableHtml() : "");""")
for case in ("addPt", "delPt", "resetPt"):
    i = s.index('        case "%s":' % case)
    j = s.index("            renderVma();", i)
    assert j - i < 200
    s = s[:j] + "            ui.ptOpen = true;\n            render();" + s[j + len("            renderVma();"):]
sub("""    if (d.pt != null) {
        S.settings.pctTable[+d.pt][+d.k] = parseNum(t.value) || 0;
        persist();
        renderVma();""", """    if (d.pt != null) {
        S.settings.pctTable[+d.pt][+d.k] = parseNum(t.value) || 0;
        persist();
        ui.ptOpen = true;
        render();""")

# ---------- 2. Projet de l'élève → Carnet de l'élève ----------
sub("""    $("#main").innerHTML = sectHeader() + `<section class="panel"><h2>🧒 Projet de l'élève sur sa tablette</h2>""",
    """    return `<section class="panel"><h2>🧒 Projet de course demandé aux élèves</h2>""")
sub("""function renderPjProf() {
    const cf = PJ(),""", """/* 8.4.2 : le projet de l'élève est réglé dans le Carnet de l'élève (Mes élèves) */
function renderPjProf() { ui.view = "carnetcfg"; ui.sub = "carnet"; renderCarnetCfg(); }
function pjProfHtml() {
    const cf = PJ(),""")
sub("""  <section class="panel"><h2>📥 Carnets reçus aujourd'hui</h2>""", """  ${pjProfHtml()}
  <section class="panel"><h2>📥 Carnets reçus aujourd'hui</h2>""")
sub("""    $("#main").innerHTML = sectHeader() + `<section class="panel"><h2>📓 Carnet de l'élève</h2>""",
    """    $("#main").innerHTML = sectHeader() + `<p class="ck-sub">Éléments demandés aux élèves sur leur tablette : le carnet de séance et le projet de course.</p><section class="panel"><h2>📓 Carnet de l'élève</h2>""")
sub("""function go(view, sub) {""", """function go(view, sub) {
    if (view === "projet" && sub === "eleve") {
        view = "carnetcfg";
        sub = "carnet";
    }""")
sub("""SECT.u1 = { ico: "👥", t: "Mes élèves", grp: true, tabs: [["eleves", "👥 Classes & élèves", "prep"], ["carnet", "📓 Carnet de l'élève", "carnetcfg"]] };""",
    """SECT.u1 = { ico: "👥", t: "Mes élèves", grp: true, tabs: [["eleves", "👥 Classes & élèves", "prep"], ["carnet", "📓 Carnet & projet de l'élève", "carnetcfg"]] };""")
sub("""tabs: [["pilotage", "📋 Pilotage & attendus", "projet"], ["contrats", "🎯 Contrats des élèves", "projet"], ["eleve", "🧒 Projet de l'élève", "projet"]], course: true };""",
    """tabs: [["pilotage", "📋 Pilotage & attendus", "projet"], ["contrats", "🎯 Contrats des élèves", "projet"]], course: true };""")
sub("""tabs: [["contrats", "🎯 Contrats des élèves"], ["eleve", "🧒 Projet de l'élève"]], course: true },""",
    """tabs: [["contrats", "🎯 Contrats des élèves"]], course: true },""")
sub("""["contrats", "🎯 Contrats des élèves", "projet"], ["eleve", "🧒 Projet de l'élève", "projet"], ["carnet", "📓 Carnet de l'élève", "carnetcfg"]]""",
    """["contrats", "🎯 Contrats des élèves", "projet"], ["carnet", "📓 Carnet & projet de l'élève", "carnetcfg"]]""")
sub("""["projet", "contrats", "🎯 Contrats des élèves", "Contrats par élève et forme du jour"], ["projet", "eleve", "🧒 Projet de l'élève", "Projet, estimation et stratégie"]],""",
    """["projet", "contrats", "🎯 Contrats des élèves", "Contrats par élève et forme du jour"]],""")
sub("""["carnetcfg", "carnet", "📓 Carnet de l'élève", "Questions du carnet de séance des tablettes élèves"]]""",
    """["carnetcfg", "carnet", "📓 Carnet & projet de l'élève", "Carnet de séance et projet de course demandés aux élèves"]]""")

sub('Version 8.4.1-alpha · ⓘ', 'Version 8.4.2-alpha · ⓘ')
sub('version: "8.4.1-alpha", date: "9 décembre 2026"', 'version: "8.4.2-alpha", date: "9 décembre 2026"')
open(p, "w", encoding="utf-8").write(s)
print("ok")
