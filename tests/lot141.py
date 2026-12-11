# 8.9.2 · Passage de balise : taille des tuiles adaptée au nombre d'élèves (trois tailles) ;
# résultats : balises réussies, avances, retards et arrêts (synthèse de la course, toutes les courses, données des élèves, export)
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)

# ---------- tuiles : la taille suit le nombre d'élèves
sub('''        if (w < (isBal() ? 168 : 86) && cols > 1)
            break;''','''        if (w < (isBal() ? 132 : 86) && cols > 1)
            break;''')
sub('''    const h = isBal() ? Math.max(ui.animer ? 210 : 192, Math.min(best.h, ui.animer ? 280 : 240)) : ''','''    const h = isBal() ? Math.max(ui.animer ? 104 : 100, Math.min(best.h, ui.animer ? 280 : 240)) : ''')
sub('''    box.dataset.size = isBal() ? "m" : h < 84 ? "xs" : h < 118 ? "s" : "m";''','''    box.dataset.size = isBal() ? (h >= 190 ? "m" : h >= 140 ? "s" : "xs") : h < 84 ? "xs" : h < 118 ? "s" : "m";''')
sub('''.bal-tile .st-tools .fl{min-width:48px;min-height:44px;font-size:20px}''','''.bal-tile .st-tools .fl{min-width:48px;min-height:44px;font-size:20px}
td.c{text-align:center}#tiles[data-size=s] .bal-tile .st-name{font-size:16px}#tiles[data-size=s] .bal-d{font-size:24px}#tiles[data-size=s] .bal-tile .st-tools .fl{min-width:40px;min-height:36px;font-size:17px;padding:0 4px}
#tiles[data-size=xs] .bal-tile .st-balm{flex-direction:row;flex-wrap:nowrap;justify-content:center;align-items:baseline;gap:4px;padding:3px 3px 0}#tiles[data-size=xs] .bal-tile .st-name{flex:0 1 auto;min-width:0}#tiles[data-size=xs] .bal-d{flex:none}#tiles[data-size=xs] .bal-tile .st-name{font-size:14px}#tiles[data-size=xs] .bal-d{font-size:17px}#tiles[data-size=xs] .bal-dl{display:none}
#tiles[data-size=xs] .bal-tile .st-tools{gap:3px;padding:1px 3px 4px!important}#tiles[data-size=xs] .bal-tile .st-tools .fl{min-width:34px;min-height:32px;font-size:15px;padding:0 3px}#tiles[data-size=xs] .bal-tile .st-tools .fl.bal{min-width:40px}''')

