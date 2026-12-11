# 8.8.3 · Carnet de l'élève : contenu complet de la leçon (programme, courses et attendu, échauffement, tests VMA),
# réglages regroupés dans Mes élèves › Carnet de l'élève, aperçu de la tablette élève en bas de page
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)

# nouveaux réglages du carnet (valeurs par défaut : tout est proposé)
sub('''const CN_DEF = { inap: ["role", "grp", "obs", "appris"], on: true,''','''const CN_DEF = { inap: ["role", "grp", "obs", "appris"], on: true, les: true, lesC: true, lesT: true, wu: true,''')

# le paquet de séance transmet aussi les identifiants des éléments de la leçon (ignorés par les anciennes tablettes)
sub('''sd: (() => { const q = qrLesson(); return q ? { t: q.title || "", it: q.items.map(id => noEmo(progLabel(id))) } : null; })()''','''sd: (() => { const q = qrLesson(); return q ? { t: q.title || "", it: q.items.map(id => noEmo(progLabel(id))), ids: q.items.slice(0, 40) } : null; })()''')

# résumé du carnet calculé sur des données fournies (aperçu sans rien enregistrer)
sub('''function cnSummary(sid) {
    const D = cnStu(sid), o = CN(), out = { bal: [0, 0], fce: [0, 0] };''','''function cnSummary(sid, D0) {
    const D = D0 || cnStu(sid), o = CN(), out = { bal: [0, 0], fce: [0, 0] };''')

# échauffement : réglable depuis le carnet ; paquet de l'enseignant pour l'aperçu
sub('''function cnWarmHtml(D) {
    const U = S.settings.wuEl;''','''function cnWarmHtml(D, U0) {
    if (!CN().wu)
        return "";
    const U = U0 || S.settings.wuEl;''')

