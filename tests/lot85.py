#!/usr/bin/env python3
"""Lot 8.2.0-alpha · PED-01 Contrats pédagogiques.
Ajouts (aucune réécriture des contrats existants) :
  race().att   attendus de l'enseignant : { c:{min,max,note}, g:{équipe:{…}}, s:{élève:{…}} }
  race().cv    validation / ajustement  : { élève:{ st:"valide"|"ajuster", v:[%…], adj, at } }
  race().pinit projet initial, enregistré juste avant la première modification d'un contrat existant
  scoring.ctTol tolérance (points de % VMA), réglable par l'enseignant
  QR de séance : champ facultatif « ct » (attendus + validations), ignoré par les anciennes tablettes
  Historique : instantané « ct » par résultat archivé"""
import sys
p = sys.argv[1]
s = open(p, encoding="utf-8").read()

def sub(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:100])
    s = s.replace(a, b)

# ---------- CSS ----------
sub("</style>\n</head>", """
/* 8.2 · PED-01 contrats */
.ct-pil td,.ct-pil th{vertical-align:top;white-space:normal}
.ct-pil td:last-child{min-width:190px}
.ct-pil td:nth-child(5) .row .btn{padding:4px 8px;min-height:36px}
.ct-v{font-weight:800;font-size:16px}
.ct-src{display:block;font-size:12px;color:#45607F;font-weight:700}
.ct-e{display:flex;flex-direction:column;gap:2px;font-size:13px;font-weight:700}
.ct-e span{white-space:normal}
.ct-tag{display:inline-block;border-radius:999px;padding:1px 8px;font-size:12px;font-weight:800;border:1px solid currentColor}
.ct-tag.ok{color:#1E6B12;background:#E3F6DF}.ct-tag.up{color:#7A3E00;background:#FFF1DC}.ct-tag.dn{color:#0C447C;background:#E6F1FB}.ct-tag.na{color:#5F5E5A;background:#F1EFE8}.ct-tag.adj{color:#7A1F5C;background:#FBEAF0}
.ct-att-grid{display:flex;flex-direction:column;gap:6px}
.ct-att-row{display:grid;grid-template-columns:minmax(120px,1.2fr) 90px 90px minmax(140px,2fr) 44px;gap:6px;align-items:center}
.ct-att-row input{width:100%;min-width:0}
.ct-att-row .h{font-size:12px;font-weight:800;color:#45607F;text-transform:uppercase}
@media (max-width:620px){.ct-att-row{grid-template-columns:1fr 64px 64px 44px}.ct-att-row .nt{grid-column:1/-1;order:5}.ct-att-row .hn{display:none}}
.ct-tag{white-space:nowrap}
.ct-det-t td{font-size:14px}
.ct-me{border:2px solid #0062C4;border-radius:14px;padding:10px 12px;background:#F2F7FD}
body.hc .ct-me{background:#000;border-color:#FFC400}
body.hc .ct-src{color:#fff}
</style>
</head>""")

