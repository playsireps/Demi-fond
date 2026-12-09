# 8.7.2 · Auto et co-évaluation entièrement réglables ; attendus « valider pour tous » ; pilotage = suivi individualisé ;
# projet de course choisi par l'élève, détail à la demande, validation pour chacun ou pour tous.
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:90]); s=s.replace(a,b)

# ---------- 1. Auto et co-évaluation réglables ----------
sub('''function evGridCfgHtml() {
    const c = EVC();''','''/* 8.7.2 · Réglages de la grille : piliers évalués, éléments affichés, critères de l'enseignant, remarque, qui co-évalue qui */
function EVX() { const c = EVC(); if (c.pil !== "choix")
    c.pil = "seance"; if (!Array.isArray(c.pilSel))
    c.pilSel = []; ["cont", "crit", "desc"].forEach(k => { if (c[k] === undefined)
    c[k] = true; }); c.com = !!c.com; if (!Array.isArray(c.extra))
    c.extra = []; if (c.coWho !== "plan")
    c.coWho = "libre"; return c; }
function evItems() {
    const c = EVX();
    let P_ = c.pil === "choix" && c.pilSel.length ? pilOn().filter(q => c.pilSel.indexOf(q.id) >= 0) : obsPiliers();
    P_ = P_.map(q => Object.assign({}, q, { cont: c.cont ? (q.cont || []) : [], crit: c.crit ? (q.crit || []) : [], desc: c.desc ? (q.desc || []) : [] }));
    return P_.concat(c.extra.filter(x => x.t).map(x => ({ id: x.id, ico: "✳️", name: x.t, cont: [], crit: [], desc: c.desc ? (x.d || []) : [] })));
}
function evExtraCols() { return EVX().extra.filter(x => x.t).map(x => ({ id: x.id, ico: "✳️", name: x.t })); }
function evOptsHtml() {
    const c = EVX(), on = pilOn(), dis = c.mode === "none" ? "disabled" : "";
    const tg = (k, l) => `<button data-action="evOpt" data-k="${k}" aria-pressed="${!!c[k]}" ${dis}>${c[k] ? "✓ " : ""}${l}</button>`;
    return `<div class="opt-stack ev-opts">
      <div><span class="opt-l">Piliers évalués</span><div class="seg wrap" role="group"><button data-action="evCfg" data-k="pil" data-v="seance" aria-pressed="${c.pil === "seance"}" ${dis}>🗓️ Ceux de la séance</button><button data-action="evCfg" data-k="pil" data-v="choix" aria-pressed="${c.pil === "choix"}" ${dis}>✋ Mon choix</button></div>
        ${c.pil === "choix" ? `<div class="prog-chips" style="margin-top:6px">${on.map(q => `<button class="pg-chip pil ${c.pilSel.indexOf(q.id) >= 0 ? "on" : ""}" data-action="evPil" data-v="${q.id}" ${dis}>${esc(q.ico || "")} ${esc(q.name)}</button>`).join("")}</div>${c.pilSel.length ? "" : `<p class="hint">Aucun pilier choisi : ceux de la séance sont utilisés.</p>`}` : ""}</div>
      <div><span class="opt-l">Affiché sous chaque pilier</span><div class="seg wrap" role="group">${tg("cont", "🎯 Ce que j'apprends")}${tg("crit", "👀 Critères à observer")}${tg("desc", "Descripteurs des degrés")}</div></div>
      <div><span class="opt-l">Remarque écrite</span><div class="seg wrap" role="group">${tg("com", "💬 L'élève ajoute une remarque ou un conseil")}</div></div>
      ${c.mode === "co" || c.mode === "both" ? `<div><span class="opt-l">Qui co-évalue qui</span><div class="seg wrap" role="group"><button data-action="evCfg" data-k="coWho" data-v="libre" aria-pressed="${c.coWho === "libre"}">🙋 L'élève choisit son camarade</button><button data-action="evCfg" data-k="coWho" data-v="plan" aria-pressed="${c.coWho === "plan"}">🤝 Le binôme prévu (plan ci-dessus)</button></div></div>` : ""}
      <div><span class="opt-l">Critères ajoutés par l'enseignant (évalués aussi en 4 degrés)</span>
        ${c.extra.map((x, i) => `<div class="ev-x"><input data-evx="${i}" data-k="t" value="${esc(x.t)}" placeholder="Critère, ex. Je respecte les consignes de sécurité" aria-label="Critère ${i + 1}" ${dis}>
          <div class="ev-xd">${[0, 1, 2, 3].map(d => `<input data-evx="${i}" data-k="d${d}" value="${esc((x.d || [])[d] || "")}" placeholder="Degré ${d + 1} · ${esc(lvlName(d + 1))}" aria-label="Critère ${i + 1}, degré ${d + 1}" ${dis}>`).join("")}</div>
          <button class="btn small ghost danger" data-action="evXDel" data-i="${i}" aria-label="Retirer ce critère">✕</button></div>`).join("")}
        <button class="btn small" data-action="evXAdd" ${dis}>＋ Ajouter un critère</button></div>
    </div>`;
}
function evGridCfgHtml() {
    const c = EVC();''')
