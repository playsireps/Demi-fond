# 8.8.4 · Cockpit : options du tableau des élèves (activées dans le cockpit, réglées dans le tableau, détaillées dans le cockpit),
# console de contrôle en haut de Classes & élèves, onglets « 👥 Élèves » et « 📓 Carnet de l'élève » dans l'accueil, aperçu du carnet
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)

# ---------- options du tableau des élèves
sub('''function ctCellsHtml(s) {''','''/* 8.8.4 · Options du tableau des élèves (par classe). L'attendu de l'enseignant est toujours affiché. */
function STC() { const C = S.settings.stuCols = S.settings.stuCols || { sante: true, ruf: false }; [["info", true], ["sexe", true], ["grp", true], ["proj", true], ["forme", true], ["sante", true], ["ruf", false]].forEach(([k, v]) => { if (C[k] === undefined)
    C[k] = v; }); return C; }
const STO = [["info", "🧑", "Informations élèves"], ["grp", "🤝", "Groupes & équipes"], ["ev", "📝", "Auto-évaluation et observation"], ["att", "🎯", "Attendus de l'enseignant"], ["proj", "🗒", "Projet de l'élève"]];
function stoOn(k) { return k === "att" ? true : k === "ev" ? evAnyOn() : !!STC()[k]; }
/* Évaluation : désactiver garde le réglage pour le retrouver à la réactivation */
function evToggle(on) { const c = EVC();
    if (on) {
        if (!evAnyOn()) {
            c.mode = c.prevMode && c.prevMode !== "none" ? c.prevMode : "auto";
            if (c.prevS)
                c.s = c.prevS;
        }
        delete c.prevMode;
        delete c.prevS;
    }
    else {
        if (evAnyOn()) {
            c.prevMode = c.mode;
            if (c.s)
                c.prevS = c.s;
        }
        c.mode = "none";
        delete c.s;
    } }
function stoRecall(k) {
    const C = STC(), K = cls();
    if (k === "info") {
        const L = [C.sexe ? "filles / garçons" : "", C.sante ? "naissance, FC de repos et FC max" : "", C.ruf ? "test de Ruffier-Dickson" : ""].filter(Boolean);
        return "Nom, prénom, VMA" + (L.length ? " · " + L.join(" · ") : "");
    }
    if (k === "grp") {
        const T = classTeams(), sans = K.students.filter(x => !teamKey(x.equipe)).length;
        return T.length ? `${T.length} équipe(s) : ${T.slice(0, 6).map(t => esc(t.label)).join(", ")}${T.length > 6 ? "…" : ""}${sans ? ` · ${sans} élève(s) sans équipe` : ""}` : "Aucune équipe formée pour l'instant";
    }
    if (k === "ev") {
        const c = EVC(), n = c.s ? Object.keys(c.s).length : 0;
        return `${(EV_SHORT.find(x => x[0] === c.mode) || ["", "Aucune"])[1]} pour la classe${n ? ` · ${n} élève(s) avec une grille propre` : ""} · ${c.when === "course" ? "à la fin de chaque course" : "à la fin de la séance"}`;
    }
    if (k === "att") {
        const A = ctRace().att, nS = Object.keys(A.s || {}).filter(x => ctRng(A.s[x])).length, nG = Object.keys(A.g || {}).filter(x => ctRng(A.g[x])).length, nF = runners().filter(x => isForme(x.id)).length;
        return `${esc(course().name)} : ${A.c && ctRng(A.c) ? ctFmtR(ctRng(A.c)) + " pour la classe" : ctSerTxt() ? ctSerTxt() + " % (séries)" : "% des séries"}${nG ? ` · ${nG} groupe(s)` : ""}${nS ? ` · ${nS} élève(s) individualisé(s)` : ""}${C.forme ? ` · forme du jour : ${nF}` : ""}`;
    }
    if (k === "proj") {
        if (imposed())
            return "Contrat imposé : chaque élève court à l'attendu";
        const Q = PJ(), R = runners(), n = R.filter(x => ctProj(x, 0)).length;
        return `${n} projet(s) sur ${R.length} élève(s) qui courent · sur la tablette : ${[Q.est ? "estimation" : "", Q.strat ? "stratégie" : ""].filter(Boolean).join(" et ") || "rien demandé"}`;
    }
    return "";
}
function stoDetail(k) {
    const C = STC(), ck = (key, l) => `<label class="ck"><input type="checkbox" data-scol="${key}" ${C[key] ? "checked" : ""}> ${l}</label>`;
    if (k === "info")
        return `<div class="ck-list">${ck("sexe", "♀♂ Filles / garçons")}${ck("sante", "🎂 Date de naissance, FC de repos et FC max")}${ck("ruf", "🫀 Test de Ruffier-Dickson")}</div>`;
    if (k === "grp")
        return `<p class="hint">Mode de groupement, formation des équipes, couleurs : sous le tableau des élèves.</p><button class="btn small" data-action="stoGrp">🤝 Former les groupes et les équipes</button>`;
    if (k === "ev") {
        const c = EVC();
        return `<div class="seg wrap" role="group" aria-label="Grille de la classe">${EV_SHORT.filter(x => x[0] !== "none").map(([v, l]) => `<button data-action="evCfg" data-k="mode" data-v="${v}" aria-pressed="${c.mode === v}">${l}</button>`).join("")}</div>
      <div class="seg wrap" role="group" aria-label="Moment" style="margin-top:6px"><button data-action="evCfg" data-k="when" data-v="course" aria-pressed="${c.when === "course"}">🏃 Fin de chaque course</button><button data-action="evCfg" data-k="when" data-v="seance" aria-pressed="${c.when === "seance"}">🏁 Fin de la séance</button></div>
      <div class="row" style="gap:6px;margin-top:6px">${ckBtn("prep", "obs", "⚙ Piliers, critères, binômes")}${c.s && Object.keys(c.s).length ? `<button class="btn small ghost" data-action="evSClear">Même grille pour tous</button>` : ""}</div>`;
    }
    if (k === "att") {
        const AC = ctRace().att.c;
        return `<div class="row" style="gap:8px;align-items:flex-end"><label class="f" style="max-width:240px">Course<select data-ckcourse="1">${S.settings.courses.map(c => `<option value="${c.id}" ${c.id === course().id ? "selected" : ""}>${esc(c.name)}</option>`).join("")}</select></label>
        <label class="f" style="max-width:170px">Pour toute la classe (% VMA)<input type="text" inputmode="decimal" data-attc="1" value="${esc(AC && ctRng(AC) ? ctAttTxt(AC) : ctSerTxt())}" placeholder="ex. 85"></label></div>
      <div class="ck-list" style="margin-top:6px">${ck("forme", "💪 Forme du jour (cibles à −10 %)")}</div>
      <div class="row" style="gap:6px;margin-top:6px"><button class="btn small" data-action="stoAttDet">🔍 Élève par élève dans le tableau</button>${ckBtn("projet", "contrats", "⚙ Série par série, groupes, validation")}</div>`;
    }
    if (k === "proj") {
        const Q = PJ(), pj = (key, l) => `<label class="ck"><input type="checkbox" data-pj="${key}" ${Q[key] ? "checked" : ""}> ${l}</label>`;
        return `<div class="seg" role="group" aria-label="Contrat"><button data-action="ckCmode" data-v="choisi" aria-pressed="${!imposed()}">Choisi par l'élève</button><button data-action="ckCmode" data-v="impose" aria-pressed="${imposed()}">Imposé par l'enseignant</button></div>
      ${imposed() ? "" : `<div class="ck-list" style="margin-top:6px">${pj("est", "🔮 L'élève estime sa performance sur sa tablette")}${pj("strat", "📈 L'élève renseigne sa stratégie de course")}</div>`}
      <div class="row" style="gap:6px;margin-top:6px">${ckBtn("projet", "contrats", "⚙ Projets série par série")}</div>`;
    }
    return "";
}
function stoTile(k, full) {
    const o = STO.find(x => x[0] === k), on = stoOn(k);
    return `<div class="sto ${on ? "on" : ""}"><div class="sto-h"><span class="sto-i" aria-hidden="true">${o[1]}</span><b>${o[2]}</b>${k === "att" ? `<span class="chip sto-must">obligatoire</span>` : `<button class="sto-sw" data-action="stoOpt" data-k="${k}" aria-pressed="${on}" aria-label="${o[2]} : ${on ? "désactiver" : "activer"}">${on ? "Activé" : "Désactivé"}</button>`}</div>
    <p class="sto-r">${on ? stoRecall(k) : "Colonne masquée dans le tableau des élèves."}</p>${full && on ? `<div class="sto-d">${stoDetail(k)}</div>` : ""}</div>`;
}
/* Console de contrôle en haut de Classes & élèves : rappel des réglages, activation des options */
function stuConsoleHtml() {
    const K = cls(), pres = K.students.filter(x => !x.stat).length;
    return `<section class="panel stu-console"><div class="row between"><h2>🎛 Console · ${esc(K.name)}</h2><button class="btn small" data-action="stoCk">⚙ Régler en détail dans le cockpit</button></div>
    <p class="ck-sub">${pres} présent(s) sur ${K.students.length} · ${runners().length} qui courent · course : <b>${esc(course().name)}</b> · ${imposed() ? "contrat imposé" : "contrat choisi par l'élève"}</p>
    <div class="sto-grid">${STO.map(o => stoTile(o[0], false)).join("")}</div>
    <p class="hint">Une option activée ajoute sa colonne au tableau, où elle se règle ; désactivée, sa colonne disparaît. Les données saisies sont gardées.</p></section>`;
}
function ctCellsHtml(s) {''')

