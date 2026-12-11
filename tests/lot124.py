# 8.8.3 · Tableau des élèves : Présence avant « Court » + « Tous présents » ; attendus pré-renseignés réglables
# en tête de colonne, détail par élève en un clic ; colonne Évaluation (aucune, auto, observation, les deux) réglable dans le tableau
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)

# --- helpers : attendu des séries, parsing d'une plage, mode d'évaluation par élève
sub('''function ctCellsHtml(s) {''','''/* 8.8.3 · Attendu des séries de la course active (pré-renseignement de la tête de colonne) */
function ctSerTxt() { const L = P().map(q => q.pct).filter(x => x != null && x !== "" && !isNaN(+x)).map(Number); if (!L.length)
    return ""; const lo = Math.min.apply(null, L), hi = Math.max.apply(null, L); return lo === hi ? fmt(lo, 0) : fmt(lo, 0) + "-" + fmt(hi, 0); }
/* Plage « 85 » ou « 80-90 » : {min,max}, null si vide, false si invalide */
function ctParse(v) {
    v = String(v || "").replace(/%/g, "").trim();
    if (!v)
        return null;
    const n = v.split(/\\s*(?:-|–|à|a)\\s*/).map(x => parseNum(x)).filter(x => x != null && !isNaN(x));
    if (!n.length || n.some(x => x < 30 || x > 140))
        return false;
    return { min: Math.min.apply(null, n), max: Math.max.apply(null, n) };
}
/* Attendu effectif de la course active pour un élève, série par série si elles diffèrent */
function attCurTxt(s) { const L = P().map((_, i) => ctAtt(s, i)).filter(a => a && a.min != null); if (!L.length)
    return { t: "—", src: "" }; const same = L.every(a => a.min === L[0].min && a.max === L[0].max); return { t: same ? ctFmtR(L[0]) : L.map(a => a.min === a.max ? fmt(a.min, 0) : fmt(a.min, 0) + "-" + fmt(a.max, 0)).join(" · ") + " %", src: L[0].src }; }
const EV_SHORT = [["none", "Aucune"], ["auto", "🙋 Auto-évaluation"], ["co", "👀 Observation"], ["both", "🙋👀 Les deux"]];
function evCellHtml(s) { const c = EVC(), m = evModeOf(s.id), own = !!(c.s && c.s[s.id]);
    return `<td><select data-evs="${s.id}" class="${own ? "ev-own" : ""}" aria-label="Évaluation de ${esc(s.prenom)}">${EV_SHORT.map(([v, l]) => `<option value="${v}" ${m === v ? "selected" : ""}>${l}</option>`).join("")}</select>${own ? `<small class="hint" style="display:block">propre à l'élève</small>` : ""}</td>`; }
function ctCellsHtml(s) {''')

# cellule Attendu : vue simple (valeur pré-renseignée) ou détail (saisie par élève)
sub('''    return `<td><input type="text" inputmode="decimal" data-catt="${s.id}" value="${esc(ctAttTxt(A))}" placeholder="${a0 && a0.min != null ? ctFmtR(a0).replace(" %", "") + " (" + a0.src + ")" : ""}" style="width:110px" aria-label="Attendu en % de VMA pour ${esc(s.prenom)}, ${esc(course().name)}"><small class="hint att-les" style="display:block">${attLessonHtml(s)}</small></td>''','''    const ac = attCurTxt(s);
    return `<td>${ui.attDet ? `<input type="text" inputmode="decimal" data-catt="${s.id}" value="${esc(ctAttTxt(A))}" placeholder="${a0 && a0.min != null ? ctFmtR(a0).replace(" %", "") + " (" + a0.src + ")" : ""}" style="width:110px" aria-label="Attendu en % de VMA pour ${esc(s.prenom)}, ${esc(course().name)}">` : `<button class="att-v ${ac.src === "élève" || ac.src === "groupe" ? "own" : ""}" data-action="attDet" title="Détailler les attendus par élève">${ac.t}${ac.src === "élève" || ac.src === "groupe" ? ` <small>(${ac.src})</small>` : ""}</button>`}<small class="hint att-les" style="display:block">${attLessonHtml(s)}</small></td>''')

