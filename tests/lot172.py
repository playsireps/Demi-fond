# 8.14.3 · fiche de résultats élève (PDF) : courses séparées dans le graphique en bâtons
# (écart entre courses plus grand qu'entre séries, trait de séparation, nom de la course sous son groupe, couleur de la course)
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
sub('''bars.push({ label: (cs.length > 1 ? "C" + (st.courses.indexOf(c) + 1) + " " : "") + "F" + (i + 1), n: pp.pct || 0, t: tgPct, st: pp.st });''','''bars.push({ label: "F" + (i + 1), n: pp.pct || 0, t: tgPct, st: pp.st, ci: ci, cn: c.name });''')
sub('''                bars.push(pctMode ? { label: (cs.length > 1 ? "C" + (st.courses.indexOf(c) + 1) + " " : "") + "S" + (i + 1), n: pp.pct || 0, t: s.vma && pp.t != null ? pp.t * st.plotDist / p.dur * 3.6 / s.vma * 100 : null, st: pp.st }
                    : { label: (cs.length > 1 ? "C" + (st.courses.indexOf(c) + 1) + " " : "") + "S" + (i + 1), n: pp.n, t: pp.t, st: pp.st });''','''                bars.push(pctMode ? { label: "S" + (i + 1), n: pp.pct || 0, t: s.vma && pp.t != null ? pp.t * st.plotDist / p.dur * 3.6 / s.vma * 100 : null, st: pp.st, ci: ci, cn: c.name }
                    : { label: "S" + (i + 1), n: pp.n, t: pp.t, st: pp.st, ci: ci, cn: c.name });''')
sub('''        const gx = M, gy = y, gw = 108, gh = hasPil ? 40 : 50;''','''        const multi = bars.some(b => b.ci !== bars[0].ci), gx = M, gy = y, gw = 108, gh = (hasPil ? 40 : 50) + (multi ? 5 : 0);''')
sub('''        const ax = gx + 8, aw = gw - 10, ah = gh - 9;''','''        const ax = gx + 8, aw = gw - 10, ah = gh - 9 - (multi ? 5 : 0);''')
sub('''        const slot = aw / Math.max(1, bars.length), bwid = Math.min(12, slot * 0.62);
        bars.forEach((b, i) => {
            const cx = ax + slot * i + slot / 2;''','''        /* un groupe par course : écart entre deux courses = 1,2 emplacement de série */
        const GAP = 1.2, grp = [];
        bars.forEach((b, i) => { if (!i || b.ci !== bars[i - 1].ci)
            grp.push({ ci: b.ci, cn: b.cn, a: i, b: i });
        else
            grp[grp.length - 1].b = i; });
        const slot = aw / Math.max(1, bars.length + (grp.length - 1) * GAP), bwid = Math.min(12, slot * 0.62);
        const bx = i => { let g = 0; grp.forEach((G, j) => { if (i >= G.a)
            g = j; }); return ax + slot * (i + g * GAP) + slot / 2; };
        if (multi)
            grp.forEach((G, j) => {
                const x0 = bx(G.a) - slot / 2, x1 = bx(G.b) + slot / 2, col = courseCol[G.ci % courseCol.length];
                doc.fill(col).rect(x0 + 0.6, gy + ah + 6.2, x1 - x0 - 1.2, 0.7, "F");
                const nm = G.cn.length > 22 && x1 - x0 < 40 ? G.cn.slice(0, 20) + "…" : G.cn;
                doc.text(nm, (x0 + x1) / 2, gy + ah + 10, { size: 6.5, bold: true, color: col, align: "center" });
                if (j)
                    doc.stroke(PC.muted).lw(0.3).line(x0 - slot * GAP / 2, gy - 1, x0 - slot * GAP / 2, gy + ah + 7);
            });
        bars.forEach((b, i) => {
            const cx = bx(i);''')
sub('''        doc.stroke(PC.ink).lw(0.6).line(gx + 8, gy + gh + 0.5, gx + 14, gy + gh + 0.5);''','''        doc.stroke(PC.ink).lw(0.6).line(gx + 8, gy + gh + 0.5, gx + 14, gy + gh + 0.5);
        void 0;''')
open(p,'w',encoding='utf-8').write(s); print('ok')