sub('''    <p class="hint">${c.mode === "none" ? "Aucune grille ne s'affiche sur les tablettes élèves."''','''    ${evOptsHtml()}
    <p class="hint">${c.mode === "none" ? "Aucune grille ne s'affiche sur les tablettes élèves."''')
# grille élève
sub('''const c = EVC(), list = sortStudents(runners(), "nom"), d = dayKey(), A = autoData(null, d), O = obsData(null, d), P_ = obsPiliers(), ctx = S.evalPend || { key: "libre", label: "séance du jour" };''',
'''const c = EVX(), list = sortStudents(runners(), "nom"), d = dayKey(), A = autoData(null, d), O = obsData(null, d), P_ = evItems(), ctx = S.evalPend || { key: "libre", label: "séance du jour" };''')
sub('''    ${m === "co" && me ? `<h3>2. J'évalue</h3><div class="fo-grid">${list.filter(s => s.id !== me.id).map(''','''    ${m === "co" && me ? `<h3>2. J'évalue</h3>${c.coWho === "plan" && coTarget(me.id) ? `<p class="hint">Ton enseignant a prévu ton binôme.</p>` : ""}<div class="fo-grid">${list.filter(s => s.id !== me.id && (c.coWho !== "plan" || !coTarget(me.id) || s.id === coTarget(me.id))).map(''')
sub('''    ${evGrid(P_, cur, m === "auto" ? "evSetA" : "evSetC")}''','''    ${evGrid(P_, cur, m === "auto" ? "evSetA" : "evSetC")}
    ${c.com ? (() => { const cm = m === "auto" ? (((A[me.id] || {}).ctx || {})[ctx.key] || {}).com : (O[other.id] && O[other.id].by === me.id && O[other.id].ctx === ctx.key ? O[other.id].com : ""); return `<label class="f">💬 ${m === "auto" ? "Ma remarque pour la prochaine fois" : "Mon conseil pour " + esc(other.prenom)}<textarea rows="2" data-evrem="${m}" maxlength="300">${esc(cm || "")}</textarea></label>`; })() : ""}''')
sub('''function evalPendBtn() {''','''function coTarget(sid) { const M = isEleve() ? (S.settings.obsMap || {}) : obsMap(); return M[sid] || null; }
function evalPendBtn() {''')
# actions
sub('''        case "evCfg":
            EVC()[el.dataset.k] = el.dataset.v;''','''        case "evOpt":
            EVX()[el.dataset.k] = !EVX()[el.dataset.k];
            persist();
            render();
            break;
        case "evPil": {
            const L_ = EVX().pilSel, j_ = L_.indexOf(el.dataset.v);
            if (j_ >= 0)
                L_.splice(j_, 1);
            else
                L_.push(el.dataset.v);
            persist();
            render();
            break;
        }
        case "evXAdd":
            EVX().extra.push({ id: "x" + uid(), t: "", d: ["", "", "", ""] });
            persist();
            render();
            break;
        case "evXDel":
            EVX().extra.splice(+el.dataset.i, 1);
            persist();
            render();
            break;
        case "evCfg":
            EVC()[el.dataset.k] = el.dataset.v;''')
