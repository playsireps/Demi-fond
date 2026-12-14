# 8.13.0 · mode élève : carnet « pendant » (FC, ressentis par série) dans Je cours, bilan dans Après,
# « Je m'entraîne seul » : chronomètre qui suit le plan de l'élève et note ses temps (absent si l'enseignant impose les courses)
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
# séries et bilan réutilisables
sub('''    const ser = cs.map(c => c.periods.map((_, i) => cnSerieHtml(s_, D, c, i, fcr, fcm)).join("") + (o.ana && o.when === "course" ? `<section class="cn-ser">${cnText("ana", `c|${c.id}|an`, (D.c[c.id] || {}).an, `🧠 J'analyse ma course « ${esc(c.name)} » : objectifs respectés ? Que je garde ou que je modifie, et pourquoi ?`)}</section>` : "")).join("");''','''    const ser = cnSerAll(s_, D);''')
sub('''function carnetBody(s_, D, pick, U) {''','''function cnSerAll(s_, D) {
    const o = CN(), fcr = +D.fcr || +s_.fcr || null, fcm = cnFcMax(s_, D);
    return cnCourses().map(c => c.periods.map((_, i) => cnSerieHtml(s_, D, c, i, fcr, fcm)).join("") + (o.ana && o.when === "course" ? `<section class="cn-ser">${cnText("ana", `c|${c.id}|an`, (D.c[c.id] || {}).an, `🧠 J'analyse ma course « ${esc(c.name)} » : objectifs respectés ? Que je garde ou que je modifie, et pourquoi ?`)}</section>` : "")).join("");
}
function cnFinHtml(D) {
    const o = CN();
    if (!cnImp("bil"))
        return plBilHtml(D);
    return (o.ana && o.when === "fin") || o.aime || o.appris ? `<section class="panel cn-fin"><h2>🏁 Fin de la leçon</h2>
    ${o.ana && o.when === "fin" ? cnText("ana", "f|an", D.f.an, "🧠 Bilan de mes séries : ai-je respecté mes objectifs ? Que je garde ou que je modifie, et pourquoi ?") : ""}
    ${o.aime ? `<span class="opt-l">As-tu aimé ce thème d'entraînement ?</span><div class="seg wrap" role="group">${["J'ai beaucoup aimé", "J'ai aimé", "Moyennement", "Je n'ai pas aimé"].map((t, j) => `<button data-action="cnRess" data-path="f|aime" data-v="${j}" aria-pressed="${D.f.aime === j}">${t}</button>`).join("")}</div>
      ${cnText("aime", "f|aimeW", D.f.aimeW, "Pourquoi ?")}` : ""}
    ${o.appris ? `${cnText("appris", "f|appris", D.f.appris, "📚 Ce que j'ai appris et ce que je souhaite améliorer (appuie-toi sur tes résultats)")}` : ""}
  </section>` : "";
}
function carnetBody(s_, D, pick, U) {''')
# Je cours : carnet pendant la course
sub('''      <section class="ep2-rc"><h3>Mes critères de réussite</h3><ul class="ep2-rcrit">''','''      ${CN().on ? (() => { const D = cnStu(me.id), sa = cnImp("crs") ? cnSerAll(me, D) : ""; return `<section class="ep2-rc cn-during"><h3>📓 Mon carnet pendant la course</h3>${cnFcHtml(me, D)}${sa || (cnImp("crs") ? "" : `<p class="hint">Tu prépares tes propres courses : note tes temps ou tes distances avec « Je m'entraîne seul ».</p>`)}</section>`; })() : ""}
      <section class="ep2-rc"><h3>Mes critères de réussite</h3><ul class="ep2-rcrit">''')
sub('''    const me = epsMe(), P_ = epsPil(), q = me ? epsQ(me.id) : {};
    const intent = me ?''','''    const me = epsMe(), P_ = epsPil(), q = me ? epsQ(me.id) : {};
    if (me && S.cnSid !== me.id) {
        S.cnSid = me.id;
        persist();
    }
    const intent = me ?''')
# Pendant : troisième choix
sub('''      <button class="ep2-role r-obs" data-action="go" data-view="epsObs">''','''      ${CN().on && !cnImp("crs") ? `<button class="ep2-role r-solo" data-action="go" data-view="epsSolo"><span class="ep2-rh">JE M'ENTRAÎNE SEUL</span><span>Le chronomètre suit mon entraînement · je note mes temps et mes distances</span></button>` : ""}
      <button class="ep2-role r-obs" data-action="go" data-view="epsObs">''')