# cellules projet, forme, évaluation selon les options
sub('''      <td>${imposed() ? `<span class="hint">imposé</span>` : per ?''','''      ${STC().proj ? `<td>${imposed() ? `<span class="hint">imposé</span>` : per ?''')
sub('''${(shown != null || auto != null) && s.vma ? `<small class="hint" style="display:block">${ctEquiv(s, shown != null ? shown : auto)}</small>` : ""}`}</td>
      <td class="c"><input type="checkbox" data-forme="${s.id}" ${isForme(s.id) ? "checked" : ""} aria-label="Forme du jour (−10 %) pour ${esc(s.prenom)}"></td>${evCellHtml(s)}`;''','''${(shown != null || auto != null) && s.vma ? `<small class="hint" style="display:block">${ctEquiv(s, shown != null ? shown : auto)}</small>` : ""}`}</td>` : ""}
      ${STC().forme ? `<td class="c"><input type="checkbox" data-forme="${s.id}" ${isForme(s.id) ? "checked" : ""} aria-label="Forme du jour (−10 %) pour ${esc(s.prenom)}"></td>` : ""}${evAnyOn() ? evCellHtml(s) : ""}`;''')

# tableau
sub('''    const st0 = c.students, st = stuSorted(st0), SC = S.settings.stuCols = S.settings.stuCols || { sante: true, ruf: false }, sa = SC.sante, rf = SC.ruf;
    const ncol = 12 + (sa ? 4 : 0) + (rf ? 5 : 0), AC = ctRace().att.c, evc = EVC();
    $("#main").innerHTML = sectHeader() + `
  ${classesPanel()}''','''    const st0 = c.students, st = stuSorted(st0), SC = STC(), sa = SC.info && SC.sante, rf = SC.info && SC.ruf, sx = SC.info && SC.sexe, gp = SC.grp;
    const ncol = 30, AC = ctRace().att.c, evc = EVC();
    $("#main").innerHTML = sectHeader() + stuConsoleHtml() + `
  ${classesPanel()}''')