sub('''    if (d.rgt) {
        const G = rgEdit();''','''    if (d.evx != null && d.evx !== "") {
        const x = EVX().extra[+d.evx];
        if (x) {
            if (d.k === "t")
                x.t = t.value.trim();
            else {
                x.d = x.d || ["", "", "", ""];
                x.d[+d.k.slice(1)] = t.value.trim();
            }
            persist();
        }
        return;
    }
    if (d.evrem) {
        if (!seanceApres())
            return;
        const ctx = (S.evalPend || { key: "libre" }).key, dd = dayKey(), me = ui.evMe, v = t.value.trim().slice(0, 300);
        if (!me)
            return;
        if (d.evrem === "auto") {
            const A = autoData(null, dd), o = A[me] = A[me] || { deg: {}, ctx: {} };
            o.ctx = o.ctx || {};
            const cx = o.ctx[ctx] = o.ctx[ctx] || { deg: {} };
            cx.com = v;
            o.com = v;
            o.ts = Date.now();
        }
        else {
            const rid = ui.evRun, D = obsData(null, dd);
            if (!rid)
                return;
            let o = D[rid];
            if (!o || o.by !== me || o.ctx !== ctx)
                o = D[rid] = { by: me, deg: {}, ctx };
            o.com = v;
            o.ts = Date.now();
        }
        persist();
        return;
    }
    if (d.rgt) {
        const G = rgEdit();''')
# transmission des remarques
sub('''            aeS[id] = { deg: o.deg, ts: o.ts };''','''            aeS[id] = Object.assign({ deg: o.deg, ts: o.ts }, o.com ? { com: o.com } : {});''')
sub('''            D[sid] = { deg: o.deg, ts: o.ts };''','''            D[sid] = Object.assign({ deg: o.deg, ts: o.ts }, o.com ? { com: String(o.com).slice(0, 300) } : {});''')
sub('''    if (o.deg && Object.keys(o.deg).length) {
            aeS''','''    if ((o.deg && Object.keys(o.deg).length) || o.com) {
            aeS''',0) if False else None
s=s.replace('''Object.entries(ae).forEach(([id, o]) => { if (o.deg && Object.keys(o.deg).length) {''','''Object.entries(ae).forEach(([id, o]) => { if ((o.deg && Object.keys(o.deg).length) || o.com) {''',1)
# résultats enseignant : critères ajoutés + remarques
sub('''    const c = EVC(), k = cls(), on = pilOn(), A = k.autoEl || {}, O = k.obsEl || {},''','''    const c = EVC(), k = cls(), on = pilOn().concat(evExtraCols()), A = k.autoEl || {}, O = k.obsEl || {},''')
sub('''<th>Co-évalué par</th></tr></thead><tbody>
      ${list.filter(s => (A[date] || {})[s.id] || (O[date] || {})[s.id])''','''<th>Co-évalué par</th><th>Remarques</th></tr></thead><tbody>
      ${list.filter(s => (A[date] || {})[s.id] || (O[date] || {})[s.id])''')
sub('''<td>${o ? esc(nm(o.by)) : "–"}</td></tr>`; }).join("")}''','''<td>${o ? esc(nm(o.by)) : "–"}</td><td>${[((A[date] || {})[s.id] || {}).com ? "🙋 " + esc(((A[date] || {})[s.id] || {}).com) : "", o && o.com ? "🤝 " + esc(o.com) : ""].filter(Boolean).join("<br>") || "–"}</td></tr>`; }).join("")}''')
sub('''$("#main").innerHTML = sectHeader() + `<p class="ck-sub">Qui observe qui et quelle grille s'affiche sur les tablettes : Je prépare › 👀 Observation & co-observation.</p>''','''$("#main").innerHTML = sectHeader() + `<div class="row" style="gap:8px;align-items:center;margin-bottom:6px"><button class="btn" data-action="go" data-view="prep" data-sub="obs">⚙ Régler l'auto et la co-évaluation</button><span class="hint">Grille, piliers, critères ajoutés, remarque, binômes : Je prépare › 👀 Observation & co-observation.</span></div>''')

