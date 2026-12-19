# 8.15.3 · passage de balise : distance réalisée = distance prévue par minute (projet ou attendu) × durée de chaque série sans arrêt ;
# distance et vitesse de la séance calculées ; m/min affiché dans le bilan et sur la fiche
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
sub('''    const sc = S.settings.scoring, b = balStats(s), pB = balP(), perP = [];
    let ok = 0, near = 0, withT = 0, fm = 0, fa = 0, fr = 0, penS = 0;''','''    const sc = S.settings.scoring, b = balStats(s), pB = balP(), perP = [], PS = P();
    let ok = 0, near = 0, withT = 0, fm = 0, fa = 0, fr = 0, penS = 0, met = 0, sec = 0;''')
sub('''        penS += penOf(f);
        perP.push({ n: 0, t: null, st: st, fl: f, pct: null });
    }''','''        penS += penOf(f);
        /* distance à réaliser à l'allure visée (projet, attendu ou série) ; rien en cas d'arrêt */
        const q = PS[i], pc = q ? (targetPct(s.id, i) || q.pct || null) : null, mps = s.vma && pc ? s.vma * pc / 100 / 3.6 : 0, dm = !f.a && q && mps ? mps * q.dur : 0;
        if (dm) {
            met += dm;
            sec += q.dur;
        }
        perP.push({ n: 0, t: null, st: st, fl: f, pct: f.a ? null : pc, m: Math.round(dm), mmin: mps ? Math.round(mps * 60) : null, stop: !!f.a });
    }''')
sub('''    return { total: 0, meters: 0, kmh: 0, pctReal: null, distPts: gain,''','''    const meters = Math.round(met), kmh = sec ? met / sec * 3.6 : 0;
    return { total: 0, meters: meters, sec: sec, kmh: kmh, pctReal: s.vma && kmh ? kmh / s.vma * 100 : null, mmin: sec ? Math.round(met / sec * 60) : null, distPts: gain,''')
sub('''        sec += e.dist ? e.sec : e.total > 0 ? c.periods.reduce((a, p) => a + p.dur, 0) : 0;''','''        sec += e.bal ? (e.sec || 0) : e.dist ? e.sec : e.total > 0 ? c.periods.reduce((a, p) => a + p.dur, 0) : 0;''')
# cumul : distance et vitesse de nouveau affichées
sub('''        ${!e.nonBal && e.balN ? `<td class="r hint" colspan="2">passage de balise : ni distance ni vitesse</td>` : `<td class="r"><b>${e.meters} m</b>''','''        ${`<td class="r"><b>${e.meters} m</b>''')
sub('''Les passages de balise ne comptent ni dans la distance ni dans la vitesse : leurs contrats viennent''','''Passage de balise : la distance comptée est celle prévue à l'allure visée (projet ou attendu) pour chaque série, sauf en cas d'arrêt ; les contrats viennent''')
sub('''<p class="hint">Les points sont calculés sur les validations ; les points perdus (séries non validées, et pénalités si la case est cochée) s'affichent sous le total. Contrat : vert = validée, orange = une seule avance ou un seul retard, rouge = plusieurs écarts ou un arrêt. Ni distance totale ni vitesse moyenne pour ces courses.</p>''','''<p class="hint">Les points sont calculés sur les validations ; les points perdus (séries non validées, et pénalités si la case est cochée) s'affichent sous le total. Contrat : vert = validée, orange = une seule avance ou un seul retard, rouge = plusieurs écarts ou un arrêt. Distance : celle prévue par minute à l'allure visée, comptée pour chaque série sauf en cas d'arrêt.</p>''')
# synthèse balise : distance et m/min
sub('''<th class="r">🛑 Arrêts</th><th class="r">Pénalités</th><th class="r">Bonus manuel</th><th class="r sortable" data-action="sSort" data-v="points">Total</th></tr></thead>''','''<th class="r">🛑 Arrêts</th><th class="r" title="Distance prévue à l'allure visée, sans les séries arrêtées">Distance</th><th class="r" title="Mètres par minute à l'allure visée">m/min</th><th class="r">Pénalités</th><th class="r">Bonus manuel</th><th class="r sortable" data-action="sSort" data-v="points">Total</th></tr></thead>''')
sub('''        <td class="r"><b>${b.ok}</b> / ${b.n}</td><td class="r">${b.ba}</td><td class="r">${b.br}</td><td class="r">${b.a}</td>
        <td class="r">${e.pen ?''','''        <td class="r"><b>${b.ok}</b> / ${b.n}</td><td class="r">${b.ba}</td><td class="r">${b.br}</td><td class="r">${b.a}</td>
        <td class="r">${e.meters ? `<b>${e.meters} m</b>${e.kmh ? `<br><span class="hint">${fmt(e.kmh)} km/h</span>` : ""}` : s.vma ? "–" : `<span class="hint">VMA ?</span>`}</td><td class="r">${e.mmin ? `<b>${e.mmin}</b>` : "–"}</td>
        <td class="r">${e.pen ?''')
