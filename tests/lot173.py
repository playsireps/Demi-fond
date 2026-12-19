# 8.15.0 · tableau des élèves : une seule colonne figée « Prénom N. » (noms complets en relecture ou s'ils manquent) ;
# « ✔ Appel fait » réduit les colonnes Présence et Court ; « Régler » n'affiche que Élève + présence + la colonne réglée
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
sub('''    const st0 = c.students, st = stuSorted(st0), SC = STC(), RL = !!ui.stuAll, sa = RL || (SC.info && SC.sante), rf = RL || (SC.info && SC.ruf), sx = RL || (SC.info && SC.sexe), gp = RL || SC.grp;
    const ncol = 30, AC = ctRace().att.c, evc = EVC();''','''    const st0 = c.students, st = stuSorted(st0), SC = STC(), RL = !!ui.stuAll, FO = RL ? "" : (ui.stuFocus || ""), fk = k => !FO || FO === k;
    const sa = (RL || (SC.info && SC.sante)) && fk("info"), rf = (RL || (SC.info && SC.ruf)) && fk("info"), sx = (RL || (SC.info && SC.sexe)) && fk("info"), gp = (RL || SC.grp) && fk("grp");
    const shV = fk("vma"), shA = fk("att"), shP = (RL || SC.proj) && fk("proj"), shF = (RL || SC.forme) && fk("att"), shE = (RL || evAnyOn()) && fk("ev");
    const AP = !RL && c.appelOk === dayKey(), FULL = RL || st0.some(x => !(x.nom || "").trim() || !(x.prenom || "").trim());
    const FOL = { pres: "Présences", vma: "VMA", att: "Attendus", info: "Informations élèves", grp: "Groupes & équipes", ev: "Évaluation", proj: "Projet de l'élève" };
    const ncol = 30, AC = ctRace().att.c, evc = EVC();''')
sub('''    ${ctBarHtml()}
    <div class="tablewrap"><table class="stu-t">''','''    ${ctBarHtml()}
    ${FO ? `<div class="stu-focus"><span>Affichage : <b>${FOL[FO] || ""}</b> seulement</span><button class="btn small" data-action="stuFocus" data-k="">▦ Tout afficher</button></div>` : ""}
    <div class="tablewrap"><table class="stu-t${AP ? " appel-ok" : ""}${FULL ? "" : " one-stk"}">''')