# carnet : corps commun à la tablette et à l'aperçu de l'enseignant
a=s.index('function renderCarnet() {'); b=s.index('\n}\n',a)+3
old=s[a:b]
new='''/* 8.8.3 · Leçon du jour dans le carnet : programme, séries et attendu de chaque course, échauffement, tests VMA */
function cnSerTxt(c, q) {
    const r = q.restRun ? "récupération en trottinant" : q.rest != null && q.rest !== "" && +q.rest > 0 ? "récupération " + durLabel(+q.rest) : "";
    return [(c.type === "dist" ? fmt(+q.dist || 0, 0) + " m" : durLabel(+q.dur || 0)), q.pct != null && q.pct !== "" ? "à " + fmt(+q.pct, 0) + " % de VMA" : "", r].filter(Boolean).join(" · ");
}
function cnLessonHtml(s_) {
    const o = CN();
    if (!o.les)
        return "";
    let t = "", ids = null, labs = null;
    if (isEleve()) {
        const pl = S.seance && S.seance.plan;
        t = pl && pl.t || "";
        ids = pl && Array.isArray(pl.ids) ? pl.ids : null;
        labs = pl && Array.isArray(pl.it) ? pl.it : null;
    }
    else {
        const q = qrLesson();
        t = q ? q.title || "" : "";
        ids = q ? q.items.slice() : null;
    }
    const C = S.settings.courses;
    if (!ids && !labs)
        ids = C.map(c => "course:" + c.id);
    const lab = (id, i) => labs && labs[i] ? labs[i] : noEmo(progLabel(id));
    const one = (id, i) => {
        const k = id.split(":"), head = `<b>${esc(lab(id, i))}</b>`;
        if (k[0] === "course") {
            const c = C.find(x => x.id === k[1]);
            if (!c || !o.lesC)
                return `<li>${head}</li>`;
            const det = withCourse(c.id, () => P().map((q, j) => { const at = s_ && !c.game ? attTileTxt(s_, j) : ""; return `<li>Série ${j + 1} : ${esc(cnSerTxt(c, q))}${at ? " " + at.replace('class="st-att"', 'class="st-att cn-att"') : ""}</li>`; }).join(""));
            return `<li>${head}${c.balT ? ` <span class="hint">signal toutes les ${c.balT} s</span>` : ""}<ul class="cn-les-s">${det}</ul></li>`;
        }
        if (k[0] === "test") {
            const F = SHEETS[k[1]];
            return `<li>${head}${o.lesT && F ? `<p class="ck-sub">${esc(F.but)}</p><details class="cn-les-d"><summary>Comment se déroule le test ?</summary><ol>${(F.der || []).map(x => `<li>${esc(x)}</li>`).join("")}</ol>${(F.regles || []).length ? `<p class="hint">${F.regles.map(esc).join(" ")}</p>` : ""}</details>` : ""}</li>`;
        }
        if (k[0] === "warm")
            return `<li>${head}${o.wu ? ` <span class="hint">· le détail est dans « 🔥 Mon échauffement »</span>` : ""}</li>`;
        const F = SHEETS[k[0] === "frac" ? "frac" : k[0]];
        return `<li>${head}${o.lesC && F && F.but ? `<p class="ck-sub">${esc(F.but)}</p>` : ""}</li>`;
    };
    const L = (ids || labs).map((id, i) => ids ? one(id, i) : `<li><b>${esc(id)}</b></li>`);
    return L.length ? `<section class="panel cn-les"><h2>📋 Ma leçon du jour${t ? " · " + esc(t) : ""}</h2><ol class="cn-les-l">${L.join("")}</ol></section>` : "";
}
function carnetBody(s_, D, pick, U) {
    const o = CN(), sid = s_.id, fcr = +D.fcr || +s_.fcr || null, fcm = cnFcMax(s_, D);
    const send = `<div class="btn-row"><button class="btn primary" data-action="go" data-view="send">📤 Envoyer mon carnet et mes saisies</button></div>`;
    if (isInap(s_))
        return `<section class="panel"><h2>📓 Mon carnet d'entraînement</h2>${pick}</section>${cnLessonHtml(s_)}${cnInapHtml(s_, D)}
  ${send}`;
    const pw = fcePct(fcr, fcm, +D.fcw), sm = cnSummary(sid, D), cs = cnCourses();
    const ser = cs.map(c => c.periods.map((_, i) => cnSerieHtml(s_, D, c, i, fcr, fcm)).join("") + (o.ana && o.when === "course" ? `<section class="cn-ser">${cnText("ana", `c|${c.id}|an`, (D.c[c.id] || {}).an, `🧠 J'analyse ma course « ${esc(c.name)} » : objectifs respectés ? Que je garde ou que je modifie, et pourquoi ?`)}</section>` : "")).join("");
    return `<section class="panel"><h2>📓 Mon carnet d'entraînement</h2>${pick}
    ${o.fc ? `<div class="cn-row"><b>❤️ Mes fréquences cardiaques</b>
      <label class="cn-n">Ma VMA (km/h)<input type="number" inputmode="decimal" step="0.5" data-cn="vma" value="${D.vma != null ? esc(D.vma) : (s_.vma || "")}"></label>
      <label class="cn-n">Date de naissance<input type="date" data-cn="naiss" value="${D.naiss != null ? esc(D.naiss) : (s_.naiss || "")}" style="width:170px;font-size:17px"></label>
      <label class="cn-n">FC de repos<input type="number" inputmode="numeric" data-cn="fcr" value="${D.fcr != null ? esc(D.fcr) : (s_.fcr || "")}" placeholder="ex. 65"></label>
      <label class="cn-n">FC après l'échauffement<input type="number" inputmode="numeric" data-cn="fcw" value="${D.fcw != null ? esc(D.fcw) : ""}"></label>
      <label class="cn-n">FC max${fcMaxOf(s_) ? ` <small>(calculée : ${fcMaxOf(s_)})</small>` : ""}<input type="number" inputmode="numeric" data-cn="fcm" value="${D.fcm != null ? esc(D.fcm) : (s_.fcm || fcMaxOf(s_) || "")}" placeholder="208 − 0,7 × âge"></label>
      ${pw != null ? `<span class="cn-ok">Échauffement : FCE <b>${pw} %</b></span>` : ""}</div>
      <p class="hint">FCE = (FC − FC de repos) ÷ (FC max − FC de repos) × 100.</p>` : ""}
    <div class="row">${o.bal ? `<span class="chip">Balise réussie : ${sm.bal[0]} / ${sm.bal[1]} série(s)</span>` : ""}${o.fc ? `<span class="chip">FCE dans la cible : ${sm.fce[0]} / ${sm.fce[1]} série(s)</span>` : ""}</div>
  </section>
  ${cnLessonHtml(s_)}
  ${cnWarmHtml(D, U)}
  ${ser || `<p class="hint">Aucune course reçue pour cette séance.</p>`}
  ${(o.ana && o.when === "fin") || o.aime || o.appris ? `<section class="panel cn-fin"><h2>🏁 Fin de la leçon</h2>
    ${o.ana && o.when === "fin" ? cnText("ana", "f|an", D.f.an, "🧠 Bilan de mes séries : ai-je respecté mes objectifs ? Que je garde ou que je modifie, et pourquoi ?") : ""}
    ${o.aime ? `<span class="opt-l">As-tu aimé ce thème d'entraînement ?</span><div class="seg wrap" role="group">${["J'ai beaucoup aimé", "J'ai aimé", "Moyennement", "Je n'ai pas aimé"].map((t, j) => `<button data-action="cnRess" data-path="f|aime" data-v="${j}" aria-pressed="${D.f.aime === j}">${t}</button>`).join("")}</div>
      ${cnText("aime", "f|aimeW", D.f.aimeW, "Pourquoi ?")}` : ""}
    ${o.appris ? `${cnText("appris", "f|appris", D.f.appris, "📚 Ce que j'ai appris et ce que je souhaite améliorer (appuie-toi sur tes résultats)")}` : ""}
  </section>` : ""}
  ${send}`;
}
function renderCarnet() {
    const R = runners().concat(sortStudents(cls().students.filter(isInap), "nom")), sid = S.cnSid && R.some(x => x.id === S.cnSid) ? S.cnSid : null;
    const pick = `<div class="row"><label class="f" style="max-width:320px">C'est le carnet de<select data-action-change="cnPick" id="cnPick"><option value="">— choisis ton nom —</option>${R.map(s_ => `<option value="${s_.id}" ${s_.id === sid ? "selected" : ""}>${esc(s_.prenom)} ${esc(s_.nom)}${isInap(s_) ? " (inapte)" : ""}</option>`).join("")}</select></label></div>`;
    if (!sid)
        $("#main").innerHTML = `<div class="btn-row">${backBtn()}</div><section class="panel"><h2>📓 Mon carnet d'entraînement</h2>${pick}</section>`;
    else
        $("#main").innerHTML = `<div class="btn-row">${backBtn()}</div>` + carnetBody(R.find(x => x.id === sid), cnStu(sid), pick);
    const pk = $("#cnPick");
    if (pk)
        pk.onchange = () => { S.cnSid = pk.value || null; persist(); renderCarnet(); };
}
/* Aperçu de la tablette élève (mode enseignant) : rendu du carnet sur une copie des données, sans saisie possible */
function cnPreviewHtml() {
    const o = CN(), R = runners().concat(sortStudents(cls().students.filter(isInap), "nom"));
    const head = `<h2>👁 Aperçu de la tablette élève</h2><p class="hint">Ce que voit l'élève dans « 📓 Mon carnet d'entraînement », avec les réglages ci-dessus. Rien n'est enregistré ici. Les données (classe, leçon du jour, échauffement, attendus) partent avec le QR de la séance.</p>`;
    if (!o.on)
        return `<section class="panel cn-pv-p">${head}<p class="empty">Le carnet n'est pas proposé sur les tablettes élèves (case « Proposer le carnet » décochée).</p></section>`;
    if (!R.length)
        return `<section class="panel cn-pv-p">${head}<p class="empty">Aucun élève dans la classe.</p></section>`;
    const s_ = R.find(x => x.id === ui.cnPv) || R[0], D0 = (cnData())[s_.id];
    const D = D0 ? JSON.parse(JSON.stringify(D0)) : { s: {}, c: {}, f: {} };
    D.s = D.s || {};
    D.c = D.c || {};
    D.f = D.f || {};
    const pick = `<div class="row"><label class="f" style="max-width:320px">C'est le carnet de<select disabled><option>${esc(s_.prenom)} ${esc(s_.nom)}${isInap(s_) ? " (inapte)" : ""}</option></select></label></div>`;
    let h = carnetBody(s_, D, pick, wuPacket());
    h = h.replace(/\\sid="[^"]*"/g, "").replace(/\\sdata-(cn|action|path|v)=/g, " data-pv-$1=").replace(/<(input|textarea|select|button)\\b/g, '<$1 disabled tabindex="-1"');
    return `<section class="panel cn-pv-p">${head}
    <label class="f" style="max-width:340px">Voir le carnet de<select id="cnPvPick">${R.map(x => `<option value="${x.id}" ${x.id === s_.id ? "selected" : ""}>${esc(x.prenom)} ${esc(x.nom)}${isInap(x) ? " (inapte)" : ""}</option>`).join("")}</select></label>
    <div class="cn-pv" aria-label="Aperçu de la tablette élève"><div class="cn-pv-bar">📱 Tablette élève · aperçu</div><div class="cn-pv-in">${h}</div></div></section>`;
}
'''
s=s[:a]+new+s[b:]

