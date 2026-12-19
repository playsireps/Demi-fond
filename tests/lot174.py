# 8.15.1 · passage de balise : points = balises validées × points par balise (points perdus affichés dessous) ;
# contrats d'après les validations, avances, retards, arrêts ; pas de distance totale ni de vitesse moyenne pour ces courses
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
sub('''const balV = () => { const v = S.settings.scoring.balV; return v == null ? 0.5 : +v || 0; };''','''const balV = () => { const v = S.settings.scoring.balV; return v == null ? 0.5 : +v || 0; };
/* Points d'une balise validée (passage à l'heure, sans arrêt) */
const balP = () => { const v = S.settings.scoring.balP; return v == null ? 1 : +v || 0; };''')
sub('''function evalCurrent(s) {
    if (isDist())
        return evaluateDist(s);''','''/* Passage de balise : une série validée = passage à l'heure à chaque signal, sans arrêt.
   Points = séries validées × points par balise (+ bonus manuel) ; points perdus = séries non validées (+ pénalités si l'option est cochée). */
function evaluateBal(s) {
    const sc = S.settings.scoring, b = balStats(s), pB = balP(), perP = [];
    let ok = 0, near = 0, withT = 0, fm = 0, fa = 0, fr = 0, penS = 0;
    for (let i = 0; i < b.n; i++) {
        const f = flagsOf(s.id, i), na = (+f.ba || 0) + (+f.br || 0), st = !na && !f.a ? "ok" : !f.a && na === 1 ? "near" : "far";
        if (st === "ok")
            ok++;
        else if (st === "near")
            near++;
        withT++;
        if (f.m)
            fm++;
        if (f.a)
            fa++;
        if (f.r)
            fr++;
        penS += penOf(f);
        perP.push({ n: 0, t: null, st: st, fl: f, pct: null });
    }
    const pen = sc.balPen ? penS : 0, manual = parseNum(race().manual[s.id]) || 0, gain = b.ok * pB;
    return { total: 0, meters: 0, kmh: 0, pctReal: null, distPts: gain, contratPts: 0, bonus: 0, pen: pen, fm: fm, fa: fa, fr: fr, ok: ok, near: near, withT: withT, perP: perP, manual: manual, bal: b, lost: (b.n - b.ok) * pB + pen, points: gain - pen + manual, isBal: true };
}
function evalCurrent(s) {
    if (isBal())
        return evaluateBal(s);
    if (isDist())
        return evaluateDist(s);''')
# cumul : totaux balise et points perdus
sub('''    let points = 0, meters = 0, sec = 0, ok = 0, near = 0, withT = 0, pen = 0, fm = 0, fa = 0, fr = 0;
    S.settings.courses.forEach(c => {''','''    let points = 0, meters = 0, sec = 0, ok = 0, near = 0, withT = 0, pen = 0, fm = 0, fa = 0, fr = 0, lost = 0, balN = 0, balOk = 0, balBa = 0, balBr = 0, balA = 0, nonBal = 0;
    S.settings.courses.forEach(c => {''')
sub('''        points += e.points;
        meters += e.meters;
        ok += e.ok;''','''        points += e.points;
        meters += e.meters;
        if (e.bal) {
            lost += e.lost || 0;
            balN += e.bal.n;
            balOk += e.bal.ok;
            balBa += e.bal.ba;
            balBr += e.bal.br;
            balA += e.bal.a;
        }
        else
            nonBal++;
        ok += e.ok;''')
sub('''    return { per, points, meters, kmh, pctReal: s.vma ? kmh / s.vma * 100 : null, ok, near, withT, pen, fm, fa, fr };''','''    return { per, points, meters, kmh, pctReal: s.vma ? kmh / s.vma * 100 : null, ok, near, withT, pen, fm, fa, fr, lost, balN, balOk, balBa, balBr, balA, nonBal };''')
# tableau cumul : pas de distance ni de vitesse quand seules des balises ont été courues ; points perdus sous le total
sub('''        <td class="r"><b>${e.meters} m</b>${lapText(e.meters, true) ? `<br><span class="hint">${lapText(e.meters, true)}</span>` : ""}</td><td class="r">${fmt(e.kmh)} km/h${e.pctReal != null ? `<br><span class="hint">${Math.round(e.pctReal)} % VMA</span>` : ""}</td>''','''        ${!e.nonBal && e.balN ? `<td class="r hint" colspan="2">passage de balise : ni distance ni vitesse</td>` : `<td class="r"><b>${e.meters} m</b>${lapText(e.meters, true) ? `<br><span class="hint">${lapText(e.meters, true)}</span>` : ""}</td><td class="r">${fmt(e.kmh)} km/h${e.pctReal != null ? `<br><span class="hint">${Math.round(e.pctReal)} % VMA</span>` : ""}</td>`}''')
a=s.index('''        <td class="r"><span class="total">${fmt(e.points, e.points % 1 ? 1 : 0)}</span></td></tr>`;
    }).join("") || `<tr><td colspan="20" class="empty">Pas encore de résultats.</td></tr>`}</tbody>''')