sub('''    <div class="opt-stack"><div><span class="opt-l">Colonnes affichées</span><div class="ck-list">
      <label class="ck"><input type="checkbox" data-scol="sante" ${sa ? "checked" : ""}> 🎂 Date de naissance, FC de repos et FC max</label>
      <label class="ck"><input type="checkbox" data-scol="ruf" ${rf ? "checked" : ""}> 🫀 Test de Ruffier-Dickson</label></div></div>
      <div>${stuSortBar()}</div></div>''','''    <div>${stuSortBar()}</div>''')
sub('''<th>Nom</th><th>Prénom</th><th>F / G</th><th>Équipe</th><th>VMA (km/h)</th>''','''<th>Nom</th><th>Prénom</th>${sx ? "<th>F / G</th>" : ""}${gp ? "<th>Équipe</th>" : ""}<th>VMA (km/h)</th>''')
sub('''<th title="Ce que l'élève choisit, pour toute la course">📝 Projet élève<br><small>% VMA → ${isBal() ? "distance par signal" : isDist() ? "temps" : "plots"}</small></th><th title="Petite forme aujourd'hui : cibles à −10 %">💪 Forme<br><small>du jour</small></th><th title="Grille remplie sur la tablette élève">📝 Évaluation<br>''','''${SC.proj ? `<th title="Ce que l'élève choisit, pour toute la course">📝 Projet élève<br><small>% VMA → ${isBal() ? "distance par signal" : isDist() ? "temps" : "plots"}</small></th>` : ""}${SC.forme ? `<th title="Petite forme aujourd'hui : cibles à −10 %">💪 Forme<br><small>du jour</small></th>` : ""}${evAnyOn() ? `<th title="Grille remplie sur la tablette élève">📝 Évaluation<br>''')
sub('''<button class="btn small ghost" data-action="go" data-view="prep" data-sub="obs" style="margin-top:4px">⚙ Grille</button></th>${sa ?''','''<button class="btn small ghost" data-action="go" data-view="prep" data-sub="obs" style="margin-top:4px">⚙ Grille</button></th>` : ""}${sa ?''')
open(p,'w',encoding='utf-8').write(s)
s=open(p,encoding='utf-8').read()
import re
a=s.index('''        <td><select id="sx-${s.id}" data-field="sexe"'''); b=s.index('</td>',a)+5
s=s[:a]+'        ${sx ? `'+s[a+8:b]+'` : ""}'+s[b:]
a=s.index('''        <td><input type="text" id="eq-${s.id}" data-field="equipe"'''); b=s.index('</td>',a)+5
s=s[:a]+'        ${gp ? `'+s[a+8:b]+'` : ""}'+s[b:]
sub('''  <section class="panel" id="grp"><h2>🤝 Groupes & équipes · ${esc(c.name)}</h2>
      ${groupFormHtml()}
      <div id="teamPreview">${teamBoardHtml()}</div>
  </section>`;
}
/* 8.7 · Groupes & équipes''','''  ${gp ? `<section class="panel" id="grp"><h2>🤝 Groupes & équipes · ${esc(c.name)}</h2>
      ${groupFormHtml()}
      <div id="teamPreview">${teamBoardHtml()}</div>
  </section>` : ""}`;
}
/* 8.7 · Groupes & équipes''')
sub('''    if (d.scol) {
        const C = S.settings.stuCols = S.settings.stuCols || { sante: true, ruf: false };''','''    if (d.ckcourse) {
        if (S.settings.courses.some(c => c.id === t.value))
            S.currentCourseId = t.value;
        persist();
        const sy = scrollY;
        render();
        scrollTo(0, sy);
        return;
    }
    if (d.scol) {
        const C = STC();''')

