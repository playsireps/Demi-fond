#!/usr/bin/env python3
"""Lot 8.4.0-alpha · PED-03 Régularité, graphiques et analyse des stratégies.
Calculs à partir des segments chronométrés (PED-02), sans nouvelle structure de course.
Seuls ajouts de données : réglages S.settings.scoring.reg = {stab, cv} ; champ facultatif « str » (stratégie attendue)
dans les attendus existants (race().att) ; instantané « rg » dans les résultats archivés."""
import sys
p = sys.argv[1]
s = open(p, encoding="utf-8").read()

def sub(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:100])
    s = s.replace(a, b)

sub("</style>\n</head>", """
/* 8.4 · PED-03 régularité */
.rg-chart{width:100%;max-width:760px;height:auto;display:block;background:#fff;border:1px solid #D4E3F5;border-radius:12px}
.rg-leg{display:flex;flex-wrap:wrap;gap:14px;font-size:13px;font-weight:700;color:#45607F;margin:6px 0}
.rg-leg i{display:inline-block;width:26px;height:10px;vertical-align:middle;margin-right:5px}
.rg-ind{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:8px;margin:8px 0}
.rg-ind .it{background:#F2F7FD;border:1px solid #D4E3F5;border-radius:12px;padding:6px 10px}
.rg-ind .l{font-size:12px;font-weight:800;color:#45607F}
.rg-ind .v{font-size:18px;font-weight:900;color:#082657}
.rg-spark{width:120px;height:30px;display:block}
.rg-lab{font-weight:800}
body.hc .rg-chart{background:#000;border-color:#fff}
body.hc .rg-ind .it{background:#000;border-color:#fff}body.hc .rg-ind .l,body.hc .rg-ind .v{color:#fff}
</style>
</head>""")