# réglages du carnet de l'enseignant : leçon du jour et échauffement, puis aperçu en bas de page
sub('''    <div class="ck-list">${ck("on", "Proposer le carnet sur les tablettes élèves")}''','''    <h3>📋 Leçon du jour dans le carnet</h3>
    <div class="ck-list">${ck("les", "📋 Montrer le contenu complet de la leçon du jour (programme de la Séquence)")}${o.les ? ck("lesC", "🏃 Détail des courses et des jeux : séries, % de VMA, récupération et attendu de l'élève") + ck("lesT", "⚡ Tests VMA : but et déroulement du test, s'il est au programme") : ""}${ck("wu", "🔥 Échauffement de la leçon, détaillé exercice par exercice")}</div>
    ${o.wu ? `<div class="row" style="gap:8px;align-items:center;margin:4px 0 8px"><span class="hint">Échauffement</span><div class="seg" role="group"><button data-action="cnWMode" data-v="impose" aria-pressed="${W_().mode === "impose"}">Imposé à tous</button><button data-action="cnWMode" data-v="choix" aria-pressed="${W_().mode === "choix"}">Au choix de l'élève</button></div><button class="btn small ghost" data-action="go" data-view="prep" data-sub="warm">⚙ Préparer les échauffements</button>${W_().list.length ? "" : `<span class="hint">Aucun échauffement préparé pour l'instant.</span>`}</div>` : ""}
    <h3>Cases du carnet</h3>
    <div class="ck-list">${ck("on", "Proposer le carnet sur les tablettes élèves")}''')

