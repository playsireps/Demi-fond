# 8.8.5 · Console après le choix de la classe ; attendus retirés des options (obligatoires) et détaillés par course dans le tableau ;
# projet de l'élève lié entre le tableau et la Leçon du jour ; Piste & plots en tête de la Séquence (onglet retiré de Je prépare) ;
# Bilans › Toutes les courses : données des élèves de la séance (attendu, projet, réalisé, estimation, carnet, grilles)
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)

# ---------- console après le choix de la classe
sub('''    $("#main").innerHTML = sectHeader() + stuConsoleHtml() + `
  ${classesPanel()}''','''    $("#main").innerHTML = sectHeader() + `
  ${classesPanel()}${stuConsoleHtml()}''')

# ---------- options : l'attendu n'est plus une option ; la forme du jour rejoint le projet
sub('''const STO = [["info", "🧑", "Informations élèves"], ["grp", "🤝", "Groupes & équipes"], ["ev", "📝", "Auto-évaluation et observation"], ["att", "🎯", "Attendus de l'enseignant"], ["proj", "🗒", "Projet de l'élève"]];''','''const STO = [["info", "🧑", "Informations élèves"], ["grp", "🤝", "Groupes & équipes"], ["ev", "📝", "Auto-évaluation et observation"], ["proj", "🗒", "Projet de l'élève"]];''')
sub('''        const Q = PJ(), R = runners(), n = R.filter(x => ctProj(x, 0)).length;
        return `${n} projet(s) sur ${R.length} élève(s) qui courent · sur la tablette : ${[Q.est ? "estimation" : "", Q.strat ? "stratégie" : ""].filter(Boolean).join(" et ") || "rien demandé"}`;''','''        const Q = PJ(), R = runners(), n = R.filter(x => ctProj(x, 0)).length, nF = R.filter(x => isForme(x.id)).length;
        return `${esc(course().name)} : ${n} projet(s) sur ${R.length} élève(s) qui courent · sur la tablette : ${[Q.est ? "estimation" : "", Q.strat ? "stratégie" : ""].filter(Boolean).join(" et ") || "rien demandé"}${STC().forme ? ` · forme du jour : ${nF}` : ""}`;''')
sub('''      ${imposed() ? "" : `<div class="ck-list" style="margin-top:6px">${pj("est", "🔮 L'élève estime sa performance sur sa tablette")}${pj("strat", "📈 L'élève renseigne sa stratégie de course")}</div>`}
      <div class="row" style="gap:6px;margin-top:6px">${ckBtn("projet", "contrats", "⚙ Projets série par série")}</div>`;''','''      ${imposed() ? "" : `<div class="ck-list" style="margin-top:6px">${pj("est", "🔮 L'élève estime sa performance sur sa tablette")}${pj("strat", "📈 L'élève renseigne sa stratégie de course")}</div>`}
      <div class="ck-list" style="margin-top:6px">${ck("forme", "💪 Forme du jour (cibles à −10 %)")}</div>
      <p class="hint">Le projet se saisit dans le tableau des élèves ou dans la Leçon du jour (🔮 Projets des élèves, sous le chrono) : c'est la même donnée.</p>
      <div class="row" style="gap:6px;margin-top:6px">${ckBtn("projet", "contrats", "⚙ Projets série par série")}</div>`;''')
sub('''<p class="ck-sub">Activez les options du tableau des élèves : chacune ajoute sa colonne au tableau, où elle se règle élève par élève ; les réglages détaillés restent ici. L'attendu de l'enseignant est toujours affiché.</p>''','''<p class="ck-sub">Activez les options du tableau des élèves : chacune ajoute sa colonne au tableau, où elle se règle élève par élève ; les réglages détaillés restent ici. L'attendu de l'enseignant, obligatoire, est toujours dans le tableau, course par course.</p>''')