CORE = r'''
/* ===================== 8.4 · PED-03 Régularité et stratégies ===================== */
/* Seuils réglables par l'enseignant (aucun seuil de réussite universel) :
   stab = variation début → fin (en %) en dessous de laquelle l'allure est dite stable ;
   cv   = coefficient de variation (en %) en dessous duquel l'allure est dite régulière. */
function REG() { const sc = S.settings.scoring; if (!sc.reg || typeof sc.reg !== "object")
    sc.reg = { stab: 5, cv: 6 }; if (sc.reg.stab == null)
    sc.reg.stab = 5; if (sc.reg.cv == null)
    sc.reg.cv = 6; return sc.reg; }
const rgMean = a => a.length ? a.reduce((x, y) => x + y, 0) / a.length : null;
const STR_ATT = { reg: "allure régulière", prog: "accélération progressive", deg: "départ rapide puis ralentissement" };
const STR_LAB = { reg: "Allure régulière", prog: "Accélération progressive", deg: "Ralentissement progressif", degR: "Départ rapide puis ralentissement", var: "Variations importantes" };
/* Stratégie attendue (facultative) : élève › groupe › classe, comme les attendus */
function attStr(s) {
    const A = ctRace().att, tk = teamKey(s.equipe), lv = [(A.s || {})[s.id], tk ? (A.g || {})[tk] : null, A.c];
    for (let i = 0; i < lv.length; i++)
        if (lv[i] && lv[i].str && STR_ATT[lv[i].str])
            return lv[i].str;
    return null;
}
/* Référence d'allure attendue (% VMA) à la position relative x (0 → 1) de la série p : suit la stratégie attendue */
function attRef(s, p, x) {
    const A = ctAtt(s, p), st = attStr(s);
    let lo = A.min, hi = A.max;
    if (st === "prog" || st === "deg") {
        if (lo === hi) {
            lo -= 5;
            hi += 5;
        }
        const c = st === "prog" ? lo + (hi - lo) * x : hi - (hi - lo) * x;
        return { min: c, max: c, c, evo: true };
    }
    return { min: lo, max: hi, c: (lo + hi) / 2, evo: false };
}
/* Segments chronométrés de la course active (toutes séries) */
function regSegs(s) {
    const out = [];
    P().forEach((per, p) => {
        const rows = psgRows(s, p), ref = psgRef(s, p);
        rows.forEach(q => {
            if (q.dt == null || !(q.dd > 0))
                return;
            const x = isDist() ? (q.cum - q.dd / 2) / per.dist : (q.t - q.dt / 2) / per.dur;
            const xx = Math.max(0, Math.min(1, x)), A = s.vma ? attRef(s, p, xx) : null;
            out.push({ p, d0: r2(q.cum - q.dd), d1: q.cum, t0: r2(q.t - q.dt), t1: q.t, dt: q.dt, dd: q.dd, v: q.v, pct: q.pct, pace: q.dt / q.dd * 100, x: xx, pj: ref.pj, A, fx: q.fx || "" });
        });
    });
    return out;
}
/* Indicateurs de régularité (course active). Distances inégales : allures normalisées (s / 100 m) et vitesses. */
function regStats(s) {
    const G = regSegs(s), n = G.length, R = REG(), tol = +CTS().ctTol;
    const base = { n, ok: n >= 2 };
    if (!base.ok)
        return base;
    const sT = G.reduce((a, g) => a + g.dt, 0), sD = G.reduce((a, g) => a + g.dd, 0), vm = sD / sT * 3.6;
    const eq = G.every(g => Math.abs(g.dd - G[0].dd) < 1), paces = G.map(g => g.pace), mp = rgMean(paces);
    const sd = Math.sqrt(paces.reduce((a, x) => a + (x - mp) * (x - mp), 0) / n), cv = sd / mp * 100;
    const vs = G.map(g => g.v), mv = rgMean(vs), pos = G.map((g, i) => n > 1 ? i / (n - 1) : 0), mx = rgMean(pos);
    const sxx = pos.reduce((a, x) => a + (x - mx) * (x - mx), 0), sxy = pos.reduce((a, x, i) => a + (x - mx) * (vs[i] - mv), 0), slope = sxx ? sxy / sxx : 0;
    const chg = slope / mv * 100; /* variation de vitesse du début à la fin, droite d'ajustement (%) */
    const k3 = Math.max(1, Math.floor(n / 3)), vA = rgMean(vs.slice(0, k3)), vB = rgMean(vs.slice(-k3)), evo = (vB - vA) / vA * 100;
    let lab = Math.abs(chg) <= R.stab && cv <= R.cv ? "reg" : chg >= R.stab ? "prog" : chg <= -R.stab ? "deg" : "var";
    if (lab === "deg" && vs[0] > mv * 1.08)
        lab = "degR";
    const exp = attStr(s) || "reg", fam = lab === "degR" ? "deg" : lab, conf = fam === exp;
    let zN = 0, zT = 0, pN = 0, pK = 0, eA = [], eP = [];
    if (s.vma)
        G.forEach(g => {
            if (g.pct == null || !g.A)
                return;
            const half = (g.A.max - g.A.min) / 2;
            if (Math.abs(g.pct - g.A.c) <= half + tol) {
                zN++;
                zT += g.dt;
            }
            eA.push(g.pct - g.A.c);
            if (g.pj != null) {
                pK++;
                if (Math.abs(g.pct - g.pj) <= tol)
                    pN++;
                eP.push(g.pct - g.pj);
            }
        });
    return Object.assign(base, { G, eq, sT, sD, vm, pct: s.vma ? vm / s.vma * 100 : null, mt: eq ? rgMean(G.map(g => g.dt)) : null, tMin: eq ? Math.min(...G.map(g => g.dt)) : null, tMax: eq ? Math.max(...G.map(g => g.dt)) : null,
        mp, pMin: Math.min(...paces), pMax: Math.max(...paces), amp: Math.max(...paces) - Math.min(...paces), sd, cv, vMin: Math.min(...vs), vMax: Math.max(...vs), chg, evo, lab, exp, conf,
        zN, zT, zP: s.vma ? zN / n * 100 : null, pN, pK, pP: pK ? pN / pK * 100 : null, eAm: eA.length ? rgMean(eA) : null, eAa: eA.length ? rgMean(eA.map(Math.abs)) : null, ePm: eP.length ? rgMean(eP) : null, ePa: eP.length ? rgMean(eP.map(Math.abs)) : null });
}
function regLabel(R) { return R && R.ok ? STR_LAB[R.lab] : "non mesurable"; }
/* Graphique : allure attendue (bande ou droite qui suit la stratégie), projet (tirets), réalisé (segments) — en % VMA, sinon en km/h */
function regChart(s, R) {
    const G = R.G, useP = !!s.vma, W = 640, H = 230, L = 46, Rm = 12, T = 14, B = 34;
    const xs = [], per = P();
    let off = 0;
    const offs = per.map((pp, p) => { const segs = G.filter(g => g.p === p), end = segs.length ? Math.max(...segs.map(g => g.d1)) : 0, o = off; off += end; return { o, end }; });
    const X0 = 0, X1 = Math.max(1, off), val = g => useP ? g.pct : g.v;
    const ys = G.map(val);
    if (useP)
        G.forEach(g => { if (g.A) {
            ys.push(g.A.min, g.A.max);
        } if (g.pj != null)
            ys.push(g.pj); });
    let y0 = Math.floor((Math.min(...ys) - 4) / 5) * 5, y1 = Math.ceil((Math.max(...ys) + 4) / 5) * 5;
    if (y1 - y0 < 15)
        y1 = y0 + 15;
    const sx = d => L + (d - X0) / (X1 - X0) * (W - L - Rm), sy = v => T + (y1 - v) / (y1 - y0) * (H - T - B);
    let g = "";
    for (let k = 0; k <= 4; k++) {
        const v = y0 + (y1 - y0) * k / 4, y = sy(v);
        g += `<line x1="${L}" x2="${W - Rm}" y1="${y}" y2="${y}" stroke="#E3EBF5" stroke-width="1"/><text x="${L - 6}" y="${y + 4}" font-size="11" text-anchor="end" fill="#45607F">${Math.round(v)}</text>`;
    }
    for (let k = 0; k <= 4; k++) {
        const d = X0 + (X1 - X0) * k / 4;
        g += `<text x="${sx(d)}" y="${H - 16}" font-size="11" text-anchor="middle" fill="#45607F">${Math.round(d)} m</text>`;
    }
    g += `<text x="${L}" y="${H - 2}" font-size="11" fill="#45607F">${useP ? "% de VMA" : "km/h"} · distance cumulée</text>`;
    /* attendu : bande (fourchette) ou droite évolutive, série par série */
    if (useP)
        per.forEach((pp, p) => {
            const o = offs[p];
            if (!o.end)
                return;
            const a0 = attRef(s, p, 0), a1 = attRef(s, p, 1), xa = sx(o.o), xb = sx(o.o + o.end);
            if (a0.evo)
                g += `<polygon points="${xa},${sy(a0.c + 1.5)} ${xb},${sy(a1.c + 1.5)} ${xb},${sy(a1.c - 1.5)} ${xa},${sy(a0.c - 1.5)}" fill="#BFE6C0" stroke="#2E8B3A" stroke-width="1"/>`;
            else {
                const lo = a0.min, hi = a0.max === a0.min ? a0.min + 0.01 : a0.max, top = sy(hi + (a0.max === a0.min ? 1.5 : 0)), bot = sy(lo - (a0.max === a0.min ? 1.5 : 0));
                g += `<rect x="${xa}" y="${top}" width="${xb - xa}" height="${Math.max(2, bot - top)}" fill="#BFE6C0" stroke="#2E8B3A" stroke-width="1"/>`;
            }
            const pj = psgRef(s, p).pj;
            if (pj != null)
                g += `<line x1="${xa}" x2="${xb}" y1="${sy(pj)}" y2="${sy(pj)}" stroke="#0062C4" stroke-width="2.5" stroke-dasharray="7 5"/>`;
            if (p > 0)
                g += `<line x1="${xa}" x2="${xa}" y1="${T}" y2="${H - B}" stroke="#9AA7BD" stroke-dasharray="3 3"/><text x="${xa + 3}" y="${T + 10}" font-size="11" fill="#45607F">${isDist() ? "F" : "S"}${p + 1}</text>`;
        });
    /* réalisé : vitesse moyenne de chaque segment (pas une vitesse instantanée) */
    const mids = [];
    G.forEach(q => { const o = offs[q.p].o, xa = sx(o + q.d0), xb = sx(o + q.d1), y = sy(val(q)); mids.push(`${(xa + xb) / 2},${y}`);
        g += `<line x1="${xa + 1}" x2="${xb - 1}" y1="${y}" y2="${y}" stroke="#E07000" stroke-width="5" stroke-linecap="round"><title>${fmt(q.dd, 0)} m en ${fmt(q.dt, 1)} s · ${fmt(q.v, 1)} km/h${q.pct != null ? " · " + Math.round(q.pct) + " %" : ""}</title></line>`; });
    g += `<polyline points="${mids.join(" ")}" fill="none" stroke="#E07000" stroke-width="1.2" opacity=".55"/>`;
    return `<svg class="rg-chart" viewBox="0 0 ${W} ${H}" role="img" aria-label="Allure de ${esc(s.prenom)} : ${esc(regLabel(R))}">${g}</svg>
    <div class="rg-leg">${useP ? `<span><i style="background:#BFE6C0;border:1px solid #2E8B3A"></i>Attendu (${attStr(s) ? STR_ATT[attStr(s)] : "fourchette"})</span><span><i style="border-top:3px dashed #0062C4;height:0"></i>Projet</span>` : ""}<span><i style="background:#E07000;height:5px;border-radius:3px"></i>Réalisé (moyenne par segment)</span></div>`;
}
function regSpark(s, R) {
    if (!R || !R.ok)
        return "";
    const vals = R.G.map(g => s.vma ? g.pct : g.v), lo = Math.min(...vals), hi = Math.max(...vals), span = Math.max(hi - lo, 1), n = vals.length;
    const pts = vals.map((v, i) => `${4 + i * (112 / Math.max(1, n - 1))},${26 - (v - lo) / span * 22}`).join(" ");
    return `<svg class="rg-spark" viewBox="0 0 120 30" aria-hidden="true"><polyline points="${pts}" fill="none" stroke="#E07000" stroke-width="2"/></svg>`;
}
function regIndHtml(s, R) {
    const it = (l, v) => `<div class="it"><div class="l">${l}</div><div class="v">${v}</div></div>`;
    return `<div class="rg-ind">
      ${it("Stratégie observée", `${esc(STR_LAB[R.lab])}`)}
      ${it("Stratégie attendue", `${STR_ATT[R.exp]}${R.conf ? " ✓" : ""}`)}
      ${it("Segments chronométrés", R.n)}
      ${it("Vitesse moyenne", fmt(R.vm, 1) + " km/h" + (R.pct != null ? " · " + Math.round(R.pct) + " %" : ""))}
      ${R.eq ? it("Temps moyen par " + (isDist() ? "tour" : "plot"), fmt(R.mt, 1) + " s") + it("Temps mini / maxi", fmt(R.tMin, 1) + " / " + fmt(R.tMax, 1) + " s") : it("Allure moyenne", fmt(R.mp, 1) + " s / 100 m") + it("Allure mini / maxi", fmt(R.pMin, 1) + " / " + fmt(R.pMax, 1) + " s / 100 m")}
      ${it("Amplitude", fmt(R.amp, 1) + " s / 100 m")}
      ${it("Écart-type", fmt(R.sd, 1) + " s / 100 m")}
      ${it("Coefficient de variation", fmt(R.cv, 1) + " %")}
      ${it("Vitesse mini / maxi", fmt(R.vMin, 1) + " / " + fmt(R.vMax, 1) + " km/h")}
      ${it("Évolution début → fin", (R.chg > 0 ? "+" : "") + fmt(R.chg, 1) + " %")}
      ${R.zP != null ? it("Segments dans l'attendu", Math.round(R.zP) + " % · ≈ " + fmtT(R.zT, false)) : ""}
      ${R.pP != null ? it("Segments à l'allure du projet", Math.round(R.pP) + " %") : ""}
      ${R.eAm != null ? it("Écart moyen à l'attendu", (R.eAm > 0 ? "+" : "") + fmt(R.eAm, 1) + " pts (|" + fmt(R.eAa, 1) + "|)") : ""}
      ${R.ePm != null ? it("Écart moyen au projet", (R.ePm > 0 ? "+" : "") + fmt(R.ePm, 1) + " pts (|" + fmt(R.ePa, 1) + "|)") : ""}
    </div>`;
}
/* Instantané archivé (indépendant des réglages ultérieurs) */
function regSnap(s) { try { const R = regStats(s); return R.ok ? { n: R.n, cv: Math.round(R.cv * 10) / 10, chg: Math.round(R.chg * 10) / 10, vm: Math.round(R.vm * 100) / 100, lab: R.lab, exp: R.exp, zP: R.zP != null ? Math.round(R.zP) : null, stab: REG().stab, cvT: REG().cv } : null; }
catch (e) {
    return null;
} }
'''
sub("""/* ===================== 8.1 · Cockpit « Ma leçon du jour » ===================== */""", CORE + """/* ===================== 8.1 · Cockpit « Ma leçon du jour » ===================== */""")