s=s[:a]+'''        <td class="r"><span class="total">${fmt(e.points, e.points % 1 ? 1 : 0)}</span>${e.lost ? `<br><span class="hint neg nowrap">−${fmt(e.lost, e.lost % 1 ? 1 : 0)} perdu(s)</span>` : ""}</td></tr>`;
    }).join("") || `<tr><td colspan="20" class="empty">Pas encore de résultats.</td></tr>`}</tbody>'''+s[a+len('''        <td class="r"><span class="total">${fmt(e.points, e.points % 1 ? 1 : 0)}</span></td></tr>`;
    }).join("") || `<tr><td colspan="20" class="empty">Pas encore de résultats.</td></tr>`}</tbody>'''):]
sub('''La vitesse moyenne et les contrats ne prennent en compte que les courses où l'élève a des plots saisis.</p>''','''La vitesse moyenne et les contrats ne prennent en compte que les courses où l'élève a des plots saisis. Les passages de balise ne comptent ni dans la distance ni dans la vitesse : leurs contrats viennent des balises validées (vert), d'une seule avance ou d'un seul retard (orange), ou de plusieurs écarts ou d'un arrêt (rouge).</p>''')
# synthèse de la course balise
sub('''        <td class="r"><b>${b.ok}</b> / ${b.n}</td><td class="r">${b.ba}</td><td class="r">${b.br}</td><td class="r">${b.a}</td>
        <td class="r">${e.pen ? `<b class="neg">−${fmt(e.pen, e.pen % 1 ? 1 : 0)}</b>` : "–"}${e.fm + e.fa + e.fr ? `<br><span class="hint">${flagCounts(e)}</span>` : ""}</td>
        <td class="r"><input type="number" id="man-${s.id}" data-man="${s.id}" value="${man != null ? man : ""}" step="0.5" style="width:64px" aria-label="Bonus manuel ${esc(s.prenom)}"></td>
        <td class="r"><span class="total">${fmt(e.points, e.points % 1 ? 1 : 0)}</span></td></tr>`;''','''        <td class="r"><b>${b.ok}</b> / ${b.n}</td><td class="r">${b.ba}</td><td class="r">${b.br}</td><td class="r">${b.a}</td>
        <td class="r">${e.pen ? `<b class="neg">−${fmt(e.pen, e.pen % 1 ? 1 : 0)}</b>` : "–"}</td>
        <td class="r"><input type="number" id="man-${s.id}" data-man="${s.id}" value="${man != null ? man : ""}" step="0.5" style="width:64px" aria-label="Bonus manuel ${esc(s.prenom)}"></td>
        <td class="r"><span class="total">${fmt(e.points, e.points % 1 ? 1 : 0)}</span>${e.lost ? `<br><span class="hint neg nowrap">−${fmt(e.lost, e.lost % 1 ? 1 : 0)} perdu(s)</span>` : ""}</td></tr>`;''')
sub('''    <div class="tile"><div class="k">🛑 Arrêts</div><div class="v">${T.a}</div><div class="s">série(s) avec un arrêt</div></div>
  </section>''','''    <div class="tile"><div class="k">🛑 Arrêts</div><div class="v">${T.a}</div><div class="s">série(s) avec un arrêt</div></div>
    <div class="tile"><div class="k">🏅 Points</div><div class="v">${fmt(balP(), balP() % 1 ? 1 : 0)}</div><div class="s">par balise validée${sc.balPen ? ` · −${fmt(balV(), 1)} par avance ou retard` : ""}</div></div>
  </section>''')
