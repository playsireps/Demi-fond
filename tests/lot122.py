# 8.8.2 · Chasubles selon la VMA ; couleur d'équipe en un clic ; attendus de la leçon du jour et équivalents du projet dans le tableau élèves
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)

# ---------- 1. Chasubles ----------
sub('''const TEAM_HUES = [["roug", "#e03131"],''','''/* 8.8.2 · Couleur de chasuble selon la VMA (tableau de l'équipe EPS) : 8-8,5 blanc, 9-9,5 rouge, 10-10,5 bleu ciel, 11-11,5 jaune fluo,
   12-12,5 vert clair, 13-13,5 bleu, 14-14,5 noir, 15-15,5 vert foncé, 16-16,5 jaune foncé, 17-17,5 orange, 18-18,5 rose, 19-19,5 violet */
const CHASUBLES = [[0, "Blanc", "#e9ecef"], [9, "Rouge", "#e03131"], [10, "Bleu ciel", "#4dabf7"], [11, "Jaune fluo", "#e6f520"], [12, "Vert clair", "#82e05a"], [13, "Bleu", "#1c5fd6"], [14, "Noir", "#212529"], [15, "Vert foncé", "#2b8a3e"], [16, "Jaune foncé", "#e0a800"], [17, "Orange", "#f76707"], [18, "Rose", "#f06595"], [19, "Violet", "#7048e8"]];
function chasubleOf(vma) { if (!(vma > 0))
    return null; let r = CHASUBLES[0]; CHASUBLES.forEach(c => { if (vma >= c[0])
    r = c; }); return r; }
const TEAM_HUES = [["bleu ciel", "#4dabf7"], ["vert clair", "#82e05a"], ["vert fonce", "#2b8a3e"], ["jaune fluo", "#e6f520"], ["jaune fonce", "#e0a800"], ["roug", "#e03131"],''')
sub('''function teamColor(name) {
    const n = (name || "").toLowerCase().normalize("NFD").replace(/[\\u0300-\\u036f]/g, "");
    if (!n)
        return "#1d3f73";''','''function teamColor(name) {
    const n = (name || "").toLowerCase().normalize("NFD").replace(/[\\u0300-\\u036f]/g, "");
    if (!n)
        return "#1d3f73";
    const k_ = typeof cls === "function" && cls(), tc = k_ && k_.teamCol && k_.teamCol[teamKey(name)];
    if (tc)
        return tc;''')
sub('''const GROUP_MODES = [["hetero", "⚖️ Équipes équilibrées (VMA)"],''','''const GROUP_MODES = [["chasuble", "🎽 Chasubles selon la VMA"], ["hetero", "⚖️ Équipes équilibrées (VMA)"],''')
sub('''    const m = ui.gMode || "hetero", pil = pilOn(), nm = ui.teamNames || "Rouge, Bleu, Vert, Jaune, Violet, Orange"''','''    const m = ui.gMode || "chasuble", pil = pilOn(), nm = ui.teamNames || "Rouge, Bleu, Vert, Jaune, Violet, Orange"''')
sub('''    <p class="hint" style="margin-top:6px">${{ hetero:''','''    <p class="hint" style="margin-top:6px">${{ chasuble: "Chaque élève reçoit la couleur de chasuble de sa VMA : 8 à 8,5 blanc · 9 rouge · 10 bleu ciel · 11 jaune fluo · 12 vert clair · 13 bleu · 14 noir · 15 vert foncé · 16 jaune foncé · 17 orange · 18 rose · 19 violet (km/h). Touchez la pastille d'une équipe pour changer sa couleur.", hetero:''')
sub('''      ${m !== "besoin" && m !== "libre" ? `<label class="f" for="nTeams"''','''      ${m !== "besoin" && m !== "libre" && m !== "chasuble" ? `<label class="f" for="nTeams"''')
sub('''      <label class="f" for="teamNames" style="flex:2 1 260px">''','''      ${m === "chasuble" ? `<input type="hidden" id="teamNames" value="${esc(nm)}">` : `<label class="f" for="teamNames" style="flex:2 1 260px">''')
sub('''<input type="text" id="teamNames" value="${esc(nm)}"></label></div>''','''<input type="text" id="teamNames" value="${esc(nm)}"></label>`}</div>''')
sub('''    const m = ui.gMode || "hetero", nEl = $("#nTeams")''','''    const m = ui.gMode || "chasuble", nEl = $("#nTeams")''')
sub('''    if (m === "hetero")
        byV.forEach((s, i) => {''','''    if (m === "chasuble")
        R.forEach(s => { const c = chasubleOf(s.vma); s.equipe = c ? c[1] : ""; });
    else if (m === "hetero")
        byV.forEach((s, i) => {''')
