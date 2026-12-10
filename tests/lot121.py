# 8.8.1 · Classes & élèves simplifié : contrats dans le tableau, groupes et équipes sous le tableau ;
# projet pour toute la course par défaut (détail par série à la demande) ; « J'anime » dans J'observe (élève).
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)

# ---------- A. Groupes & équipes sous le tableau ----------
sub('''SECT.u1 = { ico: "👥", t: "Mes élèves", grp: true, tabs: [["eleves", "👥 Classes & élèves", "prep"], ["groupes", "🤝 Groupes & équipes", "prep"], ["obs", "👀 Observation", "prep"],''','''SECT.u1 = { ico: "👥", t: "Mes élèves", grp: true, tabs: [["eleves", "👥 Classes & élèves", "prep"], ["obs", "👀 Observation", "prep"],''')
sub('''    eleves: [["prep", "eleves", "👥 Classes & élèves", "Créer, importer, présences (absents, inaptes), VMA, santé"], ["prep", "groupes", "🤝 Groupes & équipes", "Équipes équilibrées, groupes de niveau, selon un besoin, au hasard ou libres"],''','''    eleves: [["prep", "eleves", "👥 Classes & élèves", "Élèves, présences, VMA, contrats (attendu, projet, forme du jour), groupes et équipes"],''')
sub('''ui.sub === "groupes" ? renderGroupes :''','''ui.sub === "groupes" ? () => { ui.sub = "eleves"; renderEleves(); setTimeout(() => { const g = $("#grp"); if (g)
    g.scrollIntoView(); }, 30); } :''')
sub('''    <div class="row"><button class="btn primary" data-action="addStudent">Ajouter un élève</button></div>
  </section>`;
}''','''    <div class="row"><button class="btn primary" data-action="addStudent">Ajouter un élève</button></div>
  </section>
  <section class="panel" id="grp"><h2>🤝 Groupes & équipes · ${esc(c.name)}</h2>
      ${groupFormHtml()}
      <div id="teamPreview">${teamBoardHtml()}</div>
  </section>`;
}''')

