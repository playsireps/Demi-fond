# 8.14.1 · Chrono : barème, pénalités et options des tuiles réglables sous l'exemple de tuile (aperçu mis à jour aussitôt)
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
sub('''function renderSeance() {
    if (ui.sub === "prog" && !ui._pisteOnly)
        return renderProg();''','''function renderSeance() {
    if (ui.view === "course" && !ui._pisteOnly && !ui._ptsOnly)
        return render();
    if (ui.sub === "prog" && !ui._pisteOnly && !ui._ptsOnly)
        return renderProg();''')
sub('''    if (ui._pisteOnly)
        return blocks.piste;
    $("#main").innerHTML = sectHeader() + (blocks[ui.sub] || blocks.piste);''','''    if (ui._pisteOnly)
        return blocks.piste;
    if (ui._ptsOnly)
        return blocks.points;
    $("#main").innerHTML = sectHeader() + (blocks[ui.sub] || blocks.piste);''')
sub('''    persist();
    if (ui.tab === "seance")
        renderSeance();
});''','''    persist();
    if (ui.tab === "seance")
        renderSeance();
    else if (ui.view === "course")
        render();
});''')
sub('''    <div class="btn-row" style="justify-content:center"><button class="btn orange big" data-action="animerCheck">🎯 Animer la course · ${L.length} élève(s)</button></div>`;
    g.parentNode.replaceChild(sec, g);''','''    <div class="btn-row" style="justify-content:center"><button class="btn orange big" data-action="animerCheck">🎯 Animer la course · ${L.length} élève(s)</button></div>
    <details class="chr-set" ${ui.chrSetOpen ? "open" : ""}><summary data-action="chrSetT">🏅 Barème, pénalités et options des tuiles</summary>
      <p class="hint">Ces réglages changent ce qu'affichent les tuiles (points, contrat, pénalités, soucoupes, balise). L'exemple ci-dessus se met à jour aussitôt. Ce sont les mêmes que dans ⚙ Réglages › Barème & pénalités.</p>
      ${courseOptsHtml(course())}${chrPtsHtml()}</details>`;
    g.parentNode.replaceChild(sec, g);''')
sub('''function chronoDemo() {''','''function chrPtsHtml() {
    ui._ptsOnly = true;
    try { return renderSeance() || ""; } finally { ui._ptsOnly = false; }
}
function chronoDemo() {''')
sub('''        case "lecStripT":''','''        case "chrSetT": {
            e.preventDefault();
            ui.chrSetOpen = !ui.chrSetOpen;
            const sy = scrollY;
            render();
            scrollTo(0, sy);
            break;
        }
        case "lecStripT":''')
sub('''\n.sp-time{''','''\n.chr-set{margin-top:10px;border-top:1px solid var(--line,#dde3ee);padding-top:8px}.chr-set>summary{cursor:pointer;font-weight:800;font-size:1.05rem;padding:6px 0}.chr-set .panel{box-shadow:none;border:0;padding:0;margin:8px 0 0}
.sp-time{''')
open(p,'w',encoding='utf-8').write(s); print('ok')