# ---------- Écran Passages & régularité ----------
sub("""    $("#main").innerHTML = sectHeader() + `<section class="panel">
    <div class="row between"><h2>⏱ Temps de passage · ${esc(course().name)}</h2></div>""", """    const RG = REG(), cl = list.map(x => ({ s: x, R: regStats(x) })), anyR = cl.some(x => x.R.ok);
    const clsTab = `<section class="panel"><div class="row between"><h2>📈 Régularité de la classe · ${esc(course().name)}</h2>
      <div class="row" style="gap:6px"><label class="row" style="gap:4px">Stable si début → fin ≤ ±<input type="number" data-regk="stab" value="${RG.stab}" min="0" max="50" step="0.5" style="width:62px"> %</label><label class="row" style="gap:4px">Régulière si CV ≤ <input type="number" data-regk="cv" value="${RG.cv}" min="0" max="50" step="0.5" style="width:62px"> %</label></div></div>
      <p class="ck-sub">Calculé sur les segments chronométrés (au moins 2). CV = coefficient de variation de l'allure ; « début → fin » = variation de vitesse sur la droite d'ajustement. Seuils réglables : ce ne sont pas des seuils de réussite. Le temps passé dans l'attendu est une estimation fondée sur les segments observés.</p>
      ${anyR ? `<div class="tablewrap"><table><thead><tr><th>Élève</th><th class="r">Segments</th><th class="r">Vitesse moy.</th><th class="r">CV</th><th class="r">Amplitude</th><th class="r">Début → fin</th><th class="r">Dans l'attendu</th><th>Stratégie observée</th><th>Allure</th></tr></thead><tbody>
      ${cl.map(({ s: x, R }) => `<tr><td><button class="btn small ghost" data-action="psgSel" data-sid="${x.id}">${esc(x.prenom)} ${esc(x.nom)}</button></td>${R.ok ? `<td class="r">${R.n}</td><td class="r">${fmt(R.vm, 1)} km/h${R.pct != null ? "<br><span class='hint'>" + Math.round(R.pct) + " %</span>" : ""}</td><td class="r">${fmt(R.cv, 1)} %</td><td class="r">${fmt(R.amp, 1)} s/100 m</td><td class="r">${(R.chg > 0 ? "+" : "") + fmt(R.chg, 1)} %</td><td class="r">${R.zP != null ? Math.round(R.zP) + " %" : "—"}</td><td><span class="rg-lab">${esc(STR_LAB[R.lab])}</span>${R.exp !== "reg" || !R.conf ? `<br><span class="ck-sub">attendu : ${STR_ATT[R.exp]}${R.conf ? " ✓" : ""}</span>` : ""}</td><td>${regSpark(x, R)}</td>` : `<td colspan="8" class="hint">${R.n ? R.n + " segment chronométré : régularité non mesurable" : "non mesurable : pas de temps de passage"}</td>`}</tr>`).join("")}
      </tbody></table></div>` : `<p class="empty">Aucun élève n'a encore au moins deux segments chronométrés sur cette course.</p>`}</section>`;
    const one = sel ? regStats(sel) : null;
    const curId = course().id, multi = sel ? S.settings.courses.map(c => withCourse(c.id, () => { const R = regStats(sel); return R.ok ? `<tr><td>${esc(c.name)}${c.id === curId ? " · <b>active</b>" : ""}</td><td class="r">${R.n}</td><td class="r">${fmt(R.vm, 1)} km/h</td><td class="r">${fmt(R.cv, 1)} %</td><td class="r">${(R.chg > 0 ? "+" : "") + fmt(R.chg, 1)} %</td><td class="r">${R.zP != null ? Math.round(R.zP) + " %" : "—"}</td><td>${esc(STR_LAB[R.lab])}</td></tr>` : ""; })).join("") : "";
    const detail = sel ? `<section class="panel"><h2>📈 Régularité · ${esc(sel.prenom)} ${esc(sel.nom)}</h2>${one && one.ok ? regChart(sel, one) + regIndHtml(sel, one) : `<p class="ck-sub">Régularité non mesurable : il faut au moins deux segments chronométrés.</p>`}
      ${multi ? `<h3>Toutes les courses de la séance</h3><div class="tablewrap"><table><thead><tr><th>Course</th><th class="r">Segments</th><th class="r">Vitesse moy.</th><th class="r">CV</th><th class="r">Début → fin</th><th class="r">Dans l'attendu</th><th>Stratégie</th></tr></thead><tbody>${multi}</tbody></table></div>` : ""}</section>` : "";
    $("#main").innerHTML = sectHeader() + clsTab + detail + `<section class="panel">
    <div class="row between"><h2>⏱ Temps de passage · ${esc(course().name)}</h2></div>""")