sub('''<thead><tr><th class="stk stk1">Nom</th><th class="stk stk2">Prénom</th><th>Présence<div class="run-all"><button class="btn small" data-action="statClear" title="Tous les élèves sont présents">✓ Tous présents</button></div></th><th>Court<div class="run-all"><button class="btn small" data-action="runsAll" data-v="1" title="Tous les élèves courent">Tous</button><button class="btn small ghost" data-action="runsAll" data-v="0" title="Aucun élève ne court">Aucun</button></div></th>${sx ? "<th>F / G</th>" : ""}${gp ? "<th>Équipe</th>" : ""}<th>VMA (km/h)</th><th class="att-th" title="Ce que vous demandez, en % de VMA, pour chaque course de la leçon du jour">${attHeadHtml()}</th>${RL || SC.proj ? `<th''','''<thead><tr>${FULL ? `<th class="stk stk1">Nom</th><th class="stk stk2">Prénom</th>` : `<th class="stk stk1">Élève</th>`}${AP ? `<th class="pres-c" colspan="2">Appel ✔<div class="run-all"><button class="btn small ghost" data-action="appelOk" data-v="0" title="Rouvrir les colonnes Présence et Court">✏️ Modifier</button></div></th>` : `<th>Présence<div class="run-all"><button class="btn small" data-action="statClear" title="Tous les élèves sont présents">✓ Tous présents</button><button class="btn small primary" data-action="appelOk" data-v="1" title="Réduire les colonnes Présence et Court">✔ Appel fait</button></div></th><th>Court<div class="run-all"><button class="btn small" data-action="runsAll" data-v="1" title="Tous les élèves courent">Tous</button><button class="btn small ghost" data-action="runsAll" data-v="0" title="Aucun élève ne court">Aucun</button></div></th>`}${sx ? "<th>F / G</th>" : ""}${gp ? "<th>Équipe</th>" : ""}${shV ? "<th>VMA (km/h)</th>" : ""}${shA ? `<th class="att-th" title="Ce que vous demandez, en % de VMA, pour chaque course de la leçon du jour">${attHeadHtml()}</th>` : ""}${shP ? `<th''')
sub('''</small></th>` : ""}${RL || SC.forme ? `<th title="Petite forme aujourd'hui : cibles à −10 %">💪 Forme<br><small>du jour</small></th>` : ""}${RL || evAnyOn() ? `<th title="Grille remplie sur la tablette élève">''','''</small></th>` : ""}${shF ? `<th title="Petite forme aujourd'hui : cibles à −10 %">💪 Forme<br><small>du jour</small></th>` : ""}${shE ? `<th title="Grille remplie sur la tablette élève">''')
sub('''<th>P0</th><th>P1</th><th>P2</th><th class="r">Ruffier</th><th class="r">Dickson</th>` : ""}<th></th></tr></thead>''','''<th>P0</th><th>P1</th><th>P2</th><th class="r">Ruffier</th><th class="r">Dickson</th>` : ""}${FO ? "" : "<th></th>"}</tr></thead>''')
sub('''        <td class="stk stk1"><input type="text" id="nom-${s.id}" data-field="nom" data-sid="${s.id}" value="${esc(s.nom)}" aria-label="Nom"></td>
        <td class="stk stk2"><input type="text" id="pre-${s.id}" data-field="prenom" data-sid="${s.id}" value="${esc(s.prenom)}" aria-label="Prénom"></td>
        <td><select data-stat="${s.id}" aria-label="Présence de ${esc(s.prenom)}" class="stat-${s.stat || "ok"}">${Object.keys(STAT_L).map(v => `<option value="${v}" ${(s.stat || "") === v ? "selected" : ""}>${STAT_L[v]}</option>`).join("")}</select></td>
        <td><input type="checkbox" id="run-${s.id}" data-field="runs" data-sid="${s.id}" ${s.runs !== false ? "checked" : ""} ${s.stat ? "disabled" : ""} aria-label="${esc(s.prenom)} court"></td>''','''        ${FULL ? `<td class="stk stk1"><input type="text" id="nom-${s.id}" data-field="nom" data-sid="${s.id}" value="${esc(s.nom)}" aria-label="Nom"></td>
        <td class="stk stk2"><input type="text" id="pre-${s.id}" data-field="prenom" data-sid="${s.id}" value="${esc(s.prenom)}" aria-label="Prénom"></td>` : `<td class="stk stk1 stu-n" title="${esc(s.prenom)} ${esc(s.nom)}"><b>${esc(s.prenom)}</b> ${esc((s.nom || "").trim().charAt(0))}.</td>`}
        ${AP ? `<td class="pres-c" colspan="2"><span class="pres-i pi-${s.stat || "ok"}" title="${STAT_L[s.stat || ""]}${!s.stat ? (s.runs !== false ? " · court" : " · ne court pas") : ""}">${s.stat === "abs" ? "A" : s.stat === "inap" ? "I" : "✓"}</span>${!s.stat ? `<span class="run-i ${s.runs !== false ? "on" : ""}" aria-label="${s.runs !== false ? "court" : "ne court pas"}">${s.runs !== false ? "🏃" : "–"}</span>` : ""}</td>` : `<td><select data-stat="${s.id}" aria-label="Présence de ${esc(s.prenom)}" class="stat-${s.stat || "ok"}">${Object.keys(STAT_L).map(v => `<option value="${v}" ${(s.stat || "") === v ? "selected" : ""}>${STAT_L[v]}</option>`).join("")}</select></td>
        <td><input type="checkbox" id="run-${s.id}" data-field="runs" data-sid="${s.id}" ${s.runs !== false ? "checked" : ""} ${s.stat ? "disabled" : ""} aria-label="${esc(s.prenom)} court"></td>`}''')
sub('''        <td><input type="number" id="vma-${s.id}" data-field="vma" data-sid="${s.id}" value="${(_a = s.vma) !== null && _a !== void 0 ? _a : ""}" step="0.5" min="5" max="25"></td>
        ${ctCellsHtml(s)}''','''        ${shV ? `<td><input type="number" id="vma-${s.id}" data-field="vma" data-sid="${s.id}" value="${(_a = s.vma) !== null && _a !== void 0 ? _a : ""}" step="0.5" min="5" max="25"></td>` : ""}
        ${ctCellsHtml(s, shA, shP, shF, shE)}''')
sub('''        <td><button class="btn small ghost danger" data-action="delStudent" data-sid="${s.id}" aria-label="Retirer ${esc(s.prenom)} ${esc(s.nom)}">Retirer</button></td>
      </tr>`;''','''        ${FO ? "" : `<td><button class="btn small ghost danger" data-action="delStudent" data-sid="${s.id}" aria-label="Retirer ${esc(s.prenom)} ${esc(s.nom)}">Retirer</button></td>`}
      </tr>`;''')
sub('''function ctCellsHtml(s) {
    return `<td class="att-td">${attCellHtml(s)}</td>
      ${ui.stuAll || STC().proj ? `<td>${projInner(s)}</td>` : ""}
      ${ui.stuAll || STC().forme ? `<td class="c"><input type="checkbox" data-forme="${s.id}" ${isForme(s.id) ? "checked" : ""} aria-label="Forme du jour (−10 %) pour ${esc(s.prenom)}"></td>` : ""}${ui.stuAll || evAnyOn() ? evCellHtml(s) : ""}`;''','''function ctCellsHtml(s, shA, shP, shF, shE) {
    if (shA === undefined) {
        shA = true;
        shP = ui.stuAll || STC().proj;
        shF = ui.stuAll || STC().forme;
        shE = ui.stuAll || evAnyOn();
    }
    return `${shA ? `<td class="att-td">${attCellHtml(s)}</td>` : ""}
      ${shP ? `<td>${projInner(s)}</td>` : ""}
      ${shF ? `<td class="c"><input type="checkbox" data-forme="${s.id}" ${isForme(s.id) ? "checked" : ""} aria-label="Forme du jour (−10 %) pour ${esc(s.prenom)}"></td>` : ""}${shE ? evCellHtml(s) : ""}`;''')
