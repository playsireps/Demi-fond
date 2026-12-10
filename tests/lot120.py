# 8.8.0 · Réglages propres à chaque classe ; séries de balise = une par signal ; tuiles de balise sans plots ni tours ;
# pénalités identiques pour les trois modes.
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)

# ---------- A. Réglages par classe ----------
sub('''    S = c[0] || seed();
    S.epoch = DATA_EPOCH;''','''    S = c[0] || seed();
    postLoad();
}
/* 8.8 · Après chargement ou restauration : chaque classe porte ses propres réglages (S.settings = ceux de la classe active) */
function postLoad() {
    S.epoch = DATA_EPOCH;''')
sub('''    const st = S.settings, sc = st.scoring;
    if (st.trackLen == null)''','''    bindSettings();
    const cur0 = S.currentClassId;
    S.classes.forEach(k => { S.currentClassId = k.id; migrateSettings(); });
    S.currentClassId = cur0;
    if (!S.settings.courses.find(c => c.id === S.currentCourseId))
        S.currentCourseId = S.settings.courses[0].id;
}
let SET_LAST = null;
/* Réglages d'une nouvelle classe : ceux de la classe active, avec une séquence vierge (sans dates ni contenus) */
function freshSettings(base) {
    const o = JSON.parse(JSON.stringify(base || seed().settings));
    if (o.cycle) {
        const n = (o.cycle.plan || []).length || o.cycle.nbSeances || 8;
        o.cycle.plan = Array.from({ length: n }, () => ({ title: "", date: "", items: [], pil: [], note: "" }));
        o.cycle.planV = 2;
    }
    return o;
}
function bindSettings() {
    const d = Object.getOwnPropertyDescriptor(S, "settings"), g = d && "value" in d ? d.value : null;
    if (d)
        delete S.settings;
    const src = g || (S.classes.find(x => x.settings) || {}).settings || null;
    S.classes.forEach(k => { if (!k.settings)
        k.settings = JSON.parse(JSON.stringify(src || seed().settings)); });
    Object.defineProperty(S, "settings", { configurable: true, enumerable: false,
        get() { const k = cls() || S.classes[0]; if (!k)
            return SET_LAST || (SET_LAST = seed().settings); if (!k.settings)
            k.settings = freshSettings(SET_LAST); return (SET_LAST = k.settings); },
        set(v) { const k = cls() || S.classes[0]; if (k)
            k.settings = v;
        else
            SET_LAST = v; } });
}
function migrateSettings() {
    var _a;
    const st = S.settings, sc = st.scoring;
    if (st.trackLen == null)''')
sub('''    if (!st.courses.find(c => c.id === S.currentCourseId))
        S.currentCourseId = st.courses[0].id;
}
function cls() {''','''}
function cls() {''')
# restauration d'une sauvegarde
sub('''() => { S = o; S.publishedAt = 0; S.epoch = DATA_EPOCH; persist(); render(); }''','''() => { S = o; S.publishedAt = 0; if (!S.classes.some(k => k.id === S.currentClassId))
    S.currentClassId = (S.classes[0] || {}).id; postLoad(); persist(); render(); }''')
# QR de séance (tablette élève) : les réglages reçus vont à la classe reçue
sub('''    const st = S.settings, s_ = p.set;
    st.plotDist = s_.pd;''','''    const st = S.settings, s_ = p.set, k0_ = cls(), st0_ = JSON.parse(JSON.stringify(st));
    st.plotDist = s_.pd;''')
sub('''    S.currentClassId = k.id;
    S.currentCourseId = st.courses.some(c => c.id === p.cur) ? p.cur : st.courses[0].id;''','''    if (k0_ && k0_ !== k) {
        k.settings = st;
        k0_.settings = st0_;
    }
    S.currentClassId = k.id;
    S.currentCourseId = st.courses.some(c => c.id === p.cur) ? p.cur : st.courses[0].id;''')
# les courses appartiennent à la classe : effacer ou supprimer ne touche que la classe active
sub('''                S.classes.forEach(k => { if (k.races)
                    k.races[c.id] = newRace(); });''','''                [cls()].forEach(k => { if (k && k.races)
                    k.races[c.id] = newRace(); });''')
sub('''            if (S.classes.some(k => hasData(k, c.id)))
                confirmBox("Changer le type de course", "Les résultats déjà saisis pour « " + c.name + " » seront effacés dans toutes les classes.", "Changer", doIt);''','''            if (hasData(cls(), c.id))
                confirmBox("Changer le type de course", "Les résultats déjà saisis pour « " + c.name + " » dans cette classe seront effacés.", "Changer", doIt);''')
