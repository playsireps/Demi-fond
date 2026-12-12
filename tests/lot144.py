# 8.10.0 · Onglet « Leçons » : directement la leçon du jour (même présentation qu'une séance de la séquence),
# puis ses réglages : échauffement, courses & séries, contrats, évaluation (onglets de la leçon) ; la séquence devient
# une option en fin de leçon (« Enregistrer dans la séquence ») ; la barre de courses de la leçon ne montre que ses courses
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)

# 1. carte de séance réutilisable
a=s.index('  ${(() => { const card = (p, i) => `<section class="panel prog-card'); a2=s.index('`<section class="panel prog-card',a); b=s.index('  </section>`, past = plan.map',a)+len('  </section>`')
tpl=s[a2:b]
s=s[:a]+'  ${(() => { const card = (p, i) => progCardHtml(p, i, today)'+s[b:]
sub('''function renderProg() {
    pgAbsorb();''','''function progCardHtml(p, i, today) {
    return '''+tpl+''';
}
function renderProg() {
    pgAbsorb();''')
# la séquence ne montre pas une leçon du jour pas encore enregistrée dans la séquence
sub('''past = plan.map((p, i) => [p, i]).filter(([p]) => p.date && p.date < today), next = plan.map((p, i) => [p, i]).filter(([p]) => !(p.date && p.date < today));''','''past = plan.map((p, i) => [p, i]).filter(([p]) => !p.hors && p.date && p.date < today), next = plan.map((p, i) => [p, i]).filter(([p]) => !p.hors && !(p.date && p.date < today));''')

# 2. leçon du jour
sub('''function renderProg() {
    pgAbsorb();''','''/* 8.10 · Leçon du jour : séance de la séquence datée d'aujourd'hui, ou leçon préparée hors séquence (p.hors) */
function leconIdx() {
    const plan = cyclePlan();
    if (ui.lecI != null && plan[ui.lecI])
        return ui.lecI;
    const t = todayKey(), i = plan.findIndex(q => q.date === t);
    return i;
}
function leconBanHtml() {
    const i = leconIdx(), p = i >= 0 ? cyclePlan()[i] : null, today = todayKey();
    if (!p)
        return `<div class="lec-ban none"><b>📋 Leçon du jour</b> <span class="hint">Aucune leçon prévue aujourd'hui.</span> <button class="btn small primary" data-action="go" data-view="prep" data-sub="lecon">Préparer la leçon du jour</button></div>`;
    return `<div class="lec-ban"><b>📋 ${p.date === today ? "Leçon du jour" : "Leçon préparée"}</b> <span>${p.hors ? "hors séquence" : "S" + (i + 1)}${p.date ? " · " + dateFr(p.date) : ""}${p.title ? " · " + esc(p.title) : ""}</span> <span class="hint">${p.items.length ? p.items.map(id => esc(progLabel(id).split(" · ")[0])).join(" · ") : "aucun contenu"}</span></div>`;
}
function lecRecapHtml(p) {
    const C = S.settings.courses, ids = p.items, cs = ids.filter(x => /^course:/.test(x)).map(x => C.find(c => "course:" + c.id === x)).filter(Boolean);
    const W = W_(), w = ids.filter(x => /^warm:/.test(x)).map(x => W.list.find(y => "warm:" + y.id === x)).filter(Boolean), ev = EVC(), pil = p.pil.map(id => CY().piliers.find(q => q.id === id)).filter(Boolean);
    const row = (ico, l, txt, view, sb) => `<div class="lec-step"><span class="lec-i" aria-hidden="true">${ico}</span><div><b>${l}</b><div class="hint">${txt}</div></div><button class="btn small" data-action="go" data-view="${view}" data-sub="${sb}">Régler</button></div>`;
    return `<section class="panel lec-rec"><h2>⚙ Réglages de la leçon</h2>
    ${row("🔥", "Échauffement", w.length ? w.map(x => esc(x.t)).join(", ") + ` · ${W.mode === "choix" ? "au choix de l'élève" : "imposé à tous"}` : "aucun échauffement dans les contenus", "prep", "warm")}
    ${row("⏱", "Courses & séries", cs.length ? cs.map(c => `${esc(c.name)} : ${courseSummary(c)}`).join(" · ") : "aucune course dans les contenus", "prep", "courses")}
    ${row("🎯", "Contrats", imposed() ? "contrat imposé par l'enseignant" : "projet choisi par l'élève", "projet", "contrats")}
    ${row("📝", "Évaluation", `${evAnyOn() ? (EV_SHORT.find(x => x[0] === ev.mode) || ["", ""])[1] : "aucune grille"}${pil.length ? " · piliers : " + pil.map(q => esc(q.name)).join(", ") : ""}`, "prep", "obs")}
    ${row("🏟", "Piste & plots", `${S.settings.trackMode === "couloir" ? "couloir" : "piste de " + S.settings.trackLen + " m"} · plots tous les ${S.settings.plotDist} m`, "prep", "piste")}
    </section>`;
}
function renderLecon() {
    pgAbsorb();
    const plan = cyclePlan(), today = todayKey(), i = leconIdx(), p = i >= 0 ? plan[i] : null;
    const others = plan.map((q, j) => [q, j]).filter(([q, j]) => j !== i && !q.hors);
    const pick = `<label class="f" style="max-width:420px">Préparer une autre séance de la séquence<select id="lecPick"><option value="">— choisir —</option>${others.map(([q, j]) => `<option value="${j}">S${j + 1}${q.date ? " · " + dateFr(q.date) : ""}${q.title ? " · " + esc(q.title) : ""}</option>`).join("")}</select></label>`;
    let body;
    if (!p)
        body = `<section class="panel"><h2>📋 Leçon du jour · ${dateFr(today)}</h2><p>Aucune leçon n'est prévue aujourd'hui.</p>
      <div class="btn-row"><button class="btn primary" data-action="lecNew">＋ Préparer la leçon du jour</button></div>${others.length ? pick : ""}</section>`;
    else {
        const free = plan.map((q, j) => [q, j]).filter(([q, j]) => j === i || (!q.hors && !q.date && !q.items.length && !(q.title || "").trim() && !q.pil.length));
        body = `<div class="lec-head row between"><h2>📋 ${p.date === today ? "Leçon du jour" : "Leçon"}${p.date ? " · " + dateFr(p.date) : ""}</h2>${ui.lecI != null && p.date !== today ? `<button class="btn small ghost" data-action="lecToday">↩ Revenir à la leçon du jour</button>` : ""}</div>
      ${progCardHtml(p, i, today)}
      ${lecRecapHtml(p)}
      <section class="panel lec-seq"><h2>🗓️ Séquence</h2>
        ${p.hors ? `<p>Cette leçon n'est pas encore enregistrée dans la séquence.</p>
          <div class="row" style="gap:8px;align-items:flex-end"><label class="f" style="max-width:260px">Place dans la séquence<select id="lecPos">${free.map(([q, j]) => `<option value="${j}" ${j === i ? "selected" : ""}>Séance ${j + 1}${j === i ? "" : " (vide)"}</option>`).join("")}<option value="new">Nouvelle séance (S${plan.length + 1})</option></select></label><button class="btn primary" data-action="lecSave">💾 Enregistrer dans la séquence</button></div>`
        : `<p><span class="chip good">✓ Séance ${i + 1} de la séquence « ${esc(CY().name)} »</span></p>`}
        <div class="row" style="gap:8px;margin-top:6px"><button class="btn small" data-action="go" data-view="prep" data-sub="prog">🗓️ Voir toute la séquence</button></div>
        ${others.length ? pick : ""}</section>`;
    }
    $("#main").innerHTML = sectHeader() + body;
    const lp = $("#lecPick");
    if (lp)
        lp.onchange = () => { if (lp.value !== "") {
            ui.lecI = +lp.value;
            render();
            scrollTo(0, 0);
        } };
}
function renderProg() {
    pgAbsorb();''')