# ---------- statistiques de balise
sub('''function balTileHtml(s, p) {''','''/* 8.9.2 · Signaux passés (séries de balise terminées) et bilan par élève : réussites, avances, retards, arrêts */
function balDone() {
    const c = race().chrono;
    if (!c || (c.status === "idle" && !(+c.acc > 0)))
        return 0;
    const L = locate(elapsed());
    return L.done ? P().length : L.segs.slice(0, L.i).filter(x => x.type === "run").length;
}
function balStats(s) {
    const N = P().length;
    let last = -1;
    for (let i = 0; i < N; i++) {
        const f = flagsOf(s.id, i);
        if (+f.ba || +f.br || f.a || f.m || f.r)
            last = i;
    }
    const n = Math.min(N, Math.max(balDone(), last + 1));
    let ok = 0, ba = 0, br = 0, a = 0;
    for (let i = 0; i < n; i++) {
        const f = flagsOf(s.id, i);
        ba += +f.ba || 0;
        br += +f.br || 0;
        if (f.a)
            a++;
        if (!(+f.ba) && !(+f.br) && !f.a)
            ok++;
    }
    return { n, ok, ba, br, a };
}
function balCell(s, i, n) {
    if (i >= n)
        return `<span class="hint">–</span>`;
    const f = flagsOf(s.id, i), L = [];
    if (+f.ba)
        L.push("⏩" + (+f.ba > 1 ? f.ba : ""));
    if (+f.br)
        L.push("⏪" + (+f.br > 1 ? f.br : ""));
    if (f.a)
        L.push("🛑");
    return L.length ? `<span class="chip ${f.a ? "bad" : "warn"}" title="${[+f.ba ? f.ba + " en avance" : "", +f.br ? f.br + " en retard" : "", f.a ? "arrêt" : ""].filter(Boolean).join(", ")}">${L.join(" ")}</span>` : `<span class="chip good" title="Balise réussie">✓</span>`;
}
const balLine = b => `✅ ${b.ok}/${b.n} · ⏩ ${b.ba} · ⏪ ${b.br} · 🛑 ${b.a}`;
function renderSyntheseBal() {
    const list = runners(), ev = {}, bs = {}, sc = S.settings.scoring;
    list.forEach(s => { ev[s.id] = evalCurrent(s); bs[s.id] = balStats(s); });
    const k = ui.synthSort, sorted = list.slice().sort((a, b) => k === "nom" ? (a.nom + a.prenom).localeCompare(b.nom + b.prenom, "fr") : k === "ok" ? bs[b.id].ok - bs[a.id].ok || bs[a.id].ba + bs[a.id].br - bs[b.id].ba - bs[b.id].br : ev[b.id].points - ev[a.id].points || bs[b.id].ok - bs[a.id].ok);
    const ranks = {};
    list.slice().sort((a, b) => ev[b.id].points - ev[a.id].points).forEach((s, i, arr) => { ranks[s.id] = i > 0 && ev[arr[i - 1].id].points === ev[s.id].points ? ranks[arr[i - 1].id] : i + 1; });
    const T = list.reduce((a, s) => { const b = bs[s.id]; a.n += b.n; a.ok += b.ok; a.ba += b.ba; a.br += b.br; a.a += b.a; return a; }, { n: 0, ok: 0, ba: 0, br: 0, a: 0 }), teams = teamsOf(list, ev), N = P().length, bt = +course().balT || 60;
    $("#main").innerHTML = sectHeader() + `
  <section class="tiles">
    <div class="tile"><div class="k">Coureurs</div><div class="v">${list.length}</div><div class="s">${N} signal(aux), toutes les ${bt} s</div></div>
    <div class="tile"><div class="k">✅ Balises réussies</div><div class="v">${T.n ? Math.round(T.ok / T.n * 100) + " %" : "–"}</div><div class="s">${T.ok} passage(s) à l'heure sur ${T.n}</div></div>
    <div class="tile"><div class="k">⏩ Avances</div><div class="v">${T.ba}</div><div class="s">arrivé(e)s trop tôt à la balise</div></div>
    <div class="tile"><div class="k">⏪ Retards</div><div class="v">${T.br}</div><div class="s">arrivé(e)s trop tard à la balise</div></div>
    <div class="tile"><div class="k">🛑 Arrêts</div><div class="v">${T.a}</div><div class="s">série(s) avec un arrêt</div></div>
  </section>
  ${teams.length ? `<section class="panel"><h2>Classement des équipes</h2>
    <div class="tablewrap"><table><thead><tr><th>Rang</th><th>Équipe</th><th class="r">Élèves</th><th class="r">${sc.team === "sum" ? "Total des points" : "Points (moyenne)"}</th></tr></thead><tbody>
    ${teams.map((t, i) => `<tr><td><span class="rank r${i + 1}">${i + 1}</span></td><td><b>${esc(t.name)}</b></td><td class="r">${t.n}</td><td class="r"><b>${fmt(sc.team === "sum" ? t.sum : t.mean, 1)}</b></td></tr>`).join("")}
    </tbody></table></div></section>` : ""}
  <section class="panel">
    <div class="row between"><h2>Résultats individuels · passage de balise</h2>
      <div class="row"><button class="btn lane" data-action="pdf">Fiches PDF (A4)</button><button class="btn" data-action="exportCsv">Exporter en CSV</button><button class="btn" data-action="copySynth">Copier le tableau</button>${isEleve() ? "" : `<button class="btn primary" data-action="archive">Enregistrer la séance dans l'historique</button>`}</div></div>
    <div class="tablewrap"><table>
      <thead><tr><th class="sortable" data-action="sSort" data-v="points">Rang</th><th class="sortable" data-action="sSort" data-v="nom">Élève</th><th>Équipe</th>
        ${P().map((p, i) => `<th class="c">S${i + 1}</th>`).join("")}
        <th class="r sortable" data-action="sSort" data-v="ok">✅ Balises réussies</th><th class="r">⏩ Avances</th><th class="r">⏪ Retards</th><th class="r">🛑 Arrêts</th><th class="r">Pénalités</th><th class="r">Bonus manuel</th><th class="r sortable" data-action="sSort" data-v="points">Total</th></tr></thead>
      <tbody>${sorted.map(s => {
        const e = ev[s.id], b = bs[s.id], man = race().manual[s.id];
        return `<tr>
        <td><span class="rank r${ranks[s.id]}">${ranks[s.id]}</span></td><td><b>${esc(s.prenom)} ${esc(s.nom)}</b><br><span class="hint">${s.vma ? "VMA " + fmt(s.vma) : "VMA ?"}</span></td><td>${s.equipe ? `<span class="chip">${esc(s.equipe)}</span>` : ""}</td>
        ${P().map((p, i) => `<td class="c">${balCell(s, i, b.n)}</td>`).join("")}
        <td class="r"><b>${b.ok}</b> / ${b.n}</td><td class="r">${b.ba}</td><td class="r">${b.br}</td><td class="r">${b.a}</td>
        <td class="r">${e.pen ? `<b class="neg">−${fmt(e.pen, e.pen % 1 ? 1 : 0)}</b>` : "–"}${e.fm + e.fa + e.fr ? `<br><span class="hint">${flagCounts(e)}</span>` : ""}</td>
        <td class="r"><input type="number" id="man-${s.id}" data-man="${s.id}" value="${man != null ? man : ""}" step="0.5" style="width:64px" aria-label="Bonus manuel ${esc(s.prenom)}"></td>
        <td class="r"><span class="total">${fmt(e.points, e.points % 1 ? 1 : 0)}</span></td></tr>`;
    }).join("") || `<tr><td colspan="30" class="empty">Pas encore de résultats.</td></tr>`}</tbody>
    </table></div>
    <p class="hint">Une balise est réussie quand l'élève passe à l'heure au signal : ni en avance, ni en retard, sans arrêt. ✓ réussie · ⏩ en avance · ⏪ en retard · 🛑 arrêt · – signal pas encore passé. Pénalités : chaque avance ou retard (${fmt(balV(), balV() % 1 ? 1 : 0)} pt) et les pénalités cochées.</p>
  </section>`;
}
function balTileHtml(s, p) {''')
sub('''function renderSynthese() {
    if (ui.sub === "seance")
        return renderSyntheseAll();
    if (isDist())
        return renderSyntheseDist();''','''function renderSynthese() {
    if (ui.sub === "seance")
        return renderSyntheseAll();
    if (isDist())
        return renderSyntheseDist();
    if (isBal())
        return renderSyntheseBal();''')
