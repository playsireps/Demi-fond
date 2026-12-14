# 8.13.0 · mode élève : plus de « Mon carnet » ni « Ma tablette » ; carnet dans « Je me prépare » (validation, relecture, envoi) ;
# « Ce que j'apprends » seulement si l'enseignant a choisi les piliers ; carnet utilisable dans les chapitres
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
# --- en-tête et réglages élève
sub(''' + (CN().on && ui.view !== "carnet" ? `<button class="btn small" data-action="go" data-view="carnet">📓 Mon carnet</button>` : "") + listenBtnHtml()''',''' + listenBtnHtml()''')
a=s.index('  <section class="panel"><h2>🏃 Ma tablette</h2>'); b=s.index('  <section class="panel"><h2>👩‍🏫 Mode enseignant</h2>',a)
s=s[:a]+s[b:]
sub('''    const rp = $("#rgCnPick");
    if (rp)
        rp.onchange = () => { S.cnSid = rp.value || null; persist(); toast(rp.value ? "✓ Carnet choisi" : "Carnet : aucun nom"); };
''','')
# --- carnet utilisable hors de la page « carnet »
sub('''function cnCourses() {''','''function cnView() { return ["carnet", "epsAvant", "epsCoureur", "epsApres", "epsSolo"].indexOf(ui.view) >= 0; }
function cnRe() { const sy = scrollY; render(); scrollTo(0, sy); }
function cnCourses() {''')
sub('''            if (!S.cnSid || ui.view !== "carnet")
                break;''','''            if (!S.cnSid || !cnView())
                break;''')
sub('''    if ((d.cnpl === "wuAdd" || d.cnplck) && S.cnSid && ui.view === "carnet") {''','''    if ((d.cnpl === "wuAdd" || d.cnplck) && S.cnSid && cnView()) {''')
sub('''    if (d.cn && S.cnSid && ui.view === "carnet") {''','''    if (d.cn && S.cnSid && cnView()) {''')
sub('''            D.w = D.w === el.dataset.v ? null : el.dataset.v;
            D.ts = Date.now();
            persist();
            renderCarnet();''','''            D.w = D.w === el.dataset.v ? null : el.dataset.v;
            D.ts = Date.now();
            persist();
            cnRe();''')
sub('''            cnSet(D, el.dataset.path, cnGet(D, el.dataset.path) === v ? null : v);
            D.ts = Date.now();
            persist();
            renderCarnet();''','''            cnSet(D, el.dataset.path, cnGet(D, el.dataset.path) === v ? null : v);
            D.ts = Date.now();
            persist();
            cnRe();''')
n=s.count('renderCarnet();\n'); 
i0=s.index('        case "cnPl": {'); i1=s.index('        case ',i0+20)
seg=s[i0:i1]; assert seg.count('renderCarnet();')==1; s=s[:i0]+seg.replace('renderCarnet();','cnRe();')+s[i1:]
sub('''        setTimeout(() => { renderCarnet(); scrollTo(0, sy); }, 0);''','''        setTimeout(() => { render(); scrollTo(0, sy); }, 0);''',2)
sub('''            setTimeout(renderCarnet, 0);
            return;''','''            setTimeout(cnRe, 0);
            return;''')
# --- fréquences cardiaques réutilisables
a=s.index('    ${o.fc ? `<div class="cn-row"><b>❤️ Mes fréquences cardiaques</b>')
e='<p class="hint">FCE = (FC − FC de repos) ÷ (FC max − FC de repos) × 100.</p>` : ""}'
b=s.index(e,a)+len(e)
fcblk=s[a:b]
s=s[:a]+'    ${cnFcHtml(s_, D)}'+s[b:]
sub('''function carnetBody(s_, D, pick, U) {''','''function cnFcHtml(s_, D) {
    const o = CN(), fcr = +D.fcr || +s_.fcr || null, fcm = cnFcMax(s_, D), pw = fcePct(fcr, fcm, +D.fcw);
    return '''+fcblk.strip()[2:-1]+''';
}
function carnetBody(s_, D, pick, U) {''')
# --- Ce que j'apprends : seulement si l'enseignant a choisi les piliers de la leçon
sub('''function epsPil() {''','''function epsLearn() { return S.seance && S.seance.pil && S.seance.pil.length ? elevePiliers().filter(q => q.cont && q.cont.length) : []; }
function epsPil() {''')
sub('''    const P_ = epsPil(), C = elevePiliers();
    return ["Leçon du jour."''','''    const P_ = epsPil(), C = epsLearn();
    return ["Leçon du jour."''')
