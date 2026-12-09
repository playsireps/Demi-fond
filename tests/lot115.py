# 8.7.2 · Accueil enseignant : encadré « Conditions d'enseignement » (piste et plots) après l'objectif de la leçon ;
# Contrats : définition de l'attendu, du projet et du contrat validé.
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:90]); s=s.replace(a,b)
sub('''      <div class="it wide"><div class="l">Objectif de la leçon</div><div class="v" style="font-size:15px">${obj || `<span class="hint">Non renseigné dans la séquence</span>`}</div></div>''',
'''      <div class="it wide"><div class="l">Objectif de la leçon</div><div class="v" style="font-size:15px">${obj || `<span class="hint">Non renseigné dans la séquence</span>`}</div></div>
      ${ckCondHtml()}''')
sub('''        rows.push(ckRow("info", `Piste ${S.settings.trackLen} m · plots tous les ${S.settings.plotDist} m`, "Configuration matérielle", ckBtn("prep", "piste", "🏟 Piste")));
''','')
sub('''function renderCockpit() {''','''/* 8.7.2 · Conditions d'enseignement : la piste et les plots, avec le lien vers leurs réglages */
function ckCondHtml() {
    const st = S.settings, cl = st.trackMode === "couloir", L = st.trackLen || 200, d = st.plotDist || 0, n = d ? Math.round(L / d) : 0;
    return `<div class="it wide ck-cond"><div class="l">Conditions d'enseignement</div>
      <div class="row between" style="gap:8px;align-items:center"><div class="v" style="font-size:15px">${cl ? `↔️ Couloir de ${fmt(L / 2, 0)} m en aller-retour` : `🏟 Piste de ${fmt(L, 0)} m`} · plots tous les ${fmt(d, d % 1 ? 1 : 0)} m${n ? ` (${n} plots par tour)` : ""}${st.soucoupe ? " · soucoupes à mi-distance" : ""}</div>
      <button class="btn small" data-action="go" data-view="prep" data-sub="piste" title="Régler la piste et les plots" aria-label="Régler la piste et les plots">🏟 Régler</button></div></div>`;
}
function renderCockpit() {''')
sub('''  <section class="panel" id="ctAtt">
    <div class="row between"><h2>🎯 Attendus de l'enseignant · ${esc(course().name)}</h2>''','''  <section class="panel ct-def"><h2>Attendu, projet, contrat : qui décide quoi ?</h2>
    <div class="ct-def-g"><div><b>🎯 Attendu</b><span>Ce que <b>l'enseignant demande</b> : une allure en % de VMA (ex. 80 à 90 %), pour la classe, un groupe ou un élève. C'est la consigne.</span></div>
      <div><b>📝 Projet</b><span>Ce que <b>l'élève choisit</b> pour sa course, en % de VMA, en plots ou en temps. Il peut être dans l'attendu, au-dessus ou en dessous.</span></div>
      <div><b>✓ Contrat validé</b><span>Le projet <b>accepté par l'enseignant</b> : c'est l'objectif de l'élève pendant la course (code couleur vert, orange, rouge).</span></div></div>
    <p class="hint">${imposed() ? "Mode « contrat imposé » : pas de projet de l'élève, chacun court à l'attendu." : "Sans projet de l'élève, la valeur proposée automatiquement est l'objectif de la série d'après sa VMA."}</p></section>
  <section class="panel" id="ctAtt">
    <div class="row between"><h2>🎯 Attendus de l'enseignant · ${esc(course().name)}</h2>''')
sub('''.pj-grid{''','''.ct-def-g{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:8px}.ct-def-g>div{display:flex;flex-direction:column;gap:4px;padding:8px 10px;border:2px solid var(--line);border-radius:12px;background:var(--surface-2)}
.pj-grid{''')
open(p,'w',encoding='utf-8').write(s); print('ok')
