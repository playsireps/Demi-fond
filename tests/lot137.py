# 8.9.0 · Constructeur de courses de l'élève : une série par ligne, champs étiquetés qui passent à la ligne (tablette étroite)
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
a=s.index('            return `<tr><td><b>${si + 1}</b></td>'); b=s.index('</td></tr>`;\n        };',a)+len('</td></tr>`;')
s=s[:a]+'''            return `<div class="pl-s"><b class="pl-n">Série ${si + 1}</b>
        <label class="pl-f">${dist ? "Distance" : "Durée"}${dist ? `<span class="tb-in"><input type="number" inputmode="numeric" data-cn="${k}dist" value="${esc(q.dist != null ? q.dist : "")}" placeholder="ex. 500" aria-label="Série ${si + 1} : distance en mètres"><em>m</em></span>` : `<span class="tb-in"><input type="text" data-cn="${k}dur" value="${esc(q.dur || "")}" placeholder="ex. 3:00" aria-label="Série ${si + 1} : durée en minutes et secondes"><em>min:s</em></span>`}</label>
        <label class="pl-f">% de ma VMA<span class="tb-in"><input type="number" inputmode="numeric" min="30" max="140" data-cn="${k}pct" value="${esc(q.pct != null ? q.pct : "")}" placeholder="ex. 85" aria-label="Série ${si + 1} : % de VMA"><em>%</em></span></label>
        <label class="pl-f">Récupération<span class="tb-in"><input type="text" data-cn="${k}rest" value="${esc(q.rest || "")}" placeholder="ex. 1:00" aria-label="Série ${si + 1} : récupération"><em>min:s</em></span></label>
        <label class="ck sm"><input type="checkbox" data-cnplck="${ci}|${si}" ${q.rr ? "checked" : ""}> en trottinant</label>
        <div class="pl-calc" role="status">→ ${esc(R.txt)}</div>
        <label class="pl-f">${dist ? "Mon temps" : "Ma distance"}${dist ? `<span class="tb-in"><input type="text" data-cn="${k}re" value="${esc(q.re || "")}" placeholder="après" aria-label="Série ${si + 1} : mon temps"><em>min:s</em></span>` : `<span class="tb-in"><input type="number" inputmode="numeric" data-cn="${k}re" value="${esc(q.re != null ? q.re : "")}" placeholder="après" aria-label="Série ${si + 1} : ma distance en mètres"><em>m</em></span>`}${re ? `<small class="hint">${re}</small>` : ""}</label>
        <span class="pl-act"><button class="btn small ghost" data-action="cnPl" data-op="sDup" data-ci="${ci}" data-i="${si}" aria-label="Copier la série ${si + 1}">⧉ Copier</button><button class="btn small ghost danger" data-action="cnPl" data-op="sDel" data-ci="${ci}" data-i="${si}" aria-label="Retirer la série ${si + 1}">✕</button></span></div>`;'''+s[b:]
sub('''      <div class="tablewrap"><table class="pl-t"><thead><tr><th>Série</th><th>${dist ? "Distance (m)" : "Durée (min:s)"}</th><th>% VMA</th><th>Récupération</th><th>Calculé pour moi</th><th>${dist ? "Mon temps" : "Ma distance"}</th><th></th></tr></thead><tbody>${p.map(row).join("")}</tbody></table></div>''','''      ${p.map(row).join("")}''')
sub('''`la distance, les plots (un tous les ${fmt(S.settings.plotDist)} m)`''','''`la distance, les plots (un tous les ${fmt(S.settings.plotDist, S.settings.plotDist % 1 ? 1 : 0)} m)`''')
sub('''.pl-t td{vertical-align:top}.pl-calc{font-weight:700;color:#0062C4;min-width:150px}''','''.pl-s{display:flex;flex-wrap:wrap;gap:8px 12px;align-items:flex-end;border-top:1px dashed #c6d6ea;padding:8px 0}.pl-n{width:100%;font-size:15px}.pl-f{display:flex;flex-direction:column;font-size:13px;font-weight:700;color:#45607F;gap:2px}.pl-f input{width:96px}.pl-calc{font-weight:800;color:#0062C4;flex:1 1 200px;min-width:180px;padding-bottom:8px}.pl-act{display:flex;gap:4px}''')
open(p,'w',encoding='utf-8').write(s); print('ok')
s=open(p,encoding='utf-8').read()
a='.pl-f input{width:96px}'
assert s.count(a)==1
s=s.replace(a,'.pl-s .pl-f .tb-in{display:flex;align-items:center;gap:4px}.pl-s .pl-f input{width:100px!important;min-width:90px;flex:none}')
open(p,'w',encoding='utf-8').write(s)
