# 8.9.1 · Tuiles du passage de balise : prénom, distance en mètres à chaque signal selon le projet de l'élève
# (sinon l'attendu), et seulement les touches En avance, En retard et les pénalités (marche, arrêt, changement de rythme).
# Tuiles assez grandes pour ne plus se chevaucher (normal, mode Animer, téléphone).
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
a=s.index('function balTileHtml(s, p) {'); b=s.index('\n}\n',a)+3
s=s[:a]+'''/* Distance à parcourir à chaque signal : projet de l'élève (forme du jour comprise), sinon attendu de l'enseignant */
function balDistTxt(s, p) {
    const q = P()[p], T = +course().balT || 60;
    if (!s.vma || !q)
        return null;
    const m = pct => Math.round(s.vma * pct / 100 / 3.6 * T / 5) * 5, pj = ctProj(s, p);
    if (pj && pj.v > 0)
        return { t: m(targetPct(s.id, p)) + " m", l: "projet", pct: targetPct(s.id, p) };
    const a = ctAtt(s, p);
    if (a && a.min != null) {
        const fo = isForme(s.id) ? 10 : 0, m1 = m(a.min - fo), m2 = m(a.max - fo);
        return { t: (m1 === m2 ? m1 : m1 + "-" + m2) + " m", l: "attendu" };
    }
    return q.pct ? { t: m(q.pct - (isForme(s.id) ? 10 : 0)) + " m", l: "série" } : null;
}
function balTileHtml(s, p) {
    const ap = activePeriod(), live = p === ap && inRunPhase(), d = balDistTxt(s, p), T = +course().balT || 60;
    const twin = s.nom && cls().students.some(x => x !== s && x.prenom === s.prenom);
    return `<div class="stile bal-tile${live ? " live" : ""}" id="tile-${s.id}" style="--tc:${teamColor(s.equipe)}">
    <div class="st-main st-balm" title="${esc(s.prenom + " " + s.nom)}${s.equipe ? " · " + esc(s.equipe) : ""}">
      <span class="st-name">${esc(s.prenom)}${twin ? " " + esc(s.nom[0]) + "." : ""}</span>
      ${d ? `<span class="bal-d" aria-label="${d.t} à chaque signal">${d.t}</span><span class="bal-dl">🎯 ${d.l} · toutes les ${T} s</span>` : `<span class="bal-dl">${s.vma ? "pas de projet" : "VMA à renseigner"}</span>`}
    </div>
    <div class="st-tools">${balBtns(s.id, p)}${penOn() ? flagBtns(s.id, p) : ""}</div>
  </div>`;
}
'''+s[b:]
# taille des tuiles en passage de balise
sub('''        if (w < 86 && cols > 1)
            break;
        const score = Math.min(w / 1.15, h);''','''        if (w < (isBal() ? 168 : 86) && cols > 1)
            break;
        const score = Math.min(w / 1.15, h);''')
sub('''    const h = Math.max(cMode() === "exp" ? 150 : cMode() === "int" ? 112 : 74, Math.min(best.h, ui.animer ? 270 : 190));''','''    const h = isBal() ? Math.max(ui.animer ? 196 : 176, Math.min(best.h, ui.animer ? 290 : 220)) : Math.max(cMode() === "exp" ? 150 : cMode() === "int" ? 112 : 74, Math.min(best.h, ui.animer ? 270 : 190));''')
sub('''    box.dataset.size = h < 84 ? "xs" : h < 118 ? "s" : "m";''','''    box.dataset.size = isBal() ? "m" : h < 84 ? "xs" : h < 118 ? "s" : "m";''')
# CSS
sub('''.bal-tile .st-balm{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;padding:8px;min-height:96px}''','''.bal-tile{grid-template-rows:minmax(0,1fr) auto!important;grid-template-columns:minmax(0,1fr)!important}.bal-tile .st-balm{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;padding:6px 4px 2px;min-height:0;overflow:hidden}
.bal-tile .st-name{font-size:18px;font-weight:900;max-width:100%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.bal-d{font-size:30px;font-weight:900;line-height:1.05;color:var(--navy,#082657);font-variant-numeric:tabular-nums}.bal-dl{font-size:12px;font-weight:700;color:#45607F;text-align:center}
body.animer .bal-tile .st-name{font-size:22px}body.animer .bal-d{font-size:38px}body.hc .bal-d{color:#fff}body.hc .bal-dl{color:#ddd}''')
sub('''.bal-tile .st-tools{display:flex;flex-wrap:wrap;justify-content:center;gap:4px;padding:4px}''','''.bal-tile .st-tools{display:flex;flex-wrap:wrap;justify-content:center;gap:4px;padding:2px 4px 6px!important}''')
open(p,'w',encoding='utf-8').write(s); print('ok')
# (ajout) le prénom reste visible : contenu calé en haut, hauteur suffisante pour deux rangées de touches
s=open(p,encoding='utf-8').read()
def sub2(a,b):
    global s; assert s.count(a)==1,a[:80]; s=s.replace(a,b)
sub2('''.bal-tile .st-balm{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;padding:6px 4px 2px;min-height:0;overflow:hidden}''','''.bal-tile .st-balm{display:flex;flex-direction:column;align-items:center;justify-content:flex-start;gap:1px;padding:6px 4px 2px;min-height:0;overflow:hidden}''')
sub2('''.bal-dl{font-size:12px;font-weight:700;color:#45607F;text-align:center}''','''.bal-dl{font-size:12px;font-weight:700;color:#45607F;text-align:center;max-width:100%;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}''')
sub2('''Math.max(ui.animer ? 196 : 176, Math.min(best.h, ui.animer ? 290 : 220))''','''Math.max(ui.animer ? 252 : 232, Math.min(best.h, ui.animer ? 300 : 260))''')
open(p,'w',encoding='utf-8').write(s)
# (ajout) tuile plus compacte : rappel court, touches de pénalité à la même taille que les touches de balise
s=open(p,encoding='utf-8').read()
def sub3(a,b):
    global s; assert s.count(a)==1,a[:80]; s=s.replace(a,b)
sub3('''<span class="bal-dl">🎯 ${d.l} · toutes les ${T} s</span>''','''<span class="bal-dl" title="${d.l === "projet" ? "Projet de l'élève" : d.l === "attendu" ? "Attendu de l'enseignant" : "% de la série"}, à chaque signal (toutes les ${T} s)">🎯 ${d.l} · /${T} s</span>''')
sub3('''Math.max(ui.animer ? 252 : 232, Math.min(best.h, ui.animer ? 300 : 260))''','''Math.max(ui.animer ? 210 : 192, Math.min(best.h, ui.animer ? 280 : 240))''')
sub3('''.bal-tile .st-tools .fl{min-width:44px;min-height:44px}''','''.bal-tile .st-tools .fl{min-width:48px;min-height:44px;font-size:20px}''')
open(p,'w',encoding='utf-8').write(s)
# (ajout) libellé en morceaux pour la traduction anglaise
s=open(p,encoding='utf-8').read()
a='''(toutes les ${T} s)">🎯 ${d.l} · /${T} s</span>'''
assert s.count(a)==1
s=s.replace(a,'''(toutes les ${T} s)">🎯 <span>${d.l}</span> · /${T} s</span>''')
open(p,'w',encoding='utf-8').write(s)
