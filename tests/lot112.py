# 8.7.1 · Retours du 9 décembre : crédit retiré, réussite selon le type de course, séquence validée et ouverte
# dans la Leçon du jour, contenus créés depuis la séance ajoutés à la séance, réglages élèves vérifiés,
# retour direct à l'accueil enseignant.
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:90]); s=s.replace(a,b)

# A. crédit historique retiré (demande explicite)
sub('''<p>Emilie BIDAULT et Quentin DELISLE</p><p class="hint">Version d'origine du module Demi-fond : Romain CHAUVIRE.</p>''','''<p>Emilie BIDAULT et Quentin DELISLE</p>''')

# B. retour : toujours l'accueil enseignant
sub('''    const u = uniOf(ui.view, ui.sub), U = UNI[u];
    return U ? `<button class="btn small" data-action="go" data-view="uni" data-sub="${u}">← ${U.ico} ${U.t}</button>` : `<button class="btn small" data-action="go" data-view="home">← Ma leçon du jour</button>`;''',
'''    return `<button class="btn small" data-action="go" data-view="home">← ⌂ Accueil</button>`;''')
sub('''isProf() ? `<div class="btn-row"><button class="btn small" data-action="go" data-view="uni" data-sub="ressources">← 🧮 Ressources</button></div>`''','''isProf() ? `<div class="btn-row">${profBackBtn()}</div>`''')
sub('''${isProf() ? `<button class="btn small" data-action="go" data-view="params">← Paramètres</button>` : `<button class="btn small" data-action="go" data-view="home">← Accueil</button>`}''','''${isProf() ? profBackBtn() : `<button class="btn small" data-action="go" data-view="home">← Accueil</button>`}''')