# ---------- Données et calculs ----------
CORE = r'''
/* ===================== 8.2 · PED-01 Contrats pédagogiques ===================== */
/* ATTENDU (enseignant) ≠ PROJET (élève) ≠ CONTRAT VALIDÉ ≠ RÉALISÉ. Valeurs en % de VMA.
   Priorité de l'attendu : élève › groupe › classe (cette course) › % de la série. La plus précise s'applique ; rien n'est écrasé. */
function CTS() { const sc = S.settings.scoring; if (sc.ctTol == null || isNaN(+sc.ctTol))
    sc.ctTol = 2.5; return sc; }
function ctRace(r) { r = r || race(); if (!r.att || typeof r.att !== "object")
    r.att = {}; if (!r.cv || typeof r.cv !== "object")
    r.cv = {}; if (!r.pinit || typeof r.pinit !== "object")
    r.pinit = {}; return r; }
function ctRng(o) {
    if (!o)
        return null;
    const a = o.min != null && o.min !== "" ? +o.min : null, b = o.max != null && o.max !== "" ? +o.max : null;
    if (a == null && b == null)
        return null;
    const lo = a != null ? a : b, hi = b != null ? b : a;
    return { min: Math.min(lo, hi), max: Math.max(lo, hi), note: o.note || "" };
}
function ctAtt(s, p) {
    const A = ctRace().att, tk = teamKey(s.equipe);
    const lv = [["élève", (A.s || {})[s.id]], ["groupe", tk ? (A.g || {})[tk] : null], ["classe", A.c]];
    for (let i = 0; i < lv.length; i++) {
        const g = ctRng(lv[i][1]);
        if (g) {
            g.src = lv[i][0];
            return g;
        }
    }
    const pp = (P()[p] || {}).pct;
    return { min: pp, max: pp, note: "", src: "série" };
}
function ctNotes(s) { const A = ctRace().att, tk = teamKey(s.equipe); return [A.c && A.c.note ? A.c.note : "", tk && (A.g || {})[tk] && A.g[tk].note ? A.g[tk].note : "", (A.s || {})[s.id] && A.s[s.id].note ? A.s[s.id].note : ""].filter(Boolean); }
const ct1 = v => Math.round(v * 10) / 10;
/* Projet de l'élève pour la série p : contrat saisi (%, plots, temps) sinon stratégie saisie sur la tablette élève */
function ctProj(s, p) {
    if (imposed())
        return null;
    const r = race(), t = (r.targets || {})[s.id];
    if (t && t[p] != null && t[p] !== "")
        return { v: +t[p], src: "contrat" };
    const pl = (r.plotTargets || {})[s.id];
    if (!isDist() && pl && pl[p] != null && pl[p] !== "" && s.vma && P()[p] && P()[p].dur)
        return { v: ct1(pl[p] * S.settings.plotDist / P()[p].dur * 3.6 / s.vma * 100), src: "contrat en plots" };
    if (isDist()) {
        const tt = (r.timeTargets || {})[s.id];
        if (tt && tt[p] > 0 && s.vma && P()[p] && P()[p].dist)
            return { v: ct1(P()[p].dist / tt[p] * 3.6 / s.vma * 100), src: "contrat en temps" };
    }
    const rec = ((cls().pj || {})[todayKey()] || {})[s.id];
    if (rec) {
        const key = pjKey(course()), a = (rec.st2 || {})[key] || (rec.st || {})[key];
        if (a && a.length) {
            const i = key === "seance" ? S.settings.courses.findIndex(x => x.id === course().id) : p, v = a[i] != null ? a[i] : a[a.length - 1];
            if (v != null)
                return { v: +v, src: (rec.st2 || {})[key] ? "tablette, ajusté" : "tablette élève" };
        }
    }
    return null;
}
/* Trace du projet initial : enregistrée juste avant la première modification d'un contrat déjà saisi */
function ctTrace(sid) {
    const s = cls().students.find(x => x.id === sid);
    if (!s || imposed())
        return;
    const r = ctRace();
    if (r.pinit[sid])
        return;
    const own = (r.targets || {})[sid] || (r.plotTargets || {})[sid] || (r.timeTargets || {})[sid];
    if (!own || !own.some(x => x != null && x !== ""))
        return;
    r.pinit[sid] = { v: P().map((_, i) => { const q = ctProj(s, i); return q ? q.v : null; }), at: Date.now() };
}
const ctGap = (v, A) => v == null || !A || A.min == null ? null : v < A.min ? ct1(v - A.min) : v > A.max ? ct1(v - A.max) : 0;
const ctMean = a => { const b = a.filter(x => x != null && !isNaN(x)); return b.length ? ct1(b.reduce((x, y) => x + y, 0) / b.length) : null; };
const ctFmtR = A => A.min === A.max ? fmt(A.min, 0) + " %" : fmt(A.min, 0) + "–" + fmt(A.max, 0) + " %";
const ctFmtL = L => { const v = L.filter(x => x != null); if (!v.length)
    return "—"; return v.every(x => x === v[0]) && v.length === L.length ? fmt(v[0], 0) + " %" : L.map(x => x == null ? "–" : fmt(x, 0)).join(" · ") + " %"; };
const ctSgn = x => x == null ? "—" : (x > 0 ? "+" : x < 0 ? "−" : "±") + fmt(Math.abs(x), 1);
/* Analyse d'un élève sur la course active (aucune note, aucun niveau : description des écarts) */
function ctRow(s) {
    const tol = +CTS().ctTol, r = ctRace(), n = P().length, cv = r.cv[s.id] || null;
    const att = P().map((_, i) => ctAtt(s, i)), proj = P().map((_, i) => ctProj(s, i));
    const pv = proj.map(q => q ? q.v : null), hasP = pv.some(x => x != null);
    const val = cv && cv.st === "valide" && Array.isArray(cv.v) ? cv.v : null;
    const ref = imposed() ? att.map(a => (a.min + a.max) / 2) : (val || pv);
    let e = null, has = false;
    try { e = evalCurrent(s); has = isDist() ? e.perP.some(q => q.kmh != null) : countsOf(s.id).some(x => x > 0); }
    catch (err) { }
    const real = P().map((_, i) => has && e && e.perP[i] && e.perP[i].pct != null && (isDist() ? e.perP[i].kmh != null : true) ? ct1(e.perP[i].pct) : null);
    const e1s = pv.map((v, i) => ctGap(v, att[i])), e2s = real.map((v, i) => v != null && ref[i] != null ? ct1(v - ref[i]) : null), e3s = real.map((v, i) => ctGap(v, att[i]));
    const e1 = ctMean(e1s), e2 = ctMean(e2s), e3 = ctMean(e3s);
    const pS = imposed() ? "impose" : !hasP ? "manquant" : Math.abs(e1) <= tol ? "cible" : e1 < 0 ? "inf" : "sup";
    const rS = !has || !s.vma ? "absent" : e2 == null ? "absent" : Math.abs(e2) <= tol ? "maitrise" : e2 > 0 ? "sup" : "inf";
    let an;
    if (!s.vma)
        an = "VMA manquante : écarts non calculables";
    else if (pS === "impose")
        an = rS === "absent" ? "Contrat imposé · résultat à venir" : rS === "maitrise" ? "Attendu respecté" : rS === "sup" ? "Au-dessus de l'attendu" : "En dessous de l'attendu";
    else if (pS === "manquant")
        an = rS === "absent" ? "Projet non renseigné" : "Projet non renseigné · réalisé comparé à l'attendu";
    else if (rS === "absent")
        an = pS === "cible" ? "Projet dans la cible de l'attendu" : pS === "inf" ? "Projet en dessous de l'attendu" : "Projet au-dessus de l'attendu";
    else if (pS === "cible")
        an = rS === "maitrise" ? "Projet adapté et maîtrisé" : rS === "sup" ? (e3 === 0 ? "Au-dessus du projet, encore dans l'attendu" : "Objectif dépassé : allure prévue non tenue") : (e3 === 0 ? "En dessous du projet, encore dans l'attendu" : "En dessous du projet et de l'attendu");
    else
        an = rS === "maitrise" ? "Projet maîtrisé, différent de l'attendu" : "Projet peut-être mal calibré : différent de l'attendu et non tenu";
    const help = has && (rS === "sup" || rS === "inf") || (cv && cv.st === "ajuster");
    return { s, att, proj, pv, val, ref, real, has, e1, e2, e3, e1s, e2s, e3s, pS, rS, an, cv, help, init: r.pinit[s.id] || null, n };
}
function ctTag(cl, t) { return `<span class="ct-tag ${cl}">${t}</span>`; }
const CT_FILTERS = [["all", "Tous"], ["manquant", "Projets manquants"], ["cible", "Dans la cible"], ["inf", "Inférieurs à l'attendu"], ["sup", "Supérieurs à l'attendu"], ["ajuster", "À ajuster"], ["valide", "Validés"], ["res", "Résultats disponibles"], ["noRes", "Résultats manquants"], ["help", "Accompagnement"]];
function ctKeep(R, f) {
    return f === "manquant" ? R.pS === "manquant" : f === "cible" ? R.pS === "cible" : f === "inf" ? R.pS === "inf" : f === "sup" ? R.pS === "sup" : f === "ajuster" ? !!(R.cv && R.cv.st === "ajuster")
        : f === "valide" ? !!(R.cv && R.cv.st === "valide") : f === "res" ? R.has : f === "noRes" ? !R.has : f === "help" ? !!R.help : true;
}
/* Statistiques pour le cockpit (course active, partants) */
function ctStats(list) {
    const r = ctRace(), A = r.att;
    let miss = 0, adj = 0, val = 0, mast = 0, withRes = 0;
    list.forEach(s => { const R = ctRow(s); if (R.pS === "manquant")
        miss++; if (R.cv && R.cv.st === "ajuster")
        adj++; if (R.cv && R.cv.st === "valide")
        val++; if (R.rS !== "absent") {
        withRes++;
        if (R.rS === "maitrise")
            mast++;
    } });
    const lv = (ctRng(A.c) ? 1 : 0) + Object.keys(A.g || {}).filter(k => ctRng(A.g[k])).length + Object.keys(A.s || {}).filter(k => ctRng(A.s[k])).length;
    return { miss, adj, val, mast, withRes, lv };
}
/* Instantané archivé avec chaque résultat */
function ctSnap(s) {
    try {
        const R = ctRow(s);
        return { att: R.att.map(a => [a.min, a.max]), as: R.att[0] ? R.att[0].src : "", pj: R.pv, val: R.val, cvs: R.cv ? R.cv.st : null, adj: R.cv && R.cv.adj != null ? R.cv.adj : null, init: R.init ? R.init.v : null, real: R.real, tol: +CTS().ctTol, imp: imposed() };
    }
    catch (e) {
        return null;
    }
}
/* Tableau de pilotage des contrats (enseignant) */
function renderPilotage() {
    const r = ctRace(), A = r.att, tol = +CTS().ctTol, f = CT_FILTERS.some(x => x[0] === ui.ctF) ? ui.ctF : "all";
    const list = sortStudents(cls().students.filter(s => s.runs !== false), "nom"), rows = list.map(ctRow), shown = rows.filter(R => ctKeep(R, f));
    const teams = classTeams(), ser = P().map(p => p.pct + " %").join(" · ");
    const attRow = (lab, lvl, key, o, ph) => `<div class="ct-att-row"><div>${lab}</div><input type="number" inputmode="decimal" min="30" max="140" step="1" data-att="${lvl}" data-key="${esc(key || "")}" data-k="min" value="${o && o.min != null ? o.min : ""}" placeholder="${ph}" aria-label="${esc(lab)} : minimum % VMA">
      <input type="number" inputmode="decimal" min="30" max="140" step="1" data-att="${lvl}" data-key="${esc(key || "")}" data-k="max" value="${o && o.max != null ? o.max : ""}" placeholder="${ph}" aria-label="${esc(lab)} : maximum % VMA">
      <input type="text" class="nt" data-att="${lvl}" data-key="${esc(key || "")}" data-k="note" value="${esc(o && o.note || "")}" placeholder="Objectif, consigne, stratégie…" aria-label="${esc(lab)} : objectif">
      <button class="btn small ghost" data-action="attClr" data-lvl="${lvl}" data-key="${esc(key || "")}" ${o ? "" : "disabled"} aria-label="Effacer">✕</button></div>`;
    const trs = shown.map(R => {
        const s = R.s, op = !!(ui.ctDet || {})[s.id], a0 = R.att[0], sameA = R.att.every(a => a.min === a0.min && a.max === a0.max);
        const attTxt = sameA ? ctFmtR(a0) : R.att.map(a => a.min === a.max ? fmt(a.min, 0) : fmt(a.min, 0) + "–" + fmt(a.max, 0)).join(" · ") + " %";
        const pTxt = imposed() ? `<span class="ct-v">imposé</span>` : R.pS === "manquant" ? ctTag("na", "manquant") : `<span class="ct-v">${ctFmtL(R.pv)}</span><span class="ct-src">${esc((R.proj.find(Boolean) || {}).src || "")}</span>${R.init && ctFmtL(R.init.v) !== ctFmtL(R.pv) ? `<span class="ct-src">initial : ${ctFmtL(R.init.v)}</span>` : ""}`;
        const vTxt = imposed() ? "—" : R.cv && R.cv.st === "valide" ? `${ctTag("ok", "✓ validé")}<span class="ct-src">${ctFmtL(R.val || [])}${R.val && ctFmtL(R.val) !== ctFmtL(R.pv) ? " · projet modifié depuis" : ""}</span>`
            : R.cv && R.cv.st === "ajuster" ? `${ctTag("adj", "↻ ajustement proposé")}<span class="ct-src">${R.cv.adj != null ? fmt(R.cv.adj, 0) + " %" : ""}</span>` : `<span class="ct-src">non validé</span>`;
        const p1 = { cible: ctTag("ok", "dans la cible"), inf: ctTag("dn", "sous l'attendu"), sup: ctTag("up", "au-dessus de l'attendu"), manquant: "", impose: "" }[R.pS];
        const rTxt = !R.has ? ctTag("na", "à venir") : `<span class="ct-v">${ctFmtL(R.real)}</span>`;
        const btns = imposed() ? "" : `${R.pS !== "manquant" && !(R.cv && R.cv.st === "valide") ? `<button class="btn small primary" data-action="ctVal" data-sid="${s.id}">✓ Valider</button>` : ""}<button class="btn small" data-action="ctAdj" data-sid="${s.id}">↻ Proposer</button>${R.cv ? `<button class="btn small ghost" data-action="ctClr" data-sid="${s.id}">Annuler</button>` : ""}${R.cv && R.cv.st === "ajuster" && R.cv.adj != null ? `<button class="btn small orange" data-action="ctApply" data-sid="${s.id}">Appliquer ${fmt(R.cv.adj, 0)} %</button>` : ""}`;
        const det = op ? `<tr class="ct-det"><td colspan="8"><div class="tablewrap"><table class="ct-det-t"><thead><tr><th>Série</th><th class="r">Attendu</th><th class="r">Projet</th><th class="r">Validé</th><th class="r">Réalisé</th><th class="r">Projet − attendu</th><th class="r">Réalisé − ${imposed() ? "attendu (centre)" : R.val ? "validé" : "projet"}</th><th class="r">Réalisé − attendu</th></tr></thead><tbody>
          ${P().map((p, i) => `<tr><td>S${i + 1} · ${isDist() ? p.dist + " m" : durLabel(p.dur)}</td><td class="r">${ctFmtR(R.att[i])}</td><td class="r">${R.pv[i] != null ? fmt(R.pv[i], 0) + " %" : "—"}</td><td class="r">${R.val && R.val[i] != null ? fmt(R.val[i], 0) + " %" : "—"}</td><td class="r">${R.real[i] != null ? fmt(R.real[i], 0) + " %" : "—"}</td><td class="r">${ctSgn(R.e1s[i])}</td><td class="r">${ctSgn(R.e2s[i])}</td><td class="r">${ctSgn(R.e3s[i])}</td></tr>`).join("")}
          </tbody></table></div>
          <div class="row" style="margin-top:6px"><b>Attendu individualisé de ${esc(s.prenom)}</b></div>
          <div class="ct-att-grid">${attRow("Pour " + esc(s.prenom), "s", s.id, (A.s || {})[s.id], a0.src === "élève" ? "" : fmt(a0.min, 0))}</div>
          ${ctNotes(s).length ? `<p class="ck-sub">Objectifs : ${ctNotes(s).map(esc).join(" · ")}</p>` : ""}
          ${R.init ? `<p class="ck-sub">Projet initial (${new Date(R.init.at).toLocaleDateString("fr-FR")}) : ${ctFmtL(R.init.v)}</p>` : ""}
          ${R.cv && R.cv.at ? `<p class="ck-sub">${R.cv.st === "valide" ? "Validé" : "Ajustement proposé"} le ${new Date(R.cv.at).toLocaleString("fr-FR", { day: "numeric", month: "short", hour: "2-digit", minute: "2-digit" })}${R.cv.from ? " · après ajustement" : ""}</p>` : ""}
        </td></tr>` : "";
        return `<tr class="${R.help ? "ct-help" : ""}"><td><b>${esc(s.prenom)} ${esc(s.nom)}</b>${s.equipe ? `<br><span class="chip">${esc(s.equipe)}</span>` : ""}<br><button class="btn small ghost" data-action="ctDet" data-sid="${s.id}" aria-expanded="${op}">${op ? "▴ Replier" : "▾ Analyse"}</button></td>
          <td class="r">${s.vma ? fmt(s.vma) : ctTag("na", "?")}</td>
          <td><span class="ct-v">${attTxt}</span><span class="ct-src">${a0.src}</span></td>
          <td>${pTxt}${p1 ? "<br>" + p1 : ""}</td>
          <td>${vTxt}<div class="row" style="gap:4px;margin-top:4px">${btns}</div></td>
          <td>${rTxt}</td>
          <td><span class="ct-src" title="Disponible avec l'enregistrement des temps de passage (PED-02)">non mesurable</span></td>
          <td><div class="ct-e"><b>${esc(R.an)}</b>${imposed() ? "" : `<span>Projet / attendu : ${ctSgn(R.e1)}</span>`}<span>Réalisé / ${imposed() ? "attendu" : R.val ? "validé" : "projet"} : ${ctSgn(R.e2)}</span><span>Réalisé / attendu : ${ctSgn(R.e3)}</span></div></td></tr>${det}`;
    }).join("");
    $("#main").innerHTML = sectHeader() + `
  <section class="panel">
    <div class="row between"><h2>🎯 Attendus de l'enseignant · ${esc(course().name)}</h2><button class="btn small" data-action="attCopy" ${S.settings.courses.length > 1 ? "" : "disabled"}>⇉ Copier vers les autres courses</button></div>
    <p class="ck-sub">En % de VMA, une valeur ou une fourchette (ex. 80 à 90). Priorité : <b>élève › groupe › classe › % de la série</b> (${ser}). La plus précise s'applique ; rien n'est écrasé. Les attendus sont envoyés aux tablettes élèves avec le QR de séance.</p>
    <div class="ct-att-grid"><div class="ct-att-row"><span class="h">Niveau</span><span class="h">Min %</span><span class="h">Max %</span><span class="h hn">Objectif · consigne</span><span></span></div>
      ${attRow("🏫 Toute la classe", "c", "", A.c, P()[0] ? P()[0].pct : "")}
      ${teams.map(t => attRow("🎽 " + esc(t.label), "g", t.key, (A.g || {})[t.key], "")).join("")}</div>
    <p class="ck-sub">Attendus individualisés : bouton « ▾ Analyse » de chaque élève, ci-dessous.</p>
  </section>
  <section class="panel">
    <div class="row between"><h2>📋 Tableau de pilotage</h2><label class="row" style="gap:6px">Tolérance ± <input type="number" data-cttol="1" value="${tol}" min="0" max="20" step="0.5" style="width:70px" aria-label="Tolérance en points de % VMA"> points de % VMA</label></div>
    <p class="ck-sub">${imposed() ? "Mode « contrat imposé » : chaque élève court à l'attendu ; seul l'écart réalisé / attendu est calculé." : "Projet = contrat saisi (%, plots ou temps) ou stratégie de la tablette élève. Un écart n'est pas un échec : il peut correspondre à une adaptation voulue."} Les écarts sont des moyennes sur les séries, en points de % VMA ; dans la fourchette d'attendu, l'écart à l'attendu vaut 0.</p>
    <div class="row" role="group" aria-label="Filtrer" style="gap:6px">${CT_FILTERS.map(([k2, l]) => `<button class="btn small ${f === k2 ? "primary" : ""}" data-action="ctF" data-v="${k2}" aria-pressed="${f === k2}">${l} (${rows.filter(R => ctKeep(R, k2)).length})</button>`).join("")}</div>
    <div class="tablewrap"><table class="ct-pil"><thead><tr><th>Élève</th><th class="r">VMA</th><th>Attendu</th><th>Projet élève</th><th>Contrat validé</th><th>Réalisé</th><th>Régularité</th><th>Analyse</th></tr></thead>
    <tbody>${trs || `<tr><td colspan="8" class="empty">Aucun élève pour ce filtre.</td></tr>`}</tbody></table></div>
  </section>`;
}
/* Tablette élève : ce que l'enseignant attend de moi (mes données seulement) */
function ctEleveHtml(s) {
    if (!s)
        return "";
    const R = ctRow(s), A = R.att[0], notes = ctNotes(s), v = s.vma;
    const conv = (pct) => v ? ` · ${fmt(speed(v, pct))} km/h${!isDist() ? ` · 1 plot toutes les ${fmt(secPerPlot(v, pct), 1)} s` : ""}` : "";
    const attTxt = R.att.every(a => a.min === A.min && a.max === A.max) ? ctFmtR(A) : R.att.map(a => a.min === a.max ? fmt(a.min, 0) : fmt(a.min, 0) + "–" + fmt(a.max, 0)).join(" · ") + " %";
    return `<section class="panel ct-me"><h2>🎯 Ce que ton enseignant attend</h2>
    <p style="font-size:18px">Courir à <b>${attTxt}</b> de ta VMA${A.min === A.max ? conv(A.min) : ""}${A.min !== A.max && v ? ` · entre ${fmt(speed(v, A.min))} et ${fmt(speed(v, A.max))} km/h` : ""}.</p>
    ${notes.length ? `<p>${notes.map(esc).join(" · ")}</p>` : ""}
    ${R.cv && R.cv.st === "valide" ? `<p class="chip good">✓ Ton projet est validé par ton enseignant.</p>` : ""}
    ${R.cv && R.cv.st === "ajuster" && R.cv.adj != null ? `<p class="chip warn">↻ Ton enseignant te propose de courir à ${fmt(R.cv.adj, 0)} % de ta VMA${conv(R.cv.adj)}. Parles-en avec lui : ton projet n'est pas modifié sans toi.</p>` : ""}
    ${!imposed() && R.pS !== "manquant" && R.pS !== "cible" ? `<p class="ck-sub">Ton projet (${ctFmtL(R.pv)}) est ${R.pS === "inf" ? "en dessous" : "au-dessus"} de l'attendu. Ce n'est pas interdit : explique ton choix à ton enseignant.</p>` : ""}
    </section>`;
}
'''
sub("""/* ===================== 8.1 · Cockpit « Ma leçon du jour » ===================== */""", CORE + """/* ===================== 8.1 · Cockpit « Ma leçon du jour » ===================== */""")

