# 8.9.0 · Onglet « 📓 Carnet » (barre du haut enseignant, bouton « Mon carnet » sur la tablette) ;
# cases « imposé par l'enseignant » par partie (échauffement, courses, tests, jeux, bilan) ; sinon l'élève prépare lui-même
# son entraînement dans son carnet, avec les mêmes informations ; l'enseignant récupère les entraînements de tous
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)

# ---------- barre du haut
sub('''        + B("bilans", "bilans", "synthese", "📊", "Bilans");''','''        + B("carnet", "carnetcfg", "carnet", "📓", "Carnet") + B("bilans", "bilans", "synthese", "📊", "Bilans");''')
sub('''    if (v === "course")
        return "chrono";
    if (u === "eleves")''','''    if (v === "course")
        return "chrono";
    if (v === "carnetcfg")
        return "carnet";
    if (u === "eleves")''')
sub('''        : isEleve() ? (ui.view === "home" ? "" : `<button class="btn small" data-action="go" data-view="home">⌂ Accueil</button>`) + listenBtnHtml() +''','''        : isEleve() ? (ui.view === "home" ? "" : `<button class="btn small" data-action="go" data-view="home">⌂ Accueil</button>`) + (CN().on && ui.view !== "carnet" ? `<button class="btn small" data-action="go" data-view="carnet">📓 Mon carnet</button>` : "") + listenBtnHtml() +''')