# ---------- attendu par course dans le tableau, projet commun au tableau et à la Leçon du jour
a=s.index('function ctCellsHtml(s) {'); b=s.index('\n}\n',a)+3
s=s[:a]+'''const cShort = c => c.name.replace(/^Course\\s*/i, "C");
/* 8.8.5 · Attendu par course de la leçon (course active en gras) : une ligne par course, saisie par élève dans « Détailler » */
function attCellHtml(s) {
    const L = lessonCourses();
    if (ui.attDet)
        return L.map(c => withCourse(c.id, () => { const A = (ctRace().att.s || {})[s.id], a0 = ctAtt(s, 0); return `<label class="att-cl ${c.id === S.currentCourseId ? "att-cur" : ""}"><span>${esc(cShort(c))}</span><input type="text" inputmode="decimal" data-catt="${s.id}" data-cid="${c.id}" value="${esc(ctAttTxt(A))}" placeholder="${a0 && a0.min != null ? ctFmtR(a0).replace(" %", "") + " (" + a0.src + ")" : ""}" style="width:96px" aria-label="Attendu en % de VMA pour ${esc(s.prenom)}, ${esc(c.name)}"></label>`; })).join("");
    return `<button class="att-v att-all" data-action="attDet" title="Détailler les attendus élève par élève">${L.map(c => withCourse(c.id, () => { const ac = attCurTxt(s), own = ac.src === "élève" || ac.src === "groupe"; return `<span class="att-c ${c.id === S.currentCourseId ? "att-cur" : ""} ${own ? "own" : ""}" title="${esc(c.name)}${own ? " · " + ac.src : ""}">${esc(cShort(c))} ${ac.t}</span>`; })).join("")}</button>`;
}
function attHeadHtml() {
    const L = lessonCourses();
    return `🎯 Attendu <small>% VMA · par course</small>
        <div class="att-h">${L.map(c => withCourse(c.id, () => { const AC = ctRace().att.c; return `<label class="att-hc"><span>${esc(cShort(c))}</span><input type="text" inputmode="decimal" data-attc="1" data-cid="${c.id}" value="${esc(AC && ctRng(AC) ? ctAttTxt(AC) : ctSerTxt())}" placeholder="ex. 85" style="width:70px" aria-label="Attendu pour toute la classe, ${esc(c.name)}" title="${esc(c.name)} : pour toute la classe (ex. 85 ou 80-90). Videz pour revenir aux % des séries."></label>`; })).join("")}<button class="btn small ${ui.attDet ? "primary" : "ghost"}" data-action="attDet" aria-pressed="${!!ui.attDet}">${ui.attDet ? "✓ Détail par élève" : "🔍 Détailler"}</button></div>
        <small>pour toute la classe · ${L.length > 1 ? "courses de la leçon du jour" : "course"}</small>`;
}
/* Estimation annoncée (enseignant ou tablette) pour la course active */
function pjAnnTxt(s) { const c = course(), r = race(), own = (r.est || {})[s.id], el = ((((cls().pj || {})[dayKey()] || {})[s.id] || {}).est || {})[c.id], v = own != null ? own : el ? el.v : null;
    if (v == null)
        return ""; return `annonce${own == null ? " (tablette)" : ""} : ${c.type === "dist" ? mmss(v) : v + (PJ().estU === "dist" ? " m" : " plots")}`; }
/* Projet de l'élève (course active) : même saisie dans le tableau des élèves et dans la Leçon du jour */
function projInner(s) {
    if (imposed())
        return `<span class="hint">imposé</span>`;
    const w = ctWhole(s.id), own = ctOwnAny(s.id), per = own && w == null, q0 = ctProj(s, 0), auto = targetPct(s.id, 0), shown = w != null ? w : (q0 && !per ? q0.v : null), est = pjAnnTxt(s);
    return (per ? `<button class="btn small ghost" data-action="go" data-view="projet" data-sub="contrats" title="Projet saisi série par série">${ctFmtL(P().map((_, i) => { const q = ctProj(s, i); return q ? q.v : null; }))}</button>` : `<input type="number" inputmode="decimal" data-cproj="${s.id}" value="${shown != null ? Math.round(shown) : ""}" placeholder="${auto != null ? "auto " + Math.round(auto) : ""}" min="30" max="140" style="width:80px" aria-label="Projet de ${esc(s.prenom)} en % de VMA, toute la course">${(shown != null || auto != null) && s.vma ? `<small class="hint" style="display:block">${ctEquiv(s, shown != null ? shown : auto)}</small>` : ""}`) + (est ? `<small class="hint" style="display:block">🔮 ${esc(est)}</small>` : "");
}
function ctCellsHtml(s) {
    return `<td class="att-td">${attCellHtml(s)}</td>
      ${STC().proj ? `<td>${projInner(s)}</td>` : ""}
      ${STC().forme ? `<td class="c"><input type="checkbox" data-forme="${s.id}" ${isForme(s.id) ? "checked" : ""} aria-label="Forme du jour (−10 %) pour ${esc(s.prenom)}"></td>` : ""}${evAnyOn() ? evCellHtml(s) : ""}`;
}
'''+s[b:]
a=s.index('<th class="att-th" title="Ce que vous demandez, en % de VMA ; dessous, les attendus des courses de la leçon du jour">'); b=s.index('</th>',a)
s=s[:a]+'<th class="att-th" title="Ce que vous demandez, en % de VMA, pour chaque course de la leçon du jour">${attHeadHtml()}'+s[b:]
sub('''<th title="Ce que l'élève choisit, pour toute la course">📝 Projet élève<br><small>% VMA → ''','''<th title="Ce que l'élève choisit, pour toute la course ; même saisie que dans la Leçon du jour">📝 Projet élève · ${esc(cShort(course()))}<br><small>% VMA → ''')
# attendu de la classe et de l'élève : enregistrés pour la course de la case
for key in ['    if (d.attc) {','    if (d.catt) {']:
    a=s.index(key); b=s.index('\n        return;\n    }\n',a)
    body=s[a+len(key):b]
    s=s[:a]+key+'''
        const cid_ = d.cid && S.settings.courses.some(c => c.id === d.cid) ? d.cid : S.currentCourseId;
        withCourse(cid_, () => {'''+body.replace('\n','\n    ')+'''
        });
        persist();
        return;
    }
'''+s[b+len('\n        return;\n    }\n'):]
sub('''Attendu = ce que vous demandez (% VMA, ex. 85 ou 80-90) ; dessous, les % des courses de la leçon du jour.''','''Attendu = ce que vous demandez (% VMA, ex. 85 ou 80-90), course par course de la leçon du jour (en tête de colonne pour toute la classe, « Détailler » pour chaque élève).''')
sub('''🎯 Contrats pour la course<select id="ctCourse">''','''🎯 Projet et contrats pour la course<select id="ctCourse">''')