# pastille de couleur cliquable sur chaque équipe
sub('''<div class="dnd-h"><b>${esc(lbl)}</b>''','''<div class="dnd-h">${key ? `<button class="tc-dot" data-action="tcOpen" data-team="${esc(lbl)}" style="background:${teamColor(lbl)}" title="Changer la couleur de l'équipe" aria-label="Changer la couleur de ${esc(lbl)}"></button>` : ""}<b>${esc(lbl)}</b>''')
sub('''    return `<div class="dnd-board">${cols.map(''','''    const pal = ui.tcOpen && cols.some(c => teamKey(c) === teamKey(ui.tcOpen)) ? `<div class="tc-pal" role="group" aria-label="Couleur de ${esc(ui.tcOpen)}"><b>🎽 ${esc(ui.tcOpen)} :</b>${CHASUBLES.map(c => `<button class="tc-sw" data-action="tcSet" data-team="${esc(ui.tcOpen)}" data-v="${c[1]}" style="background:${c[2]};color:${inkOn(c[2])}">${c[1]}</button>`).join("")}<button class="btn small ghost" data-action="tcOpen" data-team="">Fermer</button></div>` : "";
    return pal + `<div class="dnd-board">${cols.map(''')
sub('''        case "makeTeams":''','''        case "tcOpen":
            ui.tcOpen = el.dataset.team || null;
            render();
            break;
        case "tcSet": {
            const old = el.dataset.team, ok_ = teamKey(old), C_ = CHASUBLES.find(c => c[1] === el.dataset.v), k_ = cls();
            if (!C_)
                break;
            const isCol = TEAM_HUES.some(([h]) => old.toLowerCase().normalize("NFD").replace(/[\\u0300-\\u036f]/g, "").includes(h)) || CHASUBLES.some(c => teamKey(c[1]) === ok_);
            k_.teamCol = k_.teamCol || {};
            if (isCol) {
                k_.students.forEach(x => { if (teamKey(x.equipe) === ok_)
                    x.equipe = C_[1]; });
                delete k_.teamCol[ok_];
                ui.gCols = (ui.gCols || []).map(c => teamKey(c) === ok_ ? C_[1] : c);
            }
            else
                k_.teamCol[ok_] = C_[2];
            ui.tcOpen = null;
            persist();
            render();
            toast(isCol ? `Équipe « ${old} » → ${C_[1]}` : `Couleur ${C_[1]} pour « ${old} »`);
            break;
        }
        case "makeTeams":''')
sub('''.pj-ser{''','''.tc-dot{width:26px;height:26px;min-width:26px;min-height:26px;border-radius:50%;border:2px solid #fff;box-shadow:0 0 0 2px var(--line);padding:0;margin-right:6px;cursor:pointer;vertical-align:middle}
.tc-pal{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin:8px 0;padding:8px;border:2px solid var(--line);border-radius:12px;background:var(--surface-2)}.tc-sw{border:2px solid rgba(0,0,0,.25);border-radius:10px;padding:6px 10px;font-weight:800;min-height:40px;cursor:pointer}
.pj-ser{''')

# ---------- 2. Tableau élèves : attendus de la leçon du jour, équivalents du projet ----------
sub('''function ctEquiv(s, pct) {
    if (pct == null || !s.vma)
        return "";''','''function ctEquiv(s, pct) {
    if (pct == null || !s.vma)
        return "";
    if (isBal()) {
        const t = +course().balT || 60, m = s.vma * pct / 100 / 3.6 * t;
        return `≈ ${Math.round(m / 5) * 5} m en ${t === 60 ? "1 min" : durLabel(t)} (${fp(roundPl(m / S.settings.plotDist))} plots), à chaque signal`;
    }''')