sub("""["passages", "⏱ Temps de passage", "bilans"]""", """["passages", "⏱ Passages & régularité", "bilans"]""")
sub("""["bilans", "passages", "⏱ Temps de passage", "Tous les passages chronométrés, élève par élève"]""", """["bilans", "passages", "⏱ Passages & régularité", "Temps de passage, régularité, stratégies, graphiques d'allure"]""")

# ---------- Réglages des seuils ----------
sub("""    if (d.cttol) {""", """    if (d.regk) {
        const v = parseNum(t.value);
        REG()[d.regk] = v == null || v < 0 ? 0 : Math.min(50, v);
        persist();
        renderPassages();
        return;
    }
    if (d.cttol) {""")

# ---------- Stratégie attendue dans les attendus ----------
sub("""        if (k === "note")
            o.note = String(t.value || "").slice(0, 200);""", """        if (k === "note")
            o.note = String(t.value || "").slice(0, 200);
        else if (k === "str")
            o.str = STR_ATT[t.value] ? t.value : null;""")
sub("""        if (!ctRng(o) && !o.note) {""", """        if (!ctRng(o) && !o.note && !o.str) {""")
sub("""      <input type="text" class="nt" data-att="${lvl}" data-key="${esc(key || "")}" data-k="note" value="${esc(o && o.note || "")}" placeholder="Objectif, consigne, stratégie…" aria-label="${esc(lab)} : objectif">""",
    """      <select class="sg" data-att="${lvl}" data-key="${esc(key || "")}" data-k="str" aria-label="${esc(lab)} : stratégie attendue"><option value="">Stratégie : —</option>${Object.keys(STR_ATT).map(k2 => `<option value="${k2}" ${o && o.str === k2 ? "selected" : ""}>${STR_ATT[k2]}</option>`).join("")}</select>
      <input type="text" class="nt" data-att="${lvl}" data-key="${esc(key || "")}" data-k="note" value="${esc(o && o.note || "")}" placeholder="Objectif, consigne…" aria-label="${esc(lab)} : objectif">""")
