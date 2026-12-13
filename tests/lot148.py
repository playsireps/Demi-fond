# 8.10.1 · Échauffement lançable depuis le Chrono (enseignant) : tuile 🔥 dans la barre, minuteur guidé exercice par exercice
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
# 1. tuile dans la barre des courses (Chrono, enseignant)
sub('''    return `<div class="course-picker" role="group" aria-label="Choisir la course">
    ${S.settings.courses.filter(''','''    const wuT = isProf() && ui.view === "course" && wuChrW() ? `<button class="lp-course wu-tile" data-action="wuChr" aria-pressed="${!!ui.wuOn}" ${running ? "disabled" : ""}>🔥 Échauffement<small>${mmss(wuChrDur(wuChrW()))}${W_().mode === "choix" ? " · au choix" : ""}</small></button>` : "";
    return `<div class="course-picker" role="group" aria-label="Choisir la course">
    ${wuT}${S.settings.courses.filter(''')
sub('''aria-pressed="${c.id === course().id}" ${running &&''','''aria-pressed="${c.id === course().id && !(ui.wuOn && ui.view === "course")}" ${running &&''')
# 2. module minuteur
sub('''function renderCourse() {
    document.body.classList.toggle("minus", ui.minus);''','''/* Échauffement guidé dans le Chrono (enseignant) : aucun résultat d'élève enregistré */
function wuChrW() {
    const W = W_(), q = qrLesson();
    let id = "";
    if (q)
        q.items.forEach(x => { const k = x.split(":"); if (k[0] === "warm" && !id)
            id = k[1]; });
    return W.list.find(w => w.id === id) || (q ? null : W.list[0]) || null;
}
function wuChrDur(w) { return w ? w.it.reduce((a, x) => a + (+x[1] || 0), 0) : 0; }
function wuChrSteps(w) {
    if (W_().mode === "choix")
        return [{ t: "Échauffement au choix", cue: "Chaque élève suit son échauffement sur sa tablette.", d: wuChrDur(w) }];
    return w.it.filter(x => +x[1] > 0).map(x => { const e = wEx(x[0]); return { t: e.t, cue: e.cue, d: +x[1] }; });
}
function wuChrSt() { const w = ui.wuT = ui.wuT || { acc: 0, t0: 0, last: -1 }; return w; }
function wuChrEl() { const T = wuChrSt(); return (T.acc + (T.t0 ? Date.now() - T.t0 : 0)) / 1000; }
function wuChrPos(steps, e) {
    let a = 0;
    for (let i = 0; i < steps.length; i++) {
        if (e < a + steps[i].d)
            return { i: i, rest: a + steps[i].d - e, start: a };
        a += steps[i].d;
    }
    return { i: steps.length, rest: 0, start: a };
}
function wuChrStop() { const T = wuChrSt(); if (T.iv) {
    clearInterval(T.iv);
    T.iv = 0;
} }
function wuChrTick() {
    const T = wuChrSt();
    if (!ui.wuOn || ui.view !== "course" || !T.t0) {
        wuChrStop();
        return;
    }
    const w = wuChrW();
    if (!w) {
        wuChrStop();
        return;
    }
    const st = wuChrSteps(w), e = wuChrEl(), P = wuChrPos(st, e), sec = Math.ceil(P.rest);
    if (P.i >= st.length) {
        T.acc = wuChrDur(w) * 1000;
        T.t0 = 0;
        wuChrStop();
        try { sndEnd(); } catch (er) { }
        render();
        return;
    }
    if (P.i !== T.cur) {
        if (T.cur !== undefined && T.cur >= 0 && P.i > T.cur)
            try { tone({ f: 660, dur: 0.45, vol: 0.4 }); } catch (er) { }
        T.cur = P.i;
        render();
        return;
    }
    if (sec <= 3 && sec >= 1 && sec !== T.last) {
        T.last = sec;
        try { sndTick(); } catch (er) { }
    }
    const c = $("#wuClock"), b = $("#wuBar");
    if (c)
        c.textContent = mmss(sec);
    if (b)
        b.style.width = Math.min(100, Math.round((e / Math.max(1, wuChrDur(w))) * 100)) + "%";
}
function renderWarmChrono() {
    const w = wuChrW();
    if (!w) {
        ui.wuOn = false;
        return renderCourse();
    }
    const T = wuChrSt(), st = wuChrSteps(w), tot = wuChrDur(w), e = wuChrEl(), P = wuChrPos(st, e), done = P.i >= st.length, cur = st[P.i], nx = st[P.i + 1];
    T.cur = P.i;
    $("#main").innerHTML = sectHeader() + lecChronoHtml() + `<section class="panel wu-chr">
    <div class="row between"><h2>🔥 ${esc(w.t)}</h2><span class="hint">${mmss(tot)} · ${W_().mode === "choix" ? "au choix de l'élève" : "imposé à tous"} · aucun résultat enregistré</span></div>
    <div class="wu-prog"><i id="wuBar" style="width:${Math.min(100, Math.round(e / Math.max(1, tot) * 100))}%"></i></div>
    ${done ? `<div class="wu-now"><div class="wu-ex">✔ Échauffement terminé</div><p class="hint">Passez à la première course de la leçon.</p></div>` : `<div class="wu-now"><div class="wu-step">Exercice ${P.i + 1} / ${st.length}</div><div class="wu-ex">${esc(cur.t)}</div>${cur.cue ? `<p class="wu-cue">${esc(cur.cue)}</p>` : ""}<div class="wu-clock" id="wuClock" aria-live="off">${mmss(Math.ceil(P.rest))}</div>${nx ? `<p class="hint">Ensuite : <b>${esc(nx.t)}</b> · ${mmss(nx.d)}</p>` : `<p class="hint">Dernier exercice</p>`}</div>`}
    <div class="btn-row center">${done ? `<button class="btn" data-action="wuCtl" data-v="reset">↺ Recommencer</button>${lessonCourses().length ? `<button class="btn primary" data-action="selCourse" data-id="${lessonCourses()[0].id}">⏱ ${esc(lessonCourses()[0].name)}</button>` : ""}` : `<button class="btn" data-action="wuCtl" data-v="prev" ${P.i === 0 ? "disabled" : ""}>⏮ Précédent</button><button class="btn primary big" data-action="wuCtl" data-v="play">${T.t0 ? "⏸ Pause" : e > 0 ? "▶ Reprendre" : "▶ Démarrer"}</button><button class="btn" data-action="wuCtl" data-v="next">⏭ Exercice suivant</button><button class="btn ghost" data-action="wuCtl" data-v="reset" ${e > 0 ? "" : "disabled"}>↺ Remise à zéro</button>`}</div>
    <ol class="wu-list">${st.map((x, i) => `<li class="${i === P.i ? "cur" : i < P.i ? "ok" : ""}"><b>${esc(x.t)}</b> <span class="hint">${mmss(x.d)}</span></li>`).join("")}</ol>
    <p class="hint">Bips sur les 3 dernières secondes de chaque exercice, signal au changement et à la fin. <button class="linkbtn" data-action="go" data-view="prep" data-sub="warm">Régler l'échauffement</button></p></section>`;
    if (T.t0 && !T.iv)
        T.iv = setInterval(wuChrTick, 250);
}
function renderCourse() {
    document.body.classList.toggle("minus", ui.minus);
    if (ui.wuOn && isProf())
        return renderWarmChrono();''')