sub('''function ctCellsHtml(s) {''','''/* Courses de la leçon du jour (séance partagée), sinon toutes les courses */
function lessonCourses() { const q = typeof qrLesson === "function" ? qrLesson() : null, C = S.settings.courses, L = q ? q.items.map(id => /^course:/.test(id) ? C.find(c => "course:" + c.id === id) : null).filter(Boolean) : []; return L.length ? L : C; }
function withCourse(cid, fn) { const c0 = S.currentCourseId; S.currentCourseId = cid; try {
    return fn();
}
finally {
    S.currentCourseId = c0;
} }
function attLessonHtml(s) {
    return lessonCourses().map(c => withCourse(c.id, () => { const L = P().map((_, i) => ctAtt(s, i)), lo = Math.min.apply(null, L.map(a => a.min)), hi = Math.max.apply(null, L.map(a => a.max)), same = L.every(a => a.min === L[0].min && a.max === L[0].max);
        return `<span class="${c.id === S.currentCourseId ? "att-cur" : ""}" title="${esc(c.name)}">${esc(c.name.replace(/^Course\\s*/i, "C"))} ${same ? ctFmtR(L[0]) : L.map(a => a.min === a.max ? fmt(a.min, 0) : fmt(a.min, 0) + "-" + fmt(a.max, 0)).join("·") + " %"}</span>`; })).join(" ");
}
function ctCellsHtml(s) {''')
sub('''placeholder="${a0 && a0.min != null ? ctFmtR(a0).replace(" %", "") + " (" + a0.src + ")" : ""}" style="width:110px" aria-label="Attendu en % de VMA pour ${esc(s.prenom)}"></td>''','''placeholder="${a0 && a0.min != null ? ctFmtR(a0).replace(" %", "") + " (" + a0.src + ")" : ""}" style="width:110px" aria-label="Attendu en % de VMA pour ${esc(s.prenom)}, ${esc(course().name)}"><small class="hint att-les" style="display:block">${attLessonHtml(s)}</small></td>''')
sub('''<th title="Ce que vous demandez, en % de VMA">🎯 Attendu<br><small>% VMA</small></th><th title="Ce que l'élève choisit, pour toute la course">📝 Projet élève<br><small>% VMA · toute la course</small></th>''','''<th title="Ce que vous demandez, en % de VMA ; dessous, les attendus des courses de la leçon du jour">🎯 Attendu<br><small>% VMA · courses de la leçon</small></th><th title="Ce que l'élève choisit, pour toute la course">📝 Projet élève<br><small>% VMA → ${isBal() ? "distance par signal" : isDist() ? "temps" : "plots"}</small></th>''')
sub('''      <span class="hint">${imposed() ? "Contrat imposé : chacun court à l'attendu." : "Attendu = ce que vous demandez (% VMA, ex. 85 ou 80-90). Projet = ce que l'élève choisit, pour toute la course. Forme du jour = cibles à −10 %."}</span>''','''      <span class="hint">${imposed() ? "Contrat imposé : chacun court à l'attendu." : `Attendu = ce que vous demandez (% VMA, ex. 85 ou 80-90) ; dessous, les % des courses de la leçon du jour. Projet = ce que l'élève choisit pour toute la course, converti en ${isBal() ? "distance attendue à chaque signal (passage de balise)" : isDist() ? "temps attendu (distance fixe)" : "nombre de plots (durée fixe)"}. Forme du jour = cibles à −10 %.`}</span>''')
sub('''.pj-ser{''','''.att-les span{white-space:nowrap;margin-right:6px}.att-les .att-cur{font-weight:800;color:var(--ink)}
.pj-ser{''')

sub('''        return P().map(q => q.dist ? mmss(q.dist / (s.vma * pct / 100 / 3.6)) : "–").join(" · ");''','''        return P().map(q => q.dist ? `${q.dist} m en ${mmss(q.dist / (s.vma * pct / 100 / 3.6))}` : "–").join(" · ");''')
sub('Version 8.8.1-alpha · ⓘ','Version 8.8.2-alpha · ⓘ')
sub('version: "8.8.1-alpha", date: "10 décembre 2026"','version: "8.8.2-alpha", date: "10 décembre 2026"')
open(p,'w',encoding='utf-8').write(s); print('ok')