sub('''`Supprimer « ${c.name} » et les plots saisis pour cette course, dans toutes les classes ? L'historique est conservé.`, "Supprimer", () => { S.settings.courses = S.settings.courses.filter(x => x.id !== c.id); S.classes.forEach(k => { if (k.races)''','''`Supprimer « ${c.name} » et les plots saisis pour cette course dans la classe ${cls().name} ? L'historique est conservé.`, "Supprimer", () => { S.settings.courses = S.settings.courses.filter(x => x.id !== c.id); [cls()].forEach(k => { if (k.races)''')
# texte et copie des réglages entre classes
i0=s.index('<p class="hint">Chaque classe garde ses élèves, ses plots et ses con'); i1=s.index('</p>',i0)+4
s=s[:i0]+'''<p class="hint">Chaque classe garde <b>ses propres réglages</b> : séquence, courses et séries, piste et plots, barème et pénalités, contrats, échauffements, observation, carnet, affichage des élèves, cartes. Une nouvelle classe reprend les réglages de la classe active, avec une séquence vierge. Le code enseignant et les réglages de cette tablette restent communs.</p>
    ${S.classes.length > 1 ? `<div class="row" style="gap:8px;align-items:flex-end"><label class="f">Reprendre les réglages d'une autre classe<select id="setFrom"><option value="">— choisir une classe —</option>${S.classes.filter(k => k.id !== S.currentClassId).map(k => `<option value="${k.id}">${esc(k.name)}</option>`).join("")}</select></label><button class="btn small" data-action="setCopy">📋 Copier dans ${esc(cls().name)}</button></div>` : ""}'''+s[i1:]
sub('''        case "demoDel": {''','''        case "setCopy": {
            const from = S.classes.find(k => k.id === ($("#setFrom") || {}).value), k_ = cls();
            if (!from || !from.settings || !k_)
                return toast("Choisissez d'abord la classe dont reprendre les réglages.");
            confirmBox("Copier les réglages", `Les réglages de « ${from.name} » (séquence comprise) remplaceront ceux de « ${k_.name} ». Les élèves et les résultats ne changent pas.`, "Copier", () => { k_.settings = JSON.parse(JSON.stringify(from.settings)); if (!S.settings.courses.find(c => c.id === S.currentCourseId))
                S.currentCourseId = S.settings.courses[0].id; persist(); render(); toast("Réglages copiés."); });
            break;
        }
        case "demoDel": {''')

# ---------- B. Pénalités : une seule liste pour les trois modes ----------
sub('''const penOn = c => { c = c || course(); return c.pens != null ? !!c.pens : !!S.settings.scoring.pen; };''','''/* 8.8 · Pénalités identiques pour durée fixe, distance fixe et passage de balise : la liste réglée dans Barème & pénalités */
const penOn = c => PENS().some(x => x.on !== false);''')
sub('''${ck("pens", penOn(c), `⚠️ Pénalités (${PENS().filter(x => x.on !== false).map(x => esc(x.l)).join(" ") || "aucune cochée"})`)}</div></div>`;''','''</div><p class="hint">⚠️ Pénalités (${PENS().filter(x => x.on !== false).map(x => esc(x.l) + " " + esc(x.t)).join(", ") || "aucune cochée"}) : les mêmes pour les trois modes, réglées dans Paramètres › Barème & pénalités.</p></div>`;''')

# ---------- C. Passage de balise : une série par signal ----------
sub('''const balOn = c => isBal(c);''','''const balOn = c => isBal(c);
/* 8.8 · Passage de balise : une série par signal, enchaînées sans récupération (ex. 6 min, signal toutes les 60 s → 6 séries de 1 min) */
function balTotal(c) { return (c.periods || []).reduce((a, q) => a + (+q.dur || 0), 0) || 360; }
function balSeries(c, total) {
    const t = Math.max(5, +c.balT || 60), n = Math.max(1, Math.min(60, Math.round((total || balTotal(c)) / t))), pct = ((c.periods || [])[0] || {}).pct || 85;
    c.periods = Array.from({ length: n }, () => ({ dur: t, pct }));
    c.rest = 0;
}''')
sub('''                if (v === "bal" && !isBal(c)) {
                    c.bal = true;
                    c.balT = +c._balT || 60;
                }
                else if (v === "time" && isBal(c)) {
                    c.bal = false;
                    c._balT = +c.balT || 0;
                    c.balT = 0;
                    c.ar = false;
                }''','''                if (v === "bal" && !isBal(c)) {
                    c.bal = true;
                    c.balT = +c._balT || 60;
                    c._tPer = JSON.parse(JSON.stringify(c.periods || []));
                    c._tRest = c.rest;
                    balSeries(c);
                    toast(`Passage de balise : ${c.periods.length} série(s) de ${durLabel(c.balT)}, une par signal.`);
                }
                else if (v === "time" && isBal(c)) {
                    c.bal = false;
                    c._balT = +c.balT || 0;
                    c.balT = 0;
                    c.ar = false;
                    if (Array.isArray(c._tPer) && c._tPer.length) {
                        c.periods = c._tPer;
                        c.rest = c._tRest != null ? c._tRest : c.rest;
                    }
                    delete c._tPer;
                    delete c._tRest;
                }''')