# réglages du barème
sub('''    <label class="row" for="balV" style="gap:6px">Chaque passage en avance ⏩ ou en retard ⏪ retire <input type="number" id="balV" value="${balV()}" min="0" step="0.25" style="width:80px"> point(s)</label>''','''    <label class="row" for="balP" style="gap:6px">Chaque série validée (passage à l'heure à chaque signal, sans arrêt) rapporte <input type="number" id="balP" value="${balP()}" min="0" step="0.5" style="width:80px"> point(s)</label>
    <label class="row" style="gap:6px"><input type="checkbox" id="balPen" ${sc.balPen ? "checked" : ""}> Retirer aussi <input type="number" id="balV" value="${balV()}" min="0" step="0.25" style="width:80px"> point(s) par avance ⏩ ou retard ⏪, en plus de la balise perdue</label>
    <p class="hint">Les points sont calculés sur les validations ; les points perdus (séries non validées, et pénalités si la case est cochée) s'affichent sous le total. Contrat : vert = validée, orange = une seule avance ou un seul retard, rouge = plusieurs écarts ou un arrêt. Ni distance totale ni vitesse moyenne pour ces courses.</p>''')
sub('''        case "balV":
            sc.balV = Math.max(0, parseNum(t.value) || 0);
            break;''','''        case "balV":
            sc.balV = Math.max(0, parseNum(t.value) || 0);
            break;
        case "balP":
            sc.balP = Math.max(0, parseNum(t.value) || 0);
            break;
        case "balPen":
            sc.balPen = t.checked;
            break;''')
sub('''⏩ en avance, ⏪ en retard au signal (−${fmt(balV(), 1)} pt chacun)</span>''','''⏩ en avance, ⏪ en retard au signal : série non validée</span>''')
# fiche PDF : balises au lieu de distance et vitesse
sub('''        box(M, y, bw, 22, "Distance totale", e.meters + " m", lapText(e.meters) || (fp(e.meters / st.plotDist) + " plots"));
        box(M + (bw + 3), y, bw, 22, "Vitesse moyenne", fmt(e.kmh) + " km/h", e.pctReal != null ? Math.round(e.pctReal) + " % de la VMA" : "VMA non renseignée");
        box(M + 2 * (bw + 3), y, bw, 22, "Points", n1(e.points), `rang ${rank[s.id]} sur ${list.length}`, PC.lane);''','''        if (e.balN && !e.nonBal) {
            box(M, y, bw, 22, "Balises validées", e.balOk + " / " + e.balN, "séries à l'heure, sans arrêt", PC.good);
            box(M + (bw + 3), y, bw, 22, "Écarts", `${e.balBa} / ${e.balBr} / ${e.balA}`, "avances / retards / arrêts");
        }
        else {
            box(M, y, bw, 22, "Distance totale", e.meters + " m", (lapText(e.meters) || (fp(e.meters / st.plotDist) + " plots")) + (e.balN ? " · hors balises" : ""));
            box(M + (bw + 3), y, bw, 22, "Vitesse moyenne", fmt(e.kmh) + " km/h", e.pctReal != null ? Math.round(e.pctReal) + " % de la VMA" : "VMA non renseignée");
        }
        box(M + 2 * (bw + 3), y, bw, 22, "Points", n1(e.points), `rang ${rank[s.id]} sur ${list.length}` + (e.lost ? ` · −${n1(e.lost)} perdu(s)` : ""), PC.lane);''')
open(p,'w',encoding='utf-8').write(s); print('ok')
# total du cumul : points perdus dessous
s=open(p,encoding='utf-8').read()
i0=s.index('function renderSyntheseAll()'); i1=s.index('\nfunction ',i0+10)
seg=s[i0:i1]
old='''        <td class="r"><span class="total">${fmt(e.points, e.points % 1 ? 1 : 0)}</span></td></tr>`;'''
assert seg.count(old)==1
seg=seg.replace(old,'''        <td class="r"><span class="total">${fmt(e.points, e.points % 1 ? 1 : 0)}</span>${e.lost ? `<br><span class="hint neg nowrap">−${fmt(e.lost, e.lost % 1 ? 1 : 0)} perdu(s)</span>` : ""}</td></tr>`;''')
s=s[:i0]+seg+s[i1:]
open(p,'w',encoding='utf-8').write(s); print('ok2')