a=s.index('function renderCarnetCfg() {'); b=s.index('\n}\n',a)
body=s[a:b]
tail='''  </section>`;'''
assert body.endswith(tail), body[-80:]
body=body[:-len(tail)]+'''  </section>` + cnPreviewHtml();
    const pv = $("#cnPvPick");
    if (pv)
        pv.onchange = () => { ui.cnPv = pv.value; const sy = scrollY; renderCarnetCfg(); scrollTo(0, sy); };'''
s=s[:a]+body+s[b:]

sub('''        case "wMode":
            W_().mode = el.dataset.v === "choix" ? "choix" : "impose";''','''        case "cnWMode":
            W_().mode = el.dataset.v === "choix" ? "choix" : "impose";
            persist();
            render();
            break;
        case "wMode":
            W_().mode = el.dataset.v === "choix" ? "choix" : "impose";''')

sub('''.att-h{display:flex;''','''.cn-les-l{margin:0;padding-left:22px}.cn-les-l>li{margin:6px 0}.cn-les-s{margin:4px 0;padding-left:18px}.cn-les-s li{margin:2px 0}.cn-att{display:inline;font-size:14px}.cn-les-d summary{cursor:pointer;font-weight:700;min-height:32px}
.cn-pv{border:3px solid #2b3445;border-radius:18px;overflow:hidden;max-width:820px;margin-top:8px;background:var(--bg,#f4f6fa)}.cn-pv-bar{background:#2b3445;color:#fff;font-weight:800;padding:6px 12px;font-size:13px}.cn-pv-in{padding:8px;max-height:720px;overflow:auto;-webkit-overflow-scrolling:touch}.cn-pv-in button,.cn-pv-in input,.cn-pv-in textarea,.cn-pv-in select{pointer-events:none}.cn-pv-in details summary{pointer-events:auto}
.att-h{display:flex;''')
open(p,'w',encoding='utf-8').write(s); print('ok')
