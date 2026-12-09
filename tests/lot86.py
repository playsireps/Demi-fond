#!/usr/bin/env python3
"""Lot 8.3.0-alpha · PED-02 Chronométrage intelligent des passages.
Courses en temps : chaque appui Plot / Soucoupe / Tour ajoute un événement horodaté dans race().ev[élève] :
  [série, t_individuel (s, depuis le départ de la série), distance (m), type p|h|l|m, annulé 0|1|2, E (chrono général), horodatage, id du départ, drapeau, heure d'annulation]
  Le compteur (counts) reste la référence du comptage et des points ; le journal sert aux temps de passage.
Courses à distance : les tours étaient déjà horodatés (lapMarks / times[].laps) ; ils sont exploités de la même façon.
Aucun temps n'est reconstitué : un passage saisi sans chrono, hors série ou pendant une pause n'a pas de temps ;
deux appuis trop rapprochés (vitesse impossible) sont fusionnés avec le segment suivant (distance cumulée, temps mesurés)."""
import sys
p = sys.argv[1]
s = open(p, encoding="utf-8").read()

def sub(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:100])
    s = s.replace(a, b)

sub("</style>\n</head>", """
/* 8.3 · PED-02 passages */
.st-psg{display:block;font-size:12px;font-weight:800;line-height:1.25;opacity:.95;white-space:normal}
.st-psg .tr{font-size:14px}
.psg-t td,.psg-t th{white-space:nowrap}
.psg-t tr.fx td{color:#8A4B00}
.psg-t tr.nt td{color:#5F5E5A;font-style:italic}
.psg-who{display:flex;flex-wrap:wrap;gap:6px}
body.hc .psg-t tr.fx td,body.hc .psg-t tr.nt td{color:#fff}
</style>
</head>""")

# ---------- Structures ----------
sub("""function newRace() { return { counts: {}, targets: {}, plotTargets: {}, timeTargets: {}, times: {}, offsets: {}, lapMarks: {}, manual: {},""",
    """function newRace() { return { ev: {}, counts: {}, targets: {}, plotTargets: {}, timeTargets: {}, times: {}, offsets: {}, lapMarks: {}, manual: {},""")
# Effacer la course / nouvelle séance : les attendus, validations et projets initiaux (PED-01) sont gardés comme les contrats
sub("""const r = race(); const n = newRace(); n.targets = r.targets; n.plotTargets = r.plotTargets; cls().races[course().id] = n;""",
    """const r = race(); const n = newRace(); n.targets = r.targets; n.plotTargets = r.plotTargets; n.att = r.att; n.cv = r.cv; n.pinit = r.pinit; cls().races[course().id] = n;""")
sub("""Object.entries(old).forEach(([k, r]) => { const n = newRace(); n.targets = r.targets; n.plotTargets = r.plotTargets; nr[k] = n; });""",
    """Object.entries(old).forEach(([k, r]) => { const n = newRace(); n.targets = r.targets; n.plotTargets = r.plotTargets; n.att = r.att; n.cv = r.cv; n.pinit = r.pinit; nr[k] = n; });""")
# Identifiant du départ : un passage d'un départ précédent (chrono remis à zéro) n'est jamais mélangé
sub("""function launch(ts) {
    const c = race().chrono;
    c.acc = 0;
    c.startedAt = ts;""", """function launch(ts) {
    const c = race().chrono;
    c.acc = 0;
    c.startedAt = ts;
    race().evRun = ts;""")