sub('''                applyAutoPct(c);
                S.classes.forEach''','''                applyAutoPct(c);
                if (v === "bal")
                    balSeries(c);
                S.classes.forEach''',0) if False else None
sub('''                applyAutoPct(c);
                [cls()].forEach(k => { if (k && k.races)''','''                applyAutoPct(c);
                if (v === "bal")
                    balSeries(c, 360);
                [cls()].forEach(k => { if (k && k.races)''')
sub('''    if (t.id === "balT") {
        course().balT = Math.max(0, parseNum(t.value) || 0);''','''    if (t.id === "balTot") {
        const c = course(), m = parseNum(t.value);
        if (m > 0 && isBal(c)) {
            balSeries(c, Math.round(m * 60));
            persist();
            render();
        }
        return;
    }
    if (t.id === "balT") {
        const tot0 = isBal(course()) ? balTotal(course()) : 0;
        course().balT = Math.max(0, parseNum(t.value) || 0);
        if (tot0 && course().balT >= 5 && isBal(course()))
            balSeries(course(), tot0);''')
sub('''    <label class="row" for="balT" style="gap:6px">Signal sonore toutes les <input type="number" id="balT" value="${t}" min="5" step="5" style="width:80px"> s pendant les séries</label>''','''    <label class="row" for="balT" style="gap:6px">Signal sonore toutes les <input type="number" id="balT" value="${t}" min="5" step="5" style="width:80px"> s pendant les séries</label>
    <label class="row" for="balTot" style="gap:6px">Durée de la course <input type="number" id="balTot" value="${Math.round(balTotal(c) / 6) / 10}" min="1" step="0.5" style="width:80px"> min → <b>${(c.periods || []).length} série(s)</b> de ${durLabel(+c.balT || 60)}, une par signal, enchaînées</label>''')

# ---------- D. Tuiles en passage de balise : avance, retard et pénalités, sans plots ni tours ----------
sub('''function tileHtml(s, p) {
    const cnt = countsOf(s.id)''','''function balTileHtml(s, p) {
    const f = flagsOf(s.id, p), ap = activePeriod(), live = p === ap && inRunPhase(), all = P().map((_, i) => flagsOf(s.id, i)), ta = all.reduce((a, x) => a + (+x.ba || 0), 0), tr = all.reduce((a, x) => a + (+x.br || 0), 0);
    return `<div class="stile bal-tile${live ? " live" : ""}" id="tile-${s.id}" style="--tc:${teamColor(s.equipe)}">
    <div class="st-main st-balm" title="${esc(s.prenom + " " + s.nom)}${s.equipe ? " · " + esc(s.equipe) : ""}">
      <span class="st-name">${esc(s.prenom)}${s.nom ? " " + esc(s.nom[0]) + "." : ""}</span>
      <span class="st-balc"><span title="En avance à la balise">⏩ ${f.ba || 0}</span><span title="En retard à la balise">⏪ ${f.br || 0}</span></span>
      <span class="st-sub">${arDist(s.id) ? `↔ ${arDist(s.id)} m · ` : ""}S${p + 1}${ta || tr ? ` · total ⏩ ${ta} ⏪ ${tr}` : ""}</span>
    </div>
    <div class="st-tools">${balBtns(s.id, p)}${penOn() ? flagBtns(s.id, p) : ""}</div>
  </div>`;
}
function tileHtml(s, p) {
    if (isBal())
        return balTileHtml(s, p);
    const cnt = countsOf(s.id)''')
sub('''.file-hid{''','''.bal-tile .st-balm{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;padding:8px;min-height:96px}.st-balc{display:flex;gap:12px;font-size:22px;font-weight:900;font-variant-numeric:tabular-nums}.bal-tile .st-tools{display:flex;flex-wrap:wrap;justify-content:center;gap:4px;padding:4px}.bal-tile .st-tools .fl{min-width:44px;min-height:44px}.bal-tile .st-tools .fl.bal{min-width:58px;font-size:20px}
.file-hid{''')

sub('''    return `${view === "tiles" ? `<span>Touchez une tuile : +1 plot sur <b>S${ep + 1}</b>''','''    return `${isBal() ? `<span>Passage de balise · <b>S${ep + 1}</b> : ⏩ en avance, ⏪ en retard au signal (−${fmt(balV(), 1)} pt chacun)</span>` : view === "tiles" ? `<span>Touchez une tuile : +1 plot sur <b>S${ep + 1}</b>''')
sub('Version 8.7.6-alpha · ⓘ','Version 8.8.0-alpha · ⓘ')
sub('version: "8.7.6-alpha", date: "9 décembre 2026"','version: "8.8.0-alpha", date: "10 décembre 2026"')
open(p,'w',encoding='utf-8').write(s); print('ok')