# C. réussite d'une série selon le type de course et le barème
a0=s.index('function succCfgHtml() {'); a1=s.index('function evaluate(s, counts, settings, targetsFn, per, flagsFn) {')
s=s[:a0]+r'''function succTy() { const C = S.settings.courses.filter(c => !c.game), hasT = C.some(c => c.type !== "dist"), hasD = C.some(c => c.type === "dist");
    let t = ui.succTy || (course() && course().type === "dist" ? "dist" : "time");
    if (t === "dist" && !hasD && hasT) t = "time";
    if (t === "time" && !hasT && hasD) t = "dist";
    return { t, hasT, hasD, nT: C.filter(c => c.type !== "dist").length, nD: C.filter(c => c.type === "dist").length }; }
function succCfgHtml() {
    const st = S.settings, sc = st.scoring, o = SUCC(), T = succTxt(), Y = succTy(), stepP = st.soucoupe ? 0.5 : 1;
    const pts = sc.contrat ? ` <span class="hint">· ${sc.contratMode === "impose" ? "contrat imposé" : "contrat choisi par l'élève"} · vert +${fmt(+sc.contratPts || 0, 1)} pt, orange +${fmt(+sc.nearPts || 0, 1)} pt${+sc.bonusAll ? ", bonus tout vert +" + fmt(+sc.bonusAll, 1) : ""}</span>` : ` <span class="hint">· le contrat ne rapporte pas de points (case « Contrat » décochée) : les couleurs restent affichées pour l'élève et l'enseignant</span>`;
    const tabs = Y.hasT && Y.hasD ? `<div class="seg" role="group" aria-label="Type de course"><button data-action="succTy" data-v="time" aria-pressed="${Y.t === "time"}">⏱ Courses au temps (${Y.nT})</button><button data-action="succTy" data-v="dist" aria-pressed="${Y.t === "dist"}">📏 Courses sur distance (${Y.nD})</button></div>` : `<p class="hint">Courses programmées : ${Y.hasD ? "sur distance (chronométrées)" : "au temps (plots)"}.</p>`;
    const leg = (a, b, c) => `<div class="legend"><span><i style="border-color:var(--good);background:var(--good-soft)"></i>${a}</span><span><i style="border-color:var(--warn);background:var(--warn-soft)"></i>${b}</span><span><i style="border-color:var(--bad);background:var(--bad-soft)"></i>${c}</span></div>`;
    if (Y.t === "dist") {
        const c = st.courses.find(x => x.type === "dist" && !x.game), tg = 240, ok = Math.round(tg * (+sc.tolOk || 0) / 100), ne = Math.round(tg * (+sc.tolNear || 0) / 100);
        return `<div class="succ-box"><h3>Réussite d'une série (code couleur)${pts}</h3>${tabs}
    <p class="hint">Course sur distance : l'élève vise un temps ; la série est réussie selon l'écart au temps visé.</p>
    <div class="row"><label class="f" for="tolOk">🟢 Vert si écart au temps visé ≤ (%)<input type="number" id="tolOk" value="${sc.tolOk}" min="0" step="0.5"></label>
      <label class="f" for="tolNear">🟠 Orange si écart ≤ (%)<input type="number" id="tolNear" value="${sc.tolNear}" min="0" step="0.5"></label></div>
    ${leg("Temps visé tenu à ±" + fmt(+sc.tolOk || 0, 1) + " %", "À ±" + fmt(+sc.tolNear || 0, 1) + " %", "Au-delà")}
    <p class="hint">Exemple : temps visé 4:00 (240 s), vert à ±${ok} s, orange à ±${ne} s.${c ? " Course concernée : " + esc(c.name) + "." : ""} Le réglage part avec le QR de la séance.</p></div>`;
    }
    return `<div class="succ-box"><h3>Réussite d'une série (code couleur)${pts}</h3>${tabs}
    <p class="hint">Course au temps : l'élève vise un nombre de plots ; la série est réussie selon l'écart à ce nombre.</p>
    <div class="seg" role="group" aria-label="Critère de réussite"><button data-action="succMode" data-v="plots" aria-pressed="${o.mode === "plots"}">Écart au contrat en plots</button><button data-action="succMode" data-v="pct" aria-pressed="${o.mode === "pct"}">Écart en % de la distance</button></div>
    <div class="row" style="margin-top:6px">${o.mode === "pct" ? `<label class="f">🟢 Vert si écart ≤ (%)<input type="number" data-succ="okPct" value="${o.okPct}" min="0" step="1" style="width:90px"></label><label class="f">🟠 Orange si écart ≤ (%)<input type="number" data-succ="nearPct" value="${o.nearPct}" min="0" step="1" style="width:90px"></label>`
        : `<label class="f">🟢 Vert si écart ≤ (plots)<input type="number" data-succ="okP" value="${o.okP}" min="0" step="${stepP}" style="width:90px"></label><label class="f">🟠 Orange si écart ≤ (plots)<input type="number" data-succ="nearP" value="${o.nearP}" min="0" step="${stepP}" style="width:90px"></label>`}</div>
    ${leg(T.ok + " · " + T.okD, T.near, T.far)}
    <p class="hint">${o.mode === "pct" ? "Exemple : 20 plots prévus, vert à " + fmt(o.okPct, 0) + " % = " + fmt(20 * o.okPct / 100, 1) + " plot(s) d'écart au plus, orange à " + fmt(o.nearPct, 0) + " % = " + fmt(20 * o.nearPct / 100, 1) + " plot(s)." : st.soucoupe ? "Soucoupes activées (Piste & plots) : un seuil de 0,5 plot compte une soucoupe comme réussie." : "Plots entiers (soucoupes désactivées dans Piste & plots)."} Le réglage part avec le QR de la séance.</p></div>`;
}
'''+s[a1:]
# bloc toujours visible (même sans points de contrat), placé après la partie Contrat
sub('''    ${succCfgHtml()}
    <div class="row">
      <label class="f" for="contratPts">''','''    <div class="row">
      <label class="f" for="contratPts">''')
sub('''    <h3>Courses sur distance (chronométrées)</h3>
    <div class="row">
      <label class="f" for="tolOk">Vert si écart au temps visé ≤ (%)<input type="number" id="tolOk" value="${sc.tolOk}" min="0" step="0.5"></label>
      <label class="f" for="tolNear">Orange si écart ≤ (%)<input type="number" id="tolNear" value="${sc.tolNear}" min="0" step="0.5"></label>
      <label class="f" for="ptsPerKmh">''','''    ${succCfgHtml()}
    <h3>Courses sur distance (chronométrées)</h3>
    <div class="row">
      <label class="f" for="ptsPerKmh">''')
sub('''<p class="hint">Exemple : temps visé 4:00 (240 s), vert à ±3 %''','''<p class="hint">Les seuils vert et orange se règlent dans « Réussite d'une série », onglet « Courses sur distance ». Exemple : temps visé 4:00 (240 s), vert à ±3 %''')
sub('''        case "succMode":''','''        case "succTy":
            ui.succTy = el.dataset.v === "dist" ? "dist" : "time";
            render();
            break;
        case "succMode":''')

