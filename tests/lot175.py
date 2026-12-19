# 8.15.1 · fiche PDF : section balise (validations, écarts, contrat, points) sans distance ni graphique de plots
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
sub('''            y = sectionTitle(`${c.name} · ${courseSummary(c)}`, y, x.ran ? (x.dist ? `${x.total === c.periods.length ? fmtT(x.sec) : x.meters + " m"} · ${n1(x.points)} pts` : `${x.meters} m · ${n1(x.points)} pts`) : "non courue");''','''            y = sectionTitle(`${c.name} · ${courseSummary(c)}`, y, x.ran ? (x.bal ? `${x.bal.ok} / ${x.bal.n} balises · ${n1(x.points)} pts` : x.dist ? `${x.total === c.periods.length ? fmtT(x.sec) : x.meters + " m"} · ${n1(x.points)} pts` : `${x.meters} m · ${n1(x.points)} pts`) : "non courue");''')
sub('''            if (x.dist) {
                const rowsD = c.periods.map((p, i) => {''','''            if (x.bal) {
                const pB = balP(), bt = +c.balT || 60;
                const rowsB = c.periods.map((p, i) => {
                    const pp = x.perP[i];
                    if (!pp)
                        return [{ v: "S" + (i + 1), bold: true }, durLabel(p.dur), "–", "–", "–", "–"];
                    const f = pp.fl || {}, L = [];
                    if (+f.ba)
                        L.push(f.ba + (+f.ba > 1 ? " avances" : " avance"));
                    if (+f.br)
                        L.push(f.br + (+f.br > 1 ? " retards" : " retard"));
                    if (f.a)
                        L.push("arrêt");
                    const [fg, bg] = stCol(pp.st);
                    return [{ v: "S" + (i + 1), bold: true }, durLabel(p.dur), { v: L.length ? L.join(", ") : "validée", bold: true, color: L.length ? PC.bad : PC.good }, { v: pp.st === "ok" ? "tenu" : pp.st === "near" ? "proche" : "écart", bg, color: fg, bold: true }, pp.st === "ok" ? n1(pB) : "0", { v: flagShort(pp.fl) || "–", color: flagText(pp.fl) ? PC.bad : PC.muted }];
                });
                y = table([{ t: "Série", w: 18 }, { t: "Durée", w: 18 }, { t: "Passage aux balises (signal toutes les " + bt + " s)", w: 70 }, { t: "Contrat", w: 22, align: "center" }, { t: "Points", w: 18, align: "right" }, { t: "Observations", w: 34 }], rowsB, y, { newPage: cont }) + 6;
                return;
            }
            if (x.dist) {
                const rowsD = c.periods.map((p, i) => {''')
# graphique et piste seulement s'il y a des séries à plots ou des fractions
sub('''        /* Graphique + piste */
        const pOn = pilOn(), pDs = pilDates(k).slice(-6), hasPil = pOn.length && pDs.length && pOn.some(pp => pDs.some(d => degOf(k, d, s.id, pp.id)));
        const VH = hasPil ? 50 : 62;
        if (y + VH > BOTTOM)
            y = cont();''','''        /* Graphique + piste (pas pour le passage de balise seul) */
        const pOn = pilOn(), pDs = pilDates(k).slice(-6), hasPil = pOn.length && pDs.length && pOn.some(pp => pDs.some(d => degOf(k, d, s.id, pp.id)));
        const VH = hasPil ? 50 : 62;
        if (bars.length) {
        if (y + VH > BOTTOM)
            y = cont();''')
sub('''        y = gy + gh + 7;
        /* Piliers : degrés de maîtrise au fil du cycle */''','''        y = gy + gh + 7;
        }
        /* Piliers : degrés de maîtrise au fil du cycle */''')
# détail des points : balises
sub('''        [[cs.some(c => c.type === "dist") ? "Points de distance / vitesse" : "Points de distance", dist], ["Points de contrat", ctr],''','''        [[cs.every(c => !e.per[c.id].ran || e.per[c.id].bal) && cs.some(c => e.per[c.id].bal) ? "Points des balises validées" : cs.some(c => c.type === "dist") ? "Points de distance / vitesse" : "Points de distance", dist], ["Points de contrat", ctr],''')
# signe moins lisible dans le PDF
sub('''`rang ${rank[s.id]} sur ${list.length}` + (e.lost ? ` · −${n1(e.lost)} perdu(s)` : "")''','''`rang ${rank[s.id]} sur ${list.length}` + (e.lost ? ` · -${n1(e.lost)} perdu(s)` : "")''')
open(p,'w',encoding='utf-8').write(s); print('ok')
