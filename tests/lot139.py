# 8.9.0 · Traduction : calculs du constructeur en morceaux séparés, distances de piste sans « ,0 »
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
sub('''        return { sp, txt: `${fmt(sp, 1)} km/h${t ? ` · ${mmss(t)}` : ""}${pd ? ` · un plot toutes les ${fmt(pd / (sp / 3.6), 0)} s` : ""}`, t };''','''        return { sp, txt: [`${fmt(sp, 1)} km/h`, t ? mmss(t) : "", pd ? `un plot toutes les ${fmt(pd / (sp / 3.6), 0)} s` : ""].filter(Boolean).join(" · "), parts: [`${fmt(sp, 1)} km/h`, t ? mmss(t) : "", pd ? `un plot toutes les ${fmt(pd / (sp / 3.6), 0)} s` : ""].filter(Boolean), t };''')
sub('''    return { sp, txt: `${fmt(sp, 1)} km/h${d ? ` · ${fmt(Math.round(d), 0)} m${pd ? ` · ${fmt(roundPl(d / pd), roundPl(d / pd) % 1 ? 1 : 0)} plots` : ""}` : ""}`, d };''','''    const parts = [`${fmt(sp, 1)} km/h`, d ? `${fmt(Math.round(d), 0)} m` : "", d && pd ? `${fmt(roundPl(d / pd), roundPl(d / pd) % 1 ? 1 : 0)} plots` : ""].filter(Boolean);
    return { sp, txt: parts.join(" · "), parts, d };''')
sub('''        return { txt: vma ? "Rentre un % de VMA." : "Rentre ta VMA en haut du carnet.", sp: null };''','''        return { txt: vma ? "Rentre un % de VMA." : "Rentre ta VMA en haut du carnet.", parts: [vma ? "Rentre un % de VMA." : "Rentre ta VMA en haut du carnet."], sp: null };''')
sub('''        <div class="pl-calc" role="status">→ ${esc(R.txt)}</div>''','''        <div class="pl-calc" role="status">→ ${R.parts.map(x => `<span>${esc(x)}</span>`).join(" · ")}</div>''')
sub('''<p class="hint">Sur la piste de l'EPS : un plot tous les ${fmt(S.settings.plotDist)} m, un tour = ${fmt(S.settings.trackLen || 200)} m.</p>''','''<p class="hint">Sur la piste de l'EPS : un plot tous les ${fmt(S.settings.plotDist, S.settings.plotDist % 1 ? 1 : 0)} m, un tour = ${fmt(S.settings.trackLen || 200, 0)} m.</p>''')
open(p,'w',encoding='utf-8').write(s); print('ok')