# D. QR de séance : clé distincte pour la réussite (la clé « sc » est celle des soucoupes)
sub('''tol: [st.scoring.tolOk, st.scoring.tolNear], sc: SUCC(), pil:''','''tol: [st.scoring.tolOk, st.scoring.tolNear], su: SUCC(), pil:''')
sub('''    if (s_.sc && typeof s_.sc === "object")
        st.scoring.succ = s_.sc;''','''    if (s_.su && typeof s_.su === "object")
        st.scoring.succ = s_.su;''')

# E. tablette élève : auto et co-évaluation sur les seuls piliers de la séance
sub('''function obsPiliers() { const plan = CY().plan || [], p = plan.find(x => x.date === obsDay()); const on = pilOn(); if (p && p.pil.length) {''',
'''function obsPiliers() { if (isEleve() && S.seance && S.seance.pil && S.seance.pil.length)
    return epsPil(); const plan = CY().plan || [], p = plan.find(x => x.date === obsDay()); const on = pilOn(); if (p && p.pil.length) {''')

# F. Séquence : contenus créés depuis la séance, validation, ouverture dans la Leçon du jour
sub('''<button class="btn small" data-action="go" data-view="${C[2]}"${C[3] ? ` data-sub="${C[3]}"` : ""}>⚙ Régler</button>''',
'''<button class="btn small" data-action="pgCfg" data-i="${i}" data-c="${C[0]}">⚙ Créer ou régler</button>''')
sub('''|| `<span class="hint">Aucun élément : créez-le avec « ⚙ Régler ».</span>`}''','''|| `<span class="hint">Aucun élément : créez-le avec « ⚙ Créer ou régler ».</span>`}''')
sub('''function renderProg() {
    const plan = cyclePlan(), on = CY().piliers, items = progItems(), today = todayKey();''','''/* 8.7.1 · Ce que l'enseignant crée en partant d'une séance (« ⚙ Créer ou régler ») s'ajoute à ses contenus */
function pgAbsorb() {
    const f = ui.pgFrom;
    if (!f)
        return;
    ui.pgFrom = null;
    const p = cyclePlan()[f.i];
    if (!p)
        return;
    const add = pgItemsOf(f.cat).map(x => x[0]).filter(id => f.before.indexOf(id) < 0 && p.items.indexOf(id) < 0);
    if (!add.length)
        return;
    add.forEach(id => p.items.push(id));
    p.ok = false;
    persist();
    toast(`Ajouté aux contenus de la séance ${f.i + 1} : ${add.map(id => progLabel(id).split(" · ")[0]).join(", ")}`);
}
function pgFromBar() {
    const f = ui.pgFrom;
    if (!f || !isProf() || (ui.view === "prep" && ui.sub === "prog"))
        return "";
    const C = PG_CATS.find(c => c[0] === f.cat);
    return `<div class="pres-box pg-from"><b>🗓️ Séance ${f.i + 1} de la séquence</b> · ${C ? esc(C[1]) : ""} : ce que vous créez ici est ajouté à ses contenus.<div class="btn-row"><button class="btn small primary" data-action="go" data-view="prep" data-sub="prog">↩ Revenir à la séquence</button></div></div>`;
}
function pgReady(p) { return p.items.length > 0 && p.pil.length > 0; }
function pgStateHtml(p, i, today) {
    const ready = pgReady(p), miss = [!p.items.length ? "un contenu" : "", !p.pil.length ? "un pilier" : ""].filter(Boolean).join(" et ");
    return `<div class="pg-val ${p.ok ? "on" : ""}"><div class="row" style="gap:8px;align-items:center">
      ${p.ok ? `<span class="chip good">✓ Séance validée</span>` : ready ? `<span class="chip">À valider</span>` : `<span class="chip warn">Ajoutez ${miss}</span>`}
      ${p.ok ? `<button class="btn small ghost" data-action="pgOk" data-i="${i}">Modifier la validation</button>` : `<button class="btn primary" data-action="pgOk" data-i="${i}" ${ready ? "" : "disabled"}>✓ Valider la séance</button>`}
      ${p.ok ? `<button class="btn primary" data-action="pgOpen" data-i="${i}">▶ Ouvrir dans la Leçon du jour</button><button class="btn orange" data-action="pgShare" data-i="${i}">📲 Partager (QR de séance)</button>` : ""}</div>
      <p class="hint">${p.ok ? (p.date === today ? "Séance du jour : les tablettes élèves la reçoivent avec le QR de séance (contenus, piliers, échauffement, réglages)." : "« Ouvrir dans la Leçon du jour » la date d'aujourd'hui, choisit sa première course et ouvre la Leçon du jour ; partagez-la ensuite avec le QR de séance.") : "Choisissez les contenus et les piliers, puis validez la séance pour l'ouvrir dans la Leçon du jour et la partager."}</p></div>`;
}
function renderProg() {
    pgAbsorb();
    const plan = cyclePlan(), on = CY().piliers, items = progItems(), today = todayKey();''')