CORE = r'''
/* ===================== 8.3 · PED-02 Journal des passages ===================== */
function evOf(sid, r) { r = r || race(); if (!r.ev || typeof r.ev !== "object")
    r.ev = {}; return r.ev[sid] = r.ev[sid] || []; }
function perStart(p) { const sg = segments(); let acc = 0; for (let i = 0; i < sg.length; i++) {
    if (sg[i].type === "run" && sg[i].p === p)
        return acc;
    acc += sg[i].dur;
} return null; }
const r2 = x => Math.round(x * 100) / 100;
/* Enregistre l'appui (appelé par addPlot, courses en temps). Coût constant, aucun rendu supplémentaire. */
function evRecord(sid, p, delta) {
    if (isDist())
        return null;
    const r = race(), c = r.chrono, d = r2(Math.abs(delta) * S.settings.plotDist), L = evOf(sid, r), w = Date.now();
    if (delta > 0) {
        let t = null, E = null, fl = "";
        if (c.status === "idle" || c.status === "done")
            fl = c.status === "idle" ? "idle" : "fin";
        else {
            E = elapsed();
            const st = perStart(p), dur = (P()[p] || {}).dur || 0;
            if (st == null)
                fl = "hors";
            else {
                t = E - st;
                if (c.status === "paused")
                    fl = "pause";
                else if (t < 0 || t > dur + 2)
                    fl = "hors";
            }
        }
        L.push([p, t == null ? null : r2(t), d, delta === 0.5 ? "h" : delta === 1 ? "p" : "l", 0, E == null ? null : r2(E), w, r.evRun || 0, fl, null]);
        return { add: L.length - 1 };
    }
    let i = -1;
    for (let j = L.length - 1; j >= 0; j--)
        if (L[j][0] === p && !L[j][4]) {
            if (i < 0)
                i = j;
            if (L[j][2] === d) {
                i = j;
                break;
            }
        }
    if (i >= 0) {
        L[i][4] = 1;
        L[i][9] = w;
    }
    return { cancel: i };
}
/* Vitesse maximale plausible (km/h) : au-delà, deux appuis sont trop rapprochés (double appui ou rattrapage) */
const psgVmax = s => s && s.vma ? Math.max(s.vma * 1.6, 12) : 30;
function psgRef(s, p) {
    let pj = null, at = null;
    try { const cv = ctRace().cv[s.id], q = ctProj(s, p); pj = cv && cv.st === "valide" && Array.isArray(cv.v) && cv.v[p] != null ? cv.v[p] : q ? q.v : null; const A = ctAtt(s, p); at = A ? (A.min + A.max) / 2 : null; }
    catch (e) { }
    return { pj, at };
}
/* Points chronométrés d'une série : [{d: distance cumulée, t: temps individuel, ...}] puis segments.
   Courses en temps : journal ; courses à distance : tours horodatés existants. */
function psgRows(s, p) {
    const r = race(), rows = [];
    if (isDist()) {
        const c = course(), per = c.periods[p], tm = timesOf(s.id)[p], tl = S.settings.trackLen || 400;
        let pts = [];
        if (tm && tm.laps && tm.laps.length)
            pts = tm.laps.map((t, i, a) => ({ d: i < a.length - 1 ? (i + 1) * tl : per.dist, t, k: i < a.length - 1 ? "l" : "a" }));
        else if (tm && tm.t != null)
            pts = [{ d: per.dist, t: tm.t, k: "a" }];
        else {
            const st = r.chrono.status !== "idle" ? distState(s.id, elapsed()) : null, marks = (r.lapMarks || {})[s.id + ":" + p] || [];
            if (st && st.k === p && st.start != null && isFinite(st.start))
                pts = marks.map((E, i) => ({ d: (i + 1) * tl, t: r2(E - st.start), k: "l" }));
        }
        pts.forEach((q, i) => rows.push({ n: i + 1, dd0: q.d - (i ? pts[i - 1].d : 0), cum: q.d, t: q.t, k: q.k, fl: "" }));
    }
    else {
        const L = ((r.ev || {})[s.id] || []).filter(e => e[0] === p && !e[4]), run = r.evRun || 0;
        let cum = 0;
        L.forEach((e, i) => { cum = r2(cum + e[2]); const ok = e[1] != null && !e[8] && (!run || e[7] === run);
            rows.push({ n: i + 1, dd0: e[2], cum, t: ok ? e[1] : null, k: e[3], fl: e[8] || (ok ? "" : e[1] != null && run && e[7] !== run ? "ancien" : "notime") }); });
    }
    const vmax = psgVmax(s), ref = psgRef(s, p);
    const refV = s.vma && (ref.pj != null || ref.at != null) ? s.vma * (ref.pj != null ? ref.pj : ref.at) / 100 : null;
    let pT = 0, pD = 0, last = null, lT = 0, lD = 0, sumV = 0, nV = 0;
    const setSeg = (q, t0, d0) => {
        const dt = r2(q.t - t0), dd = r2(q.cum - d0), v = dd / dt * 3.6;
        q.dt = dt;
        q.dd = dd;
        q.v = v;
        q.pct = s.vma ? v / s.vma * 100 : null;
        q.merged = dd > q.dd0 + 0.01;
        q.gPj = s.vma && ref.pj != null ? r2(q.t - q.cum / (s.vma * ref.pj / 100 / 3.6)) : null;
        q.gAt = s.vma && ref.at != null ? r2(q.t - q.cum / (s.vma * ref.at / 100 / 3.6)) : null;
        q.sPj = s.vma && ref.pj != null ? r2(dt - dd / (s.vma * ref.pj / 100 / 3.6)) : null;
        q.sAt = s.vma && ref.at != null ? r2(dt - dd / (s.vma * ref.at / 100 / 3.6)) : null;
        q.fx = s.vma && q.pct != null && q.pct < 45 ? "lent" : "";
    };
    const clr = q => { ["dt", "dd", "v", "pct", "gPj", "gAt", "sPj", "sAt"].forEach(k => { q[k] = null; }); q.merged = false; };
    rows.forEach(q => {
        if (q.t == null)
            return;
        const dt = r2(q.t - pT), dd = r2(q.cum - pD), v = dt > 0 ? dd / dt * 3.6 : Infinity;
        if (v <= vmax) {
            setSeg(q, pT, pD);
            last = q;
            lT = pT;
            lD = pD;
            sumV += q.v;
            nV++;
            pT = q.t;
            pD = q.cum;
            return;
        }
        /* Appui trop rapproché : rattrapage (le plot a été passé avant) ou double appui (plot en trop) ? */
        const base = nV ? sumV / nV : refV, dtE = last ? r2(q.t - lT) : 0, vE = last && dtE > 0 ? r2(q.cum - lD) / dtE * 3.6 : Infinity;
        if (last && vE <= vmax && (base == null || vE <= base * 1.35)) {
            sumV -= last.v;
            clr(last);
            last.fx = "fusion";
            setSeg(q, lT, lD);
            q.fx = "rattrapage";
            sumV += q.v;
            last = q;
            pT = q.t;
            pD = q.cum;
        }
        else {
            q.fx = "double";
            pD = q.cum;
        }
    });
    return rows;
}
/* Cohérence compteur / journal (courses en temps) : distance comptée sans passage enregistré */
function psgGap(s, p) {
    if (isDist())
        return 0;
    const L = ((race().ev || {})[s.id] || []).filter(e => e[0] === p && !e[4]);
    return r2((countsOf(s.id)[p] || 0) * S.settings.plotDist - L.reduce((a, e) => a + e[2], 0));
}
function psgCount(s) { let n = 0; P().forEach((_, p) => { psgRows(s, p).forEach(q => { if (q.dt != null)
    n++; }); }); return n; }
const fs1 = x => x == null ? "—" : fmt(x, 1) + " s";
const fsg = x => x == null ? "—" : (x > 0 ? "+" : x < 0 ? "−" : "±") + fmt(Math.abs(x), 1) + " s";
/* Affichage en direct sur la tuile : essentiel (rien de plus), intermédiaire, expert */
function cMode() { return ["ess", "int", "exp"].includes(S.settings.cmode) ? S.settings.cmode : "ess"; }
function psgTile(s, p) {
    const m = cMode();
    if (m === "ess")
        return "";
    let rows;
    try { rows = psgRows(s, p); }
    catch (e) { return ""; }
    const seg = rows.filter(q => q.dt != null), last = seg[seg.length - 1], lastAny = rows[rows.length - 1];
    if (!last)
        return lastAny && lastAny.fx === "double" ? `<span class="st-psg">⚠ double appui ?</span>` : `<span class="st-psg">⏱ —</span>`;
    const ref = psgRef(s, p), D = isDist() ? (S.settings.trackLen || 400) : S.settings.plotDist;
    const cible = s.vma && ref.pj != null ? D / (s.vma * ref.pj / 100 / 3.6) : null, cAt = s.vma && ref.at != null ? D / (s.vma * ref.at / 100 / 3.6) : null;
    const warn = lastAny && lastAny.fx === "double" ? " ⚠ double appui ?" : "";
    if (m === "int")
        return `<span class="st-psg">⏱ ${fmt(last.dt, 1)} s${last.merged ? "*" : ""}${cible != null ? ` · projet ${fmt(cible, 1)}` : ""}${cAt != null && Math.abs((cAt || 0) - (cible || 0)) > 0.05 ? ` · attendu ${fmt(cAt, 1)}` : ""}${last.sPj != null ? ` · ${fsg(last.sPj)}` : ""}${warn}</span>`;
    const prev = seg.slice(0, -1), avg = prev.length ? prev.reduce((a, q) => a + q.v, 0) / prev.length : null;
    const tr = avg == null ? "" : last.v > avg * 1.03 ? "↗" : last.v < avg * 0.97 ? "↘" : "→";
    return `<span class="st-psg"><span class="tr" title="Évolution de l'allure">${tr}</span> ${seg.slice(-3).map(q => fmt(q.dt, 1)).join(" · ")} s · ${fmt(last.v, 1)} km/h${last.pct != null ? " · " + Math.round(last.pct) + " %" : ""}${last.sPj != null ? ` · proj. ${fsg(last.sPj)}` : ""}${last.sAt != null ? ` · att. ${fsg(last.sAt)}` : ""}${warn}</span>`;
}
function cmodeBar() {
    return `<div class="seg" role="group" aria-label="Affichage des temps de passage"><button data-action="cmode" data-v="ess" aria-pressed="${cMode() === "ess"}" title="Nom, compteur, gros bouton, annulation">Essentiel</button><button data-action="cmode" data-v="int" aria-pressed="${cMode() === "int"}" title="Dernier temps de passage, temps cible du projet et de l'attendu, écart">Intermédiaire</button><button data-action="cmode" data-v="exp" aria-pressed="${cMode() === "exp"}" title="Derniers passages, vitesse, % VMA, écarts, évolution de l'allure">Expert</button></div>`;
}
/* Après la course : tous les passages d'un élève */
function renderPassages() {
    const list = sortStudents(cls().students.filter(s => s.runs !== false), "nom"), withP = list.filter(s => P().some((_, p) => psgRows(s, p).length));
    const sel = list.find(s => s.id === ui.psgSid) || withP[0] || list[0];
    const L = sel ? P().map((per, p) => {
        const rows = psgRows(sel, p), gap = psgGap(sel, p), ref = psgRef(sel, p), nT = rows.filter(q => q.dt != null).length;
        const lab = isDist() ? `F${p + 1} · ${per.dist} m` : `S${p + 1} · ${durLabel(per.dur)}`;
        if (!rows.length)
            return `<h3>${lab}</h3><p class="ck-sub">${gap > 0 ? `${fmt(gap, 0)} m comptés sans passage enregistré (saisie sans chrono, correction ou saisies reçues d'une tablette élève) : temps de passage non mesurables.` : "Aucun passage."}</p>`;
        return `<h3>${lab}</h3>
      <p class="ck-sub">${nT} segment(s) chronométré(s) sur ${rows.length} passage(s) · projet ${ref.pj != null ? fmt(ref.pj, 0) + " %" : "—"} · attendu ${ref.at != null ? fmt(ref.at, 0) + " %" : "—"}${gap > 0 ? ` · <b>${fmt(gap, 0)} m comptés sans passage enregistré</b>` : gap < 0 ? ` · <b>le compteur est inférieur au journal de ${fmt(-gap, 0)} m (correction du compteur)</b>` : ""}</p>
      <div class="tablewrap"><table class="psg-t"><thead><tr><th>Passage</th><th class="r">Distance</th><th class="r">Temps cumulé</th><th class="r">Temps intermédiaire</th><th class="r">Vitesse</th><th class="r">% VMA</th><th class="r">Écart au projet</th><th class="r">Écart à l'attendu</th><th>Remarque</th>${isDist() ? "" : "<th></th>"}</tr></thead><tbody>
      ${rows.map((q, i) => { const note = q.fx === "double" ? "double appui probable : distance exclue des temps (annulez-le si besoin)" : q.fx === "rattrapage" ? `rattrapage : segment de ${fmt(q.dd, 0)} m depuis le passage chronométré précédent` : q.fx === "fusion" ? "temps fusionné avec le passage suivant (rattrapage)" : q.fx === "lent" ? "très lent : passage oublié ?" : q.fl === "idle" ? "saisi chrono arrêté : sans temps" : q.fl === "fin" ? "saisi après la course : sans temps" : q.fl === "pause" ? "saisi pendant une pause : sans temps" : q.fl === "hors" ? "saisi hors de la série : sans temps" : q.fl === "ancien" ? "départ précédent : sans temps" : q.k === "m" ? "passage oublié ajouté : sans temps" : q.merged ? `segment de ${fmt(q.dd, 0)} m (passages fusionnés)` : "";
            return `<tr class="${q.t == null ? "nt" : q.fx && q.fx !== "rattrapage" ? "fx" : ""}"><td>${q.n}${q.k === "h" ? " ½" : q.k === "l" ? " (tour)" : q.k === "a" ? " (arrivée)" : ""}</td><td class="r">${fmt(q.cum, 0)} m</td><td class="r">${q.t != null ? fmtT(q.t, false) : "—"}</td><td class="r">${q.dt != null ? fs1(q.dt) : "—"}</td><td class="r">${q.v != null ? fmt(q.v, 1) + " km/h" : "—"}</td><td class="r">${q.pct != null ? Math.round(q.pct) + " %" : "—"}</td><td class="r">${fsg(q.gPj)}</td><td class="r">${fsg(q.gAt)}</td><td>${note}</td>${isDist() ? "" : `<td><button class="btn small ghost" data-action="psgMiss" data-sid="${sel.id}" data-p="${p}" data-i="${i}" title="Ajouter un passage oublié après celui-ci (sans temps)">＋ oublié</button><button class="btn small ghost" data-action="psgDel" data-sid="${sel.id}" data-p="${p}" data-i="${i}" title="Annuler ce passage">✕</button></td>`}</tr>`; }).join("")}
      </tbody></table></div>`;
    }).join("") : "";
    $("#main").innerHTML = sectHeader() + `<section class="panel">
    <div class="row between"><h2>⏱ Temps de passage · ${esc(course().name)}</h2></div>
    <p class="ck-sub">Chaque appui sur Plot, Soucoupe ou Tour est horodaté automatiquement (temps individuel depuis le départ de la série ou depuis le départ individuel). Chronométrage manuel : compter environ ± 0,3 s par appui. Les vitesses sont des moyennes par segment, pas des vitesses instantanées. Un passage sans temps fiable n'est jamais reconstitué.</p>
    <div class="psg-who">${list.map(s => { const n = psgCount(s); return `<button class="btn small ${sel && s.id === sel.id ? "primary" : ""}" data-action="psgSel" data-sid="${s.id}">${esc(s.prenom)} ${esc((s.nom || "")[0] || "")}.${n ? ` · ${n}` : ""}</button>`; }).join("")}</div>
  </section>
  ${sel ? `<section class="panel"><h2>${esc(sel.prenom)} ${esc(sel.nom)}${sel.vma ? ` · VMA ${fmt(sel.vma)}` : " · VMA ?"}</h2>${L}</section>` : ""}`;
}
/* Instantané archivé, compact : une chaîne par série, un jeton par passage actif :
   temps individuel en dixièmes de seconde (« - » sans temps) + type (p plot, h soucoupe, l tour, a arrivée, m oublié)
   + éventuellement « ! » et un code de remarque (d double appui, r rattrapage, f fusion, s lent, i chrono arrêté, n après la course, z pause, o hors série, x ancien départ, t sans temps).
   Distances déduites des réglages archivés (plots, piste). Ex. : « 350p 700p 1050p ». */
const PSG_FL = { double: "d", rattrapage: "r", fusion: "f", lent: "s", idle: "i", fin: "n", pause: "z", hors: "o", ancien: "x", notime: "t" };
function psgSnap(s) {
    try {
        return P().map((_, p) => psgRows(s, p).map(q => { const f = q.fx || q.fl || ""; return (q.t == null ? "-" : String(Math.round(q.t * 10))) + q.k + (f && PSG_FL[f] ? "!" + PSG_FL[f] : ""); }).join(" "));
    }
    catch (e) {
        return null;
    }
}
/* Nombre de passages chronométrés d'un résultat archivé (absent pour les courses archivées avant 8.3) */
function psgArchCount(r) { return Array.isArray(r.psg) ? r.psg.reduce((n, x) => n + String(x || "").split(" ").filter(t => t && t[0] !== "-").length, 0) : 0; }
'''
sub("""/* ===================== 8.1 · Cockpit « Ma leçon du jour » ===================== */""", CORE + """/* ===================== 8.1 · Cockpit « Ma leçon du jour » ===================== */""")