# ---------- 2. Attendus : valider pour tous ; pilotage = suivi individualisé ----------
sub('''    <p class="ck-sub">Attendus individualisés : bouton « ▾ Analyse » de chaque élève, ci-dessous.</p>
  </section>
  <section class="panel" id="ctPil">''','''    ${imposed() ? `<p class="ck-sub"><span class="chip warn">Contrat imposé</span> L'attendu s'applique à tous les élèves.</p>` : (() => { const nv = rows.filter(R => R.cv && R.cv.st === "valide").length; return `<div class="row ct-all" style="gap:8px;align-items:center"><button class="btn primary" data-action="ctValAll" data-scope="att" ${nv === rows.length ? "disabled" : ""}>✓ Valider pour toute la classe</button><span class="hint">${nv} / ${rows.length} validé(s). Chaque élève est validé avec son projet ; sans projet, avec l'attendu ci-dessus.</span></div>`; })()}
    <p class="ck-sub">Attendus individualisés (un élève en particulier) : dans le suivi individualisé, bouton « ▾ Analyse ».</p>
  </section>
  ${!ui.ctPilOn ? `<section class="panel" id="ctPil"><div class="row between"><h2>📋 Suivi individualisé</h2><button class="btn" data-action="ctPilOn">📋 Ouvrir le tableau de pilotage</button></div>
    <p class="hint">Pour suivre un élève en particulier : projet, attendu individualisé, validation ou ajustement, réalisé et régularité. Facultatif quand toute la classe est validée.</p></section>` : `
  <section class="panel" id="ctPil">''')
sub('''    <div class="row between"><h2>📋 Tableau de pilotage</h2><label class="row" style="gap:6px">''','''    <div class="row between"><h2>📋 Suivi individualisé · tableau de pilotage</h2><button class="btn small ghost" data-action="ctPilOn">▴ Fermer</button><label class="row" style="gap:6px">''')
sub('''    <tbody>${trs || `<tr><td colspan="8" class="empty">Aucun élève pour ce filtre.</td></tr>`}</tbody></table></div>
  </section>`;''','''    <tbody>${trs || `<tr><td colspan="8" class="empty">Aucun élève pour ce filtre.</td></tr>`}</tbody></table></div>
  </section>`}`;''')
sub('''function renderPilotage() {
    if (ui.sub === "pilotage" || !ui.sub)
        ui.sub = "contrats";''','''function renderPilotage() {
    if (ui.sub === "pilotage")
        ui.ctPilOn = true;
    if (ui.sub === "pilotage" || !ui.sub)
        ui.sub = "contrats";''')
sub('''<a class="btn small ghost" href="#ctPil">📋 Pilotage des projets</a><a class="btn small ghost" href="#ctObj">✎ Objectifs par série</a>''','''<a class="btn small ghost" href="#ctObj">📝 Projet de course</a><a class="btn small ghost" href="#ctPil">📋 Suivi individualisé</a>''')
# ordre : attendus, projet de course, suivi individualisé
sub('''    $("#main").innerHTML = a + `<div id="ctObj"></div>` + b;''','''    const cut = a.indexOf('<section class="panel" id="ctPil">');
    $("#main").innerHTML = (cut > 0 ? a.slice(0, cut) : a) + `<div id="ctObj"></div>` + b + (cut > 0 ? a.slice(cut) : "");''')