# ---------- Onglet et univers ----------
sub("""SECT.u3 = { ico: "🎯", t: "Les contrats", grp: true, tabs: [["contrats", "🎯 Contrats des élèves", "projet"], ["eleve", "🧒 Projet de l'élève", "projet"]], course: true };""",
    """SECT.u3 = { ico: "🎯", t: "Les contrats", grp: true, tabs: [["pilotage", "📋 Pilotage & attendus", "projet"], ["contrats", "🎯 Contrats des élèves", "projet"], ["eleve", "🧒 Projet de l'élève", "projet"]], course: true };""")
sub("""    contrats: [["projet", "contrats", "🎯 Contrats des élèves", "Contrats par élève et forme du jour"],""",
    """    contrats: [["projet", "pilotage", "📋 Pilotage & attendus", "Attendus de l'enseignant, projets, validation, écarts"], ["projet", "contrats", "🎯 Contrats des élèves", "Contrats par élève et forme du jour"],""")
sub("""contrats: `<p class="hint">Le tableau de pilotage Attendu · Projet · Contrat validé · Réalisé et les attendus individualisés arriveront avec le chantier PED-01 (sous réserve de votre accord). Aujourd'hui, le contrat est soit imposé par l'enseignant, soit choisi par l'élève.</p>`,""",
    """contrats: `<p class="ck-sub">Attendu de l'enseignant, projet de l'élève, contrat validé et réalisé sont distincts. Les temps de passage et la régularité arriveront avec le chantier PED-02.</p>`,""")