# export de la synthèse d'une course de balise
sub('''function synthRows() {
    if (isDist())
        return synthRowsDist();''','''function synthRows() {
    if (isDist())
        return synthRowsDist();
    if (isBal()) {
        const list = runners();
        return [["Nom", "Prénom", "Équipe", "VMA", ...P().map((p, i) => "S" + (i + 1)), "Balises réussies", "Signaux passés", "Avances", "Retards", "Arrêts", "Pénalités", "Bonus manuel", "Total points"],
            ...list.map(s => { const e = evalCurrent(s), b = balStats(s); return [s.nom, s.prenom, s.equipe || "", s.vma != null ? s.vma : "", ...P().map((p, i) => { if (i >= b.n)
                return ""; const f = flagsOf(s.id, i); return [+f.ba ? "avance" + (+f.ba > 1 ? " ×" + f.ba : "") : "", +f.br ? "retard" + (+f.br > 1 ? " ×" + f.br : "") : "", f.a ? "arrêt" : ""].filter(Boolean).join(" + ") || "réussie"; }), b.ok, b.n, b.ba, b.br, b.a, e.pen ? -e.pen : 0, e.manual || 0, e.points]; })];
    }''')
# toutes les courses : une course de balise compte comme courue ; cellules avec le bilan des balises
sub('''        const e = withCourse(c.id, () => evalCurrent(s));
        per[c.id] = e;
        e.ran = e.total > 0;''','''        const e = withCourse(c.id, () => evalCurrent(s));
        per[c.id] = e;
        if (isBal(c))
            e.bal = withCourse(c.id, () => balStats(s));
        e.ran = e.total > 0 || !!(e.bal && e.bal.n > 0);''')