# ---------- B. Contrats dans le tableau ----------
sub('''function renderEleves() {
    const c = cls();
    const st0 = c.students, st = stuSorted(st0), SC = S.settings.stuCols = S.settings.stuCols || { sante: true, ruf: false }, sa = SC.sante, rf = SC.ruf;
    const ncol = 8 + (sa ? 4 : 0) + (rf ? 5 : 0);''','''/* 8.8.1 · Contrats dans le tableau des élèves (course active) : attendu, projet pour toute la course, forme du jour */
function ctAttTxt(o) { const g = ctRng(o); return g ? (g.min === g.max ? fmt(g.min, 0) : fmt(g.min, 0) + "-" + fmt(g.max, 0)) : ""; }
function ctWhole(sid) { const r = race(), t = (r.targets || {})[sid] || []; const v = P().map((_, i) => t[i]); return v.length && v.every(x => x != null && x !== "" && +x === +v[0]) ? +v[0] : null; }
function ctOwnAny(sid) { const r = race(); return [(r.targets || {})[sid], (r.plotTargets || {})[sid], (r.timeTargets || {})[sid]].some(a => a && a.some(x => x != null && x !== "")); }
function ctEquiv(s, pct) {
    if (pct == null || !s.vma)
        return "";
    if (isDist())
        return P().map(q => q.dist ? mmss(q.dist / (s.vma * pct / 100 / 3.6)) : "–").join(" · ");
    const L = P().map(q => roundPl(plotsIn(s.vma, pct, q.dur)));
    return L.every(x => x === L[0]) ? `≈ ${fp(L[0])} plots par série` : L.map((x, i) => `S${i + 1} ${fp(x)}`).join(" · ") + " plots";
}
function ctBarHtml() {
    const C = S.settings.courses;
    return `<div class="ct-bar row" style="gap:8px;align-items:flex-end;margin:6px 0">
      <label class="f" style="max-width:260px">🎯 Contrats pour la course<select id="ctCourse">${C.map(c => `<option value="${c.id}" ${c.id === course().id ? "selected" : ""}>${esc(c.name)} · ${esc(courseSummary(c))}</option>`).join("")}</select></label>
      <span class="hint">${imposed() ? "Contrat imposé : chacun court à l'attendu." : "Attendu = ce que vous demandez (% VMA, ex. 85 ou 80-90). Projet = ce que l'élève choisit, pour toute la course. Forme du jour = cibles à −10 %."}</span>
      <button class="btn small" data-action="go" data-view="projet" data-sub="contrats">⚙ Individualiser (série par série, validation, suivi)</button></div>`;
}
function ctCellsHtml(s) {
    const A = (ctRace().att.s || {})[s.id], a0 = ctAtt(s, 0), w = ctWhole(s.id), own = ctOwnAny(s.id), per = own && w == null;
    const q0 = ctProj(s, 0), auto = targetPct(s.id, 0), shown = w != null ? w : (q0 && !per ? q0.v : null);
    return `<td><input type="text" inputmode="decimal" data-catt="${s.id}" value="${esc(ctAttTxt(A))}" placeholder="${a0 && a0.min != null ? ctFmtR(a0).replace(" %", "") + " (" + a0.src + ")" : ""}" style="width:110px" aria-label="Attendu en % de VMA pour ${esc(s.prenom)}"></td>
      <td>${imposed() ? `<span class="hint">imposé</span>` : per ? `<button class="btn small ghost" data-action="go" data-view="projet" data-sub="contrats" title="Projet saisi série par série">${ctFmtL(P().map((_, i) => { const q = ctProj(s, i); return q ? q.v : null; }))}</button>` : `<input type="number" inputmode="decimal" data-cproj="${s.id}" value="${shown != null ? Math.round(shown) : ""}" placeholder="${auto != null ? "auto " + Math.round(auto) : ""}" min="30" max="140" style="width:80px" aria-label="Projet de ${esc(s.prenom)} en % de VMA, toute la course">${(shown != null || auto != null) && s.vma ? `<small class="hint" style="display:block">${ctEquiv(s, shown != null ? shown : auto)}</small>` : ""}`}</td>
      <td class="c"><input type="checkbox" data-forme="${s.id}" ${isForme(s.id) ? "checked" : ""} aria-label="Forme du jour (−10 %) pour ${esc(s.prenom)}"></td>`;
}
function renderEleves() {
    const c = cls();
    const st0 = c.students, st = stuSorted(st0), SC = S.settings.stuCols = S.settings.stuCols || { sante: true, ruf: false }, sa = SC.sante, rf = SC.ruf;
    const ncol = 11 + (sa ? 4 : 0) + (rf ? 5 : 0);''')
sub('''    <div class="tablewrap"><table class="stu-t">''','''    ${ctBarHtml()}
    <div class="tablewrap"><table class="stu-t">''')
# en-tête : après la colonne VMA
import re
m=re.search(r'<th>VMA[^<]*(<[^>]*>[^<]*</[^>]*>)?[^<]*</th>', s[s.index('<table class="stu-t">'):s.index('<table class="stu-t">')+4000])
assert m, 'th VMA'
th=m.group(0)
sub(th, th+'''<th title="Ce que vous demandez, en % de VMA">🎯 Attendu<br><small>% VMA</small></th><th title="Ce que l'élève choisit, pour toute la course">📝 Projet élève<br><small>% VMA · toute la course</small></th><th title="Petite forme aujourd'hui : cibles à −10 %">💪 Forme<br><small>du jour</small></th>''')
sub('''value="${(_a = s.vma) !== null && _a !== void 0 ? _a : ""}" step="0.5" min="5" max="25"></td>''','''value="${(_a = s.vma) !== null && _a !== void 0 ? _a : ""}" step="0.5" min="5" max="25"></td>
        ${ctCellsHtml(s)}''')