# ---------- 3. Projet de course : choisi par l'élève, détail à la demande, validation ----------
sub('''function renderVmaCore() {''','''/* 8.7.2 · Valeurs du projet : celles choisies par l'élève, sinon celles proposées automatiquement (objectif de la série) */
function ctAutoV(s) { return P().map((_, i) => { const q = ctProj(s, i); if (q)
    return q.v; const t = targetPct(s.id, i); return t != null && !isNaN(t) ? +t : null; }); }
function pjValHtml() {
    const c = course(), list = sortStudents(cls().students.filter(s => s.runs !== false), "nom");
    const det = `<button class="btn" data-action="pjDet" aria-expanded="${!!ui.pjDet}">${ui.pjDet ? "▴ Replier le détail" : "▾ Ouvrir le détail (série par série, plots, temps)"}</button>`;
    if (imposed())
        return `<section class="panel pj-val"><div class="row between"><h2>📝 Projet de course · ${esc(c.name)}</h2>${det}</div>
    <p class="hint"><span class="chip warn">Contrat imposé</span> Les élèves ne choisissent pas leur projet : chacun court à l'attendu (% de VMA par série). Ouvrez le détail si besoin.</p></section>`;
    const R = list.map(s => { const r = ctRow(s); return { s, r, own: r.pS !== "manquant", v: ctAutoV(s), ok: !!(r.cv && r.cv.st === "valide") }; });
    const nOk = R.filter(x => x.ok).length, nOwn = R.filter(x => x.own).length;
    return `<section class="panel pj-val"><div class="row between"><h2>📝 Projet de course · choisi par l'élève · ${esc(c.name)}</h2>${det}</div>
    <p class="hint">Chaque élève choisit son projet (sur sa tablette ou avec vous). Tant qu'il ne l'a pas fait, la valeur affichée est <b>proposée automatiquement</b> : l'objectif de la série, d'après sa VMA. Validez chaque projet, ou tous d'un coup ; le détail sert seulement à modifier une valeur.</p>
    <div class="row" style="gap:8px;align-items:center"><span class="chip">${nOwn} choisi(s) par l'élève</span><span class="chip">${R.length - nOwn} proposé(s) automatiquement</span><span class="chip ${nOk === R.length && R.length ? "good" : ""}">${nOk} / ${R.length} validé(s)</span>
      <button class="btn primary" data-action="ctValAll" data-scope="proj" ${nOk === R.length ? "disabled" : ""}>✓ Valider pour tous</button></div>
    <div class="pj-grid">${R.map(x => `<div class="pj-v ${x.ok ? "on" : ""}"><b>${esc(x.s.prenom)} ${esc((x.s.nom || "")[0] || "")}.</b><span class="ct-v">${ctFmtL(x.ok && x.r.val ? x.r.val : x.v)}</span><span class="ct-src">${x.own ? "choisi par l'élève" : "proposé automatiquement"}${x.ok && x.r.val && ctFmtL(x.r.val) !== ctFmtL(x.v) ? " · modifié depuis la validation" : ""}</span>
      ${x.ok ? `<span class="row" style="gap:4px">${ctTag("ok", "✓ validé")}<button class="btn small ghost" data-action="ctClr" data-sid="${x.s.id}">Annuler</button></span>` : `<button class="btn small primary" data-action="ctValP" data-sid="${x.s.id}" ${x.v.some(v => v != null) ? "" : "disabled"}>✓ Valider</button>`}</div>`).join("") || `<p class="empty">Aucun élève partant.</p>`}</div></section>`;
}
function renderVmaCore() {''')
sub('''        contrats: isDist() ? contratsDistHtml() : `  <section class="panel">
    <div class="row between"><h2>Projet de course · ${esc(course().name)}</h2>''','''        contrats: pjValHtml() + (!ui.pjDet ? "" : isDist() ? contratsDistHtml() : `  <section class="panel">
    <div class="row between"><h2>Détail des projets · série par série · ${esc(course().name)}</h2>''')
