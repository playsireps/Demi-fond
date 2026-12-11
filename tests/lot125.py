# 8.8.3 · Mode d'évaluation propre à chaque élève (S.settings.evEl.s[sid]), sinon celui de la classe
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def sub(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)

sub('''const EV_MODES = [["none", "Aucune grille"],''','''/* 8.8.3 : réglage par élève possible depuis le tableau des élèves (evEl.s[sid]) */
function evModeOf(sid) { const c = EVC(), v = sid && c.s ? c.s[sid] : null; return v === "none" || v === "auto" || v === "co" || v === "both" ? v : c.mode; }
function evAnyOn() { const c = EVC(); return c.mode !== "none" || !!(c.s && Object.keys(c.s).some(k => c.s[k] !== "none")); }
function evAnyCo() { const c = EVC(), co = m => m === "co" || m === "both"; return co(c.mode) || !!(c.s && Object.keys(c.s).some(k => co(c.s[k]))); }
const EV_MODES = [["none", "Aucune grille"],''')
# déclenchement en fin de course / séance
sub('''    const c = EVC();
    if (c.mode === "none")
        return;
    let label, key;''','''    const c = EVC();
    if (!evAnyOn())
        return;
    let label, key;''')
sub('''    <p>${{ auto: "Chaque coureur remplit sa grille d'auto-évaluation.", co: "Chaque coureur évalue un camarade avec la grille de co-évaluation.", both: "Chaque coureur s'auto-évalue puis évalue un camarade." }[c.mode]}</p>''','''    <p>${c.s && Object.keys(c.s).length ? "Chaque coureur remplit la grille demandée par l'enseignant." : { auto: "Chaque coureur remplit sa grille d'auto-évaluation.", co: "Chaque coureur évalue un camarade avec la grille de co-évaluation.", both: "Chaque coureur s'auto-évalue puis évalue un camarade." }[c.mode]}</p>''')
sub('''function evalPendBtn() { return isEleve() && S.evalPend && seanceApres() && EVC().mode !== "none" ?''','''function evalPendBtn() { return isEleve() && S.evalPend && seanceApres() && evAnyOn() ?''')
# écran de la grille : modes selon l'élève choisi
sub('''    const c = EVX(), list = sortStudents(runners(), "nom"), d = dayKey(),''','''    const c = EVX(), list = sortStudents(runners(), "nom").filter(s => evModeOf(s.id) !== "none"), d = dayKey(),''')
sub('''    const modes = c.mode === "both" ? ["auto", "co"] : c.mode === "co" ? ["co"] : ["auto"], m = modes.includes(ui.evMode) ? ui.evMode : modes[0];
    const me = list.find(s => s.id === ui.evMe),''','''    const mm = evModeOf(list.some(s => s.id === ui.evMe) ? ui.evMe : null), m0 = mm === "none" ? (evAnyCo() && !list.some(s => evModeOf(s.id) === "auto" || evModeOf(s.id) === "both") ? "co" : "auto") : mm;
    const modes = m0 === "both" ? ["auto", "co"] : m0 === "co" ? ["co"] : ["auto"], m = modes.includes(ui.evMode) ? ui.evMode : modes[0];
    const me = list.find(s => s.id === ui.evMe),''')
# univers En EPS : observation et bilan selon l'élève
sub('''ev = today && EVC().mode !== "none" && EVC().mode !== "auto", Pobs = obsPiliers();''','''ev = today && (pa ? evModeOf(pa.id) === "co" || evModeOf(pa.id) === "both" : evAnyCo()), Pobs = obsPiliers();''')
sub('''    const me = epsMe(), today = seanceApres(), ev = today && EVC().mode !== "none";''','''    const me = epsMe(), today = seanceApres(), emv = evModeOf(me ? me.id : null), ev = today && (me ? emv !== "none" : evAnyOn());''')
sub('''${EVC().mode === "co" ? "J'évalue un camarade" : EVC().mode === "both" ? "Je m'évalue · j'évalue" : "Je m'évalue"}''','''${emv === "co" ? "J'évalue un camarade" : emv === "both" ? "Je m'évalue · j'évalue" : "Je m'évalue"}''')
# réglages enseignant : options actives si au moins un élève a une grille
sub('''    const c = EVX(), on = pilOn(), dis = c.mode === "none" ? "disabled" : "";''','''    const c = EVX(), on = pilOn(), dis = evAnyOn() ? "" : "disabled";''')
sub('''      ${c.mode === "co" || c.mode === "both" ? `<div><span class="opt-l">Qui observe qui</span>''','''      ${evAnyCo() ? `<div><span class="opt-l">Qui observe qui</span>''')
sub('''    const m = EVC().mode;
    $("#main").innerHTML = sectHeader() + evGridCfgHtml() + (m === "co" || m === "both" ? obsPlanHtml() :''','''    const m = EVC().mode;
    $("#main").innerHTML = sectHeader() + evGridCfgHtml() + (evAnyCo() ? obsPlanHtml() :''')
open(p,'w',encoding='utf-8').write(s); print('ok')
s=open(p,encoding='utf-8').read()
def sub2(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)
sub2('''aria-pressed="${c.when === "course"}" ${c.mode === "none" ? "disabled" : ""}>''','''aria-pressed="${c.when === "course"}" ${evAnyOn() ? "" : "disabled"}>''')
sub2('''aria-pressed="${c.when === "seance"}" ${c.mode === "none" ? "disabled" : ""}>''','''aria-pressed="${c.when === "seance"}" ${evAnyOn() ? "" : "disabled"}>''')
sub2('''      <div><span class="opt-l">Grille</span><div class="seg wrap" role="group">${EV_MODES.map(([v, l]) => `<button data-action="evCfg" data-k="mode" data-v="${v}" aria-pressed="${c.mode === v}">${l}</button>`).join("")}</div></div>''','''      <div><span class="opt-l">Grille</span><div class="seg wrap" role="group">${EV_MODES.map(([v, l]) => `<button data-action="evCfg" data-k="mode" data-v="${v}" aria-pressed="${c.mode === v}">${l}</button>`).join("")}</div>
        ${c.s && Object.keys(c.s).length ? `<p class="hint">${Object.keys(c.s).length} élève(s) avec une grille propre (réglée dans Mes élèves › Classes & élèves, colonne 📝 Évaluation). <button class="btn small ghost" data-action="evSClear">Revenir au réglage de la classe pour tous</button></p>` : `<p class="hint">Réglage élève par élève : Mes élèves › Classes & élèves, colonne 📝 Évaluation.</p>`}</div>''')
sub2('''        case "evCfg":
            EVC()[el.dataset.k] = el.dataset.v;''','''        case "evSClear":
            delete EVC().s;
            persist();
            render();
            break;
        case "evCfg":
            EVC()[el.dataset.k] = el.dataset.v;''')
open(p,'w',encoding='utf-8').write(s); print('ok2')