sub('''    ${p.date === today ? `<div class="row" style="margin-top:6px"><button class="btn primary" data-action="go" data-view="course">▶ Lancer la leçon du jour</button></div>` : ""}''','''    ${pgStateHtml(p, i, today)}''')
sub('''      ${p.date === today ? `<span class="chip good">Aujourd'hui</span>` : ""}</div>''','''      <span class="row" style="gap:6px">${p.ok ? `<span class="chip good">✓ Validée</span>` : ""}${p.date === today ? `<span class="chip good">Aujourd'hui</span>` : ""}</span></div>''')
# modification d'une séance validée : à revalider
sub('''            const p_ = cyclePlan()[+el.dataset.i], arr = a === "pgItem" ? p_.items : p_.pil, i_ = arr.indexOf(el.dataset.v);''','''            const p_ = cyclePlan()[+el.dataset.i], arr = a === "pgItem" ? p_.items : p_.pil, i_ = arr.indexOf(el.dataset.v);
            if (p_.ok) {
                p_.ok = false;
                toast("Séance modifiée : validez-la de nouveau.");
            }''')
sub('''        case "pgGo":''','''        case "pgCfg": {
            const i_ = +el.dataset.i, C_ = PG_CATS.find(c => c[0] === el.dataset.c);
            if (!C_)
                break;
            ui.pgFrom = { i: i_, cat: C_[0], before: pgItemsOf(C_[0]).map(x => x[0]) };
            ui.pgAdd = null;
            go(C_[2], C_[3]);
            break;
        }
        case "pgOk": {
            const p_ = cyclePlan()[+el.dataset.i];
            if (!p_)
                break;
            if (!p_.ok && !pgReady(p_)) {
                toast("Ajoutez au moins un contenu et un pilier.");
                break;
            }
            p_.ok = !p_.ok;
            persist();
            const sy = scrollY;
            render();
            scrollTo(0, sy);
            if (p_.ok)
                toast(`Séance ${+el.dataset.i + 1} validée.`);
            break;
        }
        case "pgOpen":
        case "pgShare": {
            const plan_ = cyclePlan(), i_ = +el.dataset.i, p_ = plan_[i_], t_ = todayKey();
            if (!p_ || !p_.ok)
                break;
            const doIt = () => {
                plan_.forEach((q, j) => { if (j !== i_ && q.date === t_)
                    q.date = ""; });
                p_.date = t_;
                const c_ = p_.items.map(id => /^course:/.test(id) ? S.settings.courses.find(c => "course:" + c.id === id) : null).find(Boolean);
                if (c_ && !(race().chrono && race().chrono.status === "running"))
                    S.currentCourseId = c_.id;
                persist();
                if (a === "pgShare")
                    go("echange", "qr");
                else {
                    go("course");
                    toast(`Séance ${i_ + 1} ouverte dans la Leçon du jour. Partagez-la avec « 📲 Partager la séance ».`);
                }
            };
            const other = plan_.findIndex((q, j) => j !== i_ && q.date === t_);
            if (p_.date === t_)
                doIt();
            else
                confirmBox(`Séance ${i_ + 1} aujourd'hui`, (p_.date ? `Cette séance était datée du ${p_.date.split("-").reverse().join("/")}. ` : "") + "Elle sera datée d'aujourd'hui pour être la Leçon du jour" + (other >= 0 ? ` (la séance ${other + 1}, prévue aujourd'hui, perd sa date)` : "") + ".", "Ouvrir", doIt);
            break;
        }
        case "pgGo":''')
# barre « revenir à la séquence » sur les écrans ouverts depuis une séance + partage depuis la Leçon du jour
sub('''    return `<div class="btn-row">${backBtn()}</div>
    <div class="card strong compact sect-head"><h2>${P_.ico} ${P_.t}</h2>''','''    return `<div class="btn-row">${backBtn()}</div>${pgFromBar()}
    <div class="card strong compact sect-head"><h2>${P_.ico} ${P_.t}</h2>''')
