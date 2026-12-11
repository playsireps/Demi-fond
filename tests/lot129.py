# 8.8.3 · Traduction anglaise : intitulés de la leçon découpés en morceaux, « attendu » des tuiles
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
sub('''    const lab = (id, i) => labs && labs[i] ? labs[i] : noEmo(progLabel(id));
    const one = (id, i) => {
        const k = id.split(":"), head = `<b>${esc(lab(id, i))}</b>`;''','''    const lab = (id, i) => labs && labs[i] ? labs[i] : noEmo(progLabel(id));
    const one = (id, i) => {
        const k = id.split(":"), head = `<b>${lsplit(lab(id, i))}</b>`;''')
sub('''    const L = (ids || labs).map((id, i) => ids ? one(id, i) : `<li><b>${esc(id)}</b></li>`);''','''    const L = (ids || labs).map((id, i) => ids ? one(id, i) : `<li><b>${lsplit(id)}</b></li>`);''')
sub('''function cnLessonHtml(s_) {''','''/* Intitulé « A · B · C » en morceaux séparés (chaque morceau se traduit seul) */
function lsplit(t) { return String(t || "").split(" · ").map(x => `<span>${esc(x)}</span>`).join(" · "); }
function cnLessonHtml(s_) {''')
sub('''<div class="ep2-box ep2-prog"><h3>Le programme</h3><ol>${items.map(t => `<li>${esc(t)}</li>`).join("")}</ol></div>''','''<div class="ep2-box ep2-prog"><h3>Le programme</h3><ol>${items.map(t => `<li>${lsplit(t)}</li>`).join("")}</ol></div>''')
sub('''(${esc(a.src || "")})">🎯 attendu ${t}</span>`;''','''(${esc(a.src || "")})">🎯 <span>attendu</span> ${t}</span>`;''')
open(p,'w',encoding='utf-8').write(s); print('ok')
