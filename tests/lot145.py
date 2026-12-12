# 8.10.0 · Chrono : la leçon du jour (échauffement, courses, jeux, tests) et les piliers évalués, partagés avec les élèves
# par le QR de séance ; en mode Animer, l'enseignant choisit ce qui reste affiché (programme, piliers)
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
sub('''function renderCourseDist() {''','''/* 8.10 · Leçon du jour dans le Chrono */
function animShow() { const A = S.settings.animShow = S.settings.animShow || {}; if (A.prog === undefined)
    A.prog = true; if (A.pil === undefined)
    A.pil = true; return A; }
function lecChronoHtml() {
    if (!isProf())
        return "";
    const q = qrLesson(), A = animShow();
    if (!q)
        return `<details class="panel lec-chr"><summary><b>📋 Leçon du jour</b> <span class="hint">aucune leçon prévue aujourd'hui</span></summary><div class="btn-row"><button class="btn small primary" data-action="go" data-view="prep" data-sub="lecon">Préparer la leçon du jour</button></div></details>`;
    const C = S.settings.courses, W = W_();
    const items = q.items.map(id => {
        const k = id.split(":");
        if (k[0] === "course") {
            const c = C.find(x => x.id === k[1]);
            return c ? `<li class="${c.id === course().id ? "cur" : ""}"><button class="linkbtn" data-action="selCourse" data-id="${c.id}">⏱ <b>${esc(c.name)}</b></button> <span class="hint">${courseSummary(c)}</span></li>` : "";
        }
        if (k[0] === "warm") {
            const w = W.list.find(x => x.id === k[1]);
            return w ? `<li>🔥 <b>${esc(w.t)}</b> <span class="hint">${mmss(w.it.reduce((a, x) => a + (+x[1] || 0), 0))} · ${W.mode === "choix" ? "au choix de l'élève" : "imposé à tous"} · ${w.it.map(x => esc((wEx(x[0]) || { t: x[0] }).t)).join(", ")}</span></li>` : "";
        }
        return `<li>${esc(progLabel(id))}</li>`;
    }).join("");
    const pil = q.pil.map(id => CY().piliers.find(x => x.id === id)).filter(Boolean);
    const pilHtml = pil.length ? pil.map(x => `<span class="chip pil">${esc(x.ico || "")} ${esc(x.name)}</span>`).join(" ") : `<span class="hint">aucun pilier choisi</span>`;
    const strip = (A.prog || A.pil) ? `<div class="lec-strip">${A.prog ? `<div><b>📋</b> ${q.items.map(id => esc(progLabel(id).split(" · ")[0])).join(" → ")}</div>` : ""}${A.pil && pil.length ? `<div><b>🧭</b> ${pil.map(x => esc((x.ico || "") + " " + x.name)).join(" · ")}</div>` : ""}</div>` : "";
    return `<details class="panel lec-chr" ${ui.lecChr === false ? "" : "open"}><summary data-action="lecChr"><b>📋 Leçon du jour${q.title ? " · " + esc(q.title) : ""}</b> <span class="hint">${q.date ? dateFr(q.date) : ""} · ${q.items.length} contenu(s) · ${pil.length} pilier(s)</span></summary>
    <div class="lec-chr-b"><div><h3>Programme</h3><ol class="lec-prog">${items || `<li class="hint">Aucun contenu.</li>`}</ol></div>
    <div><h3>Piliers évalués</h3><p>${pilHtml}</p><p class="hint">Partagés avec les élèves par le QR de séance, avec le programme, l'échauffement et les réglages.</p>
      <div class="ck-list"><span class="opt-l">En mode Animer, afficher :</span><label class="ck"><input type="checkbox" data-anims="prog" ${A.prog ? "checked" : ""}> 📋 le programme</label><label class="ck"><input type="checkbox" data-anims="pil" ${A.pil ? "checked" : ""}> 🧭 les piliers</label></div>
      <div class="btn-row"><button class="btn small" data-action="go" data-view="prep" data-sub="lecon">⚙ Régler la leçon</button></div></div></div></details>${strip}`;
}
function renderCourseDist() {''')
sub('''    $("#main").innerHTML = sectHeader() + manualStartBar() + arrQuickHtml() + `''','''    $("#main").innerHTML = sectHeader() + lecChronoHtml() + manualStartBar() + arrQuickHtml() + `''')
sub('''    const c = race().chrono, list = sortCourse(runners()), ap = activePeriod(), ep = entryPeriod(), sc = S.settings.scoring, view = S.settings.gridView || "tiles";
    $("#main").innerHTML = sectHeader() + `''','''    const c = race().chrono, list = sortCourse(runners()), ap = activePeriod(), ep = entryPeriod(), sc = S.settings.scoring, view = S.settings.gridView || "tiles";
    $("#main").innerHTML = sectHeader() + lecChronoHtml() + `''')
sub('''    if (d.sp) {''','''    if (d.anims) {
        animShow()[d.anims] = !!t.checked;
        persist();
        return;
    }
    if (d.sp) {''')
sub('''        case "allCourses":''','''        case "lecChr":
            e.preventDefault();
            ui.lecChr = ui.lecChr === false;
            render();
            break;
        case "allCourses":''')
sub('''.lec-step{''','''.lec-chr>summary{cursor:pointer;min-height:40px;display:flex;gap:8px;align-items:center;flex-wrap:wrap}.lec-chr-b{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px}.lec-chr h3{margin:6px 0}.lec-prog{margin:0;padding-left:20px}.lec-prog li{margin:4px 0}.lec-prog li.cur b{color:#F08C00}.linkbtn{background:none;border:0;padding:0;font:inherit;color:inherit;cursor:pointer;text-decoration:underline}
.lec-strip{display:none}body.animer .lec-chr{display:none}body.animer .lec-strip{display:flex;flex-wrap:wrap;gap:6px 16px;background:#FFF4E6;border:1px solid #FFD8A8;border-radius:12px;padding:6px 12px;margin:0 0 6px;font-size:15px}body.hc.animer .lec-strip{background:#000;border-color:#fff}
.lec-step{''')
open(p,'w',encoding='utf-8').write(s); print('ok')