# colonne Évaluation après Forme du jour
sub('''      <td class="c"><input type="checkbox" data-forme="${s.id}" ${isForme(s.id) ? "checked" : ""} aria-label="Forme du jour (−10 %) pour ${esc(s.prenom)}"></td>`;''','''      <td class="c"><input type="checkbox" data-forme="${s.id}" ${isForme(s.id) ? "checked" : ""} aria-label="Forme du jour (−10 %) pour ${esc(s.prenom)}"></td>${evCellHtml(s)}`;''')

sub('''    const ncol = 11 + (sa ? 4 : 0) + (rf ? 5 : 0);''','''    const ncol = 12 + (sa ? 4 : 0) + (rf ? 5 : 0), AC = ctRace().att.c, evc = EVC();''')
sub('''    <p class="hint">Indiquez les élèves absents ou inaptes dans la colonne « Présence » ; décochez « Court » pour un élève présent qui ne court pas (observateur…). L'équipe est facultative.</p>''','''    <p class="hint">Faites l'appel dans la colonne « Présence » (✓ Tous présents remet tout le monde présent), puis décochez « Court » pour un élève présent qui ne court pas (observateur…). L'équipe est facultative.</p>''')

# en-têtes : Présence avant Court, bouton Tous présents, attendu de la classe pré-renseigné + Détailler, Évaluation
sub('''<thead><tr><th>Court<div class="run-all"><button class="btn small" data-action="runsAll" data-v="1" title="Tous les élèves courent">Tous</button><button class="btn small ghost" data-action="runsAll" data-v="0" title="Aucun élève ne court">Aucun</button></div></th><th>Présence</th>''','''<thead><tr><th>Présence<div class="run-all"><button class="btn small" data-action="statClear" title="Tous les élèves sont présents">✓ Tous présents</button></div></th><th>Court<div class="run-all"><button class="btn small" data-action="runsAll" data-v="1" title="Tous les élèves courent">Tous</button><button class="btn small ghost" data-action="runsAll" data-v="0" title="Aucun élève ne court">Aucun</button></div></th>''')
sub('''<th title="Ce que vous demandez, en % de VMA ; dessous, les attendus des courses de la leçon du jour">🎯 Attendu<br><small>% VMA · courses de la leçon</small></th>''','''<th class="att-th" title="Ce que vous demandez, en % de VMA ; dessous, les attendus des courses de la leçon du jour">🎯 Attendu <small>% VMA</small>
        <div class="att-h"><input type="text" inputmode="decimal" data-attc="1" value="${esc(AC && ctRng(AC) ? ctAttTxt(AC) : ctSerTxt())}" placeholder="ex. 85" style="width:76px" aria-label="Attendu pour toute la classe, en % de VMA, ${esc(course().name)}" title="Pour toute la classe (ex. 85 ou 80-90). Videz pour revenir aux % des séries."><button class="btn small ${ui.attDet ? "primary" : "ghost"}" data-action="attDet" aria-pressed="${!!ui.attDet}">${ui.attDet ? "✓ Détail par élève" : "🔍 Détailler"}</button></div>
        <small>${AC && ctRng(AC) ? "pour toute la classe" : "% des séries"} · dessous : courses de la leçon</small></th>''')
sub('''<th title="Petite forme aujourd'hui : cibles à −10 %">💪 Forme<br><small>du jour</small></th>''','''<th title="Petite forme aujourd'hui : cibles à −10 %">💪 Forme<br><small>du jour</small></th><th title="Grille remplie sur la tablette élève">📝 Évaluation<br><select data-evall="1" aria-label="Évaluation pour toute la classe">${EV_SHORT.map(([v, l]) => `<option value="${v}" ${evc.mode === v ? "selected" : ""}>${l}</option>`).join("")}</select><br><button class="btn small ghost" data-action="go" data-view="prep" data-sub="obs" style="margin-top:4px">⚙ Grille</button></th>''')