# ---------- imposé / libre
sub('''/* 8.8.3 · Leçon du jour dans le carnet : programme, séries et attendu de chaque course, échauffement, tests VMA */''','''/* 8.9 · Qui prépare l'entraînement : coché = imposé par l'enseignant ; décoché = l'élève le prépare dans son carnet */
const CN_PARTS = [["wu", "🔥", "L'échauffement"], ["crs", "🏃", "Les courses : séries, % de VMA, récupération"], ["test", "⚡", "Les tests VMA"], ["jeu", "🎲", "Les jeux"], ["bil", "🏁", "Le bilan de fin de leçon"]];
function cnImp(k) { const m = CN().imp; return !m || m[k] !== false; }
function cnImpMode() { const n = CN_PARTS.filter(x => cnImp(x[0])).length; return n === CN_PARTS.length ? "all" : n === 0 ? "none" : "part"; }
function cnImpLabel() { const m = cnImpMode(); return m === "all" ? "Carnet entièrement pré-rempli par l'enseignant" : m === "none" ? "L'élève prépare lui-même tout son entraînement" : "Carnet en partie pré-rempli : l'élève prépare " + CN_PARTS.filter(x => !cnImp(x[0])).map(x => x[2].split(" :")[0].toLowerCase()).join(", "); }
function cnImpHtml() {
    return `<section class="panel cn-imp"><h2>🧭 Qui prépare l'entraînement ?</h2>
    <p class="ck-sub">Cochez ce que vous imposez : l'élève le trouve déjà rempli dans son carnet. Ce qui n'est pas coché, l'élève le prépare lui-même, avec les mêmes informations que vous (exercices et durées, séries, % de VMA, récupération, distances et plots calculés).</p>
    <div class="ck-list">${CN_PARTS.map(([k, ico, l]) => `<label class="ck"><input type="checkbox" data-cnimp="${k}" ${cnImp(k) ? "checked" : ""}> ${ico} ${l} <small class="hint">· ${cnImp(k) ? "imposé" : "préparé par l'élève"}</small></label>`).join("")}</div>
    <div class="row" style="gap:8px;align-items:center;margin-top:6px"><span class="chip ${cnImpMode() === "all" ? "" : "good"}">${esc(cnImpLabel())}</span><button class="btn small" data-action="cnImpAll" data-v="1">Tout imposer</button><button class="btn small ghost" data-action="cnImpAll" data-v="0">Tout laisser à l'élève</button></div></section>`;
}
/* ---------- Entraînement préparé par l'élève (D.pl) ---------- */
function plOf(D) { const P_ = D.pl = D.pl || {}; P_.wu = P_.wu || { s: [] }; P_.wu.s = P_.wu.s || []; P_.c = P_.c || []; P_.t = P_.t || {}; P_.j = P_.j || {}; P_.b = P_.b || []; return P_; }
function plText(path, val, label) { return `<label class="f">${label}<textarea rows="3" data-cn="${path}">${esc(val || "")}</textarea></label>`; }
function plVma(s_, D) { return +D.vma || (s_ && +s_.vma) || null; }
function plWuHtml(D, U) {
    if (!CN().wu)
        return "";
    const P_ = plOf(D), tot = P_.wu.s.reduce((a, x) => a + (+x[2] || 0), 0), Ls = (U && U.L) || [];
    return `<section class="panel cn-pl"><h2>🔥 Mon échauffement <small class="chip good">je le prépare</small></h2>
    <p class="hint">Choisis tes exercices et leur durée, dans l'ordre. Tu peux partir d'un échauffement proposé, puis le modifier.</p>
    <div class="ep2-chips">${Ls.map((w, i) => `<button class="ep2-chip" data-action="cnPl" data-op="wuFrom" data-v="u${i}">＋ <span>${esc(w.t)}</span></button>`).join("")}${WU_SUGG.map(w => `<button class="ep2-chip" data-action="cnPl" data-op="wuFrom" data-v="${w.id}">＋ <span>${esc(w.t)}</span></button>`).join("")}</div>
    ${P_.wu.s.length ? `<ol class="wu-steps">${P_.wu.s.map((x, i) => `<li><span class="row" style="gap:6px;align-items:center"><b style="flex:1">${esc(x[0])}</b><label class="row" style="gap:4px">Durée<input type="number" min="15" step="15" data-cn="pl|wu|s|${i}|2" value="${+x[2] || 60}" style="width:84px" aria-label="Durée de ${esc(x[0])}, en secondes"> s</label><button class="btn small ghost" data-action="cnPl" data-op="wuUp" data-i="${i}" aria-label="Monter" ${i ? "" : "disabled"}>↑</button><button class="btn small ghost danger" data-action="cnPl" data-op="wuDel" data-i="${i}" aria-label="Retirer ${esc(x[0])}">✕</button></span>${x[1] ? `<small class="hint">${esc(x[1])}</small>` : ""}</li>`).join("")}</ol>` : `<p class="empty">Aucun exercice pour l'instant.</p>`}
    <label class="row" style="gap:6px">＋ Ajouter un exercice<select data-cnpl="wuAdd"><option value="">— choisir —</option>${PEX.map(x => `<option value="${x.id}">${esc(x.t)}</option>`).join("")}</select></label>
    <p><span class="chip">Durée totale : ${mmss(tot)}</span></p></section>`;
}
function plSerCalc(c, q, vma) {
    const pct = parseNum(q.pct), sp = vma && pct ? vma * pct / 100 : null, pd = +S.settings.plotDist || 0;
    if (!sp)
        return { txt: vma ? "Rentre un % de VMA." : "Rentre ta VMA en haut du carnet.", sp: null };
    if (c.ty === "dist") {
        const d = parseNum(q.dist), t = d ? d / (sp / 3.6) : null;
        return { sp, txt: `${fmt(sp, 1)} km/h${t ? ` · ${mmss(t)}` : ""}${pd ? ` · un plot toutes les ${fmt(pd / (sp / 3.6), 0)} s` : ""}`, t };
    }
    const sec = parseTime(q.dur), d = sec ? sp / 3.6 * sec : null;
    return { sp, txt: `${fmt(sp, 1)} km/h${d ? ` · ${fmt(Math.round(d), 0)} m${pd ? ` · ${fmt(roundPl(d / pd), 1)} plots` : ""}` : ""}`, d };
}
function plCrsHtml(s_, D) {
    const P_ = plOf(D), vma = plVma(s_, D);
    const one = (c, ci) => {
        const dist = c.ty === "dist", p = c.p || [];
        const row = (q, si) => {
            const k = `pl|c|${ci}|p|${si}|`, R = plSerCalc(c, q, vma);
            let re = "";
            if (vma) {
                if (dist) {
                    const t = parseTime(q.re), d = parseNum(q.dist);
                    re = t && d ? `${Math.round(d / t * 3.6 / vma * 100)} % VMA` : "";
                }
                else {
                    const m = parseNum(q.re), sec = parseTime(q.dur);
                    re = m && sec ? `${Math.round(m / sec * 3.6 / vma * 100)} % VMA` : "";
                }
            }
            return `<tr><td><b>${si + 1}</b></td>
        <td>${dist ? `<input type="number" inputmode="numeric" data-cn="${k}dist" value="${esc(q.dist != null ? q.dist : "")}" placeholder="ex. 500" style="width:90px" aria-label="Série ${si + 1} : distance en mètres">` : `<input type="text" data-cn="${k}dur" value="${esc(q.dur || "")}" placeholder="ex. 3:00" style="width:90px" aria-label="Série ${si + 1} : durée en minutes et secondes">`}</td>
        <td><input type="number" inputmode="numeric" min="30" max="140" data-cn="${k}pct" value="${esc(q.pct != null ? q.pct : "")}" placeholder="ex. 85" style="width:76px" aria-label="Série ${si + 1} : % de VMA"></td>
        <td><input type="text" data-cn="${k}rest" value="${esc(q.rest || "")}" placeholder="ex. 1:00" style="width:80px" aria-label="Série ${si + 1} : récupération"><label class="ck sm"><input type="checkbox" data-cnplck="${ci}|${si}" ${q.rr ? "checked" : ""}> en trottinant</label></td>
        <td class="pl-calc">${esc(R.txt)}</td>
        <td>${dist ? `<input type="text" data-cn="${k}re" value="${esc(q.re || "")}" placeholder="temps" style="width:80px" aria-label="Série ${si + 1} : mon temps">` : `<input type="number" inputmode="numeric" data-cn="${k}re" value="${esc(q.re != null ? q.re : "")}" placeholder="mètres" style="width:84px" aria-label="Série ${si + 1} : ma distance en mètres">`}${re ? `<small class="hint" style="display:block">${re}</small>` : ""}</td>
        <td class="nowrap"><button class="btn small ghost" data-action="cnPl" data-op="sDup" data-ci="${ci}" data-i="${si}" aria-label="Copier la série ${si + 1}">⧉</button><button class="btn small ghost danger" data-action="cnPl" data-op="sDel" data-ci="${ci}" data-i="${si}" aria-label="Retirer la série ${si + 1}">✕</button></td></tr>`;
        };
        return `<div class="pl-c"><div class="row between"><input class="wu-name" data-cn="pl|c|${ci}|n" value="${esc(c.n || "")}" placeholder="Ma course ${ci + 1}" aria-label="Nom de ma course ${ci + 1}"><button class="btn small ghost danger" data-action="cnPl" data-op="cDel" data-ci="${ci}">✕ Retirer la course</button></div>
      <div class="seg" role="group" aria-label="Type de course"><button data-action="cnPl" data-op="cTy" data-ci="${ci}" data-v="dur" aria-pressed="${!dist}">⏱ Durée fixe</button><button data-action="cnPl" data-op="cTy" data-ci="${ci}" data-v="dist" aria-pressed="${dist}">📏 Distance fixe</button></div>
      <div class="tablewrap"><table class="pl-t"><thead><tr><th>Série</th><th>${dist ? "Distance (m)" : "Durée (min:s)"}</th><th>% VMA</th><th>Récupération</th><th>Calculé pour moi</th><th>${dist ? "Mon temps" : "Ma distance"}</th><th></th></tr></thead><tbody>${p.map(row).join("")}</tbody></table></div>
      <div class="btn-row"><button class="btn small" data-action="cnPl" data-op="sAdd" data-ci="${ci}">＋ Ajouter une série</button></div></div>`;
    };
    return `<section class="panel cn-pl"><h2>🏃 Mes courses <small class="chip good">je les prépare</small></h2>
    <p class="hint">Pour chaque course : durée fixe (je cours un temps donné) ou distance fixe (je cours une distance donnée). Pour chaque série : durée ou distance, % de ma VMA, récupération. Le calcul donne ma vitesse et ${S.settings.plotDist ? `la distance, les plots (un tous les ${fmt(S.settings.plotDist)} m)` : "la distance"} ou le temps à viser. Après la course, je note ce que j'ai fait.</p>
    ${vma ? `<p><span class="chip">Ma VMA : ${fmt(vma)} km/h</span></p>` : `<p class="hint warn">Rentre ta VMA en haut du carnet pour obtenir les calculs.</p>`}
    ${P_.c.map(one).join("")}
    <div class="btn-row"><button class="btn primary" data-action="cnPl" data-op="cAdd">＋ Ajouter une course</button></div></section>`;
}
const PL_TESTS = ["cooper", "vameval", "gacon", "leger"], PL_JEUX = ["frac", "loups", "kart", "aventuriers"];
function plTestHtml(D) {
    const P_ = plOf(D), id = P_.t.id, F = id ? SHEETS[id] : null, r = parseNum(P_.t.res);
    const vma = id === "cooper" && r ? r / 100 : (id === "vameval" || id === "gacon") && r ? r : null;
    return `<section class="panel cn-pl"><h2>⚡ Mon test VMA <small class="chip good">je le choisis</small></h2>
    <div class="ep2-chips">${PL_TESTS.filter(k => SHEETS[k]).map(k => `<button class="ep2-chip" data-action="cnPl" data-op="tSel" data-v="${k}" aria-pressed="${id === k}">${esc(SHEETS[k].t)}</button>`).join("")}</div>
    ${F ? `<p>${esc(F.but)}</p><details class="cn-les-d"><summary>Comment se déroule le test ?</summary><ol>${(F.der || []).map(x => `<li>${esc(x)}</li>`).join("")}</ol>${(F.regles || []).length ? `<p class="hint">${F.regles.map(x => `<span>${esc(x)}</span>`).join(" ")}</p>` : ""}</details>
      <label class="f tb-f" style="max-width:300px">${id === "cooper" ? "Ma distance en 6 minutes (m)" : id === "leger" ? "Mon dernier palier entièrement couru" : "Vitesse de mon dernier palier réussi (km/h)"}<input type="number" inputmode="decimal" data-cn="pl|t|res" value="${esc(P_.t.res != null ? P_.t.res : "")}"></label>
      ${vma ? `<p><span class="chip good">Ma VMA : ${fmt(vma)} km/h</span> <button class="btn small" data-action="cnPl" data-op="tUse" data-v="${vma}">Utiliser comme ma VMA</button></p>` : ""}` : `<p class="hint">Choisis le test que tu vas faire.</p>`}</section>`;
}
function plJeuHtml(D) {
    const P_ = plOf(D), id = P_.j.id, F = id ? SHEETS[id] : null;
    return `<section class="panel cn-pl"><h2>🎲 Mon jeu <small class="chip good">je le choisis</small></h2>
    <div class="ep2-chips">${PL_JEUX.filter(k => SHEETS[k]).map(k => `<button class="ep2-chip" data-action="cnPl" data-op="jSel" data-v="${k}" aria-pressed="${id === k}">${esc(SHEETS[k].t)}</button>`).join("")}</div>
    ${F ? `<p>${esc(F.but)}</p>${plText("pl|j|obj", P_.j.obj, "🎯 Mon objectif pour ce jeu")}${plText("pl|j|ok", P_.j.ok, "✅ Ce que j'ai réussi")}` : `<p class="hint">Choisis le jeu que tu vas pratiquer.</p>`}</section>`;
}
const PL_BIL = [["ana", "🧠 J'analyse mes séries"], ["aime", "💬 Je dis si j'ai aimé"], ["appris", "📚 Ce que j'ai appris"]];
function plBilHtml(D) {
    const P_ = plOf(D), B = P_.b;
    return `<section class="panel cn-fin cn-pl"><h2>🏁 Mon bilan <small class="chip good">je le choisis</small></h2>
    <p class="hint">Choisis ce que tu veux mettre dans ton bilan.</p>
    <div class="ep2-chips">${PL_BIL.map(([k, l]) => `<button class="ep2-chip" data-action="cnPl" data-op="bTog" data-v="${k}" aria-pressed="${B.indexOf(k) >= 0}">${l}</button>`).join("")}</div>
    ${B.indexOf("ana") >= 0 ? cnText("ana", "f|an", D.f.an, "🧠 Bilan de mes séries : ai-je respecté mes objectifs ? Que je garde ou que je modifie, et pourquoi ?") : ""}
    ${B.indexOf("aime") >= 0 ? `<span class="opt-l">As-tu aimé ce thème d'entraînement ?</span><div class="seg wrap" role="group">${["J'ai beaucoup aimé", "J'ai aimé", "Moyennement", "Je n'ai pas aimé"].map((t, j) => `<button data-action="cnRess" data-path="f|aime" data-v="${j}" aria-pressed="${D.f.aime === j}">${t}</button>`).join("")}</div>${cnText("aime", "f|aimeW", D.f.aimeW, "Pourquoi ?")}` : ""}
    ${B.indexOf("appris") >= 0 ? cnText("appris", "f|appris", D.f.appris, "📚 Ce que j'ai appris et ce que je souhaite améliorer (appuie-toi sur tes résultats)") : ""}
    ${plText("f|libre", D.f.libre, "📝 Mon bilan, en quelques mots")}</section>`;
}
/* Résumé de l'entraînement préparé par l'élève (enseignant) */
function plSummary(D) {
    const P_ = D && D.pl;
    if (!P_)
        return null;
    const out = [];
    if (P_.wu && P_.wu.s && P_.wu.s.length)
        out.push(`🔥 ${P_.wu.s.length} exercice(s), ${mmss(P_.wu.s.reduce((a, x) => a + (+x[2] || 0), 0))}`);
    (P_.c || []).forEach((c, i) => { const p = c.p || []; if (p.length)
        out.push(`🏃 ${esc(c.n || "Course " + (i + 1))} : ${p.map(q => (c.ty === "dist" ? (q.dist || "?") + " m" : (q.dur || "?")) + (q.pct ? " à " + q.pct + " %" : "") + (q.re ? " → " + q.re + (c.ty === "dist" ? "" : " m") : "")).join(" · ")}`); });
    if (P_.t && P_.t.id)
        out.push(`⚡ ${esc((SHEETS[P_.t.id] || {}).t || P_.t.id)}${P_.t.res ? " : " + esc(P_.t.res) : ""}`);
    if (P_.j && P_.j.id)
        out.push(`🎲 ${esc((SHEETS[P_.j.id] || {}).t || P_.j.id)}`);
    if (P_.b && P_.b.length)
        out.push(`🏁 bilan : ${P_.b.map(k => (PL_BIL.find(x => x[0] === k) || ["", k])[1]).join(", ")}`);
    return out.length ? out : null;
}
function cnPlansHtml() {
    const D = cnData(), R = sortStudents(cls().students, "nom"), rows = R.map(s_ => { const L = plSummary(D[s_.id]); return L ? `<tr><td><b>${esc(s_.prenom)}</b> ${esc(s_.nom)}</td><td>${L.join("<br>")}</td></tr>` : ""; }).join("");
    if (cnImpMode() === "all" && !rows)
        return "";
    return `<section class="panel"><h2>📥 Entraînements préparés par les élèves · ${dateFr(dayKey())}</h2>
    <p class="hint">Ce que chaque élève a prévu et noté dans son carnet. Les carnets arrivent avec 📥 Récupérer les saisies.</p>
    ${rows ? `<div class="tablewrap"><table><thead><tr><th>Élève</th><th>Entraînement préparé et réalisé</th></tr></thead><tbody>${rows}</tbody></table></div>` : `<p class="empty">Aucun entraînement reçu pour l'instant.</p>`}</section>`;
}
/* 8.8.3 · Leçon du jour dans le carnet : programme, séries et attendu de chaque course, échauffement, tests VMA */''')

