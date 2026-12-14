# 8.14.0 · Leçons : réglages intégrés à la carte de la leçon (un « Régler » par contenu, lignes Attentes/Projet/Évaluation/Piste en bas), sans doublon
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
sub('''function progCardHtml(p, i, today) {''','''/* Contenus de la leçon du jour : une ligne par contenu, avec son réglage */
function lecRegOf(id) {
    const k = id.split(":");
    if (k[0] === "warm")
        return ["prep", "warm", ""];
    if (k[0] === "course" || k[0] === "model")
        return ["prep", "courses", k[0] === "course" ? k[1] : ""];
    if (k[0] === "test")
        return ["vma", k[1] || "cooper", ""];
    if (k[0] === "frac")
        return ["exos", "frac", ""];
    if (["loups", "kart", "aventuriers"].indexOf(k[0]) >= 0)
        return ["exos", k[0], ""];
    if (k[0] === "auto")
        return ["prep", "obs", ""];
    if (k[0] === "eval")
        return ["piliers", "saisie", ""];
    return null;
}
function lecContentsHtml(p, i) {
    const C = S.settings.courses, W = W_(), op = ui.pgAdd && ui.pgAdd.i === i ? ui.pgAdd.cat : null, PC = PG_CATS.find(c => c[0] === op);
    const rows = p.items.map(id => {
        const k = id.split(":"), r = lecRegOf(id), L = progLabel(id).split(" · ");
        let hint = L.slice(1).join(" · ");
        if (k[0] === "course") {
            const c = C.find(x => x.id === k[1]);
            if (c)
                hint = courseSummary(c) + (c.balT ? ` · balise toutes les ${c.balT} s` : "");
        }
        if (k[0] === "warm") {
            const w = W.list.find(x => x.id === k[1]);
            if (w)
                hint = `${mmss(w.it.reduce((a, x) => a + (+x[1] || 0), 0))} · ${W.mode === "choix" ? "au choix de l'élève" : "imposé à tous"}`;
        }
        return `<div class="lec-step"><span class="lec-i" aria-hidden="true">${esc((L[0].match(/^\\S+/) || [""])[0])}</span><div><b>${esc(L[0].replace(/^\\S+\\s/, ""))}</b>${hint ? `<div class="hint">${esc(hint)}</div>` : ""}</div><div class="lec-b">${r ? `<button class="btn small" data-action="lecReg" data-v="${r[0]}" data-s="${r[1]}" data-c="${r[2]}">Régler</button>` : ""}<button class="btn small ghost" data-action="pgItem" data-i="${i}" data-v="${esc(id)}" aria-label="Retirer ${esc(L[0])}">✕</button></div></div>`;
    }).join("");
    const pick = PC ? `<div class="pg-pick"><div class="row between"><b>${PC[1]}</b><div class="row" style="gap:6px"><button class="btn small" data-action="pgCfg" data-i="${i}" data-c="${PC[0]}">⚙ Créer ou régler</button><button class="btn small ghost" data-action="pgAdd" data-i="${i}" data-c="">Fermer</button></div></div>
      <div class="prog-chips">${pgItemsOf(PC[0]).map(([id, l]) => `<button class="pg-chip ${p.items.includes(id) ? "on" : ""}" data-action="pgItem" data-i="${i}" data-v="${esc(id)}">${esc(l)}</button>`).join("") || `<span class="hint">Aucun élément : créez-le avec « ⚙ Créer ou régler ».</span>`}</div></div>` : "";
    return `<div class="lec-rec lec-items">${rows || `<p class="hint">Aucun contenu : ajoutez un échauffement, une course, un test ou un jeu.</p>`}</div>
    <div class="prog-chips" style="margin-top:6px">${PG_CATS.map(([c, l]) => `<button class="btn small ${op === c ? "primary" : ""}" data-action="pgAdd" data-i="${i}" data-c="${c}">＋ ${l}</button>`).join("")}</div>${pick}`;
}
function progCardHtml(p, i, today, lec) {''')
sub('''    <div class="prog-sub">Contenus</div>
    ${progContentsHtml(p, i)}
    <div class="prog-sub">Piliers travaillés</div>
    ${progPilHtml(p, i)}''','''    <div class="prog-sub">Contenus${lec ? " et réglages" : ""}</div>
    ${lec ? lecContentsHtml(p, i) : progContentsHtml(p, i)}
    <div class="prog-sub">Piliers travaillés</div>
    ${progPilHtml(p, i)}
    ${lec ? `<div class="prog-sub">Réglages de la leçon</div>${lecRecapHtml(p)}` : ""}''')
# récapitulatif : sans échauffement ni courses (déjà dans les contenus), sans cadre séparé
sub('''    return `<section class="panel lec-rec"><h2>⚙ Réglages de la leçon</h2>
    ${row("🔥", "Échauffement", w.length ? w.map(x => esc(x.t)).join(", ") + ` · ${W.mode === "choix" ? "au choix de l'élève" : "imposé à tous"}` : "aucun échauffement dans les contenus", "prep", "warm")}
    ${row("⏱", "Courses & séries", cs.length ? cs.map(c => `${esc(c.name)} : ${courseSummary(c)}`).join(" · ") : "aucune course dans les contenus", "prep", "courses")}''','''    return `<div class="lec-rec">''')
a=s.index('''    ${row("🏟", "Piste & plots",''',s.index('function lecRecapHtml(p)'))
b=s.index('</section>`;',a)
s=s[:b]+'</div>`;'+s[b+len('</section>`;'):]
sub('''      ${progCardHtml(p, i, today)}
      ${lecRecapHtml(p)}''','''      ${progCardHtml(p, i, today, true)}''')
sub('''        case "lecSave": {''','''        case "lecReg": {
            if (el.dataset.c && S.settings.courses.some(c => c.id === el.dataset.c))
                S.currentCourseId = el.dataset.c;
            persist();
            go(el.dataset.v, el.dataset.s);
            break;
        }
        case "lecSave": {''')
sub('''\n.sp-time{''','''\n.lec-items{margin:4px 0}.prog-card .lec-rec{border:0;box-shadow:none;padding:0;margin:4px 0}
.sp-time{''')
open(p,'w',encoding='utf-8').write(s); print('ok')