sub('''      ${S.settings.scoring.targetUnit === "plots" && P().length > 1 ? `<p class="hint">« ⇉ même nombre partout » recopie le nombre de plots de la série 1 de l'élève sur toutes ses séries ; vous pouvez ensuite modifier chaque série.</p>` : ""}`}
  </section>
`''','''      ${S.settings.scoring.targetUnit === "plots" && P().length > 1 ? `<p class="hint">« ⇉ même nombre partout » recopie le nombre de plots de la série 1 de l'élève sur toutes ses séries ; vous pouvez ensuite modifier chaque série.</p>` : ""}`}
  </section>
`)''')
sub('''    return `<section class="panel">
    <div class="row between"><h2>Projet de course · ${esc(course().name)}</h2>''','''    return `<section class="panel">
    <div class="row between"><h2>Détail des projets · ${esc(course().name)}</h2>''')
sub('''        case "ctClr":
            delete ctRace().cv[el.dataset.sid];
            persist();
            renderPilotage();
            break;''','''        case "ctClr":
            delete ctRace().cv[el.dataset.sid];
            persist();
            render();
            break;
        case "ctValP": {
            const s_ = cls().students.find(x => x.id === el.dataset.sid);
            if (!s_ || imposed())
                break;
            const v_ = ctAutoV(s_);
            if (!v_.some(x => x != null))
                break;
            ctRace().cv[s_.id] = { st: "valide", v: v_, at: Date.now(), auto: ctRow(s_).pS === "manquant" ? 1 : 0 };
            persist();
            render();
            toast("✓ Projet de " + s_.prenom + " validé.");
            break;
        }
        case "ctValAll": {
            if (imposed())
                break;
            const sc_ = el.dataset.scope, L_ = cls().students.filter(x => x.runs !== false && !(ctRace().cv[x.id] && ctRace().cv[x.id].st === "valide"));
            confirmBox("Valider pour tous", sc_ === "att" ? `${L_.length} élève(s) : chacun est validé avec son projet ; sans projet, avec l'attendu de l'enseignant (milieu de la fourchette).` : `${L_.length} élève(s) : chacun est validé avec la valeur affichée (son choix, sinon la valeur proposée automatiquement).`, "Valider", () => {
                let n_ = 0;
                L_.forEach(x => { const R_ = ctRow(x), own = R_.pS !== "manquant";
                    const v_ = sc_ === "att" && !own ? R_.att.map(q => q && q.min != null ? ct1((q.min + q.max) / 2) : null) : ctAutoV(x);
                    if (!v_.some(y => y != null))
                        return;
                    ctRace().cv[x.id] = { st: "valide", v: v_, at: Date.now(), auto: own ? 0 : 1 };
                    n_++; });
                persist();
                render();
                toast(`✓ ${n_} projet(s) validé(s).`);
            });
            break;
        }
        case "ctPilOn":
            ui.ctPilOn = !ui.ctPilOn;
            render();
            if (ui.ctPilOn)
                setTimeout(() => { const e_ = $("#ctPil"); if (e_)
                    e_.scrollIntoView(); }, 30);
            break;
        case "pjDet":
            ui.pjDet = !ui.pjDet;
            render();
            setTimeout(() => { const e_ = $("#ctObj"); if (e_)
                e_.scrollIntoView(); }, 30);
            break;''')
sub('''.pg-val{margin-top:8px;''','''.pj-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:8px;margin-top:8px}.pj-v{display:flex;flex-direction:column;gap:3px;padding:8px 10px;border:2px solid var(--line);border-radius:12px;background:var(--surface)}.pj-v.on{border-color:var(--good);background:var(--good-soft)}
.ev-x{display:grid;grid-template-columns:1fr auto;gap:6px;margin:6px 0;padding:8px;border:2px dashed var(--line);border-radius:10px}.ev-x>input{grid-column:1}.ev-xd{grid-column:1;display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:4px}.ev-x>button{grid-column:2;grid-row:1}
.pg-val{margin-top:8px;''')
sub('Version 8.7.1-alpha · ⓘ','Version 8.7.2-alpha · ⓘ')
sub('version: "8.7.1-alpha", date: "9 décembre 2026"','version: "8.7.2-alpha", date: "9 décembre 2026"')
open(p,'w',encoding='utf-8').write(s); print('ok')