sub("""        (ui.sub === "eleve" ? renderPjProf : renderVma)();""", """        (ui.sub === "eleve" ? renderPjProf : ui.sub === "pilotage" && isProf() ? renderPilotage : renderVma)();""")

# ---------- Trace du projet initial avant toute modification ----------
sub("""    if (d.tgt != null) {
        const v = parseNum(t.value);""", """    if (d.tgt != null) {
        ctTrace(d.sid);
        const v = parseNum(t.value);""")
sub("""    if (d.tref) {
        const v = parseNum(t.value), r = race(), sv = cls().students.find(x => x.id === d.tref);""", """    if (d.tref) {
        ctTrace(d.tref);
        const v = parseNum(t.value), r = race(), sv = cls().students.find(x => x.id === d.tref);""")
sub("""    if (d.tpl != null) {
        const v = parseNum(t.value);""", """    if (d.tpl != null) {
        ctTrace(d.sid);
        const v = parseNum(t.value);""")
sub("""    if (d.ttg != null) {""", """    if (d.ttg != null) {
        ctTrace(d.sid);""")
sub("""        case "tgSame": {
            const sid = el.dataset.sid,""", """        case "tgSame": {
            ctTrace(el.dataset.sid);
            const sid = el.dataset.sid,""")
sub("""        case "clearTargets":
            race().targets = {};""", """        case "clearTargets":
            cls().students.forEach(x => ctTrace(x.id));
            race().targets = {};""")