sub('''      ${backBtn()}${isEleve() ? teamChip() + evalPendBtn() + pjBtn() : classPicker() + partChip()}${courseBar(false)}</div>${partPanel()}`;''','''      ${backBtn()}${isEleve() ? teamChip() + evalPendBtn() + pjBtn() : classPicker() + partChip() + lessonShareBtn()}${courseBar(false)}</div>${pgFromBar()}${partPanel()}`;''')
sub('''function teamChip() {''','''function lessonShareBtn() { const q = typeof qrLesson === "function" ? qrLesson() : null; return q ? `<button class="btn small orange" data-action="go" data-view="echange" data-sub="qr" title="QR de séance pour les tablettes élèves">📲 Partager la séance${q.ok ? " ✓" : ""}</button>` : ""; }
function teamChip() {''')
# échauffement imposé : il devient aussi celui de la séance partagée
sub('''        case "wImp":
            W_().imp = el.dataset.id;
            persist();''','''        case "wImp": {
            W_().imp = el.dataset.id;
            const q_ = qrLesson();
            if (q_) {
                q_.items = q_.items.filter(x => !/^warm:/.test(x));
                q_.items.unshift("warm:" + el.dataset.id);
                toast("Échauffement ajouté aux contenus de la séance partagée.");
            }
            persist();''')
sub('''            renderWarmProf();
            break;
        case "wNew": {''','''            renderWarmProf();
            break;
        }
        case "wNew": {''')

# G. Affichage élèves : récapitulatif de ce que la tablette élève proposera
sub('''        eleves: elvCfgHtml() + `<section class="card strong par-sec">''','''        eleves: elvCfgHtml() + elvLessonHtml() + `<section class="card strong par-sec">''')
sub('''/* Bouton « Écouter » (tablette élève) : lit les titres et paragraphes de l'écran */''','''/* 8.7.1 · Ce que la tablette élève proposera pour la leçon du jour, d'après les réglages de l'enseignant */
function elvLessonHtml() {
    const q = qrLesson(), c = EVC(), P_ = q && q.pil.length ? q.pil.map(id => CY().piliers.find(x => x.id === id)).filter(Boolean) : pilOn();
    const ev = { none: "aucune grille", auto: "auto-évaluation", co: "co-évaluation", both: "auto-évaluation et co-évaluation" }[c.mode] || c.mode;
    return `<section class="card par-sec"><h2>📝 Leçon du jour sur les tablettes élèves</h2>
    <p>Séance partagée : <b>${q ? esc(q.title || "Séance") + (q.date ? " · " + q.date.split("-").reverse().join("/") : "") : "aucune séance datée"}</b>${q && q.ok ? ` <span class="chip good">✓ Validée</span>` : q ? ` <span class="chip warn">non validée</span>` : ""}</p>
    <p>Évaluation proposée aux élèves : <b>${ev}</b>${c.mode !== "none" ? ` ${c.when === "course" ? "à la fin de chaque course" : "à la fin de la séance"}, <b>seulement sur les piliers de la séance</b> : ${P_.map(x => esc((x.ico || "") + " " + x.name)).join(", ") || "aucun pilier"}` : ""}.</p>
    <div class="btn-row"><button class="btn small" data-action="go" data-view="prep" data-sub="obs">📝 Régler la grille (Observation & co-observation)</button><button class="btn small" data-action="go" data-view="prep" data-sub="prog">🗓️ Piliers de la séance (Séquence)</button></div></section>`;
}
/* Bouton « Écouter » (tablette élève) : lit les titres et paragraphes de l'écran */''')
sub('''.gx{--gx-cond''','''.pg-val{margin-top:8px;padding:8px 10px;border:2px dashed var(--line);border-radius:12px}.pg-val.on{border:2px solid var(--good);background:var(--good-soft)}
.pg-from{margin:6px 0;border-color:var(--lane)}.succ-box{margin-top:10px;padding:10px 12px;border:2px solid var(--line);border-radius:12px;background:var(--surface-2)}
.gx{--gx-cond''')
sub('Version 8.7.0-alpha · ⓘ','Version 8.7.1-alpha · ⓘ')
sub('version: "8.7.0-alpha", date: "9 décembre 2026"','version: "8.7.1-alpha", date: "9 décembre 2026"')
open(p,'w',encoding='utf-8').write(s); print('ok')