# ---------- accueil : onglets Élèves et Carnet de l'élève
sub('''    const D = ckData(), tab = ["avant", "pendant", "apres"].includes(ui.ckTab) ? ui.ckTab :''','''    const D = ckData(), tab = ["avant", "pendant", "apres", "eleves", "carnet"].includes(ui.ckTab) ? ui.ckTab :''')
sub('''    const T = [["avant", "Avant"], ["pendant", "Pendant"], ["apres", "Après"]];''','''    if (tab === "eleves")
        body = `<p class="ck-sub">Activez les options du tableau des élèves : chacune ajoute sa colonne au tableau, où elle se règle élève par élève ; les réglages détaillés restent ici. L'attendu de l'enseignant est toujours affiché.</p>
      <div class="sto-grid full">${STO.map(o => stoTile(o[0], true)).join("")}</div>
      <div class="btn-row">${ckBtn("prep", "eleves", "👥 Ouvrir le tableau des élèves", "primary")}</div>`;
    else if (tab === "carnet")
        body = cnCockpitHtml();
    const T = [["avant", "Avant"], ["pendant", "Pendant"], ["apres", "Après"], ["eleves", "👥 Élèves"], ["carnet", "📓 Carnet de l'élève"]];''')
a=s.index('function renderCockpit() {'); b=s.index('\n}\n',a)
body=s[a:b]
assert body.rstrip().endswith('</div>`;'), body[-60:]
body=body+'''
    const pv = $("#cnPvPick");
    if (pv)
        pv.onchange = () => { ui.cnPv = pv.value; const sy = scrollY; render(); scrollTo(0, sy); };'''
