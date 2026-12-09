#!/usr/bin/env python3
"""8.5.0-alpha · Lot S (Séquence), demandes du 9 décembre 9 h 03 :
- Fenêtre de séance réglable : Avant ouvert J−a jours, Pendant le jour J, Après jusqu'à J+b jours (tablette élève).
  Les saisies de l'élève sont rangées sous la date de la leçon (dayKey), transmise par le QR (ld, win).
- Contenus de séance par catégorie (Échauffement, Tests VMA, Jeux, Courses, Évaluation), choix puis réglage.
- Piliers : ceux sélectionnés dans Piliers & maîtrise, option « tous », lien pour paramétrer ou ajouter.
- « Ouvrir » remplacé par « Lancer la leçon du jour » (séance du jour).
- Fiches PDF : visionneuse interne avec bouton Fermer."""
import sys, re
p = sys.argv[1]
s = open(p, encoding="utf-8").read()

def sub(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:110])
    s = s.replace(a, b)

# ---------- Fenêtre de séance ----------
sub("""const seanceToday = () => !!(S.seance && todayKey(new Date(S.seance.at)) === todayKey());""",
"""/* 8.5 · Fenêtre de séance : Avant de J−a à J, Pendant le jour J, Après de J à J+b (réglée par l'enseignant dans la Séquence).
   Les anciens QR (sans date de leçon) gardent l'ancien fonctionnement : tout le jour du scan. */
function seanceDay() { return S.seance ? (S.seance.ld || todayKey(new Date(S.seance.at))) : null; }
function dDiff(a, b) { const f = k => { const q = String(k).split("-").map(Number); return Date.UTC(q[0], q[1] - 1, q[2]); }; return Math.round((f(a) - f(b)) / 864e5); }
function seanceWin() { const w = S.seance && S.seance.win; return { a: w ? Math.max(0, +w[0] || 0) : 0, b: w ? Math.max(0, +w[1] || 0) : 0 }; }
const seanceToday = () => !!(S.seance && seanceDay() === todayKey());
const seanceAvant = () => { if (!S.seance)
    return false; const d = dDiff(seanceDay(), todayKey()); return d >= 0 && d <= seanceWin().a; };
const seanceApres = () => { if (!S.seance)
    return false; const d = dDiff(todayKey(), seanceDay()); return d >= 0 && d <= seanceWin().b; };
const seanceOpen = () => seanceAvant() || seanceApres();
/* Date sous laquelle la tablette élève range les saisies de la leçon (enseignant : la date du jour) */
function dayKey() { return isEleve() && S.seance && S.seance.ld ? S.seance.ld : todayKey(); }
/* Fenêtre réglée par l'enseignant (jours avant / après) */
function CYW() { const cy = CY(); if (!cy.win || typeof cy.win !== "object")
    cy.win = { a: 3, b: 3 }; return cy.win; }
/* Séance transmise par le QR : celle du jour, sinon la prochaine dont l'Avant est ouvert, sinon la dernière dont l'Après est ouvert */
function qrLesson() {
    const plan = cyclePlan().filter(q => q.date), t = todayKey(), W = CYW();
    const today = plan.find(q => q.date === t);
    if (today)
        return today;
    const next = plan.filter(q => { const d = dDiff(q.date, t); return d > 0 && d <= W.a; }).sort((x, y) => x.date < y.date ? -1 : 1)[0];
    if (next)
        return next;
    return plan.filter(q => { const d = dDiff(t, q.date); return d > 0 && d <= W.b; }).sort((x, y) => x.date > y.date ? -1 : 1)[0] || null;
}""")

# QR de séance : date de leçon, fenêtre, programme et piliers de cette séance
sub("""sp: (cyclePlan().find(q => q.date === todayKey()) || {}).pil || null, sd: (() => { const q = cyclePlan().find(x => x.date === todayKey()); return q ? { t: q.title || "", it: q.items.map(id => noEmo(progLabel(id))) } : null; })()""",
    """sp: (qrLesson() || {}).pil || null, sd: (() => { const q = qrLesson(); return q ? { t: q.title || "", it: q.items.map(id => noEmo(progLabel(id))) } : null; })()""")
