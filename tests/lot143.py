# 8.10.0 · Mes élèves : la console reprend la présentation des classes (choix, ajout, CSV, renommer, supprimer, reprendre les réglages) ;
# « 👁 Mode relecture » qui montre toutes les colonnes, modifiables ; Nom et Prénom en tête et toujours visibles en faisant défiler le tableau ;
# onglets Observation et Carnet retirés de Mes élèves (Observation passe dans la leçon, le Carnet a son onglet en haut)
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)

# console : classes + relecture
a=s.index('function stuConsoleHtml() {'); b=s.index('\n}\n',a)+3
s=s[:a]+'''function stuConsoleHtml() {
    const K = cls(), pres = K.students.filter(x => !x.stat).length;
    return `<section class="panel stu-console"><div class="row between"><h2>🎛 Console · ${esc(K.name)}</h2><button class="btn small" data-action="stoCk">⚙ Régler en détail dans le cockpit</button></div>
    <div class="row stu-cls" style="gap:8px;align-items:flex-end;flex-wrap:wrap"><span class="opt-l">🏫 Classes (choix en haut de la page)</span>
      <button class="btn small primary" data-action="classNew">＋ Classe vide</button><button class="btn small lane" data-action="classCsv">📄 Classe à partir d'un CSV</button><button class="btn small" data-action="classRename">✏️ Renommer</button><button class="btn small danger" data-action="classDelete">🗑 Supprimer</button>
      ${S.classes.length > 1 ? `<label class="f" style="max-width:240px">Reprendre les réglages de<select id="setFrom"><option value="">— choisir une classe —</option>${S.classes.filter(k => k.id !== S.currentClassId).map(k => `<option value="${k.id}">${esc(k.name)}</option>`).join("")}</select></label><button class="btn small" data-action="setCopy">⧉ Copier</button>` : ""}</div>
    ${demoBoxHtml()}
    <p class="ck-sub">${pres} présent(s) sur ${K.students.length} · ${runners().length} qui courent · course : <b>${esc(course().name)}</b> · ${imposed() ? "contrat imposé" : "contrat choisi par l'élève"} · chaque classe garde ses propres réglages</p>
    <div class="sto-grid">${STO.map(o => stoTile(o[0], false)).join("")}</div>
    <div class="row" style="gap:8px;align-items:center"><button class="btn ${ui.stuAll ? "primary" : ""}" data-action="stuAll" aria-pressed="${!!ui.stuAll}">👁 Mode relecture${ui.stuAll ? " : activé" : ""}</button><span class="hint">${ui.stuAll ? "Toutes les colonnes sont affichées et modifiables, même celles des options désactivées. Touchez à nouveau pour revenir aux seules options activées." : "Une option activée ajoute sa colonne au tableau, où elle se règle ; désactivée, sa colonne disparaît (les données sont gardées). Le mode relecture affiche toutes les données pour les vérifier et les corriger."}</span></div></section>`;
}
'''+s[b:]
sub('''    const st0 = c.students, st = stuSorted(st0), SC = STC(), sa = SC.info && SC.sante, rf = SC.info && SC.ruf, sx = SC.info && SC.sexe, gp = SC.grp;''','''    const st0 = c.students, st = stuSorted(st0), SC = STC(), RL = !!ui.stuAll, sa = RL || (SC.info && SC.sante), rf = RL || (SC.info && SC.ruf), sx = RL || (SC.info && SC.sexe), gp = RL || SC.grp;''')
sub('''  ${classesPanel()}${stuConsoleHtml()}
  <section class="panel">
    <div class="row between"><h2>${esc(c.name)} · ${st.length} élève${st.length > 1 ? "s" : ""}</h2>
      <div class="row">
        <button class="btn small" data-action="classRename">Renommer la classe</button>
        <button class="btn small danger" data-action="classDelete">Supprimer la classe</button>
      </div></div>''','''  ${stuConsoleHtml()}
  <section class="panel">
    <div class="row between"><h2>${esc(c.name)} · ${st.length} élève${st.length > 1 ? "s" : ""}${RL ? ` <span class="chip good">👁 relecture</span>` : ""}</h2></div>''')