s=s[:a]+body+s[b:]

# ---------- carnet de l'élève dans le cockpit : options, rappel, aperçu
sub('''/* Aperçu de la tablette élève (mode enseignant)''','''/* 8.8.4 · Carnet de l'élève dans le cockpit : options à activer, rappel des réglages, aperçu */
const CNO = [["les", "📋", "Leçon du jour"], ["wu", "🔥", "Échauffement"], ["fc", "❤️", "Fréquence cardiaque et FCE"], ["bal", "⏱", "Passages à la balise"], ["ress", "🙂", "Ressentis"], ["ana", "🧠", "Analyse et justification"], ["aime", "💬", "Thème aimé ou non"], ["appris", "📚", "Ce que j'ai appris"], ["inap", "🩹", "Carnet de l'élève inapte"]];
const AIDE_L = { complete: "aide complète", partielle: "débuts de phrases", aucune: "sans aide" };
function cnOptOn(k) { const o = CN(); return k === "ress" || k === "inap" ? (o[k] || []).length > 0 : !!o[k]; }
function cnRecall(k) {
    const o = CN();
    switch (k) {
        case "les": return [o.lesC ? "courses, séries et attendu" : "", o.lesT ? "tests VMA" : ""].filter(Boolean).join(" · ") || "programme seul";
        case "wu": { const W = W_(); return `${W.mode === "choix" ? "au choix de l'élève" : "imposé à tous"} · ${W.list.length} échauffement(s) préparé(s)`; }
        case "fc": { const n = S.settings.courses.filter(c => c.fceMin != null && c.fceMin !== "").length; return `FC de repos, après l'échauffement, en fin de série · ${n ? n + " course(s) avec une FCE visée" : "aucune FCE visée"}`; }
        case "bal": return `vert si ⏩+⏪ ≤ ${o.bOk}, orange si ≤ ${o.bNear}`;
        case "ress": return (o.ress || []).filter(g => RG()[g]).map(g => RG()[g].t).join(" · ");
        case "ana": return `${{ serie: "à chaque série", course: "à chaque course", fin: "à la fin du cours" }[o.when] || ""} · ${AIDE_L[o.aideAna] || ""}`;
        case "aime": return AIDE_L[o.aideAime] || "";
        case "appris": return AIDE_L[o.aideApp] || "";
        case "inap": return (o.inap || []).map(x => (INAP_CASES.find(c => c[0] === x) || ["", x])[1]).join(" · ");
    }
    return "";
}
function cnCockpitHtml() {
    const o = CN(), tile = ([k, ico, l]) => { const on = o.on && cnOptOn(k); return `<div class="sto ${on ? "on" : ""}"><div class="sto-h"><span class="sto-i" aria-hidden="true">${ico}</span><b>${l}</b><button class="sto-sw" data-action="cnOpt" data-k="${k}" aria-pressed="${on}" ${o.on ? "" : "disabled"} aria-label="${l} : ${on ? "désactiver" : "activer"}">${on ? "Activé" : "Désactivé"}</button></div><p class="sto-r">${on ? cnRecall(k) : "Absent du carnet."}</p></div>`; };
    return `<div class="sto on sto-main"><div class="sto-h"><span class="sto-i" aria-hidden="true">📓</span><b>Carnet sur les tablettes élèves</b><button class="sto-sw" data-action="cnOpt" data-k="on" aria-pressed="${!!o.on}">${o.on ? "Activé" : "Désactivé"}</button></div>
      <p class="sto-r">${o.on ? `L'élève le remplit pendant et après la leçon · bilan ${{ serie: "à chaque série", course: "à chaque course", fin: "à la fin du cours" }[o.when] || ""}` : "Le carnet n'est pas proposé aux élèves."}</p></div>
    <div class="sto-grid full">${CNO.map(tile).join("")}</div>
    <div class="btn-row">${ckBtn("carnetcfg", "carnet", "⚙ Tous les réglages du carnet (aides, ressentis, couleurs, projet de course)")}</div>
    ${cnPreviewHtml()}`;
}
/* Aperçu de la tablette élève (mode enseignant)''')
sub('''        case "evSClear":''','''        case "stoOpt": {
            const k = el.dataset.k, sy = scrollY;
            if (k === "ev")
                evToggle(!evAnyOn());
            else if (k !== "att")
                STC()[k] = !STC()[k];
            persist();
            render();
            scrollTo(0, sy);
            break;
        }
        case "stoCk":
            ui.ckTab = "eleves";
            go("home");
            break;
        case "stoGrp":
            go("prep", "eleves");
            setTimeout(() => { const g = $("#grp"); if (g)
                g.scrollIntoView(); }, 60);
            break;
        case "stoAttDet":
            ui.attDet = true;
            go("prep", "eleves");
            break;
        case "ckCmode": {
            const sy = scrollY;
            S.settings.scoring.contratMode = el.dataset.v === "impose" ? "impose" : "choisi";
            persist();
            render();
            scrollTo(0, sy);
            break;
        }
        case "cnOpt": {
            const o = CN(), k = el.dataset.k, sy = scrollY;
            if (k === "ress" || k === "inap") {
                const pk = k + "Prev";
                if ((o[k] || []).length) {
                    o[pk] = o[k].slice();
                    o[k] = [];
                }
                else
                    o[k] = (o[pk] && o[pk].length ? o[pk] : CN_DEF[k]).slice();
            }
            else
                o[k] = !o[k];
            persist();
            render();
            scrollTo(0, sy);
            break;
        }
        case "evSClear":''')