sub("""<div class="ct-att-grid"><div class="ct-att-row"><span class="h">Niveau</span><span class="h">Min %</span><span class="h">Max %</span><span class="h hn">Objectif · consigne</span><span></span></div>""",
    """<div class="ct-att-grid"><div class="ct-att-row"><span class="h">Niveau</span><span class="h">Min %</span><span class="h">Max %</span><span class="h hn">Stratégie attendue</span><span class="h hn">Objectif · consigne</span><span></span></div>""")
sub(""".ct-att-row{display:grid;grid-template-columns:minmax(120px,1.2fr) 90px 90px minmax(140px,2fr) 44px;gap:6px;align-items:center}""",
    """.ct-att-row{display:grid;grid-template-columns:minmax(110px,1.1fr) 76px 76px minmax(150px,1.2fr) minmax(130px,1.6fr) 44px;gap:6px;align-items:center}
.ct-att-row select{width:100%;min-width:0}""")
sub("""@media (max-width:620px){.ct-att-row{grid-template-columns:1fr 64px 64px 44px}.ct-att-row .nt{grid-column:1/-1;order:5}.ct-att-row .hn{display:none}}""",
    """@media (max-width:620px){.ct-att-row{grid-template-columns:1fr 64px 64px 44px}.ct-att-row .nt{grid-column:1/-1;order:6}.ct-att-row .sg{grid-column:1/-1;order:5}.ct-att-row .hn{display:none}}""")