# saisies
sub('''    if (d.pjp != null && d.pjp !== "") {''','''    if (t.id === "ctCourse") {
        if (S.settings.courses.some(c => c.id === t.value))
            S.currentCourseId = t.value;
        persist();
        render();
        return;
    }
    if (d.catt) {
        const R = ctRace(), sid = d.catt, v = String(t.value).replace(/%/g, "").trim();
        R.att.s = R.att.s || {};
        if (!v)
            delete R.att.s[sid];
        else {
            const n = v.split(/\\s*(?:-|–|à|a)\\s*/).map(x => parseNum(x)).filter(x => x != null && !isNaN(x));
            if (!n.length || n.some(x => x < 30 || x > 140)) {
                toast("Attendu en % de VMA, entre 30 et 140 (ex. 85 ou 80-90).");
                return;
            }
            R.att.s[sid] = { min: Math.min.apply(null, n), max: Math.max.apply(null, n) };
        }
        persist();
        const sy = scrollY;
        render();
        scrollTo(0, sy);
        return;
    }
    if (d.cproj) {
        const sid = d.cproj, r = race(), v = parseNum(t.value);
        if (imposed())
            return;
        ctTrace(sid);
        ["targets", "plotTargets", "timeTargets"].forEach(k => { r[k] = r[k] || {}; delete r[k][sid]; });
        if (String(t.value).trim() !== "") {
            if (v == null || v < 30 || v > 140) {
                toast("Projet en % de VMA, entre 30 et 140.");
                return;
            }
            r.targets[sid] = P().map(() => Math.round(v * 10) / 10);
        }
        persist();
        const sy = scrollY;
        render();
        scrollTo(0, sy);
        return;
    }
    if (d.forme) {
        toggleForme(d.forme);
        return;
    }
    if (d.pjall) {
        const sid = d.pjall, r = race(), v = String(t.value).trim(), n = P().length;
        ctTrace(sid);
        ["targets", "plotTargets", "timeTargets"].forEach(k => { r[k] = r[k] || {}; delete r[k][sid]; });
        if (v !== "") {
            if (d.u === "pct") {
                const x = parseNum(v);
                if (x != null && x >= 20 && x <= 150)
                    r.targets[sid] = Array.from({ length: n }, () => Math.round(x * 10) / 10);
            }
            else if (d.u === "pl") {
                const x = parseNum(v);
                if (x != null && x >= 0)
                    r.plotTargets[sid] = Array.from({ length: n }, () => roundPl(x));
            }
            else if (d.u === "t") {
                const x = parseTime(v);
                if (x > 0)
                    r.timeTargets[sid] = Array.from({ length: n }, () => Math.round(x));
            }
        }
        persist();
        const sy = scrollY;
        render();
        scrollTo(0, sy);
        return;
    }
    if (d.pjp != null && d.pjp !== "") {''')