sub("""            runners().forEach(s => { race().plotTargets[s.id] = P().map(() => roundPl(v)); });""",
    """            runners().forEach(s => { ctTrace(s.id); race().plotTargets[s.id] = P().map(() => roundPl(v)); });""")
sub("""            runners().forEach(s => { race().targets[s.id] = P().map(() => v); delete race().plotTargets[s.id]; if (race().timeTargets)
                delete race().timeTargets[s.id]; });
            persist();
            renderVma();
            break;
        }
        case "sSort":""", """            runners().forEach(s => { ctTrace(s.id); race().targets[s.id] = P().map(() => v); delete race().plotTargets[s.id]; if (race().timeTargets)
                delete race().timeTargets[s.id]; });
            persist();
            renderVma();
            break;
        }
        case "sSort":""")

# ---------- Saisie des attendus et de la tolérance ----------
sub("""    if (d.tgt != null) {
        ctTrace(d.sid);""", """    if (d.att) {
        const r = ctRace(), lvl = d.att, key = d.key || "", k = d.k;
        let o;
        if (lvl === "c")
            o = r.att.c = r.att.c || {};
        else {
            const b = r.att[lvl] = r.att[lvl] || {};
            o = b[key] = b[key] || {};
        }
        if (k === "note")
            o.note = String(t.value || "").slice(0, 200);
        else {
            const v = parseNum(t.value);
            o[k] = t.value === "" || v == null ? null : Math.max(20, Math.min(150, v));
        }
        if (!ctRng(o) && !o.note) {
            if (lvl === "c")
                delete r.att.c;
            else
                delete r.att[lvl][key];
        }
        persist();
        if (ui.view === "projet" && ui.sub === "pilotage")
            renderPilotage();
        return;
    }
    if (d.cttol) {
        const v = parseNum(t.value);
        CTS().ctTol = v == null || v < 0 ? 0 : Math.min(20, v);
        persist();
        renderPilotage();
        return;
    }
    if (d.tgt != null) {
        ctTrace(d.sid);""")