sub("""    return { k: "S", v: 1, sg: sugPacket(k), at: Date.now(),""", """    const ql = qrLesson();
    return { k: "S", v: 1, sg: sugPacket(k), at: Date.now(), ld: ql ? ql.date : todayKey(), win: [CYW().a, CYW().b],""")
# applySeance : conserver ld et win
m = re.search(r'    S\.seance = \{ at: p\.at, classId: k\.id, from: p\.from,', s)
assert m
sub("""    S.seance = { at: p.at, classId: k.id, from: p.from,""", """    S.seance = { at: p.at, ld: /^\\d{4}-\\d{2}-\\d{2}$/.test(p.ld || "") ? p.ld : null, win: Array.isArray(p.win) ? p.win.slice(0, 2) : null, classId: k.id, from: p.from,""")
# Saisies de la leçon : date de la leçon (tablette élève)
for fn, n in [("cnData", 1), ("stratHtml", 1), ("renderEpsApres", 1), ("obsData", 2), ("projPanel", 1), ("pjRec", 1), ("pjMissing", 1), ("renderPjEleve", 1), ("evalTrigger", 1), ("renderEvalEleve", 1), ("ctProj", 1), ("resultsPacket", 8)]:
    i = s.index("function " + fn + "(")
    j = s.index("\nfunction ", i + 10)
    seg = s[i:j]
    c = seg.count("todayKey()")
    assert c == n, (fn, c)
    s = s[:i] + seg.replace("todayKey()", "dayKey()") + s[j:]
sub("""            const ctx = (S.evalPend || { key: "libre" }).key, d = todayKey(), me = ui.evMe;""", """            const ctx = (S.evalPend || { key: "libre" }).key, d = dayKey(), me = ui.evMe;""")
# Ouverture des écrans selon le moment
sub("""    if (!(S.seance && S.seance.classId === cls().id && seanceToday()))
        S.seance = { at: Date.now(), classId: cls().id, from: "local" };""", """    if (!(S.seance && S.seance.classId === cls().id && seanceOpen()))
        S.seance = { at: Date.now(), classId: cls().id, from: "local" };""")
sub("""    const has = !!(S.seance && S.seance.classId === cls().id), today = has && seanceToday();""", """    const has = !!(S.seance && S.seance.classId === cls().id), today = has && seanceOpen();""")
sub("""    const has = epsHas(), today = has && seanceToday(), k = cls();""", """    const has = epsHas(), today = has && seanceOpen(), k = cls();""")
sub("""    ${today ? "" : `<div class="ep2-lock"><b>Saisie fermée.</b> Cette séance n'est pas celle d'aujourd'hui : tu peux la relire, mais plus saisir ni observer. Scanne le QR de la séance du jour.</div>`}""",
    """    ${today ? epsWinHtml() : `<div class="ep2-lock"><b>Saisie fermée.</b> Cette séance n'est plus ouverte : tu peux la relire, mais plus saisir ni observer. Scanne le QR de la nouvelle séance.</div>`}""")
sub("""function renderEpsEleve() {""", """/* Ouverture des chapitres selon la date de la leçon */
function epsWinHtml() {
    if (!S.seance || !S.seance.ld)
        return "";
    const D = seanceDay(), W = seanceWin(), fd = k => dateFr(k);
    const plus = (k, n) => { const q = k.split("-").map(Number), d = new Date(q[0], q[1] - 1, q[2] + n); return todayKey(d); };
    const st = (ok, t) => `<span class="chip ${ok ? "good" : ""}">${ok ? "● " : ""}${t}</span>`;
    return `<div class="ep2-win row" style="gap:6px;flex-wrap:wrap;margin:6px 0">${st(seanceAvant(), "Avant : " + (W.a ? "du " + fd(plus(D, -W.a)) + " au " + fd(D) : "le " + fd(D)))}${st(seanceToday(), "Pendant : le " + fd(D))}${st(seanceApres(), "Après : " + (W.b ? "du " + fd(D) + " au " + fd(plus(D, W.b)) : "le " + fd(D)))}</div>`;
}
function renderEpsEleve() {""")
sub("""    const me = epsMe(), P_ = epsPil(), C = elevePiliers(), q = me ? epsQ(me.id) : null, today = seanceToday();""",
    """    const me = epsMe(), P_ = epsPil(), C = elevePiliers(), q = me ? epsQ(me.id) : null, today = seanceAvant();""")