sub("""    <p class="ck-sub">En % de VMA, une valeur ou une fourchette (ex. 80 à 90). Priorité""", """    <p class="ck-sub">En % de VMA, une valeur ou une fourchette (ex. 80 à 90), et si besoin une stratégie attendue (les graphiques d'allure la suivent). Priorité""")
# élève : stratégie attendue
sub("""    ${notes.length ? `<p>${notes.map(esc).join(" · ")}</p>` : ""}
    ${R.cv && R.cv.st === "valide" ? `<p class="chip good">✓ Ton projet est validé par ton enseignant.</p>` : ""}""",
    """    ${attStr(s) ? `<p>Stratégie attendue : <b>${STR_ATT[attStr(s)]}</b>.</p>` : ""}
    ${notes.length ? `<p>${notes.map(esc).join(" · ")}</p>` : ""}
    ${R.cv && R.cv.st === "valide" ? `<p class="chip good">✓ Ton projet est validé par ton enseignant.</p>` : ""}""")

# ---------- Pilotage : colonne Régularité ----------
sub("""          <td>${(() => { const n = psgCount(s); return n ? `<span class="ct-v">${n}</span><span class="ct-src">segment(s) chronométré(s)</span><button class="btn small ghost" data-action="go" data-view="bilans" data-sub="passages" data-psg="${s.id}">⏱ Détail</button>` : `<span class="ct-src">non mesurable : pas de temps de passage</span>`; })()}</td>""",
    """          <td>${(() => { const RG = regStats(s); return RG.ok ? `<span class="ct-v">CV ${fmt(RG.cv, 1)} %</span><span class="ct-src">${esc(STR_LAB[RG.lab])}${RG.exp !== "reg" ? (RG.conf ? " ✓" : " · attendu : " + STR_ATT[RG.exp]) : ""}</span><button class="btn small ghost" data-action="go" data-view="bilans" data-sub="passages" data-psg="${s.id}">📈 Détail</button>` : RG.n ? `<span class="ct-src">1 segment : non mesurable</span>` : `<span class="ct-src">non mesurable : pas de temps de passage</span>`; })()}</td>""")

# ---------- Archivage ----------
sub("""            results: list.map(s => { const e = evalCurrent(s); return { ct: ctSnap(s), psg: psgSnap(s), sid: s.id,""",
    """            results: list.map(s => { const e = evalCurrent(s); return { ct: ctSnap(s), psg: psgSnap(s), rg: regSnap(s), sid: s.id,""")
sub("""<td class="r">${psgArchCount(r) ? psgArchCount(r) : `<span class="hint">non mesurable</span>`}</td></tr>`).join("")}""",
    """<td class="r">${psgArchCount(r) ? psgArchCount(r) + (r.rg ? `<br><span class="hint">${esc(STR_LAB[r.rg.lab] || "")} · CV ${fmt(r.rg.cv, 1)} %</span>` : "") : `<span class="hint">non mesurable</span>`}</td></tr>`).join("")}""")

sub('Version 8.3.0-alpha · ⓘ', 'Version 8.4.0-alpha · ⓘ')
sub('version: "8.3.0-alpha", date: "9 décembre 2026"', 'version: "8.4.0-alpha", date: "9 décembre 2026"')
open(p, "w", encoding="utf-8").write(s)
print("ok")