sub('''ui.sub === "prog" ? renderProg : ui.sub === "warm" ? renderWarmProf : renderSeance)();''','''ui.sub === "prog" ? renderProg : ui.sub === "lecon" ? renderLecon : ui.sub === "warm" ? renderWarmProf : renderSeance)();''')
sub('''        case "pgPast":''','''        case "lecNew": {
            const plan = cyclePlan(), t = todayKey();
            let j = plan.findIndex(q => !q.hors && !q.date && !q.items.length && !(q.title || "").trim() && !q.pil.length);
            if (j < 0) {
                CY().nbSeances = plan.length + 1;
                j = cyclePlan().length - 1;
            }
            const q = cyclePlan()[j];
            q.date = t;
            q.hors = true;
            ui.lecI = null;
            persist();
            render();
            toast("Leçon du jour créée : ajoutez ses contenus.");
            break;
        }
        case "lecSave": {
            const plan = cyclePlan(), i = leconIdx(), v = ($("#lecPos") || {}).value;
            if (i < 0)
                break;
            const x = plan[i];
            let pos = i;
            if (v === "new") {
                plan.splice(i, 1, emptySeance());
                plan.push(x);
                CY().nbSeances = plan.length;
                pos = plan.length - 1;
            }
            else if (v != null && v !== "" && +v !== i) {
                const t = +v, y = plan[t];
                plan[t] = x;
                plan[i] = y;
                pos = t;
            }
            delete x.hors;
            CY().nbSeances = cyclePlan().length;
            ui.lecI = cyclePlan()[pos] && cyclePlan()[pos].date === todayKey() ? null : pos;
            persist();
            render();
            toast("✓ Leçon enregistrée dans la séquence (séance " + (pos + 1) + ")");
            break;
        }
        case "lecToday":
            ui.lecI = null;
            render();
            break;
        case "pgPast":''')