i = s.index("function renderEpsApres(")
j = s.index("\nfunction ", i + 10)
seg = s[i:j]
assert seg.count("today = seanceToday()") == 1
s = s[:i] + seg.replace("today = seanceToday()", "today = seanceApres()") + s[j:]
sub("""    if (liveRes && epsHas() && seanceToday())""", """    if (liveRes && epsHas() && seanceApres())""")
sub("""function tbEpsCourses() { if (!epsHas() || !seanceToday() || !pjOn())""", """function tbEpsCourses() { if (!epsHas() || !seanceOpen() || !pjOn())""")
sub("""    if (!isEleve() || !pjOn() || !seanceToday())""", """    if (!isEleve() || !pjOn() || !seanceAvant())""")
sub("""function evalPendBtn() { return isEleve() && S.evalPend && seanceToday() &&""", """function evalPendBtn() { return isEleve() && S.evalPend && seanceApres() &&""")
sub("""        case "pjPt": {
            if (!seanceToday())""", """        case "pjPt": {
            if (!seanceAvant())""")
sub("""        case "evSetC": {
            if (!seanceToday()) {""", """        case "evSetC": {
            if (!seanceApres()) {""")

# ---------- Séquence : réglage de la fenêtre, contenus par catégorie, piliers, lancer la leçon ----------
PROG = r'''
/* 8.5 · Contenus de séance par catégorie : on choisit la catégorie, puis l'élément ; le réglage se fait dans son menu */
const PG_CATS = [["warm", "🔥 Échauffement", "warm", ""], ["test", "⚡ Tests VMA", "vma", "cooper"], ["jeu", "🎲 Jeux", "exos", "frac"], ["course", "🏃 Courses", "prep", "courses"], ["eval", "📝 Évaluation", "piliers", "auto"]];
function pgCat(id) { return /^warm:/.test(id) ? "warm" : /^test:/.test(id) ? "test" : /^course:/.test(id) ? "course" : /^(auto|eval)$/.test(id) ? "eval" : "jeu"; }
function pgItemsOf(cat) { return progItems().filter(x => pgCat(x[0]) === cat); }
function progContentsHtml(p, i) {
    const op = ui.pgAdd && ui.pgAdd.i === i ? ui.pgAdd.cat : null;
    const sel = p.items.map(id => `<span class="pg-chip on">${esc(progLabel(id))} <button class="pg-x" data-action="pgItem" data-i="${i}" data-v="${esc(id)}" aria-label="Retirer">✕</button></span>`).join("");
    const C = PG_CATS.find(c => c[0] === op);
    const pick = C ? `<div class="pg-pick"><div class="row between"><b>${C[1]}</b><div class="row" style="gap:6px"><button class="btn small" data-action="go" data-view="${C[2]}"${C[3] ? ` data-sub="${C[3]}"` : ""}>⚙ Régler</button><button class="btn small ghost" data-action="pgAdd" data-i="${i}" data-c="">Fermer</button></div></div>
      <div class="prog-chips">${pgItemsOf(C[0]).map(([id, l]) => `<button class="pg-chip ${p.items.includes(id) ? "on" : ""}" data-action="pgItem" data-i="${i}" data-v="${esc(id)}">${esc(l)}</button>`).join("") || `<span class="hint">Aucun élément : créez-le avec « ⚙ Régler ».</span>`}</div></div>` : "";
    return `<div class="prog-chips">${sel || `<span class="hint">Aucun contenu.</span>`}</div>
    <div class="prog-chips" style="margin-top:6px">${PG_CATS.map(([c, l]) => `<button class="btn small ${op === c ? "primary" : ""}" data-action="pgAdd" data-i="${i}" data-c="${c}">＋ ${l}</button>`).join("")}</div>${pick}`;
}
function progPilHtml(p, i) {
    const on = ui.pgAllPil ? CY().piliers : pilOn(), extra = CY().piliers.filter(x => p.pil.includes(x.id) && !on.some(y => y.id === x.id));
    return `<div class="prog-chips">${on.concat(extra).map(pl => `<button class="pg-chip pil ${p.pil.includes(pl.id) ? "on" : ""}" data-action="pgPil" data-i="${i}" data-v="${pl.id}">${esc(pl.ico || "")} ${esc(pl.name)}</button>`).join("") || `<span class="hint">Aucun pilier sélectionné dans Piliers & maîtrise.</span>`}
      <button class="btn small ghost" data-action="pgAllPil">${ui.pgAllPil ? "Seulement les piliers retenus" : "Afficher tous les piliers"}</button><button class="btn small ghost" data-action="go" data-view="prep" data-sub="cycle">⚙ Paramétrer ou ajouter un pilier</button></div>`;
}
'''
sub("""function renderProg() {""", PROG + """function renderProg() {""")
sub("""    <div class="prog-sub">Contenus</div>
    <div class="prog-chips">${items.map(([id, l]) => `<button class="pg-chip ${p.items.includes(id) ? "on" : ""}" data-action="pgItem" data-i="${i}" data-v="${id}">${esc(l)}</button>`).join("")}</div>
    <div class="prog-sub">Piliers travaillés</div>
    <div class="prog-chips">${on.map(pl => `<button class="pg-chip pil ${p.pil.includes(pl.id) ? "on" : ""}" data-action="pgPil" data-i="${i}" data-v="${pl.id}">${esc(pl.ico || "")} ${esc(pl.name)}</button>`).join("")}</div>""",
    """    <div class="prog-sub">Contenus</div>
    ${progContentsHtml(p, i)}
    <div class="prog-sub">Piliers travaillés</div>
    ${progPilHtml(p, i)}""")