# ---------- Enregistrement à chaque appui ----------
sub("""    a[p] = nv;
    ui.undo.push({ sid, p, delta });""", """    const eff = nv - a[p];
    a[p] = nv;
    let ev = null;
    try { ev = evRecord(sid, p, eff); }
    catch (e) { }
    ui.undo.push({ sid, p, delta: eff, ev });""")
# Annuler (bouton « Annuler ») : le passage correspondant est marqué annulé, ou rétabli
sub("""                else {
                    const arr = countsOf(u.sid);
                    arr[u.p] = Math.max(0, arr[u.p] - u.delta);
                }""", """                else {
                    const arr = countsOf(u.sid);
                    arr[u.p] = Math.max(0, arr[u.p] - u.delta);
                    if (u.ev && !isDist()) {
                        const L = evOf(u.sid);
                        if (u.ev.add != null && L[u.ev.add]) {
                            L[u.ev.add][4] = 2;
                            L[u.ev.add][9] = Date.now();
                        }
                        if (u.ev.cancel != null && u.ev.cancel >= 0 && L[u.ev.cancel]) {
                            L[u.ev.cancel][4] = 0;
                            L[u.ev.cancel][9] = null;
                        }
                    }
                }""")

# ---------- Affichage en direct ----------
sub("""      <span class="st-count">${cntBig(cnt[p] || 0)}</span>""", """      <span class="st-count">${cntBig(cnt[p] || 0)}</span>${psgTile(s, p)}""")
sub("""      <span class="st-count dist">${big}</span>
      <span class="st-sub">${sub}</span>""", """      <span class="st-count dist">${big}</span>
      <span class="st-sub">${sub}</span>${psgTile(s, k)}""")