# 3. onglets
sub('''SECT.u2 = { ico: "🗓️", t: "Je prépare", grp: true, tabs: [["prog", "🗓️ Séquence", "prep"], ["courses", "⏱ Courses & séries", "prep"], ["contrats", "🎯 Contrats", "projet"]] };''','''SECT.u2 = { ico: "📋", t: "Je prépare la leçon", grp: true, tabs: [["lecon", "📋 Leçon du jour", "prep"], ["warm", "🔥 Échauffement", "prep"], ["courses", "⏱ Courses & séries", "prep"], ["contrats", "🎯 Contrats", "projet"], ["obs", "📝 Évaluation", "prep"]] };''')
sub('''SECT.ua = { ico: "🏃", t: "J'anime", grp: true, tabs: [["course", "⏱ Leçon du jour", "course"], ["cooper", "⚡ Tests VMA", "vma"], ["jeux", "🎲 Jeux", "exos"], ["warm", "🔥 Échauffement", "prep"]] };''','''SECT.ua = { ico: "🏃", t: "J'anime", grp: true, tabs: [["course", "⏱ Leçon du jour", "course"], ["cooper", "⚡ Tests VMA", "vma"], ["jeux", "🎲 Jeux", "exos"]] };''')
sub('''            return sub === "eleves" || sub === "groupes" || sub === "obs" ? "u1" : sub === "cycle" ? "u5" : ["points", "sons", "vmatab"].includes(sub) ? "up" : sub === "warm" ? "ua" : "u2";''','''            return sub === "eleves" || sub === "groupes" ? "u1" : sub === "cycle" ? "u5" : ["points", "sons", "vmatab"].includes(sub) ? "up" : "u2";''')
sub('''        return sub === "eleves" || sub === "groupes" || sub === "obs" ? "eleves" : sub === "cycle" ? "evalue" : ["points", "sons", "vmatab"].includes(sub) ? "params" : sub === "warm" ? "anime" : "prepare";''','''        return sub === "eleves" || sub === "groupes" ? "eleves" : sub === "cycle" ? "evalue" : ["points", "sons", "vmatab"].includes(sub) ? "params" : "prepare";''')
sub('''B("lecons", "prep", "prog", "🗓️", "Leçons")''','''B("lecons", "prep", "lecon", "📋", "Leçons")''')
# bandeau de la leçon dans les onglets de la leçon (sauf la leçon elle-même)
sub('''    const tabs = (P_.grp || /^s[1234]$/.test(SK)) ? P_.tabs : tabsFor(ui.view);
    return `<div class="btn-row">${backBtn()}</div>${pgFromBar()}''','''    const tabs = (P_.grp || /^s[1234]$/.test(SK)) ? P_.tabs : tabsFor(ui.view), ban = SK === "u2" && isProf() && !(ui.view === "prep" && ui.sub === "lecon") ? leconBanHtml() : "";
    return `<div class="btn-row">${backBtn()}</div>${pgFromBar()}${ban}''')
# barre des courses : les courses de la leçon (avec la course active), « toutes les courses » sur demande
sub('''function courseBar(editable) {
    const running = race().chrono.status === "running";
    return `<div class="course-picker" role="group" aria-label="Choisir la course">
    ${S.settings.courses.map(c =>''','''function courseBar(editable) {
    const running = race().chrono.status === "running", inLec = isProf() && ui.view !== "course" && sectOf(ui.view, ui.sub) === "u2", LC = inLec ? lessonCourses() : S.settings.courses, filt = inLec && !ui.allCourses && LC.length < S.settings.courses.length;
    return `<div class="course-picker" role="group" aria-label="Choisir la course">
    ${S.settings.courses.filter(c => !filt || LC.indexOf(c) >= 0 || c.id === course().id).map(c =>''')
sub('''    ${editable ? `<button class="btn small" data-action="courseAdd" ${running ? "disabled" : ""}>＋ Ajouter une course</button>''','''    ${inLec && LC.length < S.settings.courses.length ? `<button class="btn small ghost" data-action="allCourses" aria-pressed="${!!ui.allCourses}">${ui.allCourses ? "Seulement les courses de la leçon" : "Toutes les courses (" + S.settings.courses.length + ")"}</button>` : ""}
    ${editable ? `<button class="btn small" data-action="courseAdd" ${running ? "disabled" : ""}>＋ Ajouter une course</button>''')
sub('''        case "lecToday":''','''        case "allCourses":
            ui.allCourses = !ui.allCourses;
            render();
            break;
        case "lecToday":''')
sub('''.att-th small{font-size:11px}''','''.att-th small{font-size:11px}.lec-ban{display:flex;gap:8px;flex-wrap:wrap;align-items:center;background:#FFF4E6;border:1px solid #FFD8A8;border-left:5px solid #F08C00;border-radius:12px;padding:8px 12px;margin:6px 0}.lec-ban.none{background:#F7F9FC;border-color:#D4E3F5;border-left-color:#b8c4d4}
.lec-step{display:flex;gap:10px;align-items:center;border-top:1px dashed #c6d6ea;padding:8px 0}.lec-step>div{flex:1;min-width:0}.lec-i{font-size:24px}.lec-head h2{margin:6px 0}
body.hc .lec-ban{background:#000;border-color:#fff}''')
open(p,'w',encoding='utf-8').write(s); print('ok')
