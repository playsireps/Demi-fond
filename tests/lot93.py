#!/usr/bin/env python3
"""8.5.0-alpha · Lot W (Échauffement) : menu Échauffement de l'enseignant (suggestions, ajouts, exercices personnels),
imposé à tous ou choisi par l'élève dans son carnet parmi une présélection ; catégorie de la Séquence ; transmis par le QR."""
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def sub(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:110]); s = s.replace(a, b)

W = r'''
/* =====================================================================
   8.5 · Échauffement de la leçon (enseignant) : imposé à tous, ou choisi par l'élève dans son carnet
   parmi les échauffements présélectionnés. Exercices : bibliothèque de l'espace élève + exercices de l'enseignant.
   ===================================================================== */
const WU_SUGG = PWU.concat([
    { id: "eps15", t: "Échauffement demi-fond EPS", d: "15 minutes, avant une course de la séance.", it: [["marche", 120], ["lente", 300], ["artic", 90], ["chev", 60], ["educ", 150], ["accel", 90]] },
    { id: "jeu", t: "Échauffement ludique en groupe", d: "10 minutes, avant un jeu de course.", it: [["marche", 90], ["coord", 120], ["lente", 180], ["educ", 120], ["accel", 90]] }
]);
function W_() { const o = S.settings.warm = S.settings.warm || {}; if (o.mode !== "choix")
    o.mode = "impose"; o.list = o.list || []; o.ex = o.ex || []; o.pick = o.pick || []; return o; }
function wEx(id) { const x = W_().ex.find(e => e.id === id) || PEX.find(e => e.id === id); return x ? { t: x.t, cue: x.cue || "" } : { t: id, cue: "" }; }
const wDur = w => w.it.reduce((a, x) => a + (+x[1] || 0), 0);
const wFind = id => W_().list.find(w => w.id === id) || null;
function wImposed() { const o = W_(), q = typeof qrLesson === "function" ? qrLesson() : null, li = q && q.items.find(x => /^warm:/.test(x)); return wFind(li ? li.slice(5) : o.imp) || o.list[0] || null; }
/* Paquet transmis aux tablettes : seulement les échauffements utiles (l'imposé, ou ceux proposés au choix) */
function wuPacket() {
    const o = W_();
    if (!o.list.length)
        return null;
    const pk = w => ({ id: w.id, t: w.t, s: w.it.map(([e, d]) => { const x = wEx(e); return [x.t, x.cue, +d || 0]; }) });
    if (o.mode === "choix") {
        const L = o.list.filter(w => !o.pick.length || o.pick.includes(w.id));
        return L.length ? { m: "choix", L: L.map(pk) } : null;
    }
    const w = wImposed();
    return w ? { m: "impose", L: [pk(w)] } : null;
}
function wStepsHtml(w) { return `<ol class="wu-steps">${w.s.map(([t, cue, d]) => `<li><b>${esc(t)}</b> <span class="hint">${mmss(d)}</span>${cue ? `<br><span class="ck-sub">${esc(cue)}</span>` : ""}</li>`).join("")}</ol>`; }
/* Carnet de l'élève */
function cnWarmHtml(D) {
    const U = S.settings.wuEl;
    if (!U || !U.L || !U.L.length)
        return "";
    if (U.m === "impose") {
        const w = U.L[0];
        return `<section class="panel"><h2>🔥 Mon échauffement</h2><p class="ck-sub">Échauffement de la leçon : <b>${esc(w.t)}</b> · ${Math.round(w.s.reduce((a, x) => a + x[2], 0) / 60)} min environ.</p>${wStepsHtml(w)}</section>`;
    }
    const me = U.L.find(w => w.id === D.w);
    return `<section class="panel"><h2>🔥 Mon échauffement</h2><p class="ck-sub">Choisis ton échauffement parmi ceux proposés par ton enseignant.</p>
    <div class="seg wrap" role="group">${U.L.map(w => `<button data-action="cnWarm" data-v="${esc(w.id)}" aria-pressed="${D.w === w.id}">${esc(w.t)} · ${Math.round(w.s.reduce((a, x) => a + x[2], 0) / 60)} min</button>`).join("")}</div>
    ${me ? wStepsHtml(me) : ""}</section>`;
}
/* Menu Échauffement de l'enseignant */
function renderWarmProf() {
    const o = W_(), imp = wImposed(), all = PEX.map(x => [x.id, x.t]).concat(o.ex.map(x => [x.id, "✏️ " + x.t]));
    const card = w => `<div class="wu-card"><div class="row between"><input class="wu-name" data-wname="${w.id}" value="${esc(w.t)}" aria-label="Nom de l'échauffement">
      <span class="row" style="gap:6px"><span class="chip">${Math.round(wDur(w) / 60)} min</span>${o.mode === "impose" ? `<button class="btn small ${imp && imp.id === w.id ? "primary" : ""}" data-action="wImp" data-id="${w.id}">${imp && imp.id === w.id ? "✓ Imposé à tous" : "Imposer à tous"}</button>` : `<label class="ck"><input type="checkbox" data-wpick="${w.id}" ${!o.pick.length || o.pick.includes(w.id) ? "checked" : ""}> Proposé aux élèves</label>`}<button class="btn small ghost danger" data-action="wDel" data-id="${w.id}" aria-label="Supprimer">🗑</button></span></div>
      <ol class="wu-steps">${w.it.map(([e, d], i) => `<li><span class="row" style="gap:6px;align-items:center"><b style="flex:1">${esc(wEx(e).t)}</b><label class="row" style="gap:4px"><input type="number" min="15" step="15" data-wsd="${w.id}|${i}" value="${d}" style="width:80px" aria-label="Durée en secondes"> s</label><button class="btn small ghost" data-action="wUp" data-id="${w.id}" data-i="${i}" ${i ? "" : "disabled"} aria-label="Monter">↑</button><button class="btn small ghost danger" data-action="wStDel" data-id="${w.id}" data-i="${i}" aria-label="Retirer">✕</button></span></li>`).join("")}</ol>
      <label class="row" style="gap:6px">＋ Ajouter un exercice<select data-wadd="${w.id}"><option value="">— choisir —</option>${all.map(([id, t]) => `<option value="${id}">${esc(t)}</option>`).join("")}</select></label></div>`;
    $("#main").innerHTML = sectHeader() + `<section class="panel"><h2>🔥 Échauffement de la leçon</h2>
    <p class="ck-sub">Préparez vos échauffements. Imposé : tous les élèves voient le même dans leur carnet (celui de la séance dans la Séquence, sinon celui marqué ici). Au choix : chaque élève choisit dans son carnet parmi ceux que vous proposez.</p>
    <div class="seg" role="group" aria-label="Mode"><button data-action="wMode" data-v="impose" aria-pressed="${o.mode === "impose"}">Imposé à tous</button><button data-action="wMode" data-v="choix" aria-pressed="${o.mode === "choix"}">Au choix de l'élève</button></div></section>
  <section class="panel"><div class="row between"><h2>Mes échauffements</h2><button class="btn small primary" data-action="wNew">＋ Nouvel échauffement</button></div>
    ${o.list.map(card).join("") || `<p class="hint">Aucun échauffement : partez d'une suggestion ci-dessous ou créez le vôtre.</p>`}</section>
  <section class="panel"><h2>💡 Suggestions</h2><div class="presets">${WU_SUGG.map(w => `<button class="btn small" data-action="wSug" data-id="${w.id}">＋ ${esc(w.t)}<small style="display:block;font-weight:600;opacity:.8">${esc(w.d)}</small></button>`).join("")}</div></section>
  <section class="panel"><h2>✏️ Mes exercices</h2><p class="ck-sub">Ajoutez vos propres exercices ; ils rejoignent la liste des exercices proposés.</p>
    ${o.ex.length ? `<ul class="wu-ex">${o.ex.map(x => `<li><b>${esc(x.t)}</b>${x.cue ? ` · <span class="hint">${esc(x.cue)}</span>` : ""} <button class="btn small ghost danger" data-action="wxDel" data-id="${x.id}" aria-label="Supprimer l'exercice">✕</button></li>`).join("")}</ul>` : ""}
    <div class="row" style="align-items:flex-end"><label class="f" style="flex:1;min-width:180px">Exercice<input id="wxT" placeholder="ex. Montées de genoux en cercle"></label><label class="f" style="flex:2;min-width:220px">Consigne<input id="wxC" placeholder="ce que fait l'élève"></label><button class="btn" data-action="wxAdd">＋ Ajouter</button></div></section>`;
}
'''
sub("""function renderProg() {""", W + """function renderProg() {""")
sub("""        (ui.sub === "eleves" ? renderEleves : ui.sub === "cycle" ? renderCycle : ui.sub === "prog" ? renderProg : renderSeance)();""",
    """        (ui.sub === "eleves" ? renderEleves : ui.sub === "cycle" ? renderCycle : ui.sub === "prog" ? renderProg : ui.sub === "warm" ? renderWarmProf : renderSeance)();""")