# leçon du jour : les parties préparées par l'élève renvoient à son constructeur
sub('''        if (k[0] === "course") {
            const c = C.find(x => x.id === k[1]);
            if (!c || !o.lesC)''','''        if (k[0] === "course" && !cnImp("crs"))
            return `<li>${head} <span class="hint">· tu prépares tes propres courses plus bas</span></li>`;
        if (k[0] === "test" && !cnImp("test"))
            return `<li>${head} <span class="hint">· tu choisis ton test plus bas</span></li>`;
        if (k[0] === "warm" && !cnImp("wu"))
            return `<li>${head} <span class="hint">· tu prépares ton échauffement plus bas</span></li>`;
        if (k[0] === "course") {
            const c = C.find(x => x.id === k[1]);
            if (!c || !o.lesC)''')
sub('''  ${cnLessonHtml(s_)}
  ${cnWarmHtml(D, U)}
  ${ser || `<p class="hint">Aucune course reçue pour cette séance.</p>`}
  ${(o.ana && o.when === "fin") || o.aime || o.appris ? `''','''  ${cnLessonHtml(s_)}
  ${cnImp("wu") ? cnWarmHtml(D, U) : plWuHtml(D, U || S.settings.wuEl)}
  ${cnImp("crs") ? ser || `<p class="hint">Aucune course reçue pour cette séance.</p>` : plCrsHtml(s_, D)}
  ${cnImp("test") ? "" : plTestHtml(D)}${cnImp("jeu") ? "" : plJeuHtml(D)}
  ${!cnImp("bil") ? plBilHtml(D) : (o.ana && o.when === "fin") || o.aime || o.appris ? `''')