sub('''    const P_ = epsPil(), C = elevePiliers(), cons = epsConsignes();''','''    const P_ = epsPil(), C = epsLearn(), cons = epsConsignes();''')
sub('''        <div class="ep2-box ep2-cont"><h3>Ce que j'apprends</h3>${C.length ? C.map(q => `<div class="ep2-ci"><b>${esc(q.ico || "")} ${esc(q.name)}</b><ul>${q.cont.map(t => `<li>${esc(t)}</li>`).join("")}</ul></div>`).join("") : `<p class="hint">Écoute les consignes de ton enseignant.</p>`}</div>''','''        ${C.length ? `<div class="ep2-box ep2-cont"><h3>Ce que j'apprends</h3>${C.map(q => `<div class="ep2-ci"><b>${esc(q.ico || "")} ${esc(q.name)}</b><ul>${q.cont.map(t => `<li>${esc(t)}</li>`).join("")}</ul></div>`).join("")}</div>` : ""}''')
# --- Je me prépare
sub('''    const me = epsMe(), P_ = epsPil(), C = elevePiliers(), q = me ? epsQ(me.id) : null, today = seanceAvant();
    const card = (n, t, body, cl) => `<section class="ep2-card ${cl || ""}"><h3><span class="ep2-n">${n}</span>${t}</h3>${body}</section>`;''','''    const me = epsMe(), P_ = epsPil(), C = epsLearn(), q = me ? epsQ(me.id) : null, today = seanceAvant();
    if (me && S.cnSid !== me.id) {
        S.cnSid = me.id;
        persist();
    }
    let nC = 0;
    const card = (n, t, body, cl) => { nC++; return `<section class="ep2-card ${cl || ""}"><h3><span class="ep2-n">${nC}</span>${t}</h3>${body}</section>`; };
    const prep = me && CN().on ? prepCarnetHtml(me) : "", done = !prep || prepDone(me), D0 = me && CN().on ? cnStu(me.id) : null;
    const inap = CN().on && cls().students.some(isInap) ? `<div class="btn-row"><button class="btn small ghost" data-action="go" data-view="carnet">🩹 Je suis inapte aujourd'hui : mon carnet</button></div>` : "";
    const send = prep && done && cnImpMode() !== "all" ? `<section class="panel prep-send"><h2>📤 Envoyer ma préparation à mon enseignant</h2><p>Tu as préparé ta séance en avance ? Envoie-la à ton enseignant avant le cours : il la reçoit avec le QR code de tes saisies.</p><div class="btn-row"><button class="btn primary" data-action="go" data-view="send">📤 Envoyer ma préparation</button></div></section>` : "";''')
sub('''    ${epsWho("Je suis")}
    <div class="ep2-cards">
      ${card("1", "Mes objectifs"''','''    ${epsWho("Je suis")}${inap}
    ${prep}
    ${done ? send : `<p class="prep-wait">La présentation de la leçon s'affichera quand tu auras validé ta préparation.</p>`}
    ${done ? `<div class="ep2-cards">
      ${card("1", "Mes objectifs"''')