# CSS
sub('''.att-th small{font-size:11px}''','''.sto-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:8px;margin:8px 0}.sto-grid.full{grid-template-columns:repeat(auto-fit,minmax(300px,1fr))}
.sto{border:1px solid #D4E3F5;border-left:5px solid #b8c4d4;background:#F7F9FC;border-radius:12px;padding:8px 10px;min-width:0}.sto.on{border-left-color:#0062C4;background:#F2F7FD}.sto-main{margin-bottom:8px}
.sto-h{display:flex;gap:8px;align-items:center}.sto-h b{flex:1;font-size:15px;line-height:1.2}.sto-i{font-size:20px}
.sto-sw{border:2px solid #b8c4d4;background:#fff;color:#45607F;border-radius:999px;font-weight:800;font-size:13px;padding:6px 12px;min-height:36px;cursor:pointer;white-space:nowrap}.sto-sw[aria-pressed="true"]{background:#0062C4;border-color:#0062C4;color:#fff}.sto-sw:disabled{opacity:.5}
.sto-must{font-size:12px}.sto-r{margin:6px 0 0;font-size:14px;color:#2b3d55}.sto:not(.on) .sto-r{color:#5b6b80}.sto-d{margin-top:8px;padding-top:8px;border-top:1px dashed #c6d6ea}
body.hc .sto{border-color:#000;background:#fff}body.hc .sto-sw[aria-pressed="true"]{background:#000;color:#fff}
.att-th small{font-size:11px}''')
open(p,'w',encoding='utf-8').write(s); print('ok')