# ---------- Leçon du jour : le projet en % de VMA se saisit aussi sous le chrono
sub('''    const W = pjWant(c);
    if (!W.est && !W.strat)
        return "";''','''    const W = pjWant(c), PR = !imposed() && STC().proj;
    if (!W.est && !W.strat && !PR)
        return "";''')
sub('''<th>Élève</th><th class="r">VMA</th>${W.est ? `<th>${dist ?''','''<th>Élève</th><th class="r">VMA</th>${PR ? `<th>🎯 Attendu</th><th>📝 Projet % VMA</th>` : ""}${W.est ? `<th>${dist ?''')
sub('''        return `<tr><td><b>${esc(s_.prenom)}</b> ${esc(s_.nom)}</td><td class="r">${s_.vma ? fmt(s_.vma) : "–"}</td>
      ${W.est ?''','''        return `<tr><td><b>${esc(s_.prenom)}</b> ${esc(s_.nom)}</td><td class="r">${s_.vma ? fmt(s_.vma) : "–"}</td>
      ${PR ? `<td>${attCurTxt(s_).t}</td><td>${projInner(s_)}</td>` : ""}${W.est ?''')
sub('''    <p class="hint">Ce que vous saisissez ici s'affiche sur la tablette de l'élève ; une case vide lui est demandée sur sa tablette avant la course. Tous les élèves restent affichés.</p>''','''    <p class="hint">${PR ? "Le projet en % de VMA est le même que dans Mes élèves › Classes & élèves : le modifier ici le modifie là-bas. " : ""}${W.est || W.strat ? "Ce que vous saisissez ici s'affiche sur la tablette de l'élève ; une case vide lui est demandée sur sa tablette avant la course. " : ""}Tous les élèves restent affichés.</p>''')

# ---------- Piste & plots en tête de la Séquence
sub('''function renderSeance() {
    const st = S.settings,''','''function renderSeance() {
    if (ui.sub === "prog" && !ui._pisteOnly)
        return renderProg();
    const st = S.settings,''')