# fiche PDF : distance et vitesse ; tableau avec distance et m/min
sub('''        if (e.balN && !e.nonBal) {
            box(M, y, bw, 22, "Balises validées", e.balOk + " / " + e.balN, "séries à l'heure, sans arrêt", PC.good);
            box(M + (bw + 3), y, bw, 22, "Écarts", `${e.balBa} / ${e.balBr} / ${e.balA}`, "avances / retards / arrêts");
        }
        else {''','''        if (e.balN && !e.nonBal) {
            box(M, y, bw, 22, "Distance réalisée", e.meters + " m", `${e.balOk} / ${e.balN} balises · arrêts non comptés`);
            box(M + (bw + 3), y, bw, 22, "Vitesse moyenne", fmt(e.kmh) + " km/h", e.kmh ? Math.round(e.kmh / 3.6 * 60) + " m/min" + (e.pctReal != null ? " · " + Math.round(e.pctReal) + " % VMA" : "") : "VMA non renseignée");
        }
        else {''')
sub('''                    return [{ v: "S" + (i + 1), bold: true }, durLabel(p.dur), { v: L.length ? L.join(", ") : "validée", bold: true, color: L.length ? PC.bad : PC.good }, { v: pp.st === "ok" ? "tenu" : pp.st === "near" ? "proche" : "écart", bg, color: fg, bold: true }, pp.st === "ok" ? n1(pB) : "0", { v: flagShort(pp.fl) || "–", color: flagText(pp.fl) ? PC.bad : PC.muted }];
                });
                y = table([{ t: "Série", w: 18 }, { t: "Durée", w: 18 }, { t: "Passage aux balises (signal toutes les " + bt + " s)", w: 70 }, { t: "Contrat", w: 22, align: "center" }, { t: "Points", w: 18, align: "right" }, { t: "Observations", w: 34 }], rowsB, y, { newPage: cont }) + 6;''','''                    return [{ v: "S" + (i + 1), bold: true }, durLabel(p.dur), { v: L.length ? L.join(", ") : "validée", bold: true, color: L.length ? PC.bad : PC.good }, { v: pp.st === "ok" ? "tenu" : pp.st === "near" ? "proche" : "écart", bg, color: fg, bold: true }, pp.stop ? { v: "0 m", color: PC.bad } : pp.m ? pp.m + " m" : "–", pp.mmin ? pp.mmin + " m/min" : "–", pp.st === "ok" ? n1(pB) : "0", { v: flagShort(pp.fl) || "–", color: flagText(pp.fl) ? PC.bad : PC.muted }];
                });
                y = table([{ t: "Série", w: 14 }, { t: "Durée", w: 14 }, { t: "Balises (signal / " + bt + " s)", w: 44 }, { t: "Contrat", w: 20, align: "center" }, { t: "Distance", w: 20, align: "right" }, { t: "Allure", w: 22, align: "right" }, { t: "Points", w: 16, align: "right" }, { t: "Observations", w: 32 }], rowsB, y, { newPage: cont }) + 6;''')
sub('''x.ran ? (x.bal ? `${x.bal.ok} / ${x.bal.n} balises · ${n1(x.points)} pts`''','''x.ran ? (x.bal ? `${x.bal.ok} / ${x.bal.n} balises · ${x.meters} m · ${n1(x.points)} pts`''')
open(p,'w',encoding='utf-8').write(s); print('ok')
