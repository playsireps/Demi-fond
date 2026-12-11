# 8.9.0 · Tous les réglages depuis l'icône ⚙ Réglages : enseignant (réglages de l'application + réglages pédagogiques),
# élève (texte, contraste, écoute, langue, coureurs de la tablette, carnet). Le contraste ◐ reste en haut de l'écran.
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
sub('''<button class="btn small" data-action="go" data-view="uni" data-sub="params" title="Paramètres de l'application" aria-label="Paramètres">⚙</button>''','''<button class="btn small" data-action="go" data-view="uni" data-sub="params" title="Tous les réglages" aria-label="Réglages">⚙ Réglages</button>''')
sub('''        ressources: `<p class="ck-sub">Les mêmes calculateurs que dans la boîte à outils des élèves.</p>` };''','''        ressources: `<p class="ck-sub">Les mêmes calculateurs que dans la boîte à outils des élèves.</p>`,
        params: `<p class="ck-sub">Tous les réglages au même endroit : ceux de l'application ci-dessous, puis les réglages pédagogiques. Le contraste ◐ reste en haut de l'écran.</p>` };''')
a=s.index('function renderUni() {'); b=s.index('\n}\n',a)
body=s[a:b]
body=body.rstrip()
assert body.endswith('`;'), body[-40:]
body=body[:-2]+'''${u === "params" ? setPedaHtml() : ""}`;'''
s=s[:a]+body+s[b:]
sub('''/* ===================== 8.1 · Paramètres (menu secondaire) ===================== */''','''/* 8.9 · Réglages pédagogiques réunis sous ⚙ Réglages (chaque réglage reste aussi à sa place dans son univers) */
const SET_PEDA = [["prep", "eleves", "👥 Tableau des élèves", "Présences, attendus, projet, évaluation, groupes : console des options"], ["home", "eleves", "🎛 Options du tableau des élèves", "Cockpit : activer les colonnes, réglages détaillés"],
    ["prep", "piste", "🏟 Piste & plots", "Installation sportive, espacement des plots, départs et balises"], ["prep", "courses", "⏱ Courses & séries", "Durées, distances, balise, séries, récupérations"], ["projet", "contrats", "🎯 Contrats", "Attendus, projets, validation, suivi"],
    ["prep", "warm", "🔥 Échauffements", "Imposés ou au choix, exercices et durées"], ["prep", "obs", "📝 Grilles d'évaluation", "Auto-évaluation, observation, piliers, binômes"], ["carnetcfg", "carnet", "📓 Carnet de l'élève", "Qui prépare l'entraînement, parties du carnet, aides, aperçu"]];
function setPedaHtml() {
    return `<h3 style="margin-top:14px">🧭 Réglages pédagogiques</h3><div class="uni-ref">${SET_PEDA.map(([v, sb, l, d]) => v === "home" ? `<button class="pm-btn" data-action="stoCk">${l}<small>${d}</small></button>` : `<button class="pm-btn" data-action="go" data-view="${v}" data-sub="${sb}">${l}<small>${d}</small></button>`).join("")}</div>`;
}
/* ===================== 8.1 · Paramètres (menu secondaire) ===================== */''')
# élève : coureurs de la tablette et carnet dans ⚙ Réglages
sub('''  <section class="panel"><h2>👩‍🏫 Mode enseignant</h2><p class="hint">Réservé à l'enseignant : le code est demandé.</p>''','''  <section class="panel"><h2>🏃 Ma tablette</h2>
    <div class="row" style="gap:8px;align-items:center"><span class="opt-l">Coureurs de cette tablette</span>${teamChip()}</div>
    ${CN().on ? (() => { const R = runners().concat(sortStudents(cls().students.filter(isInap), "nom")); return `<label class="f" style="max-width:340px;margin-top:8px">📓 C'est le carnet de<select id="rgCnPick"><option value="">— choisis ton nom —</option>${R.map(x => `<option value="${x.id}" ${x.id === S.cnSid ? "selected" : ""}>${esc(x.prenom)} ${esc(x.nom)}</option>`).join("")}</select></label>`; })() : ""}
    <div class="btn-row"><button class="btn small" data-action="go" data-view="boite">🧰 Ma boîte à outils</button>${CN().on ? `<button class="btn small" data-action="go" data-view="carnet">📓 Mon carnet</button>` : ""}</div></section>
  <section class="panel"><h2>👩‍🏫 Mode enseignant</h2><p class="hint">Réservé à l'enseignant : le code est demandé.</p>''')
a=s.index('function renderReglEl() {'); b=s.index('\n}\n',a)
s=s[:a]+s[a:b]+'''
    const rp = $("#rgCnPick");
    if (rp)
        rp.onchange = () => { S.cnSid = rp.value || null; persist(); toast(rp.value ? "✓ Carnet choisi" : "Carnet : aucun nom"); };'''+s[b:]
open(p,'w',encoding='utf-8').write(s); print('ok')