sub("""        <button class="btn" data-action="undo" ${ui.undo.length ? "" : "disabled"}>Annuler</button>""",
    """        <button class="btn" data-action="undo" ${ui.undo.length ? "" : "disabled"}>Annuler</button>
        ${cmodeBar()}""", 2)

# ---------- Onglet « Temps de passage » ----------
sub("""SECT.u5r = { ico: "📊", t: "J'évalue · Résultats", grp: true, tabs: [["synthese", "📊 Synthèse de la course", "bilans"], ["seance", "🏆 Toutes les courses", "bilans"], ["historique", "🗂 Historique", "bilans"]] };""",
    """SECT.u5r = { ico: "📊", t: "J'évalue · Résultats", grp: true, tabs: [["synthese", "📊 Synthèse de la course", "bilans"], ["passages", "⏱ Temps de passage", "bilans"], ["seance", "🏆 Toutes les courses", "bilans"], ["historique", "🗂 Historique", "bilans"]] };""")
sub("""    evalue: [["bilans", "synthese", "📊 Synthèse de la course", "Résultats, contrats, enregistrement"],""",
    """    evalue: [["bilans", "synthese", "📊 Synthèse de la course", "Résultats, contrats, enregistrement"], ["bilans", "passages", "⏱ Temps de passage", "Tous les passages chronométrés, élève par élève"],""")