sub('''      ${card("2", "Ce que j'apprends", C.length ? `${C.map(x => `<div class="ep2-ci"><b>${esc(x.ico || "")} ${esc(x.name)}</b><ul>${x.cont.map(t => `<li>${esc(t)}</li>`).join("")}</ul></div>`).join("")}<button class="btn small" data-action="readLearn">🔊 Écouter</button>` : `<p class="hint">Les contenus seront donnés par ton enseignant.</p>`)}''','''      ${C.length ? card("2", "Ce que j'apprends", `${C.map(x => `<div class="ep2-ci"><b>${esc(x.ico || "")} ${esc(x.name)}</b><ul>${x.cont.map(t => `<li>${esc(t)}</li>`).join("")}</ul></div>`).join("")}<button class="btn small" data-action="readLearn">🔊 Écouter</button>`) : ""}''')
sub('''    <div class="ep2-next"><button class="btn primary big" data-action="go" data-view="epsPendant">Je suis prêt · Pendant ›</button></div>
  </div>`;
}''','''    <div class="ep2-next"><button class="btn primary big" data-action="go" data-view="epsPendant">Je suis prêt · Pendant ›</button></div>` : ""}
  </div>`;
    document.querySelectorAll(".prep-ro input, .prep-ro select, .prep-ro textarea, .prep-ro button").forEach(x => { x.disabled = true; });
}
/* Préparation du carnet dans « Je me prépare » */
function prepDone(me) { return !CN().on || !me || cnImpMode() === "all" || !!cnStu(me.id).okP; }
function prepCarnetHtml(me) {
    const D = cnStu(me.id), m = cnImpMode(), U = S.settings.wuEl, vma = plVma(me, D);
    if (m === "all")
        return `<section class="panel prep-c"><h2>📓 Mon entraînement du jour</h2><p class="prep-ok">✔ Ton enseignant a préparé tout ton entraînement : lis-le avant le cours.</p></section>${cnLessonHtml(me)}${cnWarmHtml(D, U)}`;
    const todo = CN_PARTS.filter(x => !cnImp(x[0])), ro = !!D.okP;
    const body = cnLessonHtml(me) + (cnImp("wu") ? cnWarmHtml(D, U) : plWuHtml(D, U)) + (cnImp("crs") ? "" : plCrsHtml(me, D)) + (cnImp("test") ? "" : plTestHtml(D)) + (cnImp("jeu") ? "" : plJeuHtml(D)) + (cnImp("bil") ? "" : plBilHtml(D));
    return `<section class="panel prep-c"><h2>📓 Je prépare mon entraînement</h2>
    ${ro ? `<p class="prep-ok"><span>✔ Préparation validée.</span>${D.okPt ? ` <span>${new Date(D.okPt).toLocaleDateString("fr-FR")}</span>` : ""} <span>Tu la relis ci-dessous ; touche « Modifier » pour la changer.</span></p>` : `<p><b>À remplir par toi :</b> ${todo.map(x => `<span class="chip">${x[1]} ${esc(x[3])}</span>`).join(" ")}</p><p class="hint">${m === "none" ? "Tu prépares tout ton entraînement." : "Le reste est préparé par ton enseignant."} Valide quand tu as fini : la présentation de la leçon s'affichera ensuite.</p>`}
    ${!cnImp("crs") && !ro ? `<label class="cn-n prep-vma">Ma VMA (km/h)<input type="number" inputmode="decimal" step="0.5" data-cn="vma" value="${vma || ""}"></label>` : ""}</section>
    <div class="prep-body${ro ? " prep-ro" : ""}">${body}</div>
    <div class="btn-row prep-act">${ro ? `<button class="btn" data-action="prepEdit">✏️ Modifier ma préparation</button>` : `<button class="btn primary big" data-action="prepOk">✔ Je valide ma préparation</button>`}</div>`;
}''')
sub('''        case "cnPl": {''','''        case "prepOk":
        case "prepEdit": {
            const me = epsMe();
            if (!me)
                break;
            const D = cnStu(me.id);
            D.okP = el.dataset.action === "prepOk";
            if (D.okP)
                D.okPt = Date.now();
            D.ts = Date.now();
            persist();
            render();
            if (D.okP) {
                const t = document.querySelector(".prep-c");
                if (t)
                    scrollTo(0, Math.max(0, t.getBoundingClientRect().top + (window.pageYOffset || 0) - 140));
                toast("✓ Préparation validée");
            }
            break;
        }
        case "cnPl": {''')
sub('''\n.sp-time{''','''\n.prep-ok{font-weight:800;color:#1b7a3a}.prep-wait{text-align:center;font-weight:700;background:#fff8ec;border:1px solid #f3c27a;border-radius:12px;padding:10px;margin:10px 0}
.prep-ro{opacity:.92}.prep-ro input,.prep-ro select,.prep-ro textarea{background:#f4f7fb}.prep-act{justify-content:center;margin:10px 0 16px}.prep-vma{max-width:220px}
.sp-time{''')
open(p,'w',encoding='utf-8').write(s); print('ok')