# ---------- Actions ----------
sub("""        case "ckTab":
            ui.ckTab = el.dataset.t;
            render();
            break;""", """        case "ckTab":
            ui.ckTab = el.dataset.t;
            render();
            break;
        case "ctF":
            ui.ctF = el.dataset.v;
            renderPilotage();
            break;
        case "ctDet":
            ui.ctDet = ui.ctDet || {};
            ui.ctDet[el.dataset.sid] = !ui.ctDet[el.dataset.sid];
            renderPilotage();
            break;
        case "ctVal": {
            const s_ = cls().students.find(x => x.id === el.dataset.sid);
            if (!s_)
                break;
            const R = ctRow(s_);
            if (R.pS === "manquant" || R.pS === "impose")
                break;
            ctRace().cv[s_.id] = { st: "valide", v: R.pv.slice(), at: Date.now() };
            persist();
            renderPilotage();
            toast("✓ Projet de " + s_.prenom + " validé.");
            break;
        }
        case "ctAdj": {
            const s_ = cls().students.find(x => x.id === el.dataset.sid);
            if (!s_)
                break;
            const cur = ctRow(s_), A0 = cur.att[0];
            promptBox("↻ Proposer un ajustement à " + s_.prenom, "Allure proposée en % de VMA. Le projet de l'élève n'est pas modifié : vous pourrez appliquer la proposition ensuite.", String(cur.cv && cur.cv.adj != null ? cur.cv.adj : Math.round((A0.min + A0.max) / 2)), v => {
                const n = parseNum(v);
                if (n == null || n < 20 || n > 150)
                    return toast("Valeur non valide (20 à 150 %).");
                ctRace().cv[s_.id] = { st: "ajuster", adj: Math.round(n * 10) / 10, at: Date.now() };
                persist();
                renderPilotage();
            });
            break;
        }
        case "ctApply": {
            const s_ = cls().students.find(x => x.id === el.dataset.sid), c_ = s_ ? ctRace().cv[s_.id] : null;
            if (!s_ || !c_ || c_.adj == null)
                break;
            confirmBox("Appliquer l'ajustement ?", "Le contrat de " + s_.prenom + " passera à " + c_.adj + " % de VMA sur toutes les séries. Son projet initial reste enregistré.", "Appliquer", () => {
                ctTrace(s_.id);
                const r = race();
                if (!r.pinit[s_.id]) {
                    const R0 = ctRow(s_);
                    if (R0.pv.some(x => x != null))
                        r.pinit[s_.id] = { v: R0.pv.slice(), at: Date.now() };
                }
                r.targets[s_.id] = P().map(() => c_.adj);
                if (r.plotTargets)
                    delete r.plotTargets[s_.id];
                if (r.timeTargets)
                    delete r.timeTargets[s_.id];
                r.cv[s_.id] = { st: "valide", v: P().map(() => c_.adj), at: Date.now(), from: "ajustement" };
                persist();
                renderPilotage();
                toast("Contrat de " + s_.prenom + " ajusté et validé.");
            });
            break;
        }
        case "ctClr":
            delete ctRace().cv[el.dataset.sid];
            persist();
            renderPilotage();
            break;
        case "attClr": {
            const r = ctRace(), lvl = el.dataset.lvl, key = el.dataset.key;
            if (lvl === "c")
                delete r.att.c;
            else if (r.att[lvl])
                delete r.att[lvl][key];
            persist();
            renderPilotage();
            break;
        }
        case "attCopy": {
            const src = JSON.parse(JSON.stringify(ctRace().att)), cid = course().id;
            confirmBox("Copier les attendus ?", "Les attendus de « " + course().name + " » (classe, groupes, élèves) remplaceront ceux des autres courses de cette classe.", "Copier", () => {
                S.settings.courses.forEach(c2 => { if (c2.id !== cid)
                    ctRace(raceFor(cls(), c2.id)).att = JSON.parse(JSON.stringify(src)); });
                persist();
                toast("Attendus copiés vers " + (S.settings.courses.length - 1) + " course(s).");
            });
            break;
        }""")