sub('''    $("#main").innerHTML = sectHeader() + (blocks[ui.sub] || blocks.piste);
}''','''    if (ui._pisteOnly)
        return blocks.piste;
    $("#main").innerHTML = sectHeader() + (blocks[ui.sub] || blocks.piste);
}
/* 8.8.5 · Piste & plots : long onglet repliable en tête de la Séquence */
function pisteBarHtml() {
    const st = S.settings, cl = st.trackMode === "couloir", L = st.trackLen || 200, d = st.plotDist || 0;
    let body = "";
    if (ui.pisteOpen) {
        ui._pisteOnly = true;
        try {
            body = renderSeance();
        }
        finally {
            ui._pisteOnly = false;
        }
    }
    return `<details class="panel pg-piste" ${ui.pisteOpen ? "open" : ""}><summary data-action="pisteTog"><b>🏟 Piste & plots</b> <span class="hint">${cl ? `couloir de ${fmt(L / 2, 0)} m en aller-retour` : `piste de ${fmt(L, 0)} m`} · plots tous les ${fmt(d, d % 1 ? 1 : 0)} m${st.soucoupe ? " · soucoupes à mi-distance" : ""}${cl ? "" : st.trackDir === "cw" ? " · sens horaire" : " · sens anti-horaire"}</span><span class="pg-piste-k">${ui.pisteOpen ? "Replier ▴" : "Régler ▾"}</span></summary>${body}</details>`;
}''')
sub('''    const plan = cyclePlan(), on = CY().piliers, items = progItems(), today = todayKey();
    $("#main").innerHTML = sectHeader() + `
  <section class="panel"><div class="row between"><h2>🗓️ Séquence · ${esc(CY().name)}</h2>''','''    const plan = cyclePlan(), on = CY().piliers, items = progItems(), today = todayKey();
    $("#main").innerHTML = sectHeader() + pisteBarHtml() + `
  <section class="panel"><div class="row between"><h2>🗓️ Séquence · ${esc(CY().name)}</h2>''')
sub('''SECT.u2 = { ico: "🗓️", t: "Je prépare", grp: true, tabs: [["prog", "🗓️ Séquence", "prep"], ["courses", "⏱ Courses & séries", "prep"], ["piste", "🏟 Piste & plots", "prep"], ["contrats", "🎯 Contrats", "projet"]] };''','''SECT.u2 = { ico: "🗓️", t: "Je prépare", grp: true, tabs: [["prog", "🗓️ Séquence", "prep"], ["courses", "⏱ Courses & séries", "prep"], ["contrats", "🎯 Contrats", "projet"]] };''')
sub('''function go(view, sub) {
    if (view === "projet" && sub === "eleve") {''','''function go(view, sub) {
    /* 8.8.5 : Piste & plots est en tête de la Séquence */
    if (view === "prep" && sub === "piste") {
        sub = "prog";
        ui.pisteOpen = true;
    }
    if (view === "projet" && sub === "eleve") {''')
sub('''        case "pgPast":''','''        case "pisteTog":
            e.preventDefault();
            ui.pisteOpen = !ui.pisteOpen;
            render();
            break;
        case "pgPast":''')