sub("""    const showCourse = ui.view === "projet" || (ui.view !== "prep" && ui.view !== "piliers" && P_.course) || (ui.view === "prep" && ui.sub === "courses") || (ui.view === "bilans" && ui.sub === "synthese");""",
    """    const showCourse = ui.view === "projet" || (ui.view !== "prep" && ui.view !== "piliers" && P_.course) || (ui.view === "prep" && ui.sub === "courses") || (ui.view === "bilans" && (ui.sub === "synthese" || ui.sub === "passages"));""")
s_render_old = "else if (v === \"bilans\")"
import re
m = re.search(r'    else if \(v === "bilans"\)\n        \(([^;]+)\)\(\);', s)
assert m, "dispatch bilans"
old = m.group(0)
inner = m.group(1)
new = old.replace("(" + inner + ")();", "(ui.sub === \"passages\" && isProf() ? renderPassages : " + inner + ")();")
sub(old, new)

# ---------- Pilotage : colonne Régularité ----------
sub("""          <td><span class="ct-src" title="Disponible avec l'enregistrement des temps de passage (PED-02)">non mesurable</span></td>""",
    """          <td>${(() => { const n = psgCount(s); return n ? `<span class="ct-v">${n}</span><span class="ct-src">segment(s) chronométré(s)</span><button class="btn small ghost" data-action="go" data-view="bilans" data-sub="passages" data-psg="${s.id}">⏱ Détail</button>` : `<span class="ct-src">non mesurable : pas de temps de passage</span>`; })()}</td>""")