# ---------- QR de séance : champ facultatif « ct » ----------
sub("""            tg[c.id] = { t, p, tt };
    });""", """            tg[c.id] = { t, p, tt };
    });
    /* 8.2 : attendus et validations (facultatif, ignoré par les anciennes tablettes) */
    const ct = {};
    st.courses.forEach(c => { const r = (k.races || {})[c.id]; if (!r)
        return; const a = r.att && Object.keys(r.att).length ? r.att : null, v = r.cv && Object.keys(r.cv).length ? r.cv : null; if (a || v)
        ct[c.id] = { a: a || {}, v: v || {} }; });""")
sub("""        tg };
}
function applySeance(p) {""", """        tg, ct: Object.keys(ct).length ? ct : undefined };
}
function applySeance(p) {""")
sub("""    st.courses.forEach(c => { const r = raceFor(k, c.id), t = (p.tg || {})[c.id]; r.targets = (t && t.t) || {}; r.plotTargets = (t && t.p) || {}; r.timeTargets = (t && t.tt) || {}; });""",
    """    st.courses.forEach(c => { const r = raceFor(k, c.id), t = (p.tg || {})[c.id]; r.targets = (t && t.t) || {}; r.plotTargets = (t && t.p) || {}; r.timeTargets = (t && t.tt) || {};
        const ct_ = (p.ct && typeof p.ct === "object" ? p.ct[c.id] : null) || null; r.att = ct_ && ct_.a && typeof ct_.a === "object" ? ct_.a : {}; r.cv = ct_ && ct_.v && typeof ct_.v === "object" ? ct_.v : {}; });""")