sub("""SECT.u2 = { ico: "🗓️", t: "Je prépare", grp: true, tabs: [["prog", "🗓️ Séquence", "prep"], ["courses", "⏱ Courses & séries", "prep"],""",
    """SECT.u2 = { ico: "🗓️", t: "Je prépare", grp: true, tabs: [["prog", "🗓️ Séquence", "prep"], ["warm", "🔥 Échauffement", "prep"], ["courses", "⏱ Courses & séries", "prep"],""")
sub("""["sons", "🔔 Signaux sonores", "prep"], ["prog", "🗓️ Séquence", "prep"]] };""", """["sons", "🔔 Signaux sonores", "prep"], ["prog", "🗓️ Séquence", "prep"], ["warm", "🔥 Échauffement", "prep"]] };""")
# Séquence : catégorie Échauffement et jeux enregistrés comme courses
sub("""    return [["test:cooper", "⏱ Test VMA · demi-Cooper"],""", """    return [...W_().list.map(w => ["warm:" + w.id, "🔥 " + w.t + " · " + Math.round(wDur(w) / 60) + " min"]), ["test:cooper", "⏱ Test VMA · demi-Cooper"],""")
sub("""const PG_CATS = [["warm", "🔥 Échauffement", "warm", ""],""", """const PG_CATS = [["warm", "🔥 Échauffement", "prep", "warm"],""")
sub("""/^course:/.test(id) ? "course" :""", """/^course:/.test(id) ? ((S.settings.courses.find(c => "course:" + c.id === id) || {}).game ? "jeu" : "course") :""")
sub("""    if (a === "test") {
        go("vma", b);
    }""", """    if (a === "test") {
        go("vma", b);
    }
    else if (a === "warm") {
        go("prep", "warm");
    }""")