# ---------- Archivage ----------
sub("""            results: list.map(s => { const e = evalCurrent(s); return { ct: ctSnap(s), sid: s.id,""",
    """            results: list.map(s => { const e = evalCurrent(s); return { ct: ctSnap(s), psg: psgSnap(s), sid: s.id,""")
# Historique : indiquer si les temps de passage existent
sub("""<th class="r">Contrat</th><th class="r">Points</th></tr></thead><tbody>""", """<th class="r">Contrat</th><th class="r">Points</th><th class="r">Passages chronométrés</th></tr></thead><tbody>""")
sub("""<td class="r">${r.withT ? r.ok + "/" + r.withT : "–"}</td><td class="r"><b>${fmt(r.points, r.points % 1 ? 1 : 0)}</b></td></tr>`).join("")}""",
    """<td class="r">${r.withT ? r.ok + "/" + r.withT : "–"}</td><td class="r"><b>${fmt(r.points, r.points % 1 ? 1 : 0)}</b></td><td class="r">${psgArchCount(r) ? psgArchCount(r) : `<span class="hint">non mesurable</span>`}</td></tr>`).join("")}""")

# ---------- Actions ----------
sub("""        case "ckTab":
            ui.ckTab = el.dataset.t;
            render();
            break;""", """        case "ckTab":
            ui.ckTab = el.dataset.t;
            render();
            break;
        case "cmode":
            S.settings.cmode = el.dataset.v;
            persist();
            render();
            break;
        case "psgSel":
            ui.psgSid = el.dataset.sid;
            renderPassages();
            break;
        case "psgMiss": {
            const sid_ = el.dataset.sid, p_ = +el.dataset.p, i_ = +el.dataset.i, s_ = cls().students.find(x => x.id === sid_);
            confirmBox("Ajouter un passage oublié ?", "Un plot sera ajouté au compteur de " + (s_ ? s_.prenom : "l'élève") + " (série " + (p_ + 1) + "), sans temps : le segment concerné sera mesuré sur la distance totale entre les deux passages chronométrés.", "Ajouter", () => {
                const L = evOf(sid_), act = L.map((e, j) => [e, j]).filter(x => x[0][0] === p_ && !x[0][4]), at = act[i_] ? act[i_][1] + 1 : L.length;
                L.splice(at, 0, [p_, null, S.settings.plotDist, "m", 0, null, Date.now(), race().evRun || 0, "", null]);
                const a = countsOf(sid_);
                a[p_] = (a[p_] || 0) + 1;
                ui.undo = [];
                persist();
                renderPassages();
                toast("Passage oublié ajouté (sans temps).");
            });
            break;
        }
        case "psgDel": {
            const sid_ = el.dataset.sid, p_ = +el.dataset.p, i_ = +el.dataset.i;
            confirmBox("Annuler ce passage ?", "Le passage est conservé dans le journal comme annulé, et le compteur de la série est diminué de sa distance.", "Annuler le passage", () => {
                const L = evOf(sid_), act = L.map((e, j) => [e, j]).filter(x => x[0][0] === p_ && !x[0][4]), e = act[i_] ? act[i_][0] : null;
                if (!e)
                    return;
                e[4] = 1;
                e[9] = Date.now();
                const a = countsOf(sid_);
                a[p_] = Math.max(0, (a[p_] || 0) - e[2] / S.settings.plotDist);
                ui.undo = [];
                persist();
                renderPassages();
            });
            break;
        }""")
# « ⏱ Détail » depuis le pilotage : présélection de l'élève
sub("""        case "go":""", """        case "go":
            if (el.dataset.psg)
                ui.psgSid = el.dataset.psg;""")

# Tuiles plus hautes quand les temps de passage sont affichés
sub("""    const h = Math.max(74, Math.min(best.h, ui.animer ? 270 : 190));""", """    const h = Math.max(cMode() === "exp" ? 150 : cMode() === "int" ? 112 : 74, Math.min(best.h, ui.animer ? 270 : 190));""")
# Pas de panneau de course sur l'écran des temps de passage (besoin de largeur ; le chrono continue)
sub("""&& !(v === "projet" && ui.sub === "pilotage") """, """&& !(v === "projet" && ui.sub === "pilotage") && !(v === "bilans" && ui.sub === "passages") """)
sub('Version 8.2.0-alpha · ⓘ', 'Version 8.3.0-alpha · ⓘ')
sub('version: "8.2.0-alpha", date: "9 décembre 2026"', 'version: "8.3.0-alpha", date: "9 décembre 2026"')
open(p, "w", encoding="utf-8").write(s)
print("ok")