# ---------- C. Projet (écran Contrats) : toute la course par défaut, série par série sur demande ----------
sub('''function pjCellsHtml(s, v) {
    const dist = isDist(), r = race();''','''function pjCellsHtml(s, v) {
    const L = P(), sameD = L.every(q => (isDist() ? q.dist : q.dur) === (isDist() ? L[0].dist : L[0].dur)), same = v.every(x => x === v[0]);
    if (!(ui.pjSer || {})[s.id] && same && L.length) {
        const pct = v[0], own = ctProj(s, 0), r = race();
        let mid = "";
        if (sameD) {
            if (isDist()) {
                const tt = ((r.timeTargets || {})[s.id] || [])[0], sec = tt > 0 ? tt : (s.vma && pct ? L[0].dist / (s.vma * pct / 100 / 3.6) : null);
                mid = `<label class="pj-in"><input type="text" inputmode="numeric" data-pjall="${s.id}" data-u="t" value="${sec ? mmss(sec) : ""}" placeholder="m:s" aria-label="Temps visé ${esc(s.prenom)}, toute la course"><small>temps</small></label><span aria-hidden="true">⇄</span>`;
            }
            else {
                const pl = ownPlotTarget(s.id, 0), plv = pl != null ? pl : (s.vma && pct != null ? roundPl(plotsIn(s.vma, pct, L[0].dur)) : null);
                mid = `<label class="pj-in"><input type="number" inputmode="decimal" data-pjall="${s.id}" data-u="pl" value="${plv != null ? plv : ""}" min="0" step="${step()}" aria-label="Plots ${esc(s.prenom)}, chaque série"><small>plots</small></label><span aria-hidden="true">⇄</span>`;
            }
        }
        return `<div class="pj-ser"><div class="pj-r"><span class="pj-l">Toute la course</span>${mid}<label class="pj-in"><input type="number" inputmode="decimal" data-pjall="${s.id}" data-u="pct" value="${pct != null ? Math.round(pct) : ""}" min="30" max="140" aria-label="% de VMA ${esc(s.prenom)}, toute la course"><small>% VMA</small></label>${own ? "" : `<small class="pj-auto">auto</small>`}</div>
      ${!sameD && pct != null && s.vma ? `<small class="hint">${ctEquiv(s, pct)}</small>` : ""}${s.vma ? `<small class="hint">VMA ${fmt(s.vma)} km/h</small>` : `<small class="chip warn">VMA manquante : % non calculable</small>`}
      ${L.length > 1 ? `<button class="btn small ghost" data-action="pjSerT" data-sid="${s.id}">▾ Série par série</button>` : ""}</div>`;
    }
    return pjCellsSer(s, v) + (L.length > 1 && same ? `<button class="btn small ghost" data-action="pjSerT" data-sid="${s.id}">▴ Toute la course</button>` : "");
}
function pjCellsSer(s, v) {
    const dist = isDist(), r = race();''')
sub('''        case "pjDet":''','''        case "pjSerT":
            ui.pjSer = ui.pjSer || {};
            ui.pjSer[el.dataset.sid] = !ui.pjSer[el.dataset.sid];
            render();
            break;
        case "obsAnim":
            ui.animer = true;
            go("course");
            break;
        case "pjDet":''')
sub('''    <p class="hint">Chaque élève choisit son projet (sur sa tablette ou avec vous). Saisissez ${isDist() ? "le <b>temps visé</b>" : "le <b>nombre de plots</b>"} ou le <b>% de VMA</b> : l'autre valeur se calcule d'après la VMA de l'élève.''','''    <p class="hint">Chaque élève choisit son projet (sur sa tablette ou avec vous), <b>pour toute la course</b> ; « ▾ Série par série » ouvre le détail si besoin. Saisissez ${isDist() ? "le <b>temps visé</b>" : "le <b>nombre de plots</b>"} ou le <b>% de VMA</b> : l'autre valeur se calcule d'après la VMA de l'élève.''')

# ---------- D. J'observe (élève) : mode « J'anime » ----------
sub('''        <button class="ep2-ob" data-action="go" data-view="observer" ${today ? "" : "disabled"}><b>🔎 Observer</b><span>avec les critères des piliers</span></button>''','''        <button class="ep2-ob" data-action="obsAnim" ${today ? "" : "disabled"}><b>🎯 J'anime</b><span>grandes tuiles, plein écran, pour relever sans se tromper</span></button>
        <button class="ep2-ob" data-action="go" data-view="observer" ${today ? "" : "disabled"}><b>🔎 Observer</b><span>avec les critères des piliers</span></button>''')

sub('Version 8.8.0-alpha · ⓘ','Version 8.8.1-alpha · ⓘ')
sub('version: "8.8.0-alpha", date: "10 décembre 2026"','version: "8.8.1-alpha", date: "10 décembre 2026"')
open(p,'w',encoding='utf-8').write(s); print('ok', th)
