# 8.14.0 · Chrono : hors mode Animer, réglages + exemple de tuile pour un élève (tuiles de la classe en Animer ou pendant la course) ;
# bouton Animer en tête ; en Animer, la barre des courses reste visible ; Démarrer ouvre le mode Animer
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
sub('''function renderCourseDist() {''','''/* Hors mode Animer (chrono arrêté) : un exemple de tuile au lieu des tuiles de toute la classe */
function chronoDemo() {
    if (!isProf() || ui.animer || ui.view !== "course" || ui.wuOn)
        return;
    const st = race().chrono.status;
    if (st === "running" || st === "paused")
        return;
    const g = $("#tiles") || $("#gridwrap"), L = sortCourse(runners());
    if (!g || !L.length)
        return;
    const sid = L.some(x => x.id === ui.demoSid) ? ui.demoSid : L[0].id, t0 = document.getElementById("tile-" + sid);
    const tile = t0 ? t0.outerHTML : (!isDist() ? tileHtml(L.find(x => x.id === sid), entryPeriod()) : "");
    const sec = document.createElement("section");
    sec.className = "panel chr-demo";
    sec.innerHTML = `<div class="row between"><h2>👁 Exemple pour un élève</h2><label class="row" style="gap:6px">Élève<select id="demoSid">${L.map(x => `<option value="${x.id}" ${x.id === sid ? "selected" : ""}>${esc(x.prenom)} ${esc(x.nom)}</option>`).join("")}</select></label></div>
    <p class="hint">Voici la tuile de cet élève avec les réglages de la course. Les tuiles de toute la classe (${L.length}) s'affichent en mode Animer ; « Démarrer » l'ouvre directement.</p>
    <div id="tilesDemo" class="tiles-grid tiles-demo" data-size="m" aria-hidden="true">${tile.replace(/id="tile-/g, 'data-demo="')}</div>
    <div class="btn-row" style="justify-content:center"><button class="btn orange big" data-action="animerCheck">🎯 Animer la course · ${L.length} élève(s)</button></div>`;
    g.parentNode.replaceChild(sec, g);
    const ds = $("#demoSid");
    if (ds)
        ds.onchange = () => { ui.demoSid = ds.value; render(); };
}
function renderCourseDist() {''')
# appel en fin de rendu
sub('''    if (view === "tiles")
        fitTiles();
    if (c.status === "running" && !tickTimer)
        startTick();
}''','''    if (view === "tiles")
        fitTiles();
    chronoDemo();
    if (c.status === "running" && !tickTimer)
        startTick();
}''')
a=s.index('function renderCourseDist() {'); b=s.index('    fitTiles();',a)
s=s[:b]+'    fitTiles();\n    chronoDemo();'+s[b+len('    fitTiles();'):]
# Démarrer ouvre le mode Animer
sub('''        case "chrono":
            chronoAction(el.dataset.a);
            break;''','''        case "chrono":
            if (isProf() && ui.view === "course" && !ui.animer && (el.dataset.a === "start" || el.dataset.a === "resume")) {
                ui.animer = true;
                render();
            }
            chronoAction(el.dataset.a);
            break;''')
# en Animer : barre des courses dans le bandeau
sub('''<div id="animerHead" class="animer-head"><div class="ah-t"><b>${esc(course().name)}</b> <span>· ${esc(courseSummary(course()))}</span></div>''','''<div id="animerHead" class="animer-head"><div class="ah-t"><b>${esc(course().name)}</b> <span>· ${esc(courseSummary(course()))}</span></div>${isProf() ? `<div class="ah-cs">${courseBar()}</div>` : ""}''')
sub('''\n.sp-time{''','''\n.chr-demo .tiles-demo{display:grid;grid-template-columns:minmax(0,260px);grid-auto-rows:230px;justify-content:center;pointer-events:none;margin:8px 0;--th:230px;--tw:260px}
.animer-head{flex-wrap:wrap}.animer-head .ah-cs{flex-basis:100%;order:3;margin-top:4px}.animer-head .course-picker{flex-wrap:nowrap;overflow-x:auto;-webkit-overflow-scrolling:touch;margin:0}.animer-head .course-picker .lp-course{flex:0 0 auto;padding:4px 10px;min-height:0}.animer-head .course-picker .lp-course small{display:none}.animer-head .course-picker>.btn,.animer-head .ah-cs .hint{display:none}
.sp-time{''')
open(p,'w',encoding='utf-8').write(s); print('ok')