# enseignant : cases en tête de la page Carnet, entraînements reçus avant l'aperçu
sub('''    const D = cnData(), R = runners().concat(cls().students.filter(isInap));
    $("#main").innerHTML = sectHeader() + `<p class="ck-sub">Deux documents demandés''','''    const D = cnData(), R = runners().concat(cls().students.filter(isInap));
    $("#main").innerHTML = sectHeader() + cnImpHtml() + `<p class="ck-sub">Deux documents demandés''')
a=s.index('function renderCarnetCfg() {'); b=s.index('\n}\n',a)
body=s[a:b]
assert body.count("  </section>` + cnPreviewHtml();")==1
body=body.replace("  </section>` + cnPreviewHtml();","  </section>` + cnPlansHtml() + cnPreviewHtml();")
s=s[:a]+body+s[b:]
sub('''    <div class="sto-grid full">${CNO.map(tile).join("")}</div>''','''    <p><span class="chip">${esc(cnImpLabel())}</span> <button class="btn small ghost" data-action="go" data-view="carnetcfg" data-sub="carnet">🧭 Qui prépare l'entraînement ?</button></p>
    <div class="sto-grid full">${CNO.map(tile).join("")}</div>''')

# champs et actions
sub('''        cnSet(D, d.cn, isNum ? (t.value === "" ? null : parseNum(t.value)) : t.value);
        D.ts = Date.now();
        persist();
        if (isNum)
            setTimeout(renderCarnet, 0);
        return;''','''        cnSet(D, d.cn, isNum ? (t.value === "" ? null : parseNum(t.value)) : t.value);
        D.ts = Date.now();
        persist();
        if (isNum || /^pl\\|/.test(d.cn)) {
            const sy = scrollY;
            setTimeout(() => { renderCarnet(); scrollTo(0, sy); }, 0);
        }
        return;''')