# QR de séance et tablette
sub("""snd: SND(), ev: EVC(), pj: PJ(), om: obsMap() },""", """snd: SND(), ev: EVC(), pj: PJ(), om: obsMap(), wu: wuPacket() },""")
sub("""    st.obsMap = s_.om || {};""", """    st.obsMap = s_.om || {};
    st.wuEl = s_.wu && Array.isArray(s_.wu.L) ? s_.wu : null;""")
# Carnet élève
sub("""  ${ser || `<p class="hint">Aucune course reçue pour cette séance.</p>`}""", """  ${cnWarmHtml(D)}
  ${ser || `<p class="hint">Aucune course reçue pour cette séance.</p>`}""")
sub("""        case "cnRess": {""", """        case "cnWarm": {
            if (!S.cnSid)
                break;
            const D = cnStu(S.cnSid);
            D.w = D.w === el.dataset.v ? null : el.dataset.v;
            D.ts = Date.now();
            persist();
            renderCarnet();
            break;
        }
        case "wMode":
            W_().mode = el.dataset.v === "choix" ? "choix" : "impose";
            persist();
            renderWarmProf();
            break;
        case "wImp":
            W_().imp = el.dataset.id;
            persist();
            renderWarmProf();
            break;
        case "wNew": {
            const o = W_(), id = uid();
            o.list.push({ id, t: "Mon échauffement " + (o.list.length + 1), it: [["marche", 120], ["lente", 180]] });
            if (o.pick.length)
                o.pick.push(id);
            persist();
            renderWarmProf();
            break;
        }
        case "wSug": {
            const o = W_(), g = WU_SUGG.find(x => x.id === el.dataset.id), id = uid();
            if (g) {
                o.list.push({ id, t: g.t, it: g.it.map(x => x.slice()) });
                if (o.pick.length)
                    o.pick.push(id);
                persist();
                renderWarmProf();
                toast("« " + g.t + " » ajouté à vos échauffements.");
            }
            break;
        }
        case "wDel": {
            const o = W_(), w = wFind(el.dataset.id);
            if (w)
                confirmBox("Supprimer l'échauffement", "« " + w.t + " » sera retiré de vos échauffements et de la Séquence.", "Supprimer", () => {
                    o.list = o.list.filter(x => x.id !== w.id);
                    o.pick = o.pick.filter(x => x !== w.id);
                    if (o.imp === w.id)
                        o.imp = null;
                    cyclePlan().forEach(q => { q.items = q.items.filter(x => x !== "warm:" + w.id); });
                    persist();
                    renderWarmProf();
                });
            break;
        }
        case "wUp": {
            const w = wFind(el.dataset.id), i = +el.dataset.i;
            if (w && i > 0) {
                const t = w.it[i];
                w.it[i] = w.it[i - 1];
                w.it[i - 1] = t;
                persist();
                renderWarmProf();
            }
            break;
        }
        case "wStDel": {
            const w = wFind(el.dataset.id);
            if (w) {
                w.it.splice(+el.dataset.i, 1);
                persist();
                renderWarmProf();
            }
            break;
        }
        case "wxAdd": {
            const t = ($("#wxT").value || "").trim(), c_ = ($("#wxC").value || "").trim();
            if (!t) {
                toast("Donnez un nom à l'exercice.");
                break;
            }
            W_().ex.push({ id: "x" + uid(), t, cue: c_ });
            persist();
            renderWarmProf();
            break;
        }
        case "wxDel": {
            const o = W_(), id = el.dataset.id;
            o.ex = o.ex.filter(x => x.id !== id);
            o.list.forEach(w => { w.it = w.it.filter(x => x[0] !== id); });
            persist();
            renderWarmProf();
            break;
        }
        case "cnRess": {""")