# ---------- Tablette élève : bloc « Ce que ton enseignant attend » ----------
sub("""  ${me ? `${W.est && !c.bac && ((S.settings.estP || {})[c.id] || {})[me.id] != null""", """  ${me ? ctEleveHtml(me) : ""}
  ${me ? `${W.est && !c.bac && ((S.settings.estP || {})[c.id] || {})[me.id] != null""")

# ---------- Historique : instantané du contrat ----------
sub("""            results: list.map(s => { const e = evalCurrent(s); return { sid: s.id,""", """            results: list.map(s => { const e = evalCurrent(s); return { ct: ctSnap(s), sid: s.id,""")

# ---------- Cockpit ----------
sub("""    const idx = cs.findIndex(x => x.id === c.id), next = idx >= 0 && idx < cs.length - 1 ? cs[idx + 1] : null;
    return { k, c, all, pres, part, noVma, plan, cy, pilNames, cs, done, withC, archived, pilToday, next, chrono: r.chrono };""",
    """    const idx = cs.findIndex(x => x.id === c.id), next = idx >= 0 && idx < cs.length - 1 ? cs[idx + 1] : null;
    let ct = null;
    try { ct = ctStats(part); }
    catch (e) { }
    return { k, c, all, pres, part, noVma, plan, cy, pilNames, cs, done, withC, archived, pilToday, next, chrono: r.chrono, ct };""")
sub("""        rows.push(imposed() ? ckRow("info", "Contrats imposés par l'enseignant", "Chaque élève court au % de VMA de la série", ckBtn("projet", "contrats", "🎯 Contrats"))
            : ckRow(D.withC < D.part.length ? "todo" : "ok", `${D.withC} contrat(s) renseigné(s) sur ${D.part.length} partant(s) · ${esc(D.c.name)}`, D.withC < D.part.length ? `${D.part.length - D.withC} élève(s) sans contrat : la valeur de la série s'applique` : "", ckBtn("projet", "contrats", "🎯 Contrats")));""",
    """        rows.push(ckRow(D.ct && D.ct.lv ? "ok" : "info", D.ct && D.ct.lv ? `${D.ct.lv} attendu(s) défini(s) · ${esc(D.c.name)}` : `Attendu : % de la série · ${esc(D.c.name)}`, "Classe, groupes ou élèves ; la plus précise s'applique", ckBtn("projet", "pilotage", "🎯 Attendus")));
        rows.push(imposed() ? ckRow("info", "Contrats imposés par l'enseignant", "Chaque élève court à l'attendu", ckBtn("projet", "contrats", "🎯 Contrats"))
            : ckRow(D.ct && D.ct.miss ? "todo" : "ok", D.ct ? `${D.part.length - D.ct.miss} projet(s) renseigné(s) sur ${D.part.length} partant(s)` : `${D.withC} contrat(s) renseigné(s)`, D.ct ? [D.ct.miss ? D.ct.miss + " manquant(s)" : "", D.ct.adj ? D.ct.adj + " à ajuster" : "", D.ct.val ? D.ct.val + " validé(s)" : ""].filter(Boolean).join(" · ") : "", ckBtn("projet", "pilotage", "📋 Pilotage")));""")
sub("""        rows.push(ckRow(D.done.length ? "info" : "info", "Synthèse et contrats de la course active", "Contrats atteints selon la règle actuelle (ok / proche / loin)", ckBtn("bilans", "synthese", "📊 Synthèse")));""",
    """        rows.push(ckRow("info", "Synthèse de la course active", "Résultats, points, contrats atteints selon la règle des points", ckBtn("bilans", "synthese", "📊 Synthèse")));
        if (D.ct && !imposed())
            rows.push(ckRow(D.ct.withRes ? "info" : "info", D.ct.withRes ? `${D.ct.mast}/${D.ct.withRes} projet(s) maîtrisé(s) à ± ${fmt(+CTS().ctTol, 1)} point(s)` : "Projets : résultats à venir", "Attendu · projet · réalisé, sans note automatique", ckBtn("projet", "pilotage", "📋 Pilotage")));""")

# Pas de panneau de course sur le tableau de pilotage (écran de préparation, besoin de largeur)
sub("""const dockOn = !!S.role && v !== "home" && v !== "uni" && v !== "params" """, """const dockOn = !!S.role && v !== "home" && v !== "uni" && v !== "params" && !(v === "projet" && ui.sub === "pilotage") """)
# ---------- Version ----------
sub('Version 8.1.0-alpha · ⓘ', 'Version 8.2.0-alpha · ⓘ')
sub('version: "8.1.0-alpha", date: "9 décembre 2026"', 'version: "8.2.0-alpha", date: "9 décembre 2026"')

open(p, "w", encoding="utf-8").write(s)
print("ok")