# Après : bilan du carnet
sub('''      ${card("7", "Mes apprentissages", CN().on ? `${cn && cn.appris ? `<p>${esc(cn.appris)}</p>` : ""}<button class="btn" data-action="go" data-view="carnet">📓 ${cn && cn.appris ? "Revoir" : "Remplir"} mon carnet</button>` :''','''      ${card("7", "Mes apprentissages", CN().on ? (cnFinHtml(cnStu(me.id)) || `<p class="hint">Pas de bilan demandé par ton enseignant.</p>`) :''')
sub('''    const me = epsMe(), today = seanceApres(), emv = evModeOf(me ? me.id : null), ev = today && (me ? emv !== "none" : evAnyOn());''','''    const me = epsMe(), today = seanceApres(), emv = evModeOf(me ? me.id : null), ev = today && (me ? emv !== "none" : evAnyOn());
    if (me && S.cnSid !== me.id) {
        S.cnSid = me.id;
        persist();
    }''')
# routage + vue
sub('''const ELEVE_VIEWS = ["reglEl",''','''const ELEVE_VIEWS = ["epsSolo", "reglEl",''')
sub('''    else if (v === "epsPendant")''','''    else if (v === "epsSolo")
        renderEpsSolo();
    else if (v === "epsPendant")''')