# console : VMA, Régler = colonne isolée
sub('''    ${row("👥", "Présences", `${pres} présent(s) sur ${K.students.length} · ${runners().length} qui courent${nInap ? ` · ${nInap} inapte(s)` : ""}`, `<button class="btn small" data-action="jumpTo" data-to="stuTab">Faire l'appel</button>`)}
    ${row("🎯", "Attendus", `obligatoires · dans le tableau, course par course (${lessonCourses().map(c => esc(cShort(c))).join(", ")}) · ${imposed() ? "contrat imposé" : "contrat choisi par l'élève"}`, `<button class="btn small" data-action="jumpTo" data-to="stuTab">Régler</button>`)}''','''    ${row("👥", "Présences", `${pres} présent(s) sur ${K.students.length} · ${runners().length} qui courent${nInap ? ` · ${nInap} inapte(s)` : ""}${K.appelOk === dayKey() ? " · ✔ appel fait" : ""}`, `<button class="btn small" data-action="stuFocus" data-k="pres">Faire l'appel</button>`)}
    ${row("📈", "VMA", (() => { const m = K.students.filter(x => !x.vma).length; return m ? `${m} VMA manquante(s) sur ${K.students.length}` : "toutes les VMA sont renseignées"; })(), `<button class="btn small" data-action="stuFocus" data-k="vma">Régler</button>`)}
    ${row("🎯", "Attendus", `obligatoires · dans le tableau, course par course (${lessonCourses().map(c => esc(cShort(c))).join(", ")}) · ${imposed() ? "contrat imposé" : "contrat choisi par l'élève"}`, `<button class="btn small" data-action="stuFocus" data-k="att">Régler</button>`)}''')
sub('''        case "stoOpen": {
            const sy = scrollY;
            ui.stoOpen = ui.stoOpen === el.dataset.k ? "" : el.dataset.k;
            render();
            scrollTo(0, sy);
            break;
        }''','''        case "stoOpen": {
            const sy = scrollY;
            ui.stoOpen = ui.stoOpen === el.dataset.k ? "" : el.dataset.k;
            ui.stuFocus = ui.stoOpen || "";
            render();
            scrollTo(0, sy);
            break;
        }
        case "stuFocus": {
            ui.stuFocus = el.dataset.k || "";
            ui.stoOpen = ["info", "grp", "ev", "proj"].indexOf(ui.stuFocus) >= 0 ? ui.stuFocus : "";
            render();
            if (ui.stuFocus) {
                const t = document.querySelector(".stu-focus") || document.querySelector("#stuTab .tablewrap"), tb = $("#topbar"), fx = tb && /fixed|sticky/.test(getComputedStyle(tb).position) ? tb.offsetHeight : 0;
                if (t)
                    scrollTo(0, Math.max(0, t.getBoundingClientRect().top + (window.pageYOffset || 0) - fx - 8));
            }
            break;
        }
        case "appelOk": {
            const c = cls();
            c.appelOk = el.dataset.v === "1" ? dayKey() : null;
            if (c.appelOk && ui.stuFocus === "pres")
                ui.stuFocus = "";
            persist();
            const sy = scrollY;
            render();
            scrollTo(0, sy);
            toast(c.appelOk ? "✔ Appel fait : colonnes réduites" : "Appel rouvert");
            break;
        }''')
sub('''\n.sp-time{''','''\n.stu-t .stu-n{white-space:nowrap;padding:4px 10px;font-size:15px}.stu-t.one-stk .stk1{box-shadow:3px 0 4px -2px rgba(8,38,87,.25)}
.stu-t .pres-c{white-space:nowrap;text-align:center;padding:2px 6px;width:1%}.stu-t thead .pres-c{font-size:13px}
.pres-i{display:inline-block;min-width:24px;padding:1px 6px;border-radius:8px;font-weight:800;font-size:13px;background:#E7F6EA;color:#1b7a3a}.pres-i.pi-abs{background:#FDE7E7;color:#B42318}.pres-i.pi-inap{background:#FFF4E5;color:#B54708}
.run-i{display:inline-block;margin-left:4px;font-size:13px;opacity:.5}.run-i.on{opacity:1}
.stu-focus{display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;background:#EEF5FF;border:1px solid #C9DDF7;border-radius:10px;padding:6px 10px;margin:6px 0}.stu-focus>span{margin-right:8px}
.sp-time{''')
open(p,'w',encoding='utf-8').write(s); print('ok')