# 3. selCourse quitte l'échauffement
sub('''            stopTick();
            S.currentCourseId = el.dataset.id;''','''            stopTick();
            ui.wuOn = false;
            S.currentCourseId = el.dataset.id;''')
# 4. actions
sub('''        case "selCourse": {''','''        case "wuChr": {
            if (race().chrono.status === "running") {
                toast("Arrêtez ou mettez en pause le chrono avant de lancer l'échauffement.");
                break;
            }
            ui.wuOn = !ui.wuOn;
            if (ui.wuOn && !wuChrSt().t0 && wuChrW() && wuChrEl() >= wuChrDur(wuChrW()))
                ui.wuT = { acc: 0, t0: 0, last: -1 };
            if (ui.view !== "course") {
                ui.view = "course";
                ui.sub = "";
            }
            render();
            break;
        }
        case "wuCtl": {
            const T = wuChrSt(), w = wuChrW(), v = el.dataset.v;
            if (!w)
                break;
            const st = wuChrSteps(w), e = wuChrEl(), P = wuChrPos(st, e);
            try { audio(true); } catch (er) { }
            if (v === "play") {
                if (T.t0) {
                    T.acc += Date.now() - T.t0;
                    T.t0 = 0;
                    wuChrStop();
                }
                else
                    T.t0 = Date.now();
            }
            else if (v === "reset") {
                wuChrStop();
                ui.wuT = { acc: 0, t0: 0, last: -1 };
            }
            else {
                const tgt = v === "next" ? P.start + (st[P.i] ? st[P.i].d : 0) : (e - P.start > 2 || P.i === 0 ? P.start : P.start - st[P.i - 1].d);
                T.acc = Math.max(0, tgt) * 1000 + 1;
                if (T.t0)
                    T.t0 = Date.now();
                T.cur = -1;
                T.last = -1;
            }
            render();
            break;
        }
        case "selCourse": {''')
# 5. lien depuis le programme de la leçon
sub('''            return w ? `<li>🔥 <b>${esc(w.t)}</b>''','''            return w ? `<li class="${ui.wuOn ? "cur" : ""}"><button class="linkbtn" data-action="wuChr">🔥 <b>${esc(w.t)}</b></button>''')
# 6. CSS
sub('''\n.sp-time{''','''\n.wu-chr .wu-prog{height:10px;border-radius:6px;background:var(--line,#dde3ee);overflow:hidden;margin:8px 0 12px}.wu-chr .wu-prog i{display:block;height:100%;background:#ff8a00;transition:width .25s linear}
.wu-now{text-align:center;padding:6px 0}.wu-step{font-weight:700;opacity:.75}.wu-ex{font-size:1.7rem;font-weight:800;margin:4px 0}.wu-cue{max-width:40em;margin:4px auto}.wu-clock{font-size:4.2rem;font-weight:800;font-variant-numeric:tabular-nums;line-height:1.1;margin:6px 0}
.wu-list{display:flex;flex-wrap:wrap;gap:6px;padding:0;list-style:none;margin:12px 0}.wu-list li{border:1px solid var(--line,#dde3ee);border-radius:10px;padding:4px 10px}.wu-list li.cur{border-color:#ff8a00;background:#fff4e6}.wu-list li.ok{opacity:.55}
.lp-course.wu-tile{border-color:#ff8a00}.lp-course.wu-tile[aria-pressed="true"]{background:#ff8a00;color:#fff}
@media (max-width:600px){.wu-ex{font-size:1.3rem}.wu-clock{font-size:3rem}}
.sp-time{''')
open(p,'w',encoding='utf-8').write(s); print('ok')
