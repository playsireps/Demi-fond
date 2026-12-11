# 8.8.2 (suite) · Attendu de l'enseignant affiché sur les tuiles du chrono (mode normal et mode Animer)
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
sub('''function balTileHtml(s, p) {''','''/* Attendu de l'enseignant pour la série p, converti selon le type de course : plots (durée fixe), temps (distance fixe),
   mètres par signal (passage de balise). Vide sans VMA ou sans attendu. */
function attTileTxt(s, p) {
    const a = ctAtt(s, p), q = P()[p];
    if (!a || a.min == null || !s.vma || !q)
        return "";
    const v = x => s.vma * x / 100 / 3.6;
    let t;
    if (isDist()) {
        const t1 = mmss(q.dist / v(a.max)), t2 = mmss(q.dist / v(a.min));
        t = t1 === t2 ? t1 : t1 + "-" + t2;
    }
    else if (isBal()) {
        const T = +course().balT || 60, m1 = Math.round(v(a.min) * T / 5) * 5, m2 = Math.round(v(a.max) * T / 5) * 5;
        t = (m1 === m2 ? m1 : m1 + "-" + m2) + " m";
    }
    else {
        const p1 = roundPl(plotsIn(s.vma, a.min, q.dur)), p2 = roundPl(plotsIn(s.vma, a.max, q.dur));
        t = p1 === p2 ? fp(p1) : fp(p1) + "-" + fp(p2);
    }
    return `<span class="st-att" title="Attendu de l'enseignant : ${ctFmtR(a)} de VMA (${esc(a.src || "")})">🎯 attendu ${t}</span>`;
}
function balTileHtml(s, p) {''')
# durée fixe
sub('''${lap ? `${pp.t != null && sc.contrat ? " · " : ""}${lap}` : ""}</span>''','''${lap ? `${pp.t != null && sc.contrat ? " · " : ""}${lap}` : ""}</span>${attTileTxt(s, p)}''')
# passage de balise
sub('''      <span class="st-sub">${arDist(s.id) ? `↔ ${arDist(s.id)} m · ` : ""}S${p + 1}${ta || tr ? ` · total ⏩ ${ta} ⏪ ${tr}` : ""}</span>
    </div>''','''      <span class="st-sub">${arDist(s.id) ? `↔ ${arDist(s.id)} m · ` : ""}S${p + 1}${ta || tr ? ` · total ⏩ ${ta} ⏪ ${tr}` : ""}</span>${attTileTxt(s, p)}
    </div>''')
# distance fixe
sub('''      <span class="st-sub">${sub}</span>${psgTile(s, k)}''','''      <span class="st-sub">${sub}</span>${attTileTxt(s, k)}${psgTile(s, k)}''')
sub('''.st-sub{font-size:11px;color:var(--muted);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:100%}''','''.st-sub{font-size:11px;color:var(--muted);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:100%}
.st-att{display:block;font-size:12px;font-weight:800;color:var(--lane-ink,#0b4f9c);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:100%}body.animer .st-att,.as-list .st-att{font-size:14px}body.hc .st-att{color:#000!important}''')
sub('''.tiles-grid[data-size="xs"] .st-sub,.tiles-grid[data-size="xs"] .st-per{display:none}''','''.tiles-grid[data-size="xs"] .st-sub,.tiles-grid[data-size="xs"] .st-per{display:none}.tiles-grid[data-size="xs"] .st-att{font-size:12px}''')
open(p,'w',encoding='utf-8').write(s); print('ok')