# colonnes Nom et Prénom en tête, figées
sub('''<thead><tr><th>Présence<div class="run-all">''','''<thead><tr><th class="stk stk1">Nom</th><th class="stk stk2">Prénom</th><th>Présence<div class="run-all">''')
sub('''<th>Nom</th><th>Prénom</th>${sx ? "<th>F / G</th>" : ""}''','''${sx ? "<th>F / G</th>" : ""}''')
sub('''        return `<tr>
        <td><select data-stat="${s.id}"''','''        return `<tr>
        <td class="stk stk1"><input type="text" id="nom-${s.id}" data-field="nom" data-sid="${s.id}" value="${esc(s.nom)}" aria-label="Nom"></td>
        <td class="stk stk2"><input type="text" id="pre-${s.id}" data-field="prenom" data-sid="${s.id}" value="${esc(s.prenom)}" aria-label="Prénom"></td>
        <td><select data-stat="${s.id}"''')
sub('''        <td><input type="text" id="nom-${s.id}" data-field="nom" data-sid="${s.id}" value="${esc(s.nom)}"></td>
        <td><input type="text" id="pre-${s.id}" data-field="prenom" data-sid="${s.id}" value="${esc(s.prenom)}"></td>
''','')
# relecture : projet, forme, évaluation visibles
sub('''      ${STC().proj ? `<td>${projInner(s)}</td>` : ""}
      ${STC().forme ? `<td class="c">''','''      ${ui.stuAll || STC().proj ? `<td>${projInner(s)}</td>` : ""}
      ${ui.stuAll || STC().forme ? `<td class="c">''')
sub('''${evAnyOn() ? evCellHtml(s) : ""}`;''','''${ui.stuAll || evAnyOn() ? evCellHtml(s) : ""}`;''')
sub('''${SC.proj ? `<th title="Ce que l'élève choisit''','''${RL || SC.proj ? `<th title="Ce que l'élève choisit''')
sub('''${SC.forme ? `<th title="Petite forme''','''${RL || SC.forme ? `<th title="Petite forme''')
sub('''${evAnyOn() ? `<th title="Grille remplie sur la tablette élève">''','''${RL || evAnyOn() ? `<th title="Grille remplie sur la tablette élève">''')
sub('''  ${gp ? `<section class="panel" id="grp">''','''  ${gp ? `<section class="panel" id="grp">''')
# figer après rendu : largeur de la colonne Nom
a=s.index('function renderEleves() {'); b=s.index('\n}\n',a)
s=s[:a]+s[a:b]+'''
    const t1 = document.querySelector(".stu-t thead th.stk1"), tb = document.querySelector(".stu-t");
    if (t1 && tb)
        tb.style.setProperty("--stk2", t1.getBoundingClientRect().width + "px");
'''+s[b:]
sub('''        case "stoCk":''','''        case "stuAll": {
            const sy = scrollY;
            ui.stuAll = !ui.stuAll;
            render();
            scrollTo(0, sy);
            break;
        }
        case "stoCk":''')
# onglets de Mes élèves
sub('''SECT.u1 = { ico: "👥", t: "Mes élèves", grp: true, tabs: [["eleves", "👥 Classes & élèves", "prep"], ["obs", "👀 Observation", "prep"], ["carnet", "📓 Carnet de l'élève", "carnetcfg"]] };''','''SECT.u1 = { ico: "👥", t: "Mes élèves", grp: true, tabs: [["eleves", "👥 Classes & élèves", "prep"]] };''')
# CSS
sub('''.att-th small{font-size:11px}''','''.att-th small{font-size:11px}.stu-t .stk{position:sticky;background:var(--card,#fff);z-index:2;box-shadow:1px 0 0 #D4E3F5}.stu-t thead .stk{z-index:3;background:#F2F7FD}.stu-t .stk1{left:0}.stu-t .stk2{left:var(--stk2,130px);box-shadow:3px 0 4px -2px rgba(8,38,87,.25)}.stu-t .stk input{min-width:96px;max-width:140px}
body.hc .stu-t .stk{background:#000}''')
open(p,'w',encoding='utf-8').write(s); print('ok')