sub("""    if (d.stat) {""", """    if (d.wname) {
        const w = wFind(d.wname);
        if (w) {
            w.t = t.value.trim() || w.t;
            persist();
        }
        return;
    }
    if (d.wsd) {
        const [id, i] = d.wsd.split("|"), w = wFind(id), v = parseNum(t.value);
        if (w && w.it[+i]) {
            w.it[+i][1] = v && v > 0 ? Math.round(v) : 60;
            persist();
            const sy = scrollY;
            renderWarmProf();
            scrollTo(0, sy);
        }
        return;
    }
    if (d.wadd) {
        const w = wFind(d.wadd);
        if (w && t.value) {
            const x = PEX.find(e => e.id === t.value);
            w.it.push([t.value, x ? x.d : 60]);
            persist();
            const sy = scrollY;
            renderWarmProf();
            scrollTo(0, sy);
        }
        return;
    }
    if (d.wpick) {
        const o = W_();
        if (!o.pick.length)
            o.pick = o.list.map(w => w.id);
        o.pick = o.pick.filter(x => x !== d.wpick);
        if (t.checked)
            o.pick.push(d.wpick);
        if (!o.pick.length)
            toast("Aucun échauffement proposé : les élèves verront toute la liste.");
        persist();
        return;
    }
    if (d.stat) {""")
# Lecture enseignant
sub("""    const f = D.f || {}, I = D.i || {};""", """    const f = D.f || {}, I = D.i || {};
    if (D.w) {
        const w = wFind(D.w);
        rows.unshift(`<div class="cn-v"><b>🔥 Échauffement choisi : ${esc(w ? w.t : D.w)}</b></div>`);
    }""")
sub("""/* 8.5 · présence */""", """/* 8.5 · échauffement */
.wu-card{border:1px solid var(--line);border-radius:12px;padding:10px;margin:8px 0}
.wu-name{font-weight:800;font-size:17px;flex:1;min-width:180px}
.wu-steps{margin:6px 0 6px 18px;padding:0}.wu-steps li{margin:4px 0}
.wu-ex li{margin:3px 0}
/* 8.5 · présence */""")
open(p, "w", encoding="utf-8").write(s); print("ok")