sub('''    if (d.sp) {''','''    if (d.cnimp) {
        const o = CN();
        o.imp = Object.assign({ wu: true, crs: true, test: true, jeu: true, bil: true }, o.imp || {});
        o.imp[d.cnimp] = !!t.checked;
        persist();
        const sy = scrollY;
        setTimeout(() => { render(); scrollTo(0, sy); }, 0);
        return;
    }
    if ((d.cnpl === "wuAdd" || d.cnplck) && S.cnSid && ui.view === "carnet") {
        const D = cnStu(S.cnSid), P_ = plOf(D), sy = scrollY;
        if (d.cnpl === "wuAdd") {
            const x = PEX.find(e => e.id === t.value);
            if (x)
                P_.wu.s.push([x.t, x.cue || "", x.d || 60]);
        }
        else {
            const q = d.cnplck.split("|"), c = P_.c[+q[0]], r = c && c.p ? c.p[+q[1]] : null;
            if (r)
                r.rr = !!t.checked;
        }
        D.ts = Date.now();
        persist();
        setTimeout(() => { renderCarnet(); scrollTo(0, sy); }, 0);
        return;
    }
    if (d.sp) {''')
sub('''        case "spD":''','''        case "cnImpAll": {
            const v = el.dataset.v === "1", o = CN(), sy = scrollY;
            o.imp = { wu: v, crs: v, test: v, jeu: v, bil: v };
            persist();
            render();
            scrollTo(0, sy);
            break;
        }
        case "cnPl": {
            if (!S.cnSid || ui.view !== "carnet")
                break;
            const D = cnStu(S.cnSid), P_ = plOf(D), op = el.dataset.op, i = +el.dataset.i, ci = +el.dataset.ci, c = P_.c[ci], v = el.dataset.v, sy = scrollY;
            if (op === "wuDel")
                P_.wu.s.splice(i, 1);
            else if (op === "wuUp" && i > 0) {
                const x = P_.wu.s.splice(i, 1)[0];
                P_.wu.s.splice(i - 1, 0, x);
            }
            else if (op === "wuFrom") {
                const U = S.settings.wuEl, Ls = (U && U.L) || [];
                if (v.charAt(0) === "u" && Ls[+v.slice(1)])
                    P_.wu.s = Ls[+v.slice(1)].s.map(x => [x[0], x[1] || "", +x[2] || 60]);
                else {
                    const w = WU_SUGG.find(x => x.id === v);
                    if (w)
                        P_.wu.s = w.it.map(([e, d]) => { const x = PEX.find(y => y.id === e) || { t: e, cue: "" }; return [x.t, x.cue || "", +d || 60]; });
                }
            }
            else if (op === "cAdd")
                P_.c.push({ n: "", ty: "dur", p: [{ dur: "3:00", pct: "", rest: "1:00", rr: false }] });
            else if (op === "cDel" && c)
                P_.c.splice(ci, 1);
            else if (op === "cTy" && c)
                c.ty = v === "dist" ? "dist" : "dur";
            else if (op === "sAdd" && c) {
                c.p = c.p || [];
                const last = c.p[c.p.length - 1];
                c.p.push(last ? Object.assign({}, last, { re: "" }) : { dur: "3:00", pct: "", rest: "1:00", rr: false });
            }
            else if (op === "sDup" && c && c.p[i])
                c.p.splice(i + 1, 0, Object.assign({}, c.p[i], { re: "" }));
            else if (op === "sDel" && c)
                c.p.splice(i, 1);
            else if (op === "tSel")
                P_.t = { id: v, res: P_.t.id === v ? P_.t.res : "" };
            else if (op === "tUse") {
                D.vma = +v;
                toast("✓ Ta VMA : " + fmt(+v) + " km/h");
            }
            else if (op === "jSel")
                P_.j = Object.assign({}, P_.j, { id: v });
            else if (op === "bTog") {
                const k = P_.b.indexOf(v);
                if (k >= 0)
                    P_.b.splice(k, 1);
                else
                    P_.b.push(v);
            }
            D.ts = Date.now();
            persist();
            renderCarnet();
            scrollTo(0, sy);
            break;
        }
        case "spD":''')
# Bilans : programme préparé visible dans la colonne carnet
sub('''${(D.f || {}).appris || (D.f || {}).an ? " · bilan ✓" : ""}''','''${(D.f || {}).appris || (D.f || {}).an || (D.f || {}).libre ? " · bilan ✓" : ""}${plSummary(D) ? " · entraînement préparé ✓" : ""}''')
# CSS
sub('''\n.sp-time{''','''\n.cn-imp .ck-list label{font-size:16px}.pl-c{border:1px solid #D4E3F5;border-radius:12px;padding:10px;margin:8px 0;background:#FAFCFF}.pl-t td{vertical-align:top}.pl-calc{font-weight:700;color:#0062C4;min-width:150px}.ck.sm{font-size:13px;display:flex;gap:4px;align-items:center;margin-top:2px}.nowrap{white-space:nowrap}
body.hc .pl-c{background:#000;border-color:#fff}body.hc .pl-calc{color:#fff}
.sp-time{''')
open(p,'w',encoding='utf-8').write(s); print('ok')