sub("""    ${p.items.length ? `<div class="row" style="margin-top:6px"><span class="hint">Ouvrir :</span>${p.items.map(id => `<button class="btn small" data-action="pgGo" data-v="${id}">▶ ${esc(progLabel(id).split(" · ")[0])}</button>`).join("")}</div>` : ""}""",
    """    ${p.date === today ? `<div class="row" style="margin-top:6px"><button class="btn primary" data-action="go" data-view="course">▶ Lancer la leçon du jour</button></div>` : ""}""")
sub("""  <section class="panel"><div class="row between"><h2>🗓️ Séquence · ${esc(CY().name)}</h2>""", """  <section class="panel"><div class="row between"><h2>🗓️ Séquence · ${esc(CY().name)}</h2>""")
a = s.index("""    <p class="hint">${plan.length} séance(s) (nombre réglé dans « Cycle & piliers »).""")
b = s.index("</p>", a) + 4
s = s[:a] + """    <p class="ck-sub">${plan.length} séance(s) (nombre réglé dans « Paramétrage du cycle »). Pour chaque séance : date, titre, contenus et piliers travaillés.</p>
    <div class="row" style="gap:8px;align-items:center;margin-top:6px"><b>Ouverture sur les tablettes élèves :</b>
      <label class="row" style="gap:4px">Avant dès J −<input type="number" min="0" max="14" data-cyw="a" value="${CYW().a}" style="width:60px"> jour(s)</label>
      <span>· Pendant le jour J ·</span>
      <label class="row" style="gap:4px">Après jusqu'à J +<input type="number" min="0" max="14" data-cyw="b" value="${CYW().b}" style="width:60px"> jour(s)</label></div>
    <p class="ck-sub">Le QR de séance porte la séance du jour, sinon la prochaine séance dont l'Avant est ouvert, sinon la dernière dont l'Après est encore ouvert.</p>""" + s[b:]