sub('''        sec += e.dist ? e.sec : c.periods.reduce((a, p) => a + p.dur, 0);''','''        sec += e.dist ? e.sec : e.total > 0 ? c.periods.reduce((a, p) => a + p.dur, 0) : 0;''')
sub('''        ${cs.map(c => { const x = e.per[c.id]; return x.ran ? `<td class="r">${x.dist ? (x.total === c.periods.length ? fmtT(x.sec) : x.meters + " m") : x.meters + " m"}<br><span class="hint">${fmt(x.points, x.points % 1 ? 1 : 0)} pts</span></td>` : `<td class="r hint">non courue</td>`; }).join("")}''','''        ${cs.map(c => { const x = e.per[c.id]; return x.ran ? `<td class="r">${x.bal ? `<span class="nowrap">✅ <b>${x.bal.ok}</b>/${x.bal.n}</span><br><span class="hint nowrap">⏩ ${x.bal.ba} · ⏪ ${x.bal.br} · 🛑 ${x.bal.a}</span>` : x.dist ? (x.total === c.periods.length ? fmtT(x.sec) : x.meters + " m") : x.meters + " m"}<br><span class="hint">${fmt(x.points, x.points % 1 ? 1 : 0)} pts</span></td>` : `<td class="r hint">non courue</td>`; }).join("")}''')
sub('''    const head = ["Nom", "Prénom", "Équipe", "VMA", ...cs.flatMap(c => [c.name + (c.type === "dist" ? " temps (s)" : " distance (m)"), c.name + " points"]), "Distance totale (m)",''','''    const head = ["Nom", "Prénom", "Équipe", "VMA", ...cs.flatMap(c => isBal(c) ? [c.name + " balises réussies", c.name + " avances", c.name + " retards", c.name + " arrêts", c.name + " points"] : [c.name + (c.type === "dist" ? " temps (s)" : " distance (m)"), c.name + " points"]), "Distance totale (m)",''')
sub('''...cs.flatMap(c => [e.per[c.id].dist ? r1(e.per[c.id].sec) : e.per[c.id].meters, e.per[c.id].points]), e.meters,''','''...cs.flatMap(c => e.per[c.id].bal ? [e.per[c.id].bal.ok + "/" + e.per[c.id].bal.n, e.per[c.id].bal.ba, e.per[c.id].bal.br, e.per[c.id].bal.a, e.per[c.id].points] : [e.per[c.id].dist ? r1(e.per[c.id].sec) : e.per[c.id].meters, e.per[c.id].points]), e.meters,''')
# données des élèves
sub('''        const per = cs.map(c => withCourse(c.id, () => { const e = evalCurrent(s), at = attCurTxt(s).t, q = imposed() ? null : ctProj(s, 0), re = e.total > 0 && e.pctReal != null ? Math.round(e.pctReal) + " %" : "–";
            return `<td class="r"><span class="hint">attendu</span> ${at}${showP ? `<br><span class="hint">projet</span> ${q ? fmt(q.v, 0) + " %" : "–"}` : ""}<br><span class="hint">réalisé</span> <b>${re}</b></td>`; })).join("");''','''        const per = cs.map(c => withCourse(c.id, () => { const e = evalCurrent(s), at = attCurTxt(s).t, q = imposed() ? null : ctProj(s, 0), re = e.total > 0 && e.pctReal != null ? Math.round(e.pctReal) + " %" : "–", b = isBal() ? balStats(s) : null;
            return `<td class="r"><span class="hint">attendu</span> ${at}${showP ? `<br><span class="hint">projet</span> ${q ? fmt(q.v, 0) + " %" : "–"}` : ""}<br>${b ? `<span class="hint">balises</span> <b>✅ ${b.ok}/${b.n}</b><br><span class="hint nowrap">⏩ ${b.ba} · ⏪ ${b.br} · 🛑 ${b.a}</span>` : `<span class="hint">réalisé</span> <b>${re}</b>`}</td>`; })).join("");''')
# une course de balise avec seulement des avances, retards ou pénalités compte comme saisie
sub('''function hasData(k, cid) { const r = k.races && k.races[cid]; return !!r && (Object.values(r.counts || {}).some(a => a.some(n => n > 0)) || Object.values(r.times || {}).some(a => a.some(x => x && x.t != null))); }''','''function hasData(k, cid) { const r = k.races && k.races[cid]; return !!r && (Object.values(r.counts || {}).some(a => a.some(n => n > 0)) || Object.values(r.times || {}).some(a => a.some(x => x && x.t != null)) || Object.values(r.flags || {}).some(a => Object.values(a || {}).some(f => f && (+f.ba || +f.br || f.a || f.m || f.r)))); }''')
open(p,'w',encoding='utf-8').write(s); print('ok')
# (ajout) en mode normal, la taille se calcule sur la hauteur de l'écran (les tuiles se voient en faisant défiler jusqu'à elles)
s=open(p,encoding='utf-8').read()
a='''    const H = Math.max(220, window.innerHeight - top - dockH - 10);'''
assert s.count(a)==1
s=s.replace(a,'''    const H = isBal() && !ui.animer ? Math.max(220, window.innerHeight - (window.innerWidth < 900 ? dockH + 70 : 60)) : Math.max(220, window.innerHeight - top - dockH - 10);''')
open(p,'w',encoding='utf-8').write(s)