sub('''/* ---------- Chapitre 2 · PENDANT ---------- */''','''/* ---------- Je m'entraîne seul : chronomètre qui suit le plan de l'élève ---------- */
function soloSteps(me) {
    const D = cnStu(me.id), P_ = plOf(D), st = [], vma = plVma(me, D);
    if (!cnImp("wu"))
        P_.wu.s.forEach(x => { if (+x[2] > 0)
            st.push({ k: "wu", t: "Échauffement · " + x[0], d: +x[2] }); });
    P_.c.forEach((c, ci) => (c.p || []).forEach((q, si) => {
        const nm = (c.n || "Ma course " + (ci + 1)) + " · série " + (si + 1), R = plSerCalc(c, q, vma), cue = R.sp ? R.parts.join(" · ") : "";
        if (c.ty === "dist") {
            if (parseNum(q.dist))
                st.push({ k: "runD", t: nm, dist: parseNum(q.dist), ci: ci, si: si, cue: cue });
        }
        else if (parseTime(q.dur))
            st.push({ k: "run", t: nm, d: parseTime(q.dur), ci: ci, si: si, cue: cue });
        if (parseTime(q.rest))
            st.push({ k: "rest", t: "Récupération" + (q.rr ? " en trottinant" : ""), d: parseTime(q.rest) });
    }));
    return st;
}
function soloSt() { return (ui.so = ui.so || { i: 0, t0: 0, acc: 0, last: -1 }); }
function soloEl() { const T = soloSt(); return (T.acc + (T.t0 ? Date.now() - T.t0 : 0)) / 1000; }
function soloStop() { const T = soloSt(); if (T.iv) {
    clearInterval(T.iv);
    T.iv = 0;
} }
function soloNext(me, st, rec) {
    const T = soloSt(), x = st[T.i];
    if (rec && x && x.k === "runD") {
        const D = cnStu(me.id);
        cnSet(D, `pl|c|${x.ci}|p|${x.si}|re`, mmss(Math.round(soloEl())));
        D.ts = Date.now();
        persist();
    }
    T.i++;
    T.acc = 0;
    T.last = -1;
    if (T.t0)
        T.t0 = Date.now();
    if (T.i >= st.length) {
        T.t0 = 0;
        soloStop();
        try { sndEnd(); } catch (er) { }
    }
    else
        try { tone({ f: 660, dur: 0.45, vol: 0.4 }); } catch (er) { }
}
function soloTick() {
    const T = soloSt(), me = epsMe();
    if (ui.view !== "epsSolo" || !T.t0 || !me) {
        soloStop();
        return;
    }
    const st = soloSteps(me), x = st[T.i];
    if (!x) {
        soloStop();
        return;
    }
    const e = soloEl();
    if (x.d) {
        const rest = x.d - e, sec = Math.ceil(rest);
        if (rest <= 0) {
            soloNext(me, st, false);
            render();
            return;
        }
        if (sec <= 3 && sec !== T.last) {
            T.last = sec;
            try { sndTick(); } catch (er) { }
        }
        const c = $("#soClock");
        if (c)
            c.textContent = mmss(sec);
    }
    else {
        const c = $("#soClock");
        if (c)
            c.textContent = mmss(Math.floor(e));
    }
}
function renderEpsSolo() {
    if (!epsHas())
        return go("eps");
    const me = epsMe();
    if (me && S.cnSid !== me.id) {
        S.cnSid = me.id;
        persist();
    }
    const head = `${epsBack("epsPendant", "Pendant")}<div class="bd-page ep2"><h2 class="ep2-runh">JE M'ENTRAÎNE SEUL</h2>${epsWho("Je suis")}`;
    if (!CN().on || cnImp("crs")) {
        $("#main").innerHTML = head + `<p class="prep-wait">Ton enseignant impose les courses : tu cours avec la classe, sans chronomètre personnel.</p></div>`;
        return;
    }
    if (!me) {
        $("#main").innerHTML = head + `</div>`;
        return;
    }
    const st = soloSteps(me), T = soloSt();
    if (T.i > st.length)
        T.i = st.length;
    const D = cnStu(me.id), P_ = plOf(D), x = st[T.i], e = soloEl(), done = T.i >= st.length && st.length;
    const runs = [];
    P_.c.forEach((c, ci) => (c.p || []).forEach((q, si) => { const dist = c.ty === "dist", k = `pl|c|${ci}|p|${si}|re`; runs.push(`<li${x && x.ci === ci && x.si === si ? ' class="cur"' : ""}><b>${esc(c.n || "Ma course " + (ci + 1))} · série ${si + 1}</b> <span class="hint">${dist ? (q.dist || "?") + " m" : esc(q.dur || "?")}${q.pct ? " à " + esc(q.pct) + " %" : ""}</span>
      <label class="pl-f">${dist ? "Mon temps" : "Ma distance"}<span class="tb-in">${dist ? `<input type="text" data-cn="${k}" value="${esc(q.re || "")}" placeholder="min:s" aria-label="Mon temps"><em>min:s</em>` : `<input type="number" inputmode="numeric" data-cn="${k}" value="${esc(q.re != null ? q.re : "")}" placeholder="m" aria-label="Ma distance"><em>m</em>`}</span></label></li>`); }));
    $("#main").innerHTML = head + (!st.length ? `<p class="prep-wait">Prépare d'abord ton échauffement et tes courses dans « Je me prépare ».</p><div class="btn-row" style="justify-content:center"><button class="btn primary" data-action="go" data-view="epsAvant">📓 Je me prépare</button></div>` : `
    <section class="panel so-now">${done ? `<div class="wu-ex">✔ Entraînement terminé</div><p class="hint">Vérifie tes temps et tes distances ci-dessous, puis fais ton bilan.</p>` : `<div class="wu-step">Étape ${T.i + 1} / ${st.length}</div><div class="wu-ex">${lsplit(x.t)}</div>${x.cue ? `<p class="wu-cue">${lsplit(x.cue)}</p>` : ""}${x.k === "runD" ? `<p class="hint">Distance : ${x.dist} m · le chronomètre compte jusqu'à ton arrivée.</p>` : ""}
      <div class="wu-clock" id="soClock">${x.d ? mmss(Math.ceil(x.d - e)) : mmss(Math.floor(e))}</div>${st[T.i + 1] ? `<p class="hint">Ensuite : <b>${lsplit(st[T.i + 1].t)}</b></p>` : ""}`}
      <div class="btn-row center">${done ? `<button class="btn" data-action="soCtl" data-v="reset">↺ Recommencer</button><button class="btn primary" data-action="go" data-view="epsApres">Je fais mon bilan ›</button>` : `<button class="btn primary big" data-action="soCtl" data-v="play">${T.t0 ? "⏸ Pause" : e > 0 ? "▶ Reprendre" : "▶ Démarrer"}</button>${x.k === "runD" ? `<button class="btn orange big" data-action="soCtl" data-v="arr" ${e > 0 ? "" : "disabled"}>🏁 Je suis arrivé</button>` : `<button class="btn" data-action="soCtl" data-v="next">⏭ Étape suivante</button>`}<button class="btn ghost" data-action="soCtl" data-v="reset" ${T.i || e > 0 ? "" : "disabled"}>↺ Recommencer</button>`}</div></section>
    <section class="panel"><h3>📓 Mes temps et mes distances</h3><ol class="so-runs">${runs.join("")}</ol><p class="hint">À la fin d'une série en distance, « Je suis arrivé » note ton temps. En durée, note la distance parcourue (les plots t'aident). Tout part avec ton carnet.</p></section>`) + `</div>`;
    if (T.t0 && !T.iv)
        T.iv = setInterval(soloTick, 250);
}
/* ---------- Chapitre 2 · PENDANT ---------- */''')
sub('''        case "prepOk":''','''        case "soCtl": {
            const me = epsMe(), T = soloSt(), v = el.dataset.v;
            if (!me)
                break;
            const st = soloSteps(me);
            try { audio(true); } catch (er) { }
            if (v === "play") {
                if (T.t0) {
                    T.acc += Date.now() - T.t0;
                    T.t0 = 0;
                    soloStop();
                }
                else
                    T.t0 = Date.now();
            }
            else if (v === "reset") {
                soloStop();
                ui.so = { i: 0, t0: 0, acc: 0, last: -1 };
            }
            else
                soloNext(me, st, v === "arr");
            render();
            break;
        }
        case "prepOk":''')
sub('''\n.sp-time{''','''\n.so-now{text-align:center}.so-now .btn-row.center{justify-content:center}.so-runs{padding-left:20px}.so-runs li{margin:0 0 8px}.so-runs li.cur{background:#fff4e6;border-radius:8px;padding:4px}
.ep2-role.r-solo{background:linear-gradient(135deg,#0E7490,#0062C4);color:#fff}
.sp-time{''')
open(p,'w',encoding='utf-8').write(s); print('ok')