sub("""        case "pgGo":
            progGo(el.dataset.v);
            break;""", """        case "pgGo":
            progGo(el.dataset.v);
            break;
        case "pgAdd": {
            const c_ = el.dataset.c;
            ui.pgAdd = c_ ? { i: +el.dataset.i, cat: c_ } : null;
            const sy = scrollY;
            render();
            scrollTo(0, sy);
            break;
        }
        case "pgAllPil": {
            ui.pgAllPil = !ui.pgAllPil;
            const sy = scrollY;
            render();
            scrollTo(0, sy);
            break;
        }""")
sub("""    if (d.cttol) {""", """    if (d.cyw) {
        const v = parseNum(t.value);
        CYW()[d.cyw] = v == null || v < 0 ? 0 : Math.min(14, Math.round(v));
        persist();
        return;
    }
    if (d.cttol) {""")
sub("""/* 8.4 · PED-03 régularité */""", """/* 8.5 · séquence */
.pg-chip .pg-x{border:0;background:transparent;color:inherit;font:inherit;cursor:pointer;padding:0 0 0 4px}
.pg-pick{border:1px dashed var(--line);border-radius:12px;padding:8px;margin-top:6px;background:#F7FAFE}
#pdfView{position:fixed;inset:0;z-index:200;background:rgba(8,38,87,.92);display:flex;flex-direction:column}
#pdfView .pv-bar{display:flex;gap:8px;align-items:center;padding:calc(8px + env(safe-area-inset-top,0px)) 10px 8px;background:#082657;color:#fff}
#pdfView .pv-bar b{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
#pdfView iframe{flex:1;border:0;background:#fff;width:100%}
/* 8.4 · PED-03 régularité */""")

# ---------- Fiches PDF : visionneuse interne avec Fermer ----------
sub("""    if (!window.claude) {
        try {
            const blob = data instanceof Blob ? data : new Blob([data], { type: filename.endsWith(".json") ? "application/json" : "text/csv;charset=utf-8" });""",
    """    if (!window.claude && data instanceof Blob && /\\.pdf$/i.test(filename)) {
        pdfView(filename, data);
        return;
    }
    if (!window.claude) {
        try {
            const blob = data instanceof Blob ? data : new Blob([data], { type: filename.endsWith(".json") ? "application/json" : "text/csv;charset=utf-8" });""")
sub("""async function download(filename, data) {""", """/* 8.5 · Fiches PDF affichées dans l'application, avec un bouton Fermer toujours visible (pas de page sans retour sur iPad) */
function pdfViewClose() { const v = $("#pdfView"); if (v) {
    const u = v.dataset.url;
    v.remove();
    if (u)
        setTimeout(() => URL.revokeObjectURL(u), 1000);
} }
function pdfView(filename, blob) {
    pdfViewClose();
    const url = URL.createObjectURL(blob), v = document.createElement("div");
    v.id = "pdfView";
    v.dataset.url = url;
    v.setAttribute("role", "dialog");
    v.setAttribute("aria-label", "Fiche " + filename);
    v.innerHTML = `<div class="pv-bar"><button class="btn" data-action="pdfClose">✕ Fermer</button><b>📄 ${esc(filename)}</b><a class="btn orange" href="${url}" download="${esc(filename)}">📥 Enregistrer</a></div><iframe src="${url}" title="${esc(filename)}"></iframe>`;
    document.body.appendChild(v);
}
document.addEventListener("keydown", e => { if (e.key === "Escape" && $("#pdfView"))
    pdfViewClose(); });
async function download(filename, data) {""")
sub("""        case "ckTab":""", """        case "pdfClose":
            pdfViewClose();
            break;
        case "ckTab":""")

open(p, "w", encoding="utf-8").write(s)
print("ok")