# ---------- Bilans › Toutes les courses : données des élèves
sub('''    <p class="hint">Le bonus manuel se saisit dans la synthèse de chaque course. La vitesse moyenne et les contrats ne prennent en compte que les courses où l'élève a des plots saisis.</p>
  </section>`;
}''','''    <p class="hint">Le bonus manuel se saisit dans la synthèse de chaque course. La vitesse moyenne et les contrats ne prennent en compte que les courses où l'élève a des plots saisis.</p>
  </section>
  ${isEleve() ? "" : elDataHtml(list)}`;
}
/* 8.8.5 · Données des élèves de la séance : attendu, projet et réalisé par course, estimation, carnet, grilles (colonnes selon le cockpit) */
function elDataHtml(list) {
    const k = cls(), d = dayKey(), cs = S.settings.courses.filter(c => !c.game), CNd = (k.carnet || {})[d] || {}, Ad = (k.autoEl || {})[d] || {}, Od = (k.obsEl || {})[d] || {}, Q = PJ();
    const showP = STC().proj && !imposed(), showC = CN().on || Object.keys(CNd).length > 0, showE = evAnyOn() || Object.keys(Ad).length > 0 || Object.keys(Od).length > 0, showEst = !!Q.est;
    const pil = pilOn().concat(evExtraCols()), deg = o => pil.map(q => o && o[q.id] ? degCell(o[q.id], true) : "").join("");
    const nm = id => { const x = k.students.find(y => y.id === id); return x ? x.prenom : "?"; };
    const row = s => {
        const per = cs.map(c => withCourse(c.id, () => { const e = evalCurrent(s), at = attCurTxt(s).t, q = imposed() ? null : ctProj(s, 0), re = e.total > 0 && e.pctReal != null ? Math.round(e.pctReal) + " %" : "–";
            return `<td class="r"><span class="hint">attendu</span> ${at}${showP ? `<br><span class="hint">projet</span> ${q ? fmt(q.v, 0) + " %" : "–"}` : ""}<br><span class="hint">réalisé</span> <b>${re}</b></td>`; })).join("");
        const est = showEst ? `<td>${cs.map(c => withCourse(c.id, () => { const t = pjAnnTxt(s); return t ? `<div><small>${esc(cShort(c))}</small> ${esc(t.replace(/^annonce( \\(tablette\\))? : /, ""))}</div>` : ""; })).join("") || "–"}</td>` : "";
        let car = "";
        if (showC) {
            const D = CNd[s.id];
            if (!D)
                car = `<td class="hint">pas reçu</td>`;
            else {
                const sm = cnSummary(s.id, { s: D.s || {}, c: D.c || {}, f: D.f || {}, fcr: D.fcr, fcm: D.fcm }), lastB = Object.keys(D.s || {}).map(x => (D.s[x].r || {}).borg).filter(x => x != null).pop(), bt = lastB != null && RG().borg ? String(RG().borg.o[lastB] || "") : "";
                car = `<td>${sm.bal[1] ? `balise ${sm.bal[0]}/${sm.bal[1]}` : ""}${sm.fce[1] ? ` · FCE ${sm.fce[0]}/${sm.fce[1]}` : ""}${bt ? ` · effort ${esc(bt)}` : ""}${(D.f || {}).appris || (D.f || {}).an ? " · bilan ✓" : ""}${!sm.bal[1] && !sm.fce[1] && !bt ? "reçu" : ""}</td>`;
            }
        }
        const ev = showE ? `<td>${Ad[s.id] ? `<div>🙋 ${deg(Ad[s.id].deg)}</div>` : ""}${Od[s.id] ? `<div>👀 ${deg(Od[s.id].deg)} <small class="hint">par ${esc(nm(Od[s.id].by))}</small></div>` : ""}${!Ad[s.id] && !Od[s.id] ? `<span class="hint">–</span>` : ""}</td>` : "";
        return `<tr><td><b>${esc(s.prenom)}</b> ${esc(s.nom)}</td><td class="r">${s.vma ? fmt(s.vma) : "–"}</td>${per}${est}${car}${ev}</tr>`;
    };
    return `<section class="panel el-data"><h2>🧒 Données des élèves · ${dateFr(d)}</h2>
    <p class="hint">Par course : l'attendu de l'enseignant${showP ? ", le projet de l'élève" : ""} et le % de VMA réalisé. ${showEst ? "Estimations annoncées. " : ""}${showC ? "Carnet : balise et FCE réussies, effort ressenti, bilan. " : ""}${showE ? "Grilles : 🙋 auto-évaluation, 👀 observation par un camarade (un degré par pilier). " : ""}Les saisies des tablettes arrivent avec 📥 Récupérer les saisies ; les colonnes suivent les options activées dans le cockpit.</p>
    <div class="tablewrap"><table><thead><tr><th>Élève</th><th class="r">VMA</th>${cs.map(c => `<th class="r">${esc(c.name)}</th>`).join("")}${showEst ? "<th>🔮 Estimation</th>" : ""}${showC ? "<th>📓 Carnet</th>" : ""}${showE ? "<th>📝 Grilles</th>" : ""}</tr></thead>
    <tbody>${list.map(row).join("") || `<tr><td colspan="20" class="empty">Aucun élève.</td></tr>`}</tbody></table></div></section>`;
}''')

# CSS
sub('''.att-th small{font-size:11px}''','''.att-th small{font-size:11px}.att-hc{display:inline-flex;gap:3px;align-items:center;font-size:12px;font-weight:800;text-transform:none}.att-cl{display:flex;gap:4px;align-items:center;margin:2px 0;font-size:13px;font-weight:700}.att-cl.att-cur span{color:#0062C4}
.att-all{display:flex;flex-direction:column;align-items:flex-start;gap:2px;font-size:14px;text-align:left}.att-c{white-space:nowrap;font-weight:600}.att-c.att-cur{font-weight:900}.att-c.own{color:#0062C4}
.pg-piste>summary{display:flex;gap:10px;align-items:center;flex-wrap:wrap;cursor:pointer;min-height:44px;list-style:none}.pg-piste>summary::-webkit-details-marker{display:none}.pg-piste-k{margin-left:auto;font-weight:800;color:#0062C4}
.el-data td{vertical-align:top}''')
open(p,'w',encoding='utf-8').write(s); print('ok')