# lignes : Présence puis Court
sub('''        <td><input type="checkbox" id="run-${s.id}" data-field="runs" data-sid="${s.id}" ${s.runs !== false ? "checked" : ""} ${s.stat ? "disabled" : ""} aria-label="${esc(s.prenom)} court"></td>
        <td><select data-stat="${s.id}" aria-label="Présence de ${esc(s.prenom)}" class="stat-${s.stat || "ok"}">${Object.keys(STAT_L).map(v => `<option value="${v}" ${(s.stat || "") === v ? "selected" : ""}>${STAT_L[v]}</option>`).join("")}</select></td>''','''        <td><select data-stat="${s.id}" aria-label="Présence de ${esc(s.prenom)}" class="stat-${s.stat || "ok"}">${Object.keys(STAT_L).map(v => `<option value="${v}" ${(s.stat || "") === v ? "selected" : ""}>${STAT_L[v]}</option>`).join("")}</select></td>
        <td><input type="checkbox" id="run-${s.id}" data-field="runs" data-sid="${s.id}" ${s.runs !== false ? "checked" : ""} ${s.stat ? "disabled" : ""} aria-label="${esc(s.prenom)} court"></td>''')

# gestionnaires : attendu de la classe, évaluation de la classe et par élève
sub('''    if (d.catt) {
        const R = ctRace(), sid = d.catt, v = String(t.value).replace(/%/g, "").trim();''','''    if (d.attc) {
        const R = ctRace(), g = ctParse(t.value);
        if (g === false) {
            toast("Attendu en % de VMA, entre 30 et 140 (ex. 85 ou 80-90).");
            return;
        }
        const note = R.att.c && R.att.c.note, str = R.att.c && R.att.c.str;
        if (g)
            R.att.c = Object.assign({}, R.att.c || {}, g);
        else if (note || str)
            R.att.c = { min: null, max: null, note, str };
        else
            delete R.att.c;
        persist();
        const sy = scrollY;
        render();
        scrollTo(0, sy);
        return;
    }
    if (d.evall) {
        const c = EVC();
        if (EV_MODES.some(x => x[0] === t.value))
            c.mode = t.value;
        delete c.s;
        persist();
        const sy = scrollY;
        render();
        scrollTo(0, sy);
        return;
    }
    if (d.evs) {
        const c = EVC(), v = t.value;
        if (!EV_MODES.some(x => x[0] === v))
            return;
        c.s = c.s || {};
        if (v === c.mode)
            delete c.s[d.evs];
        else
            c.s[d.evs] = v;
        if (!Object.keys(c.s).length)
            delete c.s;
        persist();
        const sy = scrollY;
        render();
        scrollTo(0, sy);
        return;
    }
    if (d.catt) {
        const R = ctRace(), sid = d.catt, v = String(t.value).replace(/%/g, "").trim();''')
sub('''        case "statClear":
            cls().students.forEach(x => setStat(x, ""));
            persist();
            render();
            break;''','''        case "statClear": {
            const sy = scrollY;
            cls().students.forEach(x => setStat(x, ""));
            persist();
            render();
            scrollTo(0, sy);
            break;
        }
        case "attDet": {
            const sy = scrollY;
            ui.attDet = !ui.attDet;
            render();
            scrollTo(0, sy);
            break;
        }''')

# CSS
sub('''.stu-t select.stat-abs{''','''.att-h{display:flex;gap:4px;align-items:center;flex-wrap:wrap;margin:4px 0 2px}.att-v{border:1px solid var(--line,#d0d7e2);background:var(--card,#fff);border-radius:8px;padding:6px 10px;font-weight:800;font-size:15px;min-height:38px;cursor:pointer;color:inherit}.att-v.own{border-color:#0062C4;color:#0062C4}.stu-t select.ev-own{border-color:#0062C4;color:#0062C4;font-weight:700}
.stu-t select.stat-abs{''')
open(p,'w',encoding='utf-8').write(s); print('ok')
# (ajout) petites mentions de l'en-tête Attendu lisibles (11 px minimum)
s=open(p,encoding='utf-8').read()
if '.att-th small{' not in s:
    s=s.replace('.att-h{display:flex;','.att-th small{font-size:11px}.att-h{display:flex;',1)
open(p,'w',encoding='utf-8').write(s)
